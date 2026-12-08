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
