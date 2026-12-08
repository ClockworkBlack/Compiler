# Applying GTA V's settings to an existing container (8 Dec 2026)

Staged, not in the chain.

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX1 | GameNative returns an existing container untouched (`ContainerUtils.getOrCreateContainer`), so patch 0009's GTA V defaults reached new containers only. | [doc] | GameNative `c1dc119`, `ContainerUtils.kt` | Link 16 (D16.34) |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX2 | Patch 0010 applies the list once to an existing GTA V container (extra `f7GtaDefaultsV1`) and logs the old values, so the ~105 GB download stays. For Enhanced it also drops `VKD3D_SHADER_MODEL`, sets X11 and `-nobattleye`. Built in CI, not run on the phone. | GX1, D8.27, OD4 | Links 16, 17 (S15.15) |

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| GX3 | Does Enhanced start in the F7 app with the migrated container (X11, no shader-model line)? | Open the game once; send `Download/F7/launch-trace.txt` | The owner's run | Whether the F7 app can play, or only the official app |

## Signing (8 Dec 2026)

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX4 | Build 19's APK signer certificate is "Android Debug", dated at the build (SHA-256 `1b2b0b62…`), not the repository keystore's (`cae54be4…`), although the log said it used that keystore. So builds 17–19 each have their own key and none installs over another. Fix: Gradle init script pins the debug signing config; a workflow step compares the APK's signer to the keystore. | [F7] | APK signing block read 8 Dec 2026; run 48174621033 log | Link 16 (D16.38) |

## Gaps before Enhanced's first start in the F7 app (8 Dec 2026)

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| GX5 | With Launch Steam Client on, Steam Type Normal and Bionic Steam off, GameNative starts a Steam game as `steam.exe -silent … -applaunch ID`: Valve's client starts the game. That is the route of open item 7, refused on 2–3 Dec in the official app; patch 0005 is meant to clear it and has not run. With Bionic Steam on, the game's own executable starts directly. | [doc] | GameNative `c1dc119`, `XServerScreen.kt` `getWineStartCommand` | Link 16, link 8 (O9.4) |
| GX6 | The modern build has no all-files permission, so *Write to external storage* resolves to `Android/data/<package>/files`; *Move to external* moves a game there file by file, and an installed game is found again by its download-complete marker in any install root. | [doc] | GameNative `c1dc119`: `StorageUtils.kt` (`preferredInstallRoot`, `moveDirectory`), `SteamService.kt` (`getAppDirPath`, `isAppInstalled`), the manifests | Link 16 |

| ID | What follows | From | Belongs to |
|---|---|---|---|
| GX7 | Enhanced's first start is not assured in the F7 app: its DirectX 12 probe failed there (OD4, untraced), its Steam route is unproven (GX5), and X11 is a guess. The official app has the passed probe and a working launcher. A download can be carried across with GX6 and adb (kit/gamenative/KEEP-THE-DOWNLOAD.md), untested. | GX5, GX6, OD4, D8.27 | Links 9, 16 (C16.4) |
