# Verification: Adreno 830 news and horizon

Checked 3 December 2026 against the notes in `horizon.md`.
Every row below comes from a page opened in this session. Nothing is from memory. The sweep runs to 03:15 UTC on 3 December 2026.

Result in one paragraph: 48 rows checked: 45 of the note's numbered claims, plus three statements from its summary, timeline and "What the Fold 7 can use". 38 are confirmed, 8 are corrected (09, 18, 23, 38, 42, 47, the 891.7 dates, and item 2 of "What the Fold 7 can use"), 2 are not confirmed (02, 53), and none is refuted. Some confirmed rows were re-opened only in part, and each of those says which part.

The finding that matters most is that the phone's own driver, 512.800.39 (`0x80320027`), is none of the Samsung builds FauxVkDB compares:
- the July 2025 build e4a2ccdb56 reports 512.800.1;
- the Android 16 build f61dec9117 and the Android 17 build 0603ba43d2 both report 512.800.64.

These come from the raw report JSONs of Galaxy S25 Ultra phones. So "One UI 9 adds six presentation extensions and nothing else" was measured on S25 builds. For this phone it is a bracket of six to seven presentation extensions, none of them for drawing, not a measurement. Record the phone's own Vulkan extension list before any update.

The most urgent practical finding is new. The GameNative change that fixes the Android 17 crash (#2520) left GameNative with the 20261127 wrapper archives, which the F7 APK's base c1dc119 uses. In a fork's test on 1 December, those archives failed to load the GPU driver on a Samsung Galaxy Tab S12+ (Android 16, Mali GPU) until the fork patched one library dependency. Nobody has tried this on an Adreno phone, so check the F7 APK's first log for "Found no drivers".

The 2–3 December sweep found nothing that changes the Fold 7's GPU: no December firmware, no Mesa 26.3.2 and no word from Qualcomm.

## Verdicts

| id | verdict | what the source actually says | URL | date |
|---|---|---|---|---|
| horizon-01 | confirmed | "A “rearchitected” Adreno GPU offers 35% improved GPU performance and 40% power efficiency improvement over the Gen 5." On the Extreme: "GPU performance improves 44% compared to last year. There’s also 18 MB of High Performance Memory that compared to last generation offers a 12% power improvement." These are Qualcomm's figures, with no method given. | https://9to5google.com/2026/09/22/snapdragon-8-elite-gen-6/ | 2026-09-22 |
| horizon-02 | not confirmed | Beebom was not re-opened. Its "matrix cores only on the Extreme" fits 9to5Google ("On the Extreme, there are AI-dedicated Adreno matrix cores") and Qualcomm's patch (the Adreno 845 "doesn't have the MALU block"). Its "without any HPM" is contradicted by HotHardware (Internet Archive copy of 27 Nov): "The standard Snapdragon 8 Elite Gen 6 uses a next-generation Adreno GPU (no name given) with Qualcomm's high-performance memory architecture", and "The Extreme model's GPU also includes the full 18MB of Adreno High Performance Memory." | https://9to5google.com/2026/09/22/snapdragon-8-elite-gen-6/ ; https://hothardware.com/news/snapdragon-8-elite-extreme-gen-6-release | 2026-09-22 |
| horizon-03 | confirmed | 9to5Google: "For gaming, Adreno Neural Fusion uses the new GPU matrix cores for AI super-resolution and frame generation, which makes possible up to 40% power savings in supported games." HotHardware: "The new Adreno architecture uses three GPU slices". | https://9to5google.com/2026/09/22/snapdragon-8-elite-gen-6/ ; https://hothardware.com/news/snapdragon-8-elite-extreme-gen-6-release | 2026-09-22 |
| horizon-05 | confirmed | lore.kernel.org refuses automated readers (robots.txt), so I read the cover letter as Phoronix quotes it: "It shares the ADRENO_8XX_GEN2 family and slice architecture with A840, but has many architectural improvements. There is a new block Matrix core (MALU) which helps to accelerate certain compute workloads."; "Maili GPU (Adreno 845) is very similar to A850, except that it doesn't have the MALU block."; "We will post the Mesa support and linux-firmware support soon. MALU support will be brought in separately along with its support in Mesa."; "validated offscreen testcases that render basic triangles, glmark2-offscreen etc." The dri-devel archive of patch 09/15, "drm/msm/a8xx: Add Adreno 845 support", has "(A850), except that it doesn't have a MALU unit." Neither names the Adreno 830. | https://www.phoronix.com/news/Qualcomm-Adreno-850-Open-Source ; https://lists.freedesktop.org/archives/dri-devel/2026-September/599461.html | 2026-09-23 |
| horizon-06 | confirmed | The slides' platform table has "Hawi / a850 / DCP v7.5-v7.6? v7.4 v26.3?", "Maili / a845 / DCP v7.5-v7.6? v7.4 v26.3?" and "Kaanapali / a840 / DPU 13.0 v7.0 v6.19 v26.0", and no Adreno 830 row. The slides also say "Gen8 (a8xx, x2-*) support!", "Rusticl enabled by default, cl3.1", "First devices: a702 (June 2026)" and "Upcoming devices: a8xx (prob a840?)". Future items include "GPU fwsched" and "MALU". | https://indico.freedesktop.org/event/12/contributions/570/attachments/373/534/XDC2026%20Qualcomm%20Update.pdf | XDC 2026 (late Sep) |
| horizon-09 | corrected | VideoCardz: "tested Cyberpunk 2077 and Black Myth: Wukong in DirectX 12 mode on a Snapdragon 8 Elite Extreme Gen 6 reference device. Both games ran, though Geekerwan did not give performance figures for either test."; "Geekerwan says Qualcomm staff told the channel that the company has begun developing drivers for this use case". TweakTown agrees: "No frame-rate or performance figures were declared for either test". XDA disagrees: "In Geekerwan's tests (check the video out below), both high-end PC games averaged just over 30fps." Its summary line says "a demo on an engineering phone hit roughly 30fps". GSMArena names the chip differently: a "Snapdragon 8 Elite Gen 6 reference device". | https://videocardz.com/newz/qualcomm-reportedly-exploring-directx-12-drivers-for-android-pc-games ; https://www.tweaktown.com/news/113745/qualcomm-is-reportedly-building-official-drivers-to-bring-pc-game-emulation-to-android-phones/index.html ; https://www.xda-developers.com/qualcomm-could-be-planning-to-supercharge-pc-game-emulation-on-android/ ; https://www.gsmarena.com/qualcomm_may_be_adding_directx_12_support_on_its_flagship_snapdragon_chips-news-74774.php | 2026-09-23 to 2026-09-26 |
| horizon-10 | confirmed (two of the three sources re-opened) | TweakTown: "Qualcomm has not confirmed the plans, performance, supported devices, or release timing"; "the device used in testing the two games was an internal engineering reference unit"; "for now it is an unconfirmed claim relayed by Geekerwan rather than an official Qualcomm announcement". XDA has the note's quote word for word: "I unfortunately didn't hear any mention of DirectX 12 officially coming to the Snapdragon 8 Elite Gen 6 series. During a media Q&A, Qualcomm offered a somewhat indirect answer when asked." The Android Authority sentence was not re-opened. | TweakTown and XDA, as above | 2026-09-24 ; 2026-09-26 |
| horizon-11 | confirmed (as an absence) | Four searches on 3 Dec found nothing from Qualcomm about the emulation driver after late September. Two looked for Qualcomm and DirectX 12 news, two for a Qualcomm Adreno driver update in December. Gizmochina was not re-opened. | (web searches) | 2026-12-03 |
| horizon-13 | confirmed (re-read twice) | Samsung's page, at about 02:48 and again at 03:11 UTC on 3 Dec: "Build Number : F966U1UESECZK2", "Android version : C(Android 17)", "Release Date : 2026-11-17", "Security patch level : 2026-11-05", "• Security The device is protected with improved security." Nothing newer is listed. | https://doc.samsungmobile.com/SM-F966U1/034668250801/eng.html | 2026-11-17 |
| horizon-14 | confirmed (on Samsung's own page) | "Build Number : F966U1UEUCCZIH", "Android version : C(Android 17)", "Release Date : 2026-10-06", "Security patch level : 2026-09-05", "One UI 9". GadgetHacks and gHacks were not re-opened. | Samsung page, as above | 2026-10-06 |
| horizon-15 | confirmed (Samsung part) | "Build Number : F966U1UEUDCZJB", "C(Android 17)", "Release Date : 2026-11-05", "Security patch level : 2026-10-05", "• Stability and reliability Device behavior has been improved." CZK2 lists only "• Security". Neither build mentions the GPU. Unfite was not re-opened. | Samsung page, as above | 2026-11-05 ; 2026-11-17 |
| horizon-17 | confirmed (one nuance) | Android Police, on Yahoo: "many Galaxy users are reporting issues with Wi-Fi and mobile data connectivity"; "almost all popular Galaxy devices seem to be affected, including the Galaxy Z Fold 7"; "for one Galaxy Z Fold 7 owner on T-Mobile, Wi-Fi itself worked fine, but Wi-Fi calling stopped working after the update"; "Samsung has not yet acknowledged the issue". Chasms: "Wi-Fi calling that stopped working on T-Mobile (a Galaxy Z Fold 7 owner)". So the one named Fold 7 case is about Wi-Fi calling, not Wi-Fi itself. | https://tech.yahoo.com/phones/articles/one-ui-9-leaving-galaxy-141400911.html ; https://www.chasms.com/blog/how-to-fix-samsung-one-ui-9-wifi-keeps-disconnecting/ | 2026-11-06 ; undated |
| horizon-18 | corrected | SammyFans (18 Nov) covers the Beta for the "Galaxy S26, S26+, and S26 Ultra". The same page, later updated, has the Beta 2 sentence: "The new firmware carries build version ZZKU and weighs in at 1,498.58 MB. It bumps the Android security patch level to 5 December 2026 across the Galaxy S26, S26+, and Galaxy S26 Ultra." SamMobile gives only the date ("the second beta Samsung released on December 2"); its article does not contain the ZZKU sentence. Android Authority (search snippet): "the US, India, South Korea, Germany, and the UK. Poland is also part of the beta program", "around 1.5GB", "December 5, 2026 security patch". The "minor" quote is from AndroidHeadlines of 9 Nov, quoting Ice Universe; the same article says "One UI 9.5 in Q1 next year. That hasn’t been confirmed". The S25 build S938BXXUDEZKG was not re-checked. | https://www.sammyfans.com/2026/11/18/samsung-galaxy-s26-one-ui-9-5-beta-1/ ; https://www.sammobile.com/news/one-ui-9-5-beta-2-new-clue-galaxy-ai-shorts-feature/ ; https://www.androidauthority.com/samsung-galaxy-s26-one-ui-9-5-beta-2-3742096 ; https://www.androidheadlines.com/2026/11/one-ui-9-5-will-be-a-minor-update-as-samsung-focuses-on-historically-biggest-change-with-one-ui-10.html | 2026-11-09 to 2026-12-02 |
| horizon-19 | confirmed | Nokia Power User's table: "One UI 9.5", "Android 17", "Active Beta (Galaxy S26 series)", "Early 2027"; "One UI 10", "Android 18", "July or August 2027". These are press expectations, not Samsung dates. | https://nokiapoweruser.com/samsung-one-ui-10-banner-leak-android-18-release-details/ | 2026-11-19 |
| horizon-20 | confirmed | Google's release notes list five betas, and none of their fixed-issue lists names a graphics or linker item. Beta 5: "December 1, 2026", "DP11.261109.008", patch "2026-11-05". Beta 4: "November 12, 2026", "DP11.261030.003", patch "2026-10-05". Beta 3: "October 29, 2026", "DP11.261016.003 DP11.261016.004". Beta 2: "October 20, 2026", "DP11.261002.005". Beta 1: "October 2, 2026", "DP11.260918.005 DP11.260918.006". | https://developer.android.com/about/versions/17/qpr3/release-notes | 2026-12-01 |
| horizon-21 | confirmed | PR 2520: "On Android 17 beta (Pixel 10 Pro XL, `mustang:17/DP11.261030.003`) the app stops 1 s after start with `SIGILL / ILL_ILLOPC` at `libdl.so+0x1058`, called from `libextras.so` inside `call_constructors`". The build is QPR3 Beta 4's "DP11.261030.003". The PR was tested on an "AYN Odin 3 (Android 15, Adreno 830, CPU with BTI)" and a Retroid Pocket 6 (Android 13). | https://github.com/utkarshdalal/GameNative/pull/2520 ; QPR3 notes, as above | 2026-11-27 ; 2026-11-12 |
| horizon-23 | corrected (one quote) | The libadrenotools fix, PR 27, is still a "Draft". Issue 26, "Incompatibility with upcoming Android 17", is "Open". PPSSPP's #23017, "Android: Stop linkernsbypass from running at load; no custom drivers on 17+", is "Merged". The last upstream commit is "Update linkernsbypass" of 2024-09-10 15:17 UTC, and liblinkernsbypass also last changed on 2024-09-10. ACNH-Universal's PR 475 was merged on 2 Dec (commit e59fedd), but it does not contain "The upstream is unmaintained (last commit 2024-09-10), so these will not land soon." It says the two upstream fixes are "both open and unmerged; the upstream has had no commit since 2024-09-10", and adds "No NDK build ran." and "No device run." DroidDeck was not re-opened. | https://github.com/bylaws/libadrenotools/pull/27 ; https://github.com/bylaws/libadrenotools/commits/master.atom ; https://github.com/iannitram/ACNH-Universal/pull/475 | 2024-09-10 ; 2026-12-02 |
| horizon-24 | confirmed | Compare pages: "c1dc119 is up to date with all commits from 7a79381" and "v1.4.2-prerelease is up to date with all commits from 7a79381". v1.4.1...7a79381 shows "13 commits", so v1.4.1 does not have it. In the commit feed, c1dc119 is dated 2026-11-30 12:17 UTC (GNAudio, #2476). | https://github.com/utkarshdalal/GameNative/compare/c1dc119...7a79381 ; https://github.com/utkarshdalal/GameNative/compare/v1.4.2-prerelease...7a79381 ; https://github.com/utkarshdalal/GameNative/compare/v1.4.1...7a79381 | 2026-11-27 to 2026-12-02 |
| horizon-25 | confirmed | PR 2520: "`libvortekrenderer.so` also contains this constructor and has no source in this repo. It still crashes on such a build when the Vortek renderer component loads it. It is not loaded at app start."; "Android 17 is not tested. No test device here runs it."; "Custom drivers on an Adreno device with Android 17 are unverified." | https://github.com/utkarshdalal/GameNative/pull/2520 | 2026-11-27 |
| summary 4: no Samsung build has the crash | confirmed (as an absence) | Two searches on 3 Dec found no report from a Samsung phone. One combined SIGILL, libdl.so, Samsung, One UI 9 and linkernsbypass; the other combined the Android 17 custom-driver crash with Samsung and adrenotools. | (web searches) | 2026-12-03 |
| horizon-28 | confirmed | AndroidHeadlines: "All this looks promising for Android 13 QPR3, which is an upcoming stable build. It is expected to drop in early 2027". The "13" is a slip for 17: the title reads "Android 17 QPR3 Will Fix What QPR2 Broke — Battery Life". | https://www.androidheadlines.com/2026/11/android-17-qpr3-will-fix-what-qpr2-broke-battery-life.html | 2026-11-20 |
| horizon-30 | confirmed | The calendar has 26.3.2 on 2026-12-02 and 26.3.8 on 2027-02-24, with "This is the last planned release of the 26.3.x series." It has 27.0.0-rc1 on 2027-01-13 and 27.0.0-rc4 on 2027-02-03, with "Or 27.0.0 final." | https://docs.mesa3d.org/release-calendar.html | read 2026-12-03 |
| horizon-31 | confirmed (still true at 03:11 UTC) | The index starts with "26.2.8 release notes" and "26.3.1 release notes", and relnotes/26.3.2.html returns HTTP 404. The mesa-announce archive for November ends "Wed Nov 25 15:05:31 UTC 2026" with 26.3.1 and 26.2.8; the December archive returns 404. | https://docs.mesa3d.org/relnotes.html ; https://lists.freedesktop.org/archives/mesa-announce/2026-November/date.html | read 2026-12-03 |
| horizon-32 | confirmed | "Mesa 26.3.1 Release Notes / 2026-11-18". Under "New features" it says "None"; the extension is in the change list. The Turnip lines are "tu: Advertise VK_KHR_shader_maximal_reconvergence", "tu: Lower terminate to demote in fragment shaders" and "tu: Disable LRZ for imported depth images". | https://docs.mesa3d.org/relnotes/26.3.1.html | 2026-11-18 |
| horizon-33 | confirmed (date and one line re-checked) | "Mesa 26.3.0 Release Notes / 2026-11-09"; "ci: add Qualcomm LAVA lab". The other lines were not re-checked. | https://docs.mesa3d.org/relnotes/26.3.0.html | 2026-11-09 |
| summary 5 and forward look: no Turnip mesh shaders upstream | confirmed | Banners-Turnip v27.0.0-20261202 is built from Mesa main 3d0986d and "checked by CI, not tested on a device". Its Standard build is "Mesa main plus Every driver above. No GPU-specific patches, no mesh shaders, no wave32." Mesh shaders come only in its A8xx build, as WinNative's "0001-tu-Emulate-VK_EXT_mesh_shader-with-compute.patch". Phoronix's feed for 30 Nov to 2 Dec has no Mesa, Turnip or Adreno story. | https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261202 ; https://www.phoronix.com/rss.php | 2026-12-02 |
| horizon-34 | confirmed (except one figure) | On the Steam Frame, Turnip "is used instead of Qualcomm’s proprietary Vulkan driver". Igalia also writes "the gap has been bridged and in many cases Turnip is now faster than the proprietary driver", and gpu-trace-perf "integrated snapshot testing using it into pre-merge CI for Mesa 3D". The Adreno 730 case: "Someone running Turnip on an Adreno 730 phone reported that changing one register value nearly doubled their frame rate." "168 changes" was not in the passages I read, so it is neither confirmed nor refuted. | https://www.igalia.com/2026/11/steamframe.html | 2026-11-03 |
| horizon-36 | confirmed | DXVK 3.2 was released on 2026-11-26 at 16:02 UTC. Its notes say: "If sufficiently supported by the compositor and graphics driver, VK_EXT_present_timing can now be used to achieve more consistent frame pacing"; "Vertical synchronization **must** be enabled for this to work in all cases."; "This feature **requires** using either a recent Gamescope build with `ENABLE_GAMESCOPE_WSI=1`, or a Wayland-enabled Proton build (e.g. Proton-GE) on top of a Wayland compositor with support for the `commit-timing-v1` protocol"; "XWayland as well as Windows do not sufficiently support timing". | https://github.com/doitsujin/dxvk/releases/tag/v3.2 | 2026-11-26 |
| horizon-37 | confirmed | "Improved VRAM eviction logic. This should help performance in various games on VRAM-constained setups."; "Disabled `VK_EXT_descriptor_heap` on AMD's Windows driver due to reported issues." DXVK 3.1.1 came out on 2026-09-19 at 11:33 UTC. | https://github.com/doitsujin/dxvk/releases/tag/v3.2 ; https://github.com/doitsujin/dxvk/releases.atom | 2026-11-26 ; 2026-09-19 |
| horizon-38 | corrected (the conclusion drawn, not the quotes) | The quotes are right: "Steam Frame is now a supported platform, so various fixes catering to QCOM hardware have been added, and aarch64 builds are supported."; "Add various workarounds to make it easier to use AMD GCN hardware and QCOM hardware with games that assumes Wave32 is supported."; `VK_EXT_descriptor_heap` "is unfortunately not enabled by default in this release due to driver quality concerns"; "the last "stable" release before plunging into uncharted territory". But the Steam Frame runs Turnip, which "is used instead of Qualcomm’s proprietary Vulkan driver" (Igalia). So summary point 6's "That is good for GTA V Enhanced" has not been tested on the Fold 7's Qualcomm driver. | https://github.com/HansKristian-Work/vkd3d-proton/releases/tag/v3.1 ; https://www.igalia.com/2026/11/steamframe.html | 2026-10-28 ; 2026-11-03 |
| horizon-39 | confirmed | FEX-2611 came out on 2026-11-05 at 19:01 UTC: "This gives around a 1.9x perf improvement for heavy SHA code which some games use"; "Have arm64ec skip double-faulting when not required - Makes Arxan protected games run slightly faster"; "Inline 128-bit division". The feed dates the others: FEX-2609 2026-09-08, FEX-2609.1 09-21, FEX-2610 10-07 and FEX-2611.1 11-11 ("This is just a minor stable release bump"). There was no FEX-2612 at about 02:50 UTC on 3 Dec. | https://github.com/FEX-Emu/FEX/releases/tag/FEX-2611 ; https://github.com/FEX-Emu/FEX/releases.atom | 2026-11-05 |
| horizon-40 | confirmed (v1.3.0 not re-checked) | Feed: v1.4.2-prerelease 2026-12-02 15:24 UTC; v1.4.1 11-25 14:36; v1.4.1-prerelease 11-19 06:48; v1.4.0 11-06 12:39. v1.4.0-prerelease came on 10-22 at 16:29: "Potential breaking change: Added gamescope as default renderer - native performance, automatic upscaling, HDR, and ReShade". | https://github.com/utkarshdalal/GameNative/releases.atom | 2026-10-22 to 2026-12-02 |
| horizon-41 | confirmed (PR 2392's state not re-checked) | "Proton 11.0-2 13 + FEX 2611-gn-8 added, fixes Castlevania: Belmont's Curse using known config"; "Rockstar: launch without internet" (#2491); "Support for Adreno 85x in #2503"; "Keep the Samsung-only UBWC flag hint out of best configs on other devices" (#2379). | https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.1 | 2026-11-25 |
| horizon-42 | corrected (summary point 6's wording) | The commit feed has these four changes. "Experimental build: x86-64 Wine processes in an ARM64EC container (#2548)", 2026-12-01 12:07 UTC: "A per-game switch for Steam games starts the game directory's 64-bit programs as x86-64 Wine processes under FEX"; "Proton 11.0-3 joins the component manifest"; "1 parent c1dc119". #2549, 12-01 14:09: "FEX 2611-gn-10 in the manifest and the default for new containers", with "Existing containers keep the FEX version they have; 2611-gn-9 stays in the manifest." #2550 makes gn-11 the default (12-01 16:06). #2552, 12-02 07:00: "FEX 2611-gn-13 in the manifest and the default for new containers". The experimental part is running x86-64 Wine; summary 6's "an experimental Proton 11.0-3 build" runs the two together. gn-9's date, #2519 and #2532 were not re-checked. | https://github.com/utkarshdalal/GameNative/commits/master.atom ; https://github.com/utkarshdalal/GameNative/commit/34f3bddd13d811b58862bc1869991a04cb50f9dc | 2026-12-01 ; 2026-12-02 |
| horizon-43 | confirmed | v0.3.54, 2026-11-28 14:10 UTC: "Updates are moving to a new lead maintainer. The next Banana Native release is built and signed by the new maintainer from now on. It installs once as a new app and receives updates from there. Previous versions keep working. This release is the last one signed with the current key". v0.3.55-preview (13:47 UTC) carries the same notice. Nothing newer when read on 3 Dec. v0.3.44 was not re-opened. | https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases.rss | 2026-11-28 |
| horizon-44 | confirmed | "Winlator Ludashi 5.0" came on 2026-11-13 (00:04 UTC) and "Winlator Ludashi 5.0 (Hotfix)" on 11-28 (23:54): "Fixed empty-window composition in X++ addressing black overlays in games". WinNative v0.8.0-beta (2026-10-12 11:19 UTC) is still the newest. In Dolphin's tag feed the newest is "2609b", 2026-11-08 01:16 UTC; the download-page copy shows "2609b", "3 weeks, 3 days ago", "Second hotfix for 2609". | https://github.com/StevenMXZ/Winlator-Ludashi/releases.atom ; https://github.com/WinNative-Emu/WinNative/releases.atom ; https://github.com/dolphin-emu/dolphin/tags.atom ; https://dolphin-emu.org/download/ | 2026-10-12 to 2026-11-28 |
| horizon-45 | confirmed (for the dates checked) | "Qualcomm driver v891.17", 2026-11-24 16:44 UTC: "Qualcomm Driver v891.17 for Adreno A8xx Credits to OnickerMeow". "Qualcomm driver v886.6", 11-24 18:10: "for Adreno A7xx (android 13 or newer)". "Turnip v27.0.0-R3" (tag v40), 11-23 13:21. v891.14 on 11-06 at 00:23. v891.11 on 10-23 at 21:58, "extracted from Xiaomi sources". Nothing newer on 3 Dec. The 14 Oct and 7 Nov entries were not re-opened. | https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases.atom | 2026-10-23 to 2026-11-24 |
| horizon-46 | confirmed | Read twice on 3 Dec. "Drivers the devices came with (stock) 10". 0603ba43d2 runs "On: Samsung Galaxy Z Fold7, Samsung Galaxy S25, Samsung Galaxy S25 Ultra" (three S25 Ultra entries), with "68 pass, 1 fail of 69 checks", "11 reports" and "Latest 2026-11-29 11:23 UTC". "Drivers from the chip makers, loaded in place of the stock one 4": v891.14 (OnePlus 13, "Latest 2026-11-14 16:20 UTC"), Qualcomm_849_adpkg, Qualcomm-891.7 (Xiaomi 15) and 891.11; no 891.17. "Community-built drivers (Turnip) 29", among them WN-Turnip-1.19 and 1.16, Turnip-Rutabaga-v3, AnkaTurnip-1.0.0 and turnip_faux123_v1.2.10. | https://fauxvkdb.canonspike.com/gpu/5143-44050001 | read 2026-12-03 |
| horizon-47 | corrected (summary point 9) | The matrix says: "It applies to v1.2.10, the latest release." Its AYN Odin 3 row reads "Adreno 830", "Verified", "CQ8725S", "12 MiB", version "v1.2.8", "76 checks passed, none failed (report 3607)". Its OnePlus 13 row reads "Adreno 830v1", "Verified", version "v1.2.10", "72 checks passed, none failed (report 2437)". v1.2.10 came out on 2026-11-10 at 18:43 UTC. So v1.2.10 itself was checked only on the OnePlus 13, while summary 9 says it is "verified on the AYN Odin 3 and the OnePlus 13". The claims row is right. | https://fauxvkdb.canonspike.com/adreno ; https://github.com/faux123/turnip-faux123-driver/releases.atom | 2026-11-10 ; read 2026-12-03 |
| horizon-48 | confirmed | Compare A: "Graphics system version (Vulkan)1.3.284 to 1.3.284"; "Optional features (extensions)165 to 171+6 -0"; "Core features that differ (0)"; "Limits that differ (0)". f61dec9117 runs "On: Samsung Galaxy S25, Samsung Galaxy S25+, Samsung Galaxy S25 Ultra". Report #829 (f61dec9117, 16 Oct) is an SM-S938U1 with "android": "16", "sdk": 36, build ".../S938U1UESCCZF9_OYMCCZF9" and "driver_version": 2150760512. Report #3636 (0603ba43d2, 28 Nov) is an SM-S938U1 with "android": "17", "sdk": 37, ".../S938U1UEUDDZJB_OYMDDZJB" and "driver_version": 2150760512. Both decode to 512.800.64 (computed), so the phone's 512.800.39 is neither. | https://fauxvkdb.canonspike.com/compare/5143-44050001/25a6e9976b97b1ba/d2a62324160c6858 ; https://fauxvkdb.canonspike.com/report/829.json ; https://fauxvkdb.canonspike.com/report/3636.json | read 2026-12-03 |
| horizon-49 | confirmed, and its open point answered | Compare B: "164 to 171+7 -0", the seventh being `VK_EXT_rasterization_order_attachment_access`; "Core features that differ (0)", "Limits that differ (0)", "Formats supported by only one driver (0 gained, 0 lost)"; speed "none comparable". Report #279 is the only report on e4a2ccdb56 (12 Oct). It shows "model": "SM-S938B", "android": "16", "sdk": 36, build ".../S938BXXU5BYI3_OXM5BYI3", "driver_version": 2150760449 (512.800.1, computed) and "Compiler Version: E031.47.18.36". So the phone's 512.800.39 is not this build either. | https://fauxvkdb.canonspike.com/compare/5143-44050001/947a33f9aa0ef065/d2a62324160c6858 ; https://fauxvkdb.canonspike.com/report/279.json | read 2026-12-03 |
| horizon-51 | confirmed, and stronger | Compare A: "2 faster 0 slower38% faster overall (geometric mean)"; "The two drivers were not measured on the same set of device models."; "the GPU clock differed during 1 of these scenes (for example pipeline_barriers_2160p: stock at 98% of the device's maximum, custom at 90%)." The scene table gives oit_linked_lists 21.66 against 15.84 ms at "832 vs 1200" MHz, and pipeline_barriers_2160p 7.52 against 5.43 ms at "816 vs 1077 not comparable". Computed: in oit_linked_lists the clock is 1.44 times higher and the frame 1.37 times faster, so the clock alone covers the gain. | compare A, as above | read 2026-12-03 |
| horizon-52 | confirmed (the reason stays an inference) | "Feature checks that differ (25)": the row "wsi.present_wait core" reads "untested", "unsupported", "changed", and the other 24 go from untested to pass. The two Android 16 reports were made with FauxVkTest "1.14" (#829) and "1.8" (#279), each with "checks": 66. The Android 17 report used "1.33", with "checks": 101. So "untested" means the older app did not run that check. | compare A ; the three report JSONs, as above | read 2026-12-03 |
| horizon-53 | not confirmed | The Vulkan-Docs ChangeLog was not re-read. The tag dates check out: Vulkan-Docs v1.4.369 (2026-11-20 01:17 UTC) and Vulkan-Loader v1.4.369 (03:29 UTC) are the newest, after v1.4.368 (6 Nov) and v1.4.367 (30 Oct). The Loader's v1.4.367 tag reads "Add VK_SEC_ubm_surface support", a Samsung surface extension that is not in the note's list (see further finding 16). | https://github.com/KhronosGroup/Vulkan-Docs/tags.atom ; https://github.com/KhronosGroup/Vulkan-Loader/tags.atom | 2026-11-20 |
| horizon-56 | confirmed, and stronger | DXVK 3.2 needs VSync on and gamescope's WSI or a Wayland Proton (see horizon-36). It works only "If sufficiently supported by the compositor and graphics driver". `VK_EXT_present_timing` is one of the six extensions that only the Android 17 build has (compare A), so Samsung's Android 16 builds also lack the driver side. The repo keeps the game's VSync off (STATE.md). | https://github.com/doitsujin/dxvk/releases/tag/v3.2 ; compare A, as above | 2026-11-26 |
| horizon-57 | confirmed (as an inference) | FEX-2611: "ARM64 and x86 SHA256 instructions don't quite behave the same. x86 operates on two rounds where ARM operates on four rounds."; "We now do a peephole optimization for common SHA256 code patterns". So the gain is on x86 SHA instructions that FEX translates. Patch 0003 moves Wine's own SHA-256 "on the CPU's ARMv8 instructions" (STATE.md). | https://github.com/FEX-Emu/FEX/releases/tag/FEX-2611 | 2026-11-05 |
| 891.7 dates (timeline row of 20 Oct; contradiction 4) | corrected | The release page says "StevenMXZ released this 05 Oct 19:49" and "Qualcomm Driver v891.7 for Adreno A8xx extracted from Honor Firmware." FauxVkDB has "Qualcomm-891.7 Qualcomm Driver Build: 90f9df54ec, I679a212c4f, 1788792013", seen on a Xiaomi 15; the stamp decodes to 2026-09-07 14:40 UTC (computed). The release feed now keeps only its 10 newest entries, so the 20 Oct 15:21 UTC time could not be re-read. The repo note's "5 Oct" is the release date, so there is no contradiction. | https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v891.7 ; https://fauxvkdb.canonspike.com/gpu/5143-44050001 | 2026-10-05 |
| "What the Fold 7 can use", item 2 (use a GameNative build with #2520) | corrected | At c1dc119 and at v1.4.2-prerelease, `graphics_driver_download.json` names "wrapper-20261127.tzst", "wrapper-v2-20261127.tzst", "wrapper-gamenative-20261127.tzst", "wrapper-legacy-20261127.tzst" and "wrapper-leegao-20261127.tzst"; extra_libs stays "extra_libs-20261120.tzst". A fork's issue says #2520 "moved graphics_driver_download.json from wrapper-gamenative-20261120 to wrapper-gamenative-20261127. On the Galaxy Tab S12+ (Android 16), the fork with 20261127 fails to load the driver: "Found no drivers"", and that "The v1.4.1 build (store app and this fork) uses 20261120, which works." Its test found the cause: an unneeded `libandroid.so` entry in `usr/lib/libadrenotools.so` and `usr/lib/libhook_impl.so`. With that entry rewritten, the log showed "DRIVER: Using "Wrapper(Mali-G1-Ultra MC12)"", and "Found no drivers", "Failed loading library", SIGILL and SIGSEGV: 0 each. The line that marks the failure is "loader_icd_scan: Failed loading library ... libvulkan_wrapper.so". Four `OpenSSL_add_all_algorithms` lines appear with the old wrapper too and are "harmless". The fix exists only in the fork (ElfNeededPatcher, #7 merged through #8, 1 Dec). | https://raw.githubusercontent.com/utkarshdalal/GameNative/c1dc119/app/src/main/assets/graphics_driver_download.json ; https://raw.githubusercontent.com/utkarshdalal/GameNative/v1.4.2-prerelease/app/src/main/assets/graphics_driver_download.json ; https://github.com/iannitram/GameNative/issues/4 | 2026-12-01 ; read 2026-12-03 |

## Sweep: 2–3 December 2026

Each row is labelled release (a published build or notes), announcement, press (an expectation or report from the press), community (a user's or a fork's report), or absence.

| date (UTC) | kind | what happened | source | what it means for the Fold 7 |
|---|---|---|---|---|
| 1 Dec | community | A fork of GameNative found that the 20261127 wrapper archives fail to load the driver on a Galaxy Tab S12+ (Android 16, Mali GPU). It fixed the problem in its own build the same day. | https://github.com/iannitram/GameNative/issues/4 | The F7 APK's base uses these archives. Check its first log for "Found no drivers" (see corrected statement for item 2). |
| 1 Dec | release | Android 17 QPR3 Beta 5 for Pixels (DP11.261109.008, November patch). Its notes name no graphics or linker fix. | https://developer.android.com/about/versions/17/qpr3/release-notes | Nothing. The bypass crash is still a Pixel beta matter. |
| 1 Dec 08:32 to 3 Dec 02:22 | release | GameNative's proton-wine repository published Proton Wine 11.0-3 test builds for x86_64 and arm64ec, the newest on 3 Dec (commit 4e69a3f): "This version is provided for testing purposes only." Earlier builds came on 26, 27 and 30 Nov and 1 Dec. | https://github.com/GameNative/proton-wine/releases.atom | F7 Wine is built on 11.0-2. Proton 11.0-3 is moving daily and is not yet a release, so the patch port (STATE open item 6) can wait. |
| 2 Dec 00:53 to 12:33 | release | Valve published six "experimental-bleeding-edge-11.0" Proton builds. | https://github.com/ValveSoftware/Proton/releases.atom | Nothing directly. |
| 2 Dec 07:00 | release | GameNative #2552: "FEX 2611-gn-13 in the manifest and the default for new containers". | https://github.com/utkarshdalal/GameNative/commits/master.atom | New containers only. The GTA V container keeps its FEX. Not in c1dc119. |
| 2 Dec 11:15 | release | Banners-Turnip v27.0.0-20261202 (Mesa main 3d0986d, Vulkan 1.4.368), "not tested on a device". Its Standard build has "no mesh shaders, no wave32". Its notes warn that turning on double threadsize makes "subgroup math in compute shaders (subgroupAdd, shuffle, ballot, …) returns wrong results on an Adreno 830". | https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261202 | Upstream Turnip still has no mesh shaders, so keep Banana Native on the system driver. Treat A8xx community builds with care (further finding 11). |
| 2 Dec 12:42 | release | GameNative #2542: "Steam downloads finish on USB drives mounted without a /storage view". These are drives "that Samsung mounts only at /mnt/media_rw/ (offered as an install target since #2527)". | https://github.com/utkarshdalal/GameNative/commits/master.atom | Matters only if the 105 GB Enhanced download goes to a USB drive. #2542 is not in c1dc119. |
| 2 Dec 15:24 | release | GameNative v1.4.2-prerelease (645da3f). It contains #2520, the 20261127 archives, FEX gn-13 as the default, the experimental x86-64 Wine mode (#2548) and #2542. | https://github.com/utkarshdalal/GameNative/releases.atom | The official prerelease is ahead of the F7 base c1dc119. Nothing in it is needed on Android 16 except #2542 for USB drives. |
| 2 Dec | release | One UI 9.5 Beta 2 for the Galaxy S26 only: "ZZKU", 1,498.58 MB, 5 December 2026 patch. | https://www.sammobile.com/news/one-ui-9-5-beta-2-new-clue-galaxy-ai-shorts-feature/ ; https://www.sammyfans.com/2026/11/18/samsung-galaxy-s26-one-ui-9-5-beta-1/ | No Fold 7 build. |
| 2 Dec | release | The Pixel Android 17 December update (CP4A.261205.008.B2, B3, B4; A2 in Canada). "The security bulletins are not available yet." | https://9to5google.com/2026/12/02/android-17-december-pixel-update/ | Pixels only. No GPU item. |
| 2 Dec | community | ACNH-Universal merged its own copy of the two open libadrenotools fixes, with "No NDK build ran." and "No device run." | https://github.com/iannitram/ACNH-Universal/pull/475 | Not one of the owner's apps. It shows that apps fix the crash one by one. |
| 3 Dec 02:48 and 03:11 | absence | Samsung's SM-F966U1 page still ends at F966U1UESECZK2 (17 Nov). Samsung's security page tops out at SMR-NOV-2026, with no December bulletin. SammyFans (29 Nov): "Details of the December patch should be released by the end of the week, and the rollout could follow thereafter." | https://doc.samsungmobile.com/SM-F966U1/034668250801/eng.html ; https://security.samsungmobile.com/securityUpdate.smsb ; https://www.sammyfans.com/2026/11/29/samsung-devices-november-2026-security-patch/ | A December build is likely soon. It will be Android 17, so installing it is still the one-way move. Do not install it before the cool baseline. |
| 3 Dec 03:11 | absence | Mesa 26.3.2, due on 2 Dec, is still not on the release-notes index, and the December mesa-announce archive returns 404. | https://docs.mesa3d.org/relnotes.html | Nothing. Community A8xx Turnip builds come from Mesa main. |

Nothing new on 2–3 December (feeds and searches read between about 02:30 and 03:15 UTC on 3 December):
- **Qualcomm:** no statement on the emulation driver and no Adreno 830 driver news.
- **StevenMXZ:** newest v891.17 and v886.6 (24 Nov).
- **Other driver builders:**
  - K11MCH1: newest v840 (14 Jan 2026);
  - whitebelyash: newest tu_v32 and stu_v2 (19 Sep);
  - faux123: newest v1.2.10 (10 Nov);
  - WinNative-Emu/Drivers: nothing in the last 10 days.
- **Winlator forks:**
  - WinNative: newest v0.8.0-beta (12 Oct);
  - Winlator Ludashi: newest the 5.0 hotfix (28 Nov);
  - Winlator: newest 11.2 (14 Sep).
- **Banana Native:** nothing after v0.3.54 and v0.3.55-preview (28 Nov).
- **Dolphin:** 2609b (8 Nov) is still the newest release.
- **DXVK, VKD3D-Proton, FEX:**
  - DXVK: newest 3.2 (26 Nov);
  - VKD3D-Proton: newest 3.1 (28 Oct);
  - FEX: newest 2611.1 (11 Nov). FEX-2612, which the note expects in early December, is not out yet.
- **Khronos:**
  - Vulkan-Docs and Vulkan-Loader: newest v1.4.369 (20 Nov);
  - Khronos news: nothing after the 30 Nov IWOCL call for papers.
- **Phoronix:** no Mesa, Turnip or Adreno story from 30 Nov to 2 Dec.
- **Samsung phones:** no report of the Android 17 bypass crash.

## Corrected statements for the final report

- 09: Geekerwan, a YouTube channel, ran Cyberpunk 2077 and Black Myth: Wukong in DirectX 12 mode on a Qualcomm reference phone with a Gen 6 chip.
  - VideoCardz, TweakTown and XDA say the 8 Elite Extreme Gen 6; GSMArena says the 8 Elite Gen 6.
  - VideoCardz and TweakTown say no frame rates were given. XDA says both games "averaged just over 30fps".
  - Qualcomm has confirmed nothing, and nothing newer had appeared by 3 Dec 2026.

  This is a rumour about Gen 6 hardware, not an Adreno 830 driver. Grade community-report.
- 18: One UI 9.5 is in beta on the Galaxy S26 only.
  - Beta 1 came on 18 Nov 2026 (SammyFans).
  - Beta 2 came on 2 Dec 2026 (SamMobile): build "ZZKU", 1,498.58 MB, 5 December 2026 patch (SammyFans, page updated). Android Authority adds the countries: the US, India, South Korea, Germany, the UK and Poland.
  - AndroidHeadlines (9 Nov 2026) reports Ice Universe calling 9.5 "minor", and says the Q1 2027 timing "hasn’t been confirmed".

  No Fold 7 build has been seen. Grade community-report.
- 23: The upstream fix is stuck: libadrenotools PR 27 is still a draft, issue 26 is open, and the last upstream commit is from 10 Sep 2024. PPSSPP merged its own change (#23017). ACNH-Universal merged its copy of the two open upstream fixes on 2 Dec 2026 (PR 475), noting "No NDK build ran." and "No device run." Its words are "both open and unmerged; the upstream has had no commit since 2024-09-10". The sentence "The upstream is unmaintained …, so these will not land soon" is not on the page. Grade read-in-source-or-docs.
- 38: VKD3D-Proton 3.1 (28 Oct 2026) added "various fixes catering to QCOM hardware" and Wave32 workarounds for the Steam Frame. The Frame runs Mesa's Turnip, not Qualcomm's driver (Igalia, 3 Nov 2026). Whether these fixes help GTA V Enhanced on the Fold 7 has not been tested, with Qualcomm's own driver or with a community Turnip in GameNative. Keep 3.1, as `kit/wine/ENHANCED.md` does, because it is the newest stable release, not because it is proven on this driver. Grade read-in-source-or-docs plus inferred.
- 42: On 1 Dec 2026 GameNative added an experimental per-game mode that runs x86-64 Wine processes in an ARM64EC container (#2548, commit 34f3bdd, whose parent is c1dc119). In the same commit "Proton 11.0-3 joins the component manifest", and test builds of Proton Wine 11.0-3 followed on 1 and 3 Dec. New containers get FEX 2611-gn-13 by default since 2 Dec 07:00 UTC (#2552), and "Existing containers keep the FEX version they have." The F7 base c1dc119 has none of these. Grade read-in-source-or-docs.
- 47: faux123's Turnip v1.2.10 (10 Nov 2026) is rated Verified on the Adreno 830. The OnePlus 13 passed 72 checks on v1.2.10 itself (report 2437); the AYN Odin 3 passed 76 checks on the older v1.2.8 (report 3607). Grade measured-same-soc.
- 891.7: StevenMXZ published Qualcomm driver 891.7 for the A8xx on 5 Oct 2026 ("extracted from Honor Firmware"). The driver inside was built on 7 Sep 2026 (FauxVkDB build stamp 1788792013, decoded). The repo note's "5 Oct" is right. Drop the 20 Oct entry from the timeline and drop contradiction 4. Grade read-in-source-or-docs.
- "What the Fold 7 can use", item 2: on Android 16 the Fold 7 does not need GameNative's Android 17 fix (#2520).
  - GameNative now uses the 20261127 wrapper archives, and both the F7 APK's base c1dc119 and v1.4.2-prerelease name them.
  - On 1 Dec 2026 a fork found that these archives failed to load the GPU driver on a Samsung Galaxy Tab S12+ (Android 16, Mali GPU) with "Found no drivers". The cause was an unneeded `libandroid.so` dependency in two of the wrapper's libraries, and the fork rewrote it. The official v1.4.1, which uses the 20261120 archives, worked on that tablet.
  - Nobody has reported this on an Adreno phone.
  - On the first run of the F7 APK, check the log for "Found no drivers" and "loader_icd_scan: Failed loading library ... libvulkan_wrapper.so". If they appear, keep playing GTA V in the official app, which stays installed beside the F7 APK.

  Grade community-report on another device, plus inferred.

## Further findings the researcher missed

1. **The phone's driver is none of the compared builds.** Each report JSON carries its driver version, and they decode (computed) as follows:

   | build | version | firmware | Android | Compiler Version | FauxVkTest | report, date |
   |---|---|---|---|---|---|---|
   | e4a2ccdb56 | 2150760449 = 512.800.1 | SM-S938B, S938BXXU5BYI3 | 16 | E031.47.18.36 | 1.8 | #279, 12 Oct |
   | f61dec9117 | 2150760512 = 512.800.64 | SM-S938U1, S938U1UESCCZF9 | 16 | E031.47.18.50 | 1.14 | #829, 16 Oct |
   | 0603ba43d2 | 2150760512 = 512.800.64 | SM-S938U1, S938U1UEUDDZJB | 17 | E031.47.18.56 | 1.33 | #3636, 28 Nov |

   - The phone's 512.800.39 (`0x80320027`, from its own logs) matches none of them. By number it lies between the July 2025 build and the two 2026 builds.
   - FauxVkDB has only these three Samsung builds among its ten stock builds. The other seven come from OnePlus, Honor, Xiaomi, POCO, Redmi, Lenovo, ZTE, nubia, realme and AYANEO devices.
   - So comparisons A (+6) and B (+7) bracket the phone's change; neither measures it.
   - Before any update, record the phone's own Vulkan extension list and full driver string (build hash and Compiler Version). A FauxVkTest report from the phone would do this, but it publishes the phone's model and firmware, so that is the owner's call.

   Grade measured-same-soc; the decodes are computed.
2. **Which One UI the phone is probably on (inferred).**
   - Samsung's page shows the letter after the bootloader digit moving up with each One UI version: F966U1UES9AZC8 (Android 16, 14 Apr 2026), F966U1UEU9BZDN ("One UI 8.5", 13 May 2026), F966U1UEUCCZIH ("One UI 9", 6 Oct 2026).
   - By the same pattern, the S25 build of #279 (letter B) would be One UI 8.0 with 512.800.1, and that of #829 (letter C) One UI 8.5 with 512.800.64.
   - The phone's 512.800.39 fits a One UI 8.0 build from late 2025 or early 2026. That agrees with STATE's "most likely One UI 8.0", but version numbers across models are not proven to line up this way.
   - Samsung's page also shows that the last Android 16 build for the SM-F966U1 is F966U1UESCBZH3 (1 Sep 2026, August patch). Every build after it is Android 17.
3. **The feature-check gains in compare A come from the app version, not the driver.** The Android 16 reports were made with FauxVkTest 1.14 and 1.8 (66 checks each), the Android 17 report with 1.33 (101 checks). Of the 25 checks that differ, 24 go from "untested" to "pass". Both builds fail exactly one check ("44 pass, 1 fail of 45 checks" and "68 pass, 1 fail of 69 checks"). Grade measured-same-soc.
4. **The "38% faster" is the clock.**
   - In oit_linked_lists the Android 17 side ran at 1200 MHz against 832 MHz: 1.44 times the clock for a 1.37 times shorter frame.
   - In pipeline_barriers_2160p the clocks were 1077 against 816 MHz (1.32 times) for 1.38 times. The page itself marks this scene "not comparable".
   - Different phones on each side (S25 family). There is no sign that the Android 17 driver is faster per clock.

   Grade measured-same-soc; the ratios are computed.
5. **FauxVkDB flags small picture differences between the two builds:** "Small areas of the picture differ from the stock driver in 2 scenes (pipeline_barriers: 1279 of 2304 cells, pipeline_barriers_2160p: 1463 of 2304 cells). The picture matches overall, so this is a local rendering fault, not a different scene." The page does not say which build is at fault. This is a lead, not a finding about One UI 9. Grade measured-same-soc.
6. **DXVK 3.2's pacing also needs the driver to have `VK_EXT_present_timing`.** Both measured Samsung Android 16 builds lack it, since it is one of the six added on Android 17. So on Android 16 it most likely cannot work, whatever the settings. Grade inferred from read-in-source-or-docs.
7. **GameNative's 20261127 wrapper archives have one failure report from a Samsung Android 16 device.** See the corrected statement for item 2.
   - The fork's test log names "Wrapper(Mali-G1-Ultra MC12)", so the device has a Mali GPU, not an Adreno.
   - The repo's measured GTA V setup uses "Wrapper / turnip_v26.0.0_R6" (`research/02-cutting-edge-fixes-build-vs-use-roadmap.md`, line 84). At c1dc119 that container's archive would be `wrapper-20261127.tzst`. Whether that archive has the same `libandroid.so` dependency was not checked.

   Grade community-report on another device, plus inferred.
8. **USB drives on Samsung phones.**
   - #2527 ("Offer USB drives mounted without a /storage view as install targets", naming the "Samsung Galaxy S25 Ultra, Z Fold6", 30 Nov 11:35 UTC) comes just before c1dc119 in master's history, so it is most likely in the F7 base. This was not checked with a compare page.
   - #2542, which makes Steam downloads finish on such drives (2 Dec), is not in c1dc119.
   - If the Enhanced download (about 105 GB) goes to a USB drive, use internal storage with the F7 APK, or a build that has #2542.

   Grade read-in-source-or-docs plus inferred.
9. **c1dc119 is the direct parent of #2548.** So the F7 base sits just before Proton 11.0-3 entered the manifest, FEX gn-10 to gn-13, the experimental x86-64 Wine mode, and #2542. The note's forward look ("Rebase the F7 patches only if v1.4.2 brings something needed") stays right. Grade read-in-source-or-docs.
10. **PR 2520 was tested on an Adreno 830 handheld, not on Android 17.** The tests ran on an "AYN Odin 3 (Android 15, Adreno 830, CPU with BTI)" and a Retroid Pocket 6 (Android 13). The PR says "Custom drivers on an Adreno device with Android 17 are unverified." Grade read-in-source-or-docs.
11. **Two warnings for community A8xx Turnip builds** (Banners-Turnip release notes, 2 Dec):
    - with double threadsize on, "subgroup math in compute shaders (subgroupAdd, shuffle, ballot, …) returns wrong results on an Adreno 830" (their test of 5 Nov 2026);
    - Mesa MR 46551 (in Mesa since 20 Nov 2026 as `901c006e`) "corrects two typos in Mesa's new A8xx VPC cache groups (`d6007622`), one reported to hang every app on an Adreno 840 (A829, A830 / A831, A840, X2)". Builds from Mesa main made before 20 Nov may carry the typo; that is inferred, and the date of `d6007622` was not checked.

    If a custom driver is ever tried, prefer a build dated after 20 Nov whose notes keep Mesa's double-threadsize setting. Grade community-report.
12. **No December bulletin yet.** Samsung's security page tops out at SMR-NOV-2026. SammyFans (29 Nov) expects the December details "by the end of the week". Grade read-in-source-or-docs.
13. **The one named Fold 7 Wi-Fi report is about Wi-Fi calling.** Android Police says that owner's "Wi-Fi itself worked fine". The general reports of Wi-Fi drops still list the Fold 7 among affected models, so the note's warning for wireless debugging stands, but more weakly. Grade community-report.
14. **ACNH-Universal's fix was neither compiled nor run on a device** ("No NDK build ran.", "No device run."), so it is not evidence that the patched library works. Grade read-in-source-or-docs.
15. **XDA's "just over 30fps" is the only frame-rate figure in the emulation-driver story.** It conflicts with VideoCardz and TweakTown and cites no source but the video. See corrected statement 09.
16. **A Samsung extension in the Vulkan loader (lead).** The Vulkan-Loader tag v1.4.367 (30 Oct 2026) reads "Add VK_SEC_ubm_surface support. Because its a surface extension, it needs special handling in wsi.h". It is not in the note's list of nine new extensions for 1.4.362 to 1.4.369. Whether it entered the spec in that window was not checked. It is a window-system surface type, not a GPU feature. Grade unverified-lead.

## Sources

All read on 3 December 2026 unless another date is given; the date after each source is its publication date.

Repository files:
- `research/adreno-830/notes/horizon.md` (the note under check).
- `research/fps/notes/verification/ocarina-adreno830-driver-mesh.verify.md` (format only).
- `research/STATE.md` (the phone's driver 512.800.39; patch 0003; VSync off).
- `research/02-cutting-edge-fixes-build-vs-use-roadmap.md`, line 84, and `research/adreno-830/notes/translation-layers.md`, lines 352 and 428 (read with grep only).

FauxVkDB:
- Adreno 830 drivers, read twice on 3 Dec. https://fauxvkdb.canonspike.com/gpu/5143-44050001
- Driver pages for f61dec9117, 0603ba43d2 and e4a2ccdb56 (report lists). https://fauxvkdb.canonspike.com/gpu/5143-44050001/25a6e9976b97b1ba ; https://fauxvkdb.canonspike.com/gpu/5143-44050001/d2a62324160c6858 ; https://fauxvkdb.canonspike.com/gpu/5143-44050001/947a33f9aa0ef065
- Compare A (f61dec9117 against 0603ba43d2). https://fauxvkdb.canonspike.com/compare/5143-44050001/25a6e9976b97b1ba/d2a62324160c6858
- Compare B (e4a2ccdb56 against 0603ba43d2). https://fauxvkdb.canonspike.com/compare/5143-44050001/947a33f9aa0ef065/d2a62324160c6858
- Report JSONs:
  - #279, 12 Oct 2026. https://fauxvkdb.canonspike.com/report/279.json
  - #829, 16 Oct 2026. https://fauxvkdb.canonspike.com/report/829.json
  - #3636, 28 Nov 2026. https://fauxvkdb.canonspike.com/report/3636.json
- Adreno matrix. https://fauxvkdb.canonspike.com/adreno

Samsung:
- SM-F966U1 software page, read at about 02:48 and 03:11 UTC. https://doc.samsungmobile.com/SM-F966U1/034668250801/eng.html
- Samsung Mobile Security updates (newest SMR-NOV-2026). https://security.samsungmobile.com/securityUpdate.smsb
- SammyFans, November patch rollout, 29 Nov 2026. https://www.sammyfans.com/2026/11/29/samsung-devices-november-2026-security-patch/
- SammyFans, One UI 9.5 Beta (updated for Beta 2), 18 Nov 2026. https://www.sammyfans.com/2026/11/18/samsung-galaxy-s26-one-ui-9-5-beta-1/
- SamMobile, 2 Dec 2026. https://www.sammobile.com/news/one-ui-9-5-beta-2-new-clue-galaxy-ai-shorts-feature/
- Android Authority, 2 Dec 2026 (search snippet only). https://www.androidauthority.com/samsung-galaxy-s26-one-ui-9-5-beta-2-3742096
- AndroidHeadlines, 9 Nov 2026. https://www.androidheadlines.com/2026/11/one-ui-9-5-will-be-a-minor-update-as-samsung-focuses-on-historically-biggest-change-with-one-ui-10.html
- Nokia Power User, 19 Nov 2026. https://nokiapoweruser.com/samsung-one-ui-10-banner-leak-android-18-release-details/
- Android Police on Yahoo Tech, 6 Nov 2026. https://tech.yahoo.com/phones/articles/one-ui-9-leaving-galaxy-141400911.html
- Chasms, undated. https://www.chasms.com/blog/how-to-fix-samsung-one-ui-9-wifi-keeps-disconnecting/

Qualcomm and the chips:
- 9to5Google, 22 Sep 2026. https://9to5google.com/2026/09/22/snapdragon-8-elite-gen-6/
- HotHardware, 22 Sep 2026 (Internet Archive copy of 27 Nov). https://hothardware.com/news/snapdragon-8-elite-extreme-gen-6-release
- Phoronix, 23 Sep 2026. https://www.phoronix.com/news/Qualcomm-Adreno-850-Open-Source
- dri-devel archive, patch 09/15, 23 Sep 2026. https://lists.freedesktop.org/archives/dri-devel/2026-September/599461.html
- XDC 2026 Qualcomm Update slides, late Sep 2026. https://indico.freedesktop.org/event/12/contributions/570/attachments/373/534/XDC2026%20Qualcomm%20Update.pdf
- VideoCardz, 23 Sep 2026. https://videocardz.com/newz/qualcomm-reportedly-exploring-directx-12-drivers-for-android-pc-games
- TweakTown, 24 Sep 2026. https://www.tweaktown.com/news/113745/qualcomm-is-reportedly-building-official-drivers-to-bring-pc-game-emulation-to-android-phones/index.html
- GSMArena, 25 Sep 2026. https://www.gsmarena.com/qualcomm_may_be_adding_directx_12_support_on_its_flagship_snapdragon_chips-news-74774.php
- XDA, 26 Sep 2026. https://www.xda-developers.com/qualcomm-could-be-planning-to-supercharge-pc-game-emulation-on-android/
- Igalia, 3 Nov 2026. https://www.igalia.com/2026/11/steamframe.html

Google and Android:
- Android 17 QPR3 release notes (Beta 5 entry of 1 Dec 2026). https://developer.android.com/about/versions/17/qpr3/release-notes
- AndroidHeadlines, 20 Nov 2026. https://www.androidheadlines.com/2026/11/android-17-qpr3-will-fix-what-qpr2-broke-battery-life.html
- 9to5Google, Pixel December update, 2 Dec 2026. https://9to5google.com/2026/12/02/android-17-december-pixel-update/

GameNative and the bypass crash:
- GameNative PR 2520, merged 27 Nov 2026. https://github.com/utkarshdalal/GameNative/pull/2520
- Compare pages. https://github.com/utkarshdalal/GameNative/compare/c1dc119...7a79381 ; https://github.com/utkarshdalal/GameNative/compare/v1.4.2-prerelease...7a79381 ; https://github.com/utkarshdalal/GameNative/compare/v1.4.1...7a79381
- Release feed (to v1.4.2-prerelease, 2 Dec 2026 15:24 UTC). https://github.com/utkarshdalal/GameNative/releases.atom
- Commit feed (20 commits, 30 Nov 02:34 to 2 Dec 15:24 UTC). https://github.com/utkarshdalal/GameNative/commits/master.atom
- Commit 34f3bdd, 1 Dec 2026. https://github.com/utkarshdalal/GameNative/commit/34f3bddd13d811b58862bc1869991a04cb50f9dc
- v1.4.1 release notes, 25 Nov 2026. https://github.com/utkarshdalal/GameNative/releases/tag/v1.4.1
- `graphics_driver_download.json` at c1dc119 and at v1.4.2-prerelease (raw files). https://raw.githubusercontent.com/utkarshdalal/GameNative/c1dc119/app/src/main/assets/graphics_driver_download.json ; https://raw.githubusercontent.com/utkarshdalal/GameNative/v1.4.2-prerelease/app/src/main/assets/graphics_driver_download.json
- GameNative proton-wine releases (26 Nov to 3 Dec 2026). https://github.com/GameNative/proton-wine/releases.atom
- Fork issue on the 20261127 wrapper, opened and closed on 1 Dec 2026. https://github.com/iannitram/GameNative/issues/4
- libadrenotools PR 27 (draft) and the libadrenotools and liblinkernsbypass commit feeds (last commits 10 Sep 2024). https://github.com/bylaws/libadrenotools/pull/27 ; https://github.com/bylaws/libadrenotools/commits/master.atom ; https://github.com/bylaws/liblinkernsbypass/commits/master.atom
- ACNH-Universal PR 475, merged 2 Dec 2026. https://github.com/iannitram/ACNH-Universal/pull/475

Mesa and Turnip:
- Release calendar. https://docs.mesa3d.org/release-calendar.html
- Release-notes index, re-read 03:11 UTC. https://docs.mesa3d.org/relnotes.html
- 26.3.1 notes, 18 Nov 2026. https://docs.mesa3d.org/relnotes/26.3.1.html
- 26.3.0 notes, 9 Nov 2026. https://docs.mesa3d.org/relnotes/26.3.0.html
- 26.3.2 notes (HTTP 404). https://docs.mesa3d.org/relnotes/26.3.2.html
- mesa-announce, November 2026 archive. https://lists.freedesktop.org/archives/mesa-announce/2026-November/date.html
- mesa-announce, December 2026 archive (HTTP 404). https://lists.freedesktop.org/archives/mesa-announce/2026-December/date.html
- Banners-Turnip v27.0.0-20261202, 2 Dec 2026, and its release feed. https://github.com/The412Banner/Banners-Turnip/releases/tag/v27.0.0-20261202 ; https://github.com/The412Banner/Banners-Turnip/releases.atom
- Phoronix RSS, 30 Nov to 2 Dec 2026. https://www.phoronix.com/rss.php

Translation layers:
- DXVK 3.2, 26 Nov 2026. https://github.com/doitsujin/dxvk/releases/tag/v3.2
- DXVK release feed (3.1.1 of 19 Sep 2026). https://github.com/doitsujin/dxvk/releases.atom
- VKD3D-Proton 3.1, 28 Oct 2026. https://github.com/HansKristian-Work/vkd3d-proton/releases/tag/v3.1
- FEX-2611, 5 Nov 2026, and the FEX release feed. https://github.com/FEX-Emu/FEX/releases/tag/FEX-2611 ; https://github.com/FEX-Emu/FEX/releases.atom
- Valve Proton release feed (2 Dec 2026). https://github.com/ValveSoftware/Proton/releases.atom

Drivers and apps:
- StevenMXZ release feed. https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases.atom
- v891.7 page (5 Oct 2026). https://github.com/StevenMXZ/Adreno-Tools-Drivers/releases/tag/v891.7
- faux123 release feed (v1.2.10, 10 Nov 2026). https://github.com/faux123/turnip-faux123-driver/releases.atom
- K11MCH1 release feed. https://github.com/K11MCH1/AdrenoToolsDrivers/releases.atom
- whitebelyash release feed. https://github.com/whitebelyash/AdrenoToolsDrivers/releases.atom
- WinNative-Emu/Drivers release feed. https://github.com/WinNative-Emu/Drivers/releases.atom
- Winlator Ludashi release feed. https://github.com/StevenMXZ/Winlator-Ludashi/releases.atom
- WinNative release feed. https://github.com/WinNative-Emu/WinNative/releases.atom
- Winlator release feed. https://github.com/brunodev85/winlator/releases.atom
- Banana Native releases feed. https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/releases.rss
- Dolphin tags feed. https://github.com/dolphin-emu/dolphin/tags.atom
- Dolphin download page (archived copy of 2 Dec 2026). https://dolphin-emu.org/download/

Khronos:
- Vulkan-Docs tags. https://github.com/KhronosGroup/Vulkan-Docs/tags.atom
- Vulkan-Loader tags. https://github.com/KhronosGroup/Vulkan-Loader/tags.atom
- Khronos news feed. https://www.khronos.org/feeds/news_feed

Limits of this check:
- **Refused or failed, and not retried:**
  - shell downloads from doc.samsungmobile.com, docs.mesa3d.org and github.com were refused by the session proxy (HTTP 403); those pages were read with the fetch tool instead;
  - lore.kernel.org refuses automated readers (robots.txt), so Phoronix and the dri-devel archive were used;
  - android-developers.googleblog.com and GitHub's commit-history page for `graphics_driver_download.json` both answered HTTP 429;
  - the Mesa3D/mesa GitHub mirror's tag feed returned 404;
  - GameNative's v1.4.1...v1.4.2-prerelease compare page was too large, so the commit feed and single-commit pages were used;
  - some search back-ends failed (HTTP 432, HTTP 429, a timeout), and WebSearch was used instead.
- **Not re-checked:**
  - claims 04, 07, 08, 12, 16, 22, 26, 27, 29, 35, 50, 54, 55 and 58;
  - Beebom, Android Authority's emulation article of 23 Sep, Unfite, GadgetHacks, gHacks, Engadget, Digital Trends, The Elec, RedMagic, NeoTeo, Gizmochina and TechRepublic;
  - Google's security blog, DroidDeck, FauxVkDB compare C and the content of the Vulkan ChangeLog;
  - Qualcomm's blog and the Snapdragon Profiler pages;
  - samdb.org, which gave no search result.
- **Feed timing:**
  - the 891.7 feed time (20 Oct) cannot be re-read, because the feed keeps only its 10 newest entries;
  - the "nothing newer" checks of the release feeds were made at about 02:50 UTC on 3 Dec;
  - the Samsung page and the Mesa index were re-read at 03:11 UTC.
