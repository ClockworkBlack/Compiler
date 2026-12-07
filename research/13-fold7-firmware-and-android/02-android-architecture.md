# 02 Android architecture on the Fold 7

> *Corrected 3 Dec 2026:* 6 statements below were overturned by later work; each is marked where it stands.

The layers between the chip and our apps, with what each means for GameNative, Banana Native, Dolphin and the kit. Checked text; each claim's check is in [07-verification-ledger.md](07-verification-ledger.md). "Property dump" means the `getprop` output of an SM-F966U (the carrier Fold 7) on One UI 8.0 ([01-firmware.md](01-firmware.md), 1.1).

**The short version:** Linux 6.6 with 4 KB pages, a vendor side frozen at Android 15, Qualcomm's Adreno driver (Vulkan 1.3.284 on the owner's phone), Android 16's framework with monthly Mainline updates, and an app sandbox that allows everything our runners do without root.

## 2.1 Hardware

| Part | What it is | Label |
|---|---|---|
| **CPU** | Snapdragon 8 Elite for Galaxy: 6 performance cores at 3.53 GHz and 2 prime cores at 4.47 GHz, no little cores. Reported range 384–4473 MHz; core revisions r3p4 and r4p4 | [F7-other: Geekbench entry of an SM-F966U1, Jul 2025; DeviceInfoHW, SM-F966B] |
| **CPU identity** | Implementer 0x51 (Qualcomm), part 0x001, variant 3, revision 4. FEX inside GameNative names the host "Oryon-1" | [F7-other: Geekbench]; [F7: the owner's DirectX 12 probe, `kit/wine/results/2026-12-02-d3d12-probe-1.txt`] |
| **Core numbering** | cpu0–cpu5 are the six performance cores on one L2 cache; cpu6–cpu7 are the two prime cores on the other. So the CPU frequency policies should be `policy0` and `policy6`. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* read on the owner's phone by `f7 doctor` on 2 Dec: policy0 = cpu0–5 up to 3,532 MHz, policy6 = cpu6–7 up to 4,473 MHz [F7] | [8E: upstream Linux SM8750 device tree]; on the Fold 7 [inferred]; `ls /sys/devices/system/cpu/cpufreq` checks it |
| **Caches** | L1: 192 KB per prime core, 128 KB per performance core. L2: 12 MB per cluster, 24 MB in all. System-level cache: 8 MB. No CPU L3 | [report: 9to5Google, SamMobile, Android Authority; Notebookcheck for the system cache] |
| **Part number** | Qualcomm's brief lists SM8750-AB (4.32 + 3.53 GHz); Qualcomm's product page also shows 4.47 GHz. "SM8750-AC" for the Galaxy part comes only from PhoneDB. Unresolved, and it changes nothing in code | [vendor], [report] |
| **GPU** | Adreno 830, chip ID 0x44050001 (Qualcomm's "gen8 0.1"), three slices, 12 MB of on-chip tile memory (GMEM). Clock steps from 1,200 MHz down to 160 MHz (1200, 1100, 1050, 967, 900, 832, 734, 660, 607, 525, 443, 389, 342, 222, 160) | [8E: S25+ KGSL device tree]; the chip ID matches the Fold 7's entry in FauxVkDB [F7-other: another owner's SM-F966U]; the 1,200 MHz top step is in the owner's logs [F7] |
| **Ray tracing** | In hardware [vendor: Qualcomm]. Through VKD3D-Proton in GameNative the owner's phone reports ray tracing tier 0 and no mesh shaders | [F7: the DirectX 12 probe, 2 Dec] |
| **Memory** | 16 GB LPDDR5X (MemTotal 15,103 MiB); UFS 4.0 storage. The Fold 7 is sold as 12/256, 12/512 and 16 GB/1 TB, so a 16 GB phone is the 1 TB model | [F7: owner]; [vendor]; [inferred] |
| **Displays** | Main: 8.0", 2184 × 1968, 368 ppi, 1–120 Hz. Cover: 6.5", 2520 × 1080 (21:9), 422 ppi, 1–120 Hz | [vendor: Samsung Newsroom]. The first draft left the cover's lowest rate open: Samsung gives 1 Hz |
| **64-bit only** | No 32-bit ARM userspace: `ro.product.cpu.abilist32` is empty | [F7-other: property dump]; [report: samfrew, "Apps: 64-bit only"] |

## 2.2 The Linux kernel

| One UI | Kernel | Android build ID |
|---|---|---|
| 8.0 (the owner's) | 6.6.57-android15-8-…-abogki…-4k | BP2A.250605.031.A3 |
| 8.5 | 6.6.98-android15-8-…-abogki…-4k | BP4A.251205.006 |
| 9 | 6.6.127-android15-8-…-abogkiF966USQSECZK2-4k | CP2A.260605.016 (API 37) |

[report: samfrew, read from SM-F966U firmware files; the US unlocked firmware uses the same kernel build as the carrier firmware]. *Corrected 3 Dec 2026 ([sources](sources.md), "samfrew firmware pages"):* no source read shows that last part for every row: the only SM-F966U1 page among them is a One UI 8.0 build (UES7AZA1), so for 8.5 and 9 the SM-F966U1's kernel is [inferred] from the carrier model's. `adb shell uname -r` settles the owner's own line (STATE.md: not read yet). The first draft inferred One UI 9's kernel from a Galaxy S25+; it is now read from the Fold 7's own firmware.

- **GKI:** Google's generic kernel (`android15-6.6` branch, kernel module interface `android15-8`) sits in `boot`; Qualcomm's and Samsung's drivers load as modules from `vendor_dlkm`, and Google's own modules from `system_dlkm` [doc: source.android.com, GKI]. Samsung names its build "abogki" plus the build number.
- **Scheduler:** Qualcomm's WALT (`CONFIG_SCHED_WALT=m` in the S25+ source) [8E]; Geekbench reports the governor `walt` on the Fold 7 [F7-other: Geekbench]. The GPU clock is KGSL's, through devfreq.
- **Samsung's CPU ceiling:** the S25+ source builds Samsung's `cpufreq_limit` driver (`CONFIG_CPU_FREQ_LIMIT=m`, `drivers/cpufreq/cpufreq_limit.c`) [8E]. *Corrected 3 Dec 2026 (`oem/sun_sec.config` line 73 at the S25+ mirror's import commit `aa4ef59` and in two Galaxy S25 releases, at `f51ca7b` (SM-S931B) and `f43746f`; chain D5.49, D10.51):* that is Samsung's config read in source, so [doc] (Galaxy S25 and S25+ kernel source), not [8E]; for the Fold 7 it is [inferred]. It is the likely tool behind the CPU caps that STATE.md asks about ("whether Samsung holds Banana Native's CPU near 2.0 GHz") [inferred]. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* STATE no longer asks: Banana Native's log of 2 Dec 14:39 shows Samsung's ceiling at 1,996 / 1,958 MHz at thermal status 0 on this phone, with brief 2,227 / 2,246 [F7]. That `cpufreq_limit` sets it is still [inferred].
- **Pages and addresses:** 4 KB pages (the "-4k" suffix; `ro.boot.hardware.cpu.pagesize=4096`) [F7-other: property dump]. With 4 KB pages the kernel's default virtual address size is 39 bits, and the S25+ config does not change it [8E: source], so user space has 512 GiB of addresses [inferred for the Fold 7]. x86-64 code expects 47 bits, which FEX and Box64 already handle. The system image is built ready for 16 KB pages (`ro.product.cpu.pagesize.max=16384`), but the kernel runs 4 KB [F7-other: property dump].
- **Kernel hardening (S25+ source, generic config):** ShadowCallStack, Clang CFI, PAC folded into the shadow stack; kernel BTI off; `COMPAT=y` (the kernel could run 32-bit code, but the phone ships no 32-bit user space) [8E].
- **RAM Plus:** Samsung's page says it uses storage; SamMobile found it to be compressed RAM (zram) only [report, Apr 2025]. The S25+ kernel can write zram pages back to storage (`CONFIG_ZRAM_WRITEBACK=y`) [8E], which would square the two. *Corrected 3 Dec 2026 (`oem/sun_sec.config` line 42 at the S25+ mirror's import commit `aa4ef59` and in two Galaxy S25 releases, at `f51ca7b` (SM-S931B) and `f43746f`; chain D10.17, D10.50):* that line is Samsung's own config in each Galaxy S25 and S25+ release read, so the label is [doc] (Galaxy S25 and S25+ kernel source); that the Fold 7's kernel has it too is [inferred]. `adb shell cat /proc/swaps` (and, if readable, `/sys/block/zram0/backing_dev`) settles it on the phone.
- **Security:** SELinux enforcing, seccomp for apps, cgroups v2. Samsung's own kernel protections are mostly compiled out in this generation (chapter 01, 1.4). *Corrected 3 Dec 2026 (Samsung's `gki_sec_defconfig` at the S25+ mirror's import commit `aa4ef59` and in the S25 SM-S931B release, the same file; chain D10.49, O10.9; chapter 01, 1.4):* they are built. Samsung's config sets UH, RKP, KDP, FIVE, PROCA, GAF, DEFEX and `CRYPTO_SKC_FIPS` to `y`, beside DSMS, Kumiho and Knox network monitoring [doc: Galaxy S25+ and S25 kernel source]; this report had read the mirror after its uploader switched them off. For the Fold 7 this is [inferred] from the shared vendor tree; its own package is unread.
- **No Rust:** the S25+ source has no Rust drivers [8E].

## 2.3 Treble: the vendor interface

- HALs are mostly AIDL now (HIDL is frozen). VINTF manifests declare what the vendor side provides; `adb shell lshal` and `dumpsys -l` show them.
- **The vendor side is frozen at Android 15** (vendor API level 202404) on every One UI version so far (chapter 01). The system side moved to Android 16 and then 17 on top of it. Google's vendor freeze is why the kernel and the HALs did not change with One UI 9 [inferred].
- **HALs that matter to games:** composer (HWC3), power (with ADPF hint sessions), thermal, sensors (the hinge), audio. Samsung's performance service (SSRM) sits above them; research/fps/ has the measurements.

## 2.4 Native user space

- **init → servicemanager / Binder → zygote64**, Bionic libc, and a dynamic linker with **namespaces**: apps see the NDK's public libraries plus vendor libraries listed in `/vendor/etc/public.libraries.txt` and requested with `<uses-native-library>`. libadrenotools works around the namespaces inside the app's own process to load a custom driver (the Android 17 SIGILL issue is in research/fps/notes/cross-android17-platform.md).
- **SurfaceFlinger with the Hardware Composer** composes both panels and picks their refresh rates.
- **The Adreno driver's files.** On a same-chip phone, the OnePlus 13, the vendor image holds the Vulkan driver `vendor/lib64/hw/vulkan.adreno.so`; the GLES and EGL driver `egl/libEGL_adreno.so`, `egl/libGLESv2_adreno.so` and `egl/libGLESv1_CM_adreno.so`; the shader compilers `libllvm-qcom.so`, `libllvm-glnext.so` and `libllvm-qgl.so`; `libgsl.so` (the user-space side of KGSL); `libadreno_utils.so`; `libadreno_app_profiles.so` (per-app driver profiles); `libgpudataproducer.so` (GPU counters for profilers); and the profiler layer `egl/libVkLayer_ADRENO_qprofiler.so` [8E: LineageOS's OnePlus 13 file list, `lineage-23.1`]. The Fold 7's own list is open question 7; Samsung may name a few files differently.
- **The owner's driver**, from the 1 December log [F7]:

  ```
  Adreno (TM) 830, Vulkan 1.3.284; driver Qualcomm Technologies Inc. Adreno Vulkan Driver
  (Driver Build: 4316f069ec, I2417731fa9, 1745604389 Date: 04/25/25
  Compiler Version: E031.47.18.30 Driver Branch:), driver ID 8, version 0x80320027
  ```

  0x80320027 is 512.800.39. The June 2026 driver that One UI 9 brought to the Fold 7 is build 0603ba43d2 (V@0800.64.8) [F7-other: W12, other owners' SM-F966U1 and SM-F966U]; a Galaxy S25 Ultra on a June 2026 driver reports compiler E031.47.18.56 [8E: Bevy issue #26691, not re-read].
- **System GLES is Qualcomm's, not ANGLE.** Android's EGL loader takes `persist.graphics.egl` first and then `ro.hardware.egl` [doc: AOSP `Loader.cpp`]. On the Fold 7 `ro.hardware.egl=adreno` and the persist property is empty, so system GLES is Adreno's [F7-other: property dump]. `ro.hardware.vulkan=adreno`, and the UI itself renders with Vulkan (`ro.hwui.use_vulkan=true`) [F7-other: property dump]. Android 17 adds a manifest flag with which an app asks for ANGLE, `com.android.graphics.driver.prefer_angle`: a request, not a guarantee [doc]. Google's Pixel 11 made ANGLE its default GLES [report: Android Authority, 28 Sep 2026]. The first draft's `ro.gfx.angle.supported` is not an Android property: drop it.
- **Updatable GPU drivers: the hook exists.** The firmware names two driver packages: production `ro.gfx.driver.0=com.samsung.gamedriver.sm8750` and pre-release `ro.gfx.driver.1=com.qualcomm.qti.gpudrivers.sun.api35` [F7-other: property dump]. Both are preinstalled on a Canadian Fold 7 (SM-F966W) on Android 17 and on Galaxy S25 models; Samsung's, labelled "Samsung SM8750 GameDriver", is version 16.0.00.0 and listed at 0.0 MB, an empty placeholder; Qualcomm's is labelled "Adreno Graphics Drivers" and also sits on a OnePlus 13 [report: BAYTON system-app database, read 2 Dec 2026]. Samsung used the same scheme in 2020 to ship GPU drivers for the Galaxy S20 and Note20 through the Play Store and Galaxy Store [report: SamMobile and 9to5Google, 11 Dec 2020]. How Android picks the driver is in AOSP's `GraphicsEnvironment`:
  - privileged and non-updated system apps always get the system driver;
  - the **pre-release** package is used only by apps that are debuggable (or on a debuggable build) or that set the manifest meta-data `com.android.graphics.developerdriver.enable` to true, and only when the app is opted in;
  - the opt-ins are global settings that adb's shell can write: `updatable_driver_all_apps` (0 default, 1 all apps on the production driver, 2 all on the pre-release driver, 3 all on the system driver), `updatable_driver_prerelease_opt_in_apps`, `updatable_driver_production_opt_in_apps`, `…_opt_out_apps`, and an allowlist and denylist [doc: AOSP source, read 2 Dec 2026]. Developer options › Graphics driver preferences is the menu for the same settings.

  **What it means:** no driver has been shipped through Samsung's package, so in practice the driver still changes only with firmware. Whether Qualcomm's pre-release package carries a real driver, and which version, is unknown: open question 16 checks it in a few minutes. If it does, our own F7 builds could test it without root (chapter 04, 4.8). Never commit those APKs.
- **gralloc / AHardwareBuffer, AAudio, LMKD with zram, and the phantom-process killer** (its limit is in cross-android17-platform.md).

## 2.5 ART and the framework

- Zygote forks every app; ART runs app code with an interpreter, then the JIT, then profile-guided ahead-of-time compilation (dex2oat) in the background.
- **ART is a Mainline module** (`com.android.art`, an APEX) that Google Play system updates replace without a firmware update [doc: source.android.com, Mainline]. Those updates resumed on Galaxy phones in February 2026, seven had arrived by early June, and the October and November 2026 updates have reached Galaxy phones [report: Android Authority, 18 Feb and 5 Jun 2026; SammyGuru and Sammy Fans, 2 Dec 2026].
- **ART's settings on the Fold 7** [F7-other: property dump]: instruction set variant `oryon` with features `default` (AOSP's ART knows the name but enables no extra instructions for it [doc: AOSP ART]); dex2oat uses 4 threads on cores 0–3 (8 at boot) and stops background compiling at thermal status 2 (`dexopt.thermal-cutoff=2`); ART Service runs dexopt; the userfaultfd garbage collector is on; the heap growth limit is 512 MB.
- Other framework properties: `ro.build.version.min_supported_target_sdk=28` (chapter 04), `ro.build.version.oneui=80000` (One UI 8.0).
- **system_server** holds ActivityManager, WindowManager, PowerManager, ThermalService, GameManager and DeviceStateManager.

## 2.6 The foldable parts

- **Device states:** DeviceStateManager tracks closed, half-open, open and, where supported, rear-display and dual-display states [doc: AOSP]. `adb shell cmd device_state` accepts `state [reset|N]`, `base-state`, `print-state`, `print-states` and `print-states-simple` [doc: AOSP shell command source]. The Fold 7's own list is open question 11.
- **Fold and unfold:** the app's window moves to the other display. Android stops and restarts the activity when it moves between screens, unless the app handles the configuration change itself [doc: Android developers]. A game should keep its `VkDevice` and recreate its `VkSurfaceKHR` and swapchain when the surface is destroyed and created again (chapter 04, 4.4).
- **"Continue apps on cover screen":** Settings › Display › Continue apps on cover screen decides whether an app follows you to the cover screen when you fold [doc: Samsung US support; Samsung Japan's page, checked on a Fold7, 3 Feb 2026].
- **A known Android 16 bug:** after the Android 16 update, Fold models may restart apps on fold and unfold instead of continuing them. Samsung's workaround: Settings › Display › Screen layout and zoom › Screen zoom, move the slider once, then back to your size; Samsung says a fix is coming in an update [doc: Samsung US troubleshooting page, 29 Jan 2026]. The owner's phone runs Android 16, so if a game restarts on unfold, try this first.
- **Jetpack WindowManager:** `FoldingFeature` (flat or half-opened, and its orientation) for Flex Mode. Android 16 and 17's large-screen resizability rules apply only to apps that target API 36 or 37; GameNative targets 28.

## 2.7 One UI's layers

Samsung adds the One UI framework (`com.samsung.android.*`, the "sem" APIs), Knox (the platform and Vault), Secure Folder, SSRM (heat and performance policy), Game Optimizing Service and Game Booster, Gaming Hub and Good Lock. Game Booster, Gaming Hub and Good Lock update through Galaxy Store; SSRM's policy, the power and thermal HALs and the framework hooks come with firmware [inferred]. Samsung's app-facing performance library is the Galaxy Performance SDK (chapter 04, 4.5). Measurements are in research/fps/.

## 2.8 The app sandbox, and what it means for emulators and translators

- **One Linux user per app**, and an SELinux domain picked by target SDK: `untrusted_app` for current targets and `untrusted_app_27` for apps targeting 28 or lower, which can still run files from their data folder (cross-android17-platform.md).
- **W^X:** apps targeting 29 or newer cannot `execve` files they wrote. JITs use anonymous or `memfd` memory and map it writable and executable separately; FEX, Box64 and Dolphin do.
- **seccomp, precisely** [doc: Bionic's `SECCOMP_BLOCKLIST_APP.TXT` and `SECCOMP_ALLOWLIST_APP.TXT`]. Blocked for apps: the `set*id` calls except `setresuid`, setting the clock, `acct`, `syslog`, `chroot`, loading and removing kernel modules, `mount` and `umount2`, `swapon` and `swapoff`, `setdomainname` and `sethostname`, and `reboot`. Explicitly allowed: `clone3`, `userfaultfd`, `membarrier` and `execveat`; `ptrace`, `memfd_create` and `process_vm_readv` are in Bionic's syscall list and not blocked (SELinux still decides whose process may be traced). Key-management calls (`keyctl`, `add_key`, `request_key`) and `io_uring` are not in Bionic's syscall list at all, so apps cannot make them. The filter works per call: **no clone-flag filtering was found**, which corrects the first draft.
- **The GPU device:** Android's SELinux policy lets every app domain except isolated processes read and write `/dev/kgsl-3d0` [doc: `system/sepolicy` `private/app.te`]. That is why GameNative needs no root: the root file system in app data, FEX translating x86 to ARM64, Wine, and DXVK or VKD3D on Vulkan all run as ordinary code inside one app's user, and only the GPU node is shared.
- **No 32-bit ARM:** 32-bit ARM apps will not install. 32-bit x86 Windows code still runs through FEX and WoW64 in user space.

## 2.9 Stack map

```mermaid
flowchart TB
  subgraph Apps["Apps (untrusted_app)"]
    GN["GameNative F7 (Kotlin)"] --> GNC["Wine/Proton 11 ARM64EC + FEX"] --> DX["DXVK / VKD3D-Proton"]
    BN["Banana Native F7 (Kotlin shell)"] --> BNR["C++ runner (NDK)"]
    DO["Dolphin (JIT; Vulkan or GLES)"]
  end
  DX --> VL
  BNR --> VL
  DO --> VL
  DX -. "libadrenotools, per app" .-> TU["Turnip .so in app data"]
  VL["libvulkan.so loader"] --> QD["Adreno driver + LLVM shader compiler (/vendor, 512.800.39)"]
  VL -. "updatable driver package, if one is ever shipped" .-> UD["com.samsung.gamedriver.sm8750 / gpudrivers.sun.api35"]
  TU --> KGSL
  QD --> KGSL["KGSL /dev/kgsl-3d0 (module in vendor_dlkm)"]
  subgraph Framework["Framework + ART (Mainline) + One UI (SSRM, GOS)"]
  end
  Apps --> Framework --> Native["init, Binder, SurfaceFlinger + HWC, LMKD, adbd"]
  Native --> HAL["AIDL HALs: composer, power/ADPF, thermal, sensors, audio (vendor API 202404)"] --> Kernel["Linux 6.6 GKI android15-8, 4 KB pages, WALT"]
  KGSL --> Kernel
  Kernel --> FW["Gunyah · TrustZone/QTEE · Knox Vault · XBL/ABL · GMU/SQE/zap · DSPs · X80 modem"]
  CB["Chromebook: f7 kit (Python)"] -->|"adb over Wi-Fi"| ADBD["adbd → shell user (uid 2000)"] --> Native
```
