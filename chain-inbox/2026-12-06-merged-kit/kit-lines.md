# The kit's lines, read again against the merged kit (6 December 2026)

> **Slice:** the chain lines that describe the `f7` kit and the DirectX 12 probe, against the kit after the merge of 6 Dec 2026 · **Prefix:** MK · **Sections:** 25 · **Prepared:** 6 Dec 2026, by the lead from five checkers' row-by-row reads (421 rows) · **Checked at the source:** 0 of 0 data lines (as staged: 18 of 18 lines on the first fold, 12 of 12 on the second, 6 of 6 on the fifth part)

Each line below states what the merged kit's code does where a chain line describes a kit that no longer exists: a default, what a command reads, prints, judges or voids, a test count, a pointer. Each was read at HEAD by a checker and again by the lead before it was staged. Each says which chain lines it replaces in whole or in part; the fold writes the marks. Pointers that only moved are edits, not lines: the decision files hold them with the fold's decisions ([the first part](../../handoff/2026-12-06-merge/kit-lines-decisions.jsonl), [the second](../../handoff/2026-12-06-merge/kit-lines-decisions-2.jsonl)); [the third](../../handoff/2026-12-06-merge/kit-lines-decisions-3.jsonl) holds only edits: the corrections the independent check of the first two found, read again at the code. [The fourth](../../handoff/2026-12-06-merge/kit-lines-decisions-4.jsonl) and [its follow-up](../../handoff/2026-12-06-merge/kit-lines-decisions-4b.jsonl) hold only edits too: the second independent check's corrections, read again at the code, and the standing lines that still said adb cannot read the GPU clock.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| `SAMPLE_SCRIPT`, `parse_sample`, the sampler, `summarise_dir` | `kit/f7kit/bench.py` | MKD1, MKD4, MKD5, MKL5, MKO1 | D24.43, D7.50 |
| `CHECK_SCRIPT`, `parse`, `judge`, `wait` | `kit/f7kit/heat.py` | MKD1, MKL3 | D5.192, D5.115 |
| `PROBES`, `run` | `kit/f7kit/doctor.py` | MKD2, MKB2 | D10.117 |
| marks, `analyze`, `HEAVY_DRAWS` | `kit/f7kit/heatlog.py` | MKD6, MKD7, MKC1, MKL4, MKB1 | D5.192, D45.16 |
| `floor_test`, `repeatability`, `compare` | `kit/f7kit/stats.py` | MKD4, MKL1 | D7.50 |
| `power_watts` | `kit/f7kit/thermal.py` | MKL5 | none |
| `PRIVATE`, `scan_files`, `audit` | `kit/f7kit/prep.py` | MKD3 | none |
| `Session.log`, `Session.record`, `raw` | `kit/f7kit/log.py` | MKD5, MKD2 | none |
| the `heat`, `bench`, `repeat`, `ab`, `report`, `chain` commands | `kit/f7kit/cli.py` | MKD4, MKD5, MKO1, MKC1 | D7.50 |
| the ten workflows | `.github/workflows/` | MKD3, MKD8 | none |
| the patches; `git am` on `c1dc119` | `kit/gamenative/patches/` | MKD8 | D16.54 |
| the probe and its README | `kit/wine/tools/d3d12probe/` | MKS1 | D15.50, D15.51 |
| section 3, the gap table | `research/fps/07-proving-a-30-fps-floor.md` | MKD4 | none |
| finding 2 | `research/13-measurement-gaps/README.md` | MKD1 | D21.10 |
| `bench_opts`, `_cool_down`, `cmd_ab`, `cmd_repeat` | `kit/f7kit/cli.py` | MKD9, MKL7, MKO2 | D7.50, D7.51 |
| `_HOLD`, `_cap_fps`, `analyze`; run E's log read with it | `kit/f7kit/heatlog.py` | MKD10, MKD11, MKL6 | D5.193 |
| `BACKEND_KEYWORDS`, the package scan | `kit/f7kit/doctor.py` | MKO3 | D10.131 |
| `judge`'s GPU lines, `--json` | `kit/f7kit/heat.py` | MKO5 | D11.89 |
| `@@CEIL`, `ceilings`, the power read | `kit/f7kit/bench.py` | MKO4, MKO6 | D24.43, D45.16 |
| `test_compare_rule`; `test_bench_run.py` | `kit/tests/` | MKB3 | none |
| run E's log read with `heat log`; `HEAVY_DRAWS`, `_mem_available` | `kit/f7kit/heatlog.py` | MKD12 | D5.101, D5.195 |
| `BACKENDS`, `BACKEND_KEYWORDS`, the app loop | `kit/f7kit/doctor.py` | MKD13 | D16.42 |
| the start check of 5 Dec, 14:47 (heat check, heat wait, meminfo) | `research/12-fold7-heat-fix/logs/` | MKD14, MKD15 | D45.14 |
| `floor_test`, `wilson`; the floor report | `kit/f7kit/stats.py` | MKD16 | D21.13 |
| patch 0004's first run; the APKs built | `kit/gamenative/README.md` | MKO7 | D16.53 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Conclusions

| ID | From | Conclusion | Status | Belongs to |
|---|---|---|---|---|

## Builds

| ID | Build | Rests on | Proof | Status | Belongs to |
|---|---|---|---|---|---|

## Settings

| ID | Setting | Where | Effect | State | From | Belongs to |
|---|---|---|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | We expect | It decides | Belongs to |
|---|---|---|---|---|---|---|

## Corrections found

- The chain lines each staged line replaces are named in its decision (its marks); the reasons are in the checkers' notes: kit/f7kit changed on 4–5 Dec on both lines of work, and the merge of 6 Dec kept both sides' features (handoff/2026-12-06-merge/PLAN.md, step 3, "The kit's lines").
- WUO1 (chain-inbox/2026-12-04-queue/expert-mesa-link12-11.md) names "the probe's Vulkan dump": the DirectX 12 probe has none in any version (it calls only DXGI and Direct3D 12). Correct it when it is folded.
