/*
 * F7 frame generation, the timing part. See f7fg_present.h.
 * Original code of this project, GPL-3.0-or-later.
 */
#include "f7fg_present.h"

#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define REG_SLOTS 16
#define REFRESH_N 32
#define REFRESH_DEFAULT_NS 16666667LL /* 60 Hz, until enough frames have been seen */
#define MIN_AREA (320 * 180)

/* What stands between the system and a completion callback. */
enum { WRAP_DAEMON = 0, WRAP_REAL = 1 };
struct wrap {
    void *context;
    f7fg_on_complete callback;
    uint64_t seq; /* the pending game frame this transaction's completion releases; 0 for none */
    int kind;
    int shown; /* this transaction puts a frame on the game's layer: its latch time is a shown frame for the meter */
};

/* The frame meter: the newest intervals between game frames (drawn) and between frames reaching the screen (shown). */
#define METER_DRAWN 4096
#define METER_SHOWN 8192
struct sample { int64_t at; uint32_t us; };
struct ring { struct sample *s; unsigned size, head, count; };

static struct {
    pthread_mutex_t lock;
    f7fg_ops ops;
    int ready;
    int enabled;
    int watch;  /* measure the game's layer even while generation is off */
    int paused; /* generation held: every frame passes straight through, the picture part keeps its memory */
    int64_t min_gap, max_gap;

    f7fg_layer *layer; /* the game's layer: the one that gets the largest buffers */
    int layer_area;
    int64_t last_ns;
    int have_prev; /* the picture part holds the frame before this one */
    int fails;     /* in a row */

    /* The game frame that waits for its in-between frame to reach the screen. */
    struct {
        int valid, armed;
        f7fg_buffer *buffer;
        int fence;
        f7fg_layer *layer;
        f7fg_txn *txn;
        uint64_t seq;
    } pend;
    uint64_t seq;
    int64_t generated_latch;

    /* Completion wrappers on transactions that are not applied yet; game: it carries a frame for the game's layer. */
    struct { f7fg_txn *txn; struct wrap *wrap; int game; } reg[REG_SLOTS];

    f7fg_counts counts;

    struct sample drawn_s[METER_DRAWN], shown_s[METER_SHOWN];
    struct ring drawn, shown;
    int64_t last_latch;

    /* The panel's refresh, learnt from the shortest of the last REFRESH_N intervals between frames on the game's layer. */
    int64_t refresh_d[REFRESH_N];
    unsigned refresh_n, refresh_head;
} S = { .lock = PTHREAD_MUTEX_INITIALIZER };

static void ring_add(struct ring *r, struct sample *store, unsigned size, int64_t at, int64_t ns)
{
    if (ns <= 0 || ns > 10000000000LL) return; /* over 10 s is a pause, not a frame time */
    r->s = store;
    r->size = size;
    r->s[r->head].at = at;
    r->s[r->head].us = (uint32_t)(ns / 1000);
    r->head = (r->head + 1) % size;
    if (r->count < size) r->count++;
}

/* A frame reached the screen at `latch`. The lock is held. Two frames latched in one refresh count once: only the later is seen. */
static void record_shown(int64_t latch)
{
    if (latch <= 0) return;
    if (S.last_latch > 0 && latch > S.last_latch + 1000000LL) {
        int64_t d = latch - S.last_latch;
        ring_add(&S.shown, S.shown_s, METER_SHOWN, latch, d);
        if (d >= 4000000LL && d <= 40000000LL) {
            S.refresh_d[S.refresh_head] = d;
            S.refresh_head = (S.refresh_head + 1) % REFRESH_N;
            if (S.refresh_n < REFRESH_N) S.refresh_n++;
        }
    }
    if (latch > S.last_latch) S.last_latch = latch;
}

/* One refresh of the panel. Interval between two shown frames is always a whole number of refreshes, and with frame
   generation on, many are one refresh, so the shortest of the last 32 is one. The lock is held. */
static int64_t refresh_ns(void)
{
    int64_t r = 0;
    unsigned i;
    if (S.refresh_n < 8) return REFRESH_DEFAULT_NS;
    for (i = 0; i < S.refresh_n; i++) if (!r || S.refresh_d[i] < r) r = S.refresh_d[i];
    return r;
}

static void forget_refresh(void)
{
    S.refresh_n = S.refresh_head = 0;
}

/* Marks a transaction as carrying a frame for the game's layer. The lock is held. */
static void mark_game(f7fg_txn *txn)
{
    int i, slot = -1;
    for (i = 0; i < REG_SLOTS; i++) {
        if (S.reg[i].txn == txn) { slot = i; break; }
        if (!S.reg[i].txn && slot < 0) slot = i;
    }
    if (slot < 0) return;
    if (S.reg[slot].txn != txn) { S.reg[slot].txn = txn; S.reg[slot].wrap = NULL; }
    S.reg[slot].game = 1;
}

static void say(const char *line)
{
    if (S.ops.log) S.ops.log(line);
}

static void drop_pending(void)
{
    if (!S.pend.valid) return;
    if (S.pend.fence >= 0) S.ops.close_fd(S.pend.fence);
    S.ops.buffer_release(S.pend.buffer);
    S.pend.valid = 0;
    S.counts.real_dropped++;
}

static void forget_stream(int release)
{
    drop_pending();
    S.have_prev = 0;
    if (S.ops.generator_reset) S.ops.generator_reset(release);
}

static void smooth(int64_t *avg, int64_t value)
{
    *avg = *avg ? *avg + (value - *avg) / 8 : value;
}

static void completed(void *context, f7fg_done *stats);

/* Shows the waiting game frame. The lock is held. */
static void show_pending(void)
{
    f7fg_txn *txn = S.ops.txn_create();
    struct wrap *w;

    if (!txn) {
        drop_pending();
        return;
    }
    S.ops.txn_set_buffer(txn, S.pend.layer, S.pend.buffer, S.pend.fence); /* the system closes the fence */
    /* About half a game-frame gap after the in-between frame reached the screen, in whole refreshes, so both stay up
       equally long: one refresh each at 60 Hz, two each at 120 Hz. Rounded down (a game frame is clean, an in-between
       frame may smear, so the game frame keeps the longer half): at 60 Hz one refresh up to a 58 ms gap. Asked a
       quarter refresh early, as Android shows a frame at the first refresh at or after the time asked. Before
       12 Dec 2026 this asked for gap/2 less 3 ms, which at a game rate under 25.4 fps (gap over 39.3 ms) fell past
       the first refresh: the in-between frame stayed up two refreshes and the game frame one (judder). */
    if (S.ops.txn_set_present_time && S.generated_latch > 0 && S.counts.gap_ns > 0) {
        int64_t r = refresh_ns();
        int64_t k = (S.counts.gap_ns / 2 + r / 4) / r;
        if (k < 1) k = 1;
        S.ops.txn_set_present_time(txn, S.generated_latch + k * r - r / 4);
    }
    w = calloc(1, sizeof(*w));
    if (w) {
        w->kind = WRAP_REAL;
        w->shown = 1;
        S.ops.txn_set_on_complete(txn, w, completed);
    }
    S.ops.txn_apply(txn);
    S.ops.txn_delete(txn);
    S.ops.buffer_release(S.pend.buffer);
    S.pend.valid = 0;
    S.counts.real_shown++;
}

static void completed(void *context, f7fg_done *stats)
{
    struct wrap *w = context;
    int64_t latch = S.ops.latch_time ? S.ops.latch_time(stats) : -1;

    pthread_mutex_lock(&S.lock);
    if (w->shown) record_shown(latch);
    if (w->kind == WRAP_REAL) {
        if (latch > 0 && S.generated_latch > 0 && latch > S.generated_latch) smooth(&S.counts.spacing_ns, latch - S.generated_latch);
    } else if (w->seq && S.pend.valid && S.pend.armed && S.pend.seq == w->seq) {
        S.generated_latch = latch;
        show_pending();
    }
    pthread_mutex_unlock(&S.lock);
    if (w->callback) w->callback(w->context, stats);
    free(w);
}

void f7fg_present_init(const f7fg_ops *ops)
{
    pthread_mutex_lock(&S.lock);
    S.ops = *ops;
    S.ready = 1;
    if (!S.min_gap) S.min_gap = 22 * 1000000LL;
    if (!S.max_gap) S.max_gap = 80 * 1000000LL;
    pthread_mutex_unlock(&S.lock);
}

void f7fg_present_configure(int enabled, int min_gap_ms, int max_gap_ms)
{
    pthread_mutex_lock(&S.lock);
    if (min_gap_ms > 0) S.min_gap = (int64_t)min_gap_ms * 1000000LL;
    if (max_gap_ms > 0) S.max_gap = (int64_t)max_gap_ms * 1000000LL;
    if (S.enabled != (enabled != 0)) {
        S.enabled = enabled != 0;
        S.fails = 0;
        if (S.ready) forget_stream(!S.enabled);
        S.layer = NULL; /* switched off and not watching, no layer is followed: every call passes straight through */
        S.layer_area = 0;
        S.last_ns = 0;
        S.last_latch = 0;
        S.paused = 0;
        forget_refresh();
        memset(&S.counts, 0, sizeof(S.counts));
    }
    pthread_mutex_unlock(&S.lock);
}

void f7fg_present_watch(int on)
{
    pthread_mutex_lock(&S.lock);
    if (S.watch != (on != 0)) {
        S.watch = on != 0;
        S.drawn.count = S.drawn.head = 0;
        S.shown.count = S.shown.head = 0;
        S.last_latch = 0;
        if (!S.enabled) { S.layer = NULL; S.layer_area = 0; S.last_ns = 0; }
    }
    pthread_mutex_unlock(&S.lock);
}

void f7fg_present_pause(int paused)
{
    pthread_mutex_lock(&S.lock);
    if (S.paused != (paused != 0)) {
        S.paused = paused != 0;
        if (S.ready && S.enabled) { /* the frame that waits goes; the stored frames are forgotten, the memory stays */
            drop_pending();
            S.have_prev = 0;
            if (S.ops.generator_reset) S.ops.generator_reset(0);
        }
        forget_refresh(); /* held, the frames are a game frame each: their intervals say nothing about the refresh */
    }
    pthread_mutex_unlock(&S.lock);
}

static int by_value(const void *a, const void *b)
{
    uint32_t x = *(const uint32_t *)a, y = *(const uint32_t *)b;
    return x < y ? -1 : x > y;
}

/* Copies the samples of the last window_ns into out (oldest first); returns how many. The lock is held. */
static unsigned ring_window(const struct ring *r, int64_t since, uint32_t *out, unsigned max, int64_t *first_at)
{
    unsigned i, n = 0;
    for (i = 0; i < r->count && n < max; i++) {
        const struct sample *x = &r->s[(r->head + r->size - r->count + i) % r->size];
        if (x->at < since) continue;
        if (n == 0 && first_at) *first_at = x->at - (int64_t)x->us * 1000;
        out[n++] = x->us;
    }
    return n;
}

static double pick(const uint32_t *sorted, unsigned n, double share)
{
    return n ? (double)sorted[(unsigned)((double)(n - 1) * share + 0.5)] / 1000.0 : 0.0;
}

void f7fg_present_meter(int window_ms, f7fg_meter *out)
{
    static pthread_mutex_t work_lock = PTHREAD_MUTEX_INITIALIZER;
    static uint32_t drawn[METER_DRAWN], shown[METER_SHOWN];
    int64_t now, since, first = 0;
    unsigned nd, ns, i;
    double span;

    memset(out, 0, sizeof(*out));
    pthread_mutex_lock(&work_lock);
    pthread_mutex_lock(&S.lock);
    now = S.ready && S.ops.now_ns ? S.ops.now_ns() : 0;
    since = now - (int64_t)window_ms * 1000000LL;
    out->enabled = S.enabled;
    out->paused = S.paused;
    out->watching = S.watch || S.enabled;
    out->counts = S.counts;
    nd = ring_window(&S.drawn, since, drawn, METER_DRAWN, &first);
    span = nd ? (double)(now - first) / 1e9 : 0.0;
    first = 0;
    ns = ring_window(&S.shown, since, shown, METER_SHOWN, &first);
    out->seconds = ns ? (double)(now - first) / 1e9 : span;
    pthread_mutex_unlock(&S.lock);

    out->recent_n = ns < F7FG_METER_RECENT ? (int)ns : F7FG_METER_RECENT;
    for (i = 0; i < (unsigned)out->recent_n; i++) out->recent[i] = (float)shown[ns - (unsigned)out->recent_n + i] / 1000.0f;

    out->drawn_n = (int)nd;
    if (nd && span > 0.2) out->drawn_fps = (double)nd / span;
    qsort(drawn, nd, sizeof(drawn[0]), by_value);
    out->gap_p50 = pick(drawn, nd, 0.50);
    out->gap_p95 = pick(drawn, nd, 0.95);
    out->gap_p99 = pick(drawn, nd, 0.99);
    out->gap_max = nd ? (double)drawn[nd - 1] / 1000.0 : 0.0;

    out->shown_n = (int)ns;
    if (ns && out->seconds > 0.2) out->shown_fps = (double)ns / out->seconds;
    qsort(shown, ns, sizeof(shown[0]), by_value);
    out->shown_p50 = pick(shown, ns, 0.50);
    out->shown_p95 = pick(shown, ns, 0.95);
    out->shown_max = ns ? (double)shown[ns - 1] / 1000.0 : 0.0;
    if (ns) {
        unsigned even = 0, hitches = 0;
        double usual = out->shown_p50;
        for (i = 0; i < ns; i++) {
            double ms = (double)shown[i] / 1000.0;
            if (ms > usual - 3.0 && ms < usual + 3.0) even++;
            if (ms > usual * 1.25 + 1.0) hitches++; /* at 60 Hz: one refresh longer than usual, up to 20 fps */
        }
        out->even = (double)even / (double)ns;
        out->hitches = (int)hitches;
    }
    pthread_mutex_unlock(&work_lock);
}

void f7fg_present_counts(f7fg_counts *out)
{
    pthread_mutex_lock(&S.lock);
    *out = S.counts;
    out->enabled = S.enabled;
    pthread_mutex_unlock(&S.lock);
}

void f7fg_hook_set_buffer(f7fg_txn *txn, f7fg_layer *layer, f7fg_buffer *buffer, int fence)
{
    int width = 0, height = 0, interpolate, out_fence = -1, game = 0, carry;
    f7fg_buffer *out = NULL;
    int64_t now, gap;

    pthread_mutex_lock(&S.lock);
    if (!S.ready || !(S.enabled || S.watch)) goto pass_and_forget;
    if (!buffer || S.ops.buffer_describe(buffer, &width, &height) != 0 || width * height < MIN_AREA) {
        /* An empty layer, a format the picture part cannot read, or a small plane such as the pointer. */
        if (layer != S.layer) goto pass;
        goto pass_and_forget;
    }
    if (layer != S.layer) {
        if (S.layer && width * height < S.layer_area) goto pass; /* a smaller plane beside the game's */
        forget_stream(0);
        S.layer = layer;
        S.layer_area = width * height;
    } else if (width * height != S.layer_area) {
        forget_stream(0);
        S.layer_area = width * height;
    }

    now = S.ops.now_ns();
    gap = S.last_ns ? now - S.last_ns : 0;
    S.last_ns = now;
    S.counts.frames_in++;
    game = 1;
    if (gap > 0 && gap < 1000000000LL) smooth(&S.counts.gap_ns, gap);
    ring_add(&S.drawn, S.drawn_s, METER_DRAWN, now, gap);
    /* The frame before still waits for its in-between frame to reach the screen and this one has already come (the
       game sent two frames close together). Until 12 Dec 2026 the waiting frame was dropped, a jump in the motion
       (1.6 a second on the phone that day). Now it is carried: this transaction shows it, in order after its
       in-between frame, and this frame waits its turn instead, one refresh later, with no in-between frame. */
    carry = S.pend.valid && S.pend.armed && S.pend.layer == layer && S.enabled && !S.paused;
    if (!carry) drop_pending();
    if (!S.enabled || S.paused) { /* only measuring: the frame goes straight to the screen */
        S.have_prev = 0;
        S.counts.passed++;
        goto pass;
    }
    if (carry) {
        f7fg_buffer *older = S.pend.buffer;
        int older_fence = S.pend.fence;
        int64_t r = refresh_ns(), at = S.last_latch > 0 && S.last_latch + r > now ? S.last_latch + r : now;

        /* The picture part keeps this frame, so the next one can be made from it. */
        if (S.ops.generate(buffer, fence, width, height, 0, &out, &out_fence) != 0) {
            S.counts.failed++;
            S.have_prev = 0;
        } else {
            S.have_prev = 1;
            S.fails = 0;
        }
        S.ops.buffer_acquire(buffer);
        S.pend.valid = 1;
        S.pend.armed = 0;
        S.pend.buffer = buffer;
        S.pend.fence = fence;
        S.pend.layer = layer;
        S.pend.txn = txn;
        S.pend.seq = ++S.seq;
        S.counts.carried++;
        mark_game(txn);
        /* Not in the same refresh as the in-between frame before it, which reaches the screen at `at` at the earliest. */
        if (S.ops.txn_set_present_time) S.ops.txn_set_present_time(txn, at + r - r / 4);
        pthread_mutex_unlock(&S.lock);
        S.ops.txn_set_buffer(txn, layer, older, older_fence); /* the system closes the fence */
        S.ops.buffer_release(older); /* the transaction holds its own reference */
        return;
    }

    interpolate = S.have_prev && gap >= S.min_gap && gap <= S.max_gap;
    if (S.ops.generate(buffer, fence, width, height, interpolate, &out, &out_fence) != 0) {
        S.counts.failed++;
        S.have_prev = 0;
        if (++S.fails >= 5) {
            S.enabled = 0;
            say("frame generation switched itself off: the picture part failed five times in a row");
        }
        goto pass;
    }
    S.fails = 0;
    S.have_prev = 1;
    if (!interpolate || !out) {
        S.counts.passed++;
        goto pass;
    }

    /* The daemon's transaction shows the in-between frame; the game frame waits for that one to reach the screen. */
    S.ops.buffer_acquire(buffer);
    S.pend.valid = 1;
    S.pend.armed = 0;
    S.pend.buffer = buffer;
    S.pend.fence = fence;
    S.pend.layer = layer;
    S.pend.txn = txn;
    S.pend.seq = ++S.seq;
    S.counts.generated++;
    mark_game(txn);
    pthread_mutex_unlock(&S.lock);
    S.ops.txn_set_buffer(txn, layer, out, out_fence);
    return;

pass_and_forget:
    game = 0;
    if (S.ready && S.layer && layer == S.layer) {
        forget_stream(0);
        S.last_ns = 0;
        S.last_latch = 0;
    }
pass:
    if (game) mark_game(txn);
    pthread_mutex_unlock(&S.lock);
    S.ops.txn_set_buffer(txn, layer, buffer, fence);
}

void f7fg_hook_set_on_complete(f7fg_txn *txn, void *context, f7fg_on_complete callback)
{
    struct wrap *w = calloc(1, sizeof(*w));
    int i, slot = -1;

    if (!w) {
        S.ops.txn_set_on_complete(txn, context, callback);
        return;
    }
    w->context = context;
    w->callback = callback;
    w->kind = WRAP_DAEMON;
    pthread_mutex_lock(&S.lock);
    for (i = 0; i < REG_SLOTS; i++) {
        if (S.reg[i].txn == txn) { slot = i; break; }
        if (!S.reg[i].txn && slot < 0) slot = i;
    }
    if (slot >= 0) {
        if (S.reg[slot].txn != txn) S.reg[slot].game = 0;
        S.reg[slot].txn = txn;
        S.reg[slot].wrap = w; /* the last one registered on a transaction is the one that releases the game frame */
    }
    pthread_mutex_unlock(&S.lock);
    S.ops.txn_set_on_complete(txn, w, completed);
}

void f7fg_hook_apply(f7fg_txn *txn)
{
    struct wrap *own = NULL, *w = NULL;
    int i, pending, game = 0;

    pthread_mutex_lock(&S.lock);
    pending = S.pend.valid && !S.pend.armed && S.pend.txn == txn;
    for (i = 0; i < REG_SLOTS; i++) if (S.reg[i].txn == txn) { w = S.reg[i].wrap; game = S.reg[i].game; }
    if ((pending || game) && !w) { /* the daemon asked for no completion on this transaction: ask for our own */
        own = calloc(1, sizeof(*own));
        w = own;
    }
    if (w) {
        if (pending) {
            w->seq = S.pend.seq;
            S.pend.armed = 1;
        }
        if (game) w->shown = 1;
    } else if (pending) {
        drop_pending();
    }
    for (i = 0; i < REG_SLOTS; i++) if (S.reg[i].txn == txn) { S.reg[i].txn = NULL; S.reg[i].wrap = NULL; S.reg[i].game = 0; }
    pthread_mutex_unlock(&S.lock);
    if (own) S.ops.txn_set_on_complete(txn, own, completed);
    S.ops.txn_apply(txn);
}

void f7fg_hook_delete(f7fg_txn *txn)
{
    int i;

    pthread_mutex_lock(&S.lock);
    if (S.pend.valid && !S.pend.armed && S.pend.txn == txn) drop_pending(); /* never applied */
    /* Wrappers of a transaction that is deleted without being applied are never called: nothing else frees them.
       After an apply the slots are already empty. */
    for (i = 0; i < REG_SLOTS; i++) {
        if (S.reg[i].txn == txn) {
            free(S.reg[i].wrap);
            S.reg[i].txn = NULL;
            S.reg[i].wrap = NULL;
            S.reg[i].game = 0;
        }
    }
    pthread_mutex_unlock(&S.lock);
    S.ops.txn_delete(txn);
}

void f7fg_hook_layer_release(f7fg_layer *layer)
{
    pthread_mutex_lock(&S.lock);
    if (S.ready) {
        if (S.pend.valid && S.pend.layer == layer) drop_pending();
        if (S.layer == layer) {
            forget_stream(1);
            S.layer = NULL;
            S.layer_area = 0;
            S.last_ns = 0;
            S.last_latch = 0;
        }
    }
    pthread_mutex_unlock(&S.lock);
}
