# Report 07: Closing the Open Challenges for Banana Native and Anka Native on the Galaxy Z Fold 7

> **Status on 2 December 2026.** [STATE.md](STATE.md) has what is true now; where it and this report disagree, STATE.md wins. Later work overturned these claims made here; the [corrections log](../README.md#corrections-log) gives the current position for each:
> - The Fold 7 may run Android 17 / One UI 9 (raised here as a possibility; report 12 read Android 16 on the owner's phone)
> - A frame cap that steps down at thermal headroom 0.85 (corrected by report 12)
> - A 24 fps step would help (corrected by FPS research 03, 05)
> - Draw distance Medium cuts the Castle Town market from 3,018 to 1,885 draws (corrected by FPS research 03)
> - No Adreno 830 driver exposes mesh shaders (corrected by FPS research 03)
> - Test a clip-on cooler on the cover side; a cooler helps a lot (corrected by FPS research 02)
> - Banana Native's Recommended settings (Full vegetation off, Draw distance Medium) are the setup to use for Ocarina (corrected by objects study, FPS research 01)
> - Use RAM saver Strong on the 12 GB Fold 7 (corrected by objects study)
> - Banana Native lives at git.eden-emu.dev/moceure/BananaNative (corrected by objects study)
> - Build Prepare on a PC, an Anka exported-alias port, a mesh dispatch merge and an `onTrimMemory` profile (rejected by report 11: Prepare on a PC is in Banana since v0.2.0, Banana/Swap2 already have the alias, close mesh experiments gained about a tenth of the mesh compute at most, and foreground apps get no trim levels since Android 14; added 3 December 2026)
> - The Fold 7's stock driver is most likely `0x80320040` (corrected by report 12: the owner's phone reads `0x80320027`, 512.800.39)
> - Turnip is 1.5–2× slower than the system driver in Ocarina (corrected 3 December 2026: 22–25.6 against 18 fps in the one same test, on an Adreno 840)
> - Anka issue #16 is a chip-ID problem that does not apply to the Fold 7 (corrected 3 December 2026: its readiness check passed; the maintainer reads it as the game's own code, like #12 on an Adreno 830)
> - Android's KGSL kernel driver has no AQE query, so a native mesh path that needs the AQE is not available on a stock Fold 7 (corrected 3 December 2026 by the [Adreno 830 report](adreno-830/README.md), section 2: KGSL has its own AQE query, and the kernel sources enable the AQE on the 830; the one native path was never tested on an 830, so there are still no native mesh shaders to use on this phone)
> - Samsung RAM Plus is compressed RAM, not storage swap (corrected 3 December 2026 by [report 13, firmware and Android](13-fold7-firmware-and-android/06-open-questions-answered.md), answer 18: it is zram, and the same-chip kernel can also write compressed pages back to storage; which the owner's phone does is unread)
> - Banana still has to finish a per-driver pipeline cache and a recorded-pipeline prewarm list (corrected 3 December 2026: v0.3.54 already keeps one cache and one prewarm list per driver, and builds the list's pipelines ahead at every start; only the "while charging and idle" timing is not taken up; §3.4, chain D3.21, D18.44)
> - With Hold 60 fps off, Banana's frame step drops a 30 fps cap to 20 fps (3 vsyncs) when frames run long (corrected 3 December 2026: only from a 60 cap; at a 30 cap the hold stays at 2 vsyncs and late frames show late, an uneven 20–29 fps; chain D7.33, D7.34)
> - Fold and unfold are untested on either runner (corrected 3 December 2026: Banana's F7 build went on through one unfold in the 23:30 session of 1 December; Anka is untested; report 12, 01, section 4; chain D18.27)

> Research report compiled on November 30, 2026, as a follow-up to [report 01](01-windows-pc-games-on-galaxy-z-fold-7.md), [report 02](02-cutting-edge-fixes-build-vs-use-roadmap.md), [report 03](03-running-recompiled-ports-and-open-questions.md), [report 04](04-native-arm64-builds-vs-avx-translation.md), [report 05](05-day-one-system-for-new-recompilations.md) and [report 06](06-switch-2-games-natively-alongside-windows-stack.md). Lightly edited for this repository: quotations were shortened or paraphrased, first-person phrasing and the names of look-alike forks were removed, and the source list was appended at the end. Game files are out of scope. Nothing derived from a game may ever be published: no packs, shaders, caches or built game packages. General information, not legal advice.

> **Source pass.** The research run ended before its planned pass that replaces hedged wording with named sources. That pass was run afterwards and is folded into this text. It used web search only, because the project pages themselves could not be opened in that session. What it changed:
> - **Named and confirmed:** the Banana Native hand-over; the 12 GB memory work in Banana's preview line; why Anka Native needs a Turnip driver on the Adreno 830; Anka's licence wording; Hookshot's licence; what "AQE" is; the merge of Mesa MR 46551; Samsung's bypass-charging requirements; how RAM Plus works; Android's low-memory-killer defaults; the scope of Qualcomm's frame-generation SDK; the licences and costs of the open upscalers.
> - **Corrected:** MR 46551 is merged, not "carried ahead of merge". Bypass charging needs 20% battery, not 21%. Arm ASR has been open source since 2025, not 2026. Anka's limit is the stock Adreno 830 driver, not Qualcomm drivers in general.
> - **New caveat:** firmware trackers list Android 17 / One UI 9 builds for the US Fold 7 since September 2026, so the "Android 16 / One UI 8–8.5" line used throughout these reports may be out of date. Read the version and the GPU driver off the phone first.
> - **Still resting on the original run's reading of project files, not re-checked:** the internals of Banana's and Anka's source code, per-file licence headers, the driver version in the one Fold 7 database report, and Anka issue #16.

Every number is labelled **[M]** (measured, with its source named), **[E]** (an estimate) or **[U]** (unverified).

---

## 1. Bottom line

**The highest-value fix for both runners is the same:**

- Run the game on the Fold 7's own Qualcomm system driver.
- Draw mesh geometry through the runner's own compute lowering, batched ahead of each render pass.
- Then cut per-draw overhead in the replay layer, because the frame cost comes from draw and object count, not pixels.

**Banana Native already works this way.** The project that gains most is Anka Native. On an Adreno 830 it can't use the stock driver, because it requires `VK_EXT_map_memory_placed`. Anka's README says the POCO F8 Pro's own Qualcomm driver lacks the extension, and Anka issue #12 shows the same on a HONOR Magic7 Pro (Adreno 830): the system driver fails the readiness check because the extension isn't reported.

**Driver facts for the Fold 7:**

- The stock Adreno 830 driver exposes neither `VK_EXT_map_memory_placed` (sources above, plus Banana issue #34 on a Galaxy S25 Edge) nor `VK_EXT_mesh_shader`. Qualcomm's own product brief presents mesh shading as a new feature of the Snapdragon 8 Elite Gen 5, the generation after the Fold 7's chip.
- Banana gets around the first with an "exported alias" fallback and handles the second with its compute lowering.
- Banana's recommendation gate is `0x80320000` = 512.800.0.
- The Fold 7's stock driver is most likely `0x80320040` (512.800.64), which passes the gate **[U]**. *Corrected (report 12):* the owner's phone reads `0x80320027` (512.800.39), an older build, which also passes the gate. FauxVkDB, a community database, lists one Galaxy Z Fold7 report on the stock driver, dated 2026-11-15, but the version number in it was not confirmed in the source pass. Firmware trackers also list newer Android 17 builds for this phone, so read the version off the device.

**Priority order and plausible results**

| # | Fix | Project | Fold 7 16 GB | Fold 7 12 GB |
|---|---|---|---|---|
| 1 | Use Banana v0.3.54 on the system driver with its **Recommended** settings: Performance preset, Full vegetation off, Draw distance Medium, 30 fps cap. | Banana (exists) | Kokiri Forest about 26–30 fps; indoors about 50 (the wiki's figures; Corrected (3 Dec 2026): the measured test gave 22–25.6 fps). Measured on an Adreno 840; S25 phones (A830) log 30–48 fps medians **[M]**. Fold 7 sustained: 22–28 fps **[E]** | Same fps **[E]**; stability depends on the memory fixes below |
| 2 | Verify on the phone the mesh look-ahead and barrier-narrowing work that is already merged (`oot-perf`: about 446 → about 200 full barriers a frame, fewer split passes) | Banana / DroidPlay | −2 to −6 ms of GPU time **[E]**; the project itself claims no gain yet | same |
| 3 | **Draw distance Medium/50** (draws 3,018 → 1,885; GPU 33.4 → 24.7 ms in Castle Town market) **[M, Adreno 840]** | Banana (exists); port to Anka | +4–8 fps in towns and fields **[E]** | also cuts memory |
| 4 | **Anka on the stock driver**: remove the placed-map dependency (port Banana's exported-alias fallback; design in §3.2) | Anka (new work) | from about 14 fps on Turnip **[M, POCO F8 Pro]** to about 22–28 fps **[E]** | same |
| 5 | **12 GB profile** (§3.3): RAM saver Strong, partial pool placement at 64 MiB, a cap on the pipeline-compile memory peak, a lower image-cache cap, the map-count gate | both | n/a | fewer low-memory kills; target: no kill in a 30-minute session **[E]** |
| 6 | **Per-driver pipeline cache + prewarm list + Prepare on a PC** (*Corrected (3 Dec 2026):* Banana v0.3.54 already has all three: the cache and the list in §3.4, Prepare on a PC since v0.2.0) | both | first start drops from minutes of 1–20 fps to under 90 s **[E]** | same |
| 7 | **Adaptive 30/24 cap from ADPF thermal headroom**; 120 Hz panel with a 30 fps cap and frame pacing | both | steadier 30 → 24 than the 30 → 20 drop that 3-vsync pacing causes **[E]** (*Corrected (3 Dec 2026):* at a 30 cap Banana's frame step never drops to 20: a late frame shows at the panel's next refresh, unevenly under 30; only from a 60 cap does the hold rise to 3 vsyncs; chain D7.33) | same |
| 8 | Native A8xx mesh shading in Turnip (with AQE) | Turnip | uncertain on an A830 with KGSL; **don't plan around it this quarter** | — |

**Expected outcome:**

- **16 GB Fold 7:** about 26–30 fps cold in Kokiri Forest on Banana with the system driver, about 22–26 fps after 15 minutes. That is an estimate scaled from Adreno 840 and S25 data (Corrected (3 Dec 2026): the Adreno 840 test itself measured 22–25.6 fps cold, not 26–30); nobody has published a Fold 7 measurement.
- **12 GB Fold 7:** the same fps, but stability over long sessions is the risk. Low-memory kills and the memory-map limit (`vm.max_map_count`, whose kernel default is 65,530) are documented on 12 GB S25 and Odin 3 units in Banana issues #236, #265, #338 and #357. Banana's own release notes still list "Ocarina of Time can still run out of memory on some phones" (#438) as a known issue.

**Frame generation:** it's not worth it on this scene (§3.6). The base rate is too low and the GPU is already the bottleneck.

---

## 2. Status board

Abbreviations:

- **B** = Banana Native, v0.3.54 (2026-11-28), hosted at git.eden-emu.dev/moceure/BananaNative.
- **A** = Anka Native, v0.3.0, hosted at github.com/EddizEge/AnkaNative.
- **Effort:** S under 1 week, M 1–4 weeks, L more than 1 month.
- **Confidence:** H, M or L.

| Item | Current status (30 Nov) | Root cause | Best existing fix | Proposed build | Expected gain | Effort | Conf. | Verify on Fold 7 | Target status |
|---|---|---|---|---|---|---|---|---|---|
| B: Ocarina "Experimental" | Still Experimental in the README, which says it plays on the system driver and Turnip with full foliage, at about 30 fps in Kokiri Forest and 50 indoors | GPU-bound per draw; memory-map exhaustion; many fixes awaiting a phone check | Recommended row in `game.tsv`; mesh-through-compute | Fold 7 regression run (§6) feeding the device-reports wiki | Evidence to move it to "Supported" on 16 GB | S | M | Run the §6 plan | Supported (16 GB), Experimental (12 GB) |
| B: hand-over / new key | **Confirmed** by the project's wiki ("Updates") and releases page: on 30 Nov 2026 the founder handed the project to a team led by Wick3dPhant0m; v0.3.54 (28 Nov) is the last release signed with the old key; the new team's app is a one-time reinstall | Signing-key change | Wiki "Project hand-over": back up saves, Export pack, install the new app, Import pack, Restore saves | Self-build signed with your own key (§3.7) | Stops key rotations from mattering | S–M | H | Check the APK certificate SHA-256 before installing | Self-built |
| B: GitHub repo gone | The Forgejo page describes itself as a temporary home while the GitHub repository is unavailable. Several look-alike copies exist on the same forge and on GitHub | Hosting | Pin the moceure/BananaNative tag | Record the tag and its hash in this repo (no binaries) | — | S | H | Verify the tag commit | Pinned |
| B: 1,372 commits / 122 PRs; AI-written | The README says most of the code was written with an AI coding assistant and tested by hand | Review capacity | clang-tidy ratchet already in CI (PR #425); unit tests `t_android_*` | Sanitiser + fuzz CI (§4.5) | Fewer crashes | M | M | CI green | Hardened |
| A: needs Turnip on the A830 (placed maps) | **Confirmed** by Anka's README and issue #12: the stock A830 driver doesn't report the extension, so the readiness check fails | Guest pools mapped at fixed guest addresses through `vkMapMemory2` + `VK_MEMORY_MAP_PLACED_BIT_EXT` | Banana's exported-alias path (`vka_fd_alias.h`): exported memory, mapped by the host at the guest address | Port to Anka (§3.2) | Unlocks the stock driver: about 1.5–2× **[E]** (*Corrected (3 Dec 2026):* the ratio is the wiki's; the one same test gave about 1.2–1.4×, and report 11 rejected the port) | M | M | Readiness check passes on stock; fps | Runs on the stock driver |
| A: about 14 fps Kokiri | **[M]** POCO F8 Pro, Adreno 830, Turnip, 59.1 ms; the README says 20 fps is not reached | Turnip path + NDSR networks + per-draw cost | NDSR bilinear stand-in (`DM_VK_NDSR_STANDIN`): 127.4 → 92.9 ms **[M]**; "Ground plants" Lowest: 78.8 → 55–56 ms **[M]** | Stock driver + Banana's mesh batching | 22–28 fps **[E]** | M | M | `DM_VK_GPUPROF` | ≥ 24 fps |
| A: issue #16 crash at launch, V38, POCO F7 | Open. POCO F7 = Snapdragon 8s Gen 4 = **Adreno 825** (not an 830). *Corrected (3 Dec 2026):* its readiness check passed, and the maintainer (27 Nov) reads the log as a crash in the game's own code while loading cutscene textures, like issue #12 on an Adreno 830 (HONOR Magic7 Pro, mainline Turnip v32); both on a Turnip build other than Anka Turnip | Probably V38 builds that lack or mishandle the A825 chip ID (not supported: see the column before). Other Turnip builders add the A825 as a separate entry (Droid-Deck's driver notes), and a related "V38-patched" build reported the chip as unsupported (Xendroid-Plus PR #108) | Use a build with an A825 entry (Banners-Turnip A8xx lists 825) | Readiness check: create the device and report "GPU unsupported by this driver" instead of crashing | Clear error, no crash | S | M | May apply to a Fold 7 running Anka on a Turnip build other than Anka Turnip (corrected 3 Dec 2026) | Open upstream |
| A: white glow 10 s, plants after 45 s | Known issue in 0.3.0 | Pipelines compiled on first use; mesh compute forms not ready yet | Banana: hold an object in all passes or none; cheapest-first queue (`DM_VK_PSO_CHEAP`) | Per-driver prewarm list (§4.3) | Gone on second start **[E]** | S | M | Video the first 60 s | Fixed |
| A: low resolution / shimmering | Shimmer and pop-in listed; SMAA weights all zero | NDSR network replaced by bilinear; SMAA blend weights zero | — | Fix SMAA (a translator bug is the likely cause); optional SGSR 2 (§3.6) | Image quality | M | L | Screenshots | Improved |
| Turnip 1.5–2× slower | **[M]** B: 18 fps / 53 ms on V39 Patched vs about 26–30 on the system driver (Corrected (3 Dec 2026): the same test gave 22–25.6 fps on the system driver, about 1.2–1.4×, Adreno 840). Banana's release notes list "Ocarina of Time is slow on Turnip drivers" as a known issue | (1) emulated timelines: `vkQueueSubmit` blocks about one GPU frame on Turnip v32; (2) raw global loads, one block each, in vertex shaders (2 µs vs 0.03 µs per vertex); (3) ir3 spilling (48 registers); (4) sysmem in mesh passes when emulated by the driver | Translator fix branch `oot30-xlate`: probe 158 → 53 ms on Turnip **[M]** | Upstream ir3 work; avoid driver-side mesh emulation | Narrows the gap **[E]** | L | M | A/B per driver | System driver default |
| Mesh shaders not native on A830 | Confirmed: the stock driver and 891.14 don't advertise `VK_EXT_mesh_shader`. Qualcomm introduces mesh shading with the 8 Elite Gen 5 | Driver and platform generation | Runner-side compute lowering (B and A) | Batched lowering + static-output cache (§3.1) | 3–7 ms **[E]** | M–L | M | `DM_VK_MESH=0` A/B | Optimised lowering |
| "891.x has a mesh pipeline gated on A830" | **No public evidence.** 891.14 simply doesn't advertise it, and Qualcomm markets mesh shading as new in the following generation | — | — | Don't pursue; it's proprietary | — | — | H | — | Closed: unverified |
| Shaders 42.3–42.85k; first-start stalls | **[M]** B: 42,766 of 42,852 shaders build (7 Nov; 42,848 of 42,848 since: chain D18.34); Turnip compiles of 6–22 s per shader | Driver pipeline creation on the phone | Background compile (v0.3.40), capped 90 s screen | Per-driver cache + recorded-pipeline prewarm on the charger | §3.4 | M | M | Count `-13` errors and pipeline seconds | Under 90 s |
| B Prepare 20–45 min on phone; Windows script untested | The README calls the Windows script new and not yet tested on a real PC | — | Mac script tested | Test `bananative.bat`; prepare farm (§4.2) | 5–10 min on PC **[E]** | S–M | M | Hash compare | Tested |
| A Prepare on the phone | Anka's v0.2.0 release notes say about 3 hours for Ocarina on a POCO F8 Pro **[M]**. A later README figure of about an hour was not re-checked **[U]** | Single-threaded translation | DroidPlay multi-core packer: 51 → about 7 min **[M, per report 06]** | Parallel `pack_android.py` on PC | — | S | M | — | PC-first |
| Memory 9–10 GB on 12 GB | **[M]** A: about 10 of the phone's 10.9 GiB in use; 9.6 GB with the RAM saver (README). B: images 1.8–2.4 GiB, guest heap about 2 GiB | §3.3 | RAM saver Strong, soft textures, partial placement; file-backed texture pools (DroidPlay PR #296) | 12 GB profile (§3.3) | −1 to −1.5 GB **[E]** | M | M | `[mem] rss:` lines over 30 min | No kill in 30 min |
| Memory-map exhaustion | **[M]** #357: 66,085 maps against a limit of 65,530; scudo about 32k, kgsl 9k | Heap blocks with guard pages; driver CPU maps | `DM_VK_COALESCE_PCT`; prewarm pause at half the limit | scudo tuning + kgsl map reuse (§3.3) | Removes the crash class **[E]** | M | M | `DM_VK_MAPS_HIST` | Closed |
| Thermals / speed tied to fps | **[M]** B: 51 → 62–64 °C capped at 30 (game note, 10 Nov 2026; phone and sensor not named). A's README: at a low frame rate the game now runs at about 0.8–1.0 of normal speed. B has an "Unlocked frame rate" option | Game step tied to the present interval | B's Unlocked frame rate patch | Thermal-driven cap (§3.5) | Sustained steadiness | S | M | 30-min log | Done |
| Frame generation needs `Lossless.dll` | Confirmed (both READMEs) | Proprietary | Qualcomm's ANF frame generation (8 Elite Gen 6 and higher only, per Qualcomm); FSR 3.1 frame interpolation | Not recommended (§3.6) | — | — | H | — | Won't fix |
| No Fold 7 measurements | Still none from either runner. FauxVkDB lists one Fold7 stock-driver report (2026-11-15) | — | — | §6 checklist | — | S | H | — | Published |

---

## 3. Deep dives

### 3.1 Geometry and mesh shaders

**How Banana lowers mesh shaders today.** This comes from the original run's reading of `docs/reference/rendering.md`, section "Mesh draws through compute (Android)". The code is in `dm/gfx/vk_android/vka_memu*.c` and `vka_memu_draw.inc` (GPL-3.0-or-later, derived from Hokkaido PRs #569 and #642). Anka carries the same files under the same licence.

- **Shader rewrite.** At a shader's first draw, the TaskEXT/MeshEXT module is rewritten into GLCompute (`vka_memu_cs`):
  - output stores become stores into an arena;
  - the task payload becomes workgroup memory;
  - `OpEmitMeshTasksEXT` writes the payload and count;
  - the mesh WorkgroupId is found by a branchless binary search;
  - specialisation constants are folded first.
- **Vertex shader per mesh layout** (`vka_memu_vs`):
  - triangles without per-primitive values are drawn indexed from arena vertex numbers;
  - points and per-primitive values are expanded;
  - positions are `Invariant`, and every float result is `NoContraction`. This fixed the prepass/EQUAL white streaks in Forgejo #222.
- **Look-ahead and batch recording.** When a render pass is about to open, `vka_exec.c` `memu_scan` looks ahead to the next record that could change the inputs and records all the compute work before the pass. Each batch is: records → setup → task dispatches → distribution (scan) → mesh dispatches. It costs one full barrier plus two to four compute barriers, with no render-pass break.
  - The arena is per submission: 16 MiB growing to `DM_VK_MESH_EMU_MB` (256).
  - The draw is a `vkCmdDrawIndexedIndirect` or `vkCmdDrawIndirect`.
- **So there is not one dispatch per draw.** Dispatches are per draw within a batch, but all of them are hoisted ahead of the pass. That is exactly the "keep GMEM by pre-scanning" design, and it already exists.
- **Profile data.** Published profiles use the runner's own `DM_VK_GPUPROF`. There are no AGI or RenderDoc captures.
  - Adreno 740, Forgejo #249: about 132 render passes, 446 full barriers, 27 passes split for a mesh draw and 41 mesh batches a frame **[M]**.
  - The 2026-11-14 `oot-perf` fix lets the look-ahead cross game barriers for draws whose shaders write nothing (378 of the 495 mesh shaders) and narrows a batch's inner barriers to compute-only. It is unmeasured on a phone.

**Where the cost actually sits [M, Banana game note, Adreno 840, system driver]:**

- Mesh draws cost about 7 ms in both the house and the forest. `DM_VK_MESH=0` gives house 25.5 → 17.7–18.8 ms and forest 50–55 → 36–38 ms.
- In the house, almost all of it is task shader `99280b7b8aae78df` with mesh shaders `65a079a285d693a0` and `eb021183bf9b0092`.
- Draw distance has the biggest lever: Hyrule Field draws Auto 2,345 / 27.5 ms → distance 100 gives 1,110 / 16.3 ms.
- Occlusion queries off saved 6.9 ms; event waits off saved 3.5 ms (diagnostic runs).
- **Conclusion:** per-draw and per-query overhead in the replay, plus the lowered mesh compute, dominate. Shading resolution does not (Quality vs Performance is only 42.7 vs 39.0 ms).

**Why driver-side emulation forces sysmem.** The Banners-Turnip A8xx mesh patch (`0001-tu-Emulate-VK_EXT_mesh_shader-with-compute.patch`) can't run compute inside a GMEM render pass, so render passes with mesh draws fall back to sysmem (Banners-Turnip README). On a tiler, sysmem means every attachment's bandwidth goes to main memory instead of the GPU's own fast memory.

How much dedicated GPU memory the Adreno 830 has is described differently by different sources. cpu-monkey says it has 12 MB of dedicated on-chip graphics memory. Notebookcheck describes 12 MB of cache shared by the GPU's three slices. Qualcomm's product brief says only that the sliced architecture has dedicated memory, with no size. None of them says how this relates to the tile memory Turnip uses, so treat the figure as context only.

**Bottom line on emulation:** avoid driver-side emulation on both runners. Their own lowering keeps GMEM because it hoists the compute ahead of the pass. Make sure a Turnip build that advertises the emulated extension doesn't silently switch the runner to its "native" mesh path. Force `DM_VK_MESH_EMU=1` (runner lowering) whenever the driver's `VK_EXT_mesh_shader` comes from a build that emulates it.

**Proposed builds, in order:**

1. **Static mesh-output cache** (new; for Banana and DroidPlay).
   - For mesh draws whose task and mesh shaders read only uniforms that don't change between frames, keep the arena output across frames. Key it on (shader key, bound buffer address + content hash of the 256-byte uniform slot, indirect record value).
   - Skip the task and mesh dispatch on a hit.
   - It is invalidated by any write to a bound range: the runner already tracks writes (`g_wr_epoch`, dirty tracker).
   - Foliage wind animation will defeat this for grass, so expect hits only on static props (houses, arches).
   - Gain: 1–3 ms **[E]**.
2. **Merge dispatches across draws of the same mesh shader** within a batch: one indirect dispatch with a per-draw offset table. Reuse the existing distribution scan.
   - It cuts dispatch count from about 41 batches × N draws to about 41 × unique shaders.
   - Gain: 1–2 ms **[E]**.
3. **Ahead-of-time vertex-shader specialisation** for mesh programs whose output topology is fixed, with no task shader and a constant `SetMeshOutputs`. Detect it at Prepare with SPIRV-Tools analysis and emit a vertex-pulling vertex shader plus an instanced draw, which removes the compute step entirely.
   - Banana's game note shows that skipping the 24 indirect meshes without a task shader changes nothing, so the gain is small. Do it last.
4. **Use the game's own culling.** The task shaders already cull, and the lowering preserves that by running them. A depth-pyramid two-phase occlusion pass (as in GPU-driven pipelines such as Nanite's fallback) would duplicate the game's work. Don't build one.

**Native mesh shaders on the A830.**

- airidosas252/turnip-patches (applies on Mesa main `6c2135ab766`, 2026-11-20) adds mesh shaders for A8XX, along with fragment-shader barycentrics, 64-bit shared atomics and experimental ray-tracing pipelines. Its native mesh path is enabled only when the kernel has enabled the AQE.
- It was tested on an X2 Elite laptop and partly on an Adreno 840 phone.
- **What AQE is (now sourced).** Qualcomm's upstream kernel patches define it as the "Applicaton Qrisc Engine", a dedicated core inside the GPU's command processor that helps with ray-tracing workloads. A later patch (March 2026) lets user space ask whether it is available, which needs the AQE firmware loaded and preemption support. In the 7xx family only the A750 has it.
- **What that means for the Fold 7.** Those patches are for the upstream `drm/msm` kernel driver. Android phones use Qualcomm's KGSL driver instead, where that query doesn't exist. So a native path that depends on it is not available on a stock Fold 7. That last step is an inference **[E]**; nothing found tests it on an A830. *Corrected 3 Dec 2026 ([the Adreno 830 report](adreno-830/README.md), section 2; [its silicon fact-check](adreno-830/notes/verification/silicon-architecture.verify.md), C35–C38):* KGSL has a query of its own, `KGSL_PROP_IS_AQE_ENABLED` (`0x30`), and Qualcomm's and Samsung's kernel sources enable the AQE on the 830 (`gen80000_aqe.fw`); neither was read on the phone. The one native mesh path that uses it was tested on the Adreno 840 and X2-90, never on an 830, so do not enable it: there are still no native mesh shaders to use on this phone.
- Qualcomm's product brief for the 8 Elite Gen 5 lists mesh shading, together with a "Tile Memory Heap", as new with that platform. That is consistent with the Adreno 830 not advertising the extension.
- **Treat native mesh on the Fold 7 as research, not a plan.**

### 3.2 Driver path

**Decoding the threshold.** Vulkan packs versions as major = v>>22, minor = (v>>12)&0x3FF, patch = v&0xFFF.

- `0x80320000` → 512.800.0.
- Known good, per Banana's game note: Adreno 830 with `0x80320040` (512.800.64) and Adreno 840 with `0x8034a02c`.
- The gate exists because AYN Thor units on `0x802a4035` crashed inside the driver (Forgejo #182).

**Fold 7 driver.**

- FauxVkDB lists a Samsung Galaxy Z Fold7 (SM8750, Adreno 830) with one report on the driver it came with, latest dated 2026-11-15.
- The original run read that report as the stock 2026-06-22 build (0603ba43d2), grouped with an S25 Ultra report at `0x80320040`, and listed its extensions as follows. These details were not re-checked **[U]**:
  - Vulkan 1.3.284.
  - Does **not** expose `VK_EXT_mesh_shader`, `VK_EXT_map_memory_placed`, `VK_EXT_graphics_pipeline_library`, `VK_KHR_pipeline_binary` or `VK_EXT_external_memory_host`.
  - **Does** expose `VK_ANDROID_external_memory_android_hardware_buffer` and `VK_KHR_map_memory2`.
- The "0800.64.8" of reports 02 (§2.3) and 03 (B1) is consistent with 512.800.64 (Corrected (3 Dec 2026): this line credited it to report 06).
- **Firmware caveat (new).** SamFW lists an Android 17 / One UI 9 build for the US model (SM-F966U) dated September 2026, and SamMobile lists Android 17 builds for it in October and November 2026. A phone on those builds may carry a different driver.
- **Check on the device:** Banana's Settings › Help › Readiness check prints `driver.version=0x…` (*Corrected (3 Dec 2026):* it said Settings › Readiness check; Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `MainActivity.java` lines 902–905, read 3 Dec 2026; chain D18.21). Confirm it is ≥ `0x80320000`, and note whether "placed maps" reads "no (exported alias)".

**How Banana runs without placed maps.** `vka_fd_alias.h`: on a driver without the extension, guest pools are allocated as exportable memory, and the host maps the memory's file descriptor at the guest address. Joins and compaction have dedicated paths (`join_alias`). Known limits: compaction must skip alias segments (fixed after v0.3.1), and alias pieces are never re-merged (open). Banana needed this: on its early versions (v0.2.1–v0.2.3) a Galaxy S25 Edge user reported that the app warned the extension was missing on the stock driver and that the game would show a black screen (issue #34).

**Anka's limit is the driver, not Qualcomm as such.** Anka pull request #11 adds code that runs only on Qualcomm's proprietary driver, and its maintainer reports measurements from a Galaxy S26 Ultra (Adreno 840) on the system driver. So Anka does run on Qualcomm drivers that report the extension. The gap is the Adreno 830's stock driver.

**Anka: removing its dependency (design).**

- Anka's `vka_mem.c` lineage is the same nxnative/Banana code. Port the `fd_alias` path:
  - allocate with `VkExportMemoryAllocateInfo` (Android hardware buffer handle type, which the stock driver supports);
  - get the hardware buffer, then its native handle;
  - `mmap(guest_addr, size, …, MAP_SHARED|MAP_FIXED, fd, 0)` over the reserved range.
- Keep the placement granule (16 MiB) and the `DM_VK_PLACE_PART_MB=64` policy that Anka already uses.
- Make `V.placed` false but `V.alias` true, and change the readiness check to accept either.
- **Risk:** the Qualcomm driver keeps its own CPU maps after `vkUnmapMemory` (16,704 `/dev/kgsl` maps in #265). Inherit Banana's map-budget code too.
- **Licence:** check the header of `vka_fd_alias.h` before copying it into Anka's MIT parts **[U]**. Two outside descriptions suggest Banana's memory code is in its MIT part: DroidPlay Core PR #296 describes Banana's RAM saver as MIT, and the OoT Native README describes Banana as an MIT core with GPL-3.0-or-later mesh/compute and frame-generation components.
- Effort M. Gain: the stock driver path **[E]**.

**Why Turnip is slower** (from the projects' notes, not upstream profiling):

- Turnip v32's `vkQueueSubmit` blocks about one GPU frame on emulated timelines (Banners A8xx r2 takes 0.1 ms there).
- Raw global-memory helper loads compile to one block each (2 µs vs 0.03 µs per vertex).
- ir3 spills at its 48-register cap.
- Large compiles take 6–22 s per shader.
- The private-memory size field wraps above 64 KiB (Anka step 13: 96,256 bytes rounds to 128 KiB, the field wraps to 0, and later programs lose their spills). **Report this upstream to Mesa with Anka's standalone reproducer.**
- **Mesa MR 46551 is merged (corrected).** The fix for the A8xx VPC cache-size typos is Mesa main commit 901c006e, dated 2026-11-20. Banners-Turnip's 20 November build was made from that commit, and other driver builders list it among upstream Mesa changes. The airidosas252 README still tells users to apply the MR because its base commit predates it. This matches [report 03](03-running-recompiled-ports-and-open-questions.md), B2.
- `TU_DEBUG=sysmem` is recommended by Banners if an A830 looks glitchy. It's a stability flag, not a speed flag.

**Other driver faults:**

- **891.11/891.14 skipped draws.** The foliage compute `d731a68214175cbc` returned -13 (Qualcomm compiler rejection). Banana's "two-pass build-host adaptation" now creates it on both, with 145 compute pipelines and no failures **[M]**. These are proprietary drivers loaded as custom drivers; don't modify or redistribute them.
- **Anka #16.** Covered in the status board (A825 / V38).

**Automatic driver selection** (design for both runners). At first start:

1. Read `driver.version`, the extension list and the chip ID.
2. If the system driver is a Qualcomm driver at ≥ `0x80320000` and the GPU is an A830, choose System. Otherwise choose the newest installed Turnip whose chip table contains the chip ID.
3. Run a 10-second canary scene (title screen) and record `-13` failures and device-lost errors. On failure, fall back and record a per-(game, driver build) verdict in `driver_matrix.tsv`.

### 3.3 Memory on 12 GB

**Where it goes, measured [M]:**

- Banana game note: texture pools of 1,737 and 232 MiB; shader-code pools of 345 MiB (file-backed by default); driver Vulkan images about 1.6–3.6 GiB; guest heap about 2 GiB.
- New Game raises PSS 2.7 → 5.3 GB.
- Anka: a 6.20 GB heap reserved; 1.5 GB of the 4 GB alias region used; `mem_reserve`/`app_pool` keys copied from Mario Kart World and not measured.
- A stale pipeline cache holding the NDVE network cost 1.3 GB of GPU memory at every start.
- Turnip's compiler peaks at 0.9–2.7 GB for single shaders (mesh `73dc0b90c4082e43` about 2.7 GB).
- **Compressed textures:** soft textures drop the top mip of BC textures (so BC is uploaded as BC where supported). The A830 stock driver's ASTC/BC support decides whether CPU decoding happens (DroidPlay decodes BC on the CPU where the GPU lacks it).

**Why compressed swap doesn't rescue a 12 GB phone (now sourced).** DroidPlay Core PR #296 explains the mechanism. The game's memory is anonymous, so pages it keeps but doesn't touch go to compressed swap, and compressed swap still occupies RAM. Ocarina keeps about 2 GB of texture pools that are written once per area load. Backing those pools with a file on phones under 14 GiB stopped the low-memory killer from ending a specific scene on 12 GB phones. That is the same idea as Banana's RAM saver, written independently.

**What Banana has shipped.** Its releases page lists lower memory caps for Ocarina on 12 GB phones in a preview build, and the RAM saver's Strong level arrived in v0.3.43 with a per-category `[mem] rss:` log line. Whether those caps reach the stable line under the new maintainer is still open.

**12 GB profile** (proposed; env keys exist unless marked new):

| Setting | Value | Evidence |
|---|---|---|
| RAM saver | Strong (`DM_VK_RAM_SAVER=2`): image cache ≤ 1/6 MemTotal, two soft levels, one background compile | Banana `memory.md`; not measured on a phone |
| Partial placement | `DM_VK_PLACE_PART_MB=64` | Anka: about 0.36 GB less driver memory **[M]** |
| Prewarm | `DM_VK_PREWARM_OVERLAP=0`, pause at half of `vm.max_map_count` | S25 crash with four builds at once **[M]** |
| Draw distance | Medium (150) | fewer images resident **[E]** |
| NDVE / NDSR | stand-ins on | cache-bloat cause **[M]** |
| Pipeline cache hygiene (new) | Refuse to load a cache file over 512 MiB or holding blacklisted keys | Anka 1.3 GB cache finding |
| Compile memory guard (new) | Before `vkCreate*Pipelines` on a key known to be over 1 GB, wait until MemAvailable > 2 GB | Anka compile OOMs |
| Map-count gate | `DM_VK_COALESCE_PCT=40` | Banana |

**Memory-map fix (new design).** scudo secondary blocks with guard pages account for about 32k of the 66k maps in #357, against the kernel's default limit of 65,530 maps per process. Scudo can't drop guard pages through options, so the real fix is to route host allocations of 64 KiB–1 MiB through an arena allocator: one `mmap` of 256 MiB, bump/free-list. Gain: removes the crash class **[E]**.

**Android side, without root:**

- **The low-memory killer.** Android's documentation ranks processes by score: the app in the foreground is 0, cached processes are 900 and above, and background processes are killed first. The killer acts on memory-pressure stall signals; its default threshold for a complete stall is 700 ms (`ro.lmk.psi_complete_stall_ms`, AOSP lmkd README).
  - So the controllable lever is reducing allocation bursts (compiles, area loads) and leaving headroom, not changing priority.
- **Samsung RAM Plus is compressed RAM, not storage swap.** SamMobile (30 April 2025) reports that RAM Plus sets aside part of system RAM as zRAM and doesn't touch internal storage. Android Authority's test on a Galaxy S25 Ultra found no storage swap at all, and found that the total zRAM pool stayed at 16 GB whatever the RAM Plus setting. Samsung's own support page still describes it as using internal storage. *Corrected 3 Dec 2026 ([report 13, firmware and Android](13-fold7-firmware-and-android/06-open-questions-answered.md), answer 18):* it is zram, but the same-chip kernel can also write compressed pages back to storage (`CONFIG_ZRAM_WRITEBACK=y`). Which the owner's phone does is unread: `adb shell cat /proc/swaps`, then `adb shell cat /sys/block/zram0/backing_dev` (a path there means write-back to storage).
  - It doesn't add physical memory, and on this phone family the setting may change very little.
  - **Leave it at default.** Measure kills with it at 0 GB and at 8 GB **[U]**.
- **Other levers:** Maintenance Mode or a secondary user gives a low-background environment (test it; measure MemAvailable before launch). `onTrimMemory`/`ComponentCallbacks2` lets the host shrink the image cache to the working set at TRIM_MEMORY_RUNNING_CRITICAL; add that callback to both launchers (new, S).
- **Regression test:** a scripted 30-minute run (intro skip → Kokiri → Hyrule Field → Castle Town) logging `[mem] rss:`, MemAvailable and the map count every 10 s. Pass if there is no kill, peak PSS ≤ 8.5 GB and maps stay ≤ 50% of the limit.

### 3.4 Shaders, pipelines and Prepare

**What can move to the PC:** code rewrite, shader split, translation and SPIR-V validation. All of it is deterministic and keyed (`DMSH_VK_CHAIN`).

**What must stay on the phone:** driver pipeline creation.

- The stock A830 driver lacks graphics pipeline libraries and `pipeline_binary` (per the database report above **[U]**). Only `VkPipelineCache` and `VK_EXT_shader_module_identifier` remain.
- 891.14 has both, but it's proprietary and custom-loaded.

**Per-driver cache** (both runners partly do this; finish it):

- Key: `cache/<driverUUID>-<driverVersion>/<chain>.bin`.
- Never delete on a driver switch.
- Save every 5 s and on `onTrimMemory`. Anka found that a killed app keeps nothing made since the last save.

**Recorded-pipeline prewarm:**

- Log the (vertex shader, fragment shader, state) tuples actually used during play into `prewarm.tsv` on the device.
- While charging and idle, a background job builds the missing ones one at a time on Turnip, or two at a time on the system driver.

*Corrected (3 Dec 2026):* for Banana this is done in v0.3.54. It keeps one pipeline cache file per driver (`vk_pipelines[-<driver>]-fp0.bin`, a custom driver named by its folder), and a file whose header names another driver build is dropped; no other driver's file is deleted on a switch. It also keeps a per-driver prewarm list of the pipeline keys earlier runs used (`vk_pipelines-<driver>.keys`, `vk_pipelines-system.keys` for the phone's own driver) and builds those pipelines ahead at every start, on 4 background threads; the default is off only on Qualcomm drivers before 512.800, so this phone's 512.800.39 gets it. Only the "while charging and idle" timing is not taken up (Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), `dm/gfx/vk_android/vka_pso.c` lines 141–238, 1005–1011 and 1284–1289, `vka_fpenv.h` lines 47–58, read 3 Dec 2026; chain D3.21, D18.44, C3.7).

**Offline SPIR-V optimisation.** Mixed results: Banana's NoContraction and branchless helpers helped Turnip a lot, and Qualcomm's compiler rejects some valid SPIR-V. Don't run `spirv-opt -O` blindly; keep per-driver adaptations.

**Prepare farm (design):**

- Inputs: your dump on your PC; the runner tag; the translator chain hash.
- Cache key: `sha256(titleID | update version | runner tag | DMSH chain | rewriter key)`.
- Parallelise with a process pool across the shader list (DroidPlay showed 51 → about 7 min).
- Output: `<titleID>-work/android-pack`, pushed with `adb push` to `Switch2/<titleID>-work/android-pack`, then **Import pack**.
- Never upload packs anywhere.
- First test Banana's `scripts/bananative.bat` on a real Windows PC and file the result upstream.

### 3.5 Thermals, pacing and game speed

**Speed tied to frame rate:**

- Anka's dynamic-resolution analysis shows the frame budget is indexed by the present interval.
- At 13 fps on the network path, game speed was 0.61–0.62× (Anka's game note, 14 Nov 2026, a POCO F8 Pro with Adreno 830). With NDSR stand-ins every level ran at 1.00–1.02× **[M]**. Anka's README summarises it: at a low frame rate the game now runs at about 0.8–1.0 of normal speed, where it used to run at about a quarter at 15 fps.
- Banana's **Unlocked frame rate** patch makes game logic follow real time.
- **Use both:** keep frames above about 20 fps, and turn on Unlocked frame rate for sub-30 scenes.

**Pacing:**

- At 120 Hz, a 30 fps cap gives 4 vsyncs per frame, and 24 or 40 fps give 5 or 3: all are clean divisors.
- Banana notes that with "Hold 60 fps" off the frame step holds 3 vsyncs (20 fps) until the frame costs under about 33 ms. A 24 fps (5-vsync) step would be a better fallback than 20. (*Corrected (3 Dec 2026):* only from a 60 cap: the hold can reach 3 vsyncs (20 fps) and returns to 2 after 30 frames within 28.3 ms, 0.85 of 2 vsyncs, in v0.3.54. At a 30 cap the hold stays at 2 and late frames show late, an uneven 20–29 fps; chain D7.33, D7.34.)
- **Proposed:** add a 24 fps option and use Android Frame Pacing or `ANativeWindow_setFrameRate` at 120.

**Thermal-adaptive cap (new, S):**

- Android's thermal API gives a headroom value where 1.0 means severe throttling, and it can forecast a few seconds ahead. Android's documentation says not to call it more than about once a second, or it returns NaN.
- Poll `AThermal_getThermalHeadroom(10)` every 2 s off the render thread.
- If it is above 0.85, drop the cap 30 → 24 and Draw distance one step. If it is below 0.6 for 60 s, restore. These thresholds are a starting point **[E]**.
- Use `APerformanceHint` sessions with a 33.3 ms target on the replay and main threads.

**Samsung settings (now sourced):**

- **Bypass charging.** Samsung's support pages say "Pause USB PD charging when gaming" works only when a game is running, a 25 W or higher PD charger with PPS is connected, and the battery is at 20% or more. The charger has to be connected before Gaming Hub is opened for the option to appear, and support varies by model.
- **Being treated as a game.** Android's Game Mode documentation says an app declares itself a game with `android:appCategory="game"` in its manifest, and a mode can be forced for testing with `adb shell cmd game mode performance <package>`. Samsung community posts say Game Booster features depend on Samsung recognising the package as a game.
- Effect on Game Optimizing Service throttling: **[U]**; measure it.

**CPU:** frames are GPU-bound (Kokiri submit 5–8 ms on a Mac; GPU 25–55 ms on phones). Thread affinity is low priority. Pin the replay thread to a prime core only if the pace line shows submission above 10 ms.

**Cooling:** Banana recommends a phone cooler. No Fold-specific data exists; test a clip-on Peltier cooler on the cover side **[U]**.

### 3.6 Frame generation and upscaling

| Option | Licence / access | Inputs | A830 availability |
|---|---|---|---|
| AMD FSR 3.1 frame interpolation (Hookshot v3.0.0, 2026-11-20) | MIT (not re-checked) | depth, motion vectors, HUD-less colour | Vulkan 1.2; untested on Adreno |
| Qualcomm Adreno Neural Fusion (super resolution + frame generation) | public SDK on GitHub | colour, depth, motion vectors | **No.** Qualcomm says it is supported on Snapdragon 8 Elite Gen 6 and higher |
| Snapdragon GSR 2 | BSD-3-Clause | low-resolution colour, depth and motion vectors | yes; Qualcomm measured its two-pass fragment variant at about 0.9–1.1 ms on an 8 Gen 3 |
| Arm ASR (derived from FSR 2 v2.2.2) | MIT, open source since March 2025 | as FSR 2 | yes |
| Lossless (current) | proprietary DLL | colour only | yes; cost real frames: 21–26 → 14.7 base fps **[M]** (a player's Xiaomi M154FF, Banana issues #97 and #98; corrected 3 Dec 2026) |

**Verdict:** don't build frame generation for this title on the Fold 7.

- The replay doesn't have the game's motion vectors without new shader instrumentation.
- Interpolation costs latency. Qualcomm says its own frame generation adds one extra rendered frame of input latency; at a 15–25 fps base that is 40–67 ms.
- The GPU has no spare time to give it.

**The one upscaling job worth doing:** a GSR 2 path replacing Anka's bilinear NDSR stand-in, which restores sharpness. The game already renders jittered for its own NDSR, so verify that jitter can be read from its constants.

### 3.7 Stability, trust and maintenance

**Hand-over (confirmed):**

- The project's wiki says the founder handed Banana Native over on 30 November 2026 to a team led by Wick3dPhant0m.
- New signing key; one-time reinstall. Android only installs an update signed with the same key as the installed app.
- Procedure from the wiki: back up saves (they go to `/sdcard/Switch2/save-backups`, which an uninstall doesn't touch), Export pack, install the new app, Import pack, Restore saves.
- The project says to download the APK only from the releases of git.eden-emu.dev/moceure/BananaNative.

**Self-building:**

- **Banana:** `docs/maintainers/releasing.md`, with the toolchain set up by `android/ondevice/build.sh`.
- **Anka:** `./gradlew -PnxGames=0400486024DEC000 -PnxApp=oot apk` and `android/tools/release.sh`.
- Build from tags with your own keystore.
- Reproducible-hash parity with official APKs is unverified. The signatures will differ anyway, so compare the unsigned `classes.dex` and `.so` contents.
- **CI design:** a pinned NDK, JDK 21 (Anka notes a newer JDK breaks a test) and .NET; run the `make -C dm/host/tests` unit tests; build with `-PnxPackEngine=fake`. Use no game data.

**Licences (now sourced):**

- **nxnative** is MIT (credited that way in the OoT Native README).
- **Banana Native:** its own README says the Android app is GPL-3.0-or-later as a whole (per report 06). Outside descriptions call it an MIT core with GPL-3.0-or-later mesh/compute and frame-generation parts (OoT Native README) or simply MIT (Hokkaido release notes). Go by the project's own NOTICE file.
- **Anka Native:** its README says most of the code is MIT, that the frame-generation port, one shader-translator file and the logo script are GPL-3.0-or-later, and that "The Android app is GPL-3.0-or-later as a whole". This corrects report 06's plain "MIT".
- **Hookshot:** GPL-3.0-or-later (its GitHub mirror's licence field; the HeyListen README).
- MIT code may flow into GPL projects. GPL code may flow into Anka's tree only into its already-GPL parts, or if Anka accepts GPL for the file.

**Hardening:**

- Build `-fsanitize=address,undefined` variants. HWASan needs a supported device image; use ASan on Android with `wrap.sh`.
- Fuzz with libFuzzer the NUP/RomFS reader, the BNSH split, `vka_memu_cs` (SPIR-V in) and the BYML/SARC editors. Seed corpora are synthetic only.
- Tombstones go to the existing Share log.

**Where contributions go:**

- Placed-map-free memory → Anka (from Banana/nxnative code).
- Mesh output cache and dispatch merging → Banana first (GPL file), mirrored to Anka.
- Turnip private-memory wrap and ir3 spills → Mesa GitLab.
- Generic host fixes → DroidPlay Core, which offers them back to nxnative.

**Open Ocarina issues:**

- **Banana:**
  - memory maps (#265, #338, #346, #349, #357);
  - low-memory kills (#236, #396, #393, #438);
  - cave walls (use "Keep cave walls");
  - Castle Town slow on Turnip (use the system driver);
  - Thai crash (#290, fixed in 0.3.40, unverified);
  - Hyrule and Dodongo crashes (#397, #405).
- **Anka:**
  - SMAA zero weights;
  - Adreno 840 device lost (#5; possible sysmem depth CCU, Mesa draft MR 46016);
  - a crash on boot on an Adreno 830 with Turnip v32 (#12);
  - black world on the Qualcomm driver for the A840;
  - the `prepo` hook unverified;
  - 19 untranslated and 74 `spirv-val` failures.

### 3.8 Fold 7 specifics

- **Software version:** check it first. Firmware trackers list Android 17 / One UI 9 builds for the US model, and everything driver-related in these reports was written against Android 16.
- **Aspect ratio:** the inner screen is 2184×1968 (about 10:9), so use Banana's Aspect ratio **10:9 or Screen shape**. The HUD stays 16:9 in the centre. The cover screen (2520×1080, about 21:9) suits 21:9.
- **Fold and unfold:** declare `android:configChanges="screenSize|smallestScreenSize|screenLayout|orientation"` so a fold resizes the swapchain without restarting the activity. Test it; it's untested on either runner. *Corrected (3 Dec 2026):* Banana's F7 build went on through one unfold in the owner's 23:30 session of 1 Dec, with the picture moved to the main screen ([report 12, 01](12-fold7-heat-fix/01-log-analysis.md), section 4; chain D18.27); Anka is untested, and a fold back to the cover screen has not been logged.
- **Audio:** Banana fixed audio going silent after a permanent focus loss on a dual-screen device in 0.3.43.
- **Controllers:** Anka's step 5 filters virtual input devices such as HyperOS's. Check that Samsung's virtual input devices don't take player 1.
- **First-run checklist:** see §6.

---

## 4. Build specifications

### 4.1 Anka exported-alias memory (top priority)

| Part | Detail |
|---|---|
| Hook | `dm/gfx/vk_android/vka_mem.c` `place()`, `vka_dev.c` capability probe |
| Allocation | `VkExportMemoryAllocateInfo{AHARDWAREBUFFER}`, then `vkGetMemoryAndroidHardwareBufferANDROID` |
| Mapping | `AHardwareBuffer_getNativeHandle` → `mmap(MAP_FIXED)` at the guest address |
| Policy | Never compact alias segments; joins copy into a new allocation |
| Tests | Port `t_android_place` and `t_android_mapbudget`; a phone A/B against Turnip |

### 4.2 Prepare farm

| Part | Detail |
|---|---|
| Hook | `scripts/pack_android.py` / `bananative.bat` |
| Parallelism | A process pool over the shader list, one translator process per core |
| Content-hash cache | `~/.prepare-cache/<sha256 key>/` |
| Delivery | `adb push` plus the in-app Import pack. Anka disabled external control commands in 0.2.2 (#7) for security |

### 4.3 Per-driver prewarm service

| Part | Detail |
|---|---|
| Data | `prewarm-<driverUUID>.tsv`: one key tuple per line |
| Job | WorkManager job with charging and idle constraints; one compile at a time on Turnip |
| Test | Cold vs warm start: pipeline seconds and skipped draws |

### 4.4 Mesh dispatch merge and static cache

| Part | Detail |
|---|---|
| Hook | `vka_memu_draw.inc`, batch recording |
| Data | A per-batch `{shader key → [draw idx, wg offset]}` table; a cache map keyed on a hash of the bound ranges |
| Test | Extend `t_android_memu`; `DM_VK_GPUPROF` before and after in Link's house and Kokiri Forest |

### 4.5 CI hardening

- Build matrix: ASan, UBSan, release.
- libFuzzer targets on the parsers.
- Clang-tidy ratchet kept.

---

## 5. Roadmap

- **This week:**
  - Back up saves.
  - Install v0.3.54 (the old key), then the new maintainer's build. Or self-build.
  - Run §6 on the Fold 7.
  - Test `bananative.bat` on Windows.
  - Report the Turnip private-memory wrap to Mesa.
- **This month:**
  - Anka exported-alias port.
  - 12 GB profile and `onTrimMemory`.
  - Per-driver cache and prewarm.
  - Thermal-adaptive cap with a 24 fps step.
- **This quarter:**
  - Mesh dispatch merge and static cache.
  - Host arena allocator against map exhaustion.
  - CI sanitiser and fuzzing.
  - GSR 2 for Anka.
- **Upstreams:**
  - Mesa (Turnip bugs).
  - Banana (GPL lowering).
  - Anka (memory).
  - DroidPlay Core → nxnative (generic host fixes).

---

## 6. Measurement plan updates (Fold 7)

0. Record the Android and One UI version and the firmware build (`adb shell getprop ro.build.display.id`).
1. Readiness check: record `driver.version`, the extension list and the placed/alias state.
2. Banana v0.3.54, Recommended settings, system driver, 30 fps cap:
   - Kokiri Forest standing and walking, 3 × 60 s.
   - Log fps, GPU ms (`DM_VK_GPUPROF`), draws per frame and temperature.
   - Do this cold, and again after 15 and 30 minutes.
3. Repeat at Draw distance Auto, Medium and Short, and on Banners-Turnip A8xx.
4. Memory: `[mem] rss:`, MemAvailable and the map count every 10 s over 30 minutes on the 12 GB model, with RAM Plus at default and at 0.
5. Inner vs cover screen; fold and unfold mid-game; Game Booster on vs off; bypass charging on a 25 W PPS charger.
6. **Unaffected checks:**
   - GameNative (Proton + FEX): launch a test title on its own Turnip pick and confirm that installing drivers inside Banana or Anka doesn't alter GameNative's driver directory. They live in per-app storage.
   - GTA V in GameNative: a 5-minute fps run before and after.
7. Publish the results (no game data) in this repository and in Banana's device-reports wiki.

---

## 7. Secondary reading: a game-specific Android recompile APK

**Status of the PC recompiles.** Hookshot (v3.0.1) and its forks Longshot, Mako and HeyListen are x86-64 desktop recompiles of the Switch 2 Ocarina remake. Hookshot's README says the repository holds no game, keys or executable, and that everything the build creates comes from the user's own copy and stays on their PC.

**Open challenges for an Android version:**

- an `android-arm64` target for the recompiler;
- a Vulkan renderer that runs on Adreno without mesh shaders (the same lowering problem as §3.1);
- shader translation on the phone or a PC (1.5–2 h on a phone in Recompia's case);
- the same memory ceiling.

**Precedent.** Recompia, the Pokopia recompile:

- ships `Recompia-0.18.1-android-arm64.apk` (2026-11-28);
- builds the game on the device from the player's dump;
- bundles Turnip, because the phone's own driver showed a black picture;
- needs Android 11+ and Vulkan 1.3.
- The port arrived as Dittobyte/Recompia PR #877.

**Most promising path.** Port Recompia's `--target android-arm64` build, its adrenotools loader and its launcher to Hookshot. Hookshot is GPL-3.0-or-later, the same licence family as the runners' mesh-through-compute lowering, so reusing that lowering looks compatible on licence grounds. Confirm against each file's header before copying.

**Expected advantage.** Native ARM64 code generated from recompiled sources can shed the replay layer's per-draw overhead. This is the long-term ceiling-raiser, but it is a multi-month project.

---

## 8. Risks, hygiene and open questions

**Risks**

- AI-written code with large untested branches. Many fixes say "phone check open".
- The maintainer hand-over.
- Look-alike repositories: verify certificate SHA-256s (Anka publishes `SHA256SUMS.txt` and a certificate hash).
- Proprietary drivers: don't modify or redistribute them.
- Never commit packs, caches or logs that contain game paths or data.

**Open questions**

- The Fold 7's exact `driver.version` (likely `0x80320040`), and whether an Android 17 update changed it **[U]**.
- Whether native mesh shading can work on an A830 under KGSL **[U]**.
- Whether Banana's 12 GB caps reach the stable line under the new maintainer **[U]**.
- Real Fold 7 fps and memory data: none published yet.
- The licence header of `vka_fd_alias.h`, and Anka issue #16's root cause **[U]** (*3 Dec 2026:* the maintainer reads it as the game's own code, linked to #12 on an Adreno 830; both open).
- Whether Game Optimizing Service throttles these apps, and whether RAM Plus changes anything on this phone **[U]**.

---

## Sources

**Banana Native**
- [Banana Native repository](https://git.eden-emu.dev/moceure/BananaNative)
- [Banana Native releases](https://git.eden-emu.dev/moceure/BananaNative/releases)
- [Banana Native wiki: Updates (project hand-over)](https://git.eden-emu.dev/moceure/BananaNative/wiki/Updates)
- [Banana Native wiki: home](https://git.eden-emu.dev/moceure/BananaNative/wiki)
- [Banana Native wiki: Ocarina of Time](https://git.eden-emu.dev/moceure/BananaNative/wiki/Game-Zelda-Ocarina-of-Time)
- [Banana Native issue #34 (Adreno 830, Galaxy S25 Edge)](https://git.eden-emu.dev/moceure/BananaNative/issues/34)
- [Banana Native issue #338](https://git.eden-emu.dev/moceure/BananaNative/issues/338)
- [Banana Native release v0.3.24](https://git.eden-emu.dev/moceure/BananaNative/releases/tag/v0.3.24)
- [Banana Native activity](https://git.eden-emu.dev/moceure/BananaNative/activity)
- [Hokkaido releases (hand-over note)](https://github.com/pavelgajdo/Hokkaido/releases)

**Anka Native**
- [EddizEge/AnkaNative](https://github.com/EddizEge/AnkaNative)
- [Anka Native issue #12 (Adreno 830, readiness check)](https://github.com/EddizEge/AnkaNative/issues/12)
- [Anka Native issue #16](https://github.com/EddizEge/AnkaNative/issues/16)
- [Anka Native pull request #11](https://github.com/EddizEge/AnkaNative/pull/11)
- [Anka Native release v0.2.0](https://github.com/EddizEge/AnkaNative/releases/tag/v0.2.0)
- [Anka Native release v0.2.2](https://github.com/EddizEge/AnkaNative/releases/tag/v0.2.2)

**Related runners and the shared foundation**
- [seedds/nxnative](https://github.com/seedds/nxnative)
- [nxnative: GitHub projects page](https://nxnative.org/github/)
- [enjoyerofslop/droidplay-core](https://github.com/enjoyerofslop/droidplay-core)
- [DroidPlay Core pull request #296 (file-backed texture pools)](https://github.com/enjoyerofslop/droidplay-core/pull/296)
- [DroidPlay Core release v0.8.0](https://github.com/enjoyerofslop/droidplay-core/releases/tag/v0.8.0)
- [P1R4N351/oot-android (README credits and licences)](https://github.com/P1R4N351/oot-android)
- [Xendroid-Plus pull request #108](https://github.com/phforner0/Xendroid-Plus/pull/108)

**Drivers, Mesa and the kernel**
- [The412Banner/Banners-Turnip](https://github.com/The412Banner/Banners-Turnip)
- [Banners-Turnip release v27.0.0-20261120-r4 (built from Mesa 901c006)](https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261120-r4)
- [Banners-Turnip release v27.0.0-20261123](https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261123)
- [Banners-Turnip release v27.0.0-20261104](https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261104)
- [airidosas252/turnip-patches](https://github.com/airidosas252/turnip-patches)
- [Droid-Deck/Drivers releases (upstream Mesa change lists)](https://github.com/Droid-Deck/Drivers/releases)
- [Droid-Deck/Drivers release DD-Turnip v0.9.1 (A825 entry)](https://github.com/Droid-Deck/Drivers/releases/tag/DD-Turnip-v0.9.1)
- [Adreno-Tools-Drivers issue #8](https://github.com/StevenMXZ/Adreno-Tools-Drivers/issues/8)
- [Kernel patch: drm/msm/adreno: Support AQE engine](https://lists.infradead.org/pipermail/linux-arm-kernel/2025-November/1079515.html)
- [Kernel patch discussion: which GPUs have the AQE](https://lists.infradead.org/pipermail/linux-arm-kernel/2025-November/1079795.html)
- [Kernel patch: expose a parameter to check AQE support](https://lkml.iu.edu/2603.2/16270.html)
- [Vulkan specification: memory](https://docs.vulkan.org/spec/latest/chapters/memory.html)
- [FauxVkDB: Android Vulkan driver results](https://fauxvkdb.canonspike.com/)

**Qualcomm and the Adreno 830**
- [Qualcomm: Snapdragon 8 Elite product brief (PDF)](https://qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Platform-Product-Brief.pdf)
- [Qualcomm: Snapdragon 8 Elite Gen 5 product brief (PDF)](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Gen-5-SM8850-1-AB-V-Series.pdf)
- [cpu-monkey: Qualcomm Adreno 830](https://www.cpu-monkey.com/en/igpu-qualcomm_adreno_830)
- [Notebookcheck: Adreno 840 vs Adreno 830](https://www.notebookcheck.net/Adreno-840-vs-Adreno-830_13226_12844.247598.0.html)

**Memory and Android internals**
- [Android Developers: kswapd and lmkd interaction](https://developer.android.com/topic/performance/memory/guide/kswapd-lmkd-interaction)
- [AOSP: lmkd README](https://android.googlesource.com/platform/system/memory/lmkd/+/ffce101/README.md)
- [AOSP documentation: low memory killer daemon](https://source.android.com/docs/core/perf/lmkd)
- [SamMobile: Samsung's RAM Plus feature doesn't work the way you think](https://www.sammobile.com/news/samsung-ram-plus-does-not-work-the-way-you-think/)
- [Android Authority: what happens when your phone runs out of RAM](https://www.androidauthority.com/phone-out-of-ram-3565667/)
- [Samsung support: RAM Plus](https://www.samsung.com/ca/support/mobile-devices/use-ram-plus-on-your-samsung-galaxy/)
- [Kernel documentation patch: default value of max_map_count](https://lore.kernel.org/linux-doc/20201210082134.36957-1-xi.fengfei@h3c.com/)

**Thermals, pacing and Samsung settings**
- [Android Developers: ADPF Thermal API](https://developer.android.com/games/optimize/adpf/thermal?hl=en)
- [Android NDK reference: thermal](https://developer.android.com/ndk/reference/group/thermal?hl=in)
- [Android Developers: Game Mode API](https://developer.android.com/games/optimize/adpf/gamemode/gamemode-api)
- [Samsung support: Pause USB PD charging when gaming](https://www.samsung.com/au/support/apps-services/pause-usb-pd-power-delivery-charging-when-gaming-feature-on-your-galaxy-device)
- [Samsung support: What is the Pause USB Power Delivery feature?](https://www.samsung.com/uk/support/mobile-devices/what-is-the-pause-usb-power-delivery-feature)
- [Samsung community: Game Booster and non-game apps](https://r2.community.samsung.com/t5/Galaxy-A/Non-game-applications/m-p/20080028)

**Fold 7 hardware and firmware**
- [SamFW: SM-F966U firmware list](https://samfw.com/firmware/SM-F966U)
- [SamMobile: Galaxy Z Fold 7 firmware](https://www.sammobile.com/samsung/galaxy-z-fold-7/firmware/)
- [Notebookcheck: Galaxy Z Fold7 review](https://www.notebookcheck.net/The-market-leader-strikes-back-Samsung-Galaxy-Z-Fold7-review.1093384.0.html)
- [GSMArena: Galaxy Z Fold7](https://www.gsmarena.com/samsung_galaxy_z_fold7-13826.php)

**Upscaling and frame generation**
- [Qualcomm: Introducing Adreno Neural Fusion SDK](https://www.qualcomm.com/developer/blog/2026/09/introducing-adreno-neural-fusion-sdk-for-snapdragon-mobile-platforms)
- [Qualcomm: Introducing Snapdragon Game Super Resolution 2](https://www.qualcomm.com/developer/blog/2024/10/introducing-snapdragon-game-super-resolution-2)
- [Snapdragon GSR repository](https://github.com/SnapdragonGameStudios/snapdragon-gsr)
- [ProAndroidDev: Snapdragon Game Super Resolution 2](https://proandroiddev.com/enhance-your-game-graphics-with-snapdragon-game-super-resolution-2-8484598b1391)
- [Arm: Join the upscaling revolution with Arm ASR](https://developer.arm.com/community/arm-community-blogs/b/mobile-graphics-and-gaming-blog/posts/join-the-upscaling-revolution-with-arm-asr)
- [Arm ASR generic library](https://github.com/arm/accuracy-super-resolution-generic-library)
- [AMD FSR SDK](https://gpuopen.com/amd-fsr-sdk/)

**PC recompiles**
- [ItsNotRexed/Hookshot (GitHub mirror)](https://github.com/ItsNotRexed/Hookshot)
- [Hookshot releases](https://github.com/ItsNotRexed/Hookshot/releases)
- [Sacrappy/HeyListen](https://github.com/Sacrappy/HeyListen)
- [Dittobyte/Recompia releases](https://github.com/Dittobyte/Recompia/releases)
- [Recompia pull request #877](https://github.com/Dittobyte/Recompia/pull/877)
