# Evidence W10: Folded against unfolded, and display power

> *Corrected 3 Dec 2026:* 2 statements below were overturned by later work; each is marked where it stands.

One research pass gathered these findings and a second, skeptical pass tried to refute each one against its sources. Where the second pass corrected a finding, the corrected wording is shown and the first wording is dropped.

| ID | Finding | Kind | Applies to | Re-check | What it means for the fix |
|---|---|---|---|---|---|
| W10-1 | Unfolded, most heat stays in the camera-side half over a 10-minute stress run (thermal camera, no scores); some crosses slowly. Folded, the cover screen over the chip ends about as hot as the back after a long load, so both outer faces are radiators then. The rapid cool-down remark was about the Fold 8 Ultra. | measured | Fold 7 direct | corrected | — |
| W10-2 | Unfolding probably does not double the cooling in still air, because little heat crosses the hinge in 10 minutes. A model puts folded near 3.3 W and unfolded at 3-4 W, with an error of a third or more; nobody has measured either posture's sustained power. | inferred | Fold 7 direct | corrected | — |
| W10-3 | No tester has published Fold 7 scores in both postures. A Fold 8 comparison (TechARP: '22% slower when opened up, and 27% slower when folded') could not be opened and is unverified. PCMag, after interviewing Apple's thermal team: a foldable's 'thickness doubles when closed. This is a problem when it comes to heat'. Xiaomi tells Mix Flip owners to stay unfolded. Both are other designs. | unverified | other (Fold 8, Apple, Xiaomi); nothing published for the Fold 7 | confirmed | Make the folded-against-unfolded run part of the proof: same scene, same room, 15 minutes each, start at headroom 0.70 or less, order A B B A, read headroom and clock caps (notes, section F). |
| W10-4 | With the game closed, an unfolded Fold 7 should cool about twice as fast as a folded one (lumped model, about 6 against 11 minutes; not measured). On 1 December the folded phone's headroom fell 0.08 in about 1.8 minutes while throttled (17 s to 123 s), about 1.4 °C a minute on AOSP's scale, then stayed flat for the last 26 s. | inferred | Fold 7 direct | corrected | — |
| W10-5 | Brightness outweighs the choice of screen. Scaling DisplayMate's measured 0.15 mW per square inch per nit (Samsung OLED, half-bright picture) to a 16:9 game picture: cover screen about 0.35 W at 200 nits and 1.2 W at 700; inner screen about 0.6 W and 2.1 W. GSMArena measured manual maximums of 688 nits (cover) and 707 (inner, Extra brightness on), about 1,408 in auto. | inferred | other (Galaxy S10 / S20 Ultra panel figures scaled to the Fold 7's screen sizes; the brightness limits are Fold 7 direct) | confirmed | Cool profile: Adaptive brightness and Extra brightness off, slider near the middle, checked on both screens. Confirm the saving with the kit's battery-power reading at one paused picture. |
| W10-6 | Measured on a Fold 7 at equal brightness (PhoneArena, July 2025): YouTube ran 7 h 46 min on the cover screen against 6 h 38 min on the main screen; web browsing 14 h 55 min against 14 h 18 min. With a 17.1 Wh battery that is about 0.38 W and 0.05 W more on the main screen. The inner panel has 2.08 times the area. | measured | Fold 7 direct (hours measured; watts are my arithmetic) | confirmed | Count the inner screen as 0.1-0.4 W extra, 3-10 % of the heat budget. Accept that cost when it buys a posture with both faces of the camera half in free air. |
| W10-7 | Both panels are 1-120 Hz. In the 1 December log the cover panel followed the app's 30 fps request (about 30 Hz in 17 of 22 pace lines), but after unfolding the inner panel read 120 Hz in all four pace lines, with on-screen controls shown. On a 2021 Samsung LTPO phone a true 120 Hz scan cost about 0.1-0.3 W (AnandTech, quoted in the W4 notes). *Corrected 3 Dec 2026 ([Adreno 830 report](../../adreno-830/README.md), section 4.3; recounted from the session log):* 11 of those 17 lines repeat one reading. That build read the panel only at a new swapchain and for 300 presents after each 30 fps vote, so the pace lines at log lines 674-1208 (about a minute) all repeat the last reading before them. The 11 fresh cover-screen readings are 6 near 30 Hz and 5 near 120 Hz, so how long the cover panel held 30 Hz cannot be read from this log. On the inner screen the panel read 30.00 Hz at the unfold (line 1469); it read about 120 Hz only after a 180-degree turn (line 1478) and stayed there for the last 21 s despite a fresh vote (line 1479). Touch is not shown to be the cause: another 1 December log went from 30.00 to 120.64 Hz within a second with a DualSense connected and the on-screen controls hidden. From F7 build 3 on (patch 0010) the panel is read every 240 presents, so a pace line's reading is at most 240 presents old (about 8 s at 30 fps). | measured | Fold 7 direct (panel rates, this phone's log); other (watts: Galaxy S21 Ultra) | confirmed | After unfolding, check that pace lines say 'panel 30 Hz'. If not, set Motion smoothness to Standard on that screen, play with a controller, or change our build's frame-rate vote to the default type (W4). |
| W10-8 | Samsung documents the table postures: Flex mode at 75-115 degrees, the Flex mode panel on the Z Fold7 (app on the top half), and 'Cover and Tent Views ... from gaming to video calls'. Its design guide says a Fold can be folded 'at an angle less than 90 degrees' to use the cover screen. A tent keeps the small screen and frees both faces of the camera half. | documented | Samsung One UI general (the cover-screen-below-90-degrees text dates from the Fold 2/3; the thermal benefit of a tent is my inference) | confirmed | Recommend table play with a Bluetooth controller: unfolded on a stand, or as a tent on the cover screen. First check on One UI 8 that the game stays on the cover screen and the hinge holds. |
| W10-9 | By size an unfolded Fold 7 (158.4 mm) fits the Razer Kishi Ultra (8-inch tablets; 210 mm per a search summary of Razer's support page) and reportedly the GameSir G8 Plus. That a clamp's grip and bridge sit on the chip end is inference; the 'warmer behind a full-width spine' remark is one reviewer's impression that I could not open. | user reports | other (reviews used a Fold 4, Fold 5 and Pixel Fold); where the grip and bridge land on a Fold 7 is my inference from its layout | corrected | — |
| W10-10 | The log's one move to the inner screen (20 s before the end) shows no crash and no measurable extra cost: three swapchain rebuilds, load and clock caps inside the earlier range, headroom flat. The game's render sizes come from the preset, so only the final copy grows. Too short to rule out a small cost. | measured | Fold 7 direct (this phone's log; 20 seconds is too short to show any thermal change) | corrected | — |
| W10-11 | Samsung's launch releases praised cooling for the Fold 5 and Fold 6 (1.6x larger vapor chamber) and said nothing for the Fold 7; in an interview Samsung confirmed the Fold 7 swapped the vapor chamber for a graphene sheet of more than twice its area. In September 2026 it wrote that thinner devices leave less room for heat. | documented | Fold 7 direct (Samsung's own statements for the Fold 5, 6, 7 and 8 Ultra) | corrected | — |
| W10-12 | Google's quality guidelines for games on foldables describe the proof to run: play 'on the unfolded inner display for 10 minutes with thermal and frame-timing telemetry' and step the workload down 'before the foldable chassis reaches THERMAL_STATUS_SEVERE'. A simulated graphite-only foldable, checked against experiments, showed a 17 °C spread across the unfolded spreader (ASME, 2019), which fits the Fold 7's one hot half. | documented | Android general (guidelines); other (paper: a generic foldable of the Fold 7's size) | confirmed | Model the acceptance run on it, stretched to 30 minutes and both postures: pass only if thermal status stays below severe and the 30 and 20 fps targets hold. |

## Sources and re-check notes

**W10-1**

- https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened (2026-08-04): "The majority of the heat remained concentrated on the right side of the phone too, with minimal transference over to the left half." / "the foldables both seem to be hovering between 35C/95F and 37C/99F"
- https://www.sammobile.com/opinion/why-samsung-galaxy-z-fold-is-becoming-my-dream-phone-old-school-gamer/ (2026-07-08, owner's impression): "only the half containing the SoC got warm. And because the frame is split in two by the hinge, heat doesn't transfer as easily from one side to the other."
- https://www.androidauthority.com/iphone-duo-hinge-cooling-breakthrough-3722435 (2026-10-13): "The hinge itself does not typically form part of the thermal dissipation solution."
- the research notes section B, S2, S6, S14
- Re-check (corrected): Measured, Fold 7 direct. Tom's Guide (2026-08-04) read in full: all quotes real, 80 s to 40 °C unfolded, 35-37 °C folded at 10 min, no scores. Omitted: heat was "slowly spreading out over both halves", and a 10-minute run is no steady state. Notebookcheck's max-load grid (most likely folded, by its geometry) shows the cover glass at 42.1 °C against 42.5 °C on the back, so folded the cover face radiates too.
  - https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened (2026-08-04): "before slowly spreading out over both halves of the phones"
  - https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html (2025-08-21): upper side "42.1 °C" max, "Average: 35.1 °C"; bottom "42.5 °C", "Average: 35.3 °C"
  - https://www.sammobile.com/opinion/why-samsung-galaxy-z-fold-is-becoming-my-dream-phone-old-school-gamer/ (2026-07-08): quote real

**W10-2**

- the research notes section D (inputs and arithmetic)
- the research notes:337 "6.3 W at the same rise if the heat spread evenly across the hinge (it will not fully, so call it 5-6 W)"
- the research notes:36-37 Notebookcheck grid, "Average: 35.1 °C" / "Average: 35.3 °C" at "Room Temperature 22 °C"
- doi 10.1115/1.4042472 (J. Electron. Packag., 2019-03-01), abstract via https://api.openalex.org/works/doi:10.1115/1.4042472 : "using a graphite heat spreader, the temperature difference across the spreader's surface is about 17 °C"
- Re-check (corrected): Inferred, Fold 7 direct. Arithmetic reproduces (0.027 m² folded, 0.024 m² hot half, about 10 W/m²K, 13.2 K rise). But 3.3 W is a model output: Notebookcheck gives no chip power or fold state; throttling follows a sensor near the chip, not the surface average; the cool half's share is a guess. Samsung says the Fold 7's graphene sheet area "more than doubled" against the Fold 6 chamber; whether it bridges the hinge is unknown.
  - the research notes (arithmetic section)
  - https://www.t3.com/tech/android-phones/samsung-confirms-silicon-carbon-battery-testing-for-future-galaxy-phones-following-years-of-work (2025-07-14): "The area of the graphene sheet has more than doubled compared to the Fold 6 vapour chamber"
  - https://api.openalex.org/works/doi:10.1115/1.4042472 (2019-03-01): "about 17 °C" (graphite case is simulation; experiments calibrated the model on two TGPs)

**W10-3**

- https://www.techarp.com/reviews/samsung-galaxy-z-fold-8-performance (NOT READ: HTTP 403; search snippet only: "Its internal flash storage was 6.7% faster on the Cover Screen than on the foldable display. This is likely due to lower thermal pressure")
- https://www.pcmag.com/news/exclusive-iphone-duo-18-pro-cooling-system-apple-engineers-reveal-trick (2026-10-13): "its thickness doubles when closed. This is a problem when it comes to heat." / "Apple routed a flexible graphite pipe through the hinge itself to transfer heat between the two halves"
- https://www.mi.com/global/support/faq/details/KA-257004/ (undated, Xiaomi support): "You can keep the device unfolded during extended use to improve cooling efficiency"
- the research notes:368 "No review states whether its stress run was folded or open"
- kit/README.md:88-92 (bench, ab, heat log, heat check, heat wait)
- Re-check (confirmed): Mixed grade: absence is unverified-by-search; quotes documented, other designs. Two WebSearch runs found no Fold 7 scores in both postures. TechARP is HTTP 403 for me too; a search summary shows it tested both Fold 8 screens (AnTuTu), but no "22 % / 27 %" figure appeared. PCMag and Xiaomi quotes read and real. T3's Fold 7 review says "Play unfolded, and there's more heat dissipation possible": opinion, not a measurement.
  - https://www.pcmag.com/news/exclusive-iphone-duo-18-pro-cooling-system-apple-engineers-reveal-trick (2026-10-13): "its thickness doubles when closed. This is a problem when it comes to heat."
  - https://www.mi.com/global/support/faq/details/KA-257004/ (undated): "You can keep the device unfolded during extended use to improve cooling efficiency"
  - https://www.t3.com/tech/phones/samsung-galaxy-z-fold-7-review (2025-07-16)

**W10-4**

- the research notes section D, "Time behaviour"
- the research notes:346-348 "a fall of 3.6 °C, 0.8 °C a minute" / "Cool-down at rest, folded, still air: half the excess gone in about 8 minutes ... Unfolded: 4, 9 and 15 minutes."
- https://www.tomsguide.com/phones/samsung-phones/i-used-a-thermal-camera-to-see-how-hot-the-galaxy-z-fold-8-ultra-gets-compared-to-the-galaxy-s26-ultra-heres-what-happened (2026-08-04): "the temperature started to drop pretty rapidly once the stress test stopped running"
- Re-check (corrected): Inferred, Fold 7 direct. The time constants reproduce (183 J/K over 0.27 W/K is 11 min; unfolded about 6 min) and hold whether or not heat crosses the hinge, since unfolding exposes 1.76 times the area for the same mass. The log figure is wrong: the session's audio clock ends at 149.7 s, and like-for-like headroom fell 1.13 to 1.05 in about 2.2 minutes, unevenly.
  - research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log:437 "at 13.7 s"; :484 "headroom 1.13"; :1590 "headroom 1.05"; :1593 "at 149.7 s"
  - the research notes:346 "about 4.5 minutes ... 0.8 °C a minute" (origin of the wrong figure)

**W10-5**

- https://www.displaymate.com/Galaxy_S20_ShootOut_1U.htm (2020): "1.00 watts with 460 cd/m2 14.4 inch2 Screen Area" / "1.30 watts with 476 cd/m2 17.7 inch2 Screen Area" (50% Average Picture Level)
- https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p3.php (2025-07-18): "With the extra brightness boost setting in manual mode, we achieved a maximum brightness of 707 nits." / "In manual mode, we measured a brightness of up to 688 nits, while auto mode boosted the brightness to 1,409 nits."
- the research notes section C (table)
- Re-check (confirmed): Inferred scaling from measured figures; other panels (Galaxy S10 / S20 Ultra), brightness limits Fold 7 direct. DisplayMate read: "1.00 watts with 460 cd/m2 14.4 inch2" at 50 % picture level gives 0.151 mW per square inch per nit; the table values reproduce (0.35, 1.23, 0.60, 2.09 W). GSMArena read: 707 nits inner with Extra brightness, 688 cover, 1,408 / 1,409 auto. DisplayMate measured at the wall, on 2019-2020 panels: an upper-middle estimate.
  - https://www.displaymate.com/Galaxy_S20_ShootOut_1U.htm : "1.00 watts with 460 cd/m2 14.4 inch2 Screen Area"
  - https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p3.php (2025-07-18): "we achieved a maximum brightness of 707 nits"

**W10-6**

- https://www.phonearena.com/news/We-tested-Galaxy-Fold-7-Cover-Screen-vs-Main-Screen-Here-is-the-difference-in-battery-consumption_id172553 (2025-07-23, updated 2025-08-18): "Cover Screen / 7 hours 46 minutes" / "Main Screen / 6 hours 38 minutes"; "We always first carefully set the brightness levels to the same number"
- https://news.samsung.com/global/samsung-galaxy-z-fold7-raising-the-bar-for-smartphones (2025-07-09): "(2184 x 1968), 368ppi" / "(2520 x 1080, 21:9), 422ppi"
- https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p3.php (2025-07-18): "11:44h Active Use Score" against "12:56h Active Use Score" on the cover screen
- the research notes section C
- Re-check (confirmed): Measured (hours), Fold 7 direct; watts are arithmetic. PhoneArena archive copy read: "Cover Screen / 7 hours 46 minutes", "Main Screen / 6 hours 38 minutes"; web 14 h 55 min against 14 h 18 min; equal brightness stated, value not given. With 17.07 Wh nominal: 2.20 against 2.57 W and 1.14 against 1.19 W. Whole-phone power, not pure panel power. Area ratio 31.7 / 15.3 is 2.07.
  - https://www.phonearena.com/news/We-tested-Galaxy-Fold-7-Cover-Screen-vs-Main-Screen-Here-is-the-difference-in-battery-consumption_id172553 (2025-07-23, updated 2025-08-18; Internet Archive copy 2025-09-07)

**W10-7**

- research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log:423 "[vk] display refresh 30.17 Hz"; :1468 "on-screen controls: 15 in a 2184x1968 view ... shown"; :1478 "swapchain 2184x1968 ... refresh 120.05 Hz"; :1590 "window 30 fps, panel 120.02 Hz"
- https://news.samsung.com/global/samsung-galaxy-z-fold7-raising-the-bar-for-smartphones (2025-07-09): "120Hz adaptive refresh rate (1~120Hz)" for both screens
- https://www.oled-a.org/ltpo-phone-screen-descriptions-how-to-extend-phone-battery-life-etc_070421.html (2021): "~180mW power penalty that is present at all times, even on a black static screen, because of 120 Hz"
- the research notes:247-255 and :367-371 (touch boost under a FIXED_SOURCE vote; "the 120Hz mode comes at a huge 300mW cost in baseline power")
- Banana Native F7 source: dm/gfx/vk_android/vka_present.c:804 "ANATIVEWINDOW_FRAME_RATE_COMPATIBILITY_FIXED_SOURCE"
- Re-check (confirmed): Measured, Fold 7 direct (rates); other phone (watts). Log re-counted: 22 cover-screen pace lines, 17 near 30 Hz, 5 near 120 Hz; all 4 inner-screen lines 120.02-120.05 Hz. *Corrected 3 Dec 2026 ([Adreno 830 report](../../adreno-830/README.md), section 4.3):* the 17 include 11 lines (log lines 674-1208) that repeat one reading, because that build stopped reading the panel 300 presents after each vote; the 11 fresh cover-screen readings are 6 near 30 Hz and 5 near 120 Hz (W10-7 above). On-screen controls appear in the log only after the unfold. Samsung spec "1~120Hz" for both. oled-a quote real (S21 Ultra, dark room, forced 120 Hz). Caveats: the log reports the display mode, not the physical scan; Motion smoothness Standard gives 60 Hz, not 30.
  - research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log:1468, :1478, :1518, :1546, :1574, :1590
  - https://www.oled-a.org/ltpo-phone-screen-descriptions-how-to-extend-phone-battery-life-etc_070421.html : "~180mW power penalty that is present at all times"
  - https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p3.php : "The standard caps the refresh rate to 60Hz."

**W10-8**

- https://www.samsung.com/us/support/answer/ANS10003223/ (2026-08-06): "Cover and Tent Views offer additional ways to use your device, supporting activities from gaming to video calls"; Flex mode panel "Available on the Galaxy Z Fold3, Z Fold4, Z Fold5, Z Fold6, Z Fold7"
- https://www.samsung.com/uk/mobile-phone-buying-guide/samsung-flex-mode/ (2026-08-12): "positioned anywhere between 75 and 115 degrees"
- https://developer.samsung.com/one-ui/foldable/flex-mode.html (Internet Archive copy of 2021-05-12): "you can fold the phone at an angle less than 90 degrees and use the cover screen"
- the research notes section E (posture table)
- Re-check (confirmed): Documented, Samsung One UI general; the tent's thermal benefit is inference. Samsung US page (2026-08-06) read: "Cover and Tent Views ... supporting activities from gaming to video calls"; panel list includes Z Fold7. Samsung UK (2026-08-12): "between 75 and 115 degrees". The 2021 developer page was not re-read. Notebookcheck adds that the Fold 7 hinge holds "across a wide range of opening angles". Whether One UI 8 keeps a game on the cover screen in a tent remains untested.
  - https://www.samsung.com/us/support/answer/ANS10003223/ (2026-08-06)
  - https://www.samsung.com/uk/mobile-phone-buying-guide/samsung-flex-mode/ (2026-08-12)
  - https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html (2025-08-21)

**W10-9**

- https://www.androidauthority.com/gamesir-g8-plus-review-3463391 (2024-08-11): "this design also covers the entire back of your phone, which led to my phone feeling a bit warmer than it did with the Razer Kishi Ultra"; "accommodate devices up to 210mm (8.46 inches) long"
- https://www.xda-developers.com/razer-kishi-ultra-review/ (2024-05-25): "up to eight inches in size"; "the screens of foldable phones would flip upward — as opposed to downward on the Kishi Ultra"
- https://news.samsung.com/global/samsung-galaxy-z-fold7-raising-the-bar-for-smartphones (2025-07-09): "Unfolded 143.2 x 158.4 x 4.2mm"
- the research notes:17 and :97-99 (chip at the top of the camera half; USB-C assembly under the back panel)
- Re-check (corrected): User reports, other phones; grip placement inferred. XDA read: "up to eight inches in size", foldable screens flip "downward on the Kishi Ultra" (Fold 4, Pixel Fold). Android Authority's G8 Plus review is unreachable (403); a search excerpt supports the narrower-spine heat remark and a Z Fold 5 fit, but I did not see "bit warmer" or "210mm". A search summary of Razer's support page gives 210 mm maximum length and 13.5 mm thickness.
  - https://www.xda-developers.com/razer-kishi-ultra-review/ (2024-05-25)
  - https://www.androidauthority.com/gamesir-g8-plus-review-3463391 (NOT READ: HTTP 403)
  - https://mysupport.razer.com/app/answers/detail/a_id/14048 (search summary only)

**W10-10**

- research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log:1464 "panel 30.17 Hz; thermal 4, headroom 1.05"; :1469 "swapchain 1968x2184 ... (surface 0x2: pre-rotated)"; :1473 "surface rotation 0x2 → 0x1: new swapchain"; :1478 "swapchain 2184x1968 ... (surface 0x4: pre-rotated)"; :1590 "headroom 1.05"
- Banana Native F7 source: android/README.md:128-129 "the window size the host gives the game" / "Each choice sets the window ... and the 3D scene inside it"
- https://developer.android.com/games/develop/multiplatform/support-large-screen-resizability : "moved between the inner and outer display on foldable devices resulting in a configuration change for window size and, on some devices, orientation"
- https://developer.android.com/games/large-screen/foldables : "an unfolded foldable renders roughly twice the pixel count of a standard phone"
- https://developer.android.com/games/optimize/vulkan-prerotation : "Handling orientation properly stops GPU preemption by SurfaceFlinger almost entirely"
- kit/f7kit/heatlog.py:28 FOLD7_SCREENS
- Re-check (corrected): Measured, Fold 7 direct, 20 s only. Log lines real: three swapchains (:1469, :1474, :1478), pre-rotation, headroom 1.05 / 1.05 / 1.04 / 1.05. But frame rate fell from 4.5 to 3.5 fps with more draws, and GPU and CPU caps toggled between the same two steps before and after. Twenty seconds with a changing scene cannot show 'nothing'. Android resizability quote read and real; pre-rotation page not re-read.
  - research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log:1444-1590 (fps 4.5, 4.6, then 4.1, 3.5, 3.5, 3.5; GPU MHz 222, 222, 160, 160, 222, 160)
  - https://developer.android.com/games/develop/multiplatform/support-large-screen-resizability : "moved between the inner and outer display on foldable devices resulting in a configuration change"
  - Banana Native F7 source: android/README.md:128-129

**W10-11**

- https://news.samsung.com/global/samsung-galaxy-z-flip5-and-galaxy-z-fold5-delivering-flexibility-and-versatility-without-compromise (2023-07-26): "can comfortably handle marathon gaming sessions with its advanced cooling system"
- https://news.samsung.com/global/samsung-galaxy-z-fold-6-and-z-flip-6-elevate-galaxy-ai-to-new-heights (2024-07-10): "1.6x larger vapor chamber for the ability to game for longer, while still maintaining performance"
- https://news.samsung.com/global/samsung-galaxy-z-fold7-raising-the-bar-for-smartphones (2025-07-09): a read focused on cooling words returned no such sentence; processor paragraph: "performance boosts of 41% in NPU, 38% in CPU, and 26% in GPU"
- https://news.samsung.com/us/253g-201g-engineering-behind-thinner-lighter-galaxy-z-fold/ (2026-09-08): "As a device gets thinner, there is less room to manage the heat generated inside. Samsung uses graphite with improved thermal performance"
- Re-check (corrected): Documented, Fold 7 direct. All four Newsroom quotes read and real. But Samsung did speak about the Fold 7's cooling on record: its Head of Smartphone Product Planning told T3 (2025-07-14) "we changed the vapour chamber to high-density graphene sheet. The area of the graphene sheet has more than doubled compared to the Fold 6 vapour chamber". The researcher's notes do not contain this.
  - https://www.t3.com/tech/android-phones/samsung-confirms-silicon-carbon-battery-testing-for-future-galaxy-phones-following-years-of-work (2025-07-14)
  - https://news.samsung.com/us/253g-201g-engineering-behind-thinner-lighter-galaxy-z-fold/ (2026-09-08)
  - https://news.samsung.com/global/samsung-galaxy-z-fold-6-and-z-flip-6-elevate-galaxy-ai-to-new-heights (2024-07-10)
  - https://news.samsung.com/global/samsung-galaxy-z-flip5-and-galaxy-z-fold5-delivering-flexibility-and-versatility-without-compromise (2023-07-26)

**W10-12**

- https://developer.android.com/games/large-screen/foldables (undated): "Play active gameplay on the unfolded inner display for 10 minutes with thermal and frame-timing telemetry enabled." / "step down the rendering workload before the foldable chassis reaches `THERMAL_STATUS_SEVERE`"
- doi 10.1115/1.4042472 (2019-03-01), abstract via https://api.openalex.org/works/doi:10.1115/1.4042472 : "In the fully unfolded configuration, using a graphite heat spreader, the temperature difference across the spreader's surface is about 17 °C."
- Re-check (confirmed): Documented, Android general; paper is another design. Android foldables page read: both quotes real (10-minute unfolded test; step down before `THERMAL_STATUS_SEVERE`). OpenAlex abstract rebuilt: "about 17 °C" across a graphite spreader, unfolded, 3.3 W plus 2.5 W sources. Small stretch: experiments calibrated the model on two vapor-chamber parts, so the graphite case is simulation only, and its spreader spans the hinge.
  - https://developer.android.com/games/large-screen/foldables (undated)
  - https://api.openalex.org/works/doi:10.1115/1.4042472 (2019-03-01)

## Found by the re-check

- Samsung on record about the Fold 7 (Minseok Kang, Head of Smartphone Product Planning, to T3, 2025-07-14): "we changed the vapour chamber to high-density graphene sheet. The area of the graphene sheet has more than doubled compared to the Fold 6 vapour chamber". Documented, Fold 7 direct. https://www.t3.com/tech/android-phones/samsung-confirms-silicon-carbon-battery-testing-for-future-galaxy-phones-following-years-of-work
- Notebookcheck's max-load grid (22 °C room) has its hot column on the left of the front and the right of the back, so it was most likely taken folded. Then the cover glass over the chip reaches 42.1 °C against 42.5 °C on the back: folded, keep fingers and clamps off the top of the cover screen too. Inferred from measured data. https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html
- The 1 December session lasted 149.7 s by the log's audio clock (line 1593), not 4.5 minutes. Like-for-like headroom fell 1.13 to 1.05 in about 2.2 minutes, unevenly (it rose to 1.11 during loading). Any cooling rate or time constant fitted to '0.8 °C a minute over 4.5 minutes' (W5.md:346) needs redoing. Measured, Fold 7 direct.
- Motion smoothness 'Standard' caps the panel at 60 Hz, not 30 (GSMArena, 2025-07-18: "The standard caps the refresh rate to 60Hz"). The runner's pace line reports the display mode from vkGetRefreshCycleDurationGOOGLE, not the physical scan of the LTPO panel, so '120 Hz' in the log is an upper bound. https://www.gsmarena.com/samsung_galaxy_z_fold7-review-2856p3.php
- Tom's Guide (2026-10-25) ran a Fold 8 unfolded, screen up on a plastic mat, 20 minutes: 51.4 % stability; outside 96 °F while 3DMark's internal sensor rose from 95 to 113 °F. A cool surface does not mean an unthrottled chip, so posture tests must read headroom and clock caps, not touch. Fold 8, not Fold 7. https://www.tomsguide.com/phones/iphones/i-put-the-iphone-duo-and-galaxy-fold-8-through-a-thermal-torture-test-heres-the-winner

## Open questions

- Which posture sustains more on this Fold 7? Not measured by anyone. Run the A/B in notes section F (folded on a stand against unfolded on a stand, 15 minutes, same scene, start at headroom 0.70 or less).
- Does the inner panel settle at 30 Hz when nothing touches the screen, and does it stay at 120 Hz with touch controls? The log has only 20 seconds on the inner screen.
- Does One UI 8 keep a running game on the cover screen when the phone stands as a tent (opened less than 90 degrees), and does the hinge hold below Samsung's 75-degree Flex range?
- Do Samsung's skin-temperature thresholds or sensors change with the fold state? Compare `adb shell dumpsys thermalservice` folded and unfolded.
- Real display watts on each screen of this phone: read battery power with the kit's bench at one paused picture and one brightness on both screens.
- TechARP's Fold 8 folded-against-open scores (22 % against 27 % slower) could not be read; unverified.
- Controller fit: the makers' size limits were not checked (shared WebSearch budget ran out), and whether a 4.2 mm thin unfolded Fold 7 sits securely in the jaws is unknown.
- The W5 notes budget 5-6 W unfolded; my estimate is 3.1-4.2 W. The synthesis should use the lower range until the A/B run has been done.
