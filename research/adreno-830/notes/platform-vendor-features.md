# Platform and vendor GPU features the Fold 7's Adreno 830 can use (Android 16, One UI 8.0)

Notes for the Adreno 830 report, researched 3 December 2026. Scope: Qualcomm's game features (SGSR, AFME and the rest), Samsung's GPU-related settings, Android 16's GPU-related APIs, the Vulkan presentation path (pre-rotation, present modes, frame pacing) and ANGLE.

Every claim comes from one of three places: a source opened in this session, a file in this repository, or the phone's own 1 December log. Each carries a grade from the FPS research: measured-fold7 (the owner's phone), measured-fold7-other (another Fold 7, named), measured-same-soc (not a Fold 7), measured-other-device, read-in-source-or-docs, vendor-statement, community-report, inferred or unverified-lead.

**The phone.**
- SM-F966U1, Android 16 (SDK 36), Snapdragon 8 Elite for Galaxy, Adreno 830.
- Qualcomm driver 512.800.39 (`0x80320027`).
- Most likely One UI 8.0: research 12 reads the driver build as 8.0's.
- No root; wireless adb.

**Where the Android 16 source came from.** android.googlesource.com refused raw downloads from this session (HTTP 403), so the code was read from mirrors:
- frameworks/base: the aosp-mirror GitHub copy, branch `android16-release`;
- frameworks/native (Vulkan loader, SurfaceFlinger, GPU service, NDK headers) and packages/apps/Settings: LineageOS's `lineage-23.0` branches. These are Android 16 plus LineageOS changes.

The Enable ANGLE controller was also read on android.googlesource.com's own `android16-release` page, and it matched. Samsung's builds were not read. Wherever One UI could differ from AOSP, the text says so.

## Summary (most useful first)

1. **Rotation is the cheapest win, and Dolphin leaves it on the table.**
   - The cover panel is portrait (1,080 × 2,520 pixels) [measured-fold7]. A landscape game there always needs a 90° turn.
   - The inner panel's own orientation is 2,184 × 1,968 pixels [measured-fold7]. A landscape game needs no turn one way round and a 180° turn the other way.
   - Banana Native matches the surface's rotation on every swapchain in the log, pre-rotating whenever a turn is needed [measured-fold7].
   - Dolphin's Vulkan backend asks for the identity transform whenever it is offered, and Android always offers it [read-in-source-or-docs]. So Dolphin never pre-rotates, and on the cover screen its frames are turned by the display processor or by an extra GPU composition pass.
   - Google says an app cannot know whether that turn is free. On a Pixel 4 XL the compositor pass caused "1-3ms hits to frametimes" [measured-other-device: Pixel 4 XL, Google's figure].
   - What to do now: play Dolphin on the inner screen, held the way that needs no turn. *Corrected 8 Dec 2026 (chain {{ours:L19.27}}, C19.4):* with Dolphin's Settings › Config › Interface › Screen Orientation During Emulation on the landscape that needs no turn; holding the phone the other way does not turn Dolphin's picture. Check with `adb shell dumpsys gpu --gpustats` (field `falsePrerotation`).

2. **The app's own frame-rate vote can take the panel to 30 Hz, but it does not hold** [measured-fold7].
   - Banana Native's 30 fps `ANativeWindow_setFrameRate` vote took the cover panel from 120.63 Hz to 30.17 Hz in the 1 December log.
   - The panel went back to about 120 Hz after window, rotation and unfold events, and the inner screen read about 120 Hz in all four of its pace lines. The repository already records this (build-3 dossier H10–H12, evidence W10); touch is not established as the cause.
   - What Android 16 adds [read-in-source-or-docs]:
     - the three-argument call Banana Native uses means "ONLY_IF_SEAMLESS": "Change the frame rate only if the transition is going to be seamless". The other strategy, "ALWAYS", has existed since API 31;
     - games should vote with the compatibility value DEFAULT (FIXED_SOURCE is for video), and SurfaceFlinger spares only DEFAULT votes from touch boost. This confirms W4-8.

3. **Android's own game-mode limiter is open to GameNative and Banana Native, probably not to Dolphin** [read-in-source-or-docs; untested on One UI 8.0].
   - `adb shell cmd game set --fps 30 <package>` sets a per-app frame-rate override in SurfaceFlinger.
   - `--downscale 0.3` to `0.9` shrinks the app's window through WindowManager and needs an app restart.
   - Every `cmd game` subcommand refuses an app that does not declare `android:appCategory="game"`:
     - GameNative declares it (its manifest);
     - Banana Native F7 declares it (the repository's APK parse);
     - Dolphin declares only the old `android:isGame="true"`, which in Android 16 does not set the category.
   - The same category decides whether Android tells the power system that a game is in front (its GAME power mode) and applies the 60 fps game default [read-in-source-or-docs]. What Samsung does with that signal is unknown.
   - Nothing shows these commands working on One UI 8.0. Check with `adb shell dumpsys SurfaceFlinger | grep -A8 FrameRateOverrides`.

4. **ANGLE: leave the Developer options switch alone; per-app ANGLE is an adb experiment** [read-in-source-or-docs + community-report].
   - Android 16 disables the "Experimental: Enable ANGLE" switch in code ("Temporarily disabling for broader rollout").
   - One Samsung owner had to factory-reset a phone after forcing the system-wide switch on.
   - The per-app route (`settings put global angle_gl_driver_selection_pkgs` and `..._values`) still exists in Android 16. Whether Samsung ships ANGLE's libraries is unknown.
   - It could only matter for OpenGL ES renderers: Ship of Harkinian's Android port (OpenGL ES 3.0) and Dolphin's OpenGL backend. It does not matter for Banana Native (Vulkan) or for GameNative's game rendering (Vulkan through DXVK/VKD3D).

5. **ADPF: hint sessions yes, Android 16's new session modes no** [measured-fold7].
   - The phone reports "sessions 1,power efficiency 1,surface binding 0,graphics pipeline 0,auto CPU 0,auto GPU 0; report with GPU time yes".
   - So an app can report CPU and GPU time per frame (an Android 15 API). It cannot use Android 16's graphics-pipeline sessions, surface binding or automatic timing.
   - The Android 16 CPU and GPU headroom queries have not been tried on this phone. Where they are missing they return ENOTSUP [read-in-source-or-docs].

6. **SGSR is free, cheap and already in use; the rest of Qualcomm's game list is not usable by apps.**
   - Snapdragon Game Super Resolution is open source under the BSD 3-clause licence [read-in-source-or-docs].
   - Version 1 is a single pass. It costs 0.16–0.48 ms on Snapdragon 888 to 8 Gen 2 phones at top GPU clock [measured-other-device, vendor].
   - Version 2 is temporal. It costs 0.9–2.4 ms on a Snapdragon 8 Gen 3 [measured-other-device, vendor].
   - Who has it:
     - Banana Native uses SGSR 1 by default [measured-fold7];
     - Eden has it [read-in-source-or-docs];
     - GameNative's gamescope lists it [community-report];
     - Dolphin and Wine do not.
   - The 8 Elite's product brief lists AFME 2.1 frame generation, Adaptive Game Configuration, a post-processing accelerator and a shadow denoiser. They are "optional features available subject to Carrier and OEM selection for an additional fee", with no public API [vendor-statement].
   - Samsung has never documented AFME; there are only 2024 leaks.
   - Qualcomm's Adreno Neural Fusion SDK needs an "8 Elite Gen 6 and Higher" chip, so not this phone.

7. **Samsung's GPU switches.**
   - Good Lock's Game Booster+ has per-game GPU settings: PreTransform, Texture Filter and MSAA [community-report]. PreTransform is "meant for Vulkan games" and offloads "GPU work involved in screen rotation". It might fix Dolphin's rotation cost on the cover screen; nobody has tested it with an emulator.
   - The AP clock limitation sliders came with One UI 8.5 (repository W2-5). One UI 8.5 is also Android 16, but research 12 reads the driver build as 8.0's, so they are most likely missing. The property `ro.build.version.oneui`, which `python3 kit/f7.py doctor` reads, settles it.
   - In Developer options, keep "Force 4x MSAA" and "Disable HW overlays" off: both add GPU work.
   - On Samsung, "Graphics Driver Preferences" offers only Default and the system driver [community-report]. Android offers a "Game Driver" only when the phone defines one [read-in-source-or-docs].

8. **The presentation path** [read-in-source-or-docs].
   - Android 16 gives Vulkan apps FIFO and MAILBOX, plus the two shared modes when the driver supports them.
   - IMMEDIATE and FIFO_RELAXED are refused.
   - VK_GOOGLE_display_timing is on [measured-fold7].
   - Android 16's loader has no present-wait or present-timing extension.
   - 10-bit, FP16 and HDR swapchain formats exist in the loader, gated by what the phone's buffers support. Nothing about them was measured.

9. **Android 17 (One UI 9) only.** `ANativeWindow_setProducerThrottlingEnabled` (API 37) lets a Vulkan app stop the CPU stall in `vkQueuePresentKHR` [read-in-source-or-docs]. It is not on this phone, and it is no reason to update.

## Q1. SGSR 1 and SGSR 2: what they are, licence, cost on Adreno, who integrates them

### Takeaway
SGSR 1 is a single-pass spatial upscaler and SGSR 2 a temporal one that needs depth and motion vectors. Both are Qualcomm's, open source under BSD 3-clause, and cheap. No published figure exists for the Adreno 830.

By December 2026 SGSR 1 is in Banana Native (the default), Eden and, per a news report, GameNative's gamescope. It is not in Dolphin, Wine, DXVK or VKD3D.

### Cited Findings
- **The repository.**
  - The project calls itself "a group of upscalers tailored to the Adreno™ GPU", licence "BSD 3-clause".
  - Its changelog lists 1.0.0 (29 June 2023), 1.1.0 (29 January 2024) and 2.0.0 (21 October 2024) — [SGSR repository](https://github.com/SnapdragonGameStudios/snapdragon-gsr).
  - Last push 16 October 2025 — [gittrend](https://gittrend.io/repo/SnapdragonGameStudios/snapdragon-gsr) (an aggregator).
- **SGSR 1 is one pass:** "The high performance, low latency, single-pass nature of SGSR makes it well suited for XR applications." — [SGSR v1 README](https://raw.githubusercontent.com/SnapdragonGameStudios/snapdragon-gsr/main/sgsr/v1/README.md).
- **SGSR 1 cost** (vendor figures, input 1,240 × 576 "at maximum GPU frequency") — [SGSR v1 README](https://raw.githubusercontent.com/SnapdragonGameStudios/snapdragon-gsr/main/sgsr/v1/README.md):
  - edge threshold 4: Snapdragon 888 0.4756 ms, 8 Gen 1 0.3563 ms, 8 Gen 2 0.2952 ms;
  - bilinear mode: 0.2476 ms, 0.1963 ms and 0.1558 ms;
  - outputs: 2,340 × 1,080 on the 888 and 8 Gen 1, 2,400 × 1,600 on the 8 Gen 2.
- **SGSR 2** (vendor figures, "Snapdragon 8 Gen 3 at maximum GPU frequency") — [SGSR v2 README](https://raw.githubusercontent.com/SnapdragonGameStudios/snapdragon-gsr/refs/heads/main/sgsr/v2/README.md):
  - it has a 2-pass variant (needs colour, depth and velocity) and a 3-pass variant (adds opaque colour);
  - 2.0× (630 × 1,400 to 1,260 × 2,800): 1.801 ms (2-pass compute), 0.905 ms (2-pass fragment), 2.015 ms (3-pass compute);
  - 1.7×: 1.910, 1.024 and 2.199 ms;
  - 1.5×: 1.998, 1.107 and 2.397 ms.
- **Eden's graphics guide** lists "SGSR: Uses Snapdragon Studios Game Super Resolution … (similar to FSR, but for Adreno devices)" and an "SGSR Edge" filter — [Eden docs](https://github.com/eden-emulator/mirror/blob/master/docs/user/Graphics.md) (undated).
- **GameNative.**
  - Version 1.4.0's gamescope filters include SGSR — [VideoCardz, 7 Nov 2026](https://videocardz.com/newz/gamenative-1-4-0-brings-gamescope-to-android-with-fsr-upscaling-and-lsfg-frame-generation).
  - The separate pull request "Add SGSR upscaling option to the GL renderer" was closed on 22 October 2026 without a merge — [GameNative PR #2065](https://github.com/utkarshdalal/GameNative/pull/2065).
- **Banana Native on the Fold 7:** "Upscaler sgsr1 (default)" — [log line 58](../../12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log) (1 Dec 2026).
- **Leads seen only in search results, not opened:**
  - nx2android PR #390 (open, mid-November 2026);
  - MHGURecomp issue #465 and PR #478 (SGSR 2);
  - BoxDroid PR #22 (October 2026);
  - ARMSX3 0.9.4.4 (a YouTube snippet);
  - Virtual Desktop's SGSR on Quest's XR2 (UploadVR, 27 April 2023);
  - an mpv shader port (a GitHub gist).

### Inferences
- **SGSR 1 on the inner panel at top clock is about 0.33 ms** (edge threshold 4).
  - The working: the 8 Gen 2 figure is 0.2952 ms for a 2,400 × 1,600 output (3.84 megapixels); the inner panel is 2,184 × 1,968 (4.30 megapixels), 1.12 times more. On the cover panel (2.72 megapixels) it is about 0.21 ms.
  - The assumption: the Adreno 830 at its top clock is no slower than the 8 Gen 2's GPU (not verified).
  - That is about 1% of a 30 fps frame (33.3 ms).
- **A hot phone pays more.**
  - The vendor figures are at maximum GPU clock. The 1 December log shows the Fold 7's GPU held at 160 MHz, 7.5 times below its 1,200 MHz top step.
  - If the shader's time scales with clock, SGSR 1 could take around 2.5 ms on the inner panel when hot. This is inferred, not measured.
- **SGSR 2 needs depth and motion vectors** that only a game engine provides. Dolphin, Wine and GameNative cannot feed it in general.
  - Banana Native can for Switch 2 games that already ask for DLSS (repository).
  - At a similar output size (1,260 × 2,800 is 3.53 megapixels), expect roughly 1.1–2.9 ms on the inner panel at top clock, with the same assumption as above.

### Gaps
- No Adreno 830 timing for either version, published or measured.
- GameNative's SGSR filter was seen only in a news summary. This session did not read the gamescope source. The repository's row 30 (cross-framegen notes) lists FSR, NIS, integer, nearest and linear from PR #2220, and notes that the PR's summary also lists SGSR.
- Not checked: whether Dolphin's post-processing shader system could run an SGSR 1 port.

## Q2. AFME on the 8 Elite: version, who can turn it on, does Samsung use it

### Takeaway
- **Version unsettled.** The 8 Elite's product brief lists "Adreno Frame Motion Engine 2.1". The repository has "2.0" from Qualcomm's product page.
- **OEM only.** Either way it is an OEM-selected, fee-based option with no public API or SDK. A third-party app cannot turn it on.
- **Samsung.** Samsung has never documented AFME on any Galaxy. Its own "frame booster" in Game Booster is undocumented, and one news site calls its gain modest.

### Cited Findings
- The product brief's Adreno list includes:
  - "Snapdragon Adaptive Game Configuration", "Snapdragon Game Super Resolution" and "Adreno Frame Motion Engine 2.1";
  - "Snapdragon Game Post Processing Accelerator";
  - "HDR gaming (10-bit color depth, Rec. 2020 color gamut)";
  - "Snapdragon Shadow Denoiser".

  It also says: "Certain optional features available subject to Carrier and OEM selection for an additional fee." — [Snapdragon 8 Elite product brief, 87-83196-1 Rev D](https://docs.qualcomm.com/doc/87-83196-1/87-83196-1_REV_D_Snapdragon_8_Elite_Mobile_Platform_Product_Brief.pdf) (undated, © 2024); same text in [Qualcomm's PDF copy](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Platform-Product-Brief.pdf).
- Qualcomm's product page says "Adreno Frame Motion Engine 2.0 doubles the frame rate of games, with little impact to power" — repository, [cross-framegen-upscaling.md row 40](../../fps/notes/cross-framegen-upscaling.md) (Markdown generated 20 Nov 2026).
- A November 2024 leak said the Galaxy S25 would get a "Game Assist" feature using AFME 2.0 — [Notebookcheck, 19 Nov 2024](https://www.notebookcheck.net/Samsung-Galaxy-S25-series-tipped-to-offer-enhanced-gaming-experience-with-AFME-2-0-powered-Game-Assist.920833.0.html); [Android Authority, 18 Nov 2024](https://www.androidauthority.com/samsung-galaxy-s25-game-mode-feature-3500342/) (read as an archive copy).
- Android Authority: "we've also seen Samsung's own Frame Booster tech on recent phones. However, anecdotal evidence suggests that Samsung's solution only offers a modest improvement" — [Android Authority, 18 Nov 2024](https://www.androidauthority.com/samsung-galaxy-s25-game-mode-feature-3500342/).
- Samsung's per-game customisation lists "frame booster settings" without saying what they do — repository, [cross-framegen-upscaling.md row 42](../../fps/notes/cross-framegen-upscaling.md) (Samsung page of 19 Mar 2026).

### Inferences
- With no API and an OEM licence, AFME could reach the owner's apps only if Samsung switched it on for them.
  - Samsung's game features key on its own game list, so a sideloaded emulator is an unlikely candidate.
  - This is inferred from the brief's wording, not from any Samsung text.
- The 2.0 against 2.1 difference changes nothing for the owner. The report should write "AFME 2.x (Qualcomm's pages differ)".

### Gaps
- No Samsung source says whether any One UI feature uses AFME on the Fold 7.
- Whether "frame booster" is AFME, an interpolator of Samsung's own, or something else is undocumented.
- No latency or quality data for AFME on any phone was found in this session.

## Q3. Other Snapdragon Elite Gaming features: real APIs against OEM-only

### Takeaway
What an app can actually use on this phone:
- SGSR (source code);
- Vulkan 1.3;
- the twelve Qualcomm Vulkan extensions the driver exposes (measured).

The useful one for this project is `VK_QCOM_render_pass_transform`, which moves most of the pre-rotation work into the driver. The rest of the brief's game list (AFME, Adaptive Game Configuration, Game Post Processing Accelerator, Shadow Denoiser) has no public API that this session could find. Adreno Neural Fusion needs a newer chip.

### Cited Findings
- **The Fold 7's driver exposes these Qualcomm device extensions** — [log line 142](../../12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log), measured-fold7: "QCOM_render_pass_store_ops QCOM_render_pass_shader_resolve QCOM_ycbcr_degamma QCOM_fragment_density_map_offset QCOM_multiview_per_view_viewports QCOM_filter_cubic_weights QCOM_rotated_copy_commands QCOM_tile_properties QCOM_render_pass_transform QCOM_multiview_per_view_render_areas QCOM_image_processing QCOM_image_processing2".
- **Vulkan version.** The brief says "API support: OpenGL® ES 3.2, OpenCL™ 3.0 FP, Vulkan® 1.3" — [product brief](https://docs.qualcomm.com/doc/87-83196-1/87-83196-1_REV_D_Snapdragon_8_Elite_Mobile_Platform_Product_Brief.pdf). The phone reports "Adreno (TM) 830, Vulkan 1.3.284" — [log line 47](../../12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log).
- **What VK_QCOM_render_pass_transform is for** (Khronos text):
  - "If the Display Processing Unit (DPU) does not natively support rotation, the Vulkan presentation engine can handle this rotation in a separate composition pass. Alternatively, the application can render frames "pre-rotated" to avoid this extra pass. The latter is preferred to reduce power consumption and achieve the best performance";
  - "many chose to simply accept the performance/power overhead of performing rotation in the presentation engine. This extension allows applications to achieve the performance benefits of pre-rotated rendering by moving much of the above-mentioned burden to the graphics driver."

  Source: [Vulkan-Docs, VK_QCOM_render_pass_transform appendix](https://raw.githubusercontent.com/KhronosGroup/Vulkan-Docs/main/appendices/VK_QCOM_render_pass_transform.adoc) ("Last Modified Date 2025-06-30"; read on GitHub because registry.khronos.org did not resolve from this session).
- **Display.** The brief's display section: "Variable Refresh Rate support for 240 Hz to 1 Hz" — [product brief](https://docs.qualcomm.com/doc/87-83196-1/87-83196-1_REV_D_Snapdragon_8_Elite_Mobile_Platform_Product_Brief.pdf).
- **Adreno Neural Fusion.**
  - Requirements: "Snapdragon™ 8 Elite Gen 6 and Higher (with broader support planned farther down our platform roadmap)", a Vulkan renderer and arm64.
  - The headers are BSD-3; `libanf.so` ships under the "QTI No-Login Binary License".
  - Source: [Adreno Neural Fusion repository](https://github.com/SnapdragonGameStudios/adreno-neural-fusion) (undated README).

### Inferences
- The Fold 7's Snapdragon 8 Elite is not an "8 Elite Gen 6", so Adreno Neural Fusion is out.
- Of the measured extensions, two matter to the owner's apps:
  - **`VK_QCOM_render_pass_transform`:** the cheap route for an engine that finds pre-rotation hard, which is Dolphin (Q5d);
  - **`VK_QCOM_rotated_copy_commands`:** by its name, a rotated copy. It could pre-rotate an emulator's final blit. Its specification was not read in this session.
- The product brief's "HDR gaming" and "240 Hz to 1 Hz" describe what the chip can drive. The Fold 7's panels are 1–120 Hz (Q4).

### Gaps
- No public SDK or API was found for:
  - Adaptive Game Configuration;
  - the Game Post Processing Accelerator;
  - the Shadow Denoiser.

  The search was not exhaustive.
- No Qualcomm document read in this session says whether the 8 Elite's display processor rotates layers by 90° without GPU composition.

## Q4. Samsung, One UI 8.0 against 8.5: Game Booster, Game Booster+, GOS, Developer options, refresh rate

### Takeaway
**Most likely on the owner's One UI 8.0:**
- Game Booster's per-game FPS and resolution (repository);
- Game Booster+'s GPU settings (PreTransform, Texture Filter, MSAA); its One UI 8 support dates from August 2025;
- the AOSP Developer options GPU entries;
- Motion smoothness Standard (60 Hz).

**Most likely missing:** Game Booster+'s AP clock limitation (One UI 8.5).

**Off-limits on Samsung by design:**
- "Experimental: Enable ANGLE" (greyed out);
- "Game Driver" (Samsung offers only Default and the system driver).

### Cited Findings
- **Game Booster+ GPU settings** (S24 on the One UI 9 beta) — [SammyGuru, 24 Sep 2026, updated 23 Oct 2026](https://sammyguru.com/game-booster-plus-guide/):
  - CPU/GPU Control holds "AP clock limitation": "Under AP clock limitation, you get separate options for the CPU and GPU. Each one has a slider running between Min and Max" (as quoted in the repository's W2-5);
  - GPU settings: "PreTransform, Texture Filter, Multisample anti-aliasing (MSAA). Changing these settings can cause the game to restart";
  - "PreTransform is meant for Vulkan games. Samsung describes it as offloading GPU work involved in screen rotation";
  - Texture Filter offers Default, Performance or Quality;
  - "Game category settings" marks apps as games, with Samsung's warning that "setting a non-game app as a game may cause the app to malfunction";
  - "Its wider One UI 8.5 update brought Game Touch Mapping, AP clock limitation, and Game Intro Fast-Forward to more eligible Galaxy devices."
- **Game Booster+ on One UI 8** — [SamMobile, 18 Aug 2025](https://www.sammobile.com/news/game-booster-one-ui-8-support-finally-arrives-in-latest-update/):
  - version 1.0.01.6 brought One UI 8 support;
  - a June 2025 update "allowed for in-app updates for GPU settings".
- **The older GPU switch.** Samsung's Good Lock moderator wrote that One UI 8.5's per-game CPU and GPU settings replace the earlier "Turn on Game Booster GPU settings" switch: "CPU 및 GPU 설정 (기존 "게임 부스터 GPU 설정 켜기" 대체)" — repository, [W2-5](../../12-fold7-heat-fix/evidence/W2-samsungs-settings-on-one-ui-8.md) (Samsung Community Korea, 21 Jan 2026; the translation is mine).
- **AP clock limitation needs One UI 8.5** (Game Booster+ 2.0.00.29 or later) — repository, [W2-5](../../12-fold7-heat-fix/evidence/W2-samsungs-settings-on-one-ui-8.md) ("all these features will only be available on devices running One UI 8.5").
- **The phone's own version.** "The log shows Android 16, so this phone runs One UI 8.0 or 8.5 (which one is unknown)". US carrier Fold 7s got One UI 8.5 on 11 May 2026 and One UI 9 from 2 October 2026 — repository, [W2-12](../../12-fold7-heat-fix/evidence/W2-samsungs-settings-on-one-ui-8.md). "Its GPU driver build points to 8.0 (the 8.5 firmware carries a newer one)" — [05-samsung-settings.md](../../12-fold7-heat-fix/05-samsung-settings.md).
- **Developer options GPU entries in Android 16** (AOSP text; Samsung may rename or hide them) — [SettingsLib strings, android16-release](https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/packages/SettingsLib/res/values/strings.xml), [Settings strings, lineage-23.0](https://raw.githubusercontent.com/LineageOS/android_packages_apps_Settings/lineage-23.0/res/values/strings.xml) and the controllers in [Settings development, lineage-23.0](https://raw.githubusercontent.com/LineageOS/android_packages_apps_Settings/lineage-23.0/src/com/android/settings/development/HardwareOverlaysPreferenceController.java):
  - "Force 4x MSAA": "Enable 4x MSAA in OpenGL ES 2.0 apps" (sets `debug_force_msaa`);
  - "Disable HW overlays": "Always use GPU for screen compositing" (SurfaceFlinger transaction 1008);
  - "Profile HWUI rendering";
  - "Show refresh rate";
  - "Force peak refresh rate";
  - "Disable default frame rate for games": "Disable limiting the maximum frame rate for games at %1$d Hz.";
  - "Graphics Driver Preferences" with "Default", "Game Driver", "Developer Driver" and "System Graphics Driver";
  - "Experimental: Enable ANGLE": "Warning: Enable ANGLE as default OpenGL ES driver. This feature is in experiment and may not be compatible with some camera and video apps."
- **The updatable "Game Driver"** needs the phone to define `ro.gfx.driver.0` (production) or `ro.gfx.driver.1` (prerelease). It is never used for privileged or non-updated system apps — [GraphicsEnvironment.java, android16-release](https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/core/java/android/os/GraphicsEnvironment.java), lines 77–78 and 765–770.
- **On a Samsung phone:** "under graphics driver, I only have option for default and system graphics driver" — [Samsung Community thread](https://community.samsung.com/uk-bp/conversations/discussion/isn-t-it-supposed-to-use-vulkan-instead-of-opengl/eu_11998604) (published 28 Mar 2025, modified 22 Feb 2026; the thread is about the One UI 7 beta on Android 15 and shows "2 years ago"; device not named).
- **Panels.**
  - Samsung: cover "6.5” Dynamic AMOLED X2 FHD+ (2520 x 1080) 1Hz-120Hz Refresh rate"; main "8.0” Dynamic AMOLED 2X QXGA+ (2184 x 1968) Adaptive refresh rate (1-120Hz)"; at launch "Android 16" and "UI 8.0" — [Samsung UK comparison, updated 6 Nov 2026](https://www.samsung.com/uk/support/mobile-devices/galaxy-z-fold7-vs-galaxy-z-fold6-comparison/).
  - GSMArena calls both panels LTPO and lists the main one as "HDR10+" — [GSMArena](https://www.gsmarena.com/samsung_galaxy_z_fold7-13826.php) (undated spec page; an aggregator).
- **Motion smoothness Standard** (Settings › Display › Motion smoothness): "Caps the panel at 60 Hz." — repository, [05-samsung-settings.md](../../12-fold7-heat-fix/05-samsung-settings.md).
- **GOS and the game label.** The repository settles GOS and Samsung's game list; nothing new was found here. A sideloaded app becomes a game for Samsung through "Gaming Hub > My games > More options > Add games, or Good Lock Game Booster+ > Game category settings" — [levers note, summary item 6](../../fps/notes/device-samsung-software-levers.md). One UI's Light profile "does not affect or apply to game performance" — [W2-6](../../12-fold7-heat-fix/evidence/W2-samsungs-settings-on-one-ui-8.md). The no-root GOS tricks are measured non-fixes on another Samsung — [levers rows 01–02](../../fps/notes/device-samsung-software-levers.md).

### Inferences
- **Game Booster+ GPU settings.** They have existed since June 2025, and the module supports One UI 8 since August 2025, so they are probably on the owner's phone.
  - The moderator's note points the same way: One UI 8.0 has the older GPU-settings switch that 8.5 replaced.
  - The exact One UI 8.0 menu was not seen.
  - Whether they reach an emulator or a translated Vulkan stream is untested. The repository notes the same for GameNative.
- **PreTransform and Dolphin.** "Offloading GPU work involved in screen rotation" is exactly what Dolphin lacks on the cover screen (Q5d). Dolphin is a native Android Vulkan app, so it is the best candidate among the owner's apps for PreTransform. How Samsung implements PreTransform is not documented.
- **Force 4x MSAA** targets OpenGL ES 2.0 apps. It does nothing for Vulkan, and for an OpenGL ES 2.0 renderer it adds GPU work. Keep it off.
- **Disable HW overlays** forces GPU composition of the whole screen. That is extra GPU work every frame, so use it only as a short test.
- **Profile HWUI rendering** measures Android's own UI toolkit, not a Vulkan game.
- **Show refresh rate** is the quickest way to watch the panel follow a game's frame-rate vote, if One UI shows it.
- **Force peak refresh rate** holds 120 Hz and costs power.

### Gaps
- The exact One UI 8.0 menu paths for Game Booster+'s GPU settings, and whether Samsung keeps each AOSP Developer options entry, were not seen on a One UI 8.0 phone.
- No source gives a per-app 120 Hz control in stock One UI. The platform routes are the app's own vote and Game Booster's per-game FPS (repository).
- The LTPO floor of "1 Hz" is Samsung's figure. The owner's logs show 30 Hz under a 30 fps vote; nothing lower has been measured.

## Q5a. ADPF: hint sessions, GPU work duration, CPU and GPU headroom

### Takeaway
On the Fold 7, ADPF hint sessions work, and an app can report each frame's GPU time (Android 15's API). Android 16's new modes are all reported unsupported: graphics pipeline, surface binding, automatic CPU and automatic GPU timing.

Android 16's CPU and GPU headroom queries exist in the NDK. Whether Samsung's build answers them is unknown: they return ENOTSUP or "temporarily unavailable" when not.

### Cited Findings
- **The phone's report** — [log line 172](../../12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log), measured-fold7: "ADPF features: sessions 1,power efficiency 1,surface binding 0,graphics pipeline 0,auto CPU 0,auto GPU 0; report with GPU time yes".
- **Banana Native's sessions in the same log:**
  - "ADPF session (graphics pipeline): 1 threads, target 16.67 ms" (line 177);
  - the present thread uses "ADPF performance hint session and display priority in place of the time-constraint policy" (line 171).
- **The six names match Android 16's `APerformanceHintFeature` enum one to one** — [performance_hint.h, lineage-23.0](https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/include/android/performance_hint.h), lines 469–518:
  - `APERF_HINT_SESSIONS`, `APERF_HINT_POWER_EFFICIENCY`, `APERF_HINT_SURFACE_BINDING`;
  - `APERF_HINT_GRAPHICS_PIPELINE`, `APERF_HINT_AUTO_CPU`, `APERF_HINT_AUTO_GPU`;
  - `APerformanceHint_isFeatureSupported` is `__INTRODUCED_IN(36)`.
- **API levels in the same header:**
  - `AWorkDuration_setActualGpuDurationNanos` and `APerformanceHint_reportActualWorkDuration2` are `__INTRODUCED_IN(__ANDROID_API_V__)`, that is API 35 (lines 336–338, 576–577);
  - `APerformanceHint_createSessionUsingConfig` and `APerformanceHint_setNativeSurfaces` are `__INTRODUCED_IN(36)` (lines 206–209, 453–456).
- **Automatic timing:** "Trying to enable this without also enabling the graphics pipeline mode will cause session creation to fail", and "Trying to use automatic timing when it is unsupported will cause session creation to fail." — [performance_hint.h](https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/include/android/performance_hint.h), lines 708–714 and 728–731. The [NDK Performance Hint reference](https://developer.android.com/ndk/reference/group/a-performance-hint) (undated) gives session creation's error as "ENOTSUP if hint sessions are not supported, or if auto timing is enabled but unsupported."
- **GPU headroom** — [system_health.h, lineage-23.0](https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/include/android/system_health.h), lines 380–400:
  - `ASystemHealth_getGpuHeadroom`: "Available since API level 36";
  - the value "ranges from [0, 100], where 0 indicates no more gpu resources can be granted", or "`Float.NaN` if it's temporarily unavailable";
  - returns "ENOTSUP if API or requested params is unsupported";
  - each call does "at least one synchronous binder transaction that can take more than 1ms. So it's not recommended to call or wait for this on critical threads."
- **On another Samsung,** `dumpsys performance_hint` read "Hint Session Support: false" — repository, [levers row 04](../../fps/notes/device-samsung-software-levers.md) (Tab S8 Ultra, One UI 8; GitHub issue of 28 Sep 2026).
- **Banana Native's own switches** — repository, [banana/withdrawn/0005](../../../banana/withdrawn/0005-Banana-Native-F7-the-GPU-clock-floor-follows-the-fra.patch) (switch-table context lines):
  - `DM_VK_ADPF_GPU`: "ADPF work duration reports leave out the frame's GPU time (with `1` they carry it when the platform has `AWorkDuration`, and then the `DM_VK_ADPF_SPAN` span)";
  - `DM_VK_ADPF_PIPELINE`: "the ADPF session is made plainly instead of as part of the graphics pipeline (`ASessionCreationConfig_setGraphicsPipeline`, API 36; a session the platform refuses as one is made plainly)".

### Inferences
- **Feeding GPU time.** Since "report with GPU time yes" and graphics-pipeline mode is off, an app should report its measured GPU time with `reportActualWorkDuration2`. Banana Native's runner has the switch for it (`DM_VK_ADPF_GPU`) and falls back when the platform refuses a graphics-pipeline session. Automatic timing would make session creation fail on this phone.
- **The Tab S8 Ultra result does not transfer.** The Fold 7's own log shows hint sessions supported.
- **Headroom calls cost time.** A GPU headroom poll can take over 1 ms per call, so it belongs on a slow side thread, never on the render or present thread.

### Gaps
- `ASystemHealth_getGpuHeadroom` and `ASystemHealth_getCpuHeadroom` have not been called on the Fold 7.
- `adb shell dumpsys performance_hint` has not been read on the Fold 7 (the repository's W4-12 lists it).
- Not known: whether GameNative or Dolphin use ADPF at all.
- Line 177 labels Banana Native's session "graphics pipeline", although line 172 reports that feature as 0. Whether the platform honoured the mode is unknown.

## Q5b. The Game Mode API and `adb shell cmd game`

### Takeaway
**The commands (Android 16):**
- `cmd game set --fps N` (a SurfaceFlinger frame-rate override for the app's user ID);
- `cmd game set --downscale R` (a WindowManager compatibility scale, read at the app's next start);
- `list-modes`, `list-configs`, `mode` and `reset`.

**The limits:**
- Every subcommand requires `android:appCategory="game"`. GameNative and Banana Native F7 have it; Dolphin very likely does not count as a game.
- The interventions are set by phone makers.
- Nothing shows them working on One UI 8.0; one One UI 7 user saw downscale accepted but not applied.
- For Vulkan apps, the fps override should pace presentation without touching the app's rendering, and downscale should shrink the window and so the swapchain (both inferred from the source).
- This confirms, on the android16-release branch, what the repository's levers row 20 read on AOSP main.

### Cited Findings
- **The help text** — [GameManagerShellCommand.java, android16-release](https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/services/core/java/com/android/server/app/GameManagerShellCommand.java), lines 393–425:
  - "set [intervention configs] <PACKAGE_NAME>": "Set app to run at custom mode using provided intervention configs";
  - "--downscale [0.3|0.35|0.4|0.45|0.5|0.55|0.6|0.65|0.7|0.75|0.8|0.85|0.9|disable]" (printed over two lines);
  - "--fps: Integer value to set app to run at the specified fps, if supported. 0 to disable.";
  - "list-configs <PACKAGE_NAME>", "list-modes <PACKAGE_NAME>";
  - "mode [--user <USER_ID>] [1|2|3|4|standard|performance|battery|custom] <PACKAGE_NAME>", "reset [--mode [2|3|performance|battery] --user <USER_ID>] <PACKAGE_NAME>", with the note "This should only be used to reset any override to non custom game mode applied using the deprecated `set` command";
  - "downscale … Deprecated. Please use `custom` command."
- **The category check.** All five subcommands call one check that prints "Package … is not of game type, to use the game mode commands, it must specify game category in the manifest as android:appCategory=\"game\"" — same file, lines 100–108; called at lines 120, 140, 167, 296 and 347.
- **How downscale works:** `return new CompatScale(1f / scalingFactor);` — [GameManagerService.java, android16-release](https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/services/core/java/com/android/server/app/GameManagerService.java), line 963.
  - Opt-out meta-data: `com.android.graphics.intervention.wm.allowDownscale` (line 512).
  - `game_mode_config` attributes `allowGameDownscaling` and `allowGameFpsOverride` (lines 628–631).
- **How the fps override works:** `nativeSetGameModeFrameRateOverride(uid, frameRate)` (line 2245) → SurfaceFlinger — [FrameRateOverrideMappings.cpp, lineage-23.0](https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/services/surfaceflinger/Scheduler/FrameRateOverrideMappings.cpp), lines 22–54 and 89–116:
  - a debug "Backdoor" override wins first;
  - the GameManager override is consulted only `if (!FlagManager::getInstance().game_default_frame_rate())`;
  - then the app's own `setFrameRate` vote;
  - the dump prints "FrameRateOverrides" ("none" when empty) and the sections "setFrameRate", "GameManager" (same flag condition) and "Backdoor", each as "(uid, frameRate)".
- **The 60 Hz default for games** — GameManagerService lines 152–155, 1594–1596 and 2254–2290:
  - set by `ro.surface_flinger.game_default_frame_rate_override` (60 if unset);
  - switched off with `debug.graphics.game_default_frame_rate.disabled`;
  - only when the flag `gameDefaultFrameRate()` is on.

  The repository's levers rows 17–18 cover the rest.
- **What else the category switches on.** GameManagerService's own check is `return applicationInfo.category == ApplicationInfo.CATEGORY_GAME;` (lines 1045–1049). When an app that passes it comes to the front, the service logs "Game power mode ON (first game in foreground)", calls `mPowerManagerInternal.setPowerMode(Mode.GAME, true)` and applies the game default frame rate (lines 2318–2349). The `FLAG_IS_GAME` that `isGame` sets is marked "@deprecated use {@link #CATEGORY_GAME} instead." — [ApplicationInfo.java, android16-release](https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/core/java/android/content/pm/ApplicationInfo.java), lines 420–426.
- **No ANGLE intervention:** `updateUseAngle` is "TODO (b/188475576): Nothing to do yet." — GameManagerService lines 1682–1683.
- **Google on downscale:** "Enabling resize can result in a reduction of up to 30% of GPU and 10% of overall system power usage." The same page says downscale needs an app restart and that phone makers set the interventions — [Game Mode interventions](https://developer.android.com/games/optimize/adpf/gamemode/gamemode-interventions) (undated).
- **The apps' manifests:**
  - GameNative declares `android:isGame="true"` and `android:appCategory="game"` — [GameNative AndroidManifest.xml, master](https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/AndroidManifest.xml), lines 53 and 59 (read 3 Dec 2026).
  - Dolphin declares `android:isGame="true"` and no `appCategory` — [Dolphin AndroidManifest.xml, master](https://raw.githubusercontent.com/dolphin-emu/dolphin/master/Source/Android/app/src/main/AndroidManifest.xml), line 46. Its application ID is `org.dolphinemu.dolphinemu` and its targetSdk 37 — [build.gradle.kts](https://raw.githubusercontent.com/dolphin-emu/dolphin/master/Source/Android/app/build.gradle.kts), lines 39–41 (read 3 Dec 2026).
  - Banana Native F7 "declares appCategory=game (parsed from banana-native-f7-v0.3.54-…-signed.apk)" — repository, [build-3 dossiers.json line 312](../../../banana/research/2026-12-02-build3/dossiers.json) (2 Dec 2026).
- **How Android 16 sets the category.**
  - `isGame` only sets a flag: `.setGame(bool(false, R.styleable.AndroidManifestApplication_isGame, sa))` → `FLAG_IS_GAME`.
  - The category comes from `appCategory`, default `CATEGORY_UNDEFINED` — [ParsingPackageUtils.java, android16-release](https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/core/java/com/android/internal/pm/pkg/parsing/ParsingPackageUtils.java), lines 2410 and 2443.
  - An undefined category is filled from `FallbackCategoryProvider.getFallbackCategory(ai.packageName)` or the package's category override — [PackageInfoUtils.java](https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/services/core/java/com/android/server/pm/parsing/PackageInfoUtils.java), lines 413–414 and 513–514.
- **Samsung reports:**
  - one user on a Galaxy A54 (One UI 7) found the downscale accepted but not applied — repository, [W4-9](../../12-fold7-heat-fix/evidence/W4-android-thermal-and-performance-apis.md);
  - FrameGuard's README claims the interventions work on One UI over wireless adb or Shizuku — [FrameGuard](https://github.com/ArtixForLiving/FrameGuard) (search snippet only; the developer's own claim; date not recorded).

### Inferences
- **Dolphin is probably refused.** It lacks `appCategory`, `isGame` does not set the category, and the check reads the category. Expect `adb shell cmd game list-modes org.dolphinemu.dolphinemu` to print "is not of game type", unless Samsung's fallback list or the installer gives Dolphin the game category. For the same reason Android would send neither the GAME power mode nor the 60 fps default for Dolphin.
- **What the fps override does to a Vulkan app.**
  - It is a SurfaceFlinger frame-rate override for the app's user ID. The app is paced to that rate, but its rendering is untouched.
  - For GameNative it is a platform cap that sits outside the app's own limiter. The repository's decision (cap 30 with GameNative's FPS limiter) stays; this is only a second route to test.
- **What downscale does to a Vulkan app.**
  - It shrinks the window, so after a restart the swapchain's `currentExtent` should drop by the ratio, and the display hardware scales the result up.
  - Banana Native and GameNative set their own render resolution, so downscale only shrinks their final presentation pass. The saving is small, which matches the repository's lever 6.
- **Undoing `set`.** `set` moves the app to custom mode, and the help text limits `reset` to "non custom game mode". So undo with `set --fps 0` (and `--downscale disable`), then `mode standard`.
- **Where the GameManager override shows in the dump depends on a flag.** If the `game_default_frame_rate` flag is on, the "GameManager" section is not printed. Check the app's own frame rate instead (Banana Native's "window … fps" field, or Developer options › Show refresh rate).

### Gaps
- Not run on the Fold 7: any `cmd game` command, on any app.
- Unknown: whether Samsung's One UI 8.0 turns the `game_default_frame_rate` flag on, and what `ro.surface_flinger.game_default_frame_rate_override` holds.
- Unknown: whether adding Dolphin in Gaming Hub, or in Game Booster+ › Game category settings, changes Android's category or only Samsung's own list.

## Q5c. Frame rate and refresh: setFrameRate, adaptive refresh rate, Swappy, display timing, present timing

### Takeaway
On this phone the way to set the panel's rate is the app's own `ANativeWindow_setFrameRate` vote. It is measured to move the cover panel to about 30 Hz, but the panel went back to about 120 Hz after window, rotation and unfold events, and stayed there on the inner screen.

- Google says games should vote with the DEFAULT compatibility value, which also stops SurfaceFlinger's touch boost.
- The three-argument call only asks for a seamless change; the second strategy, ALWAYS, asks for the change even when it is not seamless.
- VK_GOOGLE_display_timing is available (measured), so Swappy-style pacing is possible.
- Android 16 has no present-wait or present-timing extension.
- Android 15's "adaptive refresh rate" is a UI-toolkit feature, not a game API.

### Cited Findings
- **The vote moves the panel, then the panel goes back** (measured-fold7, [log](../../12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log)):
  - cover screen: "window 30 fps, panel 120.63 Hz" (line 484), then "display refresh 30.17 Hz" (line 549) and "window 30 fps, panel 30.17 Hz" (line 572);
  - cover screen later: "window 30 fps, panel 120.72 Hz" (line 1297) and "display refresh 120.69 Hz" (line 1375), each followed by a return to about 30 Hz (lines 1310, 1405);
  - inner screen: the first swapchains read "refresh 30.00 Hz" and "30.01 Hz" (lines 1469, 1474). After the rotation at line 1477 the swapchain read "refresh 120.05 Hz" (line 1478), and the last pace lines read "window 30 fps, panel 120.05 Hz" down to "120.02 Hz" (lines 1518–1590).
- **The repository's reading of the same logs** — [build-3 dossiers.json](../../../banana/research/2026-12-02-build3/dossiers.json), H10–H12 (2 Dec 2026), and [W10](../../12-fold7-heat-fix/evidence/W10-folded-against-unfolded-and-display-power.md):
  - "The returns to about 120 Hz come with window, rotation and unfold events";
  - the runner "does not resend the rate after a swapchain is recreated", and the pace line's panel value can be a stale reading (H11);
  - on touch boost: "Touch is not established as the cause, and a controller is not a fix";
  - W10's re-count: "22 cover-screen pace lines, 17 near 30 Hz, 5 near 120 Hz; all 4 inner-screen lines 120.02-120.05 Hz".
- **The call** is `set_rate(g_win, (float)fps, ANATIVEWINDOW_FRAME_RATE_COMPATIBILITY_FIXED_SOURCE)`, through `dlsym` of `ANativeWindow_setFrameRate` — repository, [banana/patches/0010](../../../banana/patches/0010-Banana-Native-F7-live-panel-readings-and-two-panel-A.patch).
- **The NDK reference** — [NDK Native Window reference](https://developer.android.com/ndk/reference/group/a-native-window) (undated):
  - `ANativeWindow_setFrameRate` is "Available since API level 30"; `ANativeWindow_setFrameRateWithChangeStrategy` "Available since API level 31";
  - `ANativeWindow_setFrameRate` is "Same as ANativeWindow_setFrameRateWithChangeStrategy(window, frameRate, compatibility, ANATIVEWINDOW_CHANGE_FRAME_RATE_ONLY_IF_SEAMLESS)";
  - ONLY_IF_SEAMLESS: "Change the frame rate only if the transition is going to be seamless"; ALWAYS: "Change the frame rate even if the transition is going to be non-seamless, i.e. with visual interruptions for the user";
  - DEFAULT "should be used when displaying game content"; FIXED_SOURCE "should be used for video content"; AT_LEAST "should be used for UIs, animations, scrolling, and anything that is not a game or video";
  - "Usage of this API won't introduce frame rate throttling";
  - frame rate "0 is a special value that indicates the app will accept the system's choice for the display frame rate".
- **SurfaceFlinger on touch boost:** "This accounts for cases such as games that use `setFrameRate` with Default compatibility to limit the frame rate, which should not have touch boost." — [RefreshRateSelector.cpp, lineage-23.0](https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/services/surfaceflinger/Scheduler/RefreshRateSelector.cpp), lines 928–930; the same rule per app at lines 542–546.
- **The window's own touch boost.** Android 15's `Window.setFrameRateBoostOnTouchEnabled`: "When enabled, the frame rate will be boosted when a user touches the Window" — repository, [W4 evidence](../../12-fold7-heat-fix/evidence/W4-android-thermal-and-performance-apis.md) (developer.android.com Window reference, read 2 Dec 2026). Banana Native's switch `DM_VK_FRAME_RATE_TOUCH=0` turns it off ([banana/patches/0010](../../../banana/patches/0010-Banana-Native-F7-live-panel-readings-and-two-panel-A.patch)).
- **Android 17 only:** `ANativeWindow_setProducerThrottlingEnabled` is "Available since API level 37" — [NDK Native Window reference](https://developer.android.com/ndk/reference/group/a-native-window). The reference says "By default Vulkan and EGL producers are CPU throttled … vkPresentKHR() calls will stall the CPU until the GPU is done processing the previous frame".
- **Swappy** (Android Frame Pacing) — [Frame Pacing library](https://developer.android.com/games/sdk/frame-pacing) (undated):
  - it "uses the presentation timestamp extensions EGL_ANDROID_presentation_time and VK_GOOGLE_display_timing";
  - it avoids needless refreshes "by setting the refresh rate to the value supported by the device that's closest to the target frame rate";
  - on 60 + 90 + 120 Hz devices it offers "120 FPS / 90 FPS / 60 FPS / 45 FPS / 40 FPS / 30 FPS".
- **Display timing on the Fold 7.**
  - The phone reports "display timing yes" ([log line 163](../../12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log), measured-fold7).
  - The loader exposes it only `if (android::base::GetBoolProperty("service.sf.present_timestamp", false))` — [driver.cpp, lineage-23.0](https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/vulkan/libvulkan/driver.cpp), lines 1147–1149.
- **No present wait or present timing.** A search of Android 16's loader ([swapchain.cpp](https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/vulkan/libvulkan/swapchain.cpp) and [driver.cpp](https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/vulkan/libvulkan/driver.cpp), lineage-23.0) finds no `present_wait`, `present_id` or `present_timing`.
- **Adaptive refresh rate:** "Starting in Android 15, with the adaptive refresh rate (ARR) feature, enabled devices can reduce high refresh rate residency". It works through View votes (`setRequestedFrameRate`, the categories NORMAL and HIGH) — [ARR guide](https://developer.android.com/develop/ui/views/animations/adaptive-refresh-rate) (undated).

### Inferences
- **Display timing implies a property.** VK_GOOGLE_display_timing is on, so `service.sf.present_timestamp` must be true on the Fold 7.
- **The levers are in the app's hands.** They are:
  - the vote's compatibility: DEFAULT, Banana Native's `DM_VK_FRAME_RATE_COMPAT=1`;
  - the window's touch boost: `DM_VK_FRAME_RATE_TOUCH=0`;
  - the change strategy: ALWAYS instead of the three-argument call's ONLY_IF_SEAMLESS;
  - re-sending the vote after each new swapchain.

  The first two are the repository's planned A/B; the dossier names the other two. Android 16's source supports DEFAULT as the game value, but does not show which lever keeps the inner panel at 30 Hz.
- **A possible reason for the inner-screen return** (inferred, untested): if a switch from 120 Hz to 30 Hz on the inner panel is not seamless, an ONLY_IF_SEAMLESS request may leave it at 120 Hz. The first inner-screen swapchains did read 30 Hz, so this explains at most part of it.
- **30, 60 and 120 fit; 40 needs 120 Hz.** On these 120 Hz panels a 30 fps cap divides evenly into 60 and 120 Hz; 40 fps fits only 120 Hz. This is the repository's levers row 19, and it matches Swappy's list.
- **ARR is irrelevant here.** It covers Android's View toolkit, and none of the three apps draws its game through Views. Their path is the window vote.

### Gaps
- Not measured: the panel rate a 20 fps vote produces (20, 40, 60 or 120 Hz).
- Not known: why the panel returns to 120 Hz. Line 1479 logs "window frame rate 30 fps" right after the new swapchain, while the dossier reads the code as not resending; which is right was not checked here.
- Not known: whether GameNative, its gamescope path or Dolphin vote a frame rate at all.
- `Display.hasArrSupport()` and the Android 16 ARR query APIs were not read in this session.

## Q5d. The swapchain: present modes, pre-rotation, panel orientation, overlays, 10-bit and HDR

### Takeaway
**Present modes.** Android 16 offers FIFO always, MAILBOX when the window has a spare buffer, and the two shared modes when the driver supports shared images. IMMEDIATE and FIFO_RELAXED are refused.

**Rotation.** The system reports the needed rotation as `currentTransform` and logs any app that ignores it. The Fold 7 needs a 90° or 270° pre-rotation for landscape games on the cover screen, and none or 180° on the inner screen:
- Banana Native does it (measured);
- Dolphin never does (source);
- GameNative is unknown.

Google says an app cannot know whether the system's rotation is free. Khronos says pre-rotating is preferred for power and speed.

**Overlays and colour.** Composition falls back to the GPU when the display processor runs out of planes ("typically" four). 10-bit and FP16 swapchains depend on buffer support; HDR metadata depends on a board flag.

### Cited Findings
- **Present modes** — [swapchain.cpp, lineage-23.0](https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/vulkan/libvulkan/swapchain.cpp), lines 1290–1299:
  - `if (min_undequeued_buffers + 1 < max_buffer_count) present_modes.push_back(VK_PRESENT_MODE_MAILBOX_KHR); present_modes.push_back(VK_PRESENT_MODE_FIFO_KHR);`
  - shared modes only `if (present_properties.sharedImage)`;
  - "Swapchain present mode VK_PRESENT_MODE_IMMEDIATE_KHR is not supported" (line 993), and the same for FIFO_RELAXED, spelled "FIFO_RELEAXED" in the source (lines 1002–1003);
  - MAILBOX becomes swap interval 0: `create_info->presentMode == VK_PRESENT_MODE_MAILBOX_KHR ? 0 : 1` (lines 1762–1764);
  - "There is no dynamic switching between non-shared present modes." (line 2469).
- **Rotation reporting** (same file):
  - `supportedTransforms` is always the full set, IDENTITY and all rotations (`kSupportedTransforms`, lines 71–80, 1043);
  - `currentTransform` is the window's transform hint (lines 1044–1045);
  - `currentExtent` is the window's default size (line 1023);
  - "Log that the app is not doing pre-rotation." feeds `FALSE_PREROTATION` into the GPU stats (lines 2167–2169);
  - "Android will only return VK_SUBOPTIMAL_KHR for vkQueuePresentKHR, and only when the window's transform/rotation changes" (line 2590).
- **The GPU stats dump** — [GpuService.cpp, lineage-23.0](https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/services/gpuservice/GpuService.cpp), lines 63, 190–191, 218–224; [GpuStatsInfo.cpp](https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/libs/graphicsenv/GpuStatsInfo.cpp), lines 129–139:
  - service name "gpu", dump options `--gpustats`, `--gpudriverinfo`, `--gpumem`, `--gpuwork`, commands `vkjson` and `vkprofiles`;
  - per app it prints "appPackageName", "falsePrerotation", "angleInUse", "createdVulkanSwapchain" and "vulkanApiVersion".
- **The Fold 7's swapchains** (measured-fold7, [log](../../12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log)):
  - cover screen: "swapchain 1080x2520, 4 images, format 37, FIFO, transform 0x2 (surface 0x2: pre-rotated), refresh 120.67 Hz, display timing" (line 183), and "transform 0x8" the other way round (line 294);
  - inner screen: "swapchain 2184x1968, 4 images, format 37, FIFO, transform 0x1 (surface 0x1)" (line 1474) and "transform 0x4 (surface 0x4: pre-rotated)" (line 1478), in a "2184x1968 view" (line 1468);
  - right after the unfold one swapchain was "1968x2184 … transform 0x2" until "surface rotation 0x2 → 0x1: new swapchain" (lines 1469, 1473).
- **Decoding the values:** `VK_FORMAT_R8G8B8A8_UNORM = 37`, IDENTITY `0x1`, ROTATE_90 `0x2`, ROTATE_180 `0x4`, ROTATE_270 `0x8` — [vulkan_core.h, Vulkan-Headers main](https://raw.githubusercontent.com/KhronosGroup/Vulkan-Headers/main/include/vulkan/vulkan_core.h) (header version 369).
- **Google's pre-rotation guide** — [Vulkan pre-rotation guide](https://developer.android.com/games/optimize/vulkan-prerotation) (undated; Pixel 4 XL data):
  - three ways: "the device's Display Processing Unit (DPU) … Available on supported devices only", "adding a compositor pass", or the app;
  - "Currently, there's no way for an application to know whether surface rotation handled outside of the application will be free. Even if there is a DPU to take care of this for you, there will still likely be a measurable performance penalty to pay";
  - on a Pixel 4XL, SurfaceFlinger "Regularly preempts the application’s work, causing 1-3ms hits to frametimes";
  - after pre-rotating, "the GPU frequency drops 40% as the boosted frequency used by the Android Compositor is no longer needed".
- **Khronos on rotation** — [VK_QCOM_render_pass_transform](https://raw.githubusercontent.com/KhronosGroup/Vulkan-Docs/main/appendices/VK_QCOM_render_pass_transform.adoc) (2025-06-30): the presentation engine rotates "in a separate composition pass" when the DPU cannot, and pre-rotation "is preferred to reduce power consumption and achieve the best performance". The extension is on the Fold 7 (Q3).
- **Dolphin's Vulkan swapchain** — [VKSwapChain.cpp, Dolphin master](https://raw.githubusercontent.com/dolphin-emu/dolphin/master/Source/Core/VideoBackends/Vulkan/VKSwapChain.cpp), lines 229–271 and 310–313 (read 3 Dec 2026):
  - "// Prefer identity transform if possible", then `VkSurfaceTransformFlagBitsKHR transform = VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR; if (!(surface_capabilities.supportedTransforms & VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR)) transform = surface_capabilities.currentTransform;`;
  - present mode: FIFO when VSync is on; otherwise "Prefer screen-tearing" (IMMEDIATE), then "Use optimized-vsync above vsync." (MAILBOX).
- **Overlays:** "Android devices typically support four overlay planes. Attempting to composite more layers than overlays causes the system to use GLES composition for some of them, meaning the number of layers used by an app can have a measurable impact on power consumption and performance." — [Hardware Composer HAL](https://source.android.com/docs/core/graphics/hwc) (undated).
- **Formats and colour spaces** — [swapchain.cpp](https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/vulkan/libvulkan/swapchain.cpp), lines 162–179 and 789–877; [driver.cpp](https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/vulkan/libvulkan/driver.cpp), lines 1131–1134:
  - R5G6B5, RGBA16F, A2B10G10R10, R8 and R10X6 surface formats are each offered only `if (AHardwareBuffer_isSupported(&desc))`; R10X6 also needs `VK_EXT_rgba10x6_formats`;
  - extra colour spaces need VK_EXT_swapchain_colorspace: Display P3, DCI-P3, BT.709, BT.2020 linear, HDR10 ST2084, HLG, Adobe RGB and pass-through;
  - extended sRGB only on FP16;
  - `VK_EXT_hdr_metadata` only if `android::sysprop::has_HDR_display(false)`.

### Inferences
- **Dolphin never pre-rotates on Android.** Android always lists IDENTITY as supported, and Dolphin takes IDENTITY whenever it is listed.
  - So on the cover screen in landscape (hint ROTATE_90 or ROTATE_270) and on the inner screen held the 180° way (hint ROTATE_180), the system turns Dolphin's frames, and `falsePrerotation` should read 1 for `org.dolphinemu.dolphinemu`.
  - On the inner screen held the identity way, Dolphin pays nothing.
- **What the turn costs is unknown on the Fold 7.** At Google's Pixel 4 XL figure of 1–3 ms per frame, it is 3–9% of a 30 fps frame (33.3 ms) and 6–18% of a 60 fps frame (16.7 ms). The Fold 7's display processor may do it for free; only a test on this phone can say (Open questions).
- **The fix in Dolphin is small in principle.** Create the swapchain with `preTransform = currentTransform` and the panel-native extent, then turn the final presentation pass. Banana Native does the same with its `DM_VK_PRETRANSFORM` switch (repository). `VK_QCOM_render_pass_transform` is the driver-assisted alternative. This is an upstream request, not a repository patch.
- **Dolphin with VSync off uses MAILBOX on Android.** Android does not offer IMMEDIATE, so Dolphin takes MAILBOX, which Android runs as swap interval 0: frames can be replaced before they are shown. With VSync on it uses FIFO, like Banana Native.
- **The inner panel's own orientation is 2,184 wide by 1,968 high.** An identity swapchain (no turn) had that size in landscape.
  - Samsung writes it "2184 x 1968" and GSMArena "1968 x 2184", so spec-sheet order does not show the scan direction; the log does.
  - The cover panel's own orientation is portrait: 1,080 wide by 2,520 high.
- **HDR is not worth chasing for these games.** If `has_HDR_display` is set (GSMArena lists HDR10+ for the main panel), VK_EXT_hdr_metadata would be exposed. None of the owner's targets needs HDR or 10-bit output, and FP16 or 10-bit swapchains cost more memory bandwidth than RGBA8. That cost claim is inferred, not measured.
- **Overlays.** A fullscreen game with an on-screen-controls layer and the system bars is a few layers, usually within four planes. "Disable HW overlays" would force all of it onto the GPU.

### Gaps
- Unknown: whether the Fold 7's display processor rotates a 90° or 180° layer without GPU composition.
- Not read: the composition type per layer (`adb shell dumpsys SurfaceFlinger`) with Dolphin on the cover screen. The exact dump format on One UI was not read.
- Unknown: whether GameNative (its gamescope or GL renderer) pre-rotates.
- Not checked: `has_HDR_display` and the actual surface formats on the Fold 7.

## Q6. ANGLE on Samsung: can the owner switch an app to it, and would it help?

### Takeaway
**The system-wide switch.** Developer options' "Experimental: Enable ANGLE" is disabled in Android 16's code. On Samsung it shows greyed out, and forcing it has bricked at least one phone, so do not use it.

**Per-app ANGLE.** Android 16 still reads `angle_gl_driver_selection_pkgs` and `angle_gl_driver_selection_values`, writable over adb; it needs no debuggable app. It falls back to a "system ANGLE" that the code assumes exists, but nobody has shown that Samsung ships one.

**Who could benefit.** It can matter only for OpenGL ES renderers: Ship of Harkinian's Android port (OpenGL ES 3.0) and Dolphin's OpenGL backend. There is no evidence it would help either on Adreno, and Dolphin's Vulkan backend avoids the question.

### Cited Findings
- **The switch is off in code.** `isAngleDeveloperOptionEnabled()` ends with "// Temporarily disabling for broader rollout. // The feature requires further maturation before general availability. return false;" — [GraphicsDriverEnableAngleAsSystemDriverController.java, android16-release](https://android.googlesource.com/platform/packages/apps/Settings/+/refs/heads/android16-release/src/com/android/settings/development/graphicsdriver/GraphicsDriverEnableAngleAsSystemDriverController.java); same text in [lineage-23.0](https://raw.githubusercontent.com/LineageOS/android_packages_apps_Settings/lineage-23.0/src/com/android/settings/development/graphicsdriver/GraphicsDriverEnableAngleAsSystemDriverController.java), lines 91–106.
  - The switch is disabled unless already on (lines 167–171).
  - It sets `persist.graphics.egl` to "angle" and asks for a reboot (lines 56, 132–144).
- **Samsung users** — [Samsung Community thread](https://community.samsung.com/uk-bp/conversations/discussion/isn-t-it-supposed-to-use-vulkan-instead-of-opengl/eu_11998604) (published 28 Mar 2025, modified 22 Feb 2026; about the One UI 7 beta on Android 15):
  - a beta moderator: "Android 15 includes AnGLE as an optional layer to run OpenGL ES alongside Vulkan. You can enable ANGLE in Developer Options. Open Developer Options → Experimental: Enable ANGLE.";
  - a user: "At first it's greyed out, but I've tried disabling/enabling dev options to make the ANGLE option clickable, and after it prompted for a restart, my phone/os bricked and I had to factory reset it." and "So I don't recommend people trying to enable this option".
- **The choice order** — [GraphicsEnvironment.java, android16-release](https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/core/java/android/os/GraphicsEnvironment.java), lines 392–499:
  1. "angle_gl_driver_all_angle" (all apps);
  2. "angle_gl_driver_selection_pkgs" and "angle_gl_driver_selection_values", one value per package: `angle`, `native` or `default`. If the two lists differ in length, the settings are ignored ("Global.Settings values are invalid");
  3. the platform's `config_angleAllowList`, behind the flag `enableAngleAllowList`.
- **The libraries** (same file, lines 567–592 and 666–680): "We attempt to setup the APK first, so updated/development libraries are used if the APK is present, falling back to the system libraries otherwise". `setupAngleFromSystem` says "System ANGLE always exists".
- **The debug package needs a debuggable app or phone:** "An application can load ANGLE debug package if it is a debuggable application, or the device is debuggable." (lines 527–535). The per-app selection itself has no such check.
- **Verifying it took effect:** `dumpsys gpu --gpustats` prints `angleInUse` per app — [GpuStatsInfo.cpp](https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/libs/graphicsenv/GpuStatsInfo.cpp), line 134.
- **Ship of Harkinian's Android port** (the one the repository's manifest names): "Android requires Android 7 or later and compatible OpenGL ES 3.0 hardware." — [linkzenic/Shipwright-Ports README, main](https://raw.githubusercontent.com/linkzenic/Shipwright-Ports/main/README.md) (read 3 Dec 2026); repository [kit/manifests/soh-oot-n64.json](../../../kit/manifests/soh-oot-n64.json).
- **No ANGLE in Game Mode:** its `updateUseAngle` is an empty TODO (Q5b).

### Inferences
- **How to try it on one app** (the shell user normally can write global settings; not verified on One UI 8.0):
  ```
  adb shell settings put global angle_gl_driver_selection_pkgs <package>
  adb shell settings put global angle_gl_driver_selection_values angle
  ```
  Then force-stop and reopen the app, and read `adb shell dumpsys gpu --gpustats` (`angleInUse = 1` for that package).

  To undo:
  ```
  adb shell settings delete global angle_gl_driver_selection_pkgs
  adb shell settings delete global angle_gl_driver_selection_values
  ```
  Use only on Ship of Harkinian or Dolphin, never `angle_gl_driver_all_angle`.
- **If Samsung ships no ANGLE libraries,** the app may fail to start its renderer. The undo commands fix that because the choice is read at app start. This is inferred from the code, which reads the settings when the app process starts.
- **When ANGLE could help.** It turns OpenGL ES into Vulkan calls, adding a translation layer on the CPU. That helps only if Qualcomm's OpenGL ES driver has a bug or a slow path that its Vulkan driver lacks.
  - For Dolphin the simple answer is its Vulkan backend.
  - For Ship of Harkinian, which on Android has only OpenGL ES, ANGLE is a test to try if its renderer shows glitches, not a speed-up to expect.
- **Not GameNative or Banana Native.** Banana Native is Vulkan. GameNative's games render through DXVK or VKD3D on Vulkan, so ANGLE could touch at most GameNative's older GL output path; its default since 1.4.0 is gamescope (repository, cross-framegen row 30).

### Gaps
- Not checked: whether the Fold 7 ships system ANGLE libraries, or an ANGLE APK.
- No measurement of ANGLE against Qualcomm's OpenGL ES driver on an Adreno 8xx for Dolphin or Ship of Harkinian was found.
- The Beamdog forum post about a per-app "ANGLE Preferences" screen on Samsung could not be read: the page returned about 71 tokens. Dropped.

## Claims table

| id | statement | value | grade | source | source date | device and conditions |
|---|---|---|---|---|---|---|
| pv-01 | Driver line: "Adreno (TM) 830, Vulkan 1.3.284; driver … Date: 04/25/25 Compiler Version: E031.47.18.30 … version 0x80320027, the system's driver; RAM 14.7 GiB, Android SDK 36" | Vulkan 1.3.284; driver 0x80320027; SDK 36 | measured-fold7 | research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log line 47 | 1 Dec 2026 | Fold 7, Banana Native F7 session (started hot; irrelevant to these facts) |
| pv-02 | Qualcomm device extensions on this driver: "QCOM_render_pass_store_ops … QCOM_rotated_copy_commands QCOM_tile_properties QCOM_render_pass_transform … QCOM_image_processing QCOM_image_processing2" | 12 extensions | measured-fold7 | same log, line 142 | 1 Dec 2026 | Fold 7, system driver |
| pv-03 | "display timing yes" | VK_GOOGLE_display_timing available | measured-fold7 | same log, line 163 | 1 Dec 2026 | Fold 7 |
| pv-04 | The loader exposes VK_GOOGLE_display_timing only `if (android::base::GetBoolProperty("service.sf.present_timestamp", false))`, and VK_EXT_hdr_metadata only if `has_HDR_display(false)` | two property gates | read-in-source-or-docs | https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/vulkan/libvulkan/driver.cpp lines 1131–1149 | lineage-23.0, read 3 Dec 2026 | Android 16 loader (LineageOS mirror) |
| pv-05 | Cover screen: "swapchain 1080x2520, 4 images, format 37, FIFO, transform 0x2 (surface 0x2: pre-rotated), refresh 120.67 Hz"; "transform 0x8" the other way | panel-native 1,080 × 2,520 (portrait); ROTATE_90 or ROTATE_270 for landscape | measured-fold7 | same log, lines 183, 294 | 1 Dec 2026 | Fold 7 cover screen, landscape game |
| pv-06 | Inner screen: "swapchain 2184x1968 … transform 0x1 (surface 0x1)" and "transform 0x4 (surface 0x4: pre-rotated)"; "a 2184x1968 view" | panel-native 2,184 × 1,968; IDENTITY or ROTATE_180 for landscape | measured-fold7 | same log, lines 1468, 1474, 1478 | 1 Dec 2026 | Fold 7 inner screen, landscape game |
| pv-07 | After the unfold one swapchain was "1968x2184 … transform 0x2" until "surface rotation 0x2 → 0x1: new swapchain" | one transitional swapchain | measured-fold7 | same log, lines 1469, 1473 | 1 Dec 2026 | Fold 7, unfold during play; cause unexplained |
| pv-08 | The vote moves the panel, which later goes back: "window 30 fps, panel 120.63 Hz" → "display refresh 30.17 Hz"; later "display refresh 120.69 Hz"; inner screen "refresh 30.00 Hz", then "refresh 120.05 Hz" and pace lines at 120.02–120.05 Hz to the end of the log | 120.63 → 30.17 Hz (cover); back to about 120 Hz at times; inner about 120 Hz at the end | measured-fold7 | same log, lines 484, 549, 1375, 1405, 1469, 1474, 1478, 1518–1590 | 1 Dec 2026 | Fold 7; Banana Native votes 30 fps with FIXED_SOURCE and Android's touch boost on (banana/patches/0010) |
| pv-09 | "ADPF features: sessions 1,power efficiency 1,surface binding 0,graphics pipeline 0,auto CPU 0,auto GPU 0; report with GPU time yes" | sessions and power efficiency yes; Android 16 modes no | measured-fold7 | same log, line 172 | 1 Dec 2026 | Fold 7, One UI (8.0 most likely) |
| pv-10 | The six names match Android 16's `APerformanceHintFeature` (`APERF_HINT_SESSIONS` … `APERF_HINT_AUTO_GPU`); `APerformanceHint_isFeatureSupported … __INTRODUCED_IN(36)` | API 36 query | read-in-source-or-docs | https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/include/android/performance_hint.h lines 469–518 | lineage-23.0, read 3 Dec 2026 | Android 16 NDK header |
| pv-11 | `AWorkDuration_setActualGpuDurationNanos` and `APerformanceHint_reportActualWorkDuration2` are `__INTRODUCED_IN(__ANDROID_API_V__)`; `createSessionUsingConfig` and `setNativeSurfaces` are `__INTRODUCED_IN(36)` | GPU time API 35; config and surfaces API 36 | read-in-source-or-docs | same header, lines 206–209, 336–338, 453–456, 576–577 | lineage-23.0, read 3 Dec 2026 | Android NDK |
| pv-12 | "Trying to enable this without also enabling the graphics pipeline mode will cause session creation to fail"; "Trying to use automatic timing when it is unsupported will cause session creation to fail." | auto timing fails here (pv-09) | read-in-source-or-docs | https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/include/android/performance_hint.h lines 708–714, 728–731 | lineage-23.0, read 3 Dec 2026 | Android NDK |
| pv-13 | `ASystemHealth_getGpuHeadroom`: "Available since API level 36"; value "ranges from [0, 100]" or "`Float.NaN` if it's temporarily unavailable"; "ENOTSUP if API or requested params is unsupported"; a call "can take more than 1ms. So it's not recommended to call or wait for this on critical threads." | 0–100; API 36 | read-in-source-or-docs | https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/include/android/system_health.h lines 380–400 | lineage-23.0, read 3 Dec 2026 | Android 16 NDK; untested on the Fold 7 |
| pv-14 | "`dumpsys performance_hint` reports `Hint Session Support: false`" | false | measured-other-device | repository fps/notes/device-samsung-software-levers.md row 04 (https://github.com/Droid-Deck/DroidDeck/issues/64) | 28 Sep 2026 | Galaxy Tab S8 Ultra, One UI 8; not the Fold 7 (contrast pv-09) |
| pv-15 | `ANativeWindow_setFrameRate` "Available since API level 30"; DEFAULT "should be used when displaying game content"; FIXED_SOURCE "should be used for video content"; "won't introduce frame rate throttling" | API 30 / 31 | read-in-source-or-docs | https://developer.android.com/ndk/reference/group/a-native-window | undated, read 3 Dec 2026 | Android NDK |
| pv-16 | "games that use `setFrameRate` with Default compatibility to limit the frame rate, which should not have touch boost" | DEFAULT votes skip touch boost | read-in-source-or-docs | https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/services/surfaceflinger/Scheduler/RefreshRateSelector.cpp lines 542–546, 928–930 | lineage-23.0, read 3 Dec 2026 | Android 16 SurfaceFlinger; Samsung's compositor not read |
| pv-17 | `ANativeWindow_setProducerThrottlingEnabled` "Available since API level 37"; by default "vkPresentKHR() calls will stall the CPU until the GPU is done processing the previous frame" | API 37 (Android 17) | read-in-source-or-docs | https://developer.android.com/ndk/reference/group/a-native-window | undated, read 3 Dec 2026 | Not on Android 16 |
| pv-18 | Swappy "uses the presentation timestamp extensions EGL_ANDROID_presentation_time and VK_GOOGLE_display_timing"; on 60+90+120 Hz devices "120 FPS / 90 FPS / 60 FPS / 45 FPS / 40 FPS / 30 FPS" | 6 pacing rates | vendor-statement | https://developer.android.com/games/sdk/frame-pacing | undated, read 3 Dec 2026 | Google AGDK documentation |
| pv-19 | "Starting in Android 15, with the adaptive refresh rate (ARR) feature, enabled devices can reduce high refresh rate residency" (View votes) | Android 15+ | read-in-source-or-docs | https://developer.android.com/develop/ui/views/animations/adaptive-refresh-rate | undated, read 3 Dec 2026 | Android View toolkit, not games |
| pv-20 | MAILBOX offered `if (min_undequeued_buffers + 1 < max_buffer_count)`, FIFO always, shared modes `if (present_properties.sharedImage)`; IMMEDIATE and "FIFO_RELEAXED" "is not supported" | FIFO, MAILBOX, 2 shared | read-in-source-or-docs | https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/vulkan/libvulkan/swapchain.cpp lines 993, 1002–1003, 1290–1299 | lineage-23.0, read 3 Dec 2026 | Android 16 loader |
| pv-21 | MAILBOX → `setSwapInterval` 0, others 1; "There is no dynamic switching between non-shared present modes." | interval 0 / 1 | read-in-source-or-docs | same file, lines 1762–1764, 2469 | lineage-23.0, read 3 Dec 2026 | Android 16 loader |
| pv-22 | `supportedTransforms = kSupportedTransforms` (IDENTITY, ROTATE_90/180/270, mirrors, INHERIT); `currentTransform` = transform hint; `currentExtent` = window default size | full set always | read-in-source-or-docs | same file, lines 71–80, 1023, 1043–1045 | lineage-23.0, read 3 Dec 2026 | Android 16 loader |
| pv-23 | "Log that the app is not doing pre-rotation." → `FALSE_PREROTATION`; VK_SUBOPTIMAL_KHR "only when the window's transform/rotation changes" | stat per app | read-in-source-or-docs | same file, lines 2167–2169, 2590 | lineage-23.0, read 3 Dec 2026 | Android 16 loader |
| pv-24 | Service "gpu": `--gpustats`, `--gpudriverinfo`, `--gpumem`, `--gpuwork`, `vkjson`, `vkprofiles`; per app "falsePrerotation", "angleInUse", "createdVulkanSwapchain", "vulkanApiVersion" | — | read-in-source-or-docs | https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/services/gpuservice/GpuService.cpp lines 63, 190–191, 218–224; …/libs/graphicsenv/GpuStatsInfo.cpp lines 129–139 | lineage-23.0, read 3 Dec 2026 | Android 16; Samsung may add fields |
| pv-25 | "there's no way for an application to know whether surface rotation handled outside of the application will be free"; "causing 1-3ms hits to frametimes"; "the GPU frequency drops 40%" after pre-rotating | 1–3 ms per frame; −40% GPU clock | measured-other-device | https://developer.android.com/games/optimize/vulkan-prerotation | undated, read 3 Dec 2026 | Pixel 4 XL, shipping titles (Google) |
| pv-26 | "If the Display Processing Unit (DPU) does not natively support rotation, the Vulkan presentation engine can handle this rotation in a separate composition pass"; pre-rotation "is preferred to reduce power consumption"; the extension moves "much of the above-mentioned burden to the graphics driver" | — | read-in-source-or-docs | https://raw.githubusercontent.com/KhronosGroup/Vulkan-Docs/main/appendices/VK_QCOM_render_pass_transform.adoc | Last Modified 2025-06-30 | Khronos / Qualcomm extension text |
| pv-27 | `VK_FORMAT_R8G8B8A8_UNORM = 37`; transform bits IDENTITY 0x1, ROTATE_90 0x2, ROTATE_180 0x4, ROTATE_270 0x8 | — | read-in-source-or-docs | https://raw.githubusercontent.com/KhronosGroup/Vulkan-Headers/main/include/vulkan/vulkan_core.h | header version 369, read 3 Dec 2026 | decodes pv-05, pv-06 |
| pv-28 | Dolphin: "// Prefer identity transform if possible" and takes `currentTransform` only if IDENTITY is unsupported | never pre-rotates on Android (with pv-22) | read-in-source-or-docs | https://raw.githubusercontent.com/dolphin-emu/dolphin/master/Source/Core/VideoBackends/Vulkan/VKSwapChain.cpp lines 310–313 | master, read 3 Dec 2026 | Dolphin's Vulkan backend |
| pv-29 | Dolphin's frames are rotated by the system on the cover screen in landscape and on the inner screen held the 180° way; `falsePrerotation` should read 1 | — | inferred | pv-05, pv-06, pv-22, pv-23, pv-28 | — | Fold 7, Dolphin Vulkan; untested |
| pv-30 | Dolphin present mode: FIFO with VSync; else "Prefer screen-tearing" (IMMEDIATE), then "Use optimized-vsync above vsync." (MAILBOX) | MAILBOX on Android with VSync off (with pv-20) | read-in-source-or-docs | same Dolphin file, lines 229–271 | master, read 3 Dec 2026 | Dolphin's Vulkan backend |
| pv-31 | "Android devices typically support four overlay planes. Attempting to composite more layers than overlays causes the system to use GLES composition for some of them" | about 4 planes | read-in-source-or-docs | https://source.android.com/docs/core/graphics/hwc | undated, read 3 Dec 2026 | Android general; Fold 7 plane count not read |
| pv-32 | "Disable HW overlays": "Always use GPU for screen compositing" (SurfaceFlinger code 1008); "Force 4x MSAA": "Enable 4x MSAA in OpenGL ES 2.0 apps" | — | read-in-source-or-docs | https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/packages/SettingsLib/res/values/strings.xml lines 940–976; Settings controllers (lineage-23.0) | android16-release, read 3 Dec 2026 | AOSP labels; Samsung may differ |
| pv-33 | "Graphics Driver Preferences": "Default", "Game Driver", "Developer Driver", "System Graphics Driver"; the Game/Developer Driver need `ro.gfx.driver.0` / `ro.gfx.driver.1` | 4 choices in AOSP | read-in-source-or-docs | https://raw.githubusercontent.com/LineageOS/android_packages_apps_Settings/lineage-23.0/res/values/strings.xml lines 12273–12289; GraphicsEnvironment.java lines 77–78 | read 3 Dec 2026 | Android 16 |
| pv-34 | "under graphics driver, I only have option for default and system graphics driver" | 2 choices on Samsung | community-report | https://community.samsung.com/uk-bp/conversations/discussion/isn-t-it-supposed-to-use-vulkan-instead-of-opengl/eu_11998604 | published 28 Mar 2025, modified 22 Feb 2026 | unnamed Samsung phone, One UI 7 beta (Android 15) |
| pv-35 | `isAngleDeveloperOptionEnabled()`: "Temporarily disabling for broader rollout. The feature requires further maturation before general availability." `return false;` | switch disabled | read-in-source-or-docs | https://android.googlesource.com/platform/packages/apps/Settings/+/refs/heads/android16-release/src/com/android/settings/development/graphicsdriver/GraphicsDriverEnableAngleAsSystemDriverController.java | android16-release, read 3 Dec 2026 | AOSP Android 16 |
| pv-36 | Forcing the ANGLE switch: "my phone/os bricked and I had to factory reset it" | 1 report | community-report | Samsung Community thread (pv-34) | published 28 Mar 2025 | unnamed Samsung phone, One UI 7 beta (Android 15) |
| pv-37 | Per-app ANGLE: "angle_gl_driver_selection_pkgs" / "angle_gl_driver_selection_values" (`angle`, `native`, `default`), lists must match in length; APK first, then system ("System ANGLE always exists"); debug package only "if it is a debuggable application, or the device is debuggable" | per-app, no debuggable app needed | read-in-source-or-docs | https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/core/java/android/os/GraphicsEnvironment.java lines 392–499, 527–535, 567–592, 666–680 | android16-release, read 3 Dec 2026 | Android 16; Samsung's ANGLE libraries unverified |
| pv-38 | Game Mode `updateUseAngle`: "TODO (b/188475576): Nothing to do yet." | no ANGLE intervention | read-in-source-or-docs | https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/services/core/java/com/android/server/app/GameManagerService.java lines 1682–1683 | android16-release, read 3 Dec 2026 | Android 16 |
| pv-39 | `cmd game` help: "--downscale [0.3\|0.35\|0.4\| … \|0.9\|disable]"; "--fps: Integer value to set app to run at the specified fps, if supported. 0 to disable."; list-configs, list-modes, mode, reset; "downscale … Deprecated" | downscale 0.3–0.9 in 0.05 steps; fps integer | read-in-source-or-docs | https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/services/core/java/com/android/server/app/GameManagerShellCommand.java lines 393–425 | android16-release, read 3 Dec 2026 | Android 16; untested on One UI 8.0 |
| pv-40 | Every subcommand checks: "it must specify game category in the manifest as android:appCategory=\"game\"" | 5 of 5 subcommands | read-in-source-or-docs | same file, lines 100–108, 120, 140, 167, 296, 347 | android16-release, read 3 Dec 2026 | Android 16 |
| pv-41 | Downscale: `return new CompatScale(1f / scalingFactor);`; opt-out "com.android.graphics.intervention.wm.allowDownscale" | window compat scale | read-in-source-or-docs | GameManagerService.java lines 512, 963 | android16-release, read 3 Dec 2026 | Android 16; needs app restart (Google page) |
| pv-42 | fps: `nativeSetGameModeFrameRateOverride(uid, frameRate)`; SurfaceFlinger order Backdoor → GameManager (only when `game_default_frame_rate` flag off) → the app's setFrameRate; dump "FrameRateOverrides", "(uid, frameRate)" | per-app-ID override | read-in-source-or-docs | GameManagerService.java line 2245; https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/services/surfaceflinger/Scheduler/FrameRateOverrideMappings.cpp lines 22–54, 89–116 | read 3 Dec 2026 | Android 16 |
| pv-43 | Game default rate from `ro.surface_flinger.game_default_frame_rate_override` (60 if unset), off with `debug.graphics.game_default_frame_rate.disabled`, only with flag `gameDefaultFrameRate()`; Settings "Disable default frame rate for games" | 60 fps default where the flag is on | read-in-source-or-docs | GameManagerService.java lines 152–155, 1594–1596, 2254–2290; Settings strings lines 3098–3100 | read 3 Dec 2026 | Android 16; Samsung's flag state unknown |
| pv-44 | "Enabling resize can result in a reduction of up to 30% of GPU and 10% of overall system power usage." | ≤ 30% GPU, ≤ 10% system power | vendor-statement | https://developer.android.com/games/optimize/adpf/gamemode/gamemode-interventions | undated, read 3 Dec 2026 | Google, devices not named |
| pv-45 | GameNative manifest: `android:isGame="true"`, `android:appCategory="game"` | game category | read-in-source-or-docs | https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/AndroidManifest.xml lines 53, 59 | master, read 3 Dec 2026 | official GameNative |
| pv-46 | Dolphin manifest: `android:isGame="true"`, no appCategory; `applicationId = "org.dolphinemu.dolphinemu"`, `targetSdk = 37` | no game category | read-in-source-or-docs | https://raw.githubusercontent.com/dolphin-emu/dolphin/master/Source/Android/app/src/main/AndroidManifest.xml line 46; …/Source/Android/app/build.gradle.kts lines 39–41 | master, read 3 Dec 2026 | Dolphin development builds |
| pv-47 | `isGame` → `FLAG_IS_GAME` only; category from `appCategory` (default UNDEFINED), else `FallbackCategoryProvider` or the category override | — | read-in-source-or-docs | ParsingPackageUtils.java lines 2410, 2443; PackageInfoUtils.java lines 413–414, 513–514 (android16-release) | read 3 Dec 2026 | Android 16 |
| pv-48 | `cmd game` will most likely refuse Dolphin | — | inferred | pv-40, pv-46, pv-47 | — | test with `cmd game list-modes org.dolphinemu.dolphinemu` |
| pv-49 | Banana Native F7 "declares appCategory=game (parsed from banana-native-f7-v0.3.54-…-signed.apk)" | game category | read-in-source-or-docs | repository banana/research/2026-12-02-build3/dossiers.json line 312 | 2 Dec 2026 | F7 build's APK |
| pv-50 | Downscale "accepted but not applied" | not applied | community-report | repository research/12-fold7-heat-fix/evidence/W4-android-thermal-and-performance-apis.md W4-9 | 2 Dec 2026 (repository) | Galaxy A54, One UI 7, one game |
| pv-51 | FrameGuard claims the interventions work on One UI via wireless adb or Shizuku | — | unverified-lead | https://github.com/ArtixForLiving/FrameGuard (search snippet) | not recorded | developer's claim |
| pv-52 | Cover "6.5” Dynamic AMOLED X2 FHD+ (2520 x 1080) 1Hz-120Hz Refresh rate"; main "8.0” Dynamic AMOLED 2X QXGA+ (2184 x 1968) Adaptive refresh rate (1-120Hz)"; at launch "Android 16", "UI 8.0" | 1–120 Hz both | vendor-statement | https://www.samsung.com/uk/support/mobile-devices/galaxy-z-fold7-vs-galaxy-z-fold6-comparison/ | "Updated : 6th November, 2026" | Galaxy Z Fold7 (UK page) |
| pv-53 | Main "Foldable Dynamic LTPO AMOLED 2X, 120Hz, HDR10+", "1968 x 2184 pixels"; cover "Dynamic LTPO AMOLED 2X, 120Hz … 1080 x 2520 pixels" | LTPO both; HDR10+ main | unverified-lead | https://www.gsmarena.com/samsung_galaxy_z_fold7-13826.php | undated, read 3 Dec 2026 | spec aggregator |
| pv-54 | Brief: "Adreno Frame Motion Engine 2.1", "Snapdragon Game Super Resolution", "Snapdragon Adaptive Game Configuration", "Snapdragon Game Post Processing Accelerator", "Snapdragon Shadow Denoiser", "Vulkan® 1.3", "Variable Refresh Rate support for 240 Hz to 1 Hz"; "Certain optional features available subject to Carrier and OEM selection for an additional fee." | AFME 2.1 | vendor-statement | https://docs.qualcomm.com/doc/87-83196-1/87-83196-1_REV_D_Snapdragon_8_Elite_Mobile_Platform_Product_Brief.pdf | Rev D, undated (© 2024) | Snapdragon 8 Elite |
| pv-55 | Product page: "Adreno Frame Motion Engine 2.0 doubles the frame rate of games, with little impact to power" | AFME 2.0 | vendor-statement | repository fps/notes/cross-framegen-upscaling.md row 40 (https://www.qualcomm.com/smartphones/products/8-series/snapdragon-8-elite-mobile-platform.md) | Markdown generated 20 Nov 2026 | Snapdragon 8 Elite; conflicts with pv-54 |
| pv-56 | Leak: Galaxy S25 "Game Assist" using AFME 2.0 | — | unverified-lead | https://www.notebookcheck.net/Samsung-Galaxy-S25-series-tipped-to-offer-enhanced-gaming-experience-with-AFME-2-0-powered-Game-Assist.920833.0.html | 19 Nov 2024 | Galaxy S25 rumour |
| pv-57 | "anecdotal evidence suggests that Samsung's solution [Frame Booster] only offers a modest improvement" | — | community-report | https://www.androidauthority.com/samsung-galaxy-s25-game-mode-feature-3500342/ (archive copy) | 18 Nov 2024 | Samsung phones, unnamed |
| pv-58 | ANF requires "Snapdragon™ 8 Elite Gen 6 and Higher"; `libanf.so` under the "QTI No-Login Binary License" | not this chip | read-in-source-or-docs | https://github.com/SnapdragonGameStudios/adreno-neural-fusion | undated README, read 2–3 Dec 2026 | Qualcomm SDK |
| pv-59 | SGSR: "a group of upscalers tailored to the Adreno™ GPU", "BSD 3-clause"; 1.0.0 2023-06-29, 1.1.0 2024-01-29, 2.0.0 2024-10-21 | 3 releases | read-in-source-or-docs | https://github.com/SnapdragonGameStudios/snapdragon-gsr | last push 16 Oct 2025 (gittrend) | — |
| pv-60 | SGSR 1, edge threshold 4: 0.4756 / 0.3563 / 0.2952 ms; bilinear 0.2476 / 0.1963 / 0.1558 ms | 0.16–0.48 ms | measured-other-device | https://raw.githubusercontent.com/SnapdragonGameStudios/snapdragon-gsr/main/sgsr/v1/README.md | 2023–2024 releases | Snapdragon 888 / 8 Gen 1 / 8 Gen 2, max GPU clock, 1,240 × 576 in (vendor) |
| pv-61 | SGSR 2 at 2.0×: 1.801 ms (2-pass CS), 0.905 ms (2-pass FS), 2.015 ms (3-pass CS); 1.5×: 1.998 / 1.107 / 2.397 ms | 0.9–2.4 ms | measured-other-device | https://raw.githubusercontent.com/SnapdragonGameStudios/snapdragon-gsr/refs/heads/main/sgsr/v2/README.md | 2.0.0, 21 Oct 2024 | Snapdragon 8 Gen 3, max GPU clock, 1,260 × 2,800 out (vendor) |
| pv-62 | Eden: "SGSR: Uses Snapdragon Studios Game Super Resolution … (similar to FSR, but for Adreno devices)"; "SGSR Edge" | — | read-in-source-or-docs | https://github.com/eden-emulator/mirror/blob/master/docs/user/Graphics.md | undated | Eden Switch emulator |
| pv-63 | GameNative 1.4.0's gamescope filters include SGSR; the GL-renderer SGSR PR #2065 was closed unmerged | — | community-report (filter); read-in-source-or-docs (PR) | https://videocardz.com/newz/gamenative-1-4-0-brings-gamescope-to-android-with-fsr-upscaling-and-lsfg-frame-generation ; https://github.com/utkarshdalal/GameNative/pull/2065 | 7 Nov 2026; 22 Oct 2026 | GameNative |
| pv-64 | "Upscaler sgsr1 (default)" | SGSR 1 | measured-fold7 | Fold 7 log line 58 | 1 Dec 2026 | Banana Native F7 |
| pv-65 | Game Booster+ GPU settings: "PreTransform, Texture Filter, Multisample anti-aliasing (MSAA)"; "PreTransform is meant for Vulkan games … offloading GPU work involved in screen rotation"; AP clock limitation came with "One UI 8.5" | 3 GPU settings | community-report | https://sammyguru.com/game-booster-plus-guide/ | 24 Sep 2026, updated 23 Oct 2026 | Galaxy S24, One UI 9 beta |
| pv-66 | Game Booster+ 1.0.01.6 adds One UI 8; a June 2025 update "allowed for in-app updates for GPU settings" | — | community-report | https://www.sammobile.com/news/game-booster-one-ui-8-support-finally-arrives-in-latest-update/ | 18 Aug 2025 | One UI 8 devices |
| pv-67 | Ship of Harkinian Android: "Android requires Android 7 or later and compatible OpenGL ES 3.0 hardware." | OpenGL ES 3.0 | read-in-source-or-docs | https://raw.githubusercontent.com/linkzenic/Shipwright-Ports/main/README.md | main, read 3 Dec 2026 | the port in kit/manifests/soh-oot-n64.json |
| pv-68 | Surface formats beyond RGBA8 (UNORM and SRGB) only `if (AHardwareBuffer_isSupported(&desc))`; extended sRGB listed in `colorSpaceSupportedByVkEXTSwapchainColorspaceOnFP16SurfaceOnly` | — | read-in-source-or-docs | swapchain.cpp lines 162–179, 762–763, 789–877 (lineage-23.0) | read 3 Dec 2026 | Android 16 loader |
| pv-69 | No VK_KHR_present_wait, VK_KHR_present_id or present-timing extension in the Android 16 loader; the only `presentID` is VK_GOOGLE_display_timing's own field | none | read-in-source-or-docs | swapchain.cpp and driver.cpp (lineage-23.0), text search | read 3 Dec 2026 | Android 16 loader |
| pv-70 | Banana Native presents with FIFO and 4 images on both screens | FIFO, 4 images | measured-fold7 | Fold 7 log lines 183, 294, 1474, 1478 | 1 Dec 2026 | Banana Native F7 |
| pv-71 | The game category, not `isGame`, gates Game Mode: `return applicationInfo.category == ApplicationInfo.CATEGORY_GAME;`; on a game coming to the front, "Game power mode ON (first game in foreground)", `setPowerMode(Mode.GAME, true)` and the game default frame rate; `FLAG_IS_GAME` "@deprecated use {@link #CATEGORY_GAME} instead." | category only | read-in-source-or-docs | GameManagerService.java lines 1045–1049, 2318–2349; ApplicationInfo.java lines 420–426 (aosp-mirror android16-release) | read 3 Dec 2026 | Android 16; what Samsung's power stack does with Mode.GAME is unknown |
| pv-72 | `ANativeWindow_setFrameRate` is "Same as ANativeWindow_setFrameRateWithChangeStrategy(window, frameRate, compatibility, ANATIVEWINDOW_CHANGE_FRAME_RATE_ONLY_IF_SEAMLESS)"; ALWAYS: "Change the frame rate even if the transition is going to be non-seamless" | 2 strategies; ALWAYS from API 31 | read-in-source-or-docs | https://developer.android.com/ndk/reference/group/a-native-window | undated, read 3 Dec 2026 | Android NDK |
| pv-73 | "22 cover-screen pace lines, 17 near 30 Hz, 5 near 120 Hz; all 4 inner-screen lines 120.02-120.05 Hz" | 17 of 22 near 30 Hz (cover); 0 of 4 (inner) | measured-fold7 | repository research/12-fold7-heat-fix/evidence/W10-folded-against-unfolded-and-display-power.md (re-count of the 1 Dec log) | 2 Dec 2026 | Fold 7, Banana Native F7, FIXED_SOURCE vote |
| pv-74 | "The returns to about 120 Hz come with window, rotation and unfold events"; the runner "does not resend the rate after a swapchain is recreated"; "Touch is not established as the cause, and a controller is not a fix" | — | inferred | repository banana/research/2026-12-02-build3/dossiers.json H10–H12 | 2 Dec 2026 | analysis of three Fold 7 Banana Native logs of 1 Dec 2026 and the runner's code |
| pv-75 | Banana Native's ADPF switches: `DM_VK_ADPF_GPU` carries the frame's GPU time "when the platform has `AWorkDuration`"; `DM_VK_ADPF_PIPELINE`: "a session the platform refuses as one is made plainly" | — | read-in-source-or-docs | repository banana/withdrawn/0005-Banana-Native-F7-the-GPU-clock-floor-follows-the-fra.patch (switch table) | 2 Dec 2026 (repository) | Banana Native F7 runner |
| pv-76 | Samsung's Good Lock moderator: One UI 8.5's per-game CPU and GPU settings replace "게임 부스터 GPU 설정 켜기" (Turn on Game Booster GPU settings; translation mine) | — | vendor-statement | repository W2-5 (https://community.samsung.com/kr/conversations/good-lock/one-ui-8-5-good-lock-%EC%86%8C%EA%B0%9C/r1_36606559) | 21 Jan 2026 | Samsung Good Lock team, One UI 8.5 |

## Inventory table

| feature | who provides it | available on One UI 8.0? | how to use it | which of the owner's apps can benefit |
|---|---|---|---|---|
| SGSR 1 (spatial upscaler) | Qualcomm, open source (BSD 3-clause) | Yes: it is app code | Inside the app: Banana Native's upscaler setting (sgsr1 is the default); GameNative's gamescope filter list (news report) | Banana Native (in use); GameNative (gamescope, unconfirmed in source); Dolphin no |
| SGSR 2 (temporal) | Qualcomm, open source | Yes: app code, needs depth and motion vectors | Inside the app | Banana Native (games that ask for DLSS, repository); not Dolphin or GameNative |
| AFME 2.x (frame generation) | Qualcomm, licensed to phone makers | Unknown; no API; Samsung has not documented it | None for users or apps | None |
| Adaptive Game Configuration, Game Post Processing Accelerator, Shadow Denoiser | Qualcomm, phone-maker options | No public API found | — | None |
| Adreno Neural Fusion SDK | Qualcomm | No: needs 8 Elite Gen 6 or newer | — | None |
| Qualcomm Vulkan extensions (render pass transform, rotated copies, image processing 1 and 2, tile properties and others) | Qualcomm driver `0x80320027` | Yes (measured) | App code | Dolphin (render pass transform for pre-rotation); Banana Native |
| ADPF hint sessions with GPU time | Android 15 API, Samsung power stack | Yes (measured) | App code: `APerformanceHint_reportActualWorkDuration2` | Banana Native (uses it); GameNative and Dolphin unknown |
| ADPF graphics pipeline, surface binding, auto timing | Android 16 API | No (measured 0) | — | None |
| CPU and GPU headroom queries | Android 16 NDK (`ASystemHealth_*`) | Unknown (not probed) | App code; ENOTSUP when missing | Banana Native's governor could probe it |
| App frame-rate vote (`ANativeWindow_setFrameRate`) | Android 11+ | Yes: measured 120 → 30 Hz, but the panel goes back to about 120 Hz after window, rotation and unfold events | App code; DEFAULT for games; the ALWAYS change strategy since API 31 | Banana Native (uses it, with FIXED_SOURCE and ONLY_IF_SEAMLESS); GameNative and Dolphin unknown |
| Window touch boost off (`Window.setFrameRateBoostOnTouchEnabled(false)`) | Android 15+ | Yes by API level (35); effect unmeasured | App code; Banana Native `DM_VK_FRAME_RATE_TOUCH=0` | Banana Native (A/B switch); others unknown |
| GAME power mode | Android GameManager, then the phone maker's power stack | Sent by Android's code for game-category apps; Samsung's response unknown | Automatic | GameNative, Banana Native F7; Dolphin probably not |
| Game Mode fps override | Android GameManager, SurfaceFlinger | Unverified | `adb shell cmd game set --fps 30 <package>`; undo `--fps 0` | GameNative, Banana Native F7; Dolphin probably refused |
| Game Mode downscale | Android GameManager, WindowManager | Unverified; a One UI 7 user saw it not applied | `adb shell cmd game set --downscale 0.7 <package>`, then restart the app | Little: these apps set their own render resolution |
| 60 Hz default for games | Android 15+ GameManager, behind a flag | Unknown | Developer options › Disable default frame rate for games (if shown); `getprop` checks below | GameNative, Banana Native (game category); harmless for 30 fps caps |
| VK_GOOGLE_display_timing | Android loader | Yes (measured) | App code | Banana Native (uses it); Dolphin and GameNative unknown |
| Swappy (Android Frame Pacing) | Google AGDK library | Yes (library inside an app) | App code | None of the three is known to use it |
| FIFO and MAILBOX present modes | Android loader | Yes; IMMEDIATE and FIFO_RELAXED refused | App code | Dolphin (MAILBOX with VSync off), all |
| Present-wait and present-timing extensions | — | No (absent from Android 16's loader) | — | None |
| Present without CPU stall (`setProducerThrottlingEnabled`) | Android 17 API | No (One UI 9 only) | — | Would help apps that stall in present; not worth an update |
| App pre-rotation | Vulkan, Android | Yes | App code: `preTransform = currentTransform` | Banana Native (does it); Dolphin (does not); GameNative unknown |
| Game Booster+ PreTransform | Samsung (Good Lock) | Probably (module on One UI 8 since Aug 2025) | Good Lock › Game Booster+ › GPU settings (exact 8.0 path unseen) | Dolphin on the cover screen (untested) |
| Game Booster+ Texture Filter and MSAA | Samsung (Good Lock) | Probably | Same screen | None expected (MSAA adds GPU work) |
| Game Booster+ AP clock limitation | Samsung (Good Lock) | No if the phone is on One UI 8.0 (most likely); yes on 8.5 | Good Lock › Game Booster Plus › CPU/GPU Control › game › AP clock limitation (repository lever 10) | GameNative, Banana Native (a per-game ceiling) |
| Game Booster per-game FPS and resolution | Samsung Gaming Hub | Yes (repository W2-7: FPS 20 to 60 and resolution) | Gaming Hub › More options › Game Booster › Customisations for individual games (repository cross-framegen row 42, from Samsung's page) | Apps Samsung treats as games; covered in research 12 |
| Motion smoothness Standard (60 Hz) | Samsung | Yes | Settings › Display › Motion smoothness | Covered in research 12 |
| Panel 1–120 Hz (LTPO); chip VRR 240–1 Hz | Samsung panel, Qualcomm display processor | 1–120 Hz per Samsung; 30 Hz measured under a vote | Through the app's vote | All |
| Display-processor overlays | Samsung HWC, Qualcomm display processor | Yes, always on | Keep Developer options › Disable HW overlays off | All |
| 10-bit, FP16, HDR swapchains | Android loader and buffers; HDR metadata needs a board flag | Formats likely; HDR metadata unknown | App code | None needed for these targets |
| Per-app ANGLE | Android GraphicsEnvironment | Settings exist; Samsung's ANGLE libraries unverified | `adb shell settings put global angle_gl_driver_selection_pkgs <package>` and `… angle_gl_driver_selection_values angle` | Ship of Harkinian (OpenGL ES 3.0), Dolphin's OpenGL backend, as a test |
| Experimental: Enable ANGLE | AOSP Settings | Disabled by design (greyed out) | Do not force it | None |
| Graphics Driver Preferences (Game Driver) | Android plus a driver package from the phone maker | Samsung shows Default and system only (one report) | — | None |
| Force 4x MSAA, Profile HWUI rendering, Force peak refresh rate | AOSP Developer options | Probably present | Keep off | None |
| Show refresh rate | AOSP Developer options | Probably present | Developer options › Show refresh rate | All: watch the vote work |

## What the Fold 7 can use

**Now, no build needed:**

1. **Dolphin: play on the inner screen,** the way round that needs no turn. *Corrected 8 Dec 2026 (chain {{ours:L19.27}}):* the way round is Dolphin's Screen Orientation During Emulation setting, not the grip.
   - To see which way that is: `adb shell dumpsys gpu --gpustats`, look for `appPackageName = org.dolphinemu.dolphinemu`, then `falsePrerotation`.
   - It reads 1 if Dolphin was ever drawn needing a turn since the last restart. That clearing on restart is inferred: the stats live in a service's memory.
2. **Dolphin on the cover screen: try Game Booster+'s PreTransform** for Dolphin (Good Lock › Game Booster+ › GPU settings; the exact One UI 8.0 path was not seen). Then read `falsePrerotation` and Dolphin's own frame time. Untested; may restart the game.
3. **Read-only checks, 5 minutes over wireless adb:**
   - `adb shell getprop ro.build.version.oneui`: the One UI version (8.0 or 8.5), which decides the AP clock limitation; `python3 kit/f7.py doctor` reads it too.
   - `adb shell getprop service.sf.present_timestamp`: should print true, since display timing is on.
   - `adb shell getprop ro.surface_flinger.game_default_frame_rate_override` and `adb shell getprop debug.graphics.game_default_frame_rate.disabled`: is the 60 Hz game default set?
   - `adb shell getprop ro.gfx.driver.0`: empty means no Game Driver on this phone.
   - `adb shell getprop ro.hardware.egl`: the system OpenGL ES driver's name.
   - `adb shell getprop ro.surface_flinger.has_HDR_display`: the HDR metadata gate. The property's full name was not confirmed in this session; only the sysprop accessor `has_HDR_display` was read.
   - `adb shell cmd game list-modes app.gamenative`, `adb shell cmd game list-modes dev.nxnative.android.f7` and `adb shell cmd game list-modes org.dolphinemu.dolphinemu`: which apps Android treats as games.
   - `adb shell cmd gpu vkjson > vk.json`: the driver's full Vulkan report, for the Adreno 830 report.
   - `adb shell dumpsys performance_hint`: the hint-session support line (repository W4-12).
4. **A platform cap test for GameNative:**
   - `adb shell cmd game set --fps 30 app.gamenative`;
   - then `adb shell dumpsys SurfaceFlinger | grep -A8 FrameRateOverrides`;
   - undo with `adb shell cmd game set --fps 0 app.gamenative`, then `adb shell cmd game mode standard app.gamenative` (the help text limits `reset` to non-custom modes).

   If the dump shows nothing, Android's `game_default_frame_rate` flag may be on (Q5b): watch Developer options › Show refresh rate instead. This is a second route to compare with GameNative's own limiter, which stays the decision.
5. **Keep off:**
   - Developer options › Force 4x MSAA;
   - Disable HW overlays;
   - Force peak refresh rate;
   - Experimental: Enable ANGLE.

**For the app builds (repository work, the owner's call):**

6. **Banana Native:** Android 16's source backs the repository's planned panel A/B (`DM_VK_FRAME_RATE_COMPAT=1` for DEFAULT, `DM_VK_FRAME_RATE_TOUCH=0`): DEFAULT is the value for games, and SurfaceFlinger skips touch boost for it. The dossier names two more code changes: re-send the vote after each new swapchain, and try the ALWAYS change strategy (`ANativeWindow_setFrameRateWithChangeStrategy`, API 31).
7. **Banana Native:** log `ASystemHealth_getGpuHeadroom` once per session from a side thread. ENOTSUP, NaN or a value settles open item W4-11.
8. **Dolphin (upstream request, not a repository patch):** pre-rotate.
   - Create the swapchain with `preTransform = currentTransform` and the panel-native extent, and turn the final presentation pass.
   - Or use `VK_QCOM_render_pass_transform`, which the Fold 7's driver has.
9. **Ship of Harkinian:** only if its OpenGL ES renderer shows glitches on the Adreno 830, try per-app ANGLE with the four commands in Q6, then check `angleInUse` for its package.

## Contradictions with the repository

1. **AFME version.**
   - [cross-framegen-upscaling.md](../../fps/notes/cross-framegen-upscaling.md) row 40 has "Adreno Frame Motion Engine 2.0" from Qualcomm's product page (20 Nov 2026).
   - The 8 Elite product brief (87-83196-1 Rev D) says "Adreno Frame Motion Engine 2.1".
   - Both are Qualcomm's own documents. The report should say "AFME 2.x (Qualcomm's pages differ)". Neither changes availability: no API either way.
2. **Banana Native's game category.**
   - [W4-9](../../12-fold7-heat-fix/evidence/W4-android-thermal-and-performance-apis.md) says "Our manifest's category is unverified".
   - The build-3 dossier (2 Dec 2026, [dossiers.json line 312](../../../banana/research/2026-12-02-build3/dossiers.json)) says the F7 APK "declares appCategory=game". That makes W4-9's sentence stale.
3. **Which Android the levers note assumes.**
   - [device-samsung-software-levers.md](../../fps/notes/device-samsung-software-levers.md) is titled "One UI 9 / Android 17" and describes the phone that way.
   - The phone runs Android 16 (STATE). The `cmd game` syntax it gives matches Android 16's source (pv-39, pv-40), so its commands still apply; only the framing is stale.
4. **Hint sessions on Samsung.**
   - Levers row 04 ("Hint Session Support: false", Tab S8 Ultra, One UI 8) is correct for its device. It must not be carried over to the Fold 7.
   - The Fold 7's own log reports hint sessions supported (pv-09).
5. **"Android 15 and later default games to 60 Hz"** (levers row 17).
   - In Android 16's source the default applies only when the `game_default_frame_rate` flag is on (pv-43). Whether Samsung's build turns it on is unknown.
   - So it is "may default to 60 Hz", to be checked with the `getprop` lines above.
   - Row 18 already doubts that Samsung keeps the mechanism. The flag is one more reason, and the default also needs the game category (pv-71).
6. **Game Booster+ GPU settings** (levers lever 10: they "target native Android games and are untested on a translated Vulkan stream").
   - That stays true for GameNative.
   - Dolphin is a native Android Vulkan app with a measured-in-source rotation gap, and PreTransform targets "screen rotation" for "Vulkan games". So PreTransform is a candidate for one of the owner's apps, not irrelevant to all of them.

## Dead ends

- **Blocked hosts.**
  - android.googlesource.com raw files: HTTP 403 through the proxy. Read from the aosp-mirror and LineageOS GitHub mirrors instead.
  - aosp-mirror's `platform_frameworks_native` returned 404; read LineageOS `lineage-23.0` instead.
  - `gh api` on the LineageOS repositories returned 403; raw file paths worked.
  - registry.khronos.org and www.samsung.com did not resolve through WebFetch. Khronos text was read from the Vulkan-Docs and Vulkan-Headers GitHub repositories; Samsung's UK comparison page was read through the OpenResearch fetcher.
- **Pages that did not load.**
  - developer.android.com's SystemHealthManager reference returned 404 through WebFetch and timed out through OpenResearch; the NDK header `system_health.h` was read instead.
  - The NDK Performance Hint reference fetched through WebFetch dropped the "Available since API level" lines; `performance_hint.h` was read instead.
  - The Beamdog forum post (16 Jun 2025) about a per-app "ANGLE Preferences" screen returned about 71 tokens; its claim was dropped.
  - The GitHub API returned no commit data for Dolphin's `VKSwapChain.cpp`, so the Dolphin source is dated by its read date.
- **Searches with no result.**
  - No AFME SDK, API or developer page was found.
  - A first search for Ship of Harkinian's Android renderer found nothing; the repository's manifest pointed to linkzenic/Shipwright-Ports.
  - The OpenResearch search engines failed early in the session; WebSearch was used instead.

## Open questions

1. **Does the Fold 7's display processor turn a non-pre-rotated layer for free?**
   - Test: Dolphin on the cover screen in landscape, then `adb shell dumpsys SurfaceFlinger` and look for the composition type of Dolphin's layer. In AOSP terms, device composition means the display processor and client composition means the GPU. One UI's dump format was not read.
   - Then compare Dolphin's frame time against the inner screen.
2. **Does `cmd game set --fps` take effect on One UI 8.0, and where does it show?** Check both the "FrameRateOverrides" dump and the app's own frame rate.
3. **Is the `game_default_frame_rate` flag on in Samsung's Android 16,** and does it hold GameNative and Banana Native at 60 fps when they do not vote?
4. **Does adding Dolphin to Gaming Hub, or marking it in Game Booster+ › Game category settings, make Android's `cmd game` accept it?** Test with `list-modes` after adding.
5. **Does the Fold 7 ship ANGLE?** `ro.hardware.egl`, an ANGLE package in `adb shell pm list packages`, and a per-app test with `angleInUse`.
6. **Does `ASystemHealth_getGpuHeadroom` answer on the Fold 7?** Value, NaN or ENOTSUP.
7. **What panel rate does a 20 fps vote give?** 20, 40, 60 or 120 Hz.
8. **Which lever keeps the inner panel at 30 Hz?** DEFAULT compatibility, touch boost off, the ALWAYS strategy, or re-sending the vote after a new swapchain. This is the repository's open A/B (dossier H10–H12).
9. **Does GameNative's gamescope or GL output pre-rotate,** and does GameNative vote a frame rate? Check `falsePrerotation` for `app.gamenative`, and Developer options › Show refresh rate.
10. **No Adreno 830 SGSR timing.** One logged Banana Native session with SGSR 1 against bilinear would give one.
11. **What do Game Booster+'s PreTransform, Texture Filter and MSAA do inside the driver?** They are undocumented, and it is unknown whether they reach emulators.
12. **Which of the two inner-screen landscape directions is the identity one?** The log shows both (0x1 and 0x4) without naming them.

## Sources

**The phone and the repository:**
- Fold 7 log, Banana Native F7 session: research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log (1 Dec 2026).
- banana/patches/0010-Banana-Native-F7-live-panel-readings-and-two-panel-A.patch and 0005 (repository, read 3 Dec 2026).
- banana/research/2026-12-02-build3/dossiers.json, including H10–H12 on the frame-rate vote (2 Dec 2026).
- research/12-fold7-heat-fix/evidence/W2-samsungs-settings-on-one-ui-8.md, W4-android-thermal-and-performance-apis.md and W10-folded-against-unfolded-and-display-power.md (2 Dec 2026).
- research/12-fold7-heat-fix/05-samsung-settings.md (2 Dec 2026).
- research/fps/notes/device-samsung-software-levers.md and cross-framegen-upscaling.md (2 Dec 2026).
- kit/manifests/soh-oot-n64.json and kit/f7kit/doctor.py (repository, read 3 Dec 2026).

**Android 16 source** (read 3 Dec 2026; frameworks/base from aosp-mirror `android16-release`, the rest from LineageOS `lineage-23.0`):
- GameManagerShellCommand.java: https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/services/core/java/com/android/server/app/GameManagerShellCommand.java
- GameManagerService.java: https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/services/core/java/com/android/server/app/GameManagerService.java
- GraphicsEnvironment.java: https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/core/java/android/os/GraphicsEnvironment.java
- ParsingPackageUtils.java: https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/core/java/com/android/internal/pm/pkg/parsing/ParsingPackageUtils.java
- PackageInfoUtils.java: https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/services/core/java/com/android/server/pm/parsing/PackageInfoUtils.java
- ApplicationInfo.java: https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/core/java/android/content/pm/ApplicationInfo.java
- SettingsLib strings: https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android16-release/packages/SettingsLib/res/values/strings.xml
- Vulkan loader swapchain.cpp: https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/vulkan/libvulkan/swapchain.cpp
- Vulkan loader driver.cpp: https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/vulkan/libvulkan/driver.cpp
- RefreshRateSelector.cpp: https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/services/surfaceflinger/Scheduler/RefreshRateSelector.cpp
- FrameRateOverrideMappings.cpp: https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/services/surfaceflinger/Scheduler/FrameRateOverrideMappings.cpp
- GpuService.cpp: https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/services/gpuservice/GpuService.cpp
- GpuStatsInfo.cpp: https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/libs/graphicsenv/GpuStatsInfo.cpp
- performance_hint.h: https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/include/android/performance_hint.h
- system_health.h: https://raw.githubusercontent.com/LineageOS/android_frameworks_native/lineage-23.0/include/android/system_health.h
- Settings strings: https://raw.githubusercontent.com/LineageOS/android_packages_apps_Settings/lineage-23.0/res/values/strings.xml
- development_settings.xml: https://raw.githubusercontent.com/LineageOS/android_packages_apps_Settings/lineage-23.0/res/xml/development_settings.xml
- Settings controllers (Enable ANGLE, Graphics driver app preference, Force MSAA, Hardware overlays): https://raw.githubusercontent.com/LineageOS/android_packages_apps_Settings/lineage-23.0/src/com/android/settings/development/
- Enable ANGLE controller on AOSP's own site: https://android.googlesource.com/platform/packages/apps/Settings/+/refs/heads/android16-release/src/com/android/settings/development/graphicsdriver/GraphicsDriverEnableAngleAsSystemDriverController.java

**Android documentation** (all undated pages, read 3 Dec 2026):
- Vulkan pre-rotation guide: https://developer.android.com/games/optimize/vulkan-prerotation
- Game Mode interventions: https://developer.android.com/games/optimize/adpf/gamemode/gamemode-interventions
- Frame Pacing library: https://developer.android.com/games/sdk/frame-pacing
- Adaptive refresh rate: https://developer.android.com/develop/ui/views/animations/adaptive-refresh-rate
- NDK Native Window: https://developer.android.com/ndk/reference/group/a-native-window
- NDK Performance Hint: https://developer.android.com/ndk/reference/group/a-performance-hint
- Hardware Composer HAL: https://source.android.com/docs/core/graphics/hwc

**Khronos** (read 3 Dec 2026):
- VK_QCOM_render_pass_transform appendix (Last Modified 2025-06-30): https://raw.githubusercontent.com/KhronosGroup/Vulkan-Docs/main/appendices/VK_QCOM_render_pass_transform.adoc
- vulkan_core.h (header version 369): https://raw.githubusercontent.com/KhronosGroup/Vulkan-Headers/main/include/vulkan/vulkan_core.h

**Apps** (read 3 Dec 2026):
- Dolphin, master: https://raw.githubusercontent.com/dolphin-emu/dolphin/master/Source/Core/VideoBackends/Vulkan/VKSwapChain.cpp , https://raw.githubusercontent.com/dolphin-emu/dolphin/master/Source/Android/app/src/main/AndroidManifest.xml , https://raw.githubusercontent.com/dolphin-emu/dolphin/master/Source/Android/app/build.gradle.kts
- GameNative, master: https://raw.githubusercontent.com/utkarshdalal/GameNative/master/app/src/main/AndroidManifest.xml
- GameNative PR #2065 (closed 22 Oct 2026): https://github.com/utkarshdalal/GameNative/pull/2065
- Ship of Harkinian Android, main: https://raw.githubusercontent.com/linkzenic/Shipwright-Ports/main/README.md
- Eden graphics guide (undated): https://github.com/eden-emulator/mirror/blob/master/docs/user/Graphics.md

**Qualcomm:**
- Snapdragon 8 Elite product brief, 87-83196-1 Rev D (undated, © 2024): https://docs.qualcomm.com/doc/87-83196-1/87-83196-1_REV_D_Snapdragon_8_Elite_Mobile_Platform_Product_Brief.pdf , PDF copy https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-8-Elite-Platform-Product-Brief.pdf
- SGSR repository (releases 29 Jun 2023, 29 Jan 2024, 21 Oct 2024): https://github.com/SnapdragonGameStudios/snapdragon-gsr , v1 README https://raw.githubusercontent.com/SnapdragonGameStudios/snapdragon-gsr/main/sgsr/v1/README.md , v2 README https://raw.githubusercontent.com/SnapdragonGameStudios/snapdragon-gsr/refs/heads/main/sgsr/v2/README.md
- gittrend entry (last push 16 Oct 2025): https://gittrend.io/repo/SnapdragonGameStudios/snapdragon-gsr
- Adreno Neural Fusion repository (undated README): https://github.com/SnapdragonGameStudios/adreno-neural-fusion

**Samsung and the press:**
- Samsung UK, Galaxy Z Fold7 against Z Fold6 (updated 6 Nov 2026): https://www.samsung.com/uk/support/mobile-devices/galaxy-z-fold7-vs-galaxy-z-fold6-comparison/
- GSMArena, Galaxy Z Fold7 specifications (undated): https://www.gsmarena.com/samsung_galaxy_z_fold7-13826.php
- SammyGuru, Game Booster+ guide (24 Sep 2026, updated 23 Oct 2026): https://sammyguru.com/game-booster-plus-guide/
- SamMobile, Game Booster+ One UI 8 support (18 Aug 2025): https://www.sammobile.com/news/game-booster-one-ui-8-support-finally-arrives-in-latest-update/
- Samsung Community Korea, the Good Lock team's One UI 8.5 post (21 Jan 2026; quoted through the repository's W2-5, not opened here): https://community.samsung.com/kr/conversations/good-lock/one-ui-8-5-good-lock-%EC%86%8C%EA%B0%9C/r1_36606559
- Samsung Community, "Isn't it supposed to use Vulkan instead of OpenGL?" (published 28 Mar 2025, modified 22 Feb 2026): https://community.samsung.com/uk-bp/conversations/discussion/isn-t-it-supposed-to-use-vulkan-instead-of-opengl/eu_11998604
- Notebookcheck, S25 Game Assist leak (19 Nov 2024): https://www.notebookcheck.net/Samsung-Galaxy-S25-series-tipped-to-offer-enhanced-gaming-experience-with-AFME-2-0-powered-Game-Assist.920833.0.html
- Android Authority, S25 game mode leak (18 Nov 2024, archive copy): https://www.androidauthority.com/samsung-galaxy-s25-game-mode-feature-3500342/
- VideoCardz, GameNative 1.4.0 (7 Nov 2026): https://videocardz.com/newz/gamenative-1-4-0-brings-gamescope-to-android-with-fsr-upscaling-and-lsfg-frame-generation
- FrameGuard (search snippet only, date not recorded): https://github.com/ArtixForLiving/FrameGuard
