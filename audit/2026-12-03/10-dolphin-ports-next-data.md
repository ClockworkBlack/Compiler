# Audit 10: Dolphin, the native ports, and the next data (links 19, 9)

Audited on 3 December 2026, read-only. I checked every line of link 19 against the sources it cites, the kit's Dolphin and Ship of Harkinian files and the git history of both links. I followed each of link 9's open items to the lines it names, and each entry of its record of predictions to its open item. Paths are relative to the repository root.

**Result.** Of link 19's 57 data lines, 51 match their sources, 3 drift slightly (D19.45, D19.49, D19.57) and 3 cite only Dolphin's code or release files that I cannot open here (D19.53, D19.54, D19.56); none is wrong.

Of its 29 logic and conclusion lines, 6 have a problem, and the one that matters most is that link 19 judges NFL Street's 60 fps by GPU heat alone, though Dolphin is usually held back by one CPU core and this phone's own log shows Samsung holding the CPU at 1,996 / 1,958 MHz even at thermal status 0 (C5.13).

Link 9's 12 open items mostly agree with the lines they name (O9.9 is the weak one), and its record of predictions adds up to 22, but 4 of its 7 "Held" entries are graded before the event or on other phones' sources, and one "Partly held" entry was written with its answer already in the chain.

Ratings for link 19: depth 3, accuracy 4, extensiveness 3, thoroughness 4; link 9's preparedness: 3.

## Findings, most important first

### 1. NFL Street's 60 fps is judged by the GPU alone; the CPU ceiling is missing. High.

**Where:**
- L19.9 (`chain/19-dolphin-and-native-ports.md:94`);
- C19.6 (:116) and O19.3 (:156);
- O9.9 (`chain/09-next-data.md:19`).

**Evidence:**
- **L19.9 bounds the handheld figures by GPU stability only.** It says "a GPU-bound 60 needs about 115 fps from a cool start at 52 %", and that on a warm phone "3x is the first arm at risk".
- **This phone's own log shows a CPU ceiling.** Samsung held Banana Native's CPU at 1,996 / 1,958 MHz at thermal status 0: "57% and 44% of the 3,532 / 4,473 MHz top clocks" (L5.20, C5.13). These caps "follow the temperature ... not the status" (L5.26). Link 19 names neither line, not even in its "Rests on" list.
- **Dolphin runs the emulated GameCube CPU on one host thread.** So its speed follows one core's clock [my knowledge of Dolphin's design; high confidence].
- **The research says the same in general terms.** The emulator note: "Dolphin and the PS2/PS3 emulators are often CPU-bound, and Wild Life Extreme does not test CPU throttling" (`research/adreno-830/notes/emulator-ecosystem.md:382`). O19.3 repeats "often CPU-bound", but names no ceiling. The same-chip figures (D19.28) come from a fan-cooled handheld whose CPU limits are not recorded.
- **Whether the ceiling applies to Dolphin is unknown.** The only reading is Banana Native's. Dolphin most likely does not count as a game to Android (D19.56), and O9.8's run H asks whether game status moves the ceiling.

**Fix:**
- **Name the ceiling.** Add C5.13 and L5.26 to L19.9 and C19.6.
- **Expect it.** In O19.3 and O9.9 write: "if NFL Street is CPU-bound, Samsung's ceiling decides it once the phone warms; its size under Dolphin: no basis".
- **Read the caps.** In O19.2 and O19.3, read the CPU caps (`scaling_max_freq` of policy0 and policy6) beside `f7 bench`, as O7.1 does for GameNative. Better, let the bench sample them: `kit/f7kit/bench.py:58` reads only `scaling_cur_freq`.
- **Drop 3x when the CPU is the limit.** If the prime cores sit at their cap while Dolphin's speed is under 100 %, the game is CPU-bound. More pixels cannot help, so skip the 3x arm.

### 2. Nothing records NFL Street 2's own frame rate, and the kit counts presented frames. Medium.

**Where:**
- C7.4, through L7.18 and D4.16;
- O19.2 and O19.3;
- `kit/f7kit/nfl.py:123`;
- `kit/manifests/nfl-street-reborn.json:43`;
- `kit/README.md:76` ("bench Dolphin at 60").

**Evidence:**
- **The 60 has no source.** It is report 11's target (D4.16, [inferred]), and `f7 chain trace C7.4` reaches no line about the game's own rate.
- **The kit's own template allows 30.** It reads "60 or 30 for most NTSC games" (`kit/manifests/templates/gamecube-dolphin.json:19`).
- **A 30 fps game would fail at full speed.** `f7 bench` counts the frames SurfaceFlinger presents. If the game draws 30 new frames a second, a run at `--target 60` counts most of them late (the late line is 20.8 ms, `kit/f7kit/stats.py:83–85`), even with Dolphin running at full speed. Dolphin can also skip presenting duplicate frames [my knowledge: on by default in recent versions; moderate confidence, not checked here]. Then such a game shows as 30 presents a second.
- **The guard is read by eye.** That guard is Dolphin's speed percentage (O19.2, O19.3; report section 4.4: on an Odin 3 Portal, Sonic Colors showed "about 29 FPS" at "100%" [8E]), and no kit file records it.

**Fix:** before any timed run, read the game's own rate once in a match, from Dolphin's frame and speed counters. Then:
- record it as a D line in link 19;
- set C7.4 and `--target` from it.

### 3. Link 9's record of predictions adds up, but grades too kindly. Medium.

**Where:** `chain/09-next-data.md:28–31`.

**Evidence:** 7 + 3 + 7 + 5 = 22 entries, so the sums are right. The grades are not:
- **O13.10 "Held" is early.** Its own cell says rc1 is "still a plan on 3 Dec (D13.47)", and its check is "the tag `wine-12.0-rc1` ... from Saturday 5 Dec". The event has not happened.
- **O12.11 "Held" is early too.** Its open part is GameNative's stable 1.4.2, which "is not out".
- **O10.9 and O11.10 are "Held ... as far as read".** What was read is three Galaxy S25 and S25+ releases. The predictions are about the Fold 7's own package, which "is unread". They are partly held: the phone's logged cap pairs and clock steps fit.
- **O18.8's "Partly held" is not a prediction.** It was written in 80a7b11 as "The gate exists and this driver passes it (D18.12)", citing the line that answers it; D18.12 already read "This phone's 0x80320027 passes the gate". Then 767df41 replaced the text with "no basis". That breaks link 9's own rule that "the prediction stays word for word in its link".
- **Four "Failed" entries are not open-item predictions.** D7.1, D7.17, FPS 07's step line and its row 9 are readings from reports.
- **O18.2 is still open.** It sits under "No prediction made", yet it has a prediction.

**A stricter count:**

| Grade | Count | Entries |
|---|---|---|
| Held | 3 | O10.10, O15.2, FPS 07's gaps |
| Not yet decidable | 4 | O13.10, O12.11, O10.9, O11.10 |
| Partly held | 2 | B8.2, O18.6 |
| Failed | 3 | O16.2, O17.3 in part, O18.7 |
| Readings overturned | 4 | D7.1, D7.17, FPS 07's two lines |
| No prediction made | 4 | O14.9, O18.8's licence part, O11.4, O10.6 |

**Fix:**
- Regrade the entries as above, with a "Not yet decidable" line and a separate line for overturned report readings.
- Take O18.2 out of the record until it is answered.
- Restore O18.8's prediction word for word, marked as written after D18.12 (link 18; see "Outside my scope").

### 4. Ship of Harkinian's "frame cap 60" is frame interpolation, and the app starts at 20. Medium.

**Where:**
- S19.12 (:136), C19.7 (:117) and O19.7 (:160);
- `kit/manifests/soh-oot-n64.json:18–19`.

**Evidence:**
- **The manifest treats 60 and interpolation as two steps.** It reads "Frame cap 60 (even at 120 Hz); try frame interpolation to 120 only after a steady 30-minute run at 60", and "Renderer and resolution: the app's defaults first".
- **In Ship of Harkinian they are one setting.** The game logic runs at the original 20 frames a second. Any higher rate is drawn by frame interpolation, set with one frame-rate slider that starts at 20 [my knowledge of the desktop app; moderate confidence; the Android ports are unchecked].
- **So the plan fails at the app's defaults.** "Cap 60" already means interpolation, and at its defaults the app runs at 20, which O19.7's `f7 bench --target 60` would fail.
- **The owner cannot find the setting.** S19.12 itself says "the manifest names no menu path".

**Fix:** in S19.12, C19.7, O19.7 and the manifest, write: "set the frame-rate (interpolation) slider to 60; the game itself runs at 20". Add the menu path as the port shows it after the first start, and bench at the rate you set.

### 5. O9.9 skips the first question, whether a Reborn 3.0 image starts at all, and the kit says three different things. Medium.

**Where:**
- O9.9 (`chain/09-next-data.md:19`), C19.5 and O19.4;
- `kit/f7kit/nfl.py:4–5`;
- `kit/manifests/nfl-street-reborn.json:44`.

**Evidence:**
- **O9.9 leaves O19.4 out.** Its method runs O19.1, O19.2 and O19.3, and its expectation starts at "NFL Street near 60 at first". O19.4 asks whether a 3.0-patched image runs in stock Dolphin at all. C19.5 calls the route "unproven", and report 02 (section 5.3, step 2) makes the image with Reborn's 3.0 launcher.
- **The kit says three different things:**
  - nfl.py states as fact that the patched image and textures "run in stock Dolphin for Android 2609b or newer";
  - the manifest says 3.0 on Android "is unlikely";
  - the chain says "no basis" (O19.4).

**Fix:**
- O9.9: begin the method with O19.4's start, and expect "no basis (C19.5)".
- nfl.py:4–5 and the manifest: use C19.5's word, "unproven".

### 6. D19.57 and one disagreement are out of date. Low.

**Where:** D19.57 (:80); "Where the sources disagree", the Turnip-arm entry (:167).

**Evidence:**
- **The kit now names both uses of Turnip.** Commit 0b8ab8a came before link 19's last change (575b9a8). Since then:
  - nfl.py:122 reads "only if you see glitches, or as Turnip's arm of the manifest's 'driver' A/B, run last";
  - the template (line 17) reads "or as the last arm of a driver A/B";
  - C12.2 and Turnip 04 (line 11) say both too.
- **Link 19 still describes the old kit:**
  - D19.57 says "still 'only if you see glitches'";
  - the disagreement says the template, nfl.py, Turnip 04 and C12.2 "keep Turnip for glitches".

**Fix:**
- Add a D line for 0b8ab8a.
- Mark the disagreement resolved: every source now names both uses.

### 7. The owner's NFL steps never say to update Dolphin. Low to medium.

**Where:**
- `kit/f7kit/nfl.py:112–124` (the steps file the owner reads, README-NFL.md);
- B19.3 and C19.1.

**Evidence:**
- **The update is not a step.** Steps 1 to 5 run from copying the image to measuring. The update from the installed 2603a (D19.1) appears only in the module's docstring and the manifest's `min_version`.
- **The version check is not built.** B19.3 is an idea, though `f7 doctor` already reads Dolphin's versionName.

**Fix:**
- **Step 0:** update Dolphin to 2609b or newer from the store it came from, after exporting the user folder. Design study 02 gives the export as Settings › Config › User Data, [report]. See also "Missing considerations".
- **Build B19.3** as a doctor warning.

### 8. Report 02's practical set-up is missing from link 19. Low to medium.

**Where:**
- `research/02-cutting-edge-fixes-build-vs-use-roadmap.md:306–309`;
- `research/03-running-recompiled-ports-and-open-questions.md:360`;
- the emulator note, lines 225–228.

**Evidence:**
- **Aspect.**
  - Report 02 says "4:3 aspect on the inner 2184×1968 screen (near-square, so 4:3 needs no widescreen hack)".
  - Report 03 says "widescreen hack per Reborn's notes".
  - Link 19 has neither, and its disagreements leave the conflict out.
  - On the inner screen 4:3 fills 2184×1638, 83 % of the height, and 16:9 fills 2184×1229, 62 % [computed].
- **Memory.** Report 02 says "with texture prefetch on, watch RAM ...; disable prefetch if Android kills Dolphin". S19.8 turns prefetch on with no warning.
- **Controls and roster updates.** Report 02 steps 10 and 11:
  - map a controller; the mod swaps Square and Circle in PlayStation icon packs;
  - re-run the PC launcher and copy the files again after each roster update. A new image between two arms of an A/B changes two things at once.
- **EFB cost.** The emulator note: "EFB access from the CPU is a GPU readback, and Dolphin marks readback as slow on Qualcomm. Its cost ... is unmeasured". The update to 2609b turns EFB access on for this game (D19.55), so the update changes speed as well as the picture.
- **What the colour bug looks like.** The same note: on older builds "Hybrid Ubershaders would flicker between wrong and right colours", and whether NFL Street 2 uses the affected pattern "is unknown".

**Fix:**
- Add D and S lines for each item.
- Add the aspect question to "Where the sources disagree", with 4:3 on the inner screen as the starting value.

### 9. "Divides 120 Hz evenly" is not exact; on the cover screen this alone fails the strict test. Low.

**Where:** L19.16 (:101), C19.9 (:119) and `kit/manifests/templates/gamecube-dolphin.json:19`.

**Evidence:**
- **The rates differ slightly.** An NTSC GameCube game runs at 59.94 Hz [my knowledge: the NTSC video standard]. The panel read 120.05 Hz on the inner screen and 120.67 Hz on the cover screen in Banana Native's log of 1 Dec (lines 1478 and 183) [F7].
- **Some frames show late.** Each frame shows for 2 refreshes, and the spare refreshes (0.17 a second inside, 0.79 on the cover screen) each stretch one frame to 3 refreshes. That is 25.0 ms and 24.9 ms, past the kit's late line of 20.8 ms.
- **The cost [computed]:**

| Screen | Late frames a minute | Share | Strict test (1 % in every minute) |
|---|---|---|---|
| Inner, 120.05 Hz | about 10 | 0.3 % | passes |
| Cover, 120.67 Hz | about 47 | 1.3 % | fails, even in a perfect run |

**Fix:** say so in L19.16, C19.9 and the template. Keep the inner screen, as C19.4 already does.

### 10. O19.2 asks for 18 cool runs before the 30-minute test, with no stop rule. Low.

**Where:** O19.2 (:155).

**Evidence:**
- **The plan.** Three A/Bs, two arms each, three alternated runs per arm of at least 21 minutes, each from a cool start. Between runs, a model clears nine tenths of the heat in about 15 minutes open (D5.34, [inferred]).
- **Nothing says when to stop.** Yet if 2x fails the floor, 3x cannot pass: it is 2.25 times the pixels if the GPU is the limit, and no different if the CPU is.
- **Nothing plans a warm-up.** A new backend or driver starts with an empty shader and pipeline cache. See "Missing considerations".

**Fix:**
- Run 3x only if 2x passes.
- Run one pair per A/B first, and the further alternated runs only if the first pair is close.
- Give each new backend and driver one untimed warm-up session.

### 11. Smaller points. Low.

- **L19.16 and C19.9 overstate Game Mode's refusal.** They say Game Mode "most likely refuses Dolphin" and leave out the installer's category route. The platform check names that route (finding 4, `research/adreno-830/notes/verification/platform-vendor-features.verify.md:154`), and so does O11.4: "unless Samsung's fallback list or the installer gives it the category".
- **A reading of 1 does not prove an extra GPU pass.** This concerns L19.7, S19.9 and the report's test 5 (`research/adreno-830/README.md:836`). A falsePrerotation of 1 means the app did not pre-rotate when a turn was needed; the platform note says "an app cannot know whether the system's rotation is free". A 180° turn (0x4, the inner screen held the other way) is most likely a free flip in the display processor [my knowledge of Qualcomm display hardware; moderate confidence].
- **The colour bug most likely reaches 800-series drivers (D19.5).** A Galaxy S26 that shows a Qualcomm driver bug is a Snapdragon model with an Adreno 840, whose driver is most likely 800-series or later [inferred; the S26 is beyond what I can check]. The advice to update does not change.
- **Doctor may miss the port's package.** O19.7 relies on `f7 doctor` to list it, but the package keywords (`kit/f7kit/doctor.py:26`) lack "soh" and "harkinian".
- **A stale Dolphin line in the custom-drivers note.** `research/adreno-830/notes/custom-drivers.md:586` still recommends "a Banners A8xx build dated after 20 Nov 2026" for Dolphin, which S12.10 and C12.6 rule out. Stale pass 5 (69026de) corrected other lines of that note, not this one.
- **No app gets a GPU clock from the bench (O9.6).** O9.6 says the first `f7 bench` run "logs no GPU clock under GameNative". On this firmware the bench logs none for any app (D11.12), and Dolphin has no log of its own: for NFL Street nothing records the GPU clock.

## Every data line

| ID | Verdict | Note |
|---|---|---|
| D19.1 | Match | STATE, "The phone": doctor read Dolphin 2603a; doctor.py lists the package |
| D19.2 | Match | Emulator check emu-eco-01 to 05, 07 and "Corrected statements"; report 4.4 |
| D19.3 | Match | emu-eco-07; further finding 3 |
| D19.4 | Match | emu-eco-08; stock-driver note line 46 and rows 05, 06 (an SM-F966B and a third Fold 7) |
| D19.5 | Match | emu-eco-03, 08; finding 6. See finding 11 on the S26's driver |
| D19.6 | Match | emu-eco-04, computed from the pull request's Galaxy S26 figures |
| D19.7 | Match | emu-eco-05 ("No 2612 tag exists on 3 Dec"); report 8.4 |
| D19.8 | Match | Report 4.4; emulator check, cross-note 2 |
| D19.9 | Match | emu-eco-21, 22 |
| D19.10 | Match | emu-eco-14 and the refuted note step |
| D19.11 | Match | Report 4.4; custom-drivers note line 288 |
| D19.12 | Match | emu-eco-15; label [8E] as report 4.4 now gives it |
| D19.13 | Match | emu-eco-09; report 4.4 |
| D19.14 | Match | stock-driver-50 (master); emu-eco-10 (2609b, the Vulkan five) |
| D19.15 | Match | emu-eco-11 |
| D19.16 | Match | emu-eco-12; finding 13 |
| D19.17 | Match | Finding 1; cross-note 2 |
| D19.18 | Match | emu-eco-13 |
| D19.19 | Match | Replaced by D19.55, marked |
| D19.20 | Match | Report 4.4; the wiki page not re-checked, as the line says |
| D19.21 | Match | Report 4.4; platform check, finding 2 |
| D19.22 | Match | Report 4.4 |
| D19.23 | Match | Report test 5 (lines 832–836); see finding 11 on what a 1 means |
| D19.24 | Match | pv-65, pv-66, summary item 7, finding 5 |
| D19.25 | Match | Platform note Q5d (swapchain.cpp lines 993, 1290–1299, 1762–1764) |
| D19.26 | Match | emu-eco-24; finding 9 |
| D19.27 | Match | Report 4.4; finding 9 |
| D19.28 | Match | emu-eco-16 as corrected; report 4.4 |
| D19.29 | Match | emu-eco-17 |
| D19.30 | Match | emu-eco-16; finding 11 |
| D19.31 | Match | Emulator note's Gaps (lines 231–235, 353–355, 385–387) and open question 9 |
| D19.32 | Match | Emulator note line 383; emu-eco-16 confirms only the 19–21 |
| D19.33 | Match | emu-eco-48 |
| D19.34 | Match | Turnip 04, section 3 |
| D19.35 | Match | emu-eco-46 |
| D19.36 | Match | Report, "Tile memory" table |
| D19.37 | Match | nfl.py: GAME_ID, DOLPHIN_USER, the INI text |
| D19.38 | Match | Replaced by D19.52, marked |
| D19.39 | Match | Design study 02, line 57 |
| D19.40 | Match | kit/README.md:159; manifest.py:193–194 |
| D19.41 | Match | The manifest; its Turnip arm replaced as marked |
| D19.42 | Match | Template lines 16, 18, 19; Turnip part replaced as marked (see D19.57) |
| D19.43 | Match | emu-eco-49 |
| D19.44 | Match | emu-eco-49; report 4.5 |
| D19.45 | Minor drift | Design study 02:63 labels "Lists Android" `[doc, Wikipedia]`; the chain's label drops Wikipedia |
| D19.46 | Match | soh-oot-n64.json lines 6, 14, 18–19, 36 |
| D19.47 | Match | Firmware 02, "2.4 Native user space" (line 63) |
| D19.48 | Match | pv-37; platform note line 49; finding 3; report 4.5 |
| D19.49 | Minor drift | Emulator note lines 124 and 147 give no chip for the Retroid Duo, so "(not an 8 Elite device)" is unsourced |
| D19.50 | Match | Design study 02:67; emulator note line 351 |
| D19.51 | Match | Log of 1 Dec: lines 183 (1080x2520, 0x2), 294 (0x8), 1474 (2184x1968, 0x1), 1478 (0x4) |
| D19.52 | Match | nfl.py; step 4 replaced as marked |
| D19.53 | Not checkable offline | Dolphin source at 2609b; agrees with my knowledge of its game-INI names |
| D19.54 | Not checkable offline | Release zips and build scripts online |
| D19.55 | Match | emu-eco-20 and its 3 Dec correction; the tag reads themselves are online |
| D19.56 | Not checkable offline | Dolphin's Android manifest at the two tags |
| D19.57 | Minor drift | True at e4c676e. Since 0b8ab8a, nfl.py:122 and template:17 add the A/B's last arm; the line still says "still 'only if you see glitches'" (finding 6) |

Labels: every label fits its source except D19.45's. D19.47's [F7] names the carrier phone, as its disagreement entry explains.

## Logic and conclusions

I checked 29 lines (L19.1 to L19.20, C19.1 to C19.9). 6 have a problem:
- **L19.9 and C19.6:** a GPU-only model with no CPU ceiling (finding 1).
- **L19.16 and C19.9:**
  - "divides the 120 Hz panel" is not exact (finding 9);
  - "Game Mode most likely refuses Dolphin" leaves out the installer route (finding 11);
  - C19.9's "gets nothing from Game Mode" is stronger than its own grounds.
- **C19.7, with S19.12:** "cap 60" misreads frame interpolation (finding 4).
- **L19.7:** a 180° turn is most likely free (finding 11). The advice to use the inner screen still stands.

The rest holds as written. Each status is no stronger than its grounds, no line rests on a replaced line without marking it, and none is circular. The stale disagreement entry (finding 6) is not a logic line, but it is wrong today.

## Preparedness: settings, builds, open items

### Link 19

**Menu paths.** S19.2 to S19.8 match the strings in the emulator check's cross-note 2 at 2609b:
- the per-game paths (long-press the game › Edit Game Settings › Graphics Settings, then Enhancements, Hacks or Advanced);
- the global GPU Driver (Settings › Graphics Settings › GPU Driver, last item, no game running).

nfl.py's steps 3 and 4 use the same paths. The gaps:
- S19.10 says its own path was "not seen on One UI 8.0";
- S19.11 and S19.12 give no path in Ship of Harkinian (finding 4);
- `kit/README.md:76` names no Dolphin paths, which is fine, as nfl.py's steps hold them.

**Builds:**
- **B19.1 is built and has never run;** adb writes to Dolphin's folder are untested (D19.40).
- **B19.5 is not done:** the manifest still lists two A/Bs (lines 35–41), while O19.2 asks for three.
- **B19.3 (the version check) matters most of the ideas,** since the owner's steps omit the update (finding 7).
- **B19.6 rightly waits on O19.1.**

**Open items:**

| Item | Prediction with a reason | Method the owner can follow | Data the kit captures |
|---|---|---|---|
| O19.1 | Yes: Vulkan by source (D19.17), GN7E69 (D1.16) | Yes: the PC warning, then the per-game Video Backend screen; tests 4 and 5 | `f7 nfl check` prints the ID; the backend is read by eye; test 5 is by hand |
| O19.2 | Partly: "near 60 at first" from a fan-cooled handheld; no CPU ceiling, no own rate (findings 1, 2) | Yes, the paths are exact; 18 cool runs and no stop rule or warm-up (finding 10) | `f7 bench`: frames, current CPU clocks, heat; not the CPU caps, not Dolphin's speed, no GPU clock |
| O19.3 | Yes for the first minutes; "no basis" for 30, reasoned (D19.31, D5.8) | Yes | As O19.2 |
| O19.4 | "No basis", reasoned (D1.5, D19.26) | Yes; needs a PC (audit 01) | Notes only |
| O19.5 | "No basis" (D19.24) | Path unseen on One UI 8.0 | gpustats by hand |
| O19.6 | "No basis" (D19.47, D19.48) | Yes: exact adb lines, with the undo | gpustats by hand (angleInUse) |
| O19.7 | "No basis for the rate" | "Cap 60" has no path, and the app starts at 20 (finding 4) | `f7 bench`; the package needs doctor's keywords (finding 11) |

### Link 9

Every item has needs, a method, an expectation and what it decides. I followed each one to the lines it names:

| Item | Agrees with its lines? |
|---|---|
| O9.1 | Yes: the headroom sums from D5.14, D5.38 and L5.22 hold (0.82 at 39.6 °C; 0.80 at 39; 0.70 at 36) |
| O9.2 | Yes: L11.3, L5.2, L5.25, L5.16 |
| O9.3 | Yes: D6.15, D6.13, L6.3, D6.4, D18.19 |
| O9.4 | Yes for D8.27, L8.14, L15.19, D8.20, L8.5, C15.6, L7.15, D7.25, O7.1. Its "run file: 60 Hz" rests on 60 presents a second, which says nothing about the panel's rate; the item admits the limiter confound |
| O9.5 | Yes: D5.13, D5.30, C5.13 |
| O9.6 | Yes, but no app gets a GPU clock from the bench, not only GameNative (finding 11) |
| O9.7 | Yes: D8.10, L8.18, L8.13, D8.20, D13.46, D13.48 |
| O9.8 | Yes: D5.34, L5.4, L5.19, L11.3 |
| O9.9 | Partly: no O19.4, no CPU ceiling, no own frame rate (findings 1, 2, 5) |
| O9.10 | Yes: D8.9, D8.41, D8.4, L8.9 |
| O9.11 | Yes: O10.1, O10.2, O11.1 to O11.4, O12.8, O13.1 |
| O9.12 | Yes with D2.29, D2.31, D2.32; see the expert review on RT64's API choice |

**The record of predictions:** finding 3. The tallies add up; six grades are too kind or out of category.

**Preparedness rating for link 9: 3 of 5.** All 12 items carry a reasoned expectation and a runnable method. 11 agree with the lines they name, two of them (O9.4, O9.6) with a caveat. O9.9 agrees only in part, and is thin on the two things most likely to decide NFL Street. The record's lenient grades would flatter the chain's forecasting before any measurement has tested it.

## Coverage: what the sources hold that the chain lacks

- **Report 02, section 5.3, steps 8 to 11** (lines 306–309): the aspect ratio, the prefetch memory warning, controls and roster updates (finding 8).
- **Report 03, B11** (line 360): "widescreen hack per Reborn's notes", in conflict with report 02's 4:3 (finding 8).
- **The emulator note's Dolphin inferences** (lines 225–228):
  - the EFB readback cost;
  - the colour flicker on old builds under Hybrid Ubershaders;
  - the bug hits only games that use the affected pattern;
  - a 2612 release would become the version to test.
- **The emulator note's CPU caveat** (line 382), used only half in O19.3 (finding 1).
- **The platform check, finding 4:** the installer can give an app the game category (finding 11).
- **The emulator check, further finding 7:** on master, custom-driver loading no longer checks for the Adreno kernel device (pull request #15071), so the next release's GPU Driver condition differs from D19.10's. It does not matter on this phone, but D19.10 describes 2609b only.
- **STATE.md agrees with link 19** on every NFL Street and Ship of Harkinian point I compared: the update, the EFB switch, Turnip last, the GN7E69 warning and 60 fps as a target.

## Expert review

**What I can and cannot check.** Most of link 19's facts date from after mid-2026, so they are beyond what I can check myself:
- Dolphin 2606 to 2609b and pull requests #14819, #14899 and #15071;
- ATN's handheld figures;
- the Turnip zips;
- Reborn 3.0;
- linkzenic's v9.3.1-ports.2;
- Ship of Harkinian 9.3.0;
- the Galaxy S26's driver;
- Android 17's libadrenotools crash;
- Game Booster+ on One UI 8.

I judged those by the repository's own sources. What I can judge from knowledge: Dolphin's design, Android's swapchain and rotation, ANGLE, Turnip's binning rule, Android's game category, NTSC timing and Ship of Harkinian's frame interpolation.

**Claims I would change:**
- **L19.9 and C19.6: the CPU belongs in the model** (high confidence), and most likely decides this game (moderate confidence).
  - At 2x a GameCube frame is light work for an Adreno 830.
  - Dolphin's emulated CPU, on one core, is the usual limit.
  - On this phone that core may be held near 1.96 GHz of 4.47 (C5.13).
- **L19.16, C19.9 and the template: "divides 120 Hz evenly"** (high confidence in the sum). The measured panel rates give a 3-refresh frame every 6 s inside and about every 1.3 s on the cover screen (finding 9).
- **S19.12 and C19.7: "frame cap 60" is interpolation over a 20 Hz game** (moderate confidence; finding 4).
- **D19.5 and L19.1: the colour bug's reach** (moderate; beyond my knowledge for the S26 itself). A Snapdragon Galaxy S26 makes an 800-series-or-later driver likely, so "unknown" undersells it.
- **L19.7, S19.9 and test 5: a 180° turn is most likely free in the display processor;** 90° and 270° are the costly ones (moderate confidence).
- **O9.12: Zelda 64: Recompiled offers a choice of graphics API** in its graphics settings (Auto, D3D12 or Vulkan on Windows) [my knowledge; moderate confidence]. If OoT: Recompiled kept the same runtime menu, the expectation "possible in the code but not offered" fails. Look at the release's settings before predicting.

**Claims that agree with what I know:**
- D19.25 and Q5d: Android's present modes (no IMMEDIATE; MAILBOX only with a spare buffer).
- D19.36 and L19.12: Turnip bins only above 2 tiles.
- D19.48: per-app ANGLE through `angle_gl_driver_selection_pkgs` and `_values`.
- D19.53: Dolphin's game-INI names: first letter, first three, ID, ID with revision.
- D19.13 and L19.4: Dolphin's work-around table keyed by vendor and driver.

**Missing considerations:**
- **The CPU ceiling and the game's own rate** (findings 1, 2).
- **A shader warm-up per backend and driver.** Dolphin keeps its shader caches per game and backend, and a Vulkan pipeline cache made by one driver is no use to another [my knowledge; moderate to high confidence]. So:
  - the first session on each backend or driver runs on cold caches and ubershaders;
  - O19.2's first timed run of each arm would be slower for a reason the A/B does not test;
  - link 18 already calls a new cache's first session "a warm-up, never a test" for Banana Native.
- **A safe update path.** An update signed by the same key keeps Dolphin's data, but an uninstall deletes `Android/data/org.dolphinemu.dolphinemu/files`: saves, the kit's INI and Reborn's textures [Android's rule; high confidence]. Update from the store the app came from, and export the user folder first. Whether the website's and Play's APKs share a key is unknown here.
- **Dolphin's speed percentage.** O19.2 and O19.3 judge with it, but nothing records it. A screen recording would, at some cost in load.
- **The practical set-up from report 02** (finding 8).

**Ratings:**
- **Depth: 3.**
  - The Dolphin source work is deep (D19.2 to D19.18, D19.53 to D19.56: gates, defaults, game files, swapchain).
  - The speed reasoning stops at GPU heat (L19.9), and the Ship of Harkinian side rests on two README lines and a manifest (D19.43 to D19.46).
- **Accuracy: 4.** No data line is wrong (51 match, 3 drift), but the logic errs by leaving things out (L19.9, C19.9, S19.12).
- **Extensiveness: 3.**
  - Covered: settings, drivers, rotation, Game Mode, ANGLE and the ports (S19.1 to S19.13).
  - Missing: aspect, memory, controls, roster updates, the CPU ceiling, the game's own rate and the warm-up.
- **Thoroughness: 4.**
  - Every line cites a section or a file and line.
  - Replaced lines are marked (D19.19, D19.38, D19.41, D19.42, D19.52), and 11 disagreements are listed.
  - It missed one kit commit (0b8ab8a, finding 6).
- **Link 9 preparedness: 3** (above).

## Fix queue

| Where | Change | Evidence |
|---|---|---|
| chain/19 L19.9, C19.6, O19.3; chain/09 O9.9 | Add C5.13 and L5.26; expect the CPU ceiling to decide a CPU-bound game once warm; read `scaling_max_freq` beside the bench | L5.20 (57 % and 44 % of top clocks), L5.26; emulator note:382 |
| kit/f7kit/bench.py:58 | Also print `scaling_max_freq` per policy in each sample | O7.1: the bench "logs only the current clocks" |
| chain/19 O19.2, O19.3; chain/07 C7.4; nfl.py:123; nfl-street-reborn.json:43 | Read NFL Street 2's own rate first; record it as a D line; set `--target` and C7.4 from it | C7.4 traces to D4.16 [inferred]; template:19 |
| chain/09:28–31 | Regrade: O13.10 and O12.11 not yet decidable; O10.9 and O11.10 partly held; drop O18.8's first part; move D7.1, D7.17 and FPS 07's lines to their own line; take out O18.2 | O13.10, O12.11, O10.9, O11.10 cells; 80a7b11 against 767df41 for O18.8 |
| chain/19 S19.12, C19.7, O19.7; soh-oot-n64.json:18–19 | "Set the frame-rate (interpolation) slider to 60; the game runs at 20"; add the path after the first start | Manifest wording; S19.12 "names no menu path" |
| chain/09 O9.9 | Start with O19.4's start: "no basis (C19.5)" | C19.5; report 02 step 2 |
| kit/f7kit/nfl.py:4–5; nfl-street-reborn.json:44 | Use C19.5's "unproven" in both | C19.5; O19.4 |
| chain/19 D19.57 and :167 | Add 0b8ab8a's wording; mark the Turnip disagreement resolved | nfl.py:122; template:17; C12.2; Turnip 04 line 11 |
| kit/f7kit/nfl.py:112–124 | Add step 0: export the user folder, then update Dolphin to 2609b or newer from the same store; build B19.3 in doctor | C19.1; D19.1; design study 02:56 |
| chain/19 S19.8 | Add: "prefetch holds the pack in memory; turn it off if Android kills Dolphin" | report 02:307 |
| chain/19 "Where the sources disagree" | Add the aspect question; start at 4:3 on the inner screen | report 02:306; report 03:360 |
| chain/19, new D and S lines | Controls; roster updates (no new image between arms); EFB readback cost | report 02:308–309; emulator note:228 |
| chain/19 L19.16, C19.9; template:19 | Replace "divides 120 Hz evenly" with the 59.94 Hz beat and its late shares | log of 1 Dec lines 183, 1478; stats.py:83–85 |
| chain/19 L19.16, C19.9 | Add the installer category route; soften C19.9's "gets nothing" | platform check:154; O11.4 |
| chain/19 O19.2 | Stop rules (3x only if 2x passes; a third pair only if close) and one warm-up session per backend and driver | D19.36; L19.12; link 18's warm-up rule |
| kit/f7kit/doctor.py:26 | Add "soh" and "harkinian" to the package keywords | O19.7 relies on doctor |
| research/adreno-830/notes/custom-drivers.md:586 | Replace "a Banners A8xx build dated after 20 Nov 2026" with C12.6's rule | S12.10; C12.6 |
| research/adreno-830/README.md:836; chain/19 L19.7, S19.9 | "1" means "not pre-rotated when a turn was needed"; a 180° flip is most likely free | platform note Q5d ("an app cannot know whether the system's rotation is free") |
| chain/19 D19.45, D19.49 | Label D19.45 "[doc] (Wikipedia, as cited)"; source or drop "(not an 8 Elite device)" | design study 02:63; emulator note:124, 147 |
| chain/09 O9.6 | "No GPU clock for any app on this firmware (D11.12)" | D11.12 |

## Outside my scope

- chain/18 O18.8: its prediction was replaced in 767df41. Restore it word for word, as link 9's rule asks, and mark that it was written after D18.12.
- chain/13 O13.10 and chain/12 O12.11 call themselves "Held" before the event; chain/10 O10.9 and chain/11 O11.10 do so on the S25 trees, with the Fold 7's package unread.
- chain/07 C7.4 and L7.18: the 60 fps target has no line about NFL Street 2's own rate (finding 2).
- chain/17 O17.2 and O9.4: 60 presents a second does not give the panel's refresh rate.
- Audit 01 already covers the PC that O9.9 and O19.4 need, and the missing watch for Dolphin and Reborn.
- Audit 00 already lists S19.4 and S19.5 as settings with no open item, and D19.7, D19.45 and D19.50 as lines nothing uses.
