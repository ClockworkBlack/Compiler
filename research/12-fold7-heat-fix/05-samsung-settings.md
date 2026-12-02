# Samsung's side: what throttles the phone, and which settings help

The log says the phone runs Android 16, so One UI 8.0 or 8.5 (which one is not known). One UI 9 (Android 17) reached US Fold 7 units from early October 2026 and is not installed. Menu names below are for One UI 8 and differ a little between 8.0 and 8.5; check them against the phone.

## 1. What is doing the throttling

- **Samsung's own heat manager sets the clock caps.** Every CPU cap pair in the 1 December log (960/1017, 1152/1401, 1363/1401, 1555/1689, 1785/1689, 1996/1958 MHz) is a row of one table in the Galaxy S25+ kernel source, written by Samsung's system software as a single vote for both clusters. The caps follow the skin temperature, with some sensitivity to load: they rose in the light menu as the phone cooled and fell back when the heavy scene began.
- **It also keeps a ceiling on the app that is not heat.** The highest CPU pair in the log is 1,996 / 1,958 MHz. A Galaxy S25 and an S25+ running this runner on One UI 9 logged the same pair at thermal status 0, one at headroom 0.62. So with the runner in front, Samsung appears to hold the CPU near 2.0 GHz of 3.53 and 4.47 whatever the temperature; heat lowers it further. No such ceiling showed on the GPU: the morning log of 1 December read the full 1,200 MHz as play began.
- **It acts early.** Two third-party notes from a Galaxy S25 Ultra give its skin thresholds as light 40, moderate 42, severe 45 and critical 47 °C. If the Fold 7 matches, the session ran from about 48.9 °C down to about 46.5 °C. One S25 owner reports a sideloaded runner held at 222 MHz GPU and 0.96 to 1.40 GHz CPU at status 2, about 42 °C; S25 Ultra owners say throttling starts as the temperature passes about 40 °C.
- **Status 4 means there is nothing left to give.** Android defines critical as the platform having "done everything to reduce power".
- **The GPU cap is the kernel's thermal level.** An app's request for the highest clock is resolved to the highest level still allowed under that cap, never above it.

The Fold 7's own threshold table is not public. `adb shell dumpsys thermalservice` prints it without root ([08-proof-plan.md](08-proof-plan.md)).

## 2. No setting removes the limits

| Idea | Verdict | Why |
|---|---|---|
| A "disable thermal throttling" switch | Does not exist on retail phones | It was one leaked screenshot of an internal One UI 7 build in November 2024. A hidden screen that worked on One UI 6.0 is reported patched since 6.1 and gone on One UI 7 |
| Disabling the Game Optimizing Service or Samsung's device-health service over adb | Dead end | Tried on One UI 8 (a Galaxy Tab S8 Ultra): the clamp did not move, and the health service re-enabled itself within a minute |
| Renaming the app to look like a known game or benchmark | Dead end | Tried in the same test: no change. This repository already rejected it in report 11 |
| `cmd game mode performance`, `cmd game set` | No effect | Android ignores them for an app not declared a game, and they only scale resolution and frame rate |
| `cmd thermalservice override-status` | Not a fix | It changes the number Android reports to apps. Temperatures and clock caps stay. Useful only to test a heat governor |
| Raising Thermal Guardian's threshold | Do not | See section 3 |

Without root the limits cannot be lifted, so the plan is to stay under them: make less heat, shed more, start cool.

The same behaviour was measured on a Galaxy Tab S8 Ultra with One UI 8 (an older chip, at thermal status 0): a sideloaded heavy app's ceilings stayed near 60 %, and none of the tricks in the table above moved them. Marking the app as a game in Game Booster+ was not tried there. One Galaxy S25 report points the other way for load: after its owner cut the game's load, the in-session GPU ceiling rose from 222 to 443–734 MHz. The first cool-start log on the Fold 7 shows its own ceiling: read the CPU pair at thermal status 0.

## 3. Thermal Guardian

Thermal Guardian is a module of Good Guardians in the Galaxy Store. A US Fold 7 owner reports installing it on One UI 8.

- **What its slider does.** Samsung describes it as moving the threshold at which performance is throttled by up to two degrees either way. That raising it delays screen dimming and lets the phone run warmer comes from users' reports. Its effect on CPU and GPU clocks in a game has not been measured by anyone, and its threshold is not Android's skin threshold: a Galaxy S24 Ultra shows 48 °C as its default. What the slider does to thermal status and headroom has to be read on the Fold 7.
- **Why it cannot rescue a hot start.** Its whole range is 2 °C. On 1 December the phone was about 4 to 5 °C past Android's severe line when the game started.
- **Use it as a gauge.** Its 24-hour graph shows the phone's temperature against the threshold and which apps were running. Start a session only when the graph is below the line.
- **Leave the slider at 0** until cool-start runs exist. Raising it on a phone that reaches thermal status 4 is the one unsafe thing in this file. Lowering it by 1 or 2 is a possible later test: the phone throttles earlier and stays cooler.
- Its "Additional settings" are extra limits you can opt into while the phone is heating: limit CPU boosting, lower maximum brightness, lower motion smoothness, 5G off. They are off by default on the US Fold 7 by the same owner's report. The same savings can be set by hand from the start (section 5).
- Users report its settings being reset by updates and restarts. Check it after any system update.

## 4. Is the runner a game, to Samsung?

This decides which Samsung settings apply, and it is not known for this build.

| If One UI treats it as | Then |
|---|---|
| An ordinary app (likely for a sideloaded APK) | The **Light** performance profile can apply. Game Booster's modes, per-game frame cap and Pause USB PD do not |
| A game | Game Booster's per-game settings and Pause USB PD apply, and the Game Optimizing Service manages its heat. The Light profile does not: Samsung says it "does not affect or apply to game performance" |

How to tell: whether the app shows in Gaming Hub, and `adb shell cmd game list-modes dev.nxnative.android.f7`.

How to change it: one US owner reports that adding a sideloaded app to Gaming Hub by hand (More options › Add games) was not enough: "it says it isn't a game". Good Lock's **Game Booster+** › **Game category settings** marks any app as a game. Samsung warns that a non-game app set as a game "may malfunction". What Samsung then applies to the runner (modes, Pause USB PD, clock limits, heat policy) is untested.

Do not change this before a baseline exists. Then test both sides once (run H in the proof plan).

## 5. Settings worth using

| Setting | Path on One UI 8 | Effect | Evidence |
|---|---|---|---|
| Battery protection, Maximum 80 % | Settings › Battery › Battery protection | If the phone must stay plugged in: above the limit it runs from the charger without charging | Samsung's own description; no game or charger condition |
| Brightness near the middle; Adaptive brightness and Extra brightness off | Settings › Display | Up to about 1 W at the top of the brightness range | Scaled from published panel measurements |
| Motion smoothness Standard | Settings › Display › Motion smoothness, set once per screen | Caps the panel at 60 Hz. Small saving | Documented; saving not measured here |
| Restart, or Device care › Memory › Clean now | Settings › Device care | Frees memory other apps hold, so the game is not compressed into swap | Samsung's documented housekeeping; the log shows the need |
| Auto download over Wi-Fi off while testing | Settings › Software update | No system update arriving mid-test; phones run warm for a day or two after a major update | User reports |
| Airplane mode with Wi-Fi off, if the game needs no network | Quick panel | Removes radio heat | General; not measured here |

## 6. Settings to test, one at a time, after a cool-start baseline

| Setting | Path | What it may do | Risk |
|---|---|---|---|
| Light performance profile (app not a game) | Settings › Device care › Performance profile › Light | "Slightly reduces its maximum processing speed to limit heat generation". On a Galaxy S23 Ultra it cut the prime core from 3.36 to 2.84 GHz and its power from 4.9 to 3.0 W; nothing is published for this chip | Lower frame rate outdoors, where the GPU is already the limit |
| Game Booster+ AP clock limitation (app a game) | Good Lock › Game Booster+ › CPU and GPU settings | Separate CPU and GPU sliders from Min to Max: a per-game clock ceiling. Game Booster+ 2.0.00.29 and later on One UI 8.5, on "eligible" devices | Whether the Fold 7 is eligible, what the sliders mean in MHz and whether they lower the clock the runner asks for are all unverified. Saving a change can restart the game |
| Game Booster per-game settings (app a game) | Gaming Hub › More options › Game Booster, or Settings › Advanced features › Game Booster settings | Game optimization level, FPS (20 to 60) and resolution per game. Use Standard (Balanced on One UI 8.5), not Performance. Which mode runs cooler on this chip is unmeasured | The runner already has its own cap and resolution; two caps can fight. After the One UI 8.5 update Game Booster's settings may not open until its data is cleared (Settings › Apps › Game Booster › Storage) |
| Thermal Guardian at −1 or −2 | Good Guardians | Throttles earlier, phone stays cooler | Lower frame rate sooner |

Keep a setting only if both test scenes still meet 30 and 20 fps with a lower headroom.

## 7. Settings to leave alone

| Setting | Why |
|---|---|
| Power saving with "Limit CPU speed to 70%" | A blunt system-wide cap. On a Galaxy S25+ a heavy 3D game became "a stuttering mess" |
| Game optimization › Performance | It replaced the old "Alternate game performance management" toggle, which allowed more heat |
| RAM Plus | By SamMobile's observations it is compressed memory, though Samsung's own pages still say it uses storage (`adb shell cat /proc/swaps` settles it on the phone). Turning it off is reported to leave some compression, and no source shows it lowering heat. Leave it at its default and restart before a session instead. Changing it needs a restart |
| Perf Z, Priority mode, the Labs toggle | Gone since One UI 7 |

## 8. Updating to One UI 9

Treat the update as its own experiment, not as a heat fix. No entry in Samsung's firmware notes for the US Fold 7 mentions heat. The update will probably replace the April 2025 GPU driver, which changes how the runner sets its GPU clock floor, and Android 17 has broken driver-loading tricks in another app this repository builds (report 08). Measure before and after, never in the middle of a test series, and wait two days after updating before judging heat.
