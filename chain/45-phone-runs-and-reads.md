# Link 45: The phone's own runs and reads, 3–5 December

**Question.** What did the owner's Fold 7 itself show between 3 and 5 December: its heat table, three Ocarina runs (bare, cooled, bare again), its cool-down, and what the adb shell can read of its platform, GPU, drivers and memory? And what does that change in links 5, 9, 10, 11 and 12?

**Rests on:** links 5, 10, 11 and 12, C5.7, C5.12, D18.44, O9.1, O9.2, O10.1, O11.2, O11.3, D12.49, D10.17. **Leads to:** [link 9](09-next-data.md) (the next runs), [link 5](05-heat.md), [link 11](11-gpu-and-qualcomm-driver.md).

**Read in full:** the staged lines it folds in, [chain-inbox: runs of 3–4 Dec](../chain-inbox/2026-12-04-fold7-runs/README.md) (RD1–RD43) and [chain-inbox: reads of 5 Dec](../chain-inbox/2026-12-05-fold7-reads/README.md) (FRD1–FRD24); [run A's notes](../research/12-fold7-heat-fix/logs/2026-12-04-run-a-notes.md); [run E's notes](../research/12-fold7-heat-fix/logs/2026-12-04-run-e-notes.md); the raw logs and reads in `research/12-fold7-heat-fix/logs/`.

Written on 5 December 2026. Every data line is the owner's phone (SM-F966U1, F966U1UES5AYJ3, Banana Native F7 build `3924821`, Qualcomm's driver 512.800.39), read from the stored logs and raw reads. The last section lists each change it makes in earlier links; each is also marked in place. Times are local.

## How it works

- The heat table is a straight line: headroom = (skin − 15) / 30, light at 40 °C, moderate 42, severe 45 D45.1. So the start check's 0.70 is a skin of 36 °C L45.1.
- Two bare runs that passed the start check at 35–36 °C reached moderate within a minute of the save load and severe about 3 and 5 minutes after it D45.4 D45.6; the cooled run, from 29 °C, stayed under severe D45.5. The start mark is too warm L45.2.
- With the cooler, Link's house held about 29 fps at status 0, but the porch stayed at about 12 fps with every clock at its top D45.5: outdoors is work, not only heat L45.3.
- The adb shell can read the GPU's clock, cap, busy share, temperature and time per step; only `gpuclk` is refused D45.11 L45.5. Both updatable driver packages are empty shells D45.10. RAM Plus writes back to storage D45.13.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D45.1 | Skin thresholds 38.0, 40.0, 42.0, 45.0, 47.0, 60.0, 90.0 °C; headroom thresholds NaN, 0.8333, 0.90, 1.00, 1.0667, 1.5, 2.5: light 40 °C, moderate 42, severe 45, critical 47, so headroom = (skin − 15) / 30. The same on 3 and 5 Dec. Run A's log moved to status 1 at 0.84, 2 at 0.92 and 3 at 1.00 | [F7] | [thermalservice, 3 Dec](../research/12-fold7-heat-fix/logs/2026-12-03-thermalservice.txt); [thermalservice, 5 Dec](../research/12-fold7-heat-fix/logs/2026-12-05-1447-thermalservice.txt); [run A's notes](../research/12-fold7-heat-fix/logs/2026-12-04-run-a-notes.md), "Read from the log" |
| D45.2 | The skin sensor's own `mStatus` turns 1 from about 38 °C (38.7 °C current, 39.8 cached); the battery has only emergency 55 °C and shutdown 85 °C. The HAL lists no cooling device and no GPU sensor (AP, BAT, CP, PA, SKIN, SUBBAT, USB). Its "Cached temperatures" block repeats one stale moment across reads | [F7] | [thermalservice, 3 Dec](../research/12-fold7-heat-fix/logs/2026-12-03-thermalservice.txt); [thermalservice, 5 Dec](../research/12-fold7-heat-fix/logs/2026-12-05-1447-thermalservice.txt) |
| D45.3 | A warm-up of 3 Dec finished at the title screen: the end line `prewarm: N of M pipeline keys …; K left out`; afterwards later starts warmed in seconds (5 Dec: 3,294 of 3,484 keys in 4 s, 7 left out) | [F7] | [the title warm-up log](../research/12-fold7-heat-fix/logs/2026-12-03-204735-fold7-oot-title-warmup.log); [run A2's log](../research/12-fold7-heat-fix/logs/2026-12-05-140215-fold7-oot-run-a2.log) |
| D45.4 | Run A (4 Dec, bare, open, Automatic settings off): heat check READY at headroom 0.69 after a restart; the save loaded at 0.71; status 1 after 10 s, 2 after 35 s, 3 after 3 min, then 0.96–1.00 for 27 min with the GPU cap at 607–900 MHz and CPU caps 1,785–2,745. Link's house at cap 30: 21.9 fps (GPU 36.0 ms at 660 MHz); the porch at cap 20: 12.2 fps (GPU 76.0 ms at 734 MHz). After it: skin 42.0 °C, status 3 | [F7] | [run A's notes](../research/12-fold7-heat-fix/logs/2026-12-04-run-a-notes.md) |
| D45.5 | Run E (4 Dec, the Black Shark cooler on its own sheet, own charger, Intelligent mode; started at 0.47, skin 29.1 °C): the house at 0.75–0.80, status 0, 28.8 fps median, 29–30 from 3:16; the porch at status 2 (0.85–0.94) while the cooler slid, then status 0 with GPU 1,200 MHz and CPU 3.5 / 4.5 GHz, still about 12 fps: GPU 48.5 ms, host CPU about 43 ms a frame. After it: skin 29.9–31.7 °C, status 0, dry glass. The room's AC blew on the phone for 4–5 minutes on the porch | [F7] | [run E's notes](../research/12-fold7-heat-fix/logs/2026-12-04-run-e-notes.md) |
| D45.6 | **Partly replaced by D5.194.** Was: "Run A2 (5 Dec, run A again, not restarted before): start status 0, headroom 0.67, battery 31 °C, 1,481 s. The save loaded at about 120 s; status 2 first at 169 s (about 50 s after the load), status 3 first at 424 s (about 5 minutes after it); status 2 or worse in 262 of 294 windows, 3 in 211. GPU cap under 1,020 MHz in 246 windows (443–967); CPU caps down to 960 / 1,017. Light scenes 21.5 fps (20.0 at status 3), open 11.7. MemAvailable down to 995 MiB; swap 3,106 to 9,092 MiB" | [F7] | [run A2's log](../research/12-fold7-heat-fix/logs/2026-12-05-140215-fold7-oot-run-a2.log), read with `f7 heat log` |
| D45.7 | Cool-down after run A2, open and bare, posture and screen not recorded: stopped at 14:27 at headroom 0.98 (about 44 °C); skin 34.0 °C at 14:35; 31.1–31.3 °C, headroom 0.54, at 14:47, when `heat wait --headroom 0.55` passed at once | [F7] | [heat wait, 5 Dec](../research/12-fold7-heat-fix/logs/2026-12-05-1447-heat-wait.txt); [chain-inbox: reads of 5 Dec](../chain-inbox/2026-12-05-fold7-reads/data.md), FRD17 |
| D45.8 | Platform (5 Dec): build `BP2A.250605.031.A3.F966U1UES5AYJ3`, `ro.boot.rp` 5, One UI 80000, security patch 2025-10-01, vendor and board API 202404, virtual A/B on slot `_a`, verified boot green, both lock flags 1; kernel `6.6.57-android15-8-31566393-abogkiF966USQS5AYJ3-4k`, 4,096-byte pages, SELinux Enforcing; `ro.hardware.egl` adreno, `persist.graphics.egl` empty; device states CLOSED, TENT, HALF_OPENED, OPENED and two CONCURRENT ones; `/dev/gunyah` present | [F7] | [getprop](../research/12-fold7-heat-fix/logs/2026-12-05-1447-getprop.txt); [kernel](../research/12-fold7-heat-fix/logs/2026-12-05-1447-kernel.txt); [device states](../research/12-fold7-heat-fix/logs/2026-12-05-1447-device-states.txt); [gunyah](../research/12-fold7-heat-fix/logs/2026-12-05-1447-gunyah.txt) |
| D45.9 | CPU: implementer 0x51, part 0x001; Features include LRCPC, ILRCPC, SHA3, SHA512, `uscat`, BTI, pointer authentication, SSBS, I8MM and BF16, and no `lrcpc3`, `sve`, `sme` or `mte`; `dalvik.vm.isa.arm64.variant` oryon | [F7] | [cpu](../research/12-fold7-heat-fix/logs/2026-12-05-1447-cpu.txt); [getprop](../research/12-fold7-heat-fix/logs/2026-12-05-1447-getprop.txt) |
| D45.10 | `ro.gfx.driver.0` is Samsung's `com.samsung.gamedriver.sm8750` (13,101 bytes, 16.0.00.0, minSdk 36), `ro.gfx.driver.1` Qualcomm's `com.qualcomm.qti.gpudrivers.sun.api35` in `/vendor/app` (8,503 bytes, 0.1.0, minSdk 35); both have `primaryCpuAbi` null and no `lib` folder | [F7] | [driver packages](../research/12-fold7-heat-fix/logs/2026-12-05-1447-driver-packages.txt); [Qualcomm's](../research/12-fold7-heat-fix/logs/2026-12-05-1458-qualcomm-driver-package.txt); [Samsung's](../research/12-fold7-heat-fix/logs/2026-12-05-1458-samsung-driver-package.txt) |
| D45.11 | Over adb, phone idle: `clock_mhz` 222, `max_clock_mhz` 1200, `min_clock_mhz` 160, the 15 steps 1,200–160 MHz, `max_gpuclk` 1,200,000,000, `gpu_model` `Adreno830v2`, `gpu_busy_percentage` 0 %, `temp` 33600, `throttling` 0, `thermal_time` 68381, and `gpu_clock_stats`: 15 counters summing to 3.27 h as microseconds (the time since start [inferred]), 36 % at 160 MHz, 17 % at 443, 5 % at 1,200. Only `gpuclk` has been refused (2 and 3 Dec; not tried again). Partly replaces D5.39: the GPU clock reads over adb as `clock_mhz`, so GPU clocks no longer come only from Banana Native's lines. Partly replaces D11.12: the adb shell reads the GPU's clock and cap; only `gpuclk` is refused | [F7] | [kgsl reads](../research/12-fold7-heat-fix/logs/2026-12-05-1458-kgsl-reads.txt); [kgsl folder](../research/12-fold7-heat-fix/logs/2026-12-05-1447-kgsl.txt) |
| D45.12 | `perfetto --query` lists one GPU source, `android.gpu.memory`; no counter or render-stage source. `/vendor/lib64` holds `libgpudataproducer.so` | [F7] | [perfetto](../research/12-fold7-heat-fix/logs/2026-12-05-1447-perfetto.txt); [driver files](../research/12-fold7-heat-fix/logs/2026-12-05-1447-driver-files.txt) |
| D45.13 | `zram0`: backing device `/dev/block/loop50`, disk size 20 GiB, 2.59 GiB held as 0.70 GiB (3.7 to 1), peak 5.19 GiB; `bd_stat` has 17 numbers, whose first three read as mainline's give 2,207,232 pages (8.4 GiB) written to storage since start [inferred: Samsung's layout unread]. `/proc/swaps` refused | [F7] | [zram](../research/12-fold7-heat-fix/logs/2026-12-05-1458-zram.txt); [swap](../research/12-fold7-heat-fix/logs/2026-12-05-1447-swap.txt) |
| D45.14 | **Partly replaced by D5.197.** Was: "Memory before runs: a restart left 4,706 MiB in compressed swap (4 Dec); at 14:47 on 5 Dec, after A2 and no restart, MemAvailable 7,197 MiB, 2.79 GiB in swap, so `heat check` asked for a restart" | [F7] | [chain-inbox: runs of 3–4 Dec](../chain-inbox/2026-12-04-fold7-runs/data.md), RD7; [heat check, 5 Dec](../research/12-fold7-heat-fix/logs/2026-12-05-1447-heat-check.txt) |
| D45.15 | `cmd gpu vkjson`'s top-level `apiVersion` is 4210688, Vulkan 1.4.0, the loader's instance version; the driver's own version was beyond the 400 bytes read | [F7] | [vkjson head](../research/12-fold7-heat-fix/logs/2026-12-05-1458-vkjson-head.txt) |
| D45.16 | Draws a frame in the six stored Ocarina logs (1–5 Dec): Link's house and other light rooms 750–1,250, the porch facing the village 3,000–3,500, almost none from 1,500 to 2,000; `heat log` split light from open at 1,000, so the house counted as open. Over adb `current_now` is refused and `dumpsys battery` prints `current now` in µA (RD6). Kit, 5 Dec: the split is 2,000; `bench` takes the watts from `dumpsys battery` when sysfs is refused; `heat check` reads `thermal_pwrlevel` (RO7) | [F7]; [doc] (the kit) | [run data](../chain-inbox/2026-12-04-fold7-runs/data.md), RD6; [open](../chain-inbox/2026-12-04-fold7-runs/open.md), RO7; `kit/f7kit/heatlog.py` (`HEAVY_DRAWS`) |

## Logic

| ID | From | Therefore |
|---|---|---|
| L45.1 | D45.1 | **Replaced by L5.63.** Was: "The kit's marks in degrees of skin: the start check's 0.70 is 36 °C, GameNative patch 0001's 0.80 is 39 °C, Banana Native F7's 0.85 is 40.5 °C (just past light), 0.55 is 31.5 °C. A degree is 0.033 of headroom" |
| L45.2 | L5.63, D45.4, D45.5, D45.6 | Two bare runs started at 35–36 °C and passed the check; after the save loaded, run A reached moderate in 35 s and severe in about 3 minutes, run A2 moderate in about 50 s and severe in about 5 minutes; the cooled run started at 29 °C and stayed at or under moderate. The 0.70 mark leaves 9 °C, which play spends in minutes, so it does not mark a cool start; 0.55 is the next mark to try [inferred: one cooled run, no bare run from 0.55] |
| L45.3 | D45.5, D45.4 | At status 0 with every clock at its top the porch still ran about 12 fps: GPU 48.5 ms and host CPU about 43 ms a frame, against 50 ms for 20 fps. So 20 fps outdoors needs less work per frame (draw distance, fog), not only a cool phone; the cooler alone does not reach it |
| L45.4 | D45.4, D45.5, D45.6 | In Link's house the cooler made the difference: 28.8 fps at status 0 against 21.5–21.9 at status 3. Light scenes are heat-bound, open ones work-bound |
| L45.5 | D45.11, D11.12, D10.57, D11.89 | Only `gpuclk` is refused to the shell; the clock, cap, busy share, temperature and time per step all read. So the kit can take the GPU clock over adb (`clock_mhz`) and a run's clock profile from two `gpu_clock_stats` reads (5 Dec: `clock_mhz` in `f7 doctor`, `heat check` and `bench`, `gpu_clock_stats` in `heat check` and `heat wait`: D11.89). Partly replaces L10.16: only `gpuclk` is refused (the two levels read on 3 Dec: D10.57; `max_gpuclk` on 5 Dec), so GPU clocks no longer come only from Banana Native's lines. Partly replaces L7.22 and L7.24: adb reads the GPU's clock and cap, and `f7 bench` logs both in any app's run, GameNative's too (read on this phone only idle so far) |
| L45.6 | D45.10, D12.49 | On this phone both updatable driver packages are shells too small to hold a driver: there is nothing to load from them without a firmware or store update |
| L45.7 | D45.13, D10.17 | RAM Plus is set up to write back to storage on this phone, and most likely has [inferred]; swap high at a run's start (D45.6, D45.14) is CPU and storage work during play |
| L45.8 | D45.7, L5.63 | The first cool-down: from severe to 0.54 within 20 minutes, open and bare, most of it in the first 8 (10 °C). `heat wait` should log each one (proof-plan run J) |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|
| C45.1 | L45.2, C5.7 | Start a test session at headroom 0.55 or lower (`f7 heat wait --headroom 0.55`, skin about 31.5 °C), after a restart, with MemAvailable 8,000 MiB or more. 0.70 is not a cool start. Partly replaces C5.14: its headroom mark (the kit's default since the merge of 6 Dec: D5.192) | Provisional: no bare run from 0.55 yet (O45.2) |
| C45.2 | L45.3, L45.4 | Ocarina at 30 in light scenes needs a cooler or air; at 20 outdoors it needs less work per frame as well: run C (cooler, Draw distance Medium, then Short) comes next | Provisional: one run each (A, A2, E) |
| C45.3 | L45.5 | The GPU clock, cap, busy share, temperature and time per step are read over adb without root; only `gpuclk` is refused. Partly replaces C11.5: its first sentence. Partly replaces C10.7: that the GPU clock comes only from Banana Native's lines. Partly replaces C5.7: its Status's 'adb read no GPU clock here' | Holds: read once, phone idle; not yet during a game (O45.3) |
| C45.4 | L45.6 | No driver can come from the phone's updatable driver packages on this firmware; STATE's open item 10 is closed | Holds |
| C45.5 | L45.7 | Restart before each run, as swap carried over from play (3.1 GB at A2's start) is memory and CPU work the run then pays | Holds as a rule; its cost is not measured |

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O45.1 | Run C: the porch at cap 20 with the cooler, Draw distance Medium, then Short in another session | The run A route; `heat check` before and after (the GPU time per step); `heat log` | the cooler, a cool start (C45.1) | 15–19 fps with Medium: the GPU time falls more than the host CPU's 43 ms; 20 only with Short [inferred] | C45.2, and Automatic settings' choices (C6.4) |
| O45.2 | A bare run from headroom 0.55 | As run A, after `heat wait --headroom 0.55` | a restart, about 30 min of rest | Status 2 and 3 later than in runs A and A2 (status 2 35 s and about 50 s after the save loaded, status 3 about 3 and 5 minutes after it); how much later is open [inferred: about 4.5 °C more room, while the skin rose about 4 °C in the 10 s after run A's load: L5.30] | C45.1 |
| O45.3 | The unit of `gpu_clock_stats` and `thermal_time`, and the files during a game | Two reads 60 s apart with the game running | adb | Microseconds; `thermal_time` grows while throttled | C45.3 |
| O45.4 | The driver's Vulkan version over adb | `cmd gpu vkjson` past its first 400 bytes, identifiers left out | adb | 1.3.284 and 512.800.39, as the 1 Dec log | D45.15, a record before any update |
| O45.5 | Samsung's `bd_stat` layout | The Fold 7's or S25's kernel source, `drivers/block/zram` | reading | Mainline's three fields first | L45.7 |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
| M45.1 | The runs, every five-second line | [timeline](../chain-inbox/2026-12-04-fold7-runs/timeline.tsv) | 976 rows of the warm-up, run A and run E |
| M45.2 | The staged lines this link folds in | [runs of 3–4 Dec](../chain-inbox/2026-12-04-fold7-runs/data.md); [reads of 5 Dec](../chain-inbox/2026-12-05-fold7-reads/data.md) | RD1–RD43 and FRD1–FRD24, each with its source |
| M45.3 | The proof plan | [report 12, 08](../research/12-fold7-heat-fix/08-proof-plan.md), section 4 | Runs A to K |

## What this link changes in earlier links

Each line named below was also marked in place on 5 Dec (long quotes of old text were shortened to make room; the full text is in git history).

- **Link 5:** C5.7's start mark of 0.70 gives way to C45.1 (0.55, a restart, 8,000 MiB free). O9.2 (run A) is answered by D45.4, D45.6.
- **Link 9:** O9.1 (the heat table) is answered by D45.1, D45.2; the next runs are O45.1 and O45.2.
- **Link 10:** O10.1 is mostly answered by D45.8, D45.9, D45.10, D45.13; D10.17's write-back is now read on this phone (D45.13, L45.7).
- **Link 11:** C11.5 is replaced by C45.3, L11.6 by L45.5; D11.12 holds for `gpuclk` alone; O11.2 is answered by D45.11, and its expectation ("most likely the rest too") failed; O11.3 is partly answered by D45.12 (`--gpuwork` still unread); L11.26's revision 2 is read (`Adreno830v2`, D45.11).
- **Link 12:** D12.49's packages are shells on this phone (D45.10, C45.4).
