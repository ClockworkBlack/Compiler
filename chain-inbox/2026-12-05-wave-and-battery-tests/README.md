# Staged: the probe's wave check and the battery on the pace line (5 Dec 2026)

Two tests built on 5 Dec, neither run on the phone yet. The lines are desk facts about our own code; the open items say what each run decides. Prefix `BW` (renamed from `WB` at the merge, 5 Dec: the 4 Dec queue uses `WB`).

Checked: the probe's C code builds with MinGW-w64 gcc 13 and `-Werror` (with and without the shader header); its CPU checker was run on a Linux host against simulated GPU results (right at 32, 64 and 128 lanes; it caught a lost upper ballot word, a wrong sum in the branch and a thread that did not run). The shader is compiled only in the workflow (DXC was not run in the session), so the first workflow run is the shader's first compile. Patch 0016 applies after 0015 (`git am --3way`); its formatter was compiled and run on the host, and the Android build is the workflow's.

## Data

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| BWD1 | Probe version 2 runs `WaveActiveSum`, `WavePrefixSum`, `WaveActiveBallot` (four words, lanes 0–127) and `WaveReadLaneAt` with the whole wave and in a branch two lanes in three take; 64 groups of 256 threads, three dispatches an arm, 49,152 thread records; arms: shader model 6.0 with no wave size (the driver's choice), `WaveSize(64)` and `WaveSize(128)` on 6.6. Every value is recomputed on the CPU; waves not packed as lanes 0..n-1 are counted apart | [doc] | [The probe's README](../../kit/wine/tools/d3d12probe/README.md), "The wave check"; `wavecheck.hlsl`, `f7d3d12probe.c` | Link 12 (O12.1, O12.3), link 15 (S15.5, L15.13): the first test of wave results on this phone that needs no game |
| BWD2 | Banana Native F7 patch 0016 (always on, logging only) ends every five-second pace line with `battery N % <status>, <plug>, current_now <raw>, <mV> mV, <°C> C`, from the launcher every 2 s while the game is on screen, overlay or not; `(N s old)` when stale | [doc] | `banana/patches/0016-…`; [banana/README.md](../../banana/README.md), the 0016 row | Links 5 and 11 (D11.10, D11.49, L5.26), 18 |
| BWD3 | `f7 heat log` (`heatlog.cap_causes`) sorts each fall of the GPU cap between two lines with fresh battery readings: heat (headroom up 0.02 or more, or the status up), current (headroom flat or falling, current magnitude above the session's 75th percentile or the battery at 15 % or less), both, charger (status or plug changed) or unclear; it guesses `current_now`'s unit by size, 20,000 and over µA, as `thermal.power_watts()` does | [doc] | `kit/f7kit/heatlog.py`; `kit/tests/test_battery_cap_log.py` | Link 5; link 7 (D7.37: the guess is not the unit check, which day-one read 8 still makes) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| BWL1 | The question of 128-wide waves moves ahead of Enhanced's first start: the driver probes already planned (V30, V30 with the switch, System) now say whether wave results are right on each. A fail on V30 that is gone with the switch and on System makes S15.5 a must for Enhanced; a pass shows only that these four operations are right, not every shader a game has, so O12.3 stays | D15.16, D15.17, S15.5, BWD1 | Link 12 (O12.3, C12.5), link 15 |
| BWL2 | The pace line's GPU cap shows every limit at once (D11.10). With the battery beside it, a cut can be read against the current as well as the heat: cuts that come with a high current and a still headroom point at the battery current limits that the S25 trees tie to the GPU's cooling device (D11.49); cuts that come with a rising headroom fit L5.26's heat-manager reading. The current rises with the clock, so only what changes across each cut is read, not a correlation over the session | D11.10, D11.49, L5.26, BWD2, BWD3 | Link 5, link 11 |

## Open items

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| BWO1 | Whether wave operations are right on V30 at its own wave width, at 64 and at 128, and on System | The probe (version 2, the workflow's artifact) in the driver runs of `kit/wine/ENHANCED.md` step 2, item 5: V30, V30 with `FD_DEV_FEATURES=supports_double_threadsize=0`, System; read the Wave check lines | the phone; heat does not void it | V30's own width unknown (it offers lanes 64–128); at 128, at least the branch cases may fail, as Banners' failing tests were subgroup and reconvergence tests [inferred, low confidence: the four operations here are simpler than conformance tests]; right at 64 and on System | S15.5 (keep the switch for Enhanced or not), BWL1 |
| BWO2 | Whether the GPU cap's cuts on this phone follow the heat or the battery current | One logged, cool, unplugged session on the first F7 build with patch 0016, then `f7 heat log` | the build from the workflow; a cool start (run A can be it: 0016 changes no rendering) | Mostly heat-like cuts, as the CPU caps follow the temperature (L5.26) [inferred]; current-like cuts, if any, at load spikes on a low or cold battery | L5.26 for the GPU, D11.49's relevance on the Fold 7 |
