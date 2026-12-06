# research/13-fold7-firmware-and-android, link 10: firmware files, support dates, One UI's layers and Samsung's SDK

> **Slice:** `research-13-fold7-firmware-and-android-link10` · **Prefix:** `XF` · **Sections:** 10 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 9 data lines

> **Folded into the chain on 6 Dec 2026:** XFD1 is chain D25.27, XFD2 D25.28 (relabelled [report]: another owner's dump), XFD3 D25.29, XFD4 D25.30, XFD5 D25.31, XFD6 D25.32 (D16.33 already carries the phone's find as D22.22), XFD7 D25.33, XFD8 D25.34, XFD9 D25.35, XFL1 L25.9, XFL2 L25.8; sections 2.3, 3.1, 3.5 and 5.2 staged nothing new and are cited from M25.4.

The firmware study's chapters are mostly held in link 10 already (vendor API, kernel hardening, seccomp, ANGLE, the build list); what is new is the Odin file layout, the support end date and One UI 9's rollout dates, what of One UI updates outside firmware, and the Galaxy Performance SDK's API. Its section 4.5 names the SDK's native library, `libperfsdk.performance.samsung.so`, which D16.33 says no public source names; the phone's own doctor run of 3 Dec (RD4, fold7-runs inbox) found that library present, so D16.33's "in no public source" is the older line.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 1.1 The update package | [research/13-fold7-firmware-and-android/01](../../research/13-fold7-firmware-and-android/01-firmware.md), section 1.1 | XFD1, XFD2 | D10.4 |
| 1.9 Support window and the One UI 9 timeline | [research/13-fold7-firmware-and-android/01](../../research/13-fold7-firmware-and-android/01-firmware.md), section 1.9 | XFD3, XFD4 | D10.4, D10.40 |
| 2.3 Treble: the vendor interface | [research/13-fold7-firmware-and-android/02](../../research/13-fold7-firmware-and-android/02-android-architecture.md), section 2.3 | nothing new: the vendor side frozen at Android 15 (202404) and the HALs are held | D10.8, L10.3, C10.3 |
| 2.7 One UI's layers | [research/13-fold7-firmware-and-android/02](../../research/13-fold7-firmware-and-android/02-android-architecture.md), section 2.7 | XFD5 | D5.47, D4.1 |
| 3.1 Languages and hardening | [research/13-fold7-firmware-and-android/03](../../research/13-fold7-firmware-and-android/03-how-it-is-programmed.md), section 3.1 | nothing new for games: MTE's absence on Oryon and the kernel hardening are held | L10.11, D10.19, D10.20, D10.49 |
| 3.2 Build systems | [research/13-fold7-firmware-and-android/03](../../research/13-fold7-firmware-and-android/03-how-it-is-programmed.md), section 3.2 | XFD8 | D10.50 |
| 3.5 Kernel programming on this phone (study only) | [research/13-fold7-firmware-and-android/03](../../research/13-fold7-firmware-and-android/03-how-it-is-programmed.md), section 3.5 | nothing new: the S25+ mirror, its commits and the source-only route are held | D10.50, D10.51, D11.46, D11.12, D10.18 |
| 4.5 Samsung's developer resources | [research/13-fold7-firmware-and-android/04](../../research/13-fold7-firmware-and-android/04-coding-for-it.md), section 4.5 | XFD6 | D16.33, D4.13, D10.42 |
| 5.2 Glossary | [research/13-fold7-firmware-and-android/05](../../research/13-fold7-firmware-and-android/05-reference-commands-glossary.md), section 5.2 | nothing new: definitions of terms, no figures or settings | — |
| 2. Other corrections and findings that matter | [research/13-fold7-firmware-and-android/README](../../research/13-fold7-firmware-and-android/README.md), section 2 | XFD7, XFD9 | D13.31, D10.26, D10.37, D10.18, L10.18, D10.49, D10.24, O10.1 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XFD1 | Samsung firmware comes as five Odin files: BL (boot chain, carries the bootloader binary, which never goes down), AP (Android: `boot`, `init_boot`, `vendor_boot`, `dtbo`, `vbmeta` and the `super` image), CP (modem), CSC (region and carrier settings; flashing it erases the phone) and HOME_CSC (the same settings, keeping data). | [report] | report | [research/13-fold7-firmware-and-android/01](../../research/13-fold7-firmware-and-android/01-firmware.md), section 1.1 | link 10; adds to D10.4 (the binary): any reflash of the phone uses HOME_CSC to keep saves |
| XFD2 | An SM-F966U's properties (One UI 8.0, a dump posted on XDA, not this phone) name the `vendor_dlkm`, `system_dlkm` and `pvmfw` (protected-VM firmware) partitions. | [F7-other] (an SM-F966U's property dump posted on XDA) | report | [research/13-fold7-firmware-and-android/01](../../research/13-fold7-firmware-and-android/01-firmware.md), section 1.1 | link 10; another SM-F966U, not the owner's; kernel modules (the GPU's among them) ship in `vendor_dlkm`, so only firmware changes them |
| XFD3 | Galaxy Z Fold 7 security updates until 31 Jul 2032 (samfrew's listing); Samsung's policy for this generation is seven OS upgrades and seven years of security updates. | [report] | report | [research/13-fold7-firmware-and-android/01](../../research/13-fold7-firmware-and-android/01-firmware.md), section 1.9 | link 10; the window in which a driver change by update stays possible |
| XFD4 | One UI 9 for the Fold 7: the beta opened on 1 Sep 2026 in India, Korea, the UK and the US (Samsung Mobile Press); Korea's first stable build F966NKSUCCZIH (5 Sep patch) is dated 28 Sep 2026 on Samsung's Korean update page; US carrier models followed from 2 Oct, India and Europe on 5–6 Oct. | [vendor] (the beta); [doc] (28 Sep); [report] (the rollout) | report | [research/13-fold7-firmware-and-android/01](../../research/13-fold7-firmware-and-android/01-firmware.md), section 1.9 | link 10; adds the rollout to D10.4 (the SM-F966U1 on 6 Oct) |
| XFD5 | Of One UI's layers, Game Booster, Gaming Hub and Good Lock update through Galaxy Store; SSRM's policy (heat and performance), the power and thermal HALs and the framework hooks come only with firmware. | [inferred] | report | [research/13-fold7-firmware-and-android/02](../../research/13-fold7-firmware-and-android/02-android-architecture.md), section 2.7 | link 10 (and 5); a Store update can change Game Booster's behaviour on the owner's One UI 8.0, but not Samsung's throttling (D5.37) |
| XFD6 | Samsung's Galaxy Performance SDK 1.0.0 (May 2020): package `com.samsung.sdk.sperf`; `PerformanceManager` starts and stops requests built with `CustomParams` (levels 1 to 4), and `SPerfListener` reports thermal status; the report names its native library as `libperfsdk.performance.samsung.so` (Samsung Developers). | [doc] | report | [research/13-fold7-firmware-and-android/04](../../research/13-fold7-firmware-and-android/04-coding-for-it.md), section 4.5 | link 16; contradicts D16.33's "that name is in no public source" (the chain line is older); the phone's 3 Dec doctor found the library present (RD4, fold7-runs inbox) |
| XFD7 | Google Play's target API requirement is 36 since 31 Aug 2026; on the phone, apps targeting below 28 get a warning and below 24 will not install, so GameNative (target 28) gets neither. | [doc] | report | [research/13-fold7-firmware-and-android/README](../../research/13-fold7-firmware-and-android/README.md), section 2 | link 10; adds to D10.38 and D4.13 |
| XFD8 | The Fold 7's system image is built from Qualcomm's QSSI system target (`ro.build.product=qssi_64`), with Qualcomm's vendor tree and Samsung's framework on top; Samsung's S25+ kernel release builds through `build_kernel_GKI.sh` (`prepare_vendor.sh sun perf gki`) with Kleaf underneath. | [doc] | report | [research/13-fold7-firmware-and-android/03](../../research/13-fold7-firmware-and-android/03-how-it-is-programmed.md), section 3.2 | link 10; adds to D10.50 |
| XFD9 | `dex2oat`'s supported compiler filters on the phone's Android are `verify`, `speed-profile` and `speed`; `everything` is not one of them. | [doc] | report | [research/13-fold7-firmware-and-android/README](../../research/13-fold7-firmware-and-android/README.md), section 2 | link 10; `cmd package compile -m speed` is the strongest ahead-of-time option for a launcher's Java code |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XFL1 | GameNative's `SamsungPerformanceDriver` can load the SDK's native library on the owner's phone (present per RD4); whether that does anything beyond logging is still unmeasured, so D16.33's fallback-to-no-op risk applies only if the declaration is missing in a target-29+ build. | XFD6, D16.33, D4.13 | link 16 |
| XFL2 | Updating Game Booster or Gaming Hub from Galaxy Store does not touch SSRM's throttling or the thermal HAL, so it is not "updating the phone" in the sense of STATE.md's do-not-update rule; One UI 9 (the system side) still is. | XFD5, D10.4 | link 10 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None. (XFD6 contradicts chain line D16.33, which is older; the report itself is not contradicted by its source.)
