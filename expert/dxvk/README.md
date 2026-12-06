# DXVK: index

> **Project:** DXVK · **Pin:** `736e80bedeb4` (v3.2 + 16) · **AI rules:** [short form](../00-ai-rules.md#dxvk)
> **DXVK's rule:** AI-assisted code is not forbidden, but the person submitting it must be able to explain every line. Commits carry no AI trailer; the author discloses AI help in the description. Communication with upstream is for humans only: an AI does not open pull requests or issues, and does not write their descriptions (it points the owner to the template). Before any patch, an AI assembles a reproducer and bisects a regression.

DXVK turns Direct3D 8, 9, 10 and 11 into Vulkan. On the owner's phone it runs inside GameNative's Wine (ARM64EC), usually as an x86-64 build that FEX translates, on top of either Turnip or Qualcomm's driver. GameNative's default package is an old fork, "2.4.1-gplasync"; [11](11-bleeding-edge-2026.md) says what differs between 2.4.1 and the pin.

The path of one D3D call: the front end ([06](06-d3d11-and-dxgi.md) for D3D10/11 and DXGI, [07](07-d3d9-and-d3d8.md) for D3D8/9) records it for the CS thread, which drives the context and submission ([02](02-device-context-and-cs-thread.md)) using resources from the allocator ([03](03-memory-and-resources.md)). Shaders go through dxbc-spirv ([05](05-dxbc-spirv-compiler.md)) into pipelines ([04](04-pipelines-and-shaders.md)). Frames leave through the presenter ([08](08-presentation-and-frame-pacing.md)).

## The files

| File | Read it when |
|---|---|
| [01 Tree, build, contributing](01-tree-build-contributing.md) | finding where something lives; building for Windows x86, x86-64 or ARM64X, or natively; shared utility code |
| [02 Device, context, CS thread](02-device-context-and-cs-thread.md) | which thread runs what; stalls in `synchronize`; render passes split more than expected; hang reports |
| [03 Memory and resources](03-memory-and-resources.md) | out-of-memory; growing allocations; slow or stale buffer discards; resource lifetime; formats; descriptors |
| [04 Pipelines and shaders](04-pipelines-and-shaders.md) | first-draw stutter; "Compiling shaders..."; what the shader cache holds; pipeline libraries |
| [05 dxbc-spirv compiler](05-dxbc-spirv-compiler.md) | a wrong effect that may be shader translation; compile options; fixing a translation bug |
| [06 D3D11 and DXGI](06-d3d11-and-dxgi.md) | stalls on `Map`, uploads or queries; the wrong GPU, vendor or memory size; deferred contexts |
| [07 D3D9 and D3D8](07-d3d9-and-d3d8.md) | fixed function, fog, alpha test; stalls in `Lock`; address-space exhaustion; `Reset`; vendor hacks |
| [08 Presentation and frame pacing](08-presentation-and-frame-pacing.md) | uneven frame times; a frame cap that does not hold; VSync; swap-chain recreation |
| [09 Vulkan requirements and drivers](09-vulkan-requirements-and-drivers.md) | "Device does not support …"; predicting what DXVK enables from a driver's features; Turnip versus Qualcomm's driver |
| [10 Configuration, debugging, testing](10-config-debugging-testing.md) | a `dxvk.conf` or `DXVK_CONFIG` value that does nothing; built-in profiles; logs; captures and dumps |
| [11 DXVK in 2026](11-bleeding-edge-2026.md) | what changed from 3.0 to the pin; reading this folder for an older DXVK such as 2.4.1 |
| [12 Recipes and pitfalls](12-recipes-and-pitfalls.md) | making a change the way DXVK's developers do; classes of real bugs; checklists |

## By symptom on the phone

| Symptom | Start with |
|---|---|
| "Device does not support" or no adapter | [09](09-vulkan-requirements-and-drivers.md): the pin needs Vulkan 1.3 plus `maintenance5` and `maintenance6`, which Mesa's android-strict hides on an SDK-34 Turnip build ([mesa/15](../mesa/15-turnip-on-android.md)) |
| Stutter the first time something is drawn | [04](04-pipelines-and-shaders.md) |
| Uneven frame times or a cap that does not hold | [08](08-presentation-and-frame-pacing.md) |
| A setting in `dxvk.conf` is ignored | [10](10-config-debugging-testing.md): removed options are dropped silently; the user config beats the built-in profile |
| A D3D9 game takes an AMD path | [07](07-d3d9-and-d3d8.md): from DXVK 2.7, any GPU not from NVIDIA, AMD or Intel is reported as an AMD Radeon RX 6700 XT. GameNative's default, 2.4.1-gplasync, still passes Qualcomm's own vendor ID |
| Out of memory | [03](03-memory-and-resources.md) |

## Facts that hold across the folder

- DXVK at the pin requires `VK_API_VERSION_1_3`, with `maintenance5` and `maintenance6` ([09](09-vulkan-requirements-and-drivers.md)).
- The state cache was removed in 2.7 (`57d5a1e4`); the shader cache stores translated IR, not pipelines ([04](04-pipelines-and-shaders.md)).
- The old D3D9 shader compiler is gone: Shader Model 1–3 also go through dxbc-spirv ([07](07-d3d9-and-d3d8.md)).
- Turnip does not expose fragment-shader interlock, so D3D11 reports feature level 12_0 at most there ([09](09-vulkan-requirements-and-drivers.md)).
- `DXVK_SHADER_DUMP_PATH` turns the shader cache off ([04](04-pipelines-and-shaders.md)).

## How these files were checked

Each file was written from the pinned tree and checked claim by claim by an independent second reader. Statements not read in the source carry a label: [inferred], [lead], [web], [doc] or [F7] (from this repository's phone logs). See [CONVENTIONS](../CONVENTIONS.md).
