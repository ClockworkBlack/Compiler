# Banana Native and sibling runners: state on 2 December 2026, and every frame-rate setting

Angle: Banana Native and sibling runners (current state, releases since 28 Nov 2026, frame-rate-relevant settings).
Researched 2 December 2026. Every statement below comes from a page opened in this session; nothing is from memory.
No measurement on a Galaxy Z Fold 7 was found anywhere. "Same SoC" means Snapdragon 8 Elite / Adreno 830.

## Summary

1. Banana Native's repository was transferred on 30 Nov 2026 to `git.eden-emu.dev/Wick3dPhant0m/BananaNative`; the old address `git.eden-emu.dev/moceure/BananaNative` redirects there. The GitHub account is suspended. `github.com/Raphix91/BananaNative` and `git.eden-emu.dev/inazuma2k8/BananaNative` are stale contributor copies, not release channels.
2. No release since 28 Nov 2026. Newest: v0.3.54 (Stable) and v0.3.55-preview (Preview), both 28 Nov. v0.3.54 is the v0.3.51 code of 22 Nov plus a hand-over card. 678 commits sit unreleased on the `android` branch. The first new-key release comes "at least two weeks" after 28 Nov and needs a one-time reinstall.
3. Unreleased but merged (30 Nov to 1 Dec): a cheaper "Keep cave walls" (#629), a fix for the memory-map crash (#776), texture-cache switches against low-memory kills on 12 GB devices (#700), and a GPU clock floor that is off by default on Adreno 830 kernels unless "Keep GPU clock up" is on (#710).
4. New same-SoC numbers from the project (AYN Odin 3, system driver, Performance preset, v0.3.51): Kokiri standing spot 30.2 fps with GPU busy 30.0 ms at 1050 MHz; Kokiri village 20.0 fps; Hyrule Field 20.1 fps; Castle Town market 22 fps; Deku Tree B1 30 fps. Outdoors the current release runs at the 20 fps hold on this SoC.
5. The closest Samsung analog, a Galaxy S25 log (12 GB, system driver, v0.3.22): median 30 fps, thermal status 2 throughout a 3-minute run, red throttle dot, last window 17.8 fps with the replay's recording at 54.9 ms a frame.
6. Frame caps for Ocarina are whole vsyncs of 60 Hz: the list is 60 / 45 / 40 / 30 / 20 fps, and 45 and 40 run at 30. There is no 24 or real 40 fps cap and no adaptive or thermal cap on Android (`DM_THERMAL_CAP` is "Mac or iOS only").
7. The largest measured levers: Draw distance (Hyrule Field 2,600 to 1,445 draws at 150; first valid windows 21.6 to 26.5 fps on an Adreno 840), the five distance switches together (Kokiri GPU busy 30.0 to 19.9 ms on an Adreno 830), and keeping the add-ons off (Quality, Max resolution, Texture pool x2, Full vegetation: they were most of an "about 16 ms" gap on an Adreno 830, where equal settings left 5.4 ms).
8. Turnip is still slower for this game on Adreno 830, even the new v27.0.0-R3 that exposes `VK_EXT_mesh_shader` (about 20 % behind the system driver in Kokiri; Castle Town 8.4 fps against 18.8).
9. Siblings: Swap2-Native 0.2.0.2-beta (25 Nov) reports Hyrule Field about 22 to 28 fps on a POCO F7 Ultra with grass and fog off; DroidPlay Core 0.8.14 (25 Nov) reports Kokiri at 29.5-29.9 fps at Render scale 50 % on a warm Galaxy S25 Edge against 18.4-25.2 at 100 %; Anka Native has no release since 0.3.0 (15 Nov). None shows a held 30 fps in Hyrule Field or Castle Town on Adreno 830.
10. Realistic expectation for a bare Fold 7 on today's release: 30 fps indoors, in dungeons and on light Kokiri paths; 20 fps in Kokiri village, Hyrule Field and Castle Town unless the distance levers are used; lower once the phone throttles.

## Claims

Grades: measured-fold7, measured-same-soc, measured-other-device, read-in-source-or-docs, vendor-statement, community-report, inferred, unverified-lead.
BN = Banana Native. Base URL `F` = `https://git.eden-emu.dev/Wick3dPhant0m/BananaNative`.

| id | statement | value | grade | source | source date | device and conditions |
|---|---|---|---|---|---|---|
| banana-state-01 | BN now lives at F; the old address redirects (the `moceure/.../releases.rss` request resolved to `Wick3dPhant0m/...`). Founder moceure handed over on 30 Nov 2026; lead maintainer Wick3dPhant0m, co-maintainer cr1stian "(when accepted)". | transfer 30 Nov 2026 | read-in-source-or-docs | F/raw/branch/android/MAINTAINERS.md ; F/releases.rss | 2026-11-28 (file), observed 2026-12-02 | n/a |
| banana-state-02 | The GitHub repository is dead: the updater's GitHub entry "is dead since GitHub suspended the previous account". The README still links GitHub releases and issues (stale links). | n/a | read-in-source-or-docs | F/raw/branch/android/docs/maintainers/handover.md | 2026-11-28 | n/a |
| banana-state-03 | Look-alikes: `github.com/Raphix91/BananaNative` shows a v0.1.x README (history ends at v0.1.4, 5 Nov 2026) and says it is "the only official place", which is copied text; `git.eden-emu.dev/inazuma2k8/BananaNative` is a fork with an old README (Ocarina "system driver only"). Both account names are in the official README's contributor list. Neither is a release channel. | n/a | inferred | https://github.com/Raphix91/BananaNative ; https://git.eden-emu.dev/inazuma2k8/BananaNative ; F (README contributors) | read 2026-12-02 | inferred from the README contents and the official README |
| banana-state-04 | No release since 28 Nov 2026. Newest tags: v0.3.54 (Stable, 28 Nov 14:10 UTC) and v0.3.55-preview (28 Nov 13:47 UTC). The v0.3.54 page counts "678 commits to android since this release". | 0 releases in 4 days; 678 unreleased commits | read-in-source-or-docs | F/releases/tag/v0.3.54 ; F/releases.rss | 2026-11-28, read 2026-12-02 | n/a |
| banana-state-05 | The first release of the new team is signed with a new key, installs once as a new app, comes "at least two weeks after" v0.3.54 (not before about 12 Dec 2026) and its date is announced first. A new package name is recommended in the hand-over notes (today's release app id is `dev.bananative.android`), and new tags may use another scheme so that old apps ignore them. No date was found. | at least 14 days after 28 Nov | read-in-source-or-docs | F/releases/tag/v0.3.54 ; handover.md ; F/raw/branch/android/wiki/Updates.md | 2026-11-28 to 2026-11-30 | n/a |
| banana-state-06 | v0.3.54 is the v0.3.51 code plus the hand-over card ("has no other changes"; 678 against 679 commits behind `android`). v0.3.55-preview is the v0.3.53-preview line (42 community pull requests of 23 Nov). | Stable = 22 Nov code | inferred | F/releases/tag/v0.3.54 ; F/releases/tag/v0.3.51 ; F/releases/tag/v0.3.53-preview | 2026-11-22 to 2026-11-28 | inferred from the notes and the commit counts |
| banana-state-07 | Update channels: Stable (default; weekly releases and critical fixes), Hotfix, Preview. Path: Settings > Updates > Update channel. | 3 channels | read-in-source-or-docs | F/raw/branch/android/wiki/Updates.md | 2026-11-30 | n/a |
| banana-state-08 | The preview line (v0.3.52-preview, 23 Nov) adds for Ocarina: "mesh draws on large scenes (Ocarina of Time)", "new present path and the current upstream frame step", "lower memory caps for Ocarina of Time on 12 GB phones", and a "Compiling shaders" screen capped at 90 s. Cold pipeline cache: frame loop after about 2.5-3 min; warm start about 40 s. Tested by the old team only for "boot and play with no crash". | cold 2.5-3 min, warm about 40 s | read-in-source-or-docs | F/releases/tag/v0.3.52-preview | 2026-11-23 | project test phone, system driver and Turnip V39 |
| banana-state-09 | v0.3.51 (22 Nov, hotfix): the GPU clock floor and the power hint follow an active frame rate cap (#548), and there are fewer page faults and duplicate texture uploads in Ocarina (#549). | n/a | read-in-source-or-docs | F/releases/tag/v0.3.51 | 2026-11-22 | author-tested |
| banana-state-10 | v0.3.50 known issues: Ocarina is slow on Turnip; busy places like Castle Town can drop below 30 fps on Qualcomm's driver while shaders are still building (#222); it can still run out of memory on some phones (#438). | n/a | read-in-source-or-docs | F/releases/tag/v0.3.50 | 2026-11-21 | n/a |
| banana-state-11 | PR #776 (merged 1 Dec 2026, unreleased) fixes the memory-map crash on Qualcomm's driver: the driver's host blocks (about 2.6 scudo blocks a pipeline, about 28,000 of 66,084 maps) come from one arena (`DM_VK_HOSTMEM_ARENA`, default 1 on Qualcomm's driver). Without it two sessions died at 66,071 and 66,084 of 65,530 maps after about 220,000 frames; with it a 25-hour session was at 45,498 maps after 185,000 frames. Frame rate unchanged (19.0 against 19.1 fps at the Castle Town gate). | crash at about 220,000 frames; 36,825 to 30,069 maps in a 3-minute walk | measured-same-soc | F/pulls/776 | 2026-12-01 | AYN Odin 3 Portal, Snapdragon 8 Elite / Adreno 830, 16 GB, Android 15, system driver 0x80320048, v0.3.51-based test build, Performance preset, `DM_VK_PREWARM=0` |
| banana-state-12 | About 220,000 frames is roughly 2 hours at 30 fps or 3 hours at 20 fps, so on that 16 GB device the map limit is not a 20-30 minute problem. An issue title (#698) reports a map-limit crash after 1-2 minutes on an Adreno 840 phone; its content was not read. | about 2-3 h | inferred | F/pulls/776 ; F/issues (list) | 2026-12-01 | arithmetic on #776's numbers |
| banana-state-13 | PR #700 (merged 30 Nov, unreleased; switches off by default): on a 12 GB device Ocarina was killed by lmkd 1.5-2 minutes after reaching Lon Lon Ranch in 6 of 7 runs, 15-21 minutes into the session. With `DM_VK_IMG_PARK=30 DM_VK_IMG_GPU_AVAIL_MB=1536 DM_VK_IMG_SUPERSEDE=1 DM_VK_IMG_HOLD=1 DM_VK_IMG_UPDATE_MS=500` (and `DEFICIT=1 AGE=1800`) two runs passed (quit at 21 and 15.5 minutes). Median fps 20.7-26.0 (killed runs) against 21.8-23.6; total PSS peaks 7.8-8.2 GB either way. | kill at 15-21 min in 6 of 7 runs; 2 of 2 passed with the set | measured-other-device | F/pulls/700 | 2026-11-27 (PR), merged 2026-11-30 | AYN Odin 2, Snapdragon 8 Gen 2 / Adreno 740, 12 GB (11 GiB MemTotal), Android 13, Turnip Mesa 27.0.0-devel; draw distance 40, foliage 50, RAM saver Strong, 30 cap, `DM_VK_IMG_RESERVE_MB=1536` |
| banana-state-14 | "Keep cave walls (Qualcomm)" cost on Adreno 830. As released (split at every report, n = 1): Deku Tree B1 30 to 21.8 fps, Kokiri village 20.0 to about 10, Hyrule Field 20.1 to 12.5, Castle Town 22 to about 15. PR #629 (merged 30 Nov, unreleased) splits at every 3rd report: Deku Tree B1 30 (cap), Hyrule Field 16.2 on a warm phone (17.2 at n = 4 in the same sweep); picture intact. | field 20.1 to 12.5 fps (released); 16.2 fps at n = 3 warm | measured-same-soc | F/pulls/629 ; game note | 2026-11-23/24, merged 2026-11-30 | AYN Odin 3 Portal, Adreno 830, 16 GB, Android 15, Qualcomm 0x80320048, app 0.3.51 base, game 2.0, Performance preset, standing still, `stats` |
| banana-state-15 | Outdoor baseline on the same SoC with the option off: Kokiri village 20.0 fps, Hyrule Field 20.1 fps, Castle Town market 22 fps, Deku Tree B1 30 fps. A scripted 3-minute walk at the Castle Town gate ran 19.0-19.1 fps. | 20.0 / 20.1 / 22 / 30 fps; gate 19.0-19.1 fps | measured-same-soc | F/pulls/629 ; F/pulls/776 | 2026-11-23 and 2026-12-01 | AYN Odin 3 Portal (a gaming handheld), Adreno 830, system driver 0x80320048, v0.3.51 base, Performance preset; standing still or scripted walk |
| banana-state-16 | Kokiri Forest standing spot S1 at launcher defaults: GPU busy p50 30.0 ms, frame time p50 33.47 ms, 30.2 pace fps, pinned to two vsyncs, GPU at 1050 MHz p50. Margin to the 33.3 ms budget: 3.3 ms. | 30.0 ms GPU busy; 30.2 fps | measured-same-soc | F/raw/branch/android/dm/games/0400486024DEC000/README.md ("Measured in Kokiri Forest") ; F/pulls/701 | 2026-11-26 | AYN Odin 3 (24 GB unit), Adreno 830, Android 15, system driver, stock v0.3.51 (`ba6094da`), warm shader cache, Performance 1280x720 / 960x540, Full vegetation off, 60 cap, n = 3 |
| banana-state-17 | `DM_OOT_FOLIAGE_DISTANCE=25` (below the menu's lowest choice, 35 %): -3.8 ms GPU busy p50 (26.2 ms, +0.8 pace fps), lower in 9 of 9 pairs; only near grass, ferns and small undergrowth go. | -3.8 ms | measured-same-soc | game note ; F/pulls/701 | 2026-11-26 | as banana-state-16 |
| banana-state-18 | The five switches from issue #636 together (in that issue's log: `DM_OOT_DRAW_DISTANCE=80`, `DM_OOT_FOG_AT_CUT=3`, `DM_OOT_FOLIAGE_DISTANCE=35`, `DM_OOT_LOD_SCALE=0.5`, `DM_OOT_SHADOW_RANGE=50`): -10.1 ms GPU busy p50 (19.9 ms, +2.2 pace fps, 10.0 % of frames in the 60 fps band), with bare distance and a thick white haze. | 30.0 to 19.9 ms | measured-same-soc | game note ; F/pulls/701 ; F/issues/636 | 2026-11-26 (issue 2026-11-24) | as banana-state-16; the switch values are read from the issue's log digest |
| banana-state-19 | `DM_OOT_LOD_SCALE=0.5` (-1.15 ms median, 5 of 9 pairs) and Full vegetation on against off (+0.3 ms, 2 of 6 pairs) are not separable from stock at that spot. | not separable | measured-same-soc | game note | 2026-11-26 | as banana-state-16 |
| banana-state-20 | With settings equalised v0.3.0 ran 26.5 ms GPU busy p50 against 31.9 ms on v0.3.51 at a 30 cap (v0.3.0 skipped 49 mesh draw groups). The larger gap players saw, "about 16 ms with these add-ons on", came from stored Quality, Max resolution, Texture pool x2 and Full vegetation, the 30 against 60 cap, and the restored mesh draws. So the add-ons and the cap account for roughly 10 ms of it (16 minus the 5.4 ms that remains with equal settings; this subtraction is mine). | gap about 16 ms with add-ons on; 5.4 ms with equal settings | measured-same-soc | game note | 2026-11-26 | AYN Odin 3, system driver, Kokiri standing, 30 cap, n = 4 per arm |
| banana-state-21 | Draw distance, measured. Standing: Castle market Auto 3,018 draws / GPU 33.4 ms; distance 50: 1,885 / 24.7; 25: 1,386 / 19.7; "at 125 hardly any difference". Hyrule Field Auto 2,345 / 27.5 ms; 300: 2,186 / 24.5; 100: 1,110 / 16.3; 50: 692 / 14.9. Walking Hyrule Field: about 2,600-2,760 draws at Auto, 1,445 at 150, 981 at 80; first valid windows 21.6 fps at Auto against 26.5 at 150 (GPU 33 against 24.8 ms). | field 2,600 to 1,445 draws at 150; 21.6 to 26.5 fps | measured-other-device | game note ("Draw distance", "Measured with all levers") | 2026-11-16 | standing captures: Adreno 840, system driver, 20 s windows; the walk section names no phone (the project's test phone is an Adreno 840), values changed every 38 s, thermal status 3 within 5 minutes |
| banana-state-22 | Draw distance choices: Long 300, Medium 150, Short 80, Very short 40, Auto = the game's own (far plane 25,000 in play). It is a live slider (in-game panel, Performance) and a row under Game settings > Advanced; `DM_OOT_DRAW_DISTANCE=<units>` takes other values. The note values the cut at "26-40 % of GPU time". | 300 / 150 / 80 / 40 | read-in-source-or-docs | game note ; F/raw/branch/android/wiki/Settings-Advanced.md | 2026-11-16/21 | n/a |
| banana-state-23 | Shadow range 100 / 50 gave 2,382 / 2,093 draws against about 2,600-2,760 (10-20 % fewer). Model detail 0.5 / 0.3 and Foliage 50 / 35 showed no drop in draws in that walk. | 10-20 % fewer draws | measured-other-device | game note ("Measured with all levers") | 2026-11-16 | Adreno 840 phone, Hyrule Field walk, system driver |
| banana-state-24 | Resolution presets: Quality (1920x1080 window, the game's dynamic resolution), Balanced (1920x1080, fixed 1280x720 scene), Performance (1280x720 window, about 960x540 scene; the default). GPU time 42.7 ms at Quality, 39.0 at Performance, 37.2 at the removed Max performance; Balanced no change. | 42.7 / 39.0 / 37.2 ms | measured-other-device | game note ; F/raw/branch/android/wiki/Getting-Higher-FPS.md | 2026-11-12 | Adreno 840, Qualcomm 842.44, Kokiri Forest, below 45 C at start |
| banana-state-25 | On another runner (DroidPlay Core 0.8.14) the scene size mattered on a warm Samsung phone with the same SoC: Render scale 50 % held 29.5-29.9 fps in Kokiri where 100 % ran 18.4-25.2. | 29.5-29.9 against 18.4-25.2 fps | measured-same-soc | https://github.com/enjoyerofslop/droidplay-core/releases/tag/v0.8.14 | 2026-11-25 | Galaxy S25 Edge (Adreno 830), warm; DroidPlay Core, not Banana Native |
| banana-state-26 | Frame cap for Ocarina: the list is 60 / 45 / 40 / 30 / 20 fps (other games: The game's own, 60, 30, 20, 15). The limit is the frame step's cap in whole vsyncs: 60, 30 or 20 fps; "45 and 40 run at 30". Profile default `fps_limit 60` since 11 Nov (30 before). No 24 fps or true 40 fps cap, and no adaptive or thermal cap on Android: `DM_THERMAL_CAP` is marked "Mac or iOS only". | 60 / 30 / 20 effective | read-in-source-or-docs | game note ; F/raw/branch/android/docs/reference/frame-rate.md ; F/raw/branch/android/wiki/Side-Panel-In-Game.md ; F/raw/branch/android/docs/advanced_settings.tsv | 2026-11-10 to 2026-12-02 | n/a |
| banana-state-27 | Between 20 and 30 fps: the host's step raises its hold to 2 vsyncs (30 fps) after three late frames and to 3 (20 fps) when 30 does not hold; it stays at 20 "until the frame costs under about 33 ms". With Hold 60 fps on, frames show when ready and the game is "slower only under 30". "Unlocked frame rate" makes logic follow real time and "Does not raise fps". Sources disagree on whether Hold 60 fps is offered for Ocarina. | 20 fps hold until under about 33 ms | read-in-source-or-docs | frame-rate.md ; game note ; F/raw/branch/android/wiki/Settings-Performance.md | 2026-11-10 to 2026-11-21 | n/a |
| banana-state-28 | The stuck-20 case: on an Adreno 830 handheld the system capped the GPU from userspace (`max_pwrlevel`) to level 5 (734 MHz) seconds after game start and walked it to 389-525 MHz in menus in 5 of 6 runs; at 734 MHz GPU busy p50 was 39 ms against 28 ms at 1050 MHz. "Keep GPU clock up" (`DM_VK_ADPF_SPAN_ANY=1`, off by default): 30 fps in 6 of 6 runs (5 of 6 before), GPU 1036 MHz on average in play (864 before); menus 572 to 986 MHz. | 6 of 6 against 5 of 6; 1036 against 864 MHz | measured-same-soc | frame-rate.md ; Settings-Performance.md | 2026-11-18/21 | AYN Odin 3, Adreno 830, System Driver v800.72, outside Kokiri Forest, 6 runs each |
| banana-state-29 | PR #710 (merged 30 Nov, unreleased): where the floor is the KGSL constraint on a host-DCVS kernel (the Adreno 830), it is now off by default and "Keep GPU clock up" turns it on (highest clock). Measured: floor 100 to 0 took the GPU from 832 to 342 MHz, GPU busy p50 9.8 to 19.4 ms, still 30.1 fps. The queue-hint path of Qualcomm's drivers keeps its default of 100. | 832 to 342 MHz at 30.1 fps | measured-same-soc | frame-rate.md ("A GPU clock floor that holds the highest clock in every game") ; F/pulls?q=Ocarina (PR list) | 2026-11-26, merged 2026-11-30 | REDMAGIC Astra, Adreno 830, Android 16, Turnip Gen8 V39, Xenoblade X at a 30 cap |
| banana-state-30 | A Galaxy S25 log (the nearest Samsung analog): fps min / median / max 9.9 / 30 / 34 over 13 readings; thermal status 2 throughout; throttle dot red; last window 17.8 fps with replay recording 54.9 ms a frame (its CPU 32.2 ms), GPU busy p50 / p90 31.0 / 87.0 ms, 954 draws; MemAvailable 6,760 to 1,873 MiB; "the device has no mesh shaders"; the floor line reads "GPU clock floor (KGSL): 100 % (highest): 0"; swapchain 1080x2340 at 120 Hz. The run lasted about 192 s. | median 30 fps; 17.8 fps at the end; thermal status 2 | measured-same-soc | F/issues/264 (automatic log digest) | 2026-11-14 | samsung SM-S931B, Android 16, Adreno 830, 12 GB (MemTotal 11,113 MiB), system driver build f61dec9117, Vulkan 1.3.284, BN 0.3.22; Performance, vegetation off, 30 cap, Hold 60 on, Keep cave walls on, Instanced draws on, Classic render passes on, RAM saver on |
| banana-state-31 | Device reports (log medians, which include loading): Galaxy S25 on the system driver 30 (0.3.20 / 0.3.22) and 47.9 (0.3.13); S25 on Turnip V39 17.7 and 32; SM-S931W crash and out of memory on 0.3.20; SM-S936U game abort at 29.2 (0.3.0). Pattern: "25 to 40 fps in the logs on Adreno 830 and 840 phones". | 30 and 47.9 fps medians | measured-same-soc | F/raw/branch/android/wiki/Device-Reports.md | 2026-11-15 | Galaxy S25 / S25+ (SM-S931B/W, SM-S936U), Android 16/17; uncontrolled player logs |
| banana-state-32 | No Fold 7 report exists in the project's tracker or device pages: searches for "F966" and "Fold 7" return none, and the device tables list no SM-F966 row (they list SM-F971B, an Adreno 840 device). | 0 reports | read-in-source-or-docs | F/issues?state=all&q=F966 ; Device-Reports.md ; F/raw/branch/android/wiki/Tested-Devices.md | read 2026-12-02 | n/a |
| banana-state-33 | Turnip v27.0.0-R3 (Mesa 27.0.0-devel `c5ef4bdfab`) advertises `VK_EXT_mesh_shader` on the Adreno 830 and the host takes the native mesh path, yet it stays about 20 % behind the system driver in Kokiri S1 (46 ms GPU busy / 20.5 fps against about 38 ms / 24.5 fps under the same settings). Castle Town on another Turnip (Banner AIO, Mesa `dd7dc906`): 8.4 fps (GPU 117 ms) against 18.8 on Qualcomm's. | 46 against about 38 ms; 8.4 against 18.8 fps | measured-same-soc | F/raw/branch/android/android/README.md ("Custom GPU drivers") ; game note | 2026-11-26 and 2026-11-23 | AYN Odin 3, Adreno 830, n = 2 per arm at 1050 MHz |
| banana-state-34 | The system driver is recommended only from `driver.version` 0x80320000; known good: Adreno 830 with 0x80320040. Qualcomm's own driver has no mesh shaders on the Adreno 830 (system 0x80320048 and custom 891.14). Custom Qualcomm 891.11 / 891.14 skipped 16-49 % of draws in one test. | gate 0x80320000 | read-in-source-or-docs | game note ; F/raw/branch/android/wiki/Game-Zelda-Ocarina-of-Time.md | 2026-11-11/12 | n/a |
| banana-state-35 | On Qualcomm's driver mesh draws go through compute by default (`DM_VK_MESH=0`, an `[auto]` rule). Where native mesh existed (Adreno 840) the compute path was faster: Link's house 50-52 fps against 34-44 native. | 50-52 against 34-44 fps | measured-other-device | game note ; android/README.md | 2026-11-12/15 | Adreno 840, Qualcomm 842.44 |
| banana-state-36 | Other speed rows and defaults: Instanced draws off, Classic render passes off, Background pipelines on, Use fast cores off ("not measured yet"), GPU timing by profile. On Qualcomm's driver in Kokiri: "no change" from Classic render passes, Instanced draws or Background pipelines. With Instanced draws or Classic render passes on, a tester lost the GPU on Adreno 830 with Turnip in 1 to 2 of 5 starts. | no change | read-in-source-or-docs | Settings-Performance.md ; Getting-Higher-FPS.md | 2026-11-16/21 | Adreno 840 for "no change" |
| banana-state-37 | A user can set any `DM_` switch without root: Settings > Advanced (search box; "Show developer options"), a game's Advanced switches, a game's Extra environment (one `KEY=VALUE` line each), or `env.txt` and `env-<title ID>.txt` in the app's external files folder. Later sources win; rows set are logged as `[adv]` lines; most apply at the next start. | n/a | read-in-source-or-docs | Settings-Advanced.md ; android/README.md | 2026-11-21 | n/a |
| banana-state-38 | Switch tiers in `docs/advanced_settings.tsv`: `DM_VK_MESH`, `DM_VK_MESH_EMU`, `DM_VK_GPUPROF`, `DM_VK_RAM_SAVER`, `DM_VK_HOSTMEM`, `DM_VK_HOSTMEM_ARENA`, `DM_VK_COALESCE_PCT`, `DM_VK_GPU_FLOOR*`, `DM_FPS_HOLD60`, `DM_OOT_FPS_UNLOCK` are developer rows; `DM_FPS_LIMIT`, `DM_VK_ADPF_SPAN_ANY`, `DM_MEM_FILEBACK`, `DM_VK_IMG_LIMIT_MB` (512..8192 MiB), `DM_VK_IMG_PSI` are advanced rows; the `DM_OOT_*` distance rows are friendly and live. `DM_VK_PSO_CHEAP` was not in the part of the table returned. | n/a | read-in-source-or-docs | F/raw/branch/android/docs/advanced_settings.tsv | read 2026-12-02 | n/a |
| banana-state-39 | Frame generation: needs the user's own `Lossless.dll`; default off; motion estimation 50 %; "A game that is limited by the GPU gets no free frames from it". Advanced row "Frame generation floor" defaults to 30 fps. Open, unmerged: #703 (FSR 4.0.2 ML frame generation on the Hexagon NPU), #572 (native FG for games on the DLSS stand-in). | default off | read-in-source-or-docs | Settings-Performance.md ; Settings-Advanced.md ; F/pulls?state=open | 2026-11-21 to 2026-12-02 | n/a |
| banana-state-40 | Heat, as the project measured it: at a 30 cap in Link's house 30.0 fps and 51 to 62-64 C; uncapped 37-38 fps cool and 27-32 hot, 50 to 74 C; a 67 C phone cooled to 63 C under the cap. In the Hyrule Field walk the phone "reached thermal status 3 within 5 minutes in every run", even after cooling to 40 C. | 62-64 C capped against 74 C uncapped; status 3 within 5 min | measured-other-device | game note | 2026-11-10 and 2026-11-16 | Honor PNM-N49 / Adreno 840 phone, Qualcomm's driver |
| banana-state-41 | Overlay throttle dot: red for thermal status moderate or worse, headroom of 1.0 or more, or the main CPU cluster capped below 65 % of its top clock; yellow for light status, headroom of 0.85 or more, or a cap below 85 %. The overlay also shows GPU time, CPU clock caps and battery temperature. | 65 % / 85 % | read-in-source-or-docs | F/raw/branch/android/wiki/Heat-and-Battery.md ; Settings-Performance.md | 2026-11-21 | n/a |
| banana-state-42 | First starts: minutes of loading, then 1-20 fps with black frames until the driver's pipeline cache fills; "once the cache is full it runs at 30-60 fps". Changing the GPU driver restarts the cache. First Prepare on the phone takes about 20-45 minutes; missing shaders are built while playing since 0.3.40. | 1-20 fps at first | read-in-source-or-docs | Game-Zelda-Ocarina-of-Time.md ; Getting-Higher-FPS.md ; F (README) | 2026-11-16 to 2026-12-01 | n/a |
| banana-state-43 | Memory: startup asks for a 6.20 GiB heap; driver image allocations (about 1.6-3.6 GiB) and the guest heap (about 2 GiB) dominate; the static sun shadow map is a 288 MiB request per scene; "File-backed texture pools save little visible RAM on 12 GB devices" (the plain RAM saver); RAM saver Strong drops two texture levels and holds the texture cache to a sixth of RAM. Hokkaido 0.8.0 says of Ocarina on BN: "on 12 GB phones it uses most of the memory". | 6.20 GiB heap request | read-in-source-or-docs | game note ; Settings-Performance.md ; https://github.com/pavelgajdo/Hokkaido/releases/tag/android-0.8.0 | 2026-11-10 to 2026-11-28 | n/a |
| banana-state-44 | Swap2-Native: latest 0.2.0.2-beta (25 Nov 2026). On a POCO F7 Ultra: "about 30 fps in Kokiri Forest (the 30 fps cap); 17-18 fps in its heaviest views (Qualcomm 891.14)"; with "Grass and plants: none" and "Fog: off" Hyrule Field goes "from about 22 to 28 fps"; with "Mesh geometry" off Link's porch went 20 to 30 fps (GPU 38-40 to about 30 ms). | field 22 to 28 fps; porch 20 to 30 fps | measured-same-soc | https://github.com/mamcjr/Swap2-Native ; .../releases/tag/v0.2.0-beta ; .../releases/tag/v0.1.9.1-beta | 2026-11-17 to 2026-11-25 | POCO F7 Ultra, Snapdragon 8 Elite / Adreno 830 |
| banana-state-45 | Swap2-Turnip 0.1.1 (28 Nov 2026; for Android 16): Castle Town on Turnip went from 10.3 to 12.6-13.1 fps (GPU 87 to 70-71 ms); the gain needs the shader library of Swap2-Native's next update. | 10.3 to 12.6-13.1 fps | measured-same-soc | https://github.com/mamcjr/Swap2-Turnip/releases/tag/v0.1.1 | 2026-11-28 | POCO F7 Ultra, Adreno 830 |
| banana-state-46 | Anka Native: latest v0.3.0 (15 Nov 2026), nothing since; "Kokiri Forest runs at about 14 fps on our test phone". | about 14 fps | read-in-source-or-docs | https://github.com/EddizEge/AnkaNative/releases.atom | 2026-11-15 | the project's test phone |
| banana-state-47 | DroidPlay Core: latest 0.8.14 (25 Nov 2026). Galaxy S25 Edge: Ocarina's Kokiri pond 20.0 fps (19.2 on 0.8.13) at the default scale; the replay thread uses 5 ms less and the completion thread 8 ms less CPU a frame. For another game it now keeps the GPU clock up by default because the governor dropped the GPU to 160 MHz and the frame rate to 20. | pond 20.0 fps | measured-same-soc | https://github.com/enjoyerofslop/droidplay-core/releases/tag/v0.8.14 | 2026-11-25 | Galaxy S25 Edge (Adreno 830) |
| banana-state-48 | The nx2android fork with Switch 2 support (DeathKhan, "Switch 2 v1.0", 10 Nov 2026): Kokiri Forest outdoors a locked 30 fps over a 280 s walk (frame p50 33.3 / p95 33.65 / max 34.5 ms) with GPU 20-20.6 ms; heavy views (1,100-2,050 draws) GPU 25-34 ms and about 23 ms of replay CPU: "Those stretches fall to 20 fps." About 8.1 GB PSS; no session over about 5 minutes. Its release notes say "the Android thermal status feeds the host's heat cap". | 30 fps in Kokiri; 20 fps in heavy views | measured-same-soc | https://github.com/enjoyerofslop/droidplay-core/issues/195 ; https://github.com/DeathKhan/nx2android/releases/tag/switch2-v1.0 | 2026-11-10/11 | AYN Odin 3, Adreno 830, stock driver 0x80320048, Android 15 |
| banana-state-49 | Hokkaido 0.8.0 (28 Nov 2026) bundles Banana Native v0.3.55-preview (was v0.3.45); it was tested on a Galaxy S26 (Exynos) only and gives no Ocarina frame rate for Adreno 830. Hokkaido 0.6.5 / 0.6.6 (15 Nov) were tested on a Galaxy S25 (Adreno 830, 12 GB, Android 17). | n/a | read-in-source-or-docs | https://github.com/pavelgajdo/Hokkaido/releases/tag/android-0.8.0 ; https://github.com/pavelgajdo/Hokkaido/releases.atom | 2026-11-15 to 2026-11-28 | n/a |
| banana-state-50 | No project named "OoT Native" was found. Peanuts Native (a Banana fork for Switch 1 games) is folded back: the default APK "includes experimental profiles for the 87 Switch titles from Peanuts Native 0.1.9". | 87 profiles | read-in-source-or-docs | F (README) ; web search of 2026-12-02 | 2026-12-01 | n/a |
| banana-state-51 | Roadmap for Ocarina speed: the parked branches (`oot30-occ*`: "measured, no gain; not the main castle cost"; `oot-30fps`, `DM_VK_POOL_FB_EVERY`: "untested ideas for Ocarina of Time castle speed") stayed in the previous lead's private repository; `oot-perf`, `oot30-xlate` and `oot30-submit` have open phone measurements. Diagnostic runs: occlusion queries off saved 6.9 ms, event waits off 3.5 ms. Open PRs that touch the replay: #603 (16 command buffer slots, passes kept), #523 (mesh compute look-ahead), both with conflicts. No multi-threaded replay or draw batching PR was found; a per-pass shading rate key (`vrs_passes`, #754) was merged 1 Dec for another game. | 6.9 ms and 3.5 ms in diagnostics | read-in-source-or-docs | F/raw/branch/android/docs/maintainers/open-work.md ; game note ; F/pulls?state=open | 2026-11-12 to 2026-12-02 | diagnostics on an Adreno 840 |
| banana-state-52 | Project status for Ocarina: "Experimental"; README: "about 30 fps in Kokiri Forest, 50 indoors"; wiki: "about 26-30 fps on Qualcomm's driver, and indoors about 50". The guide numbers come from a Snapdragon 8 Elite Gen 5 (Adreno 840), 16 GB. | 26-30 fps Kokiri, about 50 indoors | measured-other-device | F (README) ; Game-Zelda-Ocarina-of-Time.md ; Tested-Devices.md | 2026-11-15 to 2026-12-01 | Honor PNM-N49, Adreno 840, 16 GB |
| banana-state-53 | "Recommended" (one tap, top of the game page) selects the system driver (from 0x80320000), the Performance preset and Full vegetation off. "Keep GPU clock up" is not recommended automatically. | n/a | read-in-source-or-docs | Game-Zelda-Ocarina-of-Time.md ; frame-rate.md | 2026-11-21/30 | n/a |
| banana-state-54 | A CPU clock cap alone can cost the step: on the project's phone the game holds 30 fps with the main cluster at 2.5 GHz of 3.63 and drops to 20 fps at the 2.0-2.23 GHz caps the phone sets once warm, while thermal status still reads light. The S25 log's last window is of this kind (recording 54.9 ms a frame). | 30 to 20 fps at 55-61 % of the top clock | measured-other-device | Heat-and-Battery.md ; android/README.md ; F/issues/264 | 2026-11-21 ; 2026-11-14 | Honor PNM-N49 (Adreno 840); Galaxy S25 for the second sentence |
| banana-state-55 | To keep 30 fps through a GPU clock drop like the one seen on the Odin 3 (1050 to 734 MHz, a factor of 1.43), GPU busy time at full clock must be about 23 ms or less. Stock Kokiri S1 (30.0 ms) and foliage 25 alone (26.2 ms) do not meet that; the five switches (19.9 ms) do. | 23 ms or less at full clock | inferred | from banana-state-16, -17, -18, -28 | 2026-11-18/26 | assumes GPU time scales with 1 / clock, as the project's own note does |
| banana-state-56 | The opening movie holds a 30 cap on the same SoC on both drivers after a fix (154.9 s on the system driver, 154.4 s on Turnip Gen8 V39, against about 315 s before at a 30 cap). "This checks the opening movie, not sustained gameplay." Merged to `android` on 30 Nov (#657). | 154.9 s against about 315 s | measured-same-soc | game note ("Opening movie audio and the frame cap") | 2026-11-24 | Xiaomi 15, Snapdragon 8 Elite / Adreno 830, 12 GB, Android 17 |
| banana-state-57 | On Samsung's system driver the clock floor ran through KGSL in the S25 log, so after #710 reaches a release the floor is likely off by default on a Fold 7 too, and "Keep GPU clock up" would be the switch that restores it. | n/a | inferred | from banana-state-29 and -30 | 2026-11-14 / 2026-11-30 | an S25 log of v0.3.22; not checked on a Fold 7 or on a current build |

## Short verbatim quotes

- Wiki, Ocarina page (30 Nov 2026): "Kokiri Forest runs at about 26-30 fps on Qualcomm's driver, and indoors about 50."
- Game note: "45 and 40 run at 30, 20 at 3 vsyncs".
- Game note: "With Hold 60 fps off the frame step holds 3 vsyncs (20 fps) until the frame costs under about 33 ms."
- Game note (26 Nov): "Stock: GPU busy p50 30.0 ms (frame time p50 33.47 ms, 30.2 pace fps, pinned to two vsyncs at 60 Hz)."
- Game note (16 Nov): "The phone reached thermal status 3 within 5 minutes in every run, even after cooling to 40 degrees C first".
- Game note: "Castle market: Auto 3018 draws / GPU 33.4 ms, 50 → 1885 / 24.7, 25 → 1386 / 19.7".
- android/README (26 Nov): "R3 is still about 20% behind Qualcomm's system driver at Kokiri S1 under the same settings".
- v0.3.54 notes: "It comes at least two weeks after this one, and its date is announced first."
- v0.3.51 notes: "The GPU clock floor and the power hint follow an active frame rate cap, so there is less heat with a 30 or 40 fps cap".
- PR #776: "Long Ocarina of Time sessions on Qualcomm's driver end at `vm.max_map_count`".
- PR #629: "Hyrule Field drops from 20.1 to 12.5 fps".
- PR #700: "ended by lmkd 1.5-2 minutes after reaching Lon Lon Ranch: 6 of 7 runs on one route from one save, 15-21 minutes in".
- Getting higher FPS: "Do not use 40 or 45".
- Settings: Performance: "A game that is limited by the GPU gets no free frames from it".
- handover.md: "dead since GitHub suspended the previous account".
- Swap2-Native 0.2.0-beta: "Without the grass and the fog, Hyrule Field goes from about 22 to 28 fps on a POCO F7 Ultra."
- DroidPlay Core 0.8.14: "on a warm Galaxy S25 Edge, 50 % held 29.5–29.9 fps in Kokiri where 100 % ran 18.4–25.2".
- nx2android fork (issue #195): "Those stretches fall to 20 fps."

## Measurement tables

### A. Banana Native, Ocarina, same SoC (Adreno 830), Qualcomm system driver

| Scene | Result | GPU busy p50 | Build and settings | Device | Date | Source |
|---|---|---|---|---|---|---|
| Kokiri standing spot S1 | 30.2 pace fps (two vsyncs) | 30.0 ms at 1050 MHz | v0.3.51, Performance, vegetation off, 60 cap | AYN Odin 3 | 26 Nov | game note |
| Kokiri S1, driver comparison run | about 24.5 fps | about 38 ms (37-39) | "the same settings" as the Turnip R3 arm | AYN Odin 3 | 26 Nov | android/README |
| Kokiri village | 20.0 fps | not given | v0.3.51 base, Performance, Keep cave walls off | AYN Odin 3 Portal | 23 Nov | PR #629 |
| Kokiri path | 30 fps | 25.7-26.2 ms | #629 build, Keep cave walls on (n = 3 or 4), thermal status 3 | AYN Odin 3 Portal | 24 Nov | PR #629 |
| Forest exit to the field | 30 fps | 23.4-24.1 ms | as above | AYN Odin 3 Portal | 24 Nov | PR #629 |
| Hyrule Field | 20.1 fps | not given | v0.3.51 base, Keep cave walls off | AYN Odin 3 Portal | 23 Nov | PR #629 |
| Hyrule Field, Keep cave walls on | 12.5 (n = 1), 18.2 (n = 4), 16.2 (n = 3, warm) | not given | as labelled | AYN Odin 3 Portal | 23-24 Nov | PR #629 |
| Castle Town market | 22 fps; 18.8 at n = 4; about 15 at n = 1 | not given | as labelled | AYN Odin 3 Portal | 23 Nov | PR #629 |
| Castle Town gate, 3-minute walk | 19.0-19.1 fps | not given | v0.3.51-based, Performance, prewarm off | AYN Odin 3 Portal | 1 Dec | PR #776 |
| Deku Tree B1 | 30 fps (cap) | 25.0-26.2 ms | #629 build | AYN Odin 3 Portal | 23-24 Nov | PR #629 |
| Whole run from a save (about 192 s) | median 30, last window 17.8 fps | 31.0 ms (p90 87.0) | v0.3.22, see banana-state-30 | Galaxy S25 (12 GB) | 14 Nov | issue #264 |

### B. Lever effects

| Lever | Scene | Before | After | Device | Source |
|---|---|---|---|---|---|
| Foliage distance 25 | Kokiri S1 | 30.0 ms | 26.2 ms | Adreno 830 | game note |
| Five switches (80 / fog 3 / foliage 35 / LOD 0.5 / shadow 50) | Kokiri S1 | 30.0 ms | 19.9 ms | Adreno 830 | game note, issue #636 |
| LOD scale 0.5 | Kokiri S1 | 30.0 ms | 28.85 ms (not separable) | Adreno 830 | game note |
| Full vegetation on | Kokiri S1 | 30.0 ms | 30.3 ms (not separable) | Adreno 830 | game note |
| Draw distance 150 | Hyrule Field walk | about 2,600 draws, 21.6 fps, 33 ms | 1,445 draws, 26.5 fps, 24.8 ms | Adreno 840 | game note |
| Draw distance 100 / 50 | Hyrule Field standing | 2,345 draws, 27.5 ms | 1,110 / 16.3 ms; 692 / 14.9 ms | Adreno 840 | game note |
| Draw distance 50 / 25 | Castle market standing | 3,018 draws, 33.4 ms | 1,885 / 24.7 ms; 1,386 / 19.7 ms | Adreno 840 | game note |
| Shadow range 100 / 50 | Hyrule Field walk | about 2,600-2,760 draws | 2,382 / 2,093 | Adreno 840 | game note |
| Performance preset against Quality | Kokiri | 42.7 ms | 39.0 ms | Adreno 840 | game note |
| Full vegetation off | Kokiri | 42.7 ms | 41.0 ms | Adreno 840 | game note |
| Native upscaler (worse) | Kokiri | 42.7 ms | 48.7 ms | Adreno 840 | Getting higher FPS |
| Add-ons on (Quality, Max resolution, Texture pool x2, Full vegetation) and a 60 cap, against v0.3.0 | Kokiri S1 | 5.4 ms gap with equal settings | about 16 ms gap with the add-ons on | Adreno 830 | game note |
| Keep GPU clock up | outside Kokiri | 30 fps in 5 of 6 starts, 864 MHz | 6 of 6, 1036 MHz | Adreno 830 | frame-rate.md |
| Frame rate cap 30 | Link's house | 37-38 fps cool, 27-32 hot, 74 C | 30.0 fps, 62-64 C | Adreno 840 | game note |
| System driver against Turnip R3 | Kokiri S1 | 46 ms / 20.5 fps (Turnip) | about 38 ms / 24.5 fps (system) | Adreno 830 | android/README |

### C. Sibling runners on Adreno 830

| Runner (version, date) | Scene | Result | Device | Source |
|---|---|---|---|---|
| Swap2-Native (README, 0.2.0.2-beta, 25 Nov) | Kokiri Forest | about 30 fps (the 30 cap); 17-18 fps in the heaviest views | POCO F7 Ultra, Qualcomm 891.14 | README |
| Swap2-Native 0.2.0-beta (24 Nov) | Hyrule Field | about 22 fps; about 28 with grass and fog off | POCO F7 Ultra | release notes |
| Swap2-Native 0.1.9.1-beta (17 Nov) | Link's porch | 20 to 30 fps with Mesh geometry off (about 22 with it on) | POCO F7 Ultra | release notes |
| Swap2-Turnip 0.1.1 (28 Nov) | Castle Town on Turnip | 10.3 to 12.6-13.1 fps | POCO F7 Ultra | release notes |
| DroidPlay Core 0.8.14 (25 Nov) | Kokiri pond | 20.0 fps | Galaxy S25 Edge | release notes |
| DroidPlay Core 0.8.14 (25 Nov) | Kokiri, warm phone | 18.4-25.2 fps at 100 %; 29.5-29.9 at Render scale 50 % | Galaxy S25 Edge | release notes |
| nx2android fork "Switch 2 v1.0" (10 Nov) | Kokiri Forest, 280 s walk | locked 30 fps, GPU 20-20.6 ms; heavy views 20 fps | AYN Odin 3 | droidplay-core issue #195 |
| Anka Native 0.3.0 (15 Nov) | Kokiri Forest | about 14 fps | its test phone | release notes |

## Every frame-rate or pacing setting (exact names)

| Setting (as the app shows it) | Where | What the project says | Default | Published effect |
|---|---|---|---|---|
| Recommended (card "Recommended for this phone") | game page, Performance tab | applies the profile's values for this phone's driver | none | for Ocarina: system driver, Performance, Full vegetation off |
| Resolution: Quality / Balanced / Performance | game page; in-game Display | sets window and 3D scene together | Performance | 42.7 / no change / 39.0 ms (Adreno 840) |
| Dynamic resolution | hidden for Ocarina unless Tester settings are on | Quality is the game's own dynamic resolution | n/a for Ocarina | not measured |
| Upscaler | hidden for Ocarina unless Tester settings are on | SGSR 1 default; Native is the game's own network | SGSR 1 | Native 48.7 ms against 42.7; Bilinear no change |
| Frame rate cap | game page Speed; in-game Performance | 60 / 45 / 40 / 30 / 20 fps for Ocarina; 45 and 40 run at 30 | 60 (profile) | 30 cap: 30.0 fps, cooler |
| Hold 60 fps | game page Speed (documented for Mario Kart World) | never drop to 30; no frame holds | off | not an fps gain |
| Full game speed | games that follow their measured rate | normal speed when the rate drops | on | n/a |
| Unlocked frame rate | Game options | logic follows real time | off | "Does not raise fps" |
| Keep GPU clock up | game page Speed | stops the system lowering the GPU's top clock after menus | off | 6 of 6 against 5 of 6 starts at 30 fps; warmer |
| GPU driver | game page Speed; Settings > System | System or an installed driver | System recommended | system 1.5-2 times faster than Turnip in Kokiri (Adreno 840); about 20 % on Adreno 830 with R3 |
| Draw distance | Game settings > Advanced; in-game Performance slider | Long 300 / Medium 150 / Short 80 / Very short 40 | Auto | see table B |
| Fog at the cut | same | Light / Medium / Strong; hides the cut | Auto (off) | visual only |
| Shadow range | same | Long 500 / Medium 200 / Short 100 / Very short 50 | Auto | 10-20 % fewer draws at Short and Very short |
| Foliage distance | same | 75 / 50 / 35 % | Auto | -3.8 ms at 25 % (env value) on Adreno 830 |
| Model detail distance | same | 0.75 / 0.5 / 0.3 | Auto | not separable from stock |
| Full vegetation | Game options | off removes some grass and foliage at the next launch | off | 41.0 against 42.7 ms (Adreno 840); not separable on Adreno 830 |
| Max resolution, Texture pool x2 | Game options | more GPU work and memory | off | part of the "about 16 ms" gap of banana-state-20 |
| Keep cave walls (Qualcomm) | Game options; in-game General | fixes vanishing geometry on Qualcomm's driver | off | see banana-state-14 |
| Instanced draws, Classic render passes | Advanced | Qualcomm-driver speed-ups | off | "no change" in Kokiri |
| Background pipelines | Advanced | pipelines made on background threads | on | worst frame 8.1 s to 3.7 s (another game) |
| Use fast cores | Advanced; Settings defaults | keeps busy threads off the small cores | off | "not measured yet" |
| GPU timing | Advanced | Per segment or Per submission | profile | n/a |
| RAM saver; RAM saver: Strong | Advanced | texture data in a file; Strong also drops two texture levels | off | "File-backed texture pools save little visible RAM on 12 GB devices" (plain level) |
| Soft textures; Soft texture levels | Advanced switches > Memory | large textures lose their finest level | profile; 1 level | offered after a low-memory kill |
| Texture cache limit; Memory pressure guard | Advanced switches > Memory | 512..8192 MiB; shrink when Android stalls on memory | measured; on | n/a |
| Frame generation | Settings; in-game Performance | LSFG with the user's own `Lossless.dll` | off | no free frames for a GPU-limited game |
| Overlay (throttle dot, GPU time, CPU clock caps, battery) | Settings > Display; in-game Display | drawn by the present step | on | n/a |
| Extra environment | Advanced | one `KEY=VALUE` line per setting | none | route for `DM_` switches |
| Update shaders automatically; Build all shaders now; Compiling shaders screen | Settings > System; Prepare; preview builds | background shader updates and a capped compile screen | on; optional; 90 s cap | fewer first-visit stutters |

## Levers

| Lever | How to apply it on a Fold 7 | Expected effect on a 30 fps floor | Grade | Risk |
|---|---|---|---|---|
| Stay on the Qualcomm system driver | game page > Performance > GPU driver: System (or tap Recommended) | system is about 20 % ahead of the best Turnip in Kokiri and 18.8 against 8.4 fps in Castle Town | measured-same-soc | the Fold 7's driver version is not known to pass the 0x80320000 gate; no mesh shaders, so mesh goes through compute |
| Tap Recommended and keep the add-ons off | Performance preset, Full vegetation off; Max resolution, Texture pool x2 and Quality off | removes most of an "about 16 ms" GPU gap (roughly 10 ms after the 5.4 ms that equal settings leave) | measured-same-soc | softer picture |
| Frame rate cap 30 | game page > Speed, or in-game Performance | steady 30 where the frame fits; 62-64 C against 74 C uncapped; do not pick 40 or 45 (they run at 30) | measured-other-device | none; 20 is the only step below |
| Draw distance Medium (150) in fields; Short (80) or Very short (40) in Castle Town | in-game panel > Performance slider, live | field 2,600 to 1,445 draws and 21.6 to 26.5 fps at 150; market needs about 50 for 24.7 ms | measured-other-device | pop-in and a plain horizon; fps figures were heat-affected and are from an Adreno 840 |
| The five distance switches together | Draw distance Short, Fog at the cut Strong, Foliage distance Short, Model detail distance Nearer, Shadow range Very short | Kokiri GPU busy 30.0 to 19.9 ms, which survives a clock drop to 734 MHz | measured-same-soc | bare distance and thick white haze |
| Foliage distance | slider Short (35 %); 25 only through Extra environment `DM_OOT_FOLIAGE_DISTANCE=25` | -3.8 ms at 25 in Kokiri | measured-same-soc | near grass and ferns go |
| Shadow range Medium (200) or Short (100) | in-game slider | 10-20 % fewer draws at Short and Very short | measured-other-device | a shadow line at Short and below |
| Leave Keep cave walls off on v0.3.54 | Game options | saves 20.1 to 12.5 fps in Hyrule Field on the released build | measured-same-soc | walls, rocks and trees can vanish; cheaper after #629 ships |
| Keep GPU clock up only for the stuck-20 symptom | game page > Speed; next start | 30 fps in 6 of 6 starts against 5 of 6 | measured-same-soc | more heat on a bare phone, so throttling may come sooner |
| Leave Instanced draws and Classic render passes off | Advanced | "no change" in Kokiri on Qualcomm's driver | measured-other-device | with either on, GPU loss was seen on Adreno 830 with Turnip |
| Frame generation off | Settings | avoids taking GPU time from a GPU-limited game | read-in-source-or-docs | none |
| Warm the caches before judging | play each area once; do not switch driver; in preview let "Compiling shaders" finish; build all shaders at Prepare | removes the 1-20 fps first-visit phase | read-in-source-or-docs | time |
| Memory care on a 12 GB unit | close other apps; Soft textures on; RAM saver: Strong if killed; after the next release add the #700 switches through Extra environment | on a 12 GB handheld the kill came at 15-21 minutes without the new switches | measured-other-device | softer textures, storage writes, more stutter |
| Watch the overlay | throttle dot, GPU time, CPU clock caps, battery temperature on | tells a heat drop (red dot) from a settings problem (green dot) | read-in-source-or-docs | none |
| Physical | no case, cool start; the project says "a cooler helps" | delays the throttle that turned 30 into 20 fps | read-in-source-or-docs | none |
| Choice of build | Stable v0.3.54 today; Preview v0.3.55-preview for the 12 GB memory caps and the mesh fix; the new-key release for #629, #700, #776, #710 | not measured | read-in-source-or-docs | previews "may break a game"; one-time reinstall later, so back up saves |
| Sibling options | Swap2-Native "Grass and plants: none", "Fog: off", "Mesh geometry" off; DroidPlay Core Render scale 50 % | field 22 to 28 fps; Kokiri 29.5-29.9 fps on a warm S25 Edge | measured-same-soc | other apps with their own packs and bugs; still under 30 in Hyrule Field |

## Contradictions with the earlier reports

1. Digest: "no Adreno 830 driver exposes VK_EXT_mesh_shader". Turnip v27.0.0-R3 does on the Adreno 830 (26 Nov 2026). Qualcomm's own drivers (system 0x80320048, custom 891.14) still do not, and the system driver is still faster.
2. Digest and report 11 (line 151): "the runner accepts 60/30/20/15". For Ocarina the list is 60 / 45 / 40 / 30 / 20 and only 60, 30 and 20 are real; 45 and 40 run at 30. The 15 choice belongs to other games.
3. Digest and report 07 (lever table, row 3): "Draw distance Medium cut draws 3,018 to 1,885 ... in Castle Town market". The 1,885 figure was at distance 50. Medium is 150, and in the market "at 125 hardly any difference". Medium does work in Hyrule Field (2,600 to 1,445 draws).
4. Report 11 (D16c): the owner of the growing maps "is unproven" with "no fix at the cause yet". PR #776 (1 Dec) measures the owner and adds an arena that is on by default for Qualcomm's driver; it is merged and unreleased.
5. Digest: Banana is hosted at `git.eden-emu.dev/moceure/BananaNative`. The repository now belongs to `Wick3dPhant0m`; the old address redirects.
6. Digest: the frame "is GPU-bound ... not by pixels". This still holds for Banana on Qualcomm's driver at full clock. Two refinements: a throttled phone can be bound by the replay's recording (S25 log; the Honor's CPU caps), and DroidPlay Core measured a large scene-size effect on a warm S25 Edge.
7. The wiki in the repository runs ahead of the released app: its Ocarina page says Keep cave walls costs "About 3 fps in the field on an Odin 3", which describes PR #629 (unreleased). On v0.3.54 the measured cost is 20.1 to 12.5 fps.
8. Digest: Swap2-Native "docs at commit 7325c22". Current: 0.2.0.2-beta (25 Nov) and Swap2-Turnip 0.1.1 (28 Nov).
9. Wiki: Foliage distance is "Not measured to lower the object count yet". The game note of 26 Nov measures -3.8 ms GPU busy at 25 % on an Adreno 830.

## Dead ends

- No Galaxy Z Fold 7 (SM-F966) report in the Banana Native tracker (searches "F966" and "Fold 7") or its device pages.
- "OoT Native": no project of that name found by search.
- `github.com/moceure/BananaNative`: the fetch timed out; the hand-over notes say the account was suspended.
- No announced date for the first new-key release (issue #702 showed no body text; the wiki gives none).
- `DM_VK_PSO_CHEAP`: not in the part of `advanced_settings.tsv` that the reader returned (the rows between `DM_VK_OQ_SPLIT_PASS` and `DM_VK_PSO_WAIT_MS` were cut).
- No 24 or 40 fps cap, and no adaptive or thermal cap for Android, in Banana's docs or switch table.
- No multi-threaded replay or draw batching pull request in Banana Native (nx2android has a "Multithread replay" option for its own ports).
- `docs/players/performance.md` has no Ocarina numbers (only two other games).
- Anka Native: no release after 0.3.0; its repository pages were not opened beyond the release feed.
- Not read for lack of budget: the wiki's FAQ, GPU-Drivers, Settings-Game, Playing and Live-Shader-Building pages; `docs/reference/rendering.md` and `memory.md`; the Hokkaido, DroidPlay and Swap2 issue trackers.
- The `oot-perf`, `oot30-xlate`, `oot30-submit` and `oot-30fps` branches are not in the public repository (they stayed in the previous lead's private repository).

## Open questions

1. Which system driver version does a Fold 7 on One UI 9 report, and does it pass the 0x80320000 gate? Does it have `VK_QCOM_queue_perf_hint`, or does the floor go through KGSL as in the S25 log?
2. Does One UI cap `max_pwrlevel` in play as the Odin 3's system does? What GPU clock does a Fold 7 hold in Hyrule Field after 10, 20 and 30 minutes?
3. How fast does a bare Fold 7 reach thermal status 2 at a 30 cap, and does a 20 cap avoid it? The S25 log shows status 2 inside 3 minutes.
4. What do Draw distance 150 and 80 give in fps on an Adreno 830? Only draw counts and Adreno 840 times exist.
5. Does the 120 Hz panel change anything? The frame step counts 60 Hz vsyncs; which window rate the app asks for at a 20 fps hold on a Samsung panel is not documented (the nx2android fork saw display reconfiguration on the Odin 3 at a 20 Hz request).
6. Is "Hold 60 fps" shown for Ocarina in the current app? The docs disagree, and the S25 log shows `DM_FPS_HOLD60=1`.
7. What do the Aspect ratio choices (1:1, 10:9, Screen shape) cost on the Fold 7's inner display? Not measured anywhere.
8. Is a 12 GB Fold 7 killed at Lon Lon Ranch like the 12 GB Odin 2, and do the preview's "lower memory caps for Ocarina of Time on 12 GB phones" prevent it?
9. When does the new-key release ship, under which package name, and does it carry #629, #700, #776 and #710?

## Sources

Banana Native (official repository; all pages read on 2 Dec 2026):
- Repository and README: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative (README last changed 1 Dec 2026; branch `android` last commit 2 Dec 2026)
- Release feed: https://git.eden-emu.dev/moceure/BananaNative/releases.rss (redirects to the address above)
- Releases: .../releases/tag/v0.3.54 (28 Nov 2026), v0.3.53-preview (24 Nov), v0.3.52-preview (23 Nov), v0.3.51 (22 Nov), v0.3.50 (21 Nov)
- MAINTAINERS.md (28 Nov); docs/maintainers/open-work.md and handover.md (28 Nov)
- docs/players/performance.md; docs/players/videos.md
- wiki/Updates.md (30 Nov); wiki/Settings-Performance.md (21 Nov); wiki/Game-Zelda-Ocarina-of-Time.md (30 Nov); wiki/Getting-Higher-FPS.md (16 Nov); wiki/Heat-and-Battery.md (21 Nov); wiki/Settings-Advanced.md (21 Nov); wiki/Troubleshooting.md (21 Nov); wiki/Side-Panel-In-Game.md (21 Nov); wiki/Settings-Overview.md (1 Dec); wiki/Device-Reports.md and wiki/Tested-Devices.md (15 Nov)
- dm/games/0400486024DEC000/README.md (the game note; sections dated 10 to 26 Nov 2026)
- docs/reference/frame-rate.md (sections dated to 26 Nov 2026)
- android/README.md (Custom GPU drivers, 26 Nov 2026)
- docs/advanced_settings.tsv (repository state of 2 Dec 2026)
- Pull requests: #776 (merged 1 Dec), #629, #700, #701, #710 (merged 30 Nov); pull request lists (open, and "Ocarina" by recent update)
- Issues: #264 (14 Nov), #438 (18 Nov), #636 (24 Nov), #702 (27 Nov); issue searches "F966", "Fold 7", "Ocarina fps"

Look-alikes, read only to classify them:
- https://github.com/Raphix91/BananaNative (stale v0.1.x copy)
- https://git.eden-emu.dev/inazuma2k8/BananaNative (stale fork)

Siblings:
- Swap2-Native: https://github.com/mamcjr/Swap2-Native (README) ; releases v0.2.0.2-beta (25 Nov), v0.2.0-beta (24 Nov), v0.1.9.1-beta (17 Nov) ; feed https://github.com/mamcjr/Swap2-Native/releases.atom
- Swap2-Turnip: https://github.com/mamcjr/Swap2-Turnip/releases/tag/v0.1.1 (28 Nov)
- Anka Native: https://github.com/EddizEge/AnkaNative/releases.atom (latest v0.3.0, 15 Nov)
- DroidPlay Core: https://github.com/enjoyerofslop/droidplay-core/releases/tag/v0.8.14 (25 Nov) ; https://github.com/enjoyerofslop/droidplay-core/issues/195 (11 Nov)
- nx2android fork with Switch 2 support: https://github.com/DeathKhan/nx2android/releases/tag/switch2-v1.0 (10 Nov) ; upstream https://github.com/shirai91/nx2android
- Hokkaido: https://github.com/pavelgajdo/Hokkaido/releases/tag/android-0.8.0 (28 Nov) ; feed https://github.com/pavelgajdo/Hokkaido/releases.atom

Repository files consulted for the earlier position:
- /home/user/Compiler/research/07-closing-open-challenges-banana-anka.md (line 38)
- /home/user/Compiler/research/11-claude-fact-check-of-gemini-f7rk-unified.md (lines 78, 80, 151, 163)
