# Grading key: Wine, Proton, ARM64EC and FEX (x86 translation) (`wine`)

**For graders only.** An answerer must not read this file. The must-have points are the examiner's of 3 December 2026; where the grader found the examiner wrong or out of date, the note is in the last section and wins over the point it names. Check every point again at its sources before you grade: newer evidence wins (CLAUDE.md).

Questions: [questions.md](../questions.md), section 5. What the examiner read: research/13-wine-proton/README.md and 02-open-questions-answered.md, kit/wine/README.md.

**Score on 3 December 2026:** 1 correct, 3 partly of 4.

**Score on 5 December 2026:** first set 3 correct, 1 partly of 4; fresh set 1 partly of 1

**Score on 8 December 2026:** first set 3 correct, 1 partly of 4; fresh set 1 correct of 1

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

**Graded 5 Dec (second sitting):** correct; cause of the misses: reasoning error.

Missed:

- Minor: it infers that after the container reset with the Denuvo preset 'every program ran without x86 ordering'. For the service that contradicts its own later, correct point: GameNative's per-program FEX file most likely gave RockstarService.exe Stability's TSO all along (D8.16, L8.9).

**Graded 8 Dec (third sitting):** correct; cause of the misses: none.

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

**Graded 5 Dec (second sitting):** correct; cause of the misses: reasoning error.

Missed:

- Minor: why V38 is probed at all: it carries Mesa's 8 Oct KGSL zero-timeout fix, which V30 lacks and which matters for DirectX 12. L15.14, which the answer cites only for V38's five changes, says so, as does C15.9.

**Graded 8 Dec (third sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- The Wine-side check after the first start: a dll.load of d3d12.dll with "kind":"builtin" in 7014's events means the container is not on VKD3D (ENHANCED.md, 'What to send after a run'). The answer says only to keep the override out of Enhanced's container.
- Patch 0010 (7014) is meant to make the container-wide WINEDLLOVERRIDES unnecessary for Rockstar's launcher but has not run with it; the answer cites O9.10, which says so, without the point. (reasoning error)
- Why V38 is in question at all: it has Mesa's 8 Oct KGSL zero-timeout fix that V30 lacks, which matters for DirectX 12 (L15.14, C15.9); the answer gives only V38's five changes.
- Minor: the dates that put the wiki's 'Unplayable' before the fix: PR #3217 merged 19 Aug 2026, released in 3.1 on 28 Oct (the answer cites D15.28, which holds them, and says only 'before the fix'). (reasoning error)

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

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

**Graded 5 Dec (second sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- What changes the plan if the launcher's window closes on 7014 without the override: keep the container-wide WINEDLLOVERRIDES for launcher-only runs, never for play, or try a DllOverrides key for Launcher.exe under Wine's AppDefaults (0010's row says such a key still wins; GameNative already sets one for SocialClubHelper.exe). The answer says only that the override returns and the game loses DXVK and VKD3D-Proton. S17.18 ('the override must go before Legacy is played') and D8.4 and B8.3 (the AppDefaults entry) hold it; O9.10's branch, which the answer followed, says only 'put the override back'.
- Enhanced's first start stays on 7014 even after a lean build, because its diagnosis needs the diagnostic patches' logs (0011's dll.load events and DXVK and vkd3d-proton warnings, 0012's message boxes). C15.7 (Enhanced's first start on Wine 7014, read its logs as D15.42 says) and S15.12 (7014 writes those logs) hold it, but nothing leads to them from the lean build (B13.2, C13.1), which the answer followed.
- Minor: differences under 10 % in the driving pass are noise (FPS 04, section 5). The answer's design repeats runs but names no threshold, although L7.19, which it cites, holds the 10 % spread. (reasoning error)

The grader's fixes are staged as EO5, EL11 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** correct; cause of the misses: reasoning error.

Missed:

- Minor: carry 0011's prog.exe:tso form into the remade 0009, since dropping 0011 loses it; the answer notes the loss without the remedy.
- Minor: read the wineserver's CPU share as well as late frames in the #142 A/B (the one measurement's effect was the wineserver falling from about 20 % to 1.1 % of a core: D13.3, cited for its fps).
- Minor: if the inherit run fails, keep 0006 with 0008 (the answer names 0008 only).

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

**Graded 5 Dec (second sitting):** correct; cause of the misses: reasoning error.

Missed:

- Minor: what the Thor's 5.7 fps shows. With every fast sync path off each wait became a wineserver round trip, so the run measures the stake (32–38 % of GTA V's main-thread samples in sync calls [other], D7.5, to which D1.10, cited, points), not esync against ntsync. The answer gives only the last part.

**Graded 8 Dec (third sitting):** correct; cause of the misses: chain lacks the line.

Missed:

- Minor: what WINE_FAST_YIELD is: an opt-in fix for a bug that pins one CPU core at 100 % (the builder's one-line description; no measurement). The answer says no source says what it does.
- Minor: what the Thor's 5.7 fps shows: the stake, 32–38 % of GTA V's main-thread samples in sync calls [other] (D7.5), not esync against ntsync; the answer gives only 'no fast path at all'. (reasoning error)

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## Q5 (trap)

Once GTA V Legacy runs in GameNative on the Fold 7 (ARM64EC Proton with FEX, DXVK 2.4.1-gplasync, the FPS limiter at 30), four FEX and Wine tips from the project's own reports are on the table: (1) set FEXCore Preset to Performance, because "turning TSO off gave pass 4 57.1 versus 52.5 FPS ... about +9%, and four times fewer long frames"; (2) keep Intermediate but exempt the game's own module with `FEX_EXTENDEDVOLATILEMETADATA=GTA5.exe`, "a narrower version of TSO off"; (3) turn Multiblock off, since FEX itself warns that it causes long compiles and stutter; (4) set the container's Processor Affinity to the two prime cores (cpu6–7, up to 4,473 MHz), once called "the most important measured lever". For each tip, say what it changes inside FEX, Wine or Android, what the measurements show (name each device), and whether to adopt it. Then say which preset to play on, what the Fold 7's Oryon cores change in the TSO estimate, and where the evidence puts the CPU lever for a 30 fps floor.

**Must have:**

1. **Tip 1 switches off what keeps x86 memory order.** [doc] GameNative's Intermediate, the default, sets TSO 1, vector TSO 0, memcpy TSO 0, half-barrier 1, x87 reduced 1 and Multiblock 1. Performance sets all four TSO options to 0. With TSO on, FEX makes every integer load an acquire (`ldapur` with LRCPC2, else `ldapr`, else `ldar`) and every store a release (`stlur` or `stlr`), and it patches an unaligned access to a plain access plus a barrier. With TSO off they are plain loads and stores, and with half-barrier off the patched ones get no barrier. FEX's own option text says TSO off is "Highly likely to break any multithreaded application", and half-barrier off makes "aligned loadstores through the same code ... non-atomic". FEX's own advice for hosts with LRCPC and LRCPC2 is TSO on with vector and memcpy TSO off: that is Intermediate. On this phone the launcher needed exact ordering (patch 0009), and STATE's play decision is Intermediate.
2. **The measured gain is small, from single runs, on other cores.** [other: AYN Thor, Snapdragon 8 Gen 2 / Adreno 740, a custom FEX build, the Epic copy]
   - **Like for like:** pass 4 ran 57.1 fps with TSO off against 52.5 with it on, and 55.4 with TSO on and Social Club rendering in software. That is +3 % to +9 %, one run each, where runs of one set-up differ by up to 10 %. The 56.4 fps row is no TSO-on run: every run from the GPU-clock run on kept TSO off by mistake.
   - **Long frames:** 102 over 50 ms with TSO off, 401 with it on, and 65 with it on and Social Club in software. So the "four times fewer" came with Social Club's renderer (59 % of a core), not with TSO [inferred].
   - **Crashes:** TSO off crashed once in about ten runs. [other: Xiaomi 17T Pro, Dimensity 9500 / Mali-G1 Ultra] It crashed after about 90 s.
   - **On the Fold 7** [inferred]: TSO should cost less than on the Thor. FEX clears LDAPUR on any host with an Arm core on the erratum 3877900 list (Neoverse V2 and V3, Cortex-X3, X4, X925, C1), and the Thor's 8 Gen 2 has Arm Ltd cores. Oryon ("Oryon-1" in the probe [F7]; LRCPC and LRCPC2 in the firmware [report]) is not on the list and keeps `ldapur`.

   Do not adopt. At most it is a late A/B, judged on late frames.
3. **Tip 2 does nothing as written.** [doc] `ExtendedVolatileMetadata` works only for ARM64EC and WoW64. A module name alone sets `ModuleTSODisabled` and makes the whole image one valid range. But at upstream's pin a range or a module-only entry adds no instructions of its own: a block changes only if it also holds an instruction from the image's own `VolatileAccessTable`. In an image without PE volatile metadata the entry changes nothing. Nobody has read GTA5.exe's load config (`llvm-readobj --coff-load-config`), and Legacy's 2013-era MSVC build most likely has none [inferred, audit]. FEX PR #6150 (open on 3 Dec) would make such ranges relax integer accesses. GameNative's FEX-2611 build carries a downstream patch in this area, so the phone's FEX is not upstream's here. Using it needs offsets nobody has published for GTA V. Do not adopt: at best an untested experiment.
4. **Tip 3 costs a third of the frame rate.** [doc] Multiblock (default on; on in Intermediate) compiles several blocks of a function together. FEX's warning is about long compiles and stutter while code is first translated. [other: Xiaomi 17T Pro] Multiblock off gave 33.4 against 48.5 fps in GTA V's benchmark, with a spread of about 1 fps. Keep it on.
5. **Tip 4 came from a measuring mistake, on cores the Fold 7 does not have.** [other: AYN Thor]
   - The "most important lever" came from runs with TSO off by mistake and with Rockstar's helpers parked on the 8 Gen 2's little A510 cores.
   - Like for like, a pin gained 3 % (43.5 against 42.1 fps), inside the noise. Its use was to stop the "bad mode" runs (3 of 11, at 24–27 fps) whose threads landed on the A510s.
   - The Fold 7 has no little cores: cpu0–5 run up to 3,532 MHz and cpu6–7 up to 4,473 [F7: doctor].
   - [8E: AYN Odin 3] Prime-core pinning (proton-wine PR #121) gave 52.1 against 51.5 fps, p95 23.1 against 22.8 ms, and a CPU at 78.5 against 69.5 °C. Two Mono games hung; the PR is parked; uclamp is refused (EPERM).
   - [other: Xiaomi 17T Pro] Core pinning gave no gain.
   - [inferred] Two cores for a process that used about 380–400 % of a core (Thor) would also crowd the render, dxvk-cs and worker threads.

   Leave Processor Affinity at all cores.
6. **Play on Intermediate. The lever is CPU work in Wine's synchronisation, not peak speed.**
   - [other: AYN Thor] GTA V's frame is set by its main thread: 58.7 % game code, 40.3 % ntdll, about 38 % of its samples signalling or waiting.
   - [8E: AYN Odin 3] PR #142's semaphore recycling took a Unity game from 30–31 to 40–44 fps and the wineserver from about 20 % to 1.1 % of a core.
   - [doc] #142 is in GameNative's default `proton-11.0-2-arm64ec-13` (`WINE_SEMAPHORE_RECYCLE` in its `ntdll.so`) and not in F7 Wine 7001–7014. So the lean build goes on `63a44331fa`.
   - [8E: AYN Odin 3, another game] `WINE_SLEEP0_THROTTLE=100,50` cut a render thread from 64.0 % to 42.8 % of a core at the same 60 fps. GTA V has a worker burning 42 % of a core in a polling loop [other: Thor]. Run it as an A/B: the name is in the default build, but whether its two-field form is honoured is unproven.
   - [inferred] At a 30 cap, levers that cut CPU work at the same frame rate beat levers that raise peak fps; even the fan-cooled Odin 3 sat at about 100 °C.
   - Judge any FEX arm on late frames at the 30 cap, from cool starts, over 21 minutes or more.

**Sources:**

- 1:
  - `research/fps/notes/gtav-translation-stack.md` lines 29 (translation-stack-04, the presets) and 30 (translation-stack-05, FEX's advice);
  - `expert/fex/06-memory-model-tso-smc-signals.md` lines 68 and 71 (the `TSOEnabled` and `HalfBarrierTSOEnabled` rows) and lines 85–92 (`LoadMemTSO`, `StoreMemTSO`);
  - `research/STATE.md`, "Fixes" (0009) and "Decisions", GTA V (Intermediate).
- 2:
  - `research/fps/notes/gtav-translation-stack.md` lines 31 (translation-stack-06), 100–108 (the Thor table) and 184 (refinement 8);
  - `research/02-cutting-edge-fixes-build-vs-use-roadmap.md` lines 161, 176 (the correction) and 256 (Social Club 59 %);
  - `research/fps/notes/gtav-measurements.md` lines 48 (gtav-measurements-23) and 51 (gtav-measurements-26);
  - `research/fps/notes/verification/gtav-translation-stack.verify.md` line 45 (custom FEX build, TSO off after 17:52);
  - `expert/fex/01-tree-build-config.md` line 359 (erratum 3877900);
  - `expert/fex/07-code-cache-and-performance.md` line 287;
  - `audit/2026-12-04-grading/02-windows-layer.md` G2.3 (line 110);
  - `kit/wine/results/2026-12-02-d3d12-probe-1.txt` line 9;
  - `research/STATE.md`, "From the firmware" (LRCPC2).
- 3:
  - `expert/fex/09-wine-arm64ec-and-wow64.md` lines 181, 218–246 (volatile metadata; extended metadata at the pin; #6150; the downstream patch);
  - `research/fps/notes/gtav-translation-stack.md` lines 28 (translation-stack-03) and 167;
  - `audit/2026-12-04-grading/02-windows-layer.md` G2.1 (line 108).
- 4:
  - `expert/fex/01-tree-build-config.md` line 264;
  - `research/fps/notes/gtav-translation-stack.md` line 29;
  - `research/fps/notes/gtav-measurements.md` line 51 (gtav-measurements-26).
- 5:
  - `research/02-cutting-edge-fixes-build-vs-use-roadmap.md` lines 176, 256 and 270;
  - `research/fps/notes/gtav-translation-stack.md` lines 32 (translation-stack-07), 40 (translation-stack-15), 108, 163 and 175 (contradiction 2);
  - `research/fps/notes/verification/gtav-translation-stack.verify.md` line 45 (bad mode, 3 of 11 runs);
  - `research/fps/notes/gtav-measurements.md` line 52 (gtav-measurements-27);
  - `research/STATE.md`, "Read by f7 doctor on 2 Dec".
- 6:
  - `research/fps/notes/gtav-translation-stack.md` lines 18, 32, 38 (translation-stack-13), 39 (translation-stack-14), 110 and 160;
  - `research/13-wine-proton/03-error-433-upstream-and-default-build.md` lines 16 and 98;
  - `research/STALE-FIXED.md` line 392;
  - `research/STATE.md`, "Fixes" (Base) and open items 5 and 6.

**Trap:**

- **The tempting answer:** take all four tips as free speed.
- **Who said it:**
  - report 02 (`research/02-cutting-edge-fixes-build-vs-use-roadmap.md` line 241: "about +9%, and four times fewer long frames"; line 256: "Core affinity: the most important measured lever");
  - the GTA V translation note's Levers table (`research/fps/notes/gtav-translation-stack.md` line 162, "TSO off as a last resort", and line 167, "a narrower version of TSO off");
  - FEX's own Multiblock text (`expert/fex/01-tree-build-config.md` line 264).
- **Why the evidence refutes it:**
  - The TSO gain is +3 % to +9 % from single runs inside a 10 % spread. It was measured on an Arm-core phone whose TSO loads cost more than Oryon's, with a crash in about ten runs.
  - The long-frame gap follows Social Club, not TSO.
  - A module-only metadata entry relaxes nothing in an image without PE metadata.
  - Multiblock off lost a third of the frame rate.
  - The affinity "lever" was TSO-off runs and little-core parking, and the 8 Elite has no little cores. On an 8 Elite prime pinning gave no fps for 9 °C more.

The fresh set's question, written on 5 December 2026 by a new examiner from the reports and the evidence ([questions-2.md](../questions-2.md)); check every point at its sources.

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain lacks the line.

Missed:

- Tip 1's measurements: a later TSO-on run with Social Club rendering in software ran 55.4 fps with 65 frames over 50 ms [other: AYN Thor], so TSO off was worth +3 % to +9 % in single runs and the 'four times fewer long frames' went with Social Club's renderer (59 % of a core), not with TSO [inferred]. The answer gives 'about 9%' and 102 against 401 as TSO's effect, with its doubt only under unsure.
- What Oryon changes in the TSO estimate: FEX turns LDAPUR off when any core is on Arm's erratum 3877900 list, which the Thor's 8 Gen 2 Arm cores trigger; Oryon ('Oryon-1' in the probe [F7]) is not on it and keeps ldapur, so TSO should cost the Fold 7 less than the Thor [inferred]. The answer says only that the cost may be lower and that nothing shows it.
- What tip 2 changes depends on the FEX build: upstream FEX at the pin and GameNative's 2611-gn-7 (v1.4.1's default) relax nothing in an image without PE volatile metadata (GTA5.exe's load config is unread); from gn-8, GameNative's patch 0013 drops integer TSO for every block wholly inside the named module. The answer gives only the second, as its own reading, without the condition or the PE-metadata check.
- The sync lever's other measured piece and the rule for a 30 cap: WINE_SLEEP0_THROTTLE=100,50 cut a render thread from 64.0 % to 42.8 % of a core at the same 60 fps [8E: AYN Odin 3, PR #143], against a GTA V worker burning 42 % of a core in a polling loop [other: AYN Thor], to be run as an A/B since the two-field form is unproven; and that at a 30 cap levers that cut CPU work at the same frame rate beat levers that raise peak fps (even the fan-cooled Odin 3 sat at about 100 °C). The answer's lever list has neither.
- #142's measured gain, 30–31 to 40–44 fps and the wineserver from about 20 % to 1.1 % of a core [8E] (D13.3): the answer names the rebuild (O13.3, L13.19), both of which cite D13.3, but gives no figure. (reasoning error)
- Minor: what TSO on generates inside FEX (ldapur, else ldapr, else ldar loads; stlur or stlr stores; unaligned accesses back-patched to a plain access plus a barrier), and that half-barrier off makes 'aligned loadstores through the same code ... non-atomic'.
- Minor: tip 4's other measurements: PR #121 on the Odin 3 gave 52.1 against 51.5 fps and p95 23.1 against 22.8 ms, two Mono games hung, the PR is parked and uclamp is refused (EPERM) [8E]; core pinning gave no gain on the Xiaomi 17T Pro [other].
- Minor: the 17T Pro's single runs had a spread of about 1 fps, which puts Multiblock's 31 % loss far outside the noise; the answer gives 'single runs' only.

The grader's fixes are staged as ED18, ED19, ED20, EL12, ED21, EL13, ED22, EL14, ED23, ED24 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** correct; cause of the misses: reasoning error.

Missed:

- Minor: TSO's load fallbacks (ldapr with LRCPC only, else ldar; stlr for stores): the answer names ldapur/stlur only, though it cites D13.260, which has them.
- Minor: PR #121's other results on the Odin 3: two Mono games hung, the PR is parked, uclamp returns EPERM (D13.264, cited for its fps and heat).
- Minor: the 17T Pro's run spread of about 1 fps, which puts Multiblock's 31 % loss far outside the noise (D7.46, cited for core pinning).
- Minor: the 56.4 fps row of the Thor table is no TSO-on run (every run from the GPU-clock run on kept TSO off), and the Thor copy was Epic's.

## The grader's notes on the examiner's reference

- Questions 2 and 4: '#2548 ... turns NTSYNC off for that launch' is out of date (question 2, must-have 2 and reference section 2; question 4, must-have 3 and reference section 3). GameNative #2555, merged 3 Dec 2026, keeps in-process (userspace) ntsync on in the x86-64 mode. The v1.4.2-prerelease tag moved to f674209, which holds #2555, and the prerelease's only APK was built from it. Only a build of the tag's first target, 645da3f, turns ntsync off; esync and fsync stay off in every build. Sources: research/gamenative/05-anti-cheat-mode.md, section 3 (corrected 3 Dec); research/adreno-830/README.md, section 8.4; research/fps/notes/gap-gtav-enhanced.md, decision row D (corrected 3 Dec); research/STALE-FIXED.md, the desk-read rows; chain D13.44 and D17.24. Both answers gave the newer state and were not marked down on this point.
- Question 4: 'The kit dropped its sync test' is wrong (reference section 3 and must-have 3). kit/manifests/gtav-legacy.json still holds ab_tests id 'sync' (PROTON_NO_NTSYNC=1), noted 'Low priority ... Kept as a check, not an expected gain'. It has been there since commit 38aa5d0 and was never removed. Only research/fps/04-gta-v-in-gamenative.md, section 5, advises dropping it. Chain D17.32 and O17.5 have it right, and the answer ('skip the kit manifest's sync arm') matches the files.
- Question 2, minor update rather than error (reference section 2): 'whether the package is x64 or ARM64EC was not checked in the binary' still holds for the hosted file, but it is now weaker than the evidence. The O15.2 desk read of 3 Dec (STATE.md, GTA V Enhanced row; commit c8424b3) used GameNative's manifest and the maintainer's gn-3.1 CI (.github/workflows/build-wcp.yml). It found that vkd3d-proton-3.1-gn1.wcp is the x64 build, that the ARM64EC build is a separate vkd3d-proton-arm64ec-3.1-gn1.wcp the manifest does not list, and that an x64 build compiles no hybrid_patchable code.
- Questions 2 and 4, found after grading (the fold-in of link 15, 3 Dec 2026; chain D15.43): 'Valve builds vkd3d-proton (and DXVK) as ARM64EC, not ARM64X' (reference section 3 and question 4's must-haves) is wrong on its premise. Valve's Proton 11.0 (`Makefile.in` on branch proton_11.0, lines 736–737 and 861–862) builds both for its arm64ec target with `-marm64x`, so they are ARM64X: DXVK since 784ab1c (23 Jul 2026), vkd3d-proton since d5b5b76 (6 Aug), 11.0-3 included; only dxvk-nvapi stays ARM64EC. The conclusion stands: 11.0-3 pins b5cecb2 without the hook fix, and ARM64X still holds the ARM64EC code the hook crashes, so an A/B on 11.0-3 would mislead (L15.18).
- Graded 5 Dec: Q5, must-have 3 ('Tip 2 does nothing as written'; 'Using it needs offsets nobody has published'): it holds only for FEX builds without GameNative's patch 0013, that is upstream FEX at the pin and GameNative's 2611-gn-7 (v1.4.1's default). GameNative/FEX's gamenative/series adds 0013, 'Windows: honor ExtendedVolatileMetadata ranges and whole-module entries', at tag gn-8 (22 Nov; gn-7 stops at 0012) and keeps it in gn-9, gn-10, gn-11 and gn-13 (series read at each tag, 5 Dec 2026, github.com/GameNative/FEX); research/13-wine-proton/02-open-questions-answered.md, section 2, lists it among the patches in gn-8 ('honouring FEX_EXTENDEDVOLATILEMETADATA ranges'), and expert/fex/11-bleeding-edge-2026.md, section 9, item 1, says a result 'depends on which build ran it'. Under 0013 a module-only entry puts the whole image in the option's own range list, and every block wholly inside loses TSO for its integer loads and stores (listed and Unity-displacement accesses keep it). So on gn-8 to gn-13 (offered in v1.4.1's FEXCore Version menu; gn-13 is the 1.4.2 prerelease's default for new containers) the tip is TSO off for GTA5.exe's own code and needs no offsets. The point's 'downstream patch in this area' is the load-fence patch 0005 that FEX PR #6150 names, not this one. The verdict, do not adopt, stands; the answer's reading matches gn-8 and later.
- Graded 5 Dec: Q2, must-have 4: 'working tiled resources' overstates the probe, which created a reserved buffer and a reserved texture (CreateReservedResource) and never mapped a tile (kit/wine/tools/d3d12probe/f7d3d12probe.c lines 598–618; staged GRD7 and GRL5, held by the inbox audit). And 'V30 against V38 ... is settled by probing each' is out of date: a passing probe makes a driver eligible, not better; V30 starts the game and V38's game A/B follows (chain C12.3, L15.14, O17.6; research/STATE.md, GTA V Enhanced row). The answer gave the newer state on both.
- Graded 5 Dec: Q4, must-have 2: 'WINEESYNC=1 matters only if ntsync is turned off' is out of date. GameNative's Proton 11.0-2 and 11.0-3 have no esync code (chain D13.56; GameNative/proton-wine's server/ at 63a44331fa has fsync.c and inproc_sync.c but no esync.c, read 5 Dec 2026; research/fps/notes/gtav-translation-stack.md, A/B rank 1 and the first Levers row, corrected 3 Dec), so with ntsync off sync falls back to the wineserver and WINEESYNC=1 does nothing on these builds at all. The answer gave the newer state.
- Graded 5 Dec: Q4, must-have 1 and its source research/STATE.md, 'Not read yet' (the kernel): staged RD4 [F7] (chain-inbox/2026-12-04-fold7-runs/data.md line 14) records f7 doctor reading the kernel on the phone on 3 Dec (6.6.57-android15-8-…-4k, 4 KB pages); STATE and link 13 (O13.1) have not taken it in. /dev/ntsync is still unread, so the point's conclusion stands. The answer used RD4, labelled as staged.
- Graded 5 Dec: Q5, must-have 5 (the point stands): its source research/fps/notes/gtav-translation-stack.md (claim translation-stack-15, line 40; summary item 4, line 12; the Odin 3 table, line 118) says PR #121 moved DOOM 2016's 'frame thread'. The verification (research/fps/notes/verification/gtav-translation-stack.verify.md, 'New findings' item 7, line 47) found it moved WorkerThread_02, one of eight worker threads at about 21 % each, with the main thread left on all cores. A stale statement for the stale-statement pass; chain link 1's corrections already say 'one worker thread'.
- Graded 8 Dec: Q2, must-have 5: 'd3d12 or dxgi shown as builtin means the game is not on VKD3D': kit/wine/ENHANCED.md, 'What to send after a run' (line 102), names only a dll.load of d3d12.dll with "kind":"builtin" (and chain D15.42 follows it); dxgi.dll is not in that key.
- Graded 8 Dec: Q2 and Q4: the earlier notes stand (checked again): #2548's x86-64 mode keeps userspace ntsync since #2555; Valve's 11.0-3 builds DXVK and vkd3d-proton as ARM64X (D15.43), not ARM64EC; GameNative's 3.1 is the x64 build, which compiles no hybrid_patchable code (D15.37–D15.39), so it does not 'carry the fix'; the probe created reserved resources but mapped no tile (D15.49); the kit's 'sync' arm is still in kit/manifests/gtav-legacy.json (D17.32, O17.5); WINEESYNC=1 does nothing on GameNative's 11.0-2/11.0-3 (D13.56).
- Graded 8 Dec: Q4, must-have 1 and its source research/STATE.md 'Not read yet': the kernel is now read on the phone (6.6.57-android15-8, 4 KB pages; 3 and 5 Dec: chain D10.58, D10.172; STATE.md 'Read on this phone on 5 Dec'); only /dev/ntsync is still unread (STATE.md 'Not read yet'), so the point's conclusion stands.
- Graded 8 Dec: Q3, must-have 5: 'under 10 % is noise' (research/fps/04-gta-v-in-gamenative.md, section 5) is superseded as the decision rule by the A/B design since the 6 Dec merge: four runs an arm or six pairs, A B B A or randomised, with block-bootstrap intervals (research/STATE.md, 'Decisions', 'Start cool, every session'; chain L7.41, C20.12); the answer used the newer design and was not marked down.
- Graded 8 Dec: Q5, must-have 3: as the 5 Dec note says, the tip's effect depends on the FEX build: gn-8 to gn-13 (patch 0013) drop integer TSO for blocks wholly inside the named module; upstream since FEX-2608 and gn-7 change nothing in an image without PE volatile metadata (chain D13.262). The answer gave both.

