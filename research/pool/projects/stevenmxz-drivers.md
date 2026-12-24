# stevenmxz-drivers

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/StevenMXZ/Adreno-Tools-Drivers · checked weekly · followed because in kit/watch/projects.json

**Why it matters:** Turnip Gen8 V-series and v27 R-builds (GameNative's default for Adreno 83x, Turnip Gen8 V30, comes from here) and extracted Qualcomm drivers: a new R-build based on Mesa main after 24 Nov 2026 is a GTA V driver A/B arm

## Releases

- [**v27.0.0-R4-patch**](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v27.0.0-R4-patch) “Turnip v27.0.0-R4-patched” · 13 Dec 2026 · 1 file
  - A7xx — RE Engine & A7xx gen1 RE Engine workarounds (A7xx gen1) by (Hugo and Nandinho): \\- experimental AtomicInt64 emulation and compute fixes for Resident Evil Requiem, PRAGMATA, and Monster Hunter Stories 3. \\- Mesa MR !45752 (A7xx gen1 / A725) by Danylo Piliaiev: fixes hangs/rendering issues in …
- [**v27-r4**](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v27-r4) “Turnip Gen8 V41 / Turnip v27.0.0-R4” · 13 Dec 2026 · 5 files
  - V41 / v27-R4 build from upstream mesa https://gitlab.freedesktop.org/mesa/mesa Vulkan Version 1.4.370
- [**v886.6**](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v886.6) “Qualcomm driver v886.6” · 24 Nov 2026 · 1 file
  - Qualcomm Driver v886.6 for Adreno A7xx (android 13 or newer) Credits to OnickerMeow and Hugo
- [**v891.17**](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v891.17) “Qualcomm driver v891.17” · 24 Nov 2026 · 1 file
  - Qualcomm Driver v891.17 for Adreno A8xx Credits to OnickerMeow
- [**v40**](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v40) “Turnip v27.0.0-R3” · 23 Nov 2026 · 1 file
  - v27-R3/v40 build from upstream mesa https://gitlab.freedesktop.org/mesa/mesa Now, a6xx, a7xx, a8xx, and all patches are built into a single driver, making future builds easier to maintain. If you encounter any problems, please report them under Issues. and here the Patches and Credits Vulkan …
- [**v39**](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v39) “Turnip Gen8 V39 / Turnip v27.0.0-R2” · 7 Nov 2026 · 4 files
  - V39 / v27-R2 build from upstream mesa https://gitlab.freedesktop.org/mesa/mesa V39 patched with extra patchs unmerged for AAA games/performance, use unpatched if you have issues Vulkan Version 1.4.367
- [**v891.14**](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v891.14) “Qualcomm driver v891.14” · 6 Nov 2026 · 1 file
  - Qualcomm Driver v891.14 for Adreno A8xx Credits to OnickerMeow
- [**v891.11**](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v891.11) “Qualcomm Driver v891.11” · 23 Oct 2026 · 1 file
  - Qualcomm Driver v891.11 for Adreno A8xx extracted from Xiaomi sources Credits to OnickerMeow
- [**v27.0.0-R1**](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v27.0.0-R1) “Turnip Gen8 V38 / Turnip v27.0.0-R1” · 19 Oct 2026 · 4 files
  - V38 build from: https://github.com/whitebelyash/mesa-unified/tree/turnip/gen8 + mesa Upstream for A8xx GPUs ( a840, a830, a829, a825, 810) V38 patched with Winnative patchs/hacks https://github.com/WinNative-Emu/Drivers/tree/main/patches https://github.com/Vauzi-17/710/tree/experiment/patches mesa …
- [**v891.7**](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v891.7) “Qualcomm Driver v891.7” · 5 Oct 2026 · 1 file
  - Qualcomm Driver v891.7 for Adreno A8xx extracted from Honor Firmware.

## Pull requests and issues the research follows

- [#8](https://github.com/StevenMXZ/Adreno-Tools-Drivers/issues/8) issue: **closed** 26 Nov 2026 · “\[Feature Request\] Native mesh shading support” · cited in research/05-day-one-system-for-new-recompilations.md, research/06-switch-2-games-natively-alongside-windows-stack.md, research/07-closing-open-challenges-banana-anka.md, research/08-claude-build-plan-fold7-runtime-layer.md, research/fps/notes/ocarina-adreno830-driver-mesh.md, research/fps/notes/prior-ocarina.md

## Issues and pull requests that match our questions

Reports, not facts: what users or developers say, unchecked.

- [#16](https://github.com/StevenMXZ/Adreno-Tools-Drivers/issues/16) “\[Bug\] Dying Light 2: Ray Traced Shadows broken on Adreno 840 (missing shadows, neon green/orange light bleed)” · open 11 Dec 2026 · matches adreno-830, d3d12-arm, ocarina-picture
- [#15](https://github.com/StevenMXZ/Adreno-Tools-Drivers/issues/15) “Crash on startup with Adreno 825 using Rutabaga v3 drivers” · open 11 Dec 2026 · matches adreno-830
- [#12](https://github.com/StevenMXZ/Adreno-Tools-Drivers/issues/12) “Request: full v891.17 driver” · closed 1 Dec 2026 · matches adreno-830
- [#9](https://github.com/StevenMXZ/Adreno-Tools-Drivers/issues/9) “Screen freeze (GPU hang) after 30–60 mins on Turnip v40” · open 25 Nov 2026 · matches adreno-830, d3d12-arm, windows-arm
- [#10](https://github.com/StevenMXZ/Adreno-Tools-Drivers/issues/10) “\[Adreno 840\] Distant terrain/objects blinking black in Sekiro” · open 25 Nov 2026 · matches adreno-830, ocarina-picture

## Code the research quotes

The latest commit that touched each file on its branch.

- [`CREDITS.md` on A8xx](https://github.com/StevenMXZ/Adreno-Tools-Drivers/blob/A8xx/CREDITS.md): 21 Dec 2026 “turnip: add A8xx SP hysteresis and GMEM autotune bandwidth tweak for patched builds” · quoted in research/fps/notes/ocarina-adreno830-driver-mesh.md, research/turnip-adreno830/sources.md
