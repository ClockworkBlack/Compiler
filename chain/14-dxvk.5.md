# Link 14, page 5: DXVK: Direct3D 8 to 11 on Vulkan, what GTA V Legacy runs on, continued

Page 5 of [link 14](14-dxvk.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 14's numbering (`python3 kit/f7.py chain next 14` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|

## Logic

| ID | From | Therefore |
|---|---|---|
| L14.46 | D14.311, D14.312, D14.3, L14.2 | A first DXVK 2.7+ or 3.x run on either Adreno driver can fail at the gate where 2.4.1-gplasync passed, on maintenance5 (required from 2.7), depthClipEnable, maintenance6 or load_store_op_none (from 3.0); the info log's "Skipping:" line (2.7+) names it. Other phones' lists show all four for Qualcomm's driver (D14.3), so a refusal is unlikely but must be read, not assumed. Refines L14.2: depthClipEnable is a fourth row 2.4.1 did not require. |
| L14.47 | D14.63, D14.13, D14.15, L14.10, S14.4, D14.43 | S14.4's memory caps change only the adapter description; a game that sizes its streaming from `QueryVideoMemoryInfo()` still sees the live budget on Turnip (4,805 MB in the probe) or the whole heap on Qualcomm's driver. S14.4 can help GTA V only if GTA V reads the description, which is unread; L14.10's "telling the game less" is not guaranteed. Refines L14.10: the cap reaches GTA V only if it sizes from the adapter description. |
| L14.48 | D14.326, D14.327, D14.329, D14.336, D14.337, D17.17, O14.3 | Any `DXVK_CONFIG` typed in GameNative must be under 260 characters, `;`-joined, with no blank inside a value and `True`/`False` for switches; a failure in any of these is silent, so every DXVK_CONFIG run must read "Found config env:" and "Effective configuration:" in the DXGI log. Refines O14.3: the silent ways a typed value can fail, and where to read that it arrived. |
| L14.49 | D14.336, D14.337, D14.338, D14.180, B14.1, S14.1 | The first info log from the phone must be read from both files (adapter and configuration in `<exe>_dxgi.log`, device and feature level in `<exe>_d3d11.log`), with memory sizes taken from the MiB lines, as DXVK at the pin prints heap and budget sizes of 1 GiB or more without zero padding (2.4.1 prints heap sizes in MiB), and Qualcomm's driver version read as 0.800.39. B14.1's parser needs all three rules. Refines B14.1: which file holds which lines, and how to read the sizes and Qualcomm's version. |
| L14.50 | D14.49, L14.26, D14.13, C14.4, O14.6 | A 3.2 arm differs from 2.4.1-gplasync in what GTA V reads as non-local (shared) budget: the full device-local budget on 3.2 against 0 before. If GTA V sizes anything from that segment, memory behaviour can change between arms for this reason alone; read the HUD's memory item in both. Refines O14.6: a 3.2 arm also changes the non-local budget GTA V reads. |
| L14.51 | D11.267, D14.97, D14.92, D14.32, O14.1 | The first info-level DXVK log on the phone answers the gate in one line per Vulkan device: "Found device: … (… <version>)" names the driver the Wrapper exposed, and either nothing or a single "Skipping:" reason follows. A driver missing two required rows shows only the first, so a failed gate on one driver needs a fixed rerun before a second gap is known; B14.2's report check lists every missing row, which DXVK's log does not. Refines B14.2: DXVK's log names one missing row a run, the report check all of them. |
| L14.52 | D14.258, D14.261, D14.265, D14.15, S14.1 | The first info-level DXVK run on the phone (S14.1) settles which DXVK version GameNative unpacked, which D14.15 could only infer: the 'DXVK:' line comes before any device line. Refines L14.29: the version line is an info-level line, so it needs an info-level run. |
| L14.53 | D14.262, D14.158, D14.30, L14.16 | A `dxvk.conf` or `DXVK_CONFIG` entry for GTA V beats the built-in 'GTA V performance issues' profile, so an A/B of `d3d11.cachedDynamicResources` must state the user value on both arms. Refines L14.16: an A/B of the profile's key must state the user value on both arms. |
| L14.54 | D14.260, D14.18 | Whether the compile workers run truly in the background on the phone depends on how Wine maps `THREAD_PRIORITY_LOWEST` to Linux; D14.18's 'lowest priority' is the Win32 request, not a measured scheduling class. |
| L14.55 | D14.275, D14.276, L14.6, D14.19 | On the phone DXVK 3.x's IR cache fills more slowly than one run suggests: a session Android ends by killing GameNative loses up to the last 31 converted shaders, and a switch of driver or DXVK version starts the cache over. L14.6's 'judge each change on its second run' holds for the driver's pipeline cache; for 3.x's IR cache the second run after a clean exit is the safe one. Refines L14.6: for DXVK 3.x's shader cache the second run after a clean exit is the safe one. |
| L14.56 | D14.66, D14.232, D14.233, D14.234, D14.237, D14.8, D14.9 | Upstream Turnip gives DXVK usable GPL (both properties), so with it a new state costs a fast link on dxvk-cs and the optimised pipeline follows on a worker; Qualcomm's stock driver has no GPL, so every new state and every compute shader's first dispatch compiles on dxvk-cs. Even on Turnip, GTA V's tessellated or geometry-shader draws and the fast-link exceptions still compile on dxvk-cs at first use. Refines L14.5: compute shaders' first dispatches and geometry or tessellation draws. |
| L14.57 | D14.230, D14.33, C14.8 | `dxvk.enableGraphicsPipelineLibrary = True` on Turnip would stop all background optimised compiles (less worker heat, D14.230) at the price of slower fast-linked pipelines; it trades compile heat for GPU time, and nothing measures either side on the Adreno 830. |
| L14.58 | D14.184, D14.185, D14.238, D14.9, D14.8 | On upstream Turnip DXVK's remaining first-draw compiles reduce to the non-EDS3 cases (wireframe, conservative rasterisation, dual-source blending, interface mismatches, format-emulation swizzles) and the unqueued geometry or tessellation libraries; a library rebuild skips SPIR-V through module identifiers. On Qualcomm's stock driver none of this applies: no GPL, no EDS3. |
| L14.59 | D14.245, D14.32, S14.6 | Moving GTA V's DXVK_CONFIG from 2.4.1-gplasync to a 3.x arm needs one check: keys that 3.0 removed are ignored without warning yet still listed under 'Effective configuration', so the log line alone does not prove an option acts. |
| L14.60 | D14.239, D14.240, L14.6, D14.25 | Every DXVK build from a new commit (a WCP of master, a gplasync release) starts with an empty IR cache and, after a driver change, empty driver pipelines; so each arm of the DXVK A/B (D14.25) and each driver switch pays a full first-run compile, and only runs after it compare. |
| L14.61 | D14.257, D14.256, L14.18, D14.10, D14.5 | Through DXVK the Fold 7 looks to a Direct3D 11 game like a non-tiler with separate memory (both flags FALSE) at feature level at most 12_0 on Turnip, never 12_1; so GTA V Legacy picks its desktop paths, and every tiler saving must come from DXVK's own tiler mode (2.6 on) or the driver, not the game. |
| L14.62 | D14.203, D14.252, C14.8, C7.3 | Two Direct3D 11 options trade picture for GPU work without touching the game's settings: `d3d11.samplerAnisotropy` (lower anisotropy on linear samplers) and `d3d11.maxTessFactor` (lower tessellation). Both are untested and fit the 'one change per session' rule only after a baseline; neither caps frames. |
| L14.63 | D14.207, D14.210, D14.211, D14.213, D14.227 | Three Direct3D 11 behaviours GTA V Legacy may meet on the phone with any DXVK: predication never skips draws (D14.213), mapping of a GPU-read buffer renames only in cached memory (D14.207), and query polling forces flushes even on a tiler (D14.210, D14.211). Each costs GPU or CPU time, none is a fault; the info log's 'SetPredication: Stub' line and the HUD's submissions count show whether the first and third apply. |
| L14.64 | D14.279, D14.280, D14.281, D14.290, D14.26 | GTA V's game thread on the phone can be held in three DXVK places per frame: the acquire wait for the previous present (D14.279, D14.280), the CS thread's 32-buffer cap when submission is held up by an acquire (D14.281), and the frame-latency wait that enforces the cap (D14.290). Only the last is the limiter; uneven frames at a steady average with the HUD showing GPU stalls point first at presentation, not the Adreno. |
| L14.65 | D14.293, D14.294, D14.307, L7.21, C7.3, C14.4 | The game's VSync setting does not mean the same thing across C14.4's arms: on 2.4.1-gplasync VSync Half presents each frame twice, on 2.7.1-1, 3.1.1 and 3.2 it is FIFO plus DXVK's own limiter at half of Wine's reported refresh. Keeping the game's VSync off (C7.3) keeps the arms comparable; a VSync Half run on 2.5+ will log "Enabling frame rate limiter" with no DXVK_CONFIG at all. Refines L7.21: which arms of the DXVK A/B present twice, and the limiter line a VSync Half run logs from 2.5. |
| L14.66 | D14.167, D14.292, D14.26, S14.3 | S14.3's `dxgi.maxFrameRate=30` behaves the same in every version (positive), but a negative value means "only if exceeded" up to 3.1.1 and a plain cap from 3.2; any snippet with a negative cap must name its DXVK version. |
| L14.67 | D14.295, D14.306, C14.5, B14.4, D7.64 | DXVK's own cap is a host-clock grid not tied to vblank, so on a 60 Hz composition path its 30 fps holds can show as 16.7/50 ms frames; GameNative's limiter, which under Gamescope holds its cap on the display's real vblank grid (D7.64), is the better primary cap, and running both lets the lower one win with the worse pacing. This supports C14.5 and B14.4's single-limiter arms. |
| L14.68 | D14.298, D14.299, D14.28, C14.6 | Present timing is out of reach on Qualcomm's driver twice over: Android 16 lacks the extension (D14.28) and, under Wine, DXVK distrusts any non-listed driver's calibration on a QPC mismatch. On Turnip it would still need VSync on and a limit below the refresh rate. C14.6 stands. Refines L14.32: on Turnip the limit must also sit below the refresh rate. |
| L14.69 | D14.305, D14.36, S14.2 | DXVK_HUD's `frametimes` cannot judge pacing on the phone (GPU timestamps, not display), and `gpuload` reads low whenever the submit thread waits in acquire; f7 bench's late-frame verdict or SurfaceFlinger latency stays the judge, the HUD only a DXVK-side view. |
| L14.70 | D13.375, D13.376, D14.25, D15.43 | A DXVK arm taken from Valve's Proton 11 (for example D15.43's ARM64X build) is neither 2.7.1 nor 3.x: it has 3.x's Direct3D 10/11 compiler, heaps and shader cache on a February base, so a result from it cannot be credited to a tagged DXVK version in C14.4's order, and its log's "2.7.1" must not be read as gplasync 2.7.1-1's base. Refines L14.15: a DXVK taken from Valve's Proton 11 is no tagged version. |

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
