# 04: Gemini B and C, checked (`chain-inbox/2026-12-05-gemini-b-c-checked/`: the BX, BT, BF, BB and BG lines and checks/)

*The reviewer's report of 5 December 2026, as written, kept as the evidence behind the fixes. Only its scratch paths were shortened. This session read each finding again at its source before changing anything; the [README](README.md) says what changed and which findings were not taken up, and why.*
Reviewed 5 Dec 2026. Sources read: clones `dxvk` (v2.4.1 0cf0578, v2.5 56b7c8c, v2.6 ad253b8, v2.7.1 c3dd74b, v3.0, v3.2 1011dd9, the commits named), `mesa` (origin/main a3951e61: docs/relnotes 26.0.0, 26.1.0, 26.1.2, 26.1.3, 26.2.0, release-calendar.csv; the commits named; tags), own clones of mesa-tu8 (d185f62a24) and Banners-Turnip (35d6904d), `gamenative` (14c5905, f674209, 27468b6; master by `git ls-remote` = 41de9fd), `fex` (FEX-2611.1, FEX-2612, efe2bb7, 2d4f40b), GameNative/FEX and K1r0h/FEX-xla (ls-remote, files named), `banana` (v0.3.54 41b24b4, v0.3.55-preview 98a9d0b, android f906fa0); through raw.githubusercontent.com: aosp-mirror/platform_frameworks_base at 99b01a6 (GraphicsEnvironment.java, packages/Shell/AndroidManifest.xml, SettingsProvider.java, services/core/.../pm/Settings.java, core/jni/android_util_Log.cpp) and at 33b96ce (GraphicsEnvironment.java), aosp-mirror/platform_packages_apps_settings at 0fb38ed (the two graphicsdriver controllers, res/values/strings.xml), LineageOS/android_frameworks_native lineage-23.0 2856362 (GpuService.cpp, gpustats/GpuStats.cpp, GpuStatsInfo.cpp, GraphicsEnv.cpp, vulkan/libvulkan/driver.cpp), LineageOS/android_system_logging lineage-23.0 (liblog logger_write.cpp, properties.cpp), LineageOS/android lineage-24.0 default.xml, LineageOS/android_frameworks_base lineage-24.0 a50a09e (GraphicsEnvironment.java, core/res/res/values/config.xml); `git ls-remote` of aosp-mirror frameworks_base and frameworks_native, LineageOS frameworks_base and frameworks_native, utkarshdalal/GameNative. In the repository: the five `research/12-fold7-heat-fix/logs/*-fold7-oot-*.log`, `kit/wine/results/2026-12-02-d3d12-probe-1.txt`, `research/13-wine-proton/02-open-questions-answered.md` and `sources.md`, chain links 10–18 (`f7 chain show`), STATE.md, the staged README.md and checks/*.md, and the raw P2 and P3 reports at the claims named in F13.

## Counts
| Verdict | Data lines |
|---|---|
| primary-ok | 51 |
| repo-ok | 0 |
| drift | 6 |
| wrong | 0 |
| stale | 1 |
| unverifiable | 0 |

(58 staged data lines: BXD1–13, BTD1–12, BFD1–11, BBD1–10, BGD1–12. Not a staged line, but wrong: chain D13.18, which BFO4 asks about: F3.)

## Every data line
| ID | Verdict | Checked at | Note |
|---|---|---|---|
| BXD1 | primary-ok | dxvk v3.2 `src/dxvk/dxvk_device_info.cpp` L779–804, `dxvk_instance.h` L12, `dxvk_limits.h` L22, `VP_DXVK_requirements.json` | Gate and 53 required rows as stated. |
| BXD2 | primary-ok | dxvk v2.7.1 `dxvk_device_info.cpp` L877–878; 3a57d414 (first in v3.0) | "/* Dependency for graphics pipeline library */ ENABLE_EXT(khrPipelineLibrary, true)". |
| BXD3 | primary-ok | dxvk v3.2 `dxvk_device_info.cpp` L1068–1074; `git describe --contains` of the three commits | Versions and dates match. |
| BXD4 | primary-ok | dxvk v2.4.1 `dxvk_device_filter.cpp` L24–31, `d3d11_device.cpp` L1847–1854, L1917–1918 | As stated. |
| BXD5 | drift | dxvk v2.6 `dxvk_device.cpp` L436–450; v3.2 L696–712; e3d3f69f | 2.6 had 10 IDs and only preferRenderPassOps; preferCachedMemory is from 3.0 (F8). |
| BXD6 | primary-ok | dxvk v3.2 `dxvk_device.cpp` L801–810, `dxvk_device_info.cpp` L566–568; v3.0 L842 | As stated. |
| BXD7 | primary-ok | dxvk v2.4.1 `src/util/util_fps_limiter.cpp` L15–25; dae35be7; v3.2 `dxgi_options.cpp` L215–216 | As stated. |
| BXD8 | primary-ok | dxvk v2.5 `d3d11_initializer.h` L29, L33; `d3d11_context_imm.cpp` L1034–1060 | True for 2.5–3.1.1; 3.2 makes it 4 × 48 MiB (97a20610), as D14.41 already says (F2). |
| BXD9 | primary-ok | dxvk v3.2 `dxvk_device_info.cpp` L570–588; `d3d11_features.cpp` L186–215, L319–331 | As stated. |
| BXD10 | primary-ok | dxvk v3.2 `src/dxgi/dxgi_adapter.cpp` L294–316, `dxvk_adapter.cpp` L375–383; v2.4.1 L422–426; 02e2028c | As stated. |
| BXD11 | primary-ok | dxvk v3.2 `src/util/config/config.cpp` L386–389; v2.4.1 L377–380 | As stated. |
| BXD12 | primary-ok | dxvk v3.2 `dxvk_shader_cache.cpp` L612–636; dxvk-gplasync aad948e README, patches | As stated. |
| BXD13 | primary-ok | dxvk v3.2 `build-arm64x.txt`, `.github/workflows/artifacts.yml`; 7dd5edc1 | As stated. |
| BTD1 | primary-ok | mesa-tu8 d185f62a24, d4801efa and its diff; Banners 35d6904d `patches/a8xx_gen8.patch` | Committer date 26 Apr +0400 is 25 Apr 21:13 UTC; otherwise exact. |
| BTD2 | primary-ok | mesa-tu8 `tu_device.cc` L890–891, L1044–1046; mesa a3951e61 `tu_device.cc` | As stated. |
| BTD3 | primary-ok | mesa eb43e95d; `docs/relnotes/26.0.0.rst` | As stated. |
| BTD4 | drift | mesa origin/main `docs/relnotes/26.1.2.rst` L91, `26.2.0.rst` L1542 | First released in 26.1.2 (3 Jun 2026) as a backport, not 26.2.0 (F6). |
| BTD5 | primary-ok | Banners 35d6904d `docs/A8XX_DOUBLE_THREADSIZE.md` | As stated. |
| BTD6 | primary-ok | mesa e984ef29, tags; mesa-tu8 `tu_knl_kgsl.cc` L737–787 | As stated. |
| BTD7 | primary-ok | GitLab API refs and tags; mesa clone tags (no mesa-26.3.2) | As stated for 5 Dec. |
| BTD8 | drift | mesa origin/main `docs/relnotes/26.1.3.rst` L82 (2026-06-18) | First released in 26.1.3 as a backport, not 26.2.0; the V30 part holds (F6). |
| BTD9 | primary-ok | GitLab API commits, refs, compare | As stated. |
| BTD10 | primary-ok | mesa a3951e61 `docs/relnotes/26.1.0.rst` | As stated. |
| BTD11 | primary-ok | mesa `src/util/os_misc.c` L161–218, L251–254; mesa-tu8 `tu_util.cc` | As stated. |
| BTD12 | primary-ok | GameNative 14c5905 `XServerScreen.kt` L4734–4737, L6826–6837 | As stated. |
| BFD1 | stale | `git ls-remote` utkarshdalal/GameNative: master = 41de9fd | Master is six commits past f674209: #2570 da25a41 and #2567 41de9fd came after 7230fa9 (F7). |
| BFD2 | primary-ok | gamenative 27468b6, message, `--stat`, json diff | Exact quote; all five archive entries move 20261127 → 20261204 (F1). |
| BFD3 | primary-ok | GameNative 14c5905 `FEXCorePresetManager.java` L19–90 | As stated. |
| BFD4 | primary-ok | `BionicProgramLauncherComponent.java` L83, L308; `Container.java` L136 | As stated. |
| BFD5 | primary-ok | FEX 4f9c1f1 `Config.json.in` L605–665, L735–757 | As stated. |
| BFD6 | primary-ok | FEX 4f9c1f1 `MemoryOps.cpp`, `HostFeatures.cpp` | As stated. |
| BFD7 | primary-ok | fex tags: FEX-2612 = 76adaa0, 2026-12-04T14:23:25-08:00 | 22:23 UTC as stated. |
| BFD8 | primary-ok | `git ls-remote` K1r0h/FEX-xla | As stated. |
| BFD9 | primary-ok | GameNative/FEX tags, `gamenative/series`, `gamenative/UPSTREAM` | As stated. |
| BFD10 | primary-ok | FEX 2d4f40b message; `HostFeatures.cpp` | As stated; the prctl number is FEX's own (`PrctlUtils.h` L56–57). |
| BFD11 | primary-ok | GameNative 14c5905 and f674209 launcher files | As stated. |
| BBD1 | primary-ok | banana tags; v0.3.55-preview 98a9d0b; Gitea API releases | As stated. |
| BBD2 | primary-ok | banana v0.3.54 `vka_present.c` L1009–1014 | As stated. |
| BBD3 | primary-ok | `vka_present.c` L95, L700–706 | As stated. |
| BBD4 | primary-ok | `hle_nvn.c` L2306–2307, L2438; `nvn_fstep.h` L33, L69 | As stated. |
| BBD5 | primary-ok | `hle_nvn.c` L2271–2296, L2307; the five logs (0 matches) | As stated. |
| BBD6 | drift | v0.3.54 `dm/gfx/vk_android/vka_auto.h` L34–46 | Omits three profile-gated Qualcomm rules (L43, L45, L46); for Ocarina here most likely none fires [inferred] (F11). |
| BBD7 | primary-ok | `README.md` L117–124; `android/NOTICE.md` L3–24 | As stated. |
| BBD8 | primary-ok | f906fa0 `docs/maintainers/handover.md` L19–22; `android/app/build.gradle` L270 | As stated. |
| BBD9 | primary-ok | `vka_pso.c` L1006, L1289 | As stated. |
| BBD10 | drift | `hle_nvn.c` L2043; the five logs | All 358 "thermal -1" lines are "[nvn] on-screen" lines; no "[nvn] power" line exists. Status counts 131/331/26 match (F9). |
| BGD1 | primary-ok | GraphicsEnvironment.java (99b01a6) L77–79, L752–762 | As stated; the file is identical at android-16.0.0_r3 (33b96ce). |
| BGD2 | primary-ok | GE L764–773 | As stated. |
| BGD3 | primary-ok | GE L775–777, L793–795, L808–813; Lineage GraphicsEnv.cpp L212–220 | As stated. |
| BGD4 | primary-ok | GE L106–114, L347–376, L779–845 | As stated; lists split on "," and matched with `List.contains`. |
| BGD5 | primary-ok | GE L851–887, L918–929 | As stated (L881 quote exact). |
| BGD6 | primary-ok | GE L93, L889–913, L931–952 | As stated; the search path is set (L899) before the NullPointerException (L901–903). |
| BGD7 | primary-ok | Shell AndroidManifest.xml L150, L164; SettingsProvider.java L170–179, L1553–1557 | As stated. |
| BGD8 | primary-ok | Settings 0fb38ed: EnableForAllApps L174–218; AppPreference L96–97, L209–219; strings.xml L12277–12283 | As stated. |
| BGD9 | drift | pm/Settings.java (99b01a6) L5007–5023, L5195–5200 | PRIVILEGED is printed in `privateFlags=[ ]`, not `flags=[ ]` (F10). |
| BGD10 | primary-ok | Lineage 2856362 GpuService.cpp L206–221, L288–298; GpuStatsInfo.cpp L63–79, L127–155; GpuStats.cpp L142–169 | As stated, Lineage stand-in as labelled. |
| BGD11 | primary-ok | Lineage 2856362 driver.cpp L232–273; GraphicsEnv.cpp L290–339 | As stated; an APEX driver is tried before the built-in one (driver.cpp L268–270). |
| BGD12 | primary-ok | `git ls-remote` aosp-mirror frameworks_base (newest android-16.0.0_r3 → 33b96ce, no android-17) and frameworks_native (no public repo) | As stated; LineageOS lineage-24.0 tracks android-17.0.0_r1 (see BGO3). |

## Findings

### F1. BFD2, BFL2: missing: #2562's cause is Samsung-wide, so the Fold 7 is a phone it names; the 20261127 archives most likely fail here
- **Says:** BFL2: "fits STATE's risk note that a 20261127 wrapper archive failed on a Samsung tablet; a 1.4.2 build with these archives (the prerelease at f674209, the F7 base c1dc119) carries the risk". O16.1: "We expect: None of test 6's lines, weakly [inferred]: the one failure was a sibling archive on a Mali tablet (D16.23)". STATE L52: "a wrapper archive of `c1dc119` failed so on a Mali tablet [report]".
- **Source:** "Wrapper driver: custom drivers load again on Samsung and Xiaomi (#2562)" and "A game process cannot load it on Samsung and Xiaomi devices, so the wrapper failed to create a Vulkan instance with a custom driver." (gamenative 27468b6, subject and message). Its `graphics_driver_download.json` diff moves all five entries, `wrapper-20261127.tzst` (the Adreno one) included, to `-20261204`, and it rebuilds the five bundled wrapper*.tzst. The Galaxy Tab S12+ of D16.23 is a Samsung device on Android 16, like this phone.
- **Fix:** BFL2 `carries the risk` → `most likely fails on this Samsung phone [inferred]`; O16.1 `None of test 6's lines, weakly [inferred]: the one failure was a sibling archive on a Mali tablet (D16.23)` → `'Found no drivers': #2562 names Samsung devices (BFD2)`; O16.5: answered by BFD2 (all five rebuilt for that entry); STATE L52 `failed so on a Mali tablet [report]` → `fails so on Samsung and Xiaomi (#2562)`. Every F7 APK (base c1dc119) and the 1.4.2 prerelease carry the old archives: rebase on master at or after 27468b6 before the first F7 game start.
- **Also stated in:** `research/STATE.md` L52 (GameNative F7 patches) and L101 (open item 12, "the five new wrapper archives"); `chain/16-gamenative-app.md` L53 (D16.23), L89 (L16.4), L158 (O16.1), L162 (O16.5).

### F2. README "Folding in", BXD8: stale: five of the seven listed chain lines were already changed in the merged tree, and the D14.41 bullet would undo DXVK 3.2's change
- **Says:** "D14.41 (the stall threshold is 3 × 48 MiB plus the unflushed amount)"; BXD8's last cell: "refines D14.41 ("four times" is 3 × 48 MiB plus the unflushed amount)"; also bullets for D12.22 and D15.17, D12.66, D13.18 and D18.37.
- **Source:** `chain/14-dxvk.md` L70 (D14.41): "over three times that (four from 3.2)"; dxvk v3.2 `src/d3d11/d3d11_initializer.h` L34: "constexpr static size_t MaxMemoryInFlight = 4u * MaxMemoryPerSubmission;" (97a20610, v3.2~201), which the throttle uses at `d3d11_context_imm.cpp` L1158. D12.22 and D15.17 already name "an AYANEO Pocket FIT Elite"; D12.66 already ends "(!46332; 4 Dec: `35b851c`)"; D13.18 already says "(tagged 4 Dec)"; D18.37 already says "(its README; NOTICE.md gives the parts)".
- **Fix:** drop those five bullets; BXD8 `refines D14.41 ("four times" is 3 × 48 MiB plus the unflushed amount)` → `agrees with D14.41 (3× to 3.1.1, 4× from 3.2)`.
- **Also stated in:** `chain-inbox/PLAN.md` L147, L193 (D13.18 with BFD7 and BFO4 as staged against it).

### F3. D13.18 (BFO4): wrong: FEX main had 149 commits after FEX-2611.1 at efe2bb7, not 349
- **Says:** "main had 349 commits since" (D13.18).
- **Source:** in the fex clone, `git rev-list --count FEX-2611.1..efe2bb7` = 149 (96 with `--no-merges`); FEX-2611..efe2bb7 = 149; FEX-2610..efe2bb7 = 325. No range tried gives 349.
- **Fix:** `main had 349 commits since` → `main had 149 commits since`; BFO4 is then answered.
- **Also stated in:** `research/13-wine-proton/02-open-questions-answered.md` L31 ("349 commits are waiting on FEX main") and L300 ("Main has 349 commits since then"); `research/13-wine-proton/sources.md` L27 ("main head (349 commits after FEX-2611.1)"); `chain-inbox/PLAN.md` L147, L193 (copies of D13.18).

### F4. BGL4 (checks/driver-package.md note 3 and check 9): wrong premise and overreach
- **Says:** "gpustats, not logcat, proves which driver an app got: a non-zero driverVersionCode in its app block. Logcat shows the decision only after a non-persistent `log.tag` change"; driver-package.md L109: "The decision lines are `Log.v` and are filtered out by default."
- **Source:** (a) `Log.v` reaches `__android_log_buf_write` (frameworks_base 99b01a6 `core/jni/android_util_Log.cpp` L94), which tests `__android_log_is_loggable(prio, tag, ANDROID_LOG_VERBOSE)` (liblog `logger_write.cpp` L388, Lineage 23.0); with no `log.tag*` property it returns `prio >= default_prio` (`properties.cpp` L253–254): verbose lines are written unless a property filters them. (b) GE L912 records the package's longVersionCode before any driver loads; `driver.cpp` L235–237 "if (!ns) return -ENOENT;", then L271–272 loads the built-in driver; `GraphicsEnv.cpp` L568–571 sends `mGpuStats.driverVersionCode` regardless; `GpuStats.cpp` L155–165 keys the app block by appPackageName + driverVersionCode, and the dump prints no loaded-driver field. So in BGD11's link-failure case the app block shows the package's code while the system driver runs.
- **Fix:** `Logcat shows the decision only after a non-persistent log.tag change` → `Logcat shows the Log.v lines unless a log.tag property filters them`; `proves which driver an app got` → `shows the package was chosen; the driver's version line shows it loaded`.
- **Also stated in:** `checks/driver-package.md` L69, L107–115.

### F5. BBL3: overreach: Banana Native does respond to heat on Android, only not with its frame rate
- **Says:** "Banana Native has no heat response of its own on Android at v0.3.54".
- **Source:** v0.3.54 `android/app/src/main/java/dev/nxnative/android/LayerGuard.java` L33 "light keeps one worker, moderate and severe run one worker …, critical pause[s]", L109 "THERMAL_STATUS_SEVERE: with a game in front the build waits from here"; `Overlay.java` L183 (red at THERMAL_STATUS_MODERATE); `PackPolicy.java` L17 reads THERMAL_STATUS_*.
- **Fix:** `has no heat response of its own on Android` → `has no frame-rate response to heat on Android`.
- **Also stated in:** `chain-inbox/audit.json` (copy of the line only).

### F6. BTD4, BTD8: drift: first released in 26.1.2 and 26.1.3, not 26.2.0
- **Says:** "first in 26.2.0" (BTD4); "first in mesa-26.2.0" (BTD8).
- **Source:** mesa origin/main `docs/relnotes/26.1.2.rst` L91 "- tu: Disable 128-wide subgroups on No Man's Sky." (Mesa 26.1.2, 2026-06-03); `26.1.3.rst` L82 "- tu: Disable concurrent binning by default due to perf regressions" (2026-06-18). `git tag --contains` sees only the main commits, not the backports.
- **Fix:** `first in 26.2.0` → `first released in 26.1.2`; `first in mesa-26.2.0` → `first released in 26.1.3`; BTL3 `built from main after 14 May` → `built from main after 14 May or 26.1.3+`.
- **Also stated in:** `checks/turnip.md` L65.

### F7. BFD1: stale: master moved twice more on 5 Dec
- **Says:** "by four squash commits: … #2569 `7230fa9` (5 Dec, master)".
- **Source:** `git ls-remote https://github.com/utkarshdalal/GameNative refs/heads/master` → `41de9fdb…` (#2567, 2026-12-05T15:25:45+05:30), after `da25a41` (#2570); tags end at v1.4.2-prerelease = f674209.
- **Fix:** `by four squash commits` → `by six squash commits`; `#2569 7230fa9 (5 Dec, master)` → `#2569 7230fa9, #2570 da25a41, #2567 41de9fd (5 Dec, master)`.
- **Also stated in:** `checks/fex.md` L16.

### F8. BXD5: drift: cached memory on tilers is from 3.0, not 2.6
- **Says:** "sets preferRenderPassOps and preferCachedMemory. It is first in 2.6 (absent in 2.5)".
- **Source:** dxvk v2.6 `src/dxvk/dxvk_device.cpp` L438–450: ten driver IDs, then only "hints.preferRenderPassOps = tilerMode;". preferCachedMemory came with e3d3f69f "[dxvk] Always re-route mapped allocations to cached memory on tilers" (2026-04-24, v3.0~277); MESA_KOSMICKRISP is the eleventh ID at v3.2 L709.
- **Fix:** `It is first in 2.6 (absent in 2.5)` → `Tiler mode is first in 2.6; cached memory from 3.0`.
- **Also stated in:** none wrong; `research/upstream-dxvk/20-dxvk-on-the-fold-7.md` L74 has it right ("3.0, `e3d3f69`").

### F9. BBD10: drift: the lines are on-screen lines only
- **Says:** "every one of the app's 358 `[nvn]` power and on-screen lines reads `thermal -1`".
- **Source:** the five `*-fold7-oot-*.log`: 358 lines contain "thermal -1", all of the form "[dm] [nvn] on-screen up to frame 300: … thermal -1"; no line has "[nvn] power".
- **Fix:** `358 [nvn] power and on-screen lines` → `358 [nvn] on-screen lines`.
- **Also stated in:** none found.

### F10. BGD9: drift: PRIVILEGED is a private flag
- **Says:** "flags (SYSTEM, DEBUGGABLE, UPDATED_SYSTEM_APP, PRIVILEGED)".
- **Source:** `services/core/java/com/android/server/pm/Settings.java` (99b01a6) L5023 `ApplicationInfo.PRIVATE_FLAG_PRIVILEGED, "PRIVILEGED"` in PRIVATE_FLAG_DUMP_SPEC, printed at L5199–5200 as `privateFlags=`.
- **Fix:** `UPDATED_SYSTEM_APP, PRIVILEGED)` → `UPDATED_SYSTEM_APP; privateFlags PRIVILEGED)`.
- **Also stated in:** `checks/driver-package.md` L68 has it right ("flags=[ … ] and privateFlags=[ … ]").

### F11. BBD6: drift: three more Qualcomm rules, gated by a game's profile
- **Says:** "the automatic per-driver switches for Qualcomm's driver (ID 8) are `DM_VK_GS_FILL=1` and `DM_VK_MESH=0` where the driver has mesh shaders".
- **Source:** v0.3.54 `dm/gfx/vk_android/vka_auto.h` L43 `VKA_AUTO_ADD(q && in->prof_one_lane, "DM_VK_ONE_LANE", 1, …)`, L45 `VKA_AUTO_ADD(q && !in->memu && in->prof_prepass_cut, "DM_VK_MESH_PREPASS_SKIP", 1, …)`, L46 `VKA_AUTO_ADD(q && in->prof_oq_split, "DM_VK_OQ_SPLIT_PASS", 1, …)`. Ocarina's `game.tsv` has mesh_prepass_cut rows (L141–157) and `occlusion_split_pass off` (L124).
- **Fix:** `are DM_VK_GS_FILL=1 and DM_VK_MESH=0 where the driver has mesh shaders` → `are DM_VK_GS_FILL=1, DM_VK_MESH=0 with mesh shaders, and three set by a game's profile`.
- **Also stated in:** `checks/banana.md` L19 (BN6 row).

### F12. README L3, handoff README L16: stale: the old prefixes
- **Says:** "Prefixes: **VX** DXVK, **VT** Turnip and Mesa, **VF** FEX and GameNative, **VB** Banana Native, **VG** Android's updatable-driver path"; handoff: "Staged as VX, VT, VF and VB lines".
- **Source:** the staged IDs are BX/BT/BF/BB/BG since today's rename; VX IDs now belong to another folder (`chain-inbox/PLAN.md` L151: "VXD15, VXL1").
- **Fix:** `**VX** DXVK, **VT** Turnip and Mesa, **VF** FEX and GameNative, **VB** Banana Native, **VG**` → `**BX** DXVK, **BT** Turnip and Mesa, **BF** FEX and GameNative, **BB** Banana Native, **BG**`; handoff `Staged as VX, VT, VF and VB lines` → `Staged as BX, BT, BF and BB lines`.
- **Also stated in:** `handoff/2026-12-05-gemini-primary-sources/README.md` L16–17.

### F13. checks/*.md against the raw reports: what the checkers accepted that the source does not support, and what they left out that it does
- **Accepted, not supported as staged:** the checkers' own additions in F4 ("filtered out by default"), F6 ("first in 26.2.0", from `tag --contains`), F8, F10, F11; BFO2's reason (table below); BBL3 (F5).
- **Left unchecked, though a source supports it:** P3's G18 (raw-report.md L601–603: "documenting no GraphicsEnvironment updatable-driver" change in Android 17). LineageOS's manifest `lineage-24.0` default.xml L14 has `revision="refs/tags/android-17.0.0_r1"`, and its GraphicsEnvironment.java (a50a09e) has chooseDriverInternal through getSphalLibraries byte-identical to 99b01a6 (diff empty): it holds, as a stand-in. G3's tag name android-17.0.0_r1 exists (same manifest); its build ID and commit stay unchecked.
- **Rejected or corrected, though the source supports Gemini:** none among those I re-read (G5, G10–G12, G14–G17, BN2, BN5–BN8, BN10, DX11, TU1).
- **Fix:** checks/driver-package.md G18 `unchecked` → `holds in LineageOS lineage-24.0 (android-17.0.0_r1 base)`.
- **Also stated in:** —

## Logic, conclusions, settings, builds and open items with a problem
| ID | Problem | Evidence | Proposed fix |
|---|---|---|---|
| BFL2 | Understates: the Samsung case is this phone (F1) | 27468b6 message | see F1 |
| BGL1, BGL2 (and README L16) | Overreach: a null `primaryCpuAbi` settles O10.3 (placeholder), but arm64-v8a shows native libraries, not a Vulkan driver, and the namespace must still link (BGD11) | GE L878–887 tests the ABI only; driver.cpp L235–245 | BGL2 `Pulling base.apk (P4, O10.3's step) is unnecessary` → `Pulling base.apk is unnecessary if primaryCpuAbi is null` |
| BGL4 | Wrong premise and overreach (F4) | liblog L388, properties.cpp L253–254; GpuStats.cpp L155–165 | see F4 |
| BBL3 | Overreach (F5) | LayerGuard.java L33, L109 | see F5 |
| BTL3 | Stable builds from 26.1.3 also bin only on request (F6) | relnotes 26.1.3 L82 | see F6 |
| BXL3, BXO2 | BXO2 is answered for Turnip V30: the probe's DXGI gave shared = video = 11,327 MB, which DXVK reports only when no heap is non-device-local | `kit/wine/results/2026-12-02-d3d12-probe-1.txt` L37; dxvk v2.4.1 `src/dxgi/dxgi_adapter.cpp` L346–350: "This can happen on integrated GPUs with one memory heap … if (!sharedMemory) sharedMemory = deviceMemory;"; D14.15 | BXL3 `[inferred; heaps unread]` → `[F7 on V30: D14.15; System's heaps unread]`; BXO2: the System driver only |
| BXO1 | Partly informed by [F7] data it does not cite: the 1 Dec log L154 "graphics pipeline libraries: not on this device" means EXT_graphics_pipeline_library or KHR_pipeline_library is missing on 512.800.39, not which | log L154; banana v0.3.54 `vka_dev.c` L194 (`x_gpl` needs both), L316 | add `(the 1 Dec log L154: one of the two is missing)` |
| BFO1 | Answered from git: 27468b6 is #2562's squash commit on master, 4 Dec 09:10 UTC; no tag contains it (`git tag --contains` empty; ls-remote tags end at v1.4.2-prerelease = f674209) | gamenative clone; ls-remote 5 Dec | close: `merged 4 Dec as 27468b6, in no tag on 5 Dec` |
| BFO2 | Its reason is unsupported, and it repeats L13.17 | FEX 2d4f40b: "On Linux, upstream has ideas for using this register for something else. We have a prctl to tell …"; FEX defines `PR_GET_TPIDRRO_CPU 0x7F1DBB0` itself (`FEXCore/include/FEXCore/Utils/PrctlUtils.h` L56–57); chain L13.17 "Android kernels do not fill `TPIDRRO_EL0` [inferred]" | `(expect: no, the kernel patch is late-2026 upstream)` → `(expect: no, as L13.17; the prctl is FEX's own)` |
| BFO4 | Answered (F3) | rev-list count | close with D13.18's fix |
| BGO1 | Repeats O10.3 and O12.8 (the same package question) without naming them; not answered on the phone | `chain/10-phone-platform.md` L167, `chain/12-turnip-and-driver-loading.md` L192 | name O10.3 and O12.8 in BGO1 |
| BGO2 | Partly answered at report level: D12.51 [report] "On Samsung phones, Developer options › Graphics Driver Preferences offers only Default and the system driver"; with BGD8 that predicts BGO1's null ABI | `chain/12-turnip-and-driver-loading.md` L77; Settings 0fb38ed L184–193 | add D12.51 to BGO2's expectation |
| BGO3 | Answerable now through a stand-in: LineageOS lineage-24.0 tracks android-17.0.0_r1, and its GE's updatable-driver functions equal 99b01a6's (BGD1–BGD6 hold). New in that GE: an ANGLE rule for game-category apps when the device's `config_angleForGamesEnabled` is true (AOSP default false, "overridden by RRO"), and a manifest opt-in skipped below `ro.vendor.api_level` 202604 | default.xml L14; GE a50a09e L499–562, L565–590 (L577); config.xml L6322–6323 | close for BGD1–BGD6 as [doc] (LineageOS lineage-24.0, not the AOSP tag); BGD7–BGD8 at 17 unread |
| BGO4 | Still open: aosp-mirror/platform_frameworks_native does not answer (`git ls-remote` asks for credentials, i.e. no public repository) | ls-remote 5 Dec | none |
| BXL1, BXL2, BTL1, BTL2, BFL1, BFL3, BBL1, BBL2, BXO3, BXO4, BTO1, BTO2, BFO3, BBO1 | No problem found (BXL1's log text matches dxvk v2.7.1 `dxvk_device_filter.cpp` L54 and `dxvk_device_info.cpp` L641, with `#ext` as the name) | — | — |

## Could not verify
- Whether Samsung sets `log.tag` or `persist.log.tag` (it decides whether F4's verbose lines show on this phone): `adb shell getprop log.tag; getprop persist.log.tag`.
- BGD10 and BGD11 at the AOSP tag (BGO4): frameworks/native is not on aosp-mirror; android.googlesource.com is blocked here.
- G3 and G4's build ID and commit of android-17.0.0_r1: no Android 17 tag on aosp-mirror; Lineage's manifest names only the tag.

## Not reached
- The raw P2 and P3 reports were read only at the claims named in F13 and at their Mesa-release and Android 17 passages, not end to end.
- BGD7 and BGD8 at Android 17 (Shell manifest, SettingsProvider, Settings app at lineage-24.0).

## Leads (from your own knowledge; not facts)
- Banana Native's frame step may treat a heat-slowed GPU as a non-heat slowdown on Android: `hle_nvn.c` (v0.3.54) around L2444 gates its GPU-slow path on `dm_thermal_now()` (always -1 here), and `fstep_cpu_slowed` returns 0 off Apple (around L2398–2399). Moderate confidence; check by tracing those two functions at v0.3.54 and on `android` f906fa0.
- After a One UI 9 (Android 17) update, GLES apps that declare the game category (Banana Native F7 does: BN9) could get ANGLE if Samsung's overlay sets `config_angleForGamesEnabled`. Low to moderate confidence; check `adb logcat -s GraphicsEnvironment` for "Enable ANGLE for game" after an update. Vulkan apps are not affected.
- GrapheneOS/platform_frameworks_native (already in `research/pool/projects/`) may hold Android 16 frameworks/native closer to the AOSP tag than Lineage, for BGO4. Low confidence; check `git ls-remote https://github.com/GrapheneOS/platform_frameworks_native` for an Android 16 tag.
