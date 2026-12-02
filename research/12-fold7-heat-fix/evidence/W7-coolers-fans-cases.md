# Evidence W7: Coolers, fans, cases

One research pass gathered these findings and a second, skeptical pass tried to refute each one against its sources. Where the second pass corrected a finding, the corrected wording is shown and the first wording is dropped.

| ID | Finding | Kind | Applies to | Re-check | What it means for the fix |
|---|---|---|---|---|---|
| W7-1 | The Fold 7 has no vapour chamber (two teardowns) and held 45 to 64% of peak in reviewers' 20-minute stress tests (22% once in warmer air), peaking at a reported 39 °C. Samsung's S25 Ultra, same chip with a vapour chamber, also settles near half, so Samsung's cautious temperature limits probably matter as much as the thin body. The fan-cooled Odin 3 (97.9%) uses a Dragonwing Q8, a sibling chip. | measured | Fold 7 direct | corrected | — |
| W7-2 | Unfolded is probably better, but it is unmeasured on any Samsung Fold. Heat pictures put the chip at the top of the camera half; its inner-screen face passed 40 °C in about 80 seconds, and folded that face is covered. A Vivo X Fold 3 Pro's worst loop was 33% higher unfolded. Costs: the inner screen has twice the lit area, and a Fold 8 unfolded still held only 51.4%. | measured | Fold 7 direct (thermal images); other book-style foldable (score gain) | corrected | — |
| W7-3 | Peltier coolers have the best measured sustained gains, all on other phones: ROG Phone 9 Pro (same chip family) 63% to 98.5% stability; ROG Phone 8 Pro 77-79% to 91-93%; Pixel 8 temperature 43-44 °C to 31 °C with no frame-rate gain. ROG figures include a cooler-only performance mode on a phone built around its cooler: an upper bound. Heatsink-and-fan mods also raised stability. Nothing is measured on a Fold. | measured | same chip (Snapdragon 8 Elite / Adreno 830) and other phones; not Fold 7 | corrected | — |
| W7-4 | Room temperature decides how long the Fold 7 lasts. One reviewer measured 52% stress-test stability and 'as low as 22%' when the room was warmer; another saw apps closed after 10 minutes in sun on a high-80s °F day. Physically, skin temperature is room temperature plus a fixed rise per watt, so each degree of room heat removes sustainable power. | measured | Fold 7 direct | confirmed | Play in the coolest room available, out of sun, on a hard surface or stand; write the room temperature into every test record so runs can be compared. |
| W7-5 | Folded, the Fold 7 (72.8 mm) fits clip ranges, but its 5.3 mm camera bump probably stops a clip cooler lying flat over the chip; unfolded (143.2 mm) no clip fits. The phone has no magnets. Untested guess: a small magnetic cooler directly on the back glass beside or just under the camera bar. A magnetic case sets the ring lower and insulates; adhesive rings reportedly peel off matte glass. | inferred | Fold 7 direct | corrected | — |
| W7-6 | Built-in micro-fans add little on this chip (RedMagic 10S Pro: CPU 54% to 56%, GPU stability within the margin of error) and a passive vapour-chamber case did nothing measurable. That is not evidence against external airflow: LTT Labs saw slight airflow restore some performance on a thin book-style foldable, and heatsink-and-fan mods reached 90 to 99% stability. External fan coolers and desk fans are unmeasured on this phone, not disproven. | measured | same chip (Snapdragon 8 Elite / Adreno 830) | corrected | — |
| W7-7 | Condensation is a real risk with Peltier coolers. Android Police found the gap between cooler and phone 'dripping wet' after two stress tests. A strong cooler pulled an S25 Ultra's reported temperature down to 10-13 °C, below the dew point of an ordinary room (16.7 °C at 25 °C and 60% humidity). Lithium cells should be charged at 10-30 °C. | measured | Android general | confirmed | Run the cooler in smart or low mode so the glass stays near room temperature; never pre-chill an idle phone, never charge while chilled; check for moisture and stop if any appears. |
| W7-8 | Never power the cooler from the phone. Macwelt measured a Peltier cooler taking 5% of an iPhone's battery in two minutes (1% without) and triggering a too-much-power warning; ASUS's cooler needs a charger for full power. Charging while playing adds heat too; Samsung's 'Pause USB Power Delivery' bypasses the battery with a 25 W PPS charger above 20% charge. | measured | Android general; Samsung One UI general for the bypass feature (Fold 7 support not confirmed) | confirmed | Feed the cooler from a wall adapter or power bank. Play unplugged, or wired with Pause USB Power Delivery if the app counts as a game; never on a wireless charger. |
| W7-9 | Start cool: the logged run began at status 4, and Samsung's own advice is to stop until the phone cools. How long that takes on a Fold 7 is unmeasured; the only support for "quick" is one remark that a Fold 8 Ultra's surface "started to drop pretty rapidly". Gate each launch on the phone's own thermal status and headroom, not a fixed wait, and record how long cool-down takes. | inferred | Fold 7 direct (session log) with support from other phones | corrected | — |
| W7-10 | Case evidence is mixed. On a Galaxy S26 Ultra (2026) an ordinary case (905) and a rugged case (883, 44 °C) both scored about 20% below a thin vented aramid case (1,111, 39 °C); there was no bare-phone run. A 2019 test found ordinary and rugged cases changed nothing, but a wallet cover closed over the screen made an iPhone throttle sooner and lower. Safest reading: play bare. | measured | Samsung One UI general and other phones; not Fold 7 | corrected | — |
| W7-11 | Foldable-specific hazards: Samsung says not to 'apply excessive pressure' to the main screen and iFixit calls the inner display 'sensitive to pressure and torsional rotation'; Samsung documents magnetic cases and stickers making a Z Flip 'behave as if it were folded'; metal rings must come off before wireless charging. Peltier coolers are loud: 40-45 dB at 20 cm measured. | documented | Samsung One UI general (foldables; fold-sensor note is for the Z Flip, by analogy for the Fold 7) | confirmed | No clamps across the open phone or on the inner screen; after mounting, confirm the inner screen stays on; remove the ring or cooler before wireless charging; plan for headphones. |
| W7-12 | Most cooler numbers are seller claims: KryoZon's "15–35°C reduction" is its own unpublished bench test, and a maker's "6 dB" measured up to 60 dB. Plate temperature is not chip temperature: a 2021 review found a Peltier grip's cooling "doesn't work that great, if at all". No independent test surfaced for Black Shark MagCooler 4 Pro; other products were not re-checked. Retailer figures and the 2-4 °C plate figure stay unverified. | unverified | other | corrected | — |

## Sources and re-check notes

**W7-1**

- https://hothardware.com/reviews/samsung-galaxy-z-fold7-review?page=2 (2025-08-04): "managing a stability score of just 45.4% in the Wild Life Stress test"
- https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html (2025-08-21): Wild Life Stress Test Stability "51.5 %", Steel Nomad Light "57.8 %"; "Room Temperature 22 °C"; surface maximum "42.5 °C"
- https://www.phonerepairguru.com/news/samsung-galaxy-z-fold-7-teardown-amp-eu-repairability-score-is-it-really-a-c (2025-07-30): "There's only graphite film and a small thermal pad."
- https://www.gizmochina.com/2025/09/04/galaxy-z-fold-7-teardown-a-look-at-the-titanium-support-structure-under-the-display/ (2025-09-04, reporting JerryRigEverything): "a clear air gap between the aluminum mid-frame and the graphite cooling pad over the processor"
- https://www.androidauthority.com/motorola-razr-fold-benchmarks-3670168/ (2026-05-28, archive copy): "the Z Fold 7's 39.2°C peak and 37.2°C average"
- https://retrohandhelds.gg/ayn-odin-3-review/ (2026-01-17): "a high loop score of 6541, with a stability rating of 97.9%"
- Re-check (corrected): Read all six sources. 45.4% (HotHardware), 51.5%/57.8% at 22 °C (Notebookcheck), no vapour chamber (Phone Repair Guru; Gizmochina on JerryRigEverything) and 39.2 °C peak (Android Authority) are real. But Retro Handhelds now carries a 4/4/26 note: the Odin 3 "uses the Qualcomm Dragonwing Q8 SoC". SlashGear measured 64.3%. PhoneArena: the S25 Ultra, same chip with a vapour chamber, also "flattens out at around 3,000 points, half the initial score".
  - https://hothardware.com/reviews/samsung-galaxy-z-fold7-review?page=2
  - https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html
  - https://www.phonerepairguru.com/news/samsung-galaxy-z-fold-7-teardown-amp-eu-repairability-score-is-it-really-a-c
  - https://www.gizmochina.com/2025/09/04/galaxy-z-fold-7-teardown-a-look-at-the-titanium-support-structure-under-the-display/
  - https://www.androidauthority.com/motorola-razr-fold-benchmarks-3670168/
  - https://retrohandhelds.gg/ayn-odin-3-review/
  - https://retrohandhelds.gg/your-odin-3-might-not-actually-use-the-snapdragon-8-elite-but-theres-more-to-the-story/
  - https://www.slashgear.com/1927653/samsung-galaxy-z-fold-7-review-foldable-smartphone-features-price-release/
  - https://www.phonearena.com/news/galaxy-s25-ultra-cooling-vapor-chamber-tested_id166991
  - https://m.gsmarena.com/samsung_galaxy_z_fold7-review-2856p4.php

**W7-2**

- https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened (2026-08-04): "after a minute the Z Fold 8 Ultra had already climbed past 40C/104F. 20 seconds later the Z Fold 7 joined it"; "minimal transference over to the left half"
- https://www.digitaltrends.com/phones/forget-galaxy-z-fold-6-this-folding-phone-vivo-x-fold-3-pro-beat-it/ (2024-06-25): table, lowest score folded 3,519 / unfolded 4,678; "Temperature increase 17°C/30°F" vs "9°C/17°F"
- https://www.sammobile.com/opinion/why-samsung-galaxy-z-fold-is-becoming-my-dream-phone-old-school-gamer/ (2026-07-08): "only the half containing the SoC got warm"
- Caution, https://www.tomsguide.com/phones/iphones/i-put-the-iphone-duo-and-galaxy-fold-8-through-a-thermal-torture-test-heres-the-winner (2026-10-25): a Fold 8 tested unfolded still "scored 51.4%"
- Re-check (corrected): Tom's Guide (2026-08-04) quotes are real, but it shows thermal pictures only: no folded-versus-unfolded scores, and the folded run was filmed from the cover-screen side. Digital Trends table is real (3,519 vs 4,678; 17 °C vs 9 °C): one run each, on a different phone; it also shows battery use of 7% folded, 10% unfolded. MacRumors: an iPhone Duo "trapped heat inside when it was closed". No Samsung Fold score comparison found.
  - https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened
  - https://www.digitaltrends.com/phones/forget-galaxy-z-fold-6-this-folding-phone-vivo-x-fold-3-pro-beat-it/
  - https://www.sammobile.com/opinion/why-samsung-galaxy-z-fold-is-becoming-my-dream-phone-old-school-gamer/
  - https://www.tomsguide.com/phones/iphones/i-put-the-iphone-duo-and-galaxy-fold-8-through-a-thermal-torture-test-heres-the-winner
  - https://www.macrumors.com/2026/10/21/iphone-duo-heat-reviews/

**W7-3**

- https://www.revu.com.ph/2025/04/asus-rog-phone-9-pro-review-price-specs/ (2025-04-04): "jumping from a concerning 63% without the cooler to a rock-solid 98.5% with it"; "82% of its maximum potential when the cooler was installed, compared to a mere 70% without it"
- https://www.engadget.com/2275099/phone-coolers-worth-buying-explained/ (2026-10-05, citing Notebookcheck): "77% and 79.2% ... without the AeroActive Cooler X, compared with 92.7% and 90.8% with the cooler attached"
- https://www.androidpolice.com/hands-on-redmagic-cooler-5-pro/ (2024-06-10): "With the cooler attached, the Pixel 8 stabilized at 31 degrees Celsius in both tests."; "the maximum FPS reached during my tests remained at 18 with and without the cooler"
- https://www.macwelt.de/article/2414210/black-shark-magcooler-3-test.html (2024-08-15): "bleibt der Chip mit einer aktiven Kühlung fast immer auf einem recht hohen Niveau"
- Re-check (corrected): Numbers confirmed at source: Revu 63% to 98.5% and 70% to 82%; Notebookcheck's own ROG Phone 8 Pro review 77%/79.2% to 92.7%/90.8%; Android Police 43-44 °C to 31 °C. Caveats: ROG phones switch to "X Mode+ with the AeroActive Cooler X docked" (Notebookcheck), so software changes too; Android Police's frame rate "remained at 18"; a heatsink-and-fan mod with no Peltier reached 90% on an iPhone (Wccftech). No Fold test exists.
  - https://www.revu.com.ph/2025/04/asus-rog-phone-9-pro-review-price-specs/
  - https://www.engadget.com/2275099/phone-coolers-worth-buying-explained/
  - https://www.notebookcheck.net/Asus-ROG-Phone-8-Pro-review-From-gaming-smartphone-to-premium-smartphone.801753.0.html
  - https://www.gsmarena.com/asus_rog_phone_9_pro-review-2765p4.php
  - https://www.androidpolice.com/hands-on-redmagic-cooler-5-pro/
  - https://www.macwelt.de/article/2414210/black-shark-magcooler-3-test.html
  - https://wccftech.com/iphone-17-pro-max-massive-3dmark-steel-nomad-light-scored-with-m-2-ssd-coolers/

**W7-4**

- https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html (2025-07-25): "the Z Fold 7 scored just 52% for stability. I even saw a score as low as 22% when the ambient temperatures were higher."
- https://www.theverge.com/reviews/709990/samsung-galaxy-z-fold-7-review (2025-07-19): "it started closing apps after about 10 minutes to try and cool itself down"
- https://arxiv.org/html/2304.06512v1 (2023-03-26): "calculate the maximum acceptable power consumption as a function of ambient temperature" (their phone: 0.005 °C per mW)
- https://www.samsung.com/uk/support/mobile-devices/causes-and-solutions-for-when-your-samsung-galaxy-device-gets-warm/ (updated 2023-09-12): avoid long use in "unairconditioned indoor spaces"
- Re-check (confirmed): Tech Advisor (2025-07-25): "scored just 52% for stability. I even saw a score as low as 22% when the ambient temperatures were higher." The Verge (2025-07-19): closing apps "after about 10 minutes" in direct sun while used as a hotspot. arXiv 2304.06512: R4 = (Tskin − Tamb)/Ptot, 0.005 °C/mW on a Pixel 5. Samsung UK wording is real. Caveat: neither Tech Advisor temperature is stated; one reviewer, one low run.
  - https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html
  - https://www.theverge.com/reviews/709990/samsung-galaxy-z-fold-7-review
  - https://arxiv.org/html/2304.06512v1
  - https://www.samsung.com/uk/support/mobile-devices/causes-and-solutions-for-when-your-samsung-galaxy-device-gets-warm/

**W7-5**

- https://www.sammobile.com/opinion/galaxy-z-fold-7-too-gorgeous-to-deserve-camera-hump/ (2025-07-26): "measures 8.66mm ... the camera assembly almost doubles the phone's thickness to 14mm"
- https://www.techspot.com/news/92545-razer-phone-cooler-chroma-60-rgb-fan-smartphone.html (2021-12-08): "works on phones measuring 67 to 88 mm in width"
- https://androidauthority.com/samsung-galaxy-z-fold-7-qi-2-3563524 (2025-06-03, archive copy): "doesn't have magnets in the back cover and requires a separate case for magnetic accessories"
- https://www.reddit.com/r/GalaxyFold/comments/1ldvyu3/phone_cooler (2025, search snippet only): "put the magnetic cooler on the top part of the phone next to the cameras"
- https://www.pcmag.com/reviews/samsung-galaxy-z-fold-7 (2025-07-17): "noticeably hot just beneath the camera module"
- https://www.mountguys.com/samsung-galaxy-z-fold-car-mounts/ (2026-10-29, buyer's guide, lead only): "a case's MagSafe ring sits right below the vertical triple-camera island"
- Re-check (corrected): Confirmed: 8.66 mm, 14 mm with cameras (SamMobile); Razer clip 67-88 mm (TechSpot); no magnets, "Qi2-ready" (Android Authority, HotHardware); "noticeably hot just beneath the camera module" (PCMag). Notebookcheck's back-side map peaks at 42.5 °C in a top corner. The Reddit owner quote is unreadable from here. MountGuys (a buyer's guide, lead only) says a case's ring sits "right below" the camera island and adhesive rings peel off the Fold's bare matte glass.
  - https://www.sammobile.com/opinion/galaxy-z-fold-7-too-gorgeous-to-deserve-camera-hump/
  - https://www.techspot.com/news/92545-razer-phone-cooler-chroma-60-rgb-fan-smartphone.html
  - https://androidauthority.com/samsung-galaxy-z-fold-7-qi-2-3563524
  - https://www.pcmag.com/reviews/samsung-galaxy-z-fold-7
  - https://www.mountguys.com/samsung-galaxy-z-fold-car-mounts/
  - https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html

**W7-6**

- https://m.gsmarena.com/redmagic_10s_pro_benchmarks_and_throttling_tests_-news-68118.php (2025-06-07): "down to 56% from peak with the fan on, compared to 54% with the fan off"; Wild Life Extreme stability "within the margin of error"
- https://www.androidauthority.com/smartphone-cooling-fans-worth-it-3726778/ (2026-10-28, archive copy): "turning the fan on or off makes little difference ... The exception is ASUS's much larger, external AeroActive Cooler system."
- https://www.revu.com.ph/2025/04/asus-rog-phone-9-pro-review-price-specs/ (2025-04-04), ROG Chill Case: "Gaming sessions showed no significant temperature drop either."
- https://wccftech.com/dual-cpu-cooler-snapdragon-hardware-mod-3dmark-stability/ (2026-08-01, reporting a Reddit mod, user report): "stability in the Wild Life Extreme Stress Test was 99 percent"
- Re-check (corrected): GSMArena quotes are real (56% against 54%; "within the margin of error"), as are Revu's Chill Case line and Wccftech's 99% (a deleted Reddit post; coolers on back and front). But both fan sources test built-in micro-fans, and Android Authority adds that external "bulkier fans ... seem like a better bet". LTT Labs (2026-10-29), thin foldable: "Even that little movement and airflow allowed it to dissipate more heat and restore some performance."
  - https://m.gsmarena.com/redmagic_10s_pro_benchmarks_and_throttling_tests_-news-68118.php
  - https://www.androidauthority.com/smartphone-cooling-fans-worth-it-3726778/
  - https://www.revu.com.ph/2025/04/asus-rog-phone-9-pro-review-price-specs/
  - https://wccftech.com/dual-cpu-cooler-snapdragon-hardware-mod-3dmark-stability/
  - https://www.lttlabs.com/articles/2026/10/29/iphone-duo
  - https://wccftech.com/iphone-17-pro-max-massive-3dmark-steel-nomad-light-scored-with-m-2-ssd-coolers/

**W7-7**

- https://www.androidpolice.com/hands-on-redmagic-cooler-5-pro/ (2024-06-10): "After both tests, the space between the cooler and my phone was dripping wet." ("in later tests, the active cooler produced no condensation")
- https://www.kryozon.com/blogs/cooling-hub/galaxy-s25-ultra-cooling-test-gaming-and-4k60-results-with-the-kryozon-s9 (2026-08-19, creator test hosted by the vendor): Wild Life with cooler "13°C" start, "15°C" finish; "Cold surfaces can fall below the room's dew point."
- https://en.wikipedia.org/wiki/Dew_point (modified 2026-09-10): Magnus formula "b = 17.625 and c = 243.04 °C"; the 16.7 °C figure is my own calculation with it
- https://www.batteryuniversity.com/article/bu-410-charging-at-high-and-low-temperatures (modified 2026-03-22): "For best results, charge between 10°C and 30°C"
- Re-check (confirmed): Android Police: "the space between the cooler and my phone was dripping wet", then "in later tests, the active cooler produced no condensation". KryoZon page (creator test hosted by the vendor; 30 W liquid-loop cooler at maximum): Wild Life 13 °C start, 15 °C finish; charging runs started at 10-12 °C. Wikipedia constants are real; I recomputed 16.7 °C. Battery University: "For best results, charge between 10°C and 30°C".
  - https://www.androidpolice.com/hands-on-redmagic-cooler-5-pro/
  - https://www.kryozon.com/blogs/cooling-hub/galaxy-s25-ultra-cooling-test-gaming-and-4k60-results-with-the-kryozon-s9
  - https://en.wikipedia.org/wiki/Dew_point
  - https://www.batteryuniversity.com/article/bu-410-charging-at-high-and-low-temperatures

**W7-8**

- https://www.macwelt.de/article/2414210/black-shark-magcooler-3-test.html (2024-08-15): "in den zwei Minuten des Benchmarktests hat sich der Stand um fünf Prozent verringert"; "Allerdings muss man das Gerät von dem Netzteil betreiben"
- https://www.gsmarena.com/asus_rog_phone_9_pro-review-2765p4.php (undated review): "to use the cooler at its maximum cooling capacity ... you must have the charger connected"
- https://www.samsung.com/uk/support/mobile-devices/what-is-the-pause-usb-power-delivery-feature/ (updated 2024-02-06): "a direct system power supply method that bypasses the battery"; "25W or greater Programmable Power Supply"; "Battery charge must be at 20% or more"
- https://www.samsung.com/uk/support/mobile-devices/precautions-when-using-the-galaxy-foldable-devices/ (updated 2021-10-11): "a cover with metal ring on the device, please remove it before wireless charging"
- Re-check (confirmed): Macwelt: with the cooler on the iPhone's port the battery fell "um fünf Prozent" in a two-minute run, one point without; "Dieses Zubehör verbraucht zu viel Strom". GSMArena: Frozen mode needs "the charger connected". Samsung UK (2024-02-06): "bypasses the battery", 25 W PPS, 20%; its model list ends at Fold5. Samsung Singapore (2024-04-11): now "Pause USB PD charging when gaming"; "Support for this function varies by model". Fold 7 support stays unconfirmed, as the claim says.
  - https://www.macwelt.de/article/2414210/black-shark-magcooler-3-test.html
  - https://www.gsmarena.com/asus_rog_phone_9_pro-review-2765p4.php
  - https://www.samsung.com/uk/support/mobile-devices/what-is-the-pause-usb-power-delivery-feature/
  - https://www.samsung.com/sg/support/apps-services/pause-usb-pd-power-delivery-charging-when-gaming-feature-on-your-galaxy-device/
  - https://www.samsung.com/uk/support/mobile-devices/precautions-when-using-the-galaxy-foldable-devices/

**W7-9**

- Session facts supplied with the task (log of 1 Dec 2026: thermal status 4 at the first reading, before 3D rendering)
- https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened (2026-08-04): "the temperature started to drop pretty rapidly once the stress test stopped running"
- https://www.androidpolice.com/hands-on-redmagic-cooler-5-pro/ (2024-06-10): "the Pixel 8 stabilized at 31 degrees Celsius in both tests"
- https://www.samsung.com/uk/support/mobile-devices/prevent-overheating-galaxy-device/ (updated 2026-08-19): "close all running apps, disconnect any chargers, and stop using the device until it cools down"
- Re-check (corrected): The Tom's Guide sentence is real, but it describes a Fold 8 Ultra's surface seen by thermal camera, with no time or number; Android Police's 31 °C is a phone under load, not a cool-down. Samsung UK (2026-08-19): "stop using the device until it cools down". Nothing I read measures how long a Fold 7 takes to fall from status 4 to 0, and "defeats any cooler" is untested reasoning.
  - https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened
  - https://www.androidpolice.com/hands-on-redmagic-cooler-5-pro/
  - https://www.samsung.com/uk/support/mobile-devices/prevent-overheating-galaxy-device/

**W7-10**

- https://www.androidcentral.com/accessories/cases-screen-protectors/this-galaxy-s26-ultra-case-is-a-mobile-gamers-dream-come-true (2026-04-17): table "Aulumu Aramid Fiber case / 1111 / 103 F / 39 C"; "Dbrand Tank case / 883 / 112 F / 44 C"
- https://rosetta.to/u/linustechtips/does-a-case-make-your-phone-slower (transcript of a 2019-06-22 Linus Tech Tips video): "we throttled at the same run and down to the same amount"; closed wallet case: "throttle immediately and harder ... significantly lower steady state"
- Re-check (corrected): Android Central's table is real: aramid case 1111 at 39 °C, ordinary "Frosted Glow" case 905 at 41 °C, Dbrand Tank 883 at 44 °C; no bare-phone run, and the article promotes the case. So an ordinary case did about as badly as the rugged one. LTT transcript is real: basic and rugged cases "the same"; closed wallet on the iPhone XS Max "throttle immediately and harder".
  - https://www.androidcentral.com/accessories/cases-screen-protectors/this-galaxy-s26-ultra-case-is-a-mobile-gamers-dream-come-true
  - https://rosetta.to/u/linustechtips/does-a-case-make-your-phone-slower

**W7-11**

- https://www.samsung.com/uk/support/mobile-devices/precautions-when-using-the-galaxy-foldable-devices/ (updated 2021-10-11): "Do not apply excessive pressure to it."; "Your device contains magnets."
- https://www.androidcentral.com/phones/samsung-galaxy/galaxy-z-fold-7-teardown-night-terrors-repairability (2025-08-07, reporting iFixit): "sensitive to pressure and torsional rotation"
- https://www.samsung.com/uk/support/mobile-devices/screen-and-calls-appear-to-turn-off-or-end-unexpectedly/ (updated 2026-08-25): "cause the device to behave as if it were folded"
- https://www.macwelt.de/article/2414210/black-shark-magcooler-3-test.html (2024-08-15): "erreicht der Ventilator immer noch 40 bis 45 Dezibel"
- https://www.mountguys.com/samsung-galaxy-z-fold-car-mounts/ (2026-10-29, lead only): avoid "a side-to-side clamp that squeezes inward across the unfolded width and compresses the central hinge"
- Re-check (confirmed): All quotes found. Samsung UK foldable precautions (2021): "Do not apply excessive pressure to it", "Your device contains magnets", remove "a cover with metal ring" before wireless charging. Android Central on iFixit: "sensitive to pressure and torsional rotation" (said about removing the panel in a repair). Samsung UK (2026-08-25), Z Flip only: "behave as if it were folded". Macwelt: "40 bis 45 Dezibel" at 20 cm, measured with an Apple Watch app.
  - https://www.samsung.com/uk/support/mobile-devices/precautions-when-using-the-galaxy-foldable-devices/
  - https://www.androidcentral.com/phones/samsung-galaxy/galaxy-z-fold-7-teardown-night-terrors-repairability
  - https://www.samsung.com/uk/support/mobile-devices/screen-and-calls-appear-to-turn-off-or-end-unexpectedly/
  - https://www.macwelt.de/article/2414210/black-shark-magcooler-3-test.html
  - https://www.mountguys.com/samsung-galaxy-z-fold-car-mounts/

**W7-12**

- https://www.kryozon.com/blogs/cooling-hub/stop-genshin-impact-phone-overheating-keep-your-device-cool-in-2026 (2026-04-20, vendor blog): "Peltier coolers deliver a 15–35°C reduction (in our internal bench test, ambient 25°C)"; "Fan-only coolers can reduce phone surface temperature by 1–3°C"
- Retailer listings for the Black Shark MagCooler 4 Pro (jo-cell.com, desertcart; search-result summaries only, pages not read): 0 °C in 30 seconds, up to 40 °C drop
- https://www.inverse.com/input/reviews/gamesir-f8-pro-snowgon-review-cooling-fan-temperature-test-mobile-gaming/amp (2021-08-21, page only partly readable): "the cooling effect ... doesn't work that great, if at all"; plate figures from a search summary
- https://www.macwelt.de/article/2414210/black-shark-magcooler-3-test.html (2024-08-15): maker claims "6 Dezibel", measured "bis zu 60 Dezibel"
- Re-check (corrected): KryoZon's wording is real ("15–35°C reduction (in our internal bench test, ambient 25°C)"); Macwelt's "6 Dezibel" against "bis zu 60 Dezibel" is real; Inverse's verdict is real ("doesn't work that great, if at all"). The 2-4 °C plate figure is not in Inverse's readable text and retailer pages were not opened: unverified. One search for MagCooler 4 Pro tests found only retailer listings; the web-search budget ran out before I could check the other products.
  - https://www.kryozon.com/blogs/cooling-hub/stop-genshin-impact-phone-overheating-keep-your-device-cool-in-2026
  - https://www.macwelt.de/article/2414210/black-shark-magcooler-3-test.html
  - https://www.inverse.com/input/reviews/gamesir-f8-pro-snowgon-review-cooling-fan-temperature-test-mobile-gaming/amp

## Found by the re-check

- LTT Labs (2026-10-29, https://www.lttlabs.com/articles/2026/10/29/iphone-duo): moving an iPhone Duo to another desk during a stress test, "Even that little movement and airflow allowed it to dissipate more heat and restore some performance." Thin foldables respond to plain airflow, so run the desk-fan arm early.
- Samsung's policy is a limit of its own. PhoneArena (2025-01-26, https://www.phonearena.com/news/galaxy-s25-ultra-cooling-vapor-chamber-tested_id166991): the S25 Ultra, same chip with a "40% larger vapor chamber", fell from about 6,200 to "around 3,000 points" while a OnePlus 13 held "nearly 4,500". GSMArena's Fold7 review: throttling starts "shortly after the stress tests have started" with a cool exterior.
- ROG cooler results overstate what a universal cooler can do: Notebookcheck's ROG Phone 8 Pro review (2024-02-12) names "X Mode+ with the AeroActive Cooler X docked", and GSMArena's ROG Phone 9 Pro review says X Mode+ "only gets unlocked" with the cooler. On a Samsung a cooler changes no software limit; it can only lower the phone's own temperature readings.
- Unfolding has a cost the claims omit: the 8.0-inch inner screen has about 2.1 times the cover screen's area (my arithmetic from the published sizes), so roughly double the display power at equal brightness. Digital Trends' Vivo table (2024-06-25) shows battery use of 7% folded and 10% unfolded. Fix a low brightness in the folded-versus-unfolded test.
- Bypass details (Samsung Singapore support page, 2024-04-11): the feature is now "Pause USB PD charging when gaming"; "Support for this function varies by model"; on One UI 6.0 or later support "can be verified in the settings without prior connection to the charger" (Gaming Hub > More > Game Booster); it stops when "switching to another screen".

## Open questions

- No measurement of any cooler on a Fold 7 was found: how many thermal-status steps, how much GPU clock and what frame rate at minute 30 does a Peltier cooler buy on this phone?
- Does unfolding help this app net of the larger inner screen (1968x2184 against 1080x2520 on the cover)? A Fold 8 tested unfolded still kept only 51.4%, so unfolding alone is not a cure.
- Where exactly is the hottest patch on the back glass (beside or under the camera bar), and do a roughly 56 mm magnetic ring and the cooler body sit flat there next to a 5.3 mm camera bump?
- Does a magnetic cooler near the hinge upset the Fold 7's fold sensor? Samsung documents this only for the Z Flip.
- Is Pause USB Power Delivery offered on the Fold 7 for Banana Native F7? Samsung says it only works while an app that Game Booster treats as a game is running; the Samsung page read lists models only up to Fold5.
- What does a plain desk fan do for an open Fold 7? No measured phone test was found.
- Which room temperatures lay behind Tech Advisor's 52% and 22% runs? Not stated; most stress tests found do not state room temperature.
- Do Samsung's thermal status and GPU cap follow back-glass cooling quickly, or lag with battery temperature?
- Limits of this research: YouTube pages (JerryRigEverything teardown, Techduardo cooler test, a water-cooled Z Fold 8 video) and Reddit threads could not be read, so written reports and search snippets were used; direct fetches of www.samsung.com and www.razer.com are blocked by this session's network settings (Samsung pages were read through the research reader); the OpenRes3 research server failed to connect.
