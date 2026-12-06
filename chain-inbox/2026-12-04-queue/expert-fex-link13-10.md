# expert/fex, link 13: what FEX's tests prove, and how to corner a FEX fault on the phone

> **Slice:** `expert-fex-link13-10` · **Prefix:** `WD` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 1 data lines (as staged: 19 of 27)

These sections tell a reasoner what a FEX release has and has not been tested for, and which switches GameNative's Wine leaves to isolate a translator fault on the phone. The most important finding: FEX's CI never runs its Windows modules (the MinGW tests are only built) and runs every assembly test with TSO off, so a FEX release says nothing about ARM64EC or memory-ordering behaviour such as Rockstar's launcher needed; and a Windows program can read the exact FEX build through CPUID leaf 0x40000001, the one way to answer O13.5's "which FEX ran". The pinned tree also shows FEX main at 149 commits past FEX-2611 on 2 Dec, not the 349 that D13.18 states, and disk-cache format 52 at the pin against 42 in FEX-2611 and 43 in FEX-2611.1.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| In flux at the pin | [expert/fex/09](../../expert/fex/09-wine-arm64ec-and-wow64.md), "In flux at the pin" | nothing new: its main-only commits and the unix-library paths are staged in `expert-fex-link13-09` (WCD8, WCD25, WCD36, WCD39); PR #6150 there as WCD21 | D13.18 |
| Terms | [expert/fex/09](../../expert/fex/09-wine-arm64ec-and-wow64.md), "Terms" | nothing new: a glossary of section 1–9 terms, staged with their facts in `expert-fex-link13-09` | — |
| Not covered | [expert/fex/09](../../expert/fex/09-wine-arm64ec-and-wow64.md), "Not covered" | WDO1 | D13.17 |
| 1. The model in one screen | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), section 1 | WDD1, WDD2 | — |
| 2. Map | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), section 2 | nothing new: a file index of FEX's test tree | — |
| 3. The assembly tests: format and harness | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), section 3 | WDD3 | — |
| 4. What the assembly runs vary, and what they cannot catch | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), section 4 | WDD4, WDD5 | — |
| 5. Instruction-count CI | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), section 5 | WDD6, WDD7 | — |
| 6. Whole-program and external suites | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), section 6 | WDD8 | — |
| 8. CI: workflows and hosts | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), section 8 | WDD9, WDD10 | — |
| 9. The debugging switches | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), section 9 | WDD11, WDD12, WDD13, WDD14, WDD15, WDD16 | — |
| 10. Locating a bug by layer | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), section 10 | WDD17, WDL1 | D8.17 |
| 11. Debugging under Wine on the phone | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), section 11 | WDD18, WDD19, WDO2 | D17.22, D13.53 |
| 12. Bisecting between monthly releases | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), section 12 | WDD20, WDD21, WDD22, WDL2 | D13.18, D16.7 |
| 13. A bug report FEX can act on, and a reproducer in FEX's format | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), section 13 | WDD23, WDD24, WDL3 | — |
| Invariants | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), "Invariants" | WDD25 | — |
| Pitfalls | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), "Pitfalls" | WDD26 | — |
| How to change it | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), "How to change it" | WDD27 | — |
| How to check | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), "How to check" | nothing new: build targets and runner commands for FEX's own tests, none usable on the phone | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WDD27 | FEX's recipe for a code-generation change: bump `FormatVersion` in `FEXCore/Source/Interface/Core/DiskCache.h`, run `ninja instcountci_tests` then `ninja instcountci_update_tests`, and review the JSON diff; for the owner's private builds only, by FEX's rule. | [doc] | report | [expert/fex/10](../../expert/fex/10-testing-and-debugging.md), "How to change it" | link 13 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- **Chain D13.18** (from [Wine 02](../../research/13-wine-proton/02-open-questions-answered.md), section 17) says FEX main had "349 commits since" FEX-2611.1 on 2 Dec 2026. In the pinned FEX tree (`efe2bb7c6`, 2 Dec, main), `git rev-list --count FEX-2611..HEAD` and `FEX-2611.1..HEAD` are both 149; `expert/pins.json` also records "FEX-2611 + 149 commits". Held in WDD21.
