# research/fps, link 17: GTA V's in-game settings, scaling, and Banana Native's memory settings

> **Slice:** `research-fps-link17` · **Prefix:** `YE` · **Sections:** 6 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 0 of 0 data lines (as staged: 3 of 9)

The GTA V settings themselves are already chain lines (D7.22, L7.24, D7.8, D17.33, D17.43). New here: the launch options and the settings file, and a source read behind the report's "silent reset" warning: DXVK reports the Vulkan driver's device name as the adapter description unless `dxgi.customDeviceDesc` is set, so a driver A/B (Turnip against Qualcomm's driver, O12.2) may reset GTA V's graphics settings, and `-ignoreDifferentVideoCard` or a fixed `dxgi.customDeviceDesc` are the guards. Banana Native's released memory switches and the warm-phone render-scale runs on a Galaxy S25 Edge are also new.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| 3.3 In the game | [fps/01](../../research/fps/01-action-plan.md), section 3.3 | YED4 | D7.22, L7.24, D7.8, D1.9, XZD8 (staged) |
| Bottom line | [fps/04](../../research/fps/04-gta-v-in-gamenative.md), "Bottom line" | nothing new: the points are held | D7.13, C7.3, C17.2, D7.8, D7.5, L7.24, C12.3, L13.20, C17.5, S14.4, C7.7 |
| 6. In-game settings | [fps/04](../../research/fps/04-gta-v-in-gamenative.md), section 6 | YED1, YED2, YED3, YED4, YED5, YEL1, YEO1 | D7.22, L7.24, D7.8, D8.2, D1.10 |
| 6. Upscaling and resolution | [fps/05](../../research/fps/05-frame-pacing-frame-generation-upscaling.md), section 6 | YED6 | D3.8, D3.1, D7.4, D7.22, D1.10, D17.43, S17.6, YAD19, YAD20, YAD30 (staged) |
| 3.2 Settings in the released app | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 3.2 | YED7, YED8 | D7.11, D18.4, S18.8 |
| 4.3 Resolution and texture settings as memory levers | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 4.3 | YED9 | D1.10, XZD8 (staged) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| YEO1 | Whether GTA V Legacy's current build resets its graphics settings on a driver change, and whether `-ignoreDifferentVideoCard` still prevents it | At the first driver A/B: note `VideoCardDescription` and the resolution in `settings.xml` before and after the switch, once without and once with the switch | A launch that reaches gameplay | Whether YEL1's guard is needed in every A/B |

## Corrections found

None.
