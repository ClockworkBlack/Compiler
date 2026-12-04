# Logic, conclusions and what they change

Staged for the chain (see [README.md](README.md)). GD lines are in [data.md](data.md). RD, RL, RC and RO lines are the staged run data in [../2026-12-04-fold7-runs/](../2026-12-04-fold7-runs/README.md). Chain IDs (C5.13, O9.1 and so on) are the lines of `chain/` on the chain's branch, as named in the runs folder's [logic-and-conclusions.md](../2026-12-04-fold7-runs/logic-and-conclusions.md). "Report 12 Wx-y" are the evidence lines in [research/12-fold7-heat-fix/evidence/](../../research/12-fold7-heat-fix/evidence/README.md).

## Logic

| ID | From | Logic |
|---|---|---|
| GL1 | GD42, GD9, GD40, GD41, RL1 | Android's thermal status is a late, SKIN-only signal on this phone. Only SKIN sets it; Samsung's HAL kept SEVERE with SKIN 3 °C under the trip; and Samsung lowers the clocks while status still reads 0. Headroom (the 0 s value) follows SKIN directly (GD1). So "cool enough" and "cooled down" should be judged on headroom, not on status |
| GL2 | GD26, GD27, GD28, GD31, RD8 | Samsung's CPU caps on this chip are rows of one public kernel table: all 17 pairs we logged are rows of pa2q's `limit,max_table`, and a Galaxy S25 user's caps are rows too. User space picks a row by writing one number; the kernel applies it. So a cap can be logged as a row number, and the `cpufreq_limit` node may show the active row directly (GD29) |
| GL3 | GD34, RD4, GD8 | On pa2q's KGSL, `thermal_pwrlevel` shows the larger of the kernel cooling level and the PM QoS cap that Samsung's `gpu_max_clock` sets. RD4's 0 was read at idle. If the Fold 7 caps its GPU the same way, `thermal_pwrlevel` will read nonzero while the GPU cap is below 1,200 MHz, even though Android sees no cooling devices. Not yet shown on the Fold 7 (GO9) |
| GL4 | GD7, GD6, GD3, GD5 | The runner's pace-line headroom is the 0 s value, so TL's headroom is the current SKIN mapped by (SKIN − 15) / 30. LayerWatch asks for the 10 s forecast at most every 10 s, right at the 10 s point where the service forgets its samples, so its "forecast" is often the current value. On Android 16 the 10 s forecast may come from Samsung's HAL rather than AOSP's slope |
| GL5 | GD10, GD85, GD9 | Samsung's SKIN is an estimate with memory or hidden inputs: after run E it sat above every sensor Android shows. The cooler took the cell under it to 16 °C and the chip sensor to 29.8 °C, yet SKIN stayed at 31.7 °C. So the battery temperature is a poor gate when the cooler is on, and SKIN lags a cooled chip |
| GL6 | GD45, GD46, GD47, RD32 | In the village view the CPU side is not "waiting for the GPU": the replay thread waits about 41 ms a frame for its encoder thread, which is on a core about 61 ms a frame, about 33 ms of it in some 1,820 render-pass calls, multiplied by the occlusion split (about 800 passes a frame). Query calls cost under 1 ms. Adding GPU ms and TL's "host CPU" ms says nothing about serialization, because TL's host CPU is the replay thread alone |
| GL7 | GL6, GD46, RD32 | A 20 fps cap allows 50 ms a frame. The encoder thread alone is on a core about 61 ms a frame and the GPU is busy about 48.5 ms. So 20 fps in the village needs less encoder work (fewer render passes) as well as less GPU work; cooling cannot supply it (RC3) |
| GL8 | GD59, GD60, GD61, GD67, GD76 | Battery current on this phone is in µA (312.5 µA steps, AOSP sign), from the same-chip kernel's µA path. Power is \|I_µA\| × V_mV × 10⁻⁹ W. The kit's bench reads a denied file and its mA guess would misread small currents. The kit should parse `dumpsys battery` or read the gauge live |
| GL9 | GD66, GD62 | `dumpsys battery` shows a sample cached about every 30 s, so polling it faster repeats numbers. A live current needs `dumpsys battery get -f current_now`, Perfetto `android.power`, or BatteryManager in the app |
| GL10 | GD68, GD69, GD72, GD73, GD64 | Unfolded play with the cooler drew about 8 W from the battery, against 0.3 W at rest. That is a little above same-chip phones in games (5.9–7.2 W on a Galaxy S25 Ultra, GD73) and below their heavy benchmarks (14.1 W on a Galaxy S25, GD72), all measured by other methods and about twice report 12's estimate of what the folded phone can shed (3–4 W, W5-1) |
| GL11 | GD86, RD26, RD17 | The skin cools with a time constant of about 9 minutes. A READY at headroom 0.70 three minutes after stopping is a third of a time constant: the body is still warm, which fits RD17 (READY values that do not hold) |
| GL12 | GD90, GD92, GD95, RD7, RD24 | Swap is emptied by every restart (zram is RAM) and refills after boot. Android 14–16 compacts frozen cached apps into zram by default until free swap is under 20 %, but never the foreground game. So the game's own ~5 GiB in swap comes from kernel reclaim under memory pressure, and the 4.7 GiB after the restart is new swap; which mechanism filled it is open |
| GL13 | GD94, GD93, RL7 | If the `zram0` line is physical memory, compression is about 3.1 : 1, so 9 GiB of swap costs about 2.9 GiB of RAM plus the CPU work of compressing it |
| GL14 | GD115, GD110, GD113 | Noise inside one run depends on the thermal state (0.1–1.2 % cool, 5–8 % throttled). Noise between runs is unmeasured on this phone, and a same-GPU phone reports about 10 %. Pairing two runs a night saves runs only if they share noise (ρ > 0), which is unmeasured |
| GL15 | GD114, RD21, RD31, GL14 | Large effects need few nights: the cooler's 22 → 29 fps (about 30 %) is resolved by 2–3 nights if σ_d is under about 5 %. A 5 % effect needs about 6 nights if σ_d ≤ 3 %. Two nights resolve nothing under about 20 % |
| GL16 | RD31, GD115 | In run E's house view fps sat at 29–30 against a cap of 30, so a real gain cannot show in fps there. GPU ms, host CPU ms or the share of frames that miss the cap measure it; fps only in scenes below the cap |
| GL17 | GD55, GD51, GD53, GD54, GD48 | Profiling without root is already open to us: the test app is debuggable, so RenderDoc, outside layers and simpleperf work, and `developerdriver.enable` adds nothing but a possible driver swap |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|
| GC1 | GL1, GL11, RC1 | Judge start and cool-down on headroom (0 s), never on thermal status. For paired runs use one reachable gate for both arms: thermal 0, headroom ≤ 0.50 at the title screen after it settles, battery ≤ 30 °C, `thermal_pwrlevel` 0; record room temperature and MemAvailable/swap | Proposed (T7's design; RC1's 0.70 stays as "cool enough" for single runs) |
| GC2 | GL2 | Log Samsung's CPU cap as a row of the `cpufreq_limit` table, and read `/sys/devices/system/cpu/cpufreq_limit/info` and `limit_stat` if the phone allows | Holds for the table (17 of 17 rows, same chip); the Fold 7's own table and node access are open (GO1) |
| GC3 | GL6, GL7, RC3 | For the village view the first lever is fewer render passes: A/B `DM_VK_OQ_SPLIT_PASS=0` (or `DM_VK_OQ_SPLIT_EVERY=4`) against 1, reading the pace-cost line (encoder on a core, "passes", "encoder drain"), before any outside profiler | Proposed (GO11) |
| GC4 | GL8, GL9, GL10 | Battery power on this phone is \|I_µA\| × V_mV × 10⁻⁹ W from `dumpsys battery` or a live gauge read. Fix the kit before the next bench run. Unfolded play with the cooler draws about 8 W | Holds (units); 8 W is an estimate from level drops, to be measured (GO2, GO16) |
| GC5 | GL5, RL9 | Do not gate on the battery temperature while the cooler is on. Record the cooler's position, log BAT, SUBBAT, AP and SKIN from the "Current" block, and expect SKIN to lag | Holds for one run |
| GC6 | GL12, GL13, RC5 | Treat each run's swap state as part of its start state: read `dumpsys activity cao` (is compaction on?) and per-process swap after a restart, before deciding on RAM Plus | Proposed (GO3) |
| GC7 | GL14, GL15, GL16 | One run is one unit. Pair one A and one B run a night, alternate the order across nights (AB, BA, BA, AB), analyse a fixed late window with a metric not capped by the frame limit, and report mean(ln B/A) ± t·sd/√n. Plan about 6 nights for a 5 % effect; do not spend a night on A/A runs | Proposed (T7's design) |
| GC8 | GL17 | Do not add `developerdriver.enable` to the build. Use simpleperf, Perfetto and the runner's own pace-cost and GPU-profile lines first | Holds |
| GC9 | GD17, GD24, GL5 | Gemini's SKIN model (LRP weights, heavy AP weighting, SKIN = max(SKINF, SKINB) on the Fold 7) is unproven for this phone until SIOP lines from it are captured | Holds (as a caution); GO10 |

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
