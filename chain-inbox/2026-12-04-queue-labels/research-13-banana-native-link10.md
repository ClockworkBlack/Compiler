# research/13-banana-native, link 10: firmware, root and One UI settings in report 13

> **Slice:** `research-13-banana-native-link10` · **Prefix:** `JQ` · **Sections:** 5 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 7 data lines (marked `src` or `repo`)

Little here is new: the SM-F966U1's One UI 9 build and date, the unlock lock and the advice on RAM Plus and Game Mode are already chain lines (D10.4, D10.6, D10.7, D10.55, D18.29). What the chain lacks is small: the size of Korea's first One UI 9 download, the US carrier and global build names, the start of One UI 9.5's beta, and three Banana Native details from its wiki and history (battery saver cuts clocks, All files access lets dumps be read in place, an ADB control switch off by default). The report names no page per fact and the project's server cannot be opened from here, so every line stays `report`. The two source-list sections hold only addresses.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 3.2 Firmware status (December 2026) | [13-banana-native/03](../../research/13-banana-native/03-fold7-hardware-thermals-oneui.md), section 3.2 | JQD1, JQD2, JQD3, JQD4 (the SM-F966U1's F966U1UEUCCZIH of 6 Oct and F966U1UESECZK2 of 17 Nov are D10.4; the phone's own F966U1UES5AYJ3 is D10.1; Korea's build and date are staged as XFD4; Android 13 or later is D18.11) | D10.1, D10.4, D10.40, D18.11 |
| 3.3 Root and bootloader | [13-banana-native/03](../../research/13-banana-native/03-fold7-hardware-thermals-oneui.md), section 3.3 | nothing new: the missing OEM unlocking switch, the unlock code reported gone and US models never unlockable are D10.6; the `other.locked` flag is D10.7 | D10.6, D10.7, S10.3 |
| 3.6 One UI settings (general Samsung guidance; Banana Native-specific behavior is marked) | [13-banana-native/03](../../research/13-banana-native/03-fold7-hardware-thermals-oneui.md), section 3.6 | JQD5, JQD6, JQD7 (Prepare's 20–45 min in the background is D18.7; RAM Plus D10.55; the game category D18.29, O11.4; Pause USB Power Delivery is advice the report's own status box withdraws for runs, which are measured unplugged) | D18.7, D10.55, D18.29, O11.4 |
| Android platform and Game Mode | [design-patterns study, sources](../../research/13-banana-native/design-patterns-and-engines/sources.md), "Android platform and Game Mode" | nothing new: a list of addresses (the `cmd game` source, the headroom API, user reports); the facts drawn from them are cited at the study's sections (D7.28, D18.29, staged TMD2) | D7.28, D18.29 |
| The Fold 7: hardware, stress tests, firmware, bootloader | [13-banana-native/sources](../../research/13-banana-native/sources.md), "The Fold 7: hardware, stress tests, firmware, bootloader" | nothing new: a list of addresses; the stress figures are D1.11 and D5.8, the One UI 9 dates D10.4 and JQD1–JQD3 | D1.11, D5.8, D10.4 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| JQD1 | Korea's first stable One UI 9 build for the Galaxy Z Fold 7, F966NKSUCCZIH, was a 534.56 MB download for beta testers in late September 2026 (report 13; the figure is Android Headlines', and another outlet gives about 550 MB) | [report] | report | [13-banana-native/03](../../research/13-banana-native/03-fold7-hardware-thermals-oneui.md), section 3.2 | link 10; adds the size to XFD4 (staged: the build, dated 28 Sep 2026 on Samsung's Korean page) |
| JQD2 | The US carrier Fold 7 (SM-F966U) got One UI 9 as F966USQUCCZIH from about 5 Oct 2026, and the global SM-F966B got F966BXXUCCZIH after it (report 13, from SamMobile and Nokiamob) | [report] | report | [13-banana-native/03](../../research/13-banana-native/03-fold7-hardware-thermals-oneui.md), section 3.2 | link 10; adds the build names to D10.4 (the SM-F966U1's F966U1UEUCCZIH of 6 Oct); XFD4 (staged) dates the US carrier models from 2 Oct, so the 5 Oct here is most likely a later report of the same rollout; differs from XFD4 and NND5 (US carrier models from about 5 Oct here, from 2 Oct there; no page was opened again) |
| JQD3 | One UI 9.5 beta 1 began on 18 Nov 2026 by Wikipedia's One UI table; whether it reached the Fold 7 was not verified | [report] | report | [13-banana-native/03](../../research/13-banana-native/03-fold7-hardware-thermals-oneui.md), section 3.2 | link 10; adds the start to D10.40 (beta 2 on 2 Dec 2026, Galaxy S26 only, no Fold 7 build seen) |
| JQD4 | Banana Native's testers run it on Samsung phones on Android 17 (report 13, from the project's issue tracker; no issue named) | [report] | report | [13-banana-native/03](../../research/13-banana-native/03-fold7-hardware-thermals-oneui.md), section 3.2 | link 18; adds to D18.11 (Android 13 or later) and D4.37 (GameNative's Android 17 crash): an Android 17 update is not known to stop Banana Native |
| JQD5 | Banana Native's wiki says battery saver and Samsung's low-power modes cut clocks, so they should be off while playing (report 13; wiki page not named) | [doc] | report | [13-banana-native/03](../../research/13-banana-native/03-fold7-hardware-thermals-oneui.md), section 3.6 | link 10; no chain line on battery saver |
| JQD6 | Banana Native's launcher card asks for All files access; with it, dumps and `.nup` files are read in place, without it a dump is copied into the app's own storage (report 13, from the project's docs) | [doc] | report | [13-banana-native/03](../../research/13-banana-native/03-fold7-hardware-thermals-oneui.md), section 3.6 | link 18; adds to D18.7 (the pack beside the dump): without the permission a game's storage use doubles |
| JQD7 | Banana Native has its own ADB control switch, off by default, added in v0.2.8 (10 Nov 2026), so Developer options are not needed to play (report 13, from the release notes and the app) | [doc] | report | [13-banana-native/03](../../research/13-banana-native/03-fold7-hardware-thermals-oneui.md), section 3.6 | link 18; no chain line on the switch |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- Section 3.2 dates the US carrier models' One UI 9 (F966USQUCCZIH) from about 5 October 2026; the firmware report (13, firmware and Android, 01, section 1.9) has them from 2 October. Neither date is read here at Samsung's page.
