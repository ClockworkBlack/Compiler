# External levers on a Galaxy Z Fold 7: coolers, charging and passive measures

Researcher notes, device track. Written 2 December 2026. Every figure comes from a page opened in this session (URL and date given) or from a file in the repository, or is marked as my own inference with the working shown. "Opened" includes pages read through the research tool, which returns passages of the pages it read. Android Authority and HotHardware pages were read as Internet Archive copies.

## Summary

1. Nobody has published a measurement of an external cooler on a Galaxy Z Fold 7, on a Fold 5 or 6, or on any other book-style foldable. Four searches found none. The only Fold 7 item is an unanswered Samsung Community question of 12 June 2026.
2. On the same chip the measured effect of a cooler ranges from almost nothing to a doubling. ROG Phone 9 Pro with its own Peltier cooler: 45% to 98.5% stability in Wild Life Extreme (Trusted Reviews), but 82% to 84% in Wild Life (HotHardware). A cheap clip-on on a Galaxy S24 FE lifted stability from 48.6% to 71.4% and the worst loop by 43%. Coolers helped most on phones that throttle hard when bare, which is the Fold 7's group (45 to 52%).
3. Estimate (inferred): a good Peltier cooler on the Fold 7 could multiply sustained GPU-bound frame rate by about 1.4 (range 1.0 to 1.9). A scene that falls to 21 fps bare would hold 30; a scene that just holds 30 would hold about 43. Unmeasured on this phone.
4. Placement: under load the heat sits in the top of the camera half and barely crosses the hinge. A cooler belongs on the rear glass of the camera half, upper third, beside the camera island. The earlier suggestion to test "on the cover side" points at the cool half.
5. Fit: clip mounts span 90 to 92 mm; the unfolded phone is 143.2 mm wide. Unfolded, only a magnetic mount works, and the Fold 7 has no magnets, so it needs an adhesive ring or a magnetic case. Folded (72.8 mm), a clip fits.
6. Samsung's bypass charging is named "Pause USB PD charging when gaming". Conditions are unchanged: PD charger of 25 W or more with PPS, a game running, battery at 20% or more, charger connected before Gaming Hub is opened. Two guides add that "Fast charging" must be on.
7. Adding a sideloaded app to Gaming Hub is not enough. Apps not recognised as games get the toast "This app isn't a game. Some features will not work." and the battery keeps charging. The reported fix is the Good Lock module Game Booster+ ("Game category settings"), which works on One UI 9 from version 2.0.00.33. Nobody has confirmed it with GameNative or Banana Native.
8. Measured benefit of bypass charging is small. OnePlus 13 (same chip family): 92.3 against 88.1 fps average and 41 against 42 °C after 30 minutes, with the bypass only partly active. Charging with a cooler attached cost 0 to 3% of the worst loop on three phones. Bypass charging buys session length, not frame rate; against playing on battery it buys nothing measurable.
9. Passive measures: the room is the only one with a Fold 7 measurement (52% stability falling to 22% when hotter). No measured data exists for case removal, a desk fan, a metal stand, airplane mode, or folded against unfolded play.
10. Measurement trap in the kit: the bench is meant to run over USB, and a USB cable to a computer charges the phone. The single USB-C port cannot hold a PPS charger and the adb cable, so a bypass arm needs wireless debugging. Samsung's "Battery protection: Maximum" stops charging at 80% for any app and any charger and may solve both.
11. Nothing dated after 30 November 2026 was found on this angle. One UI 9 left the Game Booster tools unchanged (Engadget, 7 November 2026); One UI 9.5 is not yet documented.

## Claims

Grades: measured-fold7, measured-same-soc, measured-other-device, read-in-source-or-docs, vendor-statement, community-report, inferred, unverified-lead. A press hands-on on a named device is graded as a measurement on that device even when it carries no number; the "Device and conditions" column says so.

| id | Statement | Value | Grade | Source | Source date | Device and conditions |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | No published measurement of an external cooler on a Fold 7, Fold 5/6 or any book-style foldable was found | 0 measurements; one user question, one reply ("most of them require that they be plugged into USB to operate") | inferred | https://us.community.samsung.com/t5/Fold-Flip-Phones/Zfold-7-Heat-Fan/m-p/3591364 | 2026-06-12 | Four searches on 2026-12-02 (Fold 7; Fold 5/6, OnePlus Open, Pixel Fold) |
| 02 | Co-designed Peltier cooler on the same chip family: stability more than doubled | Wild Life Extreme Stress Test 45% bare, 98.5% with AeroActive Cooler X Pro | measured-same-soc | https://www.trustedreviews.com/reviews/asus-rog-phone-9-pro-edition | 2024-11-19 | ROG Phone 9 Pro Edition, Snapdragon 8 Elite, 24 GB; cooler mode, room and run count not stated |
| 03 | Same phone and cooler, another lab: no meaningful change | Wild Life Stress Test 82% in X-mode bare, 84% with the cooler; cooler "only by a few degrees"; "Benchmarks don't improve" | measured-same-soc | https://hothardware.com/reviews/asus-rog-phone-9-pro-review?page=2 | 2024-11-25 (archive copy 2026-11-17) | ROG Phone 9 Pro; lighter test than claim 02; cooler mode not stated; scores "a bit inconsistent" |
| 04 | Third lab, same phone: with the cooler at maximum the phone "holds its performance steady for a lot longer"; bare, the passive system lasts about 10 minutes; the top cooler mode needs wall power | Charts only; "a good 10 minutes" bare | measured-same-soc | https://www.gsmarena.com/asus_rog_phone_9_pro-review-2765p4.php | undated (late 2024), read 2026-12-02 | ROG Phone 9 Pro, X Mode+ with AeroActive Cooler X Pro set to max; no numbers in text |
| 05 | Third-party clip-on cooler on a Samsung phone that throttles hard | Wild Life Extreme Stress: stability 48.6% to 71.4%; lowest loop 1,963 to 2,807 (+43%); best loop 4,043 to 3,929 | measured-other-device | https://pokde.net/review/cooler-master-cryo-phone-cooler-review | 2024-10-11 | Galaxy S24 FE with Cooler Master Cryo (spec table lists a 0.81 W fan; fits devices up to 90 mm wide); one run per condition |
| 06 | Same cooler on phones that throttle less: little or no gain in stability | iPhone 16: 71.1% to 72% (lowest loop 2,972 to 3,061). iPhone 15 Pro Max: 68.7% to 66.8% (lowest 2,487 to 2,818, best 3,622 to 4,216) | measured-other-device | https://pokde.net/review/cooler-master-cryo-phone-cooler-review | 2024-10-11 | One run per condition |
| 07 | Charging while a cooler is attached costs little | Lowest loop, cooler plus charging against cooler only: S24 FE 2,733 vs 2,807 (-2.6%); iPhone 15 Pro Max 2,726 vs 2,818 (-3.3%); iPhone 16 3,098 vs 3,061 (+1.2%) | measured-other-device | https://pokde.net/review/cooler-master-cryo-phone-cooler-review | 2024-10-11 | Charging through the cooler's pass-through port; one run per condition |
| 08 | With extreme cooling the chip does not throttle at all | Wild Life Extreme 99% (best 6,641, lowest 6,575); Solar Bay Extreme 99.2% (1,083 / 1,074) | community-report | https://wccftech.com/dual-cpu-cooler-snapdragon-hardware-mod-3dmark-stability/ | 2026-08-01 | Nubia Z70 Ultra, Snapdragon 8 Elite, 24 GB, two desktop CPU coolers on front and back; relayed from a deleted Reddit post |
| 09 | A 30 W liquid plus Peltier cooler pulls a Galaxy S25 Ultra far below room temperature; no performance figures were published | About 20-minute runs, finish temperature bare vs cooled: Wild Life 43 vs 15 °C; Wild Life Extreme while charging 43 vs 23 °C; Solar Bay while charging 42 vs 14 °C. 30 min of 4K60 recording: processor 57 vs 41 °C, surface maximum 42.4 vs 32.9 °C | vendor-statement | https://www.kryozon.com/blogs/cooling-hub/galaxy-s25-ultra-cooling-test-gaming-and-4k60-results-with-the-kryozon-s9 | 2026-08-19 | Galaxy S25 Ultra (Snapdragon 8 Elite for Galaxy), case-free; creator-run test published by the cooler's maker; cooler at maximum; start temperatures 10 to 13 °C with the cooler |
| 10 | The cooler maker itself warns about condensation | "Cold surfaces can fall below the room's dew point." Stop if moisture appears | vendor-statement | same as 09 | 2026-08-19 | Applies to Peltier coolers at high settings |
| 11 | The 10 to 15 °C readings in claim 09 are below the dew point of an ordinary room | Dew point 11.1 °C at 22 °C and 50% humidity; 13.9 °C at 25 °C / 50%; 16.7 °C at 25 °C / 60%; 22.0 °C at 28 °C / 70% | inferred | Magnus formula (a = 17.62, b = 243.12 °C), computed in this session; inputs from 09 | - | Any Peltier cooler run at maximum on a lightly loaded phone |
| 12 | Clip-on coolers cannot span the unfolded Fold 7; unfolded, only a magnetic mount works | Clip limits: "up to 90mm wide" (Cooler Master Cryo), "phones up to 92mm" (KryoZon S9). Fold 7 unfolded 158.4 x 143.2 x 4.2 mm; half width 71.6 mm; folded 72.8 mm wide, 8.9 mm thick | inferred | https://pokde.net/review/cooler-master-cryo-phone-cooler-review ; https://www.kryozon.com/blogs/cooling-hub/galaxy-s25-ultra-cooling-test-gaming-and-4k60-results-with-the-kryozon-s9 ; https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html | 2024-10-11 ; 2026-08-19 ; 2025-08-21 | Folded width 72.8 mm is from the device-track notes (GSMArena spec page), not opened by me. A clip needs two free edges; the fold line is not one |
| 13 | The Fold 7 has no built-in magnets | "it lacks any built-in magnets"; a compatible case is needed for magnetic accessories | read-in-source-or-docs | https://www.androidcentral.com/phones/samsung-galaxy/samsung-galaxy-z-fold-7-qi2-wireless-charging-support | 2025-06-03 (updated 2025-07-14) | Press explainer, not a Samsung page. One cooler maker ships "the included adhesive ring" as the alternative (KryoZon K12) |
| 14 | Peltier coolers need their own power source | KryoZon S9: 30 W, 12 V / 2.5 A, USB-C. ROG cooler: top mode requires "the charger connected". Samsung Community reply: "require that they be plugged into USB" | vendor-statement | KryoZon URL above ; https://www.gsmarena.com/asus_rog_phone_9_pro-review-2765p4.php ; Samsung Community URL in 01 | 2026-08-19 ; late 2024 ; 2026-06-12 | The Fold 7 has one USB-C port; a cooler should run from a power bank or wall adapter, not from the phone |
| 15 | Unfolded, the heat appears at the camera corner, stays in the camera half and barely crosses the hinge | Past 40 °C about 80 s into the test; plateau "a few degrees higher than 40C"; "minimal transference over to the left half" | measured-fold7 | https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened | 2026-08-04 | Fold 7 unfolded, Flir One Pro, 3DMark Solar Bay Extreme Stress Test; room and firmware not stated |
| 16 | At maximum load the top of the Fold 7 is about 20 K above the room and the bottom third only about 7.5 K | Top row 42.1 / 41.5 / 36.9 °C (front), 35.8 / 39.9 / 42.5 °C (back); bottom row 29.4 to 30.0 °C on both faces; room 22 °C | measured-fold7 | https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html | 2025-08-21 (modified 2026-10-05) | Fold 7 12 GB, One UI 8.0; posture (folded or unfolded) and left/right convention of the grids not stated |
| 17 | Where a cooler belongs: the rear glass of the camera half, upper third, beside the camera island; not on the cover-screen half and not across the hinge | position | inferred | from 15 and 16 | - | No teardown text read states the board position; the thermal images are the evidence |
| 18 | Folded against unfolded: only surface temperatures exist, no performance comparison | Folded, seen from the cover screen: 35 to 37 °C near the end of a 10-minute run. Unfolded: past 40 °C at the camera corner within about 80 s | measured-fold7 | Tom's Guide URL in 15 | 2026-08-04 | Different faces of the phone were imaged in the two runs, so the two numbers are not a like-for-like comparison |
| 19 | Room temperature is the one passive lever with a Fold 7 measurement | Wild Life Extreme stability 52%; "as low as 22% when the ambient temperatures were higher" | measured-fold7 | https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html | 2025-07-25 | Fold 7 12 GB; room temperatures not stated |
| 20 | Bare-phone baseline used in the estimate | 45.4% (HotHardware, Wild Life Unlimited, 20 loops); 51.5% (Notebookcheck, Wild Life: 66.8 fps lowest / 129.7 fps best, mean 77.4); 52% (Tech Advisor, Wild Life Extreme) | measured-fold7 | https://hothardware.com/reviews/samsung-galaxy-z-fold7-review?page=2 ; Notebookcheck and Tech Advisor URLs above | 2025-08-04 ; 2025-08-21 ; 2025-07-25 | The device-track notes hold a wider set (45.4 to 66.9%, median 52%) |
| 21 | The Fold 7 dims its screen readily when warm | "will throttle the brightness when the phone heats up, and it does so more readily than competing devices" | community-report | Tech Advisor URL above | 2025-07-25 | Reviewer observation, no temperature given |
| 22 | The inner screen's light output, and so its power, varies threefold with the brightness setting | 419 cd/m² manual maximum; 703 cd/m² with "Additional brightness" (Notebookcheck's wording); 1,333 cd/m² with the sensor in bright light. Cover screen 420 / 693 cd/m² | measured-fold7 | Notebookcheck URL above | 2025-08-21 | No power figure in watts was found for either screen |
| 23 | Samsung's conditions for bypass charging | PD charger of 25 W or more with PPS connected, a game running, battery at 20% or more; charger connected before Gaming Hub is opened; stops when the screen is off or another screen is in front; path Gaming Hub > More > Game Booster > "Pause USB PD charging when gaming"; "Support for this function varies by model" | vendor-statement | https://www.samsung.com/uk/support/apps-services/pause-usb-pd-power-delivery-charging-when-gaming-feature-on-your-galaxy-device/ | 2024-05-21 | No Samsung page naming the Fold 7 or One UI 9 was found. Samsung's older page says charging is "minimising", not zero |
| 24 | Name and conditions on late-2026 firmware are the same | "Pause USB PD charging when gaming" inside Gaming Hub; 25 W or higher with PPS; battery above 20%. One UI 9: "the tools themselves haven't changed" | community-report | https://www.makeuseof.com/dont-game-on-your-galaxy-while-its-charging-except-with-this-feature-on/ ; https://www.engadget.com/2305270/samsung-one-ui-9-coolest-features/ | 2026-10-23 ; 2026-11-07 | Galaxy S26 Ultra (MakeUseOf); One UI 9 feature round-up (Engadget) |
| 25 | The toggle stays greyed out unless "Fast charging" is switched on | "Fast charging" inside Charging settings (Android Police); Settings > Battery and device care > Battery > Charging > Fast charging (TechWiser, older menu layout) | community-report | https://www.androidpolice.com/knew-about-this-battery-saving-setting-sooner/ ; https://techwiser.com/samsungs-bypass-charging-feature-what-is-it-and-how-to-enable-it/ | 2026-05-16 ; 2024-12-24 | Galaxy S25+ (Android Police) |
| 26 | Adding an app to Gaming Hub is not enough: for an app not recognised as a game the battery keeps charging | Toast: "This app isn't a game. Some features will not work."; "Your battery percentage will increase" | measured-other-device | https://www.androidauthority.com/galaxy-s23-bypass-charging-feature-more-phones-3282489 ; https://www.androidauthority.com/phones-with-bypass-charging-support-3509066 ; TechWiser URL above | 2023-11-23 (archive 2026-07-12) ; 2024-12-15 (archive 2026-11-27) ; 2024-12-24 | Android Authority's own testing on Galaxy S23-era phones; not re-tested on One UI 9 |
| 27 | A user with an APK-installed game hit exactly this, and fixed it with the Good Lock module | "it says it isn't a game, and features like USB PD don't work"; "Gaming hub + from good lock helped." | community-report | https://us.community.samsung.com/t5/Gaming/Non-playstore-games-in-gaming-launcher/td-p/3298272 | 2025-07-13 | Device and firmware not stated |
| 28 | Game Booster+ (Good Lock) lets the user mark any installed app as a game, and it runs on One UI 9 | "Game category settings": a list of installed apps with a toggle; One UI 9 support from module version 2.0.00.33; warning that a non-game app "may cause the app to malfunction" | measured-other-device | https://sammyguru.com/game-booster-plus-guide/ ; https://m.gsmarena.com/samsung_launches_game_booster_with_new_features-news-66964.php | 2026-09-24 (modified 2026-10-23) ; 2025-03-15 | Hands-on on a Galaxy S24 on One UI 9 beta; not checked on a Fold 7; no test with a Wine or Switch runner |
| 29 | Users report adding emulators and a PC-port runner through Game Booster+ | "Finally able to add Ship of Harkinian and my emulators to the list!" | community-report | https://m.gsmarena.com/newscomm-66964.php | 2025-03-17 | Reader comment; does not say whether bypass charging then worked |
| 30 | Lead: a manual add to Gaming Hub did not enable bypass charging for GameHub and the Eden emulator | Thread title "Pause USB PD not working on Gamehub and Eden Emulator" | unverified-lead | https://www.reddit.com/r/EmulationOnAndroid/comments/1qpkqd5/pause_usb_pd_not_working_on_gamehub_and_eden | not read | Search snippet only; the site blocks the reader |
| 31 | Measured benefit of bypass charging on the same chip family is small | BGMI, 30 min each, room 25 to 26 °C. Charging: 88.1 fps average, 42 °C maximum. Bypass: 92.3 fps (+4.8%), 41 °C. Both runs "still dropped to 80" fps. Battery rose 44% to 62% during the bypass run | measured-same-soc | https://techibee.in/oneplus-bypass-charging-real-test-does-it-really-improve-gaming-performance/ | 2025-05-21 | OnePlus 13, stock charger, screen recording on, one run each, different start charge (17% vs 44%); bypass only partly active |
| 32 | With Samsung's bypass on, the charger supplies only what the game uses | "the 17W draw dropped to just 6W for the same game" | measured-other-device | https://www.pcmag.com/news/samsung-included-a-charging-bypass-feature-for-gamers-on-galaxy-s23-phones | 2023-02-08 | Galaxy S23 series; PCMag relaying a YouTube measurement (NL Tech). A 2023 guide reads the same 6 W as a trickle charge (ytechb) |
| 33 | No measurement of Samsung's bypass charging on temperature or frame rate was found for a Fold 7 or any Snapdragon 8 Elite Galaxy | Anecdote only: "that area doesn't get nearly as warm in my experience" | community-report | MakeUseOf URL above | 2026-10-23 | Galaxy S26 Ultra; no instrument, no numbers |
| 34 | What One UI does when hot; no numeric battery threshold is published | "the screen brightness and the performance speed will be limited and battery charging will stop"; optimal use 0 to 35 °C; "charging will be limited ... if the temperature goes outside of a certain range" | vendor-statement | https://www.samsung.com/uk/support/mobile-devices/precautions-when-using-the-galaxy-foldable-devices/ ; https://www.samsung.com/uk/support/galaxy-battery/care-and-maintenance/ | 2021-10-11 ; 2026-05-26 | Generic Galaxy and foldable guidance |
| 35 | "Battery protection: Maximum" stops charging at a cap for every app and every charger | "Maximum: Your battery will stop charging when it reaches 80%." Settings > Battery > Battery protection | vendor-statement | https://www.samsung.com/africa_en/support/mobile-devices/galaxy-battery-protection-feature-in-one-ui-6-1/ | 2024-03-22 | One UI 6.1 or later. Android Authority (2023) says charge limits use the same mechanism as bypass charging. Whether the battery current is zero at the cap is not documented |
| 36 | Samsung warns against pressure on the folding screen and against extra films or stickers on it | "Do not apply excessive pressure to it." | vendor-statement | Samsung UK foldable precautions URL above | 2021-10-11 | Relevant to clamps and to cooler weight on a 4.2 mm half |
| 37 | Sellers advise bare glass or a thin case under a cooler | "A cooler pressing against a thick case is cooling the case."; "remove a thick case" | vendor-statement | https://www.griplux.com/pages/phone-cooler-for-gaming ; KryoZon URL above | 2026-10-03 ; 2026-08-19 | No measured case-on against case-off data was found for this phone or chip |
| 38 | The Fold 7 is too thin for a standard telescopic grip without adapters | "there was a gap between the phone and the back of the controller" (Backbone Pro); GameSir G8 Plus or 8BitDo Ultimate Mobile Controller give "more support on the back" | measured-fold7 | https://www.androidcentral.com/phones/samsung-galaxy/color-me-shocked-the-galaxy-z-fold-7-is-an-absolute-beast-for-gaming | 2025-07-22 | Hands-on observation, no numbers |
| 39 | A clip-on cooler and an attachable gamepad exclude each other | "Cannot be used together with gamepads that attach to the smartphone" | measured-other-device | pokde URL above | 2024-10-11 | Cooler Master Cryo; hands-on observation |
| 40 | Lead: telescopic controllers with built-in coolers are sold for tablets | One listing: tablets up to 10 inches, "16W semiconductor cooler"; another: built-in fan, 127 to 180 mm | unverified-lead | https://us.amazon.com/VILCORN-Telescopic-Controller-Compatible-Streaming-Laptop/dp/B0H3ZM3RYY ; https://www.newegg.com/p/232-015M-00044 | not read | Store-listing snippets; no review, no fit check on a Fold 7 |
| 41 | Game Booster+ has per-game CPU and GPU clock limits | "AP clock limitation": separate CPU and GPU sliders from Min to Max, per game | measured-other-device | SammyGuru URL above | 2026-09-24 | Galaxy S24, One UI 9 beta. A cap, not a floor; belongs to the settings track |
| 42 | Lead: Samsung's Thermal Guardian (Good Guardians) may shift the throttle threshold by a couple of degrees | Forum claims of about ±2 °C | unverified-lead | https://r1.community.samsung.com/t5/galaxy-s/thermal-guardian-threshold-not-working/m-p/32552993 | not read | Search snippet only; belongs to the settings track |
| 43 | A Windows game on a Fold 7 in a short hands-on | Fallout 4 through GameHub: never "below 23-25fps", peak about 58 fps | measured-fold7 | Android Central URL in 38 | 2025-07-22 | Stock driver, launch firmware, short session, not a sustained run |
| 44 | The kit's bench is designed for USB, which charges the phone; a bypass arm cannot use that cable | README: "use USB rather than Wi-Fi"; wireless debugging "also works". bench.py reads `current_now` and `voltage_now`; `power_watts` takes the absolute value, so charging and discharging look the same in `power_w` | read-in-source-or-docs | /home/user/Compiler/kit/README.md (lines 16, 45, 142) ; /home/user/Compiler/kit/f7kit/thermal.py (lines 75-98) ; /home/user/Compiler/kit/f7kit/bench.py (line 56) | repository, 2026-12-02 | Samsung: with a non-PD source the battery "will continue to charge according to standard operating procedures" |
| 45 | Estimate: what a good Peltier cooler could buy on a Fold 7 | Multiplier on sustained GPU-bound frame rate about 1.4 (range 1.0 to 1.9). 21 fps bare becomes 30; 30 becomes about 43; cold frame rate needed for a 30 floor falls from about 58 to about 40 | inferred | from 02, 03, 05, 06, 08, 20 | - | Working in "Estimate" below. No Fold 7 measurement |
| 46 | Estimate: what bypass charging could buy | Against charging while playing: 0 to 5% (0 to 1.5 fps at 30) and about 1 °C. Against playing on battery: nothing measurable | inferred | from 07, 31, 32 | - | Working in "Estimate" below |
| 47 | Estimate: charging heat if the firmware did not limit it | 0.55 to 1.65 W extra heat for 11 W into the battery | inferred | from 32 | - | Assumes 85 to 95% charge-path efficiency (my assumption, not sourced). Measured penalties are far smaller (07, 31) |
| 48 | One UI 9.5 is not yet documented; a tipster calls it a "minor" update | Beta expected around early December 2026 | community-report | https://www.engadget.com/2307479/samsung-one-ui-9-5-beta-program-how-to-sign-up/ ; https://www.androidheadlines.com/2026/11/one-ui-9-5-will-be-a-minor-update-as-samsung-focuses-on-historically-biggest-change-with-one-ui-10.html | 2026-11-08 ; 2026-11-09 | Nothing about Game Booster or charging in either page |

## Verbatim quotes

- Trusted Reviews: "only scored 45% for stability with no accessories, but if you use the AeroActive cooler, that score jumps up to a staggering 98.5%".
- HotHardware (ROG Phone 9 Pro): "The AeroActive fan didn't meaningfully change the phone's throttling behavior at 84% stable".
- HotHardware (ROG Phone 9 Pro): "It's moving a lot of air, but the air isn't very warm".
- pokde: "Even the stability rating improved to 71.4%."
- GSMArena (ROG Phone 9 Pro): "holds up for a good 10 minutes before it gets thermally saturated".
- Tom's Guide: "The majority of the heat remained concentrated on the right side of the phone too, with minimal transference over to the left half."
- Tech Advisor: "I even saw a score as low as 22% when the ambient temperatures were higher."
- Samsung UK: "operates only when a PD charger (25W or higher, with Programmable Power Supply support) is connected, a game is running".
- Samsung UK: "the device needs to be connected to a PD charger before launching the Gaming Hub application".
- Android Authority: "This app isn't a game. Some features will not work."
- Samsung US Community: "when I add it, it says it isn't a game, and features like USB PD don't work".
- GSMArena: "finally allows you to add apps to the list and classify them as \"games\"".
- SammyGuru: "Samsung officially added One UI 9 compatibility with Game Booster Plus version 2.0.00.33."
- SammyGuru: "setting a non-game app as a game may cause the app to malfunction".
- Techibee: "the battery still charged during the session, rising from 44% to 62%".
- PCMag: "When turned on, the 17W draw dropped to just 6W for the same game."
- KryoZon: "Cold surfaces can fall below the room's dew point."
- Samsung (battery protection): "Maximum: Your battery will stop charging when it reaches 80%."
- Android Central: "the Fold 7 is so thin that there was a gap between the phone and the back of the controller".

## Measurement tables

### Cooler against no cooler (3DMark stress tests)

| Source | Date | Phone | Cooler | Test | Bare | With cooler | Worst-loop multiplier |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Trusted Reviews | 2024-11-19 | ROG Phone 9 Pro (Snapdragon 8 Elite) | AeroActive Cooler X Pro (Peltier plus fan, made for the phone) | Wild Life Extreme Stress | 45% | 98.5% | 2.19 (from stability) |
| HotHardware | 2024-11-25 | ROG Phone 9 Pro | same | Wild Life Stress | 82% | 84% | 1.02 (from stability) |
| pokde | 2024-10-11 | Galaxy S24 FE | Cooler Master Cryo clip-on | Wild Life Extreme Stress | 48.6% (lowest 1,963) | 71.4% (lowest 2,807) | 1.43 |
| pokde | 2024-10-11 | iPhone 15 Pro Max | same | Wild Life Extreme Stress | 68.7% (lowest 2,487) | 66.8% (lowest 2,818) | 1.13 |
| pokde | 2024-10-11 | iPhone 16 | same | Wild Life Extreme Stress | 71.1% (lowest 2,972) | 72% (lowest 3,061) | 1.03 |
| Wccftech (relayed) | 2026-08-01 | Nubia Z70 Ultra (Snapdragon 8 Elite) | two desktop CPU coolers | Wild Life Extreme Stress | not given | 99% (lowest 6,575) | upper bound |

Pattern: the gain is large where the bare phone falls below about 50% and small where it already holds 70% or more. From the device-track notes (not opened by me): a built-in fan moved the RedMagic 10S Pro's CPU test from 54% to 56%.

### Temperatures with a strong cooler (maker-published, creator-run)

| Workload | Bare, start to finish | KryoZon S9 at maximum, start to finish |
| --- | --- | --- |
| Wild Life, about 20 min | 33 to 43 °C | 13 to 15 °C |
| Wild Life Extreme while charging | 35 to 43 °C | 12 to 23 °C |
| Solar Bay while charging | 35 to 42 °C | 10 to 14 °C |
| 4K60 recording, 30 min: processor | 57 °C | 41 °C |
| 4K60 recording, 30 min: surface maximum | 42.4 °C | 32.9 °C |

Galaxy S25 Ultra, case-free. Source: KryoZon, 2026-08-19.

### Charging against not charging

| Source | Date | Phone | Comparison | Result |
| --- | --- | --- | --- | --- |
| Techibee | 2025-05-21 | OnePlus 13 | BGMI 30 min, charging vs bypass | 88.1 vs 92.3 fps average; 42 vs 41 °C maximum; bypass partly failed |
| pokde | 2024-10-11 | Galaxy S24 FE | Wild Life Extreme, cooler vs cooler plus charging | lowest loop 2,807 vs 2,733 (-2.6%); stability 71.4% vs 69.4% |
| pokde | 2024-10-11 | iPhone 15 Pro Max | same | 2,818 vs 2,726 (-3.3%) |
| pokde | 2024-10-11 | iPhone 16 | same | 3,061 vs 3,098 (+1.2%) |
| PCMag (relaying NL Tech) | 2023-02-08 | Galaxy S23 series | wall draw, same game, bypass off vs on | 17 W vs 6 W |

### Fold 7 surface temperatures at maximum load (Notebookcheck, room 22 °C)

| Face | Top row | Middle row | Bottom row |
| --- | --- | --- | --- |
| Front | 42.1 / 41.5 / 36.9 °C | 37.9 / 35.3 / 33.1 °C | 29.4 / 29.4 / 29.9 °C |
| Back | 35.8 / 39.9 / 42.5 °C | 34.2 / 35.3 / 40.8 °C | 30.0 / 29.6 / 29.5 °C |

## Estimate (inferred; working shown)

1. Bare baseline. Sustained share S0 = lowest loop / best loop. Opened in this session: 45.4%, 51.5%, 52%. I use S0 = 0.52, with 0.45 as the low case.
2. Cooler multipliers m measured on the worst loop: 1.02, 1.03, 1.13, 1.43, 2.19 (table above). The two large values come from phones that fell below 50% when bare. The Fold 7 is in that group, which argues for the upper half of the range. Against that, its heat path to the back glass is poor (no vapour chamber and an air gap, per the device-track notes) and the ROG cooler is made for its phone. I take m = 1.4 as the central value, 1.0 as the floor and 1 / S0 = 1.9 as the ceiling (stability cannot exceed 100%).
3. Cooled share S1 = min(1, S0 x m): central 0.52 x 1.43 = 0.74; low 0.53; high 1.0.
4. Frame rate. A GPU-bound scene that runs at F cold falls to F x S when hot.

| Cold, uncapped | Bare, hot (S = 0.52) | Cooled, central (S = 0.74) | Cooled, range |
| --- | --- | --- | --- |
| 40 fps | 21 fps | 30 fps | 21 to 40 fps |
| 45 fps | 23 fps | 33 fps | 24 to 45 fps |
| 58 fps | 30 fps | 43 fps | 31 to 58 fps |

5. Read the other way: the cold frame rate needed to hold 30 fps falls from 30 / 0.52 = 58 fps to 30 / 0.74 = 40 fps (best case 30 fps, worst case 57 fps).
6. These shares come from uncapped stress tests. A game capped at 30 draws less power than a stress test, so both columns are conservative for a capped game; the ratio between them is what the cooler buys.
7. CPU-bound scenes (FEX translation in GTA V) are not covered: no cooler measurement of CPU clocks under game load exists for this chip beyond GSMArena's chart-only remark.
8. Bypass charging. Measured: +4.8% average fps and -1 °C against charging (OnePlus 13, weak test); -2.6%, -3.3% and +1.2% for charging with a cooler on. So charging costs 0 to 5%, which is 0 to 1.5 fps at 30. Against battery play there is no charging heat to remove, so the gain is about zero.
9. Why the charging penalty is not larger. If 11 W went into the battery (17 W minus 6 W, PCMag) at an assumed 85 to 95% efficiency, 0.55 to 1.65 W of heat would be added, which is large against a phone that sheds only a few watts. The measured penalties are small, so the firmware evidently cuts charge current under load; Samsung says charging "will stop" when the phone is hot.
10. Combined: cooler plus bypass charging is worth about the cooler alone. For a 20 to 30 minute session, play on battery; use bypass charging for sessions long enough to drain the battery.

## Levers

| Lever | How to apply it on a Fold 7 | Expected effect on a 30 fps floor | Grade | Risk |
| --- | --- | --- | --- | --- |
| Cool room | Play at 22 °C or cooler, out of sun | Largest measured passive effect: 52% stability fell to 22% in a hotter room | measured-fold7 (direction); scaling inferred | None |
| Play on battery for 20 to 30 minute sessions | Start above about 60%, unplugged | Avoids a 0 to 5% charging penalty; no heat from charging at all | inferred from measured-other-device | Battery drain; none for the frame rate |
| Bypass charging when plugged in | 25 W or stronger PPS charger connected before opening Gaming Hub; battery at 20% or more; "Fast charging" on; Gaming Hub > Game Booster > "Pause USB PD charging when gaming"; mark the runner as a game in Good Lock > Game Booster+ > "Game category settings"; confirm the battery percentage stays flat | 0 to 5% against charging; about 0 against battery; unlimited session length | measured-same-soc for the size; community-report for the sideloaded path | Marking the runner as a game may put it under Game Booster performance management (untested); Samsung warns a non-game app "may ... malfunction" |
| Charge cap as an app-independent stop | Settings > Battery > Battery protection > Maximum (80%); start the session at the cap | Same as bypass charging if the battery current really is zero at the cap | vendor-statement for the stop; effect inferred | Unverified on a Fold 7; may cycle between charge and discharge |
| Peltier cooler, magnetic mount, unfolded | Adhesive ring or thin magnetic case on the rear glass of the camera half, upper third beside the camera island; phone on a stand; cooler on its own power bank; middle setting | Multiplier about 1.4 on sustained GPU-bound frame rate (1.0 to 1.9); 21 fps becomes 30, 30 becomes about 43 | inferred from measured-same-soc and measured-other-device | Condensation at high settings; 65 to 83 g hanging on a 4.2 mm half; adhesive on the glass; cable; fan noise |
| Clip-on cooler, folded | Clip across the folded phone (72.8 mm) at the camera end; play on the cover screen | Same order as above; the cover screen has fewer pixels to render at native resolution | inferred | Clamp force through the folded inner screen |
| Bare glass under the cooler | Remove the case, or use a thin one | Unmeasured; sellers say a thick case blocks the cooler | vendor-statement | Drop damage |
| Unfolded with the camera half in free air | Stand the phone or hold it by the cover-screen half | Both faces of the hot half shed heat; unmeasured | inferred from thermal images | The inner screen has more pixels than the cover screen |
| Moderate manual brightness | Manual brightness; avoid the extra-brightness option and bright-light auto mode | Unmeasured; panel output varies from 419 to 1,333 cd/m² | inferred | Visibility |
| Desk fan across the back | Aim at the back of the camera half | Unmeasured | community-report (Tom's Guide advice) | None |
| Controller that leaves the hot zone uncovered | Bluetooth pad or a tablet-style grip; not a grip whose back plate covers the camera half | Unmeasured | inferred | A clip-on cooler cannot share the phone with an attached gamepad |
| Measure with the charge state under control | Bench over USB only with charging stopped (charge cap); bypass arm over wireless debugging; log the battery current sign | Removes a hidden heat source from every "bare phone" run | read-in-source-or-docs | Wireless polling may overrun the frame window |

## Contradictions with the earlier reports

1. Report 07 §3.5 suggests testing a clip-on Peltier cooler "on the cover side". Thermal images show the heat in the camera half with "minimal transference" across the hinge. The cooler belongs on the rear glass of the camera half.
2. Report 01 §6 says bypass charging "needs the app to be added to Samsung's Gaming Hub". That is not sufficient: an app not recognised as a game still charges. It has to be classified as a game (Game Booster+).
3. Report 10 (unchecked) calls a Peltier cooler plus "Pause USB Power Delivery" mandatory and ties a locked 40 fps to bypass charging. No source shows bypass charging adding frame rate beyond 0 to 5%, and against battery play it adds none.
4. Report 08 §4.1 lists bypass charging in the "best today" GTA V settings. For the 20 to 30 minute target, battery play is the cleaner choice; bypass charging is for longer sessions. Report 11 already says not to use it for "sustained" numbers; that stands.
5. Reports 03 (B8) and 11 (§9) plan a bypass-charging arm, and the kit README asks for a USB connection. One port cannot do both.
6. Confirmed: the charger and battery conditions (25 W, PPS, 20%); no cooler measurement on a Fold 7; the Fold 7 has no built-in magnets. A guide of 15 October 2026 (gamehelptech.com) still says 21%; Samsung's page says "20% or more", so the README correction stands.
7. Refined: the setting is named "Pause USB PD charging when gaming" on current firmware, not "Pause USB Power Delivery"; the charger must be connected before Gaming Hub is opened; "Fast charging" must be on.

## Dead ends

- Cooler on a Fold 7, Fold 5/6, OnePlus Open or Pixel Fold: no measurement (four searches).
- Samsung bypass charging measured on temperature or frame rate, any Galaxy: none readable. Lead not read: YouTube "Bypass charging = better performance? Samsung Galaxy S24 Ultra battery bypass feature test" (https://www.youtube.com/watch?v=YvAWT-zIWhQ).
- A Samsung page naming the Fold 7 or One UI 9 for bypass charging: none. Samsung only says support "varies by model".
- Bypass charging with GameNative, Banana Native or any Wine or Switch runner after game classification: no source. The one Reddit thread on GameHub and Eden could not be read.
- Numeric battery-temperature thresholds for charge limiting or throttling on One UI: Samsung publishes none.
- Display power in watts for the Fold 7 at a given brightness: not found.
- Case on against case off on a Snapdragon 8 Elite phone: none. Lead not read: GSMArena's Oppo Find X5 Pro Ice-Skin case test.
- Desk fan, metal stand, airplane mode or Wi-Fi against 5G: no measured effect on throttling found.
- Folded against unfolded stress test: none.
- Controller grip with a built-in cooler checked on a Fold 7: none; store listings only.
- One UI 9 or 9.5 changes to bypass charging: none found.
- Tufts ISPASS 2021 paper on ambient temperature and throttling: the PDF timed out.
- Access: kryozon.com and androidauthority.com do not resolve through the session's direct fetch tool; both were read through the research reader (Android Authority as archive copies). Search engines behind the research tool failed for part of the session.

## Open questions

1. Does a magnetic Peltier cooler on the camera half lift the Fold 7's floor, given the low skin-temperature ceiling and the internal air gap? Arms: bare, cooler at a middle setting, folded and unfolded.
2. Does "Pause USB PD charging when gaming" show as supported on SM-F966U1 with One UI 9, and does it engage for GameNative and Banana Native once they are marked as games? Check that the battery current is near zero.
3. Does marking the runner as a game change what Game Booster does to it (resolution, frame cap, clocks)? A/B on battery with the classification on and off.
4. At the "Maximum" charge cap, is the battery current zero during play, or does the phone cycle?
5. Does PPS pass through a cooler's pass-through port or a USB-C hub, so that adb and a PPS charger can share the port?
6. Folded against unfolded: which holds a higher floor?
7. How much does a thin magnetic case cost against an adhesive ring on bare glass?
8. In CPU-bound scenes, does cooling the back glass lift CPU clocks?

## Sources

| Source | URL | Date |
| --- | --- | --- |
| Trusted Reviews, ROG Phone 9 Pro Edition review | https://www.trustedreviews.com/reviews/asus-rog-phone-9-pro-edition | 2024-11-19 |
| HotHardware, ROG Phone 9 Pro review, page 2 | https://hothardware.com/reviews/asus-rog-phone-9-pro-review?page=2 | 2024-11-25 (archive 2026-11-17) |
| GSMArena, ROG Phone 9/9 Pro review, page 4 | https://www.gsmarena.com/asus_rog_phone_9_pro-review-2765p4.php | undated (late 2024) |
| Android Authority, ROG Phone 9 Pro review (no cooler numbers) | https://www.androidauthority.com/asus-rog-phone-9-pro-review-3496879/ | 2024-11-19 (archive 2026-11-26) |
| pokde, Cooler Master Cryo review | https://pokde.net/review/cooler-master-cryo-phone-cooler-review | 2024-10-11 |
| Wccftech, dual CPU cooler modification | https://wccftech.com/dual-cpu-cooler-snapdragon-hardware-mod-3dmark-stability/ | 2026-08-01 |
| KryoZon, Galaxy S25 Ultra cooling test with the S9 | https://www.kryozon.com/blogs/cooling-hub/galaxy-s25-ultra-cooling-test-gaming-and-4k60-results-with-the-kryozon-s9 | 2026-08-19 |
| Griplux, phone cooler guide | https://www.griplux.com/pages/phone-cooler-for-gaming | 2026-10-03 |
| Samsung US Community, "Zfold 7 Heat Fan" | https://us.community.samsung.com/t5/Fold-Flip-Phones/Zfold-7-Heat-Fan/m-p/3591364 | 2026-06-12 |
| Tom's Guide, thermal camera comparison | https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened | 2026-08-04 |
| Notebookcheck, Galaxy Z Fold7 review | https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html | 2025-08-21 (modified 2026-10-05) |
| Notebookcheck, Fold7 reparability | https://www.notebookcheck.net/Samsung-Galaxy-Z-Fold7-What-is-the-actual-state-of-reparability.1093355.0.html | 2025-08-25 |
| HotHardware, Galaxy Z Fold7 review, page 2 | https://hothardware.com/reviews/samsung-galaxy-z-fold7-review?page=2 | 2025-08-04 |
| Tech Advisor, Galaxy Z Fold 7 review | https://www.techadvisor.com/article/2840708/samsung-galaxy-z-fold-7-review.html | 2025-07-25 |
| Android Authority, foldables and overheating | https://www.androidauthority.com/foldable-phones-overheating-problems-benchmark-results-3682364 | 2026-07-06 (archive 2026-09-07) |
| Android Central, Fold 7 and Qi2 | https://www.androidcentral.com/phones/samsung-galaxy/samsung-galaxy-z-fold-7-qi2-wireless-charging-support | 2025-06-03 (updated 2025-07-14) |
| Android Central, Fold 7 as a gaming handheld | https://www.androidcentral.com/phones/samsung-galaxy/color-me-shocked-the-galaxy-z-fold-7-is-an-absolute-beast-for-gaming | 2025-07-22 |
| Samsung UK, "Pause USB PD charging when gaming" | https://www.samsung.com/uk/support/apps-services/pause-usb-pd-power-delivery-charging-when-gaming-feature-on-your-galaxy-device/ | 2024-05-21 |
| Samsung UK, "What is the Pause USB Power Delivery feature?" | https://www.samsung.com/uk/support/mobile-devices/what-is-the-pause-usb-power-delivery-feature/ | 2024-02-06 |
| Samsung Philippines Community, moderator reply on conditions | https://community.samsung.com/ph/conversations/galaxy-s/pause-usb-power-not-working/r1_21709359 | 2023-04-13 |
| Android Authority, Samsung bypass charging | https://www.androidauthority.com/galaxy-s23-bypass-charging-feature-more-phones-3282489 | 2023-11-23 (archive 2026-07-12) |
| Android Authority, phones with bypass charging | https://www.androidauthority.com/phones-with-bypass-charging-support-3509066 | 2024-12-15 (archive 2026-11-27) |
| TechWiser, Samsung bypass charging | https://techwiser.com/samsungs-bypass-charging-feature-what-is-it-and-how-to-enable-it/ | 2024-12-24 |
| Android Police, bypass charging on a Galaxy S25+ | https://www.androidpolice.com/knew-about-this-battery-saving-setting-sooner/ | 2026-05-16 |
| MakeUseOf, bypass charging on a Galaxy S26 Ultra | https://www.makeuseof.com/dont-game-on-your-galaxy-while-its-charging-except-with-this-feature-on/ | 2026-10-23 |
| Samsung US Community, non-Play-Store games in Gaming Hub | https://us.community.samsung.com/t5/Gaming/Non-playstore-games-in-gaming-launcher/td-p/3298272 | 2025-07-13 |
| GSMArena, Game Booster+ launch, and reader comments | https://m.gsmarena.com/samsung_launches_game_booster_with_new_features-news-66964.php ; https://m.gsmarena.com/newscomm-66964.php | 2025-03-15 ; 2025-03-15 to 18 |
| SammyGuru, Game Booster Plus guide | https://sammyguru.com/game-booster-plus-guide/ | 2026-09-24 (modified 2026-10-23) |
| Techibee, OnePlus 13 bypass charging test | https://techibee.in/oneplus-bypass-charging-real-test-does-it-really-improve-gaming-performance/ | 2025-05-21 |
| PCMag, Galaxy S23 charging bypass | https://www.pcmag.com/news/samsung-included-a-charging-bypass-feature-for-gamers-on-galaxy-s23-phones | 2023-02-08 |
| YTECHB, Pause USB Power Delivery guide | https://www.ytechb.com/pause-usb-power-delivery-on-samsung/ | 2023-02-16 |
| Gamehelp, bypass charging guide (says 21%; not used for any claim) | https://gamehelptech.com/enable-bypass-charging-on-samsung-phones/ | 2026-10-15 |
| Samsung UK, precautions for foldable devices | https://www.samsung.com/uk/support/mobile-devices/precautions-when-using-the-galaxy-foldable-devices/ | 2021-10-11 |
| Samsung UK, battery care and maintenance | https://www.samsung.com/uk/support/galaxy-battery/care-and-maintenance/ | 2026-05-26 |
| Samsung, Battery protection in One UI 6.1 | https://www.samsung.com/africa_en/support/mobile-devices/galaxy-battery-protection-feature-in-one-ui-6-1/ | 2024-03-22 |
| Engadget, One UI 9 features | https://www.engadget.com/2305270/samsung-one-ui-9-coolest-features/ | 2026-11-07 |
| Engadget, One UI 9.5 beta | https://www.engadget.com/2307479/samsung-one-ui-9-5-beta-program-how-to-sign-up/ | 2026-11-08 |
| Android Headlines, One UI 9.5 "minor" | https://www.androidheadlines.com/2026/11/one-ui-9-5-will-be-a-minor-update-as-samsung-focuses-on-historically-biggest-change-with-one-ui-10.html | 2026-11-09 |
| Repository: kit README, bench and thermal modules | /home/user/Compiler/kit/README.md ; /home/user/Compiler/kit/f7kit/bench.py ; /home/user/Compiler/kit/f7kit/thermal.py | 2026-12-02 |
| Repository: earlier reports | /home/user/Compiler/research/01, 02, 03, 07, 08, 10, 11 | 2026-11-30 |
| Device-track notes used for cross-reference only | device-fold7-thermal-envelope.md | 2026-12-02 |
