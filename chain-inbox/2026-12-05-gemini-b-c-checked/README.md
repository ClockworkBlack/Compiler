# 5 Dec: Gemini reports B and C, checked at their real sources

Staged, not in the chain. Prefixes: **BX** DXVK, **BT** Turnip and Mesa, **BF** FEX and GameNative, **BB** Banana Native, **BG** Android's updatable-driver path (D data, L logic, O open items; VX, VT, VF, VB and VG until the merge of 5 Dec). Each data line was read on 5 Dec 2026 at a pinned commit or tag (the Source cell names it) by this session, not taken from Gemini's text. Gemini's raw reports stay unchecked in [handoff/2026-12-05-gemini-primary-sources/results/](../../handoff/2026-12-05-gemini-primary-sources/results/); the per-claim verdicts with copied quotes are in [checks/](checks/).

**Result first.**
- **DXVK 2.7 and 2.7.1 hard-require `VK_KHR_pipeline_library`**, which Samsung's builds of the phone's own driver do not list. 2.4.1 and 3.x do not require it. So on the System driver it is most likely 2.7.x that fails to start, not 3.x as Gemini said. This touches the planned DXVK step 2.7.1-1 (BXD2, BXL1, BXO1).
- **DXVK 3.x needs Vulkan 1.3.0 plus 53 required entries, not Vulkan 1.4.** Chain D14.1 and D14.2 hold. The "Vulkan 1.4" in the release notes is advice, and no code reads the JSON profile Gemini cited (BXD1, BXL2).
- **V30's 128-wide waves come from one commit by DVD, dated 15 Apr 2026.** In V30's tree it is `d4801efa`; Banners' patch has it as `1ebd39a` and mesa-unified as `031918ec`. Our two readings were the same commit under rebased hashes. V30's default wave width is 128, not only its maximum (BTD1, BTD2, BTL1, BTL2).
- **Banners' 660-test result names its device:** an AYANEO Pocket FIT Elite (Adreno 830). This contradicts D12.22 and D15.17 (BTD5).
- **GameNative's 4 Dec fix #2562 (`27468b6`) names the Samsung wrapper fault.** The Android 17 rebuilt libraries depended on `libandroid.so`, which game processes on Samsung and Xiaomi phones cannot load. Builds from `f674209` (the 1.4.2 prerelease) and `c1dc119` (the F7 base) carry it: their Adreno archive's two libraries list libandroid.so (git's bundled copy, checked 5 Dec: chain D16.51), so custom drivers most likely fail in them on this phone (BFD2, BFL2).
- **FEX-2612 is out** (tagged 4 Dec). This contradicts D13.18 on today's state (BFD7).
- **Banana Native's built-in heat cap never runs on this phone.** The cap would hold 30 fps at thermal state 2 or more, but Android gets the default reading -1. All 358 of the app's own thermal readings in the five Fold 7 logs are -1, while Android's thermal status in the same logs reached 2–4 (BBD5, BBD10).
- **There is no Banana Native release after v0.3.54.** `v0.3.55-preview` is older, from a parallel preview line (BBD1).
- **Android 16's opt-in rules hold as we read them on 2 Dec** (D12.50). Two additions:
  - the pre-release gate also governs `updatable_driver_all_apps=2`;
  - a driver package is used only if it is a system package with an arm64 ABI, so `dumpsys package`'s `primaryCpuAbi=` shows whether it can hold one (null: a placeholder) without pulling the APK (BGD3, BGD5, BGL1, BGL2).

**What was checked.** Gemini's 80 claims, per area:

| Area | Claims | Confirmed | Corrected | Refuted | Unchecked (why) |
|---|---|---|---|---|---|
| DXVK (DX) | 13 | 8 | 4 | 0 | 1 (DX13: github.com and its API refused this session) |
| Turnip and Mesa (TU) | 12 | 1 | 10 | 0 | 1 (TU12: github.com refused) |
| FEX and GameNative (FX) | 10 | 5 | 3 | 1 (FX3) | 1 (FX5: nothing to read at a pin) |
| Banana Native (BN) | 11 | 4 | 6 | 0 | 1 (BN11: lsfg-vk.dev refused) |
| Driver package (G) | 34 | 8 | 6 | 1 (G5: Gemini said the AOSP files could not be opened; they open) | 19: G3, G4, G18 (no Android 17 tag on the mirror); G19–G34 (bayton.org, apkmirror, xdaforums, Google Play, FauxVkDB, qualcomm.com and GitHub issues refused) |

"Corrected" means the source supports the claim only with other wording, lines or hashes; the staged line carries the source's wording. FX6's mechanism and figures were confirmed from the commit, not from the release notes Gemini cited, so it counts as corrected. G13 and G16 are confirmed in the LineageOS stand-in only (below). Unchecked claims are **not** staged.

**Where each Source points.** "repo at X" means the repository at that tag or commit. Hosts:
- GitHub (`raw.githubusercontent.com` or a git clone): doitsujin/dxvk, utkarshdalal/GameNative, FEX-Emu/FEX, GameNative/FEX, whitebelyash/mesa-tu8 and the Banners-Turnip repository;
- Mesa's GitLab (`gitlab.freedesktop.org`, files and API);
- Banana Native's Forgejo (`git.eden-emu.dev/Wick3dPhant0m/BananaNative`, clone and API);
- Android's GitHub mirror (`aosp-mirror/platform_frameworks_base`, `platform_packages_apps_settings`, `platform_build`) at tag `android-16.0.0_r2`: frameworks/base is commit `99b01a65cc4c104933788b3143285ab6bae65827`; build's `core/build_id.mk` line 21 reads `BUILD_ID=BP2A.250605.031.A3`, the phone's build.

**A stand-in, marked.** `frameworks/native` was not reachable at the Android tag: it is not on the mirror, and android.googlesource.com was refused. BGD10 and BGD11 were read in LineageOS's Android 16 branch (`lineage-23.0` at `2856362`), and their label says so.

**Folding in.** Each line names the chain IDs it agrees with, adds to or contradicts. The ones that change a standing line:
- STATE's Samsung wrapper risk (BFD2): STATE and link 16 changed on 5 Dec from git's own copy (chain D16.51, L16.4, O16.5), so BFD2 adds only the commit's wording;
- the DXVK step order in STATE open item 3 (BXL1).

Already in the chain by the fact-check of 5 Dec: D12.22 and D15.17 (the device), D12.66 (`35b851c`), D13.18 (FEX-2612 tagged 4 Dec; 149 commits, not 349), D14.41 (three times to 3.1.1, four from 3.2), D18.37 (the GPL sentence is in README.md).

## Data

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| BGD12 | aosp-mirror has no Android 17 tag (newest frameworks_base android-16 tag: android-16.0.0_r3, 33b96ce); frameworks_native is not reachable there and android.googlesource.com is blocked from this session | [doc] | git ls-remote on aosp-mirror, 5 Dec 2026 | link 10: Android 17's version of these rules unread |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| BXO4 | DXVK 3.2 release notes and CI run 45854681840 (artifact name, 49.1 MB, time) | Re-read github.com/doitsujin/dxvk/releases and the Actions run from a host that reaches github.com | network | Only re-pins D14.42 and the DX11 quote; nothing moves |
| BTO1 | Whether mesa-tu8 is archived, and since when | Open github.com/whitebelyash/mesa-tu8 in a browser, or `gh api repos/whitebelyash/mesa-tu8` from a session with access | GitHub web access | Nothing for V30, whose commit is fixed; only whether V-numbers after V30 can come from it |
| BGO4 | The same frameworks/native lines at the AOSP tag | Read GpuService.cpp, GpuStatsInfo.cpp, GraphicsEnv.cpp and driver.cpp at android-16.0.0_r2 on googlesource | a host with access | Upgrades BGD10 and BGD11 from the Lineage stand-in to [doc] at the tag |
