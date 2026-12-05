# Galaxy Z Fold 7: the sustained power budget in watts, and what frame-capped games draw

Researcher notes, gap-fill track. Written 2 December 2026. Every figure comes from a page opened in this session (URL and date given), from a file in the repository (path given), or is marked as my own inference with the working shown. Nothing here is taken from memory.

## Summary

1. Nobody has published watts for a Fold 7 under sustained heavy load. Notebookcheck's Fold 7 review has no power table; no Burnout Benchmark, Golden Reviewer or DXOMARK battery result for the Fold 7 was found. The only measured Fold 7 watts are light games: 2.37 W (Honor of Kings, 60 fps) and 3.36 W (Peacekeeper Elite, 89.8 fps) in a 25 °C room, with the back already at 40.3 and 41.3 °C.
2. Same-chip Samsung phones (S25, S25 Edge, S25 Ultra) peak at 16.4 to 16.7 W whole-phone but average only 4.2 to 5.2 W across Notebookcheck's 3 to 3.7 hour maximum-load battery run. Sustained power is 25 to 31% of peak.
3. Estimated budget for a bare Fold 7 at 22 °C (inferred, four methods): about 4.5 W of whole-phone battery power unfolded on the inner screen (plausible 3.5 to 6 W), about 3.5 W folded (2.7 to 4.4 W). About 5% is lost per °C of warmer room.
4. The Fold 7 is limited by a hot spot, not by its area: its heat-spreading coefficient is 0.64 against 0.81 to 0.82 for the S25 family and 0.74 for the Fold 6, and its hottest surface is held at 42.5 °C where the Fold 6 was allowed 51 °C.
5. Mobile games capped at 60 fps draw 4 to 7 W on this chip (S25 Ultra 5.6 to 7.2 W; Xiaomi 15 about 4.0 to 4.5 W). A Fold 7 held Genshin Impact at 59.9 fps for 30 minutes in a 29 °C room (no watts published).
6. Energy per frame is the useful unit. With about 1.2 W of base draw (screen plus idle), a 4.5 W budget leaves about 110 mJ per frame at 30 fps (60 to 160 mJ across the 3 to 6 W range), 165 mJ at 20 fps and 55 mJ at 60 fps.
7. Power rises roughly with the square of frame rate near the top of the curve. One prime core flat out (about 6.6 to 6.9 W) or the GPU flat out (14 to 16 W whole-phone) each exceeds the whole budget, so uncapped GTA V and a GPU-saturated Ocarina cannot hold on a bare phone. A 30 fps cap helps only when the capped draw fits the budget.
8. Emulator overlays can misreport watts by a factor of two: GameHub showed 48.3 W where the real peak was 24.1 W. The "40 W" in the earlier GTA V notes (same video, same phone) is probably doubled as well.
9. The kit's `power_w` is valid only with the cable unplugged (wireless debugging). Over USB it is the battery's net current. The kernel defines `current_now` in microamps, negative when discharging; Samsung phones are reported to use milliamps. Cross-check with the battery percentage: 1% is about 0.17 Wh, so 4.5 W is about 2.2% per 5 minutes.
10. Rule for the first five minutes: mean power over minutes 2 to 5 at or below 4 W (inner screen) should hold 30 minutes; 4 to 5.5 W is marginal; 5.5 W or more throttles within about 10 minutes. Replace the default with the owner's own budget, read from minutes 20 to 30 of a run that throttled.
11. Nothing dated after 30 November 2026 was found on this angle.

## Claims

Grades: measured-fold7, measured-fold7-other, measured-same-soc, measured-other-device, read-in-source-or-docs, vendor-statement, community-report, inferred, unverified-lead. "Whole phone" means the display is included.

| id | Statement | Value | Grade | Source | Source date | Device and conditions |
| --- | --- | --- | --- | --- | --- | --- |
| power-budget-01 | Notebookcheck's Fold 7 review publishes no power-consumption table and no load runtime; its only battery figure is the Wi-Fi run | No idle/load watts; "WiFi Websurfing (Chrome 139) 14h 15min" | read-in-source-or-docs | https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html | 2025-08-21 (modified 2026-10-05) | Fold 7 12 GB / 256 GB. All tables on the page were extracted; none is a power table |
| power-budget-02 | Fold 7 Wi-Fi web surfing runtime, and the same test on same-chip slab phones | Fold 7 14 h 15 min (about 1.20 W derived); S25 Ultra 22 h 11 min (0.88 W); S25 Edge 17 h 54 min (0.85 W); S25 18 h 02 min (0.86 W); Fold 6 913 min (1.12 W) | measured-fold7-other | Notebookcheck reviews (URLs in Sources) | 2025-08-21 ; 2025-02-28 ; 2025-06-24 ; 2025-03-28 ; 2024-08-19 | Runtimes are measured; watts are my conversion at 3.88 V nominal and typical capacity. Notebookcheck's WLAN test runs "at an adjusted display brightness of 150 cd/m²" (Fold 6 review), on the folding screen there |
| power-budget-03 | Measured power of two light games on a Fold 7 | Honor of Kings: 60 FPS average, about 2.37 W, back 40.3 °C. Peacekeeper Elite (90 fps mode, smooth quality): 89.8 FPS, 3.36 W, back 41.3 °C | measured-fold7-other | https://m.mydrivers.com/newsview/1063364_all.html | 2025-07-22 (date from the Sina Finance mirror URL) | Fold 7 12 GB / 512 GB, One UI 8; office at 25 °C; PerfDog in Wi-Fi mode (unplugged); one match each; which screen and what brightness are not stated |
| power-budget-04 | Same review, battery tool at 300 nit: the inner screen costs more than the cover screen | 100% to 20%: cover 7 h 13 min 44 s, inner 5 h 53 min 18 s. Derived: 1.89 W against 2.32 W, so +0.43 W | measured-fold7-other | same as 03 | 2025-07-22 | Mixed CPU, AI, pictures, video and web load from the site's own battery tool; watts are my conversion (80% of 17.07 Wh) |
| power-budget-05 | GSMArena Active Use Score, inner against cover | 11:44 h inner, 12:56 h cover. Derived: 1.46 W against 1.32 W | measured-fold7-other | https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p3.php | undated 2025 review, read 2026-12-02 | Composite of calls, web, video and gaming; the per-activity hours are in a widget that could not be read |
| power-budget-06 | A Fold 7 held a 60 fps cap in Genshin Impact for 30 minutes in a warm room | 15 min: 59.9 fps, 39.4 °C. 30 min: 59.9 fps, 39 °C | measured-fold7-other | https://www.163.com/dy/article/K52MUL9G05168I5S.html | 2025-07-22 | Fold 7 12 GB / 512 GB; in-game high quality, 60 fps; room 29 °C, no cooling; inner screen implied; no watts; how the temperature was taken is not stated |
| power-budget-07 | Peak whole-phone power of same-chip Samsung phones | Load average / maximum: S25 Ultra 13.81 / 16.69 W; S25 Edge 14.72 / 16.57 W; S25 13.33 / 16.38 W. Database average for "Snapdragon 8 Elite for Galaxy": 14.1 W (13.3-14.7, n=4) / 16.5 W (16.4-16.7, n=4) | measured-same-soc | Notebookcheck S25 Ultra, S25 Edge, S25 reviews | 2025-02-28 ; 2025-06-24 ; 2025-03-28 | External meter (table key "Metrahit Energy"), so whole phone. The brightness for the Load rows is not restated on the pages read |
| power-budget-08 | Benchmark power traces at 150 cd/m² | Geekbench 5.5 average: 7.44 W (0.757-16.7) S25 Ultra, 7.74 W (0.782-16.5) S25 Edge, 7.3 W (0.661-16.4) S25. GFXBench Aztec Ruins Normal offscreen: 15.9 W (12.7-16.6) S25 Ultra, 14.1 W (9.13-16.2) S25, 6.79 W (0.14-16.5) S25 Edge | measured-same-soc | same as 07 | 2025 | Whole phone, screen at 150 cd/m². The S25 Edge's low Aztec average shows it throttling inside one benchmark |
| power-budget-09 | Idle power of same-chip Samsung phones | Idle min / avg / max: S25 Ultra 0.55 / 0.77 / 0.91 W; S25 Edge 0.59 / 1.12 / 1.19 W; S25 0.47 / 1.04 / 1.07 W. Idle at 150 cd/m²: 0.689, 0.79, 0.697 W | measured-same-soc | same as 07 | 2025 | Whole phone |
| power-budget-10 | Notebookcheck's maximum-load battery runtime | "Load (maximum brightness)": S25 Ultra 3 h 43 min (5,000 mAh); S25 Edge 3 h 37 min (3,900 mAh); S25 3 h 02 min (4,000 mAh, CPU-only load) | measured-same-soc | same as 07 | 2025 | The load generator is the Burnout benchmark; the S25 "overheated in the Burnout benchmark" and was run CPU-only |
| power-budget-11 | Sustained average whole-phone draw over those runs | S25 Ultra 5.2 W (5.1 W on rated capacity); S25 Edge 4.2 W; S25 5.1 W. That is 25 to 31% of the 16.4-16.7 W peak | inferred | from 07 and 10 ; cell voltage from https://www.ifixit.com/products/samsung-galaxy-s25-ultra-battery | 2025 ; read 2026-12-02 | Energy = typical mAh x 3.88 V; screen at maximum manual brightness; room about 21 to 22 °C; phone presumably lying on a desk. Uncertainty about ±8% |
| power-budget-12 | Other Snapdragon 8 Elite phones peak much lower and keep a higher floor | Xiaomi 15: load 8.91 / 9.3 W, Aztec 9.27 W, Geekbench average 5 W (0.695-9.3), Wild Life stress 87.7-132.2 fps. Honor Magic7 Pro: load 11.03 / 11.68 W, Aztec 11.4 W. S25: Wild Life stress 76.2-144.6 fps | measured-same-soc | Notebookcheck S25 and S25 Ultra reviews (comparison columns) | 2025-03-28 ; 2025-02-28 | Regular 8 Elite. Samsung phones of three chips peak near 16.5 W (S24 Ultra 16.52 / 16.58 W, S24 15.43 / 16.51 W, Fold 6 13.57 / 16.03 W), so the peak looks like a Samsung policy (my inference) |
| power-budget-13 | Galaxy Z Fold 6 for comparison | Idle 0.83 / 1.3 / 1.44 W; idle at 150 cd/m² 0.932 W; load 13.57 / 16.03 W; Geekbench average 7.16 W (0.899-16); surface at maximum load 50.8 / 51 °C hottest, 43.8 / 43.3 °C mean at 22 °C; Genshin 50.7 (38-60) fps | measured-other-device | https://www.notebookcheck.net/Samsung-Galaxy-Z-Fold-6-review-The-dustproof-foldable-smartphone-with-an-S-Pen-gets-throttled.877030.0.html | 2024-08-19 | Fold 6, Snapdragon 8 Gen 3 for Galaxy (Adreno 750), has a vapour chamber |
| power-budget-14 | The Fold 7's shell is held much cooler than the Fold 6's | Hottest surface 42.5 against 51 °C; mean rise 13.2 against 21.6 K in the same 22 °C lab. Heat shed per unit area about 61% of the Fold 6's | inferred | from 13 and notes/device-fold7-thermal-envelope.md (claim 10) | 2024-08-19 ; 2025-08-21 | Same reviewer method. The budget is set by Samsung's temperature ceiling as much as by hardware |
| power-budget-15 | Heat-spreading coefficient (mean surface rise divided by hottest rise) from Notebookcheck's 3 x 3 grids | Fold 7 0.64; Fold 6 0.74; S25 Ultra 0.81; S25 Edge 0.82; S25 0.82 | inferred | Notebookcheck reviews ; definition from 21 | 2024-2025 | Fold 7: mean 35.2 °C, hottest 42.5 °C, room 22 °C. The Fold 7 leaves about a third of its surface under-used |
| power-budget-16 | Effective surface heat-transfer coefficient of these phones | 8.4 (S25 Edge), 9.8 (S25 Ultra), 12.3 (S25) W/m²K | inferred | from 11 and the reviews' temperature grids and sizes | 2025 | h = sustained W / (area x mean rise). Areas 0.0266, 0.0292, 0.0238 m² from 158.2 x 75.6 x 5.8, 162.8 x 77.6 x 8.2, 146.9 x 70.5 x 7.2 mm. Temperatures and runtimes come from different runs |
| power-budget-17 | Fold 7 budget by heat balance (h x area x 13.2 K) | Folded (0.0272 m²): 3.0 to 4.4 W. Unfolded (0.0479 m²): 5.3 to 7.8 W | inferred | from 16 and notes/device-fold7-thermal-envelope.md (claims 02, 10) | - | Notebookcheck does not say whether its grid was taken folded or unfolded; the grid is mirror-symmetric front to back, which fits an unfolded 4.2 mm plate |
| power-budget-18 | Fold 7 budget by scaling the hot spot from claim 03 | 4.9 to 6.5 K per W at the back hot spot; so 3.2 to 4.2 W at 22 °C and 2.7 to 3.6 W at 25 °C for a 42.5 °C ceiling | inferred | from 03 and notes/device-fold7-thermal-envelope.md (claim 10) | - | One match per game, so probably not steady state (true K per W would be higher, budget lower); posture unknown |
| power-budget-19 | Fold 7 budget by its stress-test floor against the S25 family | Wild Life floor 66.8 fps against 76.0 (S25 Ultra) and 76.2 (S25); Steel Nomad Light 10.3 against 10.0. Sustained power 77 to 100% of theirs, so 3.7 to 5.2 W | inferred | from 11, 12, 30 and notes/device-fold7-thermal-envelope.md (claims 09, 22) | - | Assumes the same efficiency curve and the square law of claim 30 |
| power-budget-20 | Estimated steady-state budget of a bare Fold 7 at 22 °C | Unfolded, inner screen: about 4.5 W (3.5 to 6 W). Folded, cover screen: about 3.5 W (2.7 to 4.4 W). Whole-phone battery power, moderate brightness, not charging. About -5% per °C of room above 22 °C | inferred | from 03, 06, 11, 17, 18, 19, 24 | - | No measurement exists. The folded/unfolded split is the largest unknown |
| power-budget-21 | Qualcomm and Stanford engineers' figure of merit for phones | 138 x 70 mm phone, 45 °C skin limit: 2.2 W at spreading 0.5, 3.5 W at 0.8, 3.8 W at perfect spreading; 0.16 W per °C of skin temperature; commercial phones measured 0.5 to 0.62; steady state taken after 40 minutes | read-in-source-or-docs | https://www.electronics-cooling.com/2015/11/a-figure-of-merit-for-smart-phone-thermal-management/ | 2015-11-30 | Simulation and infrared measurement; the ambient temperature is not stated in the passages read |
| power-budget-22 | Academic statement of the passive limit | 100 x 80 x 20 mm device, 15 °C allowed rise (45 °C in a 30 °C room), 8 W/m²K: about 2 W; about 1 W for smaller phones; a fan raised the allowable power from 1.2 to 1.9 W | read-in-source-or-docs | https://researchrepository.ul.ie/server/api/core/bitstreams/3cd61860-5003-47f0-aea4-22f614007923/content | accepted manuscript, undated in the copy read | University of Limerick, "Active Cooling Of A Mobile Phone Handset" |
| power-budget-23 | Simulation of a generic phone held at a uniform 45 °C | Total heat loss 3.88 W, "the maximum possible power dissipation"; the stock model had spreading 0.764 at 1.57 W | read-in-source-or-docs | https://blogs.sw.siemens.com/simcenter/touch-temperature-part-2-coefficient-of-thermal-spreading-electronics/ | 2020-05-22 | Simcenter Flotherm; ambient not stated in the passage read |
| power-budget-24 | Scaling rule applied to the Fold 7 | Budget = h x area x spreading x (hot-spot ceiling - room). Scaling 21 by area: perfect spreading 4.6 W folded, 8.0 W unfolded; at the Fold 7's 0.64: 2.9 W folded, 5.1 W unfolded. One °C of room or of ceiling is worth about 5% | inferred | from 15, 21 | - | Assumes the 3.8 W of claim 21 is for a 20 K rise (implied h 8.4 W/m²K). The unfolded figure needs heat to cross the hinge |
| power-budget-25 | Mobile games at a 60 fps limit on a Galaxy S25 Ultra | Genshin Impact 59.9 fps, 5.9 W, 43 °C; Wuthering Waves 59.2 fps, 7.2 W; Zenless Zone Zero 59 fps, 6.5 W; Honkai: Star Rail 59.2 fps, 5.6 W. RedMagic 10 Pro: 9.1 W and about 7.2 W in the last two | measured-same-soc | https://www.notebookcheck.net/Apple-iPhone-16-Pro-Max-outshines-Galaxy-S25-Ultra-in-gaming-efficiency-and-thermals-with-Wuthering-Waves-and-Genshin-Impact.957565.0.html | 2025-02-06 | Dame Tech's video as reported by Notebookcheck; tool, brightness, duration and room not stated; presumably whole phone |
| power-budget-26 | Xiaomi 15 (regular 8 Elite) pre-launch game figures | Genshin maximum settings 59.9 FPS, "just over 4W", 39 °C; Honor of Kings 119.8 FPS, 3.65 W, 37.9 °C; Honkai: Star Rail 59.8 FPS, 4.53 W | community-report | https://www.gsmarena.com/xiaomi_15_series_ace_gaming_tests_ahead_of_launch_-news-65075.php | 2024-10-25 | Charts shared by the leaker Digital Chat Station; GSMArena calls it "the chip's power consumption"; method not stated |
| power-budget-27 | Geekerwan's Snapdragon 8 Elite power figures | 60 fps at "very high" for 30 minutes: 6.2 W. Geekbench 6 multi-core: 16.5 W. Single-core: Apple A18 Pro 6.6 W, the 8 Elite "almost 5% more" (about 6.9 W) | measured-same-soc | https://www.notebookcheck.net/Snapdragon-8-Elite-crushes-A18-Pro-in-GPU-performance-while-trading-blows-with-Dimensity-9400.906935.0.html ; https://www.notebookcheck.net/Snapdragon-8-Elite-fails-to-match-A18-Pro-in-CPU-efficiency-Dimensity-9400-lags-even-further-behind.906617.0.html | 2024-10-23 | Launch-period test devices; the single-core figure is AiFei's; whether the display is included is not stated |
| power-budget-28 | Frame-rate dependence of a light game (two phones, same chip family) | Honor of Kings 60 FPS at 2.37 W (Fold 7) against 119.8 FPS at 3.65 W (Xiaomi 15): about 1.1 W + 21 mJ per frame. Doubling the frame rate cost +54% | inferred | from 03 and 26 | - | Different phones, screens and labs: indicative only |
| power-budget-29 | No test of one Snapdragon 8 Elite phone at 30 and at 60 fps with watts was found | One anecdote: Xperia 1 III, 100% to 5% in about 3:50 at 30 fps and 3:20 at 60 fps in Genshin | unverified-lead | search summary of a libredd.it mirror of r/SonyXperia (page not opened) | 2021 | Different chip; brightness and sound differed between the runs |
| power-budget-30 | Near the top of the curve, power rises roughly with the square of frame rate | S25 Ultra: Wild Life floor 76.0 of 138.4 fps (55%) for about 5.2 of 15.9 W (33%); exponent 1.9 to 2.1 | inferred | from 08, 11 and Notebookcheck S25 Ultra review (stress test) | 2025-02-28 | Mixes a GPU stress test with a CPU+GPU load run; treat the exponent as about 2 |
| power-budget-31 | Energy available per frame under the budget | Base about 1.2 W. At 4.5 W: 110 mJ at 30 fps, 165 mJ at 20 fps, 82 mJ at 40 fps, 55 mJ at 60 fps. At 3 W: 60 mJ at 30 fps. At 6 W: 160 mJ at 30 fps. Measured costs: Honor of Kings 20 mJ, Genshin 53 to 83 mJ, Wuthering Waves 106 mJ | inferred | from 02, 03, 20, 25, 26 | - | Cost per frame = (power - base) / fps |
| power-budget-32 | An emulator overlay doubled the reported watts | RedMagic 11 Pro Golden Saga, Resident Evil Requiem at 80-90 FPS: 24.1 W peak, not 48.3 W | measured-other-device | https://wccftech.com/snapdragon-8-elite-gen-5-aaa-pc-games-emulation-at-massive-power-draw/ | 2026-04-04 (with update) | Snapdragon 8 Elite Gen 5 (Adreno 840), liquid cooling plus fan; ETA Prime's video; the overlay was GameHub's |
| power-budget-33 | PC games through Winlator on an 8 Elite Gen 5 tablet | Red Dead Redemption 2: about 20 W against just under 40 W on a ROG Xbox Ally X; GTA 5 at 720p "Very High" mostly above 70 FPS; tablet above 100 °C and throttling by the end | measured-other-device | https://basic-tutorials.com/news/snapdragon-8-elite-gen-5-beats-ryzen-ai-z2-extreme-in-gaming-test-with-only-half-the-power-consumption/ | 2026-07-20 | REDMAGIC Astra 2, 9.06-inch, vapour chamber; Dame Tech's video as reported; not this chip |
| power-budget-34 | A saturated prime core alone exceeds the Fold 7's whole budget | About 6.6 to 6.9 W single-core against a 4.5 W budget; all cores 16.5 W | inferred | from 20, 27 ; GTA V main-thread load from notes/gtav-measurements.md | - | So uncapped, CPU-bound GTA V must throttle. At a 30 cap the main thread needs roughly 60% of the work, which by the square law is roughly a third of the power: the capped game sits near the edge of the budget, not safely inside it |
| power-budget-35 | A GPU-saturated Ocarina scene cannot hold 30 fps on a bare Fold 7 | GPU flat out is 14 to 16 W whole-phone on this chip; the budget is about 4.5 W; at the budget the GPU delivers roughly half its cold frame rate | inferred | from 08, 20, 30 ; Ocarina GPU load from notes/ocarina-measurements.md | - | A scene that needs 30.0 of 33.3 ms at 1050 MHz when cool falls to the 20 fps step once hot. Holding 30 needs the per-frame GPU cost cut by about half |
| power-budget-36 | The Fold 7's inner screen costs about a third of a watt more than a slab phone's at 150 cd/m² | 1.20 W against 0.85 to 0.88 W in the same Wi-Fi test | inferred | from 02 | - | Includes any difference in idle electronics |
| power-budget-37 | Brightness span of Samsung OLED phones, idle minimum to idle maximum | Fold 6 +0.61 W; S25 Edge +0.60 W; S25 +0.60 W; S25 Ultra +0.36 W | measured-same-soc | Notebookcheck reviews (09, 13) | 2024-2025 | Home-screen content, manual brightness range; game content is usually darker |
| power-budget-38 | 60 Hz against 120 Hz: only pre-LTPO data exists | Galaxy S20 Ultra, black screen, airplane mode: 472 mW at 60 Hz, 656 mW at 120 Hz. Web runtime 14.05 h against 11.33 h (Snapdragon) | measured-other-device | https://www.sammobile.com/news/galaxy-s20-120hz-screen-refresh-rate-taxing-battery-life/ | 2020-03-24 | SamMobile relaying AnandTech. No figure for an LTPO panel or for the Fold 7 was found |
| power-budget-39 | Fold 7 screen facts that bound display power | Inner: 419 cd/m² manual maximum, 703 with "Additional brightness", 1,333 automatic. Cover: 420 / 693 / about 1,348. Refresh modes "Adaptive" and "Standard" (60 Hz); panels can drop to 24 Hz | measured-fold7-other | Notebookcheck Fold 7 review ; GSMArena Fold 7 review page 3 | 2025-08-21 ; 2025 | GSMArena measured 707 nits manual and 1,408 nits automatic on the inner screen |
| power-budget-40 | Kernel definition of the battery readings the kit uses | `current_now`: "Represented in microamps. Negative values are used for discharging batteries"; `voltage_now` in microvolts; both instantaneous, not averaged | read-in-source-or-docs | https://kernel.org/doc/Documentation/ABI/testing/sysfs-class-power | read 2026-12-02 | Linux power-supply ABI |
| power-budget-41 | Android's guidance on fuel-gauge power measurement | Resolution and update rate depend on the gauge chip, sense resistor and driver; use long A/B runs from the same starting charge; absolute accuracy is not guaranteed; a 1-minute window averages the noise | read-in-source-or-docs | https://source.android.com/docs/core/power/device?hl=en | undated, read 2026-12-02 | Examples are Nexus devices (175.8 ms or 3.5 s update period); nothing Samsung-specific |
| power-budget-42 | What the battery service offers over adb | `cmd battery get [-f]` takes `current_now` and `current_average` when a feature flag is on; `dumpsys battery` prints "Charge counter", "voltage" (mV), "temperature", power-source flags, no current; `unplug` is "freezing battery state" only; `suspend_input` exists only on debuggable builds | read-in-source-or-docs | https://android.googlesource.com/platform/frameworks/base/+/master/services/core/java/com/android/server/BatteryService.java | master branch, read 2026-12-02 | AOSP master; whether One UI 9 enables the flag or adds lines is not known |
| power-budget-43 | Samsung phones report battery current in milliamps, not microamps | Galaxy A52s (One UI 4): app showed 0.0 W; Galaxy S21: current "1000x to small" | community-report | https://github.com/dubrowgn/wattz/issues/5 ; https://github.com/home-assistant/android/issues/2846 | 2022-09-17 ; 2022-09-03 | Two user reports; not checked on a Fold 7 or on One UI 9 |
| power-budget-44 | The kit's power figure is the battery's net current, so it is wrong whenever a cable feeds the phone | bench.py reads `/sys/class/power_supply/battery/current_now` and `voltage_now`; `power_watts` takes the absolute value and treats values below 20,000 as mA; the README prefers "USB, not Wi-Fi" | read-in-source-or-docs | kit/f7kit/bench.py (line 56) ; kit/f7kit/thermal.py (lines 91-98) ; kit/README.md (lines 16, 45, 142) | repository, 2026-12-02 | A USB port feeding 2.5 to 7.5 W would be subtracted from the draw; at a charge cap the reading would be near zero |
| power-budget-45 | Battery energy used for all conversions | Samsung cell EB-BS938ABY: 3.88 V, 18.84 Wh, 4,855 mAh. Fold 7 at 4,400 mAh typical: about 17.1 Wh, so 1% is about 0.17 Wh | inferred | https://www.ifixit.com/products/samsung-galaxy-s25-ultra-battery ; Notebookcheck Fold 7 review (4400 mAh) | read 2026-12-02 | The 3.88 V is from an aftermarket listing for the S25 Ultra cell and is assumed for the Fold 7. A rated 4,272 mAh in two cells (2,126 + 2,146) was seen in a search summary only |
| power-budget-46 | Battery-percentage equivalents on a Fold 7 | 3 W: 1.5% per 5 min. 4 W: 2.0%. 4.5 W: 2.2% (13% per 30 min). 5 W: 2.4%. 6 W: 2.9% (18% per 30 min). 8 W: 3.9%. 10 W: 4.9% | inferred | from 45 | - | New battery; an aged battery drains faster for the same watts |
| power-budget-47 | Time until throttling for a load above the budget (first-order model) | Time constant about 400 s. Load 1.05x budget: about 20 min; 1.1x: 16 min; 1.25x: 11 min; 1.5x: 7 min; 2x: 5 min; 3.5x: 2 min | inferred | from 20 and notes/device-fold7-thermal-envelope.md (claims 21, 28) | - | Assumes heat capacity about 190 J/K (215 g at 0.9 J/gK, my assumption) and h x area 0.48 W/K. The 3.5x case matches the published stress tests |
| power-budget-48 | Rule for the first five minutes of a capped run | Mean `power_w` over minutes 2 to 5, unplugged: at or below 0.9 x budget holds; 0.9 to 1.25 x is marginal; above 1.25 x throttles within about 10 minutes. Defaults: 4.0 and 5.6 W unfolded, 3.2 and 4.4 W folded, at 22 °C | inferred | from 20, 44, 46, 47 | - | Calibrate the budget from the owner's own throttled run (minutes 20 to 30). Second check: about twice the temperature rise seen in the first 5 minutes is the eventual rise |

## Verbatim quotes

- Notebookcheck, Galaxy S25: "Since the Galaxy phone overheated in the Burnout benchmark, we ran the load test under simplified conditions (CPU only)."
- Notebookcheck, Galaxy S25 Ultra: "the Galaxy S25 Ultra is more power-hungry under load than its competitors with a Snapdragon 8 Elite".
- Notebookcheck, Galaxy S25 Edge: "The smartphone is quite energy-efficient, although it can be quite demanding under load."
- Notebookcheck, Galaxy Z Fold 6: "In our practical WLAN battery test, which we carried out at an adjusted display brightness of 150 cd/m²".
- MyDrivers, Fold 7: "使用Perfdog的WiFi模式进行测试"; "游戏的平均功耗为2.37W左右"; "游戏的平均功耗为3.36W"; "机身背面最高温度为41.3摄氏度".
- 163.com, Fold 7: "30分钟游戏的平均帧率仍稳定在59.9帧，机身温度控制在了39℃".
- Notebookcheck on Dame Tech: "the iPhone 16 Pro Max consumed 6.3 watts of power - mere 0.4 watts more than the S25 Ultra's 5.9 watts".
- Notebookcheck on the same test: "there may be discrepancies in the power consumption measurement methods between the two platforms".
- GSMArena, Xiaomi 15: "the chip's power consumption topped out at just over 4W, and it reached a maximum temperature of just 39°C".
- Notebookcheck on Geekerwan: "maintain around 60 FPS FPS at 'very high' settings over a 30-minute gaming session, with a power consumption of 6.2 and 6.0 watts".
- Electronics Cooling (Qualcomm, Stanford): "For that specific device platform, the maximum power using an ideal CTS is limited to 3.8W."
- Electronics Cooling: "every 1°C skin temperature difference leads to 0.16 W change in power".
- University of Limerick: "limit the power dissipation within a mobile phone to between 1-2 W depending on size".
- Siemens: "The total heat loss from the phone under these conditions is 3.88W."
- Wccftech: "GameHub, was reporting a faulty reading that doubled the displayed wattage."
- Linux kernel ABI: "Negative values are used for discharging batteries, positive values for charging batteries".
- Android Open Source Project: "Even with identical test environments, measurements are not guaranteed to be of high absolute accuracy."
- AOSP BatteryService help text: "Force battery unplugged, freezing battery state."
- SamMobile: "the baseline power draw in the 60Hz mode was 472mW, and the power draw in the 120Hz mode was 656mW".
- Kit README: "the connection (USB, not Wi-Fi)".

## Measurement tables

### A. Measured watts (and watts derived from measured runtimes)

| Device | Chip | Workload | Frame rate | Power | Scope | Temperature, room | Source, date |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Galaxy Z Fold 7 | 8 Elite for Galaxy | Honor of Kings, one match | 60 FPS | 2.37 W | whole phone (PerfDog, unplugged) | back 40.3 °C, room 25 °C | MyDrivers, 2025-07-22 |
| Galaxy Z Fold 7 | 8 Elite for Galaxy | Peacekeeper Elite, 90 fps mode | 89.8 FPS | 3.36 W | whole phone | back 41.3 °C, room 25 °C | MyDrivers, 2025-07-22 |
| Galaxy Z Fold 7 | 8 Elite for Galaxy | "30 minute gaming (light)" | not given | about 2.4 W (7% in 30 min) | whole phone, derived | not given | repository note device-fold7-thermal-envelope.md, claim 36 (Trusted Reviews, 2025-07-17) |
| Galaxy Z Fold 7 | 8 Elite for Galaxy | Mixed battery tool, inner screen, 300 nit | - | 2.32 W derived | whole phone | - | MyDrivers, 2025-07-22 |
| Galaxy Z Fold 7 | 8 Elite for Galaxy | Mixed battery tool, cover screen, 300 nit | - | 1.89 W derived | whole phone | - | MyDrivers, 2025-07-22 |
| Galaxy Z Fold 7 | 8 Elite for Galaxy | Wi-Fi web surfing, 150 cd/m² | - | 1.20 W derived | whole phone | - | Notebookcheck, 2025-08-21 |
| Galaxy Z Fold 7 | 8 Elite for Galaxy | Genshin Impact, high, 60 fps, 30 min | 59.9 fps | not published | - | 39 °C, room 29 °C | 163.com, 2025-07-22 |
| Galaxy S25 Ultra | 8 Elite for Galaxy | Load average / maximum | - | 13.81 / 16.69 W | whole phone (external meter) | hottest 43.5 °C, room 20.9 °C | Notebookcheck, 2025-02-28 |
| Galaxy S25 Ultra | 8 Elite for Galaxy | GFXBench Aztec Normal offscreen | - | 15.9 W (12.7-16.6) | whole phone, 150 cd/m² | - | Notebookcheck, 2025-02-28 |
| Galaxy S25 Ultra | 8 Elite for Galaxy | Maximum-load battery run, 3 h 43 min | - | 5.2 W derived | whole phone, maximum brightness | - | Notebookcheck, 2025-02-28 |
| Galaxy S25 Ultra | 8 Elite for Galaxy | Genshin / Honkai: Star Rail / Zenless Zone Zero / Wuthering Waves | 59-60 fps | 5.9 / 5.6 / 6.5 / 7.2 W | presumably whole phone | 43 °C in Genshin | Notebookcheck on Dame Tech, 2025-02-06 |
| Galaxy S25 Edge | 8 Elite for Galaxy | Load average / maximum | - | 14.72 / 16.57 W | whole phone | hottest 44.9 °C, room 22 °C | Notebookcheck, 2025-06-24 |
| Galaxy S25 Edge | 8 Elite for Galaxy | Maximum-load battery run, 3 h 37 min | - | 4.2 W derived | whole phone, maximum brightness | - | Notebookcheck, 2025-06-24 |
| Galaxy S25 | 8 Elite for Galaxy | Load average / maximum | - | 13.33 / 16.38 W | whole phone | hottest 43.3 °C, room 22 °C | Notebookcheck, 2025-03-28 |
| Galaxy S25 | 8 Elite for Galaxy | CPU-only load battery run, 3 h 02 min | - | 5.1 W derived | whole phone, maximum brightness | - | Notebookcheck, 2025-03-28 |
| Galaxy Z Fold 6 | 8 Gen 3 for Galaxy | Load average / maximum | - | 13.57 / 16.03 W | whole phone | hottest 51 °C, room 22 °C | Notebookcheck, 2024-08-19 |
| Xiaomi 15 | 8 Elite | Load average / maximum; Aztec | - | 8.91 / 9.3 W; 9.27 W | whole phone | - | Notebookcheck S25 review, 2025-03-28 |
| Xiaomi 15 | 8 Elite | Genshin / Honor of Kings / Honkai: Star Rail | 59.9 / 119.8 / 59.8 FPS | just over 4 / 3.65 / 4.53 W | "chip's power" (leak) | 39 °C / 37.9 °C | GSMArena, 2024-10-25 |
| Honor Magic7 Pro | 8 Elite | Load average / maximum; Aztec | - | 11.03 / 11.68 W; 11.4 W | whole phone | - | Notebookcheck S25 Ultra review, 2025-02-28 |
| 8 Elite test device | 8 Elite | 60 fps "very high", 30 min | about 60 | 6.2 W | not stated | - | Notebookcheck on Geekerwan, 2024-10-23 |
| 8 Elite test device | 8 Elite | Geekbench 6 multi-core / single-core | - | 16.5 W / about 6.9 W | not stated | - | Notebookcheck on Geekerwan and AiFei, 2024-10-23 |
| RedMagic 10 Pro | 8 Elite, fan | Wuthering Waves / Honkai: Star Rail | 59 fps 1% low / 60.2 fps | 9.1 / about 7.2 W | presumably whole phone | - | Notebookcheck on Dame Tech, 2025-02-06 |
| RedMagic 11 Pro Golden Saga | 8 Elite Gen 5, liquid + fan | Resident Evil Requiem via GameHub | 80-90 FPS | 24.1 W peak (overlay showed 48.3 W) | overlay, corrected | - | Wccftech, 2026-04-04 |
| REDMAGIC Astra 2 tablet | 8 Elite Gen 5 | Red Dead Redemption 2 via Winlator | similar to Ally X | about 20 W | not stated | above 100 °C internal | basic-tutorials on Dame Tech, 2026-07-20 |
| AYN Odin 3 | 8 Elite, fan | AnTuTu loop, High Performance | - | about 12.8 W derived | whole device | about 38 °C | repository note device-fold7-thermal-envelope.md, claim 27 |
| Galaxy S23 series | 8 Gen 2 for Galaxy | A game with bypass charging on | - | 6 W at the charger | whole phone | - | repository note device-cooling-charging.md, claim 32 (PCMag, 2023-02-08) |

### B. Heat balance from Notebookcheck's surface grids (inferred)

| Phone | Size (mm) | Area (m²) | Room (°C) | Mean surface (°C) | Hottest (°C) | Mean rise (K) | Spreading | Sustained W | Implied h (W/m²K) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S25 Ultra | 162.8 x 77.6 x 8.2 | 0.0292 | 20.9 | 39.2 | 43.5 | 18.3 | 0.81 | 5.2 | 9.8 |
| S25 Edge | 158.2 x 75.6 x 5.8 | 0.0266 | 22 | 40.75 | 44.9 | 18.75 | 0.82 | 4.2 | 8.4 |
| S25 | 146.9 x 70.5 x 7.2 | 0.0238 | 22 | 39.4 | 43.3 | 17.4 | 0.82 | 5.1 (CPU only) | 12.3 |
| Fold 6 | - | - | 22 | 43.55 | 51.0 | 21.55 | 0.74 | not derived | - |
| Fold 7 folded | 158.4 x 72.8 x 8.9 | 0.0272 | 22 | 35.2 | 42.5 | 13.2 | 0.64 | 3.0 to 4.4 (predicted) | 8.4 to 12.3 assumed |
| Fold 7 unfolded | 158.4 x 143.2 x 4.2 | 0.0479 | 22 | 35.2 | 42.5 | 13.2 | 0.64 | 5.3 to 7.8 (predicted) | 8.4 to 12.3 assumed |

Fold 7 grid (Notebookcheck, 22 °C room), front: 42.1 / 41.5 / 36.9, 37.9 / 35.3 / 33.1, 29.4 / 29.4 / 29.9 °C; back: 35.8 / 39.9 / 42.5, 34.2 / 35.3 / 40.8, 30.0 / 29.6 / 29.5 °C. Column means on the front are 14.5, 13.4 and 11.3 K above the room: the far column is warm, not cold.

### C. Energy per frame (inferred)

Cost per frame = (power - base) / frame rate. Base taken as 1.2 W on the Fold 7 and 0.9 W on slab phones (claims 02, 09).

| Workload | Device | Power (W) | fps | mJ per frame |
| --- | --- | --- | --- | --- |
| Honor of Kings | Fold 7 | 2.37 | 60 | 20 |
| Peacekeeper Elite, smooth | Fold 7 | 3.36 | 89.8 | 24 |
| Honor of Kings | Xiaomi 15 | 3.65 | 119.8 | 23 |
| Genshin Impact, maximum | Xiaomi 15 | about 4.05 | 59.9 | 53 |
| Honkai: Star Rail | S25 Ultra | 5.6 | 59.2 | 79 |
| Genshin Impact | S25 Ultra | 5.9 | 59.9 | 83 |
| Zenless Zone Zero | S25 Ultra | 6.5 | 59 | 95 |
| Wuthering Waves | S25 Ultra | 7.2 | 59.2 | 106 |
| Wuthering Waves | RedMagic 10 Pro (fan) | 9.1 | 59 | 139 |

| Budget (W) | 20 fps | 30 fps | 40 fps | 60 fps |
| --- | --- | --- | --- | --- |
| 3.0 | 90 mJ | 60 mJ | 45 mJ | 30 mJ |
| 4.5 | 165 mJ | 110 mJ | 82 mJ | 55 mJ |
| 6.0 | 240 mJ | 160 mJ | 120 mJ | 80 mJ |

Consistency check with what is already known about the Fold 7: Genshin at 60 fps (53 to 83 mJ per frame elsewhere) held for 30 minutes (claim 06), while Wuthering Waves at 60 fps on maximum settings (106 mJ per frame on the S25 Ultra) showed "throttling and slowdowns" on a Fold 7 (repository note device-fold7-thermal-envelope.md, claim 35). A 60 fps allowance of about 55 to 80 mJ per frame, which is a 4.5 to 6 W budget, sits between the two.

### D. Display share (measured and derived)

| Item | Value | Source |
| --- | --- | --- |
| Fold 7 inner screen against slab phones, web at 150 cd/m² | 1.20 W against 0.85 to 0.88 W, about +0.33 W | Notebookcheck runtimes, derived |
| Fold 7 inner against cover, mixed load at 300 nit | 2.32 W against 1.89 W, +0.43 W | MyDrivers runtimes, derived |
| Fold 7 inner against cover, GSMArena composite | 1.46 W against 1.32 W, +0.14 W | GSMArena scores, derived |
| Idle minimum to idle maximum brightness | Fold 6 +0.61 W; S25 Edge +0.60 W; S25 +0.60 W; S25 Ultra +0.36 W | Notebookcheck, measured |
| Fold 6 inner screen, idle at 150 cd/m² against minimum | 0.932 W against 0.83 W, +0.10 W | Notebookcheck, measured |
| 60 Hz against 120 Hz, Galaxy S20 Ultra (pre-LTPO), black screen | 472 mW against 656 mW, +184 mW | SamMobile relaying AnandTech, 2020 |

### E. Battery percentage as a watt meter on the Fold 7 (inferred, 17.1 Wh)

| Average power | Drop per 5 min | Drop per 30 min |
| --- | --- | --- |
| 3 W | 1.5% | 8.8% |
| 4 W | 2.0% | 11.7% |
| 4.5 W | 2.2% | 13.2% |
| 5 W | 2.4% | 14.6% |
| 6 W | 2.9% | 17.6% |
| 8 W | 3.9% | 23.4% |
| 10 W | 4.9% | 29.3% |

## Estimated steady-state budget for a bare Fold 7 at 22 °C (inferred)

"Budget" means the whole-phone battery power at which the phone sits at its temperature ceiling without throttling further. It includes the screen.

| Method | Working | Result |
| --- | --- | --- |
| A. Heat balance | h (8.4 to 12.3 W/m²K, back-calculated from the S25 family's sustained watts and surface temperatures) x area x the Fold 7's measured 13.2 K mean rise | Folded 3.0 to 4.4 W; unfolded 5.3 to 7.8 W |
| B. Hot-spot scaling | MyDrivers: 15.3 K at 2.37 W and 16.3 K at 3.36 W, so 4.9 to 6.5 K per W; ceiling 42.5 °C | 3.2 to 4.2 W at 22 °C; 2.7 to 3.6 W at 25 °C |
| C. Floor parity | Fold 7 stress-test floor is 88 to 103% of the S25 Ultra's; power goes about with the square; S25 family sustains 4.2 to 5.2 W | 3.7 to 5.2 W |
| D. Qualcomm figure scaled | 3.8 W for a 0.0227 m² phone with perfect spreading; scale by area and by the Fold 7's spreading of 0.64 | Folded 2.9 W; unfolded 5.1 W |
| Lower bounds measured on a Fold 7 | 3.36 W for one match at 25 °C with no frame loss; Genshin at 60 fps for 30 minutes at 29 °C | at least about 3.4 W |

Estimate: unfolded on the inner screen about 4.5 W (3.5 to 6 W); folded on the cover screen about 3.5 W (2.7 to 4.4 W). If the posture is not controlled, 3 to 6 W. The folded and unfolded figures differ because the folded phone has 57% of the area; whether the unfolded phone really uses the second half is the open point (Notebookcheck's grid suggests it partly does, a thermal camera in the first minutes of a stress test suggested it does not).

Sensitivities (inferred): the ceiling is about 20.5 K above a 22 °C room, so each °C of room temperature, or each °C of ceiling, is worth about 5%. Maximum manual brightness costs about 0.5 W more than a moderate setting, which is about 10% of the budget. The inner screen costs 0.3 to 0.45 W more than the cover screen.

## Rule for the first five minutes of a capped run (inferred)

1. Unplug. Run the kit over wireless debugging for any run whose watts matter. Over USB `power_w` is the battery's net current, not the phone's draw, and the cable adds charging heat.
2. Skip the first minute (loading, shader and translation warm-up). Take the mean `power_w` over minutes 2 to 5 in ordinary gameplay. Call it P.
3. Compare P with the budget B. Defaults at 22 °C: B = 4.5 W unfolded, 3.5 W folded; subtract 5% per °C of warmer room.
   - P at or below 0.9 x B (4.0 W unfolded, 3.2 W folded): expected to hold for 30 minutes.
   - P between 0.9 and 1.25 x B (4.0 to 5.6 W unfolded, 3.2 to 4.4 W folded): marginal; the model puts the first throttle step between minute 11 and minute 20 or later.
   - P above 1.25 x B (5.6 W unfolded, 4.4 W folded): expect throttling within about 10 minutes; above 2 x B within about 5 minutes.
4. Cross-check the watts with the battery percentage, because overlays and gauges can be wrong by a factor of two and the Fold 7 has two cells: about 2% per 5 minutes is 4 W, 3% is 6 W. If the kit's watts and the percentage disagree by a factor near two, trust the percentage.
5. Second check without watts: the shell covers roughly half of its eventual temperature rise in the first 5 minutes (time constant about 400 s, range 300 to 500 s gives 45 to 63%). If the start temperature plus about twice the 5-minute rise is above the ceiling the phone has shown before, the run will not hold.
6. Calibrate once: run a deliberately heavy, uncapped scene for 25 minutes, unplugged, in the usual posture and room. The mean `power_w` over minutes 20 to 30 is the phone's own B for that posture and room. Use that instead of the defaults.
7. Compute the cost per frame, (P - base) / fps, with base measured on the game's pause screen at the same brightness. The allowance at a 30 fps cap is (B - base) / 30, about 110 mJ at the default.

## Levers

| Lever | How to apply it on a Fold 7 | Expected effect on a 30 fps floor | Grade | Risk |
| --- | --- | --- | --- | --- |
| Measure unplugged | Wireless debugging (`adb pair`, `adb connect`); cable out before the run | Makes `power_w` mean the phone's draw; removes charging heat | read-in-source-or-docs | The kit's README warns of frame-window overruns over Wi-Fi |
| Calibrate the phone's own budget | 25-minute uncapped heavy run; average minutes 20 to 30 | Replaces a 3 to 6 W guess with a number good to a few percent | inferred | Depends on room and posture; repeat when either changes |
| Fit the capped draw under the budget | Keep the 30 cap; cut per-frame cost (render scale for Ocarina; CPU-side options for GTA V) until minutes 2 to 5 average 0.9 x B or less | The cap then holds for the session instead of decaying after 10 to 20 minutes | inferred | Needs one or two trial runs per game |
| Play unfolded | Inner screen, phone open, back uncovered | About +1 W of budget against folded, less 0.3 to 0.45 W for the larger screen | inferred | No folded-against-unfolded measurement exists |
| Lower brightness | Manual brightness near 150 to 200 nit; "Additional brightness" off | Frees about 0.4 to 0.5 W, about 10% of the budget | inferred | Visibility |
| 60 Hz panel mode for a 30 fps game | Settings > Display > Motion smoothness > Standard (setting name as in repository note cross-pacing-measurement.md) | At most about 0.2 W (pre-LTPO data only) | measured-other-device | Unmeasured on this panel. At 60 Hz only 60, 30, 20 and 15 fps divide evenly; a 40 cap judders (same repository note) |
| Cooler room or moving air | Room at 20 °C instead of 25 °C; a desk fan across the back | +5% per °C; moving air raises the surface coefficient well above the still-air 8 to 12 W/m²K | inferred | Fan effect unmeasured on a Fold 7 |
| Spread the hot spot | Clip-on cooler or a metal plate on the camera half; no thick case | Spreading 0.64 toward 0.8 would add about 25% | inferred | No cooler measurement on a Fold 7; clamp pressure on a 4.2 mm half |
| Keep the chip off its top clocks | Frame cap at all times, including menus and loading; per-game clock limits where offered | Power goes with about the square of frame rate, so bursts above the cap spend the heat budget for nothing | inferred | A clock limit that is too low breaks the 30 fps floor |
| Do not trust overlay watts | Cross-check any HUD or kit figure against the battery percentage | Avoids tuning against a number that is off by two | measured-other-device | None |

## Contradictions with the earlier reports

1. Repository note gtav-measurements.md, claim 16, records the RedMagic 11 Pro at "40 W (45 W peak)" in Red Dead Redemption 2 and calls it not sustainable. Wccftech's update on the same ETA Prime video says GameHub's overlay doubled the wattage (24.1 W, not 48.3 W). The 40 W is therefore probably about 20 W; a separate test of the same chip measured about 20 W in that game.
2. Repository note device-fold7-thermal-envelope.md (summary item 6 and claim 33) treats the unfolded figure of 5.1 to 7.6 W as "not reached because the heat does not cross the hinge" and works with 2.4 to 4.3 W. Notebookcheck's steady-state grid shows the far column 11.3 K above the room against 14.5 K for the hot column, so at steady state heat does reach the other half if that grid was taken unfolded. The estimate here is higher for the unfolded phone (about 4.5 W) and similar for the folded one (about 3.5 W). This refines rather than overturns the earlier figure.
3. The same note's "3 to 4 W budget" (levers table) is confirmed in order of magnitude and now rests on measured same-chip data (4.2 to 5.2 W sustained on the S25 family) instead of a textbook coefficient alone.
4. The same note's rule that a 30 fps cap needs 58 to 66 fps uncapped when cold is confirmed from the watt side: sustained power is 25 to 31% of peak and power goes about with the square of frame rate, which gives 50 to 56% of the cold frame rate.
5. Repository note device-cooling-charging.md, claim 44 (the kit's `power_w` cannot tell charging from discharging) is confirmed against the kernel and Android documentation.
6. The study digest says the kit's power reading lets the owner judge a setup in the first minutes. That holds only for unplugged runs; the kit's README steers users to USB.

## Dead ends

- Notebookcheck Fold 7 review: no power-consumption table, no load runtime. Its database page for the chip lists the Fold 7 and the Z TriFold, but the values did not render.
- Burnout Benchmark watts for a Fold 7, S25 or S25 Ultra: not found. Notebookcheck uses Burnout only as a load generator (Xiaomi 17 Ultra article, 2026-01-28: "around 15 minutes using the burnout benchmark").
- Golden Reviewer results for the Fold 7 or S25 Ultra: none surfaced in three searches.
- DXOMARK: a Fold 7 display test exists; no battery test with discharge currents was found.
- GSMArena's per-activity hours (gaming, video, web) for the Fold 7 are in a widget; the legacy battery table page does not list the phone.
- Pages that could not be read: PhoneArena battery page and Android Authority gaming test (HTTP 403), Reddit and Sohu (robots.txt), socpk.com, developer.android.com BatteryManager and the Samsung developer forum thread on current units (time-outs or no text). The WebFetch tool could not resolve outside hosts in this session.
- One phone at 30 and at 60 fps with watts, Snapdragon 8 Elite: not found.
- Watts for GTA V in GameNative or Winlator on an Adreno 830 device, and for Ocarina in Banana Native on any device: not found.
- 60 Hz against 120 Hz power on the Fold 7 or any LTPO Samsung panel: not found.
- Samsung fuel-gauge update period, and whether `current_now` on a two-cell Fold sums both cells: not documented anywhere read.
- Chinese-language round-ups dated 30 November 2026 that quote Fold 7 game watts are marked as AI-generated and attach the MyDrivers numbers to the wrong games; discarded.
- Anything dated after 30 November 2026 about Fold 7 power, heat or One UI 9 thermal changes: nothing found.

## Open questions

1. What is the owner's Fold 7 budget, folded and unfolded, measured as in rule step 6?
2. Does `/sys/class/power_supply/battery/current_now` on SM-F966U1 with One UI 9 read from adb shell, in mA, and for both cells together? The battery-percentage cross-check answers this in one run.
3. Does `cmd battery get -f current_now` work on One UI 9 (the AOSP flag may be off)?
4. What do GTA V at a 30 cap and Ocarina at 30 fps draw on the Fold 7, in watts and in mJ per frame?
5. Was Notebookcheck's Fold 7 surface grid taken folded or unfolded?
6. What is the Fold 7's peak whole-phone power (16.4 to 16.7 W on the S25 family)?
7. How much does the 60 Hz panel mode save on the Fold 7 during a 30 fps game?
8. How much does moving air or a clip-on cooler raise the budget on this phone?

## Sources

- Notebookcheck, Samsung Galaxy Z Fold7 review, 2025-08-21 (modified 2026-10-05): https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html
- Notebookcheck, Samsung Galaxy S25 Ultra review, 2025-02-28: https://www.notebookcheck.net/Samsung-Galaxy-S25-Ultra-review-The-AI-phone-relies-fully-on-artificial-intelligence-and-small-hardware-upgrades.968346.0.html
- Notebookcheck, Samsung Galaxy S25 Edge review, 2025-06-24: https://www.notebookcheck.net/A-5-8-millimeter-thin-endurance-marvel-Samsung-Galaxy-S25-Edge-smartphone-review.1042425.0.html
- Notebookcheck, Samsung Galaxy S25 review, 2025-03-28: https://www.notebookcheck.net/Samsung-Galaxy-S25-review-The-star-among-compact-smartphones-is-losing-ground.989246.0.html
- Notebookcheck, Samsung Galaxy Z Fold 6 review, 2024-08-19: https://www.notebookcheck.net/Samsung-Galaxy-Z-Fold-6-review-The-dustproof-foldable-smartphone-with-an-S-Pen-gets-throttled.877030.0.html
- Notebookcheck, iPhone 16 Pro Max against Galaxy S25 Ultra in games (Dame Tech), 2025-02-06: https://www.notebookcheck.net/Apple-iPhone-16-Pro-Max-outshines-Galaxy-S25-Ultra-in-gaming-efficiency-and-thermals-with-Wuthering-Waves-and-Genshin-Impact.957565.0.html
- Notebookcheck, Snapdragon 8 Elite GPU (Geekerwan), 2024-10-23: https://www.notebookcheck.net/Snapdragon-8-Elite-crushes-A18-Pro-in-GPU-performance-while-trading-blows-with-Dimensity-9400.906935.0.html
- Notebookcheck, Snapdragon 8 Elite CPU efficiency (Geekerwan, AiFei), 2024-10-23: https://www.notebookcheck.net/Snapdragon-8-Elite-fails-to-match-A18-Pro-in-CPU-efficiency-Dimensity-9400-lags-even-further-behind.906617.0.html
- Notebookcheck, Snapdragon 8 Elite Gen 5 efficiency analysis, 2025-09-25 (17 W for the 8 Elite at full CPU load): https://www.notebookcheck.net/Qualcomm-Snapdragon-8-Elite-Gen-5-vs-Dimensity-9500-and-Apple-A19-Pro-in-efficiency-analysis.1123883.0.html
- Notebookcheck, Xiaomi 17 Ultra after a Burnout load, 2026-01-28: https://www.notebookcheck.net/Xiaomi-17-Ultra-is-way-faster-than-Google-Pixel-10-Pro-despite-throttling.1211760.0.html
- MyDrivers (快科技), Galaxy Z Fold7 review, 2025-07-22: https://m.mydrivers.com/newsview/1063364_all.html (mirror: https://finance.sina.com.cn/roll/2025-07-22/doc-infhiiyu2249980.shtml, not opened)
- 163.com (NetEase), Galaxy Z Fold7 review, 2025-07-22: https://www.163.com/dy/article/K52MUL9G05168I5S.html
- GSMArena, Galaxy Z Fold7 review page 3, undated 2025: https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p3.php
- GSMArena, Xiaomi 15 gaming tests, 2024-10-25: https://www.gsmarena.com/xiaomi_15_series_ace_gaming_tests_ahead_of_launch_-news-65075.php
- Electronics Cooling, "A Figure of Merit for Smart Phone Thermal Management" (Chiriac, Molloy, Anderson, Goodson), 2015-11-30: https://www.electronics-cooling.com/2015/11/a-figure-of-merit-for-smart-phone-thermal-management/
- University of Limerick repository, "Active Cooling Of A Mobile Phone Handset", accepted manuscript: https://researchrepository.ul.ie/server/api/core/bitstreams/3cd61860-5003-47f0-aea4-22f614007923/content
- Siemens Simcenter blog, "Touch Temperature - Part 2: Coefficient of Thermal Spreading", 2020-05-22: https://blogs.sw.siemens.com/simcenter/touch-temperature-part-2-coefficient-of-thermal-spreading-electronics/
- Wccftech, Snapdragon 8 Elite Gen 5 emulation power draw, 2026-04-04 with update: https://wccftech.com/snapdragon-8-elite-gen-5-aaa-pc-games-emulation-at-massive-power-draw/
- basic-tutorials, Snapdragon 8 Elite Gen 5 against Ryzen AI Z2 Extreme, 2026-07-20: https://basic-tutorials.com/news/snapdragon-8-elite-gen-5-beats-ryzen-ai-z2-extreme-in-gaming-test-with-only-half-the-power-consumption/
- SamMobile, Galaxy S20 120 Hz battery cost (AnandTech data), 2020-03-24: https://www.sammobile.com/news/galaxy-s20-120hz-screen-refresh-rate-taxing-battery-life/
- Linux kernel, sysfs-class-power ABI, read 2026-12-02: https://kernel.org/doc/Documentation/ABI/testing/sysfs-class-power
- Android Open Source Project, "Measure device power", read 2026-12-02: https://source.android.com/docs/core/power/device?hl=en
- Android Open Source Project, BatteryService.java (master), read 2026-12-02: https://android.googlesource.com/platform/frameworks/base/+/master/services/core/java/com/android/server/BatteryService.java
- GitHub, wattz issue 5, 2022-09-17: https://github.com/dubrowgn/wattz/issues/5
- GitHub, Home Assistant Android issue 2846, 2022-09-03: https://github.com/home-assistant/android/issues/2846
- iFixit, Galaxy S25 Ultra battery listing (aftermarket), read 2026-12-02: https://www.ifixit.com/products/samsung-galaxy-s25-ultra-battery
- Sina, AI-generated round-up, 2026-11-30 (discarded): https://k.sina.cn/article_7879996026_1d5af327a06801vio3.html
- Repository: kit/f7kit/bench.py, kit/f7kit/thermal.py, kit/README.md
- Repository notes: notes/device-fold7-thermal-envelope.md, device-cooling-charging.md, gtav-measurements.md, ocarina-measurements.md
