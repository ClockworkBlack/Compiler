/*
 * Tests the timing part of F7 frame generation on a desktop: this file plays the display daemon (which builds
 * transactions) and Android (which applies them and reports them on screen), with stand-ins for the buffers.
 * Build with -fsanitize=address,undefined: a wrapper freed twice or a leak fails the run.
 */
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "../src/f7fg_present.h"

/* ---- stand-ins ---- */

struct f7fg_buffer { int id, w, h, refs, bad_format; };
struct f7fg_layer { int id; };
struct f7fg_done { int64_t latch; };
#define MAX_CB 4
struct f7fg_txn {
    f7fg_layer *layer;
    f7fg_buffer *buffer;
    int fence, has_buffer, n_cb;
    struct { void *ctx; f7fg_on_complete cb; } cbs[MAX_CB];
};

/* What "Android" was asked to show, in order, and the callbacks it still owes. */
#define MAX_SHOWN 64
static struct { int buffer_id; int n_cb; struct { void *ctx; f7fg_on_complete cb; } cbs[MAX_CB]; int done; } shown[MAX_SHOWN];
static int n_shown;
static int open_fences, live_txns;
static int64_t clock_ns;
static int generate_fails;
static int daemon_callbacks;
static int generator_frames; /* frames the picture part holds */
static f7fg_buffer between = { 1000, 1280, 720, 1, 0 };
static int between_of[2]; /* the two frames the last in-between frame was made of */
static int last_stored = -1, prev_stored = -1;

static f7fg_txn *m_create(void) { live_txns++; return calloc(1, sizeof(f7fg_txn)); }
static void m_delete(f7fg_txn *t) { live_txns--; free(t); }
static void m_set_buffer(f7fg_txn *t, f7fg_layer *l, f7fg_buffer *b, int fence)
{
    if (t->has_buffer && t->fence >= 0) open_fences--; /* replaced before apply */
    t->layer = l; t->buffer = b; t->fence = fence; t->has_buffer = 1;
}
static void m_set_on_complete(f7fg_txn *t, void *ctx, f7fg_on_complete cb)
{
    assert(t->n_cb < MAX_CB);
    t->cbs[t->n_cb].ctx = ctx; t->cbs[t->n_cb].cb = cb; t->n_cb++;
}
static void m_apply(f7fg_txn *t)
{
    int i;
    assert(n_shown < MAX_SHOWN);
    shown[n_shown].buffer_id = t->has_buffer && t->buffer ? t->buffer->id : -1;
    shown[n_shown].n_cb = t->n_cb;
    for (i = 0; i < t->n_cb; i++) { shown[n_shown].cbs[i].ctx = t->cbs[i].ctx; shown[n_shown].cbs[i].cb = t->cbs[i].cb; }
    shown[n_shown].done = 0;
    n_shown++;
    if (t->has_buffer && t->fence >= 0) open_fences--; /* the system takes the fence */
    t->has_buffer = 0; t->n_cb = 0;
}
static int64_t m_latch(f7fg_done *d) { return d->latch; }
static void m_acquire(f7fg_buffer *b) { b->refs++; }
static void m_release(f7fg_buffer *b) { assert(b->refs > 0); b->refs--; }
static int m_describe(f7fg_buffer *b, int *w, int *h) { if (b->bad_format) return -1; *w = b->w; *h = b->h; return 0; }
static int64_t m_now(void) { return clock_ns; }
static void m_close(int fd) { assert(fd >= 0); open_fences--; }
static int m_generate(f7fg_buffer *in, int in_fence, int w, int h, int interpolate, f7fg_buffer **out, int *out_fence)
{
    (void)in_fence; (void)w; (void)h;
    if (generate_fails) return -1;
    prev_stored = last_stored;
    last_stored = in->id;
    if (generator_frames < 2) generator_frames++;
    *out = NULL; *out_fence = -1;
    if (interpolate) {
        assert(generator_frames == 2);
        between_of[0] = prev_stored; between_of[1] = last_stored;
        *out = &between;
    }
    return 0;
}
static void m_reset(int release) { (void)release; generator_frames = 0; last_stored = prev_stored = -1; }
static void m_log(const char *line) { printf("    log: %s\n", line); }

static int64_t last_present_time;
static int64_t last_present_delta; /* the time asked, less the clock when asked: during a latch, the latch time */
static void m_present_time(f7fg_txn *t, int64_t when) { (void)t; last_present_time = when; last_present_delta = when - clock_ns; }

static const f7fg_ops OPS = { m_create, m_delete, m_apply, m_set_buffer, m_set_on_complete, m_latch, m_acquire, m_release,
                              m_describe, m_now, m_close, m_generate, m_reset, m_log, m_present_time };

/* ---- the daemon and Android ---- */

#define FRAME_NS 33333333LL
#define REFRESH_NS 16666667LL

static void daemon_cb(void *ctx, f7fg_done *stats) { (void)stats; daemon_callbacks++; *(int *)ctx += 1; }

static int cb_hits[64];

/* The daemon shows one frame: its own transaction with a completion callback, as the real one does. */
static void daemon_frame(f7fg_layer *layer, f7fg_buffer *b, int with_fence, int frame_no)
{
    f7fg_txn *t = m_create();
    int fence = -1;
    if (with_fence) { fence = 100 + frame_no; open_fences++; }
    f7fg_hook_set_on_complete(t, &cb_hits[frame_no], daemon_cb);
    f7fg_hook_set_buffer(t, layer, b, fence);
    f7fg_hook_apply(t);
    f7fg_hook_delete(t);
}

/* Android reports every transaction it has not reported yet as on screen, oldest first. */
static void android_latch(void)
{
    int i, k;
    for (i = 0; i < n_shown; i++) {
        if (shown[i].done) continue;
        shown[i].done = 1;
        for (k = 0; k < shown[i].n_cb; k++) {
            f7fg_done d = { clock_ns };
            shown[i].cbs[k].cb(shown[i].cbs[k].ctx, &d);
        }
        clock_ns += REFRESH_NS;
    }
}

static int64_t t0 = 1000000000LL;

/* A new test starts well after the last one, so no test sees the other's frames as recent. */
static void reset_world(void)
{
    t0 += 10000000000LL;
    clock_ns = t0;
    n_shown = 0; open_fences = 0; generate_fails = 0; daemon_callbacks = 0;
    memset(cb_hits, 0, sizeof(cb_hits));
    f7fg_present_configure(0, 22, 80);
    f7fg_present_configure(1, 22, 80);
}

static void expect_shown(const char *test, const int *ids, int n)
{
    int i, ok = n == n_shown;
    for (i = 0; ok && i < n; i++) ok = shown[i].buffer_id == ids[i];
    if (!ok) {
        printf("FAIL %s: shown", test);
        for (i = 0; i < n_shown; i++) printf(" %d", shown[i].buffer_id);
        printf("; expected");
        for (i = 0; i < n; i++) printf(" %d", ids[i]);
        printf("\n");
        exit(1);
    }
}

#define CHECK(cond, test) do { if (!(cond)) { printf("FAIL %s: %s (line %d)\n", test, #cond, __LINE__); exit(1); } } while (0)

int main(void)
{
    f7fg_layer game = { 1 }, pointer = { 2 };
    f7fg_buffer f[8];
    f7fg_buffer small = { 50, 64, 64, 1, 0 };
    f7fg_counts c;
    int i;

    for (i = 0; i < 8; i++) { f[i].id = i + 1; f[i].w = 1280; f[i].h = 720; f[i].refs = 1; f[i].bad_format = 0; }
    f7fg_present_init(&OPS);

    /* 1. A steady 30 fps: frame, then for each next frame its in-between frame and the frame itself. */
    {
        static const int want[] = { 1, 1000, 2, 1000, 3, 1000, 4 };
        reset_world();
        for (i = 0; i < 4; i++) {
            clock_ns = t0 + i * FRAME_NS;
            daemon_frame(&game, &f[i], i % 2, i);
            if (i > 0) CHECK(between_of[0] == i && between_of[1] == i + 1, "steady");
            android_latch(); /* the daemon's transaction reaches the screen: the game frame follows */
            android_latch();
        }
        expect_shown("steady", want, 7);
        CHECK(daemon_callbacks == 4, "steady");
        for (i = 0; i < 4; i++) CHECK(cb_hits[i] == 1 && f[i].refs == 1, "steady");
        CHECK(open_fences == 0 && live_txns == 0, "steady");
        f7fg_present_counts(&c);
        CHECK(c.generated == 3 && c.real_shown == 3 && c.real_dropped == 0 && c.passed == 1, "steady");
        CHECK(c.spacing_ns > 16000000 && c.spacing_ns < 17000000, "steady");
        /* the game frame is asked for half a frame gap (16.7 ms) after its in-between frame, less 3 ms */
        CHECK(last_present_time > 0, "steady");
        printf("ok   steady 30 fps: in-between frame, then the game frame, in order\n");
    }

    /* 2. The next frame arrives before the in-between frame reached the screen: the waiting game frame is carried
       (shown by the next frame's transaction, in order), and the next frame waits its turn instead. */
    {
        static const int want[] = { 1, 1000, 2, 3 };
        reset_world();
        f7fg_hook_layer_release(&game);
        daemon_frame(&game, &f[0], 0, 0);
        android_latch();
        clock_ns = t0 + FRAME_NS;
        daemon_frame(&game, &f[1], 1, 1); /* shows the in-between frame; frame 2 waits */
        clock_ns = t0 + FRAME_NS + 8000000LL;
        last_present_time = 0;
        daemon_frame(&game, &f[2], 1, 2); /* comes 8 ms later: its transaction shows frame 2, frame 3 waits */
        CHECK(last_present_time > clock_ns, "carried");
        android_latch();                  /* the in-between frame, frame 2, then frame 3 */
        android_latch();
        expect_shown("carried", want, 4);
        CHECK(f[1].refs == 1 && f[2].refs == 1 && open_fences == 0 && live_txns == 0, "carried");
        f7fg_present_counts(&c);
        CHECK(c.real_dropped == 0 && c.carried == 1 && c.real_shown == 1 && c.generated == 1, "carried");
        CHECK(daemon_callbacks == 3, "carried");
        /* the next frame is made from frame 3, which the picture part kept */
        clock_ns = t0 + FRAME_NS + 8000000LL + 75000000LL; /* within the 80 ms that still get an in-between frame */
        daemon_frame(&game, &f[3], 0, 3);
        CHECK(between_of[0] == 3 && between_of[1] == 4, "carried");
        android_latch();
        android_latch();
        printf("ok   a game frame overtaken by the next is shown a refresh later, not dropped\n");
    }

    /* 3. Frames 16 ms apart (a 60 fps game) pass straight through. */
    {
        static const int want[] = { 1, 2, 3 };
        reset_world();
        f7fg_hook_layer_release(&game);
        for (i = 0; i < 3; i++) { clock_ns = t0 + i * REFRESH_NS; daemon_frame(&game, &f[i], 1, i); android_latch(); }
        expect_shown("fast", want, 3);
        CHECK(open_fences == 0, "fast");
        printf("ok   frames closer than the minimum gap pass through\n");
    }

    /* 4. The pointer's small plane passes untouched and does not disturb the game's stream. */
    {
        static const int want[] = { 1, 50, 1000, 2 };
        reset_world();
        f7fg_hook_layer_release(&game);
        daemon_frame(&game, &f[0], 0, 0);
        android_latch();
        clock_ns = t0 + REFRESH_NS;
        daemon_frame(&pointer, &small, 0, 5);
        android_latch();
        clock_ns = t0 + FRAME_NS;
        daemon_frame(&game, &f[1], 0, 1);
        android_latch();
        android_latch();
        expect_shown("pointer", want, 4);
        printf("ok   a small plane beside the game's layer passes untouched\n");
    }

    /* 5. The layer is released while a game frame waits: the frame is dropped and never shown on the dead layer. */
    {
        static const int want[] = { 1, 1000 };
        reset_world();
        f7fg_hook_layer_release(&game);
        daemon_frame(&game, &f[0], 0, 0);
        android_latch();
        clock_ns = t0 + FRAME_NS;
        daemon_frame(&game, &f[1], 1, 1);
        f7fg_hook_layer_release(&game);
        android_latch();
        android_latch();
        expect_shown("release", want, 2);
        CHECK(f[1].refs == 1 && open_fences == 0, "release");
        printf("ok   a released layer gets no late frame\n");
    }

    /* 6. A transaction that is deleted without being applied: nothing is shown, nothing leaks. */
    {
        f7fg_txn *t;
        reset_world();
        f7fg_hook_layer_release(&game);
        daemon_frame(&game, &f[0], 0, 0);
        android_latch();
        clock_ns = t0 + FRAME_NS;
        t = m_create();
        open_fences++;
        f7fg_hook_set_on_complete(t, &cb_hits[1], daemon_cb);
        f7fg_hook_set_buffer(t, &game, &f[1], 101);
        f7fg_hook_delete(t);
        CHECK(n_shown == 1 && f[1].refs == 1 && open_fences == 0 && cb_hits[1] == 0, "unapplied");
        printf("ok   an unapplied transaction leaves nothing behind\n");
    }

    /* 7. The picture part fails: frames pass through; five failures in a row switch generation off. */
    {
        static const int want[] = { 1, 2, 3, 4, 5, 6, 7 };
        reset_world();
        f7fg_hook_layer_release(&game);
        generate_fails = 1;
        for (i = 0; i < 7; i++) { clock_ns = t0 + i * FRAME_NS; daemon_frame(&game, &f[i], 1, i); android_latch(); }
        expect_shown("failing", want, 7);
        f7fg_present_counts(&c);
        CHECK(!c.enabled && open_fences == 0, "failing");
        printf("ok   a failing picture part passes frames through and switches generation off\n");
    }

    /* 8. A buffer format the picture part cannot read passes through and restarts the stream. */
    {
        static const int want[] = { 1, 2, 3, 1000, 4 };
        reset_world();
        f7fg_hook_layer_release(&game);
        daemon_frame(&game, &f[0], 0, 0); android_latch();
        f[1].bad_format = 1;
        clock_ns = t0 + FRAME_NS;
        daemon_frame(&game, &f[1], 0, 1); android_latch();
        f[1].bad_format = 0;
        clock_ns = t0 + 2 * FRAME_NS;
        daemon_frame(&game, &f[2], 0, 2); android_latch();
        clock_ns = t0 + 3 * FRAME_NS;
        daemon_frame(&game, &f[3], 0, 3); android_latch(); android_latch();
        expect_shown("format", want, 5);
        printf("ok   an unreadable buffer passes through and the stream starts again\n");
    }

    /* 9. Switched off: everything passes through and no state is kept. */
    {
        static const int want[] = { 1, 2 };
        reset_world();
        f7fg_present_configure(0, 22, 80);
        daemon_frame(&game, &f[0], 1, 0); android_latch();
        clock_ns = t0 + FRAME_NS;
        daemon_frame(&game, &f[1], 1, 1); android_latch();
        expect_shown("off", want, 2);
        CHECK(open_fences == 0 && live_txns == 0, "off");
        printf("ok   switched off, every frame passes through\n");
    }

    /* 10. The meter with generation off: every frame passes in order, and both rates read the game's 30. */
    {
        static const int want[] = { 1, 2, 3, 4, 5, 6, 7, 8 };
        f7fg_meter m;
        reset_world();
        f7fg_hook_layer_release(&game);
        f7fg_present_configure(0, 22, 80);
        f7fg_present_watch(1);
        for (i = 0; i < 8; i++) { clock_ns = t0 + i * FRAME_NS; daemon_frame(&game, &f[i], i % 2, i); android_latch(); }
        expect_shown("meter off", want, 8);
        clock_ns = t0 + 8 * FRAME_NS;
        f7fg_present_meter(30000, &m);
        CHECK(!m.enabled && m.watching && m.drawn_n == 7 && m.shown_n == 7, "meter off");
        CHECK(m.gap_p50 > 33.0 && m.gap_p50 < 33.7 && m.shown_p50 > 33.0 && m.shown_p50 < 33.7, "meter off");
        CHECK(m.drawn_fps > 25.0 && m.drawn_fps < 31.0 && m.shown_fps > 25.0 && m.shown_fps < 31.0, "meter off");
        CHECK(m.even > 0.99 && m.hitches == 0 && m.recent_n == 7 && m.counts.generated == 0, "meter off");
        CHECK(daemon_callbacks == 8 && open_fences == 0 && live_txns == 0, "meter off");
        for (i = 0; i < 8; i++) CHECK(f[i].refs == 1, "meter off");
        printf("ok   the meter with generation off: frames pass in order, drawn and shown both read 30\n");
    }

    /* 11. The meter with generation on: the game draws 30, the screen gets 60; a late frame counts as a hitch. */
    {
        f7fg_meter m;
        reset_world();
        f7fg_hook_layer_release(&game);
        f7fg_present_watch(0); /* empties the meter */
        f7fg_present_watch(1);
        for (i = 0; i < 8; i++) {
            clock_ns = t0 + i * FRAME_NS + (i >= 6 ? FRAME_NS / 2 : 0); /* the seventh frame comes half a frame late */
            daemon_frame(&game, &f[i], 0, i);
            android_latch();
            android_latch();
        }
        f7fg_present_meter(30000, &m);
        CHECK(m.enabled && !m.paused && m.drawn_n == 7 && m.shown_n == 14, "meter on");
        CHECK(m.shown_p50 > 16.0 && m.shown_p50 < 17.3 && m.gap_p50 > 33.0 && m.gap_p50 < 33.7, "meter on");
        /* two long ones: the first frame has no in-between frame before the second, and the late frame */
        CHECK(m.hitches == 2 && m.shown_max > 33.0 && m.gap_max > 49.0, "meter on");
        CHECK(m.even > 0.8 && m.even < 1.0 && m.counts.generated == 7, "meter on");
        CHECK(m.recent_n == 14 && m.recent[0] > 33.0f && m.recent[1] > 16.0f && m.recent[1] < 17.3f, "meter on");
        printf("ok   the meter with generation on: 30 drawn, 60 shown, a late frame is a hitch\n");
    }

    /* 12. Held: frames pass straight through and the waiting frame is given back; released, generation goes on. */
    {
        static const int want[] = { 1, 1000, 3, 4, 5, 1000, 6 };
        f7fg_meter m;
        reset_world();
        f7fg_hook_layer_release(&game);
        daemon_frame(&game, &f[0], 0, 0); android_latch();
        clock_ns = t0 + FRAME_NS;
        daemon_frame(&game, &f[1], 1, 1); /* the in-between frame is out; frame 2 waits */
        f7fg_present_pause(1);            /* ... and is given back */
        CHECK(f[1].refs == 1 && open_fences == 0, "held");
        android_latch();
        for (i = 2; i < 4; i++) { clock_ns = t0 + i * FRAME_NS; daemon_frame(&game, &f[i], 1, i); android_latch(); }
        f7fg_present_meter(30000, &m);
        CHECK(m.enabled && m.paused, "held");
        f7fg_present_pause(0);
        clock_ns = t0 + 4 * FRAME_NS;
        daemon_frame(&game, &f[4], 0, 4); android_latch(); /* the first frame after the hold has no partner yet */
        clock_ns = t0 + 5 * FRAME_NS;
        daemon_frame(&game, &f[5], 0, 5); android_latch(); android_latch();
        expect_shown("held", want, 7);
        CHECK(between_of[0] == 5 && between_of[1] == 6, "held");
        CHECK(open_fences == 0 && live_txns == 0, "held");
        for (i = 0; i < 6; i++) CHECK(f[i].refs == 1, "held");
        f7fg_present_watch(0);
        printf("ok   held, frames pass straight through; released, generation goes on\n");
    }

    f7fg_hook_layer_release(&game);
    /* 13. A game at 25 fps (40 ms apart) and at 18 fps (55 ms): the game frame is still asked for one refresh after its
       in-between frame (a quarter refresh early), not two; at 15 fps (66.7 ms) two. */
    {
        static const int64_t gaps[] = { 40000000LL, 55000000LL, 66666667LL };
        static const int want_k[] = { 1, 1, 2 };
        int g;
        for (g = 0; g < 3; g++) {
            reset_world();
            f7fg_hook_layer_release(&game);
            for (i = 0; i < 8; i++) {
                clock_ns = t0 + i * gaps[g];
                last_present_delta = 0;
                daemon_frame(&game, &f[i], 0, i);
                android_latch();
                android_latch();
            }
            CHECK(last_present_delta > (want_k[g] - 1) * REFRESH_NS + REFRESH_NS / 2 &&
                  last_present_delta < want_k[g] * REFRESH_NS, "pace");
        }
        printf("ok   the game frame follows its in-between frame by one refresh up to 58 ms between game frames\n");
    }

    printf("all timing tests passed\n");
    return 0;
}
