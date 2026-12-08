# FPS research 06: Memory and platform stability: what ends a 30-minute session before heat does

> *Corrected 3 Dec 2026:* 2 statements below were overturned by later work; each is marked where it stands.

> Research compiled on 2 December 2026 for the Samsung Galaxy Z Fold 7, US unlocked model SM-F966U1 (Snapdragon 8 Elite for Galaxy, Adreno 830, 12 GB or 16 GB of RAM, no root, bare phone; the owner's phone is the 16 GB model and runs Android 16 by its own logs, not One UI 9 / Android 17). It covers what ends or wrecks a 20-30 minute session of the Switch 2 *Ocarina of Time* in Banana Native or of GTA V in GameNative for reasons other than heat: memory kills, page faults, the memory-map limit, Android 17's memory limiter, process limits, firmware and sideloading rules. Ocarina's memory has been logged on the owner's phone, in sessions that all started hot ([report 12](../12-fold7-heat-fix/README.md)); GTA V's has not. Labels: [F7] measured or read on the owner's Galaxy Z Fold 7 (SM-F966U1) and nothing else · [F7-other] measured or read on another Galaxy Z Fold 7 (a reviewer's unit, another owner's phone, a database or telemetry entry), named in the text · [8E] measured on another Snapdragon 8 Elite / Adreno 830 device, not a Fold 7 · [other] measured on other hardware · [doc] source, release notes, wiki or official documentation · [vendor] vendor statement · [report] user report · [inferred] reasoning from sourced facts · [lead] unverified.

> **Update, 3 December 2026.** The memory-map statements of §3.4, §3.5 and the open questions were corrected from [research/memory-maps](../memory-maps/README.md). The 2.6 blocks a pipeline are the Odin 3's; on the owner's phone the guest memory is the larger part. The logs count lines, and at least 631 of them are not maps. adb is most likely refused the limit, which the new f7-maplimit probe measures. The rows are in STATE.md's *Stale statements fixed on 3 December 2026*.

## Bottom line

- **Memory most likely ended Ocarina sessions on the owner's phone.** The 16 GB SM-F966U1 (MemTotal 15,103 MiB, Android 16) began two logged sessions of 1 December with 6.2 and 8.5 GB already in compressed swap. Android closed one session at the first save load, its log ending with no crash or GPU-hang line, and another was killed after 19 minutes while it was in the background [F7]; both most likely for memory [inferred; corrected 7 Dec 2026, chain D5.12]. Restart the phone before a session and start with 8 GB or more available ([report 12](../12-fold7-heat-fix/02-start-cool-checklist.md)). GTA V's memory is unmeasured on a Fold 7.
- **Memory ends sessions on the same timescale as heat.** Ocarina was killed 15.5-20.5 minutes in, in 6 of 7 runs on a 12 GB handheld, and another 16 GB phone fell from 30 to 9-10 fps after 1-2 minutes and then stopped [other]. Low memory shows first as stutter [8E].
- **Android 17's memory limiter does not apply to the owner's phone yet.** It comes only with One UI 9 (Android 17), which this phone has not installed [F7]; updates are one-way [doc]. After such an update, run `adb shell am memory-limiter status` first: on One UI 9's Android base the limiter works per process and exists only if Samsung ships a configuration file; the 8,192 and 10,240 MiB per-app limits belong to a later base [doc].
- **Ocarina: the released settings do not prevent the 12 GB kill, and 16 GB is not immune** [other], [F7]. The texture-cache fix (PR #700) is merged, unreleased, tested twice on another driver [other], and not in the F7 build the owner runs [doc].
- **The memory-map crash has a measured cause and a fix the F7 build carries.** With prewarm off it took about 220,000 frames on an AYN Odin 3 [8E], about two hours at 30 fps [inferred]. On the owner's phone the official app, without the fix, reached 40,705 lines of its map count (62%) in a 19-minute session [F7]. Watch `memory maps: N of 65530` in the log, or run `python3 kit/f7.py maps log` on it: N counts lines, and at least 631 of them are not maps ([memory-maps](../memory-maps/README.md)).
- **GTA V: resolution and textures are memory settings.** Keep 1280x720, **Texture Quality** Normal and **Population Variety** low. GameNative's DXVK budget setting does not reach DXVK [doc]. The launcher's helper processes (about 5-5.8 GB) are the 12 GB risk [other].
- **Keep "Disable child process restrictions" and Developer options on, and stay in the game** [doc].
- **Firmware: hold any update until a cool-start baseline exists.** The phone runs Android 16 with Qualcomm's driver 512.800.39 (`0x80320027`) [F7], One UI 8.0 (F966U1UES5AYJ3, read by `f7 doctor` on 2 Dec) [F7]. An update is one-way, brings a new GPU driver that empties Banana Native's pipeline cache, and on One UI 9 adds the memory limiter (report 12). The custom-driver crash that GameNative PR #2520 fixes needs an even later Android base, and Banana Native's system-driver path never loads that code [doc].

## 1. Why memory belongs in a frame-rate study

A 30 fps floor fails for three memory reasons that no thermal log shows: a kill (by the low-memory killer lmkd, by Android 17's limiter, or by a crash at the memory-map limit), page faults on pages that Android has dropped or compressed, and a squeezed texture cache that uploads the same textures again and again.

| Case | Device, build, date | What happened | Evidence |
|---|---|---|---|
| Close and kill on the owner's phone | Galaxy Z Fold 7 SM-F966U1 (16 GB, Android 16), Banana Native v0.3.54 and the F7 build, 1 Dec 2026 | Closed by Android at the first save load from an empty pipeline cache, most likely for memory [inferred; corrected 7 Dec 2026: the log stops with no crash or GPU-hang line, chain D5.12]; a 19-minute session killed while in the background, most likely for memory (section 3) | [F7] |
| Kill | AYN Odin 2 (Adreno 740, 12 GB), Banana Native test builds, 27 Nov 2026 | Killed 15.5-20.5 minutes in, in 6 of 7 runs (section 3.1) | [other] |
| Collapse on 16 GB | Xiaomi Poco F9 Ultra (Adreno 840, 16 GB), v0.3.53-preview, 26 Nov 2026 | 30 fps, then 9-10 fps after 1-2 minutes and an out-of-memory stop; MemAvailable 6,492 to 1,526 MiB | [other]; fps as the user reported it |
| Page faults | Galaxy S25 (Adreno 830), Turnip, game start (undated) | Free memory under 1 GB during driver compiles; up to 2,500 major faults a frame; frame-time p95 30-38 ms, against 17.7-19.4 ms after the fix | [8E] |
| Paging | POCO F7 Ultra (Snapdragon 8 Elite), Swap2-Native, 7-minute runs, 8 Nov 2026 | 3 of 9 launches killed for low memory and 2 more paged for most of the scene; frames of 0.6-1.7 s; one setting gave 30.7 fps in one run and 13.8 in another | [8E] |
| Cache thrash | Galaxy S24+ (Exynos 2400, Android 17), 30 cap (undated) | An older cache policy fell from 30.0 to 1.4 and 0.8 fps; the current one held 22.3-26.2 fps with 665 MiB MemAvailable | [other] |

The same mechanisms hit other titles: on an 8 GB handheld another Banana Native game failed 7 of 10 save loads until `DM_VK_PLACE_PART_MB=256` gave 13 of 13 (27 Nov 2026) [other]. Compressed swap is no rescue: Ocarina's CPU-read texture pools keep 0.6-0.7 of each byte when compressed [doc]. The owner's phone has about 20 GB of compressed swap (zram) configured [F7]; whether that is Samsung's RAM Plus, which earlier reports called storage swap ([06](../06-switch-2-games-natively-alongside-windows-stack.md)) and compressed RAM ([07](../07-closing-open-challenges-banana-anka.md)), `adb shell cat /proc/swaps` settles. Report 12 leaves RAM Plus at its default and restarts the phone before a session; the F7 build's notes suggest considering RAM Plus off before the first save load ([banana/README.md](../../banana/README.md)). Neither is measured.

## 2. Android 17's per-app memory limit (only after an update)

The owner's phone runs Android 16 [F7], so nothing in this section applies to it today. It applies once the phone is updated to One UI 9 (Android 17), which cannot be undone (section 6.1).

Android 17 has a Memory Limiter that caps app memory through cgroups. A limited app exits with `REASON_OTHER` and `MemoryLimiter:AnonSwap` in the description [doc]. Google introduced it "starting with Pixel devices" and expects more manufacturers "over the coming year" (19 Aug 2026) [vendor]. Two designs exist, and the build ID decides which one a phone has [doc].

| | One UI 9 on the Fold 7: `CP2A.260605.016` (android-17.0.0_r1) | Later line: `CP4A.261205.010` (android-17.0.0_r2, QPR2) and AOSP's current documentation |
|---|---|---|
| Active when | The vendor ships `/vendor/etc/memory-limiter-config.xml`. Without it the limiter is disabled | Platform defaults ship in `/system/etc/`. Production builds must not ship switches that disable them |
| Scope | Each process | All of an app's processes together |
| Numbers for a visible process | From the vendor's file. Documented example: MemTotal of 14,336 MiB or more, 8,192 MiB of memory plus 4,096 MiB of swap; 10,240 MiB or more, 6,144 plus 3,072 MiB | 16 GB tier (MemTotal 14,336 to under 18,432 MiB): 10,240 MiB. 12 GB tier (9,216 to under 14,336 MiB): 8,192 MiB. Throttling from 90% (9,216 and 7,373 MiB). Half as much when not visible |
| Effect | Killed 30 s after anonymous memory plus swap exceed the sum of both limits | Past 90%: throttling and compressed swap ("noticeable UI jank"). At the cap: termination |

Both columns are [doc]: AOSP's source at the two tags and its documentation, read on 2 Dec 2026.

A 12 GB Fold 7 reports 11,102 MB [F7-other: FauxVkDB, an SM-F966U]: the 6,144 MiB row of the r1 example, and the 12 GB tier of the later line. The owner's 16 GB phone reports a MemTotal of 15,103 MiB [F7]: the 8,192 MiB row of the r1 example, and the 16 GB tier of the later line.

Where the games sit is [inferred] and rough: PSS is not the limiter's measure, and whether GPU driver memory counts is not documented.

- **Ocarina:** the game process peaked at 7.8-8.2 GB PSS on a 12 GB Odin 2 [other]. In the r1 example that is above the 12 GB model's 6,144 MiB mark and below its kill sum of 9,216 MiB. In the later design it is above the 12 GB tier's throttle point, at or near its cap, and about 1 GB under the 16 GB tier's throttle point. On the owner's 16 GB phone the game held about 1 GB resident and 4.4-5.0 GB in swap late in two sessions [F7]; their sum is under both designs' 16 GB marks [inferred].
- **GTA V:** no per-process figure exists. Nine launcher helper processes held about 5 GB on a 16 GB AYN Thor [other]. The r1 design judges each process alone; the later design gives the helpers and the game one shared cap.

```
adb shell getprop ro.build.id               # CP2A... (One UI 9) or CP4A...; on Android 16 the limiter does not exist
adb shell am memory-limiter status          # "disabled", or "enabled limits=... killing=..." and four limits
adb shell am memory-limiter ignore <uid>    # exempt one app for a test run
adb shell am memory-limiter ignore none     # restore
```

On the r1 base `ignore` holds one UID at a time in memory [doc], so expect to repeat it after a reboot [inferred]. Google: the commands "have no effect on a device which does not impose memory limits" [doc].

**Not known for One UI 9:** whether Samsung ships the configuration file on the Fold 7 and with which numbers (on 22 Aug 2026 the press reported that Samsung had not confirmed its plans [report]); whether its build accepts `ignore`; and which base One UI 9.5 will use. In both designs a process that is not visible gets a lower limit [doc]: do not leave the game during a session.

## 3. Ocarina on 12 GB and on 16 GB

Banana Native's own home is https://git.eden-emu.dev/Wick3dPhant0m/BananaNative. Copies of the repository exist and are not release channels. The newest release, v0.3.54 (Stable, 28 Nov 2026), is the 22 Nov code; v0.3.55-preview is the preview line [doc]. [Report 03](03-ocarina-of-time-in-banana-native.md) covers frame rates.

The owner runs this repository's F7 build: v0.3.54 plus upstream #629, #776 (the memory-map arena), #661, #697 and the bounded pipeline waits of 24 November, and its own patches, among them fewer compiles at once when memory is short. It installs next to the official app and takes its exported pack. It does not carry #700 or #710, and no log from its build 3 has come yet ([banana/README.md](../../banana/README.md)) [doc].

**On the owner's phone, 1 December 2026 [F7].** Galaxy Z Fold 7 SM-F966U1, 16 GB (MemTotal 15,103 MiB), Android 16, Qualcomm driver `0x80320027`. Every session started hot; the readings are from the runner's own logs ([report 12](../12-fold7-heat-fix/01-log-analysis.md), section 8; [the build 3 notes](../../banana/research/2026-12-02-build3/README.md)).

| Session | At the start | During the session | End |
|---|---|---|---|
| Morning, official v0.3.54, 30 cap, 19 minutes (6 of play) | 8.5 GB of about 20 GB of compressed swap already in use | MemAvailable down to 1,095 MiB; seven trips out of the app; at the end 975 MiB resident and 4,961 MiB of the game in swap | Killed while in the background, most likely for memory; play after the last save lost |
| 22:23, F7 build, 83 s, the first save load from an empty pipeline cache | 6.2 GB in compressed swap, 4.5 GB available | Frames of 7.7 s and then 35.7 s while pipelines were built on the frame path; MemAvailable 1,554 MiB, 2,324 MiB of the game in swap | Closed by Android with no crash or GPU-hang line, most likely for memory [inferred; corrected 7 Dec 2026, chain D5.12] |
| 23:20, F7 build, 81 s | – | MemAvailable down to 1,463 MiB; 193 slow pipeline compiles beside the game | Stopped by the user |
| 23:30, F7 build, 150 s | 4.4 GiB available | MemAvailable down to 909 MiB; swap in use up by 7.6 GiB; at 131 s 1,145 MiB resident and 4,421 MiB of the game in swap | Stopped by the user |

The game added about 6 GB after its first frame, so report 12's routine before a session asks for 8 GB or more available after a restart ([02-start-cool-checklist.md](../12-fold7-heat-fix/02-start-cool-checklist.md), step 3), and `f7 heat check` tests it [doc]. With less than 4,608 MiB available the F7 build compiles one pipeline at a time, which spread the compile work across the 23:30 session [F7]. Memory and heat are linked here: compression and compiles are CPU work on a phone that was already hot [inferred].

### 3.1 The measured kills

Pull request #700 documents one route from one save on an AYN Odin 2 (Adreno 740, 12 GB, 11 GiB MemTotal, Android 13, Turnip), 27 Nov 2026 [other].

| | Killed runs (6) | Full switch set (2) |
|---|---|---|
| Outcome | Killed by lmkd 1.5-2 minutes after reaching Lon Lon Ranch, 15.5-20.5 minutes into the run | Passed the arrival; quit by the player at 21 and 15.5 minutes |
| MemAvailable | 0.7-1.0 GiB at the arrival | Lowest 595 and 851 MiB |
| Median fps after the first minute (30 cap) | 20.7-26.0 | 21.8-23.6 |
| Total PSS peak | 7.8-8.2 GB | 7.8-8.2 GB |

- Every run used draw distance 40, foliage distance 50, **RAM saver: Strong**, a 30 cap and `DM_VK_IMG_RESERVE_MB=1536`.
- The killed runs were a debugging sequence, not six repeats of one configuration. A seventh run passed once, and its author counts it "as luck".
- The driver was Turnip. Qualcomm's system driver, which the Fold 7 should use, was "not checked". Neither passing run reached 26 minutes. The fix "removes the arrival spike, not the baseline".

The owner of a 12 GB Snapdragon 8 Elite POCO reported a low-memory kill after about 19 minutes on Banana Native 0.2.8 (11 Nov 2026) [report].

**16 GB.** The phone that collapsed (section 1) had **RAM saver: Strong** on [other]. The project's own example of a 16 GB phone had 2 GiB of 15 GiB free [other], and its low-RAM profile keys apply only at a MemTotal of 12 GiB or less [doc]. The owner's 16 GB phone was closed once and killed once (above) [F7]. Whether **RAM saver** would help it is unmeasured; two of its sessions began with gigabytes already in swap, so freeing memory before a session comes first [inferred].

### 3.2 Settings in the released app

| Setting as the app shows it | Where | Value to use | Effect | Evidence |
|---|---|---|---|---|
| **RAM saver: Strong** | Game page › Performance › Advanced | 12 GB: on. 16 GB: off at first | Texture cache capped at a sixth of MemTotal (1.8 GiB at 11 GiB); two finest texture levels dropped; needs gigabytes of free storage. On in all seven Odin 2 runs | [doc]; [other] |
| **Soft textures** | Advanced switches, Memory | On after a kill | Large textures lose their finest level. Not measured | [doc] |
| **Max resolution**, **Texture pool x2**, frame generation | Game › Game options; Settings › Display | Off | All add memory | [doc] |
| **Extra environment**: `DM_VK_IMG_RESERVE_MB=1536` | Game page › Performance › Advanced | 12 GB only | Pins the texture-cache reserve. Set in every Odin 2 run, so its own effect is not isolated. A large permanent reserve gave 0.1-0.4 fps on a 15 GiB phone | [other] |
| **Update channel**: Preview | Settings, Updates | Optional, 12 GB only | v0.3.55-preview carries "lower memory caps for Ocarina of Time on 12 GB phones" (PR #524, still open). Effect not measured | [doc] |

The app's own shrink under memory pressure did not save the Odin 2: lmkd acted at 12-20% pressure, before the app's 25% mark [other].

### 3.3 Merged but unreleased

- **PR #700** (merged 30 Nov 2026). The tested set is `DM_VK_IMG_PARK=30`, `DM_VK_IMG_GPU_AVAIL_MB=1536`, `DM_VK_IMG_SUPERSEDE=1`, `DM_VK_IMG_HOLD=1` and `DM_VK_IMG_UPDATE_MS=500`, with `DM_VK_IMG_DEFICIT=1` and `DM_VK_IMG_AGE=1800`. The branch defaults are weaker: `PARK` -1 (up to 32 GPU-written images kept for two frames), the other four new switches and `AGE` off [doc].
- **PR #776** (merged 1 Dec 2026): `DM_VK_HOSTMEM_ARENA`, on by default for Qualcomm's driver [doc].

The repository has no build workflow, so both need a build from source; the F7 build in this repository carries #776 but not #700 [doc]. The next release comes at least two weeks after 28 Nov 2026, under a new signing key, and installs as a new app: back up saves and export the pack first [doc].

### 3.4 The memory-map crash

Linux limits a process to 65,530 memory maps by default [doc], and the owner's phone almost certainly keeps that default [inferred] ([memory-maps/02](../memory-maps/02-the-fold-7-limit.md)). With Qualcomm's driver the driver's host blocks fill them: about 2.6 blocks of 64 KiB or more per pipeline on an Odin 3, and without the arena each block costs about two maps [8E]. The arena serves them from one reserved range [8E]. On the owner's phone with the arena, the arena held 0.63–0.68 blocks per pipeline while prewarm made pipelines and 1.13–1.19 after an area load ([memory-maps/01](../memory-maps/01-why-the-maps-fill.md), section 5), and Banana Native's own guest memory was the larger part: 58 % of the maps at 95 s [F7] ([memory-maps/03](../memory-maps/03-the-fold-7-map-budget.md)).

| Device and build | Condition | Maps (share computed) | Outcome |
|---|---|---|---|
| AYN Odin 3 (Qualcomm 512.800.72, Android 15), v0.3.51-based test build, 27 Nov to 1 Dec 2026 | 3-minute walk at the Castle Town gate, prewarm off | 36,825 (56%) without the arena, 30,069 (46%) with it | 19.0 and 19.1 fps |
| Same | Long sessions | Without: 56,846 after 144,000 frames, 60,898 after 220,000. With: 45,498 after 185,000 | Without: crashed at 66,071 and 66,084. With: no map crash |
| Same | Prewarm on, 7,563 stored keys | 52,284 (80%) two minutes after loading | Not stated |
| Galaxy S25 SM-S931W (Android 17, system driver), Banana Native 0.3.25, no cap, unlocked frame rate, 15 Nov 2026 | Play | 57,807 (88%) in the last log line | Abort with `std::bad_alloc` |
| The owner's Fold 7 (Qualcomm 512.800.39, Android 16), official v0.3.54 without the arena, 1 Dec 2026 | 19 minutes, 6 of them in play, 30 cap | 33,488 (51%) when play began, 40,705 (62%) at most | Killed in the background, not at the map limit |
| Same phone, F7 build with the arena, 22:23 session | About 30 s in, at the title | 21,029 (32%); arena 142 blocks live, 0 refused | Closed by Android later in the save load, most likely for memory [inferred; corrected 7 Dec 2026: the log stops with no crash or GPU-hang line, chain D5.12], with 626 arena blocks live and none refused |

The Odin 3 and S25 rows are [8E]; the owner's rows are [F7]. On the owner's older driver the arena refused no block in the 22:23 session [F7], but no long session with it has been logged there.

- With prewarm off this is a long-session problem: 220,000 frames are about 122 minutes at 30 fps [inferred]. A long prewarm key list, or settings like the S25's, make it a short-session problem.
- The project places the failures of three reports, this S25 among them, at 65,560-66,276 [8E]. These are counts of lines, not maps: 30–746 above 65,530, which is the size of one phone's `[page size compat]` lines, 631 on the owner's phone [inferred], [F7]. Nobody has read the limit on a Galaxy: "of 65530" in a log is the app's fallback, because its own read is refused [doc]. SELinux almost certainly refuses `adb shell` too [inferred]. The kit's `f7 maps limit` measures the limit with the f7-maplimit probe instead ([memory-maps/02](../memory-maps/02-the-fold-7-limit.md) §6).
- The arena leaves the `/kgsl-3d0` maps: 9,000-11,000 on the Odin 3 [doc], 3,613 at 95 s on the owner's phone [F7]. Each is one of the driver's own GPU allocations mapped for the CPU, with its own file, so they never merge [doc]. On the owner's phone they followed image views when an area loaded [F7]. Which driver object owns them is not measured.

### 3.5 What to watch

- **`memory maps: N of 65530`** in the Banana Native log; in the F7 build a `driver arena:` line follows each one [doc]. N counts lines; on the owner's phone at least 631 of them are `[page size compat]` lines, not maps. `python3 kit/f7.py maps log` takes them out [F7]. The Odin 3 stood at 30,069-36,825 after three minutes with prewarm off, so a count near 50,000 in the first minutes points at prewarm. Then set `DM_VK_PREWARM=0` under **Extra environment**; pipelines compile when first drawn, which can stutter in new scenes [inferred].
- **MemAvailable figures and `[longframe]` lines with major faults** in the same log. In the 16 GB case of section 1 both came before the stop [other]; on the owner's phone the closed session showed MemAvailable at 1,554 MiB and 2,324 MiB of the game in swap [F7].
- **Do not leave the app.** On the owner's phone the game's memory in swap grew by 3.2 GiB across one minute that included about 7 s in the background (the log cannot say how much the switch caused), and the morning session was killed in the background [F7].
- **`adb shell dumpsys activity exit-info <package>`** after any exit. `reason=3 (LOW_MEMORY)` is lmkd, and `REASON_OTHER` with `MemoryLimiter:AnonSwap` is the limiter [doc]. `std::bad_alloc` after `memory maps: 66xxx` in the log is the map limit [8E].

The kit's bench already records lmkd and phantom kills and `memory maps:` lines, and saves `dumpsys meminfo <package>` at the start and end of a run. It does not sample MemAvailable, read `exit-info` or query the limiter. `f7 heat check` reads MemAvailable and the swap in use once before a start (it asks for 8 GB available), and `f7 heat log` warns when a Banana Native log shows swapping ([kit/README.md](../../kit/README.md)) [doc].

## 4. GTA V

All memory evidence is for the Legacy edition. Nobody has measured the Enhanced edition's memory in GameNative. Steam lists a minimum of 4 GB of RAM for Legacy and 8 GB for Enhanced [vendor]. [Report 04](04-gta-v-in-gamenative.md) covers frame rates and editions.

### 4.1 The DXVK memory budget

- **The container setting does not reach DXVK.** GameNative writes its budget value into `DXVK_CONFIG` with a leading quote and line breaks, and DXVK splits that variable on `;` only [doc]; the DXVK side was read in upstream source, not in GameNative's own DXVK builds. The editor's **Max Device Memory** field is taken to be this value [inferred]. *Corrected 3 Dec 2026 (chain D17.16; GameNative's `GraphicsTab.kt`, `DXVKHelper.java` and `XServerScreen.kt` lines 7044–7046 at v1.4.1, `14c5905`, and `GraphicsTab.kt` at `f674209`):* it is not. **Max Device Memory** (the game's menu › **Edit container** › Graphics) is stored in the graphics driver's settings, and above 0 it sets `WRAPPER_VMEM_MAX_SIZE`, which in the public wrapper source sets the reported size of the first memory heap. No screen sets the DXVK value that GameNative writes into `DXVK_CONFIG`, so only the typed line below reaches DXVK [doc]. (These two values are the device and shared memory DXVK reports to the game, not DXVK's own budget: its `dxvk.conf` at `736e80be` calls them the "maximum amount of device memory and shared system memory reported to the application"; DXVK's own budget is `dxvk.maxMemoryBudget`, "*only* intended to be a debug option" [doc].) The fix, PR #2170, has been open since 17 Oct 2026.
- **The working path** is a line under the container's **Environment Variables**:

```
DXVK_CONFIG=dxgi.maxDeviceMemory=2048;dxgi.maxSharedMemory=2048
```

- **The measured need is a Mali case.** On a Xiaomi 17T Pro (Mali-G1 Ultra; GameNative 1.3.0 own build, about 17 Oct 2026) GPU memory grew to 5.4 GB and the game died after about 8 minutes. With budgets of 1,024 it held about 2.5 GB through two 45-minute soaks; 512 and 2,048 failed [other]. The author ties the growth to textures decoded for Mali, and the budget was one of five changes.
- **No value is measured for an Adreno 830,** and DXVK calls the reported value "not a hard cap and applications can choose to ignore it" [doc]. The one Adreno set-up on record (AYN Thor, Adreno 740, Turnip) lists a device-memory value of 2,048 [other]. Add the variable only if graphics memory keeps growing; start at 2048, then try 1024 [inferred].

### 4.2 The launcher's helper processes

- **12 GB, another launcher.** On an AYN Thor (12 GB, Android 13) under DroidDeck 0.7.0 Preview, the Rockstar launcher's sign-in started up to 8 helper processes of about 5.8 GB in sum. lmkd killed the session in 7 of 7 attempts, with MemAvailable still at about 3.8 GB (11 Nov 2026) [other]. Closing all other apps and a 4 GB swap file did not help. The same kill was reported with Ubisoft Connect games [report].
- **16 GB, GameNative 1.3.0.** On a 16 GB AYN Thor nine `SocialClubHelper.exe` processes held about 5 GB. Free memory was 4 GB at 1280x720 and 3.3 GB at 1920x1080, where 1 of 2 sessions was killed about 90 s in (10 Oct 2026) [other].
- **GameNative 1.4.x deploys its own stand-in for the launcher** [doc]. Whether the helpers still start under it is not measured. The owner's log of 1 Dec 2026 shows the stand-in running on the SM-F966U1 [F7].

### 4.3 Resolution and texture settings as memory levers

| Setting | Value to use | Measured effect | Evidence |
|---|---|---|---|
| Resolution (container screen size and the game's own setting) | 1280x720 | About 0.7 GB more free memory than 1920x1080 | [other]: AYN Thor 16 GB |
| **Texture Quality** | Normal | Frame rate "nearly identical on every setting"; the best textures add 1,335 MB of video memory at 1920x1080 | [other]: PC, 2015 |
| **Population Variety** | Low | No frame-rate effect; it sets how many different models and textures are loaded | [other]: PC, 2015 |
| **MSAA** | Off | 8x adds 1,211 MB of video memory at 1080p | [other]: PC, 2015 |

None was measured under translation. One user reports that the game rewrites its settings file to defaults after a crash [report]: check them before the next run.

## 5. Process and background limits

- **Child processes.** Android trims child processes beyond 32, a default unchanged in Android 17 source [doc], and Wine's processes are children of GameNative. The switch is Developer options, **Disable child process restrictions**; a third-party help page shows it under that name on One UI 9.0 [report]. Its name on the owner's Android 16 firmware was not checked. AOSP stores it as a `persist.` property, so it survives a reboot, and sets it back when the Developer options master switch is turned off [doc]. Samsung's build was not checked.
- **The kit's check can mislead.** The switch and the older command `settings put global settings_enable_monitor_phantom_procs false` write to different stores [doc]. `doctor` reads only the settings value, so it can warn although the switch is on [inferred]. Also read `adb shell getprop persist.sys.fflag.override.settings_enable_monitor_phantom_procs`; `false` is expected with the switch on [inferred].
- **Background rules.** Samsung restricts apps unused for about 3 days ("sleeping") or 16 days ("deep sleeping") [vendor]. A minimised heavy app "will cease working in the background" unless its battery profile is Unrestricted [report]. The long Odin 3 session with the arena (3.4) was ended by lmkd while suspended [8E].
- **Across reboots.** The child-process switch persists [doc]. The limiter's `ignore` is held in memory and is expected to lapse [inferred].
- **Unmeasured:** a reboot, or closing background apps, before play. The one data point is negative (section 4.2), but two of the owner's sessions began with 6.2-8.5 GB already in swap (section 3), which is why report 12 restarts the phone first [inferred].

## 6. Firmware and platform

### 6.1 Where the owner's phone stands, and what an update does

The owner's phone logs Android 16 (SDK 36) and Qualcomm's driver `0x80320027` (512.800.39, build 4316f069ec of 25 April 2025), Vulkan 1.3.284 [F7]. Fold 7 logs showed that driver build in December 2025 and January 2026, so the phone was most likely still on One UI 8.0 [inferred] ([report 12](../12-fold7-heat-fix/05-samsung-settings.md); its evidence file W12). The kit's `doctor` confirmed it on 2 Dec: One UI 8.0, firmware F966U1UES5AYJ3 (build BP2A.250605.031.A3) [F7] (chain D10.1).

| Unlocked build | Samsung's release log (report 12) | Date in the firmware index | Bootloader binary | Carrier twin (Verizon): release, patch level |
|---|---|---|---|---|
| F966U1UES9AZC8 (One UI 8.0, Android 16) | The last One UI 8.0 build | – | 9 | – |
| F966U1UEU9BZDN (One UI 8.5, Android 16) | 13 May 2026 | – | – | – |
| F966U1UESCBZH3 (Android 16) | – | 2026-08-14 | 12 | Not listed |
| F966U1UEUCCZIH (One UI 9.0, Android 17) | 6 Oct 2026 | 2026-09-20 | 12 | US carrier rollout from 2 Oct [report] |
| F966U1UESDCZJ1 | Not listed | 2026-10-08 | 13 | 22 Oct, October patch |
| F966U1UEUDCZJB | 5 Nov 2026 | 2026-10-20 | 13 | 5 Nov, October patch, "performance improvements" |
| F966U1UESECZK2 | 17 Nov 2026 | 2026-11-07 | 14 | 17 Nov, November patch |

Samsung's log is [vendor]; the third-party index words its dates as release dates [doc]; the carrier column is [vendor]. No December build existed on 2 Dec 2026. Updates are one-way: a phone on a higher bootloader revision rejects any build with a lower one [doc]. An update also brings a new GPU driver (One UI 8.5's is a 512.800.64 build, One UI 9's the June 2026 one), and by the runner's source a new driver empties Banana Native's pipeline cache while its prewarm list stays, so the first sessions afterwards compile every listed pipeline again: the kind of compile storm that heated a launch and closed a session on 1 December [doc] (report 12). Report 12's advice: hold the update until a cool-start baseline exists, then update as a separate before-and-after step. One UI 9.5 is in beta for the Galaxy S26 series only (Beta 2 on 2 Dec 2026). It is expected on existing devices in the first half of 2027, and its Android base is not stated [report].

### 6.2 The Android base and the driver after an update to One UI 9

The carrier builds CZJ1, CZJB and CZK2 all carry `CP2A.260605.016` [vendor], which AOSP lists as android-17.0.0_r1, the first Android 17 release [doc]. A carrier Fold 7 on CZJB shows that ID in its build fingerprint, with the stock Qualcomm driver 512.800.64 (`0x80320040`), Vulkan 1.3.284, built 22 June 2026, without placed memory maps or mesh shaders [F7-other]; an SM-F966U1 on One UI 9 reports the same driver build (report 12). The owner's phone has neither yet: its driver is the older 512.800.39, which also lacks mesh shaders [F7]. Record `adb shell getprop ro.build.id` and the runner's driver line before and after any update, and repeat any numbers taken before it.

### 6.3 What the custom-driver crash depends on

The fault is a crash at start (SIGILL in `libdl.so`) in the linker bypass that libadrenotools uses to load a custom GPU driver.

- **It depends on the Android base, not on the API level.** GameNative PR #2520 traces it to the layout of `libdl.so` on one build [doc]. Google wrote on 9 Nov 2026 that it is "not reproducible on Android 17 public builds yet" [vendor]. It was reproduced on Android 17 QPR3 Beta 4 (12 Nov 2026) on a Pixel [doc].
- **The owner's phone is not exposed today.** It runs Android 16 [F7]. GameNative 1.4.1, which predates the fix, ran sessions on it on 30 Nov and 1 Dec 2026 [F7], so those runs say nothing about Android 17. On Samsung's Android 17, a Galaxy S23+ owner reported custom drivers working in PPSSPP (10 Nov 2026) [report]. Exposure would start with a later base than One UI 9's `CP2A`, One UI 9.5 at the earliest [inferred].

| Path | Loads the affected code | Fix |
|---|---|---|
| Banana Native, **GPU driver**: **System** | No: the library is opened only when a custom driver is named [doc] | None needed |
| Banana Native, custom driver | Yes [doc] | None in the tracker |
| GameNative up to v1.4.1 | Yes [inferred] | PR #2520, merged 27 Nov 2026, in no release. Signed builds from master are posted to the project's Discord [doc]. *Corrected 3 Dec 2026 ([GameNative 01](../gamenative/01-builds-and-versions.md), section 5; [STATE](../STATE.md), "GameNative F7 patches" and open item 12; its merge `7a79381` is in `645da3f` and `f674209`, not in v1.4.1's `14c5905`, read 3 Dec 2026):* it is in GameNative's v1.4.2-prerelease (tagged 2 Dec; the tag moved to `f674209` on 3 Dec, and the release's APK was built from it that day), not yet in a full release [doc] |
| GameNative, Vortek renderer | Yes; its source is not in the repository [doc] | None: avoid it once the base changes |

The kit's `doctor` warns on API level 37 or higher, so it stays quiet on the owner's API 36 phone. That warning is the safe choice; on this evidence the fix is not known to be required while `ro.build.id` starts with `CP2A` [inferred]. A fork reports that the fix's repacked wrapper archive failed to load its driver on a Samsung tablet with Android 16 (1 Dec 2026) [report].

### 6.4 Auto Blocker and sideloading rules

- **Samsung Auto Blocker** blocks installs from outside the Galaxy Store and Play Store, blocks updates of sideloaded apps, and "Blocks commands by USB cable" [vendor]. Keep it off (Settings, Security and privacy, Auto Blocker) while installing or updating a runner. Whether it stops adb on the owner's firmware or on One UI 9 is untested; user threads say it greys out USB debugging [lead], not re-checked.
- **One UI 9, after an update,** "warns users, blocks execution and installation, and recommends deletion" for apps it detects as high-risk [vendor], as quoted by the press. No report of a runner being blocked was found. Banana Native's next release installs as a new app: watch for it then.
- **Android's own rules do not bite in 2026.** Developer verification is enforced only for installs from participating stores in four countries outside the US, and adb installs are exempt [vendor]. Android 17 refuses only apps that target below SDK 24 [report]. AOSP's policy still lets apps targeting SDK 26-28, such as GameNative's Standard APK, execute files from their data directory, and the new SDK 37 rules bind neither runner [doc]. Samsung's own policy was not read.

### 6.5 What Android 17 would and would not add for performance

- **No new API.** The feature list and the API differences show no new thermal, performance-hint, game-mode or sustained-performance interface. What Android 17 does add is the memory limiter, a generational garbage collector and changes that bind only apps targeting SDK 37 [doc].
- **Hint sessions alone were not enough on the one Android 17 phone measured.** On an Honor PNM-N49 (Adreno 840, another Banana Native game) the GPU sat at 282-646 MHz (mean 380) with the hint session, and at 1,200 MHz with a vendor-specific kernel constraint (5 Nov 2026) [other]. [Report 02](02-fold-7-heat-power-and-samsung-limits.md) covers clocks.

## 7. Checklists

### 12 GB model

| # | Item | Evidence |
|---|---|---|
| 1 | Before any benchmark record `head -n 3 /proc/meminfo` (expect a MemTotal of about 11,100 MB) and `getprop ro.build.id`; on Android 17 only, also `am memory-limiter status`. Restart the phone before each session and open nothing else | [F7-other: FauxVkDB, a 12 GB SM-F966U]; [doc]; [inferred] |
| 2 | Ocarina: **RAM saver: Strong** on, with gigabytes of storage free; **Max resolution**, **Texture pool x2** and frame generation off; `DM_VK_IMG_RESERVE_MB=1536` under **Extra environment** | [doc]; [other], not sufficient alone |
| 3 | Ocarina: expect a kill around heavy outdoor arrivals after 15-20 minutes on today's release, and save before them. When a release carries PR #700, add its tested set (3.3) | [other]; the advice is [inferred] |
| 4 | Ocarina: note `memory maps:` at minutes 2, 10, 20 and 30. Near 50,000 in the first minutes, set `DM_VK_PREWARM=0` | [8E]; [inferred] |
| 5 | GameNative: **Disable child process restrictions** on; Developer options stay on | [doc] |
| 6 | GTA V: 1280x720, **Texture Quality** Normal, **Population Variety** low, **MSAA** off. Add the `DXVK_CONFIG` budget only if graphics memory keeps growing. The launcher stage is the memory risk. Do not plan on Enhanced (Steam minimum 8 GB of RAM) | [other]; [vendor]; [inferred] |
| 7 | Stay in the game, set the app's battery profile to Unrestricted, and read `dumpsys activity exit-info` after any exit | [report]; [doc] |

### 16 GB model (the owner's phone)

The owner's phone reports a MemTotal of 15,103 MiB [F7]. Items 1, 4, 5 and 7 of the 12 GB list apply with that figure. Enhanced is unmeasured here too: 8 GB of minimum RAM plus about 5 GB of launcher helpers leaves little room [vendor] [other] [inferred]. The differences:

| # | Item | Evidence |
|---|---|---|
| 1 | Do not assume headroom. After a restart, start only with 8 GB or more available and little in swap (report 12's routine before a session; `f7 heat check` tests both): two of the owner's sessions began with 6.2 and 8.5 GB in swap, and one was closed by Android, most likely for memory (chain D5.12) | [F7]; [inferred] |
| 2 | Ocarina: the 12 GB profile keys do not apply. Start with **RAM saver** off and decide from the log. No pinned reserve. **Max resolution**, **Texture pool x2** and frame generation off | [doc]; [other]; [inferred] |
| 3 | Ocarina in a new install or after a driver change: let the pipeline compiles finish once at the title screen on a cool, freshly restarted phone before the first save load ([report 12](../12-fold7-heat-fix/03-runner-cool-profile.md), section 5). The one close on this phone came at a first save load from an empty pipeline cache | [F7]; [inferred] |
| 4 | GTA V: stay at 1280x720 (4 GB free on a 16 GB handheld; 1 of 2 sessions lost at 1920x1080). **Texture Quality** and **Population Variety** may go up if memory allows | [other] |

### After every firmware update

Report 12's advice is to hold any update until a cool-start baseline exists on today's firmware. After an update:

1. `adb shell getprop` for `ro.build.display.id`, `ro.build.id`, `ro.build.version.release`, `ro.build.version.security_patch` and `ro.boot.bootloader`. On One UI 9 the build ID starts with `CP2A`; a later prefix means a newer Android base: do item 3 first.
2. On Android 17, `am memory-limiter status`, and `status version` on a newer base (it prints 2 when the limiter is enabled).
3. One start per driver path: Banana Native on **System**; GameNative on its default driver, with a build that contains PR #2520 if the base changed. Leave Vortek alone. Banana Native's first start on a new driver compiles its pipelines again: treat it as a warm-up and let the phone cool before measuring.
4. `getconf PAGE_SIZE`, `cat /proc/sys/vm/max_map_count` (most likely refused; `f7 maps limit` measures it), `head -n 3 /proc/meminfo`, and both phantom-process reads (section 5).
5. Banana Native's **Readiness check**, **Copy report**: note `driver.version` (`0x80320027` today; other Fold 7s on One UI 9 report `0x80320040`) and Vulkan 1.3.284.
6. Auto Blocker still off and USB debugging still on; then two 20-30 minute runs per game ([report 07](07-proving-a-30-fps-floor.md)).

The kit's [`doctor`](../../kit/f7kit/doctor.py) already reads item 1 except `ro.build.id`, and item 4 except the `persist.` property. It does not query the limiter.

## What changes against the earlier reports

| Earlier statement | Where it was made | What holds now | Evidence |
|---|---|---|---|
| The phone runs One UI 9 / Android 17 | Earlier reports 08 and 11 | Its own logs say Android 16 (SDK 36) with Qualcomm's driver 512.800.39, and `f7 doctor` read One UI 8.0 (F966U1UES5AYJ3, 2 Dec). Android 17's memory limiter and the custom-driver crash apply only after a one-way update | [F7]; [inferred] |
| The owner of the growing memory maps is unproven and upstream has "no fix at the cause yet"; an arena allocator is a design to build | Earlier report 11 (D16c, build item 7); earlier report 07 §3.3 | Measured on an Adreno 830: the Qualcomm driver's pipeline blocks. The arena is merged (PR #776, 1 Dec 2026), on by default for Qualcomm's driver and in no release | [8E]; [doc] |
| A 12 GB profile (RAM saver Strong, file-backed texture pools and others) saves 1 to 1.5 GB and targets "no kill in a 30-minute session" | Earlier report 07 §1, §2 and §3.3, as estimates | With Strong, a 30 cap, draw distance 40 and a 1,536 MiB reserve, 6 of 7 runs were killed at 15.5-20.5 minutes on a 12 GB handheld. Banana Native's own note: file-backed texture pools "save little visible RAM on 12 GB devices" | [other]; [doc] |
| The Switch 2 runners hold about 9-10 GB resident | Earlier reports 06, 07 and 08 | That figure is memory in use on the whole phone, from another runner. Ocarina's own process peaked at 7.8-8.2 GB PSS on a 12 GB handheld. On the owner's 16 GB phone it held about 1 GB resident and 4.4-5.0 GB in swap late in two sessions | [other]; [F7] |
| "Samsung doesn't expose the setting"; Samsung "may name it differently" | Earlier report 01 §6; earlier report 11 (D28b) | On One UI 9.0 the switch is in Developer options under its AOSP name (not checked on the owner's Android 16 firmware). AOSP stores it persistently and resets it when Developer options are switched off | [report]; [doc] |
| "Close background apps" against GTA V memory kills | Earlier reports 02 §3.1 and 08 | Closing all other apps did not prevent the kill in the one measured 12 GB case | [other] |
| Android 17 broke custom drivers, so the Fold 7 needs GameNative PR #2520 now | Earlier reports 08 and 11; kit `doctor` | The owner's phone is not on Android 17 at all, and the crash was reproduced on a later Android base than One UI 9's `CP2A.260605.016`. The fix stays the safe choice before a firmware update changes the base. The Android 17 item those reports did not cover is the memory limiter | [F7]; [doc]; [vendor] |

## Open questions and what would settle them

| Question | What would settle it |
|---|---|
| Does a cool, freshly restarted 16 GB phone with a finished pipeline cache keep Ocarina alive for 30 minutes? | One logged session per area after report 12's routine and start check, with MemAvailable, swap and `exit-info` recorded |
| Is Samsung's RAM Plus the 20 GB of compressed swap the logs show, and does turning it off change kills or frame times? | `adb shell cat /proc/swaps`; then one A/B pair of sessions |
| After an update to One UI 9: is the memory limiter active on F966U1UESECZK2 or later, with which numbers, and does `ignore` work from adb? | `adb shell am memory-limiter status` on a 12 GB and a 16 GB phone; then `ignore`, a reboot and `status` again |
| What is `vm.max_map_count` on the owner's phone? | `python3 kit/f7.py maps limit --probe f7-maplimit` ([memory-maps/04](../memory-maps/04-what-to-watch-and-measure.md) §2): adb is most likely refused the file |
| Is a 12 GB Fold 7 killed at heavy area arrivals on Qualcomm's driver, and do PR #700's switches work there? | One 30-minute route with area changes on the release, the preview and the next release, with MemAvailable and `exit-info` recorded |
| Do the launcher's helpers start under GameNative 1.4.x's stand-in, and does graphics memory grow without a DXVK budget? | A 30-minute session with `dumpsys meminfo` snapshots; whether they cover the Wine child processes was not checked |
| Does adb work with Auto Blocker on, and which Android base will One UI 9.5 use? | Switch Auto Blocker on once and test; `getprop ro.build.id` after the update |
| Does the F7 build's memory-map arena hold through a long session on the owner's older driver? | A 30-minute session with the `memory maps:` and `driver arena:` lines read at minutes 2, 10, 20 and 30 |

The researchers' full tables are in [notes/cross-memory-stability.md](notes/cross-memory-stability.md) and [notes/cross-android17-platform.md](notes/cross-android17-platform.md). Their fact-checks are in [notes/verification/](notes/verification/README.md), and [report 08](08-claims-ledger.md) lists every decisive claim.

## Sources

Banana Native, the project's own home (all read 2 Dec 2026)

- Releases (v0.3.52-preview of 23 Nov, v0.3.54 and v0.3.55-preview of 28 Nov 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases
- Memory reference (entries to 1 Dec 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/reference/memory.md
- Switch table (2 Dec 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/docs/env_switches.tsv
- Ocarina game note (10 to 26 Nov 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/dm/games/0400486024DEC000/README.md
- Wiki, Settings: Performance (22 Nov 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Settings-Performance
- Wiki, Settings: Advanced (21 Nov 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/raw/branch/android/wiki/Settings-Advanced.md
- Wiki, Updates (28 Nov 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/wiki/Updates
- Pull requests #524 (20 Nov 2026), #700 (27 Nov, merged 30 Nov 2026) and #776 (merged 1 Dec 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/524 ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/700 ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/776
- Issues #127 (11 Nov 2026), #338 (logs of 15 Nov), #698 (log of 26 Nov) and #699 (27 Nov): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/127 ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/338 ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/698 ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/699
- Code searches (2 Dec 2026): https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/search?q=linkernsbypass&mode=exact ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/search?q=APerformanceHint&mode=exact ; https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/search?q=targetSdk&mode=exact

Another runner and the Fold 7 report

- Swap2-Native, Ocarina game note (entry of 8 Nov 2026): https://github.com/mamcjr/Swap2-Native/blob/main/dm/games/0400486024DEC000/README.md
- FauxVkDB report 2484 and its JSON (15 Nov 2026): https://fauxvkdb.canonspike.com/report/2484 ; https://fauxvkdb.canonspike.com/report/2484.json

Android and AOSP (undated pages, read 2 Dec 2026)

- Memory Limiter documentation: https://source.android.com/docs/core/perf/memory-limiter
- Memory Limiter source at android-17.0.0_r1: https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r1/services/core/java/com/android/server/am/MemoryLimiter.md ; https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r1/services/core/java/com/android/server/am/MemoryLimiter.java ; https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r1/services/core/java/com/android/server/am/ActivityManagerShellCommand.java
- Memory Limiter source at android-17.0.0_r2: https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/services/core/java/com/android/server/am/MemoryLimiter.md
- Build numbers: https://source.android.com/docs/setup/reference/build-numbers
- Android 17 behaviour changes, all apps and apps targeting 17: https://developer.android.com/about/versions/17/behavior-changes-all ; https://developer.android.com/about/versions/17/behavior-changes-17
- Android Developers Blog on memory limits (19 Aug 2026): https://developer.android.com/blog/posts/preparing-your-app-for-broader-memory-limits
- Android 17 features, "Android 17 is here" (June 2026) and API differences: https://developer.android.com/about/versions/17/features ; https://android-developers.googleblog.com/2026/06/Android-17.html ; https://developer.android.com/sdk/api_diff/37/changes/pkg_android.os
- Android 17 QPR3 release notes (Beta 4 of 12 Nov 2026): https://developer.android.com/about/versions/17/qpr3/release-notes
- Phantom-process flag and its Settings controller (main): https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/java/android/util/FeatureFlagUtils.java ; https://android.googlesource.com/platform/packages/apps/Settings/+/refs/heads/main/src/com/android/settings/development/PhantomProcessPreferenceController.java
- Phantom-process default (android17-release): https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android17-release/services/core/java/com/android/server/am/ActivityManagerConstants.java
- SELinux policy (android17-release): https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/android17-release/private/untrusted_app_27.te
- Developer verification and its FAQ (entries to 30 Nov 2026): https://developer.android.com/developer-verification ; https://developer.android.com/developer-verification/guides/faq
- Bayton, minimum target SDK matrix: https://bayton.org/android/android-minimum-targetsdk-matrix/

Samsung and firmware

- Firmware index for the SM-F966U1 (read 2 Dec 2026): https://samdb.org/model/SM-F966U1
- Verizon, Galaxy Z Fold7 software updates (22 Oct to 17 Nov 2026): https://www.verizon.com/support/samsung-galaxy-z-fold7-update/
- SammyGuru, One UI 9 in the US (2 Oct 2026): https://sammyguru.com/galaxy-z-fold-7-flip-7-one-ui-9-stable-update-usa/
- SamMobile, One UI 9.5 (modified 20 Nov 2026): https://www.sammobile.com/news/samsung-one-ui-9-5-everything-to-know/
- SammyFans, One UI 9.5 beta (18 Nov 2026, with the Beta 2 item of 2 Dec 2026): https://www.sammyfans.com/2026/11/18/samsung-galaxy-s26-one-ui-9-5-beta-1/
- Samsung, Auto Blocker (22 Jul 2026): https://www.samsung.com/sg/support/mobile-devices/protect-your-galaxy-device-with-the-new-auto-blocker-feature/
- Android Authority, One UI 9 and unknown apps (14 May 2026): https://www.androidauthority.com/samsung-one-ui-9-manage-unknown-apps-3666922/
- Gizchina, Samsung and Android 17 memory limits (22 Aug 2026): https://www.gizchina.com/samsung/samsung-galaxy-phones-could-get-smarter-ram-management-with-android-17
- Samsung Developer, application management (undated): https://developer.samsung.com/mobile/app-management.html
- SamMobile, background apps and games (14 Sep 2026): https://www.sammobile.com/news/prevent-one-ui-from-halting-background-apps-and-games/
- VPhoneOS help, child process restrictions on Samsung (16 Nov 2026): https://vphoneos.com/help/android/child-process-limit-samsung/

GameNative and GTA V

- GameNative v1.4.1 (25 Nov 2026): https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.1
- GameNative pull requests #2170 (open since 17 Oct 2026) and #2520 (merged 27 Nov 2026): https://github.com/utkarshdalal/GameNative/pull/2170 ; https://github.com/utkarshdalal/GameNative/pull/2520
- GameNative discussion #2173 (about 17 Oct 2026) and its author's fork release (17 Oct 2026): https://github.com/utkarshdalal/GameNative/discussions/2173 ; https://github.com/JuliusPinsker/GameNative/releases/tag/gta5-mali-g1-v1
- GameNative source on master (read 2 Dec 2026): https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/com/winlator/core/DXVKHelper.java ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/java/app/gamenative/service/rockstar/RockstarHelperDeployment.kt ; https://raw.githubusercontent.com/utkarshdalal/GameNative/master/.github/workflows/app-release-signed.yml
- GameNative release workflow at v1.4.1 (25 Nov 2026): https://raw.githubusercontent.com/utkarshdalal/GameNative/v1.4.1/.github/workflows/tagged-release.yml
- Fork issue on the repacked wrapper archive (1 Dec 2026): https://github.com/iannitram/GameNative/issues/4
- DXVK configuration parser and sample file (master, read 2 Dec 2026): https://raw.githubusercontent.com/doitsujin/dxvk/master/src/util/config/config.cpp ; https://raw.githubusercontent.com/doitsujin/dxvk/master/dxvk.conf
- DroidDeck issue #2471 (11 Nov 2026, comments to 30 Nov 2026): https://github.com/Droid-Deck/DroidDeck/issues/2471
- AYN Thor write-up, README and performance notes (10 Oct 2026): https://github.com/tarikbc/gtav-android ; https://raw.githubusercontent.com/tarikbc/gtav-android/main/docs/how-it-works/PERFORMANCE.md
- NVIDIA and GamersNexus GTA V guides (2015): https://www.nvidia.com/en-us/geforce/news/grand-theft-auto-v-pc-graphics-and-performance-guide/ ; https://gamersnexus.net/game-bench/1909-gta-v-graphics-optimization-guide
- Steam requirements for both editions (read 2 Dec 2026): https://store.steampowered.com/api/appdetails?appids=271590&l=english ; https://store.steampowered.com/api/appdetails?appids=3240220&l=english

Custom-driver loading

- libadrenotools issue 26 (9 Nov 2026): https://github.com/bylaws/libadrenotools/issues/26
- PPSSPP issue 23022 (10 Nov 2026): https://github.com/hrydgard/ppsspp/issues/23022

Repository files

- kit/f7kit/doctor.py, kit/f7kit/bench.py and kit/gamenative/upstream-report-gta5-activation.md (1 Dec 2026)
- kit/f7kit/heat.py and [kit/README.md](../../kit/README.md) (`heat check`, `heat log`; read 2 Dec 2026)
- The owner's Ocarina session records of 1 Dec 2026: `kit/manifests/oot-switch2.json` ("results")
- Report 12, Fold 7 heat fix (2 Dec 2026): [README.md](../12-fold7-heat-fix/README.md), [01-log-analysis.md](../12-fold7-heat-fix/01-log-analysis.md), [02-start-cool-checklist.md](../12-fold7-heat-fix/02-start-cool-checklist.md), [03-runner-cool-profile.md](../12-fold7-heat-fix/03-runner-cool-profile.md), [05-samsung-settings.md](../12-fold7-heat-fix/05-samsung-settings.md) and [evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md](../12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md), which gives the web sources for the release log and the driver builds
- Banana Native F7: [banana/README.md](../../banana/README.md) and the build 3 analysis of three Fold 7 logs, [banana/research/2026-12-02-build3/README.md](../../banana/research/2026-12-02-build3/README.md) (2 Dec 2026)
- Earlier reports 01, 02, 06, 07, 08 and 11 in the parent folder (30 Nov 2026)
