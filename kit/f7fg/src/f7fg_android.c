/*
 * F7 frame generation, the Android part: ties the picture part (f7fg_core) and the timing part (f7fg_present)
 * to GameNative's display daemon inside the app's own process.
 *
 *  - nativeInstall points the daemon's dlsym import at ours, so the five surface functions it looks up
 *    (setBuffer, setOnComplete, apply, delete of a transaction; release of a layer) go through f7fg_present.
 *  - The picture part runs in an OpenGL ES context of its own. A game frame arrives as an AHardwareBuffer and is
 *    read through an EGL image; the in-between frame is drawn into one of four AHardwareBuffers of ours and
 *    handed to Android with a fence, so nothing waits for the GPU on the CPU.
 *
 * Original code of this project, GPL-3.0-or-later. Nothing here comes from Lossless Scaling or lsfg-vk.
 */
#define _GNU_SOURCE
#include <android/hardware_buffer.h>
#include <android/log.h>
#include <dlfcn.h>
#include <errno.h>
#include <jni.h>
#include <poll.h>
#include <pthread.h>
#include <stdarg.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <unistd.h>

#define EGL_EGLEXT_PROTOTYPES
#define GL_GLEXT_PROTOTYPES
#include <EGL/egl.h>
#include <EGL/eglext.h>
#include <GLES3/gl3.h>
/* After gl3.h: gl2ext.h needs the calling-convention macros a core header defines. */
#include <GLES2/gl2ext.h>

#include "f7fg_core.h"
#include "f7fg_hook.h"
#include "f7fg_present.h"

#define TAG "F7FG"
#define RING 14 /* up to ten frames queued, one on its way, one on screen, one just replaced, one to spare */
#define CACHE 12
#define DAEMON_LIBRARY "libgamenative_drm.so"
/* AHARDWAREBUFFER_USAGE_COMPOSER_OVERLAY: in the headers only from API 33, the bit itself is older. */
#define USAGE_COMPOSER_OVERLAY (1ULL << 11)

static struct {
    /* Android's surface functions (API 29 and later, so looked up at run time). */
    void *(*txn_create)(void);
    void (*txn_delete)(void *);
    void (*txn_apply)(void *);
    void (*txn_set_buffer)(void *, void *, AHardwareBuffer *, int);
    void (*txn_set_on_complete)(void *, void *, void (*)(void *, void *));
    int64_t (*stats_latch_time)(void *);
    void (*layer_release)(void *);
    int (*buffer_id)(const AHardwareBuffer *, uint64_t *); /* API 31; may be NULL */
    int installed;
    unsigned taken; /* which of the five stand-ins the daemon has asked for, one bit each */

    /* The OpenGL ES context of the picture part. Used only with the timing part's lock held. */
    int egl_tried, egl_ok, native_fence;
    EGLint (*dup_fence)(EGLDisplay, EGLSyncKHR); /* eglDupNativeFenceFDANDROID: the NDK's libEGL does not list it */
    EGLDisplay dpy;
    EGLContext ctx;
    EGLSurface surf;
    EGLDisplay saved_dpy;
    EGLContext saved_ctx;
    EGLSurface saved_draw, saved_read;

    f7fg_core *core;
    int w, h, core_failed_w, core_failed_h;
    struct { AHardwareBuffer *buffer; EGLImageKHR image; GLuint tex, fbo; } ring[RING];
    int ring_next;
    struct { uint64_t id; EGLImageKHR image; GLuint tex; uint64_t used; } cache[CACHE];
    uint64_t tick;
    EGLImageKHR scratch_image; /* when buffers have no id: one image, remade for every frame */
    GLuint scratch_tex;
    int debug, core_debug, odd_format;

    pthread_mutex_t note_lock;
    char note[240]; /* the last problem, for the trace */
    int64_t work_ns; /* smoothed time one frame spends in generate() */
    /* Every 32nd in-between frame the picture part's own verdict is read back (a short GPU stall, about once a second). */
    unsigned sample_tick, samples, cut_samples;
    float err_avg, bad_avg;

    /*
     * The accuracy check, about once a second: a real game frame is held out, made again from the frames either
     * side of it, and compared (f7fg_core_probe). Sums since the session's start, for the meter; `line` holds
     * the sums since the last trace line.
     */
    int probe_pending;
    int hold_gap_ms; /* the floor as the app set it (nativeTune), for the trace line */
    pthread_mutex_t probe_lock;
    struct probe_sums {
        unsigned n;
        double error, mix, worst, wrong, why_fast, why_edge, why_match, why_new;
        float max_wrong;
        unsigned region[9]; /* where the worst cell was: thirds of the picture, row by row from the first row */
        unsigned fast_n;    /* samples of the frames shown */
        double fast;        /* the share of their picture whose motion was at the search's reach */
    } probe, probe_line;

    /* GPU time of one in-between frame, from the driver's timer query (GL_EXT_disjoint_timer_query), about once a
       second: the push of the game frame and the whole interpolation, so what generating one frame costs the GPU. */
    struct {
        int tried, ok, pending, running;
        GLuint query;
        void (*gen)(GLsizei, GLuint *);
        void (*del)(GLsizei, const GLuint *);
        void (*begin)(GLenum, GLuint);
        void (*end)(GLenum);
        void (*get_u64)(GLuint, GLenum, uint64_t *);
        void (*get_i)(GLuint, GLenum, GLint *);
        unsigned count, disjoint;
        double avg_ms, max_ms;
    } gpu;

    /* For nativeStats: the counts at the last call. */
    f7fg_counts last;
    int64_t last_ns;
} A = { .note_lock = PTHREAD_MUTEX_INITIALIZER, .probe_lock = PTHREAD_MUTEX_INITIALIZER };

static void note(const char *fmt, ...)
{
    char line[240];
    va_list ap;
    va_start(ap, fmt);
    vsnprintf(line, sizeof(line), fmt, ap);
    va_end(ap);
    __android_log_write(ANDROID_LOG_WARN, TAG, line);
    pthread_mutex_lock(&A.note_lock);
    snprintf(A.note, sizeof(A.note), "%s", line);
    pthread_mutex_unlock(&A.note_lock);
}

static int64_t now_ns(void)
{
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (int64_t)ts.tv_sec * 1000000000LL + ts.tv_nsec;
}

/* ---- the OpenGL ES context ---- */

static int has_ext(const char *list, const char *name)
{
    size_t n = strlen(name);
    const char *p = list;
    while (p && (p = strstr(p, name))) {
        if ((p == list || p[-1] == ' ') && (p[n] == ' ' || p[n] == 0)) return 1;
        p += n;
    }
    return 0;
}

static int egl_init(void)
{
    static const EGLint cfg_attr[] = {
        EGL_RENDERABLE_TYPE, EGL_OPENGL_ES3_BIT_KHR, EGL_SURFACE_TYPE, EGL_PBUFFER_BIT,
        EGL_RED_SIZE, 8, EGL_GREEN_SIZE, 8, EGL_BLUE_SIZE, 8, EGL_ALPHA_SIZE, 8, EGL_NONE,
    };
    static const EGLint ctx_attr[] = { EGL_CONTEXT_CLIENT_VERSION, 3, EGL_NONE };
    /* High priority: the in-between frame is a small job that must be done before the next refresh, also while
       the game keeps the GPU busy. */
    static const EGLint ctx_attr_high[] = { EGL_CONTEXT_CLIENT_VERSION, 3, EGL_CONTEXT_PRIORITY_LEVEL_IMG, EGL_CONTEXT_PRIORITY_HIGH_IMG, EGL_NONE };
    static const EGLint surf_attr[] = { EGL_WIDTH, 1, EGL_HEIGHT, 1, EGL_NONE };
    EGLConfig cfg;
    EGLint n = 0;
    const char *ext;

    if (A.egl_tried) return A.egl_ok;
    A.egl_tried = 1;
    A.dpy = eglGetDisplay(EGL_DEFAULT_DISPLAY);
    if (A.dpy == EGL_NO_DISPLAY || !eglInitialize(A.dpy, NULL, NULL)) { note("no EGL display"); return 0; }
    ext = eglQueryString(A.dpy, EGL_EXTENSIONS);
    if (!ext || !has_ext(ext, "EGL_KHR_image_base") || !has_ext(ext, "EGL_ANDROID_image_native_buffer") ||
        !has_ext(ext, "EGL_ANDROID_get_native_client_buffer")) {
        note("this phone's EGL cannot read hardware buffers");
        return 0;
    }
    A.dup_fence = (EGLint (*)(EGLDisplay, EGLSyncKHR))eglGetProcAddress("eglDupNativeFenceFDANDROID");
    A.native_fence = has_ext(ext, "EGL_ANDROID_native_fence_sync") && A.dup_fence != NULL;
    if (!eglChooseConfig(A.dpy, cfg_attr, &cfg, 1, &n) || n < 1) { note("no OpenGL ES 3 config"); return 0; }
    A.ctx = has_ext(ext, "EGL_IMG_context_priority") ? eglCreateContext(A.dpy, cfg, EGL_NO_CONTEXT, ctx_attr_high) : EGL_NO_CONTEXT;
    if (A.ctx == EGL_NO_CONTEXT) A.ctx = eglCreateContext(A.dpy, cfg, EGL_NO_CONTEXT, ctx_attr);
    if (A.ctx == EGL_NO_CONTEXT) { note("no OpenGL ES 3 context (EGL error 0x%x)", eglGetError()); return 0; }
    A.surf = eglCreatePbufferSurface(A.dpy, cfg, surf_attr);
    if (A.surf == EGL_NO_SURFACE) { note("no EGL surface (EGL error 0x%x)", eglGetError()); return 0; }
    A.egl_ok = 1;
    return 1;
}

/* Makes our context current on this thread, remembering what was current; gl_end puts that back. */
static int gl_begin(void)
{
    if (!egl_init()) return 0;
    A.saved_dpy = eglGetCurrentDisplay();
    A.saved_ctx = eglGetCurrentContext();
    A.saved_draw = eglGetCurrentSurface(EGL_DRAW);
    A.saved_read = eglGetCurrentSurface(EGL_READ);
    if (!eglMakeCurrent(A.dpy, A.surf, A.surf, A.ctx)) {
        note("the OpenGL ES context could not be used (EGL error 0x%x)", eglGetError());
        return 0;
    }
    return 1;
}

static void gl_end(void)
{
    if (A.saved_ctx != EGL_NO_CONTEXT && A.saved_dpy != EGL_NO_DISPLAY) eglMakeCurrent(A.saved_dpy, A.saved_draw, A.saved_read, A.saved_ctx);
    else eglMakeCurrent(A.dpy, EGL_NO_SURFACE, EGL_NO_SURFACE, EGL_NO_CONTEXT);
}

static EGLImageKHR image_of(AHardwareBuffer *buffer)
{
    static const EGLint attr[] = { EGL_IMAGE_PRESERVED_KHR, EGL_TRUE, EGL_NONE };
    EGLClientBuffer client = eglGetNativeClientBufferANDROID(buffer);
    if (!client) return EGL_NO_IMAGE_KHR;
    return eglCreateImageKHR(A.dpy, EGL_NO_CONTEXT, EGL_NATIVE_BUFFER_ANDROID, client, attr);
}

/* ---- our own buffers for the in-between frames, and the cache of the game's ---- */

static void drop_core(void)
{
    int i;
    for (i = 0; i < RING; i++) {
        if (A.ring[i].fbo) glDeleteFramebuffers(1, &A.ring[i].fbo);
        if (A.ring[i].tex) glDeleteTextures(1, &A.ring[i].tex);
        if (A.ring[i].image != EGL_NO_IMAGE_KHR && A.ring[i].image) eglDestroyImageKHR(A.dpy, A.ring[i].image);
        if (A.ring[i].buffer) AHardwareBuffer_release(A.ring[i].buffer);
        memset(&A.ring[i], 0, sizeof(A.ring[i]));
    }
    for (i = 0; i < CACHE; i++) {
        if (A.cache[i].tex) glDeleteTextures(1, &A.cache[i].tex);
        if (A.cache[i].image != EGL_NO_IMAGE_KHR && A.cache[i].image) eglDestroyImageKHR(A.dpy, A.cache[i].image);
        memset(&A.cache[i], 0, sizeof(A.cache[i]));
    }
    if (A.scratch_tex) glDeleteTextures(1, &A.scratch_tex);
    if (A.scratch_image != EGL_NO_IMAGE_KHR && A.scratch_image) eglDestroyImageKHR(A.dpy, A.scratch_image);
    A.scratch_tex = 0;
    A.scratch_image = EGL_NO_IMAGE_KHR;
    f7fg_core_destroy(A.core);
    A.core = NULL;
    A.w = A.h = 0;
    A.ring_next = 0;
}

static int ensure_core(int w, int h)
{
    char err[200] = "";
    f7fg_params params;
    int i;

    if (A.core && A.w == w && A.h == h) return 1;
    if (A.core_failed_w == w && A.core_failed_h == h) return 0; /* do not try the same size again every frame */
    drop_core();
    A.core = f7fg_core_create(w, h, 1, err, sizeof(err));
    if (!A.core) {
        note("the picture part could not start at %dx%d: %s", w, h, err);
        A.core_failed_w = w;
        A.core_failed_h = h;
        return 0;
    }
    if (!f7fg_core_long_search(A.core))
        note("this GPU driver could not build the long search: motion over about 96 px a game frame comes out as a mix, as before it");
    f7fg_default_params(&params);
    params.debug = A.core_debug = A.debug;
    f7fg_core_set_params(A.core, &params);

    for (i = 0; i < RING; i++) {
        AHardwareBuffer_Desc d;
        memset(&d, 0, sizeof(d));
        d.width = (uint32_t)w;
        d.height = (uint32_t)h;
        d.layers = 1;
        d.format = AHARDWAREBUFFER_FORMAT_R8G8B8A8_UNORM;
        d.usage = AHARDWAREBUFFER_USAGE_GPU_SAMPLED_IMAGE | AHARDWAREBUFFER_USAGE_GPU_COLOR_OUTPUT | USAGE_COMPOSER_OVERLAY;
        if (AHardwareBuffer_allocate(&d, &A.ring[i].buffer) != 0) {
            d.usage &= ~USAGE_COMPOSER_OVERLAY;
            if (AHardwareBuffer_allocate(&d, &A.ring[i].buffer) != 0) { A.ring[i].buffer = NULL; break; }
        }
        A.ring[i].image = image_of(A.ring[i].buffer);
        if (A.ring[i].image == EGL_NO_IMAGE_KHR) break;
        glGenTextures(1, &A.ring[i].tex);
        glBindTexture(GL_TEXTURE_2D, A.ring[i].tex);
        glEGLImageTargetTexture2DOES(GL_TEXTURE_2D, (GLeglImageOES)A.ring[i].image);
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR);
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR);
        glGenFramebuffers(1, &A.ring[i].fbo);
        glBindFramebuffer(GL_FRAMEBUFFER, A.ring[i].fbo);
        glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, GL_TEXTURE_2D, A.ring[i].tex, 0);
        if (glCheckFramebufferStatus(GL_FRAMEBUFFER) != GL_FRAMEBUFFER_COMPLETE) break;
    }
    glBindFramebuffer(GL_FRAMEBUFFER, 0);
    glBindTexture(GL_TEXTURE_2D, 0);
    if (i < RING) {
        note("no buffers for the in-between frames at %dx%d (step %d, GL error 0x%x)", w, h, i, glGetError());
        drop_core();
        A.core_failed_w = w;
        A.core_failed_h = h;
        return 0;
    }
    A.w = w;
    A.h = h;
    A.core_failed_w = A.core_failed_h = 0;
    __android_log_print(ANDROID_LOG_INFO, TAG, "picture part ready at %dx%d (%s; fences %s)", w, h,
                        (const char *)glGetString(GL_RENDERER), A.native_fence ? "yes" : "no");
    return 1;
}

static GLuint external_texture(EGLImageKHR image)
{
    GLuint tex = 0;
    glGenTextures(1, &tex);
    glBindTexture(GL_TEXTURE_EXTERNAL_OES, tex);
    glTexParameteri(GL_TEXTURE_EXTERNAL_OES, GL_TEXTURE_MIN_FILTER, GL_LINEAR);
    glTexParameteri(GL_TEXTURE_EXTERNAL_OES, GL_TEXTURE_MAG_FILTER, GL_LINEAR);
    glTexParameteri(GL_TEXTURE_EXTERNAL_OES, GL_TEXTURE_WRAP_S, GL_CLAMP_TO_EDGE);
    glTexParameteri(GL_TEXTURE_EXTERNAL_OES, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE);
    glEGLImageTargetTexture2DOES(GL_TEXTURE_EXTERNAL_OES, (GLeglImageOES)image);
    glBindTexture(GL_TEXTURE_EXTERNAL_OES, 0);
    return tex;
}

/* A texture that reads the game's buffer. The daemon reuses a few buffers, so their images are kept by buffer id. */
static GLuint texture_of(AHardwareBuffer *buffer)
{
    uint64_t id = 0;
    EGLImageKHR image;
    int i, slot = 0;

    if (A.buffer_id && A.buffer_id(buffer, &id) == 0 && id) {
        for (i = 0; i < CACHE; i++) {
            if (A.cache[i].tex && A.cache[i].id == id) {
                A.cache[i].used = ++A.tick;
                return A.cache[i].tex;
            }
        }
        for (i = 1; i < CACHE; i++) if (A.cache[i].used < A.cache[slot].used) slot = i;
        if (A.cache[slot].tex) glDeleteTextures(1, &A.cache[slot].tex);
        if (A.cache[slot].image != EGL_NO_IMAGE_KHR && A.cache[slot].image) eglDestroyImageKHR(A.dpy, A.cache[slot].image);
        memset(&A.cache[slot], 0, sizeof(A.cache[slot]));
        image = image_of(buffer);
        if (image == EGL_NO_IMAGE_KHR) return 0;
        A.cache[slot].image = image;
        A.cache[slot].tex = external_texture(image);
        A.cache[slot].id = id;
        A.cache[slot].used = ++A.tick;
        return A.cache[slot].tex;
    }
    if (A.scratch_tex) glDeleteTextures(1, &A.scratch_tex);
    if (A.scratch_image != EGL_NO_IMAGE_KHR && A.scratch_image) eglDestroyImageKHR(A.dpy, A.scratch_image);
    A.scratch_tex = 0;
    A.scratch_image = image_of(buffer);
    if (A.scratch_image == EGL_NO_IMAGE_KHR) return 0;
    A.scratch_tex = external_texture(A.scratch_image);
    return A.scratch_tex;
}

/* Sends the drawing to the GPU and returns a fence that signals when it is done, or -1 after waiting for it here. */
static int flush_with_fence(void)
{
    if (A.native_fence) {
        EGLSyncKHR sync = eglCreateSyncKHR(A.dpy, EGL_SYNC_NATIVE_FENCE_ANDROID, NULL);
        if (sync != EGL_NO_SYNC_KHR) {
            int fd;
            glFlush();
            fd = A.dup_fence(A.dpy, sync);
            eglDestroySyncKHR(A.dpy, sync);
            if (fd >= 0) return fd;
        }
    }
    glFinish();
    return -1;
}

/* ---- GPU timing ---- */

#define F7_TIME_ELAPSED 0x88BF
#define F7_QUERY_RESULT 0x8866
#define F7_QUERY_AVAILABLE 0x8867
#define F7_GPU_DISJOINT 0x8FBB

static void gpu_timer_init(void)
{
    const char *ext;

    if (A.gpu.tried) return;
    A.gpu.tried = 1;
    ext = (const char *)glGetString(GL_EXTENSIONS);
    if (!ext || !has_ext(ext, "GL_EXT_disjoint_timer_query")) return;
    A.gpu.gen = (void (*)(GLsizei, GLuint *))eglGetProcAddress("glGenQueriesEXT");
    A.gpu.del = (void (*)(GLsizei, const GLuint *))eglGetProcAddress("glDeleteQueriesEXT");
    A.gpu.begin = (void (*)(GLenum, GLuint))eglGetProcAddress("glBeginQueryEXT");
    A.gpu.end = (void (*)(GLenum))eglGetProcAddress("glEndQueryEXT");
    A.gpu.get_u64 = (void (*)(GLuint, GLenum, uint64_t *))eglGetProcAddress("glGetQueryObjectui64vEXT");
    A.gpu.get_i = (void (*)(GLuint, GLenum, GLint *))eglGetProcAddress("glGetQueryObjectivEXT");
    if (!A.gpu.gen || !A.gpu.begin || !A.gpu.end || !A.gpu.get_u64 || !A.gpu.get_i) return;
    A.gpu.gen(1, &A.gpu.query);
    A.gpu.ok = A.gpu.query != 0;
}

/* Reads the last timer query when the GPU has finished it; never waits. */
static void gpu_timer_collect(void)
{
    GLint avail = 0, disjoint = 0;
    uint64_t ns = 0;

    if (!A.gpu.ok || !A.gpu.pending) return;
    A.gpu.get_i(A.gpu.query, F7_QUERY_AVAILABLE, &avail);
    if (!avail) return;
    A.gpu.pending = 0;
    glGetIntegerv(F7_GPU_DISJOINT, &disjoint);
    if (disjoint) { A.gpu.disjoint++; return; } /* the GPU clock or power changed during the query: the number is void */
    A.gpu.get_u64(A.gpu.query, F7_QUERY_RESULT, &ns);
    {
        double ms = (double)ns / 1e6;
        A.gpu.avg_ms = A.gpu.count ? A.gpu.avg_ms + (ms - A.gpu.avg_ms) / 4.0 : ms;
        if (ms > A.gpu.max_ms) A.gpu.max_ms = ms;
        A.gpu.count++;
    }
}

static void probe_add(const f7fg_probe *p)
{
    int rx = p->worst_x < 1.0f / 3.0f ? 0 : p->worst_x < 2.0f / 3.0f ? 1 : 2;
    int ry = p->worst_y < 1.0f / 3.0f ? 0 : p->worst_y < 2.0f / 3.0f ? 1 : 2;
    struct probe_sums *both[2] = { &A.probe, &A.probe_line };
    int i;

    pthread_mutex_lock(&A.probe_lock);
    for (i = 0; i < 2; i++) {
        struct probe_sums *s = both[i];
        s->n++;
        s->error += p->error;
        s->mix += p->error_mix;
        s->worst += p->worst;
        s->wrong += p->wrong;
        s->why_fast += p->why_fast;
        s->why_edge += p->why_edge;
        s->why_match += p->why_match;
        s->why_new += p->why_new;
        if (p->wrong > s->max_wrong) s->max_wrong = p->wrong;
        if (p->wrong > 0.0f) s->region[ry * 3 + rx]++;
    }
    pthread_mutex_unlock(&A.probe_lock);
}

static void fast_add(float share)
{
    pthread_mutex_lock(&A.probe_lock);
    A.probe.fast_n++;
    A.probe.fast += share;
    A.probe_line.fast_n++;
    A.probe_line.fast += share;
    pthread_mutex_unlock(&A.probe_lock);
}

/* ---- what the timing part calls ---- */

static int op_generate(f7fg_buffer *in, int in_fence, int w, int h, int steps, int copy_self, f7fg_buffer **out, int *out_fence)
{
    AHardwareBuffer *buffer = (AHardwareBuffer *)in;
    int64_t t0 = now_ns();
    int rc = -1, made = 0, want = (steps > 1 ? steps - 1 : 0) + (copy_self ? 1 : 0), i;

    if (in_fence >= 0) { /* the game's frame must be finished before it is read */
        struct pollfd p = { in_fence, POLLIN, 0 };
        int r;
        do r = poll(&p, 1, 50); while (r < 0 && errno == EINTR);
        if (r <= 0) { note("a game frame was not finished within 50 ms"); return -1; }
    }
    if (!gl_begin()) return -1;
    gpu_timer_init();
    gpu_timer_collect();
    if (ensure_core(w, h)) {
        GLuint tex = texture_of(buffer);
        int timing = A.gpu.ok && !A.gpu.pending && steps > 1 && ((A.sample_tick + 1u) & 31u) == 0;
        if (A.core_debug != A.debug) {
            f7fg_params params;
            f7fg_default_params(&params);
            params.debug = A.core_debug = A.debug;
            f7fg_core_set_params(A.core, &params);
        }
        if (!tex) {
            note("a game frame's buffer could not be read (EGL error 0x%x)", eglGetError());
        } else {
            if (timing) { A.gpu.begin(F7_TIME_ELAPSED, A.gpu.query); A.gpu.running = 1; }
            if (f7fg_core_push(A.core, tex, F7FG_TARGET_EXTERNAL) == 0) {
                int ok = 1;
                rc = 0;
                /* The accuracy check: read the one drawn a game frame or more ago (the GPU has finished it), and
                   about once a second draw a new one, on another frame than the GPU time is read on. */
                if (A.probe_pending) {
                    f7fg_probe pr;
                    if (f7fg_core_probe_read(A.core, &pr) == 0) probe_add(&pr);
                    A.probe_pending = 0;
                }
                if (steps > 1 && ((A.sample_tick + 1u) & 31u) == 16u && f7fg_core_probe(A.core) == 0) A.probe_pending = 1;
                /* The frames between the one before and this one, at 1/steps, 2/steps, ...: one motion search, a
                   drawing pass each. The GPU time read is the search and the first of them. */
                for (i = 1; ok && i < steps; i++) {
                    ok = f7fg_core_interpolate(A.core, A.ring[A.ring_next].fbo, (float)i / (float)steps) == 0;
                    if (i == 1 && A.gpu.running) { A.gpu.end(F7_TIME_ELAPSED); A.gpu.running = 0; A.gpu.pending = ok; }
                    if (ok) {
                        out[made++] = (f7fg_buffer *)A.ring[A.ring_next].buffer;
                        A.ring_next = (A.ring_next + 1) % RING;
                    }
                }
                if (ok && steps > 1 && (++A.sample_tick & 31u) == 0) {
                    float bad = 0.0f, err = f7fg_core_last_error(A.core, &bad);
                    A.err_avg = A.samples ? A.err_avg + (err - A.err_avg) / 4.0f : err;
                    A.bad_avg = A.samples ? A.bad_avg + (bad - A.bad_avg) / 4.0f : bad;
                    A.samples++;
                    fast_add(f7fg_core_last_fast(A.core));
                    if (bad > 0.6f) A.cut_samples++;
                }
                /* The frame itself, in a buffer of ours: the game may draw into its own again before this one is shown. */
                if (ok && copy_self) {
                    ok = f7fg_core_copy(A.core, A.ring[A.ring_next].fbo) == 0;
                    if (ok) {
                        out[made++] = (f7fg_buffer *)A.ring[A.ring_next].buffer;
                        A.ring_next = (A.ring_next + 1) % RING;
                    }
                }
                if (!ok || made != want) {
                    made = 0; /* all or none: the timing part then shows the game's own frame */
                    glFlush();
                } else if (made) {
                    int fence = flush_with_fence(); /* one fence for all of them; each frame shown gets its own copy */
                    for (i = 0; i < made; i++) out_fence[i] = i == made - 1 ? fence : (fence >= 0 ? dup(fence) : -1);
                } else {
                    glFlush();
                }
            }
            if (A.gpu.running) { A.gpu.end(F7_TIME_ELAPSED); A.gpu.running = 0; } /* nothing was drawn: the query stays unused */
        }
    }
    gl_end();
    if (rc == 0) {
        int64_t dt = now_ns() - t0;
        A.work_ns = A.work_ns ? A.work_ns + (dt - A.work_ns) / 8 : dt;
    }
    return rc == 0 ? made : -1;
}

static void op_generator_reset(int release)
{
    if (!A.core) return;
    f7fg_core_reset(A.core);
    if (release && gl_begin()) { /* the stream ended: give back the textures and the four buffers */
        drop_core();
        gl_end();
    }
}

static f7fg_txn *op_txn_create(void) { return (f7fg_txn *)A.txn_create(); }
static void op_txn_delete(f7fg_txn *t) { A.txn_delete(t); }
static void op_txn_apply(f7fg_txn *t) { A.txn_apply(t); }
static void op_txn_set_buffer(f7fg_txn *t, f7fg_layer *l, f7fg_buffer *b, int fence) { A.txn_set_buffer(t, l, (AHardwareBuffer *)b, fence); }
static void op_txn_set_on_complete(f7fg_txn *t, void *context, f7fg_on_complete cb) { A.txn_set_on_complete(t, context, (void (*)(void *, void *))cb); }
static int64_t op_latch_time(f7fg_done *stats) { return A.stats_latch_time ? A.stats_latch_time(stats) : -1; }
static void op_buffer_acquire(f7fg_buffer *b) { AHardwareBuffer_acquire((AHardwareBuffer *)b); }
static void op_buffer_release(f7fg_buffer *b) { AHardwareBuffer_release((AHardwareBuffer *)b); }
static void op_close_fd(int fd) { close(fd); }
static void op_log(const char *line) { note("%s", line); }

static int op_buffer_describe(f7fg_buffer *b, int *w, int *h)
{
    AHardwareBuffer_Desc d;
    memset(&d, 0, sizeof(d));
    AHardwareBuffer_describe((AHardwareBuffer *)b, &d);
    /* 8-bit RGBA, RGBX or BGRA (5, not in the NDK's list): read as a texture they all give the right colours. */
    if (d.layers != 1 || (d.format != AHARDWAREBUFFER_FORMAT_R8G8B8A8_UNORM && d.format != AHARDWAREBUFFER_FORMAT_R8G8B8X8_UNORM && d.format != 5)) {
        if (d.width * d.height >= 320 * 180 && A.odd_format != (int)d.format) {
            A.odd_format = (int)d.format;
            note("the game's buffers have format %u (%u layers), which the picture part does not read", d.format, d.layers);
        }
        return -1;
    }
    *w = (int)d.width;
    *h = (int)d.height;
    return 0;
}

/* ---- what the daemon gets instead of Android's functions ---- */

static void hk_set_buffer(void *txn, void *layer, AHardwareBuffer *buffer, int fence) { f7fg_hook_set_buffer(txn, layer, (f7fg_buffer *)buffer, fence); }
static void hk_set_on_complete(void *txn, void *context, void (*cb)(void *, void *)) { f7fg_hook_set_on_complete(txn, context, (f7fg_on_complete)cb); }
static void hk_apply(void *txn) { f7fg_hook_apply(txn); }
static void hk_delete(void *txn) { f7fg_hook_delete(txn); }
static void hk_layer_release(void *layer)
{
    f7fg_hook_layer_release(layer);
    A.layer_release(layer);
}

static void *daemon_dlsym(void *handle, const char *name)
{
    void *real = dlsym(handle, name);
    if (!real || !name || !A.installed) return real;
    if (!strcmp(name, "ASurfaceTransaction_setBuffer")) { A.taken |= 1u; return (void *)hk_set_buffer; }
    if (!strcmp(name, "ASurfaceTransaction_setOnComplete")) { A.taken |= 2u; return (void *)hk_set_on_complete; }
    if (!strcmp(name, "ASurfaceTransaction_apply")) { A.taken |= 4u; return (void *)hk_apply; }
    if (!strcmp(name, "ASurfaceTransaction_delete")) { A.taken |= 8u; return (void *)hk_delete; }
    if (!strcmp(name, "ASurfaceControl_release")) { A.taken |= 16u; return (void *)hk_layer_release; }
    return real;
}

/* ---- JNI: app.gamenative.f7.F7Fg ---- */

/*
 * Returns the number of import slots redirected (1 on GameNative c1dc119's daemon), 0 when the daemon is not
 * loaded or looks different, and a negative number when Android lacks a function this needs.
 */
JNIEXPORT jint JNICALL Java_app_gamenative_f7_F7Fg_nativeInstall(JNIEnv *env, jclass cls)
{
    static const f7fg_ops ops = {
        op_txn_create, op_txn_delete, op_txn_apply, op_txn_set_buffer, op_txn_set_on_complete, op_latch_time,
        op_buffer_acquire, op_buffer_release, op_buffer_describe, now_ns, op_close_fd, op_generate, op_generator_reset, op_log,
    };
    void *android;
    int slots;

    (void)env;
    (void)cls;
    if (A.installed) return 1;
    android = dlopen("libandroid.so", RTLD_NOW);
    if (!android) return -1;
    A.txn_create = (void *(*)(void))dlsym(android, "ASurfaceTransaction_create");
    A.txn_delete = (void (*)(void *))dlsym(android, "ASurfaceTransaction_delete");
    A.txn_apply = (void (*)(void *))dlsym(android, "ASurfaceTransaction_apply");
    A.txn_set_buffer = (void (*)(void *, void *, AHardwareBuffer *, int))dlsym(android, "ASurfaceTransaction_setBuffer");
    A.txn_set_on_complete = (void (*)(void *, void *, void (*)(void *, void *)))dlsym(android, "ASurfaceTransaction_setOnComplete");
    A.stats_latch_time = (int64_t (*)(void *))dlsym(android, "ASurfaceTransactionStats_getLatchTime");
    A.layer_release = (void (*)(void *))dlsym(android, "ASurfaceControl_release");
    A.buffer_id = (int (*)(const AHardwareBuffer *, uint64_t *))dlsym(android, "AHardwareBuffer_getId");
    if (!A.txn_create || !A.txn_delete || !A.txn_apply || !A.txn_set_buffer || !A.txn_set_on_complete || !A.layer_release) return -2;

    f7fg_present_init(&ops);
    dlopen(DAEMON_LIBRARY, RTLD_NOW); /* the app has loaded it already: this only makes sure */
    slots = f7fg_hook_import(DAEMON_LIBRARY, "dlsym", (void *)daemon_dlsym);
    if (slots > 0) A.installed = 1;
    __android_log_print(ANDROID_LOG_INFO, TAG, "install: %d import slot(s) of %s redirected", slots, DAEMON_LIBRARY);
    return slots;
}

JNIEXPORT void JNICALL Java_app_gamenative_f7_F7Fg_nativeConfigure(JNIEnv *env, jclass cls, jboolean enabled, jint min_gap_ms, jint max_gap_ms, jint debug)
{
    (void)env;
    (void)cls;
    A.debug = debug;
    pthread_mutex_lock(&A.note_lock);
    A.note[0] = 0;
    pthread_mutex_unlock(&A.note_lock);
    A.core_failed_w = A.core_failed_h = 0;
    A.samples = A.cut_samples = 0;
    pthread_mutex_lock(&A.probe_lock);
    memset(&A.probe, 0, sizeof(A.probe));
    memset(&A.probe_line, 0, sizeof(A.probe_line));
    pthread_mutex_unlock(&A.probe_lock);
    A.gpu.count = A.gpu.disjoint = 0;
    A.gpu.avg_ms = A.gpu.max_ms = 0.0;
    f7fg_present_configure(enabled ? 1 : 0, min_gap_ms, max_gap_ms);
    f7fg_present_counts(&A.last);
    A.last_ns = now_ns();
}

/* One line for the trace: the rates since the last call, the timing, and the last problem if there was one. */
JNIEXPORT jstring JNICALL Java_app_gamenative_f7_F7Fg_nativeStats(JNIEnv *env, jclass cls)
{
    f7fg_counts c;
    static const char *const region[9] = { "top left", "top centre", "top right", "middle left", "centre", "middle right",
                                           "bottom left", "bottom centre", "bottom right" };
    char line[2720], problem[260] = "", quality[160] = "", gpu[120] = "", accuracy[840] = "", tune[220] = "";
    struct probe_sums ps;
    int64_t now = now_ns();
    double seconds;

    (void)cls;
    f7fg_present_counts(&c);
    seconds = A.last_ns ? (double)(now - A.last_ns) / 1e9 : 0.0;
    if (seconds < 0.001) seconds = 0.001;
    pthread_mutex_lock(&A.note_lock);
    if (A.note[0]) snprintf(problem, sizeof(problem), "; last problem: %s", A.note);
    pthread_mutex_unlock(&A.note_lock);
    if (A.hold_gap_ms > 0)
        snprintf(tune, sizeof(tune), "; goal a new frame every %s; held while the game is under %.0f fps: %s, %llu game frames passed as they are for it",
                 c.pace > 1 ? "second refresh" : "refresh", 1000.0 / (double)A.hold_gap_ms, c.slow ? "held now" : "not held now",
                 (unsigned long long)(c.held_slow - A.last.held_slow));
    else
        snprintf(tune, sizeof(tune), "; goal a new frame every %s; no floor", c.pace > 1 ? "second refresh" : "refresh");
    if (A.samples)
        snprintf(quality, sizeof(quality), "; match error %.3f, badly matching blocks %.0f %%, taken for a cut %u of %u sampled",
                 (double)A.err_avg, (double)A.bad_avg * 100.0, A.cut_samples, A.samples);
    if (A.gpu.count)
        snprintf(gpu, sizeof(gpu), "; GPU %.2f ms per in-between frame (worst %.2f, %u sampled, %u voided by clock changes)",
                 A.gpu.avg_ms, A.gpu.max_ms, A.gpu.count, A.gpu.disjoint);
    else if (!A.gpu.ok && A.gpu.tried)
        snprintf(gpu, sizeof(gpu), "; GPU time not measurable here (no timer query)");
    pthread_mutex_lock(&A.probe_lock);
    ps = A.probe_line;
    memset(&A.probe_line, 0, sizeof(A.probe_line));
    pthread_mutex_unlock(&A.probe_lock);
    if (ps.n) {
        double n = (double)ps.n;
        int i, top = 0;
        for (i = 1; i < 9; i++) if (ps.region[i] > ps.region[top]) top = i;
        snprintf(accuracy, sizeof(accuracy),
                 "; accuracy, %u checks since the last line (a real game frame made again from its two neighbours and compared; that is twice the "
                 "motion of a frame shown, so harsher): off by %.2f %% of full brightness on average (a plain mix %.2f %%), worst areas %.1f %%, "
                 "%.1f %% of the picture clearly wrong (worst check %.1f %%): whole areas lost (too fast or too busy for the search) %.1f %%, edges of moving things or "
                 "vectors that wobble %.1f %%, wrong match %.1f %%, appeared or hidden %.1f %%; worst most often %s; in the frames shown "
                 "%.1f %% of the picture moved at the search's reach",
                 ps.n, ps.error / n * 100.0, ps.mix / n * 100.0, ps.worst / n * 100.0, ps.wrong / n * 100.0, (double)ps.max_wrong * 100.0,
                 ps.why_fast / n * 100.0, ps.why_edge / n * 100.0, ps.why_match / n * 100.0, ps.why_new / n * 100.0,
                 ps.region[top] ? region[top] : "nowhere", ps.fast_n ? ps.fast / (double)ps.fast_n * 100.0 : 0.0);
    }
    snprintf(line, sizeof(line),
             "%s, stand-ins taken %d of 5: drawn %.1f fps, sent to the screen %.1f fps (in-between %.1f, game frames through the queue %.1f, direct %.1f, "
             "thrown away %.1f, failed %.1f a second); game frames %.1f ms apart, %.2f screen refreshes a game frame (one more %llu times, one fewer %llu), "
             "queued frames %.1f ms apart on screen, refresh %.1f ms (shortest seen %.1f), lead %.1f ms (aim %.1f), "
             "a frame on screen is heard of %.1f ms later; refreshes without a new frame since the last line: "
             "game frame late %llu, game too slow for in-between frames %llu, shown late %llu, frames never seen %llu, queue thrown away %llu times; "
             "%.2f ms of work a frame%s%s%s%s%s",
             c.enabled ? "on" : "off", __builtin_popcount(A.taken),
             (double)(c.frames_in - A.last.frames_in) / seconds,
             (double)((c.generated - A.last.generated) + (c.real_shown - A.last.real_shown) + (c.passed - A.last.passed) + (c.failed - A.last.failed)) / seconds,
             (double)(c.generated - A.last.generated) / seconds, (double)(c.real_shown - A.last.real_shown) / seconds,
             (double)(c.passed - A.last.passed) / seconds, (double)(c.real_dropped - A.last.real_dropped) / seconds,
             (double)(c.failed - A.last.failed) / seconds,
             (double)c.gap_ns / 1e6,
             c.segments > A.last.segments ? (double)(c.steps_sum - A.last.steps_sum) / (double)(c.segments - A.last.segments) : 0.0,
             (unsigned long long)(c.stretched - A.last.stretched), (unsigned long long)(c.shrunk - A.last.shrunk),
             (double)c.spacing_ns / 1e6, (double)c.refresh_ns / 1e6, (double)c.seen_ns / 1e6, (double)c.lead_ns / 1e6, (double)c.target_ns / 1e6,
             (double)c.callback_ns / 1e6,
             (unsigned long long)(c.lost_game_late - A.last.lost_game_late), (unsigned long long)(c.lost_game_slow - A.last.lost_game_slow),
             (unsigned long long)(c.lost_late_show - A.last.lost_late_show), (unsigned long long)(c.lost_unseen - A.last.lost_unseen),
             (unsigned long long)(c.queue_drops - A.last.queue_drops),
             (double)A.work_ns / 1e6, tune, gpu, quality, accuracy, problem);
    A.last = c;
    A.last_ns = now;
    return (*env)->NewStringUTF(env, line);
}

/*
 * The floor and the goal (f7fg_present_tune): generation is held while the game's frames are, smoothed, more than
 * hold_gap_ms apart (0: no floor); pace is the refreshes a shown frame stays up, 1 or 2.
 */
JNIEXPORT void JNICALL Java_app_gamenative_f7_F7Fg_nativeTune(JNIEnv *env, jclass cls, jint hold_gap_ms, jint pace)
{
    (void)env;
    (void)cls;
    A.hold_gap_ms = hold_gap_ms > 0 ? hold_gap_ms : 0;
    f7fg_present_tune(hold_gap_ms, pace);
}

/* The panel's refresh rate as Android states it (Display.getRefreshRate); 0 when not known. */
JNIEXPORT void JNICALL Java_app_gamenative_f7_F7Fg_nativeRefresh(JNIEnv *env, jclass cls, jfloat hz)
{
    (void)env;
    (void)cls;
    f7fg_present_refresh(hz >= 10.0f && hz <= 500.0f ? (int64_t)(1e9 / (double)hz) : 0);
}

/* The frame meter (see f7fg_present.h): measures the game's layer whether generation is on, held or off. */
JNIEXPORT void JNICALL Java_app_gamenative_f7_F7Fg_nativeWatch(JNIEnv *env, jclass cls, jboolean on)
{
    (void)env;
    (void)cls;
    f7fg_present_watch(on ? 1 : 0);
}

/* Holds generation (frames pass straight through) without giving back its memory, for a with and without test in one session. */
JNIEXPORT void JNICALL Java_app_gamenative_f7_F7Fg_nativePause(JNIEnv *env, jclass cls, jboolean paused)
{
    (void)env;
    (void)cls;
    f7fg_present_pause(paused ? 1 : 0);
}

/*
 * The figures of the last window_ms as numbers, in this order (F7Meter.kt reads them by place):
 * 0 on, 1 held, 2 measuring, 3 seconds covered, 4 game frames, 5 drawn fps, 6-9 time between game frames
 * (usual, 95 %, 99 %, longest, ms), 10 frames shown, 11 shown fps, 12-14 time each stayed up (usual, 95 %,
 * longest, ms), 15 share that stayed up the usual time, 16 hitches, 17 GPU ms per in-between frame, 18 share of
 * badly matching blocks, 19 match error, 20-23 totals since the session's start (in-between frames, game frames
 * thrown away, failures, game frames in), 24 how many shown times follow (from place 62 on, oldest first).
 * 25-41, totals since the session's start unless said: 25 game frames that found the queue dry, 26-29 refreshes
 * without a new frame by cause (game frame late, game too slow for in-between frames, shown late, frames never
 * seen), 30 times the queue was thrown away, 31 one more in-between frame than plain, 32 one fewer, 33 game
 * frames that got in-between frames, 34 refreshes given to those, 35 lead now (ms), 36 lead aimed for (ms),
 * 37 one refresh (ms), 38 game frames through the queue, 39 game frames shown directly, 40 how long after a
 * frame reached the screen we heard of it (ms), 41 the shortest time between two frames on screen lately (ms).
 * 42-61, the accuracy check, sums since the session's start: 42 checks, 43 error, 44 a plain mix's error, 45 worst
 * areas' error, 46 share clearly wrong, 47-50 that share by cause (whole areas lost, edges, wrong match, appeared or
 * hidden), 51 samples of the frames shown, 52 the share of their picture at the search's reach, 53-61 where the
 * worst cell was (thirds of the picture, row by row from the top left).
 */
#define METER_HEAD 62
JNIEXPORT jfloatArray JNICALL Java_app_gamenative_f7_F7Fg_nativeMeter(JNIEnv *env, jclass cls, jint window_ms)
{
    static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
    static f7fg_meter m;
    jfloat v[METER_HEAD + F7FG_METER_RECENT];
    jfloatArray out;
    int i, n;

    (void)cls;
    pthread_mutex_lock(&lock);
    f7fg_present_meter(window_ms, &m);
    v[0] = (jfloat)m.enabled;
    v[1] = (jfloat)m.paused;
    v[2] = (jfloat)m.watching;
    v[3] = (jfloat)m.seconds;
    v[4] = (jfloat)m.drawn_n;
    v[5] = (jfloat)m.drawn_fps;
    v[6] = (jfloat)m.gap_p50;
    v[7] = (jfloat)m.gap_p95;
    v[8] = (jfloat)m.gap_p99;
    v[9] = (jfloat)m.gap_max;
    v[10] = (jfloat)m.shown_n;
    v[11] = (jfloat)m.shown_fps;
    v[12] = (jfloat)m.shown_p50;
    v[13] = (jfloat)m.shown_p95;
    v[14] = (jfloat)m.shown_max;
    v[15] = (jfloat)m.even;
    v[16] = (jfloat)m.hitches;
    v[17] = A.gpu.count ? (jfloat)A.gpu.avg_ms : 0.0f;
    v[18] = A.samples ? A.bad_avg : 0.0f;
    v[19] = A.samples ? A.err_avg : 0.0f;
    v[20] = (jfloat)m.counts.generated;
    v[21] = (jfloat)m.counts.real_dropped;
    v[22] = (jfloat)m.counts.failed;
    v[23] = (jfloat)m.counts.frames_in;
    n = m.recent_n;
    v[24] = (jfloat)n;
    v[25] = (jfloat)m.counts.underruns;
    v[26] = (jfloat)m.counts.lost_game_late;
    v[27] = (jfloat)m.counts.lost_game_slow;
    v[28] = (jfloat)m.counts.lost_late_show;
    v[29] = (jfloat)m.counts.lost_unseen;
    v[30] = (jfloat)m.counts.queue_drops;
    v[31] = (jfloat)m.counts.stretched;
    v[32] = (jfloat)m.counts.shrunk;
    v[33] = (jfloat)m.counts.segments;
    v[34] = (jfloat)m.counts.steps_sum;
    v[35] = (jfloat)((double)m.counts.lead_ns / 1e6);
    v[36] = (jfloat)((double)m.counts.target_ns / 1e6);
    v[37] = (jfloat)((double)m.counts.refresh_ns / 1e6);
    v[38] = (jfloat)m.counts.real_shown;
    v[39] = (jfloat)m.counts.passed;
    v[40] = (jfloat)((double)m.counts.callback_ns / 1e6);
    v[41] = (jfloat)((double)m.counts.seen_ns / 1e6);
    {
        struct probe_sums ps;
        pthread_mutex_lock(&A.probe_lock);
        ps = A.probe;
        pthread_mutex_unlock(&A.probe_lock);
        v[42] = (jfloat)ps.n;
        v[43] = (jfloat)ps.error;
        v[44] = (jfloat)ps.mix;
        v[45] = (jfloat)ps.worst;
        v[46] = (jfloat)ps.wrong;
        v[47] = (jfloat)ps.why_fast;
        v[48] = (jfloat)ps.why_edge;
        v[49] = (jfloat)ps.why_match;
        v[50] = (jfloat)ps.why_new;
        v[51] = (jfloat)ps.fast_n;
        v[52] = (jfloat)ps.fast;
        for (i = 0; i < 9; i++) v[53 + i] = (jfloat)ps.region[i];
    }
    for (i = 0; i < n; i++) v[METER_HEAD + i] = m.recent[i];
    pthread_mutex_unlock(&lock);
    out = (*env)->NewFloatArray(env, METER_HEAD + n);
    if (out) (*env)->SetFloatArrayRegion(env, out, 0, METER_HEAD + n, v);
    return out;
}
