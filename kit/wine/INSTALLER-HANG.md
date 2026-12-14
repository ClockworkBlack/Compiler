# The install that stood at 0.0 %: the proposed fix, checked and improved (13 Dec 2026)

> **Later on 13 Dec: F7 Wine 7019 got the setup past 0.0 % on the phone** (the owner's account; the probe passed and the setup unpacked 1.2 to 1.3 GB). The follow-up, the slow unpack, is in [INSTALLER-SPEED.md](INSTALLER-SPEED.md), with F7 Wine 7020 and app patch 0068. Two statements below are overturned by that session and are marked where they stand: that 7019 had not run on the phone, and that a limit on reported memory was not justified.

**The result first.**

- **The main cause in the request is right, and it is now reproduced and cured on a computer.** On F7 Wine 7018's own source a 32-bit program can reserve 2 GB of addresses in one piece. FreeArc's `unarc.dll`, the unpacker behind ISDone, then searches for memory for ever: the install stands at 0 %, one processor busy, nothing written. With the fix the same test ends in 32 rounds. *Corrected 13 Dec 2026:* this line said it had not run on the phone; 7019 has since run there and the setup unpacked (the owner's account).
- **The cure with no new build was tried and did not help** (13 Dec, the owner's account: F7 Wine 7018 and the container variable `WINE_LARGE_ADDRESS_AWARE` = `0`, the same stop). That is the one case the variable cannot reach: a setup that carries the large-address flag itself, which a repack's setup almost certainly does (see "What is inferred"). **The next step is F7 Wine 7019.** *Corrected 13 Dec 2026:* this line first said the variable cures most setups.
- **Three things are built:** F7 Wine 7019 with patch 0016 (the prerelease `f7-proton-11.0-2-arm64ec-7019-run123`, which downloads on the phone), GameNative F7 with patch 0067, and a two-minute test program, `f7setupprobe` (attached to the same prerelease), to run before a long install.
- **Five points of the request were wrong or unproven** and are not built as asked: the "signed 32-bit" loop, the loop as the source of the `tmpmap` files, the meaning of `SERVER DOWN`, "F7 patch 13", and a fixed 4 GB memory limit. Each is in the table below with what replaced it.
- **Not known:** what made the `tmpmap` files and the memory figures in that run. The logs of the run are not in this repository, so every figure from the phone here is the request's own, unchecked. The next run records what is needed to tell.

## What to do on the phone

**Tried on 13 Dec, same stop:** Wine Version `proton-11.0-2-arm64ec-7018` with the container variable `WINE_LARGE_ADDRESS_AWARE` = `0` (the owner's account; no logs here). The variable can stay; it does no harm.

**Now: F7 Wine 7019** (about ten minutes before the setup itself)

1. On the phone's browser open this repository's **Releases** › `f7-proton-11.0-2-arm64ec-7019-run123` and download `proton-11.0-2-arm64ec-7019.wcp`, `f7setupprobe.exe` and `f7setupprobe-laa.exe`.
2. GameNative F7 › **Settings › Emulation › Wine/Proton Manager › Import .wcp Package**, pick the `.wcp`, **Install Package** (at *Untrusted Files Detected*: **Install Anyway**).
3. The setup's game entry › the menu › **Edit container** › **General** › **Wine Version**: `proton-11.0-2-arm64ec-7019`.
4. First the two-minute test, so two hours are not spent finding out: run `f7setupprobe-laa.exe` as a setup ([how](tools/setupprobe/README.md)). Good: "FreeArc's memory search: ends after 32 rounds". If it says **NEVER ENDS** on 7019, stop there and send `Download/F7/setup-probe.txt`: the fix did not take on this phone and the setup would hang again.
5. Run the setup (the menu › **Run Installer / Setup.exe…**). Within a few minutes of `-- File entry --` the strip's "written" figure should move.
6. If it stands at 0.0 % for five minutes: **Diag** on the strip, and send the zip, or paste its `ai-summary.md`. On 7019 the event log has a `process.memory` line for every program, which says whether the memory search can still be the cause (`free_2g`) and whether the program carries the flag (`laa_flag`); if both say no, the cause is another one and that log is where it will show.

Free space: the wizard's own page **Select Destination Location** says how much the game needs. The first run had 210.4 GB free; the app's warning (under 2.2 times the size of the setup's folder, here 324.3 GB) is a rule of thumb, not the setup's figure. Go by the wizard's number plus about 10 GB.

**With the GameNative F7 that has patch 0067** (when its build is signed and installed): the sheet says when a setup's Wine is older than 7019, and the `F7 installer` line in the trace, every 30 s, ends with what the Wine server is doing, where it keeps shared memory, and the busiest Wine program with its share of a processor.

## Each point of the request, and what became of it

| The request said | Verdict | What was checked | What was done |
|---|---|---|---|
| Wine bug 59472: a 32-bit program under the new WoW64 has `0x7fff0000`–`0xffff0000` free in one piece and FreeArc's search loops for ever | **Right**, with one correction: 59472 was closed as a duplicate of **58698**, which is the bug Wine's fix names | Both bug pages read; FreeArc's source read; reproduced with the probe on a desktop build of the 7018 tree ("never ends"), cured by the patch ("ends after 32 rounds") | Patch 0016, first part |
| The loop uses signed 32-bit integers | **Wrong in detail.** It is unsigned (`size_t a=0, b=UINT_MAX`); the midpoint `(a+b)/2` overflows once the first try of `0x7fffffff` bytes succeeds, `a` halves down to 1, and the loop then asks for 0 bytes for ever | FreeArc `Environment.cpp`, `LargestMemoryBlock` | The probe runs this loop with a round limit |
| A program needs the large-address flag for this | **Incomplete.** GameNative's Wine is Proton's, which treats *every* 32-bit program as large-address-aware unless `WINE_LARGE_ADDRESS_AWARE` is set to something other than 1; GameNative never sets it | `need_override_large_address_aware` in the base tree; the probe without the flag hangs too | GameNative patch 0067 sets `WINE_LARGE_ADDRESS_AWARE=0` in installer sessions |
| Backport `f4c5b04148` and `1276773f69` | **The first, yes; the second does not apply.** Proton replaces the function the second one changes (`map_free_area`) with its own allocator | `git apply --check` on the base; the allocator read | The first, written by hand into the same place |
| Add `WINE_F7_FORCE_2GB_VASPACE=1` | **Not needed:** `WINE_LARGE_ADDRESS_AWARE=0` already is that switch | The base tree; the probe with `0` | Nothing added |
| The loop runs "in anonymous section allocations" and so makes the `tmpmap` files | **Wrong.** The loop only reserves addresses (`VirtualAlloc`, `MEM_RESERVE`), which never reaches the Wine server. Once stuck it makes no system call at all | FreeArc's source; Wine's `NtAllocateVirtualMemory` | See "Not known" below |
| The Wine server keeps shared memory as `tmpmap` files on storage | **Right for every F7 Wine so far, and for GameNative's own Wine most likely too.** The code for memory-backed files is in the tree but compiled out: Android's C library has `memfd_create` only from API level 30, and this Wine is built for level 28 | A link test with the workflow's own NDK (fails at 28 and 29, links at 30); the build script's target | Patch 0016, second part: the system call itself. Tested on the desktop with the function hidden from the build, and compiled for Android level 28 |
| Route around `libgnoverlay.so` for `.wineserver` | **Not built.** With memory-backed files the server makes no such files, so there is nothing to route around. If files remain after 7019, the trace will show it | — | Dropped unless the next run shows it is needed |
| `F7 sound: SERVER DOWN` and `programs: no answer` show the Wine server stalled past a 5 s watchdog | **Wrong.** The first is the *audio* server (PulseAudio) not answering `pactl` within 5 s; the second is the app's helper inside Wine not answering in time. Neither asks the Wine server | `F7SoundCheck.kt`, `F7Installer.kt` | 0067: the sound line now reads `AUDIO SERVER: NO ANSWER in 5 s`; the installer line says what the Wine server itself is doing, read from `/proc` |
| The profile ran "F7 patch 13" instead of 7018 | **Wrong name, right worry.** `proton-11.0-2-arm64ec-13` is GameNative's own Wine with none of our patches, so no event log and no `WINE_F7_STUB` | The pool's and the README's package names | 0067: the sheet, the trace and the strip say so and name the newest F7 Wine installed. Nothing is switched for you |
| Limit the memory Windows reports to 4,096 MB by default, so the unpacker picks smaller dictionaries | **Not built.** An unpacker cannot pick: the dictionary size is fixed when the archive is made. A 32-bit unpacker already sees at most 4,095 MB (2,047 MB with the variable above), whatever the phone has. And a fixed limit can make a setup refuse to install ("not enough memory") | FreeArc's source (`GlobalMemoryStatus`); the probe's memory line | If a later run dies for memory, the base already has `WINE_RAM_REPORTING_BIAS` = megabytes to hide; 0016 records it and the memory each program was told. *Overturned 13 Dec 2026:* the setup's unpackers turned out to be 64-bit programs that are told of all 15,102 MB and take a share of it; a limit is built after all, as a cap on the total (patch 0017, 6 GB by default, a choice in the sheet): [INSTALLER-SPEED.md](INSTALLER-SPEED.md) |
| Backport `a811297907` (no byte-order mark in binary `fopen`) | **Right, for a later step.** Wine bug 60000 was reported from the post-processing step of such an installer; it cannot cause a stop at 0 % | The bug page; the probe (7 bytes before, 4 after) | Patch 0016, third part |
| Audit narrow-character `_open` path conversion | **No evidence for it.** Patch 0015 already records every file a setup asks for and does not find | — | Left to those records |
| A dialog before the start when space is short; clean up a partial install; read the setup from a USB-C drive under `/mnt/media_rw` | **Partly.** The sheet already warns; a setup started without the sheet now shows "low on space" on the strip. The app does not delete `E:\Game` by itself: it is your folder, and the menu has **Install folder E:… › Delete what is installed in E:**. An app cannot read `/mnt/media_rw`; a drive picked in the file picker is already read where it is (`/storage/<volume>`) | `F7Installer.kt` | 0067, the strip's notice |
| Watchdog diagnostics from `/proc/<wineserver pid>` | **Right.** | — | 0067: state, processor share, open files, `memfd` against `tmpmap` counts, and the busiest Wine program, every 30 s |

## How the stop works

1. `unarc.dll` wants the largest block of addresses it could ever get, and finds it by halving: try a size, go up if it worked, down if not.
2. Its first try is 2 GB less one byte. On every Windows that try fails, because a 32-bit program's space is never empty for 2 GB in a row.
3. On this Wine the upper 2 GB of a 32-bit program was one empty piece, and the try succeeds.
4. From then on the sum of its two bounds no longer fits in 32 bits. The lower bound halves instead of growing, reaches 1, and the loop asks for 0 bytes, which always fails, and never leaves.
5. Wine fixed this in August 2026 (11.16) by keeping the top megabyte apart. GameNative's Wine is from before that fix.

Wine's own bug page for the FreeArc report says the fix "also fixes a hang with new WoW64 in FitGirl Repack installers while decompressing FreeArc archives" [report, a commenter there].

## What is inferred, and how sure

- **That this loop is what stopped the phone's run** [inferred]. For it: the stop came exactly where `unarc.dll` starts, with a processor busy and nothing written, and the tree it ran on has the fault. Against it, or rather beside it: the phone's address space is laid out by Android and FEX, and one library mapped anywhere in the upper 2 GB would make the first try fail and the loop end. `f7setupprobe-laa.exe` on the phone settles in two minutes whether the fault is there, and the setup on 7019 whether it was the cause. The variable could not settle it (tried on 13 Dec, the same stop: the next point). That result fits the loop on a flagged setup, and it also leaves more room than before for a cause not yet seen; 7019's event log tells the two apart.
- **That the setup carries the large-address flag** [inferred, from two sides]. First, the owner's run of 13 Dec with the variable set stood at 0.0 % all the same, and on the desktop build that is exactly what a flagged program does and an unflagged one does not. Second, plain Wine gives 4 GB of addresses only to a flagged program, and Wine's bug page reports this very hang for FitGirl repack installers on plain Wine, so their setups must be flagged (repacks ship the setup that way so the unpacker can use more than 2 GB). The program that loads `unarc.dll` is the copy the setup unpacks to its temporary folder, not `setup.exe`; 7019's `process.memory` line shows the flag for every program. *Corrected 13 Dec 2026:* this point first assumed the opposite, from Inno Setup 5's usual builds, and so expected the variable to be enough.
- **Where the `tmpmap` files came from** [lead]. Not from the loop (above). One known source is small: every list of running programs a Windows program takes (`CreateToolhelp32Snapshot`) is one piece of shared memory, so one `tmpmap` file made and deleted, and the app asks its helper inside Wine for such a list on a timer (whether the helper takes it that way is unread: its source is not in GameNative's tree). That would give a file every few seconds, each a few kilobytes: a steady trickle, not gigabytes, and the growing gaps would then be the helper slowing down as the phone got busier, not the storage. This fits the pattern in the request but is a reading of code, not of that run's log.
- **The 2.8 GB that "drained into page cache"** [unknown]. A spinning loop reads and writes nothing. A setup reading its archives fills the page cache as a matter of course, and Android gives that memory back on demand; it is not a leak. Whether anything worse happened cannot be told from the figures in the request.
- **Second-order: if the variable cures the hang, the memory-backed files stop being urgent** [inferred]. They are still right (no flash wear, no dependence on free space, no path through the overlay library), with one cost to watch: such memory now counts against RAM and compressed swap instead of storage. A program that asks for gigabytes of shared memory would press on memory. Nothing known does; 7019's `section.anon` lines would show it, and `WINE_F7_MEMFD=0` goes back to files.
- **Second-order: Android may refuse memory-backed files that hold code** [inferred not, from Android's own rules]. Android 16's policy lets an app run code from its own memory-backed files (`appdomain_tmpfs`: `execute`), which is how Android's own just-in-time compiler works. Samsung's copy of the policy is unread. The server therefore tests it once at start, falls back to files if refused, and prints which it uses.

## The task, rewritten

**Wine (patch 0016, build 7019)**

1. Keep `0xfff00000`–`0xffff0000` apart for a large-address-aware 32-bit program (Wine commit `f4c5b04148`).
2. In the Wine server, call `memfd_create` by system call when the C library lacks it; try `MFD_EXEC` first, then without; test that the file can be mapped for execution; fall back to `tmpmap` files; say once which is in use; `WINE_F7_MEMFD=0` keeps files.
3. Binary `fopen` writes and reads no byte-order mark (Wine commit `a811297907`).
4. Record, per process, the address space and memory it started with (`process.memory`), and in installer sessions each large piece of shared memory with no file (`section.anon`).

**App (patch 0067)**

1. Installer sessions set `WINE_LARGE_ADDRESS_AWARE=0`; a value in the container's own Environment is kept.
2. Say, on the sheet, in the trace and on the strip, when the game's Wine is not an F7 Wine from 7018 up or is older than 7019, and name the newest one installed.
3. End the 30-second `F7 installer` line with the Wine server's state, processor share and open files (`memfd` and `tmpmap` counted) and the busiest Wine program.
4. Name the audio check for what it is.
5. Flag the new records in `ai-summary.md`.

**Proof**

| Test | Passes when | State |
|---|---|---|
| `f7setupprobe`, both copies, on the desktop build | search ends, 2 GB refused, 4 bytes | **Passed** (13 Dec) |
| The same with `memfd_create` hidden from the build | the server says `memfd`, its open files show `memfd:wine-mapping`, no `tmpmap` | **Passed** on the desktop; built for Android as 7019 (its configure step reads `checking for memfd_create... no`, and the new path is in the server), not run there |
| The app's rule tests | 31 pass | **Passed** (the two rule files; the Android-side code of 0067 was read, not compiled here) |
| `f7setupprobe`, both copies, on the phone | the same three lines; the trace's installer line shows `memfd` and no `tmpmap` | Open |
| The setup on the phone | the strip's "written" figure moves after `-- File entry --`; the install finishes | Open |

## Sources

- Wine: commits `f4c5b04148` (18 Aug 2026, in 11.16), `1276773f69` (in 11.16) and `a811297907` (21 Jul 2026, in 11.14), read in Wine's git; the fixed-bug lists of 11.14 and 11.16 in its `ANNOUNCE.md`. Bugs 58698, 59472 and 60000 on bugs.winehq.org.
- FreeArc: `Environment.cpp` (`LargestMemoryBlock`, `GetMaxMemToAlloc`), from a public mirror of its Subversion tree.
- GameNative/proton-wine at `a23e5548d1`: `dlls/ntdll/unix/virtual.c`, `loader.c`, `system.c`, `server/mapping.c`, `build-scripts/build-step-arm64ec.sh`.
- Android: NDK r27d's `sys/mman.h` (`memfd_create` from API level 30) and a link test with it; AOSP `system/sepolicy`, branch `android16-release`, `public/te_macros` (`app_domain`).
- GameNative at `c1dc119` with the kit's patches 0001–0066: `F7Installer.kt`, `F7SoundCheck.kt`, `F7InstallerRules.kt`.
- The chain and the source pool held nothing on this stop; the facts above are staged in [`chain-inbox/2026-12-13-installer-hang/`](../../chain-inbox/2026-12-13-installer-hang/README.md).
