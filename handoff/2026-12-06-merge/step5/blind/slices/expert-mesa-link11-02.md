# expert/mesa, link 11: device loss, Mesa's 2026 releases for the A830, the KGSL back end and the Android allow list

> A frozen copy of the rows below, taken on 6 Dec 2026 so that folds running at the same time do not move them. The slice's meta block and notes are in `chain-inbox/2026-12-04-queue/expert-mesa-link11-02.md`.

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| WJD1 | Mesa's A8xx device table was still changing at the pin (`d6cc2dc2e4`, 3 Jan 2026): the A829 entry carries `shading_rate_matches_vk = True,  # TODO confirm this` (`src/freedreno/common/freedreno_devices.py`), and quirks keep moving into the `quirks` struct, the latest `15d4459ec6d` (landed 2 Dec 2026). | [doc] | src | [expert/mesa/10](../../../../../expert/mesa/10-adreno-hardware-generations.md), "In flux at the pin" | link 12; with D12.67: the A830's entry may change again before Mesa 27.0 |
| WJD5 | Turnip's stale-register stomper (`TU_DEBUG_STALE_REGS_RANGE`, `TU_DEBUG_STALE_REGS_FLAGS`, `tu_device.cc`) overwrites registers to expose state the driver forgot to emit; Mesa's A750 CI run of it is commented out, "Disabled due to constant gpu hangs" (`src/freedreno/ci/deqp-freedreno-a750-vk.toml`). | [doc] | src | [expert/mesa/11](../../../../../expert/mesa/11-debugging-and-testing.md), section 10 | link 12; a developer switch, not for a game session |
