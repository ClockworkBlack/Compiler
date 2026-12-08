# Grading key: GameNative and Steam: the app, its settings, activation (`gamenative`)

**For graders only.** An answerer must not read this file. The must-have points are the examiner's of 3 December 2026; where the grader found the examiner wrong or out of date, the note is in the last section and wins over the point it names. Check every point again at its sources before you grade: newer evidence wins (CLAUDE.md).

Questions: [questions.md](../questions.md), section 8. What the examiner read: research/gamenative/README.md, kit/gamenative/README.md, kit/gamenative/FULL-STEAM.md.

**Score on 3 December 2026:** 1 correct, 3 partly of 4.

**Score on 5 December 2026:** first set 3 correct, 1 partly of 4; fresh set 1 partly of 1

**Score on 8 December 2026:** first set 2 correct, 2 partly of 4; fresh set 1 partly of 1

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

**Graded 5 Dec (second sitting):** correct; cause of the misses: reasoning error.

Missed:

- Minor (point 5): it never says that patch 0005 has not run. It reports route C's result of 3 Dec (staged MD2) but gives route B by its design only ('so there is nothing to download'), though C8.6, which it cites, says routes C and B are untested and D8.36 that nothing has tested 0005's logic or run it.

**Graded 8 Dec (third sitting):** partly; cause of the misses: reasoning error.

Missed:

- Point 5: route C (replace steam.cfg with BootStrapperInhibitAll=Disable so the December 2022 client updates itself) is missing as the no-build fix beside patch 0005, and so is its result of 3 Dec (the client updated to manifest 1769731672 and stopped at 'steamwebhelper is not responding') and its next step (restart with GPU acceleration disabled). The answer gives only 0005 (built, never run), though C8.6, which it cites, holds route C, its result and next step.
- Point 4: the 2 Dec runs on F7 Wine 7013 overturn the older 1 Dec note that Steam was gone about 2 s in. The answer cites D8.28, which says this, but leaves it in its unsure note as 'not re-read from logs' instead of stating it.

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

**Graded 5 Dec (second sitting):** correct; cause of the misses: reasoning error.

Missed:

- Minor (point 1): 40 is only the cap experiment (O17.4), once a floor exists at 30 and the panel reads 120 Hz. The answer gives a 40 cap's rungs but never what becomes of 40, though L17.10 and C7.3, both cited, say so.
- Minor (point 6): the threshold reading also settles the start check's marks (headroom 0.70, battery 35 °C). The answer converts the 0.70 mark to degrees (36 °C) but names only 0.80 and 0.75 as what the reading and a bench run tune; O9.1, which it cites, lists the start marks under 'It decides'.

**Graded 8 Dec (third sitting):** partly; cause of the misses: reasoning error.

Missed:

- Point 1: in a new container the FPS limiter starts on at 60, so Target FPS 30 is set from the first minute; Automatic FPS reduction and In-Game Power Control start off on a Fold 7; 40 is only the cap experiment (O17.11). The answer says only that the kit keeps the reduction off with the limiter at 30 (it names the limiter's default 60 only to explain the probe's 60 presents), though D17.27 and C7.3, both cited, hold the start states, 'cap from the first minute' and '40 only as the cap A/B'.
- Point 4 (as marked 5 Dec): 'status 2 already left this phone 29-81 % of its GPU clock' is stated as what status 2 does; it is the 1-2 Dec reading. In run E at status 2 on the porch (89 lines, headroom median 0.89) every cap sat at its top (GPU 1,200, CPU 3,532 / 4,473 MHz). The answer also gives the case that stands (the light line at 0.83, 40 C), so this is a minor miss carried over from L5.6. (chain line wrong)
- Point 6: what the threshold reading (now read) settles includes the start check's marks (the kit's 0.55, heat log's 0.70, battery 35 C), not only 0.80 and 0.75. The answer cites C5.27 ('four marks in use') but names only 0.80 and 0.75 as what a bench run tunes.

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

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

**Graded 5 Dec (second sitting):** correct; cause of the misses: reasoning error.

Missed:

- Minor (point 5): a key, once it shows, is redeemed once in Rockstar's launcher (your picture › Redeem Code). The Q3 answer ends its branches at the code screen and Steam Support and never says what a key leads to, though S8.4 and O9.7 hold it and the answer uses them in Q4.
- Minor (point 5): with 0005's live manifest written (logcat's 'build <id>'), app 228980 still 'Update Required' means route B has failed: stop it. The answer gives the absence of 'Update Required' as the expected sign and a stop rule only for 'no live PICS data', not for this case.

**Graded 8 Dec (third sitting):** correct; cause of the misses: reasoning error.

Missed:

- Minor (point 5): with 0005's live manifest written, app 228980 still 'Update Required' means route B has failed: stop it. The answer gives the absence of 'Update Required' as the expected sign and treats only 'no live PICS data' as a fallback.
- Minor (point 5): 'Found no drivers' at the first game start means keep GTA V in the official app (O8.2's sign). The answer lists it as a check before trusting the build but not what it decides.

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

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain line wrong.

Missed:

- Point 2, as the sources hold it now (audit 02 E5.1 and E5.2, 4 Dec; the fresh set's Q5 point 3, 5 Dec): the block is most likely the account, but the Steam session is not ruled out. The stand-in and Rockstar's real launcher both go through GameNative's Steam layer (its headless JavaSteam session, its tickets, the Steam API in the container), so their ending at the same place does not clear that layer; the AppID 7 ownership-ticket refusal, the CDN token refusals and Show CD key's unanswered request point at it; steam-cdkey's Fail speaks only for its own session, and Fail for 3240220, which has no key entry, controls nothing. The answer states L8.3 ('the stack is not the fault ... both end at activation') and L8.4 ('blocked by the account') as settled and reads Fail as 'Steam's answer for the account', though it cites staged MD1 (Steam did not answer Show CD key at all).

The grader's fixes are staged as EL17, EL18 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** correct; cause of the misses: reasoning error.

Missed:

- Minor (point 2): the answer does not say that Rockstar's own launcher reaches GetEntitlementBlock 200 and then asks for an Activation Code, nor Legacy's showcdkeyinmenu 1; it holds the account-or-session reading (L8.20, L8.21) the sources support now.

## Q5 (next build or test)

GTA V Legacy stops at Rockstar's *Activation Code* screen on the Fold 7, and three answers about its Steam CD key disagree in kind. The owner's licence was bought in November 2026 as GTA V Enhanced (which includes Legacy), and only GameNative has ever installed it. On 1 Dec the kit's `steam-cdkey` tool, signed in from the Chromebook, got `Fail` twice for app 271590 (Legacy) and for 3240220 (Enhanced). On 2–3 Dec Valve's full Steam client inside GameNative's container logged `AppID 7 failed to update ownership ticket (Access Denied)`. For the redistributables' depot it logged `Failed to get CDN auth token` every 20 s, until it gave up after about 19 minutes. A self-updated client then stopped at *steamwebhelper is not responding*. On 3 Dec the F7 build's Show CD key option (patch 0004) said *Could not get the CD key: CancellationException*. STATE reads all this as "blocked by the account, not by code". What does the CancellationException mean, down to JavaSteam and the patch's own code? What is wrong with how 0004 handles it? Which two explanations do the three results leave open, and why is `Fail` for 3240220 no control? Lay out the next checks and the next build in order, cheapest first, with what you expect from each and why. Then say which results would send the owner to Steam Support for a Legacy key, which would keep the work on the Steam session going, and which would clear or hold the 105 GB Enhanced download.

**Must have:**

1. **The CancellationException means Steam did not answer within 10 s, or the connection dropped. It says nothing about the key.** [F7] The dialog's text is from the 3 Dec run. [doc] JavaSteam's `AsyncJobSingle.setFailed` cancels a request that has had no reply for 10 s, and a disconnect cancels every pending one (`SteamClient.onClientDisconnected`; added 5 Dec 2026).
   - Each other outcome has its own message in the patch:
     - a refusal reads *Steam answered Fail* (`error("Steam answered ${callback.result}")`);
     - no Steam service reads *Steam is not connected*;
     - an `OK` without a key reads *Steam holds no CD key for this game on this account*.
   - The dialog prints `it.message ?: it.javaClass.simpleName`. A bare class name means an exception with no message: the job's cancellation, not the patch's own 20 s `withTimeout`, whose exception would bring its message [inferred].
   - Why Steam did not answer is open: the app was not logged on at that moment, or Steam ignores this client.
2. **0004 handles it wrongly in three ways.** [doc] [report: audit 04]
   - **The 20 s timeout never fires.** The job cancels itself at 10 s, so a longer `withTimeout` alone changes nothing. Two fixes:
     - raise the job's own timeout before `toFuture()` (the audit says JavaSteam ports SteamKit's settable `Timeout`, and suggests 30–60 s);
     - or retry, as `steam-cdkey` does (up to three more tries, 2 s apart).
   - **`runCatching` catches `CancellationException`.** So a real cancellation of the surrounding work becomes a dialog message.
   - **`CoroutineScope(Dispatchers.Main).launch` has no lifecycle.** The message can fire after the screen has gone.
   - **The fix:** a lifecycle scope; catch the timeout and the job's failure explicitly and rethrow other cancellations; say "Steam did not answer". The README asks for that wording and a longer wait, and neither is changed yet.
3. **Two explanations stay open, and `Fail` for 3240220 controls nothing.**
   - **(a) The account.** Steam has issued no Legacy key, or has not issued it yet. Rockstar Support's article has the key *generated* in Valve's client once the game is installed there. Neither tool does that install or verify step, and only GameNative has installed this copy [doc].
   - **(b) The Steam session.** Steam does not fully trust it. The full client's ownership ticket for AppID 7, the Steam client itself, was refused. Its CDN token for depot 228984 was refused for about 19 minutes [F7]. Show CD key got no answer at all [F7]. GameNative's stand-in and Rockstar's real launcher both go through GameNative's Steam layer. So "both end at the same place" does not clear that layer [report: audit 02 E5.1].
   - **3240220 controls nothing.** Enhanced has no CD key entry on Steam, while Legacy's app info has `showcdkeyinmenu` 1 [doc]. So `Fail` for Enhanced is expected whether the account lacks a key or the request is refused.
   - **No positive control exists.** `steam-cdkey` is a separate client: steam-user's `ClientGetLegacyGameKey`, its own sign-in ("F7 kit (CD key)") and retries. Its `Fail` speaks for its own session only [doc].
   - **So STATE claims too much.** The evidence supports "most likely the account; the session is not ruled out" (audit 02 E5.2).
4. **Checks before any 100 GB download, cheapest first.** [report: audit 02 G5.1, G5.3, G5.4] Expectations are [inferred].
   1. **Steam's licences page** (store.steampowered.com/account/licenses, readable on the phone). Expect a plain store purchase of *Grand Theft Auto V Enhanced* from November 2026. A gifted, family-shared or complimentary package would explain the missing key outright.
   2. **Social Club's linked platforms and games.** A Steam account already linked to another Rockstar account is a well-known cause of Activation Required. Likewise, *already in use* for a correctly typed key means another Rockstar account redeemed it.
   3. **A positive control:** `node cdkey.js <app id>` for a title on the same account that shows a key in Valve's client. If a key comes back, the tool and its session get answers, and `Fail` for 271590 is Steam's answer about this account. If it fails too, the tool or the session is suspect.
   4. **Show CD key again, signed in,** with `adb logcat | grep -i -E "CD key|LegacyGameKey|AsyncJob|logged"`. Look for `CD key request failed for app 271590`. *Steam answered Fail* would show that Steam answers GameNative's session as it answers the kit's. Another cancellation keeps (b) alive.
   5. **Rockstar's own steps in Valve's client:** install Legacy there, open **Manage** › **CD Key**, and if it is empty, **Verify integrity of game files** and restart Steam. On a PC the audit suggests starting the install and pausing it at once, which may bring the key without the full download. On the phone, GameNative starts the client with `-silent`, straight into the game, so Manage › CD Key is out of reach there. Starting `steam.exe` without `-silent` might show the client window.
5. **Then route C's next step, then the build.**
   - **Route C, no build.** Take the dialog's *Restart Steam with GPU Acceleration disabled*. If a sign-in window appears, sign in by hand: password, then approve in the Steam app. If the web helper still hangs, try `-cef-disable-gpu` or `-no-cef-sandbox` [report]. A real sign-in, as on a PC, may clear the CDN refusal; if it does, (b) gains [inferred].
   - **The build.** `refs/builds/gamenative-f7` holds `GameNative-F7-c0115b2`: 0001–0004 and 0006, without 0005, the patch route B needs [doc]. Do not sign it. Rebuild 0001–0006 on `c1dc119`, with 0004 fixed, then sign.
   - **Before re-downloading Legacy in the F7 app:**
     - run a small game there, since games are not expected to run right in the side-by-side build;
     - check its log for "Found no drivers" (test 6);
     - watch the first Play for a VC++ 2012 installer, because GameNative writes no "already run" mark for it.
   - **Route B is untested.** Whether Valve's client accepts 0005's manifest and skips the download is unknown.
6. **What each result decides.** [inferred, following audit 02 E5.2 and G5.1–G5.4 and the kit's order of routes]
   - **Steam Support for a Legacy key:** the control returns a key, the licences page shows a plain purchase, and Social Club shows the right link. Manage › CD Key in Valve's client also stays empty after install, verify and restart.
   - **Rockstar Support:** Social Club shows the Steam account linked to another Rockstar account, or a key reads *already in use*.
   - **Keep working on the Steam session:**
     - the control fails too;
     - or Show CD key keeps getting no answer while the kit's tool gets `Fail`;
     - or a real sign-in in route C clears the CDN refusal.

     Then trace how the launcher proves Steam ownership: which Steam API answers in the container, and what it returns (audit 02 G5.2).
   - **Enhanced (about 105 GB, no CD key entry):**
     - its key question is moot;
     - it should activate through the Steam link alone, which is untested;
     - that link rests on the same Steam layer.

     So clear the download once (a) stands and GameNative's session gets answers (the control works and Show CD key gets an answer). Hold it while (b) is live.

**Sources:**

- 1:
  - `kit/gamenative/README.md` line 24 (first run, JavaSteam's 10 s, the logcat line);
  - `chain-inbox/2026-12-04-merged-branches/README.md` MD1 (line 11);
  - `kit/gamenative/patches/0004-show-steam-cd-key.patch` lines 36–48 (`getLegacyGameKey`, "Steam is not connected", `runCatching`, `withTimeout(20_000)`, "Steam answered"), 92 (`it.message ?: it.javaClass.simpleName`) and 189–190 (`cd_key_none`, `cd_key_failed`).
- 2:
  - the 0004 patch, lines 39–40, 80–81 and 92;
  - `audit/2026-12-04-grading/04-apps-emulators.md` errors, item 3 (lines 72–78);
  - `kit/tools/steam-cdkey/README.md`, "What it sends" (three more tries, 2 s apart);
  - `kit/gamenative/README.md` line 24 ("should say 'Steam did not answer' ... not changed yet").
- 3:
  - `kit/gamenative/README.md` lines 72 (the licence), 117 (`showcdkeyinmenu` 1) and 127 (Rockstar's steps; the tools do not install or verify);
  - `kit/tools/steam-cdkey/README.md` line 5 and "What it sends" and "What it keeps" (steam-user, "F7 kit (CD key)", "generated" on install);
  - `kit/gamenative/FULL-STEAM.md` lines 16 (AppID 7), 28 and 37 (CDN refusals, about 19 minutes);
  - `audit/2026-12-04-grading/02-windows-layer.md` E5.1 and E5.2 (lines 194–195).
- 4:
  - `audit/2026-12-04-grading/02-windows-layer.md` G5.1, G5.3 and G5.4 (lines 201, 203, 204);
  - `kit/gamenative/README.md` lines 24, 72, 127 and 129 (*already in use*; Redeem Code);
  - `kit/tools/steam-cdkey/README.md` (usage: `node cdkey.js 12345`).
- 5:
  - `kit/gamenative/FULL-STEAM.md` lines 51–55 (route C's result and next step), 57–68 (0005; VC++ 2012 has no mark) and 70–72 (storage; games in the F7 app);
  - `audit/2026-12-04-grading/02-windows-layer.md` G5.4 (line 204);
  - `kit/gamenative/README.md` lines 13 and 30 (c0115b2 has no 0005);
  - `chain-inbox/2026-12-04-grading/README.md` GRD1 and GRL1 (lines 11 and 28);
  - `chain-inbox/2026-12-04-merged-branches/README.md` MD2 (line 12);
  - `research/STATE.md`, "GameNative F7 patches" (the risks for route B, test 6).
- 6:
  - `audit/2026-12-04-grading/02-windows-layer.md` E5.2 and G5.1–G5.4 (lines 195, 201–204);
  - `audit/2026-12-04-grading/04-apps-emulators.md` gaps, "An entitlement check before engineering" (lines 300–303);
  - `kit/tools/steam-cdkey/README.md` line 5 (Enhanced has no CD key entry; Steam link alone, untried);
  - `research/STATE.md`, GTA V Enhanced row (about 105 GB).

The fresh set's question, written on 5 December 2026 by a new examiner from the reports and the evidence ([questions-2.md](../questions-2.md)); check every point at its sources.

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain lacks the line.

Missed:

- Point 2, the third fault: 0004 sends the request from CoroutineScope(Dispatchers.Main).launch, a scope tied to no lifecycle, so the request and its messages outlive the screen; the fix needs a lifecycle scope. The answer finds the dead 20 s timeout, the swallowed cancellation, the missing retry and the wording, but not the unstructured scope.
- Point 3(b): GameNative's stand-in and Rockstar's real launcher both go through GameNative's Steam layer, so 'both end at the same place' (L8.3) does not clear that layer (audit 02 E5.1). The answer lists the session's refusals but never answers L8.3's inference, and counts Rockstar's 200 under Headless ('already answers 200 for this Enhanced licence') as the link working, though that 200 carries authCode null and comes before Legacy's refusal (upstream report, Issue B). (chain line wrong)
- Point 4.1, and the licence condition of point 6's Steam Support branch: Steam's licences page (store.steampowered.com/account/licenses, readable on the phone) comes first and costs a minute: a gifted, family-shared or complimentary package would explain the missing key outright. The answer never checks how Steam lists the licence.
- Point 4.5: on a PC, start Legacy's install in Valve's client and pause it at once, then look under Manage › CD Key; Rockstar's 'generate' wording suggests the key may appear at install start, without the whole download. The answer's step d is the full install (hours, about 125 GB).
- Points 4.5 and 5 (audit 02 G5.4): two tries with no build. Start steam.exe without -silent in a Steam Type Normal container, which might show Valve's window and so reach Manage › CD Key on the phone (B8.4 may need no build); and if the web helper still hangs after the dialog's restart, -cef-disable-gpu or -no-cef-sandbox. The answer takes only MO2's restart and a hand sign-in, and keeps B8.4 as a build.
- Point 5: before re-downloading Legacy in the F7 app, run a small game there (games are not expected to run right side by side), look for 'Found no drivers' (test 6) and watch the first Play for a VC++ 2012 installer; and route B is untested. The Q5 answer names the rebuilt APK as route B's and gives none of these, though it gave all of them in Q3 and cites O8.2 here. (reasoning error)
- Point 6, the keep-working branch: trace how the launcher proves Steam ownership, which Steam API answers in the container (GameNative's stand-in or a real steamclient) and what it returns (audit 02 G5.2); that trace is what separates the two explanations. The answer's branch ends in route C, O8.3 and B8.4.

The grader's fixes are staged as ED29, EL19, EO6, EO7, EO8, EO9 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: reasoning error.

Missed:

- Point 3(b): GameNative's stand-in and Rockstar's real launcher both go through GameNative's Steam layer (its headless JavaSteam session, its tickets, the Steam API in the container), so 'both end at the same place' does not clear that layer (audit 02 E5.1). The answer lists the session's refusals and cites L8.20, which says exactly this, but never answers that inference.
- Points 4.5 and 5 (audit 02 G5.4): on the phone GameNative starts the client with -silent, so Manage > CD Key is out of reach there; starting steam.exe without -silent might show Valve's window; after the dialog's restart, a hand sign-in, and -cef-disable-gpu or -no-cef-sandbox if the web helper still hangs. The Q5 answer takes only the restart with GPU acceleration disabled, though O8.7, which it cites, holds all of these (and the Q3 answer gives them).
- Point 5, the build: refs/builds/gamenative-f7 holds GameNative-F7-c0115b2 (0001-0004 and 0006, without 0005), so do not sign it for route B: rebuild 0001-0006 with 0004 fixed, then sign. The Q5 answer never says the ref lacks 0005. O8.2 still tells the owner to fetch that ref and sign 51f07a6 from it. (chain line wrong)
- Point 5, before re-downloading Legacy in the F7 app: run a small game there, check for 'Found no drivers' (test 6), watch the first Play for a VC++ 2012 installer (GameNative writes no 'already run' mark for it); route B is untested. The Q5 answer gives none of these, though the Q3 answer gives them from O8.2, O16.6 and D8.45.
- Minor (point 1): the patch's other outcomes each have their own message (Steam answered Fail; Steam is not connected; Steam holds no CD key for this game on this account), so a bare class name marks the job's cancellation, not the patch's own withTimeout. The answer says only 'neither a key nor Steam's Fail'.

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## The grader's notes on the examiner's reference

- Q3, 'Before trusting it' (c): the parenthetical '(not checked in GameNative's code)' is out of date. kit/gamenative/FULL-STEAM.md, 'A second catch: games in the F7 app' (added 3 Dec), records GameNative's code read at c1dc119. It writes /data/data/app.gamenative in four places: the controller's gamepad files, DXVK's state cache, drive E: and the media-converter files. Chain D16.31 says the same. The reference took the parenthetical from research/STATE.md, 'GameNative F7 patches', 'Risk for route B', which still carries it and needs the same fix. Must-have 4 does not depend on it, so Q3 was graded normally.
- Q2, point 6: the reference names only a new 'adb shell dumpsys thermalservice' reading, rested and warm. Its own source, research/STATE.md open item 1, now says to look first in the 2 Dec f7 doctor session on the Chromebook: its raw/...-doctor-thermal.txt already holds a whole dumpsys thermalservice (chain O9.1, D10.11). The reference is incomplete here rather than wrong, and the answer gives the current order. Must-have 6 stands.
- Graded 5 Dec: Q1 point 5 and Q3 point 3 say 0005 is 'for Normal only'. It acts for Steam Type Normal, Light and Ultra Light, which start the same full client: it tests container.isLaunchRealSteam && !container.isLaunchHeadlessSteam (kit/gamenative/patches/0005-Full-Steam-client-give-it-Steam-s-current-Steamworks.patch lines 65, 160, 169; kit/gamenative/FULL-STEAM.md lines 59 and 68; chain D8.36). The answers say so; no penalty.
- Graded 5 Dec: Q1 point 5 says GameNative 'marks Steam's install steps as run'. Not for VC++ 2012, depot 228984's runtime: GameNative writes the 'already run' marks for DirectX June 2010, .NET 4.8 and VC++ 2008, 2010 and 2013–2022, and none for VC++ 2012 (kit/gamenative/FULL-STEAM.md line 66; chain D8.45). The answer says so.
- Graded 5 Dec: Q1 point 5 ('both untested') and Q3 points 1–2: route C ran on 3 Dec. The client updated itself to manifest 1769731672, then stopped at 'steamwebhelper is not responding' and never reached its download or launch (kit/gamenative/FULL-STEAM.md lines 51–55; staged MD2). Its next step is staged MO2 (the dialog's restart with GPU acceleration disabled, a hand sign-in). Route B is still untested. Q3's next test is now MO2's step, not the steam.cfg import; the question still stands and the answer gives the current order.
- Graded 5 Dec: Q3 point 4 (before trusting route B): refs/builds/gamenative-f7 holds GameNative-F7-c0115b2 (patches 0001–0004 and 0006, without 0005; the ref at 7742999 by git ls-remote on 5 Dec), not 51f07a6, so route B needs a rebuild with all six patches before signing (kit/gamenative/README.md line 30; staged GRD1, GRL1; audit/2026-12-04-grading/04-apps-emulators.md, errors, item 1). The answer says so.
- Graded 5 Dec: Q4 point 4 ('they would repeat Fail'): Show CD key's first run on the phone, 3 Dec, got no answer at all, 'Could not get the CD key: CancellationException' (JavaSteam cancels a job unanswered for 10 s), not Fail (kit/gamenative/README.md line 24; staged MD1). 'Repeat Fail' holds for steam-cdkey only; the rest of the point stands, and the answer gives both.
- Graded 5 Dec: Q4 point 2 ('The block is the account') and Q3 point 2's 'because the account has no key' claim more than the sources hold now: 'most likely the account; the Steam session is not ruled out', as the stand-in and the real launcher share GameNative's Steam layer and Fail for 3240220 controls nothing (audit/2026-12-04-grading/02-windows-layer.md E5.1 and E5.2, lines 194–195; the fresh set's Q5 point 3; kit/gamenative/README.md line 24). Q4 is graded against that; Q3 is not penalised, as its answer hedges ('the likeliest outcome', [inferred]).
- Graded 5 Dec: Q4 point 3 is incomplete, not wrong: free checks come before Rockstar's steps (Steam's licences page; a positive control for steam-cdkey; on a PC, an install paused at once) (audit/2026-12-04-grading/02-windows-layer.md G5.1 and G5.3, lines 201 and 203). The point stands; no penalty in Q4 (graded in Q5).
- Graded 5 Dec: Q2 point 4: (a) the S25 Ultra's light and moderate lines are now the phone's own [F7]: the 3 Dec dump reads SKIN thresholds 38, 40, 42, 45, 47 °C and headroom marks 0.8333, 0.90, 1.00, 1.0667 (research/12-fold7-heat-fix/logs/2026-12-03-thermalservice.txt lines 33–35; staged RD1; chain/exam/grading/heat.md, 'Marked 5 December 2026', Q2 point 5). (b) 'Thermal status 2 already cost a fifth to two thirds of the GPU clock' is the 1 Dec reading, not what status 2 does: in run E at status 2 (headroom median 0.89) every cap sat at its top while the game missed its 20 cap (staged GRD5, GRL3; the heat key's marks), which also overturns the staged RL1 that the answer calls disputed. The case against 0.85 now rests on the light line at 0.8333 (40 °C), which the answer gives.
- Graded 5 Dec: Q2 point 6: the reading exists. The 3 Dec dump and the 4 Dec dumps after runs A and E hold the static and headroom thresholds (research/12-fold7-heat-fix/logs/; staged RD1), so what remains is folding RD1 in and judging 0.80, 0.70 and 35 °C against it (chain O9.1). The point stands as the order; the answer gives it.
- Graded 5 Dec: Q5 point 4.2 and point 6's Rockstar Support branch: the Social Club link is already read. The stand-in logged 'Rockstar sign-in: account is linked to Steam; matches the current Steam account: true' (kit/gamenative/upstream-report-gta5-activation.md, Issue B, line 86; kit/gamenative/README.md line 74; chain D1.21), so a Steam account linked to another Rockstar account does not fit the account the launcher signs in to [inferred from Rockstar's one-link rule, not read here]; 'already in use' (kit/gamenative/README.md line 129) arises only once a key is redeemed. The question asks for no Rockstar Support branch; no penalty for leaving either out.
- Graded 5 Dec: Q3 is incomplete, not wrong: audit 02 G5.4's no-build tries (steam.exe without -silent; -cef-disable-gpu or -no-cef-sandbox) come before 0005's APK (audit/2026-12-04-grading/02-windows-layer.md line 204). The point stands; no penalty in Q3 (graded in Q5).
- Graded 8 Dec: Q1 point 5 and Q3 points 1-2 (as noted 5 Dec, still so): route C ran on 3 Dec and stopped at 'steamwebhelper is not responding'; the next test is its restart with GPU acceleration disabled, now chain O8.7/O8.8 (kit/gamenative/FULL-STEAM.md, 'Result of C (3 December)'; chain D8.51, D8.65). Route B is still untested.
- Graded 8 Dec: Q2 point 6: the thresholds are read (light 40 C = 0.83, moderate 42 = 0.90; chain D5.56, D5.57) and the start check's mark is now 0.55 (f7 heat check), with heat log's 0.70 beside it (chain C5.27, D5.192), not 0.70 alone as the point says.
- Graded 8 Dec: Q2 point 4 (as marked 5 Dec): status 2's GPU cut is the 1-2 Dec reading; in run E at status 2 every cap sat at its top (chain-inbox/2026-12-04-fold7-runs/timeline.tsv, run-e thermal 2 rows, recomputed 8 Dec: 89 lines, GPU cap 1,200, CPU caps 3,532 / 4,473 MHz). Chain L5.6 still states it without that qualification.
- Graded 8 Dec: Q3 point 4 / Q5 point 5: refs/builds/gamenative-f7 still holds GameNative-F7-c0115b2 without 0005 (git ls-remote 8 Dec 2026: 7742999; tree: c0115b2 APK parts and SHA256SUMS); chain O8.2's 'fetch refs/builds/gamenative-f7 ... sign GameNative-F7-51f07a6' is stale (fix proposed under Q5).


## Marked 5 December 2026 on the second line of work (merged 6 Dec)

These notes were written on the other line of work before the merge and cite its links 45 (numbered 20 then), 21 and 22; where they and the marks above say the same, both stand.

- Q2 (answered 5 Dec). The thresholds are read (chain D45.1). Patch 0001's 0.80 is 39 °C, just under light (40 °C); the start mark is 0.55 (C45.1).
