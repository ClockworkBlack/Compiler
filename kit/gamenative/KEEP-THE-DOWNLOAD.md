# Keeping GTA V Enhanced's download through the F7 app's one uninstall

Written 8 Dec 2026 from GameNative's code at `c1dc119`. **Nothing here has run on the phone.** Stop at the first step that does not go as written and send a screenshot.

**Why.** Builds 17–19 of GameNative F7 each have a throwaway signing key, so no build can update the installed one. The installed app must be uninstalled once, and Android then deletes everything inside it, the game included. A game stored in the phone's shared storage can be parked outside the app first.

## Steps

1. **In the installed GameNative F7:** Settings › Interface › **Write to external storage** on. This build cannot make a public folder on Android 16, so "external" is the app's own folder in shared storage: `Android/data/app.gamenative.f7/files`.
2. Settings › **Container & Storage Manager** › GTA V Enhanced › **Move to external**. It moves file by file (about 105 GB; leave the phone on charge and the app in front). When it ends, the game should still show as installed.
3. **From the Chromebook, over wireless adb**, park the game outside the app (a rename, so it takes seconds):
   ```
   adb shell mkdir -p /sdcard/F7-parked
   adb shell mv /sdcard/Android/data/app.gamenative.f7/files/Steam /sdcard/F7-parked/Steam
   adb shell ls /sdcard/F7-parked/Steam/steamapps/common
   ```
   The last line must list the game's folder. If it does not, do not uninstall.
4. Uninstall GameNative F7 (only it; the official GameNative is another app). Install the new build, open it once, sign in to Steam, then close it.
5. Put the game back:
   ```
   adb shell mkdir -p /sdcard/Android/data/app.gamenative.f7/files
   adb shell mv /sdcard/F7-parked/Steam /sdcard/Android/data/app.gamenative.f7/files/Steam
   ```
6. Open GameNative F7. GTA V Enhanced should show as installed (the app looks in that folder for the game's "download complete" marker). Its container is new, so the F7 defaults apply to it by themselves.

**Recommended: into the official app** ([OFFICIAL-APP-ROUTE.md](OFFICIAL-APP-ROUTE.md); where the DirectX 12 probe passed on 2 Dec and Rockstar's launcher has run): in step 5 use `app.gamenative` in place of `app.gamenative.f7` in both lines, after opening the official app once.

## What is not certain

- Whether the game is in the app's inner storage now (then steps 1–2 are needed) or already in `Android/data` (then start at step 3).
- Whether Android 16 on this phone lets `adb shell` rename inside `Android/data` (it does on stock Android 11 and later).
- The wording of the menu entries in the installed build.
