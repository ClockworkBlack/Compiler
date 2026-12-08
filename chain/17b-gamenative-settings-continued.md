# Link 17, continued: GameNative's settings on this phone: what each does and where it is

The rest of [link 17](17-gamenative-settings.md), whose own file reached its budget on 8 December 2026. Its lines belong to link 17 and number on from that file's (`python3 kit/f7.py chain next 17`); the two files are one link, read in order. `f7 chain link 17` shows both.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D17.46 | GameNative #2567 (`41de9fd`, 5 Dec, in v1.4.2) changes the in-game upscaler, still Off by default: a new Automatic backend reads the FPS limiter's target, thermal headroom and battery temperature, with a "Cool when hot" toggle; the NPU backends are offered whenever the payload holds Qualcomm's QNN HTP skeleton V79 or V81, the `/dev/fastrpc-*` check removed. The commit says the NPU work is not "reachable on a device without a CDSP"; whether an app on this phone reaches the CDSP is unread | [doc] | GameNative commit 41de9fd (#2567) and `NeuralscaleSettings.kt` at 5e5103b, read 8 Dec 2026; [DIGEST](../research/pool/DIGEST.md), "5 December 2026" |
| D17.47 | FEX reads true/false and number settings with `strtoull` (base 0), so "true" in a FEX JSON file or variable reads as 0, which is off: write 1 and 0. `FEX_SMCCHECKS` takes only lower-case `none`, `mtrack` or `full`, and anything else turns detection off (`none`); in a JSON file it needs the number (0, 1 or 2) | [doc] (FEX main `efe2bb7c6373`; read in the expert file only) | [FEX 01](../expert/fex/01-tree-build-config.md), section 5.4 |
| D17.48 | `X87ReducedPrecision` (off by FEX's default) does x87 maths in 64-bit doubles with inline instructions instead of 80-bit software calls; it ignores the precision the game sets and 'may result in rendering bugs'. FEX fixes the choice once per process, when the decoder is built | [doc] (FEX main `efe2bb7c6373`; read in the expert file only) | [FEX 05](../expert/fex/05-flags-x87-and-vectors.md), section 5 |
| D17.49 | FEX's disk cache (`FEX_DISKCACHE=1`, off by default; added in FEX-2609) keys each stored block by file and offset, by FEX's format number and the host's features, and by every setting that changes the generated code (TSO, Multiblock, SMC, x87 and others). Under Wine it lives in `%LOCALAPPDATA%\fex-emu\`, or the current folder if `LOCALAPPDATA` is unset. A FEX build with a new format number deletes the older cache at its first start | [doc] (FEX main `efe2bb7c6373`; read in the expert file only) | [FEX 07](../expert/fex/07-code-cache-and-performance.md), section 4.1; [FEX 07](../expert/fex/07-code-cache-and-performance.md), section 1 |
| D17.50 | GameNative's FEXCore presets also set x87 precision: Intermediate, Performance, Extreme and Denuvo `FEX_X87REDUCEDPRECISION=1`; Stability and Compatibility 0 | [doc] | GameNative at `14c5905` (v1.4.1), `app/src/main/java/com/winlator/fexcore/FEXCorePresetManager.java` lines 23–78, read 8 Dec 2026; [FPS note, translation stack](../research/fps/notes/gtav-translation-stack.md), "Claims" (translation-stack-04) |
| D17.51 | In the wrapper's code, BCn Emulation auto (`WRAPPER_EMULATE_BCN=3`, also its default) emulates nothing on Turnip, nor on Qualcomm's driver from 512.530 when it decodes BC natively; Transcoder sets `WRAPPER_BCN_GPU`, which the wrapper does not read. The probe (2 Dec) ran with `WRAPPER_EMULATE_BCN=3`, `WRAPPER_USE_BCN_CACHE=1`, `WRAPPER_BCN_GPU=0` and `WRAPPER_ASTC_BLOCK=8x8` | [doc] (the wrapper's and GameNative's source at their heads of 3 Dec, read in the note only); [F7] (the probe's variables) | [Adreno 830 translation-layers note](../research/adreno-830/notes/translation-layers.md), "Claims" (translation-layers-40 and -41); [the probe's file](../kit/wine/results/2026-12-02-d3d12-probe-1.txt), lines 20–32 |

## Logic

| ID | From | Therefore |
|---|---|---|
| L17.15 | D13.71, D13.70, L17.14, S17.29 | Use FEX code caches would load caches built elsewhere whatever the container's preset (D13.71): a cache built with TSO off would run unordered code in an Intermediate container [inferred]. Keep it off for every GTA V test, as now (L17.14). Capture is off in GameNative's seven per-program files (D13.70), so with Upload FEX code maps on it records the game and the launcher, not the service [inferred from the code] |
| L17.16 | D17.50, D17.48, D8.17, L17.7 | A preset change moves x87 as well as TSO: Intermediate and Performance turn reduced x87 precision on, Stability and Compatibility off (D17.50). GTA V is 64-bit code, whose floating-point maths compilers put in SSE rather than x87, so it most likely touches little of the game [inferred]. Still, a difference between Stability and Intermediate has three candidate causes (vector TSO, memcpy TSO, x87); the 7012 run tested x87 alone (D8.17) |
| L17.17 | D17.47, D13.70, D8.16 | Type every FEX container variable as 1 or 0, never true or false, and `FEX_SMCCHECKS` only as lower-case none, mtrack or full: a wrong form turns the option off without a word (D17.47). GameNative's own files write "1" and "0" (D13.70), so the service's file of D8.16 reads as meant |
| L17.18 | D17.44, D17.9, S17.20 | D17.44's two untested routes for nocb can be checked without a measurement: put startup on the same TU_DEBUG line, and Turnip logs the flags in effect when it starts (D17.9). The same line records which switches a driver arm ran with [inferred] |
| L17.19 | D17.51, D11.39, D17.1 | On this phone the wrapper's auto mode emulates no BC format: Turnip and Qualcomm's 512.800.39 both decode BC natively (D11.39), and auto gives 0 for both (D17.51). So BCn Emulation, its cache, Transcoder and Quality are no lever and no cost here; the probe's BCn variables changed nothing |

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|
| S17.34 | Auto-apply known config before Enhanced's first launch | Settings › Emulation › Auto-apply known config: off before the first launch, or open Edit container after it and check the set-up | On by default it replaces a new container's defaults with GameNative's known config at a game's first launch (D17.29), which can undo the probe's set-up (Wine 7014, VKD3D 3.1, Feature Level 12_0) | untested: read with O17.10 | D17.29, L17.1, C17.1 |
| S17.35 | `FEX_HOSTFEATURES=disableavx` | Edit container › Environment › +, Name FEX_HOSTFEATURES, Value disableavx | Hides AVX and with it FMA3, F16C, AVX2, BMI1 and BMI2 from the game; under Wine each 256-bit AVX operation runs as two NEON ones (D13.73) | untested: one arm after a Legacy baseline (O17.12); never on Enhanced until its CPU needs are read | D13.73, D2.9, D2.10 |
| S17.36 | `FEX_DISKCACHE=1` (the manifest's fex-cache arm) | Edit container › Environment › + | Keeps FEX's compiled blocks across launches, keyed by every code-changing setting; a FEX build with a new cache format empties it (D17.49) | untested: O17.11 | D17.49, L13.28 |

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O17.11 | The fex-cache arm of O17.5: does FEX's disk cache cut late frames on later launches? | After a Legacy baseline, from cool starts: `FEX_DISKCACHE=1` under Environment (S17.36), Use FEX code caches off (L17.15), the same FEX build in both arms. Launch once to warm it, then judge the next launch against the arm without the cache on its late frames, by hand | game running, cool starts | The warming launch no faster, as each compile also pays a lookup and a store; later launches with fewer compiles: fewer late frames in minute 1 and on first visits to a place, average fps unchanged [inferred: FEX compiles each block on the game's own thread the first time it runs, FEX 07, section 1] | S17.36, O17.5 |
| O17.12 | Does hiding AVX help GTA V Legacy? | After a Legacy baseline at 30 fps, one arm with `FEX_HOSTFEATURES=disableavx` (S17.35), from a cool start, judged by the floor verdict | game running, cool start | No gain, or a small one [inferred]: the game then takes an SSE path, and the only AVX cost figures come from other translators on an Apple M2 (D2.10). A failure at start means the game needs AVX | S17.35 |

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
