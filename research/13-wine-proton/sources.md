# Sources for report 13

Read on 2 December 2026. *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), questions 8 and 10):* the readings span 2–3 December 2026 (UTC); Mesa main at `a41b0ca` and the YurNLator tag are dated 3 Dec. Git objects were read with `git` (`ls-remote`, shallow fetches and `log`). Hashes are abbreviated; dates are the dates recorded in git. Pages that could not be read are listed at the end. The deep-research report's own sources are listed at the end of [01](01-deep-research-report.md).

## Read directly from git

| Repository | What was read | Object | Date |
|---|---|---|---|
| [GameNative/proton-wine](https://github.com/GameNative/proton-wine) | tag `proton-11.0-2-20261120` (same commit as `proton-11.0-2-20261115`) | `a23e5548d1` | 15 Nov 2026 |
| same | PR #142, squash-merged into `proton_11.0-2` (branch head) | `63a44331fa731813d55cea5f5e914c5995e4033b` | 20 Nov 2026 |
| same | PR #122, squash-merged | `4967fba42` | 9 Nov 2026 |
| same | PR #119, squash-merged | `03e3e34f9` | 9 Nov 2026 |
| same | tag `proton-11.0-3-20261201`; branch `proton_11.0-3` head (PR #157) | `8baa1171d3`; `efbb3f12c` | 1 Dec 2026 |
| same | `android/ntsync_android/README.md`; `build-scripts/build-step-arm64ec.sh` at `a23e5548d1`, `63a44331fa` and `proton-11.0-3-20261201` | — | — |
| same | Dry run: 12 F7 patches (`git am`) then the build script's 93 patches (`git apply`) at `63a44331fa` | 92 of 93 apply; the one failure is also present without F7 and at `a23e5548d1` | 2 Dec 2026 |
| [HansKristian-Work/vkd3d-proton](https://github.com/HansKristian-Work/vkd3d-proton) | "Support hybrid_patchable on the command queue vtable" (PR #3217; PR head `6b6a170`) | `20c0ab2` | 19 Aug 2026 |
| same | tag `v3.1` | `4522cc1` | 28 Oct 2026 |
| same | master head (111 commits after v3.1) | `55efc53` | 2 Dec 2026 |
| same | branch `proton-11` head, based on `v3.0a`, without `20c0ab2` | `b5cecb2` | 8 Oct 2026 |
| [ValveSoftware/Proton](https://github.com/ValveSoftware/Proton) | tag `proton-11.0-3` = `proton_11.0` head; `Makefile.in`; submodule vkd3d-proton → `b5cecb2` | `e78e123` | 20 Nov 2026 |
| same | `experimental_11.0` head; vkd3d-proton → `30b0eb9` (contains `20c0ab2`) | `7d2df86` | 25 Nov 2026 |
| same | `bleeding-edge` head; vkd3d-proton → `f8c1cae` (contains `20c0ab2`) | `1d3a63c` | 2 Dec 2026 |
| [GameNative/FEX](https://github.com/GameNative/FEX) | `gamenative/README.md`, `UPSTREAM` (FEX-2611.1), `SERIES_VERSION` (13), `series` (0001–0024); tags gn-5 to gn-13; `gn-8..gn-13` = 13 commits | gn-13 = `1afd77d` | 2 Dec 2026 |
| [FEX-Emu/FEX](https://github.com/FEX-Emu/FEX) | tags `FEX-2611` and `FEX-2611.1` (newest) | — | 5 and 11 Nov 2026 |
| same | "Wire up support for using TPIDRRO as CPU core index on Linux" | `2d4f40b` | 2 Nov 2026 |
| same | PR #6169, K1r0h's SHUFPS lowering, merged | `2498816` | 26 Nov 2026 |
| same | main head (149 commits after FEX-2611.1; corrected 5 Dec 2026 from 349) | `efe2bb7` | 2 Dec 2026 |
| [K1r0h/FEX](https://github.com/K1r0h/FEX) | tag `FEX-2611.1-xla`, `README-XLA.md` (lazy AFP). *Corrected 3 Dec 2026 (chain D13.19, D4.14):* the fork's repository is now named FEX-xla | `56435ea` | 27 Nov 2026 (*corrected 3 Dec 2026:* 28 Nov 2026, 03:36 UTC) |
| [utkarshdalal/GameNative](https://github.com/utkarshdalal/GameNative) | tag `v1.4.2-prerelease`; the 42 changes after `v1.4.1`; #2489 (gn-8 to the manifest), #2518, #2549, #2550, #2552. *Corrected 3 Dec 2026 (chain D16.46, D16.49):* the tag first pointed at `0c0650e`, then at `645da3f` on 2 Dec, and since 3 Dec at `f674209` (47 changes after `v1.4.1`); the release and its APKs date from 3 Dec | `645da3f` | 2 Dec 2026 |
| [bylaws/liblinkernsbypass](https://github.com/bylaws/liblinkernsbypass) | PR #6 head (open); master head | `6b34518`; `aa39758` | 9 Nov 2026; 10 Sep 2024 |
| [wine-mirror/wine](https://github.com/wine-mirror/wine) | tags `wine-11.22`, `wine-11.23`; master head; `dlls/kernelbase/debug.c`; 2026 history of `dlls/wineandroid.drv` (51 commits) | master `7736055` | 13 and 27 Nov; 2 Dec 2026 |
| [mesa/mesa](https://gitlab.freedesktop.org/mesa/mesa) | tags `26.3-branchpoint`, `mesa-26.3.0`, `mesa-26.3.1`, `mesa-26.2.8`; main head; the A8xx and `tu/kgsl` commits named in 02, question 10 | main `a41b0ca` | 15 Oct; 9, 18 and 25 Nov; 3 Dec 2026 |
| [doitsujin/dxvk](https://github.com/doitsujin/dxvk) | tag `v3.2` | — | 26 Nov 2026 |
| [ptitSeb/box64](https://github.com/ptitSeb/box64) | tags `v0.4.4`, `v0.4.5-1` | — | 2 and 7 Aug 2026 |
| [The412Banner/Banners-Turnip](https://github.com/The412Banner/Banners-Turnip) | tag `v27.0.0-20261202` | — | 2 Dec 2026 |
| [StevenMXZ/Adreno-Tools-Drivers](https://github.com/StevenMXZ/Adreno-Tools-Drivers) (formerly `freedreno_turnip-CI`) | Turnip tags `v27.0.0-R1` (V38), `v39`, `v40` | — | 19 Oct, 7 Nov, 23 Nov 2026 |
| [whitebelyash/freedreno_turnip-CI](https://github.com/whitebelyash/freedreno_turnip-CI) | tags `tu_v30`–`tu_v32` | — | 29 Jul 2026 |
| Front-ends | YurNayt/YurNLator `v1.2.0`; WinNative-Emu/WinNative `v0.8.0-beta`; WinNative-Emu/Drivers `v1.19`; WinNative-Emu/Components `Weekly-2026-11-20`; Producdevity/gamehub-lite `v5.1.8`; Droid-Deck/DroidDeck `0.7.11`; brunodev85/winlator `v11.2.0`; StevenMXZ/Winlator-Ludashi `v5.1-h`; The412Banner/Bannerlator `3.3.1`; coffincolors/winlator `cmod_v13.1`; KreitinnSoftware/MiceWine (last commit); KreitinnSoftware/MiceWine-Application (asks for a login) | — | see 02, question 8 |

## Release pages, documentation and vendor pages

- GameNative/proton-wine, release `proton-11.0-2-20261120` ("Built from commit: 63a4433"): https://github.com/GameNative/proton-wine/releases/tag/proton-11.0-2-20261120
- vkd3d-proton PR #3217: https://github.com/HansKristian-Work/vkd3d-proton/pull/3217
- GameNative release `v1.4.2-prerelease`: https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.2-prerelease
- GameNative PR #2520: https://github.com/utkarshdalal/GameNative/pull/2520
- liblinkernsbypass PR #6: https://github.com/bylaws/liblinkernsbypass/pull/6
- StevenMXZ driver releases (Turnip entries only; the Qualcomm packages on the same page are not linked here): https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases
- Banners-Turnip release notes v27.0.0-20261202: https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261202
- FEX-Emu, "The scourge of x86 emulation" (September 2026): https://fex-emu.com/Scourge-of-emulation/
- LWN, "Support for the TSO memory model on Arm CPUs" (2024): https://lwn.net/Articles/970907/
- Phoronix, "NTSYNC Driver Ready For Enhancing Windows Gaming With Linux 6.14": https://www.phoronix.com/news/Linux-6.14-NTSYNC-Driver-Ready
- WineHQ news (archived copy of February 2026, for the 11.0 release schedule): https://www.winehq.org/news
- VideoCardz, Snapdragon Control Panel 2026.3 with driver updates for X2 laptops (10 Sep 2026): https://videocardz.com/newz/snapdragon-control-panel-2026-3-adds-game-optimization-and-driver-updates-for-x2

## News and user reports

- Android Authority, "Qualcomm could finally fix a major issue with PC emulation on Android" (23 Sep 2026): https://www.androidauthority.com/qualcomm-pc-game-emulation-support-android-3714423
- Android Authority, "Qualcomm's latest Snapdragon chips are compatible with Android's Linux Terminal app" (5 Nov 2026): https://www.androidauthority.com/snapdragon-android-linux-terminal-3732212
- Android Authority, "I used DeX to turn my Galaxy S25 Ultra into a lightweight gaming PC" (14 Aug 2026): https://www.androidauthority.com/galaxy-s25-ultra-dex-lightweight-gaming-pc-3668734
- SammyGuru, "Android 17's Linux Terminal Keeps Getting Better…" (2 Jul 2026): https://sammyguru.com/android-17-linux-terminal-gets-better/
- Gadget Hacks, "Android Linux Terminal GPU Acceleration Lands on Pixel 10 With Major Limits" (3 Jun 2026): https://android.gadgethacks.com/news/android-linux-terminal-gpu-acceleration-lands-on-pixel-10-with-major-limits/
- Samsung Community, S25 Ultra Linux Terminal greyed out on One UI 8 (Sept 2025): https://community.samsung.com/us/conversations/galaxy-s25/S25-Ultra-Linux-Terminal-still-can-t-get-virtualization-access/us_3360522
- GitHub user report with a European Fold 7's kernel string and page size (19 Jul 2026): https://github.com/BuSung-dev/Root-My-Galaxy/issues/23
- DroidDeck issue #2041 (Xiaomi 18 Pro, Android 17): https://github.com/Droid-Deck/DroidDeck/issues/2041
- DroidDeck issue #64 (Galaxy S25 on Android 17, via the FPS 08 ledger): https://github.com/Droid-Deck/DroidDeck/issues/64
- APKPure listing, GameHub 6.3.2: https://apkpure.com/gamehub/com.xiaoji.egggame/download/6.3.2
- printserver.ink, Box64 vs FEX on a Cortex-A53 (January 2026): https://printserver.ink/blog/box64-vs-fex/

## Repository sources relied on

- `research/STATE.md`; `research/12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md` (driver builds per firmware, One UI version, Android 17 notes)
- `research/fps/04-gta-v-in-gamenative.md` (GameNative defaults; Turnip V30's date) and `research/fps/08-claims-ledger.md` (PR #142's measurement; DroidDeck on Android 17)
- `research/fps/notes/gap-gtav-enhanced.md` (earlier reading of PR #3217 and of GameNative's VKD3D 3.1 build)
- `kit/wine/README.md`, `kit/wine/ENHANCED.md`, `kit/gamenative/patches/0003-Turn-FEX-code-data-upload-off-by-default.patch`, `.github/workflows/f7-proton-wine.yml`

## Added for 03 (read 3 December 2026, 02:00–03:00 UTC)

| Source | What was read | Result |
|---|---|---|
| WineHQ Bugzilla REST API, `https://bugs.winehq.org/rest/bug` | Quicksearch, summary and comment-text searches listed in [03](03-error-433-upstream-and-default-build.md), part A; bugs 18573, 47242, 50430, 57047, 59411, 59624 | No bug covers the lowercase-drive failure |
| WineHQ GitLab API, `https://gitlab.winehq.org/api/v4/projects/wine%2Fwine/merge_requests` | Keyword searches across all states; 773 open merge requests listed; [!11829](https://gitlab.winehq.org/wine/wine/-/merge_requests/11829) and its diff (its notes need a login) | No merge request changes the check |
| [wine/wine on GitLab](https://gitlab.winehq.org/wine/wine), git | `refs/merge-requests/<n>/head` for all 773 open merge requests; `dlls/kernelbase/debug.c` in each | All 773 keep the uppercase-only check |
| [wine/wine-staging](https://gitlab.winehq.org/wine/wine-staging), git | `patches/` at `790f9f2` (1 Dec 2026) | Nothing on this function |
| [ValveSoftware/wine](https://github.com/ValveSoftware/wine), git | `dlls/kernelbase/debug.c` on `proton_11.0` `957ac7c`, `experimental_11.0` `4c5e47d`, `bleeding-edge` `e7268db` | All keep the check |
| [utkarshdalal/GameNative](https://github.com/utkarshdalal/GameNative), git | `manifest.json`, `ContainerUtils.kt`, `DefaultVersion.java` at `v1.4.1` and `645da3f`; PRs #2483 (`973d31f`), #2488 (`44dced0`), #2454 (`0b1567f`) | `proton-11.0-2-arm64ec-13` is the default for new containers; it downloads from `downloads.gamenative.app` |
| Packages, opened and searched, not run | `downloads.gamenative.app/proton-11.0-2-arm64ec-13.wcp` (sha256 `2c53d73c…`); release `proton-11.0-2-20261120` asset `proton-11.0-2-arm64ec.wcp` (`9cda61b7…`); F7 `proton-11.0-2-arm64ec-7014.wcp` (`0b1a302d…`, matches its `SHA256SUMS`) | The first two are identical except `profile.json`; both contain `WINE_SEMAPHORE_RECYCLE`, F7 7014 does not |

## Could not be read

- WineHQ's Bugzilla and GitLab *web pages* sit behind an anti-bot check ("Making sure you're not a bot"). Their APIs answer, and 03 uses them. The review notes of merge request !11829 need a WineHQ login.
- Reddit and YouTube pages (blocked or rate-limited), including a Box64 vs FEXCore comparison on a Snapdragon 8 Gen 2.
- The full asset list of GameNative's `v1.4.2-prerelease` page (the expanded-assets fetch failed; the page shows two assets). *Corrected 3 Dec 2026 (chain D16.4, D16.46):* on 2 Dec no release existed, so the two were the tag's source archives; since 3 Dec the release lists two APKs beside them.
