# Picking a setup up again after a stop or a lost drive: what can be built, and what cannot (13 Dec 2026)

> *Corrected the same day:* a setup whose programs ended **can** now be picked up where it stopped, the earlier try's files on E: included, with F7 Wine 7024 and GameNative patch 0072: [INSTALLER-PICK-UP-WHERE-IT-STOPPED.md](INSTALLER-PICK-UP-WHERE-IT-STOPPED.md). The statements below that say otherwise are marked where they stand. The drive and battery parts of this note still hold.

**The result first.**

- **A lost drive no longer has to end the setup.** With the new F7 Wine (**7023**) and the new GameNative F7 (patch **0071**), a setup that reads its files from the USB drive waits when the drive goes away, by accident or on purpose, and carries on where it was when the drive is plugged in again.
- **So the phone can be charged in the middle of an install:** Pause, unplug the drive, charge, plug the drive in again, tap to carry on. The app pauses the setup by itself when the battery reaches 15 %.
- *(Overturned by 7024: [INSTALLER-PICK-UP-WHERE-IT-STOPPED.md](INSTALLER-PICK-UP-WHERE-IT-STOPPED.md).)* **A setup whose programs were ended cannot be picked up, by any build.** That is: the app was closed or crashed, Android ended it, the phone restarted or the battery ran empty, or the setup itself stopped with an error. It starts again from the beginning. **This includes the install that stopped under the earlier build.** I looked for a way round this and found none that I could stand behind; the reasons are below.
- **Nothing is downloaded again in any case.** The setup's files on the SSD are only read. What starts again is the unpacking.
- **Why it stopped before, most likely:** with the drive on the phone's only port the phone cannot charge, and an install of this size outlasts a battery. And if the drive ever lost contact, Android itself ended the setup: its storage service ends every program that still has a file open on a drive that goes away [doc: Android 16's source]. Both are what the new builds are for. Your logs of the stop are not in this repository, so this is a reading, not a finding.
- **Nothing of this has run on the phone.** The Wine side was tested on a desktop build with a test program; the Android side was compiled and checked by the build only.

## What each kind of stop means now

| What happens | With F7 Wine 7023 and the new app | Why |
|---|---|---|
| The drive is unplugged or loses contact while the setup reads from it | The setup waits; the strip reads **Drive unplugged: waiting**. Plug the drive in: it carries on | Wine no longer holds the drive's files open, so Android finds nothing to end, and a read waits for the drive (Wine patches 0019 and 0020) |
| You press **Pause**, or the app pauses at 15 % battery | Tap the dark screen to carry on, minutes or hours later | The programs are only stopped, not ended (patch 0070) |
| Another app in front, the screen off, a share sheet | The setup runs on | Patch 0070 |
| The app is closed or swiped away, crashes, or Android ends it | **Starts again from the beginning** (*on 7024: picks up, [INSTALLER-PICK-UP-WHERE-IT-STOPPED.md](INSTALLER-PICK-UP-WHERE-IT-STOPPED.md)*) | The setup's programs are gone, and with them where they were |
| The phone restarts or the battery runs empty | **Starts again** (*on 7024: picks up*) | The same |
| The setup stops with its own error box | **Starts again**, after the cause is dealt with (*on 7024: picks up*) | The same |
| The install that stopped under an earlier build | **Starts again.** Delete what it left in E: first (*overturned: on 7024 keep it; its files are checked and kept*) | The same; and files of an earlier try do not shorten a new run |
| The install goes **onto** the drive (E: on the SSD) and the drive is lost | **Starts again** (*on 7024: picks up once the drive is back*) | Files a setup writes must stay open; Android ends the programs |

## Why a stopped setup cannot carry on

*(Overturned the same day: the checksums are in each archive's own list of files, which F7 Wine 7024 reads: [INSTALLER-PICK-UP-WHERE-IT-STOPPED.md](INSTALLER-PICK-UP-WHERE-IT-STOPPED.md). Kept as written.)*

- **The setup has no way to start in the middle.** This kind of setup (Inno Setup with an unpacker behind it) reads its archives from the first byte to the last as one stream, and what it has unpacked so far, and where it was, lives only in the memory of its programs. When they end, that is gone. Run again, it begins at the first file and writes over what is there. A web search found no report of such a setup resuming [report: search summary, no page read].
- **Faking it is not safe.** I considered making the setup skip files that are already there. A file that was half written when the stop came looks finished by its name; telling the two apart needs each file's checksum from inside the setup, which only the setup's own code reads. A game installed with a silent gap fails later in ways that look like our bugs. I did not build it.
- **Freezing the programs to storage and waking them after a restart** (checkpoint and restore) is a root-level kernel feature on Linux, and no Fold 7 can be rooted (chain D10.6) [inferred: not tried].

**So the work went into not being stopped:** the two causes we can name, the battery and the lost drive, are the ones the new builds take away.

## What to do on the phone

**Once**

1. Download `proton-11.0-2-arm64ec-7023.wcp` from the prerelease named under "The builds" below, then GameNative F7 › **Settings › Emulation › Wine/Proton Manager** and import it.
2. The game entry › the menu › **Edit container** › **General** › **Wine Version**: choose **proton-11.0-2-arm64ec-7023**.
3. Install the new GameNative F7 APK over the old one.

**Before the new run**

4. *(Overturned by 7024: keep those files, [INSTALLER-PICK-UP-WHERE-IT-STOPPED.md](INSTALLER-PICK-UP-WHERE-IT-STOPPED.md), step 4.)* Delete what the stopped install left behind: the game entry › the menu › **Run Installer / Setup.exe…** › **Install folder E: (… GB in the app's storage)…** › **Delete what is installed in E: (… GB)…**. The sheet now says how much an earlier try left there. The setup needs that space, and those files save no time.
5. The settings from the last note still hold: **Settings › Apps › GameNative F7 › Battery › Unrestricted**; **Settings › Developer options › Disable child process restrictions** on; a full battery.

**Start, and test the unplug early**

6. Start the setup as before. The sheet should say: "The drive may be unplugged while the setup runs, to charge the phone or by accident: the setup waits until it is plugged in again."
7. **In the first ten minutes, try it once on purpose**, while little is lost if it fails: press **Pause** on the strip and wait two seconds. The dark screen must say **"Nothing holds the drive: it can be unplugged and plugged in again, and the setup waits for it"**. If it names a program instead, do not unplug: send me that line.
8. Unplug the drive, wait ten seconds, plug it in again, wait until the phone shows the drive again, and tap the dark screen. The strip's figures should move on from where they were. If they do, the long run is safe to charge the same way.

**Charging during the install**

9. Press **Pause** (or let the app pause at 15 %), read "Nothing holds the drive", unplug the drive, plug the charger in.
10. When charged: unplug the charger, plug the drive in, wait for the phone to show it, tap the dark screen.
11. The setup stands still while it is paused, so charging time is added to the install. A USB-C hub that passes power through, or a wireless charger, would let it run while charging; neither has been tried on this phone, and a hub's own contacts are one more thing that can lose the drive.

**If the drive drops out by accident:** leave the app open, plug the drive in again and wait. Do not end the session. Pausing first is safer than pulling the cable during a read, but the read is built to survive either.

## What good looks like in the trace

- At the start: `WINE_F7_DETACH=/mnt/media_rw/<id> (F7 Wine 7022 and later: what the setup reads from the drive is not held open, …)`, with no WARNING after it about an older Wine.
- In the Wine-side event log: `"f7":20` and `"detach":"/mnt/media_rw/<id>"` in each `process.start` line.
- In every 30-second line: `nothing holds the drive: it can be unplugged and plugged in again, and the setup waits for it`.
- After an unplug: `WARNING: the drive is unplugged: the setup waits for it. Plug it in again to carry on`, later `the drive is back after N s: the setup carries on`.
- In Wine's own output: `f7detach: the drive is away, waiting for it (…)`, then `f7detach: the drive is back (…)`. In the seconds before Android has taken the drive away it can also say `f7detach: the drive answers with errors, waiting for it (…)`.

**What bad looks like:** a 30-second line that says `1 program holds the drive, and Android ends it if it is unplugged: …` (send it to me: it names the program and the file); `f7detach: … is held open on the drive` in Wine's output (a file over 128 MB was mapped into memory; while it is, the drive must stay); `f7detach: … is not the file that was opened` (the drive that came back is not the one that left).

## The limits, plainly

- **Only what the setup reads is protected.** With E: on the drive, the drive must stay plugged in, and the sheet says so.
- **A file the setup maps into memory.** Up to 128 MB it is copied to the phone's own storage first; a larger one is held open on the drive for as long as it is mapped. The test setup's kind reads its archives with ordinary reads, so I expect none; the 30-second line shows it if I am wrong.
- **The seconds between the cable coming out and Android taking the drive away.** The drive's folder is still there and answers with errors. Wine now waits up to two minutes in that state (patch 0020; 7022 gave up after ten seconds). How long the state lasts on this phone is not measured.
- **An old Wine.** With a Wine older than 7022 in the container the app says the drive must stay plugged in. 7022 has the drive mode without the two minutes of patience: use 7023.
- **The same drive must come back**, with the same files. A file whose size changed is refused, never read.
- **The phone's own behaviour during a long pause** (whether it puts the port to sleep, or ends a paused app after hours) is not known. Patch 0070's keep-awake stays on during a pause.

## What was checked, and how

| Claim | How it was checked | Label |
|---|---|---|
| Android ends programs that hold a drive's files when the drive goes away | Read in Android 16's volume daemon (`system/vold`, branch `android16-release`): `PublicVolume::doUnmount` calls `KillProcessesUsingPath` for the `/storage` side and `ForceUnmount` for the others, `/mnt/media_rw/<id>` last; when the unmount fails they signal every process with a path under the mount point among its open files, mappings, working directory, root or program file: SIGINT, SIGTERM, then SIGKILL, five seconds apart | [doc] |
| Without the drive mode, Wine's server and each program hold the drive | A desktop build of F7 Wine with a test program reading from a folder that stands in for the drive, and the same look at `/proc` once a second: two or three holders in all 12 looks | [other] an x86-64 Linux desktop build |
| With `WINE_F7_DETACH`, nothing holds the drive | The same run with the variable: no holder in 12 of 12 looks, with a small mapped file, an open folder, the working directory on the drive and a child program started from it; every byte read was right | [other] the same |
| A read waits for the drive | The folder moved away for six seconds during a sequential read, during opens, attribute queries and listings, and while a child read: each waited and finished, no byte wrong | [other] the same |
| A drive that answers with errors before it is gone | A shim made every file below the folder answer EIO for 15 s, then the folder was away for 5 s: the read test, the open and listing test and the child all finished with every byte right | [other] the same |
| Reading costs no time | 300 MB read in 0.83 s without and 0.84 s with the variable | [other] the same |
| A mapped file over 128 MB is held open and says so | The test maps a 300 MB file: data right, and the look finds the server and the program on that file | [other] the same |
| The app's rules (the variable, the Wine check, holders, the words, the battery pause) | 62 unit tests of the two rule files, Kotlin 2.0.21 on a desktop JVM | [doc] |
| An unplug on the phone | **Not run** | open (IHO19, IHO20 in the staged chain lines) |

**Where each point came from.** The chain held nothing on unplugging or resuming; its line on no root (D10.6) rules out the freeze-to-storage route. The source pool (last run 13 Dec) had nothing on it. The rest came from sources read for this note: Android's vold, Wine's server and ntdll, and a web search that found no resumable setup of this kind.

## The builds

- **F7 Wine 7023** (patches 0019 and 0020): run 139, prerelease `f7-proton-11.0-2-arm64ec-7023-run139`, file `proton-11.0-2-arm64ec-7023.wcp` (98,923,354 bytes), SHA-256 `f768a07e9fbed5ae06a9c067aaf443bbeec51081db3986372190a42522f467e0` (matches the build's `SHA256SUMS`). The build's checks pass. The earlier build, 7022 (run 137, patch 0019 only), is the same without the two minutes of patience: use 7023.
- **GameNative F7** (patches 0001 to 0071, on `c1dc119`): run 93 on the same commit as the Wine build, `GameNative-F7-395fdbb-app-modern-release.apk` (168,719,387 bytes), SHA-256 `b9304582ad32ab5aff12cf0970e2051d9ef583c56788e94f143e6e0fc659d04b` (matches the build's `SHA256SUMS`). Compiled, unit-tested and signed by the build; the emulator install check beside the official app was still running when this was written.
- Nothing of either has run on the phone.
