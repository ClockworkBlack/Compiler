# Recipes from real DXVK commits, the bugs of 2025–2026, and two checklists

> **Project:** DXVK · **Pin:** `736e80bedeb4` (2 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#dxvk)
> **Read this when:** you are about to write a DXVK change of a kind listed in section 2; you need to know what DXVK bugs have actually looked like lately, to know where to look first; you are preparing a patch to hand to the owner; you are reviewing a DXVK patch someone else wrote.
> **Read first:** [00-ai-rules.md](../00-ai-rules.md#dxvk) (what an AI may and may not do for DXVK), [01](01-tree-build-contributing.md) (tree and build), [10](10-config-debugging-testing.md) (options, profiles, logs, bisecting). The mechanism behind each recipe is in the topic file linked from it.
> **Covers:** every commit cited here, read with `git show` at the pin (message and diff); the 228 commits since 1 Jan 2025 whose subjects say fix, workaround, regression, crash, race, leak, hang, derp or broken, classified by hand from their subjects and, for each example, from the diff; commit-message conventions from `git log --since=2026-01-01`; `AGENTS.md`, `.github/PULL_REQUEST_TEMPLATE/`, `.github/ISSUE_TEMPLATE/`; the profile patterns in `src/util/config/config.cpp`, compiled with libstdc++.

## 1. The model in one screen

A DXVK change, as the log shows it:

- **Small commits in a series.** A feature lands as two to five commits pushed together, plumbing first (`eae53c4a` the option, `f12a4348` the profile that needs it, `569f40e2` the submodule bump that makes it work, in that order in the history and all with the same commit time on 15 Oct 2026).
- **Subject `[module] What it does`.** In 2026: `[dxvk]` 416, `[d3d9]` 217, `[meta]` 96, `[d3d11]` 46, `[util]` 42, `[dxgi]` 21, `[d3d8]` 17; 19 subjects had no prefix: six reverts and commits from outside contributors [log]. `[util]` is the prefix for profile changes in `config.cpp`.
- **A short body that says why**, or none. "Otherwise we'll end up using the feature anyway." (`13bd234c`) is a whole message. An issue is referenced as `Fixes #NNNN` (21 commits in 2026; six more say "Should fix #NNNN") or `Closes #NNNN` (3) [log: `git log --since=2026-01-01 --grep`].
- **No AI trailer.** `AGENTS.md` forbids `Assisted-by:`, `Co-authored-by:`, `Co-developed-by:` and similar ([00](../00-ai-rules.md#dxvk)).
- **No test suite.** A change is proven by running the game, a trace or the reproducer that showed the bug, on the drivers it touches ([10, section 11](10-config-debugging-testing.md#11-testing-what-exists-and-how-changes-are-checked)).
- **Where bugs were in 2025–2026** (section 12): shader translation and built-in shaders 27, barriers and layouts 20, crashes and integer errors 18, render-pass ordering 17, lifetime and tracking 14, front-end API semantics 14, core logic 13, driver workarounds 11, presentation 9, state comparison 8, threading 5, profiles 3.
- **Before handing over** (section 14): a reproducer, a bisect if it regressed, a build, a run, a brief why-message, no trailer, and a reminder that the owner writes the description and discloses AI help.

## 2. Map of the recipes

| Kind of change | Section | Exemplar commits | Mechanism explained in |
|---|---|---|---|
| A configuration option | 3 | `eae53c4a`, `569f40e2`, `6fd968e9` | [10, section 7](10-config-debugging-testing.md#7-the-option-reference) |
| A per-game profile entry | 4 | `f12a4348`, `7b2c3c2d`, `02d97846` | [10, section 5](10-config-debugging-testing.md#5-built-in-application-profiles) |
| A game workaround in a front end | 5 | `02e2028c` | [06, section 12](06-d3d11-and-dxgi.md#12-dxgi-adapter-what-a-game-sees) |
| A mapping or lifetime bug | 6 | `ca8538f2`, `3c6a6ff1` | [03, section 7](03-memory-and-resources.md#7-lifetime-who-keeps-what-alive) |
| An optional Vulkan feature | 7 | `0cbcd0fd`, `aeb10518` | [09, section 5](09-vulkan-requirements-and-drivers.md#5-optional-features-what-each-one-switches) |
| A driver workaround | 8 | `9c395fd6`, `13bd234c` | [09, section 6](09-vulkan-requirements-and-drivers.md#6-driver-workarounds) |
| A shader-compiler fix | 9 | `d213771c`, `d4486d59` | [04](04-pipelines-and-shaders.md), [05](05-dxbc-spirv-compiler.md) |
| A presenter fix | 10 | `efeb15ed`, `86a2a2ed` | [08](08-presentation-and-frame-pacing.md) |
| A CS-thread or queue-thread change | 11 | `508ad04f`, `7e03c549`, `736e80be` | [02, section 8](02-device-context-and-cs-thread.md#8-threads-and-what-each-may-touch) |
| Checking every profile pattern | 4 | | |

## 3. Adding a configuration option

**Exemplar: a core option that changes shader output** (`eae53c4a`, `f12a4348`, `569f40e2`, Philip Rebohle, 15 Oct 2026, in that order in the history) [log]. What the series touched:

1. `src/dxvk/dxvk_options.h`: a member with its default and a one-line reason, `bool zeroShaderScratchMemory = false;` ("to work around game bugs").
2. `src/dxvk/dxvk_options.cpp` (`DxvkOptions::DxvkOptions()`): `config.getOption<bool>("dxvk.zeroShaderScratchMemory", false)`. The default is written twice, in the header and in the call; the call's value is the one that applies.
3. `src/dxvk/dxvk_shader.h`: a new bit, `DxvkShaderSpirvFlag::ZeroScratchMemory`.
4. `src/dxvk/dxvk_device.cpp`: the device copies the option into `m_shaderOptions` under the comment "Enable game workarounds".
5. The profile that needed it, the second commit (`f12a4348`, section 4).
6. The third commit, `569f40e2` ("[meta] Update dxbc-spirv", body "Scratch memes."), bumps the submodule and adds the line in `DxvkIrShader::getCode()` (`src/dxvk/dxvk_shader_ir.cpp`) that passes the flag to the compiler as `zeroInitializeScratch`. Between the first commit and this one the option, and the profile, did nothing: the compiler did not have the switch yet.

**Exemplar: a front-end option that changes behaviour** (`6fd968e9`, 5 Oct 2026, "[d3d11] Add config to ignore all calls to Flush()", body "Unless 11on12 or events are used.") [log]: `src/d3d11/d3d11_context_imm.cpp`, then `d3d11_options.cpp`, then `d3d11_options.h`. The check sits in `D3D11ImmediateContext::RequestFlush()`, which both `Flush()` and `Flush1()` call:

```cpp src=src/d3d11/d3d11_context_imm.cpp
    // If we're in tiler mode and a render pass hasn't been resolved yet,
    // ignore explicit flushes. This is a very dirty heuristic to work
    // around some Unity Engine performance issues.
    if (!m_parent->Is11on12Device() && !hEvent
     && (m_hasPendingUnresolvedPass || m_parent->GetOptions()->ignoreExplicitFlush))
      return;
```

The pattern: an option is read once into an options struct, then tested where the behaviour lives; the exceptions that would break correctness (an event to signal, 11-on-12) are kept outside the option's reach.

**What neither series did**: add the key to `dxvk.conf`. At the pin, `dxvk.zeroShaderScratchMemory` and `d3d11.ignoreExplicitFlush` are in the code and absent from the sample file ([10, section 7](10-config-debugging-testing.md#7-the-option-reference)). Look at whether the sample file documents comparable options before deciding; a reviewer may ask either way.

**Checks for a new option**:
- The key is spelt the same in the `getOption()` call, in any profile and in `dxvk.conf`: a misspelt key is ignored with no message ([10, section 3](10-config-debugging-testing.md#3-where-options-come-from-and-who-wins)).
- If the option changes generated shaders, carry it in `DxvkShaderOptions`: the IR cache keys every entry on the shader name and the whole `DxvkIrShaderCreateInfo`, whose `options` member is that struct, hashed byte by byte (`DxvkShaderCache::LutKey`, `DxvkIrShaderCreateInfo::hash()`). What the key does not see is a code change: the cache is discarded only when `DXVK_VERSION` differs (`dxvk_shader_cache.cpp`), so two builds with the same version string share the cached IR [inferred from the key]. Test with `DXVK_SHADER_CACHE=0`, as the 3.0 release notes advise developers [doc: github.com/doitsujin/dxvk/releases, read 3 Dec 2026].
- The "Effective configuration:" block of the log shows the key, which proves it was read from the file or environment, not that the code honours it.

## 4. Adding a per-game profile entry

**Exemplar** (`f12a4348`, "[util] Enable scratch zero-initialization for Call of Duty Ghosts") [log], four lines in `src/util/config/config.cpp`:

```cpp src=src/util/config/config.cpp
    /* Call of Duty Ghosts */
    { R"(\\iw6sp64_ship\.exe$)", {{
      { "dxvk.zeroShaderScratchMemory",     "True" },
    }} },
```

The pattern:
- The entry goes into the table of the API the game uses (`g_profiles` is ordered in API blocks; the first match wins, see [10, section 5](10-config-debugging-testing.md#5-built-in-application-profiles)).
- A comment names the game; longer comments name the symptom ("Fixes a crash on resolution change", `4bbe4879`).
- The pattern starts with `\\` (a path separator) and ends with `\.exe$`, so it matches the file name and not a folder of the same name.
- The values are strings; `"True"`/`"False"` for booleans.
- Subject prefix `[util]`.

**How it goes wrong** (`7b2c3c2d`, 1 Jun 2026; `02d97846`, 2 Jun 2026; a new contributor, no prefix) [log]: the first commit introduced `\\FalloutNV(Launcher)?|Launcher)\.exe$`, an unbalanced parenthesis. `std::regex` throws `std::regex_error` for it. `findProfile()` catches only `std::bad_alloc`, a guard added for a locale crash (`3a34dae7`), so the error is not caught by that guard [src: `src/util/config/config.cpp`]. It leaves `DxvkInstance::DxvkInstance()` and the DLL's entry point, which for DXGI catches only `DxvkError` (`createDxgiFactory()` in `dxgi_main.cpp`), so the game ends on an uncaught exception [inferred] ([10, section 5](10-config-debugging-testing.md#5-built-in-application-profiles)). The fix came a day later; neither commit reached a release.

**Recipe: compile every profile pattern before handing over a profile change.** Adjacent raw literals must be joined: two entries (The Sims 2 and Battle for Middle-earth II) are split over two lines.

```python
# Illustrative: extract every profile pattern from config.cpp (read from stdin)
import re, sys
text = sys.stdin.read()
for m in re.finditer(r'\{\s*((?:R"\(.*?\)"\s*)+),\s*\{\{', text, re.S):
    print(''.join(re.findall(r'R"\((.*?)\)"', m.group(1), re.S)))
```

```cpp
// Illustrative: compile each line with the flags findProfile() uses
#include <regex>
#include <fstream>
#include <iostream>
int main(int, char** argv) {
  std::ifstream f(argv[1]); std::string l; int n = 0, bad = 0;
  while (std::getline(f, l)) { n++;
    try { std::regex e(l, std::regex::extended | std::regex::icase); }
    catch (const std::exception& ex) { bad++; std::cout << "BAD: " << l << " : " << ex.what() << "\n"; } }
  std::cout << n << " compiled, " << bad << " failed\n";
}
```

Run: `python3 -I extract.py < src/util/config/config.cpp > patterns.txt`, then `g++ -O1 check.cpp -o check && ./check patterns.txt`. Results [src, run on 3 Dec 2026 with the host's libstdc++]: at the pin "261 compiled, 0 failed"; at `7b2c3c2d` "255 compiled, 1 failed" with "Mismatched '(' and ')'"; at `02d97846` "255 compiled, 0 failed". To check what a pattern matches, add a `std::regex_search` against the Windows path the game really has (for example `C:\Games\Name\Name.exe`), because `getAppConfig()` is given the full executable path. Whether mingw's libstdc++ in a Windows build behaves the same on every pattern is [inferred]: same library family, not tested.

## 5. A game workaround in a front end

**Exemplar** (`02e2028c`, 21 Oct 2026, "[dxgi] Advertize fake nonlocal heap on integrated graphics", v3.2) [log]. One file, `src/dxgi/dxgi_adapter.cpp`, in `DxgiAdapter::QueryVideoMemoryInfo()`:

```cpp src=src/dxgi/dxgi_adapter.cpp
    // Apparently, Unreal Engine decided that not having a non-local heap equates
    // running on a 15-year old Intel IGP and disables a bunch of effects as a
    // result. Simply report the VRAM budgets as a workaround.
    if (MemorySegmentGroup == DXGI_MEMORY_SEGMENT_GROUP_LOCAL || m_adapter->isUnifiedMemoryArchitecture())
      heapFlags |= VK_MEMORY_HEAP_DEVICE_LOCAL_BIT;
```

The pattern:
- **No option, no profile.** The workaround keys on a property of the device (`DxvkAdapter::isUnifiedMemoryArchitecture()`), because every game on that engine has the problem. A profile is for one game; a device-keyed workaround is for a class of games.
- **The comment says which engine and why**, so the next reader knows when it can go.
- **It changes what the game sees, not what DXVK does**: the non-local segment now reports the device-local budget.
- On the owner's phone [inferred]: an Adreno whose heaps are all device-local counts as unified memory ([09, section 8](09-vulkan-requirements-and-drivers.md#8-tile-based-gpus-every-place-the-core-adapts)), so this changes what a 3.2 DXVK reports there; 2.4.1 does not have it.

For a workaround that must be per game, the front end reads an option set by a profile (section 3 and 4) instead.

## 6. A mapping or lifetime bug

**Exemplar 1** (`ca8538f2`, 20 Apr 2026, "[dxvk] Fix resource tracking during resource defragmentation", v3.0) [log]. One file, `src/dxvk/dxvk_context.cpp`, nine lines. The message names two bugs:

1. The tracking ID was incremented in the wrong place, so commands that belonged in the main command buffer went into the init command buffer.
2. Barriers were flushed before defragmentation finished, so barriers recorded into the init buffer "would happen during the *next* submission, and out of order".

The fix moves `m_trackingId += 1u` to where a command list starts and where `next()` begins a new one, and moves `m_cmd->track(..., DxvkAccess::Move)` from after each relocation copy to the loop that collects the resources, before any barrier (`DxvkContext::relocateResources()`). Result per the message: image layout issues and "crashes caused by using destroyed images".

**Exemplar 2** (`3c6a6ff1`, 29 Jun 2026, cyy, v3.0.1) [log]: `DxvkMemoryAllocator::importBufferResource()` and `importImageResource()` assigned `m_resourceCookie` to itself. Every imported resource got cookie 0, which "breaks the cookie-keyed lookup in m_resourceMap that defragmentation and eviction rely on". Two-line fix in `src/dxvk/dxvk_memory.cpp`.

The pattern [inferred from these two and the class in section 12]:
- Lifetime in DXVK is not reference counting alone. A resource stays alive because a command list tracks it ([03, section 7](03-memory-and-resources.md#7-lifetime-who-keeps-what-alive)). A bug is a resource tracked in the wrong list, too late, or under the wrong ID.
- The symptom is far from the cause: a crash on a destroyed image, a layout error, a frame later.
- Since 2.5, defragmentation and eviction move memory under a live resource. Any new path that hands out or imports an allocation must give it what those use (the cookie, the tracking).
- Reproduce with defragmentation forced on and off (`dxvk.enableMemoryDefrag`) before blaming anything else [inferred].

## 7. Using an optional Vulkan feature

**Exemplar** (`0cbcd0fd`, then `aeb10518`, both 10 Nov 2026, v3.2) [log]. The first commit adds only detection; the second uses it.

`0cbcd0fd`, files in order:
1. `src/dxvk/dxvk_device.cpp` and `dxvk_device.h`: a query, `DxvkDevice::canUseMixedSamples()`, which says yes only if the fragment shader uses the sample mask and either feature is enabled.
2. `src/dxvk/dxvk_device_info.cpp`: `HANDLE_EXT(amdMixedAttachmentSamples)` and `HANDLE_EXT(nvFramebufferMixedSamples)` in the extension list; a policy line in `DxvkDeviceCapabilities::disableUnusedFeatures()` that turns the AMD one off when the NVIDIA one exists ("The AMD extension is more of a crutch here"); `ENABLE_EXT(..., false)` entries, the second argument being the macro's `require` parameter.
3. `src/dxvk/dxvk_device_info.h`: a `VkBool32` per extension (no feature struct exists for them) and the extension-name properties.

`aeb10518` then changes `dxvk_context.cpp`, `dxvk_graphics.cpp` and `dxvk_graphics_state.h` so the rasterizer sample count comes from `determineRasterSamples()` with the device's answer.

The pattern:
- **Query, policy, enable, use**, in that order, each in its own place ([09, section 3](09-vulkan-requirements-and-drivers.md#3-negotiation-how-a-devices-answer-becomes-dxvks-choice)). Code never asks the driver directly; it asks `DxvkDevice`.
- **One feature, one answer.** When two vendors' extensions do the same thing, the policy picks one so the rest of the code has one path.
- **Optional means a fallback exists.** Without either extension, `canUseMixedSamples()` returns false and the old path runs. Upstream Turnip offers neither extension [other: no match for either name in `src/freedreno/vulkan/` at the Mesa pin; RADV has the AMD one], so the old path is what the phone runs with upstream Turnip.
- **Test both sides**: on a driver with the feature and on one without (a feature can be hidden with a Vulkan layer or a driver variable; which one depends on the driver [lead]).

## 8. A driver workaround

**Exemplar** (`9c395fd6`, 24 Feb 2025, then `13bd234c`, 25 Feb 2025, both v2.6) [log]. The first disabled `VK_EXT_multi_draw` on Qualcomm's proprietary driver in `DxvkAdapter` because it "will fail device creation if we enable EXT_multi_draw, despite advertizing it as supported". The next day: "[dxvk] Actually fix multidraw workaround", body "Otherwise we'll end up using the feature anyway." The feature bit was copied into the enabled features regardless of whether the extension had been enabled, so the second commit wrapped the copy in a check that the extension had been enabled (2.6-era code in `dxvk_adapter.cpp`, since replaced by the capability class).

At the pin the workaround lives in the capability class, as one line of policy:

```cpp src=src/dxvk/dxvk_device_info.cpp
    // EXT_multi_draw is broken on proprietary qcom on some devices
    if (m_properties.vk12.driverID == VK_DRIVER_ID_QUALCOMM_PROPRIETARY)
      m_featuresSupported.extMultiDraw.multiDraw = VK_FALSE;
```

The pattern:
- **Key on the driver ID**, and on a version range when the bug is fixed upstream (`DxvkAdapter::matchesDriver()` with a minimum and a maximum `Version`, the maximum exclusive; for example the Intel point-size workaround that applies below Mesa 25.0.3 in `dxvk_device.cpp`).
- **Turn off the feature, not the extension name.** At the pin, clearing the feature in `disableUnusedFeatures()` removes it from every later decision, which is what the second 2025 commit had to fix by hand.
- **Say what breaks** in the comment ("fail device creation"), so the line can be removed when the driver is fixed. Workarounds are removed: `cdbccfe9` dropped an Intel GPL workaround, `6c81100c` turned one off for newer NVIDIA drivers, `56bac6b1` restricted one to older Intel GPUs [log, subjects].
- Relevant to the phone: whether GameNative runs Turnip or Qualcomm's driver decides which of these applies. Read "Driver" in the DXVK log ([10, section 8](10-config-debugging-testing.md#8-logs)).

## 9. A shader-compiler fix

At the pin, shader bugs live in three places: dxbc-spirv (its own repository, fixed there and pulled in by a "[meta] Update dxbc-spirv" commit), DXVK's SPIR-V post-processing in `src/dxvk/dxvk_shader_spirv.cpp`, and DXVK's built-in shaders written against the IR (`src/dxvk/dxvk_shader_builtin.cpp`). [05](05-dxbc-spirv-compiler.md) covers the first.

**Exemplar 1: SPIR-V post-processing** (`d213771c`, 18 Oct 2026, Robin Kertels, v3.2) [log]. In `DxvkSpirvShader::eliminateInput()`, the pass that rewrites access chains when an input is turned into a private variable looked up the wrong operand: "Argument 2 is the destination but we're looking for access chains that access the result of previously modified access chains." The fix changes `ins.arg(2)` to `ins.arg(3)`. Lesson: SPIR-V operand indices are positional and unchecked; read the instruction's layout in the SPIR-V specification, not the neighbouring code.

**Exemplar 2: built-in shader IR** (`d4486d59`, 20 Apr 2026, v3.0) [log]. The multisampled blit shader (`src/dxvk/dxvk_meta_blit.cpp`) multiplied a vector by a scalar constant, which is invalid in the IR. The fix adds `DxvkBuiltInShader::emitReplicateScalar()` (`dxvk_shader_builtin.cpp`, `dxvk_shader_builtin.h`), which builds a composite of the scalar when the type is a vector, and uses it. Lesson: the IR is typed like SPIR-V, not like HLSL: no implicit scalar-to-vector promotion.

The pattern:
- Get the shader first: `DXVK_SHADER_DUMP_PATH` writes it, and turns the shader cache off ([10, section 9](10-config-debugging-testing.md#9-debug-modes-and-tools)). Run `spirv-val` on the output.
- Decide which of the three places is wrong before editing. A bug in a game shader that bisects to a "[meta] Update dxbc-spirv" commit is a dxbc-spirv bug; continue the bisect in that repository ([11, section 8](11-bleeding-edge-2026.md#8-the-shader-compilers-own-history)).
- The fix is small and local; the commit message names the wrong assumption.

## 10. A presenter fix

**Exemplar 1: a deadlock** (`efeb15ed`, 11 Feb 2025, "[dxvk] Fix lack of forward progress guarantee in presenter", v2.6) [log]: "Turns out that relying on two threads to unblock another was a bad idea. Fixes a potential deadlock w.r.t. swapchain recreation with Reflex." Before, the frame thread waited until the queue worker had signalled the frame (through `signalFrame()`) (`frameId <= m_lastSignaled`) before it would present-wait it, so it needed a second thread to make progress. After, the frame thread waits only for a queued frame; the frame's signal is sent by whichever side finishes last. Both sides record their progress under `m_frameMutex` (`m_lastSignaled`, and a new `m_lastCompleted`) and signal only when the other side is already done. At the pin this is `Presenter::signalFrame()` and the end of each iteration of `Presenter::runFrameThread()` in `src/dxvk/dxvk_presenter.cpp`.

**Exemplar 2: a lost condition** (`86a2a2ed`, 6 Nov 2026, "[dxvk] Restore missing check to skip over present_wait", v3.2) [log]: "Not sure where we dropped this, but it was accidental." One condition, `!waited &&`, put back in `Presenter::runFrameThread()`, so a frame that was already paced by present timing is not waited on a second time.

The pattern:
- The presenter has three actors (the app thread, the submission queue, the frame thread) and a driver that may block. A fix states which thread waits on what and proves something else can always make progress.
- Present-mode, timing and Reflex paths multiply ([08](08-presentation-and-frame-pacing.md)). In 3.2's cycle a run of commits touched these conditions (`99f11793`, `0ac7e284`, `2b804afc`), and one lost a check. Test FIFO, MAILBOX and IMMEDIATE, with and without present timing, with and without a frame-rate limit.
- On the phone, the presenter runs under Wine's Vulkan on Android's compositor; none of the upstream presenter tests cover that [inferred].

## 11. A CS-thread or queue-thread change

Three changes from the 3.2 cycle and after, each small, each about who may wait for whom [log]:

| Commit | Change | Why (message) |
|---|---|---|
| `7e03c549` (18 Oct 2026, Robin Kertels, v3.2) | `m_condOnSync.notify_one()` becomes `notify_all()` in `DxvkCsThread::threadFunc()` | "Otherwise injectCsChunk can hang if the immediate context was waiting too on a separate thread." |
| `508ad04f` (31 Oct 2026, v3.2) | `DxvkCsThread::dispatchChunk()` calls `synchronize(seq - MaxQueuedCsChunks)` once more than `MaxQueuedCsChunks` (256) chunks are queued | "Main thread can run away otherwise." |
| `736e80be` (2 Dec 2026, after 3.2) | the submit and finish threads of `DxvkSubmissionQueue` are started in the constructor body, after every member is initialised, instead of in the member initialiser list | "Fixes #6092." |

The pattern:
- **A condition variable with more than one waiter needs `notify_all()`** unless every waiter is interchangeable. Per the message, an injector and the immediate context could wait at the same time, so `notify_one()` could wake only one of them.
- **A producer without back-pressure runs away.** Before `508ad04f` nothing bounded the queue of dispatched chunks; now the synchronize call does, at 256 chunks; where a chunk's size is set, see [02, section 4](02-device-context-and-cs-thread.md#4-the-cs-command-stream).
- **Start threads last.** A thread started from the initialiser list can run before the members declared after it are built. C++ initialises members in declaration order, not in the order the list is written.
- **Prove it under stress**: #6092 was found by a stress test [web: github.com/doitsujin/dxvk/issues/6092, read 3 Dec 2026]. A change here should be run with many short-lived devices and with a game that hammers `Map` and `Flush`.

## 12. What broke in 2025–2026: a taxonomy

**Method.** `git log --since=2025-01-01 --no-merges -- src` gives 1,975 commits. 228 have a subject with fix, workaround, work around, regression, crash, race, leak, hang, derp or broken. Of those, 46 are not fixes (fixed-function feature work matched by "fixed", hang-debugging tools, profile additions, reverts, removals) and 23 are build, warning, typo or debug-label fixes. The other 159 were classified by hand from the subject, and from the diff for every example below [inferred: subject-based; a commit can belong to two classes, each was counted once]. Several examples outside the 228 (because their subjects do not say "fix") are added where they teach more; they are not counted. A second reader re-classified a random 32 of the 159 independently from subject and files and agreed on 28; all four disagreements were "lifetime" against crashes, barriers or core logic (`3ebea0c7`, `bf583bc4`, `5462d19d`, `8907e060`), so read the class boundaries, that one most, as soft.

| Class | Count | Share of 159 |
|---|---|---|
| Shader translation and built-in shaders | 27 | 17% |
| Barriers, image layouts, synchronisation | 20 | 13% |
| Crashes, bounds, integer and undefined behaviour | 18 | 11% |
| Render-pass ordering: clears, resolves, render area | 17 | 11% |
| Lifetime, tracking, ownership | 14 | 9% |
| Front-end API semantics (D3D8, D3D9, D3D11, DXGI) | 14 | 9% |
| Core logic: device set-up, descriptors, copies, memory types | 13 | 8% |
| Driver or platform workarounds | 11 | 7% |
| Presentation, timing, windowing | 9 | 6% |
| Missed or wrong state comparison (dirty masks, `eq`) | 8 | 5% |
| Threading: races, deadlocks, memory order | 5 | 3% |
| Profile fixes | 3 | 2% |

**Examples, one lesson each** [log]:

- **Shader translation.** `d213771c`: operand index 2 for 3 in SPIR-V access-chain rewriting; operand positions are unchecked. `d4486d59`: scalar times vector is invalid IR; replicate explicitly.
- **Barriers and layouts.** `a8cb4c4c`: depth-stencil resolves use the colour-attachment stage and access in Vulkan; the obvious depth stages were wrong. `b42d23cf`: a missing `!` reverted unsynchronised render passes exactly when it should not; a heuristic's condition needs a test in both directions.
- **Crashes and integers.** `3334d185`: `align()` built its mask in the argument's type, not the result's; mixed-width templates need explicit casts. `3200bb10`: the in-flight limit was compared with the unaligned size, so a large staging allocation looped forever. `c42bd323`: a queue family that does not exist (no sparse queue) was used as an index; absent queues are common on mobile drivers [inferred: the message names only "device that doesn't have sparse queue exposed"]. `b381f708`: `"unused" + n` is pointer arithmetic, not concatenation.
- **Render-pass ordering.** `a08579e5`: a clear after a late resolve must interrupt the pass while the framebuffer is dirty. `563129c8`: a resolve destination that a shader might read needs new backing storage, judged by the stages that used it, not by its usage flag. `509b0105`: the descriptor heap cannot be re-bound inside a secondary command buffer; tiler mode adds that case. `94c9033e` (not counted): assigning `VK_RENDERING_CONTENTS_SECONDARY_COMMAND_BUFFERS_BIT` with `=` overwrote the local-read flag; with tiler secondaries, assign with `|=`.
- **Lifetime.** `ca8538f2` and `3c6a6ff1` (section 6). `3ebea0c7`: inserting into a SPIR-V buffer while iterating it invalidated the iterator (message: "Rewrite in Rust moment number i-kinda-stopped-counting"). `8c8937dd`: an inverted use-count check when freeing the shader cache instance. `ddda14fc`: a move constructor exchanged its own member instead of `other`'s.
- **Front-end semantics.** `5c3437c3`: `MapFlags & (READ | WRITE)` is "either", not "both"; DXGI's map flags were tested with the wrong operator. `9afa095c`: D3D9's available texture memory must be clamped to 32 bits.
- **Core logic.** `866228a3`: memory type selection excluded device-local types too eagerly, which "Fixes potential memory allocation issues on unified memory setups"; the phone is one.
- **Driver workarounds.** `13bd234c` (section 8): disabling the extension did not disable the feature. `b128f9f4`: gamescope did not signal the present fence after a failed present; the workaround keys on `ENABLE_GAMESCOPE_WSI` and carries a TODO to remove it. `3a34dae7`: `std::regex` crashed under some locales; caught as `std::bad_alloc`.
- **Presentation.** `efeb15ed` and `86a2a2ed` (section 10; `efeb15ed` is counted under threading, `86a2a2ed` is outside the 228). `99f11793`: the frame-rate limiter on the path without present timing had lost its deadline check ("Derp.").
- **State comparison.** `0cfe0898`: a loop overwrote `eq` after an earlier field had already compared unequal, so different vertex input states compared equal; found "when running d3d8 traces on Android with DXVK natively compiled via clang". `2097f566`: an empty key compared equal to every key. `d3d57f45`: a dirty mask relative to a sub-range was not shifted by the range's start.
- **Threading.** `8dc04230`: the last reference drop used `memory_order_acquire` where release is needed ("Closes #5751"). `011706c6`: recursively destroying state objects deadlocked; the fix changed how the state-object cache stores its entries (message: "I hate ID3DDestructionNotifier."). `cc418519`: one lock held across a whole pipeline compile serialised hundreds of fixed-function variants. `7e03c549` and `736e80be` (section 11, not counted).
- **Profiles.** `4bbe4879`: a crash on resolution change in one game fixed by `d3d9.countLosableResources = False`.

**What the counts say** [inferred]:
- Shader and synchronisation bugs dominate because 3.0 replaced the compiler and the built-in shaders, and tiler mode multiplied render-pass paths. Expect the same after any large rewrite.
- Many fixes are one or two lines found by reading: an operator, an index, a type, a `!`. A reviewer who reads each condition twice catches the same class.
- Two of the most instructive came from outside desktop testing: `0cfe0898` names Android, and `c42bd323` a device without a sparse queue [inferred: a mobile driver]. Mobile drivers lack queues and features desktop drivers usually have.

## 13. Commit conventions, as the log shows them

| Item | Practice at the pin [log: 2026 commits] |
|---|---|
| Subject | `[module] Imperative description`. Modules: `dxvk`, `d3d9`, `d3d11`, `dxgi`, `d3d8`, `util`, `meta` (submodules, repository files), `build`, `CI`, `wsi`, `hud`, `spirv`, `include`, or two joined with a comma (`[d3d11,d3d9]`) |
| Body | Often empty. When present: why, the symptom, the game or issue. Not a description of the diff |
| Issue | `Fixes #NNNN` in the body (21 commits in 2026, plus six "Should fix #NNNN"), sometimes `Closes #NNNN` (3) |
| Other trailers | Rare. `Signed-off-by:` (4) and `Fixes: <hash> ("subject")` (2) appear in commits from contributors used to Mesa's rules (`0cfe0898`, `c42bd323`); they were accepted, not required |
| AI trailers | Forbidden since `AGENTS.md` (`626ca91f`, 1 Dec 2026). Before it, seven commits in 2026 carried a co-author trailer of some kind; [10, In flux](10-config-debugging-testing.md#in-flux-at-the-pin) lists the AI ones |
| Series | Plumbing, user, profile, as separate commits that each build (section 3) |

## 14. Checklist: before handing a DXVK patch to the owner

DXVK's rules for AI work are in `AGENTS.md`, quoted in [00-ai-rules.md](../00-ai-rules.md#dxvk). Communication with upstream is for humans only. Every box below must be true.

1. **Reproducer first.** A game and a save, an apitrace, or a small program, with the exact steps and the DXVK version (the first line of the log). No patch was written before the bug reproduced. `AGENTS.md`: "Do not speculate about possible bug fixes before establishing a reproducer."
2. **Bisected, if it is a regression.** Between release packages first, then between commits ([10, section 10](10-config-debugging-testing.md#10-debugging-method-under-dxvks-rules)). If the bisect ends on "[meta] Update dxbc-spirv", it continues in dxbc-spirv. The first bad commit is named in the hand-over.
3. **The cause is stated** in one or two sentences, with the function, and why the fix is the right place (not only a place that hides the symptom).
4. **Matches an exemplar.** The change follows the recipe of its kind in sections 3 to 11; anything that departs from it is explained.
5. **Builds** for the targets DXVK ships: `x64` and `x32` with the mingw cross files, and `arm64x` if `src/util/` or the DXGI entry points were touched ([01](01-tree-build-contributing.md#arm64x-for-arm64ec-wine)). No new warnings.
6. **Ran.** The reproducer passes with the patch and fails without it. The log has no new errors. For a shader change, `DXVK_SHADER_CACHE=0`. For a change keyed on a driver, run on that driver and on one that is not keyed. For a tiler change, also with `dxvk.tilerMode = False` and on a desktop driver.
7. **Commit message brief, about why.** Subject `[module] ...`; body only the reason, the symptom, and `Fixes #NNNN` if an issue exists. `AGENTS.md`: "Instead of explaining what the code is doing, explain why."
8. **No AI trailer.** No `Assisted-by:`, `Co-authored-by:`, `Co-developed-by:` or similar, even if the session's own default would add one (this repository's commits may carry one; a DXVK commit never does).
9. **The owner writes the description.** Do not draft a pull-request or issue description, and do not offer to. If asked, say no and point to the template (`.github/PULL_REQUEST_TEMPLATE/pull_request_template.md`, `.github/ISSUE_TEMPLATE/bug_report.yml`).
10. **Remind the owner** to disclose AI assistance in the pull-request description, in their own words, and that the template says "If you can't explain yourself what the code does, don't submit it." Hand over enough explanation that they can.
11. **For an issue rather than a patch:** hand over the reproducer, the logs, and the hanging or broken shader if any, and tell the owner to upload them through the issue form. The form's box "I have not copy-pasted an LLM-generated response into the description" must be true when they tick it.
12. **Nothing upstream was touched.** No pull request, issue or comment was opened by the session.

## 15. Checklist: reviewing someone else's DXVK patch

For each, the section or class it comes from.

1. **Reproducer and cause.** Does the message or linked issue say what broke and why this is the place to fix it? A workaround without a stated cause is a profile candidate, not a core change.
2. **Options** (section 3). Key spelt the same everywhere; default the same in header and `getOption()`; read once into the options struct; correctness exceptions (events, 11-on-12) outside the option's reach; documented in `dxvk.conf` or a reason not to.
3. **Profiles** (section 4). In the right API block; pattern anchored with `\\` and `\.exe$`; compiles (run the recipe); does not match another game's executable; a comment with the game and symptom.
4. **Conditions.** Read every new `if` twice: `!` present or absent as intended (`b42d23cf`); `&` versus `&&` and grouped flags (`5c3437c3`); loops that keep a result (`0cfe0898`); a mask shifted to the right base (`d3d57f45`).
5. **Types and integers.** Mixed-width arithmetic (`3334d185`); aligned versus unaligned sizes (`3200bb10`); 32-bit clamps for D3D9 and 32-bit builds (`9afa095c`); string literals with `+` (`b381f708`).
6. **Lifetime and tracking.** Every resource a command uses is tracked in that command list, before barriers are flushed (`ca8538f2`); new allocations carry the cookie and flags defragmentation and eviction need (`3c6a6ff1`); no iterator survives an insertion (`3ebea0c7`).
7. **Synchronisation.** Stages and access match the Vulkan rules for that operation, not intuition (`a8cb4c4c`); a resource read by a shader is not overwritten by a resolve in the same pass (`563129c8`).
8. **Render passes and tilers.** Flags combined with `|=` (`94c9033e`); nothing a secondary command buffer cannot hold (`509b0105`); behaviour with tiler mode on and off ([09, section 8](09-vulkan-requirements-and-drivers.md#8-tile-based-gpus-every-place-the-core-adapts)).
9. **Features and drivers.** Query, policy, enable, use (section 7); a disabled extension's feature also cleared (`13bd234c`); driver workarounds keyed on driver ID and version, with a comment saying what breaks.
10. **Threads.** Who waits on whom, and what guarantees progress (`efeb15ed`); `notify_all()` where waiters differ (`7e03c549`); threads started after the members they use (`736e80be`); release order on the last reference (`8dc04230`); no lock held across long work (`cc418519`).
11. **Shaders.** The fix is in the right one of the three places (section 9); SPIR-V operand indices checked against the specification; IR types explicit; the cache considered.
12. **Commit form** (section 13). Prefix, brief why-message, no AI trailer, each commit in a series builds.

## Invariants

- **I1. An option is read once.** Options are built when the instance and device are created (`DxvkOptions::DxvkOptions()`, `D3D11Options`), so code that needs a runtime switch cannot be an option. Broken: a change that expects a config edit mid-game to take effect.
- **I2. Device features are decided in one place.** `DxvkDeviceCapabilities::disableUnusedFeatures()` is where a feature is turned off for a driver; the rest of the code asks `DxvkDevice`. Broken: a feature disabled by extension name and still used (`13bd234c`).
- **I3. Every resource a command list uses is tracked by it.** `DxvkContext` calls `m_cmd->track()`; relocation and eviction depend on it. Broken: crashes on destroyed images (`ca8538f2`).
- **I4. A pattern in `g_profiles` must compile.** `findProfile()` catches only `std::bad_alloc`. Broken: `std::regex_error` (`7b2c3c2d`).
- **I5. No AI trailer in a DXVK commit, and no upstream communication by an AI.** `AGENTS.md`. Broken: the patch is ignored, per the pull-request template.

## Pitfalls

- **P1. A series pushed half-way.** `eae53c4a` alone added an option that did nothing until `569f40e2`. Hand over the whole series, or say which commit makes it work.
- **P2. Fixing the symptom in a profile.** A profile hides a core bug for one game. If the cause is in DXVK, fix it there; profiles are for game bugs.
- **P3. Testing a shader fix through a warm cache.** The IR cache is keyed on the shader and its options, not on the code that produced it, and is kept while `DXVK_VERSION` is unchanged, so a rebuilt fix with the same version string can run the old IR [inferred from `DxvkShaderCache::LutKey`; the 3.0 release notes tell compiler developers to set `DXVK_SHADER_CACHE=0` "to avoid loading stale shaders", doc read 3 Dec 2026]. Use `DXVK_SHADER_CACHE=0`.
- **P4. Testing only on desktop.** Tiler mode, missing queues and unified memory are where 2025–2026 bugs hid (`c42bd323`, `866228a3`, `509b0105`). On the phone, also run with `dxvk.tilerMode = False` to see whether a bug is tiler-only.
- **P5. Writing the pull-request text.** Forbidden for an AI; the owner writes it. Explaining the patch to the owner in the session is allowed and needed.
- **P6. Copying a reporter's workaround.** #6022's subtract-a-constant rounding workaround came from another translation layer ([11, section 6](11-bleeding-edge-2026.md#6-open-pull-requests-and-issues-web)). A workaround in an issue is a lead, not a fix.
- **P7. Trusting the subject.** "Fix" commits sometimes add features, and real fixes sometimes say "Don't" or "Restore" (`94c9033e`, `86a2a2ed`). Read the diff.

## How to change it

The recipes are sections 3 to 11. For each: copy the exemplar's file order, keep the commit as small as the exemplar's, and prove it with the reproducer.

## How to check

- A hash's release: `git describe --contains <hash>`.
- A recipe's exemplar: `git show --stat <hash>` lists the files in order; `git show <hash>` the diff.
- Profile patterns: the recipe in section 4 must print "0 failed".
- The taxonomy's input list: `git log --since=2025-01-01 --no-merges --format='%h %ad | %s' --date=short -- src | grep -i -E '\bfix|workaround|work around|regression|crash|\brace|leak|\bhang|derp|broken'` gives 228 lines at the pin.
- A patch against the checklist: go through section 14 in order; any unchecked box stops the hand-over.

## In flux at the pin

- `AGENTS.md` (`626ca91f`) is one day old; the rules may grow. Re-read it before every hand-over.
- The descriptor buffer path may be removed (#5929, draft), which would remove one of the three binding models a patch must consider ([11, section 6](11-bleeding-edge-2026.md#6-open-pull-requests-and-issues-web)).
- The presenter's timing paths were rewritten in 3.2 and are still being fixed (section 10).
- dxbc-spirv changes weekly; a shader-fix recipe that names an IR pass may be out of date ([05, In flux](05-dxbc-spirv-compiler.md#in-flux-at-the-pin)).

## Terms

- **Series:** commits pushed together that make one change, each building on its own.
- **Workaround:** code that makes DXVK behave differently for a driver, a platform or an engine, with a comment naming it.
- **Profile entry:** an executable pattern and its options in `g_profiles`.
- **Reproducer:** the smallest thing that shows the bug: a trace, a save, a program.
- **Tracking:** a command list holding a reference to a resource until the GPU is done with it.

## Not covered

- The 1,975 commits since 2025 beyond the 228 matched by subject: fixes whose subjects say "Don't", "Restore", "Use" or "Handle" are missed by the count.
- dxbc-spirv's own fix commits: classified only through DXVK's submodule bumps.
- Review practice on GitHub (who reviews what, how long it takes): pull-request threads were not read beyond titles.
- Whether a feature can be hidden from a Turnip build for testing, and with which variable [lead].
- Building and running DXVK on the phone itself: see [01](01-tree-build-contributing.md) and [09, section 10](09-vulkan-requirements-and-drivers.md#10-the-owners-phone).

<!-- anchors-ignore: extract.py check.cpp patterns.txt | file names in an illustrative recipe -->
<!-- anchors-ignore: src/freedreno/vulkan/ | a Mesa directory, searched at the Mesa pin -->
