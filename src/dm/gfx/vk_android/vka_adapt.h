// Banana Native F7: automatic settings (DM_VK_ADAPT=1; the launcher's Settings › Automatic settings, off by default). Its policy, free of Android and Vulkan so the
// unit test (dm/host/tests/t_android_adapt.c) can check it; vka_perf.c adapt_tick feeds it the pace line's figures every 5 s and applies what it returns.
//
// Why: on a Galaxy Z Fold 7 (SM-F966U1, Adreno 830, Qualcomm 0x80320027, 1 Dec 2026) every logged Ocarina of Time session started hot and the system, not the app,
// set the clocks (GPU 389-660 MHz of 1,200 at thermal status 3, 160-222 at status 4). Open scenes (Kokiri village, Hyrule Field, Castle Town) sat at 20-22 fps
// even on a fan-cooled AYN Odin 3 at full distance, and a shorter Draw distance took a Hyrule Field walk from about 2,600 to 1,445 draws (an Adreno 840 phone).
// So the repository's research ("which settings to use when", objects/README.md and FPS 01) asks for the full picture in houses, dungeons and light scenes, and for
// a 20 fps hold with Draw distance Medium and Fog at the cut Light before open areas or once the phone warms. This does that by itself.
//
// Two states, each latched so nothing flaps:
//  - open area: VKAD_ENTER_WINDOWS windows in a row with at least VKAD_OPEN_DRAWS draws a frame or a GPU busy median of VKAD_OPEN_GPU_MS start it (the owner's
//    phone: dense village views 2,400-3,430 draws, light views 800-1,200). It stays while windows keep over the lower clear line, and ends after VKAD_CALM_NS of
//    windows under it (a loading screen in the field shortens nothing: 30 s);
//  - warm: Android's thermal status 2 (moderate) or more, a headroom of VKAD_WARM_HEADROOM or more (Samsung's light and moderate lines sit at 0.83 and 0.90 on a
//    Galaxy S25 Ultra's table), or the GPU's cap under VKAD_CAP_SHARE of the highest cap seen in this run (heat-cut: a cap cut is the first sign of heat on this
//    phone). It ends after VKAD_CALM_NS of readings below, the headroom VKAD_HEADROOM_BAND under where it started (the readings move in steps of 0.01).
// What they give (vkad_out_of): the frame step holds 20 fps in an open area or while warm (the game keeps its speed: three vsyncs a frame); in an open area of a
// game with Draw distance (Ocarina of Time) Draw distance 150 (Medium), or 80 (Short) while also warm, with Fog at the cut 1 (Light). Indoors nothing changes the
// distance. The applier never lengthens a distance or lightens a fog the player chose (vka_perf.c), and gives the player's own back when a state ends.
// A status that is not known (-1) and a headroom that is NaN start nothing.
#ifndef VKA_ADAPT_H
#define VKA_ADAPT_H
#include <math.h>
#include <stdint.h>

#define VKAD_OPEN_DRAWS 1800.0
#define VKAD_OPEN_GPU_MS 28.0
#define VKAD_CLEAR_DRAWS 1300.0
#define VKAD_CLEAR_GPU_MS 22.0
#define VKAD_ENTER_WINDOWS 2
#define VKAD_WARM_STATUS 2
#define VKAD_WARM_HEADROOM 0.85f
#define VKAD_HEADROOM_BAND 0.05f
#define VKAD_CAP_SHARE 0.85
#define VKAD_CALM_NS 30000000000ull
#define VKAD_STEP_FPS 20
#define VKAD_DIST_OPEN 150
#define VKAD_DIST_OPEN_WARM 80
#define VKAD_FOG 1

typedef struct {
    double draws;     // draws a frame in the window
    double gpu_p50;   // GPU busy median, ms
    int status;       // Android's thermal status (-1: not known)
    float headroom;   // AThermal_getThermalHeadroom (NaN: not known)
    int gpu_cap;      // the GPU's cap now, MHz (0: not readable)
    int gpu_top;      // the highest cap seen in this run, MHz (0: not readable)
    uint64_t now;     // monotonic ns
} vkad_in;

typedef struct { int on; uint64_t calm_since; } vkad_latch;
typedef struct { vkad_latch open, warm; int open_n; } vkad;
typedef struct { int step, distance, fog; } vkad_out;   // step: fps the frame step holds (0 = none); distance, fog: the value to set (0 = the player's own)

// hot starts the latch at once; it ends after VKAD_CALM_NS of readings that are not hot, counted from the first of them
static inline int vkad_latch_step(vkad_latch *l, int hot, uint64_t now) {
    if (hot) { l->on = 1; l->calm_since = 0; }
    else if (l->on) {
        if (!l->calm_since) l->calm_since = now ? now : 1;
        if (now - l->calm_since >= VKAD_CALM_NS) { l->on = 0; l->calm_since = 0; }
    }
    return l->on;
}
static inline int vkad_warm_now(const vkad *a, const vkad_in *in) {
    int capped = in->gpu_top > 0 && in->gpu_cap > 0 && in->gpu_cap < VKAD_CAP_SHARE * in->gpu_top;
    float line = a->warm.on ? VKAD_WARM_HEADROOM - VKAD_HEADROOM_BAND : VKAD_WARM_HEADROOM;
    return in->status >= VKAD_WARM_STATUS || (!isnan(in->headroom) && in->headroom >= line) || capped;
}
// One window. Returns 1 when a state changed
static inline int vkad_step(vkad *a, const vkad_in *in) {
    int was = a->open.on | a->warm.on << 1;
    int busy = in->draws >= VKAD_OPEN_DRAWS || in->gpu_p50 >= VKAD_OPEN_GPU_MS;
    int lit = in->draws >= VKAD_CLEAR_DRAWS || in->gpu_p50 >= VKAD_CLEAR_GPU_MS;
    a->open_n = busy ? a->open_n + 1 : 0;
    vkad_latch_step(&a->open, a->open_n >= VKAD_ENTER_WINDOWS || (a->open.on && lit), in->now);
    vkad_latch_step(&a->warm, vkad_warm_now(a, in), in->now);
    return (a->open.on | a->warm.on << 1) != was;
}
static inline vkad_out vkad_out_of(const vkad *a, int has_distance) {
    vkad_out o = {0, 0, 0};
    if (a->open.on || a->warm.on) o.step = VKAD_STEP_FPS;
    if (has_distance && a->open.on) { o.distance = a->warm.on ? VKAD_DIST_OPEN_WARM : VKAD_DIST_OPEN; o.fog = VKAD_FOG; }
    return o;
}
// The value to send for a distance-like setting where a shorter value is the lighter one (0 or unset = the game's full distance): the governor's, unless the
// player's own is already as short or shorter (then the player's own, 0)
static inline int vkad_shorter(int mine, int own) { return mine > 0 && !(own > 0 && own <= mine) ? mine : 0; }
// For a level where a higher value is the stronger one (Fog at the cut): the governor's, unless the player's own is as strong or stronger
static inline int vkad_stronger(int mine, int own) { return mine > 0 && own < mine ? mine : 0; }
#endif
