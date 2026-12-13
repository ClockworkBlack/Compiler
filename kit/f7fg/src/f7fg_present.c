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
enum { WRAP_DAEMON = 0, WRAP_OWN = 1 };
struct wrap {
    void *context;
    f7fg_on_complete callback;
    uint64_t seq; /* the queue moves on when this transaction is reported on screen, if it is still the newest; 0: not */
    int kind;
    int shown; /* this transaction puts a frame on the game's layer: its latch time is a shown frame for the meter */
    int tick;  /* it puts the frame on screen there again: its latch time still tells the panel's refresh */
};

/* A frame that waits for its refresh: always a buffer of the picture part's own. */
#define QUEUE_MAX 10
struct step { f7fg_buffer *buffer; int fence; int game; int hold; }; /* hold: the frame before it once more (a pace of 2) */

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
    int64_t hold_gap; /* the floor: generation is held while rate_gap is over this; 0: none */
    int64_t rate_gap; /* the time between game frames, smoothed, a stall counted as 200 ms at most */
    int slow;         /* the floor holds generation */
    int pace;         /* refreshes a shown frame stays up: 1 or 2 */

    f7fg_layer *layer; /* the game's layer: the one that gets the largest buffers */
    int layer_area;
    int64_t last_ns;
    int have_prev; /* the picture part holds the frame before this one */
    int fails;     /* in a row */

    /* The frames that wait, oldest first, and the one on its way to the screen. */
    struct step q[QUEUE_MAX];
    unsigned q_head, q_len;
    f7fg_layer *q_layer;
    f7fg_txn *tail_txn;  /* the daemon's transaction that carries the newest frame sent, until it is applied */
    uint64_t tail_seq;   /* the completion that moves the queue on; 0 when nothing is on its way */
    int in_flight;       /* a frame was sent and is not yet reported on screen */
    int64_t tail_due;    /* when the newest frame sent is due on screen, or reached it */
    int64_t tail_sent;   /* when it was handed over */
    int tail_by_game;    /* handed over as its game frame came (the queue was empty), not as the frame before it was reported */
    f7fg_buffer *sent;   /* its buffer: a game frame that comes while it is on its way puts it on the daemon's transaction again */
    int fed;             /* the game frame before this one went through the queue */
    uint64_t epoch;      /* goes up whenever the stream is forgotten: a drawing begun before that is thrown away */
    int64_t tail_latch;  /* when the one before it reached the screen, for the spacing */
    int64_t target;      /* the lead aimed for */
    unsigned calm;       /* game frames in a row that found the screen still fed */
    uint64_t seq;

    /* Completion wrappers on transactions that are not applied yet; game: it carries a frame for the game's layer. */
    struct { f7fg_txn *txn; struct wrap *wrap; int game; } reg[REG_SLOTS];

    f7fg_counts counts;

    struct sample drawn_s[METER_DRAWN], shown_s[METER_SHOWN];
    struct ring drawn, shown;
    int64_t last_latch;
    int64_t last_tick; /* when the last frame of the game's layer was taken, a frame sent again included */

    /* The panel's refresh, learnt from the shortest of the last REFRESH_N intervals between frames on the game's layer. */
    int64_t refresh_d[REFRESH_N];
    unsigned refresh_n, refresh_head;
    int64_t panel_ns; /* the panel's refresh as Android states it, when the app passed it on */
} S = { .lock = PTHREAD_MUTEX_INITIALIZER };

/*
 * The picture part takes one caller at a time. Drawing is done under this lock and not under S.lock, so that the
 * report of a frame on screen, which sends the next one, never waits for a drawing or for a game frame's fence.
 * Order: S.lock may be held when this is taken (a reset); this is never held when S.lock is taken.
 */
static pthread_mutex_t gen_lock = PTHREAD_MUTEX_INITIALIZER;

static void reset_generator(int release)
{
    if (!S.ops.generator_reset) return;
    pthread_mutex_lock(&gen_lock);
    S.ops.generator_reset(release);
    pthread_mutex_unlock(&gen_lock);
}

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

/* A frame of the game's layer was taken at `latch`, a new picture or the same one again: the time since the one
   before is a whole number of refreshes, and what the panel's refresh is learnt from. The lock is held. */
static void record_tick(int64_t latch)
{
    if (latch <= 0) return;
    if (S.last_tick > 0 && latch > S.last_tick + 1000000LL) {
        int64_t d = latch - S.last_tick;
        if (d >= 4000000LL && d <= 40000000LL) {
            S.refresh_d[S.refresh_head] = d;
            S.refresh_head = (S.refresh_head + 1) % REFRESH_N;
            if (S.refresh_n < REFRESH_N) S.refresh_n++;
        }
    }
    if (latch > S.last_tick) S.last_tick = latch;
}

/* A new picture reached the screen at `latch`. The lock is held. Two frames latched in one refresh count once: only the later is seen. */
static void record_shown(int64_t latch)
{
    if (latch <= 0) return;
    record_tick(latch);
    if (S.last_latch > 0 && latch > S.last_latch + 1000000LL) ring_add(&S.shown, S.shown_s, METER_SHOWN, latch, latch - S.last_latch);
    else if (S.last_latch > 0 && S.enabled && !S.paused) S.counts.lost_unseen++; /* two frames in one refresh */
    if (latch > S.last_latch) S.last_latch = latch;
}

/* The shortest of the last 32 intervals between frames on screen, or 0 before eight are known. An interval is
   always a whole number of refreshes, and with frame generation working, many are one. The lock is held. */
static int64_t seen_ns(void)
{
    int64_t r = 0;
    unsigned i;
    if (S.refresh_n < 8) return 0;
    for (i = 0; i < S.refresh_n; i++) if (!r || S.refresh_d[i] < r) r = S.refresh_d[i];
    return r;
}

/* One refresh of the panel: what Android states, when the app passed it on. Without that, what was seen on
   screen, which reads a refresh too long whenever no frames reach the screen one refresh apart. The lock is held. */
static int64_t refresh_ns(void)
{
    int64_t seen = seen_ns();
    int64_t r = S.panel_ns ? S.panel_ns : seen;
    /* Frames seen clearly closer together than the stated refresh: the panel runs faster than the app is told
       (Android can state a lower rate to one app), and a queued frame goes out at each of its real refreshes. */
    if (S.panel_ns && seen && seen < S.panel_ns * 3 / 4) r = seen;
    return r ? r : REFRESH_DEFAULT_NS;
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

static void step_free(struct step *st)
{
    if (st->fence >= 0) S.ops.close_fd(st->fence);
}

/* Throws the waiting frames away and forgets the one on its way: its completion no longer moves anything. The lock is held. */
static void drop_queue(void)
{
    if (S.q_len) S.counts.queue_drops++;
    while (S.q_len) {
        struct step *st = &S.q[S.q_head];
        if (st->game) S.counts.real_dropped++;
        step_free(st);
        S.q_head = (S.q_head + 1) % QUEUE_MAX;
        S.q_len--;
    }
    S.q_head = 0;
    S.tail_txn = NULL;
    S.tail_seq = 0;
    S.in_flight = 0;
    S.fed = 0;
}

static void forget_stream(int release)
{
    drop_queue();
    S.have_prev = 0;
    S.sent = NULL; /* the picture part may give its buffers back */
    S.epoch++;
    reset_generator(release);
}

static void smooth(int64_t *avg, int64_t value)
{
    *avg = *avg ? *avg + (value - *avg) / 8 : value;
}

static void completed(void *context, f7fg_done *stats);

/*
 * Sends the oldest waiting frame, for the refresh after the one at `latch`. The lock is held.
 * It is only ever called once the frame before it is reported on screen, and it asks for no time of its own:
 * Android then takes it at its next refresh, and two of our frames can never land in one refresh, which a time
 * asked for in advance cannot promise without knowing how far ahead of the screen Android composes.
 */
static void send_next(int64_t latch)
{
    struct step st = S.q[S.q_head];
    f7fg_txn *txn = S.ops.txn_create();
    struct wrap *w;
    int64_t r = refresh_ns();

    S.q_head = (S.q_head + 1) % QUEUE_MAX;
    S.q_len--;
    if (st.hold) { /* the frame on screen once more: it stays up one refresh longer, and its report sends the next */
        st.buffer = S.sent;
        st.fence = -1;
    }
    if (!txn || !st.buffer) {
        if (txn) S.ops.txn_delete(txn);
        step_free(&st);
        drop_queue();
        return;
    }
    S.ops.txn_set_buffer(txn, S.q_layer, st.buffer, st.fence); /* the system closes the fence */
    S.sent = st.buffer;
    S.tail_sent = S.ops.now_ns();
    S.tail_by_game = 0;
    w = calloc(1, sizeof(*w));
    if (w) {
        w->kind = WRAP_OWN;
        w->shown = !st.hold;
        w->tick = 1;
        w->seq = S.tail_seq = ++S.seq;
        S.ops.txn_set_on_complete(txn, w, completed);
        S.in_flight = 1;
    } else {
        S.tail_seq = 0; /* nothing will report this one: whatever still waits goes with the next game frame */
        S.in_flight = 0;
    }
    S.tail_due = latch + r;
    S.ops.txn_apply(txn);
    S.ops.txn_delete(txn);
    if (st.hold) return;
    if (st.game) S.counts.real_shown++; else S.counts.generated++;
}

static void completed(void *context, f7fg_done *stats)
{
    struct wrap *w = context;
    int64_t latch = S.ops.latch_time ? S.ops.latch_time(stats) : -1;

    pthread_mutex_lock(&S.lock);
    if (w->shown) record_shown(latch);
    else if (w->tick) record_tick(latch);
    if (w->seq && w->seq == S.tail_seq && !S.tail_txn) { /* the newest frame sent is on screen: the next one goes */
        int64_t at = latch > 0 ? latch : S.tail_due;
        int64_t r = refresh_ns();
        if (latch > 0) { /* how long after Android took the frame we hear of it: the next frame must still make the next refresh */
            int64_t late = S.ops.now_ns() - latch;
            if (late >= 0 && late < 1000000000LL) smooth(&S.counts.callback_ns, late);
        }
        if (S.tail_due > 0 && at > S.tail_due + r / 2 && at - S.tail_due < 1000000000LL) {
            uint64_t n = (uint64_t)((at - S.tail_due + r / 2) / r);
            if (S.pace > 1) n = (n + (uint64_t)S.pace - 1) / (uint64_t)S.pace; /* in shown-frame slots */
            if (S.tail_by_game && S.tail_due - S.tail_sent < r / 2) { /* its game frame came under half a refresh before its turn */
                S.counts.lost_game_late += n;
                S.counts.underruns++;
                S.calm = 0;
                if (S.target && S.target < 2 * r) S.target += r / 4;
            } else {
                S.counts.lost_late_show += n; /* the system took it late, we heard late of the frame before, or the drawing was slow */
            }
        }
        if (S.tail_latch > 0 && at > S.tail_latch && at - S.tail_latch < 100000000LL) smooth(&S.counts.spacing_ns, at - S.tail_latch);
        S.tail_latch = at;
        S.tail_due = at;
        S.tail_seq = 0;
        S.in_flight = 0;
        if (S.q_len) send_next(at);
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
    if (!S.max_gap) S.max_gap = 100 * 1000000LL;
    if (S.pace < 1) S.pace = 1;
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
        S.last_tick = 0;
        S.paused = 0;
        S.tail_due = S.tail_latch = 0;
        S.target = 0;
        S.calm = 0;
        S.rate_gap = 0;
        S.slow = 0;
        forget_refresh();
        memset(&S.counts, 0, sizeof(S.counts));
    }
    pthread_mutex_unlock(&S.lock);
}

void f7fg_present_tune(int hold_gap_ms, int pace)
{
    pthread_mutex_lock(&S.lock);
    S.hold_gap = hold_gap_ms > 0 ? (int64_t)hold_gap_ms * 1000000LL : 0;
    if (!S.hold_gap) S.slow = 0;
    pace = pace >= 2 ? 2 : 1;
    if (S.pace != pace) {
        S.pace = pace;
        if (S.ready && S.enabled) drop_queue(); /* the frames that wait were counted out for the other pace */
    }
    pthread_mutex_unlock(&S.lock);
}

void f7fg_present_refresh(int64_t ns)
{
    pthread_mutex_lock(&S.lock);
    S.panel_ns = ns >= 2000000LL && ns <= 100000000LL ? ns : 0;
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
        S.last_tick = 0;
        if (!S.enabled) { S.layer = NULL; S.layer_area = 0; S.last_ns = 0; }
    }
    pthread_mutex_unlock(&S.lock);
}

void f7fg_present_pause(int paused)
{
    pthread_mutex_lock(&S.lock);
    if (S.paused != (paused != 0)) {
        S.paused = paused != 0;
        if (S.ready && S.enabled) { /* the frames that wait go; the stored frames are forgotten, the memory stays */
            drop_queue();
            S.have_prev = 0;
            S.epoch++;
            reset_generator(0);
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
    out->counts.slow = S.slow;
    out->counts.pace = S.pace < 1 ? 1 : S.pace;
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
    out->slow = S.slow;
    out->pace = S.pace < 1 ? 1 : S.pace;
    pthread_mutex_unlock(&S.lock);
}

void f7fg_hook_set_buffer(f7fg_txn *txn, f7fg_layer *layer, f7fg_buffer *buffer, int fence)
{
    int width = 0, height = 0, game = 0, k = 1, plain = 1, frames = 1, pace, idle, made, copy, i, j;
    f7fg_buffer *outs[F7FG_STEPS_MAX] = { NULL };
    int out_fences[F7FG_STEPS_MAX];
    struct step head;
    int64_t now, gap, r, lead, late, base;
    uint64_t epoch;

    for (i = 0; i < F7FG_STEPS_MAX; i++) out_fences[i] = -1;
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
    if (gap > 0 && gap < 1000000000LL) {
        smooth(&S.counts.gap_ns, gap);
        /* For the floor a stall counts as 200 ms at most: one long frame must not hold generation for seconds. */
        smooth(&S.rate_gap, gap < 200000000LL ? gap : 200000000LL);
    }
    if (!S.hold_gap) S.slow = 0;
    else if (!S.slow && S.rate_gap > S.hold_gap) S.slow = 1;
    else if (S.slow && S.rate_gap < S.hold_gap - S.hold_gap / 10) S.slow = 0;
    pace = S.pace < 1 ? 1 : S.pace;
    ring_add(&S.drawn, S.drawn_s, METER_DRAWN, now, gap);
    if (!S.enabled || S.paused) { /* only measuring: the frame goes straight to the screen */
        drop_queue();
        S.have_prev = 0;
        S.counts.passed++;
        goto pass;
    }

    r = refresh_ns();
    if (!S.target) S.target = r;
    if (S.target < r / 2) S.target = r / 2; /* the panel changed its rate */
    if (S.target > 2 * r) S.target = 2 * r;
    S.counts.refresh_ns = r;
    S.counts.seen_ns = seen_ns();
    /* A frame that was sent and never reported (its transaction was lost), or a queue nothing moves: start again. */
    if ((S.in_flight || S.tail_txn) && now - S.tail_due > 8 * r) drop_queue();
    if (!S.in_flight && !S.tail_txn && S.q_len) drop_queue();
    if ((S.in_flight || S.tail_txn) && !S.sent) drop_queue();
    idle = !S.in_flight && !S.tail_txn;
    /* The lead: how long until the refresh this frame's first step can have. Idle, that is the refresh after the
       last frame shown; else the one after everything sent and waiting. */
    base = S.tail_due > S.last_latch ? S.tail_due : S.last_latch;
    lead = idle ? (base > 0 ? base + r - now : r / 2) : S.tail_due + (int64_t)(S.q_len + 1) * r - now;
    late = idle && lead < 0 ? (-lead) / r + 1 : 0; /* refreshes that already went by without a new frame */
    if (late) lead += late * r;                    /* the refresh it can still have */

    if (S.have_prev && !S.slow && gap >= S.min_gap && gap <= S.max_gap) {
        /* As many refreshes as the gap holds, one more when the lead is short of its aim by a refresh or more
           (the motion runs a little slower for one game frame and the queue fills), one fewer when it is over by
           a refresh or more (catching up). */
        int64_t want = gap + (S.target - lead) / 2;
        plain = (int)((gap + r / 2) / r);
        k = (int)((want + r / 2) / r);
        if (k > plain + 1) k = plain + 1;
        if (k < plain - 1) k = plain - 1;
        if (k > F7FG_STEPS_MAX) k = F7FG_STEPS_MAX;
        if (k < 1) k = 1;
        /* How many of those refreshes get a picture of their own: all of them, or with a pace of 2 every second
           one, counted from the plain number so that it does not change when the lead is steered. */
        frames = pace > 1 ? plain / pace : k;
        if (frames > k) frames = k;
        if (frames < 1) frames = 1;
        smooth(&S.counts.lead_ns, lead);
        if (late && S.fed) { /* it came after the screen ran dry: aim for a longer lead, up to two refreshes */
            S.counts.underruns++;
            S.counts.lost_game_late += (uint64_t)((late + pace - 1) / pace);
            S.calm = 0;
            if (S.target < 2 * r) S.target += r / 4;
        } else if (++S.calm >= 240) { /* about 8 s without that: a shorter lead will do, down to half a refresh */
            S.calm = 0;
            if (S.target > r / 2 + r / 8) S.target -= r / 8;
        }
    }
    else if ((gap > S.max_gap || (S.slow && gap >= S.min_gap)) && gap < 1000000000LL) {
        /* Too far apart for an in-between frame, or the game is under the floor: these refreshes repeat. */
        int64_t slot = r * pace;
        int64_t n = (gap + slot / 2) / slot - 1;
        if (n > 0) S.counts.lost_game_slow += (uint64_t)n;
        if (S.slow && S.have_prev && gap <= S.max_gap) S.counts.held_slow++;
    }
    if (S.q_len + (unsigned)k > QUEUE_MAX) { /* too far behind to be worth showing: start again from this frame */
        drop_queue();
        idle = 1;
        k = 1;
        frames = 1;
    }
    S.counts.target_ns = S.target;

    /* A frame shown at once by the daemon's own transaction needs no copy; one that waits its turn does. */
    copy = !(idle && frames == 1);
    epoch = S.epoch;
    pthread_mutex_unlock(&S.lock);
    pthread_mutex_lock(&gen_lock);
    made = S.ops.generate(buffer, fence, width, height, frames, copy, outs, out_fences);
    pthread_mutex_unlock(&gen_lock);
    pthread_mutex_lock(&S.lock);
    if (epoch != S.epoch || !S.enabled || S.paused || S.layer != layer) {
        /* The stream was ended, held or switched off while this was drawn: what was drawn is of no use. */
        for (i = 0; i < made; i++) if (out_fences[i] >= 0) S.ops.close_fd(out_fences[i]);
        forget_stream(0);
        goto pass;
    }
    /* Frames may have reached the screen meanwhile, and the queue moved on. */
    now = S.ops.now_ns();
    idle = !S.in_flight && !S.tail_txn;
    base = S.tail_due > S.last_latch ? S.tail_due : S.last_latch;
    if (made < 0) {
        S.counts.failed++;
        S.have_prev = 0;
        drop_queue();
        if (++S.fails >= 5) {
            S.enabled = 0;
            say("frame generation switched itself off: the picture part failed five times in a row");
        }
        goto pass;
    }
    S.fails = 0;
    S.have_prev = 1;
    if (made == 0) { /* nothing to queue: the first frame, a 60 fps game, or the drawing failed */
        if (!idle) drop_queue();
        S.counts.passed++;
        S.tail_due = now; /* about: its completion is not followed */
        S.fed = 0;
        goto pass;
    }

    S.q_layer = layer;
    for (i = 0; i < made; i++) {
        struct step *st = &S.q[(S.q_head + S.q_len) % QUEUE_MAX];
        /* With a pace of 2 the k refreshes are shared out among the pictures made: each stays up k / made
           refreshes, and the last ones, the game's own frame first, take the odd refreshes left over. */
        int stay = pace > 1 && made > 0 ? k / made + (i >= made - k % made ? 1 : 0) : 1;
        st->buffer = outs[i];
        st->fence = out_fences[i];
        st->game = i == made - 1;
        st->hold = 0;
        S.q_len++;
        for (j = 1; j < stay && S.q_len < QUEUE_MAX; j++) {
            struct step *again = &S.q[(S.q_head + S.q_len) % QUEUE_MAX];
            again->buffer = NULL;
            again->fence = -1;
            again->game = 0;
            again->hold = 1;
            S.q_len++;
        }
    }
    S.fed = 1;
    if (frames > 1) {
        S.counts.segments++;
        S.counts.steps_sum += (uint64_t)k;
    }
    if (k > plain) S.counts.stretched++;
    if (k < plain) S.counts.shrunk++;
    if (idle) {
        /* Nothing is on its way: the daemon's transaction shows the oldest waiting frame at the next refresh,
           and its completion sends the one after. */
        head = S.q[S.q_head];
        S.q_head = (S.q_head + 1) % QUEUE_MAX;
        S.q_len--;
        S.tail_due = now > base && base > 0 ? base + ((now - base) / r + 1) * r : now + r / 2;
        S.tail_sent = now;
        S.tail_by_game = 1;
        S.tail_txn = txn;
        S.tail_seq = ++S.seq; /* from here on only this transaction's completion moves the queue */
        S.in_flight = 1;
        S.sent = head.buffer;
        if (head.game) S.counts.real_shown++; else S.counts.generated++;
        mark_game(txn);
    } else {
        /* A frame of ours is on its way and its completion sends the next. The daemon's transaction must still
           carry a buffer, and whatever it carries may reach the screen in the same refresh as that frame or in
           the next: so it carries that same frame again, which changes nothing in either case. */
        head.buffer = S.sent;
        head.fence = -1;
        head.game = 0;
    }
    pthread_mutex_unlock(&S.lock);
    if (fence >= 0) S.ops.close_fd(fence); /* the game's own buffer is not shown: its fence has done its work in generate() */
    S.ops.txn_set_buffer(txn, layer, head.buffer, head.fence);
    return;

pass_and_forget:
    game = 0;
    if (S.ready && S.layer && layer == S.layer) {
        forget_stream(0);
        S.last_ns = 0;
        S.last_latch = 0;
        S.last_tick = 0;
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
    int i, tail, game = 0;

    pthread_mutex_lock(&S.lock);
    tail = S.tail_txn == txn;
    for (i = 0; i < REG_SLOTS; i++) if (S.reg[i].txn == txn) { w = S.reg[i].wrap; game = S.reg[i].game; }
    if ((tail || game) && !w) { /* the daemon asked for no completion on this transaction: ask for our own */
        own = calloc(1, sizeof(*own));
        w = own;
    }
    if (w) {
        if (tail) w->seq = S.tail_seq;
        if (game) w->shown = 1;
    } else if (tail) {
        S.tail_seq = 0; /* nothing will report it: whatever waits goes with the next game frame */
        S.in_flight = 0;
    }
    if (tail) S.tail_txn = NULL;
    for (i = 0; i < REG_SLOTS; i++) if (S.reg[i].txn == txn) { S.reg[i].txn = NULL; S.reg[i].wrap = NULL; S.reg[i].game = 0; }
    pthread_mutex_unlock(&S.lock);
    if (own) S.ops.txn_set_on_complete(txn, own, completed);
    S.ops.txn_apply(txn);
}

void f7fg_hook_delete(f7fg_txn *txn)
{
    int i;

    pthread_mutex_lock(&S.lock);
    if (S.tail_txn == txn) drop_queue(); /* never applied: the frame it carried is lost, and the ones after it would be late */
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
        if (S.q_layer == layer) drop_queue();
        if (S.layer == layer) {
            forget_stream(1);
            S.layer = NULL;
            S.layer_area = 0;
            S.last_ns = 0;
            S.last_latch = 0;
            S.last_tick = 0;
        }
    }
    pthread_mutex_unlock(&S.lock);
}
