# 07: a random sample of 70 staged queue lines (one line from each of 70 of the 146 slices in `chain-inbox/2026-12-04-queue/`, `…-queue-mesa-link12/`, `…-queue-12-fold7-heat-fix-link5/` and `-2/`; 2,342 data lines in all)

*The reviewer's report of 5 December 2026, as written, kept as the evidence behind the fixes. Only its scratch paths were shortened. This session read each finding again at its source before changing anything; the [README](README.md) says what changed and which findings were not taken up, and why.*
Reviewed 5 Dec 2026. Sources read: each line's cited report section (`python3 kit/f7.py chain read ID`); the clones `mesa` (d6cc2dc, tags, `docs/relnotes`), `dxvk` (736e80be, tags v2.0 to v3.2, master to 6554d58d), `dxbc-spirv` (ffb2ce3, DXVK's submodule), `vkd3d-proton` (v3.0, v3.1, v3.2), `fex` (main, tags to FEX-2612, PR #6150 head, GameNative/FEX branches `gamenative` and `volatile-metadata-load-fence`), `dolphin` (44f6a703cbf2 and tags 2512 to 2609), `gamenative` (master 7230fa92a, v1.4.1, v1.4.2-prerelease), `proton-wine` (proton-11.0-2-20261120, proton-11.0-3-20261203), `wine` (wine-12.0-rc1), `banana` (f906fa0b), `gtav-android` (4abe481); my own clones of StevenMXZ/Adreno-Tools-Drivers and mamcjr/Swap2-Turnip; `git ls-remote` of Weab-chan/freedreno_turnip-CI; GitLab API for Mesa MRs 45146, 46204, 46400, 46729, 47010, 47011; raw.githubusercontent.com: ValveSoftware/Proton `.gitmodules` and `Makefile.in` (proton_11.0, experimental-11.0-20260417), LineageOS sm8750 `qcom/sun.dtsi` (lineage-22.2), Samsung S25+ mirror `kgsl_pwrctrl.c` (GoRhanHee, main); developer.android.com (developer-verification page and FAQ, Android 17 behaviour changes and summary); the phone's logs `research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log` and `2026-12-03-thermalservice.txt`; `research/pool/`; the judge's `decisions.jsonl`. Web search snippets (weak evidence) for XMD1 and XKD2 only; notebookcheck.net does not resolve and web.archive.org is refused.

## Counts
| Verdict | Data lines |
|---|---|
| primary-ok | 56 |
| repo-ok | 5 |
| drift | 5 |
| wrong | 2 |
| stale | 2 |
| unverifiable | 0 |

**Estimate for the 2,342 lines.** Wrong or stale: 4 of 70, **5.7 %** (Wilson 95 %: 2.2–13.8 %), about 135 lines (50–320). The draw takes one line per slice, so lines in large slices are under-represented; weighted by slice size the share is 4.8 % (bootstrap 95 %: 0.3–11.9 %), about 115 lines. With drift: 9 of 70, 12.9 % (6.9–22.7 %), size-weighted 7.1 %. Only 2 of the 70 (SAD2, SBD122) had been graded by the AI judge; it passed SAD2 as faithful and failed only its label.

**Which lines fail.**
- By source type: lines checked at code ("src", mostly `expert/` notes on Mesa, DXVK, FEX and Dolphin at a pinned commit): 1 stale + 1 drift of 38 (5 %). Lines restating a research report's account of releases, press, testers or its own later-corrected text ("report"/"repo"/"read in the report only"): 3 wrong/stale + 4 drift of 32 (22 %).
- By discipline: Mesa (7 lines) and Dolphin (9) clean; DXVK (7) 1 drift; FEX (10) 1 stale; GameNative research (2) 1 wrong + 1 drift; Turnip track (2) 1 stale; heat-fix queue (1) 1 wrong; report 13's firmware and Wine notes (5) 2 drift; Adreno 830 notes (6) 1 drift.
- By label: [8E] 2 of 2 drift (both relay a press or tester claim); [lead] 1 of 2 stale; [F7] 1 of 3 wrong (a scaled estimate labelled as measured); [doc] 4 of 54.
- By kind of error: state words that age in days ("main only", "tagged … at", "newest seen"): WED16, YVD16; a quote or plan pinned on the wrong author: YJD2, YGD1; a figure the report withdrew after staging: SAD2; a label flattened to one tag: XFD4, XKD2 (and SAD2); an absolute ("nothing bounded"): VQD2.

## Every data line
| ID | Verdict | Checked at | Note |
|---|---|---|---|
| QXD16 | primary-ok | dolphin 44f6a703cbf2 `Source/Core/Common/Logging/LogManager.cpp`:24–31 | Logger.ini defaults as stated. |
| XVD2 | repo-ok | `research/fps/02…` §3.2; `chain-inbox/2026-12-04-fold7-runs/data.md`:16 (RD4); `kit/f7kit/bench.py`:61–63 | Method matches FPS 02; RD4's doctor bundle is not stored, so the adb refusal rests on the repository's record. |
| YVD16 | stale | `research/turnip-adreno830/README.md`:73 (rewritten by 685056e, 4 Dec); gamenative `v1.4.2-prerelease` = f674209e7 | The quoted README text no longer exists: the 645da3f run was cancelled, the prerelease was built 3 Dec from f674209. |
| WMD15 | primary-ok | mesa d6cc2dc `src/freedreno/vulkan/tu_device.cc`:113–137; `src/compiler/nir/nir_serialize.c` (no version field) | UUID = BLAKE3 of build id, low 32 bits of chip id, `uche_trap_base`, `compiler_options`. |
| XPD12 | primary-ok | `git ls-remote` Weab-chan/freedreno_turnip-CI (newest tag `25.3.0-devel_bbdd688`, Mesa bbdd688 of 11 Oct 2025); mesa fa45a48843 (8 Dec 2025, first Turnip A8XX code) | Newest build predates Turnip's gen 8 support. |
| WUD4 | primary-ok | mesa d6cc2dc `tu_device.cc`:85–137 | `compiler_options` holds TU_DEBUG(NOMULTIPOS) and TU_DEBUG(COMPUTE_ROUND_ROBIN), so those flags change the UUID. |
| XGD8 | repo-ok | `research/13-measurement-gaps/README.md` §2; arithmetic | 6/7/8 % of 17.1 Wh in 20 min = 3.08/3.59/4.10 W; the press input (Digital Trends) is unreachable. |
| VBD8 | primary-ok | dxvk 736e80be `src/dxvk/dxvk_device_info.cpp`:1147–1165; `dxvk_device_filter.cpp`:45 | 0x80320027 decodes to 0.800.39 with the 7-bit major. |
| ZLD1 | primary-ok | mesa d6cc2dc `docs/relnotes/26.{0,1,2,3}.0.rst`; `26.1.0.rst`:32–33; b26838ed37 first in mesa-26.1.0 | Dates 11 Feb, 6 May, 5 Aug, 9 Nov 2026 as stated. |
| XQD1 | primary-ok | dxvk 8b751b0b (4 Jul 2026, first v3.0.1); d92226b6 (first v3.1) | Line right; its note "on any DXVK 3.x" overreaches (see the table below). |
| WCD22 | primary-ok | fex: GameNative/FEX `gamenative` (gn-13) holds 7a7b3cd0b "series: fence plain loads before volatile-metadata TSO loads", not in FEX main; PR #6150 head 8cbbf3309 | Downstream patch confirmed. |
| ZGD2 | primary-ok | mesa d6cc2dc: `git grep queue_perf_hint` hits only `src/vulkan/registry/vk.xml` | Nothing under `src/freedreno`. |
| VTD1 | primary-ok | fex 9d5494d9f (#5555, 16 Jun, first FEX-2607); 5f2455c50 (#5665) and 17e563766 (#5650), first FEX-2608 | As stated. |
| XTD3 | drift | my clone of StevenMXZ/Adreno-Tools-Drivers; `out/refs/stevenmxz-drivers.txt` | Faithful to the tester, but Gen8 tags start 10 Jan 2026 (`Turnip-Gen8-20260110-…`; v26's commit 5 Feb): "V26 in March" cannot date them. |
| QDD2 | primary-ok | fex `Source/Common/Config.cpp`:338–345 | `GetVar(EnvMap, "FEX_" #enum)` per option. |
| VAD2 | primary-ok | dxvk 736e80be `src/util/sha1/sha1.c`:6; `include/openvr/LICENSE` | As stated. |
| VCD12 | primary-ok | dxvk d121ec5d ("Implement hideVendorGpu logic for d3d9"), first in v2.7 | As stated. |
| WTD22 | primary-ok | mesa d6cc2dc `src/vulkan/runtime/vk_sync.c`:307–317, 352–358; `vk_device.c`:448 | Default 0; "Maximum timeout exceeded!". |
| XZD23 | primary-ok | developer.android.com/developer-verification; `…/guides/faq.md.txt` lines 41–42, 96–100 | From 30 Sep 2026, participating stores in Brazil, Indonesia, Singapore, Thailand; ADB installs exempt. The SDK 24 floor ([report]) matches the report's third-party source only. |
| YTD1 | primary-ok | `research/pool/README.md` "How far to trust each line"; `kit/pool/sourcepool/build.py`:243 | Matches; the code labels any unmerged pull request [report], closed ones too. |
| XSD1 | primary-ok | Swap2-Turnip v0.1.1 `README.md`:18, 33, 60; v0.1.0 `README.md`:33; tags 23 and 28 Nov | The "For: …" quote was read only in the pool's copy of the release notes. |
| VQD2 | drift | dxvk 508ad04f (31 Oct, first v3.2), `src/dxvk/dxvk_cs.h`:514, `dxvk_cs.cpp`:133–134; v3.1.1 `src/d3d11/d3d11_swapchain.cpp`:707–709 | Commit right; "before 3.2 nothing bounded" overreaches (F5). |
| WDD24 | primary-ok | fex 059a623b4 (11 Nov 2026, first FEX-2612); `unittests/ASM/FEX_bugs/`, `FEXLinuxTests/tests/`, `FEXMingwTests/tests/` | As stated. |
| QQD5 | primary-ok | dolphin 44f6a703cbf2 `CMakeLists.txt` | As stated. |
| VRD3 | primary-ok | fex `Scripts/guest_test_runner.py`; 8f0f22cfb (3 Nov, first FEX-2611) | As stated. |
| XRD1 | primary-ok | vkd3d-proton v3.0 `CHANGELOG.md`:81; gamenative master `ContainerUtils.kt`:79 (`DefaultVersion.VKD3D = "2.14.1"`) | As stated. |
| VXD31 | primary-ok | fex `JIT.cpp`:930 (stale comment); `BranchOps.cpp`:215 (`sub` + `cbz`) | As stated. |
| SBD122 | primary-ok | mesa d6cc2dc `docs/submittingpatches.rst`:436–445; `docs/ci/index.rst`:38 | As stated. |
| YUD4 | primary-ok | GitLab API, the six MRs named (all `opened`, read 5 Dec); mesa d6cc2dc `tu_device.cc`:339, `tu_cmd_buffer.cc`:1508–1510 | No Part-of trailer for them; tessellation forces sysmem. |
| XXD5 | primary-ok | gamenative ddff5aee8 (#2327), bac1ba4c0 (#2336, payload 20261103.7), 0a2a0ca6c (#2484), 14c590537 (v1.4.1, 25 Nov) | Quote in ddff5aee8's message; "cap 20 on a 120 Hz panel ran at 40-50 fps" in bac1ba4c0's. |
| XFD4 | drift | `research/13-fold7-firmware-and-android/01-firmware.md`:124; `07-verification-ledger.md`:54 | One [doc] label for the report's [vendor] (beta) and [doc: Samsung's page; report] (rollout) (F8). Samsung's pages unreachable. |
| VID15 | primary-ok | dxbc-spirv ffb2ce3 `ir/passes/ir_pass_arithmetic.cpp`:170–172, 599–623, 1337–1385 | Zero divisor gives −1 in a helper; the quoted comment at line 1345. |
| ZMD2 | repo-ok | ValveSoftware/Proton experimental-11.0-20260417 `.gitmodules` (FEX), `Makefile.in` (arm64); vkd3d-proton v3.1 `CHANGELOG.md`:34 | Proton half read at the source; the Steam Frame's own stack (Turnip, Zink) not reachable. |
| WXD1 | primary-ok | mesa d6cc2dc `src/vulkan/vulkan-android.sym`; `tu_knl.cc`:383; `tu_knl_kgsl.cc`:2104 | Only `HMI` exported. |
| QWD21 | primary-ok | `expert/dolphin/07-android-app.md` "Not covered" | The repository's own statement. |
| ZKD2 | primary-ok | mesa d6cc2dc `src/vulkan/registry/vk.xml` (header 368) | 16 `promotedto` 1.4; two `deprecatedby` descriptor_heap; no 1.5; only NV cooperative_vector. |
| ZOD1 | primary-ok | mesa d6cc2dc `include/vulkan/vulkan_core.h`:16844–16848, 17075–17076, 17148–17184 | As stated. |
| YCD4 | primary-ok | dxvk 736e80be `src/dxvk/dxvk_presenter.cpp`:828–855 | As stated. |
| VZD23 | primary-ok | fex `Arm64.cpp`:2106–2158 | As stated. |
| QRD8 | primary-ok | dolphin `Source/Core/Core/State.cpp` at 2512, 2603, 2606, 2609, 44f6a703cbf2 | 175, 177, 191, 192, 192. |
| ZED14 | primary-ok | dxvk 736e80be `src/util/config/config.cpp`:463–465; ab005912 (31 May 2023, first v2.3); `dxvk_options.cpp`:18; `dxvk.conf`:511 | As stated. |
| VMD20 | primary-ok | dxvk 736e80be `dxvk_presenter.cpp`:115, 176, 564–565, 912, 1474–1477, 1509, 1537–1538; `util_sleep.cpp`:56 | All at info; the list omits the "Relative timing enabled" form. |
| XMD1 | repo-ok | `research/adreno-830/notes/performance-power-observability.md`; evidence W1 line 158 | +19 % and +10 % compute right; Notebookcheck unreachable. |
| XHD3 | repo-ok | LineageOS sm8750 `qcom/sun.dtsi`:65, 159 (lineage-22.2) | 1894/1792 = +5.7 % confirmed; the 1.4× per clock is a [lead], not checked. |
| YGD1 | drift | `research/gamenative/05-anti-cheat-mode.md` §5 "If you try it"; gamenative `strings.xml`:494, 979, 1504 | The trial is the report's suggestion, not GameNative's (F7); menu strings verified. |
| VLD14 | primary-ok | dxvk 736e80be `src/wsi/win32/wsi_window_win32.cpp`:318–324; `dxvk_options.cpp`:26; `dxgi_swapchain.cpp`:353–400 | As stated. |
| WGD7 | primary-ok | fex tree (ARM64EC and WOW64 modules); 37265b109 | True; 37265b109 ("FEX: Remove FEXInterpreter binary", FEX-2608) makes "FEXInterpreter" a dated name. |
| QGD3 | primary-ok | dolphin `VideoCommon/ShaderCache.cpp`:1020–1086 | The [inferred] reading matches the code. |
| YYD3 | primary-ok | dxvk 736e80be `dxvk_instance.cpp`:303; `dxvk_device_filter.cpp`:34, 75 | As stated. |
| QZD18 | primary-ok | `expert/dolphin/11-recipes-and-pitfalls.md` "Not covered" | The repository's own statement. |
| WED16 | stale | fex 15f30601b (11 Nov), `git tag --contains` → FEX-2612 (76adaa0f6, 4 Dec); proton-wine proton-11.0-3-20261203 `dlls/ntdll/unwind.h`:42, 54, 232 | "main only" is out of date; the risk now applies to a released FEX (F3). |
| YXD8 | primary-ok | dxvk 57d5a1e4 (5 Jun 2025, first v2.7); v2.0 `dxvk_graphics.cpp`:928–931 | As stated. |
| WSD7 | primary-ok | mesa a4a7807c0c (authored 30 Nov, committed 2 Dec), 7e40a35059 (committed 2 Dec), both in d6cc2dc | As stated. |
| VVD1 | primary-ok | fex 2d4f40bf7 (2 Nov); `Source/Windows/Common/CPUFeatures.cpp`:85 | First in FEX-2611, so also in 2611.1. |
| ZAD2 | primary-ok | dxvk tags; `git rev-list --count v3.2..736e80be` = 16; v3.2 dated 26 Nov 2026 | As stated. |
| WYD5 | primary-ok | `research/STALE-FIXED.md`:263–265 | The repository's own statement. |
| YED2 | primary-ok | gtav-android 4abe481 `README.md`:25, 110; `docs/guides/TESTING.md`:18 | Thor values match; for Epic copies GameNative passes no container arguments (`docs/how-it-works/EPIC-LAUNCH.md`:51). |
| QAD2 | primary-ok | `research/12-fold7-heat-fix/logs/2026-12-03-thermalservice.txt`:32 | `mName=BAT`, hot thresholds `[NaN ×5, 55.0, 85.0]`. |
| VSD2 | primary-ok | fex `GdbServer.cpp`:1185–1200, 1490; `Config.json.in` | As stated. |
| QUD22 | primary-ok | dolphin `VideoCommon/FramebufferManager.cpp`:132–227 | As stated. |
| YFD18 | primary-ok | banana f906fa0b `dm/games/0400486024DEC000/README.md`:420; `docs/reference/frame-rate.md`:82, 695 | Figures as stated; "phone not named" can be: the project's test phone, Honor PNM-N49 (same README, line 334, same date). |
| QJD10 | primary-ok | dolphin `Core/CoreTiming.cpp`:111–116, 222–231 | As stated. |
| YQD4 | primary-ok | 23:30 log, lines 301, 453, 550, 888, 1077, 1488 | 668/1,582 = 0.42; guest block +1,533 in 5.0 s, +2,626 in 7.1 s, +2,579 in 26.5 s. |
| SAD2 | wrong | 23:30 log: the 11 pace lines with GPU busy over 200 ms; `research/12-fold7-heat-fix/README.md`:33 (corrected 5 Dec) | 160 MHz windows scale to 28.0–40.6 ms, all 11 to 28–64 ms; [F7] on an estimate (F2). |
| QID2 | primary-ok | dolphin 44f6a703cbf2, SPDX lines under `Source/` | As stated. |
| XJD3 | primary-ok | S25+ mirror `vendor/qcom/opensource/graphics-kernel/kgsl_pwrctrl.c`:1290, 1313–1315 | As stated. |
| YJD2 | wrong | StevenMXZ tags: v886.6 and v891.17 → b5725b5 (24 Nov); `research/pool/projects/stevenmxz-drivers.md`:11–14 | v886.6 and v891.17 are Qualcomm driver packages; the quote is the tagged commit's subject (F1). |
| WJD20 | primary-ok | mesa d6cc2dc `src/vulkan/util/vk_extensions.py`:238–416; 078f58e725 (25 Mar 2026) | As stated; `performance_query` commented out (line 319). |
| WRD17 | primary-ok | mesa 34d4699a5c, b1b55a6481 (committed 30 Nov), ccb3d1b3ea (1 Dec), 9268904f03 (2 Dec) | As stated. |
| XKD2 | drift | `research/13-wine-proton/02-open-questions-answered.md` §20; search snippets (Android Authority, Gadget Hacks, Sammyfans 25 May 2026) | Bug and 8.5 fix supported (weakly); label drops "report" (F9). |

## Findings
### F1. YJD2: wrong: the quote "restore Gen8 profiles and disable A8xx concurrent binning" is not what v886.6 and v891.17 are
- **Says:** "`v886.6` and `v891.17` (24 Nov), "restore Gen8 profiles and disable A8xx concurrent binning""
- **Source:** both tags point at commit b5725b5 "turnip: restore Gen8 profiles and disable A8xx concurrent binning" (StevenMXZ/Adreno-Tools-Drivers, 24 Nov 2026), but the releases are "Qualcomm Driver v886.6 for Adreno A7xx" and "Qualcomm Driver v891.17 for Adreno A8xx" (`research/pool/projects/stevenmxz-drivers.md`:11–14). They are Qualcomm's proprietary drivers, not Turnip builds; the commit subject is a repository change no release carries (v40, the Turnip R3, is at 4b79649 of 23 Nov, before it). A reader would take the two as Turnips with concurrent binning off, the setting chain D12.59 and the driver A/B care about.
- **Fix:** `` `v886.6` and `v891.17` (24 Nov), "restore Gen8 profiles and disable A8xx concurrent binning" `` → `` Qualcomm driver packages `v886.6` (A7xx) and `v891.17` (A8xx) (24 Nov), tagged at the commit "restore Gen8 profiles and disable A8xx concurrent binning", which no Turnip release carries yet ``
- **Also stated in:** `research/gamenative/03-components-for-the-adreno-830.md`:43; `research/gamenative/07-bleeding-edge-and-upstream.md`:55 (and the generated judge lines and STAGED.json).

### F2. SAD2: wrong: the "about 40 ms, about 20 fps" scaling, labelled [F7], was withdrawn on 5 Dec
- **Says:** "Scaling from 160 MHz gave about 40 ms per frame, or about 20 fps." [F7]
- **Source:** the log's pace lines with GPU busy over 200 ms, scaled by clock to 1,200 MHz: at 160 MHz 304.8, 303.5, 303.4, 221.4, 210.1, 284.8, 288.6 ms give 40.6, 40.5, 40.5, 29.5, 28.0, 38.0, 38.5 ms; at 222 MHz 346.3, 209.0, 210.7, 255.7 ms give 64.1, 38.7, 39.0, 47.3 ms (`logs/2026-12-01-233021-fold7-oot-banana-f7.log`, the `pace up to frame` 1718–1910 lines). The report now says "the log cannot give that figure: its heavy windows scale to 28–64 ms at full clock (16–36 fps), 38–47 ms if the clock reading lags one window" (`research/12-fold7-heat-fix/README.md`:33). The judge failed only the label; it passed the figure, which its source still held on 4 Dec.
- **Fix:** withdraw SAD2, or `Scaling from 160 MHz gave about 40 ms per frame, or about 20 fps.` [F7] → `Scaled to 1,200 MHz, the 11 heavy windows give 28–64 ms (16–36 fps), 38–47 ms if the clock reading lags: about 20 fps is a lead.` [inferred]
- **Also stated in:** `chain/05-heat.md`:82 (L5.2, "38–41 ms a frame at 1,200 MHz"; a fix is staged as EL34 in `chain-inbox/2026-12-05-exam/README.md`:141); `research/12-fold7-heat-fix/01-log-analysis.md`:92–95 and README.md:33 (corrected in place); `chain/exam/grading/gpu.md`:47 (graded).

### F3. WED16: stale: FEX `15f30601b` is no longer "main only"; it shipped in FEX-2612 on 4 Dec
- **Says:** "FEX `15f30601b` (11 Nov 2026, main only) drops the FEX-private YMM context flag … so pairing a FEX newer than 2611.1 with an older Wine is untested."
- **Source:** `git tag --contains 15f30601b` → FEX-2612 (tag commit 76adaa0f6, 4 Dec 2026). The commit removes `ECContext.ContextFlags |= CONTEXT_ARM64_FEX_YMMSTATE` and the define (0x40). GameNative's Wine still keys YMM state on that flag: `if ((arm_ctx->ContextFlags & CONTEXT_ARM64_FEX_YMMSTATE) == CONTEXT_ARM64_FEX_YMMSTATE)` (proton-wine proton-11.0-3-20261203, `dlls/ntdll/unwind.h`:232; also :42, :54; the define in `include/winnt.h`:1749 of both 11.0-2-20261120 and 11.0-3-20261203), while upstream Wine has the Windows flags (`CONTEXT_ARM64_FLOATING_POINT_LOW` 0x40, `_HIGH` 0x80: wine-12.0-rc1 `include/winnt.h`:1885–1886, from 878ef223 of 5 Nov). The risk is now one release away, not on main.
- **Fix:** `(11 Nov 2026, main only)` → `(11 Nov 2026, in FEX-2612 of 4 Dec)`
- **Also stated in:** `expert/fex/11-bleeding-edge-2026.md`:196 ("Nov, after FEX-2611": true, but no release named) and :349; WED15 in the same slice (`chain-inbox/2026-12-04-queue/expert-fex-link13-11.md`:49, "after FEX-2611"). Chain D13.18 already records FEX-2612.

### F4. YVD16: stale: it quotes README text that was rewritten on 4 Dec
- **Says:** "The track's README says GameNative PR #2520 is in "v1.4.2-prerelease, tagged 2 Dec 2026 at 645da3f" (containing merge 7a79381)"
- **Source:** the README now reads: "the 2 Dec release run on `645da3f` (which contains merge `7a79381`) was cancelled, and the published prerelease was built on 3 Dec from `f674209`" (`research/turnip-adreno830/README.md`:73, commit 685056e of 4 Dec). The tag `v1.4.2-prerelease` is f674209e7 (gamenative clone and `out/refs/gamenative.txt`), which contains 7a79381; there is no stable v1.4.2.
- **Fix:** `is in "v1.4.2-prerelease, tagged 2 Dec 2026 at 645da3f" (containing merge 7a79381)` → `is in v1.4.2-prerelease, built 3 Dec 2026 from f674209 (which contains merge 7a79381; the 2 Dec run on 645da3f was cancelled)`
- **Also stated in, uncorrected:** `research/turnip-adreno830/02-the-fold-7-as-a-turnip-target.md`:94 ("tagged 2 December 2026 at `645da3f`"); `research/turnip-adreno830/sources.md`:32 ("tag `v1.4.2-prerelease`, 2 Dec 2026" at 645da3f); `research/fps/notes/cross-android17-platform.md`:13 (its own correction repeats it). Already fixed: STALE-FIXED.md:104.

### F5. VQD2: overreach: DXVK bounded the game thread before 3.2
- **Says:** "before 3.2 nothing bounded how far the game thread ran ahead of `dxvk-cs`."
- **Source:** v3.1.1 `src/d3d11/d3d11_swapchain.cpp`:707–709: "Wait for the sync event so that we respect the maximum frame latency … `m_frameLatencySignal->wait(m_frameId - GetActualFrameLatency())`", and `ThrottleAllocation()` (v3.1.1 `src/d3d11/d3d11_context.cpp`:3075, 5622, 5677). What 508ad04f adds is a cap on queued chunks inside a frame (`MaxQueuedCsChunks = 256u`, `dxvk_cs.h`:514; `dxvk_cs.cpp`:133–134).
- **Fix:** `before 3.2 nothing bounded how far the game thread ran ahead of dxvk-cs` → `before 3.2 only Present's frame-latency wait and staging-memory throttling bounded how far the game thread ran ahead of dxvk-cs`
- **Also stated in:** nowhere else found (`grep -rn "nothing bounded"`).

### F6. XTD3: drift: the tester's "Gen8 Turnip from V26 in March" conflicts with the builds' own tags
- **Says:** "the tester's notes date Gen8 Turnip support from V26 in March 2026"; Belongs to: "dates the Gen8 builds behind D12.34 and L12.9".
- **Source:** StevenMXZ's tags `Turnip-Gen8-20260110-81f4eb0` and `Turnip-Gen8-20260110-a25808b` (10 Jan 2026), `Turnip-Whitebelyash-Gen8-20260116-64b8e08` = v20 (fdf0265, 16 Jan); v26 is commit 554d9fa of 5 Feb 2026 (`out/refs/stevenmxz-drivers.txt`; my clone).
- **Fix:** Belongs-to `dates the Gen8 builds behind D12.34 and L12.9` → `the tester's dating; StevenMXZ's Gen8 tags start 10 Jan 2026`
- **Also stated in:** nowhere else found.

### F7. YGD1: drift: the trial is the report's plan, not GameNative's
- **Says:** "GameNative's suggested trial of its anti-cheat mode: …"
- **Source:** `research/gamenative/05-anti-cheat-mode.md` §5, "If you try it", items 1–4, with its own [inferred] labels; nothing in GameNative's source or strings suggests a trial. The menu names are right (`strings.xml`:494, 979, 1504).
- **Fix:** `GameNative's suggested trial of its anti-cheat mode` → `The report's suggested trial of GameNative's anti-cheat mode`
- **Also stated in:** nowhere else.

### F8. XFD4: drift: one [doc] label for a vendor date and press dates
- **Says:** the beta date, the Korean build's date and the US, India and Europe rollout, labelled [doc].
- **Source:** "the beta opened … [vendor: Samsung Mobile Press] … **28 Sep 2026** [doc] … US carrier models followed from 2 Oct, India and Europe on 5–6 Oct, and the SM-F966U1 on 6 Oct [doc: Samsung's page; report]" (`research/13-fold7-firmware-and-android/01-firmware.md`:124). The rollout dates come from trade press (`research/fps/notes/cross-android17-platform.md`:46). Also `research/13-banana-native/03-fold7-hardware-thermals-oneui.md`:21 gives US carrier models "from about October 5".
- **Fix:** label `[doc]` → `[vendor] (beta); [doc] (28 Sep); [report] (rollout)`
- **Also stated in:** NND5 (`chain-inbox/2026-12-04-queue-labels/research-13-fold7-firmware-and-android-link10-01.md`:28).

### F9. XKD2: drift: a press report labelled [8E] alone
- **Says:** label `[8E]` for "(press report, Galaxy S25-series)".
- **Source:** the report labels it "[8E report]" (`research/13-wine-proton/02-open-questions-answered.md` §20). Search snippets (weak) support the bug and the One UI 8.5 fix, but describe face buttons, not keyboard and mouse, as still working.
- **Fix:** label `[8E]` → `[8E] [report]`
- **Also stated in:** the report only.

## Logic, conclusions, settings, builds and open items with a problem
| ID | Problem | Evidence | Proposed fix |
|---|---|---|---|
| L5.2 (`chain/05-heat.md`:82) | "at both clock steps its work comes to 38–41 ms a frame at 1,200 MHz" uses 7 of the log's 11 heavy windows | the 11 windows scale to 28.0–64.1 ms (F2) | fold in the staged EL34 (`chain-inbox/2026-12-05-exam/README.md`:141) |
| O15.3, C15.4 (`chain/15-vkd3d-proton.md`:145, :104) | upstream half answered: VKD3D-Proton 3.2 exists | vkd3d-proton tag v3.2 at 16ff748b (4 Dec 2026); `CHANGELOG.md`:7 "Descriptor heap now default", :35 "Fix how per-sample shading is enabled. Massively improved performance on Turnip in some edge cases" | add a D line for 3.2; O15.3 then waits only on GameNative offering it |
| D14.11, L14.3 (link 14, pin 736e80b) | a Turnip-specific pipeline-library change landed after the pin | dxvk 6554d58d (3 Dec 2026) "Do not link preraster-only pipelines on Turnip": "Some drivers don't like linking pre-raster-only pipelines" (`dxvk_graphics.cpp`:1416–1418); body "Seems to crash inside the driver." | add a D line; any DXVK newer than the pin brings it |
| XQD1 (Belongs-to note) | "the Adreno 830 under Turnip gets it on any DXVK 3.x" | the all-render-pass secondaries are d92226b6, first in v3.1; v3.0 and v3.0.1 lack them | `on any DXVK 3.x` → `on DXVK 3.1 and later` |
| WED16 (Belongs-to note), C13.9 | "a risk for any FEX-2612" is now concrete: FEX-2612 is out | F3 | keep the note; fix the line |

## Could not verify
- XMD1: notebookcheck.net does not resolve and web.archive.org is refused; the review page's rows would settle it.
- XFD4: Samsung's update pages are blocked; their dated build entries would settle the 28 Sep and 6 Oct dates.
- XKD2: only search snippets; the Android Authority or SamMobile article would settle "keyboard and mouse".
- ZMD2: the Steam Frame's software (Turnip, Zink) is not in any reachable source.
- XVD2: RD4's doctor bundle (`20261203-204501-doctor`) is not in the repository.
- XZD23: the SDK 24 install floor rests on a third-party matrix; Android's build files (`min_supported_target_sdk`) would settle it.
- XGD8: the press input (7 % in 20 minutes) is on a news site.
- YJD2, last clause ("Qualcomm 800.72 appears in WinNative's notes") and the mesh-shader patch set: not checked.

## Not reached
None.

## Leads (from your own knowledge; not facts)
- WED16 [inferred from the code above; medium]: with FEX-2612 in GameNative's FEX, its ARM64EC module sets no 0x40 flag, and GameNative's ntdll copies YMM state only when it is set (`unwind.h`:232), so AVX upper halves may be lost in context conversions (exceptions, `GetThreadContext`) until GameNative's Wine takes upstream's flags. Check: when GameNative rebases its gn series on FEX-2612, read whether it re-adds the flag; then an AVX game that uses exceptions.
- XTD3 [low]: "V26 in March" may mean the month a "Turnip Gen8 V26" entry reached GameNative's driver list, not StevenMXZ's tag date. Check GameNative's hosted driver list history.
- WGD7 [medium]: FEXInterpreter survives as a source folder and probably as a link name after 37265b109; check FEX-2612's install rules before calling the name wrong.
