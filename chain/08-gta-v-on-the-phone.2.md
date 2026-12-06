# Link 8, page 2: GTA V on the phone: the launcher, then activation, continued

Page 2 of [link 8](08-gta-v-on-the-phone.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 8's numbering (`python3 kit/f7.py chain next 8` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D8.49 | F7 Wine patch 0006's own commit message still says services 'ran under FEX's defaults' (lines 7–9); `expert/fex/09` said so too, tagged [F7], until commit 312ec05 (4 Dec 2026) corrected its lines 189, 196 and 429 | [doc] | [expert/fex/09-wine-arm64ec-and-wow64.md](../expert/fex/09-wine-arm64ec-and-wow64.md) |
| D8.50 | Patch 0004 asks Steam with `runCatching { withTimeout(20_000) { steamApps.getLegacyGameKey(appId).toFuture().await() } }`, sent from `CoroutineScope(Dispatchers.Main).launch`. JavaSteam's job cancels itself when unanswered past its own timeout, 10 s by default and settable on the job (`AsyncJob.timeout`; `AsyncJobSingle.setFailed` cancels it), so the 20 s `withTimeout` never fires first and a longer one alone changes nothing. `runCatching` also catches `CancellationException`, so a real cancellation of the surrounding work becomes a message; and the scope is tied to no lifecycle, so the request and its messages outlive the screen (only the key dialog falls back to a snackbar once the activity has gone). The fix: a lifecycle scope; catch the timeout and the job's failure explicitly and rethrow other cancellations; set the job's timeout before `toFuture()` (30–60 s) or retry as steam-cdkey does (up to three more tries, 2 s apart); and say 'Steam did not answer' | [doc]; [inferred] (that the job's timeout can be set: read in JavaSteam by the 4 Dec grading, medium confidence) | [kit/gamenative/patches/0004-show-steam-cd-key.patch](../kit/gamenative/patches/0004-show-steam-cd-key.patch) lines 36–48 (getLegacyGameKey), 80–81 (the scope) and 122–129 (the dialog's fallback); [audit/2026-12-04-grading/04-apps-emulators.md](../audit/2026-12-04-grading/04-apps-emulators.md), errors, item 3 (lines 72–78); [kit/tools/steam-cdkey/README.md](../kit/tools/steam-cdkey/README.md) line 25 ('What it sends'); [kit/gamenative/README.md](../kit/gamenative/README.md) line 24; JavaSteam master (Longi94/JavaSteam) types/AsyncJob.kt lines 28 (var timeout) and 48 (DEFAULT_TIMEOUT_MS = 10_000L) and types/AsyncJobSingle.kt lines 54–60 (setFailed cancels the job on timeout), read 5 Dec 2026; GameNative's gamenative-latest branch of JavaSteam answered 404 here, so the README's reading stands for it |
| D8.51 | Valve's full Steam client in GameNative on the owner's Fold 7, route C (3 Dec 2026): allowed to update itself, the December 2022 client installed manifest 1769731672 (updater built 29 Jan 2026), restarted with the same `-applaunch 271590` arguments and kept running, but showed *steamwebhelper, a critical Steam component, is not responding*; `content_log.txt` and `gameprocess_log.txt` got no new lines, so it never reached a download or the launch. Refines O8.1: partly answered by the route C run of 3 Dec: the client updated itself, then stopped at its web helper. | [F7] | `kit/gamenative/FULL-STEAM.md` (branch `ccr-7e75265a-4r6wa4`) |
| D8.52 | GameNative at `4e1ccf5` (4 Dec 2026): `FEXCoreManager.java`'s per-program list holds `RockstarService.exe`, `RockstarSteamHelper.exe` and `SocialClubHelper.exe`, not `Launcher.exe`; GameNative puts its stand-in `rgscstub.exe` in `Launcher.exe`'s place (`RockstarHelperDeployment.kt` lines 25-26), and only `SocialClubHelper.exe` gets the built-in Direct3D overrides (`WineUtils.java` line 181). So Rockstar's real launcher, started through `STEAMHOST_LAUNCH_PARAMS`, gets no per-program FEX settings, and no pull request covers it. Refines D8.16: still so at 4e1ccf5 (4 Dec). | [doc] | GameNative at `4e1ccf5` |

## Logic

| ID | From | Therefore |
|---|---|---|
| L8.20 | D8.1, D8.9, L8.16, D8.30, D8.31, D8.32, D16.53 | The real launcher and the stand-in end at the same place (D8.1, D8.9), so Wine, FEX and the launcher itself are not what stops activation. That does not clear GameNative's Steam layer, which both go through: its headless JavaSteam session, its tickets and the Steam API in the container. Three Steam answers point at it (L8.16): Valve's full client was refused an ownership ticket for AppID 7 (D8.31) and the CDN token for depot 228984 every 20 s until Steam gave up after about 19 minutes (D8.30, D8.32); and Show CD key got no answer from Steam within JavaSteam's 10 s (D16.53). So what is missing is most likely the activation on Rockstar's side, but a Steam session that Steam does not fully trust is not ruled out [inferred] Partly replaces L8.3: the Steam layer both paths share is not cleared. |
| L8.21 | L8.3, L8.16, D8.10, D8.20 | That activation is a CD key: Steam lists one for Legacy (D8.20), and steam-cdkey got Fail for it (D8.10). That Fail speaks only for steam-cdkey's own session (steam-user, its own sign-in). Fail for Enhanced (3240220), which has no CD key entry, is expected whether the account lacks a key or the request is refused, so it controls nothing; no positive control exists yet (a key this account does hold, read by the same tool). So the block is most likely the account, not code; the Steam session is not ruled out (L8.16) [inferred] Partly replaces L8.4: most likely the account; the Steam session is not ruled out. |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O8.4 | How Steam lists the owner's GTA V licence: the package, its date, how it was acquired | On the phone's browser, signed in to the owning account, store.steampowered.com/account/licenses. Social Club's link needs no new check: the stand-in already found the right Steam account linked (D1.21) | owner; a minute; no adb, download or build | A plain store purchase of Grand Theft Auto V Enhanced, November 2026, as the kit's GameNative README records it [inferred] | C8.3, L8.3: a gifted, family-shared or complimentary package explains the missing Legacy key outright (then Steam Support, with that fact); a plain purchase leaves C8.3's order and the session question (L8.3) as they are. It comes before any download or build |
| O8.5 | How Rockstar's launcher and GameNative's stand-in prove Steam ownership in the container: which Steam API answers (GameNative's stand-in or a real steamclient) and whether its app or encrypted ticket request succeeds | One launcher start under Headless with a Steam-API trace: the 4 Dec grading names a WINEDEBUG relay trace limited to steam_api64, or F7 Wine patch 0004's ordered system-call log (relay traces Wine's builtin modules, so a native steam_api64 may need the system-call log [inferred]) | phone; Wine 7013 or 7014 | The ticket request answers, since title validation and GetEntitlementBlock return 200 (D8.1, D8.9) [inferred] | L8.3, L8.16, L8.4, D16.53: a refused or empty ticket puts the block in GameNative's Steam layer and holds Enhanced's no-key activation, which rests on the same link; a good ticket leaves the account (L8.4) |
| O8.6 | Why Steam did not answer GameNative F7 patch 0004's Show CD key on the owner's Fold 7 (D16.53) | The same tap with logcat running, its grep catching a disconnect too | phone, adb | A dropped connection or no logon at that moment [inferred]: JavaSteam cancels on either (D16.53) | whether 0004 can ever show a key: B8.2 |
| O8.7 | Whether Valve's full Steam client in GameNative gets past its web helper on the Fold 7 (D8.51) | First the dialog's *Restart Steam with GPU Acceleration disabled*; if the web helper still hangs, `-cef-disable-gpu` or `-no-cef-sandbox` [report] (how to hand them to steam.exe without a build is unread); sign in by hand if asked; then send `connection_log.txt` and `content_log.txt`. Then, with no build, start steam.exe without -silent in a Steam Type Normal container (untested) | phone, owner | Unknown: the client updated and runs (D8.51); a sign-in window, then a download, would show it works; the same dialog again sends GTA V to route B (O8.2); if Valve's window shows, Manage › CD Key and the verify step can run on the phone and B8.4 needs no build | route C (O8.1, C8.6) against route B (O8.2) |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
