# Evidence L2: The runner's GPU clock floor

One research pass gathered these findings and a second, skeptical pass tried to refute each one against its sources. Where the second pass corrected a finding, the corrected wording is shown and the first wording is dropped.

| ID | Finding | Kind | Applies to | Re-check | What it means for the fix |
|---|---|---|---|---|---|
| L2-1 | By default our build asks the kernel for the GPU's highest allowed clock in every scene on this phone. The system driver lacks VK_QCOM_queue_perf_hint, so the floor is a KGSL power constraint; this kernel takes only 'highest'; the default is 100; it is sent again every 30 frames. All 26 pace lines read 'GPU clock floor KGSL 100 % (0)': way, floor given, call result (0 = accepted). | read in source | Fold 7 direct | confirmed | Turn the floor off on this phone: now with DM_VK_GPU_FLOOR=0, and by default in the next build. |
| L2-2 | Upstream fixed this in one commit after v0.3.54: 024b2509d82e4341df886b0f02c477ebdc5e12e2 (29 Nov 2026), PR #710, merged into android 30 Nov 2026. With DM_VK_GPU_FLOOR unset, floor_def() returns 0 where the floor is the KGSL constraint on a host-DCVS kernel, unless Keep GPU clock up is on. It is missing from patches-since-base because android's history was re-imported. | documented | other | confirmed | Take upstream's commit instead of writing our own change, and name PR #710 in the build's README. |
| L2-3 | The commit goes into our build with no new Prepare and no other upstream change: four host and docs paths. I rebuilt its four files from v0.3.54 (blob ids equal upstream's), applied them as apply-picks.sh would (three-way, clean), re-applied patches 0001-0003, and got the same tree as with the saved patch. The patched floor code compiles with stubs and the default's truth table holds. | measured | Fold 7 direct | confirmed | Append the line in the research notes to picks.tsv; if the fetch fails, use the research notes as patches/0004 instead, never both. CI must still run the Android build and Python checks. |
| L2-4 | Without a new build, one line turns the floor off: DM_VK_GPU_FLOOR=0 in the game page › Performance › Advanced › Extra environment. It applies at the next start and is also a live switch through ctl.txt. The log then shows '[adv] DM_VK_GPU_FLOOR=0', 'GPU clock floor (KGSL): 0 % (default governor): 0' and 'GPU clock floor KGSL 0 % (0)' in every pace line. | read in source | Fold 7 direct | confirmed | Type the line before the next session, check those three log lines, and leave Keep GPU clock up off. Do not use DM_VK_GPU_FLOOR_KGSL=0: it switches to the ADPF floor. |
| L2-5 | Qualcomm's KGSL source: the constraint is armed at every submission of a flagged context, lasts the idle timeout (default 80 ms) and until that submission retires, and overrides every governor request with max_pwrlevel, the slower of the user cap and the thermal cap. So it holds the top allowed clock through idle frames and cannot exceed a thermal cap: this session read 160/160 and 222/222 MHz. | read in source | same chip (Snapdragon 8 Elite / Adreno 830) | confirmed | Blame the floor for wasting power on a cool phone, not for this session's 3 to 5 fps: at status 4 the thermal cap set the clock. The fix still needs a cool start. |
| L2-6 | Upstream measured the floor's effect on clocks, on an Adreno 830 (REDMAGIC Astra, Turnip V39, 30 fps cap, balanced mode): 832 MHz with the floor (GPU busy 9.8 to 11.9 ms a frame), 342 to 443 MHz without (19.4 to 22.9 ms), 30.1 fps both ways. Runs lasted about 100 s; a live switch acted within 5 s. | measured | same chip (Snapdragon 8 Elite / Adreno 830) | confirmed | Expect the same frame rate at a much lower clock in light or capped scenes. Prove it on the Fold 7: pace-line GPU MHz 'now' well under 'cap' on a cool phone. |
| L2-7 | No one has measured the floor's effect on temperature or power. Upstream's wiki says such figures are 'not measured yet'. What exists: two players' reports that Donkey Kong Bananza 'heats up extremely quickly' at the same fps since the floor applied, and one run with the floor at 1,200 MHz where the battery went 36 to 39 °C, with no control run. | documented | other | confirmed | Measure it ourselves: at a standing spot on a cool phone, switch DM_VK_GPU_FLOOR live 100, 0, 0, 100, several minutes each; log GPU MHz, thermal headroom and battery temperature. |
| L2-8 | Outdoors the floor changes little, because the GPU is the limit: on an Odin 3 with our preset, Kokiri Forest needs 30.0 ms of GPU time at 1,050 MHz, and on the Astra the adaptive floor stayed at 100 % at 17.4 fps. The saving comes in light scenes and under a frame cap, where the governor can lower clock and voltage instead of idling at the top level. | inferred | same chip (Snapdragon 8 Elite / Adreno 830) | confirmed | Pair floor-off with a 20 fps cap outdoors (the launcher offers it) so slack becomes a lower clock. Do not count on floor-off alone to hold 30 minutes. |
| L2-9 | Documented costs of having no floor: Donkey Kong Bananza stuck at 20 fps (Adreno 840) and Mario Tennis Fever at 30 instead of 60 (Odin 3). Ocarina's 20 fps in 1 start of 6 (Odin 3, system driver) happened with the floor on, from a system cap moved by ADPF reports; Keep GPU clock up cures it and raises a menu from 572 to 986 MHz. | documented | same chip (Snapdragon 8 Elite / Adreno 830) | confirmed | Leave Keep GPU clock up off. Turn it on for a session only if pace lines after a menu show fps under the cap, GPU busy near the frame time and GPU MHz clearly below cap. |
| L2-10 | The automatic modes are no middle setting here. Mode 1 steps 100, 75, 50, 25, 0, and all but 0 are 'highest' on this kernel; upstream measured it staying at 100 %. Mode 2 raises the floor for every submission with draws and has never been measured on a phone. Once the default is 0, both do nothing without DM_VK_GPU_FLOOR=100. | read in source | Fold 7 direct | confirmed | Do not use DM_VK_GPU_FLOOR_AUTO for the heat fix. Choose between the governor (the default after the change) and Keep GPU clock up per game. |
| L2-11 | Upstream did not run the change on Qualcomm's own driver; the pull request says 'nothing changes there'. That is wrong for the Fold 7: its system driver takes the KGSL path, as a Galaxy S25's does in upstream issue #264, so the new default applies. Ocarina on the system driver with the floor off has no published measurement. | inferred | Samsung One UI general | confirmed | Treat the first Fold 7 run with the floor off as a test: cool start, 30 cap, save the log, compare fps and GPU MHz with a floor-on run of the same spot. |
| L2-12 | This session's log cannot show that the floor holds on this driver build: in menus the thermal cap was already the lowest level and in 3D the GPU was saturated, so now equals cap either way. The pace line's cap is the thermal cap (max_gpuclk), not the userspace max_pwrlevel cap that the Odin 3's system moved. | inferred | Fold 7 direct | confirmed | From a cool phone, keep one short floor-on log: a menu line with GPU MHz now equal to cap near 1.1 GHz and GPU busy under 1 ms proves the floor holds. |

## Sources and re-check notes

**L2-1**

- Banana Native F7 source: dm/gfx/vk_android/vka_dev.c:1336 'g_kg_host = r == -EINVAL'; :1350 's >= 100 // g_kg_host ? 1u'; :1388 'int s = VKA_ENV("DM_VK_GPU_FLOOR", 100)'; :1408 'the KGSL rule again every 30 frames'; :1360-1365 vka_floor_state
- session log:146 'GPU clock floor (VK_QCOM_queue_perf_hint): not on this device'; :147 'host DCVS: highest clock only'; :240 'GPU clock floor (KGSL): 100 % (highest): 0'; :484 'GPU clock floor KGSL 100 % (0)'
- Banana Native F7 source: dm/gfx/vk_android/vka_exec.c:658 'vka_gpu_floor();'
- Re-check (confirmed): Read-in-source, Fold 7 direct. vka_dev.c:1336 'g_kg_host = r == -EINVAL', :1350, :1388 default 100, :1408 'again every 30 frames'; log 146, 147, 240. Recount: 26 of 26 'pace up' lines read 'GPU clock floor KGSL 100 % (0)'. Limit: log 148 says the host's filter hooked '0 libraries', so whether the clock is actually held depends on Samsung's driver build, which nobody tested. 'Asks' is proven, 'holds' is not.
  - Banana Native F7 source: dm/gfx/vk_android/vka_dev.c:1336-1410
  - session log:146-148,240,484-1590

**L2-2**

- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/710 (opened 2026-11-29, read 2026-12-02): 'Wick3dPhant0m merged 1 commit from KonkeyDong/BananaNative:gpu-floor-opt-in into android 2026-11-30 14:09:55 +01:00'
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/710.patch: 'From 024b2509d82e4341df886b0f02c477ebdc5e12e2 ... Date: Sun, 29 Nov 2026 00:46:11 +0100 ... 15 files changed, 55 insertions(+), 23 deletions(-)'
- Banana Native upstream: diff-ours-to-android.patch.gz (vka_dev.c): '+static int floor_def(void) { return g_kg_n && g_kg_host && !VKA_ENV("DM_VK_ADPF_SPAN_ANY", 0) ? 0 : 100; }'
- banana branch file: banana-native-f7.yml:207 'android's history was re-imported at the hand-over (a merge there adds the whole tree)'
- Re-check (confirmed): Documented, other. I read the PR page and its .patch on 2 Dec 2026: 'From 024b2509d82e4341df886b0f02c477ebdc5e12e2', 'Date: Sun, 29 Nov 2026 00:46:11 +0100', 15 files, the floor_def line as quoted. Issue #683: 'closed this issue 2026-11-30 14:09:55' and 'referenced this issue from a commit' 024b2509. Locally floor_def appears only inside whole-tree commit 9d7456b0c5. I did not see merge id 74d72d85e0 myself.
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/710.patch
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/710
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/683
  - Banana Native upstream: patches-since-base.txt.gz

**L2-3**

- the research notes (run 2026-12-02): 'Applied patch to 'dm/gfx/vk_android/vka_dev.c' cleanly.' ... 'patch route and pick route: identical trees' ... 'all rows as expected'
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/710.patch index lines, reproduced with git hash-object: vka_dev.c 4b075ae41..ff12796a1, env_switches.tsv 065775079..3f1f56c6c, frame-rate.md 811ea1e5f..44f829c49, symptoms.md 83abe603e..eeab6b3d1
- banana branch file: banana-picks.tsv:13 'The host (dm/gfx/vk_android, dm/host), game.py's host rows and docs/*.tsv are fine.'
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/GameActivity.java:574 'if (Prefs.keepGpuUp(this, id)) env.add("DM_VK_ADPF_SPAN_ANY=1");'
- Re-check (confirmed): Measured (re-run by me), Fold 7 direct. Base blobs rebuilt from changes.diff equal the commit's parents (4b075ae41, 065775079, 811ea1e5f, 83abe603e); results equal upstream's (ff12796a1, 3f1f56c6c, 44f829c49, eeab6b3d1). git apply --check, patch --dry-run and git am --3way pass; the pick route applies cleanly and gives an identical tree; stub compile and truth table pass. Not run by anyone: the Python checks, the Android compile, a fetch of refs/pull/710/head.
  - the research notes
  - the research notes
  - banana branch file: banana-picks.tsv:6-13
  - the research notes

**L2-4**

- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/ShaderState.java:35 'the game page › Performance › Advanced › Extra environment'; GameSettings.java:540 and :1052-1066 (the editor); AdvancedSettings.java:96-106 ('[adv] ' lines); GameActivity.java:798-806 (order: Advanced, env.txt, Extra environment)
- Banana Native F7 source: dm/gfx/vk_android/vka_dev.c:1380 'GPU clock floor%s: %d %% (%s): %d' with 'default governor'; :1393 vka_floor_adpf; vka.h:58 'Switches read again while the game runs'; vka_ctl.c:63-66 (restart-only table has no DM_VK_GPU_FLOOR), :99 'ctl: env %s=%s applied at frame'
- Banana Native upstream: wiki/Settings-Advanced.md:15 'A line in `env.txt` or in a game's **Extra environment** wins over this page.'
- Re-check (confirmed): Read-in-source, Fold 7 direct. ShaderState.java:35, GameSettings.java:538-541 and 1052-1066, GameActivity.java:798-806 (Extra environment last, so it wins), AdvancedSettings.java:103; vka_dev.c:1380 and :1393; vka.h:58; vka_ctl.c:63-66, :99. Details: the log line reads '[adv] DM_VK_GPU_FLOOR=0 (Extra environment)'; after a live change no new 'GPU clock floor (KGSL)' line is printed, only the pace and ctl lines. Writing ctl.txt over adb on One UI 8 is untested.
  - Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/GameActivity.java:798-806
  - Banana Native F7 source: dm/gfx/vk_android/vka_dev.c:1380-1394
  - Banana Native F7 source: dm/gfx/vk_android/vka_ctl.c:63-99

**L2-5**

- https://git.codelinaro.org/clo/la/platform/vendor/qcom/opensource/graphics-kernel/-/raw/gfx-kernel.lnx.15.0.r1-rel/kgsl_pwrctrl.c (Qualcomm reference branch, copyright 2022-2024, read 2026-12-02): 'Apply thermal and max/min limits first. Then force the level with a constraint if one exists.'; 'case KGSL_CONSTRAINT_PWR_MAX: return max_pwrlevel;'; 'If the last timestamp that set the constraint has retired, clear the constraint'
- https://git.codelinaro.org/clo/la/platform/vendor/qcom/opensource/graphics-kernel/-/raw/gfx-kernel.lnx.15.0.r1-rel/adreno_ringbuffer.c: 'kgsl_pwrctrl_set_constraint(device, &context->pwr_constraint, context->id, drawobj->timestamp);'
- https://git.codelinaro.org/clo/la/platform/vendor/qcom/opensource/graphics-kernel/-/raw/gfx-kernel.lnx.15.0.r1-rel/kgsl_pwrctrl.h: 'Only two supported levels, min & max' / '#define KGSL_CONSTRAINT_PWR_MAXLEVELS 2'; Kconfig in the same branch: 'config QCOM_KGSL_IDLE_TIMEOUT ... default 80'
- Banana Native upstream: docs/reference/frame-rate.md:696 'the floor holds, but under a cap ... KGSL's "highest" constraint is that cap'
- session log:484 'GPU MHz 160/160'; :1382 'GPU MHz 222/222'
- Re-check (confirmed): Read-in-source, same chip. CodeLinaro rate-limited me after adreno_ringbuffer.c, so I read the same Qualcomm files in LineageOS's OnePlus sm8750 tree: 'case KGSL_CONSTRAINT_PWR_MAX: return max_pwrlevel;', expiry by interval_timeout and 'at least till the timestamp retires', MAXLEVELS 2, idle timeout 'default 80'. I also found the call the researcher could not: gen8_hwsched_submit_drawobj calls adreno_drawobj_set_constraint. Samsung's kernel and idle timer remain unread. Corrected 3 Dec 2026 (the Adreno 830 report's power check, research/adreno-830/notes/verification/performance-power-observability.verify.md, further finding 14; chain D11.50): both are now read, in three Samsung SM8750 releases (`f43746f`, `f51ca7b`, `aa4ef59`). They have the same constraint code: kgsl_pwrctrl.c, adreno_ringbuffer.c lines 172–186, and gen8_hwsched_submit_drawobj calling adreno_drawobj_set_constraint. The idle timeout is 80 ms: Kconfig defaults to 80, config/sun_consolidate_gpuconf line 5 sets 80, and no device tree overrides it. The Fold 7's own kernel package is unread, so for this phone it is [inferred].
  - https://raw.githubusercontent.com/LineageOS/android_kernel_oneplus_sm8750-modules/lineage-23.2/qcom/opensource/graphics-kernel/kgsl_pwrctrl.c
  - https://raw.githubusercontent.com/LineageOS/android_kernel_oneplus_sm8750-modules/lineage-23.2/qcom/opensource/graphics-kernel/adreno_gen8_hwsched_hfi.c
  - https://raw.githubusercontent.com/LineageOS/android_kernel_oneplus_sm8750-modules/lineage-23.2/qcom/opensource/graphics-kernel/adreno.c
  - https://git.codelinaro.org/clo/la/platform/vendor/qcom/opensource/graphics-kernel/-/raw/gfx-kernel.lnx.15.0.r1-rel/adreno_ringbuffer.c

**L2-6**

- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/683 (opened 2026-11-26 15:22:59 +01:00): '`DM_VK_GPU_FLOOR` from 100 to 0 took the GPU from 832 to 342 MHz within 5 s, GPU busy p50 from 9.8 to 19.4 ms, still 30.1 fps. Started with the floor at 0, it stays at 342-443 MHz at 30.1 fps.'
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/710 (2026-11-29): 'The GPU stays at 342 MHz at 30.1 fps (GPU busy p50 21.5-22.9 ms)' ... 'The GPU stays at 832 MHz at 30.1 fps (GPU busy p50 10.8-11.9 ms)' ... 'Each run was about 100 s, with the phone in its balanced mode.'
- Re-check (confirmed): Measured by upstream, same chip. Issue #683 (2026-11-26) and PR #710 'Checked' carry every number as quoted: 832 to 342 MHz within 5 s, busy p50 9.8 to 19.4 ms, 342-443 MHz from a floor-off start, 30.1 fps, runs of about 100 s, balanced mode. The claim leaves out that the game was Xenoblade Chronicles X and the driver Turnip; the PR says Qualcomm's drivers were not run.
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/683
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/710

**L2-7**

- Banana Native upstream: wiki/Heat-and-Battery.md:3 'Battery drain and temperature figures for the games are **not measured yet** (there is no test of watts or percent per hour)'
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/683 comment by brujo5, 2026-11-26 19:12:25 +01:00: 'Previously, DK Bananza didn't cause the phone to heat up, but now—even though the FPS remains the same—it heats up extremely quickly'
- Banana Native upstream: docs/reference/frame-rate.md:668 '`power/gpu_frequency` read 1,200 MHz throughout ... Battery 36 → 39 °C over the run (thermal status 1 → 3)'
- Banana Native upstream: docs/reference/rendering.md:1669 'four phases of 7 minutes in the order old, fixed, fixed, old' (upstream's method for another switch)
- Re-check (confirmed): Documented, other. Heat-and-Battery.md:3 'not measured yet' is exact; frame-rate.md:668 'Battery 36 → 39 °C over the run (thermal status 1 → 3)' is exact (a run of about 20 s on an Honor PNM-N49, no floor-off temperature beside it). Both #683 comments read as quoted (brujo5 19:12:25, zorritemulor-glitch 23:55:28, 26 Nov 2026). My grep of upstream's docs and wiki found no other floor temperature or power figure.
  - Banana Native upstream: wiki/Heat-and-Battery.md:3
  - Banana Native upstream: docs/reference/frame-rate.md:668
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/683

**L2-8**

- Banana Native upstream: dm/games/0400486024DEC000/README.md:171-173 '`Performance` resolution 1280x720 window / 960x540 3D scene ... GPU at 1050 MHz p50' / 'Stock: GPU busy p50 **30.0 ms** (frame time p50 33.47 ms, 30.2 pace fps'
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/683 (2026-11-26): 'Ocarina of Time 2.0, Kokiri Forest, GPU-bound at 17.4 fps: `DM_VK_GPU_FLOOR_AUTO=1` keeps the floor at 100 % on every frame, with the same fps and GPU time as the fixed floor.'
- Banana Native F7 source: android/app/src/main/java/dev/nxnative/android/Prefs.java:178 'PACE_CAPS = {0, 45, 40, 30, 20}'
- https://raw.githubusercontent.com/LineageOS/android_kernel_oneplus_sm8750-devicetrees/lineage-23.2/qcom/graphics/gpu/sun-gpu-pwrlevels.dtsi (Qualcomm reference table, read 2026-12-02): 832 MHz 'RPMH_REGULATOR_LEVEL_NOM', 342 MHz 'RPMH_REGULATOR_LEVEL_LOW_SVS_D1'
- Re-check (confirmed): Inferred from measured facts, same chip. Ocarina README 171-173: 'GPU busy p50 30.0 ms', 'GPU at 1050 MHz p50', same preset as our session (scale 2, vegetation off); that run had a 60 fps cap on a fan-cooled Odin 3. #683: 17.4 fps line exact. Prefs.java:178 offers 20. The device tree shows 832 MHz NOM and 342 MHz LOW_SVS_D1. The conclusion itself has not been run on any phone.
  - Banana Native upstream: dm/games/0400486024DEC000/README.md:171-173
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/683
  - https://raw.githubusercontent.com/LineageOS/android_kernel_oneplus_sm8750-devicetrees/lineage-23.2/qcom/graphics/gpu/sun-gpu-pwrlevels.dtsi

**L2-9**

- Banana Native upstream: docs/reference/frame-rate.md:665 'The system driver with `DM_VK_GPU_FLOOR=0` gives exactly Turnip's numbers'; :675 'stayed at 30 fps (30 game steps a second) at 342-389 MHz for 2 minutes after the cap went off'; :696 'the floor holds, but under a cap'; :697 'OoT at 30 fps in 6 of 6 (5 of 6 before)'; :698 '572 to 986 MHz in a menu on the Odin 3'
- Banana Native upstream: dm/games/0400486024DEC000/README.md:270 '20 fps for good in 1 of 6 runs on the Odin 3, System Driver v800.72 (2026-11-18)'
- Banana Native upstream: wiki/Settings-Performance.md:75 'so the phone runs warmer and uses more battery'
- Re-check (confirmed): Documented, same chip. frame-rate.md:665 (Bananza 20 fps, Adreno 840), :675 (Mario Tennis 30 fps at 342-389 MHz, Odin 3), :695-698 ('the floor holds, but under a cap', '6 of 6 (5 of 6 before)', '572 to 986 MHz in a menu'); Ocarina README 270; Settings-Performance.md:75. Line 696 also shows Ocarina's own controller dropping to 20 fps, so Bananza's low-clock trap is possible for Ocarina with the floor off; nobody has run that.
  - Banana Native upstream: docs/reference/frame-rate.md:665-698
  - Banana Native upstream: dm/games/0400486024DEC000/README.md:270

**L2-10**

- Banana Native F7 source: dm/gfx/vk_android/vka_dev.c:1168-1192 (floor_auto, steps of 25); :1350 (any floor above 0 sends level 1 on host DCVS); :1382-1401 'DM_VK_GPU_FLOOR_AUTO=2: the floor only for the tail'
- Banana Native upstream: docs/reference/frame-rate.md:680 '`DM_VK_GPU_FLOOR_AUTO=1` does not help on this kernel ... the floor stayed at 100 % nearly all the time'
- Banana Native upstream: docs/reference/rendering.md:1606 'Mode 2 has not been measured on the phone'
- Re-check (confirmed): Read-in-source, Fold 7 direct, true for our tree and for commit 024b2509. vka_dev.c:1168-1192 steps by 25; :1350 sends 'highest' for any floor above 0; frame-rate.md:680 and rendering.md:1606 quotes exact. Limit: upstream's android now makes mode 1 two-step on host DCVS ('int step = host_bin ? top : 25;'), a later, undocumented, unmeasured change that is not in the commit we would take.
  - Banana Native F7 source: dm/gfx/vk_android/vka_dev.c:1168-1192
  - Banana Native upstream: docs/reference/frame-rate.md:680
  - Banana Native upstream: diff-ours-to-android.patch.gz

**L2-11**

- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/710 (2026-11-29): 'Not run: ... Qualcomm's drivers: nothing changes there.'
- https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/264 (opened 2026-11-14; samsung SM-S931B, Android 16, Qualcomm system driver, Banana Native 0.3.22): 'GPU clock floor ×3, last L203: GPU clock floor (KGSL): 100 % (highest): 0'
- session log:147 'GPU clock floor through KGSL: the queue's kernel context 31 (1 descriptor on /dev/kgsl-3d0; host DCVS: highest clock only)'
- Re-check (confirmed): Inferred from source plus documented, Samsung general. PR #710: 'Qualcomm's drivers: nothing changes there.' floor_def tests only 'g_kg_n && g_kg_host', and Fold 7 log 147 shows one KGSL context on host DCVS, so the new default applies. Issue #264 digest: 'samsung SM-S931B, Android 16', 'driver kind: system', 'GPU clock floor (KGSL): 100 % (highest): 0', thermal status 2. Upstream's docs hold no Ocarina run on Qualcomm's driver with the floor off.
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/pulls/710
  - https://git.eden-emu.dev/Wick3dPhant0m/BananaNative/issues/264
  - session log:147

**L2-12**

- session log:484 'GPU busy p50/p90 0.4/0.5 ms ... GPU MHz 160/160'; :1382 'GPU busy p50/p90 346.3/351.4 ms ... GPU MHz 222/222'
- Banana Native F7 source: dm/gfx/vk_android/vka_perf.c:194 'KGSL: gpuclk and max_gpuclk in Hz, the cap lowered by thermal limits'
- https://git.codelinaro.org/clo/la/platform/vendor/qcom/opensource/graphics-kernel/-/raw/gfx-kernel.lnx.15.0.r1-rel/kgsl_pwrctrl.c max_gpuclk_show: 'u32 max_pwrlevel = max_t(u32, READ_ONCE(pwr->thermal_pwrlevel), READ_ONCE(pwr->pmqos_max_pwrlevel));'
- Banana Native upstream: docs/reference/frame-rate.md:696 'the system caps the GPU from userspace (`/sys/class/kgsl/kgsl-3d0/max_pwrlevel`)'
- Re-check (confirmed): Inferred, Fold 7 direct. My table of the 26 pace lines: GPU now equals cap in every one (22 at 160/160, 4 at 222/222), menus at 0.4-2.6 ms busy. vka_perf.c:194 and the kernel's max_gpuclk_show (thermal and PM QoS levels only) match the claim. One phrase is not shown: that 160 MHz is the lowest level, since Samsung's level table is unread.
  - session log:484-1590
  - Banana Native F7 source: dm/gfx/vk_android/vka_perf.c:194
  - https://raw.githubusercontent.com/LineageOS/android_kernel_oneplus_sm8750-modules/lineage-23.2/qcom/opensource/graphics-kernel/kgsl_pwrctrl.c

## Found by the re-check

- The host's ioctl filter hooked nothing on the Fold 7 (log line 148: 'in 0 libraries; 0 kernel contexts created'). Upstream saw Qualcomm build 891.14 reset the constraint about 17,000 times in 75 s (frame-rate.md:673). Whether Samsung's build 4316f069ec lets the floor hold is untested, so the floor's real heat cost on this phone is unknown.
- In the logged session the floor changed nothing: GPU now equals cap in all 26 pace lines (160 or 222 MHz), and the kernel bounds 'highest' by that cap. Turning the floor off can only help sessions that start cool; it would not have changed this session's frame rate or heat.
- Kernel gap closed: on the Adreno 830's hardware-scheduler path gen8_hwsched_submit_drawobj calls adreno_drawobj_set_constraint at every submission (LineageOS android_kernel_oneplus_sm8750-modules, lineage-23.2, adreno_gen8_hwsched_hfi.c, read 2 Dec 2026). The researcher listed this call site as unconfirmed.
- Upstream's android tree has since made DM_VK_GPU_FLOOR_AUTO=1 two-step on host DCVS ('int step = host_bin ? top : 25;', raise threshold 1 ms; diff-ours-to-android.patch.gz, vka_dev.c). It is not in commit 024b2509, not in the docs and unmeasured: a possible later pick, not a setting to rely on now.
- With the floor off, Ocarina may meet the low-clock trap upstream documented for Donkey Kong Bananza (frame-rate.md:666): at 20 fps the governor lowers the clock and the game's controller stays at 20. frame-rate.md:696 shows Ocarina's controller does drop to 20 fps. No run exists; the first floor-off session must check for it.

## Open questions

- Does refs/pull/710/head give the build commit 024b2509? git access to git.eden-emu.dev is refused from this session (403); the pull request page lists exactly that one commit.
- Do upstream's Python checks (test_auto_defaults, test_env_switches, test_advanced_settings) and the Android compile pass on our tree with the change? dm/tools is not in the export; the pull request reports the last two passing on v0.3.54's state.
- Does the KGSL 'highest' constraint really hold on Samsung's kernel with driver build 4316f069ec when the phone is cool, and how low does the governor take the clock in Ocarina's light scenes with the floor off?
- Does One UI move a userspace GPU cap (max_pwrlevel) from the ADPF reports, as the Odin 3's system does? Is /sys/class/kgsl/kgsl-3d0/max_pwrlevel readable over adb on the Fold 7?
- How many degrees or watts does the floor cost on the Fold 7? No measurement exists anywhere I could read.
- Samsung's own GPU level table and KGSL idle timeout: the 160 MHz level is not in Qualcomm's reference table, and I read Qualcomm's reference kernel, not Samsung's.
- Can adb write ctl.txt under Android/data on One UI 8, so the floor can be switched live for an A/B run?
- Which later upstream change made DM_VK_GPU_FLOOR_AUTO=1 two-step on host-DCVS kernels, and was it measured? It is in android's tree but in none of the docs I have.
