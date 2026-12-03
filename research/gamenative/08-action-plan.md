# 08. What to do on the Fold 7, in order

> *Corrected 3 Dec 2026:* 6 statements below were overturned by later work; each is marked where it stands.

Each step names the menu as GameNative shows it. Nothing here changes a decision in [STATE.md](../STATE.md); where a step touches GTA V, STATE.md and [kit/wine/ENHANCED.md](../../kit/wine/ENHANCED.md) come first. Labels as in the [README](README.md#how-sure-is-this).

## The answer first

1. **Now, 2 minutes, official app:** switch off the uploads you do not want (step 1).
2. **After every GameNative session:** export the run file and send it with the session's notes (step 2). It records the start temperature state, charging, refresh rate and frame rate per 5 minutes, without adb.
3. **This week:** build our F7 app on 1.4.2 (one workflow run) and try 1.4.2 there, side by side (step 3).
4. **Move the official app to 1.4.2 only between GTA V tests**, by installing over 1.4.1, never by uninstalling (step 4).
5. **Then one experiment per cool start**, in the order of step 5.

## Step 1. Privacy switches (official app, now)

| Where | Set to |
|---|---|
| Settings › Emulation › **Upload FEX code data** | Off |
| Settings › Emulation › **Use FEX code caches (experimental)** | Off (it follows the line above) |
| Settings › Info › **Usage analytics** | Off |
| Settings › Performance › **Upload shader caches** | Your choice: on gives shared caches for first launches ([06](06-privacy-and-uploads.md), section 3) |

Session reports with the phone's model, firmware build and heat figures are sent whatever you choose ([06](06-privacy-and-uploads.md), section 1).

## Step 2. Keep each session's run file

1. Play as usual (cool start, as in report 12's [start-cool checklist](../12-fold7-heat-fix/02-start-cool-checklist.md)).
2. Close the game. On the game's page, open its menu › **Export last run metrics** › share the JSON file to yourself or to a Claude session.
3. A session reading it should check, in this order: the thermal status when the run began (from the thermal transitions), whether it was charging, `display_refresh_hz`, `fps_by_5min`, `frame_p99_ms`, `time_to_throttle_s`, and battery temperature at start and end **[doc]** (`SessionReport.kt` field names).
4. Before anything from it goes into this repository, delete `build_fingerprint` and anything personal (CLAUDE.md ground rules).

This gives GameNative runs the same cool-start check that report 12 built for Banana Native, and it reads "the refresh rate with each app in front", one of STATE.md's "not read yet" items, for GameNative **[inferred]**.

## Step 3. Try 1.4.2 as the F7 build

1. GitHub → ClockworkBlack/Compiler → **Actions** → **GameNative F7 build** → **Run workflow**.
2. `upstream_ref`: `645da3f105a03fd8d48e17361d81b15650fd46c1` (the 1.4.2 prerelease). Leave `side_by_side` on. *Corrected 3 Dec 2026:* the prerelease tag moved on 3 Dec; use `f674209e7dc2130f4f1495d51a1d7cb7da7550b1`, the commit the official prerelease APK was built from. If the tag moves again, take the commit it shows then (GitHub › GameNative › Releases › v1.4.2-prerelease), written out in full: the workflow's `git fetch --depth 1` cannot fetch a short hash.
3. Install the APK as before ([kit/gamenative/README.md](../../kit/gamenative/README.md), "Build" and "Before installing"). It appears as **GameNative F7** next to the official app.

The four patches apply to that commit without conflicts (2 Dec, `git am`) **[doc]**; the build itself has not been run, so a compile failure is possible **[inferred]**. *Corrected 3 Dec 2026 ([01](01-builds-and-versions.md), section 4):* there are five patches now; the fifth, 0005 (the full Steam client gets Steam's current redistributables manifest), applies to that commit too (3 Dec, plain `git am`; not built). *Added 3 Dec 2026 (chain D16.35):* all five also apply at `f674209`, the commit step 2 now names (plain `git am`, in order; not built). The F7 app has its own storage: a game played there is downloaded or imported there.

What to look at first in it: that Steam signs in; **Settings › Interface › Downloads & Storage › Write to external storage** is offered when a USB-C drive is plugged in; a small game starts with **Audio Driver** GNAudio; `adb logcat -s SamsungPerformanceDriver PowerManager` shows "Samsung Performance SDK initialized successfully" when the app starts (GameNative picks its power driver at start-up).

## Step 4. Moving the official app to 1.4.2

When the current GTA V step is done (the Enhanced first start in [kit/wine/ENHANCED.md](../../kit/wine/ENHANCED.md)), or when 1.4.2 is released:
- Download the APK from GameNative's GitHub releases and install it **over** 1.4.1. Do not uninstall first: that deletes containers and games **[doc]**. *Corrected 3 Dec 2026 (chain D16.46, D16.48):* the release has two APKs. Take **gamenative-v1.4.2-prerelease.apk**, not the `-legacy-xr` one (that is for Quest headsets), and check its SHA-256 before installing: on 3 Dec it was `3ad48ad9831e4e49c1de856ed9d9e463856d030825f3f26b442e93c7fd7ed12b`; another hash means the tag moved again. The move cannot be undone: 1.4.1 cannot open 1.4.2's version-31 database, so put back over it, it would most likely fail to start, and clearing its data deletes the containers **[inferred from the code]**.
- Existing containers keep their Wine (including F7 Wine 7014), FEX, DXVK and driver; new containers get FEX 2611-gn-13 **[doc]**.
- The next game launch downloads, once, the five wrapper archives that #2520 replaced (the FPS notes, claim 02) **[doc]**. *Added 3 Dec 2026 (chain D16.49):* in the build of 3 Dec the first Gamescope launch also fetches, once, a new Gamescope payload (20261202.1), which every Gamescope container then uses **[doc]**.
- Do not switch to the Play Store build: same package name, likely a different signature, so it means an uninstall **[inferred]**.

## Step 5. Experiments, one per cool start

Each one: the same game, the same place in it, 10 minutes or more, FPS limiter at the game's usual cap, then **Export last run metrics** (GameNative's own FAQ asks for 10-minute tests with the phone cooled between them) **[doc]**. Change one thing; keep the other run as the baseline.

| # | Change | Where | Why it might help on a Fold 7 | Stop if |
|---|---|---|---|---|
| 1 | **Screen Size** 1280x960 or Custom 1092x984 on the inner screen, against 1280x720 | Edit container › General | Fills the near-square screen; 1092x984 costs about 1.17 times the pixels of 1280x720 **[inferred]** | The game ignores the size or the frame rate drops more than the extra pixels explain |
| 2 | **Audio Driver** GNAudio against PulseAudio (1.4.2) | Edit container › General | Lower CPU use for sound (#2476) **[doc]** | Crackle, missing sound, or no CPU or frame-rate change |
| 3 | **Graphics Driver Version** Turnip Gen8 V38 against V30 | Edit container › Graphics | Newer A8xx Turnip (Mesa 27.0.0) **[doc]**. *Corrected 3 Dec 2026 (chain C12.3, C12.4, O12.1, O12.2, O17.6, L15.14):* for GTA V, probe each driver before its first game run ([kit/wine/ENHANCED.md](../../kit/wine/ENHANCED.md), step 2, item 5); one that fails a must line is out, and a pass makes a driver eligible, not better. The first game A/B is V30 against a Banners-AIO Turnip of 24 Nov 2026 or later, with `nolrz` set the same on both; V38's own A/B comes after it | Glitches, crashes, or a lower `fps_by_5min` |
| 4 | **Graphics Driver Version** System (512.800.39), then qcom-800.64 | Edit container › Graphics | Qualcomm's own driver, the phone's build and a newer one **[doc]**. *Corrected 3 Dec 2026 (chain C12.3, O17.6, D17.35, S17.3, C15.2):* for GTA V, System is only Legacy's DirectX 11 fallback after a Turnip fault, not an experiment, and no option for Enhanced, where VKD3D-Proton would most likely stop at 11_1 (untested); qcom-800.64 comes only after V38's A/B | Same |
| 5 | **Wine Version** proton-11.0-3-arm64ec-1 against 11.0-2 (13) | Edit container › General (a new container is safer) | Valve's newer base (24 Nov) **[doc]** | The game no longer starts |
| 6 | **In-Game Power Control** on, GPU and CPU max level 3 of 4 | Quick Menu › Power Control | Less heat for the same capped frame rate, if Samsung's SDK obeys **[inferred]** | The SDK does not start, or `time_to_throttle_s` does not improve |

Not on this list, on purpose:
- **DXVK 3.x as a default**: it needs Vulkan 1.4 and GameNative passes 1.3 ([03](03-components-for-the-adreno-830.md), section 4). One A/B run on a game that already works is fine. *Corrected 3 Dec 2026 ([03](03-components-for-the-adreno-830.md), section 4):* the reason is wrong: DXVK's code asks for Vulkan 1.3, so GameNative's 1.3 does not block it. It stays off this list because 2.4.1-gplasync is the baseline until a first GTA V run exists; after that, newer versions go one at a time in the order given there.
- **Enable anti-cheat** on a Steam account you care about ([05](05-anti-cheat-mode.md)). *Corrected 3 Dec 2026 ([05](05-anti-cheat-mode.md), section 2; GameNative #2561):* the APK built from `f674209` shows the switch as **Enable Anti-Cheat** (Edit container › General).
- **Frame generation** (LSFG-VK) and **Automatic FPS reduction** while proving a frame-rate floor (STATE.md decisions).
- **Optimize**: it changes things in an order you do not control and judges sessions without checking for a cool start ([04](04-features-and-settings.md), section 2) **[inferred]**. If you try it, use it on a game that is not under test here.
- **A One UI 9 / Android 17 update** (STATE.md).

## Step 6. Big games and storage

GTA V Enhanced is about 105 GB ([kit/wine/ENHANCED.md](../../kit/wine/ENHANCED.md)). Internal storage is the place for it. A USB-C drive works for GameNative installs on Samsung phones only from 1.4.2, and how a game runs from one on a Fold 7 is untested ([04](04-features-and-settings.md), section 6) **[lead]**.
