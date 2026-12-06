# research/memory-maps, link 10: the kernel's map limit on the Fold 7, and how to read it

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/research-memory-maps-link10.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YPD7 | The Fold 7's limit: 65,530 memory maps per process, inferred and not read on the phone. It rests on the kernel default, `init` being the only writer, stock startup scripts not writing it, the published 8 Elite crashes fitting it, and nothing on the phone saying otherwise; it would be wrong only if Samsung's own startup scripts set another value, which nobody has looked at. | [inferred] | report | [memory-maps/02](../../../../../research/memory-maps/02-the-fold-7-limit.md), "The answer" | link 10; turns D7.23's "by default" into an open reading (YPO1) |
