# Enhanced launcher run on Wine 7014, 11 December 2026, staged for the chain

First launch of GTA V Enhanced (appId 3240220) through Rockstar's own launcher on F7 Wine 7014. The launcher ran about 2 minutes and closed cleanly; the game never started. Read from the launch trace and `guest-output.txt` (6,868 lines). Prefix `ER`. Checked in the phone's own logs only; not read at any outside source. What the launcher's window showed is unknown: the owner has not said yet.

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

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| ERL1 | The launcher is not what stopped Enhanced: it runs, draws and exits cleanly. What it showed (sign-in, activation, update, Play) decides the next step | ERD3, ERD4 | link 8 |
| ERL2 | The failed service-manager starts may be harmless (the launcher's own instance ran) or may be why Play did nothing. Unproven | ERD5 | link 8 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| ERO1 | What the launcher window showed, whether the launcher or the owner closed it, whether Play was there and pressed | Owner's account | the owner | whether ERL1 leads to the activation wall or to a fault |
| ERO2 | Why the service manager's start of `RockstarService.exe` fails. We expect: a start timeout or a missing control handshake (the process has no `start` argument and the service control pipe is not answered), not a crash, since no exit shows | One run of Enhanced's container with `WINEDEBUG=+warn,+err,+fixme,+loaddll,+service,+timestamp,+process` (game menu > Edit container > Environment > **+**), same set-up, start cool, play for 60 s then quit. Read `err:service` and `+service` lines around the failed start | a cool start; Download/F7 log | whether the failing service blocks Play |
| ERO3 | Whether the driver matters here (Banners-AIO ran, V30 is the plan) | Repeat ERO2's run with V30 only if ERO1 shows the launcher failing at Play | ERO1 | chain C12.3 |
