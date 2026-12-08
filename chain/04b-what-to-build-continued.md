# Link 4, continued: what should we build?

The rest of [link 4](04-what-to-build.md), whose own file reached its budget on 8 December 2026. Its lines belong to link 4 and number on from that file's (`python3 kit/f7.py chain next 4`); the two files are one link, read in order. `f7 chain link 4` shows both.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D4.42 | Android developer verification for sideloaded apps: enforcement began on 30 Sep 2026 in Brazil, Indonesia, Singapore and Thailand, with nothing changing for US users yet and global expansion planned for 2027; adb installs remain exempt from the waiting period. The thin shell (C4.1) rests on sideloaded apps, and every F7 APK is signed with the owner's own key (D4.23) | [report] (Android Authority, as report 11 quotes it) | [report 11](../research/11-claude-fact-check-of-gemini-f7rk-unified.md), section 10 |
| D4.43 | Android's own rules: an update to an installed package must be signed with the same certificate, or a newer one in its v3 rotation lineage, or the install fails; so a key change in the same package never installs over the old app. An explicit broadcast (it names the receiving app) reaches another app whatever its signing key; only a signature-level permission on the receiver or the sender limits it to apps signed with one key. adb reads an app's external folder (`Android/data/<package>/files/`), not its internal `files/` unless the build is debuggable; on this phone the shell listed and pulled Banana Native F7's logs from its external folder (D18.52) | [doc] (Android's documentation, not stored here: APK signing and v3 rotation, broadcasts and permissions, app-specific storage); [F7] (D18.52) | [audit 01](../audit/2026-12-03/01-routes-ports-build.md), "(a) Claims that are wrong, loose or out of date" (items 2 and 3); D18.52 |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
| M4.1 | The thin launcher: patterns, engines, contract, licences | [design study README](../research/13-banana-native/design-patterns-and-engines/README.md), "Bottom line" | The design study's summary, its four next steps in order, its eight files and its status box |
| M4.2 | What one Android app cannot do to another | [design study 03](../research/13-banana-native/design-patterns-and-engines/03-launcher-and-android.md), "Android mechanics" | Package visibility, background starts, the limits on layers, drivers, power sessions and logs, what each engine must therefore patch, and the levers over adb or Shizuku |
| M4.3 | The launch contract, the manifest@3 sketch, day one and updates | [design study 04](../research/13-banana-native/design-patterns-and-engines/04-contract-profiles-day-one.md), "Contract f7.launch@1" | f7.launch@1 and f7.status@1 field by field, a manifest@3 example for each engine, the day-one strategy, and the certificate-pinned updater with key rotation |
| M4.4 | Licences of Banana Native F7 and of the shell | [design study 06](../research/13-banana-native/design-patterns-and-engines/06-licensing-and-legal.md), sections 1 to 3 | Why the app is GPL-3.0-or-later, what each published F7 APK must carry, the shell's MIT position and a compliance checklist; general information, not legal advice |

## Changed by later links

- Report 08 and 11 assumed Android 17; the phone runs Android 16, D5.1. So report 08's top item B0 and report 11's "take PR #2520" do not apply to the phone until it is updated (L5.8; corrections log, FPS 06).
- "GameNative's adaptive cap and Samsung SDK driver are ready to use": on a Fold 7 they start switched off and no gain is measured (FPS 04). The library declaration of D4.13 matters in the F7 APK, which builds the modern flavour (target SDK 36: `assembleModernRelease`, D16.31), not in the official legacy APK the owner runs (corrections log, FPS 02 and 04).
- "A heat step at headroom 0.85" (08 B4; 11 item 4): 0.80 until the phone's thresholds are read, L5.6, C5.3.
- Report 08's GTA V setup (section 4.1) capped at 40, called the game's VSync Half a 30 fps lock, used bypass charging and told the reader to stay off Enhanced. Now: cap 30 with the adaptive cap off (C7.3); VSync Half is half of whatever rate the game presents at (D7.8); play unplugged (C5.1); Enhanced is the route to try next (C8.4).
- Report 11's A/B items "ntsync off" and "keep GameNative's FEX caches local-only" (items 5 and 9 of D4.15): leave ntsync on (D7.7, L7.5); the app has no local-only cache mode (corrections log, FPS 04).
- Report 11's Ocarina items: its caps "60/30/20/15" (section 5) are replaced by D7.1 and D7.33: only 60, 30 and 20 are real. The 24 fps step was report 07's (section 3.5): report 11 itself ruled 40 and 24 out for the runner (claims D1d, D10c), and its 24 rung belongs to GameNative's ladder (item 4 of D4.15). "Keep GPU clock up" stays off (C5.2); the one speed profile became two profiles (C6.2); the memory-map owner it called unproven was measured and its fix is in the F7 build (C6.1; corrections log, FPS 06).
- The targets of D4.16: Ocarina's 20 outdoors needs moving air or a cooler for 30 minutes (C5.4, C7.1).
- Banana Native's address in reports 08 and 11 (`moceure`) moved on 30 Nov 2026 (corrections log, objects study).
- D4.12 called Banana Native's app GPL-3.0-or-later with an MIT core and said only GameNative needs our fork and our key: the app is GPL-3.0-or-later as a whole (design study 06), and Banana Native F7 is a second fork under the owner's key. D4.12 is replaced by D4.23, and L4.2, which rested on it, by L4.12.
- C4.4's 'where the phone shows a need' named no line of this link: the needs are shown in links 5, 6 and 8 (L4.14); GameNative F7's 0001–0003 follow report 11's list instead, and patch 0005 (3 Dec) answers the full Steam client's stand-in manifest (D8.36).
- C4.5: a fifth Ocarina session (build 4, 2 Dec) started warm, so there is still no cool-start measurement (D5.40).
- C4.2's list is now rejected rows under Builds, each with what would reopen it; L4.5 and L4.6 now name the lines behind each clause (D4.9, D4.38; D4.9, C2.3, D4.21, D4.30).
- D4.19 gave Banana Native F7's 0005 as a cap that steps down on heat, after report 13's example, and L4.10 followed it: by its header 0005 makes the GPU clock floor follow the frame; the heat steps are its 0015 and GameNative F7's 0001.
- L4.15's telemetry is no build of its own: its parts are B18.5, B7.1 and O9.6's second frame source (link 7's checker).
- The Builds table now also rejects the Android build of Reborn's fork that report 08 dropped and report 11's four other section 7 items (B4.18–B4.22).
- Round 4c: Banana Native documents the launch D4.24 had not found (D18.50): L4.13, C4.8, B4.1 and B4.4 follow. Recommended's Performance preset and Full vegetation off apply on any phone, not by driver as B4.3 said (D18.12). L4.13 and bullet 6 add D7.33 (D7.1 is partly replaced); B4.11's crash depends on the Android base (D7.29).
