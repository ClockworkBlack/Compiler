# research/13-fold7-firmware-and-android, link 10: firmware files, support dates, One UI's layers and Samsung's SDK

> **Slice:** `research-13-fold7-firmware-and-android-link10` · **Prefix:** `XF` · **Sections:** 10 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 0 of 9)

> **Folded into the chain on 6 Dec 2026:** XFD1 is chain D10.151, XFD2 D10.152 (relabelled [report]: another owner's dump), XFD3 D10.153, XFD4 D10.154, XFD5 D10.155, XFD6 D16.64 (D16.33 already carries the phone's find as D10.137), XFD7 D16.30, XFD8 D10.156, XFD9 D10.157, XFL1 L16.24, XFL2 L10.41; sections 2.3, 3.1, 3.5 and 5.2 staged nothing new and are cited from M25.4.

The firmware study's chapters are mostly held in link 10 already (vendor API, kernel hardening, seccomp, ANGLE, the build list); what is new is the Odin file layout, the support end date and One UI 9's rollout dates, what of One UI updates outside firmware, and the Galaxy Performance SDK's API. Its section 4.5 names the SDK's native library, `libperfsdk.performance.samsung.so`, which D16.33 says no public source names; the phone's own doctor run of 3 Dec (RD4, fold7-runs inbox) found that library present, so D16.33's "in no public source" is the older line.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1.1 The update package | [research/13-fold7-firmware-and-android/01](../../research/13-fold7-firmware-and-android/01-firmware.md), section 1.1 | XFD1, XFD2 | D10.4 |
| 1.9 Support window and the One UI 9 timeline | [research/13-fold7-firmware-and-android/01](../../research/13-fold7-firmware-and-android/01-firmware.md), section 1.9 | XFD3, XFD4 | D10.4, D10.40 |
| 2.3 Treble: the vendor interface | [research/13-fold7-firmware-and-android/02](../../research/13-fold7-firmware-and-android/02-android-architecture.md), section 2.3 | nothing new: the vendor side frozen at Android 15 (202404) and the HALs are held | D10.8, L10.3, C10.3 |
| 2.7 One UI's layers | [research/13-fold7-firmware-and-android/02](../../research/13-fold7-firmware-and-android/02-android-architecture.md), section 2.7 | XFD5 | D5.47, D4.1 |
| 3.1 Languages and hardening | [research/13-fold7-firmware-and-android/03](../../research/13-fold7-firmware-and-android/03-how-it-is-programmed.md), section 3.1 | nothing new for games: MTE's absence on Oryon and the kernel hardening are held | L10.11, D10.19, D10.20, D10.49 |
| 3.2 Build systems | [research/13-fold7-firmware-and-android/03](../../research/13-fold7-firmware-and-android/03-how-it-is-programmed.md), section 3.2 | XFD8 | D10.50 |
| 3.5 Kernel programming on this phone (study only) | [research/13-fold7-firmware-and-android/03](../../research/13-fold7-firmware-and-android/03-how-it-is-programmed.md), section 3.5 | nothing new: the S25+ mirror, its commits and the source-only route are held | D10.50, D10.51, D11.46, D11.12, D10.18 |
| 4.5 Samsung's developer resources | [research/13-fold7-firmware-and-android/04](../../research/13-fold7-firmware-and-android/04-coding-for-it.md), section 4.5 | XFD6 | D16.33, D4.13, D10.42 |
| 5.2 Glossary | [research/13-fold7-firmware-and-android/05](../../research/13-fold7-firmware-and-android/05-reference-commands-glossary.md), section 5.2 | nothing new: definitions of terms, no figures or settings | — |
| 2. Other corrections and findings that matter | [research/13-fold7-firmware-and-android/README](../../research/13-fold7-firmware-and-android/README.md), section 2 | XFD7, XFD9 | D13.31, D10.26, D10.37, D10.18, L10.18, D10.49, D10.24, O10.1 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None. (XFD6 contradicts chain line D16.33, which is older; the report itself is not contradicted by its source.)
