# GTA V frame rates measured on Snapdragon 8 Elite devices under Windows-game translation layers

> *Corrected 3 Dec 2026:* 1 statement below was overturned by later work; it is marked where it stands.

Track: GTA V. Angle: measured frame rates. Researcher notes, 2 December 2026. Every figure below comes from a page opened in this session (URL and date given) or is marked as inferred. "Prior" refers to the repository's reports 01-11 and the ledger built from them.

## Summary

1. No public, settings-documented GTA V measurement on a Galaxy Z Fold 7 exists. The only Fold 7 numbers are GameNative's uncontrolled telemetry: Legacy 219 sessions, 67% "playable", median 32 FPS; Enhanced 67 sessions, 57%, median 108 FPS (snapshot 1 Dec 2026).
2. The Legacy medians bunch at 30-32 FPS on devices of very different power (Adreno 740, 830, 840). That is the game's default VSync Half lock, not a hardware ceiling: Adreno 830 devices that evidently run unlocked show 44-63 FPS, and the 8 Gen 2 AYN Thor shows 58 FPS under a second database title against 34 under "Legacy".
3. The one same-SoC measurement with stated settings is still ETA Prime's (via Tom's Hardware, 21 Feb 2026): Lenovo Y700 Gen 4 tablet, 12 GB, 720p Normal, "just above 40 FPS", in GameHub or GameNative. No duration, no lows.
4. The best sustained data come from another bare phone (Xiaomi 17T Pro, Dimensity 9500, GameNative, 17 Oct 2026): benchmark 54.1 FPS, sustained driving 37.4-40 FPS (ratio about 0.7) with the CPU held at 1.8-2.7 GHz of 3.5/4.2 GHz. Over 15 minutes a 30 cap held 29.5 FPS with the fewest long frames; a 40 cap was worse than both 30 and uncapped.
5. GTA V under translation is CPU-bound (measured on an 8 Gen 2 handheld): the main thread sets the pace, the GPU is 40-60% busy, 1080p costs 10%. No comparable reading exists for an 8 Elite.
6. A fan-cooled handheld shows no thermal penalty in this game (CPU clocks at maximum, new thermal paste changed nothing); a bare phone loses about 30%. Applied to the same-SoC cold figures this puts an uncapped bare Fold 7 at roughly 28-40 FPS after 15+ minutes: 30 is the realistic ceiling to hold, 40 is not supported.
7. The same write-up answers three of the earlier A/B candidates on one device: ntsync off 18.7 vs 49.9 FPS; FEX code cache about 8 FPS slower; core pinning no gain. It also shows a session-length killer: without a DXVK memory budget the game died after about 8 minutes.
8. Enhanced: the FEX wiki rates it "Unplayable" because it "does not work in arm64ec Wine" (GameNative's default container type); a 30 Nov 2026 report on another vkd3d-proton stack shows a second start blocker. Enhanced tests exist only for the newer 8 Elite Gen 5 in GameHub (titles only). Nothing measured on Adreno 830.
9. The built-in benchmark (-benchmark -benchmarkFrameTimes, pass 4 only) is proven as a repeatable test under GameNative on two Android devices, neither an 8 Elite.
10. YouTube, Reddit and Facebook could not be read from this session; video evidence is limited to titles.

## Claims

Grades: measured-fold7, measured-fold7-other, measured-same-soc, measured-other-device, read-in-source-or-docs, vendor-statement, community-report, inferred, unverified-lead.

| id | statement | value | grade | source | source date | device and conditions |
|---|---|---|---|---|---|---|
| gtav-measurements-01 | No public, settings-documented GTA V frame-rate measurement on a Galaxy Z Fold 7 was found; the only Fold 7 numbers are GameNative's uncontrolled telemetry. | 0 controlled runs found | inferred | https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/ | searched 2026-12-02 | Searches of video titles, GitHub, news sites and the GameNative site |
| gtav-measurements-02 | GameNative telemetry, GTA V Legacy on the Galaxy Z Fold7: rated "Unreliable". | 147 of 219 sessions playable (67%); median 32 FPS | measured-fold7-other | https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/ | 180 days to 2026-12-01 | Uncontrolled: no resolution, cap, driver, cooling, Android version or session length published |
| gtav-measurements-03 | Same telemetry, Legacy on other Adreno 830 devices (sessions / playable / median FPS). | AYN Odin3 2,272 / 70% / 36; S25 Ultra 490 / 63% / 31; nubia NX789J 213 / 54% / 44; HONOR Magic V5 161 / 83% / 31; S25 120 / 50% / 30; S25+ 52 / 58% / 32; OnePlus PLQ110 51 / 80% / 54; Lenovo TB322FC 50 / 78% / 35; S25 Edge 46 / 89% / 46; AYANEO Pocket FIT Elite 43 / 63% / 32; Xiaomi 2510DPC44G 42 / 60% / 52; Odin3 Portal 39 / 77% / 31; OnePlus Pad 3 38 / 53% / 31; nubia NX799J 37 / 70% / 63; OnePlus 13 15 / 33% / 53 | measured-same-soc | https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/ | 180 days to 2026-12-01 | Uncontrolled telemetry; device model codes as the site prints them |
| gtav-measurements-04 | Legacy medians bunch at 30-32 FPS on six of the twelve Adreno 830 devices with 40+ sessions, and on Adreno 740 and 840 devices alike; the typical session sits at a 30 fps lock (the game's default VSync Half), not at a hardware ceiling. Devices whose users evidently run unlocked show 44-63. | 30-32 FPS cluster; unlocked group 44-63 FPS | inferred | https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/ | 2026-12-01 | From claims 03, 05 and 34 |
| gtav-measurements-05 | A third database title, "Grand Theft Auto V" (store not stated), shows the AYN Thor at a 58 FPS median against 34 FPS for "Legacy" on the same handheld; the AYN Odin3 reads 31 FPS under it. | Thor: 387 of 670 sessions (58%), 58 FPS vs Legacy 3,737 sessions, 67%, 34 FPS; Odin3: 124 of 214 (58%), 31 FPS | measured-other-device | https://gamenative.app/will-it-run/game/grand-theft-auto-v/ | 180 days to 2026-12-01 | AYN Thor = Snapdragon 8 Gen 2 (Adreno 740), fan; Odin3 = Adreno 830, fan |
| gtav-measurements-06 | GameNative telemetry, GTA V Enhanced on the Galaxy Z Fold7: rated "Works". | 67 sessions; 57% playable; median 108 FPS | measured-fold7-other | https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/ | 180 days to 2026-12-01 | Uncontrolled; no per-device Enhanced page for the Fold7 |
| gtav-measurements-07 | Same telemetry, Enhanced on other Adreno 830 devices (sessions / playable / median FPS). | AYN Odin3 412 / 58% / 57 (239 playable); S25 Ultra 193 / 56% / 59; S25+ 108 / 62% / 78; nubia NX789J 82 / 52% / 53; OnePlus PLQ110 69 / 41% / 38; OnePlus Pad 3 60 / 65% / 42; Lenovo TB322FC 48 / 33% / 119; ZTE NP05J 33 / 55% / 63; Pocket FIT Elite 32 / 56% / 53; S25 Edge 32 / 31% / none; HONOR Magic V5 32 / 50% / 47; HONOR Magic7 Pro 32 / 69% / 34; nubia NX799J 31 / 58% / 55; realme GT 7 Pro 13 / 92% / 29 | measured-same-soc | https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/ | 180 days to 2026-12-01 | Uncontrolled telemetry |
| gtav-measurements-08 | The Enhanced medians cannot be read as gameplay frame rates: on one GPU they span 29-119 FPS, and the bare Fold7 (108) reads nearly twice the fan-cooled Odin3 (57). The site does not say whether menus, launcher windows or generated frames count. | 29-119 FPS spread on Adreno 830 | inferred | https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/ | 2026-12-01 | From claims 06 and 07 |
| gtav-measurements-09 | Telemetry definitions: "playable" means the game ran more than 60 s at 15 FPS or better; the app lowers, never raises, a verdict. | 60 s; 15 FPS | read-in-source-or-docs | https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/ | 2026-12-01 | Site text |
| gtav-measurements-10 | ETA Prime, relayed by Tom's Hardware: Lenovo Y700 Gen 4 tablet (Snapdragon 8 Elite, 12 GB RAM) ran GTA V at 720p normal settings at "just above 40 FPS". The video used GameHub and GameNative; which one ran GTA V is not stated. The headline's "16GB" is the AYN Odin 3 used for other games. | just above 40 FPS at 1280x720, Normal | measured-same-soc | https://web.archive.org/web/20260719163957/https://www.tomshardware.com/video-games/pc-gaming/youtuber-successfully-runs-several-pc-games-on-snapdragon-8-elite-android-device-with-16gb-ram-the-witcher-3-spider-man-miles-morales-and-cyberpunk-2077-playable-at-720p | 2026-02-21 | Secondhand (article about video https://youtu.be/cI77Nl1B70s); tablet; duration, driver, lows and cooling state not stated |
| gtav-measurements-11 | DroiX (retailer blog) lists GTA V on the Snapdragon 8 Elite (AYN Odin 3) at 40+ FPS; no method, version or duration; the figure matches the ETA Prime relay. | "GTA V / Epic / Winlator / 720p Normal / 40+" | community-report | https://droix.net/blogs/gamenative-vs-gamehub-vs-winlator/ | 2026-04-10, updated 2026-09-04 | "Verified Game Performance Benchmarks" table without a stated test |
| gtav-measurements-12 | Two video titles by "Techzone KID" confirm GTA V tests on a Legion Y700 Gen 4 (8 Elite) in GameHub, one with GameHub 6.2.1 and "Turnip Driver v26.2.0 B10". Frame rates and durations could not be read, so report 10's "40-55 fps, 27-minute test" stays unverified. | no readable figure | unverified-lead | https://www.youtube.com/watch?v=0vHRadC4qyQ | title read 2026-12-02; upload date not available | Titles through YouTube oEmbed; second video https://www.youtube.com/watch?v=yktMIgTwsGg |
| gtav-measurements-13 | Uploader titles for 8 Elite phones claim GTA V runs, one "1080P 60FPS" on a Realme GT 7 Pro in "Winlator Amod"; others show an iQOO 13 and a 16 GB 8 Elite phone in GameHub 5.3.5. None gives a readable method, lows or session length. | "1080P 60FPS" (title claim) | community-report | https://www.youtube.com/watch?v=-4OsTAncmRw | titles read 2026-12-02; upload dates not available | Also https://www.youtube.com/watch?v=A6tuC0L0pxc , https://www.youtube.com/watch?v=CCk_Dalxh-g , https://www.youtube.com/watch?v=TSvswIN-RDs |
| gtav-measurements-14 | A user preset for the iQOO 13 (vivo I2401, Adreno 830, SM8750) lists Proton 10.0-34 arm64ec, DXVK 3.0-1-gplasync-arm64ec, VKD3D 3.0b-2763dd2, turnip 27.0.0 and "FPS:60" for GTA V. | "FPS:60" | community-report | https://github.com/YurNayt/YurNLator/issues/11 | 2026-11-20 | No resolution, preset, edition or duration |
| gtav-measurements-15 | ETA Prime, relayed by Tom's Hardware: RedMagic 11 Pro Golden Saga (Snapdragon 8 Elite Gen 5, Adreno 840, 24 GB, liquid cooling plus fan) in GameHub ran GTA V "above 70 FPS, while reaching 100 FPS in indoor scenes". | above 70 FPS; 100 FPS indoors | measured-other-device | https://web.archive.org/web/20260929150711/https://www.tomshardware.com/video-games/pc-gaming/usd1-700-liquid-cooled-phone-can-run-gta-v-at-up-to-100-fps-red-dead-2-at-50-fps-via-emulation-redmagic-11-pro-packs-24-gb-of-ram-and-pulls-more-than-40w-at-peak-load | 2026-04-05 | Newer SoC than the Fold 7; resolution and preset not stated; secondhand |
| gtav-measurements-16 | Same test, Red Dead Redemption 2 at 720p low: above 50 FPS outdoors, 40s at long draw distance in "Rise" mode; the "Diablo" profile lifted the low 40s to the low 50s while draw rose to 40 W (45 W peak), called not thermally sustainable even with a cooler. | about +25% FPS for 40 W | measured-other-device | same as claim 15 | 2026-04-05 | 8 Elite Gen 5, liquid cooling plus fan |
| gtav-measurements-17 | AYN Thor, GTA V Legacy built-in benchmark: the game is CPU-bound. Main thread 74-78% of one core, render thread 49-59%, dxvk-cs 39%, whole process 380-400% of a core, GPU 40-60% busy. | GPU 40-60% busy; no thread saturates a core | measured-other-device | https://github.com/tarikbc/gtav-android/blob/main/docs/how-it-works/PERFORMANCE.md | 2026-10-10 | Snapdragon 8 Gen 2, Adreno 740, 16 GB, fan; GameNative 1.3.0; all Low, 1280x720, VSync off; Turnip v26.0.0 R6; DXVK 2.4.1-1-gplasync |
| gtav-measurements-18 | Same rig, sampled thread time: main thread 58.7% in GTA5.exe code, 40.3% in ntdll system-call stubs (waiting on or signalling events and semaphores), 0% in D3D11; render thread 48.7% / 36.7% / 13.7% D3D11 (DXVK). FEX counters: zero fast traps, 35 SMC queries per second. | main: 58.7 / 40.3 / 0%; render: 48.7 / 36.7 / 13.7% | measured-other-device | https://github.com/tarikbc/gtav-android/blob/main/docs/how-it-works/PERFORMANCE.md | 2026-10-10 | As claim 17; 300 samples 10 ms apart |
| gtav-measurements-19 | Same rig: 1920x1080 against 1280x720 costs 10% in pass 4; the first 1080p session was killed by Android about 90 s in. | 50.1 vs 55.4 FPS; 3.3 GB free at 1080p vs 4 GB | measured-other-device | https://github.com/tarikbc/gtav-android/blob/main/docs/how-it-works/PERFORMANCE.md | 2026-10-10 | One run each |
| gtav-measurements-20 | Same rig: the Adreno governor sat at 220-475 MHz because the GPU was only 40-60% busy; holding the top level (680 MHz) raised pass 4 by 15% and the overall figure by 22% (that run kept TSO off by mistake: chain D1.9, corrected 5 Dec 2026). | 42.1 to 48.6 FPS (pass 4); 38.6 to 47.0 FPS (overall) | measured-other-device | https://github.com/tarikbc/gtav-android/blob/main/docs/how-it-works/PERFORMANCE.md | 2026-10-10 | GameNative power profile, GPU power level 8 / 8 |
| gtav-measurements-21 | Same rig: with the fan at 88% the CPU clocks stayed at maximum; new thermal paste changed nothing. A fan-cooled handheld shows no thermal penalty in this game. | 52.4 vs 55.4 FPS (inside run spread); 85.7 C average, 88 C peak vs 88.1 / 90 before | measured-other-device | https://github.com/tarikbc/gtav-android/blob/main/docs/how-it-works/PERFORMANCE.md | 2026-10-13 | CPU clocks 2.0 / 2.8 / 3.19 GHz under load |
| gtav-measurements-22 | Same rig: an ARM64EC-native DXVK 2.4.1-1 ran about 4% slower than GameNative's x86-64 DXVK build. | 41.0 / 40.5 vs 42.1 FPS (pass 4) | measured-other-device | https://github.com/tarikbc/gtav-android/blob/main/docs/how-it-works/PERFORMANCE.md | 2026-10-10 | Two runs |
| gtav-measurements-23 | Same rig: Social Club processes cost CPU and memory during play. | renderer helper 59% of a core, GPU helper 24%, launcher 12%, wineserver 38%; nine SocialClubHelper.exe hold about 5 GB | measured-other-device | https://github.com/tarikbc/gtav-android/blob/main/docs/how-it-works/PERFORMANCE.md | 2026-10-10 | Epic copy with the Rockstar launcher |
| gtav-measurements-24 | Xiaomi 17T Pro (bare phone): built-in benchmark 54.1 FPS mean at 1280x720; real driving 38-40 FPS with the CPU at 82-90 C and the big cores held at 1.8-2.7 GHz of 3.5 / 4.2 GHz. | 54.1 FPS benchmark (passes 49.5-61.1); 38-40 FPS driving | measured-other-device | https://github.com/utkarshdalal/GameNative/discussions/2173 | 2026-10-17 | Dimensity 9500, Mali-G1 Ultra, Android 16, no root; GameNative 1.3.0 own build; Steam Legacy; proton-11.0-2-arm64ec-1; FEXCore 2605 Intermediate; DXVK-Sarek 1.14.0; textures normal or lower, rest minimum |
| gtav-measurements-25 | Same phone, 15-minute city route: a 30 cap held best; a 40 cap was worse than both 30 and uncapped. | uncapped 37.4 FPS, 5.3 frames over 50 ms per 1000; cap 30: 29.5 FPS, 2.8 per 1000; cap 40: 32.2 FPS, 23.7 per 1000 | measured-other-device | https://github.com/utkarshdalal/GameNative/discussions/2173 | 2026-10-17 | ScriptHookV autodrive route; the listed container variable carries dxgi.maxFrameRate=30 (DXVK's limiter); route resolution not stated (container 1440x720) |
| gtav-measurements-26 | Same phone: turning ntsync off cost 60% of the frame rate; FEX Multiblock off cost a third; TSO off crashed. | ntsync off (PROTON_NO_NTSYNC=1) 18.7 vs 49.9 FPS; Multiblock off 33.4 vs 48.5 FPS; TSO off: crash after about 90 s | measured-other-device | https://github.com/utkarshdalal/GameNative/discussions/2173 | 2026-10-17 | Built-in benchmark, single runs, spread about 1 FPS |
| gtav-measurements-27 | Same phone: no gain from core pinning, FEX L1/L2 cache switches, DXVK async, heap prefault, or reflection/grass/population settings; the FEX code cache was about 8 FPS slower in both runs. | 0 gain; code cache about -8 FPS | measured-other-device | https://github.com/utkarshdalal/GameNative/discussions/2173 | 2026-10-17 | Built-in benchmark |
| gtav-measurements-28 | Same phone: without a working DXVK memory budget the game died after about 8 minutes; with one it passed two 45-minute benchmark soaks. | 5.4 GB GPU memory then death at about 8 min; with dxgi.maxDeviceMemory=1024 and dxgi.maxSharedMemory=1024: about 2.5 GB GPU memory, about 2 GB RAM free; budgets 512 and 2048 failed | measured-other-device | https://github.com/utkarshdalal/GameNative/discussions/2173 | 2026-10-17 | Set through the DXVK_CONFIG container variable (the container setting did not reach DXVK in that build) |
| gtav-measurements-29 | Same phone: a nearly empty battery cost about 5 FPS; the vendor performance mode made no difference in sustained play. | about -5 FPS at 7% vs 70% battery | measured-other-device | https://github.com/utkarshdalal/GameNative/discussions/2173 | 2026-10-17 | HyperOS 3 |
| gtav-measurements-30 | After every crash GTA V rewrites settings.xml to its defaults (800x600, VSync Half), so the 30 fps lock and the low resolution return silently. | 800x600, VSync Half | community-report | https://github.com/utkarshdalal/GameNative/discussions/2173 | 2026-10-17 | Observation in a documented user test; Steam Legacy |
| gtav-measurements-31 | In that test the "Activation Required" screen on a Steam Legacy copy was a Rockstar-account matter, and the first start after installing the app needed one more launch. | no figure | community-report | https://github.com/utkarshdalal/GameNative/discussions/2173 | 2026-10-17 | One user's Steam copy; differs from the owner's missing-CD-key finding |
| gtav-measurements-32 | GTA V's built-in benchmark works as a repeatable test under GameNative on Android: -benchmark -benchmarkFrameTimes in commandline.txt next to GTA5.exe; five passes; only pass 4 repeats within a few percent. | pass 4: 117 s, 4,000-4,500 frames; passes 0-3 about 10 s each and swing two to one | read-in-source-or-docs | https://github.com/tarikbc/gtav-android/blob/main/docs/guides/TESTING.md | 2026-10-10 | Used on an AYN Thor and (claim 24) a Xiaomi 17T Pro; no 8 Elite use found |
| gtav-measurements-33 | Frame times can be read with nothing running inside Wine: dumpsys SurfaceFlinger --latency on GameNative's SurfaceView over adb; GameNative logs "PowerMetrics: fps=" every 5 s; a ScriptHookV autodrive script gave repeatable driving routes. | no figure | read-in-source-or-docs | https://github.com/tarikbc/gtav-android/blob/main/docs/guides/TESTING.md | 2026-10-10 | Autodrive script: discussion #2173 |
| gtav-measurements-34 | AYN Thor prologue, 60 s windows: the game's default VSync Half gives a flat 30; VSync off doubles the rate but adds long frames. | defaults (800x600, VSync Half): 31.3 FPS, median 33.4 ms, p99 33.4 ms, worst 50.1 ms, 0 frames over 100 ms; 1280x720 VSync off: 59.5 FPS, median 16.8 ms, p99 42.1 ms, worst 134.8 ms, 3 frames over 100 ms | measured-other-device | https://github.com/tarikbc/gtav-android | 2026-10-10 | Player standing still; GPU about 75% and CPU about 71% busy at 59.5 FPS, 86-88 C |
| gtav-measurements-35 | The FEX wiki rates GTA V Enhanced "Unplayable": the game hooks and patches DXGI vtable functions, which does not work in arm64ec Wine; a fully emulated Wine is named as the workaround. Its one test entry reads "Crashes before the launcher". | Compatibility: Unplayable | read-in-source-or-docs | https://wiki.fex-emu.com/index.php/Grand_Theft_Auto_V_Enhanced | page undated; test entry FEX-2603-93 | Test entry on AmpereOne plus Radeon RX 9070, not Android |
| gtav-measurements-36 | On another vkd3d-proton stack (mach9 0.4.0, macOS, Apple M3 Pro) GTA V Enhanced 1.0.1158.16 stops at start with ERR_GFX_D3D_NOD3D12: the game looks for D3D12Core.dll before creating a device and vkd3d-proton loads it only on the first device. Legacy runs in the same Steam. | ERR_GFX_D3D_NOD3D12 | community-report | https://github.com/athei/mach9/issues/260 | 2026-11-30 | Not Android; bug report with a reproduction program |
| gtav-measurements-37 | Enhanced does run on some Android stacks: video titles show tests on the Snapdragon 8 Elite Gen 5 in GameHub. No Adreno 830 Enhanced test with readable settings or frame rates was found. | titles only | community-report | https://www.youtube.com/watch?v=s73Wbu1ef0A | titles read 2026-12-02; upload dates not available | "Galaxy S26 Ultra - Grand Theft Auto V Enhanced / Snapdragon 8 Elite Gen 5 + Adreno 840 / 1080p High"; also https://www.youtube.com/watch?v=m_DeamR0Xs4 |
| gtav-measurements-38 | faux123's Turnip release notes: on Adreno 8xx, buffers over 1 GiB created through vkd3d-proton no longer wrap to almost nothing. | fix in the release after v1.2.9 | read-in-source-or-docs | https://github.com/faux123/turnip-faux123-driver/releases | November 2026 (v1.2.7 is dated 6 Nov) | Named for Unreal Engine 5.5+ games "for example in GameNative"; GTA V not named |
| gtav-measurements-39 | hauntystech.com claims GTA V at 59.1 FPS burst and 47.5 FPS over 30 minutes at 1080p in Winlator, with a throttling curve. No device is named and the stack it lists is inconsistent; it is not evidence. | 59.1 / 47.5 FPS (claimed) | unverified-lead | https://hauntystech.com/blog/snapdragon-8-elite-gaming-emulation-benchmarks/ | 2026-10-20 | Reads as generated text: "Winlator 8.0, Box64 0.3.2, Wine 9.2", "4.32 GHz", no device |
| gtav-measurements-40 | Tomb Raider (2013) built-in benchmark on a OnePlus Pad 3 (8 Elite, 12 GB, Android 16) in GameHub 5.3.5: Performance mode plus a 5-minute cooldown raised the 4K Ultra result by 11%. | 65 avg / 54 min to 72 avg / 58 min FPS | measured-same-soc | https://en.gamegpu.com/news/igry/snapdragon-8-elite-zapustil-pc-versiyu-tomb-raider-2013-v-4k-pri-72-fps | 2025-12-23 | Secondhand (user "Showcase"); Proton 10.0-arm64x-2, FEX, DXVK 2.6 async; tablet |
| gtav-measurements-41 | Derived: a bare phone held about 0.69-0.74 of its benchmark frame rate in sustained GTA V driving; a fan-cooled handheld held about 1.0. Applied to the same-SoC cold figures this puts an uncapped bare Fold 7 at roughly 28-40 FPS after 15+ minutes. | ratio 0.69-0.74 (37.4-40 / 54.1); Fold 7 estimate 28-40 FPS uncapped | inferred | https://github.com/utkarshdalal/GameNative/discussions/2173 | 2026-12-02 | From claims 10, 03, 21, 24, 25; ratio comes from a different SoC and different scenes |
| gtav-measurements-42 | Derived: telemetry cannot isolate the thermal penalty. The fan-cooled Odin3 reads 36 FPS against 32 on the Fold7 and 31 on the S25 Ultra, but the bare S25 Edge reads 46 and the OnePlus 13 reads 53. | Fold7 / Odin3 = 0.89; S25 Ultra / Odin3 = 0.86 | inferred | https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/ | 2026-12-01 | Caps and settings dominate the medians |
| gtav-measurements-43 | Crowd points for similar games on Adreno 830 (GameNative telemetry). | OnePlus PLQ110: Watch_Dogs 2 30 sessions / 93% / 30 FPS, Watch_Dogs 25 / 44% / 58 FPS, Devil May Cry 5 47 / 89% / 30 FPS; nubia NX799J: GTA IV 29 of 57 playable; Lenovo TB322FC: GTA IV 72 of 176, Mafia: Definitive Edition 29 of 69 | measured-same-soc | https://gamenative.app/will-it-run/oneplus-plq110/ | 180 days to 2026-12-01 | Uncontrolled; also https://gamenative.app/will-it-run/nubia-nx799j/ and https://gamenative.app/will-it-run/lenovo-tb322fc/ |
| gtav-measurements-44 | Native C++ .asi plugins (the Script Hook V kind an autodrive test route needs) work in GTA V Legacy under Proton 11.0-1 ARM64EC with FEXCore; ScriptHookVDotNet (.NET) crashes. | works / crashes | community-report | https://github.com/FEX-Emu/FEX/issues/6118 | 2026-11-10 | Winlator Ludashi, Snapdragon 7+ Gen 2, GTA V 1.0.3337, FEXCore 2610, Turnip 27.0.0-R2, DXVK 3.1.1-1-gplasync-arm64ec |

## Verbatim quotes

- GameNative, Fold7 Legacy page: "147 of 219 play sessions (67%) were playable, with a median of 32 FPS."
- GameNative: "A session counts as playable when the game ran for more than 60 seconds at 15 FPS or better."
- Tom's Hardware, 21 Feb 2026: "tested GTA V at 720p normal settings, and the game ran at just above 40 FPS."
- Tom's Hardware, 21 Feb 2026: "For PC emulation, ETA Prime used GameHub and Game Native."
- Tom's Hardware, 5 Apr 2026: "it ran at above 70 FPS, while reaching 100 FPS in indoor scenes."
- Tom's Hardware, 5 Apr 2026: "the frame rate jumped from the low 40s to the low 50s, but the power draw also went up to 40W."
- tarikbc PERFORMANCE.md: "the GPU is half idle at its top clock: the frame rate is set by the main thread's critical path."
- tarikbc PERFORMANCE.md: "2.25 times the pixels for 10 % of the frame rate, one run each."
- tarikbc PERFORMANCE.md: "GTA V keeps the GPU 40 to 60 % busy, so the governor sat at 220 to 475 MHz for the whole benchmark".
- tarikbc PERFORMANCE.md: "the cooler chip has no clock to give back in this benchmark".
- tarikbc TESTING.md: "Only pass 4 counts."
- Discussion #2173: "capped at 30 it holds 29.5 FPS with 2.8 per 1000. A cap of 40 was worse than both (32.2 FPS, 23.7 per 1000)."
- Discussion #2173: "ntsync off (`PROTON_NO_NTSYNC=1`): 18.7 vs 49.9 FPS. Never turn it off."
- Discussion #2173: "The frame rate follows the CPU clock, and the governor holds the big cores well below their maximum."
- Discussion #2173: "GPU memory grows to 5.4 GB and the game dies after about 8 minutes."
- Discussion #2173: "After every crash GTA rewrites `settings.xml` to its defaults (800x600, VSync half)."
- Discussion #2173: "the Rockstar account has to be the one linked to the Steam copy."
- FEX wiki: "Which makes it not work in arm64ec Wine." and "Fully emulating Wine can work around the problem."
- mach9 issue #260: "GTA V Legacy (D3D11 on DXMT) runs fine in the same Steam."
- faux123 Turnip notes: "large buffers over 1 GiB no longer wrap to almost nothing."
- heldgames.com guide, 16 Nov 2026: "We have not run GameNative on any hardware and publish no performance figures of our own."

## Measurement tables

### A. GameNative telemetry, Adreno 830 devices (180 days to 1 Dec 2026)

"Playable" = more than 60 s at 15 FPS or better. Settings, caps, cooling and session length are not published. "-" = no median shown. Cooling column is this note's reading of the device class; the nubia codes are taken to be RedMagic phones with an internal fan and TB322FC a Lenovo gaming tablet from the model codes alone, which the site does not confirm.

| Device | Class (cooling) | Legacy sessions | Legacy playable | Legacy median FPS | Enhanced sessions | Enhanced playable | Enhanced median FPS |
|---|---|---|---|---|---|---|---|
| AYN Odin3 | handheld, fan | 2,272 | 70% | 36 | 412 | 58% | 57 |
| Samsung Galaxy S25 Ultra | phone, bare | 490 | 63% | 31 | 193 | 56% | 59 |
| Samsung Galaxy Z Fold7 | foldable, bare | 219 | 67% | 32 | 67 | 57% | 108 |
| nubia NX789J | phone, fan (unconfirmed) | 213 | 54% | 44 | 82 | 52% | 53 |
| HONOR Magic V5 | foldable, bare | 161 | 83% | 31 | 32 | 50% | 47 |
| Samsung Galaxy S25 | phone, bare | 120 | 50% | 30 | 13 | 85% | - |
| Samsung Galaxy S25+ | phone, bare | 52 | 58% | 32 | 108 | 62% | 78 |
| OnePlus PLQ110 | phone | 51 | 80% | 54 | 69 | 41% | 38 |
| Lenovo TB322FC | tablet (unconfirmed) | 50 | 78% | 35 | 48 | 33% | 119 |
| Samsung Galaxy S25 Edge | thin phone, bare | 46 | 89% | 46 | 32 | 31% | - |
| AYANEO Pocket FIT Elite | handheld, fan | 43 | 63% | 32 | 32 | 56% | 53 |
| Xiaomi 2510DPC44G | phone | 42 | 60% | 52 | 33 | 45% | - |
| AYN Odin3 Portal | handheld, fan | 39 | 77% | 31 | 7 | 29% | - |
| OnePlus Pad 3 | tablet | 38 | 53% | 31 | 60 | 65% | 42 |
| nubia NX799J | phone, fan (unconfirmed) | 37 | 70% | 63 | 31 | 58% | 55 |
| Xiaomi 15 | phone, bare | 24 | 38% | - | 9 | 67% | - |
| HONOR Magic7 Pro | phone, bare | 20 | 20% | - | 32 | 69% | 34 |
| Lenovo TB522FU | tablet | 16 | 81% | 56 | not listed | | |
| Samsung SM-F968N | not resolved | 16 | 81% | 42 | (SM-F968U1: 9, 78%, -) | | |
| OnePlus 13 | phone, bare | 15 | 33% | 53 | 8 | 63% | - |
| OnePlus 13s | phone, bare | 15 | 53% | 20 | not listed | | |
| Poco F7 Ultra | phone, bare | 14 | 14% | - (Broken) | not listed | | |

Reference rows on the Legacy page: AYN Thor (Adreno 740) 3,737 / 67% / 34; Retroid Pocket Nova (Adreno 740) 699 / 72% / 34; Samsung SM-S948B (Adreno 840) 540 / 57% / 37; nubia NX809J (Adreno 840) 375 / 68% / 52; Galaxy S24 Ultra (Adreno 750) 200 / 50% / 40; Galaxy S23 Ultra (Adreno 740) 172 / 62% / 30.

Third title "Grand Theft Auto V" (store not stated, 82 devices): AYN Thor 387 of 670 (58%), 58 FPS; Samsung SM-F976N 189 of 237 (80%), 41 FPS; AYN Odin3 124 of 214 (58%), 31 FPS; Retroid Pocket 6 86 of 154 (56%), 59 FPS; Samsung SM-S948B 91 of 143 (64%), 42 FPS; nubia NX809J 69 of 110 (63%), 51 FPS.

### B. Runs with stated settings

| Source, date | Device, cooling | Stack | Game settings | Result | Duration |
|---|---|---|---|---|---|
| ETA Prime via Tom's Hardware, 21 Feb 2026 | Lenovo Y700 Gen 4, 8 Elite, 12 GB, tablet | GameHub or GameNative (not stated which) | Legacy presumably; 720p, Normal | just above 40 FPS | not stated |
| ETA Prime via Tom's Hardware, 5 Apr 2026 | RedMagic 11 Pro Golden Saga, 8 Elite Gen 5, 24 GB, liquid plus fan (docked in the RDR2 test) | GameHub | not stated | above 70 FPS, 100 indoors | not stated |
| tarikbc, 10 Oct 2026 | AYN Thor, 8 Gen 2, 16 GB, fan 88% | GameNative 1.3.0, proton-11.0-1-arm64ec, FEXCore 2605 Intermediate, Turnip v26.0.0 R6, DXVK 2.4.1 gplasync | Legacy 1.0.3889.0 (Epic), all Low, 1280x720 borderless, VSync off | pass 4: 42.1 baseline, 48.6 GPU top clock, 56.4 with pin and parked launchers, 55.4 final with TSO on; 50.1 at 1080p | 117 s pass |
| tarikbc, 10 Oct 2026 | same | same | prologue, standing still | 31.3 FPS at defaults (VSync Half); 59.5 FPS at 720p VSync off, 86-88 C | 60 s |
| Discussion #2173, 17 Oct 2026 | Xiaomi 17T Pro, Dimensity 9500, Mali-G1 Ultra, bare | GameNative 1.3.0 own build, proton-11.0-2-arm64ec-1, FEXCore 2605 Intermediate, DXVK-Sarek 1.14.0, ntsync on | Legacy (Steam), textures normal or lower, rest minimum, 1280x720 | benchmark 54.1 FPS mean (48.5-52.4 at 1440x720) | benchmark; two 45-min soaks without a crash |
| same | same | same | city route, autodrive | uncapped 37.4 FPS (5.3 long frames per 1000); cap 30: 29.5 (2.8); cap 40: 32.2 (23.7) | 15 min each |

### C. Video titles confirmed through YouTube oEmbed (no readable numbers)

| Video | Channel | Title (as returned) |
|---|---|---|
| https://www.youtube.com/watch?v=0vHRadC4qyQ | Techzone KID | Grand Theft Auto V / SD 8 Elite / Legion Y700 Gen 4 / Gamehub 6.2.1 / Turnip Driver v26.2.0 B10 |
| https://www.youtube.com/watch?v=yktMIgTwsGg | Techzone KID | Gamesir Gamehub - Grand Theft Auto V / SD 8 ELITE / Legion Y700 Gen4 |
| https://www.youtube.com/watch?v=-4OsTAncmRw | Tricky Guy | Winlator Gameplay Test with SNAPDRAGON 8 ELITE / GTA5 1080P 60FPS on Realme GT 7 Pro - Winlator Amod |
| https://www.youtube.com/watch?v=A6tuC0L0pxc | Atan Tour and DIY | GTA 5 on Mobile?! Snapdragon 8 Elite + iQOO 13 Gamehub Emulator UNBELIEVABLE Performance! |
| https://www.youtube.com/watch?v=CCk_Dalxh-g | Next Level Games | GTA5 Legacy (72GB) - Gamehub V5.3.5 Emulator / GTA5 On Mobile - Snapdragon 8 Elite 16GB RAM |
| https://www.youtube.com/watch?v=TSvswIN-RDs | Emulation paradise | GTA 5 / Gamehub vs Winlator vs RPCS3 / Best Mobile Settings for 60 FPS |
| https://www.youtube.com/watch?v=drjknzYbB0k | Asr | SNAPDRAGON 8 ELITE / NEW TURNIP DRIVER / GAMEHUB 5.3.5. |
| https://www.youtube.com/watch?v=wUtctnLRaqo | RGB Tech Official | GameHub Emulator on Snapdragon 8 Elite 16GB RAM - Best Settings & GTA 5 Test! |
| https://www.youtube.com/watch?v=UXlBy3W2MIU | RGB Tech Official | GameHub Emulator v5.0.4 on Snapdragon 8 Elite - GTA 5 Runs in 8K Test! |
| https://www.youtube.com/watch?v=QODrztfOCqA | IKGaming | GTA V on Android Benchmark Test / GameHub vs GameNative vs Winlator (FPS Comparison) |
| https://www.youtube.com/watch?v=hTFoLh2CF2I | tabeneru | GTA V ~ FEX vs BOX64 PERFORMANCE COMPARISON on Winlator Bionic Ludashi |
| https://www.youtube.com/watch?v=j-XQ-SC1En8 | tabeneru | SNAPDRAGON 8 ELITE GEN 5 ~ GTA V (PC) 720P 1080P Performance Test / Winlator Bionic Ludashi 2.7.2 |
| https://www.youtube.com/watch?v=Yr_5-S1E7Mw | tabeneru | GTA V (PC) ~ SD 8 ELITE GEN 5 vs SD 8 GEN 3 Performance Comparison / Winlator Bionic Ludashi |
| https://www.youtube.com/watch?v=m_DeamR0Xs4 | Sree05 | Finally tested!!...GTA 5 Enhanced Edition / Snapdragon 8 Elite Gen 5 / Gamehub |
| https://www.youtube.com/watch?v=s73Wbu1ef0A | Crazy Benchmark | Galaxy S26 Ultra - Grand Theft Auto V Enhanced / Snapdragon 8 Elite Gen 5 + Adreno 840 / 1080p High |
| https://www.youtube.com/watch?v=_j7fWDZmdGg | TrueEasyTech | I Can't Believe GTA 5 Runs at 300 FPS on a PHONE! (RedMagic 11 Pro, GameHub 6.3.1, frame generation up to 4X per the search snippet) |
| https://www.youtube.com/watch?v=Wl3FZZPGKAQ | AndroBeast | 30 FPS to 130 FPS on GTA V LSFG Tested On Winlator (frame generation) |
| https://www.youtube.com/watch?v=cI77Nl1B70s | ETA PRIME | This Changes Mobile Gaming Forever! PC Gaming on Android Is Getting Crazy! (the video behind the 21 Feb 2026 article) |

Frame-generated figures (300 FPS, 130 FPS) are not rendered frames and say nothing about a 30 fps floor.

### D. Ratios

| Ratio | Value | Basis | Caveat |
|---|---|---|---|
| Bare phone, sustained driving / benchmark | 0.69 (37.4 / 54.1) to 0.74 (40 / 54.1) | Xiaomi 17T Pro, claims 24-25 | Different SoC; benchmark and route are different scenes |
| Bare phone CPU clock under sustained load / maximum | 0.43-0.64 of the prime core (1.8-2.7 of 4.2 GHz) | same | Governor behaviour is vendor-specific |
| Fan-cooled handheld, sustained / cold | about 1.0 (clocks at maximum, paste change inside run spread) | AYN Thor, claim 21 | 8 Gen 2, fan at 88% |
| 1080p / 720p | 0.90 (50.1 / 55.4) | AYN Thor, claim 19 | One run each; not verified on Adreno 830 |
| GPU held at top clock / governor default | 1.15 (pass 4) to 1.22 (overall) | AYN Thor, claim 20 | 8 Gen 2 |
| Fold7 / fan-cooled Odin3, Legacy telemetry medians | 0.89 (32 / 36) | claims 02-03 | Dominated by the 30 fps lock, not by heat |
| Performance mode plus 5-min cooldown / warm, Tomb Raider 4K | 1.11 (72 / 65) | OnePlus Pad 3, claim 40 | Tablet, GPU-bound test |
| Top power profile / one step lower, RDR2 | about 1.25 for 40 W | RedMagic 11 Pro, claim 16 | 8 Elite Gen 5, liquid cooling |

## Levers

| Lever | How to apply on a Fold 7 | Expected effect on a 30 fps floor | Grade | Risk |
|---|---|---|---|---|
| Cap at 30 from the first minute, not 40 | GameNative frame limiter 30 for the game (or container variable DXVK_CONFIG with dxgi.maxFrameRate=30); in-game VSync Off | On another bare phone a 30 cap held 29.5 FPS over 15 min with 2.8 long frames per 1000, against 5.3 uncapped and 23.7 at a 40 cap | measured-other-device | One device (Mali, different display rate); a 40 cap may pace better on a 120 Hz panel, so it needs its own run |
| A/B the game's own VSync Half as the 30 fps pacer | SETTINGS, Graphics, VSync: Half (the game's default) | On the Thor: 31.3 FPS with median and p99 both 33.4 ms, no frame over 100 ms in a still scene | measured-other-device | Depends on the refresh rate Wine reports; adds input latency; not measured while driving |
| Check settings.xml before every session | Documents\Rockstar Games\GTA V\settings.xml: Windowed 2, ScreenWidth 1280, ScreenHeight 720, VSync 0 (or the chosen value) | Stops a silent return to 800x600 and VSync Half after a crash; keeps runs comparable | community-report | None |
| Leave ntsync, FEX Multiblock and TSO on | Do not set PROTON_NO_NTSYNC=1; keep the FEX preset at Intermediate | Avoids a 60% loss (18.7 vs 49.9 FPS), a one-third loss (Multiblock) and a crash after about 90 s (TSO off) | measured-other-device | The earlier esync-against-ntsync A/B is unlikely to pay for its session |
| Do not count on FEX code cache, core pinning, DXVK async or density sliders | Leave defaults; test only after the cap and memory budget are settled | No gain measured; the code cache was about 8 FPS slower on one phone | measured-other-device | GameNative 1.4.1's caches differ from 1.3.0's; result may not carry over |
| Bound DXVK's memory budget | Container variable DXVK_CONFIG=dxgi.maxDeviceMemory=N;dxgi.maxSharedMemory=N (1024 on the Mali phone; the Thor's Turnip setup used maxDeviceMemory=2048) | Prevents a session death at about 8 min from memory growth; two 45-min soaks passed with it | measured-other-device | Value is device-specific (512 and 2048 failed on the Mali phone); too small a budget costs texture quality; whether 1.4.1 passes the container setting to DXVK was not checked here |
| Stay at 1280x720; do not lower resolution to protect the floor | Container Screen Size 1280x720 and the same in the game | Resolution moves little (10% for 2.25x the pixels) because the main thread sets the pace; 1080p adds memory pressure | measured-other-device | Not verified on Adreno 830; if the GPU becomes the limit when hot, resolution would matter |
| GPU clock floor | Container Power Control: GPU power level min and max at the top level | +15% to +22% where the governor underclocks a half-busy GPU (measured with TSO off by mistake: chain D1.9) | measured-other-device | More heat on a bare phone brings CPU throttling forward, and the CPU clock is what the frame rate follows; may not take effect without root |
| Remove heat, keep charge | Clip-on cooler; start above about 30% battery | Fan-cooled devices hold maximum CPU clocks (ratio about 1.0) against about 0.7 on a bare phone; a nearly empty battery cost about 5 FPS | inferred | Cooler unmeasured on a Fold 7; top performance profiles are not sustainable (40 W for +25% on a liquid-cooled phone) |
| Measure with the built-in benchmark plus a fixed 15-20 minute route | commandline.txt next to GTA5.exe: -benchmark -benchmarkFrameTimes; judge pass 4 only; then a fixed drive with frame times from dumpsys SurfaceFlinger --latency | Gives a repeatable cold number and a sustained number with long frames per 1000 | read-in-source-or-docs | A cold benchmark overstates sustained play by 35-45%; remove the switches afterwards or every start runs the benchmark |
| Edition: tune Legacy; treat Enhanced on the ARM64EC container as broken upstream | If only Enhanced activates, try it first in a fully emulated (x86-64 Proton) container, as the FEX wiki suggests, with a recent Turnip | May start where the ARM64EC container fails | read-in-source-or-docs | Slower (Wine and D3D translation are emulated too); GameNative's Box64 and x86-64 Proton choice failed to reach the Rockstar service for the Epic Legacy copy on the Thor; nothing measured on Adreno 830 |

## Contradictions with the earlier reports

1. Cap. The digest plans "frame limiter 40 in the launcher with the adaptive cap; target 30 fps sustained with 40 as a stretch" (research/11 §8; prior-gtav-82, prior-gtav-88). The only measured cap comparison on a bare phone found a 40 cap worse than both 30 and uncapped over 15 minutes (claim 25). Start at 30 and treat 40 as an experiment.
2. Enhanced. The digest says Enhanced "may be the edition that can actually start" (prior-gtav-110). The FEX wiki says it does not work in arm64ec Wine, which is GameNative's default container type (claim 35), and a 30 Nov 2026 report shows a second start blocker in a vkd3d-proton stack (claim 36). The telemetry's 57% "playable" share on the Fold7 only shows that something drew frames for 60 s.
3. Enhanced data point. Digest: 57 sessions, 56% playable, 148 FPS median. Now: 67 sessions, 57%, 108 FPS (claim 06). Legacy moved from 217 to 219 sessions with the same 67% and 32 FPS. Other rows also moved: S25 Ultra 450 / 62% to 490 / 63%; Odin3 2,225 / 70% / 38 to 2,272 / 70% / 36; S25 Edge 51 / 90% to 46 / 89%.
4. Social Club's 59%. Report 11 (D14c) called the "59% of a fast core" figure unsupported (prior-gtav-14). It is in the tarikbc README and PERFORMANCE.md, measured on the Thor (claim 23).
5. "Draw submission and GPU load were never measured" (prior-gtav-19). They were, on the 8 Gen 2: GPU 40-60% busy, render thread 13.7% in D3D11, dxvk-cs 39% of a core (claims 17-18). Not on an Adreno 830.
6. Y700 Gen 4 point (prior-gtav-30). The article says 12 GB; "16GB" in its headline is the AYN Odin 3. The launcher is partly named: the video used GameHub and GameNative.
7. A/B list (prior-gtav-94). "esync against ntsync" and "FEX code cache" now have measured answers on one device: ntsync off 18.7 vs 49.9 FPS; code cache about 8 FPS slower; core pinning no gain (claims 26-27). The expected "low single-digit %" does not hold for ntsync. *Corrected 3 Dec 2026 (chain D7.7, D13.56; the source, discussion #2173, "Container"):* the ntsync-off run did not measure esync against ntsync. Its Wine, proton-11.0-2-arm64ec-1, has no esync code and no WINEFSYNC was set, so with ntsync off sync fell back to the wineserver; esync against ntsync is unmeasured. The run shows the cost of losing the one fast sync path.
8. VSync Half. The earlier reports treat the lock as a trap to remove. For a 30 fps floor it is also a ready-made pacer with a flat p99 of 33.4 ms (claim 34); the lock comes back after every crash (claim 30).
9. Activation. The kit attributes the owner's "Activation Required" screen to a missing Steam CD key (prior-gtav-109). One Steam Legacy user reports the same screen as a matter of which Rockstar account is linked (claim 31). This does not overturn the owner's finding; it is a second cause to rule out.
10. Report 10's "40-55 fps, 27-minute test, GameHub 6.2.1 + Turnip v26.2.0" (prior-gtav-114): a video with that device, app and driver in its title exists; its numbers could not be read.

## Dead ends

- YouTube watch pages: HTTP 429 through the reader; Internet Archive copies return a generic page; only titles through oEmbed. No HUD reading, frame rate or session length could be read from any video.
- Reddit (r/EmulationOnAndroid and others): blocked by robots.txt for the reader; a site-restricted search returned no relevant thread.
- Facebook groups: blocked. One snippet ("GameNative ... 15-25fps on free roam") could not be opened.
- gamenative.app/compatibility (user-submitted configurations): script-driven form with no data in the page.
- No controlled GTA V run on a Galaxy Z Fold 7, S25 or S25 Ultra with stated settings in any text source.
- No Adreno 830 test of GTA V Enhanced with settings, upscaler or frame rates.
- No text source with CPU and GPU utilisation or per-core load for GTA V on an 8 Elite device; no resolution-scaling test on an 8 Elite.
- No use of -benchmark on an 8 Elite Android device (only 8 Gen 2 and Dimensity 9500).
- No clip-on-cooler or bare-against-cooled comparison for GTA V on any 8 Elite phone.
- Tom's Hardware live pages return only the author box to the reader; the Internet Archive copies work.
- tech-insider.org comparison page: archive copy returned unreadable bytes. 4PDA and TikTok: blocked.
- hauntystech.com "benchmarks": no device, inconsistent stack; discarded.
- Device marketing names for nubia NX789J / NX799J, Lenovo TB322FC, OnePlus PLQ110 and Samsung SM-F968N: the GameNative device pages do not give them.
- Web search for "Fold 7" plus GTA V returns the owner's own public research repository; summaries that quote "30-40 sustained, 40-50 bursts" may be echoing it and are not independent evidence.
- The session's plain web-fetch tool could not resolve outside hosts (tomshardware.com, droix.net, youtube.com); only the research reader and web search worked.

## Open questions

1. What does a Fold 7 hold in GTA V Legacy over 20-30 minutes at a 30 cap, at a 40 cap and uncapped? Nobody has published it.
2. Is GTA V CPU-clock-bound on the 8 Elite as on the 8 Gen 2 and Dimensity 9500? Needs GPU busy, GPU clock and per-core clocks logged on the phone.
3. Does the Fold 7's GPU governor underclock in GTA V, and does a GPU floor help or only add heat?
4. Which stack do the "playable" Enhanced sessions on the Fold7 use, and do they reach gameplay or only a launcher or menu? What produces a 108 FPS median?
5. Which app ran GTA V in ETA Prime's Y700 Gen 4 test, and for how long?
6. Does a 40 cap pace better on a 120 Hz panel than it did on the Xiaomi 17T Pro?
7. Does GameNative 1.4.1 pass a DXVK memory budget to DXVK, and what value suits Turnip on the Adreno 830 with 12 GB?
8. Is the owner's "Activation Required" purely the missing CD key, or also the Rockstar account link?
9. What are the numbers in the Techzone KID videos (Y700 Gen 4, GameHub 6.2.1, Turnip v26.2.0 B10)? Someone must watch them.
10. What is the third database title "Grand Theft Auto V" (Epic copy?), and does it have a Fold7 row?

## Sources

| Source | URL | Date |
|---|---|---|
| GameNative "Will it run", GTA V Legacy | https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/ | sessions in the 180 days to 1 Dec 2026 |
| GameNative, Legacy on the Fold7 | https://gamenative.app/will-it-run/game/grand-theft-auto-v-legacy/samsung-galaxy-z-fold7/ | same |
| GameNative, GTA V Enhanced | https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/ | same |
| GameNative, Enhanced on the Odin3 | https://gamenative.app/will-it-run/game/grand-theft-auto-v-enhanced/ayn-odin3/ | same |
| GameNative, "Grand Theft Auto V" (third title) | https://gamenative.app/will-it-run/game/grand-theft-auto-v/ | same |
| GameNative device pages | https://gamenative.app/will-it-run/oneplus-plq110/ ; https://gamenative.app/will-it-run/nubia-nx789j/ ; https://gamenative.app/will-it-run/nubia-nx799j/ ; https://gamenative.app/will-it-run/lenovo-tb322fc/ | same |
| tarikbc/gtav-android README | https://github.com/tarikbc/gtav-android | measurements of 10 Oct 2026 |
| tarikbc PERFORMANCE.md | https://github.com/tarikbc/gtav-android/blob/main/docs/how-it-works/PERFORMANCE.md | 10 and 13 Oct 2026 |
| tarikbc TESTING.md | https://github.com/tarikbc/gtav-android/blob/main/docs/guides/TESTING.md | 10 Oct 2026 |
| GameNative discussion #2173 (Xiaomi 17T Pro) | https://github.com/utkarshdalal/GameNative/discussions/2173 | 17 Oct 2026 |
| Tom's Hardware (ETA Prime, Y700 Gen 4), archive copy | https://web.archive.org/web/20260719163957/https://www.tomshardware.com/video-games/pc-gaming/youtuber-successfully-runs-several-pc-games-on-snapdragon-8-elite-android-device-with-16gb-ram-the-witcher-3-spider-man-miles-morales-and-cyberpunk-2077-playable-at-720p | 21 Feb 2026 |
| Tom's Hardware (ETA Prime, RedMagic 11 Pro), archive copy | https://web.archive.org/web/20260929150711/https://www.tomshardware.com/video-games/pc-gaming/usd1-700-liquid-cooled-phone-can-run-gta-v-at-up-to-100-fps-red-dead-2-at-50-fps-via-emulation-redmagic-11-pro-packs-24-gb-of-ram-and-pulls-more-than-40w-at-peak-load | 5 Apr 2026 |
| DroiX blog | https://droix.net/blogs/gamenative-vs-gamehub-vs-winlator/ | 10 Apr 2026, updated 4 Sep 2026 |
| FEX wiki, GTA V Enhanced | https://wiki.fex-emu.com/index.php/Grand_Theft_Auto_V_Enhanced | undated; test entry FEX-2603-93 |
| mach9 issue #260 | https://github.com/athei/mach9/issues/260 | 30 Nov 2026 |
| YurNLator issue #11 | https://github.com/YurNayt/YurNLator/issues/11 | 20 Nov 2026 |
| faux123 Turnip releases | https://github.com/faux123/turnip-faux123-driver/releases | v1.2.7 on 6 Nov 2026; later releases in November 2026 |
| FEX issue #6118 (GTA V, .asi plugins work under ARM64EC) | https://github.com/FEX-Emu/FEX/issues/6118 | 10 Nov 2026 |
| gamegpu, Tomb Raider on the OnePlus Pad 3 | https://en.gamegpu.com/news/igry/snapdragon-8-elite-zapustil-pc-versiyu-tomb-raider-2013-v-4k-pri-72-fps | 23 Dec 2025 |
| heldgames GameNative guide (no own measurements) | https://heldgames.com/guides/gamenative-setup-guide | 16 Nov 2026 |
| hauntystech (discarded) | https://hauntystech.com/blog/snapdragon-8-elite-gaming-emulation-benchmarks/ | 20 Oct 2026 |
| YouTube oEmbed titles | https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=VIDEO_ID&format=json | read 2 Dec 2026 |
