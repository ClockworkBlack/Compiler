# research, link 13: the Thor's GTA V container, round 4 and the source check

> **Slice:** `research-link13` · **Prefix:** `XA` · **Sections:** 3 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 3 of 10)

> **Folded into the chain on 6 Dec 2026:** XAD1 is chain D1.30, XAD2 D1.31, XAD3 D5.250, XAD4 D6.44 (refines D6.23), XAD5 D12.361 and D12.362, XAD6 D13.275, XAD7 D16.75, XAD8 D17.63, XAD9 D17.64, XAD10 D12.363; XAL1 is L7.47 (changed: the pin's pass-4 gain is within the noise, D1.9), XAL2 C5.27, XAL3 L13.62; XAO1 is O16.9. XAD5's remark that builds older than 20 Nov have the 65 KiB typo does not hold for V30; XAD6 to XAD9 sit under the "source check" heading of STALE-FIXED, not the "evening" one. All three sections are cited from chain link 34.

Most of these three sections is already in the chain; what is new is the Thor's full container recipe and its overall-FPS column (the pin's pass-4 gain did not survive into the whole benchmark), the exact thresholds of Banana Native F7 patches 0014 and 0015 (two heat marks, 0.85 in Banana and 0.80 in GameNative, the Banana one compiled in), and Mesa's Adreno 830 entry, which also names a KGSL chip ID 0x44050100 as "Adreno (TM) 831". No report statement was found that its source contradicts; XAD4 refines D6.23's "ends after 30 s below" to "below 0.80".

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 3.2 Best-known GTA V configuration (adapt to Fold 7) | [research/02](../../research/02-cutting-edge-fixes-build-vs-use-roadmap.md), section 3.2 | XAD1, XAD2 | D1.9, D1.10, D1.14, D1.20, C1.5, C12.3, D13.56, D7.7 |
| Stale statements fixed on 3 December 2026 (evening) by the chain's round 4 and stale pass 5 | [research/STALE-FIXED](../../research/STALE-FIXED.md), "Stale statements fixed on 3 December 2026 (evening) by the chain's round 4 and stale pass 5" | XAD3, XAD4, XAD6, XAD7, XAD8, XAD9, XAD10 | D6.23, C5.3, D18.48, D5.15, L5.19, D18.46, D18.23, D7.14, L7.19, D7.33, D7.34, D3.21, D18.44, D18.12, D18.21, D18.29, D18.50, D12.62, D12.72, D12.73, D12.74, D12.48, D16.46, D16.49, D16.50, D17.42, D17.44, D10.52, D10.53, D11.46, D11.48, D13.49, D13.50, D15.43, D15.44, D7.29, D3.23, D17.9, D14.23, D14.31, D12.66, D12.67, D2.34 |
| Stale statements fixed on 3 December 2026 by the chain's source check | [research/STALE-FIXED](../../research/STALE-FIXED.md), "Stale statements fixed on 3 December 2026 by the chain's source check" | XAD5 | D8.27, D12.8, D13.49, D13.50, D16.46, D17.24, D17.30, D17.43, D19.55, D14.2, D16.31, D8.36, L14.9, D11.22, D11.30, D13.32, D17.31 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XAL2 | Two heat marks coexist on the phone: Banana Native F7's 0.85 (compiled into patches 0014 and 0015) and GameNative F7's 0.80 (D16.32, C5.3); once the Fold 7's thresholds are read, Banana's mark needs a rebuild to move, GameNative's needs a patch edit. | XAD3, XAD4, C5.3, D16.32, O9.1 | link 5 |
| XAL3 | An x86-64 Proton in a Bionic container on the Fold 7 means Box64 for all of Wine, the route on which Rockstar's launcher failed on the Thor; the only x86-64 Wine under FEX is the anti-cheat switch. | XAD6, D1.10, D13.51 | link 13 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
