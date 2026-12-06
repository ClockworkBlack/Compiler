# research/13-measurement-gaps, link 7: worked watt estimates for Ocarina and GTA V, and the GPU-clock levers

> **Slice:** `research-13-measurement-gaps-link7-01` · **Prefix:** `JE` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 5 data lines (marked `src` or `repo`)

The CPU-heat note's worked estimates put a heavy outdoor Ocarina scene held to 20 fps under the 2.0 GHz CPU clamp at 3.3–5.7 W for the whole phone, about a third of it CPU, and GTA V at a 30 cap at 2.2–4.3 W with the CPU near half; at 30 fps outdoors with free clocks Ocarina would need 9–13 W. All five are the note's own arithmetic on inputs already staged (the tuner's per-core table XGD12, the hot log's frame-thread times XGD16, the AYN Thor's thread profile YBD2) and none is measured; they are kept apart from those inputs because they are the only whole-phone splits by game. The GPU-clock note's lever table adds no fact; one consequence of the verification (an app with a modern target reads the clock) is staged as logic.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| D. Worked estimates (inferred; every input labelled) | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "D. Worked estimates (inferred; every input labelled)" | JED1–JED5, JEL1; inputs staged as XGD12, XGD16, XHD2, YBD2; the compile-thread row is XHD2 added to JED2 | D7.5, D5.31 |
| Levers | [research/13-measurement-gaps/notes/gap-gpu-clock-readers](../../research/13-measurement-gaps/notes/gap-gpu-clock-readers.md), "Levers" | JEL2; nothing else new: a ranked list of reads and builds whose facts are JCD1–JCD25 and XJD1–XJD10 | B10.4, B11.1 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| JED1 | Estimate for Ocarina in menus, the title screen and light scenes at a 30 cap on the Fold 7: the two frame threads use about 0.10 of a core (0.05–0.09 W), other threads are taken as at most one core-equivalent on a performance core, the GPU under 0.2 W in menus, base 0.9–1.2 W: 1.2–1.9 W in all, CPU 5–40 %. Inputs from the hot 1 Dec log and report 12's power budget. | [inferred] | report | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "D. Worked estimates (inferred; every input labelled)" | link 7 (and 5); a menu figure for the budget beside staged TND28 |
| JED2 | Estimate for a heavy outdoor Ocarina scene held to 20 fps with the CPU clamped near 2.0 GHz on the Fold 7: the frame threads' 98.3 ms of core time a frame (XGD16) fill 1.97 cores at 20 fps, plus 0.15–0.25 core of other threads; CPU 1.0 W (all on performance cores) to 1.8 W (frame threads on the prime cores), GPU 1.4–2.7 W, base 0.9–1.2 W: 3.3–5.7 W in all, CPU 20–44 %. With the compile thread still running, 3.8–6.6 W. | [inferred] | report | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "D. Worked estimates (inferred; every input labelled)" | link 7 (and 5); adds a CPU share to C7.1's "20 outdoors"; the per-core watts are a standard-8 Elite tuner table (XGD12) |
| JED3 | Estimate for the same outdoor scene at 30 fps with free clocks: the replay thread would need about 2.75 GHz and the encoder 3.15 GHz (45.8 and 52.5 ms of core time at about 2 GHz scaled to 33.3 ms), CPU 2.2–3.9 W, GPU 6–8 W (report 12), base 0.9–1.2 W: 9–13 W in all, CPU 20–35 %; not reachable if the 2.0 GHz clamp holds. | [inferred] | report | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "D. Worked estimates (inferred; every input labelled)" | link 7 (and 5); beside staged XGL2 (the clamp bounds the scene at about 16–21 fps) |
| JED4 | Estimate for GTA V Legacy at a 30 cap, 1280x720 reduced settings, with Fold 7 CPU clocks near 2 GHz: the AYN Thor's 3.8–4.0 busy cores uncapped at about 50 fps scale to 2.3–2.9 at 30 fps; CPU 1.0–1.3 W on performance cores, 1.4–1.65 W with the main and render threads on the prime cores; GPU 0.3–1.4 W, base 0.9–1.2 W: 2.2–4.3 W in all, CPU about 45 % (28–59 %). Whether Samsung clamps GameNative near 2 GHz is unknown, and an Oryon core is assumed to equal a Thor core, good to a factor of 1.5 either way. | [inferred] | report | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "D. Worked estimates (inferred; every input labelled)" | link 7 (and 5); a watt figure for C7.3's GTA V 30 cap; rests on D7.5 and staged YBD2 |
| JED5 | Same GTA V case with free clocks (the governor running the same work near 3 GHz or more part of the time): energy per cycle 0.35–0.45 against 0.225 nJ, so CPU 1.6–3.3 W and 2.8–5.9 W in all, CPU 38–73 %. | [inferred] | report | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "D. Worked estimates (inferred; every input labelled)" | link 7 (and 5); with JED4: the GTA V cap halves the CPU's heat only if clocks also fall |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| JEL1 | Against the notes' budget of about 4.5 W open (3.5–6) and 3.5 W folded (2.7–4.4) (staged TND28), Ocarina outdoors at 20 fps (3.3–5.7 W) runs from inside the folded budget to beyond it (5.7 against 4.4 W), so it cannot say whether a 30-minute session holds its cap; GTA V at 30 (2.2–4.3 W) lies at or under even the folded budget, so if the estimate holds (it is good only to a factor of about 1.5, JED4) its cap is not heat-bound; and the CPU, a third to a half of each, is as large a lever as the GPU [inferred]. | JED2, JED4, D7.5 | link 7 (C7.1, C7.3, C7.2) |
| JEL2 | A patch that logs `gpuclk` and `max_gpuclk` from the GameNative F7 app, as the GPU-clock note's lever 4 proposes, is likely to work: a targetSdk-35 app (Banana Native F7) reads both files on this phone (JCD4, D11.12), so the note's caveat that a modern-target app may be refused no longer applies; one throw-away read in the F7 app still decides it [inferred]. | JCD4, D11.12, D16.35 | link 16 (and 11) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| JEO1 | Whether Samsung holds GameNative's CPU near 2 GHz as it appears to hold Banana Native's (only Banana Native's caps were ever read). We expect the same clamp [inferred, no basis beyond Banana Native]. | `adb shell 'cat /sys/devices/system/cpu/cpufreq/policy*/scaling_max_freq'` with GTA V in front, as staged XGO1 does for Banana Native | phone, adb, a running GameNative game | Which of JED4 and JED5 applies to GTA V |

## Corrections found

None.
