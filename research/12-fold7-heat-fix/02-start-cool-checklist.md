# Start cool: the checklist

The 1 December session failed before it began: the phone was at thermal status 4 when the game started. No setting inside the game changes that. This page is the routine that does. It needs no computer.

## Why the start matters so much

| Thermal status | GPU clock the phone allowed that day | What the game got |
|---|---|---|
| 0 to 1 | 1,200 MHz (as play began in the morning session) | 29.7 fps median in light scenes |
| 2 (moderate) | 525 to 967 MHz | 26.6 fps median in 3D |
| 3 (severe) | 389 to 607 MHz | 20.7 fps median in 3D |
| 4 (critical) | 160 to 222 MHz | 3 to 5 fps in 3D |

A phone at status 4 does not cool by playing on: on 1 December its headroom stopped falling while it was still critical. It cools with the game closed.

## Before a session

Do these in order. The first four remove heat; the rest stop new heat from arriving.

1. **Charge earlier, then unplug.** A 30-minute session uses under a quarter of the battery. Never play on a wireless charger. If the phone must stay on a cable, set Settings › Battery › Battery protection to Maximum 80 % and start above that level, so the battery is not being charged; this is an unmeasured fallback, not an equal of unplugged.
2. **Take the phone out of its case.**
3. **Restart the phone, wait two minutes, and open nothing else.** On 1 December only 4.4 GB of 16 GB was free at the start and 7.8 GB went into compressed memory in two and a half minutes. Compressing memory is CPU work. Aim for 8 GB or more available (Settings › Device care › Memory shows it).
4. **Let it rest until it is cool**: screen off, unfolded, standing on a hard surface or a stand, in the coolest room you have, out of sun. A desk fan shortens the wait. No fridge, freezer or ice: moisture condenses inside the phone.
5. **Check that nothing is working in the background.**
   - In Banana Native, the game's card must read plain **Ready**: not "updating shaders", "game code update", "Checking shaders" or a Prepare in progress. After installing a new build of the app, open the launcher once, give it time to finish, and let the phone cool again. On evenings with several test builds, turn off Settings › System › Update shaders automatically so no shader job starts by itself.
   - No system or app update downloading (Settings › Software update; Play Store and Galaxy Store).
   - No backup running. Fold 7 owners traced a hot, draining phone to a WhatsApp backup that never finished. Settings › Battery shows which apps have been busy.
6. **Set the screen and the radios**: Adaptive brightness and Extra brightness off, the slider near the middle. Airplane mode if the game needs no network, with Bluetooth back on only for a controller. No screen recording, mirroring or DeX.
7. **Stand the phone open on a stand** and use a separate controller, hands off the camera-side half. If you play folded, keep fingers off the top of the cover screen and the top of the back.

## The start check

Start the game and look at the overlay at the title screen (Settings › Performance › Overlay; turn on the battery and CPU items).

| Reading | Start | Do not start |
|---|---|---|
| Battery temperature | 35 °C or less | above 35 °C |
| CPU clock caps | 1,996 and 1,958 MHz or higher | a lower pair (1,785 / 1,689 or less) |
| Throttle dot | green, or red only because of the CPU pair above | yellow or red with a lower CPU pair or a warm battery |

If the check fails, stop the game at once (in-game panel › Stop) and go back to step 4. Looking costs a few seconds at the title screen; playing on costs the session.

Why the dot alone is not enough on this phone. Its rules are: yellow from thermal status 1, headroom 0.85 or a CPU cap below 85 % of the top clock; red from status 2, headroom 1.0 or a cap below 65 %. Samsung appears to hold this app's CPU at 1,996 / 1,958 MHz even on a cool phone (two Galaxy S25 models logged that pair at thermal status 0), which is 57 % of the top clock: red by the dot's rule, with no heat. So read the numbers. For certainty, turn on Controls › Show the log over the game: the five-second line must read `thermal 0` and a headroom of 0.70 or less.

With a computer the same check is `python3 kit/f7.py heat check`, and `heat wait` waits until it passes. It reads thermal status 0, headroom 0.70 or less, battery 35 °C or less, no CPU or GPU clock cap, not on a charger, and 8 GB of memory available.

Two other gauges on the phone:

- **Good Guardians › Thermal Guardian** (Galaxy Store) draws the phone's temperature over 24 hours against Samsung's threshold and lists what was running. Use it to see whether the phone was above the line before you started. Leave its threshold slider at 0.
- The dialer code `*#0228#` that used to show the battery temperature is reported not to work on One UI 8 or later.

## During a session

- **Watch the CPU pair and the battery temperature.** A pair falling below 1,996 / 1,958 MHz means Samsung has started cutting for heat: pause or stop.
- **Use Pause as a break.** A paused game uses no game CPU. In the log the paused app still finished one compile and then went quiet.
- **Do not leave the app.** On 1 December a few seconds in the background went with 3.3 GiB more of the game being pushed into compressed memory.
- **Set the cap to 20 before open areas** ([03-runner-cool-profile.md](03-runner-cool-profile.md)).

## After a session, and between test runs

- Stop the game, unfold the phone, stand it up, screen off.
- Never run tests back to back. Every start that day was warmer than the one before: status 2 in the morning, 2 in the evening, 4 at 23:30.
- How long to wait is not measured for this phone. A simple model says the folded phone at rest loses half its excess heat in about 8 minutes and nine tenths in about 26; unfolded, about 4 and 15. As a rough guide after a stop at status 4: 10 to 15 minutes bare and open in a cool room, 20 to 30 in a case or a warm room. One benchmark maker advises 15 minutes between runs, and Chromium's performance lab starts a run only at a battery temperature of 35 °C or less. Go by the start check, not by the clock.
- After installing a new build, the first start compiles pipelines for minutes. Treat it as a warm-up, not a session: [03-runner-cool-profile.md](03-runner-cool-profile.md), section 5.

## Safety lines

- Stop if the phone shows a heat warning, dims the screen by itself or closes apps. Samsung's order of events is a warning, then a dimmer screen, slower clocks and paused charging, then closed apps, then power off.
- Samsung's stated room range is 0 to 35 °C.
- Do not raise Thermal Guardian's threshold to get through a hot start. Its whole range is 2 °C; the phone on 1 December was about 5 °C past the severe line.
- Never charge a phone that has been chilled below room temperature.
