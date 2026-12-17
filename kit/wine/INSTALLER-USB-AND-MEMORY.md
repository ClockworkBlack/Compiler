# The install that failed in four seconds, and installing from a USB drive: the third brief, checked and built (13 Dec 2026)

> **Corrected the same day, after the run on patch 0069:** told of all its memory and with no processor limit, the setup unpacked for minutes (the owner's account). The defaults of this page, **4 processors** and **10 GB**, never ran and are withdrawn: patch 0070 starts with **All** and **All**. The run also froze when the app's screen was covered; that, and installing in the background, are in [INSTALLER-BACKGROUND-AND-STOPPED.md](INSTALLER-BACKGROUND-AND-STOPPED.md).

**The result first.**

- **The setup and the game can now be on the USB drive.** GameNative F7 with patch 0069 reads a setup straight from a drive on the phone's USB port, can install onto the drive, and can run a game from it. Nothing of this has run on the phone yet.
- **The failure after the last build was most likely caused by that build's own default**, the 6 GB of memory it told Windows programs of. The owner's account of the run on F7 Wine 7020 (its logs are not in this repository): the setup failed within about four seconds of starting on one archive, with ISDone.dll's box "Unarc.dll returned an error code: -11", where on 7019, told of all 15 GB, the same archive had unpacked for minutes. A repacked setup that is told of 8 GB or less may switch itself to a low-memory mode; this one did, and that mode failed [inferred from the two runs; the setup's script is unread]. **The default is now 10 GB**, and nothing in Wine limits memory unless it is asked to.
- **Two things I wrote before were wrong and are withdrawn.** The earlier note told you to tick the setup's own "limit memory" box; leave it **unticked**. And the kit said a USB drive is read at `/storage/<name>`; on a Samsung phone it is only at `/mnt/media_rw/<name>`, and a setup picked there as a file was not found.
- **Three of the brief's points are not built as asked**, each for a reason given in the table below: a processor limit for the unpackers only (the limit is for the whole session), `SMCChecks 0` for unpackers (refused: it can run stale code), and writing emulator files for programs as Wine starts them (replaced by turning the settings round, which needs no list of names).
- **Made:** F7 Wine **7021** (patch 0018) and GameNative F7 with patch **0069**. The build record is at the end of this page.

## What to do on the phone

**Before the first run**

1. Install the new GameNative F7 APK over the old one (containers and games stay).
2. Download `proton-11.0-2-arm64ec-7021.wcp` from this repository's **Releases**, then GameNative F7 › **Settings › Emulation › Wine/Proton Manager › Import .wcp Package** › **Install Package** (at *Untrusted Files Detected*: **Install Anyway**). Then the game entry › the menu › **Edit container** › **General** › **Wine Version**: `proton-11.0-2-arm64ec-7021`. 7020 also works with the new app: the app now always sets the memory figure itself.
3. Plug the drive in and wait until the phone shows it (My Files lists it).
4. Restart the phone if it has been on for long.

**Run the setup from the drive**

5. The game entry › the menu › **Run Installer / Setup.exe…**. A plugged-in drive has its own line: **Programs on … (USB drive or card)…**. Tap it and pick the setup from the list (it looks three folders deep). **Pick the setup's folder…** and **Pick the setup program…** work too.
6. If the app asks for **All files access**, allow it. If it then says **The drive cannot be read yet**, close GameNative F7 completely (Recents, swipe it away), open it and pick the setup again: Android lets an app into a USB drive only from the app's next start.
7. The sheet now says where things are, for example "read where it is, on a USB drive or card (exfat) (a first read: 310 MB/s)" and "E: is the app's own storage". Leave the choices as they come:
   - **Processors the setup and its unpackers see:** `4` (*withdrawn: now `All`*);
   - **Memory Windows programs are told of:** `10 GB` (*withdrawn: now `All`*);
   - **Emulator settings for the programs the setup starts:** `Standard`.
8. **Arm for the next Play**, then **Play**.
9. **In the setup's own wizard, leave any "limit memory" box unticked** (for example *Limit installer to 2 GB of RAM usage*). If the setup ticks it by itself, untick it.
10. After five minutes press **Diag** on the strip and send the zip, or paste the last three `F7 installer` lines of `launch-trace.txt`.

**Where to install (drive E:)**

- **Best first try: read from the drive, install to the phone.** E: stays in the app's own storage, which is the phone's fast internal storage, and the drive is only read. The sheet warns if the phone has less free space than 2.2 times the setup's folder.
- **If the phone has not the room: install onto the drive.** The menu › **Run Installer / Setup.exe…** › **Install folder E: (…)…** › **Use … (USB drive or card) for E:**. The app makes the folder `GameNative-F7/<game>` on the drive and tests that it can write there. The drive then reads and writes at once, which is slower. The setup's temporary files stay on the phone either way.
- **To play from the drive after installing to the phone:** move the game's folder to the drive with My Files so that it sits in `GameNative-F7/<game>/` as it sat in E: (for an Inno Setup repack that is the folder `Game`), then **Install folder E: (…)…** › **Use … (USB drive or card) for E:**. E: follows at once and the app says whether it found the game's folder there. **Back to the app's own storage for E:** undoes it.

**What a drive needs**

- **exFAT.** FAT32 cannot hold a file over 4 GB; the sheet and the trace warn when E: is on one. Formatting empties the drive.
- **It must stay plugged in** for the whole install, and while a game on it runs. Do not move the cable; fold and unfold gently. If it drops out, the app says so once and the install has to be started again. (*Changed the same day for a setup that only reads from the drive: with F7 Wine 7023 and patch 0071 the setup waits for the drive and the drive may be unplugged to charge: [INSTALLER-UNPLUG-AND-RESUME.md](INSTALLER-UNPLUG-AND-RESUME.md). It still holds for an install onto the drive and for a game run from it. And from F7 Wine 7024 with patch 0072 a setup started again picks up where it stopped instead of starting over: [INSTALLER-PICK-UP-WHERE-IT-STOPPED.md](INSTALLER-PICK-UP-WHERE-IT-STOPPED.md).*)
- **Power.** The drive holds the phone's only port and is fed by the phone, so the phone cannot charge unless the drive is on a USB-C hub with power pass-through. Start a long install with a full battery; the app warns at 50 % and again at 20 %.
- **Before unplugging**, use the phone's own **Unmount** for the drive.

**What good looks like in the trace**

- `storage: S: is on a USB drive or card (exfat), E: on the phone's storage (f2fs); battery 96 %, not charging; … this process has the external_storage group that opens it`;
- `WINE_F7_MAX_PHYS_RAM_MB=10240` and `WINE_CPU_TOPOLOGY=4:0,1,2,3`; in `session-events.jsonl`, `"phys_mb":10239` and `"cpus":4,"host_cpus":8`;
- `per-program files: standard … The setup's own names (Setup.exe, setup.exe, …) get { "Config": { "Multiblock": "0", …`; on 7021 each `process.start` line says `"fex_app_file":"found"` for the setup and `"none"` for an unpacker;
- no ISDone.dll box in the first minutes; the archive that failed in four seconds unpacks;
- `F7 sound 20s` says the server is up; every `F7 installer` line lists programs by name.

**If the box comes again:** the trace now has, right after the box, the lines `before the error:` with every program started and every exit code other than 0 in the three minutes before it, and `ai-summary.md` has the same in section 4. Send the zip. Then try **Memory** `All` once: it is the setting of the run that unpacked.

## Each point of the brief, and what became of it

| The brief said | Verdict | What was checked | What was done |
|---|---|---|---|
| The 6 GB default made the setup pick its low-memory branch, and that branch fails on one archive | **Most likely right, and the 6 GB was this kit's own choice** [inferred]. Two runs differ in the memory figure and in the result; the setup's script is unread, and "a known upstream bug" in that branch is the brief's claim, with no source found | The two accounts; this kit's note of the same day had named the risk ("a setup that checks for 8 GB would complain at 6 GB") and still chose 6 | Default 10 GB; 6 GB stays in the sheet, marked ⚠ |
| With `WINE_F7_INSTALLER=1`, Wine must not limit memory by itself | **Right** | Patch 0017's `hacks_init` | Patch 0018 removes the built-in 6 GB. On the computer build a setup's session is told of all the memory, and `ram_cap_mb` reads "none" |
| An explicit `WINE_F7_MAX_PHYS_RAM_MB` still limits; available memory is at most the limit less 512 MB | **Already so** | The computer build: 10240 gives 10,239 MB total and 9,728 MB available | Kept |
| Default 10240, or no limit, with a choice in the sheet; the container's own value wins | **Taken** | — | The sheet: 10 GB, 12 GB, All, 6 GB ⚠. The app always sets the variable, `0` for All, so 7020's built-in 6 GB can never apply. A container value of 8192 or less gets a WARNING line |
| Limit the processors of console unpackers only (`WINE_F7_INSTALLER_MAX_CPUS=4`), the setup keeps 8 | **The goal is taken, the scope is not.** The limit is for the whole session: the setup too sees 4. A per-program count needs new code where Wine starts a child program; the session-wide switch (`WINE_CPU_TOPOLOGY`) exists, was in the sheet already, and a setup's own threads are few | `F7InstallerRules.cpuTopology`; xtool's thread count follows the processors Windows reports (xtool 0.7.9's source, read for the second brief) | Default 4 of 8 (the sheet: 4, 6, All). The container variable `WINE_F7_INSTALLER_MAX_CPUS` is honoured and outranks the sheet (0: all). `process.memory` gains `host_cpus` |
| FEX's per-program lookup is case-sensitive: `CLS-srep_x64.exe` and `rz-1.03.7-stdio.exe` missed their lower-case files | **Not supported by what could be read.** Upstream FEX asks Wine for the file with a DOS path and the case-insensitive flag, and Wine then finds a file whatever its case. `rz-1.03.7-stdio.exe` was on the list in exactly that spelling. GameNative's own FEX build is unread, so the phone decides | FEX at `80efa77` (`Source/Common/Config.cpp`, `Source/Windows/Common/CRT/IO.cpp` and `WinAPI/IO.cpp`); the computer build: a program named `CLS-srep_x64.exe` with only `cls-srep_x64.exe.json` on disk reports the file found | 7021 records `"fex_app_file"` (found, none, unknown) in every `process.start`, asked the way FEX asks. The summary shows it per program |
| Write a program's FEX file as Wine starts it, or list more names | **Replaced by something simpler.** A list always misses a name. The container's `Config.json` now holds FEX's defaults for *every* program, and the setup's own names, known when it is picked, get the careful set through files | `F7InstallerRules.sessionFexEnv`, `setupConfig`, `setupProgramNames` | Standard: no list at all. Careful: the careful set for all. Fastest: files for the known unpackers, each `cls-` name also as `CLS-` |
| The unpackers fell back to `Multiblock 0`, `VectorTSO 1`, `MemcpySetTSO 1` | **Cannot be seen in that log either way.** `process.start`'s `fex_*` fields only read the environment, and with the settings in `Config.json` they read "unset" for every program | `f7diag.c` | The summary's table says so above its columns, and has the new "FEX file" column |
| `"SMCChecks": "0"` for unpackers | **Refused again.** With no code checks, a program that writes code and then runs it (a packed helper does so as it starts) runs the old code: a wrong result with no error | FEX's option text | Page tracking (1) for every program, as before |
| `F7 sound 20s` ran before the sound server was started and called it down | **Right** | `F7SoundCheck.start` slept 20 s from the session's start; the server is started in `startEnvironmentComponents`, 22 s in on the phone | The 20 s and 90 s count from the moment the app has started the server |
| Every 30 s line said "no answer from the guest's helper in time" | **Right, and expected under load**: the helper is one of Wine's programs and waits its turn | `F7PadHold.processNames` waited 2 s | It waits 4 s, and when there is no answer the line lists the programs from the phone's own process list, which never waits |
| The rollback pushed the failing program out of the log's tail; snapshot the last events at the error box | **Right** (the summary reads the whole event file, but its process table shows the first 25 and last 15 starts) | `F7DiagRules.summary` | At the first error box (the stop icon, or ISDone or Unarc in its caption or text) the starts, failed starts and non-zero exits of the three minutes before it go into the trace at once, and into section 4 of the summary |
| The one-set-up guard and the in-memory sections worked (`9 in memory, 0 tmpmap files`) | **Taken as told** [F7, the owner's account] | — | Recorded as an account |

## The USB drive: what is known

- **Where Android puts it** [doc]. Android's volume daemon mounts a drive on the USB port at `/mnt/media_rw/<id>`, exFAT or FAT32. A drive the system does not mark visible to apps gets no `/storage/<id>` view. An app with All files access is given the group `external_storage` "to access USB OTG volumes on /mnt/media_rw", when its process starts (AOSP `android16-release`: `system/vold/model/PublicVolume.cpp`, `ProcessList.computeGidsForProcess`).
- **Samsung** [report, other phones]. GameNative's own code says Samsung phones (it names the Galaxy S25 Ultra and Z Fold6) mount USB drives only there, and that the app can read and write them with All files access. The Fold 7 is unread: the first run on it is the test.
- **Programs run from it.** The drive is mounted without permission to run programs, as Download is; Wine reads a Windows program into memory instead, as it has done for every setup run from Download.
- **Speed** is not measured. The sheet's "first read" figure is a two-second sample; data the phone read a moment ago comes from memory and reads faster than the drive.
- **Not known:** whether Samsung keeps the drive mounted through a fold or a long screen-off; how the phone behaves at the drive's power draw on a low battery.

## What was checked, and how

| Check | Result |
|---|---|
| Wine patches 0001–0018 applied with `git am` on a clean tree at the base | all apply; the tree equals the one that was built |
| Computer build of the patched Wine (ntdll, kernelbase 32- and 64-bit) | builds with no warning |
| A setup's session with no memory variable | told of all the computer's memory; `ram_cap_mb` "none" |
| `WINE_F7_MAX_PHYS_RAM_MB=10240` | 10,239 MB total, 9,728 MB available; `ram_cap_mb` "10240" |
| A program named `CLS-srep_x64.exe`, only `cls-srep_x64.exe.json` in the home folder's `.fex-emu/AppConfig` | `process.start` has `"f7":18`, `"fex_app_file":"found"`; a program with no file: `"none"` |
| GameNative patches 0001–0069 applied with `git am` on a clean tree at `c1dc119` | all apply |
| The app's rule tests (`F7InstallerRulesTest`, `F7DiagRulesTest`) | 46 pass on the computer, the new ones included: 10 GB default, four processors, the turned-round settings, the setup's names, `/mnt/media_rw` paths and filesystems, the battery rule, programs from the process list, the error-box rule and the list before it |
| **Not checked:** anything on the phone. A USB drive on the Fold 7, the 10 GB run, whether GameNative's FEX finds the setup's files, and the new messages have not run |

## The builds

Made on 13 Dec 2026, both handed to the owner:

- **F7 Wine 7021** (patch 0018): run 130, prerelease `f7-proton-11.0-2-arm64ec-7021-run130`, `proton-11.0-2-arm64ec-7021.wcp` SHA-256 `4f093682…683538e` (matches the build's `SHA256SUMS`). The build's checks pass, the new `host_cpus` and `fex_app_file` strings among them.
- **GameNative F7 with patch 0069**: run 91 (it compiles, its unit tests pass, the side-by-side install check passes), `GameNative-F7-4fe7a4d`, SHA-256 `436d464d…673df6`, on `refs/builds/gamenative-f7`. Run 90 built the same patch before its last change (the group check for a drive that cannot be read yet); use run 91's file.
