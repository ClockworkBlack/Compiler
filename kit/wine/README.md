# F7 Wine: GameNative's Proton 11.0-2 arm64ec with the kit's patches

A build of GameNative's Wine (GameNative/proton-wine at commit `a23e5548d1`, which the tag `proton-11.0-2-20261120` points at) with the patches in [`patches/`](patches). It installs in the official GameNative app as a second Wine version, `proton-11.0-2-arm64ec-7001`; only a container switched to it uses it. Games, their containers' files and the app itself are not changed, and nothing is downloaded again.

*Corrected 2 December 2026 ([report 13](../../research/13-wine-proton/02-open-questions-answered.md#9-proton-wine-prs-142-and-122-and-what-f7-wine-is-built-from)).* GameNative built its own 20261120 release one commit later, from `63a44331fa`. That commit adds PR #142, which recycles private semaphores without a trip to wineserver; its author measured +35 % in a Unity game on an AYN Odin 3. F7 builds 7001–7014 do not have it. To add it, run the workflow with `base_ref` = `63a44331fa731813d55cea5f5e914c5995e4033b`. A dry run on 2 December applied all 12 patches and the build's own 93 patches there. The one failure, `arm64ec/dlls_wow64_syscall_c.patch`, also fails without our patches, so it is in GameNative's own list. The build was not compiled.

It was made for GTA V Legacy's *Activation Required*: on the Fold 7, Rockstar's own launcher reaches *Connecting to Rockstar Games Services* and its service rejects every message with `Last error: 433` and `Unhandled message` (the device runs are in [`../gamenative/README.md`](../gamenative/README.md)). Patch 1 is the cause found in Wine; patches 2 and 3 make the next run tell us what happened and give the service's first reply more room. Later patches (below) got the launcher working (7013) and prepare DirectX 12 for GTA V Enhanced (7014): see [`ENHANCED.md`](ENHANCED.md).

| Patch | What it changes | Why |
|---|---|---|
| `0001` kernelbase: lowercase drive letter | `QueryFullProcessImageNameW(PROCESS_NAME_NATIVE)` (and `GetProcessImageFileNameW`, which uses it) returns the `\Device\HarddiskVolumeN\...` path for a process whose image name has a lowercase drive letter, as Windows does. Wine failed with `ERROR_NO_SUCH_DEVICE` (433). Comes with a Wine conformance test. | `PlayGTAV.exe` starts the launcher as `c:\program files\rockstar games\launcher\launcher.exe`. Rockstar's service asks for the native image name of the process at the other end of its pipe, gets 433, logs `Last error: 433` and drops the message. Still present in upstream Wine, so this patch can be sent there too. |
| `0002` event log | Every process writes JSON lines for: its start (image name as spelled, parent, machine, Wine build, `WINEDLLOVERRIDES`) and command line; image names it fixed or could not make; unhandled exceptions, with module and offset, before any program's own crash handler runs; signature checks (`WinVerifyTrust`) that fail or take 50 ms or more, with the file and the time. Written whatever `WINEDEBUG` says. | GameNative runs Wine with `WINEDEBUG=-all`, so none of this reached any log, and the traces that did (`+wintrust` and friends) slowed the service enough to change the result. |
| `0004` ordered system call log | From 7005 it is on for `RockstarService.exe` with no setting, because the service is started by `services.exe` and may not get container variables. To pick other programs put their names, comma separated, on the first line of `Download/F7/trace.txt` (or set `WINE_F7_TRACE`); `off` turns it off. It logs those programs' system calls, in order, with arguments and result, to `Download/F7/syscalls-<program>-<pid>.log`. Each thread logs a call at most 300 times (failures 60 more), so what an emulator repeats thousands of times a second stops early and the rest stays readable. Queries a program uses to inspect itself and other processes also show the first bytes they return; exceptions handed to the program are logged. | `WINEDEBUG=+syscall` on the service made the game hang at *Launching game*; this keeps what can explain why the service drops the launcher's messages. |
| `0005` image names and debug registers as on Windows | `QueryFullProcessImageNameW` without `PROCESS_NAME_NATIVE` returns an upper-case drive letter even when the process was started as `c:\...`. On ARM64EC, `GetThreadContext` keeps `CONTEXT_DEBUG_REGISTERS` in `ContextFlags` (the registers read as zero). | The service asks for the launcher's path this way and checks its own debug registers before it drops each message; both answers differed from Windows. Not yet confirmed to be what it rejects. |
| `0006` services get the FEX settings | `services.exe` passes every `FEX_*` variable on to the services it starts. | Wine gave services a fresh environment with only three FEX variables, so `RockstarService.exe` ran on FEX defaults (SMC checks by memory tracking: about 4,000 write faults per launcher message) instead of the container's Denuvo preset (`FEX_SMCCHECKS=full`). That made each message take about 450 ms against the launcher's roughly 500 ms handshake limit. |
| `0003` ARMv8 SHA-256 | rsaenh and bcrypt hash with the CPU's SHA-256 instructions instead of portable C. Checked against the portable code and the standard test vectors on an ARM64 machine by the workflow. | The service checks the launcher's signature, which hashes all of `Launcher.exe` (29.5 MB), before it answers, and the launcher waits only 0.5 s for that first answer. |
| `0007` signer diagnostics | `crypt32` and `wintrust` log how `RockstarService.exe` inspects the launcher's signature (`F7DiagQuiet` keeps Wine's own certificate calls out). | Ruled out the signature theories: the service only uses `WinVerifyTrust`'s result. |
| `0008` services on exact FEX settings | Services get FEX's Stability values (TSO orderings on, x87 full precision, Multiblock off) whatever the container preset; `WINE_F7_SERVICE_FEX=inherit` keeps the container's. | The service answers the launcher only under those settings. |
| `0009` exact memory ordering for chosen programs | Programs in `WINE_F7_FEX_EXACT` (default `Launcher.exe,RockstarService.exe`) start with the four FEX TSO settings; the programs they start get the container's settings back. From 7014 an entry `prog.exe:tso` gives only `FEX_TSOENABLED=1`. | The handshake needs exact ordering in both; the browser helpers and the game need speed (7013: the launcher works). |
| `0010` the launcher's window on Wine's Direct3D | `Launcher.exe` in `\Rockstar Games\Launcher\` loads Wine's own `dxgi`, `d3d9`, `d3d10`, `d3d10_1`, `d3d10core`, `d3d11`, as GameNative already does for `SocialClubHelper.exe`. `WINEDLLOVERRIDES` and an `AppDefaults\Launcher.exe` key still win; `WINE_F7_APP_DLLS=off` turns it off. | Its window needs Wine's Direct3D 10.1 (with DXVK it aborts on `D3D10CreateDevice1`). Until now the container forced Wine's Direct3D on everything, which takes DXVK and vkd3d-proton from the game. |
| `0011` graphics observability | `dll.load` events for every graphics library a process loads (Direct3D, DXGI, Vulkan, DirectStorage, vendor libraries): path, machine, Wine's own or native. Programs in `WINE_F7_GFXLOG` (default `GTA5.exe,GTA5_Enhanced.exe,f7d3d12probe.exe`) start with DXVK and vkd3d-proton warnings written to `D:\F7` (`Download/F7`), only where the container has not set those variables. | GameNative turns DXVK's log off and sets no vkd3d log, so a DirectX 12 failure left nothing behind. |
| `0012` message boxes in the event log | `msgbox.show` (caption, text, style) and `msgbox.closed` (button). | GTA V reports fatal errors (`ERR_GFX_*`) in a message box. |

## Get the package

1. On GitHub: **Actions** > **F7 proton-wine build** > **Run workflow**, defaults as they are. It takes one to three hours.
2. The run's page lists the artifact **proton-11.0-2-arm64ec-7001**: a zip holding the `.wcp`, `build-info.txt` and `SHA256SUMS`. With **publish_release** ticked, the `.wcp` is also attached to a prerelease of this repository, which downloads on the phone directly.

The workflow first checks the SHA-256 code on an ARM64 runner, then builds Wine with GameNative's own scripts and toolchains, checks that the patched code is in the DLLs, and packages it the way GameNative's releases are packaged. The package is not stored in this repository.

## Install and switch GTA V's container to it

1. Put `proton-11.0-2-arm64ec-7001.wcp` on the phone: extract the artifact zip in the Files app, or on the Chromebook `unzip` it and `adb push proton-11.0-2-arm64ec-7001.wcp /sdcard/Download/`.
2. GameNative > **Settings** > **Emulation** > **Wine/Proton Manager** > **Import .wcp Package**, pick the file, then **Install Package**. If it says *Untrusted Files Detected*, that is its warning for a package it did not build itself: **Install Anyway**.
3. GTA V > **Edit container** > **General** > Wine version: **proton-11.0-2-arm64ec-7001** (the number is the run's `version_code`; 7014 is the current set of patches, and from 7014 the `WINEDLLOVERRIDES` below is no longer needed). Leave the rest as it was for the last run: `STEAMHOST_LAUNCH_PARAMS=-forceLauncherPath "C:\Program Files\Rockstar Games\Launcher\Launcher.exe" -skipInstallers -nobattleye`, `WINEDLLOVERRIDES=dxgi,d3d9,d3d10,d3d10_1,d3d10core,d3d11=b`, FEXCore preset **Performance** (what the working 7013 run used: patch 0009 gives the launcher and its service FEX's exact memory ordering by itself, so the container's preset can stay fast), Wine debug logs off, no `WINEDEBUG`.
4. **Play**. When the launcher asks for the Rockstar account and the e-mailed code, type them into the launcher yourself.

If **Play** answers *Unable to launch game, please try reinstalling the game*, the Wine switch has rebuilt the container's Windows folders and the launcher is gone. Set `STEAMHOST_LAUNCH_PARAMS=-nobattleye` for one **Play** so `PlayGTAV.exe` installs the launcher again (step 1 of the device runs), then put the `-forceLauncherPath` value back.

## See what happens

The events go to `Download/F7/wine-events.log` on the phone when GameNative may write there, else to `C:\ProgramData\f7-wine-events.log` in the container, and always to logcat. On the Chromebook, with wireless debugging connected:

```sh
python3 kit/f7.py winediag watch            # live: events and Wine's errors as they happen
python3 kit/f7.py winediag collect --zip    # afterwards: events, GameNative's logcat lines, device facts, report.md
python3 kit/f7.py winediag analyze FOLDER_OR_FILES...   # read a collect folder plus launcher.log, service_log.txt, wine_debug.log
```

`collect` takes sign-in codes (`authCode`, `loginGuid`), tokens, tickets, Steam IDs, Steam sign-in links, account names, e-mail and IP addresses out of every file it writes, keeps only GameNative's lines from logcat, and leaves the rest of the phone alone. Read the folder before sharing it anyway. Rockstar's own logs sit inside the container (`Documents\Rockstar Games\Launcher\launcher.log`, `C:\ProgramData\Rockstar Games\Launcher\service_log.txt`); copy them out the way you did before and give them to `analyze` with the collect folder.

Without the Chromebook, `adb logcat -s ProcessOutput | grep f7diag` shows the same lines, and the events file can be opened in any text editor on the phone.

| `WINE_F7_EVENTLOG` (container variable) | Where events go |
|---|---|
| not set | `/storage/emulated/0/Download/F7/wine-events.log`, else `C:\ProgramData\f7-wine-events.log`; and logcat |
| a Unix path, e.g. `/storage/emulated/0/Download/F7/gta.log` | that file (folders are made); and logcat |
| a Windows path, e.g. `D:\F7\gta.log` | that file; and logcat |
| `stderr` | logcat only |
| `off` | nothing |

A file passing 4 MB starts over; a process writes at most 1000 events. Two processes writing in the same instant can lose a line in the file; logcat keeps it.

| Event | Says |
|---|---|
| `process.start`, `process.cmdline` | A program started: image name as its parent spelled it, parent pid, machine (`0x8664` is x64), Wine build, `WINEDLLOVERRIDES`; its command line, or only the program name when the line holds words such as token, ticket, password or login (the file is in shared storage) |
| `image_name.drive_case_fixed` | Patch 1 did its job: a program asked for the native image name of a process started with a lowercase drive letter and got it. With GTA V: `RockstarService.exe` asking about `Launcher.exe` |
| `image_name.failed` | A native image name still could not be made, with the reason (`not_a_drive_path`, `no_dos_device`, `buffer_too_small`, `query_failed`) and the status |
| `exception.unhandled` | A crash, before the program's own crash reporter: code, address, module and offset, message (an unimplemented Wine function is named here) |
| `verify` (from wintrust) | A signature check that failed or took 50 ms or more: file, result (`0x00000000` is success), milliseconds |
| `dll.load` (7014) | A graphics library loaded: name, `kind` (`builtin` is Wine's own, `native` is DXVK, vkd3d-proton or the game's), machine, path, and `at_start` for the ones the program imports directly. `process.start` also gives `vkd3d_fl`, `vkd3d_log`, `dxvk_log` |
| `msgbox.show`, `msgbox.closed` (7014, from user32) | A message box: caption, text and style when it opens, the button when it closes |

| Setting (container variable) | Default | Does |
|---|---|---|
| `WINE_F7_FEX_EXACT` | `Launcher.exe,RockstarService.exe` | Programs started with FEX's four TSO orderings; `prog.exe:tso` gives one only TSO; `off` |
| `WINE_F7_GFXLOG` | `GTA5.exe,GTA5_Enhanced.exe,f7d3d12probe.exe` | Programs whose DXVK and vkd3d-proton warnings go to `Download/F7`; `off` |
| `WINE_F7_APP_DLLS` | on | `off` stops patch 0010 |
| `WINE_F7_SERVICE_FEX` | services on exact settings | `inherit` gives services the container's FEX settings |
| `WINE_F7_TRACE` (or the first line of `Download/F7/trace.txt`) | `off` | Programs whose system calls are logged |

## Reading the result

| What the events and logs show | What it means | Next |
|---|---|---|
| `image_name.drive_case_fixed` from `RockstarService.exe`, and `launcher.log` has `Handshake received from service` | The cause found is fixed; the launcher talks to its service | Sign in to the Rockstar account in the launcher and let it start GTA V once; then see whether *Activation Required* is gone |
| `drive_case_fixed` events, but `Handshake with service timed out` | The service accepted the launcher but answered late | The `verify` events give the signature check's time; send the collect folder |
| `service_log.txt` still has `Last error: 433`, and no F7 events at all | The container is not on the F7 Wine | Check step 3 |
| `exception.unhandled` | A program crashed; module and offset say where | Send the collect folder |

## Device results

**First run, 1 December 2026, 15:53 (Fold 7, package 7001, run 46727361562).** Switching the container to the package rebuilt its Windows folders, and the launcher reinstalled its service by itself. The fix works: `image_name.drive_case_fixed` fires in `RockstarService.exe` for `Launcher.exe`, and the service log has no `Last error: 433` for the first time. The signature check of `Launcher.exe` takes 152 ms (it was 0.3 to 0.5 s). The launcher still ends on error 159: the service still logs `Unhandled message.` for every message, including the keep-alives 10 and 20 s later, and never writes a reply to the pipe. So 433 was a real Wine bug but not what makes the service drop the messages; that happens in a later check that leaves no trace with `+file`. No `exception.unhandled` events: nothing crashed in Wine; the launcher shows error 159 and closes.

**Second run, 16:02, service-only trace (`+file,+process,+wintrust,+crypt,+security,+reg,+module,+service`).** Same result. Per message the service: checks the launcher's signature (passes), walks every process reading its image name (`NtQueryInformationProcess` class 0x2b), reads the launcher's basic information and native image name (works), then queries its own `ProcessDebugFlags` (0x1f) and `ProcessDebugObjectHandle` (0x1e), and about 4 ms after that pair logs `Unhandled message.` Wine's answers to both queries match Windows for a process with no debugger (read in `dlls/ntdll/unix/process.c` and `server/process.c`). It never asks for the signer's name. So the rejection is decided in calls these channels do not show (thread context, virtual memory, system information, timing). With `+crypt` the signature check takes 8.5 s, so this trace also delays the first reply; the rejection of later messages is the same.

Third run (16:29): `RockstarService.exe:+syscall` made GameNative hang at *Launching game*. Patch `0004` replaces it with a log in Wine itself (`WINE_F7_TRACE=RockstarService.exe`, no `WINEDEBUG`).

Fourth run (7002, 20:52 UTC): no `syscalls-` file. The service that matters is started by `services.exe`; its events show none of the container variables, so `WINE_F7_TRACE` never reached it. 7004 turns the log on for `RockstarService.exe` by default and also reads `Download/F7/trace.txt`; the first line of Wine's output for each traced process says where its log went, with the error number if the file could not be opened.

**Fourth run, 16:47, package 7002.** Same result; the fix events and the 153 ms signature check are there. The service's own `svc_events.json` records one `BG_SVC_CRIT` `"id":6,"sse":7` per `Unhandled message.`, the same code in the runs before and after the 433 fix, so it names the rejection, not its reason. No `syscalls-` file came back from this run. Package 7002's log could also stop early on a thread after four calls that never return (`NtContinue`); 7003 fixes that, logs calls in order, and adds exceptions.

## Undo

Set GTA V's container back to **proton-11.0-2-arm64ec-13**; the package can then be removed in the Wine/Proton Manager. To put the container back as it was before these runs, see the end of the GTA V section in [`../gamenative/README.md`](../gamenative/README.md).

## Changing the patches

The patches are `git format-patch` output against `a23e5548d1`. To change one: apply them to a checkout of GameNative/proton-wine at that commit with `git am`, change, commit, and export again with `git format-patch -o kit/wine/patches a23e5548d1`. The SHA-256 check runs on every push that touches `kit/wine`; [`tests/sha256_armv8_test.c`](tests/sha256_armv8_test.c) has its own build line. Like Wine, the patches are under the LGPL 2.1 or later.

Fifth run (7004, 22:37 UTC): still no `syscalls-` file. Cause: the tracer read the program name from `main_argv[1]`, but by then Wine has dropped the loader from `argv`, so the program is `main_argv[0]` and the service (no arguments) never matched. 7005 reads `main_argv[0]`, traces only the service itself by default (not its `install`/`start`/`stop` helpers), and writes a `trace.start` line (`"src":"ntdll.unix"`, `"f7":5`) to `wine-events.log` naming the log file and any open error.

Sixth run (7005, 23:39 UTC): the log works (four `syscalls-RockstarService.exe-*.log`). Per message the service thread reads the pipe, calls `NtGetContextThread` on itself (debug registers), `ProcessDebugFlags` (answer 1), walks every process twice with `QueryFullProcessImageNameW(PROCESS_NAME_NATIVE)` and reads the launcher's basic information (parent: `PlayGTAV.exe`), spends about 220 ms in its own code, queries `ProcessDebugObjectHandle` (`STATUS_PORT_NOT_SET`), then logs *Unhandled message* and never writes to the pipe. No system call fails in that window, there is no impersonation, and no shared memory is created: the rejection is decided in the service's own code from what the calls returned. Two returned values differed from Windows and are fixed in `0005` (7006): the launcher's path came back as `c:\program files\...` (the service's own is `C:\program files\...`), and `ContextFlags` lost the debug-register flag. 7006 also logs what each drive letter resolves to and the size of each pipe read (never its content).

Seventh run (7006, 00:26 UTC): 0005 works (the launcher's path now starts `C:\`, no more `drive_case_fixed` events), but the launcher still loops. Corrected reading of the trace: the service accepts and processes the launcher's first three messages (48, 48 and 156 bytes) with the per-message checks above, and **never writes anything back on the pipe**. About 10 s later the launcher sends a 28-byte message, and that one is the *Unhandled message*. So the open question is why the service sends no reply to the first three. 7007 also traces `Launcher.exe` by default, records the first 8 bytes of each read that completes at once (a message's type and length), and cuts write dumps to 8 bytes so no message body or secret is ever logged.

The launcher's own log for that run says *Handshake with service timed out. Setting message protocol to version 0.* about 500 ms after connecting; the later *allocation failure* and registry-write errors are transactions that failed because the service channel was already down. The service first spends about 215 ms checking the launcher's signature, then about 450 ms per message, most of it in thousands of self-modifying-code write faults. GameNative's Denuvo preset sets `FEX_SMCCHECKS=full`, which avoids those faults, but `services.exe` did not pass it on (0006, build 7008).

Result (7011, 21:13 local): with the container's FEX preset on **Stability** the service answers (*Handshake received from service*, shared memory mapped), the launcher signs in and reaches its entitlement check. The same build fails with Denuvo, and with Performance plus `FEX_MULTIBLOCK=0`, so the service needs FEX's exact memory-ordering/x87 settings, not just Multiblock off. Stability for everything is too slow for the launcher's browser window (it timed out once). `0008` (7012) gives services the Stability values whatever the container preset is, so the preset can be a fast one. The signature and counter-signer theories were wrong: the service only uses WinVerifyTrust's result, which was already correct.

Result (7012, 22:04 local): Performance preset plus `FEX_TSOENABLED`, `FEX_VECTORTSOENABLED`, `FEX_MEMCPYSETTSOENABLED`, `FEX_HALFBARRIERTSOENABLED` = 1 gives *Handshake received from service*; `FEX_X87REDUCEDPRECISION=0` or `FEX_MULTIBLOCK=0` alone do not, and the launcher needs them as well as the service. The launcher then failed with *Timed out waiting for browser window* (30 s): its CEF helpers start too slowly. `0009` (7013) sets those four variables only for `Launcher.exe` and `RockstarService.exe` and removes them again for the programs they start, so the browser helpers and the game keep the container's fast preset; the syscall log is now off unless asked for (`WINE_F7_TRACE` or `trace.txt`), since tracing the launcher slowed it.

Result (7013, 22:30 local): **the launcher works.** FEXCore preset Performance, no `FEX_*` container variables. Patch 0009 gives `Launcher.exe` and `RockstarService.exe` the four memory-ordering settings by itself (the event log shows `fex_tso` 1 for those two and for nothing they start), so the handshake arrives, the shared memory is mapped and the folder permissions are verified, and because everything else runs at Performance speed the Social Club UI finishes loading after about 40 seconds, inside its limit. The sign-in succeeds, the launcher logs *Attempting Steam launch*, finds `GTA5.exe` 1.0.3889.0 up to date, gets `GetTitleAccessToken2` 200 and `GetEntitlementBlock` 200, and then logs *Showing code redemption screen...* and shows **Rockstar Activation Code**.

That last step is not a Wine fault. Rockstar's own launcher, signed in and started by Steam, is told by Rockstar's servers that the account does not hold GTA V, which is the same answer GameNative's stand-in gets (*Activation Required*). Steam's own data says how this title is activated: the app's public information for 271590 carries `showcdkeyinmenu` 1, so a Steam copy of Legacy is activated with the CD key Steam holds for it, and that is the code this screen asks for. `kit/tools/steam-cdkey` got `Fail` (no key) from Steam for this account on 1 December 2026. See *GTA V Legacy: "Activation Required"* in [`../gamenative/README.md`](../gamenative/README.md). Nothing was typed into the screen.

**What the code screen means (checked the same evening).** Steam's public app information separates the two editions: Legacy (271590) has `showcdkeyinmenu` 1, Enhanced (3240220) has no CD key entry at all. So Enhanced should be activated by the Steam link alone, and Legacy needs a key that Steam hands out. In the 7013 run the Steam client inside the container was Valve's own (GameNative's headless host loads Valve's client files), the launcher reported the Steam user and platform, and it still asked for a code, which fits Steam's `Fail` answer to `kit/tools/steam-cdkey`: Steam has not issued this account a key for Legacy. Valve's support text for third-party keys says that when its stock of keys runs out a key is issued once the publisher supplies more. No Wine or GameNative change can supply a key, and none should try. What can change the result is on Steam's side: asking Steam for the key again (`node cdkey.js`), or a Steam Support request for the missing CD key of *Grand Theft Auto V Legacy*.

7014 (patches `0010` to `0012`, the DirectX 12 probe and [`ENHANCED.md`](ENHANCED.md)) prepares GTA V Enhanced: the launcher's window no longer needs `WINEDLLOVERRIDES`, the game keeps DXVK and vkd3d-proton, and a DirectX 12 failure leaves its vkd3d-proton and DXVK warnings, the libraries loaded and the error box's text in `Download/F7`. Not yet run on the phone.
