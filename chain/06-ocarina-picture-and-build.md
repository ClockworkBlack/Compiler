# Link 6: Ocarina's picture, and the F7 build of Banana Native

**Question.** Objects pop in, flicker and flash gold. What causes it on this phone, and what should our build of Banana Native carry?

**Rests on:** C3.1, C5.1, L5.1, L5.5. **Leads to:** [link 7](07-thirty-fps-floor.md), [link 9](09-next-data.md).

**Read in full:** [objects/](../research/objects/README.md) (then 01 to 05), [the build 3 analysis](../banana/research/2026-12-02-build3/README.md), [banana/README.md](../banana/README.md).

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D6.1 | With Keep cave walls on, the owner still sees fences and wooden things in Kokiri Forest flash, sometimes golden for a frame, and objects pop in and out | [F7] (seen by the owner) | objects README, update |
| D6.2 | The mesh arena ran out in 1, 5 and 4 frames of three sessions; each time the later mesh draws of that frame (houses, plants) drew nothing | [F7] | objects README, update |
| D6.3 | On a cold cache 52–62 draws per 300 frames were skipped while their pipelines compiled | [F7] | objects README, update |
| D6.4 | The phone's driver (`0x80320027`) is older than `0x80320048`, the AYN Odin 3 driver on which every published fix was measured | [F7], [8E] | objects README, update |
| D6.5 | Keep cave walls cures Qualcomm's driver reading some occlusion counts as 0 (objects vanish or blink); on older builds it cost Hyrule Field 20.1 → 12.5 fps on an Odin 3; PR #629 makes it cheaper | [8E] | objects README, bottom line |
| D6.6 | No Banana Native report describes objects turning gold on Qualcomm's driver | [doc] | objects README |
| D6.7 | GPU work per draw is the same in the official app and the F7 build (14–25 thousand cycles) | [F7] | build 3 analysis, summary |
| D6.8 | On a fan-cooled Odin 3: light scenes take 24–26 ms of GPU against a 33.3 ms budget; open areas run 20–22 fps at full distance | [8E] | objects README, settings table |
| D6.9 | A Draw distance below Auto cuts scenery off so it pops in; Full vegetation off leaves plants out | [doc] | objects README; corrections log |
| D6.10 | A hot phone compiles pipelines several times slower, so pop-in lasts longer | [report] | objects README |

## Logic

| ID | From | Therefore |
|---|---|---|
| L6.1 | D6.7, L5.1 | The F7 build's code did not cause the low frame rate; heat did |
| L6.2 | D6.2, D6.3 | Two draw losses are measured, and each has a direct fix: a larger mesh arena, a short wait for a pipeline instead of skipping the draw, prewarming first, and a warm cache |
| L6.3 | D6.1, D6.4, D6.5, D6.6 | The flicker has no proven cause on this driver. The leading candidate is the occlusion counts, but every fix was measured on a newer driver, so only an A/B on the phone can decide |
| L6.4 | D6.8, D6.9 | No single settings set is right everywhere: the full picture fits light scenes on a cool phone; open areas need the reduced distances with a 20 cap |
| L6.5 | D6.10, C5.1 | Starting cool matters for the picture too, not only for speed |
| L6.6 | L6.4, L5.3 | The switch between the two sets can be automated from scene and heat, but must stay off during tests so runs compare like with like |

## Conclusions

| ID | Conclusion | Status |
|---|---|---|
| C6.1 | F7 build 3: v0.3.54 plus upstream #629, #776, #661, #697 and patches 0001–0014 (clock floor follows the frame, 32 MiB mesh arena, pipeline waits, counters, four live test sliders) | Built; no log from the phone yet |
| C6.2 | Two profiles: **picture** (distances Auto, Full vegetation on, cap 30) in light scenes on a cool phone and when hunting a flicker; **frame rate** (cap 20, Draw distance Medium, Fog Light) in open areas | Holds; untested from a cool start |
| C6.3 | Whether Keep cave walls stays on by default is decided by the flicker A/B | Open: O9.3 |
| C6.4 | F7 build 4 adds Settings › Automatic settings, off by default; keep it off for run A and the A/B | Built; not run |

## Changed by later links

Nothing yet.
