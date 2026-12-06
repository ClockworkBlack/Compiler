# Galaxy Z Fold 7 sustained performance: the thermal envelope in numbers

Researcher notes, device track. Written 2 December 2026. Every figure below comes from a page opened in this session (URL and date given) or is marked as my own inference with the working shown.

## Summary

1. The Fold 7 has **no vapour chamber**. Samsung said on the record that it "changed the vapour chamber to high-density graphene sheet"; a teardown found no chamber under the board and an air gap between the frame and the graphite pad over the chip. The earlier reports never recorded this, and the task brief assumed a chamber.
2. Eight published 3DMark Wild Life / Wild Life Extreme stress runs on a Fold 7 give a lowest loop of **45.4% to 66.9%** of the best loop (median 52%). One reviewer saw **22%** "when the ambient temperatures were higher".
3. The fall is fast. Notebookcheck's 20-loop Wild Life run went from 129.7 fps to a 66.8 fps floor with a mean of 77.4 fps, which fits a decay time constant of about 3 loops: most of the loss is in by loop 6 and the floor by about loop 10 (inferred). GSMArena: throttling starts "shortly after the stress tests have started". A thermal camera showed the unfolded phone passing 40 °C on the surface about 80 seconds into a ray-tracing stress test.
4. The Fold 7 throttles at a low temperature: 39.2 °C peak / 37.2 °C average internal reading in Wild Life Extreme (Android Authority), 42.1 to 42.5 °C hottest surface spot at 22 °C room (Notebookcheck). Other Snapdragon 8 Elite phones are allowed 46 to 56 °C. So the floor is set by how much heat the chassis can shed at about 18 K above room temperature. Room temperature and airflow are first-order levers (inferred).
5. Against the Galaxy S25 Ultra (same chip, vapour chamber) in the same lab, the Fold 7's floor is only 12% lower in Wild Life (66.8 vs 76.0 fps) and equal in Steel Nomad Light (10.3 vs 10.0 fps). The missing chamber costs time-to-floor, not much floor.
6. Heat stays in the camera half. Unfolded, it "struggled to bypass the hinge"; the cover-screen half stays cool. So the unfolded phone does not use its doubled area. Nobody has published a folded-versus-unfolded stress comparison.
7. A built-in fan did not rescue the same chip elsewhere: the RedMagic 10S Pro (same 4.47 GHz / 1.2 GHz clocks, 12,000 mm² chamber, 23,000 rpm fan) fell to 56% of CPU peak with the fan on and 54% with it off in GSMArena's test. No cooler measurement on a Fold 7 exists.
8. CPU data on the Fold 7 are thin and conflict: Digit reports 82% in the CPU Throttling Test; GSMArena says the CPU "throttles heavily" (chart only).
9. Derived rule (inferred): to hold a 30 fps cap once hot, a GPU-bound scene must reach about **58 to 66 fps uncapped when cold** (cold frame time 15 to 17 ms). For a 40 fps cap: 77 to 88 fps cold. For a 20 fps cap: 38 to 44 fps cold. In a hot room these numbers roughly double.
10. Updates: a One UI 8.5 beta changelog (April 2026) reportedly added "improved thermal management during gaming"; owners reported overheating and battery drain after the One UI 8.5 July 2026 update. No before/after stress measurement exists for One UI 8.5 or One UI 9.
11. Nothing dated after 30 November 2026 was found on this angle. What is new relative to the repository is material the earlier reports had not collected (items 1, 3 to 8, 10).

## Claims

Grades: measured-fold7, measured-fold7-other, measured-same-soc, measured-other-device, read-in-source-or-docs, vendor-statement, community-report, inferred, unverified-lead.

| id | Statement | Value | Grade | Source | Source date | Device and conditions |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | Chip is Qualcomm SM8750-AC Snapdragon 8 Elite for Galaxy; clocks above the regular 8 Elite | 2 x 4.47 GHz prime + 6 x 3.53 GHz performance; Adreno 830 at 1200 MHz (regular chip: 4.32 GHz, about 1100 MHz) | read-in-source-or-docs | https://www.gsmarena.com/samsung_galaxy_z_fold7-13826.php ; https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p4.php | undated pages, read 2026-12-02 | Fold 7, all variants (SM-F966B/U/U1/W listed) |
| 02 | Body and battery | Unfolded 158.4 x 143.2 x 4.2 mm; folded 158.4 x 72.8 x 8.9 mm; 215 g; 4,400 mAh; 25 W wired | read-in-source-or-docs | https://www.gsmarena.com/samsung_galaxy_z_fold7-13826.php | read 2026-12-02 | Fold 7 |
| 03 | No vapour chamber: Samsung replaced it with a graphene sheet | Graphene sheet area "more than doubled" versus the Fold 6 vapour chamber | vendor-statement | https://www.t3.com/tech/phones/samsung-galaxy-z-fold-7-review | 2025-07-16 | Samsung head of smartphone planning, quoted on the record by T3 |
| 04 | Teardown: no chamber in the aluminium chassis under the board; air gap between mid-frame and the graphite pad over the processor; some thermal paste | qualitative | community-report | https://www.gizmochina.com/2025/09/04/galaxy-z-fold-7-teardown-a-look-at-the-titanium-support-structure-under-the-display/ | 2025-09-04 | JerryRigEverything teardown, read through GizmoChina's write-up; agrees with claim 03 |
| 05 | Cooling of comparison phones: only relative vendor figures exist | S25 Edge chamber 10% larger than S25+; S25 Ultra "40% larger cooling system" than S24 Ultra; RedMagic 10S Pro 12,000 mm² chamber plus 23,000 rpm fan | vendor-statement | https://news.samsung.com/global/behind-slim-how-samsung-engineered-the-galaxy-s25-edge-to-break-boundaries ; https://www.notebookcheck.net/Samsung-Galaxy-S25-Ultra-teardown-reveals-noticeably-larger-vapor-chamber-than-predecessor.952301.0.html ; https://www.gsmarena.com/redmagic_10s_pro_benchmarks_and_throttling_tests_-news-68118.php | 2025-05-30 ; 2025-01-25 ; 2025-06-07 | S25 Ultra figure is Samsung's claim as reported by Notebookcheck. No mm² figure found for any Samsung phone |
| 06 | Under load the heat appears at the camera corner and stays in the camera half; it barely crosses the hinge | "minimal transference over to the left half" | measured-fold7-other | https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened | 2026-08-04 | Fold 7, unfolded, Flir One Pro, 3DMark Solar Bay Extreme Stress Test; ambient and firmware not stated |
| 07 | The chip sits in the camera half (the right half when looking at the inner screen); the cover-screen half holds no major heat source | position | inferred | same as 06 ; https://www.androidcentral.com/phones/samsung-galaxy/galaxy-z-fold-7-teardown-night-terrors-repairability | 2026-08-04 ; 2025-08-07 | From the thermal images plus iFixit's order of work (motherboard out, then cameras). No text read states the position outright |
| 08 | HotHardware Wild Life (Unlimited) Stress Test | 45.4% of the first score after 20 iterations; S25 Edge 58.5% in the same test | measured-fold7-other | https://hothardware.com/reviews/samsung-galaxy-z-fold7-review?page=2 ; https://hothardware.com/reviews/samsung-galaxy-s25-edge-review?page=2 | 2025-08-04 ; 2025-06-11 | Fold 7 12 GB review unit, One UI 8; ambient, temperature and posture not stated |
| 09 | Notebookcheck stress tests | Wild Life: 51.5% (129.7 fps best, 66.8 fps lowest, 77.4 fps mean). Steel Nomad Light: 57.8% (17.9 best, 10.3 lowest, 11.5 mean) | measured-fold7-other | https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html | 2025-08-21 | Fold 7 12 GB / 256 GB, One UI 8.0, room 22 °C; posture not stated. The page labels the fps range with a % sign; min/max reproduces the stability figure |
| 10 | Notebookcheck surface temperature at maximum load | Hottest spot 42.1 °C front, 42.5 °C back; mean 35.1 / 35.3 °C | measured-fold7-other | same as 09 | 2025-08-21 | Room 22 °C; Fluke t3000FC and Voltcraft IR-260 |
| 11 | SlashGear Wild Life Extreme Stress Test | 64.3%; "similar" on Steel Nomad; never above 104 °F (40 °C); drop "stabilizes after the early drop" | measured-fold7-other | https://www.slashgear.com/1927653/samsung-galaxy-z-fold-7-review-foldable-smartphone-features-price-release/ | 2025-07-31 (updated 2025-08-25) | Fold 7, One UI 8; ambient and posture not stated |
| 12 | Tech Advisor Wild Life Extreme Stress Test | 52%; "as low as 22% when the ambient temperatures were higher" | measured-fold7-other | https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html | 2025-07-25 | Fold 7 12 GB base model, UK heatwave period; ambient values not stated |
| 13 | Sogi (Taiwan) stress tests | Wild Life: 18,512 best, 8,888 lowest, 48%, 30 to 39 °C. Wild Life Extreme: 5,417 best, 2,548 lowest, 47%, 30 to 40 °C | measured-fold7-other | https://www.sogi.com.tw/articles/reviews-samsung-galaxy-z-fold7/6265872 | undated in extract (launch-period review) | Temperature as shown by 3DMark (Sogi calls it core temperature); ambient and posture not stated |
| 14 | GSMArena-lab Wild Life Extreme Stress Test (published by sister site GizmoChina) | 5,952 best loop, 3,302 lowest loop = 55.5% (ratio computed by me) | measured-fold7-other | https://www.gizmochina.com/2025/08/02/samsung-galaxy-z-fold-7-antutu-geekbench-scores/ ; https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p4.php | 2025-08-02 | Best loop equals GSMArena's Wild Life Extreme score (5,952); Find N5 6,012 / 3,312; Razr 60 Ultra 5,910 / 3,787 |
| 15 | Smartprix long-term review, Wild Life Extreme Stress Test | 5,469 best, 3,657 lowest, 66.9%; single run 5,095 (30.51 fps) | measured-fold7-other | https://www.smartprix.com/bytes/samsung-galaxy-z-fold7-long-term-review/ | 2026-03-29 | Retail unit after several months, India; firmware, ambient, posture not stated |
| 16 | UL crowd medians | Steel Nomad Light stability 66% (on-screen), 63% (Unlimited); Wild Life Extreme 4,957 (30 fps) on-screen vs 5,897 (35 fps) Unlimited | measured-fold7-other | https://benchmarks.ul.com/hardware/phone/Samsung+Galaxy+Z+Fold7+review | read 2026-12-02 (page says updated daily) | Median of user submissions; conditions uncontrolled |
| 17 | Android Authority 20-run tests | Fold 7 "slowly tapers from start to finish"; ends behind the Fold 6 in Wild Life Extreme | measured-fold7-other | https://www.androidauthority.com/samsung-galaxy-z-fold-7-review-3584443/ | 2025-08-14 | Charts are images; no numbers readable |
| 18 | Android Authority temperature in Wild Life Extreme stress | Fold 7: 39.2 °C peak, 37.2 °C average. Samsung foldables "hover around 40°C (104°F) well before the end of the test" | measured-fold7-other | https://www.androidauthority.com/motorola-razr-fold-benchmarks-3670168/ ; https://www.androidauthority.com/foldable-phones-overheating-problems-benchmark-results-3682364/ | 2026-05-28 ; 2026-07-06 | Internal reading logged during 3DMark; Razr Fold (Snapdragon 8 Gen 5) 37.9 °C peak, 33.5 °C average and ahead by the end |
| 19 | GSMArena: throttling starts almost at once; outside stays comfortable | "start to throttle shortly after the stress tests have started" | measured-fold7-other | https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p4.php | undated (2025 review) | CPU and GPU stress charts are images; numbers not readable |
| 20 | CPU sustained share: two sources disagree | Digit: CPU Throttling Test 82% (Fold 6: 60%). GSMArena: "throttles heavily under long CPU and GPU load" | measured-fold7-other | https://www.digit.in/reviews/mobile-phones/samsung-galaxy-z-fold-7-review.html ; https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p4.php | 2025-08-14 | Digit gives no duration or thread count; Digit also credits a "vapour chamber redesign", which conflicts with claim 03 |
| 21 | Surface temperature over time, thermal camera | Unfolded: above 30 °C within 20 s, above 40 °C at about 1 min 20 s, plateau "a few degrees higher than 40C". Folded, cover face: about 30 °C at 4 min, 35 to 37 °C near 10 min | measured-fold7-other | Tom's Guide (URL in 06) | 2026-08-04 | Solar Bay Extreme Stress Test; folded reading taken on the front (the heat is at the back) |
| 22 | Same lab, same chip family, other phones | S25 Ultra: Wild Life 54.9% (138.4 best, 76.0 lowest, 91.0 mean fps); Solar Bay 39.8 / 19.8 / 26.0; Steel Nomad Light 19.8 / 10.0 / 12.4. Oppo Find N5: Wild Life 56.1% (129.9 / 72.8 / 87.1). Honor Magic7 Pro: 57.6% (129.7 / 74.7 / 96.0) | measured-same-soc | https://www.notebookcheck.net/Samsung-Galaxy-S25-Ultra-review-The-AI-phone-relies-fully-on-artificial-intelligence-and-small-hardware-upgrades.968346.0.html ; Notebookcheck Fold 7 review (09) | 2025-02-28 ; 2025-08-21 | S25 Ultra has the same "for Galaxy" chip and a vapour chamber; Find N5 uses the 7-core 8 Elite |
| 23 | The missing chamber costs time, not much floor | Floor: Fold 7 66.8 vs S25 Ultra 76.0 fps in Wild Life (-12%); 10.3 vs 10.0 fps in Steel Nomad Light (+3%). 20-loop mean as share of best: Fold 7 59.7%, S25 Ultra 65.8%, Magic7 Pro 74.0% | inferred | from 09 and 22 | 2025 | Different units and dates; one run each |
| 24 | Other Snapdragon 8 Elite phones run much hotter before throttling | Honor Magic 7 Pro 50.1 °C peak and 46.8% of initial in Wild Life Extreme; OnePlus 13 45.8 °C; realme GT7 Pro 47.7 °C; ROG Phone 9 in X-Mode 55.8 °C with steady performance, 34.9 °C in default mode with heavy throttling | measured-same-soc | https://www.androidauthority.com/snapdragon-8-elite-overheats-3510468/ | 2025-01-17 | Regular Snapdragon 8 Elite slabs; internal temperature during 3DMark stress tests |
| 25 | The Fold 7's floor is set by a low temperature ceiling, so room temperature and heat removal move it directly | Ceiling about 39 to 40 °C internal, about 42.5 °C hottest surface, versus 46 to 56 °C on other 8 Elite phones | inferred | from 10, 11, 13, 18, 24 | - | Reasoning: at a fixed ceiling, sustainable power scales with (ceiling minus ambient) |
| 26 | A built-in fan did not prevent throttling on the same chip clocks | RedMagic 10S Pro: CPU down to 56% of peak fan on, 54% fan off (10 Pro: 57% / 54%); Wild Life Extreme stability fan on vs off "within the margin of error" | measured-same-soc | https://www.gsmarena.com/redmagic_10s_pro_benchmarks_and_throttling_tests_-news-68118.php ; https://www.gsmarena.com/nubia_red_magic_10_pro-review-2771p4.php | 2025-06-07 | Snapdragon 8 Elite Leading Version, 4.47 GHz / 1.2 GHz like the Fold 7; internal fan, not a clip-on Peltier cooler |
| 27 | Fan-cooled handheld on the regular 8 Elite | AYN Odin 3: AnTuTu loop on High Performance, about 38 °C average, fan 52 dB (Smart) / 63 dB (Max), 2 h 25 min from 8,000 mAh; Wild Life Extreme 6,684 | measured-same-soc | https://droix.net/blogs/ayn-odin3-review/ | 2026-03-13 (updated 2026-09-04) | Implied average draw about 12.8 W (8.0 Ah x 3.87 V nominal / 2.42 h; the voltage is my assumption). No stress-stability figure published |
| 28 | Time course on the Fold 7 at full GPU load | Decay time constant about 2.6 to 2.8 loops (S25 Ultra 4.3 to 5.9; Magic7 Pro 7.9). Modelled Wild Life curve: 129.7 fps loop 1, about 98 loop 3, about 78 loop 6, about 69 loop 10, 66.8 loop 20 | inferred | from 09, 22; supported by 18, 19, 21 | - | Assumes exponential decay to the lowest loop; only best, lowest and mean are published. Android Authority's "slowly tapers" (17) is a counter-observation for Wild Life Extreme |
| 29 | Sustained (about 20 min) GPU capacity as a share of cold peak | Median 51.75% of n = 8 Wild Life / Wild Life Extreme runs (45.4, 47, 48, 51.5, 52, 55.5, 64.3, 66.9); median 55.5% with three Steel Nomad Light values added; 22% in a hot environment | inferred | from 08, 09, 11 to 16 | - | Different tests, units, rooms and firmware; no run longer than 20 loops exists |
| 30 | Cold headroom needed to hold a cap when hot (GPU-bound) | 30 fps cap: 58 fps cold at 52%, 66 fps at 45.4%, 45 fps at 66.9% (cold frame time 17.3 / 15.1 / 22.3 ms). 40 fps cap: 77 to 88 fps cold. 20 fps cap: 38 to 44 fps cold. Hot room (22%): 136 fps cold for 30 | inferred | from 29 | - | Working: required cold fps = cap / sustained share. Conservative: a capped game draws less than a stress test, so if the capped load fits the sustainable power it never throttles |
| 31 | Cold headroom needed when CPU-bound | 37 fps cold if 82% holds (Digit); 53 to 56 fps cold if the all-core 54 to 57% of the fan-cooled RedMagic applies | inferred | from 20, 26 | - | Games load 2 to 4 threads, not 8; no per-core Fold 7 clock data under game load exists |
| 32 | Ambient sensitivity | Temperature-rise budget to a 40 °C ceiling: 18 K at 22 °C, 15 K at 25 °C, 10 K at 30 °C (-44%), 5 K at 35 °C (-72%). Samsung's stated operating range is 32 to 95 °F (0 to 35 °C) | inferred | from 12, 18 ; https://www.samsung.com/us/support/answer/ANS10002887/ | 2024-07-24 (Samsung page) | Linear heat-loss model; consistent with Tech Advisor's 52% falling to 22% |
| 33 | Rough passive heat-shedding capacity | Folded shell 0.027 m²: about 2.9 to 4.3 W at the measured 13.2 K mean surface rise (h = 8 to 12 W/m²K). Unfolded, camera half only (0.023 m²): about 2.4 to 3.6 W. Both halves, if heat crossed the hinge: 5.1 to 7.6 W | inferred | from 02, 06, 10 | - | Textbook natural-convection-plus-radiation coefficient assumed; order-of-magnitude only |
| 34 | The "cold peak" is only reached from a cold phone | Best loops 5,417 (Sogi), 5,469 (Smartprix), 5,952 (GSMArena), single run 6,126 (Notebookcheck); crowd median on-screen 4,957 | inferred | from 09, 13 to 16 | - | Spread of 13% between reviewers' best loops; crowd median 17 to 19% below the best |
| 35 | Published game results on the Fold 7 (no fps-over-time log in any) | BGMI 90 fps mode "high 80s even after 30 to 40 minutes", 35 to 36 °C (Smartprix, 2025-07); BGMI about 119 fps at 37 to 39 °C and Genshin Impact 50 to 55 fps average (Smartprix, 2026-03); BGMI 88 to 90 fps, Genshin 58 to 60 fps (Digit); about 55 fps average in 60 fps games (SlashGear); "throttling and slowdowns" in Wuthering Waves at 60 fps maxed, which the S25 Ultra handles (Tech Advisor) | measured-fold7-other | https://www.smartprix.com/bytes/galaxy-z-fold7-review-samsungs-boldest-fold-yet/ ; https://www.smartprix.com/bytes/samsung-galaxy-z-fold7-long-term-review/ ; Digit, SlashGear, Tech Advisor URLs above | 2025-07-17 ; 2026-03-29 | Methods, session lengths (except Smartprix BGMI) and ambient not stated. Both Smartprix pieces describe a "split vapor chamber", which conflicts with claim 03 |
| 36 | Light gaming power draw | 7% of battery in 30 minutes, about 2.4 W average | inferred | https://www.trustedreviews.com/reviews/samsung-galaxy-z-fold-7 | 2025-07-17 | 7% is measured ("30 minute gaming (light)"); watts assume 4.4 Ah x 3.88 V nominal |
| 37 | Open versus closed: no measurement exists | T3 reviewer: "Play unfolded, and there's more heat dissipation possible, though." GSMArena's on-screen 3DMark chart lists the Fold 7 at 1968 x 2184 px (inner screen, so unfolded) | community-report | https://www.t3.com/tech/phones/samsung-galaxy-z-fold-7-review ; https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p4.php | 2025-07-16 | No reviewer states the posture of its stress run; no A/B found |
| 38 | What One UI does when hot; no numeric thresholds published for phones | "the screen may get dimmer, the device may slow down, charging may pause, and apps will be automatically closed"; pop-up "Device cooling down"; camera exits with "Battery temperature too high"; Samsung advises removing cases | vendor-statement | https://www.samsung.com/us/support/answer/ANS10002887/ ; https://www.samsung.com/us/support/troubleshoot/TSG10004885/ ; https://www.samsung.com/us/support/troubleshoot/TSG10013287/ | 2024-07-24 ; 2025-03-24 ; 2026-09-03 | Generic Galaxy guidance; only the watch page gives a number (113 °F) |
| 39 | The Fold 7 dims its screen readily when warm | "will throttle the brightness when the phone heats up, and it does so more readily than competing devices" | community-report | https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html ; T3 review | 2025-07-25 ; 2025-07-16 | Seen in direct sunlight during UK hot weather; no temperature given |
| 40 | One UI 8.5 beta changelog for the Fold 7 mentions gaming thermals | "improved thermal management during gaming to reduce overheating" (third beta, firmware ZZD3) | vendor-statement | https://sammyguru.com/galaxy-z-fold-7-flip-7-fold-6-flip-6-new-one-ui-8-5-beta-updates/ | 2026-04-13 | SammyGuru's account of Samsung's release notes; the notes themselves were not read; no measurement of the effect found |
| 41 | Owners report overheating and fast battery drain after the One UI 8.5 July 2026 update | e.g. 80% to 9% in four hours of normal use; one poster traces it to a Google services update | community-report | https://community.samsung.com/uk/conversations/galaxy-z-fold-z-flip/battery-drain-overheating-after-one-ui-8-5-july-2026-update/eu_15102172 | 2026-07-24 (edited to 2026-10-19) | Fold 7, Fold 6, Flip 6, Fold SE owners; no official fix described in the part read |
| 42 | A 3DMark stress test is 20 loops and stability is lowest loop divided by best loop; a loop lasts about one minute | 20 loops, about 20 minutes | unverified-lead | search snippet of benchmarks.ul.com / support.benchmarks.ul.com pages (pages did not render) | - | HotHardware ("20 iterations") and Android Authority ("20 runs") confirm the loop count; the loop length is not confirmed |

## Verbatim quotes

- Samsung via T3: "to achieve this kind of slimness, we changed the vapour chamber to high-density graphene sheet."
- Samsung via T3: "The area of the graphene sheet has more than doubled compared to the Fold 6's vapour chamber".
- GizmoChina on the teardown: "a clear air gap between the aluminum mid-frame and the graphite cooling pad over the processor".
- HotHardware: "Our review unit dropped to 45.4% of its initial score after 20 iterations in 3DMark's Wild Life unlimited stress test."
- GSMArena: "the CPU and GPU start to throttle shortly after the stress tests have started."
- Tech Advisor: "I even saw a score as low as 22% when the ambient temperatures were higher."
- SlashGear: "the performance drop stabilizes after the early drop".
- Android Authority (2025): "the Fold 7 slowly tapers from start to finish."
- Android Authority (2026): "comfortably cooler than the Z Fold 7's 39.2°C peak and 37.2°C average".
- Tom's Guide: "The majority of the heat remained concentrated on the right side of the phone too, with minimal transference over to the left half."
- Tom's Guide: "the heat struggled to bypass the hinge".
- GSMArena on the RedMagic 10S Pro: "the CPU still throttles pretty heavily – down to 56% from peak with the fan on, compared to 54% with the fan off".
- Digit: "The CPU Throttling Test holds at 82%, a massive improvement over the Fold 6's 60%."
- Samsung support: "the screen may get dimmer, the device may slow down, charging may pause, and apps will be automatically closed".
- T3: "Play unfolded, and there's more heat dissipation possible, though."
- SammyGuru: "improved thermal management during gaming to reduce overheating".

## Measurement tables

### GPU stress tests on a Galaxy Z Fold 7

Posture (open or closed) is not stated by any reviewer. "n/s" = not stated.

| Source | Date | Test | Best loop | Lowest loop | Stability | Highest temperature | Ambient |
| --- | --- | --- | --- | --- | --- | --- | --- |
| HotHardware | 2025-08-04 | Wild Life Unlimited Stress, 20 loops | n/s | n/s | 45.4% | n/s | n/s |
| Sogi | launch period | Wild Life Stress | 18,512 | 8,888 | 48% | 39 °C (3DMark reading) | n/s |
| Notebookcheck | 2025-08-21 | Wild Life Stress | 129.7 fps | 66.8 fps (mean 77.4) | 51.5% | 42.5 °C surface back, 42.1 °C front | 22 °C |
| Sogi | launch period | Wild Life Extreme Stress | 5,417 | 2,548 | 47% | 40 °C (3DMark reading) | n/s |
| Tech Advisor | 2025-07-25 | Wild Life Extreme Stress | n/s | n/s | 52% | "doesn't get too hot" | n/s |
| Tech Advisor | 2025-07-25 | Wild Life Extreme Stress, hotter ambient | n/s | n/s | 22% | n/s | "higher", no value |
| GSMArena lab (via GizmoChina) | 2025-08-02 | Wild Life Extreme Stress | 5,952 | 3,302 | 55.5% (computed) | n/s | n/s |
| SlashGear | 2025-07-31 | Wild Life Extreme Stress | n/s | n/s | 64.3% | at most 40 °C (104 °F) | n/s |
| Smartprix long-term | 2026-03-29 | Wild Life Extreme Stress | 5,469 | 3,657 | 66.9% | n/s | n/s |
| Android Authority | 2026-05-28 | Wild Life Extreme Stress, 20 runs | chart | chart | chart | 39.2 °C peak, 37.2 °C mean (internal) | n/s |
| Notebookcheck | 2025-08-21 | Steel Nomad Light Stress | 17.9 fps | 10.3 fps (mean 11.5) | 57.8% | as above | 22 °C |
| UL crowd median | read 2026-12-02 | Steel Nomad Light / Unlimited | - | - | 66% / 63% | - | uncontrolled |
| SlashGear | 2025-07-31 | Steel Nomad | n/s | n/s | "similar" to 64.3% | at most 40 °C | n/s |
| Tom's Guide | 2026-08-04 | Solar Bay Extreme Stress | n/s | n/s | n/s | "a few degrees higher than 40C" surface, unfolded | n/s |

Wild Life Extreme lowest loops of 2,548, 3,302 and 3,657 are about 15, 20 and 22 fps at 4K off-screen-equivalent load (UL lists 4,957 points as 30 fps, so about 166 points per fps).

### CPU throttling tests

| Source | Date | Device | Test | Result |
| --- | --- | --- | --- | --- |
| Digit | 2025-08-14 | Fold 7 | CPU Throttling Test (settings not stated) | 82% (Fold 6: 60%) |
| GSMArena | 2025 | Fold 7 | CPU stress chart (image) | "throttles heavily"; no number readable |
| HotHardware | 2025-08-04 | Fold 7 | 3DMark Sling Shot Extreme (CPU + GPU) | Below the Galaxy S24 Ultra; "thermal throttling probably pulled the Fold7 down" |
| GSMArena | 2025-06-07 | RedMagic 10S Pro (same clocks, fan) | CPU stability test | 56% fan on, 54% fan off |
| GSMArena | late 2024 | RedMagic 10 Pro (regular 8 Elite, fan) | CPU stability test | 57% fan on, 54% fan off; "throttled severely under load in the first few minutes" |

### Same test, same lab, other Snapdragon 8 Elite phones (Notebookcheck)

| Phone | Cooling | Wild Life best / lowest / mean fps | Stability | Mean as share of best | Fitted time constant (loops) |
| --- | --- | --- | --- | --- | --- |
| Galaxy Z Fold 7 | graphene sheet, no chamber | 129.7 / 66.8 / 77.4 | 51.5% | 59.7% | 2.8 |
| Galaxy S25 Ultra | vapour chamber | 138.4 / 76.0 / 91.0 | 54.9% | 65.8% | 4.3 |
| Oppo Find N5 (7-core 8 Elite, foldable) | n/s | 129.9 / 72.8 / 87.1 | 56.1% | 67.1% | 4.6 |
| Honor Magic7 Pro | n/s | 129.7 / 74.7 / 96.0 | 57.6% | 74.0% | 7.9 |

Time constants are my fit (see "Working").

### Temperature ceilings under 3DMark stress

| Phone | Chip | Peak temperature | What happened to performance | Source |
| --- | --- | --- | --- | --- |
| Galaxy Z Fold 7 | 8 Elite for Galaxy | 39.2 °C (mean 37.2 °C) | falls to about half | Android Authority 2026-05-28 |
| Motorola Razr Fold | 8 Gen 5 | 37.9 °C (mean 33.5 °C) | ahead of the Fold 7 by the end | same |
| OnePlus 13 | 8 Elite | 45.8 °C | n/s | Android Authority 2025-01-17 |
| realme GT7 Pro | 8 Elite | 47.7 °C | n/s | same |
| Honor Magic 7 Pro | 8 Elite | 50.1 °C | 46.8% of initial | same |
| ROG Phone 9, X-Mode | 8 Elite | 55.8 °C | "kept performance steady" | same |
| ROG Phone 9, default | 8 Elite | 34.9 °C | "considerable performance throttling" | same |

## Working for the derived figures (all inferred)

1. **Sustained share.** Stability = lowest loop / best loop. Fold 7 values at room conditions: 45.4, 47, 48, 51.5, 52, 55.5, 64.3, 66.9%. Median (51.5 + 52) / 2 = 51.75%; mean 53.8%. Adding Steel Nomad Light (57.8, 63, 66): median 55.5%.
2. **Time course.** For n = 20 loops, (mean - lowest) / (best - lowest) x 20 = the summed excess over the floor in units of the first loop's excess. Fold 7 Wild Life: (77.4 - 66.8) / (129.7 - 66.8) x 20 = 3.37. If the excess shrinks by a constant factor r per loop, (1 - r^20) / (1 - r) = 3.37 gives r = 0.70, a time constant of 2.8 loops. Loops 2 to 20 average (77.4 x 20 - 129.7) / 19 = 74.6 fps = 57.6% of the best loop: the phone spends 19 of 20 loops within about 6 points of its floor. S25 Ultra: sum 4.81, r = 0.79, 4.3 loops. Supporting facts: the Fold 7's mean internal temperature (37.2 °C) is only 2.0 °C below its peak (39.2 °C), against 4.4 °C for the Razr Fold; surface above 40 °C at about 80 s.
3. **Headroom.** If only a share S of cold capacity survives, a scene needs cold fps = cap / S. S = 0.52 gives 30 / 0.52 = 57.7 fps (frame time 33.3 ms x 0.52 = 17.3 ms); S = 0.454 gives 66.1 fps (15.1 ms); S = 0.669 gives 44.8 fps (22.3 ms); S = 0.22 gives 136 fps.
4. **Ambient.** With the ceiling near 40 °C, the rise budget is 40 - ambient: 18 K at 22 °C, 10 K at 30 °C, 5 K at 35 °C. Heat loss is roughly proportional to the rise, so sustainable power falls 44% at 30 °C and 72% at 35 °C. Display and radio power are roughly fixed, so the chip's share falls faster than the total.
5. **Heat-shedding capacity.** Folded surface = 2 x (158.4 x 72.8) + edge band 2 x (158.4 + 72.8) x 8.9 = 0.0272 m². Mean surface rise at maximum load = 35.2 - 22 = 13.2 K. With h = 8 to 12 W/m²K: 2.9 to 4.3 W. One half, both faces (2 x 158.4 x 71.6 mm = 0.0227 m²): 2.4 to 3.6 W. Whole unfolded shell (0.0479 m²): 5.1 to 7.6 W, not reached because the heat does not cross the hinge.

## Levers

| Lever | How to apply it on a Fold 7 | Expected effect on a 30 fps floor | Grade | Risk |
| --- | --- | --- | --- | --- |
| Cool room, moving air | Play at 22 °C or cooler, out of sun; point a desk fan at the back of the camera half | Largest lever with evidence: 52% stability fell to 22% in a hotter environment; each 1 °C of room temperature is about 1/18 of the rise budget | measured-fold7-other (Tech Advisor's review unit) for the 52% and 22%; inferred for the scaling | None; do not chill below the dew point |
| Start cold and capped | Begin with the 30 fps cap already set; no benchmark, shader build, download or charging just before | Avoids spending the first minutes at full power; the phone reaches its ceiling in about 1 to 10 minutes at full load | inferred | None |
| Tune for 60 fps cold | Pick resolution and settings so the scene runs at 58 to 66 fps uncapped when cold, then cap at 30 | Holds 30 fps once hot at room temperature if the scene is GPU-bound | inferred | Lower image quality |
| Pick the cap from the cold figure | Cold 77+ fps: 40 cap; cold 58 to 66: 30; cold 38 to 44: 20 (Switch runner) or 24 | A cap the phone can hold instead of one that sags | inferred | 20 or 24 fps feels slow |
| Unfold, keep the camera half in free air | Hold by the cover-screen half; use a stand; keep the back of the camera half uncovered | Both faces of the hot half shed heat; the cool half is the place for hands | inferred (thermal images, T3 remark) | Inner screen has 58% more pixels than the cover screen (4.30 vs 2.72 MP) if the game renders at native resolution |
| Remove the case | Take the case off for sessions | Samsung's own advice for a hot phone; size of gain unmeasured | vendor-statement | Drop damage |
| Clip-on cooler over the chip | Centre it on the back of the camera half, near the camera bar, never across the hinge | Unknown. For: the limit is a 40 °C ceiling that a cold plate lowers directly. Against: internal fans gave 2 to 3 points on the same chip, and an air gap sits between the graphite pad and the frame | inferred; no measurement exists | Condensation with Peltier plates; clamp force on a 4.2 mm half; magnets near the hinge |
| No charging heat | Play on battery, or use "Pause USB Power Delivery" with a 25 W PPS charger above 20% | Removes charger heat; One UI may pause charging anyway when hot | vendor-statement (generic) | Battery drain on battery play |
| Lower screen brightness | Set brightness manually to a moderate level | Frees part of a 3 to 4 W budget; One UI dims on its own when hot | inferred | Visibility |
| Check for background heat | Before a session confirm normal idle drain; restart; let the phone return to room temperature | Avoids starting with the budget already spent (One UI 8.5 July 2026 reports) | community-report | None |
| Measure, do not assume | Use the kit bench for 30 minutes, folded and unfolded, with room temperature logged | Replaces every inferred figure here | inferred | Time |

## Contradictions with the earlier reports

1. **Cooling hardware.** The brief asks for the vapour chamber's size. There is none (claims 03, 04). Reports 01 to 11 do not mention the cooling hardware. Two reviews read here (Smartprix, Digit) and a carrier comparison page describe a vapour chamber and conflict with Samsung's on-record statement.
2. **Time to throttle.** Report 06 ("Expect clocks to fall within about 10–15 minutes") and report 01 ("Expect throttling after about 10–20 minutes") are too slow for full-load work: the fall starts in the first minutes and the floor arrives around loop 10 (claims 19, 21, 28). For a capped load no measurement exists.
3. **Mixed tests.** The earlier reports list 45.4%, 64.3% and 52% side by side as "3DMark stress stability". HotHardware's 45.4% is the lighter Wild Life (Unlimited) test; the other two are Wild Life Extreme.
4. **Range.** The earlier "roughly 45–64%" widens to 45.4 to 66.9% at room conditions, and to 22% in heat.
5. **Report 10's "48.1% Wild Life Extreme stability".** No source has 48.1%. The nearest are Sogi's 48% (Wild Life) and 47% (Wild Life Extreme). Still unconfirmed as written.
6. **Sustained fps estimates.** Report 07 ("Fold 7 sustained: 22–28 fps" from a 26 to 30 fps scene) and report 06 §3.5 ("about 20–26" after 15 minutes, from 25 to 30 cold) keep about 80 to 93% of the cold figure. If such a scene is GPU-bound at full load, the stress evidence supports about 45 to 67%, which would be about 11 to 20 fps. Those estimates look optimistic unless the scene is not GPU-bound at full load, or the 30 fps cap keeps the load inside the sustainable power.
7. **Confirmed.** No published cooler measurement on a Fold 7; no numeric Game Optimizing Service evidence for sideloaded runners; chip, RAM, screens and battery as in the digest.

## Dead ends

- Vapour chamber or graphene sheet dimensions in mm² for the Fold 7, Fold 6, S25 Ultra or S25 Edge: not published; only relative vendor figures.
- Which half holds the chip, stated in words by a teardown: not found. iFixit and JerryRigEverything were read only through write-ups; TechInsights' teardown page is a paywalled teaser.
- GSMArena's CPU and GPU throttling charts and Android Authority's 20-run charts: images only.
- Stress-test numbers from PhoneArena, Tom's Guide (review), XDA, Android Police, PCMag, nextpit: searches surfaced none.
- Mobilissimo (Romanian) CPU Throttling Test page: fetch timed out twice; a snippet shows 62%, 70% and 56% without saying which phone.
- Any fps-over-time log of 30 minutes or more on a Fold 7 (Genshin Impact, Honkai: Star Rail, Wuthering Waves, Zenless Zone Zero, Call of Duty, emulators): none found.
- Any folded-versus-unfolded stress comparison: none found.
- Any before/after measurement across One UI 8, 8.5 and 9 on the Fold 7: none found.
- Numeric One UI thresholds for dimming, throttling steps or pausing charge on phones: Samsung publishes none.
- Any fan or Peltier cooler measurement on a Fold 7: none found. AYN Odin 3 stress-stability figure: none found.
- UL's support pages on stress-test loop length: returned navigation only.
- Tooling: the OpenResearch search engines returned nothing at the start of the session and its fetch was rate-limited at times; WebFetch is blocked by this session's network policy (gsmarena.com and news.samsung.com failed to resolve). Reading relied on OpenResearch fetch.

## Open questions

1. What does a Fold 7 hold in minutes 20 to 30 under a capped 30 fps load, as opposed to an uncapped stress test? Does the taper continue past loop 20?
2. Folded or unfolded: which sustains more at equal render resolution?
3. How steep is the room-temperature effect (22, 26, 30 °C)?
4. Does a clip-on cooler over the camera half lift the floor, given the air gap inside?
5. Did One UI 8.5 or One UI 9 change the throttle curve? Smartprix's March 2026 run (66.9%) sits above every launch run except SlashGear's, but nothing controls for room or unit.
6. Per-core CPU clocks on a Fold 7 under a 2 to 4 thread game load (FEX and Wine, or a native runner).
7. What Android's thermal headroom reads at the 39 to 40 °C plateau, and whether the kit's 0.85 threshold is crossed within the first minutes.
8. Whether the 16 GB model behaves differently (every review that states a configuration used 12 GB).

## Sources

| Source | URL | Date |
| --- | --- | --- |
| HotHardware, Fold 7 review p.2 | https://hothardware.com/reviews/samsung-galaxy-z-fold7-review?page=2 | 2025-08-04 (archive copy 2026-11-06) |
| HotHardware, S25 Edge review p.2 | https://hothardware.com/reviews/samsung-galaxy-s25-edge-review?page=2 | 2025-06-11 |
| GSMArena, Fold 7 review p.4 | https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p4.php | 2025, undated in extract |
| GSMArena, Fold 7 specifications | https://www.gsmarena.com/samsung_galaxy_z_fold7-13826.php | read 2026-12-02 |
| GSMArena, RedMagic 10S Pro throttling | https://www.gsmarena.com/redmagic_10s_pro_benchmarks_and_throttling_tests_-news-68118.php | 2025-06-07 |
| GSMArena, RedMagic 10 Pro review p.4 | https://www.gsmarena.com/nubia_red_magic_10_pro-review-2771p4.php | late 2024, undated in extract |
| GSMArena, iFixit teardown news | https://www.gsmarena.com/samsung_galaxy_z_fold7_video_teardown_reveals_bad_repairability-news-68918.php | 2025-08-06 |
| SlashGear, Fold 7 review | https://www.slashgear.com/1927653/samsung-galaxy-z-fold-7-review-foldable-smartphone-features-price-release/ | 2025-07-31, updated 2025-08-25 |
| Sogi, Fold 7 benchmarks | https://www.sogi.com.tw/articles/reviews-samsung-galaxy-z-fold7/6265872 | undated in extract |
| GizmoChina, Fold 7 benchmarks | https://www.gizmochina.com/2025/08/02/samsung-galaxy-z-fold-7-antutu-geekbench-scores/ | 2025-08-02 |
| GizmoChina, teardown write-up | https://www.gizmochina.com/2025/09/04/galaxy-z-fold-7-teardown-a-look-at-the-titanium-support-structure-under-the-display/ | 2025-09-04 |
| UL benchmarks, Fold 7 page | https://benchmarks.ul.com/hardware/phone/Samsung+Galaxy+Z+Fold7+review | read 2026-12-02 |
| Notebookcheck, Fold 7 review | https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html | 2025-08-21 |
| Notebookcheck, S25 Ultra review | https://www.notebookcheck.net/Samsung-Galaxy-S25-Ultra-review-The-AI-phone-relies-fully-on-artificial-intelligence-and-small-hardware-upgrades.968346.0.html | 2025-02-28 |
| Notebookcheck, S25 Ultra teardown news | https://www.notebookcheck.net/Samsung-Galaxy-S25-Ultra-teardown-reveals-noticeably-larger-vapor-chamber-than-predecessor.952301.0.html | 2025-01-25 |
| Tech Advisor, Fold 7 review | https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html | 2025-07-25 |
| Android Authority, Fold 7 review | https://www.androidauthority.com/samsung-galaxy-z-fold-7-review-3584443/ | 2025-08-14 (archive copy) |
| Android Authority, Razr Fold benchmarks | https://www.androidauthority.com/motorola-razr-fold-benchmarks-3670168/ | 2026-05-28 (archive copy) |
| Android Authority, foldables overheating | https://www.androidauthority.com/foldable-phones-overheating-problems-benchmark-results-3682364/ | 2026-07-06 (archive copy) |
| Android Authority, 8 Elite overheats | https://www.androidauthority.com/snapdragon-8-elite-overheats-3510468/ | 2025-01-17 (archive copy) |
| T3, Fold 7 review | https://www.t3.com/tech/phones/samsung-galaxy-z-fold-7-review | 2025-07-16 |
| SammyGuru, no vapour chamber | https://sammyguru.com/galaxy-z-fold-7-doesnt-have-a-vapor-chamber-should-you-be-worried/ | 2025-07-25 |
| SammyGuru, One UI 8.5 beta | https://sammyguru.com/galaxy-z-fold-7-flip-7-fold-6-flip-6-new-one-ui-8-5-beta-updates/ | 2026-04-13 |
| Tom's Guide, thermal camera | https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened | 2026-08-04 |
| Smartprix, Fold 7 review | https://www.smartprix.com/bytes/galaxy-z-fold7-review-samsungs-boldest-fold-yet/ | 2025-07-17 |
| Smartprix, long-term review | https://www.smartprix.com/bytes/samsung-galaxy-z-fold7-long-term-review/ | 2026-03-29 |
| Trusted Reviews, Fold 7 review | https://www.trustedreviews.com/reviews/samsung-galaxy-z-fold-7 | 2025-07-17 |
| Digit, Fold 7 review | https://www.digit.in/reviews/mobile-phones/samsung-galaxy-z-fold-7-review.html | 2025-08-14 |
| Android Central, iFixit teardown | https://www.androidcentral.com/phones/samsung-galaxy/galaxy-z-fold-7-teardown-night-terrors-repairability | 2025-08-07 |
| Samsung Newsroom, S25 Edge | https://news.samsung.com/global/behind-slim-how-samsung-engineered-the-galaxy-s25-edge-to-break-boundaries | 2025-05-30 |
| Samsung support, operating temperature | https://www.samsung.com/us/support/answer/ANS10002887/ | 2024-07-24 |
| Samsung support, cooling down pop-up | https://www.samsung.com/us/support/troubleshoot/TSG10004885/ | 2025-03-24 |
| Samsung support, prevent overheating | https://www.samsung.com/us/support/troubleshoot/TSG10013287/ | 2026-09-03 |
| Samsung Community thread | https://community.samsung.com/uk/conversations/galaxy-z-fold-z-flip/battery-drain-overheating-after-one-ui-8-5-july-2026-update/eu_15102172 | 2026-07-24, edited to 2026-10-19 |
| Droix, AYN Odin 3 review | https://droix.net/blogs/ayn-odin3-review/ | 2026-03-13, updated 2026-09-04 |
