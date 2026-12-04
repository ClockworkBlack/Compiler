# AdrenoToolsDrivers (Qualcomm driver packages)

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/K11MCH1/AdrenoToolsDrivers · checked weekly · followed because in the registry

**Why it matters:** A newer Qualcomm driver package for the Adreno 830 is an A/B arm for Banana Native and GameNative. STATE: a firmware update also changes the system driver.

**What the research learned:**
- The owner's phone runs Qualcomm driver 512.800.39 (0x80320027, April 2025); the AYN Odin 3 figures came from 512.800.72 (FPS 03).

## Releases

- [**v840**](https://github.com/K11MCH1/AdrenoToolsDrivers/releases/tag/v840) “Qualcomm Driver v840” · 14 Jan 2026 · 1 file
  - Qualcomm drivers v840 extracted from Meta Ray-Ban Glasses. NOTES · For a7xx. Maybe a6xx. --- Use at your own discretion. Thanks: Hugo StevenMX
- [**v837**](https://github.com/K11MCH1/AdrenoToolsDrivers/releases/tag/v837) “Qualcomm Driver v837” · 14 Jan 2026 · 1 file
  - Qualcomm drivers v837 extracted from Quest 3. Vulkan Version: 1.3.295 NOTES · For a7xx. Maybe a6xx. --- Use at your own discretion. Thanks: Hugo StevenMX
- [**v26.0.0-rc08**](https://github.com/K11MCH1/AdrenoToolsDrivers/releases/tag/v26.0.0-rc08) “v26.0.0 - Revision 8 + super beta 8xx support” · 8 Jan 2026 · 4 files
  - UPDATE 2: Added working a8xx Turnip. Please read the notes below. - Thanks whbexium UPDATE: Fixed an issue with the drivers not loading properly. Based on latest mesa main source v26.0.0-devel. v26.0.0 R8 Vulkan 1.4.335 Base commit: e9a83d530cce NOTES The a8xx support included is very beta and …
- [**v26.0.0-rc07**](https://github.com/K11MCH1/AdrenoToolsDrivers/releases/tag/v26.0.0-rc07) “v26.0.0 - Revision 7” · 26 Dec 2025 · 3 files
  - Based on latest mesa main source v26.0.0-devel. v26.0.0 R7 Vulkan 1.4.335 Base commit: 68fb3a601c63 This still uses Old autotuner. If you need new Autotuner, use v25.3.0 here. Notes · a710 and 720 can use regular or Gmem. When using regular driver on Winlator, do uncheck sysmem and check gmem from …
- [**v26.0.0-rc06**](https://github.com/K11MCH1/AdrenoToolsDrivers/releases/tag/v26.0.0-rc06) “v26.0.0 - Revision 6” · 10 Dec 2025 · 3 files
  - Based on latest mesa main source v26.0.0-devel. v26.0.0 R6 Vulkan 1.4.335 Base commit: 3b4d2c41f0 This still uses Old autotuner. If you need new Autotuner, use v25.3.0 here. Notes · a710 and 720 can use regular or Gmem. When using regular driver on Winlator, do uncheck sysmem and check gmem from …
- [**v26.0.0-rc05**](https://github.com/K11MCH1/AdrenoToolsDrivers/releases/tag/v26.0.0-rc05) “v26.0.0 - Revision 5” · 29 Nov 2025 · 3 files
  - Based on latest mesa main source v26.0.0-devel. v26.0.0 R5 Vulkan 1.4.330 Base commit: b87b83d15e This still uses Old autotuner. If you need new Autotuner, use v25.3.0 here. Notes · a710 and 720 can use regular or Gmem. When using regular driver on Winlator, do uncheck sysmem and check gmem from …
- [**v26.0.0-rc04**](https://github.com/K11MCH1/AdrenoToolsDrivers/releases/tag/v26.0.0-rc04) “v26.0.0 - Revision 4” · 22 Nov 2025 · 3 files
  - Based on latest mesa main source v26.0.0-devel. v26.0.0 R4 Vulkan 1.4.330 Base commit: bcedc88f21 This still uses Old autotuner. If you need new Autotuner, use v25.3.0 here. Notes · a710 and 720 can use regular or Gmem. When using regular driver on Winlator, do uncheck sysmem and check gmem from …
- [**v26.0.0-rc.03**](https://github.com/K11MCH1/AdrenoToolsDrivers/releases/tag/v26.0.0-rc.03) “v26.0.0 - Revision 3 + v25.3.0 with NEW Autotuner” · 12 Nov 2025 · 6 files
  - Based on latest mesa main source v26.0.0-devel. v26.0.0 R3 Vulkan 1.4.330 Base commit: 13148afd0 v25.3.0 Vulkan 14.328 Base commit: 13148afd0 Repo: PixelyIon/mesa/-/tree/tu-newat · Compatible with Winlator Bionic through Adrenotools settings and "Wrapper" graphics driver. · Compatible with …
- [**v26.0.0-rc.02**](https://github.com/K11MCH1/AdrenoToolsDrivers/releases/tag/v26.0.0-rc.02) “v26.0.0 - Revision 2” · 29 Oct 2025 · 3 files
  - Based on latest mesa main source v26.0.0-devel. Vulkan 1.4.330 Base commit: aa865300 · Compatible with Winlator Bionic through Adrenotools settings and "Wrapper" graphics driver. · Compatible with Micewine. --- Notes · Regular driver uses Autotuner. · a710 and 720 can use regular or Gmem. When …
- [**v849**](https://github.com/K11MCH1/AdrenoToolsDrivers/releases/tag/v849) “Qualcomm Driver v849” · 26 Oct 2025 · 1 file
  - Qualcomm drivers v849 extracted from iQoo 15. NOTES · Works fine for Winlator & Gamehub. · Other emulators may have issues. --- Use at your own discretion. Thanks: StevenMX for fix Pissblaster Godpow Telegram Adreno group

## Code the research quotes

The latest commit that touched each file on its branch.

- [`docs/dolphin.md` on main](https://github.com/K11MCH1/AdrenoToolsDrivers/blob/main/docs/dolphin.md): 10 Dec 2023 “Organize images” · quoted in research/adreno-830/notes/custom-drivers.md
- [`docs/winlator.md` on main](https://github.com/K11MCH1/AdrenoToolsDrivers/blob/main/docs/winlator.md): 25 Mar 2025 “Update winlator.md” · quoted in research/adreno-830/notes/custom-drivers.md
