# Enhanced launcher run on Wine 7014, 11 December 2026, staged for the chain

First launch of GTA V Enhanced (appId 3240220) through Rockstar's own launcher on F7 Wine 7014. The launcher ran about 2 minutes and closed cleanly; the game never started. Read from the launch trace and `guest-output.txt` (6,868 lines). Prefix `ER`. Checked in the phone's own logs only; not read at any outside source. What the launcher's window showed is unknown: the owner has not said yet.

ERD9–ERD14 add the four runs that followed, which traced the failing service down to a 12.5 s write-fault loop under FEX against Wine's 10 s service timeout.

## Data

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| ERD1 | Run set-up: Wine proton-11.0-2-arm64ec-7014, Wrapper, vkd3d, driver Banners-AIO (all SoC) v27.0.0-20261209-r2 (not V30), VKD3D feature level 12_0, cap 30, frame generation on, no pad, plugged in, battery 21 %, 30.9 C. Started 11 Dec, ended by the quick menu at 129 s | [F7] | launch trace, lines 1–12 | link 8; adds to D8.24 (Enhanced's planned set-up), contradicts its driver choice (V30) |
| ERD2 | The launch chain is as intended: `PlayGTAV.exe` then `Launcher.exe -steamAppId=3240220 -forceLauncherPath ... -skipInstallers -nobattleye`, then `RockstarErrorHandler.exe` 2 s later and `RockstarService.exe start` | [F7] | guest-output, `process.cmdline` lines | link 8 |
| ERD3 | Patch 0010 ran: the launcher logged wined3d "Using the OpenGL renderer" (GLSL backend) and loaded builtin d3d11, d2d1, opengl32 and winevulkan, plus native `d3d12core.dll` and `D3D12.DLL`. Its window drew (about 25 fps, 48 shown with frame generation) | [F7] | guest-output; trace pre-start line | link 8; first run of 0010 (chain says unproven) |
| ERD4 | `Launcher.exe` was up from 14 s to at least 117 s with `PlayGTAV.exe` waiting; both gone by 124 s, before the quick-menu exit at 129 s. No `GTA5*.exe` at any sample. The exit was clean: `steamclient64.dll` unloaded, no crash or error line | [F7] | trace `F7 wine:` lists; guest-output tail | link 8 |
| ERD5 | The service manager (`services.exe`) started `RockstarService.exe` with no arguments six times, about 10 s apart (03:31:42 to 03:33:05 clock), and every time `err:service:process_send_start_message service "Rockstar Service" failed to start`. The launcher's own `RockstarService.exe start` instances (three) ran apart from it. The log gives no reason | [F7] | guest-output, `err:service` lines | link 8 |
| ERD6 | The other `err:` lines are harmless: `winebth` driver load c00000e5, `nsi` bind errno 13, no Kerberos, wined3d serialization, 11 Steam callback diagnostics | [F7] | guest-output | link 8 |
| ERD7 | No controller; Android saw 0 key and 0 motion events; the pad hold did not matter | [F7] | trace input lines | link 17 |
| ERD8 | `WINEDEBUG` was `+warn,+err,+fixme,+loaddll`, so service start-up and process exits were not traced | [F7] | trace environment line | link 13 |
| ERD9 | Three more runs the same evening (7014, same set-up; `WINEDEBUG` with `+service`, then `WINEESYNC=0` and `WINE_F7_TRACE=RockstarService.exe`; the last two started at thermal status 1 and 2, so they are diagnosis only). In each, the launcher ran 2–4 min, no `GTA5*.exe` started, and the guest exited cleanly | [F7] | launch traces of 03:40, 03:47, 03:54, 04:02 | link 8 |
| ERD10 | The cycle, read in the last run's complete log: about every 40 s the launcher runs `RockstarService.exe start`, which calls `StartServiceW`; `services.exe` starts `RockstarService.exe` with no arguments and, 10.0 s later, logs `failed to start` and `service_start returning 1053` (request timeout) and the process exits; the helper tries once more with the same result. Three cycles, six failed starts, then the launcher exits | [F7] | guest-output of 04:02, `trace:service` lines | link 8; explains ERD5 |
| ERD11 | Every service-manager-started copy behaves the same: about 30 Wine-visible calls in its first 0.5 s (libraries, `tzres` look-ups, imm32), the last one `NtQueryInformationProcess` class 7 (`ProcessDebugPort`, an anti-debug check), then nothing Wine logs until it is killed at 10 s | [F7] | guest-output of 03:40 and 04:02 | link 8; with D8 lines on the service's debug-register reads |
| ERD12 | With `+seh` (03:54 run), 165,046 of 181,658 `RtlInitializeExtendedContext2` lines came from one thread of the launcher-started service: it reads thread contexts in a tight loop, as on GameNative's own Wine (`kit/gamenative/README.md`, third device run). `+seh` filled the 32 MiB log in about 103 s | [F7] | guest-output of 03:54 | link 8 |
| ERD13 | Wine's `services.exe` waits `service_pipe_timeout`, 10,000 ms by default, read from `HKLM\System\CurrentControlSet\Control` value `ServicesPipeTimeout` only as REG_SZ; Windows' default is 30,000 ms. Checked in Wine master `programs/services/services.c` | [doc] | Wine source, `load_registry_parameters` | link 13 |
| ERD14 | `WINE_F7_TRACE` syscall logs of the 04:02 run. The launcher-started copy (unix pid 24671) faulted on a write to one address in its own image, `0x140062ddb`, about 220,000 times from 04:04:38.6 to 04:04:51.2 (12.5 s), each fault followed by `NtFlushInstructionCache`, then went on: it called the service manager over RPC, waited, and exited with code 1 when the start failed. The service-manager copy (unix pid 24727) did the same, about 158,000 faults at the same address, until it was killed at 10 s. Most likely FEX's self-modifying-code handling: the code writes into a page it runs from, so FEX re-translates on every write [inferred] | [F7] | `syscalls-RockstarService.exe-24671.log`, `-24727.log` (on the phone, not committed: they hold a kernel build string) | link 8, 13 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| ERL1 | The launcher is not what stopped Enhanced: it runs, draws and exits cleanly. What it showed (sign-in, activation, update, Play) decides the next step | ERD3, ERD4 | link 8 |
| ERL2 | The failed service-manager starts may be harmless (the launcher's own instance ran) or may be why Play did nothing. Unproven | ERD5 | link 8 |
| ERL3 | The service's start-up loop takes about 12.5 s under FEX, longer than Wine's 10 s service timeout, so the service manager kills every copy it starts; on Windows it would have 30 s. A timeout of 30 s or more should let it start [inferred]; whether Play then works is open (on GameNative's own Wine the running service answered error 433) | ERD10, ERD11, ERD13, ERD14 | link 8, 13 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| ERO1 | What the launcher window showed, whether the launcher or the owner closed it, whether Play was there and pressed | Owner's account | the owner | whether ERL1 leads to the activation wall or to a fault |
| ERO2 | Why the service manager's start of `RockstarService.exe` fails. We expect: a start timeout or a missing control handshake (the process has no `start` argument and the service control pipe is not answered), not a crash, since no exit shows | One run of Enhanced's container with `WINEDEBUG=+warn,+err,+fixme,+loaddll,+service,+timestamp,+process` (game menu > Edit container > Environment > **+**), same set-up, start cool, play for 60 s then quit. Read `err:service` and `+service` lines around the failed start | a cool start; Download/F7 log | whether the failing service blocks Play |
| ERO3 | Whether the driver matters here (Banners-AIO ran, V30 is the plan) | Repeat ERO2's run with V30 only if ERO1 shows the launcher failing at Play | ERO1 | chain C12.3 |
| ERO4 | Whether a longer service timeout lets the service start and the launcher reach Play. We expect: the service reports running within 30 s; if it still never does, the stall is a hang, not slowness | Set `ServicesPipeTimeout` to `"60000"` (REG_SZ) under `HKLM\System\CurrentControlSet\Control` in the prefix, or an F7 Wine patch that raises the default; one run with `+service` | a way to write the registry, or Wine 7015 | ERL3 |
| ERO5 | **Answered by ERD14.** Was: what the service does in its silent 10 s | the 04:02 run's syscall logs 24671 and 24727 | the owner | ERL3 |
