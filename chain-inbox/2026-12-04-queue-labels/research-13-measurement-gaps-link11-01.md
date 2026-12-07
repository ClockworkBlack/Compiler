# research/13-measurement-gaps, link 11: who may read the GPU clock files, and what Perfetto can record without root

> **Slice:** `research-13-measurement-gaps-link11-01` · **Prefix:** `JC` · **Sections:** 9 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 19 of 25) (marked `src` or `repo`)

Qualcomm's reference SELinux policy for this chip (read in LineageOS's mirror) grants modern apps neither `gpuclk` nor `max_gpuclk` and grants the adb shell neither, yet Banana Native F7, built for targetSdk 35, reads both on the owner's phone and the phone's shell reads `thermal_pwrlevel` (staged RD4): Samsung's policy is wider than the reference for apps and for the shell, so every "expected refused" in the note is a guess until the phone answers. The KGSL trace event, the cap's own events and Samsung's shipping-build trace lines were already staged (XJD1–XJD10, HD49–HD55, GD34); new here are the reference policy's labels, the link and fixed-path traps for adb, the cooling device's name and range, Perfetto's polls and categories as read in its source, and two outside reports that the `power/` event was missing on an older Qualcomm phone. The note's "the kit's adb statement is a test fixture" is contradicted by the phone's own doctor runs (corrections below). Every line about Samsung's policy rests on Qualcomm's reference; Samsung's own policy was not found anywhere.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Summary | [research/13-measurement-gaps/notes/gap-gpu-clock-readers](../../research/13-measurement-gaps/notes/gap-gpu-clock-readers.md), "Summary" | JCD1, JCD2, JCD5, JCD11, JCD12, JCD24; the rest is staged as XJD1–XJD10 and TQD14, TQD28 | D10.32, D10.33, D10.34, D11.12, C11.5 |
| Claims | [research/13-measurement-gaps/notes/gap-gpu-clock-readers](../../research/13-measurement-gaps/notes/gap-gpu-clock-readers.md), "Claims" | JCD1–JCD3, JCD5–JCD19, JCD22, JCD23; claims 7, 8, 10, 11, 13–15, 17, 26 are staged as XJD1–XJD9; 44 and 46 as TQD28 and TQD14; 52 as XJD10; 30 is answered by GD8 | D10.31, D10.32, D10.33, D10.34, D11.10, D11.11, D11.12, D5.19 |
| Verbatim quotes | [research/13-measurement-gaps/notes/gap-gpu-clock-readers](../../research/13-measurement-gaps/notes/gap-gpu-clock-readers.md), "Verbatim quotes" | nothing new: quotes behind the claims, staged as JCD1, JCD2, JCD9, JCD11 and XJD1–XJD6 | D10.33 |
| What each source can and cannot show | [research/13-measurement-gaps/notes/gap-gpu-clock-readers](../../research/13-measurement-gaps/notes/gap-gpu-clock-readers.md), "What each source can and cannot show" | nothing new: a table of the claims' results; its `dumpsys thermalservice` row is answered by GD8 (the Fold 7's HAL lists no cooling device) | D10.32, D10.33 |
| Contradictions with the earlier reports | [research/13-measurement-gaps/notes/gap-gpu-clock-readers](../../research/13-measurement-gaps/notes/gap-gpu-clock-readers.md), "Contradictions with the earlier reports" | JCD5; the rest under "Corrections found" | D10.33, D11.12 |
| Dead ends | [research/13-measurement-gaps/notes/gap-gpu-clock-readers](../../research/13-measurement-gaps/notes/gap-gpu-clock-readers.md), "Dead ends" | JCO4; nothing else new: searches that found nothing (Samsung's policy, Qualcomm's site, statsd, Samsung services) | D10.34 |
| Open questions | [research/13-measurement-gaps/notes/gap-gpu-clock-readers](../../research/13-measurement-gaps/notes/gap-gpu-clock-readers.md), "Open questions" | JCO1, JCO2, JCO3, JCO5; question 5's first half is answered by JCD4 | O11.2, O11.3, O11.12 |
| 1. Verdicts | [research/13-measurement-gaps/notes/verification/gap-gpu-clock-readers.verify](../../research/13-measurement-gaps/notes/verification/gap-gpu-clock-readers.verify.md), section 1 | JCD4, JCD7, JCD25; the rest confirms XJD1–XJD9 | D11.12 |
| 3. New findings | [research/13-measurement-gaps/notes/verification/gap-gpu-clock-readers.verify](../../research/13-measurement-gaps/notes/verification/gap-gpu-clock-readers.verify.md), section 3 | JCD3, JCD4, JCD20, JCD21, JCD22; findings 4, 7 and 9 are staged as XJD8 and XJD10; finding 8 (an event that cannot be switched on is listed as failed) as HD50 | D10.34 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| JCL1 | Qualcomm's reference policy would refuse a targetSdk-35 app both `gpuclk` and `max_gpuclk`, and the shell `thermal_pwrlevel`; on the owner's phone the app read both (D11.12) and the shell read `thermal_pwrlevel` and `max_pwrlevel` (staged RD4). So Samsung's policy is wider than the reference for apps and for the shell, and no "expected refused" drawn from the reference holds for this phone until it is read there [inferred]. | JCD1, JCD2, JCD4, D11.12, D10.30 | link 11 (C11.5) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| JCO1 | Whether the Fold 7's kernel has the `power/gpu_frequency` event at all, and its label. We expect it present and labelled `debugfs_tracing` (S25+ source, Android 16 policy), though an SM8350 phone on Android 12 lacked it (JCD21). | `adb shell 'ls -Z /sys/kernel/tracing/events/power/ \| grep gpu; cat /sys/kernel/tracing/events/power/gpu_frequency/format'` | phone, adb | Whether any Perfetto recipe can give the clock for GameNative and Dolphin (XJL2, B10.4) |
| JCO2 | Which KGSL files the shell can read through the real device path rather than the `/sys/class/kgsl` link. We expect `gpubusy` and `gpu_model` at least, if Samsung keeps the fixed-address label (JCD3). | `adb shell 'for d in /sys/devices/platform/soc/*kgsl-3d0/kgsl/kgsl-3d0; do for f in gpubusy gpu_model gpuclk max_gpuclk thermal_pwrlevel; do echo "== $d/$f"; cat $d/$f 2>&1; done; done'` | phone, adb | Whether the kit's "denied" (D11.12, RD4) is the link or the file; which path B11.1 should read |
| JCO3 | The SELinux label of the `kgsl` trace group on the Fold 7. We expect `debugfs_tracing_debug` (no relabel), so `kgsl_thermal_constraint` stays closed. | `adb shell ls -Z /sys/kernel/tracing/events/kgsl` | phone, adb | Whether the cap itself can be traced (XJD4) |
| JCO4 | Samsung's own SELinux policy for the Fold 7 or any S25-family phone: no public dump found by codename or label search. | Pull the loaded policy over adb (staged HD59) and search it on the computer | phone, adb, a policy tool on the Chromebook | Every "expected" about adb and app access to KGSL files (JCL1) |
| JCO5 | Whether One UI 8 shows Developer options › System Tracing, and whether its CPU-frequency category carries `power/gpu_frequency` (JCD14, JCD23). | Open Developer options on the phone; record one short trace with the frequency category and open it at ui.perfetto.dev | phone | A no-computer route for the GPU clock |
| JCO6 | Whether a 30-minute Perfetto trace changes the temperature slope of a session. We expect no visible change (sparse events), not measured anywhere. | One A/B on a cool phone, traced against untraced, same scene and cap | phone, adb, two cool starts | Whether a traced run can count as a test run or must be its own arm |

## Corrections found

- `research/13-measurement-gaps/notes/gap-gpu-clock-readers.md`, claim 23 and "Contradictions with the earlier reports" row 1: says the kit's "this firmware does not let adb read the GPU clock" is a test fixture and "has never been measured on the Fold 7". The phone's `f7 doctor` found `gpuclk` unreadable over adb on 2 Dec (chain D11.12) and read `gpuclk` Permission denied with `thermal_pwrlevel` 0 and `max_pwrlevel` 0 readable on 3 Dec (staged RD4). The fixture exists (`kit/tests/test_tools.py` line 138) but the statement also rests on the phone. Already staged as XHD1.
- Same note, claim 22: lists "the runner targets SDK 25 or lower" as one possible explanation of the app's read; the repository already excludes it (`targetSdk 35`, JCD4), as the verification says.
- Same note, claim 24 and the contradictions table: cite `kit/f7kit/bench.py` line 55 for the busy file; on 4 Dec the read is on line 59 (line 51–54 is now a comment on `gpu_busy_percentage`'s window).
- Same note, "What each source can and cannot show" and probe step 6: expect `dumpsys thermalservice` to list a GPU cooling device "if Samsung's thermal HAL lists it"; on the Fold 7 the HAL's cooling-device list is empty in all three dumps of 3–4 Dec (staged GD8, HD9).
