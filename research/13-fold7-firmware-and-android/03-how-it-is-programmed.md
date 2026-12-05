# 03 How it is programmed

> *Corrected 3 Dec 2026:* 6 statements below were overturned by later work; each is marked where it stands.

The languages, build systems and compilers behind the Fold 7's software, and how Samsung keeps it up to date. Checked text; each claim's check is in [07-verification-ledger.md](07-verification-ledger.md).

**The short version:** the kernel is C built with Clang r510928 through Kleaf; Android is C++, Rust, Java and Kotlin built with Soong (the Bazel move was cancelled); the GPU driver compiles shaders with Qualcomm's own LLVM-based compiler, E031.47.18.30 on the owner's phone; and for our own code, `-mcpu=oryon-1` needs NDK r29 or newer. *Corrected 3 Dec 2026 (chain D10.53):* r29 has been unsupported since 8 Sep 2026, so build with NDK r30 (`30.0.16248370`).

## 3.1 Languages and hardening

- **Kernel:** C and assembly. The same-chip Galaxy S25+ source has no Rust drivers [8E].
- **Native user space and HALs:** C++, with a growing share of Rust in Android's own code (Binder, Keystore, virtualization, the Bluetooth stack) [doc]. **Framework:** Java and Kotlin. **Vendor binaries:** C and C++.
- **Hardening in Android's builds:** control-flow integrity, ShadowCallStack, PAC and BTI on arm64, stack protector, FORTIFY_SOURCE, and HWASan builds for testing [doc: source.android.com]. The kernel side (S25+ generic config) uses ShadowCallStack, Clang CFI and PAC, with kernel BTI off [8E].
- **MTE (memory tagging): not on this CPU.** LLVM's `oryon-1` model leaves MTE out [doc: LLVM], the SM8750's flags in hrw's table have no `mte` (report 03, B5) [8E], and neither has the Snapdragon X Elite's first-generation Oryon [other]. The Fold 7's own `Features` line (open question 4) confirms it. *Corrected 3 Dec 2026 ([06](06-open-questions-answered.md), answer 4; [STATE.md](../STATE.md), "The phone"):* not read yet: open question 4 is answered for the chip only, and `adb shell grep -m1 Features /proc/cpuinfo` on the phone settles it.

## 3.2 Build systems

- **Android:** Soong (`Android.bp`) plus Make (through Kati), run by Ninja. Google's move of the platform build to Bazel was **cancelled** (announced late 2023, confirmed by the Bazel team in July 2024) [report]; Soong and Make stay. The first draft said "scaled back".
- **Kernels:** Kleaf, Google's Bazel-based kernel build, used since Android 13 [doc]. Samsung's S25+ release builds through `build_kernel_GKI.sh`, which prepares the vendor tree (`prepare_vendor.sh sun perf gki`) and runs Kleaf underneath [8E].
- **A firmware image** is Android's base, built through Qualcomm's QSSI system target, plus Qualcomm's vendor tree (the BSP), plus Samsung's One UI framework and apps, built per model and region. Samsung signs it (verified boot plus its boot loader signature) and packs the BL, AP, CP and CSC files for Odin, and deltas for over-the-air updates.

## 3.3 Toolchains and compilers

| Toolchain | Compiler | Label |
|---|---|---|
| Kernel (S25+ source, same chip) | Clang r510928 (`CLANG_VERSION` in `build.config.constants`) | [8E] |
| Android 16 platform (`android16-release`) | clang-r547379 (Clang 20); C defaults to gnu23, C++ to gnu++20 | [doc: AOSP build/soong] |
| Android 17 platform (`android17-release`) | clang-r584948 | [doc: AOSP build/soong] |
| NDK r28 (checked in r28b, r28d, r28e) | clang-r530567, built from LLVM commit 3b5e7c83 (the 19.0.0 cycle). **That commit has no Oryon in its AArch64 processor list**. *Corrected 3 Dec 2026 (the NDK wiki's `Changelog-r28.md`; AOSP's Clang prebuilts, branch `ndk-r28-release`; chain D10.52):* there is no NDK r28d or r28e: d and e are Clang suffixes. NDK r28, r28b and r28c (28.2.13676358) ship clang-r530567b, d and e (Clang 19.0.1 in r28c), all from 3b5e7c83 with no CPU cherry-pick, and that LLVM's driver makes an unknown `-mcpu` an error [doc]; that these compilers reject `oryon-1` is [inferred], as none was run | [doc]; [inferred, strong] |
| NDK r29 | clang-r563880c | [doc: NDK changelog] |
| NDK r30 | clang-r574158c; raises the newest API level in the NDK's sysroots to 37 | [doc: NDK changelog] |

- **`-mcpu=oryon-1` needs NDK r29 or newer.** LLVM gained the `oryon-1` CPU in commit 6b9753a0, merged on 6 June 2024 (pull request #91022, opened in May) [doc]. NDK r28's Clang was cut from commit 3b5e7c83, whose `AArch64.td` has no Oryon and which predates the separate `AArch64Processors.td` file; so r28 rejects `-mcpu=oryon-1` [inferred from the source at that commit]. The first draft said r28. *Corrected 3 Dec 2026 (the NDK wiki's `Home.md`, `Unsupported-Downloads.md` and its commit `1ffc0f5`; chain D10.52, D10.53):* r29 (29.0.14206865, clang-r563880c, Clang 21.0.0) has `oryon-1`, but since 8 Sep 2026 it is on the NDK's unsupported list, beside r28c and r27d, so build with r30. That r28 lacks the CPU is now read in the source of its shipped Clang builds [doc]; that they reject the flag stays [inferred], as no compiler was run.
- **NDK r30's date, its "Clang 21" label and the version string `30.0.16248370`** were not confirmed in a primary source [lead]. Read the exact version from Android Studio's SDK Manager instead. *Corrected 3 Dec 2026 (the NDK wiki's `Home.md` and its commit `1ffc0f5`; tag `r30` of github.com/android/ndk; AOSP's Clang prebuilts, tag `ndk-r30`; chain D10.53):* all three hold: r30 is `30.0.16248370`, the 2026 LTS, tagged 8 Sep 2026, and its clang-r574158c is Clang 21.0.0 [doc]. Pin `ndkVersion "30.0.16248370"`.
- **D8 and R8** turn Java and Kotlin bytecode into DEX, shrinking and optimizing it in the Android Gradle plugin.
- **ART's dex2oat filters.** The filters Android documents as supported are `verify` (check only), `speed-profile` (compile the methods in the profile) and `speed` (compile everything), plus `quicken` up to Android 11 [doc: source.android.com, Configure ART, updated 9 Oct 2026]. `everything` exists but is not among them; the first draft listed it. The filter per compile reason is set by `pm.dexopt.<reason>`; since Android 14 ART Service reads it.
- **GPU shader compilers:** Qualcomm's compiler sits inside the driver (`libllvm-qcom.so`, `libllvm-glnext.so`, `libllvm-qgl.so` on a same-chip phone [8E]) and reports **E031.47.18.30 on the owner's driver** [F7: the 1 December log]. Turnip uses Mesa's NIR and its `ir3` back end. Front ends: glslang, DXC, shaderc, SPIRV-Tools. DXVK and VKD3D-Proton turn Direct3D bytecode (DXBC, DXIL) into SPIR-V.
- **Pipeline caches** are keyed by `pipelineCacheUUID` and the driver version [doc: Vulkan specification]. A firmware update that changes the driver throws every cache away, so expect first-run stutter after one [inferred; STATE.md].

## 3.4 How Samsung maintains the firmware

- **A security build almost every month** since launch (the table in [01-firmware.md](01-firmware.md), 1.7), and a One UI release about every six months: 8.0 at launch (July 2025), 8.5 (May 2026 on the SM-F966U1), 9 (October 2026) [doc: Samsung's update page].
- **Qualcomm's driver changes with One UI releases:** 512.800.39 on One UI 8.0, 800.64.7 on 8.5 and 800.64.8 on 9 [F7-other: W12, other owners' Fold 7 logs]. Every stock driver so far reports Vulkan 1.3.284 [8E: FauxVkDB, other Adreno 830 phones; chapter 04]; [F7-other: FauxVkDB, another owner's SM-F966U].
- **The updatable-driver hook is in place but unused** (chapter 02, 2.4).

## 3.5 Kernel programming on this phone (study only)

1. Get the source: opensource.samsung.com › Mobile › "SM-F966U1", the package matching your build. While the portal is unreachable, the S25+ mirror (chapter 01, 1.11) has the same chip's tree.
2. On Linux (the Chromebook's Linux container is enough for reading): unpack, read `README_Kernel.txt`, run `build_kernel_GKI.sh`. A full build needs tens of gigabytes of disk and plenty of RAM [inferred].
3. The outputs are the kernel `Image`, the `.ko` vendor modules and the `vendor_dlkm` / `system_dlkm` staging [inferred].
4. **The result cannot be flashed on a locked Fold 7.** Read it instead:
   - `vendor/qcom/opensource/graphics-devicetree/gpu/sun-v2-gpu-pwrlevels.dtsi`: the GPU clock steps (chapter 02, 2.1);
   - `sun_perf.config` and `sun_sec.config`: WALT, Gunyah, zram write-back, Samsung's CPU limiter;
   - `drivers/cpufreq/cpufreq_limit.c`: how Samsung caps CPU clocks;
   - the thermal zones, and which `/sys/class/kgsl/kgsl-3d0/*` and `/sys/devices/system/cpu/cpufreq/*` nodes adb's shell can read (open question 13). *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* partly read: `f7 doctor` (2 Dec) found the GPU clock unreadable over adb on this firmware, and it read each CPU policy's cores and top clock [F7].
