# 06 Open questions, answered

> *Corrected 3 Dec 2026:* 6 statements below were overturned by later work; each is marked where it stands.

The first draft ended with 15 questions for the phone. Sources and the phone's own log of 1 December now answer seven of them fully and six in part; two still need only the phone or a Samsung account. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* eight fully and five in part, since `f7 doctor` (2 Dec) answered question 1. Four new questions came out of the checks (16–19). Each entry gives the answer now, its label, and the command that settles what is left. The draft's other unconfirmed points, deductions and leads are answered claim by claim in [07-verification-ledger.md](07-verification-ledger.md).

| # | Question | Status |
|---|---|---|
| 1 | Exact firmware and One UI version | Partly answered. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* answered by `f7 doctor` on 2 Dec (see 1) |
| 2 | Virtual A/B | Partly answered |
| 3 | Kernel string and page size | Answered (from the firmware) |
| 4 | CPU features | Answered (for the chip) |
| 5 | Vulkan version of driver 512.800.39 | **Answered (from the phone's log)** |
| 6 | Is ANGLE the system GLES? | Answered (from a Fold 7's properties) |
| 7 | Shader compiler library names | Partly answered |
| 8 | Mainline and ART versions | Phone only |
| 9 | Service codes on the US unlocked model | Partly answered |
| 10 | The hypervisor | Answered (from source and properties) |
| 11 | Device states | Partly answered |
| 12 | The cover panel's refresh range | Answered (from Samsung's specification) |
| 13 | KGSL files readable without root | Partly answered |
| 14 | A One UI 9 Fold7 on Remote Test Lab | Not confirmed |
| 15 | "Samsung Performance SDK" | **Answered** |
| 16 | The updatable driver packages | New; phone only |
| 17 | Perfetto GPU counters | New; phone only |
| 18 | RAM Plus: RAM only, or also storage? | New; phone only |
| 19 | Which recovery menu the phone has | New; answered by the build number |

## The answers

**1. Exact firmware and One UI version.** One UI 8.0 on Android 16: the log says Android 16 (SDK 36) [F7], and its driver (build 4316f069ec of 25 April 2025) is the launch driver that SM-F966B phones on F966BXXS2AYGG and F966BXXS5AYJ3, and an SM-F966U1, report too [F7-other: DeviceInfoHW]. On the SM-F966U1 that means one of the ten One UI 8.0 builds, **UES2AYGG to UES9AZC8, binary 2 to 9** ([01-firmware.md](01-firmware.md), 1.7) [inferred]. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* read on 2 Dec: `f7 doctor` found F966U1UES5AYJ3 (build BP2A.250605.031.A3), One UI 8.0 on Android 16, binary 5 [F7]. *Phone:* `adb shell getprop ro.build.display.id` and `adb shell getprop ro.boot.rp`, or Settings › About phone › Software information › Build number.

**2. Virtual A/B.** A/B is confirmed: a Fold 7's properties show `ro.build.ab_update=true`, dynamic partitions and an active `_b` slot [F7-other: SM-F966U property dump], and its updates have installed in the background since the first one [report]. The *virtual* kind is very likely (the Galaxy S25 uses it) [inferred]. *Phone:* `adb shell getprop ro.virtual_ab.enabled` (expect `true`).

**3. Kernel string and page size.** **6.6.57-android15-8-…-4k**, built from Google's android15-6.6 kernel, with **4 KB pages**: firmware trackers read it from the One UI 8.0 firmware [report: samfrew], and a Fold 7 reports `ro.boot.hardware.cpu.pagesize=4096` [F7-other: property dump]. One UI 8.5 would bring 6.6.98 and One UI 9 6.6.127, the same branch and page size [report]. *Phone, to confirm:* `adb shell uname -r` and `adb shell getconf PAGE_SIZE`.

**4. CPU features (LRCPC3, SHA3, SHA512, MTE, SVE).** For the chip, answered: SHA3, SHA512, LRCPC, LRCPC2 and LSE2 are present; **LRCPC3, SVE, SVE2, SME and MTE are absent**. That is hrw's `arm-socs-table` entry for SM8750, built from submitted `/proc/cpuinfo`, which report 03 (B5) already used [8E]; LLVM's `oryon-1` model agrees [doc], and first-generation Oryon reports the same set [other]. A Fold 7's Geekbench entry adds NEON, AES, SHA1, SHA2, FP16, DotProd and I8MM, and the CPU identity Qualcomm part 0x001, r3p4 [F7-other: Geekbench]. The full list is in [04-coding-for-it.md](04-coding-for-it.md), 4.2. *Phone, to confirm:* `adb shell grep -m1 Features /proc/cpuinfo`.

**5. Vulkan version of driver 512.800.39: 1.3.284.** Banana Native's log of 1 December on the owner's phone reads "Adreno (TM) 830, Vulkan 1.3.284 … version 0x80320027" (0x80320027 is 512.800.39) [F7: `research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log`, lines 47 and 163]. Every stock Adreno 830 driver through June 2026 reports the same [8E: FauxVkDB, other Adreno 830 phones]; [F7-other: FauxVkDB, another owner's SM-F966U]. Nothing left to check.

**6. ANGLE as system GLES? No.** `ro.hardware.egl=adreno` with `persist.graphics.egl` empty, and Android's EGL loader reads those two in that order, so system GLES is Qualcomm's driver [F7-other: property dump; doc: AOSP `Loader.cpp`]. The draft's `ro.gfx.angle.supported` is not an Android property. Android 17 lets an app *ask* for ANGLE with the manifest meta-data `com.android.graphics.driver.prefer_angle` [doc]. *Phone, to confirm:* `adb shell getprop ro.hardware.egl`. For Dolphin: its GLES back end runs on Qualcomm's GLES driver.

**7. Shader compiler library names.** On a same-chip phone (OnePlus 13) the compilers are `libllvm-qcom.so`, `libllvm-glnext.so` and `libllvm-qgl.so`, beside `vulkan.adreno.so` in `vendor/lib64/hw/` and the GLES driver in `vendor/lib64/egl/` [8E: LineageOS's OnePlus 13 file list]. The owner's compiler version is **E031.47.18.30** [F7: the 1 December log]. *Phone:* `adb shell ls /vendor/lib64/hw /vendor/lib64/egl` and `adb shell ls /vendor/lib64 | grep -i -e llvm -e adreno -e gsl`.

**8. Mainline and ART versions.** They change every month (Google Play system updates resumed on Galaxy phones in February 2026, and the October and November 2026 updates have reached them [report]), so only the phone can answer, and only for that day. *Phone:* `adb shell pm list packages --apex-only --show-versioncode`, and Settings › About phone › Software information › Google Play system update.

**9. Service codes on the US unlocked model.** On a Galaxy S25 Ultra sold unlocked in the US (SM-S938U1), `*#0808#`, `*#9900#`, `*#0011#` and `*#2263#` opened and `*#73#` and `*#*#4636#*#*` did not [8E: XDA, Feb 2025]; `*#1234#` (AP, CP and CSC versions) generally works [report]. Samsung's Auto Blocker can block such codes [report]. *Phone:* dial `*#1234#`, `*#0011#` and `*#9900#` in the Phone app and note which open. Change nothing in those menus.

**10. The hypervisor. Gunyah.** The same-chip Galaxy S25+ kernel source builds Gunyah support and ships Qualcomm's Gunyah back end for Android's VM manager [8E: S25+ source], Qualcomm lists a type-1 hypervisor [vendor], and a Fold 7 declares protected-VM support (`ro.boot.hypervisor.protected_vm.supported=true`, a `pvmfw` partition, isolated compilation on) [F7-other: property dump]. *Phone, optional:* `adb shell ls -l /dev/gunyah` (probably absent or denied to the shell [inferred]). `dmesg` is denied without root.

**11. Device states.** The command is `adb shell cmd device_state print-states` (also `print-state`, `print-states-simple`, `base-state`, and `state [reset|N]`, which can force a state for testing) [doc: AOSP]. The Fold 7's own list, and whether it has rear-display or dual-display states, needs the phone. *Phone:* `adb shell cmd device_state print-states`.

**12. The cover panel's refresh range: 1–120 Hz**, like the main panel [vendor: Samsung Newsroom]. What a given app actually gets on it is still worth reading. *Phone, folded, with the app in front:* `adb shell dumpsys display | grep -i -e refresh -e mode`.

**13. KGSL files readable without root.** An app can read them: Banana Native read `gpuclk` and `max_gpuclk` on the owner's phone on 1 December (it logged 222/222 MHz) [F7]. Whether adb's shell user can is still unread; the kit's `doctor` reads `gpuclk`, `max_gpuclk`, `gpu_available_frequencies`, `max_pwrlevel`, `thermal_pwrlevel` and `gpu_busy_percentage`. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"; [doctor.py](../../kit/f7kit/doctor.py)):* read on 2 Dec: the GPU clock is not readable over adb on this firmware [F7]. `doctor` reads only `gpuclk`, `max_pwrlevel` and `thermal_pwrlevel`; the other files were not tried. *Phone:* `python3 kit/f7.py doctor` (open item 1 in STATE.md), or `adb shell ls /sys/class/kgsl/kgsl-3d0/`.

**14. A One UI 9 Fold7 on Remote Test Lab: not confirmed.** Samsung's Remote Test Lab front page on 2 Dec 2026 featured the Galaxy Z Fold8, Z Flip8 and S26 Ultra, not the Fold7, and its device list needs a free Samsung account [doc]. *To settle:* sign in at developer.samsung.com › Remote Test Lab and look for "Galaxy Z Fold7"; the One UI version shows in the booking details or in Settings › About phone on the unit.

**15. "Samsung Performance SDK": the Galaxy Performance SDK.** Version 1.0.0 (May 2020), package `com.samsung.sdk.sperf`, native library `libperfsdk.performance.samsung.so` [doc: Samsung Developers]. GameNative's `SamsungPerformanceDriver` calls it, and the repository's patch 0002 declares the library. Whether it does anything useful on One UI 9 is moot until a firmware update; on One UI 8.0 the kit's `doctor` checks the library is present.

**16. The updatable driver packages (new).** The firmware names `com.samsung.gamedriver.sm8750` (production) and `com.qualcomm.qti.gpudrivers.sun.api35` (pre-release) [F7-other: property dump], and both are preinstalled on a Canadian Fold 7 on Android 17; Samsung's is an empty placeholder [report: BAYTON database]. Open: are they on the owner's phone, and does Qualcomm's hold a real driver? *Phone:* step 1 of [04-coding-for-it.md](04-coding-for-it.md), 4.8.

**17. Perfetto GPU counters (new).** A same-chip vendor image ships Qualcomm's GPU data producer (`libgpudataproducer.so`) [8E]. *Phone:* `adb shell perfetto --query | grep -i gpu`; `gpu.counters` and `gpu.renderstages` in the list mean GPU counters can be traced without root.

**18. RAM Plus: RAM only, or also storage? (new).** SamMobile found compressed RAM only [report]; the same-chip kernel can write compressed pages back to storage (`CONFIG_ZRAM_WRITEBACK=y`) [8E]. *Corrected 3 Dec 2026 (`oem/sun_sec.config` line 42 at the S25+ mirror's import commit `aa4ef59` and in two Galaxy S25 releases, at `f51ca7b` (SM-S931B) and `f43746f`; chain D10.17):* that is Samsung's own config, read in source, so [doc] (Galaxy S25 and S25+ kernel source); that the Fold 7's kernel has it is [inferred]. *Phone:* `adb shell cat /proc/swaps` (a `zram` device), and `adb shell cat /sys/block/zram0/backing_dev` if readable (a path there means write-back to storage).

**19. Which recovery menu the phone has (new).** It follows from the build number: from F966U1UES8AZB6 (26 Feb 2026) on, the recovery menu has only Reboot system now, Wipe data/factory reset and Power off [report; inferred from the dates]. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* the phone's build, F966U1UES5AYJ3 (read 2 Dec), predates UES8AZB6, so it should still have the full menu [inferred from the dates]. Nothing to try: entering recovery is never needed for this project.

## One adb session for the rest

About ten minutes, unplugged, over wireless debugging, from the Chromebook. Run `python3 kit/f7.py doctor` first (open item 1 in STATE.md), then this. It records only the properties listed, never a full `getprop`, so no serial numbers end up in the file. Read the file before committing it.

```sh
out=fold7-$(date +%Y%m%d)-firmware.txt
for p in ro.build.display.id ro.build.id ro.build.version.incremental ro.boot.rp ro.bootloader \
         gsm.version.baseband ro.build.version.oneui ro.build.version.security_patch ro.build.version.sdk \
         ro.build.product ro.vendor.api_level ro.board.api_level ro.build.ab_update ro.boot.slot_suffix \
         ro.virtual_ab.enabled ro.boot.verifiedbootstate ro.boot.flash.locked ro.boot.other.locked \
         ro.hardware.egl persist.graphics.egl ro.gfx.driver.0 ro.gfx.driver.1 \
         ro.boot.hypervisor.protected_vm.supported dalvik.vm.isa.arm64.variant; do
  echo "$p=$(adb shell getprop $p)"
done > "$out"
{
  echo "## kernel, pages, SELinux";  adb shell uname -r; adb shell getconf PAGE_SIZE; adb shell getenforce
  echo "## cpu";      adb shell grep -m1 Features /proc/cpuinfo
                      adb shell grep -m2 -e 'CPU implementer' -e 'CPU part' /proc/cpuinfo
                      adb shell ls /sys/devices/system/cpu/cpufreq
  echo "## memory";   adb shell cat /proc/swaps; adb shell cat /sys/block/zram0/backing_dev
  echo "## vulkan";   adb shell cmd gpu vkjson | grep -o -e '"apiVersion": *[0-9]*' -e '"driverVersion": *[0-9]*' | head -4
  echo "## driver files"; adb shell ls /vendor/lib64/hw /vendor/lib64/egl
                      adb shell ls /vendor/lib64 | grep -i -e llvm -e adreno -e gsl -e gpudata
  echo "## driver packages"; adb shell pm list packages -f | grep -i -e gamedriver -e gpudrivers
  echo "## mainline"; adb shell pm list packages --apex-only --show-versioncode
  echo "## states";   adb shell cmd device_state print-states
  echo "## perfetto"; adb shell perfetto --query | grep -i gpu
  echo "## kgsl";     adb shell ls /sys/class/kgsl/kgsl-3d0/
  echo "## gunyah";   adb shell ls -l /dev/gunyah
} >> "$out" 2>&1
```

Lines that print "Permission denied" or "No such file" are answers too: keep them.
