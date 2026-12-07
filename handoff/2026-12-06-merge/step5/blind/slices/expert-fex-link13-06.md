# expert/fex, link 13: FEX's memory model: TSO options and code, unaligned atomics, SMC, signals, threads, 32-bit space

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-fex-link13-06.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VZD19 | FEX's Linux frontend reserves signal 63 (`SIGNAL_FOR_PAUSE {63}`, `SignalDelegator.h`) for pausing threads, so a guest cannot use it; `SA_RESETHAND` is supported since `0152660af` (12 Oct 2026, in FEX-2611). | [doc] | src | [expert/fex/06](../../../../../expert/fex/06-memory-model-tso-smc-signals.md), section 8 | link 13; applies to FEX's Linux mode, as used by GameNative's anti-cheat mode (D13.51) |
