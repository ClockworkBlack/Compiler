# research/gamenative, link 16: features, caches, help, branches and the track's short answer

> **Slice:** `research-gamenative-link16` · **Prefix:** `YM` · **Sections:** 13 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 8 data lines

> **Folded into the chain on 6 Dec 2026:** YMD1 is chain D25.76, YMD2 D25.77, YMD3 D25.78, YMD4 D25.79, YMD5 D25.80, YMD6 D25.81, YMD7 D25.82, YMD8 D25.83, YML1 L25.10, YMO1 O25.1; the sections that staged nothing new (02 section 6, 05 section 3, the README's "How sure is this") are cited from M25.4.

Most of these sections are already in links 16 and 17, with the 3 Dec corrections (the moved tag, #2555, DXVK's 1.3 gate). New are the app's features the chain has not written down: the shared shader cache that a first launch downloads per game and per DXVK/VKD3D version, the FEX code cache that was about 8 fps slower on another phone, external-display play, the paid helpers, four unmerged branches and the roadmap. Nothing here contradicts the chain.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 6. What was seen on the owner's phone | [gamenative/02](../../research/gamenative/02-what-gamenative-sets-on-a-fold-7.md), section 6 | nothing new: the probe's variables, its unnamed driver, the limiter at 60 and DXVK's 1.3 gate are held | D17.10, D16.21, D16.27, D7.32, D11.26, D14.1 |
| The answer first | [gamenative/04](../../research/gamenative/04-features-and-settings.md), "The answer first" | YMD4 (paid features) | C17.7, D17.34, L7.23, D17.26 |
| 3. Caches that cut stutter | [gamenative/04](../../research/gamenative/04-features-and-settings.md), section 3 | YMD1, YMD2, YML1, YMO1 | L16.7, D17.28, D13.53, S17.29 |
| 7. Controls and other screens | [gamenative/04](../../research/gamenative/04-features-and-settings.md), section 7 | YMD3 | — |
| 10. Getting help | [gamenative/04](../../research/gamenative/04-features-and-settings.md), section 10 | YMD4 | D17.29 (Auto-apply known config) |
| 3. What is about to change | [gamenative/05](../../research/gamenative/05-anti-cheat-mode.md), section 3 | nothing new: #2555 merged on 3 Dec and in `f674209`'s APKs | D13.49, D13.50, D16.46, D16.49, O16.2, L13.23 |
| 3. Upload shader caches (on by default) | [gamenative/06](../../research/gamenative/06-privacy-and-uploads.md), section 3 | YMD1 | L16.7, C16.5 |
| 4. The two paid helpers | [gamenative/06](../../research/gamenative/06-privacy-and-uploads.md), section 4 | YMD4 | C17.7, D17.34 |
| The answer first | [gamenative/07](../../research/gamenative/07-bleeding-edge-and-upstream.md), "The answer first" | YMD5, YMD7 | D13.49, D14.40, D14.1, YJD2 and YJD3 (staged) |
| 1. GameNative branches in flight | [gamenative/07](../../research/gamenative/07-bleeding-edge-and-upstream.md), section 1 | YMD5 | D13.49 (the merged branch) |
| 2. GameNative's roadmap | [gamenative/07](../../research/gamenative/07-bleeding-edge-and-upstream.md), section 2 | YMD6 | — |
| The short answer | [gamenative/README](../../research/gamenative/README.md), "The short answer" | YMD8 | D16.2, D16.46, D16.49, D1.28, D16.35, D16.12, D17.1, D17.16, D14.1, D16.28, D13.49, D17.28, D10.46, M11.14 |
| How sure is this | [gamenative/README](../../research/gamenative/README.md), "How sure is this" | nothing new: the label set is the project's; the method (source read at `645da3f`, then `f674209`) is held | D16.49, D16.35 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| YMD1 | Shared shader cache: pipelines recorded with Fossilize while playing are uploaded after the session; before a launch ("Preparing shaders") GameNative downloads and replays the shared pool for that game and that DXVK/VKD3D version (#2356, #2416, #2420, #2446). On by default (Settings › Performance › Upload shader caches); the switch text says turning it off "also stops downloading the shared caches that reduce stutter". | [doc] | report | [gamenative/04](../../research/gamenative/04-features-and-settings.md), section 3; [gamenative/06](../../research/gamenative/06-privacy-and-uploads.md), section 3 | link 16; first-launch stutter depends on it |
| YMD2 | FEX code caches ("Building code cache…", #2358) are off by default (Settings › Emulation › Use FEX code caches (experimental)) and cannot be on unless Upload FEX code data is on. On one other phone GameNative's code cache was about 8 fps slower, on GameNative 1.3.0. | [doc]; [other] (the 8 fps, phone as in the corrections log) | repo | [gamenative/04](../../research/gamenative/04-features-and-settings.md), section 3; [README](../../README.md), corrections log row "Keep GameNative's FEX code caches local-only" | link 16 and link 13; with D13.53 (capture runs whenever the upload is on) |
| YMD3 | Controls: Bluetooth or USB controllers, several at once; per-game Steam Input; gyro aiming; an on-screen control editor and profile library; Hide on-screen controls with controller. External Display Input (Do not use external display, Use as touchpad surface, Use as full keyboard, Hybrid) and Show Game on External Display, which puts the game on the monitor and makes the phone the touch surface; GameNative also handles Samsung's DeX touchpad app. Not tried on a Fold 7 driving a monitor over USB-C. | [doc]; [lead] (the Fold 7 use) | report | [gamenative/04](../../research/gamenative/04-features-and-settings.md), section 7 | link 16 |
| YMD4 | Getting help: Get AI help (the game's menu) reads the game's logs and GameNative's settings and can change settings, patch game files or build components; the first analysis is free, more needs a plan; Share instead sends the same logs to an AI of the owner's choice. A 16 Nov guide says back up saves first because it "can change game files". Optimize sends each judged session to GameNative's server and applies what it answers, a power setting included (#2435, #2480). GameNative's FAQ says the paid features make the same changes one can make by hand. Support is on Discord; GitHub issues are closed automatically. | [doc]; [report] (the guide) | report | [gamenative/04](../../research/gamenative/04-features-and-settings.md), "The answer first" and section 10; [gamenative/06](../../research/gamenative/06-privacy-and-uploads.md), section 4 | link 16; why C17.7 keeps them out of baselines |
| YMD5 | Unmerged GameNative branches read on 2 Dec 2026: `dotnet-framework-install-step` (2 Dec; after #2551's .NET Framework step, sets WPF games to software rendering), `xbox-store` (26 Nov; Xbox and Microsoft sign-in, owned games, a Game Pass catalogue, package installs, a launch runtime), `power-control-gpu-floor` (19 Nov; keeps Power Control's GPU floor at or above the device's own). `proton-12-default` is not Proton 12: it set Proton 11.0-2 rebuild 12 and FEX 2611-gn-7 as defaults (17 Nov), already merged. | [doc] | repo | [gamenative/07](../../research/gamenative/07-bleeding-edge-and-upstream.md), section 1; [gamenative/sources](../../research/gamenative/sources.md), branch list | link 16; the GPU floor may not apply on Samsung, where Power Control goes through Samsung's SDK levels [inferred] |
| YMD6 | GameNative's `ROADMAP.md` (paraphrased by the track): now, Android 35 and Google Play, launchers (Rockstar, EA), online multiplayer, cloud saves, Epic/GOG/Amazon, Steam Input, touch controls, fast external storage, device support; later, "performance and heat in long sessions", contributions to Proton, Wine, FEX, Box64, DXVK and VKD3D, hardware partnerships, "a full replacement for Steam Deck-like devices". Nothing on it names foldables or Samsung. | [doc] | report | [gamenative/07](../../research/gamenative/07-bleeding-edge-and-upstream.md), section 2 | link 16; heat in long sessions is a "later" item, so the F7 heat patch (0001) stays ours |
| YMD7 | Qualcomm is reported to be making its own drivers for PC games on Android, shown on a next-generation chip; nothing says the Adreno 830 will get them. | [report] | report | [gamenative/07](../../research/gamenative/07-bleeding-edge-and-upstream.md), "The answer first" | link 11 (M11.14 points to the detail) |
| YMD8 | GameNative's statistics for the Galaxy Z Fold7 (all models, 180 days to 1 Dec 2026): 1,250 games with enough data, 1,051 Great or Works (84%), 148 Unreliable, 51 Broken; Cyberpunk 2077 Great at a median 32 fps (74% playable); The Witcher 3 Remastered, Monster Hunter: World and Hogwarts Legacy Unreliable beside GTA V Legacy. | [F7-other] (crowd telemetry from every Fold 7 model; not the owner's phone; settings unknown) | repo | [gamenative/README](../../research/gamenative/README.md), "The short answer", point 6; [gamenative/04](../../research/gamenative/04-features-and-settings.md), section 9 | link 16; adds the game-count half to D16.28 |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| YML1 | The Upload shader caches switch changes first-launch stutter as well as privacy: off, GameNative also stops downloading the shared pool (YMD1). So a first-launch or stutter comparison must record it with the driver, wrapper and DXVK/VKD3D versions, and the switch should sit with the settings C17.5 says were never written down. | YMD1, L16.7, C17.5 | link 16 and link 7 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| YMO1 | Whether GTA V Legacy's first launch in the official app shows "Preparing shaders" (a shared pool exists for its game, driver V30 and DXVK 2.4.1-gplasync) | Watch the launch screen once, Upload shader caches on, in a fresh container; note it in the run's notes | The phone | Whether the first-launch stutter of a new container is a fair baseline, or the pool hides it |

## Corrections found

None.
