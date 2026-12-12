/*
 * F7 frame generation, the picture part. See f7fg_core.h.
 *
 * Original code of this project, GPL-3.0-or-later. No code, shader or data from Lossless Scaling, lsfg-vk or
 * any vendor frame generator is used here.
 *
 * Passes, for a 1280x720 frame:
 *   push:    copy the frame (1280x720 RGBA8); its brightness at half size (640x360 R8) with a mip chain.
 *   long:    40x23 blocks, full search of +-6 by +-4 texels on brightness mip 4 (40x22): motion up to about
 *            +-380 px sideways and +-250 px up and down, roughly; smoothed like the stages below.
 *   stage 0: 40x23 blocks, full search of +-3 texels on brightness mip 3 (80x45): motion up to +-96 px, and
 *            +-1 texel around the long search's vector where that is further out.
 *   stage 1: 80x45, on mip 2: the best of its own and its neighbours' vectors, then +-2 texels in half texels.
 *   stage 2: 160x90, on mip 1: the same, +-1 texel in half texels.
 *   stage 3: 160x90, on mip 0: the same, then +-1 and +-0.5 texel (1 px of the frame).
 *   stats:   the mean match error of the picture (40x23 R8, mip chain down to one texel).
 *   final:   1280x720: both frames sampled along the vector; fall-backs where the search cannot be trusted;
 *            near the frame's edge the vector of the picture further inside (further still when it moves fast).
 *
 * "Two-sided": a vector h belongs to a block of the middle frame; the block is compared at c - h in the
 * earlier frame and c + h in the later one, so every pixel of the middle frame gets a vector and no holes open.
 */
#include "f7fg_core.h"

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include <GLES3/gl3.h>

#ifndef GL_TEXTURE_EXTERNAL_OES
#define GL_TEXTURE_EXTERNAL_OES 0x8D65
#endif

#define STAGES 4

struct f7fg_core {
    int w, h;       /* the frame */
    int lw, lh;     /* brightness, mip 0 */
    int luma_levels;
    GLuint rgb[3], luma[3]; /* the newest three frames: the two a frame is made from, and one more for the check */
    int cur, frames;
    int pa, pb;     /* the pair the search runs on */
    int flow_ready; /* the motion between the two newest frames has been searched: more frames of the pair reuse it */
    GLuint probe_rgb, probe_grid; /* the check: a frame made from the oldest and the newest, and its error by 32 px cell */
    int probe_drawn;
    float last_fast;
    GLuint flow[STAGES];
    GLuint smooth[STAGES - 1]; /* flow[i] with every block pulled towards its sure neighbours */
    int fw[STAGES], fh[STAGES];
    GLuint far, far_smooth; /* the long search's vectors: where to look when the picture moves further than the first search reaches */
    GLuint stats;
    int stats_levels;
    GLuint fbo, vao;
    GLuint p_copy2d, p_copyext, p_luma, p_far, p_search, p_smooth, p_refine, p_stats, p_final, p_err;
    f7fg_params params;
};

static const char VS[] =
    "#version 300 es\n"
    "out vec2 vUv;\n"
    "void main() {\n"
    "    vec2 p = vec2(float((gl_VertexID << 1) & 2), float(gl_VertexID & 2));\n"
    "    vUv = p;\n"
    "    gl_Position = vec4(p * 2.0 - 1.0, 0.0, 1.0);\n"
    "}\n";

static const char FS_COPY2D[] =
    "#version 300 es\n"
    "precision highp float;\n"
    "precision highp int;\n"
    "precision highp sampler2D;\n"
    "uniform sampler2D uSrc;\n"
    "in vec2 vUv;\n"
    "out vec4 o;\n"
    "void main() { o = vec4(texture(uSrc, vUv).rgb, 1.0); }\n";

static const char FS_COPYEXT[] =
    "#version 300 es\n"
    "#extension GL_OES_EGL_image_external_essl3 : require\n"
    "precision highp float;\n"
    "precision highp int;\n"
    "precision highp sampler2D;\n"
    "uniform samplerExternalOES uSrc;\n"
    "in vec2 vUv;\n"
    "out vec4 o;\n"
    "void main() { o = vec4(texture(uSrc, vUv).rgb, 1.0); }\n";

/* Brightness; the weights are the same for red and blue, so the byte order of the frame does not matter. */
static const char FS_LUMA[] =
    "#version 300 es\n"
    "precision highp float;\n"
    "precision highp int;\n"
    "precision highp sampler2D;\n"
    "uniform sampler2D uSrc;\n"
    "in vec2 vUv;\n"
    "out vec4 o;\n"
    "void main() { o = vec4(dot(texture(uSrc, vUv).rgb, vec3(0.25, 0.5, 0.25)), 0.0, 0.0, 1.0); }\n";

/* Shared by the search and refine stages: the two-sided match error of a vector at a block centre. */
#define MATCH \
    "uniform sampler2D uLA;\n" \
    "uniform sampler2D uLB;\n" \
    "uniform float uLod;\n" \
    "uniform vec2 uTexel;\n" \
    "uniform float uTap;\n" \
    "in vec2 vUv;\n" \
    "out vec4 o;\n" \
    "float inside(vec2 p) { return step(0.0, p.x) * step(p.x, 1.0) * step(0.0, p.y) * step(p.y, 1.0); }\n" \
    "float cost(vec2 c, vec2 h) {\n" \
    "    float s = 0.0;\n" \
    "    float n = 0.0;\n" \
    "    for (int j = -1; j <= 1; j++) {\n" \
    "        for (int i = -1; i <= 1; i++) {\n" \
    "            vec2 d = vec2(float(i), float(j)) * uTap * uTexel;\n" \
    "            vec2 pa = c + d - h;\n" \
    "            vec2 pb = c + d + h;\n" \
    "            float w = inside(pa) * inside(pb);\n" \
    "            s += w * abs(textureLod(uLA, pa, uLod).r - textureLod(uLB, pb, uLod).r);\n" \
    "            n += w;\n" \
    "        }\n" \
    "    }\n" \
    "    if (n < 2.5) return 0.5;\n" \
    "    return s / n + 0.01 * (9.0 - n) / 9.0;\n" \
    "}\n"

/*
 * The long search: one level coarser than the first search and over a wider window (FAR_X by FAR_Y texels each
 * way, more sideways than up and down, as a camera turns faster than it tilts). A fast turn or fast driving
 * moves the picture further between two game frames than the first search reaches (about 96 px at 1280x720);
 * this pass finds that motion roughly, and the first search then also looks around it. It only ever adds
 * candidates. A longer vector must match better by 0.012 a texel (tried 0.006 to 0.02 on the drawn scenes:
 * lower finds more of a 300 px pan and spoils the turn scene, higher the other way round).
 */
#define FAR_LOD 4
#define FAR_X 6
#define FAR_Y 4
#define STR_(x) #x
#define STR(x) STR_(x)
static const char FS_FAR[] =
    "#version 300 es\n"
    "precision highp float;\n"
    "precision highp int;\n"
    "precision highp sampler2D;\n"
    MATCH
    "void main() {\n"
    "    float best = 1e9;\n"
    "    float sum = 0.0;\n"
    "    vec2 bh = vec2(0.0);\n"
    "    for (int j = -" STR(FAR_Y) "; j <= " STR(FAR_Y) "; j++) {\n"
    "        for (int i = -" STR(FAR_X) "; i <= " STR(FAR_X) "; i++) {\n"
    "            vec2 d = vec2(float(i), float(j));\n"
    "            float c = cost(vUv, d * uTexel);\n"
    "            sum += c;\n"
    "            c += 0.012 * length(d);\n"
    "            if (c < best) { best = c; bh = d * uTexel; }\n"
    "        }\n"
    "    }\n"
    "    o = vec4(bh, best, max(sum / float((2 * " STR(FAR_X) " + 1) * (2 * " STR(FAR_Y) " + 1)) - best, 0.0));\n"
    "}\n";

static const char FS_SEARCH[] =
    "#version 300 es\n"
    "precision highp float;\n"
    "precision highp int;\n"
    "precision highp sampler2D;\n"
    MATCH
    "uniform sampler2D uFar;\n"
    "void main() {\n"
    "    float best = 1e9;\n"
    "    float sum = 0.0;\n"
    "    vec2 bh = vec2(0.0);\n"
    "    for (int j = -3; j <= 3; j++) {\n"
    "        for (int i = -3; i <= 3; i++) {\n"
    "            vec2 d = vec2(float(i), float(j));\n"
    "            float c = cost(vUv, d * uTexel);\n"
    "            sum += c;\n"
    "            c += 0.004 * length(d);\n"
    "            if (c < best) { best = c; bh = d * uTexel; }\n"
    "        }\n"
    "    }\n"
    /* Where the long search found motion beyond this window, look around that too. It costs no more than this
       window's far corner, so it wins only by matching better. */
    "    vec2 fd = texture(uFar, vUv).xy / uTexel;\n"
    "    if (max(abs(fd.x), abs(fd.y)) > 2.5) {\n"
    "        for (int j = -1; j <= 1; j++) {\n"
    "            for (int i = -1; i <= 1; i++) {\n"
    "                vec2 d = fd + vec2(float(i), float(j));\n"
    "                float c = cost(vUv, d * uTexel) + 0.004 * min(length(d), 4.25);\n"
    "                if (c < best) { best = c; bh = d * uTexel; }\n"
    "            }\n"
    "        }\n"
    "    }\n"
    "    o = vec4(bh, best, max(sum / 49.0 - best, 0.0));\n"
    "}\n";

/*
 * A block with no detail matches anywhere, so its own vector means nothing. This pass gives every block the
 * average of the vectors around it, weighted by how sure each is (w: how much worse a wrong vector matches).
 */
static const char FS_SMOOTH[] =
    "#version 300 es\n"
    "precision highp float;\n"
    "precision highp int;\n"
    "precision highp sampler2D;\n"
    "uniform sampler2D uPrev;\n"
    "in vec2 vUv;\n"
    "out vec4 o;\n"
    "void main() {\n"
    "    ivec2 sz = textureSize(uPrev, 0);\n"
    "    ivec2 p = clamp(ivec2(vUv * vec2(sz)), ivec2(0), sz - 1);\n"
    "    vec4 own = texelFetch(uPrev, p, 0);\n"
    "    vec2 acc = vec2(0.0);\n"
    "    float wsum = 0.0;\n"
    "    for (int j = -2; j <= 2; j++) {\n"
    "        for (int i = -2; i <= 2; i++) {\n"
    "            vec4 f = texelFetch(uPrev, clamp(p + ivec2(i, j), ivec2(0), sz - 1), 0);\n"
    "            float w = (f.w + 0.0005) * exp(-0.35 * float(i * i + j * j));\n"
    "            acc += w * f.xy;\n"
    "            wsum += w;\n"
    "        }\n"
    "    }\n"
    "    o = vec4(acc / wsum, own.z, own.w);\n"
    "}\n";

static const char FS_REFINE[] =
    "#version 300 es\n"
    "precision highp float;\n"
    "precision highp int;\n"
    "precision highp sampler2D;\n"
    MATCH
    "uniform sampler2D uPrev;\n"
    "uniform sampler2D uSmooth;\n"
    "uniform float uStep;\n"
    "uniform int uIters;\n"
    "uniform int uWide;\n"
    "uniform int uFine;\n"
    "void consider(vec2 h, float bias, inout float best, inout vec2 bh) {\n"
    "    float c = cost(vUv, h) + bias;\n"
    "    if (c < best) { best = c; bh = h; }\n"
    "}\n"
    "void main() {\n"
    "    ivec2 sz = textureSize(uPrev, 0);\n"
    "    ivec2 p = clamp(ivec2(vUv * vec2(sz)), ivec2(0), sz - 1);\n"
    /* The smoothed vector wins a tie, so blocks without detail follow their surroundings. */
    "    vec2 bh = texelFetch(uSmooth, p, 0).xy;\n"
    "    float best = cost(vUv, bh);\n"
    "    consider(texelFetch(uPrev, p, 0).xy, 0.0010, best, bh);\n"
    "    consider(texelFetch(uPrev, clamp(p + ivec2(1, 0), ivec2(0), sz - 1), 0).xy, 0.0020, best, bh);\n"
    "    consider(texelFetch(uPrev, clamp(p + ivec2(-1, 0), ivec2(0), sz - 1), 0).xy, 0.0020, best, bh);\n"
    "    consider(texelFetch(uPrev, clamp(p + ivec2(0, 1), ivec2(0), sz - 1), 0).xy, 0.0020, best, bh);\n"
    "    consider(texelFetch(uPrev, clamp(p + ivec2(0, -1), ivec2(0), sz - 1), 0).xy, 0.0020, best, bh);\n"
    "    consider(vec2(0.0), 0.0015, best, bh);\n"
    "    float st = uStep;\n"
    "    float ring = 0.0;\n"
    "    for (int it = 0; it < uIters; it++) {\n"
    "        vec2 c0 = bh;\n"
    /* The first round can look two texels away (uWide): an object smaller than a coarse block is found here.
       With uFine 2 it goes in half texels. In whole texels a vector that fell between two steps left the block
       on either neighbour by chance, often with a sideways error the last stage could not undo (a pan of
       12 px a frame came out 4 dB worse than one of 16 px), and an evenly repeated pattern such as a fence
       was matched one bar off. */
    "        int r = (it == 0) ? uWide * uFine : 1;\n"
    "        float sc = (it == 0) ? 1.0 / float(uFine) : 1.0;\n"
    "        for (int j = -r; j <= r; j++) {\n"
    "            for (int i = -r; i <= r; i++) {\n"
    "                if (i == 0 && j == 0) continue;\n"
    "                vec2 d = vec2(float(i), float(j)) * sc;\n"
    "                vec2 h = c0 + d * st * uTexel;\n"
    "                float c = cost(vUv, h);\n"
    /* The sureness is measured one whole texel around the start, whatever the step. */
    "                if (it == 0 && (i == 0 || abs(i) == uFine) && (j == 0 || abs(j) == uFine)) ring += c;\n"
    "                c += 0.0010 * length(d);\n"
    "                if (c < best) { best = c; bh = h; }\n"
    "            }\n"
    "        }\n"
    "        st *= 0.5;\n"
    "    }\n"
    "    o = vec4(bh, best, max(ring / 8.0 - best, 0.0));\n"
    "}\n";

/* r: the picture's mean match error, times 5. g: the share of blocks that match badly (a cut makes most do).
   b: the share of blocks whose vector is at the long search's reach (the picture moves faster than it can follow). */
static const char FS_STATS[] =
    "#version 300 es\n"
    "precision highp float;\n"
    "precision highp int;\n"
    "precision highp sampler2D;\n"
    "uniform sampler2D uFlow;\n"
    "uniform float uBad;\n"
    "uniform vec2 uReach;\n"
    "in vec2 vUv;\n"
    "out vec4 o;\n"
    "void main() {\n"
    "    ivec2 sz = textureSize(uFlow, 0);\n"
    "    ivec2 p = ivec2(vUv * vec2(sz));\n"
    "    float s = 0.0;\n"
    "    float bad = 0.0;\n"
    "    float fast = 0.0;\n"
    "    for (int j = -2; j <= 1; j++) {\n"
    "        for (int i = -2; i <= 1; i++) {\n"
    "            vec3 f = texelFetch(uFlow, clamp(p + ivec2(i, j), ivec2(0), sz - 1), 0).xyz;\n"
    "            s += f.z;\n"
    "            bad += step(uBad, f.z);\n"
    "            fast += step(0.92, max(abs(f.x) / uReach.x, abs(f.y) / uReach.y));\n"
    "        }\n"
    "    }\n"
    "    o = vec4(clamp(s / 16.0 * 5.0, 0.0, 1.0), bad / 16.0, fast / 16.0, 1.0);\n"
    "}\n";

/*
 * The check's error map, one texel a 32 px cell. r: how far the made frame is from the real one (mean of the
 * largest colour difference over 64 points, times 4). g: the same for a plain mix of the two outer frames.
 * b: the cell's largest vector against the search's reach. a: the largest difference between neighbouring
 * blocks' vectors in the cell, in px / 16.
 */
static const char FS_ERR[] =
    "#version 300 es\n"
    "precision highp float;\n"
    "precision highp int;\n"
    "precision highp sampler2D;\n"
    "uniform sampler2D uOut;\n"
    "uniform sampler2D uTruth;\n"
    "uniform sampler2D uA;\n"
    "uniform sampler2D uB;\n"
    "uniform sampler2D uFlow;\n"
    "uniform vec2 uGrid;\n"
    "uniform vec2 uFrame;\n"
    "uniform vec2 uReach;\n"
    "in vec2 vUv;\n"
    "out vec4 o;\n"
    "float maxc(vec3 v) { return max(v.r, max(v.g, v.b)); }\n"
    "void main() {\n"
    "    vec2 cell = 32.0 / uFrame;\n"
    "    ivec2 g = ivec2(floor(vUv * uGrid));\n"
    "    vec2 base = vec2(g) * cell;\n"
    "    float e = 0.0;\n"
    "    float m = 0.0;\n"
    "    for (int j = 0; j < 8; j++) {\n"
    "        for (int i = 0; i < 8; i++) {\n"
    "            vec2 p = min(base + (vec2(float(i), float(j)) + 0.5) / 8.0 * cell, vec2(1.0) - 0.5 / uFrame);\n"
    "            vec3 t = texture(uTruth, p).rgb;\n"
    "            e += maxc(abs(texture(uOut, p).rgb - t));\n"
    "            m += maxc(abs(0.5 * (texture(uA, p).rgb + texture(uB, p).rgb) - t));\n"
    "        }\n"
    "    }\n"
    "    ivec2 fsz = textureSize(uFlow, 0);\n"
    "    float reach = 0.0;\n"
    "    float rough = 0.0;\n"
    "    for (int j = 0; j < 4; j++) {\n"
    "        for (int i = 0; i < 4; i++) {\n"
    "            ivec2 q = clamp(g * 4 + ivec2(i, j), ivec2(0), fsz - 1);\n"
    "            vec2 h = texelFetch(uFlow, q, 0).xy;\n"
    "            vec2 hx = texelFetch(uFlow, clamp(q + ivec2(1, 0), ivec2(0), fsz - 1), 0).xy;\n"
    "            vec2 hy = texelFetch(uFlow, clamp(q + ivec2(0, 1), ivec2(0), fsz - 1), 0).xy;\n"
    "            reach = max(reach, max(abs(h.x) / uReach.x, abs(h.y) / uReach.y));\n"
    "            rough = max(rough, max(length(2.0 * (h - hx) * uFrame), length(2.0 * (h - hy) * uFrame)));\n"
    "        }\n"
    "    }\n"
    "    o = vec4(min(e / 64.0 * 4.0, 1.0), min(m / 64.0 * 4.0, 1.0), min(reach, 1.0), min(rough / 16.0, 1.0));\n"
    "}\n";

static const char FS_FINAL[] =
    "#version 300 es\n"
    "precision highp float;\n"
    "precision highp int;\n"
    "precision highp sampler2D;\n"
    "uniform sampler2D uA;\n"
    "uniform sampler2D uB;\n"
    "uniform sampler2D uFlow;\n"
    "uniform sampler2D uStats;\n"
    "uniform float uStatsLod;\n"
    "uniform vec2 uEdge;\n"
    "uniform vec2 uEdgeFar;\n"
    "uniform float uT;\n"
    "uniform float uCut;\n"
    "uniform vec2 uTrust;\n"
    "uniform vec2 uStill;\n"
    "uniform int uDebug;\n"
    "in vec2 vUv;\n"
    "out vec4 o;\n"
    "float inside(vec2 p) { return step(0.0, p.x) * step(p.x, 1.0) * step(0.0, p.y) * step(p.y, 1.0); }\n"
    "float maxc(vec3 v) { return max(v.r, max(v.g, v.b)); }\n"
    /* How badly the two frames disagree along vector h at this pixel; 9 when a side leaves the frame. */
    "float miss(vec2 h) {\n"
    "    vec2 pa = vUv - 2.0 * uT * h;\n"
    "    vec2 pb = vUv + 2.0 * (1.0 - uT) * h;\n"
    "    if (inside(pa) * inside(pb) < 0.5) return 9.0;\n"
    "    return maxc(abs(texture(uA, pa).rgb - texture(uB, pb).rgb));\n"
    "}\n"
    "void main() {\n"
    "    vec3 f = texture(uFlow, vUv).xyz;\n"
    /*
     * Near the frame's edge a moving picture is in one frame only (it is entering or leaving), so the search
     * had nothing to compare there and its vector is chance. If the vector found further inside would take
     * one of this pixel's two samples off the frame (or within a search window of its edge), this pixel
     * could not have been matched: it takes that inner vector, and the sample that is on the frame is used
     * alone (wa, wb below).
     */
    /* A fast picture (found by the long search) leaves a wider strip unmatched: there the vector comes from as
       far inside as that search reaches. */
    "    vec2 cf = clamp(vUv, uEdgeFar, 1.0 - uEdgeFar);\n"
    "    if (cf != vUv) {\n"
    "        vec3 ff = texture(uFlow, cf).xyz;\n"
    "        bool far = max(abs(ff.x) / uEdge.x, abs(ff.y) / uEdge.y) > 0.75;\n"
    "        vec2 cu = clamp(vUv, uEdge, 1.0 - uEdge);\n"
    "        if (far || cu != vUv) {\n"
    "            vec3 fi = far ? ff : texture(uFlow, cu).xyz;\n"
    "            vec2 pad = 0.125 * uEdge;\n"
    "            vec2 ea = vUv - 2.0 * uT * fi.xy;\n"
    "            vec2 eb = vUv + 2.0 * (1.0 - uT) * fi.xy;\n"
    "            if (inside((ea - pad) / (1.0 - 2.0 * pad)) * inside((eb - pad) / (1.0 - 2.0 * pad)) < 0.5) f = fi;\n"
    "        }\n"
    "    }\n"
    "    vec2 h = f.xy;\n"
    /* The smooth (bilinear) vector smears across the edge of a moving object: try the four block vectors too. */
    "    float e = miss(h);\n"
    "    if (e < 8.0 && e > 0.02) {\n"
    "        ivec2 sz = textureSize(uFlow, 0);\n"
    "        ivec2 g = ivec2(floor(vUv * vec2(sz) - 0.5));\n"
    "        for (int k = 0; k < 4; k++) {\n"
    "            vec2 hk = texelFetch(uFlow, clamp(g + ivec2(k & 1, k >> 1), ivec2(0), sz - 1), 0).xy;\n"
    "            float ek = miss(hk);\n"
    "            if (ek + 0.02 < e) { e = ek; h = hk; }\n"
    "        }\n"
    "    }\n"
    "    vec2 pa = vUv - 2.0 * uT * h;\n"
    "    vec2 pb = vUv + 2.0 * (1.0 - uT) * h;\n"
    "    vec3 a0 = texture(uA, vUv).rgb;\n"
    "    vec3 b0 = texture(uB, vUv).rgb;\n"
    "    vec3 a = texture(uA, pa).rgb;\n"
    "    vec3 b = texture(uB, pb).rgb;\n"
    "    float ia = inside(pa);\n"
    "    float ib = inside(pb);\n"
    "    float wa = ia * (1.0 - uT);\n"
    "    float wb = ib * uT;\n"
    "    vec3 still = mix(a0, b0, uT);\n"
    "    vec3 moved = (wa + wb > 0.0) ? (a * wa + b * wb) / (wa + wb) : still;\n"
    /* Where the two samples disagree the vector is wrong or one side is hidden: fall back to the plain mix. */
    "    float trust = mix(1.0, 1.0 - smoothstep(uTrust.x, uTrust.y, maxc(abs(a - b))), ia * ib);\n"
    "    trust *= 1.0 - smoothstep(0.10, 0.30, f.z);\n"
    "    vec3 col = mix(still, moved, trust);\n"
    /* A pixel that is the same in both frames stays as it is: keeps the HUD and text steady. */
    "    float keep = 1.0 - smoothstep(uStill.x, uStill.y, maxc(abs(a0 - b0)));\n"
    "    col = mix(col, still, keep);\n"
    /* Unrelated frames (a cut): show the later frame, never a mix. */
    "    float bad = textureLod(uStats, vec2(0.5), uStatsLod).g;\n"
    "    if (bad > uCut) col = b0;\n"
    "    if (uDebug == 1) col = vec3(0.5 + h.x * 12.0, 0.5 + h.y * 12.0, 0.5);\n"
    "    if (uDebug == 2) col = vec3(trust * (1.0 - keep), keep, bad > uCut ? 1.0 : 0.0);\n"
    "    o = vec4(col, 1.0);\n"
    "}\n";

static void set_err(char *err, size_t n, const char *what, const char *detail)
{
    if (err && n) snprintf(err, n, "%s%s%s", what, detail && *detail ? ": " : "", detail ? detail : "");
}

static GLuint compile(GLenum type, const char *src, char *err, size_t err_len)
{
    GLuint s = glCreateShader(type);
    GLint ok = 0;
    glShaderSource(s, 1, &src, NULL);
    glCompileShader(s);
    glGetShaderiv(s, GL_COMPILE_STATUS, &ok);
    if (!ok) {
        char log[512] = "";
        glGetShaderInfoLog(s, sizeof(log), NULL, log);
        set_err(err, err_len, type == GL_VERTEX_SHADER ? "vertex shader" : "fragment shader", log);
        glDeleteShader(s);
        return 0;
    }
    return s;
}

static GLuint program(const char *fs_src, char *err, size_t err_len)
{
    GLuint vs = compile(GL_VERTEX_SHADER, VS, err, err_len);
    GLuint fs = vs ? compile(GL_FRAGMENT_SHADER, fs_src, err, err_len) : 0;
    GLuint p = 0;
    GLint ok = 0;
    if (vs && fs) {
        p = glCreateProgram();
        glAttachShader(p, vs);
        glAttachShader(p, fs);
        glLinkProgram(p);
        glGetProgramiv(p, GL_LINK_STATUS, &ok);
        if (!ok) {
            char log[512] = "";
            glGetProgramInfoLog(p, sizeof(log), NULL, log);
            set_err(err, err_len, "link", log);
            glDeleteProgram(p);
            p = 0;
        }
    }
    if (vs) glDeleteShader(vs);
    if (fs) glDeleteShader(fs);
    return p;
}

static int levels_for(int w, int h)
{
    int n = 1, m = w > h ? w : h;
    while (m > 1) { m >>= 1; n++; }
    return n;
}

static GLuint texture(GLenum format, int w, int h, int levels, GLenum min_filter)
{
    GLuint t = 0;
    glGenTextures(1, &t);
    glBindTexture(GL_TEXTURE_2D, t);
    glTexStorage2D(GL_TEXTURE_2D, levels, format, w, h);
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, (GLint)min_filter);
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR);
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_CLAMP_TO_EDGE);
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE);
    return t;
}

static int mip(int size, int level)
{
    int s = size >> level;
    return s > 0 ? s : 1;
}

void f7fg_default_params(f7fg_params *p)
{
    /* Cautious on purpose: calling ordinary motion a cut would show the later frame twice and so switch the
       generation off without a word, while a missed cut only shows one mixed frame for a sixtieth of a second. */
    p->cut = 0.6f;
    p->bad = 0.03f;
    p->trust_lo = 0.06f;
    p->trust_hi = 0.25f;
    p->still_lo = 0.010f;
    p->still_hi = 0.030f;
    p->debug = 0;
}

void f7fg_core_set_params(f7fg_core *c, const f7fg_params *p)
{
    if (c && p) c->params = *p;
}

void f7fg_core_destroy(f7fg_core *c)
{
    if (!c) return;
    glDeleteTextures(3, c->rgb);
    glDeleteTextures(3, c->luma);
    glDeleteTextures(1, &c->probe_rgb);
    glDeleteTextures(1, &c->probe_grid);
    glDeleteTextures(STAGES, c->flow);
    glDeleteTextures(STAGES - 1, c->smooth);
    glDeleteTextures(1, &c->stats);
    glDeleteTextures(1, &c->far);
    glDeleteTextures(1, &c->far_smooth);
    if (c->fbo) glDeleteFramebuffers(1, &c->fbo);
    if (c->vao) glDeleteVertexArrays(1, &c->vao);
    {
        GLuint progs[] = { c->p_copy2d, c->p_copyext, c->p_luma, c->p_far, c->p_search, c->p_smooth, c->p_refine, c->p_stats, c->p_final, c->p_err };
        size_t i;
        for (i = 0; i < sizeof(progs) / sizeof(progs[0]); i++) if (progs[i]) glDeleteProgram(progs[i]);
    }
    free(c);
}

f7fg_core *f7fg_core_create(int width, int height, int with_external, char *err, size_t err_len)
{
    static const int div[STAGES] = { 32, 16, 8, 8 };
    f7fg_core *c;
    int i;

    if (err && err_len) err[0] = 0;
    if (width < 64 || height < 64 || width > 8192 || height > 8192) {
        set_err(err, err_len, "frame size not supported", "");
        return NULL;
    }
    c = calloc(1, sizeof(*c));
    if (!c) return NULL;
    c->w = width;
    c->h = height;
    c->lw = (width + 1) / 2;
    c->lh = (height + 1) / 2;
    c->luma_levels = levels_for(c->lw, c->lh);
    f7fg_default_params(&c->params);

    while (glGetError() != GL_NO_ERROR) {}
    if (!(c->p_copy2d = program(FS_COPY2D, err, err_len))) goto fail;
    if (with_external && !(c->p_copyext = program(FS_COPYEXT, err, err_len))) goto fail;
    if (!(c->p_luma = program(FS_LUMA, err, err_len))) goto fail;
    /* The long search is the largest shader here. A driver that cannot build it leaves the generator as it was
       before it: motion past the first search's reach comes out as a mix. */
    c->p_far = program(FS_FAR, NULL, 0);
    while (glGetError() != GL_NO_ERROR) {}
    if (!(c->p_search = program(FS_SEARCH, err, err_len))) goto fail;
    if (!(c->p_smooth = program(FS_SMOOTH, err, err_len))) goto fail;
    if (!(c->p_refine = program(FS_REFINE, err, err_len))) goto fail;
    if (!(c->p_stats = program(FS_STATS, err, err_len))) goto fail;
    if (!(c->p_final = program(FS_FINAL, err, err_len))) goto fail;
    if (!(c->p_err = program(FS_ERR, err, err_len))) goto fail;

    for (i = 0; i < 3; i++) {
        c->rgb[i] = texture(GL_RGBA8, c->w, c->h, 1, GL_LINEAR);
        c->luma[i] = texture(GL_R8, c->lw, c->lh, c->luma_levels, GL_LINEAR_MIPMAP_NEAREST);
    }
    for (i = 0; i < STAGES; i++) {
        c->fw[i] = (c->w + div[i] - 1) / div[i];
        c->fh[i] = (c->h + div[i] - 1) / div[i];
        c->flow[i] = texture(GL_RGBA16F, c->fw[i], c->fh[i], 1, GL_LINEAR);
        if (i < STAGES - 1) c->smooth[i] = texture(GL_RGBA16F, c->fw[i], c->fh[i], 1, GL_LINEAR);
    }
    c->far = texture(GL_RGBA16F, c->fw[0], c->fh[0], 1, GL_LINEAR);
    c->far_smooth = texture(GL_RGBA16F, c->fw[0], c->fh[0], 1, GL_LINEAR);
    c->stats_levels = levels_for(c->fw[0], c->fh[0]);
    c->stats = texture(GL_RGBA8, c->fw[0], c->fh[0], c->stats_levels, GL_LINEAR_MIPMAP_NEAREST);
    c->probe_rgb = texture(GL_RGBA8, c->w, c->h, 1, GL_LINEAR);
    c->probe_grid = texture(GL_RGBA8, c->fw[0], c->fh[0], 1, GL_NEAREST);
    glGenFramebuffers(1, &c->fbo);
    glGenVertexArrays(1, &c->vao);

    glBindFramebuffer(GL_FRAMEBUFFER, c->fbo);
    glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, GL_TEXTURE_2D, c->flow[0], 0);
    if (glCheckFramebufferStatus(GL_FRAMEBUFFER) != GL_FRAMEBUFFER_COMPLETE) {
        set_err(err, err_len, "this GPU driver cannot render to half-float textures", "");
        goto fail;
    }
    glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, GL_TEXTURE_2D, c->far_smooth, 0);
    glClearColor(0.0f, 0.0f, 0.0f, 0.0f);
    glClear(GL_COLOR_BUFFER_BIT);
    glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, GL_TEXTURE_2D, c->flow[0], 0);
    glBindFramebuffer(GL_FRAMEBUFFER, 0);
    if (glGetError() != GL_NO_ERROR) {
        set_err(err, err_len, "OpenGL error while setting up", "");
        goto fail;
    }
    return c;

fail:
    glBindFramebuffer(GL_FRAMEBUFFER, 0);
    f7fg_core_destroy(c);
    return NULL;
}

void f7fg_core_reset(f7fg_core *c)
{
    if (c) { c->frames = 0; c->flow_ready = 0; c->probe_drawn = 0; }
}

int f7fg_core_frames(const f7fg_core *c)
{
    return c ? (c->frames > 2 ? 2 : c->frames) : 0;
}

static void target(f7fg_core *c, GLuint fbo, GLuint tex, int w, int h)
{
    glBindFramebuffer(GL_FRAMEBUFFER, fbo);
    if (tex) glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, GL_TEXTURE_2D, tex, 0);
    glViewport(0, 0, w, h);
    glDisable(GL_BLEND);
    glDisable(GL_DEPTH_TEST);
    glDisable(GL_SCISSOR_TEST);
    glDisable(GL_CULL_FACE);
    glColorMask(GL_TRUE, GL_TRUE, GL_TRUE, GL_TRUE);
    glBindVertexArray(c->vao);
}

static void bind(GLuint prog, const char *name, int unit, GLenum tex_target, GLuint tex)
{
    glActiveTexture(GL_TEXTURE0 + (GLenum)unit);
    glBindTexture(tex_target, tex);
    glUniform1i(glGetUniformLocation(prog, name), unit);
}

int f7fg_core_push(f7fg_core *c, unsigned tex, unsigned tex_target)
{
    GLuint prog;
    int next;

    if (!c || !tex) return -1;
    prog = tex_target == GL_TEXTURE_EXTERNAL_OES ? c->p_copyext : c->p_copy2d;
    if (!prog) return -1;
    next = c->frames ? (c->cur + 1) % 3 : 0;

    target(c, c->fbo, c->rgb[next], c->w, c->h);
    glUseProgram(prog);
    bind(prog, "uSrc", 0, tex_target, tex);
    glDrawArrays(GL_TRIANGLES, 0, 3);
    glBindTexture(tex_target, 0);

    target(c, c->fbo, c->luma[next], c->lw, c->lh);
    glUseProgram(c->p_luma);
    bind(c->p_luma, "uSrc", 0, GL_TEXTURE_2D, c->rgb[next]);
    glDrawArrays(GL_TRIANGLES, 0, 3);
    glBindTexture(GL_TEXTURE_2D, c->luma[next]);
    glGenerateMipmap(GL_TEXTURE_2D);

    glBindFramebuffer(GL_FRAMEBUFFER, 0);
    c->cur = next;
    c->flow_ready = 0;
    if (c->frames < 3) c->frames++;
    return 0;
}

int f7fg_core_copy(f7fg_core *c, unsigned fbo)
{
    if (!c || c->frames < 1) return -1;
    target(c, fbo, 0, c->w, c->h);
    glUseProgram(c->p_copy2d);
    bind(c->p_copy2d, "uSrc", 0, GL_TEXTURE_2D, c->rgb[c->cur]);
    glDrawArrays(GL_TRIANGLES, 0, 3);
    glBindTexture(GL_TEXTURE_2D, 0);
    glBindFramebuffer(GL_FRAMEBUFFER, 0);
    glUseProgram(0);
    return glGetError() == GL_NO_ERROR ? 0 : -1;
}

static void match_uniforms(f7fg_core *c, GLuint prog, int lod, float tap)
{
    bind(prog, "uLA", 0, GL_TEXTURE_2D, c->luma[c->pa]);
    bind(prog, "uLB", 1, GL_TEXTURE_2D, c->luma[c->pb]);
    glUniform1f(glGetUniformLocation(prog, "uLod"), (float)lod);
    glUniform2f(glGetUniformLocation(prog, "uTexel"), 1.0f / (float)mip(c->lw, lod), 1.0f / (float)mip(c->lh, lod));
    glUniform1f(glGetUniformLocation(prog, "uTap"), tap);
}

static const int LOD[STAGES] = { 3, 2, 1, 0 };

static int far_lod(const f7fg_core *c)
{
    return FAR_LOD < c->luma_levels ? FAR_LOD : c->luma_levels - 1;
}

int f7fg_core_long_search(const f7fg_core *c)
{
    return c && c->p_far;
}

/* How far the long search looks each way, as a share of the frame: a vector at that edge may really be longer. */
static void reach(const f7fg_core *c, float *x, float *y)
{
    if (!c->p_far) {
        int lod = 3 < c->luma_levels ? 3 : c->luma_levels - 1; /* the first search: three texels each way at its level */
        *x = 3.0f / (float)mip(c->lw, lod);
        *y = 3.0f / (float)mip(c->lh, lod);
        return;
    }
    *x = (float)FAR_X / (float)mip(c->lw, far_lod(c));
    *y = (float)FAR_Y / (float)mip(c->lh, far_lod(c));
}

static void reach_uniform(f7fg_core *c, GLuint prog)
{
    float x, y;
    reach(c, &x, &y);
    glUniform2f(glGetUniformLocation(prog, "uReach"), x, y);
}

/* The motion between stored frames a and b, into flow[STAGES - 1], and its statistics. It does not depend on t. */
static void search(f7fg_core *c, int a, int b)
{
    static const float tap[STAGES] = { 1.5f, 1.5f, 1.5f, 2.0f };
    static const int iters[STAGES] = { 0, 1, 1, 2 };
    static const int wide[STAGES] = { 0, 2, 1, 1 };
    static const int fine[STAGES] = { 1, 2, 2, 1 };
    int i;

    c->pa = a;
    c->pb = b;
    if (c->p_far) { /* without it far_smooth stays zero, as it was cleared: no vector to look around */
        target(c, c->fbo, c->far, c->fw[0], c->fh[0]);
        glUseProgram(c->p_far);
        match_uniforms(c, c->p_far, far_lod(c), 1.5f);
        glDrawArrays(GL_TRIANGLES, 0, 3);
        target(c, c->fbo, c->far_smooth, c->fw[0], c->fh[0]);
        glUseProgram(c->p_smooth);
        bind(c->p_smooth, "uPrev", 0, GL_TEXTURE_2D, c->far);
        glDrawArrays(GL_TRIANGLES, 0, 3);
    }

    target(c, c->fbo, c->flow[0], c->fw[0], c->fh[0]);
    glUseProgram(c->p_search);
    match_uniforms(c, c->p_search, LOD[0] < c->luma_levels ? LOD[0] : c->luma_levels - 1, tap[0]);
    bind(c->p_search, "uFar", 2, GL_TEXTURE_2D, c->far_smooth);
    glDrawArrays(GL_TRIANGLES, 0, 3);

    for (i = 1; i < STAGES; i++) {
        target(c, c->fbo, c->smooth[i - 1], c->fw[i - 1], c->fh[i - 1]);
        glUseProgram(c->p_smooth);
        bind(c->p_smooth, "uPrev", 0, GL_TEXTURE_2D, c->flow[i - 1]);
        glDrawArrays(GL_TRIANGLES, 0, 3);

        target(c, c->fbo, c->flow[i], c->fw[i], c->fh[i]);
        glUseProgram(c->p_refine);
        match_uniforms(c, c->p_refine, LOD[i] < c->luma_levels ? LOD[i] : c->luma_levels - 1, tap[i]);
        bind(c->p_refine, "uPrev", 2, GL_TEXTURE_2D, c->flow[i - 1]);
        bind(c->p_refine, "uSmooth", 3, GL_TEXTURE_2D, c->smooth[i - 1]);
        glUniform1f(glGetUniformLocation(c->p_refine, "uStep"), 1.0f);
        glUniform1i(glGetUniformLocation(c->p_refine, "uIters"), iters[i]);
        glUniform1i(glGetUniformLocation(c->p_refine, "uWide"), wide[i]);
        glUniform1i(glGetUniformLocation(c->p_refine, "uFine"), fine[i]);
        glDrawArrays(GL_TRIANGLES, 0, 3);
    }

    target(c, c->fbo, c->stats, c->fw[0], c->fh[0]);
    glUseProgram(c->p_stats);
    bind(c->p_stats, "uFlow", 0, GL_TEXTURE_2D, c->flow[STAGES - 1]);
    glUniform1f(glGetUniformLocation(c->p_stats, "uBad"), c->params.bad);
    reach_uniform(c, c->p_stats);
    glDrawArrays(GL_TRIANGLES, 0, 3);
    glBindTexture(GL_TEXTURE_2D, c->stats);
    glGenerateMipmap(GL_TEXTURE_2D);
}

/* The frame at time t between stored frames a and b, from the last search, into fbo (with tex attached, if given). */
static void draw(f7fg_core *c, unsigned fbo, GLuint tex, int a, int b, float t)
{
    target(c, fbo, tex, c->w, c->h);
    glUseProgram(c->p_final);
    bind(c->p_final, "uA", 0, GL_TEXTURE_2D, c->rgb[a]);
    bind(c->p_final, "uB", 1, GL_TEXTURE_2D, c->rgb[b]);
    bind(c->p_final, "uFlow", 2, GL_TEXTURE_2D, c->flow[STAGES - 1]);
    bind(c->p_final, "uStats", 3, GL_TEXTURE_2D, c->stats);
    glUniform1f(glGetUniformLocation(c->p_final, "uStatsLod"), (float)(c->stats_levels - 1));
    /* 64 px of a 1280-wide frame, the same in px up and down: a little more than the largest half-vector the search finds. */
    glUniform2f(glGetUniformLocation(c->p_final, "uEdge"), 0.05f, 0.05f * (float)c->w / (float)c->h);
    {
        float x, y;
        reach(c, &x, &y);
        glUniform2f(glGetUniformLocation(c->p_final, "uEdgeFar"), x + 0.02f, y + 0.02f * (float)c->w / (float)c->h);
    }
    glUniform1f(glGetUniformLocation(c->p_final, "uT"), t);
    glUniform1f(glGetUniformLocation(c->p_final, "uCut"), c->params.cut);
    glUniform2f(glGetUniformLocation(c->p_final, "uTrust"), c->params.trust_lo, c->params.trust_hi);
    glUniform2f(glGetUniformLocation(c->p_final, "uStill"), c->params.still_lo, c->params.still_hi);
    glUniform1i(glGetUniformLocation(c->p_final, "uDebug"), c->params.debug);
    glDrawArrays(GL_TRIANGLES, 0, 3);
}

int f7fg_core_interpolate(f7fg_core *c, unsigned fbo, float t)
{
    int prev;

    if (!c || c->frames < 2) return -1;
    prev = (c->cur + 2) % 3;
    if (!c->flow_ready) { /* one search serves every frame between this pair */
        search(c, prev, c->cur);
        c->flow_ready = 1;
    }
    draw(c, fbo, 0, prev, c->cur, t);
    glActiveTexture(GL_TEXTURE0);
    glBindFramebuffer(GL_FRAMEBUFFER, 0);
    glUseProgram(0);
    return glGetError() == GL_NO_ERROR ? 0 : -1;
}

int f7fg_core_probe(f7fg_core *c)
{
    int a, mid;

    if (!c || c->frames < 3) return -1;
    a = (c->cur + 1) % 3;   /* the oldest of the three */
    mid = (c->cur + 2) % 3; /* the real frame between it and the newest */
    search(c, a, c->cur);
    draw(c, c->fbo, c->probe_rgb, a, c->cur, 0.5f);

    target(c, c->fbo, c->probe_grid, c->fw[0], c->fh[0]);
    glUseProgram(c->p_err);
    bind(c->p_err, "uOut", 0, GL_TEXTURE_2D, c->probe_rgb);
    bind(c->p_err, "uTruth", 1, GL_TEXTURE_2D, c->rgb[mid]);
    bind(c->p_err, "uA", 2, GL_TEXTURE_2D, c->rgb[a]);
    bind(c->p_err, "uB", 3, GL_TEXTURE_2D, c->rgb[c->cur]);
    bind(c->p_err, "uFlow", 4, GL_TEXTURE_2D, c->flow[STAGES - 1]);
    glUniform2f(glGetUniformLocation(c->p_err, "uGrid"), (float)c->fw[0], (float)c->fh[0]);
    glUniform2f(glGetUniformLocation(c->p_err, "uFrame"), (float)c->w, (float)c->h);
    reach_uniform(c, c->p_err);
    glDrawArrays(GL_TRIANGLES, 0, 3);

    glActiveTexture(GL_TEXTURE0);
    glBindFramebuffer(GL_FRAMEBUFFER, 0);
    glUseProgram(0);
    c->flow_ready = 0; /* the search above was for another pair */
    c->probe_drawn = 1;
    return glGetError() == GL_NO_ERROR ? 0 : -1;
}

static int by_error_desc(const void *x, const void *y)
{
    unsigned char a = *(const unsigned char *)x, b = *(const unsigned char *)y;
    return a > b ? -1 : a < b;
}

/*
 * Did the search lose the motion in the whole area around cell i? Either its vector is at the search's reach,
 * or most cells for 80 px around are clearly wrong too. Past its reach the search finds no vector at the edge
 * of its window, it finds a different chance match in every block, so the mark of it is a whole area made
 * wrong; the edge of one moving thing is wrong along a line.
 */
static int lost(const unsigned char *px, int gw, int gh, int i)
{
    int x = i % gw, y = i / gw, u, v, wrong = 0, all = 0;

    if (px[(size_t)i * 4 + 2] >= 235) return 1; /* 0.92 of the reach */
    for (v = y - 2; v <= y + 2; v++) {
        for (u = x - 2; u <= x + 2; u++) {
            if (u < 0 || v < 0 || u >= gw || v >= gh) continue;
            all++;
            if ((float)px[((size_t)v * (size_t)gw + (size_t)u) * 4] / 255.0f / 4.0f > F7FG_PROBE_WRONG) wrong++;
        }
    }
    return wrong * 10 >= all * 6;
}

int f7fg_core_probe_read(f7fg_core *c, f7fg_probe *out)
{
    unsigned char *px, *errs;
    int n, i, gw, gh, top, worst_i = 0;
    double e = 0.0, m = 0.0, w = 0.0;

    if (!c || !out || !c->probe_drawn) return -1;
    memset(out, 0, sizeof(*out));
    gw = c->fw[0];
    gh = c->fh[0];
    n = gw * gh;
    px = malloc((size_t)n * 5);
    if (!px) return -1;
    errs = px + (size_t)n * 4;
    glBindFramebuffer(GL_FRAMEBUFFER, c->fbo);
    glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, GL_TEXTURE_2D, c->probe_grid, 0);
    glPixelStorei(GL_PACK_ALIGNMENT, 1);
    glReadPixels(0, 0, gw, gh, GL_RGBA, GL_UNSIGNED_BYTE, px);
    glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, GL_TEXTURE_2D, c->flow[0], 0);
    glBindFramebuffer(GL_FRAMEBUFFER, 0);
    c->probe_drawn = 0;
    if (glGetError() != GL_NO_ERROR) { free(px); return -1; }

    for (i = 0; i < n; i++) {
        const unsigned char *p = px + (size_t)i * 4;
        float ce = (float)p[0] / 255.0f / 4.0f, cm = (float)p[1] / 255.0f / 4.0f;
        float reach = (float)p[2] / 255.0f, rough = (float)p[3] / 255.0f * 16.0f;
        e += ce;
        m += cm;
        errs[i] = p[0];
        if (p[0] > px[(size_t)worst_i * 4]) worst_i = i;
        if (reach >= 0.92f) out->fast += 1.0f;
        if (ce > F7FG_PROBE_WRONG) {
            out->wrong += 1.0f;
            if (lost(px, gw, gh, i)) out->why_fast += 1.0f;
            else if (rough > 3.0f) out->why_edge += 1.0f;
            else if (ce > cm * 1.2f + 0.01f) out->why_match += 1.0f;
            else out->why_new += 1.0f;
        }
    }
    qsort(errs, (size_t)n, 1, by_error_desc);
    top = n / 50 > 0 ? n / 50 : 1;
    for (i = 0; i < top; i++) w += (double)errs[i] / 255.0 / 4.0;
    out->error = (float)(e / n);
    out->error_mix = (float)(m / n);
    out->worst = (float)(w / top);
    out->wrong /= (float)n;
    out->fast /= (float)n;
    out->why_fast /= (float)n;
    out->why_edge /= (float)n;
    out->why_match /= (float)n;
    out->why_new /= (float)n;
    out->worst_x = ((float)(worst_i % gw) + 0.5f) / (float)gw;
    out->worst_y = ((float)(worst_i / gw) + 0.5f) / (float)gh;
    free(px);
    return 0;
}

float f7fg_core_last_error(f7fg_core *c, float *bad_share)
{
    unsigned char px[4] = { 0, 0, 0, 0 };
    if (!c) return -1.0f;
    glBindFramebuffer(GL_FRAMEBUFFER, c->fbo);
    glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, GL_TEXTURE_2D, c->stats, c->stats_levels - 1);
    glReadPixels(0, 0, 1, 1, GL_RGBA, GL_UNSIGNED_BYTE, px);
    glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, GL_TEXTURE_2D, c->flow[0], 0);
    glBindFramebuffer(GL_FRAMEBUFFER, 0);
    if (bad_share) *bad_share = (float)px[1] / 255.0f;
    c->last_fast = (float)px[2] / 255.0f;
    return (float)px[0] / 255.0f * 0.2f;
}

float f7fg_core_last_fast(const f7fg_core *c)
{
    return c ? c->last_fast : 0.0f;
}
