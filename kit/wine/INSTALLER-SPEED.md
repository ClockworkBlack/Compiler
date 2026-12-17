# The install that unpacked at half a megabyte a second: the second brief, checked and built (13 Dec 2026)

> **Corrected the same day, after the run on 7020:** told of 6 GB, the setup failed within seconds (ISDone.dll: "Unarc.dll returned an error code: -11"; the owner's account). Two pieces of advice on this page are withdrawn: the `6 GB` default of step 4, and step 5's "tick the setup's limit-memory box". The default is now 10 GB and the box stays **unticked**. Follow [INSTALLER-USB-AND-MEMORY.md](INSTALLER-USB-AND-MEMORY.md), not the steps below.

**The result first.**

- **F7 Wine 7019 got the setup past 0.0 % on the phone** (the owner's account of the session of 13 Dec; its logs are not in this repository). The probe passed, and `setup.tmp` started its 64-bit unpackers (`cls-magic2_x64.exe`, `CLS-srep_x64.exe`, `xtool.exe`, `rpf.exe`), which wrote 1.2 to 1.3 GB. The follow-up is speed: 0.3 to 0.6 MB/s, with the phone down to 2.2 GB of free memory and swapping.
- **Of the brief's five causes, three are right and are fixed, one is a consequence of another, and one is not what slows it.** Right: the unpackers were told of all 15 GB of memory; the setup's careful emulator settings reached every unpacker; Wine was set up twice for one Play. A consequence: the dead audio server (the second set-up killed it). Not the brake: the overlay library on drive E:.
- **Three of the brief's fixes are not built as asked, because they could damage an install.** Its fast profile turned memory ordering off (FEX's own words: "highly likely to break any multithreaded application"), turned reduced x87 precision on (the setting behind the garbled "Hile not fpund." of the earlier runs), turned code checks off and switched on FEX's unfinished code cache. The unpackers get **FEX's own defaults** instead, which are already much lighter than what they ran with; no memory ordering is a choice in the sheet, by hand only.
- **Built:** F7 Wine **7020** (patch 0017; run 127, prerelease `f7-proton-11.0-2-arm64ec-7020-run127`, `.wcp` SHA-256 `85a8d7dd…dcc08`) and GameNative F7 with patch **0068** (run 89: it compiles, its unit tests pass, the side-by-side install check passes; `GameNative-F7-ffc0eb5`, SHA-256 `344684ba…a35ab36`, on `refs/builds/gamenative-f7`). Both were handed to the owner. Checked on a computer build and by 37 unit tests; **not yet run on the phone**. How much faster it gets is not known: nothing here could be measured on a phone.

## What to do on the phone

1. Install the new GameNative F7 APK over the old one (containers and games stay).
2. Download `proton-11.0-2-arm64ec-7020.wcp` from this repository's **Releases**, then GameNative F7 › **Settings › Emulation › Wine/Proton Manager › Import .wcp Package** › **Install Package** (at *Untrusted Files Detected*: **Install Anyway**).
3. The setup's game entry › the menu › **Edit container** › **General** › **Wine Version**: `proton-11.0-2-arm64ec-7020`.
4. The menu › **Run Installer / Setup.exe…** › pick the setup. In the sheet leave the new choices as they come:
   - **Memory Windows programs are told of:** `6 GB` (*withdrawn: now `10 GB`*);
   - **Unpacking programs the setup starts:** `Standard`;
   - **Check code before every run:** off (it was on by default before; FEX calls that mode slow).
   - **Processors the setup may use:** try `6` first. `6` keeps the unpackers on six cores and leaves the two fastest for Wine's server and the app; `All` gives every unpacker eight threads.
5. *(Withdrawn: leave the box unticked.)* In the setup's own wizard, if it has a box like **Limit installer to 2 GB of RAM usage**, tick it. Sizes the repack passes as plain numbers (`rpf.exe -m4g` in that session) are not changed by anything in Wine; that box is the setup's own lever.
6. **Arm for the next Play**, then **Play**. Restart the phone first if it has been on for long: the session of 13 Dec began with other apps holding memory.
7. After five minutes press **Diag** on the strip and send the zip, or paste the last three `F7 installer` lines of `launch-trace.txt`. Each now reads, for example: `E: 14.2 GB (+310 MB in the last 30 s; 1.3 GB of it in temp folders …), … memory available 4.1 GB, …; busiest programs: xtool.exe running, 540% of a processor, 12 threads, 2950 MB; …; all Wine programs hold 4300 MB`.

**What good looks like:** one `phase LAUNCH` in the trace; `F7 sound 20s: server up`; no `…rpf.exe.json not found` in `guest-output.txt`; "all Wine programs hold" under about 4.5 GB with "memory available" above 3 GB; E: growing by tens of MB per 30 seconds, not by 10 to 19.

**If it is still slow:** read the busiest program in the line. One program near `100% of a processor` with many threads is waiting on something else (memory or the pipe from the next program); several at several hundred percent each are working and the emulator is the limit, and only then is **Fastest** worth one try, on a setup whose files can be checked afterwards (most repacks offer a file check on their last page).

## Each point of the brief, and what became of it

| The brief said | Verdict | What was checked | What was done |
|---|---|---|---|
| 7019 is verified on the phone: the 58698 fix, `memfd_create` on SDK 28 and `ccs=UTF-8` all passed the probe | **Taken as told** [F7, the owner's account]. The probe's file and the trace are not in the repository | — | Recorded as an account, not as a read log (staged IHD14) |
| `GlobalMemoryStatusEx` is not limited: the unpackers were told of 15,102 MB and sized themselves for it | **Right, and it overturns this kit's earlier verdict** (that a limit was not justified, written when only the 32-bit setup was in view). xtool's `-dm50p` is half of `ullTotalPhys` and `-t100p` is all the processors Windows reports | xtool 0.7.9's source, `precompressor/PrecompMain.pas` and `common/Utils.pas` | Patch 0017: `WINE_F7_MAX_PHYS_RAM_MB`; 6144 by default in a setup's session |
| Put the limit in kernelbase's `GlobalMemoryStatusEx` | **Wrong place.** `GlobalMemoryStatusEx` only passes on what ntdll reports; a program or library that asks ntdll itself (`NtQuerySystemInformation`) would see 15 GB again | The base tree: both figures come from ntdll's Unix side | The limit is in ntdll's Unix side, beside Proton's `WINE_RAM_REPORTING_BIAS`, so every reader agrees |
| Record `"ram_bias_mb": "6144"` | **Wrong name.** The bias is Proton's other switch, which subtracts from the total *and* from what is free, down to nothing | `system.c` in the base | `process.memory` gains `ram_cap_mb`, `host_phys_mb`, `host_avail_mb` and `cpus`; `ram_bias_mb` keeps its meaning |
| The limit brings total memory under 4.0 to 4.5 GB | **Unproven.** It lowers what xtool takes (3 GB, not 7.5 GB, as its ceiling). `rpf.exe -m4g` is a fixed number. What `cls-magic2_x64.exe` sizes its 3.5 GB from is unread (no source) | xtool's source only | The sheet offers 4, 6, 8 GB and All; step 5 above names the setup's own box |
| Add `WINE_F7_INSTALLER_MAX_CPUS` | **Already there.** Installer mode sets Wine's `WINE_CPU_TOPOLOGY` from the sheet's **Processors** choice, and xtool's thread count follows it | `F7InstallerRules.cpuTopology`; xtool's `ConvertToThreads` | Nothing added; `process.memory` now shows `cpus` so the log proves it |
| The global `FEX_*` variables override `Config.json` and every per-program file | **Right.** The environment is FEX's last layer but one; GameNative's own code says so and keeps these options out of the environment for that reason. Installer mode had put them back in | FEX's source at `80efa77` (`LoadOrder` in `FEXCore/Source/Interface/Config/Config.cpp`; the ARM64EC and WOW64 modules load the file named after the program); `FEXCoreManager.takeAppConfigOptions` | Patch 0068: in an installer session they go into `Config.json` only |
| Give the unpackers `TSOEnabled 0`, `X87ReducedPrecision 1`, `SMCChecks 0`, `EnableCodeCachingWIP 1` | **Not as asked: each of the four can break an install.** No memory ordering in a multithreaded unpacker can write bad data with no error. Reduced x87 precision is what garbled the setup's text before. With no code checks a packed helper runs stale code as it unpacks itself. The code cache is unfinished, and GameNative switches it by a setting of its own | FEX's option list and its own descriptions (`Config.json.in`) | **Standard** = FEX's own defaults: memory ordering on, the two extra orderings (vector, `REP MOVS`) off, blocks joined, page tracking, full x87. **Fastest** = the same with memory ordering off, by hand only |
| List twelve program names | **Kept and extended**, lower-case (Wine finds a file whatever its case). The four of that session first; a setup's own name can never be on the list | — | 24 names, more through the container variable `F7_INSTALLER_HELPERS`; files are removed again at the next session |
| "60 s `RtlpWaitForCriticalSection` timeouts" show a stall | **Most likely 5-second waits.** Wine prints "wait timed out …, retrying (60 sec)" after the *first 5 seconds*; 60 is the length of the next wait. Threads waiting on one busy thread is what slowness looks like | The base's `dlls/ntdll/sync.c`; a test program on the computer build prints the line at 5 s | Patch 0017: a `sync.cs_timeout` event with `waited_s` (5 = slow, 65 and up = stuck), ids in decimal and hex |
| Skip `file.miss` for names that start with `-` | **Right** | xtool asks whether each of its options is a file | Patch 0017; they are counted as noise |
| Two launch flows 0.86 s apart; the second killed the first one's programs | **Right, and the place is found.** The game screen's view starts Wine's set-up whenever no session is recorded, and none is until the set-up returns, about 18 s. Built twice in that window, it starts twice. `preLaunchApp` is not where it doubles: a second call would have started a new trace file | The app's code at `c1dc119` plus F7 patches, `XServerScreen.kt` and `PluviaMain.kt` | Patch 0068: a set-up in flight is remembered; a second build shows its screen and starts nothing; an exited launch does not block the next Play |
| What rebuilt the screen | **Not known.** Most likely the activity was recreated by a screen change the app does not declare it handles (fold, unfold, display size) [inferred from the gap] | The manifest's `configChanges` | Each build of the view now writes its screen configuration to the trace; the manifest is left alone |
| Two monitor loops | **Right**: the installer's monitor took its number at session start, the same for both flows | `F7Installer.startMonitor` | One monitor; a second start ends the first |
| Unlink the stale PulseAudio socket and restart the daemon | **Not needed.** Every set-up already removes and remakes the socket's folder; the refused connection was the second set-up killing the first one's daemon | `UnixSocketConfig.createSocket`, `PulseAudioComponent.start` | Nothing added; fixed by the single set-up |
| `libgnoverlay.so` intercepts drive E: and slows the unpack; rebuild it to bypass other drives | **True that it looks at those paths, not that it is the brake.** A path under `dosdevices/e:` costs a few `lstat` calls and no log write; at half a megabyte a second storage calls are not the limit. The library is a checked-in binary with no build step | `app/src/main/cpp/gnoverlay`, `jniLibs` | Not rebuilt. Its debug log, which installer mode had switched on for every session, is now on only with **Log every file and process call** |
| The 30 s line should show the top three programs and E:'s temp folders | **Right** | — | Patch 0068: three programs with processor share, threads and memory, the total of all Wine programs, and E:'s temp-folder share |

## Why it was slow: what is known and what is inferred

- **Known** (the owner's account): Wine's programs held about 6.3 GB, the phone had 2.2 GB free, the app's swap grew from 70 MB to 1.2 GB, and E: grew by 10 to 19 MB per 30 s.
- **Inferred, in order of likely weight:** (1) memory: a phone that swaps while unpacking spends its time compressing pages, and Android may end the session altogether; (2) the emulator settings: every copy the unpackers made ran through the exact-ordering paths meant for the setup's own 32-bit code, with blocks compiled one at a time; (3) threads: `-t100p` on eight processors, with the phone's two fastest cores included.
- **Not separated:** the next run changes all three at once. It is a repair, not an A/B: if it is fast enough, which part did the most stays open, and that is fine.
- **A limit that could backfire:** a setup that checks for "8 GB of RAM" would complain at 6 GB. If the wizard says so, pick `8 GB` or `All` in the sheet.

## What was checked, and how

| Check | Result |
|---|---|
| The probe on the computer build (x86-64 Linux, 16 GB), no variable | told of 16,087 MB |
| The same with `WINE_F7_INSTALLER=1` | 6,143 MB in all, 5,632 available; `ram_cap_mb` 6144, `host_phys_mb` 16087 |
| With `WINE_F7_MAX_PHYS_RAM_MB=4096`; `=0` in a setup's session; `=64000` | 4,095; 16,087; 16,087 |
| A thread that waits 7 s for a critical section, 32-bit and 64-bit | Wine's line and one `sync.cs_timeout` with `waited_s` 5, at the same second |
| `GetFileAttributesW` on `-t100p`, `C:\some\dir\-dm50p`, `-` and a real missing file | three counted as noise, one `file.miss` |
| Both patch series on clean trees | Wine 0001–0017 and the app's 0001–0068 apply and match the tested trees |
| The app's rule tests | 37 pass (the unpacker profiles, names, memory choice, monitor line, summary flags) |
| The app's other changed files (`F7Installer.kt`, `XServerScreen.kt`) | compiled only by the CI build |

## Sources

- FEX: `FEXCore/Source/Interface/Config/Config.cpp` (`LoadOrder`), `Source/Common/Config.cpp` (`LoadConfig`, the environment layer), `Source/Windows/ARM64EC/Module.cpp` and `WOW64/Module.cpp`, `FEXCore/Source/Interface/Config/Config.json.in` (defaults and descriptions), at commit `80efa77` of 13 Dec 2026 [doc]. GameNative ships its own FEX builds; that its build ranks the layers the same way rests on GameNative's own `FEXCoreManager` [doc] and on the "`rpf.exe.json` not found" line of the session [F7, the owner's account].
- xtool: `github.com/Razor12911/xtool` at `9a1d5fa` (0.7.9, Sept 2023) [doc]. The repack's own xtool build may differ.
- Wine: the base tree `a23e5548d1` with F7 patches 0001–0016 [doc]; the computer-build runs [other].
- The app: GameNative `c1dc119` with F7 patches 0001–0067 [doc].
- The chain and the pool had nothing on FEX's layers, per-program files or `WINE_CPU_TOPOLOGY` before this; the facts are staged in [chain-inbox/2026-12-13-installer-hang](../../chain-inbox/2026-12-13-installer-hang/README.md) (IHD14 onward).
