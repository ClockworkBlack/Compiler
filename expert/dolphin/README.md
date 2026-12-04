# Dolphin: index

> **Project:** Dolphin · **Pin:** `44f6a703cbf2` (2609 + 336) · **AI rules:** [short form](../00-ai-rules.md#dolphin)
> **Dolphin's rule:** AI may help a person with Dolphin's own host-side software (its build, user interface, Android app, back ends, configuration, tools), and the person discloses it; each commit carries 🤖. Nothing here explains how the console's hardware or system software behaves, and nothing here helps obtain information about the console. Where a file touches emulated behaviour it only names the Dolphin file and marks it "emulated behaviour". Pull requests from AI agents are closed.

On the owner's phone Dolphin runs as an Android app: a Kotlin front end over a JNI bridge to the C++ core, the JitArm64 CPU translator, and the Vulkan back end on either Qualcomm's driver or a custom driver loaded through libadrenotools. The files describe that software only.

## The files

| File | Read it when |
|---|---|
| [01 Tree, build, contributing](01-tree-build-contributing.md) | first time in the tree; deciding whether a change is one an AI may help with; building for desktop or Android; formatting, commits, release names |
| [02 Core: threads, timing, state](02-core-threads-timing-state.md) | hangs at start or stop; races between UI, CPU and video threads; which setting moves host pacing; save states |
| [03 JIT infrastructure](03-jit-infrastructure.md) | which CPU core runs and why; stutter when new code runs; "flushing code caches"; fastmem; block profiles and perf symbols |
| [04 JitArm64](04-jitarm64.md) | reading JitArm64 code, logs or crash dumps; the register cache, far code and back-patching |
| [05 VideoCommon](05-videocommon.md) | stutter when new effects appear; slow frame read-back; late or uneven frames; the setting that trades stutter, accuracy and speed |
| [06 Vulkan back end](06-vulkan-backend.md) | Vulkan-only faults; Qualcomm's driver versus Turnip; a custom driver that will not load; picture lost after a fold or app switch |
| [07 Android app](07-android-app.md) | the app's Kotlin and JNI code; black start or restart after a fold; settings not reaching the core; storage; driver install; phone logs |
| [08 Configuration and game INIs](08-config-and-game-inis.md) | a setting that does not stick or differs per game; INI keys and defaults; what Dolphin ships for a game |
| [09 Testing, debugging, tools](09-testing-debugging-tools.md) | unit tests; logs; profiling; finding which host layer is at fault on the phone; bisecting; bug reports |
| [10 Dolphin in 2026](10-bleeding-edge-2026.md) | what changed recently on the host side; what is open; what to watch on a Snapdragon phone |
| [11 Recipes and pitfalls](11-recipes-and-pitfalls.md) | making a host-side change in the project's pattern; classes of real host-side bugs; requests an AI must decline |

## By symptom on the phone

| Symptom | Start with |
|---|---|
| Stutter the first time an effect appears | [05](05-videocommon.md) (shader compilation modes), [06](06-vulkan-backend.md) |
| Different results on Qualcomm's driver and on Turnip | [06](06-vulkan-backend.md): Dolphin maps Turnip to Mesa/freedreno, so its Qualcomm workarounds do not apply there |
| A custom driver does not load | [06](06-vulkan-backend.md), [07](07-android-app.md) |
| Black screen or restart after folding | [07](07-android-app.md): the game activity does not declare configuration changes, so a fold recreates it while emulation keeps running |
| A per-game setting is ignored | [08](08-config-and-game-inis.md) |
| Unknown cause | [09](09-testing-debugging-tools.md), then the file it points to |

## Facts that hold across the folder

- Android builds are RelWithDebInfo; debug-level log messages are compiled out ([09](09-testing-debugging-tools.md)).
- Block profiling also needs debugging on, which the Android app does not expose ([03](03-jit-infrastructure.md)).
- The settings call the frame-time file `render_time.txt`; the code writes `render_times.txt` ([09](09-testing-debugging-tools.md)).
- Float exceptions, divide-by-zero exceptions and accurate CPU cache move work to slower paths: reset them before measuring speed ([03](03-jit-infrastructure.md)).
- The pinned clone lacks the hotfix tags 2609a and 2609b; GitHub lists them [web] ([01](01-tree-build-contributing.md)).

## How these files were checked

Each file was written from the pinned tree and checked claim by claim by an independent second reader; [11](11-recipes-and-pitfalls.md) had a second full pass. Statements not read in the source carry a label: [inferred], [lead], [web], [doc] or [F7] (from this repository's phone logs). See [CONVENTIONS](../CONVENTIONS.md).

<!-- anchors-ignore: render_time.txt render_times.txt | output file names written at run time, not files in the tree -->
