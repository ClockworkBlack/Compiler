# Link 12, continued: Turnip, and how an app loads a driver of its own

The rest of [link 12](12-turnip-and-driver-loading.md), whose own file reached its budget on 8 December 2026. Its lines belong to link 12 and number on from that file's (`python3 kit/f7.py chain next 12`); the two files are one link, read in order. `f7 chain link 12` shows both.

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
