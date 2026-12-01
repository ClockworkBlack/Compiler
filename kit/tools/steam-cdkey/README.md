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
```

**Signing in.** By default it draws a QR code. In the Steam app on your phone, tap the shield (Steam Guard), then *Scan a QR Code*, and approve. With `--password` you type your account name and password in the terminal (the password is not shown) and confirm with Steam Guard. Either way the sign-in is Steam's own and goes to Steam only.

**What it keeps.** Nothing: no token, no key, no file. The sign-in appears in Steam under *Settings > Security > Manage devices* as "F7 kit (CD key)" and can be removed there.

**What it sends.** One request, `ClientGetLegacyGameKey`, through [steam-user](https://github.com/DoctorMcKay/node-steam-user)'s `getLegacyGameKey`. Steam answers with your own key or with an error when the account has no key for that app.

A CD key is worth the game: whoever redeems it first owns the activation. Do not post it or paste it into a public log.

Checked here: the script's flow was run against stand-ins for the two Steam libraries (QR, password, no key, timeout), and its calls were read against steam-user 5.3.0 and steam-session 1.9.4. It has **not** been run against Steam.
