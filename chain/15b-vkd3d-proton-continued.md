# Link 15, continued: VKD3D-Proton and DirectX 12: GTA V Enhanced's path

The rest of [link 15](15-vkd3d-proton.md), whose own file reached its budget on 8 December 2026. Its lines belong to link 15 and number on from that file's (`python3 kit/f7.py chain next 15`); the two files are one link, read in order. `f7 chain link 15` shows both.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D15.45 | VKD3D-Proton 3.2 was released on 4 Dec 2026 (tag `v3.2` = `16ff748b`). Its notes: "Descriptor heap now default … The older descriptor buffer path is still well supported". In code, `de580e7` turns `VK_EXT_descriptor_heap` from opt-in into opt-out (`VKD3D_CONFIG=no_descriptor_heap`); it stays an optional extension, used only when the driver lists it | [doc] | https://github.com/HansKristian-Work/vkd3d-proton/releases/tag/v3.2; commit de580e7, read 8 Dec 2026; [DIGEST](../research/pool/DIGEST.md), "5 December 2026" |
| D15.46 | v3.1 to v3.2 is 113 commits, none aimed at Turnip or Qualcomm. The one change to sample shading is general (`87983f34`, "Do not explicitly enable sample shading": drivers may skip it where nothing uses it); the others in this area are wave32 workarounds for two more games and memory-type fixes | [doc] | git log v3.1..v3.2 of https://github.com/HansKristian-Work/vkd3d-proton and its diff, read 8 Dec 2026; [DIGEST](../research/pool/DIGEST.md), "5 December 2026" |

## Logic

| ID | From | Therefore |
|---|---|---|
| L15.20 | D15.45, D15.46, D12.54 | No driver on this phone lists `VK_EXT_descriptor_heap` (D12.54), so 3.2's new default does not engage here and 3.2 takes its older path, as 3.1 did [inferred]. Its other 112 commits still change code, so L15.12's rule stands: probe again before any version past 3.1 |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
| M15.1 | VKD3D-Proton's tier and level rules, with source lines | [Stock check](../research/adreno-830/notes/verification/stock-driver.verify.md), "Verdicts" | Rows 35, 42–47 and 76: v3.1's device.c lines for tiled tiers, 11_1 and 12_0; FauxVkDB's verdicts; the probe against the stock driver. |
| M15.2 | The phone's own driver, line by line | [Stock note](../research/adreno-830/notes/stock-driver.md), "Memory and sparse" | The 1 Dec log's sparse, subgroup and memory lines for 512.800.39, and its feature matrix against newer builds. |
| M15.3 | What the probe measured, and the settings for Enhanced | [Adreno 830 report](../research/adreno-830/README.md), section 4.1 | Real in both passes, not tests, constants, memory; the settings table for Enhanced; which wrapper code the phone runs. |
| M15.4 | How to read the probe | [probe README](../kit/wine/tools/d3d12probe/README.md), "Reading the summary" | Which lines are tests (only pass 2's highest level) and what a claimed level means. |
| M15.5 | The probe's output | [probe output](../kit/wine/results/2026-12-02-d3d12-probe-1.txt) | The full output of 2 Dec 2026: environment, DXGI, both passes, present test, summary. |
| M15.6 | Enhanced's first start: container, menu paths, stop rules, logs | [ENHANCED.md](../kit/wine/ENHANCED.md), "Step 5" | Steps 3 to 5, the launcher fallback and the log table (msgbox.show, dll.load, exception.unhandled). |
| M15.7 | The hook fix and Valve's Proton branches | [Wine and Proton 02](../research/13-wine-proton/02-open-questions-answered.md), section 1 | PR #3217 in detail, which Proton builds carry it, GameNative's x64 package, the other blockers. |
| M15.8 | The x86-64 fallbacks and other blockers (raw report, unchecked) | [Wine and Proton 01](../research/13-wine-proton/01-deep-research-report.md), "Workarounds, cheapest first" | Fallbacks 1 to 3 with their expected costs; d3d12core, NVAPI and two more stacks. |
| M15.9 | Enhanced on Snapdragon 8 Elite phones: telemetry, ARM64EC against x64 | [Enhanced note](../research/fps/notes/gap-gtav-enhanced.md), "Claims" | 35 claims on starting Enhanced on ARM, PR #2343's x64 label, and a first-test protocol. |
| M15.10 | vkd3d-proton 3.x: versions, requirements, feature levels | [Vulkan 07](../research/vulkan/07-translation-layers.md), section 3 | Hard requirements, release notes and the feature-level table (corrected 3 Dec). |
| M15.11 | Waves on V30, and the 128-lane tests | [Silicon check](../research/adreno-830/notes/verification/silicon-architecture.verify.md), "Cross-note questions" | Where V30's 128-wide setting comes from, Banners' compute tests, and what a game sees. |
| M15.12 | The probe on System, 64-wide waves, V38 against V30 | [Adreno 830 report](../research/adreno-830/README.md), section 9 | Tests 7, 8 and 13 of the Adreno 830 report, cheapest first. |
