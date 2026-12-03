# Grading key: Wine, Proton, ARM64EC and FEX (x86 translation) (`wine`)

**For graders only.** An answerer must not read this file. The must-have points are the examiner's of 3 December 2026; where the grader found the examiner wrong or out of date, the note is in the last section and wins over the point it names. Check every point again at its sources before you grade: newer evidence wins (CLAUDE.md).

Questions: [questions.md](../questions.md), section 5. What the examiner read: research/13-wine-proton/README.md and 02-open-questions-answered.md, kit/wine/README.md.

**Score on 3 December 2026:** 1 correct, 3 partly of 4.

## Q1 (mechanism)

On the Fold 7, Rockstar's own launcher running under GameNative's ARM64EC Proton kept stopping at 'Connecting to Rockstar Games Services'. Its log said the service handshake timed out about half a second after connecting, and the service logged 'Last error: 433' and 'Unhandled message' for every message. Explain the failure down to its cause. What was the 433, and why did fixing it not help? What actually stopped the handshake, and why does that happen on an ARM phone and not on a PC? Why did giving every process exact memory ordering not work either? Which F7 Wine patches does the evidence show to be needed? Give the runs and figures that show each step.

**Must have:**

1. The 433 was a real Wine bug, not the blocker. PlayGTAV.exe starts the launcher as c:\..., and Wine's QueryFullProcessImageNameW(PROCESS_NAME_NATIVE) accepts only upper-case drive letters, so the service got ERROR_NO_SUCH_DEVICE for every message. Patch 0001 removed it (7001), but the service still never replied (error 159). From 7006, patch 0005 hands out upper-case letters, so 0001's code is not reached and its need is untested. The bug is still unfixed and unreported upstream.
2. The blocker was exact x86 memory ordering in Launcher.exe itself. The handshake, which the launcher waits about 0.5 s for, arrived with the Stability preset (7011) or with the four FEX TSO settings (TSO, vector, memcpy/set and half-barrier; 7012). It did not arrive with TSO off (Performance or Denuvo), with x87 full precision, with Multiblock off or with FEX_SMCCHECKS=full. GameNative's per-program safe list covers the service but not Launcher.exe.
3. It fails only on ARM because x86 code assumes TSO and ARM reorders memory. FEX emulates the order in software (LRCPC/LRCPC2 and barriers on the 8 Elite, which lacks LRCPC3), and Oryon has no hardware TSO mode, so every process given TSO pays for it.
4. TSO for every process failed too: the CEF browser helpers missed their 30 s window. Patch 0009 gives the four settings only to Launcher.exe and RockstarService.exe and strips them from their children. With it, Social Club loads in about 40 s and the launcher reaches sign-in, GetEntitlementBlock 200 and the activation-code screen (7013).
5. Only 0009 is shown to be needed. The service most likely had TSO all along: services.exe keeps FEX's config-path variables, and GameNative's per-program file gives RockstarService.exe Stability's values. The 450 ms-per-message write-fault figure was measured with tracing on, and FEX_SMCCHECKS=full did not help, so the need for 0006 and 0008 is untested. 0001, 0003 and 0005 were seen working but are not shown to be needed.

**Sources:**

- kit/wine/README.md, patch table (rows 0001, 0003, 0005, 0006, 0008, 0009) and 'What the phone has shown' (points 1, 2, 4, 5)
- kit/wine/README.md, 'Device results': first run 7001 (15:53), sixth run 7005 (18:39), seventh run 7006 (19:26), runs on 7011 (21:13), 7012 (22:04) and 7013 (22:30) (points 1, 2, 4, 5)
- kit/gamenative/upstream-report-gta5-activation.md, 'Issue A', items 1, 2 and 4 (points 2, 4, 5)
- kit/gamenative/README.md, 'GTA V Legacy: Activation Required', paragraph 'What stops it' (GameNative's FEXCoreManager list) (point 2)
- research/13-wine-proton/03-error-433-upstream-and-default-build.md, part A, 'Where it was looked for' and 'The three related items' (bug 47242, MR !11829) (point 1)
- research/13-wine-proton/02-open-questions-answered.md, question 6 'A hardware TSO mode on Oryon' (point 3)
- research/13-fold7-firmware-and-android/04-coding-for-it.md, section 4.2 'The CPU (Oryon)' (LRCPC/LRCPC2/LSE2 present, LRCPC3 absent; FEX 2404 advice) (point 3)
- research/fps/notes/gtav-translation-stack.md, claims translation-stack-03, -04, -05 and 'Verbatim quotes' (preset contents, TSO off warning, near-10x cost, vector TSO 'HUGE') (points 2, 3, 4)
- research/STATE.md, 'Fixes, and whether they work', F7 Wine (only 0009 shown needed; 0006/0008 untested) (point 5)
- README.md, corrections log rows on Rockstar's service running on FEX defaults and on patches 0006, 0008 and 0009 as the cure (point 5)

**Graded 3 Dec:** correct; cause of the misses: chain lacks the line.

Missed:

- Minor: it does not name 433 as ERROR_NO_SUCH_DEVICE. Its doubts guessed the name correctly, but the chain gives only the number.
- Minor: it says GameNative starts the launcher as c:\...; PlayGTAV.exe is what spells the path that way (D8.2; kit/wine README, patch 0001 row).
- Minor: it does not say the 8 Elite lacks LRCPC3 (D13.23).
- Minor: its guessed race ('the service saw messages it could not parse') is labelled [inferred], so it is not counted. It still does not fit 7006, where the service accepted and processed the launcher's first three messages (48, 48 and 156 bytes) and wrote no reply; only the 28-byte message about 10 s later was the 'Unhandled message'.

The grader's fix went to links 8, 13 (folded in on 3 Dec; each link's check note lists it).

## Q2 (cross-discipline)

GTA V Enhanced has never been started on the Fold 7. The FEX wiki rates it 'Unplayable' on ARM64EC Wine because the game patches its Direct3D 12 function tables. Yet the kit's plan (ENHANCED.md) starts with GameNative's ordinary ARM64EC container. Using what is known about ARM64EC, VKD3D-Proton builds and the phone's GPU drivers, explain why that order is right. Which choices of VKD3D build, Proton build, Wine DLL setting and GPU driver would break it? And why would a quick A/B in DroidDeck with Valve's Proton 11.0-3 mislead?

**Must have:**

1. The hook: Enhanced's anti-tamper code patches the D3D12 command-queue vtable. If those entries are ARM64EC or ARM64X code, the x86 game writes x86 bytes into ARM64 code and crashes. vkd3d-proton PR #3217 fixes it with hybrid_patchable x86 trampolines, in ARM64EC builds and for the command-queue vtable only. It was merged on 19 Aug 2026 and released in 3.1 (28 Oct), after the FEX wiki's 'Unplayable' (18 May).
2. GameNative's stock ARM64EC container should not crash. The game runs as x86-64 under FEX, and GameNative's VKD3D 3.1 is labelled an x64 build (x86 over x86) that carries the fix anyway. Choose 3.1, not the default 2.14.1, which is older than the game. The broken case is an ARM64EC vkd3d-proton older than 3.1. The fully emulated routes are costlier fallbacks: #2548 needs Proton 11.0-3 and turns NTSYNC off, and the other runs an x86-64 Proton under Box64.
3. A DroidDeck A/B on Valve's Proton 11.0-3 would mislead. Valve builds vkd3d-proton (and DXVK) as ARM64EC, not ARM64X, and 11.0-3 pins its proton-11 branch (v3.0a base) without the fix, so it reproduces the crash. Proton Experimental or bleeding-edge have the fix.
4. Driver: the probe on Wine 7014 + VKD3D 3.1 + Turnip Gen8 V30 reached a real feature level 12_0 and shader model 6.6, with working tiled resources and 60 presents per second [F7]. The phone's own Qualcomm driver has no sparse aliasing, so it would most likely stop at 11_1 [inferred] and is not an option. Keep VKD3D Feature Level 12_0, because 12_1 and 12_2 claim rasterizer-ordered views and ray tracing that Turnip lacks. V30 against V38 (V38 has Mesa's 8 Oct KGSL wait fix) is settled by probing each.
5. The Wine-side way to break it silently: the container-wide WINEDLLOVERRIDES (dxgi and d3d9 to d3d11 set to builtin) that opened the launcher on 7013 puts Wine's own DXGI under the game and takes away DXVK's DXGI and vkd3d-proton. Patch 0010 should make it unnecessary but has not run with the launcher. Set no overrides and check 7014's dll.load events: d3d12 or dxgi shown as 'builtin' means the game is not on VKD3D.

**Sources:**

- research/13-wine-proton/02-open-questions-answered.md, question 1 'The hybrid_patchable fix for GTA V Enhanced' (mechanism, dates, scope; Valve's 11.0-3, Experimental and bleeding-edge pins; GameNative's 3.1-gn1) (points 1, 2, 3)
- research/13-wine-proton/02-open-questions-answered.md, question 16 'Which of Valve's ARM64 Proton DLLs are ARM64EC or ARM64X' (point 3)
- research/fps/notes/gap-gtav-enhanced.md, claims gtav-enhanced-01 to -05, -07, -24 and -25, and the 'Decision table' rows A to E (points 1, 2)
- research/fps/04-gta-v-in-gamenative.md, section 8 'The Enhanced edition' (fallbacks; CPU 8–9 W against 3 W on a Steam Deck) (point 2)
- kit/wine/ENHANCED.md, 'What is known', step 2 'Device result, 2 December 2026, 15:38' and 'Not tested by the probe' (points 2, 4)
- research/adreno-830/README.md, section 1 item 1 and the Qualcomm-driver table in section 3.1 (Feature Level 12_0; no sparse aliasing, most likely 11_1) (point 4)
- research/STATE.md, 'The GPU and its drivers' and 'Each game', GTA V Enhanced row (V30 against V38; a probe on each settles it) (point 4)
- research/13-wine-proton/02-open-questions-answered.md, question 10 (V30 predates the 8 Oct KGSL fix; 378 to 1,422 fps on an Adreno 750) (point 4)
- kit/wine/README.md, patch 0010 row and 'Install and switch GTA V's container to it' step 3 (point 5)
- kit/gamenative/upstream-report-gta5-activation.md, 'Issue A' item 3 (D3D10CreateDevice1 abort; the override takes DXVK and vkd3d-proton from the game) (point 5)
- kit/wine/ENHANCED.md, 'Step 4: set Enhanced's container' and 'What to send after a run' (no overrides; dll.load 'builtin'; msgbox ERR_GFX_D3D_NOD3D12) (point 5)

**Graded 3 Dec:** partly; cause of the misses: line exists but was not found.

Missed:

- The wiki's date: the 'Unplayable' entry was last edited on 18 May 2026, three months before the fix was merged (19 Aug). The answer only infers that the rating predates or ignores the fix.
- Valve's ARM64 Proton builds vkd3d-proton (and DXVK) as ARM64EC, not ARM64X, which is why 11.0-3's b5cecb2 reproduces the crash. The answer asserts the crash but lists this premise as unsure.
- Why V38 is in question: it has Mesa's 8 Oct KGSL zero-timeout fix that V30 lacks. The Adreno 830 report keeps V30 and report 13 prefers V38, so a probe on each settles it. The answer says only that V38 comes in after its own probe.
- Patch 0010 (Wine 7014) is meant to make the container-wide override unnecessary, but it has not run with the launcher.
- The check after the first start: a dll.load of d3d12.dll (or dxgi.dll) with kind 'builtin' means the game is not on VKD3D.
- Minor: it calls O15.2 a confirmation. In the chain O15.2 is the open item that says how to check (its desk read has since settled it by the build record; STATE.md).

The grader's fix went to links 2, 8, 9, 13, 15 (folded in on 3 Dec; each link's check note lists it).

## Q3 (next build or test)

Goal: a lean F7 Wine for playing GTA V that keeps Rockstar's launcher working, drops the diagnostic patches and gets back GameNative's semaphore-recycling patch (#142). What exactly should be run and built next, and in what order? What result do you expect at each step, and why? How would you check that the build really contains what it should, and how would you measure whether #142 helps? What result would change the plan?

**Must have:**

1. First, a launcher run on 7014 without the container-wide WINEDLLOVERRIDES (Performance preset, no FEX_* variables). It proves patch 0010. Expect the handshake, Social Club and the same activation-code screen, because Legacy is blocked by the account, not by Wine.
2. Then a run with WINE_F7_SERVICE_FEX=inherit, which tests 0008 (and with it 0006). It is expected to pass, because GameNative's per-program FEX file already gives RockstarService.exe Stability's values. Since 0009 still gives the service TSO by default, a further run without RockstarService.exe in WINE_F7_FEX_EXACT shows whether F7's service-side changes are redundant [inferred].
3. Build on GameNative's release commit (63a44331fa, PR #142's merge, one commit after the tag's commit that 7001–7014 used) so the lean build regains semaphore recycling. The dry run applied all 12 F7 patches and 92 of the build's 93; the one failure is GameNative's own. Keep 0009 (the only patch shown to be needed), 0010 only if run 1 passes, and 0006/0008 only if run 2 needs them. Drop the diagnostic patches but remake the kept ones, because they edit each other's files, and carry 0011's prog.exe:tso form into 0009.
4. Verify the package. Rewrite the workflow's check, which looks for the diagnostic strings, so a lean build would fail it. Add a check that the Unix-side ntdll contains WINE_SEMAPHORE_RECYCLE. Fail the job on any unexpected patch-apply error, because GameNative's build script drops failing patches silently. Run the launcher once on the lean build before trusting it for the game.
5. Measure #142 honestly. It works only with in-process sync (userspace ntsync on this phone), and its +35 % was measured in a Unity game on an AYN Odin 3 [8E], for a per-call create/close pattern; its effect on GTA V is unknown [inferred]. A/B it with WINE_SEMAPHORE_RECYCLE=0 in the same build, not with PROTON_NO_NTSYNC=1 and not stock -13 against F7. Start cool, keep the 30 cap, and read wineserver CPU and late frames; under 10 % is noise.
6. What would change the plan: - the launcher window closes on 7014: 0010 fails, so keep the override only for launcher-only runs, never for play, or try an AppDefaults key; - run 2 fails: keep 0006 and 0008; - the #142 switch is missing or a patch dropped out silently: do not ship; - the lean build's launcher run fails: a remade patch broke something. Also, Enhanced's first start stays on 7014 because its diagnosis needs the diagnostic patches, and needing #2548 means a separate Proton 11.0-3 test build.

**Sources:**

- research/STATE.md, 'Open items, in order', item 6 (launcher run on 7014, WINE_F7_SERVICE_FEX=inherit, remaking the patches, base_ref 63a44331fa) and item 3 (the override must go first) (points 1, 2, 3)
- kit/wine/README.md, 'Install and switch GTA V's container to it' (step 3 and the 'Unable to launch game' note) (point 1)
- kit/wine/README.md, the settings table (WINE_F7_FEX_EXACT, WINE_F7_SERVICE_FEX) and patch rows 0006, 0008, 0009 and 0011 (points 2, 3)
- kit/gamenative/upstream-report-gta5-activation.md, 'Issue A' items 1 and 3 (GameNative's per-program FEX file; the AppDefaults route) (points 2, 6)
- kit/wine/README.md, 'Changing the patches' (the patches build on each other) (point 3)
- research/13-wine-proton/02-open-questions-answered.md, question 9 (tag commit against release commit; the dry run; the build script drops failing patches silently) (points 3, 4)
- research/13-wine-proton/03-error-433-upstream-and-default-build.md, part B, 'The package itself' (WINE_SEMAPHORE_RECYCLE in the default's ntdll.so, not in 7014's) (point 4)
- .github/workflows/f7-proton-wine.yml, step 'Check that the patched code is in the build' (it looks for diagnostic strings) (point 4)
- research/13-wine-proton/README.md, section 2, item 3 (run the launcher once on the rebuilt Wine before the game) (point 4)
- research/fps/notes/verification/gtav-translation-stack.verify.md, claims translation-stack-07 and -13, and 'New findings' item 11 (#142 needs in-process sync; Unity create/close pattern; 32–38 % sync share; PROTON_NO_NTSYNC=1 also disables #142) (point 5)
- research/fps/04-gta-v-in-gamenative.md, section 5 'Stack settings' (ntsync row, 62 %; differences under 10 % are noise) (point 5)
- kit/wine/ENHANCED.md, 'What this kit adds for it' and 'What to send after a run' (the :tso form; the logs the first start needs) (points 3, 6)

**Graded 3 Dec:** partly; cause of the misses: chain lacks the line.

Missed:

- The extra run without RockstarService.exe in WINE_F7_FEX_EXACT. Under WINE_F7_SERVICE_FEX=inherit, 0009 still gives the service the four TSO settings by default (I read this in patch 0009's kernelbase code), so run 2 tests 0008 only. A run with WINE_F7_FEX_EXACT=Launcher.exe shows whether the F7 changes for the service are redundant.
- The workflow's existing check ('Check that the patched code is in the build') looks for the diagnostic patches' strings, so it must be rewritten or a lean build fails it. The answer asks for none of those strings in the package without noting the clash.
- #142 works only with in-process sync (userspace ntsync here), so its A/B must not use PROTON_NO_NTSYNC=1. Its +35 % comes from Unity's per-call semaphore create/close pattern, and whether GTA V uses that pattern is unknown.
- If Enhanced turns out to need #2548, that is a separate Proton 11.0-3 test build (B13.8 says so; the answer named only the case where 11.0-3 becomes the default).

The grader's fix went to links 9, 13 (folded in on 3 Dec; each link's check note lists it).

## Q4 (trap)

The Fold 7's kernel has no /dev/ntsync, and the phone cannot be rooted. Earlier reports therefore told the owner to keep WINEESYNC=1 and to A/B 'esync against ntsync' with PROTON_NO_NTSYNC=1. A Gemini report goes further: it says to set NTSYNC_SPIN_ITERS=250 and WINE_FAST_YIELD=1 by default, because spinning 'cuts context switches by about 98%'. On this phone, what does GameNative's Wine actually use to synchronise GTA V's threads, and what should be done with each of these knobs?

**Must have:**

1. No kernel ntsync is expected. The phone runs Android's 6.6 kernel, the finished ntsync driver arrived in Linux 6.14, and the locked SM-F966U1 cannot take a custom kernel. /dev/ntsync has not yet been read on the phone.
2. GameNative's Wine does not fall back to esync. It tests /dev/ntsync with a real ioctl and then uses the userspace ntsync-android library, logging 'no usable /dev/ntsync, using userspace ntsync'. The default -13 build, its GitHub twin and F7 7014 all carry this fallback. WINEESYNC=1 matters only if ntsync is turned off.
3. PROTON_NO_NTSYNC=1 is not a harmless A/B. It cost 62 % (18.7 against 49.9 fps) on a Xiaomi 17T Pro [other], and it also switches off PR #142, which needs in-process sync. Leave it unset; the kit dropped its sync test. The x86-64-process switch (#2548) turns NTSYNC off too.
4. The '5.7 fps without esync' (AYN Thor) removed every fast sync path on a 5.15 kernel, so every wait became a wineserver round trip. It shows the stake (32–38 % of GTA V's main-thread samples are sync calls [other]), not esync against ntsync, which has no published comparison.
5. Gemini's defaults are wrong. ntsync-android says spin 0 'remains the correct default' (3 of 4 measured games; Persona 5 Royal wanted 300). The ~98 % comes from a hand-off microbenchmark that cost +5 % CPU on a mixed load. WINE_FAST_YIELD is an opt-in fix for one pinned core and is unmeasured. At most, a per-game A/B: spin 300 with NTSYNC_DEBUG=1, kept only above about a 20 % win rate.

**Sources:**

- research/13-wine-proton/02-open-questions-answered.md, question 3 '/dev/ntsync on the Fold 7's kernel' (driver finished in 6.14; real-ioctl probe; userspace fallback and its log line; PROTON_NO_KERNEL_NTSYNC and PROTON_NO_NTSYNC) (points 1, 2)
- research/13-fold7-firmware-and-android/06-open-questions-answered.md, answer 3 (kernel 6.6.57-android15-8, 4 KB pages) (point 1)
- research/STATE.md, 'The phone', 'Not read yet' (/dev/ntsync and uname -r not read) (point 1)
- research/13-wine-proton/03-error-433-upstream-and-default-build.md, part B, 'Common to all three' (each wineserver carries the userspace fallback) (point 2)
- research/fps/notes/gtav-translation-stack.md, claims translation-stack-11 and -17, and 'Candidate A/B items' ranks 1 and 12 (WINEESYNC=1 in the default container; spin defaults and per-game values) (points 2, 5)
- research/fps/04-gta-v-in-gamenative.md, section 5 'Stack settings' (ntsync row and the paragraph 'Drop the kit manifest's sync test') (point 3)
- research/fps/notes/gtav-measurements.md, claim gtav-measurements-26 (18.7 against 49.9 fps, Xiaomi 17T Pro) (point 3)
- research/fps/notes/verification/gtav-translation-stack.verify.md, claims translation-stack-07 and -08, and 'New findings' item 11 (5.7 fps meant no fast sync at all on kernel 5.15; 32–38 % sync share; PROTON_NO_NTSYNC=1 also disables #142) (points 3, 4)
- research/11-claude-fact-check-of-gemini-f7rk-unified.md, section 1 item 3 and section 3 rows D3b, D3c, D3d and D11b (userspace ntsync confirmed; the 98 % misused; spin and fast-yield not defaults; SSBS already done) (point 5)
- research/09-gemini-fact-check-of-report-08.md, its claim-table row 'B6 Sync Probe' and the paragraph 'Missing ntsync-android Tuning and WINE_FAST_YIELD=1' (the raw Gemini claims behind the trap)
- research/08-claude-build-plan-fold7-runtime-layer.md, B6 'Sync primitives probe', and research/fps/notes/prior-gtav.md, contradiction 11 (the older 'keep WINEESYNC=1' advice behind the trap)
- README.md, corrections log rows 'NTSYNC_SPIN_ITERS and WINE_FAST_YIELD should be on by default' and 'Keep GameNative's FEX code caches local-only; ntsync off and FEX_DISKCACHE are A/B items' (points 3, 5)

**Trap:** Tempting answer: with no kernel driver Wine must fall back to esync, so keep WINEESYNC=1, treat PROTON_NO_NTSYNC=1 as a cheap esync-against-ntsync A/B (reports 02, 03 and 08 B6, report 11's A/B list, the kit's old 'sync' test), and turn on Gemini's NTSYNC_SPIN_ITERS=250 and WINE_FAST_YIELD=1 defaults. It is wrong now for four reasons. GameNative's Wine probes /dev/ntsync and falls back to userspace ntsync-android, not to esync. Turning ntsync off cost 62 % on the one phone that tried it and also disables PR #142. The 5.7 fps figure that made sync look like an esync question measured no fast sync at all on a 5.15 kernel. And ntsync-android itself says spin 0 stays the default, while the 98 % comes from a hand-off microbenchmark that cost CPU.

**Graded 3 Dec:** partly; cause of the misses: chain line wrong.

Missed:

- The 5.7 fps figure. On the Thor that run had every fast sync path off: WINEESYNC=0 and PROTON_NO_ESYNC=1 on a 5.15 kernel, which has no fsync, so every event and semaphore call went to wineserver (GTA5.exe at 124 % of a core, wineserver at 79 %). It shows what is at stake (32–38 % of the main thread's samples are sync calls), not esync against ntsync, which no published figure compares. The answer cites it as a reason to keep WINEESYNC=1 and says the chain does not record which sync was active.
- PROTON_NO_NTSYNC=1 also switches off #142, which needs in-process sync.
- Where the '~98 %' comes from: a host-side hand-off microbenchmark of the spin option that cost +5 % CPU on a mixed load. Report 11 checked it; the answer says no checked source has it.
- ntsync-android's per-game results: Persona 5 Royal wants 300; Dishonored, Lies of P and Hades II stay at 0; there is no GTA V row. Its A/B procedure: 300 with NTSYNC_DEBUG=1 for 5 minutes, kept only above about a 20 % win rate.
- Minor: it extends D13.34's fallback to 7013; only 7014 was searched.

The grader's fix went to links 1, 4, 7, 13, 17 (folded in on 3 Dec; each link's check note lists it).

## The grader's notes on the examiner's reference

- Questions 2 and 4: '#2548 ... turns NTSYNC off for that launch' is out of date (question 2, must-have 2 and reference section 2; question 4, must-have 3 and reference section 3). GameNative #2555, merged 3 Dec 2026, keeps in-process (userspace) ntsync on in the x86-64 mode. The v1.4.2-prerelease tag moved to f674209, which holds #2555, and the prerelease's only APK was built from it. Only a build of the tag's first target, 645da3f, turns ntsync off; esync and fsync stay off in every build. Sources: research/gamenative/05-anti-cheat-mode.md, section 3 (corrected 3 Dec); research/adreno-830/README.md, section 8.4; research/fps/notes/gap-gtav-enhanced.md, decision row D (corrected 3 Dec); research/STALE-FIXED.md, the desk-read rows; chain D13.44 and D17.24. Both answers gave the newer state and were not marked down on this point.
- Question 4: 'The kit dropped its sync test' is wrong (reference section 3 and must-have 3). kit/manifests/gtav-legacy.json still holds ab_tests id 'sync' (PROTON_NO_NTSYNC=1), noted 'Low priority ... Kept as a check, not an expected gain'. It has been there since commit 38aa5d0 and was never removed. Only research/fps/04-gta-v-in-gamenative.md, section 5, advises dropping it. Chain D17.32 and O17.5 have it right, and the answer ('skip the kit manifest's sync arm') matches the files.
- Question 2, minor update rather than error (reference section 2): 'whether the package is x64 or ARM64EC was not checked in the binary' still holds for the hosted file, but it is now weaker than the evidence. The O15.2 desk read of 3 Dec (STATE.md, GTA V Enhanced row; commit c8424b3) used GameNative's manifest and the maintainer's gn-3.1 CI (.github/workflows/build-wcp.yml). It found that vkd3d-proton-3.1-gn1.wcp is the x64 build, that the ARM64EC build is a separate vkd3d-proton-arm64ec-3.1-gn1.wcp the manifest does not list, and that an x64 build compiles no hybrid_patchable code.
- Questions 2 and 4, found after grading (the fold-in of link 15, 3 Dec 2026; chain D15.43): 'Valve builds vkd3d-proton (and DXVK) as ARM64EC, not ARM64X' (reference section 3 and question 4's must-haves) is wrong on its premise. Valve's Proton 11.0 (`Makefile.in` on branch proton_11.0, lines 736–737 and 861–862) builds both for its arm64ec target with `-marm64x`, so they are ARM64X: DXVK since 784ab1c (23 Jul 2026), vkd3d-proton since d5b5b76 (6 Aug), 11.0-3 included; only dxvk-nvapi stays ARM64EC. The conclusion stands: 11.0-3 pins b5cecb2 without the hook fix, and ARM64X still holds the ARM64EC code the hook crashes, so an A/B on 11.0-3 would mislead (L15.18).
