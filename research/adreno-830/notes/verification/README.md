# Fact-check files

One file per research angle. A second agent, working independently, re-opened the source of each claim the researcher had marked as decisive, checked the number, device, date and conditions, searched for newer or contradicting evidence, and gave a verdict. All eight checks were made on 3 December 2026. The corrected statements are what [the Adreno 830 report](../../README.md) uses; where a note and its fact-check disagree, the fact-check is right.

Each file has the same parts: the result in one paragraph; **Verdicts**, one row per item with the source's own words, its address and date; **Cross-note questions** the checker was asked to settle; **Corrected statements for the final report**; **Further findings the researcher missed**; and **Sources**.

| File | Angle | Checked | Confirmed | Corrected | Refuted | Not confirmed |
|---|---|---|---|---|---|---|
| [silicon-architecture.verify.md](silicon-architecture.verify.md) | The chip: silicon and microarchitecture | 46 claims | 34 | 7 | 2 | 3 |
| [stock-driver.verify.md](stock-driver.verify.md) | The phone's own Qualcomm driver, 512.800.39 | 59 claims | 51 | 8 | 0 | 0 |
| [custom-drivers.verify.md](custom-drivers.verify.md) | Turnip builds and extracted Qualcomm drivers an app can load | 41 **rows** | 31 | 9 | 0 | 1 |
| [translation-layers.verify.md](translation-layers.verify.md) | DXVK, VKD3D-Proton, Zink and GameNative's wrapper | 26 claims | 20 | 4 | 1 | 1 |
| [performance-power-observability.verify.md](performance-power-observability.verify.md) | Speed, power, the clock governor and measuring without root | 58 **rows** | 48 | 9 | 1 | 0 |
| [platform-vendor-features.verify.md](platform-vendor-features.verify.md) | Qualcomm, Samsung and Android GPU features | 62 claims | 53 | 8 | 0 | 1 |
| [emulator-ecosystem.verify.md](emulator-ecosystem.verify.md) | What the emulator communities know | 34 claims | 28 | 4 | 1 | 1 |
| [horizon.verify.md](horizon.verify.md) | News from September to 3 December 2026, and what is coming | 49 **rows** | 39 | 9 | 0 | 1 |
| **All eight** | | **375** | **304** | **58** | **5** | **8** |

## What "checked" counts in each file

Three files count table rows, not single claims; the others count claims, some grouped:
- **custom-drivers: rows.** 41 rows cover 45 of the note's 77 claims plus one row of its variable table. No row is refuted as a whole, but one part of claim 28 (the "VPC fix") is refuted inside a corrected row.
- **performance-power-observability: rows.** 58 rows: 56 of the note's 61 claim ids, the W1 label correction and one gap statement (the refuted one: the S25 review it used does list a Manhattan 3.1 result). Claims 09, 16, 17, 60 and 61 were not checked.
- **horizon: rows.** 49 rows: 44 of the note's numbered claims and 5 statements from its summary, timeline and "What the Fold 7 can use". The file also holds the sweep of 2–3 December, which is new reporting, not a verdict, and is not counted.
- **silicon-architecture: claims, partly grouped.** Some items join claims ("C29 with C43", "Tables 2–3 with C77"), and a few are statements from the note's summary and recommendations rather than numbered claims.
- **stock-driver: claims.** Some rows cover several claims. One reading could not be checked (in claims 23 and 76, "64 (64-64)" taken as the smallest and largest subgroup size).
- **translation-layers: claims, partly grouped** (13–16, 32–33, 51–52, and the settings statements of 30–31).
- **platform-vendor-features: claims.** 59 of the note's 76 numbered claims and 3 unnumbered statements it gives advice on.
- **emulator-ecosystem: claims,** including two steps of the note's "What the Fold 7 can use" (the refuted "after you pick Vulkan" and the unconfirmed "leave the settings with Back").

## What each check changed most

| Check | Finding |
|---|---|
| Silicon | GameNative's Turnip Gen8 V30 turns 128-wide waves on, which a third-party test found gives wrong subgroup results on an Adreno 830. Turnip renders DXVK and VKD3D-Proton games directly, so the tile tables do not apply to GTA V |
| Stock driver | The six extensions One UI 9 adds come from Android 17's own Vulkan loader, not from Qualcomm's driver. The probe's numbers point away from the phone's own driver |
| Custom drivers | V30 is StevenMXZ's build of 1 May 2026; against V38 it lacks the KGSL zero-timeout fix and keeps concurrent binning on. GameNative has two driver lists |
| Translation | VKD3D-Proton hands back one device per adapter, so most of the probe's "create … ok" lines are not tests; the second pass's 12_0 is the measurement. The public wrapper sources do not describe the passing run |
| Performance | Heat reaches the GPU by two paths, and one leaves every cooling device at 0. Every busy reader shares one window |
| Platform | `cmd game set --fps` makes a top-priority vote that also stops touch boost. The note's reading of the 1 December panel rates was partly stale |
| Emulators | GameNative's default on the Fold 7 is Wrapper + V30. Dolphin 2609b's colour fix covers the phone's driver, and the kit's per-game Vulkan line is honoured |
| Horizon | The phone's own driver build has no public profile. The 20261127 wrapper archives failed to load a driver on a Galaxy Tab S12+. The sweep found nothing new for the phone |

## How the checks were made

- Every row rests on a page or file opened in the checking session; nothing is from memory.
- Source code was read from git clones and raw files in scratch folders. The custom-drivers check also downloaded driver packages into an empty scratch folder and read them as data only (zip listings, strings, disassembly). Nothing downloaded was run.
- Where a host was unreachable, the file says so and names what was read instead (for example Mesa's GitHub mirror, or the LineageOS and GrapheneOS copies of AOSP).
