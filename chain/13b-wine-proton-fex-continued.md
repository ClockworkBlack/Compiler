# Link 13, continued: Wine, Proton and FEX: the Windows base under GameNative

The rest of [link 13](13-wine-proton-fex.md), whose own file reached its budget on 8 December 2026. Its lines belong to link 13 and number on from that file's (`python3 kit/f7.py chain next 13`); the two files are one link, read in order. `f7 chain link 13` shows both.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D13.58 | FEX-2612 was released on 4 Dec 2026 (tag `de8cb3e`, on `76adaa0`); its notes name new JIT support, AVX-IFMA and AVX-VNNI-INT8 among it. FEX-2611.1 (11 Nov, `37d37a7`) was a minor stable bump: an ImageTracker config fix, a Windows forced assert and a CPUID crash. GameNative v1.4.2 still gives new containers 2611-gn-13 (D12.76) | [doc] | https://github.com/FEX-Emu/FEX/releases/tag/FEX-2612 (tags by git ls-remote, 8 Dec 2026); [DIGEST](../research/pool/DIGEST.md), "5 December 2026" (the notes) |
| D13.59 | GameNative's proton-wine released five 11.0-3 test builds from 26 Nov to 3 Dec. The newest, `proton-11.0-3-20261203` (`4e69a3f`, #158: x86-64 Linux Wine uses the server's userspace ntsync region), still rejects a lowercase drive letter in `QueryFullProcessImageNameW` (`dlls/kernelbase/debug.c` line 1845): the bug patch 0001 fixes | [doc] | https://github.com/GameNative/proton-wine/releases; the tag's `dlls/kernelbase/debug.c`, read 8 Dec 2026; [DIGEST](../research/pool/DIGEST.md), "4 December 2026" |
| D13.60 | Wine 12.0-rc1 was tagged on Friday 4 Dec 2026 (`42c95e6`, "Release 12.0-rc1"), the announced day, so rc1 has come on schedule five years running. Its `dlls/kernelbase/debug.c` still has the bug patch 0001 fixes (line 1769) | [doc] | https://github.com/wine-mirror/wine/releases/tag/wine-12.0-rc1 (git ls-remote, 8 Dec 2026); [DIGEST](../research/pool/DIGEST.md), "5 December 2026" |
| D13.61 | Droid-Deck/DroidDeck-Proton released 11-14.3 (prerelease) and 11-14.4 on 5 Dec; the copy at `xlulx/DroidDeck-Proton`, which report 08 cites, answers HTTP 404 | [doc] | https://github.com/Droid-Deck/DroidDeck-Proton/releases (tags checked 8 Dec 2026); [DIGEST](../research/pool/DIGEST.md), "6 December 2026" and "4 December 2026" |

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O13.11 | Play through Rockstar's own launcher: which preset? Intermediate keeps TSO on for every program, and TSO for every program has timed the launcher's window out twice (Stability; the four TSO variables container-wide) | One launcher run under Intermediate; then Performance with `WINE_F7_FEX_EXACT=Launcher.exe,RockstarService.exe,GTA5_Enhanced.exe:tso` (patch 0011's form) | phone, Steam, owner; not a frame-rate test | Intermediate times the launcher's window out as Stability did [inferred]; the per-program form starts it, giving the game TSO only, without Intermediate's half-barrier TSO | C13.8, C8.4: which preset the launcher fallback for Enhanced (and Legacy without the stand-in) plays on |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
| M13.1 | Verdict and to-do list | [Wine README](../research/13-wine-proton/README.md), section 1 | Bottom line; 2, the steps; 3, its corrections to the raw report. |
| M13.2 | Newest versions, 2 Dec | [Wine README](../research/13-wine-proton/README.md), section 4 | Each layer's newest version; front-ends in 02, section 8. |
| M13.3 | Twenty questions answered | [Wine 02](../research/13-wine-proton/02-open-questions-answered.md), "Answers at a glance" | One table; each row's number is its section. |
| M13.4 | Base, PRs, dry run | [Wine 02](../research/13-wine-proton/02-open-questions-answered.md), section 9 | #142 and #122 file by file, tag against head, the dry run. |
| M13.5 | GameNative's FEX series | [Wine 02](../research/13-wine-proton/02-open-questions-answered.md), section 2 | The gn builds, tags gn-5 to gn-13, patches 0001–0024. |
| M13.6 | ntsync on this phone | [Wine 02](../research/13-wine-proton/02-open-questions-answered.md), section 3 | Kernels, Wine without `/dev/ntsync`, adb commands. |
| M13.7 | TSO; lazy AFP, RDPID, FEX-2612 | [Wine 02](../research/13-wine-proton/02-open-questions-answered.md), section 6 | Hardware TSO; 15 and 17, lazy AFP, RDPID, FEX-2612. |
| M13.8 | The error-433 search | [Wine 03](../research/13-wine-proton/03-error-433-upstream-and-default-build.md), "Where it was looked for" | Each tracker and branch searched; related items; drafts. |
| M13.9 | Three packages compared | [Wine 03](../research/13-wine-proton/03-error-433-upstream-and-default-build.md), "The package itself" | Sizes, hashes, version codes, switch names. |
| M13.10 | Git objects | [report 13](../research/13-wine-proton/sources.md), "Read directly from git" | Tags, commits, PR heads; what could not be read. |
| M13.11 | GameNative's Wine and FEX | [GameNative 03](../research/gamenative/03-components-for-the-adreno-830.md), section 2 | Its Proton builds and what they add; 3, FEX and presets. |
| M13.12 | The anti-cheat mode | [GameNative 05](../research/gamenative/05-anti-cheat-mode.md), section 1 | How it works, needs, the 3 Dec change (D13.49), limits. |
| M13.13 | Kernel, pages, sandbox | [firmware 02](../research/13-fold7-firmware-and-android/02-android-architecture.md), section 2.2 | Kernels per One UI, pages, addresses; 2.8, the sandbox. |
| M13.14 | The CPU for FEX | [firmware 04](../research/13-fold7-firmware-and-android/04-coding-for-it.md), section 4.2 | oryon-1, the flags, FEX 2404's TSO advice, Oryon 3. |
| M13.15 | F7 Wine's patches and runs | [kit/wine README](../kit/wine/README.md), "Device results" | Each package's run; above, patches and install steps. |
| M13.16 | The raw report's advice | [Wine 01](../research/13-wine-proton/01-deep-research-report.md), "Recommendations" | Raw, corrections marked; 02 wins. |
