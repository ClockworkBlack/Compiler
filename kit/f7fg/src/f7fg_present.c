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
#define MIN_AREA (320 * 180)

/* What stands between the system and a completion callback. */
enum { WRAP_DAEMON = 0, WRAP_REAL = 1 };
struct wrap {
    void *context;
    f7fg_on_complete callback;
    uint64_t seq; /* the pending game frame this transaction's completion releases; 0 for none */
    int kind;
};

static struct {
    pthread_mutex_t lock;
    f7fg_ops ops;
    int ready;
    int enabled;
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

    /* Completion wrappers on transactions that are not applied yet. */
    struct { f7fg_txn *txn; struct wrap *wrap; } reg[REG_SLOTS];

    f7fg_counts counts;
} S = { .lock = PTHREAD_MUTEX_INITIALIZER };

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
    /* Half a game-frame gap after the in-between frame reached the screen, so both stay up equally long on any
       panel: one refresh each at 60 Hz, two each at 120 Hz (else the game frame would follow after 8 ms there).
       3 ms early, as Android shows a frame at the first refresh at or after the time asked. */
    if (S.ops.txn_set_present_time && S.generated_latch > 0 && S.counts.gap_ns > 0)
        S.ops.txn_set_present_time(txn, S.generated_latch + S.counts.gap_ns / 2 - 3000000LL);
    w = calloc(1, sizeof(*w));
    if (w) {
        w->kind = WRAP_REAL;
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
        S.layer = NULL; /* switched off, no layer is watched: every call passes straight through */
        S.layer_area = 0;
        S.last_ns = 0;
        memset(&S.counts, 0, sizeof(S.counts));
    }
    pthread_mutex_unlock(&S.lock);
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
    int width = 0, height = 0, interpolate, out_fence = -1;
    f7fg_buffer *out = NULL;
    int64_t now, gap;

    pthread_mutex_lock(&S.lock);
    if (!S.ready || !S.enabled) goto pass_and_forget;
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
    if (gap > 0 && gap < 1000000000LL) smooth(&S.counts.gap_ns, gap);
    drop_pending(); /* the frame before never got its turn: this one overtook it */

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
    pthread_mutex_unlock(&S.lock);
    S.ops.txn_set_buffer(txn, layer, out, out_fence);
    return;

pass_and_forget:
    if (S.ready && S.layer && layer == S.layer) {
        forget_stream(0);
        S.last_ns = 0;
    }
pass:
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
        S.reg[slot].txn = txn;
        S.reg[slot].wrap = w; /* the last one registered on a transaction is the one that releases the game frame */
    }
    pthread_mutex_unlock(&S.lock);
    S.ops.txn_set_on_complete(txn, w, completed);
}

void f7fg_hook_apply(f7fg_txn *txn)
{
    struct wrap *own = NULL;
    int i;

    pthread_mutex_lock(&S.lock);
    if (S.pend.valid && !S.pend.armed && S.pend.txn == txn) {
        struct wrap *w = NULL;
        for (i = 0; i < REG_SLOTS; i++) if (S.reg[i].txn == txn) w = S.reg[i].wrap;
        if (!w) { /* the daemon asked for no completion on this transaction: ask for our own */
            own = calloc(1, sizeof(*own));
            w = own;
        }
        if (w) {
            w->seq = S.pend.seq;
            S.pend.armed = 1;
        } else {
            drop_pending();
        }
    }
    for (i = 0; i < REG_SLOTS; i++) if (S.reg[i].txn == txn) { S.reg[i].txn = NULL; S.reg[i].wrap = NULL; }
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
        }
    }
    pthread_mutex_unlock(&S.lock);
}
