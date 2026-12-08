# Samsung's side: what throttles the phone, and which settings help

> *Corrected 3 Dec 2026:* 3 statements below were overturned by later work; each is marked where it stands.

The log says the phone runs Android 16, so One UI 8.0 or 8.5. Its GPU driver build points to 8.0 (the 8.5 firmware carries a newer one), so plan with One UI 8.0 menus and confirm in Settings › About phone › Software information. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "Read by `f7 doctor` on 2 Dec"; chain D10.1):* settled: `f7 doctor` read One UI 8.0 on Android 16 on 2 Dec (firmware F966U1UES5AYJ3, build BP2A.250605.031.A3, bootloader revision 5) [F7], so the One UI 8.0 menus are the right ones. Items marked "One UI 8.5" below will most likely be missing on this phone. One UI 9 (Android 17) reached US Fold 7 units from early October 2026 and is not installed. Menu names differ a little between versions; check them against the phone.

## 1. What is doing the throttling

- **Samsung's own heat manager sets the clock caps.** Every CPU cap pair in the 1 December log (960/1017, 1152/1401, 1363/1401, 1555/1689, 1785/1689, 1996/1958 MHz) is a row of one table in the Galaxy S25+ kernel source, written by Samsung's system software as a single vote for both clusters. The caps follow the skin temperature, with some sensitivity to load: they rose in the light menu as the phone cooled and fell back when the heavy scene began.
- **It also keeps a ceiling on the app that is not heat.** The highest CPU pair in the log is 1,996 / 1,958 MHz. A Galaxy S25+ running this runner logged the same pair at thermal status 0 (headroom about 0.80); a second such line, from a Galaxy S25 at headroom 0.62, is in the research notes and was not re-checked. So with the runner in front, Samsung appears to hold the CPU near 2.0 GHz of 3.53 and 4.47 whatever the temperature; heat lowers it further. No such ceiling showed on the GPU: the morning log of 1 December read the full 1,200 MHz as play began. *Corrected 5 Dec 2026 (run E of 4 Dec; staged GRD5, GRL3; `chain verify` V1):* not whatever the temperature: with the cooler, the pair sat at the top, 3,532 / 4,473 MHz, at thermal status 0–2 while the game missed its 20 cap, and lower, down to 1,996 / 1,958, in Link's house at status 0 near its 30 cap. The caps follow the app's load as well as heat [inferred; who sets them is open].
- **It acts early.** Two third-party notes from a Galaxy S25 Ultra give its skin thresholds as light 40, moderate 42, severe 45 and critical 47 °C. If the Fold 7 matches, the session ran from about 48.9 °C down to about 46.5 °C. One S25 owner reports a sideloaded runner held at 222 MHz GPU and 0.96 to 1.40 GHz CPU at status 2, about 42 °C; S25 Ultra owners say throttling starts as the temperature passes about 40 °C.
- **Status 4 is Android's last step before its shutdown warnings.** Android defines critical as the platform having "done everything to reduce power". On this phone the caps still moved inside status 4 (CPU 960 to 1,996 MHz, GPU 160 to 222 MHz), so the status alone does not give the clocks.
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

The same behaviour was measured on a Galaxy Tab S8 Ultra with One UI 8 (an older chip, at thermal status 0): a sideloaded heavy app's ceilings stayed near 60 %, and none of the tricks in the table above moved them. Marking the app as a game in Game Booster+ was not tried there. One Galaxy S25 report points the other way for load: after its owner cut the game's load (720p, HDR off) and pinned a clock, the in-session GPU ceiling rose from 222 to 443–734 MHz; the three changes were not separated. The first cool-start log on the Fold 7 shows its own ceiling: read the CPU pair at thermal status 0.

## 3. Thermal Guardian

Thermal Guardian is a module of Good Guardians in the Galaxy Store. A US Fold 7 owner reports installing it on One UI 8.

- **What its slider does.** Samsung describes it as moving the threshold at which performance is throttled by up to two degrees either way. That raising it delays screen dimming and lets the phone run warmer comes from users' reports. Its effect on CPU and GPU clocks in a game has not been measured by anyone, and its threshold is not Android's skin threshold: a Galaxy S24 Ultra shows 48 °C as its default. What the slider does to thermal status and headroom has to be read on the Fold 7.
- **Why it cannot rescue a hot start.** The most it can raise is 2 °C. On 1 December the phone was about 4 °C past Android's severe line in its first five-second summary (headroom 1.13; this assumes Samsung keeps Android's scale of 3 °C per 0.1 of headroom). *Corrected 3 Dec 2026 (chain L5.19, which replaces L5.7; D5.15, D5.46, C5.11):* the two numbers sit on different lines, so the one cannot be set against the other. The slider moves Samsung's own throttling threshold, not Android's skin line; the 4 °C is how far the 23:30 session was past Android's severe line, worked out from its headroom [inferred]. Nobody has measured what the slider does to the clocks. The advice stands on other grounds: no setting is known to lift Samsung's limits without root, so make less heat, shed more and start cool.
- **Use it as a gauge of what warmed the phone before a session.** Its 24-hour graph shows the phone's temperature against the threshold and which apps were running. It does not replace the start check in [02-start-cool-checklist.md](02-start-cool-checklist.md): its line is not Android's thermal status, and a phone below it can still be throttled.
- **Leave the slider at 0** until cool-start runs exist. Raising it on a phone that reaches thermal status 4 is the one unsafe thing in this file. Lowering it by 1 or 2 is a possible later test: the phone throttles earlier and stays cooler.
- Its "Additional settings" are extra limits you can opt into while the phone is heating: limit CPU boosting, lower maximum brightness, lower motion smoothness (reported on S25-family phones; a 5G toggle is reported once, on a Galaxy A34; the labels on the Fold 7 are not verified). They are off by default on the US Fold 7 by the same owner's report. The same savings can be set by hand from the start (section 5).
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
| Brightness near the middle; Adaptive brightness and Extra brightness off | Settings › Display | About 0.9 W (cover screen) to 1.5 W (main screen) between 200 nits and the manual maximum | Scaled from other Samsung panels; not measured here |
| Motion smoothness Standard | Settings › Display › Motion smoothness; check both screens (a separate setting per screen is reported for the Fold 8 Ultra) | Caps the panel at 60 Hz. Small saving | Documented; saving not measured here |
| Restart, or Device care › Memory › Clean now | Settings › Device care | Frees memory other apps hold, so the game is not compressed into swap | Samsung's documented housekeeping; the log shows the need |
| Auto download over Wi-Fi off while testing | Settings › Software update | No system update arriving mid-test; phones run warm for days after a major update | One news site says a day or two; Samsung community advice says two weeks |
| Airplane mode with Wi-Fi off, if the game needs no network | Quick panel | Removes radio heat | General; not measured here |

## 6. Settings to test, one at a time, after a cool-start baseline

| Setting | Path | What it may do | Risk |
|---|---|---|---|
| Light performance profile (app not a game) | Settings › Device care › Performance profile › Light | "Slightly reduces its maximum processing speed to limit heat generation". On a Galaxy S23 Ultra it cut the prime core from 3.36 to 2.84 GHz and its power from 4.9 to 3.0 W; nothing is published for this chip | Lower frame rate outdoors, where the GPU is already the limit |
| Game Booster+ AP clock limitation (app a game). **One UI 8.5 only: most likely missing on this phone** | Good Lock › Game Booster+ › CPU and GPU settings | Separate CPU and GPU sliders from Min to Max: a per-game clock ceiling. Game Booster+ 2.0.00.29 and later on One UI 8.5, on "eligible" devices | Whether the Fold 7 is eligible, what the sliders mean in MHz and whether they lower the clock the runner asks for are all unverified. Saving a change can restart the game |
| Game Booster per-game settings (app a game) | Gaming Hub › More options › Game Booster, or Settings › Advanced features › Game Booster settings | Game optimization level, FPS (20 to 60) and resolution per game. Use Standard (a One UI 8.5 beta calls it Balanced), not Performance. Which mode runs cooler on this chip is unmeasured | The runner already has its own cap and resolution; two caps can fight. After a One UI 8.5 update Game Booster's settings may not open until its data is cleared (Settings › Apps › Game Booster › Storage) |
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

Treat the update as its own experiment, not as a heat fix.

- **It cannot be undone.** Current One UI 9 builds carry bootloader revision 14 (the last One UI 8.0 build has 9), and a phone on a higher revision rejects any build with a lower one. *Corrected 3 Dec 2026 (chain D10.1, D10.4, D10.5, L10.2; [firmware 01](../13-fold7-firmware-and-android/01-firmware.md), section 1.7):* this phone is on revision 5 (firmware F966U1UES5AYJ3, read by `f7 doctor` on 2 Dec) [F7], and Samsung's build list for the SM-F966U1 has the revision rising almost every month, one step at a time, from 2 (August 2025) to 14 (17 November 2026). So any update is for good: the newest build would take the phone from 5 to 14, even the last Android 16 build to 12, and Odin and Smart Switch refuse any build below the phone's revision.
- **No source shows it helping heat.** No entry in Samsung's firmware notes for the US Fold 7 mentions heat.
- **It gives the runner no new GPU clock control.** The update replaces the April 2025 GPU driver, but the One UI 9 driver also lacks `VK_QCOM_queue_perf_hint`, so the runner keeps the same floor path as today.
- **It empties the runner's pipeline cache.** A new GPU driver means every pipeline is compiled again: redo the warm-up in [03-runner-cool-profile.md](03-runner-cool-profile.md), section 5, before measuring.
- **Android 17 adds a per-app memory limit.** On a 16 GB phone the standard limits include 5 GiB of swap for each process; this game had 4.3 GiB (4,421 MiB) of its own memory in compressed swap on 1 December. Whether One UI 9 enforces the limit is unknown.
- Android 17 has broken driver-loading tricks in another app this repository builds (report 08).

Measure before and after, never in the middle of a test series. Wait at least two days after updating (one news site's figure), preferably two weeks (a Samsung US community post), before judging heat: Fold 7 owners reported heavy drain weeks after One UI 8.5.
