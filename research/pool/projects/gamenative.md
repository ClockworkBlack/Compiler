# GameNative

<!-- Written by kit/pool (python -m sourcepool). Edits here are overwritten; change research/pool/registry/ instead. -->

[doc] GitHub · https://github.com/utkarshdalal/GameNative · checked daily · followed because in the registry

**Why it matters:** The kit's four GameNative patches apply to master c1dc119: rebase them and rebuild GameNative F7. Read the notes for the FPS limiter, the adaptive cap, power control, the Samsung SDK and anything about Activation Required (STATE open item 3, open item 4).

**On a new release (kit/watch):** check the notes for PR #2520 (Android 17), then re-run the GTA V bench and re-apply kit/gamenative patches

**What the research learned:**
- The GitHub Standard APK targets SDK 28, so the Samsung SDK declaration (kit patch 0002) matters only for the Play build (FPS 02, 04).
- On a Fold 7 power control and the adaptive cap start switched off; Samsung phones get no pinning or per-cluster tuning (FPS 04).
- Signed builds of master are posted to the project's Discord, not to GitHub.
- Forks cited for their findings (niceandeevee PRs #25 and #54, JuliusPinsker's release) are other projects, not release channels for GameNative.

Not read yet: it is read on the next run that has time for it.

**Pull requests and issues it will follow:** #1322, #1911, #1912, #2099, #2126, #2132, #2157, #2170, #2220, #2223, #2248, #2252, #2289, #2296, #2327, #2336, #2343, #2356, #2363, #2454, #2484, #2491, #2519, #2520, #2538, #2548, #2550, #2552

**Code the research quotes from it:** `.github/workflows/app-release-signed.yml` on master, `app/build.gradle.kts` on master, `app/src/main/AndroidManifest.xml` on master, `app/src/main/java/app/gamenative/PrefManager.kt` on master, `app/src/main/java/app/gamenative/display/GameNativeDrm.kt` on master, `app/src/main/java/app/gamenative/powercontrol/AdaptiveFpsCapController.kt` on master, `app/src/main/java/app/gamenative/powercontrol/PowerManager.kt` on master, `app/src/main/java/app/gamenative/powercontrol/autotuning/AdaptiveFpsCap.kt` on master, `app/src/main/java/app/gamenative/powercontrol/autotuning/DeviceGate.kt` on master, `app/src/main/java/app/gamenative/powercontrol/drivers/PerformanceDriver.kt` on master, `app/src/main/java/app/gamenative/powercontrol/drivers/SamsungPerformanceDriver.kt` on master, `app/src/main/java/app/gamenative/service/rockstar/RockstarHelperDeployment.kt` on master, `app/src/main/java/app/gamenative/ui/screen/xserver/XServerScreen.kt` on master, `app/src/main/java/app/gamenative/utils/BestConfigService.kt` on master, `app/src/main/java/app/gamenative/utils/ContainerUtils.kt` on master, `app/src/main/java/app/gamenative/utils/LsfgQuickMenuHelper.kt` on master, `app/src/main/java/app/gamenative/utils/LsfgVkManager.kt` on master, `app/src/main/java/app/gamenative/utils/SessionReport.kt` on master, `app/src/main/java/com/winlator/container/Container.java` on master, `app/src/main/java/com/winlator/core/DXVKHelper.java` on master, `app/src/main/java/com/winlator/core/DefaultVersion.java` on master, `app/src/main/java/com/winlator/core/GPUInformation.java` on master, `app/src/main/java/com/winlator/fexcore/FEXCorePresetManager.java` on master, `app/src/main/java/com/winlator/widget/FrameRating.java` on master, `app/src/main/java/com/winlator/xenvironment/components/BionicProgramLauncherComponent.java` on master, `app/src/main/java/com/winlator/xserver/extensions/PresentExtension.java` on master, `app/src/main/res/values/strings.xml` on master, `manifest.json` on master
