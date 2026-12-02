# Evidence W2: Samsung's settings on One UI 8

One research pass gathered these findings and a second, skeptical pass tried to refute each one against its sources. Where the second pass corrected a finding, the corrected wording is shown and the first wording is dropped.

| ID | Finding | Kind | Applies to | Re-check | What it means for the fix |
|---|---|---|---|---|---|
| W2-1 | If Samsung uses AOSP's headroom formula (3 °C per 0.1), the 1 Dec session ran about 3.9 °C above the skin SEVERE threshold at the start (headroom 1.13; forecast 1.16) and about 1.5 °C above at the end (1.05). Thermal Guardian's ±2 °C cannot rescue such a start. Which thresholds its slider moves is unknown. | inferred | Android general (AOSP formula; Samsung may modify it), applied to this Fold 7 session log | corrected | — |
| W2-2 | Samsung says Thermal Guardian shifts its performance-throttling threshold by up to 2 °C either way (documented). 1 °C steps, and that raising it delays screen dimming and runs the phone warmer, are user reports. Its effect on CPU and GPU clocks in a game is unmeasured, and its threshold number (48 °C default on an S24 Ultra) is not on Android's skin-threshold scale. | documented | Samsung One UI general (official wording); effect reports from Galaxy S25 (same chip) and S24 Ultra | corrected | — |
| W2-3 | No retail One UI 7 or 8 build is known to offer a switch that disables thermal throttling. The unboxdiaries article (4 Nov 2024) re-reports one leaked screenshot of a Developer options toggle from an internal One UI 7 build and says it may not ship. One UI 6.0 had a hidden Samsung Device Health Manager screen; users report One UI 6.1 patched it. | inferred | Samsung One UI general (no Fold 7 report either way) | confirmed | Leave 'disable throttling' out of the plan. Look once in Settings > Developer options for such a toggle to close the question. Do not use hidden-screen or Shizuku tricks; Samsung has patched them before. |
| W2-4 | One US user reports that a sideloaded game added through Gaming Hub's Add games 'says it isn't a game' and that the Good Lock module fixed it. Game Booster+ > Game category settings marks any app as a game so Game Booster can be used with it; Samsung warns a non-game app may malfunction. What Samsung then applies to the runner (modes, Pause USB PD, clock limits, heat policy) is untested. | documented | Samsung One UI general (One UI 7 and later); the 'Add games is not enough' part is a US user report | corrected | — |
| W2-5 | On One UI 8.5, Game Booster+ 2.0.00.29 or later adds per-game 'AP clock limitation' with separate CPU and GPU sliders from Min to Max on eligible devices. Whether the Fold 7 is eligible, what the sliders do in MHz, and whether they lower the GPU clock the runner asks for are unverified. No measurements are published. | documented | Samsung One UI general (One UI 8.5 and 9); existence documented, effect unmeasured, not confirmed on a Fold 7 | corrected | — |
| W2-6 | Performance profile Light 'slightly reduces its maximum processing speed to limit heat generation', but Samsung states it 'does not affect or apply to game performance'. So it can cool the runner only if One UI does not class it as a game. On an S23 Ultra Light cut the prime core from 3.36 to 2.84 GHz and power from 4.90 to 2.97 W; no Snapdragon 8 Elite figures exist. | documented | Samsung One UI general; the only measurement is a Galaxy S23 Ultra (Snapdragon 8 Gen 2) | confirmed | With the runner not marked as a game, set Settings > Device care > Performance profile > Light and compare with Standard: same two scenes, 30 minutes, fps and headroom. Drop it if outdoor 20 fps is lost. |
| W2-7 | Since One UI 7 the Labs performance toggle and Priority mode are gone; the high-performance choice is Game optimization > Performance, alongside Standard (shown as Balanced in the One UI 8.5 beta panel) and Battery saver. Per-game settings offer FPS 20 to 60 and resolution. One user reports Perf Z no longer works. Which mode runs cooler on this chip is unmeasured. | documented | Samsung One UI general (One UI 7, 8, 8.5, 9); the Perf Z part is user reports | corrected | — |
| W2-8 | Thermal Guardian installs from the US Galaxy Store on a Fold 7. An owner reports the Fold 7 crosses its default threshold while browsing indoors at 72 to 75 °F, while charging, and within minutes outdoors, and the screen then dims; the 'Additional settings' boxes were unchecked by default. A Samsung Care Ambassador advises threshold at maximum with all boxes off, calling the defaults 'precautionary'. | user reports | Fold 7 direct (US owner, One UI 8, August 2025) | confirmed | Use Thermal Guardian first as a monitor: start only when its graph is below the threshold. Hold the run-hot recipe (maximum, all boxes off) until a cool-start baseline exists, then test it as one A/B arm. |
| W2-9 | Thermal Guardian's Additional settings are opt-in limits while heating; reports name limiting CPU boosting, decreasing maximum brightness and lowering motion smoothness (a 5G toggle is reported once, on an A34). They were unchecked by default on a US Fold 7. Exact labels on the Fold 7 are unverified. | user reports | Samsung One UI general; labels reported on S25 Ultra (same chip), Flip 7 and A34; per-screen refresh setting reported on Fold 8 Ultra | corrected | — |
| W2-10 | Power saving's optional 'Limit CPU speed to 70%' is a system-wide CPU cap set before the mode is switched on. One writer on a Galaxy S25+ (One UI 8.5), not using Game Booster, found a heavy 3D game 'a stuttering mess' with it and advised against it; no numbers. One UI 8.5 has Standard and Maximum power saving modes. | user reports | Same chip (Galaxy S25+, One UI 8.5); option list is Samsung One UI general | corrected | — |
| W2-11 | SamMobile reports, from its own observations and a Reddit guide, that RAM Plus is compressed RAM (zRAM) and that switching it off leaves some zRAM; Samsung's pages still say it uses storage. Changing it needs a restart (Settings > Device care > Memory > RAM Plus). No source shows a heat effect. On the phone, /proc/swaps would settle what it is. | documented | Samsung One UI general; heat effect unverified on the Fold 7 | corrected | — |
| W2-12 | The log shows Android 16, so this phone runs One UI 8.0 or 8.5 (which one is unknown). Carrier US Fold 7s got One UI 8.5 on 11 May 2026 and One UI 9 from 2 October 2026; unlocked-model dates are not confirmed. Each version needs matching modules (Thermal Guardian 8.0.07, 8.5.09 or 9.0.07). Setting-reset reports come from older models. | user reports | Fold 7 direct for the update dates; reset reports are from S22 Ultra and S24 Ultra | corrected | — |

## Sources and re-check notes

**W2-1**

- https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/main/services/core/java/com/android/server/power/ThermalManagerService.java (AOSP main, read 2 Dec 2026): 'private static final float DEGREES_BETWEEN_ZERO_AND_ONE = 30.0f;' and 'headroom to temperature conversion: 3C every 0.1 headroom difference'; the dump prints 'Temperature static thresholds from HAL:'
- session log line 123: '[nxlaunch] [overlay] throttle red: thermal status 4, headroom 1.16, CPU caps (MHz) 960/3532 1017/4473'
- https://www.samsung.com/us/support/answer/ANS10002887/ (Samsung US, 24 Jul 2024): 'After the device cools down, performance will return to normal automatically.'
- Re-check (corrected): AOSP quotes are real (30 degrees between 0 and 1; 1.0 at SEVERE). But 1.16 is the overlay's 10-second forecast, which adds the trend, and 1.04 comes from a shortened test fixture. The real log's five-second lines run 1.13 to 1.05. Whether Samsung keeps AOSP's formula is untested. Grade: inferred.
  - https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/main/services/core/java/com/android/server/power/ThermalManagerService.java (read 2 Dec 2026): 'currentTemperature + slope * forecastSeconds * 1000'
  - session log line 123 ('headroom 1.16') and 26 lines 'thermal 4, headroom 1.13' ... '1.05'

**W2-2**

- https://www.samsung.com/de/support/apps-services/entdecke-die-good-guardians-app/ (Samsung Germany, updated 7 Nov 2024): 'den Schwellenwert, ab dem die Leistung gedrosselt wird ... diese Schwellenwerte auch individuell um bis zu zwei Grad anpassen'
- https://www.androidauthority.com/samsung-galaxy-labs-thermal-guardian-1203641 (24 Feb 2021): 'It enables you to increase CPU power slightly at the cost of higher thermal temperatures.'
- https://www.makeuseof.com/samsung-galaxy-screen-dimming-sunlight-fix/ (4 Nov 2026, Galaxy S25, one week, no instruments): 'I raised mine by one degree, and the dimming took much longer to show up outdoors.' and 'The phone does run warmer'
- https://community.samsung.com/uk/conversations/samsung-lounge/how-to-reduce-dex-phone-temperatures-amp-what-do-you-get/eu_12760353 (7 Jul 2025): 'Option to adjust thermal threshold in 1°C increments'
- https://xdaforums.com/t/display-dimming-to-200-nits-if-battery-temp-over-42-celsius-solutions.4674356/ (S24 Ultra, 2024): 'Now it rarely dims. what a difference 2 degrees make.'
- Re-check (corrected): Samsung Germany confirms the slider moves 'the threshold from which performance is throttled' by up to two degrees. The 1 °C steps come from a user's screenshot caption (S24 Ultra). 'Warmer, later dimming' is one writer's week on an S25. Nobody measured game clocks. The same S24 Ultra post shows a 48 °C default and a 55 °C peak without warnings, so the number is not Android's skin threshold. Android Authority 2021 not re-read.
  - https://www.samsung.com/de/support/apps-services/entdecke-die-good-guardians-app/ (7 Nov 2024): 'den Schwellenwert, ab dem die Leistung gedrosselt wird ... um bis zu zwei Grad anpassen'
  - https://www.makeuseof.com/samsung-galaxy-screen-dimming-sunlight-fix/ (4 Nov 2026): 'I raised mine by one degree, and the dimming took much longer to show up outdoors.'
  - https://community.samsung.com/uk/conversations/samsung-lounge/how-to-reduce-dex-phone-temperatures-amp-what-do-you-get/eu_12760353 (7 Jul 2025): 'the S24Ultra's default threshold is 48°C' and 'peaked at about 55°c'

**W2-3**

- https://unboxdiaries.com/disable-thermal-throttle-in-one-ui-7/ (4 Nov 2024): 'a new leak shows an experimental option' and 'One UI 7 is in development and the leaked feature may not even reach the final version.'
- https://www.sammobile.com/news/one-ui-7-0-completely-disable-thermal-throttling-option (1 Nov 2024): 'there is no guarantee that the option to fully disable thermal throttling will be present in the final version'
- https://xdaforums.com/t/thermal-throttling-temperature.4607197/ (post of 24 Apr 2025): 'On S24U with One UI 6.1, Samsung has patched this thermal limitation bypass technique.'
- https://xdaforums.com/t/display-dimming-to-200-nits-if-battery-temp-over-42-celsius-solutions.4674356/ (June 2024): 'launch com.sec.android.sdhms.debugger.ui.ThermalLimitSettingActivity and disable the thermal limits'
- https://community.samsung.com/us-bp/conversations/questions/Throttling/us_3072682 (5 Dec 2024): 'Does anybody know if we can disable thermal throttling?' (no replies)
- Re-check (confirmed): All quotes are real: unboxdiaries and SamMobile re-report one X leak from an in-development One UI 7 build; XDA post of 24 Apr 2025 says One UI 6.1 patched the hidden screen and 'The only current solution is rooting.' I found no report of the toggle in any retail build. For the S25 series the only published bypass needs root. Grade: inferred from absence plus user reports.
  - https://unboxdiaries.com/disable-thermal-throttle-in-one-ui-7/ (4 Nov 2024): 'the leaked feature may not even reach the final version'
  - https://www.sammobile.com/news/one-ui-7-0-completely-disable-thermal-throttling-option (1 Nov 2024): 'there is no guarantee that the option to fully disable thermal throttling will be present in the final version'
  - https://xdaforums.com/t/thermal-throttling-temperature.4607197/ (post #16 and #20, 24 Apr 2025): 'Samsung has patched this thermal limitation bypass technique' and 'The only current solution is rooting.'
  - https://droidwin.com/how-to-disable-thermal-throttling-on-galaxy-s25-ultra/ (26 Feb 2025, content farm): 'root your Galaxy S25 Ultra'

**W2-4**

- https://community.samsung.com/us/conversations/gaming/Non-playstore-games-in-gaming-launcher/us_3298272 (13 Jul 2025): 'when I add it, it says it isn't a game, and features like USB PD don't work' and selected answer 'Gaming hub + from good lock helped.'
- https://www.sammobile.com/news/samsung-launches-game-booster-plus-enhance-gaming-galaxy-phones (15 Mar 2025): 'Game category settings allows you to 'Set an unclassified game app as a game.''
- https://www.androidauthority.com/samsung-galaxy-booster-plus-available-3558522 (16 May 2025): 'Game category settings let you mark any app as a game in the system, enabling Game Booster features for that app ... built for things like emulators'
- https://www.sammyfans.com/2025/03/15/samsung-good-lock-welcomes-game-booster-module-for-better-gaming/ (15 Mar 2025): 'if you set a non-game app as a game, the app may malfunction'
- https://www.samsung.com/us/support/troubleshoot/TSG10001551/ (Samsung US, 25 Oct 2024): 'tap More options (the three vertical dots). Tap Add games, and then select your desired game.'
- https://community.samsung.com/in/conversations/tech-talk/Official-Statement-on-Game-Optimization-Services-GOS-from/r2_10964704 (Samsung statement, 3 Mar 2022): 'GOS (Game Optimizing Service) is a built-in app that optimizes CPU and GPU performance to prevent excessive heat generation during long game play.'
- https://www.samsung.com/uk/support/apps-services/pause-usb-pd-power-delivery-charging-when-gaming-feature-on-your-galaxy-device/ (21 May 2024): 'operates only when a PD charger (25W or higher, with Programmable Power Supply support) is connected, a game is running, and the battery holds a charge of 20% or more'
- Re-check (corrected): Game category settings is real and still present on One UI 9. 'Add games is not enough' rests on one US user, who credits 'Gaming hub + from good lock' without naming the setting. SamMobile only says Game Booster becomes usable. That FPS caps, clock limits and GOS heat management then apply to a sideloaded runner is inference; nothing is Fold 7 checked. Android Authority not re-read. Grade: user-reports plus press, not documented.
  - https://community.samsung.com/us/conversations/gaming/Non-playstore-games-in-gaming-launcher/us_3298272 (13 Jul 2025): 'when I add it, it says it isn't a game, and features like USB PD don't work' / 'Gaming hub + from good lock helped.'
  - https://www.sammobile.com/news/samsung-launches-game-booster-plus-enhance-gaming-galaxy-phones (15 Mar 2025): 'isn't classified as a game (in which case you will not be able to use Game Booster with it)'
  - https://sammyguru.com/game-booster-plus-guide/ (24 Sep 2026, updated 23 Oct 2026): 'setting a non-game app as a game may cause the app to malfunction'
  - https://www.samsung.com/uk/support/apps-services/pause-usb-pd-power-delivery-charging-when-gaming-feature-on-your-galaxy-device/ (21 May 2024): 'a game is running, and the battery holds a charge of 20% or more'

**W2-5**

- https://community.samsung.com/kr/conversations/good-lock/one-ui-8-5-good-lock-%EC%86%8C%EA%B0%9C/r1_36606559 (Samsung Good Lock team, 21 Jan 2026): 'CPU 및 GPU 설정 (기존 "게임 부스터 GPU 설정 켜기" 대체) : 게임 별로 성능 최적화를 위해 CPU 및 GPU 조정할 수 있습니다.'
- https://sammyguru.com/game-booster-plus-guide/ (24 Sep 2026, Galaxy S24 on One UI 9 beta): 'Under AP clock limitation, you get separate options for the CPU and GPU. Each one has a slider running between Min and Max.'
- https://tech.yahoo.com/apps/articles/5-good-lock-customizations-try-200010245.html (Android Police, 30 Aug 2026): 'this isn't a boost; rather, it lets you control how much power each game uses ... for better battery management and less heat'
- https://www.sammobile.com/news/game-booster-plus-new-gaming-features-galaxy-phones-one-ui-8-5 (23 Jan 2026): 'all these features will only be available on devices running One UI 8.5'
- Re-check (corrected): The feature exists: Samsung's Good Lock moderator announced per-game CPU and GPU settings for One UI 8.5, and v2.0.00.29's changelog lists 'AP clock limitation'. But rollout is to undefined 'eligible Galaxy devices', features 'can also depend on the hardware', and no source shows it on a Fold 7. Samsung calls it a 'performance range'; 'ceiling' is the press's reading. Saving can restart the game. Heat effect is inference.
  - https://community.samsung.com/kr/conversations/good-lock/one-ui-8-5-good-lock-%EC%86%8C%EA%B0%9C/r1_36606559 (Samsung Good Lock moderator, 21 Jan 2026): 'CPU 및 GPU 설정 ... 게임 별로 성능 최적화를 위해 CPU 및 GPU 조정할 수 있습니다.'
  - https://sammyguru.com/game-booster-update-now-rolling-out-widely/ (16 Apr 2026): 'Game Booster+ v2.0.00.29 is now rolling out to eligible Galaxy devices' / 'AP clock limitation'
  - https://sammyguru.com/game-booster-plus-guide/ (updated 23 Oct 2026): 'That doesn't mean every Game Booster Plus feature will necessarily appear on every Galaxy.' and 'Changing these settings can cause the game to restart when you save them.'

**W2-6**

- https://www.samsung.com/us/support/answer/ANS10002534/ (Samsung US, 11 Sep 2025): 'The Light performance profile does not affect or apply to game performance.' and 'tap Device care. Tap Performance profile, and then select Light.'
- https://www.samsung.com/ca/support/mobile-devices/light-performance-profile-on-your-samsung-galaxy/ (2 Jun 2026): 'your phone slightly reduces its maximum processing speed to limit heat generation and improve battery efficiency'
- https://www.samsung.com/levant/support/mobile-devices/how-to-use-galaxy-s23-light-mode/ (18 Aug 2023): 'Light performance mode is automatically disabled while playing games.'
- https://www.notebookcheck.net/Samsung-Galaxy-S23-Ultra-Benchmarks-reveals-performance-difference-between-Standard-and-Light-modes.691602.0.html (10 Feb 2023): 'drops from a clock speed of 3.36 GHz to 2.84 GHz ... power consumption drops from 4.90 W to 2.97 W'
- Re-check (confirmed): Samsung US and Canada quotes are real, as is the path Settings > Device care > Performance profile > Light. Notebookcheck (citing Golden Reviewer) gives 3.36 to 2.84 GHz and 4.90 to 2.97 W for the S23 Ultra's prime core only; nothing about the GPU. 'Only if not classed as a game' is the natural reading, but how Samsung decides that is undocumented. No Snapdragon 8 Elite figures found. Levant page not re-read.
  - https://www.samsung.com/us/support/answer/ANS10002534/ (11 Sep 2025): 'The Light performance profile does not affect or apply to game performance.'
  - https://www.samsung.com/ca/support/mobile-devices/light-performance-profile-on-your-samsung-galaxy/ (2 Jun 2026): 'slightly reduces its maximum processing speed to limit heat generation and improve battery efficiency'
  - https://www.notebookcheck.net/Samsung-Galaxy-S23-Ultra-Benchmarks-reveals-performance-difference-between-Standard-and-Light-modes.691602.0.html (10 Feb 2023): 'drops from a clock speed of 3.36 GHz to 2.84 GHz' / 'power consumption drops from 4.90 W to 2.97 W'

**W2-7**

- https://www.samsung.com/au/support/apps-services/updates-to-game-booster-settings-and-features-on-the-samsung-galaxy-devices/ (Samsung AU, 27 Oct 2026): 'The option to choose high performance mode, which was previously located in Game Booster Labs settings, has been moved to the top of the Game Booster settings menu.' and 'configure the game optimisation level, frames per second (FPS), screen resolution, and frame booster settings'
- https://www.samsung.com/ae/support/mobile-devices/why-is-performance-management-mode-missing-in-labs-after-one-ui-7-update/ (1 Mar 2025): 'the Performance Management Mode previously available in Labs has been removed'
- https://www.sammobile.com/news/one-ui-7-0-completely-disable-thermal-throttling-option (1 Nov 2024): 'increases the maximum allowed temperature limit, but it doesn't completely disable throttling'
- https://www.samsung.com/uk/support/mobile-devices/how-to-improve-galaxy-s23-game-performance/ (12 Feb 2024): 'Activating game performance management may increase heat or battery consumption while the game is in progress.'
- https://www.sammobile.com/news/one-ui-7-game-booster-extra-frame-rate-options-mobile-gamers (7 Feb 2025): 'you can set games individually to run at 20, 30, 40, 50, or 60Hz'
- https://www.samsung.com/us/support/answer/ANS10002536/ (Samsung US, 14 Jan 2026): 'choose between your desired performance modes: Performance, Standard, or Battery saver'
- https://sammyguru.com/game-booster-one-ui-8-5-all-changes/ (24 Nov 2025): 'three modes: Performance, Balanced, and Battery Saver' and 'Show live stats like FPS, CPU, GPU, and RAM usage in a movable pill'
- https://community.samsung.com/ph/conversations/gaming-hub/samsung-please-bring-back-perfz-plugin-option-in-game-booster/r1_34379842 (28 Jul 2025): 'PerfZ ... I can't seem to get it working on One UI 7, as it's no longer officially supported.'
- Re-check (corrected): Menu facts confirmed: Labs performance mode replaced by Game optimization > Performance, Priority mode moved to Modes and Routines, per-game FPS 20 to 60 and resolution. 'Balanced' comes from a One UI 8.5 beta write-up; Samsung US still writes Standard. Perf Z rests on one Galaxy A56 user. That Performance runs hotter and Standard cooler today is inference; a One UI 8 measurement saw Performance change nothing for an app merely added to Gaming Hub.
  - https://www.samsung.com/au/support/apps-services/updates-to-game-booster-settings-and-features-on-the-samsung-galaxy-devices/ (27 Oct 2026): 'has been moved to the top of the Game Booster settings menu'
  - https://www.samsung.com/ae/support/mobile-devices/why-is-performance-management-mode-missing-in-labs-after-one-ui-7-update/ (1 Mar 2025): 'the Performance Management Mode previously available in Labs has been removed'
  - https://www.sammobile.com/news/one-ui-7-game-booster-extra-frame-rate-options-mobile-gamers (7 Feb 2025): '20, 30, 40, 50, or 60Hz'
  - https://www.samsung.com/us/support/answer/ANS10002536/ (14 Jan 2026): 'Performance, Standard, or Battery saver'
  - https://github.com/Droid-Deck/DroidDeck/issues/64 (28 Sep 2026): 'Tried, and none of it moved the sustained clamp ... Game optimization → Performance, with the app added to Gaming Hub'

**W2-8**

- https://community.samsung.com/us/conversations/galaxy-z-series/Fold-7-Thermal-Management-Concern/us_3330402 (15 Aug 2025): 'sometimes even using it it my airconditioned home (72-75F) I could get it to exceed the threshold just by surfing the internet' and 'all those settings were unchecked already from when i installed the Thermal Guardians app'
- same thread, Galactic Samsung Care Ambassador: 'There is no harm in disabling all "Additional settings" in Thermal Guardian and setting the threshold to maximum. I do this with every phone, including the Z Fold 7.' and 'The thresholds are low, and settings set somewhat on the precautionary side'
- https://community.samsung.com/us/conversations/galaxy-z-series/Flip7-overheating/us_3330276 (14 Aug 2025): 'install Samsung's Good Guardians app from Galaxy Store and find the Thermal Guardians module'
- https://sammyguru.com/galaxy-z-fold-7-doesnt-have-a-vapor-chamber-should-you-be-worried/ (25 Jul 2025): 'Samsung has removed the vapor chamber cooling system ... using graphite sheet-based heat dissipation'
- Re-check (confirmed): All four quotes are in the US community thread of 15 Aug 2025 by a Fold 7 owner. Two nuances: the outdoor case was about 80 °F sun with the camera and full brightness, and the owner adds the phone never feels hot and shows no warnings. 'Galactic Samsung Care Ambassador' is a volunteer rank, not Samsung staff. The thread says 'via Good Guardians', not literally 'US Galaxy Store'. Flip 7 thread not re-read.
  - https://community.samsung.com/us/conversations/galaxy-z-series/Fold-7-Thermal-Management-Concern/us_3330402 (15 Aug 2025): 'I could get it to exceed the threshold just by surfing the internet' / 'There is no harm in disabling all "Additional settings" in Thermal Guardian and setting the threshold to maximum.' / 'It doesn't every get physically hot and I never get any warnings'

**W2-9**

- https://community.samsung.com/uk-bp/conversations/question/25-ultra-over-heating-badly-can-t-touch-it/eu_12826431 (S25 Ultra, 17 Jul 2025): 'Try enabling limit CPU boosting when heating. It's in the additional settings in thermal guardian.'
- https://community.samsung.com/us/conversations/galaxy-z-series/Flip7-overheating/us_3330276 (14 Aug 2025): 'Among other options, you can disable "Decrease maximum brightness while heating".'
- https://community.samsung.com/in/conversations/tech-talk/Thermal-Guardian-in-Good-Guardian-by-Samsung/r2_18324010 (A34, 18 Feb 2025): 'motion smoothness , CPU process gets slows down , maximum brightness will turned off , 5g will turned off but it have options like what we can turn on and turn off'
- https://www.talkandroid.com/534763-samsung-one-ui-9-settings-guide/ (Fold 8 Ultra, One UI 9, 12 Nov 2026): 'It only covers the main screen, so close the phone and repeat the change if you want the cover screen to match.'
- https://www.samsung.com/us/support/troubleshoot/TSG10013287/ (Samsung US, 3 Sep 2026): 'Reduce screen brightness: Lower the display brightness if it is set to its maximum level.' and 'Turn off unused connectivity features'
- Re-check (corrected): MakeUseOf (Galaxy S25, 4 Nov 2026) corroborates three toggles: a brightness option, CPU boosting and motion smoothness. The Fold 7 thread confirms they are unchecked by default. The 5G toggle rests on one A34 post and the per-screen refresh note on a Fold 8 Ultra article; I could not re-read either, nor the Flip 7 and S25 Ultra label threads (reader errors). 'The levers Samsung pulls when hot' is inference.
  - https://www.makeuseof.com/samsung-galaxy-screen-dimming-sunlight-fix/ (4 Nov 2026): 'I did keep the other restrictions in that panel enabled, like CPU boosting and motion smoothness'
  - https://community.samsung.com/us/conversations/galaxy-z-series/Fold-7-Thermal-Management-Concern/us_3330402 (15 Aug 2025): 'all those settings were unchecked already from when i installed the Thermal Guardians app'

**W2-10**

- https://www.androidpolice.com/capped-android-phone-cpu-70-for-week-what-actually-broke/ (17 Sep 2026): 'my Samsung Galaxy S25+ (One UI 8.5)' and 'In this particular case, CPU capping is detrimental, and I don't recommend it. I didn't want to keep testing because the game was a stuttering mess'
- https://www.samsung.com/us/support/answer/ANS10001953/ (Samsung US, 6 May 2026): 'Limit CPU speed to 70%: Decreases the processing speed of your device.' and 'In order to turn these options on or off, Power saving must be disabled.'
- https://www.sammyfans.com/2025/05/15/one-ui-7-0-has-new-power-saving-limits-for-samsung-phones/ (15 May 2025): 'Set motion smoothness to standard, Turn on Dark mode, Set screen timeout to 30 seconds'
- Re-check (corrected): Quotes are real. But the Android Police tester deliberately did not use Game Booster and switched its permission off, says both her phones 'already stutter' in that game uncapped, and gives no frame rates or temperatures. Samsung's page with the 70% quote gives the path Settings > Device care > Battery > Power saving. One UI 8.5 groups the toggles under a Standard mode beside a new Maximum mode. SammyFans not re-read.
  - https://www.androidpolice.com/capped-android-phone-cpu-70-for-week-what-actually-broke/ (17 Sep 2026): 'I didn't use Game Booster' / 'Both of my phones already stutter in the newer regions and heat up like a furnace'
  - https://www.samsung.com/us/support/answer/ANS10001953/ (6 May 2026): 'Limit CPU speed to 70%: Decreases the processing speed of your device.'
  - https://www.sammobile.com/news/samsung-one-ui-8-5-power-saving-mode-changes/ (9 Dec 2025): 'Now, there are two modes: Standard and Maximum.'

**W2-11**

- https://www.samsung.com/ca/support/mobile-devices/use-ram-plus-on-your-samsung-galaxy/ (Samsung CA, 3 Nov 2026): 'Tap Restart. This is required for the new virtual memory setting to take effect.'
- https://www.sammobile.com/news/samsung-ram-plus-does-not-work-the-way-you-think/ (30 Apr 2025): 'RAM Plus is based on a technology called zRam' and 'Turning off Samsung RAM Plus via your phone's Settings app doesn't actually disable zRam altogether.' and 'zRam uses a bit of extra CPU power for compressing and decompressing data.'
- https://www.samsung.com/us/support/answer/ANS10001953/ (Samsung US, 6 May 2026): 'tap Clean now to free up memory by stopping background apps' and 'A more thorough way to clean the phone's memory is to reboot it occasionally.'
- research/07-closing-open-challenges-banana-anka.md line 240: 'Android Authority's test on a Galaxy S25 Ultra found no storage swap at all, and found that the total zRAM pool stayed at 16 GB whatever the RAM Plus setting.'
- Re-check (corrected): Confirmed on Samsung US: RAM Plus needs a restart ('tap Restart when prompted'), and Clean now or a reboot clears memory. But 'zRAM, not storage' rests on SamMobile, whose stated basis is 'our observations' and a Reddit post, against Samsung's own text ('will use some of your phone's storage space'). The Android Authority S25 Ultra test and the Samsung Canada page could not be re-read. Grade: press and user reports, not documented.
  - https://www.samsung.com/us/support/answer/ANS10001953/ (6 May 2026): 'RAM Plus will use some of your phone's storage space to give you up to 8GB of virtual memory.' / 'tap Restart when prompted'
  - https://www.sammobile.com/news/samsung-ram-plus-does-not-work-the-way-you-think/ (30 Apr 2025): 'according to our observations and this very detailed Reddit post'

**W2-12**

- https://www.droid-life.com/2026/05/11/samsung-one-ui-8-5-updates-land-in-us-on-galaxy-s25-galaxy-z-fold-7/ (11 May 2026): 'owners of the Galaxy S25 series, Galaxy Z Fold 7, and Galaxy Z Flip 7 all started seeing updates'
- https://sammyguru.com/galaxy-z-fold-7-flip-7-one-ui-9-stable-update-usa/ (2 Oct 2026): 'now available for the Galaxy Z Fold 7 and Flip 7 in the US ... starting with carrier-locked variants'
- https://www.apkmirror.com/apk/samsung-electronics-co-ltd/samsung-thermal-guardian/ (read 2 Dec 2026): 'v9.0.07 - Support OneUI 9.0 ... v8.5.09 - Support OneUI 8.5 ... v8.0.07 - Support OneUI 8.0'
- https://sammyguru.com/game-booster-plus-one-ui-9-update-removes-key-feature/ (15 Aug 2026): 'the app wouldn't even launch on devices running Samsung's latest interface. Version 2.0.00.33 finally fixes that'
- https://community.samsung.com/ca/conversations/galaxy-s/thermal-guardian-4-1-06-quot-additional-setting-quot-bugs/r1_21482068 (S22 Ultra, 26 Mar 2023): 'Thermal Guardian 4.1.06 "Additional setting" will be reset after phone restart'
- https://community.samsung.com/uk/conversations/galaxy-s24-series/i-am-getting-sick-of-the-s24-ultra-screen-due-to-dimming-and/eu_12266554 (S24 Ultra, 2 May 2025): 'it was overheating and ignoring my setting to prevent it from dimming'
- https://www.samsung.com/us/support/answer/ANS10002887/ (Samsung US, 24 Jul 2024): factors that can affect temperature include 'System or firmware updates'; SammyFans story of 1 Dec 2026 (read on https://www.sammyfans.com/2024/11/02/one-ui-7-thermal-throttling-key-will-unleash-max-gaming-power/): 'expect your phone to run slightly warm and consume more battery during the first 24 to 48 hours'
- Re-check (corrected): Dates and versions hold: Droid Life 11 May 2026 (One UI 8.5, carrier build F966USQU9BZDN), SammyGuru 2 Oct 2026 (One UI 9, 'starting with carrier-locked variants'), APKMirror (Thermal Guardian 8.0.07, 8.5.09, 9.0.07), SammyGuru (Game Booster+ 2.0.00.33). Neither article names the unlocked U1 build. The log shows only 'Android 16 (SDK 36)', so 8.0 versus 8.5 is unknown. The S22 Ultra and S24 Ultra reset threads and the SammyFans line were not re-read.
  - https://www.droid-life.com/2026/05/11/samsung-one-ui-8-5-updates-land-in-us-on-galaxy-s25-galaxy-z-fold-7/ (11 May 2026): 'we are seeing builds of F966USQU9BZDN (Fold 7)'
  - https://sammyguru.com/galaxy-z-fold-7-flip-7-one-ui-9-stable-update-usa/ (2 Oct 2026): 'starting with carrier-locked variants'
  - https://www.apkmirror.com/apk/samsung-electronics-co-ltd/samsung-thermal-guardian/ (read 2 Dec 2026): 'v8.5.09 - Support OneUI 8.5'
  - session log line 53: 'SM-F966U1, Android 16 (SDK 36)'

## Found by the re-check

- Measured on One UI 8 (Galaxy Tab S8 Ultra, adb, 28 Sep 2026): Samsung's SSRM holds a sideloaded heavy app's CPU and GPU ceilings near 60% in-session at any temperature. Game optimization = Performance with the app added to Gaming Hub, disabling GOS and 'cmd game mode performance' changed nothing. Game Booster+ classification was not tried. https://github.com/Droid-Deck/DroidDeck/issues/64
- Samsung US (15 Jun 2026): after the One UI 8.5 update, Game Booster settings may not open. Fix: Settings > Apps > Game Booster > Storage > Clear data (deletes custom settings), then update it in Galaxy Store. Extra path: Settings > Advanced features > Game Booster settings. https://www.samsung.com/us/support/troubleshoot/TSG10013044/
- Thermal Guardian's threshold is not Android's skin threshold: an S24 Ultra shows a 48 °C default and peaked at 55 °C in DeX with 'no warnings or issues' (Samsung UK community, 7 Jul 2025). The slider's link to thermal status and headroom must be measured on the Fold 7. https://community.samsung.com/uk/conversations/samsung-lounge/how-to-reduce-dex-phone-temperatures-amp-what-do-you-get/eu_12760353
- One UI 8.5 Power saving has two modes, Standard and Maximum, switchable 'on the fly'; Standard keeps the old toggles, including the CPU speed limit (SamMobile, 9 Dec 2025, from the first 8.5 beta). Menu paths written for One UI 8.0 may not match an 8.5 phone. https://www.sammobile.com/news/samsung-one-ui-8-5-power-saving-mode-changes/
- Same chip: the only published throttling bypass for the Galaxy S25 series needs root (XDA 'Kill Throttling' module), and its author says the SoC still throttles at 105 °C. Relayed by a content farm on 26 Feb 2025; lead only, but it supports 'no no-root switch'. https://droidwin.com/how-to-disable-thermal-throttling-on-galaxy-s25-ultra/

## Open questions

- Does the Thermal Guardian slider move the Android thermal HAL skin thresholds on the Fold 7 (compare adb shell dumpsys thermalservice at -2, 0, +2), or only Samsung's own policy (dimming, CPU boost, refresh rate, 5G, charging)?
- What default threshold in °C does Thermal Guardian show on this Fold 7, and was the phone above it before the 23:30 session on 1 Dec (its 24-hour graph names the apps responsible)?
- Is dev.nxnative.android.f7 classed as a game by One UI out of the box (manifest android:appCategory, Gaming Hub list, adb shell cmd game list-modes dev.nxnative.android.f7)?
- Does Game Booster+ AP clock limitation (GPU slider) lower the clock the runner pins the GPU to, how many MHz per step, and is Game Booster+ 2.0.00.29 or later offered for the Fold 7 on One UI 8.5?
- What CPU and GPU clocks does the Light performance profile allow on a Snapdragon 8 Elite for Galaxy? No measurement exists.
- Is a One UI 9 update pending or downloading on this SM-F966U1, and was Auto download over Wi-Fi active on 1 Dec? The unlocked model's rollout date is not confirmed by my sources.
- Do Game optimization modes (Performance, Standard/Balanced, Battery saver) change Samsung's temperature limits on this chip or only clocks and frame rate? Samsung does not publish this.
- Exact list and labels of Thermal Guardian's Additional settings on One UI 8.5 on the Fold 7 (reports name four: CPU boosting, maximum brightness, motion smoothness, 5G).
