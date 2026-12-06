# Link 16, page 2: GameNative, the app: builds, defaults, uploads and the F7 patches, continued

Page 2 of [link 16](16-gamenative-app.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 16's numbering (`python3 kit/f7.py chain next 16` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D16.51 | GameNative's bundled Adreno wrapper archive (the legacy flavour's `graphics_driver/wrapper.tzst`): in v1.4.1 and before #2520 its libadrenotools.so and libhook_impl.so need no libandroid.so; from #2520 (`7a79381e`, 27 Nov; the same file in `c1dc119`, the F7 base, and `f674209`, the 1.4.2 prerelease) both list it as needed. #2562 (`27468b6`, 4 Dec, on master, in no tag on 5 Dec) rebuilds all five archives without it and moves the download list from 20261127 to 20261204: 'A game process cannot load it on Samsung and Xiaomi devices, so the wrapper failed to create a Vulkan instance with a custom driver.' The downloaded wrapper-20261127.tzst itself was out of reach (its server refused this session). | [doc] | utkarshdalal/GameNative at `7a79381e~1`, `7a79381e` and `27468b6`: the archive unpacked as data, `readelf -d` on both libraries; 27468b6's commit message and `graphics_driver_download.json`; read 5 Dec 2026 |
| D16.52 | Mesa's `MESA_SHADER_CACHE_MAX_SIZE` reads a number with an optional K or M suffix; a bare number, G or any other suffix counts as gibibytes, and unset or 0 gives 1 GiB (src/util/disk_cache.c lines 244-290, Mesa d6cc2dc). GameNative's `512MB` is 512 MiB; a typed `512` would be 512 GiB. Refines D16.16: the 512 MB holds only with its suffix: a bare number counts as GiB. | [doc] | [adreno-830/notes/custom-drivers](../research/adreno-830/notes/custom-drivers.md), "Variable table" |
| D16.53 | GameNative F7 patch 0004 (Show CD key, a Steam game's menu) had its first run on the owner's Fold 7 on 3 Dec 2026, for GTA V Legacy: it answered *Could not get the CD key: CancellationException*, neither a key nor Steam's `Fail`. In JavaSteam that is a request Steam did not answer within its timeout or one pending when the connection dropped; why is not known (the app not logged on at that moment, or Steam ignoring this client). Partly replaces C16.9: 0004 ran once on 3 Dec (CancellationException). | [F7]; [doc] (JavaSteam's cancel, as the kit's README reads it) | `kit/gamenative/README.md` (branch `ccr-12f6ec7e-spzl8x`) |
| D16.54 | A GameNative F7 APK with patch 0006, `GameNative-F7-c0115b2` (workflow run 47146998748; patches 0001-0004 and 0006 on `c1dc119`, not 0005; target SDK 36), was built on 3 Dec 2026 and passed the emulator install check beside the official app; it is not signed and has not run on the phone. | [doc] | `kit/gamenative/README.md` (branch `ccr-0aa5721a-d6xw9a`) |
| D16.55 | GameNative does not take GitHub issues: its README at `4e1ccf5` (4 Dec 2026, line 68) says they are closed automatically and asks for Discord; broken games are tracked in the GameNative/gamenative-compat repository's issues. | [doc] | GameNative README at `4e1ccf5` |
| D16.56 | GameNative PR #2246 (opened 24 Oct, closed unmerged 18 Nov 2026, as of 4 Dec) would have let `DXVK_FRAME_RATE` through; at `4e1ccf5` (4 Dec) `XServerScreen.kt` lines 4763-4764 still remove `DXVK_FRAME_RATE` and `VKD3D_FRAME_RATE`. Refines D16.15: still true at 4e1ccf5 (4 Dec); PR #2246 closed unmerged. | [doc] | GameNative at `4e1ccf5`; PR 2246 |
| D16.57 | GameNative master moved past `v1.4.2-prerelease` (`f674209`, still that tag's commit on 5 Dec 2026) by six squash commits: #2563 `0cbeb24`, #2562 `27468b6` (4 Dec, 09:10 UTC), #2564 `4e1ccf5`, #2569 `7230fa9`, #2570 `da25a41` and #2567 `41de9fd` (master on 5 Dec); #2358's commit `bfc724a` (7 Nov 2026) is already in v1.4.1. | [doc] | utkarshdalal/GameNative `git log f674209..7230fa9`, `git merge-base --is-ancestor bfc724a 14c5905`; `git ls-remote` tags; read 5 Dec 2026 at the source (PR API not readable: 403) |
| D16.58 | The GameNative F7 patch set, as the kit's code reads after the merge of 6 Dec 2026, is six patches against GameNative master `c1dc119` (30 Nov 2026), each made with `git format-patch`: 0001–0005 and, from 3 Dec, 0006 (keep the CPU awake while a download transfers). As changes to GameNative they are GPL-3.0, like GameNative. All six apply cleanly to `c1dc119` with `git am`, in order (tried on 6 Dec 2026), and the GameNative F7 build workflow applies every patch in the folder that way. Replaces D4.36: six patches, not five. | [doc] (the kit's code) | [kit/gamenative/patches](../kit/gamenative/patches); [kit/gamenative README](../kit/gamenative/README.md), "How they were checked" and "Downloads in the background: patch 0006"; [gamenative-f7.yml](../.github/workflows/gamenative-f7.yml), "Apply the kit's patches"; `chain verify` V20 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L16.22 | D16.38 | A session that signs the APK now on the hand-over ref (`refs/builds/gamenative-f7`, GameNative-F7-c0115b2) for route B gets no patch 0005, the one route B needs: rebuild with all six patches (0001–0006) before signing |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O16.7 | Which GameNative F7 APK ran patch 0004 on 3 Dec (D16.53): D8.22 and B16.2 (`GameNative-F7-3686bc9`), D16.38 (`51f07a6`) and D16.54 (`c0115b2`) each say theirs has not run on the phone, and each of the three holds 0004 | `adb shell dumpsys package app.gamenative.f7 \| grep -E 'versionName\|versionCode\|lastUpdateTime'`, or the owner's word on the APK installed | the phone and adb, or the owner | `3686bc9` [inferred]: the only one signed with the owner's key (D8.22); `51f07a6` carried only CI's debug key (D16.38), and `c0115b2` was not signed (D16.54) | D8.22, B16.2, D16.38, D16.54: which of them takes a mark; the 'Not yet run' lines in `kit/gamenative/README.md` |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
