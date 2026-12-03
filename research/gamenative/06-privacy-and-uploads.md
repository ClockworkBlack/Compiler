# 06. What GameNative sends, and the switches that stop it

Read in GameNative's source at `645da3f` (2 Dec 2026), its README, FAQ and in-app texts. Labels as in the [README](README.md#how-sure-is-this).

## The answer first

| What | Default | Switch | Can it be stopped? |
|---|---|---|---|
| Session reports: game, store, play time, average fps, the container's settings, frame-time and heat figures, phone model and firmware build, crash fingerprint | Always | — | **No** ("core game performance data is still collected as a legitimate interest", the app's own words) |
| Other analytics: feature use, sign-ins, recommendations, app foreground/background, cloud sync | On | Settings › Info › **Usage analytics** | Yes |
| **FEX code data**: which code blocks of a game's programs ran, the code FEX made for them, the game's code pages, the list of its program files, file hashes | **On** | Settings › Emulation › **Upload FEX code data** | Yes, and that also switches off FEX code caches |
| Shader caches recorded while you play | On | Settings › Performance › **Upload shader caches** | Yes, and that also stops downloading shared caches |
| Logs for AI help; Optimize's session data | Only when used | Don't use them, or **Share instead** | Yes |
| Sponsored loading screens, game recommendations on loading screens | On | Settings › Interface | Yes |

GameNative's FAQ says: "Your data stays private. We don't sell it or publish it." **[doc]** Its README says no names, e-mails, IP addresses or device identifiers are collected **[doc]**, and the device fields read in source have no serial number or Android ID **[doc]**.

## 1. Sent with every game session, always

Each game exit sends a `game_exited` event to GameNative's analytics (PostHog) with (`XServerScreen.kt`, `SessionReport.kt`) **[doc]**:
- game name and store, play time, average frame rate, the render size;
- the container's whole configuration (Wine, FEX, driver, DXVK and VKD3D versions, environment variables);
- the phone: manufacturer, model, codename, board, chip, RAM, storage size, screen size and refresh rate, Android version, **firmware build fingerprint**, security patch level, kernel version, GPU name and driver version;
- the session: frame times (median and 99th percentile), frame rate per 5 minutes, battery level and temperature at start and end, whether it was charging, thermal status, headroom, peak, the time until throttling and each change of thermal status;
- a crash fingerprint taken from the end of the game's output when it crashed.

Settings › Info › **Usage analytics** stops only the optional events listed in the README; the in-app text says core game performance data is still collected **[doc]**.

## 2. Upload FEX code data (on by default)

The switch's own description **[doc]**: it sends which code blocks of a game's programs ran and the code FEX made for them, which code pages the game changed while it ran, how each code region was entered and which parts of it ran; "Usually less than 5 MB per game."

Since then the uploads grew (all in the 1.4.2 prerelease) **[doc]**:
- the **code pages a session ran**, once per page (#2537), and the **list of the game's program files**, once per game build (#2540);
- with FEX gn-12 and gn-13: run counts per block, instruction families, unaligned accesses and a code summary;
- in each upload: SHA-256 hashes of every library a map names, the store build, the DirectX wrapper and the graphics driver (#2552);
- the server's reply can set FEX capture options for the next launches and ask for one session without code caches (#2552).

The same switch gates three things in the code: code maps, code pages and FEX code caches (`FexCodeMaps.kt`, `FexCodePages.kt`, `FexCodeCaches.kt`) **[doc]**. So with it off, **Use FEX code caches (experimental)** stays off too (`PrefManager`: the cache setting is on only when the upload is on) **[doc]**. Custom games (not from a store) never upload code maps or shader sessions (#2448) **[doc]**.

What turning it off costs on a Fold 7: FEX code caches, which are off by default anyway and were about 8 fps slower on another phone (GameNative 1.3.0; main [README](../../README.md#corrections-log)) **[other]**. Nothing else in a game changes **[doc]**.

Our F7 build's patch 0003 makes this switch start off; it can still be turned on ([kit/gamenative/README.md](../../kit/gamenative/README.md)).

## 3. Upload shader caches (on by default)

Shaders recorded with Fossilize while you play are uploaded after the session; before a launch GameNative downloads and replays the shared pool for that game and that DXVK/VKD3D version ("Preparing shaders") (#2356, #2416, #2420, #2446) **[doc]**. The switch text: turning it off "also stops downloading the shared caches that reduce stutter" **[doc]**. This one has a real benefit for first launches, so it is worth keeping on unless you object to sharing **[inferred]**.

## 4. The two paid helpers

- **Get AI help** reads the game's logs and GameNative's settings, then can change settings, patch game files or build components (FAQ) **[doc]**. **Share instead** sends the same logs to your own AI **[doc]**. AI help "can change game files", so back up saves first (a 16 November guide) **[report]**.
- **Optimize** sends each judged session to GameNative's server and applies what the server answers, including a power setting (#2435, #2480) **[doc]**.

## 5. Settings for the Fold 7

The owner's call; the repository is public and has already had its history rewritten once to remove personal details ([STATE.md](../STATE.md), Housekeeping).

| Switch | Suggested | Why |
|---|---|---|
| Upload FEX code data | **Off** | No benefit on a Fold 7 while code caches stay off; it uploads pages of the game's own code |
| Use FEX code caches (experimental) | Off | Follows from the line above; slower on the one phone where it was measured |
| Upload shader caches | On (or off if you prefer not to share) | Shared caches cut first-launch stutter |
| Usage analytics | Off | Optional events only; the session reports go anyway |
| Sponsored loading screens, game recommendations | Your choice | No effect on games |

## 6. A useful side effect: the run file

Everything in section 1 is also kept on the phone, one file per run, and **Export last run metrics** (the game's menu) writes the newest one as readable JSON (`SessionReport.exportLastRun`) **[doc]**. It holds the per-5-minute frame rate, frame-time percentiles, battery temperature at start and end, charging state, thermal status at each change and time to throttle, the panel's refresh rate and the container's settings. That answers several items this repository lists as "not read yet" (the refresh rate with GameNative in front, a cool start, charging) without adb **[inferred]**. Before committing one here, remove the firmware build fingerprint and anything else personal (CLAUDE.md, ground rules).
