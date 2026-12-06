# research/upstream-dxvk, link 14 (part 6): Windows, debugging and capture, DXVK's own performance costs, its forks and Android packaging, the Fold 7 summary, and the track's ledger

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/research-upstream-dxvk-link14-06.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| ZFD8 | DXVK's lineage in its tags: first commit 10 Oct 2017 (00e63d71); 1.0 on 25 Feb 2019; 1.10.3 on 2 Aug 2022, the last 1.x release and the last for Vulkan 1.1 drivers; 2.0 on 10 Nov 2022 (Vulkan 1.3, pipeline libraries, dxvk-native). | [doc] | src | [upstream-dxvk/19](../../../../../research/upstream-dxvk/19-forks-and-ecosystem.md), section 1 | link 14; adds the 1.x end to D14.21 |
| ZFD9 | DXVK-Sarek (pythonlover02) continues DXVK 1.10.x for Vulkan 1.1/1.2 GPUs with backports, marks many extensions optional (a missing one shows as a glitch; `DXVK_HUD=devinfo` then shows `[DEGRADED]`; `DXVK_SAREK_STRICT=1` restores strict checks); releases 1.11.0 (19 Jul 2025, transform feedback optional for older Adreno 6xx drivers), 1.13.0 (24 Aug 2026, frame pacing, a low-latency mode), 1.14.0 (8 Oct 2026, memory rework without defragmentation), 1.14.1 (12 Oct 2026, a Direct3D 10 crash fix by The412Banner). | [doc] | report | [upstream-dxvk/19](../../../../../research/upstream-dxvk/19-forks-and-ecosystem.md), section 4 | link 14; D14.43's Mali run used Sarek 1.14.0, whose memory rework has no defragmentation |
| ZFD14 | DXVK's history to 736e80b: 8,522 commits (8,480 without merges), 232 authors; timeline semaphores by 27539fc8 (18 Oct 2024), first in v2.5; `d3d10.dll` and `d3d10_1.dll` removed by c72c6ec6 (29 Aug 2022), first in v2.0. | [doc] | src | [upstream-dxvk/claims-ledger](../../../../../research/upstream-dxvk/claims-ledger.md), "History and project" | link 14; confirms D14.23 and D14.39 at their commits |
