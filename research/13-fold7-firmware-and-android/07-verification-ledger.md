# 07 Verification ledger

> *Corrected 3 Dec 2026:* 11 statements below were overturned by later work; each is marked where it stands.

Every claim of the first draft, each unconfirmed point, deduction and lead in it, and what the check of 2 December 2026 found. The chapters (01–05) already carry the corrected text; this file shows the working. Sources are listed in [sources.md](sources.md).

**Verdicts**

| Verdict | Meaning |
|---|---|
| **confirmed** | The source says what the draft said |
| **corrected** | Partly wrong or out of date; the "Now" column has the corrected statement |
| **refuted** | Wrong |
| **answered** | Was an open question, a deduction or a lead; now has an answer |
| **phone** | Only the phone can settle what is left; [06](06-open-questions-answered.md) has the command |
| **lead** | Still unverified, and no source was found |
| **kept** | Background or reasoning not re-checked in this pass; no decision depends on it |

"Property dump" means the `getprop` output of an SM-F966U (the US carrier Fold 7) on One UI 8.0, build F966USQS8AZB6, posted on XDA in March 2026; only generic properties were used from it.

## Firmware

| ID | The draft said | Verdict | Now | Label and source |
|---|---|---|---|---|
| fw-01 | No official unlock for any Fold 7; One UI 8 removed the OEM unlocking switch worldwide | **confirmed** | The Fold 7's own properties show the lock flags set | [report: 9to5Google 26 Jul 2025; Android Authority 27 Jul 2025, which checked its own non-US Fold 7; GSMArena 28 Jul 2025]; [F7-other: property dump] |
| fw-02 | The boot loader no longer contains the unlock code | **confirmed** | As reported; cannot be checked without the boot loader | [report: GSMArena, SammyGuru] |
| fw-03 | The Galaxy XR is the only Samsung exception | **confirmed** | Working OEM unlocking switch on the headset | [report: Android Authority 24 Oct 2025; SamMobile 26 Oct 2025] |
| fw-04 | Binary chain 3 → 5 → 8 → 9 → 11 → 12 → 13 → 14 ("9 → 11 → 12 → 13 → 14"), refining W12's "9 → 12" | **corrected** | It rose almost monthly: 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14 (01, 1.7) | [doc: Samsung's SM-F966U1 page, 18 builds; samdb for UESDCZJ1] |
| fw-05 | The owner is on One UI 8.0, binary ≤ 9 (deduction) | **answered** | One UI 8.0, binary 2–9; `getprop ro.boot.rp` reads the binary. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* read: F966U1UES5AYJ3, binary 5 (`f7 doctor`, 2 Dec) | [F7: the 1 Dec log]; [F7-other: DeviceInfoHW]; [F7-other: property dump, `ro.boot.rp` matched its build]; [inferred] |
| fw-06 | Decoding F966U1UESECZK2 (UE/SQ, S/U, binary, One UI letter, year, month, build) | **confirmed** | Added: Samsung's page shows Android's letter ("B(Android 16)"), not the build string's One UI letter | [doc: samdb's guide; Samsung's page] |
| fw-07 | The Fold 7 uses virtual A/B (deduction, strong) | **phone** | A/B and dynamic partitions confirmed; "virtual" needs `getprop ro.virtual_ab.enabled` (Q2) | [F7-other: property dump]; [report: Sammy Fans 2 Aug 2025; Android Police Jan 2025] |
| fw-08 | Since the February 2026 patch the recovery shows three options and no Wipe cache partition | **confirmed** | Reboot system now, Wipe data/factory reset, Power off | [report: 9to5Google 27 Feb 2026, citing GalaxyClub; Samsung Community, Mar 2026] |
| fw-09 | Stock recovery "Apply update from ADB" accepts Samsung-signed OTA zips | **refuted** | Removed by the February 2026 updates (UES8AZB6 on); present only on older builds | same; dates [inferred] |
| fw-10 | Odin parts BL, AP, CP, CSC, HOME_CSC | **confirmed** | | [report] |
| fw-11 | The AP holds boot, vendor_boot, init_boot, dtbo, vbmeta; vendor_dlkm and system_dlkm exist | **confirmed** | Also a `pvmfw` partition | [report: GitHub issue #224, SM-F966W]; [F7-other: property dump] |
| fw-12 | The full BL contents (xbl, abl, hyp, tz …), inferred from other phones | **lead** | No public list for this model; reading it needs the firmware file, which stays out of the repo | [other] |
| fw-13 | Vendor partition at the Android 15 vendor API; `ro.vendor.api_level` = "35" | **corrected** | Vendor build Android 15 (AP3A.240905.015.A2, SDK 35); vendor API level **202404** | [F7-other: property dump]; [report: samfrew, "Vendor base Android 15" on 8.0, 8.5 and 9] |
| fw-14 | Samsung's own system image, "not QSSI as-is" | **refuted** | `ro.build.product=qssi_64`: built from Qualcomm's QSSI target | [F7-other: property dump] |
| fw-15 | efs, sec_efs and persist are never rewritten by updates (deduction) | **kept** | No source either way; the rule "never dump or commit them" stands | [inferred] |
| fw-16 | Gunyah on the Fold 7, or a Samsung RKP layer (lead) | **answered** | Gunyah is built in the same-chip source; the Fold 7 declares protected VMs; they very likely run on Gunyah | [8E: S25+ source]; [vendor: Qualcomm]; [F7-other: property dump]; [inferred] |
| fw-17 | TrustZone verifies Gunyah's trusted VMs | **kept** | Background only | [doc: Qualcomm blog, Aug 2024, as the draft read it] |
| fw-18 | Modem: Snapdragon X80 | **confirmed** | | [vendor: Qualcomm brief] |
| fw-19 | Wi-Fi and Bluetooth: FastConnect 7900 | **lead** | Qualcomm pairs the chip with 7900, but DeviceInfoHW reports "kiwi" (the 7800 family) on an SM-F966B and an SM-F966U1 | [vendor]; [F7-other: DeviceInfoHW] |
| fw-20 | LPDDR5X up to 5.3 GHz and UFS 4.0 | **confirmed** | Also: up to 24 GB | [vendor: Qualcomm brief] |
| fw-21 | GPU firmware: GMU, SQE, zap shader, signed, loaded by KGSL | **confirmed** | Named: `gen80000_sqe.fw`, `gen80000_gmu.bin`, `gen80000_zap.mbn`, `gen80000_aqe.fw` | [8E: S25+ KGSL source; OnePlus 13 file list] |
| fw-22 | Secure boot from fuses; AVB 2.0 with rollback indexes | **confirmed** | The Fold 7 reports `green` and `locked` | [doc]; [F7-other: property dump] |
| fw-23 | The Knox warranty bit blows for good with unofficial images | **confirmed** | `ro.boot.warranty_bit=0` on an untouched phone | [vendor]; [F7-other: property dump] |
| fw-24 | DEFEX, RKP and Samsung's kernel hardening stop privilege abuse, even by root | **corrected** | In the same-chip config UH, RKP, KDP, DEFEX, FIVE and PROCA are off; DSMS, KNOX_NCM and Kumiho are on. *Corrected 3 Dec 2026 (Samsung's `gki_sec_defconfig` at the S25+ mirror's import commit `aa4ef59` and in the S25 SM-S931B release at `f51ca7b`; chain D10.49, O10.9; [01](01-firmware.md), 1.4):* that was the mirror's head, after its uploader switched them off. Samsung's own config sets all six to `y`, with GAF and `CRYPTO_SKC_FIPS`, so the source does not contradict the draft; what the protections stop was not checked, and the Fold 7's own package is unread. Read in source, these facts are [doc] (Galaxy S25+ and S25 kernel source), not the [8E] in the next cell | [8E: S25+ source, third-party mirror]; [inferred for the Fold 7] |
| fw-25 | `ro.boot.other.locked=1` hides OEM unlocking, on every region since One UI 8 | **confirmed** | Set on the Fold 7 | [report: SammyGuru, Android Authority]; [F7-other: property dump] |
| fw-26 | SELinux enforcing | **confirmed** | The build enforces; `ro.boot.selinux=permissive` in the dump is only the boot loader's request | [F7-other: property dump]; [inferred] |
| fw-27 | Odin and Smart Switch cannot go below the binary ("SW REV CHECK FAIL") | **confirmed** | | [doc: samdb] |
| fw-28 | Seven OS upgrades and seven years of security updates, to about July 2032 | **confirmed** | Security support until 31 Jul 2032 | [vendor: Samsung]; [report: samfrew] |
| fw-29 | One UI 8.5 stable rollout from 6 May 2026 | **corrected** | For the SM-F966U1: 13 May 2026 (UEU9BZDN) | [doc: Samsung's page] |
| fw-30 | One UI 9 in Korea on 28 Sep 2026 (F966NKSUCCZIH, 5 Sep patch) | **confirmed** | The repository's note said 29 Sep (the press date); fixed | [doc: Samsung's Korean page] |
| fw-31 | `*#1234#` shows AP/CP/CSC; `*#0011#` and `*#9900#` are often limited on US firmware | **phone** | On an SM-S938U1, `*#0808#`, `*#9900#`, `*#0011#`, `*#2263#` opened; `*#73#`, `*#*#4636#*#*` did not; Auto Blocker can block codes (Q9) | [8E: XDA, Feb 2025]; [report: MakeUseOf, Jul 2026] |
| fw-32 | Codenames: board `sun`, device `q7q`, `q7qsqw` (U), `q7qxeea` (B) | **confirmed** | Added: chip codename `pakala`; `q7quew` for the U1 | [F7-other: property dump; DeviceInfoHW] |
| fw-33 | Samsung's source portal layout; look up SM-F966U1 there (lead) | **corrected** | The portal answered HTTP 520 on 2 Dec; the same-chip S25+ release (mirrored) shows the layout | [8E: mirror]; [lead] |
| fw-34 | Kernel 6.6.57 (8.0) and 6.6.98 (8.5); One UI 9 "very likely 6.6.12x", from a Galaxy S25+ | **answered** | 6.6.127-android15-8, read from the Fold 7's own One UI 9 firmware | [report: samfrew] |
| fw-35 | Toolchain "Samsung clang-r510928" and `stock_gki_defconfig` (community lead) | **corrected** | r510928 confirmed in Samsung's S25+ source; `stock_gki_defconfig` is a third-party tree's name | [8E: S25+ source] |
| fw-36 | No updatable GPU driver; drivers arrive only with firmware | **corrected** | The firmware declares production and pre-release driver packages; both are preinstalled on an SM-F966W; Samsung's is a placeholder; no driver has shipped through them | [F7-other: property dump]; [report: BAYTON]; [doc: AOSP] |
| fw-37 | Google Play system updates are monthly; the November 2026 update reached Galaxy phones | **confirmed** | The October update too | [report: Android Authority; SammyGuru; Sammy Fans] |
| fw-38 | Remote Test Lab lists Galaxy Z Fold7 units | **lead** | The public page features the Fold8, Flip8 and S26 Ultra; the list needs sign-in (Q14) | [doc: developer.samsung.com] |
| fw-39 | The owner's driver string matches the launch firmware worldwide | **confirmed** | Also on an SM-F966U1 | [F7-other: DeviceInfoHW] |
| fw-40 | S25 lineage: 512.800.64 on Android 17 (SM-S931B); a June 2026 driver 0603ba43d2 with compiler E031.47.18.56 (SM-S938B) | **kept** | Consistent with W12: the Fold 7's One UI 9 driver is 0603ba43d2 | [8E: as the draft read it] |
| fw-41 | Monthly security bulletins at security.samsungmobile.com | **kept** | | [doc] |
| fw-42 | After an update, "optimizing apps" recompiles app code; native code is untouched | **kept** | Added: a new driver empties Vulkan pipeline caches (STATE.md) | [doc]; [inferred] |

## Architecture

| ID | The draft said | Verdict | Now | Label and source |
|---|---|---|---|---|
| arch-01 | 2 × 4.47 GHz + 6 × 3.53 GHz, 384–4473 MHz, r3p4/r4p4 | **confirmed** | Added: Qualcomm part 0x001, r3p4; governor `walt`; FEX names the host "Oryon-1" | [F7-other: DeviceInfoHW; Geekbench]; [F7: the DirectX 12 probe] |
| arch-02 | 12 MB L2 per cluster, 8 MB system cache, no L3 | **confirmed** | 24 MB of L2 in all; L1 192 KB (prime) and 128 KB (performance) | [report] |
| arch-03 | Part number SM8750-AC (PhoneDB) against SM8750-AB (Qualcomm) | **lead** | Unresolved; no effect on code | [vendor]; [report] |
| arch-04 | Adreno 830, 160–1200 MHz | **confirmed** | Fifteen clock steps; chip ID 0x44050001 matches the Fold 7's database entry | [8E: S25+ GPU device tree]; [F7-other: FauxVkDB, another owner's SM-F966U] |
| arch-05 | A tile-based GPU with GMEM, UBWC, LRZ and hardware ray tracing | **confirmed** | GMEM is 12 MB; through VKD3D in GameNative the owner's phone reports ray tracing tier 0 | [vendor]; [8E]; [F7: probe] |
| arch-06 | Main 8.0" 2184 × 1968 and cover 6.5" 2520 × 1080, up to 120 Hz; the cover's lowest rate is open | **answered** | Both panels 1–120 Hz; 368 and 422 ppi | [vendor: Samsung Newsroom] |
| arch-07 | GKI android15-6.6, KMI android15-8, on 8.0, 8.5 and (inferred) 9 | **confirmed** | One UI 9 now read from the Fold 7 | [report: samfrew] |
| arch-08 | WALT on EAS, KGSL with devfreq (inferred) | **confirmed** | `SCHED_WALT=m`; Geekbench reports `walt` | [8E: source]; [F7-other: Geekbench] |
| arch-09 | 4 KB pages; a 39-bit address space is "typical" (inferred) | **confirmed** | 4 KB from the properties; 39 bits from the kernel config | [F7-other: property dump]; [8E: source]; [inferred] |
| arch-10 | The vendor stays at the Android 15 API even on One UI 9 (inferred) | **confirmed** | | [report: samfrew] |
| arch-11 | HALs mostly AIDL; VINTF manifests | **kept** | | [doc] |
| arch-12 | Driver files `vulkan.adreno.so`, `libllvm-qcom.so`, `libllvm-glnext.so` (inferred) | **answered** | Confirmed on a same-chip phone, plus `libllvm-qgl.so`, `libgsl.so` and the `egl/` files; the Fold 7's own list is Q7 | [8E: OnePlus 13 list] |
| arch-13 | A recent S25 Ultra driver's compiler is E031.47.18.56 | **kept** | Added: the owner's is E031.47.18.30 | [8E: Bevy issue #26691, not re-read]; [F7: the 1 Dec log] |
| arch-14 | ANGLE: optional on Android 15+; Android 17 adds a "prefer ANGLE" flag; Pixel 11 default; Fold 7 system GLES open; read `ro.gfx.angle.supported` | **answered** | System GLES is Adreno's; the flag is the meta-data `com.android.graphics.driver.prefer_angle`; `ro.gfx.angle.supported` does not exist | [F7-other: property dump]; [doc: AOSP]; [report: Android Authority 28 Sep 2026] |
| arch-15 | Android 17 brings a generational GC to ART | **lead** | Not re-checked; left out of the chapters. The Fold 7 runs ART's userfaultfd collector | [lead]; [F7-other: property dump] |
| arch-16 | ART is a Mainline APEX, updated monthly on Galaxy phones | **confirmed** | Added: ART's settings on the Fold 7 | [doc]; [report]; [F7-other: property dump] |
| arch-17 | DeviceStateManager states; `cmd device_state print-states` / `state` | **phone** | Full command syntax confirmed; the Fold 7's list is Q11 | [doc: AOSP] |
| arch-18 | Fold and unfold recreate the activity unless `configChanges` keeps it | **confirmed** | | [doc] |
| arch-19 | Settings › Display › "Continue apps on cover screen" | **confirmed** | Added: Samsung's Android 16 restart bug and its Screen zoom workaround | [doc: Samsung US and Japan support; Samsung troubleshooting page, 29 Jan 2026] |
| arch-20 | Android 17 stops API-37 apps opting out of resizability | **kept** | Narrowed: it applies only to apps that target 36 or 37; GameNative targets 28 | [report, as the draft read it] |
| arch-21 | Game Booster, Gaming Hub and Good Lock update through Galaxy Store; SSRM comes with firmware | **kept** | | [inferred] |
| arch-22 | `untrusted_app` against `untrusted_app_27` by target SDK | **confirmed** | | [doc] |
| arch-23 | The app seccomp filter blocks key-management calls and some `clone` flags | **corrected** | A per-call filter; the key calls are not in Bionic's list at all; no clone-flag filtering found | [doc: Bionic] |
| arch-24 | 64-bit only, no AArch32 | **confirmed** | `ro.product.cpu.abilist32` is empty | [F7-other: property dump]; [report: samfrew] |
| arch-25 | Apps may use `/dev/kgsl-3d0` under SELinux | **confirmed** | Every app domain except isolated processes | [doc: sepolicy `app.te`] |
| arch-26 | Hinge sensing feeds DeviceStateManager | **kept** | | [inferred] |
| arch-27 | RAM Plus is LMKD with zram | **corrected** | zram, and the kernel can write it back to storage (`ZRAM_WRITEBACK=y`), which may be what Samsung's "uses storage" means (Q18). *Corrected 3 Dec 2026 (`oem/sun_sec.config` line 42 at the S25+ mirror's import commit `aa4ef59` and in two Galaxy S25 releases, at `f51ca7b` (SM-S931B) and `f43746f`; chain D10.17):* that is Samsung's own config, read in source, so [doc] (Galaxy S25 and S25+ kernel source), not [8E]; for the Fold 7 [inferred] | [report: SamMobile Apr 2025]; [8E: source] |
| arch-28 | Samsung's perf HAL and SSRM clamp clocks (research/fps) | **kept** | Added: Samsung's `cpufreq_limit` driver is built (`CPU_FREQ_LIMIT=m`), the likely mechanism for CPU caps. *Corrected 3 Dec 2026 (`oem/sun_sec.config` line 73 at the S25+ mirror's import commit `aa4ef59` and in two Galaxy S25 releases, at `f51ca7b` (SM-S931B) and `f43746f`; chain D5.49, D10.51):* read in source, so [doc] (Galaxy S25 and S25+ kernel source), not [8E]; for the Fold 7 [inferred] | [8E: source]; [inferred] |

## How it is programmed

| ID | The draft said | Verdict | Now | Label and source |
|---|---|---|---|---|
| prog-01 | No Rust in Samsung's kernel modules (inferred) | **confirmed** | No Rust drivers in the S25+ source | [8E] |
| prog-02 | MTE: not known on Oryon; check `HWCAP2_MTE` | **answered** | Absent: not in LLVM's `oryon-1` model, not in the SM8750's flag table, not on first-generation Oryon; the phone confirms (Q4). *Corrected 3 Dec 2026 ([06](06-open-questions-answered.md), answer 4):* the phone's own `Features` line is not read yet | [doc: LLVM]; [8E: hrw `arm-socs-table`, via report 03 B5]; [other] |
| prog-03 | Google's Bazel migration was "scaled back" | **corrected** | Cancelled; Soong and Make stay | [report] |
| prog-04 | Kernels build with Kleaf (Bazel) | **confirmed** | Since Android 13; Samsung's `build_kernel_GKI.sh` runs it | [doc]; [8E] |
| prog-05 | Samsung's kernel uses clang-r510928 (report) | **confirmed** | `CLANG_VERSION` in `build.config.constants` | [8E: source] |
| prog-06 | Android 16 and 17 builds use newer Clang prebuilts (inferred) | **answered** | clang-r547379 (Android 16) and clang-r584948 (Android 17) | [doc: AOSP] |
| prog-07 | NDK r30: 8 Sep 2026, clang-r574158c, Clang 21.0.0, max API 37 | **corrected** | clang-r574158c and API 37 confirmed; the date and "Clang 21" were not found in a primary source. *Corrected 3 Dec 2026 (tag `r30` of github.com/android/ndk; the NDK wiki, commit `1ffc0f5`; AOSP's Clang prebuilts, tag `ndk-r30`; chain D10.53):* both found: r30 was tagged and listed as the 2026 LTS on 8 Sep 2026, and clang-r574158c is Clang 21.0.0, so the draft was right in full [doc] | [doc: NDK changelog]; [lead] |
| prog-08 | NDK r29 used clang-r563880c | **confirmed** | | [doc] |
| prog-09 | `-mcpu=oryon-1` works from LLVM 19, so NDK r28 and newer | **corrected** | NDK r29 or newer: r28's Clang base commit has no Oryon. *Corrected 3 Dec 2026 (the NDK wiki's `Changelog-r28.md`; AOSP's Clang prebuilts, branch `ndk-r28-release`; chain D10.52, D10.53):* now read in the source of the shipped r28 Clang builds: r28, r28b and r28c ship clang-r530567b, d and e, all from 3b5e7c83 with no CPU cherry-pick, and that LLVM's driver makes an unknown `-mcpu` an error [doc]; no compiler was run, so that they reject the flag is [inferred]. r29 has been on the NDK's unsupported list since 8 Sep 2026: build with r30 | [doc: LLVM]; [inferred, strong] |
| prog-10 | LLVM's `oryon-1` is based on Armv8.6-A (PR #91022, May 2024) | **confirmed** | Merged 6 Jun 2024 as commit 6b9753a0; full feature list in 04 | [doc: LLVM] |
| prog-11 | NanoReview and CPU-Monkey give Armv8.7-A | **lead** | Unresolved; no effect on compiler flags | [report] |
| prog-12 | Expected: FP16, LSE/LSE2, LRCPC/LRCPC2, AES/SHA, probably SHA3/SHA512, dotprod, i8mm, bf16, FlagM, PAC, BTI; MTE and LRCPC3 to check | **answered** | All present in the SM8750's flag table; LRCPC3 absent. The first draft missed that report 03 (B5) already had the table; the phone confirms (Q4). *Corrected 3 Dec 2026 ([06](06-open-questions-answered.md), answer 4):* the phone's own `Features` line is not read yet | [8E: hrw `arm-socs-table`, via report 03 B5]; [other]; [doc] |
| prog-13 | No SVE/SVE2, no SME (inferred), no AArch32 | **confirmed** | | [doc: LLVM]; [F7-other: property dump] |
| prog-14 | FEX: aligned LRCPC loads match regular loads "on Oryon" | **corrected** | Measured on Oryon 3 (Snapdragon X2 Elite), not on this chip | [other: FEX] |
| prog-15 | FEX 2404's TSO advice; FEX #4484 stall | **confirmed** | | [doc]; [report] |
| prog-16 | Qualcomm's best practices (GMEM, UBWC, LRZ, pre-rotation, the LTO bit) | **corrected** | Confirmed against Qualcomm's source; LRZ conditions stated exactly; added depth formats and uniform buffers over push constants | [doc: Qualcomm] |
| prog-17 | Use `VK_QCOM_tile_memory_heap` / `tile_shading` | **refuted** | Not on any stock Samsung driver; only Qualcomm's 891.14 package | [8E: FauxVkDB, S25-family phones and a OnePlus 13]; [F7-other: FauxVkDB, another owner's SM-F966U]; W12 |
| prog-18 | dex2oat filters `verify`, `speed-profile`, `speed`, `everything` | **corrected** | Supported: `verify`, `speed-profile`, `speed` (and `quicken` up to Android 11) | [doc: source.android.com] |
| prog-19 | Pipeline caches are keyed by UUID and driver version; a driver update empties them | **confirmed** | | [doc: Vulkan]; STATE.md |
| prog-20 | Monthly security releases, a One UI release each year, driver drops with One UI releases | **confirmed** | 800.39 → 800.64.7 → 800.64.8; One UI releases about every six months | [doc: Samsung's page]; [F7-other: W12, other owners' Fold 7 logs] |
| prog-21 | Kernel build steps and outputs; cannot be flashed | **kept** | | [inferred] |

## Coding

| ID | The draft said | Verdict | Now | Label and source |
|---|---|---|---|---|
| code-01 | Android Studio runs on ChromeOS through Linux | **confirmed** | Intel i5-class or better recommended; ARM support unclear | [doc] |
| code-02 | Pin `ndkVersion "30.0.16248370"` (r30 LTS) | **lead** | Not confirmed; read the version from the SDK Manager. *Corrected 3 Dec 2026 (the NDK wiki's `Home.md`, commit `1ffc0f5`; chain D10.53):* confirmed: r30 is `30.0.16248370`, the 2026 LTS since 8 Sep 2026 [doc]; pin it | [lead] |
| code-03 | JDK 17+ for AGP 8.x and 9.x | **confirmed** | AGP 9.1.1: JDK 17, Gradle 9.3.1, default NDK 28.2.13676358; AGP 9.4: Gradle 9.6.0, API 37 | [doc: AGP release notes] |
| code-04 | Developer options › Wireless debugging › Pair device with pairing code; `adb pair`, `adb connect` | **confirmed** | Added: Build number seven times shows Developer options | [doc] |
| code-05 | The launch driver is Vulkan 1.3 and later firmware drivers reach 1.4 (inferred) | **corrected** | 1.3.284 on the owner's phone; every stock driver through June 2026 is 1.3.284 | [F7: the 1 Dec log]; [8E: FauxVkDB, other Adreno 830 phones]; [F7-other: FauxVkDB, another owner's SM-F966U] |
| code-06 | `VK_QCOM_queue_perf_hint` is absent (W12) | **confirmed** | | W12 |
| code-07 | Turnip on the A830: use `TU_DEBUG=sysmem` | **corrected** | Only if an A830 looks glitchy; still experimental (Dec 2026) | [report: Banners-Turnip, 2 Dec 2026] |
| code-08 | A830 Android support not upstream (Jan 2026); community builds sysmem-only because GMEM hangs | **corrected** | Upstream since Mesa 26.1.0 (README.md corrections log); community A8xx builds still experimental; MR 46551 is not a GMEM fix | [report]; [doc: Mesa] |
| code-09 | Banners-Turnip Mesa 26.3.0, Vulkan 1.4.363 (Sep 2026) | **corrected** | Newest: v27.0.0-20261202, Vulkan 1.4.368 | [report] |
| code-10 | Play requires 16 KB support for targets 35+ from 1 Nov 2025; build with NDK r28+, AGP 8.5.1+ | **confirmed** | Added: from 1 Feb 2027 no updates without it; the system image is built 16 KB-ready | [doc]; [F7-other: property dump] |
| code-11 | Target SDK 35 is the current Play floor | **corrected** | 36, since 31 Aug 2026 | [doc: Play Console Help] |
| code-12 | Target SDK 28 triggers warnings and blocks on newer Android | **corrected** | On this phone a warning shows only below 28; installs are refused below 24 | [F7-other: property dump]; [doc] |
| code-13 | Frame pacing, audio and input APIs | **kept** | Added: which ADPF features the owner's phone offers | [doc]; [F7: the 1 Dec log] |
| code-14 | Fold and unfold: `configChanges`, recreate the swapchain and `VkSurfaceKHR`, keep the `VkDevice` | **confirmed** | | [doc] |
| code-15 | "Samsung Performance SDK" is a lead | **answered** | The Galaxy Performance SDK 1.0.0, `com.samsung.sdk.sperf` | [doc: Samsung Developers] |
| code-16 | `adb install -r -d` allows a downgrade | **corrected** | `-d` works only for debuggable apps or debuggable builds | [doc] |
| code-17 | Signature schemes v2, v3, v4; keystore as a GitHub Actions secret | **kept** | | [doc] |
| code-18 | Perfetto GPU counters depend on the vendor's producer (inferred) | **phone** | The producer library is in a same-chip vendor image; Q17 checks the Fold 7 | [8E] |
| code-19 | Android GPU Inspector on a retail Adreno 830 is uncertain | **lead** | | [lead] |
| code-20 | Snapdragon Profiler often works on retail phones for debuggable apps | **corrected** | Its layer is in a same-chip vendor image; power profiling needs root and SELinux off | [8E]; [doc: Qualcomm] |
| code-21 | simpleperf and RenderDoc for debuggable or profileable apps | **kept** | | [doc] |

## Reference commands

| ID | The draft said | Verdict | Now | Label and source |
|---|---|---|---|---|
| ref-01 | `ro.build.display.id` reads `BP2A….F966U1UES…` | **confirmed** | `BP2A.250605.031.A3.F966USQS8AZB6` on an SM-F966U | [F7-other: property dump] |
| ref-02 | `ro.build.id` is `BP2A.250605.031.A3` | **confirmed** | One UI 8.5 `BP4A.251205.006`, One UI 9 `CP2A.260605.016` | [F7-other: property dump]; [report: samfrew] |
| ref-03 | `ro.build.version.oneui` 80000 means 8.0 (inferred format) | **confirmed** | | [F7-other: property dump] |
| ref-04 | `ro.vendor.api_level` reads 35 (inferred) | **corrected** | 202404 | [F7-other: property dump] |
| ref-05 | `getconf PAGESIZE` | **confirmed** | `PAGE_SIZE` works too | [doc: toybox] |
| ref-06 | `cmd gpu vkjson` (if present) | **confirmed** | Present; also `cmd gpu vkprofiles` and `dumpsys gpu --gpudriverinfo`, `--gpustats`, `--gpumem`, `--gpuwork` | [doc: AOSP] |
| ref-07 | `pm list packages --apex-only --show-versioncode` | **confirmed** | | [doc] |
| ref-08 | `getprop ro.gfx.angle.supported` | **refuted** | Not an Android property; use `ro.hardware.egl` and `persist.graphics.egl` | [doc: AOSP] |
| ref-09 | `cat /sys/class/kgsl/kgsl-3d0/gpuclk` may be denied | **phone** | An app can read it on this phone; the shell is Q13. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* the shell cannot read it on this firmware (`f7 doctor`, 2 Dec) | [F7: Banana Native, 1 Dec] |
| ref-10 | `MemTotal: 15466… kB` | **confirmed** | 15,103 MiB | [F7] |

## Counts

| Verdict | Firmware | Architecture | Programmed | Coding | Reference | All |
|---|---|---|---|---|---|---|
| confirmed | 20 | 14 | 9 | 6 | 7 | 56 |
| corrected | 7 | 2 | 6 | 8 | 1 | 24 |
| refuted | 2 | 0 | 1 | 0 | 1 | 4 |
| answered | 3 | 3 | 3 | 1 | 0 | 10 |
| phone | 2 | 1 | 0 | 1 | 1 | 5 |
| lead | 3 | 2 | 1 | 2 | 0 | 8 |
| kept | 5 | 6 | 1 | 3 | 0 | 15 |
| **claims** | **42** | **28** | **21** | **21** | **10** | **122** |

Of the 122, 28 were wrong or out of date (corrected or refuted), 10 open points now have answers, and 13 remain open: 5 for the phone and 8 leads with no source either way. The phone's own log answered the most-asked one, the Vulkan version. *Corrected 3 Dec 2026 (ref-09, prog-07, code-02; [STATE.md](../STATE.md), "The phone"; chain D10.53):* 27 were wrong or out of date, since prog-07 was right in full, and 11 remain open: 4 for the phone, since `f7 doctor` (2 Dec) answered ref-09, and 7 leads, since code-02 is confirmed. The verdict column and the counts above keep the check of 2 December.
