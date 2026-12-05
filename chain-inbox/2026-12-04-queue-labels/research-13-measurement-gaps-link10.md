# research/13-measurement-gaps, link 10: the study's limits, dead ends and the GPU probe

> **Slice:** `research-13-measurement-gaps-link10` · **Prefix:** `JD` · **Sections:** 5 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (marked `src` or `repo`)

These five sections hold no new measured or read fact: they state what the measurement-gaps study could not reach (Qualcomm's own hosts, Samsung's policy and kernel for the Fold 7, per-core watts for this chip), give a read-only command list, and restate the verified claims that slice `research-13-measurement-gaps-link11-01` and the earlier XJ slice already stage. What they add is missing data, staged here as three open items: the run-to-run scatter of a capped game on the Fold 7, which every A/B rule of the study assumes; per-core CPU watts on this chip; and any measured CPU-against-GPU power split for a game on a Snapdragon 8 Elite.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 6. Limits | [research/13-measurement-gaps/README](../../research/13-measurement-gaps/README.md), section 6 | JDO1; nothing else new: the limits of the study itself (nothing run on the phone, mirrors instead of Qualcomm's hosts, 36 of 166 claims checked) | O10.9 |
| Dead ends | [research/13-measurement-gaps/notes/gap-cpu-heat-budget](../../research/13-measurement-gaps/notes/gap-cpu-heat-budget.md), "Dead ends" | JDO2, JDO3; nothing else new: searches that found nothing (Samsung's SM8750 tree refused, AOSP read in mirrors, no Dolphin or busy-wait power figure) | O10.9 |
| The five-minute probe | [research/13-measurement-gaps/notes/gap-gpu-clock-readers](../../research/13-measurement-gaps/notes/gap-gpu-clock-readers.md), "The five-minute probe" | nothing new: method only; its reads are open items O11.2, O11.3, XJO1, JCO1–JCO3, and its step 6 is answered by staged GD8 (no cooling device in the HAL's list) | O11.2, O11.3 |
| 2. Statements as the final report should carry them | [research/13-measurement-gaps/notes/verification/gap-gpu-clock-readers.verify](../../research/13-measurement-gaps/notes/verification/gap-gpu-clock-readers.verify.md), section 2 | nothing new: the verified wording of claims staged as XJD1–XJD9, HD52 and JCD1–JCD4, JCD7, JCD25 | D10.32, D10.33, D11.12 |
| 4. Pages to keep out of the report, and leads not opened | [research/13-measurement-gaps/notes/verification/gap-gpu-clock-readers.verify](../../research/13-measurement-gaps/notes/verification/gap-gpu-clock-readers.verify.md), section 4 | nothing new: hosts that could not be reached and leads not opened; Samsung's SM-F966 kernel release is chain O10.9; the policy is JCO4 | O10.9 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| JDO1 | The run-to-run scatter of one capped game scene on the Fold 7. The study's A/B simulations assume 3–5 % (staged XGD4); no phone figure exists. | Four or more cool-start runs of one scene at one cap, same settings, logged with `f7 bench` or Banana Native's pace lines | phone, cool starts | How many runs per arm an A/B needs (staged XGL3) |
| JDO2 | Watts of one busy CPU core at each clock step on this chip; only a tuner's whole-phone table for the standard 8 Elite (staged XGD12) and reviewers' single-core figures exist, and Geekerwan's per-core curves could not be read. | A one-thread load pinned from inside an app at two or three ceilings, read as battery power on a cool phone (the note's open question 7); no kit tool does it today | phone, an APK or a kit tool | Every CPU watt figure in the heat budget (JED1–JED5) |
| JDO3 | A measured CPU-against-GPU power split for any game, emulator or Wine and FEX session on a Snapdragon 8 Elite, and FEX's TSO cost in watts: none found. The only rail split is a Pixel's (staged XGD15). | The differential test of the note's reading 8 (one CPU lever per arm, battery power over minutes 2 and 3) | phone, cool starts, a working battery-power read (staged GD76) | Whether outdoor 30 fps is a CPU or a GPU problem (staged XGL2) |

## Corrections found

None.
