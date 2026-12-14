# Report 15: the "Gameplay Mode" task, checked and carried out (14 December 2026)

A task spec asked for a Gameplay Mode in the GameNative F7 app and in F7 Wine: six "container gaps" to close (storage, FEX per-program files, video-memory caps, LRZ, frame pacing, core pinning). This report checks each claim at its source (the chain, the source pool, the chain inbox, GameNative's, FEX's, DXVK's, VKD3D-Proton's and Android's own code), says what was built, and says what was left out and why.

Labels as everywhere: [F7] this phone's own logs, [doc] source code or documentation read on 14 Dec, [inferred], [lead]. Where each was read: [sources.md](sources.md). Staged for the chain: [chain-inbox/2026-12-14-gameplay-mode](../../chain-inbox/2026-12-14-gameplay-mode/README.md).

## The result first

- **Of the six gaps, two are real, one is half real, three are not gaps on this phone.**
- **Real: nobody could see how a program really runs.** Which code type it is, which FEX file it read, what TSO and Multiblock ended up as, what the driver and pacing variables were. Built: **F7 Wine patch 0013** writes all of it to the event log at every program start, and `f7 winediag analyze` turns it into plain findings. This is the spec's Part 2, widened.
- **Real: LRZ is forced off on every "gen8" Turnip and no setting can undo it.** Built: **GameNative F7 patch 0007**. The container variable `F7_TURNIP_LRZ=on` keeps LRZ on; without it nothing changes. The spec's wish, LRZ on by default, is not followed: GameNative's default driver here (V30) lacks Mesa's LRZ fix of 4 Nov (chain D17.41), so on is an A/B arm, not a default.
- **Half real: the relaxed FEX preset.** It already exists (FEXCore Preset **Performance**), GameNative already writes strict per-program files for the launcher helpers, and the spec's "Half-Barrier Safe" preset is the same as its "Fast Relaxed" one. What was missing is a way to tell whether a game can run relaxed safely. Built: `f7 classify` now reports **volatile metadata**, the table a Windows program carries that lets FEX relax memory ordering only where it is safe, with TSO left on.
- **Not gaps here:**
  - `WINEFSYNC=1` can never turn on in GameNative's Wine: fsync is compiled out on Android, and ntsync is tried first anyway.
  - `VKD3D_FRAME_RATE`, `DXVK_FRAME_RATE` and (under Gamescope) `MESA_VK_WSI_PRESENT_MODE` are removed by GameNative before launch. The cap is GameNative's own FPS limiter, which already paces on the panel's grid.
  - DXVK's `dxgi.maxDeviceMemory` does not cap the budget a game is told, only the adapter's description. GameNative's own **Max Device Memory** already changes what both Direct3D 11 and 12 games see. The phone's probe read a 4,805 MB budget with no cap at all [F7] (chain D14.15).
  - Games already install to the app's own storage, and GameNative's **Add custom game** already copies, verifies and deletes the source.
- **Not built, on purpose:** the thread-role core scheduler and the cross-process ADPF session. GameNative already pins without root; whether more pinning helps is unmeasured, and the spec's core masks assume little cores this chip does not have. One finding moves the chain: Android 16's own code allows a hint session over threads of other processes of the same app, which **contradicts chain D4.11**.
- **Nothing here has run on the phone, and no package or APK holds it yet.** Patch 0013's file compiles without a warning with the workflow's own toolchain for all three targets; the whole Wine build is a manual workflow run (one to three hours), not started. Patch 0007's rule and its six tests were compiled and run here; its few lines in the launch screen were not, as the app's build is manual too.

## The six gaps, one by one

| # | The spec says | What the sources say | Verdict |
|---|---|---|---|
| 1 | Games run from Download over slow FUSE; add an internal staging import and a warning | GameNative installs to its own storage by default, and **Add custom game** moves a picked folder there file by file (copy, verify, delete the source) [doc]. The kit's `f7 import` stages a folder for exactly that. FUSE passthrough for reads and writes has existed since Android 12 [doc] | Already there. Nothing built |
| 2 | Write `AppConfig/<ExactExe>.json` per program; presets Fast Relaxed, Half-Barrier Safe, Strict TSO; keep `FEX_*` out of the environment | GameNative 1.4.1 already moves TSO, Multiblock and the rest out of the environment into the container's `.fex-emu/Config.json` so per-program files win, and writes strict files for seven launcher helpers [doc]. Fast Relaxed is preset Performance. Half-Barrier does nothing with TSO off [doc]. File names are matched without regard to case [doc] | Mostly there; the presets are wrong. Built: the inspector and the log |
| 3 | `DXVK_CONFIG=""` lets games see 16 GB; cap at 4,096 MB with `dxgi.maxDeviceMemory` | The probe saw 11,327 MB and a 4,805 MB budget, not 16 GB [F7]. The DXVK options clamp the adapter description only; the budget comes from the driver's heap [doc]. A Direct3D 12 container gets no DXVK variables at all [doc] | Wrong lever. Nothing built |
| 4 | Stop forcing `nolrz`; default `TU_DEBUG=noconform` | True that it is forced on "gen8" names and cannot be undone [doc] (chain L17.2). But V30 lacks Mesa's 4 Nov LRZ fix [doc] | Real. Built as a choice (0007), default unchanged |
| 5 | Set FIFO with `MESA_VK_WSI_PRESENT_MODE` and `VKD3D_SWAPCHAIN_PRESENT_MODE`; cap with `VKD3D_FRAME_RATE` / `DXVK_FRAME_RATE` | GameNative removes both frame-rate variables, and under Gamescope the Mesa one [doc] (chain D17.8). `VKD3D_SWAPCHAIN_PRESENT_MODE` is real, in VKD3D 3.1 and later, and is not removed [doc] | Two of three do nothing. One new A/B arm |
| 6 | `WINEFSYNC=1`; pin threads by role; an ADPF session | fsync cannot turn on (compiled out on Android) [doc]. GameNative pins wineserver, services and the game already, without root [doc]. The chip has no little cores [F7] | Not a gap. Nothing built |

## 1. Storage (spec 1.1)

- **Where games live.** Steam games default to the app's own folder on the internal f2fs volume, not to Download [doc]. A custom game picked with **Add custom game** is moved into GameNative's import folder by `CustomGameImporter`: each file is copied, its copy verified, then the source deleted [doc]. That is the spec's "staging import", already shipped.
- **External drives.** GameNative has a fast path of its own for `/storage/<uuid>` drives (`fastExternalLoadingActive`) [doc]; 1.4.2 adds USB-drive installs on Samsung phones (STATE item 12).
- **The FUSE claim.** Android has passed file reads and writes straight through FUSE since Android 12 [doc]; this phone's kernel is 6.6 [doc] (report 13). Opening and listing files still go through the media provider, so a game with many small files loads slower from Download than from the app's storage [inferred]. No figure exists for this phone.
- **What to do.** Keep games in GameNative's storage (the default). From the Chromebook, `python3 kit/f7.py import FOLDER` stages a PC game in Download/F7Import; then in GameNative, **Add custom game**, pick that folder, and let it move the files.
- **The leftover-archive scan** is a file manager's job (My Files › Analyse storage). Not built.

## 2. FEX per-program settings (spec 1.2)

**What GameNative 1.4.1 already does** [doc]:

- Its launch code takes the FEX settings that a per-program file must be able to overrule (TSO, Multiblock, the vector and memcpy TSO switches, half barrier, the x87 mode) out of the environment and writes them into the container's `.fex-emu/Config.json`. FEX's order is: defaults, then `Config.json`, then `AppConfig/<program>.json`, then `FEX_*` variables, so anything left in the environment would beat every file.
- It writes a strict `AppConfig` file for `RockstarService.exe`, `RockstarSteamHelper.exe`, `SocialClubHelper.exe`, `UplayWebCore.exe`, `steamservice.exe`, `steamwebhelper.exe` and `steam.exe`.
- It removes `FEX_ENABLECODECACHINGWIP` unless code-map upload is on.

**The spec's three presets against FEX's own descriptions** [doc] (FEX main `5c82a4d`, 13 Dec):

| Spec preset | What it sets | What FEX says | Verdict |
|---|---|---|---|
| Fast Relaxed (default) | TSO off, Multiblock 1, SMCChecks "0", EnableCodeCachingWIP "1" | TSO off: "Highly likely to break any multithreaded application if disabled". SMCChecks `none` stops FEX noticing code that rewrites itself, which copy protection does. The code cache is off by default upstream and GameNative ties it to its upload switch | It is GameNative's preset **Performance** plus two unsafe extras. Not a default: the launcher needs exact ordering [F7] (chain D8.17, C8.5) and the decision is Intermediate for play (C7.3) |
| Half-Barrier Safe | TSO off, HalfBarrierTSOEnabled 1 | Half barrier applies "when TSO emulation is enabled" and "can be dangerous" | Same as Fast Relaxed: with TSO off the switch does nothing. And on is the *less* exact mode, so "safe" points the wrong way |
| Strict TSO | TSO on | | GameNative's **Intermediate** (TSO 1, half barrier 1, Multiblock 1) or **Compatibility** |

**The "exact case" file name** is not needed: FEX's Windows build opens its config files case-insensitively [doc].

**The safe relaxed route: volatile metadata.** A Windows x64 program built with a recent MSVC carries a table of the few instructions that touch memory shared between threads. FEX reads it (`VolatileMetadata`, on by default) and keeps exact ordering only there [doc]. For such a program, TSO on costs much less than the spec assumes, and turning TSO off gains little [inferred]. Whether GTA V's programs carry it is unread: it needs the files, which never enter this repository.

**Built:**

- `python3 kit/f7.py classify FILE.exe` now prints `volatile_metadata`: the number of instructions and ranges, `False` for none.
- F7 Wine patch 0013 logs, for every program start, `pe_arch` (x86_64, arm64ec, arm64, arm64x, x86), `vmd_access` and `vmd_ranges` (the table's sizes), and in `fex.config` and `fex.app` the FEX folder in use, the text of `Config.json`, the per-program file found and its text, and any `FEX_*` variable still set.
- `python3 kit/f7.py winediag analyze FOLDER` layers them as FEX does and prints one line per program: its code type, and TSO, Multiblock, half barrier and SMC checks as they ended up, with a warning when a `FEX_*` variable shadows a per-program file.

**How to choose, once a game runs:** leave FEXCore Preset on Intermediate (the game's menu › Edit container › Emulation). If the log shows the game's main program has volatile metadata, stay there. Try Performance only as a cool-start A/B, and only on a program that has none.

## 3. Video memory (spec 1.3)

- **What games see today** [F7] (the 2 Dec probe, chain D14.15): Adreno 830, 11,327 MB as video and as shared memory, a budget of 4,805 MB. Not 16 GB.
- **`DXVK_CONFIG=""`.** GameNative builds the variable as a quote, the settings, a quote, so with nothing set it holds two quote marks [doc]. DXVK reads that as one line with no `=` and skips it [doc]. It is untidy and does nothing. A Direct3D 12 (VKD3D) container gets no DXVK variables at all [doc].
- **`dxgi.maxDeviceMemory` and `dxgi.maxSharedMemory`** clamp `DedicatedVideoMemory` and `SharedSystemMemory` in the adapter's description. `QueryVideoMemoryInfo`, the budget a streaming game follows, is summed from the Vulkan driver's heap budgets and is not clamped [doc] (DXVK `882df46`, `dxgi_adapter.cpp`). So the spec's cap reaches only games that size themselves from the description.
- **The lever that reaches both APIs** is GameNative's own: the game's menu › Edit container › Graphics › **Max Device Memory**. Above 0 it sets `WRAPPER_VMEM_MAX_SIZE`, the heap size the Vulkan wrapper reports, so DXVK and VKD3D-Proton both see it (chain D17.16). Leave it at 0 for the first runs (chain S15.6): Enhanced wants 4,096 MB and a cap at exactly that leaves no margin [inferred].
- **`VKD3D_CONFIG=no_upload_hvv`** only swaps the memory flags VKD3D-Proton asks for upload heaps [doc]. On a phone, where the driver has one heap and every type is host-visible, it most likely picks the same memory [inferred]. Not set.
- **The "lmkd kills at 9.5–10 GB" figure** has no source in the spec, the chain or the pool. The phone's own data: 14.7 GB visible to Android, 20,480 MiB of zram swap [F7]. Unmeasured for GameNative; `f7 bench` does not record memory yet (STATE item 5, gap 8).
- **Nothing built.** Reopen if a run shows memory growing until the app dies: then Max Device Memory first, then chain S14.4's DXVK lines.

## 4. LRZ (spec 1.4)

- **True:** at launch GameNative adds `nolrz` to `TU_DEBUG` for every driver whose version name contains "gen8", after the container's own variables, so nothing typed can undo it [doc] (chain D17.7, L17.2). LRZ is the Adreno's early depth test at low resolution; off, hidden pixels cost more GPU time.
- **But:** V30, the default, is built from Mesa of 25 Apr and lacks Mesa's fix of 4 Nov for partial LRZ fast clears on A8XX [doc] (chain D17.41, D12.60). LRZ on there may draw wrong. That is why GameNative forces it off, most likely [inferred].
- **And "512.800.39" is not a package:** it is Qualcomm's driver in the phone's firmware, chosen as Graphics Driver Version **System**.

**Built: GameNative F7 patch 0007** (chain B17.1, now built).

- In the game's menu › Edit container › Environment › **+**, Name `F7_TURNIP_LRZ`, Value `on`: the launch no longer adds `nolrz`. Without the variable, or with any other value, the launch is exactly as before. A `nolrz` ticked in the `TU_DEBUG` line stays.
- The variable is taken out of the game's environment; the log gets `F7 Turnip LRZ: choice=… TU_DEBUG=…`, and with F7 Wine 7015 the event log's `process.env` shows the `TU_DEBUG` the game really got.
- The rule sits in a small class with six unit tests; they were compiled and passed here (Kotlin 2.1.0, JUnit 4.13.2). The patch applies with `git am` on `c1dc119` (1.4.1's base), on `5e5103b` (1.4.2) and on master `4129f19` (14 Dec). The app with the patch has not been built: that workflow is manual.

**The A/B the spec asks for, as it can be run:** once a game runs from a cool start, one dense spot, `F7_TURNIP_LRZ=on` against off on the same driver, 21 minutes or more each (chain L7.19), on a Turnip built after 4 Nov (a Banners-AIO of 24 Nov or later). On V30 the A/B also tests a known-unfixed LRZ. Turnip against System is STATE item 3's driver A/B, not a 120-second capture: two minutes is inside the warm-up and minute 1 is never judged (chain D7.14).

## 5. Pacing (spec 1.5)

- `VKD3D_FRAME_RATE` and `DXVK_FRAME_RATE`: both exist upstream, and GameNative removes both after merging the container's variables [doc] (chain D17.8, S15.8). Typed or stored, they never reach the game.
- `MESA_VK_WSI_PRESENT_MODE`: set from the container's **Present Modes**, then removed again under Gamescope, the default display server on an Adreno [doc] (chain L17.4).
- **The cap that works:** Quick Menu › Performance HUD › **Target FPS**. Under Gamescope it holds the cap on the panel's refresh grid (chain D17.26); at 120 Hz the even steps are 120, 60, 40, 30, 24 and 20. That is the FIFO pacing the spec wants, done by the compositor. Decision stands: 30 from the first minute, the game's VSync off (STATE).
- **New, real, untested:** `VKD3D_SWAPCHAIN_PRESENT_MODE` (IMMEDIATE, MAILBOX, FIFO, FIFO_RELAXED, FIFO_LATEST_READY) forces the present mode VKD3D-Proton asks for. It entered VKD3D-Proton on 25 Mar 2026, so 3.1 (28 Oct) and 3.2 (4 Dec) have it and 3.0 does not [doc]. GameNative does not remove it. Under Gamescope the game presents to Gamescope, not to the panel, so it most likely changes little [inferred]. Kept as one A/B arm for Enhanced after a baseline, not a default.
- Patch 0013 logs all of these as the game got them, so "looks set, does nothing" (chain L17.3) shows in one line.

## 6. Sync, pinning and ADPF (spec 1.6)

**`WINEFSYNC=1` is a no-op.** [doc]

- GameNative's Android build patches Wine's `fsync_check_support` to compile only where `__linux__` is set and `__ANDROID__` is not. On the phone fsync is never available, whatever the variable says.
- Even where it exists, the server tries ntsync first and switches fsync off when ntsync opens.
- Android 16's seccomp lists for apps have no `futex_waitv`, the system call fsync is built on.
- So sync on the phone is ntsync (most likely the userspace kind, as `/dev/ntsync` is not expected: STATE), and with `PROTON_NO_NTSYNC=1` the wineserver. This sharpens chain D13.56, which said fsync "needs `WINEFSYNC=1`".
- The wineserver prints which it is: "ntsync: up and running.", "ntsync: no usable /dev/ntsync, using userspace ntsync." or "wineserver: using server-side synchronization." Patch 0013 logs the variables; the line itself is in GameNative's Wine log.

**Pinning.** [doc], [F7]

- GameNative already calls `sched_setaffinity` without root (`TaskAffinity`, `libgnaffinity.so`) on the wineserver, winhandler, `services.exe`, PulseAudio and the game. Placing them by cluster needs its "PServer" driver, which Samsung phones do not have; the rest is the container's **Processor Affinity** (Edit container › Advanced).
- The spec's masks treat cpu0–1 as little cores. This chip has none: policy0 is cpu0–5 up to 3,532 MHz and policy6 is cpu6–7 up to 4,473 MHz [F7]. Daemons on cpu0–1 would sit on two full performance cores, and the game's main and render threads would share the two prime cores with each other and nothing else, so a third heavy thread could not help them [inferred].
- On 2 Dec Samsung held both clusters near 2.0 GHz at thermal status 0 for Banana Native [F7] (chain C5.13). If the same table applies to GameNative, the prime cores' higher top clock is not available, and pinning to them buys nothing but less room [inferred from an inference: the cap has not been read with GameNative in front].
- **Measure first:** during a run, `adb shell ps -T -o PID,TID,PSR,PCPU,NAME -p <pid>` twice a minute shows which core each thread sits on. If the main thread already stays on cpu6–7, a pinning scheduler has nothing to add. The kit manifest's `cores` A/B arm (chain D17.32) is the test.

**ADPF.** [doc], contradicts chain D4.11

- Chain D4.11 says a hint session takes only the calling process's threads. Android 16's `HintManagerService.checkTidValid` says otherwise in its own comment: "Make sure all tids belongs to the same UID (including isolated UID), tids can belong to different application processes". Wine and FEX run as child processes of GameNative under its UID, so a session made by the app could name their threads.
- It is read, not tried: Samsung's power HAL decides what a hint does, and nothing shows it lifting a temperature-driven cap [inferred].
- Not built. It would reopen report 11's "one governor" idea only after a run shows the CPU cap moving with a hint.

## Part 2: what F7 Wine now logs (patch 0013, package 7015)

The spec asked for `pe_arch`, the FEX file with its effective settings, and `sync_mode` on `process.start`. Built, with more:

| Event | Fields | Use |
|---|---|---|
| `process.start` (was there) | new: `pe_arch`, `vmd_access`, `vmd_ranges` | The program's code type, and whether it carries volatile metadata |
| `fex.config` (once per process) | `dir`, `main`, `main_cfg`, `env` | The FEX folder FEX would use, the text of `Config.json`, any `FEX_*` variables |
| `fex.app` | `app_file`, `app_cfg` | The per-program file FEX would read, and its text |
| `process.env` (programs outside `C:\windows`) | `vars` | `TU_DEBUG`, the present-mode and frame-rate variables, `DXVK_CONFIG`, `VKD3D_CONFIG`, `WRAPPER_VMEM_MAX_SIZE`, the sync variables: 19 names, nothing else |

- Wine does not ask FEX what it decided: it reads the same files in the same order. `f7 winediag analyze` layers them (`kit/f7kit/runinfo.py`) and says so when a value is its own reading.
- Only names on a fixed list are logged, so no account name or path from the environment reaches the log.
- The patch changes no behaviour of any program, like 0002, 0004, 0007, 0011 and 0012 before it.
- **Checked:** applies on the F7 base after 0001–0012; the changed file compiles with no warning under Wine's own warning flags with the workflow's toolchain (LLVM MinGW 20250920) for arm64ec, aarch64 and i686. The reader's twin in the kit (`f7 classify`) read 50 instructions and 9 ranges from a public MSVC-built program (Ninja 1.12.1's `ninja.exe`), where LLVM's `llvm-readobj` shows the same table pointer and the table's own sizes give the same counts. **Not yet:** a full Wine build (manual: Actions › F7 Proton Wine › Run workflow, `version_code` 7015; it now also checks that the two new event names are in the built `kernelbase.dll`), and a run on the phone.

## The spec's acceptance criteria, as they can truthfully be met

| Spec criterion | What can be shown instead |
|---|---|
| Storage: game on internal f2fs, no FUSE path in the log | `process.start`'s image path starts with the container's drive, not `/storage/emulated` |
| FEX: `fex_app_file` and effective TSO, Multiblock in the log | `fex.app` and the analyzer's "How X runs" line; a warning if a `FEX_*` variable shadows the file |
| `sync_mode: fsync` | Cannot be met: fsync does not exist on Android. The wineserver's own line reads ntsync |
| VRAM cap 4,096 MB reported | Only with Max Device Memory, and only if a run shows the need; the probe's lines show what the game is told |
| `TU_DEBUG=noconform` without `nolrz` | With patch 0007 and `F7_TURNIP_LRZ=on`: `process.env` shows it |
| FIFO and a 30 cap by variable | The cap is Target FPS 30; proven by `f7 bench`'s late-frame floor verdict (chain C7.6), not by a variable |
| Main thread on cpu6–7 | `ps -T` PSR samples; no pinning built |

## Inferences, and inferences about them

Each line says what it rests on, and what would overturn it.

1. **Volatile metadata makes "TSO on" cheap for modern programs** [inferred]. Rests on FEX's option text and default, not on a measurement. *About it:* if GTA V Enhanced's program carries the table (a 2025 MSVC build most likely does [inferred]), the Performance-against-Intermediate A/B is worth little, and the decision for Intermediate (C7.3) costs little. Overturned by `vmd_access` 0 in the first Enhanced log.
2. **LRZ's gain is small for GTA V** (chain O17.7's expectation), because the game was paced by its main thread on the one handheld profiled (chain D7.5, other hardware). *About it:* on this phone the frame rate follows the GPU clock, and the clock follows heat (chain C5.1). GPU time saved is heat saved even when the CPU sets the pace, so LRZ's gain may show as a later step down, not as a higher frame rate. The A/B must record time to thermal status 2, not only fps.
3. **GameNative forces `nolrz` because LRZ was broken on gen8 Turnips** [inferred]: the code gives no reason. *About it:* if so, the rule should go once its default driver carries the 4 Nov fix, and 0007 then becomes an upstream pull request that reads the driver's date. Overturned by GameNative's own commit message, unread.
4. **A hint session over Wine's threads is allowed** [doc], **and would do little** [inferred]. *About it:* the two together mean D4.11's reason for rejecting one governor falls, but the rejection most likely stands on other grounds (the cap follows temperature: chain L5.26). Fold in as a correction to the reason, not to the decision.
5. **The 2.0 GHz cap applies to GameNative too** [inferred]: it was read only with Banana Native in front. *About it:* every CPU-side argument for GTA V here (pinning, prime cores, TSO cost) rests on it. One `f7 doctor`-style read of `scaling_max_freq` with GameNative in front, cool, replaces all of them with data.
6. **A setting that looks set and does nothing is the commonest fault in these specs** (chain L17.3; five of the spec's variables). *About it:* this is why the log, not another setting, was the thing to build first.

## What to do on the phone, in order

Nothing here jumps the queue in STATE.md. When GTA V's next run comes:

1. Build F7 Wine 7015 (the manual workflow), import its `.wcp` as the earlier packages were, and pick it in the game's menu › Edit container › General › Wine Version.
2. Run once. Then `python3 kit/f7.py winediag collect --zip` and `python3 kit/f7.py winediag analyze` on its folder. Read the "How … runs" lines: the code type, TSO, Multiblock, `TU_DEBUG`, the variables that reached the game.
3. Only after a cool-start baseline exists: the LRZ A/B (needs the F7 GameNative app with patch 0007 and a Turnip from after 4 Nov), then `VKD3D_SWAPCHAIN_PRESENT_MODE=FIFO` as one arm.

## Files

- [sources.md](sources.md): every outside source, with its commit and file.
- `kit/wine/patches/0013-…patch`, `kit/gamenative/patches/0007-…patch`.
- `kit/f7kit/runinfo.py`, `kit/f7kit/classify.py`, `kit/f7kit/winediag.py`; tests in `kit/tests/test_runinfo.py` and `test_classify_routes.py`.
