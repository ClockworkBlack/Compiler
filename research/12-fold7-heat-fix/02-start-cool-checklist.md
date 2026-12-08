# Start cool: the checklist

> *Corrected 3 Dec 2026:* 1 statement below was overturned by later work; it is marked where it stands.

The 1 December session failed before it began: the phone was at thermal status 4 when the game started. No setting inside the game changes that. This page is the routine that does. It needs no computer.

Three terms used below:

- **Thermal status** is Android's heat level: 0 none, 1 light, 2 moderate, 3 severe, 4 critical.
- **Headroom** is Android's skin-temperature gauge. 1.0 is where severe throttling starts, and 0.1 is about 3 °C. 0.55 (about 31.5 °C) or less is a cool start; 0.70, the old mark, is not (chain C5.29).
- **The five-second line** is the summary the runner writes to its log every five seconds. It ends with `thermal N, headroom H; CPU MHz …; GPU MHz now/cap`.

## Why the start matters so much

| Thermal status | GPU clock the phone allowed on 1 December | What the game got |
|---|---|---|
| 0 | not yet seen on this phone | — |
| 1 to 2, as play began in the morning session | 1,200 MHz, read once | light scenes 29.7 fps median in the morning session, mostly at status 1 to 2; menus and the title held about 30 fps at every status |
| 2 (moderate) | 607 to 967 MHz in play in the morning session; 443 to 660 MHz through the 22:23 session's menus and save load | 26.6 fps median in 3D in the morning session |
| 3 (severe) | 389 to 607 MHz in play; 660 in the 23:20 session's menus | 20.7 fps median in 3D in the morning session; at 23:20, 15.0 in light scenes and 8.6 in open ones |
| 4 (critical) | 160 to 222 MHz | 3 to 5 fps in 3D |

On 1 December headroom fell from 1.13 to 1.05 in two minutes while the game ran throttled, and the phone was still at status 4 when the session ended. Playing on did not bring it out of critical. Stop the game to cool; how fast the phone then cools has not been measured.

## Before a session

Do these in order. The first four remove heat; the rest stop new heat from arriving.

1. **Charge earlier, then unplug.** A 30-minute session uses under a quarter of the battery. Never play on a wireless charger. Let the phone cool off the charger too: a phone resting on a charger with the screen off is where Google Play installs app updates. If the phone must stay on a cable, set Settings › Battery › Battery protection to Maximum 80 % and start above that level, so the battery is not being charged; this is an unmeasured fallback, not an equal of unplugged.
2. **Take the phone out of its case.**
3. **Restart the phone, wait two minutes, and open nothing else.** On 1 December only 4.4 GiB was available at the start and 7.6 GiB went into compressed memory in about two minutes. Compressing memory is CPU work. Aim for 8 GB or more available, better 10 (Settings › Device care › Memory shows it): the game added about 6 GB after its first frame, so 8 leaves about 2.
4. **Let it rest until it is cool**: screen off, unfolded, standing on a hard surface or a stand, in the coolest room you have, out of sun. A desk fan shortens the wait. No fridge, freezer or ice: moisture condenses inside the phone.
5. **Check that nothing is working in the background.**
   - In Banana Native, the game's card must read plain **Ready**: not "Ready · updating shaders", "Ready · checking shaders", "Checking shaders", "Waiting to check shaders" or a Prepare job in progress. After installing a new build of the app, open the launcher once and give it time to finish: the app may rewrite the game's code (a few minutes) and update shaders on up to four cores, and in our build heat never pauses that job. Then let the phone cool again. Our build has no switch that turns these updates off (upstream added "Update shaders automatically" later).
   - No system or app update downloading (Settings › Software update; Play Store and Galaxy Store). Check before the rest in step 4, not after.
   - No backup running. Fold 7 owners traced a hot, draining phone to a WhatsApp backup that never finished. Settings › Battery shows which apps have been busy.
6. **Set the screen and the radios**: Adaptive brightness and Extra brightness off, the slider near the middle. Airplane mode if the game needs no network, with Bluetooth back on only for a controller. No screen recording, mirroring or DeX.
7. **Stand the phone open on a stand** and use a separate controller, hands off the camera-side half. If you play folded, keep fingers off the top of the cover screen and the top of the back.

## The start check

**From Banana Native F7 patch 0014 on**, the start itself checks the phone first: at thermal status 2 or more, or a headroom of 0.85 or more, a notice shows the readings before anything of the game runs, follows them every 2 s and says when the phone has cooled ("Start anyway" is always there). That notice catches a hot phone; it does not say the phone is cool enough for a long session, so do the check below too. Every start's log then has one `[nxlaunch] heat at start:` line with the readings.

Start the game and stop at the title screen. Two things are on screen:

- **The overlay** (on by default with every item; if the battery or CPU lines are missing, turn them on in Settings › Display › Overlay, or in the in-game panel › Display). It shows the battery in whole degrees and each CPU cluster as cap / top clock in GHz.
- **The log over the game.** Open the in-game panel (the phone's Back, or a swipe in from the right edge), then Controls › **Show the log over the game**. The five-second line appears within a few seconds.

| Reading | Where | Start | Do not start |
|---|---|---|---|
| `thermal` | the five-second line | 0 | 1 or more |
| `headroom` | the five-second line | 0.55 or less | above 0.55 |
| `GPU MHz`, second number | the five-second line | 1200 | anything lower |
| Battery temperature | the overlay | 35 °C or less | above 35 °C |
| CPU lines | the overlay | `CPU 2.0/3.5` and `2.0/4.5 GHz`, or higher first numbers | a first number of 1.8, 1.7 or less (1,785 / 1,689 MHz in the log) |

All five must pass. If one fails, stop the game at once (in-game panel › **Stop the game**) and go back to step 4. Looking costs a few seconds at the title screen; playing on costs the session.

Two cautions about this phone:

- **The CPU pair shows heat only one way.** Samsung appears to hold this app's CPU at 1,996 / 1,958 MHz (`2.0` on the overlay) even on a cool phone: a Galaxy S25+ running this runner logged that pair at thermal status 0. The same pair was also in the 1 December log at thermal status 4. So a lower pair means heat, and the 2.0 pair alone means nothing. That is why the five-second line is part of the check. *Corrected 5 Dec 2026 (staged GRD5, GRL3; `chain verify` V1):* the pair is no fixed hold. In run E (4 Dec, with the cooler) it rose to the top, 3,532 / 4,473 MHz, at thermal status 0, 1 and 2 while the game missed its 20 cap, and sat lower, down to 1,996 / 1,958, in Link's house at status 0 near its 30 cap: the caps follow the app's load as well as heat [inferred]. A pair below 1,996 / 1,958 still came only at status 2 or 3 (both 4 Dec runs).
- **Do not go by the dot.** Its rules are: yellow from thermal status 1, headroom 0.85 or a CPU cap below 85 % of the top clock; red from status 2, headroom 1.0 or a cap below 65 %. The 2.0 GHz ceiling is 57 % of the top clock, so the dot is expected to be red on this phone even when it is cool. *Corrected 5 Dec 2026:* the pair is no fixed ceiling (above), so the dot's colour follows the app's load as well as heat; still do not go by it.

The 35 °C battery mark is a test-lab habit (Chromium's performance lab starts a run only at 35 °C or less), not a Samsung or Android limit. Once the phone's rested values are known ([08-proof-plan.md](08-proof-plan.md), section 2), adjust it.

With a computer the same check is `python3 kit/f7.py heat check`, and `heat wait` waits until it passes. It reads thermal status 0, headroom 0.55 or less, battery 35 °C or less, no GPU clock cap, no CPU pair below 1,996 / 1,958 MHz, not on a charger, and 8 GB of memory available. *Corrected 5 Dec 2026 (the grading of 4 Dec, 03, P1; staged GRD5, GRL3, CPD1; `chain verify` V1, V10):* it no longer passes the 1,996 / 1,958 pair: with the game closed every CPU cluster must be at 85 % of its top clock or more. Run it before starting the game for the cleanest reading.

Two other gauges on the phone:

- **Good Guardians › Thermal Guardian** (Galaxy Store) draws the phone's temperature over 24 hours against Samsung's threshold and lists what was running. Use it to see what warmed the phone before you started. It does not replace the start check: its line is not Android's thermal status. Leave its threshold slider at 0.
- Samsung documents no screen that shows the battery temperature. One tech site says the dialer code `*#0228#` no longer works on One UI 8 or later; this was not confirmed on a second source.

## During a session

- **Watch the five-second line.** The first sign of heat is the second `GPU MHz` number falling below 1200, or `thermal` rising above 1. On the overlay, a CPU first number falling below 2.0 means Samsung has started cutting the CPU for heat. At any of these, pause or stop. *Corrected 5 Dec 2026 (run E of 4 Dec; staged GRD5, GRL3):* a second `GPU MHz` number below 1200 is not by itself a sign of heat: in Link's house every five-second line at the 30 cap from 03:15 to 03:24 read thermal status 0 (headroom 0.76–0.79) with the GPU cap at 832–967 MHz, while the game ran a median 29.5 fps. Go by `thermal` rising above 1, and by a CPU first number below 2.0, which so far came only at status 2 or 3.
- **Use Pause as a break.** A paused game uses no game CPU. In the log the paused app still finished one compile and then went quiet.
- **Do not leave the app.** On 1 December the game's memory in compressed swap grew by 3.2 GiB between two readings a minute apart that included about 7 s in the background. The log cannot say how much of that the switch caused, so do not risk it.
- **Set the cap to 20 before open areas** ([03-runner-cool-profile.md](03-runner-cool-profile.md)).

## After a session, and between test runs

- Stop the game, unfold the phone, stand it up, screen off.
- Never run tests back to back. No recorded start on 1 December was cool: status 2 in the morning, then 2 at 22:23, 3 at 23:20 and 4 at 23:30, which began about 8 minutes after the 23:20 run ended.
- How long to wait is not measured for this phone or its chip. What exists: five older phones at rest took 30 to 55 minutes for the battery reading to settle fully at room temperature. A simple model of the Fold 7 says the folded phone at rest loses half its excess heat in about 8 minutes and nine tenths in about 26; unfolded, about 4 and 15. As a rough guide after a stop at status 4: 10 to 15 minutes bare and open in a cool room, 20 to 30 in a case or a warm room. Test labs rest phones 5 to 15 minutes between short runs. Go by the start check, not by the clock.
- After installing a new build, the first start compiles pipelines for minutes. Treat it as a warm-up, not a session: [03-runner-cool-profile.md](03-runner-cool-profile.md), section 5.

## Safety lines

- Stop if the phone shows a heat warning, dims the screen by itself or closes apps. Samsung's order of events is a warning, then a dimmer screen, slower clocks and paused charging, then closed apps, then power off. Samsung states no temperatures for these steps.
- Samsung's stated room range for use is 0 to 35 °C.
- Do not raise Thermal Guardian's threshold to get through a hot start. The most it can raise is 2 °C; the phone on 1 December was about 4 °C past the severe line in its first five-second summary (headroom 1.13; this assumes Samsung keeps Android's scale of 3 °C per 0.1 of headroom). *Corrected 3 Dec 2026 (chain L5.19, which replaces L5.7; S5.5, C5.11; [05](05-samsung-settings.md), section 3):* the rule stands, the reason does not: the 2 °C moves Samsung's own throttling threshold and the 4 °C is measured against Android's severe line, so the two cannot be compared. Leave the slider at 0 because nobody has shown it helps, and raising it on a phone that reaches thermal status 4 is unsafe.
- Never charge a phone that has been chilled below room temperature.
