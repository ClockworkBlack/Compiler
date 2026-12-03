# Evidence W1: The Fold 7 as hardware

> *Corrected 3 Dec 2026:* 2 statements below were overturned by later work; each is marked where it stands.

One research pass gathered these findings and a second, skeptical pass tried to refute each one against its sources. Where the second pass corrected a finding, the corrected wording is shown and the first wording is dropped.

| ID | Finding | Kind | Applies to | Re-check | What it means for the fix |
|---|---|---|---|---|---|
| W1-1 | The Fold 7 has no vapor chamber: only a graphite sheet and thermal paste, with an air gap between the graphite over the chip and the aluminium mid-frame. Two first-hand teardowns say so (PhoneRepairGuru; JerryRigEverything, read through Gizmochina and Notebookcheck write-ups). Folds up to the Fold 6 had one. The body is 4.2 mm open and 8.9 mm closed (Fold 6: 5.6 and 12.1 mm). | measured | Fold 7 direct | confirmed | Treat heat as a fixed hardware limit: plan on lower power draw and outside cooling, and do not wait for a Samsung update to fix it. |
| W1-2 | Heat sits in the top third. Open, it stays mostly in the camera-side half (Tom's Guide, 10-minute run). Folded, both outer faces reach about 42 °C at the top on the hinge side (Notebookcheck, fold state unstated, inferred folded). Cool the back's top third between camera island and hinge; do not assume the cover-screen half stays cool when folded. | measured | Fold 7 direct | corrected | — |
| W1-3 | From a cool start in a normal room, 20-loop 3DMark stress runs leave the Fold 7 at 45 to 67 % of its first loop: HotHardware 45.4 %, Notebookcheck 51.5 % (129.7 to 66.8 fps, 22 °C room), Tech Advisor 52 %, Android Headlines 55.3 % (5,913 to 3,269), SlashGear 64.3 %, Smartprix 66.9 %. GSMArena: throttling starts 'shortly after the stress tests have started'. | measured | Fold 7 direct | confirmed | Size the build for about half of cool-phone GPU speed: the 30-minute targets must hold in that throttled state. Test scenes after 15 minutes of load, not in the first cool minutes. |
| W1-4 | One reviewer saw Wild Life Extreme stability fall from 52 % to 22 % in warmer (unstated) ambient: one run, measured. A US owner reports early screen dimming in direct sun with the camera on, and Samsung's Thermal Guardian default threshold crossed at 72-75 °F: user report about display limits, not GPU throttling. That the log's GPU cap is 'the same depth' is inferred. | measured | Fold 7 direct | corrected | — |
| W1-5 | Samsung cuts speed long before the phone feels hot. The hottest outside spot in reviews is only 40 to 43.5 °C (Notebookcheck 42.5 °C, Android Headlines 110.1 °F, SlashGear under 104 °F) while speed halves. Tech Advisor: 'the phone has to throttle quickly to keep the temperatures down, and it works'. Samsung's support page cites the skin-burn standard ISO 13732-1 when describing its temperature control. | measured | Fold 7 direct | confirmed | Do not use touch as the gauge. Show and log Android thermal status and headroom, and judge every cooling step by those readings and by the GPU clock, not by how the phone feels. |
| W1-6 | In two labs the Fold 7 sustains about 10-16 % less than the S25 Ultra (Notebookcheck Wild Life average 77.4 against 91 fps; Mobilissimo). It is also the slowest of five 'for Galaxy' phones in one cool Wild Life Extreme run (5575 against an average of 6651). *Corrected 3 Dec 2026 ([Adreno 830 report](../../adreno-830/README.md), section 10.4):* 5,575 is Wild Life Extreme **Unlimited** (average 6,651, +19 %); in Wild Life Extreme Notebookcheck's 12 GB review unit scored 6,126 (average 6,722, +10 %). Still the lowest of the five in both (notes below). Falling to about half is common to this chip in thin phones from several makers, not only Samsung. | measured | Fold 7 direct; S25 figures: same chip (Snapdragon 8 Elite / Adreno 830) | corrected | — |
| W1-7 | Only one folded-against-open measurement exists (Tom's Guide, FLIR One Pro, Solar Bay Extreme, no scores). Folded: cover screen 30 °C at 4 minutes, 35 to 37 °C at 10. Open: inner screen over the chip above 40 °C in about 80 seconds. An open Fold 8 (same graphite design) still fell to 51.4 % in 20 minutes. Whether opening raises sustained speed on the Fold 7 is unmeasured. | measured | Fold 7 direct (the 51.4 % figure is a Fold 8: other) | confirmed | Run our own A/B: same scene for 15 minutes folded and open, logging thermal headroom and GPU clock. Recommend open play only if it holds a higher clock; do not promise it as the fix. |
| W1-8 | Fold 7 owners (UK thread, July to October 2026) report heat and heavy standby drain after the One UI 8.5 July update; the thread's accepted fix is turning off WhatsApp auto backup. Phone Link as a second cause is not verified. Other Galaxy models report the same, so it is a software/background-job problem. Not confirmed on the US model. | user reports | Fold 7 direct (UK/EU units and other Galaxy models; US SM-F966U1 not confirmed) | corrected | — |
| W1-9 | Real games at capped frame rates run cooler than stress tests on this phone. Android Headlines measured a hottest surface of 101.2 °F (38.4 °C) after an hour of Genshin Impact at maximum settings, against 110.1 °F after the 20-minute stress test. Smartprix reports 37 to 39 °C in BGMI. A UK owner reports an hour on a controller without it feeling hot. | measured | Fold 7 direct | confirmed | Aim the build at a moderate, steady load like those games: drop the held-maximum GPU clock, spread or delay pipeline prewarm, keep the 30 fps cap. Then prove it with a logged 30-minute run. |
| W1-10 | Samsung publishes no trip temperature for phones. Its US support page gives only the ambient range ('between 32 and 95 degrees Fahrenheit') and the order of events: a warning, then 'the screen may get dimmer, the device may slow down, charging may pause, and apps will be automatically closed', then power-off. The only figure in degrees on the page (113 °F) is for watches. | documented | Samsung One UI general | confirmed | Use Android's thermal status as the stop line: at status 3 (severe) or above, pause and cool, because Samsung's next steps are closing apps and stopping charging. Keep the room well under 35 °C. |
| W1-11 | Samsung's log for the US carrier Fold 7 (SM-F966U) shows Android 17 / One UI 9 since 7 October 2026 and no note naming heat. Whether the unlocked SM-F966U1 has been offered it is unverified, so 'the test phone is one OS version behind' is unverified. Whether that update changes the GPU driver or thermal limits is unknown. | documented | Fold 7 direct (US carrier SM-F966U; Samsung's page for the unlocked SM-F966U1 could not be read) | corrected | — |
| W1-12 | The chip's half of the phone also holds battery cell 1, the USB-C port and the wireless-charging coil (iFixit teardown coverage; Samsung: 'fold the device and place the device's back on the center of the wireless charger'). The second cell is in the cover-screen half. Charging of either kind adds heat to the hot half; Samsung lists 'using demanding apps while fast charging' as a heat cause. | documented | Fold 7 direct | confirmed | Do not charge while playing, wired or wireless, and do not start right after a charge. If a magnetic cooler is used it must be cooling-only, not one that also charges. |

## Sources and re-check notes

**W1-1**

- https://www.phonerepairguru.com/news/samsung-galaxy-z-fold-7-teardown-amp-eu-repairability-score-is-it-really-a-c (2025-07-30): "Samsung removed the vapor chamber cooling system. There's only graphite film and a small thermal pad."
- https://www.gizmochina.com/2025/09/04/galaxy-z-fold-7-teardown-a-look-at-the-titanium-support-structure-under-the-display/ (2025-09-04): "a clear air gap between the aluminum mid-frame and the graphite cooling pad over the processor"
- https://www.notebookcheck.net/Vlogger-sets-fire-to-Samsung-Galaxy-Z-Fold7-to-prove-a-titanium-plated-point.1102808.0.html (2025-09-02): "an air-gap found between the device's anodized aluminum mid-frame and the graphite on the processor"
- https://www.sammobile.com/news/does-galaxy-z-fold-8-ultra-use-vapor-chamber-cooling/ (2026-08-05): "switched to graphite sheets with the Galaxy Z Fold 7, most likely to make the device thinner"
- https://news.samsung.com/uk/samsung-galaxy-z-fold7-raising-the-bar-for-smartphones (2025-07-09): "8.9 mm thick when folded and 4.2 mm thick when unfolded"
- Re-check (confirmed): Seen: PhoneRepairGuru (2025-07-30, first-hand) "Samsung removed the vapor chamber cooling system. There's only graphite film and a small thermal pad."; Gizmochina on the JerryRigEverything video (2025-09-04) "clear air gap between the aluminum mid-frame and the graphite cooling pad over the processor"; SamMobile (2026-08-05). Notebookcheck: "4.2 mm ... unfolded ... 8.9 mm ... folded" (Fold6 5.6 / 12.1). The JRE air gap is second-hand (video not watched). Smartprix's "split vapor chamber" is an unsourced outlier.
  - https://www.phonerepairguru.com/news/samsung-galaxy-z-fold-7-teardown-amp-eu-repairability-score-is-it-really-a-c
  - https://www.gizmochina.com/2025/09/04/galaxy-z-fold-7-teardown-a-look-at-the-titanium-support-structure-under-the-display/
  - https://www.sammobile.com/news/does-galaxy-z-fold-8-ultra-use-vapor-chamber-cooling/
  - https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html

**W1-2**

- https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened (2026-08-04): "heat bloomed out of both phones in the top right — right where the camera bar is"; "with minimal transference over to the left half"; "the heat struggled to bypass the hinge"
- https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html (2025-08-21): "Maximum: 42.5 °C = 109 F"; "Room Temperature 22 °C = 72 F / Fluke t3000FC (calibrated) & Voltcraft IR-260"
- https://www.androidheadlines.com/samsung-galaxy-z-fold-7-review (2025-07-22): "the section near the camera usually is the hottest, as that is where the chipset is"
- https://www.slashgear.com/1927653/samsung-galaxy-z-fold-7-review-foldable-smartphone-features-price-release/ (2025-07-31): "heating is localized to the area near the camera lens"
- Re-check (corrected): Quotes are exact (Tom's Guide 2026-08-04; Notebookcheck grid, 22 °C room). But Tom's Guide also says heat ends "slowly spreading out over both halves". Notebookcheck does not state the fold state; its 42.1 °C "upper side" is the cover screen if folded, so the other half heats through the stack. Hottest back cell is hinge-side top (42.5 °C); camera-island corner is 35.8 °C.
  - https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened
  - https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html

**W1-3**

- https://hothardware.com/reviews/samsung-galaxy-z-fold7-review?page=2 (2025-08-04, archive copy 2026-11-06): "dropped to 45.4% of its initial score after 20 iterations"
- https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html (2025-08-21): "Wild Life Stress Test Stability: Ø77.4 (66.8-129.7)"; table value "51.5 %"
- https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html (2025-07-25): "the Z Fold 7 scored just 52% for stability"
- https://www.androidheadlines.com/samsung-galaxy-z-fold-7-review (2025-07-22): "the Best Loop was 5,913 with a Lowest Loop of 3,269 and that brought us a Stability percentage of 55.3%"
- https://www.slashgear.com/1927653/samsung-galaxy-z-fold-7-review-foldable-smartphone-features-price-release/ (2025-07-31): "returned a stability score of 64.3%"
- https://www.smartprix.com/bytes/samsung-galaxy-z-fold7-long-term-review/ (2026-03-29): "Best Loop: 5469; Lowest Loop: 3657; Stability: 66.9%"
- https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p4.php (July 2025): "the CPU and GPU start to throttle shortly after the stress tests have started"
- Re-check (confirmed): All six figures seen on the pages: HotHardware 45.4 % (Wild Life unlimited stress), Notebookcheck 51.5 % "Ø77.4 (66.8-129.7)", Tech Advisor 52 %, Android Headlines 5,913/3,269 = 55.3 %, SlashGear 64.3 %, Smartprix 5469/3657 = 66.9 %; GSMArena quote exact. Extra: Gizmochina 5,952/3,302 (55.5 %). Tests are mixed (Wild Life and Wild Life Extreme); only Notebookcheck states the room. Unseen lead: IGN reportedly saw a drop of "nearly 60%" in Steel Nomad Light, so the floor may be near 40 %.
  - https://hothardware.com/reviews/samsung-galaxy-z-fold7-review?page=2
  - https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html
  - https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html
  - https://www.androidheadlines.com/samsung-galaxy-z-fold-7-review
  - https://www.slashgear.com/1927653/samsung-galaxy-z-fold-7-review-foldable-smartphone-features-price-release/
  - https://www.smartprix.com/bytes/samsung-galaxy-z-fold7-long-term-review/
  - https://www.gizmochina.com/2025/08/02/samsung-galaxy-z-fold-7-antutu-geekbench-scores/

**W1-4**

- https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html (2025-07-25): "I even saw a score as low as 22% when the ambient temperatures were higher."
- https://community.samsung.com/us/conversations/galaxy-z-series/Fold-7-Thermal-Management-Concern/us_3330402 (2025-08-15, US owner): "my screen starts to dim after just a minute or two"; "(72-75F) I could get it to exceed the threshold just by surfing the internet"
- https://benchmarks.ul.com/hardware/phone/Samsung+Galaxy+Z+Fold7+review (updated 2026-03-12): owners' median Wild Life Extreme score "4957", below reviewers' cool best loops; "the device may be too hot or have other apps running in the background"
- Re-check (corrected): Tech Advisor quote exact: "as low as 22% when the ambient temperatures were higher" (one run, no ambient figure). The US owner's dimming was "in ~80F sunny weather (drives the screen brightness all the way up)" while taking a photo; the "threshold" is the Thermal Guardian app's default slider, not a measured throttle; "It doesn't every get physically hot and I never get any warnings". Equating 22 % stability with the log's GPU clock ratio is inference.
  - https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html
  - https://community.samsung.com/us/conversations/galaxy-z-series/Fold-7-Thermal-Management-Concern/us_3330402
  - https://benchmarks.ul.com/hardware/phone/Samsung+Galaxy+Z+Fold7+review

**W1-5**

- https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html (2025-08-21): "Maximum: 42.5 °C = 109 F"
- https://www.androidheadlines.com/samsung-galaxy-z-fold-7-review (2025-07-22): table "3D Mark Wildlife Extreme Stress Test – Temp ... Samsung Galaxy Z Fold 7 / 110.1"
- https://www.slashgear.com/1927653/samsung-galaxy-z-fold-7-review-foldable-smartphone-features-price-release/ (2025-07-31): "the temperature levels never exceeded the 104 degrees Fahrenheit mark"
- https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html (2025-07-25): "the phone has to throttle quickly to keep the temperatures down, and it works; The phone doesn't get too hot, but the performance suffers"
- https://www.samsung.com/uk/support/mobile-devices/prevent-overheating-galaxy-device/ (updated 2026-08-19): "According to international safety standards (ISO 13732-1), low-temperature burns may occur depending on the temperature and duration of skin contact"
- https://www.tomsguide.com/phones/iphones/i-put-the-iphone-duo-and-galaxy-fold-8-through-a-thermal-torture-test-heres-the-winner (2026-10-25, Fold 8): "stayed slightly cooler to the touch at around 96 degrees" while "core climbed from 95°F to a hot 113°F internally"
- Re-check (confirmed): Seen: Notebookcheck "Maximum: 42.5 °C"; Android Headlines stress table 110.1 (unit not printed, context °F); SlashGear "never exceeded the 104 degrees Fahrenheit mark"; Tech Advisor quote exact; Samsung UK page (updated 19 Aug 2026) ISO 13732-1 sentence exact; Tom's Guide Fold 8 "around 96 degrees" outside, "95°F to a hot 113°F internally". Samsung names the standard beside its control algorithms; it does not say its limits are derived from it.
  - https://www.samsung.com/uk/support/mobile-devices/prevent-overheating-galaxy-device/
  - https://www.tomsguide.com/phones/iphones/i-put-the-iphone-duo-and-galaxy-fold-8-through-a-thermal-torture-test-heres-the-winner
  - https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p4.php

**W1-6**

- https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html (2025-08-21): "Wild Life Stress Test Stability: Ø77.4 (66.8-129.7)"; "Steel Nomad Light Stress Test Stability; 1.1.1.3: Ø11.5 (10.3-17.9)"
- https://www.notebookcheck.net/Samsung-Galaxy-S25-Ultra-review-The-AI-phone-relies-fully-on-artificial-intelligence-and-small-hardware-upgrades.968346.0.html (2025-02-28): "Wild Life Stress Test Stability: Ø91 (76-138.4)"; "Steel Nomad Light Stress Test Stability; 1.1.1.3: Ø12.4 (10-19.8)"; "Room Temperature 20.9 °C"
- https://hothardware.com/reviews/samsung-galaxy-s25-ultra-review?page=2 (2025-02-04, archive copy 2026-10-23): "This phone loses almost half of its speed over the duration of the test."; "they both lose slightly more than half of their performance"
- https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html (2025-07-25): "it's a challenge that the S25 Ultra takes in its stride. Despite having the same chip inside, the Z Fold 7 can't keep pace."
- https://www.phonearena.com/news/galaxy-s25-ultra-cooling-vapor-chamber-tested_id166991 (2025-01-26): "the performance line flattens out at around 3,000 points, half the initial score"
- Re-check (corrected): Notebookcheck lines seen for both phones: Fold 7 "Ø77.4 (66.8-129.7)", "Ø11.5 (10.3-17.9)"; S25 Ultra "Ø91 (76-138.4)", "Ø12.4 (10-19.8)". Arithmetic holds (15 % and 12 %). Mobilissimo, same lab: CPU throttling 56 % against 62 %, Solar Bay 10295 against 12303. HotHardware S25 and PhoneArena quotes not re-seen. 'Samsung's normal policy' is too narrow: Honor Magic7 Pro (57.6 %) and Oppo Find N5 (56.1 %) fall as far at Notebookcheck.
  - https://www.notebookcheck.net/Samsung-Galaxy-S25-Ultra-review-The-AI-phone-relies-fully-on-artificial-intelligence-and-small-hardware-upgrades.968346.0.html
  - https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html
  - https://www.mobilissimo.ro/articole-telefoane/samsung-galaxy-z-fold7-benchmarks

**W1-7**

- https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened (2026-08-04): "the foldables both seem to be hovering between 35C/95F and 37C/99F"; "after a minute the Z Fold 8 Ultra had already climbed past 40C/104F. 20 seconds later the Z Fold 7 joined it"
- https://www.tomsguide.com/phones/iphones/i-put-the-iphone-duo-and-galaxy-fold-8-through-a-thermal-torture-test-heres-the-winner (2026-10-25): "Both phones were unfolded"; "the Galaxy Z Fold 8, which scored 51.4%"
- Re-check (confirmed): Tom's Guide text read in full: folded "only just hit 30C/86F" at 4 minutes, "hovering between 35C/95F and 37C/99F" near 10; open, Fold 7 past 40 °C about 80 s in. Fold 8: "Both phones were unfolded", 51.4 %. Caveats: the folded figures are front-face only (author: heat "concentrated at the back ... where the thermal camera couldn't pick it up"); the Fold 8 lay back-down on a plastic mat. 'Only one exists' should read 'only one was found'; my two searches found no other.
  - https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened
  - https://www.tomsguide.com/phones/iphones/i-put-the-iphone-duo-and-galaxy-fold-8-through-a-thermal-torture-test-heres-the-winner

**W1-8**

- https://community.samsung.com/uk/conversations/galaxy-z-fold-z-flip/battery-drain-overheating-after-one-ui-8-5-july-2026-update/eu_15102172 (2026-07-24, last activity 2026-10-19): "Since installing the latest One UI 8.5 + July 2026 update on my Galaxy Z Fold 7, the device has started overheating"; "Since I disabled the failing What's App backup, my battery seems better and the phone is also not getting hot."; "main culprit. 1. Whatsapp backup 2. Phone link for windows."
- https://community.samsung.com/us/conversations/galaxy-z-series/Z-Fold-7-Lag-and-stutter-on-maps-and-some-games/us_3320663 (2025-08-05, US owner): "I'm getting some freezes and stutter when the phone gets warm."
- Re-check (corrected): Thread seen (opened 2026-07-24, modified 2026-10-19, 15,159 views). Opening post exact. Post marked Solution: "My phone is fixed after turning off auto back up on WhatsApp." Fold 7 owners in the UK confirm. The claim's own two WhatsApp/Phone Link quotes were on pages I did not receive; Phone Link is not seen. Others blame Google services. Other models are affected too. No Samsung statement found by search either.
  - https://community.samsung.com/uk/conversations/galaxy-z-fold-z-flip/battery-drain-overheating-after-one-ui-8-5-july-2026-update/eu_15102172

**W1-9**

- https://www.androidheadlines.com/samsung-galaxy-z-fold-7-review (2025-07-22): "We play this game at max brightness and max graphics settings for an hour"; table "Genshin Impact – Temp ... Samsung Galaxy Z Fold 7 / 101.2"
- https://www.smartprix.com/bytes/samsung-galaxy-z-fold7-long-term-review/ (2026-03-29): "device temperatures hovering between 37°C and 39°C"
- https://community.samsung.com/uk/conversations/galaxy-z-fold-z-flip/fold-7-extreme-3dmark-benchmarking-with-wildlife-extreme/eu_13231813 (2025-09-17): "I haven't really found it to be hot, even through a 20 minute stress test, or gaming for an hour on my kishi controller."
- Re-check (confirmed): Seen: Android Headlines tables (stress 110.1, Genshin 101.2; "max brightness and max graphics settings for an hour"); Smartprix "between 37°C and 39°C" in BGMI (sensor unnamed); UK owner quote exact. Mobilissimo adds under 40 °C after 15 minutes of Asphalt. Caveat: these are surface temperatures, not throttle state; Tech Advisor saw slowdowns in Wuthering Waves. A runner at 200-350 ms GPU time per frame is closer to a stress test than to these games.
  - https://www.androidheadlines.com/samsung-galaxy-z-fold-7-review
  - https://www.smartprix.com/bytes/samsung-galaxy-z-fold7-long-term-review/
  - https://community.samsung.com/uk/conversations/galaxy-z-fold-z-flip/fold-7-extreme-3dmark-benchmarking-with-wildlife-extreme/eu_13231813
  - https://www.mobilissimo.ro/articole-telefoane/samsung-galaxy-z-fold7-benchmarks

**W1-10**

- https://www.samsung.com/us/support/answer/ANS10002887 (2024-07-24): "ambient temperatures between 32 and 95 degrees Fahrenheit"; "the screen may get dimmer, the device may slow down, charging may pause, and apps will be automatically closed"; "It will now power off to cool down."
- https://www.samsung.com/ph/support/mobile-devices/precautions-when-using-the-galaxy-foldable-devices/ (updated 2026-07-31): "If the device overheats or reaches a certain temperature, a warning message will appear"; "If a second message appears due to a further increase of the device's temperature, the device will turn off."
- Re-check (confirmed): Samsung US page ANS10002887 (2024-07-24) seen: "ambient temperatures between 32 and 95 degrees Fahrenheit"; "the screen may get dimmer, the device may slow down, charging may pause, and apps will be automatically closed"; watch-only "113 degrees Fahrenheit". No phone trip temperature. The stage order is stated on the Samsung PH foldables page (2026-07-31): warning with limits, then "If a second message appears ... the device will turn off."
  - https://www.samsung.com/us/support/answer/ANS10002887
  - https://www.samsung.com/ph/support/mobile-devices/precautions-when-using-the-galaxy-foldable-devices/

**W1-11**

- https://doc.samsungmobile.com/SM-F966U/034390250731/roh.html (read 2026-12-02): "Build Number : F966USQUCCZIH" "Android version : C(Android 17)" "Release Date : 2026-10-07" "One UI 9"; other 2026 entries read only "Security" or "Stability and reliability Device behavior has been improved."
- https://androidauthority.com/samsung-one-ui-9-galaxy-s25-fold-7-flip-7-us-rollout-3719221 (2026-10-05, archive copy 2026-10-26): "The Android 17 update is reaching both carrier-locked and unlocked models, though availability still varies by carrier and device."
- https://www.samsung.com/uk/support/mobile-devices/prevent-overheating-galaxy-device/ (updated 2026-08-19): "Keep your device updated to the latest software version to ensure optimal thermal management firmware."
- Re-check (corrected): SM-F966U log seen back to July 2025: "F966USQUCCZIH ... C(Android 17) ... Release Date : 2026-10-07 ... One UI 9"; no entry names heat or throttling (one, 2025-12-11, says "Further improvements to performance"). Unlocked SM-F966U1: Samsung's page gave no text; no U1 build string found; Android Authority page not reachable (403). 'One UI 9 will likely replace the GPU driver' has no source.
  - https://doc.samsungmobile.com/SM-F966U/034390250731/roh.html
  - https://www.droid-life.com/2026/10/02/one-ui-9-update-rolling-out-to-galaxy-devices-in-us/

**W1-12**

- https://9to5google.com/2025/08/05/samsungs-galaxy-z-fold-7-is-as-repair-unfriendly-as-youd-probably-expect/ (2025-08-05): "completely disassembling the lower assembly and USB-C power, before finally reaching the battery"; "a ribbon cable extending between the device's two halves"
- https://www.androidcentral.com/phones/samsung-galaxy/galaxy-z-fold-7-teardown-night-terrors-repairability (2025-08-07): "After popping out the motherboard (yet another maze), iFixit gets to the camera."
- https://www.samsung.com/ph/support/mobile-devices/precautions-when-using-the-galaxy-foldable-devices/ (updated 2026-07-31): "fold the device and place the device's back on the center of the wireless charger"
- https://www.samsung.com/in/support/mobile-devices/what-to-do-when-your-samsung-galaxy-device-heats-up-while-in-use/ (updated 2026-10-20): "using demanding apps while fast charging"
- Re-check (confirmed): Seen: 9to5Google (2025-08-05) first cell reached under the back panel after "disassembling the lower assembly and USB-C power", second cell under the "exterior display"; Android Central (2025-08-07) "After popping out the motherboard ... iFixit gets to the camera"; Samsung PH "fold the device and place the device's back on the center of the wireless charger". The layout is pieced together from these: grade it inferred from documented parts. Samsung India charging quote not re-seen.
  - https://9to5google.com/2025/08/05/samsungs-galaxy-z-fold-7-is-as-repair-unfriendly-as-youd-probably-expect/
  - https://www.androidcentral.com/phones/samsung-galaxy/galaxy-z-fold-7-teardown-night-terrors-repairability
  - https://www.samsung.com/ph/support/mobile-devices/precautions-when-using-the-galaxy-foldable-devices/

## Found by the re-check

- Folded, the cover-screen half is not thermally separate: Notebookcheck's front top row reads 42.1 / 41.5 °C against 42.5 °C on the back (fold state unstated; folded is the only orientation consistent with Tom's Guide). Opening removes that stacked path, so the folded-against-open A/B test matters. https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html
- A vapor chamber does not cure this form factor: the Oppo Find N5 (vapor chamber, Snapdragon 8 Elite) scored 6012/3312 (55.1 %) at Gizmochina (2025-08-02) and 56.1 % at Notebookcheck, beside the Fold 7's 55.5 % and 51.5 %. https://www.gizmochina.com/2025/08/02/samsung-galaxy-z-fold-7-antutu-geekbench-scores/
- Part of the gap exists before heat soak: in one cool Wild Life Extreme run the Fold 7 scored 5575, lowest of five 'for Galaxy' phones at Notebookcheck (average 6651, +19 %). *Corrected 3 December 2026 (research/adreno-830, section 10.4):* 5,575 is Wild Life Extreme **Unlimited**; in Wild Life Extreme Notebookcheck's 12 GB review unit scored 6,126 (average 6,722, +10 %). Still the lowest of the five in both. https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html
- Second same-lab slab comparison (Mobilissimo, 2025-07-14): 15-minute CPU throttling test Fold 7 56 %, S25 Ultra 62 %; 39.7 °C after it; under 40 °C after 15 minutes of Asphalt. https://www.mobilissimo.ro/articole-telefoane/samsung-galaxy-z-fold7-benchmarks
- Unseen lead: IGN's Fold 7 review (aol.com copy returned 404; quoted by two search summaries) reportedly says Steel Nomad Light stress performance drops 'by nearly 60%', about 40 % stability, below the 45 % floor used here. Verify before relying on it.

## Open questions

- Does playing open (inner screen) hold a higher GPU clock than folded on this phone? No tester has published Fold 7 scores in both states; Tom's Guide gives temperatures only. Needs our own A/B run.
- How much does a fan or Peltier cooler on the back's top third raise sustained clocks on a Fold 7? No before/after test was found (two YouTube videos that may show one could not be opened: YouTube is blocked in this session).
- How many minutes does this phone need to fall from thermal status 4 to 0, with and without a fan? No measured cool-down time exists for the Fold 7.
- Has the unlocked SM-F966U1 been offered One UI 9 (Android 17), and does that update change the GPU driver or the thermal behaviour? Samsung's firmware page for the U1 returned no text; news reports say unlocked units were included from early October 2026.
- Exact chip position on the board: 'beside the camera island, toward the hinge' is my inference from the Notebookcheck heat grid and Tom's Guide video; the teardown videos (iFixit, JerryRigEverything, PBKreviews, WekiHome) could not be watched and no written teardown names the spot.
- What kept the phone at thermal status 2 to 4 before launch on 1 December: earlier test runs, charging, a stuck background job, or room temperature? Review data says a cool Fold 7 does not start in that state.
- Does Samsung's Thermal Guardian threshold slider work on this phone's software version, and how many degrees does it give? A US owner used it on a Fold 7 in August 2025; not checked for One UI 8.5 or 9.
- How many watts can the Fold 7 body shed in steady state? Not published by any source found; Notebookcheck's Fold 7 review has no power table.
- A search summary attributed a 'runs hotter when folded on the cover screen' remark to a Samsung community thread; the thread I opened did not contain it, so that remark is unverified.
- Vapor chamber conflict: Smartprix (March 2026) says Samsung describes a 'split vapor chamber'; two first-hand teardowns and SamMobile say there is none. I followed the teardowns; Samsung itself has not stated either way in anything I could read.
