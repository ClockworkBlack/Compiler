# Link 12, continued: Turnip, and how an app loads a driver of its own

The rest of [link 12](12-turnip-and-driver-loading.md), whose own file reached its budget on 8 December 2026. Its lines belong to link 12 and number on from that file's (`python3 kit/f7.py chain next 12`); the two files are one link, read in order. `f7 chain link 12` shows both.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D12.76 | At GameNative v1.4.2 (`5e5103b`, 7 Dec), `ContainerUtils.kt` still gives an Adreno 83x `WRAPPER_ADRENO_8ELITE = "Turnip Gen8 V30"` (lines 60 and 113–119), as at `f674209`; neither `ContainerUtils.kt` nor `DefaultVersion` changed between the tags, so a new container gets the prerelease's defaults (FEX 2611-gn-13, Wine proton-11.0-2-arm64ec-13, the same VKD3D). The FPS limiter's default target is still 60 (`DEFAULT_FPS_LIMITER_TARGET_HZ`, `XServerScreen.kt` line 330) | [doc] | GameNative at f674209 and 5e5103b, `ContainerUtils.kt`, `DefaultVersion.java`, `XServerScreen.kt`, read 8 Dec 2026; [DIGEST](../research/pool/DIGEST.md), "7 December 2026" |
| D12.77 | `whitebelyash/mesa-tu8`, V30's source fork, was archived (read-only) by 4 Dec 2026; its `gen8` branch still points at `d185f62a24`. WinNative-Emu's WinNative, Drivers and Components repositories were archived the same week, so WN-Turnip (D12.32) gets no new builds either | [doc] | [DIGEST](../research/pool/DIGEST.md), "4 December 2026" (the archived state); git ls-remote of https://github.com/whitebelyash/mesa-tu8, 8 Dec 2026 (the branch head) |
| D12.78 | Banners-Turnip released builds from v27.0.0-20261204 to -20261205-r3, from Mesa main of 4–5 Dec (commits `88cac0c` to `d2ae4da`); each lists Vulkan 1.4.368 and 20 files and reads "checked by CI, not tested on a device". Tags go on to v27.0.0-20261208-r2 | [doc] | https://github.com/The412Banner/Banners-Turnip/releases (tags by git ls-remote, 8 Dec 2026); [DIGEST](../research/pool/DIGEST.md), "5 December 2026" (the notes) |
| D12.79 | Two open A8xx issues in Mesa's tracker, context for Enhanced's stop rules: #16970, on an AYANEO Pocket FIT Elite (A830, Android 16 KGSL, Turnip 27.0-devel, `TU_DEBUG=sysmem`), Detroit: Become Human runs out of memory while compiling shaders (the reporter blames an unused command-stream reservation; open, 22 Nov); #16460, a GPU hang with DirectX 12 titles under Winlator | [other] (AYANEO Pocket FIT Elite; Winlator users) | [Turnip 05](../research/turnip-adreno830/05-known-issues-and-measurements.md), section 1 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L12.24 | D12.77, D12.60, L12.4, C12.3 | With `mesa-tu8` archived, "Turnip Gen8 V30" will never gain the KGSL zero-timeout fix, Mesa's 4 Nov LRZ fix or 64-wide waves under that name: those reach GameNative only as another driver (V38, a Banners build). So V30's known faults are fixed for good, and the driver A/B (C12.3, O12.2) is the only route to them [inferred] |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
| M12.1 | Turnip on the Adreno 830, the short answer | [Turnip README](../research/turnip-adreno830/README.md), "The short answer" | The study in a page. |
| M12.2 | Every upstream A830 and KGSL change, dated | [Turnip 01](../research/turnip-adreno830/01-upstream-mesa.md), section 1 | Mesa's merges and releases; section 7, each build's fixes. |
| M12.3 | The Samsung and Android traps, from source | [Turnip 02](../research/turnip-adreno830/02-the-fold-7-as-a-turnip-target.md), section 3 | SnapAlloc, the alpha bits, the UBWC hint, noconform; section 2, adrenotools and root; section 7, which driver ran. |
| M12.4 | Every community build, with base and date | [Turnip 03](../research/turnip-adreno830/03-community-builds.md), section 1 | The builders and Banners' five drivers; section 3, FauxVkDB's tables. |
| M12.5 | Extensions by driver on other A830 phones | [Turnip data](../research/turnip-adreno830/data/a830-vulkan-extensions-by-driver.tsv) | FauxVkDB's lists for the stock builds, 891.14 and six Turnips. |
| M12.6 | What to use in each app | [Turnip 04](../research/turnip-adreno830/04-what-to-use-in-each-app.md), section 1 | GameNative's switches and imports; sections 2 and 3, Banana Native and Dolphin. |
| M12.7 | The driver A/B, step by step | [Turnip 06](../research/turnip-adreno830/06-test-plan.md), section 2 | Arms, order, records and stop rules; section 1, the probe on each driver. |
| M12.8 | Dates to look again | [Turnip 07](../research/turnip-adreno830/07-watch-list.md), "Dated" | What to look at again, and when. |
| M12.9 | The drivers an app can load, checked | [Adreno 830](../research/adreno-830/README.md), section 3 | V30 against V38 in source, the other builds, extracted Qualcomm drivers, the switch table (3.5). |
| M12.10 | The report's tests | [Adreno 830](../research/adreno-830/README.md), section 9 | Tests 1 and 2, 7 (the probe on System), 8 (64 lanes) and 9 (the property, the fuse). |
| M12.11 | Custom drivers, the raw note | [Custom note](../research/adreno-830/notes/custom-drivers.md), "Driver table" | Each driver's base, date, test devices and source; the variable table. |
| M12.12 | Custom drivers, the fact-check | [Custom check](../research/adreno-830/notes/verification/custom-drivers.verify.md), "Further findings" | V30's binning and KGSL wait in source, the VPC window, each package's TU_DEBUG names. |
| M12.13 | Qualcomm's pre-release driver, step by step | [firmware 04](../research/13-fold7-firmware-and-android/04-coding-for-it.md), section 4.8 | The adb steps to look inside, the opt-in and how to undo it. |
| M12.14 | Mesa's A8xx state by commit | [Wine and Proton 02](../research/13-wine-proton/02-open-questions-answered.md), section 10 | What 26.3.0 and main have; the newest builds; section 4, Android 17. |
| M12.15 | Turnip in Mesa's 2026 releases | [Vulkan 06](../research/vulkan/06-drivers-2026.md), section 2 | Release by release, conformance, and what no release lists. |
| M12.16 | GameNative's driver list for the Adreno 830 | [GameNative 03](../research/gamenative/03-components-for-the-adreno-830.md), section 1 | What GameNative offers, what is newer, how to add one. |
| M12.17 | The release watch | [projects.json](../kit/watch/projects.json) | The Banners-Turnip, StevenMXZ and DroidDeck entries. |
