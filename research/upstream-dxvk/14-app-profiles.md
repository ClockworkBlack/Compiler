# DXVK 14: built-in app profiles (what DXVK changes per game, and why)

> Compiled on 2 December 2026 from `src/util/config/config.cpp` at DXVK `master` `736e80b`, parsed with [tools/parse_app_profiles.py](tools/parse_app_profiles.py) into [data/app-profiles.tsv](data/app-profiles.tsv); the full list is [14a-app-profile-list.md](14a-app-profile-list.md). **[doc]** unless labelled.

## The short version

- **258 profiles**: 7 for D3D12 games (they use DXVK's DXGI under vkd3d-proton), 90 D3D11, 121 D3D9, 39 D3D8, and 1 Steam Deck-only **[doc]**.
- **What they mostly do:** cap frame rates of games whose physics or timing break above 60 FPS (47 profiles, 41 of them `-60`), spoof the GPU vendor (48; NVIDIA's `10de` in 19 of 21 explicit vendor IDs), fix memory reporting (24), put "write-only" data in CPU-readable memory for games that read it back (47), and adjust presentation and focus behaviour (58) **[doc]**.
- **Profiles never override the user:** anything in `dxvk.conf` or `DXVK_CONFIG` wins; the log prints `Found built-in config:` with the profile's options **[doc]**.
- **One profile is dead:** Earth Defense Force 5 still sets `dxgi.tearFree = False`, an option removed in 2.3 (May 2023, commit `ab00591`), so only its `dxgi.syncInterval = 1` has an effect **[doc]** + **[inferred]**.

## 1. How a profile is chosen

- Each entry is a POSIX extended regular expression (`std::regex::extended | icase`) searched in the **full executable path**, e.g. `\\Fallout4\.exe$`. The first matching entry wins; there is no merging of several profiles **[doc]**.
- With `SteamDeck=1` the Deck list (currently only Fallout 4: `dxgi.syncInterval = 1`, `dxgi.maxFrameRate = -60`, because the game defaults to 45 FPS on the OLED model) is searched first, and a Deck match replaces the general profile **[doc]**.
- A third list, `g_hashedProfiles`, would match the **SHA-1 of the executable name** for "top-secret app profiles"; it is empty ("Nothing to see here") **[doc]**.
- Regex parsing can throw `bad_alloc` under some locales (the 2.6 fix for Japanese-locale crashes); DXVK catches it and logs `Failed to parse regular expression` **[doc]**.

## 2. Categories

Counts are profiles containing at least one option of the category (a profile can be in several) **[doc]**:

| Category | Profiles | Options involved | Examples |
|---|---|---|---|
| Frame-rate caps | 47 | `dxgi.maxFrameRate`, `d3d9.maxFrameRate` (values: `-60` ×41, `-1` ×2, `-120`, `-300`, `-360`, `59`, `240`) | Guilty Gear, Sonic Adventure 2, PsiOps, Manhunt, The Witcher 1 (300, for Geralt's hair in the inventory), Prince of Persia 2008 (240) |
| Presentation, window, device loss | 58 | `deferSurfaceCreation`, `syncInterval`, `presentInterval`, `maxFrameLatency`, `deviceLossOnFocusLoss`, `countLosableResources`, `forceAspectRatio`, `modeCountCompatibility`, `extraFrontbuffer`, `enableDummyCompositionSwapchain` | Persona 3 Reload (VSync), Atelier games (deferred surface), AC Shadows and Anno 117 (dummy composition swap chains), AquaNox 2 (mode count) |
| Vendor / device ID spoofing | 48 | `custom*Id`, `hide*Gpu` | Diablo IV (complains about a missing GPU unless the IDs match the real one) and Ratchet & Clank: Rift Apart (no ray tracing if it sees AMD) turn NVIDIA hiding off; Batman: Arkham Knight hides Intel; Assassin's Creed Syndicate, Elite Dangerous and others report NVIDIA |
| CPU-readable memory | 47 | `d3d11.cachedDynamicResources`, `d3d9.cachedWriteOnlyBuffers`, `dxvk.zeroMappedMemory` | Final Fantasy XIV, Anno 1800, NieR Replicant, Frostpunk, Crysis 3 |
| Reported memory | 24 | `dxgi.maxDeviceMemory`, `d3d9.maxAvailableMemory`, `d3d9.memoryTrackTest`, `d3d9.textureMemory` | Metal Gear Solid V, GTA IV, Saints Row 2, Dark Messiah |
| Shader/precision | 26 | `d3d9.floatEmulation`, `forceSamplerTypeSpecConstants`, `zeroShaderScratchMemory`, `useRawSsbo`, `disableMsaa`, `shaderModel`, `enableImplicitResolves` | Halo CE (sampler types), Borderlands 2, FIFA 19+, Call of Duty: Ghosts |
| D3D9 resource behaviour | 23 | `allowDirectBufferMapping`, `forceDrawTimeBufferUpload`, `ignoreDefaultBufferLockRange`, `allowDiscard`, `lenientClear`, format switches, `samplerAnisotropy` | CS:GO and Insurgency (draw-time uploads), Scarface (no discard), Gothic 3 |
| Barrier relaxation or extra barriers | 10 | `d3d11.relaxedBarriers`, `relaxedGraphicsBarriers`, `forceComputeLdsBarriers`, `forceComputeUavBarriers` | God of War, Final Fantasy XV (VXAO), Resident Evil 2/3, Devil May Cry 5, F1 games, Far Cry 5 |
| D3D8-specific | 9 | `d3d8.*` | Splinter Cell, Rayman 3, Treasure Planet, Top Spin (2005) |
| GPU selection | 4 | `dxvk.hideIntegratedGraphics` | Diablo IV, World of Warcraft, Bright Memory, Warcraft III: Reforged |
| D3D11 device | 3 | `maxFeatureLevel`, `exposeDriverCommandLists`, `enableContextLock` | EVE Online launcher (`12_1`), Granblue Fantasy Relink, Earth Defense Force 6 |

## 3. Patterns worth recognising

- **"Game logic tied to frame rate"** is the single most common reason. The negative value (`-60`) limits only when the game would otherwise run clearly faster, so a 30-FPS-capped phone setup is unaffected **[doc]** + **[inferred]**.
- **Vendor-ID games** fall into two groups: games that take a broken or slow path on AMD/Intel/"unknown" vendors (reported as NVIDIA), and games that need the real NVIDIA GPU for NVAPI features (DLSS, Reflex), where the profile turns hiding off **[doc]**.
- **Read-back of write-only memory** is a performance bug in the game: on PC it reads uncached or PCIe memory; DXVK moves such resources into cached system memory **[doc]**. On tiler mode every mapped allocation is already cached, so these profiles matter less on phones **[inferred]** (chapter 05).
- **Barrier relaxations** are only safe for specific games; `dxvk.conf` asks users not to report bugs with them enabled **[doc]**.

## 4. Changing or adding a profile for yourself

- Put the options in `dxvk.conf` under `[game.exe]`, or set `DXVK_CONFIG` for that game's launch. User settings always beat the built-in profile **[doc]**.
- To **cancel** a built-in setting, set the option back to its default explicitly (for example `d3d9.maxFrameRate = 0`, or `-1` to disable even the automatic limiter) **[doc]** + **[inferred]**.
- Upstream accepts new profiles through its pull-request template; DXVK's `AGENTS.md` says communication with upstream "is for humans only", so this repository does not file anything there on its own (chapter 17) **[doc]**.

## 5. Observations

| # | Observation | Label |
|---|---|---|
| O-1 | Earth Defense Force 5's profile uses `dxgi.tearFree`, which no code has read since commit `ab00591` (31 May 2023, released in 2.3); the intended FIFO-relaxed mode is not applied | **[doc]** + **[inferred]** |
| O-2 | The README's HUD list still includes `samplers`, which no longer exists (chapter 13) | **[doc]** |
| O-3 | `dxvk.conf` shows `dxvk.enablePresentTiming = False`, while the code default is `true` (chapter 09) | **[doc]** |

None of these has been reported upstream from this repository; reporting is the owner's decision.
