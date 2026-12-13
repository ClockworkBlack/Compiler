# Picking the setup up where it stopped, the 7.7 GB already on E: included (13 Dec 2026)

**The result first.**

- **The setup no longer has to start from nothing.** With F7 Wine **7024** (Wine patch 0021) and the new GameNative F7 (patch 0072), a repacked setup that is started again checks what is already in its folder against the setup's own archives and unpacks only what is missing or damaged. An archive whose files are all there and right is skipped.
- **This covers the 7.7 GB already on E:.** It was made by an older build that kept no record, so 7024 checks those files against the checksums (CRC-32) each archive lists for its own files. A file that matches is kept; the file the stop cut short does not match and is unpacked again. **Do not delete E: this time.**
- **It covers every stop:** the app closed or crashed, Android ending it, a restart, an empty battery, the setup's own error box, and any later stop on 7024 too. 7024 also keeps a record of each archive it finishes, so after a later stop those archives are skipped without reading them again.
- **No root.** It works inside Wine, at the point where the setup hands an archive to FreeArc's unpacker (`unarc.dll`).
- **Nothing is downloaded again**, as before: the setup's files on the SSD are only read.
- **What is not saved:** an archive the stop cut through is unpacked again from the start of the part (FreeArc's "solid block") that holds the missing files; files before it in that part are not written again, but the work to reach them is done again. Steps that are not FreeArc unpacking run again in full.
- **Nothing of this has run on the phone.** It was tested on a desktop build of the same Wine with FreeArc's real `unarc.dll` and test archives (below). Whether your setup calls the unpacker in the way 7024 picks up is likely, not proven: the trace says within the first minutes (see "What good looks like").

## What to do on the phone

**Once**

1. Download `proton-11.0-2-arm64ec-7024.wcp` from the prerelease named under "The builds" below, then GameNative F7 › **Settings › Emulation › Wine/Proton Manager** and import it.
2. The game entry › the menu › **Edit container** › **General** › **Wine Version**: choose **proton-11.0-2-arm64ec-7024**.
3. Install the new GameNative F7 APK over the old one. The containers, E: and its files stay.

**Starting the setup again**

4. **Do not delete what is in E:.** The game entry › the menu › **Run Installer / Setup.exe…**: the sheet should now say **"E: already holds 7.7 GB of an earlier try … Keep it. This Wine checks every file there…"**. If it says the Wine is older than 7024 instead, step 2 did not take.
5. Install into **the same folder with the same choices** as last time. With the sheet's Inno Setup box ticked, as before, that is `E:\Game`. Another folder, or other components or languages, makes the check find nothing to keep, and the setup unpacks everything.
6. **If the setup says it lacks disk space:** it counts free space without knowing that its own files are already there. Read the app's notice: **"Answer Yes (continue anyway)"** when the files already on E: cover the shortfall with 1 GB to spare; **"Answer No"** when they do not, and then free space first.
7. The settings from the earlier notes still hold: **Settings › Apps › GameNative F7 › Battery › Unrestricted**; **Settings › Developer options › Disable child process restrictions** on; a full battery; the drive steps of [INSTALLER-UNPLUG-AND-RESUME.md](INSTALLER-UNPLUG-AND-RESUME.md).

**What you will see:** at the start of each archive the strip stands while 7024 reads the files already there (the setup's progress bar moves as it reads), then jumps on past what was kept. Reading a file is far quicker than unpacking it, but 7.7 GB on this phone has not been timed [inferred: minutes, not the hour the unpacking took].

## What good looks like in the trace and the summary

- At the start of the trace: `WINE_F7_RESUME=1 (F7 Wine 7024 and later: an archive the setup already unpacked is checked against its own CRC-32 list and skipped, …)`, with no WARNING after it.
- In the session summary (**Diag**), section 5, under **"Picking the setup up where it stopped"**, a line per archive:
  - `skip: how=checked` — every file of that archive was there and right: not unpacked;
  - `check: ok=…, rest=…` then `rest:` and `done: how=rest` — only the missing or damaged files were unpacked;
  - `skip: how=journal` — on a later run, an archive 7024 finished itself, skipped without reading;
  - `run: why=nothing of it is there yet` — an archive the earlier try never reached: unpacked as usual. That is right for every archive after the one that stopped.
- In the Wine-side event log: `"f7":21` in each `process.start` line.

**What bad looks like:** no `resume.` line at all once the setup is unpacking (the setup does not reach the unpacker the way 7024 looks for it: send me the summary); `run: why=` with a reason other than "nothing of it is there yet" on the archive that was cut short (send me the line: it names what the wrapper could not read); a setup error box after a `rest` line (when the rest fails its check 7024 unpacks that whole archive again by itself, so a box that still comes is a real fault: send me the summary).

## The limits, plainly

- **Only setups that unpack with FreeArc's `unarc.dll`**, as Inno Setup repacks with ISDone do (your setup does: chain-inbox IHD1), from a 32-bit setup, with the overwrite answer "yes to all" (`-o+`). FreeArc's own Inno Setup example calls it that way [doc: FreeArc 0.60's `freearc_example.iss`]; ISDone's own call is unread (no source), so this is [inferred] until the phone's trace shows it.
- **Archives whose list is packed in a way the wrapper does not read** (anything but plain storing or FreeArc's LZMA for the list itself; the files' own packing does not matter) run as before, and the summary says so.
- **The same folder, the same choices.** The check matches each file by its path under the folder, its size and its checksum.
- **What the setup does after unpacking** (registry, shortcuts, redistributables) runs again; it is short.
- **Not checked by the wrapper:** files the setup writes some other way than through `unarc.dll`.
- **The record** is `C:\ProgramData\F7\resume-journal.txt` in the container. Deleting it only makes the next run read the files again. To start truly clean, delete E: as before (step 4 of the older note): the record then matches no file and is ignored.
- **Switching it off:** the container's **Environment** › `WINE_F7_RESUME` = `0`.

## What was checked, and how

| Claim | How it was checked | Label |
|---|---|---|
| A setup's progress and position live in its programs; only one archive at a time is handed to `unarc.dll` | FreeArc 0.60's `unarcdll.cpp` and its Inno Setup example: one `FreeArcExtract` call per archive, `x -o+ -dp{app} -- archive` | [doc] |
| Given file names, `unarc.dll` unpacks only the solid blocks that hold them, up to the last one asked for | `unarc.cpp` (`accept_file`, the block loop); and on the desktop build: data-03's first block was not unpacked when only files of its second block were missing | [doc] and [other] an x86-64 Linux desktop build |
| An archive's own list of files, sizes and CRC-32s can be read without unpacking | FreeArc's archive format (signature, footer, directory blocks, each CRC-checked) in `ArcStructure.h`; 7024 reads it with its own reader and LZMA decoder; the decoder matched the 7-Zip SDK's encoder in 200 of 200 rounds and stayed clean under address and undefined-behaviour checks on 8,000 damaged inputs | [doc] and [other] the same |
| The earlier try is picked up | Desktop build, real `unarc.dll` (built from FreeArc 0.60's source), a small test setup that calls it as FreeArc's example does, by import and by `GetProcAddress`, and five test archives (four small, one of 200 MB; 20 files): an earlier unpack with no record, one file deleted, one cut short, one with a flipped bit of the same size: only those three unpacked, every byte right | [other] the same |
| A stop at any point is picked up | The Wine server killed during a full unpack and during an unpack of the rest: the next run finished, every byte right; a torn record (zeros at its end) read as far as it was whole | [other] the same |
| Nothing changes when it should not | `WINE_F7_RESUME=0`: no events, the setup as before; another folder: a full unpack; 16 damaged archive ends: refused, the call runs as before; the test setup of patches 0019 and 0020 (not a FreeArc archive) runs as before | [other] the same |
| The app's words, the switch and the disk-space answer | 65 unit tests of the two rule files, Kotlin 2.0.21 on a desktop JVM | [doc] |
| Your setup, on the phone | **Not run** | open (IHO22, IHO23 in the staged chain lines) |

**This turns round the earlier note.** [INSTALLER-UNPLUG-AND-RESUME.md](INSTALLER-UNPLUG-AND-RESUME.md) said a setup whose programs ended cannot be picked up and that the files of an earlier try save no time. That was wrong as a statement of what can be built: the checksums I said only the setup's code can read are in each archive's own list, which 7024 reads.

**Where each point came from.** The chain held nothing on resuming a setup; its line on no root (D10.6) ruled out freezing the programs to storage. The source pool (last run 13 Dec) had nothing on FreeArc's format. The rest came from FreeArc 0.60's source (a public mirror of its Subversion tree) and the desktop tests above.

## The builds

- **F7 Wine 7024** (patches 0001–0021): run 142, prerelease `f7-proton-11.0-2-arm64ec-7024-run142`, file `proton-11.0-2-arm64ec-7024.wcp` (98,939,278 bytes), SHA-256 `c1491a701f195d305e31ce6371afb57ea930cdb42e98482fb1406c2da015bb10` (matches the build's `SHA256SUMS`). The build's checks pass, among them that the 32-bit `kernelbase.dll` holds the wrapper and the 32-bit `ntdll.dll` hands it out.
- **GameNative F7** (patches 0001–0072, on `c1dc119`): run 94, `GameNative-F7-7e5354b-app-modern-release.apk` (168,723,947 bytes), SHA-256 `4bef93a4c0b048965f2cc8a80abb3e3ec6430383978cd01eb9e81a4b50217f5b` (matches the build's `SHA256SUMS`). Compiled, unit-tested and signed by the build; the install check beside the official app on an Android 15 emulator passed.
- Nothing of either has run on the phone.
