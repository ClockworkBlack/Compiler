# steam-cdkey

Prints the CD key Steam holds for one of your own games: what the desktop client shows under **Manage > CD keys**. GTA V Legacy (app 271590) uses it as its Rockstar Activation Code; see *GTA V Legacy: "Activation Required"* in [`kit/gamenative/README.md`](../../gamenative/README.md).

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

For GTA V Legacy it ends by saying where the key goes: **Redeem Code** in the Rockstar Games Launcher, not Rockstar's activation web page.

**Signing in.** By default it draws a QR code. In the Steam app on your phone, tap the shield (Steam Guard), then *Scan a QR Code*, and approve. With `--password` you type your account name and password in the terminal (the password is not shown) and confirm with Steam Guard. Either way the sign-in is Steam's own and goes to Steam only.

**What it keeps.** Nothing: no token, no key, no file. The sign-in appears in Steam under *Settings > Security > Manage devices* as "F7 kit (CD key)" and can be removed there.

**What it sends.** One request, `ClientGetLegacyGameKey`, through [steam-user](https://github.com/DoctorMcKay/node-steam-user)'s `getLegacyGameKey`. Steam answers with your own key or with an error when the account has no key for that app.

A CD key is worth the game: whoever redeems it first owns the activation. Do not post it or paste it into a public log.

**How it was checked.** The *Kit tests* workflow installs the libraries with Debian 12's and Debian 13's own Node.js (18 and 20, what ChromeOS Linux gets from `apt`) and runs `--check`, which gets a real sign-in link from Steam and cancels it. The rest of the flow (QR and password sign-in, a slow answer, no key, a timeout) was run against stand-ins for the two libraries, and the calls were read against steam-user 5.3.0 and steam-session 1.9.4. The last two steps, logging on with the approved sign-in and Steam handing over a key, have **not** been run against Steam: that takes an account that owns the game.
