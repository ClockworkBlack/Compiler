# research/adreno-830, link 12: custom drivers, Turnip's switches and the probe's reading

> **Slice:** `research-adreno-830-link12` · **Prefix:** `XP` · **Sections:** 15 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 1 data lines (as staged: 15 of 28)

Link 12 already holds nearly all of these sections (it was drafted from the same notes and their fact-checks), so this slice adds the pieces it left out: how Mesa's switches are really read (three Android property prefixes, the runtime subset of `TU_DEBUG`, the autotune values, the cache size units), the R1 package's own label, and what upstream code says about the probe's "device 0x0001". The most useful finding: in Mesa's `MESA_SHADER_CACHE_MAX_SIZE` a bare number means gibibytes, so `512` is 512 GiB, not 512 MB; GameNative's `512MB` is right only because of its suffix. Upstream Turnip sets the Vulkan device ID to the full chip ID and DXVK copies it, so the probe's `0x0001` did not come from upstream code: the V30 fork or the wrapper changed it.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 10.1 The DirectX 12 probe and GTA V Enhanced | [adreno-830/README](../../research/adreno-830/README.md), section 10.1 | XPD1, XPD2 | D8.27, D15.4, D15.34, L15.6, C15.1, D16.13, D17.39, D12.72 |
| Summary | [adreno-830/notes/custom-drivers](../../research/adreno-830/notes/custom-drivers.md), "Summary" | XPD3, XPD4, XPD5, XPD6 | D16.13, D12.68, D17.6, D17.7, L12.10, L12.14, D12.42, D12.32, D12.8, D12.10, D15.15, D16.20, D7.29, L14.1, D17.16 |
| Variable table | [adreno-830/notes/custom-drivers](../../research/adreno-830/notes/custom-drivers.md), "Variable table" | XPD7, XPD8, XPD9, XPD10, XPD11 | D17.9, D17.15, D12.42, D16.16, D17.10, S17.20, S17.22 |
| GameNative: GTA V Legacy (Direct3D 11, DXVK) and Enhanced (Direct3D 12, VKD3D-Proton) | [adreno-830/notes/custom-drivers](../../research/adreno-830/notes/custom-drivers.md), "GameNative: GTA V Legacy (Direct3D 11, DXVK) and Enhanced (Direct3D 12, VKD3D-Proton)" | XPD12 | C12.3, O12.1, O12.2, S12.2, S12.5, D12.62, D12.63, D16.20, D17.44, D12.72, S12.10, S12.11 |
| Contradictions with the repository | [adreno-830/notes/custom-drivers](../../research/adreno-830/notes/custom-drivers.md), "Contradictions with the repository" | XPD13, XPD14 | D16.13, D17.9, L12.14, D12.41, D12.5, D12.73, L12.10 |
| Open questions | [adreno-830/notes/custom-drivers](../../research/adreno-830/notes/custom-drivers.md), "Open questions" | XPO1 | O12.2, O12.5, O12.6, O12.11, D12.73, D11.47, D12.67 |
| Summary | [adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "Summary" | XPD15, XPD16, XPD17 | C15.3, D15.4, L15.6, L15.1, D15.10, D15.23, D17.3, D17.7, D17.19, L14.13, D15.7, D15.26, D17.16, D12.72, D14.19, D16.16 |
| Leave alone, for both | [adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "Leave alone, for both" | nothing new: the forced `nolrz`, the screens without controls and the adrenotools switch are D17.7, D17.16 and S12.13 | D17.7, D17.16, D17.9, S12.13 |
| Experiments, one per cool session | [adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "Experiments, one per cool session" | nothing new: the System probe is O12.1, the LRZ arm O12.2's B2 (L12.10), the shader-model step L15.19, the 1G cache S17.20, the DXVK order C14.4 | O12.1, O12.2, L12.10, L15.19, S17.20 |
| 1. "Turnip v27.0.0-R1" (translation-layers.md lines 58 and 328) against "the A6xx/A7xx build of V38's release"; T30 and Rutabaga | [adreno-830/verification/custom-drivers.verify](../../research/adreno-830/notes/verification/custom-drivers.verify.md), section 1 | XPD18, XPD19, XPL1 | D16.19, D12.72, L12.10, O12.4 |
| 3. Can the adb shell set debug.mesa. on a non-rooted Samsung, and can an app read it? | [adreno-830/verification/custom-drivers.verify](../../research/adreno-830/notes/verification/custom-drivers.verify.md), section 3 | XPD20, XPD21, XPL2 | D12.42, S12.9, O12.6 |
| Corrected statements for the final report | [adreno-830/verification/custom-drivers.verify](../../research/adreno-830/notes/verification/custom-drivers.verify.md), "Corrected statements for the final report" | XPD22, XPD23, XPD24, XPD25 | D12.19, D12.33, D12.41, D16.19, D16.20, D17.9, D16.13, D19.11, D19.54, D12.5, D17.6 |
| Corrected statements for the final report | [adreno-830/verification/silicon-architecture.verify](../../research/adreno-830/notes/verification/silicon-architecture.verify.md), "Corrected statements for the final report" | XPD26, XPD27, XPL3 | D11.2, D11.46, D11.47, L11.26, D15.16, D12.21, D12.22, D15.15, L15.17, D11.39, D11.48, D15.6 |
| 1. "Turnip v27.0.0-R1": an A8xx driver, or the A6xx/A7xx build? | [adreno-830/verification/translation-layers.verify](../../research/adreno-830/notes/verification/translation-layers.verify.md), section 1 | XPD28 | D12.29, D12.72, D16.19 |
| Corrected statements for the final report | [adreno-830/verification/translation-layers.verify](../../research/adreno-830/notes/verification/translation-layers.verify.md), "Corrected statements for the final report" | nothing new beyond XPD1 and XPD16: the singleton, the 12_0 setting, the heap, the name, the stock-driver reading, the DXVK dates, `DXVK_CONFIG`, Max Device Memory and the R1 label are held | D15.4, L15.6, C15.3, D17.13, D15.7, D12.72, D11.47, L12.22, D15.10, L15.1, D14.21, D14.19, D17.17, D17.16, S12.13 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| XPD16 | GameNative's Bionic containers draw OpenGL only through Zink, with its defaults `ZINK_DESCRIPTORS=lazy`, `ZINK_DEBUG=compact` (at most 4 descriptor sets) and `mesa_glthread=true`; VirGL exists only in the Glibc variant, and no freedreno OpenGL path over KGSL was found. Under Gamescope, OpenGL Driver picks Zink or Kopper; GameNative's text says Kopper lets the frame limiter and frame generation reach OpenGL games. | [doc]; [vendor] (Kopper's effect) | report | [adreno-830/notes/translation-layers](../../research/adreno-830/notes/translation-layers.md), "Summary" | link 17: not GTA V (Direct3D); no chain line covers OpenGL games in GameNative |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|

## Corrections found

- custom-drivers.verify.md, "Corrected statements for the final report", item 8: it lists five Turnip and Android lines for Mesa 26.3.1 and calls the list complete ("Its Turnip and Android-Vulkan lines are"). The release notes also hold three `tu/autotune` fixes (lines 158–160). Staged as XPD24.
- custom-drivers.md, "Summary" item 11 and the variable table: the Android property fallback is said to be `debug.mesa.` then `vendor.mesa.`; Mesa's `os_get_option` also tries a third, `mesa.`. Staged as XPD3.
