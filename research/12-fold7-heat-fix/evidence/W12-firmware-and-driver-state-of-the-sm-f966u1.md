# Evidence W12: Firmware and driver state of the SM-F966U1

> *Corrected 3 Dec 2026:* 3 statements below were overturned by later work; each is marked where it stands.

One research pass gathered these findings and a second, skeptical pass tried to refute each one against its sources. Where the second pass corrected a finding, the corrected wording is shown and the first wording is dropped.

| ID | Finding | Kind | Applies to | Re-check | What it means for the fix |
|---|---|---|---|---|---|
| W12-1 | Android 17 is out for the unlocked model. Samsung's own log for SM-F966U1 lists One UI 8.5 (F966U1UEU9BZDN, 13 May 2026) and One UI 9 on Android 17 (F966U1UEUCCZIH, 6 Oct 2026; F966U1UEUDCZJB, 5 Nov; F966U1UESECZK2, 17 Nov, the newest on 2 Dec). The phone is simply not updated. The earlier project claim holds; its "7 Nov" is a tracker's build date. | documented | Fold 7 direct (SM-F966U1, Samsung's own page for the unlocked model) | confirmed | Read Settings > About phone > Software information before any test. Write One UI version, build number and patch level into every test record. Do not let the phone update in the middle of a test series. |
| W12-2 | Updating gives no better GPU clock control. One UI 9's driver (build 0603ba43d2, 22 June 2026, V@0800.64.8, Vulkan 512.800.64) is seen on a US unlocked Fold 7. Its full 171-entry extension list has the same twelve QCOM extensions as ours and no VK_QCOM_queue_perf_hint. The One UI 8.5 driver (800.64.7) and Qualcomm's own October 2026 package 891.14 lack it too. | measured | Fold 7 direct (build seen on SM-F966U1 and SM-F966U; the extension list is by build hash, read from carrier Fold 7 and S25 reports) | confirmed | Fix the GPU clock floor in our own build on the present firmware (off by default on this kernel). Do not wait for a system driver, and do not load a Qualcomm package to get the hint. |
| W12-3 | Nothing shows One UI 9 running cooler or throttling later. An S25+ on Android 17 at thermal status 0 runs this game under the same 1996 and 1958 MHz CPU ceiling our log tops out at. An S25 on Android 17 reaches status 2 with the same kernel floor at 100. Samsung's notes for all 18 unlocked builds never mention heat. No before-and-after measurement exists. | user reports | same chip (Snapdragon 8 Elite / Adreno 830): Galaxy S25 and S25+ on One UI 9; no Fold 7 log on One UI 9 from this app was found | confirmed | Do not count on an update for the 30 and 20 fps targets. Reach them with a cool start, our build's changes and cooling. Treat any update as a variable to measure, not as a fix. |
| W12-4 | The test phone is almost certainly still on One UI 8.0. Its driver (build 4316f069ec, V@0800.39) is the one Fold 7 logs show in December 2025 and January 2026. A Fold 7 log of 20 August 2026 already shows the build S25 phones carry on One UI 8.5 firmware (f61dec9117, V@0800.64.7). So: no feature update for at least 202 days, and a patch level of April 2026 at best. | inferred | Fold 7 direct (logs from SM-F966B, SM-F966U and our SM-F966U1; the One UI 8.5 link runs through S25 firmware strings) | confirmed | Confirm on the phone. If it is One UI 8.0, plan only with One UI 8.0 controls: Game Booster+ CPU and GPU clock limits need One UI 8.5. Tell the owner seven monthly security patches are missing. |
| W12-5 | An update cannot be undone. Samsung's build strings show the bootloader revision rising from 9 (last One UI 8.0 build, F966U1UES9AZC8) through 12 (last Android 16 build, F966U1UESCBZH3) to 14 (F966U1UESECZK2). A firmware tracker states that a phone on revision 14 rejects any build with a lower one. No Android 16 build with revision 13 or 14 exists. *Corrected 3 Dec 2026 (chain D10.1, D10.4, D10.5, L10.2; [firmware 01](../../13-fold7-firmware-and-android/01-firmware.md), section 1.7):* 9, 12 and 14 are three points on a longer climb. Samsung's list has the revision rising almost every month, one step at a time, from 2 (UES2AYGG, 1 Aug 2025) to 14 (UESECZK2, 17 Nov 2026); 12 is also the first One UI 9 build's (UEUCCZIH, 6 Oct 2026). This phone is on 5 (F966U1UES5AYJ3, read by `f7 doctor` on 2 Dec) [F7]. So any update is for good: the newest build would take it from 5 to 14, even the last Android 16 build to 12, and Odin and Smart Switch refuse any build below the phone's revision. | documented | Fold 7 direct (SM-F966U1 build list; the rejection rule is the tracker's statement) | confirmed | Hold the update until a cool-start baseline exists on the present firmware. Then update as a separate before-and-after step. First look at what Settings > Software update offers: One UI 8.5 or One UI 9. |
| W12-6 | Fold 7 owners reported steep battery drain about four weeks after One UI 8.5 (30 % in two hours for a 9to5Google writer); S24 and S25 owners reported the same after One UI 9. Cause unknown: it may be a later patch or an app, not slow settling. Samsung acknowledged no bug. A general Samsung US community post of January 2026 says to allow two weeks after any major update. Extra heat is inferred from the drain. | user reports | Fold 7 direct for One UI 8.5; Galaxy S24/S25 for One UI 9; Samsung One UI general for the waiting advice | corrected | — |
| W12-7 | A new GPU driver empties our runner's pipeline cache while its prewarm list survives. The cache file is dropped when the driver's cache ID differs; the list for the phone's own driver has a fixed name. So the first sessions after a firmware update compile every listed pipeline again: the storm that heated the launch and closed a run on 1 December. Not verified: that the builds' IDs differ. *Partly answered 3 Dec 2026 (chain D18.9; the [stock-driver check](../../adreno-830/notes/verification/stock-driver.verify.md), "Further findings the researcher missed", item 3):* six Qualcomm driver builds in FauxVkDB reports from other phones, Samsung's March and June 2026 builds among them, each report their own pipeline-cache ID [8E]; this phone's 512.800.39 ID has not been seen. | read in source | other: our runner's own source (v0.3.54 base), on any phone whose system driver changes | confirmed | After an update run one throwaway session on a cooler until prewarm ends, with the cool profile's prewarm limit. Look for "another driver's: started empty" in the log. Measure only after that. |
| W12-8 | Android 17 adds a Memory Limiter for all apps. On a 16 GB phone the standard limits are 10 GiB while on screen, with reclaim from 9.0 GiB (9,216 MiB), 5 GiB off screen, and 5 GiB of swap per process. A kill is recorded as "MemoryLimiter:AnonSwap". Whether Samsung's One UI 9 enforces it is not known. | documented | Android general (official Android 17 documentation); enforcement on Samsung One UI 9 unverified | corrected | — |
| W12-9 | The GPU driver changes only with firmware, and the heat manager for ordinary apps (SDHMS) appears to. Game Optimizing Service is store-updated (4.4.00.30, 27 Nov 2026) and by Samsung's text adjusts the CPU/GPU max clock during gaming. Game Booster needed an app update after One UI 8.5. That firmware matters more for heat is a judgment; no source measures it. | documented | Samsung One UI general (the SDHMS point is inferred from its release pattern) | corrected | — |
| W12-10 | Nothing in Android 17's rules for apps targeting it reaches our build (targetSdk 35), and the driver-loading library that crashed GameNative is loaded only for a custom driver. Field results on S25 phones with One UI 9 are mixed: Ocarina ran on app 0.3.13 and failed or closed on 0.3.0, 0.3.20 and 0.3.26, with no failure tied to Android 17. One UI 8.5 broke GameHub. | read in source | other: our runner's source, plus same-chip Samsung reports on Android 17; Android general for the platform rules | corrected | — |
| W12-11 | A tipster reported, and SamMobile repeated, an August 2026 update for the graphite-cooled Fold 8 Ultra to improve thermal management; one secondary site says the August build did so. Nothing shows a Fold 7 build changed heat handling. That Samsung changes throttle limits silently in firmware is plausible but unproven. | unverified | other (Galaxy Z Fold 8 Ultra; tipster-sourced) | corrected | — |
| W12-12 | VK_QCOM_queue_perf_hint is a public Khronos extension from Qualcomm, revision 1 dated 26 February 2026, ten months younger than our driver. It lets an app hint the GPU clock per queue. In the sources read it works only on the Adreno 840 driver 512.842.44. No Adreno 830 driver lists it, and no v819 or v842 driver exists on Samsung firmware for this chip. | documented | same chip (Snapdragon 8 Elite / Adreno 830) and Adreno in general | confirmed | Design the fix around the kernel power constraint as the only GPU clock control this phone will have: off by default, on only for a game that needs it. |

## Sources and re-check notes

**W12-1**

- https://doc.samsungmobile.com/SM-F966U1/034668250801/eng.html (Samsung, re-read 2 Dec 2026): "Build Number : F966U1UESECZK2 / Android version : C(Android 17) / Release Date : 2026-11-17 / Security patch level : 2026-11-05"; "F966U1UEUCCZIH ... C(Android 17) ... Release Date : 2026-10-06 ... One UI 9"; "F966U1UEU9BZDN ... B(Android 16) ... Release Date : 2026-05-13 ... One UI 8.5"
- https://samdb.org/model/SM-F966U1 (read 2 Dec 2026): "F966U1UESECZK2, released November 7, 2026 with Android 17. It is a security update on bootloader binary 14."
- session log:53 "device samsung SM-F966U1, Android 16 (SDK 36), arm64-v8a"
- README.md:58 "Stable One UI 9 / Android 17 is out for SM-F966U1 (F966U1UEUCCZIH; security build F966U1UESECZK2, 7 Nov 2026)"
- Re-check (confirmed): Samsung's page for SM-F966U1, fetched fresh on 2 Dec 2026, lists 18 builds: "F966U1UESECZK2 / C(Android 17) / Release Date : 2026-11-17", "F966U1UEUCCZIH ... 2026-10-06 ... One UI 9", "F966U1UEU9BZDN ... 2026-05-13 ... One UI 8.5". No December entry. samdb gives 7 Nov for ECZK2 and also lists a build Samsung's log omits (F966U1UESDCZJ1, 8 Oct). The README line is at :59.
  - https://doc.samsungmobile.com/SM-F966U1/034668250801/eng.html
  - https://samdb.org/model/SM-F966U1
  - README.md:59
  - session log:53

**W12-2**

- https://github.com/bryanthaboi/gen1recomp/issues/3165 (28 Nov 2026): "Device: SM-F966U1", "Renderer: OpenGL ES OpenGL ES 3.2 V@0800.64.8 (GIT@0603ba43d2, Id52d3f334b, 1782110333) (Date:06/22/26)"
- https://fauxvkdb.canonspike.com/gpu/5143-44050001/d2a62324160c6858 (read 2 Dec 2026): "Stock driver, build of 2026-06-22 ... Driver Build: 0603ba43d2", "Extensions 171", QCOM entries "VK_QCOM_filter_cubic_weights ... VK_QCOM_tile_properties, VK_QCOM_ycbcr_degamma" (twelve, no queue_perf_hint); report #2484 "Samsung Galaxy Z Fold7 ... 2026-11-15 05:42 UTC"
- https://fauxvkdb.canonspike.com/compare/5143-44050001/d2a62324160c6858/331feb137e558fbf (read 2 Dec 2026): "Extensions only in v891.14 (24)" lists VK_QCOM_elapsed_timer_query, VK_QCOM_image_processing3, VK_QCOM_tile_memory_heap, VK_QCOM_tile_shading; no queue_perf_hint
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/145 (Nov 2026, S25+ SM-S936U, Android 17, re-read 2 Dec): "driver version 0x80320040"; "GPU clock floor (VK_QCOM_queue_perf_hint): not on this device"; "host DCVS: highest clock only"
- https://github.com/Droid-Deck/DroidDeck/issues/1282 (21 Oct 2026, S25 Ultra, "Build: BP4A.251205.006.S938BXXSCCZH1"): "Adreno Vulkan Driver 512.800.64", "Driver build: f61dec9117", "Extensions: 165"
- session log:146 "GPU clock floor (VK_QCOM_queue_perf_hint): not on this device" (and :142, the same twelve QCOM extensions)
- Re-check (confirmed): gen1recomp issue 3165 (28 Nov 2026): "Device: SM-F966U1", "V@0800.64.8 (GIT@0603ba43d2 ... (Date:06/22/26)". I read FauxVkDB's full 171-entry list for that build: twelve VK_QCOM entries, no queue_perf_hint. The 891.14 compare page adds four QCOM extensions, none the hint. The March build differs from June by six present/swapchain extensions only. Banana 145: "version 0x80320040", "not on this device". The list is tied to the U1 unit by build hash.
  - https://github.com/bryanthaboi/gen1recomp/issues/3165
  - https://fauxvkdb.canonspike.com/gpu/5143-44050001/d2a62324160c6858
  - https://fauxvkdb.canonspike.com/compare/5143-44050001/d2a62324160c6858/331feb137e558fbf
  - https://fauxvkdb.canonspike.com/compare/5143-44050001/25a6e9976b97b1ba/d2a62324160c6858
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/145
  - https://github.com/Droid-Deck/DroidDeck/issues/1282

**W12-3**

- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/145 (Nov 2026, re-read 2 Dec): "device samsung SM-S936U, Android 17 (SDK 37)"; "30.0 fps ... GPU clock floor KGSL 100 % (0) ... thermal 0, headroom 0.81; CPU MHz 1996/1996 1958/1958"
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/338 (15-16 Nov 2026, re-read 2 Dec): "device: samsung SM-S931W, Android 17 (SDK 37)"; "thermal status 2 / 2 / 2"; "GPU clock floor (KGSL): 100 % (highest): 0"; "[heat-throttle] perf ... The phone was hot and slowed its CPU or GPU down; frame rate drops follow."
- session log:1444 "thermal 4, headroom 1.05; CPU MHz 1996/1996 1958/1958; GPU MHz 222/222"
- the research notes:135-140 (relied on): DroidDeck issue 64 comment of 31 Oct 2026, "Galaxy S25 (SM-S931B), Android 17": "kgsl-3d0/max_freq = cur_freq = 222 MHz out of a 1200 MHz table", "thermal status MODERATE, SKIN ~42 C"
- https://doc.samsungmobile.com/SM-F966U1/034668250801/eng.html (read 2 Dec 2026): 18 entries; the fullest say "Stability and reliability - Device behavior has been improved."; none has the words heat, thermal, temperature, GPU or game
- Re-check (confirmed): Banana 145 (SM-S936U, Android 17): "thermal 0, headroom 0.81; CPU MHz 1996/1996 1958/1958". The pair is scaling_cur_freq/scaling_max_freq (vka_perf.c:188-189), so the cap is 1996 MHz while cool. Banana 338 digests: "thermal status 2 / 2 / 2", "GPU clock floor (KGSL): 100 % (highest): 0"; some of its logs ran custom 891.14. Samsung's 18 notes have no heat word. Searches found no before-and-after numbers. Our 149 s log was still stepping when it ended.
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/145
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/338
  - https://doc.samsungmobile.com/SM-F966U1/034668250801/eng.html
  - Banana Native F7 source: dm/gfx/vk_android/vka_perf.c:188
  - session log:1444

**W12-4**

- https://github.com/azahar-emu/azahar/issues/1559 (31 Dec 2025): "Device Model - SM-F966B", "Host OS: Android API level 36", "GL_VERSION: OpenGL ES 3.2 V@0800.39 (GIT@4316f069ec, I2417731fa9, 1745604389) (Date:04/25/25)"
- https://github.com/edde746/plezy/issues/226 (10 Jan 2026): "Samsung Galaxy Fold7", "GL_VERSION='OpenGL ES 3.2 V@0800.39 (GIT@4316f069ec, I2417731fa9, 1745604389) (Date:04/25/25)'"
- https://github.com/bryanthaboi/gen1recomp/issues/1612 (20 Aug 2026): "Device: SM-F966U", "Renderer: OpenGL ES OpenGL ES 3.2 V@0800.64.7 (GIT@f61dec9117, I68b0a64d7e, 1774510019) (Date:03/26/26)"
- https://github.com/google-ai-edge/LiteRT/issues/10192 (23 Sep 2026, Galaxy S25): "Android 16, security patch 2026-08-05, samsung/pa1qxeea/pa1q:16/BP4A.251205.006/S931BXXSCCZH1_OXMCCZH1" with "V@0800.64.7 (GIT@f61dec9117"
- session log:47 "Driver Build: 4316f069ec, I2417731fa9, 1745604389 Date: 04/25/25 ... version 0x80320027, the system's driver"
- the research notes:76 (relied on): SamMobile, 23 Jan 2026, on Game Booster+ CPU and GPU settings: "all these features will only be available on devices running One UI 8.5."
- https://doc.samsungmobile.com/SM-F966U1/034668250801/eng.html : last One UI 8.0 build "F966U1UES9AZC8 / B(Android 16) / Release Date : 2026-04-14 / Security patch level : 2026-04-05"
- Re-check (confirmed): All quoted logs are real: azahar 1559 (SM-F966B, 31 Dec 2025) and plezy 226 (10 Jan 2026) show V@0800.39 GIT@4316f069ec; gen1recomp 1612 (SM-F966U, 20 Aug 2026) shows V@0800.64.7 GIT@f61dec9117; LiteRT 10192 ties that build to S931BXXSCCZH1. GitHub search finds 4316f069ec only in the two pre-May logs. 202 days checks. It stays an inference: one Fold 7 log carries the One UI 8.5 step and our log prints no build.
  - https://github.com/azahar-emu/azahar/issues/1559
  - https://github.com/edde746/plezy/issues/226
  - https://github.com/bryanthaboi/gen1recomp/issues/1612
  - https://github.com/google-ai-edge/LiteRT/issues/10192
  - https://github.com/search?q=%224316f069ec%22&type=issues&s=created&o=desc
  - https://doc.samsungmobile.com/SM-F966U1/034668250801/eng.html

**W12-5**

- https://doc.samsungmobile.com/SM-F966U1/034668250801/eng.html (read 2 Dec 2026): "F966U1UES9AZC8 / B(Android 16) / 2026-04-14"; "F966U1UESCBZH3 / B(Android 16) / 2026-09-01"; "F966U1UESECZK2 / C(Android 17) / 2026-11-17"
- https://samdb.org/model/SM-F966U1 (read 2 Dec 2026): "Binary 14 - since Nov 2026 / Binary 13 - since Oct 2026 / Binary 12 - since Aug 2026"; "A phone already on binary 14 rejects builds with a lower binary in Odin (\"SW REV CHECK FAIL\"), so it can go back to an earlier Android version only if that version has a binary 14 build."
- Re-check (confirmed): Samsung's build strings give revision 9 (F966U1UES9AZC8), C = 12 (F966U1UESCBZH3), E = 14 (F966U1UESECZK2); samdb's Bit column agrees and states the Odin rule ("SW REV CHECK FAIL"). samdb has no Android 16 build at 13 or 14. Nuance: the first One UI 8.5 build keeps revision 9 and the first One UI 9 build keeps 12, so only the newest builds lock the way back. *Corrected 3 Dec 2026 (chain D10.1, L10.2):* only for a phone already on 9 or 12. This phone is on 5 [F7], so any build it updates to raises its revision for good. Which build the updater offers is unverified.
  - https://doc.samsungmobile.com/SM-F966U1/034668250801/eng.html
  - https://samdb.org/model/SM-F966U1

**W12-6**

- https://9to5google.com/2026/06/08/galaxy-z-fold-7-battery-life-updates-problems/ (8 Jun 2026): "the phone's battery drained around 30% in just two hours, with the phone barely even being used"; "Dozens of frustrated Galaxy Z Fold 7 owners concur on Reddit that, following the most recent updates such as One UI 8.5, battery life has hit a steep decline."
- https://www.sammobile.com/news/galaxy-z-fold-7-battery-life-issues-surface-after-one-ui-8-5-update/ (9 Jun 2026): "There could be a bug of sorts behind it, but Samsung hasn't said anything on the matter just yet."
- https://community.samsung.com/us/conversations/mobile-tips/Galaxy-Mobile-Devices-Battery-Drain-After-Update/us_3456064 (Samsung Community Manager, 12 Jan 2026): "After a major software update, it's normal to notice temporary changes in battery life."; "Allow 2 full weeks for the adaptive battery to relearn your usage pattern."
- https://www.androidauthority.com/samsung-galaxy-s24-s25-one-ui-9-battery-drain-3727166/ (23 Oct 2026, archive copy): "Multiple Galaxy S25 owners are also reporting similar problems after Samsung's Android 17-based update."
- https://www.techrepublic.com/article/news-samsung-one-ui-9-battery-drain-update-complaints/ (26 Oct 2026): "Samsung has not publicly confirmed a One UI 9 battery-drain bug."
- https://source.android.com/docs/core/runtime/configure (AOSP, read 2 Dec 2026): "When the device is idle and charging, a compilation daemon runs to re-compile the application"
- Re-check (corrected): Quotes are real (9to5Google 8 Jun 2026; SamMobile 9 Jun; TechRepublic 26 Oct). Android Authority returned 403. Stretches: the sources report battery drain, not heat. A 26 May security build sits between One UI 8.5 and the reports, so four weeks of settling is not shown. The community manager's post is a general tip sheet of 12 Jan 2026, not about these reports. No fix article found.
  - https://9to5google.com/2026/06/08/galaxy-z-fold-7-battery-life-updates-problems/
  - https://www.sammobile.com/news/galaxy-z-fold-7-battery-life-issues-surface-after-one-ui-8-5-update/
  - https://community.samsung.com/us/conversations/mobile-tips/Galaxy-Mobile-Devices-Battery-Drain-After-Update/us_3456064
  - https://www.techrepublic.com/article/news-samsung-one-ui-9-battery-drain-update-complaints/

**W12-7**

- Banana Native F7 source: dm/gfx/vk_android/vka_pso.c:197 "The header names the device: a cache of another driver is dropped here (the driver would ignore it too)"; :200 "memcmp(uuid, V.props.pipelineCacheUUID, VK_UUID_SIZE)) { VLOG(\"pipeline cache %s is another driver's: started empty\""
- Banana Native F7 source: dm/gfx/vk_android/vka_pso.c:1034 "With the driver's pipeline cache warm each costs 1-4 ms on a background core; with it cold (a new driver) each is a compile, still off the"
- Banana Native F7 source: dm/gfx/vk_android/vka_fpenv.h:52 "vk_pipelines-system.keys for the phone's own driver (no tag)"
- Banana Native F7 source: dm/gfx/vk_android/vka_pso.c:920 "Z Fold 7 (16 GB, Qualcomm 0x80320027, 2026-12-01) Ocarina's first save load from a fresh cache ran two compiles at 2.4-2.8 GB available"
- Re-check (confirmed): vka_pso.c:200 drops the cache when pipelineCacheUUID differs ("is another driver's: started empty"); vka_fpenv.h:57-58 names the list "vk_pipelines-%s.keys" with "system" for the phone's driver; vka_pso.c:1034 and :920 as quoted. Our log lines 363-365 show the list is bigger than stated: "3469 pipeline keys" plus "128 shaders" of long compiles on 4 threads; line 654 shows one cold compile "took 6395 ms". Differing UUIDs remain unverified. *Partly answered 3 Dec 2026 (chain D18.9):* they differ across the six builds read on other phones; this phone's is unread.
  - Banana Native F7 source: dm/gfx/vk_android/vka_pso.c:200
  - Banana Native F7 source: dm/gfx/vk_android/vka_fpenv.h:57
  - session log:363

**W12-8**

- https://developer.android.com/about/versions/17/behavior-changes-all (re-read 2 Dec 2026): "Android 17 introduces app memory limits based on the device's total RAM"; "the description will contain the string \"MemoryLimiter:AnonSwap\""; "am memory-limiter status"
- https://source.android.com/docs/core/perf/memory-limiter (read 2 Dec 2026): "16 GB / [14336, 18432) MiB / 10,240 MiB (10 GiB) / 5,120 MiB (5 GiB) / 5,120 MiB (5 GiB) / 5,120 MiB (5 GiB)"; "memory.high ... Defaults to 90% of the platform memory limit"
- https://www.sammyfans.com/2026/08/21/samsung-android-17-per-app-memory-limits/ (21 Aug 2026): "Samsung has not confirmed when or how it will implement Android 17's broader memory limits across Galaxy devices."
- session log:47 "RAM 14.7 GiB, Android SDK 36"
- Re-check (corrected): AOSP row confirmed: "16 GB / [14336, 18432) MiB / 10,240 MiB (10 GiB) / 5,120 MiB (5 GiB) / 5,120 MiB / 5,120 MiB"; memory.high "Defaults to 90%". 90 % of 10,240 MiB is 9,216 MiB = 9.0 GiB, not 9.2. The swap limit applies "to each visible process PID cgroup". Android Developers quotes confirmed. SammyFans (21 Aug 2026): enabled on Pixels first; Samsung has not confirmed. No Galaxy field report found.
  - https://source.android.com/docs/core/perf/memory-limiter
  - https://developer.android.com/about/versions/17/behavior-changes-all
  - https://www.sammyfans.com/2026/08/21/samsung-android-17-per-app-memory-limits/

**W12-9**

- https://www.apkmirror.com/apk/samsung-electronics-co-ltd/game-optimizing-service/ (read 2 Dec 2026): "Samsung Game Optimizing Service 4.4.00.30 ... November 27, 2026"; "The app will optimise performance by adjusting the current CPU/GPU max clock."
- https://www.apkmirror.com/apk/samsung-electronics-co-ltd/samsung-device-health-manager-service/ (read 2 Dec 2026): every upload "Version:1.0.0"; variants "(arm64-v8a) (Android 16+) ... March 30, 2026", "(arm64-v8a) (Android 17+) ... April 22, 2026"
- https://www.samsung.com/us/support/troubleshoot/TSG10013044/ (Samsung US, 15 Jun 2026): "After updating your Galaxy phone or tablet to One UI 8.5, you may encounter issues accessing the Game Booster settings menu"; "Update the Game Booster app."
- the research notes:150 (relied on): DroidDeck issue 64, One UI 8 tablet: disabling com.samsung.android.game.gos was among the things where "none of it moved the sustained clamp"
- https://fauxvkdb.canonspike.com/device/samsung-sm-f966u (15 Nov 2026): "Each build shipped in a device's own software. A system update can replace it with a newer build."
- Re-check (corrected): APKMirror: Game Optimizing Service "4.4.00.30 on November 27, 2026" and "adjusting the current CPU/GPU max clock"; SDHMS variants all "1.0.0" (Android 16+ 30 Mar 2026, Android 17+ 22 Apr 2026). Samsung US page TSG10013044 (15 Jun 2026) as quoted. Not in the sources: Samsung says "during gaming", not "only for apps classed as games"; SDHMS riding on firmware is read off an upload pattern; nothing measures app update against firmware.
  - https://www.apkmirror.com/apk/samsung-electronics-co-ltd/game-optimizing-service/
  - https://www.apkmirror.com/apk/samsung-electronics-co-ltd/samsung-device-health-manager-service/
  - https://www.samsung.com/us/support/troubleshoot/TSG10013044/
  - https://fauxvkdb.canonspike.com/gpu/5143-44050001

**W12-10**

- Banana Native F7 source: android/app/build.gradle:249 "targetSdk 35"
- https://developer.android.com/about/versions/17/behavior-changes-17 (read 2 Dec 2026): "If your app targets Android 17 (API level 37) or higher ... All native files loaded using System.load() must be marked as read-only."
- Banana Native F7 source: dm/gfx/vk_android/vka_driver.c:4 "libnxadreno.so, opened here only when a driver is named: its constructor (liblinkernsbypass)" :5 "changes dlopen's page protection, which the system driver path must not see."
- https://github.com/utkarshdalal/GameNative/pull/2520 (re-read 2 Dec 2026): "SIGILL / ILL_ILLOPC at libdl.so+0x1058"; "Android 17 is not tested."; "libvortekrenderer.so also contains this constructor"
- Banana Native upstream: wiki/Device-Reports.md:37 "samsung SM-S931W / 17 / 830 / system / Ocarina of Time / 0.3.13 / Runs / 47.9"
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/338 (15 Nov 2026): "device: samsung SM-S931W, Android 17 (SDK 37)", "driver kind: custom (DM_VK_DRIVER 891.14)"
- https://piunikaweb.com/2026/05/13/one-ui-8-5-breaks-gamehub-on-galaxy-devices/ (13 May 2026, secondary): "Multiple users are reporting that updating to One UI 8.5 breaks GameHub. All games fail to boot"
- Re-check (corrected): build.gradle:249 "targetSdk 35"; Android's page limits the System.load rule to apps targeting API 37; vka_driver.c:4-5 and CMakeLists.txt:146 load libnxadreno.so only for a named driver; PR 2520 and PiunikaWeb quotes are real. Device-Reports.md:37 says Runs (0.3.13), but :39-41 list crash, out of memory and game abort on Android 17 Samsung phones, and issue 338's three logs on 0.3.26 are cut short. Nothing shows v0.3.54 or a Fold 7.
  - Banana Native F7 source: android/app/build.gradle:249
  - https://developer.android.com/about/versions/17/behavior-changes-17
  - Banana Native upstream: wiki/Device-Reports.md:37
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/338
  - https://github.com/utkarshdalal/GameNative/pull/2520
  - https://piunikaweb.com/2026/05/13/one-ui-8-5-breaks-gamehub-on-galaxy-devices/

**W12-11**

- https://www.sammobile.com/news/galaxy-z-fold-8-ultra-may-get-thermal-performance-improvements-with-august-update/ (29 Jul 2026): "According to Tarun Vats, Samsung is planning to release an update for the Galaxy Z Fold 8 Ultra in August that may improve thermal management as well as the phone's overall performance."
- https://www.sammobile.com/news/first-galaxy-z-fold-8-ultra-fold-8-update-now-available-more-users/ (12 Aug 2026): "The two phones are expected to get another update this month that will improve thermal management for better performance."
- https://doc.samsungmobile.com/SM-F966U1/034668250801/eng.html (read 2 Dec 2026): "F966U1UEUDCZJB ... Stability and reliability - Device behavior has been improved."
- Re-check (corrected): Both SamMobile quotes are real (29 Jul and 12 Aug 2026). SamMobile (5 Aug 2026) confirms graphite: "does not feature a vapor chamber". A secondary site (Nokia Poweruser, 14 Aug 2026) says the August build AZH7 "optimizes thermal management"; not checked against Samsung's note. No source says Fold 7 builds marked "Stability and reliability" changed heat handling.
  - https://www.sammobile.com/news/galaxy-z-fold-8-ultra-may-get-thermal-performance-improvements-with-august-update/
  - https://www.sammobile.com/news/first-galaxy-z-fold-8-ultra-fold-8-update-now-available-more-users/
  - https://www.sammobile.com/news/does-galaxy-z-fold-8-ultra-use-vapor-chamber-cooling/
  - https://nokiapoweruser.com/samsung-galaxy-z-fold-8-z-flip-8-august-2026-update-applock/

**W12-12**

- https://raw.githubusercontent.com/KhronosGroup/Vulkan-Docs/main/appendices/VK_QCOM_queue_perf_hint.adoc (first pass, read 2 Dec 2026): "Revision 1, 2026-02-26 (Matthew Netsch)"; "allowing it to provide hints for influencing the device's clock frequency"
- Banana Native upstream: docs/reference/frame-rate.md:668 "on the Honor PNM-N49 (Adreno 840, Android 17) ... as on Qualcomm's driver with its queue perf hint at 100"
- Banana Native upstream: android/README.md:238 "Adreno (TM) 840, Vulkan 1.4.295, Qualcomm 718a07726a (driver ID 8, version `0x8034a02c`)"
- https://fauxvkdb.canonspike.com/gpu/5143-44050001 (read 2 Dec 2026): maker packages loaded on Adreno 830 phones are "v891.14", "Qualcomm_849_adpkg", "Qualcomm-891.7", "891.11"; Samsung stock builds are those of 2025-07-21, 2026-03-26 and 2026-06-22
- Re-check (confirmed): Khronos adoc: "Last Modified Date:: 2026-02-26", "provide hints for influencing the device's clock frequency", "Revision 1, 2026-02-26 (Matthew Netsch)". frame-rate.md:668 and android/README.md:238 as quoted; 0x8034a02c decodes to 512.842.44. FauxVkDB lists ten stock builds and four maker packages for the Adreno 830, none v819 or v842. The absence statements hold only for the sources read; vulkan.gpuinfo.org was not read.
  - https://raw.githubusercontent.com/KhronosGroup/Vulkan-Docs/main/appendices/VK_QCOM_queue_perf_hint.adoc
  - Banana Native upstream: docs/reference/frame-rate.md:668
  - https://fauxvkdb.canonspike.com/gpu/5143-44050001

## Found by the re-check

- If One UI 9 enforces the Android 17 limiter, swap is capped at 5,120 MiB per process. The game's own swap on 1 December reached 4,421 MiB (4.3 GiB), so the margin is about 0.7 GiB (699 MiB). AOSP says production builds must not ship switches that disable the limits. Source: https://source.android.com/docs/core/perf/memory-limiter
- The prewarm list is larger than the 1,700 pipelines cited: the log shows "3469 pipeline keys" plus "128 shaders" of long compiles, and one cold compile "took 6395 ms". A driver change would start all of them cold. Source: scratchpad/session log:363-365 and :654
- The CPU pair in pace lines is scaling_cur_freq/scaling_max_freq (vka_perf.c:188-189). An S25+ on Android 17 shows a cap of 1996/1958 MHz at thermal status 0, so that ceiling is not a heat step and One UI 9 keeps it. Source: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/145
- Samsung's own log is not a complete build list: samdb shows a fourth Android 17 build, F966U1UESDCZJ1 (security, binary 13, 8 Oct 2026), that Samsung's page omits. Record the build number from the phone, not from the log page. Source: https://samdb.org/model/SM-F966U1
- Two update steps keep the bootloader revision: the first One UI 8.5 build F966U1UEU9BZDN is revision 9 like the last One UI 8.0 build, and the first One UI 9 build is revision 12 like the last Android 16 build. Only later builds lock the way back. *Corrected 3 Dec 2026 (chain D10.1, L10.2):* that holds for a phone on 9 or 12; this phone is on 5 (F966U1UES5AYJ3, `f7 doctor`, 2 Dec) [F7], so every update locks the way back. Source: https://doc.samsungmobile.com/SM-F966U1/034668250801/eng.html

## Open questions

- Which exact build is on the test phone? The log prints no build number, One UI version or patch level. Settings > About phone > Software information (or adb getprop ro.build.display.id) settles the One UI 8.0 inference.
- Does Samsung's One UI 9 enforce the Android 17 Memory Limiter? No field report found; adb shell am memory-limiter status on an updated Galaxy answers it.
- Did One UI 8.5 or One UI 9 change the Fold 7's skin thresholds or Samsung's heat policy table? No Fold 7 dumpsys thermalservice dump was found for any version, and the policy table is encrypted since One UI 8.
- What does the updater offer a phone on One UI 8.0: a One UI 8.5 step first, or One UI 9 at once? Samsung's public version list was not reachable from this session, so the path is unverified.
- Was the Fold 7's battery drain after One UI 8.5 fixed (by the 16 June 2026 build or later)? No follow-up report was found.
- Does Qualcomm's June 2026 build report a different pipelineCacheUUID from the April 2025 build? Assumed yes; the log line "another driver's: started empty" would prove it. *Partly answered 3 Dec 2026 (chain D18.9; the [stock-driver check](../../adreno-830/notes/verification/stock-driver.verify.md), "Further findings the researcher missed", item 3):* Samsung's June 2026 build (0603ba43d2) and five other builds in FauxVkDB reports from other phones each have their own ID [8E]; the April 2025 build's (512.800.39) was not seen, so on this phone the log line is still the proof.
- Is GameNative PR #2520 merged and in a release? The page read today did not show the merge state; the 27 November date rests on an earlier project report.
- Does Game Booster+ AP clock limitation (One UI 8.5 and later) override the runner's own kernel power constraint? Unmeasured on this chip (the Samsung-settings angle's open question).
