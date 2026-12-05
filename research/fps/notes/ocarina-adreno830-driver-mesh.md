# Adreno 830 drivers on the Fold 7 and the mesh-shader problem: what sets Ocarina's GPU cost and what could change it

Angle: Adreno 830 drivers on the Galaxy Z Fold 7 (stock Qualcomm, custom Qualcomm, Turnip), the mesh-shader gap, custom-driver loading on Android 17, and what the driver side could still deliver.
Researched 2 December 2026. Every statement comes from a page opened in this session or a file in the repository. Nothing is from memory.
One measurement from a Galaxy Z Fold 7 was found (a driver-identity report, not a frame rate). No Ocarina frame rate measured on a Fold 7 exists anywhere I looked.

## Summary

1. The Fold 7's stock driver is now pinned down. A Galaxy Z Fold7 (SM-F966U, Android 17, 12 GB) reported Qualcomm "Driver Build: 0603ba43d2, Id52d3f334b, 1782110333", dated 22 June 2026, on 15 Nov 2026 (FauxVkDB report 2484). Galaxy S25 and S25 Ultra phones on Android 17 carry the same build, and their Banana Native logs give its numbers: driver version `0x80320040` (512.800.64), Vulkan 1.3.284, conformance 1.3.8.0. *Corrected 3 Dec 2026 ([STATE](../../STATE.md); chain D5.1):* that is One UI 9's driver on another owner's Fold 7 (SM-F966U). The owner's phone runs Android 16 with driver 512.800.39 (`0x80320027`), built in April 2025 [F7].
2. That build has no `VK_EXT_mesh_shader`, no working placed memory maps, no `VK_QCOM_queue_perf_hint` and no graphics pipeline libraries. It passes Banana Native's `0x80320000` gate, so the app's Recommended card should offer the system driver on a Fold 7.
3. No newer stock driver showed up. All ten stock builds seen on Adreno 830 phones (May 2025 to June 2026) report Vulkan 1.3.284, and S25 Ultra reports of 28 and 29 Nov 2026 still show the June build. I found no Qualcomm or Samsung driver release for this chip between September and December 2026.
4. Turnip now does advertise `VK_EXT_mesh_shader` on the Adreno 830 (StevenMXZ "Turnip v27.0.0-R3", 23 Nov 2026), by compute emulation inside the driver. It is still about 20 % behind Qualcomm's system driver in Kokiri Forest (46 ms against about 38 ms of GPU time).
5. Mesh shading is not the main cost outdoors. On Qualcomm's 891.14 driver the mesh fallback is 8.0 ms of a 35.6 ms GPU frame in Kokiri Forest and about a tenth of the replayed frame in Hyrule Field. *Corrected 3 Dec 2026 ([the fact-check](verification/ocarina-adreno830-driver-mesh.verify.md), claims 21 and 24; chain D3.20):* the 35.6 ms frame (frame 3271) is Hyrule Field with the grass drawn, on a POCO F7 Ultra on 22 Nov 2026 (Swap2-Native, Qualcomm 891.14). The mesh fallback is 8.0 ms of it (22 %), more than the 3–5 ms that 30 fps needs. The "tenth" came from replays that rank draws, made before the grass was drawn, not from live costs. On the Adreno 840, where Qualcomm's driver has real mesh shaders, Banana Native still routes mesh draws through compute because that was faster and drew correctly.
6. The outdoor gap on this chip is small but stubborn: Hyrule Field ran 25.6 fps (GPU 34.7 ms) on Qualcomm 891.14 and 22.5 fps (37.1 ms) on Turnip V39 on a POCO F7 Ultra. Swap2-Native wrote of its Kokiri profile (35.6 ms): "30 fps needs 3-5 ms off the GPU on either driver"; Hyrule Field needs about the same. *Corrected 3 Dec 2026 ([the fact-check](verification/ocarina-adreno830-driver-mesh.verify.md), claim 21; chain D3.20):* that 35.6 ms profile is of Hyrule Field with the grass drawn, not of Kokiri.
7. Scene resolution does not close it (540p to 360p: 34.8 to 31.4 ms). Grass off gave the most on the driver side of the ledger (25.6 to 28.0 fps).
8. Custom-driver loading on Android 17 is unsettled. The linker-bypass crash is real on upcoming Android 17 builds, not on the public ones yet; the upstream libadrenotools fix is still a draft. Banana Native loads custom drivers through its own copy of libadrenotools and documents no fix. Samsung S25 phones on Android 17 did load Turnip, but one S25 log shows a picked Qualcomm 842.8 driver silently replaced by the system driver.
9. Banana Native's documents disagree with each other on the Qualcomm custom driver: the game page recommends System, the wiki and the download list mark Qualcomm 891.14 "(recommended)". No measured comparison of 891.14 against the system driver for this game on an Adreno 830 exists.
10. Nothing on the driver horizon is likely to lift Hyrule Field above 30 fps on a Fold 7 in the next months. The realistic driver choice is the system driver, with one cheap experiment (891.14 or 891.17) whose result is unknown.

## Claims

Grades: measured-fold7, measured-fold7-other, measured-same-soc, measured-other-device, read-in-source-or-docs, vendor-statement, community-report, inferred, unverified-lead.
Short names for sources are expanded in "Sources" at the end. BN = Banana Native. FVK = FauxVkDB.

| id | statement | value | grade | source | source date | device and conditions |
|---|---|---|---|---|---|---|
| adreno830-driver-mesh-01 | A Galaxy Z Fold7 on Android 17 reported the stock driver "Driver Build: 0603ba43d2, Id52d3f334b, 1782110333", "Date: 06/22/26", "Compiler Version: E031.47.18.56". | build of 22 Jun 2026 | measured-fold7-other | FVK report 2484; FVK device page samsung-sm-f966u | 2026-11-15 | SM-F966U (US carrier model, not U1), Android 17, 10.8 GB reported (a 12 GB phone), attested locked device |
| adreno830-driver-mesh-02 | The same build string runs on Galaxy S25 (SM-S931W) and S25 Ultra (SM-S938U) on Android 17, where BN logs give driver version `0x80320040`, "Vulkan 1.3.284", "conformance 1.3.8.0", driver ID 8. | 0x80320040 = 512.800.64; Vulkan 1.3.284 | measured-same-soc | BN issue 183 (log); BN issue 375 (digest) | Nov 2026 (app 0.3.13); 2026-11-16 | SM-S931W Android 17 (SDK 37); SM-S938U Android 17; system driver |
| adreno830-driver-mesh-03 | So the Fold 7's One UI 9 driver is 512.800.64 (`0x80320040`): the earlier guess is confirmed through an identical build string. The version packing (10 bits major, 10 bits minor, 12 bits patch) is checked against BN's own pairs `0x8034a02c` = "Qualcomm 842.44" and `0x8037b00e` = 891.14. | 512.800.64 | inferred | from claims 01 and 02; BN README; BN rendering.md | 2026-11-15 | Fold 7 SM-F966U; SM-F966U1 not reported anywhere |
| adreno830-driver-mesh-04 | This build has no mesh shaders, no advertised or working placed maps, no `VK_QCOM_queue_perf_hint`, and no graphics pipeline libraries. BN runs on it through an exported-memory alias. | 4 features absent | measured-same-soc | BN issue 183 (log lines); FVK driver page d2a62324160c6858 | Nov 2026; 2026-11-29 | SM-S931W Android 17; FVK: 171 extensions, "Not advertised: ... VK_EXT_mesh_shader" |
| adreno830-driver-mesh-05 | BN recommends the system driver for Ocarina only from `driver.version` `0x80320000`; "Known good: Adreno 830 with `0x80320040`". The Fold 7's build passes the gate, so the Recommended card should pick System, Performance and Full vegetation off. | gate 0x80320000 | inferred | BN game note (driver gate); claims 01 to 03 | 2026-11-12 | gate read in docs; the Fold 7 outcome is inferred |
| adreno830-driver-mesh-06 | All ten stock driver builds seen on Adreno 830 phones report Vulkan 1.3.284. The newest anywhere is Samsung's 22 Jun 2026 build; S25 Ultra reports of 28 and 29 Nov 2026 still carry it. | 10 builds, 2025-05-02 to 2026-06-22 | measured-same-soc; measured-fold7-other (FauxVkDB, an SM-F966U) | FVK GPU page 5143-44050001; FVK driver page | 2026-11-29 | 11 reports on the Samsung build (Fold7, S25, S25 Ultra x3 variants) |
| adreno830-driver-mesh-07 | Samsung's Android 16 firmware for the S25 family carried an older build (f61dec9117, 26 Mar 2026, 165 extensions); the Android 17 build has 171 extensions and the same Vulkan 1.3.284. The One UI 9 update changed the build but not the mesh or placed-map situation. | 165 to 171 extensions | measured-same-soc | FVK GPU page; BN issue 264 (digest) | 2026-10-16; 2026-11-14 | S25, S25+, S25 Ultra on Android 16; SM-S931B log |
| adreno830-driver-mesh-08 | The AYN Odin 3's system driver is `0x80320048` (512.800.72, Android 15, Vulkan 1.3.284). Earlier reports wrote "512.800.48", which is the hexadecimal patch field read as decimal. | 512.800.72 | read-in-source-or-docs | BN rendering.md; BN game note | 2026-11-11; 2026-11-23 | AYN Odin 3, Adreno 830, Android 15 |
| adreno830-driver-mesh-09 | No official Qualcomm or Samsung Adreno 830 driver release, Play-delivered driver or Galaxy Store driver package was found for September to December 2026. The only newer Qualcomm drivers are community-extracted: 891.7 (5 Oct), 891.11 (23 Oct, "extracted from Xiaomi sources"), 891.14 (6 Nov), 891.17 (24 Nov). | 891.17 newest | read-in-source-or-docs | SMX releases; two web searches | 2026-11-24 | none; absence of an official release is a search result, not a proof |
| adreno830-driver-mesh-10 | Qualcomm 891.14 loaded on an Adreno 830 reports Vulkan 1.3.351 and version `0x8037b00e`, built 12 Oct 2026, 189 extensions, and still has no `VK_EXT_mesh_shader` there: "Both ICDs lack `VK_EXT_mesh_shader` on this device". | Vulkan 1.3.351; no mesh shaders | measured-same-soc | BN rendering.md; BN game note; FVK GPU page | 2026-11-11; 2026-11-14 | AYN Odin 3 (Android 15); OnePlus 13 on FVK |
| adreno830-driver-mesh-11 | A user issue claims 891.14 contains a complete mesh pipeline that a chip-ID check switches off on the Adreno 830. It was written "with the help of Google Gemini" from binary strings and has no maintainer confirmation. | none | community-report | SMX issue 8 | 2026-11-25 | Galaxy S25; not verified by anyone |
| adreno830-driver-mesh-12 | Qualcomm is reported to plan better PC-game emulation support in its official drivers; the article says it is "unclear whether these improvements will require" the next chip generation or reach existing devices. | no date, no device list | community-report | Android Authority (citing a Geekerwan video) | 2026-09-23 | reported on a Snapdragon 8 Elite Gen 6 series phone |
| adreno830-driver-mesh-13 | "Turnip v27.0.0-R3" is StevenMXZ's release tag v40 of 23 Nov 2026: Mesa 27.0.0-devel (git-c5ef4bdfab), Vulkan 1.4.368, one driver for a6xx, a7xx and a8xx. On an Odin 3 it advertises `VK_EXT_mesh_shader`, "unlike earlier Turnip builds (v32, V39, T30)". | Vulkan 1.4.368 | read-in-source-or-docs | SMX releases; BN README (Custom GPU drivers) | 2026-11-23; 2026-11-26 | AYN Odin 3, Adreno 830 |
| adreno830-driver-mesh-14 | R3's mesh shaders are compute emulation inside the driver, not a hardware path: the project credits "MaxsTechReview and WinNative-Emu/Drivers for mesh shader and WaveSize(32) emulation", the patch Banners-Turnip describes as "render passes with mesh draws run in sysmem". BN's phrase "native mesh path" means the host uses the extension. | emulated | inferred | SMX CREDITS.md; Banners-Turnip 1 Dec release notes | read 2026-12-02; 2026-12-01 | from the credits and the patch description; the R3 patch list itself was not opened |
| adreno830-driver-mesh-15 | Odin 3, Kokiri Forest standing spot S1, same settings: Turnip R3 46 ms GPU busy and 20.5 fps; Qualcomm system driver about 38 ms (37 to 39) and about 24.5 fps (24 to 25). "R3 is still about 20% behind Qualcomm's system driver at Kokiri S1 under the same settings". | 46 ms vs about 38 ms | measured-same-soc | BN README (Custom GPU drivers) | 2026-11-26 | AYN Odin 3, Adreno 830, GPU at 1050 MHz, system driver 0x80320048 |
| adreno830-driver-mesh-16 | On R3 the driver's mesh path beats BN's own lowering only slightly: 46.2 against 46.45 ms at S1 (n=2 per arm) and 49.35 against 50.45 ms at the roam S2. R3 beats Turnip v32 at S1 (45.98 against 48.93 ms, +1.15 fps). | 0.25 ms and 1.1 ms | measured-same-soc | BN README (Custom GPU drivers) | 2026-11-26 | AYN Odin 3, 1050 MHz, `DM_VK_MESH_EMU=1` as the other arm |
| adreno830-driver-mesh-17 | R3 with its mesh path hung twice in Mario Kart World and ran about 5 fps slower than Turnip v32 (52.8 against 58.1 fps); that game needs `DM_VK_MESH_EMU=1` on a Turnip that advertises the extension. | 52.8 vs 58.1 fps | measured-same-soc | BN README (Custom GPU drivers) | 2026-11-26 | AYN Odin 3; general (another BN title) |
| adreno830-driver-mesh-18 | Kokiri Forest, heaviest view (Link's porch), 60 s windows: Qualcomm 891.14 22.7 and 23.3 fps, frame p50/p99 43.8/51.0 ms, GPU p50 36.7 ms; Turnip Gen8 V39 12.0 and 12.1 fps, GPU 72.1 ms; Swap2-Turnip 12.2 fps, GPU 70.8 ms, and 14.2 fps (59.3 ms) with the shuffle rewrite. | 23 fps vs 12 to 14 fps | measured-same-soc | Swap2 game note (goal table) | 2026-11-21 | POCO F7 Ultra, Adreno 830, every mesh draw on, test APK |
| adreno830-driver-mesh-19 | Hyrule Field, by foliage level (fps, GPU p50): Turnip V39 High 22.5 / 37.1 ms, Medium 23.6 / 35.5, Low 25.1 / 33.6, None 25.0 / 33.6; Qualcomm 891.14 High 25.6 / 34.7, Medium 26.1 / 33.8, Low 27.7 / 31.7, None 28.0 / 31.7. | best 28.0 fps | measured-same-soc | Swap2 game note (Foliage levels) | 2026-11-22 | POCO F7 Ultra, save copy, 32 s per level, three runs, no crash |
| adreno830-driver-mesh-20 | Scene resolution has shrinking returns. Hyrule Field on 891.14: 540p 24.9 fps / 34.8 ms, 480p 25.7 / 32.8, 360p 27.6 / 31.4 (frame 35.9 ms). On V39: 22.2 / 37.1, 25.1 / 34.2, 25.5 to 26.0 / 33.0. "Resolution alone does not reach 30 fps here". | 3.4 ms from 540p to 360p | measured-same-soc | Swap2 game note (Scene resolution presets) | 2026-11-22 | POCO F7 Ultra, grass drawn |
| adreno830-driver-mesh-21 | Where the GPU time goes on Qualcomm 891.14 in Kokiri Forest: 35.6 ms GPU = 20.5 ms in 195 draw passes + 8.0 ms mesh fallback (6.4 ms of it compute) + 6.5 ms of the game's own compute; frame 39.7 ms p50. "Open: 30 fps needs 3-5 ms off the GPU on either driver." *Corrected 3 Dec 2026 ([the fact-check](verification/ocarina-adreno830-driver-mesh.verify.md), claims 21 and 24; chain D3.20):* the frame is Hyrule Field with the grass drawn (22 Nov 2026), not Kokiri Forest. | 58 % passes, 22 % mesh fallback, 18 % game compute | measured-same-soc | Swap2 game note (Open) | 2026-11-21 | POCO F7 Ultra, frame 3271 of a profile inside the note's Kokiri analysis |
| adreno830-driver-mesh-22 | The heaviest spot measured (by the scarecrow, facing the Deku Tree): 17 fps, GPU 52 ms = passes 27.2 ms in 185 + mesh fallback 17.9 ms in 538 dispatches + game compute 7.2 ms. | 17 fps, 52 ms | measured-same-soc | Swap2 game note (Current, 2026-11-15) | 2026-11-15 | POCO F7 Ultra, 891.14 |
| adreno830-driver-mesh-23 | Share of the mesh fallback in replayed frames on 891.14: 27 to 31 ms of 128 to 137 ms in Kokiri (about a quarter) and about 11 ms of 113 to 118 ms in Hyrule Field (about a tenth). | about 25 % and about 10 % | measured-same-soc | Swap2 game note (draws ranked, 2026-11-21) | 2026-11-21 | POCO F7 Ultra, replays with per-draw timestamps (they rank draws, they are not live costs) |
| adreno830-driver-mesh-24 | A free hardware mesh path could therefore save at most about a tenth of Hyrule Field's GPU time (about 3.5 ms of 35 ms), and less in practice since a hardware path also costs time. Mesh shading alone cannot lift outdoor scenes above 30 fps. *Corrected 3 Dec 2026 ([the fact-check](verification/ocarina-adreno830-driver-mesh.verify.md), claim 24, refuted; chain D3.20):* the tenth came from replays that rank draws, made before the grass was drawn. With the grass, the live mesh work is 8 to 11 ms outdoors (8.0 of 35.6 ms on 891.14; about 10.9 of 37.2 ms on Turnip V39), more than the 3–5 ms shortfall. No hardware path was measured on an Adreno 830. | at most about 3.5 ms | inferred | from claims 19, 21, 23 and 25 | 2026-11-21 | arithmetic on Swap2's figures; no measurement of a hardware path on an Adreno 830 exists |
| adreno830-driver-mesh-25 | On the Adreno 840, whose Qualcomm driver has real mesh shaders, BN still draws mesh through compute by default (`DM_VK_MESH=0` on driver ID 8): "Link's house at 50-52 fps (34-44 native)", and the hardware path lost Kokiri's foliage and drew a depth prepass "as spikes". | 50 to 52 vs 34 to 44 fps | measured-other-device | BN game note (Found on this game); BN README (automatic defaults) | 2026-11-12; 2026-11-15 | HONOR PNM-N49, Adreno 840, Qualcomm 842.44 |
| adreno830-driver-mesh-26 | Driver-specific slowness on Turnip, not mesh shading, explains most of Turnip's Kokiri deficit: one mesh program's compute took 19.2 ms on Swap2-Turnip against 2.1 ms on 891.14, and 16 ordinary draws of one vertex program took 30 ms against about nothing. | 19.2 vs 2.1 ms; 30 ms vs about 0 | measured-same-soc | Swap2 game note (draws ranked) | 2026-11-21 | POCO F7 Ultra, replay ranking |
| adreno830-driver-mesh-27 | ir3 (Turnip's compiler) keeps the costly shaders in 48 full registers and spills: about 1,000 spill instructions in one vertex shader (BN) and 905 private stores in another (Swap2); a vertex shader ran 2 us a vertex on Turnip against 0.03 on Qualcomm's driver. BN's fix sat on a branch and was "not measured in the game yet". | 2 us vs 0.03 us a vertex | measured-other-device | BN game note (Open; Found on this game); Swap2 game note | 2026-11-08 to 2026-11-21 | Adreno 840 (BN, Turnip v32) and Adreno 830 offline compile (Swap2) |
| adreno830-driver-mesh-28 | Turnip's emulated timeline semaphores cost a GPU frame per submit on Turnip v32 (31 to 55 ms a frame) but 0.1 ms on Banners A8xx r2 (Mesa 27); on Swap2-Turnip they "do not wake the host late" (polling changed nothing: 25.9 to 26.0 against 24.9 to 26.0 fps). | 0.1 ms on Mesa 27 builds | measured-same-soc | BN game note (Open); Swap2 game note (2026-11-23) | 2026-11-10; 2026-11-23 | Adreno 840 for v32; POCO F7 Ultra for Swap2-Turnip |
| adreno830-driver-mesh-29 | Swap2-Turnip 0.1.1 (Mesa 2648b2059f plus four patches, "For: Swap2-Native on Adreno 8xx phones with Android 16"): faster subgroup shuffles took Castle Town on Turnip from 10.3 to 12.6-13.1 fps (GPU 87 to 70-71 ms); the spiller patch cut peak compile memory on Zelda's largest module from 4.24 GB to 0.80 GB. | +2.3 to +2.8 fps | measured-same-soc | Swap2-Turnip release v0.1.1 | read 2026-12-02 | POCO F7 Ultra; the gain needs Swap2-Native's next shader library |
| adreno830-driver-mesh-30 | Banners-Turnip's 1 Dec 2026 build (Mesa main 0bcc50d, Vulkan 1.4.368) says of its plain driver "Mesa `main` ... No GPU-specific patches, no mesh shaders, no wave32": upstream Mesa has no Turnip mesh shaders. Its A8xx driver adds them by compute emulation, forces concurrent binning off, and carries a shuffle-broadcast fix. "Automated build ... not tested on a device." | upstream: none | read-in-source-or-docs | Banners-Turnip release v27.0.0-20261201 | 2026-12-01 | n/a |
| adreno830-driver-mesh-31 | The only hardware mesh path for A8xx in Turnip is out of tree: airidosas252's patches, "Native mesh path only when the kernel enabled the AQE", "Developed and tested on a Snapdragon X2 Elite Extreme laptop (Adreno X2-90), partly also on an Adreno 840 phone". Base commit is still 20 Nov 2026; nothing shows it on an Adreno 830 or an Android kernel. *Corrected 3 Dec 2026 ([adreno-830](../../adreno-830/README.md)):* Qualcomm's and Samsung's kernel sources enable the AQE on the 830 (`gen80000_aqe.fw`); the native mesh path itself is still untested on an 830. | not on A830 | read-in-source-or-docs | airidosas252/turnip-patches README | read 2026-12-02 (base 2026-11-20) | Adreno X2-90 laptop, Adreno 840 phone |
| adreno830-driver-mesh-32 | Mesa 26.3.0 was released on 9 Nov 2026 and 26.3.1 exists; community A8xx builds are all "27.0.0-devel" from Mesa main. No Mesa release contains Turnip mesh shaders. By the quarterly rhythm the 27.0 release would fall around February 2027. | 26.3.0 on 2026-11-09 | inferred | Mesa 26.3.0 release notes; FVK home page (a "Mesa 26.3.1" build); Banners-Turnip notes | 2026-11-09; 2026-12-01 | the February 2027 date is my inference from the version rhythm; no schedule page was opened |
| adreno830-driver-mesh-33 | Synthetic Vulkan scenes on an Adreno 830 show how uneven Turnip is: R3 against a stock build was "68% slower overall" (pipeline_barriers 86 % slower, subpasses 78 % slower); V39 Patched was "5% faster overall" (hdr_2160p 121 % faster, pipeline_barriers 42 % slower). | -68 % and +5 % | measured-same-soc | FVK GPU page 5143-44050001 | read 2026-12-02 | Adreno 830 phones with the 12 Feb 2026 stock build; sample scenes, not games; general |
| adreno830-driver-mesh-34 | BN loads a custom driver "through libadrenotools (`vka_driver.c`; `dm/third_party/libadrenotools`)". The six download sources are MrPurple666/purple-turnip, K11MCH1/AdrenoToolsDrivers, whitebelyash/freedreno_turnip-CI, Weab-chan/freedreno_turnip-CI, crueter/GameHub-8Elite-Drivers (*corrected 3 Dec 2026, [adreno-830](../../adreno-830/README.md):* now eden-emulator/GameHub-8Elite-Drivers, which the old crueter address serves; its 842.6 and 842.8 date from 27 October **2025**) and StevenMXZ/Adreno-Tools-Drivers, the last labelled "StevenMXZ Qualcomm 891.14 (recommended) and Turnip". | 6 repositories | read-in-source-or-docs | BN README (Custom GPU drivers); BN DriverFetch.java | 2026-11-26; read 2026-12-02 | n/a |
| adreno830-driver-mesh-35 | The Android 17 linker-bypass crash (SIGILL at `libdl.so+0x1058`) was reported by Google for "Upcoming Android 17 builds" on Pixels: "The issue is not reproducible on Android 17 public builds yet." GameNative's pull request describes it on a Pixel 10 Pro XL build `DP11.261030.003`. | not on public builds | read-in-source-or-docs | libadrenotools issue 26; GameNative PR 2520 | 2026-11-09; about 2026-11-27 | Pixel devices; not a Samsung phone; nothing ties it to a One UI 9 build yet |
| adreno830-driver-mesh-36 | The upstream fix is not merged: libadrenotools PR 27 is a draft and issue 26 is open. PPSSPP merged "no custom drivers on 17+" instead. GameNative's own fix says "Android 17 is not tested" and "Custom drivers on an Adreno device with Android 17 are unverified"; its Vortek library still has the old code. | draft | read-in-source-or-docs | libadrenotools PR 27; GameNative PR 2520 | 2026-11-09 to 2026-11-27 | general; GameNative part applies to GTA V |
| adreno830-driver-mesh-37 | No BN issue or pull request about the Android 17 linker bypass exists (searches for "SIGILL", "linker" and "adrenotools" returned nothing relevant), and its README does not say whether its copy runs the bypass at library load. | none found | read-in-source-or-docs | BN issue and pull request searches; BN README | read 2026-12-02 | absence in the tracker, not a code reading |
| adreno830-driver-mesh-38 | Turnip did load in BN on Samsung S25-family phones with Android 17: SM-S931B with Turnip Gen8 V39 (log medians 17.7 and 32 fps) and an S25 Edge where V39 gave "No initial placed-memory warning" while the stock driver did. | loads | community-report | BN wiki Device-Reports; BN issue 34 | 2026-11-15 (wiki); early Nov 2026 | SM-S931B and SM-S937B, Android 17, BN 0.2.x to 0.3.1 |
| adreno830-driver-mesh-39 | A picked custom Qualcomm driver can be silently replaced by the system driver. On an S25 with Android 17 the launcher said "GPU driver: Qualcomm Adreno 842.8 (Vulkan 1.4.304)" while the driver line reported the system build and `0x80320040`. BN documents the same fallback on Android 15 and 13 and now prints `[RED] custom GPU driver <name> did not take`. | fallback seen | measured-same-soc | BN issue 183 (log); BN rendering.md | Nov 2026 (app 0.3.13); 2026-11-11 | SM-S931W Android 17; whether current builds still fall back there is not known |
| adreno830-driver-mesh-40 | BN's documents disagree on the Qualcomm custom driver. The game page and the guide say System ("System only" in the guide); the wiki says "the best results we saw were with a custom Qualcomm driver build, Qualcomm 891.14" and adds "this is one phone's result, not a promise". Swap2-Native takes its Qualcomm numbers on 891.14. | conflict | read-in-source-or-docs | BN wiki GPU-Drivers; BN guide gpu-drivers.md; BN game note; Swap2 README | read 2026-12-02 | the wiki's phone is not named; BN's test phone is an Adreno 840 |
| adreno830-driver-mesh-41 | No measured comparison of Qualcomm 891.14 or 891.17 against the system driver for Ocarina on an Adreno 830 was found. Recorded for 891.14 on this chip: two GPU-loss logs (#397, #405) and 3.5 to 4.4 s stalls when a compute shader was first seen (moved to background threads on 15 Nov, phone check open). Vanishing cave walls and rocks happen on both Qualcomm drivers (891.14 and system `0x80320048`). | no A/B | read-in-source-or-docs | BN game note; BN rendering.md | 2026-11-13 to 2026-11-23 | AYN Odin 3, Adreno 830, for the geometry loss; the stall entry names no phone |
| adreno830-driver-mesh-47 | Hyrule Field needs roughly 3 to 6 ms off the GPU frame to hold 30 fps on Qualcomm 891.14: 34.7 ms of GPU gave 25.6 fps, grass None gave 31.7 ms and 28.0 fps, and the frame runs 4 to 5 ms above the GPU time. | about 3 to 6 ms | inferred | from claims 19 and 20 (Swap2 game note) | 2026-11-22 | POCO F7 Ultra; my arithmetic, not a measurement |
| adreno830-driver-mesh-42 | A Winlator-Ludashi user reported that after an Android 17 upgrade custom drivers fail while the system driver works; the log shows `dlopen failed: cannot locate symbol "ENGINE_ctrl"` from `libcurl.so` when the Vulkan wrapper loads, a different fault from the linker-bypass crash. | wrapper fails to load | community-report | Winlator-Ludashi issue 700 | 2026-10-18 | device not shown in the passage read; general (Wine-based launchers) |
| adreno830-driver-mesh-43 | faux123's upstream-based Turnip (v1.2.10, after 9 Nov 2026) is tested on an Odin 3 and fixed four Adreno 8xx faults (buffers over 1 GiB, partial LRZ fast clears, stale shader-stage addresses, a register read-back wait). It carries no mesh shaders in its notes. | v1.2.10 | read-in-source-or-docs | faux123 releases; FVK Adreno matrix | read 2026-12-02 | AYN Odin 3; general |
| adreno830-driver-mesh-44 | On Samsung's build the GPU clock floor cannot use Qualcomm's hint extension: "GPU clock floor (VK_QCOM_queue_perf_hint): not on this device", so BN goes through the kernel ("GPU clock floor through KGSL ... highest clock only"). | KGSL path | measured-same-soc | BN issue 183 (log) | Nov 2026 (app 0.3.13) | SM-S931W Android 17, same driver build as the Fold 7 |
| adreno830-driver-mesh-45 | Anka Native cannot use the Fold 7's stock driver, because it needs placed memory maps and this build has none ("placed maps: not advertised by the driver; a placed map does not work"). | needs Turnip | inferred | BN issue 183 (log); research/07-closing-open-challenges-banana-anka.md §1 | Nov 2026; 2026-11-30 | from the S25 log with the Fold 7's build and the earlier report's reading of Anka's requirement |
| adreno830-driver-mesh-46 | Qualcomm presents mesh shading as a feature of the Snapdragon 8 Elite Gen 5. I found no Qualcomm statement of mesh-shader support for the Adreno 830. *Corrected 3 Dec 2026 ([adreno-830](../../adreno-830/README.md)):* the Gen 5 brief itself says "Support for Mesh Shading allows developers to group geometry more efficiently" [vendor]; still nothing for the 830. | none for the 830 | unverified-lead | search result summary of Qualcomm's Gen 5 product brief; research/07-closing-open-challenges-banana-anka.md line 27 | read 2026-12-02 | the brief itself was not opened in this session |

## Verbatim quotes that pin a number or a setting

- FVK report 2484: "Driver Build: 0603ba43d2, Id52d3f334b, 1782110333 Date: 06/22/26 Compiler Version: E031.47.18.56".
- BN issue 183 log: "driver ID 8, conformance 1.3.8.0, driver version 0x80320040".
- BN issue 183 log: "device Adreno (TM) 830, Vulkan 1.3.284, driver 0x80320040; placed maps no".
- BN issue 183 log: "mesh shading (NVN2 task and mesh programs): not on this device".
- FVK driver page: "Not advertised: sparseResidencyImage3D, VK_KHR_ray_tracing_pipeline, VK_EXT_mesh_shader."
- BN game note: "Known good: Adreno 830 with `0x80320040`, Adreno 840 with `0x8034a02c`."
- BN README: "R3 is still about 20% behind Qualcomm's system driver at Kokiri S1 under the same settings".
- BN README: "a qualifying Qualcomm system driver (`driverID` 8, `driverVersion >= 0x80320000`) stays faster".
- BN game note: "Link's house at 50-52 fps (34-44 native)".
- Swap2 game note: "Open: 30 fps needs 3-5 ms off the GPU on either driver."
- Swap2 game note: "Hyrule Field is GPU-bound too, at 37-38 ms on both Turnip builds."
- libadrenotools issue 26 (Google's e-mail): "Note: The issue is not reproducible on Android 17 public builds yet."
- GameNative PR 2520: "Custom drivers on an Adreno device with Android 17 are unverified."
- BN rendering.md: "The custom-driver tag describes the requested loader, not proof that its ICD loaded."
- Banners-Turnip: "Tips: A8xx: `TU_DEBUG=sysmem` if an A830 looks glitchy".

## Measurement tables

### A. Stock driver builds seen on Adreno 830 phones (FauxVkDB, read 2 Dec 2026)

Build dates are the driver's own timestamp. Every row reports Vulkan 1.3.284.

| Build date | Build hash | Seen on | Extensions | Newest report |
|---|---|---|---|---|
| 2026-06-22 | 0603ba43d2 | Galaxy Z Fold7, Galaxy S25, Galaxy S25 Ultra (3 variants) | 171 | 2026-11-29 |
| 2026-06-11 | b8f3a6b392 | OnePlus 13, OnePlus 13s | 165 | 2026-11-19 |
| 2026-05-08 | a97e8c1cc4 | HONOR AAK-AN00, OnePlus 13, OnePlus Ace 5 Pro | 171 | 2026-11-28 |
| 2026-03-26 | f61dec9117 | Galaxy S25, S25+, S25 Ultra (Android 16 firmware) | 165 | 2026-10-16 |
| 2026-02-12 | 3967b80d3b | LENOVO TB322FC, ZTE NP05J, nubia NX789J, realme GT 7 Pro | 165 | 2026-11-27 |
| 2026-02-06 | 208ca19915 | Poco F7 Ultra, Xiaomi 15, Xiaomi 15 Ultra, POCO F8 Pro, REDMI K90 | 165 | 2026-11-17 |
| 2026-01-30 | 4e394f1848 | HONOR Magic V5 | 165 | 2026-10-13 |
| 2025-07-21 | e4a2ccdb56 | Galaxy S25 Ultra | 164 | 2026-10-12 |
| 2025-07-01 | 2fbb164246 | AYANEO Pocket FIT Elite | 164 | 2026-10-22 |
| 2025-05-02 | 0fd63a2c96 | nubia NX789J | 163 | 2026-10-12 |

Qualcomm drivers loaded as custom drivers on Adreno 830 (same page): v891.14 (build bb2281a779, 12 Oct 2026, Vulkan 1.3.351, 189 extensions), 891.11 (6 Oct 2026, 1.3.351), 891.7 (7 Sep 2026, 1.3.351), Qualcomm 849 (24 Sep 2025, Vulkan 1.4.295, 177 extensions).

### B. Ocarina driver comparisons on Adreno 830

| Date | Device | Scene | Driver | fps | GPU ms | Source |
|---|---|---|---|---|---|---|
| 26 Nov | AYN Odin 3 | Kokiri S1, standing | Qualcomm system 0x80320048 | about 24.5 (24 to 25) | about 38 (37 to 39) | BN README |
| 26 Nov | AYN Odin 3 | Kokiri S1, standing | Turnip v27.0.0-R3, driver mesh path | 20.5 | 46 (p50 46.2) | BN README |
| 26 Nov | AYN Odin 3 | Kokiri S1, standing | Turnip v27.0.0-R3, `DM_VK_MESH_EMU=1` | not given | 46.45 | BN README |
| 26 Nov | AYN Odin 3 | Kokiri S1, standing | Turnip v32 (against R3 at 45.98) | 1.15 fewer than R3 | 48.93 | BN README |
| 26 Nov | AYN Odin 3 | Kokiri S2, roam | R3 mesh path / `DM_VK_MESH_EMU=1` | not given | 49.35 / 50.45 | BN README |
| 21 Nov | POCO F7 Ultra | Kokiri porch, heaviest view | Qualcomm 891.14 | 22.7, 23.3 | 36.7 | Swap2 note |
| 21 Nov | POCO F7 Ultra | Kokiri porch | Turnip Gen8 V39 | 12.0, 12.1 | 72.1 | Swap2 note |
| 21 Nov | POCO F7 Ultra | Kokiri porch | Swap2-Turnip | 12.2, 12.2 | 70.8 | Swap2 note |
| 21 Nov | POCO F7 Ultra | Kokiri porch | Swap2-Turnip, shuffle rewrite on | 14.2, 14.2 | 59.3 | Swap2 note |
| 21 Nov | POCO F7 Ultra | Hyrule Field | Swap2-Turnip | 23.1 | 37.6 | Swap2 note |
| 21 Nov | POCO F7 Ultra | Hyrule Field | Turnip Gen8 V39 | 20.8 | 37.8 | Swap2 note |
| 22 Nov | POCO F7 Ultra | Hyrule Field, grass High | 891.14 / V39 | 25.6 / 22.5 | 34.7 / 37.1 | Swap2 note |
| 22 Nov | POCO F7 Ultra | Hyrule Field, grass None | 891.14 / V39 | 28.0 / 25.0 | 31.7 / 33.6 | Swap2 note |
| 22 Nov | POCO F7 Ultra | Hyrule Field, 360p scene | 891.14 / V39 | 27.6 / 25.5 to 26.0 | 31.4 / 33.0 | Swap2 note |
| 28 Nov (release) | POCO F7 Ultra | Castle Town | Swap2-Turnip 0.1.0 to 0.1.1 | 10.3 to 12.6-13.1 | 87 to 70-71 | Swap2-Turnip v0.1.1 |

No row is a Fold 7. No row compares Qualcomm 891.14 with a phone's own 512.800.x driver. No comparison is dated after 28 Nov 2026.

### C. Where a GPU frame goes on Qualcomm 891.14 (POCO F7 Ultra, Swap2-Native)

| Spot | GPU ms | Draw passes | Mesh fallback | Game's own compute | fps |
|---|---|---|---|---|---|
| Kokiri Forest, test save (15 Nov, one profiled frame) | 26.5 | 11.3 ms in 144 passes | 9.1 ms in about 330 dispatches | 5.6 ms | 30 (cap) |
| Kokiri Forest, frame 3271 (21 Nov). *Corrected 3 Dec 2026 ([the fact-check](verification/ocarina-adreno830-driver-mesh.verify.md), claims 21 and 24; chain D3.20):* Hyrule Field with the grass drawn, 22 Nov | 35.6 | 20.5 ms in 195 passes | 8.0 ms (6.4 compute) | 6.5 ms | frame 39.7 ms p50 |
| By the scarecrow, facing the Deku Tree (15 Nov) | 52 | 27.2 ms in 185 passes | 17.9 ms in 538 dispatches | 7.2 ms | 17 |

### D. Hardware mesh shaders against compute lowering where both exist

| Device, driver | Scene | Hardware mesh path | Mesh through compute | Source |
|---|---|---|---|---|
| Adreno 840, Qualcomm 842.44 | Link's house | 34 to 44 fps | 50 to 52 fps | BN game note, 12 Nov |
| Adreno 840, Qualcomm 842.44 | Kokiri Forest | foliage missing; depth prepass "as spikes" | full foliage | BN game note, 12 Nov |
| Adreno 830, Turnip R3 (driver emulation) | Kokiri S1 / S2 | 46.2 / 49.35 ms | 46.45 / 50.45 ms | BN README, 26 Nov |

## Levers

| Lever | How to apply it on a Fold 7 | Expected effect on a 30 fps floor | Grade | Risk |
|---|---|---|---|---|
| Stay on the system driver for Ocarina | Banana Native: game page, Performance tab, **GPU driver**: **System**, or tap **Recommended** on the card "Recommended for this phone". *Corrected 3 Dec 2026 (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `android/app/src/main/java/dev/nxnative/android/GameSettings.java` lines 353 and 427, read 3 Dec 2026; chain D3.22):* the list sits in the tab's Speed section: game page › **Performance** › **Speed** › **GPU driver**: **System** | The fastest driver with evidence on this chip: about 20 % ahead of the best Turnip at Kokiri S1 (Odin 3). In Hyrule Field Qualcomm 891.14 led Turnip V39 by 3 fps (POCO F7 Ultra). Does not by itself reach 30 outdoors | measured-same-soc | Vanishing cave walls and rocks on Qualcomm drivers (option **Keep cave walls (Qualcomm)**, which costs GPU time); no placed maps, so the app uses its memory alias |
| Read the driver facts once, and again after every One UI update | Settings, **Readiness check**, **Copy report**: expect `driver.version` `0x80320040`, Vulkan 1.3.284, build 0603ba43d2. *Corrected 3 Dec 2026 (Banana Native v0.3.54 `MainActivity.java` lines 907–910; chain D18.21, D5.1; the owner's 23:30 log of 1 Dec, line 47):* the path is **Settings › Help › Readiness check**, and on the owner's phone, on Android 16, expect `0x80320027` (512.800.39), Vulkan 1.3.284, build 4316f069ec [F7]; `0x80320040` and 0603ba43d2 are One UI 9's | None on speed. It tells you when Samsung changes the driver, which is the moment to repeat any driver comparison | measured-fold7-other (expected values; FauxVkDB, another owner's SM-F966U) | none |
| One comparison of Qualcomm 891.14 (or 891.17) against System | Settings, **GPU driver**, **Install…**, **Download…**, StevenMXZ, v891.14 "(recommended)"; then the game page, **GPU driver**. *Corrected 3 Dec 2026 (Banana Native v0.3.54 `GameSettings.java` lines 353 and 427, `GpuDriver.java` lines 206–235; chain D3.22, D18.18):* to install, **Settings › System › GPU driver › Install… › Download…**; then the game page › **Performance** › **Speed** › **GPU driver** | Unknown. Swap2-Native's best outdoor numbers (25.6 to 28.0 fps in Hyrule Field) were taken on 891.14, but nobody compared it with 512.800.64 | inferred (no measurement) | May not load on One UI 9 and silently run the system driver; two GPU-loss logs on Adreno 830; stalls of 3.5 to 4.4 s on first-seen compute shaders were recorded; the first start builds a new pipeline cache |
| Check which driver really ran before believing any comparison | In the shared log: the `[vk] driver:` line and its `driver version`; a line `[RED] custom GPU driver <name> did not take`; in the report `driver.customMapped=0` | Prevents comparing the system driver with itself, as happened in an S25 log | read-in-source-or-docs | none |
| Do not use Turnip to raise Ocarina's floor | If you test it anyway, use "Turnip v27.0.0-R3" with default settings (no `DM_VK_MESH_EMU`) | Minus about 20 % in Kokiri S1; minus 3 fps in Hyrule Field; half the frame rate in Kokiri's heaviest view on older builds | measured-same-soc | White screen for about 40 s after loading on V39; GPU loss with Instanced draws or Classic render passes on Adreno 830 |
| Do not wait for mesh shaders | Nothing to set | At most about a tenth of Hyrule Field's GPU time is mesh work, and on the Adreno 840 the app prefers compute over the hardware path. *Corrected 3 Dec 2026 ([the fact-check](verification/ocarina-adreno830-driver-mesh.verify.md), claim 24; chain D3.20):* with the grass drawn the mesh work is 8 to 11 ms, 22 to 29 % of the frame; the advice stands on other grounds: no native mesh path exists for the A830 in any driver tested, and the emulated one gained nothing | inferred | Planning around a driver update that is unlikely and would not be used by default |
| Spend the effort on scene load, not on resolution or drivers | Swap2-Native: Game settings, **Grass and plants** to low or none, **Fog** off. Banana Native has its own names for the same idea (Full vegetation, Draw distance); see the runner-settings notes | Grass none: 25.6 to 28.0 fps on 891.14 in Hyrule Field. Fog off: 37.3 to 35.2 ms on Turnip V39. Scene 540p to 360p: only 34.8 to 31.4 ms | measured-same-soc | Visible loss of grass and haze |
| Treat Android 17 updates as a risk to custom drivers | Before accepting a One UI update, note the working driver and keep the System path usable; after it, start a game once on System, then on the custom driver | None on speed. Avoids losing a session to a driver that no longer loads | inferred | A later Android 17 build may crash apps that still run the old libadrenotools code at load |
| Anka Native on a Fold 7 needs Turnip (general) | Pick a Turnip in Anka's driver option | Not a speed lever: without placed maps Anka does not start on the stock driver | inferred | Turnip's lower speed in this game |
| GameNative on Android 17 (general, GTA V) | Use a GameNative build that includes pull requests 2520 and 2562 (`wrapper-...-20261204` archives; *corrected 5 Dec 2026, chain D16.51:* the 20261127 set fails on Samsung phones); avoid the Vortek renderer | None on speed. Avoids the linker-bypass crash if Samsung ships the affected Android build | read-in-source-or-docs | "Android 17 is not tested" by the fix's author |

## Contradictions with the earlier reports

1. Digest: "no Adreno 830 driver exposes VK_EXT_mesh_shader". Contradicted. StevenMXZ's Turnip v27.0.0-R3 (23 Nov 2026) advertises it on an Adreno 830 (BN README, 26 Nov). What stays true: no Qualcomm driver does (512.800.64, 512.800.72, 891.14), and upstream Mesa does not.
2. Report 07 §3.1, "avoid driver-side emulation on both runners" and "Force `DM_VK_MESH_EMU=1`". Refined. For Ocarina on an Odin 3 the driver's path was 0.25 to 1.1 ms faster than the runner's lowering, and BN now takes it automatically. For Mario Kart World the earlier advice holds (hangs; `DM_VK_MESH_EMU=1` needed).
3. Report 06, Qualcomm row: "An A830 stock driver (512.800.48) lacks the extension". Wrong number. The value is `0x80320048`, which is 512.800.72 (Odin 3, Android 15). "48" is the hexadecimal patch field.
4. Report 07 line 30: the Fold 7's driver "most likely `0x80320040` (512.800.64) [U]". Confirmed, now with a Fold 7 report of the build string and S25 logs that tie that string to `0x80320040`.
5. Report 07 line 30: FauxVkDB "lists one Galaxy Z Fold7 report ... the version number in it was not confirmed". Resolved: report 2484 of 15 Nov 2026, SM-F966U, Android 17, build 0603ba43d2 of 22 June 2026.
6. Digest and report 08: GameNative pull request 2520 "documented a SIGILL ... on Android 17". Refined. The crash was seen on upcoming Android 17 builds on Pixels; Google wrote that it is not reproducible on public Android 17 builds yet. Samsung S25 phones on Android 17 loaded Turnip in Banana Native in November 2026.
7. Digest: the frame is "GPU-bound by draw and object count and mesh compute, not by pixels". Confirmed on the same chip with a breakdown (20.5 ms passes, 8.0 ms mesh fallback, 6.5 ms game compute of 35.6 ms) and a resolution sweep (3.4 ms from 540p to 360p).
8. Digest: system driver "1.5-2x" faster than Turnip. Refined for the Adreno 830: about 1.2 times at Kokiri S1 against R3, about 1.9 times at Kokiri's heaviest view against V39, and only about 1.14 times in Hyrule Field against V39. The gap follows how much mesh compute a scene has (this note's reading, not a measurement). *Corrected 4 Dec 2026 (Swap2-Native's Ocarina note, read 4 Dec; chain D18.13):* that 1.9× is the 21 Nov pair. On 22 Nov, after the runner's shuffle rewrite, Turnip V39 ran Kokiri at 19.4–20.8 fps (GPU 40.1–40.7 ms); Qualcomm's 891.14 was not rerun there that day, so against its 21 Nov run the gap is about 1.1–1.2×, across two builds of the runner. Castle Town on an Odin 3 (8.4 against 18.8 fps) is 2.24×. The range is about 1.1–2.2×, by scene, Turnip build and runner build.
9. Report 02 listed "Qualcomm 842.6 (adrenotools)" as an unofficial option. The current names are 891.14 (marked recommended by Banana Native's wiki and download list) and 891.17 (24 Nov 2026). A picked 842.8 did not load on an S25 with Android 17 in one log.
10. A caution for anyone reading Banana Native's Device-Reports table (used by the earlier Galaxy S25 medians of 30 and 47.9 fps): its row "samsung SM-S931W | 17 | 830 | Qualcomm Adreno 842.8 (custom) | 33.3" comes from the log of issue 183, in which the system driver ran. That row is a second system-driver run, not a custom-driver result.
11. Pull request 2520's merge state was not re-checked in this session; report 11 records the merge commit 7a79381.

## Dead ends

- vulkan.gpuinfo.org: the reader is refused by the site's robots.txt, and two web searches returned no SM-F966 report from it. Not read.
- FauxVkDB device pages for SM-F966U1, SM-F966B and SM-F966N: HTTP 404. Only SM-F966U exists, with one report.
- An official Qualcomm Android driver release, a Play-delivered driver or a Samsung GameDriver package for the Adreno 830 in 2026: not found (two searches). Samsung's Game Driver app dates from 2020 for other chips.
- Qualcomm's own statement on mesh shading for the Adreno 830: none found. The Gen 5 product brief was seen only as a search summary.
- An upstream Mesa merge request for Turnip mesh shaders: not found by search. Mesa's GitLab was not read; `docs.mesa3d.org/features.html` and a GitHub mirror of `features.txt` returned 404; mesamatrix.net came back without its driver columns.
- A Banana Native issue or pull request about the Android 17 linker bypass: none (searches "Android 17 custom driver SIGILL linker" and "adrenotools").
- A measured comparison of Qualcomm 891.14 or 891.17 with a phone's own 512.800.x driver for Ocarina: none in Banana Native's or Swap2-Native's notes.
- Any Ocarina driver comparison dated after 28 Nov 2026: none.
- Khronos conformance list: two Qualcomm Vulkan 1.3 submissions dated 26 Sep 2026 could not be tied to a product from the text returned.
- Not attempted: whether an Android phone kernel enables the AQE on an Adreno 830; Anka Native's and DroidPlay's trackers; the patch list of StevenMXZ's R3.

## Open questions

1. Does the US unlocked SM-F966U1 on its December 2026 firmware still carry build 0603ba43d2? One Readiness check report answers it.
2. Is Qualcomm 891.14 or 891.17 faster than 512.800.64 in Hyrule Field on a Fold 7, and does it load at all on One UI 9? The S25 log with 842.8 says loading can fail without a message on older app versions.
3. Does Banana Native's copy of libadrenotools run the linker bypass when its library loads? If so, a later Android 17 build could stop games at start on any driver until the copy is patched.
4. What does Turnip R3, or a newer build with the shuffle-broadcast fix, do in Hyrule Field in Banana Native on an Adreno 830? Swap2-Native's numbers suggest a gap of only 3 fps there.
5. What does the exported-memory alias (no placed maps on Samsung's driver) cost against placed maps on 891.14 or Turnip? Not measured anywhere.
6. Which six extensions did Samsung's Android 17 build add over the Android 16 build (165 to 171)? *Answered 3 Dec 2026 ([adreno-830](../../adreno-830/README.md), section 7):* six presentation extensions from Android 17's own Vulkan loader, not from Qualcomm's driver.
7. Does One UI let the GPU hold its highest clock in play when the floor goes through KGSL, and for how long on a bare Fold 7?

## Sources

All pages read on 2 December 2026.

Banana Native, official repository `https://git.eden-emu.dev/Wick3dPhant0m/BananaNative` (the old `moceure` address redirects there):
- BN README: `/raw/branch/android/android/README.md`, sections "Readiness check" and "Custom GPU drivers" (Odin 3 entry dated 2026-11-26; automatic defaults audit 2026-11-15)
- BN game note: `/raw/branch/android/dm/games/0400486024DEC000/README.md` (sections dated 2026-11-07 to 2026-11-26)
- BN rendering.md: `/raw/branch/android/docs/reference/rendering.md`, "A Qualcomm custom driver silently falls back on Android 15 and 13" (check dated 2026-11-11)
- BN wiki: `/raw/branch/android/wiki/GPU-Drivers.md`, `/wiki/Getting-Higher-FPS.md`, `/wiki/Device-Reports.md`, `/wiki/Tested-Devices.md`
- BN guide: `/raw/branch/android/docs/guides/gpu-drivers.md`
- BN DriverFetch.java: `/raw/branch/android/android/app/src/main/java/dev/nxnative/android/DriverFetch.java`
- BN issues: `/issues/183` (SM-S931W, Android 17, app 0.3.13, full log), `/issues/375` (SM-S938U, Android 17, log of 2026-11-16), `/issues/264` (SM-S931B, Android 16, log of 2026-11-14), `/issues/34` (S25 Edge, Android 17); issue and pull request searches

FauxVkDB (community database of device reports):
- Home page: https://fauxvkdb.canonspike.com/
- Fold 7 device page: https://fauxvkdb.canonspike.com/device/samsung-sm-f966u (2026-11-15)
- Fold 7 report: https://fauxvkdb.canonspike.com/report/2484 (2026-11-15)
- Samsung's Android 17 stock build: https://fauxvkdb.canonspike.com/gpu/5143-44050001/d2a62324160c6858 (11 reports, newest 2026-11-29) and its JSON export
- Adreno 830 page: https://fauxvkdb.canonspike.com/gpu/5143-44050001
- Adreno matrix: https://fauxvkdb.canonspike.com/adreno

Swap2-Native and Swap2-Turnip:
- Swap2 README: https://github.com/mamcjr/Swap2-Native
- Swap2 game note: https://github.com/mamcjr/Swap2-Native/blob/main/dm/games/0400486024DEC000/README.md (entries dated 2026-11-12 to 2026-11-23)
- Swap2-Turnip release v0.1.1: https://github.com/mamcjr/Swap2-Turnip/releases/tag/v0.1.1 and the releases page

Driver builders:
- SMX releases: https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases (R3 on 23 Nov, 891.17 on 24 Nov, 891.14 on 6 Nov, V39 on 7 Nov)
- SMX CREDITS.md: https://github.com/StevenMXZ/Adreno-Tools-Drivers/blob/A8xx/CREDITS.md
- SMX issue 8: https://github.com/StevenMXZ/Adreno-Tools-Drivers/issues/8 (2026-11-25)
- Banners-Turnip release: https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261201 (2026-12-01) and its release feed
- airidosas252/turnip-patches: https://github.com/airidosas252/turnip-patches (base commit of 2026-11-20)
- faux123 releases: https://github.com/faux123/turnip-faux123-driver/releases
- Mesa 26.3.0 release notes: https://docs.mesa3d.org/relnotes/26.3.0.html (2026-11-09)

Custom-driver loading on Android 17:
- libadrenotools issue 26: https://github.com/bylaws/libadrenotools/issues/26 (2026-11-09)
- libadrenotools PR 27: https://github.com/bylaws/libadrenotools/pull/27 (draft)
- GameNative PR 2520: https://github.com/utkarshdalal/GameNative/pull/2520
- Winlator-Ludashi issue 700: https://github.com/StevenMXZ/Winlator-Ludashi/issues/700 (2026-10-18)

Vendor side:
- Android Authority, "Qualcomm could finally fix a major issue with PC emulation on Android": https://www.androidauthority.com/qualcomm-pc-game-emulation-support-android-3714423/ (2026-09-23, archive copy)
- Khronos conformant products list: https://www.khronos.org/conformance/adopters/conformant-products/vulkan (read, not conclusive)

Repository files used for the earlier position:
- research/06-switch-2-games-natively-alongside-windows-stack.md (lines 158 to 161)
- research/07-closing-open-challenges-banana-anka.md (lines 23 to 30, 120 to 124, 143 to 165)
- research/08-claude-build-plan-fold7-runtime-layer.md (lines 18, 31)
- research/02-cutting-edge-fixes-build-vs-use-roadmap.md (line 100)
