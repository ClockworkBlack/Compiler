# GTA V Enhanced by GameNative's own solution: the official app

Written 8 Dec 2026 from GameNative's notices and code (`c1dc119`, v1.4.1). **Nothing here has run on the phone.**

## Why this is the legal option closest to GameNative's

GameNative starts a Rockstar game with three closed parts of its own: the headless Steam host (`steamhost`), the Rockstar stand-in (`rgschost`) and, for Bionic Steam, `libsteambootstrap.so`. Its `THIRD_PARTY_NOTICES` say they are **proprietary, all rights reserved**, that each **refuses to run outside the `app.gamenative` package**, and that they are kept closed so that a renamed build does not work. Everything else is GPL-3.0.

So:

| Option | Legal standing | Closeness |
|---|---|---|
| **The official GameNative app, unchanged** | The maintainers' own distribution | It *is* their solution |
| GameNative F7 (`app.gamenative.f7`) with Rockstar's genuine launcher and Valve's client (patch 0008) | Our GPL patches; no closed helper is used or changed | The same job with the publishers' real programs; unproven, and the DirectX 12 probe failed in this app |
| An F7 build named `app.gamenative` so the closed helpers run in it | **Not offered.** It gets past a lock the maintainers put there on purpose, with no licence to do so | — |
| Changing or copying the helpers | **Ruled out** | — |

The first row is the plan. The F7 app stays a tool build (Show CD key, traces).

## The plan

1. **Bring the download across** with [KEEP-THE-DOWNLOAD.md](KEEP-THE-DOWNLOAD.md), using `app.gamenative` in step 5. Open the official app: GTA V Enhanced should show as installed.
2. **First choice for the settings: GameNative's known config.** GameNative's public results rate GTA V Enhanced **Works on the Galaxy Z Fold7**: 77 of 126 sessions playable, median 58 fps (other owners' phones, official app, 180 days to 8 Dec 2026). A new container in the official app takes the server's known config for the GPU by itself. On the existing container: the game's menu › **Use known config** (it says whether it "works on your GPU"). Then check only that Edit container › Graphics › VKD3D Feature Level is not 12_1 or 12_2, and that the FPS limiter is 30. If no known config is offered, use the list below.
3. **Otherwise carry the settings:** in GameNative F7, the game's menu › **Export config** (save to Download). In the official app, the game's menu › **Import config**. Then check by hand (the game's menu › **Edit container**):
   - General: Wine `proton-11.0-2-arm64ec-7014`; Screen Size 1280x720; **Launch Steam Client** on, **Steam Type** **Headless**; Exec Arguments `-nobattleye`.
   - Graphics: Graphics Driver Wrapper, version Turnip Gen8 V30; **Display Server Gamescope** (the probe passed here on the app's default; X11 was only for the F7 app); DX Wrapper VKD3D, VKD3D 3.1, Feature Level 12_0.
   - Emulation: FEXCore Preset Intermediate.
   - Environment: no `WINEDLLOVERRIDES`, no `STEAMHOST_LAUNCH_PARAMS`.
4. Developer options › **Disable child process restrictions** on. Start cool.
5. **Play**, following `kit/wine/ENHANCED.md` step 5 and its stop rules.

## What we expect, and why

- **Graphics start:** likely. The probe reached 12_0 and shader model 6.6 in this app on this set-up (chain D8.27). Not shown: `d3d12core.dll` loading before the first device.
- **Sign-in and licence:** open. GameNative's stand-in has never started Enhanced (chain D8.48). Legacy's refusal came from the copy's missing key; Enhanced has no key entry, so it should need none (chain C8.4, untested).
- **If the stand-in fails:** Rockstar's own launcher, in the same app: one Play with `STEAMHOST_LAUNCH_PARAMS=-nobattleye`, then the long line in `kit/wine/ENHANCED.md`. It ran on Wine 7013 on 1 Dec.
- **If it stops with a DirectX 12 or shader error:** delete the `VKD3D_SHADER_MODEL` line (Edit container › Environment) and start once more.

## A point for the owner to decide

Every F7 APK built from GameNative's repository carries three of its proprietary files unchanged (`libsteambootstrap.so`, `libkgslshim.so`, `redirect.tzst`), and our builds are published on a public ref. The notices grant no right to pass those on. Building for your own phone is one thing; publishing is another. Choices: keep the F7 APKs off the public ref, or build them without those files (the notices say how; games would then not start in the F7 app on Android 15 and later, which fits its use as a tool build).
