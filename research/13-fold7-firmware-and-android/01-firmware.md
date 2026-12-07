# 01 Firmware

> *Corrected 3 Dec 2026:* 4 statements below were overturned by later work; each is marked where it stands.

What the Fold 7's firmware is, how it starts the phone, how it updates, and what can be read or published from it. This is the checked text: every claim was compared with its source on 2 December 2026, and [07-verification-ledger.md](07-verification-ledger.md) lists each check. Labels are explained in the [README](README.md#5-labels).

**The short version:** the firmware is Samsung-signed from the first stage to Android, it cannot be unlocked, and each monthly update raises a counter that makes going back impossible. Everything below that line is for reading, not changing.

## 1.1 The update package

Samsung ships each firmware as five Odin files [report: general Samsung practice]:

| Part | What it holds | Changed by an update? |
|---|---|---|
| **BL** | The boot chain: Qualcomm's boot loaders, the TrustZone and hypervisor images, Samsung's Android boot loader. It carries the bootloader binary (the anti-rollback level) | Yes, and the binary never goes down |
| **AP** | Android: `boot`, `init_boot`, `vendor_boot`, `dtbo`, `vbmeta` and the `super` image (system, system_ext, product, vendor, odm, vendor_dlkm, system_dlkm) | Yes |
| **CP** | The modem's firmware | Yes |
| **CSC** | Region and carrier settings; flashing it erases the phone | Yes |
| **HOME_CSC** | The same settings, keeping your data | (a choice in Odin) |

- An SM-F966W owner lists `boot`, `vendor_boot`, `init_boot`, `dtbo` and `vbmeta` inside the AP file [report: GitHub issue #224, Root-My-Galaxy-Payloads]. A Fold 7's properties name the `vendor_dlkm` and `system_dlkm` partitions and a `pvmfw` partition (firmware for protected virtual machines) [F7-other: SM-F966U property dump, One UI 8.0, posted on XDA in March 2026].
- **What is inside BL** has no public list for this model. On Qualcomm phones the boot partitions are named `xbl`, `xbl_config`, `tz`, `hyp`, `abl`, `aop`, `devcfg` and a few more [other: other Qualcomm phones]; that the Fold 7's BL file holds the same set is [inferred]. Reading it needs the firmware file itself, which must never enter this repository.

## 1.2 Partitions and slots

- **A/B slots and dynamic partitions are confirmed.** The property dump shows `ro.build.ab_update=true`, dynamic partitions on, and the phone running from slot `_b` [F7-other: property dump]. Fold 7 updates have installed in the background since its first update [report: Sammy Fans, 2 Aug 2025], and the Galaxy S25 of the same generation uses *virtual* A/B, which keeps the second slot as snapshots instead of full copies [report: Android Police, Jan 2025]. Virtual A/B on the Fold 7 is very likely; `adb shell getprop ro.virtual_ab.enabled` settles it [inferred].
- **The vendor partition is Android 15's, and stays so.** On One UI 8.0 it was built from Android 15 (`AP3A.240905.015.A2`, vendor SDK 35), and its vendor API level is **202404** (`ro.board.api_level`, `ro.board.first_api_level` and `ro.vendor.api_level`) [F7-other: property dump]. Since Android 15 the vendor API level is a year-and-month number, and 202404 is Android 15's; the first draft expected "35", which was wrong. Firmware trackers list "Vendor base: Android 15" on One UI 8.0, 8.5 and 9 alike [report: samfrew]. So a firmware update replaces the system side (Android 16 → 17) and keeps the vendor side frozen.
- **The system image is built from Qualcomm's QSSI target.** `ro.build.product` and `ro.product.system.device` read `qssi_64` [F7-other: property dump]: Samsung builds its system image from Qualcomm's single system image, then adds One UI. The first draft said the opposite.
- **Partitions that must never leave the phone:** `efs`/`sec_efs` (IMEI and radio calibration) and `persist` (sensor and Wi-Fi calibration). They are unique to each phone, and updates are not known to rewrite them [inferred; no source found]. Never dump or commit them.

## 1.3 Firmware outside Android

| Piece | What it does | Evidence |
|---|---|---|
| **PBL** (primary boot loader) | Code in the chip's ROM; checks the next stage against Samsung's key, burned into fuses | Standard on Qualcomm chips [inferred] |
| **XBL / XBL_config** | Starts the memory (LPDDR5X) and clocks, loads the next stages | [other: other Qualcomm phones] |
| **Gunyah hypervisor** | Qualcomm's hypervisor, below Android | The same-chip Galaxy S25+ kernel source builds Gunyah support (`GUNYAH_DRIVERS`, `HVC_GUNYAH`, `QRTR_GUNYAH`, `GH_SECURE_VM_LOADER` and other `GH_*` options, and `CONFIG_GUNYAH` in the generic kernel config), and its tree carries Qualcomm's `crosvm-gunyah` [8E: S25+ kernel source]. Qualcomm's brief lists a type-1 hypervisor [vendor]. The Fold 7 declares protected-VM support (`ro.boot.hypervisor.protected_vm.supported=true`) and isolated compilation [F7-other: property dump] |
| **TrustZone / QTEE** | The secure world: keystore, DRM, Knox trusted apps | [vendor] |
| **Knox Vault** | A separate secure processor and memory for keys and PINs | [vendor: Samsung Knox] |
| **ABL** | The Android boot loader; enforces verified boot and the binary; Samsung's Download mode sits here | [report] |
| **Modem** | Snapdragon X80 | [vendor: Qualcomm brief] |
| **DSPs** (audio, compute, sensors) | Audio, AI offload, always-on sensors including the hinge | [vendor], [inferred] |
| **GPU firmware** | `gen80000_sqe.fw` (command processor), `gen80000_gmu.bin` (GPU power controller), `gen80000_zap.mbn` (secure mode), `gen80000_aqe.fw` | [8E: S25+ KGSL source; the OnePlus 13's vendor file list] |
| **Wi-Fi and Bluetooth** | Qualcomm pairs the chip with FastConnect 7900 [vendor], but DeviceInfoHW reports a "kiwi" Wi-Fi chip on an SM-F966B and an SM-F966U1 [F7-other: DeviceInfoHW], which is the name Qualcomm's drivers use for the FastConnect 7800 family. Which one the Fold 7 carries is open [inferred] | |

**The hypervisor, answered.** The first draft left "Gunyah on the Fold 7" as a lead. The same-chip source builds it, and the Fold 7 declares protected VMs. The generic kernel's command line asks for protected KVM (`kvm-arm.mode=protected`), but under Gunyah the Android kernel does not run at the hypervisor level, and the tree ships Qualcomm's Gunyah back end for Android's VM manager, so Android's protected VMs on this phone very likely run on Gunyah [inferred from the source]. Whether `/dev/gunyah` is visible to adb is a phone check (open question 10). *Answered 5 Dec 2026 ([the read](../12-fold7-heat-fix/logs/2026-12-05-1447-gunyah.txt); chain D10.172):* it is: on the owner's phone `adb shell ls -l /dev/gunyah` lists a character device, `crw-rw-rw-`, owned by root [F7]. The read only listed it; nothing opened it.

Every row except the PBL is replaced by a full firmware update, and none of it can be changed from Android without root [inferred].

## 1.4 Boot chain and security

- **Secure boot:** each stage checks the next stage's signature against keys rooted in fuses. A user cannot run an unsigned boot loader.
- **Verified boot (AVB 2.0):** `vbmeta` holds hashes for the boot images and `super`; dm-verity checks system pages as they are read; rollback indexes stop older images from booting [doc: source.android.com, verified boot]. A modified system partition makes the phone refuse to boot. The property dump shows `ro.boot.verifiedbootstate=green`, `ro.boot.vbmeta.device_state=locked` and `ro.boot.flash.locked=1` [F7-other: property dump].
- **Anti-rollback (the bootloader binary, RP SWREV):** the fifth character from the end of the build number. Odin refuses a lower binary with "SW REV CHECK FAIL" [doc: samdb]. **`adb shell getprop ro.boot.rp` reads it without root**: it read 8 on a build whose string says binary 8 [F7-other: property dump].
- **Knox warranty bit:** a fuse that unofficial images blow for good; Samsung Wallet, Secure Folder and some Knox features then stop working [vendor: Samsung Knox]. An untouched phone shows `ro.boot.warranty_bit=0` [F7-other: property dump].
- **KnoxGuard and FRP:** a remote lock for financed or company phones, and Google-account protection after a reset. Know your Google account password before any factory reset.
- **Samsung's kernel protections are mostly switched off in this generation's kernel.** In the S25+ source, Samsung's security config for the generic kernel leaves **UH, RKP, KDP, DEFEX, FIVE and PROCA** switched off, and switches on **DSMS** (Samsung's kernel event reporting), **KNOX_NCM** (Knox network monitoring) and **SECURITY_KUMIHO** [8E: S25+ source, `gki_sec_defconfig`]. The source files for RKP, DEFEX and the rest are in the tree but are not built. The first draft's "DEFEX and RKP stop even root processes" does not describe this kernel [inferred for the Fold 7]. Caveat: that source is a third-party mirror of Samsung's S25+ release (one commit, 20 Sep 2026), and Samsung's own download could not be reached on 2 December to compare. *Corrected 3 Dec 2026 (`kernel_platform/common/arch/arm64/configs/gki_sec_defconfig` in GoRhanHee/android_kernel_samsung_sm8750_pa2q at `aa4ef59`, "Import S936NKSU5BYI3 Kernel Source", and in ravindu644/-android_kernel_sm_s931b, the Galaxy S25 SM-S931B release, at `f51ca7b`: the same file, blob `324f5cda`; the mirror's history; chain D10.49, O10.9):* the other way round. Samsung's own config switches them on: `CONFIG_UH`, `RKP`, `KDP`, `FIVE`, `PROCA`, `GAF`, `SECURITY_DEFEX` (with `DEFEX_USER`, `DTM`, `IMR` and `IMR_V2`) and `CRYPTO_SKC_FIPS` are set to `y`, beside DSMS, KUMIHO and KNOX_NCM [doc: Galaxy S25+ and S25 kernel source, `gki_sec_defconfig`]. This report read the file at the mirror's head, `72b1dfe`, after the mirror's uploader had turned them off: the mirror has fourteen commits, not one, and after the import the uploader added a `gorhanhee_defconfig` headed "Disable Samsung anti-root protection", then changed `gki_sec_defconfig` in three commits of 19–20 Sep 2026 (`a62fa9c`, `0fd2e5b`, `72b1dfe`). So Samsung's S25+ kernel builds these protections, and this source no longer contradicts the first draft's "DEFEX and RKP stop even root processes". That the Fold 7's kernel does the same is [inferred] from the shared vendor tree; the Fold 7's own SM-F966U package, read from a mirror since 5 Dec (chain D10.120), has not been checked for these options, and Samsung's SM-F966U1 package is unread (chain O10.9, O10.18). These facts are read in source code, so their label is [doc] (Galaxy S25 and S25+ kernel source), not the [8E] this section gave them (chain D10.49).
- **SELinux:** the build enforces it (`ro.build.selinux.enforce=1`). The property dump also shows `ro.boot.selinux=permissive`, which is only the boot loader's request; a production build ignores it [F7-other: property dump; inferred]. `adb shell getenforce` should print `Enforcing`.
- **The OEM-unlock flag:** `ro.boot.other.locked=1` (the boot loader passes it as `androidboot.other.locked=1`) tells Settings to hide the OEM unlocking switch [report: SammyGuru, Android Authority, Jul 2025]. The Fold 7's dump has it set [F7-other: property dump].

## 1.5 Unlocking and custom firmware, December 2026

- **US SM-F966U and SM-F966U1:** never unlockable [report].
- **Every other Fold 7 (SM-F966B, N, 0, W):** One UI 8 removed the OEM unlocking switch worldwide. Android Authority checked its own non-US Fold 7 and found no switch [report: Android Authority, 27 Jul 2025], and GSMArena reports that the unlock code itself was removed, not just the switch [report: GSMArena, 28 Jul 2025].
- **The one Samsung exception** is the Galaxy XR headset, which has a working OEM unlocking switch [report: Android Authority, 24 Oct 2025; SamMobile, 26 Oct 2025].
- **Result:** no official root, custom kernel, GSI, TWRP or LineageOS for any Fold 7. Projects that root Samsung phones through security bugs exist [report]; they are out of scope, they stop working after monthly patches, and they break this repository's rules.

## 1.6 How updates arrive

- **Over the air:** Settings › Software update › Download and install. With A/B slots the update installs in the background and a restart switches slots.
- **Smart Switch (PC/Mac) and Odin / odin4 (Linux)** flash full packages in Download mode. Neither can go below the phone's binary.
- **The recovery menu lost its tools in February 2026.** Samsung's February 2026 security updates removed *Apply update from ADB*, *Apply update from SD card*, *Wipe cache partition*, *View recovery logs*, *Run graphics test* and *Run locale test*; only *Reboot system now*, *Wipe data/factory reset* and *Power off* remain [report: 9to5Google, 27 Feb 2026, citing GalaxyClub; Samsung Community posts, Mar 2026; Sammy Fans lists the Fold 7]. On the SM-F966U1 that is build F966U1UES8AZB6 (26 Feb 2026) and later [inferred from the dates]. The first draft still offered "Apply update from ADB"; on current firmware it is gone. The owner's phone keeps the old menu only if its build predates UES8AZB6. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* it does: `f7 doctor` read F966U1UES5AYJ3 (27 Oct 2025) on 2 Dec, so the phone should still have the full menu [inferred from the dates]; nobody has looked.
- **"Optimizing apps" after an update:** ART recompiles apps for the new system, so first launches are slower. GameNative's and Banana Native's native code is not recompiled, but a new GPU driver starts every Vulkan pipeline cache empty (STATE.md: "a new driver empties Banana Native's pipeline cache").

## 1.7 Every SM-F966U1 build, and the binary in each

From Samsung's own update page for the SM-F966U1 (18 builds, read 2 Dec 2026) [doc], plus one build that only samdb lists [doc: samdb]:

| Build | Released | Patch | Binary | One UI |
|---|---|---|---|---|
| UES2AYGG | 1 Aug 2025 | Jul 2025 | 2 | 8.0 |
| UES3AYH1 | 25 Aug 2025 | Aug 2025 | 3 | 8.0 |
| UEU4AYI1 | 15 Sep 2025 | Sep 2025 | 4 | 8.0 |
| UES5AYJ3 | 27 Oct 2025 | Oct 2025 | 5 | 8.0 |
| UES6AYK9 | 20 Nov 2025 | Nov 2025 | 6 | 8.0 |
| UES6AYKF | 11 Dec 2025 | Dec 2025 | 6 | 8.0 |
| UES7AZA1 | 19 Jan 2026 | Jan 2026 | 7 | 8.0 |
| UES8AZB6 | 26 Feb 2026 | Feb 2026 | 8 | 8.0 (short recovery menu from here) |
| UES8AZC1 | 23 Mar 2026 | Mar 2026 | 8 | 8.0 |
| UES9AZC8 | 14 Apr 2026 | Apr 2026 | 9 | 8.0, the last |
| UEU9BZDN | 13 May 2026 | Apr 2026 | 9 | 8.5 |
| UESABZE3 | 26 May 2026 | May 2026 | 10 (A) | 8.5 |
| UEUABZF1 | 16 Jun 2026 | Jun 2026 | 10 (A) | 8.5 |
| UESBBZG3 | 15 Jul 2026 | Jul 2026 | 11 (B) | 8.5 |
| UESCBZH3 | 1 Sep 2026 | Aug 2026 | 12 (C) | 8.5, the last on Android 16 |
| UEUCCZIH | 6 Oct 2026 | Sep 2026 | 12 (C) | 9 (Android 17) |
| UESDCZJ1 | Oct 2026 (samdb only) | Oct 2026 | 13 (D) | 9 |
| UEUDCZJB | 5 Nov 2026 | Oct 2026 | 13 (D) | 9 |
| UESECZK2 | 17 Nov 2026 | Nov 2026 | 14 (E) | 9, the newest on 2 Dec |

- **The binary rose almost every month**, not in the jumps the first draft gave ("9 → 11 → 12 → 13 → 14" skipped 10). W12's "9 through 12 to 14" was a summary, not a full list.
- **The owner's phone** runs One UI 8.0 (its driver is the launch driver, and its log says Android 16), so it is on one of the first ten builds, binary 2 to 9 [inferred]. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* read on 2 Dec: `f7 doctor` found F966U1UES5AYJ3 (27 Oct 2025, October 2025 patch), binary 5 [F7]. Two update steps keep the binary: the first One UI 8.5 build (UEU9BZDN) and the first One UI 9 build (UEUCCZIH) (W12).
- **Samsung's page writes "B(Android 16)" and "C(Android 17)".** Those letters are Android's own (B for 16, C for 17), not the build string's One UI letter: UES9AZC8 is One UI 8.0 (letter A in the build string) on "B(Android 16)".

## 1.8 Reading a build string

F966U1UESECZK2, decoded [doc: samdb's guide; the One UI letters match Samsung's page]:

| Characters | Value | Meaning |
|---|---|---|
| F966U1 | model | SM-F966U1, US unlocked |
| UE | market | US unlocked builds read UE; carrier SM-F966U builds read SQ |
| S | update type | S = security update, U = feature or OS update |
| E | bootloader binary | 1–9, then A = 10, B = 11, C = 12, D = 13, **E = 14** |
| C | One UI major | A = 8.0, B = 8.5, **C = 9** |
| Z | year | V = 2022 … Y = 2025, **Z = 2026** |
| K | month | A = January … **K = November**, L = December |
| 2 | build | the build's sequence within that month |

## 1.9 Support window and the One UI 9 timeline

- **Security updates until 31 July 2032**, as Samsung publishes it for the model [report: samfrew]; Samsung's policy for this generation is seven OS upgrades and seven years of security updates [vendor]. Builds have come almost every month since launch (table above).
- **One UI 8.5** reached the SM-F966U1 on 13 May 2026 [doc: Samsung's update page]; the first draft's 6 May was another region's date.
- **One UI 9:** the beta opened to the Fold 7 on 1 Sep 2026 in India, Korea, the UK and the US [vendor: Samsung Mobile Press]. Samsung's Korean update page dates the first stable build, F966NKSUCCZIH with the 5 September patch, **28 Sep 2026** [doc]; press reported it on 29 Sep. US carrier models followed from 2 Oct, India and Europe on 5–6 Oct, and the SM-F966U1 on 6 Oct [doc: Samsung's page; report].

## 1.10 Reading every version without root

- **Settings › About phone › Software information** shows the One UI version, Android version, Baseband version (CP), Kernel version, Build number (AP), Service provider software version (CSC), Google Play system update and Knox version.
- **Dialer codes:** `*#1234#` shows the AP, CP and CSC versions [report]. On a Galaxy S25 Ultra sold unlocked in the US (SM-S938U1), `*#0808#`, `*#9900#`, `*#0011#` and `*#2263#` opened and `*#73#` and `*#*#4636#*#*` did not [8E: XDA, Feb 2025]. Samsung's Auto Blocker can block dialer codes [report: MakeUseOf, Jul 2026]. Which open on the owner's SM-F966U1 is open question 9.
- **adb:** the property commands are in [chapter 05](05-reference-commands-glossary.md).
- **Codenames** [F7-other: property dump; DeviceInfoHW]:

| What | Value |
|---|---|
| Device | `q7q` |
| Board and platform | `sun` (Qualcomm's SM8750 platform) |
| Chip codename | `pakala` (`ril.qc.codename`) |
| Product, SM-F966B | `q7qxeea` |
| Product, SM-F966U | `q7qsqw` |
| Product, SM-F966U1 | `q7quew` |

## 1.11 Samsung's open source

- **The source portal could not be reached** (opensource.samsung.com answered HTTP 520 on 2 Dec 2026). To find the Fold 7's package: opensource.samsung.com › Mobile › search "SM-F966U1" › the package whose name matches your build number [lead].
- **The same-chip reference** is the Galaxy S25+ (codename pa2q) kernel release, mirrored on GitHub [8E: GoRhanHee/android_kernel_samsung_sm8750_pa2q, one commit, 20 Sep 2026]. *Corrected 3 Dec 2026 (the mirror's history, read with git; chain D10.49):* fourteen commits, not one. `aa4ef59` (19 Sep 2026) imports Samsung's S936NKSU5BYI3 source; thirteen commits by the uploader follow, up to `72b1dfe` (20 Sep), and three of them switch Samsung's kernel protections off in `gki_sec_defconfig` (section 1.4). Read Samsung's own files at `aa4ef59`. What is read there is source code, so its label is [doc] (Galaxy S25+ kernel source), not [8E] (chain D10.49). It has `kernel_platform/` (the generic kernel and Qualcomm's `msm-kernel`), `vendor/qcom/opensource/` (KGSL, the GPU device tree, `crosvm-gunyah`) and `build_kernel_GKI.sh`, which runs `prepare_vendor.sh sun perf gki` for the `pa2q_kor_singlex` target. Its compiler is **Clang r510928** (`CLANG_VERSION` in `build.config.constants`). The first draft's "clang-r510928" was right; its `stock_gki_defconfig` came from an unrelated third-party tree, not from Samsung.
- **Open and closed parts:** the kernel (the generic core, KGSL, WALT, thermal, cpufreq and Samsung's drivers) is GPL source. The Adreno user-mode driver with its LLVM-based shader compiler, the GPU, DSP, modem and Wi-Fi firmware, the camera HAL and most Qualcomm and Samsung HALs ship only as binaries [inferred].
- **On a locked phone the source is for reading:** KGSL's clock steps (`gpu_pwrlevels` in the GPU device tree), WALT and cpufreq, Samsung's `cpufreq_limit` (the likely mechanism behind CPU ceilings, chapter 02), thermal zones.

## 1.12 What the public repository may hold

You may publish: build strings, selected `getprop` lines (never a full dump: it holds serial numbers), kernel version strings, Vulkan and driver version strings, scripts that read the phone, and links to Samsung's source pages. Never commit: firmware files, `.img` or `.so` files, Adreno driver files (including the APKs of the updatable driver packages, chapter 02), Turnip builds you did not make, modem or `efs` dumps, keys, or `bugreport` archives (they hold personal data). Kernel source rebuilt from Samsung's GPL release may be published, but it adds nothing here: link to it.
