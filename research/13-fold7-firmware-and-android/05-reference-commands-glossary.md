# 05 Reference: commands and glossary

> *Corrected 3 Dec 2026:* 4 statements below were overturned by later work; each is marked where it stands.

## 5.1 No-root adb commands

★ = run once and record the result in the repository. The "expected" column says what the owner's phone should show and where that expectation comes from; a different answer on the phone wins. "Property dump" is the `getprop` output of an SM-F966U (the carrier model) on One UI 8.0; the unlocked SM-F966U1 runs the same software apart from its region and carrier settings [inferred].

**Privacy first.** Never commit a full `getprop` listing or a `bugreport`: they hold serial numbers and other identifiers. Record only the lines below.

| Layer | Command | Expected on the owner's phone |
|---|---|---|
| Build ★ | `adb shell getprop ro.build.display.id` | `BP2A.250605.031.A3.F966U1UES…` (an SM-F966U on One UI 8.0 shows `BP2A.250605.031.A3.F966USQS8AZB6`) [F7-other: property dump] |
| Build ID ★ | `getprop ro.build.id; getprop ro.build.version.incremental` | `BP2A.250605.031.A3` / `F966U1UES…` (One UI 8.5 is `BP4A.251205.006`, One UI 9 `CP2A.260605.016`) [F7-other: property dump; report: samfrew] |
| Binary ★ | `getprop ro.boot.rp` | a number from 2 to 9 [F7-other: property dump, where it matched the build string]. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* expect 5: `f7 doctor` read the build F966U1UES5AYJ3 on 2 Dec, which carries binary 5 [F7]; `ro.boot.rp` itself was not read |
| Boot loader ★ | `getprop ro.bootloader` | the BL build string, `F966U1UES…` |
| Baseband ★ | `getprop gsm.version.baseband` | the CP build string |
| One UI ★ | `getprop ro.build.version.oneui` | `80000` (One UI 8.0) [F7-other: property dump] |
| Patch, SDK ★ | `getprop ro.build.version.security_patch; getprop ro.build.version.sdk` | a 2025 or 2026 date / `36` [F7: the 1 December log] |
| Codenames ★ | `getprop ro.product.board; getprop ro.product.device; getprop ro.board.platform` | `sun` / `q7q` / `sun` [F7-other: property dump] |
| System image ★ | `getprop ro.build.product` | `qssi_64` [F7-other: property dump] |
| Vendor ★ | `getprop ro.vendor.api_level; getprop ro.board.api_level; getprop ro.vendor.build.version.release` | `202404` / `202404` / `15` [F7-other: property dump]. Not "35", as the first draft had it |
| A/B ★ | `getprop ro.build.ab_update; getprop ro.boot.slot_suffix; getprop ro.virtual_ab.enabled` | `true` / `_a` or `_b` [F7-other: property dump] / `true` [inferred] |
| Lock state ★ | `getprop ro.boot.verifiedbootstate; getprop ro.boot.flash.locked; getprop ro.boot.other.locked; getprop ro.boot.warranty_bit` | `green` / `1` / `1` / `0` [F7-other: property dump] |
| Hypervisor | `getprop ro.boot.hypervisor.protected_vm.supported; ls -l /dev/gunyah` | `true` [F7-other: property dump]; the device node is probably hidden from the shell [inferred] |
| Kernel ★ | `adb shell uname -r` | `6.6.57-android15-8-…-4k` [report: samfrew] |
| Page size ★ | `adb shell getconf PAGE_SIZE` (`PAGESIZE` also works) | `4096` [F7-other: property dump] |
| CPU ★ | `adb shell cat /proc/cpuinfo` | `CPU implementer : 0x51`, `CPU part : 0x001`, and the `Features` line (open question 4) [F7-other: Geekbench] |
| CPU clusters | `adb shell ls /sys/devices/system/cpu/cpufreq` | `policy0 policy6` [8E: upstream device tree; inferred]. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* read on 2 Dec by `f7 doctor`: policy0 = cpu0–5 up to 3,532 MHz, policy6 = cpu6–7 up to 4,473 MHz [F7] |
| GPU driver ★ | `adb shell dumpsys SurfaceFlinger \| grep -i GLES` | `Qualcomm, Adreno (TM) 830, OpenGL ES 3.2 V@0800.39 …` [F7-other: W12, other owners' Fold 7 logs] |
| Vulkan ★ | `adb shell cmd gpu vkjson` | `apiVersion` 1.3.284, driver version 0x80320027 [F7: the 1 December log] |
| Driver packages ★ | `getprop ro.gfx.driver.0; getprop ro.gfx.driver.1` and `adb shell pm list packages -f \| grep -i -e gamedriver -e gpudrivers` | `com.samsung.gamedriver.sm8750` / `com.qualcomm.qti.gpudrivers.sun.api35` [F7-other: property dump]; paths for both (open question 16) |
| Driver choice | `adb shell dumpsys gpu --gpudriverinfo`; `adb shell settings get global updatable_driver_all_apps` | the system driver; `null` or `0` |
| EGL ★ | `getprop ro.hardware.egl; getprop persist.graphics.egl` | `adreno` / empty (so system GLES is Qualcomm's, not ANGLE) [F7-other: property dump] |
| GPU clocks | `adb shell cat /sys/class/kgsl/kgsl-3d0/gpuclk /sys/class/kgsl/kgsl-3d0/max_gpuclk` | Hz. An app can read them on this phone [F7: Banana Native, 1 Dec]; whether adb's shell can is open question 13. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* it cannot read `gpuclk` on this firmware (`f7 doctor`, 2 Dec) [F7]; `max_gpuclk` was not tried |
| ART ★ | `adb shell pm list packages --apex-only --show-versioncode` | `com.google.android.art` with its version code (changes monthly) |
| ART settings | `getprop dalvik.vm.isa.arm64.variant` | `oryon` [F7-other: property dump] |
| Play system update ★ | Settings › About phone › Software information › Google Play system update | a date |
| Display | `adb shell dumpsys display \| grep -i -e mode -e refresh` | modes for both panels, 1–120 Hz [vendor] |
| Fold state | `adb shell cmd device_state print-states` and `print-state` | the list of states (open question 11) |
| Memory | `adb shell cat /proc/meminfo; adb shell cat /proc/swaps` | `MemTotal` about 15,466,000 kB [F7]; a `zram` swap device (RAM Plus) |
| SELinux ★ | `adb shell getenforce` | `Enforcing` |
| Perfetto | `adb shell perfetto --query` | the data sources; look for `gpu.counters` and `gpu.renderstages` |
| Apps | `adb shell pm list packages -f \| grep -i -e gamenative -e nxnative -e banana -e dolphin` | the APK paths |

## 5.2 Glossary

- **ABL:** the Android boot loader, the last boot stage; checks the boot images.
- **AIDL / HIDL:** interface languages for HALs (AIDL is current, HIDL frozen).
- **ANGLE:** Google's OpenGL ES on top of Vulkan. Not the Fold 7's system GLES.
- **AOT / JIT:** compiling ahead of time / while running.
- **APEX / Mainline:** system modules Google updates through Google Play system updates.
- **ART:** the Android Runtime, which runs apps' DEX code.
- **AVB:** Android Verified Boot, the signature and hash checks of the OS.
- **Binary (RP SWREV):** Samsung's anti-rollback level, the fifth character from the end of a build number; `getprop ro.boot.rp`.
- **BSP:** Board Support Package, Qualcomm's vendor code.
- **CSC:** Samsung's region and carrier settings package.
- **DEFEX, RKP, KDP, UH, FIVE, PROCA:** Samsung kernel protections. Compiled out in the same-chip S25+ kernel config. *Corrected 3 Dec 2026 (Samsung's `gki_sec_defconfig` at the S25+ mirror's import commit `aa4ef59` and in the S25 SM-S931B release; chain D10.49, O10.9; [01](01-firmware.md), 1.4):* built in: Samsung's own config sets all six to `y`, with GAF and `CRYPTO_SKC_FIPS`; the mirror's uploader switched them off later. On the Fold 7 [inferred].
- **DSMS, KNOX_NCM, Kumiho:** Samsung kernel features that the S25+ config keeps on (event reporting, network monitoring, and a further Samsung security module).
- **DSP (aDSP, cDSP):** audio and compute co-processors.
- **eFuse:** one-time bits (the warranty bit, the anti-rollback level).
- **FOTA / FUS:** Samsung's over-the-air and firmware update servers.
- **GKI / KMI:** Google's Generic Kernel Image; the Kernel Module Interface it promises to modules (`android15-8` here).
- **GMEM:** the Adreno's on-chip tile memory (12 MB on the Adreno 830).
- **GMU / SQE / zap shader:** the GPU's power controller, its command-processor microcode, and its secure-mode shader.
- **Gunyah:** Qualcomm's hypervisor.
- **HAL / HWC:** Hardware Abstraction Layer / Hardware Composer.
- **KGSL:** Qualcomm's kernel GPU driver (`/dev/kgsl-3d0`).
- **Kleaf:** Google's Bazel-based kernel build.
- **LMKD:** the low-memory killer daemon.
- **LRZ:** Low-Resolution Z, the Adreno's early depth rejection.
- **LSE / LRCPC:** Arm atomic instructions / acquire-release loads that FEX uses for x86 memory order.
- **LTPO:** display technology that can drop the refresh rate as low as 1 Hz.
- **NDK:** the Native Development Kit.
- **PBL:** the Primary Boot Loader in the chip's ROM.
- **Protected VM / pvmfw:** Android virtual machines that Android itself cannot inspect; pvmfw is their firmware partition.
- **QSSI:** Qualcomm's single system image target, which Samsung's system image is built from.
- **QTEE / TrustZone:** Qualcomm's secure world.
- **SELinux / seccomp:** mandatory access control / the system-call filter.
- **SSRM / GOS:** Samsung's heat and performance manager / Game Optimizing Service.
- **TSO:** x86's "total store order" memory model.
- **UBWC:** Universal Bandwidth Compression.
- **Updatable driver:** a GPU driver shipped as an app package (`ro.gfx.driver.0` production, `.1` pre-release) instead of in firmware.
- **Vendor API level:** the frozen interface between Android and the vendor side; 202404 is Android 15's.
- **VINTF:** the vendor interface manifest.
- **Virtual A/B:** seamless updates using snapshots instead of a second full copy.
- **W^X:** memory may be writable or executable, not both at once.
- **WALT:** Qualcomm's Window-Assisted Load Tracking scheduler extension.
- **XBL:** the eXtensible Boot Loader, Qualcomm's second stage.
- **zram (RAM Plus):** compressed swap in RAM; the kernel can also write it back to storage.
