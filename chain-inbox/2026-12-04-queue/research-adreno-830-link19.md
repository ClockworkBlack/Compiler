# research/adreno-830, link 19: Dolphin's driver menu and what other emulators found on the Adreno 830

> **Slice:** `research-adreno-830-link19` · **Prefix:** `XT` · **Sections:** 2 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 1 of 7 data lines

Link 19 already holds the Dolphin core of both sections (2609b's colour work-around and its gate, the GPU Driver item, minApi, OpenGL first, NFL Street 2's INI, Reborn 3.0's PC fork, the Odin 3 Portal figures, libadrenotools at 8fae8ce). This slice adds what Dolphin's own strings say an install failure looks like, and the Eden and community reports the summary cites but the chain does not: they bear on Banana Native (a Switch runner on the same GPU) and on DXVK's version for Legacy. One older line: the Dolphin section's Turnip list (R3, faux123 v1.2.10 or a Banners A8xx build) predates C12.6, which picks Banners-AIO, not Banners' A8xx.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Dolphin: NFL Street Reborn | [adreno-830/notes/custom-drivers](../../research/adreno-830/notes/custom-drivers.md), "Dolphin: NFL Street Reborn" | XTD1, XTD2 | D19.10, D19.11, D19.54, S19.3, C12.2, C12.6, O9.9 |
| Summary | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Summary" | XTD3, XTD4, XTD5, XTD6, XTD7, XTL1, XTL2 | D19.2, D19.4, D19.6, D19.10, D19.12, D19.16, D19.29, D19.55, D19.26, L1.18, D12.34, D12.29, D12.36, D17.14, D19.33, D19.49, D11.45, D19.35, D19.44, L19.13 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XTD1 | Dolphin's GPU Driver dialog ("Select the GPU driver for Dolphin") offers "Default" (the system driver) and "Install driver", and shows install failures on screen: "Failed to unzip the provided driver package", "…invalid due to missing metadata", "…contains invalid metadata", "Your device doesn't meet the minimum Android version requirements for the supplied driver" and "The supplied driver package is already installed." (Source/Android/app/src/main/res/values/strings.xml lines 937–949 at 44f6a703). | [doc] | src | [adreno-830/notes/custom-drivers](../../research/adreno-830/notes/custom-drivers.md), "Dolphin: NFL Street Reborn" | link 19: adds the messages to D19.10 and D19.11; unlike GameNative (D16.20), a refused zip in Dolphin says why |
| XTD2 | Weab-chan's driver-package builder writes `"minApi": 27` into meta.json; no other package's builder was read by the note. | [doc] | report | [adreno-830/notes/custom-drivers](../../research/adreno-830/notes/custom-drivers.md), "Dolphin: NFL Street Reborn" | link 19: passes D19.11's check on SDK 36, but Weab-chan's builds lack the A8xx (XPD12 in this queue) |
| XTD3 | On an AYN Odin 3 Portal (fan-cooled, Adreno 830), generic Turnip v26.0.0 R8 "couldn't start Vulkan"; the tester's notes date Gen8 Turnip support from V26 in March 2026, "experimental until mid-July" (ATN, 30 Nov 2026). | [8E] | report | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Summary" | link 12: the tester's dating; StevenMXZ's Gen8 tags are named from 10 Jan 2026 (`Turnip-Gen8-20260110-…`), and its `v26` is a commit of 5 Feb |
| XTD4 | Eden (Switch) on the same AYN Odin 3 Portal: Hogwarts Legacy "crashed in its opening cutscene" on the stock driver, and on Turnip Gen8 V39 reached gameplay at 29–33 fps (ASTC decoded on the CPU, async shaders on); at 2x on V39 Metroid Dread and Celeste ran 60 fps and Super Mario Odyssey 58 (ATN, 30 Nov 2026). | [8E] | report | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Summary" | link 18: Eden's preference is Turnip, the reverse of Banana Native's (L3.15); fan-cooled ceiling only (D11.45) |
| XTD5 | Eden's lead developer (reported in a hands-on, 7 Nov 2026): the Adreno 830 "can fly around most of the games"; the trouble spots are "memory barriers and GPU bandwidth compression"; the goal is to "remove the constant dependency towards turnip bit by bit". | [vendor] | report | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Summary" | link 18: the two areas match D11.43's Qualcomm work-arounds and the UBWC lines of link 12; no Banana Native measurement |
| XTD6 | Eden on a Galaxy Z Fold 8 (Snapdragon 8 Elite Gen 5, Adreno 840, Android 17, Qualcomm 842.8): "Asynchronous GPU Emulation OFF" stopped the full crashes, and Extended Dynamic State 3 on made the game fail to load (Eden issue reports #753, 26 Oct 2026). | [other] | report | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Summary" | link 18: no Banana Native equivalent of either switch; not this GPU |
| XTD7 | A handheld guide (overclockedhq, 20 Nov 2026) for 8 Elite handhelds: "only use builds labelled a8xx or Gen8, or Qualcomm v8xx"; "some Turnip builds lose speed with DXVK newer than 2.4.1. Pair them with 2.4.1 builds"; "newer Qualcomm packages are sometimes faster in modern DX12 games". No device, figure or method is given. | [report] | report | [adreno-830/notes/emulator-ecosystem](../../research/adreno-830/notes/emulator-ecosystem.md), "Summary" | link 14: a weak hint for C14.4 (keep 2.4.1-gplasync first); its DX12 claim cannot apply to Enhanced, which needs Turnip (C15.2) |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| XTL1 | Installing a Turnip in Dolphin needs no log read to know it was refused: the dialog names the reason. Whether a driver that installed is the one a game ran on still needs the log (custom drivers load only through Vulkan, D19.13). | XTD1, D19.10, D19.13, D16.20 | link 19: S19.3, O19.2 |
| XTL2 | The Switch emulator nearest Banana Native prefers Turnip on this GPU while Banana Native measured faster on Qualcomm's driver; the difference is the emulator's own Qualcomm work-arounds and mesh path, so Eden's results carry over in kind (where the Qualcomm driver breaks), not as a driver choice for Ocarina, which stays C3.1. | XTD4, XTD5, XTD6, L3.15, L3.17, C3.1 | link 18: C12.2 |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

None. (The Dolphin section's Turnip list, which names a Banners A8xx build, is older than chain C12.6, which picks Banners-AIO and rules out Banners' A8xx; the chain is newer and stands.)
