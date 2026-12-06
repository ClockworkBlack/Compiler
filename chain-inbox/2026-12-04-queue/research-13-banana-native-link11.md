# research/13-banana-native, link 11: the "Recommended" rows and Qualcomm's 512.800 line

> **Slice:** `research-13-banana-native-link11` · **Prefix:** `XD` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 3 data lines

> **Folded into the chain on 6 Dec 2026:** XDD1 is chain D28.83, XDD2 D28.84 (the dynamic-vertex-input and 6 MB figures were not found in the report; the prewarm default is from report 12's L4 evidence), XDD3 D28.85; XDL1 is L28.13. The Orbitals correction was already made in the report (STALE-FIXED). Chain link 28 (`chain/28-q-gpu-a.md`).

The design-patterns note credits the "Turnip over Qualcomm's drivers before 512.800" recommendation to the Orbitals note; at Banana Native v0.3.54 (41b24b42ee) Orbitals' profile has no `recommend` row and names no Qualcomm driver, and the rule is Fire Emblem Fortune's Weave's, keyed on the same `qcom_old` test the host uses in `vka_dev.c`. On the Fold 7 (0x80320027, minor 800) that test is false, so the phone gets no Turnip recommendation, keeps dynamic vertex input and keeps the pipeline prewarm on by default.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| P5. Per-game, per-version profiles + "Recommended" | [research/13-banana-native/design-patterns-and-engines/01](../../research/13-banana-native/design-patterns-and-engines/01-design-patterns.md), "P5. Per-game, per-version profiles + "Recommended"" | XDD1, XDD2, XDD3 | D3.7, D18.12 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XDD1 | Banana Native v0.3.54 (41b24b42ee), `dm/games/04007EF01F8AE000/game.tsv` (Fire Emblem Fortune's Weave), line 45: `recommend driver.id=8,driver.version&0xffc00000=0x80000000,driver.version&0x3ff000<0x320000 driver=18`, an installed Turnip (driver ID 18) when the phone's own driver is Qualcomm's 512.x below 512.800; line 50: `recommend any upscaler=fsr3` on every phone. Orbitals' profile (`dm/games/040032B023CA4000/game.tsv`) has no `recommend` row, and its README names no Qualcomm driver version. | [doc] | src | [research/13-banana-native/design-patterns-and-engines/01](../../research/13-banana-native/design-patterns-and-engines/01-design-patterns.md), "P5. Per-game, per-version profiles + "Recommended"" | link 3 (and 11); beside D3.7 (Ocarina's own row, the system driver from 0x80320000); corrects the note's Orbitals attribution |
| XDD2 | Banana Native v0.3.54, `dm/gfx/vk_android/vka_dev.c` line 338: `qcom_old = driver_id == VK_DRIVER_ID_QUALCOMM_PROPRIETARY && (dv >> 22) == 512 && (dv >> 12 & 0x3ff) < 800`; with `qcom_old` set, dynamic vertex input is off unless `DM_VK_VIN_DYN` says otherwise (line 346), and per Fire Emblem's README the pipeline prewarm is off by default (`DM_VK_PREWARM`), because on the AYN Thor's 512.676 each pipeline appeared to hold about 6 MB of driver memory. | [doc] | src | [research/13-banana-native/design-patterns-and-engines/01](../../research/13-banana-native/design-patterns-and-engines/01-design-patterns.md), "P5. Per-game, per-version profiles + "Recommended"" | link 11; the host's own old-Qualcomm switch, the test the profile row repeats |
| XDD3 | Banana Native's README (v0.3.54, line 36): "Games with a recommendation for your phone show it at the top of their ⋯ page: one tap applies it." | [doc] | src | [research/13-banana-native/design-patterns-and-engines/01](../../research/13-banana-native/design-patterns-and-engines/01-design-patterns.md), "P5. Per-game, per-version profiles + "Recommended"" | link 18; where the owner sees D3.7's recommendation |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XDL1 | The Fold 7's driver reports 0x80320027: major 512, minor 0x320 = 800, so `qcom_old` is false. Ocarina's page offers the system driver (D3.7), no game offers it Turnip by the 512.800 rule, and dynamic vertex input and the pipeline prewarm stay on by default on this phone. | XDD1, XDD2, D3.7 | link 11 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- `research/13-banana-native/design-patterns-and-engines/01-design-patterns.md`, P5, "What it buys": says "the Orbitals note recommends Turnip 'over Qualcomm's drivers before 512.800'". At Banana Native v0.3.54 (41b24b42ee) Orbitals' `game.tsv` has no `recommend` row and its README names no Qualcomm driver; the rule (Turnip for Qualcomm 512.x below 800) is in Fire Emblem Fortune's Weave's profile, line 45, and repeats the host's `qcom_old` test. Staged as XDD1 and XDD2.
