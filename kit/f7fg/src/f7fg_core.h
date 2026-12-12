/*
 * F7 frame generation, the picture part: given two game frames, draw the frame halfway between them.
 *
 * Original code of this project (GPL-3.0-or-later). It contains no code, shaders or data from Lossless
 * Scaling, lsfg-vk or any vendor frame generator. The method is textbook motion-compensated frame
 * interpolation: a coarse-to-fine, two-sided block search on brightness finds, for each 8x8 block of the
 * middle frame, where it was in the earlier frame and where it is in the later one; the middle frame is the
 * average of those two places, with fall-backs where the search cannot be trusted.
 *
 * Needs an OpenGL ES 3.0 context that can render to half-float textures (ES 3.2, or
 * EXT_color_buffer_half_float / EXT_color_buffer_float). Every call needs that context current.
 */
#ifndef F7FG_CORE_H
#define F7FG_CORE_H

#include <stddef.h>

#ifdef __cplusplus
extern "C" {
#endif

typedef struct f7fg_core f7fg_core;

/* GL_TEXTURE_2D or GL_TEXTURE_EXTERNAL_OES (0x8D65). */
#define F7FG_TARGET_2D 0x0DE1
#define F7FG_TARGET_EXTERNAL 0x8D65

/* debug: 0 normal; 1 motion as colour; 2 trust (white = motion used, black = fall-back). */
typedef struct f7fg_params {
    float cut;        /* share of badly matching blocks (0..1) above which the two frames count as unrelated; default 0.6 */
    float bad;        /* match error (0..1) from which a block counts as badly matching; default 0.03 */
    float trust_lo;   /* colour difference between the two motion samples where trust starts to fall; default 0.06 */
    float trust_hi;   /* ... and where it reaches zero; default 0.25 */
    float still_lo;   /* a pixel that changed less than this between the frames is kept as it is; default 0.010 */
    float still_hi;   /* ... blending out by here; default 0.030 */
    int debug;
} f7fg_params;

void f7fg_default_params(f7fg_params *p);

/* width, height: the frame size. with_external: also build the program that reads GL_TEXTURE_EXTERNAL_OES. */
f7fg_core *f7fg_core_create(int width, int height, int with_external, char *err, size_t err_len);
void f7fg_core_destroy(f7fg_core *c);
void f7fg_core_set_params(f7fg_core *c, const f7fg_params *p);
/* 1 if the long search (motion past about 96 px a frame at 1280x720) could be built on this GPU driver, else 0. */
int f7fg_core_long_search(const f7fg_core *c);

/* Copies the frame in tex into the core; the frame pushed before becomes "the earlier frame". Returns 0, or -1. */
int f7fg_core_push(f7fg_core *c, unsigned tex, unsigned target);
/* Forgets the stored frames (after a pause in the stream). */
void f7fg_core_reset(f7fg_core *c);
/* How many frames are stored for making frames (0, 1 or 2; a third is kept for the check). */
int f7fg_core_frames(const f7fg_core *c);

/*
 * Draws the frame at time t (0 = the earlier frame, 1 = the later one; 0.5 for doubling) into framebuffer fbo,
 * which must be width x height. Returns 0, or -1 if fewer than two frames are stored.
 */
int f7fg_core_interpolate(f7fg_core *c, unsigned fbo, float t);

/* Draws the newest stored frame itself into fbo: a copy that stays valid when the game draws into its buffer again. */
int f7fg_core_copy(f7fg_core *c, unsigned fbo);

/*
 * The mean match error (0..1) of the last interpolate call, and the share of badly matching blocks, read back
 * from the GPU. For tests and tuning only:
 * a read-back stalls the GPU, so the app never calls it while playing.
 */
float f7fg_core_last_error(f7fg_core *c, float *bad_share);

/* The share of blocks (0..1) whose motion was at the long search's reach, as of the last f7fg_core_last_error call. */
float f7fg_core_last_fast(const f7fg_core *c);

/*
 * The check: how right are the frames this makes? With three frames stored it makes the middle one from the
 * oldest and the newest, as it would make an in-between frame, and compares it with the real middle frame the
 * game drew. That is twice the motion an in-between frame shown on screen spans, so it reads worse than they
 * are; it is still the only measure against a true picture. Costs one more search and drawing.
 *
 * f7fg_core_probe draws it (returns 0, or -1 with fewer than three frames); call it right after a push and
 * before interpolate. f7fg_core_probe_read reads the result back, which waits for the GPU if it has not
 * finished: call it a frame or more later. Errors are 0..1 of full brightness; shares are 0..1 of the
 * picture's 32 px cells.
 */
#define F7FG_PROBE_WRONG 0.04f /* a cell is counted as clearly wrong from this mean error on */
typedef struct f7fg_probe {
    float error;      /* mean error of the made frame against the real one */
    float error_mix;  /* the same for a plain mix of the two outer frames: what no motion search at all would give */
    float worst;      /* mean error of the worst 2 % of cells */
    float wrong;      /* share of cells clearly wrong */
    float fast;       /* share of cells whose motion was at the search's reach */
    /* The clearly wrong cells by the likeliest cause (they add up to `wrong`): */
    float why_fast;   /* most cells for 80 px around are wrong too, or the motion was at the search's reach: the search
                         lost the motion of a whole area (too fast for it, or too busy to follow) */
    float why_edge;   /* neighbouring blocks moved differently: the edge of a moving thing, or vectors that wobble */
    float why_match;  /* vectors agree and are in reach, yet the result is worse than a plain mix: a wrong match */
    float why_new;    /* none of these: something appeared or was hidden, or the light changed */
    float worst_x, worst_y; /* the centre of the worst cell, 0..1 from the left and from the stored frame's first row (the top) */
} f7fg_probe;

int f7fg_core_probe(f7fg_core *c);
int f7fg_core_probe_read(f7fg_core *c, f7fg_probe *out);

#ifdef __cplusplus
}
#endif
#endif
