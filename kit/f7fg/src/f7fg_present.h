/*
 * F7 frame generation, the timing part: where the in-between frame goes on the screen.
 *
 * GameNative's display daemon shows each game frame by putting its buffer on an Android surface layer
 * (ASurfaceTransaction_setBuffer, then apply). This module stands in for those calls. When a frame N arrives
 * and generation is on, it makes as many frames between N-1 and N as the time between the two holds screen
 * refreshes, less one (one at 30 fps on a 60 Hz panel, two at 20 fps), and queues them with a copy of N. The
 * screen then gets one queued frame every refresh: the daemon's own transaction carries the first, and each
 * time Android reports a frame on screen a transaction of ours sends the next. The count is steered so a small
 * lead stays in the queue (about one refresh; more after frames came late, less when all is calm), which is what
 * keeps the screen fed when the game's frames come unevenly. Queued frames are copies in buffers of ours, so the
 * daemon's bookkeeping stays true: it may hand a buffer back to the game as soon as its transaction is done.
 *
 * It knows nothing about Android or OpenGL: the system calls and the picture part come in through f7fg_ops,
 * so the logic can be tested on a desktop with stand-ins (test/host_present.c).
 *
 * Original code of this project, GPL-3.0-or-later.
 */
#ifndef F7FG_PRESENT_H
#define F7FG_PRESENT_H

#include <stddef.h>
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

typedef struct f7fg_buffer f7fg_buffer; /* AHardwareBuffer */
typedef struct f7fg_layer f7fg_layer;   /* ASurfaceControl */
typedef struct f7fg_txn f7fg_txn;       /* ASurfaceTransaction */
typedef struct f7fg_done f7fg_done;     /* ASurfaceTransactionStats */
typedef void (*f7fg_on_complete)(void *context, f7fg_done *stats);

#define F7FG_STEPS_MAX 6 /* at most five frames between two game frames, and the game frame: a 10 fps game on a 60 Hz screen */

typedef struct f7fg_ops {
    /* The system's own functions. */
    f7fg_txn *(*txn_create)(void);
    void (*txn_delete)(f7fg_txn *txn);
    void (*txn_apply)(f7fg_txn *txn);
    void (*txn_set_buffer)(f7fg_txn *txn, f7fg_layer *layer, f7fg_buffer *buffer, int fence);
    void (*txn_set_on_complete)(f7fg_txn *txn, void *context, f7fg_on_complete callback);
    int64_t (*latch_time)(f7fg_done *stats); /* nanoseconds, or -1; may be NULL */
    void (*buffer_acquire)(f7fg_buffer *buffer);
    void (*buffer_release)(f7fg_buffer *buffer);
    /* 0 and the size if this buffer is one the picture part can read (8-bit RGBA or RGBX, one layer). */
    int (*buffer_describe)(f7fg_buffer *buffer, int *width, int *height);
    int64_t (*now_ns)(void);
    void (*close_fd)(int fd);
    /*
     * The picture part. Stores the frame in `in` (waiting for in_fence first; it never closes it). With steps of
     * 2 or more it also draws steps-1 frames between the one stored before and this one, at 1/steps, 2/steps, ...
     * of the way; with copy_self a copy of the frame itself after them. out[] and out_fence[] (room for
     * F7FG_STEPS_MAX each) get the buffers to show, in order, and a fence each (or -1). Returns how many it
     * made: all that were asked for, or 0 when the drawing failed; -1 when the frame was not stored.
     */
    int (*generate)(f7fg_buffer *in, int in_fence, int width, int height, int steps, int copy_self, f7fg_buffer **out, int *out_fence);
    /* Forget the stored frames; with release set, also give back the picture part's memory (the stream ended). */
    void (*generator_reset)(int release);
    void (*log)(const char *line);
} f7fg_ops;

void f7fg_present_init(const f7fg_ops *ops);

/*
 * enabled: generate or pass every frame through untouched.
 * min_gap_ms, max_gap_ms: only frames that arrive this far apart get an in-between frame (a 30 fps game on a
 * 60 Hz screen: 33 ms). Closer together there is no room on the screen; further apart the picture stood still.
 */
void f7fg_present_configure(int enabled, int min_gap_ms, int max_gap_ms);

/*
 * The floor and the goal (13 Dec 2026).
 * hold_gap_ms: generation is held (every frame passes as it is) while the game's frames are, smoothed, further
 * apart than this, and comes back once they are under nine tenths of it: 50 holds it under 20 fps and brings it
 * back at 22. One limit on each frame's own gap would switch frame by frame near the limit. 0: no floor.
 * pace: how many screen refreshes each shown frame stays up. 1: a new frame every refresh (60 on a 60 Hz panel).
 * 2: a new frame every second refresh (30 on a 60 Hz panel): half the in-between frames, each from the same
 * search, and a game that draws 15 gets one in-between frame a game frame instead of three.
 */
void f7fg_present_tune(int hold_gap_ms, int pace);

/* Called in place of the system's functions by the code that is being stood in for. */
void f7fg_hook_set_buffer(f7fg_txn *txn, f7fg_layer *layer, f7fg_buffer *buffer, int fence);
void f7fg_hook_set_on_complete(f7fg_txn *txn, void *context, f7fg_on_complete callback);
void f7fg_hook_apply(f7fg_txn *txn);
void f7fg_hook_delete(f7fg_txn *txn);
/* Call before the system's ASurfaceControl_release. */
void f7fg_hook_layer_release(f7fg_layer *layer);

typedef struct f7fg_counts {
    uint64_t frames_in;     /* game frames seen on the game's layer */
    uint64_t generated;     /* in-between frames sent to the screen */
    uint64_t real_shown;    /* game frames sent to the screen through the queue (as a copy) */
    uint64_t real_dropped;  /* game frames thrown away with the queue (it overflowed, stalled or the layer went) */
    uint64_t passed;        /* game frames shown directly (too close, too far apart, the first, or generation held) */
    uint64_t failed;        /* the picture part could not take the frame */
    uint64_t segments;      /* game frames that got at least one in-between frame */
    uint64_t steps_sum;     /* screen refreshes given to those, in all: steps_sum / segments is the steps a game frame */
    uint64_t stretched;     /* times one more in-between frame than the plain count was made, to build up the lead */
    uint64_t shrunk;        /* times one fewer, to catch up */
    uint64_t underruns;     /* game frames that came after the screen had already run out of new frames */
    /* Why a refresh got no new frame, counted in refreshes (the frame meter's "why"): */
    /* With a pace of 2 they are counted in shown-frame slots of two refreshes: a slot that got no new frame. */
    uint64_t lost_game_late; /* the game's frame came after the queue had run dry, or too close to its refresh to make it */
    uint64_t lost_game_slow; /* the game's frames were further apart than generation covers, or the floor held it */
    uint64_t lost_late_show; /* a frame handed over in good time reached the screen a refresh or more late */
    uint64_t lost_unseen;    /* frames that reached the screen in the same refresh as the next one: never seen */
    uint64_t queue_drops;    /* times the queue was thrown away with frames in it (overflow, a lost transaction) */
    uint64_t held_slow;      /* game frames passed as they are because the game was under the floor (f7fg_present_tune) */
    int slow;                /* 1 while the floor holds generation */
    int pace;                /* refreshes a shown frame stays up: 1, or 2 for the 30 fps goal */
    int64_t refresh_ns;      /* one refresh of the panel: as Android states it, else as seen on screen */
    int64_t seen_ns;         /* the shortest time between two frames on screen lately; 0 when not known */
    int64_t gap_ns;         /* smoothed time between game frames */
    int64_t spacing_ns;     /* smoothed time between two queued frames reaching the screen */
    int64_t lead_ns;        /* smoothed lead: how long before its turn on screen a game frame's first step was ready */
    int64_t target_ns;      /* the lead aimed for */
    int64_t callback_ns;    /* smoothed time from Android taking a frame to our hearing of it */
    int enabled;
} f7fg_counts;

void f7fg_present_counts(f7fg_counts *out);

/* The panel's refresh in nanoseconds, as Android states it (the app passes it on); 0: not known, learn it from the screen. */
void f7fg_present_refresh(int64_t ns);

/*
 * The frame meter. It reads the same two things whether generation is on, held or off: when each game frame
 * arrives (drawn) and when Android latched each frame for the screen (shown). Times in ms.
 */
#define F7FG_METER_RECENT 64
typedef struct f7fg_meter {
    int enabled, paused, watching;
    double seconds;       /* the stretch the figures cover */
    int drawn_n;          /* game frames in it */
    double drawn_fps, gap_p50, gap_p95, gap_p99, gap_max; /* the time between game frames */
    int shown_n;          /* frames that reached the screen */
    double shown_fps, shown_p50, shown_p95, shown_max;    /* how long each stayed up */
    double even;          /* the share (0..1) that stayed up the usual time, within 3 ms */
    int hitches;          /* how many stayed up over one and a quarter times the usual, plus 1 ms */
    int recent_n;
    float recent[F7FG_METER_RECENT]; /* the newest shown times, oldest first */
    f7fg_counts counts;
} f7fg_meter;

/* Measure the game's layer even while generation is off (frames still pass straight through). */
void f7fg_present_watch(int on);
/* Hold generation without giving back the picture part's memory, for an A/B inside one session. */
void f7fg_present_pause(int paused);
/* The figures of the last window_ms. */
void f7fg_present_meter(int window_ms, f7fg_meter *out);

#ifdef __cplusplus
}
#endif
#endif
