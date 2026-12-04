# Source pool: what changed

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

Newest first. The pool reads every source the research relies on and lists what changed, so it is here when you next open the repository. It never edits STATE.md or a report: check a change, then update them (and bump `known` in [registry/projects.yaml](registry/projects.yaml) when a report takes in a new release).

Labels: **[doc]** a project's own release, merge, tag or file · **[vendor]** a company's own channel · **[report]** an issue, an unmerged pull request or a user page, not checked · **[lead]** press, not opened.

**Last change found:** 4 Dec 2026. **What is read:** 281 projects (3 daily, 32 weekly, 246 monthly), 23 pages, 8 news feeds, 1 firmware listing, 2 Steam news, and 1361 other cited pages once a month; 3 projects and 3 pages on sites that refuse automated reading are listed to check by hand. Folders: [projects/](projects/README.md) · [pages/](pages/README.md) · [news/](news/README.md) · [vendor/](vendor/README.md) · [links/](links/README.md) · [data/](data/).

## Sources that could not be read

- **Ph42oN/dxvk-gplasync** (gitlab.com/Ph42oN/dxvk-gplasync): robots.txt asks crawlers not to read it; never read yet

## 4 December 2026

### Needs a look

- **Wick3dPhant0m/BananaNativeFork** is gone: https://git.eden-emu.dev/Wick3dPhant0m/BananaNativeFork answers HTTP 404. The research cites it 1 times [doc]
- **NotRexed/Hookshot** is gone: https://github.com/NotRexed/Hookshot answers HTTP 404. The research cites it 2 times [doc]
- **ravindu644/-android_kernel_sm_s931b** was archived (read-only): no more releases or fixes will come from it. https://github.com/ravindu644/-android_kernel_sm_s931b [doc]
- **Rinto02/RE5-Android-Recomp** is gone: https://github.com/Rinto02/RE5-Android-Recomp answers HTTP 404. The research cites it 1 times [doc]
- **shamonj03/BananaNative** is gone: https://github.com/shamonj03/BananaNative answers HTTP 404. The research cites it 1 times [doc]
- **slickdaddyy/gamehub-oss** was archived (read-only): no more releases or fixes will come from it. https://github.com/slickdaddyy/gamehub-oss [doc]
- **Sporif/dxvk-async** was archived (read-only): no more releases or fixes will come from it. https://github.com/Sporif/dxvk-async [doc]
- **whitebelyash/freedreno_turnip-CI** has moved: https://github.com/whitebelyash/freedreno_turnip-CI now answers as **whitebelyash/AdrenoToolsDrivers**. Update the registry and the citations [doc]
- **whitebelyash/mesa-tu8** was archived (read-only): no more releases or fixes will come from it. https://github.com/whitebelyash/mesa-tu8 [doc]
- **wiki/doitsujin** is gone: https://github.com/wiki/doitsujin answers HTTP 404. The research cites it 1 times [doc]
- **WinNative-Emu/Components** was archived (read-only): no more releases or fixes will come from it. https://github.com/WinNative-Emu/Components [doc]
- **WinNative-Emu/Drivers** was archived (read-only): no more releases or fixes will come from it. https://github.com/WinNative-Emu/Drivers [doc]
- **WinNative-Emu/WinNative** was archived (read-only): no more releases or fixes will come from it. https://github.com/WinNative-Emu/WinNative [doc]
- **xlulx/DroidDeck-Proton** is gone: https://github.com/xlulx/DroidDeck-Proton answers HTTP 404. The research cites it 1 times [doc]
- **zFitness/nx2androidX** has moved: https://github.com/zFitness/nx2androidX now answers as **zFitness/nx2arm**. Update the registry and the citations [doc]
- **GameNative** has 1 release newer than the research knows (v1.4.1, 25 Nov 2026): v1.4.2-prerelease (3 Dec 2026) [doc] https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.2-prerelease
  - *Why it matters:* The kit's four GameNative patches apply to master c1dc119: rebase them and rebuild GameNative F7. Read the notes for the FPS limiter, the adaptive cap, power control, the Samsung SDK and anything about Activation Required (STATE open item 3, open item 4).
- **GameNative proton-wine** has 5 releases newer than the research knows (proton-11.0-2-20261120, 20 Nov 2026): proton-11.0-3-20261203 (3 Dec 2026), proton-11.0-3-20261201 (1 Dec 2026), proton-11.0-3-20261130 (30 Nov 2026), proton-11.0-3-20261127 (27 Nov 2026), proton-11.0-3-20261126 (26 Nov 2026) [doc] https://github.com/GameNative/proton-wine/releases/tag/proton-11.0-3-20261203
  - *Why it matters:* F7 Wine is patched onto proton-11.0-2-20261120: check whether a new tag already contains patch 0001 (the lowercase drive letter), 0003, 0006, 0008, 0009 or 0010, then rebase kit/wine/patches and rebuild (STATE open item 6, the lean build).
- **FEX** has 1 release newer than the research knows (FEX-2611): FEX-2611.1 (11 Nov 2026) [doc] https://github.com/FEX-Emu/FEX/releases/tag/FEX-2611.1
  - *Why it matters:* GameNative bundles its own FEX builds: a FEX release reaches the phone through a GameNative release. A/B items for GTA V (kit manifest gtav-legacy).
- **fex-k1r0h** has moved: https://github.com/K1r0h/FEX now answers as **K1r0h/FEX-xla**. Update the registry and the citations [doc]
- **android/adpf-unreal-plugin** was archived (read-only): no more releases or fixes will come from it. https://github.com/android/adpf-unreal-plugin [doc]
- **aosp-mirror/platform_build** was archived (read-only): no more releases or fixes will come from it. https://github.com/aosp-mirror/platform_build [doc]
- **aosp-mirror/platform_frameworks_base** was archived (read-only): no more releases or fixes will come from it. https://github.com/aosp-mirror/platform_frameworks_base [doc]
- **aosp-mirror/platform_packages_apps_Settings** was archived (read-only): no more releases or fixes will come from it. https://github.com/aosp-mirror/platform_packages_apps_Settings [doc]
- **aosp-mirror/platform_system_core** was archived (read-only): no more releases or fixes will come from it. https://github.com/aosp-mirror/platform_system_core [doc]
- **catapult-project/catapult** was archived (read-only): no more releases or fixes will come from it. https://github.com/catapult-project/catapult [doc]
- **crueter/GameHub-8Elite-Drivers** has moved: https://github.com/crueter/GameHub-8Elite-Drivers now answers as **eden-emulator/GameHub-8Elite-Drivers**. Update the registry and the citations [doc]
- **gamehublite/gamehub-oss** has moved: https://github.com/gamehublite/gamehub-oss now answers as **slickdaddyy/gamehub-oss**. Update the registry and the citations [doc]
- **gamehublite/gamehub-oss** was archived (read-only): no more releases or fixes will come from it. https://github.com/gamehublite/gamehub-oss [doc]

### Vendor channels

- First reading: Samsung lists SM-F966U1 (USC): **F966U1UESECZK2/F966U1OYMECZK2/F966U1UESECZK2**, Android 17 [vendor]. Compare with the phone's own build (Settings › About phone › Software information)
  - *Why it matters:* STATE: do not update until a cool-start baseline exists. Updates are one-way, and a new GPU driver empties Banana Native's pipeline cache. Before any update, read the new build's Android version and driver, and run report 12's run A on the current firmware first.
- First reading: Samsung lists SM-F966U1 (XAA): **F966U1UESECZK2/F966U1OYMECZK2/F966U1UESECZK2**, Android 17 [vendor]. Compare with the phone's own build (Settings › About phone › Software information)
  - *Why it matters:* STATE: do not update until a cool-start baseline exists. Updates are one-way, and a new GPU driver empties Banana Native's pipeline cache. Before any update, read the new build's Android version and driver, and run report 12's run A on the current firmware first.
