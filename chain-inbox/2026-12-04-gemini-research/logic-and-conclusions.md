# Logic, conclusions and what they change

Staged for the chain (see [README.md](README.md)). GD lines are in [data.md](data.md). RD, RL, RC and RO lines are the staged run data in [../2026-12-04-fold7-runs/](../2026-12-04-fold7-runs/README.md). Chain IDs (C5.13, O9.1 and so on) are the lines of `chain/` on the chain's branch, as named in the runs folder's [logic-and-conclusions.md](../2026-12-04-fold7-runs/logic-and-conclusions.md). "Report 12 Wx-y" are the evidence lines in [research/12-fold7-heat-fix/evidence/](../../research/12-fold7-heat-fix/evidence/README.md).

## Logic

| ID | From | Logic |
|---|---|---|

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## What this changes

### Chain lines

| Chain line | Change | From |
|---|---|---|
| O9.1 | Add to the answer: headroom is exactly AOSP's (SKIN − 15) / 30 (the phone's own list); only SKIN sets status; Samsung's HAL held SEVERE at 42.0 °C, 3 °C under the trip; the 38.0 °C value sits in the NONE slot | GD1, GD9, GD39, GD42 |
| D5.38 | Add: Samsung tunes the table per model (Galaxy S24 SKIN 36/38/40/42/45 °C against the Fold 7's 38/40/42/45/47/60/90) | GD38 |
| C5.13 | **Refine** (on top of the runs folder's rewording): the 1,996 / 1,958 MHz pair is row 12 of Samsung's public SM8750 `cpufreq_limit` table; all caps we logged are rows of it, picked by user space while status is often 0. Cuts at status 0 were seen from headroom 0.64, most at 0.74–0.78 | GD26, GD27, GD40, GL2 |
| C11.5 | **Add**: on Samsung's SM8750 GPU driver `thermal_pwrlevel` includes Samsung's own GPU cap (PM QoS), so it is the readout to log during play, not only a kernel thermal level; `gpuclk` stays denied | GD34, GL3 |
| L11.3 | **Confirmed** for the GPU (48.5 ms at 1,200 MHz). **Add**: the CPU side is the encoder thread's render-pass calls (about 33 ms in some 1,820 calls a frame), not CPU–GPU serialization | GD45, GD46, GL6 |
| C5.4 | Add: at cap 30 in light rooms, fps is censored at the cap; measure gains in GPU ms and host CPU ms | GL16 |
| C5.12 | **Confirm the correction**: a restart does empty swap (zram is RAM); the 4.7 GiB read after the restart had refilled after boot. What refilled it is open | GD90, GL12 |
| O9.11 | Add: swap is zram (likely, not proven), about 3.1 : 1 compressed; AOSP's compaction of frozen apps is on by default in Android 14–16; `dumpsys activity cao` shows the phone's setting | GD92, GD93, GD94 |
| O9.8 (run E) | Add: about 8 W average battery draw during the run (estimate from the level drop) | GD68 |
| S5.1 | Add: the cooler's 40 × 40 mm chip and "35 W cooling power" (undefined); it cooled the chip area (AP 29.8 °C) as well as the cell; the battery is not a gate while it is on; dew-point table for the hygrometer rule | GD83, GD85, GD88, GL5 |
| Report 12 W3-2 | Now 17 of 17 cap pairs are table rows (was 6 of 6) | GD27 |
| Report 12 W3-3 | Supported: status clears late on this phone (SEVERE held at 42.0 °C) | GD9 |
| Report 12 W6-11 | The caveat "Samsung kernels may report mA" does not apply to the Fold 7: µA | GD59, GD61 |
| Report 12 W5-1 | Compare: measured play draw (unfolded, cooler) about 8 W, about twice the 3–4 W the folded phone was estimated to shed | GD68, GL10 |

### Staged run data (../2026-12-04-fold7-runs)

| Line | Change | From |
|---|---|---|
| RD1 | **Confirmed** and strengthened: the headroom list is exactly (T − 15) / 30; 38.0 °C is the NONE slot, which sets no status by AOSP's rules | GD1, GD39 |
| RD3 | **Refine**: status 1 was read at a live 38.7 °C. Whether status 1 starts at 38 °C or is held after a trip at 40 °C is open | GD9; GO7 |
| RD6 | **Confirmed**: µA, with 312.5 µA steps, covering both cells | GD59, GD60, GD64 |
| RD8, RL2 | **Refine**: every cap pair is a row of Samsung's table; at status 0 cuts appear from headroom 0.64 (most at 0.74–0.78) and the top pair appears up to 0.77, so caps follow more than headroom | GD26, GD27, GD40 |
| RD14 | **Refine**: rest draw 63–117 mA (the first reading after unplug was 117 mA) | GD69 |
| RD25, RL3 | **Correct**: the 45 °C is the dump's cached value; live SKIN was 42.0 °C. The cool-down was 42 → 36 °C in 3 min (from about 44.7 °C at the last pace line) | GD11 |
| RD32 | **Refine**: "host CPU 42–44 ms" is the replay thread only; the encoder thread was on a core 50–64 ms a frame | GD46, GD47 |
| RL5, RC3 | **Refine**: "limited by work" stands; the work is the encoder's render-pass calls as well as 48.5 ms of GPU | GL6, GL7 |
| RD34, RL9 | **Add**: SKIN 31.7 °C sat above every sensor; the cooler cooled the chip area too (AP 29.8 °C) | GD10, GD85 |
| RD36, RD43 | **Add**: the 27 % in 34 min is about 8 W (estimate; voltage assumed 3.85 V); battery watts during play are still not measured | GD68 |
| RL7, RC5 | **Refine**: the game's swap comes from kernel reclaim; compaction of frozen background apps is a second, default-on source | GL12 |
| RC1 | **Refine**: keep 0.70 for single runs; paired runs gate both arms at headroom ≤ 0.50 | GC1 |
| RO1 | **Add** to run C: an arm with `DM_VK_OQ_SPLIT_PASS=0` and the pace-cost line; expect the encoder's "passes" ms to fall | GC3, GO11 |
| RO2 | **Refine**: use the paired-night design (alternate order, fixed late window, ms metrics); the cooler's ~30 % effect needs 2–3 nights | GC7, GL15 |
| RO3 | **Add**: `dumpsys battery` refreshes about every 30 s; keep the 15 min loop | GD66 |
| RO6 | **Add**: RAM Plus off keeps a zram floor (3 GB on a Galaxy S25 Ultra); log memory kills; read `dumpsys activity cao` first | GD100, GO3, GO15 |
| RO7 | **Add** the kit fixes below | GD76 |
| RO8 | **Add** the dew-point table for the humidity rule | GD88 |

### The kit (and the runner it reads)

| Where | Change | From |
|---|---|---|
| [kit/f7kit/bench.py](../../kit/f7kit/bench.py) line 56 (`SAMPLE_SCRIPT`) | Reads `/sys/class/power_supply/battery/current_now`, denied on the Fold 7, so `power_w` is always empty. Parse `current now:` (µA) and `voltage:` (mV) from the `dumpsys battery` text the same script already collects (line 53), or use `dumpsys battery get -f current_now` | GD76, RD6 |
| [kit/f7kit/thermal.py](../../kit/f7kit/thermal.py) lines 111–118 (`power_watts`) | Remove the "below 20,000 = mA" guess for SM-F966U1 (or key it on the device): on this µA phone it reads currents under 20 mA as up to 20 A | GD76, GD59 |
| kit `heat check` / `bench` | Also read `/sys/class/kgsl/kgsl-3d0/thermal_pwrlevel` and `max_clock_mhz`, and the `cpufreq_limit` `info` / `limit_stat` nodes, recording "denied" where the phone refuses; log the CPU cap as a table row | GL2, GL3 |
| kit `heat check` | Its headroom is computed from SKIN by the same formula as Android's, so it is not an independent check of the phone's headroom; it is a correct one | GD1, T1 S-T1-12 |
| runner `LayerWatch.java` lines 154–161 | Polls the 10 s forecast at most every 10 s, at the edge of the service's 10 s memory; poll every 1–2 s or use the 0 s value | GL4 |
