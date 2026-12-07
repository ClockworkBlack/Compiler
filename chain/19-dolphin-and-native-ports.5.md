# Link 19, page 5: Dolphin and the native ports, continued

Page 5 of [link 19](19-dolphin-and-native-ports.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 19's numbering (`python3 kit/f7.py chain next 19` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|

## Logic

| ID | From | Therefore |
|---|---|---|
| L19.60 | D19.2, D19.360, D19.361, D19.362, D19.241, D19.238, D19.270, D19.254, L19.32, C19.1 | 2609b, which C19.1 asks for, carries the colour work-around and the driver-version fetch by its release notes (D19.2) and, by Dolphin's 2609 progress report, the save-state LZO and FIFO-log bounds checks (D19.360, D19.361, D19.362). The other Oct–Dec 2026 changes not in tag 2609 (the cheaper logging `d02fc5f4`, D19.241; the restored-FIFO-pointer check `f5438ce0`, D19.360, D19.361, D19.362; the hotkey threads, D19.270; custom drivers on any vendor, D19.254) are master-only as far as a clone without the 2609b tag can show. None changes NFL Street's picture or this phone's driver path, so none is a reason to take a development build over 2609b; the ARM64 texture decoder and vertex loader are the one CPU-side reason (L19.32) [inferred]. |
| L19.61 | D19.353, D19.363, D19.15, L19.19, C19.3 | Dolphin has released every quarter (2512, 2603, 2606, 2609 by the tags), so a 2612 release is due about now, December 2026. It will carry the master-only changes and, if merged by then, pull request #14819 (open at the pin, 3 Dec), which ends five Qualcomm work-arounds at drivers below this phone's (D19.15, L19.19). So read a new release's Qualcomm entries and check the picture, depth first, before it replaces 2609b on the phone [inferred]. |
| L19.62 | D19.365, D19.366, D19.60, D19.144, D19.31 | NFL Street's first session on the Fold 7, not a timed run, should fold and unfold the phone once right after the game starts and once mid-game: each recreates Dolphin's emulation screen (D19.60), the call into the core then comes from whatever thread the app uses (D19.144), and the restore path behind it has broken before (`480968f0`, in tag 2609: an orientation change at a NetPlay start loaded a temporary save state). No Dolphin run on any Android device covers it (D19.31) [inferred]. |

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

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
