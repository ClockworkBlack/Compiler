# Evidence W6: Charging and battery heat

One research pass gathered these findings and a second, skeptical pass tried to refute each one against its sources. Where the second pass corrected a finding, the corrected wording is shown and the first wording is dropped.

| ID | Finding | Kind | Applies to | Re-check | What it means for the fix |
|---|---|---|---|---|---|
| W6-1 | Samsung's Battery protection, Maximum mode, stops charging at a chosen 80, 85, 90 or 95 %; after that "the device runs directly on charger power" and charging restarts 2 % lower. Samsung sets no game or charger condition, and the same-chip driver confirms a plain "charging off" state. This gives a sideloaded runner bypass-like power without Game Booster. | documented | Samsung One UI general (One UI 7 and later); the limit choice is confirmed on the Fold 7 by GSMArena; driver read on the S25+ (same chip) | confirmed | When the phone must stay plugged in, set Battery protection to Maximum 80 % and start at or above the limit on a 25 W PPS charger; confirm "not charging" and near-zero battery current. |
| W6-2 | A 30-minute session needs no charger: the Fold 7's 4,400 mAh battery holds about 17 Wh, and 30 minutes at even 8 W uses under a quarter. Samsung lists "using demanding apps while fast charging" as a cause of heating and tells users to unplug when the phone is hot. Unplugged play removes all charging heat. | inferred | Fold 7 direct (battery size); Samsung One UI general (advice); the watt-hour figure is my arithmetic | confirmed | Make unplugged play the default for the 30-minute targets: charge beforehand, unplug, let the battery fall to 35 C or less, then start. Keep the kit's "not charging" start rule. |
| W6-3 | One owner reported a hand-added APK "isn't a game, and features like USB PD don't work" and that "Gaming hub + from good lock helped". A Samsung Care Ambassador names Game Booster+ > Game category settings as the way to class an app as a game. Nobody has shown Pause USB PD engaging for an app classed that way; untested on this runner and on a Fold 7. | user reports | Samsung One UI general (One UI 7 and 8.x owners of S-series phones); not confirmed on the Fold 7 | corrected | — |
| W6-4 | Pause USB PD needs a game running on screen, a USB PD charger with PPS rated 25 W or more, and battery at 20 % or more; turning the screen off or switching apps ends it. The switch is under Gaming Hub > More > Game Booster, or the in-game Game Booster settings; Samsung Taiwan shows Settings > Advanced features > Game Booster settings on the S25. | documented | Samsung One UI general; the Taiwan path is for the S25 (same chip); the exact One UI 8.x path on the Fold 7 was not verified | confirmed | If bypass is tried: 25 W PPS charger on a USB-C to USB-C cable, plugged in before opening Gaming Hub, battery above 20 %, Do Not Disturb on so a call cannot end it. |
| W6-5 | In Samsung's same-chip battery driver (S25+ table), charge current with the screen on is cut to 3.4 A at a skin estimate of 38.0 C and 2.2 A at 40.0 C; at a battery temperature of 42.0 C the charge voltage drops to 4.20 V and above that voltage the charger's converter is switched off; at 50.0 C and at 0 C charging stops. | read in source | same chip (Snapdragon 8 Elite, Galaxy S25+ device tree; the Fold 7's own table was not found in any public mirror) | confirmed | Treat a plugged-in battery at 42 C as the stop line and 38 C skin as where charging already degrades; never count on topping up during play; log battery temperature so the report can show these lines. |
| W6-6 | Samsung's bypass does not disconnect the battery. The driver records the charge level when bypass starts and steers the PPS charger's voltage so battery current stays within about 0.5 A of zero. It needs a PPS-type source and a level above 20.0 %, starts about 5 s later, and keeps reporting "charging". Charge-limit and overheat states override it. | read in source | same chip (Samsung's common battery driver in the S25+ kernel; the same code handles two-cell phones) | confirmed | Verify bypass by numbers, not the icon: plugged in, battery current near zero, level steady for 10 minutes. Small charge and discharge swings are normal and are not a fault to chase. |
| W6-7 | No published test gives degrees for gaming on battery against charging against bypass on a Samsung phone. Only power was measured: on a Galaxy S22+ in Call of Duty Mobile the charger's draw fell from about 18 W to about 6 W with bypass on. A Pixel 8 Pro held at its 80 % limit drew 7.6 W from the port in 3DMark. | measured | Samsung One UI general (S22+, 2023) and other (Pixel 8 Pro); nothing for the Fold 7 or the Snapdragon 8 Elite | confirmed | Measure it on the Fold 7: three 30-minute runs of one scene from the same cool start (unplugged; charging; plugged with charging stopped). Compare frame rate, clock caps and battery temperature. Promise no degrees until then. |
| W6-8 | A Galaxy S25 Ultra (vapor chamber, about 43 W peak) reached 35.3 C maximum and 32.4 C average battery temperature during a full charge; room temperature not stated. The Fold 7 takes 54 % in 30 minutes and 1 h 26 min to full at 25 W, about 2 C cooler than the Fold 6. No source gives the Fold 7's battery temperature after charging or its cool-down time: measure it. | measured | same chip (S25 Ultra temperature, room temperature not stated); Fold 7 direct (charge times) | corrected | — |
| W6-9 | No Samsung page names the Fold 7 for Pause USB PD. Signs it is there: Samsung Gulf's 2026 page lists the "Galaxy Z Fold" family and S25, Samsung Taiwan documents it on the S25, Fold 6 owners have it, and the common driver handles it for two-cell phones. Owners also report it breaking after One UI 8.5 and a Fold 6 running hotter with it on. | unverified | Fold 7 direct (open question); evidence comes from the same chip (S25), the Fold 6 and an S24 Ultra on One UI 8.5 | confirmed | Check on the phone: with a 25 W PPS charger connected, look for the switch under Gaming Hub > More > Game Booster. If Game Booster misbehaves after an update, clear its storage. Keep bypass optional and A/B tested. |
| W6-10 | Limits for the report: Samsung states an ambient range of 0 to 35 C. Lithium-ion cells may be charged from 0 to 45 C and discharged up to 60 C, never charged below freezing. A year at 40 C leaves about 65 % capacity when full against 85 % at 40 % charge. Android Authority treats 40 C as the ceiling for battery health. | documented | Samsung One UI general (ambient range); Android general (lithium-ion limits from a standard secondary reference, not a Samsung source) | confirmed | State in the report: never charge a battery below 0 C (no fridge or ice before plugging in), never let a plugged-in phone pass 45 C, keep the battery under 40 C in play, use an 80 % limit. |
| W6-11 | The session log cannot say whether the phone was charging: the runner shows battery data on its overlay but does not log it. Android gives any app battery current, temperature and plug type without root (Samsung kernels may report mA rather than microamps). The kit's charging check already advises the 80 % limit and passes a USB port; battery-current watts are only valid unplugged. | documented | Android general; this project's runner and kit | corrected | — |
| W6-12 | Wireless charging is the worst case: Samsung says the phone heats "especially when using wireless or fast chargers", a lab study measured about 3.5 C more than wired on an iPhone 8 Plus, bypass needs a wired PPS source, and the Fold's coil sits in the processor's half. Fast charging switches are under Settings > Battery > Charging settings; off means ordinary 5 V power. | documented | Samsung One UI general; Fold 7 direct for the switch path and coil position; other (iPhone 8 Plus) for the measurement; same chip for the driver reading | confirmed | Never play on a wireless pad or straight after wireless charging. Leave the fast charging switch alone unless topping up shortly before play, when turning it off lowers charging power. |

## Sources and re-check notes

**W6-1**

- https://www.samsung.com/uk/support/galaxy-battery/battery-protection-tips/ (26 May 2026): "After reaching the limit, the device runs directly on charger power." and "When the battery decreases by about 2% from the selected charging limit, charging automatically starts again."
- a working file line 511: "sec_bat_set_charging_status(battery, POWER_SUPPLY_STATUS_NOT_CHARGING);" and lines 512-514 "SEC_BAT_CHG_MODE_CHARGING_OFF" (mirror of Samsung's S25+ kernel, https://github.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q commit 72b1dfeb, 20 Sep 2026)
- https://m.gsmarena.com/samsung_galaxy_z_fold7-review-2856p3.php (Fold 7 review, 2025): "you can limit the charging to 80, 85 or 90%. Or you can also turn off fast charging altogether."
- Re-check (confirmed): Samsung UK page (26 May 2026) read: "After reaching the limit, the device runs directly on charger power." No game or charger condition. Kernel sb_full_soc.c lines 502-514 read: NOT_CHARGING plus CHARGING_OFF. Caveats: with the HIGHSOC event the vote is BUCK_OFF (phone runs from battery while plugged); power comes through the switching charger, so some converter heat stays; no temperature measurement; GSMArena lists only 80/85/90 for the Fold 7. Documented; Samsung One UI general.
  - https://www.samsung.com/uk/support/galaxy-battery/battery-protection-tips/
  - a working file:502-514
  - https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p3.php

**W6-2**

- https://www.sammobile.com/news/galaxy-z-fold-7-vs-fold-6-charging-test-same-specs-different-results/ (17 July 2025): "the same dual battery capacity of 4,400mAh and the same 25W wired charging speed"
- https://www.samsung.com/in/support/mobile-devices/what-to-do-when-your-samsung-galaxy-device-heats-up-while-in-use/ (20 Oct 2026): "Charging: Damaged or non-genuine charger or cable, foreign objects on the charging pad, or using demanding apps while fast charging"
- https://www.samsung.com/uk/support/mobile-devices/prevent-overheating-galaxy-device/ (19 Aug 2026): "Unplug the charger, close all running apps, and allow the device to cool completely before resuming charging."
- https://www.androidauthority.com/pixel-bypass-charging-3507373/ (10 Dec 2024, load scale on another phone): "3DMark benchmark: 7.6W"
- Re-check (confirmed): SamMobile (17 July 2025) read: "same dual battery capacity of 4,400mAh". Samsung India (20 Oct 2026) and UK (19 Aug 2026) quotes read and exact. Arithmetic holds: about 17 Wh; 8 W for 30 min is 23.5 %. The 8 W figure is from a Pixel; even at 15 W it is 44 %, so the conclusion stands. Inferred; Fold 7 direct for capacity.
  - https://www.sammobile.com/news/galaxy-z-fold-7-vs-fold-6-charging-test-same-specs-different-results/
  - https://www.samsung.com/in/support/mobile-devices/what-to-do-when-your-samsung-galaxy-device-heats-up-while-in-use/
  - https://www.samsung.com/uk/support/mobile-devices/prevent-overheating-galaxy-device/

**W6-3**

- https://us.community.samsung.com/t5/Gaming/Non-playstore-games-in-gaming-launcher/m-p/3298272 (13 July 2025): "Right now, when I add it, it says it isn't a game, and features like USB PD don't work" and the selected answer "Gaming hub + from good lock helped."
- https://us.community.samsung.com/t5/Samsung-Apps-and-Services/Why-cant-you-add-apps-to-game-booster/m-p/3236105 (15 May 2025): "One feature of Game Booster+ is \"Game category settings\". Click on that and it will allow you to set a different app as a game."
- https://www.androidauthority.com/samsung-game-booster-plus-one-ui-7-hands-on-3535098 (14 Mar 2025, archive copy): "you can now classify non-game apps as games."
- Re-check (corrected): Thread read (13 July 2025): "it says it isn't a game, and features like USB PD don't work"; the selected answer is only "Gaming hub + from good lock helped." It does not name Game Booster+ or say USB PD then worked. Another reply says recognition fails only "sometimes". Ambassador quote on Game category settings read and exact. No source shows bypass engaging for a hand-classed app. User-reports; Samsung One UI general.
  - https://community.samsung.com/us/conversations/gaming/Non-playstore-games-in-gaming-launcher/us_3298272
  - https://community.samsung.com/us/conversations/samsung-apps-and-services/Why-cant-you-add-apps-to-game-booster/us_3235955
  - https://www.samsung.com/uk/support/mobile-devices/what-is-the-pause-usb-power-delivery-feature/

**W6-4**

- https://www.samsung.com/my/support/apps-services/pause-usb-pd-power-delivery-charging-when-gaming-feature-on-your-galaxy-device/ (23 Mar 2024): "this feature operates only when a PD charger (25W or higher, with Programmable Power Supply support) is connected, a game is running, and the battery holds a charge of 20% or more."
- https://www.samsung.com/uk/support/mobile-devices/what-is-the-pause-usb-power-delivery-feature/ (6 Feb 2024): "Actions such as turning off the screen or switching to another screen not running games may cause the feature to turn off automatically."
- https://www.samsung.com/tw/support/mobile-devices/how-to-turn-on-galaxy-s25-and-pause-usb-pd-charging-during-gaming/ (18 Mar 2025): "只有低於 20% 時才會對電池充電"
- https://r2.community.samsung.com/t5/Galaxy-S/Pause-PD-Charging/m-p/22218331 (30 May 2026): "when I'm playing games, someone calls me, then its stop working PD Charging"
- Re-check (confirmed): Samsung Malaysia (23 Mar 2024), UK (6 Feb 2024) and Taiwan (18 Mar 2025, S25) pages read; all quotes exact, including "a PD charger (25W or higher, with Programmable Power Supply support) is connected, a game is running, and the battery holds a charge of 20% or more" and the Gaming Hub > More > Game Booster path. The One UI 8.5 thread (30 May 2026) read; the "someone calls me" line was cut off in my copy. Documented; Samsung One UI general.
  - https://www.samsung.com/my/support/apps-services/pause-usb-pd-power-delivery-charging-when-gaming-feature-on-your-galaxy-device/
  - https://www.samsung.com/uk/support/mobile-devices/what-is-the-pause-usb-power-delivery-feature/
  - https://www.samsung.com/tw/support/mobile-devices/how-to-turn-on-galaxy-s25-and-pause-usb-pd-charging-during-gaming/
  - https://community.samsung.com/in/conversations/galaxy-s/Pause-PD-Charging/r2_22209418

**W6-5**

- a working file line 266: "battery,temp_table_LRP_25W = <0x19a 0x190 0x184 0x17a 0x190 0x186 0x17c 0x172 0x6a4 0xd48 0x44c 0x898>;"
- same file lines 94-95 and 241: "battery,wire_warm_overheat_thresh = <0x1f4>;" "battery,wire_normal_warm_thresh = <0x1a4>;" "battery,high_temp_float = <0x1068>;"
- same tree, drivers/battery/common/sec_battery_thermal.c lines 1695-1696: "sec_bat_set_health(battery, POWER_SUPPLY_HEALTH_OVERHEAT);" "sec_bat_set_charging_status(battery, POWER_SUPPLY_STATUS_NOT_CHARGING);" (https://github.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q commit 72b1dfeb, 20 Sep 2026)
- https://www.samsung.com/sg/support/mobile-devices/why-samsung-mobile-device-stops-charging-when-it-is-not-fully-charged/ (21 Aug 2024): "If the battery is heated above a certain temperature, the device might automatically stop charging."
- Re-check (confirmed): Device tree line 266 and table layout (sec_battery_dt.c lines 186-197) read: screen on, 38.0 C gives 1700/3400 mA, 40.0 C gives 1100/2200 mA. Lines 94-95, 241: 50.0 C, 42.0 C, 4200 mV. sec_battery_thermal.c lines 1679-1759 read: WARM votes BUCK_OFF above 4.20 V, OVERHEAT stops charging. Limits: "skin estimate" is a reading of "LRP"; zones apply only when plugged in; S25+ Korean table, not the Fold 7. Read-in-source; same chip.
  - a working file:94-95,241,266
  - a working file:1550-1574,1679-1759
  - a working file:186-197

**W6-6**

- a working file line 135: "if (!is_pd_apdo_wire_type(pt->cable_type))"; line 261: "#define PT_ADJ_CURR 500"; lines 636-637: "pt_log(\"prevent charging status\\n\"); value->intval = POWER_SUPPLY_STATUS_CHARGING;"
- same tree, arch/arm64/boot/dts/samsung/pa/pa2q/pa2q_kor_singlex_w00_r10.dts lines 515-521: "pass-through { start_delay = <0x1388>; ... min_cap = <0xc8>; fixed_sc_cap = <0x384>; max_icl = <0xbb8>; };"
- same tree, drivers/battery/common/sec_battery.c line 10194: "battery->chgen_vote = sec_vote_init(\"CHGEN\", SEC_VOTE_MIN, VOTER_MAX,"
- https://us.community.samsung.com/t5/Samsung-Apps-and-Services/Pause-USB-PD-charging-when-gaming/m-p/3025291 (4 Oct 2024): "the battery status shows that it's charging"
- https://eu.community.samsung.com/t5/galaxy-s25-series/auto-charge-and-discharge-problem-while-quot-pause-usb-pd/td-p/11758505 (20 Feb 2025, S25 Ultra): "WHEN ENABLED AUTO CHARGE AND DISCHARGE PROBLEM WHILE GAMING"
- Re-check (confirmed): sb_pass_through.c read: check_state lines 124-152 (PPS-type cable, status CHARGING, level above min_cap), PT_ADJ_CURR 500 at line 261, forced CHARGING status at lines 626-641; device tree lines 515-521 give 5000 ms and 20.0 %. CHGEN vote is SEC_VOTE_MIN (sec_battery.c line 10194). Nuance: the 0.5 A loop runs only in the adjust phase; above 90 % it alternates charging and bypass at 5 V. Read-in-source; same chip.
  - a working file:124-152,261-354,626-641,665-800
  - a working file:10194
  - https://community.samsung.com/uk/conversations/galaxy-s25-series/auto-charge-and-discharge-problem-while-quot-pause-usb-pd/eu_11758505
  - https://community.samsung.com/us/conversations/samsung-apps-and-services/Pause-USB-PD-charging-when-gaming/us_3025291

**W6-7**

- https://www.sammobile.com/news/how-to-enable-samsung-battery-charging-bypass-feature-galaxy-phones-for-cooler-gaming-sessions (15 Feb 2023): "the power draw from the charger dropped down to around 6W as opposed to 18W when it was disabled."
- https://www.androidauthority.com/pixel-bypass-charging-3507373/ (10 Dec 2024, archive copy): "Geekbench 6 benchmark: 4.6W" "3DMark benchmark: 7.6W"
- Search result of 2 Dec 2026 (second engine summary): "found no controlled test that measures degrees for Samsung's bypass charging against the 'Pause USB Power Delivery' setting"
- Re-check (confirmed): SamMobile (15 Feb 2023) read: "the power draw from the charger dropped down to around 6W as opposed to 18W when it was disabled." My own two searches on 2 Dec 2026 found guides only and no controlled temperature test of Samsung bypass. The Pixel article was not re-read. An absence claim: true as far as searches reach. Measured (power only); Samsung One UI general (S22+).
  - https://www.sammobile.com/news/how-to-enable-samsung-battery-charging-bypass-feature-galaxy-phones-for-cooler-gaming-sessions

**W6-8**

- https://www.androidauthority.com/are-fast-charging-phones-bad-3532079/ (14 Mar 2025, archive copy): "Samsung Galaxy S25 Ultra / Max Internal Temperature 35.3 °C / Average Internal Temperature 32.4 °C"
- https://www.sammobile.com/news/galaxy-z-fold-7-vs-fold-6-charging-test-same-specs-different-results/ (17 July 2025): "30 minutes: 54% on Galaxy Z Fold 7" and "reached 100% battery charge in nearly 1 hour and 26 minutes"
- https://www.gizmochina.com/2025/07/17/galaxy-s25-ultra-vs-z-fold7-vs-fold6-charging-test/ (17 July 2025): "the Z Fold7 also ran cooler during charging, averaging around 2°C lower than the Fold6."
- kit/f7kit/heat.py line 18: "BATTERY_OK_C = 35.0"
- Re-check (corrected): Android Authority table read (archive copy): S25 Ultra 35.3 C max, 32.4 C average, 42.7 W peak. The article does not state room temperature, charger or that the phone was idle. SamMobile and Gizmochina Fold 7 figures read and exact (54 % at 30 min; 1 h 26 min; "around 2°C lower than the Fold6"). No absolute Fold 7 temperature exists; a second search found none. Measured; same chip for degrees, Fold 7 direct for times.
  - https://www.androidauthority.com/are-fast-charging-phones-bad-3532079/
  - https://www.sammobile.com/news/galaxy-z-fold-7-vs-fold-6-charging-test-same-specs-different-results/
  - https://www.gizmochina.com/2025/07/17/galaxy-s25-ultra-vs-z-fold7-vs-fold6-charging-test/
  - kit/f7kit/heat.py:18

**W6-9**

- https://www.samsung.com/ae/support/mobile-devices/what-is-the-pause-usb-pd-charging-when-gaming-feature/ (1 July 2026): "including the Galaxy S24, Galaxy S25, Galaxy S26, Galaxy Z Fold, Galaxy Z Flip, and Galaxy A series"
- https://www.samsung.com/us/support/answer/ANS10002536/ (14 Jan 2026): "This option is available on the Galaxy S24 series, Galaxy S23 series, S22 series, Tab S8 series, Z Flip4, Z Fold4, A53, and A23."
- https://r2.community.samsung.com/t5/Galaxy-Z/Heating-Issue-On-Fold-6/td-p/19630736 (30 May 2025): "Don't enable that it causes heating issue in fold 6"
- https://r2.community.samsung.com/t5/Galaxy-S/Pause-PD-Charging/m-p/22218331 (30 May 2026): "Pause PD charging stops working in S24 Ultra after the 8.5 update"
- a working file lines 1528-1531 (inside CONFIG_DUAL_BATTERY): "else if (chg_mode == SEC_BAT_CHG_MODE_PASS_THROUGH) {" ... "// dc pass_through"
- Re-check (confirmed): Holds as an open question. Samsung Gulf (1 July 2026) read: names "Galaxy Z Fold" family only, and lists "The device is not overheating" as a condition; the page reads like generated text. Samsung US (14 Jan 2026) list stops at Z Fold4. Fold 6 thread (30 May 2025) read: the switch exists there; heat complaint has no measurement. Three searches found no Fold 7 owner report. Unverified; Fold 7 direct.
  - https://www.samsung.com/ae/support/mobile-devices/what-is-the-pause-usb-pd-charging-when-gaming-feature/
  - https://www.samsung.com/us/support/answer/ANS10002536/
  - https://community.samsung.com/in/conversations/galaxy-z/Heating-Issue-On-Fold-6/r2_19630736
  - a working file:1505-1531

**W6-10**

- the research notes line 178, quoting https://www.samsung.com/us/support/answer/ANS10002887 (24 July 2024): "ambient temperatures between 32 and 95 degrees Fahrenheit"
- https://batteryuniversity.com/article/bu-410-charging-at-high-and-low-temperatures (updated 22 Mar 2026): "Li-ion / 0°C to 45°C (32°F to 113°F) / –20°C to 60°C (–4°F to 140°F) / No charge permitted below freezing."
- https://batteryuniversity.com/article/bu-808-how-to-prolong-lithium-based-batteries (updated 16 Jan 2026): "40°C / 85% (after 1 year) / 65% (after 1 year)"
- https://www.androidauthority.com/are-fast-charging-phones-bad-3532079/ (14 Mar 2025): "40°C is the upper limit acceptable peak temperature for long-term battery health"
- Re-check (confirmed): Battery University BU-410 (22 Mar 2026) and BU-808 (16 Jan 2026) read; quotes exact. BU-808's 85 % / 65 % row is a one-year STORAGE table, not hours of play. Android Authority 40 C quote read. Samsung's 32 to 95 F range not re-fetched; W1.verify.md line 70 records it as seen. The 45 C rule is the generic cell limit; Samsung's S25+ driver charges up to 50 C. Documented; Android general.
  - https://batteryuniversity.com/article/bu-410-charging-at-high-and-low-temperatures
  - https://batteryuniversity.com/article/bu-808-how-to-prolong-lithium-based-batteries
  - https://www.androidauthority.com/are-fast-charging-phones-bad-3532079/
  - the research notes:69-70

**W6-11**

- https://developer.android.com/reference/android/os/BatteryManager (read 2 Dec 2026): "Instantaneous battery current in microamperes, as an integer. Positive values indicate net current entering the battery from a charge source, negative values indicate net current discharging from the battery."
- the research notes line 410: "The overlay reads the battery temperature, level and charging state for the screen (`Overlay.java:160-170, 233-234`) but never writes them to the log."
- https://www.samsung.com/us/support/answer/ANS10001612/ (13 Oct 2026): "Charging may take longer when using adapters, charging wirelessly, or charging the phone or tablet through another device like a PC."
- kit/f7kit/heat.py lines 110-113: "The phone is charging: unplug it, or use Game Booster's Pause USB Power Delivery with a 25 W or stronger PD charger."
- Re-check (corrected): Android reference fetched 2 Dec 2026; quote exact. L1.verify.md lines 123-127 back the log gap. But the kit quote is stale: heat.py has no "Pause USB Power Delivery" text; lines 149-156 now say "set Battery protection to Maximum 80 % and start above that level" and already accept plugged-but-not-charging and a USB port. Kit thermal.py lines 91-93 warn Samsung may report mA, not microamps. Documented; Android general.
  - https://developer.android.com/reference/android/os/BatteryManager
  - kit/f7kit/heat.py:149-156
  - kit/f7kit/thermal.py:91-93
  - the research notes:123-127

**W6-12**

- https://www.samsung.com/in/support/mobile-devices/what-to-do-when-your-samsung-galaxy-device-heats-up-while-in-use/ (20 Oct 2026): "The device may heat while charging, especially when using wireless or fast chargers."
- https://pubs.acs.org/doi/10.1021/acsenergylett.9b00663 (17 Apr 2019, archive copy): "With conventional mains power, the maximum average temperature reached within 3 h of charging does not exceed 27 °C. In contrast to aligned inductive charging, the temperature peaked to 30.5 °C"
- https://www.samsung.com/us/support/answer/ANS10003233/ (24 July 2025, Fold 7 page): "Tap the switch next to Fast charging or Fast wireless charging."
- the research notes line 393: "The same back half also holds battery cell 1, the USB-C sub-assembly and the wireless-charging coil"
- a working file line 4702: "PD wired charging mode is %s" and sec_battery.c lines 8604-8607: "battery->pdata->nv_charge_power"
- Re-check (confirmed): Samsung India quote read and exact. Samsung's Fold 7 charging page (24 July 2025) read: Settings > Battery > Charging settings, "Fast charging or Fast wireless charging". Kernel lines for the fast-charging switch and the PPS-only bypass check read. The ACS page is blocked; 27 C and 30.5 C confirmed only through Warwick's press release in search results. Coil position rests on W1's inference, no teardown read. Documented; mixed scope.
  - https://www.samsung.com/in/support/mobile-devices/what-to-do-when-your-samsung-galaxy-device-heats-up-while-in-use/
  - https://www.samsung.com/us/support/answer/ANS10003233/
  - https://warwick.ac.uk/news/pressreleases/how_you_charge
  - a working file:8604-8607

## Found by the re-check

- Charge limit and bypass cannot be stacked: bypass needs battery status CHARGING (sb_pass_through.c line 138) and the limit sets NOT_CHARGING (sb_full_soc.c line 511). With the HIGHSOC event the limit votes BUCK_OFF (line 513), so 'start above the limit' can mean running from the battery while plugged in. Read-in-source, same chip.
- At the charge limit the phone is fed through the switching charger ('charging off'), not the 2:1 direct charger, so converter loss stays in the phone. No source measures this state against unplugged; an S24 owner even reported more heat at the 80 % limit. Unplugged stays the only proven zero-added-heat state. Inferred.
- Samsung Gulf's page (1 July 2026) lists 'The device is not overheating or experiencing other performance issues' among conditions to check when Pause USB PD does not activate. A phone that starts at thermal status 4 may not get bypass at all. https://www.samsung.com/ae/support/mobile-devices/what-is-the-pause-usb-pd-charging-when-gaming-feature/
- Tom's Guide thermal camera test (4 Aug 2026), Fold 7 unfolded, Solar Bay Extreme stress: past 40 C in about 80 s, plateau 'a few degrees higher than 40C', heat 'concentrated on the right side' and 'struggled to bypass the hinge'. Measured, Fold 7 direct. https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened
- Lead only (search summary, page not read): a developer gist says Samsung's game detection is keyed on the package name in Samsung's own database. If so, no manifest change in our build makes One UI class the runner as a game; Game Booster+ stays the only reported route. https://gist.github.com/Adnan-Bacic/718eb3b4e70380696c91dc21c4804112

## Open questions

- Does the Fold 7 on One UI 8.x show the Pause USB PD switch, and under which menu (Gaming Hub > More > Game Booster, in-game Game Booster settings, or Settings > Advanced features)? No Samsung page names the Fold 7.
- Is dev.nxnative.android.f7 classed as a game by One UI (manifest category, or Good Lock Game Booster+ > Game category settings), and does bypass then engage for it? One owner report only.
- The Fold 7's own charging temperature table (q7q device tree) was not found in any public mirror; the 38 / 40 / 42 / 50 C numbers are the Galaxy S25+'s.
- No published measurement of frame rate or temperature for unplugged against charging against charge-limit or bypass on the Fold 7 or any Snapdragon 8 Elite Samsung phone.
- Battery temperature of the Fold 7 right after a 25 W charge in degrees, and how long it takes to fall to 35 C: not found.
- Does `adb shell dumpsys battery` on One UI 8 print the driver's misc event (bypass bit 0x02000000, charge-limit bit 0x01000000)? Not confirmed; the search budget ran out before this could be looked up.
- Was the phone on a charger during or between the four sessions of 1 Dec 2026? The logs do not record it.
- Does bypass still engage with the Fast charging switch off, and with a fixed 9 V / 3 A PD charger without PPS? Not traced in the source.
- Tool limits: the workflow's WebSearch budget (200 calls shared by all agents) ran out part-way through this angle, after which I ran no more searches and only read pages already identified plus local source. The session's own page reader cannot reach www.samsung.com or us.community.samsung.com (not in the allowed network list); they would have to be allowed in the session's network settings to re-read those pages directly.
