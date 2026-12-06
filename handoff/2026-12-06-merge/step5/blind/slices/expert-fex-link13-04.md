# expert/fex, link 13: FEX's IR pitfalls and its ARM64 back end (registers, calls, block caches, code buffers)

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-fex-link13-04.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VXD32 | FEX commit `5006e0249` (21 Sep 2026, in FEX-2611) fixed a range check of `InterruptFaultPage` that was at the limit of an immediate; `EmitJITCode` was named `CompileCode` until `460990876` (2 Nov 2026, in FEX-2611). | [doc] | src | [expert/fex/04](../../../../../expert/fex/04-arm64-jit-backend.md), "Pitfalls" | link 13; GameNative's FEX source uses the new name |
| VXD31 | FEX's block exits compare with `sub` + `cbz`, not `cmp`, because NZCV may hold live guest flags; and the comment block "Our allocation: X0 = ThreadState, X1 = MemBase …" in `EmitJITCode()` is stale (state is x28, there is no memory-base register). | [doc] | report | [expert/fex/04](../../../../../expert/fex/04-arm64-jit-backend.md), "Pitfalls" | link 13; reading aids for a disassembly |
