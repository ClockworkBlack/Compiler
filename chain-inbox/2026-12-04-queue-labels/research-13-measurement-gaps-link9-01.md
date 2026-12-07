# research/13-measurement-gaps, link 9: the study's merge notes, ledger summary and working tables

> **Slice:** `research-13-measurement-gaps-link9-01` · **Prefix:** `JB` · **Sections:** 12 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 2 of 4 data lines (as staged: 4 of 10) (marked `src` or `repo`)

The working tables add three usable facts: by the tuner's table (re-read at its public source) a performance core at 2.75 GHz does about 6 % more Dhrystone-rated work than a prime core at 2.44 GHz for 0.78 W against 1.25 W, and past 2.9 GHz a performance core gives 14 % more clock for at least 45 % more power (JBD1, JBD2); Perfetto's own source puts `power/gpu_frequency` in the atrace `freq` category, so the phone's System Tracing app may record the GPU clock with no computer, if One UI shows the app (JBD8, JBD9); and the statistics tables say how many frames, minutes and sessions a claim needs (JBD3–JBD6). The merge notes, the ledger's summary and its pointers hold no new fact; the merge notes' line that adb's GPU-clock read was never tried is contradicted by the phone (correction below). The prime core's speed per clock rests on a Dhrystone figure, so JBD1 is a lower bound for the prime core's work (JAD10, JAD11 in this batch).

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 2. Already wired in by this branch | [research/13-measurement-gaps/MERGE](../../research/13-measurement-gaps/MERGE.md), section 2 | nothing new: which files the study's branch changed (an index, STATE.md lines, the corrections log) | — |
| 4. The STATE.md lines, for a conflicted merge | [research/13-measurement-gaps/MERGE](../../research/13-measurement-gaps/MERGE.md), section 4 | nothing new: the quoted lines restate facts staged as XJD1–XJD10, XGD17 and XHD1; one is contradicted (correction below) | D11.12, C11.5, O9.1, O9.6 |
| 5. Check before merging | [research/13-measurement-gaps/MERGE](../../research/13-measurement-gaps/MERGE.md), section 5 | nothing new: a test-count check (153 then) and the privacy rule | — |
| Summary | [research/13-measurement-gaps/claims-ledger](../../research/13-measurement-gaps/claims-ledger.md), "Summary" | nothing new: counts of the study's own claims (166 in the notes, 36 decisive, 27 confirmed, 9 corrected, none refuted) | — |
| Further findings from the fact-checkers | [research/13-measurement-gaps/claims-ledger](../../research/13-measurement-gaps/claims-ledger.md), "Further findings from the fact-checkers" | nothing new: pointers to findings staged as JAD2, JAD3, XGD17, XHD3, JAD11, XJD8 and GMD1 | — |
| A. One busy core, by clock (inferred from the tuner's table, base 1.0 W) | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "A. One busy core, by clock (inferred from the tuner's table, base 1.0 W)" | JBD1, JBD2; the per-core watts near 2.0 and 4.1 GHz are staged as XGD12 | D10.18, D5.42 |
| B. How many frames, minutes and sessions (inferred) | [research/13-measurement-gaps/notes/gap-error-bars](../../research/13-measurement-gaps/notes/gap-error-bars.md), "B. How many frames, minutes and sessions (inferred)" | JBD3, JBD4, JBD5, JBD6; sessions per arm and pairs are staged as XGD5 | D7.15, L7.19 |
| C. Which unit to count | [research/13-measurement-gaps/notes/gap-error-bars](../../research/13-measurement-gaps/notes/gap-error-bars.md), "C. Which unit to count" | nothing new: method only (count sessions, pairs or minutes, not frames), resting on XGD11, JAD22 and JAD21 | — |
| B. The 20-second smoke test (no config file) | [research/13-measurement-gaps/notes/gap-gpu-clock-readers](../../research/13-measurement-gaps/notes/gap-gpu-clock-readers.md), "B. The 20-second smoke test (no config file)" | nothing new: a command; Perfetto's command forms are staged as UGD17, the `gpufreq` track as XJD8 | O11.3, D10.32 |
| C. SQL (in the Perfetto UI's query box, or `trace_processor_shell`) | [research/13-measurement-gaps/notes/gap-gpu-clock-readers](../../research/13-measurement-gaps/notes/gap-gpu-clock-readers.md), "C. SQL (in the Perfetto UI's query box, or trace_processor_shell)" | JBD7, JBD10, JBL1; the kHz unit, the sleep value 0 and the standard-library table are staged as XJD1, XJD8 and GMD1 | O11.3 |
| D. Without a computer | [research/13-measurement-gaps/notes/gap-gpu-clock-readers](../../research/13-measurement-gaps/notes/gap-gpu-clock-readers.md), "D. Without a computer" | JBD8, JBD9, JBL2, JBO1 | D10.32 |
| 4. Pages to keep out of the report, and leads not opened | [research/13-measurement-gaps/notes/verification/gap-error-bars.verify](../../research/13-measurement-gaps/notes/verification/gap-error-bars.verify.md), section 4 | nothing new: pages that could not be opened or were not re-opened; two corrections to the note's readings below | — |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| JBD7 | Perfetto's CPU-frequency page (google/perfetto main, `docs/data-sources/cpu-freq.md`, read 5 Dec): "The event is emitted only when the frequency changes. This might not happen for long periods of times", and "Perfetto doesn't currently record the initial cpu frequency when the trace is started". | [doc] | src | [research/13-measurement-gaps/notes/gap-gpu-clock-readers](../../research/13-measurement-gaps/notes/gap-gpu-clock-readers.md), "C. SQL (in the Perfetto UI's query box, or trace_processor_shell)" | link 11; for O11.3 and B10.4: a second with no row is a held clock (JBL1) |
| JBD8 | Perfetto's predefined atrace categories (google/perfetto main, `src/traced/probes/ftrace/predefined_tracepoints.cc`, read 5 Dec): the `freq` list holds `power/cpu_frequency`, `power/gpu_frequency`, `power/clock_set_rate` and `power/cpu_frequency_limits` among others; the thermal list holds `thermal/thermal_temperature` and `thermal/cdev_update`. The phone's own traced_probes is Samsung's Android 16 build and may be older. | [doc] | src | [research/13-measurement-gaps/notes/gap-gpu-clock-readers](../../research/13-measurement-gaps/notes/gap-gpu-clock-readers.md), "D. Without a computer" | link 10; with D10.32: one category records the GPU clock |
| JBD9 | Android's developer page on on-device tracing: phones on Android 9 or later include a System Tracing app that records Perfetto traces without a computer, by category, with a Long traces option and size and duration limits; the traces open in the Perfetto UI. Whether One UI 8 on the Fold 7 shows it (Developer options › System Tracing) and which categories it lists is unread. | [doc] | report | [research/13-measurement-gaps/notes/gap-gpu-clock-readers](../../research/13-measurement-gaps/notes/gap-gpu-clock-readers.md), "D. Without a computer" | link 10; beside D10.32 (adb route); JBO1 |
| JBD10 | Under full GPU load the highest clock in a frequency trace is the cap, since KGSL applies the thermal and maximum limits before choosing a level; it fails when the GPU is not the limit (menus, capped light scenes), where the governor sits below the cap. On the 1 Dec log the clock equalled the cap in all 26 pace lines (JAD2). | [inferred] | report | [research/13-measurement-gaps/notes/gap-gpu-clock-readers](../../research/13-measurement-gaps/notes/gap-gpu-clock-readers.md), "C. SQL (in the Perfetto UI's query box, or trace_processor_shell)" | link 11; a way to read the cap for GameNative and Dolphin from a trace, beside XJL1's `thermal_pwrlevel` |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| JBL1 | The GPU-frequency event, like the CPU one, fires only on a change (KGSL also sends it on wake and sleep), and Perfetto records no starting value, so a GPU-clock track can begin with a gap and a flat stretch is a held clock, not lost data; time-at-clock sums must start from the first event. | JBD7, XJD1, XJD8 | link 11 (O11.3) |
| JBL2 | If One UI 8 shows the System Tracing app, ticking its CPU-frequency category should record the GPU clock with no computer, by Perfetto's category list; whether Samsung's build keeps that list is the test. | JBD8, JBD9, XJD6 | link 10 (D10.32) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| JBO1 | Whether One UI 8 on the Fold 7 offers System Tracing, and whether its frequency category records `power/gpu_frequency` | Developer options › System Tracing: tick the CPU-frequency and thermal categories, Long traces on, record a minute in a game, open the file at ui.perfetto.dev and look for a `gpufreq` track | The phone only | Whether the GPU clock can be logged for GameNative and Dolphin without a computer (JBL2) |

## Corrections found

- `research/13-measurement-gaps/MERGE.md`, section 4 (the STATE.md line to re-apply): "whether adb can read the GPU clock or its cap at all (never tested; the kit's "not readable" line came from a test fixture)". The phone's `f7 doctor` tried it on 2 Dec (chain D11.12) and on 3 Dec read `gpuclk` Permission denied with `thermal_pwrlevel` readable (RD4); already recorded under XHD1.
- `research/13-measurement-gaps/MERGE.md`, section 5: "the count stays at 153" tests; STATE.md now counts 239 kit tests. A stale count, not a fact to fold in.
- `research/13-measurement-gaps/notes/verification/gap-error-bars.verify.md`, section 4: the note's claim 23 gives the Odroid-XU+E study's per-game error "up to 13.91 %"; the fact-check found the 3.87 % average on the page but not the 13.91 % in the passages read. The note's claim 43 calls Mytkowicz's 7 % a "variation in speedup"; per the fact-check it is the variation of the suite's mean speedup between setups, and the 484 setups with "1.007 ± 0.003" are for one benchmark (perlbench).
