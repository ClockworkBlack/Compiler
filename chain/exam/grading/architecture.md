# Grading key: software architecture of the project: what to build and what not (`architecture`)

**For graders only.** An answerer must not read this file. The must-have points are the examiner's of 3 December 2026; where the grader found the examiner wrong or out of date, the note is in the section of the grader's notes and wins over the point it names; points that newer evidence overturned are marked in the last section, "Marked 5 December 2026", which wins too. Check every point again at its sources before you grade: newer evidence wins (CLAUDE.md).

Questions: [questions.md](../questions.md), section 12. What the examiner read: research/11-claude-fact-check-of-gemini-f7rk-unified.md, research/13-banana-native/design-patterns-and-engines/README.md, research/STATE.md (decisions).

**Score on 3 December 2026:** 0 correct, 4 partly of 4.

**Score on 5 December 2026:** first set 1 correct, 3 partly of 4; fresh set 1 partly of 1

**Score on 8 December 2026:** first set 1 correct, 3 partly of 4; fresh set 1 partly of 1

## Q1 (mechanism)

Banana Native F7 is a second app installed beside the official one. Why could it run Ocarina from the official app's exported pack with no new Prepare, yet its first save load on 1 December froze for tens of seconds and was closed by Android? And why did build 4 reach thermal status 2 on 2 December while still at the title screen? Trace both to how the app and its data are split, with the numbers, and say what rule follows for testing and for updates.

**Must have:**

1. The pack fits because no input of either pack key changed: F7 changes only inputs the keys don't read, CI compares all 39 pack-key inputs with the official v0.3.54 APK, and the packer libraries are copied byte for byte. So the imported 42,848-shader library loaded with no Prepare [F7].
2. The Vulkan pipeline cache belongs to one app (its private storage) and one driver, and Export pack does not carry it. A side-by-side app, a new install or a new driver therefore starts with it empty.
3. The 1 Dec cost [F7]: 2,545 draws and 155 misses, built on the frame path at 60-320 ms each; frames of 7.7 s and 35.7 s; 1,554 MiB available and 2,324 MiB of the game in swap. Android closed the app for memory; it did not crash.
4. The 2 Dec heat [F7]: 3,469 prewarm keys. The compile thread took 66 of the first 147 CPU-seconds (45 %; 29 % on 1 Dec), and status 2 came at 122 s at the title. The start was warm and plugged in, with 8 GB already in swap.
5. The fixes must sit inside the engine, since one app cannot reach another's cache: bounded waits (200 ms per draw, 100 ms per frame); patch 0003 (2,048 MB kept back, a 4,096 MB prewarm mark); PR #697 (11.2 to 4.6 s and 157 to 59 on an Odin 3 [8E]).
6. Rule: the first session on a new cache is a warm-up, never a test. Warm up at the title until 'prewarm: N of N', cool, then do run A. A same-key F7 update keeps the cache; a firmware (driver) update or a new signing key empties it.

**Sources:**

- /home/user/Compiler/banana/README.md: the pack section (code and shader keys, the pack-fit check, packer libraries copied byte for byte); Install ('Before the first save load in F7', 'From an earlier F7 build'); the patch table rows for bounded pipeline waits, 0003, #697, 0005 and 0014
- /home/user/Compiler/banana/picks.tsv: header comment (what may be taken without making the official pack stale)
- /home/user/Compiler/research/12-fold7-heat-fix/04-build-changes.md: the status table at the top (all 39 pack-key inputs checked; boot hold not taken, 3,469 prewarm keys)
- /home/user/Compiler/kit/manifests/oot-switch2.json: results, the 1 Dec Banana Native F7 entries (42,848 shaders from the imported pack; 272 pipelines and 7,379 skipped draws; first save load: 2,545 draws, 155 misses, 7.7 s and 35.7 s frames, memory) and the 2 Dec build 4 entry (start headroom 0.72, prewarm 45 %, status 2 at 122 s)
- /home/user/Compiler/research/12-fold7-heat-fix/README.md: finding 4 (29 %, 1,930 of 3,469); 01-log-analysis.md, the prewarm row
- /home/user/Compiler/research/12-fold7-heat-fix/03-runner-cool-profile.md: section 5, the one-off warm-up (the cache starts again after a driver change or a new install)
- /home/user/Compiler/research/13-banana-native/design-patterns-and-engines/01-design-patterns.md: P1, P2, P4 (first session is a warm-up), P10 (a key change forces a new install)
- /home/user/Compiler/research/STATE.md: 'The phone' (do not update: a new driver empties Banana Native's pipeline cache); the Ocarina row; open item 9 (the official app's key change)

**Graded 3 Dec:** partly; cause of the misses: chain lacks the line.

Missed:

- That CI compares all 39 pack-key inputs with the official v0.3.54 APK and copies the packer libraries from it byte for byte. The answer gives only the two keys and check_pack_fit.py.
- PR #697 is missing from the fixes inside the engine: graphics pipelines before compute ones, one long compute compile at a time, worst frame 11.2 to 4.6 s and frame-path pipelines 157 to 59 on an Odin 3 [8E]. Patch 0003 is given only by its effect, not by its 2,048 MB reserve or its 4,096 MB prewarm mark.
- The 1 Dec prewarm share (29 % of the app's CPU time by the first pause) is not given beside 2 Dec's 45 %.

The grader's fix went to links 5, 6, 18 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** partly; cause of the misses: reasoning error.

Missed:

- Point 5: the fixes that have to sit inside the engine, since one app cannot reach another's cache, with their numbers: upstream's bounded waits (a draw waits at most 200 ms, a frame's waits share 100 ms), patch 0003 (2,048 MB of MemAvailable kept back before a second compile; every prewarm thread but the first waits under 4,096 MB) and PR #697 (graphics pipelines before compute ones; on an Odin 3 [8E] the worst frame 11.2 to 4.6 s and frame-path pipelines 157 to 59). The answer cites D6.22, which holds all of it, but says only that 'later builds with the waits and #697 cut such skips' and leaves 0003 out.
- Point 3, a detail: the first save load had a 7.7 s frame before the 35.7 s one. (chain lacks the line)

The grader's fixes are staged as ED53 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: reasoning error.

Missed:

- Point 5: the fixes that have to sit inside the engine, since one app cannot reach another's cache, with their numbers: upstream's bounded waits (a draw waits at most 200 ms, a frame's waits share 100 ms), patch 0003's 2,048 MB of MemAvailable held back before compiles are counted and its 4,096 MB prewarm mark (every prewarm thread but the first waits under it), and PR #697 (graphics pipelines before compute; on an Odin 3 [8E] worst frame 11.2 to 4.6 s, frame-path pipelines 157 to 59). The answer cites D6.22, which holds all of it, but gives only 'one compile at a time under 4 GB' (third sitting with this miss).
- Point 4, a detail: the 1 Dec prewarm share, 29 % of the app's CPU time by the first pause (51.98 of 178.09 CPU-seconds; 1,930 of 3,469 pipelines made), beside 2 Dec's 45 %. (line exists but was not found)

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## Q2 (cross-discipline)

The shell is meant to carry one heat-and-frame-cap policy to GameNative F7, Banana Native F7 and Dolphin. Which parts can it apply from outside the engines without root, and which must live inside each engine? What caps and heat marks does each engine use today, and where do they disagree with each other and with the phone's evidence? Which levers are dead ends on this phone?

**Must have:**

1. The process boundary: ADPF covers only the caller's own thread group (EINVAL/EPERM). Wine and FEX are child processes, Banana's runner is a ':game' process, and no app can set another app's layer, driver or ADPF session. So the shell holds the policy and each engine applies it (GameNative F7 0001; Banana F7 0005, 0014, 0015; Dolphin's limiter). A launcher-wide ADPF governor is impossible.
2. Caps per engine: GameNative F7 uses 120 Hz divisors 60/40/30/24/20, with 40 and 24 only at a confirmed 120 Hz. The official ladder goes 60, 45, 30, 23, so use the limiter at 30 with Automatic FPS reduction off. Ocarina has only 60/30/20. Each engine must refuse or round f7.cap values.
3. Heat marks disagree and are provisional: GameNative F7 steps at 0.80; Banana F7's 0014 and 0015 use 0.85 (or status 2); the kit's start gate wants headroom 0.70 or less, battery 35 C or less, unplugged. The basis is the S25 Ultra's light and moderate lines at 0.83 and 0.90 [8E]; only the 45.0 C skin SEVERE line has been read on this phone [F7]. *(Marked 5 Dec: see the last section.)*
4. The 2 Dec start (status 0, headroom 0.72, on a cable, 8 GB in swap) passed Banana's notice silently but fails the kit's gate, and it hit status 2 at 122 s [F7]. One set of marks should come from the shell after dumpsys thermalservice is read.
5. Outside levers that work without root: explicit launches, adb or Shizuku reads, and the kit's heat check. 'cmd game' works only for apps that declare the game category: official GameNative and Banana do; the F7 builds and Dolphin are unread; its effect is unproven.
6. Dead ends: Samsung's CPU ceiling for the app, 1,996 / 1,958 MHz at status 0 [F7], which SSRM re-locks [other]; a com.tencent.ig flavour (the clamp held whatever the package [other]); onTrimMemory (not delivered since Android 14 [doc]); the Samsung Performance SDK (a 1 s hold [other], timeout 0, power control off); Keep GPU clock up (adds heat). *(Marked 5 Dec: see the last section.)*

**Sources:**

- /home/user/Compiler/research/11-claude-fact-check-of-gemini-f7rk-unified.md: section 3 rows D6a, D10a and D16b; section 4, 'Report 08 items now out of date'; section 5 (process model; how one governor serves all back ends); section 7
- /home/user/Compiler/research/13-banana-native/design-patterns-and-engines/03-launcher-and-android.md: 'Android mechanics' and 'Cross-app levers without root'
- /home/user/Compiler/research/13-banana-native/design-patterns-and-engines/04-contract-profiles-day-one.md: contract f7.launch@1 and its repository note on f7.cap
- /home/user/Compiler/kit/gamenative/README.md: patch table row 0001 (divisor ladder, step at 0.80); 'If you stay on official GameNative' (limiter 30, adaptive off, next step 23)
- /home/user/Compiler/research/fps/05-frame-pacing-frame-generation-upscaling.md: section 2 (game category; the cap and refresh table); 'What changes against the earlier reports' (60/30/20, no 24 or 15)
- /home/user/Compiler/banana/README.md: patch table rows 0005, 0014 (notice at status 2 or headroom 0.85) and 0015 (warm at status 2, headroom 0.85 or GPU cap under 85 %)
- /home/user/Compiler/kit/f7kit/heat.py: module docstring and judge() (start gate: headroom 0.70, battery 35 C, not charging, swap over 4,000 MiB)
- /home/user/Compiler/research/12-fold7-heat-fix/04-build-changes.md: section 4, 'Tuning to expect' (S25 Ultra light and moderate at 0.83 and 0.90); /home/user/Compiler/research/12-fold7-heat-fix/05-samsung-settings.md (S25 Ultra skin thresholds)
- /home/user/Compiler/kit/manifests/oot-switch2.json: results, the 2 Dec build 4 entry (start status 0, headroom 0.72, 8,036 MiB swap, status 2 at 122 s, CPU caps 1,996 / 1,958 MHz at status 0)
- /home/user/Compiler/research/STATE.md: 'The phone' (f7 doctor of 2 Dec: SEVERE 45.0 C; the CPU ceiling); open items 1 and 8; 'Decisions already made' (Keep GPU clock up off)
- /home/user/Compiler/research/fps/02-fold-7-heat-power-and-samsung-limits.md: section 3.1 (SSRM on a Tab S8 Ultra) and section 4 (Samsung Performance SDK)
- /home/user/Compiler/README.md: corrections log rows 'A frame cap that steps down at thermal headroom 0.85' and 'The Switch 2 runner accepts caps of 60/30/20/15'

**Graded 3 Dec:** partly; cause of the misses: chain lacks the line.

Missed:

- The process model behind 'inside each engine' is missing. Wine and FEX are GameNative's child processes, and the runner is its own ':game' process (ADPF refuses other threads with EINVAL or EPERM), so report 08's launcher-wide ADPF governor is impossible. The answer gives only the thread rule.
- The Samsung Performance SDK is not listed as a dead end. On a Galaxy Z Fold 8 Ultra, Samsung held a request for at most 1 s and no frame-rate gain was measured [other]. GameNative sends timeout 0 and starts with Power Control off on a Fold 7 [doc]. The answer names only Power Control's heat.
- Which apps cmd game accepts: official GameNative and Banana Native declare the game category [doc], and the F7 builds do only by the repository's parse. The answer says only 'apps Android treats as games' and 'most likely refused for Dolphin'.

The grader's fix went to links 4, 11, 17, 18 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** partly; cause of the misses: reasoning error.

Missed:

- Point 1, the process model: Wine and FEX run as GameNative's child processes and the Switch 2 runner has its own ':game' process, so an ADPF session made in an app's main process cannot hold the game's threads and no launcher-wide governor (report 08's) can exist. The answer cites D4.11, which says so, for the thread rule only.
- Point 4: build 4's 2 Dec start (status 0, headroom 0.72, on a USB cable, 8,036 MiB in swap) passed Banana Native F7's 0014 notice silently, failed the kit's start check and reached status 2 at 122 s: the phone's own evidence that the engines' marks and the kit's gate disagree, and why one set of marks should come from the shell. (line exists but was not found)
- Point 6, two dead ends: onTrimMemory (since Android 14 nothing reaches a game in front; C4.2, B4.12 and STATE's do-not-build list) and the Samsung Performance SDK's limits as D17.45 gives them (Samsung held a request for at most 1 s on a Galaxy Z Fold 8 Ultra [other]; GameNative asks with timeout 0). The answer cites D17.45 for 'no gain' only.

The grader's fixes are staged as EC4 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- Point 1, the process model: an ADPF hint session takes only threads of the calling process (EINVAL or EPERM otherwise), Wine and FEX run as GameNative's child processes and the Switch 2 runner has its own ':game' process, so no launcher-wide governor (report 08's) can exist and each engine must hold its own session. The answer gives only 'no app can set another's ... performance-hint session' (third sitting with this miss).
- Point 2, parts: official GameNative's Automatic FPS reduction steps a 30 cap to 23 (the cap, round(3/4) and round(1/2) of it), which is why the limiter sits at 30 with Automatic FPS reduction off; 40 and 24 only once the panel reads 120 Hz; each engine must round or refuse an f7.cap it cannot hold.
- Point 6, three dead ends: a com.tencent.ig package disguise (the clamp held whatever the package [other]); an onTrimMemory profile (since Android 14 nothing reaches a game in front); the Samsung Performance SDK (held a request at most 1 s on a Galaxy Z Fold 8 Ultra [other], no frame-rate gain; GameNative asks with timeout 0 and starts with Power Control off).

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## Q3 (next build or test)

Route B for GTA V Legacy needs the project's GameNative F7 APK, the one with all five patches, including 0005's Steam manifest for the redistributables. What has to happen, and in what order, before Legacy is downloaded again inside that app? What do you expect at each gate and at the end, and why? What result would change the plan?

**Must have:**

1. Route C first (no build, about 15 min, no new app). B comes only after C fails, because the F7 app has its own private storage and Legacy (125 GB) must be downloaded again inside it.
2. Re-sign the debug-signed APK with the owner's key before the first install. Side by side as its own package, it leaves the official app and its containers untouched; a key change later would force an uninstall that deletes the F7 app's download. *(Marked 5 Dec: see the last section.)*
3. It is GameNative's modern (Play) flavour: target SDK 36, ARM64 only, while the owner runs the legacy target-28 APK. That means the W^X sandbox, the Play build's feature cuts, and patch 0002 live in it; results do not transfer one-to-one, and F7 Wine must be imported again [inferred].
4. Gate on a small game's first start: no 'Found no drivers' (Adreno test 6), and the ladder and SDK lines present. The workflow warns that games may not run right because of hard-coded /data/data/app.gamenative paths.
5. Expected: sign-in and the library work, and Show CD key finds no key (the same question as steam-cdkey's Fail). Whether 0005 skips the 114 MB redistributables download is untested. Even if the game starts, the most likely end is the same Activation Code screen, since the block is the account's missing key.
6. What changes the plan: if C works, skip B. If the driver or the small game fails, keep GTA V in the official app. If the activation screen comes back, do Rockstar's steps in Valve's client, then Steam Support, and make Enhanced (no CD key listed, probe passed) the main route. Read the moved prerelease tag before any rebuild.

**Sources:**

- /home/user/Compiler/kit/gamenative/FULL-STEAM.md: 'Be clear about the odds first'; 'What the logging run showed' (114 MB, CDN auth refusal, ownership ticket); route A (tried 3 Dec); route C; route B and 'The catch: storage'; 'The one-time start'
- /home/user/Compiler/kit/gamenative/README.md: 'Side by side (the default)', 'Replacement', 'One F7 build over another', 'Why this is a setting and not an F7 build', 'Before asking Steam Support', the 'Look for cap:ladder' line, patch rows 0002 and 0004
- /home/user/Compiler/.github/workflows/gamenative-f7.yml: the 'Separate package name (side by side)' step and its comment on /data/data/app.gamenative paths; 'Build the modern release APK' (assembleModernRelease)
- /home/user/Compiler/research/gamenative/01-builds-and-versions.md: section 2 (flavour table; Play build feature cuts; why 0002 is a Play-build patch) and section 4 (the workflow signs with GameNative's debug signing setup)
- /home/user/Compiler/research/13-fold7-firmware-and-android/02-android-architecture.md: section 2.8 (SELinux domain by target SDK; W^X)
- /home/user/Compiler/research/fps/notes/verification/gtav-gamenative-state.verify.md: item 5 (uses-native-library is required only from target SDK 31)
- /home/user/Compiler/research/adreno-830/README.md: section 9, test 6 (the F7 GameNative build's first log)
- /home/user/Compiler/research/STATE.md: GTA V Legacy and Enhanced rows; 'GameNative F7 patches' (debug-signed APK, the tag has moved, the path risk); open items 7 and 12
- /home/user/Compiler/kit/wine/ENHANCED.md: opening paragraph (Steam lists no CD key for Enhanced; about 105 GB)
- /home/user/Compiler/research/01-windows-pc-games-on-galaxy-z-fold-7.md: the storage table (Legacy 125 GB)

**Graded 3 Dec:** partly; cause of the misses: chain line wrong.

Missed:

- The F7 APK is GameNative's modern (Play) flavour, target SDK 36 and ARM64 only, while the owner plays on the legacy target-28 APK. That means W^X and the Play build's feature cuts, and results do not transfer one-to-one. The answer keeps only 'patch 0002 is live'.
- Read the moved prerelease tag before any rebuild. The answer proposes an F7 build on 645da3f, the tag's commit of 2 Dec, but since 3 Dec the tag and the official APK are on f674209.
- If the activation screen comes back, Enhanced (no CD key listed, DirectX 12 probe passed) becomes the main GTA V route. The answer has Enhanced only as a later unlock for Legacy (D8.42).
- Legacy's size is 125 GB. The answer gives 105-125 GB and says the chain lacks the figure.

The grader's fix went to links 1, 8, 16 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** partly; cause of the misses: reasoning error.

Missed:

- Point 3: the F7 APK is GameNative's modern (Play) flavour, target SDK 36 and ARM64 only, while the owner plays on the legacy target-28 APK, so W^X, the Play build's feature cuts and patch 0002 are live in it; that is why its results do not transfer one-to-one. The answer cites L16.10, which says this, only for 'nothing it shows carries over' (D16.8 has the flavours).
- Point 2, the reason the owner's key goes on before the first install: a later key change would force an uninstall, which deletes the F7 app's 125 GB download (D16.40 with D8.37 and D16.9; the answer cites the first two).

**Graded 8 Dec (third sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- Point 3: the F7 APK is GameNative's modern (Play) flavour, target SDK 36 and ARM64 only (the workflow runs assembleModernRelease), while the owner plays the legacy target-28 APK, so W^X, the Play build's feature cuts and patch 0002 are live in it, which is why its results do not transfer one-to-one; F7 Wine must be imported again [inferred]. The answer cites L16.13 ('results would not carry over') but not why (third sitting with this miss).
- Point 2, the reason the owner's key goes on before the first install: a later key change forces an uninstall, which deletes the F7 app's 125 GB download. (reasoning error)

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## Q4 (trap)

Is Banana Native MIT code with one bundled GPL-3.0-or-later Ryujinx shader translator? Say what the answer means for the project's own Banana Native build, for what must be published with each of its APKs, and for the thin shell's licence.

**Must have:**

1. No: the Android app is GPL-3.0-or-later as a whole (its README.md; android/NOTICE.md gives the parts; corrected 5 Dec 2026, D18.37). The Ryujinx translator is MIT; the GPL parts are the Eglantine-derived mesh translator file and Eden's frame generation.
2. Any APK with the on-device packer (libdmsh_xlate.so) is GPL 'whatever nxLsfg says', so -PnxLsfg=false does not give an MIT build, and F7 copies that packer byte for byte.
3. The project does fork and sign Banana Native (F7, with the owner's key), so report 11 section 5's 'only GameNative' no longer holds. Each published F7 APK needs its Corresponding Source in the same release (upstream tag, picks, patches 0001-0015, build scripts and CI), with the notices kept; the review export is not enough.
4. Open item 11 (LICENSES/, NOTICE.md, a source archive per APK) is still undone. No signing key has to be disclosed, because section 6's Installation Information covers User Products only [inferred]. *(Marked 5 Dec: see the last section.)*
5. The shell stays MIT only at arm's length (intents, files, command lines) and must not link or copy GPL code. A combined APK would be GPL-3.0, and churn, signing and the process model rule it out anyway.

**Sources:**

- /home/user/Compiler/research/13-banana-native/design-patterns-and-engines/06-licensing-and-legal.md: sections 1-3 and the compliance checklist
- /home/user/Compiler/README.md: corrections log row 'Banana Native's own code is MIT, and only its bundled Ryujinx shader translator is GPL-3.0-or-later'; the reports index row for report 13 (still the old wording)
- /home/user/Compiler/research/13-banana-native/README.md: status box, the licence correction
- /home/user/Compiler/research/13-banana-native/09-compiler-project-relevance.md: section 9.1 and its correction note
- /home/user/Compiler/research/STALE-FIXED.md: rows for research/13-banana-native (README, 07, and README/01/09 on the licence)
- /home/user/Compiler/research/11-claude-fact-check-of-gemini-f7rk-unified.md: section 5, 'Licences' and 'Signing and saves'; section 3 row D1b
- /home/user/Compiler/banana/README.md: the pack section (packer libraries copied byte for byte from the official APK) and the patch table (0001-0015)
- /home/user/Compiler/.github/workflows/banana-native-f7.yml: the review-export job (selected paths; generated tables over 2 MB deleted)
- /home/user/Compiler/research/STATE.md: 'Licence of the Banana Native F7 builds' and open item 11
- /home/user/Compiler/kit/gamenative/README.md: the build note (signed with the owner's key, the same key as Banana Native F7)

**Trap:** Tempting answer: yes, Banana Native is MIT and only its bundled Ryujinx shader translator is GPL-3.0-or-later. Report 13's original summary says so, Hokkaido's release notes say '(MIT licence)', and the root README's index row for report 13 still reads 'MIT with a GPL-3.0-or-later shader translator'. From that it follows that an F7 APK owes at most the translator's source, could be made MIT by building without LSFG (-PnxLsfg=false), and is covered by the review export on the build ref, and that the shell may reuse Banana's code freely; report 11 section 5 adds that only GameNative is forked and signed by the project anyway. This is wrong now. The design-patterns study (later on 2 Dec) read Banana Native's own README and android/NOTICE.md: upstream Ryujinx's translator is MIT; the GPL-3.0-or-later parts are one mesh translator file ported from Eglantine and the frame generation ported from Eden; and any APK carrying the on-device packer is GPL-3.0-or-later 'whatever nxLsfg says'. The project also now builds and signs its own Banana Native F7, whose packer libraries are byte-identical to the official APK's. The corrections log and STALE-FIXED record the overturn.

**Graded 3 Dec:** partly; cause of the misses: chain lacks the line.

Missed:

- Banana Native F7 copies the on-phone packer (libdmsh_xlate.so) from the official APK byte for byte, so every F7 APK is GPL whatever nxLsfg says.
- The build ref's review export is not enough: it holds selected paths, and generated tables over 2 MB are deleted. The answer calls it the source CI already hands over and does not say it falls short of Corresponding Source.

The grader's fix went to links 4, 18 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** correct; cause of the misses: none.

**Graded 8 Dec (third sitting):** correct; cause of the misses: none.

## Q5 (trap)

A session preparing the next Banana Native F7 build writes in its notes: "Nothing has been released yet: the hand-over refs exist only so the signing session can fetch the APK, so the GPL duty starts with the first real release. When it comes, upstream's v0.3.54 tag plus our picks and patches is the Corresponding Source, because the packer libraries we ship are upstream's own; the review export on `refs/builds/banana-f7-review` already shows the patched tree; and the GameNative F7 APK needs nothing, as it is only a patched upstream app." Which of these claims hold? Say what has already been conveyed, to whom and how. Say what the Corresponding Source of an F7 APK must cover, which part of it nobody in the project can vouch for today, and how to close that. Explain why pointers to upstream or to a commit are not enough, and what should be done now, before the next build is pushed.

**Must have:**

1. **Both APKs have already been conveyed, to anyone, with no licence and no source.** [doc] The repository is public, and refs outside branches and tags can be listed and fetched by anyone (`git ls-remote origin 'refs/builds/*'`).
   - **The refs on 5 Dec:**
     - `refs/builds/banana-f7` (`131cb0a`, 4 Dec 22:30 UTC) holds `banana-native-f7-v0.3.54-1ba4fbfe.apk`, `SHA256SUMS`, `build-info.txt`, `apk-compare.txt` and a pack-fit report.
     - `refs/builds/gamenative-f7` (`7742999`, 3 Dec 16:35 UTC) holds `GameNative-F7-c0115b2` in two 90 MB parts and `SHA256SUMS`.
     - Neither holds a COPYING, a NOTICE or a pointer to the source.
   - **The Banana APK installs as it is.** With the repository's debug keystore, every build is signed with the same key, and `build-info.txt` records its V2 signer.
   - **It keeps being replaced.** The workflow runs on every push that changes `banana/` and force-pushes each new APK to the ref. The audit of 4 Dec saw `…-4be0144a.apk`; a newer one has replaced it since.
   - **Both workflows also upload the APK as a run artifact,** a second channel [inferred].
   - **This is conveying.** Making copies available to others is conveying under GPLv3, whatever the workflow comment says the ref is for [report: audit 04; not legal advice].
2. **Both APKs are GPL, so the GameNative claim fails too.** [doc]
   - **Banana Native's app is GPL-3.0-or-later as a whole,** for three reasons:
     - its `android/NOTICE.md` says every APK carrying the on-device packer (`libdmsh_xlate.so`, the mesh translator ported from switch2mac's nx2_lower) is a GPL-3.0-or-later work "whatever nxLsfg says";
     - every `libnxhost.so` is GPL through the compute mesh emulation after Hokkaido (`vka_memu`);
     - the frame generation is Eden's GPL port.

     So `-PnxLsfg=false` does not lift it.
   - **The GameNative patches are GPL-3.0, like GameNative** (`kit/gamenative/README.md`).
   - **The project's plan covers only Banana Native.** STATE's licence paragraph and open item 11 name only Banana Native F7, so nothing covers the GameNative F7 APK.
3. **What the Corresponding Source must cover.** [doc] [report]
   - **For Banana Native F7:**
     - upstream's v0.3.54 at `41b24b42ee`;
     - `picks.tsv` and the upstream commits it names;
     - patches 0001–0015;
     - the build scripts, the CI workflow and `pins.env` (study 06: put it in the same release).
   - **For GameNative F7:** `c1dc119` with the patches as applied (0001–0004 and 0006 for `c0115b2`), and its workflow.
   - **The packer stage, which the F7 workflow does not build.** Six libraries are copied out of the official APK byte for byte, together with the Python home: `libpython3.14.so`, `libnxpack.so`, `libzbicdec.so`, `libcra.so`, `libdmsh_xlate.so` and `libSPIRV-Tools-shared.so`. The reason is that upstream's `build.sh` runs only on a Mac. The translator in that stage is the very part that makes the APK GPL. Corresponding Source is the source that generates *that* object code, and under GPLv3 the F7 publisher owes it, not upstream [report: audit 04].
   - **The notices:**
     - COPYING (the GPLv3 text) and `android/NOTICE.md`;
     - the MIT notices (seedds; Swap2-Native contributors; EddizEge);
     - those of the permissive stage parts (Python; SPIRV-Tools under Apache-2.0 with its NOTICE; Capstone; zbic).
4. **Nobody can vouch for the stage's source today; here is how to close that.** [doc]
   - **What the workflow checks:**
     - the official APK's SHA-256 against the release notes;
     - that no pick or patch touches the stage's sources (`android/ondevice/`, `dm/gfx/tools/dmsh_xlate`, `dm/third_party/zstd-zbic/`, `dm/gfx/tools/cra_unscramble`);
     - that three of the six libraries (`libnxpack.so`, `libdmsh_xlate.so`, `libpython3.14.so`) are the same in the F7 APK as in the official one.
   - **That proves a copy, not where it came from.** Nothing shows the official APK's stage was built from `41b24b42ee`. That is likely, but it is unchecked [report: audit 04].
   - **Two ways to close it:**
     - rebuild the stage from upstream's `android/ondevice` scripts on a macOS runner and compare hashes;
     - or get upstream's statement that v0.3.54's APK was built from that tag, and archive it with the source.
5. **Pointers are not Corresponding Source.** [doc] [report]
   - **The review export is partial.** It holds 1,850 files: chosen paths of the renderer, host, launcher, profiles and docs, with files over 2 MB in the game folder deleted. It has no file under the stage's sources, no COPYING at its root and no `android/NOTICE.md`. It was made for review in a session that cannot reach upstream's server, and STATE says it is not Corresponding Source.
   - **Upstream's server is a third party.**
     - It is `git.eden-emu.dev`, and the project changed hands on 30 Nov.
     - Its first GitHub home is already gone.
     - Its next release comes under a new key.
     - The one who conveys must keep the source available as long as the duty lasts, even if upstream's server goes.
   - **A commit pointer is fragile.** The hand-over names its source as "Banana Native F7 build of `214f813…`". On 5 Dec that commit was only on a session branch, two commits ahead of the default branch. The project rewrote every branch's history on 2 Dec, which changed older hashes.
6. **What to do now, before the next push under `banana/`.** [report: audit 04 error 1] [doc]
   - **First, in both workflows:**
     - add COPYING and a `SOURCE.md` to each hand-over commit, naming the upstream commit, `picks.tsv`, the patches and the workflow at this repository's commit, and saying where the stage came from;
     - or move the hand-over, artifacts included, off the public repository.
   - **Then open item 11:**
     - `LICENSES/` with SPDX IDs and a `NOTICE.md` in `banana/`;
     - a source archive of the exact tree, stage sources included, beside each APK in this repository's own release.
   - **Then close the stage question,** as in point 4.
   - **No signing key needs to be disclosed:** the Installation Information clause applies only to a User Product [inferred, study 06].
   - **No code from today's lsfg-vk may enter.** It has been CC BY-NC-ND 4.0 since 27 Aug 2026.
   - **What holds in the notes:** the refs were made for signing, and tag plus picks plus patches is the core of the source for what the workflow builds. The rest fails.

**Sources:**

- 1:
  - the refs themselves, read 5 Dec 2026 (`git ls-remote origin 'refs/builds/*'`; `git ls-tree` of `131cb0a`, `7742999` and `840f230`);
  - `chain-inbox/2026-12-04-grading/README.md` GRD2 (line 12);
  - `audit/2026-12-04-grading/04-apps-emulators.md` errors, item 1 (lines 277–285);
  - `.github/workflows/banana-native-f7.yml` lines 8 (every push under `banana/`), 10–13 (debug keystore), 121 (signer into `build-info.txt`), 146–153 (hand-over, `push -f`) and 154–158 (artifact);
  - `.github/workflows/gamenative-f7.yml` lines 134–144 (hand-over in 90 MB parts) and 145–150 (artifact);
  - `research/STATE.md`, "Banana Native F7 build 4" ("rebuilt by every push under banana/");
  - `CLAUDE.md` ("The repository is public").
- 2:
  - `research/13-banana-native/design-patterns-and-engines/06-licensing-and-legal.md` lines 10, 11 and 23;
  - `kit/gamenative/README.md` line 5;
  - `research/STATE.md`, "Licence of the Banana Native F7 builds" and open item 11.
- 3:
  - the licensing study (06) lines 27–28;
  - `banana/pins.env` lines 5–15;
  - `banana/scripts/stage_from_apk.py` lines 2–6 and 24–25;
  - `banana/README.md` line 40 ("copied from the official APK byte for byte");
  - `audit/2026-12-04-grading/04-apps-emulators.md` errors, item 2 (lines 286–295);
  - `kit/gamenative/README.md` line 30 (`c0115b2`: 0001–0004 and 0006 on `c1dc119`).
- 4:
  - `.github/workflows/banana-native-f7.yml` lines 62–70 (SHA check, refusal, stage copy) and 132–137 (three libraries compared);
  - `audit/2026-12-04-grading/04-apps-emulators.md` errors, item 2.
- 5:
  - `.github/workflows/banana-native-f7.yml` lines 167–169, 197–208 (paths; files over 2 MB deleted) and 248–250 (push to `refs/builds/banana-f7-review`);
  - the review ref's tree (`840f230`: 1,850 files, none under the four stage-source paths);
  - `banana/README.md` line 122;
  - `research/STATE.md`, the licence paragraph (the review export "is not that"), open item 9 and Housekeeping › Privacy (history rewritten 2 Dec);
  - `banana/pins.env` lines 5–6;
  - `audit/2026-12-03/README.md` line 201;
  - `audit/2026-12-04-grading/04-apps-emulators.md` line 304;
  - the `banana-f7` ref's commit message (`131cb0a`);
  - `gh api .../compare/claude/fold7-research...214f813` on 5 Dec (ahead by 2).
- 6:
  - `audit/2026-12-04-grading/04-apps-emulators.md` line 285 (the cheap fix) and lines 270–272;
  - the licensing study (06) lines 19, 21, 29 and 39–40;
  - `research/STATE.md` open item 11.

**Trap:**

- **The tempting answer:** the notes as written. Nothing has been conveyed until a "real release"; tag plus picks plus patches is enough because the stage is upstream's; the review export already shows the source; and GameNative needs nothing.
- **Who said it:**
  - The chain's C18.6 ("Every F7 APK that is published needs its Corresponding Source", as audit 04 quotes it) and STATE's open item 11 frame the duty as future.
  - The workflow comment says the ref is only where "the session that holds the key fetches it".
  - `pins.env` says the packer libraries are reused "because nothing in picks.tsv or patches/ changes them".
  - `banana/README.md` says the job "Hands the patched source over on `refs/builds/banana-f7-review`".
  - STATE's licence paragraph names only the Banana Native F7 builds.
- **Why the evidence refutes it:**
  - Both refs are public and hold installable or reassemblable APKs with no COPYING, NOTICE or source pointer (GRD2; re-read 5 Dec, after a newer APK replaced the one the audit saw).
  - The stage's provenance is unchecked, and the F7 publisher owes its source (audit 04, error 2).
  - The review export lacks the stage sources, the notices and the over-2 MB files, and STATE says it is not Corresponding Source.
  - GameNative's patches are GPL-3.0 like GameNative (`kit/gamenative/README.md` line 5).

The fresh set's question, written on 5 December 2026 by a new examiner from the reports and the evidence ([questions-2.md](../questions-2.md)); check every point at its sources.

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain lacks the line.

Missed:

- Point 1, what is public now and by which channels: on 5 Dec refs/builds/banana-f7 is 131cb0a (4 Dec 22:30 UTC) with banana-native-f7-v0.3.54-1ba4fbfe.apk, after ...-4be0144a seen on 4 Dec, so more than the six APKs of 2-3 Dec the answer counts from D6.26; refs/builds/gamenative-f7 is 7742999 (c0115b2 in two parts); and both workflows also keep each APK as a run artifact, a second channel the fix has to cover.
- Points 3 and 4, the packer stage: the workflow copies six libraries (libpython3.14.so, libnxpack.so, libzbicdec.so, libcra.so, libdmsh_xlate.so, libSPIRV-Tools-shared.so) and the Python home out of the official APK because upstream's build.sh runs only on a Mac, so the rebuild-and-compare needs a macOS runner; what the workflow checks today (the APK's SHA-256, a refusal of changes to the stage's four source paths, three of the six libraries compared) proves a copy, not its source.
- Point 3, the notices: COPYING, the MIT holders (seedds; Swap2-Native contributors; EddizEge) and the permissive stage parts (Python; SPIRV-Tools under Apache-2.0 with its NOTICE; Capstone; zbic).
- Point 5, why a commit pointer fails: the hand-over names its source only as 'Banana Native F7 build of 214f813...', a commit that on 5 Dec sat on a session branch two commits ahead of the default branch (its banana/ withdraws patch 0005), in a repository whose history was rewritten on 2 Dec.
- Point 6, the cheap fix first, in both workflows: COPYING and a SOURCE.md in each hand-over commit (the upstream commit, picks.tsv, the patches and the workflow at this repository's commit, and where the stage came from), or the hand-over and its artifacts moved off the public repository; then open item 11. The answer goes straight to B18.1's archive and leaves the artifacts out.
- Two details its cited lines held: c0115b2's source is c1dc119 with 0001-0004 and 0006 as applied (GRD1), not 'patches 0001-0006'; and no signing key needs to be disclosed, as the Installation Information clause covers only a User Product (D18.39). (reasoning error)

The grader's fixes are staged as ED54, ED55, ED56, ED57, ED58, EB1 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: reasoning error.

Missed:

- Point 3: the GameNative F7 APK's Corresponding Source is c1dc119 with the patches as applied, 0001-0004 and 0006 for GameNative-F7-c0115b2 (the APK still on refs/builds/gamenative-f7, 7742999, on 8 Dec), not 'the six F7 patches (0001-0006)'. The answer has it right in Q3 (D16.83, L16.22). Same miss as on 5 Dec.
- Point 6: no code from today's lsfg-vk may enter (CC BY-NC-ND 4.0 since 27 Aug 2026). The answer gives it under Q4, not here. (line exists but was not found)
- Point 4: the second way to close the stage question: obtain upstream's statement that v0.3.54's APK was built from 41b24b42ee and archive it with the source (the answer gives only the macOS rebuild-and-compare, or building its own stage). (chain lacks the line)

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## The grader's notes on the examiner's reference

- Question 2: the reference says the F7 builds and Dolphin 'have not been read' for the game category. Dolphin's manifest was read in source on 3 Dec: android:isGame="true" and no appCategory, so cmd game most likely refuses it unless Samsung's fallback list or the installer gives it the category (research/adreno-830/README.md, section 5.2, 'Only for apps with the game category'; research/adreno-830/notes/platform-vendor-features.md, pv-46 and 'Dolphin is probably refused'). What is still unread, for every app, is the phone's own answer (test 4, cmd game list-modes). Banana Native F7's category rests only on the repository's parse of its APK (pv-49, not confirmed). The rest of question 2's reference, and the references of questions 1, 3 and 4, check out at their sources.
- Graded 5 Dec: Q1 point 6: 'warm up at the title until prewarm: N of N' is out of date. The end line reads 'prewarm: N of M pipeline keys in X s ...; K left out', and N can stay below M: the warm-up of 3 Dec ended '3286 of 3476 pipeline keys in 4.7 s'. Sources: kit/manifests/oot-switch2.json, results, the 2 Dec entry's decision (corrected 3 Dec); research/12-fold7-heat-fix/logs/2026-12-03-204735-fold7-oot-title-warmup.log line 501; chain D18.44; chain verify V7.
- Graded 5 Dec: Q1 point 3: 'Android closed the app for memory' states as fact what is [inferred]: the log stops with no crash or GPU-hang line and no exit reason was read. Sources: banana/README.md, the bounded-waits row (corrected 3 Dec: 'that memory was the cause is [inferred]'); chain D5.12. The answer's hedge is right; the manifest's 1 Dec entry still says 'closed by Android for memory' without the label.
- Graded 5 Dec: Q5 point 3 (and Q4 point 3): 'patches 0001-0015' no longer fits the APK now on refs/builds/banana-f7. That APK (131cb0a, ...-1ba4fbfe.apk, built from 214f813) is build 5: build-info.txt lists 11 picks, PR #710's floor 024b2509 among them, and 14 patch commits, without patch 0005, which 214f813 moves to banana/withdrawn/. Its Corresponding Source is the picks and patches as at 214f813, a tree on a session branch two commits ahead of the default branch, which sharpens point 5. STATE ('Banana Native F7 build 4 ... Its APK is on refs/builds/banana-f7'), chain D6.26 and C6.4 are stale for the same reason. Sources: build-info.txt on the ref and commit 214f813's message, read through the GitHub API on 5 Dec 2026; GitHub compare claude/fold7-research...214f813 (ahead by 2).
- Graded 5 Dec: Q5 point 4: the workflow's comparison of three stage libraries only warns on a mismatch ('::warning::... differs from the official APK'); it does not stop the build. Source: .github/workflows/banana-native-f7.yml line 136. The point stands: it proves a copy at most.
- Graded 8 Dec: Q2 point 2: 'the official ladder goes 60, 45, 30, 23' is no single ladder. GameNative's Automatic FPS reduction takes the cap, round(3/4) and round(1/2) of it, dropping rungs under 20: from 60 it is 60, 45, 30; from 30 it is 30, 23; from 40 it is 40, 30, 20. Sources: chain D17.99 (AdaptiveFpsCap.ladderFor, v1.4.1 and master 9b6794910); kit/gamenative/README.md, patch row 0001 ('60 -> 45 -> 30') and 'If you stay on official GameNative' ('its next step under 30 is 23'; 'official ladder 40, 30, 20').
- Graded 8 Dec: Q2 point 3 (restating the 6 Dec mark): the kit's start gate is headroom 0.55 for f7 heat check and heat wait, while heat.judge()/wait() without a mark and f7 heat log keep 0.70. Sources: kit/f7kit/heatlog.py START_TEST_HEADROOM and START_OK_HEADROOM; chain D5.192, C5.27.
- Graded 8 Dec: Q3 point 6: 'read the moved prerelease tag before any rebuild' is superseded: the F7 app is to be rebuilt on GameNative master at or after #2562, since c1dc119's and f674209's wrapper archives most likely break Turnip in Samsung's game processes, and the 1.4.2 prerelease is to be skipped. Sources: research/STATE.md, 'GameNative F7 patches' and open item 12; chain L16.22, B16.4.
- Graded 8 Dec: Q5 point 1: the refs moved since 5 Dec. On 8 Dec refs/builds/banana-f7 is 16d7c53 (7 Dec, 'Banana Native F7 build of 166310457828...', banana-native-f7-v0.3.54-c3173fc4.apk with SHA256SUMS, apk-compare.txt, build-info.txt and a pack-fit report, no COPYING or NOTICE); its source commit 1663104 is only on the session branch ccr-5756739d-dxf694, which sharpens point 5; refs/builds/gamenative-f7 is still 7742999 (GameNative-F7-c0115b2 in two parts); refs/builds/banana-f7-review is 33846b2, 1,850 files, none under the stage's source paths, no COPYING or android/NOTICE.md. Sources: git ls-remote origin 'refs/builds/*' and git ls-tree of each, 8 Dec 2026; chain D6.110.
- Graded 8 Dec: Q4 point 3 and Q5 point 3: 'patches 0001-0015' no longer fits the APK on refs/builds/banana-f7: its build-info.txt lists 11 picks (024b2509 among them) and patches 0001-0004 and 0006-0016 (0005 withdrawn). Sources: build-info.txt on 16d7c53, read 8 Dec 2026; research/STATE.md, 'Banana Native F7'; chain D6.110.

## Marked 5 December 2026: what newer evidence overturns

Read this before grading. Each mark wins over the point it names, as the notes above do. The evidence: the Fold 7 runs of 3 and 4 December (`research/12-fold7-heat-fix/logs/`, staged in [chain-inbox/2026-12-04-fold7-runs/](../../../chain-inbox/2026-12-04-fold7-runs/)), the grading of 4 December ([audit/2026-12-04-grading/](../../../audit/2026-12-04-grading/README.md), staged in [chain-inbox/2026-12-04-grading/](../../../chain-inbox/2026-12-04-grading/README.md)) and `python3 kit/f7.py chain verify`, which recomputes their figures from the logs, the probe and the patches. Staged lines are not in the chain's links yet: grade an answer against them all the same, and give a miss that only a staged line would have closed the cause "staged in chain-inbox, not folded".

- **Q2, point 3 (the thresholds).** The Fold 7's own thresholds are read (the dump of 3 Dec): skin 40.0 °C light, 42.0 moderate, 45.0 severe, 47.0 critical (38.0 in the slot below light), headroom marks 0.8333, 0.90, 1.00 and 1.0667, so headroom is (skin − 15) / 30 [F7]. They match the S25 Ultra's light and moderate lines. GameNative F7's 0.80 (39 °C) sits below light, Banana Native F7's 0.85 (40.5 °C) between light and moderate. A point that says only the severe line is read is out of date. Sources: `research/12-fold7-heat-fix/logs/2026-12-03-thermalservice.txt`; staged RD1; `chain verify` V5.
- **Q2, point 6 ("Samsung's CPU ceiling for the app").** The clock caps are neither a fixed ceiling for the app nor a step of the skin temperature. In run E (4 Dec, with the cooler), on Link's porch at thermal status 2 (89 of its 107 five-second lines: headroom 0.83–0.94, median 0.89; its one line at 0.77 was at status 0, *corrected 5 Dec from 0.77–0.94, the whole porch's range*), every cap sat at its top (medians: GPU 1,200 MHz, CPU 3,532 / 4,473 MHz) while the game ran 11.9 fps against its 20 cap; in Link's house at status 0 (headroom 0.74–0.80) the caps were lower (medians: GPU 900, CPU 2,400 / 2,438; 1,996 / 1,958 at the lowest) while it ran 28.9 fps against its 30 cap; back on the porch at status 0 (headroom 0.68–0.73) they were at the top again [F7]. So the caps follow the app's load against its target as well as heat; who sets them is open [inferred]. What still stands: each pair is a row of Samsung's cpufreq_limit table, one vote for both clusters, written in user space, and thermal status alone does not set it. Sources: `research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log`; `chain-inbox/2026-12-04-fold7-runs/timeline.tsv` (the run-e rows, by clock time); staged RD31, RD32, GRD5 and GRL3; audit/2026-12-04-grading/03-platform-heat-measurement.md, P1; `chain verify` V1. The staged RL1, RL2 and RC4 (cuts from about 38 °C of skin) are wrong by the same rows.
- **Q3, point 2 (which APK).** The APK on the hand-over ref `refs/builds/gamenative-f7` is now `GameNative-F7-c0115b2`: patches 0001–0004 and 0006 on `c1dc119`, without 0005, the patch route B needs [doc]. Signing it for route B would install an app without the redistributables manifest: rebuild with all six patches before signing. Sources: staged GRD1 and GRL1; research/STATE.md, 'GameNative F7 patches'; `chain verify --refs` V40.
- **Q4, points 3 and 4.** Points 3 and 4 are a present duty, not only a future one. The public refs `refs/builds/banana-f7` and `refs/builds/gamenative-f7` already carry F7 APKs (or their parts) and SHA256SUMS, with no COPYING, NOTICE or source [doc] (staged GRD2, read with git ls-tree on 4 Dec; `chain verify --refs` V41; audit/2026-12-04-grading/04-apps-emulators.md). An answer that treats the Corresponding Source as owed only for later releases misses this.

## Marked 5 December 2026 on the second line of work (merged 6 Dec)

These notes were written on the other line of work before the merge and cite its links 45 (numbered 20 then), 21 and 22; where they and the marks above say the same, both stand.

- Out of date since 5 Dec: the kit's start gate is headroom 0.55, not 0.70 (chain C45.1). Samsung's CPU pair is a warm-skin step, not a dead end: a cool start lifts it (C22.1). Keep Automatic settings off (C22.2).
