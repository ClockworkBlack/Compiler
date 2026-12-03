# Sources

Read between 1 and 2 December 2026 unless a date says otherwise. Where a URL was not kept during the research, the entry names the site, the page and its date so it can be found again; those entries are marked "(URL not kept)".

## The phone's own data, in this repository

- `research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log`: line 47 (driver, Vulkan 1.3.284, compiler E031.47.18.30), line 53 (SM-F966U1, Android 16, SDK 36), line 163 (Vulkan device features), line 172 (ADPF features).
- `kit/wine/results/2026-12-02-d3d12-probe-1.txt`: the DirectX 12 probe (CPU named "Oryon-1", 15,102 MB, ray tracing tier 0).
- `research/12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md`: driver versions per One UI release, FauxVkDB extension lists.

## Samsung

- SM-F966U1 software update page (18 builds): https://doc.samsungmobile.com/SM-F966U1/034668250801/eng.html
- SM-F966N (Korea) software update page, F966NKSUCCZIH dated 28 Sep 2026 (URL not kept).
- Samsung US support, Galaxy Z Fold7 cover and main screen tips: https://www.samsung.com/us/support/answer/ANS10006882/
- Samsung US troubleshooting, Continue apps on cover screen after Android 16 (29 Jan 2026): https://www.samsung.com/us/support/troubleshoot/TSG10010026/
- Samsung Japan, continuing apps when folded (3 Feb 2026, checked on a Galaxy Z Fold7): https://www.samsung.com/jp/support/mobile-devices/how-can-i-set-the-app-so-that-it-can-continue-to-be-used-when-folded/
- Samsung Mobile Press, One UI 9 beta expansion (1 Sep 2026): https://samsungmobilepress.com/articles/one-ui-9-beta-expansion-galaxy-devices
- Samsung Developers, Remote Test Lab: https://developer.samsung.com/remote-test-lab
- Samsung Developers, Galaxy Performance SDK, `CustomParams`: https://developer.samsung.com/galaxy-performance/api-reference/com/samsung/sdk/sperf/CustomParams.html
- Samsung Newsroom, Galaxy Z Fold7 specifications, July 2025 (URL not kept).
- Samsung, update policy for this generation: seven OS upgrades and seven years of security updates (URL not kept; as the first draft read it).
- Samsung open source portal: https://opensource.samsung.com (HTTP 520 on 2 Dec 2026).

## Firmware trackers and device databases

- samdb, SM-F966U1 (builds, binaries, the Odin rule, the build-string guide): https://samdb.org/model/SM-F966U1
- SamMobile firmware lists for the SM-F966U: https://www.sammobile.com/samsung/galaxy-z-fold-7/firmware/SM-F966U/ATT , https://www.sammobile.com/samsung/galaxy-z-fold-7/firmware/SM-F966U/VZW/ , https://www.sammobile.com/samsung/galaxy-z-fold-7/firmware/SM-F966U/TMB
- samfrew firmware pages for SM-F966U F966USQS6AYKF, F966USQU9BZDN, F966USQUABZF1, F966USQSECZK2 and SM-F966U1 F966U1UES7AZA1: kernel strings, build IDs, "Vendor base: Android 15", "Apps: 64-bit only", security support to 31 Jul 2032 (URLs not kept).
- DeviceInfoHW database: SM-F966B on F966BXXS2AYGG and F966BXXS5AYJ3, and an SM-F966U1 (item 120938): CPU, GPU and driver strings, Wi-Fi "kiwi" (URL not kept).
- Geekbench 6, SM-F966U1, 28 Jul 2025: https://browser.geekbench.com/v6/cpu/13070150
- BAYTON system app database: https://sysapps.bayton.org/packages/com.samsung.gamedriver.sm8750 and https://sysapps.bayton.org/packages/com.qualcomm.qti.gpudrivers.sun.api35
- FauxVkDB, Adreno 830: https://fauxvkdb.canonspike.com/gpu/5143-44050001/d2a62324160c6858 and https://fauxvkdb.canonspike.com/compare/5143-44050001/d2a62324160c6858/331feb137e558fbf
- XDA Forums, SM-F966U `getprop` dump, One UI 8.0, F966USQS8AZB6, March 2026 (URL not kept). Only generic properties were used.
- XDA Forums, service codes on an SM-S938U1, February 2025 (URL not kept).
- GitHub, Root-My-Galaxy-Payloads issue #224, SM-F966W AP contents (URL not kept).

## News and community reports

- 9to5Google, One UI 8 removes bootloader unlock (26 Jul 2025): https://9to5google.com/2025/07/26/samsung-galaxy-one-ui-8-bootloader-unlock/
- Android Authority, bootloader unlocking disabled on all phones (27 Jul 2025): https://www.androidauthority.com/samsung-bootloader-unlocking-disabled-on-all-phones-3581366/
- GSMArena, Samsung restricts bootloader unlocking on One UI 8 (28 Jul 2025): https://www.gsmarena.com/samsung_restricts_bootloader_unlocking_on_one_ui_8_devices-news-68788.php
- Android Authority, Galaxy XR bootloader unlocking (24 Oct 2025): https://www.androidauthority.com/samsung-galaxy-xr-bootloader-unlocking-3609841/
- SamMobile, Galaxy XR bootloader unlock (26 Oct 2025): https://www.sammobile.com/news/galaxy-xr-bootloader-unlock-is-possible-at-least-for-now/
- 9to5Google, recovery menu tools removed (27 Feb 2026): https://9to5google.com/2026/02/27/samsung-galaxy-update-android-recovery-menu-removed/
- Samsung Community, Android Recovery after the February patch (Mar 2026): https://r2.community.samsung.com/t5/Galaxy-S/Android-Recovery/td-p/21699155
- Sammy Fans, the recovery change on the Fold 7 (Feb 2026) and Fold 7 seamless updates (2 Aug 2025) (URLs not kept).
- Android Police, the Galaxy S25 uses virtual A/B (Jan 2025) (URL not kept).
- Android Authority, One UI 9 beta for the Galaxy Z Fold 7 (1 Sep 2026): https://www.androidauthority.com/one-ui-9-beta-galaxy-z-fold-7-3705578/
- SamMobile, first One UI 9 beta for the Galaxy Z Fold 7 (2 Sep 2026): https://www.sammobile.com/?p=16675649
- Android Authority, Google Play system updates on Galaxy phones (18 Feb and 5 Jun 2026); Pixel 11 makes ANGLE the default (28 Sep 2026) (URLs not kept).
- SammyGuru and Sammy Fans, the November 2026 Google Play system update on Galaxy phones (2 Dec 2026) (URLs not kept).
- SamMobile, RAM Plus is zram only (Apr 2025); 9to5Google, SamMobile and Android Authority on the 8 Elite's caches; Notebookcheck on its system-level cache (URLs not kept).
- MakeUseOf, Auto Blocker and dialer codes (Jul 2026) (URL not kept).
- SamMobile, Samsung GameDriver for the Galaxy S20 and Note20 (11 Dec 2020): https://sammobile.com/news/samsung-gamedriver-released-galaxy-s20-note-20
- 9to5Google, Samsung GameDriver app (11 Dec 2020): https://9to5google.com/2020/12/11/samsung-gamedriver-app-launches-to-boost-gaming-performance-on-select-galaxy-devices/
- APKMirror, Samsung SM8350 GameDriver (placeholder sizes of 0.01–0.02 MB): https://www.apkmirror.com/apk/samsung-electronics-co-ltd/samsung-sm8350-gamedriver/

## Source code

- Galaxy S25+ kernel, a third-party mirror of Samsung's release, one commit (72b1dfe, 20 Sep 2026): https://github.com/GoRhanHee/android_kernel_samsung_sm8750_pa2q . *Corrected 3 Dec 2026 (the mirror's history, read with git; chain D10.49):* fourteen commits. `aa4ef59` (19 Sep 2026, "Import S936NKSU5BYI3 Kernel Source") is Samsung's release; the uploader's thirteen commits after it, up to `72b1dfe`, leave four files changed: the build workflow, `build.sh`, a new `gorhanhee_defconfig` and `gki_sec_defconfig`, where they switch Samsung's kernel protections off ([01](01-firmware.md), 1.4); `kernel_platform/common/BUILD.bazel` is changed and changed back. Every other file listed here is Samsung's at either commit; read `gki_sec_defconfig` at `aa4ef59`. Files read: `build.config.constants`, `build_kernel_GKI.sh`, `kernel_platform/common/arch/arm64/Kconfig`, `kernel_platform/common/arch/arm64/configs/gki_defconfig`, `sun_perf.config`, `sun_sec.config`, `gki_sec_defconfig`, `vendor/qcom/opensource/graphics-devicetree/gpu/sun-v2-gpu.dtsi` and `sun-v2-gpu-pwrlevels.dtsi`.
- Galaxy S25 kernels, two more third-party mirrors of Samsung's releases (read 3 Dec 2026; chain D10.49, D10.50): the SM-S931B release at `f51ca7b`, https://github.com/ravindu644/-android_kernel_sm_s931b (`gki_sec_defconfig`; `kernel_platform/msm-kernel/arch/arm64/configs/oem/sun_sec.config` lines 42 and 73), and the GitHub mirror `android_kernel_samsung_pa1q`, branch `ORSC`, at `f43746f` (`oem/sun_sec.config` lines 42 and 73).
- Linux, SM8750 device tree: https://github.com/torvalds/linux/blob/master/arch/arm64/boot/dts/qcom/sm8750.dtsi
- LineageOS, OnePlus 13 (SM8750) vendor file list, branch `lineage-23.1` (b9dceb7): https://github.com/LineageOS/android_device_oneplus_sm8750-common/blob/lineage-23.1/proprietary-files.txt
- AOSP, updatable drivers: https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/java/android/os/GraphicsEnvironment.java , https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/libs/graphicsenv/GraphicsEnv.cpp , https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/java/android/provider/Settings.java
- AOSP, EGL loader: https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/opengl/libs/EGL/Loader.cpp
- AOSP, app SELinux policy: https://android.googlesource.com/platform/system/sepolicy/+/refs/heads/main/private/app.te
- Bionic, app seccomp lists: https://android.googlesource.com/platform/bionic/+/refs/heads/main/libc/SECCOMP_BLOCKLIST_APP.TXT , https://android.googlesource.com/platform/bionic/+/refs/heads/main/libc/SECCOMP_ALLOWLIST_APP.TXT , https://android.googlesource.com/platform/bionic/+/refs/heads/main/libc/SYSCALLS.TXT
- AOSP, device state shell command: https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/services/core/java/com/android/server/devicestate/DeviceStateManagerShellCommand.java
- AOSP, platform Clang versions: https://android.googlesource.com/platform/build/soong/+/refs/heads/android16-release/cc/config/global.go and the same file on `android17-release`.
- AOSP, ART's arm64 CPU variants: https://android.googlesource.com/platform/art/+/refs/heads/main/runtime/arch/arm64/instruction_set_features_arm64.cc
- AOSP toybox, `getconf`: https://android.googlesource.com/platform/external/toybox/+/refs/heads/main/toys/posix/getconf.c
- LLVM, `oryon-1`: https://github.com/llvm/llvm-project/commit/6b9753a0 and https://github.com/llvm/llvm-project/pull/91022
- Android NDK changelogs: https://github.com/android/ndk/wiki/Changelog-r28 , https://github.com/android/ndk/wiki/Changelog-r29 , https://github.com/android/ndk/wiki/Changelog-r30
- Android NDK releases (read 3 Dec 2026; chain D10.52, D10.53): the NDK wiki's `Home.md` and `Unsupported-Downloads.md`, and its commit `1ffc0f5` of 8 Sep 2026 that moved r29 and r27d to the unsupported list: https://github.com/android/ndk/wiki ; tag `r30` of https://github.com/android/ndk ; AOSP's Clang prebuilts, branch `ndk-r28-release` and tags `ndk-r29` and `ndk-r30` (`clang_source_info.md`, `AndroidVersion.txt`): https://android.googlesource.com/platform/prebuilts/clang/host/linux-x86/
- Mesa merge request 46551: https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/46551
- Banners-Turnip releases (v27.0.0-20261202): https://github.com/The412Banner/Banners-Turnip/releases
- whitebelyash, A8xx Turnip builds: https://github.com/whitebelyash/AdrenoToolsDrivers/releases
- StevenMXZ, Turnip and Qualcomm driver packages: https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases
- FEX issue #4484: https://github.com/FEX-Emu/FEX/issues/4484 ; FEX-2404 release notes: https://fex-emu.com/FEX-2404/
- Qualcomm, "Adreno GPU on Mobile: Best Practices" (Snapdragon Game Developer Guide), its markdown source (URL not kept).
- Qualcomm, Snapdragon 8 Elite product brief and product page (URLs not kept).

## Documentation

- Configure ART (updated 9 Oct 2026): https://source.android.com/docs/core/runtime/configure
- Verified boot: https://source.android.com/docs/security/features/verifiedboot
- Generic Kernel Image: https://source.android.com/docs/core/architecture/kernel/generic-kernel-image
- 16 KB page sizes: https://developer.android.com/guide/practices/page-sizes
- Play's target API requirements: https://support.google.com/googleplay/android-developer/answer/11926878
- Android Gradle plugin release notes: https://developer.android.com/build/releases/gradle-plugin
- Installing Android Studio (ChromeOS): https://developer.android.com/studio/install
- adb over Wi-Fi: https://developer.android.com/tools/adb
