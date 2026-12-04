# Audit 04: Ocarina's picture and the 30 fps floor (links 6, 7)

**Result.** 66 of the 72 data lines in links 6 and 7 match their sources. 3 drift slightly (D6.10, D6.20, D7.2), none is wrong or unsupported, and 3 rest on sources that are not in this clone (D6.24, D6.29, D7.39). 14 of the 56 logic and conclusion lines have a problem; every sum I worked again is right. The two serious faults are in the measuring rules, not the data:

- the flicker A/B judges its arms by a "lost" counter that, by patch 0007's own code, cannot show the zero hold working (finding 1);
- the kit's floor test sets aside every frame over 1 s, so a run with freezes during play can pass (finding 2).

"30 in light scenes" (C7.1) rests on the GPU margin of another device with the same chip. It leaves out this phone's own evidence for and against it, which includes Samsung's 2.0 GHz CPU ceiling (finding 3).

## Findings, most important first

### 1. The A/B's "lost" rule cannot show the hold working, and cannot see an object that stays gone (high)

- **Where:**
  - D6.19, D6.20, L6.8 and B6.1 (`chain/06-ocarina-picture-and-build.md`:33, :34, :60, :88);
  - `banana/README.md`:102;
  - the build 3 analysis, `banana/research/2026-12-02-build3/README.md`:678, :702, :733.
- **What the rule is.** Keep cave walls goes off only if, at the second spot, walls off plus one slider keep the roots and canopy whole "with 'lost' counts within 10 % of walls on" (D6.19). The next build counts as proven by "'lost ... a frame' near 0" (B6.1).
- **Why the hold cannot meet it.** Patch 0007 counts "lost" on the true occlusion count, before the hold acts. The hold changes only the value the game reads:
  - `if (!g_oq_acc && !h->zrun) atomic_fetch_add_explicit(&g_oqs_lost, ...)` comes first (`banana/patches/0007-*.patch`:114);
  - `out = 1; ... g_oqs_held` comes after it (:122);
  - the header says the same: "an address never counted above 0 is never held, and the true count goes on" (:26–27).

  So a hold that stops every flash leaves "lost" exactly where it was.
- **Why it cannot see a hole.** "Lost" counts only the start of a run of zeros. An object that stays gone adds 1, however long it is gone. Walls off lost the Death Mountain Trail arch in 476 of 540 frames on an Odin 3 [8E] (D6.15), and those are mostly long runs.
- **The analysis already has the right test for the hold:** "'zeros written 1' under about 10 % of the zero reports and draws a frame up by less than 5 %" (README:704). The chain copied the general gate (:702) and left that line out (D6.20).
- **Fix:**
  - Judge the hold arm by the recording plus "zeros written 1" against the zero reports.
  - Keep "lost within 10 %" for the resend, LRZ and split arms only, whose changes reach the true count.
  - At the second spot, judge "whole" by the recording (frames with the object missing, objects/04 §6 method 2), with the 300-frame line's share of reports that read 0 as the log-side check.
  - In B6.1, if Hold 2 is adopted, prove it with "zeros written 1" and a clean 10-minute recording.
  - Make the same changes in `banana/README.md`:102 and the analysis.

### 2. The floor test never judges a frame over 1 s, so a run with freezes during play can pass (high)

- **Where:** `kit/f7kit/stats.py`:114–116; D7.14, L7.11, C7.6 (`chain/07-thirty-fps-floor.md`:28, :69, :97).
- **What the code does:** lines 114–116 read `if x > GAP_MS:`, `gaps += 1`, `continue`. Every interval over 1,000 ms leaves the statistics, and `gaps_over_1s` is printed but decides nothing. So:
  - a 990 ms hitch fails "strict" (no frame over 100 ms), while a 5 s freeze passes;
  - `late_time_pct` leaves the freeze's time out.
- **The method and the kit disagree.** FPS 07 sets aside "gaps over 1 s (loads, pauses)" (`research/fps/07-proving-a-30-fps-floor.md`:24), but still wants "no frame over 100 ms outside loads" (:29). The kit cannot tell a load from a freeze, so it treats every long interval as a load.
- **Why it matters for Ocarina:**
  - objects/01 says "the picture freezes for seconds when new foliage, houses or other mesh-drawn scenery first appears" (`research/objects/01-symptoms-causes-fixes.md`:150), with a "high" likelihood on the Fold 7 (:148).
  - With upstream's fixes, the worst frame after a scene opened was still 4.6 s on an Odin 3 [8E] (D6.22).
  - Memory pressure gave frames of 0.6–1.7 s on a POCO F7 Ultra [8E] (FPS 07 §7).
  - The owner's log3 (`research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log`), line 1246, logged 0.5 fps over 8.8 s with 2,751 draws a frame [F7, thermal status 4].
  - The prewarm has never finished on the phone (D6.10), so a floor run on a cache that is only partly warm can hit such stalls.
- **Also:** any minute with at least 1 frame counts toward the 20 judged minutes (`judged_min = len(buckets)`). With no minimum frame count, a mostly paused minute is judged on a handful of frames.
- **Fix:**
  - List each gap, with its time and length, in the summary.
  - For any gap after minute 1 that the app's log does not show as a load or a pause: fail "strict" and void the run.
  - Count a minute only if it holds about 1,500 frames or more.
  - Add all three to L7.11's list, C7.6's status and O9.6.
- **Resolved in part, 4 Dec 2026.** The owner decided that a freeze fails the floor. `stats.floor_test` now fails any interval over 1 s after minute 1, strict and practical alike (a fail, not a void), and its first reason gives the count, the longest and its minute. A load or a pause looks the same in the frame data, so a route keeps both out of minutes 2 on. Still open from this finding: a list of every gap, and a minimum frame count for a judged minute.

### 3. "30 in light scenes" leaves out the phone's own evidence on both sides (medium)

- **Where:** L7.1 (`chain/07`:59), C7.1 (:92), L6.4 (`chain/06`:56).
- **What the chain claims.** L7.1 says light scenes "held 30 on a fan-cooled same-chip handheld with 1.4–3.3 ms to spare". C7.1's status then scales the 2 Dec session by GPU clock alone.
- **The spare is GPU time only.** Under a 30 cap, the same Odin 3 spot measured 31.9 ms of GPU and a frame median of 34.148 ms [8E] (`research/fps/03-ocarina-of-time-in-banana-native.md`:78). Report 12's re-check reads: "at the 30 cap the frame p50 was 34.148 ms, over the 33.3 ms period; other Odin 3 runs at 1,050 MHz gave 24-26 fps" (`research/12-fold7-heat-fix/evidence/L5-the-runner-projects-own-guidance-and-device-reports.md`:40). L7.7, in the same link, uses the 34.1 ms.
- **Left out, in favour of the claim:** the phone's own figure. The official app's light scenes ran at a median of 29.7 fps at status 1–2 [F7] (D5.4).
- **Left out, against the claim: the CPU side.**
  - Samsung holds the app at 1,996 / 1,958 MHz even at status 0 [F7] (D5.42).
  - L5.25 already says that at that ceiling "the CPU side of the 3D scene also points to about 20 fps on a cool phone" (`chain/05-heat.md`:99).
  - The build 3 CPU dossier found the F7 build's light windows at status 3 "limited by the replay chain. Recording is 55-88 ms ... while the GPU needs only 35-54 ms" [F7]. It puts 30 "within reach of 30 fps after the drain and split cuts, provided the CPU caps stay at or above about 1.5-2 GHz" (`dossiers.json`, the `cpu` summary and finding C14).
  - The analysis's "Holding 30 needs near-full CPU clocks, which means a cool phone" (README:205) predates D5.42: on this phone a cool start does not give near-full CPU clocks.
- **L6.4 has the same gap:** "the full picture fits them on a cool phone".
- **Fix:**
  - Name D5.4, D5.42 and L5.25 among the grounds of L7.1 and C7.1.
  - Replace "1.4–3.3 ms to spare" with "a GPU margin of 1.4 ms at the 30 cap, with the frame median over the period".
  - Call 30 in light scenes "at the edge, limited by the CPU as well as the GPU".
  - In O9.2 (link 9), allow light views at 24–29 fps with the GPU below its cap [inferred], and read the replay and encoder milliseconds in the pace lines to see which side limits.

### 4. Patch 0006's back-out threshold cannot be reached by the arenas themselves (medium)

- **Where:** D6.31 (`chain/06`:45); analysis README:400.
- **What the rule is.** The larger arenas come out if the `[vk] image cache limit` lines "sit more than about 300 MiB below log3's at comparable points".
- **Why it cannot work:**
  - The arenas add at most 288 MiB: "Costs 96 MiB more at the start, up to 288 MiB more after the first big ask" (`banana/README.md`:20). On their own, they cannot lower the limit by 300 MiB.
  - The limit is images + MemAvailable − 512 MiB, and log3's limits alone ranged from 1,794 to 4,008 MiB within one session [F7] (D6.31). Anything that lowers it by 300 MiB is therefore something else.
  - So this trigger can fire only for the wrong reason, and never for the right one.
- **Fix:**
  - Compare at the same spot against restart arm R2, which runs upstream's arena sizes (README:964: `DM_VK_MESH_EMU_START_MB=16`, `DM_VK_MESH_EMU_SHARE_MB=0`).
  - Use the 300-frame line's "arenas N MiB in all" (`banana/patches/0006-*.patch`:119) and the count of "unused for 9+ frames" prunes per minute.
  - Keep "out of arena room after the first minute" as the second trigger.

### 5. The kit's A/B and repeat runs can start warm without saying so (medium)

- **Where:** L7.19 (`chain/07`:77), C7.8 (:99), L7.28 (:86); `kit/f7kit/cli.py`:314–332.
- **What the code does.** `f7 ab` and `f7 repeat` wait only until the skin or the battery reads 34 °C (`t = th.get("skin_max") or bat.get("temp_c")`). After 15 minutes they go on anyway: "still at ... after 15 min: starting anyway (runs will not be equal)".
- **What is missing.** They skip everything `heat check` checks (`kit/f7kit/heat.py`:1–5): thermal status, headroom 0.70, the GPU cap at its top, Samsung's CPU ceiling, charging. The floor test does not void a warm start either (D7.14).
- **The chain records the wait but draws no conclusion.** D7.36 records it, but L7.19, C7.8 and L7.28 ask for alternated runs "from a cool start" without saying that the tool does not make sure of one.
- **Fix:**
  - In the chain (L7.19, L7.28): run `f7 heat check` before every arm and start each arm by hand, until the kit stops instead of starting anyway.
  - In the kit: judge `_cool_down` with `heat.judge`, and refuse to start when the wait runs out.

### 6. The flicker A/B does not say what "clean" means, and its arms may be too short to tell (medium)

- **Where:** D6.19, C6.3, O9.3; `banana/README.md`:81–103.
- **"Clean recording" has no count behind it.**
  - If the fences flash about once a minute, a 45–60 s arm shows no flash by chance 37–47 % of the time [inferred, Poisson].
  - A zero means something only when the baseline gives at least 3 expected flashes per arm (e^−3 ≈ 5 %).
  - D6.19 starts and ends session 1 with a baseline, which can give that rate, but no line uses it.
- **The owner's steps differ from the plan.** O9.3 sends the owner to `banana/README.md`, whose steps differ from D6.19: session 1 there has no closing baseline, no "every report" split and no "every draw" resend (:86–91).
- **The recorder is an unknown.** It must record at least the game's frame rate to catch one-frame events, and "Samsung's recorder's rate and overhead are undocumented" (`research/objects/04-test-and-diagnosis.md`:117).
- **Nothing in the kit reads the logs.** No kit tool reads the `occlusion flips`, `[adv]` slider, arena or image-cache lines (nothing under `kit/f7kit/`), so every count is read by hand.
- **Fix:**
  - Define a flash, and count flashes with objects/04 §6's methods 2 or 4.
  - Size each arm from the baseline rate.
  - Add the closing baseline to `banana/README.md`.
  - Note the recorder's frame rate once.
  - Add a small reader for the flips and slider lines.

### 7. A documented cause of the same sky-coloured flash is in no line and no arm (medium)

- **Where:** L6.7 (`chain/06`:59), D6.16, D6.28.
- **What L6.7 misses.** L6.7 explains the golden flashes as "a colour draw lost over an intact depth pass". A colour draw made with the wrong matrix gives the same picture: under #661's fault "one object in Kokiri Forest used another object's matrix block, failed its exact depth test and showed the sky" (`research/objects/02-gold-flash.md`:67).
- **An unfixed path to that exists in Banana Native.** Report 02's section 4.6 names it: "The game rewrites per-object matrices and tints soon after submitting a frame. Banana binds uniform buffers in place in the phone's shared memory" (objects/02:90). Objects/05 item 4 gives what other runners saw: "Objects drawn for a frame with another object's matrix or tint" (`research/objects/05-upstream-work.md`:39).
- **Nothing in the plan covers it.**
  - D6.16 counts only report 02's twelve ranked causes.
  - Neither link 6, the analysis nor the dossiers mention it. "Per-object" has no hit in the first two, and its one hit in the dossiers is about query segments.
  - No slider or restart arm tests it.
- **Fix:**
  - Add a data line for report 02 §4.6: per-object constants read late, and a texture filled after the submit that samples it (:91).
  - Widen L6.7 to "lost, or drawn with the wrong constants".
  - Name it in D6.28's "nothing clean" branch.

### 8. `f7 bench` records the same frames again and again while the game layer is idle (medium)

- **Where:** `kit/f7kit/bench.py`:273, :281, :293, :306. Every floor verdict depends on it (C7.6).
- **What happens:**
  1. After 10 polls with no new frame, the loop looks for the layer again and sets `last_ts = None`.
  2. The next poll then takes every timestamp in SurfaceFlinger's 128-frame history as new, and appends up to 127 intervals that are already recorded.
  3. That resets `idle_polls`, so while the pause lasts the same intervals are added again about every 11 s.
- **The effect.** A 60 s pause adds about 600 repeated intervals to one minute [inferred], enough to move that minute's late share. `summarise_dir` removes no duplicates, and no test covers this path.
- **Fix:** keep `last_ts` when the layer found again is the same one, or drop every timestamp at or before the last one recorded; add a test.

### 9. The line where a late frame shows late is 33.3 ms, not 35.0 ms (low)

- **Where:** L7.7 (`chain/07`:65); the wording of D7.33.
- **What L7.7 says.** The cost of frame generation would take the Kokiri frame "past the 35.0 ms line where a frame is late and shows late".
- **What is right.** 35.0 ms is the frame step's own "late" mark (1.7 ms past the hold), which at a 30 cap no longer changes the hold. The panel's line is the slot: "at a 30 cap a frame that misses its 33.3 ms slot is shown at the panel's next refresh" (`research/fps/05-frame-pacing-frame-generation-upscaling.md`:250). The conclusion stands, and more firmly.
- **Fix:** write "past the 33.3 ms slot". In D7.33, keep the frame step's "late" and the display slot apart.

### 10. GPU busy is used as frame time (low)

- **Where:** L6.4 (`chain/06`:56), L7.16 (`chain/07`:74).
- **What the lines do.** L6.4's "7–9 ms of a 33.3 ms frame spare" and L7.16's "above about 630 MHz (19.9 ms × 1,050 / 33.3)" both use GPU busy time.
- **What the source adds.** FPS 03:186: "These are lower bounds, because the frame ran 2.2–3.5 ms above GPU busy time on the Odin 3" [8E].
- **With that overhead:**
  - the trimmed frame needs about 670–700 MHz (19.9 × 1,050 / 31.1 to / 29.8) [inferred];
  - the light spots' spare falls to about 4–7 ms.

  Neither conclusion changes direction.
- **Fix:** carry "lower bound" and the overhead into both lines.

### 11. The 43 fps stop rule is the pessimistic end of a guess (low)

- **Where:** L7.15 (`chain/07`:73), C7.7 (:98).
- **The source warns against this use.** The Xiaomi 17T Pro's 0.7–0.8 [other] compares a benchmark with a route: "The scenes differ, so this is a rough ratio, not a decay curve" (`research/fps/04-gta-v-in-gamenative.md`:96). FPS 04:98 calls the expectation "a guess to test, not a finding".
- **What C7.7 does with it.** It turns the guess's pessimistic end (30 / 0.7) into a hard stop.
- **Fix:** from about 37 to 43 fps cold, run the floor test anyway, since it is the test that decides; stop only below 37.

### 12. B6.1's ±3 % proof is tighter than the kit's own repeatability (low)

- **Where:** B6.1 (`chain/06`:88); analysis README:734, "Fps and GPU busy × MHz within ±3 % of the matching A/B arm".
- **Why it is too tight.**
  - The arm and the proof run come from different sessions.
  - `f7 repeat` itself passes repeats within 5 % (D7.30).
  - Identical runs on an AYN Thor differed by up to 10 % [other] (L7.19).

  So a correct build can fail ±3 % on fps through noise alone.
- **Fix:**
  - Judge on GPU busy × MHz at the still camera.
  - For fps, take the tolerance from the spread between the A/B session's two baselines.

### 13. Stale text in the sources of links 6 and 7 (low)

- `research/fps/README.md`:10 says "The game shows 60, 30 or 20 fps and nothing between" and has no correction mark. D7.33 and D7.34 show that a 30 cap falls unevenly, anywhere from 20 to 29.
- `research/fps/README.md`:12 says whether Samsung holds the app's CPU near 2.0 GHz "is open". D5.42 has since read it on this phone.
- `banana/patches/0002-*.patch`:27 still says Keep cave walls costs "about 1 ms of GPU time at the 30 cap and about 1 fps uncapped in the field". Patch 0013 corrected the option row to "2-4 fps ... and up to 40 ms of CPU a frame on a hot phone", but not this comment.
- `research/fps/07-proving-a-30-fps-floor.md`:96 (row 10) says `kit/README.md` "still lists Ocarina's A/B tests without `cave-walls`", but `kit/README.md`:75 lists it now. The row's other leftover stands: `kit/manifests/oot-switch2.json`:110 still calls the "6 of 6 runs" figure "a Swap2-Native measurement".

## Every data line

| ID | Verdict | Note |
|---|---|---|
| D6.1 | Match | The owner's words, as the analysis and the manifest's 1 Dec results give them |
| D6.2 | Match | log3 line 155 (no mesh shaders); 1, 5 and 4 overflows and asks of 21.0–46.7 MiB, as in patch 0006's header |
| D6.3 | Match | Replaced; the reason given (running totals) is right |
| D6.4 | Match | Driver in log3 lines 149–153; every published cadence is on `0x80320048` |
| D6.5 | Match | |
| D6.6 | Match | |
| D6.7 | Match | Replaced by D6.12 |
| D6.8 | Match | The dossier's own check: "No clock is stated for the cave tables". The analysis's table (README:204) adds "1,050 MHz" anyway; the line is the more careful one |
| D6.9 | Match | |
| D6.10 | Minor drift | Says "device not named", but the cited evidence row reads "Android general for the timings (measured on Adreno 840)" (`research/12-fold7-heat-fix/evidence/L5-the-runner-projects-own-guidance-and-device-reports.md`:14). Label the 30–60 / 150–500 ms [other] (Adreno 840), or say the attribution is unchecked. The phone's figures match log3 |
| D6.11 | Match | Running totals, as the dossier's corrected check reads them |
| D6.12 | Match | |
| D6.13 | Match | |
| D6.14 | Match | log3 line 1423: 500.6 of 818.1 |
| D6.15 | Match | |
| D6.16 | Match | Report 02's twelve ranks; its §4.6 is not carried (finding 7) |
| D6.17 | Match | |
| D6.18 | Match | Patch 0012 |
| D6.19 | Match | True to the analysis; the rule it copies is finding 1, and the owner's README steps differ (finding 6) |
| D6.20 | Minor drift | Gives "'lost' near 0" as every arm's gate (README:702) but leaves out the hold's own test: "'zeros written 1' under about 10 % of the zero reports and draws a frame up by less than 5 %" (`banana/research/2026-12-02-build3/README.md`:704) |
| D6.21 | Match | Overflows left, 0, 1 and 1 (2 if in flight together), worked again on the asks; 192 MiB, then 384 |
| D6.22 | Match | As `banana/README.md` and patch 0003; the `vka_psogate.h` part is not in this clone |
| D6.23 | Match | Patch 0015's header; the line leaves out its 0.05 headroom hysteresis |
| D6.24 | Not checkable offline | Replaced; the run records are on GitHub |
| D6.25 | Match | The manifest's entry of 2 Dec |
| D6.26 | Match | Workflow paths, APK name and history match (no build input changed since build 4); run numbers and logs are on GitHub |
| D6.27 | Match | `picks.tsv`, patch 0008's header |
| D6.28 | Match | |
| D6.29 | Not checkable offline | `SidePanel.java` is not in this clone |
| D6.30 | Match | |
| D6.31 | Match | The plan is quoted right (README:398–400); the rule itself is finding 4 |
| D6.32 | Match | |
| D6.33 | Match | Estimates, labelled as such |
| D7.1 | Match | Partly replaced, marked |
| D7.2 | Minor drift | Joins two conditions. 30.2 fps and 30.0 ms were at the 60 cap; at the 30 cap the spot measured 31.9 ms of GPU and a 34.148 ms frame median (`research/fps/03-ocarina-of-time-in-banana-native.md`:78). "1.4–3.3 ms to spare" is GPU time; the research's own check says "the headroom at that spot is nearer 1.4 ms than 3.3 ms" (`research/fps/notes/verification/ocarina-banana-state.verify.md`:44) |
| D7.3 | Match | |
| D7.4 | Match | |
| D7.5 | Match | |
| D7.6 | Match | |
| D7.7 | Match | Its GitHub parts (a discussion, a tag) are not checkable here |
| D7.8 | Match | |
| D7.9 | Match | `stats.verdict()` |
| D7.10 | Match | |
| D7.11 | Match | |
| D7.12 | Match | |
| D7.13 | Match | |
| D7.14 | Match | `floor_test` as described; it does not say that gaps never enter the verdict (finding 2) |
| D7.15 | Match | FPS 07:24–29 |
| D7.16 | Match | |
| D7.17 | Match | Partly replaced, marked |
| D7.18 | Match | Replaced |
| D7.19 | Match | Replaced |
| D7.20 | Match | |
| D7.21 | Match | |
| D7.22 | Match | |
| D7.23 | Match | |
| D7.24 | Match | Replaced |
| D7.25 | Match | Carries the caveat ("the scenes differ"); its use is finding 11 |
| D7.26 | Match | `doctor.py` merges the modes into one set |
| D7.27 | Match | |
| D7.28 | Match | |
| D7.29 | Match | |
| D7.30 | Match | |
| D7.31 | Match | |
| D7.32 | Match | Through the repository's Enhanced fact check; GameNative's source is not in this clone |
| D7.33 | Match | Through FPS 05:246–250, which gives each file and line; the patched source itself is not in this clone |
| D7.34 | Match | log3 lines 58, 101, 347; 26 pace lines, all "interval 2 100 %", and no `frame step: hold` line |
| D7.35 | Match | |
| D7.36 | Match | `cli.py`:314–332 |
| D7.37 | Match | |
| D7.38 | Match | |
| D7.39 | Not checkable offline | The proton-wine source at `63a44331fa` is not in this clone |

Every data line carries a label, and each label fits, apart from D6.10.

## Logic and conclusions

**Checked:** all 56 lines (link 6: 13 L and 6 C; link 7: 28 L and 9 C). For each replaced line, I checked that its replacement exists.

**Arithmetic worked again, all right:**

- L6.4: 7.1–9.4 ms;
- L7.2: 57.7, 66.1, 44.8, 76.9 and 38.5;
- L7.7: 35.85–36.6 ms;
- L7.15: 37.5–42.9 and 36.6–53.6;
- L7.16: 627 MHz;
- D6.21: the 0, 1 and 1 overflows, and 192 / 384 MiB.

**The 14 lines with a problem:**

| Line | Problem | Finding |
|---|---|---|
| L6.4 | GPU busy read as frame spare. It also moves an Odin 3's result to a phone whose CPU is held at 2.0 GHz | 3, 10 |
| L6.7 | Only "lost" draws explain the sky-coloured flash; a draw with the wrong constants gives the same picture | 7 |
| L6.8 | "The 5-second flips line counts what the recording shows" is not true for the hold arm | 1 |
| L7.1 | "Held 30 ... 1.4–3.3 ms to spare": GPU time only, with the frame median under the 30 cap over the period, and no CPU side | 3 |
| C7.1 | Its status scales by GPU clock alone; D5.4, D5.42 and L5.25 are not among its grounds | 3 |
| L7.7 | Puts the display line at 35.0 ms | 9 |
| L7.11 | Its list of what the kit misses lacks freezes over 1 s and repeated frames | 2, 8 |
| C7.6 | The same | 2, 8 |
| L7.15 | Builds a stop rule from the pessimistic end of a guess | 11 |
| C7.7 | The same | 11 |
| L7.16 | GPU busy read as frame time; 630 MHz is a lower bound | 10 |
| L7.19 | Asks for "a cool start" for A/B arms that the kit starts after 15 minutes regardless | 5 |
| C7.8 | The same, for the two-run proof through `f7 repeat` | 5 |
| L7.28 | The same, for the cap A/B | 5 |

**Status words:** no conclusion claims more than "open", "unproven" or "holds". The one overstatement in the logic is L7.1's "held 30".

## Preparedness: settings, builds, open items

- **S6.1 (the four test sliders):** ready.
  - The path comes from the panel's code (D6.29), not from the phone, and the line says so.
  - "Set each back to Auto" is there.
  - How its arms are judged is findings 1 and 6.
- **S7.1 (wireless debugging):** ready. The menu path is Android's own. Its warning stands: a cable on a full battery still passes, so unplug by hand.
- **B6.1 (the build after the A/B):** specified, and tied to O9.3.
  - Its proof needs findings 1 and 12 fixed first.
  - Its PR #620 branch rests on the back-out rule of finding 4.
- **B7.1 (the log digest):** an idea; nothing is written yet. That is fine for an idea.
- **O7.1 (Samsung's CPU ceiling for GameNative):** complete and ready.
  - The method: separate `scaling_max_freq` reads beside `f7 bench`, which logs only the current clocks.
  - A prediction, with its reason.
  - What it decides.
- **O9.2 (link 9; it decides C7.1):**
  - Its prediction covers only the GPU side in light scenes (finding 3).
  - Its method, `heat log --table`, reads the 5-second pace lines, which "give the hold, not late frames" (L7.11). So run A cannot give C7.1 a late-frame verdict.
  - Running `f7 bench --target 30 --minutes 21` over wireless debugging during the light-scene part would give one.
- **O9.3 (link 9; it decides C6.3 and C6.5):**
  - Its prediction has good reasons: the arch gone "in 476 of 540 frames", and false zeros in 60–95 % of frames [8E].
  - Its method points to `banana/README.md`, whose steps differ from D6.19 and which carries the "lost" rule (findings 1, 6).
  - No kit tool captures its log lines.
- **O9.6 (the kit's floor-test gaps):** add the gaps of findings 2 and 8.
- **Size:** `chain/07-thirty-fps-floor.md` is 57,335 bytes, 9 under its 57,344-byte budget. Any fix here needs a trim or a continuation.

## Coverage: what the sources hold that the chain lacks

- **research/objects/01:**
  - §2.6, freezes on a cold cache (Fold 7: high), is in neither link (finding 2).
  - §3.10's candidates from other runners (finding 7).
- **research/objects/04:** the §6 counting methods and the recorder warning (:117) are not in link 6 (finding 6).
- **research/objects/05:**
  - Item 4 (finding 7).
  - Item 14: the compute mesh path skips indirect-count multi-draws, and "if Ocarina issues them, scenery is missing on Qualcomm" (:50). No line names this cause of missing scenery; `DM_VK_MESH_LOG=1` plus a code check would settle it.
  - Item 13: cube faces in the wrong layers, giving a black Kokiri pond and wrong reflections (:49).
  - Items 10, 10b and 11, the cures for pop-in and freezes: build the depth-equal colour pipelines at once; an Ocarina compute prewarm seed; build the mesh compute forms off the frame path. D6.30 states NX2navi's rule as a fact, but no build line takes any of them up. Since log3 skipped no draws (L6.2), item 11, which addresses freezes, now matters most.
- **research/fps/01-action-plan.md:**
  - §4, "When the floor breaks" (:221–233), for example "Ocarina starts at 20 after a menu on a cool phone": link 18 carries this (S18.7, L18.8), and link 5 carries FPS 07 §7's version (D5.54).
  - Link 7's floor reading (L7.11) points to neither.
- **research/fps/README.md:** two stale lines (finding 13); nothing else is missing.
- **notes/cross-pacing-measurement.md:**
  - Its floor definition is D7.15's, plus one outer guard: no minute with more than 25 % of frames over 34 ms (:81). On a 120 Hz panel the 10 %-per-minute rule already covers that; no change needed.
  - Its summary point 5 is in link 18.
- **notes/cross-memory-stability.md, item 7:**
  - It says "Memory pressure costs frames before it costs the session", up to 2,500 major faults a frame on a Galaxy S25 [8E] (:14). FPS 06:10 adds "Low memory shows first as stutter [8E]".
  - L7.8 covers kills only. Log3's MemAvailable was 909–1,537 MiB [F7] (analysis README:74), so late frames in a floor run may come from memory rather than heat.
  - The floor reader should check MemAvailable and the `[longframe]` lines (FPS 06:143).
- **notes/cross-framegen-upscaling.md:11:** an open pull request reports a pacing daemon on Android 16/17 phones that halved a 30 fps game to 15 with 2x frame generation [report]. It is not in the chain. It is one more reason for C7.5, and a trap if the owner plays with frame generation on.
- **Report 12's evidence L5-2 re-check (:40):**
  - Other Odin 3 runs at 1,050 MHz gave 24–26 fps [8E].
  - A Galaxy S25 player reported 9–17 fps in Kokiri (upstream issue #636) [8E].
  - Link 7 has neither; both bear on C7.1.

## Expert review

**Ratings, 1 to 5:**

- **Depth 4.** These lines trace mechanisms to code and confirm them with the phone's own log:
  - D7.33 with D7.34 (the frame step, then 26 pace lines with no change of hold);
  - D6.13, D6.14 and D6.30 (zero counts, and the sky showing through an exact depth test);
  - D6.21 (overflows worked again);
  - L7.6 (why a median hides a broken floor).

  Not 5: the CPU side of the floor (L5.25) never reaches C7.1, and the rules were not read against the counters that measure them (finding 1).
- **Accuracy 4.** 66 of the 72 data lines match, and none is wrong. The faults sit in rules and framing (findings 1, 3, 4, 9, 10), not in quoted figures.
- **Extensiveness 4.** Settings, builds, the kit and both games are covered. Missing: report 02 §4.6, objects/05 items 4, 13 and 14, freezes, and memory stutter.
- **Thoroughness 3.** The decision rules were not checked against the code that implements them (findings 1, 2, 4, 5, 8), nor against the arms' statistical power (finding 6).

**Frame pacing on Android.**

- The chain's model of a 30 cap is the standard behaviour of FIFO presentation with a requested present time: a late frame waits for the next refresh, so the rate falls unevenly under 30 instead of stepping to 20 (D7.33). The phone's log agrees (D7.34).
- A miss costs one refresh: 8.3 ms at 120 Hz, 33.3 ms at 30 Hz. So the panel's rate during a floor run (D18.27) matters as much as the GPU.

**Frame-time statistics.**

- Judging minutes 2–30 on the share of late frames is sound, and L7.6 explains why a median cannot do it.
- At about 1,800 frames a minute, the strict 1 % rule allows about 18 late frames, and chance moves that count by about ±4. "Strict" in every minute therefore needs a true late rate well under 1 %. Read a strict pass as "well under 1 %", not "under 1 %".
- The arms of the flicker A/B are rare-event counts, so their length must come from the baseline rate (finding 6).

**LOD and culling.**

- Reading an occlusion count two frames late is ordinary latency hiding (D6.13).
- Keeping an object drawn for a few frames after it was last seen is the usual remedy, the temporal coherence of hierarchical culling schemes. That makes Hold 2 a sound arm, and its cost is bounded by the depth test.
- Keeping occlusion counting on (D6.32) is right, because the game also derives lights and the sun from the counts (objects/01 §3.10).
- Fewer draws also cut the replay's CPU time, so Draw distance and Shadow range help on the CPU side that limits light views here (the CPU dossier's lever 4), not only on the GPU.

**Driver flicker.**

- That splitting the pass removes the zeros fits a fault in how per-tile counts are summed over long passes on a tiled GPU [inferred]. No source confirms that mechanism, and the chain is right to keep the cause open (L6.3).
- Stale low-resolution depth (the LRZ arm) and dynamic state lost between passes are the right other two Adreno-specific arms.

**Beyond what I can check:** everything after mid-2026. That covers:

- Banana Native v0.3.51–0.3.55 and its pull requests;
- the Switch 2 Ocarina and the runners compared with it;
- GameNative 1.4.x;
- One UI 9 and Android 17;
- the occlusion fault in Qualcomm's driver 512.800.39;
- Samsung's CPU ceiling.

I checked those against the repository's own sources only.

## Fix queue

| Where | Change | Evidence |
|---|---|---|
| D6.19, D6.20, L6.8, B6.1; `banana/README.md`:102; analysis :678, :702, :733 | Judge the hold by the recording plus "zeros written 1"; use "lost" only for the resend, LRZ and split arms; judge "whole" by the recording and the share of zero reports; prove a hold build without "lost near 0" | patch 0007:26–27, :114, :122; README:704 |
| `stats.py` `floor_test`; D7.14, L7.11, C7.6, O9.6 | List each gap; fail strict and void the run for an in-play gap over 1 s; a minute needs about 1,500 frames | `stats.py`:114–116; objects/01:150; D6.22; log3 line 1246 |
| L7.1, C7.1, L6.4; O9.2 | Name D5.4, D5.42 and L5.25; "GPU margin 1.4 ms, frame median over the period"; expect light views that may be CPU-limited | FPS 03:78; L5-2 re-check :40; `dossiers.json` `cpu`; `chain/05`:99 |
| D6.31; analysis :400 | Replace the 300 MiB trigger with a same-spot comparison against R2, on "arenas N MiB in all" and prune counts | `banana/README.md`:20; README:964; patch 0006:119 |
| L7.19, C7.8, L7.28; `cli.py` `_cool_down` | `heat check` before every arm; in the kit, use `heat.judge` and refuse to start | `cli.py`:320–330; `heat.py`:1–5 |
| D6.19, O9.3; `banana/README.md`:81–103 | Define a flash; arm length from the baseline rate (3 or more expected); a closing baseline; note the recorder's rate; a reader for the flips and slider lines | objects/04:108–117 |
| New data line in link 6; L6.7; D6.28 | Add report 02 §4.6's two candidates; widen L6.7; name them in the "nothing clean" branch | objects/02:67, :90–91; objects/05:39 |
| `bench.py` `_frames_loop` | Keep `last_ts` for the same layer; drop timestamps at or before the last one; add a test | `bench.py`:273–306 |
| L7.7, D7.33 | The 33.3 ms slot, not 35.0 ms | FPS 05:250 |
| L6.4, L7.16 | Add "lower bound": about 670–700 MHz and 4–7 ms | FPS 03:186 |
| L7.15, C7.7 | Run the floor test from 37 to 43 fps cold | FPS 04:96, :98 |
| B6.1; analysis :734 | Judge on GPU busy × MHz; take the fps tolerance from the session's two baselines | D7.30, L7.19 |
| `research/fps/README.md`:10, :12; patch 0002:27; FPS 07:96; `oot-switch2.json`:110 | Correct each, or mark it corrected | D7.33, D7.34, D5.42; patch 0013; `kit/README.md`:75 |
| `chain/07-thirty-fps-floor.md` | Trim, or open a continuation, before adding to it | 57,335 of 57,344 bytes |

## Outside my scope

- O9.2 (link 9): give the light-scene prediction a CPU side, and plan a late-frame verdict for C7.1 (finding 3; Preparedness).
- O9.3 (link 9): it sends the owner to `banana/README.md` steps that differ from D6.19 (finding 6).
- O9.6 (link 9): add the gaps over 1 s and the repeated frames (findings 2, 8).
- Link 18, S18.7 and L18.8: the start at 20 fps after a menu belongs in the floor run's failure reading, which link 7 does not point to.
- `banana/research/2026-12-02-build3/README.md`:204 puts 1,050 MHz on cave-table figures whose clock the dossier's own check calls "not stated".
- `banana/research/2026-12-02-build3/dossiers.json` names a third party's account in a citation of a pull-request comment. The repository's privacy rule may want it replaced.
