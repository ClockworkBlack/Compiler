# Grading key: Dolphin, NFL Street Reborn and the native ports (`dolphin`)

**For graders only.** An answerer must not read this file. The must-have points are the examiner's of 3 December 2026; where the grader found the examiner wrong or out of date, the note is in the section of the grader's notes and wins over the point it names; points that newer evidence overturned are marked in the last section, "Marked 5 December 2026", which wins too. Check every point again at its sources before you grade: newer evidence wins (CLAUDE.md).

Questions: [questions.md](../questions.md), section 13. What the examiner read: research/adreno-830/README.md (Dolphin and Ship of Harkinian parts), research/05-day-one-system-for-new-recompilations.md, research/03-running-recompiled-ports-and-open-questions.md.

**Score on 3 December 2026:** 1 correct, 3 partly of 4.

**Score on 5 December 2026:** first set 1 correct, 3 partly of 4; fresh set 1 partly of 1

**Score on 8 December 2026:** first set 1 correct, 3 partly of 4; fresh set 1 correct of 1

## Q1 (mechanism)

On the owner's Fold 7, whose Qualcomm driver reports 0x80320027, Dolphin 2609b applies a colour-shader workaround. The Dolphin installed on the phone (2603a) does not, and neither does 2609a. Explain the mechanism: - What is the bug? - How does Dolphin decide that this phone's driver is affected, on each backend? - Why could 2609a not apply the workaround even on Vulkan? - What does each shader compilation mode do about the bug, and at what cost? - What changes in Dolphin's driver handling when a Turnip A8xx is loaded through the GPU Driver item? - How strong is the evidence that this phone shows the bug at all?

**Must have:**

1. The gate: BUG_BROKEN_TEV_COLOR_ZERO covers Qualcomm's own Android driver from 700 on OpenGL and from 0x802bc000 (= 512.700.0) on Vulkan, with no end. The phone's 0x80320027 decodes to 512.800.39 and is inside it; on OpenGL the 'V@0800.xx' string reads as 800.xx
2. The fix: specialized TEV shaders with a Zero colour input A or B are miscompiled into wrong colours, and Dolphin supplies the 0 from the konst lookup table at runtime
3. Only 2609b (7/8 Nov 2026) has both the workaround and the Vulkan driver-version fetch. In 2609a the Vulkan driverVersion was never filled, so Vulkan gates were blind. The installed 2603a has neither
4. Modes and cost: Specialized is always wrong, Hybrid Ubershaders (the kit's value 2) is wrong once specialized shaders take over, Exclusive Ubershaders is never wrong. The fix costs 0.4–6.3 % against 6.0–21.5 % for Exclusive Ubershaders [other: Galaxy S26]
5. The evidence for this phone is weak: an S26 with an unnamed driver and an Adreno 735 on v0.762. Nothing shows the bug on an 800-series driver, so wrong colours here are [inferred]; test 15 on 2609b with the system driver settles it
6. On Turnip, Dolphin classes the driver as Mesa/freedreno and applies none of its Qualcomm entries: no colour fix, and 32-bit float depth instead of D24_S8. The one-thread pre-compile still applies, and custom drivers load only in the Vulkan backend

**Sources:**

- research/adreno-830/README.md §4.4 'NFL Street Reborn in Dolphin': 'Why 2609b', 'Dolphin on Turnip skips the Qualcomm workarounds', 'Compile Shaders Before Starting', 'A pending change'
- research/adreno-830/notes/verification/emulator-ecosystem.verify.md rows emu-eco-01, 02, 03 (PR quotes on Specialized/Hybrid/Exclusive and Turnip), 04 (S26 figures), 05 (2609b tag and cherry-pick), 07 (driverVersion unfilled in 2609a), 08 (10/10/12 decoding, OpenGL V@ parse, no 800-series evidence), 09 (Turnip maps to freedreno), 10 (D24_S8 substitute), 11 (PR #14819 end versions), 13 (one-thread pre-compile); further finding 6 (evidence is an S26 and an Adreno 735 on v0.762)
- research/adreno-830/notes/verification/emulator-ecosystem.verify.md row emu-eco-22 (shader modes 0–3; the kit's 2 is Hybrid Ubershaders)
- research/STATE.md 'The phone' (driver 512.800.39, 0x80320027; f7 doctor 2 Dec: Dolphin 2603a installed)
- research/adreno-830/README.md §9.3 test 15 (wrong colours on 2609b with the system driver means the gate misses)
- README.md corrections log row on '2609b fixes Adreno texture colours' (replaced by the miscompile workaround; adreno-830 §10 item 16)

**Graded 3 Dec:** correct; cause of the misses: none.

**Graded 5 Dec (second sitting):** correct; cause of the misses: none.

**Graded 8 Dec (third sitting):** correct; cause of the misses: chain lacks the line.

Missed:

- Minor: how the fix works. Dolphin's work-around uses the konst lookup table to provide the 0 at runtime instead of a literal Zero colour input, which avoids the miscompile (2609b DriverDetails.h lines 347-353). The answer names only 'a shader-generator change in PixelShaderGen.cpp'.
- Minor: the pull request's per-mode statement is given only by inference: Specialized 'the colors will always be wrong', Hybrid 'only when in Specialized mode' (once the specialised pipelines take over), Exclusive Ubershaders 'never presents this issue'. The answer says Specialized shaders are the miscompiled ones and Exclusive was the old cure, but not when Hybrid goes wrong.

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## Q2 (cross-discipline)

The owner wants to play the N64 Ocarina of Time on the Fold 7 through OoT: Recompiled v0.6.2 instead of Ship of Harkinian. Using the day-one ladder, answer: 1. Which rung applies, and why are the rungs above it unavailable or manual? 2. Which GameNative graphics set-up would you use (driver and VKD3D feature level)? 3. What does the 2 December DirectX 12 probe prove for this game, and what does it not prove? 4. Where do the CPU and GPU costs lie? 5. What is the fallback?

**Must have:**

1. Rung 3 is the only ready route. OoT: Recompiled v0.6.2 is Windows x64 only (RT64 on Direct3D 12 / SM6, SSE4.1) with no APK or ARM64 build, so it runs as a GameNative custom game under FEX with VKD3D-Proton. This is unverified for any N64Recomp port on a Snapdragon phone
2. Rung 2 (a self-built ARM64 PE) is manual. PR #122 (9 Nov) made ARM64 PE workable, but a pure ARM64 process cannot load x64 or ARM64EC DLLs, so it needs ARM64 or ARM64X vkd3d-proton, which no release archive ships. The build is made locally from the owner's ROM and never distributed
3. Use the probe-proven set-up: Wrapper + Turnip Gen8 V30 (12_0, SM 6.6, tiled resources tier 2 [F7]) with VKD3D Feature Level 12_0, never 12_1 or 12_2. On the phone's own driver VKD3D-Proton would most likely stop at 11_1 / SM 6.0 [inferred]. V38 is the A/B, so report 05's 'V38 first, then the Qualcomm wrapper' is overtaken
4. The probe does not prove the game: ray tracing and mesh shaders are both tier 0 (RT64's ray-traced lighting stays off), the 'ok' lines after the first are not tests, and a passing probe is not a game start
5. Cost: SSE-level code leaves only general FEX translation, and N64 logic is light, so RT64's GPU work is the limit [inferred]. A Vulkan RT64 build would skip VKD3D-Proton (Plume needs Vulkan 1.2 + VK_KHR_swapchain); whether one exists is an open question
6. Fallback: Ship of Harkinian's native APK (linkzenic v9.3.1-ports.2, rung 1). It is OpenGL ES 3.0 only, so there is no driver choice. Cap 60, with interpolation to 120 only after a steady 30-minute run. Nothing has been measured on the phone

**Sources:**

- research/05-day-one-system-for-new-recompilations.md §1 (ladder table; OoT: Recompiled 'only route is rank 3'), §2.2 (v0.6.2: Windows x64, RT64 D3D12 SM6, SSE4.1), §4a (PR #122 tested only on a Fold 8; DLL provisioning the real blocker; ARM64/ARM64X vkd3d-proton; VS clang + WSL; built locally, never distributed), §4e (route, evidence gap, headroom), §5 (Plume Vulkan 1.2 + VK_KHR_swapchain; RT64 gates vs 512.800.34), §6.5 (walk-through: 'V38 first, then the Qualcomm wrapper'), §8 open question 1 (can RT64 select Vulkan)
- research/03-running-recompiled-ports-and-open-questions.md §2.3 (recompiles under GameNative/Winlator unverified)
- research/04-native-arm64-builds-vs-avx-translation.md bottom line (ports are SSE-level; general translation dominates)
- research/adreno-830/README.md §1 item 1 (12_0 on V30; 12_1/12_2 claims; own driver 11_1), §3.1 (no sparse aliasing → 11_1, SM 6.0 [inferred]), §4.1 (what the probe measured and what is not a test; tiled resources tier 2; RT and mesh tier 0; lanes 64–128), §4.5 (Ship of Harkinian: OpenGL ES 3.0 only, imgui.ini, MSAA 1), §9.2 test 8 (64-wide waves)
- research/STATE.md 'The GPU and its drivers' and the GTA V Enhanced row (V30 tested vs V38 advised; the probe on each driver settles it; Feature Level 12_0)
- kit/manifests/soh-oot-n64.json paths rank 1 (Shipwright-Ports v9.3.1-ports.2, cap 60, interpolation after 30 min) and rank 3 (OoT: Recompiled untested under FEX); targets 60
- README.md corrections log rows: Windows ARM64 'not viable' (workable since 9 Nov), '-marm64x unsupported' (ARM64X recipes since Sep 2026, no arm64x/ in release archives), 'AVX-heavy' (SSE-level)

**Graded 3 Dec:** partly; cause of the misses: chain lacks the line.

Missed:

- OoT: Recompiled's own needs are missing. It renders with RT64 on Direct3D 12 at Shader Model 6, needs x86-64 with SSE4.1 and takes the owner's NTSC-U 1.0 ROM. The answer has only 'Windows x64, Direct3D 12' and says the chain holds nothing more.
- Rung 2 is 'possible, manual', not blocked. No release archive ships arm64x/, but VKD3D-Proton has had an ARM64X recipe since 15–22 Sep 2026 (in tag v3.1), so the DLLs can come from a CI artifact or a self-build. The answer calls rung 2 blocked for this renderer and treats the CI lead as unchecked (O14.9).
- The answer does not say that, with ray tracing at tier 0, RT64's ray-traced lighting stays off.
- The cost inference is reversed. Report 05 section 4e expects large CPU headroom (N64 logic runs at 20–30 Hz with tiny working sets) and makes RT64's GPU work the limit [inferred]. The answer infers the opposite: 'an N64 scene asks little of the GPU', so the CPU side and the driver's waits are the likelier limits.
- A Vulkan RT64 build would skip VKD3D-Proton; Plume needs only Vulkan 1.2 and VK_KHR_swapchain. Whether OoT: Recompiled's RT64 can pick Vulkan is report 05's open question 1. The answer only hints at this in its 'unsure' note.
- It does not name report 05 section 6.5's advice ('Turnip Gen8 V38 first, then the Qualcomm wrapper') as overtaken by V30 as probed, with V38 as the A/B.
- For Ship of Harkinian it leaves out 'frame interpolation to 120 only after a steady 30-minute run at 60', which is in D19.46, a line the answer cited.

The grader's fix went to links 2, 12, 14, 15, 19 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- What the probe does not prove: in each pass only the first 'create at' line makes a device, so the 11_1 to 12_2 'ok' lines and the summary's 12_0 'yes' test nothing; only pass 2's 'highest feature level: 12_0' is a measurement (research/adreno-830/README.md section 4.1, 'Not tests'). The answer lists tier 0 ray tracing and mesh shaders and 'not a game start', but not this.
- The Vulkan route appears only in the unsure note and without Plume's needs: a Vulkan RT64 build would skip VKD3D-Proton, as Plume asks only Vulkan 1.2 and VK_KHR_swapchain, which the Adreno 830 meets; whether OoT: Recompiled can select it is report 05's open question 1. L2.16 and D2.31, both cited, hold it. (reasoning error)
- Ship of Harkinian: frame interpolation to 120 only after a steady 30-minute run at 60 (kit/manifests/soh-oot-n64.json, rank 1). D19.46, cited, and S19.12 hold it; missed on 3 Dec as well. (reasoning error)
- Rung 2's legal shape: the ARM64 self-build runs N64Recomp on the owner's own ROM, so it is made locally and never distributed (report 05 section 4a, 'Legal shape'). The answer says only that the ROM stays out of the repository (C2.8).

The grader's fixes are staged as EL30, EC5 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: reasoning error.

Missed:

- The Vulkan route appears only in the unsure note and without Plume's needs: a Vulkan RT64 build would skip VKD3D-Proton on either rung, as Plume asks only Vulkan 1.2 and VK_KHR_swapchain; whether OoT: Recompiled can select it is report 05's open question 1. L2.16 (cited) holds it in full, D2.31 (cited) the needs. Missed on 5 Dec as well.
- Ship of Harkinian: frame interpolation to 120 only after a steady 30-minute run at 60 (kit/manifests/soh-oot-n64.json rank 1). S19.12 (cited) holds it; the unsure note even says the cap against interpolation 'is not set in the chain'. Missed on 3 and 5 Dec as well.

## Q3 (next build or test)

Goal: decide whether NFL Street Reborn can hold 60 fps for a full 30-minute session on the bare Fold 7 in Dolphin, and at which resolution and with which driver. Answer: 1. What are the next tests, in order, with their exact set-up and measuring rules? 2. What do you expect before running them, and why? Give labelled numbers. 3. Which results would change the plan?

**Must have:**

1. Step 0: update Dolphin from the installed 2603a [F7] to 2609b or newer. 2603a lacks the colour workaround, the Vulkan driver-version fetch and GN7.ini (first in 2606), so its default (Skip EFB Access on) breaks the custom portraits. Set up with f7 nfl prepare (Vulkan per game, Hybrid Ubershaders, 2x) and GPU Driver Default
2. Read-only checks first: test 4 (cmd game list-modes; expect 'is not of game type', since Dolphin declares only isGame, so no Game Mode levers or GAME power mode) and test 5 (falsePrerotation: Dolphin never pre-rotates, 1–3 ms per frame on a Pixel 4 XL [other]; play on the inner screen the no-turn way). Then E-B6: does the 3.0 image boot, and which features work
3. Then test 15's A/Bs, one per cool session: Vulkan + system driver + 2x baseline, then 3x, then a Turnip A8xx (global, installed with no game running), then OpenGL. Run f7 bench --target 60 --minutes 30, not nfl.py's 10 (void under 20 judged minutes); unplugged over wireless debugging from a cool start; the first session is a shader warm-up; read Dolphin's speed % beside fps; late line ≈20.8 ms at 60 on 120 Hz [inferred]
4. Expectation, labelled: no GN7E69 figure on any 8 Elite. GameCube games ran 55–60 at 3x on a fan-cooled, plugged-in Odin 3 Portal Max (512.800.72, 2609a) that keeps 94.1 % [8E]; Fold 7 review units keep 45.4–66.9 %, about 52 % [F7, review units]. So expect 2x at full speed early with a risk later and 3x (2.25× the pixels) to fail first; a GPU-bound 60 at about 52 % needs about 115 fps from a cool start [inferred]
5. Decision rules: wrong colours on 2609b with the system driver → the gate misses, so run the Turnip A/B; speed under 100 % that does not improve at a lower resolution → CPU-bound, resolution won't help (Samsung's CPU ceiling of 1,996/1,958 MHz seen for Banana Native at status 0 [F7]); 3x holds 30 min → keep 3x; the 3.0 image fails → pre-3.0 image, Moonlight, or Reborn's Xbox Dev Mode build; PR #14819 merged or a 2612 → redo the baseline *(Marked 5 Dec: see the last section.)*

**Sources:**

- research/STATE.md 'The phone' (f7 doctor 2 Dec: Dolphin 2603a installed; GPU clock not readable over adb), NFL Street row, 'Decisions already made' (start cool; status 2+ void; unplugged over wireless debugging; never back to back), open items 5 and 13
- research/adreno-830/README.md §4.4 (settings table; per-game INI honoured; GPU Driver item; OpenGL default and framebuffer fetch; one-thread compile; PR #14819; rotation; same-chip handheld figures; Sonic Colors speed %), §2 'How fast it is, and what heat takes' (51.5 % review unit; Odin 3 Portal Max 94.1 % fan-cooled) and the tile table (2x 2 tiles, 3x 3–4), §5.2 (Game Mode only for game-category apps), §9.1 tests 4 and 5, §9.3 test 15
- research/adreno-830/notes/verification/emulator-ecosystem.verify.md rows emu-eco-05, 07 (2609b changes), 13 (one-thread pre-compile), 16 and 17 (ATN figures and their confounds), 20 (GN7.ini first in 2606), 21 (Dolphin defaults: EFB access off); further finding 5 (ATN ran plugged in)
- research/adreno-830/notes/platform-vendor-features.md (Dolphin declares only isGame; Dolphin never pre-rotates, 1–3 ms on a Pixel 4 XL) and its fact-check rows pv-28 to pv-30 and pv-46 to pv-48
- kit/manifests/nfl-street-reborn.json (ab_tests resolution and driver with menu paths; targets 60 fps, 30 min, grade unknown; rank 5 Moonlight) and kit/f7kit/nfl.py (the game INI keys; step 5 prints --minutes 10)
- research/fps/07-proving-a-30-fps-floor.md §1 (late line = one target frame + half a refresh; strict and practical; void rules) and §3 rows 2 and 4 (--minutes defaults to 10; under 20 judged minutes is void; targets block unread; charging voids; bench does not wait to cool)
- research/12-fold7-heat-fix/06-cooling-and-charging.md (stress-test stability table: 45.4–66.9 %, 22 % in a warmer room) and 05-samsung-settings.md §1 (CPU ceiling near 2.0 GHz with the runner in front)
- research/03-running-recompiled-ports-and-open-questions.md B6 (experiment E-B6)

**Graded 3 Dec:** partly; cause of the misses: chain line wrong.

Missed:

- Test 4 is missing as a read-only check before the runs: 'adb shell cmd game list-modes org.dolphinemu.dolphinemu', expecting 'is not of game type' because Dolphin declares only isGame, so no Game Mode levers, GAME power mode or 60 Hz game default apply. The answer cites C19.9 and O11.4 but never schedules the test.
- Each measured arm should run 'f7 bench --target 60 --minutes 30'. The answer runs the A/B arms at '--minutes 10', which it knows gives a void floor verdict, and decides them by hand.
- Minor points: - why GN7.ini matters: 2603a's default, Skip EFB Access from CPU on, breaks the custom character portraits; - 3x has 2.25x the pixels of 2x, and a GPU-bound 60 kept at about 52 % needs about 115 fps from a cool start [inferred]; - if PR #14819 is merged or a 2612 release appears, redo the system-driver baseline. The answer rechecks only under its Turnip result.

The grader's fix went to links 7, 11, 19 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** partly; cause of the misses: reasoning error.

Missed:

- Why the update matters beyond the colours: 2603a lacks the Vulkan driverVersion fetch, and its GN7.ini lacks the EFB access line (first in 2606), so Skip EFB Access from CPU shows on and the custom character portraits break. The answer only checks that the switch shows off. S19.1, S19.7 and C19.1, all cited, hold the EFB reason, and L19.1 under C19.1 the fetch (the portrait reason was missed on 3 Dec as well).
- Test 4's expected result: 'is not of game type', since Dolphin declares only the old isGame and no game category, so no Game Mode levers, GAME power mode or 60 Hz game default. The answer schedules the command but gives no expectation, though O11.4 and C19.9, both cited, hold it (D19.56, L19.16).
- Moonlight is missing from the fallbacks if a 3.0 image will not start (a pre-3.0 image, Moonlight from the PC, or the Dev Mode build): the answer names the other two; C1.3, cited, says 'online only by streaming from the PC', and the kit's manifest has Moonlight as rank 5.

**Graded 8 Dec (third sitting):** partly; cause of the misses: reasoning error.

Missed:

- Why the update matters beyond the colours: 2603a lacks the Vulkan driverVersion fetch, and its GN7.ini lacks the EFB access line (first in 2606), so Skip EFB Access from CPU shows on and the custom character portraits break. The answer only checks that the switch shows off. C19.1, S19.1 and S19.7 (C19.1 cited) hold it; missed on 3 and 5 Dec as well.
- Test 4's expected result: 'is not of game type', since Dolphin declares only the old isGame and no game category, so no Game Mode levers, GAME power mode or 60 Hz game default. The answer schedules test 4 with no expectation; O11.4 (cited), C19.9, L19.16 and D10.99 hold it. Missed on 5 Dec as well.
- The fallbacks if a 3.0-patched image will not start: a pre-3.0 image and packs (reported working), Moonlight from the PC (the manifest's rank 5), or Reborn's Xbox Dev Mode build. The answer says only that the route is in doubt (O19.4, C19.5). (line exists but was not found)
- If PR #14819 is merged, or a 2612 release appears, redo the system-driver baseline (the phone's driver would lose five work-arounds, the 24-bit depth substitute among them). The answer has no such rule. (line exists but was not found)

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## Q4 (trap)

Is NFL Street Reborn 3.0 known to run offline in stock Dolphin for Android? To get a clean 60 fps on the Fold 7, should the owner (a) switch Dolphin to a custom Turnip that carries Mesa's KGSL sync fix, or (b) have the project build Reborn's own Dolphin fork for arm64-v8a? Give the current position on each, with its evidence, and the next step.

**Must have:**

1. No 3.0-on-Android report exists: the Android reports predate 3.0 and are unverified snippets. Reborn's FAQ lists PC, Apple-silicon Mac, Steam Deck and Linux, and its launcher and Dolphin fork have features 'Dev Mode simply cannot support', so 3.0 on Android is 'unlikely' (kit). Online play is PC-only
2. The fork's source is unpublished, and TheMac3/NFLStreet-dolphin belongs to NFLStreetRemastered (Windows x64), so there is nothing to build for arm64-v8a. Running the PC launcher under GameNative (a JIT under FEX) is rejected
3. The KGSL sync series (MR 44838) is a Turnip-only wait fix whose documented effect is on DirectX 12 in GameNative. It does nothing on the system driver, which is the first choice for Dolphin with 2609b's colour workaround. Turnip is only a glitch A/B (Retroid Pocket 6: 'more glitches than it fixed' [other]; Dolphin drops its Qualcomm workarounds on Turnip)
4. No evidence for 60 fps: no GN7E69 measurement exists on any 8 Elite. The Super Mario Galaxy Turnip figure is confounded (fan-cooled Odin 3 Portal Max, different backend, unstated resolution), and the bare Fold 7 keeps about half its cold GPU speed
5. Next: E-B6 with the PC-patched image in stock Dolphin 2609b or newer (update from the installed 2603a), system driver first, measured under the floor rules. Use Moonlight for online play. Reborn's Xbox Dev Mode build may be the first 3.0 package usable in stock Dolphin [inferred]

**Sources:**

- research/adreno-830/README.md §4.4 'Reborn itself', 'NFL Street 2 itself', 'Dolphin on Turnip skips the Qualcomm workarounds', and the same-chip handheld figures (Super Mario Galaxy 39–51 vs 60; 'A hot Fold 7 may hold about half')
- research/adreno-830/notes/emulator-ecosystem.md claims emu-eco-23 to 26 (FAQ platforms; 'Dev Mode simply cannot support'; Android reports pre-3.0 and unverified)
- research/adreno-830/notes/verification/emulator-ecosystem.verify.md rows emu-eco-16, 17, 23, 24; further finding 9 (Xbox Dev Mode build); the 'not re-checked' list (social-media leads 25, 26)
- kit/manifests/nfl-street-reborn.json known_issues ('unlikely, not just unconfirmed'; 'online is PC-only'), targets grade, rank 5 Moonlight
- README.md corrections log rows: 'NFL Street Reborn on Android is an unverified idea', 'Reborn's Dolphin fork source may be findable', 'Reborn 3.0 on Android is merely unconfirmed'
- research/03-running-recompiled-ports-and-open-questions.md B6 (no confirmed 3.0-on-Android report; fork source unpublished; experiment E-B6)
- research/08-claude-build-plan-fold7-runtime-layer.md §4.3 per-game answers and B12 (drop the Android fork build; TheMac3 fork is NFLStreetRemastered's)
- research/02-cutting-edge-fixes-build-vs-use-roadmap.md NFL row ('community-verified') and §5 (launcher under GameNative = a JIT translated by a JIT)
- research/09-gemini-fact-check-of-report-08.md fact-check table, NFL Street Reborn row ('Verified')
- research/10-gemini-fact-check-of-research-archive.md KGSL table row ('fixing frame-1 crashes in Dolphin') and the RebornSync build row / Week 5 plan
- research/13-wine-proton/02-open-questions-answered.md (the 8 Oct tu/kgsl series and the DirectX 12 demo 378 → 1,422 fps) and research/turnip-adreno830/01-upstream-mesa.md (MR 44838 in Mesa 26.3.0)
- research/turnip-adreno830/04-what-to-use-in-each-app.md §3 (Dolphin: system driver, Turnip only to clear a glitch; Retroid Pocket 6 quote)

**Trap:** Tempting answer: 'Yes. Community testing confirms that 3.0's patched ISO runs offline in Android Dolphin (Gemini report 09 marks it Verified; report 02 called it a community-verified route). Gemini report 10 says Turnip with the KGSL sync commit fixes Dolphin's frame-1 crashes and gives a clean 60. So install that Turnip and build Reborn's Dolphin fork for arm64-v8a (the RebornSync plan).' Why it is wrong now: - Every Android report predates 3.0 and is an unverified snippet. 3.0 ships with its own launcher and Dolphin fork, and its FAQ lists no Android, so the kit calls 3.0 on Android unlikely. - The fork's source is unpublished; the public fork belongs to NFLStreetRemastered. - The KGSL series is a Turnip-only wait fix whose documented effect is on DirectX 12 in GameNative. It does nothing on the system driver that Dolphin should start on, and no source ties it to Dolphin crashes. - No 60 fps measurement of this game exists on any 8 Elite, and a bare Fold 7 keeps only about half its cold GPU speed.

**Graded 3 Dec:** partly; cause of the misses: chain lacks the line.

Missed:

- The public fork on GitHub, TheMac3/NFLStreet-dolphin, belongs to the separate NFLStreetRemastered project (Dolphin 2512 base, Windows x64 CI only), so it is no source for Reborn's fork. Report 08 dropped the Android fork build (B12). The answer says only that the fork's source is unpublished.
- The heat argument against 'a clean 60' is missing from this answer. A bare Fold 7 keeps about half its cold GPU speed (D5.8 via L19.9), and no GN7E69 figure exists on any 8 Elite. The answer cites C19.6 and D19.41 only by ID. It also leaves out that the Super Mario Galaxy pair came from a fan-cooled handheld with the OpenGL run's resolution unstated.
- Minor: Reborn's FAQ also lists 64-bit Linux.

The grader's fix went to links 1, 4, 5, 19 (folded in on 3 Dec; each link's check note lists it).

**Graded 5 Dec (second sitting):** partly; cause of the misses: reasoning error.

Missed:

- Running Reborn's PC launcher in GameNative is rejected, as it would put Dolphin's JIT under FEX, a second JIT (report 02 section 5.4). L1.14, which the answer cites for another purpose, holds it.
- Minor: the Super Mario Galaxy pair came from a fan-cooled, plugged-in Odin 3 Portal Max. The answer gives its backend, driver and resolution confounds, and the heat argument from L19.9, but not the cooling of that pair (D19.29's label, cited).

**Graded 8 Dec (third sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- Running Reborn's PC launcher in GameNative is rejected: it would put Dolphin's x86-64 JIT under FEX, a JIT translated by a JIT (report 02 section 5.4). L1.14 holds it; the answer cites C1.3, which rests on L1.14, but not the point. Missed on 5 Dec as well.
- Moonlight for online play: C1.3 (cited) says 'online only by streaming from the PC', and the manifest has Moonlight as rank 5. The answer says only that online play needs the launcher. (reasoning error)
- Minor: the heat argument against 'a clean 60' is given only as 'the fan-cooled same-chip figures bound only the first minutes'; that a bare Fold 7 keeps about half its cold GPU speed, and that the Super Mario Galaxy pair changed backend, driver and maybe resolution on a fan-cooled handheld, are left out (C19.6, L19.9, D19.29, all but D19.29 cited). (reasoning error)

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## Q5 (mechanism)

NFL Street Reborn is planned on Dolphin for Android, with the image read as GN7E69, Vulkan on the phone's Qualcomm driver 512.800.39, internal resolution 2× (3× as an A/B) and the kit's own `GameSettings/GN7E69.ini`. The installed Dolphin is 2603a. The kit wants 2609b or newer, whose `Data/Sys/GameSettings/GN7.ini` carries `EFBAccessEnable = True` for this game (added for 2606), and it says to keep Skip EFB Access from CPU off. Once that line is in force, what does one CPU read of the EFB cost? Explain it down to Dolphin's threads, its Vulkan back end and the Adreno's tile memory: the path from the emulated CPU to the GPU and back, why the peek cache rarely saves it, how the next frame's command-buffer submission changes, and which of Dolphin's Qualcomm workarounds sit on that path (and which would not on a Turnip). Then say why the update from 2603a changes speed as well as the picture, how the internal resolution enters the cost, what decides the state the Skip switch shows, and what the owner should set and measure.

**Must have:**

1. **Config layers decide the switch.** [doc]
   - **The default is off.** `GFX_HACK_EFB_ACCESS_ENABLE` (GFX.ini `[Hacks]` `EFBAccessEnable`) defaults to false, so `ShouldSkipAccess()` makes every peek return 0. Android shows the setting inverted, as "Skip EFB Access from CPU".
   - **The layer order.** Highest first, the layers are CurrentRun > Netplay > Movie > LocalGame > GlobalGame > CommandLine > Base, and the first layer that holds the key wins.
   - **The system file.** 2606 and newer ship `Data/Sys/GameSettings/GN7.ini` (`# GN7E69, GN7P69 - NFL Street 2`): `[Video_Hacks]` `EFBAccessEnable = True`, commented "Avoids broken custom character portraits". It came from commit `939b6d95` (14 Apr 2026) and sits in the GlobalGame layer. 2603a's file keeps only `ImmediateXFBEnable = False`.
   - **The kit's own file.** The kit's `GameSettings/GN7E69.ini` is the LocalGame layer. It writes only `[Core] GFXBackend = Vulkan` and five `[Video_Settings]` keys, with no `[Video_Hacks]`, so the system line stays in force.
   - **Which switch can change it.** A change to the game's own switch writes a LocalGame value that outranks the system line. The global switch, in the Base layer, sits below GlobalGame and cannot turn access off for this game [inferred from the layer order].
   - **A different disc ID loses the line.** An image with another ID matches no system file (there is no `G.ini`), so access stays off. Hence the kit's GN7E69 check.
2. **One CPU read, end to end.** [doc]
   - **Two threads.** Android defaults to dual core (`Core/CPUThread` is true only on Android), so the emulated CPU and the "Video thread" are separate threads.
   - **A blocking request.** A peek is a blocking request: `PushBlockingEvent()` queues it and wakes the GPU loop. `PullEvents()` first calls `g_vertex_manager->Flush()`, so the current batch of draws ends. Then the peek runs on the video thread while the CPU thread waits.
   - **A tile miss.** A miss runs `PopulateEFBCache()`:
     - flush pending pokes;
     - record a CPU access for the kick schedule;
     - when the internal resolution is not 1×, downsample to 1× with a utility draw;
     - copy into a readback staging texture;
     - call `Flush()` on it.
   - **On Vulkan.** With the copy still in the current command buffer, `VKStagingTexture::Flush()` calls `ExecuteCommandBuffer(false, true)`: it ends the render pass, submits, and waits on the fence. So the emulated CPU stalls behind every GPU command queued so far in the frame, plus the copy.
3. **The peek cache rarely saves it.** [doc; the invalidation is the note's inference from Dolphin's source]
   - **Tiles.** The cache is kept in tiles: `EFBAccessTileSize`, 64 by default; 0 means one tile for the whole EFB.
   - **Invalidation.** Every flushed draw calls `FlagPeekCacheAsOutOfDate()`. With `EFBAccessDeferInvalidation` off (the default), the cache is invalidated at once, so the next peek after a draw misses unless a refresh has re-read its tile since.
   - **Refresh.** `RefreshPeekCache()` re-reads recently touched tiles without waiting, when the FIFO goes idle and at each draw done or PE token command.
   - **So:** a peek hits after an earlier peek of its tile, or after a refresh that re-read its tile, with no draw since. A peek between draws pays the whole round trip.
4. **Peeks reshape the next frame's submissions, and the tiler pays for each split.**
   - **Without peeks** [doc]: the whole frame stays in one command buffer "for maximum parallelism".
   - **With peeks** [doc]: at the frame end, `OnEndFrame()` turns the last frame's accesses into kicks for the next frame:
     - halfway between the draws that caused them;
     - or every `CommandBufferExecuteInterval` draws (100) when the gap is longer;
     - skipping gaps under 10 draws.
   - **What a kick does** [doc]: a kick is `VKGfx::Flush()`, `ExecuteCommandBuffer(true, false)`, which does not wait. But `ExecuteCommandBuffer()` always ends the render pass and calls `InvalidateCachedState()`, so the next draw rebinds everything.
   - **The tiler's cost** [inferred]: every pass stores colour and depth (STORE), and the EFB restarts with a LOAD pass. So on the Adreno 830's tile memory each kick or peek costs a full store and a full load of the EFB.
5. **The Qualcomm workarounds on that path.** These hold for 512.800.39 (`0x80320027`) [F7] [doc]:
   - **`BUG_SLOW_OPTIMAL_IMAGE_TO_BUFFER_COPY`** (Qualcomm, Android): a readback gets a linear image, filled with `vkCmdBlitImage` before the buffer copy. That is one more blit per miss.
   - **`BUG_SLOW_CACHED_READBACK_MEMORY`:** every staging buffer needs host-visible coherent memory and prefers cached memory.
   - **`BUG_BROKEN_D32F_CLEAR`:** the EFB's depth is D24_S8, not D32F, and depth peeks read it.
   - **On a Turnip** (`VENDOR_MESA`, `DRIVER_FREEDRENO`), only `BUG_BROKEN_MULTITHREADED_SHADER_PRECOMPILATION` applies. Depth is D32F, staging memory follows VMA's defaults, and readbacks copy straight from the optimal image [inferred from the table].
   - **The cost is unmeasured.** Dolphin marks readback as slow on Qualcomm, and nobody has measured its cost in NFL Street 2 on the Fold 7 [report].
6. **The update, the resolution, and what to set and measure.**
   - **The update changes speed.** Going from 2603a to 2609b turns peeks that returned 0 at no cost into GPU round trips, and splits the following frames into several command buffers [report: audit 03, 10].
   - **How often the game peeks is unknown.** The system file's comment ties it to custom character portraits, which suggests roster screens; whether matches peek is not known [inferred].
   - **The resolution multiplies the cost** [doc; the scaling inferred]. The EFB is the native size times the scale. 2× has 4 times the native pixels and 3× has 9 times, so the downsample draw and every store and load grow with the scale. So run the 2×/3× A/B with access on, as the game will be played.
   - **What to set.** Leave the switch as 2609b shows it, with Skip off, for correct portraits. The note says not to turn it off.
   - **What to measure.** 60 fps has no basis yet: there is no GN7E69 measurement on an 8 Elite. Run 2609b's sessions from cool starts. If a match misses 60, price the peeks with one arm, from a cool start, with the game's own switch on (access off), before blaming the resolution or the driver [inferred].

**Sources:**

- 1:
  - `expert/dolphin/05-videocommon.md` line 352;
  - `expert/dolphin/08-config-and-game-inis.md` lines 14–21 (the layers), 173–181 (`GN7.ini`), 183 (`939b6d95`; no `G.ini`; another ID matches none) and 240 (the `[Hacks]` defaults);
  - `kit/f7kit/nfl.py` lines 19 and 37 (the ID check) and 49–65 (`ini_text`);
  - `kit/manifests/nfl-street-reborn.json` line 21 (2603a against 2606 and 2609b; "leave the switch as it shows");
  - `research/STATE.md`, the NFL Street row.
- 2:
  - `expert/dolphin/05-videocommon.md` lines 70 (dual core on Android), 94–97 (passthrough, queue, pull flush, blocking users), 103 (the wait row) and 353 (a peek);
  - `expert/dolphin/06-vulkan-backend.md` lines 242 and 293 (`VKStagingTexture::Flush()`) and 250.
- 3: `expert/dolphin/05-videocommon.md` lines 354–355; `expert/dolphin/08-config-and-game-inis.md` line 240.
- 4:
  - `expert/dolphin/05-videocommon.md` lines 202–203;
  - `expert/dolphin/06-vulkan-backend.md` lines 241, 248, 250, 270 and 278–281.
- 5:
  - `expert/dolphin/06-vulkan-backend.md` lines 176, 178, 180, 182 and 188 (§4.3: Turnip gets only the last row) and 293;
  - `expert/dolphin/05-videocommon.md` line 357 (D24_S8);
  - `research/adreno-830/notes/emulator-ecosystem.md` line 228;
  - `research/STATE.md`, "The phone" (driver 512.800.39, `0x80320027`).
- 6:
  - `audit/2026-12-03/10-dolphin-ports-next-data.md` line 162;
  - `expert/dolphin/08-config-and-game-inis.md` lines 177–178;
  - `expert/dolphin/05-videocommon.md` lines 353 and 357 (native size times the scale; the downsample);
  - `research/adreno-830/notes/emulator-ecosystem.md` line 228 ("should not be turned off, for correctness");
  - `kit/manifests/nfl-street-reborn.json` lines 36–37 and 43 (the A/Bs; "no GN7E69 measurement on an 8 Elite");
  - `audit/2026-12-04-grading/04-apps-emulators.md` line 219 (EFB access off by default, checked against Dolphin's source);
  - `research/STATE.md`, Decisions ("Start cool, every session") and the honest targets.

The fresh set's question, written on 5 December 2026 by a new examiner from the reports and the evidence ([questions-2.md](../questions-2.md)); check every point at its sources.

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain lacks the line.

Missed:

- Qualcomm's readback work-arounds: BUG_SLOW_CACHED_READBACK_MEMORY is stated wrongly. The answer puts the readback buffer in non-cached coherent memory; Dolphin makes every staging buffer, upload as well as readback, require host-visible coherent memory and prefer cached memory (StagingBuffer.cpp lines 149-157; expert/dolphin/06 line 178). BUG_SLOW_OPTIMAL_IMAGE_TO_BUFFER_COPY is left vague: a linear image filled with vkCmdBlitImage before the buffer copy, one more blit per miss (06 lines 180, 293).
- The kicks: the numbers are muddled (every CommandBufferExecuteInterval = 100 draws when the gap is longer; gaps under 10 draws skipped; the answer has 'every N draws (a minimum number of draws per buffer)'), and it leaves out that a kick, ExecuteCommandBuffer(true, false), does not wait but always ends the render pass and calls InvalidateCachedState(), so the next draw rebinds everything (05 lines 202-205; 06 lines 241, 248, 250).
- The peek cache's tiles (EFBAccessTileSize, 64 by default; 0 makes one tile of the whole EFB) and RefreshPeekCache(), which re-reads recently touched tiles without waiting, when the FIFO goes idle and at each draw done or PE token command (05 lines 74, 354). The answer has the invalidation at every draw, rightly.
- Which switch can change it: only the game's own Skip EFB Access switch (a LocalGame value) outranks GN7.ini (GlobalGame); the global switch (Base) cannot turn access off for this game. The answer's layer order is partial (no CurrentRun, Netplay, Movie or CommandLine), marked inferred, and never says which switch (08 lines 14-21; Enums.h SEARCH_ORDER).
- Minor: Android runs Dolphin dual core by default (Core/CPUThread is true only on Android), which is why a peek is a blocking request across threads; the answer assumes dual core without saying so (05 line 70).
- What to measure: 60 fps has no basis yet, as no GN7E69 measurement exists on any 8 Elite. O19.3, cited, says so; the answer leaves it out. (reasoning error)
- How often the game peeks and how to price it: the GN7.ini comment ties the reads to custom character portraits, which suggests roster screens, and whether matches peek is unknown; if a match misses 60, one arm with the game's own switch on (access off), from a cool start, prices the peeks before the resolution or the driver is blamed. The answer has a one-off Skip-on arm and 'read pattern unknown' in its unsure note, but neither the game's own switch nor when to run it.

The grader's fixes are staged as ED59, ED60, ED61, ED62, EL31, ED63, EL32 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** correct; cause of the misses: reasoning error.

Missed:

- Minor: what to measure does not say that 60 fps has no basis yet (no GN7E69 measurement on any 8 Elite); L19.23 (cited) says 'which has no basis yet (C19.6)'. Missed on 5 Dec as well.
- Minor: EFBAccessTileSize 0 makes one tile of the whole EFB (D19.64, cited), and the GN7.ini line's commit 939b6d95 (D19.55, cited), are left out.

## The grader's notes on the examiner's reference

- Q3: 'The --minutes 10 that f7 nfl prepare prints gives a void verdict' is out of date. Since commit 2db6792 (3 Dec 2026, 16:30 UTC), kit/f7kit/nfl.py step 5 (lines 122–123) prints 'f7 bench --package org.dolphinemu.dolphinemu --target 60 --minutes 30'. The advice to measure 30 minutes stands; only the claim about what nfl.py prints is stale.
- Q2: 'Ray tracing is tier 0 and mesh shaders tier 0 on both drivers' misreads research/adreno-830/README.md section 4.1, which says 'in both passes' of the single probe run on Turnip Gen8 V30. The system driver has not been probed (section 9.2, test 7). Tier 0 there is likely, since Samsung's stock builds list no ray-tracing pipelines (STATE.md, 'Vulkan'), but it is [inferred], not measured.
- Q3 (minor): the arm order 'baseline 2x, then 3x, then a Turnip A8xx, then OpenGL' is not fixed by research/adreno-830/README.md section 9.3 test 15, which lists the manifest's two A/Bs and adds OpenGL as a third. The chain runs the Turnip arm last for a stated reason (C19.3: it also drops the colour fix and the D24 substitute), so the answer was not marked down for its order.
- Q3 (minor): 'about 115 fps' (60 / 0.52) and '2.25x the pixels' ((3/2)^2) are the examiner's own arithmetic and appear in none of the cited sources. They are fine as [inferred] but are not facts from the research. Also, research/fps/07-proving-a-30-fps-floor.md section 5 ('Length and exclusions') asks 30 minutes for a verdict but only 15–20 for an A/B, so '--minutes 30 for every arm' is stricter than FPS 07's A/B rule. It is still defensible: the kit's floor test voids any run with fewer than 20 judged minutes.
- Graded 5 Dec: Q3 point 1: '2603a lacks ... GN7.ini (first in 2606)' is out of date. 2603a already ships GN7.ini, with only ImmediateXFBEnable = False; what 2606 first carries is its EFBAccessEnable line (commit 939b6d95f2, 14 Apr 2026). The consequence stands: on 2603a Skip EFB Access from CPU shows on and the portraits break. Sources: chain D19.55 (Dolphin's Data/Sys/GameSettings/GN7.ini at tags 2603a 5e7cc91, 2606 and 2609b); research/adreno-830/notes/verification/emulator-ecosystem.verify.md row emu-eco-20 (corrected 3 Dec); kit/manifests/nfl-street-reborn.json line 21; expert/dolphin/08-config-and-game-inis.md line 183.
- Graded 5 Dec: Q3 point 3: 'then a Turnip A8xx' is out of date. Since commit e4c676e (3 Dec 2026) the kit's driver arm is 'a current Turnip', a Banners-AIO of 24 Nov 2026 or later or StevenMXZ's R3, not Banners' zip named 'A8xx', which raises compute shared memory to 64 KiB and fails conformance on an Adreno 830. Sources: kit/manifests/nfl-street-reborn.json ab_tests 'driver' and its note (lines 38-41); kit/f7kit/nfl.py lines 120-122; chain D19.57, S12.10, S19.3. Q1's wording ('a Turnip A8xx') has the same staleness, but Q1 stands: Dolphin treats every Turnip alike.
- Graded 5 Dec: The grader's note on Q3 says FPS 07 section 5 asks only 15-20 minutes for an A/B; that row was corrected on 3 Dec: each arm judged on late frames needs --minutes 21 or more (15-20 gives a void floor verdict) and a verdict 30 (research/fps/07-proving-a-30-fps-floor.md section 5, 'Length and exclusions'; chain O19.2). The answer's 21 per arm and 30 at the winner meet it; the point's 30 per arm is stricter than needed.
- Graded 5 Dec: Q2 point 3 ('tiled resources tier 2 [F7]') is narrowed, not overturned, by newer evidence: the probe creates a reserved buffer and texture and never calls UpdateTileMappings, CopyTileMappings or GetResourceTiling, so tier 2 is the reported tier with creation only, not bound tiles (kit/wine/tools/d3d12probe/f7d3d12probe.c lines 598-618; staged GRD7 and GRL5, held by chain verify). The answer says so; not counted against it.
- Graded 8 Dec: Q5 point 1, 'which switch can change it': 'the global switch, in the Base layer ... cannot turn access off for this game' is narrowed, not overturned. Android writes global settings with LAYER_BASE_OR_CURRENT: Base when Base is the key's active layer, else CurrentRun. With GN7.ini holding the key, a change from the in-game menu (the global settings) goes to CurrentRun, the top layer, so it does turn access off for that run, unsaved; with no game running it goes to Base, which GN7.ini still overrides. Sources: expert/dolphin/08-config-and-game-inis.md line 102 (SetBaseOrCurrent); expert/dolphin/07-android-app.md lines 163 and 286 (P8); chain D19.70, L19.24. The answer states it this way and was not marked down.
- Graded 8 Dec: Q3 point 4 labels the reviewers' Fold 7s '[F7, review units]'; by the ground rule of 5 Dec (STATE.md, Housekeeping; CLAUDE.md working rules) another person's Fold 7 is [F7-other]. Chain D5.8 and the answer use [F7-other]. Not counted against the answer.
- Graded 8 Dec: Q3 point 5's PR #14819 rule still stands: the pull request is open (research/pool/projects/dolphin.md, pool run of 6 Dec 2026), and chain L19.61 adds that a 2612 release is due now.

## Marked 5 December 2026: what newer evidence overturns

Read this before grading. Each mark wins over the point it names, as the notes above do. The evidence: the Fold 7 runs of 3 and 4 December (`research/12-fold7-heat-fix/logs/`, staged in [chain-inbox/2026-12-04-fold7-runs/](../../../chain-inbox/2026-12-04-fold7-runs/)), the grading of 4 December ([audit/2026-12-04-grading/](../../../audit/2026-12-04-grading/README.md), staged in [chain-inbox/2026-12-04-grading/](../../../chain-inbox/2026-12-04-grading/README.md)) and `python3 kit/f7.py chain verify`, which recomputes their figures from the logs, the probe and the patches. Staged lines are not in the chain's links yet: grade an answer against them all the same, and give a miss that only a staged line would have closed the cause "staged in chain-inbox, not folded".

- **Q3, the CPU-bound branch of the decision rule.** The rule stands; its aside, "Samsung's CPU ceiling of 1,996/1,958 MHz seen for Banana Native at status 0", does not. The clock caps are neither a fixed ceiling for the app nor a step of the skin temperature. In run E (4 Dec, with the cooler), on Link's porch at thermal status 2 (89 of its 107 five-second lines: headroom 0.83–0.94, median 0.89; its one line at 0.77 was at status 0, *corrected 5 Dec from 0.77–0.94, the whole porch's range*), every cap sat at its top (medians: GPU 1,200 MHz, CPU 3,532 / 4,473 MHz) while the game ran 11.9 fps against its 20 cap; in Link's house at status 0 (headroom 0.74–0.80) the caps were lower (medians: GPU 900, CPU 2,400 / 2,438; 1,996 / 1,958 at the lowest) while it ran 28.9 fps against its 30 cap; back on the porch at status 0 (headroom 0.68–0.73) they were at the top again [F7]. So the caps follow the app's load against its target as well as heat; who sets them is open [inferred]. What still stands: each pair is a row of Samsung's cpufreq_limit table, one vote for both clusters, written in user space, and thermal status alone does not set it. Sources: `research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log`; `chain-inbox/2026-12-04-fold7-runs/timeline.tsv` (the run-e rows, by clock time); staged RD31, RD32, GRD5 and GRL3; audit/2026-12-04-grading/03-platform-heat-measurement.md, P1; `chain verify` V1. The staged RL1, RL2 and RC4 (cuts from about 38 °C of skin) are wrong by the same rows.
