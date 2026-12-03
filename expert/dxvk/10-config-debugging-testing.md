# Configuration, logs, debugging and testing in DXVK

> **Project:** DXVK · **Pin:** `736e80bedeb4` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dxvk)
> **Read this when:** a `dxvk.conf` setting or a `DXVK_CONFIG` value seems to do nothing; you need to know whether a game has a built-in profile and what it sets; you are reading a DXVK log, or need one from the phone; you need a capture, a hang location, a shader dump or validation output; you are about to bisect a regression or prepare the facts for a bug report; you want to add an option or a per-game entry; you ask what tests DXVK has.
> **Read first:** [00-ai-rules.md](../00-ai-rules.md#dxvk) (DXVK's rules for AI work), [01](01-tree-build-contributing.md) (tree, build, the logger and config classes in `src/util/`). Front-end options in depth: [06, section 14](06-d3d11-and-dxgi.md#14-front-end-options) and [07, section 13](07-d3d9-and-d3d8.md#13-options). The HUD: [08, section 12](08-presentation-and-frame-pacing.md#12-the-hud). Reading a log from the phone: [09, section 10](09-vulkan-requirements-and-drivers.md#10-the-owners-phone).
> **Covers:** `src/util/config/config.h`, `src/util/config/config.cpp` (the parser and the profile tables in full, the profile list by script), `src/util/util_env.cpp`, `src/util/log/log.cpp`, `src/dxvk/dxvk_options.cpp`, `src/dxvk/dxvk_options.h`, `src/d3d11/d3d11_options.cpp`, `src/d3d9/d3d9_options.cpp`, `src/d3d8/d3d8_options.cpp`, `src/dxgi/dxgi_options.cpp`, `src/dxvk/dxvk_instance.cpp`, `src/dxvk/dxvk_device_filter.cpp`, `src/dxvk/dxvk_hang.cpp`, `src/dxvk/hud/dxvk_hud_item.cpp` (parsing only), `dxvk.conf`, `README.md`, `.github/`, every `getEnvVar()` call in `src/`, the history of these paths since June 2025, and the project wiki pages "Using Apitrace" and "Developer guidelines" (read 3 Dec 2026).

## 1. The model in one screen

```
 DXVK_CONFIG_FILE or ./dxvk.conf ──┐ parsed line by line, [exe] sections
 DXVK_CONFIG ("a = b; c = d") ─────┤ parsed after the file: same key, env wins
                                   ▼
                       Config::getUserConfig()        (one Config: user)
                                   │ merge(): inserts only missing keys
 g_profiles / g_deckProfiles ──────┤ Config::getAppConfig(exe path): first regex match
                                   ▼
             DxvkInstance::m_config ──► DxvkOptions (dxvk.*)  ──► DxvkDevice::config()
                                   ├──► DxgiOptions, D3D11Options, D3D9Options, D3D8Options
                                   └──► read directly: d3d11.maxFeatureLevel, DXVK_HUD/dxvk.hud
 environment variables (section 6) are read where they are used, not through Config
```

- **Precedence**: `DXVK_CONFIG` > the config file > the built-in profile > the default in the `getOption()` call. The user beats the profile because `Config::merge()` uses `insert`, which never overwrites.
- **When**: the config is read once, in the `DxvkInstance` constructor. DXGI and D3D9 keep one instance per DLL in a `Singleton` (`g_dxvkInstance`), so the values hold until every factory or D3D9 interface is released. Changing a file mid-game does nothing.
- **What is checked**: nothing. An unknown key, a misspelt key or a value of the wrong type is ignored without a message; the default applies. The log's "Effective configuration:" block lists every key that was set, read or not.
- **Logs**: one logger per DLL (`d3d11.log`, `dxgi.log`, `d3d9.log`, `d3d8.log`). Under Wine the lines go to Wine's debug output; a file is written only when `DXVK_LOG_PATH` is set. Level `info` by default.
- **Debug modes**: `DXVK_DEBUG=capture|markers|hang|validation`, plus the frame-capture window `DXVK_CAPTURE_FRAMES`. Each costs performance.
- **Tests**: DXVK has no test suite in its tree; CI only builds. The shader compiler has unit tests that CI does not run ([05, section 9](05-dxbc-spirv-compiler.md#9-tests-and-tools-and-reproducing-a-shader-bug-outside-a-game)).

## 2. Map

| File | What lives there | Start at |
|---|---|---|
| `src/util/config/config.h` | `Config`, `Tristate`, `applyTristate()` | `Config::getOption()` |
| `src/util/config/config.cpp` | the profile tables, the user-file parser, value parsers | `g_profiles`, `findProfile()`, `parseUserConfigLine()`, `Config::getUserConfig()` |
| `src/dxvk/dxvk_options.h`, `dxvk_options.cpp` | `dxvk.*` options | `DxvkOptions::DxvkOptions()` |
| `src/dxgi/dxgi_options.cpp`, `src/d3d11/d3d11_options.cpp`, `src/d3d9/d3d9_options.cpp`, `src/d3d8/d3d8_options.cpp` | front-end options | each constructor |
| `src/dxvk/dxvk_instance.cpp` | where the config is built and logged; `DXVK_DEBUG` | `DxvkInstance::DxvkInstance()`, `initVulkanInstance()` |
| `src/util/util_env.cpp` | `env::getEnvVar()`, `env::getExePath()`, `env::getExeName()` | |
| `src/util/log/log.cpp` | the logger | `Logger::emitMsg()`, `Logger::getFileName()`, `Logger::getMinLogLevel()` |
| `src/dxvk/dxvk_hang.cpp` | hang checkpoints and device-fault dumps | `DxvkCheckpointBuffer::printHangInfo()` |
| `src/dxvk/dxvk_device_filter.cpp` | device filter variables | `DxvkDeviceFilter::testAdapter()` |
| `dxvk.conf` | the documented sample file (every line commented out) | |
| `.github/ISSUE_TEMPLATE/bug_report.yml`, `AGENTS.md` | what a report must contain; the rules for AI agents | |

## 3. Where options come from, and who wins

**The user file.** `Config::getUserConfig()` opens `DXVK_CONFIG_FILE`, or `dxvk.conf` when the variable is empty. The default is a relative path, so it is resolved against the process's working directory, not the executable's directory [inferred: `std::ifstream` on a relative path]. A launcher that starts the game from another directory hides a `dxvk.conf` placed next to the executable. The log says "Found config file: <path>" when the file opened.

**The environment line.** `DXVK_CONFIG` is split on `;` and each piece goes through the same `parseUserConfigLine()`. It is parsed after the file into the same `Config`, and `Config::setOption()` uses `insert_or_assign`, so for one key the environment beats the file. The log says "Found config env: <value>". On Windows builds, which is what runs under Wine, `env::getEnvVar()` reads into a `MAX_PATH` buffer and returns an empty string when the value has 260 characters or more (`len >= MAX_PATH`). A long `DXVK_CONFIG` is dropped whole, without a message.

**Sections.** A line `[name]` makes the following lines apply only if `name` equals `env::getExeName()`: the file name with extension, compared case-sensitively, with no wildcard. Lines before the first section apply to every program. Each `DXVK_CONFIG` parse starts active, and a `[name]` piece inside it works the same way.

**Built-in profiles.** `Config::getAppConfig(env::getExePath())` searches `g_deckProfiles` first when `SteamDeck=1`, then `g_profiles`, then `g_hashedProfiles` (empty at the pin: "Nothing to see here"). `findProfile()` returns the **first** entry whose regular expression matches anywhere in the full path (`std::regex_search`, `std::regex::extended | std::regex::icase`). A profile is used whole or not at all; two matching entries never combine. The log prints "Found built-in config:" and each key.

**Merge.** `DxvkInstance::DxvkInstance()` does `m_config = Config::getUserConfig(); m_config.merge(Config::getAppConfig(...)); m_config.logOptions();`. `Config::merge()` inserts the profile's pairs that are not already present, so any user value, even one equal to the default, overrides the profile for that key only. The other keys of the profile stay.

**Readers.** `DxvkOptions` is built from the merged config in the same constructor and reaches the core as `DxvkDevice::config()`. `DxgiOptions`, `D3D11Options` and `D3D9Options` are built from `instance()->config()` when their objects are created; `D3D8Options` from the D3D9 bridge's config (`d3d8_interface.cpp`). `d3d11.maxFeatureLevel` is read directly in `D3D11Device::GetMaxFeatureLevel()`, and the HUD reads `DXVK_HUD` first and `dxvk.hud` only when the variable is empty (`HudItemSet::HudItemSet()`).

**Two keys for one setting.** `dxvk.maxFrameRate` is read with `dxgi.maxFrameRate` (or `d3d9.maxFrameRate`) as its fallback (`DxgiOptions::DxgiOptions()`, `D3D9Options::D3D9Options()`, since `3db36db2` [log]). A user's `dxvk.maxFrameRate` therefore also beats a profile's `d3d9.maxFrameRate`, which 40 profiles set.

## 4. Syntax and value types

`parseUserConfigLine()`:

- A key is a run of `0-9 A-Z a-z . _` after leading spaces, tabs or `\r` (`isValidKeyChar()`, `isWhitespace()`). Anything else ends it; if the next non-blank character is not `=`, the line is ignored. That is why `# key = value` lines are comments: `#` is not a key character.
- The value starts after `=` and blanks, and ends at the first blank outside double quotes. Quotes are removed. `dxvk.hud = fps, memory` sets `fps,`; write `dxvk.hud = "fps,memory"` or `fps,memory`. Text after the first blank, such as a trailing comment, is dropped.
- Keys are case-sensitive (`OptionMap` is a `std::unordered_map<std::string, std::string>`).

`Config::parseOptionValue()` by type. A value that fails to parse leaves the default in place, silently:

| Type | Accepted | Not accepted |
|---|---|---|
| `bool` | `true`, `false`, any case (`Config::toLower()`) | `1`, `0`, `yes`, `on` |
| `Tristate` | `true`, `false`, `auto`, any case | numbers |
| `int32_t` | optional `-`, then digits; no overflow check | `+5`, `0x10`, spaces; a lone `-` parses as 0 |
| `float` | optional `-`, digits, optional `.` and digits | `.5`, `5.`, `1e3`, `+1` |
| `std::string` | anything | |

Some options parse their string further: `d3d11.cachedDynamicResources` takes letters (`c v i r a`, unknown letters warn), the PCI identifiers take exactly four hex digits (`parsePciId()`, else -1, meaning "no override"), `d3d8.forceVsDecl` takes `register:type` pairs and warns on errors (`D3D8Options::parseVsDecl()`), `d3d9.floatEmulation` takes `strict`, `true`, `false` or anything else as auto.

## 5. Built-in application profiles

**Size and layout at the pin** [src: counted by script over `src/util/config/config.cpp`]: 261 entries holding 338 settings of 66 distinct keys. `g_profiles` has four commented blocks: "D3D12 GAMES (vkd3d-proton with dxvk dxgi)" 7 entries, "D3D11 GAMES" 90, "D3D9 GAMES" 124, "D3D8 GAMES" 39. `g_deckProfiles` has one (Fallout 4). Each entry is a raw-string regex (two are split over two adjacent raw strings) and a list of key/value strings, with a comment that names the game and usually the reason.

**How a path matches.** Under Wine, `GetModuleFileNameW` returns a Windows path, so patterns start with `\\` (one literal backslash) to anchor on a path separator and end with `\.exe$`. Native Linux builds see `/` separators, so these patterns do not match there [inferred: `env::getExePath()` uses `/proc/self/exe` on Linux]. Patterns may include directories (`\\Fallout( -)? New Vegas.*\\(FalloutNV)?(Launcher)?\.exe$`), alternatives and optional groups. A profile that hits the wrong program is a real risk with generic names such as `Launcher.exe`. All 261 patterns compile with libstdc++'s `std::regex` in extended mode [src: compiled stand-alone with the same flags, 3 Dec 2026].

**What the settings do, by kind** (most used keys, with entry counts):

| Kind | Keys | Typical reason, from the comments |
|---|---|---|
| Frame-rate caps for games whose logic breaks above a rate | `d3d9.maxFrameRate` 40, `dxgi.maxFrameRate` 8, `dxgi.syncInterval` 5 | physics, input or audio tied to frame rate |
| Memory placement for games that read back what they write | `d3d11.cachedDynamicResources` 23, `d3d9.cachedWriteOnlyBuffers` 22, `dxvk.zeroMappedMemory` 5 | reads from write-combined memory are slow; uninitialised mapped memory |
| GPU identity | `dxgi.hideNvidiaGpu` 13, `dxgi.customVendorId` 13, `d3d9.customVendorId` 9, `d3d9.hideNvidiaGpu` 6, `dxvk.hideIntegratedGraphics` 4 | vendor libraries, vendor code paths, multi-GPU confusion |
| Window and device-loss behaviour | `d3d9.deferSurfaceCreation` 19, `d3d9.deviceLossOnFocusLoss` 10, `d3d9.countLosableResources` 9 | games that mix APIs or mishandle `Reset` |
| Memory reporting for 32-bit games | `d3d9.memoryTrackTest` 17, `d3d9.maxAvailableMemory` 8, `d3d9.textureMemory` 5 | address space, texture streaming |
| Shader and precision | `d3d9.floatEmulation` 17, `d3d9.forceSamplerTypeSpecConstants` 3, `dxvk.zeroShaderScratchMemory` 1 | games that depend on D3D9 float rules or uninitialised memory |
| Synchronisation | `d3d11.relaxedBarriers` 3, `d3d11.forceComputeLdsBarriers` 3 | missing or excessive UAV synchronisation |

**Instructive entries.**

- **GTA V Legacy**: `\\GTA5\.exe$` sets `d3d11.cachedDynamicResources = vi` ("GTA V performance issues"), added in `977669c6` [log] (25 Mar 2023, "Fixes #3311") and present unchanged in v2.4.1, the base of the `2.4.1-gplasync` build that is GameNative's default for the owner's container (`kit/manifests/gtav-legacy.json`, a setting, not a measurement; whether the fork changed the profile table was not read [lead]). It puts dynamic vertex and index buffers in host-cached coherent memory (`D3D11Buffer` memory-flag selection in `src/d3d11/d3d11_buffer.cpp`) so the game's CPU reads of them are fast. Upstream Turnip exposes a device-local, host-visible, coherent and cached type when the kernel offers cached coherent memory [other: Mesa pin, `tu_device.cc`], so the profile has a type to land on there. GTA V Enhanced runs `GTA5_Enhanced.exe`, which this pattern does not match, and there is no other GTA V entry; GTA IV has its own (`\\(GTAIV|EFLC)\.exe$`).
- **A dead key**: Earth Defense Force 5 sets `dxgi.tearFree`, which nothing has read since `ab005912` [log] (May 2023) replaced it with `dxvk.tearFree`. FIFA 19–22 set `dxvk.useRawSsbo`, which is read but used nowhere (09's P7). Profiles are not checked against the option list.
- **A game bug worked around in the compiler**: Call of Duty Ghosts (`iw6sp64_ship.exe`) sets `dxvk.zeroShaderScratchMemory`, added for it in `eae53c4a` and `f12a4348` [log] (15 Oct 2026).
- **An over-broad pattern, then a broken one, then a fix**: `7b2c3c2d` [log] (1 Jun 2026, a new contributor, no subject prefix) changed the Fallout New Vegas entry to `(\\FalloutNV(Launcher)?|Launcher)\.exe$`, which inside the raw string is `\\FalloutNV(Launcher)?|Launcher)\.exe$`: an unbalanced parenthesis. libstdc++ throws `std::regex_error` for it [src: compiled stand-alone], while `findProfile()` catches only `std::bad_alloc` (for a locale crash). The next day `02d97846` [log] replaced it with a directory-anchored pattern. Neither was in a release (v3.0 is from 23 Jun). The recipe in [12](12-recipes-and-pitfalls.md) checks every pattern before a profile change is handed over.

## 6. Every environment variable DXVK reads

From the `env::getEnvVar()` calls in `src/` at the pin (there are no `getenv` calls outside `util_env.cpp`). On Windows builds each value is limited to 259 characters (section 3).

| Variable | Values | Effect | Read in |
|---|---|---|---|
| `DXVK_CONFIG_FILE` | path | config file instead of `./dxvk.conf` | `Config::getUserConfig()` |
| `DXVK_CONFIG` | `key = value; key = value` | config lines, beat the file | same |
| `DXVK_LOG_LEVEL` | `trace`, `debug`, `info`, `warn`, `error`, `none`, lower case only | minimum level; anything else gives `info` | `Logger::getMinLogLevel()` |
| `DXVK_LOG_PATH` | directory, or `none` | write `<exe>_<dll>.log` there; `none` writes no file | `Logger::getFileName()`; also where `DXVK_DEBUG=hang` writes `<exe>_device_fault.bin` |
| `DXVK_DEBUG` | `validation`, `markers`, `capture`, `hang`, exact | debug flags, section 9 | `DxvkInstance::initVulkanInstance()` |
| `ENABLE_VULKAN_RENDERDOC_CAPTURE` | `1` | implies `capture` when `DXVK_DEBUG` is empty | same |
| `MESA_VK_TRACE` | any non-empty | implies `capture` when `DXVK_DEBUG` is empty (`6c57d672` [log], "Should make RGP captures more readable") | same |
| `DXVK_CAPTURE_FRAMES` | `first` or `first:count` | inserts begin/end capture labels around those frames; needs the capture flag | `DxvkContext::parseFrameCaptureEnv()` |
| `DXVK_HUD` | item list (see [08](08-presentation-and-frame-pacing.md#12-the-hud)) | HUD; beats `dxvk.hud` | `HudItemSet::HudItemSet()` |
| `DXVK_FILTER_DEVICE_NAME` | substring | only devices whose name contains it; beats `dxvk.deviceFilter`; also lets CPU devices through | `DxvkDeviceFilter::DxvkDeviceFilter()` |
| `DXVK_FILTER_DEVICE_UUID` | substring of the 32-digit lower-case hex UUID | only matching devices | same |
| `DXVK_SHADER_DUMP_PATH` | directory | dump shaders; **turns the shader cache off** | `DxvkShader::getShaderDumpPath()`, `DxvkDevice` constructor |
| `DXVK_SHADER_CACHE` | `0` | no shader cache | `DxvkDevice` constructor |
| `DXVK_SHADER_CACHE_PATH` | directory | cache location, used as given | `DxvkShaderCache::getDefaultFilePaths()` |
| `LOCALAPPDATA`, `XDG_CACHE_HOME`, `HOME` | | cache location fallbacks in that order (`LOCALAPPDATA` on Windows builds only), each plus `dxvk`; `HOME` gets `.cache/dxvk` ([04](04-pipelines-and-shaders.md#4-the-shader-cache-dxvk_shader_cachecpp)) | same |
| `DXVK_HDR` | `1` | default of `dxgi.enableHDR` | `DxgiOptions::DxgiOptions()` |
| `DXVK_ENABLE_NVAPI` | `1` | NVIDIA GPUs reported as NVIDIA by DXGI; UE4 HDR rule relaxed | `isNvapiEnabled()` |
| `SteamDeck` | `1` | search `g_deckProfiles` first | `Config::getAppConfig()` |
| `ENABLE_GAMESCOPE_WSI` | `1` | presenter assumes gamescope's fence-signal bug | `Presenter` constructor (`m_hasGamescopeFenceSignalBug`) |
| `DXVK_NO_VR` | `1` | OpenVR extension provider off | `VrInstance::VrInstance()` |
| `DXVK_WSI_DRIVER` | `Win32`, `SDL3`, `SDL2`, `GLFW`, `XCB`, `Wayland` | window-system back end; required for native builds, `Win32` by default on Windows | `wsi::init()` |
| `DXVK_FORCE_WINDOWED` | `1` | D3D9 only: forces `Windowed` in the present parameters | `D3D9SwapChainEx` present-parameter normalisation |

Not read by DXVK, though documented next to these: `VK_INSTANCE_LAYERS` (the Vulkan loader reads it; the README recommends it for validation). Gone at the pin, so setting them does nothing: `DXVK_FRAME_RATE` (removed in `dae35be7` [log], Nov 2025; use `dxvk.maxFrameRate`), `DXVK_STATE_CACHE` and `DXVK_STATE_CACHE_PATH` (the state cache went in `57d5a1e4` [log], v2.7) [src: no match in `src/`].

## 7. The option reference

**Which options exist.** 111 keys are read through `getOption()` at the pin, plus the HUD's `scale` and `opacity` (113 names in all) [src: grep of every `getOption<` call]. `dxvk.conf` documents 104.

**In the code, not in `dxvk.conf`:** `d3d11.ignoreExplicitFlush` (`6fd968e9`), `d3d8.textureUAFGuard` (`f1fa1a53`), `d3d9.allowDirectBufferMapping`, `d3d9.allowDiscard` (`5bf84f39`), `d3d9.forceDrawTimeBufferUpload` (`817081a9`), `dxvk.enableDescriptorUpdateTemplates` (`a137f784`), `dxvk.zeroShaderScratchMemory` (`eae53c4a`) [log].

**In `dxvk.conf` but wrong at the pin** (the source wins):

| Sample file says | Code at the pin |
|---|---|
| `dxvk.enablePresentTiming = False` | default `true`: `e5ffd0fe` turned it off and documented that; `74b557a1` four days later turned it on again and did not touch `dxvk.conf` [log] |
| `maxFrameRate` "-n: Limit … if the game runs significantly faster for a short period" | the sign is ignored; see [08, section 8](08-presentation-and-frame-pacing.md#8-frame-rate-limits-at-the-pin) |
| `dxvk.enableDebugUtils` "enables user annotations like BeginEvent()/EndEvent()" | it sets only the capture flag; annotations need the markers flag, which only `DXVK_DEBUG=markers` sets (`542e0d2a` [log], v2.6, split them because "Some games nope out when we expose debug markers") |
| `d3d11.maxFeatureLevel = 12_1`, "Override the maximum feature level" | unset by default (detected level). When set to a known level, `D3D11Device::GetMaxFeatureLevel()` returns it **without comparing it to what the device supports**, so it can raise the level as well as lower it |
| `dxvk.useRawSsbo` "Toggles raw SSBO usage" | read, used nowhere since the legacy compiler was removed (`fcc91dc8` [log], Sep 2025) |
| `dxgi.enableHDR = True` | the default is `DXVK_HDR == "1"`; the sample line is an example, not the default |

**The core options (`dxvk.*`), all of them**, from `DxvkOptions::DxvkOptions()`. "Phone" marks the ones that matter on Turnip with an Adreno 830 [inferred from where each is read]:

| Option | Default | Effect | Phone |
|---|---|---|---|
| `dxvk.tilerMode` | Auto | `preferRenderPassOps` and `preferCachedMemory`; Auto is true for Turnip, Qualcomm's driver and other tilers by driver ID ([09, section 8](09-vulkan-requirements-and-drivers.md#8-tile-based-gpus-every-place-the-core-adapts)) | yes: if a wrapper reports another driver ID, Auto turns it off [lead: check "Driver" in the log] |
| `dxvk.enableGraphicsPipelineLibrary` | Auto | GPL use ([04](04-pipelines-and-shaders.md)) | yes |
| `dxvk.numCompilerThreads` | 0 (the core count; at most 8 workers in 32-bit builds, `dxvk_pipemanager.cpp`) | worker pool size | yes, see 04's P10 |
| `dxvk.trackPipelineLifetime` | Auto (32-bit only) | free pipeline libraries early | |
| `dxvk.enableDescriptorHeap`, `dxvk.enableDescriptorBuffer` | Auto | binding model ([09](09-vulkan-requirements-and-drivers.md)) | yes: upstream Turnip ends on Legacy |
| `dxvk.enableDescriptorUpdateTemplates` | **false** (the header's initialiser says `env::is32BitHostPlatform()`, but the constructor passes `false`) | templates on the legacy binding model; turned off by default in `c96835ba` [log], "Apparently there's some environments where we can't use this feature" | yes on Legacy: a candidate for A/B on 32-bit games |
| `dxvk.enableUnifiedImageLayouts` | true | unified-layout path ([03](03-memory-and-resources.md)) | |
| `dxvk.enableImplicitResolves` | true | resolve MSAA images sampled as single-sampled | |
| `dxvk.enableMemoryDefrag` | Auto | defragmentation | |
| `dxvk.maxMemoryBudget` | 0 (off), MiB | budget override; not enforced on UMA (03's P8) | limited |
| `dxvk.zeroMappedMemory` | false | zero freed mapped memory | |
| `dxvk.zeroShaderScratchMemory` | false | compile flag `ZeroScratchMemory` | |
| `dxvk.lowerSinCos` | Auto (Intel before Xe3) | sine/cosine approximation | |
| `dxvk.enablePresentTiming` | true | VK_EXT_present_timing use ([08](08-presentation-and-frame-pacing.md#9-present-timing-vk_ext_present_timing-and-frame-statistics)) | yes |
| `dxvk.maxFrameRate` | 0 | frame-rate limit; beats the front-end keys. Read in `DxgiOptions::DxgiOptions()` and `D3D9Options::D3D9Options()`, not in `DxvkOptions` | yes |
| `dxvk.tearFree` | Auto | MAILBOX (True) or FIFO_RELAXED (False) when VSync is off or on | |
| `dxvk.enableNvLowLatency2` | Auto (off on 32-bit) | Reflex extension | no |
| `dxvk.enableNvRawAccessChains`, `dxvk.enableNvCudaInterop` | true | NVIDIA extensions | no |
| `dxvk.useRawSsbo` | Auto | nothing | |
| `dxvk.hud` | "" | HUD when `DXVK_HUD` is empty | |
| `dxvk.enableDebugUtils` | false | capture flag (section 9) | |
| `dxvk.deviceFilter` | "" | like `DXVK_FILTER_DEVICE_NAME` | |
| `dxvk.hideIntegratedGraphics` | false | drop integrated GPUs when a discrete one exists | |
| `dxvk.allowFse` | false | exclusive full screen on Windows | no |

**Front-end options.** `dxgi.*` and `d3d11.*`: [06, section 14](06-d3d11-and-dxgi.md#14-front-end-options). `d3d9.*` and `d3d8.*`: [07, section 13](07-d3d9-and-d3d8.md#13-options). For the phone the ones to know are `d3d11.cachedDynamicResources` (GTA V, section 5), `d3d11.ignoreExplicitFlush` (drops `Flush()` without an event and outside 11-on-12, `6fd968e9`; on tilers `Flush()` is already dropped while a multisampled pass is unresolved), `dxgi.maxFrameLatency`, `dxgi.syncInterval`, `dxgi.maxDeviceMemory` (MiB; it only lowers `DedicatedVideoMemory` in the adapter description, `DxgiAdapter` in `dxgi_adapter.cpp`, and does not change the `QueryVideoMemoryInfo()` budget or any allocation) and `d3d9.floatEmulation` (Auto gives `Enabled`, not `Strict`, on Turnip, [05](05-dxbc-spirv-compiler.md)). Two D3D9 defaults that surprise: `d3d9.hideIntelGpu` is True, and `d3d9.useFP16` is False since `94c313b5` [log].

**Removed options are ignored silently.** Among those a reader of older notes may still set: `d3d11.floatControls` (`34a37f3c`), `d3d9.strictPow` (`0b600963`), `d3d11.useDxbcSpirv` and `d3d9.useDxbcSpirv` (`4ea92589`, `0d72ff05`), `d3d9.forceSwapchainMSAA` (`e668e335`), `dxvk.enableStateCache` (`1b2923ce`), `d3d11.zeroInitWorkgroupMemory` (`7570fd1a`; the sample file had called it `d3d11.zeroWorkgroupMemory`, a name the code never read), `dxvk.latencySleep` (`a248e216`), `dxvk.disableNvLowLatency2` (renamed in `a7e278a6`), `d3d9.cachedDynamicBuffers` (renamed in `ae26b84d`) [log]. A stale key still shows in "Effective configuration:".

## 8. Logs

**Where lines go** (`Logger::emitMsg()`). Each DLL has its own `Logger::s_instance` with a base name: `dxgi.log` (`src/dxgi/dxgi_main.cpp`), `d3d11.log`, `d3d9.log`, `d3d8.log`. The core is a static library linked into each DLL (`src/dxvk/meson.build`), so a core line goes to the log of the DLL whose code ran it. For a D3D11 game the instance, config and adapter lines are in the DXGI log (the factory creates the instance) and the device and feature-level lines in the D3D11 log [inferred from the linking].

- Under Wine (`__wine_dbg_output` found in `ntdll.dll`), every line goes to Wine's debug output, split into pieces of at most 1018 characters because longer ones hang Wine's buffer. No file is written unless `DXVK_LOG_PATH` is set.
- On Windows without Wine, the file `<exe base name>_<dll>.log` is written in the working directory.
- With `DXVK_LOG_PATH=<dir>`, the file is `<dir>/<exe base name>_<dll>.log`, in addition to Wine's output; `none` disables the file only.
- Native builds write to `stderr` and, since there is no Wine check there, also to `<exe>_<dll>.log` in the working directory unless `DXVK_LOG_PATH=none` (`Logger::getFileName()`).

Every line has a prefix `trace: `, `debug: `, `info:  `, `warn:  ` or `err:   `. `TRACE_ENABLED` is defined in `log_debug.h`, so `TRACE()` calls are compiled in and appear at `DXVK_LOG_LEVEL=trace`; the README lists only five levels.

**On the phone** [F7: `kit/wine/README.md`, `kit/wine/ENHANCED.md`]: GameNative turns DXVK's log off; the F7 Wine build's patch 0011 sends DXVK's and vkd3d-proton's warnings for the programs in `WINE_F7_GFXLOG` (default `GTA5.exe,GTA5_Enhanced.exe,f7d3d12probe.exe`) to `Download/F7/`, for example `GTA5_Enhanced_dxgi.log`. For an `info` log, follow [09, section 10](09-vulkan-requirements-and-drivers.md#10-the-owners-phone).

**What the start-up log tells you**, in order, at `info` (names as the code prints them):

| Line | Tells you | Printed by |
|---|---|---|
| `Game:`, `DXVK:`, `Build:` | executable name; DXVK version (`git describe`, a `+` means local changes); target and compiler | `DxvkInstance::DxvkInstance()` |
| `Found config file:`, `Found config env:`, `Found built-in config:`, `Effective configuration:` | which sources were used and the merged keys (section 3) | `Config::getUserConfig()`, `getAppConfig()`, `logOptions()` |
| `Debug Utils are enabled. May affect performance.` | a debug mode is on, perhaps implied by `MESA_VK_TRACE` or `ENABLE_VULKAN_RENDERDOC_CAPTURE` | `initVulkanInstance()` |
| `Enabled instance extensions:` | instance extensions | same |
| `Found device: <name> (<driver> <version>)`, `  Skipping: <reason>` | each adapter; the reason is a compatibility message, `Device filter`, `UUID filter` or `Software driver` | `DxvkDeviceFilter::testAdapter()` |
| `DXVK: No adapters found…` | nothing passed: driver too old or filter wrong | `DxvkInstance::initAdapters()` |
| `Creating device:`, then the device name, `  Driver   :`, `Queues:`, `Memory:` with heaps, types and `  Budget:` lines, `Enabled extensions:`, `Enabled features:` (one 0/1 per feature) | what the driver gave and DXVK enabled | `DxvkAdapter::createDevice()`, `DxvkDeviceInfo` logging in `dxvk_device_info.cpp` |
| `Binding model: Legacy`, `Descriptor buffer` or `Descriptor heap` | the descriptor path | `DxvkDevice::logBindingModel()` |
| `D3D11InternalCreateDevice: Maximum supported feature level: …` | the level the game can get | `d3d11_main.cpp` |

Heap and budget sizes of 1 GiB and more are printed as `size / 100 "." size % 100` with no zero padding, so 1.05 GiB prints as "1.5 GiB" [inferred from the code in `dxvk_device_info.cpp`]. Compute sizes from the MiB lines or from vulkaninfo, not from these decimals.

**Failure messages worth searching for** [src: the strings as printed]:

| Message | Meaning | Read next |
|---|---|---|
| `Failed to create Vulkan device:` | `vkCreateDevice` refused DXVK's feature set | [09](09-vulkan-requirements-and-drivers.md) |
| `D3D11InternalCreateDevice: Minimum required feature level … not supported` | the game asked for more than the device offers | [06](06-d3d11-and-dxgi.md), [09, section 9](09-vulkan-requirements-and-drivers.md#9-feature-levels) |
| `DxvkSubmissionQueue: Command submission failed:` | a queue submit returned an error, usually device loss | section 9, `hang` |
| `DxvkSubmissionQueue: Timeout occured, GPU likely hung.` | a fence wait timed out | same |
| `DxvkMemoryAllocator: Memory allocation failed` | out of memory for a heap | [03](03-memory-and-resources.md) |
| `DxvkGraphicsPipeline: Failed to compile pipeline` | the driver rejected a pipeline | [04](04-pipelines-and-shaders.md) |
| `Validation layers not found, set VK_INSTANCE_LAYERS=…` | `validation` asked for layers the loader does not list (winevulkan) | section 9 |
| `Failed to parse regular expression:` | a profile regex threw `std::bad_alloc` (the locale case) | section 5 |

## 9. Debug modes and tools

**`DXVK_DEBUG`**, decided in `DxvkInstance::initVulkanInstance()` in this order: `validation` sets `Validation`; `markers` sets `Capture` and `Markers`; `capture`, `dxvk.enableDebugUtils` or an implied capture set `Capture`; `hang` sets `Capture` and `Hang`. Because the tests are an `else if` chain, `DXVK_DEBUG=hang` together with `dxvk.enableDebugUtils = True` gives capture only, without hang tracking. When no flag is set, VK_EXT_debug_utils is not enabled at all.

| Mode | What it does | Cost and limits |
|---|---|---|
| `capture` | debug names for buffers, images, pipelines and memory; render-pass and command labels (for example the flush reason "Explicit Flush (with event)") | CPU overhead; for RenderDoc |
| `markers` | `capture` plus the game's own annotations: D3D11 `ID3DUserDefinedAnnotation` (`D3D11UserDefinedAnnotation`), D3D9 markers and texture names | some games change behaviour when annotations exist (`542e0d2a`) |
| `hang` | per-command checkpoints (`DxvkCheckpointBuffer`); on device loss prints "DXVK: Hang detected:", the last completed and started commands and a "Potential hang region"; with VK_KHR_device_fault the faults and a vendor binary `<exe>_device_fault.bin` | locates hangs with `VK_NV_device_diagnostic_checkpoints` or `VK_AMD_buffer_marker`, else "Cannot determine hang location." Upstream Turnip offers `AMD_buffer_marker` ("For Graphics Flight Recorder") and not device_fault [other: Mesa pin, `tu_device.cc`] |
| `validation` | enables `VK_LAYER_KHRONOS_validation` if the loader lists it | under Wine the layer must be visible to the Windows loader; it does not set the capture flag |

**`DXVK_CAPTURE_FRAMES`** (`840930c1` [log], Aug 2026). With the capture flag, `DxvkContext::endFrame()` inserts the labels `capture-marker,begin_capture` and `capture-marker,end_capture` around frames `first` to `first + count - 1`. In the Mesa pin only KosmicKrisp (`kk_cmd_buffer.c`) acts on these labels; Turnip does not [other: grep of the Mesa pin]. RenderDoc's own trigger works without it.

**RenderDoc, apitrace and other tools.**

- RenderDoc: set `ENABLE_VULKAN_RENDERDOC_CAPTURE=1` (the capture flag follows) or `DXVK_DEBUG=markers` to see the game's own markers. The wiki's developer page says annotations need RenderDoc and `DXVK_DEBUG=markers` [doc: github.com/doitsujin/dxvk/wiki/Developer-guidelines, read 3 Dec 2026].
- apitrace: the bug form asks for one. The wiki's method is to put apitrace's wrapper DLLs (`d3d9.dll`, `d3d11.dll`, `dxgi.dll`, `dxgitrace.dll`) next to the game's executable, on top of DXVK under Wine or on Windows, and replay the trace with DXVK later [doc: github.com/doitsujin/dxvk/wiki/Using-Apitrace, read 3 Dec 2026]. DXVK detects `dxgitrace.dll` and forces `d3d11.cachedDynamicResources` to all, because apitrace reads every mapped resource back (`IsAPITracingDXGI()` in `d3d11_options.cpp`). A trace is a recording of a game's data: it is game material and never goes into this repository.
- Shader dumps: `DXVK_SHADER_DUMP_PATH`, and the stand-alone compiler, [05, section 9](05-dxbc-spirv-compiler.md#9-tests-and-tools-and-reproducing-a-shader-bug-outside-a-game).
- The HUD: `DXVK_HUD=devinfo,fps,frametimes,submissions,drawcalls,pipelines,compiler,memory,cs,gpuload` covers most performance questions ([08](08-presentation-and-frame-pacing.md#12-the-hud)).
- `d3d11.reproducibleCommandStream` and `d3d9.reproducibleCommandStream`: the same D3D calls give the same Vulkan commands, for comparisons between builds (`dxvk.conf`).
- On a Mesa driver: `MESA_VK_TRACE` (Turnip registers the `rmv` memory trace mode, `tu_device.cc` [other]); it also turns on DXVK's capture flag.

## 10. Debugging method under DXVK's rules

DXVK's `AGENTS.md` sets the order: a reproducer first, a bisect if it is a regression, no speculation about fixes before the reproducer exists, and the report is filed by a human through the template ([00-ai-rules.md](../00-ai-rules.md#dxvk)). A session prepares the facts; the owner writes and files the report.

1. **Pin down the configuration.** Collect the `info` log of the failing run. Record from it: DXVK version, "Effective configuration:", the driver line, "Binding model:", the feature level. Remove every user option and retest: a profile or a stale key may be the cause.
2. **Make it small and repeatable.** The same save, the same spot, a cold or a warm shader cache stated (`DXVK_SHADER_CACHE=0` makes runs comparable). On the phone, the repository's rule applies: a cool start, one run at a time (`research/STATE.md`, "Start cool").
3. **Split the stack.** Swap one layer at a time: DXVK version, the driver (Turnip build against Qualcomm's driver), Wine build. Toggle single options that switch a path: `dxvk.enableGraphicsPipelineLibrary`, `dxvk.tilerMode`, `dxvk.enablePresentTiming`, `dxvk.enableUnifiedImageLayouts`, `dxvk.enableImplicitResolves`, `d3d11.ignoreExplicitFlush`.
4. **Bisect.**
   - Between releases: release packages from github.com/doitsujin/dxvk/releases, v2.4.1 to v3.2 dated in [11](11-bleeding-edge-2026.md#3-the-releases-one-table-each).
   - Between commits: CI builds a package for every push and pull request (`.github/workflows/artifacts.yml`, job `artifacts-mingw-w64`, `package-release.sh … --build-arm64x`), named `dxvk-<ref>-<sha>`. How long GitHub keeps them is a repository setting [lead].
   - From source: `git bisect start <bad> <good>`, then at every step `git submodule update --init --recursive` (dxbc-spirv and the other submodules move with the tree) and a fresh build; test with `DXVK_SHADER_CACHE=0`, because two dirty builds can share a version string ([04](04-pipelines-and-shaders.md#pitfalls), P5).
   - A shader-translation regression may lie in dxbc-spirv: bisect its own history with the DXVK commit fixed ([05](05-dxbc-spirv-compiler.md#9-tests-and-tools-and-reproducing-a-shader-bug-outside-a-game)).
5. **Hand the owner a package** to attach with `.github/ISSUE_TEMPLATE/bug_report.yml`: GPU, driver, Wine and DXVK versions; the log; the first bad commit if bisected; the smallest reproducer that is the owner's to share (an apitrace or a dumped shader of a commercial game is the owner's decision to upload, and stays out of this repository). The form's required tick box says the description is not a pasted language-model answer, so the session must not draft it ([00-ai-rules.md](../00-ai-rules.md#dxvk)).

## 11. Testing: what exists, and how changes are checked

- **In DXVK's tree: nothing that runs.** The last tests were removed on 31 Aug 2022 (`a11fb568`, `632e26f6`, `2b6a903a` [log]). CI has two workflows: `artifacts.yml` (MinGW and llvm-mingw packages, plus a native build) and `test-build-windows.yml` (MSVC x86 and x64). Both only build ([01](01-tree-build-contributing.md#pitfalls), P4).
- **In dxbc-spirv:** unit tests and a SPIR-V comparison program behind `enable_tests` (default false); the reference files are not in the repository and the program always exits 0 ([05, section 9](05-dxbc-spirv-compiler.md#9-tests-and-tools-and-reproducing-a-shader-bug-outside-a-game)).
- **In practice** the evidence is games, traces and validation. The release notes cite issue and pull-request numbers per game; v2.5's notes mention "Fixed a large number of wine test failures" [doc: github.com/doitsujin/dxvk/releases, v2.5, 11 Nov 2024], so Wine's Direct3D conformance tests are one tool used upstream. A patch the owner hands over needs its own evidence: the game or trace that broke, before and after, at the same settings, and a validation-layer run where it can be had.
- **Nothing checks the profile table or the option names.** A pattern that does not compile, a dead key or a typo in a key passes CI (section 5).

## Invariants

- **I1.** The user config beats the profile key by key: `Config::merge()` inserts only missing keys. Symptom when forgotten: "the profile does not apply" when the user file sets the same key.
- **I2.** Exactly one profile applies: the first match in `g_profiles` order (`findProfile()`). A new entry placed after a broader pattern never applies.
- **I3.** The config is read once per `DxvkInstance`, and DXGI and D3D9 share one instance per DLL until all users release it (`g_dxvkInstance`). A changed file needs a restart.
- **I4.** `getOption()` never fails: unparsable values give the default (`Config::parseOptionValue()` returns false and `result` stays the fallback).
- **I5.** Environment values on Windows builds are at most 259 characters (`env::getEnvVar()`); longer ones read as empty.
- **I6.** A profile regex is compiled on every start for every entry before the match, with `std::regex::extended | std::regex::icase`; only `std::bad_alloc` is caught (`findProfile()`).
- **I7.** Turning on shader dumping turns off the shader cache (`DxvkDevice` constructor).

## Pitfalls

- **P1.** `dxvk.enableDebugUtils = 1`: not a bool, ignored. Only `true` or `false`.
- **P2.** `dxvk.hud = fps, frametimes`: the value stops at the blank. Quote it or leave out the blank.
- **P3.** A `[GTA5.exe]` section with the wrong case, or `[gta5]` without the extension: it never matches (`env::getExeName()` comparison).
- **P4.** Trusting "Effective configuration:" as proof that an option works: it lists keys, read or not, including removed and misspelt ones.
- **P5.** `DXVK_LOG_LEVEL=Info` or `WARN`: upper case is not recognised and gives `info`.
- **P6.** `DXVK_DEBUG=hang` with `dxvk.enableDebugUtils = True` in a file: hang tracking is silently off (section 9).
- **P7.** Setting `d3d11.maxFeatureLevel` to "lower" the level and getting a higher one on a weak device: it overrides, it does not cap (section 7). The override applies only in `D3D11InternalCreateDevice()` (`d3d11_main.cpp`); `D3D11Device` itself keeps the device's real maximum (`D3D11DeviceFeatures::GetMaxFeatureLevel()`) for `CreateDeviceContextState()`.
- **P8.** Expecting `dxvk.enablePresentTiming = False` to be the default because `dxvk.conf` says so (section 7).
- **P9.** Copying a regex from another entry without the leading `\\`: `GTA5\.exe$` also matches `xGTA5.exe` [src: compiled stand-alone].
- **P10.** A profile regex that does not compile under the toolchain's `std::regex` breaks start-up for every program that no earlier entry matches, every game without a profile included: the `std::regex_error` leaves `findProfile()` and, for DXGI, `createDxgiFactory()`, which catches only `DxvkError` (section 5, `7b2c3c2d`). CI packages use MinGW GCC for x86 (`build-win64.txt`) and llvm-mingw's `arm64ec-w64-mingw32` compilers for ARM64X (`build-arm64x.txt`, `artifacts.yml`), whose `std::regex` implementations differ [inferred]; check new patterns with both where possible.
- **P11.** A `dxvk.conf` next to the game but a launcher that starts the game elsewhere: the file is not found (section 3). Use `DXVK_CONFIG_FILE` with a full path.

## How to change it

**Add an option** (exemplars: `6fd968e9` for the minimal set, `13f2afc3` for the full set including documentation [log]):

1. The field with a `///` comment in the options struct (`d3d11_options.h`, `d3d9_options.h`, `dxvk_options.h`, …).
2. The read in the constructor (`config.getOption<T>("prefix.name", default)`), in the existing column layout.
3. The use site, preferably one place. A core option that changes shader code goes into `DxvkShaderOptions` (`eae53c4a` adds `DxvkShaderSpirvFlag::ZeroScratchMemory` in `DxvkDevice`), so the shader cache keys on it ([04](04-pipelines-and-shaders.md#4-the-shader-cache-dxvk_shader_cachecpp)).
4. A commented block in `dxvk.conf` with "Supported values" and the default. Seven options at the pin skipped this step (section 7); reviewers ask for it when the option is meant for users.
5. If a game needs it, a separate `[util]` commit with the profile entry.

**Add a profile entry** (exemplar `f12a4348`, four lines [log]): put it in the block of the game's API, with a comment naming the game and the reason, the pattern anchored with `\\` and `\.exe$`, one key per line in the aligned column. Check the pattern compiles and matches only the intended path ([12](12-recipes-and-pitfalls.md)). Commit subject `[util] <what> for <game>`.

## How to check

```bash
# What a run actually used (Wine, file next to the log):
DXVK_LOG_LEVEL=info DXVK_LOG_PATH=/tmp/dxvklog wine game.exe
grep -E 'Found (config|built-in)|Effective configuration|^info:  +[a-z0-9]+\.[A-Za-z]' /tmp/dxvklog/game_dxgi.log
# All options the code reads, against the sample file (run in the DXVK tree):
grep -rhoE 'getOption<[^>]+>\s*\(\s*"[a-zA-Z0-9_.]+"' src | sed -E 's/.*"([^"]+)"/\1/' | sort -u > /tmp/code.txt
grep -oE '^# ?[a-z0-9]+\.[a-zA-Z0-9_]+ *=' dxvk.conf | sed -E 's/^# ?//; s/ *=//' | sort -u > /tmp/conf.txt
comm -3 /tmp/code.txt /tmp/conf.txt
```

A pass: the log names the expected config source, the key appears under "Effective configuration:", and the behaviour changes. For the phone, [09, section 10](09-vulkan-requirements-and-drivers.md#10-the-owners-phone).

## In flux at the pin

- Options added or changed in the autumn of 2026: `dxvk.enablePresentTiming` off and on again (`e5ffd0fe`, `74b557a1`, Oct), `d3d11.ignoreExplicitFlush` (`6fd968e9`, Oct), `dxvk.zeroShaderScratchMemory` (`eae53c4a`, Oct), `d3d9.adapterGroups` (`13f2afc3`, Nov), `dxvk.enableNvLowLatency2` (`a7e278a6`, Nov); `dxvk.conf` lagged in three of them.
- Hang debugging is from July 2026 (`26daa5d4`, `c8117237`, `2994d58a`, `4500dd89`; device-fault address fix `88aeeb31`, Sep) and frame capture from August (`840930c1`).
- `AGENTS.md` arrived on 1 Dec 2026 (`626ca91f`); five commits from Oct and Nov 2026 carry AI co-author trailers that it now forbids (`13f2afc3`, `be844abf`, `c3b26a04`, `076a24f4`, `cbd2206d`) [log]. Do not copy their trailers.

## Terms

- **Profile**: an entry in `g_profiles` or `g_deckProfiles`: a path regex and its options.
- **User config**: the merged result of the config file and `DXVK_CONFIG`.
- **Tristate**: an option with `Auto`, `True`, `False`; Auto lets the code decide, then `applyTristate()` applies the user's choice.
- **Capture flag**: `DxvkDebugFlag::Capture`, which turns on debug names and labels.
- **Dead key**: a profile or user key that no `getOption()` call reads.

## Not covered

- The HUD items in detail (in [08](08-presentation-and-frame-pacing.md#12-the-hud)) and the D3D9 HUD items.
- The OpenVR and OpenXR providers beyond `DXVK_NO_VR`.
- The meaning of every front-end option: summarised here, explained in 06 and 07.
- How GameNative passes container variables and whether it overrides `DXVK_LOG_LEVEL` [lead, as in 09].
- The full wiki: only "Using Apitrace" and "Developer guidelines" were read.
- MSVC's and libc++'s `std::regex` behaviour on the profile patterns: only libstdc++ was tested.

<!-- anchors-ignore: kk_cmd_buffer.c tu_device.cc | Mesa files, named for the Mesa pin -->
<!-- anchors-ignore: DXVK_FRAME_RATE DXVK_STATE_CACHE DXVK_STATE_CACHE_PATH cachedDynamicBuffers disableNvLowLatency2 enableStateCache floatControls forceSwapchainMSAA strictPow useDxbcSpirv d3d11.useDxbcSpirv d3d9.useDxbcSpirv zeroWorkgroupMemory zeroInitWorkgroupMemory d3d11.zeroInitWorkgroupMemory | removed before the pin; named as removed -->
<!-- anchors-ignore: GTA5_Enhanced GTA5_Enhanced_dxgi WINE_F7_GFXLOG Download/F7/ xGTA5 | names from this repository's kit and from a test path, not DXVK -->
