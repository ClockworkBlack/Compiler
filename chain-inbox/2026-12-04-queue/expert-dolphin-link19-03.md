# expert/dolphin, link 19: the JIT's block cache, code memory and JitArm64's host-side machinery

> **Slice:** `expert-dolphin-link19-03` · **Prefix:** `QS` · **Sections:** 19 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 33 of 42)

> **Folded into the chain on 6 Dec 2026:** QSD1–QSD42 are chain rows: QSD1 is D19.183, QSD2 is D19.184, QSD3 is D19.185, QSD4 is D19.186, QSD5 is D19.187, QSD6 is D19.188, QSD7 is D19.189, QSD8 is D19.190, QSD9 is D19.191, QSD10 is D19.192, QSD11 is D19.193, QSD12 is D19.194, QSD13 is D19.195, QSD14 is D19.196, QSD15 is D19.197, QSD16 is D19.198, QSD17 is D19.199, QSD18 is D19.200, QSD19 is D19.201 (QSO1's "8 MiB on Linux" expectation was not sourced and is not in the chain row, which cites only the guard's 448 KiB minimum from `JitBase.h`), QSD20 is D19.202, QSD21 is D19.203, QSD22 is D19.204, QSD23 is D19.205, QSD24 is D19.206, QSD25 is D19.207, QSD26 is D19.208, QSD27 is D19.209, QSD28 is D19.210, QSD29 is D19.211, QSD30 is D19.212, QSD31 is D19.213, QSD32 is D19.214, QSD33 is D19.215, QSD34 is D19.216, QSD35 is D19.217, QSD36 is D19.218, QSD37 is D19.219, QSD38 is D19.220, QSD39 is D19.221, QSD40 is D19.222, QSD41 is D19.223, QSD42 is D19.224; QSL1–QSL4 are L19.41–L19.44; QSO1 is O19.17, QSO3 is O19.18, and QSO2 (page size) is answered by D10.172 (4,096-byte pages) and folded as L19.45, which D19.106 replaced on 6 Dec (the source reads the path: small pages, most likely). Section 2 and "Terms" of note 03 and section 2 of note 04 staged nothing new and are cited from M42.3. QSD16 is corrected by QXD9's reading (same chain row note).

These sections add what the chain lacks entirely: how Dolphin's ARM64 JIT keeps, links, clears and back-patches its code on an ARM64 phone, which logs and settings show it, and what a full clear costs. The most important finding is about versions: the notes describe Dolphin master at `44f6a703cbf2`, and several 2026 JIT changes they present as current (`94070473` lazy bit sets, `4c9019d6` per-block fault vectors, `819553ea`, `ffc28790`, `69b75fed`) are not in release 2609, so the phone's 2609b (D19.7) or installed 2603a (D19.1) runs the older code. No line here was measured on a Fold 7.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 6. The block cache as a data structure | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), section 6 | QSD1, QSD2, QSD3, QSD4 | — |
| 8. Assumptions that are checked at run time | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), section 8 | QSD5, QSD6 | — |
| 10. Code memory, W^X and the BLR stack guard | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), section 10 | QSD7, QSD8, QSD9 | — |
| 11. Profiling and debugging hooks | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), section 11 | QSD10, QSD11, QSD12, QSD13 | — |
| 12. The cached interpreter | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), section 12 | QSD14 | — |
| How to check | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), "How to check" | QSD15, QSD16 | — |
| In flux at the pin | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), "In flux at the pin" | QSD17, QSD18 | — |
| Terms | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), "Terms" | nothing new: definitions of words the staged lines already explain | — |
| Not covered | [expert/dolphin/03](../../expert/dolphin/03-jit-infrastructure.md), "Not covered" | QSD19, QSO1 | — |
| 1. The model in one screen | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), section 1 | QSD20 | — |
| 2. Map | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), section 2 | nothing new: a file index; the files it names are cited in the staged lines | — |
| 3. Class layout and start-up | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), section 3 | QSD21 | — |
| 5. The ARM64 emitter | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), section 5 | QSD22, QSD23, QSD24, QSD25 | — |
| 6. The register cache | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), section 6 | QSD26, QSD27, QSD28, QSD29, QSD30 | — |
| 7. Generated code: the dispatcher and the shared routines | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), section 7 | QSD31, QSD32 | — |
| 8. Code regions and how space is reused | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), section 8 | QSD33, QSD34, QSD35 | — |
| 9. Block exits and linking | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), section 9 | QSD36, QSD37 | — |
| 10. Fast-memory code paths and back-patching | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), section 10 | QSD38, QSD39, QSD40 | — |
| 11. Block-local optimisations as mechanisms | [expert/dolphin/04](../../expert/dolphin/04-jitarm64.md), section 11 | QSD41, QSD42 | — |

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

None. The notes are correct at their pin; the version gap (QSD18) is a finding about which release the phone runs, not an error in the notes.
