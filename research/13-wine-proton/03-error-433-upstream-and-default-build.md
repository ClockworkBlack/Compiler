# 03 · The two checks that were still open: the error-433 bug upstream, and GameNative's default Proton build

> *Corrected 3 Dec 2026:* 3 statements below were overturned by later work; each is marked where it stands.

> Checked on 3 December 2026 (UTC). *Corrected 3 Dec 2026:* dated in UTC, like every time on this page. Report 02 left these two questions unconfirmed: WineHQ's website blocks automated readers, and GameNative's component list had not been read. Both are now settled from primary sources:
> - WineHQ's Bugzilla REST API and GitLab API, which answer plain clients;
> - Wine's, wine-staging's and Valve's source code;
> - GameNative's own source and manifest;
> - the Proton packages themselves, opened as archives and searched for text. Nothing was executed.
>
> Labels as in [02](02-open-questions-answered.md): **[doc]** source, commit, tag, package contents or tracker entry · **[report]** user report · **[inferred]** reasoning from sourced facts · **[lead]** unverified.

## Answers

1. **The error-433 bug has never been reported to WineHQ, and nothing fixes it anywhere upstream** [doc]. No bug report, no merge request in any state, no wine-staging patch and no Valve Proton branch changes it. F7 patch 0001 is the only fix found. (02, question 13, said this could not be checked.) *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), question 13):* that was 02's first version; 02 now carries this result ("Settled later the same night").
2. **GameNative's default `proton-11.0-2-arm64ec-13` contains PR #142; F7 Wine 7014 does not** [doc]. The default is the same build as GameNative's GitHub release `proton-11.0-2-20261120`, which says it was "Built from commit: 63a4433". The two packages are identical file for file except for the version number in `profile.json`. Its `ntdll.so` contains #142's switch `WINE_SEMAPHORE_RECYCLE`; F7 7014's does not. (02, question 9, called this "likely but not read".) *Corrected 3 Dec 2026 ([02](02-open-questions-answered.md), question 9):* that was 02's first version; 02 now carries this result ("Confirmed later the same night").

**What it means for you** [inferred]:
- When GTA V's container moved from the stock `proton-11.0-2-arm64ec-13` (which it ran on 1 December [F7]) to F7 7013/7014, it **lost semaphore recycling**.
- So a frame-rate comparison between the stock build and an F7 build would mix two changes.
- The fix stays as written in STATE.md, open item 6: build F7 Wine with `base_ref` `63a44331fa731813d55cea5f5e914c5995e4033b`.
- Nobody else is fixing the error-433 bug. Sending patch 0001 upstream is the only way it gets fixed for everyone; filing is still the owner's call (a draft is at the end of part A).

---

## A. The error-433 bug upstream

The bug: `QueryFullProcessImageNameW(PROCESS_NAME_NATIVE)` fails with `STATUS_NO_SUCH_DEVICE` (Windows error 433) when the process's image path starts with a lowercase drive letter such as `c:\`. Wine accepts only `'A'`–`'Z'` before the colon. Rockstar's launcher service hit it because `PlayGTAV.exe` starts the launcher with an all-lowercase path (`kit/wine/README.md`).

### Where it was looked for, and what was found

| Place | How | Result |
|---|---|---|
| WineHQ Bugzilla quicksearch and summaries, every status | REST API: quicksearch `ALL QueryFullProcessImageName`, `ALL PROCESS_NAME_NATIVE`, `ALL GetProcessImageFileName`; summary contains `QueryFullProcessImageName` | Only bug [18573](https://bugs.winehq.org/show_bug.cgi?id=18573) (2009, the function was missing; fixed), [50430](https://bugs.winehq.org/show_bug.cgi?id=50430) and [59411](https://bugs.winehq.org/show_bug.cgi?id=59411) (a kernel-driver function; fixed 27 Nov 2026). None is this bug [doc] |
| WineHQ Bugzilla, the text of every comment | REST API, comment contains: `QueryFullProcessImageName` (5 bugs), `PROCESS_NAME_NATIVE` (1), `GetProcessImageFileName` (5), `RockstarService` (2), `HarddiskVolume` (15), `Unhandled message` (1); and zero hits for `Handshake with service`, `Last error: 433`, `error 433`, `lowercase drive`, `lower case drive`, `drive letter case`, `Connecting to Rockstar Games Services`, `ERROR_NO_SUCH_DEVICE` | No comment describes the lowercase-drive failure [doc]. The two closest bugs are below |
| WineHQ Bugzilla, Rockstar bugs | quicksearch `ALL Rockstar` (72 bugs), filtered to launcher, service, Social Club, activation and connection | 25 bugs whose titles mention a launcher, a service, Social Club, activation or connecting; none is about the service handshake or error 433 [doc] |
| WineHQ GitLab merge requests, every state | API title-and-description search: `QueryFullProcessImageName`, `PROCESS_NAME_NATIVE`, `ProcessImageFileName`, `GetProcessImageFileName`, `QueryDosDevice`, `image name`, `HarddiskVolume`, `drive letter`, `lowercase`, `lower case`, `Rockstar` | No merge request changes the drive-letter check [doc]. The closest is !11829, below |
| WineHQ GitLab, **all 773 open merge requests** | git: fetched the head of every open merge request and compared its `dlls/kernelbase/debug.c` with the six versions on Wine master in 2026; the 19 differing versions were read | Every one of the 773 still has the uppercase-only check (`result->Buffer[0] < 'A' \|\| result->Buffer[0] > 'Z'`) [doc]. This settles it by content, not only by keywords |
| Wine master | `dlls/kernelbase/debug.c` at `7736055` (2 Dec 2026) and its 2026 history | Check unchanged; no 2026 commit touched it [doc] |
| wine-staging | `patches/` at `790f9f2` (1 Dec 2026) | No patch mentions `QueryFullProcessImageName` or `PROCESS_NAME_NATIVE` [doc] |
| Valve's Wine (Proton) | `dlls/kernelbase/debug.c` on `proton_11.0` (`957ac7c`, 19 Nov), `experimental_11.0` (`4c5e47d`, 25 Nov), `bleeding-edge` (`e7268db`, 2 Dec) | All three still have the uppercase-only check, so every Proton build has the bug too [doc] |

### The three related items

- **Bug [50430](https://bugs.winehq.org/show_bug.cgi?id=50430)** (NEW, filed 31 Dec 2020) is the same function and the same check, but a different trigger [doc]:
  - winedbg's crash dialog cannot name a crashed `winedevice.exe`, whose path starts with an *uppercase* `C:`;
  - the conversion fails because the `\DosDevices\C:` link is not found in that process.
  - It shows the code has been the same since at least 2020, and that nobody has reported the lowercase case.
- **Bug [47242](https://bugs.winehq.org/show_bug.cgi?id=47242)** (NEW, filed 21 May 2019) is the deeper cause [doc]. Wine's `NtQueryInformationProcess(ProcessImageFileName)` returns a DOS path where Windows returns a device path. That is why kernelbase has to convert drive letters itself, and that conversion holds the uppercase-only check.
- **Merge request [!11829](https://gitlab.winehq.org/wine/wine/-/merge_requests/11829)**, "server: Return a device path for ProcessImageFileName". It was opened on 2 Sep 2026, is still open, and has 9 review notes, which only a signed-in WineHQ user can read [doc].
  - It makes the server return `\Device\HarddiskVolumeN\…` for `ProcessImageFileName`, which is the fix for bug 47242.
  - It **does not touch kernelbase**: `QueryFullProcessImageNameW` still asks for `ProcessImageFileNameWin32` and converts the drive letter itself. A comment in that code says "Use ProcessImageFileName for the PROCESS_NAME_NATIVE case" [doc].
  - So !11829 alone would not fix error 433 [inferred]. A follow-up that makes kernelbase use the device path for `PROCESS_NAME_NATIVE` would remove the drive-letter check. Whether !11829's lookup of the `\??\c:` link works with a lowercase letter was not tested [lead].

### If you file it (the owner's call; STATE.md, open item 4)

WineHQ prefers a merge request with a test over a bug report alone. Patch 0001 already has both a fix and a conformance test.

- **Merge request.** Send patch 0001 as is: `kernelbase: Accept a lowercase drive letter in QueryFullProcessImageNameW(PROCESS_NAME_NATIVE).` Its test starts the current program again from its own path with the drive letter lowered and compares the native image name with the current process's.
  - On Windows, the patch says, the device path comes back regardless of the letter's case. WineHQ's test machines would confirm that when the merge request runs.
  - Mentioning !11829's author would help, since they are working on the same code.
  - *Added 3 Dec 2026 (chain D13.46, D13.48, B13.5):* from Friday 4 Dec 2026 Wine is in its 12.0 code freeze. Last year's freeze took only small fixes that name their bug or app, so the merge request's description must say which bug and program it fixes: error 433 in the Rockstar Games Launcher service. Otherwise it waits until after 12.0, about mid-January 2027.
- **Or a bug report** (component `kernelbase`). Suggested summary:

  > QueryFullProcessImageNameW(PROCESS_NAME_NATIVE) fails with ERROR_NO_SUCH_DEVICE when a process was started with a lowercase drive letter

  The body should give:
  - the steps (CreateProcessW with `c:\...\app.exe`, then QueryFullProcessImageNameW with `PROCESS_NAME_NATIVE` on that process → FALSE, error 433);
  - what Windows does (a `\Device\HarddiskVolumeN\...` path);
  - the affected program (the Rockstar Games Launcher service, which asks for each pipe client's native image name);
  - and the code line with the check.

  Leave out personal details and logs from the phone.

---

## B. What GameNative's default `proton-11.0-2-arm64ec-13` is

### The default, in GameNative's source [doc]

- **Where the list lives.** GameNative's component list is `manifest.json` at the root of `utkarshdalal/GameNative`. The entry `proton-11.0-2-arm64ec-13` ("Proton 11.0-2 ARM64ec (13)") downloads from `https://downloads.gamenative.app/proton-11.0-2-arm64ec-13.wcp`, GameNative's own server, not GitHub. The manifest carries no checksum.
- **History of the entry:**
  - #2483 added it on 20 Nov 2026, 17:35 UTC ("Add Proton 11.0-2 rebuild 13 to the manifest").
  - #2488 made it the default for new containers on 22 Nov ("Proton 11.0-2 rebuild 13 as the default").
- **Where the default is set.** `ContainerUtils.kt` sets `proton-11.0-2-arm64ec-13` as the default in v1.4.1 (25 Nov) and in the `v1.4.2-prerelease` tag (2 Dec).

### The package itself [doc]

The three packages were downloaded and opened as archives. Nothing in them was run.

| Package | Bytes | sha256 (first 16) | `versionCode` | `ntdll.so` contains `WINE_SEMAPHORE_RECYCLE` (#142) | contains `WINE_SLEEP0_THROTTLE` (#119) | contains `WINE_F7_` (F7 patches) |
|---|---|---|---|---|---|---|
| GameNative default, `downloads.gamenative.app/proton-11.0-2-arm64ec-13.wcp` (last modified 20 Nov 2026, 17:14:15 UTC) | 100,059,303 | `2c53d73c0e2f762d` | 13 | **yes** | yes | no |
| GitHub release `proton-11.0-2-20261120`, asset `proton-11.0-2-arm64ec.wcp` (17:07:50 UTC) | 100,059,302 | `9cda61b7e0688a60` | 1 | **yes** | yes | no |
| F7 Wine 7014, prerelease `f7-proton-11.0-2-arm64ec-7014-run46` (matches its `SHA256SUMS`) | 97,846,027 | `0b1a302d470288e6` | 7014 | **no** | yes | yes |

- **Default and GitHub release are the same build.** Their 2,246 files are identical, compared by sha256 one by one, except `profile.json`, where only `versionCode` differs (13 against 1). The release page says it was "Built from commit: 63a4433", which is PR #142's merge and the head of `proton_11.0-2`; #142 was merged at 16:56:59 UTC on 20 Nov, 17 minutes before the server copy was written.
- **Where the switch lives.** `WINE_SEMAPHORE_RECYCLE` is the environment switch #142 adds to `dlls/ntdll/unix/sync.c` (`getenv( "WINE_SEMAPHORE_RECYCLE" )`). It sits in `lib/wine/aarch64-unix/ntdll.so` of the default build and not in F7 7014's.
- **F7 7014 labels its own base.** Its `profile.json` says it was built from GameNative proton-wine `a23e5548d1e4…` with the kit's patches.
- **Common to all three.** Each `wineserver` carries the userspace-ntsync fallback message (`no usable /dev/ntsync`), so all three can use ntsync-android on a phone without `/dev/ntsync`.

The packages were not added to this repository.

## Sources

- WineHQ Bugzilla REST API (read 3 Dec 2026, 02:00–02:30 UTC): `https://bugs.winehq.org/rest/bug?…` with the queries listed in part A. Bugs read: [18573](https://bugs.winehq.org/show_bug.cgi?id=18573), [47242](https://bugs.winehq.org/show_bug.cgi?id=47242), [50430](https://bugs.winehq.org/show_bug.cgi?id=50430), [57047](https://bugs.winehq.org/show_bug.cgi?id=57047), [59411](https://bugs.winehq.org/show_bug.cgi?id=59411), [59624](https://bugs.winehq.org/show_bug.cgi?id=59624)
- WineHQ GitLab API, merge requests of `wine/wine` (all states; open count 773 on 3 Dec 2026); merge request [!11829](https://gitlab.winehq.org/wine/wine/-/merge_requests/11829) and its diff; its review notes need a login. Open merge-request heads fetched with git from `https://gitlab.winehq.org/wine/wine.git` (`refs/merge-requests/*/head`)
- Wine master `7736055` (GitHub mirror `wine-mirror/wine`): `dlls/kernelbase/debug.c`, including the comment on `get_process_image_file_name`
- wine-staging `790f9f2`: https://gitlab.winehq.org/wine/wine-staging
- Valve's Wine: https://github.com/ValveSoftware/wine, branches `proton_11.0`, `experimental_11.0`, `bleeding-edge`
- GameNative: `manifest.json`, `app/src/main/java/app/gamenative/utils/ContainerUtils.kt` and `DefaultVersion.java` at `v1.4.1` and `645da3f`; PRs #2483 (`973d31f`), #2488 (`44dced0`), #2454 (`0b1567f`): https://github.com/utkarshdalal/GameNative
- Packages: `https://downloads.gamenative.app/proton-11.0-2-arm64ec-13.wcp`; https://github.com/GameNative/proton-wine/releases/tag/proton-11.0-2-20261120; https://github.com/ClockworkBlack/Compiler/releases/tag/f7-proton-11.0-2-arm64ec-7014-run46
- PR #142's patch: `android/patches/common/dlls_ntdll_unix_sync_c_semaphore_recycle.patch` at `63a44331fa` in https://github.com/GameNative/proton-wine
