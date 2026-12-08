# research/fps, link 13: the translation stack's dead ends and the earlier GTA V ledger (time, measurements, settings, FEX, A/B list, raw leads, inconsistencies)

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue-labels/research-fps-link13-02.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TVD2 | On the 16 GB AYN Thor, free memory fell to 4 GB during GTA V Legacy at 1280x720 and to 3.3 GB at 1920x1080, where one of two sessions was killed by Android about 90 s into the game (tarikbc/gtav-android, `README.md` "What to expect" and `PERFORMANCE.md` on `main`, read 4 Dec 2026) | [other] (AYN Thor) | src | [fps/notes/prior-gtav](../../../../../research/fps/notes/prior-gtav.md), section 2 | link 1; adds the 720p figure to D1.10 (which holds only the 1080p 3.3 GB) |
| TVD1 | On the AYN Thor (Snapdragon 8 Gen 2, GameNative 1.3.0, GTA V Legacy, 1280x720, built-in benchmark, GPU at its top clock, core pin, launchers parked), rendering Social Club's overlay in software (the project's fourth `libcef` patch, launcher v0.2.1) with TSO on gave 55.4 fps in pass 4 (median 18.7 ms) and 48.7 overall, with 65 frames over 50 ms, against 52.5, 40.4 and 401 with the overlay on the GPU, one run each: "the overlay's GPU helper had been competing with the game for the GPU" (tarikbc/gtav-android, `docs/how-it-works/PERFORMANCE.md` and `README.md` on `main`, read 4 Dec 2026) | [other] (AYN Thor) | src | [fps/notes/prior-gtav](../../../../../research/fps/notes/prior-gtav.md), section 2 | link 1; adds to D1.9 and D1.10 (the TSO-on 52.5 run) and to TPD9 (the overlay's 59 % of a core) |
