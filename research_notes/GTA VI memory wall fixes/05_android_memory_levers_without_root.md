# Android memory levers without root: more usable RAM for one huge foreground process, and no swap thrash (Galaxy Z Fold 7, One UI 8 / Android 16, 16 Dec 2026)

How to read these notes. Labels are the project's: [F7] the owner's phone (the export of the run of 16 Dec 2026, 22:37 UTC: `launch-trace.txt` `F7 mem` lines and `ai-summary.md` section 1; not in the repository), [doc] source code or documentation I read today, [other] another device (named), [report] a user report, [inferred] my reasoning (what it rests on is given). "Search summary" means I saw only a search engine's summary and did not read the page. Every web source was read on 16 Dec 2026 unless a date is given. Lever kinds: (a) a setting on the phone, (b) an adb shell command (the app can send these through Shizuku), (c) our app's code, (d) our Wine or runner build.

Where each main point came from: the chain and its inbox (links 7, 10, 13; inbox WLD114–WLD116, WLL40, WLO30) gave the starting state; the pool digest (last run 14 Dec) had nothing new on memory beyond Banana Native #888; the web (AOSP android16-release, kernel docs, Samsung's Galaxy S25+ kernel source) gave the rest.

## Objective: the ranked list of levers

### Takeaway
No setting or adb command gives the game gigabytes: the phone-side levers together are worth about 0.5–1 GB, and none can change swap, zram or the kernel's killer. The gigabyte-sized levers are in our own code: keep the game's cold memory on storage instead of in compressed RAM (about 0.4 MB of RAM back for every MB moved, so about 1.8–2.2 GB on this run's 4.6–5.5 GB of swapped game memory), drop what can be rebuilt instead of swapping it, and slow allocation before the thrash starts.

### Cited Findings
The run's own budget, which sizes every lever:
- At 152 s, with 781 MB available: the game's process held 2,561 MB in RAM and 5,481 MB in swap; by kind, unnamed read-write memory (Wine's `VirtualAlloc` and heaps) was 5,763 MB, 1,168 in RAM and 4,594 in swap; scudo (the C library's allocator) 637 MB mapped, 70 in RAM and 567 in swap; `memfd:wine-mapping` only 169 MB. zram held 9,662 MB of pages in 3,936 MB (2.5 to 1), 4,003 MB of RAM in use — [F7] the 22:37 UTC export, `F7 mem kinds`.
- So about 4,180 MB of the pages in zram (9,662 less 5,481) belonged to other processes — [F7], by subtraction.
- At the start 8,727 of 15,102 MB were available; the app's sweep at Play (24 apps stopped, `am kill-all`) raised that from 8,787 to 9,533 MB (+746). The heaviest processes left: `com.google.android.projection.gearhead` (Android Auto) 677 MB, `system_server` 514, `com.android.systemui` 502, `com.google.android.googlequicksearchbox` 463, `com.google.android.gms` 374, `com.samsung.android.smartsuggestions` 330, `com.samsung.android.honeyboard` 326, `com.sec.android.app.launcher` 304. Under pressure at 152 s the same processes held 205, 145, 166, 103, –, 72, 48 MB in RAM (the kernel had swapped the rest) — [F7] `F7 mem free`, `F7 mem watch`.
- From 183 s to 432 s available memory stayed at 635–736 MB with 9.3–9.7 GB of the 20,479 MB of swap in use; at 488 s swap moved 269 MB/s out and 300 MB/s in, 929 waits a second for the kernel to free memory; the kernel's own killer ended a process at about 494 s; 112 GB were swapped out and 93 GB read back in the session — [F7] `F7 mem`, `F7 mem low`, `F7 mem end`.
- The `F7 mem` lines of this run give GPU memory as 7.0–7.3 GB "in all" from 183 s on; the brief's figure is 5.2–5.5 GB of pinned KGSL memory. The two are different counters and I did not reconcile them — [F7].
- The phone's low-memory killer is Samsung's own build: the log lists only `ro.slmk.*` properties (`ro.slmk.psi_medium=70`, `ro.slmk.psi_critical=120`, `ro.slmk.chimera_quota_enable=true`, `ro.slmk.v_bonusEFK=15692`, `ro.slmk.use_bg_keeping_policy=true`) and no `ro.lmk.*` — [F7] `F7 mem killer`.
- The shell cannot read `/proc/swaps` on this phone (`Permission denied`) — [F7] `F7 mem: at start`.
- The app already has: the sweep at Play and again under 700 MB, a list of apps to stop, the phantom-process switch, a 30-second memory line, a test "memory brake" (under 600 MB available the game is paused for at most 1.5 s), `WINE_F7_MAX_SWAP_MB=0` (swap is not counted as page file) and `--card-budget 4500` — [doc] `/home/user/Compiler/kit/xbox-series/MEMORY.md` section 2; `/home/user/Compiler/kit/gamenative/README.md` lines 285 and 364; `/home/user/Compiler/kit/wine/README.md` patch 0034.

### Inferences
The ranked list. Gains are [inferred] from the [F7] figures above unless marked; none has been measured on the phone.

| # | Lever | Kind | Mechanism | Expected gain for the game | Evidence on Samsung, Android 15/16 | Undo; survives a restart? | Risk |
|---|---|---|---|---|---|---|---|
| 1 | Storage-backed cold memory: back chosen large, cold regions (the runner's title-memory copies and streamed-page arena, or Wine's largest `VirtualAlloc` reservations) with a `MAP_SHARED` file in the app's own storage instead of anonymous memory | (d) | A written-out file page costs no RAM; a page in zram keeps 1/2.5 = 40 % of itself in RAM | 0.4 MB per MB moved: about 1.8 GB on the 4,594 MB of unnamed memory in swap, about 2.2 GB on all 5,481 MB | Mechanism from kernel documentation; precedent in our own tree (F7 Wine before patch 0016 kept file-less sections as `tmpmap` files on storage). No Samsung measurement | A container variable off; nothing on the phone changes | Flash writes for every dirtied page whether memory is short or not (wear, heat); page reads from UFS are slower than zram; Android's killer counts file re-reads as thrashing; decommit and reset semantics must be redone; needs free storage |
| 2 | Free instead of swap: `MADV_DONTNEED`/`MADV_FREE` (Windows side: decommit, `MEM_RESET`) on anything the runner can rebuild; a purge of the allocator's free pages | (d) | A freed page returns 100 % of its RAM, a swapped one 60 % | Size unknown; the runner's known holdings are in WLD117 (256 MB kept arena, up to 512 MB of empty upload heaps, 262 MB mesh scratch) | Standard Linux; `MADV_FREE` needs private anonymous memory | A variable off | Rebuild cost; a wrong "can be rebuilt" loses data |
| 3 | Stop three large optional system apps for the session: Android Auto, the Google app, Samsung Smart suggestions (`am force-stop`, or `pm disable-user --user 0 PACKAGE` so they stay down) | (b), or (a) Settings › Apps › the app › Disable | Their RAM and their share of zram both return | About 0.5–0.8 GB: 380 MB still in RAM under pressure plus about 440 MB of zram for their 1,090 MB swapped | Their sizes are [F7]; the commands are stock Android; no measured Samsung figure found | `pm enable PACKAGE`; a disable survives a restart, a force-stop does not | Android Auto, Assistant and suggestions are off until enabled again; a force-stopped system app may restart by itself |
| 4 | Back-pressure keyed on rates, aimed at the threads that allocate: slow the runner's streaming and pipeline work when swap-in MB/s, waits for memory or the process's own major faults rise, instead of pausing the whole game at an available-memory mark | (c), (d) | Keeps the working set inside RAM, so the kernel's killer is never reached | 0 MB; it trades frame rate and pop-in for survival | Android 17's own limiter throttles before it kills (chain D7.29); this run sat at 600–800 MB, above the brake's 600 MB mark, so the brake stayed armed and did not hold the thrash | A menu switch | Stalls if tuned too tight |
| 5 | RAM Plus at its largest, as an A/B (WLO30) | (a) Settings › Device care › Memory › RAM Plus | Samsung's write-back of zram pages to a file on storage | Up to the 4.0 GB zram holds if the game's pages were written back; I expect little for a foreground game (see the swap question) | Samsung's kernel source for the same chip; no measurement | The same menu; needs a restart; persists | Slower reads of written-back pages; flash wear |
| 6 | Front-load the system's swapping before the world load: `am compact system`, `am compact full com.android.systemui` (and the launcher, keyboard, GMS) | (b) | Moves the system's cold pages into zram while the game is still in its menu | 0 MB at steady state (the kernel does the same later); about 0.7 GB sooner | Commands exist in android16-release; whether One UI 8 has compaction on is unread | Nothing to undo; does not persist | A brief hitch in the system UI |
| 7 | The MGLRU switch as an A/B: `device_config put mglru_native lru_gen_config none` (or `core`, `all`) | (b) | Turns the kernel's multi-generation reclaim off or on through an init trigger | 0 MB; it may change how the thrash behaves | The namespace is on Android 16's shell allowlist and AOSP's `init.rc` has the trigger; whether Samsung's init keeps it is unread | `device_config delete mglru_native lru_gen_config`; it persists across restarts until deleted | System-wide change to reclaim; unknown effect |
| 8 | `am memory-factor set CRITICAL`, `am send-trim-memory PROCESS RUNNING_CRITICAL` for the system UI, launcher and GMS | (b) | Asks the system and apps to drop caches | Tens of MB to perhaps 150 MB; a guess | Commands exist in android16-release; untested | `am memory-factor reset`; does not persist | Low |
| 9 | Game Booster's Priority mode | (a) | Samsung closes background apps for a game | Nothing beyond the app's own sweep (+746 MB [F7]) | Samsung support pages (search summary only) | The same switch | Blocks calls and notifications |

Not levers (each explained under its question): zram size, compression algorithm, swappiness, watermarks, `extra_free_kbytes`; lmkd properties; `mlock`; the process's `oom_score_adj`; `largeHeap`; pointer tagging; transparent huge pages; a second user, Secure Folder or Maintenance mode; the Light performance profile; updating to One UI 8.5 or 9.

Cheap reads that decide which levers are real (all adb shell, no root, each untried on this phone):
- `cat /sys/block/zram0/bd_stat` and `cat /sys/block/zram0/perf_stat` during a run: non-zero counts mean RAM Plus writes to storage.
- `grep -i writeback /proc/GAME_PID/smaps_rollup` (the app can read its own): Samsung's kernel prints a `Writeback:` line per process; non-zero for the game means lever 5 reaches a foreground game.
- `cat /sys/kernel/mm/lru_gen/enabled` and `cat /sys/kernel/mm/lru_gen/min_ttl_ms`: a non-zero `min_ttl_ms` would by itself explain a kernel kill with swap free.
- `adb bugreport` right after a kill: the kernel log's `invoked oom-killer` block names the allocation (`gfp_mask`, `order`) and lists every task with its `oom_score_adj`.
- `device_config list mglru_native; device_config list lmkd_native; device_config get activity_manager use_compaction`.

### Gaps
- Nothing in this list has run on the phone; every MB figure is arithmetic on one run.
- I found no measured figure from any Samsung phone on Android 15 or 16 for RAM freed by disabling packages, by Game Booster or by RAM Plus under one very large process.

## Freeing RAM held by everything else

### Takeaway
After the app's own sweep, what is left outside the game is mostly system processes the kernel has already squeezed into zram; stopping the three large optional ones is worth about 0.5–0.8 GB, and no community report I found gives a measured figure for a Samsung phone.

### Cited Findings
- The sweep at Play freed 746 MB on this phone, and no stopped app came back during the run — [F7] `F7 mem free`, `F7 mem watch`.
- Since Android 14 an app cannot end other apps' processes; the app uses the shell's rights through Shizuku — [doc] `/home/user/Compiler/kit/xbox-series/MEMORY.md` section 2.
- Android 16's `am` has `compact {some|full} <PROCESS>` ("some: execute file compaction. full: execute anon + file compaction"), `compact system` ("a full system compaction"), `compact native {some|full} <pid>`, `send-trim-memory <PROCESS> [HIDDEN|RUNNING_MODERATE|BACKGROUND|RUNNING_LOW|MODERATE|RUNNING_CRITICAL|COMPLETE]`, `memory-factor set <NORMAL|MODERATE|LOW|CRITICAL>` with `show` and `reset`, and `freeze`/`unfreeze <PROCESS>` — [ActivityManagerShellCommand.java, android16-release](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/services/core/java/com/android/server/am/ActivityManagerShellCommand.java).
- The F7 app declares `android:appCategory="game"` — [doc] `/home/user/Compiler/kit/gamenative/patches/0002-Declare-Samsung-s-Performance-SDK-library-for-Samsun.patch`.
- Samsung's support pages say Priority mode closes background apps and blocks calls and notifications, and that Game Booster closes background apps when memory runs out — search summary only (pages not read): [Samsung, Priority mode](https://www.samsung.com/au/support/apps-services/priority-mode-game-booster/); [Samsung US, Gaming Hub](https://samsung.com/us/support/answer/ans10002536).
- A Samsung community post (31 Oct 2025, a 12 GB tablet the poster does not name, One UI 8) reports "out of memory" messages after the update and that stripping apps and services restored it; no figures — [report] [Samsung US Community](https://community.samsung.com/us/conversations/tablets/One-UI8-Out-of-Memory-on-a-12GB-Tablet-really-Samsung/us_3396381).
- General press advice (BGR, 3 Jun 2026) is to turn RAM Plus off on phones with 12 GB or more; it concerns app switching and gives no measurement — [BGR](https://www.bgr.com/2183496/disable-ram-plus-expansion-on-android/).
- Other devices in the repository's own records: a 12 GB AYN Thor (Android 13) lost 7 of 7 sessions to lmkd with about 3.8 GB still available, and closing all other apps plus a 4 GB swap file did not help — [other] `/home/user/Compiler/research/fps/06-memory-and-platform-stability.md` line 169. A 16 GB AYN Thor had Banana Native's Prepare killed by lmkd at 3.4–4.8 GB with about 12 GB free — [report] [Banana Native #888, 9 Dec 2026](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/888) (from the pool digest; issue page not read).
- A Bannerlator issue reports GTA V crashing at random on a 16 GB device, cause unknown — search summary only: [Bannerlator #134](https://github.com/The412Banner/Bannerlator/issues/134).

### Inferences
- Ceiling for this lever [inferred from F7]: all non-game pages in zram were about 4.2 GB, about 1.7 GB of RAM at 2.5 to 1, and most of that belongs to processes that cannot be stopped (`system_server`, the system UI, GMS, the launcher, Wine's own helpers). The three optional packages are the reachable part: 0.5–0.8 GB.
- `pm uninstall --user 0` gives no more RAM than `pm disable-user` and is harder to undo; disable is enough [inferred].
- A second user, Secure Folder or Maintenance mode cannot help: the game and its 100 GB live in the owner's profile, and the owner's system processes keep running under any other profile [inferred from how Android users work; not tested].
- The Light performance profile limits CPU speed and frees no memory; it would slow FEX [inferred; Samsung's description not re-read today].
- Developer options › Background process limit would hold cached apps down for a whole session, the same RAM as the sweep but without re-runs [inferred; a stock Android option, not read on One UI 8 today].
- Edge panels, the cover screen and resolution are tens of MB at most next to an 8 GB process; I found no figure and would not spend a run on them [inferred].

### Gaps
- No Reddit or GitHub report with numbers for Winlator, GameNative, GameHub or Eden on a Samsung phone: the search engines returned none, and Reddit could not be read from this session.
- Whether Android Auto can be disabled on One UI 8 without side effects for the owner is their call; its 677 MB is the largest optional holder in the log.
- Whether One UI 8 has app compaction on (`device_config get activity_manager use_compaction`) is unread, so lever 6 may print "Finished" and do nothing.

## Swap behaviour without root

### Takeaway
The shell can change none of the kernel's swap settings; the only swap-related switches it reaches are the MGLRU on/off flag and lmkd's experiment flags, and neither adds memory. RAM Plus on this kernel family is write-back to a file on storage, but only a process with `CAP_SYS_NICE` can ask for it, it covers only private anonymous memory already in zram, and nothing shows it being used on a foreground game.

### Cited Findings
- Android 16 lets adb write `device_config` flags only in allowlisted namespaces; the allowlist of prefixes includes `activity_manager`, `activity_manager_native_boot`, `lmkd_native`, `mglru_native`, `runtime_native` and `game_overlay` — [WritableNamespacePrefixes.java, android16-release](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/android16-release/packages/SettingsProvider/src/com/android/providers/settings/WritableNamespacePrefixes.java).
- AOSP's `init.rc` writes `/sys/kernel/mm/lru_gen/enabled` (0, 1, 3, 5 or 7) when `persist.device_config.mglru_native.lru_gen_config` becomes `none`, `core`, `core_and_mm_walk`, `core_and_nonleaf_young` or `all`; it sets `vm.overcommit_memory` to 1 and the memory-lock limit to 64 KB; system_server reaches `extra_free_kbytes` only through an init property — [init.rc, android16-release](https://android.googlesource.com/platform/system/core/+/refs/heads/android16-release/rootdir/init.rc).
- AOSP's lmkd reads each tunable as `persist.device_config.lmkd_native.<name>` over `ro.lmk.<name>` (`thrashing_limit`, `thrashing_limit_critical`, `swap_free_low_percentage`, `swap_util_max`, `psi_complete_stall_ms`, `kill_heaviest_task`, `filecache_min_kb`, `direct_reclaim_threshold_ms` and others) — [lmkd.cpp, android16-release](https://android.googlesource.com/platform/system/memory/lmkd/+/refs/heads/android16-release/lmkd.cpp).
- The shell domain may read `/proc/meminfo`, `/proc/vmstat` and `/proc/zoneinfo`; untrusted apps are denied `/proc/vmstat`, `/proc/zoneinfo` and `/proc/swaps` — [shell.te](https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/android16-release/private/shell.te); [untrusted_app_all.te](https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/android16-release/private/untrusted_app_all.te); [app_neverallows.te](https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/android16-release/private/app_neverallows.te).
- Shell cannot change zram, `swappiness`, the watermarks or another app's `oom_score_adj` — [doc] `/home/user/Compiler/chain-inbox/2026-12-15-wrapper-loader-console/README.md` WLD116.
- Samsung's kernel for the same chip (Galaxy S25+, commit `72b1dfeb`; the Fold 7's own package is unread): `config ZRAM_EXT`, `depends on ZRAM_WRITEBACK && SEC_MM`, default y, "This feature supports RAM Plus"; `ZRAM_PERF_STAT`: "read/write performance of RAM Plus will be shown via /sys/block/zram0/perf_stat" — [doc] [other] [zram Kconfig](https://github.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/raw/72b1dfeb1fcfe4271b17292ba7f1657254abe42a/kernel_platform/msm-kernel/drivers/block/zram/Kconfig).
- The same source, `madvise.c`: write-back is asked for through `process_madvise` with Samsung's own advice values `MADV_WRITEBACK` and `MADV_PREFETCH`; the hook requires `capable(CAP_SYS_NICE)` in every case, the caller's own process included; it walks only anonymous mappings (`if (!vma_is_anonymous(vma)) return 0;`), only pages already in swap, and skips a swap entry shared by more than one user — [doc] [other] [madvise.c](https://github.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/raw/72b1dfeb1fcfe4271b17292ba7f1657254abe42a/kernel_platform/msm-kernel/drivers/block/zram/madvise.c).
- The same source, `zram_ext.c`: the backing store is a loop device over a file, allocated 2 MB at a time with `fallocate(FALLOC_FL_KEEP_SIZE)`; write-back stops when free storage is under the larger of 1 GB and twice the reserved blocks, when the write-back limit is used up, when the backing device is full, and while `am_app_launch` is set; only slots flagged idle are written; objects are written compressed; a per-process report prints `Writeback:`, `Same:` and `Huge:` in kB — [doc] [other] [zram_ext.c](https://github.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/raw/72b1dfeb1fcfe4271b17292ba7f1657254abe42a/kernel_platform/msm-kernel/drivers/block/zram/zram_ext.c).
- The same source also makes `MADV_PAGEOUT` fail with `EBUSY` during an app launch or when the process's map lock is contended (`zram_madvise_pageout_bypass`) — [doc] [other] `madvise.c`, same link.
- SamMobile (30 Apr 2025) found RAM Plus to be zram with no change in free storage whatever the setting, and that off does not end zram — [report] [SamMobile](https://www.sammobile.com/news/samsung-ram-plus-does-not-work-the-way-you-think/). Samsung's own source above contradicts "never uses storage".
- Leaks of May 2025 say One UI 8 adds a 12 GB RAM Plus option above the earlier 8 GB — search summary only: [SamMobile](https://www.sammobile.com/news/one-ui-8-will-raise-the-samsung-ram-plus-limit-above-8gb); [9to5Google](https://9to5google.com/2025/05/02/one-ui-increases-ram-plus/).
- Google's own per-process write-back (Android 17 QPR2 and later) admits only frozen, cached processes that host an activity, hold under 300 MB of swap and no more than 60 KB of GPU memory, 600 s after compaction — [AOSP, Per-process ZRAM writeback](https://source.android.com/docs/core/perf/zram-writeback).
- zram can cap its own RAM (`mem_limit`), write idle or incompressible pages to a backing device and report it in `bd_stat` — [kernel zram documentation](https://docs.kernel.org/admin-guide/blockdev/zram.html).

### Inferences
- SamMobile and the kernel source agree once the file is allocated lazily: `FALLOC_FL_KEEP_SIZE` in 2 MB steps means free storage does not move when the setting changes, only when pages are written [inferred from `zram_ext.c`].
- An app or the shell cannot trigger RAM Plus write-back for the game: neither has `CAP_SYS_NICE` [inferred from `madvise.c`; Android gives apps and the shell no such capability].
- Samsung's caller most likely targets background apps, as Google's design does, and the idle-only rule fits that: a foreground game's swapped pages are re-read within seconds (300 MB/s in this run), so few stay idle [inferred; Samsung's user-space policy is not public].
- Wine's file-less shared memory (`memfd`) is not anonymous in the kernel's sense, so Samsung's write-back would skip it even if it ran; private `VirtualAlloc` memory would qualify [inferred from `vma_is_anonymous`].
- Best RAM Plus size for one huge foreground process [inferred]: the largest, as an A/B. Swap never came close to full here (9.7 of 20.5 GB), so a larger total changes nothing by itself; the only path to a gain is write-back, and a larger backing file allows more of it. Off cannot help and may bring Android's "swap low" kills forward (chain D10.55: off moved only the zram target on a Galaxy S25 Ultra, One UI 7).
- lmkd flags are not worth a run: Samsung's lmkd on this phone reads `ro.slmk.*` [F7], so the AOSP names may be ignored; and lmkd is not what kills the game. Lowering its thresholds would only let it kill the foreground game sooner [inferred].

### Gaps
- Whether this phone writes any page back (`bd_stat`), and whether the game's pages are among them (`Writeback:` in its `smaps_rollup`): unread; both are one-line reads.
- Which proc file carries Samsung's `Writeback:` line (`smaps`, `smaps_rollup` or another) I did not confirm; the hook that prints it is registered outside the part of `zram_ext.c` I read.
- Whether Samsung's `init` keeps AOSP's MGLRU trigger, whether MGLRU is on, and the value of `min_ttl_ms`: unread.
- The zram compression algorithm on this phone is unread; the shell cannot change it either way.

## Paging under the process's own control

### Takeaway
An untrusted app on Android 16 may use `madvise` on itself (`MADV_PAGEOUT`, `MADV_COLD`, `MADV_FREE`), file-backed shared mappings, memfd and, by policy, a user-mode-only userfaultfd; it may not lock more than 64 KB. Only a file-backed mapping (or freeing) returns more RAM than zram does; `MADV_PAGEOUT` on anonymous memory only moves the same cost earlier.

### Cited Findings
- `MADV_PAGEOUT` (Linux 5.4): "Reclaim a given range of pages… If a page is anonymous, it will be swapped out. If a page is file-backed and dirty, it will be written back to the backing storage." `MADV_COLD` (5.4) deactivates pages so they are reclaimed first and is non-destructive. `MADV_FREE` works only on private anonymous pages; the kernel may free them at any time until they are written again. Both `MADV_COLD` and `MADV_PAGEOUT` fail on locked or `VM_PFNMAP` ranges — [madvise(2)](https://man7.org/linux/man-pages/man2/madvise.2.html).
- `MADV_DONTNEED` on a shared file mapping drops the pages from the process and repopulates them from the file on the next access — [madvise(2)](https://man7.org/linux/man-pages/man2/madvise.2.html).
- Every Android process starts with a memory-lock limit of 64 KB (`setrlimit memlock 65536 65536`) — [init.rc, android16-release](https://android.googlesource.com/platform/system/core/+/refs/heads/android16-release/rootdir/init.rc).
- SELinux: the `app_domain` macro, applied to every app domain, includes `userfaultfd_use($1)`, which allows the domain to create, read and ioctl its own userfaultfd; untrusted apps are denied only anonymous inodes that carry no such type transition — [te_macros, android16-release](https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/android16-release/public/te_macros); [app_neverallows.te](https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/android16-release/private/app_neverallows.te).
- Kernel side: with `vm.unprivileged_userfaultfd` at its default 0, a process without `CAP_SYS_PTRACE` must pass `UFFD_USER_MODE_ONLY`, which traps page faults from user mode only; missing-page registration covers anonymous and shmem memory (memfd included) — [kernel userfaultfd documentation](https://docs.kernel.org/admin-guide/mm/userfaultfd.html); [vm sysctl documentation](https://docs.kernel.org/admin-guide/sysctl/vm.html).
- The userfaultfd policy was added in 2020 for ART's heap compaction — search summary only: [sepolicy change, OmniROM mirror](https://gerrit.omnirom.org/plugins/gitiles/android_system_sepolicy/+/06edcd8250a249192981c7fbeea196249394b9ad%5E%21).
- Apps get their own tmpfs type for memfd and ashmem regions, with the ashmem ioctls allowed — [te_macros](https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/android16-release/public/te_macros).
- Android sets `vm.overcommit_memory` to 1 — [init.rc](https://android.googlesource.com/platform/system/core/+/refs/heads/android16-release/rootdir/init.rc).
- All domains may read the transparent-huge-page mode in sysfs; Samsung's kernel has a 2 MB huge-page pool for "THP anon, ION, and GPU memory" — [domain.te](https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/android16-release/private/domain.te); [doc] [other] [sec_mm Kconfig](https://github.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/raw/72b1dfeb1fcfe4271b17292ba7f1657254abe42a/kernel_platform/msm-kernel/mm/sec_mm/Kconfig).
- Precedent in our tree: until F7 Wine patch 0016 every piece of shared memory with no file behind it was a `tmpmap` file in the container, on storage; the patch moved it into memory (`memfd`) — [doc] `/home/user/Compiler/kit/wine/README.md` patch 0016. This run's summary: "4500 MB of shared memory with no file, in 3 piece(s)… kept in memory by F7 Wine 7019 and later" — [F7] `ai-summary.md` section 1.
- Wine's `VirtualAlloc` memory is anonymous private memory, and a decommit maps fresh pages over the range — [doc] inbox WLD113.
- This phone's kernel (6.6) lacks userfaultfd's asynchronous write protection with `PAGEMAP_SCAN` (Linux 6.7) — [doc] `/home/user/Compiler/kit/wine/README.md` patch 0036.

### Inferences
- What each call is worth for the game [inferred from the cited semantics and the 2.5 to 1 ratio]:
  - `MADV_PAGEOUT` on its own anonymous memory: 0 MB net over what the kernel does anyway; it moves the compression out of the allocation path (the 900 waits a second), so it suits a known-cold region right after a load. It can return `EBUSY` on this kernel family.
  - `MADV_COLD`: 0 MB; it tells the kernel which pages to take first, which cuts wrong guesses and so swap-ins.
  - `MADV_FREE`/`MADV_DONTNEED`/decommit on rebuildable memory: 100 % of the range, against 60 % for swapping it.
  - File-backed `MAP_SHARED` plus `MADV_PAGEOUT` or plain reclaim: 100 % of the range once written, against 60 %; this is lever 1.
  - `mlock`, `mlockall(MCL_ONFAULT)`: unusable, 64 KB.
  - `MAP_NORESERVE`: no effect, since Android never refuses commit; memfd and ashmem: shmem, swapped to zram like anonymous memory, no gain; unpinned ashmem is a discardable cache, the same class as `MADV_FREE`.
  - Transparent huge pages: no RAM, more of it at risk per swap; not for a thrashing process.
- Lever 1's costs, to be weighed before building it [inferred]: (1) dirty file pages are written to flash on a timer whether memory is short or not, and an app cannot change the kernel's dirty-page settings; at this run's churn that is a large, hot write stream; (2) a page fault on a file page is a storage read, one at a time per faulting thread, slower than a zram decompress; (3) Android's killer measures thrashing as file re-reads against the file cache's size, so a storage-backed game shows up where a zram-thrashing one does not, though a multi-GB file mapping also enlarges the base it is measured against; (4) decommit must become a hole punch, and `MEM_RESET` a `MADV_REMOVE`; (5) so use it only for large regions that are written once and read rarely: the runner's own copies of title memory (650 MB) and its streamed-page arena, not the heap.
- The simplest form of lever 1 needs no Wine change: the runner creates those regions with `CreateFileMapping` on a real file in the container, which Wine maps `MAP_SHARED` from storage [inferred from how Wine maps file sections; untested]. A second form is a size threshold in F7 Wine that sends very large file-less sections back to `tmpmap` files, the pre-0016 behaviour, behind a variable.
- User-space paging with userfaultfd is allowed by policy but a poor fit: with `UFFD_USER_MODE_ONLY` a system call that touches a missing page in the range fails instead of waiting, and x86 code under FEX and Wine passes game pointers to system calls constantly; the single-copy plan also has the GPU driver pin the game's pages from kernel mode (WLD110). Its gain would equal lever 1's at far greater effort [inferred].
- Who uses which [from general knowledge, not re-read today]: LMDB maps its database file shared and lets the kernel page it; Chrome's discardable memory began as unpinned ashmem on Android and moved to `MADV_FREE`; ART's concurrent compacting collector uses userfaultfd for compaction, not for paging; QEMU post-copy migration and Firecracker use it to fetch pages from elsewhere.

### Gaps
- Whether Samsung's SELinux policy keeps AOSP's userfaultfd rule for third-party apps, and the phone's `vm.unprivileged_userfaultfd`, are unread (a test program settles both in a second).
- No figure for this phone's storage read speed under page faults, nor for the dirty write-back volume a storage-backed region would cause; both need a probe before lever 1 is built.
- Whether Wine at our base maps `MEM_RESET` to any `madvise` I did not read.
- Whether the Android common kernel 6.6 carries `UFFDIO_MOVE` (mainline 6.8) I did not read.

## Avoiding the kill and the stall

### Takeaway
The game cannot protect itself from the kernel's killer: a process can only raise its own `oom_score_adj`, and the largest process is chosen. What an app can do is keep the phone out of the state that calls the killer, by reading pressure (through the shell: `/proc/vmstat`; by itself: `/proc/meminfo` and its own fault counts) and slowing its own allocation.

### Cited Findings
- `oom_score_adj` runs from -1000 to +1000 and is added to a score based on the task's memory and swap use; "The value of /proc/<pid>/oom_score_adj may be reduced no lower than the last value set by a CAP_SYS_RESOURCE process" — [kernel /proc documentation](https://docs.kernel.org/filesystems/proc.html).
- Every domain may write its own `/proc/self` files — [domain.te](https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/android16-release/private/domain.te) (`allow domain self:{ fifo_file file } rw_file_perms`).
- With `oom_kill_allocating_task` at its default 0 the kernel scans all tasks and picks by that score — [vm sysctl documentation](https://docs.kernel.org/admin-guide/sysctl/vm.html).
- AOSP lmkd's kill reasons: swap low and thrashing; a watermark breached with swap low; a watermark breached with swap utilisation high; a watermark breached and thrashing; direct reclaim and thrashing; stuck in direct reclaim; PSI complete stall. Its thrashing figure is file re-faults (`workingset_refault_file`) as a percentage of the file cache at the start of the window; perceptible apps are spared unless thrashing passes `thrashing_limit_critical` (default three times the limit) or the stall is critical — [lmkd.cpp, android16-release](https://android.googlesource.com/platform/system/memory/lmkd/+/refs/heads/android16-release/lmkd.cpp).
- The multi-gen LRU has a thrashing guard: "Users can write N to min_ttl_ms to prevent the working set of N milliseconds from getting evicted. The OOM killer is triggered if this working set cannot be kept in memory." Default 0, disabled — [kernel multi-gen LRU documentation](https://docs.kernel.org/admin-guide/mm/multigen_lru.html).
- PSI: `/proc/pressure/memory` gives `some` and `full` stall shares; unprivileged users may register triggers with a window that is a multiple of 2 s — [kernel PSI documentation](https://docs.kernel.org/accounting/psi.html).
- Samsung's `SEC_MM` module prints "system memory status and process lists… in kernel log when the device goes low on file cache" — [doc] [other] [sec_mm Kconfig](https://github.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q/raw/72b1dfeb1fcfe4271b17292ba7f1657254abe42a/kernel_platform/msm-kernel/mm/sec_mm/Kconfig).
- In this run files were re-read at 68 MB/s against a file cache of 118 MB at 488 s, 41 GB in the session — [F7] `F7 mem low`.
- Android 17's memory limiter throttles a process from 90 % of its limit before it kills (10,240 MiB for the 16 GB tier on the later base) — [doc] chain D7.29; `/home/user/Compiler/research/fps/06-memory-and-platform-stability.md` section 2.
- An earlier run on this phone was ended by the map-count limit (65,530), not memory, and the brake paused the game three times in it — [F7] [doc] `/home/user/Compiler/kit/gamenative/README.md` line 235.

### Inferences
- Why the kernel's killer fires with 10 GB of swap free [inferred; the kernel log of the kill would confirm or refute it]: free swap is not free RAM. Each page sent to zram returns only 60 % of itself, and zram must itself allocate memory to store it; with GPU memory pinned, zram at 4 GB and a file cache of about 100 MB, almost everything left is pages in active use. When an allocation's reclaim attempts make no progress the kernel calls its killer whatever the swap figure. Two other causes are possible and cheap to rule out: a non-zero `min_ttl_ms`, and a failed multi-page (order above 0) allocation from the GPU driver or page tables.
- Raising a helper's `oom_score_adj` (Wine's `explorer.exe`, `winedevice.exe`) would make the kernel take a 50 MB helper first; that buys one more round and frees nothing, so it is not a lever. Lowering the game's is impossible without `CAP_SYS_RESOURCE` [inferred from the kernel text above].
- `largeHeap` raises only the Java heap and the game's memory is native; pointer tagging (`allowNativeHeapPointerTagging`) and memory tagging change no memory use here, and this CPU has no MTE (STATE.md); scudo's quarantine is off in Android's default configuration [the first and last from general knowledge, not re-read today].
- A foreground service or Game mode does not change who the kernel kills; they affect lmkd's ordering only, and the game is already the foreground app [inferred from lmkd.cpp].
- Signals for back-pressure [inferred]: with Shizuku, `/proc/vmstat` (`pswpin`, `pswpout`, `allocstall_*`, `workingset_refault_*`), which the app already samples; without it, `/proc/meminfo` and the process's own major-fault count (`getrusage`, `/proc/self/stat`). Whether an app can open `/proc/pressure/memory` on this phone is untested; I found no allow rule for apps in the two policy files I read.
- A brake keyed on available memory misses this failure: the kernel held available at 600–800 MB for six minutes while it thrashed. Swap-in rate or waits per second rose long before the kill (21 MB/s in at 151 s, 300 at 488 s) and are the better trigger [inferred from F7].
- lmkd came close to seeing this run: 68 MB/s of file re-reads against a 118 MB file cache is about 58 % a second, under its 100 % default limit [inferred; assumes AOSP's one-second window and defaults, and Samsung's lmkd may differ].

### Gaps
- The kernel log of this kill was not captured; `adb bugreport` after the next one would settle the cause.
- How Android sets `oom_score_adj` on Wine's child processes (the phantom-process list) I did not read.
- Who else throttles allocation on memory pressure in a game or emulator: I found no project to cite.

## What the Steam Deck's tuning teaches

### Takeaway
CryoUtilities' main gain comes from giving a 16 GB shared-memory machine real swap on storage and then telling the kernel to use it last; the phone's swap is compressed RAM, so the lesson that transfers is "put cold pages on storage", which without root only our own code (lever 1) or Samsung's write-back can do.

### Cited Findings
- CryoUtilities' changes and its reasons: a larger swap file on storage to "significantly reduce memory pressure… allowing for VRAM to inflate a bit more" and to prevent "bulk evictions"; swappiness 1 (the Deck's default is 100) so swap is used "only at the very last second"; transparent huge pages `always` and shared-memory huge pages `advise`; `compaction_proactiveness` 0; huge-page defragmentation 0; `page_lock_unfairness` 1. Each is a root write to `/proc/sys/vm` or `/sys/kernel/mm` — [CryoUtilities, tweak explanation](https://github.com/CryoByte33/steam-deck-utilities/blob/main/docs/tweak-explanation.md) (undated).
- The kernel's own advice: for in-memory swap such as zram, swappiness above 100 can be right, because swap I/O is cheaper than file I/O — [vm sysctl documentation](https://docs.kernel.org/admin-guide/sysctl/vm.html).

### Inferences
- The Deck's swap file costs no RAM per page; the phone's zram costs 40 %. So "more swap" on the phone (a larger RAM Plus without write-back) does not reduce pressure the way it does on the Deck [inferred].
- Android equivalents without root: swap on storage → lever 1 or RAM Plus write-back; swappiness 1 ("keep the game in RAM") → none, and `mlock` is capped at 64 KB, so the only way is not to exceed RAM (honest budgets, lever 4); huge pages, compaction and page-lock settings → none from the shell [inferred from the sections above].
- The Deck doc's other point holds here too: spreading eviction over time prevents latency spikes, which is what levers 4 and 6 do [inferred].

### Gaps
- CryoUtilities publishes no per-tweak memory figure in the page I read; I found no measurement of zram against a swap file on the Deck.

## Does updating to One UI 8.5 or One UI 9 / Android 17 change any of this

### Takeaway
Nothing in an update adds usable memory for a foreground game, and Android 17 can add a per-app memory limit; the standing decision not to update is unaffected.

### Cited Findings
- Android 17 adds a memory management daemon (`mmd`) that sets up zram (default size 50 % of RAM), recompresses idle pages with a second algorithm and writes idle pages (20 hours or more untouched) to storage, on a schedule that requires the device to be idle; a manufacturer must enable it (`mmd.zram.enabled` defaults to false) — [AOSP, Memory management daemon](https://source.android.com/docs/core/perf/mmd).
- Per-process write-back arrives with Android 17 QPR2 and excludes any process with more than 60 KB of GPU memory or 300 MB of swap, and any process that is not frozen — [AOSP, Per-process ZRAM writeback](https://source.android.com/docs/core/perf/zram-writeback).
- Android 17's memory limiter: per process on One UI 9's base and only if Samsung ships its configuration; 10,240 MiB for the 16 GB tier with throttling from 90 % on the later base — [doc] chain D7.29.
- Samsung lists Android 17 firmware (`F966U1UESECZK2`) for the SM-F966U1 — [vendor] `/home/user/Compiler/research/pool/DIGEST.md` lines 1147–1149 (pool run of 14 Dec 2026).
- One UI 8.5's official rollout began on 6 May (2026) — search summary only (the page title; not read): [Samsung Newsroom Australia](https://news.samsung.com/au/samsungs-one-ui-8-5-official-rollout-starts-may-6).
- The phone's kernel is 6.6 with 4 KB pages — `/home/user/Compiler/research/STATE.md`, "From the firmware".

### Inferences
- The game's own memory was 8.0 GB of RAM plus swap in this run; under a 10,240 MiB limit that counts both, with throttling from 9,216 MiB, it would run near the line. An update adds a risk, not headroom [inferred from D7.29 and F7; GPU memory may or may not be counted].
- Google's write-back design confirms the direction of Samsung's: storage write-back is for frozen background apps, never the foreground one [inferred from the AOSP page].
- 16 KB pages do not come to a phone that shipped with a 4 KB kernel, and a larger page would raise, not lower, memory use [inferred].
- I found no new app-facing memory API that helps: nothing named an ADPF memory hint turned up, and `ApplicationStartInfo`/`ProfilingManager` report, they do not grant memory [inferred from absence in what I read; not an exhaustive check].

### Gaps
- No One UI 8.5 or One UI 9 changelog entry on RAM Plus, zram size or memory management was found; a Samsung community thread on RAM Plus under One UI 8.5 exists but only its title was returned.
- Whether Samsung adopts `mmd` or keeps its own `ZRAM_EXT` in One UI 9 is unknown.
- android.googlesource.com and the kernel mirror on GitHub were readable only through the research server, not from this session's shell, so each file above was read in excerpts chosen by a search phrase, not whole.
