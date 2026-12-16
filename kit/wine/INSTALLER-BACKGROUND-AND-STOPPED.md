# The install that froze behind the share sheet, and installing in the background: the fourth brief, checked and built (13 Dec 2026)

**The result first.**

- **The freeze is GameNative's own setting, and it is found.** GameNative stops every Wine program whenever its screen is covered or left: a share sheet, the notification shade, another app, a locked phone. With the container's default, **Suspend Behavior: Suspend until Resume button**, they stay stopped until **Resume** is pressed. That is the `stopped` state in your trace after **Diag** opened the share sheet. An installer session now runs as **Never suspend**, whatever the container says.
- **You can fix it today without a new build:** the game entry › the menu › **Edit container** › **General** › **Suspend Behavior** › **Never suspend**.
- **A setup can now run on in the background**, with another app in front or the screen off. Besides the stop, two things stood in the way and are closed: the installer's keep-awake service was of a kind Android ends six hours after the app was last on screen, and its wake lock ended after six hours.
- **Setup on the SSD, game on the phone: supported since patch 0069, and it is the default.** The space is the catch: by your figures the setup wants 208.8 GB and the phone had 208.2 GB free. The old copy of the setup in Download (147.4 GB, if it is still there) is that space.
- **Not taken as asked: TSO off and `SMCChecks 0` as the default for unpackers.** TSO off stays one tap away (**Fastest**), and the new build finally measures what it gains. The reasons are in the table below.
- **Changed to what you asked: no processor limit by default.** Memory goes back to **All** as well. Both are what your long run used; my 4 processors and 10 GB have never run.
- **Made:** GameNative F7 with patch **0070**. F7 Wine stays 7021; nothing in Wine had to change. Nothing of this has run on the phone.

## What to do on the phone

**Free the space first**

1. In My Files, compare the setup's folder on the SSD with the old one on the phone (Download): same total size, same number of files.
2. Delete the old folder on the phone, then empty My Files' **Trash**. As far as I know Samsung keeps deleted files there for 30 days and they still take space; this is not checked on your phone.
3. An install that stopped part-way left files in the app's storage: the game entry › the menu › **Run Installer / Setup.exe…** › **Install folder E: (… GB in the app's storage)…** › **Delete what is installed in E: (… GB)…**.

Nothing has to be reinstalled: GameNative, the container and its settings are not in Download.

**Set the phone up for a long install**

4. Install the new GameNative F7 APK over the old one.
5. **Settings › Apps › GameNative F7 › Battery › Unrestricted.** The installer's sheet opens Android's own **Allow** dialog once if this is not set.
6. **Settings › Developer options › Disable child process restrictions:** on. Android may otherwise end programs an app started once there are more than 32 of them on the phone.
7. A full battery. With the SSD on the phone's only port the phone cannot charge without a USB-C hub that passes power through.

**Run it**

8. The game entry › the menu › **Run Installer / Setup.exe…** › **Programs on … (USB drive or card)…** › the setup. If the SSD's copy is already picked, the sheet opens with it.
9. The sheet now starts with **Processors:** `All`, **Memory:** `All`, **Emulator settings:** `Standard`. Leave them for the first run. If a second copy of the setup is found on the phone, the sheet names its folder and size.
10. **Arm for the next Play**, then **Play**.
11. If the setup shows **Not Enough Disk Space**, answer **No**. The app now says how many GB are missing. Carried on, the setup fills the phone and fails near its end.
12. Leave the app, lock the phone, or press **Dim**: the setup runs on. The notification shows the progress.
13. **Pause** on the strip stops the setup so a hot phone can cool; a tap on the dark screen carries on. Nothing else stops it.

**To see whether Fastest is worth it** (once a Standard run has shown its figures)

14. Note the strip's figure for the busiest program after a few minutes, for example `xtool.exe 5.6 cores, out 3.1 MB/s`.
15. End the session, pick the setup again with **Emulator settings:** `Fastest`, and read the same figure for the same program after the same number of minutes.
16. If the setup has its own check of the installed files, tick it for a Fastest run.

## What good looks like in the trace

- At the start: `Suspend Behavior for this session: Never suspend (the container's own is "manual")` and `Battery optimisation: this app is exempt (Unrestricted)`.
- Every 30 seconds, new in this build:
  - `thermal status 1 (light), headroom 0.86, app in the background or screen off`;
  - `12.4 of 147.4 GB of the setup's files read (8 %); at this rate about 14 h more to read the rest`;
  - per program `rpf.exe running, 558% of a processor, 14 threads, 1299 MB, in 1.0 MB/s, out 3.1 MB/s`;
  - `storage: 2.0 MB/s read, 0.5 MB/s written`;
  - `the busiest is in cpuset /top-app and may run on processors 0-7`.
- **The background test:** the `out` figure of the busiest program and its `% of a processor` are the same in lines that say `app on screen` and lines that say `app in the background or screen off`, and the cpuset line does not change to `/background` or fewer processors.
- No line says `stopped` unless you pressed **Pause**. If one does, the next line is `WARNING: guest processes are in Linux stopped (T) state …` and the programs are resumed.
- The app's swap does not jump when Diag's share sheet opens.

## Each point of the brief, and what became of it

| The brief | Verdict | What was built |
|---|---|---|
| Bug 1: after **Diag** every Wine program was `stopped` and swap rose by 1.6 GB | **Right, and the cause is read in the code** [doc]. `MainActivity.onPause` calls `XEnvironment.onPause`, which sends `SIGSTOP` to every Wine program unless the container's Suspend Behavior is Never suspend; the default keeps them stopped until Resume. The swap rise fits stopped programs whose memory Android then moved out [inferred] | An installer session runs as Never suspend (`F7Installer.suspendPolicy`). The container's own setting is untouched and applies to the game again afterwards |
| 1.1 Never stop on `onPause`, `onStop`, Diag, the menu, share sheets; a monitor that warns on state `T` and sends `SIGCONT`; a "Pause Install" switch | **Taken, all of it** | Never suspend covers every one of those paths, as they all go through the same policy. The 30-second monitor counts stopped programs, writes the warning in the brief's words and resumes them. **Pause** is on the strip |
| 1.1 Keep the foreground service and the partial wake lock | **They were there, and both had a six-hour end** [doc] | The wake lock ended six hours after it was taken: the monitor renews it every half hour. The service was a data-sync service, which Android 15 and later end six hours after the app was last on screen and may end the app with (`ActiveServices.onFgsTimeout`, Android 16's source): it is now a special-use service, which has no such limit |
| Bug 2 and 1.2: `TSOEnabled 0` and `SMCChecks 0` as the default for unpackers, `EnableCodeCachingWIP 1` | **Not as the default.** Three separate answers follow | — |
| … `TSOEnabled 0` | **Stays a choice by hand.** FEX's own text for the option: "Highly likely to break any multithreaded application if disabled" [doc]; your unpacker ran 14 threads. On this phone Rockstar's launcher failed with TSO off and worked with it on (chain D8.17, D8.18) [F7]. An unpacker that goes wrong this way writes bad data and says nothing, in a 209 GB install. And nothing measured says it is the brake: the run with the careful settings and the run with FEX's defaults showed the same 0.3–0.6 MB/s at the only counter there was | **Fastest** on the sheet already gives `rpf.exe`, `xtool.exe`, `cls-…` and 20 more names `TSOEnabled 0`; it was not picked in your run. New: the strip and the trace show each program's own throughput, so Standard and Fastest can be compared in two five-minute runs |
| … `SMCChecks 0` | **No gain to be had** [doc]. In FEX's source only the `full` mode adds a check to translated code. Page tracking, the mode in use, acts only on memory that is writable and executable at once; a compiled unpacker has none while it works. Off, a program that rewrites its own code runs the old code | Available at your own risk: the container variable `F7_INSTALLER_FEX` (below) |
| … `EnableCodeCachingWIP 1` | **Would not speed up an install** [doc]. Switched on, FEX records which code ran; the cache itself is built afterwards by a separate compile step and helps the *next* start of the same program. GameNative switches the option itself and removes it from the environment | Not offered |
| "Strict TSO Unpackers" switch | **Exists**: the sheet's **Standard** (TSO on) and **Careful** | — |
| Bug 3 and 1.3: the setup's "Not Enough Disk Space" could be clicked through; find the old copy | **Right.** Inno Setup's own text ends "Do you want to continue anyway?" [doc] | The box becomes a notice with both figures in GB and what is missing. Before the install, when the setup is on a drive, the app looks in Download (three folders deep) for a file with the setup's name and size and names that folder and its size. **It deletes nothing**: a one-tap delete of 147 GB was not built |
| 1.4 Read and write counters from `/proc/<pid>/io`, and for the strip | **Taken, and it is the most useful point of the brief.** The `+14 MB per 30 s` in your trace is how much E: grew. An unpacker that builds a 4 GB archive in memory (`-m4g`) writes nothing for minutes, so that figure says little about its speed [inferred] | Per program what it takes in and passes on through files and pipes; for all programs what storage read and wrote; the share of the setup's files read and a rough time for the rest; the strip shows `rpf.exe 5.6 cores, out 3.1 MB/s` |
| 2.1 `process.start` with the effective `TSOEnabled`, `Multiblock`, `SMCChecks` | **Answered without a Wine change.** 7021 already says whether a program found a file of its own (`fex_app_file`); which settings that file holds is quoted in the trace's `per-program files` and `Config.json:` lines | The summary's process table now says so under its header |
| 2.2 `WINE_F7_INSTALLER_MAX_CPUS` for console children only, off by default | **Off by default: taken. For console children only: still not built.** Your run at 558 % of a processor with nothing going wrong is the evidence that a limit is not needed. A limit for some programs only needs new code where Wine starts a program, for a case nothing has shown yet | Default **All**; 6 and 4 stay on the sheet; the variable still outranks the sheet. The 30-second line now carries the thermal status, which is what would show a need |
| Memory | Not in this brief, changed all the same | Default **All**: the one setting a long unpack has run with, twice. 10 GB was my untested middle value |
| Verification: no `stopped` on Diag or screen lock, no swap jump | The build is made for exactly this; **not run on the phone** | — |
| Verification: with TSO and SMC off, E: climbs well above +14–16 MB per 30 s | **The yardstick is the wrong one** (see 1.4). Use the `out` MB/s of the same program in two runs | — |

## The owner's own emulator options: `F7_INSTALLER_FEX`

For a test of exactly the brief's set: the game entry › the menu › **Edit container** › **Environment** › **+**, Name `F7_INSTALLER_FEX`, Value for example `SMCChecks=0` (with **Fastest** on the sheet that gives the listed unpackers `TSOEnabled 0` and `SMCChecks 0`).

- It applies to the listed unpackers' files only, with Standard and Fastest; never to the setup itself, and not with Careful.
- Six options are taken: `TSOEnabled`, `VectorTSOEnabled`, `MemcpySetTSOEnabled`, `HalfBarrierTSOEnabled`, `Multiblock`, `SMCChecks`. Anything else is named in the trace as not taken.
- The trace writes a WARNING for `TSOEnabled=0` and `SMCChecks=0`.
- With Fastest, a busy program that is not on the list is named once in the trace, with the variable that adds it (`F7_INSTALLER_HELPERS`).

## Installing in the background: what is known

- **What stopped it, read in code** [doc]: GameNative's suspend (above); the data-sync service's six hours; the wake lock's six hours. All three are closed in patch 0070.
- **What the phone itself may still do** [inferred, nothing measured]:
  - An app in the background is given less of the processor than the app in front. Wine's programs are started while the app is on screen and most likely keep that standing, because Android moves only the app's own process between its groups, not programs the app started. The new cpuset line shows whether that holds on this phone.
  - Samsung's battery manager can put an app that is not **Unrestricted** to sleep. The sheet checks the setting.
  - Android ends surplus child programs past 32 on the phone unless **Disable child process restrictions** is on.
- **Heat:** with the screen off the phone runs cooler than with it on. **Dim** is the next best.
- **Not solved by any setting:** time. 209 GB at the 0.5 MB/s E: grew by in your trace would be about five days; at 5 MB/s, about half a day [inferred from the brief's figures]. The new counters will show which of the two is nearer the truth.

## A lead, not a plan

If the Chromebook has an Intel or AMD processor, its Linux can run the same setup under Wine without any emulation, onto the SSD (500 GB holds the 147 GB setup and the 209 GB game), and the phone then only points E: at the installed folder (patch 0069 does that). Wine 11.16 or later has the fix for the unpacker's memory search. Untried; it would turn days into hours [inferred].

## What was checked, and how

| Check | Result |
|---|---|
| The chain | Nothing on suspending or stopping; on TSO: D8.17, D8.18 (this phone), D13.57, D17.21 (FEX's and GameNative's own texts) |
| The pool (last run 13 Dec, 01:36 UTC) | No GameNative or FEX change that touches suspending, the installer or these options |
| GameNative's code at `c1dc119` plus the F7 patches | `MainActivity.onPause`, `XEnvironment.onPause` and `pauseGameProcesses`, `ProcessHelper.pauseAllWineProcesses` (`SIGSTOP`), `Container` suspend policies and their strings |
| FEX's source at `80efa77` | The option texts; where `SMCChecks` acts (`Core.cpp`, `InvalidationTracker.cpp`); how the code cache is filled and loaded under Wine (`ImageTracker.cpp`) |
| Android 16's source (`android16-release`) | `ActiveServices.onFgsTimeout` and `getTimeLimitedFgsType` (only data-sync and media-processing services are limited; counted from the app's last time on screen); `ForegroundServiceTypePolicy` (special use needs one ordinary permission) |
| Inno Setup's source | The text of the disk-space box (`Files/Default.isl`) |
| A web search on what TSO costs | No controlled figure for the gain from switching it off turned up; a search summary only, no page read [report] |
| The app's rule tests | 55 pass on the computer, the new ones included |
| All seventy app patches on a clean GameNative tree | Apply without a conflict; the tree is the one that was tested |
| The kit's tests | 204 pass |
| **Not checked:** anything on the phone | The freeze fix, background running, the new counters and the space notices have not run. The evidence from the phone in this page is the owner's account of one session; its logs are not in this repository |

## The build

Built by the **GameNative F7 build** workflow, run 92, from commit `2455b79a` (GameNative `c1dc119`, patches 0001 to 0070): the unit tests, the signing check and the hand-over passed. The APK is `GameNative-F7-d24f48a-app-modern-release.apk` (168,707,735 bytes), SHA-256 `88426f20aa74553385f1d7bce838cc9327fbb0075807dbba56b6edb540bf3ea7`, joined from the two parts on `refs/builds/gamenative-f7` and checked against that ref's `SHA256SUMS`. Its install check next to the official app on an emulator was still running when this was written. Not run on the phone.
