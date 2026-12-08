# research/12-fold7-heat-fix, link 18: the one-off warm-up and what the re-check found

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue-labels/research-12-fold7-heat-fix-link18.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TKD7 | Why the share is half, per the comment above `vkpg_spec_ok` in v0.3.54's `vka_psogate.h` (lines 42–46, same mirror and tag): driver compilers leave memory maps behind that do not come back. On Qualcomm's driver, in Banana Native issue 338 (Ocarina of Time on an Adreno 830 phone), the prewarm of compute shaders took the process from 12,000 to 49,000 maps outside the guest block while the count never fell (13,000 blocks of about 73 KB); on Turnip one long compile adds up to about 28,000 maps, 43 % of the limit (device not named), "which is why the cap is half: a compile that starts under it has room to finish". | [doc]; [8E] (issue 338's phone: a 12 GB Galaxy S25 per D3.11, the comment says only Adreno 830) | src | [research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile](../../../../../research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md), "Found by the re-check" | link 18, also link 10; the reason behind D5.29's pause; beside D7.23 (the map crash) and staged YRD6 |
