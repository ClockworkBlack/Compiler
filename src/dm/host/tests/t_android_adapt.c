// Banana Native F7: automatic settings' policy (dm/gfx/vk_android/vka_adapt.h)
#include "../../gfx/vk_android/vka_adapt.h"
#include <stdio.h>
#include <stdlib.h>

static int fails;
#define CHECK(c) do { if (!(c)) { fprintf(stderr, "%s:%d: %s\n", __FILE__, __LINE__, #c); fails++; } } while (0)
#define S 1000000000ull

static int win_step(vkad *a, double draws, double gpu, int status, float head, int cap, int top, uint64_t t) {
    vkad_in in = {draws, gpu, status, head, cap, top, t}; return vkad_step(a, &in);
}

int main(void) {
    float nan_ = __builtin_nanf("");
    // a light scene on a cool phone: nothing
    { vkad a = {0}; for (int i = 0; i < 10; i++) win_step(&a, 900, 15, 0, 0.5f, 1200, 1200, (uint64_t)i * 5 * S);
      vkad_out o = vkad_out_of(&a, 1); CHECK(!o.step && !o.distance && !o.fog); }
    // an open area needs two windows in a row; one dense window is not enough
    { vkad a = {0}; win_step(&a, 2600, 25, 0, 0.5f, 1200, 1200, 0); CHECK(!a.open.on);
      win_step(&a, 900, 15, 0, 0.5f, 1200, 1200, 5 * S); CHECK(!a.open.on);
      win_step(&a, 2600, 25, 0, 0.5f, 1200, 1200, 10 * S); CHECK(!a.open.on);
      CHECK(win_step(&a, 2600, 25, 0, 0.5f, 1200, 1200, 15 * S) && a.open.on);
      vkad_out o = vkad_out_of(&a, 1); CHECK(o.step == 20 && o.distance == 150 && o.fog == 1);
      o = vkad_out_of(&a, 0); CHECK(o.step == 20 && !o.distance && !o.fog);
      // still lit (above the clear line, under the start line): stays
      win_step(&a, 1500, 20, 0, 0.5f, 1200, 1200, 60 * S); CHECK(a.open.on);
      // under the clear line: stays for 30 s, then ends
      win_step(&a, 900, 15, 0, 0.5f, 1200, 1200, 65 * S); CHECK(a.open.on);
      win_step(&a, 900, 15, 0, 0.5f, 1200, 1200, 90 * S); CHECK(a.open.on);
      CHECK(win_step(&a, 900, 15, 0, 0.5f, 1200, 1200, 95 * S) && !a.open.on);
      CHECK(!vkad_out_of(&a, 1).step); }
    // GPU busy alone marks an open area (few draws, heavy frames)
    { vkad a = {0}; win_step(&a, 1000, 29, 0, 0.5f, 1200, 1200, 0); win_step(&a, 1000, 29, 0, 0.5f, 1200, 1200, 5 * S); CHECK(a.open.on); }
    // warm: thermal status 2, the headroom, or a cut GPU cap; each holds 20 indoors with the distance left alone
    { vkad a = {0}; win_step(&a, 900, 15, 2, nan_, 0, 0, 0); CHECK(a.warm.on); vkad_out o = vkad_out_of(&a, 1); CHECK(o.step == 20 && !o.distance); }
    { vkad a = {0}; win_step(&a, 900, 15, 0, 0.86f, 1200, 1200, 0); CHECK(a.warm.on);
      // the band: 0.81 keeps it, 0.79 starts the calm time
      win_step(&a, 900, 15, 0, 0.81f, 1200, 1200, 5 * S); CHECK(a.warm.on && !a.warm.calm_since);
      win_step(&a, 900, 15, 0, 0.79f, 1200, 1200, 10 * S); CHECK(a.warm.on && a.warm.calm_since);
      win_step(&a, 900, 15, 0, 0.79f, 1200, 1200, 40 * S); CHECK(!a.warm.on); }
    { vkad a = {0}; win_step(&a, 900, 15, 0, nan_, 1200, 1200, 0); CHECK(!a.warm.on);
      win_step(&a, 900, 15, 0, nan_, 967, 1200, 5 * S); CHECK(a.warm.on); }   // 967 < 0.85 x 1200
    { vkad a = {0}; win_step(&a, 900, 15, 0, nan_, 1100, 1200, 0); CHECK(!a.warm.on); }   // 1100 is 92 %: not a cut
    // not known starts nothing
    { vkad a = {0}; win_step(&a, 900, 15, -1, nan_, 0, 0, 0); CHECK(!a.warm.on && !a.open.on); }
    // open and warm: Short
    { vkad a = {0}; win_step(&a, 2600, 25, 2, nan_, 607, 1200, 0); win_step(&a, 2600, 25, 2, nan_, 607, 1200, 5 * S);
      vkad_out o = vkad_out_of(&a, 1); CHECK(o.step == 20 && o.distance == 80 && o.fog == 1); }
    // the player's own choice wins when it is already lighter
    CHECK(vkad_shorter(150, 0) == 150); CHECK(vkad_shorter(150, 300) == 150); CHECK(vkad_shorter(150, 80) == 0); CHECK(vkad_shorter(150, 150) == 0); CHECK(vkad_shorter(0, 80) == 0);
    CHECK(vkad_stronger(1, 0) == 1); CHECK(vkad_stronger(1, 1) == 0); CHECK(vkad_stronger(1, 3) == 0); CHECK(vkad_stronger(0, 0) == 0);
    if (fails) { fprintf(stderr, "t_android_adapt: %d failed\n", fails); return 1; }
    printf("t_android_adapt: ok\n");
    return 0;
}
