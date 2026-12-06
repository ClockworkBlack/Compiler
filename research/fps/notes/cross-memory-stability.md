# Cross-cutting track: memory and process stability

Angle: keeping a 20-30 minute session free of kills and swap collapses on the 12 GB and 16 GB Galaxy Z Fold 7 (SM-F966U1, Snapdragon 8 Elite for Galaxy, Adreno 830, One UI 9 / Android 17, no root).
Research session: 2 December 2026. Every claim below comes from a page opened in this session unless it is graded `unverified-lead`. Nothing here was measured on a Fold 7.

## Summary

1. **New and never researched: Android 17 has a per-app Memory Limiter.** AOSP documents a hard cap per app (all its processes together) of 8,192 MiB on the 12 GB RAM tier and 10,240 MiB on the 16 GB tier, with throttling from 90 % of that. Both workloads sit near those numbers. Whether Samsung's One UI 9 enforces it on the Fold 7 was not found; one adb command answers it (`adb shell am memory-limiter status`).
2. **Ocarina on a 12 GB phone is still killed in long sessions.** Banana Native's own test on a 12 GB AYN Odin 2 (RAM saver Strong, 30 fps cap) was ended by the low-memory killer 15-21 minutes in, in 6 of 7 runs. A set of texture-cache switches made 2 of 2 runs survive, but they are off by default and not in a released build yet.
3. **No Banana Native release since 28 Nov 2026.** v0.3.54 (stable) and v0.3.55-preview carry only the hand-over notice. The "lower memory caps for Ocarina of Time on 12 GB phones" exist only in the preview line.
4. **The memory-map crash now has a measured owner and a fix upstream.** On an AYN Odin 3 (Adreno 830, the Fold 7's GPU) the Qualcomm driver's pipelines hold the blocks; a new allocator arena (`DM_VK_HOSTMEM_ARENA`, default on for Qualcomm's driver on the development branch) cut the count. Without it, sessions crashed after about 220,000 frames (about 2 hours at 30 fps), or reached 80 % of the limit two minutes after loading when prewarm had a large key list.
5. **Samsung's Android 17 kernel behaves as the default 65,530-map limit.** A Galaxy S25 on Android 17 logged 57,807 of 65,530 maps and then aborted. Nobody has reported a directly read value: the app's read is refused by SELinux.
6. **16 GB is not immunity.** A 16 GB Adreno 840 phone went from 30 fps to 9-10 fps and crashed within minutes while MemAvailable fell from 6.5 GiB to 1.5 GiB; 16 GB phones keep only about 2 GiB "available" by design.
7. **Memory pressure costs frames before it costs the session.** On a Galaxy S25, free memory under 1 GB made game code fault back in from storage (up to 2,500 major faults a frame).
8. **GTA V: the Rockstar launcher is the memory problem, not the game.** Its Social Club helper processes hold about 5 GB; on a 12 GB AYN Thor the sign-in burst (0.5 to 5.4 GB in 30 s) got the session killed on every one of 7 attempts, and closing other apps did not help. On a 16 GB Thor the game ran with 4 GB free at 720p.
9. **GTA V needs a DXVK memory budget passed as an environment variable.** Without it GPU memory grew to 5.4 GB and the game died after about 8 minutes (Mali device); GameNative's container setting did not reach DXVK and the fix (PR #2170) is still open.
10. **"Disable child process restrictions" is a persistent setting in AOSP source and exists by that name on One UI 9.0.** No measurement was found for RAM Plus on One UI 9, for a near-full UFS drive, or for reboot-versus-no-reboot.

## Claims

Grades: measured-fold7, measured-fold7-other, measured-same-soc, measured-other-device, read-in-source-or-docs, vendor-statement, community-report, inferred, unverified-lead.
Source keys are expanded in "Sources".

| id | Statement | Value | Grade | Source | Source date | Device and conditions |
|---|---|---|---|---|---|---|
| memory-stability-01 | Banana Native's repository moved to the new lead's account (the old address redirects). No release has appeared since 28 Nov 2026; a user asked "No update of banana native???" on 2 Dec 2026. The first release by the new team "comes at least two weeks after this one". | Latest: v0.3.54 stable and v0.3.55-preview, both 28 Nov 2026 | read-in-source-or-docs | B-REL, B-ISSUES | 2026-11-28; 2026-12-02 | n/a |
| memory-stability-02 | The 12 GB memory caps for Ocarina are documented only for the preview line. v0.3.52-preview lists "lower memory caps for Ocarina of Time on 12 GB phones"; v0.3.54 stable "has no other changes" beyond the hand-over card (that stable therefore lacks the caps is my reading of those two notes). The low-RAM profile keys apply only when MemTotal is 12 GiB or less. | Applies at MemTotal <= 12 GiB; not applied at 15,035 MiB | read-in-source-or-docs | B-REL, B-698 (log line) | 2026-11-23; 2026-11-28; 2026-11-27 | Log line from a 16 GB Xiaomi phone on v0.3.53-preview (translated from a Spanish log) |
| memory-stability-03 | Banana Native still lists "Ocarina of Time can still run out of memory on some phones" (#438) as a known issue; #438 is open and was last touched by two commits on 30 Nov 2026. | Open, 12 comments | read-in-source-or-docs | B-REL (v0.3.50 notes), B-438 | 2026-11-21; 2026-11-30 | n/a |
| memory-stability-04 | On a 12 GB phone, Ocarina was ended by lmkd 1.5-2 minutes after reaching Lon Lon Ranch, 15-21 minutes into a run, in 6 of 7 runs on one route from one save. | 6 of 7 runs killed; 15-21 min; MemAvailable 0.7-1.0 GiB at the arrival | measured-other-device | B-700, B-MEM | 2026-11-27 | AYN Odin 2 (Snapdragon 8 Gen 2, Adreno 740, 12 GB, 11 GiB MemTotal, Android 13), Turnip Mesa 27.0.0-devel, RAM saver Strong, 30 fps cap, draw distance 40, foliage 50, `DM_VK_IMG_RESERVE_MB=1536` |
| memory-stability-05 | With `DM_VK_IMG_PARK=30 DM_VK_IMG_GPU_AVAIL_MB=1536 DM_VK_IMG_SUPERSEDE=1 DM_VK_IMG_HOLD=1 DM_VK_IMG_UPDATE_MS=500` (plus `DM_VK_IMG_DEFICIT=1 DM_VK_IMG_AGE=1800`) two runs passed the same spot. The five new switches are off by default. | 2 of 2 runs passed (quit by the player at 21 and 15.5 min); lowest MemAvailable 595 and 851 MiB; median 21.8-23.6 fps | measured-other-device | B-700, B-MEM | 2026-11-27 | Same phone and settings as 04. Not checked on Qualcomm's driver; two runs, neither to 26 min |
| memory-stability-06 | The fix removes the spike, not the baseline: total PSS peaks at 7.8-8.2 GB with or without it; the driver's share (Gfx dev) grows from 1.7-1.9 to 2.3 GB in every run; on this phone lmkd acts at 12-20 % PSI (some avg10), before Banana's 25 % shrink mark. | PSS peak 7.8-8.2 GB; Gfx dev 1.7-1.9 -> 2.3 GB; lmkd at PSI 12-20 % | measured-other-device | B-700, B-MEM | 2026-11-27 | Same as 04 |
| memory-stability-07 | On the Fold 7's GPU with Qualcomm's driver, the memory-map blocks belong to the driver's pipelines (about 2.6 blocks of 64 KiB or more per pipeline). Two sessions ended at 66,071 and 66,084 maps after about 220,000 frames. With prewarm on and 7,563 keys from earlier runs, the phone was at 52,284 maps two minutes after loading. | Crash at ~220,000 frames (my conversion: about 122 min at 30 fps, 183 min at 20 fps); 52,284 maps (80 %) after 2 min with prewarm | measured-same-soc | B-MEM | 2026-11-27 to 2026-12-01 | AYN Odin 3, Adreno 830, Qualcomm driver 0x80320048, Ocarina v131072, `DM_VK_PREWARM=0` for the owner measurement |
| memory-stability-08 | Upstream fix: `DM_VK_HOSTMEM_ARENA` (needs a restart; default 1 on Qualcomm's driver, 0 elsewhere) serves the driver's 64 KiB-1 MiB blocks from one reserved 8 GiB range. | 3-min walk: 36,825 maps without, 30,069 with; 19.1 vs 19.0 fps. Long session: 45,498 maps after 185,000 frames with the arena; 56,846 after 144,000 and 60,898 after 220,000 without, then a crash | measured-same-soc | B-MEM | 2026-11-27 to 2026-12-01 | Same phone as 07, Castle Town gate, prewarm off |
| memory-stability-09 | The arena and the texture-cache switches of 05 are on the development branch only; no released APK has them as of 2 Dec 2026 (the last releases are dated 28 Nov and state no other changes; the measurements run to 1 Dec). | Not in v0.3.54 or v0.3.55-preview | inferred | B-REL, B-MEM, B-700 | 2026-11-28 to 2026-12-02 | From the release dates and notes |
| memory-stability-10 | A Galaxy S25 (SM-S931W) on Android 17 (SDK 37), Adreno 830, logged 54,975 and 57,807 maps "of 65530" and then aborted (SIGABRT, std::bad_alloc); another log shows 54,322 (82 %) with an 838.9 ms frame at 412 s. Upstream reads these as failures at the default limit ("mmap and mprotect fail at 65,560-66,276 maps in #265, #338 and #349"). | Limit behaves as 65,530 on Samsung's Android 17 kernel | measured-same-soc | B-338, B-MEM | 2026-11-15 (logs); issue updated 2026-12-01 | Banana Native 0.3.25, Qualcomm driver (Vulkan 1.3.284) |
| memory-stability-11 | The app cannot read `/proc/sys/vm/max_map_count`: the open is refused (errno 13, SELinux), so every "of 65530" in the logs is an assumed default, not a value read. No directly read value for an S25 or Fold 7 was found. | errno 13 on an Honor test phone and a Xiaomi Poco F9 Ultra | read-in-source-or-docs | B-MEM, B-698 | 2026-11-16; 2026-11-27 | Honor (Adreno 840), Xiaomi (Android 16) |
| memory-stability-12 | A 16 GB phone is not safe either: Ocarina ran at a locked 30 fps in Kokiri Forest, then after 1-2 minutes fell to 9-10 fps and stopped with the out-of-memory prompt. The log shows MemAvailable 6,492 -> 1,526 MiB while maps rose 11,191 -> 39,128 (59 %). | 30 -> 9-10 fps -> crash in 1-2 min; MemAvailable 6.5 -> 1.5 GiB | measured-other-device | B-698 | 2026-11-27 | Xiaomi Poco F9 Ultra, Snapdragon 8 Elite Gen 5 / Adreno 840 (not the Fold 7's chip), 16 GB (MemTotal 15,035 MiB), Android 16, v0.3.53-preview, Qualcomm driver 891.14, RAM saver Strong |
| memory-stability-13 | 16 GB phones keep little memory "available" by design. Upstream cites 2 GiB of 15 GiB free, where a permanent one-eighth reserve starved the texture cache to 0.1-0.4 fps; and after New Game the process went 2.7 -> 5.3 GB PSS in 10 s with MemAvailable down to 1.0-1.7 GB. | 2 GiB of 15 GiB; 0.1-0.4 fps; MemAvailable 1.0-1.7 GB | measured-other-device | B-MEM, B-GAME | undated entries; 2026-11-10 | A 15 GiB phone (unnamed); HONOR PNM-N49 (SM8850, 16 GB) |
| memory-stability-14 | RAM saver levels, as shipped. **RAM saver**: texture pools kept in a file, texture cache capped at a quarter of MemTotal (2.7 GiB at 11 GiB), finest level dropped from large block-compressed textures. **RAM saver: Strong**: finest two levels dropped (a sixteenth of the bytes), cache capped at a sixth (1.8 GiB at 11 GiB), one background pipeline compile at a time. Both default Off. File-backing texture pools "saves little visible RAM" on 12 GB devices. | 1/4 vs 1/6 of MemTotal; 1.8 GiB at 11 GiB | read-in-source-or-docs | B-MEM, B-WIKI-PERF | wiki page edited 2026-11-22 | n/a |
| memory-stability-15 | Compressed swap helps this game little: Ocarina's CPU-read pools (1,737 and 232 MiB) compress to about 0.6-0.7 of each byte in zram. Shader-code pools (343.9 MiB) are file-backed by default. | zram keeps 0.6-0.7 of each byte | read-in-source-or-docs | B-MEM, B-GAME | 2026-11-10 (phone run) | Figures from Anka Native's measurements, quoted by Banana |
| memory-stability-16 | Texture-cache reserve: on devices with MemTotal of 12 GiB or less it is an eighth of RAM while the system stalls and a 32nd (at least 512 MiB) otherwise; `DM_VK_IMG_RESERVE_MB=<MiB>` pins it. An 11 GB phone "survives with DM_VK_IMG_RESERVE_MB=1536 + DM_VK_PCACHE=0" (issue #443 title; issue not opened). | 1/8 vs 1/32 of RAM; 1,536 MiB | read-in-source-or-docs (rule); community-report (#443 title) | B-MEM, B-438 (cross-reference) | after v0.3.24; 2026-11-22 | #443: 11 GB phone, Turnip |
| memory-stability-17 | Low free memory causes stutter before any kill: while driver compiles took free memory under 1 GB, the game's code and shader library faulted in from storage again, up to 2,500 major faults a frame. | < 1 GB free; up to 2,500 major faults a frame; p95 frame time 30-38 ms before vs 17.7-19.4 ms after the fix | measured-same-soc | B-MEM | undated entry (v0.2.x-0.3.x era) | Galaxy S25, Adreno 830, Turnip Gen8 V39-patched, Ocarina from the title |
| memory-stability-18 | Settings that add memory in Ocarina: **Max resolution** and **Texture pool x2** ("More memory"; default Off). Frame generation images sit outside the texture cache, and Strong does not turn frame generation off. | n/a | read-in-source-or-docs | B-WIKI-OOT, B-WIKI-PERF, B-MEM | wiki edited 2026-11-22 | n/a |
| memory-stability-19 | How a kill shows up: `dumpsys activity exit-info <package>` gives `reason=3 (LOW_MEMORY)`; logcat has `lowmemorykiller: Kill '...:game' ... device is low on swap ... thrashing` or `reason: critical pressure`. | n/a | read-in-source-or-docs | B-MEM | undated entries | n/a |
| memory-stability-20 | Android 17's Memory Limiter sets platform limits per RAM tier. 12 GB tier (MemTotal 9,216 to under 14,336 MiB): 8,192 MiB for an app with a visible process, 4,096 MiB otherwise, 4,096 MiB of swap per process. 16 GB tier (14,336 to under 18,432 MiB): 10,240 / 5,120 / 5,120 MiB. Throttling (`memory.high`) starts at 90 %. No platform limit at 18,432 MiB MemTotal or more. | 12 GB: max 8,192 MiB, high 7,373 MiB. 16 GB: max 10,240 MiB, high 9,216 MiB | read-in-source-or-docs | A-ML | undated; read 2026-12-02 | Official AOSP documentation |
| memory-stability-21 | What crossing the limit does. Above `memory.high` the kernel throttles allocations, drops the app's clean file pages and swaps its inactive anonymous pages to zram (the app "might experience temporary execution throttling"). Past `memory.max`, or with swap exhausted, the app is terminated. The cap is on the package UID cgroup, so all of an app's processes share it. The exit reason is `REASON_OTHER` with "MemoryLimiter:AnonSwap" in the description. | n/a | read-in-source-or-docs | A-ML, A-BC | undated; read 2026-12-02 | n/a |
| memory-stability-22 | Whether a phone enforces the limits is device-specific and readable without root: `adb shell am memory-limiter status` (limits, killing, memHigh, memMax, swapMax), and `am memory-limiter ignore <uid>` lifts it for one app for testing. "These commands have no effect on a device which does not impose memory limits." Samsung's adoption for One UI 9 was not confirmed in anything found; Banana Native's tracker has no result for "MemoryLimiter". | Unknown for SM-F966U1 | read-in-source-or-docs (commands); community-report (Samsung status, press article) | A-BC, A-ML, GIZ, B-ISSUES search | undated; 2026-08-22; 2026-12-02 | n/a |
| memory-stability-23 | If One UI 9 enforces the 12 GB tier, both workloads are at or over it: Ocarina's PSS peak is 7.8-8.2 GB (2.3 GB of it GPU driver memory, which may or may not be counted), and GTA V carries about 5 GB of Social Club helpers on top of the game inside one app UID. The 16 GB tier (10,240 MiB) leaves a margin for Ocarina and little for GTA V. | 8,192 MiB cap vs 7.8-8.2 GB and vs ~5 GB + game | inferred | A-ML, B-700, TB-PERF | 2026-12-02 | From claims 06, 20, 26 |
| memory-stability-24 | lmkd defaults in AOSP (high-performance devices): partial stall 70 ms, complete stall 700 ms, thrashing limit 100 %, free-swap floor 20 %, and at critical level any process is eligible (minimum oom_adj 0). Samsung's values for One UI 9 were not found. | 70 ms / 700 ms / 100 % / 20 % | read-in-source-or-docs | A-LMKD | undated; read 2026-12-02 | n/a |
| memory-stability-25 | On a 12 GB handheld, GTA V Legacy (Steam) never got past the Rockstar Games Launcher sign-in: `SocialClubHelper.exe` (CEF) started up to 8 processes totalling about 5.8 GB, the session's memory went from 0.5 to 5.4 GB in 30 s, and lmkd killed 13 apps in under half a second, ending with the launcher. MemAvailable was still about 3.8 GB and swap about 80 % free. Closing all other apps, a 4 GB swap file, parking the helpers on slow cores and raising `psi_complete_stall_ms` to 900 did not help. | 7 of 7 attempts killed | measured-other-device | DD-2471 | 2026-11-11 | AYN Thor, Snapdragon 8 Gen 2, 12 GB (11.2 GB usable) + 4 GB zram, Android 13, DroidDeck 0.7.0 Preview (not GameNative; same Wine-side Rockstar stack) |
| memory-stability-26 | On a 16 GB handheld in GameNative, nine `SocialClubHelper.exe` processes held about 5 GB; free memory was 4 GB at 1280x720 and 3.3 GB at 1920x1080 with the GPU at 2.5 GB; the first of two Full HD sessions was killed by Android about 90 s in. Identical runs differ by up to 10 % with "Android's memory and scheduler state". | ~5 GB helpers; 4 GB / 3.3 GB free; 1 of 2 FHD sessions killed | measured-other-device | TB-PERF, TB-README | 2026-10-10 | AYN Thor, Snapdragon 8 Gen 2, 16 GB, Android 13, GameNative 1.3.0, GTA V Legacy 1.0.3889.0 (Epic), all settings Low, Turnip with `maxDeviceMemory=2048`, DXVK 2.4.1 gplasync |
| memory-stability-27 | GTA V Legacy needs a DXVK memory budget: without a working `dxgi.maxDeviceMemory`, GPU memory grew to 5.4 GB and the game died after about 8 minutes. With `DXVK_CONFIG=dxgi.maxDeviceMemory=1024;dxgi.maxSharedMemory=1024;dxgi.maxFrameRate=30` two 45-minute soaks ran without a crash at about 2.5 GB of GPU memory and about 2 GB of RAM free. Budgets of 512 and 2048 both hit the memory wall again. | 5.4 GB and ~8 min without; 2 x 45 min with 1024 | measured-other-device | GN-2173 | about 2026-10-17 (date not shown; its PR #2170 opened that day) | Xiaomi 17T Pro, Dimensity 9500, Mali-G1 Ultra (no native BCn, so textures are decoded: the right number will differ on Adreno), Android 16, GameNative 1.3.0 own build, GTA V Legacy (Steam) |
| memory-stability-28 | GameNative's container setting did not reach DXVK ("The container setting does not reach DXVK today; the env line above does"); the fix, PR #2170, was still open when read on 2 Dec 2026. | PR #2170 open since 2026-10-17 | read-in-source-or-docs | GN-2173, GN-2170 | 2026-10-17; read 2026-12-02 | GameNative 1.3.0 (commit c78519c); not re-tested on v1.4.1 |
| memory-stability-29 | DXVK: `dxgi.maxDeviceMemory` / `dxgi.maxSharedMemory` only change what is reported to the game ("not a hard cap and applications can choose to ignore it"). `dxvk.maxMemoryBudget` is a debug option ("expect severe performance degradation"). | n/a | read-in-source-or-docs | DXVK | master, read 2026-12-02 | n/a |
| memory-stability-30 | GameNative v1.4.1 (25 Nov 2026) is still the latest release. Memory-related entries: gamescope "use less memory and CPU" (#2393), "Rockstar: launch without internet" (#2491, merged 23 Nov), and since 1 Nov session telemetry with memory pressure, process PSS p95 and last exit reason (#2296). Nothing on lmkd, phantom processes or the Memory Limiter. | v1.4.1, 2026-11-25 | read-in-source-or-docs | GN-REL, GN-2491, GN-2296 | 2026-11-25; 2026-11-23; 2026-11-01 | n/a |
| memory-stability-31 | GTA V's own RAM requirements: Enhanced minimum 8 GB, recommended 16 GB dual-channel (Rockstar support page, last updated 10 Dec 2025, seen only in a search summary; the page and the Steam store pages could not be opened). Legacy minimum 4 GB is the earlier reports' figure. | 8 GB / 16 GB (Enhanced); 4 GB (Legacy min) | unverified-lead | RS | 2025-12-10 | n/a |
| memory-stability-32 | In AOSP source the flag behind "Disable child process restrictions" (`settings_enable_monitor_phantom_procs`, default true) is in `PERSISTENT_FLAGS`, so the toggle is stored as a `persist.` system property and survives a reboot. | Persistent | read-in-source-or-docs | A-FFU | main branch, read 2026-12-02 | AOSP; not confirmed on Samsung firmware |
| memory-stability-33 | On One UI 9.0 (Android 17) the switch is in Developer options under its AOSP name, "Disable child process restrictions". It is a different setting from "Background process limit" and "Don't keep activities". | Present on One UI 9.0 | read-in-source-or-docs | VPH | 2026-11-16 | Samsung SM-S942N; third-party help page with screenshots |
| memory-stability-34 | The phantom-process limit (32) is counted across the whole device, and the trimmer kills app-owned child processes first. Shown by a Samsung bug on mainland-China firmware where leaked `top` children of system_server filled the 32 slots; fixed in One UI 8.5; other regions not affected. | 32, device-wide | community-report | GUI | 2026-08-19 | Reverse-engineering write-up (translation of a juejin.cn post) |
| memory-stability-35 | Samsung's background limits act on apps that are not in front: sleeping (unused about 3 days; jobs, alarms and foreground services restricted) and deep sleeping (unused 16 days; active only while opened). Exceptions: Settings > Device care > Battery > Background usage limits. A minimized heavy game "will cease working in the background" unless its battery profile is Unrestricted (Settings > Apps > app > Battery). | 3 days / 16 days | vendor-statement (Samsung); community-report (SamMobile) | SAM-DEV, SAMMOBILE | undated; 2026-09-14 | n/a |
| memory-stability-36 | No new measurement of RAM Plus was found for One UI 9. A week-long subjective test found no noticeable change on 8-12 GB Galaxy phones with it off. | No measured data | community-report | AP | 2026-08-06 | Galaxy S21 and three other Galaxy phones, no frame-time data |
| memory-stability-37 | Storage and the RAM saver: it "Needs gigabytes of free storage and writes to storage at each area load"; on a full disk the pool stays in anonymous memory (blocks are reserved first because a write into a hole would be a SIGBUS). | "gigabytes" (no number given) | read-in-source-or-docs | B-WIKI-PERF, B-MEM | 2026-11-22 | n/a |
| memory-stability-38 | Storage-caused hitching: no measurement was found for a nearly full UFS 4.0 drive, for Samsung's file-based encryption, or for GTA V streaming on Android. A FAST '26 paper reports F2FS fragmentation on 10,000 phones "even at low utilization" (search summary only; PDF timed out). | Not found | unverified-lead | FAST | 2026 | n/a |
| memory-stability-39 | Reboot or closing background apps: no controlled frame-time test was found. The only measured data point says closing all other apps did not prevent the kill on 12 GB (Android itself used about 2.5 GB). | Not found; 1 negative data point | measured-other-device | DD-2471 | 2026-11-11 | As 25 |
| memory-stability-40 | A 30 fps cap gave the steadiest long session in GTA V: over 15-minute city routes, capped at 30 it held 29.5 fps with 2.8 frames over 50 ms per 1,000; uncapped 37.4 fps with 5.3; a 40 cap was worse than both (32.2 fps, 23.7). | 29.5 fps, 2.8/1000 at the 30 cap | measured-other-device | GN-2173 | about 2026-10-17 | As 27 |
| memory-stability-41 | The 65,530-map limit also bites under Wine/DXVK: on Mali every GPU allocation is its own mapping; two wrapper fixes kept GTA V under 15,000 mappings. Nothing equivalent was found for Adreno with Turnip. | < 15,000 mappings after fixes | measured-other-device | GN-2173 | about 2026-10-17 | As 27 (Mali kbase) |
| memory-stability-42 | A Samsung phone on Android 17 ran Ocarina at 22.3-26.2 fps holding 2,364 MiB of images with 665 MiB MemAvailable and no kill for about a minute; the older cache policy fell from 30.0 fps to 1.4 and then 0.8 fps in the same scene by re-uploading textures. | 665 MiB MemAvailable, no kill; 0.8-1.4 fps with cache thrash | measured-other-device | B-MEM | undated entry (after v0.3.24) | Galaxy S24+ (Exynos 2400), Android 17, RADV, 30 fps cap |

## Verbatim quotes (25 words or fewer)

- A-ML: "Android 17 and higher includes the Memory Limiter, a system service that monitors and limits the memory usage of application processes using Linux cgroup v2."
- A-ML: "A hard memory ceiling applied to the package UID cgroup at 100% of the platform memory limit."
- A-BC: "These commands have no effect on a device which does not impose memory limits."
- A-BC: "the exit reason will be `REASON_OTHER` and the description will contain the string `\"MemoryLimiter:AnonSwap\"`"
- GIZ: "Samsung has not confirmed when it will use Google's new memory limits across all Galaxy devices."
- B-REL (v0.3.54): "This release is the last one signed with the current key and has no other changes."
- B-REL (v0.3.50): "Ocarina of Time can still run out of memory on some phones"
- B-700: "Ocarina of Time on a 12 GB phone (AYN Odin 2) is ended by lmkd 1.5-2 minutes after reaching Lon Lon Ranch"
- B-700: "this removes the arrival spike, not the baseline"
- B-MEM: "the session without it was at 56,846 after 144,000 frames and 60,898 after 220,000, then crashed"
- B-MEM: "so every `of 65530` in the logs so far is the fallback, not a value read"
- B-MEM: "it saves little visible RAM because driver image memory and guest heap dominate"
- B-WIKI-PERF (RAM saver): "Keeps texture data in a file instead of compressed RAM. Needs gigabytes of free storage and writes to storage at each area load."
- B-WIKI-PERF (RAM saver: Strong): "For a game that is still ended by Android on a phone with 12 GB."
- GN-2173: "Without a working `dxgi.maxDeviceMemory`, GPU memory grows to 5.4 GB and the game dies after about 8 minutes."
- GN-2173: "The container setting does not reach DXVK today; the env line above does."
- GN-2173: "Budget 512 or 2048 (vs 1024): both run into the memory wall again."
- TB-PERF: "Nine `SocialClubHelper.exe` processes hold about 5 GB"
- TB-README: "Runs of one configuration differ by up to 10 % (Android's memory and scheduler state), so one run is a hint, not a number."
- DD-2471: "At that point MemAvailable was still about 3.8 GB and swap about 80% free."
- DXVK: "This is not a hard cap and applications can choose to ignore it."
- A-LMKD (`ro.lmk.swap_free_low_percentage`): "`lmkd` uses this value as a threshold for when to consider the system as swap space starved."
- A-FFU: `PERSISTENT_FLAGS.add(SETTINGS_ENABLE_MONITOR_PHANTOM_PROCS);`
- VPH: "This guide uses a Samsung SM-S942N with One UI 9.0 (Android 17)"
- SAM-DEV: "Deep sleeping applications only become active when the user opens them, and become inactive when they go into the background."
- SAMMOBILE: "Minimize a power-hungry app, such as a mobile game, for a moment, and it will cease working in the background."

## Measurement tables

### A. Ocarina on a 12 GB phone, low-memory kills (Banana Native PR #700, 27 Nov 2026)

AYN Odin 2, Adreno 740, 11 GiB MemTotal, Android 13, Turnip. RAM saver Strong, 30 fps cap, draw distance 40, foliage distance 50, `DM_VK_IMG_RESERVE_MB=1536`. Same route from the same save.

| | Killed runs (6) | Full switch set (2) |
|---|---|---|
| Outcome | Killed by lmkd at Lon Lon Ranch, 15.5-20.5 min | Passed; quit by the player at 21 and 15.5 min |
| Images made / evicted in the 10 s of the arrival | 0.9-2.6 GiB / 26-800 MiB | 1.5-1.7 GiB / 0.6-1.3 GiB |
| Images 10 s after the arrival | 1.2-1.4 GiB | 0.7 GiB |
| Lowest MemAvailable | (killed; 0.7-1.0 GiB at the arrival) | 595 and 851 MiB |
| MemAvailable at an earlier scene (Zelda) | 1.08-1.49 GiB | 1.56-1.63 GiB |
| Median fps after the first minute | 20.7-26.0 | 21.8-23.6 |
| Total PSS peak | 7.8-8.2 GB | 7.8-8.2 GB |

### B. Memory maps against the 65,530 limit

| Device and driver | Condition | Maps | Outcome | Grade |
|---|---|---|---|---|
| AYN Odin 3, Adreno 830, Qualcomm driver | 3-min walk, prewarm off, no arena | 36,825 | 19.0 fps | measured-same-soc |
| Same | Same, with `DM_VK_HOSTMEM_ARENA` | 30,069 | 19.1 fps | measured-same-soc |
| Same | Long session, no arena | 56,846 at 144,000 frames; 60,898 at 220,000 | Crash at about 66,071-66,084 | measured-same-soc |
| Same | Long session, with arena | 45,498 at 185,000 frames | No map crash (ended by lmkd while in the background) | measured-same-soc |
| Same | Prewarm on, 7,563 keys from earlier runs | 52,284 two minutes after loading | n/a | measured-same-soc |
| Galaxy S25 (SM-S931W), Android 17, Adreno 830, Qualcomm driver | Banana 0.3.25 | 54,975, then 57,807 | SIGABRT, std::bad_alloc | measured-same-soc |
| Xiaomi Poco F9 Ultra, Adreno 840, 16 GB | v0.3.53-preview, RAM saver Strong | 11,191 -> 18,567 -> 37,944 -> 39,128 | 30 -> 9-10 fps, out-of-memory stop after 1-2 min | measured-other-device |

### C. Android 17 Memory Limiter platform limits (AOSP documentation)

| Target RAM | MemTotal range, MiB | memory.max, app visible | memory.high (90 %) | memory.max, not visible | Swap per process |
|---|---|---|---|---|---|
| 16 GB | 14,336 to under 18,432 | 10,240 MiB | 9,216 MiB | 5,120 MiB | 5,120 MiB |
| 12 GB | 9,216 to under 14,336 | 8,192 MiB | 7,373 MiB | 4,096 MiB | 4,096 MiB |
| 8 GB | 6,800 to under 9,216 | 5,120 MiB | 4,608 MiB | 3,072 MiB | 3,072 MiB |

A 12 GB Galaxy S25 reports 11,114 MiB MemTotal (Banana issue #396, cited in B-MEM), so the 12 GB Fold 7 should fall in the 12 GB tier and the 16 GB Fold 7 (about 15,000 MiB) in the 16 GB tier. Read `MemTotal` on the phone to confirm.

### D. GTA V memory in a Wine container

| Source | Device | What was measured | Value |
|---|---|---|---|
| TB-PERF | AYN Thor 16 GB, GameNative 1.3.0, Legacy (Epic), Low, 720p | Social Club helpers (nine processes) | about 5 GB |
| TB-PERF | Same | Free memory at 720p / 1080p | 4 GB / 3.3 GB (GPU at 2.5 GB) |
| TB-PERF | Same | Full HD sessions killed | 1 of 2, about 90 s in |
| DD-2471 | AYN Thor 12 GB, DroidDeck, Legacy (Steam) | Launcher sign-in burst | 0.5 -> 5.4 GB in 30 s; 7 of 7 attempts killed |
| GN-2173 | Xiaomi 17T Pro (Mali), GameNative 1.3.0, Legacy (Steam) | GPU memory without / with a 1,024 MB budget | 5.4 GB (dies at ~8 min) / about 2.5 GB (2 x 45 min) |

## Levers

| Lever | How to apply it on a Fold 7 | Expected effect on a 30 fps floor | Grade | Risk |
|---|---|---|---|---|
| Find out whether the Memory Limiter is active | `adb shell am memory-limiter status`; `adb shell am memory-limiter status version` prints 2 when enabled, 0 when disabled | None by itself; tells whether 8,192 / 10,240 MiB is a hard ceiling for each app | read-in-source-or-docs | None (read-only) |
| Lift the limiter for a test run | `adb shell am memory-limiter ignore <uid>` for the runner's UID; `ignore none` restores | If the limiter is active and the app is near `memory.high`, removes reclaim throttling and the kill at `memory.max` | read-in-source-or-docs (command); inferred (effect) | Documented for testing only; persistence across reboot not documented; pressure then lands on the whole system |
| Banana Native on 12 GB: use a build with the 12 GB caps | Settings > Updates > Update channel > Preview (v0.3.55-preview), or wait for the new team's first release | Lower memory caps for Ocarina on 12 GB; effect not measured by the project | read-in-source-or-docs | "A preview may break a game"; the new team's app is a one-time reinstall |
| RAM saver: Strong | Game page > Performance > Advanced > RAM saver: Strong | Caps the texture cache at a sixth of RAM. Not sufficient alone: still killed in 6 of 7 runs on a 12 GB Odin 2 | measured-other-device | Softer close-up textures; more first-use stutter; storage writes at each area load |
| Texture-cache give-back switches | Game page > Advanced > Extra environment, one `KEY=VALUE` per line: the seven switches of claim 05. Needs a build that has them | 2 of 2 runs survived the heavy area arrival; median fps unchanged (21.8-23.6) | measured-other-device | Not in a release yet; two runs on Turnip only; an evicted GPU-written image comes back empty if reused |
| Pin a larger reserve today | Extra environment: `DM_VK_IMG_RESERVE_MB=1536` (and `DM_VK_PCACHE=0` per issue #443's title) | Keeps more RAM free for the system on an 11-12 GB phone | community-report | A reserve that is too large starves the cache (0.1-0.4 fps case on a 15 GiB phone); 12 GB only |
| Keep the map count down on Qualcomm's driver | Watch `memory maps: N of 65530` in the log; if it passes about 50 % early, add `DM_VK_PREWARM=0`; later, a build with `DM_VK_HOSTMEM_ARENA` | Moves the map crash from minutes to roughly 2 hours of play; with the arena the count stayed under 70 % after 185,000 frames | measured-same-soc | Prewarm off means pipelines compile when first drawn: stutter in new scenes |
| Do not add memory | Leave Max resolution, Texture pool x2 and frame generation off; Performance resolution preset | Avoids extra image memory | read-in-source-or-docs | None |
| Start with headroom and stay in the game | Close other apps, read `MemAvailable` before launch, do not switch apps mid-session | Fewer major faults and less reclaim while playing; avoids the halved not-visible limit | inferred | Did not prevent the kill in the one measured 12 GB case |
| Disable child process restrictions (GameNative) | Settings > Developer options > Disable child process restrictions; check `adb shell getprop persist.sys.fflag.override.settings_enable_monitor_phantom_procs` | Stops Wine's child processes being trimmed at 32 phantom processes device-wide | read-in-source-or-docs | Developer option; the property name is built from AOSP source and the value to expect when the switch is on (`false`) is my inference; neither checked on Samsung |
| GTA V: pass a DXVK budget as an environment variable | Container environment variables: `DXVK_CONFIG=dxgi.maxDeviceMemory=2048;dxgi.maxSharedMemory=2048`; drop to 1024 if GPU memory keeps growing | Stops GPU memory creeping until the session dies (8 minutes without it on a Mali phone) | measured-other-device | The working number was 1,024 on Mali. The Adreno 740 run instead set the graphics driver's `maxDeviceMemory=2048` (as written in its notes); the right number for Adreno 830 is unmeasured. A low budget means more texture pop-in |
| GTA V: 1280x720, textures Normal, 30 cap | Game `settings.xml` / in-game graphics; container Screen Size | About 0.7 GB more free memory than 1080p; steadiest frame times at the 30 cap | measured-other-device | None |
| GTA V on 12 GB: get past the launcher | GameNative v1.4.1's Rockstar offline launch, or the Epic copy with the stand-in launcher that renders Social Club in software | Unknown; the helpers' 5-5.8 GB burst is what killed 12 GB sessions | unverified-lead (mitigation) | May still be killed at sign-in on the 12 GB model |
| RAM Plus | Leave at default; A/B only if kills appear | Unknown: no measurement on One UI 9 | community-report | n/a |
| Classify every kill | `adb shell dumpsys activity exit-info <package>` and `adb logcat` for `lowmemorykiller` | Tells lmkd (`LOW_MEMORY`) from the limiter (`MemoryLimiter:AnonSwap`) from a map crash (`std::bad_alloc`, `memory maps: 66xxx of 65530`) | read-in-source-or-docs | None |

## Checklists

### 12 GB Fold 7 (256 GB and 512 GB models)

| # | Item | Grade |
|---|---|---|
| 1 | Read `MemTotal`, then run `adb shell am memory-limiter status`. If limits are on, the ceiling is 8,192 MiB per app (throttling from 7,373 MiB). Record it before any benchmark. | read-in-source-or-docs |
| 2 | Expect Ocarina to be ended by Android in long outdoor sessions until a build with the texture-cache give-back switches ships: 6 of 7 runs were killed at 15-21 minutes on a 12 GB phone with every released lever on. | measured-other-device |
| 3 | Banana Native: Preview channel for the 12 GB caps; RAM saver: Strong; 30 fps cap; Performance preset; Max resolution, Texture pool x2 and frame generation off. | read-in-source-or-docs |
| 4 | Add `DM_VK_IMG_RESERVE_MB=1536` under Extra environment (it was a condition of every PR #700 run, killed and surviving, so its own effect is not isolated); when the new build is out, add the claim 05 set. | community-report; measured-other-device |
| 5 | Watch the log's `memory maps:` line. Above about 50 % in the first minutes, set `DM_VK_PREWARM=0`. | measured-same-soc |
| 6 | Keep "gigabytes" of storage free: the RAM saver writes texture data to storage at each area load. | read-in-source-or-docs |
| 7 | GameNative: turn on Disable child process restrictions. | read-in-source-or-docs |
| 8 | GTA V Legacy: expect the Rockstar launcher sign-in to be the failure point (5-5.8 GB of helper processes). Closing other apps did not help on a 12 GB handheld. | measured-other-device |
| 9 | GTA V Legacy: 1280x720, textures Normal, 30 cap, `DXVK_CONFIG` budget as an environment variable. | measured-other-device |
| 10 | GTA V Enhanced: do not plan on it. Its stated minimum is 8 GB of RAM before Wine, FEX and the launcher. | unverified-lead; inferred |
| 11 | Stay in the game for the whole session; a minimized heavy app is halted and its limit halves to 4,096 MiB. | community-report; inferred |
| 12 | After any exit, read `dumpsys activity exit-info` to see which of the three mechanisms ended it. | read-in-source-or-docs |

### 16 GB Fold 7 (1 TB model)

| # | Item | Grade |
|---|---|---|
| 1 | Read `MemTotal`, then run `adb shell am memory-limiter status`. If limits are on, the ceiling is 10,240 MiB per app (throttling from 9,216 MiB). | read-in-source-or-docs |
| 2 | Do not assume headroom: 16 GB phones show about 2 GiB "available" in normal use, and one 16 GB phone collapsed from 30 to 9-10 fps within minutes. Close other apps and read `MemAvailable` before launch. | measured-other-device |
| 3 | Banana Native's low-RAM profile keys do not apply above 12 GiB MemTotal. Whether the 16 GB model needs RAM saver is unmeasured: decide from the log (`[mem] rss:` and MemAvailable lines). The 16 GB phone that collapsed already had Strong on. | read-in-source-or-docs; inferred |
| 4 | Do not pin a large texture-cache reserve: a permanent one-eighth reserve produced 0.1-0.4 fps on a 15 GiB phone. | measured-other-device |
| 5 | The map limit is the long-session risk here too (same 65,530 on Samsung's Android 17). Same `memory maps:` watch and `DM_VK_PREWARM=0` fallback as on 12 GB. | measured-same-soc |
| 6 | Max resolution, Texture pool x2 and frame generation off; 30 fps cap. | read-in-source-or-docs |
| 7 | GameNative: turn on Disable child process restrictions. | read-in-source-or-docs |
| 8 | GTA V Legacy at 1280x720 left 4 GB free on a 16 GB handheld; at 1920x1080 it left 3.3 GB and one of two sessions was killed. Stay at 720p. | measured-other-device |
| 9 | GTA V Legacy: `DXVK_CONFIG` budget as an environment variable; 30 cap. | measured-other-device |
| 10 | GTA V Enhanced: marginal at best; game minimum 8 GB plus about 5 GB of launcher helpers against a possible 10,240 MiB ceiling. | unverified-lead; inferred |
| 11 | Stay in the game for the whole session. | community-report; inferred |
| 12 | After any exit, read `dumpsys activity exit-info`. | read-in-source-or-docs |

## Contradictions with the earlier reports

1. **Report 11, D16c and build item 7** say the owner of the memory-map blocks is unproven and upstream has "no fix at the cause yet". Upstream has since measured the owner on an Adreno 830 (the Qualcomm driver's pipelines) and added `DM_VK_HOSTMEM_ARENA`, default on for that driver on the development branch. Report 07 section 3.3's "Memory-map fix (new design)" is no longer something to build.
2. **Report 07 section 3.3** sets a 12 GB profile (RAM saver Strong and others) with the target "no kill in a 30-minute session", marked as an estimate. Measured since: with RAM saver Strong, a 30 fps cap, draw distance 40 and a 1,536 MiB reserve, 6 of 7 runs were killed at 15-21 minutes on a 12 GB phone. Strong is necessary, not sufficient.
3. **Report 07 section 3.3** estimates file-backed texture pools at 1 to 1.5 GB saved. Upstream's own note says the texture kind "saves little visible RAM" on 12 GB devices because driver image memory and guest heap dominate.
4. **The digest's 16 GB collapse** ("0.1-0.5 fps while 5.9 GiB sat in swap"): upstream attributes its 0.1-0.4 fps case on a 15 GiB phone to the texture cache being starved by a permanent reserve while MemAvailable was low by design, that is, texture re-upload thrash rather than swap-in time. The 5.9 GiB swap figure was not found again in this session.
5. **The digest's "Ocarina uses 9-10 GB"**: on a 12 GB phone with Strong the process's total PSS peaked at 7.8-8.2 GB. The two numbers measure different things (system memory in use versus one process's PSS), so this refines rather than overturns.
6. **Reports 08 and 11 on Android 17** cover BTI and onTrimMemory but not the Memory Limiter. Its 12 GB-tier ceiling (8,192 MiB) is in the range of both workloads.
7. **Report 11, D28b** says Samsung "may name it differently". On One UI 9.0 the switch carries the AOSP name, and AOSP stores it persistently.
8. **Report 02's mitigation for the GTA V kill** ("close background apps") is not supported by the one measured 12 GB case, where closing all other apps did not help.

## Dead ends

- A directly read `vm.max_map_count` for an S25 or Fold 7 on Android 17: not found. Only crash-point evidence exists, and the app cannot read the sysctl. Nothing found on Android 17 raising the default.
- Whether One UI 9 enforces the Memory Limiter on any Galaxy: not found. The Android Developers Blog post of August 2026 timed out twice; a press article (22 Aug 2026) says Samsung had not confirmed.
- Whether Adreno (kgsl) GPU memory is charged to the app's memory cgroup: not found.
- RAM Plus on One UI 9 with frame-time or kill measurements: none. Only subjective tests.
- Samsung's lmkd property values on One UI 9: none.
- A nearly full UFS 4.0 drive, f2fs fragmentation, or file-based encryption causing in-game hitching, with numbers: none. The FAST '26 PDF timed out.
- Reboot versus no reboot, or closing background apps, with frame-time data on Android: none (web results were generic PC advice).
- GTA V Enhanced memory use in GameNative: none. GameNative's tracker returned 5 results for lmkd / low memory, none about GTA V.
- FEX code-cache memory footprint: no number (one report only says the code cache was about 8 fps slower on a Dimensity phone).
- Rockstar's requirements page and both Steam store pages could not be opened (timeout; age gate; the Steam API returned empty data).
- The newest comments on Banana issue #338 (updated 1 Dec 2026, labelled needs-retest) and the comment bodies of #438: the pages return the log digests, not the comments.
- Swap2-Native, Anka Native, DroidPlay, Hokkaido and OoT Native were not re-read in this session; the Banana Native family findings come from Banana's own repository.
- One research server (OpenRes3) failed to connect, and the search service returned "Too Many Requests" several times; affected lookups were retried or are listed above.

## Open questions

1. Does One UI 9 on the SM-F966U1 enforce the Memory Limiter, and with which numbers? (`am memory-limiter status`.)
2. Does GPU driver memory (about 2.3 GB for Ocarina) count against the app's cgroup limit?
3. Does `am memory-limiter ignore` survive a reboot, and does Samsung's build accept it from adb shell?
4. Do the PR #700 switches work on Qualcomm's driver (tested on Turnip only), and will the new team enable them by default for Ocarina?
5. When does the first release by the new team ship, and does it include the arena and the 12 GB caps on the stable channel?
6. Who owns the 9,000-11,000 small `/kgsl-3d0` maps that remain after the arena?
7. What is MemTotal on each Fold 7 variant, and does the 12 GB model fall under Banana's 12 GiB low-RAM class (expected: yes, about 11 GiB)?
8. Does GameNative v1.4.1's "Rockstar: launch without internet" avoid the Social Club CEF burst? Does the container's DXVK setting reach DXVK in v1.4.1, or is the environment variable still required?
9. What DXVK budget suits GTA V on Adreno 830 with Turnip and with Qualcomm's driver?
10. Can adb shell read `/proc/sys/vm/max_map_count` and `/proc/pressure/memory` on One UI 9?
11. Does RAM Plus at 0 versus default change kills or frame times for either workload on this phone?

## Sources

| Key | Page | Date |
|---|---|---|
| B-REL | Banana Native releases: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases (the project's own home; https://git.eden-emu.dev/moceure/BananaNative redirects here) | v0.3.54 and v0.3.55-preview 2026-11-28; v0.3.52-preview 2026-11-23; v0.3.50 2026-11-21 |
| B-MEM | Banana Native `docs/reference/memory.md`, branch `android`: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/memory.md | Read 2026-12-02; newest dated entry 2026-11-27 to 2026-12-01 |
| B-GAME | Banana Native Ocarina game notes: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/dm/games/0400486024DEC000/README.md | Read 2026-12-02 |
| B-700 | Banana Native PR #700 (texture cache gives back under low memory): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/700 | 2026-11-27 |
| B-438 | Banana Native issue #438: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/438 | Opened 2026-11-18; updated 2026-11-30 |
| B-698 | Banana Native issue #698: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/698 | 2026-11-27 |
| B-338 | Banana Native issue #338: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/338 | Opened 2026-11-15; updated 2026-12-01 |
| B-ISSUES | Banana Native issue list and search: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues?state=open&sort=newest&type=all | Read 2026-12-02 (#792 opened that day) |
| B-WIKI-PERF | Banana Native wiki, Settings: Performance: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Settings-Performance | Edited 2026-11-22 |
| B-WIKI-OOT | Banana Native wiki, Ocarina of Time: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Game-Zelda-Ocarina-of-Time | Read 2026-12-02 |
| B-WIKI-UPD | Banana Native wiki, Updates: https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Updates | Edited 2026-11-28 |
| A-ML | AOSP, Memory Limiter: https://source.android.com/docs/core/perf/memory-limiter | Undated; read 2026-12-02 |
| A-BC | Android Developers, Android 17 behavior changes (all apps): https://developer.android.com/about/versions/17/behavior-changes-all | Undated; read 2026-12-02 |
| A-LMKD | AOSP, Low memory killer daemon: https://source.android.com/docs/core/perf/lmkd | Undated; read 2026-12-02 |
| A-FFU | AOSP source, FeatureFlagUtils.java (main): https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/java/android/util/FeatureFlagUtils.java | Read 2026-12-02 |
| GIZ | Gizchina, "Samsung Galaxy Phones Could Get Smarter RAM Management With Android 17": https://www.gizchina.com/samsung/samsung-galaxy-phones-could-get-smarter-ram-management-with-android-17 | 2026-08-22 |
| VPH | VPhoneOS help, Samsung: disable child process restrictions: https://vphoneos.com/help/android/child-process-limit-samsung/ | Modified 2026-11-16 |
| GUI | guibai.dev, Samsung One UI leaked `top` processes (translation of a juejin.cn post): https://guibai.dev/a/7675626442046832694/ | 2026-08-19 |
| DD-T | DroidDeck tutorial, disable child process restrictions (background only): https://droiddeck.cc/en/tutorials/disable-child-process-restrictions | Undated |
| DD-2471 | DroidDeck issue #2471: https://github.com/Droid-Deck/DroidDeck/issues/2471 | 2026-11-11 |
| GN-2173 | GameNative discussion #2173: https://github.com/utkarshdalal/GameNative/discussions/2173 | About 2026-10-17 |
| GN-2170 | GameNative PR #2170 (open): https://github.com/utkarshdalal/GameNative/pull/2170 | Opened 2026-10-17 |
| GN-2491 | GameNative PR #2491: https://github.com/utkarshdalal/GameNative/pull/2491 | Merged 2026-11-23 |
| GN-2296 | GameNative PR #2296: https://github.com/utkarshdalal/GameNative/pull/2296 | Merged 2026-11-01 |
| GN-REL | GameNative v1.4.1 release notes: https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.1 | 2026-11-25 |
| TB-README | tarikbc/gtav-android README: https://github.com/tarikbc/gtav-android | Read 2026-12-02 (screenshots dated 2026-10-10) |
| TB-PERF | tarikbc/gtav-android PERFORMANCE.md: https://raw.githubusercontent.com/tarikbc/gtav-android/main/docs/how-it-works/PERFORMANCE.md | 2026-10-10 (one run 2026-10-13) |
| DXVK | DXVK `dxvk.conf` (master): https://raw.githubusercontent.com/doitsujin/dxvk/master/dxvk.conf | Read 2026-12-02 |
| SAM-DEV | Samsung Developer, Samsung Application Management: https://developer.samsung.com/mobile/app-management.html | Undated |
| SAMMOBILE | SamMobile, prevent One UI from halting background apps and games: https://www.sammobile.com/news/prevent-one-ui-from-halting-background-apps-and-games/ | 2026-09-14 |
| AP | Android Police, "I tested Samsung's most controversial setting to see if it helped": https://www.androidpolice.com/i-tested-samsungs-most-controversial-settings-to-see-if-it-helped/ | 2026-08-06 |
| RS | Rockstar support, GTA V PC system requirements (not opened; search summary only): https://support.rockstargames.com/articles/lMQXeP2Z1mN3g9oZiBZFR/grand-theft-auto-v-pc-system-requirements | Last updated 2025-12-10 per the summary |
| FAST | USENIX FAST '26, "Unleashing Zoned UFS" (not opened; search summary only): https://www.usenix.org/conference/fast26/presentation/kim-jungae | 2026 |
