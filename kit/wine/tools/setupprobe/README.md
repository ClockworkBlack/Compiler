# f7setupprobe: will a repacked installer hang here? Two minutes instead of two hours

A small 32-bit Windows program that tries, inside a GameNative container, the three things that stopped or would have stopped the install of 13 December 2026, and says how each went. Run it before a long install, and after changing the Wine version.

It checks:

- **FreeArc's memory search.** `unarc.dll`, the unpacker behind ISDone and most repacked installers, looks for the largest block of addresses it can reserve before it unpacks anything. The probe runs the same loop with a limit of 200 rounds. On Windows the loop ends after 32 rounds. Where a 32-bit program can reserve 2 GB in one piece, the loop never ends: the install stands at 0 %, uses a processor and writes nothing ([Wine bug 58698](https://bugs.winehq.org/show_bug.cgi?id=58698), fixed in Wine 11.16; [59472](https://bugs.winehq.org/show_bug.cgi?id=59472) is the same fault reported for FreeArc).
- **Memory with no file behind it** (`CreateFileMapping` on no file, 64 MB, written to). With `/hold N` it keeps the memory for N seconds, so the app's 30-second `F7 installer` line (GameNative patch 0067) can show where the Wine server keeps it: in memory (`memfd`) or as `tmpmap` files on storage.
- **A binary file opened with `"wb, ccs=UTF-8"`**, as one repack's last step writes its work file. Windows writes exactly the bytes given; Wine before 11.14 put three extra bytes in front ([Wine bug 60000](https://bugs.winehq.org/show_bug.cgi?id=60000)), which breaks the step after unpacking.

It also prints what the program was given: the top address it may use, the memory Windows reports (both the 64-bit and the 32-bit call an old unpacker reads), the largest free piece, and `WINE_LARGE_ADDRESS_AWARE`.

There are two copies of the same program. **`f7setupprobe.exe`** has no large-address flag, like most setup programs. **`f7setupprobe-laa.exe`** has the flag, which asks Windows for 4 GB of addresses. They differ because GameNative's Wine (Proton's code) treats *every* 32-bit program as if it had the flag unless `WINE_LARGE_ADDRESS_AWARE` is set to `0`, and that setting does not reach a program that carries the flag itself.

## Get it

The **F7 proton-wine build** workflow builds it on every push that changes `kit/wine`: the run's artifact **f7setupprobe** is a zip with both programs, this README and `SHA256SUMS`. A published F7 Wine prerelease from 7019 on has both attached. The programs are not stored in this repository.

## Run it in GameNative F7

1. Make a folder `F7setup` in Android's **Download** folder and put both programs in it.
2. GameNative F7 › Library › **Add custom game** (the + button) › pick `Download/F7setup`.
3. Open the new entry › the menu › **Run Installer / Setup.exe…** › **Pick the setup program…** › `f7setupprobe.exe` › **Arm for the next Play** › **Play**. That runs it exactly as a setup runs: with an installer session's variables.
4. A box shows the summary. Tap **OK**. Do the same with `f7setupprobe-laa.exe`.

To see what a *game's* 32-bit program gets instead, set the entry's program to the probe (Edit container › General › **Executable Path**) and press Play without the installer menu.

The report is `Download/F7/setup-probe.txt` (and `setup-probe.txt` next to the program). `/quiet` skips the box; `/hold 60` keeps the 64 MB for a minute (type them in the sheet's extra arguments).

## Reading the summary

| Line | Good | If not |
|---|---|---|
| FreeArc's memory search | `ends after 32 rounds with … MB, as on Windows` | `NEVER ENDS`: an installer that unpacks with `unarc.dll` hangs at 0 % in this container. In the game's menu › Edit container › Environment add `WINE_LARGE_ADDRESS_AWARE` = `0` (GameNative F7 from patch 0067 does it by itself in installer sessions), or use F7 Wine 7019 or later |
| A reservation of 2 GB less one byte | `refused, as on Windows` | `given`: the cause of the line above |
| Memory with no file | `64 MB made and written in … ms` | A failure, or seconds instead of milliseconds: the Wine server is keeping it on storage and the storage is slow or full |
| Binary file with ccs=UTF-8 | `holds the 4 bytes written` | `holds 7 bytes`: this Wine is older than F7 Wine 7019; a repack's post-processing step can fail after the unpack |

Exit code: 0 all as on Windows, 2 the search would never end, 1 another difference.

## What it showed on a desktop computer (13 Dec 2026)

Run on an x86-64 Linux build of F7 Wine's own source tree, not on the phone:

| Wine | Program | `WINE_LARGE_ADDRESS_AWARE` | Memory search | Binary file |
|---|---|---|---|---|
| 7018 (patches 0001–0015) | `f7setupprobe.exe` | not set | **never ends** | 7 bytes |
| 7018 | `f7setupprobe.exe` | `0` | ends, 1,654 MB | 7 bytes |
| 7018 | `f7setupprobe-laa.exe` | not set | **never ends** | 7 bytes |
| 7018 | `f7setupprobe-laa.exe` | `0` | **never ends** | 7 bytes |
| 7019 (patch 0016) | either | not set, or `0` | ends, 2,047 MB (1,654 MB with `0` and no flag) | 4 bytes |

So the variable alone cures a setup without the flag, and only the Wine patch cures one with it. The phone's own result is still to come: its address space is laid out by Android and by FEX, which this computer does not have.

## How it is built

`f7setupprobe.c` is plain C against `windows.h`. The workflow compiles it twice with Ubuntu's 32-bit MinGW-w64 GCC (`-municode -mwindows -static`, warnings as errors), the second time with `-Wl,--large-address-aware`. `-DF7_NO_BOX` leaves the summary box out, for a run from a shell. The loop is FreeArc's (`LargestMemoryBlock` in its `Environment.cpp`), rewritten here with a round limit. Original code of this kit, LGPL 2.1 or later like Wine.
