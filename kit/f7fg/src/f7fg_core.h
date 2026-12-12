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

/* Copies the frame in tex into the core; the frame pushed before becomes "the earlier frame". Returns 0, or -1. */
int f7fg_core_push(f7fg_core *c, unsigned tex, unsigned target);
/* Forgets the stored frames (after a pause in the stream). */
void f7fg_core_reset(f7fg_core *c);
/* How many frames are stored (0, 1 or 2). */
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

#ifdef __cplusplus
}
#endif
#endif
