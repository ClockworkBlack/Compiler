# research/13-measurement-gaps, link 5: the fact-checks of the error-bars and CPU-heat notes, and the GPU-clock trace recipe

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link5-02.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| JAD14 | Order-of-magnitude estimate for GTA V at a 30 cap on the Fold 7, from an AYN Thor (Snapdragon 8 Gen 2) CPU profile at unrecorded clocks and the tuner's per-core watts: CPU 1.0–1.7 W near 2 GHz or 1.6–3.3 W with free clocks, GPU 0.3–1.4 W, base 0.9–1.2 W; 2.2–4.3 W in all (clamped) or 2.8–5.9 W (free); the CPU 28–59 % (clamped) or 38–73 % (free). The arithmetic was re-run by the fact-check. | [F7] | report | [research/13-measurement-gaps/notes/verification/gap-cpu-heat-budget.verify](../../../../../research/13-measurement-gaps/notes/verification/gap-cpu-heat-budget.verify.md), section 1 | link 7; beside D7.5 (the Thor's main-thread pacing): the CPU may be GTA V's largest heat share at a 30 cap |
| JAD15 | In the tuner's file for the standard 8 Elite (helloklf/scheduler master, `scene9/9.0/ep/sun/8GEN4`, read 5 Dec) the step 3,072,000 kHz is in both the CPU 0–5 and the CPU 6–7 lists, so a `cat` of every policy's `stats/time_in_state` (two tables printed one after the other with no heading) can be split only by order; reading each policy folder with its name printed avoids that. The Fold 7's own step lists are unread. | [inferred] | src | [research/13-measurement-gaps/notes/verification/gap-cpu-heat-budget.verify](../../../../../research/13-measurement-gaps/notes/verification/gap-cpu-heat-budget.verify.md), section 3 | link 10; for D10.18's two policies; JAO7 |
| JAD28 | Android 16's `PowerManager` (aosp-mirror/platform_frameworks_base, android16-release, `PowerManager.java` line 3095, read 5 Dec): for real-time headroom "it's always guaranteed that the device won't be throttled heavier than the unmet threshold's state", so a real-time 0.75 never comes with moderate; with several sensors on older devices the minimum threshold is taken. Since 1.0 is the severe threshold, a real-time headroom under 1.0 should not come with status 3. | [doc] | src | [research/13-measurement-gaps/notes/verification/gap-error-bars.verify](../../../../../research/13-measurement-gaps/notes/verification/gap-error-bars.verify.md), section 3 | link 5; bears on D5.6 (status 3 at headroom 0.97–1.03; JAL3) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| JAO2 | How strongly late frames follow each other: the run length of late frames and the autocorrelation at 1 s and 10 s, in GameNative and in Banana Native | Frame intervals from one long `f7 bench` run per app; count runs of consecutive late frames | The phone, adb | The real width of every per-minute late share and how strict the strict test is (JAD21) |
| JAO3 | The session-to-session scatter of a late share from identical cool starts | Five sessions of one unchanged set-up, each from a cool start | The phone, several days | Whether any A/B under one cap step can be claimed (JAL6, JAD23) |
