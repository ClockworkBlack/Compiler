# Evidence W8: What the emulation community does about heat

One research pass gathered these findings and a second, skeptical pass tried to refute each one against its sources. Where the second pass corrected a finding, the corrected wording is shown and the first wording is dropped.

| ID | Finding | Kind | Applies to | Re-check | What it means for the fix |
|---|---|---|---|---|---|
| W8-1 | DroidPlay Core's Galaxy S25 Edge (Qualcomm driver, vapor chamber) 15-minute runs of this game, standing in Kokiri Forest from thermal status 0 and battery at or under 30 °C, averaged 21.0 to 30.0 fps by build and render scale (25.6-29.7 with its final fixes at 1440x810 and 1120x630), GPU cap 660-1,050 MHz within minutes. One run per arm. Treat as an upper bound for a Fold 7. | measured | same chip (Snapdragon 8 Elite / Adreno 830), Samsung One UI, same game; a thinner Samsung phone and a different runner build, not the Fold 7 | corrected | — |
| W8-2 | The fixed GPU floor (our v0.3.54 default) gave no gain on a Galaxy S25 Edge in this game (25 against 26.5 fps, single 15-minute runs, 0.6 °C warmer) and was slower on a warm Fold 8 (17.6-17.8 against 19.9 fps); on a cool Fold 8 it was faster (26-29.5 against 21). Its effect depends on thermal headroom; in GPU-bound outdoor scenes turning it off changes little. | measured | same chip (Snapdragon 8 Elite / Adreno 830) and same kernel path for the S25 Edge; Samsung One UI general for the Fold 8 rows | corrected | — |
| W8-3 | No Banana Native release exists after v0.3.54 (28 Nov 2026): on 2 Dec the releases page still lists it first, 696 commits behind the android branch. The floor change (PR #710, merged 30 Nov) is on that branch only. The next release comes 'at least two weeks after' 28 Nov and installs as a new app, signed by the new maintainer. | documented | other (the runner project's release state; it decides what our own build must carry) | confirmed | Do not wait for upstream. Carry the floor change as a pick or patch in our own build (L2 has it), and plan for the next upstream release arriving as a separate app, not an update. |
| W8-4 | Banana Native has no Android thermal frame cap, merged or proposed. Open PR #703 (unmerged) only eases clocks: from thermal status 1 or headroom 0.80 it caps the GPU floor at 75 %, still the highest clock on our kernel, and it moves the replay thread off a throttled prime cluster. DroidPlay Core's thermal cap is live on Android: 30 fps at status 3. | read in source | Android general (runner source); the host-DCVS remark is same chip (Adreno 830) | confirmed | Write our own Android heat rule: step the frame cap 30 to 20 and cut compile threads on headroom, CPU caps and GPU cap, with hysteresis (PR #703: 0.80 on, 0.72 off). Never raise clocks when hot. |
| W8-5 | Banana Native's tracker has at least four Galaxy S25 clock or heat threads from two owners (three by one owner, who says he has a cooler): clocks of 1.4 to 2.0 GHz in play and the app's heat rule firing at Android thermal status 0 to 2. None is solved. More S25-family threads exist on other faults. No Galaxy Z Fold 7 heat report was found. | user reports | same chip (Snapdragon 8 Elite / Adreno 830), Samsung One UI, same game | corrected | — |
| W8-6 | On one One UI 8 tablet (older chip, thermal status 0) benchmark and PUBG names, Game Booster Performance with Gaming Hub, disabling GOS and 'cmd game mode performance' left Samsung's in-session clamp unchanged. An S24 Ultra owner still saw 366 MHz GPU with the battery under 25 °C, but his cooler was not over the chip (SoC 70-80 °C). On a Galaxy S25 the ceiling rose when the load was cut. | measured | Samsung One UI general (One UI 8 tablet and S24 Ultra on One UI 7; older chips) | corrected | — |
| W8-7 | GameNative has app-side CPU, GPU and bus ceilings for Samsung through Samsung's Performance SDK (levels 0-4, uncapped by default). Upstream's manifest has no uses-native-library declaration, which matters only for its modern builds (target SDK 36); legacy builds (target SDK 28) do not need it. No Samsung measurement exists. Our runner targets SDK 35 and would need the declaration. | read in source | Samsung One UI general | corrected | — |
| W8-8 | The repeated Samsung recipe for emulators (Gaming Hub or Game Booster+ reclassifying, Thermal Guardian at +2 with 'limit CPU boosting' off, Light profile, RAM Plus off, bypass charging) has no published before-and-after on any Snapdragon 8 Elite Samsung phone. Owners report Thermal Guardian 'didnt work' (S25 Ultra) and 'useless' with a cooler (S24 Ultra), and bypass charging made no difference to the clamp. | user reports | Samsung One UI general (one report is same chip: S25 Ultra) | confirmed | Present these as tests, not fixes: change one setting at a time, run 15 to 30 minutes with the runner's log, and keep only what holds the outdoor 20 fps. Do not raise Thermal Guardian before a baseline exists. |
| W8-9 | For this game Qualcomm's system driver is the lower-heat choice. On an AYN Odin 3 (Adreno 830) it held 30 fps where Turnip gave 20-21 fps with 40 ms of GPU time at 1,050 MHz, and Eden's handbook says stock drivers 'have better performance on Adreno'. 'Turnip runs cooler' is a creator's remark about PC games; nobody has published watts or temperatures at an equal frame rate. | inferred | same chip (Snapdragon 8 Elite / Adreno 830); a fan-cooled handheld, not Samsung | confirmed | Keep the Qualcomm system driver for Ocarina of Time and spend no test time on Turnip as a heat measure. |
| W8-10 | DroidPlay Core's Galaxy Z Fold 8 reached thermal status 2 within 2 minutes and 3-4 inside a 13-minute forest route from a cool start (cooler use not stated), yet held 29-30 fps at status 3-4 with reduced settings. The Galaxy S25 Ultra figure (downclock after 25-30 minutes of PS2 emulation) was not re-read. No 30-minute Switch-class run on a Fold 7 was found. | measured | Samsung One UI general (Fold 8 is the next chip; S25 Ultra is the same chip with a vapor chamber); nothing Fold 7 direct | corrected | — |
| W8-11 | Lower render scale is margin on a cool Samsung phone, not a cure for a warm one. The S25 Edge held 30.0 fps for 15 minutes at 854x480 (battery 36 °C, status 1) and 6 to 9 minutes at 75 % until its GPU cap reached 660 MHz. Warm from earlier runs it stayed near 20 fps at every scale; 960x540 saved only 15 % of GPU time. | measured | same chip (Snapdragon 8 Elite / Adreno 830), Samsung One UI, same game; a different runner build | confirmed | Keep the Performance preset (960x540). If 30 minutes fails outdoors from a cool start, cut scene load first (L5: draw distance), then scene size; do not expect resolution to rescue a warm start. |
| W8-12 | Practices to exclude as risky or myth: root-only tools that disable Samsung's throttling (the S25 Quick Tile; Bannerlator keeps 'disable thermal throttling' and 'lock GPU to max clock' behind root, a disclaimer and a temperature watchdog), disabling Samsung's health or game services over adb (re-enabled within a minute, no effect), and benchmark-name builds. Eden's own 'force maximum clocks' is off by default. | documented | Samsung One UI general and Android general | confirmed | Name these in the report as things not to do, with the reason: they need root or showed no gain on One UI 8, and a foldable with a hot battery is the wrong place to remove protections. |

## Sources and re-check notes

**W8-1**

- https://raw.githubusercontent.com/enjoyerofslop/droidplay-core/main/dm/games/0400486024DEC000/README.md (main branch, read 2026-12-02; entry dated 2026-11-18): "15-minute runs, each from Android's thermal status 0 with the battery at 30 °C or under and the thermal cap at 1,200 MHz, the phone cooled between them"; "merged, frame-step rules / Kokiri, 100 % / 25.6 / 15.3 % / 54.6 ms / between holds 2 and 3 all run, the cap at 832–734 MHz from the first minutes"
- https://raw.githubusercontent.com/enjoyerofslop/droidplay-core/main/docs/reference/frame-rate.md (main, read 2026-12-02; checks dated 2026-11-18 and 2026-11-19): "both rules held hold 2 through a 660 MHz cap, 29.7 fps and 0.8 %"; "With thermal caps of 734–1,050 MHz, both moved between holds 2 and 3"
- Notes: the research notes sections 13.5 and 13.6 (full table and caveats)
- Re-check (corrected): Read both pages 2 Dec 2026; every number is there. But 25.6-29.7 is the best build only: all arms span 21.0-30.0 fps. Scene is "Kokiri Forest standing", "one run per arm", at 1440x810 and 1120x630 (none at 960x540). The S25 Edge has a vapor chamber (Samsung newsroom, search summary), the Fold 7 none. The 'nobody published 15-30 min' negative: nothing found against it.
  - https://raw.githubusercontent.com/enjoyerofslop/droidplay-core/main/dm/games/0400486024DEC000/README.md
  - https://raw.githubusercontent.com/enjoyerofslop/droidplay-core/main/docs/reference/frame-rate.md
  - https://news.samsung.com/global/meet-the-samsung-galaxy-s25-edge-an-engineering-marvel-of-new-slim-hardware-innovation

**W8-2**

- https://github.com/enjoyerofslop/droidplay-core/pull/404 (merged 2026-11-12, re-read 2026-12-02): "Galaxy S25 Edge (Adreno 830), q262's 15-minute runs: no gain (25 fps pinned at 1,200 MHz against 26.5 with its governor), battery 0.6 °C warmer."; "The thermal engine then cut its highest clock to 461 MHz (`max_clock_mhz`, `thermal_pwrlevel` 11) ... That is below the 578–646 MHz the governor picks on its own."
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/683 (opened 2026-11-26, closed 2026-11-30): "832 MHz in Xenoblade X at a 30 fps cap on my phone (in its balanced mode), where 342 MHz holds the same 30 fps"; comment of 2026-11-26 19:12:25: "even though the FPS remains the same—it heats up extremely quickly"
- the research notes:7 "our build puts a KGSL power constraint \"highest clock\" on the game's kernel context, at the default floor of 100" (relied on for the Fold 7's path)
- Re-check (corrected): PR #404 read 2 Dec: S25 Edge and warm Fold 8 figures exact. Omitted from the same PR: "on the same Fold at a cooler 31 °C ... 26–29.5 fps against 21" and "the floor's gain depends on the phone having thermal headroom". S25 Edge was single runs. Local vka_dev.c:1404 default 100; :1350 s<=0 removes the constraint, so DM_VK_GPU_FLOOR=0 works.
  - https://github.com/enjoyerofslop/droidplay-core/pull/404
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/683
  - Banana Native F7 source: dm/gfx/vk_android/vka_dev.c:1350

**W8-3**

- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases (read 2026-12-02 with the cache bypassed): "v0.3.54 Stable ... moceure released this 2026-11-28 15:10:07 +01:00 / 696 commits to android since this release"; "There is no reinstall before that release. It comes at least two weeks after this one, and its date is announced first."
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/683 (full page, 2026-12-02): "Wick3dPhant0m closed this issue 2026-11-30 14:09:55 +01:00" by the commit of PR #710 (024b2509d82e4341df886b0f02c477ebdc5e12e2)
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/710 (re-read 2026-12-02): "With `DM_VK_GPU_FLOOR` unset, the floor is 0 (the driver's governor) where it is the KGSL constraint on a host-DCVS kernel."
- Re-check (confirmed): Releases page (cache bypassed, 2 Dec): v0.3.54 first, "702 commits to android since this release" (count moves; was 696). Tags page: nothing after 2026-11-28. API pulls/710: "merged": true, "merged_at": "2026-11-30T14:09:55+01:00", base ref "android". "It comes at least two weeks after this one" and "installs as a new app, once" are on the page. PR #710 was not run on Qualcomm's drivers.
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/tags
  - https://git.eden-emu.dev/api/v1/repos/Wick3dPhant0m/BananaNative/pulls/710

**W8-4**

- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/703.patch (PR open into `preview`, read 2026-12-02; patch 6/8 dated Sat, 28 Nov 2026): "DM_VK_GPU_FLOOR_THERMAL ... when Android thermal status reaches LIGHT or headroom >= 0.80, caps GPU clock floor at 75 %"; "thread placement: fast cluster throttled (%ld < %ld MHz), moving vk-replay to dedicated mid core %d"
- Banana Native F7 source: dm/gfx/nvn/hle_nvn.c:2272 "// Thermal cap (iOS): while the device is thermally serious or worse (NSProcessInfo thermalState >= 2) the frame step holds 30 fps"; :2043 "__attribute__((weak)) int dm_thermal_now(void) { return -1; }"
- https://raw.githubusercontent.com/enjoyerofslop/droidplay-core/main/dm/games/0400486024DEC000/README.md (read 2026-12-02): "once it reaches Android's thermal status 3 (severe), where the thermal cap closes the performance hint session"; https://raw.githubusercontent.com/enjoyerofslop/droidplay-core/main/dm/android/gfx_vk.c: "*thermal: the thermal cap holds 30 fps (plat_android.c closes the session then)"
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/683 (2026-11-26): "On a host-DCVS kernel the KGSL floor is all or nothing ... so 25, 50 and 75 % are all the highest clock."
- Re-check (confirmed): Local hle_nvn.c:2043 weak dm_thermal_now returns -1, :2272 "Thermal cap (iOS)"; no Android override in src. PR #703 open, merged false (API); patch lines as quoted, no frame cap. DroidPlay plat_android.c: "SEVERE 2, where the frame step's thermal cap holds 30 fps". Note: Banana's launcher already has 20 and 15 fps caps (Prefs.java:471), so only the automatic step is missing.
  - Banana Native F7 source: dm/gfx/nvn/hle_nvn.c:2043
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/703.patch
  - https://raw.githubusercontent.com/enjoyerofslop/droidplay-core/main/dm/android/plat_android.c
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Prefs.java:471

**W8-5**

- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/224 (opened 2026-11-13, open; re-read 2026-12-02): "on samsung galaxy s25 ... how can I full clock or overclock my phone for better performance I have a cooler"; log digest (SM-S931B, system driver): "thermal status 0 / 0 / 0", "overlay throttle: green ×1, red ×1, yellow ×1", "[heat-throttle] perf ×1 L555: The phone was hot and slowed its CPU or GPU down"; maintainer 2026-11-22: "\"Keep GPU clock up\" (off by default) ... We are not sure it applies to your phone"
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/264 (2026-11-14) "when I'm playing it goes down to 1.7 Ghz" and /issues/372 (2026-11-16) "i get max Ghz 1.4 speed on donkey kong and pokopia" (both read by the first pass, not re-read)
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/338 (opened 2026-11-15, open; Galaxy S25 SM-S931W; digests re-read 2026-12-02): "thermal status 0 / 1 / 2", "overlay throttle: green ×1, red ×4, yellow ×3", "[heat-throttle] perf ×4"
- Tracker searches on 2026-12-02: issues?q=Fold lists Galaxy Z Fold 5 (#450) and Fold 8 (#53, #417, #14) threads only; issues?q=F966 gives only loose matches (#285 is "samsung SM-S928U")
- Re-check (corrected): Bodies and digests of #224 ("I have a cooler", thermal 0/0/0, heat-throttle), #264 ("1.7 Ghz"), #372 ("1.4"), #338 (0/1/2, heat-throttle x5) confirmed via API. But #224/#264/#372 (and #248) are one user; other S25-family threads exist (#259 S25 Plus, #132, #183, #236, #145). Reply texts not re-read. Searches F966/Fold7: fuzzy matches only; wiki mentions a Fold 7 multiplayer test.
  - https://git.eden-emu.dev/api/v1/repos/Wick3dPhant0m/BananaNative/issues/224
  - https://git.eden-emu.dev/api/v1/repos/Wick3dPhant0m/BananaNative/issues/264
  - https://git.eden-emu.dev/api/v1/repos/Wick3dPhant0m/BananaNative/issues/372
  - https://git.eden-emu.dev/api/v1/repos/Wick3dPhant0m/BananaNative/issues/338/comments
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues?q=Fold7&type=all&state=all

**W8-6**

- https://github.com/Droid-Deck/DroidDeck/issues/64 (2026-09-28; read by the first pass and independently by W3, notes W3.md:150; not re-read by me): "Tried, and none of it moved the sustained clamp"; "Not thermal: the clamp is identical at `sys.siop.level` 0, 1 and 2"
- https://xdaforums.com/t/samsung-heavy-throttling-in-games.4752883/ (published 2025-08-02, re-read 2026-12-02): "no matter what temperature it was the gpu downclocks to 366mhz and doesnt boost higher anymore"; "Battery is below 25 degrees celsius, cpu and gpu are below 80 yet after some time the phone still throttles"
- Re-check (corrected): DroidDeck #64 body (28 Sep 2026, Tab S8 Ultra, Adreno 730, One UI 8) and XDA quotes confirmed. Left out: the S24 Ultra's "cooler isnt directly mounted on the area where the chipset is", SoC "70-75 degrees". Same issue, 31 Oct, Galaxy S25: ceiling 222 MHz in session; after 720p, HDR off and a clock pin "the GPU ceiling sat at 443-734 MHz" (not ablated).
  - https://github.com/Droid-Deck/DroidDeck/issues/64
  - https://api.github.com/repos/Droid-Deck/DroidDeck/issues/64/comments
  - https://xdaforums.com/t/samsung-heavy-throttling-in-games.4752883/

**W8-7**

- https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/drivers/SamsungPerformanceDriver.kt (master, read 2026-12-02): "import com.samsung.sdk.sperf.SPerf"; "params.add(CustomParams.TYPE_CPU_MAX, level, DEFAULT_TIMEOUT_MS)"; "// Samsung driver uses integer levels (0-4)"
- https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/AndroidManifest.xml (master, read 2026-12-02): "android:appCategory=\"game\" tools:targetApi=\"29\">" followed directly by the activity comment; no uses-native-library element in the returned text (two stretches were cut by the reader)
- kit/gamenative/patches/0002-Declare-Samsung-s-Performance-SDK-library-for-Samsun.patch:8 "Without the declaration SPerf.initialize fails on Galaxy phones (\"is not accessible for the namespace\") and power control silently falls back to the no-op driver."; research/11-claude-fact-check-of-gemini-f7rk-unified.md:138 (Galaxy S24, niceandeevee/GameNative PR #25, 3 Nov 2026)
- https://sammyguru.com/gamenative-1-2-0-more-control-over-cpu-and-gpu-performance/ (2026-08-21): "its developers say the new controls can reduce heat, thermal throttling, and power consumption"
- Re-check (corrected): SamsungPerformanceDriver.kt lines confirmed (SPerf, levels 0-4, TYPE_CPU_MAX). Whole upstream manifest downloaded (12,490 bytes): no uses-native-library. But app/build.gradle.kts has flavors "legacy" with "targetSdk = 28" and "modern" with "targetSdk = 36"; the declaration rule applies only from target API 31, so legacy builds are exempt. The fork's S24 failure report could not be opened (local file only).
  - https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/AndroidManifest.xml
  - https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/build.gradle.kts
  - https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/powercontrol/drivers/SamsungPerformanceDriver.kt
  - Banana Native F7 source: android/app/build.gradle:249

**W8-8**

- https://technastic.com/improve-gaming-and-emulation-performance-one-ui-9 (2026-08-11, read by the first pass): "A community-discovered method combines Game Booster+ 2.0.00.29 with Samsung's Good Guardians utility suite and its Thermal Guardian module." (the article has no numbers)
- https://community.samsung.com/id/conversations/galaxy-s/thermal-guardian-threshold-not-working/r1_32552080 (2025-04-12, S25 Ultra; first-pass reading, the sentence also came back in a 2026-12-02 search summary): "the community say to try Thermal Guardian and it didnt work, it pass thermal threshold easly"
- https://xdaforums.com/t/samsung-heavy-throttling-in-games.4752883/ (2025-08-02, re-read 2026-12-02): "Good guardians thermal guardian is also very much useless especially with a cooler"; "I did enable bypass pd while gaming in game booster options the situation is the same when plugged in too"
- https://community.samsung.com/kr/conversations/galaxy/oneui-8-4%EC%B0%A8-%EB%B2%A0%ED%83%80-%EC%8A%A4%EC%BC%80%EC%A4%84%EB%9F%AC-%EC%99%84%EB%B2%BD%ED%95%98%EB%84%A4%EC%9A%94/r1_34490377 (2025-08-05, one owner, a native game, phone not named): "균형 모드 설정시 ... CPU클럭이 ... 대부분 900~1100MHz를 유지하며 GPU클럭은 220~604MHz까지 부하에 따라 자동으로 조절" (Balanced mode: CPU mostly 900-1,100 MHz, GPU 220-604 MHz by load; the only Game Booster report with clocks and a duration)
- Re-check (confirmed): Technastic (11 Aug 2026) read: the recipe as quoted, no numbers, "Via: Reddit". Samsung Community ID (12 Apr 2025): "it didnt work, it pass thermal threshold easly" (a complaint; a reply says the slider was misunderstood). XDA: "very much useless especially with a cooler", "the same when plugged in too". Korean thread: 900~1100MHz CPU, 220~604MHz GPU, phone not named. No before-and-after found by me either.
  - https://technastic.com/improve-gaming-and-emulation-performance-one-ui-9
  - https://community.samsung.com/id/conversations/galaxy-s/thermal-guardian-threshold-not-working/r1_32552080
  - https://xdaforums.com/t/samsung-heavy-throttling-in-games.4752883/

**W8-9**

- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/472 (re-read 2026-12-02; shipped in v0.3.50, Nov 2026): "System Driver v800.72, OoT, 6 runs: 30 fps in 6 of 6"; "Mainline Turnip v32, OoT, 1 run: unchanged (20-21 fps, 40 ms GPU at 1050 MHz, as stock)"; "Power was not measured."
- https://git.eden-emu.dev/eden-emu/eden/raw/branch/master/docs/user/Architectures.md (master, read 2026-12-02): "\"Stock\" (system) drivers will have better performance on Adreno, but compatibility will suffer."; "A cooler is always recommended."
- YouTube video id J0GcfwtGfj8 (search-engine transcript snippet only, page not opened): "with Turnip the thermals are usually much lower than what you get with the Qualcomm proprietary driver"
- the research notes:30 "AYN Odin 3 (Adreno 830, system driver), the same Ocarina of Time scene took 28 ms of GPU at 1,050 MHz (30 fps)" (relied on)
- Re-check (confirmed): PR #472 read: "System Driver v800.72, OoT, 6 runs: 30 fps in 6 of 6", "Mainline Turnip v32, OoT, 1 run: unchanged (20-21 fps, 40 ms GPU at 1050 MHz, as stock)", "Power was not measured." Eden Architectures.md sentence exact. Holds as an inference only: one scene, "about 20 s of play per run", a fan-cooled Odin 3, another driver version. Issue #546 agrees ("turnip is very,very slow").
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/472
  - https://git.eden-emu.dev/eden-emu/eden/raw/branch/master/docs/user/Architectures.md

**W8-10**

- https://raw.githubusercontent.com/enjoyerofslop/droidplay-core/main/dm/games/0400486024DEC000/README.md (read 2026-12-02; entry dated 2026-11-18): "the bench's `kokiri` route held 13 minutes from a cool start, the phone at thermal status 2 within 2 minutes and 3–4 later"
- https://www.androidauthority.com/samsung-galaxy-s25-ultra-emulator-test-3537850/ (2025-03-30; read by the first pass in an Internet Archive copy, the site blocked my re-read; both sentences also came back in 2026-12-02 search summaries): "30 minutes of high-end emulation is enough to cause the Samsung Galaxy S25 Ultra to throttle back on performance"; "we can see throttling kick in for the last two minutes of this test"
- the research notes:304 "No test of any cooler on a Galaxy Z Fold 7 (or Fold 6/8) with numbers was found." (relied on; my own searches found none either)
- Re-check (corrected): README: "held 13 minutes from a cool start, the phone at thermal status 2 within 2 minutes and 3–4 later" confirmed; the page does not mention a cooler, and at status 3-4 that phone still ran 29-30 fps at 826 MHz with reduced settings. Android Authority: HTTP 403, archive timed out; only a search summary repeats the two sentences. No Fold 7 30-minute run found.
  - https://raw.githubusercontent.com/enjoyerofslop/droidplay-core/main/dm/games/0400486024DEC000/README.md
  - https://www.androidauthority.com/samsung-galaxy-s25-ultra-emulator-test-3537850/

**W8-11**

- https://raw.githubusercontent.com/enjoyerofslop/droidplay-core/main/dm/games/0400486024DEC000/README.md (read 2026-12-02; table dated 2026-11-18): "merged / Kokiri, 50 % / 30.0 / 0.1 % / 37.8 ms / hold 2 for all 15 minutes, GPU about 25 ms at 734 MHz, the battery at 36 °C, thermal status 1"; "merged / Kokiri, 75 % / 29.2 / 2.3 % / 51.9 ms / 30 fps for 9 minutes, then about 10 % a minute once the cap reached 660 MHz"
- Same page, render-scale table of 2026-11-12 ("the phones warm from the afternoon"): "Galaxy S25 Edge (Adreno 830) / 65 % / 960x540 / 20.7 / 41.5 ms / 566 MHz"; "Hold 2 needs a GPU frame of about 28 ms, which neither warm phone reached at any level"; "the GPU frame is about 15 % shorter at 960x540 on the S25" (caveat in my notes: that build could also hold itself at 20 fps, so part of the warm gap may be the runner's)
- Re-check (confirmed): README rows read: "merged / Kokiri, 50 % / 30.0 ... battery at 36 °C, thermal status 1"; "75 % holds until the thermal cap reaches 660 MHz, 6 to 9 minutes in"; warm table 19.9-20.7 fps at all levels; "about 15 % shorter at 960x540 on the S25". Caveat: warm table is one run each, before the frame-step fixes ("the frame step stayed at hold 3"); main alone at 50 % gave 26.5.
  - https://raw.githubusercontent.com/enjoyerofslop/droidplay-core/main/dm/games/0400486024DEC000/README.md

**W8-12**

- https://xdaforums.com/t/thermal-throttling-quick-tile-s25-plus-ultra.4717811/ (2025-02-09, edited 2025-11-08; first-pass reading): "Rooted Devices Only: This app requires root access to execute system-level commands"
- https://github.com/The412Banner/Bannerlator/blob/main/README.md (main, read 2026-12-02 by the first pass): "Opt-in root tier (Magisk / KernelSU / APatch) — behind a Grant Root gate and a scroll-to-accept \"USE AT YOUR OWN RISK\" disclaimer: ... lock GPU to max clock, disable thermal throttling"
- https://github.com/Droid-Deck/DroidDeck/issues/64 (2026-09-28; via W3.md:152): "`pm disable-user com.sec.android.sdhms` is accepted ... the package is back to enabled within about a minute"
- https://git.eden-emu.dev/eden-emu/eden/raw/branch/master/src/common/settings.h (master, 2026-12-02, first-pass reading): "SwitchableSetting<bool> renderer_force_max_clock{linkage, false, \"force_max_clock\", Category::RendererAdvanced};"; repository search for "sustained" on 2026-12-02 finds only licence text (no sustained-performance setting)
- Re-check (confirmed): XDA Quick Tile (9 Feb 2025): "Rooted Devices Only". Bannerlator README: root tier behind "USE AT YOUR OWN RISK" with "lock GPU to max clock, disable thermal throttling"; watchdog "on by default". DroidDeck #64: sdhms "back to enabled within about a minute"; GOS disable and benchmark names moved nothing. Eden settings.h: renderer_force_max_clock default false. All read 2 Dec 2026.
  - https://xdaforums.com/t/thermal-throttling-quick-tile-s25-plus-ultra.4717811/
  - https://raw.githubusercontent.com/The412Banner/Bannerlator/main/README.md
  - https://github.com/Droid-Deck/DroidDeck/issues/64
  - https://git.eden-emu.dev/eden-emu/eden/raw/branch/master/src/common/settings.h

## Found by the re-check

- Banana Native's launcher already offers 20 and 15 fps caps: Prefs.java:471 "static final int[] FPS_CAPS = {0, 60, 30, 20, 15};" (v0.3.54 base, Banana Native F7 source: android/.../Prefs.java). W8.md section 2.2 says it lacks them. A manual 20 fps cap outdoors is a user setting today; only the automatic step needs a build change.
- Same chip, Samsung, read over adb (DroidDeck issue 64, comment of 31 Oct 2026, Galaxy S25): in-session ceilings GPU 222 MHz, CPU 0.96-1.36 and 1.40 GHz at thermal status MODERATE, skin about 42 °C, all kernel cooling devices at 0; they reopened seconds after the session stopped. These are the Fold 7 log's cap values.
- In that S25 report the in-session GPU ceiling rose from 222 to 443-734 MHz after the load was cut (720p, HDR off) with a clock pin; the three changes were not separated. It is the one same-chip sign that lower load raises Samsung's ceiling. https://api.github.com/repos/Droid-Deck/DroidDeck/issues/64/comments
- GameNative builds legacy flavors with targetSdk 28 and modern flavors with targetSdk 36 (app/build.gradle.kts lines 136-160, master, 2 Dec 2026). Only target API 31 or later needs uses-native-library for Samsung's SDK. Our runner has targetSdk 35 (android/app/build.gradle:249), so it needs the declaration.
- PR #710 was tested on Turnip only ("Qualcomm's drivers: nothing changes there"), and issue #683 says GPU-bound Kokiri Forest ran the "same fps and GPU time" with the floor adapting. On the Fold 7's system driver the floor-off change is untested upstream; expect its saving in menus and light scenes, not outdoors.

## Open questions

- Fold 7, system driver, floor off: does the governor hold enough clock outdoors, or does the game sit at 20 fps with the GPU cap high and the clock low (the lock-in DroidPlay Core documents on the Galaxy S25 Edge)?
- Do the Fold 7's CPU and GPU caps appear at thermal status 0 to 2, as Galaxy S25 owners report, and do they lift within seconds of closing the app?
- Does Samsung's Performance SDK load from our app on the Fold 7 once the library is declared with uses-native-library, and does a CPU maximum level keep 30 fps indoors?
- Is our build classed as a game by One UI, and do Game Booster's Balanced and Performance modes change the caps the runner's log shows?
- What happens between minute 15 and minute 30 of this game on a Samsung Adreno 830 phone? No project or reviewer has published it.
- What do the two Fold 7 Reddit threads (r/EmulationOnAndroid 1r471t6, r/GalaxyFold 1lwt73s) actually report? Reddit and its mirrors were unreadable in both passes; only search snippets exist.
- DroidPlay Core's Android thermal cap: its plat_android.c was not read, so the exact status mapping (the game page says status 3) is taken from the project's page, not from code.
