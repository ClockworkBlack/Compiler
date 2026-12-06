# research/13-measurement-gaps, link 11: who may read the GPU clock files, and what Perfetto can record without root

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue-labels/research-13-measurement-gaps-link11-01.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| JCD15 | Perfetto's battery-counter source (`android.power`, `battery_poll_ms`; `docs/data-sources/battery-counters.md`, main) says "The presence and the resolution of these counters depends on the device manufacturer", and its power-rail counters are documented as available on "most Google Pixel smartphones". | [doc] | src | [research/13-measurement-gaps/notes/gap-gpu-clock-readers](../../../../../research/13-measurement-gaps/notes/gap-gpu-clock-readers.md), "Claims" | link 10; beside D7.37 and staged HD64 (no rails expected on a Samsung phone) |
