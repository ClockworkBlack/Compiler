# expert, link 13: FEX's two Wine modules, its defaults, and the Turnip option FEX sets by itself

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-link13.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QED1 | FEX (pin `efe2bb7c6373`) is two DLLs under Wine: `Source/Windows/ARM64EC/libarm64ecfex.def` names `libarm64ecfex.dll` (64-bit, ARM64EC: exports `ProcessInit`, `ThreadInit`, `BeginSimulation`, `DispatchJump`, `NotifyMemoryAlloc` and the other memory hooks), and `Source/Windows/WOW64/libwow64fex.def` names `libwow64fex.dll` (32-bit code: the `BTCpu…` set, including `BTCpuSimulate` and `BTCpuProcessInit`) | [doc] | src | [expert/01](../../../../../expert/01-stack-on-the-fold7.md), section 3 | link 13: which FEX module a crash names tells 64-bit from 32-bit code (the Rockstar launcher's helpers) |
