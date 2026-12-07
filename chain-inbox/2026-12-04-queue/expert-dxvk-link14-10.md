# expert/dxvk, link 14: DXVK's driver adaptations, tiler paths, configuration rules, environment variables and logs

> **Slice:** `expert-dxvk-link14-10` · **Prefix:** `VN` · **Sections:** 20 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 4 of 6 data lines (as staged: 20 of 30)

These sections add how DXVK reads its configuration (precedence, silent failures, a 259-character limit per environment variable under Wine), every variable and option it reads, what its start-up log says and in which file, and what upstream Turnip offers it. The main finding: `dxgi.maxDeviceMemory` changes only the adapter description's `DedicatedVideoMemory`, never the budget `QueryVideoMemoryInfo()` returns, in 2.4.1 and at the pin, so S14.4 reaches only a game that sizes its streaming from the description. Second: a `DXVK_CONFIG` of 260 characters or more is dropped whole, without a message.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| In the device (getPerfHints, determineShaderOptions) | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), "In the device (getPerfHints, determineShaderOptions)" | VND1 | D14.4, D14.5 |
| 7. Device filtering and selection | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), section 7 | VND2 | D14.1 |
| 8. Tile-based GPUs: every place the core adapts | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), section 8 | VND3, VND4, VND5 | D14.5, D14.6, L14.4 |
| 9. Feature levels | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), section 9 | VND6 | D14.10, L14.18 |
| 10. The owner's phone | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), section 10 | VND7 | D14.15, L14.9, D14.31, B14.6, O14.2 |
| Pitfalls | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), "Pitfalls" | VND8, VND9 | — |
| How to change it | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), "How to change it" | nothing new: recipes for adding a feature or a driver workaround upstream; in a sibling slice hold the facts they rest on | — |
| How to check | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), "How to check" | nothing new: the device log and `dxvk.tilerMode = True` on a desktop GPU; the log lines are D14.32 and in a sibling slice | D14.32 |
| In flux at the pin | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), "In flux at the pin" | VND10 | — |
| Terms | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), "Terms" | nothing new: definitions only | — |
| 1. The model in one screen | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), section 1 | VND11 | D14.30 |
| 2. Map | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), section 2 | nothing new: file map | — |
| 3. Where options come from, and who wins | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), section 3 | VND12, VND13, VND14 | D17.17, D14.30 |
| 4. Syntax and value types | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), section 4 | VND15 | D17.17 |
| 5. Built-in application profiles | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), section 5 | VND16, VND17 | D14.30, D14.38 |
| 6. Every environment variable DXVK reads | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), section 6 | VND18, VND19, VND20 | D14.31, D14.19, D16.16, L14.13 |
| 7. The option reference | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), section 7 | VND21, VND22, VND23, VND24 | D14.33, D14.38, S14.5, S14.6 |
| 8. Logs | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), section 8 | VND25, VND26, VND27 | D14.31, D14.32 |
| 9. Debug modes and tools | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), section 9 | VND28, VND29 | D14.37, D14.33 |
| 10. Debugging method under DXVK's rules | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), section 10 | VND30 | D14.34, D14.42 |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| VND5 | DXVK `94c9033e` ("Don't override render flags with secondary command buffers", 30 Nov 2026) fixes tiler mode's secondary-buffer flag overwriting the local-read flag; it is after the v3.2 tag and in no release. In tiler mode explicit `Flush()` calls without an event are ignored while a multisampled pass is unresolved (`m_hasPendingUnresolvedPass`, a Unity heuristic). | [doc] | src | [expert/dxvk/09](../../expert/dxvk/09-vulkan-requirements-and-drivers.md), section 8 | link 14; DXVK 3.2 on a tiler carries the local-read flag bug; relevant to a 3.2 arm of C14.4 |
| VND12 | DXVK precedence: `DXVK_CONFIG` > the file (`DXVK_CONFIG_FILE`, else `dxvk.conf` relative to the working directory, not the executable's folder) > the built-in profile > the `getOption()` default. `Config::setOption()` uses `insert_or_assign` (env beats file per key) and `Config::merge()` uses `insert` (a profile only fills keys the user left unset; its other keys stay). (Labels: [doc]; the working-directory reading [inferred].) | [doc] | src | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), section 3 | link 14; refines D14.30 (a user key overrides the GTA V profile for that key only) |
| VND20 | `ENABLE_GAMESCOPE_WSI=1` makes DXVK's presenter assume Gamescope's fence-signal bug (`m_hasGamescopeFenceSignalBug`); `DXVK_WSI_DRIVER` is required only for native builds (Win32 by default on Windows builds); `DXVK_FRAME_RATE` was removed in `dae35be7` (17 Nov 2025, v3.0) and `DXVK_STATE_CACHE` with the state cache in 2.7. | [doc] | src | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), section 6 | link 14; matches L14.13 and D14.19 |
| VND28 | `DXVK_DEBUG` is decided by an `else if` chain in `DxvkInstance::initVulkanInstance()`: `validation`, then `markers` (capture and markers), then `capture` or `dxvk.enableDebugUtils` or an implied capture, then `hang` (capture and hang). So `DXVK_DEBUG=hang` with `dxvk.enableDebugUtils = True` gives capture only, without hang tracking; with no flag VK_EXT_debug_utils is not enabled at all. | [doc] | src | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), section 9 | link 14; refines D14.37 and S14.6: run hang mode alone |
| VND29 | DXVK forces `d3d11.cachedDynamicResources` to all when apitrace's `dxgitrace.dll` is loaded (`IsAPITracingDXGI()`, `d3d11_options.cpp`); an apitrace capture of a commercial game is game material and never enters this repository. | [doc] | report | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), section 9 | link 14; a traced run does not perform like an untraced one |
| VND30 | DXVK's debugging order (its AGENTS.md): reproducer first, bisect if a regression, then a report filed by a human through `.github/ISSUE_TEMPLATE/bug_report.yml`, whose required tick box says the description is not a pasted language-model answer; when bisecting builds, test with `DXVK_SHADER_CACHE=0`, as two dirty builds can share a version string. | [doc] | report | [expert/dxvk/10](../../expert/dxvk/10-config-debugging-testing.md), section 10 | link 14; refines D14.34 and B14.7: a session may not draft the report text |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| VNL1 | S14.4's memory caps change only the adapter description; a game that sizes its streaming from `QueryVideoMemoryInfo()` still sees the live budget on Turnip (4,805 MB in the probe) or the whole heap on Qualcomm's driver. S14.4 can help GTA V only if GTA V reads the description, which is unread (VNO1); L14.10's "telling the game less" is not guaranteed. | VND24, D14.13, D14.15, L14.10, S14.4, D14.43 | link 14; qualifies L14.10 and S14.4 |
| VNL2 | Any `DXVK_CONFIG` typed in GameNative must be under 260 characters, `;`-joined, with no blank inside a value and `True`/`False` for switches; a failure in any of these is silent, so every DXVK_CONFIG run must read "Found config env:" and "Effective configuration:" in the DXGI log. | VND11, VND13, VND15, VND25, D17.17, O14.3 | link 14 and link 17; refines O14.3's check |
| VNL3 | The first info log from the phone must be read from both files (adapter and configuration in `<exe>_dxgi.log`, device and feature level in `<exe>_d3d11.log`), with memory sizes taken from the MiB or budget lines, and Qualcomm's driver version read as 0.800.39. B14.1's parser needs all three rules. | VND25, VND26, VND8, B14.1, S14.1 | link 14; refines B14.1 |
| VNL4 | No DXVK workaround can target a fixed Qualcomm driver version as long as it is written in Qualcomm's numbering: multi-draw stays off for every Qualcomm build, the 512.800.39 on the phone included, whatever a newer driver fixes. | VND8, D14.4 | link 14; strengthens L14.3 (Turnip keeps multi-draw) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| VNO1 | Whether GTA V Legacy sizes its texture streaming from DXGI's `DedicatedVideoMemory` (which `dxgi.maxDeviceMemory` lowers) or from `QueryVideoMemoryInfo()` (which it does not) | One run with S14.4 against one without, from cool starts, reading DXVK_HUD's memory item for the same route; or a source-level reading of what DXVK's DXGI is asked, with `DXVK_LOG_LEVEL=trace` if those calls trace | phone, GTA V in gameplay | Whether S14.4 is a lever at all for GTA V (L14.10) |
| VNO2 | Whether DXVK's first info log on the phone prints Qualcomm's driver as 0.800.39 (as computed) and whether the Turnip heap's GiB figure is mangled by the format | S14.1's run on each driver | phone, a Direct3D 11 program on DXVK | VNL3's parsing rules for B14.1 |

## Corrections found

- **Chain D14.31** lists DXVK_LOG_LEVEL's values as none, error, warn, info and debug. DXVK also accepts `trace` (`Logger::getMinLogLevel()`, `src/util/log/log.cpp`, at v2.4.1 and at the pin), and any other value gives info. Staged as VND18; a refinement, not a reversal.
- **Chain D14.13 and S14.4** say `dxgi.maxDeviceMemory` and `dxgi.maxSharedMemory` change "what games are told" and that "a streaming game budgets less". At the source they lower only the adapter description's sizes; `QueryVideoMemoryInfo()`'s budget is unchanged (`src/dxgi/dxgi_adapter.cpp`, pin and v2.4.1). Staged as VND24 and VNL1; S14.4's effect holds only for a game that reads the description.
