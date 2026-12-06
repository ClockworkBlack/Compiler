# research, link 13: reports 02, 04 and 05 on translators, caches and native builds

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue-labels/research-link13-01.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| UXD5 | FEX commit `a6c9df1a6` (19 May 2026, first in FEX-2607) limits the `dc zva` way of zeroing for `vzeroupper` and `vzeroall` to Ampere CPUs; its message says `dc zva` "is actually dramatically slower" on Oryon around barriers, and its "X2E" microbenchmark gives `dc zva` 145.68 ns per `vzeroupper` against 1.99 ns for the store path (pinned FEX tree `efe2bb7`). | [other] (a Snapdragon X2 Elite, as the commit's "X2E" label) | src | [research/04](../../../../../research/04-native-arm64-builds-vs-avx-translation.md), section 2 | link 13; adds the date and figure to WAD21 (staged); contradicts report 04's "FEX-2611 converts `vzeroupper` zeroing to `dc zva`" |
