# expert/fex, link 13: FEX in 2026, release by release, and what a FEX-2611 build lacks

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-fex-link13-11.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WED4 | FEX's `FEXOfflineCompiler` has targeted the WOW64 and ARM64EC modules since `08ed4fb98` (#5546, FEX-2607), compiling a Windows image's code ahead of time keyed per loaded image; the WOW64 part of the code cache is still open upstream as PR #6072 (opened 28 Oct 2026 by GameNative's author). | [doc] | report | [expert/fex/11](../../../../../expert/fex/11-bleeding-edge-2026.md), section 3.1 | link 13; the offline compiler GameNative ships as `FEXOfflineCompiler64.exe` (D13.53) is this tool |
| WED21 | FEX's disk-cache folder name hashes `FormatVersion` into its machine bucket (`MachineBucketData` in `DiskCache.cpp`), and the version is 42 in FEX-2611, 43 in FEX-2611.1 and 52 at the pin, so FEX-2611, 2611.1 and pin builds share no disk cache. | [doc] | src | [expert/fex/11](../../../../../expert/fex/11-bleeding-edge-2026.md), section 5 | link 13; with WDD7, WDL2 |
