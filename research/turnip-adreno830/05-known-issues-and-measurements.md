# 05 Known issues and measurements on the Adreno 830

The A830 problems in Mesa's tracker as of 3 December 2026 (read through GitLab's API, comments included), then every Turnip measurement on this chip that the research found. None of the measurements is from the owner's Fold 7 except the DirectX 12 probe.

## In short

- **Four A830 bugs closed in the last two weeks, all in Mesa `main` only:** Unreal Engine 5 private memory, ray queries on a Samsung TriFold, Xbox 360 recompiled shaders, and the VPC cache typos. A build from before 24 November has none of these fixes **[doc]**.
- **Still open:**
  - an RPCS3 hang;
  - geometry "explosions" in Unleashed Recompiled;
  - an out-of-memory crash compiling Detroit's shaders;
  - Samsung's two platform problems (SnapAlloc, the KGSL alpha bits) **[doc]**.
- **No one has measured GTA V on an A830 with any Turnip, or Turnip's heat and power on this chip** **[inferred]**.

## 1. A830 issues in Mesa's tracker

| Issue | Device and system | What happens | Status |
|---|---|---|---|
| #16956 | Android phones with an A830 and an A840 (Lucas Fryzek) | Out-of-bounds writes into private memory on the A830 only; behind crashes "in some UE5 games" | **Fixed 24 Nov** in `main` (`f6e1717e`, !46640). *Corrected 3 Dec 2026 (chain D12.67):* the fix itself is `791d6d0` ("Implement QCTDD10982019 for gen8"); `f6e1717e`, merged beside it, says "no functional change" |
| #16935 | **Samsung Galaxy Z TriFold**, A830, Android 16, KGSL, Turnip 26.2.7 | SuperTuxKart with Vulkan ray queries: the GPU context was invalidated (`EDEADLK`) within a minute, twice | **Closed 19 Nov** by the reporter: "Actually latest main branch fixed my issue" |
| #16161 | AYN Odin 3, Linux, Mesa 26.2.0 and `main` | A translated Xbox 360 shader (SDOJ-Recomp, rexglue) fails to compile ("Unhandled ALU op: fmadz"), so the screen stays black | **Fixed 25 Nov** (!46588) |
| VPC typos | Every A8xx | Two typos in the 19 Nov cache rework; one "reported to hang every app on an Adreno 840" (Banners-Turnip) | **Fixed 20 Nov** (`901c006e`) |
| #16970 | AYANEO Pocket FIT Elite (A830), Android 16 KGSL, Turnip 27.0-devel, `TU_DEBUG=sysmem` | Detroit: Become Human runs out of memory while compiling shaders. The reporter blames an unused command-stream reservation | **Open** (22 Nov) |
| #16686 | AYN Odin 3, Linux msm, Mesa 26.2.0 | RPCS3's "shader interpreter" pipelines hang the GPU (CP translation fault) | **Open** (24 Oct) |
| #15853 | AYN Odin 3, ROCKNIX, Mesa 26.1.2 | Unleashed Recompiled: vertex "explosions" on the internal display, gone on an external one | **Open** (11 Jul) |
| !45973 | All A8xx phones with KGSL | 10:10:10:2 alpha reads slightly low: War Thunder terrain, RE3 specular | **Open** RFC; Qualcomm has an internal kernel fix ([02](02-the-fold-7-as-a-turnip-target.md#32-the-kgsl-alpha-bug-on-every-a8xx-phone)) |
| !44464 | 8 Elite phones (SnapAlloc) | Corrupted window output when Turnip cannot read buffer compression | **Open** MR; community builds carry fixes |

On the Adreno 840 (the next chip, A8xx gen 2), still open and worth watching because the A830 may share causes:
- #16460, a GPU hang with DirectX 12 titles under Winlator;
- #16832, DOOM Eternal slower with shader preambles;
- #17096 (2 Dec), a GPU fault in Jusant without `nopreamble`.

All three are **[doc]**.

### Issues in community trackers that touch the A830

- **Banana Native #34** "[Adreno 830] Ocarina of Time: preparation issues, missing graphics, low FPS and crashes (Turnip Gen8 V39)". Closed 9 November by a pull request (already in [fps notes](../fps/notes/ocarina-adreno830-driver-mesh.md)) **[doc]**.
- **MrPurple666 #31** "BotW shrine corruption on A750/A830 — only with occlusion queries active". It traces the fault to the occlusion-query and Z-mode interaction in Turnip **[report]**.

## 2. Measurements on the same chip

### Ocarina of Time (Switch 2), from the FPS research

Full table and sources in [fps notes](../fps/notes/ocarina-adreno830-driver-mesh.md), section B:

| Device | Scene | Driver | Result |
|---|---|---|---|
| AYN Odin 3 | Kokiri, standing | Qualcomm system `0x80320048` / Turnip v27.0.0-R3 | about 38 ms / 46 ms GPU; about 24.5 / 20.5 fps **[8E]** |
| POCO F7 Ultra | Kokiri, heaviest view | Qualcomm 891.14 / Turnip Gen8 V39 | 22.7–23.3 / 12.0–12.1 fps **[8E]** |
| POCO F7 Ultra | Kokiri, 22 Nov, after the runner's shuffle rewrite | Turnip Gen8 V39 (891.14 not rerun) | 19.4–20.8 fps, GPU 40.1–40.7 ms **[8E]** (*added 4 Dec 2026; chain D18.13*) |
| POCO F7 Ultra | Hyrule Field, grass high | Qualcomm 891.14 / Turnip Gen8 V39 | 25.6 / 22.5 fps **[8E]** |
| POCO F7 Ultra | Castle Town | Swap2-Turnip 0.1.0 → 0.1.1 (faster shuffles) | 10.3 → 12.6–13.1 fps **[8E]** |

Why Turnip is slower in this game, from the same notes:
- **register spilling** in Turnip's compiler, ir3, which keeps the costly shaders in 48 full registers;
- **one slow mesh program** (19.2 ms against 2.1 ms on Qualcomm);
- **one-at-a-time pipeline compiles**.

These explain the gap better than mesh shading does **[8E]**.

### Synthetic and other workloads

| Source | Device | Measurement |
|---|---|---|
| FauxVkDB speed scenes | A830 phones, against a February 2026 stock build | Gen8 V39 Patched "5% faster overall" (2160p HDR +121%, pipeline barriers −42%); R3 "68% slower overall" over three scenes **[8E]** |
| lfdevs README | REDMI K80 Pro (A830), PRoot container | glmark2 2,211; glmark2-es2 2,206; vkmark 1,153 **[8E]** |
| faux123 v1.2.10 notes | AYN Odin 3 and six other phones | 103 FauxVkTest checks unchanged from v1.2.9; five speed scenes within 1% **[8E]** |
| Banners-Turnip notes | Adreno 750 | A DirectX 12 demo from 378 to 1,422 fps (X11) and 588 to 3,449 fps (Wayland) once the KGSL zero-timeout wait was fixed **[other]** |
| airidosas252 | Adreno X2-90 laptop, 2560 × 1600, FSR 2.1 | Cyberpunk 2077 with ray-traced shadows: 3.5 fps (first RT patch) → 16.9 → about 19 fps (whole series). Quake II RTX ray queries 45 → 59 fps after an atomics fix **[other]** |
| Banana Native README | AYN Odin 3 | Turnip R3's emulated mesh path against Banana's own compute lowering: 46.2 against 46.45 ms (no real gain); R3 hung twice in Mario Kart World and ran 52.8 against 58.1 fps for Turnip v32 **[8E]** |

### On the owner's Fold 7

- **DirectX 12 probe, 2 Dec 2026**, Turnip Gen8 V30 through the Wrapper. Feature level 12_0 is real; tiled resources tier 2; shader model 6.6 without overrides; 64–128 wave lanes; no ray tracing or mesh shaders; 180 frames presented in 3.00 s **[F7]**. Read line by line in [02](02-the-fold-7-as-a-turnip-target.md#6-what-your-own-probe-says-about-turnip-on-this-phone).
- **No game frame rate on Turnip** has been recorded on this phone **[F7]**.

## 3. Not measured anywhere found

1. GTA V (Legacy or Enhanced) on any Turnip on an Adreno 830.
2. Turnip against Qualcomm's driver for power and heat on an A830. This repository's heat work measured only the system driver.
3. GameNative's default V30 against a current Turnip on any DirectX 12 game on an A830.
4. LRZ on against off (`nolrz`) on an A830 in any game.
5. Whether V30's 128-lane waves give wrong results in a real game. Banners' report is from compute tests ([03](03-community-builds.md#4-patches-that-differ-from-mesa-on-purpose)).
6. Whether SnapAlloc corruption appears in GameNative's own presentation path, or only in apps that hand Turnip Android window buffers directly.
7. Whether a Fold 7 shows " (raytracing disabled)" in a current Turnip's GPU name. The fuse is unread on this phone. *Corrected 3 Dec 2026 (chain D12.73):* partly answered. V30's source offers the A830's ray queries only if the kernel reports the fuse on, and otherwise, or if the query fails, ends the GPU name " (raytracing disabled)". The 2 Dec probe's name, `Adreno (TM) 830 ()`, lacks it **[F7]**, so the fuse most likely reads on **[inferred]**; a direct read is still open.
