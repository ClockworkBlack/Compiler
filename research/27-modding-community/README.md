# 27. What GTA VI's modding community can give the phone's stack

18 Dec 2026, about 22:30 UTC. A desk read, by the `mods` session (`coord/mods.json`). **Nothing here was run on the phone.** The runners themselves (VIctory and its forks, LARP, Vodka, Vodka Legacy) and the legal risk of the files are already in [kit/xbox-series/README.md](../../kit/xbox-series/README.md) and chain-inbox MRL9 and MRD89. This page adds only what the modding side has: script extenders, trainers, mod menus, launchers and Nexus Mods. The facts are staged as MC lines in [chain-inbox/2026-12-18-mod-community](../../chain-inbox/2026-12-18-mod-community/README.md).

## 1. Result first

- **The useful part is the script layer, not the mods.** VISE, an open-source (MIT) script extender, can call the game's own functions from small Luau scripts: set the clock, override the time-cycle (the lighting presets), freeze the world for a photo. With that, every A/B can start at the same place, hour and weather. Today two runs of one setting can differ by more than the setting does (chain-inbox MRD88, MRD90) [inferred].
- **It also gives names.** The community lists 6,829 of the game's native functions for build 1.0.2.1, the build in circulation, with their addresses checked by disassembly. A CPU profile (board item `pace.simpleperf`) or a crash address could then read as a function's name rather than a bare offset [inferred].
- **Nothing in the mod world helps the shaders directly.** The runners translate the game's shaders themselves. Vodka compiles replacement HLSL with DXC, and our way to swap a translated program, `VKD3D_SHADER_OVERRIDE`, is already on the board (`pace.shader-stack-fit`). Mod menus inject DLSS or FSR frame generation for NVIDIA and AMD cards. That can't run on an Adreno, and at 2–4 fps frame generation only adds waiting (board rule `pace.frame-cap`).
- **Nexus Mods hosts no GTA VI mods** and tells players to avoid the ports built on leaked files. It opened a GTA VI hub on 16 Dec for the official PC release [report].
- **Two risks grew.** VIctory's GitHub page now answers "451 Unavailable For Legal Reasons" (read 18 Dec). And every script extender or mod menu is a native DLL that runs with the game's rights inside GameNative, which can reach the phone's Download folder and the app's saved sign-ins (kit/xbox-series README).

## 2. What exists (read 18 Dec)

| Tool | What it is | How it gets in | Labels |
|---|---|---|---|
| **VISE** (`letilav0/VISE`, MIT) | Script extender: hot-reloading Luau 0.748 scripts, `.asi` plugins, a trainer menu, a DX12 ImGui overlay, a plugin profiler, a live native-call tracer that writes `.jsonl` | A proxy `xinput1_4.dll` beside the runner (under Proton: `WINEDLLOVERRIDES=xinput1_4=n,b`); on Linux runners `LD_PRELOAD` of `libvise_core.so`. It checks the image: `matched target image: build='1.0.2.1'` | [doc], README |
| **ViceHook** | Script hook and `.asi` loader with a trainer: 6,829 natives, a catalogue of about 15,000 vehicles, objects and characters | `.asi` loader | [report] |
| **gta6master-vodka** (MIT, fork of oakboat/gta6master) | Trainer with Lua 5.4 scripts that call natives and read memory; for Vodka and VIctory | DLL injection into `vodka.exe` (MinHook); updates itself | [doc], README |
| **M0 Mod Menu** | Trainer plus DLSS 5, FSR 4.1.2 and frame generation for "all PC ports" | A proxy `dxgi.dll`, or injection; five EXE variants, unsigned, flagged by antivirus heuristics | [doc], README; red flags |
| **ViceLauncher** (Apache-2.0) | Installs, builds and runs about 32 port builds against the player's own copy; shader warm-up; per-run reports; installs `.dll`, `.asi` or `.luau` mods | Launcher; Windows, and Linux through Proton | [doc], README |
| **Vodka** (`skuza-oss/vodka`, GPL-3.0-or-later) | Needs D3D12 enhanced barriers, Shader Model 6.6, Resource Binding Tier 3 and 32-lane waves; RTX or RX 6000 and 8 GB. Replacement HLSL through DXC (up to four workers), cache in `LARP_CACHE_DIR\shaders`, Full / Balanced / Fast preparing; `hitch: frame interval` lines at 65 ms or more (`LARP_HITCH_MS`), an F9 HUD; `.dll` and `.asi` mods in `mods/` | | [doc], README |

## 3. What we can use, in order

1. **A repeatable test scene** (board `pace.repeatable-scene`). A VISE script that, once the world loads, sets the clock and weather, holds the time-cycle and freezes the world, then logs one line. Each A/B then measures the same frame. Unknowns: does VISE's proxy load under GameNative's Wine and FEX? Does the phone's executable pass VISE's build check? Does a frozen world still exercise the streaming that a real run does? Expect: if it loads, two runs of one setting at the frozen scene differ by much less than today's minute-to-minute swing (2.7 to 4.1 fps on the one cool start, MRD88). Wrong if VISE refuses the image, or its overlay or tracer costs more than a few ms a frame (then run it with both off).
2. **A switch for the speckle hunt.** Time-cycle overrides change the lighting while the game runs, with no rebuild and no new pipelines. That fits open item MRO22: change the lighting once and watch whether the dots leave and come back. This is for the driver session to judge against its own switches.
3. **Names for CPU addresses** (board `pace.native-names`). VISE's catalogue gives each native's handler address in 1.0.2.1. Joined to a simpleperf profile or a crash's code address (F7 Wine 7035+), it would name a script native where one is involved. Most of the game's time is not in natives, so expect few hits; cheap to try once a profile exists.
4. **Vodka's hitch lines**, if Vodka Legacy kept them: the fps session's frame-time work may already cover this (`pace.frame-times`).

## 4. What we will not use

- **Leaked or "revealed" source code**: the 2022 Rockstar hack material, dev builds, or any decompiled source passed around privately. It is stolen code; no session reads, fetches or stores it. Public, licensed write-ups of what a function does (VISE's notes, the runners' GPL source) are fine.
- "Free download", "1-click" or "online bypass" builds and installers (kit/xbox-series README: malware found in such kits).
- Mod menus with red flags (M0: unsigned, five EXEs, antivirus heuristics). DLSS and frame-generation injectors in general: they don't fit this GPU or today's frame rate.

## 5. Open for the owner

- **The public repository** (board `other.public-exposure`). Compiler is public and now holds runner patches for this title, its function addresses (for example WLD5, WLD13) and its program names (the speckle table). VIctory's repository went 451 this month. Moving the GTA VI work into the private Codebreakers repository, or out of Compiler's history, is the owner's call. This page only flags it.
