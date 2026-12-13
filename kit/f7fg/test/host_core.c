/*
 * Runs the picture part of F7 frame generation on a desktop (Mesa's software OpenGL ES, no window), for tests.
 *   host_core WIDTH HEIGHT earlier.rgba later.rgba out.rgba [debug] [t]
 * The .rgba files are raw 8-bit RGBA, row 0 first.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#include <EGL/egl.h>
#include <EGL/eglext.h>
#include <GLES3/gl3.h>

#include "../src/f7fg_core.h"

static unsigned char *load(const char *path, size_t n)
{
    FILE *f = fopen(path, "rb");
    unsigned char *p = malloc(n);
    if (!f || !p || fread(p, 1, n, f) != n) { fprintf(stderr, "cannot read %s\n", path); exit(2); }
    fclose(f);
    return p;
}

static GLuint upload(const unsigned char *px, int w, int h)
{
    GLuint t;
    glGenTextures(1, &t);
    glBindTexture(GL_TEXTURE_2D, t);
    glTexStorage2D(GL_TEXTURE_2D, 1, GL_RGBA8, w, h);
    glTexSubImage2D(GL_TEXTURE_2D, 0, 0, 0, w, h, GL_RGBA, GL_UNSIGNED_BYTE, px);
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR);
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR);
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_CLAMP_TO_EDGE);
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE);
    return t;
}

static double now_ms(void)
{
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec * 1e3 + ts.tv_nsec / 1e6;
}

int main(int argc, char **argv)
{
    static const EGLint cfg_attr[] = { EGL_SURFACE_TYPE, EGL_PBUFFER_BIT, EGL_RENDERABLE_TYPE, EGL_OPENGL_ES3_BIT, EGL_NONE };
    static const EGLint ctx_attr[] = { EGL_CONTEXT_CLIENT_VERSION, 3, EGL_NONE };
    EGLDisplay dpy;
    EGLConfig cfg;
    EGLContext ctx;
    EGLint n = 0;
    int w, h;
    size_t bytes;
    unsigned char *a, *b, *out;
    GLuint ta, tb, to, fbo;
    f7fg_core *core;
    f7fg_params params;
    char err[600];
    double t0, t1;
    float t = 0.5f;
    FILE *f;

    if (argc < 6) { fprintf(stderr, "usage: %s W H earlier.rgba later.rgba out.rgba [debug] [t] [middle.rgba]\n", argv[0]); return 2; }
    w = atoi(argv[1]);
    h = atoi(argv[2]);
    bytes = (size_t)w * h * 4;
    a = load(argv[3], bytes);
    b = load(argv[4], bytes);
    out = malloc(bytes);

    dpy = eglGetPlatformDisplay(EGL_PLATFORM_SURFACELESS_MESA, EGL_DEFAULT_DISPLAY, NULL);
    if (dpy == EGL_NO_DISPLAY || !eglInitialize(dpy, NULL, NULL)) { fprintf(stderr, "no EGL display\n"); return 3; }
    eglBindAPI(EGL_OPENGL_ES_API);
    if (!eglChooseConfig(dpy, cfg_attr, &cfg, 1, &n) || n < 1) { fprintf(stderr, "no EGL config\n"); return 3; }
    ctx = eglCreateContext(dpy, cfg, EGL_NO_CONTEXT, ctx_attr);
    if (ctx == EGL_NO_CONTEXT || !eglMakeCurrent(dpy, EGL_NO_SURFACE, EGL_NO_SURFACE, ctx)) { fprintf(stderr, "no GLES 3 context\n"); return 3; }

    core = f7fg_core_create(w, h, 0, err, sizeof(err));
    if (!core) { fprintf(stderr, "core: %s\n", err); return 4; }
    f7fg_default_params(&params);
    if (getenv("F7FG_BAD")) params.bad = (float)atof(getenv("F7FG_BAD")); /* for tuning by hand */
    if (getenv("F7FG_CUT")) params.cut = (float)atof(getenv("F7FG_CUT"));
    if (argc > 6) params.debug = atoi(argv[6]);
    if (argc > 7) t = (float)atof(argv[7]);
    f7fg_core_set_params(core, &params);

    ta = upload(a, w, h);
    tb = upload(b, w, h);
    glGenTextures(1, &to);
    glBindTexture(GL_TEXTURE_2D, to);
    glTexStorage2D(GL_TEXTURE_2D, 1, GL_RGBA8, w, h);
    glGenFramebuffers(1, &fbo);
    glBindFramebuffer(GL_FRAMEBUFFER, fbo);
    glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, GL_TEXTURE_2D, to, 0);

    if (f7fg_core_push(core, ta, F7FG_TARGET_2D) || f7fg_core_push(core, tb, F7FG_TARGET_2D)) { fprintf(stderr, "push failed\n"); return 5; }
    glFinish();
    t0 = now_ms();
    if (f7fg_core_interpolate(core, fbo, t)) { fprintf(stderr, "interpolate failed (GL error 0x%x)\n", glGetError()); return 5; }
    glFinish();
    t1 = now_ms();

    glBindFramebuffer(GL_FRAMEBUFFER, fbo);
    glPixelStorei(GL_PACK_ALIGNMENT, 1);
    glReadPixels(0, 0, w, h, GL_RGBA, GL_UNSIGNED_BYTE, out);
    f = fopen(argv[5], "wb");
    if (!f || fwrite(out, 1, bytes, f) != bytes) { fprintf(stderr, "cannot write %s\n", argv[5]); return 6; }
    fclose(f);
    {
        /* A second frame from the same pair uses the search of the first: it must come out the same. And the
           copy of the later frame must be that frame. */
        unsigned char *again = malloc(bytes);
        size_t i, differ = 0;
        if (!again) return 7;
        if (f7fg_core_interpolate(core, fbo, t)) { fprintf(stderr, "second interpolate failed\n"); return 5; }
        glBindFramebuffer(GL_FRAMEBUFFER, fbo);
        glReadPixels(0, 0, w, h, GL_RGBA, GL_UNSIGNED_BYTE, again);
        for (i = 0; i < bytes; i++) if (i % 4 != 3 && abs((int)again[i] - (int)out[i]) > 1) differ++;
        if (differ) { fprintf(stderr, "a second frame from the same pair differs in %zu values\n", differ); return 8; }
        if (f7fg_core_copy(core, fbo)) { fprintf(stderr, "copy failed\n"); return 5; }
        glBindFramebuffer(GL_FRAMEBUFFER, fbo);
        glReadPixels(0, 0, w, h, GL_RGBA, GL_UNSIGNED_BYTE, again);
        for (i = 0, differ = 0; i < bytes; i++) if (i % 4 != 3 && abs((int)again[i] - (int)b[i]) > 1) differ++;
        if (differ) { fprintf(stderr, "the copy of the later frame differs from it in %zu values\n", differ); return 9; }
        free(again);
    }
    {
        float bad = 0.0f, mean = f7fg_core_last_error(core, &bad);
        printf("error %.4f bad %.2f | %s | %s | interpolate %.1f ms\n", mean, bad, (const char *)glGetString(GL_RENDERER),
               (const char *)glGetString(GL_VERSION), t1 - t0);
    }
    if (argc > 8) {
        /* The check: with the real middle frame stored between the two, it must measure the frame made above. */
        unsigned char *mid = load(argv[8], bytes);
        GLuint tm;
        f7fg_probe pr;
        if (!mid) { fprintf(stderr, "cannot read %s\n", argv[8]); return 3; }
        tm = upload(mid, w, h);
        f7fg_core_reset(core);
        if (f7fg_core_probe(core) != -1) { fprintf(stderr, "the check ran without three frames\n"); return 10; }
        if (f7fg_core_push(core, ta, F7FG_TARGET_2D) || f7fg_core_push(core, tm, F7FG_TARGET_2D) || f7fg_core_push(core, tb, F7FG_TARGET_2D)) return 5;
        if (f7fg_core_probe(core) || f7fg_core_probe_read(core, &pr)) { fprintf(stderr, "the check failed (GL error 0x%x)\n", glGetError()); return 10; }
        printf("probe error %.5f mix %.5f worst %.5f wrong %.4f fast %.4f why %.4f %.4f %.4f %.4f at %.3f %.3f\n",
               pr.error, pr.error_mix, pr.worst, pr.wrong, pr.fast, pr.why_fast, pr.why_edge, pr.why_match, pr.why_new, pr.worst_x, pr.worst_y);
        /* After the check an in-between frame of the newest pair must still come out right: same as a fresh search. */
        if (f7fg_core_interpolate(core, fbo, t)) return 5;
    }
    f7fg_core_destroy(core);
    return 0;
}
