# Data: what the five checkers established from the Gemini Deep Research report

Staged for the chain (see [README.md](README.md)). Only confirmed claims, the corrected wording of corrected claims, and verified [new] findings are here. Refuted and unverifiable claims are in [rejected.md](rejected.md).

Columns, as the inbox asks:

- **Source**: where the fact stands, and **checked**, meaning a checker opened that source on 4 Dec 2026 and read the quoted line. Where a line rests on our own logs, the number was re-derived from the stored files. Lines marked **re-derived** I computed again myself with python3 over `timeline.tsv` or the dumps.
- **Belongs to**: first the chain link the line is bound for (added later on 4 Dec, by its fact, when the fold-in plan was drawn up), then the chain line, staged line (RD = runs folder, GD/GO/GX = the first Gemini round) or kit file it adds to, refines or contradicts.
- **From**: the verify file and row. V1 = [verification/verify-V1.md](verification/verify-V1.md), and so on to V5. "N" means a [new] finding of that checker.

Short names: **RD** = [../2026-12-04-fold7-runs/data.md](../2026-12-04-fold7-runs/data.md); **RR** = its [readings.tsv](../2026-12-04-fold7-runs/readings.tsv); **TL** = its [timeline.tsv](../2026-12-04-fold7-runs/timeline.tsv); **GD/GO/GX** = [../2026-12-04-gemini-research/](../2026-12-04-gemini-research/README.md); **dump A / dump E / dump 3 Dec** = the three `dumpsys thermalservice` files in [research/12-fold7-heat-fix/logs/](../../research/12-fold7-heat-fix/logs/); **AOSP-16** = the android16-release branch of AOSP, read on GitHub mirrors (aosp-mirror for frameworks/base, msft-mirror-aosp or LineageOS lineage-23.0 for sepolicy and frameworks/native, because googlesource was refused); **pa2q** = Samsung's public SM8750 kernel of the Galaxy S25+ (github.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q), the closest public stand-in for the Fold 7's unpublished kernel.

Times inside a run are given as minutes after the save loaded, never as clock times.

## Part 1. Samsung's SKIN value and its status

### What other Samsung phones log

| ID | Data | Label | Source | Belongs to | From |
|---|---|---|---|---|---|

### What the Fold 7 itself shows

| ID | Data | Label | Source | Belongs to | From |
|---|---|---|---|---|---|

### Android's status rule, and what it does on this phone

| ID | Data | Label | Source | Belongs to | From |
|---|---|---|---|---|---|

### Samsung's SIOP policy file

| ID | Data | Label | Source | Belongs to | From |
|---|---|---|---|---|---|

## Part 2. Repeat runs

### Published sources

| ID | Data | Label | Source | Belongs to | From |
|---|---|---|---|---|---|

### The statistics, recomputed

| ID | Data | Label | Source | Belongs to | From |
|---|---|---|---|---|---|

### What our own runs already answer

| ID | Data | Label | Source | Belongs to | From |
|---|---|---|---|---|---|

## Part 3. What the adb shell user can read (Android 16)

Rule used throughout: an AOSP rule is the platform's grant. Samsung's vendor policy can take access away (HD58), so access not yet tried on the phone is "allowed by AOSP, untested on Samsung".

### Perfetto and the GPU clock

| ID | Data | Label | Source | Belongs to | From |
|---|---|---|---|---|---|

### Memory, CPU and power nodes

| ID | Data | Label | Source | Belongs to | From |
|---|---|---|---|---|---|

### Shell commands

| ID | Data | Label | Source | Belongs to | From |
|---|---|---|---|---|---|
