# Picking the setup up where it stopped, the 7.7 GB already on E: included (13 Dec 2026, updated 14 Dec)

**The result first.**

- **You wrote on 14 Dec that the setup "just rewrites or overwrites" what is on E: when you start it again.** No log came with it, so I cannot say for certain why. The most likely reason is the plainest one: **the game's own Wine was not 7024 or later.** On an older Wine the sheet says *"the setup starts from the beginning and writes over these files"*, which is what you describe, and the earlier steps left it to you to set the Wine by hand in Edit container. [inferred]
- **What I changed on 14 Dec:**
  1. **The sheet moves the game to the right Wine for you.** A ticked box, *"Switch this game to proton-11.0-2-arm64ec-7025…"*, shows when the game's Wine is older and 7025 is imported (GameNative F7 patch 0073).
  2. **F7 Wine 7025** (Wine patch 0022) also picks up a setup whose call to the unpacker asks no overwrite question. 7024 picked up only a call that says "write over everything"; what your setup's call says is unread, so 7025 takes both. It also **says why when it leaves a call alone**.
  3. **A "Resume:" line above the strip tells you, while the setup runs, what the pick-up is doing:** archives skipped, files kept, and the one thing that can look like rewriting but is not (next point). The same words are in the Diag summary (section 1) and in the trace.
- **What can look like rewriting but is not:** for the archive the stop cut through, the unpacker has to **read that archive through again, from the start of its part, up to the files it lacks**, at its usual speed. **It writes nothing to E: while it does** (the strip's *out* figure for the busy program stays near 0 although its cores are busy), and it takes about as long as unpacking that stretch took the first time. FreeArc cannot enter a compressed part in the middle, so no Wine build can skip this. The Resume line says how many GB it reads again.
- **The rest holds as before:** archives the earlier try finished are skipped; the files of the cut one are checked against the archive's own checksums (CRC-32) and kept when right; **do not delete E:**; no root; nothing is downloaded again.
- **Nothing of this has run on the phone.** The desktop tests (below) use FreeArc's real `unarc.dll`; your setup's own call and archives are untested.

## What to do on the phone

**Once**

1. Download `proton-11.0-2-arm64ec-7025.wcp` (the prerelease named under "The builds"), then in GameNative F7: **Settings › Emulation › Wine/Proton Manager**, import it.
2. Install the new GameNative F7 APK over the old one. The containers, E: and its files stay.
3. The game entry › the menu › **Run Installer / Setup.exe…**. If the game's Wine is older than 7025 the sheet shows a ticked box, **"Switch this game to proton-11.0-2-arm64ec-7025…"**. Leave it ticked and press **Arm for the next Play**: the message says *"The game's Wine is now proton-11.0-2-arm64ec-7025."* (By hand it is the game's menu › **Edit container** › **General** › **Wine Version**; the app does the same thing. At the next Play GameNative sets the new Wine's Windows folder up again inside the container, as it does whenever you change the Wine there; E: is outside the container and is not part of that [read in GameNative's code].)
   - No box and the sheet says to import 7025: step 1 did not take, or the app is not the new one.

**Starting the setup again**

4. **Do not delete what is in E:.** The sheet should say **"E: already holds 7.7 GB of an earlier try … Keep it. This Wine checks every file there…"**. If it says the Wine is older, step 3 did not take.
5. Install into **the same folder with the same choices** as last time. With the sheet's Inno Setup box ticked, as before, that is `E:\Game`. Another folder, or other components or languages, makes the check find nothing to keep, and the setup unpacks everything.
6. **If the setup says it lacks disk space:** it counts free space without knowing that its own files are already there. Read the app's notice: **"Answer Yes (continue anyway)"** when the files already on E: cover the shortfall with 1 GB to spare; **"Answer No"** when they do not, and then free space first.
7. The settings from the earlier notes still hold: **Settings › Apps › GameNative F7 › Battery › Unrestricted**; **Settings › Developer options › Disable child process restrictions** on; a full battery; the drive steps of [INSTALLER-UNPLUG-AND-RESUME.md](INSTALLER-UNPLUG-AND-RESUME.md).
8. **Look at the Resume line a minute or two into the setup's unpacking** (the table below), and after a few minutes tap **Diag** and send me the summary. That one summary tells me which of the causes it was.

## Reading the Resume line

It sits just above the strip (and under the status on the pause and dim screens). It changes as the setup moves from archive to archive.

| The line says | It means | What to do |
|---|---|---|
| **Resume: off, this game's Wine (…) is older than F7 Wine 7024: a stopped setup starts from the beginning** (or "is not an F7 Wine", or "WINE_F7_RESUME is switched off in this container") | The pick-up cannot work in this session | Leave the game, open the sheet again, tick the switch box (or set the Wine by hand), start again |
| **Resume: on, waiting for the setup's first unpacking** | Nothing has been handed to the unpacker yet | Wait; the setup's own steps before unpacking run first |
| **Resume: 2 archives already done, skipped (4.9 GB)** | Archives the earlier try finished, skipped without being read again | Good |
| **… checking the 36 of 40 files already on E: (reading them, not writing)** | The check of a cut archive's files, against its CRC-32 list | Wait; it only reads |
| **… 31 files kept, unpacking the other 5; the unpacker reads 1.2 GB of it again to reach them (not rewritten)** | The archive the stop cut through: 31 files are whole and stay; the unpacker is decoding its part from the start to the 5 missing ones | Normal. Expect a stretch with nothing written to E:, about as long as unpacking 1.2 GB takes |
| **… nothing of it on E: yet, unpacking** | An archive the earlier try never reached | Normal for every archive after the one that stopped |
| **… unpacking in full (a file it was recorded with has changed or is gone / none of the files on E: match this archive)** | That archive is unpacked from the start | If "none of the files … match": other folder or other choices than last time (step 5). Otherwise send me the summary |
| **Resume: 1 call not picked up (…; call x …)** | Wine left a call of the setup alone and names the reason and the call's options | Send me the summary: the call is the first sight of how your setup really calls the unpacker |
| **Resume: on, but the setup has written more than 1 GB and Wine has not seen it call FreeArc's unarc.dll…** | After two minutes of writing: the setup unpacks some other way | It cannot be picked up; send me the summary |

**Reading again, or writing again?** Two figures on the strip tell. The busiest program's cores are shown with its **out … MB/s**, what it writes. Cores busy and *out* near 0: the unpacker is decoding, not writing (the re-read above). *Out* at tens of MB/s while **written** stays near 0: files are being overwritten in place (same size, so the free space does not change), a true rewrite, and the Resume line should say why. If E:'s size in the 30-second trace lines falls, the setup itself cleared its folder first.

## What good looks like in the trace and the summary

- At the start of the trace: `WINE_F7_RESUME=1 (F7 Wine 7024 and later: …)`, with no WARNING after it. Every 30 s, when the line changed, a trace line `Resume: …`; at the end `resume at the end: …`.
- In the session summary (**Diag**), section 1, **"Picking the setup up (F7 Wine):"**: what became of every archive (skipped, picked up in part with the files kept and unpacked and the GB the unpacker read again, unpacked in full, calls not picked up), or the reason nothing was picked up (not an F7 Wine, older than 7024, switched off, or no unpacker call seen). Section 5 lists the `resume.*` events per archive.
- In the Wine-side event log: `"f7":22` in each `process.start` line on 7025 (`"f7":21` on 7024).

## The limits, plainly

- **Only setups that unpack with FreeArc's `unarc.dll`**, as Inno Setup repacks with ISDone do (your setup does: chain-inbox IHD1), from a 32-bit setup. The call's overwrite option no longer matters (7025: none or "yes to all"; a call that never writes over files, `-o-`, runs as before). ISDone's own call is unread (its source is not public; a web search on 14 Dec found nothing on it), so this is [inferred] until the phone's line shows it.
- **A cut archive is read through again, not written again.** FreeArc 0.60 decodes a compressed part ("solid block") from its start up to the last file it was asked for, and it asks by file name only: a file with the same name as a missing one in another folder is unpacked again too. The cost figure is in the Resume line.
- **Archives whose list is packed in a way the wrapper does not read** (anything but plain storing or FreeArc's LZMA for the list itself; the files' own packing does not matter) run as before, and the line names the packing.
- **The same folder, the same choices.** The check matches each file by its path under the folder, its size and its checksum.
- **What the setup does after unpacking** (registry, shortcuts, redistributables) runs again; it is short.
- **Not checked by the wrapper:** files the setup writes some other way than through `unarc.dll`.
- **The record** is `C:\ProgramData\F7\resume-journal.txt` in the container. Deleting it only makes the next run read the files again. To start truly clean, delete E: as before: the record then matches no file and is ignored. A password option of a setup's call is kept out of the record.
- **Switching it off:** the container's **Environment** › `WINE_F7_RESUME` = `0`.
- **GameNative's own downloads** (the Downloads screen) have a resume of their own for games it downloads itself [read in GameNative's source]; it does not apply to a setup you run from the SSD, and it has not been tried on this phone.

## What was checked, and how

| Claim | How it was checked | Label |
|---|---|---|
| A setup's progress and position live in its programs; only one archive at a time is handed to `unarc.dll` | FreeArc 0.60's `unarcdll.cpp` and its Inno Setup example: one `FreeArcExtract` call per archive, `x -o+ -dp{app} -- archive` | [doc] |
| Given file names, `unarc.dll` unpacks only the solid blocks that hold them, up to the last one asked for; a name is matched by its base name alone | `unarc.cpp` (`accept_file`, the block loop); and on the desktop build: data-03's first block was not unpacked when only files of its second block were missing, and a missing `a4/q/readme.txt` drew a second block in because another file has that name | [doc] and [other] an x86-64 Linux desktop build |
| An archive's own list of files, sizes and CRC-32s can be read without unpacking | FreeArc's archive format (`ArcStructure.h`); the wrapper reads it with its own reader and LZMA decoder, which matched the 7-Zip SDK's encoder in 200 of 200 rounds and stayed clean under address and undefined-behaviour checks on 8,000 damaged inputs | [doc] and [other] the same |
| The earlier try is picked up | Desktop build, real `unarc.dll` (built from FreeArc 0.60's source), a small test setup that calls it as FreeArc's example does, by import and by `GetProcAddress`, and five test archives (four small, one of 200 MB; 20 files): an earlier unpack with no record, one file deleted, one cut short, one with a flipped bit of the same size: only those three unpacked, every byte right | [other] the same |
| **7025:** a call with no overwrite option is picked up; `-o-` and a test call (`t`) are left alone and say so | Same desktop build: a fresh unpack and a damaged rerun through a call with no `-o+` (20 files, every byte right); `-o-` logs "the call never writes over a file"; `t` logs "not one this build picks up" | [other] the same |
| **7025:** the cost figures | Same desktop build, damaged trees (an archive of three solid blocks: a 6 MB file, a 6 MB file, a 6 MB file with a 1 KB file after it): the middle block's file missing (1 of 3 blocks opened, 5 MB read again, 5 MB ideal); the 1 KB file missing (1 block opened, 5 MB read again to reach 1 KB); the first and the last block's big files missing (2 blocks, 11 MB); in another archive a missing `readme.txt` in one folder drew in the block of the same-named file in another (2 blocks opened where 1 was expected) | [other] the same |
| **7025:** a list packed in a way the wrapper cannot read is named | Archive with the directory method `exe+lzma:bt4`: "the archive's list is packed as exe+lzma:bt4, which this build cannot read" | [other] the same |
| A stop at any point is picked up | The Wine server killed during a full unpack and during an unpack of the rest: the next run finished, every byte right; a torn record read as far as it was whole | [other] the same |
| Nothing changes when it should not | `WINE_F7_RESUME=0`: no events, the setup as before; another folder: a full unpack; 16 damaged archive ends: refused, the call runs as before; a setup that is not a FreeArc archive runs as before; a password is not written to the record (checked with a stand-in unpacker) | [other] the same |
| The app's words, the switch, the Resume line | 85 unit tests of three rule files (`F7InstallerRules`, `F7DiagRules`, `F7Resume`), Kotlin 2.1.21 on a desktop JVM; the Android-side code (the sheet's box, the strip, the file reader) is compiled by the build and **has not been seen on a screen** | [doc] |
| Your setup, on the phone | **Not run** | open (IHO24, IHO25 in the staged chain lines) |

**Why 7024 may not have engaged, in order of likelihood** [inferred; no log]: (1) the game's Wine was older than 7024, so the setup started from the beginning (the sheet's words match your report; fixed by the box and the Resume line); (2) the setup's call has no `-o+`, which 7024 did not pick up (fixed in 7025); (3) the archive's list is packed in a way the wrapper cannot read (named in the line from 7025 on); (4) the cut archive's part was decoded again, which looks like rewriting and is not (the line says how much); (5) other files of the same name were unpacked again with it; (6) another unpacking was running at the same time (named from 7025 on); (7) the setup itself cleared its folder before unpacking, as some repacks do (E:'s size in the 30-second trace lines falls) [lead].

**This turns round the earlier notes.** [INSTALLER-UNPLUG-AND-RESUME.md](INSTALLER-UNPLUG-AND-RESUME.md) said a setup whose programs ended cannot be picked up. That was wrong as a statement of what can be built: the checksums are in each archive's own list, which 7024 and 7025 read. The first version of this note said the strip "jumps on past what was kept"; for the archive that was cut, it first reads through its part again, as above.

**Where each point came from.** The chain held the 13 Dec work on resuming (IHD48–IHD52, IHL30) and nothing on a field report that the pick-up did not show; its line on no root (D10.6) rules out freezing the programs to storage. The source pool (last run 13 Dec) had nothing newer on FreeArc. The web (14 Dec) had nothing on ISDone's own call to the unpacker. The name matching and the re-read of a part come from FreeArc 0.60's source (a public mirror of its Subversion tree) and the desktop tests above; GameNative's own download resume and the Wine switch come from GameNative's source.

## The builds

- **F7 Wine 7025** (patches 0001–0022): run 146, prerelease `f7-proton-11.0-2-arm64ec-7025-run146`, file `proton-11.0-2-arm64ec-7025.wcp` (98,950,437 bytes), SHA-256 `fad474e544d7dc0fe7069c90f52dd3a27bb7942ac6aed14087326bdb56a56ebb` (matches the build's `SHA256SUMS`). The build's checks pass, among them that the 32-bit `kernelbase.dll` holds the wrapper and the cost figures and the 32-bit `ntdll.dll` hands it out.
- **F7 Wine 7024** (patches 0001–0021): run 142, prerelease `f7-proton-11.0-2-arm64ec-7024-run142`, file `proton-11.0-2-arm64ec-7024.wcp` (98,939,278 bytes), SHA-256 `c1491a701f195d305e31ce6371afb57ea930cdb42e98482fb1406c2da015bb10`. Superseded by 7025.
- **GameNative F7** (patches 0001–0073, on `c1dc119`): run 95, `GameNative-F7-08a9f62-app-modern-release.apk` (168,744,443 bytes), SHA-256 `78e76f5b8e576e939cc8e319bc17cf66133c5f59bd0abe8ccdee349ad7609fc8` (matches the build's `SHA256SUMS`). Compiled, unit-tested and signed by the build; the install check beside the official app on an Android 15 emulator passed.
- Nothing of either has run on the phone.
