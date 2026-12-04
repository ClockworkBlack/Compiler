# whitebelyash/mesa-tu8

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/whitebelyash/mesa-tu8 · checked monthly · followed because the research cites it 10 times

**Archived:** read-only; nothing new will come from it.

## Releases

- [**patchset-head-v2**](https://github.com/whitebelyash/mesa-tu8/releases/tag/patchset-head-v2) “Mesa 26.1 KGSL hacks” · 2 Mar 2026 · 2 files
  - Another release of my hacks. Should apply over current clean 26.1-git tree, based on gen8-clean branch. Now contains proper A830 config, some work on a810/825/829 and other stuff. Nothing more. Apply with git am.
- [**patchset-head**](https://github.com/whitebelyash/mesa-tu8/releases/tag/patchset-head) “Turnip KGSL Gen8 patches” · 20 Jan 2026 · 6 files
  - These are patches extracted from my repo enabling Turnip on KGSL/gen8. Apply with git am Files: · tu\_gen8\_kgsl\_android.patch - bare minimum to boot & use Turnip on Android. Includes UBWC 5.0/6.0 definitions extracted from the upstream MR as well as the DRM format modifier hack. Does not support …

## Code the research quotes

The latest commit that touched each file on its branch.

- [`src/freedreno/vulkan` on HEAD](https://github.com/whitebelyash/mesa-tu8/blob/HEAD/src/freedreno/vulkan): 25 Apr 2026 “tu: add branch author to the driver info string” · quoted in research/adreno-830/notes/translation-layers.md
- [`src/freedreno/vulkan/tu_device.cc` on HEAD](https://github.com/whitebelyash/mesa-tu8/blob/HEAD/src/freedreno/vulkan/tu_device.cc): 25 Apr 2026 “tu: add branch author to the driver info string” · quoted in research/adreno-830/notes/verification/translation-layers.verify.md
- `src/freedreno/common/freedreno_devices.py` on master: **no longer there** · quoted in research/adreno-830/notes/verification/silicon-architecture.verify.md
- `src/freedreno/vulkan/tu_device.cc` on master: **no longer there** · quoted in research/adreno-830/notes/verification/silicon-architecture.verify.md
- `src/util/00-mesa-defaults.conf` on master: **no longer there** · quoted in research/adreno-830/notes/verification/silicon-architecture.verify.md
