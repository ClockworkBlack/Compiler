# Link 8, continued: GTA V on the phone: the launcher, then activation

The rest of [link 8](08-gta-v-on-the-phone.md), whose own file reached its budget on 8 December 2026. Its lines belong to link 8 and number on from that file's (`python3 kit/f7.py chain next 8`); the two files are one link, read in order. `f7 chain link 8` shows both.

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
| M8.1 | Valve's full client on the phone: the 2 Dec logs | [FULL-STEAM.md](../kit/gamenative/FULL-STEAM.md), "What the logging run showed" | Four findings read from the container's `bootstrap_log.txt`, `content_log.txt`, `gameprocess_log.txt` and `wine-events.log`; the only record of those logs. |
| M8.2 | Routes A and C | [FULL-STEAM.md](../kit/gamenative/FULL-STEAM.md), "Two ways past it" | Route A's result of 3 Dec, then route C's five steps: the file (its download link names the commit that added it; the adb line works without it), Import Files, the start, the logs to share, the undo. |
| M8.3 | Route B: GameNative F7 patch 0005 | [GameNative patch 0005](../kit/gamenative/patches/0005-Full-Steam-client-give-it-Steam-s-current-Steamworks.patch) | The live PICS fetch in `SteamService.kt` (10 s limit) and the real or stand-in `appmanifest_228980.acf` written in `SteamUtils.kt`, with its logcat line. |
| M8.4 | Rockstar's steps, and redeeming a key | [kit/gamenative README](../kit/gamenative/README.md), "Before asking Steam Support" | The menu path in Valve's client to the CD key, the verify-and-restart remedy, what the kit's two key tools cannot do; the next paragraph says where a key is redeemed in Rockstar's launcher. |
