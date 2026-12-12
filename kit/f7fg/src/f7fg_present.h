/*
 * F7 frame generation, the timing part: where the in-between frame goes on the screen.
 *
 * GameNative's display daemon shows each game frame by putting its buffer on an Android surface layer
 * (ASurfaceTransaction_setBuffer, then apply). This module stands in for those calls. When a frame N arrives
 * and generation is on, the daemon's own transaction shows the in-between frame of N-1 and N instead, and as
 * soon as Android reports that one on screen, a second transaction shows N itself. The daemon's bookkeeping
 * (which buffer is on screen, when the game may draw into a buffer again) stays true: N is on the layer when
 * the daemon's next transaction replaces it.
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
     * The picture part. Stores the frame in `in` (waiting for in_fence first; it never closes it). With
     * interpolate set it also draws the frame between the one stored before and this one: *out is then the
     * buffer to show and *out_fence its fence (or -1). Returns 0 when the frame is stored, -1 when not.
     */
    int (*generate)(f7fg_buffer *in, int in_fence, int width, int height, int interpolate, f7fg_buffer **out, int *out_fence);
    /* Forget the stored frames; with release set, also give back the picture part's memory (the stream ended). */
    void (*generator_reset)(int release);
    void (*log)(const char *line);
    /* Optional (NULL when absent): ASurfaceTransaction_setDesiredPresentTime, CLOCK_MONOTONIC nanoseconds. */
    void (*txn_set_present_time)(f7fg_txn *txn, int64_t when_ns);
} f7fg_ops;

void f7fg_present_init(const f7fg_ops *ops);

/*
 * enabled: generate or pass every frame through untouched.
 * min_gap_ms, max_gap_ms: only frames that arrive this far apart get an in-between frame (a 30 fps game on a
 * 60 Hz screen: 33 ms). Closer together there is no room on the screen; further apart the picture stood still.
 */
void f7fg_present_configure(int enabled, int min_gap_ms, int max_gap_ms);

/* Called in place of the system's functions by the code that is being stood in for. */
void f7fg_hook_set_buffer(f7fg_txn *txn, f7fg_layer *layer, f7fg_buffer *buffer, int fence);
void f7fg_hook_set_on_complete(f7fg_txn *txn, void *context, f7fg_on_complete callback);
void f7fg_hook_apply(f7fg_txn *txn);
void f7fg_hook_delete(f7fg_txn *txn);
/* Call before the system's ASurfaceControl_release. */
void f7fg_hook_layer_release(f7fg_layer *layer);

typedef struct f7fg_counts {
    uint64_t frames_in;     /* game frames seen on the game's layer */
    uint64_t generated;     /* in-between frames shown */
    uint64_t real_shown;    /* game frames shown after their in-between frame */
    uint64_t real_dropped;  /* game frames that were overtaken by the next one before their turn */
    uint64_t passed;        /* game frames shown directly (too close, too far apart, or the first) */
    uint64_t failed;        /* the picture part could not take the frame */
    uint64_t carried;       /* game frames shown late by one refresh instead of dropped: the next came too soon */
    int64_t gap_ns;         /* smoothed time between game frames */
    int64_t spacing_ns;     /* smoothed time from an in-between frame reaching the screen to its game frame */
    int enabled;
} f7fg_counts;

void f7fg_present_counts(f7fg_counts *out);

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
