# Report 11 (Claude): fact-check of Gemini's F7RK-Unified document and reconciled build plan

> **Status on 2 December 2026.** [STATE.md](STATE.md) has what is true now; where it and this report disagree, STATE.md wins. Later work overturned these claims made here; the [corrections log](../README.md#corrections-log) gives the current position for each:
> - The Fold 7 runs Android 17 / One UI 9 (corrected by report 12)
> - A frame cap that steps down at thermal headroom 0.85 (corrected by report 12)
> - Ocarina targets: 30 in light scenes, 20 outdoors, on a bare phone (corrected by report 12)
> - GameNative's adaptive cap, power control and Samsung SDK driver are ready to use on the Fold 7 (corrected by FPS research 04)
> - Declare Samsung's performance library or the SDK silently fails (kit patch 0002) (corrected by FPS research 02, 04)
> - The Switch 2 runner accepts caps of 60/30/20/15 (corrected by FPS research 03, 05: in Ocarina only 60, 30 and 20 are real; this report itself rejected the 24 fps step)
> - "Keep GPU clock up" follows thermal headroom; its "6 of 6 runs" was a Swap2-Native measurement (corrected by FPS research 03)
> - The owner of the memory maps is unproven and there is no fix (corrected by FPS research 06)
> - Fold 7 stress stability is "roughly 45–64%" (corrected by FPS research 02)
> - Banana Native runs Kokiri at about 26–30 fps on an Adreno 840, measured, and Turnip is 1.5–2× slower (corrected 3 December 2026: the wiki's figures; the game note's one test gave 22–25.6 against 18 fps, about 1.2–1.4×)
> - Samsung's GOS may throttle sideloaded apps (unverified) (corrected by FPS research 02)
> - Keep GameNative's FEX code caches local-only; ntsync off and FEX_DISKCACHE are A/B items (corrected by FPS research 04)
> - Android 17 broke custom drivers, so the Fold 7 needs GameNative PR #2520 now (corrected by FPS research 06)
> - Banana Native lives at git.eden-emu.dev/moceure/BananaNative (corrected by objects study)
> - "Shipwright-Ports v9.3.1" and Jet Force Gemini PR #35 are not verified (checked 3 December 2026: both exist)
> - "-marm64x" builds of DXVK are unsupported, with no build recipe (corrected by the upstream DXVK research, chapter 15); for VKD3D-Proton too (corrected 3 December 2026: its recipe is in tag v3.1; no release archive of either holds ARM64X DLLs)
> - The Banana/Swap2 app is GPL-3.0-or-later with an MIT core (corrected 3 December 2026: Banana Native's Android app is GPL-3.0-or-later as a whole; Banana Native design study, 06)
> - Only GameNative needs our fork and our key (corrected 3 December 2026: Banana Native F7 is a second fork, signed with the owner's key)
> - A hint session can only hold threads of its own process (in doubt since 14 December 2026: Android 16's service code accepts any thread of the same app; report 15, section 6; untested)

Author: Claude (Anthropic), 30 November 2026. This report checks a Gemini-written document called "F7RK-Unified" (Fold 7 Unified Runtime Kit), which presents itself as an audit of reports 01–09. The document itself is not reproduced here. Its claims are restated in short form as D1–D28 in section 3.

Method: primary sources (source trees, pull requests, release notes, project docs), plus findings from two earlier Claude passes in this session (E1–E11). Before this report was committed, every attribution to our own reports was re-checked against the text in this repository. Three verdicts were corrected in that check (D4c, D15/D24, D19), and so were the first scorecard line and the error list. Figures that could not be traced are marked as such and are not used as measurements.

Status date: 30 November 2026. Device: SM-F966U1, 16 GB, One UI 9 / Android 17, bare phone with no cooler, no root.

The F7RK-Unified document has some real, current version numbers, but its build plan is wrong in its main points. Its most expensive items are already in GameNative or Banana Native, cannot be built as written, or rest on numbers we could not trace. The plan stays as it was before: a thin launcher, separately updated back-end apps and a shared performance governor. Add four new things to it: GameNative PR #2520, the FEX disk cache, a check that the Samsung Performance SDK actually loads, and a cap ladder that uses divisors of 120 Hz.

## 1. Bottom line

1. **Android 17 crash fix (D2): mostly right, wrong commit.** GameNative PR #2520 was merged on 27 Nov 2026 as commit 7a79381, after v1.4.1 shipped on 25 Nov. e69451f is one of the branch's commits, not the merge. The PR says libvortekrenderer.so "has no source in this repo" and still crashes, so Vortek can be hidden but not rebuilt.
2. **SSBS backport (D3, D11): already done.** GameNative's proton-wine already carries the upstream SSBS fix (PR #89, switched back on by PR #123, a port of Wine MR !12262). The proposed backport is redundant.
3. **ntsync spin tuning (D11): wrong default.** ntsync-android's layout v10 is real. Making NTSYNC_SPIN_ITERS=250 a default contradicts the library's own advice that 0 stays the default.
4. **FEX and DXVK versions (D12, D13): real.** FEX 2611.1 (11 Nov), FEX_DISKCACHE, DXVK 3.2 (26 Nov), VKD3D-Proton 3.1 (28 Oct) and K1r0h's lazy-AFP patch with its 7.3% → 0.75% Snapdragon 8 Elite measurement all exist (*3 Dec 2026:* the build now lives at K1r0h/FEX-xla as a pre-release; the figure is FPCR writes as a share of the process's CPU time, on an 8 Elite device it does not name). The lazy-AFP figure was measured in FFXIV, not GTA V, and the patch is in neither upstream FEX nor GameNative.
5. **com.tencent.ig flavor (D6, D9): reject it.** Its throttling numbers have no method behind them, and earlier evidence found that the clamp holds regardless of package name.
6. **Switch 2 runner (D4, D16–D19): mostly duplicates existing work or would not work.** The AHardwareBuffer alias already exists in the Banana/Swap2 lineage under a different header. onTrimMemory does not fire for foreground apps on Android 14+. Similar mesh-merging experiments gave small gains. PC-side prepare already exists.
7. **Triforce / HOOKSHOT-ARM NDK port (D20): do not build.** No source supports its 35–45+ fps target, and the ARM repository it starts from was archived on 21 Nov 2026.
8. **Architecture: keep the shell plus separate apps.** A single GameNative-derived APK would merge three fast-moving upstreams into one fork we would have to rebase every week.
9. **Honest sustained targets (bare phone, 20–30 min):** GTA V Legacy at 30 fps (40 stays a stretch goal), the Ocarina remake at 30 in light scenes with a 20 fps cap outdoors, NFL Street at 60. None of these has been measured on a Fold 7.
10. **First task:** build a no-root benchmark harness and run A/B tests before writing any more code.

## 2. Scorecard

As a reading of reports 01-09: 55/100 - it uses the right projects and recent versions and quotes reports 06–07's Ocarina figures accurately, but it takes report 09's side on points our later checks overturned and treats as open several items that our corrections log or upstream had already closed.

As a high-FPS, unified Fold 7 build blueprint: 30/100 - its core is a package-name spoof, a backport that is already merged, an onTrimMemory profile that cannot fire and a speculative NDK recompiler port, while it misses the Samsung SDK loading issue and the code-upload hygiene problem that actually matter.

## 3. Claim-by-claim table

| ID | Claim (short) | Verdict | Evidence (source, date) | What it changes |
|---|---|---|---|---|
| D1a | One x86-64 Wine layer for all games bottlenecks two of three | Confirmed (and already our plan) | Reports 03–06 already route Switch 2 and GameCube outside Wine | Nothing |
| D1b | One GameNative-derived APK with four back ends | Wrong for this user | Banana Native ships weekly releases on Stable/Hotfix/Preview channels and moved to a new maintainer and signing key on 30 Nov 2026 (Banana wiki "Updates"); GameNative merges many PRs a week | Keep the thin shell plus separate apps (section 5) |
| D1c | "Binary header classifier" PE/ELF/NSO/GCM | Partly right | The idea is fine, but a launcher normally knows from the library entry which back end a game uses; header sniffing adds little | At most a small helper |
| D1d | Diagram ladder "45/40/30/24", text "60→40→30→24" | Wrong (internally inconsistent) | 45 does not divide 120; Swap2-Native docs (E8) refuse 40 and 45 for the Switch 2 runner because game logic runs at the wrong speed | Use per-back-end rungs (section 6, item 4) |
| D2a | SM-F966U1 on Android 17 / One UI 9, F966U1UEUCCZIH → F966U1UESECZK2, bootloader binary 14 | Confirmed, slightly incomplete | Firmware indexes (samfirm, updated 25 Nov 2026) list CCZIH (binary C), then UESDCZJ1 and UEUDCZJB (binary D), then UESECZK2 (binary E/14, Nov 2026) | The bootloader binary went up twice; no downgrade below binary 14 |
| D2b | v1.4.1 (25 Nov) predates PR #2520 (27 Nov) | Confirmed | Play listing and GameNative's X post, 25 Nov 2026; PR #2520 merged 27 Nov 2026 | Build from master or wait for the next release |
| D2c | PR #2520 commit is e69451f | Wrong | Merge commit is 7a79381; e69451f is the branch commit "Wrapper archives: container copies of adrenotools without the load-time linker bypass" | Take the merge (all 3 commits) plus the new wrapper archives |
| D2d | SIGILL from an indirect call into a BTI-guarded libdl.so page | Confirmed | PR #2520 text: SIGILL / ILL_ILLOPC at libdl.so+0x1058 from libextras.so; the mprotect meant to remove BTI "got the address of a local variable"; seen on a Pixel 10 Pro XL Android 17 beta | None |
| D2e | libvortekrenderer.so remains unpatched | Confirmed | PR #2520: Vortek "has no source in this repo. It still crashes on such a build" | Hide Vortek on Android 17 |
| D3a | proton-11.0-3-20261130 commit 2d06b1a | Wrong commit | Release page showed adeddb9 (E4); all 11.0-3 builds are marked "for testing purposes only" | Pin by tag and check it at build time |
| D3b | Userspace ntsync with no kernel driver, layout v10 | Confirmed | proton-wine PR #102 (24 Oct 2026): ntsync-android v0.2.0, "Layout v10 is not compatible with v9"; release notes repeat this | Remove stale v9 shared-memory files when upgrading containers |
| D3c | "~98% fewer context switches" | Misused | A host-side hand-off microbenchmark of the spin option, +5% CPU on a mixed load (E2) | Do not cite it as a game gain |
| D3d | Proton 11 clears SSBS unless MR 12262 is backported | Already done upstream | PR #89 (port of !12262), re-enabled by PR #123 on 8 Nov 2026; the patch is in the arm64ec PATCHES list (E1) | Drop the backport; only check that the build in use is newer than 8 Nov |
| D4a | HOOKSHOT-ARM hit 33 fps at 14 GB on an Odin 3 Max | Unsupported | Repo archived 21 Nov 2026; no source for the number (E9) | Remove |
| D4b | "Hookshot #2230" | Unsupported | Not found; the matching error text was in ocarina-recomp issue #215 (E9) | Remove |
| D4c | Reports 06–07 show Turnip 1.5–2x slower (18 fps / 53 ms vs 26–30 fps; 30–48 fps medians on S25) | Confirmed as attribution | Report 06 ("about 26–30 fps in Kokiri Forest on Qualcomm's driver. The same spot ran 18 fps (GPU 53 ms) on Turnip V39 Patched"; S25 "30–48 fps medians on the system driver") and report 07 (Turnip "1.5–2× slower") say this. *Corrected (3 Dec 2026):* both figures are the wiki's; the game note's one test gave 22–25.6 against 18 fps (about 1.2–1.4×, Adreno 840). The "39 ms" figure was not found in our reports. Swap2-Native's logs (E8) are from other scenes and drivers | Quote these as single-scene figures with their sources, not as a fixed speed-up ratio |
| D4d | Use the AHB + MAP_FIXED alias on Qualcomm's stock driver via "vka_fd_alias.h" | Partly right, wrong file | The AHB path is vka_ahb_alias.h; vka_fd_alias.h is OPAQUE_FD; both already exist in Banana/Swap2 (E8) | Nothing to build in Banana; only Anka lacks them |
| D5 | proton-wine PR #122 made ARM64 syscall thunks position-independent; the only blocker is x64 DXVK injected into ARM64 PEs | Partly right | PR #122 accepted from earlier passes; whether GameNative still provisions x64 DLLs to 0xAA64 processes is unverified, and winhandler.exe is x86-64 (E6) | Low priority; matters only for self-built ARM64 ports |
| D6a | Unrecognised apps throttled 50% above 38 °C, 60 Hz cap; com.tencent.ig 720+ MHz, +23% | Unsupported | DroidDeck blog gave no method; DroidDeck issue #64 (a Galaxy Tab S8 Ultra on DroidDeck 0.2.0, 28 Sep 2026; no per-trick numbers) found the clamp held regardless of package (E9) | Reject |
| D6b | Ship a com.tencent.ig flavor | Wrong | Breaks this repo's ground rule against disguising the app; conflicts with real PUBG Mobile; no evidence of benefit | Not built |
| D7a | N64/X360 recompiles target SSE-class baselines (nehalem, SSE4.1); Unleashed uses sandybridge | Partly right (from earlier passes) | Not re-read this pass | Native ARM64 builds stay preferred |
| D7b | Switch 2 PC recompilers need AVX2 and 16 GB | Unsupported in detail | The PC recompilers were x86-64 only (E9); the AVX2 requirement was not verified | Moot: we do not run them under FEX |
| D7c | "drops to 45.4%–64.3% sustained" | Confirmed in spirit | Matches our 3DMark stability range (roughly 45–64%) | None |
| D8a | Cherry-pick PR #2520 | Confirmed | PR #2520 patches libextras.so, libhook_impl.so and libvulkan_renderer.so, plus container copies via five wrapper-*-20261127.tzst archives; its text says "Android 17 is not tested. No test device here runs it." and "Custom drivers on an Adreno device with Android 17 are unverified." | Take the PR whole, including the wrapper manifest update |
| D8b | Rebuild libvortekrenderer.so with NDK 27.3 | Not possible | No source in the repo (PR #2520) | Hide Vortek |
| D8c | Strip "Optimize" (PR #2363) as cloud telemetry | Partly right | v1.4.1-prerelease notes: "Added Optimize ... in #2363"; Android Authority (19 Nov 2026): tied to a $5/month membership after three games; what it uploads is unverified | Default it off in the fork; the bigger hygiene issue is the FEX code-page uploads (E5) |
| D9a | targetSdk 28 to keep exec from app data | Confirmed as GameNative practice | proton-wine and ntsync builds are a "Single SDK 28 build with 16KB page size support" | Track Android's minimum installable targetSdk (risk register) |
| D9b | Two flavors, standard and com.tencent.ig | Wrong | See D6 | Only the standard flavor |
| D10a | PerformanceHintManager session over the Wine render thread and the runner thread | Wrong as designed | NDK docs: thread IDs "must be part of this process' thread group"; EINVAL / EPERM otherwise | A session can only live inside the process that owns the threads. *In doubt since 14 Dec 2026 ([report 15](15-gameplay-mode-spec-check/README.md), section 6):* Android 16's own service code (`HintManagerService.checkTidValid`, `android-16.0.0_r1`) accepts any thread of the caller's UID and says "tids can belong to different application processes"; Wine and FEX run under the app's UID. Read in the code, not tried on a device |
| D10b | Poll AThermal_getThermalHeadroom every 2 s | Confirmed approach, already present | GameNative ThermalHeadroom.kt reads getThermalHeadroom(10) (E7) | Reuse it |
| D10c | 60→40→30→24 "when headroom exceeds 0.85" | Partly right | Divisors of 120 are right for GameNative; 40 and 24 are invalid for the Switch 2 runner (E8); "exceeds 0.85" is a threshold to tune, not a known value | Build per-back-end ladders |
| D11a | Backport MR 12262 | Already done upstream | E1 | Drop |
| D11b | NTSYNC_SPIN_ITERS=250, WINE_FAST_YIELD=1 by default | Unsupported | ntsync-android README: 0 "remains the correct default", decide per game; WINE_FAST_YIELD is an opt-in fix for one pinned core (E2, E3); proton-wine 11.0-3-20261126 notes list the fast-yield hook | Per-game A/B only |
| D12a | FEX-2611.1 exists | Confirmed | FEX-Emu release FEX-2611.1, 11 Nov 2026 (4f9c1f1): "DiskCache: Moves SVE/AVX from HostFeatureHash to ProcessHash" | None |
| D12b | FEX_DISKCACHE=1 | Confirmed option, not used by GameNative | FEX 2609/2610 notes: FEX_DISKCACHE=1 or "DiskCache": "1", 1 GB cap; a GameNative fork (niceandeevee PR #54, 10 Nov 2026) enables it per game and says the ARM64EC frontend supports it | Test it on the device against GameNative's own code caches |
| D12c | "FormatVersion 43" | Unsupported | Not found; FEX 2609.1 bumped the disk-cache format 19 → 20 | Ignore |
| D12d | K1r0h lazy AFP: 7.3% → 0.75% on a Snapdragon 8 Elite | Confirmed figure, misapplied | K1r0h/FEX FEX-2611.1-xla, 28 Nov 2026 (now K1r0h/FEX-xla, a pre-release): FPCR writes as a share of process CPU, measured in FFXIV for XIVLauncher-Android on an 8 Elite device it does not name; not upstream | "~6% free CPU" is an inference, not an fps gain; A/B it in GTA V |
| D13a | DXVK 3.2 and VKD3D-Proton 3.1 exist | Confirmed | DXVK 3.2 released 26 Nov 2026; VKD3D-Proton 3.1 tagged 28 Oct 2026 | GameNative still defaults to DXVK 2.4.1-gplasync and VKD3D 2.14.1 (E6) |
| D13b | -marm64x builds of DXVK/VKD3D-Proton | Unsupported. *Corrected (2 Dec 2026, [upstream DXVK research](upstream-dxvk/15-build-packaging-native-arm64x.md)):* real for DXVK | No arm64x build recipe found for either project. *Corrected:* upstream DXVK has had one since 17 Sep 2026 (`build-arm64x.txt`, `package-release.sh --build-arm64x`, CI builds on every commit, in the 3.2 tree). *Corrected 3 Dec 2026 (chain O14.9):* VKD3D-Proton has one too, since 22 Sep 2026 (an `arm64x` cross file, `package-release.sh --build-arm64x`, a CI job; in tag v3.1). Neither project's release archive holds `arm64x/` (DXVK 3.2: `x32/`, `x64/`; VKD3D-Proton 3.1: `x86/`, `x64/`), so an ARM64X build comes only from a CI artifact or a self-build | Use arm64ec or pure aarch64 builds; confirm before relying on it. An ARM64EC DXVK was about 4% slower in GTA V on an 8 Gen 2, so this is no speed promise |
| D14a | WINE_CPU_TOPOLOGY=6:0,1,2,3,4,5 and pinning GTA5.exe to cpu2–7 | Unsupported and probably wrong | Core numbering on SM8750-AC not verified; GameNative already has a container "Processor affinity" setting plus a default of all cores but the 2 slowest (E7) | Read the cpufreq policy files on the device first |
| D14b | "Phoenix M" cores | Unsupported | Qualcomm does not use that name in public material we found | Remove |
| D14c | Social Club CEF helper uses 59% of a fast core | Unsupported | No source found | Measure with top on the device |
| D14d | Port Bannerlator's DAC | Wrong attribution, not useful | DAC is an experimental, unmeasured option in Winlator-Ludashi-Plus (E9) | Not built |
| D15 | Stage 1 playable at 26–35+ fps | Partly right | Report 07 gives about 26–30 fps in Kokiri (the wiki's figure for an Adreno 840; 22–25.6 in the game note's one test, corrected 3 Dec 2026) and 22–28 fps sustained as an estimate for the Fold 7. Swap2-Native: about 30 fps (the cap) in Kokiri and 17–18 fps in the heaviest views on an Adreno 830 phone (E8). Nothing supports "35+" | Expect 20–30, not 26–35+ |
| D16a | Clone BananaNative v0.3.54+, sign with your own key | Partly right | v0.3.54 released 28 Nov 2026, "the last release signed with the current key"; hand-over to a team led by Wick3dPhant0m on 30 Nov 2026 | Self-signing only makes sense if we maintain the fork ourselves; reinstall once to the new official key and back up saves |
| D16b | Promote DM_VK_RAM_SAVER=2, DM_VK_PLACE_PART_MB=64 and an onTrimMemory shrink | Partly right / wrong | RAM saver levels exist (v0.3.43 added a Strong level). The Android Developers Blog's Android 17 memory guidance says to "focus exclusively on TRIM_MEMORY_UI_HIDDEN and TRIM_MEMORY_BACKGROUND", because since Android 14 the other levels are no longer delivered, so the RUNNING_* levels never reach a foreground game (E8). A Swap2-Native doc gives PLACE_PART's default as 1024 | Do not build onTrimMemory logic |
| D16c | A 256 MiB bump arena fixes the 65,530 map limit | Unsupported | The maps are scudo secondary blocks plus /kgsl maps; their owner is unproven and upstream has "no fix at the cause yet" (E8) | Measure with DM_VK_HOSTMEM=1 first |
| D17 | Port the alias to AnkaNative for a 1.5–2x speed-up (~14 → 25+ fps) | Unsupported | Anka's 14 fps was on a 12 GB POCO F8 Pro with Turnip (E9); no measured speed-up | Use Banana/Swap2 instead |
| D18 | Mesh dispatch merging + static cache in vka_memu_draw.inc | Unsupported; prior art shows small gains | Swap2 docs: the pack/fuse switches "give at most about a tenth of the mesh compute"; the hoist experiment was dropped (E8) | Not built |
| D19 | Parallel PC prepare farm; 42,843 shaders; 45–150 min on the phone vs 5–7 min on a PC | Already done upstream; timings unverified | Banana v0.2.0 (8 Nov 2026) added "PC and Mac packing". "42,843 shaders" is in report 06 (a PC-only `pack_android.py` packer); the 45–150 min and 5–7 min figures were not traced | Use upstream PC packing |
| D20 | Triforce / HOOKSHOT-ARM Android NDK target, 35–45+ fps | Unsupported | HOOKSHOT-ARM archived; the PC recompilers are x86-64 only; Recompia PR #877, nx2androidX and RX_VK_PROGRAM_CACHE_ZSTD were not verified (E9) | Not built (section 7) |
| D21 | Native APKs first; llvm-mingw recipe; compiler-host template ("Jet Force Gemini PR #35, ~560 lines") | Partly right | "Shipwright-Ports v9.3.1" not verified (*3 Dec 2026:* linkzenic/Shipwright-Ports v9.3.1-ports.2 exists, 30 Oct 2026); Waterdish/Shipwright-Android v9.0.2P2 exists (E11); PR #35 not verified (*3 Dec 2026:* it exists, open since 31 Oct, tested on a Retroid Pocket 6 only) | Native first; no template until a second port needs one |
| D22a | Reborn's Dolphin fork source unpublished; the TheMac3 repo is a different project | Consistent with report 08 | Not re-checked this pass | Treat as open |
| D22b | Dolphin 2609b+ | Confirmed | 2609 released 24 Sep 2026; 2609b on 8 Nov 2026 fixes Adreno texture colours and security issues | Use 2609b or newer |
| D22c | nfl-deploy pushes into Dolphin's data over ADB/SAF | Partly right | Whether adb or SAF can write into Dolphin's user folder on Android 17 was not verified | Plan a PC-side prepare plus a manual import inside Dolphin |
| D23 | GTA V: 45–60 bursts, locked 40 with bypass charging / GOS bypass, 30–40 passive | Unsupported | No dated Fold 7 or S25 GameNative measurement found; leads only (a tablet-class device at 40+ fps at 720p in a video, via an aggregator) | Keep 30 guaranteed, 40 stretch |
| D24 | Ocarina remake: 26–32 cold, ~50 indoors, 24–28 sustained; 35–45+ on Triforce | Partly right / unsupported | The 26–30 and "indoors about 50" figures follow report 07 (the wiki's figures for an Adreno 840, not a test; corrected 3 Dec 2026); its Fold 7 sustained figure is an estimate (22–28). E8 shows the 30 cap in Kokiri and 17–26 outdoors on a 16 GB Adreno 830 phone. Nothing supports 35–45+ or "16 GB: rock-solid": the memory-map crash also hit a Galaxy S25 (E8) | 30 in light scenes, 20 cap outdoors |
| D25 | SoH locked 60–120 at 2184x1968 | Unsupported for 120 | No measurement found | 60 target, 120 unknown |
| D26 | NFL Street Reborn locked 60 at 3x offline | Unsupported | No GN7E69 measurement on an 8 Elite found | Expect 60 at 2–3x; to be measured |
| D27 | Roadmap | Partly right | Several items redundant (MR 12262, PC prepare) or rejected (gosBypass, Anka port, Triforce) | See section 10 |
| D28a | adb getprop / uname / getconf / max_map_count / SurfaceFlinger / cpufreq reads | Confirmed as safe reads | Standard no-root commands | Keep them in the measurement plan |
| D28b | Phantom-process commands and the "Disable child process restrictions" toggle | Partly right | The commands are widely documented (Termux docs; DroidDeck PR #3338 research). The Andronix docs place "Disable child process restrictions" in Developer Options on Android 14+ and note that Samsung and others "may name it differently", so search the settings for "child process"; the default limit is 32 phantom processes | Use the toggle first; check with dumpsys |
| D28c | RAM Plus off "because One UI uses zRAM" | Unsupported reasoning | Not verified | Leave RAM Plus at default; A/B only if low-memory kills show up |
| D28d | ≥25 W PPS charger unlocks "Pause USB Power Delivery" | Partly right (earlier passes) | Conditions for sideloaded apps added to Gaming Hub not verified | Test it; never rely on it for "sustained" numbers |

## 4. The document's errors, and what it got right

### Errors

1. It cites the wrong commit for PR #2520 (e69451f is a branch commit; the merge is 7a79381).
2. It proposes rebuilding libvortekrenderer.so, which has no source in GameNative.
3. It cites the wrong commit for proton-11.0-3-20261130 (the release page shows adeddb9).
4. It says unpatched Proton 11 clears SSBS and needs an MR 12262 backport, but GameNative already ships the port (PR #89/#123).
5. It makes NTSYNC_SPIN_ITERS=250 and WINE_FAST_YIELD=1 defaults, against the library's own guidance.
6. It cites "~98% fewer context switches" as if it were a game gain.
7. It invents "FormatVersion 43".
8. It turns K1r0h's FPCR measurement into a "~6% free CPU speedup" without evidence.
9. It claims "-marm64x" builds of DXVK/VKD3D-Proton exist, which is unverified. *Corrected (2 Dec 2026):* for DXVK they exist upstream since 17 Sep 2026 ([upstream DXVK research](upstream-dxvk/15-build-packaging-native-arm64x.md)). *Corrected 3 Dec 2026:* VKD3D-Proton has had the same recipe since 22 Sep 2026 (in tag v3.1); neither project's release archive carries ARM64X DLLs, only CI artifacts or a self-build do (chain O14.9).
10. It wants an ADPF session in the launcher covering Wine threads, which the NDK forbids.
11. It puts 45 fps in a 120 Hz divisor ladder, and 40 and 24 fps rungs on a runner that refuses them.
12. It recommends a com.tencent.ig flavor based on untraceable numbers.
13. It names the wrong header for the AHB alias and claims Banana needs a port it already has.
14. It plans an onTrimMemory shrink that Android 14+ never triggers for foreground apps.
15. It proposes a mmap arena aimed at allocations whose owner is unknown.
16. It plans to "build" PC-side prepare, which Banana added in v0.2.0.
17. It treats mesh merging as new, although close experiments gave small or no gains.
18. It cites "33 FPS at 14 GB" and "Hookshot #2230", neither of which could be found.
19. It gives a 35–45+ fps target for an NDK recompiler port that has no source and an archived base.
20. It attributes DAC to Bannerlator.
21. It names CPU masks and "Phoenix M" cores without reading the device topology.
22. It claims Social Club's CEF helper uses 59% of a fast core, with no source.
23. It gives performance figures for GTA V, SoH at 120 fps, NFL at 3x and a "rock-solid" 16 GB Ocarina as if they were expected results; none was measured.

### What it got right that our reports missed or got wrong

- The current version landscape: FEX 2611.1, DXVK 3.2, VKD3D-Proton 3.1, Dolphin 2609b, Banana v0.3.54 and its key change, ntsync-android layout v10. The plan should track these.
- K1r0h's lazy-AFP patch is a real, measured Snapdragon 8 Elite result (in FFXIV) and is worth an A/B in GTA V.
- FEX_DISKCACHE is a real upstream option that GameNative does not use. It is a cheap test against GameNative's own cache, which depends on uploading code data.
- Optimize (PR #2363) is a paid, account-tied feature introduced in v1.4.1 and should be off in a fork.

### Report 08 items now out of date

- Report 08's claim that no launcher uses ADPF or thermal headroom is wrong. GameNative reads getThermalHeadroom, runs an adaptive cap ladder, has a Samsung Performance SDK driver and sets task affinity without root (E7). Banana-lineage runners already report ADPF work and have a "Keep GPU clock up" option (E8).
- Report 08's B4/B5 governor items should become patches to GameNative's AdaptiveFpsCap and power-control code, not new modules. A launcher-process ADPF session over game threads is impossible (D10a). *In doubt since 14 Dec 2026:* Android 16's code allows threads of the same app's other processes (report 15, section 6); a session from a *different* app, such as a separate launcher, is still refused. Its Vortek advice is now "hide it", as there is no source to rebuild it from.
- A new finding that none of reports 01–10 has: a GameNative fork found that on a Galaxy S24, SPerf.initialize failed because /system/lib64/libperfsdk.performance.samsung.so "is not accessible for the namespace", so the app silently fell back to a no-op driver. The fix was to declare the library with uses-native-library (niceandeevee/GameNative PR #25, 3 Nov 2026). Whether upstream GameNative declares it was not verified. It is the first thing to check on the Fold 7.

## 5. Architecture decision

**Keep a thin shell plus separately updated back-end apps.** Do not build one monolithic APK.

- **Upstream churn.** Banana Native publishes weekly releases plus hotfixes and previews, and changed maintainer and signing key on 30 Nov 2026. GameNative merged PR #2520 two days after a release. A monolith would make us rebase three fast-moving trees, plus Dolphin, every week, and every rebase risks the frame rate we are trying to protect.
- **Licences.** GameNative is GPL-3.0. The Banana/Swap2 app is GPL-3.0-or-later with an MIT core. *Corrected 3 Dec 2026 ([design study 06](13-banana-native/design-patterns-and-engines/06-licensing-and-legal.md), section 1; Banana Native v0.3.54, `41b24b42ee`, `android/NOTICE.md` lines 6–24; chain D4.23):* Banana Native's Android app is GPL-3.0-or-later as a whole. Its own files and Ryujinx's translator are MIT, but the mesh translator file from Eglantine, the frame generation ported from Eden and the mesh drawing through compute (after Hokkaido's) are GPL-3.0-or-later, so every APK is GPL-3.0-or-later, the F7 build's included. Dolphin is GPL-2.0-or-later. Wine is LGPL-2.1+. FEX is MIT. A combined APK would have to be GPL-3.0, which is possible only if every Dolphin part is "or later". Separate apps avoid the question.
- **Process model.** The Switch 2 runner has its own ":game" process with a native main thread. Wine and FEX run as child processes. ADPF sessions can only cover the caller's own threads. So in no design can one governor sit in one process. Each back end must report its own work.
- **Signing and saves.** Separate apps keep each back end's data directory and update path. Only GameNative needs our fork and our key. *Corrected 3 Dec 2026 ([kit/gamenative README](../kit/gamenative/README.md), "Build"; [banana/README.md](../banana/README.md); chain D4.23):* Banana Native F7 (`dev.nxnative.android.f7`) is a second fork, signed with the owner's key like GameNative F7, and installs beside the official app with its own storage. Banana is installed once from the new official key. Dolphin stays the official build.
- **How one governor serves all back ends.**
  - Ship a small shared policy, not shared code: a JSON profile per game (cap ladder, thermal thresholds, driver, affinity) that the shell hands to each back end at launch through intent extras, or that we set in the back end's own settings.
  - In our GameNative fork, implement it inside AdaptiveFpsCap and ThermalHeadroom.
  - In Banana/Swap2, use the existing cap choices (60/30/20/15) and the "Keep GPU clock up" option.
  - In Dolphin, use its own frame limiter.

## 6. Ranked build list

| # | Item | Exists upstream | Gap | What to build | Expected effect (evidence grade) | Effort | Risk | No-root acceptance test |
|---|---|---|---|---|---|---|---|---|
| 1 | f7bench harness | GameNative performance HUD; Banana logs | No common, scripted logger | PC script over adb: dumpsys gfxinfo / SurfaceFlinger --latency, thermalservice, battery temperature, cpufreq per policy, GPU busy from /sys/class/kgsl if readable; one CSV per run | Enables every A/B (n/a) | S | Low | Two runs of the same scene agree within 5% |
| 2 | Fork hygiene in GameNative | Settings exist (E5, E7) | Uploads of FEX code maps and game-code pages default ON; Optimize | Defaults: uploads off, Optimize off, Vortek hidden on SDK ≥ 37; take PR #2520 whole | Hygiene; no fps effect (n/a) | S | Low | No network traffic to GameNative endpoints during a session (Android's per-app data usage) |
| 3 | Samsung Performance SDK check and A/B | SamsungPerformanceDriver.kt (E7) | May fall back to a no-op if the library is not declared (niceandeevee PR #25) | Declare uses-native-library required=false if missing; log the driver actually chosen; A/B the CPU/GPU minimum levels | Unknown; possibly large for sustained clocks (unknown) | S | Medium (heat) | Logcat shows SPerf initialised; f7bench shows a clock-floor difference |
| 4 | Divisor-aware, headroom-driven cap ladder | AdaptiveFpsCap (missed frames; 3/4 and 1/2 of the cap) | Not divisor-aware; ignores thermal headroom; no display-mode request | Patch AdaptiveFpsCapController: rungs {60, 40, 30, 24, 20}; step down on headroom above a tuned threshold (start at 0.85) or on missed frames; Surface.setFrameRate on the game surface; upstreamable | Steadier frame times at the end of a 30-min run (inferred) | M | Low | 30-min run: no 1% low below the rung minus 10%; refresh rate reads 120 in dumpsys display |
| 5 | GTA V profile | Container env, affinity, FEX presets | No per-game evidence | A/B matrix: esync vs ntsync (PROTON_NO_NTSYNC), WINE_FAST_YIELD on/off, FEX_DISKCACHE on/off, GameNative code cache on/off, lazy-AFP FEX (if packaged), DXVK 2.4.1-gplasync vs 3.2 once offered; 720p; cap 30/40 | Low single-digit % per item (inferred) | M | Medium | Median and 1% low over 3 × 10-min runs |
| 6 | Ocarina profile pack | All switches exist in Banana/Swap2 (E8) | No Fold 7 preset | System driver first, Turnip V39 second; Performance preset; vegetation off; draw distance medium; cap 30 with a 20 fallback; "Keep GPU clock up" only while thermal headroom is below the threshold | 20 sustained outdoors (measured elsewhere) | S | Low | 30 min in Hyrule Field at the 20 cap with no low-memory kill |
| 7 | Memory-map investigation | DM_VK_HOSTMEM=1 diagnostic (E8) | Owner of the scudo maps unknown | Count the driver's host allocations; only if they flow through VkAllocationCallbacks, add a pooling allocator there; send it upstream to Banana | Removes area-change crashes if the driver is the owner (unknown) | M–L | Medium | The /proc/self/maps count stays below 50,000 across Castle Town and the Gohma area change |
| 8 | NFL helper (PC side) | Dolphin per-game INI, user folder | Reborn has no stock-Dolphin flow | PC CLI: SHA-256 check of the user's own patched image, INI template, texture folder layout; manual import inside Dolphin | Saves setup time (n/a) | S | Low | The game boots with the HD pack loaded and 60 fps on the HUD |
| 9 | On-device FEX cache workflow | GameNative "FEX code caches" (upload-dependent); FEX_DISKCACHE upstream | No offline-only path | Prefer FEX_DISKCACHE on the device; keep GameNative's caches local-only | Less stutter while moving through the world (measured elsewhere: niceandeevee #54, startup 46 → 33 s together with a listing cache) | S | Low | A second launch shows fewer JIT spikes in the frame-time trace |
| 10 | PE-machine-aware DLL provisioning | WoW Forever ARM64-only DXVK game fix (v1.4 notes) | Generic ARM64 PE path unverified | Provision aarch64 DXVK/VKD3D builds when the machine field is 0xAA64; ARM64 winhandler | Only for self-built ports (inferred) | M | Medium | An ARM64 test PE renders a D3D11 triangle |

## 7. What not to build

- **com.tencent.ig flavor.** It breaks the ground rule, conflicts with the real app and has no evidence behind it.
- **MR 12262 backport.** Already shipped by GameNative.
- **Rebuilding libvortekrenderer.so.** There is no source.
- **Triforce / HOOKSHOT-ARM NDK port.** The base repository is archived. The runners already execute the game's ARM64 code natively, so the bottleneck is the GPU, the driver and the mesh fallback (E8), not CPU dispatch. The effort is large, with no fps evidence.
- **Porting the alias to Anka.** Banana/Swap2 already have it. Use them.
- **Mesh dispatch merging.** Close experiments already gave about a tenth of the mesh compute or less.
- **onTrimMemory profile.** Only TRIM_MEMORY_UI_HIDDEN and TRIM_MEMORY_BACKGROUND are still delivered since Android 14, so nothing fires for a foreground game.
- **Bump arena before the owner of the maps is known.** It could be aimed at the wrong allocator.
- **DAC port.** It is experimental and unmeasured.
- **A new Wine, Proton or JIT.**
- **A header classifier as its own module.** The launcher already knows each game's back end.

## 8. Honest sustained targets (bare 16 GB SM-F966U1, 20–30 min)

| Game | Back end | Cap (divides 120) | Target | Grade |
|---|---|---|---|---|
| GTA V Legacy, 720p | GameNative, Proton 11, FEX | 30 (40 trial) | 30 steady; 40 possible only early in a session | Extrapolated |
| Ocarina remake, light scenes | Banana/Swap2, system driver | 30 | 30 | Measured elsewhere (Adreno 830 and 840 phones) |
| Ocarina remake, outdoors | Same | 20 | 20 | Extrapolated from 17–26 fps logs |
| NFL Street Reborn, 2–3x | Dolphin 2609b | 60 | 60 | Unknown (not measured) |
| N64 OoT (Ship of Harkinian) | Native port | 60 | 60; 120 unknown | Unknown |

## 9. No-root day-one measurement plan

- **Reads:**
  - getprop ro.build.display.id
  - uname -r
  - getconf PAGE_SIZE
  - cat /proc/sys/vm/max_map_count
  - dumpsys SurfaceFlinger | grep GLES (Qualcomm driver version)
  - each cpufreq policy's related_cpus and cpuinfo_max_freq (gives the real core numbering for the affinity rules)
  - dumpsys display (the refresh modes offered)
  - dumpsys thermalservice
  - dumpsys performance_hint (are sessions present?)
- **Logs:** f7bench CSV (frame times, temperature, clocks), logcat -b crash, and a logcat filter for SPerf / PowerManager.
- **A/B pairs** (each 3 × 10 min, same scene, phone at the same starting temperature):
  1. Samsung SDK driver on vs off.
  2. esync vs ntsync (PROTON_NO_NTSYNC=1).
  3. WINE_FAST_YIELD on vs off.
  4. FEX_DISKCACHE vs GameNative's code cache vs neither.
  5. Turnip Gen8 V30 vs the wrapper default vs the system driver where allowed.
  6. Stock AdaptiveFpsCap vs the divisor ladder.
  7. Banana "Keep GPU clock up" on vs off.
  8. Bypass charging on vs off, reported separately and never used for the "sustained" numbers.

## 10. Risk register and 30/60/90-day roadmap

**Risks**

- **Platform.** Android 17 BTI enforcement, with more native libraries likely to break. The minimum installable targetSdk: per bayton.org's matrix, Android 17 still blocks only apps targeting below 24, so GameNative's SDK 28 build still installs, though the floor can rise. Phantom-process limits. Android developer verification for sideloaded apps: Android Authority reports enforcement began on 30 Sep 2026 in Brazil, Indonesia, Singapore and Thailand, with nothing changing for US users yet and global expansion planned for 2027; ADB installs remain exempt from the waiting period.
- **Upstream.** Banana's maintainer and key change. proton-wine 11.0-3 builds marked "testing purposes only". GameNative's release cadence.
- **Legal.** No package spoofing, no shipping of generated code or caches, no GPU drivers of unclear provenance.
- **Hygiene.** GameNative uploads game-code pages by default (E5), and Optimize is account-tied.

**Roadmap**

- **Days 1–30:** f7bench; fork GameNative at master after PR #2520 with the hygiene defaults; Samsung SDK check; GTA V A/B matrix; Banana reinstall plus the Ocarina profile; Dolphin 2609b plus the NFL helper.
- **Days 31–60:** divisor ladder PR upstream; FEX cache workflow; lazy-AFP test build; memory-map host-allocation census and an upstream report.
- **Days 61–90:** allocator fix only if the census points to the driver; ARM64 PE provisioning only if a self-built port needs it; re-run all targets.

## 11. Corrections log lines

- 02/08: the GameNative PR #2520 merge commit is 7a79381 (27 Nov 2026), not e69451f; Vortek cannot be rebuilt (no source), so hide it on Android 17.
- 08: "No launcher uses ADPF or thermal headroom" is wrong; GameNative has ThermalHeadroom, AdaptiveFpsCap, a Samsung SDK driver and affinity setting; B4/B5 become patches to them.
- 08: an ADPF session can only include the calling process's threads; drop the launcher-wide session.
- 08: check that the Samsung Performance SDK loads (uses-native-library), per niceandeevee PR #25.
- 09/10: the SSBS backport is unnecessary (proton-wine PR #89/#123); the proton-11.0-3-20261130 tag commit is adeddb9.
- 06/07: the Turnip-vs-Qualcomm figures are single-scene measurements; Ocarina sustained targets are 30 in light scenes and 20 outdoors (07's 22–28 fps was an estimate).
- 05/07: PC-side prepare exists in Banana since v0.2.0; remove it from the build list.
- 01/08: FEX_DISKCACHE (FEX 2609+) and K1r0h's lazy AFP (28 Nov 2026) added as GTA V A/B items.
- 08: Dolphin minimum version is 2609b (8 Nov 2026).

## 12. Sources with dates

- GameNative PR #2520 (27 Nov 2026): https://github.com/utkarshdalal/GameNative/pull/2520
- GameNative releases, v1.4.1 (25 Nov 2026) and v1.4.1-prerelease notes (19 Nov 2026): https://github.com/utkarshdalal/GameNative/releases , https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.1-prerelease
- GameNative on X (25 Nov 2026): https://x.com/GameNativeApp
- Android Authority on GameNative and Optimize (19 Nov 2026): https://www.androidauthority.com/gamenative-update-pixels-exynos-galaxy-phones-3737053/
- proton-wine releases 11.0-2 / 11.0-3 (Nov 2026) and PR #102 (24 Oct 2026): https://github.com/GameNative/proton-wine/releases , https://github.com/GameNative/proton-wine/releases/tag/proton-11.0-3-20261126 , https://github.com/GameNative/proton-wine/pull/102
- FEX-Emu releases, FEX-2611 (5 Nov 2026) and FEX-2611.1 (11 Nov 2026): https://github.com/FEX-Emu/FEX/releases , https://github.com/FEX-Emu/FEX/releases/tag/FEX-2611.1
- K1r0h/FEX FEX-2611.1-xla (28 Nov 2026): https://github.com/K1r0h/FEX/releases/tag/FEX-2611.1-xla
- VKD3D-Proton releases (3.1, 28 Oct 2026): https://github.com/HansKristian-Work/vkd3d-proton/releases
- DXVK 3.2 (26 Nov 2026): https://en.wikipedia.org/wiki/DXVK
- Banana Native, v0.3.54 (28 Nov 2026) and its Updates wiki (30 Nov 2026): https://git.eden-emu.dev/moceure/BananaNative/releases , https://git.eden-emu.dev/moceure/BananaNative/wiki/Updates
- Dolphin 2609 (24 Sep 2026) and 2609b (8 Nov 2026): https://en.wikipedia.org/wiki/Dolphin_(emulator) , https://play.google.com/store/apps/details?id=org.dolphinemu.dolphinemu
- Android NDK Performance Hint reference (current): https://developer.android.com/ndk/reference/group/a-performance-hint
- niceandeevee/GameNative PRs #25 (3 Nov 2026) and #54 (10 Nov 2026): https://github.com/niceandeevee/GameNative/pull/25 , https://github.com/niceandeevee/GameNative/pull/54
- Samsung firmware index for SM-F966U1 (25 Nov 2026): https://samfirm.shop/model/SM-F966U1
- Session findings E1–E11 from the earlier Claude passes: GameNative master c1dc119 source tree, Swap2-Native 7325c22 docs, the ntsync-android README, AOSP bionic seccomp lists and Android developer docs.
- This repository's reports 06 and 07 (for D4c, D15, D19 and D24).
