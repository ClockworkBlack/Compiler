# Grading key: GameNative and Steam: the app, its settings, activation (`gamenative`)

**For graders only.** An answerer must not read this file. The must-have points are the examiner's of 3 December 2026; where the grader found the examiner wrong or out of date, the note is in the last section and wins over the point it names. Check every point again at its sources before you grade: newer evidence wins (CLAUDE.md).

Questions: [questions.md](../questions.md), section 8. What the examiner read: research/gamenative/README.md, kit/gamenative/README.md, kit/gamenative/FULL-STEAM.md.

**Score on 3 December 2026:** 1 correct, 3 partly of 4.

## Q1 (mechanism)

With Steam Type Normal, Valve's full Steam client starts inside GTA V Legacy's container on the Fold 7 and stays up, yet PlayGTAV.exe never runs, even after about half an hour. Explain why, down to GameNative's code path and Steam's own behaviour, with the numbers from the phone's logs, and say why GameNative's default Headless set-up never runs into this.

**Must have:**

1. GameNative writes a stand-in Steamworks Common Redistributables (228980) manifest with build 1 and no depots before every launch. The headless host ignores it, but Valve's full client compares it with Steam's current build, marks it Update Required and queues GTA V behind it.
2. GTA V needs two shared redistributable depots (VC++ 2012 and DirectX June 2010, 114 MB). Every attempt fails with 'Failed to get CDN auth token from Steam' (logged for 228984), and gameprocess_log has no entry, so PlayGTAV.exe never starts [F7].
3. Waiting fails (3 Dec, about 29 min): the download is refused every 20 s, the 228980 update is cancelled after about 19 min and GTA V is removed from the schedule (Suspended). There is no fallback to a cache server, unlike the controller-layout download, which got its file after about 2 min [F7].
4. The client is a December 2022 build that GameNative pins and keeps from updating (steam.cfg BootStrapperInhibitAll=Enable), and Steam denied it an ownership ticket for AppID 7. On 7013 it stays up and nothing crashes, so the older '2 s exit' does not hold.
5. Skipping the download is safe because GameNative installs the same runtimes itself and marks Steam's install steps as run. That is the basis of route C (let the client update itself) and of patch 0005 (a live 228980 manifest, for Normal only); both are untested on the phone.

**Sources:**

- kit/gamenative/FULL-STEAM.md, 'What the logging run showed (Fold 7, 2 December)', points 1-4
- kit/gamenative/FULL-STEAM.md, 'A. No build: wait longer (tried 3 December: stuck)'
- kit/gamenative/FULL-STEAM.md, 'C. No build: let Valve's client update itself' (the December 2022 client, -overridepackageurl, steam.cfg written only when missing)
- kit/gamenative/FULL-STEAM.md, 'B. The build: GameNative patch 0005' (the stand-in manifest; why skipping the download is safe; the fallback)
- kit/gamenative/patches/0005-Full-Steam-client-give-it-Steam-s-current-Steamworks.patch, createAppManifest doc comment ('the headless host does not read them') and fetchAppInfoLive (10 s timeout)
- kit/gamenative/upstream-report-gta5-activation.md, 'Related, same device' (correction of 3 Dec: only 228984 is logged)
- research/STALE-FIXED.md, row for research/fps/notes/prior-gtav.md (prior-gtav-104, the 2 s exit)
- research/STATE.md, 'Open items in order', item 7

**Graded 3 Dec:** partly; cause of the misses: reasoning error.

Missed:

- The 2 Dec runs on Wine 7013 overturn the older 1 Dec note that Steam was gone about 2 s into the update. The answer cites D8.28, which says this, but never states it.
- Route C (replace steam.cfg so the December 2022 client updates itself) is missing as the no-build fix beside patch 0005, and both fixes are untested. The answer gives the fix as 0005 alone. It mentions route C only in passing, as 'route C's premise is only a lead', in its unsure note.

The grader's fix went to link 8 (folded in on 3 Dec; each link's check note lists it).

## Q2 (cross-discipline)

In official GameNative on the Fold 7, the kit sets the FPS limiter to 30 and keeps Automatic FPS reduction off. The F7 build's patch 0001 rewrites that adaptive cap and makes it step down at thermal headroom 0.80 (it was 0.85 until 2 Dec). Explain: what the official adaptive cap does from a 30 cap and why that is wrong on this phone; what 0001's ladder and heat rules are; what 0.80 means in degrees on this phone and why the step is not at 0.85; why 0001's 120 Hz ladder may never apply with GameNative in front; and which reading would settle the thresholds.

**Must have:**

1. The official Automatic FPS reduction steps the cap to 3/4 and 1/2 of it (never under 20) and reacts only to frame rate, so from 30 it drops to 23, below the floor and not a divisor of 120. It and Power Control start off on a Fold 7, and the limiter starts at 60. So: limiter 30 from the first minute, adaptive cap off, and 40 only as an experiment.
2. Patch 0001's rungs are the whole divisors of the refresh rate down to 20 (at 120 Hz: 60/40/30/24/20). Its heat step comes when forecast headroom stays at or above 0.80 for 20 cycles; a second step waits 120 cycles; no upward probe starts for 300 cycles or while headroom is at or above 0.75. It acts only with the adaptive cap on and has only been unit-tested, never run on the phone.
3. Headroom is the skin sensor on a 30-degree scale (1.0 = severe, 0.1 = 3 °C). With this phone's SEVERE threshold of 45.0 °C [F7], 0.80 is about 39 °C and 0.85 about 40.5 °C [inferred].
4. 0.85 is too late: on a Galaxy S25 Ultra's table [report] the light and moderate lines sit at headroom 0.83 and 0.90 (40 and 42 °C), and on 1 Dec thermal status 2 already cost this phone a fifth to nearly two thirds of its GPU clock [F7].
5. The 120 Hz ladder may never apply: Android 15+ holds game-category apps (GameNative is one) at 60 Hz unless they ask for more, and the probe's 60 frames per second only suggests the rate. Read display_refresh_hz with Export last run metrics; at 60 Hz the ladder from 30 is only 30, 20.
6. Settle the thresholds with adb shell dumpsys thermalservice (the static and headroom threshold lines, rested and warm) before tuning 0.80 and the start check's marks (headroom 0.70, battery 35 °C).

**Sources:**

- research/fps/04-gta-v-in-gamenative.md, section 4 'The cap: 30 against 40' (the table, 'The adaptive ladder', 'Recommended start') and section 1 'Defaults for an Adreno 830 phone' (limiter on at 60)
- research/gamenative/02-what-gamenative-sets-on-a-fold-7.md, section 4 'Power and heat start switched off'
- research/gamenative/04-features-and-settings.md, section 2 'Frame rate, heat and power' (menu paths)
- kit/gamenative/README.md, patch table row 0001 and 'If you stay on official GameNative'
- kit/gamenative/patches/0001-Power-control-pace-adaptive-caps-on-refresh-divisors.patch, AdaptiveFpsCap constants, ladderFor and AdaptiveFpsCapLadderTest
- research/12-fold7-heat-fix/01-log-analysis.md, section 7 'Headroom in degrees'
- research/12-fold7-heat-fix/README.md, finding 3, the session table and the GameNative bullet (0.83 and 0.90; start from about 0.80)
- research/12-fold7-heat-fix/04-build-changes.md, 'Tuning to expect'
- research/12-fold7-heat-fix/08-proof-plan.md, section 2 table (dumpsys thermalservice; Galaxy S25 Ultra 40/42/45/47 °C)
- research/STATE.md, 'The phone' ('Read by f7 doctor on 2 Dec': SEVERE 45.0 °C, skin 37.8 °C) and 'Open items in order', item 1
- kit/wine/ENHANCED.md, 'Device result, 2 December 2026, 15:38' (180 frames in 3.0 s)
- research/fps/02-fold-7-heat-power-and-samsung-limits.md, 'Adding the app as a game' (the game category; Android's 60 Hz default) and 'The Samsung Performance SDK'
- research/gamenative/08-action-plan.md, step 2 (Export last run metrics: display_refresh_hz)
- README.md, corrections log row 'A frame cap that steps down at thermal headroom 0.85'

**Graded 3 Dec:** partly; cause of the misses: line exists but was not found.

Missed:

- In a new container the FPS limiter starts on, at 60, which is why 30 must be set from the first minute. In-Game Power Control also starts off, and a 40 cap with the ladder is only an experiment. The answer gives only 'Target FPS 30, Automatic FPS reduction off'.
- Why 0.85 is too late on this phone: on 1 Dec, thermal status 2 already cost it a fifth to nearly two thirds of its GPU clock (607-967 MHz in play and 443-660 MHz in menus, of 1,200) [F7]. The answer gives only the S25 Ultra's light line at 0.83.
- The threshold reading also decides the start check's marks (headroom 0.70, battery 35 °C), not only patch 0001's 0.80.

The grader's fix went to links 5, 7, 9, 16, 17 (folded in on 3 Dec; each link's check note lists it).

## Q3 (next build or test)

Goal: get GTA V Legacy installed and started once in Valve's full Steam client on the phone, because Rockstar Support's key steps assume the game is installed there. Waiting (route A) failed on 3 Dec. What is the next test, and what is the build after it if that test fails? Give the steps as the app shows them, what you expect at each step and why, what must be true before the build can be trusted, and which results would change the plan.

**Must have:**

1. Route C comes first, with no build: import a steam.cfg reading BootStrapperInhibitAll=Disable into C:\Program Files (x86)\Steam (Import Files, Replace existing files), because GameNative pins a December 2022 client and writes steam.cfg only when it is missing. Run it on Normal, with no STEAMHOST_LAUNCH_PARAMS, the Performance preset and F7 Wine 7013 with its WINEDLLOVERRIDES. Expect a self-update of a few hundred MB and a restart (press Play again), then read bootstrap_log and content_log.
2. Honest expectation: it is unknown whether a current client gets the CDN token or runs under F7 Wine. Even success most likely ends at Rockstar's activation code screen, because the account has no key, and with -silent the client's Manage › CD Key and Verify steps may not be reachable on the phone, so a computer with Valve's client may still be needed.
3. Route B (patch 0005) only if C fails: it writes the live 228980 build id and depot manifests plus SharedDepots, for Normal only, and falls back to the stand-in after 10 s without live data. Whether Valve's client accepts it is untested.
4. Preconditions for B: the APK carries only a debug key, so it must be signed with the owner's key; it is a separate app with its own storage, so Legacy must be downloaded again inside it; the workflow says side-by-side builds are not for playing (/data/data/app.gamenative paths), so get a small game running first; and check for 'Found no drivers' at its first game start.
5. What changes the plan: 228984 authenticates under C, so no B; 'Found no drivers' or a failed small game, so keep GTA V in the official app; 228980 still Update Required under 0005, so stop B; the code screen with no key after Verify, so Steam Support; a key, so Redeem Code in Rockstar's launcher.

**Sources:**

- kit/gamenative/FULL-STEAM.md, 'C. No build: let Valve's client update itself', steps 1-5
- kit/gamenative/FULL-STEAM.md, 'B. The build: GameNative patch 0005' and 'The catch: storage'
- kit/gamenative/FULL-STEAM.md, 'The one-time start (C or B)' and 'Be clear about the odds first' (AppID 7 ownership ticket)
- kit/gamenative/README.md, 'Build', 'Before installing', 'How they were checked', 'Before asking Steam Support' and 'Why this is a setting and not an F7 build'
- .github/workflows/gamenative-f7.yml, the side_by_side input ('not for playing') and the comment on the applicationIdSuffix step (/data/data/app.gamenative paths)
- research/STATE.md, 'Fixes, and whether they work' › 'GameNative F7 patches' (risks for route B; 'Found no drivers'), and 'Open items in order', item 7
- research/adreno-830/README.md, section 1 'The five things that matter most', item 4, and section 3.4 'How GameNative picks and loads a driver' (fallback only logged)
- kit/gamenative/patches/0005-Full-Steam-client-give-it-Steam-s-current-Steamworks.patch, the Timber log lines and the 10 s fallback
- research/gamenative/01-builds-and-versions.md, section 4 (the debug key; a session adds the owner's key)
- kit/tools/steam-cdkey/README.md, opening paragraph (Fail for 271590 and 3240220) and 'What it sends'

**Graded 3 Dec:** correct; cause of the misses: none.

## Q4 (trap)

Players with the same Steam purchase report that GTA V Legacy's 'Activation Required' goes away after the game is started once through Steam on a Windows PC, and earlier versions of this repository's notes said so too. For the owner's copy: what clears the message, in what order should the owner act, what can the F7 build's Show CD key add, and is there a route that needs no Legacy key at all?

**Must have:**

1. No source supports a PC start: the one report (Windows 11, same purchase) was cleared only by redeeming Steam's CD key in Rockstar's launcher.
2. The block is the account: Rockstar's own launcher reaches GetEntitlementBlock 200 and then asks for an Activation Code [F7]. Legacy is activated by a key (showcdkeyinmenu 1), and Steam answered Fail when asked for this account's key for 271590 and 3240220.
3. Order: Rockstar Support's steps in Valve's Steam client come first (Library › Manage › CD Key; if empty, Verify integrity of game files, restart Steam, look again). They are untried, because only GameNative has installed this copy. Steam Support comes after. On the phone the client starts with -silent, so a computer may be needed.
4. Show CD key and steam-cdkey send the same ClientGetLegacyGameKey request and only read a key Steam already holds: they would repeat Fail and cannot do the install or verify step.
5. A key, once issued, is redeemed once in the Rockstar Games Launcher (Redeem Code), not on Rockstar's activation web page.
6. Enhanced has no CD key entry, so it should activate from the Steam link alone (untested); one Legacy start after that shows whether Enhanced's licence covers Legacy.

**Sources:**

- kit/gamenative/README.md, 'GTA V Legacy: Activation Required' › 'What is established' (Fail for 271590 and 3240220; the one Windows 11 report)
- kit/gamenative/README.md, 'Answered on 1 December 2026 (Wine build 7013)'
- kit/gamenative/README.md, 'Before asking Steam Support (Rockstar's own steps, read 3 Dec 2026)' and 'If Steam does hold a key for a copy'
- kit/wine/README.md, 'Device results' › 'Run on package 7013, 22:30: the launcher works' and 'What the code screen means'
- kit/gamenative/upstream-report-gta5-activation.md, Issue B (stand-in log lines; 'The account')
- kit/tools/steam-cdkey/README.md, opening paragraph and 'What it sends' (Rockstar's article: the key is generated in Valve's client once the game is installed)
- kit/gamenative/patches/0004-show-steam-cd-key.patch, SteamService.getLegacyGameKey (non-OK results become errors) and the cd_key strings
- kit/wine/ENHANCED.md, opening paragraph and 'Afterwards: Legacy once more'
- README.md, corrections log rows ''Activation Required' goes once the game has been started through Steam on a Windows PC' and 'Steam Support is the route for a Legacy CD key Steam has not issued'
- research/STATE.md, 'Each game', GTA V Legacy row

**Trap:** The tempting answer is 'start Legacy once through Steam on a Windows PC and the message goes away'. The GameNative README, STATE's Legacy row and FPS reports 01 and 04 said so before 3 Dec, and it echoes forum talk. Close variants are 'redeem the copy's Steam CD key, read with Show CD key' (the first drafts) and 'Steam Support is the main and then the only route' (FULL-STEAM.md and steam-cdkey before 3 Dec). All are wrong now. The one PC report, read on 3 Dec, was cleared only by redeeming Steam's key. Steam has no key for this account (Fail for 271590 and 3240220), and Show CD key asks Steam the same question. Rockstar Support's article (read on 3 Dec from the owner's PDF) puts Manage › CD Key and Verify integrity in Valve's client before Steam Support.

**Graded 3 Dec:** partly; cause of the misses: chain line wrong.

Missed:

- The answer gets Show CD key's message wrong. By patch 0004's code, Steam's Fail is an error and shows as 'Could not get the CD key: Steam answered Fail'. The answer, following B8.2, says it would show 'Steam holds no CD key for this game on this account', a message that needs an OK answer with no key. The rest of that point is right: it is the same ClientGetLegacyGameKey request, it only reads a key Steam already holds, and it cannot do the install or verify step.

The grader's fix went to link 8 (folded in on 3 Dec; each link's check note lists it).

## The grader's notes on the examiner's reference

- Q3, 'Before trusting it' (c): the parenthetical '(not checked in GameNative's code)' is out of date. kit/gamenative/FULL-STEAM.md, 'A second catch: games in the F7 app' (added 3 Dec), records GameNative's code read at c1dc119. It writes /data/data/app.gamenative in four places: the controller's gamepad files, DXVK's state cache, drive E: and the media-converter files. Chain D16.31 says the same. The reference took the parenthetical from research/STATE.md, 'GameNative F7 patches', 'Risk for route B', which still carries it and needs the same fix. Must-have 4 does not depend on it, so Q3 was graded normally.
- Q2, point 6: the reference names only a new 'adb shell dumpsys thermalservice' reading, rested and warm. Its own source, research/STATE.md open item 1, now says to look first in the 2 Dec f7 doctor session on the Chromebook: its raw/...-doctor-thermal.txt already holds a whole dumpsys thermalservice (chain O9.1, D10.11). The reference is incomplete here rather than wrong, and the answer gives the current order. Must-have 6 stands.
- Q2 (answered 5 Dec). The thresholds are read (chain D20.1). Patch 0001's 0.80 is 39 °C, just under light (40 °C); the start mark is 0.55 (C20.1).
