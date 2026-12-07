# Mesa: index

> **Project:** Mesa · **Pin:** `d6cc2dc2e495` (27.0.0-devel) · **AI rules:** [short form](../00-ai-rules.md#mesa)
> **Mesa's rule:** AI-assisted code is allowed, marked in the commit with `Assisted-by: LLM` or `Generated-by: LLM` (the model is not named), except in the directories Mesa lists. No merge request, issue or comment upstream is made by an AI: the owner sends it, in their own words.

The part of Mesa that matters for the owner's phone is **Turnip**, the open Vulkan driver for Adreno GPUs (`src/freedreno/vulkan/`), with its shader compiler **ir3** (`src/freedreno/ir3/`), the shared shader IR **NIR** (`src/compiler/nir/`), the common **Vulkan runtime** (`src/vulkan/`), and the Adreno hardware layer (`src/freedreno/common/`, `src/freedreno/registers/`). The Fold 7's Adreno 830 is an A8XX part in Mesa's device table. On Android, Turnip talks to Qualcomm's KGSL kernel driver.

The path of a Vulkan call: the runtime dispatches it ([04](04-vulkan-runtime.md)) to Turnip ([05](05-turnip-architecture.md)), which records command streams and state ([06](06-turnip-command-stream-and-state.md)) and runs render passes tiled or direct ([07](07-turnip-tiled-rendering.md)). Shaders go SPIR-V → NIR ([03](03-nir.md)) → ir3 ([09](09-ir3-compiler.md)).

## The files

| File | Read it when |
|---|---|
| [01 Tree, build, CI](01-tree-build-ci.md) | configuring or building Mesa for Turnip; which CI jobs a change triggers; getting a fix into a stable release |
| [02 Contributing and style](02-contributing-and-style.md) | writing or reviewing a change; subject prefixes and trailers; who reviews an area |
| [03 NIR](03-nir.md) | writing or reviewing a NIR pass; which NIR step to suspect in a miscompile; algebraic rules |
| [04 Vulkan runtime](04-vulkan-runtime.md) | adding an entry point, extension, feature or dynamic state; pipeline caches; submit and semaphore deadlocks; WSI |
| [05 Turnip architecture](05-turnip-architecture.md) | devices, memory, submission, kernel back ends; drirc options, `TU_DEBUG` flags, tracepoints; code for A6xx, A7xx and A8xx at once |
| [06 Command stream and state](06-turnip-command-stream-and-state.md) | dynamic state, draw-state groups, dirty bits; GPU hangs that depend on draw order; pipelines, descriptors |
| [07 Tiled rendering](07-turnip-tiled-rendering.md) | wrong rendering in one mode only; GMEM against sysmem; binning; LRZ |
| [08 Images, formats, blits](08-turnip-images-formats-blits.md) | wrong textures or copies; UBWC; missing formats; clears and resolves |
| [09 ir3 compiler](09-ir3-compiler.md) | Adreno-only shader bugs; adding a lowering or an instruction; shader-db results; ir3 disassembly |
| [10 Adreno generations](10-adreno-hardware-generations.md) | the device table and the Adreno 830's entry; quirks; register and packet XML; tools |
| [11 Debugging and testing](11-debugging-and-testing.md) | misrendering, hangs, device loss; command-stream captures; GPU timelines; bisecting driver packages |
| [12 Mesa in 2026](12-bleeding-edge-2026.md) | whether a feature or fix is in a release; porting an out-of-tree patch; whose commits to study |
| [13 Recipes](13-recipes.md) | making a common kind of change the way Turnip's developers do |
| [14 Pitfalls and review checklist](14-pitfalls-and-review-checklist.md) | the classes of real bugs; checking a patch before handing it to the owner; reviewing someone else's |
| [15 Turnip on Android](15-turnip-on-android.md) | building Turnip for a phone; a driver package that fails before the first frame; KGSL limits; options and logs without root |

## By symptom on the phone

| Symptom | Start with |
|---|---|
| Wrong rendering only on Turnip, not on Qualcomm's driver | [07](07-turnip-tiled-rendering.md), [08](08-turnip-images-formats-blits.md), then [11](11-debugging-and-testing.md) |
| GPU hang or device lost | [11](11-debugging-and-testing.md), [06](06-turnip-command-stream-and-state.md) |
| A shader effect is wrong | [09](09-ir3-compiler.md), [03](03-nir.md) |
| A driver package fails to load, or DXVK says a feature is missing | [15](15-turnip-on-android.md) (android-strict hides extensions on an SDK-34 build), [04](04-vulkan-runtime.md) |
| A `TU_DEBUG` flag seems to do nothing | [11](11-debugging-and-testing.md): unknown names are ignored silently, and the container's `noconform` was removed from main on 23 Sep 2026 (first in 26.3; V30, from main of April, still accepts it) |
| A patch from another month will not apply or build | [12](12-bleeding-edge-2026.md) |

## Facts that hold across the folder

- No CI job runs an Adreno 8xx board or Turnip on KGSL: upstream testing never covers the phone's setup ([01](01-tree-build-ci.md)).
- A7xx and A8xx registers live in `a6xx.xml`; there is no separate register file ([10](10-adreno-hardware-generations.md)).
- On KGSL, Turnip always submits through the runtime's deferred path ([04](04-vulkan-runtime.md)).
- Turnip offers about 75 % of RAM as its device-local heap ([dxvk/03](../dxvk/03-memory-and-resources.md)).

## How these files were checked

Each file was written from the pinned tree and checked claim by claim by an independent second reader; [06](06-turnip-command-stream-and-state.md) and [02](02-contributing-and-style.md) had second full passes. Statements not read in the source carry a label: [inferred], [lead], [web], [doc] or [F7] (from this repository's phone logs). See [CONVENTIONS](../CONVENTIONS.md).
