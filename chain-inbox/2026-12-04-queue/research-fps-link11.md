# research/fps, link 11: frame generation and upscaling, the memory-map table, and old driver claims

> **Slice:** `research-fps-link11` · **Prefix:** `YA` · **Sections:** 7 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 1 data lines (as staged: 11 of 35)

> **Folded into the chain on 6 Dec 2026:** YAD1–YAD5 are chain D3.30, D3.31, D18.132–D18.134; YAD6 is D18.135 and D18.136; YAD7 is D10.166 and YAD8 is held by D10.135 (and D10.166); YAD9–YAD35 are D7.77, D18.137, D18.138, D7.78, D7.79, D18.139, D18.140, D7.80, D3.32, D7.81, D18.141–D18.143, D3.33, D16.73, D17.60, D17.61, D16.74, D10.167, D7.82, D7.83, D17.62, D7.84, D10.168, D3.34, D12.347, D16.5 in order; YAL1–YAL3 are L7.45, L7.46, L18.32; YAO1 is O7.4. The Summary and the note's other claim rows are cited from M28.1. Corrections: `prior-gtav-64` already reads corrected and `prior-gtav-61` does not hold the Android 17 wording the correction note names (chain 28, "What this link changes"). Chain link 28 (`chain/28-q-gpu-a.md`).

The largest block is the frame-generation note's 51 claims: most are new to the chain, and the fact-check file corrects two of them (issue #626 was the Spirit Temple with non-default settings, not Kokiri at defaults; PR #2484's table is the formula's output, not a measurement). The key new finding for a 30 floor: Banana Native's `android` branch raised the frame step's drop-back fit from 0.85 to 0.95 after v0.3.54, so D7.33's 28.3 ms holds for the F7 builds (v0.3.54) but not for the next release; and an open PR reports Android 16/17 pacing daemons halving a frame-generated 30 → 60 to 15 → 30 when the ADPF target stays at 33.3 ms. The prior-GTA V ledger still marks two overturned rows (the phone on One UI 9, Android 17) as "current".

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 3.2 Fan-cooled: AYN Odin 3, Banana Native v0.3.51 and test builds based on it, system driver 512.800.72, Performance preset [8E] | [fps/03](../../research/fps/03-ocarina-of-time-in-banana-native.md), section 3.2 | YAD1 | D7.2, D6.8, D3.20, D11.14 |
| What changes against the earlier reports | [fps/03](../../research/fps/03-ocarina-of-time-in-banana-native.md), "What changes against the earlier reports" | YAD2 | D7.33, D18.12, C3.3, D18.13, L3.15, D3.1, D5.4, D6.4, D11.14 |
| 3.4 The memory-map crash | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 3.4 | YAD3, YAD4, YAD5, YAD6, YAD7, YAD8 | D7.23 |
| How sure is this | [fps/README](../../research/fps/README.md), "How sure is this" | YAD9 | the label set (chain README) |
| Summary | [fps/notes/cross-framegen-upscaling](../../research/fps/notes/cross-framegen-upscaling.md), "Summary" | YAD10, YAD13, YAD17, YAD21, YAD22 (its points are the claims below) | D7.10, D7.33, D7.34, D18.25, D3.8, D11.44, S16.8, S18.9 |
| Claims | [fps/notes/cross-framegen-upscaling](../../research/fps/notes/cross-framegen-upscaling.md), "Claims" | YAD10–YAD33, YAL1, YAL2, YAL3, YAO1 | D7.10, D18.25, D3.8, D3.1, D3.10, D3.19, D7.33, D11.44, L11.24, D18.48 |
| 7. Vulkan driver and firmware | [fps/notes/prior-gtav](../../research/fps/notes/prior-gtav.md), section 7 | YAD34, YAD35 | C1.6 (replaced), D1.13 (replaced), C12.2, C12.3, D12.26, D12.48, D11.14, D10.1, L10.5, D16.5 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YAD8 | Linux limits a process to 65,530 memory maps by default, and the owner's phone almost certainly keeps that default; nobody has read the limit on a Galaxy, and SELinux almost certainly refuses `adb shell` the read too. | [doc]; [inferred] | report | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 3.4 | link 10; the open read is the memory-maps slice's |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| YAL1 | Frame generation cannot help prove or reach a floor on this phone: it adds shown frames only (D7.10), the makers ask for a 30 base or more (YAD28), the measured runs did not hold their base (YAD12, YAD16), and on Android 16 a pacing daemon may halve it (YAD13). Keep it off in both apps while proving a floor, and on the F7 builds check it is off for every game (YAD21). | D7.10, YAD12, YAD13, YAD16, YAD21, YAD28, S18.9, S16.8 | link 7 |
| YAL2 | The F7 builds' frame step drops back at 28.3 ms (v0.3.54, D7.33); a rebase onto the next upstream release moves it to about 31.7 ms (YAD18). A floor result on build 4 does not carry over to a rebased build without a new run. | YAD18, D7.33, D4.33 | link 18 |
| YAL3 | With prewarm on and a long key list, the map count reaches 80 % two minutes after loading on an Odin 3 (YAD4); the F7 build has the arena, but a prewarm-heavy first session on this phone should still be watched with `f7 maps log`. | YAD4, YAD6, D7.23 | link 18 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- `research/fps/notes/cross-framegen-upscaling.md`, "Claims", row 14: issue #626 was the Spirit Temple with non-default settings, and the two presented medians are two digests of one run (the note's own fact-check, framegen-upscaling-14); staged as YAD16.
- Same file, row 31: "cap 30, x2, 120 Hz → 60" and the PR's table are the formula's output, not a measurement (framegen-upscaling-31); staged as YAD25.
- Same file, row 17: the "15 fps" rendered step does not exist (framegen-upscaling-17); and `FSTEP_FIT` is 0.95 on the `android` branch after v0.3.54, against chain D7.33's 0.85 (the section is newer for upstream, D7.33 stays right for v0.3.54); staged as YAD18.
- `research/fps/notes/prior-gtav.md`, section 7: row prior-gtav-64 ("SM-F966U1 runs One UI 9 / Android 17 … F966U1UESECZK2") is still marked "current", and row prior-gtav-61 says 1.4.1 started containers "on the owner's Android 17 phone"; the phone runs One UI 8.0 on Android 16 (D10.1). Both statuses are stale.
- `research/fps/06-memory-and-platform-stability.md`, section 3.4, gives the arena's cost as "0.63–1.19 blocks per pipeline"; `research/memory-maps/01-why-the-maps-fill.md`, section 5, separates 0.63–0.68 per live pipeline while prewarm made pipelines from 1.13–1.19 after an area load. Not a contradiction, but the range mixes two phases; YAD6 keeps the range and the memory-maps slice stages the split.
