# Measured frame rates of the Switch 2 Ocarina of Time remake on Snapdragon 8 Elite (Adreno 830) and neighbouring chips

Angle: ocarina-measurements. Researched 2 December 2026. Every statement comes from a page opened in this session (URL and date given) or is marked inferred or unverified-lead. Nothing is from memory.

Abbreviations for URLs: **F** = `https://git.eden-emu.dev/Wick3dPhant0m/BananaNative` (the home the project names; the old `moceure/BananaNative` address serves the same pages). **SW** = `https://github.com/mamcjr/Swap2-Native`. **DP** = `https://github.com/enjoyerofslop/droidplay-core`. **AN** = `https://github.com/EddizEge/AnkaNative`.

How the pages were read. Banana Native pages (F) came back as raw text, so their quotes are verbatim. GitHub pages (SW, DP, AN, nx2android, Hokkaido, oot-android) could only be read through a fetcher that summarises with a small model; I ran two passes on the decisive ones (the Swap2-Native game note and DroidPlay pull request 421) and the numbers agreed, but single-pass numbers from those pages should be re-read on the page before they are used as hard thresholds.

Look-alike repositories seen in search results and not used: `github.com/shamonj03/BananaNative`, `github.com/xmllua/BananaNative-Pro`.

## Summary

1. **No Galaxy Z Fold 7 frame rate exists anywhere I could read.** Banana Native's tracker (searches "Fold" and "F966"), its device pages, Swap2-Native's game note, Anka Native's device thread, DroidPlay Core and Hokkaido name no Fold 7. FauxVkDB has one Fold 7 record (SM-F966U, Android 17), driver data only.
2. **The nearest form-factor analog is bad news.** A warm Galaxy Z Fold 8 (Adreno 840, a faster GPU) in DroidPlay Core ran Kokiri Forest at 19.3-25.2 fps at every render scale from 100 % to 50 %; its thermal engine capped the GPU at 461-578 MHz from the second run. In Banana Native the same model throttled within about 8 minutes (thermal status 2, CPU capped near 2.5 GHz, 20-25 fps dips).
3. **Same SoC, thin Samsung phone:** a warm Galaxy S25 Edge ran Kokiri at 18.4-25.2 fps at 100 % render scale and held 29.5-29.9 fps at 50 % (DroidPlay Core 0.8.14, 25 Nov). A Galaxy S25 log in Banana Native shows a 30 fps median with thermal status 2 from start to end of a 3-minute run and a last window of 17.8 fps.
4. **Same SoC, large cooled devices (AYN Odin 3, OnePlus Pad 3, POCO F7 Ultra while cool):** 30 fps holds indoors, in the Deku Tree and on light Kokiri paths (GPU 20-30 ms). At the Kokiri standing spot the Odin 3 needs 30.0 ms of GPU at 1050 MHz, so the margin to 33.3 ms is 3.3 ms.
5. **Outdoors on Adreno 830 nobody has measured a held 30 with the full picture.** Odin 3, Banana 0.3.51: Kokiri village 20.0, Hyrule Field 20.1, Castle Town market 22 fps. POCO F7 Ultra, Swap2-Native: Hyrule Field 22.4-25.3 fps with grass, about 28 without grass and fog, 30.0 only with all mesh draws dropped; Castle Town about 14.5 fps.
6. **Levers with numbers on Adreno 830:** five distance switches together cut Kokiri GPU time from 30.0 to 19.9 ms (Odin 3); foliage distance 25 alone cuts 3.8 ms; add-ons (Quality, Max resolution, Texture pool x2, Full vegetation) cost about 15 ms; grass none plus fog off is worth about 6 fps in Hyrule Field on the POCO; scene size 540p to 360p is worth about 2.7 fps there.
7. **Heat is the deciding variable and it arrives in minutes.** POCO F7 Ultra: CPU zone 98 °C and GPU zone 92.6 °C inside a 7-minute indoor run at about 30 fps. Adreno 840 test phone: thermal status 3 within 5 minutes of walking Hyrule Field, even after cooling to 40 °C. "Heat moves the same frame from 38 to 50 ms of GPU" (Swap2-Native note).
8. **The CPU is the second limiter.** The replay thread costs 16-23 ms of CPU a frame at 2,000-3,200 draws at full clocks; under thermal status 2 the Galaxy S25 log shows 54.9 ms of recording a frame, and two reports tie drops to 20 fps to CPU caps of 2.0-2.5 GHz.
9. **On a real Switch 2 the game targets 60 fps** (Digital Foundry as relayed by GamesRadar and Twisted Voxel, 4 Nov 2026), with dynamic resolution (about 1080p-1440p docked, 720p-1080p handheld) and no performance or quality toggle reported. On phones the game itself steps its present interval between 2 and 3 (30 and 20 fps). Banana's in-game panel offers a cap of 60 or 30 for this game.
10. **No run of 20 minutes or more with temperature or clock data exists for any 8 Elite phone.** The longest thermal records are 7-8 minutes.
11. **Realistic expectation for a bare Fold 7 (inferred):** 30 fps indoors, in dungeons and on light forest paths while the phone is cool; the 20 fps hold in Kokiri village, Hyrule Field and Castle Town at stock settings; a 30 fps floor outdoors for 20-30 minutes is not supported by any measurement and would need the distance levers and a GPU clock that stays near its top, which the Fold 8 analog did not keep.

## Claims

Grades: measured-fold7, measured-same-soc, measured-other-device, read-in-source-or-docs, vendor-statement, community-report, inferred, unverified-lead. "Key" marks the 12 claims that most change what to do or expect.

| id | statement | value | grade | source | source date | device and conditions |
|---|---|---|---|---|---|---|
| ocarina-measurements-01 (key) | No frame-rate, GPU-time or temperature measurement of the remake on a Galaxy Z Fold 7 was found. Banana's tracker searches return only Fold 5 and Fold 8 issues; Device-Reports and Tested-Devices have no SM-F966 row; Swap2's note, Anka's device thread (8 comments), DroidPlay PR 421 and 0.8.14, Hokkaido and oot-android name no Fold 7. | 0 Fold 7 measurements | read-in-source-or-docs | F/issues?state=all&q=Fold ; F/issues?state=all&q=F966 ; F/raw/branch/android/wiki/Device-Reports.md ; F/raw/branch/android/wiki/Tested-Devices.md | read 2026-12-02 | n/a |
| ocarina-measurements-02 | FauxVkDB holds one Galaxy Z Fold7 record: SM-F966U, SM8750, Adreno 830, Android 17, 10.8 GB as Android reports it (a 12 GB unit), stock driver "Driver Build: 0603ba43d2, Id52d3f334b, 1782110333" (build of 2026-06-22), 1 validation, 0 benchmarks. Driver data only, no game. | driver build 0603ba43d2 (2026-06-22) | measured-fold7 | https://fauxvkdb.canonspike.com/device/samsung-sm-f966u | 2026-11-15 | Galaxy Z Fold7 SM-F966U (carrier variant, not U1), Android 17, stock driver |
| ocarina-measurements-03 | Galaxy Z Fold 8 in Banana Native v0.2.2, system driver: about 8 minutes (about 29,000 frames), 20-48 fps in game while the pipeline cache filled, footprint about 5.6 GB, and it throttled at the end (thermal status 2, CPU capped at about 2.5 GHz), giving 20-25 fps dips. On v0.2.4: 20-45 fps with a warm cache. | 20-48 fps; dips to 20-25 after about 8 min | measured-other-device | F/issues/53 | 2026-11-09 | Samsung Galaxy Z Fold 8, Snapdragon 8 Elite Gen 5 (Adreno 840), 16 GB, Android 17, system driver, DM_VK_PSO_ASYNC=3, other settings default |
| ocarina-measurements-04 | Same model (SM-F971B) log on v0.2.5 at a 30 target: fps min / median / max 26.5 / 28.7 / 33.6 over 14 readings; thermal status 0 / 1 / 2 with the heat-throttle rule fired; last window 26.3 fps with GPU busy p50 / p90 36.5 / 39.3 ms, replay recording 16.8 ms a frame (its CPU 16.0 ms) and 3,222 draws; the game switched its present interval between 3 and 2 repeatedly. | median 28.7 fps; GPU busy 36.5 ms; replay CPU 16.0 ms | measured-other-device | F/issues/58 | 2026-11-09 | samsung SM-F971B, Android 17, Adreno 840, MemTotal 15,073 MiB, Qualcomm system driver build 2e66171171, DM_FPS_TARGET=30, about 5,750 frames |
| ocarina-measurements-05 (key) | DroidPlay Core, warm Galaxy Z Fold 8, bench route "kokiri", two interleaved rounds: no render scale held 30 fps. 100 % (1440x810): 21.0 and 19.3 fps; 85 %: 20.8, 20.9; 75 %: 20.6, 21.2; 65 %: 20.6, 20.9; 50 % (854x480): 25.2, 20.7. GPU p50 28.6-47.1 ms. Thermal status 1 then 2; the thermal engine capped the GPU at 461-578 MHz from the second run. | 19.3-25.2 fps; GPU clock 461-646 MHz | measured-other-device | DP/pull/421 | PR opened 2026-11-12, merged 2026-11-18 | Galaxy Z Fold 8 (Adreno 840), warm; DroidPlay Core main; frame step at hold 3 (about 20.5 fps) except one 50 % run |
| ocarina-measurements-06 | DroidPlay Core, Galaxy S25 Edge, one run per level: 100 % 20.4 fps, GPU p50 37.6 ms, clock median 734 MHz; 85 % 19.9 fps, 45.2 ms, 525 MHz; 75 % 20.6 fps, 40.7 ms, 607 MHz; 65 % 20.7 fps, 41.5 ms, 566 MHz; the 50 % run lost the GPU at load (before a later fix). | about 20 fps at 525-734 MHz | measured-same-soc | DP/pull/421 | 2026-11-12 | Galaxy S25 Edge (Adreno 830), kokiri route, earlier main; the page says the phones were warm |
| ocarina-measurements-07 (key) | DroidPlay Core 0.8.14: on a warm Galaxy S25 Edge, Render scale 50 % held 29.5-29.9 fps in Kokiri where 100 % ran 18.4-25.2. The setting is the launcher's "Render scale", default 100 %. Kokiri pond 20.0 fps (19.2 on 0.8.13). | 29.5-29.9 fps at 50 % against 18.4-25.2 at 100 % | measured-same-soc | DP/releases/tag/v0.8.14 | 2026-11-25 | Galaxy S25 Edge (Adreno 830), warm; RAM, driver and cap not stated |
| ocarina-measurements-08 | Galaxy S25 log in Banana Native 0.3.22 at a 30 cap: fps min / median / max 9.9 / 30 / 34 over 13 readings; thermal status 2 / 2 / 2; throttle dot red; 238 of 4,703 frames dropped; last window 17.8 fps with replay recording 54.9 ms a frame (its CPU 32.2 ms), GPU busy p50 / p90 31.0 / 87.0 ms, 954 draws; MemAvailable 6,760 to 1,873 MiB. | median 30 fps; 17.8 fps in the last window; recording 54.9 ms | measured-same-soc | F/issues/264 | 2026-11-14 | samsung SM-S931B, Android 16, Adreno 830, MemTotal 11,113 MiB (12 GB), system driver build f61dec9117; DM_FPS_LIMIT=30, DM_FPS_HOLD60=1, DM_VK_VEGETATION=0, DM_VK_OQ_SPLIT_PASS=1, DM_VK_INSTANCE=1, DM_VK_CLASSIC_RP=1, DM_MEM_FILEBACK=1; about 192 s; 1080x2340 at 120 Hz |
| ocarina-measurements-09 | Banana Device-Reports, log medians (they include loading and stalls) for Adreno 830 Samsung phones: SM-S931B system driver 30 (three logs, 0.3.20 / 0.3.22); SM-S931B Turnip Gen8 V39 patched 17.7 and 32 (0.3.1); SM-S931W system 47.9 and custom Qualcomm 842.8 33.3 (0.3.13); SM-S931W on 0.3.20 crash (60 and 26.6 before) and out of memory; SM-S936U game abort at 29.2 (0.3.0). | medians 30, 47.9, 33.3, 29.2 | measured-same-soc | F/raw/branch/android/wiki/Device-Reports.md | rows up to v0.3.23 (mid-Nov 2026); read 2026-12-02 | Galaxy S25 / S25+ model codes, Android 16 or 17; uncontrolled player logs, scene unknown |
| ocarina-measurements-10 | A Galaxy S25 owner reports Kokiri Forest at 30 fps on 0.3.0 and 9-17 fps on later builds ("completely unplayable"). Settings not given. | 30 fps before; 9-17 fps after | community-report | F/issues/636 (comment by thewolverine11) | 2026-11-25 | Galaxy S25, builds after 0.3.0, settings unknown |
| ocarina-measurements-11 (key) | The maintainers' explanation, measured on an AYN Odin 3 in Kokiri (8 alternating runs): v0.3.0 skipped every mesh-shader draw on Qualcomm's driver; with equal settings and a 30 cap v0.3.51's GPU is busy 31.9 ms a frame against 26.5 ms; the default cap went from 30 to 60 from v0.3.1; Max resolution, Texture pool x2, Full vegetation and Quality together cost about 15 ms more a frame. Advice given: cap 30, Performance, then the Advanced distance settings. | +5.4 ms from restored mesh draws; about +15 ms from add-ons | measured-same-soc | F/issues/636 (comment by cr1stian) ; F/raw/branch/android/dm/games/0400486024DEC000/README.md | 2026-11-27 ; 2026-11-26 | AYN Odin 3 (Snapdragon 8 Elite, Adreno 830), Qualcomm's own driver, Kokiri Forest standing, n = 4 per arm at a 30 cap |
| ocarina-measurements-12 | Kokiri standing spot S1 at launcher defaults on stock v0.3.51: GPU busy p50 30.0 ms, frame time p50 33.47 ms, 30.2 pace fps (pinned to two vsyncs at 60 Hz), GPU at 1050 MHz p50. Margin to 33.3 ms: 3.3 ms (my subtraction). | 30.0 ms GPU busy; 30.2 fps | measured-same-soc | F/raw/branch/android/dm/games/0400486024DEC000/README.md ("Measured in Kokiri Forest") | 2026-11-26 | AYN Odin 3, Adreno 830, system driver, build ba6094da, warm shader cache, Performance (1280x720 window, 960x540 scene), Full vegetation off, 60 cap, n = 3 |
| ocarina-measurements-13 (key) | Standing-still frame rates on the same SoC with "Keep cave walls" off: Deku Tree B1 30 fps (181 passes), Kokiri village 20.0 (140), Hyrule Field 20.1 (136), Castle Town market 22. | 30 / 20.0 / 20.1 / 22 fps | measured-same-soc | F/raw/branch/android/dm/games/0400486024DEC000/README.md ("Split at every n-th report") | 2026-11-23 | AYN Odin 3, Adreno 830, Qualcomm 0x80320048, Android 15, app 0.3.51, game 2.0, Performance preset, standing still, `stats` |
| ocarina-measurements-14 | "Keep cave walls (Qualcomm)" cost on Adreno 830. Split at every report: Deku B1 21.8, Kokiri village about 10, Hyrule Field 12.5, Castle market about 15 fps. Every 4th: 30 (cap) / 17.8 / 18.2 / 18.8. Warm phone (thermal status 3), open field: 17.2 fps at 4, 16.2 at 3, 14.4 at 2, 11.9 at 1. With the profile's 3: 30 fps at Deku B1 (GPU 26.1-26.2 ms), the Kokiri path (25.9-26.2 ms) and the forest's exit to the field (23.9-24.1 ms). | field 20.1 to 12.5 fps (every report); 16.2 fps warm at 3 | measured-same-soc | same game note | 2026-11-23 and 2026-11-24 | as claim 13 |
| ocarina-measurements-15 (key) | Distance levers at Kokiri S1 on Adreno 830: `DM_OOT_FOLIAGE_DISTANCE=25` alone -3.8 ms GPU busy (26.2 ms; lower in 9 of 9 pairs). The five switches of issue 636 together (`DM_OOT_DRAW_DISTANCE=80`, `DM_OOT_FOG_AT_CUT=3`, `DM_OOT_FOLIAGE_DISTANCE=35`, `DM_OOT_LOD_SCALE=0.5`, `DM_OOT_SHADOW_RANGE=50`) -10.1 ms (19.9 ms, 10.0 % of frames in the 60 fps band) with bare distance and a white haze. LOD scale 0.5 alone and Full vegetation on or off: not separable. | 30.0 to 19.9 ms (-34 %); 30.0 to 26.2 ms (-13 %) | measured-same-soc | same game note ; F/issues/636 (switch values in the reporter's log digest; maintainer comment) | 2026-11-26 ; 2026-11-24 and 2026-11-27 | AYN Odin 3, system driver, stock v0.3.51, Performance, 60 cap, standing, n = 3 per arm |
| ocarina-measurements-16 | Vegetation detail on Qualcomm 891.14: four alternating 112-frame samples gave 30.29 / 33.36 / 30.30 / 33.39 fps (full / lower / full / lower), median GPU 31.23 / 28.77 ms, 960x540 scene, frame generation off. | about 30.3 against 33.4 fps | measured-same-soc | same game note ("Vegetation detail on Android") | undated section, read 2026-12-02 | AYN Odin 3, custom Qualcomm 891.14, compute-mesh integration build, warmed Kokiri view |
| ocarina-measurements-17 | Device-Reports, AYN Odin3 (Android 15, Adreno 830), v0.3.1 log medians: Turnip Mesa 27.0.0 r4 build 30; Turnip Mesa 26.3.0 r7 build 19.9; game aborts on Turnip A8XX MR v25.2 and Gen8 V39 (0.3.11). | 30 and 19.9 fps medians | measured-same-soc | F/raw/branch/android/wiki/Device-Reports.md | mid-Nov 2026 | player logs, scene unknown |
| ocarina-measurements-18 | "on Adreno 830, Turnip v27.0.0-R3 draws Kokiri foliage on its native mesh path but remains ~20 % slower than the system driver". On an Adreno 840 the system driver is "1.5 to 2 times faster than Turnip in Kokiri Forest" (18 fps, GPU 53 ms on Turnip V39 Patched). | Turnip about 20 % slower on A830 | measured-same-soc | F/raw/branch/android/dm/games/0400486024DEC000/README.md ; F/raw/branch/android/wiki/Getting-Higher-FPS.md | 2026-11-26 ; 2026-11-12 | Adreno 830 (Odin 3) and Adreno 840 phone |
| ocarina-measurements-19 | nx2android (DeathKhan fork, branch switch2) on an AYN Odin 3, stock driver 0x80320048: Kokiri 280 s walk at "a locked 30 fps, frame p50 33.3 / p95 33.65 / max 34.5 ms, at hold 2", GPU 20-20.6 ms; in heavy views (1,100-2,050 draws) GPU 25-34 ms and replay thread about 23 ms CPU, and "Those stretches fall to 20 fps". About 8.1 GB PSS. Release note: "20 → 30 fps in Link's house and Kokiri Forest". | 30 fps locked; 20 fps in heavy views | measured-same-soc | DP/issues/195 ; https://github.com/DeathKhan/nx2android/releases/tag/switch2-v1.0 | 2026-11-11 (run of 2026-11-10) ; 2026-11-10 | AYN Odin 3, Snapdragon 8 Elite, Adreno 830, Android 15, dynamic resolution off; sessions over about 5 minutes not measured |
| ocarina-measurements-20 | DroidPlay Core on a OnePlus Pad 3 (Adreno 830, driver 0x8032004a): Kokiri at 30 fps (hold 2) at every render scale; 100 % on the full route 30.0 fps with GPU p50 25.2 ms (29.9 fps, 25.3 ms without the change); 960x540 and 854x480: 29.8 fps average over 20 short loads, GPU p50 22.8 ms. | 30.0 fps; GPU 25.2 ms | measured-same-soc | DP/pull/421 | 2026-11-12 to 2026-11-18 | OnePlus Pad 3 (tablet), Adreno 830, thermal state not given |
| ocarina-measurements-21 | The stuck-at-20 case behind "Keep GPU clock up": play starts at 20 fps after the main menu and stays there, "seen on an AYN Odin 3, Qualcomm's driver, 1 start of 6". The option is off by default and makes the phone "warmer in menus". Swap2-Native made it opt-in on 2026-11-21 because on by default it kept the GPU clock higher in menus (heat). | 1 start of 6 | measured-same-soc | F/raw/branch/android/wiki/Game-Zelda-Ocarina-of-Time.md ; SW/blob/main/dm/games/0400486024DEC000/README.md | 2026-11-18 to 2026-11-21 | AYN Odin 3, System Driver v800.72, outside Kokiri Forest |
| ocarina-measurements-22 | Swap2-Native README, POCO F7 Ultra: "about 30 fps in Kokiri Forest (the 30 fps cap); 17-18 fps in its heaviest views (Qualcomm 891.14)". | 30 fps (cap); 17-18 fps | measured-same-soc | SW (README) | read 2026-12-02 | POCO F7 Ultra, Snapdragon 8 Elite, custom Qualcomm 891.14 |
| ocarina-measurements-23 (key) | POCO F7 Ultra, Hyrule Field with the grass drawn: 25.1-25.3 fps (GPU p50 34.7-34.9 ms) with `DM_VK_CHUNK` 200 and 22.4-22.6 fps (36.9-37.0 ms) at 600 on Qualcomm 891.14. Release 0.2.0-beta: "Without the grass and the fog, Hyrule Field goes from about 22 to 28 fps on a POCO F7 Ultra." The note's own verdict: "Open: 30 fps needs 3-5 ms off the GPU on either driver." | 22.4-25.3 fps with grass; about 28 without grass and fog | measured-same-soc | SW/blob/main/dm/games/0400486024DEC000/README.md ; SW/releases (0.2.0-beta) | 2026-11-22 ; 2026-11-24 | POCO F7 Ultra, Adreno 830, 16 GB, 30 cap, two runs each |
| ocarina-measurements-24 | Grass level in Hyrule Field (level changed every 32 s): Qualcomm 891.14 High / Medium / Low / None 25.6 / 26.1 / 27.7 / 28.0 fps, GPU p50 34.7 / 33.8 / 31.7 / 31.7 ms; Turnip V39 22.5 / 23.6 / 25.1 / 25.0 fps, GPU 37.1 / 35.5 / 33.6 / 33.6 ms. The setting is "Grass and plants" (Graphics › Scene; high, medium, low, none), live. | +2.4 fps and -3.0 ms from High to None | measured-same-soc | SW game note | 2026-11-22 | POCO F7 Ultra, window 250+130 s, three runs, no crash |
| ocarina-measurements-25 | Volume fog off in Hyrule Field on Turnip V39: GPU 37.3 to 35.2 ms a frame, 22.6-23.3 to 24.2-24.4 fps (game compute 7.0 to 4.7 ms). | -2.1 ms; about +1.5 fps | measured-same-soc | SW game note | 2026-11-22 | POCO F7 Ultra, 12 profiled frames each |
| ocarina-measurements-26 | Scene size with grass drawn. Hyrule Field on 891.14: 540p 24.9 fps (GPU 34.8 ms), 480p 25.7 (32.8), 360p 27.6 (31.4; frame 35.9 ms). On V39: 22.2 / 25.1 / 25.5-26.0 fps. Kokiri on V39: 20.6 / 20.3 / 21.6 fps. "Resolution alone does not reach 30 fps here." At 360p the frame stays 4-5 ms above the GPU's time. | +2.7 fps from 540p to 360p | measured-same-soc | SW game note | 2026-11-22 | POCO F7 Ultra, scene 976x549 / 854x480 / 683x384 |
| ocarina-measurements-27 | Dropping the mesh draws reaches 30 in Hyrule Field: full fallback GPU 37.2 ms / 23.2 fps; emulated draws dropped 26.4 ms / 30.0 fps; `DM_VK_MESH_DRAWS=0` 26.3 ms / 30.0 fps. Split: pulling draws 2.1 ms, task and mesh compute 6.9 ms, controller and pass breaks 1.9 ms. "Mesh geometry" off removes much of the foliage, falling leaves and some objects. | 23.2 to 30.0 fps; -10.9 ms | measured-same-soc | SW game note ; SW/releases (0.1.9.1-beta) | 2026-11-22 ; 2026-11-17 | POCO F7 Ultra, Turnip V39, grass on, one run each |
| ocarina-measurements-28 | Hyrule Field on a cool phone (33-37 °C), A B A B, window 250+60 s: grass off 24.9 and 26.0 fps (GPU 34.5, 33.4 ms); grass high 22.2 and 22.4 fps (36.85, 36.75 ms). "two small fallback and wait levers, neither near 30 fps." | 22.2-26.0 fps at 33-37 °C | measured-same-soc | SW game note | 2026-11-23 | POCO F7 Ultra, Swap2-Turnip p15, APK of main 83cb654 |
| ocarina-measurements-29 | Kokiri Forest on the POCO F7 Ultra: Qualcomm 891.14 22.7 and 23.3 fps (GPU p50 36.7 ms, frame p50 43.8, p99 51.0 ms); Turnip V39 12.0-12.1 and Swap2-Turnip 12.2 fps (GPU 70.8-72.1 ms) on 21 Nov; Turnip 19.4-20.8 fps (GPU 40.1-40.7 ms) on 22 Nov. Earlier (15 Nov, 891.14): test save about 30 fps (GPU 25.2-25.8 ms); the scarecrow view 17 fps (GPU 52 ms), "the heaviest spot measured on the POCO"; Mido 41.6 fps. | 12-23 fps (21 Nov); 30 light, 17 heaviest (15 Nov) | measured-same-soc | SW game note | 2026-11-15 to 2026-11-22 | POCO F7 Ultra, 16 GB |
| ocarina-measurements-30 | Castle Town on the 16 GB POCO F7 Ultra (891.14): about 14.5 fps, GPU-bound; about 12 fps with a 1280 MiB image cache; on entry the game "fell to 0.1-0.5 fps for minutes" with 5.9 GiB of the process in swap. 0.2.0.1 with RAM saving: 16-18 fps at another spot. | about 14.5 fps; 0.1-0.5 fps swap episode | measured-same-soc | SW game note ; SW/releases (0.2.0.2-beta) | 2026-11-24 ; 2026-11-25 | POCO F7 Ultra, 16 GB, Qualcomm 891.14 |
| ocarina-measurements-31 (key) | Thermal A/B on the POCO F7 Ultra, each run from a cold state (CPU zones at or below 40 °C, battery at or below 30 °C): 1 minute of title then 6 minutes in Link's house, camera still. Default (GPU floor 100): fps p50 / p10 28.5 / 27.6, GPU 34.5 ms, max CPU / GPU zone 98.0 / 92.6 °C, battery 30.0 to 37.0 °C, lowest CPU caps 1555 / 1401 MHz. Floor 0: 30.7 / 30.4 fps, 32.1 ms, 91.9 / 83.4 °C, battery +5.6 °C, caps 1996 / 1958 MHz: the coolest run at the same frame rate, one clean run. Floor 100 + FSR 1 + 720p: 39.8 / 37.5 fps, 24.5 ms. 3 of 9 launches were killed for low memory. | CPU zone 98 °C in 7 min; floor 0 about 6 °C cooler | measured-same-soc | SW game note | 2026-11-08 | POCO F7 Ultra, Adreno 830, custom Qualcomm 891.11, early build, cooler or case not stated |
| ocarina-measurements-32 | Heat against GPU time on the POCO F7 Ultra: "Heat moves the same frame from 38 to 50 ms of GPU"; Link's house 29-31 fps (GPU 32 ms) at 17:24 and 15-22 fps (GPU 70-100 ms) in two later runs with thermal headroom 0.7-0.8 (heat "the likely cause"); a hot phone at 45 °C ran 23.8 fps. | 38 to 50 ms; 29-31 to 15-22 fps | measured-same-soc | SW game note | 2026-11-07 and 2026-11-16 | POCO F7 Ultra, 891.11 / 891.14 |
| ocarina-measurements-33 | Replacing the game's upscaler network with FSR 1 in Link's house: 37.8-38.4 fps and GPU 25.4-25.9 ms against 30.2-30.9 fps and 32.0-32.4 ms; the network (NDSR) costs about 7.8 ms a frame (24 %). | -6.5 ms; +7.5 fps indoors | measured-same-soc | SW game note | 2026-11-07 and 2026-11-08 | POCO F7 Ultra, 891.11, FSR 1 at 1536x864 |
| ocarina-measurements-34 | Frame generation in Swap2-Native: Kokiri about 30 fps without and 28.5 fps with LSFG (flow 100 %); with a 30 cap it costs about half a frame per second by the scarecrow and "shows twice the frames on screen". | -0.5 to -1.5 rendered fps | measured-same-soc | SW game note ; SW/releases (0.1.8.8-beta) | 2026-11-15 ; 2026-11-16 | POCO F7 Ultra, 891.14 |
| ocarina-measurements-35 | Game speed follows the frame step: at 21 fps under "The game's own" cap the game ran at about 0.7 of real time; with the 30 cap the hold moves to 3 vsyncs and gives a steady 20 fps at real time; at 35 fps the game ran 1.17 times real time. | 0.7x at 21 fps; 1.0x at the 20 hold | measured-same-soc | SW game note ; SW/releases (0.1.8.8-beta, 0.1.8.9-beta) | 2026-11-15 and 2026-11-16 | POCO F7 Ultra, Kokiri by the scarecrow |
| ocarina-measurements-36 | Other Adreno 830 phones in Swap2-Native's note: Redmagic 11 Air (16 GB) video at 15-30 fps (most 17-26) over 99 s; on its system driver alive at 420 s at 11 fps (GPU 67.2 ms busy); Hyrule Field 47-55 fps with mesh off and 18 fps with mesh on, GPU lost about 12 s after "Mesh geometry" was turned on. POCO on the system driver 26-34 fps and on the 891.14 alias 28-35 fps (14 Nov). Redmagic 11 Air and 10 Pro: the game is killed from outside (cause open). | 15-30 fps; 11 fps on the system driver | measured-same-soc | SW game note | 2026-11-14 to 2026-11-18 | Redmagic 11 Air (Adreno 830, 16 GB), 0.1.8.4 / 0.1.8.5-beta |
| ocarina-measurements-37 | Anka Native 0.3.0 on a POCO F8 Pro (Adreno 830, 12 GB) with Turnip: Kokiri Forest about 14 fps (4.8-5.4 before the shader page index), 20 fps not reached, lower in open areas; the game stayed in the forest 18 minutes without closing; about 10 of 10.9 GiB in use (9.6 GB with the RAM saver). | about 14 fps; 18 min | measured-same-soc | AN (README) | 0.3.0, read 2026-12-02 | POCO F8 Pro, Adreno 830, 12 GB, Turnip, .nup dump |
| ocarina-measurements-38 | Anka's device-report thread (8 comments): AYN Thor Max (Snapdragon 8 Gen 2, 16 GB) "10-20 in kokiri forest" on 0.2.2; RedMagic Astra 2 (Adreno 840, 16 GB) "17-40 in first village part" on 0.2.2 and "15-30 fps on low in first village" on 0.3.0. No Adreno 830 report from a player. | 10-20; 17-40; 15-30 fps | community-report | AN/discussions/1 | 2026-11-10 and 2026-11-21 | as stated by the reporters, Anka Turnip 1.0.0 / 1.0.1 |
| ocarina-measurements-39 | Hokkaido 0.8.0 gives no frame rate for this game. It tests on a Galaxy S25 (12 GB) from 0.6.5, says "16 GB of RAM is recommended", embeds Banana Native since 0.7.0 and recommends 0.5x resolution. | no fps figure | read-in-source-or-docs | https://github.com/pavelgajdo/Hokkaido/releases | 2026-11-28 (0.8.0) | Galaxy S25, Galaxy S26, Galaxy S24 |
| ocarina-measurements-40 | OoT Native (oot-android) v0.2.0-beta.2: AYN Thor (Adreno 740, 16 GB), bundled Turnip 27.0-devel, "stable 15 fps Kokiri Forest", goal 30+; a cold-to-3D run of 22.4 minutes (26,109 frames, 0 crashes). No Snapdragon 8 Elite data. | 15 fps; 22.4 min | measured-other-device | https://github.com/P1R4N351/oot-android | 2026-11-21 | AYN Thor, QCS8550, Adreno 740 |
| ocarina-measurements-41 | Press figure: a Reddit user's POCO F7 Ultra video "hovering around 25fps to 30fps after enabling frame generation and swapping to custom GPU drivers"; RAM "frequently spiking above 12GB". These are frame-generated frames. | 25-30 fps displayed, frame generation on | community-report | https://www.androidauthority.com/the-legend-of-zelda-ocarina-of-time-remake-android-banananative-3733371/ (Internet Archive copy) | 2026-11-10 | POCO F7 Ultra, Snapdragon 8 Elite, early Banana Native |
| ocarina-measurements-42 | Banana wiki headline: "Kokiri Forest runs at about 26-30 fps on Qualcomm's driver, and indoors about 50"; Turnip V39 Patched 18 fps (GPU 53 ms) at the same spot. The guides' numbers come from the maintainers' Snapdragon 8 Elite Gen 5 (Adreno 840) 16 GB phone. | 26-30 fps; about 50 indoors | measured-other-device | F/raw/branch/android/wiki/Game-Zelda-Ocarina-of-Time.md ; F/raw/branch/android/wiki/Tested-Devices.md | read 2026-12-02 | Adreno 840 phone, 16 GB |
| ocarina-measurements-43 | Resolution presets on the Adreno 840 phone, Kokiri path, below 45 °C at start: Quality 42.7 ms (22 fps), Performance 39.0 ms (24.4 fps), Max performance 37.2 ms (25.6 fps), Full vegetation off 41.0 ms, Native upscaler 48.7 ms; Balanced, Bilinear, Instanced draws, Classic render passes and Background pipelines changed nothing. | 42.7 / 39.0 / 37.2 ms | measured-other-device | F/raw/branch/android/wiki/Getting-Higher-FPS.md ; game note | 2026-11-12 | Adreno 840, Qualcomm 842.44 |
| ocarina-measurements-44 | Draw distance, standing captures on the Adreno 840 phone: castle market Auto 3,018 draws / GPU 33.4 ms, 50 gives 1,885 / 24.7, 25 gives 1,386 / 19.7; Hyrule Field Auto 2,345 / 27.5 ms, 300 gives 2,186 / 24.5, 100 gives 1,110 / 16.3, 50 gives 692 / 14.9. | field 27.5 to 16.3 ms at 100 | measured-other-device | game note ("Draw distance") | 2026-11-16 | Adreno 840, system driver, 20 s windows |
| ocarina-measurements-45 (key) | Walking Hyrule Field with the levers changed every 38 s: "The phone reached thermal status 3 within 5 minutes in every run, even after cooling to 40 degrees C first". Draws about 2,600-2,760 at Auto, 1,445 at Draw distance 150, 981 at 80; Shadow range 100 / 50 gives 2,382 / 2,093. First valid windows: 21.6 fps at Auto against 26.5 fps at 150 (GPU 33 against 24.8 ms). | thermal status 3 in under 5 min; 21.6 to 26.5 fps | measured-other-device | game note ("Measured with all levers") | 2026-11-16 | Adreno 840 phone, system driver, 8-minute runs |
| ocarina-measurements-46 | Link's house heat on the project's phone: 38-39 fps on a warm run and 30-33 fps at thermal status 2; at the 30 cap 30.0 fps, frame time 33.3 ms, phone 51 to 62-64 °C over a run (37-38 fps uncapped). Kokiri on 10 Nov: 19-20 fps (GPU 50-55 ms, 4,081 draws). | 38-39 to 30-33 fps at thermal status 2 | measured-other-device | F/raw/branch/android/wiki/Heat-and-Battery.md ; F/raw/branch/android/wiki/Game-Zelda-Ocarina-of-Time.md ; game note | 2026-11-10 | Qualcomm's driver, phone not named (project phone is an Adreno 840) |
| ocarina-measurements-47 | On the Adreno 840 phone "Keep cave walls" at every report ran the scripted walk at 5.4 fps (88 ms GPU busy) against 22-26 fps (36-38 ms) with it off, at about 2,600-2,800 draws. | 5.4 against 22-26 fps | measured-other-device | game note | 2026-11-13 | Adreno 840, Qualcomm 0x8034a02c |
| ocarina-measurements-48 | CPU caps alone can take 30 to 20: on a Honor PNM-N49 "a game ran at 30 fps with the main cluster at 2.5 GHz or more and dropped to 20 fps" when the warm phone capped it at 2.0-2.23 GHz (55-61 % of the top clock), with thermal status still light. | 30 to 20 fps at 2.0-2.23 GHz | measured-other-device | F/raw/branch/android/wiki/Heat-and-Battery.md | read 2026-12-02 | Honor PNM-N49 (the game note names it as the test phone, SM8850), game not named |
| ocarina-measurements-49 | Device-Reports pattern: the system driver "shows 25 to 40 fps in the logs on Adreno 830 and 840 phones". Adreno 840 medians: NX809J 30.9, NP06J 30, TB323FU 40, SM-F971B 28.7. Frame generation row (Xiaomi M154FF): 21-26 fps with it off, 14.7 with it on. | 25-40 fps medians; 14.7 with frame generation | measured-other-device | F/raw/branch/android/wiki/Device-Reports.md | mid-Nov 2026 | player logs |
| ocarina-measurements-50 (key) | On a real Switch 2 the remake targets 60 fps and holds it docked and handheld ("very stable" outside of "very tiny loading hiccups"); docked resolution is dynamic, about 1080p to 1440p; handheld 720p to 1080p with more aggressive level of detail and lower texture filtering; SMAA plus FSR 1, no DLSS. No performance or quality mode is mentioned. | 60 fps; 1080p-1440p docked; 720p-1080p handheld | measured-other-device | https://www.gamesradar.com/games/the-legend-of-zelda/zelda-ocarina-of-time-was-an-unstable-20fps-on-n64-but-the-remake-is-a-rock-solid-60fps-on-switch-2/ ; https://twistedvoxel.com/ocarina-of-time-remake-performance-switch-2/ | 2026-11-04 | Nintendo Switch 2; Digital Foundry's review as relayed by two outlets (the video itself was not opened) |
| ocarina-measurements-51 | The game's own data and behaviour fit a 60 fps design with steps down: its dynamic-resolution palettes carry "LoadThreshold 95" (Console) and 108 (Handheld), the load being the percent of a 60 fps frame (15.8 and 18.0 ms of GPU); Banana logs show the game itself switching "present interval 3 → 2" and back on phones; Banana's wiki says "The game's own limit is 60 fps." Swap2's note also carries the line "The game runs at 30 fps on the Switch." (13 Nov), which conflicts. | thresholds 95 % and 108 % of 16.7 ms | read-in-source-or-docs | SW game note ; F/issues/58 ; F/issues/264 ; F/raw/branch/android/wiki/Game-Zelda-Ocarina-of-Time.md | 2026-11-09 to 2026-11-22 | n/a |
| ocarina-measurements-52 | Caps for this game: Banana's in-game panel offers "Frame rate cap" 60 or 30 (default 60; "30 is steadier and cooler"); 40 and 45 are not offered; "With Hold 60 fps off the frame step holds 3 vsyncs (20 fps) until the frame costs under about 33 ms." Swap2-Native offers 30 and 60. | 60 or 30; 20 through the hold | read-in-source-or-docs | F/raw/branch/android/wiki/Game-Zelda-Ocarina-of-Time.md ; F/raw/branch/android/wiki/Getting-Higher-FPS.md ; game note ; SW/releases (0.1.8.9-beta) | 2026-11-12 to 2026-11-21 | n/a |
| ocarina-measurements-53 (key) | The frame is GPU-bound in normal play, with the CPU replay thread close behind, and thermal CPU caps can make the CPU the limiter. Basis: GPU busy 36.5 ms against 16.0 ms replay CPU at 3,222 draws (Fold 8); GPU 25-34 ms against about 23 ms replay CPU in heavy Kokiri views (Odin 3); 54.9 ms of recording a frame under thermal status 2 (Galaxy S25); drops to 20 fps at CPU caps of 2.0-2.5 GHz (Fold 8, Honor). | replay CPU 16-23 ms a frame at full clocks | inferred | claims 04, 08, 19, 03, 48 | 2026-11-09 to 2026-11-14 | inferred from five measurements on four devices |
| ocarina-measurements-54 (key) | No run of 20 minutes or more with temperature or clock data on any Snapdragon 8 Elite phone was found. Longest with thermal data: 7 minutes (POCO F7 Ultra, indoors), about 8 minutes (Fold 8; Adreno 840 phone in Hyrule Field), 192 s (Galaxy S25). Longest without thermal data: 18 minutes at about 14 fps (Anka, POCO F8 Pro). | 0 sustained logs; longest 7-8 min | read-in-source-or-docs | claims 31, 03, 45, 08, 37 | read 2026-12-02 | n/a |
| ocarina-measurements-55 | No community performance mod (lower LOD, shadow resolution, grass density) for the remake that a phone runner loads was found. What exists is in the runners: Banana's `DM_OOT_*` switches, Swap2's "Grass and plants", fog, "Mesh geometry" and 720p-360p scene sizes, DroidPlay's "Render scale". Swap2's note tested an "Occlusion Off" mod with no gain (37.9-38.4 against 37.8-38.3 fps) and mentions a "Dynamic FPS" mod that clamps the measured time to 1/20 s. Banana logs show a RomFS overlay folder switch (`DM_ROMFS_OVERLAY`), so file mods can be loaded in principle. | 0 performance mods found | read-in-source-or-docs | SW game note ; F/issues/264 ; F/raw/branch/android/wiki/Game-Zelda-Ocarina-of-Time.md | 2026-11-08 to 2026-11-24 | n/a |
| ocarina-measurements-56 | GameBanana lists an "Ultrawide & 16:10 Mod" for the Switch 2 game that targets the PC emulator Lichii and refers to Lichii's built-in "Dynamic FPS", "FPS Unlock" and "Max Resolution" patches. Seen in a search result only; the page did not load. | n/a | unverified-lead | https://gamebanana.com/mods/737662 | not read | PC emulator, not a phone runner |
| ocarina-measurements-57 | YouTube titles and descriptions seen in search results only: "Banana Native 0.3.0: Ocarina of Time a 30 FPS en ANDROID" (Odin 3 Max, 10-12 to about 30 fps); "Zelda Hits 50 FPS & Gets Its Grass Back: Banana Native 0.3.13"; a Swap2-Native video on an 8 Elite Gen 5 device at 20-60 fps. None names a Fold 7 or gives Hyrule Field numbers. | n/a | unverified-lead | https://www.youtube.com/watch?v=dkA3u1izWjg ; https://www.youtube.com/shorts/858rU4BpYgY | not read | search snippets |
| ocarina-measurements-58 | The Fold 7's Android 17 stock driver build (2026-06-22) is newer than the Galaxy S25 build f61dec9117 (timestamp 1774510019, 2026-03-26) on which Banana logs show the game running at a 30 median on the system driver, so the system-driver route is probably open on the Fold 7. Its numeric `driver.version` (Banana's gate is 0x80320000; Odin 3 reports 0x80320048, OnePlus Pad 3 0x8032004a) was not read. | build 2026-06-22 against 2026-03-26 | inferred | claims 02, 08 ; game note (driver gate) | 2026-11-12 to 2026-11-15 | inferred from build timestamps |
| ocarina-measurements-59 | Expectation for a bare Fold 7 on today's releases: 30 fps indoors, in dungeons and on light Kokiri paths while cool; the 20 fps hold in Kokiri village, Hyrule Field and Castle Town at stock settings; a held 30 outdoors needs the distance levers and a GPU near its top clock. If GPU time scales with the inverse of the clock, the 19.9 ms five-switch frame becomes about 28 ms at 734 MHz (holds 30) and 36-45 ms at 578-461 MHz (does not). | 30 light / 20 heavy; break-even near 630 MHz for a 19.9 ms frame | inferred | claims 05, 06, 12, 13, 15, 23, 31, 45 | 2026-11-12 to 2026-11-26 | arithmetic on sourced figures; not measured |

## Short verbatim quotes

From raw project pages (verbatim):

- "The phone reached thermal status 3 within 5 minutes in every run, even after cooling to 40 degrees C first" (Banana game note, 16 Nov).
- "The phone throttled at the end (thermal status 2, CPU capped at ~2.5 GHz), which explains the 20–25 fps dips." (F/issues/53, 9 Nov).
- "Kokiri forest i was getting 30fps and now between 9-17" (F/issues/636, 25 Nov, a Galaxy S25 owner).
- "On a phone that can't hold its GPU clock (no fan), that extra work shows up as a lower frame rate." (F/issues/636, maintainer, 27 Nov).
- "With Hold 60 fps off the frame step holds 3 vsyncs (20 fps) until the frame costs under about 33 ms." (Banana game note).
- "The game's own limit is 60 fps." (Banana wiki, Ocarina page).
- "Do not use 40 or 45: they are not offered because games that step their logic by their frame time run at the wrong speed" (Banana wiki, Getting higher FPS).
- "Ocarina of Time on the system driver shows 25 to 40 fps in the logs on Adreno 830 and 840 phones" (Banana wiki, Device reports).
- "thermal status 2 / 2 / 2 (0 none … 4 critical)" and "17.8 fps; GPU busy p50/p90 31.0/87.0 ms ... replay recording 54.9 ms a frame (its CPU 32.2), 954 draws" (F/issues/264 log digest).
- "achieving playable framerates hovering around 25fps to 30fps after enabling frame generation and swapping to custom GPU drivers" (Android Authority, 10 Nov).
- "very stable" outside of "very tiny loading hiccups" (GamesRadar quoting Digital Foundry, 4 Nov).

From GitHub pages read through the summarising fetcher (quoted as it reported them):

- "No level held 30 fps on the warm Fold." and "From the second run on, the thermal engine capped the GPU at 461–578 MHz." and "The saving is real but small next to the clock." (DP/pull/421).
- "on a warm Galaxy S25 Edge, 50 % held 29.5–29.9 fps in Kokiri where 100 % ran 18.4–25.2." (DP 0.8.14 notes).
- "Without the grass and the fog, Hyrule Field goes from about 22 to 28 fps on a POCO F7 Ultra." (SW release 0.2.0-beta).
- "Open: 30 fps needs 3-5 ms off the GPU on either driver." and "Resolution alone does not reach 30 fps here." (SW game note, 22 Nov).
- "It was the coolest run (peak cpu zone about 6 C lower, battery 1.4-2.4 C less) at the same frame rate" (SW game note, floor 0 run, 8 Nov).
- "Heat moves the same frame from 38 to 50 ms of GPU" (SW game note).
- "a locked 30 fps, frame p50 33.3 / p95 33.65 / max 34.5 ms, at hold 2" and "Those stretches fall to 20 fps." (DP/issues/195, Odin 3).
- "The game runs at 30 fps on the Switch." (SW game note, 13 Nov; conflicts with the press).
- "about 30 fps in Kokiri Forest (the 30 fps cap); 17-18 fps in its heaviest views (Qualcomm 891.14)" (SW README).

## Measurement tables

Rendered frames only. "Hold" is the frame step in vsyncs of 60 Hz: hold 2 = 30 fps, hold 3 = 20 fps.

### M1. Samsung phones and foldables (the nearest analogs to a Fold 7)

| Device | GPU / RAM | Runner, version | Driver | Settings | Scene | fps | GPU ms / clock | Heat | Length | Source, date |
|---|---|---|---|---|---|---|---|---|---|---|
| Galaxy Z Fold 7 | Adreno 830 | none | n/a | n/a | n/a | not measured anywhere | n/a | n/a | n/a | claim 01 |
| Galaxy Z Fold 8 | Adreno 840 / 16 GB | DroidPlay Core main | not stated | Render scale 100 % (1440x810) | kokiri route | 21.0, 19.3 | 36.0, 47.1 ms / 646, 461 MHz | warm, thermal status 1 then 2 | not stated | DP/pull/421, Nov 12-18 |
| Galaxy Z Fold 8 | same | same | same | 85 % / 75 % / 65 % | kokiri route | 20.8, 20.9 / 20.6, 21.2 / 20.6, 20.9 | 42.6, 42.2 / 34.6, 34.5 / 36.2, 34.0 ms; 461 / 578 / 500 MHz | warm | not stated | same |
| Galaxy Z Fold 8 | same | same | same | 50 % (854x480) | kokiri route | 25.2, 20.7 | 28.6, 36.3 ms / 578, 500 MHz | warm | not stated | same |
| Galaxy Z Fold 8 | Adreno 840 / 16 GB | Banana 0.2.2 | system | defaults, PSO async 3 | opening and Kokiri | 20-48 (cache filling), dips 20-25 at the end | not stated | thermal status 2, CPU cap about 2.5 GHz at the end | about 8 min | F/issues/53, Nov 9 |
| Galaxy Z Fold 8 (SM-F971B) | Adreno 840 / 16 GB | Banana 0.2.5 | system | 30 target | Kokiri (per the wiki row) | 26.5 / 28.7 / 33.6 (min / median / max) | 36.5 ms p50 busy; replay CPU 16.0 ms; 3,222 draws | thermal status 0 / 1 / 2 | about 190 s | F/issues/58, Nov 9 |
| Galaxy S25 Edge | Adreno 830 | DroidPlay Core (earlier main) | not stated | Render scale 100 / 85 / 75 / 65 % | kokiri route | 20.4 / 19.9 / 20.6 / 20.7 | 37.6 / 45.2 / 40.7 / 41.5 ms; 734 / 525 / 607 / 566 MHz | warm | one run each | DP/pull/421, Nov 12 |
| Galaxy S25 Edge | Adreno 830 | DroidPlay Core 0.8.14 | not stated | Render scale 100 % against 50 % | Kokiri | 18.4-25.2 against 29.5-29.9 | not stated | warm | not stated | DP 0.8.14, Nov 25 |
| Galaxy S25 Edge | Adreno 830 | DroidPlay Core 0.8.14 | not stated | default | Kokiri pond | 20.0 (19.2 on 0.8.13) | not stated | not stated | not stated | same |
| Galaxy S25 (SM-S931B) | Adreno 830 / 12 GB | Banana 0.3.22 | system (f61dec9117) | Performance, 30 cap, vegetation off, Keep cave walls on, Instanced draws on, Classic render passes on, RAM saver on | not stated | 9.9 / 30 / 34 (min / median / max); last window 17.8 | 31.0 / 87.0 ms p50 / p90; replay recording 54.9 ms | thermal status 2 throughout, red dot | about 192 s | F/issues/264, Nov 14 |
| Galaxy S25 (SM-S931B / W), S25+ (SM-S936U) | Adreno 830 | Banana 0.3.0-0.3.22 | system, 842.8, Turnip V39 | unknown | unknown | log medians 30; 47.9; 33.3; 17.7 and 32 (Turnip); 29.2 before an abort | n/a | n/a | n/a | Device-Reports, mid-Nov |
| Galaxy S25 | Adreno 830 | Banana after 0.3.0 | not stated | not stated | Kokiri Forest | 9-17 (30 on 0.3.0) | n/a | n/a | n/a | F/issues/636 comment, Nov 25 (user report) |

### M2. AYN Odin 3 and OnePlus Pad 3 (Adreno 830, large devices)

| Device | Runner, version | Driver | Settings | Scene | fps | GPU ms | Source, date |
|---|---|---|---|---|---|---|---|
| Odin 3 | Banana stock 0.3.51 | system | Performance, Full vegetation off, 60 cap | Kokiri standing S1 | 30.2 (hold 2) | 30.0 busy p50 at 1050 MHz | game note, Nov 26, n = 3 |
| Odin 3 | same | system | + `DM_OOT_FOLIAGE_DISTANCE=25` | Kokiri S1 | +0.8 pace fps | 26.2 | same |
| Odin 3 | same | system | + five switches of issue 636 | Kokiri S1 | +2.2 pace fps, 10 % of frames at 60 | 19.9 | same |
| Odin 3 | Banana 0.3.0 against 0.3.51 | system | equal settings, 30 cap | Kokiri standing | 30 (cap) both | 26.5 against 31.9 | game note and F/issues/636, n = 4 per arm |
| Odin 3 | Banana 0.3.51 | Qualcomm 0x80320048 | Performance, Keep cave walls off | Deku Tree B1 / Kokiri village / Hyrule Field / Castle Town market | 30 / 20.0 / 20.1 / 22 | not given | game note, Nov 23, standing |
| Odin 3 | same | same | Keep cave walls, every report | same four | 21.8 / about 10 / 12.5 / about 15 | not given | same |
| Odin 3 | same, build of the profile's 3 | same | Keep cave walls at every 3rd report | Deku B1 / Kokiri path / forest exit | 30 / 30 / 30 | 26.1-26.2 / 25.9-26.2 / 23.9-24.1 | game note, Nov 24 |
| Odin 3 | same | same | Keep cave walls at 4 / 3 / 2 / 1, phone warm (thermal status 3) | open field | 17.2 / 16.2 / 14.4 / 11.9 | not given | same |
| Odin 3 | Banana integration build | Qualcomm 891.14 | vegetation full / lower, 960x540 | warmed Kokiri view | 30.3 / 33.4 | 31.23 / 28.77 | game note |
| Odin 3 | nx2android switch2 | stock 0x80320048 | dynamic resolution off | Kokiri, 280 s walk | 30 locked; 20 in heavy views | 20-20.6; 25-34 in heavy views; replay CPU about 23 ms | DP/issues/195, Nov 10-11 |
| Odin 3 | Banana 0.3.1 | Turnip Mesa 27.0.0 r4 / 26.3.0 r7 | unknown | unknown | medians 30 / 19.9 | n/a | Device-Reports |
| OnePlus Pad 3 | DroidPlay Core | 0x8032004a | Render scale 100 % | kokiri full route | 30.0 (29.9 before) | 25.2 (25.3) | DP/pull/421 |
| OnePlus Pad 3 | DroidPlay Core | same | 960x540 and 854x480 | 20 short loads | 29.8 average | 22.8 | same |

### M3. POCO F7 Ultra (Adreno 830, 16 GB), Swap2-Native

| Date | Driver | Settings | Scene | fps | GPU p50 ms | Notes |
|---|---|---|---|---|---|---|
| Nov 7 | 891.11 | early build | Link's house | 29-31, later 15-22 | 32, later 70-100 | the later runs are attributed to heat |
| Nov 8 | 891.11 | GPU floor 100 (default) | title 1 min + Link's house 6 min | p50 28.5 / p10 27.6 | 34.5 | CPU zone max 98.0 °C, GPU zone 92.6 °C, battery 30.0 to 37.0 °C, CPU caps 1555 / 1401 MHz |
| Nov 8 | 891.11 | GPU floor 0 | same | 30.7 / 30.4 | 32.1 | 91.9 / 83.4 °C, battery +5.6 °C, caps 1996 / 1958 MHz |
| Nov 8 | 891.11 | floor 100 + FSR 1 + 720p | same | 39.8 / 37.5 | 24.5 | 97.2 / 83.0 °C |
| Nov 8 | 891.11 | FSR 1 at 1536x864 against the game's network | Link's house | 37.8-38.4 against 30.2-30.9 | 25.4-25.9 against 32.0-32.4 | |
| Nov 15 | 891.14 | 30 target | Kokiri (test save) | about 30; 30.0 in six runs of six | 25.2-25.8 | every frame 33.3 ms on screen |
| Nov 15-16 | 891.14 | | scarecrow facing the Deku Tree | 17-18 (18.6 to 22.8 after a fix) | 52 | heaviest spot measured |
| Nov 15-16 | 891.14 | | Mido | 34 to 41.9 uncapped; 30 at the cap | about 23 | |
| Nov 17 | 891.14 | Mesh geometry on / off | Link's porch | about 22 / 20 to 30 | 38-40 / about 30 | off removes foliage and some objects |
| Nov 17-18 | not stated | default options, mesh on | Hyrule Field, about 2 min | 26-27 | not given | |
| Nov 21 | 891.14 | | Kokiri Forest | 22.7, 23.3 | 36.7 | frame p50 43.8, p99 51.0 ms |
| Nov 21 | Turnip V39 / Swap2-Turnip | | Kokiri Forest | 12.0-12.4 | 70.7-72.1 | |
| Nov 22 | Turnip V39 / Swap2-Turnip | grass not yet drawn | Hyrule Field | 28.4-29.9 | 27.9-28.0 | 76-84 % of frames at 30 |
| Nov 22 | Turnip | | Kokiri Forest | 19.4-20.8 | 40.1-40.7 | |
| Nov 22 | 891.14 | grass drawn, chunk 200 / 600 | Hyrule Field | 25.1-25.3 / 22.4-22.6 | 34.7-34.9 / 36.9-37.0 | frame 39.0-39.3 / 43.9-44.2 ms |
| Nov 22 | 891.14 | Grass High / Medium / Low / None | Hyrule Field | 25.6 / 26.1 / 27.7 / 28.0 | 34.7 / 33.8 / 31.7 / 31.7 | |
| Nov 22 | 891.14 | scene 540p / 480p / 360p | Hyrule Field | 24.9 / 25.7 / 27.6 | 34.8 / 32.8 / 31.4 | |
| Nov 22 | Turnip V39 | fog on / off | Hyrule Field | 22.6-23.3 / 24.2-24.4 | 37.3 / 35.2 | |
| Nov 22 | Turnip V39 | full fallback / mesh draws off | Hyrule Field | 23.2 / 30.0 | 37.2 / 26.3 | picture loses the mesh-drawn objects |
| Nov 22 | 891.14 | profiled frame 3271 | Hyrule Field | n/a | 35.6 (draw passes 20.5 in 195 passes, mesh fallback 8.0, game compute 6.5) | the game waits 13-25 ms a frame on the previous fence |
| Nov 23 | Swap2-Turnip p15 | grass off / high, phone 33-37 °C | Hyrule Field | 24.9-26.0 / 22.2-22.4 | 33.4-34.5 / 36.75-36.85 | A B A B, window 250+60 s |
| Nov 24 | 891.14 | | Castle Town | about 14.5 (about 12 with a 1280 MiB image cache) | GPU-bound | swap episode at 0.1-0.5 fps on entry |

### M4. Other devices

| Device | GPU / RAM | Runner | Driver | Scene | fps | Source, date |
|---|---|---|---|---|---|---|
| POCO F8 Pro | Adreno 830 / 12 GB | Anka Native 0.3.0 | Turnip | Kokiri Forest, 18 min | about 14 | AN README |
| Redmagic 11 Air | Adreno 830 / 16 GB | Swap2 0.1.8.5-beta | custom | 99 s video | 15-30 (most 17-26) | SW note, Nov 14 |
| Redmagic 11 Air | same | Swap2 0.1.8.4 | system | 420 s | 11 (GPU 67.2 ms busy) | same |
| Redmagic 11 Air | same | Swap2 | | Hyrule Field mesh off / on | 47-55 / 18 then GPU lost | SW note, Nov 17-18 |
| RedMagic Astra 2 | Adreno 840 / 16 GB | Anka 0.2.2 / 0.3.0 | Anka Turnip | first village | 17-40 / 15-30 | AN/discussions/1 (user) |
| Banana test phone | Adreno 840 / 16 GB | Banana | Qualcomm 842.44 | Kokiri path, Quality / Performance | 22 / 24.4 | wiki, Nov 12 |
| Banana test phone | Adreno 840 | Banana | system | Hyrule Field walk, Auto / Draw distance 150 | 21.6 / 26.5 | game note, Nov 16 |
| nubia NX809J, NP06J, Lenovo TB323FU | Adreno 840 | Banana 0.3.0-0.3.22 | system | unknown | medians 30.9, 30, 40 | Device-Reports |
| AYN Thor | Adreno 740 / 16 GB | oot-android 0.2.0-beta.2 | Turnip 27.0-devel | Kokiri Forest | 15 | repo README, Nov 21 |
| AYN Thor | Adreno 740 | Banana test build | system / Turnip T30 | open world | 25 warm (GPU 36 ms) / 7.5 (GPU 82 ms) | game note (issue 249) |
| Galaxy S24 Ultra (SM-S928B / U), Lenovo TB520FU | Adreno 750 | Banana 0.3.11-0.3.20 | Turnip T30 / system | unknown | 6.7; system driver lost; 27.7 on Turnip | Device-Reports (no usable scaling) |

### M5. Heat and session length, all devices

| Device | Scene, load | What was recorded | Length | Source |
|---|---|---|---|---|
| POCO F7 Ultra (A830) | Link's house, about 30 fps | CPU zone to 98.0 °C, GPU zone 92.6 °C, battery +7 °C, CPU caps 1555 / 1401 MHz; p10 27.6 fps | 7 min | SW note, Nov 8 |
| POCO F7 Ultra (A830) | Link's house | hot phone at 45 °C: 23.8 fps; same frame 38 to 50 ms of GPU with heat | not stated | SW note, Nov 7 and 16 |
| Galaxy S25 (A830, 12 GB) | 30 cap | thermal status 2 throughout; last window 17.8 fps | 192 s | F/issues/264 |
| Galaxy S25 Edge (A830) | Kokiri | GPU clock medians 525-734 MHz at about 20 fps | not stated | DP/pull/421 |
| Galaxy Z Fold 8 (A840) | Kokiri | thermal status 1 then 2; GPU capped at 461-578 MHz; about 20 fps | not stated | DP/pull/421 |
| Galaxy Z Fold 8 (A840) | opening and Kokiri | thermal status 2, CPU cap about 2.5 GHz, 20-25 fps dips | about 8 min | F/issues/53 |
| Banana test phone (A840) | Hyrule Field walk | thermal status 3 within 5 minutes even from 40 °C | 8 min | game note, Nov 16 |
| Banana test phone | Link's house, 30 cap | 51 to 62-64 °C; uncapped 38-39 fps falls to 30-33 at thermal status 2 | "a run" | wiki |
| Odin 3 (A830) | open field, Keep cave walls on | thermal status 3 "warm": 16.2-17.2 fps | not stated | game note, Nov 24 |
| POCO F8 Pro (A830, 12 GB) | Kokiri, about 14 fps | no temperature | 18 min | AN README |

## Scene ladder for Adreno 830 (rendered frames, no frame generation)

| Rung | Scenes | Evidence on Adreno 830 | Independent measurements |
|---|---|---|---|
| Holds 30 at the cap (GPU 20-30 ms) | Link's house and other interiors | POCO F7 Ultra 29-31 fps (GPU 32 ms), 37.8-38.4 with FSR 1; nx2android on Odin 3 "20 → 30 fps in Link's house" | 2 projects, 2 devices |
| Holds 30 at the cap | Deku Tree B1 | Odin 3: 30 fps standing, GPU 26.1-26.2 ms | 1 |
| Holds 30 at the cap while cool | Kokiri light views: standing spot, the path, the forest exit, Mido | Odin 3 Banana 30.2 fps at 30.0 ms (path 25.9-26.2 ms, exit 23.9-24.1 ms); POCO F7 Ultra 30.0 at 25.2-25.8 ms; Odin 3 nx2android locked 30 over 280 s; OnePlus Pad 3 30.0 at 25.2 ms | 4 (three runners, three devices), none a bare thin phone that was warm |
| 20-29 | Kokiri village and heavy Kokiri views | Odin 3 Banana 20.0 standing; POCO 22.7-23.3 (21 Nov); warm S25 Edge 18.4-25.2 at 100 %; nx2android heavy views 20 | 4 |
| 20-29 | Hyrule Field | Odin 3 Banana 20.1 standing; POCO Swap2 22.4-25.3 with grass, 27.7-28.0 with grass low or none, 26-27 on defaults (18 Nov) | 2 |
| 20-29 | Castle Town market | Odin 3 Banana 22 standing | 1 |
| Below 20 | Castle Town on the POCO (about 14.5; 0.1-0.5 in a swap episode), the scarecrow view in Kokiri (17-18), anything on Turnip in Kokiri (12-14, Anka about 14), a throttled S25 (17.8 in the last window; a user reports 9-17) | Swap2 note, Anka README, F/issues/264 and 636 | 4 |

What moved a scene between rungs:

- Kokiri on a warm S25 Edge: Render scale 100 % to 50 % in DroidPlay Core, 18.4-25.2 to 29.5-29.9 fps (up one rung). The same change did nothing on a warm Fold 8 whose GPU was capped at 461-578 MHz.
- Hyrule Field on the POCO: grass none and fog off, about 22 to 28 fps (same rung); mesh draws off, 23.2 to 30.0 fps (up one rung, with missing foliage and objects); 540p to 360p, 24.9 to 27.6 fps (same rung).
- Hyrule Field walk on the Adreno 840 phone: Draw distance 150, 21.6 to 26.5 fps (same rung).
- Kokiri S1 on the Odin 3: five distance switches, 30.0 to 19.9 ms (stays on the 30 rung with 13 ms to spare instead of 3).
- Driver: Turnip to Qualcomm's driver in Kokiri on the POCO, about 12 to 23 fps (up one rung).
- Heat: Link's house on the POCO 29-31 to 15-22 fps (down two rungs); "Keep cave walls" at every report in Hyrule Field 20.1 to 12.5 fps (down one rung).

No source shows Hyrule Field, Kokiri village or Castle Town held at 30 fps on an Adreno 830 with the full picture drawn.

## Levers

Setting names are as the apps show them. "Expected effect" is my reading for a Fold 7 unless a measurement is quoted.

| Lever | How to apply on a Fold 7 | Expected effect on a 30 fps floor | Grade | Risk |
|---|---|---|---|---|
| Frame rate cap 30 | Banana in-game panel, "Frame rate cap": 30 (default is 60) | No more frames, but the phone stops chasing 60; "30 is steadier and cooler" (51 to 62-64 °C at the cap against 37-38 fps uncapped) | read-in-source-or-docs | none; 20 still appears through the hold when a frame costs over about 33 ms |
| Resolution: Performance, add-ons off | "Recommended" on the game's page; keep Quality, "Max resolution", "Texture pool x2" and "Full vegetation" off | Avoids about 15 ms a frame (Odin 3); this alone separates 30 from 20 in Kokiri | measured-same-soc | softer picture |
| Draw distance | Game settings › Advanced › "Draw distance" or the in-game Performance tab slider: Medium 150 or Short 80 | Hyrule Field walk 21.6 to 26.5 fps at 150 (Adreno 840); market GPU 33.4 to 24.7 ms at 50 | measured-other-device | far scenery cut off, plain horizon; "Fog at the cut" hides the line |
| All five distance switches | Draw distance Short 80, "Fog at the cut" at its strongest (the log shows `DM_OOT_FOG_AT_CUT=3`; reading 3 as Strong is my assumption), "Foliage distance" 35 %, "Model detail distance" 0.5, "Shadow range" Very short 50 | Kokiri GPU 30.0 to 19.9 ms (-34 %) on Adreno 830; the only measured way to get a wide margin under 33 ms. Not measured in Hyrule Field or Castle Town on Adreno 830 | measured-same-soc | bare distance, thick white haze |
| Foliage distance at its lowest | "Foliage distance" (the wiki lists 75, 50, 35 %; the maintainer measured 25 through `DM_OOT_FOLIAGE_DISTANCE=25`) | -3.8 ms in Kokiri (30.0 to 26.2 ms), "the best trade of these" | measured-same-soc | near grass and ferns pull in |
| Shadow range | "Shadow range" Short 100 or Very short 50 | 10-20 % fewer draws in a Hyrule Field walk; ms not measured | measured-other-device | distant shadows stop at a line |
| Keep cave walls off | Game settings › Game › "Keep cave walls (Qualcomm)" off (default) | On costs about 3 fps in the field at every 3rd report on an Odin 3 and far more on some drivers | measured-same-soc | walls, rocks and trees can vanish on Qualcomm's driver |
| Qualcomm system driver, not Turnip | Settings › GPU driver: System (Qualcomm) | Turnip is about 20 % slower (v27.0.0-R3) to about half speed (V39) in Kokiri on Adreno 830 | measured-same-soc | the Fold 7's `driver.version` against the 0x80320000 gate is unread |
| Frame generation off | leave it off | It lowers rendered frames (30 to 28.5 in Swap2; 21-26 to 14.7 in a Banana report) | measured-same-soc | none |
| Keep the GPU near its top clock by keeping the phone cool | external cooler; no case; cool room; start cold | The decisive factor: about 20 fps at 461-734 MHz on warm Samsung phones against 30 fps at 1050 MHz on the Odin 3 | inferred | none; not measured on a Fold 7 |
| Leave "Keep GPU clock up" off unless play starts stuck at 20 | Game page, Performance tab, Speed | Fixes a 1-in-6 stuck-at-20 start on an Odin 3; costs heat. On the POCO a run with no clock floor was the coolest at the same frame rate | measured-same-soc | more heat in menus |
| Smaller scene than Banana's Performance preset | Not offered in Banana (Performance is about 960x540). DroidPlay Core: launcher "Render scale" 50 %. Swap2-Native: 480p or 360p scene | Warm S25 Edge Kokiri 18.4-25.2 to 29.5-29.9 fps; POCO Hyrule Field +2.7 fps at 360p | measured-same-soc | another runner with less testing; soft picture; no help once the GPU is capped near 500 MHz |
| Swap2-Native: grass none, fog off | Graphics › Scene › "Grass and plants": none; fog off | Hyrule Field about 22 to 28 fps on the POCO F7 Ultra | measured-same-soc | still under 30; Castle Town about 14.5 fps there |
| Swap2-Native: "Mesh geometry" off | Swap2 setting | Hyrule Field 23.2 to 30.0 fps | measured-same-soc | removes much of the foliage, falling leaves and some objects |
| Community file mods | RomFS overlay folder (Banana) | None found that lowers LOD, shadows or grass; an "Occlusion Off" mod gave no gain in Swap2's test | read-in-source-or-docs | n/a |

## Contradictions with the earlier reports

1. **"No Adreno 830 driver exposes VK_EXT_mesh_shader"** (digest; research/06 §3.2, research/07 §3.1). The stock driver still has none, but Banana's game note now says Turnip v27.0.0-R3 draws Kokiri foliage "on its native mesh path" on Adreno 830, and is still about 20 % slower than the system driver. The conclusion (use the system driver) stands; the stated reason changes.
2. **"The frame is GPU-bound ... not by pixels"** (digest; research/06 §3.1, research/07 §3.1). Refined, not overturned. Pixels and the upscaler are worth a few ms on Adreno 830, which is the size of the gap at the 33 ms line: 50 % render scale took a warm S25 Edge from 18.4-25.2 to 29.5-29.9 fps; FSR 1 in place of the game's upscaler network saved 6.5 ms indoors on the POCO; 540p to 360p saved 3.4 ms in Hyrule Field. On a clock-capped warm Fold 8 scale changed nothing.
3. **"Swap2-Native ... 17-26 fps outdoors"** (research/11 §8). The current note and release notes give Hyrule Field 22.4-25.3 fps with grass and about 28 without grass and fog on the POCO F7 Ultra, and Castle Town about 14.5 fps. The Gemini lead of 22 and 28 fps (reports 09/10) is confirmed from the release notes (0.2.0-beta, 24 Nov, not 0.2.0.2).
4. **"Kokiri Forest about 26-30 fps" on Banana's system driver** (research/06, 07). Still on the wiki, but it is an Adreno 840 figure. On Adreno 830 the current release measures 30.2 fps at one standing spot with 3.3 ms to spare, 20.0 fps in the village, and one S25 owner reports 9-17 fps.
5. **"Keep GPU clock up ... 30 fps in 6 of 6 runs ... (Swap2-Native measurement)"** (kit manifest). The case was seen on an AYN Odin 3 (1 start of 6), not on a phone, and Swap2-Native's own thermal A/B on the POCO F7 Ultra found the run with no clock floor the coolest at the same frame rate. For sustained play on a bare phone the evidence leans to leaving it off.
6. **Frame caps "60/30/20/15"** (digest). For this game Banana's in-game panel offers 60 or 30; 20 is reached through the hold, not chosen. The S25 log carries `DM_FPS_HOLD60=1` while the game note says "Hold 60 fps is not offered"; unresolved.
7. **Frame generation "cost real frames (21-26 fell to 14.7)"** (digest). Confirmed for that one report (a Xiaomi with a newer GPU). Swap2-Native measures a much smaller cost on Adreno 830 (30 to 28.5 fps, or about half a frame per second at a 30 cap). Still no reason to use it for a 30 fps floor of rendered frames.
8. **The console's frame rate was not in the earlier reports.** New: 60 fps target on a Switch 2. One line in Swap2-Native's note says "The game runs at 30 fps on the Switch."; the press, the game's own thresholds and Banana's wiki say 60.

## Dead ends

- Galaxy Z Fold 7 frame rates: searched Banana's tracker ("Fold", "F966"), Device-Reports, Tested-Devices, Swap2's note, Anka's device thread, DroidPlay PR 421 and 0.8.14, Hokkaido, oot-android, web and YouTube search. Nothing.
- Galaxy S25 Ultra, S25+, OnePlus 13, Xiaomi 15, RedMagic 10 Pro, ROG Phone 9, Honor Magic7 Pro: no Ocarina frame rate. Banana lists SM-S938B only for Pokopia, SM-S936U only as an abort at 29.2, nubia NX733J only for Donkey Kong Bananza; Swap2 says only that the game is killed from outside on a Redmagic 10 Pro.
- A run of 20 minutes or more with temperature or clock data on a Snapdragon 8 Elite phone: none.
- Adreno 750 scaling: the three Device-Reports rows are a 6.7 fps Turnip log, two system-driver losses and a 27.7 Turnip median. Not usable.
- Reddit: both threads in the earlier notes (r/OdinHandheld, r/AndroidNativePorts) are blocked by robots.txt, and the search tool cannot query reddit.com.
- YouTube: titles and descriptions only; no HUD numbers could be read.
- Digital Foundry's own video and the NeoGAF thread summarising it could not be opened; two outlets relaying it were read.
- GameBanana pages for the Switch 2 game did not render (JavaScript; the render timed out).
- Notebookcheck, RetroHandhelds, Droid Gamers, Mezha: no article with measurements of this game surfaced in three searches.
- Hosts not reachable from this session's own fetcher: git.eden-emu.dev, androidauthority.com, neogaf.com, gamebanana.com (read through the research server instead, which was rate-limited for part of the session).
- A community mod that lowers LOD, shadow resolution or grass density for the remake: none found.

## Open questions

1. What GPU clock does the Fold 7's thermal engine allow after 10, 20 and 30 minutes of this game? The Fold 8 was capped at 461-578 MHz and the S25 Edge sat at 525-734 MHz.
2. Do the five distance switches hold 30 fps in Hyrule Field, Kokiri village and Castle Town on Adreno 830? They were measured only at one standing spot in Kokiri.
3. The Fold 7's numeric `driver.version` on One UI 9, and whether Banana's "Recommended" card selects the system driver there.
4. Can Banana render below its Performance preset (about 960x540)? "Max performance" is "no choice for players"; DroidPlay Core's 50 % (854x480) was what held 30 on a warm S25 Edge.
5. Does playing on the unfolded inner display change the load? v0.3.40 added foldable screen support and a "Screen shape" aspect ratio; a wider view may draw more. Not measured.
6. Is "Hold 60 fps" offered for this game in the current release, and which setting gives the fastest return from the 20 hold?
7. Does the 12 GB Fold 7 behave like the 12 GB Galaxy S25 (recording time of 54.9 ms a frame with MemAvailable under 2 GB), i.e. is part of its drop memory pressure and not heat?
8. Which is right for the console: 60 fps (press, the game's thresholds) or Swap2's "30 fps on the Switch" line?
9. With a cooler attached, does an Adreno 830 phone reproduce the Odin 3's 1050 MHz and 30.0 ms in Kokiri? No cooled-phone measurement exists.

## Sources

Banana Native (home: git.eden-emu.dev/Wick3dPhant0m/BananaNative), raw text:

- Device reports wiki: F/raw/branch/android/wiki/Device-Reports.md (rows up to v0.3.23, mid-Nov 2026; read 2026-12-02)
- Tested devices wiki: F/raw/branch/android/wiki/Tested-Devices.md (read 2026-12-02)
- Ocarina wiki page: F/raw/branch/android/wiki/Game-Zelda-Ocarina-of-Time.md (read 2026-12-02)
- Getting higher FPS: F/raw/branch/android/wiki/Getting-Higher-FPS.md (measurements of 2026-11-12)
- Heat and battery: F/raw/branch/android/wiki/Heat-and-Battery.md (read 2026-12-02)
- Game note: F/raw/branch/android/dm/games/0400486024DEC000/README.md (sections dated 2026-11-07 to 2026-11-26)
- Issue 53, Galaxy Z Fold 8 first full run: F/issues/53 (2026-11-09)
- Issue 58, SM-F971B log digest: F/issues/58 (2026-11-09)
- Issue 264, Galaxy S25 log digest: F/issues/264 (2026-11-14)
- Issue 636, low performance after 0.3.0, with the maintainer's measurements: F/issues/636 (2026-11-24 to 2026-11-27)
- Issue searches: F/issues?state=all&q=Fold and F/issues?state=all&q=F966 (read 2026-12-02)

Swap2-Native (github.com/mamcjr/Swap2-Native), through the summarising fetcher:

- README: https://github.com/mamcjr/Swap2-Native (read 2026-12-02)
- Game note: https://github.com/mamcjr/Swap2-Native/blob/main/dm/games/0400486024DEC000/README.md (entries 2026-11-05 to 2026-11-24; both halves read)
- Releases: https://github.com/mamcjr/Swap2-Native/releases (newest 0.2.0.2-beta, 25 Nov; none after 30 Nov)

DroidPlay Core and nx2android:

- https://github.com/enjoyerofslop/droidplay-core/pull/421 (opened 2026-11-12, merged 2026-11-18; read twice)
- https://github.com/enjoyerofslop/droidplay-core/releases/tag/v0.8.14 (25 Nov; read twice)
- https://github.com/enjoyerofslop/droidplay-core/issues/195 (2026-11-11)
- https://github.com/DeathKhan/nx2android/releases/tag/switch2-v1.0 (10 Nov)

Other runners:

- https://github.com/EddizEge/AnkaNative (README, release 0.3.0) and https://github.com/EddizEge/AnkaNative/discussions/1 (10-27 Nov 2026)
- https://github.com/pavelgajdo/Hokkaido/releases (0.8.0, 28 Nov)
- https://github.com/P1R4N351/oot-android (v0.2.0-beta.2, 2026-11-21)

Driver database:

- https://fauxvkdb.canonspike.com/ and https://fauxvkdb.canonspike.com/device/samsung-sm-f966u (2026-11-15)

Press:

- https://www.androidauthority.com/the-legend-of-zelda-ocarina-of-time-remake-android-banananative-3733371/ (2026-11-10, Internet Archive copy)
- https://www.androidauthority.com/banana-native-switch-2-games-android-3736047/ (2026-11-17, Internet Archive copy)
- https://www.gamesradar.com/games/the-legend-of-zelda/zelda-ocarina-of-time-was-an-unstable-20fps-on-n64-but-the-remake-is-a-rock-solid-60fps-on-switch-2/ (2026-11-04)
- https://twistedvoxel.com/ocarina-of-time-remake-performance-switch-2/ (2026-11-04)
- https://www.nintendoreporters.com/en/news/nintendo-switch-2/digital-foundry-the-legend-of-zelda-ocarina-of-time-remake-hits-1080p-60fps-lacks-dlss/ (2026-09-19, a pre-release read of trailer footage; used only as a consistency check)

Seen in search results only (not opened; unverified leads): https://gamebanana.com/mods/737662 ; https://www.youtube.com/watch?v=dkA3u1izWjg ; https://www.youtube.com/shorts/858rU4BpYgY ; https://shattered.io/zelda-ocarina-of-time-remake-android-25-30-fps-bananative-2026/ ; https://x.com/dailytechonx/status/2120207194234737011
