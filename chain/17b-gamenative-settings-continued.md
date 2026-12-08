# Link 17, continued: GameNative's settings on this phone: what each does and where it is

The rest of [link 17](17-gamenative-settings.md), whose own file reached its budget on 8 December 2026. Its lines belong to link 17 and number on from that file's (`python3 kit/f7.py chain next 17`); the two files are one link, read in order. `f7 chain link 17` shows both.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D17.46 | GameNative #2567 (`41de9fd`, 5 Dec, in v1.4.2) changes the in-game upscaler, still Off by default: a new Automatic backend reads the FPS limiter's target, thermal headroom and battery temperature, with a "Cool when hot" toggle; the NPU backends are offered whenever the payload holds Qualcomm's QNN HTP skeleton V79 or V81, the `/dev/fastrpc-*` check removed. The commit says the NPU work is not "reachable on a device without a CDSP"; whether an app on this phone reaches the CDSP is unread | [doc] | GameNative commit 41de9fd (#2567) and `NeuralscaleSettings.kt` at 5e5103b, read 8 Dec 2026; [DIGEST](../research/pool/DIGEST.md), "5 December 2026" |

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|
| S17.34 | Auto-apply known config before Enhanced's first launch | Settings › Emulation › Auto-apply known config: off before the first launch, or open Edit container after it and check the set-up | On by default it replaces a new container's defaults with GameNative's known config at a game's first launch (D17.29), which can undo the probe's set-up (Wine 7014, VKD3D 3.1, Feature Level 12_0) | untested: read with O17.10 | D17.29, L17.1, C17.1 |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
| M17.1 | GameNative's defaults on a Fold 7 | [GameNative 02](../research/gamenative/02-what-gamenative-sets-on-a-fold-7.md), section 2 | Each default with its code constant; sections 3 and 4: the screen-size rule, power control. |
| M17.2 | Every GameNative feature on a Fold 7 | [GameNative 04](../research/gamenative/04-features-and-settings.md), section 2 | The FPS limiter, Power Control, Optimize, the run file; sections 1 and 6: screen, storage. |
| M17.3 | Anti-cheat mode | [GameNative 05](../research/gamenative/05-anti-cheat-mode.md), section 2 | What Enable Anti-Cheat needs, changes and costs. |
| M17.4 | What GameNative uploads | [GameNative 06](../research/gamenative/06-privacy-and-uploads.md), section 5 | The suggested privacy settings and what each switch stops. |
| M17.5 | The GameNative track's experiment order | [GameNative 08](../research/gamenative/08-action-plan.md), "Step 5" | The protocol, the six experiments and what is left off on purpose. |
| M17.6 | How GameNative picks and loads a driver | [Adreno 830](../research/adreno-830/README.md), section 3.4 | The two driver lists, the defaults by GPU name, nolrz, the Vulkan version and the wrapper. |
| M17.7 | DXVK's options through GameNative | [DXVK 20](../research/upstream-dxvk/20-dxvk-on-the-fold-7.md), section 4 | DXVK_CONFIG's parsing, DXVK's own limiter and present wait. |
| M17.8 | Turnip in each app | [Turnip 04](../research/turnip-adreno830/04-what-to-use-in-each-app.md), section 1 | Which Turnip and which switches for GameNative. |
| M17.9 | Vulkan A/Bs for GTA V | [Vulkan 11](../research/vulkan/11-what-it-means-for-the-fold-7.md), section 4 | The nolrz and DXVK 3.2 A/Bs queued once a game runs. |
| M17.10 | ntsync and FEX under GameNative | [Wine and Proton 02](../research/13-wine-proton/02-open-questions-answered.md), section 3 | How GameNative's Wine picks kernel or userspace ntsync; section 2: FEX's gn steps. |
| M17.11 | FEX's TSO advice for this CPU | [firmware 04](../research/13-fold7-firmware-and-android/04-coding-for-it.md), section 4.2 | The CPU's LRCPC features and FEX 2404's advice on TSO. |
| M17.12 | Optimize, from the engines study | [design study 02](../research/13-banana-native/design-patterns-and-engines/02-engines.md), "GameNative (Winlator lineage)" | Optimize's presets and what it records. |
