# FPS research 08: claims ledger

> *Corrected 3 Dec 2026:* 2 statements below were overturned by later work; each is marked where it stands.

> Compiled on 2 December 2026 for the Galaxy Z Fold 7 (SM-F966U1). This is the audit trail behind reports 01–07: every claim a researcher marked as decisive, as it stands after an independent fact-check that re-opened its source and tried to refute it. Labels: **[F7]** measured on a Fold 7 · **[8E]** measured on another Snapdragon 8 Elite / Adreno 830 device · **[other]** measured on other hardware · **[doc]** read in source, release notes or official documentation · **[vendor]** vendor statement · **[report]** user report · **[inferred]** reasoning from sourced facts · **[lead]** unverified.

## How to read it

- **confirmed**: the source says it as stated.
- **corrected**: true with a correction; the text shown is the corrected statement.
- **refuted**: the source says otherwise, or a better source contradicts it; the claim is struck through and is not used in the reports.
- **not confirmed**: the source could not be opened or does not contain the claim; the reports use it only as a lead.
- **not fact-checked**: no independent check was run on it.

Long statements are cut short here and end in […]; the fact-check file linked under each heading has the full corrected text, what the source actually says, and the date.

The owner's own logs of 1 December 2026 came in after these checks. Where they settle a point (the phone runs Android 16 with driver `0x80320027`, not One UI 9 / Android 17), the reports follow the logs, not the claim here.

Only the decisive claims were fact-checked (at most 12 per angle). The notes hold 752 claims in all; the ones not listed here keep the grade their researcher gave them and were not independently re-checked.

## Summary

| Track | Angle | Claims in notes | Decisive | Checked | Confirmed | Corrected | Refuted | Not confirmed |
|---|---|---|---|---|---|---|---|---|
| Ocarina of Time in Banana Native | [Banana Native and sibling runners: state, releases and settings](notes/ocarina-banana-state.md) | 57 | 12 | 12 | 4 | 8 | 0 | 0 |
| Ocarina of Time in Banana Native | [Measured frame rates of the remake on Snapdragon 8 Elite and neighbouring chips](notes/ocarina-measurements.md) | 59 | 12 | 12 | 9 | 3 | 0 | 0 |
| Ocarina of Time in Banana Native | [Adreno 830 drivers on the Fold 7 and the mesh-shader problem](notes/ocarina-adreno830-driver-mesh.md) | 47 | 12 | 12 | 7 | 4 | 1 | 0 |
| GTA V in GameNative | [GameNative: current state and performance-relevant settings](notes/gtav-gamenative-state.md) | 37 | 12 | 12 | 7 | 5 | 0 | 0 |
| GTA V in GameNative | [Measured GTA V frame rates under translation layers](notes/gtav-measurements.md) | 44 | 12 | 12 | 5 | 7 | 0 | 0 |
| GTA V in GameNative | [GTA V settings, files and launch options](notes/gtav-settings.md) | 53 | 12 | 12 | 5 | 7 | 0 | 0 |
| GTA V in GameNative | [FEX, Proton, DXVK / VKD3D-Proton and Turnip settings](notes/gtav-translation-stack.md) | 36 | 12 | 12 | 5 | 7 | 0 | 0 |
| Gap-fill round | [GTA V Enhanced on Snapdragon 8 Elite Android phones](notes/gap-gtav-enhanced.md) | 35 | 12 | 12 | 4 | 8 | 0 | 0 |
| The Fold 7 itself | [Galaxy Z Fold 7 sustained performance](notes/device-fold7-thermal-envelope.md) | 42 | 12 | 12 | 5 | 7 | 0 | 0 |
| The Fold 7 itself | [One UI 9 and Android 17 software switches](notes/device-samsung-software-levers.md) | 48 | 12 | 12 | 8 | 4 | 0 | 0 |
| The Fold 7 itself | [Coolers, charging and passive measures](notes/device-cooling-charging.md) | 48 | 12 | 12 | 4 | 7 | 0 | 1 |
| Gap-fill round | [The Fold 7's sustained power budget in watts](notes/gap-power-budget.md) | 48 | 12 | 12 | 4 | 8 | 0 | 0 |
| Cross-cutting | [Frame generation and upscaling](notes/cross-framegen-upscaling.md) | 51 | 12 | 12 | 6 | 6 | 0 | 0 |
| Cross-cutting | [Memory and process stability](notes/cross-memory-stability.md) | 42 | 12 | 12 | 10 | 2 | 0 | 0 |
| Cross-cutting | [Frame pacing and measurement](notes/cross-pacing-measurement.md) | 63 | 12 | 12 | 4 | 8 | 0 | 0 |
| Cross-cutting | [Android 17 / One UI 9 platform](notes/cross-android17-platform.md) | 42 | 12 | 12 | 10 | 2 | 0 | 0 |
| **Total** | | **752** | **192** | **192** | **97** | **93** | **1** | **1** |


## Ocarina of Time in Banana Native

### Banana Native and sibling runners: state, releases and settings

Notes: [notes/ocarina-banana-state.md](notes/ocarina-banana-state.md) · fact-check, with the full corrected statements and 15 further findings: [notes/verification/ocarina-banana-state.verify.md](notes/verification/ocarina-banana-state.verify.md). 57 claims in the notes, 12 marked decisive.

- **`banana-state-04`** · corrected · [doc] — As of 2 Dec 2026 Banana Native has no release newer than 28 Nov 2026. The newest tags are v0.3.54 (Stable, 28 Nov 14:10 UTC; its notes say it 'has no other changes' besides the hand-over notice) and v0.3.55-preview (28 Nov 13:47 UTC). […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.54> (2026-11-28 (read 2026-12-02))
- **`banana-state-13`** · corrected · [other] — PR #700 (opened 27 Nov, merged into `android` 30 Nov 2026, in no release): on an AYN Odin 2 (Snapdragon 8 Gen 2 / Adreno 740, 12 GB with 11 GiB MemTotal, Android 13, Turnip Mesa 27.0.0-devel […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/700> (2026-11-27 (merged 2026-11-30))
- **`banana-state-14`** · corrected · [8E] — 'Keep cave walls (Qualcomm)' (off by default since 13 Nov 2026) is expensive on Adreno 830 in the released builds, which close the depth pass at every occlusion report. AYN Odin 3 Portal (Adreno 830, 16 GB, Android 15, Qualcomm 0x80320048), v0.3.51-based build, game 2.0, Performance preset, standing still, one reading per spot (23 Nov […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/629> (2026-11-23/24 (merged 2026-11-30))
- **`banana-state-15`** · confirmed · [8E] — Same-SoC outdoor baseline in Banana Native with Keep cave walls off, on an AYN Odin 3 Portal (Snapdragon 8 Elite / Adreno 830, 16 GB, Android 15, system driver 0x80320048), v0.3.51-based builds, Performance preset, single standing readings of 23 Nov 2026 […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/629> ; <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/776> (2026-11-23 and 2026-12-01)
- **`banana-state-16`** · corrected · [8E] — On an AYN Odin 3 (Snapdragon 8 Elite / Adreno 830, 24 GB, Android 15, Qualcomm system driver), stock v0.3.51 at launcher defaults (Performance 1280x720 window / 960x540 scene, Full vegetation off, 60 cap, warm shader cache, n = 3 runs, 26 Nov 2026), the Kokiri Forest standing spot S1 ran GPU busy p50 30.0 ms, frame time p50 33.47 ms and […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/dm/games/0400486024DEC000/README.md> (2026-11-26)
- **`banana-state-20`** · confirmed · [8E] — On an AYN Odin 3 (Adreno 830, Qualcomm system driver) at the Kokiri standing spot under a 30 cap, n = 4 per arm (26 Nov 2026): with launcher settings equalised (Performance), v0.3.0 ran 26.5 ms GPU busy p50 against 31.9 ms on v0.3.51 (frame p50 33.302 against 34.148 ms), while v0.3.0 skipped 49 mesh-shader draw groups that v0.3.51 draws. […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/dm/games/0400486024DEC000/README.md> (2026-11-26)
- **`banana-state-21`** · confirmed · [other] — Draw distance is the largest of the four distance levers by draw count, measured on an Adreno 840 phone with Qualcomm's driver on 16 Nov 2026 (not on an Adreno 830). Standing, 20 s windows: Castle market Auto 3,018 draws / GPU 33.4 ms; distance 50 gives 1,885 / 24.7 ms; 25 gives 1,386 / 19.7 ms […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/dm/games/0400486024DEC000/README.md> (2026-11-16)
- **`banana-state-25`** · confirmed · [8E] — In DroidPlay Core 0.8.14 (25 Nov 2026), a sibling project that builds a per-game Android app on a Windows or Linux PC, the release notes say of the Switch 2 Ocarina: 'on a warm Galaxy S25 Edge' (Adreno 830) Render scale '50 % held 29.5-29.9 fps in Kokiri where 100 % ran 18.4-25.2' (50 % is the 854x480 scene, 100 % the 1440x810 scene). […]  
  *Source:* <https://github.com/enjoyerofslop/droidplay-core/releases/tag/v0.8.14> (2026-11-25)
- **`banana-state-26`** · corrected · [doc] — Banana Native's Frame rate cap list for Ocarina is 60 / 45 / 40 / 30 / 20 fps per the wiki (the game note's own sentence lists 60 / 45 / 40 / 30); most other games get Default, The game's own, 60, 30, 20, 15 fps. […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/frame-rate.md> ; <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/advanced_settings.tsv> (2026-11-10 to 2026-12-02)
- **`banana-state-30`** · corrected · [8E] — A player's Galaxy S25 log of 14 Nov 2026, the nearest Samsung analog in Banana Native's tracker (samsung SM-S931B, Android 16, Adreno 830, MemTotal 11,113 MiB, Qualcomm system driver build f61dec9117, Vulkan 1.3.284, Banana Native 0.3.22 […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/264> (2026-11-14)
- **`banana-state-33`** · corrected · [8E] — On an AYN Odin 3 (Adreno 830), Turnip v27.0.0-R3 (Mesa 27.0.0-devel c5ef4bdfab, 26 Nov 2026) advertises VK_EXT_mesh_shader and Banana Native takes the native mesh path, yet it 'is still about 20% behind Qualcomm's system driver at Kokiri S1 under the same settings (46 ms GPU busy / 20.5 fps vs ~38 ms / ~24.5 fps)'. […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/android/README.md> (2026-11-26 (Castle Town 2026-11-23))
- **`banana-state-44`** · corrected · [8E] — Swap2-Native (a Banana Native fork; latest 0.2.0.2-beta, 25 Nov 2026) on its developer's POCO F7 Ultra (Snapdragon 8 Elite / Adreno 830), from its README and release notes with no method given: 'about 30 fps in Kokiri Forest (the 30 fps cap); 17-18 fps in its heaviest views' on Qualcomm 891.14, a driver the app offers […]  
  *Source:* <https://github.com/mamcjr/Swap2-Native/releases/tag/v0.2.0-beta> ; <https://github.com/mamcjr/Swap2-Native> (2026-11-17 to 2026-11-25)

### Measured frame rates of the remake on Snapdragon 8 Elite and neighbouring chips

Notes: [notes/ocarina-measurements.md](notes/ocarina-measurements.md) · fact-check, with the full corrected statements and 13 further findings: [notes/verification/ocarina-measurements.verify.md](notes/verification/ocarina-measurements.verify.md). 59 claims in the notes, 12 marked decisive.

- **`ocarina-measurements-01`** · confirmed · [doc] — As of 2 December 2026 no frame-rate, GPU-time or temperature measurement of the Switch 2 Ocarina remake on a Galaxy Z Fold 7 was found. In Banana Native's tracker the searches 'Fold' and 'F966' name only Galaxy Z Fold 5 and Fold 8 devices (the other hits are fuzzy matches; the top 'F966' hit, issue 285, is a Galaxy S24 Ultra). […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues?state=all&q=Fold> ; <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/wiki/Device-Reports.md> ; <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/wiki/Tested-Devices.md> (read 2026-12-02)
- **`ocarina-measurements-05`** · confirmed · [other] — In DroidPlay Core (pull request 421, branch on main of 17 Nov 2026, merged 18 Nov 2026) a warm Galaxy Z Fold 8 (Adreno 840) held 30 fps at no render scale on the Kokiri bench route, two interleaved rounds: 100 % (1440x810) 21.0 and 19.3 fps; 85 % 20.8 and 20.9; 75 % 20.6 and 21.2; 65 % (960x540) 20.6 and 20.9 […]  
  *Source:* <https://github.com/enjoyerofslop/droidplay-core/pull/421> (2026-11-12 to 2026-11-18)
- **`ocarina-measurements-07`** · confirmed · [8E] — DroidPlay Core 0.8.14 release notes (25 Nov 2026): 'on a warm Galaxy S25 Edge, 50 % held 29.5–29.9 fps in Kokiri where 100 % ran 18.4–25.2'. The setting is the launcher's 'Render scale', default 100 %. Run count, driver, RAM, temperature and run length are not stated. […]  
  *Source:* <https://github.com/enjoyerofslop/droidplay-core/releases/tag/v0.8.14> (2026-11-25)
- **`ocarina-measurements-11`** · confirmed · [8E] — A Banana Native collaborator's explanation for slower post-0.3.0 builds (issue 636, 27 Nov 2026; merged into the project's game note on 30 Nov), measured on an AYN Odin 3 (Snapdragon 8 Elite, Adreno 830, Qualcomm's own driver) standing in Kokiri Forest with 8 alternating runs (4 per build) […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/636> ; <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/dm/games/0400486024DEC000/README.md> (2026-11-27 (comment); 2026-11-26 (game note))
- **`ocarina-measurements-13`** · confirmed · [8E] — Standing-still frame rates on an AYN Odin 3 (Adreno 830, Qualcomm driver 0x80320048, Android 15) in Banana Native 0.3.51, game 2.0, Performance preset, 23 Nov 2026, with 'Keep cave walls' off (geometry lost), read with the stats command […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/dm/games/0400486024DEC000/README.md> (2026-11-23)
- **`ocarina-measurements-15`** · confirmed · [8E] — Distance levers at one Kokiri standing spot (S1) on an AYN Odin 3 (Adreno 830), system driver, stock Banana Native v0.3.51, Performance, Full vegetation off, 60 cap, GPU at 1050 MHz, n = 3 per arm, 26 Nov 2026: stock GPU busy 30.0 ms. DM_OOT_FOLIAGE_DISTANCE=25 alone cut 3.8 ms (to 26.2 ms, lower in 9 of 9 pairs). […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/dm/games/0400486024DEC000/README.md> ; <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/636> (2026-11-26 (measurement); 2026-11-24 (switch values in the reporter's log digest))
- **`ocarina-measurements-23`** · confirmed · [8E] — POCO F7 Ultra (Snapdragon 8 Elite, Adreno 830, 16 GB), Swap2-Native, custom-loaded Qualcomm driver 891.14, Hyrule Field with the grass drawn, 30 cap, 22 Nov 2026, two runs each: 25.1-25.3 fps (GPU p50 34.7-34.9 ms, frame p50 39.0-39.3 ms) with DM_VK_CHUNK 200, which became the default, and 22.4-22.6 fps (36.9-37.0 ms) at 600. […]  
  *Source:* <https://github.com/mamcjr/Swap2-Native/blob/main/dm/games/0400486024DEC000/README.md> ; <https://github.com/mamcjr/Swap2-Native/releases> (2026-11-22 (note); 2026-11-24 (release 0.2.0-beta))
- **`ocarina-measurements-31`** · corrected · [8E] — Swap2-Native thermal A/B on a POCO F7 Ultra (Adreno 830, custom Qualcomm 891.11, early build of 8 Nov 2026), each run from a cold state (CPU zones at or below 40 °C, battery at or below 30 °C), 1 minute of title then 6 minutes in Link's house with the camera still. […]  
  *Source:* <https://github.com/mamcjr/Swap2-Native/blob/main/dm/games/0400486024DEC000/README.md> (2026-11-08)
- **`ocarina-measurements-45`** · confirmed · [other] — On Banana Native's test phone (the section names no device; the project's test phone is a Snapdragon 8 Elite Gen 5, Adreno 840, 16 GB), system driver, 16 Nov 2026, walking Hyrule Field with the levers changed every 38 s: 'The phone reached thermal status 3 within 5 minutes in every run, even after cooling to 40 degrees C first'. […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/dm/games/0400486024DEC000/README.md> (2026-11-16)
- **`ocarina-measurements-50`** · confirmed · [other] — On a real Switch 2 the remake targets 60 fps and, per Digital Foundry's tech review as relayed by GamesRadar and Twisted Voxel on 4 Nov 2026 (the video itself was not opened), holds it docked and handheld ('very stable' outside of 'very tiny loading hiccups'). […]  
  *Source:* <https://www.gamesradar.com/games/the-legend-of-zelda/zelda-ocarina-of-time-was-an-unstable-20fps-on-n64-but-the-remake-is-a-rock-solid-60fps-on-switch-2/> ; <https://twistedvoxel.com/ocarina-of-time-remake-performance-switch-2/> (2026-11-04)
- **`ocarina-measurements-53`** · corrected · [inferred] — In the logs read, the GPU is the larger per-frame cost in normal play: Galaxy Z Fold 8, Banana Native 0.2.5, GPU busy p50 36.5 ms against 16.8 ms of replay recording (16.0 ms CPU) at 3,222 draws, with a second host thread at 15.8 ms […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/58> ; <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/264> ; <https://github.com/enjoyerofslop/droidplay-core/issues/195> ; <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/53> (2026-11-09 to 2026-11-14)
- **`ocarina-measurements-54`** · corrected · [doc] — No run of 20 minutes or more with temperature or clock data on any Snapdragon 8 Elite (Adreno 830) device was found for the remake. The longest with thermal or clock data are 7 minutes (POCO F7 Ultra, indoors, Swap2-Native), 5.5 minutes (a 12 GB POCO, Banana 0.3.0, CPU capped near 1.5 GHz) and 192 s (Galaxy S25) […]  
  *Source:* <https://github.com/mamcjr/Swap2-Native/blob/main/dm/games/0400486024DEC000/README.md> ; <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/53> ; <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/dm/games/0400486024DEC000/README.md> (read 2026-12-02)

### Adreno 830 drivers on the Fold 7 and the mesh-shader problem

Notes: [notes/ocarina-adreno830-driver-mesh.md](notes/ocarina-adreno830-driver-mesh.md) · fact-check, with the full corrected statements and 15 further findings: [notes/verification/ocarina-adreno830-driver-mesh.verify.md](notes/verification/ocarina-adreno830-driver-mesh.verify.md). 47 claims in the notes, 12 marked decisive.

- **`adreno830-driver-mesh-01`** · confirmed · [F7] — A Galaxy Z Fold7 (SM-F966U, not the SM-F966U1 named in the question; firmware F966USQUDCZJB, Android 17, SDK 37; 11,102 MB reported, so the 12 GB version) reported on 15 Nov 2026 the stock Qualcomm driver 'Driver Build: 0603ba43d2, Id52d3f334b, 1782110333', 'Date: 06/22/26', 'Compiler Version […]  
  *Source:* <https://fauxvkdb.canonspike.com/report/2484> ; <https://fauxvkdb.canonspike.com/device/samsung-sm-f966u> (2026-11-15)
- **`adreno830-driver-mesh-03`** · confirmed · [F7] — The Fold 7 report records the driver version itself: driver_version 2150760512 = 0x80320040, which is 512.800.64 in Qualcomm's 10/10/12-bit packing, with Vulkan 1.3.284, conformance 1.3.8.0 and driver ID 8 (raw JSON of FauxVkDB report 2484, SM-F966U, firmware F966USQUDCZJB, Android 17, 15 Nov 2026). […]  
  *Source:* <https://fauxvkdb.canonspike.com/report/2484> ; <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/183> (2026-11-15)
- **`adreno830-driver-mesh-04`** · confirmed · [8E] — The Fold 7's own FauxVkDB report (2484, SM-F966U, 15 Nov 2026) lists 171 extensions and none of VK_EXT_mesh_shader, VK_EXT_map_memory_placed, VK_QCOM_queue_perf_hint or VK_EXT_graphics_pipeline_library (measured on a Fold 7). […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/183> ; <https://fauxvkdb.canonspike.com/gpu/5143-44050001/d2a62324160c6858> (2026-11 (app 0.3.13) ; 2026-11-29)
- **`adreno830-driver-mesh-06`** · confirmed · [8E] — FauxVkDB lists ten stock driver builds for Adreno 830 devices, built 2 May 2025 to 22 Jun 2026, and all ten report Vulkan 1.3.284. The newest by build date is Samsung's 22 Jun 2026 build (11 reports: Fold7, S25, three S25 Ultra variants); S25 Ultra reports of 28 Nov 2026 (SM-S938U1, US unlocked) and 29 Nov 2026 (SM-S938B) still carry it. […]  
  *Source:* <https://fauxvkdb.canonspike.com/gpu/5143-44050001> (2026-11-29)
- **`adreno830-driver-mesh-15`** · corrected · [8E] — On an AYN Odin 3 (Adreno 830, Android 15, 24 GB handheld console, GPU at 1050 MHz, measured 26 Nov 2026 by a contributor), Turnip v27.0.0-R3 was about 20 % behind Qualcomm's system driver at the Kokiri Forest standing spot S1 'under the same settings': 46 ms GPU busy and 20.5 fps against about 38 ms (37-39) and about 24.5 fps (24-25). […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/android/README.md> (2026-11-26)
- **`adreno830-driver-mesh-19`** · confirmed · [8E] — Hyrule Field with the grass drawn, by foliage level (fps, GPU p50), POCO F7 Ultra (Adreno 830), Swap2-Native, 22 Nov 2026, level changed live every 32 s with 6 s left out after each change: custom-loaded Qualcomm 891.14 High 25.6 / 34.7 ms, Medium 26.1 / 33.8, Low 27.7 / 31.7, None 28.0 / 31.7 […]  
  *Source:* <https://github.com/mamcjr/Swap2-Native/blob/main/dm/games/0400486024DEC000/README.md> (2026-11-22)
- **`adreno830-driver-mesh-21`** · corrected · [8E] — Where the GPU time goes on Qualcomm 891.14 in Hyrule Field with the grass drawn (POCO F7 Ultra, Swap2-Native, 22 Nov 2026, profile frame 3271): 35.6 ms = 20.5 ms in 195 draw passes + 8.0 ms mesh fallback (6.4 ms of it compute) + 6.5 ms of the game's own compute; frame 39.7 ms p50 against about 35 ms of GPU. […]  
  *Source:* <https://github.com/mamcjr/Swap2-Native/blob/main/dm/games/0400486024DEC000/README.md> (2026-11-21)
- **`adreno830-driver-mesh-24`** · refuted · [inferred] — ~~A free hardware mesh path could save at most about a tenth of Hyrule Field's GPU time (about 3.5 ms of 35 ms), and less in practice. Mesh shading alone cannot lift outdoor scenes above 30 fps on this chip.~~ See the end of this ledger.  
  *Source:* <https://github.com/mamcjr/Swap2-Native/blob/main/dm/games/0400486024DEC000/README.md> (2026-11-21)
- **`adreno830-driver-mesh-25`** · corrected · [other] — On the Adreno 840 (Banana Native's test phone, Qualcomm 842.44 = 0x8034a02c, which reports VK_EXT_mesh_shader), Banana Native draws mesh through compute by default since 12 Nov 2026 (DM_VK_MESH=0 on driver ID 8; audit of 15 Nov 2026). […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/dm/games/0400486024DEC000/README.md> ; <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/android/README.md> (2026-11-12 ; 2026-11-15)
- **`adreno830-driver-mesh-35`** · confirmed · [doc] — The Android 17 linker-bypass crash (SIGILL, ILL_ILLOPC, at libdl.so+0x1058, run from a library constructor) was reported by Google's Android App Compat Team for 'Upcoming Android 17 builds' on 'Pixel devices', in an e-mail posted in libadrenotools issue 26 on 9 Nov 2026: 'Note […]  
  *Source:* <https://github.com/bylaws/libadrenotools/issues/26> ; <https://github.com/utkarshdalal/GameNative/pull/2520> (2026-11-09)
- **`adreno830-driver-mesh-39`** · confirmed · [8E] — A picked custom Qualcomm driver can be silently replaced by the system driver. On a Galaxy S25 (SM-S931W, Android 17, Banana Native 0.3.13, log of 12 Nov 2026) the launcher line said 'GPU driver […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/183> ; <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/rendering.md> (2026-11-11)
- **`adreno830-driver-mesh-41`** · corrected · [doc] — No controlled comparison of Qualcomm 891.14 or 891.17 against a phone's own 512.800.x driver for Ocarina on an Adreno 830 was found. The nearest data are two separate AYN Odin 3 measurements in Kokiri Forest at a 960x540 scene […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/dm/games/0400486024DEC000/README.md> ; <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/rendering.md> (2026-11-23)


## GTA V in GameNative

### GameNative: current state and performance-relevant settings

Notes: [notes/gtav-gamenative-state.md](notes/gtav-gamenative-state.md) · fact-check, with the full corrected statements and 14 further findings: [notes/verification/gtav-gamenative-state.verify.md](notes/verification/gtav-gamenative-state.verify.md). 37 claims in the notes, 12 marked decisive.

- **`gamenative-state-01`** · confirmed · [doc] — As of 2 Dec 2026 the newest GameNative release is v1.4.1 (release feed timestamp 2026-11-25T14:36:25Z; 10 feed entries, none later; gamenative.app also shows v1.4.1). PR #2520 (the Android 17 SIGILL fix) was merged to master on 27 Nov 2026 (commit 7a79381) and is in no tagged release […] *Corrected 3 Dec 2026 ([GameNative 01](../gamenative/01-builds-and-versions.md), sections 1 and 3):* later on 2 Dec v1.4.2-prerelease was tagged, and #2520 is in it; v1.4.1 is still the newest stable release.  
  *Source:* <https://github.com/utkarshdalal/GameNative/releases.atom> (2026-11-25)
- **`gamenative-state-06`** · confirmed · [doc] — GameNative source, identical at tag v1.4.1 and on master (read 2 Dec 2026), gives a device whose GL renderer matches Adreno 83x these defaults for a new container: Bionic container, Wine proton-11.0-2-arm64ec-13, graphics driver "Wrapper" with driver version "Turnip Gen8 V30", DXVK 2.4.1-gplasync, VKD3D 2.14.1, headless Steam, emulator […]  
  *Source:* <https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/utils/ContainerUtils.kt> (2026-12-02)
- **`gamenative-state-15`** · confirmed · [doc] — GameNative's adaptive cap ("Automatic FPS reduction"; same code at v1.4.1 and master) uses rungs equal to the user's FPS-limiter value, three quarters of it and half of it, rounded, dropping any rung below 20 fps: cap 40 gives 40/30/20, cap 60 gives 60/45/30, cap 30 gives 30/23, and a cap below 26 has no lower rung. […]  
  *Source:* <https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/autotuning/AdaptiveFpsCap.kt> (2026-12-02)
- **`gamenative-state-16`** · confirmed · [doc] — On a Galaxy Z Fold 7 GameNative's power features start off in a fresh per-game profile (same code at v1.4.1 and master). The device gate lists only Retroid Pocket 6 and Retroid Pocket Nova and only sets defaults. […]  
  *Source:* <https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/autotuning/DeviceGate.kt> (2026-12-02)
- **`gamenative-state-17`** · corrected · [doc] — GameNative's SamsungPerformanceDriver (same at v1.4.1 and master) calls Samsung's Galaxy Performance SDK v1.0.0 (com.samsung.sdk.sperf, dated May 2020). It can request minimum and maximum CPU level, GPU level and RAM-bus level, each 0-4 (Samsung's API reference gives the same range), and nothing else. […]  
  *Source:* <https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/drivers/SamsungPerformanceDriver.kt> (2026-12-02)
- **`gamenative-state-18`** · corrected · [doc] — GameNative's manifests on master (main plus the legacy, modern, legacyXr and modernXr flavor manifests) have no uses-native-library element, and Samsung's SDK is linked as a plain JAR (perfsdk-v1.0.0.jar). Flavors: legacy and legacyXr target SDK 28; modern and modernXr have minSdk 29 and target SDK 36. […]  
  *Source:* <https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/AndroidManifest.xml> (2026-12-02)
- **`gamenative-state-24`** · corrected · [doc] — In both v1.4.1 and master, "Use FEX code caches (experimental)" is off by default and reads as off whenever the FEX upload switch is off; the upload switch is on by default. In the v1.4.1 release the upload switch is "Upload FEX code maps" (which code blocks ran; "Usually less than 1 MB per game"). […]  
  *Source:* <https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/PrefManager.kt> (2026-12-02)
- **`gamenative-state-27`** · confirmed · [doc] — GameNative's compatibility figures are app telemetry: 6,422,148 sessions in the 180 days up to 1 Dec 2026, on 1,327 devices and 80 GPUs, across 40,069 games (snapshot generated 1 Dec 2026). A session is playable when the game ran more than 60 seconds at 15 FPS or better. […]  
  *Source:* <https://gamenative.app/will-it-run/> (2026-12-01)
- **`gamenative-state-28`** · confirmed · [F7] — GameNative's telemetry for GTA V Legacy on the Samsung Galaxy Z Fold7 (snapshot 1 Dec 2026, sessions from the 180 days before): 147 of 219 sessions playable (67%), median 32 FPS, rated Unreliable. Playable only means more than 60 seconds at 15 FPS or better. By the base thresholds 67% would be "Works", so the app lowered the verdict. […]  
  *Source:* <https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/> (2026-12-01)
- **`gamenative-state-30`** · corrected · [inferred] — On GameNative's GTA V Legacy telemetry page (snapshot 1 Dec 2026), 9 of the 21 Adreno 830 devices with a median sit at 30-32 FPS (Fold7 32, S25 Ultra 31, S25 30, S25+ 32), and so do devices from Adreno 610 and 650 up to Adreno 840. 7 of the 21 Adreno 830 devices show 44-63 FPS (S25 Edge 46, OnePlus 13 53, nubia NX799J 63). […]  
  *Source:* <https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/> (2026-12-01)
- **`gamenative-state-31`** · confirmed · [F7] — GameNative's telemetry for GTA V Enhanced (snapshot 1 Dec 2026): Galaxy Z Fold7 67 sessions, 57% playable, median 108 FPS, rated Works; Galaxy S25 Ultra 193, 56%, 59 FPS; Galaxy S25+ 108, 62%, 78; Galaxy S25 Edge 32, 31%, no median; AYN Odin3 412, 58%, 57. […]  
  *Source:* <https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/> (2026-12-01)
- **`gamenative-state-34`** · corrected · [doc] — The FEX-Emu wiki page for GTA V Enhanced (last edited 18 May 2026) rates it Unplayable: the game hooks and patches DXGI vtable functions, which needs vkd3d-proton changes and does not work in arm64ec Wine. […]  
  *Source:* <https://wiki.fex-emu.com/index.php/Grand_Theft_Auto_V_Enhanced> (undated; test entry FEX-2603-93)

### Measured GTA V frame rates under translation layers

Notes: [notes/gtav-measurements.md](notes/gtav-measurements.md) · fact-check, with the full corrected statements and 12 further findings: [notes/verification/gtav-measurements.verify.md](notes/verification/gtav-measurements.verify.md). 44 claims in the notes, 12 marked decisive.

- **`gtav-measurements-04`** · corrected · [inferred] — GameNative telemetry (180 days to 1 Dec 2026), GTA V Legacy: six of the twelve Adreno 830 devices with 40+ sessions have a median of 30-32 FPS (S25 Ultra 31, Z Fold7 32, HONOR Magic V5 31, S25 30, S25+ 32, AYANEO Pocket FIT Elite 32), two read 35-36 (Lenovo TB322FC, AYN Odin3) and four read 44-54 (nubia NX789J 44, S25 Edge 46, Xiaomi […]  
  *Source:* <https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/> (2026-12-01)
- **`gtav-measurements-06`** · confirmed · [F7] — GameNative telemetry (snapshot generated 1 Dec 2026, sessions of the previous 180 days): GTA V Enhanced on the 'Samsung Galaxy Z Fold7' entry (ten merged model numbers, SM-F966U1 among them) is rated 'Works' with 67 sessions, 57% playable (about 38 sessions; playable = more than 60 s at 15 FPS or better) and a median of 108 FPS. […]  
  *Source:* <https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/> (180 days to 2026-12-01)
- **`gtav-measurements-10`** · corrected · [8E] — Tom's Hardware (Aaron Klotz, 21 Feb 2026), relaying an ETA Prime video: 'On a Lenovo Y700 Gen 4 Android tablet with the same SoC [Snapdragon 8 Elite] and 12GB of RAM, the YouTuber tested GTA V at 720p normal settings, and the game ran at just above 40 FPS.' The video used GameHub and GameNative […]  
  *Source:* <https://web.archive.org/web/20260719163957/https://www.tomshardware.com/video-games/pc-gaming/youtuber-successfully-runs-several-pc-games-on-snapdragon-8-elite-android-device-with-16gb-ram-the-witcher-3-spider-man-miles-morales-and-cyberpunk-2077-playable-at-720p> (2026-02-21)
- **`gtav-measurements-17`** · corrected · [other] — AYN Thor (Snapdragon 8 Gen 2, Adreno 740, 16 GB, Android 13, fan on Custom 88%), GameNative 1.3.0 with a custom FEX build (aoe4-perf6-30), GTA V Legacy 1.0.3889.0 (Epic) at all Low, 1280x720 borderless, VSync off, Turnip v26.0.0 R6, DXVK 2.4.1-1-gplasync, 10 Oct 2026, over 57 s of the built-in benchmark […]  
  *Source:* <https://github.com/tarikbc/gtav-android/blob/main/docs/how-it-works/PERFORMANCE.md> (2026-10-10)
- **`gtav-measurements-24`** · corrected · [other] — Xiaomi 17T Pro (Dimensity 9500, Mali-G1 Ultra, Android 16 / HyperOS 3, no root; cooling not stated), GameNative 1.3.0 own build with three local wrapper patches, Steam Legacy, proton-11.0-2-arm64ec-1, FEXCore 2605 Intermediate, DXVK-Sarek 1.14.0, VSync off, textures normal or lower and everything else minimum except shadows, posted 17 […]  
  *Source:* <https://github.com/utkarshdalal/GameNative/discussions/2173> (2026-10-17)
- **`gtav-measurements-25`** · confirmed · [other] — Same phone and post (Xiaomi 17T Pro, Dimensity 9500, 17 Oct 2026), city route, one 15-minute run per setting: uncapped 37.4 FPS with 5.3 frames over 50 ms per 1000; capped at 30 (the container variable lists dxgi.maxFrameRate=30, DXVK's limiter) 29.5 FPS with 2.8 per 1000; a 40 cap 32.2 FPS with 23.7 per 1000. […]  
  *Source:* <https://github.com/utkarshdalal/GameNative/discussions/2173> (2026-10-17)
- **`gtav-measurements-26`** · confirmed · [other] — Same phone and post, built-in benchmark, single runs (spread about 1 FPS): ntsync off (PROTON_NO_NTSYNC=1) 18.7 against 49.9 FPS (62% lower); FEX Multiblock off 33.4 against 48.5 FPS (31% lower); TSO off crashed after about 90 s. […]  
  *Source:* <https://github.com/utkarshdalal/GameNative/discussions/2173> (2026-10-17)
- **`gtav-measurements-28`** · corrected · [other] — Xiaomi 17T Pro (Mali-G1 Ultra, no native BCn), 17 Oct 2026: with GameNative's container DXVK budget not reaching DXVK, GPU memory grew to 5.4 GB and the game died after about 8 minutes. With DXVK_CONFIG=dxgi.maxDeviceMemory=1024;dxgi.maxSharedMemory=1024 set as a container variable, together with the author's wrapper patches, GPU memory […]  
  *Source:* <https://github.com/utkarshdalal/GameNative/discussions/2173> (2026-10-17)
- **`gtav-measurements-30`** · confirmed · [report] — One user's observation (Xiaomi 17T Pro, Steam Legacy, GameNative 1.3.0, 17 Oct 2026): 'After every crash GTA rewrites settings.xml to its defaults (800x600, VSync half). Check it before the next run.' The AYN Thor write-up (Epic Legacy, 10 Oct 2026) reports the same defaults and that the game picks VSync Half (30 FPS) on its own. […]  
  *Source:* <https://github.com/utkarshdalal/GameNative/discussions/2173> (2026-10-17)
- **`gtav-measurements-32`** · corrected · [doc] — GTA V Legacy's built-in benchmark runs under GameNative on Android: -benchmark -benchmarkFrameTimes in commandline.txt next to GTA5.exe makes the game play five scripted passes, write per-pass FPS and frame-time files, and exit (remove the switches afterwards). […]  
  *Source:* <https://github.com/tarikbc/gtav-android/blob/main/docs/guides/TESTING.md> (2026-10-10)
- **`gtav-measurements-35`** · confirmed · [doc] — The FEX-Emu wiki page 'Grand Theft Auto V Enhanced' (created 21 Mar 2026, last edited 18 May 2026 by FEX developer Sonicadvance1) rates the game 'Unplayable': 'The game hooks dxgi vtable functions and tries to patch them. Needs vkd3d-proton changes. Which makes it not work in arm64ec Wine. […]  
  *Source:* <https://wiki.fex-emu.com/index.php/Grand_Theft_Auto_V_Enhanced> (page undated; test entry FEX-2603-93)
- **`gtav-measurements-41`** · corrected · [inferred] — Derived, low confidence: on one Dimensity 9500 phone (Xiaomi 17T Pro, cooling not stated, 17 Oct 2026) scripted GTA V driving ran at about 0.7-0.8 of the built-in benchmark figure (37.4-40 FPS against 54.1 at 1280x720, or against 48.5-52.4 at the container's 1440x720 […]  
  *Source:* <https://github.com/utkarshdalal/GameNative/discussions/2173> (2026-12-02)

### GTA V settings, files and launch options

Notes: [notes/gtav-settings.md](notes/gtav-settings.md) · fact-check, with the full corrected statements and 12 further findings: [notes/verification/gtav-settings.verify.md](notes/verification/gtav-settings.verify.md). 53 claims in the notes, 12 marked decisive.

- **`gtav-settings-01`** · corrected · [other] — AYN Thor (Snapdragon 8 Gen 2, Adreno 740, 16 GB, fan at 88%), GameNative 1.3.0, GTA V Legacy 1.0.3889.0, all settings Low, 1280x720 borderless, VSync Off, DXVK 2.4.1-1-gplasync, measured 10 Oct 2026 over a 57 s window of the built-in benchmark […]  
  *Source:* <https://raw.githubusercontent.com/tarikbc/gtav-android/main/docs/how-it-works/PERFORMANCE.md> (2026-10-10)
- **`gtav-settings-04`** · confirmed · [other] — NVIDIA's 2015 guide (desktop GeForce PCs; test system and resolution not given in the text): Population Density showed 'a spread of only a few frames per second' in the built-in benchmark, 'but in various gameplay tests that figure typically doubles, and sometimes triples' […]  
  *Source:* <https://www.nvidia.com/en-us/geforce/news/grand-theft-auto-v-pc-graphics-and-performance-guide/> (2015 (no date in fetched text; written for GeForce driver 350.12))
- **`gtav-settings-05`** · confirmed · [other] — NVIDIA's 2015 guide: 'Population Variety is unique in that has no effect on performance'; it sets how many distinct vehicle and pedestrian models and textures are loaded into video memory (50% loads half of them). No figure is given. On a phone, video memory is shared system RAM, so the setting trades against memory headroom (inferred).  
  *Source:* <https://www.nvidia.com/en-us/geforce/news/grand-theft-auto-v-pc-graphics-and-performance-guide/> (2015)
- **`gtav-settings-07`** · corrected · [other] — NVIDIA's 2015 guide (desktop GeForce PCs): 'Of all settings, Extended Distance Scaling has the largest performance impact when you factor in the added simultaneous hit from civilians, heavy traffic, police chases, explosions, and grass', a load its benchmarks could not portray; it 'will crush your performance'. […]  
  *Source:* <https://www.nvidia.com/en-us/geforce/news/grand-theft-auto-v-pc-graphics-and-performance-guide/> ; <https://www.digitalfoundry.net/articles/digitalfoundry-2015-the-best-pc-hardware-for-grand-theft-auto-5> (2015; 2015-05-02 (updated 2015-06-12))
- **`gtav-settings-16`** · corrected · [doc] — In the Legacy menu the quality drop-downs bottom out at Normal: Shader, Shadow, Texture, Water and Particles Quality have Very High / High / Normal; Reflection Quality, Post FX and Grass Quality have Ultra / Very High / High / Normal; Tessellation has Very High / High / Normal / Off (NVIDIA 2015 guide […]  
  *Source:* <https://www.nvidia.com/en-us/geforce/news/grand-theft-auto-v-pc-graphics-and-performance-guide/> ; <https://rog.asus.com/articles/rog-ally/grand-theft-auto-v-on-the-rog-ally-performance-guide--best-settings/> (2015; 2023-06-09)
- **`gtav-settings-19`** · confirmed · [other] — Adrian Courrèges' study (2 Nov 2015) of one frame captured from the PC version in DirectX 11 mode (Michael by his car, city behind; hardware, resolution and graphics settings not stated): 4155 draw calls in total […]  
  *Source:* <https://www.adriancourreges.com/blog/2015/11/02/gta-v-graphics-study/> (2015-11-02)
- **`gtav-settings-22`** · corrected · [other] — Digital Foundry's Face-Off (21 Apr 2015, Windows, game build 331): 'Rockstar's 'half' v-sync option is poorly implemented, with the game pushing an average of 29fps - constantly dropping single frames'; 'It's the same case for the standard v-sync mode, which outputs at 59fps'. […]  
  *Source:* <https://www.digitalfoundry.net/articles/digitalfoundry-2015-grand-theft-auto-5-pc-face-off> ; <https://www.digitalfoundry.net/articles/digitalfoundry-2015-the-best-pc-hardware-for-grand-theft-auto-5> (2015-04-21; 2015-05-02)
- **`gtav-settings-24`** · corrected · [doc] — DXVK 2.4.1 (upstream tag) implements a sync interval N by using FIFO and presenting the same frame N times ('We currently cannot support anything other than 1 natively'); it adds its own limiter at refresh/N only after a fullscreen display-mode change, not in windowed or borderless mode. […]  
  *Source:* <https://raw.githubusercontent.com/doitsujin/dxvk/v2.4.1/src/d3d11/d3d11_swapchain.cpp> ; <https://raw.githubusercontent.com/doitsujin/dxvk/v2.4.1/src/dxgi/dxgi_swapchain.cpp> (tag v2.4.1)
- **`gtav-settings-31`** · corrected · [report] — One community low-spec settings.xml (mohitkyadav/GTA-V-FPS-fix-Patch, undated) sets ShadowQuality 0, ReflectionQuality 0, GrassQuality 0, ShaderQuality 0, LodScale -1.55, PedLodBias -1.0, VehicleLodBias -0.5, CityDensity -1.0, MaxLodScale -1.26. […]  
  *Source:* <https://raw.githubusercontent.com/mohitkyadav/GTA-V-FPS-fix-Patch/master/GTA%20V%20FPS%20fix%20Patch/Resources/settings.xml> ; <https://www.gta5-mods.com/misc/settings-fps-boost-30-fps> ; <https://github.com/Leodas-code/GTAV-Config> (undated; 2018-07-02; undated)
- **`gtav-settings-34`** · corrected · [inferred] — Rockstar's 2015 launch-option list has '-ignoreDifferentVideoCard: Don't reset settings with a new card' (NVIDIA: 'Prevents the game from resetting graphics options when swapping GPUs'), and community configs tell users to write their own VideoCardDescription into a shared settings.xml. […]  
  *Source:* <https://wccftech.com/gta-pc-bugs-fixes-command-line-arguments/> ; <https://www.nvidia.com/en-us/geforce/news/grand-theft-auto-v-pc-graphics-and-performance-guide/> ; <https://www.gta5-mods.com/misc/fps-boost-for-low-end-pc-s-with-and-without-shadows> (2015-04-14; 2015; 2022-06-06)
- **`gtav-settings-46`** · confirmed · [other] — PC Gamer (7 Mar 2025), ASUS ROG Ally X, informal real-world testing of GTA V Enhanced: 'crunchy, sub 30-fps performance with any form of ray tracing enabled'; at 1080p Very High with ray tracing off 'it ranges between 40 to 70 fps'; the game 'flat out refused to offer a benchmark option for anything using an iGPU'. […]  
  *Source:* <https://www.pcgamer.com/hardware/gta-5-enhanced-performance-analysis-forget-max-settings-my-advice-is-to-enable-very-high-rt-and-enjoy-the-show/> (2025-03-07)
- **`gtav-settings-47`** · confirmed · [other] — Steam Deck HQ (4 Mar 2025, one reviewer, Steam Deck, 40 fps target): Legacy holds 40 fps with all settings on Very High and most Advanced Graphics options off except Long Shadows; Enhanced has to drop to High. […]  
  *Source:* <https://steamdeckhq.com/news/grand-theft-auto-v-legacy-vs-enhanced/> (2025-03-04)

### FEX, Proton, DXVK / VKD3D-Proton and Turnip settings

Notes: [notes/gtav-translation-stack.md](notes/gtav-translation-stack.md) · fact-check, with the full corrected statements and 16 further findings: [notes/verification/gtav-translation-stack.verify.md](notes/verification/gtav-translation-stack.verify.md). 36 claims in the notes, 12 marked decisive.

- **`translation-stack-04`** · confirmed · [doc] — GameNative master (read 2 Dec 2026), FEXCorePresetManager.java, sets these FEX variables per FEXCore preset. Stability: FEX_TSOENABLED=1, FEX_VECTORTSOENABLED=1, FEX_MEMCPYSETTSOENABLED=1, FEX_HALFBARRIERTSOENABLED=1, FEX_X87REDUCEDPRECISION=0, FEX_MULTIBLOCK=0. Compatibility: the same with FEX_MULTIBLOCK=1. […]  
  *Source:* <https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/com/winlator/fexcore/FEXCorePresetManager.java> (master, read 2026-12-02)
- **`translation-stack-06`** · corrected · [other] — GTA V Legacy (Epic Games Store copy, 1.0.3889.0), built-in benchmark pass 4 (117 s, uncapped), AYN Thor (Snapdragon 8 Gen 2, Adreno 740, 16 GB, Android 13, fan on), GameNative 1.3.0, 1280x720, all Low, VSync off, GPU held at top clock, game pinned to the big cores and Rockstar helpers parked on the three little cores, DXVK […]  
  *Source:* <https://raw.githubusercontent.com/tarikbc/gtav-android/main/docs/how-it-works/PERFORMANCE.md> (2026-10-10)
- **`translation-stack-07`** · corrected · [other] — GTA V Legacy thread profile on an AYN Thor (Snapdragon 8 Gen 2, Adreno 740; container of claim 06; Wine proton-11.0-1-arm64ec with esync; 10 Oct 2026): over a 57 s benchmark window the main thread used 74-78% of a core, the render thread 49-59%, one worker 42-49% and dxvk-cs 39%. […]  
  *Source:* <https://raw.githubusercontent.com/tarikbc/gtav-android/main/docs/how-it-works/PERFORMANCE.md> (2026-10-10)
- **`translation-stack-08`** · corrected · [other] — On an AYN Thor (Snapdragon 8 Gen 2, kernel 5.15, Wine proton-11.0-1-arm64ec, 10 Oct 2026) a diagnostic run of GTA V Legacy with esync forced off (WINEESYNC=0, PROTON_NO_ESYNC=1) fell to 5.7 fps (164.5 ms median in pass 4) against 52-57 fps, with wineserver at 79% of a core and GTA5.exe at 124%. […]  
  *Source:* <https://raw.githubusercontent.com/tarikbc/gtav-android/main/docs/how-it-works/PERFORMANCE.md> (2026-10-10)
- **`translation-stack-13`** · confirmed · [8E] — GameNative/proton-wine PR #142 (merged 20 Nov 2026), measured by its author on an AYN Odin 3 (Snapdragon 8 Elite, fan-cooled handheld, userspace ntsync, FEX 2605, arm64ec builds), one launch per column, 3 minutes, same scripted scene, no CPU frequency cap […]  
  *Source:* <https://github.com/GameNative/proton-wine/pull/142> (merged 2026-11-20)
- **`translation-stack-14`** · confirmed · [8E] — GameNative's Proton builds carry a Sleep(0)/SwitchToThread throttle (proton-wine PR #119, merged 9 Nov 2026: after 50000 back-to-back yields it adds 250 us sleeps) with the environment knob WINE_SLEEP0_THROTTLE (0 disables it; 'iters,usec' overrides it). […]  
  *Source:* <https://github.com/GameNative/proton-wine/pull/143> (closed (draft) 2026-11-20)
- **`translation-stack-15`** · corrected · [8E] — GameNative/proton-wine PR #121 (draft, opened 8 Nov 2026, marked 'PARKED, do not merge'): an automatic wineserver policy that pins one hot thread per process to the two prime cores at nice -10 gave no gain in DOOM 2016 on an AYN Odin 3 (Snapdragon 8 Elite […]  
  *Source:* <https://github.com/GameNative/proton-wine/pull/121> (opened 2026-11-08, parked)
- **`translation-stack-19`** · corrected · [doc] — GameNative master (read 2 Dec 2026): DXVKHelper.java passes the container's DXVK 'framerate' value only as the environment variable DXVK_FRAME_RATE and writes no frame-rate key into its DXVK configuration string. […]  
  *Source:* <https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/com/winlator/core/DXVKHelper.java> ; <https://github.com/doitsujin/dxvk/releases/tag/v3.0> (master read 2026-12-02; 2026-07-23)
- **`translation-stack-22`** · corrected · [report] — The README of Arihany/WinlatorWCPHub, a third-party package hub from whose release tags GameNative's manifest downloads 'DXVK 3.1.1' and its 'DXVK-GPLASYNC' packages, carries the line 'DXVK 2.5 and later may show reduced performance when used with the Turnip driver.' The line is an undated bullet under the DXVK table, not part of the […]  
  *Source:* <https://github.com/Arihany/WinlatorWCPHub> (README note dated 2026-08-28, read 2026-12-02)
- **`translation-stack-25`** · corrected · [doc] — GTA V Enhanced: the FEX wiki page (last edited 18 May 2026; its one test entry, FEX-2603-93 on an AmpereOne with a Radeon RX 9070, reads 'Crashes before the launcher') rates the game Unplayable because it patches DXGI/D3D12 vtable functions, which did not work with ARM64EC builds of vkd3d-proton, and says fully emulating Wine works […]  
  *Source:* <https://wiki.fex-emu.com/index.php/Grand_Theft_Auto_V_Enhanced> ; <https://github.com/utkarshdalal/GameNative/pull/2548> ; <https://github.com/athei/mach9/issues/260> (wiki undated (test entry FEX-2603-93); 2026-12-01; 2026-11-30)
- **`translation-stack-26`** · confirmed · [inferred] — GameNative master (read 2 Dec 2026) sets the default driver for Adreno 83x GPUs to 'Turnip Gen8 V30' (ContainerUtils.kt; an Adreno 830 does not match the earlier 6xx/7xx or 84x/85x branches). […]  
  *Source:* <https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/gen_8_v30> ; <https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v27.0.0-R1> ; <https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/utils/ContainerUtils.kt> (2026-05-01; 2026-10-19; master read 2026-12-02)
- **`translation-stack-28`** · confirmed · [other] — Turnip's KGSL backend sent a zero-timeout 'has the GPU got this far?' check to the kernel as a wait, which the KGSL driver treats as 'wait forever', so with VKD3D-Proton the CPU and GPU ran in lock-step. Found 29 Sep 2026 by The412Banner; fixed in Mesa main on 8 Oct 2026 (MR 44838) and listed in Mesa 26.3.0 (9 Nov 2026). […]  
  *Source:* <https://github.com/The412Banner/Banners-Turnip/releases> (2026-12-02 (release notes))


## Gap-fill round

### GTA V Enhanced on Snapdragon 8 Elite Android phones

Notes: [notes/gap-gtav-enhanced.md](notes/gap-gtav-enhanced.md) · fact-check, with the full corrected statements and 14 further findings: [notes/verification/gap-gtav-enhanced.verify.md](notes/verification/gap-gtav-enhanced.verify.md). 35 claims in the notes, 12 marked decisive.

- **`gtav-enhanced-02`** · confirmed · [doc] — vkd3d-proton PR #3217 "Support hybrid_patchable on the command queue vtable" by Ryan Houdek (Sonicadvance1; commit dated 16 Aug 2026) was merged on 19 Aug 2026 as merge commit 20c0ab2 and is in tag v3.1. […]  
  *Source:* <https://github.com/HansKristian-Work/vkd3d-proton/commit/6b6a170196edecd923d04c368195da60b870e7af.patch> (2026-08-19)
- **`gtav-enhanced-05`** · corrected · [doc] — GameNative PR #2343 (merged 4 Nov 2026) added the manifest entry "VKD3D 3.1" (id 3.1-gn1-0, vkd3d-proton-3.1-gn1.wcp): vkd3d-proton v3.1 plus upstream commit 563eb6ca. It changed no app code, so the default stays VKD3D 2.14.1 (DefaultVersion.java in v1.4.1 and on master). […]  
  *Source:* <https://github.com/utkarshdalal/GameNative/pull/2343> (2026-11-04)
- **`gtav-enhanced-07`** · corrected · [inferred] — Untested inference. The vtable-patching crash the FEX wiki describes needs an ARM64EC-compiled vkd3d-proton, and the upstream fix changes only such builds. GameNative's shipped "VKD3D 3.1" is the build its author labels x64, which runs under FEX inside the ARM64EC container, and it is based on v3.1, which contains the fix. […]  
  *Source:* <https://github.com/HansKristian-Work/vkd3d-proton/commit/6b6a170196edecd923d04c368195da60b870e7af.patch> (2026-12-02)
- **`gtav-enhanced-08`** · confirmed · [doc] — GameNative PR #2491 "Rockstar: launch without internet" (merged 23 Nov 2026, in v1.4.1, Rockstar helper 20261123.2) lists under "Known gaps": "GTA V Enhanced and Red Dead Redemption: wired but never run." All its GTA V device results are the Legacy edition on an AYN Odin 3. […]  
  *Source:* <https://github.com/utkarshdalal/GameNative/pull/2491> (2026-11-23)
- **`gtav-enhanced-09`** · confirmed · [report] — One first-hand report, a failure: GameNative 1.4.0-prerelease on a Retroid Pocket 6 (Adreno 740) with GTA V Enhanced from Steam and Headless Steam: "after the Rockstar login screen, the game goes to a black screen and shows 'Please run GTA using Rockstar Games Launcher.'" Posted 25 Oct 2026; unanswered, 0 replies on 2 Dec 2026. […]  
  *Source:* <https://github.com/utkarshdalal/GameNative/discussions/2253> (2026-10-25)
- **`gtav-enhanced-12`** · corrected · [report] — Untested for Enhanced in GameNative: add -nobattleye to the container's exec arguments. Basis: on Linux Proton, GTA V Enhanced "will automatically disable BattlEye if it's told it's running on Steam Deck" (users set SteamDeck=1 %command% […]  
  *Source:* <https://github.com/ValveSoftware/Proton/issues/8495> (2025-03-04)
- **`gtav-enhanced-13`** · corrected · [doc] — Steam's public app information has CD-key settings for Legacy (app 271590: showcdkeyinmenu 1) and none for Enhanced (app 3240220). From that, the repository's notes deduce that Enhanced is activated through the Steam-to-Rockstar account link alone; this is a deduction, not a vendor statement, and it has not been tested. […]  
  *Source:* kit/wine/README.md (2026-12-01)
- **`gtav-enhanced-16`** · corrected · [doc] — How GameNative counts frames (master source, key parts also at tag v1.4.1, read 2 Dec 2026): avg_fps in the game_exited event is the mean of once-per-second readings of the rounded frame rate, and fps_by_5min is the same mean per 5-minute block; both come from one counter. […]  
  *Source:* <https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt> (2026-12-02)
- **`gtav-enhanced-17`** · corrected · [doc] — Under Gamescope, frame-generated (LSFG) frames are counted by GameNative's frame counter and so enter avg_fps: XServerScreen.kt says "Under gamescope the presenter generates, and every frame it publishes is counted in raw already", and "a 40 cap at x4 produces and counts 160 on a 120 Hz mode". […]  
  *Source:* <https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt> (2026-12-02)
- **`gtav-enhanced-18`** · corrected · [inferred] — GameNative's telemetry for GTA V Enhanced (180 days to 1 Dec 2026, uncontrolled) cannot be read as gameplay frame rates. The same table gives the Samsung Galaxy A07 (Mali-G57) 80 sessions, 63% playable, median 42 FPS; Redmi 15 5G (Adreno 619) 14 sessions, 93%, 43 FPS, rated Great; Blackview XPLORE 1 (Mali-G68) 27, 70%, 49 […]  
  *Source:* <https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/> (2026-12-01)
- **`gtav-enhanced-25`** · confirmed · [doc] — GameNative PR #2548 "Experimental build: x86-64 Wine processes in an ARM64EC container" (merged 1 Dec 2026, commit 34f3bdd; in no release, the newest being v1.4.1 of 25 Nov 2026) adds a per-game switch for Steam games […] *Corrected 3 Dec 2026 ([GameNative 01](../gamenative/01-builds-and-versions.md), section 3; [GameNative 05](../gamenative/05-anti-cheat-mode.md)):* the switch is in v1.4.2-prerelease, tagged later on 2 Dec, as the game's menu › **Edit container** › General › **Enable Anti-Cheat** (the label in the prerelease's APK, built from `f674209`); v1.4.1 is still the newest stable release and does not have it.  
  *Source:* <https://github.com/utkarshdalal/GameNative/pull/2548> (2026-12-01)
- **`gtav-enhanced-35`** · corrected · [inferred] — No source measures GTA V Enhanced in gameplay on any Adreno 830 device, so a 30 fps floor on a bare Fold 7 is unsupported either way. As a rough stop rule only: Enhanced drew about 8-9 W of CPU power against about 3 W for Legacy at a 40 fps target on a Steam Deck (4 Mar 2025), and Legacy under translation is CPU-bound in two user […]  
  *Source:* notes/gtav-measurements.md (2026-12-02)


## The Fold 7 itself

### Galaxy Z Fold 7 sustained performance

Notes: [notes/device-fold7-thermal-envelope.md](notes/device-fold7-thermal-envelope.md) · fact-check, with the full corrected statements and 14 further findings: [notes/verification/device-fold7-thermal-envelope.verify.md](notes/verification/device-fold7-thermal-envelope.verify.md). 42 claims in the notes, 12 marked decisive.

- **`fold7-thermal-envelope-03`** · confirmed · [vendor] — The Galaxy Z Fold 7 has no vapour chamber. Samsung's head of smartphone planning told T3 on the record (review dated 16 July 2025): "to achieve this kind of slimness, we changed the vapour chamber to high-density graphene sheet. […]  
  *Source:* <https://www.t3.com/tech/phones/samsung-galaxy-z-fold-7-review> (2025-07-16)
- **`fold7-thermal-envelope-06`** · corrected · [F7] — In Tom's Guide's thermal-camera test (4 August 2026; Flir One Pro; 3DMark Solar Bay Extreme Stress Test; Fold 7 as a comparison phone beside the Fold 8 Ultra; ambient, firmware and length of the unfolded run not stated), heat on the unfolded Fold 7 "bloomed ... […]  
  *Source:* <https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened> (2026-08-04)
- **`fold7-thermal-envelope-09`** · confirmed · [F7] — Notebookcheck (21 August 2025; Fold 7 12 GB / 256 GB, room 22 °C, open or closed not stated): 3DMark Wild Life Stress Test stability 51.5%, loops averaging 77.4 fps within 66.8 to 129.7 fps; Steel Nomad Light Stress Test stability 57.8%, average 11.5 fps within 10.3 to 17.9 fps. […]  
  *Source:* <https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html> (2025-08-21)
- **`fold7-thermal-envelope-12`** · confirmed · [F7] — Tech Advisor (25 July 2025; 12 GB base model; UK hot-weather period): "the Z Fold 7 scored just 52% for stability" in 3DMark's Wild Life Extreme Stress Test, and "I even saw a score as low as 22% when the ambient temperatures were higher." No ambient values, loop scores or run count are given, and it is not stated whether the 22% run was […]  
  *Source:* <https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html> (2025-07-25)
- **`fold7-thermal-envelope-18`** · confirmed · [F7] — Android Authority (28 May 2026) logged a 39.2 °C peak and 37.2 °C average for the Fold 7 in its Wild Life Extreme stress test (Motorola Razr Fold, Snapdragon 8 Gen 5: 37.9 °C peak, 33.5 °C average, and ahead of the Fold 7 over the long run). […]  
  *Source:* <https://www.androidauthority.com/motorola-razr-fold-benchmarks-3670168/> (2026-05-28)
- **`fold7-thermal-envelope-20`** · corrected · [F7] — CPU sustained-load data for the Fold 7 are thin and conflict. Digit (14 August 2025) reports the CPU Throttling Test "holds at 82%" (Fold 6: 60%) with no duration or thread count, and wrongly credits a "vapour chamber redesign". […]  
  *Source:* <https://www.digit.in/reviews/mobile-phones/samsung-galaxy-z-fold-7-review.html> (2025-08-14)
- **`fold7-thermal-envelope-23`** · corrected · [inferred] — In Notebookcheck's lab (single runs six months apart; Fold 7 at 22 °C room, Galaxy S25 Ultra at 20.9 °C, different firmware), the Fold 7's lowest loop was 12% below the vapour-chamber S25 Ultra's in Wild Life (66.8 vs 76.0 fps) and 3% above it in Steel Nomad Light (10.3 vs 10.0 fps) […]  
  *Source:* <https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html> (2025-08-21)
- **`fold7-thermal-envelope-25`** · corrected · [inferred] — Temperatures reported for a throttled Fold 7 are low: 39.2 °C peak (Android Authority), 30 to 40 °C in 3DMark's readout (Sogi; Galaxy S25 Ultra 34 to 43 °C in the same lab), under 104 °F (SlashGear), 39.7 °C after a 15-minute CPU test (Mobilissimo) […]  
  *Source:* <https://www.androidauthority.com/motorola-razr-fold-benchmarks-3670168/> (2026-05-28)
- **`fold7-thermal-envelope-26`** · confirmed · [8E] — GSMArena (7 June 2025) tested the RedMagic 10S Pro (Snapdragon 8 Elite Leading Version, 4.47 GHz CPU and 1.2 GHz Adreno 830 like the Fold 7, 12,000 mm² vapour chamber, 23,000 rpm internal fan) with the fan on and off […]  
  *Source:* <https://www.gsmarena.com/redmagic_10s_pro_benchmarks_and_throttling_tests_-news-68118.php> (2025-06-07)
- **`fold7-thermal-envelope-28`** · corrected · [inferred] — Only three numbers are published for the Fold 7's 20-minute Wild Life stress run at Notebookcheck (best 129.7, lowest 66.8, mean 77.4 fps), so the time course is not measured. What follows from them […]  
  *Source:* <https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html> (2025-08-21)
- **`fold7-thermal-envelope-29`** · corrected · [F7] — Across ten published reviewer runs of the 20-loop 3DMark Wild Life and Wild Life Extreme stress tests on a bare Fold 7 (July 2025 to March 2026, uncapped), the lowest loop was 45.4% to 66.9% of the best loop, median about 52% (45.4, 47, 48, 48.1, 51.5, 52, 55.3, 55.5, 64.3, 66.9). […]  
  *Source:* <https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html> (2025-07 to 2026-03)
- **`fold7-thermal-envelope-30`** · corrected · [inferred] — Rule of thumb, inferred and untested on a Fold 7: for a GPU-bound scene, the cold uncapped frame rate needed to still reach a cap after about 20 minutes of load is roughly the cap divided by the sustained share. […]  
  *Source:* <https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html> (2025-07 to 2026-03)

### One UI 9 and Android 17 software switches

Notes: [notes/device-samsung-software-levers.md](notes/device-samsung-software-levers.md) · fact-check, with the full corrected statements and 11 further findings: [notes/verification/device-samsung-software-levers.verify.md](notes/verification/device-samsung-software-levers.verify.md). 48 claims in the notes, 12 marked decisive.

- **`samsung-software-levers-02`** · confirmed · [other] — On a Galaxy Tab S8 Ultra (SM-X900, SM8450 / Adreno 730, Android 16 / One UI 8) running the sideloaded launcher DroidDeck 0.2.0, one user reported on 28 Sep 2026 that none of five no-root tricks moved Samsung's sustained CPU/GPU clock ceiling (sysfs read over adb about once a second) […]  
  *Source:* <https://github.com/Droid-Deck/DroidDeck/issues/64> (2026-09-28)
- **`samsung-software-levers-06`** · confirmed · [8E] — On a Galaxy S25 (SM-S931B, Snapdragon 8 Elite for Galaxy, Adreno 830v2) on Android 17, one user reported on 31 Oct 2026 the same in-session clamp while running Portal 2 through Steam in DroidDeck 0.6.7 […]  
  *Source:* <https://github.com/Droid-Deck/DroidDeck/issues/64> (2026-10-31)
- **`samsung-software-levers-07`** · corrected · [8E] — On that Galaxy S25, three changes applied together and not separated (DroidDeck's own gpuClockPin=true session option, a 720p session, HDR off, then a session restart) were followed by a GPU ceiling of 443-734 MHz at 40-81% busy and 87.7 fps on screen over a 20 s window (1,759 frames, mostly 8 ms intervals on the 120 Hz panel) at […]  
  *Source:* <https://github.com/Droid-Deck/DroidDeck/issues/64> (2026-10-31)
- **`samsung-software-levers-08`** · corrected · [other] — In an open, unmerged DroidDeck pull request (opened 1 Nov 2026, still open on 2 Dec 2026) the developer reports that on a Samsung SM-F976U (SM8850, Android 17; the Galaxy Z Fold 8 Ultra, the Fold 7's successor on a different chip) Samsung's firmware performance service accepted the sideloaded app and the GPU minimum clock rose from 160 […]  
  *Source:* <https://github.com/Droid-Deck/DroidDeck/pull/1927> (2026-11-01)
- **`samsung-software-levers-14`** · confirmed · [vendor] — Samsung documents (UK support page updated 19 Mar 2026, for Galaxy devices on One UI 7) a per-game control: 'Customisation for individual games allows you to configure the game optimisation level, frames per second (FPS), screen resolution, and frame booster settings', at Gaming Hub > More options > Game Booster > Customisations for […]  
  *Source:* <https://www.samsung.com/uk/support/apps-services/updates-to-game-booster-settings-and-features-on-the-samsung-galaxy-devices/> (2026-03-19)
- **`samsung-software-levers-17`** · confirmed · [doc] — Android's developer documentation says 'Android 15 sets a default 60Hz refresh rate for games'; a higher rate must be requested with the Frame Rate API (setFrameRate) or the Swappy library, and 'the system might still limit the refresh rate to 60Hz due to factors like power saving mode or thermal throttling'. […]  
  *Source:* <https://developer.android.com/games/optimize/display-refresh-rate-change> (undated (read 2026-12-02))
- **`samsung-software-levers-19`** · corrected · [inferred] — Arithmetic, not a measurement: 30 fps is a whole divisor of both 60 Hz (÷2) and 120 Hz (÷4), so a 30 fps cap can be paced evenly in either mode; 40 fps (120÷3) and 24 fps (120÷5) divide only 120 Hz of those two modes. […]  
  *Source:* <https://developer.android.com/games/optimize/display-refresh-rate-change> (2026-12-02)
- **`samsung-software-levers-20`** · confirmed · [doc] — In AOSP (main branch, read 2 Dec 2026) adb shell cmd game refuses any package whose category is not 'game' ('is not of game type ... must specify game category in the manifest as android:appCategory="game"'); cmd game mode performance|battery <pkg> prints 'Game mode: ... […]  
  *Source:* <https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/app/GameManagerShellCommand.java> (main branch read 2026-12-02)
- **`samsung-software-levers-29`** · confirmed · [report] — Thermal Guardian (a plug-in of Samsung's Good Guardians, installed from the Galaxy Store) has a slider that moves the temperature at which throttling starts by at most two degrees: a Nov 2026 hands-on on a Galaxy S25 says 'Samsung caps the adjustment at two degrees', and a 2021 description says up to two degrees lower or higher. […]  
  *Source:* <https://www.makeuseof.com/samsung-galaxy-screen-dimming-sunlight-fix/> (2026-11-04)
- **`samsung-software-levers-35`** · confirmed · [vendor] — Samsung's documented way (Singapore support page, updated 14 May 2026) to add an app that was not added automatically is Gaming Hub > My games > More options > Add games > select the app > Add to Gaming Hub ('you can manually add or remove apps or games that are not automatically added'; menu names may vary by version). […]  
  *Source:* <https://www.samsung.com/sg/support/apps-services/how-to-add-and-remove-apps-in-the-gaming-hub-app/> (2026-05-14)
- **`samsung-software-levers-39`** · confirmed · [vendor] — Samsung describes Battery protection > Maximum (Settings, Device care) as: charging stops at the chosen limit (80 / 85 / 90 / 95%, selectable from One UI 7.0), 'after reaching the limit, the device runs directly on charger power', the level may drop if consumption is higher, and charging restarts about 2% below the limit (78% for an 80% […]  
  *Source:* <https://www.samsung.com/uk/support/galaxy-battery/battery-protection-tips/> (2026-05-26)
- **`samsung-software-levers-44`** · corrected · [doc] — Android 17 introduces app memory limits based on total RAM on devices that impose them: 'starting with Pixel devices', with other manufacturers adopting them 'over the coming year' (Android Developers Blog, 19 Aug 2026). A kill shows as exit reason REASON_OTHER with a description containing 'MemoryLimiter:AnonSwap'. […]  
  *Source:* <https://developer.android.com/about/versions/17/behavior-changes-all> (undated (read 2026-12-02))

### Coolers, charging and passive measures

Notes: [notes/device-cooling-charging.md](notes/device-cooling-charging.md) · fact-check, with the full corrected statements and 14 further findings: [notes/verification/device-cooling-charging.verify.md](notes/verification/device-cooling-charging.verify.md). 48 claims in the notes, 12 marked decisive.

- **`cooling-charging-01`** · corrected · [inferred] — As of 2 December 2026 no lab or press measurement of an external cooler on a Galaxy Z Fold 7, or on any other book-style foldable, was found in nine searches. The only Fold 7 item is a Samsung US Community question of 12 June 2026 whose single reply says most such coolers must be plugged into USB to operate. […]  
  *Source:* <https://us.community.samsung.com/t5/Fold-Flip-Phones/Zfold-7-Heat-Fan/m-p/3591364> (2026-06-12)
- **`cooling-charging-02`** · corrected · [8E] — Trusted Reviews (19 November 2024) reported the ROG Phone 9 Pro Edition (Snapdragon 8 Elite, 24 GB) at 45% stability in the 3DMark Wild Life Extreme Stress Test "with no accessories" and 98.5% with its AeroActive Cooler X Pro (Peltier plus fan). […]  
  *Source:* <https://www.trustedreviews.com/reviews/asus-rog-phone-9-pro-edition> (2024-11-19)
- **`cooling-charging-03`** · not confirmed · [lead] — On the same phone with the same cooler, another lab measured no meaningful change.  
  *Source:* <https://hothardware.com/reviews/asus-rog-phone-9-pro-review?page=2> (2024-11-25 (archive copy 2026-11-17))
- **`cooling-charging-05`** · confirmed · [other] — pokde.net (11 October 2024), one run per condition, room temperature not stated: on a Galaxy S24 FE (Exynos 2400e, not a Snapdragon) the clip-on Cooler Master Cryo raised 3DMark Wild Life Extreme Stress Test stability from 48.6% to 71.4% and the lowest loop from 1,963 to 2,807 (+43%), while the best loop went from 4,043 to 3,929. […]  
  *Source:* <https://pokde.net/review/cooler-master-cryo-phone-cooler-review> (2024-10-11)
- **`cooling-charging-12`** · corrected · [inferred] — By dimensions only: the two clip coolers checked accept phones up to 90 mm (Cooler Master Cryo) and 92 mm (KryoZon S9) wide, and the unfolded Fold 7 is 158.4 x 143.2 x 4.2 mm, so neither clip can span it in either direction. […]  
  *Source:* <https://pokde.net/review/cooler-master-cryo-phone-cooler-review> ; <https://www.kryozon.com/blogs/cooling-hub/galaxy-s25-ultra-cooling-test-gaming-and-4k60-results-with-the-kryozon-s9> ; <https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html> (2024-10-11 ; 2026-08-19 ; 2025-08-21)
- **`cooling-charging-15`** · confirmed · [F7] — Tom's Guide (4 August 2026; Flir One Pro thermal camera, 3DMark Solar Bay Extreme Stress Test, phone unfolded; room and firmware not stated): on the Galaxy Z Fold 7 the heat appeared at the top corner by the camera bar, passed 40 °C about 80 seconds into the run, plateaued "a few degrees higher than 40C", and stayed mostly on the […]  
  *Source:* <https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened> (2026-08-04)
- **`cooling-charging-26`** · corrected · [report] — On Samsung phones, adding a non-game app to Gaming Hub does not make "Pause USB PD charging when gaming" work: the launcher shows the toast "This app isn't a game. Some features will not work." and the battery keeps charging (TechWiser guide, 24 December 2024). Samsung's own page says the feature operates only while "a game is running". […]  
  *Source:* <https://www.androidauthority.com/galaxy-s23-bypass-charging-feature-more-phones-3282489> ; <https://www.androidauthority.com/phones-with-bypass-charging-support-3509066> ; <https://techwiser.com/samsungs-bypass-charging-feature-what-is-it-and-how-to-enable-it/> (2023-11-23 (archive 2026-07-12) ; 2024-12-15 (archive 2026-11-27) ; 2024-12-24)
- **`cooling-charging-28`** · confirmed · [other] — Samsung's Good Lock module Game Booster+ has "Game category settings": a list of installed apps with a per-app toggle that makes One UI treat the app as a game, with a warning that marking a non-game app "may cause the app to malfunction". […]  
  *Source:* <https://sammyguru.com/game-booster-plus-guide/> ; <https://m.gsmarena.com/samsung_launches_game_booster_with_new_features-news-66964.php> (2026-09-24 (modified 2026-10-23) ; 2025-03-15)
- **`cooling-charging-31`** · corrected · [8E] — The only bypass-charging test with readable numbers found on the same chip family (Techibee, 21 May 2025; OnePlus 13, Snapdragon 8 Elite, Adreno 830; BGMI, one 30-minute run per arm, room 25 to 26 °C, stock charger, screen recording on, start charge 17% vs 44%): charging gave 88.1 fps average and 42 °C maximum […]  
  *Source:* <https://techibee.in/oneplus-bypass-charging-real-test-does-it-really-improve-gaming-performance/> (2025-05-21)
- **`cooling-charging-44`** · confirmed · [doc] — The kit's README recommends USB for the bench ("use USB rather than Wi-Fi"; "the connection (USB, not Wi-Fi) and the charger state") and says wireless debugging "also works". A USB cable to a PC is not a 25 W PPS charger, so with it Samsung's bypass cannot engage and the battery charges; a bypass-charging arm needs wireless debugging. […]  
  *Source:* kit/README.md ; kit/f7kit/thermal.py ; kit/f7kit/bench.py (repository, 2026-12-02)
- **`cooling-charging-45`** · corrected · [inferred] — Unmeasured hypothesis: nobody has measured a cooler on a Fold 7. The only clean worst-loop measurements found are single runs of one clip-on cooler on other phones (pokde, October 2024): x1.43 on a Galaxy S24 FE (Exynos) that fell to 48.6% bare, and x1.13 and x1.03 on two iPhones that held about 70%. […]  
  *Source:* <https://www.trustedreviews.com/reviews/asus-rog-phone-9-pro-edition> ; <https://hothardware.com/reviews/asus-rog-phone-9-pro-review?page=2> ; <https://pokde.net/review/cooler-master-cryo-phone-cooler-review> (2024-11-19 ; 2024-11-25 ; 2024-10-11)
- **`cooling-charging-46`** · corrected · [inferred] — Inferred, not measured on any Samsung phone: the two readable tests put the cost of charging while playing at 0 to 5%. OnePlus 13, bypass vs charging: +4.8% average fps and 1 °C lower maximum, but the same 80 fps floor (Techibee, single runs, bypass only partly active). […]  
  *Source:* <https://techibee.in/oneplus-bypass-charging-real-test-does-it-really-improve-gaming-performance/> ; <https://pokde.net/review/cooler-master-cryo-phone-cooler-review> (2025-05-21 ; 2024-10-11)


## Gap-fill round

### The Fold 7's sustained power budget in watts

Notes: [notes/gap-power-budget.md](notes/gap-power-budget.md) · fact-check, with the full corrected statements and 14 further findings: [notes/verification/gap-power-budget.verify.md](notes/verification/gap-power-budget.verify.md). 48 claims in the notes, 12 marked decisive.

- **`power-budget-03`** · confirmed · [F7] — MyDrivers (快科技), 22 July 2025: a Galaxy Z Fold 7 (12 GB / 512 GB, One UI 8) in a 25 °C office, measured with PerfDog in Wi-Fi mode (cable out, so whole-phone battery power), RAM extension off, one match per game. Honor of Kings at top quality averaged 60 FPS at about 2.37 W; hottest point on the back afterwards 40.3 °C. […]  
  *Source:* <https://m.mydrivers.com/newsview/1063364_all.html> (2025-07-22 (date from the Sina Finance mirror URL))
- **`power-budget-06`** · confirmed · [F7] — 163.com (NetEase), 22 July 2025: a Galaxy Z Fold 7 (12 GB / 512 GB) ran Genshin Impact at the in-game High preset with the 60 fps limit in a 29 °C room without cooling. The 15-minute run averaged 59.9 fps and reached 39.4 °C; a 30-minute run from cold averaged 59.9 fps at 39 °C. […]  
  *Source:* <https://www.163.com/dy/article/K52MUL9G05168I5S.html> (2025-07-22)
- **`power-budget-07`** · corrected · [8E] — Notebookcheck's 'Load' readings for same-chip Samsung phones: Galaxy S25 Ultra 13.81 W average / 16.69 W maximum (2025-02-28), S25 Edge 14.72 / 16.57 W (2025-06-24), S25 13.33 / 16.38 W (2025-03-28); database mean for the chip 14.1 W (13.3-14.7, n=4) / 16.5 W (16.4-16.7, n=4). […]  
  *Source:* <https://www.notebookcheck.net/Samsung-Galaxy-S25-Ultra-review-The-AI-phone-relies-fully-on-artificial-intelligence-and-small-hardware-upgrades.968346.0.html> ; <https://www.notebookcheck.net/A-5-8-millimeter-thin-endurance-marvel-Samsung-Galaxy-S25-Edge-smartphone-review.1042425.0.html> ; <https://www.notebookcheck.net/Samsung-Galaxy-S25-review-The-star-among-compact-smartphones-is-losing-ground.989246.0.html> (2025-02-28 ; 2025-06-24 ; 2025-03-28)
- **`power-budget-11`** · corrected · [inferred] — Derived, not measured: battery energy (typical mAh x an assumed 3.88 V) divided by Notebookcheck's 'Load (maximum brightness)' runtime under the Burnout Benchmark gives a run-average battery draw of about 5.2 W for the Galaxy S25 Ultra (3 h 43 min […]  
  *Source:* <https://www.notebookcheck.net/Samsung-Galaxy-S25-Ultra-review-The-AI-phone-relies-fully-on-artificial-intelligence-and-small-hardware-upgrades.968346.0.html> ; <https://www.ifixit.com/products/samsung-galaxy-s25-ultra-battery> (2025 ; read 2026-12-02)
- **`power-budget-20`** · corrected · [inferred] — Nobody has measured what a Galaxy Z Fold 7 can shed. Estimate (inferred): a bare Fold 7 at about 22 °C sustains roughly 3 to 6 W of whole-phone battery power; plan on about 4 W until the owner's own run gives a number. […]  
  *Source:* notes/gap-power-budget.md (2026-12-02)
- **`power-budget-25`** · corrected · [8E] — Galaxy S25 Ultra at the games' 60 fps limit, two testers. Dame Tech as reported by Notebookcheck (2025-02-06; tool, brightness, duration and room not stated): Genshin Impact 59.9 fps at 5.9 W and 43 °C, Honkai: Star Rail 59.2 fps at 5.6 W, Zenless Zone Zero 59 fps at 6.5 W, Wuthering Waves 59.2 fps at 7.2 W […]  
  *Source:* <https://www.notebookcheck.net/Apple-iPhone-16-Pro-Max-outshines-Galaxy-S25-Ultra-in-gaming-efficiency-and-thermals-with-Wuthering-Waves-and-Genshin-Impact.957565.0.html> (2025-02-06)
- **`power-budget-31`** · corrected · [inferred] — Energy allowance per frame = (budget - base) / frame rate (inferred). With a base of about 1.2 W (Fold 7 web surfing at about 150 cd/m² on 2025 firmware) a 30 fps game may spend about 60 mJ per frame at a 3 W budget, 93 mJ at 4 W, 110 mJ at 4.5 W and 160 mJ at 6 W; at 4.5 W the allowance is 165 mJ at 20 fps and 55 mJ at 60 fps. […]  
  *Source:* notes/gap-power-budget.md (2026-12-02)
- **`power-budget-32`** · confirmed · [other] — Wccftech, 4 April 2026 (update): in ETA Prime's test of a REDMAGIC 11 Pro Golden Saga (Snapdragon 8 Elite Gen 5, Adreno 840, 24 GB, liquid cooling) running Resident Evil Requiem at 80-90 FPS in GameHub, the overlay showed a 48.3 W peak; GameHub 'doubled the displayed wattage' and the peak was 24.1 W. […]  
  *Source:* <https://wccftech.com/snapdragon-8-elite-gen-5-aaa-pc-games-emulation-at-massive-power-draw/> (2026-04-04 (with update))
- **`power-budget-34`** · corrected · [inferred] — One prime core of the Snapdragon 8 Elite at its top clock drew about 6.9 W in Geekbench 6 single-core (AiFei via Notebookcheck, 2024-10-23: 'almost 5% more' than the Apple A18 Pro's 6.6 W; standard 8 Elite; measurement point not stated), and all cores 16.5 to 17 W (Geekerwan). […]  
  *Source:* <https://www.notebookcheck.net/Snapdragon-8-Elite-fails-to-match-A18-Pro-in-CPU-efficiency-Dimensity-9400-lags-even-further-behind.906617.0.html> ; notes/gtav-measurements.md (2024-10-23)
- **`power-budget-35`** · corrected · [inferred] — A scene that keeps the Adreno 830 nearly saturated is unlikely to hold 30 fps on a bare Fold 7 (inferred). Measured on a Fold 7: after 20 loops of a 3DMark stress test the GPU delivers 45 to 58% of its cold frame rate (Notebookcheck 51.5% and 57.8%, HotHardware 45.4%). […]  
  *Source:* <https://www.notebookcheck.net/Samsung-Galaxy-S25-Ultra-review-The-AI-phone-relies-fully-on-artificial-intelligence-and-small-hardware-upgrades.968346.0.html> ; notes/ocarina-measurements.md (2025-02-28)
- **`power-budget-44`** · confirmed · [doc] — The kit's power_w is the absolute value of the battery's net current times its voltage (bench.py line 56; thermal.py lines 91-98), so it equals the phone's draw only when nothing feeds the phone. Over USB, which the README steers to (lines 45 and 142), the cable's input is subtracted, and charging and discharging look alike. […]  
  *Source:* kit/f7kit/bench.py ; kit/f7kit/thermal.py ; kit/README.md (repository, 2026-12-02)
- **`power-budget-48`** · corrected · [inferred] — Untested rule of thumb from a one-time-constant heat model (400 s assumed): unplugged, take mean power over minutes 2 to 5 of a capped run and compare it with the phone's budget B. At or below 0.9 B it should hold 30 minutes; 0.9 to 1.25 B is marginal; above 1.25 B expect throttling within roughly 10 minutes. […]  
  *Source:* notes/gap-power-budget.md (2026-12-02)


## Cross-cutting

### Frame generation and upscaling

Notes: [notes/cross-framegen-upscaling.md](notes/cross-framegen-upscaling.md) · fact-check, with the full corrected statements and 13 further findings: [notes/verification/cross-framegen-upscaling.verify.md](notes/verification/cross-framegen-upscaling.verify.md). 51 claims in the notes, 12 marked decisive.

- **`framegen-upscaling-01`** · confirmed · [doc] — As of 2 December 2026 the only frame generator shipped in Banana Native is Lossless Scaling's LSFG. It is off by default and works only with the user's own Lossless.dll, which is never in the repository or the APK. Choices: 2x, 3x or 4x, or a target of 60 / 90 / 120 fps. […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/docs/players/features.md> (android branch, read 2026-12-02)
- **`framegen-upscaling-04`** · confirmed · [inferred] — Inferred from the two pull requests and the wiki: neither DLL-free generator can be used for Ocarina on an Adreno 830 today. PR #572 (Native FG, open on 2 Dec 2026, targets the android branch) works only for games on the DLSS stand-in that have a validated profile […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/572> (2026-11-22 to 2026-12-02)
- **`framegen-upscaling-10`** · corrected · [report] — An open, unmerged pull request (Banana Native PR #703, commit 'clamp ADPF target to frame-generated output period', 27 Nov 2026, by a first-time contributor) states that with 2x frame generation on a 30 fps game, leaving the ADPF target work duration at the game's 33.33 ms made 'Android 16/17 PowerHAL / compositor pacing daemons (e.g. […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/703> (2026-11-27)
- **`framegen-upscaling-11`** · confirmed · [other] — LSFG's own GPU time in Banana Native, from PR #518 (merged into the android branch on 21 Nov 2026), on an AYN Thor (Snapdragon 8 Gen 2, Adreno 740, 12 GB, Android 13) in Donkey Kong Bananza at 1920x1080 with motion estimation at 50 % and the performance shader set, in runs of about 3.5 minutes […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/518> (merged 2026-11-21)
- **`framegen-upscaling-14`** · corrected · [other] — Issue #626 (a player's logs, 23 Nov 2026): Ocarina on an AYN Thor (Adreno 740, 16 GB, Android 13), Banana Native 0.3.51, custom Turnip Gen8 V32, in the Spirit Temple, with a 30 fps limit plus LSFG (multiplier 2, target 60) and non-default settings (DM_GRAPHICS_SCALE=2, DM_VK_NDSR=2, DM_OOT_FPS_UNLOCK=1, vegetation off). […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/626> (2026-11-23)
- **`framegen-upscaling-17`** · corrected · [doc] — Ocarina's frame step in Banana Native holds whole vsyncs: 1, 2 or 3 vsyncs a frame, which is 60, 30 or 20 fps on a 60 Hz panel; frame limits of 45 and 40 run at 30, and 20 runs at 3 vsyncs. No 15 fps (4-vsync) step is documented: below 20 the limiter simply waits. […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md> (android branch, entries dated 2026-11-10 to 2026-11-26)
- **`framegen-upscaling-18`** · corrected · [8E] — On an AYN Odin 3 (Snapdragon 8 Elite, Adreno 830; a handheld with active cooling, so an upper bound for a bare Fold 7) with Qualcomm's system driver, standing still in Kokiri Forest with a warm shader cache at launcher defaults (Performance preset, 1280x720 window and 960x540 scene, Full vegetation off, 60 fps cap), a Banana Native test […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/src/branch/android/dm/games/0400486024DEC000/README.md> (2026-11-26)
- **`framegen-upscaling-20`** · confirmed · [other] — Resolution barely moves Ocarina's GPU time in the one spot measured: on an Adreno 840 phone with Qualcomm driver 842.44 on a Kokiri Forest path (12 Nov 2026, phone below 45 C at start), Quality took 42.7 ms a frame (22 fps), Performance 39.0 ms (24.4 fps, 8.7 % less), Max performance 37.2 ms (25.6 fps, 12.9 % less […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Getting-Higher-FPS> (measured 2026-11-12; page edited 2026-11-16)
- **`framegen-upscaling-30`** · corrected · [doc] — GameNative PR #2220 (merged 22 Oct 2026, shipped the same day in v1.4.0-prerelease, whose notes say 'Added gamescope as default renderer') makes gamescope the default display server for new containers only: existing containers stay on X11, and it is offered only on bionic containers whose Proton build supports Wayland. […]  
  *Source:* <https://github.com/utkarshdalal/GameNative/pull/2220> (2026-10-22)
- **`framegen-upscaling-31`** · corrected · [doc] — GameNative PR #2484 (merged 22 Nov 2026, in v1.4.1 of 25 Nov 2026) fixed gamescope dropping the user's FPS cap whenever LSFG was armed: the app sent cap 0, so the game was paced at refresh divided by the multiplier instead (logged on a Retroid Pocket Nova as acquire=30 at x2). […]  
  *Source:* <https://github.com/utkarshdalal/GameNative/pull/2484> (merged 2026-11-22; v1.4.1 released 2026-11-25)
- **`framegen-upscaling-35`** · confirmed · [vendor] — Lossless Scaling's own LSFG 3 notes (losslessscaling.com, published 10 Jan 2025, modified 25 Mar 2025; PC guidance given alongside the unlocked multiplier): 'A minimum of 30 FPS is required (40 FPS or higher is preferred, with 60 FPS being ideal) at 1080p', and locking the game's frame rate is recommended because it avoids 100 % GPU load […]  
  *Source:* <https://losslessscaling.com/lsfg-3/> (2025-01-10, modified 2025-03-25)
- **`framegen-upscaling-43`** · confirmed · [inferred] — A frame count taken from SurfaceFlinger includes generated frames (inferred): Banana Native PR #572 read 60.0 frames a second, every gap 16.7 ms, from SurfaceFlinger --latency for a 30 fps game with 2x generation (AYN Thor, 60 Hz display, 22 Nov 2026); Banana's overlay shows '<game>-><presented> fps' and 'LSFG' when generation is on […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/572> (2026-11-22)

### Memory and process stability

Notes: [notes/cross-memory-stability.md](notes/cross-memory-stability.md) · fact-check, with the full corrected statements and 15 further findings: [notes/verification/cross-memory-stability.verify.md](notes/verification/cross-memory-stability.verify.md). 42 claims in the notes, 12 marked decisive.

- **`memory-stability-02`** · confirmed · [doc] — Among released Banana Native builds, the lower memory caps for Ocarina on 12 GB phones exist only in the preview line: v0.3.52-preview (23 Nov 2026) lists 'lower memory caps for Ocarina of Time on 12 GB phones' (PR #524, still open against the development branch on 2 Dec 2026), and v0.3.55-preview (28 Nov 2026) is that line plus the […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases> (2026-11-23 and 2026-11-28 (log line in issue #698: 2026-11-27))
- **`memory-stability-04`** · confirmed · [other] — On a 12 GB AYN Odin 2 (Snapdragon 8 Gen 2, Adreno 740, 11 GiB MemTotal, Android 13, Turnip Mesa 27.0.0-devel), Ocarina was ended by lmkd 1.5-2 minutes after reaching Lon Lon Ranch, 15-21 minutes into a run, in 6 of 7 runs on one route from one save (Banana Native PR #700, 27 Nov 2026). […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/700> (2026-11-27)
- **`memory-stability-05`** · corrected · [other] — With DM_VK_IMG_PARK=30, DM_VK_IMG_GPU_AVAIL_MB=1536, DM_VK_IMG_SUPERSEDE=1, DM_VK_IMG_HOLD=1 and DM_VK_IMG_UPDATE_MS=500 (plus DM_VK_IMG_DEFICIT=1 and DM_VK_IMG_AGE=1800), 2 of 2 runs passed Lon Lon Ranch on the same 12 GB AYN Odin 2 (Adreno 740, Turnip) and were quit by the player at 21 and 15.5 minutes […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/700> (2026-11-27)
- **`memory-stability-08`** · confirmed · [8E] — On Banana Native's development branch (in no release as of 2 Dec 2026), DM_VK_HOSTMEM_ARENA (needs a restart; default 1 on Qualcomm's driver, 0 elsewhere) serves the driver's 64 KiB-1 MiB host blocks from one reserved 8 GiB address range instead of one map plus guard maps each. […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/memory.md> (2026-11-27 to 2026-12-01)
- **`memory-stability-10`** · corrected · [8E] — A Galaxy S25 (SM-S931W, Adreno 830, Qualcomm system driver) on Android 17 (SDK 37) with Banana Native 0.3.25 produced two Ocarina logs on 15 Nov 2026. The first reached 57,807 maps 'of 65530' (about 88 %) and then aborted (SIGABRT, std::bad_alloc), with the 60 fps unlock on and no frame cap. […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/338> (2026-11-15 (logs); issue updated 2026-12-01)
- **`memory-stability-12`** · confirmed · [other] — One report (Banana Native issue #698, 26-27 Nov 2026): on a 16 GB Xiaomi Poco F9 Ultra (Snapdragon 8 Elite Gen 5, Adreno 840, MemTotal 15,035 MiB, Android 16, v0.3.53-preview, Qualcomm driver build 891.14 loaded as a custom driver, RAM saver Strong, 30 fps cap, frame generation off) Ocarina ran at a locked 30 fps in Kokiri Forest, then […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/698> (2026-11-27)
- **`memory-stability-17`** · confirmed · [8E] — Low free memory causes stutter before any kill (Banana Native docs; Galaxy S25, Adreno 830, Turnip Gen8 V39-patched, Ocarina from the title, 60-80 s runs): while several long driver compiles ran at once and held about 4.1 GB, free memory fell under 1 GB and the game's own code and shader library faulted in from storage again, up to 2,500 […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/memory.md> (Undated entry (v0.2.x-0.3.x era))
- **`memory-stability-20`** · confirmed · [doc] — Android 17's Memory Limiter (AOSP documentation, read 2 Dec 2026) sets platform limits per RAM tier on the app's UID, so all of an app's processes share them. 12 GB tier (MemTotal 9,216 to under 14,336 MiB): 8,192 MiB when the app has a visible process, 4,096 MiB otherwise, 4,096 MiB of swap per process. […]  
  *Source:* <https://source.android.com/docs/core/perf/memory-limiter> (Undated; read 2026-12-02)
- **`memory-stability-22`** · confirmed · [doc] — Whether a phone enforces the Android 17 memory limits is device-specific and can be read without root: 'adb shell am memory-limiter status' prints limits, killing, memHigh, memMax and swapMax ('status version' prints 2 when enabled, 0 when disabled), and 'am memory-limiter ignore <uid>' lifts it for one app for testing. […]  
  *Source:* <https://developer.android.com/about/versions/17/behavior-changes-all> (Undated; read 2026-12-02)
- **`memory-stability-25`** · confirmed · [other] — On a 12 GB AYN Thor (Snapdragon 8 Gen 2, 11.2 GB usable plus 4 GB zram, Android 13) in DroidDeck 0.7.0 Preview (not GameNative; DroidDeck runs the Steam client alongside the game), GTA V Legacy (Steam) never got past the Rockstar Games Launcher sign-in in 7 of 7 attempts on 11 Nov 2026. […]  
  *Source:* <https://github.com/Droid-Deck/DroidDeck/issues/2471> (2026-11-11)
- **`memory-stability-27`** · confirmed · [other] — On a Xiaomi 17T Pro (Dimensity 9500, Mali-G1 Ultra without native BCn, Android 16; RAM size not stated) with an own build of GameNative 1.3.0, GTA V Legacy (Steam) needed a DXVK memory budget: without a working dxgi.maxDeviceMemory, GPU memory grew to 5.4 GB and the game died after about 8 minutes. […]  
  *Source:* <https://github.com/utkarshdalal/GameNative/discussions/2173> (About 2026-10-17 (date not shown; its PR #2170 was opened that day))
- **`memory-stability-32`** · confirmed · [doc] — In AOSP source (main branch, read 2 Dec 2026) the Developer options switch 'Disable child process restrictions' sets the flag settings_enable_monitor_phantom_procs (default true). The flag is in PERSISTENT_FLAGS, so it is stored as the system property persist.sys.fflag.override.settings_enable_monitor_phantom_procs and survives a reboot. […]  
  *Source:* <https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/java/android/util/FeatureFlagUtils.java> (main branch, read 2026-12-02)

### Frame pacing and measurement

Notes: [notes/cross-pacing-measurement.md](notes/cross-pacing-measurement.md) · fact-check, with the full corrected statements and 15 further findings: [notes/verification/cross-pacing-measurement.verify.md](notes/verification/cross-pacing-measurement.verify.md). 63 claims in the notes, 12 marked decisive.

- **`pacing-measurement-06`** · corrected · [inferred] — Own proposal of this study, not a standard (no source defines it). At a 30 fps cap, judge the game's SurfaceFlinger layer per minute for minutes 2-30 with frame generation off and gaps over 1 s counted apart; a frame is late when its present-to-present interval is over 37.5 ms (33.3 ms plus half a 120 Hz refresh). […]  
  *Source:* <https://developer.android.com/games/optimize/vitals/slow-session> (2 Dec 2026)
- **`pacing-measurement-18`** · corrected · [doc] — Android 13 and later have an OS-level per-app FPS cap (the Game Mode intervention 'FPS throttling'). SurfaceFlinger enforces it by latching the app's buffers only on vsyncs in phase with the cap, so it works for divisors of the display's refresh rate; Google lists 120, 60, 40 and 30 FPS for 120 Hz displays. […]  
  *Source:* <https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/app/GameManagerShellCommand.java> (AOSP main and developer.android.com, read 2 Dec 2026)
- **`pacing-measurement-27`** · corrected · [doc] — Under GameNative's gamescope renderer a frame-rate cap is enforced by a gate at swapchain acquire in GameNative's Vulkan shim, timed on the display's real vblank grid, not by gamescope's divisor limiter (payload 20261103.1, PR #2327, merged 3 Nov 2026). […]  
  *Source:* <https://github.com/utkarshdalal/GameNative/pull/2484> (PR merged 22 Nov 2026; commit texts from 3 Nov 2026 onward)
- **`pacing-measurement-30`** · corrected · [inferred] — Inferred, not tested on a phone: GTA V (Legacy) has a VSync 'Half Refresh Rate' option (PCGamingWiki, page dated 27 Nov 2026). DXVK turns a sync interval of 2 into a frame limit at the display mode's refresh rate divided by 2 (DXVK master, read 2 Dec 2026), and GameNative's gamescope session advertises the Android display's current […]  
  *Source:* <https://www.pcgamingwiki.com/wiki/Grand_Theft_Auto_V> (wiki page dated 27 Nov 2026)
- **`pacing-measurement-31`** · corrected · [inferred] — Recommendation (inferred, untested on a Fold 7): in GTA V set VSync Off and cap with GameNative's frame limiter at 40, or 30 if 40 does not hold, on the gamescope renderer in v1.4.0 or newer (v1.4.1 of 25 Nov 2026 is current; its extra fps-limit fix only matters with frame generation on). […]  
  *Source:* <https://github.com/utkarshdalal/GameNative/pull/2484> (2 Dec 2026)
- **`pacing-measurement-32`** · corrected · [inferred] — Arithmetic (inferred): on a panel running at 120 Hz (8.33 ms per refresh) with a limiter on the vblank grid, a frame that misses by one refresh is 33.3 ms (30 fps) at a 40 cap and 41.7 ms (24 fps) at a 30 cap. […]  
  *Source:* <https://developer.android.com/games/optimize/adpf/gamemode/fps-throttling> (2 Dec 2026)
- **`pacing-measurement-33`** · confirmed · [doc] — In Banana Native, Ocarina (v131072) takes its frame limit as the frame step's cap: 60, 30 or 20 fps (1, 2 or 3 vsyncs of 1/60 s per frame); a chosen 45 or 40 is held at 30 at full game speed. The Frame rate cap list for this game is 60 / 45 / 40 / 30 / 20 fps; 15 is not in it. […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/frame-rate.md> (branch android read 2 Dec 2026; wiki Settings-Performance 22 Nov 2026)
- **`pacing-measurement-35`** · corrected · [inferred] — Banana Native's frame step counts a frame as late when it runs more than 1.7 ms (FSTEP_LATE, about 0.1 vsync) past its hold, and raises the hold after three late frames in a row only if the last 30 frames (FSTEP_RUN), leaving out the longest, are late on average; its own example is steady 18.7 ms frames going from 60 to 30 fps. […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/frame-rate.md> (branch android, read 2 Dec 2026)
- **`pacing-measurement-38`** · confirmed · [8E] — On an AYN Odin 3 (Snapdragon 8 Elite, Adreno 830, an actively cooled handheld; Qualcomm system driver v800.72), Ocarina in Banana Native started play at 20 fps in 1 of 6 starts after a menu, because the system had lowered the GPU's top clock in the menu and kept it low. […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/frame-rate.md> (branch android, read 2 Dec 2026; wiki 22 Nov 2026)
- **`pacing-measurement-43`** · confirmed · [doc] — Banana Native has its own measurement sources: an overlay (frame rate and frame time, throttle dot, GPU time per frame, CPU clock caps, battery temperature and level, memory); 'frame step:' log lines for hold changes and probes […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/frame-rate.md> (branch android, read 2 Dec 2026; wiki 22 Nov 2026)
- **`pacing-measurement-47`** · corrected · [other] — With frame generation on, presented frames differ from game frames, so SurfaceFlinger counts cannot prove a floor. Evidence in Banana Native's frame-rate reference: (1) Honor PNM-N49 (Adreno 840, Android 17), Ocarina, 10 Nov 2026, in a state since fixed […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/frame-rate.md> (runs of 10 Nov 2026 and later)
- **`pacing-measurement-51`** · confirmed · [doc] — 'adb shell dumpsys SurfaceFlinger --timestats -clear -enable', then '-dump', then '-disable' gives, per layer, totalFrames, averageFPS and a presentToPresent histogram (buckets of 1 ms up to 34 ms, 2 ms up to 50 ms, 4 ms up to 150 ms and 50 ms up to 1000 ms in Google's example output). […]  
  *Source:* <https://developer.android.com/games/optimize/vitals/slow-session> (undated, read 2 Dec 2026)

### Android 17 / One UI 9 platform

Notes: [notes/cross-android17-platform.md](notes/cross-android17-platform.md) · fact-check, with the full corrected statements and 13 further findings: [notes/verification/cross-android17-platform.verify.md](notes/verification/cross-android17-platform.verify.md). 42 claims in the notes, 12 marked decisive.

- **`android17-platform-02`** · confirmed · [doc] — On 2 Dec 2026 the newest SM-F966U1 build is still F966U1UESECZK2 (Android 17, November 2026 patch, bootloader binary 14; dated 2026-11-07 on samdb) in all 21 regions the index lists, and no December build is listed. Samsung's bulletin page tops out at SMR-NOV-2026 (revised on 2 Dec 2026) with no SMR-DEC-2026 entry. […]  
  *Source:* <https://samdb.org/model/SM-F966U1> ; <https://security.samsungmobile.com/securityUpdate.smsb> ; <https://www.sammyfans.com/2026/11/29/samsung-galaxy-s26-gets-a-new-november-stability-update/> (read 2026-12-02; article 2026-11-29)
- **`android17-platform-03`** · confirmed · [vendor] — Carrier twin SM-F966U (Verizon): System Update 17 on 22 Oct 2026 (CP2A.260605.016.F966USQSDCZJ1, October 2026 patch), System Update 18 on 5 Nov 2026 (CP2A.260605.016.F966USQUDCZJB, October 2026 patch, 'provides performance improvements for your device', no detail given), System Update 19 on 17 Nov 2026 (CP2A.260605.016.F966USQSECZK2, […]  
  *Source:* <https://www.verizon.com/support/samsung-galaxy-z-fold7-update/> (2026-11-17)
- **`android17-platform-04`** · confirmed · [vendor] — One UI 9.0 for the Fold 7 is built on the first Android 17 release, not a quarterly release: Verizon lists the SM-F966U builds CZJ1, CZJB and CZK2 as CP2A.260605.016.F966USQ..., and AOSP's build table maps CP2A.260605.016 to android-17.0.0_r1 (API level 37, security patch level 2026-06-05), while the QPR2 line carries CP4A […]  
  *Source:* <https://www.verizon.com/support/samsung-galaxy-z-fold7-update/> (2026-11-17)
- **`android17-platform-05`** · confirmed · [doc] — The bootloader binary of SM-F966U1 rose from 12 (August and September builds) to 13 (October: CZJ1, CZJB) to 14 (November: CZK2), per the samdb firmware index. samdb states that a phone on binary 14 rejects builds with a lower binary in Odin ('SW REV CHECK FAIL'), and Samsung's Knox documentation says that once the rollback-prevention […]  
  *Source:* <https://samdb.org/model/SM-F966U1> (read 2026-12-02)
- **`android17-platform-09`** · confirmed · [report] — One UI 9.5 is Samsung's second One UI version based on Android 17 (SamMobile). Beta 1 opened on 18 Nov 2026 (Samsung's global newsroom date; its US newsroom says 17 Nov, per SammyFans) for the Galaxy S26 series only, in six markets including the US. Beta 2 followed on 2 Dec 2026, still Galaxy S26 only. […]  
  *Source:* <https://www.sammobile.com/news/samsung-one-ui-9-5-everything-to-know/> ; <https://www.sammyfans.com/2026/11/29/samsung-galaxy-s26-gets-a-new-november-stability-update/> (modified 2026-11-20 ; 2026-11-29)
- **`android17-platform-11`** · corrected · [doc] — Android 17 has a per-app Memory Limiter, but its numbers depend on the platform level and none is confirmed for One UI 9. AOSP's current documentation (undated, also covering API 37.2) and the android-17.0.0_r2 source (CP4A, QPR2 line) give […]  
  *Source:* <https://source.android.com/docs/core/perf/memory-limiter> (undated; read 2026-12-02)
- **`android17-platform-13`** · corrected · [doc] — adb without root can query and relax the Memory Limiter on a device that imposes limits (Google documents this for testing): `am memory-limiter status`, `ignore <uid>|all|none` and `manual <pid> <limit>|none`. In the android-17.0.0_r1 source (the Fold 7's base) `status` prints 'disabled' when the limiter is off, or 'enabled limits=... […]  
  *Source:* <https://developer.android.com/about/versions/17/behavior-changes-all> ; <https://source.android.com/docs/core/perf/memory-limiter> (read 2026-12-02)
- **`android17-platform-15`** · confirmed · [vendor] — Google's App Compat team told PPSSPP, in an e-mail quoted in issues opened on 9 Nov 2026, that PPSSPP v1.20.4 crashes on every launch (SIGILL, ILL_ILLOPC at libdl.so+0x1058, through liblinkernsbypass) on 'Upcoming Android 17 builds' on Pixel devices, and that 'The issue is not reproducible on Android 17 public builds yet.' Since then one […]  
  *Source:* <https://github.com/bylaws/libadrenotools/issues/26> ; <https://github.com/bylaws/liblinkernsbypass/issues/5> (2026-11-09)
- **`android17-platform-20`** · confirmed · [report] — A Galaxy S23+ owner on Android 17 reported in PPSSPP issue #23022 (10 Nov 2026): 'The custom drivers worked. There were no failures.' PPSSPP re-allowed custom drivers on Android 17 on 16 Nov 2026 (PR #23079), citing that report and a Poco F5 user on an Android 17 LineageOS ROM who had lost the option. […]  
  *Source:* <https://github.com/hrydgard/ppsspp/issues/23022> ; <https://github.com/hrydgard/ppsspp/pull/23079> (2026-11-10 ; 2026-11-16)
- **`android17-platform-21`** · confirmed · [doc] — Banana Native (android branch, read 2 Dec 2026) builds libadrenotools with liblinkernsbypass (Eden's 8ba23b42d7, linkernsbypass aa3975893d, still constructor-based) into a separate libnxadreno.so. […]  
  *Source:* <https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/search?q=linkernsbypass&mode=exact> (read 2026-12-02)
- **`android17-platform-28`** · confirmed · [doc] — Android 17 (API level 37) adds no new thermal, performance-hint, game-mode or sustained-performance API: its features page lists none, and the API 37 diff for android.os shows no change to PerformanceHintManager or PowerManager. […]  
  *Source:* <https://developer.android.com/about/versions/17/features> ; <https://android-developers.googleblog.com/2026/06/Android-17.html> ; <https://developer.android.com/games/optimize/adpf> (read 2026-12-02)
- **`android17-platform-33`** · confirmed · [vendor] — Samsung Auto Blocker blocks installs from sources other than Galaxy Store and Play Store, blocks updates of sideloaded apps while it is on, and 'Blocks commands by USB cable'. Samsung says it is on by default 'for Galaxy devices released with One UI 6.1.1'; the page does not name later devices. […]  
  *Source:* <https://www.samsung.com/sg/support/mobile-devices/protect-your-galaxy-device-with-the-new-auto-blocker-feature/> (2026-07-22)


## Claims the fact-check refuted or could not confirm

- **`adreno830-driver-mesh-24`** (refuted). *Researcher wrote:* A free hardware mesh path could save at most about a tenth of Hyrule Field's GPU time (about 3.5 ms of 35 ms), and less in practice. Mesh shading alone cannot lift outdoor scenes above 30 fps on this chip.  
  *Stands as:* In Hyrule Field with the grass drawn, the mesh fallback costs about 8 ms of a 35.6 ms GPU frame on Qualcomm 891.14 (22 %) and about 10.9 ms of 37.2 ms on Turnip V39, where switching the mesh draws off gave 26.3 ms and 30.0 fps (POCO F7 Ultra, Swap2-Native, 22 Nov 2026, one run or one frame per arm). That is more than the 3-5 ms the same note says 30 fps needs, so mesh work is a main part of the outdoor shortfall, not a tenth of it. How much a hardware mesh path would save on an Adreno 830 is unmeasured: no Qualcomm driver for this chip has one, on the Adreno 840 the hardware path was no faster than compute in Kokiri Forest (26-29 fps on both), and Turnip R3's in-driver path gained only 0.25 to 1.1 ms on an Odin 3. The measured lever is the grass level (None: 31.7 ms and 28.0 fps on 891.14).  
  *Why:* The 'tenth' (about 11 ms of 113-118 ms) comes from the 21 Nov draw-by-draw replays, which the note says 'rank draws: they are not live costs', taken on a capture that ran '30.0 fps live' before the 3D grass was drawn in Hyrule Field ('these fps are without it'). The live figures with the grass are 8.0 ms of 35.6 ms on 891.14, and on V39 'pulling draws 2.1 ms, task/mesh compute 6.9 ms, controller and pass breaks 1.9 ms'. The corrected sentence is my arithmetic on those figures plus Banana Native's Adreno 840 and R3 results.
- **`cooling-charging-03`** (not confirmed). *Researcher wrote:* On the same phone with the same cooler, another lab measured no meaningful change.  
  *Stands as:* Lead only, not re-opened in this check: HotHardware's ROG Phone 9 Pro review (page 2, November 2024) reports 82% stability in the 20-loop 3DMark Wild Life Stress Test in X-mode without the cooler and calls its Wild Life scores "a bit inconsistent" (seen as a search snippet of that page). The researcher's reading of an archive copy adds 84% with the AeroActive cooler and a temperature drop of "only a few degrees"; this check could not open the page to confirm those two points. Both runs are in the phone's X modes on a lighter test than Wild Life Extreme.  
  *Why:* hothardware.com returns HTTP 403 to the reader and is outside the session's allowed network; web.archive.org timed out on six attempts although the availability API confirms snapshot 20261117174404. Snippet confirms the 82% and "a bit inconsistent"; the 84% and the temperature remark were not seen.

## Further findings from the fact-checkers

While checking, the fact-checkers came across 220 things the researchers had missed, several of which the reports use (for example the 15-minute runs on a bare Galaxy S25 Edge, and the upstream fix for GTA V Enhanced). They are listed at the end of each fact-check file. They were found during checking and were not themselves re-checked by a second agent.
