# research, link 5: the audit's stale fixes of 3 Dec (night), read against the logs and run A

> **Slice:** `research-link5` · **Prefix:** `WY` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 2 data lines (as staged: 4 of 5) (repo)

> **Folded into the chain on 6 Dec 2026:** WYD1 is held by D5.16, D5.7; WYD2 and WYD3 are chain D5.243; WYD4 is D10.142 (recounted: 35 files); WYD5 staged only that the audit left a fix queue and is carried by O9.39. WYL1 is L5.76; WYL2 is held by L5.65. WYO1 is O9.39.

This section is the record of the 3 Dec audit's corrections. Most rows only say where a chain line was changed, and those lines are already in the chain. The most important finding: since then, run A of 4 Dec settled the test this section set for C5.13. At thermal status 0 the game got the top CPU clocks, so the 1,996 / 1,958 MHz pair is a warm-skin step, not a ceiling (QAD8, QAL2, slice `chain-inbox-2026-12-04-fold7-runs-link5`). But run A was not played with the settings this section chose for it (WYD3). The status-4 reading the audit cited checks out in the stored log (WYD1).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Stale statements fixed on 3 December 2026 (night) by the audit of 3 Dec | [research/STALE-FIXED](../../research/STALE-FIXED.md), "Stale statements fixed on 3 December 2026 (night) by the audit of 3 Dec" | WYD1–WYD5 | C5.13, L5.20, L5.27, O9.2 (the run A settings and the C5.13 test); D5.13, D5.19, D5.20, L5.13, C5.12, D5.29 (round-4 changes); C11.5, L11.6, D11.12 (gpuclk only); L15.14, D12.21; C15.3; L8.18, C8.3, C8.4, D8.48, D8.18, D8.36, D8.47; C17.5, S17.32, O17.5; D16.10, D16.36, D16.50; C7.3, L13.14, S17.15, C1.5; C19.6, L19.11, D19.2, L19.1; O12.1, O12.2, L12.10; D18.12, D18.21, D18.37, D18.44, D18.50 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WYD3 | Run A (4 Dec) was played with Draw distance Auto, Keep cave walls on and Automatic settings off, by its notes "settings as on 1 December". This section and O9.2 chose the first session's Draw distance 150 with Fog Light. | [F7] | repo | [research/STALE-FIXED](../../research/STALE-FIXED.md), "Stale statements fixed on 3 December 2026 (night) by the audit of 3 Dec"; `research/12-fold7-heat-fix/logs/2026-12-04-run-a-notes.md` | link 5 and link 6; run A's frame rates compare with the last 1 Dec session's settings, not with the manifest's first record (WYL1) |
| WYD5 | The audit re-read each statement at its source before changing it, and left its other findings in its fix queue (the files of `audit/2026-12-03/`). | [report] | report | [research/STALE-FIXED](../../research/STALE-FIXED.md), "Stale statements fixed on 3 December 2026 (night) by the audit of 3 Dec" | link 5 and link 8; the audit's heat and GTA V files may still hold uncarried rows (WYO1) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| WYL2 | The 1,996 / 1,958 pair was read at status 0 near headroom 0.8 (D5.42) and at status 4, headroom 1.04–1.05 (WYD1). Run A got 3,532 / 4,473 at status 0 below 0.73 (QAD8). So the pair follows the skin's warmth across thermal statuses, as D5.49 says the caps follow temperature. | WYD1, D5.42, D5.49, QAD8 | link 5; supports QAL2 against C5.13 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- [research/STALE-FIXED](../../research/STALE-FIXED.md), this section, rows on `chain/05-heat.md` C5.13 and `research/STATE.md` ("The phone"; open item 8). These keep the 1,996 / 1,958 MHz pair as "policy or heat" and leave it to run A. Run A and run E of 4 Dec read 3,532 / 4,473 MHz at status 0 and headroom 0.73 or less, and the pair only near 0.8 (QAD8, QAL2). The pair is a warm-skin step, and C5.13's "policy, not heat" does not hold. These are newer measurements, staged in slice `chain-inbox-2026-12-04-fold7-runs-link5`.
- [research/STALE-FIXED](../../research/STALE-FIXED.md), this section, the privacy row: "all 34 `Date:` lines in the patch files". There are 35, all +0000 (WYD4).
- [research/STALE-FIXED](../../research/STALE-FIXED.md), this section, the run A row and O9.2 chose the first 1 Dec session's settings, but run A was played at Draw distance Auto (WYD3). This is a deviation from the plan, not an error in the row.
