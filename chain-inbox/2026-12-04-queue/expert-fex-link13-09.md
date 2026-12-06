# expert/fex, link 13: FEX's two Windows modules under Wine (ARM64EC and WOW64)

> **Slice:** `expert-fex-link13-09` · **Prefix:** `WC` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (as staged: 41 of 48)

> **Folded into the chain on 6 Dec 2026:** WCD1 is chain D34.52, WCD2 D34.53, WCD3 to WCD6 D34.54, WCD7 D34.55, WCD8 D34.56, WCD9 D34.57, WCD11 D34.58, WCD12 D34.59, WCD13 D34.60, WCD14 D34.61, WCD15 D34.62, WCD17 D34.63, WCD18 D34.64, WCD19 D34.65, WCD20 D34.66, WCD21 D34.67, WCD22 D34.68, WCD23 D34.69, WCD24 D34.70, WCD25 D34.71, WCD26 D34.72, WCD27 D34.73, WCD29 D34.74, WCD30 D34.75, WCD31 D34.76, WCD32 D34.77, WCD34 D34.78, WCD35 D34.79, WCD36 D34.80, WCD37 D34.81, WCD39 D34.82, WCD41 D34.83, WCD42 D34.84, WCD44 D34.85, WCD47 D34.86 (with WCD16), WCD48 D34.87; WCD28 is held by D22.15, WCD38 by D22.9, WCD10 and WCD43 by D34.85 and D34.28; WCD33, WCD40, WCD45 and WCD46 were not folded (the link was near its size budget; they stay here); WCL1 to WCL5 are L34.12 to L34.16; WCO1 is O34.5, WCO2 O34.6. Sections 2 of expert/fex/09 and "Terms" and "Not covered" of expert/fex/08 are cited from M34.3.

These sections give the chain the mechanism under link 8's launcher story: FEX under Wine reads its settings once per process, from the files named for the executable and from the `FEX_*` variables of the environment block that process was created with, so per-program settings (GameNative's file for the service, patch 0009) work and nothing reaches a running process. The most important finding is a contradiction: in FEX's Windows code at the pin `FEX_SMCCHECKS=full` keeps every self-modifying-code write fault and adds a CRC check per instruction, so the claim in `kit/wine/README.md` (and the reading in D8.40) that Denuvo's `full` "avoids those faults" is wrong; and section 6 of the note still says the service ran on FEX's defaults, which D8.16 and L8.9 overturned on 3 December. New for the phone: FEX sets Turnip's `tu_override_uncached_as_cache_coherent` by itself, hides RDRAND on Oryon, logs nothing unless `FEX_SILENTLOG=0`, and several fixes (WOW64 syscall results, the termination race, WOW64 AVX) are on FEX main only, so a FEX-2611.1-based GameNative build lacks them.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Terms | [expert/fex/08](../../expert/fex/08-linux-usermode.md), "Terms" | nothing new: a glossary of FEX's Linux mode; MTRACK as the default SMC mode is staged as WCD31 | — |
| Not covered | [expert/fex/08](../../expert/fex/08-linux-usermode.md), "Not covered" | nothing new: its question whether any Android launcher runs FEX's Linux mode is answered by the chain (see Corrections) | D13.43, D13.49, D13.51 |
| 1. The model in one screen | [expert/fex/09](../../expert/fex/09-wine-arm64ec-and-wow64.md), section 1 | WCD1, WCD2 | D13.16 |
| 2. Map | [expert/fex/09](../../expert/fex/09-wine-arm64ec-and-wow64.md), section 2 | nothing new: a file index; its facts are staged from sections 3–13 | — |
| 3. ARM64EC: one process, two instruction sets | [expert/fex/09](../../expert/fex/09-wine-arm64ec-and-wow64.md), section 3 | WCD3, WCD4 | — |
| 4. The translator interface: every export | [expert/fex/09](../../expert/fex/09-wine-arm64ec-and-wow64.md), section 4 | WCD5, WCD6 | — |
| 5. WOW64: running 32-bit threads | [expert/fex/09](../../expert/fex/09-wine-arm64ec-and-wow64.md), section 5 | WCD7, WCD8 | D13.30 |
| 6. Configuration under Wine | [expert/fex/09](../../expert/fex/09-wine-arm64ec-and-wow64.md), section 6 | WCD9, WCD10, WCD11, WCD12, WCD13, WCD14, WCD15, WCD16, WCL1, WCL2 | D8.16, D8.17, D8.18, D8.40, S13.6, D17.21 |
| 7. TSO on Windows | [expert/fex/09](../../expert/fex/09-wine-arm64ec-and-wow64.md), section 7 | WCD17, WCD18, WCD19, WCD20, WCD21, WCD22, WCD23, WCL3, WCO1 | D13.17, D13.27, L13.13, B13.10, D13.57 |
| 8. Exceptions, contexts, suspension | [expert/fex/09](../../expert/fex/09-wine-arm64ec-and-wow64.md), section 8 | WCD24, WCD25, WCD26, WCD27 | — |
| 9. Self-modifying code and image tracking | [expert/fex/09](../../expert/fex/09-wine-arm64ec-and-wow64.md), section 9 | WCD28, WCD29, WCD30, WCD31, WCL4 | D8.15, D8.17, D8.40 |
| 10. Memory | [expert/fex/09](../../expert/fex/09-wine-arm64ec-and-wow64.md), section 10 | WCD32, WCD33 | — |
| 11. CPU features, statistics and logging | [expert/fex/09](../../expert/fex/09-wine-arm64ec-and-wow64.md), section 11 | WCD34, WCD35, WCD36, WCD37, WCD38, WCL5 | D13.12, D13.18, D13.20 |
| 12. The unix-side library and wine_builtin.bin | [expert/fex/09](../../expert/fex/09-wine-arm64ec-and-wow64.md), section 12 | WCD39, WCD40 | — |
| 13. Build, install, and how a launcher picks FEX | [expert/fex/09](../../expert/fex/09-wine-arm64ec-and-wow64.md), section 13 | WCD41 | D17.22, D16.7, D8.16 |
| Invariants | [expert/fex/09](../../expert/fex/09-wine-arm64ec-and-wow64.md), "Invariants" | WCD42, WCD43 | — |
| Pitfalls | [expert/fex/09](../../expert/fex/09-wine-arm64ec-and-wow64.md), "Pitfalls" | WCD44, WCD45, WCD46 | — |
| How to change it | [expert/fex/09](../../expert/fex/09-wine-arm64ec-and-wow64.md), "How to change it" | WCD47 | — |
| How to check | [expert/fex/09](../../expert/fex/09-wine-arm64ec-and-wow64.md), "How to check" | WCD48, WCO2 | D8.18 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WCD15 | The expert note's table of F7 Wine patches says that before patch 0006 "the Rockstar service ran at FEX defaults, at about 450 ms per message" and calls 0006 "Needed". | [report] | repo | [expert/fex/09](../../expert/fex/09-wine-arm64ec-and-wow64.md), section 6 | link 8; contradicts D8.16, L8.9 and C8.5 (the chain lines are newer, 3 Dec): Wine kept the three FEX location variables, GameNative's file gave the service Stability's values, and 0006's need is untested |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- **`kit/wine/README.md`** ("Device results", the 7005/7006 notes) says GameNative's Denuvo preset sets `FEX_SMCCHECKS=full`, "which avoids those faults". FEX's Windows `InvalidationTracker` at the pin disables page tracking only for `none`; `full` keeps the write faults and adds a CRC32 check per instruction. Held correctly in WCD28; consequence in WCL4. D8.40 repeats the README's reading ("lacked Denuvo's `FEX_SMCCHECKS=full` and checked … by memory tracking, the source of D8.15's write faults") and should say that `full` tracks memory too.
- **`expert/fex/09`**, section 6 (and Pitfalls P5): says that before patch 0006 the Rockstar service "ran at FEX defaults" and that 0006 is "Needed". The chain's newer lines (D8.16, L8.9, C8.5, 3 Dec) and `kit/wine/README.md` show Wine kept the three FEX location variables and GameNative's per-program file gave the service Stability's values; 0006's need is untested. Staged as WCD15.
- **`expert/fex/08`**, "Not covered": leaves open "whether any Android launcher runs FEX's Linux user mode; this repository's phone uses the Wine DLLs". GameNative's anti-cheat mode (1.4.2 prerelease) runs x86-64 Wine under FEX's Linux mode (D13.43, D13.49, D13.51); the phone's recorded runs used only the Wine DLLs.
