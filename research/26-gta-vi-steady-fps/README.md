# 26. GTA VI: what we must learn before the frame rate can be steady

17 Dec 2026, about 22:45 UTC. A desk read of the GTA VI runner work. It covers the runs of 17 Dec, from runner f7.4 at 00:58 to f7.11 at 22:15 UTC, and what the other sessions of that day were doing. **Nothing here was run on the phone.** The IDs (MRD, MRL, MRO) are staged lines in `chain-inbox/2026-12-16-memory-research/` on branch `claude/awesome-bohr-i69w8v`. "Research 25" is `research/25-gpu-time-on-turnip/` on that branch. This branch does not have them yet.

## 1. Result first

- **Today's frame rate is low and uneven, and steady pacing cannot be worked on yet.**
  - On the one cool start, the world ran 2.7, 4.1 and 3.6 fps in minutes 3 to 5 (22:05 UTC, MRD88). The owner's overlay read 4.0 to 4.6 fps.
  - On f7.11, started warm, it ran 2.4 to 2.8 fps (22:15, MRD90).
  - Every run so far has ended within 4 to 10 minutes [F7].
- **A frame takes about 250 to 450 ms. Only part of that is the GPU drawing** [F7, MRD88, MRD90]:
  - **GPU work:** 150 to 240 ms a frame on the graphics queue. Mesh-shader emulation is the largest single part, at 50 to 95 ms.
  - **Waiting to be fed:** 70 to 430 ms a frame (64 to 274 ms on the cool start) in which the runner's GPU timer reads "between lists", mostly "a submission not yet sent".
  - The waiting part is the larger one, and it swings the most. **Nothing yet says what fills it.**
- **Five causes of the swings are already measured** [F7]:
  1. Paging: 100 to 320 MB a second read back from swap. The game's process had 2.3 GB in RAM and 5.1 GB in swap (MRD90). On 16 Dec, swap reads rose seconds before the frame rate fell to 0.4 fps.
  2. Heat: thermal status 2 by 60 to 125 s in every run, and 3 by about 5 minutes.
  3. Stalls when a program is made in the world: 662 stalls of 50 ms or more in about 5 minutes, 82.6 s in all. About 87 % of that time is neither reading the saved program nor creating it (MRD90). The longest was 8.4 s.
  4. Streaming pressure: it went from level 1 to level 4 in 11 s (MRD86).
  5. Memory that keeps growing until Android or the kernel ends the game: command streams still grow about 50 MB a minute with the cap on, and nine command allocators were held for over 600 frames (MRD87, MRD90, MRL58).
- **The honest ceiling** [inferred]:
  - With today's GPU time and no waiting at all, the game would run 4 to 6 fps.
  - With the mesh emulation's 50 to 95 ms also gone, about 6 to 10 fps.
  - **A steady 10 fps is the first target that means anything.** 30 fps needs 33 ms of GPU a frame, 5 to 7 times less than today.
- **Not worth learning yet:**
  - Frame caps, frame generation and panel refresh. Generating frames from 3 fps gives no playable result.
  - Rendering fewer pixels: 432x240 did not shorten the GPU's frame (MRL25).

## 2. The questions, in order

Each question gives why it matters, what we already know, how to learn it, and what we expect before the run, so that a result can surprise us.

### Q1. What fills the 70 to 430 ms a frame in which the GPU waits for a submission?

- **Update, 18 Dec (the 23:42 UTC run, f7.14, a cool start; MRD97 and the driver session's reading of it):** the gap shrank. "A submission not yet sent" read mostly 4 to 336 ms a frame, and from 320 s the GPU was busy 97 to 99 % of the time, its graphics queue 210 to 345 ms a frame, mesh emulation 50 to 81 ms of compute plus 28 to 48 ms of raster. In that run the wall was the GPU, not the CPU's pacing, though from 190 s it ran at thermal status 2 and from 385 s at 3, so at a lowered clock. Q1 still holds for the first minutes and for warm starts, but the GPU-side items (the mesh runs, section 4's P3 and P9) come first.
- **How the runner submits (the runner session's reading of its own code, 17 Dec; not measured):** it has no frames-in-flight setting. The title paces itself on the runner's frame clock and waits on the flip event before each present. The title's lists go to a lander thread asynchronously, up to `LARP_MAX_INFLIGHT_LISTS` (default 256), so the CPU can record frame N+1 while the GPU runs frame N, unless the title waits on its own fence for frame N-1, which nobody has read yet. `LARP_SUBMIT_AHEAD=1` (off) moves even the host submit to a worker thread, `larp-submit-ahead`, and drains at each present.
- **Why it matters:** this is the largest part of the frame and the one that swings most.
- **What we know:**
  - The runner's GPU timer sees the gap, but nothing times the CPU side of it.
  - f7.11's stall split covers only programs being made (MRD90).
  - There are four candidates, all [inferred]:
    - the title's render thread running slowly under FEX;
    - that thread waiting on page faults while the phone swaps;
    - locks shared with the threads that make programs;
    - the runner translating shaders on that thread.
- **How to learn it:** a runner line every 5 s for the submitting thread:
  - wall time against the thread's own CPU time;
  - major page faults a frame;
  - time blocked on locks.

  Read the app's run log of clocks, cores and threads (GameNative F7 patch 0076) beside it: which cores the title's threads run on, and at what clock. Samsung capped Banana Native's CPU at about 2.0 GHz on a cool phone (chain C5.13), and GameNative's cap is unread. This is a runner build, for the runner session.
- **On the board (18 Dec):** the runner session holds this question as `gpu.not-yet-sent`. Section 4's P2, P4 and P5 are three ways to answer it without a runner build.
- **What we expect:** while the phone swaps more than about 100 MB a second, most of the gap is page faults [inferred]. Wrong if the thread is running most of that time. Then the CPU is the limit: FEX and the CPU clock become the levers, not memory.

### Q2. How fast, and how even, is a minute in the world with no paging?

- **Why it matters:** no such minute exists on this phone (the memory-wall report). Without one, we cannot tell how much of the unevenness is paging.
- **How to learn it:**
  1. Set the smallest memory set-up the runner allows: `--stream-budget 2000`, the quality keys low, and research 25's draw-count keys at their lowest.
  2. Start cool and unplugged, and stay in one small area.
  3. Read swap reads and frame times every 5 s.
- **What we expect:** while swap reads stay under about 10 MB a second, frame times spread far less [inferred]. Wrong if the spread stays the same. Then paging is not what makes frames uneven, and Q1 decides what does.

### Q3. Do we have each frame's time, or only averages?

- **Why it matters:** the runner logs fps a minute and 5 s windows. The project's floor test (`f7 bench`, FPS report 07) needs the time between every two frames. Without it, "steady" cannot be judged.
- **How to learn it:**
  1. Check whether the app's **Frame meter…** (GameNative F7 patch 0055) works for the runner. It was built for GTA V's test menu.
  2. If it does not, have the runner log a timestamp at each present.
- **What we expect:** a small build. It is needed before any claim of a steady frame rate.
- **Update, 18 Dec (section 4, P1):** no build may be needed. The frame meter measures every game frame in a Gamescope session, and the runner runs in one (chain-inbox WL lines name Gamescope for its sessions). But no 17 Dec run had the meter or the run log on. Board item `pace.frame-times`.

### Q4. Where does the speed settle after 15 minutes, with and without the cooler?

- **Why it matters:** no run has lasted past about 10 minutes, and the Black Shark cooler has never been used in a logged run. A cool start gave about a third more frame rate (MRL15). Every run then reached thermal status 2 within about 2 minutes, so the frame rate drifts down as the phone heats.
- **How to learn it:** the GPU clock cannot be read without root (chain C11.5). Instead, use one fixed GPU program's time from `LARP_CARD_TIMES=1` as a stand-in for the clock, and log it over a long run. Run it once with the cooler on in low mode, powered from the wall (proof-plan run E), and once without.
- **What we expect:** with the cooler, the fixed program's time stays flat for longer. Without it, the time rises as the thermal status climbs [inferred]. This depends on Q9: a run has to live long enough to show it.

### Q5. What will the correct lighting-cache update cost?

- **Why it matters:** the colour fix may make frames slower and less even.
- **What we know:**
  - The two lighting-cache programs most likely get thread counts that the runner reads as group counts (MRL60, MRL61, MRD92).
  - Read as threads, a correct update is about 870,000 to 930,000 groups a frame. The guard now clamps it to 65,535 groups: up to about 14 times less work than the title asks for.
  - Before the guard, these two programs took about 350 ms a frame each (MRD50).
- **How to learn it:**
  - First the owner's f7.11 log run (MRO26), which the awesome-bohr session asked for.
  - Then, on f7.12 with the fix, `LARP_CARD_TIMES=1` on both programs.
- **What we expect:** tens of milliseconds a frame, not hundreds, if the counts are threads [inferred]. Wrong if it costs over about 100 ms. Then the update needs splitting, a part of the table each frame, to keep frame times even.
- **Answered in part, 17 Dec 23:10 UTC** [F7, warm start; the runner and driver sessions' board, `speckle.vt-threads`, MRD95]: with the counts read as threads, each program cost 40 to 66 ms a frame and the picture filled with coloured noise, so the thread reading is out. The next run caps the count at the signature's 60,000 (`speckle.run-vt-cap`, runner f7.14), where the two are expected to cost under 1 ms each.

### Q6. Does the mesh emulation's 50 to 95 ms come down?

- **How to learn it:** MRO25's runs, one per cool, unplugged session, after MRO26:
  1. Runner f7.11 as the baseline.
  2. `LARP_F7_MESH_COMPACT=1`.
  3. The same with `LARP_F7_MESH_CULL=1`.

  Set `LARP_MESH_EMU_MB=4` on every run.
- **What we expect:** mesh emulation falls well below 50 ms a frame. Wrong if it stays, or if geometry goes missing.

### Q7. Do the stalls in the world come back on every run, or only the first time?

- **What we know:**
  - `CS_GenerateMaterialMasks` stalled 8.4 s and `MS_VS_Transform` 3.9 s. Most of that time was neither the read nor the create (MRD90).
  - The same programs were slow at 17:27 and fast at 18:24, with the same saved programs (MRD84).
- **How to learn it:** go the same route twice, in two cool sessions. Compare which programs stall and for how long.
- **What we expect:**
  - **If they stall again:** the runner's translation or a lock is redone every run, so a saved translation or a shorter lock is the fix.
  - **If they do not:** a warm-up walk before each measured run is enough.

### Q8. Does any single GPU submit still come near 2 s?

- **Why it matters:** KGSL ends a submit at 2 s, and the device is lost (MRL19). Frames now take 250 to 450 ms, but a paging spike can still stretch one submit.
- **How to learn it:** the slow-submit lines of F7mem5 or a newer F7mem build, and research 25's one LRZ A/B (lever 5).
- **What we expect:** no submit over about 1 s on a cool run. Wrong if one is: then the next step is to split submits.

### Q9. Do the memory pools stop growing over 20 minutes?

- **Why it matters:** a run that slows as it ages can never be steady, and today every run is ended by memory or by the GPU.
- **How to learn it:** after the runner session's fix for allocators held without end, one long run. Every minute, read Turnip's `cs` and live command buffers, the leased allocators, the game's RAM and swap, and the memory still available.
- **What we expect:** every pool levels off within about 5 minutes of reaching the world. Wrong if any one keeps rising. That pool is the next fix.

### Q10. Which apps does Android treat as games, and does that lift the CPU cap?

- **How to learn it:** the Adreno 830 report's test 4, plus the clocks from Q1. This ties to Q1: if the submitting thread is limited by the CPU, a higher cap is a free gain.

## 3. Suggested order of runs and builds

**The owner's runs.** Change one thing per run. Start cool, unplugged, with at least 20 minutes between runs:

1. f7.11 with MRO26's two variables. The awesome-bohr session is already waiting on this run (Q5).
2. The minute with no paging (Q2).
3. MRO25's mesh runs (Q6).
4. f7.12 with the lighting-cache fix, timed (Q5).
5. One long run with the cooler (Q4, Q9). Repeat the route of run 2 for Q7.

**For the sessions:**

- The runner: Q1's per-frame CPU split, Q3's present timestamps, and Q9's allocator fix.
- The app: check whether the Frame meter runs for the runner (Q3).

**Who is doing what (17 Dec, about 22:30 UTC):**

| Session | What it is doing |
|---|---|
| "Awesome Bohr work" | Waits on the owner's f7.11 run (MRO26) |
| "Token Evaluator and runner memory" (the runner session) | Builds f7.12: the colour guards and the thread-count fix |
| "GTA 6 graphics issues" | Reads the same two branches for the colour faults |

None of them is working on Q1, Q2, Q3 or Q7.

## 4. Monitors, logs and switches to add (18 Dec)

The stack already has about 140 named switches (runner, VKD3D-Proton F7, Turnip F7, F7 Wine, the app), and the runner already times the GPU per list (`LARP_CARD_TIMES`). Section 2's questions need four things it lacks:

- each frame's time;
- what the title's thread does while the GPU waits;
- what Turnip does inside a render pass;
- how much of the CPU time is FEX translating code.

Below, each item says what it answers, how to switch it on, what it costs, and where it comes from: **chain** (this project's lines), **pool** (`research/pool/`) or **web** (upstream source read on 17–18 Dec).

Two earlier reports already cover the adb side, and this section builds on them, not again:

- [report 15](../15-gemini-platform-and-observability/), batch H: SurfaceFlinger's timestats, the heat sensors, and Perfetto's clock and heat events;
- [report 14](../14-expert-measurement-gaps/README.md): the GPU clock through Perfetto.

The source pool has nothing newer on any project named here: its digest lists no change to Mesa's tracing, FEX's statistics or vkd3d-proton's limiter.

| # | What | Answers | How to switch it on | Cost | On the board | Source |
|---|---|---|---|---|---|---|
| P1 | **The app's run log and frame meter, on every GTA VI run** | Q3: each frame's time, in the meter's report as usual, 95 %, 99 % and longest every 30 s; and every second, the CPU clocks and caps plus the six busiest threads with their cores and share of a core | Edit container › Environment › **+** `F7_RUNLOG=1` (leave `F7_ADPF` unset so nothing changes); the game's menu › **Try a set-up (F7 tests)** › **Frame meter…** › **Panel over the game** | None to build. The meter leaves out a 30 s window with fewer than 30 frames (about 90 at 3 fps) | `pace.frame-times` | chain: GameNative F7 patches 0055, 0056, 0076 (`kit/gamenative/README.md`, `kit/f7fg/README.md`) |
| P2 | **One adb Perfetto trace of a minute in the world**, `kit/tools/perfetto-pace.cfg` | Q1 and `gpu.not-yet-sent`, from the kernel's side: for each of the title's threads (the runner names them, e.g. `title-main`, `larp-list-1`, `dstorage 1`: MRD83), whether it was running, waiting for a core, blocked in I/O (and in which kernel function, so a swap read shows as such), or asleep on a lock. Also Samsung's CPU limits as they change, the GPU clock, direct-reclaim stalls, low-memory kills and temperatures. One run answers four of section 2's questions (Q1, Q2's paging, Q4's clock, Q10's cap) | On the Chromebook: `adb shell perfetto --txt -c - -o /data/misc/perfetto-traces/gta6-pace.pftrace < kit/tools/perfetto-pace.cfg`, then `adb pull` it; open it at ui.perfetto.dev | None to build. It writes to storage every 2.5 s with 34 MB of buffers, so it takes little RAM from the game. The trace holds every app's name: never commit it | `pace.perfetto-sched` | web [doc]: AOSP sepolicy `private/genfs_contexts` (main, read 18 Dec) labels `sched_switch`, `sched_waking`, `sched_blocked_reason`, `cpu_frequency`, `cpu_frequency_limits`, `gpu_frequency`, the `vmscan` direct-reclaim and kswapd events, `lowmemorykiller`, `oom` and `thermal` as usable on user builds; Perfetto's docs for the thread states. **Samsung's labels are unverified** (as in report 15, batch H): the first trace shows which events Perfetto could not enable |
| P3 | **Turnip's own GPU timeline (Mesa u_trace)** | What research 25 left unanswered. For each render pass: drawn tiled or straight to memory and why, LRZ on or off and why, draws, bins. For each compute dispatch: its size and GPU time. For each command buffer: its passes and dispatches. The LRZ reasons also bear on the device losses (research 25, section 5) | Environment: `MESA_GPU_TRACES=print_csv` and `MESA_GPU_TRACEFILE=<a writable folder>/utrace-%p.csv`; optionally `TU_GPU_TRACEPOINT=-blit`. Also `TU_DEBUG=perf` (with GameNative's own flags), which logs the driver's performance warnings | No build if the F7 Turnip builds kept u_trace, which Mesa builds by default. A timestamp pair per render pass and dispatch; per-draw tracepoints are off by default | `pace.utrace` (driver, a lead: the F7mem tree is checked first) | web [doc]: Mesa `docs/u_trace.rst`, `src/freedreno/vulkan/tu_tracepoints.py` (main `180d224`, 17 Dec). `%p` and the per-context file are recent: the driver session checks the Banners r2 tree has them |
| P4 | **Wait and fault counters per thread, in the run log** | Q1 on every run, with no adb: for the title's threads, time waiting for a core (the 2nd number of `/proc/<tid>/schedstat`), major page faults (field 12 of `/proc/<tid>/stat`) and state (field 3). Always log the runner's submitting thread, even when it is not among the six busiest | Written 18 Dec as app patch 0113 (1.4.28): `F7_RUNLOG=1` as before; `F7_RUNLOG_WATCH` names the threads to follow (default `title-main`, `larp-list`, `larp-submit`). See `kit/gamenative/README.md`, 1.4.28 | An app build, after the driver session's review. Checked on a Linux container, not on the phone (PMD15) | `pace.thread-waits` (fps wrote it; driver reviews) | chain: patch 0076's code; patch 0113 |
| P5 | **FEX's live statistics** | Whether the 87 % of stall time that is "translation or locks" (MRD90) is FEX. Per thread: time translating x86 code, time in signals, self-modifying-code events, unaligned-access fix-ups, float fallbacks, code-cache misses and the time spent on its locks, disk-cache hits and misses | `FEX_PROFILESTATS=1`: FEX's ARM64EC module under Wine then keeps per-thread counters in shared memory through FEX's Unix library | **Most likely not as built** [lead]. FEX's Unix library makes the file with `shm_open`, which Android's C library lacks; GameNative's bundled FEX archive ships no Unix library, though GameNative's Proton lists "stats shm" and a loader for one (read 18 Dec: chain-inbox PMD10, PMD11). Cheapest check: one run with the switch, then list `$PREFIX/lib/wine/*fex*`. If absent, the route is a FEX patch that writes the counters to a file the run log reads | `pace.fex-stats` (fps reads FEX's Unix side first) | web [doc]: FEX `FEXCore/include/FEXCore/Utils/SHMStats.h`, `Source/Windows/ARM64EC/Module.cpp` lines 803–808 (main `9e48af4`, 16 Dec) |
| P6 | **The present-side switches, for later** | Holding a steady rate once frames are short | `VKD3D_FRAME_RATE=N` (vkd3d-proton's own limiter on Direct3D 12 presents) and `VKD3D_SWAPCHAIN_PRESENT_MODE` (`FIFO`, `MAILBOX`, …) | None to build. **Not now:** below about 10 fps a cap only adds waiting. Which limiter acts under Gamescope (this one or the app's frame cap, chain C14.5) is unchecked | `pace.frame-cap` (rule) | web [doc]: vkd3d-proton README (master, 18 Dec) |
| P7 | **A profiled VKD3D-Proton build** | Whether vkd3d-proton's own command recording and submission take part of the CPU gap | Build with `-Denable_profiling=true`, then set `VKD3D_PROFILE_PATH`; read the output with its `programs/vkd3d-profile.py` | A VKD3D build. Ranked after P2, P4 and P5 | `pace.vkd3d-profile` (driver) | web [doc]: vkd3d-proton README |
| P8 | **simpleperf over adb** | Which code (FEX, Wine, Turnip, the kernel) the title's threads spend their CPU time in | `<profileable android:shell="true"/>` in the F7 APK's manifest, then the phone's own simpleperf | An app build. Whether simpleperf reaches Wine's processes, which the app starts as programs, is unverified [lead] | `pace.simpleperf` (driver) | web [doc]: AOSP simpleperf `android_application_profiling.md` |
| P9 | **Each queue submit against the GPU's start, on one timeline** | The runner's open question (`gpu.not-yet-sent`): when the GPU sits idle, was a submit sent and waiting, or not sent at all? Also how long each submit waits in the kernel's queue | Two routes, both Turnip builds. (a) Turnip patch 0005 already gives every kernel submit a KGSL profiling slot, in which the kernel writes the GPU tick when the submit was queued, started and finished; today it logs them only around a slow wait. A summary every 5 s would show the time from send to start, the GPU's run time, and the GPU's idle time between submits. (b) A Turnip built with Mesa's `perfetto` option (off by default) and run with `MESA_GPU_TRACES=perfetto` registers `gpu.renderstages`: each `vkQueueSubmit` on the CPU timeline beside each render pass and dispatch on the GPU, in the same adb trace as P2's thread states | A Turnip build either way; (b) also adds the Perfetto client library to the driver. Android lets any app feed the system trace | `pace.submit-timeline` (driver: route a a lead, on the next Turnip build needed anyway; route b declined for now) | chain: Turnip patch 0005 (`kit/turnip/README.md`). web [doc]: Mesa `src/freedreno/vulkan/tu_perfetto.cc` and `meson.options` (main `180d224`); AOSP sepolicy `private/app.te`, `perfetto_producer(appdomain)` (main, read 18 Dec) |

**Closed or already planned (do not add again):**

- **Hardware counters through Turnip** (`TU_DEBUG=perfc`) are closed: Turnip's KGSL back end sets `is_perf_cntr_selectable = false`, and any chip past gen 7 is left out too (Mesa main, `tu_knl_kgsl.cc`, `tu_device.cc`) [doc].
- **Perfetto's `mm_event`** (per-process fault histograms) is closed: Pixel kernels only (Perfetto docs) [doc].
- **FrameTimeline's per-frame jank** does not fit, as games draw on SurfaceViews (report 15, batch H).
- **SurfaceFlinger's timestats** is already planned as the second frame source (FPS report 07, gap 8; report 15, batch H, rank 2, with its caveat that each pull clears it).

**In order:**

1. P1 on every run from now on (it rides on the generators run, the driver's run 3).
2. P3 and P9, as the 23:42 run put the wall on the GPU (Q1's update): the driver session checks the F7mem tree first.
3. P2 once, in a run of its own (the driver's run 6, `gpu.run-perfetto`), during a minute in the world of a cool start.
4. P4: patch 0113 (1.4.28) is written, checked at the desk and approved by the driver session; it rides on the next GameNative F7 build needed for another reason.
5. P5's file listing, on a run that already needs the owner's hands; then a FEX patch if the file is missing.
6. P7 and P8 only if P2, P4 and P5 leave the gap unexplained.
7. P6 when frames are short.

None of these changes the picture. The trace and the u_trace file cost a little CPU, so judge frame rate on the runs without them.

The facts behind this section are staged for the chain in [chain-inbox/2026-12-18-pace-monitors](../../chain-inbox/2026-12-18-pace-monitors/README.md) (PMD1–PMD9, PML1–PML4, PMO1–PMO4). The items are on the sessions' board under the `pace` topic (`python3 kit/f7.py coord show --topic pace`).
