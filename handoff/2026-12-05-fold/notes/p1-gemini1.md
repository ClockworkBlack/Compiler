# p1-gemini1: notes (Gemini's heat research of 4 Dec, as fact-checked)

161 staged lines (GD1–GD116, GL1–GL17, GC1–GC9, GO1–GO19): 130 fold, 18 held, 13 hold; 7 marks (all "refined"), 0 edits.

**Dry run of this list alone:** 105 written, 8 already in the chain, 48 held back, 0 problems.
- link 5: 37
- link 7: 1
- link 9: 4
- link 10: 24
- link 11: 6
- link 18: 3
- link 20: 30

**Why lines are held back.** Every line held back waits on another list's staged line, directly or through my own lines, except the 13 holds below. The other lists' lines are p1-phone's RD/GRL and p1-sources' FKD/FKL.

**Where the lines go:**
- link 5: heat sensing, SKIN and status, Samsung's caps, power, the body and the cooler.
- link 7: the kit's bench power column.
- link 9: five open items (GO5, GO7, GO10, GO13, GO18). Link 5 has no open-items table.
- link 10: platform and profiling access, cpufreq_limit, zram and swap.
- link 11: GPU-side readouts, the village view's GPU and encoder time, Perfetto.
- link 18: the runner's ADPF session, its debuggable builds and its split-pass switches.
- link 20: the headroom API, battery current and power arithmetic, test design and statistics.

**How the lines were checked.** Every folded line was checked at its source, or recomputed from the repository's own evidence:
- the logs, the three thermal dumps, the 4 Dec runs' TSVs;
- the kit at HEAD 3639f3e;
- pa2q's dts;
- the Fold 7's own SM-F966U kernel package;
- the Banana Native clone at f906fa0b.

Each line carries the label of its source. Gemini's wording was corrected where the check found it wrong (section 5).

## 1. What STATE.md (and its topic pages) should now say

### "The phone" and the heat lines

- **The status is a late signal, set by SKIN alone** (GD42, GD9, GD40, GD41, GL1, GC1).
  - On the way down, Samsung's HAL held SEVERE with SKIN at 42.0 °C, 3 °C under the trip.
  - The CPU caps fall while the status still reads 0.
  - Judge a start and a cool-down by headroom (the 0 s value), not by the status alone.
  - Paired-run gate: thermal 0, headroom 0.50 or less at the title screen once it settles, battery 30 °C or less, the same for both arms. This is GC1, which waits on RD17 and RD26 through GL11.
- **Samsung's CPU caps are rows of `cpufreq_limit`** (GD26, GD28, GC2).
  - All 17 pairs logged on 3–4 Dec are rows 1–17 of the 23-row table.
  - The kit should log the row, and read `cpufreq_limit/info` and `limit_stat` if they are readable.
  - Together with GRL3 this replaces "a ceiling for the app" (C5.13), which is p1-phone's call.
- **SKIN is an estimate with memory or hidden inputs** (GD10, GD85, GL5, GC5).
  - At run E's end: BAT 16.1, SUBBAT 25.6, AP 29.8, SKIN 31.7 °C.
  - With the cooler on, never gate on the battery temperature.
  - Record the cooler's position and log BAT, SUBBAT, AP and SKIN from "Current temperatures from HAL".
- **Gemini's SKIN model is unproven here** (LRP weights, SKIN = max(SKINF, SKINB): GC9). It stays unproven until this phone logs SIOP lines. Since One UI 8, SIOP's policy files are encrypted (GD20).
- **Cool-down:** about a 9-minute skin time constant, open and screen off (GD86; refines D5.34). A READY three minutes after a run is a third of that (GL11).

### Power, on link 20, with a kit fix in STATE.fixes.md

- Battery current is in µA, in 312.5 µA steps, with AOSP's sign (GD59–GD61).
- P = |I_µA| × V_mV × 10⁻⁹ W (GD67).
- `dumpsys battery` caches a sample about every 30 s (GD66, GL9).
- The kit's `bench` power column reads a file the phone refuses. `thermal.py` reads currents under 20,000 as mA (GD76, GL8, GC4).
- **New kit fix:** read power from `dumpsys battery`, or a live `current_now`, before the next power run (GO2, GO6).
- Rest draw: 63–117 mA, about 0.3 W (GD69).
- Cooled unfolded play: about 8.5 W (GRL2, GL10). GL10 and GC4 wait on GRL2.

### The body

- No vapour chamber: graphite film and a small pad (GD77, refines D5.8).
- Glass, hinge plate and board position (GD78, GD79, GD81).
- Cooler specs (GD83, refines S5.1).
- Dew points for the cooler (GD88).

### Memory, in "Not read yet" (RAM Plus)

- Each restart empties zram, and swap refills after boot (GD90, GL12).
- Android 14–16 compacts cached apps by default (GD92).
- The 3 Dec meminfo implies about 3.1 : 1 compression (GD94, GL13).
- GC6: take the swap state as part of each run's start state. After a restart read `dumpsys activity cao` and per-process swap before deciding on RAM Plus. GC6 waits on RD7 and RD24 through GL12.

### Profiling, in open item 1 or a new item

- Banana Native F7's test builds are debuggable (GD55), so RenderDoc, outside layers and simpleperf reach it without root (GL17).
- Do not add `developerdriver.enable` (GC8).
- AGI 3.3.3's requirements (GD49, refines D10.34).
- Perfetto's GPU sources (GD50, GO4).

### Ocarina's village view (Each game, the Ocarina row)

- The first lever is fewer render passes: an A/B of `DM_VK_OQ_SPLIT_PASS=0` (Keep cave walls off), or `DM_VK_OQ_SPLIT_EVERY=4` against 1 (GC3, GL7, GD45, GD46).
- This matches the grading's GRL4 and RO1's arm. GL7 and GC3 wait on GRL4.

### Test design (link 20, open item 2)

- One run is one unit. Pair A and B on each night and alternate the order. Use a fixed late window and a metric the cap does not censor (GPU ms, encoder ms, the share of missed frames), not fps at a 30 cap.
- Report mean(ln B/A) ± t·sd/√n (GC7, GL14–GL16, GD111–GD115; refines C7.8).
- Large effects (about 30 %) need 2–3 paired nights at σ_d under 5 %. A 5 % effect needs about 6.

### New open items, for STATE.open-items.md

- link 10: GO1, GO3, GO15.
- link 11: GO4, GO9, GO11, GO12, GO19.
- link 9: GO5, GO7, GO10, GO13, GO18.
- link 20: GO2, GO6, GO8, GO14, GO16, GO17.
- Most are read-only adb reads that fit open item 1's sitting: GO1, GO3, GO4, GO5, GO9, GO15.

## 2. Chain lines marked or edited

All marks are "refined"; there are no edits.

- **D7.12 (GD32):** a Galaxy Tab S8 Ultra's SSRM locks on One UI 8, their re-enable, and the hint sessions [other].
- **D10.34 (GD49):** AGI 3.3.3 needs a USB cable, Android 11 or later and a debuggable app.
- **D7.37 (GD59):** the battery current is µA with AOSP's sign, read on this phone.
- **D5.8 (GD77):** the teardown's detail: graphite film and a small pad, no vapour chamber.
- **S5.1 (GD83):** the Black Shark Magnetic Cooler 6 Pro's size, weight and rated power.
- **D5.34 (GD86):** a skin time constant of about 9 minutes, from run A's cool-down.
- **C7.8 (GC7):** the paired-night design, with alternating order and an uncensored metric.

### Held as already in the chain (8)

- GD2 → D5.18
- GD13 → D10.9
- GD31 → D5.49
- GD57 → D11.13
- GD74 → D5.53
- GD93 → D10.15
- GD96 → D10.56
- GD100 → D10.55

## 3. Holds and helds

### Held as other lists' twins (10)

- **p1-phone:**
  - GD1, GD39 → RD1
  - GD47 → RD21
  - GD68 → GRL2
  - GL6 → GRL4
- **p1-sources:**
  - GD22 → FKD14
  - GD27 → FKD19
  - GD29 → FKD10
  - GD34 → FKD16
  - GL2 → FKL1

The tool turns any of these into a hold if the twin does not fold.

### Hold (13)

- **Out of scope (9).** Other phones' drivers, formats or specs that nothing on this phone rests on:
  - GD15, GD18, GD21, GD23, GD30;
  - GD80 (the Fold 6's vapour chamber);
  - GD82 (Panasonic PGS);
  - GD89 (the PinePhone battery model);
  - GD99 (the Flip 6 leak's RAM Plus).
- **GD16:** superseded by FKD9, the Fold 7's own thermistor nodes.
- **GD87:** assumed layer values only; the arithmetic checks out, but nothing was measured.
- **GD95:** repeats RD7 and RD24. Only MemAvailable 2,732 MiB is new, too little for a line.
- **GD106:** a seller's blog caution resting on one video; too weak.
- GD24, GD104 and GD116 now fold with the label "—" (checked not-found lines), as fold.py accepts it. GC9 still names only GD17 and GL5.

## 4. Cross-list dependencies

### Waiting on p1-phone

| My line | Waits on |
|---|---|
| GL11 | RD17, RD26 |
| GL12 | RD7, RD24 |
| GL15 | RD21, RD31 |
| GL16 | RD31 |
| GL10 | GRL2 |
| GL7 | GRL4 |
| GC3 | GRL4 |
| GL3 | RD4 (also FKD16) |

### Waiting on p1-sources

| My line | Waits on |
|---|---|
| GL3 | FKD16 |
| GC2 | FKL1 |

### Cascades within my list

| Line | Waits on |
|---|---|
| GC1 | GL11 |
| GC4 | GL10 |
| GC6 | GL12 |
| GC7 | GL15, GL16 |
| GO1 | GC2 |
| GO2 | GC4 |
| GO3 | GC6 |
| GO6 | GC4 |
| GO7 | GC1 |
| GO9 | GL3 |
| GO11 | GC3, GL7 |
| GO12 | GC3 |
| GO14 | GL15 |
| GO16 | GL10 |
| GO17 | GO16 |
| GO19 | GC3 |

### Possible duplicates

These were folded, not held, because I could not be sure the other agent folds the twin. Check them when applying the lists:
- GD8 against FKD15 (the HAL's sensor list).
- GD40 against RD8, which counts the same windows. **Mine are recounted: 234 / 266.**
- GD45 and GD46 against SD4 (p1-models) and GRD4.
- GD108 against HD32 (p1-gemini2).
- GO1 against FKO1 and FKO7.
- GO9 against FKO7.
- GO14 against HO5 (p1-gemini2).

GD85's run E count, 64 of the last 78 windows with every cap at its top, was recounted from timeline.tsv, so it no longer names RD32 or RD34.

## 5. Source errors and what the session must decide

### Gemini wrong, folded at the source's version

- **GD9:** status 1 at 38.7 °C is where status 1 clears as the phone cools, not where it starts. Rising, status 1 came at 40 °C.
- **GD40:** the staged count, 252 / 248, recounted as 234 / 266.
- **GD115:** run A's porch window is 01:58–02:14.
- **GD14, GD37:** another person's Fold 7, so [F7-other].
- **GD32:** a Tab S8 Ultra, so [other].
- **GD61, GD66:**
  - "Samsung's source is not public" is wrong: the Fold 7's own SM-F966U package was read (sec_battery.c 7561–7572; the q7q dts, polling_time line 94).
  - The line now cites it.
- **GD76:** the kit's line numbers are updated to HEAD (bench.py 65; thermal.py 111–116).
- **GL1:** RL1 dropped (the grading: do not fold RL1, RL2, RC3 or RC4 as written).
- **GL10, GC4:** re-grounded on GRL2's 8.5 W (8.1–8.9), not the staged figure.

### For the session to decide

1. **D5.15 against GD36.** D5.15 names a 48 °C threshold for Thermal Guardian. No document found by the check names it; GD36 gives only "adjusts thermal threshold level", ±1–2 steps. Mark D5.15 "partly replaced" or reword it after reading its source.
2. **GD69 against RD14.** GD69 has the rest draw at 63–117 mA, read from the charging-events TSV. RD14 says 63–90. Settle at charging-events.tsv when p1-phone's RD14 is applied.
3. **D5.18's "assumed" headroom scale** ((SKIN−15)/30, SEVERE at 45 °C) is now shown by RD1's thresholds (p1-phone). Mark D5.18 "answered by" RD1's chain ID once it is folded. GD2 is held as D5.18.
4. The "—" label: settled, as fold.py now accepts it and the three lines fold.
5. **The order of applying the lists.** Apply p1-phone and p1-sources first, then this list. 48 lines come through once RD4, RD7, RD17, RD21, RD24, RD26, RD31, GRL2, GRL4, FKD16 and FKL1 fold. If any of those is held, re-run this list's dry run: its dependents (section 4) stay out by the tool's rule, with no harm.
6. **C5.13** (a CPU ceiling for the app) is contested by GD40, GD41 and GC2, as by GRL3. Its mark is p1-phone's to make, not mine.
