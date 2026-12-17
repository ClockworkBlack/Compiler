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
