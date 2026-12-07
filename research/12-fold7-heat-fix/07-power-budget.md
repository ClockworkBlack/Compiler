# The power budget: what the Fold 7 can shed and what the game needs

> *Corrected 3 Dec 2026:* 1 statement below was overturned by later work; it is marked where it stands.

Heat is power that does not leave the phone fast enough. This file puts numbers on both sides so the plan aims at something the phone can hold for 30 minutes.

Most totals here are **estimates**, right to within about a factor of 1.5. Section 6 lists the readings that replace them with measurements.

## 1. What the phone can shed

| Evidence | Value | Kind |
|---|---|---|
| A 20-minute 3DMark Solar Bay stress test drained 7 % of the Fold 7's 17.1 Wh battery while it held 7,883 of 8,008 points, against 13 % on a Galaxy S25 Ultra for about 1.4 times the score (Digital Trends, July 2025) | about 3.6 W for the Fold 7 (3.3 to 3.8), 7.6 W for the S25 Ultra | arithmetic from one battery-gauge reading: an average draw, not a measured limit |
| Surface of the folded phone (0.027 m²) times free-air cooling (about 10 W per m² per degree) times the 13-degree average surface rise Notebookcheck measured in a 22 °C room | about 3.6 W | physics check |
| Published work on phones: "a typical sustainable thermal envelope for a smartphone is approximately 3.5 W" (University of Southampton, 2020); 2.2 to 3.8 W at a 45 °C skin limit (Electronics Cooling, 2023) | 3.5 W | literature |

**Working figure: 3 to 4 W for the whole phone, best estimate 3.5 W**, in a 22 °C room with air reaching both faces. It is inferred from the three lines above, not measured as a limit, and the reviews do not say whether the phone was folded or open during their tests.

What moves it:

- **Room temperature.** Each degree above 22 °C removes about 0.2 W. A 28 °C room leaves 2 to 2.7 W. One reviewer measured 52 % stress-test stability in a normal room and 22 % in a warmer one.
- **Unfolding.** It probably does not double the budget. A thermal camera shows the heat staying mostly in the camera-side half over ten minutes, so the model gives 3 to 4 W unfolded against 3.3 W folded, with an error of a third or more; nobody has measured either. Unfolding helps in two other ways: the hot half's inner face is open to air instead of pressed against the other half, and the phone should cool down between runs about twice as fast.
- **Moving air.** A fan across the surfaces gives roughly three times the still-air figure in theory. Not measured on this phone.
- **A Peltier cooler on the hot spot.** Not measured on any Fold. On phones built for them it lifted stress-test stability from 63–79 % to 91–98 %. *Corrected 3 Dec 2026 ([FPS 02](../fps/02-fold-7-heat-power-and-samsung-limits.md), section 5; [06-cooling-and-charging.md](06-cooling-and-charging.md), section 5; chain D5.51, L5.27):* those are the ROG phones' figures, and they include X Mode+, a performance mode the cooler turns on (a bare ROG Phone 9 Pro in X Mode scored 99.2 % [8E]), so they are not a cooler's gain. The clean gains on the lowest Wild Life Extreme loop are ×1.43 with a clip-on Peltier cooler on a Galaxy S24 FE and ×1.13 and ×1.03 on two iPhones [other]; a RedMagic 10S Pro's built-in fan changed about nothing (×1.0) [8E]. One run each, none on a foldable, so a cooler's gain on this phone is unknown.

## 2. What the chip can produce

| Load | Whole-phone power | Source |
|---|---|---|
| Flat out (Galaxy S25 Ultra, same chip) | 13.8 W average, 16.7 W peak; 15.9 W in a GPU benchmark | Notebookcheck measurements |
| Six performance cores loaded at 2.0 GHz | 3.7 W | one tuner's table; device and method not stated |
| The same at 2.4 GHz | 4.8 W | same |
| The same at 3.3 GHz | over 10 W | same |
| The two prime cores at 2.4 GHz / 4.1 GHz | 3.5 W / 10 W | same |

Flat out, the chip puts four to five times more heat into the phone than the body sheds. Sustained play has to sit near a quarter of full power. That is true of every phone with this chip; the Fold 7's thin body with no vapor chamber makes the margin smallest.

By that table a prime core costs roughly 1.75 to 2 times a performance core at the same clock. At the top of each table (performance cores above about 2.7 GHz, prime cores above about 3.3 GHz) the last 20 to 25 % of clock costs 75 to 80 % more power.

## 3. What the game needs

The GPU work in a frame can be counted in clock cycles: GPU busy time multiplied by the clock.

| Scene | GPU work a frame | Source |
|---|---|---|
| Outside Kokiri Forest, same chip in a fan-cooled handheld (AYN Odin 3) | about 29 million cycles (28 ms at 1,050 MHz) | the runner's notes; settings not stated |
| The heavy scene in the 1 December log, throttled | about 46 million cycles (209 ms at 222 MHz), about 660 to 690 render passes for 2,410 draws (660 to 900 over the whole scene) | the log |
| Menus, movie, title | under 1.3 million cycles (0.4 to 7.9 ms at 160 MHz) | the log |

Thirty frames a second of 29 million cycles is about 880 million cycles a second: the 900 to 1,050 MHz steps nearly full, all the time. The gap between 29 and 46 million is the first thing to measure on a cool Fold 7, because the two lowest clock steps also run the memory bus at its lowest step and may make throttled frames cost more than cool ones.

## 4. The estimate

Fixed part (screen at moderate brightness, radios, audio, memory): about 0.9 W.

| Case | GPU and memory | CPU | Total | Against 3.5 W |
|---|---|---|---|---|
| A. Menus, title and movie at 30 fps, clocks free | under 0.2 W | 0.5–1.0 W | 1.6–2.1 W | Fits. The phone cools while it runs |
| B. Outdoor gameplay at 30 fps as rendered today (GPU near 1,050 MHz, two threads near 3 GHz) | 6–8 W | 2.6–3.6 W | about 10 W or more | About three times over. A cool phone reaches throttling in 5 to 8 minutes |
| C. Outdoor gameplay capped at 20 fps, clocks free (GPU 660–734 MHz, threads near 2 GHz) | 1.4–2.7 W | 1.3–2.0 W | 3.6–5.6 W | Borderline to 1.6 times over in still air. The one public two-point power curve for this GPU puts it at the low end |
| D. As C with 40 % less GPU work a frame (GPU 443–525 MHz) | 0.8–1.4 W | 1.3–2.0 W | 3.0–4.3 W | At the budget |

Light 3D rooms have no row: nobody has an estimate for them. They cost more than case A (Link's house took 18.8 to 25.5 ms of GPU time a frame on an Adreno 840 phone, and warmed that phone from 51 to 62–64 °C under a 30 fps cap). A cap below 20 is not a way out: 20 is the lowest cap this game offers.

What the table says:

- **30 fps in menus and the title** is well inside the budget, once the phone starts cool and nothing pins the clocks. **30 fps in light 3D rooms for 30 minutes** is likely and unproven: there is no estimate, and the morning session of 1 December held 29.7 fps in light scenes from a warm start before it reached thermal status 3.
- **20 fps outdoors for 30 minutes** is borderline to over the still-air budget as the scene is rendered today. Expect to need one of: moving air or a cooler, or about 40 % less GPU work a frame, or both in part. On an Adreno 840 phone Draw distance 100 cut GPU time by 41 % in Hyrule Field; Medium (150) cut the draws by nearly half but the frame time by only about 18 %, so Medium needs fewer render passes or a shorter distance beside it. Battery watts on a cool phone decide which.
- **30 fps outdoors** does not fit the still-air budget as the scene is rendered today (an estimate, not a measurement). The nearest measurement is a Galaxy S25 Edge, a slab with a vapor chamber, which held 30.0 fps for 15 minutes in Kokiri Forest only at 854x480 on another runner's build; expect the Fold 7 to need active cooling as well as reduced settings. The CPU side is bounded too: Samsung appears to hold this app near 2.0 GHz even when cool ([05-samsung-settings.md](05-samsung-settings.md)), the clock at which the same game ran 20 to 24 fps outdoors on a handheld with this chip.
- Holding the GPU at its top clock (the runner's default up to v0.3.54) makes all its work run at the highest voltage with the memory bus at its top step. The extra energy for the same work is not measured anywhere; the estimate is two to four times. Between frames the GPU can power down after 300 microseconds idle whatever the clock. Where the floor costs most is not measured: upstream saw the clock difference in a light scene at a 30 fps cap (832 against 342 to 443 MHz), and in GPU-bound outdoor scenes the governor runs a high clock anyway.

Other phones warm within minutes in this game, but the reports are not like for like. The runner maintainers' phone (not named in the source; most likely an Adreno 840 Honor, whose status 3 begins near 44 °C with the GPU still at full clock) "reached thermal status 3 within 5 minutes in every run, even after cooling to 40 degrees C first" in Hyrule Field. One Galaxy Z Fold 8 owner's first run on this runner read status 2 at the end of 8 minutes, in a run that was still compiling pipelines. A Fold 8 on a sibling runner read status 2 within two minutes of a forest route ([06-cooling-and-charging.md](06-cooling-and-charging.md)). Whether a cool start is enough outdoors on the Fold 7 is what runs A and C of the proof plan measure.

## 5. How fast the phone heats and cools

A simple model: 215 g of phone holds about 180 joules per degree, and sheds 0.27 W per degree when folded.

| Situation | Model | Seen |
|---|---|---|
| Cooling while the throttled game ran (1 December) | 1.0 °C a minute | about 1.4 °C a minute from 17 s to 123 s (unevenly: it rose during the scene load), then flat for the last 26 seconds |
| Cool-down at rest, folded, still air | half the excess gone in 8 minutes, nine tenths in 26 | not measured |
| Cool-down at rest, unfolded | half in 4 minutes, nine tenths in 15 | not measured |
| Heat-up from cool at 10 W, folded | throttling in about 7 minutes | not measured on this phone |
| One minute of four compile threads at full clocks on a cool phone (6–10 W by the tuner's table) | 2 to 3 °C of the whole phone, a sixth of a cool phone's margin | not measured; on 1 December the clocks were already capped, so the compiles cost far less there |

Published measurements on other phones agree on the scale: surfaces reach their steady temperature within 20 minutes, and a CPU-heavy background job beside a GPU load is what tips a game into throttling.

## 6. Readings that replace the estimate

All without root:

1. **Whole-phone watts.** Battery current times voltage with the phone unplugged, sampled by `f7 bench` (every 5 s by default; `--sample-s 1` for once a second). Run bench once per scene, so each scene gets its own average. Targets: light scenes at or under 2.5 W; outdoors at or under 3.5 W.
2. **GPU cycles a frame** on a cool phone in the first outdoor scene: GPU busy (ms) times the first `GPU MHz` number on the pace line. About 29 million means cooling plus a 20 cap can work; near 46 million means the pass count has to come down first. The log does not tie the passes to mesh draws done through compute: over the 300 frames up to frame 1,800 its 2,311 render passes split for one are about 2.3 % of about 99,900 passes, and its 13,871 mesh draws (in 6,143 batches) about 3.8 % of about 363,300 draws [inferred; corrected 7 Dec 2026, chain D18.194], so it does not show that batching as the place a pass cut would come from; that code is upstream's.
3. **The clock the governor picks** with the floor off: expect 607 to 734 MHz at a 20 cap outdoors and the lowest steps in menus.
4. **Headroom over 30 minutes.** Level below about 0.9 with thermal status 0 or 1 is a pass.
5. **Cool-down time** from the end of a session to headroom 0.70, folded against unfolded: `f7 heat wait` records the curve.
