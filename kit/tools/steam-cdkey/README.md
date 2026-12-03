# steam-cdkey

> *Corrected 3 Dec 2026:* 2 statements below were overturned by later work; each is marked where it stands.

Prints the CD key Steam holds for one of your own games: what the desktop client shows under **Manage > CD keys**. Where a Steam copy of a Rockstar title has one, it is the copy's Rockstar Activation Code. Not every account gets one: for the owner's copy, bought in November 2026 as *Grand Theft Auto V Enhanced* (which includes Legacy), Steam answered `Fail` for 271590 and 3240220 (checked twice on 1 December 2026). Enhanced has no CD key entry on Steam, so it should be activated through the Steam link alone (not yet tried on the phone); Legacy is activated with the key, so for Legacy `Fail` means Steam has not issued this account one, and Steam Support is where to ask for it. *Corrected 3 Dec 2026 ([`kit/gamenative/README.md`](../../gamenative/README.md), "Before asking Steam Support"):* Rockstar Support's own steps come first, and they are untried for this copy, which only GameNative has installed: the key appears in Valve's Steam client once the game is installed there (**Manage > CD Key**; if it is empty, verify the game's files, restart Steam and look again). Steam Support comes after those. See *GTA V Legacy: "Activation Required"* in [`kit/gamenative/README.md`](../../gamenative/README.md) for what to do then.

It is the terminal twin of the **Show CD key** option in the F7 build of GameNative, for when installing an app is not possible. It needs Node.js 14 or newer.

```sh
sudo apt install -y nodejs npm     # Debian, Ubuntu, ChromeOS Linux; skip if `node --version` already answers
cd kit/tools/steam-cdkey
npm install                        # once
node cdkey.js                      # GTA V Legacy
node cdkey.js 12345                # another app id
node cdkey.js --password           # account name and password instead of a QR code
node cdkey.js --check              # no sign-in: are the libraries there, does Steam answer
```

When Steam returns a key for GTA V Legacy, it ends by saying where the key goes: **Redeem Code** in the Rockstar Games Launcher, not Rockstar's activation web page. When Steam has no key, it says so: for a game activated with this key, as GTA V Legacy is, that means Steam has not issued the account one, and Steam Support can be asked for it. *Corrected 3 Dec 2026 ([`kit/gamenative/README.md`](../../gamenative/README.md), "Before asking Steam Support"):* it now gives Rockstar Support's own steps first: in Valve's Steam client, with the game installed there, **Library**, right-click the game, **Manage > CD Key**; if it is empty, **Properties... > Installed Files > Verify integrity of game files**, restart Steam and look again. Steam Support comes after those. When Steam only runs out of time, it says so and asks you to run it again in a minute.

**Signing in.** By default it draws a QR code. In the Steam app on your phone, tap the shield (Steam Guard), then *Scan a QR Code*, and approve. With `--password` you type your account name and password in the terminal (the password is not shown) and confirm with Steam Guard. Either way the sign-in is Steam's own and goes to Steam only.

**What it keeps.** Nothing: no token, no key, no file. The sign-in appears in Steam under *Settings > Security > Manage devices* as "F7 kit (CD key)" and can be removed there.

**What it sends.** One request, `ClientGetLegacyGameKey`, through [steam-user](https://github.com/DoctorMcKay/node-steam-user)'s `getLegacyGameKey`, sent again up to three more times, 2 s apart, when Steam runs out of time or asks to try again. Steam answers with your own key or with an error when the account has no key for that app. It only reads a key Steam already holds. Rockstar Support's own steps (article of 3 Oct 2024) have the key *generated* in Valve's Steam client once the game is installed there, and when it does not appear: verify the game's files, restart Steam, look under **Manage > CD Key** again. For the owner's copy, installed only by GameNative, that is untried and comes before asking Steam Support.

A CD key is worth the game: whoever redeems it first owns the activation. Do not post it or paste it into a public log.

**How it was checked.** The *Kit tests* workflow installs the libraries with Debian 12's and Debian 13's own Node.js (18 and 20, what ChromeOS Linux gets from `apt`) and runs `--check`, which gets a real sign-in link from Steam and cancels it. On 1 December 2026 the owner ran it for real on ChromeOS Linux: the QR sign-in and the logon work, and Steam answered `Fail` (no key) for 271590 and for 3240220. The branch where Steam hands over a key has been run only against stand-ins for the two libraries, with the calls read against steam-user 5.3.0 and steam-session 1.9.4.
