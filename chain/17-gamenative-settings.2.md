# Link 17, page 2: GameNative's settings on this phone: what each does and where it is, continued

Page 2 of [link 17](17-gamenative-settings.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 17's numbering (`python3 kit/f7.py chain next 17` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D17.46 | In the public GameNative/mesa wrapper source, automatic BCn mode (GameNative's default) turns BCn texture emulation off for Turnip always, and for Qualcomm's driver from 512.530 when the driver has native BC; nothing in that source reads `WRAPPER_BCN_GPU`, which the Transcoder setting writes. Whether the phone's wrapper is that code is open (L12.22). | [doc] | [adreno-830/notes/translation-layers](../research/adreno-830/notes/translation-layers.md), "Summary" |
| D17.47 | `MESA_VK_VERSION_OVERRIDE` does nothing in Turnip: its reader `vk_get_version_override()` (src/vulkan/util/vk_util.c line 56, Mesa d6cc2dc) is called by other drivers (Asahi, PowerVR, PanVK, Venus, KosmicKrisp), never by Turnip. `MESA_NO_ERROR` is for OpenGL only; GameNative sets it to 1 itself (`XServerScreen.kt`), which is why the probe lists it. | [doc] | [adreno-830/verification/custom-drivers.verify](../research/adreno-830/notes/verification/custom-drivers.verify.md), "Corrected statements for the final report" |
| D17.48 | GameNative adds `FD_DEV_FEATURES=enable_tp_ubwc_flag_hint=1` by itself only on Samsung phones with an Adreno 740 (when the container has no FD_DEV_FEATURES); a known config that carries the hint keeps it on any Samsung phone, the Fold 7 included, and has it stripped on other brands. | [doc] | [gamenative/02](../research/gamenative/02-what-gamenative-sets-on-a-fold-7.md), section 5 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L17.15 | D12.89, S17.20, D16.16 | S17.20's `MESA_SHADER_CACHE_MAX_SIZE=1G` equals Mesa's own default for a package built without `shader-cache-max-size`; its effect is to undo GameNative's container default of 512 MB (D16.16), not to enlarge the cache beyond Mesa's default [inferred]. Refines S17.20: 1G only restores Mesa's own default over GameNative's 512 MB. |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
