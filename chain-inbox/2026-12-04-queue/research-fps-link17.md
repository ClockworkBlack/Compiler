# research/fps, link 17: GTA V's in-game settings, scaling, and Banana Native's memory settings

> **Slice:** `research-fps-link17` · **Prefix:** `YE` · **Sections:** 6 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 3 of 9 data lines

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
| YED1 | GTA V's `-ignoreDifferentVideoCard` ("Don't reset settings with a new card", Rockstar's 2015 list; NVIDIA: "Prevents the game from resetting graphics options when swapping GPUs") is unconfirmed for current builds. The game keys the reset on the adapter description it stores in `settings.xml` (`VideoCardDescription`); DXVK reports the Vulkan driver's `deviceName` as that description unless `dxgi.customDeviceDesc` is set (upstream DXVK at `736e80b`, `src/dxgi/dxgi_adapter.cpp`, lines 416–418; `src/dxgi/dxgi_options.cpp`, line 209). | [doc]; [inferred] (that a driver swap triggers it) | src | [fps/04](../../research/fps/04-gta-v-in-gamenative.md), section 6; `research/fps/notes/verification/gtav-settings.verify.md`, gtav-settings-34; DXVK at `736e80b` | link 17; bears on every driver A/B of link 12 (O12.2): Turnip and Qualcomm's driver report different names |
| YED2 | GTA V Legacy keeps `Documents\Rockstar Games\GTA V\settings.xml` in the container; verified values on the AYN Thor were `Windowed` 2 (borderless), `ScreenWidth` 1280, `ScreenHeight` 720 and `VSync` 0 (Off). Launch options go in `commandline.txt` next to `GTA5.exe` or in the container's exec arguments. | [other] (AYN Thor); [doc] | report | [fps/04](../../research/fps/04-gta-v-in-gamenative.md), section 6 | link 17; where to read and fix S17.33 before a session (XZD8's crash reset) |
| YED3 | `-benchmark -benchmarkFrameTimes` runs GTA V's five scripted passes and exits; only the last, 117 s driving pass is judged, and the line must be removed afterwards. Nobody has used it on an 8 Elite device. | [other] | report | [fps/04](../../research/fps/04-gta-v-in-gamenative.md), section 6 | link 7; a repeatable CPU-bound reading for an A/B, not a floor test (D7.15 needs minutes of play) |
| YED4 | **Normal** is the lowest level of GTA V's eight quality drop-downs (Shader, Shadow, Texture, Water, Particles, Reflection, Post FX, Grass), and **Tessellation** also has Off, so "Normal preset" and "everything lowest" differ only in the sliders and toggles; DirectX 11 ran faster than 10 and 10.1 on PC (NVIDIA, 2015). | [doc]; [other] (PC) | repo | [fps/04](../../research/fps/04-gta-v-in-gamenative.md), section 6; [fps/01](../../research/fps/01-action-plan.md), section 3.3; `research/fps/notes/verification/gtav-settings.verify.md`, gtav-settings-16 | link 17; refines S17.33 ("Normal or lower") |
| YED5 | Memory costs of GTA V's settings on PC (NVIDIA, 2015): the best Texture Quality adds 1,335 MB of video memory at 1920x1080 with a frame rate "nearly identical on every setting"; 8x MSAA adds 1,211 MB at 1080p; Population Variety has "no effect on performance" and sets how many distinct models and textures are loaded (50 % loads 50 vehicles and 25 civilians). | [other] (PC) | repo | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 4.3; [fps/04](../../research/fps/04-gta-v-in-gamenative.md), section 6; `research/fps/notes/verification/gtav-settings.verify.md`, gtav-settings-05 | link 17; the size behind XZD8 (memory settings, not frame-rate ones) |
| YED6 | DroidPlay Core's render scale on a bare Galaxy S25 Edge beyond D7.4: at 100 % three development hosts ran 24.9, 21.0 and 25.6 fps from a cold start (the third with the GPU capped at 832–734 MHz from the first minutes); at 75 % 24.9, 29.2 and 28.1. A warm phone (12 Nov 2026, one run per level) ran 100 / 85 / 75 / 65 % at 20.4 / 19.9 / 20.6 / 20.7 fps with GPU clock medians of 734 / 525 / 607 / 566 MHz. Banana Native's default scene (about 960x540) is already near DroidPlay Core's 65 % step. | [8E] (Galaxy S25 Edge); [inferred] (the size comparison) | report | [fps/05](../../research/fps/05-frame-pacing-frame-generation-upscaling.md), section 6 | link 18; with D7.4: a lower render scale helped only on a cool phone; warm, the clock cap set the rate whatever the scale |
| YED7 | Banana Native's released memory switches for Ocarina: **RAM saver: Strong** (game page › Performance › Advanced) caps the texture cache at a sixth of MemTotal (1.8 GiB at 11 GiB), drops the two finest texture levels and needs gigabytes of free storage (on in all seven Odin 2 runs); **Soft textures** drops the finest level of large textures (unmeasured); **Max resolution**, **Texture pool x2** and frame generation all add memory; Preview's v0.3.55-preview carries "lower memory caps for Ocarina of Time on 12 GB phones" (PR #524, open). FPS 06 advises Strong off at first on 16 GB. | [doc]; [other] (AYN Odin 2) | report | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 3.2 | link 18; adds the switches beside D7.11 and D18.4 |
| YED8 | `DM_VK_IMG_RESERVE_MB=1536` pins Banana Native's texture-cache reserve; it was set in every Odin 2 run, so its own effect is not isolated, and a large permanent reserve gave 0.1–0.4 fps on a 15 GiB phone. The app's own shrink under memory pressure acts at 25 % pressure, but on the Odin 2 lmkd acted at 12–20 %, first. | [other] | report | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 3.2 | link 18; the app cannot outrun lmkd, so free memory at the start matters (D10.15, L10.13) |
| YED9 | On the 16 GB AYN Thor, 1280x720 left about 0.7 GB more free memory than 1920x1080. | [other] (AYN Thor) | report | [fps/06](../../research/fps/06-memory-and-platform-stability.md), section 4.3 | link 17; matches D1.10's 4 against 3.3 GB free |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| YEL1 | A GTA V driver A/B (Turnip V30 against a Banners-AIO, or against Qualcomm's driver) changes the adapter description DXVK reports, and the game may then reset `settings.xml` to its defaults (800x600, VSync Half). Either add `-ignoreDifferentVideoCard` to the exec arguments, or pin the name with `DXVK_CONFIG` `dxgi.customDeviceDesc=…`, and in any case open Settings › Graphics after each driver change, or the A/B compares two different game settings. | YED1, YED2, D7.8, O12.2 | link 17 (and link 12) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| YEO1 | Whether GTA V Legacy's current build resets its graphics settings on a driver change, and whether `-ignoreDifferentVideoCard` still prevents it | At the first driver A/B: note `VideoCardDescription` and the resolution in `settings.xml` before and after the switch, once without and once with the switch | A launch that reaches gameplay | Whether YEL1's guard is needed in every A/B |

## Corrections found

None.
