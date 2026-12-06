# research/fps, link 18: frame generation's verdicts, memory kills, pacing contradictions, Banana Native's same-chip table and the earlier Ocarina ledger

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue-labels/research-fps-link18-01.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TWD3 | The same PR's two passing runs with the full switch set: 1.5–1.7 GiB of images made and 0.6–1.3 GiB given back in the 10 s of the arrival, 0.7 GiB of images 10 s later, against 1.2–1.4 GiB in the killed runs | [other] (AYN Odin 2) | report | [fps/notes/cross-memory-stability](../../../../../research/fps/notes/cross-memory-stability.md), "A. Ocarina on a 12 GB phone, low-memory kills (Banana Native PR #700, 27 Nov 2026)" | link 18; adds to D7.11 and YFD6 (what the switches change: the cache gives back as much as is made) |
| TWD5 | Banana Native PR #629's readings at every third report (Keep cave walls) were taken with the AYN Odin 3 Portal (Adreno 830, 16 GB, Android 15, Qualcomm `0x80320048`) at thermal status 3: Deku Tree B1 30 fps (GPU 26.1–26.2 ms), the Kokiri path 30 fps (25.9–26.2 ms), the forest exit 30 fps (23.9–24.1 ms); in the same state Hyrule Field ran 11.9 fps at every report and 17.2 at every fourth (the PR quoted in the fact-check note, banana-state-14 and new finding 7) | [8E] (AYN Odin 3 Portal) | repo | [fps/notes/ocarina-banana-state](../../../../../research/fps/notes/ocarina-banana-state.md), "A. Banana Native, Ocarina, same SoC (Adreno 830), Qualcomm system driver" | link 6; adds the thermal state to D6.8 (which says the clock is not stated) and D6.5 |
| TWD13 | Ocarina's submission time in Kokiri was 5–8 ms a frame on a Mac, against 25–55 ms of GPU time on phones, so report 07 ranks thread affinity low and pins the replay thread only if submission passes 10 ms | [other] (a Mac) | report | [fps/notes/prior-ocarina](../../../../../research/fps/notes/prior-ocarina.md), section 2 | link 18; no phone submission figure exists (the owner's logs give CPU time per frame, D5.36) |
