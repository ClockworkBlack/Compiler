# kit/gamenative, link 13: Rockstar's launcher under the arm64ec Proton (issue A)

> **Slice:** `kit-gamenative-link13` · **Prefix:** `NV` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 1 data lines (as staged: 3 of 3) (marked `src` or `repo`)

Issue A is the most fully held section of the kit in the chain: the launch variable, the service crash, the Direct3D 10.1 abort, error 433, the TSO runs and the run that worked are D8.2 to D8.6 and D8.15 to D8.19. Three details were not held, all re-read in the device record (the kit's GameNative and Wine READMEs): the service's 2 MiB allocation failure and 30 s transaction time-out in the third device run, its trace rate in the same run, and what patch 0007 ruled out.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Issue A | [upstream report](../../kit/gamenative/upstream-report-gta5-activation.md), "Issue A" | NVD1, NVD2, NVD3 | D8.2, D8.3, D8.4, D8.5, D8.6, D8.15, D8.16, D8.17, D8.18, D8.19, D8.40 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| NVD3 | F7 Wine's patch 0007 (signer diagnostics: `crypt32` and `wintrust` log how `RockstarService.exe` inspects the launcher's signature) showed that the service uses only `WinVerifyTrust`'s result, which ruled out the signature theories. Re-read in the kit's Wine README, patch table, row 0007 | [F7] | repo | [upstream report](../../kit/gamenative/upstream-report-gta5-activation.md), "Issue A" | link 13; adds to D8.40, C8.5 (0007 is diagnostic only) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None.
