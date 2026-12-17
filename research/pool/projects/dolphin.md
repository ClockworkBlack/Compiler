# Dolphin

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/dolphin-emu/dolphin · checked weekly · followed because in the registry

**Why it matters:** STATE: NFL Street Reborn needs Dolphin 2609b or newer. Any newer release is fine to use.

**What the research learned:**
- TheMac3/NFLStreet-dolphin is not Reborn's fork: it belongs to NFLStreetRemastered, a separate project (report 08).

**Not this project (look-alike copies):** github.com/TheMac3/NFLStreet-dolphin

**The research is built on:** 2609b (8 Nov 2026). Nothing newer has been released.

## Tags (newest first)

- [2609b](https://github.com/dolphin-emu/dolphin/releases/tag/2609b) · 7 Nov 2026
- [2609a](https://github.com/dolphin-emu/dolphin/releases/tag/2609a) · 8 Oct 2026
- [2609](https://github.com/dolphin-emu/dolphin/releases/tag/2609) · 23 Sep 2026
- [2606a](https://github.com/dolphin-emu/dolphin/releases/tag/2606a)
- [2606](https://github.com/dolphin-emu/dolphin/releases/tag/2606)
- [2603a](https://github.com/dolphin-emu/dolphin/releases/tag/2603a)
- [2603](https://github.com/dolphin-emu/dolphin/releases/tag/2603)
- [2512](https://github.com/dolphin-emu/dolphin/releases/tag/2512)
- [2509](https://github.com/dolphin-emu/dolphin/releases/tag/2509)
- [2506a](https://github.com/dolphin-emu/dolphin/releases/tag/2506a)

## Pull requests and issues the research follows

- [#14819](https://github.com/dolphin-emu/dolphin/pull/14819) pull request: **open** 3 Nov 2026 · “DriverDetails: Set fixed versions for old Adreno bugs” · cited in research/adreno-830/notes/emulator-ecosystem.md, research/adreno-830/notes/verification/emulator-ecosystem.verify.md
- [#14835](https://github.com/dolphin-emu/dolphin/pull/14835) pull request: **merged** 7 Oct 2026 · “VideoCommon: Prefer Vulkan over OpenGL on Linux” · cited in research/adreno-830/notes/emulator-ecosystem.md
- [#14899](https://github.com/dolphin-emu/dolphin/pull/14899) pull request: **merged** 4 Oct 2026 · “VideoCommon: Work around Adreno TEV zero input miscompilation” · cited in research/adreno-830/notes/emulator-ecosystem.md, research/adreno-830/notes/verification/emulator-ecosystem.verify.md
- [#14958](https://github.com/dolphin-emu/dolphin/pull/14958) pull request: **merged** 31 Oct 2026 · “Vulkan: Allow custom drivers on Mali devices” · cited in research/adreno-830/notes/emulator-ecosystem.md
- [#15071](https://github.com/dolphin-emu/dolphin/pull/15071) pull request: **merged** 2 Dec 2026 · “Android: Allow custom drivers regardless of GPU vendor” · cited in research/adreno-830/notes/emulator-ecosystem.md, research/adreno-830/notes/verification/emulator-ecosystem.verify.md
- [#15089](https://github.com/dolphin-emu/dolphin/pull/15089) pull request: **open** 5 Dec 2026 · “AudioCommon: Remove OpenSLESStream in favor of just using Cubeb on Android.” · cited in chain-inbox/pool/README.md, chain-inbox/pool/pool.json

## Merged in the last 30 days that match our words

- [#15050](https://github.com/dolphin-emu/dolphin/pull/15050) “Android: Add hotkey for opening the emulation menu” · 29 Nov 2026 · matches "Android"
- [#15051](https://github.com/dolphin-emu/dolphin/pull/15051) “Android: Fix online system update after disc system update” · 25 Nov 2026 · matches "Android"

## Issues and pull requests that match our questions

Reports, not facts: what users or developers say, unchecked.

- [#15117](https://github.com/dolphin-emu/dolphin/pull/15117) “Increase fast forward speed limit range to 400%” · open 17 Dec 2026 · matches "Android"
- [#15127](https://github.com/dolphin-emu/dolphin/pull/15127) “Android: Automatically assign Gaming Control Center gamepads” · closed 16 Dec 2026 · matches "Android"
- [#15107](https://github.com/dolphin-emu/dolphin/pull/15107) “Android: Adjust custom RTC date picker end year to 2099 to match GameCube and Qt UI.” · open 13 Dec 2026 · matches "Android"
- [#14721](https://github.com/dolphin-emu/dolphin/pull/14721) “Android: Set refresh rate to match the game” · open 8 Dec 2026 · matches "Android"
- [#14561](https://github.com/dolphin-emu/dolphin/pull/14561) “Android: Improve NAND import progress dialog” · open 8 Dec 2026 · matches "Android"
- [#15100](https://github.com/dolphin-emu/dolphin/pull/15100) “Nextgen/android ci baseline” · closed 7 Dec 2026 · matches "Android"
- [#15062](https://github.com/dolphin-emu/dolphin/pull/15062) “Replace mbedTLS with wolfSSL” · open 5 Dec 2026 · matches "Android"
- [#15078](https://github.com/dolphin-emu/dolphin/pull/15078) “DSP: ARAM cleanups.” · open 2 Dec 2026 · matches memory
- [#15069](https://github.com/dolphin-emu/dolphin/pull/15069) “InputCommon/GCAdapter: Majorly overhauled to separate libUSB and Android code.” · open 27 Nov 2026 · matches "Android"
- [#15030](https://github.com/dolphin-emu/dolphin/pull/15030) “Externals: Update liblzma to 5.8.4 and make it use FetchContent” · open 27 Nov 2026 · matches "Android"
- [#14671](https://github.com/dolphin-emu/dolphin/pull/14671) “Android: Add RetroAchievements host override receiver” · open 23 Nov 2026 · matches "Android"
- [#14935](https://github.com/dolphin-emu/dolphin/pull/14935) “USBGecko: Reduce idle CPU usage” · closed 20 Nov 2026 · matches heat
- [#15035](https://github.com/dolphin-emu/dolphin/pull/15035) “Externals: Update zlib-ng to 2.3.3 and use FetchContent” · open 18 Nov 2026 · matches "Android"
- [#14605](https://github.com/dolphin-emu/dolphin/pull/14605) “Android: GBA systems added” · open 18 Nov 2026 · matches "Android"

## Code the research quotes

The latest commit that touched each file on its branch.

- [`Data/Sys/GameSettings/GN7.ini` on master](https://github.com/dolphin-emu/dolphin/blob/master/Data/Sys/GameSettings/GN7.ini): 14 Apr 2026 “GameSettings: EFBAccessEnable for "NFL Street 2" to fix broken custom character portraits.” · quoted in research/adreno-830/notes/emulator-ecosystem.md
- [`Source/Android/app/build.gradle.kts` on master](https://github.com/dolphin-emu/dolphin/blob/master/Source/Android/app/build.gradle.kts): 5 Oct 2026 “Merge pull request #14889 from tom-pratt/local-network-permission” · quoted in research/adreno-830/notes/platform-vendor-features.md, research/adreno-830/notes/verification/platform-vendor-features.verify.md
- [`Source/Android/app/src/main/AndroidManifest.xml` on master](https://github.com/dolphin-emu/dolphin/blob/master/Source/Android/app/src/main/AndroidManifest.xml): 26 Sep 2026 “Request ACCESS\_LOCAL\_NETWORK permission on android 17 and up” · quoted in research/adreno-830/notes/platform-vendor-features.md, research/adreno-830/notes/verification/platform-vendor-features.verify.md
- [`Source/Android/app/src/main/java/org/dolphinemu/dolphinemu/features/settings/ui/SettingsFragmentPresenter.kt` on master](https://github.com/dolphin-emu/dolphin/blob/master/Source/Android/app/src/main/java/org/dolphinemu/dolphinemu/features/settings/ui/SettingsFragmentPresenter.kt): 1 Nov 2026 “Merge pull request #14596 from CySlaytor/master” · quoted in research/adreno-830/notes/emulator-ecosystem.md
- [`Source/Android/app/src/main/java/org/dolphinemu/dolphinemu/utils/GpuDriverHelper.kt` on master](https://github.com/dolphin-emu/dolphin/blob/master/Source/Android/app/src/main/java/org/dolphinemu/dolphinemu/utils/GpuDriverHelper.kt): 27 Nov 2026 “Android: Allow custom drivers regardless of GPU vendor” · quoted in research/adreno-830/notes/custom-drivers.md
- [`Source/Android/app/src/main/res/menu/menu_game_grid.xml` on master](https://github.com/dolphin-emu/dolphin/blob/master/Source/Android/app/src/main/res/menu/menu_game_grid.xml): 19 May 2026 “Add compose dependencies for Android and empty NetplaySetupActivity” · quoted in research/adreno-830/notes/emulator-ecosystem.md
- [`Source/Android/app/src/main/res/values/strings.xml` on master](https://github.com/dolphin-emu/dolphin/blob/master/Source/Android/app/src/main/res/values/strings.xml): 1 Nov 2026 “Merge pull request #14596 from CySlaytor/master” · quoted in research/adreno-830/notes/emulator-ecosystem.md
- [`Source/Core/Core/Config/GraphicsSettings.cpp` on master](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/Core/Config/GraphicsSettings.cpp): 3 Oct 2026 “VideoCommon: Option for byte to memset in RAM when \`EFBToTextureEnable = True\`” · quoted in research/adreno-830/notes/emulator-ecosystem.md
- [`Source/Core/VideoBackends/Vulkan/CommandBufferManager.cpp` on master](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoBackends/Vulkan/CommandBufferManager.cpp): 25 Jan 2026 “Remove unused imports” · quoted in research/adreno-830/notes/verification/platform-vendor-features.verify.md
- [`Source/Core/VideoBackends/Vulkan/VKSwapChain.cpp` on master](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoBackends/Vulkan/VKSwapChain.cpp): 25 Jan 2026 “Remove unused imports” · quoted in research/adreno-830/notes/platform-vendor-features.md, research/adreno-830/notes/verification/platform-vendor-features.verify.md
- [`Source/Core/VideoBackends/Vulkan/VulkanContext.cpp` on master](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoBackends/Vulkan/VulkanContext.cpp): 30 Sep 2026 “Vulkan: Fetch driverVersion” · quoted in research/adreno-830/notes/emulator-ecosystem.md
- [`Source/Core/VideoBackends/Vulkan/VulkanLoader.cpp` on master](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoBackends/Vulkan/VulkanLoader.cpp): 27 Nov 2026 “Android: Allow custom drivers regardless of GPU vendor” · quoted in research/adreno-830/notes/emulator-ecosystem.md
- [`Source/Core/VideoCommon/DriverDetails.cpp` on master](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoCommon/DriverDetails.cpp): 4 Oct 2026 “VideoCommon: Work around Adreno TEV zero input miscompilation” · quoted in research/adreno-830/notes/emulator-ecosystem.md
- [`Source/Core/VideoCommon/DriverDetails.h` on master](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoCommon/DriverDetails.h): 4 Oct 2026 “VideoCommon: Work around Adreno TEV zero input miscompilation” · quoted in research/adreno-830/notes/emulator-ecosystem.md
- [`Source/Core/VideoCommon/VideoBackendBase.cpp` on master](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoCommon/VideoBackendBase.cpp): 31 Aug 2026 “VideoCommon: Prefer Vulkan over OpenGL on Linux” · quoted in research/adreno-830/notes/emulator-ecosystem.md
- [`Source/Core/VideoCommon/VideoConfig.cpp` on master](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoCommon/VideoConfig.cpp): 30 Oct 2026 “Merge pull request #14866 from SuperSamus/efb-to-texture-clear-byte” · quoted in research/adreno-830/notes/emulator-ecosystem.md
- [`Source/Core/VideoCommon/VideoConfig.h` on master](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/VideoCommon/VideoConfig.h): 3 Oct 2026 “VideoCommon: Option for byte to memset in RAM when \`EFBToTextureEnable = True\`” · quoted in research/adreno-830/notes/emulator-ecosystem.md
