# research/13-banana-native, link 11: the "Recommended" rows and Qualcomm's 512.800 line

> **Slice:** `research-13-banana-native-link11` · **Prefix:** `XD` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 3 of 3)

> **Folded into the chain on 6 Dec 2026:** XDD1 is chain D18.145, XDD2 D18.146 (the dynamic-vertex-input and 6 MB figures were not found in the report; the prewarm default is from report 12's L4 evidence), XDD3 D18.147; XDL1 is L18.33. The Orbitals correction was already made in the report (STALE-FIXED). Chain link 28 (`chain/28-q-gpu-a.md`).

The design-patterns note credits the "Turnip over Qualcomm's drivers before 512.800" recommendation to the Orbitals note; at Banana Native v0.3.54 (41b24b42ee) Orbitals' profile has no `recommend` row and names no Qualcomm driver, and the rule is Fire Emblem Fortune's Weave's, keyed on the same `qcom_old` test the host uses in `vka_dev.c`. On the Fold 7 (0x80320027, minor 800) that test is false, so the phone gets no Turnip recommendation, keeps dynamic vertex input and keeps the pipeline prewarm on by default.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| P5. Per-game, per-version profiles + "Recommended" | [research/13-banana-native/design-patterns-and-engines/01](../../research/13-banana-native/design-patterns-and-engines/01-design-patterns.md), "P5. Per-game, per-version profiles + "Recommended"" | XDD1, XDD2, XDD3 | D3.7, D18.12 |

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

- `research/13-banana-native/design-patterns-and-engines/01-design-patterns.md`, P5, "What it buys": says "the Orbitals note recommends Turnip 'over Qualcomm's drivers before 512.800'". At Banana Native v0.3.54 (41b24b42ee) Orbitals' `game.tsv` has no `recommend` row and its README names no Qualcomm driver; the rule (Turnip for Qualcomm 512.x below 800) is in Fire Emblem Fortune's Weave's profile, line 45, and repeats the host's `qcom_old` test. Staged as XDD1 and XDD2.
