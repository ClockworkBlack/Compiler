# Report 13 (Claude): the Fold 7's firmware, Android architecture, how it is programmed, and coding for it

> *Corrected 3 Dec 2026:* 11 statements below were overturned by later work; each is marked where it stands.

Author: Claude (Anthropic), 2 December 2026. Two requests from the owner: compile research on the Galaxy Z Fold 7's (SM-F966U1) firmware, its Android architecture, how that software is built, and how to write code for it; then answer every open question, unconfirmed point, deduction and lead in that research as accurately as possible.

**Method.** A research run wrote a first draft. Every claim in it was then checked against primary sources where they exist: Samsung's own firmware pages, Android's source (AOSP), the kernel source of the Galaxy S25+ (the same chip), LLVM's source, the NDK changelogs, a same-chip vendor file list, firmware databases, and the phone's own log of 1 December 2026, which settled the Vulkan version and the shader compiler. The chapters are the corrected text; the draft itself is not kept. [07-verification-ledger.md](07-verification-ledger.md) lists all 122 claims with their verdicts.

**Status.** Reading only: nothing here changes the phone, and nothing in this folder has been run on it. Thirteen of the draft's points stay open: five need the phone, and eight have no source either way. *Corrected 3 Dec 2026 ([07](07-verification-ledger.md), ref-09 and code-02):* eleven: four for the phone, since `f7 doctor` (2 Dec) answered whether the shell can read the GPU clock (it cannot), and seven with no source, since NDK r30's version string `30.0.16248370` is now confirmed (chain D10.53). [06-open-questions-answered.md](06-open-questions-answered.md) gives the phone commands, and one adb session of about ten minutes answers most of them.

## 1. Bottom line

1. **The boot chain is locked for good.** One UI 8 removed the OEM unlocking switch from every Galaxy phone, and the Fold 7 shipped with One UI 8. A Fold 7's own properties show the lock flags set (`ro.boot.other.locked=1`, `ro.boot.flash.locked=1`, verified boot state green) **[F7-other: SM-F966U property dump]**. Samsung's only exception is the Galaxy XR headset **[report]**. GameNative, Turnip, Banana Native, Dolphin and the kit keep working inside the normal app sandbox, as they already do.
2. **Every update is one-way, and the anti-rollback level has risen almost every month.** The bootloader binary went from 2 at launch (August 2025) to 14 (F966U1UESECZK2, November 2026), one step at a time **[doc: Samsung's update page]**. The first draft's "9 → 11 → 12 → 13 → 14" skipped steps. The owner's One UI 8.0 firmware is binary 2 to 9 **[inferred]**, and `adb shell getprop ro.boot.rp` reads the number without root **[F7-other: SM-F966U property dump]**. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* read on 2 Dec: `f7 doctor` found firmware F966U1UES5AYJ3, which carries binary 5 **[F7]**.
3. **The owner's GPU driver speaks Vulkan 1.3.284.** The 1 December log reads "Adreno (TM) 830, Vulkan 1.3.284", driver build 4316f069ec of 25 April 2025, compiler E031.47.18.30 **[F7]**. Every stock Adreno 830 driver through June 2026, including the Fold 7's One UI 9 driver, also reports 1.3.284 **[8E: FauxVkDB, other Adreno 830 phones]**; **[F7-other: FauxVkDB, another owner's SM-F966U]**: the draft's "later drivers reach 1.4" was wrong. Vulkan 1.4 on this phone means Turnip or a Qualcomm driver package.
4. **The kernel is Linux 6.6 with 4 KB pages on every One UI version:** 6.6.57 on One UI 8.0, 6.6.98 on 8.5, 6.6.127 on 9, all on Google's android15-6.6 branch **[report: read from the Fold 7's own firmware]**. The vendor side stays at Android 15 (vendor API level 202404, not the draft's "35") **[F7-other: SM-F966U property dump]**. *Corrected 3 Dec 2026 ([02](02-android-architecture.md), section 2.2; [sources](sources.md)):* neither was read on the owner's phone. The kernel strings are a firmware tracker's (samfrew) reading of Fold 7 firmware pages, mostly the carrier SM-F966U's, and the vendor API level comes from an SM-F966U's property dump **[F7-other: SM-F966U]**. `adb shell uname -r` and `adb shell getprop ro.vendor.api_level` settle both for this phone. An update changes the GPU driver and Android's rules, not the kernel branch or the page size.
5. **Updates install A/B, and the recovery menu has lost its tools.** A/B slots and dynamic partitions are confirmed **[F7-other: SM-F966U property dump]**; whether they are the "virtual" kind needs one `getprop`. Samsung's February 2026 security updates cut the recovery menu to Reboot system now, Wipe data/factory reset and Power off; "Apply update from ADB", which the draft offered, is gone **[report]**. *Corrected 3 Dec 2026 ([01](01-firmware.md), section 1.6; [STATE.md](../STATE.md), "The phone"):* not on the owner's phone: its build, F966U1UES5AYJ3 (read 2 Dec), predates those updates, so it should still have the full menu **[inferred from the dates]**. Nobody has looked, and this project never needs recovery.
6. **A separate GPU driver channel exists in the firmware, but nothing has come through it.** The firmware names a production driver package (Samsung's `com.samsung.gamedriver.sm8750`) and a pre-release one (Qualcomm's `com.qualcomm.qti.gpudrivers.sun.api35`) **[F7-other: SM-F966U property dump]**. Both are preinstalled on a Canadian Fold 7; Samsung's is an empty placeholder **[report]**. The draft said no such channel existed. Whether Qualcomm's package holds a usable driver is a five-minute check (open question 16); if it does, our own builds could test it without root ([04](04-coding-for-it.md), 4.8).
7. **Turnip on the Adreno 830 is still experimental** in December 2026; the newest community builds suggest `TU_DEBUG=sysmem` only if an A830 looks glitchy **[report]**. Use Qualcomm's system driver where it works.
8. **The CPU is Oryon: 64-bit only, no SVE, SME or MTE.** 6 × 3.53 GHz plus 2 × 4.47 GHz **[F7: `f7 doctor`, 2 Dec]**, scheduler WALT **[F7-other: Geekbench, an SM-F966U1; DeviceInfoHW, an SM-F966B]**. *Corrected 3 Dec 2026 (chain D10.19, D10.20):* "no SVE, SME or MTE" is LLVM's model of the core **[doc]**, not a reading from this phone; its CPU `Features` line is still unread. `-mcpu=oryon-1` is the right compiler target but **needs NDK r29 or newer**; the draft said r28 **[inferred from LLVM's source]**. *Corrected 3 Dec 2026 (the NDK wiki's `Home.md` and `Unsupported-Downloads.md`; chain D10.52, D10.53):* r29 has the CPU but has been on the NDK's unsupported list since 8 Sep 2026, so build with **NDK r30** (`ndkVersion "30.0.16248370"`, the 2026 LTS). That r28's Clang has no `oryon-1` is now read in the source of its shipped builds **[doc]**; that they reject the flag is **[inferred]**, as no compiler was run. FEX's "LRCPC loads cost the same as plain loads" was measured on the newer Oryon 3, not on this chip.
9. **Google Play system updates arrive monthly**, so ART and other core modules change between firmware updates **[report]**. Settings › Security and privacy › Updates › Google Play system update.
10. **Testing One UI 9 without updating is not settled.** Samsung's Remote Test Lab front page features the Fold8, Flip8 and S26 Ultra, not the Fold7, and its list needs a free account **[doc]**. The draft's "Fold7 units are listed" is unconfirmed until someone signs in.

## 2. Other corrections and findings that matter

- **Play's target API is 36** (since 31 Aug 2026), not 35. On the phone itself, apps targeting below 28 get a warning and below 24 will not install; GameNative (target 28) gets neither.
- **`adb install -d` (downgrade) works only for debuggable apps or builds.**
- **The app seccomp filter has no clone-flag rule**; the draft's "some clone flags are blocked" was wrong. Key-management calls and `io_uring` are unavailable to apps.
- **Samsung's RKP, DEFEX, UH, KDP, FIVE and PROCA are compiled out** of the same-chip kernel config; DSMS, Knox network monitoring and Kumiho stay. The draft said they guard the kernel. *Corrected 3 Dec 2026 (Samsung's `gki_sec_defconfig` at the S25+ mirror's import commit `aa4ef59` and in the S25 SM-S931B release at `f51ca7b`, the same file; chain D10.49, O10.9; [01](01-firmware.md), 1.4):* the other way round. Samsung's own config builds all six, with GAF and `CRYPTO_SKC_FIPS`; this report read the mirror's head, after its uploader had switched them off. So the source no longer contradicts the draft. For the Fold 7 it is [inferred]: its own kernel package is unread.
- **The system image is built from Qualcomm's QSSI target** (`ro.build.product=qssi_64`); the draft said the opposite.
- **System GLES is Qualcomm's, not ANGLE** (`ro.hardware.egl=adreno`). `ro.gfx.angle.supported`, which the draft told you to read, does not exist.
- **The hypervisor is Gunyah**, built in the same-chip source, and the Fold 7 declares protected virtual machines.
- **dex2oat's supported filters** are `verify`, `speed-profile` and `speed`; `everything` is not among them.
- **Fold and unfold:** Settings › Display › Continue apps on cover screen. On Android 16 apps may restart on unfold; Samsung's workaround is Settings › Display › Screen layout and zoom › Screen zoom, move the slider and move it back.
- **The cover panel runs 1–120 Hz**, like the main panel (the draft left its minimum open).
- **The CPU's frequency policies should be `policy0` (cores 0–5) and `policy6` (cores 6–7)**, from the chip's upstream device tree; one `ls` on the phone confirms it. *Corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* confirmed on the phone: `f7 doctor` read policy0 = cpu0–5 up to 3,532 MHz and policy6 = cpu6–7 up to 4,473 MHz on 2 Dec **[F7]**.

## 3. Files

| File | What it holds |
|---|---|
| [01-firmware.md](01-firmware.md) | The update package, partitions and slots, firmware outside Android, the boot chain and security, unlocking, how updates arrive, every SM-F966U1 build with its binary, reading a build string, support dates, codenames, Samsung's open source, what may be published |
| [02-android-architecture.md](02-android-architecture.md) | Hardware, the kernel per One UI version, Treble, native user space with the driver files and the updatable-driver hook, ART, the foldable parts, One UI, the app sandbox, a stack map |
| [03-how-it-is-programmed.md](03-how-it-is-programmed.md) | Languages and hardening, build systems, every toolchain's Clang, compiler filters, GPU compilers, how Samsung maintains the firmware, studying the kernel |
| [04-coding-for-it.md](04-coding-for-it.md) | The Chromebook setup, CPU and GPU coding, Android rules for game runners, Samsung's SDK, build and install, profiling, and how to try Qualcomm's pre-release driver |
| [05-reference-commands-glossary.md](05-reference-commands-glossary.md) | No-root adb commands with the expected answer on the owner's phone, and a glossary |
| [06-open-questions-answered.md](06-open-questions-answered.md) | The draft's 15 questions and 4 new ones, each answered as far as sources allow, plus one adb session for the rest |
| [07-verification-ledger.md](07-verification-ledger.md) | All 122 claims: 56 confirmed, 24 corrected, 4 refuted, 10 answered, 5 for the phone, 8 leads, 15 kept as background |
| [sources.md](sources.md) | Every source, with its date |

## 4. What the owner can do with this

- **Nothing changes today.** STATE.md's open items still come first. Item 1 (read the phone once, cool) now has a longer command list: [06](06-open-questions-answered.md), "One adb session".
- **Do not update yet** (STATE.md). The facts here add two reasons: the binary would jump from 2–9 to 14 for good (*corrected 3 Dec 2026 ([STATE.md](../STATE.md), "The phone"):* from 5 to 14, since the phone's build F966U1UES5AYJ3 carries binary 5), and the new driver would gain no Vulkan version (every stock driver is 1.3.284) while emptying every pipeline cache.
- **When building native code**, use NDK r29 or newer for `-mcpu=oryon-1`. *Corrected 3 Dec 2026 (the NDK wiki's `Home.md` and `Unsupported-Downloads.md`; tag `r30` of the NDK; chain D10.52, D10.53):* use NDK r30 (`ndkVersion "30.0.16248370"`). r29 has the CPU but has been unsupported since 8 Sep 2026, and r28's Clang lacks it.

## 5. Labels

| Label | Meaning |
|---|---|
| **[F7]** | Measured or read on the owner's Galaxy Z Fold 7 (SM-F966U1) and nothing else: its logs, its DirectX 12 probe, `f7 doctor` |
| **[F7-other]** | Measured or read on another Galaxy Z Fold 7, which the label or the text names (an SM-F966U property dump, a Geekbench entry, a DeviceInfoHW or FauxVkDB entry, another owner's issue) |
| **[8E]** | Read or measured on another Snapdragon 8 Elite / Adreno 830 device that is not a Fold 7, which the text names (most often the Galaxy S25+ kernel source). *Corrected 3 Dec 2026 (chain D10.17, D10.49, D10.50):* what is read in the Galaxy S25 or S25+ kernel source is source code, not a measurement, so its label is [doc] (Galaxy S25 and S25+ kernel source), and [inferred] for the Fold 7; read this report's [8E] on such reads that way |
| **[other]** | Measured on different hardware, which the text names |
| **[doc]** | Read in a project's source, release notes, wiki or official platform documentation |
| **[vendor]** | A vendor's statement about its own product |
| **[report]** | A press or user report without a stated method |
| **[inferred]** | Reasoning from sourced facts, with the working shown |
| **[lead]** | Unverified |
