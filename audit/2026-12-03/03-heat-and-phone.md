# Audit 03: Heat and the phone as a platform (links 5, 10)

Audited on 3 December 2026. Nothing in the repository was changed except this file.

What I read:
- `chain/05-heat.md` and `chain/10-phone-platform.md`, line by line;
- each line's cited sources in the repository: reports 12 and 13 with their evidence files, FPS 02 and 07 with their notes, the Adreno 830 report, and STATE.md;
- the stored 23:30 log of 1 December (`research/12-fold7-heat-fix/logs/`) and the `results` in `kit/manifests/oot-switch2.json`;
- the kit code the lines describe: `heat.py`, `heatlog.py`, `doctor.py` and `bench.py`.

"log N" is a line of the stored 23:30 log. "results[n]" is the manifest's results list, counted from 0.

**Result.**
- I checked 111 data lines and 75 logic and conclusion lines, plus 15 settings, 13 builds and 10 open items.
- Of the data lines, 99 match their sources and 7 have minor drift. None is a mismatch or unsupported. 5 cite kernel mirrors or the NDK wiki, which I could not open offline; each agrees with the report that quotes it.
- Ratings out of 5: depth 4, accuracy 4, extensiveness 3, thoroughness 4.
- The most important finding: C5.13's "policy, not heat" is not shown. C5.13 says Samsung's 2.0 GHz CPU ceiling is a policy for the app, not heat. But the same CPU pair was logged at status 0, 3 and 4, and both status-0 readings were at about 39.5 °C skin. The chain's own L5.26 and evidence W3-1 say the caps follow skin temperature. Yet the kit's checks, run A's expectations and STATE's open item 8 already act on it.
- Next come two gaps:
  - the start check passes with a USB cable in;
  - screen brightness, which report 12 puts at 0.9–1.5 W, is in no chain line.

## Findings, most important first

1. **"Policy, not heat" is not shown (C5.13, L5.20, L5.25, L5.27).** Severity: high.
   - **Where:**
     - chain/05-heat.md:120, :94, :99 and :101;
     - research/STATE.md:21 and :98;
     - kit/f7kit/heat.py:216–217;
     - kit/f7kit/heatlog.py:442–445.
   - **Problem.**
     - C5.13 says Samsung holds the app's CPU at 1,996 / 1,958 MHz "even at thermal status 0 on this phone: policy, not heat", and its status is Holds.
     - Its grounds cannot tell a ceiling for the app from Samsung's own heat steps, which act before Android's light line.
   - **Evidence:**
     - The same pair was logged at status 4, headroom 1.04–1.05 (log 1444, 1464, 1518, 1574). The 23:20 session started at status 3 with "CPU caps 960-1958 MHz" (results[4]).
     - Both status-0 readings sat near headroom 0.8 (D5.16 "about 0.8"; D5.42 0.82). By L5.22's own arithmetic that is a skin of about 39.5 °C, warmer than the start mark 0.70 (about 36 °C). Neither was a cool start by C5.1.
     - L5.26 (:100): "The CPU caps follow the temperature, with some load, not the status".
     - W3-1 (evidence W3, line 7): "driven mainly by skin temperature with some load sensitivity ... A heat-independent per-app clamp is shown only on a Tab S8 Ultra".
     - A forum commenter quoted in W3 (line 149) says an S25 Ultra "throttles the CPU as soon as the temperature passes around 40 degrees" [8E].
     - D5.42: "No session record gives a CPU cap above 2,227 / 2,246 MHz". The brief 2,227 / 2,246 at status 0 shows that the cap moved within status 0.
   - **Why it matters:**
     - `f7 heat check` passes caps at the pair at status 0 with the note "not heat", even with no game running (heat.py:216). Yet FPS 07's own sign of a policy clamp is that the ceilings "reopen when the game closes" (fps/07:165).
     - L5.25 tells run A to expect no CPU gain from a cool start.
     - STATE:98 says a cooler "cannot lift" the ceiling.
   - **Fix:**
     - Chain and STATE:
       - Change C5.13 to "unknown: Samsung's ceiling for the app, or its own heat steps below Android's light line", with status Provisional until run A.
       - Reword L5.20, L5.25 and L5.27, STATE:21's bold lead and STATE:98 to match.
     - Kit:
       - With no game running, a cap at the pair is a FIX.
       - heatlog.py:444's "It is not heat" becomes "not proof of heat".
     - In run A, read:
       - the caps with the game closed and again 30 s after launch, at the same headroom;
       - `getprop sys.siop.level` (W3-6);
       - the Power saving and Performance profile states;
       - the game's Game Booster level (report 12/05:75).

2. **The start check passes with a USB cable in.** Severity: high.
   - **Where:** kit/f7kit/heat.py:254–256 and kit/README.md:96. D5.43 (:57) and L5.23 (:97) record this but draw no consequence.
   - **Problem.**
     - C5.1 (:108) says "Measure unplugged", and proof-plan rule 2 says "Unplugged, case off" (08-proof-plan.md:14).
     - `f7 heat check` only notes a USB port ("it charges slowly and adds a little heat") and passes.
     - The 2 Dec start was "plugged in by USB", and its record lists "the USB cable" among the heat sources (results[5]).
   - **Evidence:**
     - A computer's port supplies 2.5 W (USB 2.0) to 15 W (USB-C at 3 A) [doc: the USB specifications].
     - That charge heat lands in the chip's half (D5.35).
   - **Fix:**
     - For a measured run, any power source is a FIX; keep the note only for run G (charging).
     - Add a B line in link 5: B5.1 covers only the in-app notice.

3. **Screen, case, stand and room are in no start rule and no record.** Severity: high.
   - **Where:** D5.44 (:58), C5.1 (:108) and D5.43 (:57). No chain file contains the word "brightness".
   - **Evidence:**
     - Report 12's cooling file (06-cooling-and-charging.md:115) puts brightness at "about 0.9 to 1.5 W between 200 nits and the manual maximum".
     - FPS 02's power note (gap-power-budget.md:204):
       - "Maximum manual brightness costs about 0.5 W more ... about 10% of the budget";
       - "The inner screen costs 0.3 to 0.45 W more";
       - "each °C of room temperature ... is worth about 5%".
     - W10-6 gives +0.38 W for the inner screen [F7, reviewers' phones].
     - Checklist step 6 (02-start-cool-checklist.md:37) asks for these. So does proof-plan rule 6 (08-proof-plan.md:18: "room temperature, folded or open, stand or hand, brightness").
     - The 2 Dec start record (results[5]) has no brightness, room temperature, case or stand. The kit reads none of them.
     - Against a 3–4 W budget, 0.5–1.5 W of screen is 12–50 % of it.
   - **Fix:**
     - A D line for the screen and the room as heat terms.
     - S lines, recorded each run:
       - Adaptive brightness off, Extra brightness off, the slider near the middle, with its value written down;
       - case off;
       - the room temperature.
     - `f7 heat check` prints `settings get system screen_brightness` and `screen_brightness_mode`.

4. **Run A's "1 December settings" are not one set.** Severity: high, as it changes what the test measures.
   - **Where:** D5.31 (:45), which copies 08-proof-plan.md:60 ("The 1 December settings, cool start").
   - **Evidence:**
     - The 08:05 session ran "Draw distance 150 (Medium), Fog at the cut Light" (results[0], settings).
     - The 23:30 session logged "oot far: ... (draw distance 0)" (log 398); its settings line is at log 58.
   - **Fix:** name the exact settings in D5.31 and O9.2: log 58's line plus draw distance and fog. STATE already fixes build 4 with Automatic settings off.

5. **The floor's gain on a cool phone is missing.** Severity: medium.
   - **Where:** C5.2 (:109), whose status says "what the floor costs on a cool phone is still unmeasured".
   - **Evidence:**
     - W8-2 (evidence W8, line 8): the fixed floor "was slower on a warm Fold 8 (17.6-17.8 against 19.9 fps); on a cool Fold 8 it was faster (26-29.5 against 21)" [other: Galaxy Z Fold 8, a sibling runner].
     - 03-runner-cool-profile.md:33: "A trade, not a free win".
     - No chain line has it.
   - **Fix:**
     - Add it as a D line [other] and cite it in C5.2's status.
     - The decision stands: the floor in builds 3 and 4 takes the top clock above 32.3 ms (D18.46).

6. **L5.22's "nothing read so far disagrees" is wrong.** Severity: medium.
   - **Where:** chain/05-heat.md:96.
   - **Evidence:**
     - 01-log-analysis.md:153: "The readings do not fit one simple threshold table: status 3 was seen at headroom 0.97 while warming, and status 4 was still held at 1.04 while cooling".
     - W3-3 (W3, line 9): "Status appears to clear late".
     - On 2 Dec status 2 came at 122 s (D5.41). At that session's average rise (+0.026 a minute from 0.76), 122 s is about 0.81 [inferred]. That is under the S25 Ultra table's light line (0.83).
   - **Fix:**
     - L5.22 should say that only the severe line is shown to fit, and that a status holds as the phone cools or follows another sensor.
     - If the 0.81 is confirmed, it favours C5.3's 0.80 over build 4's step at 0.85.
     - `f7 heat log` should print the headroom at each status change.

7. **S5.2's "play open" rests on a resting model.** Severity: medium. The reason is wrong for play; the setting may stand, as untested.
   - **Where:** chain/05-heat.md:127.
   - **Problem.** Its reason, "open about twice the folded rate (half the excess gone in 4 minutes against 8)", is the cool-down model at rest (D5.34).
   - **Evidence for play:**
     - Report 12/07 says unfolding "probably does not double the budget ... 3 to 4 W unfolded against 3.3 W folded" (07-power-budget.md:22; W10-2).
     - The inner screen costs 0.3–0.45 W more (gap-power-budget.md:204).
   - **Fix:** split S5.2:
     - rest open and standing, which holds;
     - the play posture is left to run D and recorded each run.

8. **The power budget cites one estimate.** Severity: medium.
   - **Where:** D5.9 (:23) and L5.4 (:78).
   - **Evidence:**
     - FPS 02:12: "Plan on about 4 W ... (range 3–6 W) ... Report 12's estimate, 3–4 W, sits in the lower half of that range".
     - gap-power-budget.md:9: about 4.5 W open, 3.5 W folded.
     - D7.21: a reviewer's Fold 7 ran at about 4 W for 30 minutes [F7].
   - **Fix:**
     - Cite FPS 02 in D5.9.
     - In L5.4, 20 fps outdoors (3.6–5.6 W) is then inside the range, not at its edge.
     - No decision changes.

9. **"6 to 8.5 GB of swap at starts" leaves out a start.** Severity: medium.
   - **Where:** chain/10-phone-platform.md:16 and L10.13 (:97).
   - **Evidence:** at the 23:30 first frame, log 384 reads "swap in use 625 of 20480 MiB (zram)"; D5.11 repeats it.
   - **Fix:** "0.6 to 8.5 GB at the four logged starts, depending on what ran before".

10. **The runner could read the thresholds itself; no chain line has it.** Severity: medium.
    - **Evidence:** 04-build-changes.md:100 lists "The phone's headroom thresholds once at start (`AThermal_getThermalHeadroomThresholds`, Android 15 and later)".
    - **Fix:**
      - Add a B line (idea): one log line at each start. It would answer O9.1's light and moderate lines from the game's own log, without adb.
      - B5.2 stays as the backup.

11. **An update can install without the owner choosing to restart.** Severity: medium. This is an expert finding at medium confidence.
    - **Where:** S10.1 (:129) and L10.7 (:91).
    - **Problem.**
      - L10.7 guards only the owner's own restart.
      - One UI downloads updates over Wi-Fi by default, and D10.43 says Fold 7 updates install in the background into the other slot.
      - An automatic restart (Device care › Auto optimization › Restart when needed, if on) would then finish one [inferred].
    - **Fix:** add to S10.1:
      - Settings › Software update › Auto download over Wi-Fi off (check the label on the phone);
      - the auto-restart setting's state.

12. **D10.48 is stale.** Severity: low.
    - **Where:**
      - D10.48 (:71);
      - S10.9 (:137), "though D10.48 advises off";
      - the bullet at :174, "(D10.48 disagrees)".
    - **Evidence:** banana/README.md:54 now says "Corrected 3 Dec 2026 ...: leave RAM Plus at its default".
    - **Fix:** mark D10.48 as replaced and drop both clauses.

13. **O10.2's first read cannot answer it.** Severity: low.
    - **Where:** STATE.md:22 names only `/proc/swaps`; O10.2 (:160) adds `backing_dev`.
    - **Problem.**
      - `/proc/swaps` lists zram0 whether or not write-back is set.
      - `backing_dev` shows whether write-back is set up, and `bd_stat` whether pages were written.
      - SELinux may refuse either file to the shell.
    - **Fix:** name `backing_dev` and `bd_stat` in STATE:22 and O10.2, with "refused" as a possible result.

14. **Wording.** Severity: low.
    - D5.5: the windows were chosen. Give the full ranges: at 160 MHz, 210–305 ms; at 222 MHz, 209–346 ms.
    - D5.12 and D5.32: the manifest entry numbers.
    - D5.15 and D5.18: "forecast" should note that a first call may return the current value.
    - D5.37: the Game Mode reason.
    - D5.19: statuses 5 and 6.
    - D10.11: the two missing probes.
    - D10.30: "Partly answered by D11.12".
    - C10.3 (:115): "fixed" should say what is fixed.
    - L10.2 (:86): a build of the same binary can be reflashed.

## Every data line

| ID | Verdict | Note |
|---|---|---|
| D5.1 | Match | log 47, 53, 163; 12 §9 |
| D5.2 | Match | 12/01 §8 table; log 123 |
| D5.3 | Match | Partly replaced line, kept as "Was"; log 484–1590 |
| D5.4 | Match | 12/01 §8 table |
| D5.5 | Minor drift | The windows were chosen. Log 1401 is 160 MHz at 221.4 ms and 4.4 fps; log 1382 is 222 MHz at 346.3 ms and 2.8 fps. Busy time tracks frame time, not the clock; L5.1 stands |
| D5.6 | Match | 12 §2; 12/01 §8 |
| D5.7 | Match | L1-3 (evidence L1, line 9); log 484–1590 |
| D5.8 | Match | FPS 02 §1.1–1.2; the labels name the devices |
| D5.9 | Match | 12/07 §1–2; FPS 02:12 gives a wider range (finding 8) |
| D5.10 | Match | 12/07 §4 |
| D5.11 | Match | log 384 "swap in use 625 of 20480 MiB"; log 1585 |
| D5.12 | Minor drift | The data is in the third and fifth `results` entries, not "the second and fourth": the 08:05 entry, restored 3 Dec, now comes first |
| D5.13 | Match | log 146–148, 240; 12/04 §1 |
| D5.14 | Match | Partly replaced line, kept |
| D5.15 | Match | 12/05 §3. The 1.16 "forecast" may be the current value (L1-3) |
| D5.16 | Match | log 1444–1574: status 4, headroom 1.04–1.05, CPU 1996/1958 |
| D5.17 | Match | Partly replaced line, kept |
| D5.18 | Minor drift | "gives a forecast 10 s ahead": L1-3 says "a first call may return the current value"; the 2 Dec overlay read 0.72 against 0.76 on the first pace line |
| D5.19 | Match | 12/01 §2; L1-2. Android also has statuses 5 and 6 (expert review) |
| D5.20 | Match | Partly replaced line, kept; W5-6 |
| D5.21 | Match | log 1444, 1464 (209–211 ms at 222 MHz) |
| D5.22 | Match | Partly replaced line, kept |
| D5.23 | Match | 12/08 §1 |
| D5.24 | Match | 12/02, "The start check" |
| D5.25 | Match | L1-10, L3-2 |
| D5.26 | Match | 12/04 §1–5 |
| D5.27 | Match | Partly replaced line, kept |
| D5.28 | Match | 12/03 §2–3 |
| D5.29 | Match | Partly replaced line, kept; log 365 |
| D5.30 | Match | 12/08 §3 |
| D5.31 | Match | 08:60. Its "1 December settings" are two sets (finding 4) |
| D5.32 | Minor drift | "the third and fourth `results` entries" are now the fourth and fifth |
| D5.33 | Match | W8-10, L5-7; [other] for the Fold 8 is right |
| D5.34 | Match | 12/07 §5 table |
| D5.35 | Match | 12/06 §6 |
| D5.36 | Match | 12/01 §5 |
| D5.37 | Minor drift | "`cmd game` ignores an app not declared a game" no longer applies: Banana Native declares the game category (D18.29). D10.36 is the reason that holds |
| D5.38 | Match | STATE, doctor line: 45.0 °C, status none, 37.8 °C |
| D5.39 | Match | STATE, doctor line |
| D5.40 | Match | results[5] start: 0.72 (0.76), 33 C, USB, folded, 8,036 MiB |
| D5.41 | Match | results[5]; 0.76 to 0.99 in 451 s fits +0.026 a minute |
| D5.42 | Match | results[5]; STATE:21 |
| D5.43 | Match | heat.py:34, :216, :254–256; kit/README.md:96 |
| D5.44 | Match | 12/02; leaves out step 6, screen and radios (02:37; finding 3) |
| D5.45 | Match | Adreno 830 §5.3 |
| D5.46 | Match | 12/05 §3; the dash is right for missing data |
| D5.47 | Match | FPS 02 §4; W2-5 |
| D5.48 | Match | log 123, 163, 390 |
| D5.49 | Match | W3-1, W3-2. Leaves out W3-1's reading with the app closed (finding 1) |
| D5.50 | Match | Build 3 analysis :333 "0.1-2.7 ms"; its own :158 says 0.1–2.2 ms for the same window |
| D5.51 | Match | FPS 02 §5; 12/06 |
| D5.52 | Match | 12/07 §6; 12/08 §5 |
| D5.53 | Match | 12/06 §6; FPS 02 §6 |
| D5.54 | Match | fps/07:165 |
| D5.55 | Match | results[0], end |
| D10.1 | Match | STATE doctor line; doctor.py |
| D10.2 | Match | 13/01 §1.8 |
| D10.3 | Match | 13/01 §1.4; the label names the other phone |
| D10.4 | Match | 13/01 §1.7: UES5AYJ3 is the fourth build, binary 5 |
| D10.5 | Match | 13/01 §1.4, §1.6 |
| D10.6 | Match | 13/01 §1.5; ledger fw-01 |
| D10.7 | Match | 13/01 §1.4 |
| D10.8 | Match | 13/01 §1.2: AP3A.240905.015.A2, 202404 |
| D10.9 | Match | 13/02 §2.2 |
| D10.10 | Match | 13-wine-proton/02 §3 |
| D10.11 | Minor drift | Names 16 of the 18 probes; doctor.py's PROBES also has `max_map_count` and `cpu_capacity` |
| D10.12 | Match | doctor.py |
| D10.13 | Match | 13/01 §1.10 |
| D10.14 | Match | STATE |
| D10.15 | Match | results. Leaves out the 23:30 start, 625 MiB at log 384 (finding 9) |
| D10.16 | Match | 13/02, RAM Plus |
| D10.17 | Match | 13/06; 13/02 §2.2 |
| D10.18 | Match | STATE |
| D10.19 | Match | 13/07 ledger |
| D10.20 | Match | 13/04 §4.2 |
| D10.21 | Match | Partly replaced line, kept |
| D10.22 | Match | 13/03 §3.3 |
| D10.23 | Match | 13/04 §4.1; banana/pins.env:18 pins 28.2.13676358 |
| D10.24 | Match | 13/02 §2.1 |
| D10.25 | Match | 13/02 §2.6 |
| D10.26 | Match | 13/02 §2.6 |
| D10.27 | Match | 13/04 §4.4 |
| D10.28 | Match | 13/04 §4.7 |
| D10.29 | Match | 13/05, "Privacy first" |
| D10.30 | Match | Power note, cross-note 1. Should carry "Partly answered by D11.12": the doctor found `gpuclk` unreadable here |
| D10.31 | Match | Adreno 830 §6.3 |
| D10.32 | Match | Adreno 830 §6.3 |
| D10.33 | Match | Adreno 830 §6.3 |
| D10.34 | Match | 13/04 §4.7; Adreno 830 §6.3 |
| D10.35 | Match | Adreno 830 §5.2 |
| D10.36 | Match | Platform note pv-50, pv-51 |
| D10.37 | Match | Adreno 830 §4.5; 13/02 §2.4; pv-36 |
| D10.38 | Match | 13/04 §4.4 ("1 February 2027"); the date is after my knowledge (expert review) |
| D10.39 | Match | 13/02 §2.5 |
| D10.40 | Match | Adreno 830 §8.2, §8.6 |
| D10.41 | Match | Adreno 830 §7 |
| D10.42 | Match | 13/06 |
| D10.43 | Match | 13/01 §1.2, §1.6 |
| D10.44 | Match | 13-wine-proton/02 §5 |
| D10.45 | Match | Partly replaced line, kept |
| D10.46 | Match | gamenative/06 §1, §6 |
| D10.47 | Match | 13/01 §1.6 |
| D10.48 | Minor drift | banana/README.md:54 now ends "Corrected 3 Dec 2026 ...: leave RAM Plus at its default" (finding 12) |
| D10.49 | Not checkable offline | Mirror commits; agrees with 13/01 §1.11's corrected text |
| D10.50 | Not checkable offline | Mirrors of three releases |
| D10.51 | Not checkable offline | The table itself. Six of the seven [F7] pairs are in the stored log, and 2,227/2,246 is in results[5] |
| D10.52 | Not checkable offline | NDK wiki, AOSP prebuilts; agrees with 13/03 §3.3 |
| D10.53 | Not checkable offline | NDK wiki; agrees with 13/03 §3.3 and 13/04 |
| D10.54 | Match | W12 |
| D10.55 | Match | W11 (W11-10) |
| D10.56 | Match | W11 |

## Logic and conclusions

I checked 75 lines: L5 28, C5 13, L10 23 and C10 11. Nine have a problem. The other 66 follow from the lines they name. L5.23, for example, judges the 2 Dec start against the whole check, and L5.26 labels its inference.

| ID | Problem |
|---|---|
| L5.4 | Uses 3–4 W alone; FPS 02's 3–6 W puts 20 fps outdoors inside the range (finding 8) |
| L5.20 | "not heat; only a lower pair says anything": the pair was also logged at status 3 and 4, and no reading came from a cool start (finding 1) |
| L5.22 | "nothing read so far disagrees": 01-log-analysis.md:153 and W3-3 disagree (finding 6) |
| L5.25 | "a cool start gives back GPU clock, not CPU clock": there has been no cool start, and the claim takes C5.13 as given (finding 1) |
| L5.27 | "none lifts the status-0 CPU ceiling, which is policy (C5.13)": its ground is C5.13 (finding 1) |
| C5.13 | The status Holds is stronger than its grounds, and the line contradicts L5.26's "follow the temperature" (finding 1) |
| C5.2 | The status should name W8-2's cool-phone gain as the counter-case (finding 5) |
| L10.13 | "already holds 6 to 8.5 GB at starts" leaves out the 625 MiB start (finding 9) |
| C10.3 | "fixed" reads too broadly. Only the kernel branch, the page size and the vendor API stay; the vendor's driver and heat settings change with each firmware (expert review) |

## Preparedness: settings, builds, open items

**Settings.**

Right as written:
- S5.1 (cooler): plate on the bare back over the chip, a wall charger, low mode; untested, run E after run A. Also judge run E by battery temperature (expert review, b6).
- S5.3: ruled out, by AOSP's names, unseen on One UI 8.0, as the line itself says.
- S5.4: "not available on One UI 8.0" fits a One UI 8.5 feature.
- S5.5: leave at 0.
- S10.2, S10.3, S10.10: right.
- S10.4: right; its date belongs in each start record.
- S10.6, S10.7: honest unknowns.
- S10.8: right, with L10.7.

Need work:
- S5.2: finding 7.
- S10.1: finding 11.
- S10.5: right, but the checklist's airplane mode (02:37) turns Wi-Fi off, and wireless debugging needs it back on.
- S10.9: finding 12.

Missing:
- the screen, case, stand and room (finding 3);
- Game Booster's per-game level, where report 12/05:75 says "Use Standard ..., not Performance";
- the Power saving and Performance profile states, recorded at each start (12/05:73);
- Settings › Display › Motion smoothness, state unknown.

**Builds.**
- B5.1 (idea): right, but it covers only the in-app notice.
- B5.2 (idea): a print change, as the full threshold array is already parsed. Finding 10 gives a route without adb.
- B5.3 (idea): names the privacy rule.
- B10.1–B10.10: states match their sources. B10.1, B10.4 and B10.5 are specified; B10.7–B10.9 are rejected, each with a reopen condition.
- Missing B lines:
  - a USB cable as a FIX (finding 2);
  - `sys.siop.level`, the caps and brightness read in `heat check` and `bench` (bench.py:58 reads only `scaling_cur_freq`);
  - `heat log` printing the headroom at each status change and reading patch 0014's "[nxlaunch] heat at start:" line (banana/patches/0014-…:19).

**Open items of link 10.**

| Item | Prediction with a reason | Method the owner can follow | Kit captures it |
|---|---|---|---|
| O10.1 | Yes: as on the SM-F966U, with rp 5 | Yes: the 2 Dec doctor folder, then 13/06's script | Partly: doctor keeps raw outputs; rp, virtual A/B and SELinux need B10.1 |
| O10.2 | "No basis", with why | Partly: `backing_dev` may be refused; add `bd_stat` (finding 13) | No: doctor reads no swap device |
| O10.3 | "No basis", with why | Yes: 13/04 §4.8 step 1; never commit the APK | Partly: doctor's raw package list shows whether the package exists, not its contents |
| O10.4 | "No basis", said plainly | An F7 build, only if O10.3 finds a driver | No |
| O10.5 | Yes: ART changes about monthly | Yes | No: doctor lists apps, not APEX versions |
| O10.6 | States as AOSP defines them; none for restarts | Yes, adb by hand | No |
| O10.7 | Yes: game default 60 Hz; Banana Native about 30 | Yes; GameNative's metrics export needs no adb | Only GameNative's export |
| O10.8 | "No basis" | Owner, free account | Not applicable |
| O10.9 | Yes: the S25+'s table | Upstream download | Not applicable |
| O10.10 | Answered | — | — |

**Link 9's heat items.** O9.1, O9.2, O9.5 and O9.8 rest on link 5. Each has a method and a prediction; their problems are under "Outside my scope".

**Does the kit capture run A's data?**
- Yes, at the start (`heat check`): status, headroom, battery, memory, swap, and the CPU and GPU caps.
- Yes, during and after: the five-second lines (`heat log`) and the cool-down curve (`heat wait`).
- No:
  - brightness, case, stand and room (by hand only, and the 2 Dec record has none of them);
  - the SIOP level and the Game Booster level;
  - the caps with the game closed against the game running;
  - the headroom at each status change.

## Coverage: what the sources hold that the chain lacks

- **Screen and room as heat terms.** Sources: 06-cooling-and-charging.md:115; gap-power-budget.md:204; W10-6. The checklist and proof plan ask for them (02:37; 08:14, :18). The chain has none of this (finding 3).
- **The floor on a cool phone.** W8-2 and 03-runner-cool-profile.md:33 are missing from the chain (finding 5).
- **The runner's own threshold read.** 04-build-changes.md:100 is missing (finding 10).
- **The status table does not fit.** 01-log-analysis.md:153 and W3-3 say so; L5.22 says the opposite (finding 6).
- **The app-closed reading in W3-1.** D5.49 keeps the S25's status-2 reading. It drops "closing the app raised the ceilings within seconds, but only to 832 MHz and 3.07/3.51 GHz" (W3, line 7), the one reading that shows a part for the app and a part for heat at once.
- **Samsung's heat level over adb.** W3-6 (W3, line 12) and the levers note's item 16 (device-samsung-software-levers.md:169: "Tells a Samsung policy clamp apart from thermal throttling") have no B line and no kit read.
- **Game Booster's per-game level.** Report 12/05:75 and :85 advise Standard, not Performance. No S line records the state for Banana Native.
- **Unfolding in play.** 07-power-budget.md:22 says unfolding "probably does not double the budget". S5.2 uses only the resting half (finding 7).
- **The budget range.** FPS 02:12 and gap-power-budget.md:9 give a wider range; D5.9 cites only 12/07 (finding 8).
- **The RAM Plus correction.** banana/README.md:54 was corrected on 3 Dec; D10.48 still gives the old advice (finding 12).
- **The 23:30 start's swap.** Log 384 is the counter-case to L10.13 (finding 9).
- **Airplane mode.** Checklist step 6 (02:37) turns Wi-Fi off. C5.1's wireless debugging needs it back on.

## Expert review

Topics:
- Android's thermal framework and ADPF;
- Samsung's GOS, SSRM and heat manager;
- Snapdragon 8 Elite power, DCVS and thermal zones;
- cooling physics;
- Samsung firmware, Knox and updates.

My knowledge ends about mid-2026. I cannot check anything later, and I take it from the sources: One UI 9 and 9.5, Android 17, NDK r30, the Fold 8, the Black Shark cooler, the S26 beta and Play's 2027 date.

**(a) Wrong or outdated claims**

1. **C5.13, "policy, not heat".** Confidence: medium-high that the data cannot tell the two apart; medium that a truly cool start lifts the caps.
   - Samsung's heat manager (`com.sec.android.sdhms`, with its SIOP level readable as `sys.siop.level`) steps CPU limits by its own temperature lines and by app class.
   - On Samsung's Snapdragon phones it acts before Android's moderate status: a forum commenter reports "around 40 degrees" on an S25 Ultra [8E].
   - A 2.0 GHz pair at 39.5 °C fits an early heat step as well as a game profile.
   - Two cheap reads tell them apart: the caps with the game closed at the same headroom (FPS 07's own sign), and the SIOP level.
2. **D5.19.** Confidence high; impact low. Android's statuses run to 6: 5 is emergency and 6 is shutdown.
3. **D5.15 and D5.18.** Confidence medium.
   - AOSP's `getThermalHeadroom(n)` extrapolates only once it holds a few samples (three, as I recall the watcher's minimum), so a first call returns the current value.
   - Android 16 can ask the vendor HAL for a forecast, but a vendor frozen at Android 15 (D10.8) most likely cannot answer [inferred].
4. **L5.22.** Confidence medium-high.
   - Android takes the status from the vendor HAL, which applies hysteresis on each line.
   - The HAL may also compute the status from a virtual skin sensor other than the one the headroom reads.
   - So a table that fits only while warming is what one should expect.
5. **C10.3, "fixed".** Confidence high on the principle.
   - The vendor API level and the kernel branch are frozen.
   - Each firmware still ships new vendor images: the GPU driver, the thermal HAL's configuration and Samsung's heat manager.
   - That is one more reason an update needs its own test (C10.1).
6. **L10.2.** Confidence high; impact low. Odin refuses a lower binary but can reflash a build of the same binary, with a wipe. As every update now lands on binary 14, "no way back" holds in practice.
7. **D10.38.** I cannot check it.
   - The rule I know: Play's deadline of 1 November 2025 for 16 KB support in new apps and updates that target Android 15, extendable to 31 May 2026.
   - "1 February 2027" is after my knowledge.
   - No decision rests on it (C10.3).

**(b) Missing considerations**

1. **The screen** (finding 3).
   - Samsung also dims the screen when hot: the source behind W3 line 149 is a forum thread on dimming to 200 nits at a 42 °C battery.
   - So display power can change during a session: record brightness at the start and the end.
2. **Motion smoothness.**
   - Display › Motion smoothness › Standard holds the panel at 60 Hz, which both caps, 30 and 20, divide evenly.
   - A lower panel rate costs less display and composition power [inferred].
   - STATE notes the panel often ran near 120 Hz on 1 Dec.
   - One A/B after run A, as one change.
3. **Samsung's game class and settings.** Record Game Booster's per-game level, the Performance profile and Power saving at every start. Run H tests the class; nothing records the rest.
4. **The runner's own threshold read** (finding 10).
5. **ADPF headroom calls.** Confidence medium.
   - Android 16 adds CPU and GPU headroom calls (`SystemHealthManager.getCpuHeadroom` and `getGpuHeadroom`).
   - They need vendor Power HAL support, most likely absent on a vendor at Android 15 [inferred].
   - One call from the runner would settle it.
6. **A Peltier cooler and the skin sensor** [inferred].
   - A cold plate on the back cools the skin sensor's area more than the chip and the battery inside.
   - Status and headroom can then read cool while the battery warms.
   - In run E, judge by battery temperature too, and stop at the 35 °C mark.
7. **Radios.** Airplane mode with Wi-Fi back on is the right state for wireless debugging: a weak mobile signal also costs power.
8. **Updates without the owner's restart** (finding 11).
9. **A physics check on the budget** [inferred].
   - Folded, the Fold 7's two faces are about 2 × 158 × 73 mm, 0.023 m² [vendor: Samsung's dimensions]; with the edges, about 0.027 m².
   - Natural convection plus radiation give about 9–11 W/m²·K.
   - Notebookcheck's grid ran 29–42.5 °C [F7, a reviewer's phone] (FPS 02:212), so the surface sat on average about 12–15 K above a 22 °C room. That sheds about 3–4.5 W.
   - Unfolded, the hot half shows both its faces to the air while the other half stays cool. The gain lies between nothing and about half again, not double, and the inner screen's 0.3–0.45 W takes part of it back.
   - This supports FPS 02's "about 4 W" and 12/07's "probably does not double".

**(c) Ratings**

- **Depth 4.**
  - Strong where it reads mechanisms:
    - D5.19, what each clock number means;
    - D5.13 and D5.50, a floor accepted against a floor held;
    - D5.48, D5.49 and L5.26, the limiter rows and one vote for both clusters;
    - D10.49–D10.53, the kernel and NDK provenance;
    - L10.7, the A/B restart trap.
  - Shallow where it concludes past them: C5.13, L5.22, S5.2, and D5.9–D5.10's budget without the screen.
- **Accuracy 4.** No mismatch in 111 data lines and 7 small drifts. The errors are inferences stated as settled (C5.13, L5.22) and one stale line (D10.48).
- **Extensiveness 3.** The sources hold these, but the chain does not:
  - the screen, the case and the room;
  - Samsung's heat level;
  - Game Booster's level;
  - the floor's result on a cool phone;
  - the runner's own threshold read.
- **Thoroughness 4.**
  - In its favour: every line has a source and a label, replaced lines are kept, and later data was folded in on 3 Dec.
  - Against it: the kit and the chain disagree in two places (the USB cable, "not heat"), and the start records lack what the proof plan asks to write down.

## Fix queue

| Where | Change | Evidence |
|---|---|---|
| chain/05-heat.md:120 C5.13, with :94, :99, :101 | Status Provisional; "unknown: app ceiling or Samsung's own heat steps"; L5.20, L5.25, L5.27 to match | log 1444–1574; results[4]; W3 line 7; L5.26 |
| research/STATE.md:21, :98 | Write "at status 0 and headroom 0.82 (about 39.5 °C)"; drop "a cooler cannot lift" | same |
| kit/f7kit/heat.py:216–217 | With no game running, caps at the pair are a FIX | fps/07:165 |
| kit/f7kit/heatlog.py:444 | "It is not heat" becomes "not proof of heat" | same |
| kit/f7kit/heat.py:254–256; kit/README.md:96 | A USB port is a FIX for a measured run | C5.1; 08:14; results[5] |
| chain/05-heat.md, new B line | `heat check` and `bench` read `getprop sys.siop.level`, the CPU caps and the brightness | W3 line 12; levers :169; bench.py:58 |
| chain/05-heat.md, new D and S lines | Screen, case, stand and room as heat terms; record them each run | 06:115; gap-power-budget:204; 08:18 |
| chain/05-heat.md:45 D5.31, and O9.2 | Name run A's exact settings | results[0]; log 58, 398 |
| chain/05-heat.md, new D line; :109 C5.2 | W8-2's cool Fold 8 floor gain [other] | W8 line 8; 03:33 |
| chain/05-heat.md:96 L5.22 | Only the severe line fits; a status holds late | 01:153; W3 line 9; D5.41 |
| chain/05-heat.md:127 S5.2 | Split rest and play | 07:22; W10 line 10; gap-power-budget:204 |
| chain/05-heat.md:23 D5.9; :78 L5.4 | Cite FPS 02's 3–6 W | fps/02:12; gap-power-budget:9 |
| chain/05-heat.md, new B line | The runner logs `AThermal_getThermalHeadroomThresholds` at start | 04:100 |
| kit/f7kit/heatlog.py | Print the headroom at each status change; read the "heat at start:" line | patch 0014, line 19; finding 6 |
| chain/10-phone-platform.md:16, :97 | "0.6 to 8.5 GB" | log 384 |
| chain/10-phone-platform.md:129 S10.1 | Auto download over Wi-Fi off; note the auto restart | D10.43; L10.7 |
| chain/10-phone-platform.md:71, :137, :174 | Mark D10.48 replaced; drop the two clauses | banana/README.md:54 |
| research/STATE.md:22; chain/10-phone-platform.md:160 | Name `backing_dev` and `bd_stat` | finding 13 |
| chain/05-heat.md:19, :26, :32, :33, :46, :51 | Wording (finding 14) | the table above |
| chain/10-phone-platform.md:34, :53, :86, :115 | Wording (finding 14) | doctor.py; D11.12 |
| research/12-fold7-heat-fix/02-start-cool-checklist.md:37 | "turn Wi-Fi back on for wireless debugging" | C5.1 |

## Outside my scope

- chain/09-next-data.md O9.2: name run A's exact settings (finding 4).
- O9.5's prediction "Same fps with either floor" rests on a Turnip REDMAGIC at a 30 cap. W8-2's cool Fold 8 row [other] points the other way.
- O9.1's expectation should allow for statuses that hold as the phone cools (01-log-analysis.md:153).
- banana/research/2026-12-02-build3/README.md:158 and :333 give 0.1–2.2 ms and 0.1–2.7 ms of GPU busy time for the same window.
- Build 4's Automatic settings step at 0.85 (D6.23). If status 2 comes near 0.81 (finding 6), that step acts after status 2.
