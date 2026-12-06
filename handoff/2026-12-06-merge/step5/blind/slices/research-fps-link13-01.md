# research/fps, link 13: GTA V's stack notes (memory, Enhanced, GameNative's state, measurements, translation stack)

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue-labels/research-fps-link13-01.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| TUD13 | GameNative v1.4.1's Extreme preset is Performance plus `FEX_SMALLTSCSCALE=1` and `FEX_VOLATILEMETADATA=1`, and Denuvo is Extreme plus `FEX_SMCCHECKS=full` and `FEX_HIDEHYPERVISORBIT=1` (`FEXCorePresetManager.java` lines 55–78, tag v1.4.1); in FEX at the pin `efe2bb7` `SmallTSCScale` and `VolatileMetadata` already default to true and `HideHypervisorBit` to false (`FEXCore/Source/Interface/Config/Config.json.in`). | [doc] | src | [fps/notes/gtav-gamenative-state](../../../../../research/fps/notes/gtav-gamenative-state.md), "FEXCore presets (FEXCorePresetManager.java, master)" | link 13; adds to D17.21 ("Extreme and Denuvo build on Performance") and D8.17 (Denuvo's SMC checks) |
| TUD29 | ntsync-android's `NTSYNC_SPIN_TAIL_US` (default 0, capped at 2000) spins the last microseconds before a wait's deadline instead of parking; on an idle Snapdragon 8 Elite (Android 15, 1 ms frame budget) it cut the overshoot from p50 106 us to 1.1 us and p99 132 us to 1.4 us; the README calls it a quiet-device optimisation that burns its tail in CPU each frame (GameNative/ntsync-android, branch master, `README.md`, raw file read 4 Dec 2026). | [8E] (an unnamed Snapdragon 8 Elite device, idle) | src | [fps/notes/gtav-translation-stack](../../../../../research/fps/notes/gtav-translation-stack.md), "ntsync-android wait-deadline overshoot (not a 30 fps lever; shown so nobody re-tests it for that purpose)" | link 13; beside D4.14 (the spin option): 106 us is 0.3 % of a 33.3 ms frame, so no 30 fps lever |
