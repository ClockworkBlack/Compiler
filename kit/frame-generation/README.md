# Frame generation for GTA V Enhanced on the Fold 7

## Our own generator (patch 0043, 10 Dec)

No Lossless Scaling needed: **Frame generation… › F7 frame generation 2x**, and **FG 60 profile** now uses it. How it works, its limits and its tests: [kit/f7fg](../f7fg/README.md). Built and tested on a desktop; not yet run on the phone.

## In the F7 app (patch 0042, from APK builds after 10 Dec)

GTA V's menu › **Try a GTA V set-up** › **Frame generation…**: Off, LSFG 2x (first try), LSFG 2x quality, LSFG 2x FIFO, LSFG 3x (needs More tests › Screen at 120 Hz), or the game's own FSR 3 (LSFG off; a blue pop-up shows the in-game steps). **FG 60 profile** in the same menu = Cool 30 plus LSFG 2x. Play, Cool 30 and Back to baseline switch it off. If LSFG cannot run, the app says why (not a Bionic container, Lossless Scaling not owned or not installed). Change it live in the game: Quick Menu (Back) › LSFG-VK.

Written 10 Dec 2026. Read on the phone: result first, then each option, then the test steps. Labels: [doc] read in source or documentation, [inferred] our reasoning, [lead] unchecked, [other] another device, [F7] this phone's own logs.

## Result

- **Yes, there are three ways to try it, and none has run on this phone.** None is ruled out. A fourth (Qualcomm's own frame generation) is not available to us.
- **It will not fix the current problem.** The last Enhanced run held 16 to 21 fps at heat level 3 (STATE, GX62, GX63). Every frame generator needs a steady rendered base first: Lossless Scaling's own notes set 30 fps as the minimum and prefer 40 [vendor, in FPS 05 section 5]. It also costs GPU time and holds the picture back about one game frame [other: AYN Thor, Adreno 740, 1.75 to 2.5 ms a frame at 2x]. On a phone that is already hot, that is more heat, not less. So: a displayed 60 on top of a held 30, never a way to reach 30.
- **Best first try: GameNative's own LSFG-VK** (Quick Menu, no extra app). Second: the game's built-in FSR 3 frame generation. Third (a lead only): the LSFG-Android overlay app.
- Our standing rule stays: frame generation off while proving a floor (chain C7.5, C17.7, S16.8). Try it only once a capped 30 holds (open item in STATE, GTA V Enhanced row).

## Per option

| Option | Status | What it needs | Why |
|---|---|---|---|
| In-game **FSR 3 frame generation** (Enhanced's Graphics menu) | **Untested** | A DX12 path that Turnip V30 and VKD3D-Proton 3.1 already pass in the probe (12_0, SM 6.6); nothing extra to install | See section A |
| **GameNative LSFG-VK** (Lossless Scaling's generator, as a Vulkan layer) | **Untested here; on other phones it is the shipped feature** | Bionic container, your own Lossless Scaling in your Steam library (Steam app 993090, paid), Adreno 6xx or newer per GameNative | See section B |
| **LSFG-Android** overlay app (screen capture, works on any app) | **Lead, untested** | Your own `Lossless.dll`, screen-capture permission, an overlay | See section D |
| GameNative **upscalers** (FSR 1, Gamescope FSR/NIS/SGSR, in-game upscaler) | Not frame generation; **works as a render-cost lever** | Settings only | See section B, last bullet |
| Banana Native's frame generation | **Not for GTA V** | It runs inside Banana Native's own Vulkan path | Section D |
| Qualcomm AFME / Samsung | **Ruled out for us** (no public hook) | App code has to call it | Section D |

## A. The game's own FSR 3 frame generation

- **It exists.** The Enhanced settings re-read lists Frame Scaling (Sampling, FSR 1, FSR 3.1, DLSS 4) and frame generation (DLSS, DLSS Multi-Frame, FSR), "added in the August 12, 2025 update" [report: PC Gaming Wiki, https://www.pcgamingwiki.com/wiki/Grand_Theft_Auto_V_Enhanced, as recorded in `research/fps/notes/gap-gtav-enhanced.md`, claim 31]. A Windows user reported 132 fps average with "Frame Generator AMD FSR 3" and DLSS upscaling on an RTX 3050 [other: https://howmanyfps.com/benchmarks/grand-theft-auto-v-enhanced/6a6f7c020c74b5a7403b42f2]. I could not open Rockstar's own patch notes or Steam's page from this container (hosts not allowed), so the exact menu wording is unconfirmed on the phone.
- **What AMD's SDK asks of the GPU and the DirectX 12 layer** [doc: FidelityFX SDK, `Kits/FidelityFX/docs/techniques/frame-interpolation.md` and `frame-interpolation-swap-chain.md`, checked out 10 Dec 2026, https://github.com/GPUOpen-LibrariesAndSDKs/FidelityFX-SDK]:
  - shaders `CS_6_2`, and `CS_6_6` on hardware with 64-wide waves;
  - typed UAV loads and `R16G16B16A16_UNORM`;
  - a replacement swap chain that runs two CPU worker threads (one partly spinning to time the presents), an optional **asynchronous compute queue**, and an **asynchronous present queue** for UI composition and presenting;
  - FSR 4's frame generation needs an RX 9000 card, and the SDK falls back to 3.1.7 elsewhere, so GTA V's "FSR 3" is the 3.1 path [doc].
- **What VKD3D-Proton does about it** [doc: vkd3d-proton source, commit `5ac07816`, 21 Aug 2024, in v2.14]. Its code comment: lower-priority queues submit command buffers one by one, "relevant for FSR3 frame generation on drivers that only support one graphics queue, since UI composition and presentation are submitted mid-frame without any explicit synchronization between the two graphics queues". Turnip exposes exactly one graphics queue family with one queue [doc: Mesa `tu_device.cc`, main, 10 Dec 2026: `queueCount = 1`], so this code is the path we would use. GameNative's VKD3D 3.1 is newer than v2.14 [inferred: 3.0 is Nov 2025].
- **Known reports.**
  - vkd3d-proton issue #3510 (21 Nov 2026, Linux desktop, RX 9070 XT, Proton experimental, vkd3d-proton 3.2.0): after about nine hours, GPU timeout and `VK_ERROR_DEVICE_LOST` in one mission, **only with frame generation on** [report: https://github.com/HansKristian-Work/vkd3d-proton/issues/3510]. Open when read.
  - vkd3d-proton keeps a workaround that forces retained GPU references for resources named `FSR3UPSCALER...` (commit `8ee768ac`, Aug 2025, hangs seen in other games) [doc].
  - I found no report of this game's FSR 3 frame generation on GameNative, Winlator, Steam Deck or any Adreno phone. [lead] A ProtonDB snippet linking FSR and VSync to start-up crashes on Steam Deck is noted in `gap-gtav-enhanced.md` and was not opened.
- **Unknowns for the Fold 7** (all [inferred]): whether the game offers the option when the GPU is reported as an Adreno; whether Turnip V30's 128-wide waves take FSR's `CS_6_6` path and give wrong results (chain L15.14, report test 8 tries 64-wide); whether the async compute queue helps or only competes on a one-queue GPU.
- **Cost.** Interpolation runs inside the game, so GameNative's counter counts the generated frames and the late-frame test measures the wrong thing. Read the game's own rendered rate instead (chain D7.10, L7.7).

## B. GameNative's LSFG-VK

- **What it is** [doc: GameNative master, read 10 Dec 2026, `LsfgVkManager.kt`]: an implicit Vulkan layer hooked into `vkQueuePresentKHR` inside the container's Vulkan driver, running Lossless Scaling's LSFG 3.1 on the game's real swapchain. No overlay, no screen capture. It reads the user's `Lossless.dll` from the Steam copy of Lossless Scaling (app 993090); no DLL is in the app or in our repository.
- **Where.** Edit container › Graphics: **Enable LSFG-VK frame generation** (offered only in a Bionic container; shows "Tap to install" if the DLL is missing, "not in your Steam library" if you do not own it). In a running game: Quick Menu (Back) › **LSFG-VK** tab: **Frame multiplier** (2x, 3x, 4x), **Flow scale** (lower is steadier, higher is smoother but can artifact), **Performance mode**, **Present mode** (Mailbox recommended; FIFO only if cap times multiplier equals the refresh rate), **Backend** (Legacy layer, Native renderer, and a Gamescope one) [doc, strings in master]. On 1.4.2-prerelease the Graphics tab groups these under a "Frame Generation" section (chain D16.49). **Which of these the F7 app (base `c1dc119`) has is not read yet**; check the menu before the steps below.
- **Frame cap.** Since PR #2484 (v1.4.1) the cap stays on with LSFG: the FPS limiter "caps the base rate", so a 30 cap at 2x shows 60 on a 120 Hz panel [doc, string `performance_hud_fps_limiter_lsfg_base`; FPS 05].
- **Stated support.** "Only known to work on Adreno 6xx and above" [doc, GameNative string]. No cost or delay figure exists for an Adreno 830 (chain D7.10).
- **Not frame generation, but lowers the render cost:** Gamescope's Scaling Filter (FSR, NIS, SGSR) under Display Server Gamescope; Screen Effects FSR 1.0 on X11. The prerelease adds an In-Game Upscaler (FSR 3.1, SGSR 2, FSR 4.1) that replaces a game's own DLSS/FSR calls; it is not in 1.4.1 and not in our base (chain D16.49) [doc].
- **Risk:** the layer is loaded into the game's Vulkan device; its failed start has killed Gamescope before, so GameNative disables it in Gamescope sessions for the Legacy backend (code comment in `LsfgVkManager.kt`) [doc]. Use the Backend that matches the container's Display Server.

## C. Licence limits (lsfg-vk)

Source for all of this: chain D18.48 and `research/13-banana-native/design-patterns-and-engines/06-licensing-and-legal.md` section 1 (read 3 Dec 2026). I could not reopen lsfg-vk.dev from this container, so the 27 Aug 2026 terms are second-hand [doc, not re-read]. General information, not legal advice.

- lsfg-vk was MIT for v1 (to v1.0.0), GPL-3.0-or-later from the v2 rewrite (17 Nov 2025), and since 27 Aug 2026 is **CC BY-NC-ND 4.0** at lsfg-vk.dev ("prohibits any and all derivatives"). The old code is archived.
- **We may:** use GameNative or Banana Native as shipped, with your own Lossless Scaling; document menu paths; run it for tests. GameNative's copy is GPL-3.0-or-later (its LSFG files carry Eden's and lsfg-vk 2025 GPL notices; the repo is GPL-3.0), and a GPL grant already made stays [inferred].
- **We may not:** copy, port, patch in or adapt any code from today's lsfg-vk (new releases, `lsfg-vk.dev`) into a GameNative or Banana Native F7 build. That is a derivative, and a GPL APK cannot carry ND code. Also: never ship `Lossless.dll`, Lossless Scaling's shaders or any file from its Steam folder; no game files either.
- **Safe for F7 patches:** edits to GameNative's own Kotlin (menu defaults, logging, a switch) that call the layer as it ships; one-line config changes. Keep each patch's header honest about this (the licence checklist in report 06).
- LSFG-Android (FrankBarretta) is MIT at the root and in its `lsfg-vk-android/` folder, but its app subtree forbids Play Store and commercial use [doc: report 13 design-patterns 05]. Its MIT lsfg-vk copy dates from the v1 era [inferred]. Read its licence files before taking anything from it.

## D. Android-side options

- **LSFG-Android** [doc: https://github.com/FrankBarretta/LSFG-Android README, 10 Dec 2026]: Android 12+ blocks loading code into another app, so it cannot hook a swapchain; it runs frame generation on a **MediaProjection screen capture** and draws the result in an overlay (Shizuku or root only for timing metrics). It is a separate app, so **it can sit over GameNative's window, Wine or not**. Releases 0.1.0 to 0.1.2 (Apr to May 2026). Costs: a capture copy per frame, the overlay's latency, more GPU and heat, and capture at the panel's rate. Needs your own legal `Lossless.dll`. Status: [lead], untested here.
- **Banana Native frame generation**: LSFG ported from Eden (GPL), inside its own renderer: Settings › Display › Frame generation. It only acts on games Banana Native runs, so it cannot wrap a Wine window (chain D18.21, D18.25, D4.21: no Android app can inject a layer into another).
- **Qualcomm AFME and SGSR**: AFME 2.1 frame generation sits in Qualcomm's 8 Elite brief; **only SGSR has a public release** (chain D11.44, S11.3: not available). Qualcomm's Snapdragon Game Toolkit lists SGSR 2 and an AFME sample as code a game links in [report: Qualcomm developer samples page, via search 10 Dec, page not opened]. A September 2026 "Adreno Neural Fusion" announcement is for newer chips and engines [report, not opened]. None is a system switch that touches a Wine window [inferred]. GameNative's in-game upscaler can already run SGSR 2 on the game's own call, but only in the prerelease.
- **Samsung (Game Booster, One UI)**: I found nothing public that adds frame interpolation to another app. [lead] Check Settings › Advanced features › Game Booster when the phone is next in hand; no claim made.

## Phone test steps

Common rules for both: start cool (`f7 heat check`), thermal status 0, unplugged, FPS limiter at 30, VSync off, 1280x720 (STATE decisions). Run the no-generation baseline first, same place, same ten minutes. One change per run. Stop if heat level reaches 2 or the rendered rate under the cap falls below 25.

**Test 1 [doc for the menus, [inferred] for the expectations]: GameNative LSFG-VK x2 on the held 30.**
1. Only once the baseline holds 30 for 10 minutes. Home screen › GameNative › GTA V Enhanced › the game's menu › Edit container › Graphics: look for **Enable LSFG-VK frame generation**. If it says not supported, the container is not Bionic; stop. If "not in your Steam library", the account has no Lossless Scaling; stop (do not use other sources for the DLL).
2. If it says "Tap to install", tap it and let GameNative download Lossless Scaling from Steam; it will take the DLL itself.
3. Switch it on. Start the game. Press Back for the Quick Menu › LSFG-VK: Frame multiplier 2x, Flow scale at the lowest step, Performance mode on, Present mode Mailbox.
4. Check the limiter at 30: the Quick Menu's HUD note should read "Caps the base rate". Play 10 minutes in the same place.
5. Then game menu › **Export last run metrics**. Read the game's rendered rate, not the HUD's shown rate (the HUD counts generated frames: expect about 60 shown for 30 rendered). Note heat level, battery temperature and any "Found no drivers" or layer error in the log.
6. Expected: 60 shown, 30 rendered if the base still held; likely the base slips to 20 to 27 and heat rises sooner [inferred from the Thor costs]. Pass: rendered 30 with at most 1% late frames per minute from minute 2.

**Test 2 [inferred]: the game's FSR 3 frame generation, for compatibility only.**
1. LSFG off. In game: Settings › Graphics, find Frame Generation (wording unconfirmed). Set it to the FSR option, Frame Scaling to Sampling at first.
2. Play 5 minutes at the same place. Note: does the option exist, does the game start, any `DEVICE_LOST` or crash (issue #3510's mode), rendered rate against the baseline.
3. Container variable for evidence: Edit container › Environment › **+**, `VKD3D_DEBUG=warn` for one run only, then remove it; look for "FSR3UPSCALER" or queue warnings in the log [inferred].
4. Do not combine with LSFG: two interpolators stack their delay.

**Do not** try the LSFG-Android overlay until Test 1 shows what the layer costs; if the layer fails to load under Wine, the overlay is the fallback [lead].

## What to file once a test runs

Add a D line (the run) to chain link 17 or 7, set S16.8 to untested/in use or ruled out, add a row in the chain-inbox, and update the STATE.md GTA V Enhanced row. The F7 patch list (0022 to 0024's frame cap and tests menu) would be the place to add an LSFG switch later.
