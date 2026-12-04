# Audit 09: GameNative, the app and its settings (links 16, 17)

**Result.**
- **Data lines.** I checked all 95 data lines of links 16 and 17 at their cited sources: 87 match, 6 drift slightly (4 on facts, 2 on labels), 1 mismatches its source (D16.36) and 1 cannot be checked offline (D17.38).
- **Logic.** Of the 54 logic and conclusion lines, 6 have a problem; none is circular.
- **Ratings, out of 5:** depth 4, accuracy 4, extensiveness 4, thoroughness 3.
- **Most important.** Two things undercut the next GTA V runs, and the chain treats both containers as GameNative's defaults:
  - Nothing protects GTA V Enhanced's first launch from GameNative's **Auto-apply known config**, which can replace the set-up the DirectX 12 probe tested.
  - GTA V Legacy's container is still in its diagnosis state: Steam Type Normal, FEXCore Performance, Display Server last recorded as X11.
- **Fix.** Both take minutes before the next start. The phone already holds two records of what each container holds now: the last run file, and the game's **Export config**.

## Findings, most important first

### 1. Enhanced's first launch can lose the probe's set-up (S17.30, L17.1, C17.1). High

**What is wrong.**
- For Steam games, GameNative applies a "known config" at the first launch.
- The DirectX 12 probe ran as a custom game, which that step never touches (kit/wine/tools/d3d12probe/README.md:22, "Add custom game"). So the probe's container (Wine 7014, VKD3D 3.1, Feature Level 12_0) does not show what Enhanced's first launch will run.
- The chain only asks to *read* the switch (O17.10). Nothing says to turn it off, and `kit/wine/ENHANCED.md` never mentions it.

**Evidence.**
- research/gamenative/02-what-gamenative-sets-on-a-fold-7.md:11: "A known config, when GameNative has one for a game, replaces these values on the game's first launch".
- research/fps/notes/verification/gtav-gamenative-state.verify.md:39: "Automatically apply recommended settings for Steam games on first launch".
- research/fps/04-gta-v-in-gamenative.md:43: on GameNative 1.3.0 the app's own choice for GTA V (AYN Thor) "was Box64 with an x86-64 Proton" [other].
- D17.29: a config made on an 83x phone keeps its own named driver.

**Fix.**
- Add a new setting line, and a sentence in ENHANCED.md step 4: Settings › Emulation › **Auto-apply known config** off before Enhanced's first launch.
- If it stays on, reopen Edit container after the first launch and compare it with step 4 before playing.
- Add D17.29 and this condition to L17.1's grounds.
- Whether a known config overwrites values set by hand before the first launch is unread. Switching it off makes the question moot.

### 2. Legacy's container is not at GameNative's defaults (S17.6, C17.1, O17.10). High

**What is wrong.** The chain says Legacy's container is at the defaults, but the reports record changes to it:
- S17.6 says "in use: Gamescope".
- C17.1 says "Both GTA V containers start from GameNative's graphics defaults", with Legacy adding only Wine 7013 and two launcher variables.
- O17.10 expects "The defaults, as no change was recorded".

**What was recorded instead.**
- Display Server X11 was tried on 1 Dec, and its put-back is unrecorded.
- The preset went to Denuvo (kit/gamenative/README.md:107), then Performance for the working 7013 run.
- The full-client sessions of 2 and 3 Dec ran with Steam Type Normal (D8.28, D8.32). The instructions for those runs also drop STEAMHOST_LAUNCH_PARAMS.

**Evidence.**
- kit/gamenative/README.md:111: "with Display Server X11 … set the FEXCore preset and Display Server back".
- kit/gamenative/upstream-report-gta5-activation.md:64: "Display Server X11 against Gamescope."
- kit/wine/README.md:37: "FEXCore preset **Performance** … For play, once Legacy is activated, switch the preset to **Intermediate**".
- kit/gamenative/FULL-STEAM.md:46 and :70: "*Steam Type* **Normal**, no `STEAMHOST_LAUNCH_PARAMS`, FEXCore preset Performance".
- FULL-STEAM.md:74: "set *Steam Type* back to **Headless** afterwards".
- research/fps/04-gta-v-in-gamenative.md:38: "Gamescope for new containers; older ones stay on X11".

**Fix.**
- Add a setting line, "Legacy's play state", with:
  - Steam Type Headless;
  - FEXCore Preset Intermediate;
  - Display Server Gamescope;
  - Wine debug logs off, and no WINEDEBUG;
  - WINEDLLOVERRIDES gone (O9.10);
  - STEAMHOST_LAUNCH_PARAMS only as the launcher needs it;
  - Screen Size 1280x720;
  - Target FPS 30.
- Widen O17.10 to read Display Server, FEXCore Preset, Steam Type, the Environment list and the Wine debug logs switch, and expect diagnosis values in Legacy's container.
- Set S17.6's state to "in use for the probe; unknown for Legacy". The probe's file has no present-mode variable, which GameNative removes only under Gamescope [inferred].
- Valve's client also starts its web helpers (FULL-STEAM.md:22), which would load the CPU during play [inferred]. So record Steam Type with every baseline.

### 3. The phone already holds the first readings O16.4 and O17.10 ask for (O16.4, O17.10, B16.6). High

**What is wrong.**
- O16.4 needs "phone, game running, cool start".
- But the run file of a session that already happened holds the container's whole configuration and the panel's refresh rate.
- GTA V's last session should have one: the full-client wait of 3 Dec, about 29 minutes (FULL-STEAM.md:37).
- The game's menu › **Export config** writes the container itself to a file (D17.44).
- Neither needs a new session or a cool start.

**Evidence.**
- research/gamenative/06-privacy-and-uploads.md:22: "the container's whole configuration (Wine, FEX, driver, DXVK and VKD3D versions, environment variables)".
- 06:68: "Everything in section 1 is also kept on the phone, one file per run, and **Export last run metrics** (the game's menu) writes the newest one".

**Caveats, unread [inferred]:**
- whether a session that never drew a game frame records a useful refresh rate;
- whether a custom game, such as the probe, offers the export;
- whether the file names Use Adrenotools Turnip.

**Fix.**
- O16.4's Needs becomes: "phone, 2 minutes, for a first reading; a cool-start session for the start state".
- O17.10's method: first Export last run metrics and Export config on GTA V Legacy (and on the probe if offered), then fill the gaps by hand.
- B16.6 also prints the container part (Display Server, Use Adrenotools Turnip, FEX preset and version, Steam Type, Environment).
- Remove build_fingerprint before anything is committed (CLAUDE.md).

### 4. Two app-wide switches change what runs, and the baseline list misses them (C17.7, L17.14). High

**What is wrong.** C17.7 keeps Power Control, Optimize, Get AI help, GNAudio, frame generation and DXVK changes out of baselines, but not the two switches that change what runs at each launch:
- **Upload FEX code maps** turns FEX's code-map capture on at every launch.
- **Upload shader caches** downloads and replays a shared pipeline pool before a launch ("Preparing shaders"), for that game and that DXVK or VKD3D version.

L17.14 says turning the FEX switch off "costs only the code caches", but it also stops the capture.

The owner has an open privacy decision on both (STATE, open item 12), so a change in the middle of a series would change FEX's work, or the stutter, between arms. A DXVK arm also swaps which shared pool is replayed. The replay also runs before the measured minutes, adding work, and most likely heat, before the start [inferred].

**Evidence.**
- D13.53: GameNative "sets `FEX_ENABLECODECACHINGWIP=1`, FEX's code-map capture, whatever the container says, when Settings › Emulation › Upload FEX code maps is on".
- gamenative/06:47: "before a launch GameNative downloads and replays the shared pool for that game and that DXVK/VKD3D version ("Preparing shaders")".
- 06:37: in 1.4.2 "the server's reply can set FEX capture options for the next launches".

**Fix.**
- Settle open item 12's upload choices before the first baseline and hold them for the series.
- Add both switches to C17.7, and to each run's notes.
- Reword L17.14: "off stops the uploads, the capture at every launch (D13.53) and the code caches".
- The F7 app starts with the FEX upload off (patch 0003): one more reason its runs differ from the official app's (L16.10).

### 5. The kit's own launch breaks O17.5's method and can spoil O17.6 (O17.5, O17.6). High

**What is wrong.**
- O17.5 says "One arm per cool start with f7 ab gtav-legacy NAME".
- But the sync, fast-yield and fex-cache arms are environment arms. A kit launch with one replaces the container's typed variables with GameNative's defaults plus that one variable, so arm B also loses STEAMHOST_LAUNCH_PARAMS and anything else typed there.
- Every kit launch from this path also sets Turnip Gen8 V30 for that start, so a kit-launched driver arm would measure V30 (O17.6).

**Evidence.**
- kit/f7kit/manifest.py:161–162: `if env: cfg["envVars"] = merge_env(GAMENATIVE_DEFAULT_ENV, env)`.
- kit/manifests/gtav-legacy.json, driver_order_note: "every launch the kit makes from this path (f7 ab, f7 repeat, f7 bench --launch) sets graphicsDriverVersion Turnip Gen8 V30".
- STATE.md, Kit: "start driver and env arms by hand (chain D8.47, L8.19)".

**Fix.**
- O17.5: type the arm's variable in Edit container › Environment by hand, then run f7 ab or f7 repeat with --no-launch.
- O17.6: add "never a kit launch for a driver arm".

### 6. O17.9's expectation contradicts D16.33 (O17.9; kit/f7kit/doctor.py:187–189). Medium

**What is wrong.**
- O17.9 expects the SDK "may not start, since the official app does not declare the SDK's library (D16.33)".
- But D16.33 itself says a target-28 app needs no declaration, and both official APKs target SDK 28 (D16.47).
- The kit's doctor repeats the error.

**Evidence.**
- D16.33: "a target-28 app needs no declaration (D4.13)".
- research/fps/02-fold-7-heat-power-and-samsung-limits.md:45: "Its "Standard" APK targets SDK 28, where no manifest declaration is needed".
- doctor.py:188: "GameNative's power control can use it if the app declares it (kit patch 0002)".

**Fix.**
- O17.9: "It most likely starts in the official app, which needs no declaration at target 28. Whether Samsung honours a third-party app's levels is the open part (D17.45), and 'initialized successfully' shows only that nothing threw (D16.33)."
- Doctor: say that the declaration matters only for builds that target Android 12 or later (the Play build and the F7 app).

### 7. O16.1 cannot show patch 0001's ladder line as written (O16.1, B16.2, B16.8). Medium

**What is wrong.**
- Patch 0001's `cap:ladder` line comes from the adaptive-cap controller.
- That controller runs only with **Automatic FPS reduction** on and a Target FPS set, and on a Fold 7 the reduction starts off (D17.27).
- The expected `rungs=[40,30,24,20]` also needs Target FPS 40 with the panel read at 120 Hz (D16.32).
- Whether the switch even shows on a Fold 7 when Samsung's SDK does not start is unverified.

**Evidence.**
- Patch 0001:66–67: the ladder is logged inside the controller's cycle (`if (cap.ladderBuilds != loggedLadderBuild)`).
- gtav-gamenative-state.verify.md:34: "PowerManager.autoStart starts it when `currentProfile.adaptiveFpsCapEnabled` is true … Whether the UI shows the switch when the driver is the no-op one was not verified".
- FPS 04:45: "Whether its switch shows on a Fold 7 was not verified."

**Fix.**
- O16.1's method in the F7 app:
  1. Quick Menu › Performance HUD › Target FPS 40.
  2. Quick Menu › Power Control › Automatic FPS reduction on.
  3. `adb logcat -s PowerTuner`.
- Expect the ladder line at 120 Hz.
- If the switch is missing, patch 0001 cannot be tested on this phone.

### 8. Test 6 reads success from silence (D16.24, L16.4, C16.3). Medium

**What is wrong.**
- Two of test 6's three strings, "Found no drivers" and "libvulkan_wrapper.so", come from the Vulkan loader inside the game's process, not from the app.
- The sources disagree on whether that output reaches logcat. If it does not, "no hit" would pass a failed driver load.

**Evidence.**
- gamenative/04-features-and-settings.md:108: GameNative keeps that output in `wine_debug.log` "only in a debug run or with Settings › Debug › **Enable Wine Debug Logs**".
- kit/f7kit/winediag.py:7: GameNative copies the game's output to logcat "under the tag ProcessOutput".
- The failing log the fork saw: horizon.verify.md:67, "loader_icd_scan: Failed loading library … libvulkan_wrapper.so".
- research/adreno-830/README.md:846 greps logcat only.

**Fix.**
- For the F7 app's first start, turn on Enable Wine Debug Logs.
- Grep logcat *and* the F7 app's `wine_debug.log`.
- Require a positive mark too: the DirectX 12 probe run in the F7 app with the same adapter line and 11,327 MB heap as in the official app (D12.56).
- Do the same after any update that brings new wrapper archives (L16.19).

### 9. D16.36 says patch 0005 acts for Steam Type Normal only. Medium

**What is wrong.** Its code acts whenever real Steam runs without the headless host, which Light and Ultra Light also do. The kit README and D8.36 were corrected on 3 Dec; D16.36 was not. The patch's own message still says "With Steam Type Normal" (0005:7).

**Evidence.**
- 0005:65: `fullClient = container.isLaunchRealSteam && !container.isLaunchHeadlessSteam`.
- kit/gamenative/README.md:13: "With *Steam Type* Normal, Light or Ultra Light (all three start Valve's full client; *corrected 3 Dec 2026*, chain D8.36: this said Normal only)".

**Fix.**
- D16.36: "for Valve's full client (Steam Type Normal, Light or Ultra Light)".
- Correct the commit message at 0005's next rebuild.

### 10. The kit cannot tell one 1.4.2 build from another (L16.21, C16.10). Medium

**What is wrong.**
- L16.21 says a 1.4.2 result names the APK's SHA-256, because one file name has held three builds.
- The doctor records only versionName.
- The release watch never re-reports a tag it has seen, and skips prereleases unless asked.

**Evidence.**
- doctor.py:200: `dumpsys package … | grep -m 1 versionName`.
- kit/f7kit/watch.py:136: `if rel["tag"] in seen: continue`.
- D16.46: "this tag was pushed three times".

**Fix.**
- Doctor: run `pm path`, then `sha256sum` the base.apk, for app.gamenative and for app.gamenative.f7 (its app list lacks the F7 build, D16.42).
- Watch: key GameNative's prerelease on the tag plus its commit.

### 11. The stored doctor session already answers part of O17.9 (D16.42). Medium

**What is wrong.**
- D16.42 says none of the doctor's Samsung SDK, game-mode and hint checks has a recorded result.
- But the 2 Dec doctor session on the Chromebook (STATE, open item 1) holds their raw output:
  - whether `libperfsdk.performance.samsung.so` is in `/system/lib64` and listed in `/system/etc/public.libraries*.txt`;
  - the game modes Android gives app.gamenative;
  - whether the hint service has sessions.
- The name has the form Android requires for a partner library a newer-target app may declare (`lib<name>.<company>.so`) [doc: Android's public-libraries rule, from memory], so the listing is the right check.

**Evidence.** doctor.py:44–45 and :50–51 (the probes).

**Fix.** Read the three entries during STATE item 1's look and record them under D16.42. A missing library settles O17.9 before any game start.

### 12. L16.10: the F7 app most likely escapes the large-screen rules. Medium

**What is wrong.**
- L16.10 says Android 16's resizability rules reach the F7 app (target 36).
- Android 16 exempts apps that declare the game category, and GameNative's manifest does [doc, from memory; about 80% sure].
- The rest of L16.10 (W^X; 0002 live; runs that do not compare with the official app's) stands.

**Evidence.** The context lines of kit/gamenative/patches/0002: `android:appCategory="game"`.

**Fix.** Drop the resizability clause from L16.10, or mark it unlikely.

### 13. Smaller items. Low

Each is wording or a detail; none changes a decision.

| Line or file | Problem | Evidence | Fix |
|---|---|---|---|
| D16.45 | It keeps "only #2542" after its source was widened | Adreno README §8.4: "what may be of use is #2542 (a USB drive), the anti-cheat switch (a slower fallback) and, untested, that upscaler" | Copy that wording |
| D17.6 | V38's 128-wide waves are labelled [inferred]; the source now has [doc] | Adreno README §3.2; D17.39 | [doc], with the zip's identity [inferred] |
| D17.44 | It drops the condition on Import config | gamenative/04:112: "when the GPU matches exactly" | Add the condition |
| D17.1's source | It cites gamenative/02, which still says BCn is decoded "on the GPU ("compute")" (02:40, :90). The chain follows the code, not the report | translation-layers check :53, :147: auto turns emulation off on Turnip | Add a correction note to report 02 |
| S17.28 | "Settings › Debug › View game debug log" | No repository source names it | Source it, or mark it unverified |
| S17.31 | "Edit container › General › Faster loading…" | gamenative/04:73 names no place for it | Source it, or mark it unverified |
| O16.5 | It predicts nothing ("Unknown") | D16.50: #2520 repacked all five archives the same way, and its Odin 3 check loaded V30 through 'wrapper' | Lean: the entry most likely exists and is harmless on Adreno [inferred] |
| O17.2 | It repeats O16.4 with a firmer expectation | — | Merge it into O16.4 |
| O17.8 | It expects the USB install to work, without the drive's mount | gamenative/04:72: "mounted without permission to run programs from it" | Add that; how a game runs from the drive stays untested |
| D17.16 | It lacks a caveat | Adreno README:280: Vulkan Version "becomes 1.3.0" if the background query has not finished | Add the caveat |
| D16.28, D16.30 | [F7] marks crowd statistics and a carrier SM-F966U's property dump | The chain's own rule allows [F7] when the line says whose; this audit's rule keeps [F7] for the owner's phone | The owner's call |
| Legacy manifest, cores arm | Its note asks to "read the cpufreq numbering before trusting cpu2-7". The doctor has (STATE): cpu0–5 are one 3,532 MHz cluster and cpu6–7 the 4,473 MHz pair | gtav-legacy.json | Arm B keeps both fast cores and four of the six others; there are no little cores to free |

## Every data line

| ID | Verdict | Note |
|---|---|---|
| D16.1 | Match | STATE, doctor line; GameNative 01, "The answer first" |
| D16.2 | Match | GameNative 01 §1; sources.md tags |
| D16.3 | Match | GameNative 01 §3; Wine and Proton README §3 |
| D16.4 | Match | Replaced part marked; Wine and Proton 02 §18 |
| D16.5 | Match | GameNative 01 §3; Wine and Proton 02 §4; FPS Android 17 notes rows 16–18 |
| D16.6 | Match | GameNative 01 §4 |
| D16.7 | Match | GameNative 01 §3; Wine and Proton 02 §2 |
| D16.8 | Match | GameNative 01 §2; FPS 04 §1; FPS check finding 3 |
| D16.9 | Match | GameNative 01 §2 |
| D16.10 | Match | GameNative 01 §3 |
| D16.11 | Match | Partly replaced, marked; the workflow's labels (lines 15–28) |
| D16.12 | Match | GameNative 02, answer, §2, §4 |
| D16.13 | Match | GameNative 02 §1; ecosystem check Q1 |
| D16.14 | Match | Adreno §3.4; GameNative 02 §2 |
| D16.15 | Match | Adreno §4.2 |
| D16.16 | Match | Adreno §4.2 |
| D16.17 | Match | Wine and Proton 03 |
| D16.18 | Match | DXVK 20 §1, §3, §8 |
| D16.19 | Match | custom-drivers check, custom-drivers-53 |
| D16.20 | Match | Adreno §3.4; ecosystem check Q1 |
| D16.21 | Match | Adreno §4.1; probe file |
| D16.22 | Match | Adreno §4.1, §11; translation-layers check |
| D16.23 | Match | horizon check item 2; Adreno §3.4, §8.6 |
| D16.24 | Match | Adreno README:843–846 (see finding 8) |
| D16.25 | Match | GameNative 06 §1 |
| D16.26 | Match | GameNative 06:68; 08 step 2 |
| D16.27 | Match | Probe file, 180 frames in 3.00 s |
| D16.28 | Minor drift | Figures match 04 §9; [F7] is crowd telemetry (label) |
| D16.29 | Match | Firmware 02 §2.8 (wording: expert review) |
| D16.30 | Minor drift | Facts match firmware 04 §4.4, 05 §5.1, 02 §2.6; [F7] is a carrier phone's dump |
| D16.31 | Match | Workflow lines 23, 66–68; FULL-STEAM.md:66 |
| D16.32 | Match | Patch 0001's constants and log line |
| D16.33 | Match | FPS check findings 6–7 (firmware 04 §4.5 disagrees: outside scope) |
| D16.34 | Match | Patches 0003, 0004 |
| D16.35 | Match | GameNative 01 §4; STATE |
| D16.36 | Mismatch | "Normal only" (finding 9) |
| D16.37 | Match | kit README, "How they were checked" |
| D16.38 | Match | FULL-STEAM status; GameNative 01 §4 |
| D16.39 | Match | kit README, "Build" |
| D16.40 | Match | kit README |
| D16.41 | Match | FULL-STEAM, logging run |
| D16.42 | Match | doctor.py; results exist unread (finding 11) |
| D16.43 | Match | projects.json; Turnip 07; Wine and Proton README §2 |
| D16.44 | Match | Wine and Proton README §1 |
| D16.45 | Minor drift | Source widened (finding 13) |
| D16.46 | Match | Against the repository's quotes; the web part is not re-checkable offline |
| D16.47 | Match | Against the repository's quotes; the APK reads are not repeatable offline |
| D16.48 | Match | Code not re-checkable offline; the Room rule it states is right |
| D16.49 | Match | GameNative 01 §3, 05 |
| D16.50 | Match | FPS Android 17 notes, table A and row 18 [8E] |
| D17.1 | Minor drift | Disagrees with cited 02:40; agrees with the code (finding 13) |
| D17.2 | Match | GameNative 02 §2 |
| D17.3 | Match | GameNative 02 §2; DXVK 20 §1 |
| D17.4 | Match | Replaced parts marked; GameNative 03 §4–5 |
| D17.5 | Match | Adreno §3.4; GameNative 03 §1 |
| D17.6 | Minor drift | Label behind its source (finding 13) |
| D17.7 | Match | Partly replaced, marked; Adreno §3.4; Turnip 02 §3.4 |
| D17.8 | Match | Adreno §10.2; DXVK 13 §2 |
| D17.9 | Match | Turnip 02 §3.4; Adreno §3.5 (they disagree on noconform: outside scope) |
| D17.10 | Match | Probe file |
| D17.11 | Match | ENHANCED.md, device result |
| D17.12 | Match | Adreno §4.1; translation-layers check |
| D17.13 | Match | ENHANCED.md, "What is known"; Adreno §4.1 |
| D17.14 | Match | Adreno §4.1 |
| D17.15 | Match | Silicon check; Adreno §9.2 |
| D17.16 | Match | Adreno §3.4, §4.1 (one caveat missing: finding 13) |
| D17.17 | Match | DXVK 20 §4; DXVK 13 §1 |
| D17.18 | Match | Replaced, marked |
| D17.19 | Match | DXVK 19 §3; Adreno §4.2 |
| D17.20 | Match | DXVK 20 §9; F7 Wine patch 0011 |
| D17.21 | Match | GameNative 03 §3; firmware 04 §4.2 |
| D17.22 | Match | Partly replaced, marked |
| D17.23 | Match | Wine and Proton 02 §3 |
| D17.24 | Match | GameNative 05 §2 |
| D17.25 | Match | GameNative 02 §3; 04 §1 |
| D17.26 | Match | GameNative 04 §2 |
| D17.27 | Match | GameNative 02 §4; 04 §2; FPS 04 §4 |
| D17.28 | Match | GameNative 06 §2 |
| D17.29 | Match | GameNative 02:11; ecosystem check Q1 |
| D17.30 | Match | GameNative 04 §6 |
| D17.31 | Match | STATE |
| D17.32 | Match | gtav-legacy.json |
| D17.33 | Match | ENHANCED.md step 5 |
| D17.34 | Match | GameNative 08 step 5 |
| D17.35 | Match | Adreno §4.2, §10.6 ([inferred], as labelled) |
| D17.36 | Match | Wine and Proton README §1; STATE |
| D17.37 | Match | Vulkan 07 §7 |
| D17.38 | Not checkable offline | Counts read in manifest.json; no repository quote |
| D17.39 | Match | GameNative 03, "Added 3 Dec" |
| D17.40 | Match | GameNative 03, "Added 3 Dec" |
| D17.41 | Match | GameNative 03; Adreno §3.2; Turnip 03 §1 |
| D17.42 | Match | GameNative 04:108 |
| D17.43 | Match | GameNative 04:109 |
| D17.44 | Minor drift | Condition dropped (finding 13) |
| D17.45 | Match | FPS 02:45 |

## Logic and conclusions

I checked 54 lines: L16.1–L16.21, C16.1–C16.11, L17.1–L17.14 and C17.1–C17.8. No line rests on circular grounds. Lines that rest on replaced data name the replacement. The problem lines:

| Line | Problem | Change |
|---|---|---|
| L16.4 | It counts an F7 result only once test 6 shows none of its lines. Silence is weak evidence while two of the strings may never reach logcat (finding 8). | Add the debug-log step and a positive mark |
| L16.10 | "the inner screen's resizability rules reach it [inferred]": the game category is most likely exempt (finding 12) | Drop the clause, or mark it unlikely |
| L17.1 | "they are Enhanced's tested base". This holds only if Auto-apply known config leaves Enhanced's container alone at its first launch, and D17.29 is not among its grounds (finding 1). | Add the condition |
| L17.14 | "off costs only the code caches": off also stops FEX's capture at every launch (D13.53) (finding 4) | Reword |
| C17.1 | "Both GTA V containers start from GameNative's graphics defaults" claims more than its grounds for Legacy, where X11 was tried and its put-back is unrecorded (finding 2). Its status rightly covers the launcher result, not the container. | Limit it to the probe until O17.10 is read |
| C17.7 | The baseline list omits Upload FEX code maps and Upload shader caches (finding 4) | Add both |

## Preparedness: settings, builds, open items

**Settings (42 lines).**
- Menu paths: 40 of the 42 are backed by a source, including the 1.4.2 regrouping note (Advanced, Display). S17.28 and S17.31 have no source (finding 13).
- Missing lines:
  - Legacy's play state, Steam Type among it (finding 2);
  - Auto-apply known config off before Enhanced's first launch (finding 1).
- States:
  - S17.6 should read "unknown for Legacy" (finding 2);
  - S17.25 needs a note that Automatic FPS reduction may not show on a Fold 7 (FPS 04:45). The plan keeps it off, so this matters only for testing patch 0001.

**Builds (17 lines).**
- B16.2 and B16.8 prove 0001 by a log line that needs finding 7's steps.
- B16.5 should also search `wine_debug.log`.
- B16.6 should print the container part and use the start headroom, which the session record holds (gamenative/06:24: "thermal status, headroom, peak"). It would then give GameNative runs the same 0.70 start rule as `f7 heat check`.
- The rest are well grounded.

**Open items (16).**

| ID | Prediction with a reason | Method the owner can follow | The kit captures what it needs | Verdict |
|---|---|---|---|---|
| O16.1 | Yes, weakly (D16.23, D16.50) | Missing the Target FPS and reduction steps (finding 7) and the debug-log step (finding 8) | `winediag collect --gn-package app.gamenative.f7` keeps logcat; nothing pulls the F7 app's `wine_debug.log`; B16.5 unbuilt | Fix the method |
| O16.2 | Yes; the first half failed and is marked | Yes | No: the doctor records versionName, not the hash (finding 10) | Kit gap |
| O16.3 | Yes (D16.35) | Yes, one workflow run | CI log | Ready |
| O16.4 | Yes (D16.27, D7.27) | Yes, but its needs are too strict (finding 3) | No reader yet (B16.6) | Can start today |
| O16.5 | No ("Unknown") | Yes, on the Chromebook | Nothing needed | Add a lean (finding 13) |
| O16.6 | Yes (D16.31) | Yes | Nothing needed | Ready |
| O17.1 | Yes (L17.9) | Yes, by hand. A kit launch sets 1280x720 (the manifest's container), so start the 1280x960 arm by hand | f7 bench without --launch | Add the note |
| O17.2 | Yes | Yes | No reader | Merge into O16.4 |
| O17.3 | Recorded; partly failed, marked | Yes | Probe file | Ready |
| O17.4 | Yes (D7.6, D7.17) | Yes, judged by hand (L7.28) | f7 ab | Ready |
| O17.5 | Yes | No: the kit's launch changes more than the arm (finding 5) | f7 ab --no-launch | Fix the method |
| O17.6 | Yes (D7.5) | Yes, by hand | f7 bench without --launch | Add "never a kit launch" |
| O17.7 | Yes (D7.5, D11.37) | Needs B17.1 or B17.2 | — | Ready once built |
| O17.8 | Yes | Yes | — | Add the no-exec mount |
| O17.9 | Its reason is wrong (finding 6) | Yes | The stored doctor session answers half (finding 11) | Fix the reason |
| O17.10 | Wrong for Legacy (finding 2) | Yes, about 5 minutes; the run file and Export config are faster (finding 3) | None; B16.6 could | Widen it |

## Coverage: what the sources hold that the chain lacks

**Missing from the chain**

The container's state:
- **The reset list for play.** research/fps/04-gta-v-in-gamenative.md:49 lists FEXCore Preset Intermediate, Display Server Gamescope, Wine debug logs off and no WINEDEBUG. Link 17 has none of these for Legacy.
  - The same line's "set the Wine version back to proton-11.0-2-arm64ec-13" and "delete `STEAMHOST_LAUNCH_PARAMS`" are overtaken by the newer S17.14 and S17.18. FPS 04 needs a correction note there.
- **Steam Type.** FULL-STEAM.md:74 says to set Steam Type back to Headless after the full-client work. No setting line in link 17 carries Steam Type.
- **Old containers.** FPS 04:38 and the FPS notes' claim 12: containers saved before the Display Server setting existed stay on X11.
- **What a known config can bring.** FPS 04:43: GameNative's own choice for GTA V on another handheld was Box64 with an x86-64 Proton [other].

App-wide switches and records:
- **Shared shader caches.** gamenative/04:45 and 06:47: "Preparing shaders" before a launch, per game and per DXVK or VKD3D version. The chain has no line on it.
- **Server-set capture.** gamenative/06:37: in 1.4.2 GameNative's server can set FEX capture options for later launches, and ask for one session without code caches (#2552).
- **Headroom in the run file.** gamenative/06:24: the session record includes headroom and its peak, which B16.6 can use.

Tools in the app:
- **Limiting factor.** gamenative/04:35 and the FPS notes' claim 21: Quick Menu › Performance HUD shows a **Limiting factor** (CPU, GPU or heat; #2315, #2434). It is a free, no-adb check of O17.6's "paced by its main thread" expectation. It is GameNative's own estimate, not a profiler [inferred].
- **The adaptive cap and Power Control.** gtav-gamenative-state.verify.md:34 and FPS 04:45: the adaptive cap does not need Power Control, but its switch may not show on a Fold 7 (finding 7).
- **USB drives.** gamenative/04:72: a USB drive is mounted without permission to run programs from it.

**Contradictions and stale lines**
- **Samsung's library name.** firmware 04 §4.5 says Samsung Developers names `libperfsdk.performance.samsung.so`. D16.33 and the FPS check (finding 6) say no public source does. One of the two needs fixing.
- **BCn decoding.** gamenative/02:40 and :90 (BCn decoded on the GPU) are stale against the code. The chain follows the code.
- **Switch name.** gamenative/08:19 names the official app's switch "Upload FEX code data", which is 1.4.2's name; 1.4.1 calls it "Upload FEX code maps".
- **[F7] labels.** gamenative/README.md:40 defines [F7] to include GameNative's crowd statistics for Fold 7 phones, which is where D16.28's label comes from.
- **Nothing contradicts STATE except** O17.5, against STATE's Kit line (finding 5).

## Expert review

**(a) Wrong or outdated claims**
1. **L16.10, about 80% sure:** the game category exempts an app from Android 16's large-screen rules, and GameNative declares it (finding 12).
2. **O17.9 and doctor.py:188, high confidence:** an app targeting SDK 30 or lower needs no `<uses-native-library>`. Android's own text, quoted in the FPS check (finding 5), says so (finding 6).
3. **D16.29, about 75% sure.** "so JITs map anonymous or memfd memory" reads as if W^X forced that; JITs work that way at every target.
   - What W^X takes from a target-29+ app is `execve` of files in its own data folder.
   - Mapping such a file executable (dlopen, or a start through the system linker) still works.
   - That is how a target-36 build such as the F7 app can still start Wine at all.
   - It changes no decision.
4. **noconform, about 75% sure.** Adreno README §3.5 and Vulkan 07 §7 call `noconform` "not an upstream name". Upstream Turnip's debug table did have it, gating multiview on GPUs without hardware multiview, as Turnip 02 §3.4 says. Its removal in Mesa 26.3 is beyond what I can check (outside scope; the line is below).
5. **Beyond what I can check:** everything about GameNative 1.4.x and its pull requests, Turnip Gen8 V30 and V38, and Mesa 26.x–27.0 is after mid-2026. I checked those lines only against the repository's own quotes.

**(b) Missing considerations that would change a decision, a test or a setting**
1. **Known configs at a Steam game's first launch** (finding 1): the single largest risk to Enhanced's first start being the run the probe predicted.
2. **Containers keep every edit and have no undo.** This is the Winlator lineage's nature.
   - Use the game's menu › Export config at the start of each series and after any diagnosis, as the record and as the way back. Compare the files between runs.
   - This is the only no-root view of a container besides the run file (findings 2, 3).
3. **Steam Type during play** (finding 2). The full client and its web helpers under FEX are a CPU and memory load a headless baseline does not have [inferred].
4. **App-wide switches as hidden variables** (finding 4), including the shared shader pool that changes with each DXVK arm.
5. **A positive mark for driver loading** instead of silence (finding 8). The probe's adapter line and heap size already tell Turnip from the system driver (D12.56).

**(c) Ratings**
- **Depth 4.** The lines go to the code at pinned commits, with line numbers:
  - defaults by GPU name (D16.13);
  - the launch-time variable edits (D17.7, D17.8);
  - the log and Gamescope paths (D17.42, D17.43);
  - the one-way database and same-versionCode install logic (D16.47, D16.48, L16.21);
  - the binning and LRZ trace (D17.40, D17.41, L17.2).

  Not 5: the first-launch known config and the app-wide switches were not followed through to the runs (S17.30, C17.7).
- **Accuracy 4.** 87 of 95 data lines match. Against that stand one mismatch (D16.36), four small drifts, two label calls, and two wrong inferences (L16.10, O17.9's reason).
- **Extensiveness 4.** Builds, defaults, uploads, the five patches, the workflow, signing, settings and open items are all there: 95 data, 42 setting, 17 build and 16 open-item lines. Missing: Steam Type and Legacy's play state, the shared shader cache, the Limiting factor, and the drive's no-exec mount.
- **Thoroughness 3.** Every line was checked at its sources on 3 Dec, and the disagreements are written down. But four open items are not ready to run as written (O16.1, O17.5, O17.9, O17.10), test 6 trusts silence, and the container changes recorded on 1–3 Dec never reached S17.6 or C17.1.

## Fix queue

| Where | Change | Evidence |
|---|---|---|
| chain/17, new S line; kit/wine/ENHANCED.md step 4; L17.1 | Auto-apply known config off before Enhanced's first launch, or a check of the container after it; add D17.29 to L17.1 | gamenative/02:11; FPS 04:43; D17.29 |
| chain/17: S17.6, C17.1, a new "Legacy's play state" line, O17.10 | S17.6: Gamescope "for the probe; unknown for Legacy". Add the reset list. O17.10 reads Display Server, FEXCore Preset, Steam Type, Environment and Wine debug logs | kit/gamenative/README.md:111; FULL-STEAM.md:46, :70, :74; kit/wine/README.md:37; FPS 04:38 |
| chain/16 O16.4; chain/17 O17.10; B16.6 | First reading from Export last run metrics and Export config now; B16.6 prints the container part and the start headroom | gamenative/06:22, :24, :68; D17.44 |
| chain/17 C17.7, L17.14; STATE item 12 | Add both upload switches to the baseline list; decide them before the first baseline; reword L17.14 | D13.53; gamenative/06:37, :47 |
| chain/17 O17.5, O17.6 | Type env arms by hand, then f7 ab or repeat with --no-launch; never a kit launch for a driver arm | manifest.py:161–162; gtav-legacy.json driver_order_note; STATE, Kit |
| chain/17 O17.9; doctor.py:187–189 | Expect a start in the official app; the declaration matters only for newer-target builds | D16.33; FPS 02:45 |
| chain/16 O16.1, B16.2, B16.8 | Target FPS 40 and Automatic FPS reduction on before reading `cap:ladder`; the switch may be missing on a Fold 7 | 0001:66–67; FPS check :34; FPS 04:45 |
| chain/16 D16.24, L16.4, C16.3; Adreno README:843–846 | Wine debug logs on for the first start; grep logcat and wine_debug.log; require the probe's adapter line and heap | gamenative/04:108; winediag.py:7; horizon check :67 |
| chain/16 D16.36; 0005's message | "Normal, Light or Ultra Light" | 0005:65; kit/gamenative/README.md:13; D8.36 |
| doctor.py; watch.py | Record each GameNative APK's SHA-256, the F7 build included; report a moved prerelease tag | doctor.py:200; watch.py:136; D16.46 |
| chain/16 D16.42 | Record the 2 Dec doctor session's Samsung SDK, game-mode and hint results | doctor.py:44–51; STATE item 1 |
| chain/16 L16.10 | Drop or soften the resizability clause | 0002's context, `android:appCategory="game"` |
| chain/16 D16.45; chain/17 D17.6, D17.44, D17.16 | Wording, label and caveat fixes of finding 13 | Adreno §8.4, §3.2, README:280; gamenative/04:112 |
| research/gamenative/02:40, :90 | Correction note: auto BCn turns emulation off on Turnip | translation-layers check :53, :147 |
| research/fps/04-gta-v-in-gamenative.md:49 | Correction note: Legacy keeps 7013 and the launcher variable; the rest of the list stands | chain S17.14, S17.18 |
| research/gamenative/08-action-plan.md:19 | Use 1.4.1's switch name for the official app | D17.28 |
| chain/17 S17.28, S17.31; chain/16 O16.5; chain/17 O17.2, O17.8 | Source or mark the two paths; give O16.5 a lean; merge O17.2 into O16.4; add the no-exec mount to O17.8 | finding 13 |

## Outside my scope

- **noconform.** Adreno README §3.5 and Vulkan 07 §7 call `noconform` "not an upstream name"; Turnip 02 §3.4 says Mesa removed it in 26.3. One of them is wrong (links 11–12).
- **Samsung's library name.** Firmware 04 §4.5 says Samsung Developers names `libperfsdk.performance.samsung.so`; the FPS check's finding 6 says no public source does (link 10).
- **Large-screen exemption.** Firmware 02 §2.6 states Android 16's large-screen rule without its game exemption (link 10).
- **A Geekbench label.** Firmware 04 §4.2 labels a Geekbench SM-F966U1 entry [F7]; it is not the owner's phone (link 10).
- **Doctor's Android 17 warning.** It keys on the API level, while the FPS Android 17 notes (line 163) put the trigger in the base build (`ro.build.id`) (link 12, kit).
- **A release date.** Adreno README:281 dates v1.4.0 to 6 November, while the tag is of 5 Nov: a release date against a tag date, harmless (link 12).
