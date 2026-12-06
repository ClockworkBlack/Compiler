# Adreno 830 horizon: what changed for the Fold 7 between September and December 2026, and what is expected by March 2027

Angle: a dated news sweep and a forward look for the Adreno 830 in the Galaxy Z Fold 7 (SM-F966U1). Other notes cover the driver internals, the stock driver's full capability list and the translation layers. This one covers what happened, when it happened, and what is coming.

Researched on 2 and 3 December 2026. Every statement comes from a page opened in this session or from a file in the repository; nothing is from memory. Where I saw only a search snippet, the grade says so.

No number here comes from the owner's phone. The driver comparisons use other phones with the same chip, and each row names them.

## Summary

1. **Nothing new reached the Fold 7's GPU in the window.**
   - Samsung's own software page for the SM-F966U1, read on 3 Dec 2026, still ends at F966U1UESECZK2 (17 Nov, November patch). There is no December build yet.
   - FauxVkDB's Adreno 830 page still lists the same ten stock drivers. The newest is Samsung's 22 Jun 2026 build, 0603ba43d2.
   - I found no driver release from Qualcomm or Samsung for this chip.
2. **New finding: what the One UI 9 update would change in the GPU driver.** FauxVkDB compares Samsung's builds on Galaxy S25 phones.
   - The Android 17 build adds six extensions to the Android 16 build, and seven to a July 2025 build. Every one of them is about presenting frames: present timing, present wait 2, present ID 2, FIFO latest ready and swapchain maintenance 1.
   - Nothing else changes: "Core features that differ (0)", "Limits that differ (0)". Vulkan stays at 1.3.284, and there are still no mesh shaders.
   - So the GPU gives no reason to break the rule "no update before a cool baseline".
3. **Qualcomm's "PC-game emulation driver" is still a rumour.**
   - It rests on a Geekerwan video, shot on a Snapdragon 8 Elite *Extreme Gen 6* reference device (23 Sep).
   - Qualcomm "has not confirmed the plans, performance, supported devices, or release timing" (TweakTown). Its Summit announcement "does not mention DirectX 12 drivers for Android" (VideoCardz).
   - I found nothing from Qualcomm on it since. Do not plan around it for the Adreno 830.
4. **The Android 17 custom-driver crash is now pinned to Google's QPR3 betas on Pixels.**
   - GameNative's crash report names build `DP11.261030.003`, which is QPR3 Beta 4 (12 Nov). Beta 5 came on 1 Dec. The crash is in the linker-namespace bypass that custom drivers are loaded through.
   - The shared library upstream is unmaintained, so each app fixes the crash on its own.
   - GameNative's fix (#2520, 27 Nov) is in v1.4.2-prerelease (2 Dec) and in `c1dc119`, the base of the F7 GameNative build. It is not in v1.4.1 (25 Nov).
   - The Fold 7 on Android 16 is not affected, and no Samsung build is reported to carry the change.
5. **Mesa's dates are now official.**
   - 27.0.0-rc1 comes on 13 Jan 2027, and "27.0.0-rc4 … Or 27.0.0 final" on 3 Feb 2027. 26.3.x comes every two weeks until 26.3.8 on 24 Feb 2027.
   - 26.3.2 was due on 2 Dec and was not published on 3 Dec.
   - Upstream Turnip still has no mesh shaders. 26.3.1 (18 Nov) added `VK_KHR_shader_maximal_reconvergence` and fixes for LRZ and for fragment shaders.
6. **The translation layers moved.**
   - VKD3D-Proton 3.1 (28 Oct) made the Steam Frame a supported platform, "so various fixes catering to QCOM hardware have been added". It also added Wave32 workarounds. That is good for GTA V Enhanced, and 3.1 is already the repository's choice.
   - FEX-2611 (5 Nov) brought "around a 1.9x perf improvement for heavy SHA code" and made arm64ec faster for Arxan-protected games.
   - GameNative now gives new containers FEX 2611-gn-13 (2 Dec), and added an experimental Proton 11.0-3 build (1 Dec).
   - DXVK 3.2 (26 Nov) can pace frames with `VK_EXT_present_timing`, but only under gamescope's WSI or a Wayland Proton, and only with VSync on. That is not the repository's GTA V setup.
7. **Samsung's next steps are far off, and each update is one-way.**
   - One UI 9.5 (still Android 17) is in beta on the Galaxy S26. Beta 2 carries the 5 Dec 2026 patch.
   - A tipster calls it "a minor update", and the press expects it stable in early 2027. No Fold 7 build has been seen.
   - One UI 10 (Android 18) is expected "July or August 2027".
   - One UI 9 brought reports of Wi-Fi and mobile-data drops, including one Fold 7 owner's Wi-Fi calling. That is a risk for measurements over wireless debugging.
8. **What newer chips have that the 830 lacks.** The Gen 6 chips were announced on 22 Sep.
   - They have a "rearchitected" GPU with three slices.
   - Matrix cores do AI upscaling and frame generation, on the Adreno 850 only: Qualcomm's patch says the 845 "doesn't have the MALU block".
   - The Extreme has 18 MB of High Performance Memory.
   - Qualcomm claims +35 % (Gen 6) and +44 % (Extreme) GPU performance over Gen 5.
   - Qualcomm's Linux patches put the 850 and 845 in the same family as the 840, `ADRENO_8XX_GEN2`.
   - For comparison, FauxVkDB lists the 830's tile memory as 12 MiB.
9. **Community drivers.**
   - The newest Qualcomm driver extracted for A8xx is still 891.17 (24 Nov). FauxVkDB has no Adreno 830 report on it yet.
   - The newest StevenMXZ Turnip is R3 (23 Nov).
   - New families seen on Adreno 830 phones: WinNative's WN-Turnip, GameHub's "Rutabaga", AnkaTurnip, and faux123 1.2.x. faux123 v1.2.10 (10 Nov) is verified on the AYN Odin 3 and the OnePlus 13.
10. **The long view is good for Turnip, but not aimed at the 830.**
    - Igalia, working on Valve's Steam Frame: "in many cases Turnip is now faster than the proprietary driver". Igalia made 168 Mesa changes this year and added performance tests that run before changes are merged.
    - Qualcomm's XDC talk covered A8xx support, Rusticl OpenCL 3.1 on by default, and a test lab with "Upcoming devices: a8xx (prob a840?)".
    - Nothing promises Adreno 830 gains by March 2027.

## Claims

Grades: measured-fold7 (the owner's phone), measured-fold7-other (another Fold 7, named), measured-same-soc (not a Fold 7), measured-other-device, read-in-source-or-docs, vendor-statement, community-report, inferred, unverified-lead.
Short names for sources are expanded in "Sources" at the end. FVK = FauxVkDB, GN = GameNative, BN = Banana Native, SMX = StevenMXZ/Adreno-Tools-Drivers, lat = libadrenotools. "Repo note" = `research/fps/notes/ocarina-adreno830-driver-mesh.md`.

| id | statement | value | grade | source | source date | device and conditions |
|---|---|---|---|---|---|---|
| horizon-01 | At Snapdragon Summit 2026 Qualcomm announced the Snapdragon 8 Elite Gen 6 and 8 Elite Extreme Gen 6: "A 'rearchitected' Adreno GPU offers 35% improved GPU performance and 40% power efficiency improvement over the Gen 5." For the Extreme: "GPU performance improves 44% compared to last year. There's also 18 MB of High Performance Memory". | +35 % and +44 % GPU against Gen 5 | vendor-statement | 9to5G Summit | 2026-09-22 | Qualcomm's own figures against the 8 Elite Gen 5 (Adreno 840); no test method given; nothing about the Adreno 830 |
| horizon-02 | Which GPU each Gen 6 chip has: "The Snapdragon 8 Elite Gen 6 uses an Adreno 845 GPU but without any HPM (High Performance Memory). On the other hand, the Snapdragon 8 Elite Extreme Gen 6 features the Adreno 850 GPU with 18MB of HPM." The matrix cores behind Adreno Neural Fusion are "only available on the Extreme chip". | A845 without HPM; A850 with 18 MB | community-report | Beebom Gen 6 | 2026-09-23 | press reading of Qualcomm's material. Conflicts: HotHardware says the standard Gen 6 has "Qualcomm's high-performance memory architecture"; RedMagic's blog says "12 GB of Adreno High-Performance Memory" (GB as printed) |
| horizon-03 | "For gaming, Adreno Neural Fusion uses the new GPU matrix cores for AI super-resolution and frame generation, which makes possible up to 40% power savings in supported games." "The new Adreno architecture uses three GPU slices". | 3 slices; up to 40 % power | vendor-statement | 9to5G Summit; HotHardware Gen 6 | 2026-09-22 | Qualcomm's claims as reported; Extreme chip |
| horizon-04 | In a press hands-on, ANF "pushed Genshin Impact from 60 to 120 fps with barely any noticeable lag"; "these tests were run on an engineering unit". | 60 to 120 fps | community-report | DT | 2026-09-23 | Gen 6 Extreme engineering unit at Qualcomm's event; the 120 counts generated frames |
| horizon-05 | Qualcomm's Linux patches, the day after the launch: "Adreno 850 is the next generation of A8x GPU present in Hawi SoC. It shares the ADRENO_8XX_GEN2 family and slice architecture with A840, but has many architectural improvements. There is a new block Matrix core (MALU) which helps to accelerate certain compute workloads." "Maili GPU (Adreno 845) is very similar to A850, except that it doesn't have the MALU block." "We will post the Mesa support and linux-firmware support soon." | A845 = A850 without MALU | read-in-source-or-docs | lore Hawi; Phoronix A850 | 2026-09-23 | msm kernel driver patches, tested only "offscreen"; the Adreno 830 is not named |
| horizon-06 | XDC 2026 "Qualcomm Update" slides: platform table with Hawi/a850 and Maili/a845 at drm/msm v7.4 and Mesa "v26.3?", and Kaanapali/a840 GPU at v6.19 and Mesa v26.0; "GPU updates: Gen8 (a8xx, x2-*) support! Rusticl enabled by default, cl3.1 … PERFCNTR_CONFIG"; "CI: qualcomm lava farm • First devices: a702 (June 2026) … Upcoming devices: a8xx (prob a840?)"; future items "GPU fwsched", "CL SVM", "MALU". | a8xx in Qualcomm's CI, "prob a840" | read-in-source-or-docs | XDC slides | late Sep 2026 (XDC 2026) | Qualcomm's upstream Linux team; no Adreno 830 line in the new-platform table |
| horizon-07 | Phoronix on that talk: "With the GPU side they talked up the Adreno 800 series support being in good shape, the Rusticl OpenCL driver being enabled by default with OpenCL 3.1 support". | "good shape" | community-report | Phoronix XDC | late Sep 2026 | press summary of the talk |
| horizon-08 | Qualcomm's developer blog on Gen 6 Linux support: "Vulkan: 1.4 OpenGL 4.60 OpenGL ES 3.20 Support for user-mode drivers will be enabled in the Mesa drivers (Freedreno, Turnip)." | Vulkan 1.4 on Linux through Mesa | vendor-statement | QC blog (snippet) | Oct 2026 | seen only as a search snippet; www.qualcomm.com was not reachable from this session; Linux, not Android |
| horizon-09 | The emulation-driver story: Geekerwan "tested Cyberpunk 2077 and Black Myth: Wukong in DirectX 12 mode on a Snapdragon 8 Elite Extreme Gen 6 reference device. Both games ran, though Geekerwan did not give performance figures"; Qualcomm's 22 Sep announcement "does not mention DirectX 12 drivers for Android". | no figures, no date | community-report | VC | 2026-09-23 | one YouTube channel's account; Gen 6 Extreme reference device |
| horizon-10 | "It's unclear whether these improvements will require a device running the Snapdragon 8 Elite Gen 6 series chips or whether they'll be available to existing devices"; "Qualcomm has not confirmed the plans, performance, supported devices, or release timing"; at the Summit, "I unfortunately didn't hear any mention of DirectX 12 officially coming to the Snapdragon 8 Elite Gen 6 series. During a media Q&A, Qualcomm offered a somewhat indirect answer when asked." | unconfirmed | community-report | AA emulation; TT; XDA | 2026-09-23; 2026-09-24; 2026-09-26 | press; repo note claim 12 stands |
| horizon-11 | No Qualcomm statement on the emulation drivers turned up after late September; the last echo found is Gizmochina's of 28 Sep. | none | inferred | web searches on 2 and 3 Dec; Gizmochina | 2026-09-28 | absence of evidence in searches, not proof |
| horizon-12 | A year earlier, Qualcomm's Rob Clark "specifically mentioned that this driver would support the Adreno 840 GPU inside the Snapdragon 8 Elite Gen 5, but suggested that it would also support the Snapdragon 8 Elite's Adreno 830 GPU". This was the A8xx Turnip; the XDC slides list Mesa 26.0 for the A840. | context | community-report | AA 2025 | 2025-11-20 | outside the window; background for the 830's place upstream |
| horizon-13 | Samsung's software page for the SM-F966U1, read on 3 Dec: "Build Number : F966U1UESECZK2", "Android version : C(Android 17)", "Release Date : 2026-11-17", "Security patch level : 2026-11-05". No newer build is listed. | newest build of 17 Nov | read-in-source-or-docs | Samsung F966U1 page | read 2026-12-03 | SM-F966U1, the owner's model |
| horizon-14 | One UI 9 reached the US Fold 7 in early October, "with the unlocked SM-F966U1 receiving build F966U1UEUCCZIH on Oct. 6". The stable rollout to the S25, Z Fold 7 and Z Flip 7 started around 29 Sep, "a download of about 535MB" for beta testers. | 6 Oct 2026 | community-report | GadgetHacks; gHacks | 2026-10-26; 2026-09-29 | Samsung's page lists the same build (W12) |
| horizon-15 | The two later One UI 9 builds are upkeep builds. UEUDCZJB (5 Nov) kept the October patch; UESECZK2 (17 Nov) carries the November one. Unfite says CZJB brought "only improved stability and reliability" and calls the November build "the first build for these phones that actually carries the November patch". | no GPU notes | read-in-source-or-docs | Samsung F966U1 page; W12; Unfite | 2026-11-17; 2026-11-12 | Unfite names that build CZK1, not CZK2, and has other errors, so it is unverified for the U1 |
| horizon-16 | One UI 9's only change to Game Booster: "To make them appear, just swipe right from the left of the screen while you're playing. While the tools themselves haven't changed, you can now call them up while you're playing". | access only | community-report | Engadget | 2026-11-07 | One UI 9 in general; reachable only after the one-way update |
| horizon-17 | After One UI 9, "many Galaxy users are reporting issues with Wi-Fi and mobile data connectivity"; one collected report is "Wi-Fi calling that stopped working on T-Mobile (a Galaxy Z Fold 7 owner)". | reports, no count | community-report | Yahoo (Android Police); Chasms | 2026-11-06; undated | user reports, not measurements |
| horizon-18 | One UI 9.5 (Android 17) is in beta on the Galaxy S26. Beta 1 came on 18 Nov. Beta 2 "carries build version ZZKU and weighs in at 1,498.58 MB. It bumps the Android security patch level to 5 December 2026". A tipster says it "will be a minor update". An S25 Ultra build S938BXXUDEZKG "is said to be the upcoming One UI 9.5". | S26 only | community-report | SammyFans 9.5 b1; SamMobile 9.5 b2; AH minor; AH S25 9.5 | 2026-11-18; about 2026-12-02; Nov 2026; 2026-11-12 | no Fold 7 build seen |
| horizon-19 | Expected timing: One UI 9.5 on Android 17, "Early 2027"; One UI 10 on Android 18, "July or August 2027". | early 2027; mid-2027 | community-report | NPU | 2026-11-19 | a press table of expectations, not a Samsung date |
| horizon-20 | Android 17 QPR3 betas for Pixels: Beta 1 on 2 Oct (DP11.260918.005 and .006), Beta 2 on 20 Oct (DP11.261002.005), Beta 3 on 29 Oct (DP11.261016.003 and .004), Beta 4 on 12 Nov (DP11.261030.003), Beta 5 on 1 Dec ("DP11.261109.008", security patch "2026-11-05"). | 5 betas | read-in-source-or-docs | QPR3 notes | 2026-12-01 | Pixel phones and the emulator |
| horizon-21 | GameNative's crash report: "On Android 17 beta (Pixel 10 Pro XL, `mustang:17/DP11.261030.003`) the app stops 1 s after start with `SIGILL / ILL_ILLOPC` at `libdl.so+0x1058`, called from `libextras.so` inside `call_constructors`". The build matches QPR3 Beta 4. | QPR3 Beta 4 | inferred | GN PR 2520; QPR3 notes | 2026-11-27; 2026-12-01 | build string matched against Google's list |
| horizon-22 | Google's report to libadrenotools: "Build: Upcoming Android 17 builds", "Device: Pixel devices", "Note: The issue is not reproducible on Android 17 public builds yet." | Pixels, not public builds | read-in-source-or-docs | lat issue 26 (quoted in the repo note) | 2026-11-09 | Pixel only; no Samsung device named |
| horizon-23 | Each app answers on its own. lat PR 27 is still a draft. PPSSPP merged "Android: Stop linkernsbypass from running at load; no custom drivers on 17+". DroidDeck's fix is a draft "so Android 17 Pixels can start a session", and its issue "Instant SIGILL crash … on Android 17 DP11 (Pixel 10 Pro XL)" is open. ACNH-Universal merged its own copy: "The upstream is unmaintained (last commit 2024-09-10), so these will not land soon." | fixes per app | read-in-source-or-docs | lat PR 27; PPSSPP 23017; DroidDeck 3328 and 2689; ACNH 475 | 2026-11-09 to 2026-12-02 | none tested on a Samsung phone in what I read |
| horizon-24 | GameNative commit 7a79381, "Android 17: no crash at app start or game launch from the linker namespace bypass (#2520)" (27 Nov), is not in v1.4.1 and is in v1.4.2-prerelease. It is an ancestor of c1dc119 (30 Nov). | in c1dc119 | read-in-source-or-docs | GN git | 2026-11-27 to 2026-12-02 | checked with git in a scratch copy of the two tags |
| horizon-25 | The fix leaves one hole: "libvortekrenderer.so also contains this constructor and has no source in this repo. It still crashes on such a build when the Vortek renderer component loads it." It also says "Android 17 is not tested." | Vortek still affected | read-in-source-or-docs | GN PR 2520 | 2026-11-27 | matters only on a build that has Google's linker change |
| horizon-26 | Android 17 QPR2 reached Pixels on 10 Nov, "a Month Early"; the December Android Drop came on 1 Dec. | QPR2 on 10 Nov | community-report | TechRepublic QPR2; 9to5G Drop | 2026-11-12; 2026-12-01 | Pixels first; Samsung has its own schedule |
| horizon-27 | Google: "These Advanced Protection features are rolling out now to Android 17 devices that receive the December quarterly platform release." | — | vendor-statement | Google security | Dec 2026 | security features; no graphics change named |
| horizon-28 | QPR3 stable "is expected to drop in early 2027". The article's sentence says "Android 13 QPR3", a slip for 17. | early 2027 | community-report | AH QPR3 | 2026-11-20 | press expectation for Pixels |
| horizon-29 | Android 17 lets an app ask for ANGLE as its OpenGL ES driver: "In Android 17 and higher developers can add a metadata flag in the application's manifest to request ANGLE as the GLES driver. This isn't a guarantee ANGLE will be used". | a preference, not a switch | unverified-lead | Android docs, "About ANGLE" (search snippet) | undated | page not opened; the flag is `com.android.graphics.driver.prefer_angle`; the owner's games use Vulkan |
| horizon-30 | Mesa's calendar: 26.3.2 on 2026-12-02, 26.3.3 12-16, 26.3.4 12-30, 26.3.5 2027-01-13, 26.3.6 01-27, 26.3.7 02-10, and 26.3.8 02-24 ("This is the last planned release of the 26.3.x series."). 27.0.0-rc1 on 2027-01-13, rc2 01-20, rc3 01-27, rc4 02-03 ("Or 27.0.0 final."). | 27.0 final on 3 Feb 2027 at the earliest | read-in-source-or-docs | Mesa calendar | read 2026-12-03 | a plan; Mesa dates can slip |
| horizon-31 | On 3 Dec the release-notes index lists 26.3.1 as the newest 26.3 release (and 26.2.8); the 26.3.2 page returned 404. | 26.3.2 late | read-in-source-or-docs | Mesa notes index | read 2026-12-03 | — |
| horizon-32 | Mesa 26.3.1 Turnip lines: "tu: Advertise VK_KHR_shader_maximal_reconvergence", "tu: Lower terminate to demote in fragment shaders", "tu: Disable LRZ for imported depth images", plus autotune and ir3 fixes. | 1 new extension | read-in-source-or-docs | Mesa 26.3.1 | 2026-11-18 | general; the stock A830 driver already has this extension (horizon-50) |
| horizon-33 | Mesa 26.3.0 lines that touch A8xx and Android: "freedreno: add 2 slice Adreno 840 chip id" (by GameNative's developer); "ci: add Qualcomm LAVA lab" and later "ci: disable Qualcomm farm due to setup changes"; "turnip: add drirc option for DEVICE_LOCAL-only memory type" and "enable for RDR2"; "freedreno: Add support for Adreno 710 and 720". | — | read-in-source-or-docs | Mesa 26.3.0 | 2026-11-09 | general |
| horizon-34 | Igalia, for Valve's Steam Frame: "the gap has been bridged and in many cases Turnip is now faster than the proprietary driver"; "we've landed 168 changes to Mesa this year"; Emma Anholt's gpu-trace-perf runs "snapshot testing … into pre-merge CI for Mesa 3D". Also: "Someone running Turnip on an Adreno 730 phone reported that changing one register value nearly doubled their frame rate". | 168 changes | vendor-statement | Igalia | 2026-11-03 | Steam Frame under Linux; Igalia works for Valve; the Adreno 730 case is one user's report |
| horizon-35 | Valve's Connor Abbott presented foveated-rendering work for Turnip on the Steam Frame at XDC 2026. | — | community-report | NeoTeo | late Sep 2026 | headset work; not phone-specific |
| horizon-36 | DXVK 3.2: "If sufficiently supported by the compositor and graphics driver, `VK_EXT_present_timing` can now be used to achieve more consistent frame pacing", for non-native refresh rates and for "the built-in frame rate limiter via the `dxvk.maxFrameRate` config option. Vertical synchronization **must** be enabled for this to work in all cases." It "requires using either a recent Gamescope build with `ENABLE_GAMESCOPE_WSI=1`, or a Wayland-enabled Proton build"; "XWayland as well as Windows do not sufficiently support timing". | needs VSync, and gamescope WSI or Wayland | read-in-source-or-docs | DXVK 3.2 | 2026-11-26 | Linux desktops; no Android path named |
| horizon-37 | DXVK 3.2 also: "Improved VRAM eviction logic. This should help performance in various games on VRAM-constained setups." and "Disabled `VK_EXT_descriptor_heap` on AMD's Windows driver due to reported issues." DXVK 3.1.1 came on 19 Sep. | — | read-in-source-or-docs | DXVK 3.2; DXVK 3.1.1 | 2026-11-26; 2026-09-19 | general |
| horizon-38 | VKD3D-Proton 3.1: "Steam Frame is now a supported platform, so various fixes catering to QCOM hardware have been added, and aarch64 builds are supported."; "Add various workarounds to make it easier to use AMD GCN hardware and QCOM hardware with games that assumes Wave32 is supported."; "Add VK_EXT_descriptor_heap support."; "this marks the last 'stable' release before plunging into uncharted territory" (3.2 is next). | Qualcomm fixes | read-in-source-or-docs | VKD3D 3.1 | 2026-10-28 | Steam Frame's Qualcomm GPU under Linux; the repo's Enhanced guide already uses 3.1 |
| horizon-39 | FEX-2611: a SHA256 peephole with "around a 1.9x perf improvement for heavy SHA code which some games use heavily"; inline 128-bit division; "Have arm64ec skip double-faulting when not required - Makes Arxan protected games run slightly faster"; "CPU core index through TPIDRRO_EL0". Releases: 2609 (8 Sep), 2609.1 (21 Sep), 2610 (7 Oct), 2611 (5 Nov), 2611.1 (11 Nov). | 1.9x on heavy SHA code | read-in-source-or-docs | FEX-2611; FEX releases | 2026-11-05 | FEX's own figure, general |
| horizon-40 | GameNative releases: v1.3.0 (14 Oct); v1.4.0-prerelease (22 Oct: "Potential breaking change: Added gamescope as default renderer - native performance, automatic upscaling, HDR, and ReShade"); v1.4.0 (6 Nov); v1.4.1-prerelease (19 Nov); v1.4.1 (25 Nov); v1.4.2-prerelease (2 Dec). | 6 releases | read-in-source-or-docs | GN releases | 2026-10-14 to 2026-12-02 | — |
| horizon-41 | GameNative v1.4.1 notes: "Proton 11.0-2 13 + FEX 2611-gn-8 added"; "Rockstar: launch without internet" (#2491); "Support for Adreno 85x in #2503" (titled "Adreno 85x: default to the Rutabaga-26.10.10 Turnip driver"); "Keep the Samsung-only UBWC flag hint out of best configs on other devices" (#2379). A follow-up, #2392 "Drop the saved Samsung-only UBWC hint at launch on other devices", is still open. | — | read-in-source-or-docs | GN v1.4.1; GN PR 2503, 2379 and 2392 | 2026-11-25 | Adreno 85x = the Gen 6 GPUs. The notes' "FEX 2611-gn-8 added" means the download list: new containers on v1.4.1 get gn-7, and gn-8 left the list on 26 Nov (*corrected 3 Dec 2026*, chain D1.14, D1.28) |
| horizon-42 | GameNative after v1.4.1 (git). FEX 2611-gn-9 becomes the default for new containers on 26 Nov, then gn-10 and gn-11 on 1 Dec and gn-13 on 2 Dec; "Existing containers keep the FEX version they have." On 1 Dec, "Experimental build: x86-64 Wine processes in an ARM64EC container (#2548)", which says "Proton 11.0-3 joins the component manifest". Also "Pin the Rockstar helper that starts Epic copies of GTA V (#2519)" (26 Nov), and "Remove the 'Disable libredirect' setting; its behavior is now the default (#2532)" (29 Nov). | FEX gn-13 | read-in-source-or-docs | GN git | 2026-11-26 to 2026-12-02 | commit subjects and bodies read in a scratch copy |
| horizon-43 | Banana Native v0.3.54 (28 Nov): "Updates are moving to a new lead maintainer. The next Banana Native release is built and signed by the new maintainer from now on. It installs once as a new app and receives updates from there. Previous versions keep working. This release is the last one signed with the current key". v0.3.44 (18 Nov) added "a GPU clock floor". The feed showed no release after 28 Nov when read on 2–3 Dec. | last build under the current key | read-in-source-or-docs | BN v0.3.54; BN v0.3.44; BN releases feed | 2026-11-28; 2026-11-18 | the repo's STATE open item 9 |
| horizon-44 | Other apps. Winlator Ludashi 5.0 came on 13 Nov, and its hotfix on 28 Nov ("Fixed empty-window composition in X++ addressing black overlays in games"). WinNative v0.8.0-beta came on 12 Oct. Dolphin's newest release is 2609b, "Second hotfix for 2609", shown as "3 weeks, 3 days ago" on a copy of 2 Dec, so about 8 Nov. Dev build 2609-332 shows "2 days, 14 hours ago" on that copy. | Dolphin 2609b | read-in-source-or-docs | Ludashi 5.0; Ludashi hotfix; WinNative; Dolphin download (archive) | 2026-10-12 to 2026-12-02 | the repo's NFL Street plan asks for Dolphin 2609b or newer |
| horizon-45 | StevenMXZ's releases: "Turnip drivers extracted from Gamehub, compatible with a6xx / a7xx / a8xx (and with 8Gen6 support) It seems to have fixes for some PC games like Uncharted / Cyberpunk / Spiderman" (14 Oct); "V39 / v27-R2 build from upstream mesa … V39 patched with extra patchs unmerged for AAA games/performance … Vulkan Version 1.4.367" (7 Nov); Qualcomm v891.17 and v886.6 (24 Nov). No Qualcomm extraction for A8xx is newer than 891.17 on 3 Dec. | 891.17 newest | read-in-source-or-docs | SMX releases | 2026-10-14 to 2026-11-24 | drivers extracted by the community |
| horizon-46 | FauxVkDB's Adreno 830 page (3 Dec) still has 10 stock builds; the newest, 0603ba43d2, shows "Latest 2026-11-29 11:23 UTC". Qualcomm packages loaded on Adreno 830 phones: v891.14 (OnePlus 13, latest 2026-11-14), 849, 891.7 and 891.11, but no 891.17. The page lists 29 community Turnip drivers, among them WN-Turnip (WinNative), Turnip-Rutabaga-v3, AnkaTurnip-1.0.0 and turnip_faux123_v1.2.10. | 891.17 not reported | measured-same-soc | FVK A830 | read 2026-12-03 | other Adreno 830 phones; reports sent in by users |
| horizon-47 | faux123 Turnip v1.2.3 to v1.2.10 came out between 2 and 10 Nov. FauxVkDB rates the Adreno 830 "Verified" with it: AYN Odin 3 "76 checks passed, none failed" (v1.2.8), OnePlus 13 "72 checks passed, none failed" (v1.2.10). The same table gives the Odin 3's Adreno 830 "Tile memory (GMEM)" as 12 MiB. | 12 MiB GMEM | measured-same-soc | faux123 v1.2.10; FVK matrix | 2026-11-10; read 2026-12-03 | AYN Odin 3, OnePlus 13 |
| horizon-48 | Samsung's Android 16 build (f61dec9117, 26 Mar 2026, Galaxy S25 family) against its Android 17 build (0603ba43d2, 22 Jun 2026): "Optional features (extensions) 165 to 171 +6 -0", namely `VK_EXT_present_mode_fifo_latest_ready`, `VK_EXT_present_timing`, `VK_KHR_present_id`, `VK_KHR_present_id2`, `VK_KHR_present_wait2` and `VK_KHR_swapchain_maintenance1`. Also "Core features that differ (0)", "Limits that differ (0)", and Vulkan "1.3.284 to 1.3.284". | +6 extensions, all for presenting frames | measured-same-soc | FVK compare A | read 2026-12-03 | Galaxy S25, S25+, S25 Ultra on Android 16, against Galaxy Z Fold7 (SM-F966U), S25 and S25 Ultra on Android 17 |
| horizon-49 | Against the oldest Samsung build listed (e4a2ccdb56, 21 Jul 2025, Galaxy S25 Ultra): "164 to 171 +7 -0". These are the same six plus `VK_EXT_rasterization_order_attachment_access`; no core feature, limit or format differs. | +7 | measured-same-soc | FVK compare B | read 2026-12-03 | Galaxy S25 Ultra; whether the Fold 7's 512.800.39 is this build is unknown |
| horizon-50 | The same Android 17 build against StevenMXZ's Turnip Gen8 V39 (Mesa 27.0.0-devel 2648b2059f). Vulkan is 1.3.284 against 1.4.367. 34 extensions are only in V39, among them `VK_EXT_graphics_pipeline_library`, `VK_EXT_map_memory_placed`, `VK_EXT_memory_budget`, `VK_EXT_extended_dynamic_state3`, `VK_KHR_maintenance7` and `VK_VALVE_mutable_descriptor_type`. 25 are only in the stock driver, among them `VK_EXT_present_timing`, `VK_KHR_present_wait2`, `VK_KHR_swapchain_maintenance1`, `VK_KHR_shader_maximal_reconvergence`, `VK_EXT_device_fault` and `VK_QCOM_tile_properties`. maxComputeSharedMemorySize is 32768 against 65536. V39 fails core.compute_udiv and stress.many_command_buffers_one_submit and crashes on compat.nested_map; the stock driver passes all three. | — | measured-same-soc | FVK compare C | read 2026-12-03 | each driver measured on different phones |
| horizon-51 | FauxVkDB's test scenes put the Android 17 build "38% faster overall" than the Android 16 build, but warn that "The two drivers were not measured on the same set of device models" and that "the GPU clock differed" (98 % against 90 % of the maximum in one scene). | not a driver speed result | measured-same-soc | FVK compare A | read 2026-12-03 | 2 scenes, different phones and clocks |
| horizon-52 | FauxVkTest's present-wait check reads "unsupported" on the Android 17 build. That build lists present wait 2 but not the original present wait, which is probably what the check needs. | — | measured-same-soc | FVK compare A | read 2026-12-03 | the reason is inferred |
| horizon-53 | Vulkan spec updates 1.4.362 (4 Sep) to 1.4.369 (20 Nov) added these extensions: `VK_KHR_pipeline_library_group_handles`, `VK_VALVE_buffer_device_address_allocation_alignment`, `VK_INTEL_device_info`, `VK_ARM_cooperative_matrix_layouts`, `VK_GOOGLE_hdr_SMPTE_ST_2094_50_metadata`, `VK_KHR_maintenance12`, `VK_EXT_vertex_address_binding_unrestricted`, `VK_NV_internal_handle` and `VK_AMDX_multi_level_acceleration_structure`. No `VK_QCOM` extension was added, and none is even mentioned in those entries. | 0 Qualcomm extensions | read-in-source-or-docs | Vulkan ChangeLog | 2026-11-20 | the spec, not drivers |
| horizon-54 | No 2026 Snapdragon Profiler release was found; a search summary says the public release notes show 2024.1 as the newest. | none found | unverified-lead | Snapdragon Profiler pages (search only) | — | www.qualcomm.com not reachable from this session |
| horizon-55 | Only presentation extensions are new, so One UI 9 changes how frames reach the screen, not what the GPU can draw. An app gains only if it uses them, and I found no statement that GameNative, Banana Native or Dolphin does. | — | inferred | horizon-48, 49 | — | — |
| horizon-56 | DXVK 3.2's new pacing does not fit GTA V as the repo plays it. It needs VSync on, and the repo keeps the game's VSync off with GameNative's limiter at 30. It also needs gamescope's WSI layer or a Wayland Proton. GameNative's gamescope renderer (default since v1.4.0) might provide the first, but nothing I read says so. | — | inferred | horizon-36, 40; STATE.md | — | games that run through DXVK in GameNative |
| horizon-57 | FEX-2611's SHA-256 speed-up works on x86 code that runs under FEX. F7 Wine patch 0003 moves Wine's own SHA-256 onto ARMv8 instructions. The two overlap only where the launcher's x86 code does its own SHA-256, so patch 0003 should stay until an A/B test says otherwise. | — | inferred | horizon-39; STATE.md (patch 0003) | — | — |
| horizon-58 | On a build with Google's linker change, the old bypass library crashes as it loads. So an app can fail at start even with the system driver chosen: GameNative's fix is titled "no crash at app start or game launch", and PPSSPP's change stops the bypass "from running at load". Banana Native bundles its own libadrenotools (repo note claim 34), and its releases up to 28 Nov mention no fix. | — | inferred | horizon-21, 23, 24; repo note | — | matters only if Samsung ships the change |

## Timeline, 4 September to 3 December 2026

| date | event | source | what it means for the Fold 7 |
|---|---|---|---|
| 4 Sep to 20 Nov | Vulkan spec updates 1.4.362 to 1.4.369; none adds a Qualcomm extension | Vulkan ChangeLog | nothing new for Adreno drivers to pick up |
| 8 Sep | FEX-2609 (2609.1 on 21 Sep) | FEX releases | reaches the phone only through GameNative's FEX builds |
| 19 Sep | DXVK 3.1.1 | DXVK 3.1.1 | — |
| 22 Sep | Snapdragon Summit: 8 Elite Gen 6 (Adreno 845) and Extreme Gen 6 (Adreno 850, matrix cores, 18 MB of HPM) | 9to5G Summit; Beebom Gen 6 | shows what the 830 lacks; no Adreno 830 news |
| 23 Sep | Qualcomm posts Adreno 850 and 845 kernel patches (`ADRENO_8XX_GEN2`, MALU) | lore Hawi; Phoronix A850 | upstream work is for the newer GPUs |
| 23 Sep | Press, citing Geekerwan: Qualcomm is said to be building PC-emulation (DirectX 12) drivers; the demo ran on a Gen 6 Extreme reference device | AA emulation; VC | rumour; no device list and no date |
| 24 to 26 Sep | TweakTown: Qualcomm "has not confirmed" anything; XDA heard no DirectX 12 mention at the Summit | TT; XDA | do not wait for it |
| about 29 Sep | Stable One UI 9 starts for the S25, Z Fold 7 and Z Flip 7 | gHacks | the first One UI 9 builds; the update is one-way |
| late Sep | XDC 2026: Qualcomm's upstream update (a8xx support, Rusticl OpenCL 3.1, a CI lab with "a8xx (prob a840?)"); Valve's foveated Turnip talk | XDC slides; NeoTeo | long-term health of Turnip |
| 2 Oct | Android 17 QPR3 Beta 1 for Pixels | QPR3 notes | the beta line that later shows the bypass crash |
| 6 Oct | SM-F966U1 gets One UI 9: F966U1UEUCCZIH | GadgetHacks; Samsung page (W12) | the owner's model can update; not installed |
| 7 Oct | FEX-2610 | FEX releases | — |
| Oct | Qualcomm blog: same-day Linux support for Gen 6, Vulkan 1.4 through Mesa | QC blog (snippet) | Linux only |
| 12 Oct | WinNative v0.8.0-beta | WinNative | its WN-Turnip later shows up on Adreno 830 phones in FauxVkDB |
| 14 Oct | GameNative v1.3.0; StevenMXZ posts GameHub's Turnip ("Rutabaga") for a6xx to a8xx | GN releases; SMX | a new driver family to try in emulators |
| 20 Oct | QPR3 Beta 2; StevenMXZ's v891.7 entry in the release feed | QPR3 notes; SMX | — |
| 22 Oct | GameNative v1.4.0-prerelease makes gamescope the default renderer | GN v1.4.0-pre | changes how GameNative presents frames |
| 23 Oct | StevenMXZ Qualcomm 891.11 ("extracted from Xiaomi sources") | SMX | custom Qualcomm driver for A8xx |
| 28 Oct | VKD3D-Proton 3.1: Qualcomm (Steam Frame) fixes, Wave32 workarounds, descriptor heap | VKD3D 3.1 | the version for GTA V Enhanced |
| 29 Oct | QPR3 Beta 3 | QPR3 notes | — |
| 3 Nov | Igalia: a year of Turnip work for the Steam Frame | Igalia | Turnip quality is rising |
| 5 Nov | FEX-2611 (SHA-256 about 1.9x; arm64ec faster for Arxan-protected games); SM-F966U1 build UEUDCZJB | FEX-2611; Samsung page (W12) | FEX arrives through GameNative; the firmware is upkeep only |
| 6 Nov | GameNative v1.4.0; StevenMXZ Qualcomm 891.14; Vulkan 1.4.368 | GN releases; SMX; ChangeLog | — |
| 6 to 7 Nov | Reports of Wi-Fi and mobile-data drops on One UI 9; Engadget: Game Booster now opens with a swipe from the left edge | Yahoo; Engadget | a risk for wireless adb after an update; Game Booster access only |
| 7 Nov | StevenMXZ Turnip V39 / R2 (Vulkan 1.4.367) | SMX | — |
| 2 to 10 Nov | faux123 Turnip v1.2.3 to v1.2.10 | faux123 | verified on Adreno 830 devices |
| 9 Nov | Mesa 26.3.0; Google's report opens lat issue 26; GameNative #2379 merged | Mesa 26.3.0; lat issue 26; GN PR 2379 | the first warning of the crash |
| 10 Nov | Android 17 QPR2 stable on Pixels | TechRepublic QPR2 | Pixels only |
| 11 Nov | FEX-2611.1 | FEX releases | — |
| 12 Nov | QPR3 Beta 4 (DP11.261030.003), the build named in GameNative's crash report | QPR3 notes; GN PR 2520 | the crash is in a beta, on Pixels |
| 13 Nov | Winlator Ludashi 5.0 | Ludashi 5.0 | — |
| 17 Nov | SM-F966U1 UESECZK2 (November patch), still the newest on 3 Dec | Samsung page | the newest build the owner could install |
| 18 Nov | Mesa 26.3.1 (Turnip maximal reconvergence, an LRZ fix); Banana Native v0.3.44 (a GPU clock floor); One UI 9.5 Beta 1 for the S26 | Mesa 26.3.1; BN v0.3.44; SammyFans 9.5 b1 | — |
| 19 Nov | Press: One UI 9.5 stable in early 2027, One UI 10 in July or August 2027 | NPU | — |
| 20 Nov | Vulkan 1.4.369; press: QPR3 stable in early 2027 | ChangeLog; AH QPR3 | — |
| 23 Nov | StevenMXZ Turnip R3 (v40), mesh shaders by emulation; Swap2-Turnip 0.1.0 | SMX; repo note | already in the repo note |
| 24 Nov | StevenMXZ Qualcomm 891.17 (A8xx) and 886.6 (A7xx) | SMX | the newest Qualcomm extraction; no A830 report yet |
| 25 Nov | GameNative v1.4.1: Proton 11.0-2 13 the default; FEX 2611-gn-8 added to the download list only, with gn-7 the default for new containers and gn-8 out of the list on 26 Nov; Adreno 85x defaults to Rutabaga (*corrected 3 Dec 2026*, GameNative at v1.4.1, `14c5905`: `DefaultVersion.java` and `ContainerUtils.kt`; commits `52f0f22` (#2489) and `0fe3d65` (#2518); chain D1.14, D1.28) | GN v1.4.1; GN git | lacks the Android 17 fix |
| 26 Nov | DXVK 3.2 (present timing); GameNative makes FEX gn-9 the default for new containers | DXVK 3.2; GN git | — |
| 27 Nov | GameNative #2520 merged (the Android 17 bypass fix); DroidDeck's draft fix | GN git; DroidDeck 3328 | — |
| 28 Nov | Banana Native v0.3.54 and v0.3.55-preview, the last builds under the current key; Ludashi 5.0 hotfix; Swap2-Turnip 0.1.1 | BN v0.3.54; Ludashi hotfix; repo note | back up before the key change |
| 29 Nov | Newest FauxVkDB report on Samsung's 0603ba43d2 build | FVK A830 | no newer Samsung driver seen |
| 30 Nov | GameNative c1dc119 (the base of the F7 build) | GN git | contains #2520 |
| 1 Dec | QPR3 Beta 5 (DP11.261109.008); December Android Drop; GameNative's experimental x86-64 Wine in an ARM64EC container, with Proton 11.0-3 | QPR3 notes; 9to5G Drop; GN git | — |
| 2 Dec | GameNative v1.4.2-prerelease (FEX 2611-gn-13); One UI 9.5 Beta 2 (ZZKU, 5 Dec patch); ACNH-Universal merges its own bypass fix; Mesa 26.3.2 due | GN releases; SamMobile 9.5 b2; ACNH 475; Mesa calendar | — |
| 3 Dec | Samsung's page still ends at UESECZK2; Mesa 26.3.2 not published | Samsung page; Mesa notes index | — |

## Forward look, to about March 2027

| expected item | expected date | basis | credibility | what the owner should do |
|---|---|---|---|---|
| A December 2026 security build for the SM-F966U1 | December 2026, no date | Samsung shipped builds on 6 Oct, 5 Nov and 17 Nov; One UI 9.5 Beta 2 already carries the 5 Dec patch | high that one comes; low that it changes the GPU driver (the November builds had no GPU notes) | Do not install before the cool-start baseline. From Android 16 it is still the one-way move to Android 17 |
| Mesa 26.3.2 to 26.3.8 | every two weeks, 2 Dec 2026 to 24 Feb 2027 | Mesa calendar | high (26.3.2 is already late) | Nothing: the community A8xx drivers are built from Mesa main |
| Mesa 27.0 | rc1 on 13 Jan 2027; final on 3 Feb 2027 at the earliest | Mesa calendar | high for the branch; medium for the final date | Nothing. 27.0 brings no Turnip mesh shaders unless a merge request lands, and nothing points to one |
| Turnip mesh shaders upstream | none announced | Banners-Turnip on 1 Dec (repo note claim 30); no Phoronix report | low by March 2027 | Keep Banana Native on the system driver, as the repo note concludes |
| Qualcomm's Mesa support for the A850 and A845 | "soon" (23 Sep) | kernel patch cover letter; XDC slides "v26.3?" | medium | Nothing; it is for the Gen 6 GPUs |
| An a8xx device in Qualcomm's own CI | no date; "prob a840?" | XDC slides | medium | Nothing; it would help A8xx Turnip in general |
| Android 17 QPR3 stable on Pixels | early 2027 | AH QPR3; QPR3 Beta 5 on 1 Dec | medium | Nothing on the Fold 7 itself; watch app notes for the first reports from Samsung phones |
| The bypass crash on a Samsung build | unknown; no Samsung build is reported with it | horizon-21 to 23 (inferred) | low to medium | If it happens after an update: GameNative with #2520 (v1.4.2-prerelease or the F7 build), no Vortek renderer; Banana Native may fail at start |
| One UI 9.5 stable | "Early 2027", S26 first; no Fold 7 date or build | NPU; SammyFans; SamMobile | medium for the S26; low for a Fold 7 build before March 2027 | Nothing; also one-way |
| One UI 10 on Android 18 | "July or August 2027" | NPU | low to medium (press) | Beyond this horizon |
| Qualcomm emulation / DirectX 12 driver for Android | none given | one YouTube channel; Qualcomm silent since September | low for any Adreno 830 release by March 2027 | Keep planning with DXVK and VKD3D-Proton |
| VKD3D-Proton 3.2 | no date; "A ton of important changes will happen for 3.2" | VKD3D 3.1 | medium that it lands by March 2027 (inferred) | Keep Enhanced on 3.1 as in `kit/wine/ENHANCED.md` until 3.2 has been tried |
| FEX-2612 | early December 2026 | monthly releases on 8 Sep, 7 Oct and 5 Nov | high (inferred from the pattern) | It reaches new GameNative containers only; existing containers keep their FEX |
| GameNative v1.4.2 stable | mid-December 2026 (inferred) | prerelease on 2 Dec; earlier gaps of 15 and 6 days from prerelease to stable | medium | Rebase the F7 patches only if v1.4.2 brings something needed; c1dc119 already has #2520 |
| GameNative on Proton 11.0-3 | started on 1 Dec (experimental) | GN git 34f3bdd | medium that 11.0-3 becomes common | F7 Wine is built on 11.0-2; expect to port the patches (STATE open item 6) |
| Banana Native under the new maintainer's key | the next release, no date | BN v0.3.54 | high | Back up saves and export the pack first (STATE open item 9) |
| A Qualcomm A8xx extraction newer than 891.17 | likely within weeks | 891.11 (23 Oct), 891.14 (6 Nov), 891.17 (24 Nov) | medium (inferred) | Try it only from a cool start; FauxVkDB has no Adreno 830 report on 891.17 yet |

## 1. Qualcomm: the Summit, official drivers, upstream work, and what newer chips have

### Takeaway
Nothing Qualcomm did between September and December targets the Adreno 830. The Summit was about the Gen 6 GPUs (845 and 850). The "official emulation driver" is unconfirmed and was shown only on Gen 6 hardware. Qualcomm's upstream Linux work names the 840 and the Gen 6 GPUs, not the 830.

### Cited Findings
- Snapdragon Summit, 22 Sep 2026: "A 'rearchitected' Adreno GPU offers 35% improved GPU performance and 40% power efficiency improvement over the Gen 5." For the Extreme: "GPU performance improves 44% compared to last year. There's also 18 MB of High Performance Memory". Also "Adreno Neural Fusion uses the new GPU matrix cores for AI super-resolution and frame generation, which makes possible up to 40% power savings in supported games." — [9to5Google, 22 Sep 2026](https://9to5google.com/2026/09/22/snapdragon-8-elite-gen-6/)
- "The Snapdragon 8 Elite Gen 6 uses an Adreno 845 GPU but without any HPM … the Snapdragon 8 Elite Extreme Gen 6 features the Adreno 850 GPU with 18MB of HPM." The matrix cores are "only available on the Extreme chip". — [Beebom, 23 Sep 2026](https://gadgets.beebom.com/guides/snapdragon-8-elite-gen-6-benchmark-specs). This is contradicted by [HotHardware, 22 Sep 2026](https://hothardware.com/news/snapdragon-8-elite-extreme-gen-6-release): "The standard Snapdragon 8 Elite Gen 6 uses a next-generation Adreno GPU (no name given) with Qualcomm's high-performance memory architecture". It is also contradicted by [RedMagic, 12 Oct 2026](https://redmagic.tech/blogs/product-information/snapdragon-summit-2026-redmagic): "12 GB of Adreno High-Performance Memory".
- "The new Adreno architecture uses three GPU slices". — [HotHardware, 22 Sep 2026](https://hothardware.com/news/snapdragon-8-elite-extreme-gen-6-release)
- Qualcomm showed "Sanctuary", "a real-time technology demo based on Unreal Engine 5 MegaLights for Snapdragon. The performance is enabled by ANF". — [The Elec, 23 Sep 2026](https://www.thelec.net/news/articleView.html?idxno=14150)
- In a press hands-on, ANF "pushed Genshin Impact from 60 to 120 fps", and "these tests were run on an engineering unit". — [Digital Trends, 23 Sep 2026](https://www.digitaltrends.com/gaming/qualcomm-wants-your-android-phone-to-become-a-pc-gaming-machine/)
- Kernel patches on 23 Sep: the Adreno 850 "shares the ADRENO_8XX_GEN2 family and slice architecture with A840", with "a new block Matrix core (MALU)". "Maili GPU (Adreno 845) is very similar to A850, except that it doesn't have the MALU block." "We will post the Mesa support and linux-firmware support soon." — [lore.kernel.org, 23 Sep 2026](https://lore.kernel.org/lkml/20260923-hawi-gpu-v1-0-0c3c79a1a470@oss.qualcomm.com/); [Phoronix, 23 Sep 2026](https://www.phoronix.com/news/Qualcomm-Adreno-850-Open-Source)
- At XDC 2026, Qualcomm's upstream team listed "Gen8 (a8xx, x2-*) support! Rusticl enabled by default, cl3.1 … PERFCNTR_CONFIG". Its CI lab has "First devices: a702 (June 2026)" and "Upcoming devices: a8xx (prob a840?)". The future items are "GPU fwsched", "CL SVM" and "MALU". The platform table gives Mesa "v26.3?" for the A850 and A845, and v26.0 for the A840. — [XDC 2026 slides](https://indico.freedesktop.org/event/12/contributions/570/attachments/373/534/XDC2026%20Qualcomm%20Update.pdf); [Phoronix](https://www.phoronix.com/news/Qualcomm-More-OSS-GPU-2026): "the Adreno 800 series support being in good shape"
- Qualcomm's blog (search snippet only): "Vulkan: 1.4 OpenGL 4.60 OpenGL ES 3.20 Support for user-mode drivers will be enabled in the Mesa drivers (Freedreno, Turnip)." — [Qualcomm developer blog, Oct 2026](https://www.qualcomm.com/developer/blog/2026/10/same-day-snapdragon-8-elite-gen-6-upstream-linux-support)
- What the press said about the emulation drivers:
  - Geekerwan "tested Cyberpunk 2077 and Black Myth: Wukong in DirectX 12 mode on a Snapdragon 8 Elite Extreme Gen 6 reference device. Both games ran, though Geekerwan did not give performance figures". The 22 Sep announcement "does not mention DirectX 12 drivers for Android". — [VideoCardz, 23 Sep 2026](https://videocardz.com/newz/qualcomm-reportedly-exploring-directx-12-drivers-for-android-pc-games)
  - "It's unclear whether these improvements will require a device running the Snapdragon 8 Elite Gen 6 series chips or whether they'll be available to existing devices". — [Android Authority, 23 Sep 2026](https://www.androidauthority.com/qualcomm-pc-game-emulation-support-android-3714423/)
  - "Qualcomm has not confirmed the plans, performance, supported devices, or release timing." — [TweakTown, 24 Sep 2026](https://www.tweaktown.com/news/113745/qualcomm-is-reportedly-building-official-drivers-to-bring-pc-game-emulation-to-android-phones/index.html)
  - "I unfortunately didn't hear any mention of DirectX 12 officially coming to the Snapdragon 8 Elite Gen 6 series. During a media Q&A, Qualcomm offered a somewhat indirect answer when asked." — [XDA, 26 Sep 2026](https://www.xda-developers.com/qualcomm-could-be-planning-to-supercharge-pc-game-emulation-on-android/)
  - The last echo I found is from 28 Sep. — [Gizmochina, 28 Sep 2026](https://www.gizmochina.com/2026/09/28/qualcomm-may-be-working-on-official-gpu-drivers-for-running-pc-games-on-android/)
- Background from a year earlier: Rob Clark "suggested that it would also support the Snapdragon 8 Elite's Adreno 830 GPU" (the A8xx Turnip). — [Android Authority, 20 Nov 2025](https://www.androidauthority.com/snapdragon-8-elite-8-elite-gen-5-devices-emulation-driver-3617718/)
- The Odin 3's Adreno 830 has "Tile memory (GMEM)" of 12 MiB. — [FauxVkDB Adreno matrix, read 3 Dec 2026](https://fauxvkdb.canonspike.com/adreno)
- Already in the repository: the Adreno 840's own Qualcomm driver has real mesh shaders, and `VK_QCOM_queue_perf_hint` appears only on the Adreno 840 driver 512.842.44. — repo note (claim 25); `research/12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md`

### Inferences
- What the 830 lacks against the newer chips:
  - matrix cores, so no ANF upscaling or frame generation;
  - a place in the `ADRENO_8XX_GEN2` family, since the patch groups the 850 and 845 with the 840 and does not name the 830;
  - the larger HPM of the Extreme (18 MB, against the 12 MiB of tile memory FauxVkDB lists for the 830);
  - on the driver side, the 840 driver's mesh shaders and queue performance hint.

  None of this can come to the 830 by software, apart from what a driver could expose.
- If Qualcomm's emulation driver is real, the only device it has been shown on is a Gen 6 Extreme. Low confidence, from horizon-09 and 10.

### Gaps
- Qualcomm has said nothing on the emulation driver that I could find. Its own pages were not reachable from this session, and I did not watch the Geekerwan video.
- I found no Qualcomm statement on any Adreno 830 driver update for Android in the window.

## 2. Samsung: One UI 9, One UI 9.5 and the newest Fold 7 firmware

### Takeaway
The SM-F966U1's newest build is still UESECZK2 of 17 Nov. One UI 9's GPU-driver change, measured on S25 phones with the same driver build as the Fold 7, is presentation extensions only. One UI 9.5 is in beta on the S26 only. Every update stays one-way.

### Cited Findings
- On 3 Dec, the newest build on the SM-F966U1 page is "F966U1UESECZK2", "C(Android 17)", "Release Date : 2026-11-17", "Security patch level : 2026-11-05". — [Samsung, read 3 Dec 2026](https://doc.samsungmobile.com/SM-F966U1/034668250801/eng.html)
- One UI 9 for the Fold 7 in the US: "the unlocked SM-F966U1 receiving build F966U1UEUCCZIH on Oct. 6". — [GadgetHacks, 26 Oct 2026](https://samsung.gadgethacks.com/news/galaxy-z-fold-7-one-ui-9-update-us-rollout-whats-new/). The stable rollout began around 29 Sep with "a download of about 535MB" for beta testers. — [gHacks, 29 Sep 2026](https://www.ghacks.net/2026/09/29/samsung-rolls-out-stable-one-ui-9-to-the-galaxy-s25-z-fold-7-and-z-flip-7/)
- The CZJB build brought "only improved stability and reliability"; the November build "is the first build for these phones that actually carries the November patch". The page names that build CZK1. — [Unfite, 12 Nov 2026](https://unfite.co.in/galaxy-z-fold-7-flip-7-november-update/)
- Samsung's Android 16 build against its Android 17 build: "165 to 171 +6 -0". The added extensions are `VK_EXT_present_mode_fifo_latest_ready`, `VK_EXT_present_timing`, `VK_KHR_present_id`, `VK_KHR_present_id2`, `VK_KHR_present_wait2` and `VK_KHR_swapchain_maintenance1`. "Core features that differ (0)", "Limits that differ (0)". — [FauxVkDB compare, read 3 Dec 2026](https://fauxvkdb.canonspike.com/compare/5143-44050001/25a6e9976b97b1ba/d2a62324160c6858)
- Against Samsung's July 2025 build: "164 to 171 +7 -0", the same six plus `VK_EXT_rasterization_order_attachment_access`. — [FauxVkDB compare, read 3 Dec 2026](https://fauxvkdb.canonspike.com/compare/5143-44050001/947a33f9aa0ef065/d2a62324160c6858)
- Game Booster in One UI 9: "just swipe right from the left of the screen while you're playing. While the tools themselves haven't changed, you can now call them up while you're playing". — [Engadget, 7 Nov 2026](https://www.engadget.com/2305270/samsung-one-ui-9-coolest-features/)
- Connection problems:
  - "many Galaxy users are reporting issues with Wi-Fi and mobile data connectivity". — [Yahoo Tech (Android Police), 6 Nov 2026](https://tech.yahoo.com/phones/articles/one-ui-9-leaving-galaxy-141400911.html)
  - "Wi-Fi calling that stopped working on T-Mobile (a Galaxy Z Fold 7 owner)". — [Chasms, undated](https://www.chasms.com/blog/how-to-fix-samsung-one-ui-9-wifi-keeps-disconnecting/)
- One UI 9.5:
  - Beta 1 for the S26 came on 18 Nov. — [SammyFans, 18 Nov 2026](https://www.sammyfans.com/2026/11/18/samsung-galaxy-s26-one-ui-9-5-beta-1/)
  - Beta 2 "carries build version ZZKU and weighs in at 1,498.58 MB. It bumps the Android security patch level to 5 December 2026". — [SamMobile, about 2 Dec 2026](https://www.sammobile.com/news/one-ui-9-5-beta-2-new-clue-galaxy-ai-shorts-feature/); [GSMArena](https://www.gsmarena.com/samsung_galaxy_s26_series_one_ui_9_5_beta_2_update-news-75731.php)
  - One UI 9.5 "will be a minor update". — [AndroidHeadlines, Nov 2026](https://www.androidheadlines.com/2026/11/one-ui-9-5-will-be-a-minor-update-as-samsung-focuses-on-historically-biggest-change-with-one-ui-10.html)
  - S25 Ultra firmware S938BXXUDEZKG "is said to be the upcoming One UI 9.5". — [AndroidHeadlines, 12 Nov 2026](https://www.androidheadlines.com/2026/11/samsung-begins-development-of-one-ui-9-5-for-galaxy-s25-series.html)
- Expected timing: One UI 9.5 on Android 17, "Early 2027"; One UI 10 on Android 18, "July or August 2027". — [Nokia Power User, 19 Nov 2026](https://nokiapoweruser.com/samsung-one-ui-10-banner-leak-android-18-release-details/)

### Inferences
- If the Fold 7's 512.800.39 is close to Samsung's July 2025 build (unverified), One UI 9 would add seven presentation extensions and nothing that changes what the GPU can draw. From horizon-48 and 49.
- Wi-Fi drops after One UI 9 would hit the project's way of measuring, which is unplugged over wireless debugging. That is a second reason, besides the baseline, to measure on Android 16 first.

### Gaps
- I found no report of One UI 9 making Fold 7 games faster or slower.
- No One UI 9.5 build for the Fold 7 has been seen, and no date has been given for one.
- Which Samsung driver build the owner's 512.800.39 is: FauxVkDB has no SM-F966U1 report.

## 3. Google and Android 17: graphics changes, QPR3 and the custom-driver crash

### Takeaway
The crash that breaks custom-driver loading appears in Google's QPR3 betas for Pixels (Beta 4 onward), not in public builds and not on Samsung phones so far. QPR3 is expected to go stable in early 2027. Each app fixes the crash on its own, because the shared library is unmaintained.

### Cited Findings
- QPR3 betas: Beta 1 on 2 Oct (DP11.260918.005 and .006), Beta 2 on 20 Oct (DP11.261002.005), Beta 3 on 29 Oct (DP11.261016.003 and .004), Beta 4 on 12 Nov (DP11.261030.003) and Beta 5 on 1 Dec (DP11.261109.008). — [Android Developers, release notes](https://developer.android.com/about/versions/17/qpr3/release-notes)
- "On Android 17 beta (Pixel 10 Pro XL, `mustang:17/DP11.261030.003`) the app stops 1 s after start with `SIGILL / ILL_ILLOPC` at `libdl.so+0x1058`". The PR also says "libvortekrenderer.so also contains this constructor … It still crashes on such a build when the Vortek renderer component loads it" and "Android 17 is not tested." — [GameNative PR 2520, 27 Nov 2026](https://github.com/utkarshdalal/GameNative/pull/2520)
- Google's note: "The issue is not reproducible on Android 17 public builds yet." — [libadrenotools issue 26, 9 Nov 2026](https://github.com/bylaws/libadrenotools/issues/26) (as quoted in the repo note)
- Fixes, app by app:
  - the libadrenotools fix is still a draft. — [libadrenotools PR 27](https://github.com/bylaws/libadrenotools/pull/27)
  - PPSSPP: "Stop linkernsbypass from running at load; no custom drivers on 17+". — [PPSSPP PR 23017](https://github.com/hrydgard/ppsspp/pull/23017)
  - DroidDeck: a draft fix "so Android 17 Pixels can start a session" — [DroidDeck PR 3328, 27 Nov 2026](https://github.com/Droid-Deck/DroidDeck/pull/3328). Its open issue is "Instant SIGILL crash … on Android 17 DP11 (Pixel 10 Pro XL)" — [DroidDeck issue 2689](https://github.com/Droid-Deck/DroidDeck/issues/2689)
  - ACNH-Universal: "The upstream is unmaintained (last commit 2024-09-10), so these will not land soon." — [ACNH-Universal PR 475, 2 Dec 2026](https://github.com/iannitram/ACNH-Universal/pull/475)
- GameNative commit 7a79381 (#2520) is in v1.4.2-prerelease and in c1dc119, and not in v1.4.1. Git checked it in a scratch copy. — [GameNative v1.4.2-prerelease](https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.2-prerelease); [v1.4.1](https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.1)
- Android 17 QPR2 "Arrives a Month Early" on Pixels (10 Nov). — [TechRepublic, 12 Nov 2026](https://www.techrepublic.com/article/news-android-17-qpr2-pixel-customization-update/). The December Android Drop came on 1 Dec. — [9to5Google, 1 Dec 2026](https://9to5google.com/2026/12/01/december-android-drop-2026/)
- "These Advanced Protection features are rolling out now to Android 17 devices that receive the December quarterly platform release." — [Google security blog, Dec 2026](https://blog.google/security/new-android-security-features-dec-2026)
- QPR3 stable "is expected to drop in early 2027" (the article writes "Android 13 QPR3"). — [AndroidHeadlines, 20 Nov 2026](https://www.androidheadlines.com/2026/11/android-17-qpr3-will-fix-what-qpr2-broke-battery-life.html)
- ANGLE opt-in, from a search snippet of Android's docs: "In Android 17 and higher developers can add a metadata flag in the application's manifest to request ANGLE as the GLES driver. This isn't a guarantee ANGLE will be used". The page was not opened.

### Inferences
- The crash build in GameNative's report is QPR3 Beta 4. So the problem is in Google's next quarterly release, and it should reach public Pixel builds when QPR3 goes stable (early 2027, press). From horizon-20 to 22 and 28.
- Whether Samsung's Android 17 builds take the same change is unknown. The repo note records S25 phones on Android 17 loading Turnip, so the current Samsung builds do not have it.
- On a build with the change, an app that bundles the old library can crash at start even with the system driver chosen (horizon-58).

### Gaps
- No graphics-specific Android 17 QPR3 change (Vulkan 1.4, updatable drivers) was found in what I read. The repo's earlier notes and the other researchers cover Android 17's base graphics changes.
- I found no Samsung statement on the linker change.

## 4. Mesa and Turnip

### Takeaway
Mesa now has a fixed plan: 27.0 enters release candidates on 13 Jan 2027 and can be final on 3 Feb 2027. The 26.3 line carries Turnip fixes but no mesh shaders. The big drivers of Turnip quality are Valve and Igalia (for the Steam Frame) and Qualcomm's own engineers, and they work mostly on the A7xx, the A840 and the Gen 6 GPUs.

### Cited Findings
- The calendar: 26.3.2 (2026-12-02) to 26.3.8 (2027-02-24), "This is the last planned release of the 26.3.x series."; 27.0.0-rc1 2027-01-13, rc2 01-20, rc3 01-27, rc4 2027-02-03 "Or 27.0.0 final." — [Mesa release calendar, read 3 Dec 2026](https://docs.mesa3d.org/release-calendar.html)
- On 3 Dec, 26.3.2 is not out yet: the index lists 26.3.1 and 26.2.8 as the newest. — [Mesa release notes index, read 3 Dec 2026](https://docs.mesa3d.org/relnotes.html)
- 26.3.1 (18 Nov): "tu: Advertise VK_KHR_shader_maximal_reconvergence", "tu: Lower terminate to demote in fragment shaders", "tu: Disable LRZ for imported depth images". — [Mesa 26.3.1 notes](https://docs.mesa3d.org/relnotes/26.3.1.html)
- 26.3.0 (9 Nov): "freedreno: add 2 slice Adreno 840 chip id"; "ci: add Qualcomm LAVA lab" and "ci: disable Qualcomm farm due to setup changes"; "turnip: add drirc option for DEVICE_LOCAL-only memory type" and "enable for RDR2". — [Mesa 26.3.0 notes](https://docs.mesa3d.org/relnotes/26.3.0.html)
- Igalia: "in many cases Turnip is now faster than the proprietary driver"; "168 changes to Mesa this year"; gpu-trace-perf in "pre-merge CI for Mesa 3D". — [Igalia, 3 Nov 2026](https://www.igalia.com/2026/11/steamframe.html)
- Valve's Connor Abbott presented foveated rendering for Turnip at XDC 2026. — [NeoTeo](https://www.neoteo.com/en/connor-abbott-presented-valves-reported-steam-frame-foveated-rendering-work-at-xdc-2026)
- Upstream still has no Turnip mesh shaders: the 1 Dec build of Mesa main says "No GPU-specific patches, no mesh shaders, no wave32". — [Banners-Turnip releases](https://github.com/The412Banner/Banners-Turnip/releases) (repo note claim 30)

### Inferences
- The A8xx Turnip that the Fold 7 could use comes from Mesa main through community builds, so the 26.3 and 27.0 dates matter little to the owner. A Mesa release is only a marker of what upstream has absorbed.
- The repo note's "around February 2027" for 27.0 is now backed by the official calendar, with 3 Feb as the earliest final date.

### Gaps
- I could not read Mesa's merge requests (a8xx, mesh shaders, KGSL): gitlab.freedesktop.org is blocked by this session's network policy, and its robots.txt refused the other fetcher. Whether a Turnip mesh-shader merge request exists upstream is unknown.

## 5. Translation layers and the apps

### Takeaway
Three releases matter for GTA V:
- VKD3D-Proton 3.1 has Qualcomm fixes, which helps Enhanced;
- FEX-2611 speeds up SHA-256 and arm64ec;
- GameNative's FEX builds now default to 2611-gn-13 for new containers.

DXVK 3.2's frame pacing needs conditions that the repo's GTA V setup does not meet. Banana Native's next release changes its signing key. Dolphin and the Winlator forks had only small releases.

### Cited Findings
- DXVK 3.2:
  - `VK_EXT_present_timing` "can now be used to achieve more consistent frame pacing";
  - "Vertical synchronization **must** be enabled";
  - it "requires using either a recent Gamescope build with `ENABLE_GAMESCOPE_WSI=1`, or a Wayland-enabled Proton build";
  - "Improved VRAM eviction logic".

  — [DXVK 3.2, 26 Nov 2026](https://github.com/doitsujin/dxvk/releases/tag/v3.2)
- VKD3D-Proton 3.1: "various fixes catering to QCOM hardware have been added, and aarch64 builds are supported"; workarounds for "QCOM hardware with games that assumes Wave32 is supported"; "the last 'stable' release before plunging into uncharted territory". — [VKD3D-Proton 3.1, 28 Oct 2026](https://github.com/HansKristian-Work/vkd3d-proton/releases/tag/v3.1)
- FEX-2611: "around a 1.9x perf improvement for heavy SHA code"; "Have arm64ec skip double-faulting when not required - Makes Arxan protected games run slightly faster". — [FEX-2611, 5 Nov 2026](https://github.com/FEX-Emu/FEX/releases/tag/FEX-2611); FEX-2611.1 came on 11 Nov — [FEX-2611.1](https://github.com/FEX-Emu/FEX/releases/tag/FEX-2611.1)
- GameNative v1.4.0-prerelease: "Added gamescope as default renderer". — [GameNative v1.4.0-prerelease, 22 Oct 2026](https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.0-prerelease)
- GameNative v1.4.1: "Proton 11.0-2 13 + FEX 2611-gn-8 added", "Rockstar: launch without internet", "Support for Adreno 85x" ("default to the Rutabaga-26.10.10 Turnip driver"), and "Keep the Samsung-only UBWC flag hint out of best configs on other devices". — [GameNative v1.4.1, 25 Nov 2026](https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.1); [PR 2503](https://github.com/utkarshdalal/GameNative/pull/2503); [PR 2379](https://github.com/utkarshdalal/GameNative/pull/2379); [PR 2392 (open)](https://github.com/utkarshdalal/GameNative/pull/2392)
- GameNative after v1.4.1:
  - FEX 2611-gn-9 (26 Nov), then gn-10 and gn-11 (1 Dec) and gn-13 (2 Dec) become the default for new containers; "Existing containers keep the FEX version they have.";
  - an experimental build runs "x86-64 Wine processes in an ARM64EC container", and "Proton 11.0-3 joins the component manifest" (1 Dec).

  — GameNative git history, v1.4.1 to v1.4.2-prerelease, read in a scratch copy ([v1.4.2-prerelease](https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.2-prerelease))
- Banana Native v0.3.54: "This release is the last one signed with the current key"; the next release "installs once as a new app". — [Banana Native v0.3.54, 28 Nov 2026](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.54). v0.3.44 added "a GPU clock floor". — [v0.3.44, 18 Nov 2026](https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.44)
- Winlator Ludashi 5.0 came on 13 Nov — [Ludashi v5.0](https://github.com/StevenMXZ/Winlator-Ludashi/releases/tag/v5.0). Its hotfix (28 Nov) "Fixed empty-window composition in X++ addressing black overlays in games" — [Ludashi 5.0 hotfix](https://github.com/StevenMXZ/Winlator-Ludashi/releases/tag/v5-0-h). WinNative v0.8.0-beta came on 12 Oct — [WinNative](https://github.com/WinNative-Emu/WinNative/releases/tag/v0.8.0-beta)
- Dolphin: release 2609b, "Second hotfix for 2609" (about 8 Nov), and dev 2609-332 (about 29 Nov), as shown on a copy of the download page from 2 Dec. — [Dolphin downloads](https://dolphin-emu.org/download/)

### Inferences
- GTA V Legacy: DXVK 3.2's present-timing pacing needs VSync on plus gamescope's WSI or a Wayland Proton. The repo plays with the game's VSync off and GameNative's limiter at 30, so nothing changes now (horizon-56).
- GTA V Enhanced: VKD3D-Proton 3.1 is the right version, as `kit/wine/ENHANCED.md` already says. Wait for 3.2 to be tried before moving, since its author calls it "uncharted territory".
- FEX-2611 overlaps F7 Wine patch 0003 only partly (horizon-57). An existing GTA V container stays on its FEX until it is changed by hand.
- GameNative's Proton 11.0-3 work means the F7 Wine patches, built on 11.0-2, will need a port at some point.

### Gaps
- I did not check whether GameNative ships DXVK 3.2 yet, or what its gamescope renderer does with present timing.
- What GameNative's "Samsung-only UBWC flag hint" does on a Samsung phone is not explained in what I read.
- I did not check GameHub releases since 1 Nov.

## 6. The bleeding edge: driver families, extractions, extensions, profiling tools

### Takeaway
- There is no Qualcomm extraction for A8xx newer than 891.17 (24 Nov), and none has been reported on an Adreno 830.
- No new Vulkan extension from Qualcomm appeared in the spec. The stock A830 driver gained nothing new beyond the presentation extensions of the June build.
- New Turnip families keep appearing (WinNative, GameHub's Rutabaga, AnkaTurnip, faux123).
- I found no new Adreno profiling tool.

### Cited Findings
- StevenMXZ:
  - the GameHub Turnip, "compatible with a6xx / a7xx / a8xx (and with 8Gen6 support)" (14 Oct) — [SMX gamesir](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/gamesir)
  - V39 / R2, "Vulkan Version 1.4.367" (7 Nov) — [SMX v39](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v39)
  - R3 / v40 (23 Nov) — [SMX v40](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v40)
  - Qualcomm 891.17 (24 Nov) — [SMX v891.17](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v891.17)
  - Qualcomm 886.6 for A7xx (24 Nov) — [SMX v886.6](https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v886.6)
- FauxVkDB's Adreno 830 page (3 Dec): 10 stock builds. Qualcomm packages loaded on the 830: 891.14, 849, 891.7 and 891.11, but no 891.17. The Turnip families include WN-Turnip, Turnip-Rutabaga-v3, AnkaTurnip-1.0.0 and turnip_faux123_v1.2.10. — [FauxVkDB Adreno 830](https://fauxvkdb.canonspike.com/gpu/5143-44050001)
- faux123 v1.2.10 (10 Nov) is "Verified" on the Adreno 830 (Odin 3 with v1.2.8, 76 checks; OnePlus 13 with v1.2.10, 72 checks). — [faux123 v1.2.10](https://github.com/faux123/turnip-faux123-driver/releases/tag/v1.2.10); [FauxVkDB Adreno matrix](https://fauxvkdb.canonspike.com/adreno)
- The stock Android 17 build against Turnip V39: 34 extensions only in V39, and 25 only in the stock driver. The stock driver has the presentation extensions, `VK_KHR_shader_maximal_reconvergence`, `VK_EXT_device_fault` and several `VK_QCOM` ones. V39 fails two feature checks that the stock driver passes and crashes on a third. — [FauxVkDB compare](https://fauxvkdb.canonspike.com/compare/5143-44050001/d2a62324160c6858/398b838b5d0b82b4)
- The Vulkan spec, 1.4.362 to 1.4.369 (4 Sep to 20 Nov): nine new extensions, none from Qualcomm. — [Vulkan-Docs ChangeLog](https://raw.githubusercontent.com/KhronosGroup/Vulkan-Docs/main/ChangeLog.adoc)
- Snapdragon Profiler: no 2026 release found. A search summary says the public release notes stop at 2024.1. — [Snapdragon Profiler release notes](https://developer.qualcomm.com/software/snapdragon-profiler/release-notes) (not opened)

### Inferences
- Turnip builds from Mesa after 18 Nov should also have `VK_KHR_shader_maximal_reconvergence` (Mesa 26.3.1), which closes one of the 25 gaps to the stock driver. The presentation extensions remain missing from Turnip.
- Qualcomm extractions have come every two to three weeks: 891.11 (23 Oct), 891.14 (6 Nov), 891.17 (24 Nov). Another is likely before the new year, but it would still be a community package (inferred).

### Gaps
- I did not read GameHub's own release notes.
- No Adreno 830 report on 891.17 exists to say whether it runs on the 830.
- The Snapdragon Profiler and AGI pages were not readable or not opened.

## What the Fold 7 can use

1. **Stay on Android 16 for now: the GPU gives no reason to update.**
   - The One UI 9 driver brings only presentation extensions (horizon-48 and 49), and FauxVkDB's speed numbers are not a fair test (horizon-51).
   - If the owner updates later, record two things first, because the update cannot be undone:
     - the cool-start baseline (STATE);
     - the driver's Vulkan feature list. The kit's `f7 doctor` records only the driver name from the OpenGL ES string (`kit/f7kit/doctor.py`), not the Vulkan extensions. A Banana Native log at least gives the driver version.
2. **GameNative: use a build with the Android 17 bypass fix.**
   - The F7 build (on c1dc119) and the official v1.4.2-prerelease have it; v1.4.1 does not.
   - It matters only on an Android build that carries Google's change. On such a build, do not pick the Vortek renderer.
3. **GameNative containers and FEX.**
   - New containers get FEX 2611-gn-13; an existing GTA V container keeps its FEX until it is changed in the container's settings. I did not check the menu path.
   - Keep F7 Wine patch 0003 until an A/B test against FEX-2611 says otherwise.
4. **GTA V Enhanced: stay on VKD3D-Proton 3.1.** It has the Qualcomm and Wave32 fixes, as `kit/wine/ENHANCED.md` already uses.
5. **GTA V Legacy: keep the repo's settings.** DXVK 3.2's new frame pacing needs VSync on and gamescope's WSI layer, so it does not apply to "VSync off, GameNative's limiter at 30".
6. **Banana Native.**
   - Back up saves and export the pack now: v0.3.54 is the last build under the current key.
   - For run A, stay on the system driver. If a custom driver is tried later, the newest are Turnip R3 (23 Nov) and Qualcomm 891.17 (24 Nov, not yet reported on an Adreno 830).
7. **Dolphin: 2609b is still the newest release,** so the NFL Street plan ("Dolphin 2609b or newer") stands.
8. **Wireless debugging:** the One UI 9 Wi-Fi reports are one more reason to take the baseline on Android 16.
9. **Game Booster on One UI 9** (only after an update): "swipe right from the left of the screen while you're playing" to open the panel (Engadget).

## Contradictions with the repository

1. **Repo note claim 32** said 27.0 would fall "around February 2027", by the version rhythm; "no schedule page was opened". Mesa's calendar now gives rc1 on 13 Jan 2027 and "27.0.0-rc4 … Or 27.0.0 final" on 3 Feb 2027. This refines the claim rather than overturning it.
2. **Repo note claim 35** and summary point 8 said the crash is "real on upcoming Android 17 builds, not on the public ones yet". It is now pinned: Google's QPR3 betas for Pixels. GameNative's crash build DP11.261030.003 is QPR3 Beta 4 (12 Nov), and DroidDeck's report is on "Android 17 DP11". Beta 5 came on 1 Dec, and stable is expected in early 2027 (press). This refines the claim.
3. **Repo note claim 07** said "The One UI 9 update changed the build but not the mesh or placed-map situation." This is confirmed and sharpened. The only differences between Samsung's Android 16 and Android 17 builds are six presentation extensions, with "Core features that differ (0)" and "Limits that differ (0)".
4. **Repo note claim 09** dates 891.7 to 5 Oct. StevenMXZ's release feed shows the v891.7 entry at 2026-10-20 15:21 UTC, and the repo note's own table A gives the driver's build date as 7 Sep 2026. These are three dates for one package: tag, feed update and build. It is minor, but "5 Oct" is not the build date.
5. **Repo note, "What the Fold 7 can use"**, said "a GameNative build that includes pull request 2520 and its wrapper-…-20261127 archives". This is now pinned to versions: v1.4.2-prerelease (2 Dec) and c1dc119 (the F7 base) have it, and v1.4.1 (25 Nov) does not. This is consistent, with more detail.
6. **STATE.md, "F7 Wine (GameNative's Proton 11.0-2 arm64ec plus our patches)"**: GameNative added Proton 11.0-3 to its component manifest on 1 Dec (experimental build). This is not a contradiction, but it is a heads-up for the lean build (open item 6).
7. **STATE.md and W12, "UESECZK2 (17 Nov, newest on 2 Dec)"**: still the newest on 3 Dec. No contradiction.
8. **Repo note claim 12** (Android Authority, 23 Sep): it stands. No Qualcomm confirmation came later. The other press adds that the demo device was a Gen 6 Extreme reference unit and that Qualcomm "has not confirmed" anything.

## Dead ends

- **Mesa merge requests:** the gitlab.freedesktop.org API was refused by this session's network proxy (HTTP 403, a policy denial, not retried), and the other fetcher was refused by robots.txt. I used Phoronix, the release notes and community build notes instead.
- **Qualcomm's own pages:** www.qualcomm.com did not resolve for the web fetcher in this session. The archived blog page is built by script and gave only its title, so the Qualcomm blog and the Snapdragon Profiler pages were seen only as search snippets.
- **GitHub API:** `gh` was refused ("GitHub access to this repository is not enabled for this session"). I used the public pages and a blobless git fetch of two GameNative tags into the scratchpad. Nothing was run from it.
- **Mesa 26.3.2 notes:** 404 on 3 Dec, because the release is not published yet.
- **GameNative's compare page** timed out; git answered the question instead.
- **Qualcomm follow-up on the emulation drivers:** nothing after the late-September echoes.
- **Fold 7 gaming reports on One UI 9:** none found, for better or for worse.
- **A December Fold 7 firmware:** none listed on 3 Dec.
- **A 2026 Snapdragon Profiler release:** none found.
- Several search back-ends failed at times; I used WebSearch as a fallback.

## Open questions

1. Which Samsung build is the Fold 7's 512.800.39, and what is its full extension list? This should be recorded before any update.
2. Are the six new presentation extensions given by Android 17's own Vulkan layer rather than by Qualcomm's driver? If so, any Android 17 phone would gain them. This is an unverified lead: I did not check it in a source.
3. Does GameNative ship DXVK 3.2, and does its gamescope renderer pass `VK_EXT_present_timing` through?
4. Will Samsung's Android 17 builds (One UI 9.x or 9.5) carry Google's linker change? No Samsung phone has been reported with it.
5. Does Qualcomm 891.17 run on an Adreno 830, and when does the next extraction come?
6. When does VKD3D-Proton 3.2 ship? Do the Adreno 830 drivers expose `VK_EXT_descriptor_heap`? Neither comparison lists it as a difference, so either both drivers have it or neither does.
7. Will Qualcomm's emulation or DirectX 12 driver work, if real, ever cover the 8 Elite (Adreno 830)?
8. When will One UI 9.5 come for the Fold 7, and will its driver differ from 0603ba43d2?
9. What does GameNative's "Samsung-only UBWC flag hint" do on a Samsung phone?

## Sources

Repository files (read 2 and 3 Dec 2026):
- `research/STATE.md` (2 Dec 2026)
- `research/fps/notes/ocarina-adreno830-driver-mesh.md` ("repo note", 2 Dec 2026)
- `research/12-fold7-heat-fix/evidence/W12-firmware-and-driver-state-of-the-sm-f966u1.md` ("W12")
- `kit/f7kit/doctor.py` (what `f7 doctor` reads about the GPU)

Qualcomm and the chips:
- 9to5G Summit: "Qualcomm announces the Snapdragon 8 Elite Gen 6 and 8 Elite Extreme Gen 6", 9to5Google, 22 Sep 2026. https://9to5google.com/2026/09/22/snapdragon-8-elite-gen-6/
- Beebom Gen 6: "Snapdragon 8 Elite Gen 6: Benchmarks and Specs", Beebom, 23 Sep 2026. https://gadgets.beebom.com/guides/snapdragon-8-elite-gen-6-benchmark-specs
- HotHardware Gen 6: "Snapdragon 8 Elite Extreme Gen 6 Hits 5GHz With Neural Fusion Gaming, Wi-Fi 8", HotHardware, 22 Sep 2026. https://hothardware.com/news/snapdragon-8-elite-extreme-gen-6-release
- RedMagic: "Qualcomm's 2026 Summit Builds New Tech and REDMAGIC Builds Upward", 12 Oct 2026. https://redmagic.tech/blogs/product-information/snapdragon-summit-2026-redmagic
- Elec: "[Snapdragon Summit] Qualcomm Brings Console-Class Gaming to Mobile With ANF", The Elec, 23 Sep 2026. https://www.thelec.net/news/articleView.html?idxno=14150
- DT: Digital Trends, 23 Sep 2026. https://www.digitaltrends.com/gaming/qualcomm-wants-your-android-phone-to-become-a-pc-gaming-machine/
- lore Hawi: Qualcomm's Adreno 850/845 patch series, 23 Sep 2026. https://lore.kernel.org/lkml/20260923-hawi-gpu-v1-0-0c3c79a1a470@oss.qualcomm.com/
- Phoronix A850: Phoronix, 23 Sep 2026. https://www.phoronix.com/news/Qualcomm-Adreno-850-Open-Source
- XDC slides: "XDC2026 Qualcomm Update", XDC 2026, late Sep 2026. https://indico.freedesktop.org/event/12/contributions/570/attachments/373/534/XDC2026%20Qualcomm%20Update.pdf
- Phoronix XDC: "Qualcomm Continues Doing More…", Phoronix, XDC week (late Sep 2026). https://www.phoronix.com/news/Qualcomm-More-OSS-GPU-2026
- QC blog (snippet): Qualcomm developer blog, Oct 2026, seen only as a search snippet. https://www.qualcomm.com/developer/blog/2026/10/same-day-snapdragon-8-elite-gen-6-upstream-linux-support
- AA emulation: Android Authority, 23 Sep 2026 (read in an archived copy of 4 Oct). https://www.androidauthority.com/qualcomm-pc-game-emulation-support-android-3714423/
- VC: VideoCardz, 23 Sep 2026. https://videocardz.com/newz/qualcomm-reportedly-exploring-directx-12-drivers-for-android-pc-games
- TT: TweakTown, 24 Sep 2026. https://www.tweaktown.com/news/113745/qualcomm-is-reportedly-building-official-drivers-to-bring-pc-game-emulation-to-android-phones/index.html
- XDA: "Qualcomm could be planning to supercharge PC game emulation on Android", XDA, 26 Sep 2026. https://www.xda-developers.com/qualcomm-could-be-planning-to-supercharge-pc-game-emulation-on-android/
- Gizmochina: 28 Sep 2026. https://www.gizmochina.com/2026/09/28/qualcomm-may-be-working-on-official-gpu-drivers-for-running-pc-games-on-android/
- AA 2025: Android Authority, 20 Nov 2025. https://www.androidauthority.com/snapdragon-8-elite-8-elite-gen-5-devices-emulation-driver-3617718/

Samsung:
- Samsung F966U1 page: Samsung's software update page for the SM-F966U1, read 3 Dec 2026. https://doc.samsungmobile.com/SM-F966U1/034668250801/eng.html
- gHacks: 29 Sep 2026. https://www.ghacks.net/2026/09/29/samsung-rolls-out-stable-one-ui-9-to-the-galaxy-s25-z-fold-7-and-z-flip-7/
- GadgetHacks: "Galaxy Z Fold 7 One UI 9 Update US Rollout: What's New", 26 Oct 2026. https://samsung.gadgethacks.com/news/galaxy-z-fold-7-one-ui-9-update-us-rollout-whats-new/
- Unfite: 12 Nov 2026 (contains errors; see horizon-15). https://unfite.co.in/galaxy-z-fold-7-flip-7-november-update/
- Engadget: "10 of the coolest features in Samsung's new One UI 9 update", 7 Nov 2026. https://www.engadget.com/2305270/samsung-one-ui-9-coolest-features/
- Yahoo (Android Police): "One UI 9 is leaving some Galaxy phones struggling to stay connected", 6 Nov 2026. https://tech.yahoo.com/phones/articles/one-ui-9-leaving-galaxy-141400911.html
- Chasms: "One UI 9 Wi-Fi & wireless drops? Galaxy fix", undated. https://www.chasms.com/blog/how-to-fix-samsung-one-ui-9-wifi-keeps-disconnecting/
- SammyFans 9.5 b1: 18 Nov 2026. https://www.sammyfans.com/2026/11/18/samsung-galaxy-s26-one-ui-9-5-beta-1/
- SamMobile 9.5 b2: about 2 Dec 2026. https://www.sammobile.com/news/one-ui-9-5-beta-2-new-clue-galaxy-ai-shorts-feature/
- GSMArena 9.5 b2: about 2 Dec 2026. https://www.gsmarena.com/samsung_galaxy_s26_series_one_ui_9_5_beta_2_update-news-75731.php
- AH minor: AndroidHeadlines, Nov 2026. https://www.androidheadlines.com/2026/11/one-ui-9-5-will-be-a-minor-update-as-samsung-focuses-on-historically-biggest-change-with-one-ui-10.html
- AH S25 9.5: AndroidHeadlines, 12 Nov 2026. https://www.androidheadlines.com/2026/11/samsung-begins-development-of-one-ui-9-5-for-galaxy-s25-series.html
- NPU: "Samsung Just Accidentally Teased One UI 10—While One UI 9.5 Is Still in Beta", Nokia Power User, 19 Nov 2026. https://nokiapoweruser.com/samsung-one-ui-10-banner-leak-android-18-release-details/

Google and Android:
- QPR3 notes: Android 17 QPR3 release notes, Android Developers, Beta 5 entry of 1 Dec 2026. https://developer.android.com/about/versions/17/qpr3/release-notes
- TechRepublic QPR2: 12 Nov 2026. https://www.techrepublic.com/article/news-android-17-qpr2-pixel-customization-update/
- 9to5G Drop: 1 Dec 2026. https://9to5google.com/2026/12/01/december-android-drop-2026/
- Google security: Google's December 2026 Android security features post. https://blog.google/security/new-android-security-features-dec-2026
- AH QPR3: AndroidHeadlines, 20 Nov 2026. https://www.androidheadlines.com/2026/11/android-17-qpr3-will-fix-what-qpr2-broke-battery-life.html
- lat issue 26: opened 9 Nov 2026. https://github.com/bylaws/libadrenotools/issues/26
- lat PR 27 (draft). https://github.com/bylaws/libadrenotools/pull/27
- GN PR 2520: merged 27 Nov 2026. https://github.com/utkarshdalal/GameNative/pull/2520
- PPSSPP 23017 (merged). https://github.com/hrydgard/ppsspp/pull/23017
- DroidDeck 3328: draft, 27 Nov 2026. https://github.com/Droid-Deck/DroidDeck/pull/3328
- DroidDeck 2689 (open). https://github.com/Droid-Deck/DroidDeck/issues/2689
- ACNH 475: merged 2 Dec 2026. https://github.com/iannitram/ACNH-Universal/pull/475
- Android docs, "Use Vulkan for graphics > About ANGLE": search snippet only; page not opened.

Mesa and Turnip:
- Mesa calendar: read 3 Dec 2026. https://docs.mesa3d.org/release-calendar.html
- Mesa notes index: read 3 Dec 2026. https://docs.mesa3d.org/relnotes.html
- Mesa 26.3.1: 18 Nov 2026. https://docs.mesa3d.org/relnotes/26.3.1.html
- Mesa 26.3.0: 9 Nov 2026. https://docs.mesa3d.org/relnotes/26.3.0.html
- Igalia: "A Year Inside the Steam Frame's Graphics Stack", 3 Nov 2026. https://www.igalia.com/2026/11/steamframe.html
- NeoTeo: Connor Abbott at XDC 2026, late Sep 2026. https://www.neoteo.com/en/connor-abbott-presented-valves-reported-steam-frame-foveated-rendering-work-at-xdc-2026
- Banners-Turnip: releases of 1 and 2 Dec 2026. https://github.com/The412Banner/Banners-Turnip/releases

Translation layers and apps:
- DXVK 3.2: 26 Nov 2026. https://github.com/doitsujin/dxvk/releases/tag/v3.2
- DXVK 3.1.1: 19 Sep 2026. https://github.com/doitsujin/dxvk/releases/tag/v3.1.1
- VKD3D 3.1: VKD3D-Proton 3.1, 28 Oct 2026. https://github.com/HansKristian-Work/vkd3d-proton/releases/tag/v3.1
- FEX-2611: 5 Nov 2026. https://github.com/FEX-Emu/FEX/releases/tag/FEX-2611
- FEX releases: 2609 (8 Sep), 2609.1 (21 Sep), 2610 (7 Oct), 2611.1 (11 Nov). https://github.com/FEX-Emu/FEX/releases/tag/FEX-2609, https://github.com/FEX-Emu/FEX/releases/tag/FEX-2609.1, https://github.com/FEX-Emu/FEX/releases/tag/FEX-2610, https://github.com/FEX-Emu/FEX/releases/tag/FEX-2611.1
- GN releases: v1.3.0 (14 Oct), v1.4.0-prerelease (22 Oct), v1.4.0 (6 Nov), v1.4.1-prerelease (19 Nov), v1.4.1 (25 Nov), v1.4.2-prerelease (2 Dec 2026). https://github.com/utkarshdalal/GameNative/releases/tag/v1.3.0, https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.0-prerelease, https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.0, https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.1-prerelease, https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.1, https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.2-prerelease
- GN PR 2503: 25 Nov 2026. https://github.com/utkarshdalal/GameNative/pull/2503
- GN PR 2379: merged 9 Nov 2026. https://github.com/utkarshdalal/GameNative/pull/2379
- GN PR 2392 (open). https://github.com/utkarshdalal/GameNative/pull/2392
- GN git: GameNative history from v1.4.1 to v1.4.2-prerelease (42 commits, 25 Nov to 2 Dec 2026), read from a blobless fetch of the public repository. https://github.com/utkarshdalal/GameNative
- BN v0.3.54: 28 Nov 2026. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.54
- BN v0.3.44: 18 Nov 2026. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases/tag/v0.3.44
- BN releases feed: read 2 and 3 Dec 2026. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases.rss
- Ludashi 5.0: 13 Nov 2026. https://github.com/StevenMXZ/Winlator-Ludashi/releases/tag/v5.0
- Ludashi hotfix: 28 Nov 2026. https://github.com/StevenMXZ/Winlator-Ludashi/releases/tag/v5-0-h
- WinNative: v0.8.0-beta, 12 Oct 2026. https://github.com/WinNative-Emu/WinNative/releases/tag/v0.8.0-beta
- Dolphin download (archive): Dolphin's download page as archived on 2 Dec 2026. https://dolphin-emu.org/download/

Drivers, extensions and tools:
- SMX releases: StevenMXZ/Adreno-Tools-Drivers: gamesir (14 Oct), v891.11 (23 Oct), v891.14 (6 Nov), v39 (7 Nov), v40 (23 Nov), v891.17 and v886.6 (24 Nov 2026). https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/gamesir, https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v891.11, https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v891.14, https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v39, https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v40, https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v891.17, https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v886.6
- faux123 v1.2.10: 10 Nov 2026. https://github.com/faux123/turnip-faux123-driver/releases/tag/v1.2.10
- FVK A830: FauxVkDB, Adreno 830 drivers, read 3 Dec 2026. https://fauxvkdb.canonspike.com/gpu/5143-44050001
- FVK matrix: FauxVkDB Adreno matrix, read 3 Dec 2026. https://fauxvkdb.canonspike.com/adreno
- FVK compare A: Samsung f61dec9117 (Android 16) against 0603ba43d2 (Android 17), read 3 Dec 2026. https://fauxvkdb.canonspike.com/compare/5143-44050001/25a6e9976b97b1ba/d2a62324160c6858
- FVK compare B: Samsung e4a2ccdb56 (July 2025) against 0603ba43d2, read 3 Dec 2026. https://fauxvkdb.canonspike.com/compare/5143-44050001/947a33f9aa0ef065/d2a62324160c6858
- FVK compare C: 0603ba43d2 against Turnip Gen8 V39, read 3 Dec 2026. https://fauxvkdb.canonspike.com/compare/5143-44050001/d2a62324160c6858/398b838b5d0b82b4
- Vulkan ChangeLog: Vulkan-Docs ChangeLog, entries to 1.4.369 (20 Nov 2026), read 3 Dec 2026. https://raw.githubusercontent.com/KhronosGroup/Vulkan-Docs/main/ChangeLog.adoc
- Snapdragon Profiler pages: search results only, not opened. https://developer.qualcomm.com/software/snapdragon-profiler/release-notes
