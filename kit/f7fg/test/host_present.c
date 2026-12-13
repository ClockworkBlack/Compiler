/*
 * Tests the timing part of F7 frame generation on a desktop. This file plays the three things around it:
 *   - the display daemon, which shows each game frame with a transaction of its own;
 *   - Android, which takes a transaction at the first refresh that comes at least 4 ms after it was applied,
 *     keeps transactions in order, and reports each one a few ms after taking it;
 *   - the picture part, with stand-in buffers that carry the moment of the game they show (pos), so the order
 *     on screen can be checked.
 * The screen is recorded refresh by refresh: a refresh that got no new picture is a repeat, which is what a
 * player sees as a hitch. Build with -fsanitize=address,undefined: a wrapper freed twice or a leak fails the run.
 */
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "../src/f7fg_present.h"

/* ---- stand-ins ---- */

struct f7fg_buffer { int id, w, h, bad_format; double pos; };
struct f7fg_layer { int id; };
struct f7fg_done { int64_t latch; };

#define MAX_CB 4
struct cbs { int n; struct { void *ctx; f7fg_on_complete cb; } c[MAX_CB]; };
struct f7fg_txn {
    f7fg_layer *layer;
    f7fg_buffer *buffer;
    int fence, has_buffer;
    struct cbs cbs;
};

#define REFRESH_NS 16666667LL
#define FRAME_NS 33333333LL
#define DEADLINE_NS 4000000LL

static f7fg_layer game = { 1 }, pointer = { 2 };

/* Transactions applied and not yet taken, oldest first. The picture is noted when the transaction is applied. */
#define MAX_PENDING 64
static struct { f7fg_layer *layer; int has_buffer, id; double pos; int64_t applied_at; struct cbs cbs; } pending[MAX_PENDING];
static int n_pending;

/* Reports on their way back to the app. */
static struct { int64_t at, latch; struct cbs cbs; } reports[MAX_PENDING];
static int n_reports;

/* The screen, one entry a refresh. */
#define MAX_LOG 8192
static struct { int64_t at; int id; double pos; int fresh; } screen[MAX_LOG];
static int n_log;
static int on_game = -1, on_pointer = -1;
static double on_pos;
static int sent_game;   /* buffers ever applied for the game's layer */
static int never_seen;  /* pictures replaced in the refresh they arrived in */

static int open_fences, live_txns, next_fence = 100;
static int64_t clock_ns, next_vsync;
static int64_t vsync_ns = REFRESH_NS;    /* the panel's real refresh */
static int64_t report_delay = 3000000LL; /* how long after taking a frame Android reports it */
static int skip_vsyncs;                  /* Android misses this many refreshes: nothing is taken at them */
static int generate_fails, draw_fails;
static int64_t drawing_takes; /* time goes by inside the picture part, and frames reach the screen meanwhile */
static void run_until(int64_t t);
static int daemon_callbacks;
static int generator_frames;
static double stored_pos[2];
static f7fg_buffer pool[64];
static int pool_next;
static int steps_seen[F7FG_STEPS_MAX + 1];

static f7fg_txn *m_create(void) { live_txns++; return calloc(1, sizeof(f7fg_txn)); }
static void m_delete(f7fg_txn *t)
{
    if (t->has_buffer && t->fence >= 0) open_fences--; /* never applied: the system closes the fence with the transaction */
    live_txns--;
    free(t);
}
static void m_set_buffer(f7fg_txn *t, f7fg_layer *l, f7fg_buffer *b, int fence)
{
    if (t->has_buffer && t->fence >= 0) open_fences--; /* replaced before apply */
    t->layer = l; t->buffer = b; t->fence = fence; t->has_buffer = 1;
}
static void m_set_on_complete(f7fg_txn *t, void *ctx, f7fg_on_complete cb)
{
    assert(t->cbs.n < MAX_CB);
    t->cbs.c[t->cbs.n].ctx = ctx; t->cbs.c[t->cbs.n].cb = cb; t->cbs.n++;
}
static void m_apply(f7fg_txn *t)
{
    assert(n_pending < MAX_PENDING);
    pending[n_pending].layer = t->layer;
    pending[n_pending].has_buffer = t->has_buffer;
    pending[n_pending].id = t->has_buffer && t->buffer ? t->buffer->id : -1;
    pending[n_pending].pos = t->has_buffer && t->buffer ? t->buffer->pos : 0.0;
    pending[n_pending].applied_at = clock_ns;
    pending[n_pending].cbs = t->cbs;
    n_pending++;
    if (t->has_buffer && t->layer == &game) sent_game++;
    if (t->has_buffer && t->fence >= 0) open_fences--; /* the system takes the fence */
    t->has_buffer = 0; t->cbs.n = 0;
}
static int64_t m_latch(f7fg_done *d) { return d->latch; }
static void m_acquire(f7fg_buffer *b) { (void)b; }
static void m_release(f7fg_buffer *b) { (void)b; }
static int m_describe(f7fg_buffer *b, int *w, int *h) { if (b->bad_format) return -1; *w = b->w; *h = b->h; return 0; }
static int64_t m_now(void) { return clock_ns; }
static void m_close(int fd) { assert(fd >= 0); open_fences--; }
static void m_reset(int release) { (void)release; generator_frames = 0; }
static void m_log(const char *line) { printf("    log: %s\n", line); }

static int m_generate(f7fg_buffer *in, int in_fence, int w, int h, int steps, int copy_self, f7fg_buffer **out, int *out_fence)
{
    int i, made = 0;
    (void)in_fence;
    if (generate_fails) return -1;
    stored_pos[0] = stored_pos[1];
    stored_pos[1] = in->pos;
    if (generator_frames < 2) generator_frames++;
    assert(steps >= 1 && steps <= F7FG_STEPS_MAX);
    if (steps > 1) assert(generator_frames == 2);
    steps_seen[steps]++;
    if (drawing_takes) run_until(clock_ns + drawing_takes);
    if (draw_fails) return 0;
    for (i = 1; i < steps + (copy_self ? 1 : 0); i++) {
        f7fg_buffer *b = &pool[pool_next];
        pool_next = (pool_next + 1) % 64;
        b->w = w; b->h = h; b->bad_format = 0;
        if (i < steps) { b->id = 1000; b->pos = stored_pos[0] + (stored_pos[1] - stored_pos[0]) * (double)i / (double)steps; }
        else { b->id = 2000 + in->id; b->pos = in->pos; }
        out[made] = b;
        out_fence[made] = next_fence++;
        open_fences++;
        made++;
    }
    return made;
}

static const f7fg_ops OPS = { m_create, m_delete, m_apply, m_set_buffer, m_set_on_complete, m_latch, m_acquire, m_release,
                              m_describe, m_now, m_close, m_generate, m_reset, m_log };

/* ---- Android ---- */

static void vsync(int64_t v)
{
    int i, ready = 0, changes = 0;

    clock_ns = v;
    if (skip_vsyncs > 0) {
        skip_vsyncs--;
    } else {
        while (ready < n_pending && pending[ready].applied_at <= v - DEADLINE_NS) ready++;
        for (i = 0; i < ready; i++) {
            if (pending[i].has_buffer && pending[i].layer == &game) {
                if (pending[i].id != on_game || pending[i].pos != on_pos) changes++;
                on_game = pending[i].id;
                on_pos = pending[i].pos;
            } else if (pending[i].has_buffer && pending[i].layer == &pointer) {
                on_pointer = pending[i].id;
            }
            assert(n_reports < MAX_PENDING);
            reports[n_reports].at = v + report_delay;
            reports[n_reports].latch = v;
            reports[n_reports].cbs = pending[i].cbs;
            n_reports++;
        }
        memmove(&pending[0], &pending[ready], sizeof(pending[0]) * (size_t)(n_pending - ready));
        n_pending -= ready;
    }
    if (changes > 1) never_seen += changes - 1;
    assert(n_log < MAX_LOG);
    screen[n_log].at = v; screen[n_log].id = on_game; screen[n_log].pos = on_pos; screen[n_log].fresh = changes > 0;
    n_log++;
}

static void report(void)
{
    struct cbs c = reports[0].cbs;
    f7fg_done d = { reports[0].latch };
    int k;

    clock_ns = reports[0].at;
    memmove(&reports[0], &reports[1], sizeof(reports[0]) * (size_t)(n_reports - 1));
    n_reports--;
    for (k = 0; k < c.n; k++) c.c[k].cb(c.c[k].ctx, &d);
}

/* Lets time pass up to `t`: refreshes and reports, each in its turn. */
static void run_until(int64_t t)
{
    for (;;) {
        int64_t r = n_reports ? reports[0].at : INT64_MAX;
        if (r <= next_vsync && r <= t) report();
        else if (next_vsync <= t) { vsync(next_vsync); next_vsync += vsync_ns; }
        else break;
    }
    clock_ns = t;
}

/* ---- the daemon ---- */

static void daemon_cb(void *ctx, f7fg_done *stats) { (void)stats; (void)ctx; daemon_callbacks++; }

static f7fg_buffer swap[8]; /* the game's own buffers, drawn into again and again */
static int frames_sent;

/* The daemon shows one game frame at time `at`: its own transaction with a completion callback, as the real one does. */
static void game_frame(int64_t at, int with_fence)
{
    f7fg_buffer *b = &swap[frames_sent % 8];
    f7fg_txn *t;
    int fence = -1;

    run_until(at);
    frames_sent++;
    b->id = frames_sent; b->pos = (double)frames_sent; b->w = 1280; b->h = 720; b->bad_format = 0;
    t = m_create();
    if (with_fence) { fence = next_fence++; open_fences++; }
    f7fg_hook_set_on_complete(t, NULL, daemon_cb);
    f7fg_hook_set_buffer(t, &game, b, fence);
    f7fg_hook_apply(t);
    f7fg_hook_delete(t);
}

static int64_t t0 = 1000000000LL;

/* A new test starts well after the last one, with nothing on screen; `phase` is how long after a refresh time starts. */
static void reset_world(int64_t phase)
{
    f7fg_hook_layer_release(&game);
    t0 += 20000000000LL;
    next_vsync = t0;
    clock_ns = t0 + phase;
    n_pending = n_reports = 0; n_log = 0; on_game = on_pointer = -1; on_pos = 0.0; sent_game = 0; never_seen = 0;
    open_fences = 0; generate_fails = draw_fails = 0; daemon_callbacks = 0; frames_sent = 0; skip_vsyncs = 0;
    generator_frames = 0;
    report_delay = 3000000LL;
    drawing_takes = 0;
    vsync_ns = REFRESH_NS;
    memset(steps_seen, 0, sizeof(steps_seen));
    f7fg_present_watch(0);
    f7fg_present_refresh(REFRESH_NS);
    f7fg_present_tune(0, 1);
    f7fg_present_configure(0, 22, 100);
    f7fg_present_configure(1, 22, 100);
}

/* The longest and the shortest run of refreshes one picture stayed up, from log entry `from` on, the `tail` last ones left out. */
static void stays(int from, int tail, int *shortest, int *longest)
{
    int i, run = 0, started = 0;
    *shortest = 1 << 30; *longest = 0;
    for (i = from; i < n_log - tail; i++) {
        if (screen[i].fresh) {
            if (started) { if (run < *shortest) *shortest = run; if (run > *longest) *longest = run; }
            started = 1;
            run = 1;
        } else if (started) run++;
    }
}

/* Refreshes from log entry `from` on that got no new picture, the `tail` last ones left out. */
static int repeats(int from, int tail)
{
    int i, n = 0;
    for (i = from; i < n_log - tail; i++) if (!screen[i].fresh) n++;
    return n;
}

/* The game never runs backwards on screen. */
static int in_order(void)
{
    int i;
    for (i = 1; i < n_log; i++) if (screen[i].pos + 1e-9 < screen[i - 1].pos) return 0;
    return 1;
}

/* The largest jump of the game's own time from one refresh to the next, in game frames. */
static double biggest_step(int from, int tail)
{
    double m = 0.0;
    int i;
    for (i = from + 1; i < n_log - tail; i++) if (screen[i].pos - screen[i - 1].pos > m) m = screen[i].pos - screen[i - 1].pos;
    return m;
}

#define TAIL 6 /* play() lets the screen run 100 ms after the last game frame: six refreshes */

/* Plays `n` game frames whose gaps come from `gap(i)`, then lets the screen run 100 ms more. Returns the last frame's time. */
static int64_t play(int n, int64_t (*gap)(int), int64_t start)
{
    int64_t at = start;
    int i;
    for (i = 0; i < n; i++) {
        if (i) at += gap(i);
        game_frame(at, i % 2);
    }
    run_until(at + 100000000LL);
    return at;
}

static int64_t gap30(int i) { (void)i; return FRAME_NS; }
static int64_t gap60(int i) { (void)i; return REFRESH_NS; }
static int64_t gap20(int i) { (void)i; return 50000000LL; }
static int64_t gap25(int i) { (void)i; return 40000000LL; }
static int64_t gap_turns(int i) { return i % 2 ? FRAME_NS : 50000000LL; }
static uint32_t lcg = 12345;
static int64_t gap_uneven(int i) { (void)i; lcg = lcg * 1664525u + 1013904223u; return 24000000LL + (int64_t)((lcg >> 8) % 22000u) * 1000LL; } /* 24 to 46 ms */
static int64_t gap_one_late(int i) { return i == 40 ? 58000000LL : FRAME_NS; }
static int64_t gap_slow(int i) { (void)i; return 8 * REFRESH_NS; } /* 7.5 fps */
static int64_t gap15(int i) { (void)i; return 4 * REFRESH_NS; }
static int64_t gap12(int i) { (void)i; return 5 * REFRESH_NS; }
static int64_t gap_slow_uneven(int i) { (void)i; lcg = lcg * 1664525u + 1013904223u; return 55000000LL + (int64_t)((lcg >> 8) % 40000u) * 1000LL; } /* 55 to 95 ms */
static int64_t gap18(int i) { (void)i; return 55555556LL; }
static int64_t gap_falls(int i) { return i < 90 ? FRAME_NS : i < 180 ? 66666667LL : FRAME_NS; } /* 30 fps, then 15, then 30 again */
static int64_t gap_stall(int i) { return i == 60 ? 900000000LL : FRAME_NS; }
static int64_t gap_pairs(int i) { return i % 2 ? 12000000LL : 54666667LL; } /* two frames close together, then a wait: 30 a second on average */

#define CHECK(cond, test) do { if (!(cond)) { printf("FAIL %s: %s (line %d)\n", test, #cond, __LINE__); exit(1); } } while (0)

static void leak_check(const char *test)
{
    CHECK(open_fences == 0, test);
    CHECK(live_txns == 0, test);
    CHECK(n_pending == 0, test);
}

int main(void)
{
    f7fg_counts c;
    f7fg_meter m;
    int i;

    f7fg_present_init(&OPS);

    /* 1. A steady 30 fps on a 60 Hz screen: one in-between frame a game frame, a new picture every refresh. */
    {
        reset_world(5000000LL);
        play(120, gap30, clock_ns);
        f7fg_present_counts(&c);
        CHECK(in_order(), "steady 30");
        CHECK(repeats(4, TAIL) == 0, "steady 30");
        CHECK(never_seen == 0 && c.lost_unseen == 0, "steady 30");
        CHECK(biggest_step(4, TAIL) < 0.51, "steady 30");
        CHECK(c.generated == 119 && c.real_shown == 119 && c.passed == 1 && c.real_dropped == 0, "steady 30");
        CHECK(steps_seen[2] == 119, "steady 30");
        CHECK(c.spacing_ns > 16000000 && c.spacing_ns < 17400000, "steady 30");
        CHECK(c.lost_game_late == 0 && c.lost_late_show == 0 && c.lost_game_slow == 0 && c.queue_drops == 0, "steady 30");
        CHECK(c.callback_ns > 2000000 && c.callback_ns < 4000000, "steady 30");
        CHECK(daemon_callbacks == 120, "steady 30");
        leak_check("steady 30");
        printf("ok   steady 30 fps: a new picture every refresh, in order, half a game frame at a time\n");
    }

    /* 2. A 60 fps game: every frame passes as it is. */
    {
        reset_world(5000000LL);
        play(60, gap60, clock_ns);
        f7fg_present_counts(&c);
        CHECK(c.generated == 0 && c.passed == 60 && in_order(), "60 fps");
        CHECK(screen[20].id > 0 && screen[20].id < 1000, "60 fps");
        leak_check("60 fps");
        printf("ok   a 60 fps game passes untouched\n");
    }

    /* 3a. A steady 15 and 12 fps (the phone's 23:55 UTC run sat near 15): three and four in-between frames a game
       frame, still a new picture every refresh. */
    {
        reset_world(5000000LL);
        play(60, gap15, clock_ns);
        f7fg_present_counts(&c);
        CHECK(in_order() && never_seen == 0, "steady 15");
        CHECK(repeats(8, TAIL) == 0, "steady 15");
        CHECK(steps_seen[4] >= 58, "steady 15");
        CHECK(biggest_step(8, TAIL) < 0.26, "steady 15");
        CHECK(c.lost_game_slow == 0 && c.queue_drops == 0, "steady 15");
        leak_check("steady 15");
        reset_world(5000000LL);
        play(50, gap12, clock_ns);
        f7fg_present_counts(&c);
        CHECK(in_order() && never_seen == 0, "steady 12");
        CHECK(repeats(10, TAIL) == 0, "steady 12");
        CHECK(steps_seen[5] >= 48, "steady 12");
        CHECK(c.lost_game_slow == 0 && c.queue_drops == 0, "steady 12");
        leak_check("steady 12");
        printf("ok   steady 15 and 12 fps: three and four in-between frames a game frame, a new picture every refresh\n");
    }

    /* 3b. Slow and uneven, 55 to 95 ms apart: nothing dropped, few repeats, every repeat on the books. */
    {
        int late, n;
        reset_world(5000000LL);
        lcg = 777;
        play(300, gap_slow_uneven, clock_ns);
        f7fg_present_counts(&c);
        late = repeats(12, TAIL);
        n = n_log - TAIL - 12;
        CHECK(in_order() && never_seen == 0, "slow uneven");
        CHECK(late * 100 < n * 4, "slow uneven");
        CHECK(c.queue_drops == 0 && c.real_dropped == 0 && c.lost_game_slow == 0, "slow uneven");
        CHECK(c.lost_game_late + c.lost_late_show >= (uint64_t)late, "slow uneven");
        leak_check("slow uneven");
        printf("ok   game frames 55 to 95 ms apart: %d of %d refreshes repeat, none dropped\n", late, n);
    }

    /* 3. A steady 20 fps: two in-between frames a game frame, still a new picture every refresh. */
    {
        reset_world(5000000LL);
        play(80, gap20, clock_ns);
        f7fg_present_counts(&c);
        CHECK(in_order() && never_seen == 0, "steady 20");
        CHECK(repeats(6, TAIL) == 0, "steady 20");
        CHECK(steps_seen[3] >= 78, "steady 20");
        CHECK(biggest_step(6, TAIL) < 0.34, "steady 20");
        leak_check("steady 20");
        printf("ok   steady 20 fps: two in-between frames a game frame, a new picture every refresh\n");
    }

    /* 4. A steady 25 fps, which is 2.4 refreshes a game frame: two or three steps in turn, no repeat. */
    {
        reset_world(5000000LL);
        play(150, gap25, clock_ns);
        f7fg_present_counts(&c);
        CHECK(in_order() && never_seen == 0, "steady 25");
        CHECK(repeats(8, TAIL) <= 1, "steady 25");
        CHECK(steps_seen[2] > 60 && steps_seen[3] > 30, "steady 25");
        leak_check("steady 25");
        printf("ok   steady 25 fps: %d game frames in two steps and %d in three, %d repeats\n", steps_seen[2], steps_seen[3], repeats(8, TAIL));
    }

    /* 5. Game frames 33 and 50 ms apart in turn: one or two in-between frames as each gap needs. */
    {
        reset_world(5000000LL);
        play(120, gap_turns, clock_ns);
        f7fg_present_counts(&c);
        CHECK(in_order() && never_seen == 0, "33 and 50 ms in turn");
        CHECK(repeats(8, TAIL) <= 1, "33 and 50 ms in turn");
        CHECK(steps_seen[2] >= 50 && steps_seen[3] >= 50, "33 and 50 ms in turn");
        leak_check("33 and 50 ms in turn");
        printf("ok   33 and 50 ms in turn: the count follows the gap (%d repeats)\n", repeats(8, TAIL));
    }

    /* 6. Uneven game frames, 24 to 46 ms apart at random: few repeats once the lead is built. */
    {
        int late, n;
        reset_world(5000000LL);
        play(900, gap_uneven, clock_ns);
        f7fg_present_counts(&c);
        late = repeats(120, TAIL);
        n = n_log - TAIL - 120;
        CHECK(in_order(), "uneven");
        CHECK(late * 100 < n * 3, "uneven");
        CHECK(never_seen == 0, "uneven");
        CHECK(c.queue_drops == 0 && c.real_dropped == 0, "uneven");
        CHECK(c.target_ns >= REFRESH_NS / 2 && c.target_ns <= 2 * REFRESH_NS + REFRESH_NS / 4, "uneven");
        CHECK(c.lost_game_late + c.lost_late_show >= (uint64_t)late, "uneven"); /* every repeat has a cause on the books */
        leak_check("uneven");
        printf("ok   game frames 24 to 46 ms apart at random: %d of %d refreshes repeat (%.1f %%), lead aimed for %.1f ms; "
               "one more step %llu times, one fewer %llu; put down to the game's lateness: %llu\n",
               late, n, 100.0 * late / n, (double)c.target_ns / 1e6, (unsigned long long)c.stretched,
               (unsigned long long)c.shrunk, (unsigned long long)c.lost_game_late);
    }

    /* 7. One game frame 25 ms late in a steady 30: a repeat or two, then smooth again, and the game is named as the cause. */
    {
        int all, after = 0;
        reset_world(5000000LL);
        play(120, gap_one_late, clock_ns);
        f7fg_present_counts(&c);
        all = repeats(4, TAIL);
        CHECK(in_order(), "one late frame");
        CHECK(all >= 1 && all <= 2, "one late frame");
        for (i = n_log - TAIL - 60; i < n_log - TAIL; i++) if (!screen[i].fresh) after++;
        CHECK(after == 0, "one late frame");
        CHECK(c.lost_game_late == (uint64_t)all && c.lost_late_show == 0 && c.underruns >= 1 && c.underruns <= 2, "one late frame");
        leak_check("one late frame");
        printf("ok   one late game frame: %d repeats, put down to the game, then a new picture every refresh again\n", all);
    }

    /* 8. Game frames that always come 2 ms before a refresh, too late for it: one repeat, then a refresh in hand. */
    {
        reset_world(REFRESH_NS - 2000000LL);
        play(120, gap30, clock_ns);
        f7fg_present_counts(&c);
        CHECK(in_order(), "just too late");
        CHECK(repeats(3, TAIL) == 1 && repeats(4, TAIL) == 0, "just too late");
        CHECK(c.lost_game_late == 1 && c.lost_late_show == 0, "just too late");
        leak_check("just too late");
        printf("ok   frames that just miss a refresh: one repeat, then the queue keeps a refresh in hand\n");
    }

    /* 9. Two game frames close together, then a wait (30 a second on average): both are shown, in order. */
    {
        reset_world(5000000LL);
        play(240, gap_pairs, clock_ns);
        f7fg_present_counts(&c);
        CHECK(in_order() && never_seen == 0, "pairs");
        CHECK(c.real_dropped == 0 && c.queue_drops == 0, "pairs");
        CHECK(repeats(60, TAIL) * 100 < (n_log - TAIL - 60) * 5, "pairs");
        leak_check("pairs");
        printf("ok   two frames close together, then a wait: none dropped, %d of %d refreshes repeat\n", repeats(60, TAIL), n_log - TAIL - 60);
    }

    /* 10. A game under 10 fps: frames pass as they are, and the refreshes without a new picture are put down to the game. */
    {
        reset_world(5000000LL);
        play(20, gap_slow, clock_ns);
        f7fg_present_counts(&c);
        CHECK(c.generated == 0 && c.passed == 20, "slow game");
        CHECK(c.lost_game_slow == 19 * 7 && c.lost_game_late == 0 && c.lost_late_show == 0, "slow game");
        leak_check("slow game");
        printf("ok   a 7.5 fps game passes as it is; %llu refreshes without a new picture are counted as the game's\n",
               (unsigned long long)c.lost_game_slow);
    }

    /* 11. Android misses two refreshes: counted as shown late, not as the game's doing; then smooth again. */
    {
        int64_t at;
        int after = 0;
        reset_world(5000000LL);
        at = clock_ns;
        for (i = 0; i < 90; i++) {
            if (i) at += FRAME_NS;
            if (i == 30) skip_vsyncs = 2;
            game_frame(at, 0);
        }
        run_until(at + 100000000LL);
        f7fg_present_counts(&c);
        CHECK(in_order(), "system late");
        CHECK(c.lost_late_show == 2 && c.lost_game_late == 0, "system late");
        for (i = n_log - TAIL - 60; i < n_log - TAIL; i++) if (!screen[i].fresh) after++;
        CHECK(after == 0, "system late");
        leak_check("system late");
        printf("ok   refreshes Android missed are counted as shown late (%llu), and the stream goes on\n", (unsigned long long)c.lost_late_show);
    }

    /* 12. Android reports each frame 14 ms after taking it, too late for the next refresh: no doubling is possible,
           the count falls back to the game's own frames, and the books say why. */
    {
        reset_world(5000000LL);
        report_delay = 14000000LL;
        play(240, gap30, clock_ns);
        run_until(clock_ns + 500000000LL);
        f7fg_present_counts(&c);
        CHECK(in_order(), "slow reports");
        CHECK(c.real_shown + c.passed >= 200, "slow reports"); /* the game's own frames still reach the screen */
        CHECK(c.lost_late_show > 100 && c.callback_ns > 13000000, "slow reports");
        leak_check("slow reports");
        printf("ok   reports 14 ms late: %llu refreshes counted as shown late, heard %.1f ms after; %llu game frames shown, %llu thrown away\n",
               (unsigned long long)c.lost_late_show, (double)c.callback_ns / 1e6,
               (unsigned long long)(c.real_shown + c.passed), (unsigned long long)c.real_dropped);
    }

    /* 12b. Android did not state the panel's refresh: it is learnt from the screen, and a steady 30 still doubles. */
    {
        reset_world(5000000LL);
        f7fg_present_refresh(0);
        play(120, gap30, clock_ns);
        f7fg_present_counts(&c);
        CHECK(in_order() && repeats(4, TAIL) == 0 && never_seen == 0, "refresh learnt");
        CHECK(c.generated == 119 && c.seen_ns > 16000000 && c.seen_ns < 17400000 && c.refresh_ns == c.seen_ns, "refresh learnt");
        leak_check("refresh learnt");
        printf("ok   without the panel's rate from Android it is learnt from the screen (%.1f ms)\n", (double)c.seen_ns / 1e6);
    }

    /* 12c. The panel really runs at 120 Hz while Android states 60 to the app: the real rate is found from the
            screen, and a 30 fps game gets three in-between frames a game frame. */
    {
        int late = 0;
        reset_world(3000000LL);
        vsync_ns = REFRESH_NS / 2;
        report_delay = 2000000LL;
        play(240, gap30, clock_ns);
        f7fg_present_counts(&c);
        for (i = n_log - 12 - 240; i < n_log - 12; i++) if (!screen[i].fresh) late++;
        CHECK(in_order() && never_seen == 0, "faster panel");
        CHECK(c.refresh_ns > 8000000 && c.refresh_ns < 8700000, "faster panel");
        CHECK(steps_seen[4] > 180 && late == 0, "faster panel");
        leak_check("faster panel");
        printf("ok   a panel that runs faster than stated is found out (%.1f ms): three in-between frames a game frame, no repeat in the last 2 s\n",
               (double)c.refresh_ns / 1e6);
    }

    /* 12d. The drawing takes 7 ms each time, and frames reach the screen meanwhile: their reports are handled
            at once (a report that had to wait for the drawing would hang this test), and nothing repeats. */
    {
        int late;
        reset_world(5000000LL);
        drawing_takes = 7000000LL;
        play(600, gap_uneven, clock_ns);
        f7fg_present_counts(&c);
        late = repeats(120, TAIL);
        CHECK(in_order() && never_seen == 0, "slow drawing");
        CHECK(late * 100 < (n_log - TAIL - 120) * 3, "slow drawing");
        CHECK(c.queue_drops == 0 && c.real_dropped == 0, "slow drawing");
        leak_check("slow drawing");
        reset_world(5000000LL);
        drawing_takes = 7000000LL;
        play(120, gap30, clock_ns);
        CHECK(in_order() && never_seen == 0 && repeats(6, TAIL) == 0, "slow drawing");
        leak_check("slow drawing");
        printf("ok   a drawing that takes 7 ms does not hold up the frames on their way: steady 30 no repeat, uneven %d of %d\n", late, 1200 - 120);
    }

    /* 13. The pointer's small plane passes untouched and does not disturb the game's stream. */
    {
        f7fg_buffer small = { 50, 64, 64, 0, 0.0 };
        f7fg_txn *t;
        int64_t at;
        reset_world(5000000LL);
        at = clock_ns;
        game_frame(at, 0);
        game_frame(at + FRAME_NS, 0);
        run_until(at + FRAME_NS + 3000000LL);
        t = m_create();
        f7fg_hook_set_buffer(t, &pointer, &small, -1);
        f7fg_hook_apply(t);
        f7fg_hook_delete(t);
        game_frame(at + 2 * FRAME_NS, 0);
        run_until(at + 2 * FRAME_NS + 100000000LL);
        f7fg_present_counts(&c);
        CHECK(on_pointer == 50 && c.generated == 2 && in_order() && on_game == 2000 + 3, "pointer");
        leak_check("pointer");
        printf("ok   a small plane beside the game's layer passes untouched\n");
    }

    /* 14. The layer is released while frames wait: none of them is sent after that, nothing leaks. */
    {
        int64_t at;
        int sent;
        reset_world(5000000LL);
        at = clock_ns;
        game_frame(at, 0);
        game_frame(at + 50000000LL, 1); /* two in-between frames and the copy: two of the three wait */
        f7fg_hook_layer_release(&game);
        sent = sent_game;
        run_until(at + 200000000LL);
        CHECK(sent_game == sent, "release");
        f7fg_present_counts(&c);
        CHECK(c.real_dropped == 1, "release");
        leak_check("release");
        printf("ok   a released layer gets no late frame\n");
    }

    /* 15. A transaction that is deleted without being applied: its frame is lost, nothing leaks, the stream goes on. */
    {
        f7fg_txn *t;
        f7fg_buffer *b;
        int64_t at;
        reset_world(5000000LL);
        at = clock_ns;
        game_frame(at, 0);
        run_until(at + FRAME_NS);
        b = &swap[1];
        b->id = 77; b->pos = 1.5; b->w = 1280; b->h = 720; b->bad_format = 0;
        t = m_create();
        open_fences++;
        f7fg_hook_set_on_complete(t, NULL, daemon_cb);
        f7fg_hook_set_buffer(t, &game, b, next_fence++);
        f7fg_hook_delete(t);
        run_until(at + FRAME_NS + 50000000LL);
        CHECK(on_game == 1 && daemon_callbacks == 1, "unapplied");
        leak_check("unapplied");
        frames_sent = 2;
        game_frame(at + 3 * FRAME_NS, 0);
        game_frame(at + 4 * FRAME_NS, 0);
        run_until(at + 4 * FRAME_NS + 100000000LL);
        CHECK(on_game == 2000 + 4 && in_order(), "unapplied");
        leak_check("unapplied");
        printf("ok   an unapplied transaction leaves nothing behind\n");
    }

    /* 16. The picture part fails: frames pass through; five failures in a row switch generation off. */
    {
        reset_world(5000000LL);
        generate_fails = 1;
        play(7, gap30, clock_ns);
        f7fg_present_counts(&c);
        CHECK(!c.enabled && on_game == 7 && in_order(), "failing");
        leak_check("failing");
        printf("ok   a failing picture part passes frames through and switches generation off\n");
    }

    /* 17. The picture part stores the frames but cannot draw: every frame passes as it is, generation stays on. */
    {
        reset_world(5000000LL);
        draw_fails = 1;
        play(10, gap30, clock_ns);
        f7fg_present_counts(&c);
        CHECK(c.enabled && c.passed == 10 && c.generated == 0 && on_game == 10 && in_order(), "no drawing");
        leak_check("no drawing");
        printf("ok   when the drawing fails the game's own frames are shown\n");
    }

    /* 18. A buffer format the picture part cannot read passes through and restarts the stream. */
    {
        f7fg_txn *t;
        f7fg_buffer odd = { 900, 1280, 720, 1, 2.5 };
        int64_t at;
        reset_world(5000000LL);
        at = clock_ns;
        game_frame(at, 0);
        game_frame(at + FRAME_NS, 0);
        run_until(at + 2 * FRAME_NS);
        t = m_create();
        f7fg_hook_set_buffer(t, &game, &odd, -1);
        f7fg_hook_apply(t);
        f7fg_hook_delete(t);
        run_until(at + 2 * FRAME_NS + 30000000LL);
        CHECK(on_game == 900, "format");
        game_frame(at + 4 * FRAME_NS, 0);
        CHECK(generator_frames == 1, "format"); /* started again: this frame has no frame before it */
        game_frame(at + 5 * FRAME_NS, 0);
        run_until(at + 5 * FRAME_NS + 100000000LL);
        CHECK(on_game == 2000 + 4, "format");
        leak_check("format");
        printf("ok   an unreadable buffer passes through and the stream starts again\n");
    }

    /* 19. Switched off: everything passes through and no state is kept. */
    {
        reset_world(5000000LL);
        f7fg_present_configure(0, 22, 100);
        play(10, gap30, clock_ns);
        CHECK(on_game == 10 && steps_seen[1] + steps_seen[2] == 0, "off");
        leak_check("off");
        printf("ok   switched off, every frame passes through\n");
    }

    /* 20. The meter with generation off: both rates read the game's 30. */
    {
        int64_t end;
        reset_world(5000000LL);
        f7fg_present_configure(0, 22, 100);
        f7fg_present_watch(1);
        end = play(60, gap30, clock_ns);
        clock_ns = end + 20000000LL;
        f7fg_present_meter(30000, &m);
        CHECK(!m.enabled && m.watching && m.drawn_n == 59 && m.shown_n == 59, "meter off");
        CHECK(m.gap_p50 > 33.0 && m.gap_p50 < 33.7 && m.shown_p50 > 33.0 && m.shown_p50 < 33.7, "meter off");
        CHECK(m.even > 0.99 && m.hitches == 0 && m.counts.generated == 0, "meter off");
        leak_check("meter off");
        printf("ok   the meter with generation off: drawn and shown both read 30\n");
    }

    /* 21. The meter with generation on: the game draws 30, the screen gets 60, evenly. */
    {
        int64_t end;
        reset_world(5000000LL);
        f7fg_present_watch(1);
        end = play(120, gap30, clock_ns);
        clock_ns = end + 20000000LL;
        f7fg_present_meter(30000, &m);
        CHECK(m.enabled && !m.paused && m.drawn_n == 119, "meter on");
        CHECK(m.shown_n >= 236 && m.shown_p50 > 16.0 && m.shown_p50 < 17.4, "meter on");
        CHECK(m.even > 0.98 && m.hitches <= 1, "meter on");
        CHECK(m.counts.refresh_ns > 16000000 && m.counts.refresh_ns < 17400000, "meter on");
        leak_check("meter on");
        printf("ok   the meter with generation on: 30 drawn, 60 shown, even %.0f %%\n", m.even * 100.0);
    }

    /* 22. Held: frames pass straight through and the waiting frames go; released, generation goes on. */
    {
        int64_t at;
        uint64_t made;
        reset_world(5000000LL);
        at = play(30, gap30, clock_ns);
        f7fg_present_counts(&c);
        made = c.generated;
        f7fg_present_pause(1);
        for (i = 1; i <= 30; i++) game_frame(at + 100000000LL + i * FRAME_NS, i % 2);
        run_until(clock_ns + 100000000LL);
        f7fg_present_counts(&c);
        CHECK(c.generated == made && on_game == 60, "held");
        leak_check("held");
        at = clock_ns;
        f7fg_present_pause(0);
        for (i = 1; i <= 30; i++) game_frame(at + i * FRAME_NS, i % 2);
        run_until(clock_ns + 100000000LL);
        f7fg_present_counts(&c);
        CHECK(c.generated >= made + 28 && on_game == 2000 + 90 && in_order(), "held");
        leak_check("held");
        printf("ok   held, frames pass straight through; released, generation goes on\n");
    }

    /* 23. The floor at 20 fps: a game at 18 passes as it is, with every repeat put down to the game; one at 30 is
           filled as before; and a single stall of 900 ms does not hold generation for long. */
    {
        int late;
        reset_world(5000000LL);
        f7fg_present_tune(50, 1);
        play(90, gap18, clock_ns);
        f7fg_present_counts(&c);
        CHECK(in_order() && never_seen == 0, "floor");
        CHECK(c.slow == 1 && c.generated <= 10 && c.held_slow >= 80, "floor"); /* the first few frames come before the rate is known */
        CHECK(c.lost_game_slow >= 80 * 2 && c.queue_drops == 0 && c.real_dropped == 0, "floor");
        leak_check("floor");
        reset_world(5000000LL);
        f7fg_present_tune(50, 1);
        play(120, gap30, clock_ns);
        f7fg_present_counts(&c);
        CHECK(c.slow == 0 && c.generated == 119 && c.held_slow == 0 && repeats(4, TAIL) == 0, "floor");
        leak_check("floor");
        reset_world(5000000LL);
        f7fg_present_tune(50, 1);
        play(180, gap_stall, clock_ns);
        f7fg_present_counts(&c);
        CHECK(in_order() && c.slow == 0 && c.held_slow <= 12, "floor");
        CHECK(c.generated >= 160, "floor");
        leak_check("floor");
        late = (int)c.held_slow;
        printf("ok   the floor at 20 fps: 18 fps passes as it is, 30 is filled, and a 900 ms stall holds generation for %d frames\n", late);
    }

    /* 24. The floor lets go and takes hold as the game's rate moves: 30 fps, 15, 30 again. No frame is dropped at
           either change, and generation is back within a second. */
    {
        uint64_t made;
        reset_world(5000000LL);
        f7fg_present_tune(50, 1);
        play(90, gap_falls, clock_ns);
        f7fg_present_counts(&c);
        made = c.generated;
        CHECK(c.slow == 0 && made >= 88, "floor moves");
        {
            int64_t at = clock_ns;
            for (i = 0; i < 90; i++) { at += 66666667LL; game_frame(at, i % 2); }
            f7fg_present_counts(&c);
            CHECK(c.slow == 1 && c.generated <= made + 3 * 8, "floor moves"); /* held within eight frames */
            made = c.generated;
            for (i = 0; i < 90; i++) { at += FRAME_NS; game_frame(at, i % 2); }
            run_until(at + 100000000LL);
        }
        f7fg_present_counts(&c);
        CHECK(c.slow == 0 && c.generated >= made + 60, "floor moves");
        CHECK(in_order() && never_seen == 0 && c.real_dropped == 0 && c.queue_drops == 0, "floor moves");
        leak_check("floor moves");
        printf("ok   the floor takes hold when the game falls to 15 fps and lets go when it is back at 30; no frame dropped\n");
    }

    /* 25. The 30 fps goal on a 60 Hz screen (a pace of 2). A 15 fps game gets one in-between frame a game frame
           and every picture stays up two refreshes; a 30 fps game passes as it is; the meter reads 30 shown. */
    {
        int lo, hi;
        int64_t end;
        reset_world(5000000LL);
        f7fg_present_tune(0, 2);
        f7fg_present_watch(1);
        end = play(90, gap15, clock_ns);
        f7fg_present_counts(&c);
        stays(8, TAIL, &lo, &hi);
        CHECK(in_order() && never_seen == 0 && c.lost_unseen == 0, "goal 30");
        CHECK(steps_seen[2] >= 88 && steps_seen[4] == 0, "goal 30");
        CHECK(lo == 2 && hi == 2, "goal 30");
        CHECK(biggest_step(8, TAIL) < 0.51, "goal 30");
        CHECK(c.generated >= 88 && c.real_shown >= 88 && c.queue_drops == 0 && c.real_dropped == 0, "goal 30");
        CHECK(c.lost_game_late == 0 && c.lost_late_show == 0 && c.lost_game_slow == 0, "goal 30");
        CHECK(c.pace == 2 && c.refresh_ns > 16000000 && c.refresh_ns < 17400000, "goal 30");
        clock_ns = end + 20000000LL;
        f7fg_present_meter(30000, &m);
        CHECK(m.shown_p50 > 32.5 && m.shown_p50 < 34.2 && m.even > 0.97, "goal 30");
        CHECK(m.shown_fps > 28.5 && m.shown_fps < 31.0, "goal 30");
        leak_check("goal 30");
        reset_world(5000000LL);
        f7fg_present_tune(0, 2);
        play(120, gap30, clock_ns);
        f7fg_present_counts(&c);
        CHECK(c.generated == 0 && in_order() && never_seen == 0 && c.real_dropped == 0, "goal 30");
        CHECK(c.lost_game_slow == 0 && c.lost_game_late == 0, "goal 30");
        leak_check("goal 30");
        printf("ok   the 30 fps goal: a 15 fps game gets one in-between frame, every picture up two refreshes (%.1f shown); 30 fps passes\n", m.shown_fps);
    }

    /* 26. The 30 fps goal with 12 and 10 fps games and with the panel's rate not stated: the pictures made share
           the refreshes out (two and three at 12 fps), in order, none unseen. */
    {
        int lo, hi;
        reset_world(5000000LL);
        f7fg_present_tune(0, 2);
        play(60, gap12, clock_ns);
        f7fg_present_counts(&c);
        stays(10, TAIL, &lo, &hi);
        CHECK(in_order() && never_seen == 0 && steps_seen[2] >= 58, "goal 30 slow");
        CHECK(lo >= 2 && hi <= 3 && c.queue_drops == 0, "goal 30 slow");
        leak_check("goal 30 slow");
        reset_world(5000000LL);
        f7fg_present_tune(0, 2);
        f7fg_present_refresh(0);
        play(90, gap15, clock_ns);
        f7fg_present_counts(&c);
        stays(12, TAIL, &lo, &hi);
        CHECK(in_order() && never_seen == 0, "goal 30 slow");
        CHECK(c.seen_ns > 16000000 && c.seen_ns < 17400000, "goal 30 slow"); /* a frame sent again still tells the refresh */
        CHECK(lo == 2 && hi == 2, "goal 30 slow");
        leak_check("goal 30 slow");
        printf("ok   the 30 fps goal at 12 fps: pictures stay up two or three refreshes; the refresh is still learnt from the screen\n");
    }

    /* 27. The 30 fps goal with uneven slow frames (55 to 95 ms): nothing dropped or unseen, and the layer can go
           while frames sent again still wait. */
    {
        int64_t at;
        reset_world(5000000LL);
        f7fg_present_tune(0, 2);
        lcg = 4242;
        play(300, gap_slow_uneven, clock_ns);
        f7fg_present_counts(&c);
        CHECK(in_order() && never_seen == 0 && c.lost_unseen == 0, "goal 30 uneven");
        CHECK(c.queue_drops == 0 && c.real_dropped == 0 && c.generated >= 250, "goal 30 uneven");
        leak_check("goal 30 uneven");
        reset_world(5000000LL);
        f7fg_present_tune(0, 2);
        at = clock_ns;
        game_frame(at, 0);
        game_frame(at + 66666667LL, 1);
        f7fg_hook_layer_release(&game);
        run_until(at + 300000000LL);
        leak_check("goal 30 uneven");
        f7fg_present_tune(0, 1);
        printf("ok   the 30 fps goal with frames 55 to 95 ms apart: none dropped or unseen; a released layer leaves nothing behind\n");
    }

    printf("all timing tests passed\n");
    return 0;
}
