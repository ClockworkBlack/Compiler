# Banana Native F7 builds 3 and 4: cool the phone, measure the flicker on this driver, fix the measured draw losses, then settle Keep cave walls

Multi-agent analysis of three Fold 7 logs (1 Dec 2026), our fork and upstream: 6 specialists, 2 verifiers per finding, 3 plan designers, 3 judges, 1 synthesis. Then build 3's patches were implemented, reviewed and fixed (`patch-reviews.json`). Logs: log1 659ef007 (fa69b84, crash; *Corrected* 3 Dec, chain D5.12: no crash or GPU-hang line, Android closed it after it had gone to the background), log2 b808f6f8 (fa69b84, thermal 3), log3 6aaa2771 (775548bf, thermal 4). Log1 and log2 are not in this repository; log3 is, as [research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log](../../../research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log), and its line numbers below match that file.

> **Corrections, 3 December 2026.** Checked against the stored log3, the verifiers' notes in `dossiers.json` and the patches. Fixed in place below, each marked *Corrected*; the JSON files keep their original wording:
> - The draws skipped while pipelines compiled are running totals: log2 had 52 by frame 900 and 62 by frame 1200, not 52-62 per 300 frames (the checks of flicker F5 and FL10 in `dossiers.json`); log1 had 7,379.
> - The mesh arena ran out 1, 5 and 4 times (log1, log2, log3), not 4-5 times a session. Each event is one submission's later mesh draws; which objects they were is not logged ("houses and plants" is one possible look; they may be shadow-pass draws).
> - "Build 4" here means the build the A/B decides (steps 14-19). The build 4 made on 2 Dec carries only patch 0015, Automatic settings; steps 14-19 go into a later build.
> - Log3's first gameplay pace line (L1131) has a GPU busy p50 of 27.4 ms; the 118.6-346.3 ms range starts at L1185.
> - Log3's "0.5-6.8 fps" over L1131-L1590 joins three parts: a scene load at 3.8-6.8 fps (L1131-L1208), a window with a trip out of the app at 0.5 (L1246, the lifecycle lines after L1226) and the 3D scene after it at 2.8-4.6 (L1297-L1590). The title and menus held 27.7-30.2 (L484-L853); 21.6 at L961 as the load began.
> - Keep cave walls' cost against no split on the Odin 3 is about 10 % at every 4th report (village 20.0 → 17.8, field 20.1 → 18.2), not "11-15 %". The field's 16.2 at every 3rd is from a separate warm sweep, and the village was not measured at every 3rd (the checks of S5 and SL6 in `dossiers.json`). Step 12 is marked below; `final.json` (step 12) and `dossiers.json` (the settings summary, S5 and lever SL6) carry a dated note in brackets.
> - Also marked in place on 3 Dec (the JSON files unchanged): patch 0005 drops to the governor after 30-60 light frames, not about 60 (step 4); PR #548's 4.10 → 2.75 W is not the floor's saving alone (step 4); the rule to start and to stop is the start check and the five-second line, not the overlay dot, with no fixed cool-down time (user actions 1 and 9); RAM Plus stays at its default (user action 2); "a cap would lock nothing" held for log2 only (Not doing); log3's 76 present-interval switches were the game's own requests, and at the 30 cap every present kept 2 vsyncs (Root causes, and PR #710 under Not doing); and log1 has no crash line (the list of logs above).
> - *4 Dec 2026:* patch 0005 (step 4) is withdrawn. In every play window of the 3-4 Dec runs its floor sat at 100 % (chain-inbox `2026-12-04-fold7-runs`, RL8), as upstream's #683 found: the span it judges includes the recording. Build 5 picks PR #710 (the floor off by default on this kernel, Keep GPU clock up turns it on); see `banana/README.md`.
> - `dossiers.json` (finding C6, including its second check, and lever CL2) carries a dated note in brackets: the prewarm's end line reads 'prewarm: N of M pipeline keys in …; K left out', and N can stay below M (chain D18.44).

## Summary

Measured: the frame-rate collapse on 775548bf comes from heat, not from the new code. That session was at thermal status 4 from its first line (log3 L123). The GPU was capped at 160-222 MHz and gameplay ran at 0.5-6.8 fps. fa69b84's status-3 session got 443-607 MHz in gameplay and 6.0-17.9 fps. GPU work per draw is the same in both builds (14-25k cycles).

The flashing fences and wood, the golden flashes and the popping have no proven cause on this phone's older driver (0x80320027, V@0800.39):
- The leading candidate is Qualcomm's occlusion counts reading 0 for visible thin objects, which the game then culls for frames. Every published fix and split cadence was measured on 0x80320048.
- One draw loss is measured in both builds: the mesh-compute arena ran out 1, 5 and 4 times in the three sessions (*Corrected* 3 Dec: not "4-5 times a session"). Each time it dropped every later mesh draw of that submission for one frame.

Build 3 (fork). One picks-only CI run first, then one build. It keeps the official pack fitting and adds:
- a GPU clock floor that follows the frame on this host-DCVS kernel: menus go to the governor and gameplay keeps today's clocks (not PR #710's floor 0);
- a 32 MiB mesh arena whose size is shared by every slot after one overflow, capped at 64 MiB;
- PR #697 (graphics pipelines prewarmed first);
- a hand port of PR #662 (the NaN mist cloud at the Kokiri exit);
- upstream's RD_GW uniform read;
- occlusion flip counters every 5 s and an opt-in zero-hold;
- live panel readings, and battery and charging state in the log;
- four live A/B sliders;
- a CI fix so that new host tests must pass.

Phone A/B (user). Two short fixed-spot sessions: one where fences flash, one at a spot where the split matters (thin roots, canopy).

Build 4 (fork), decided by the A/B (*Corrected* 3 Dec: a later build; the build 4 made on 2 Dec is patch 0015, Automatic settings):
- Keep cave walls goes off by default only if a cheap cure keeps the roots and canopy intact with the split off.
- The cure that worked becomes the default: zero-hold, depth/stencil resend with PR #653, LRZ, or a closer split.
- NaN shaders found by a scan get fs_nan_zero rows.
- The test sliders are retired.

The phone side decides frame rate and heat more than any build:
- start cool, unplugged, with no case, and never back to back;
- finish F7's pipeline cache once and free memory;
- foliage 25 % in Kokiri, and a shorter draw distance with fog in the field and town;
- a clip-on cooler for long play.

Honest limit: a steady 30 fps minimum holds in menus at any temperature. It may also hold in interiors and light Kokiri views while the phone is cool (unmeasured). Sustained play settles at thermal status 2-3. There, dense village views need 45-63 million GPU cycles a frame against a 15-20 million budget. Expect about 15-22 fps in light views, 7-11 in dense views, and 3-7 whenever a session starts at status 4.

## Root causes

### Frame rate 'way lower and much less stable' on 775548bf (gameplay 3-7 fps; title and menus 30)

Heat that was there before the game started. The session began at thermal status 4 (critical), about 8 minutes after the previous one ended at status 3. For the whole run Samsung's thermal manager held the GPU at 160-222 MHz (13-18 % of its 1.2 GHz peak) and the CPU at 0.96-2.0 GHz.

Gameplay is GPU-bound: the replay waits 140-242 ms a frame for the GPU. GPU cycles per draw match fa69b84 (14-25k), so fps follows the clock.

What makes it 'less stable':
- every frame takes 140-640 ms;
- the game's own controller switched its present interval between 2 and 3 76 times (*Corrected* 3 Dec, chain D7.34 and D7.33: those are the game's requests, 38 of them for 3 vsyncs, and none changed the presentation. At the 30 cap every present kept 2 vsyncs: all 26 pace lines of log3 read 'interval 2 100 %', and no 'frame step: hold' line was logged. The frame step raises the hold to 3 vsyncs, 20 fps, only from a 60 cap);
- the cold F7 cache kept a prewarm thread busy on about one core (29 % of process CPU);
- memory pressure put 1.1-4.4 GB of the game in swap.

The bounded pipeline waits and patch 0003 are not implicated: no draw was skipped waiting.

*Confidence: high*

- log3 L123: 'throttle red: thermal status 4, headroom 1.16, CPU caps (MHz) 960/3532 1017/4473'.
- log3 pace L1131-L1590: GPU MHz 160/160 or 222/222, 0.5-6.8 fps, GPU busy p50 27.4 ms at L1131, then 118.6-346.3 ms (*Corrected* 3 Dec).
- log2 L212 (status 3) and pace L993-L1366: 443-607 MHz, 6.0-17.9 fps.
- First frame: log3 L390 11.73 s, against log1 L393 4.78 s and log2 L395 5.51 s.
- log3 L1229: vk-prewarm 51.98 of 178.09 s of process CPU.
- log3 from L369: 76 'the game sets present interval' lines.
- MemAvailable 909-1,537 MiB (log3 L1001, L1124, L1348); 1,130 and 4,421 MiB in swap (L1124, L1487).
- log3 L1413: 'draws skipped waiting 0'.

### Fences and wooden things in Kokiri Forest, and some other objects, flash

Not proven on this driver.

Leading candidate (inference): Qualcomm's driver counts 0 samples for visible objects late in long depth passes, thin ones first, and Ocarina culls them for frames. Keep cave walls (closing the depth pass at every 3rd report) is the workaround. It was validated only on driver 0x80320048 (V@0800.72). This phone runs 0x80320027 (V@0800.39), and the fences still flash with it on.

Not excluded:
- depth/stencil state dropped at pipeline binds or pass begins (PR #653's class);
- a stale low-resolution depth (LRZ);
- stale uniform words after the split's pass breaks (RD_GW's class);
- pool textures read as 0 after evictions.

Build 3's A/B separates these.

*Confidence: medium-low*

- Upstream dm/games/0400486024DEC000/README.md, cave geometry:
  - with the split off, the thin Kokiri roots and far fences were lost;
  - at every 4th report, canopy and cliff pieces were gone in 15 of 80 screenshots;
  - at every 3rd, 0 of 30 at two spots;
  - a standalone program counts correctly, so the cause is open.
- PR #629 was measured on 0x80320048.
- log3 L149-L153: driver 0x80320027, built 04/25/25.
- log3 L18: DM_VK_OQ_SPLIT_PASS=1.
- log3 L1423: 818.1 reports, 500.6 read 0. The zero share alone cannot separate false zeros from real occlusion.
- rendering.md 'Cached dynamic state dropped within a pass on older Qualcomm drivers'.
- vka_draw.c:917-922 and 241-260 (stale uniform words).

### Objects sometimes flash golden before returning to their correct colours

Inference with precedent; no screenshot. For one frame an object's lit colour draw is missing, or fails its EQUAL depth test, while its depth silhouette is in place. The full-screen sky colour (yellow-white in Kokiri) then shows through.

Measured candidate sources:
- In 775548bf the mesh-compute arena ran out 4 times (5 and 1 times in the fa69b84 sessions). Each time, every later mesh draw of that submission drew nothing for that frame. Which objects is not logged (*Corrected* 3 Dec: "houses, plants" was one possible look; they may be shadow-pass draws).
- In the fa69b84 sessions, which lacked the bounded waits, draws were skipped while their pipelines compiled (cold cache): log1 7,379; log2 a running total of 52 by frame 900 and 62 by frame 1200 (*Corrected* 3 Dec: not "52-62 per 300 frames"). There were 0 in 775548bf by frame 1800.

A glow on the ground at the Kokiri Forest exit would be the mist shader's NaN cloud (PR #662). Each flicker cause above can give the same look.

*Confidence: low*

- rendering.md 'Draws that later passes read were skipped while their pipelines were made': depth prepass, then EQUAL-tested lit draws over the sky.
- PR #661: white, yellow and blue sky shards.
- memu_common.glsl alloc() and place(): with no room, the total is 0 and nothing is drawn.
- log3 L1053, L1106, L1197, L1255: asks of 21.0, 22.5, 33.0 and 46.7 MiB.
- log2 L1139, L1292: 52 and 62 draws skipped waiting, running totals at frames 900 and 1200.
- log3 L1413: 0 skipped.
- PR #662 body.

### Objects rapidly pop in and out

The culling feedback. A samples-passed count of 0 makes the game cull the object when it reads that count about two frames later, and the next nonzero count brings it back.

With Keep cave walls on, the split counter runs across passes and frames. The reports at risk therefore change every frame, so a remaining loss shows as rapid on/off rather than a steady hole. The arena losses add whole-object drops.

At 3-7 fps each one-frame event stays on screen 140-360 ms instead of 33 ms.

This is not distance pop-in: no distance setting was active (Draw distance Auto, LOD 1.00, foliage unchanged).

*Confidence: medium*

- README cave geometry: 'All 13,775 uniquely matched guest reads ... agreed with the count published two frames earlier'.
- vka_exec.c:250-268 (static s_oq_since_split runs across passes) and 278-298.
- log3 L398 'draw distance 0'; L895-L896: shadow range 0, LOD 1.00; L60 '[adv] none'.
- log3 pace: 0.5-6.8 fps (*Corrected* 3 Dec: a scene load at 3.8-6.8, then the 3D scene at 2.8-4.6; the 0.5 window held a trip out of the app).

### The phone runs hot

Every session started hot (status 2, 3, then 4), and the sessions ran back to back. In gameplay the GPU runs at whatever cap is allowed (busy 85-100 %).

Heat that buys no frames:
- the KGSL clock floor holds the GPU at its cap in light frames: menus and loading spent about 25-38 s a session at 443-660 MHz with the GPU busy 7 % or less;
- the cold F7 cache kept a compile thread on about one core for minutes, and the prewarm never finished in any session;
- zram compression, with 1.1-4.4 GB of the game in swap.

Work that buys frames but costs heat: 48-78 ms a frame of replay and encoder CPU at capped clocks. Keep cave walls' extra passes are about 36-42 ms of that in dense frames.

The panel ran at about 120 Hz in most windows (0.1-0.3 W, estimated, not measured).

*Confidence: high for the thermal state, the floor and the compile load; medium for each source's share of the heat (the logs have no power counters)*

- log1 L215, log2 L212, log3 L123: thermal status 2, 3 and 4 at launch.
- log2 pace L521-L767: 607-660 MHz, GPU busy 0.1-2.2 ms, 'GPU clock floor KGSL 100 %'.
- log3 L146-L148 and L240: 'host DCVS: highest clock only', '100 % (highest)'.
- vka_dev.c:1347-1353 (kg_apply).
- log3 L1229, and 200 '(prewarm)' compile lines totalling 120.8 s.
- log2 L1168 and L1367: encoder 75.1-77.9 ms, of which passes 42.1-45.7 ms.
- log3 L1375 and L1478: about 120 Hz.

### A steady 30 fps minimum is not reached in gameplay

The hardware, at the current cost per frame.
- Dense Kokiri village frames need 45-63 million GPU cycles. At the 443-607 MHz this phone sustains in gameplay, 30 fps allows 15-20 million (22 at 660 MHz).
- Light views are held back by 55-68 ms of CPU recording a frame at the status-3 caps.
- The fan-cooled Odin 3 (same Adreno 830 at 1,050 MHz) runs the village and the field at 16-20 fps.
- Reviews put the Fold 7's sustained GPU at 45-64 % of peak.

*Confidence: high (measured); medium for the extrapolation to a cool phone*

- log2 L1167-L1366: busy × clock 48-63 Mcyc at 3,035-3,430 draws.
- log2 L1282 and L1332: recording 54.9 and 68.1 ms at 836 and 1,192 draws.
- log3 L1341-L1590.
- Upstream README n-table: village 17.8-20.0 fps, field 16.2-20.1 fps.
- Fold 7 stress stability: HotHardware 45.4 %, SlashGear 64.3 %.

## Feasibility

A steady 30 fps minimum is not reachable in sustained gameplay on this passively cooled Fold 7 in the Kokiri village, Hyrule Field or Castle Town. No combination of known levers changes that.

Measured:
- At thermal status 4 the GPU is held at 160-222 MHz and the 3D scene runs 2.8-4.6 fps after a scene load at 3.8-6.8 (log3; *Corrected* 3 Dec: not 0.5-6.8).
- At the sustained status 3, gameplay gets 443-607 MHz (660 only in the first menu windows) and the CPU 0.96-2.0 GHz.
- Dense village frames then cost 45-63 million GPU cycles, against the 15-20 million that 30 fps allows.
- Light views spend 55-68 ms a frame recording on the CPU.
- Even the fan-cooled Odin 3 runs the village and the field at 16-20 fps.

Reachable:
- 30 in menus, the title and loading at any temperature (measured).
- 30 in interiors and light Kokiri views only while the phone is cool. No log shows that, so it is an unmeasured upper bound.
- At status 2-3: about 15-22 fps in light Kokiri views and 7-11 in dense village views. Keep cave walls off (if build 4 allows it) and foliage at 25 % sit at the top of those ranges.
- Keeping sessions out of status 4 avoids the 3-7 fps collapse.

Build 3 itself changes frame rate little: it measures, and it fixes draw losses. The frame-rate levers are temperature, the content sliders, and build 4's Keep cave walls decision. Only active cooling raises the clock budget.

| Area | Expected fps | Conditions | Confidence |
|---|---|---|---|
| Title, menus, file select, loading | 30 (measured 27.7-30.2) | Any thermal status: at status 4 with the GPU at 160 MHz, GPU busy was 0.4-2.6 ms (log3 pace L484-L768). From build 3 the GPU runs on the governor here instead of at its cap. | high (measured) |
| Interiors (Link's house, shops) | Status 2-3: about 20-28 with dips. Cool: 30 possible (unmeasured upper bound). | No Fold 7 log covers an interior. Scaled from upstream's Link's house (17.6-22 ms of GPU at Performance, 50-52 fps in newer runs, Adreno 840) to 443-607 MHz. The CPU side there is not measured. | low (estimate) |
| Kokiri Forest paths, the forest exit, the Deku Tree | Status 2-3: about 15-22. Status 4: under 10. Cool: 30 possible for the first minutes (unmeasured upper bound). | The Odin 3 (fan, 1,050 MHz) needed 23.9-26.2 ms of GPU at every 3rd split. That is about 40-60 ms at 443-607 MHz. In light views at status 3 the replay's CPU alone was 37-41 ms a frame. The Deku Tree keeps Keep cave walls on. | low-medium (scaled from upstream measurements) |
| Kokiri village (the save area), light views (800-1,200 draws) | Status 3: 14.7-17.9 measured; about 17-22 if Keep cave walls goes off (estimate). Status 4: 5.7-6.8 measured. Cool: up to about 30 (unmeasured). | Recording took 55-68 ms a frame against 47-59 ms of GPU at 443 MHz (log2 L1238, L1282, L1332). Holding 30 needs near-full CPU clocks, which means a cool phone. | medium (status 3 measured; the rest estimated) |
| Kokiri village, dense views (2,400-3,430 draws) | Status 3: 7.4-8.6 measured; about 9-11 with Keep cave walls off and foliage at 25 % (estimate). Status 4: 2.8-4.6 measured. Cool: about 17-26 (unmeasured). Never 30. | GPU-bound at 45-63 Mcyc a frame (log2 L1167-L1366, log3 L1341-L1590). Even 1.1-1.2 GHz gives 38-57 ms. The Odin 3 with a fan ran 17.8-20.0 fps. | medium (measured parts high) |
| Hyrule Field | Status 2-3: about 8-14 at Auto; 10-17 with Draw distance 150, Fog at the cut Light and Keep cave walls off. Cool: about 15-25. | No Fold 7 field log. The Odin 3 (fan) ran 16.2 fps at every 3rd split and 20.1 with no split. Draw distance 150 gave +23 % fps on an Adreno 840. | low (estimate) |
| Castle Town market | Status 2-3: about 8-13; 11-16 at Draw distance 40-80. Cool: about 15-22. | No Fold 7 log. The Odin 3 ran 18.8 fps at every 4th split and about 22 with no split. Draw distance 50 cut GPU time from 33.4 to 24.7 ms on an Adreno 840. At 0.9-1.5 GB available, swap stalls and low-memory kills are a risk. | low (estimate) |
| Any 3D area at thermal status 4 | 3-7 (measured 2.8-6.8; *Corrected* 3 Dec: the 0.5 window held a trip out of the app) | The system caps the GPU at 160-222 MHz and no software lever raises that. Only starting cool and staying cool avoids it. | high (measured) |

## Implementation steps

### 1. CI: a host test that the picks or patches add must pass on F7 (workflow_change, stability)

File: /home/user/Compiler/.github/workflows/banana-native-f7.yml, job host-tests, step 'Run the tests', line 275.

Replace:
if [ "$f" = PASS ]; then v="ok"; elif [ "$b" != PASS ]; then v="fails on the base too ($b), not a pick's"; else v="BROKEN by the picks"; bad=1; fi

with:
if [ "$f" = PASS ]; then v="ok"
elif [ ! -f "base/dm/host/tests/$t.c" ]; then v="BROKEN: a test the picks or patches add fails on F7 ($f)"; bad=1
elif [ "$b" != PASS ]; then v="fails on the base too ($b), not a pick's"
else v="BROKEN by the picks"; bad=1; fi

The base worktree is ./base (line 261), so the path resolves from the step's working directory. The Python checks keep their logic: no Python test is added.

**Expected:** t_android_pworder has no source on the base, so it is FAIL-BUILD there. From now on it, and every later new test, must PASS on F7. Today a new test that fails is printed as 'fails on the base too', and the job still exits 0.

**Risk:** None at runtime. A flaky new test now fails the job, which is intended.

**Check on the phone:** Nothing to check on the phone.
- Run A's verdict.txt: 't_android_pworder: base FAIL-BUILD, F7 PASS: ok'.
- Build 3's verdict.txt: 't_android_spvpatch: base PASS, F7 PASS: ok'.

### 2. Run A: PR #697 picks without its Makefile hunk, patch 0004 for the test rule, and a picks-only export (upstream_change, stability)

(a) picks.tsv: add after the #661 line.
# PR #697 (merged 30 Nov 2026, cr1stian): prewarm makes graphics pipelines before compute, one known-long compute at a time (DM_VK_PREWARM_ORDER, DM_VK_PREWARM_HEAVY_LANES). Its dm/host/tests/Makefile hunk is left out; patch 0004 adds the rule.
2d8a13d3208a29d03b44a4e8553fb136b9406ccc<TAB>dm/gfx/vk_android/vka_pworder.h dm/gfx/vk_android/vka_pso.c dm/gfx/vk_android/vka_ctl.c dm/host/tests/t_android_pworder.c docs/env_switches.tsv docs/advanced_settings.tsv<TAB>refs/pull/697/head<TAB>docs/env_switches.tsv docs/advanced_settings.tsv
745b029c076b2a7f52da63fc10de923c1650e89f<TAB>dm/gfx/vk_android/vka_pso.c<TAB>refs/pull/697/head

(b) patches/0004-host-tests-t_android_pworder-rule.patch. Generate it against the current tree (review7/src): the picks never touch dm/host/tests/Makefile. It has three hunks, byte-identical to upstream android HEAD's:
- In the run recipe, after '<TAB>$(B)/t_android_pwlist' (Makefile:117), add '<TAB>$(B)/t_android_pworder'.
- On the 'run: $(B)/t_android_av ...' dependency line (Makefile:476), after ' $(B)/t_android_pwlist', add ' $(B)/t_android_pworder'.
- After the t_android_pwlist rule (Makefile:555-556), add:
  # Prewarm list ordering and heavy-compute lane scheduler (vka_pworder.h; vka_pso.c pw_start / pw_main)
  $(B)/t_android_pworder: t_android_pworder.c $(VKA)/vka_pworder.h $(VKA)/vka_pwlist.h $(VKA)/vka_gkey.h | $(B)
  <TAB>$(CLANG) -O1 -g -Wall -Werror -Wno-unused-function -fsanitize=address,undefined -I.. -o $@ t_android_pworder.c
The test includes only vka_pworder.h, which includes vka_pwlist.h (checked at ref 745b029c), so the listed dependencies are complete.

(c) pins.env:
- CHECK_SWITCHES += DM_VK_PREWARM_ORDER DM_VK_PREWARM_HEAVY_LANES. Both rows are already in docs/env_switches.tsv at 2d8a13d3, and pw_start reads both.
- HOST_TESTS += t_android_pworder.

(d) Push together with step 1. Gates:
- picks.log shows '== pick 2d8a13d3' and '== pick 745b029c' without '::error::', and '== patch 0003-...' applied by git am --3way. Its two hunks' context is unchanged in upstream HEAD's vka_pso.c, which contains #697.
- The switch check prints both new names.
- host-tests reports t_android_pworder ok.
- review-export updates refs/builds/banana-f7-review.

(e) Fallbacks:
- If a #697 pick does not apply, remove both lines, patch 0004 and the pins additions. Build 3 then goes ahead without #697, and #697 becomes a later hand port.
- If only 0003 fails, regenerate it on the Run A tree with the same two changes: the DM_VK_PSO_MEM_KEEP_MB reserve in gate_slots, and the DM_VK_PREWARM_MEM_MB default of 4096 in pw_main.

**Expected:** Measured upstream on an Odin 3 (Adreno 830, system driver, fresh cache), on top of the bounded waits we already have:
- worst frame after the scene opens: 11.2 → 4.6 s;
- pipelines made on the frame path: 157 → 59;
- frames of 1 s or more: 19.6 → 5.1 s;
- warm frames unchanged (40.7 against 40.3 ms).

Here it matters on first visits to new areas (Hyrule Field, Castle Town, Lon Lon Ranch): fewer draws waiting or skipped, and lower memory peaks from overlapping long compute compiles. Little changes in Kokiri once the cache is warm.

**Risk:** vka_pso.c is a 3-way merge across the v0.3.51 → v0.3.54 differences and can conflict; the build then stops at the pick (fallback above). DM_VK_PREWARM_ORDER=0 (restart) restores the old order. A failed queue allocation falls back to the list's order with a [RED] line.

**Check on the phone:** Run A's APK need not be installed. If it is:
- '[vk] prewarm: 3469 pipeline keys of earlier runs made ahead on 4 background threads (graphics first, 1 heavy compute lane; DM_VK_PREWARM=0 off, DM_VK_PREWARM_ORDER=0 off)';
- no '[RED] prewarm order' line;
- on a first visit to a new area, the pipelines summary's 'N on the frame path' is lower than log3's 32 per 1,800 frames.

### 3. Generate build 3's patches as one series on Run A's exported tree (workflow_change, several)

1. Fetch the export: git fetch origin refs/builds/banana-f7-review (GitHub is reachable from this container). Take review/src, run git init and commit it as the base. It holds v0.3.54, every pick including #697, and patches 0001-0004.
2. Make patches 0005-0013 (steps 4-12) one commit each, in that order, each on top of the one before.
3. docs/env_switches.tsv is checked as exactly the switches the code reads, sorted by name in Python order ('_' sorts after letters and digits), each with a class and a meaning.
   - Insert each new row by hand at its sorted place.
   - Never run dm/tools/env_switches.py's write mode on the export. The export lacks android/app/src/main/cpp, dm/tools and the vendored list, so it would drop rows.
4. docs/advanced_settings.tsv: after each edit, run the v0.3.54 copy of dm/tools/advanced_switches.py in write mode.
   - The copy is scratchpad/apkx-1796179378/tools/dm/tools/advanced_switches.py. Copy it to src/dm/tools/ and keep it out of the commits.
   - Write mode seeds a developer row for each new switch, sorts the table, and writes the canonical form that test_advanced_settings asserts.
   - Its --check needs wiki/Settings-Advanced.md, which the export lacks, so the real check is CI's.
5. Run git format-patch --start-number 5 -o /home/user/Compiler/banana/patches base..HEAD. Use author banana-f7, as in 0001-0003, and state the evidence in each message, as the existing patches do.
6. Apply the whole series with git am --3way onto a fresh copy of the export to check that it applies.

Every patch touches only exported paths: dm/gfx/vk_android, dm/host/tests, dm/games/game.py, dm/games/0400486024DEC000, android/app/src/main/java and docs.

**Expected:** Patches 0005-0013 apply in name order on the picked tree, with the tables in canonical form. This avoids the conflicts of patches written against the pre-#697 tree, which also edits both tables.

**Risk:** Process only. A missed sorted position or a missing table row fails test_env_switches or test_advanced_settings in CI, before any APK reaches the user.

**Check on the phone:** Nothing to check on the phone. In CI:
- picks.log shows '== patch 0005-...' to '== patch 0013-...' without '::error::';
- verdict.txt reads 'test_env_switches: base PASS, F7 PASS: ok' and 'test_advanced_settings: base PASS, F7 PASS: ok'.

### 4. Patch 0005: on a host-DCVS KGSL kernel the GPU clock floor follows the frame by default (instead of PR #710's floor 0) (code_default, heat)

File: dm/gfx/vk_android/vka_dev.c.

(a) Move g_kg_host's declaration above floor_auto, as upstream android HEAD has it: 'static int g_kg_host;   // KGSL host DCVS: only highest (1) or default governor (0)'. Line 1223 becomes 'static struct { int fd; unsigned id; } g_kg[KG_CTX]; static int g_kg_n;'.

(b) floor_auto (line 1168): take upstream's host-DCVS hunk (diff-ours-to-android.patch.gz, vka_dev.c @@ -1177,14 +1222,19 @@):
- 'int host_bin = !V.perf_hint && g_kg_host;'
- DM_VK_GPU_FLOOR_HI defaults to 'host_bin ? 1.0 : 2.0'.
- 'int step = host_bin ? top : 25;', used for both the raise and the drop.
- A drop taken back within 300 frames, not 60, starts the back-off.

(c) floor_mode (line 1387): replace with
static int floor_auto_def(void) { return !V.perf_hint && g_kg_n && g_kg_host && !VKA_ENV("DM_VK_ADPF_SPAN_ANY", 0) ? 1 : 0; }
static int floor_mode(void) { if (!V.perf_hint && !g_kg_n) return -1; int m = VKA_ENV("DM_VK_GPU_FLOOR_AUTO", -1); return m < 0 ? floor_auto_def() : m; }
Why this form:
- VKA_ENV caches its value per call site until a live change (vka.h:57-71, vka_ctl.c:50-60). So the default is computed at each call, as upstream's floor_def is, and Keep GPU clock up (DM_VK_ADPF_SPAN_ANY=1, live) brings back the fixed floor at once.
- floor_mode returns -1 until vka_kgsl_after has set g_kg_n and g_kg_host at device creation (vka_dev.c:288), so no early call sees an unknown kernel form.
- The default reads no driver ID, so test_auto_defaults needs no vka_auto.h rule, and patch 0001's rule count stays true.

(d) vka_kgsl_after's log text (line 1340): 'host DCVS: highest clock only' becomes 'host DCVS: highest clock only; the floor follows the frame (DM_VK_GPU_FLOOR_AUTO=1 by default, fixed with Keep GPU clock up)'.

(e) docs/env_switches.tsv:
- DM_VK_GPU_FLOOR_AUTO: '(Android, live; default 1 in Banana Native F7 where the floor is the KGSL constraint on a host-DCVS kernel and Keep GPU clock up is off, else 0 = the fixed floor) ... in steps of 25 % between 0 and DM_VK_GPU_FLOOR (one step, 0 or the highest, on a host-DCVS kernel)'.
- DM_VK_GPU_FLOOR_HI: 'default 1 on a host-DCVS kernel, 2 otherwise'.

Do not pick PR #710 (024b2509). Its floor_def makes an unset DM_VK_GPU_FLOOR 0 on this kernel, which also makes the auto floor's top 0.

**Expected:** Title, menus, file select, loading and cutscenes drop to the governor after about 60 light frames (one step on host DCVS; *Corrected* 3 Dec: after 30-60 light frames in the patch as built, by patch 0005's header; about 60 was this step's expectation). Their span p90 is 2.3-5.7 ms against the 33.3 ms period at the 30 cap (log2 pace L521-L767). Log2 held 607-660 MHz there with the GPU busy 0.1-2.7 ms. Logs 1-2 spent about 25-38 s a session like that.

A span p90 above 32.3 ms takes the highest clock at once, and the floor drops only below 28.3 ms. So gameplay (spans 80-640 ms) keeps today's clocks and fps.

The power saving on this phone is not measured. For scale, PR #548 measured 4.10 → 2.75 W when an auto floor went from 100 to 0 % in another game on an Odin 3. *Corrected 3 Dec 2026 (the verifiers' notes on this figure in `dossiers.json`; [report 12, evidence L2](../../../research/12-fold7-heat-fix/evidence/L2-the-runners-gpu-clock-floor.md), row L2-7; chain D18.23):* that is not the floor's saving alone. PR #548 measured it on an AYN Odin 3 [8E] in Donkey Kong Bananza at `DM_FPS_TARGET=60`, on battery, with a medium CPU underclock, `DM_VK_GPU_FLOOR_AUTO=1` and `DM_VK_ADPF_SPAN=100`, and the same before and after also moved the ADPF target from 8.3 to 16.7 ms, so the chain keeps the figure only as a [lead]. Nobody has measured what the floor by itself does to power or heat (row L2-7). Nothing changes at status 4, where the cap is already 160 MHz.

**Risk:** - Not measured on Qualcomm's driver with host DCVS.
- A scene whose span p90 sits between 28.3 and 32.3 ms can drop to the governor and come back. A drop taken back within 300 frames waits 300-4,800 frames before the next try.
- If a session stays at a lower GPU cap after a menu (the #472 pattern), turn on Game settings › Keep GPU clock up.
- Off switches: DM_VK_GPU_FLOOR_AUTO=0 (live), or Keep GPU clock up.
- No unit test covers vka_dev.c; CI only compiles it.

**Check on the phone:** - '[vk] GPU clock floor through KGSL: ... host DCVS: highest clock only; the floor follows the frame (DM_VK_GPU_FLOOR_AUTO=1 by default, fixed with Keep GPU clock up)'.
- Replay statistics: 'GPU clock floor (auto): frames at 0/25/50/75/100 %: x/0/0/0/y'.
- Menu pace lines: 'GPU clock floor KGSL 0 % (0)', with GPU MHz now below the cap.
- Gameplay pace lines: 'KGSL 100 % (0)'.
- In an interior at 30 fps on a cool phone: pace fps 29.5 or more, and '[nvn] on-screen up to frame N: ... dropped D' no higher than in a 2-minute run at the same spot with DM_VK_GPU_FLOOR_AUTO=0.

### 5. Patch 0006: the mesh-compute arena starts at 32 MiB, and one overflow sizes every slot (shared mark capped at 64 MiB) (fork_patch, flicker)

File: dm/gfx/vk_android/vka_memu.c, functions vka_memu_arena() (line 154) and vka_memu_stats() (line 203).

(a) Next to 'static arena g_ar[NARENA]; static int g_cur = -1;' add 'static uint32_t g_ar_hw, g_ar_ask; static uint64_t g_ar_over;'. In words: the size every arena is made at once a submission needed it; the largest ask since the last statistics line; and the submissions that ran out of room, counted at their arena's next use.

(b) Replace 'want = 4u << 20;   // (words: 16 MiB to start)' with:
- start = VKA_ENV("DM_VK_MESH_EMU_START_MB", 32) << 18, at least 1 MiB;
- share = VKA_ENV("DM_VK_MESH_EMU_SHARE_MB", 64) << 18, where 0 means off;
- want = start, raised to min(g_ar_hw, share) when share is on;
- then the existing clamps (maxStorageBufferRange, DM_VK_MESH_EMU_MB).

(c) At a reused slot (a->buf && a->cp): asked = a->cp[VKA_MEMU_CTL_ASKED]; g_ar_ask = max(g_ar_ask, asked); if asked > a->words, g_ar_over++.

(d) In the existing growth branch, after w is computed: if share && w > g_ar_hw, set g_ar_hw = min(w, share). Then arena_free(a) and want = max(want, w). Keep the branch's VLOG.

(e) A new branch before 'else if (a->buf) want = a->words;':
else if (a->buf && a->words < want) { VLOG (first 8 times) "mesh draws through compute: arena %d made %.1f MiB, the size a submission needed (DM_VK_MESH_EMU_SHARE_MB=%u at most)"; arena_free(a); }
The existing arena_make call then remakes the slot at want.

(f) vka_memu_stats appends ', arenas %.0f MiB in all, largest ask %.1f MiB, %llu submissions out of arena room (their later mesh draws not drawn)', then resets g_ar_ask and the overflow count for the next window.

(g) docs/env_switches.tsv, sorted after DM_VK_MESH_EMU_MB:
- DM_VK_MESH_EMU_SHARE_MB, class switch: '`=<MiB>` (Android, live at the next arena; Banana Native F7, default 64; `0` each arena grows only when it ran out itself, as upstream) once a submission needed more, every arena is made that large at its next use, up to this; one that runs out past it still grows on its own (vka_memu.c vka_memu_arena)'.
- DM_VK_MESH_EMU_START_MB, class switch: '`=<MiB>` (Android, live at the next arena; Banana Native F7, default 32; upstream 16) the size a mesh-draw arena is made at'.
- In DM_VK_MESH_EMU_MB's meaning, 'it starts at 16 MiB' becomes 'it starts at DM_VK_MESH_EMU_START_MB'.
advanced_switches.py seeds developer Graphics rows for both in docs/advanced_settings.tsv.

The defaults are plain, with no driver key: test_auto_defaults needs no rule, and patch 0001's 'n == 3' check stays true.

Upstream behaviour, for the A/B: DM_VK_MESH_EMU_START_MB=16 with DM_VK_MESH_EMU_SHARE_MB=0.

**Expected:** The mechanism (from the code): when a submission's arena runs out, alloc() finds no room and place() gives every later mesh record of that submission 0 indices, so its later mesh draws are not drawn that frame (memu_common.glsl:11-32; *Corrected* 3 Dec: which objects is not logged, "houses and plants" is one possible look). Today each of the 6 slots grows only after it ran out itself.

On the asks in the logs:
- log3 (21.0, 22.5, 33.0, 46.7 MiB): 4 such submissions → 1;
- log2 (21.0, 21.0, 22.5, 32.5, 33.9): 5 → 1;
- log1 (21.0): 1 → 0.

Memory:
- 6 × 32 = 192 MiB at the start, 96 MiB more than today;
- 6 × 64 = 384 MiB after the first ask above 32 MiB. Log3 ended at about 208 MiB, so up to 176 MiB more.
- In both gameplay logs that first big ask came within about a minute of play, so the extra 96 MiB at the start is short-lived.
- A Castle Town ask above 64 MiB (upstream saw up to 76.3 MiB a submission on Turnip) grows only that slot, as today.

Inference, not verified: these frames may account for some of the golden flashes and pops. No screenshot links them.

**Risk:** More device memory at 0.9-1.5 GB available. That lowers the image cache's limit (images + MemAvailable - 512 MiB) and can cause more evictions of images unused for 9-10 frames, which is a flicker candidate itself.

Decision rule: if the next log's '[vk] image cache limit' lines sit more than about 300 MiB below log3's at comparable points, or '[vk] image cache pruned: evicted ... unused for 9+ frames' lines become more frequent, then set DM_VK_MESH_EMU_SHARE_MB=0 and take PR #620 in build 4 (step 18), not larger arenas.

**Check on the phone:** - At most one 'mesh draws through compute: a submission asked for ... MiB of arena' line per Kokiri session (1, 5 and 4 in the logs of 1 Dec), followed by up to five 'arena N made 64.0 MiB ...' lines.
- In later windows the 300-frame 'mesh draws through compute: ...' line ends like ', arenas 384 MiB in all, largest ask 46.7 MiB, 0 submissions out of arena room'.
- Compare the image cache lines as the decision rule says.

### 6. Patch 0007: occlusion flip counters every 5 s, the split's pass count, result lag, an opt-in zero-hold (DM_VK_OQ_HOLD, off), and pool reads every 300 readbacks (fork_patch, flicker)

File: dm/gfx/vk_android/vka_exec.c. Everything below runs under g_oq_mu, where oq_done already holds it.

(a) After the statistics (line 210), add:
enum { OQH_N = 1 << 15 }; static struct { uint64_t addr; uint32_t zrun; } g_oqh[OQH_N];
This is one slot per report address, direct-mapped by (addr >> 4) & (OQH_N - 1); another address takes the slot. zrun is 0 when the last count was above 0, n after n zeros in a row since, and UINT32_MAX when the address was never counted above 0. Also add:
static uint64_t g_oqs_hit, g_oqs_lost, g_oqs_back, g_oqs_held, g_oqs_lag[4], g_oqs_done; static _Atomic uint64_t g_oqs_split;
Together they take 512 KiB of statics.

(b) oq_report (line 268):
- Post (pop){5, (uint32_t)g_oq_fresh, g_oq_lost, (uint32_t)vka_frame(), ad, g_oq_seg0, g_oq_head}, and add '(void)t;'. The type field now carries the recording frame: post_run hands kind 5 to oq_done, which never read it.
- Use 'if (split) { atomic_fetch_add_explicit(&g_oqs_split, 1, memory_order_relaxed); vka_rp_end(); }'.

(c) oq_done, kind 5, after g_oq_acc is final:
- lag = (uint32_t)vka_frame() - o->type, counted in g_oqs_lag[min(lag, 3)].
- At the address's slot: count a hit; count lost when the count is 0 and zrun is 0; count regained when the count is above 0 and 0 < zrun < UINT32_MAX. Then update zrun.
- out = g_oq_acc, except: when g_oq_acc is 0, o->mode is set (the count started at a reset, so it is one object's own) and 1 <= zrun <= VKA_ENV("DM_VK_OQ_HOLD", 0), set out = 1 and count it held.
- Write {out, ticks} instead of {g_oq_acc, ticks}. g_oq_acc keeps the true count.

(d) A line every 5 s from oq_done, using now_ns and frames from vka_frame():
'occlusion flips up to frame %llu (%.1f s): %.1f reports a frame, %.0f %% at an address seen before; %.1f lost and %.1f regained a frame (an address whose last count was above 0 reads 0, and the reverse); %.1f zeros written 1 a frame (DM_VK_OQ_HOLD=%d); %.1f passes closed by the split a frame; results landed 0/1/2/3+ frames after recording: %.0f/%.0f/%.0f/%.0f %%'
At 3-18 fps the 300-frame statistics line comes only every 17-100 s, too rarely for 45-60 s A/B arms.

(e) oq_stats (line 307) appends '; %.1f passes closed by the split, %.1f lost and %.1f regained, %.1f zeros written 1 a frame'.

(f) dm/gfx/vk_android/vka_tex.c:2552: 'g_pfb_logged + 1800' becomes 'g_pfb_logged + 300'. This is the 'texture pool reads' line, which carries 'evicted and read again'.

(g) docs/env_switches.tsv, sorted between DM_VK_OCCLUSION and DM_VK_OQ_SPLIT_EVERY: DM_VK_OQ_HOLD, class switch:
'`=<n>` (Android, live, Banana Native F7, default 0 = off) a counted samples-passed report that started at a reset and reads 0 writes 1 instead while its address has read 0 at most n times in a row since a count above 0: an isolated zero no longer culls the object; an address never counted above 0 is never held, and the true count goes on (vka_exec.c oq_done; the occlusion flips line counts them)'.
Add a developer row in docs/advanced_settings.tsv; step 11 turns it into a slider.

**Expected:** With the hold off, this is diagnostics only. Every 5 s the log says:
- how many reports flip between visible and 0 at a still camera. False zeros show as lost ≈ regained > 0 with no motion.
- whether results land 2 or more frames after recording at 3-7 fps (the game reads a count two frames later);
- the split's share of passes on this phone.
Every 300 readbacks it says whether pool textures were evicted and read again.

The opt-in hold writes 1 for an isolated zero, so the game does not cull the object two frames later. It cannot fix zeros that persist: the cave holes, or the run of reports reading 0 in 60-95 % of frames in one long pass with the split off.

Cost: one table probe per report on the completion thread (818-1,286 reports a frame) and 512 KiB.

**Risk:** Logging only while DM_VK_OQ_HOLD=0.

With the hold on:
- If Ocarina's report addresses do not stay with one object from frame to frame, really hidden objects are drawn longer. That costs GPU time only, since the depth test still hides them. The 'lost' figure then reads high at a still camera with no visible flashing.
- Light, fog and flare logic that reads a count sees 1 for up to n reports after it should read 0. Upstream's constant 1 made lights and fog flicker.

That is why the hold is off by default in build 3.

**Check on the phone:** - An 'occlusion flips up to frame N (5.0 s): ...' line every 5 s in gameplay.
- The 300-frame 'occlusion queries per frame (counted, precise): ...' line ends with the new fields.
- A 'texture pool reads: N readbacks ...' line about every 300 readbacks (log3 printed one).
- With the hold slider at 2: 'zeros written 1 a frame' above 0, and the 'replay up to frame' draws a frame up by less than 5 %.

### 7. Patch 0008: uniform words read as the GPU will see them (DM_VK_RD_GW, from upstream android HEAD) (fork_patch, flicker)

File: dm/gfx/vk_android/vka_draw.c:922.

Replace
static int rd_cb(void *ctx, uint64_t addr, void *out, size_t n) { (void)ctx; return cpu_read(addr, out, n); }
with upstream android HEAD's rd_cb (f885e9e7, from PR #772's series; diff-ours-to-android vka_draw.c @@ -919, marked 'PEANUTS begin(upstream-candidate)'), with its comment:
static int rd_cb(void *ctx, uint64_t addr, void *out, size_t n) { (void)ctx; if (n && VKA_ENV("DM_VK_RD_GW", 1) && vka_addr(addr, n, NULL, NULL, NULL) && vka_tex_gw_read(addr, n, out)) { if (UB.n) ub_apply(addr, out, n); return 1; } return cpu_read(addr, out, n); }

The helpers exist here with these signatures: vka_tex_gw_read (vka_tex.c:937, vka.h:641), vka_addr (vka_mem.c:805) and ub_apply (vka_draw.c:232).

docs/env_switches.tsv, sorted between DM_VK_RC_QUERY_MEM and DM_VK_RD_SPLIT: DM_VK_RD_GW, class switch: '`0` (Android, live, default 1) a uniform word read when a draw's bindings are resolved (a storage buffer's address or a texture handle) is read as the GPU will see it: guest RAM with the copies and inline updates recorded before it, then the open pass's deferred updates; 0: as the CPU sees it now'.

advanced_switches.py seeds a developer row.

**Expected:** Draws after a pass break resolve storage-buffer addresses and texture handles from the updated words, not stale ones. Keep cave walls adds 300-900 pass breaks a frame, with 57-80 inline uniform updates a frame (log3 L1419, log2 L1298).

Upstream fixed walls that were gone for a frame in Tears of the Kingdom with it. It is unmeasured on Ocarina: a correctness pick, not an fps change.

**Risk:** Low. Each word read scans the queued GPU writes under the texture lock, which adds replay-thread CPU (unmeasured). DM_VK_RD_GW=0 (live) restores the old read.

**Check on the phone:** - At the same spot and thermal status, the 'draw path per draw (us)' sets figure and the pace cost 'replay thread on a core' change by less than 1 ms.
- The A/B with DM_VK_RD_GW=0 is restart arm R2 (user action 9).

### 8. Patch 0009: hand port of PR #662 (the ground mist's NaN colour written as 0, profile key fs_nan_zero) (upstream_change, flicker)

Port open PR #662's commit 62b604981c6ea0485aaccae689c261bc6bf60302 (parent 9d7456b0, after the squash) by hand. A picks.tsv line would conflict: the PR appends its rewrite after vka_spv_quad_shuffle (#602), which our vka_spvpatch.c lacks, and the file is not a union table.

Read the PR's files through the Forgejo API, which this session reaches: https://git.eden-emu.dev/api/v1/repos/Wick3dPhant0m/BananaNative/raw/<path>?ref=62b604981c6ea0485aaccae689c261bc6bf60302 (.diff pages are blocked).

Copy only the PR's own lines:
- dm/gfx/vk_android/vka_spvpatch.c: append the vka_spv_fout_finite block at the end of the file: its comment, 'enum { OpIsNan = 156, OpIsInf = 157, OpLogicalOr = 166 };' and the function, 86 lines. Every other identifier it uses is already defined in our file (checked): vec_t, put_n, OpTypeBool, OpTypeVector, OpConstantNull, OpStore, OpFunctionCall, OpImageTexelPointer, OpCopyMemory, OpCopyMemorySized, OpPtrAccessChain, OpInBoundsPtrAccessChain, OpCopyObject, OpSelect, OpPhi, OpReturnValue, SCOutput, OpDecorate, DecLocation, OpTypeFloat, OpTypePointer, OpVariable, OpAccessChain, OpInBoundsAccessChain, OpFunction. It needs nothing from #590 or #602.
- vka_spvpatch.h: its 3-line declaration.
- vka_shader.c: the PR's fs_nan_zero_env / fs_nan_zero_key / fs_nan_zero block before lib_words (line 420). It reads DM_VK_FS_NAN_ZERO once and logs 'profile fs_nan_zero ...'. Then, as lib_words' first line after vka_shlib_spirv: 'if (w && e && e->stage == DMSH_VK_STAGE_FS && fs_nan_zero_key(e->key)) fs_nan_zero(e->key, &w, nb);'.
- dm/games/game.py: the fnz block after the subgroup_one_lane block (lines 405-408): one 16-hex key per fs_nan_zero row, at most 16. Then, after line 469, '#define DM_GAME_FS_NAN_ZERO {...}' and '#define DM_GAME_NFS_NAN_ZERO n'.
- dm/games/0400486024DEC000/game.tsv: the PR's comment lines and the rows 'fs_nan_zero<TAB>5ad65c0eefd09c7f' and 'fs_nan_zero<TAB>04574e4e5bcc2948'. Place them after the mesh_vegetation_cut rows (line 215), away from patch 0002's lines 107-111.
- dm/host/tests/t_android_spvpatch.c: the PR's 51 test lines. They use have_val, validate, count_op and val, which our file already has.
- The DM_VK_FS_NAN_ZERO row for docs/env_switches.tsv (sorted after DM_VK_FSR_SHARP) and a developer row in docs/advanced_settings.tsv, both from the PR.

Left out: dm/tools/docs_patches.py, both READMEs, docs/agents/symptoms.md, docs/reference/shaders.md, and the docs-only commit a6b6a11a.

fs_nan_zero is not a build, fps_decouple, nvn_* or shader_* row, and game.py is not a key input. check_pack_fit.py must say PASS.

**Expected:** Removes the saturated white cloud that flashes on and off over the ground at the Kokiri Forest exit. Measured upstream on an Odin 3 (Qualcomm 0x80320048) and on Turnip: 0.6-0.8 % of the picture saturated before, 0.0 % after.

It also brings F7 to the configuration in which PR #629 counted every 3rd split clean (#661 plus the mist fix). Two pipelines are rebuilt once.

Whether this cloud is among the reported golden flashes is unknown.

**Risk:** - The PR is open, and its final form may change (for example, a blend rule instead of keys).
- A hand port is a fork patch that must be maintained.
- A module that hands an output's pointer on is refused with a [RED] line and left unchanged.
- DM_VK_FS_NAN_ZERO=0 (restart) turns the rows off.

**Check on the phone:** - 'profile fs_nan_zero (2 shader keys): on (DM_VK_FS_NAN_ZERO=0: off)'.
- 'pixel shader 5ad65c0eefd09c7f: NaN / infinite colour outputs written as 0 at 16 stores (profile fs_nan_zero / DM_VK_FS_NAN_ZERO)'.
- No '[RED] pixel shader ... not written as 0' line.
- In CI: 't_android_spvpatch: base PASS, F7 PASS: ok', and pack-fit PASS.
- '[dm] build: ... shader chain c87c663335cf' is unchanged.
- At the forest exit, no white ground cloud flashes at any camera angle.

### 9. Patch 0010: live panel readings, and two panel A/B switches with defaults unchanged (fork_patch, heat)

(a) dm/gfx/vk_android/vka_present.c refresh_poll (line 814): 'if (g_refresh_n ? ++g_refresh_n % 30 : !g_fg_on || ++slow % 240) return;' becomes 'if (g_refresh_n ? ++g_refresh_n % 30 : ++slow % 240) return;'. Update its comment: after the first 300 presents the panel is read every 240 presents, with or without frame generation, because it changes on its own (LTPO, touch, the other screen).

(b) frame_rate (line 804): take the compatibility from VKA_ENV("DM_VK_FRAME_RATE_COMPAT", 0): 0 is FIXED_SOURCE, as now; 1 is ANATIVEWINDOW_FRAME_RATE_COMPATIBILITY_DEFAULT (Android's value for game content). The 'window frame rate %d fps' line names it, and also DM_VK_FRAME_RATE_TOUCH, which is read here only for the log: '; touch boost: Android's' or 'off (the launcher)'. The switch applies at the next window-rate change, so set it before the start.

(c) android/app/src/main/java/dev/nxnative/android/GameActivity.java, in start(), after the user's environment lines are collected (after the env-<id>.txt line): if Build.VERSION.SDK_INT >= 35 and the last DM_VK_FRAME_RATE_TOUCH line among them is 0, call getWindow().setFrameRateBoostOnTouchEnabled(false) and Native.note("[nxlaunch] touch frame-rate boost off (DM_VK_FRAME_RATE_TOUCH=0)"). compileSdk is 36. Unset or 1 keeps Android's touch boost, as now.

(d) docs/env_switches.tsv, sorted around DM_VK_FRAME_RATE_HOLD:
- DM_VK_FRAME_RATE_COMPAT, class switch: '`1` (Android, at the next window-rate change: set before the start; default 0 = FIXED_SOURCE) the window's frame rate is given as ANATIVEWINDOW_FRAME_RATE_COMPATIBILITY_DEFAULT (game content)'.
- DM_VK_FRAME_RATE_TOUCH, class switch: '`0` (Android 15+, restart; default 1 = Android's) the launcher turns the window's touch frame-rate boost off (Window.setFrameRateBoostOnTouchEnabled), so touches no longer raise the panel to its top rate; the host names it in the window frame rate line'.
Add developer rows.

env_switches.py scans dm/ but not the launcher's Java, so the host's read in (b) is what lists DM_VK_FRAME_RATE_TOUCH. Both switches are A/B only; the defaults do not change.

**Expected:** Diagnostic. The pace lines' 'panel ... Hz' value and the '[vk] display refresh' lines become current in gameplay. Today the reading freezes 300 presents after the last change, so logs 1-2 show a stale 120.04 Hz.

The two switches let one session test whether the panel follows the 30 fps request during touch play.

What a lower panel rate costs at these frame rates: a frame that misses its 33.3 ms slot waits for the next refresh. On average that is about half a refresh: about 4 ms at 120 Hz, 8 ms at 60 Hz and 17 ms at 30 Hz (at worst 8.3, 16.7 and 33.3 ms). Pacing at 3-18 fps gets coarser. The saving is about 0.1-0.3 W (estimated from Samsung's 2021 panel data, unmeasured on the Fold 7). That is why neither switch is a default.

**Risk:** - (a) One vkGetRefreshCycleDurationGOOGLE call every 240 presents. A real change restarts the present chain once, as already happens with frame generation.
- (b) and (c) act only when set.
- Samsung's own game policy may hold 120 Hz anyway.

**Check on the phone:** - '[vk] display refresh NN.NN Hz' lines appear during gameplay, and the pace lines' 'panel' values change with them.
- '[vk] window frame rate 30 fps (FIXED_SOURCE; touch boost: Android's)'.
- With the A/B lines set: '(DEFAULT; ...)' and '[nxlaunch] touch frame-rate boost off (DM_VK_FRAME_RATE_TOUCH=0)'.

### 10. Patch 0011: battery temperature and charging state in the overlay's throttle log line (fork_patch, heat)

File: android/app/src/main/java/dev/nxnative/android/Overlay.java.

(a) tick() (lines 209-212): read the battery before the throttle dot whenever the dot or the battery item is on. Move 'if (bat || dot) readBattery();' above 'if (dot) { readThermal(); level = level(); note(); }'. readBattery already limits itself to once every 2 s.

(b) note() (line 325):
- Also write a line when the battery temperature has moved 2 C or more, or the charging state has changed, since the last line. Keep the limit of at most one line every 10 s. Add the fields notedTemp and notedCharging.
- End the line with String.format(Locale.ROOT, "; battery %s, %d %%, %s", Float.isNaN(batTemp) ? "?" : String.format(Locale.ROOT, "%.0f C", batTemp), batLevel, charging ? "charging or plugged in" : "on battery").

Launcher only; no switch.

**Expected:** The next log says whether the phone was charging, how hot the battery was at launch and how fast it warmed. That is the open question behind log3 starting at status 4 eight minutes after log2 ended. Diagnostic only.

**Risk:** Negligible: one sticky-broadcast read every 2 s while the dot is shown, and one log line per 2 C step.

**Check on the phone:** - At launch: '[nxlaunch] [overlay] throttle red: thermal status 2, headroom 0.90, CPU caps (MHz) ...; battery 38 C, 81 %, on battery'.
- Then a new line at each 2 C step or plug change.

### 11. Patch 0012: four live A/B sliders in the in-game panel, and a 25 % foliage stop (doc_row, flicker)

File: docs/advanced_settings.tsv only. Columns: name, tier, area, label, try_if, type, choices, default, scope, warn, owner, profile_key, games, fixes, reason, live. All four rows are type choice, scope game, games 0400486024DEC000, live 'live'; their switches are already read live by the host.

1. DM_VK_OQ_SPLIT_EVERY: tier advanced, area Graphics, profile_key occlusion_split_every.
   - label: 'Cave walls split spacing'
   - try_if: 'fences, rocks or trees still blink with Keep cave walls on (a closer split keeps more of them)'
   - choices: 'Every report=1;Every 2nd=2;Every 3rd=3'
   - default: 'Every 3rd (the profile's)'
   - warn: 'Closer spacing costs frame rate: Odin 3, Hyrule Field 16.2 fps at every 3rd, 14.4 at every 2nd, 11.9 at every report'
2. DM_VK_DYN_FILTER: tier advanced, area Diagnostics.
   - label: 'Dynamic state resend (test)'
   - try_if: 'objects flash or show the sky for a frame on Qualcomm's driver (rules out lost dynamic state)'
   - choices: 'Each pass=2;Every draw=0'
   - default: 'Skip repeated state (1)'
   - warn: 'A test: Each pass and Every draw cost encoder time a frame; set back to Auto after the test'
3. DM_VK_LRZ_TOUCH: tier advanced, area Diagnostics.
   - label: 'Drop stale LRZ depth (test)'
   - try_if: 'objects show the sky's colour for a frame on an Adreno (rules out a stale low-resolution depth)'
   - choices: 'On=1'
   - default: 'Off (0)'
   - warn: 'A test: a texel read and write per depth pass; set back to Auto after the test'
4. DM_VK_OQ_HOLD: tier advanced, area Diagnostics.
   - label: 'Hold occlusion zeros (test)'
   - try_if: 'fences, rocks or trees blink out for a frame (an object counted visible stays drawn a few frames)'
   - choices: '1 report=1;2 reports=2;4 reports=4;6 reports=6'
   - default: 'Off (0)'
   - warn: 'A test: hidden objects are drawn a few frames longer (GPU time); lights and fog may react later; set back to Auto after the test'
5. DM_OOT_FOLIAGE_DISTANCE: append ';Lowest (25%)=25' to its choices. oot_foliage.c accepts 25-200.

Labels are 24-27 characters and try_if lines 93-97 characters, all ASCII, none starting with 'Try': within advanced_switches.py's rules (label at most 32, try_if at most 110, live only on friendly or advanced choice rows, warn only on friendly or advanced rows). Run its write mode afterwards.

There is deliberately no DM_VK_PUSH_AFTER_SET slider: a stored Off would silently undo #661's fix.

**Expected:** Every arm of the A/B (user action 9) becomes a slider move at a fixed camera, with no restart and no re-warm. Advanced-page changes otherwise apply only at the next start. Foliage at 25 % becomes one tap.

**Risk:** None to the game. The sliders store their value per game, so the protocol sets each back to Auto, and build 4 retires them (step 17). Running Every draw for long costs CPU.

**Check on the phone:** - In-game panel › Performance shows 'Cave walls split spacing', 'Dynamic state resend (test)', 'Drop stale LRZ depth (test)', 'Hold occlusion zeros (test)', and 'Lowest (25%)' under Foliage distance.
- Moving one logs '[vk] ctl: env DM_VK_OQ_HOLD=2 applied at frame N'.

### 12. Patch 0013 and fork files: state Keep cave walls' real cost and this phone's measured frame rates (doc_row, several)

(1) Patch 0013 edits dm/games/0400486024DEC000/game.tsv line 221, the option DM_VK_OQ_SPLIT_PASS. Its description 'Costs about 2 fps in the field and the village.' becomes 'Costs 2-4 fps in the field and the village on a fan-cooled Adreno 830, and up to 40 ms of CPU a frame on a hot phone.' It is an option row, which neither pack key reads.

(2) /home/user/Compiler/banana/README.md:
- In the #629 row, 'for about 1 ms of GPU time at the 30 cap' becomes: about 1 ms against every 4th report at low-report spots. Against no split it is 11-15 % fewer fps in the village and field on an Odin 3 (20.0 → 17.8 at every 4th, 20.1 → 16.2 at every 3rd), and about 36-42 ms of encoder CPU in dense frames on the Fold 7. (*Corrected* 3 Dec: measured, about 10 % at every 4th report (village 20.0 → 17.8, field 20.1 → 18.2); the field's 16.2 at every 3rd is from a separate warm sweep, so 20.1 → 16.2 is not a like-for-like pair, and the village was not measured at every 3rd: the checks of S5 and SL6 in `dossiers.json`.)
- The 'on by default' row adds: under test on this phone's older driver; build 4 decides.
- Install step 4, 'Leave it on.', becomes 'It is on by default and live (in-game panel, Performance section).' *Corrected 3 Dec 2026 (v0.3.54 `SidePanel.java` and `game.tsv` line 210; no F7 patch changes the panel): Keep cave walls is a live checkbox in the in-game panel's Performance section, above the test sliders; General holds the panel's own settings, cheats, shaders, Hide everything and Pause.*
- Add rows for build 3's changes.

(3) /home/user/Compiler/kit/manifests/oot-switch2.json:
- paths[0].settings_in_app[3]: drop 'Draw distance Medium'; no recommend row sets it.
- evidence[0].claim: mark 'Kokiri about 26-30 fps, indoors about 50' as Adreno 840 (upstream), and add the Fold 7's measured 6-18 fps at thermal status 3 and 3-7 at status 4 (b808f6f8, 6aaa2771).
- evidence[3].claim: replace 'about 1 ms' with the cost against no split.
- targets.grade: 'Fold 7: 30 in menus measured; gameplay 6-18 fps at thermal status 3, 3-7 at status 4 measured'.

Patch 0002's own comment is corrected in build 4 (step 14), whether the patch stays or goes.

**Expected:** No runtime change. The launcher and the docs stop promising what this phone cannot do.

**Risk:** None. Only an option description, docs and the manifest change; no key row changes.

**Check on the phone:** - In CI: check_pack_fit.py prints PASS.
- In the launcher: the Keep cave walls option shows the new cost text.

### 13. Build 3: pins.env, build order, off switches and gates (workflow_change, several)

pins.env:
- CHECK_SWITCHES=DM_VK_OQ_SPLIT_EVERY DM_VK_HOSTMEM_ARENA DM_VK_PUSH_AFTER_SET DM_VK_PSO_WAIT_MS DM_VK_PSO_WAIT_FRAME_MS DM_VK_PSO_MEM_KEEP_MB DM_VK_PREWARM_ORDER DM_VK_PREWARM_HEAVY_LANES DM_VK_MESH_EMU_START_MB DM_VK_MESH_EMU_SHARE_MB DM_VK_OQ_HOLD DM_VK_RD_GW DM_VK_FS_NAN_ZERO DM_VK_FRAME_RATE_COMPAT DM_VK_FRAME_RATE_TOUCH
- HOST_TESTS=t_android_auto t_android_hostmem t_android_memu t_android_psogate t_android_pworder t_android_spvpatch
- PY_TESTS unchanged; recommend.py still runs.

Build order (apply-picks.sh): the picks (#629 ×2, the four bounded-wait commits, #776, #661, #697 ×2), then patches 0001-0013 by name.

Off switch for each changed default, so a change in flicker or heat can be attributed:
- GPU floor: DM_VK_GPU_FLOOR_AUTO=0, or Keep GPU clock up.
- Arena: DM_VK_MESH_EMU_START_MB=16 with DM_VK_MESH_EMU_SHARE_MB=0.
- RD_GW: DM_VK_RD_GW=0.
- #697: DM_VK_PREWARM_ORDER=0.
- Mist: DM_VK_FS_NAN_ZERO=0.
- The hold and both panel switches are off by default.
- The refresh polling and the log lines are diagnostics.

Gates before the APK goes to the user:
- every pick and patch applies;
- the packer-stage refusal step passes;
- every CHECK_SWITCHES name is in libnxhost_0400486024DEC000.so;
- check_pack_fit.py prints PASS for 0400486024DEC000;
- apk-compare.txt lists only host, launcher and docs-asset entries, never assets/pack/tools.zip or the stage libraries;
- the host-tests verdict is ok for all six tests (with step 1's rule);
- the PY tests and recommend.py are ok.

**Expected:** One APK carries every fix and instrument the A/B needs. It still fits the pack the official app prepared, so there is no new Prepare.

**Risk:** A pick or patch that does not apply stops the build. Steps 2, 3 and 8 give the fallbacks.

**Check on the phone:** - '[dm] build: commit <new>, shader chain c87c663335cf, profile 0400486024DEC000': the same chain as 775548bf (log3 L44), so no new Prepare.
- No '[RED] ... not a switch of this build' line.
- The three '[auto]' lines as before: GS_FILL, HOSTMEM_ARENA, PUSH_AFTER_SET.
- '[nxlaunch] env DM_BUILD_COMMIT=<new>'.

### 14. Build 4: Keep cave walls off by default only if a cheap cure keeps a split-sensitive spot intact (recommend_row, fps)

Gate: user action 9 (the two A/B sessions).

Delete patches/0002-Ocarina-of-Time-profile-Keep-cave-walls-recommended-.patch only if all of these hold:
- At the split-sensitive spot S2 (the Kokiri forest-entrance roots or the canopy from the path), Keep cave walls off plus one cheap cure (hold, dynamic-state resend, or LRZ) left the roots and canopy intact in the recording.
- In that arm, for a resend or LRZ cure, 'lost ... a frame' in the flips lines was within 10 % of the walls-on arm; for the hold, 'zeros written 1' stayed under about 10 % of the zero reports, as in step 15 (a). *Corrected 5 Dec 2026 (audit of 3 Dec, 04):* 'lost' is counted on the true count before the hold acts, and once per run of zeros, so it cannot show the hold working or an object that stays gone: the recording decides.
- The same cure left the fences clean at S1.

The patch is the recommend row 'driver.id=8,driver.version>=0x80320000 option.DM_VK_OQ_SPLIT_PASS=on' and its 4 comment lines (game.tsv:107-111). With it gone, Keep cave walls is off by default as upstream, and still a live checkbox for caves, the Deku Tree and Death Mountain Trail. The user's own choice wins either way.

Otherwise keep 0002, and regenerate its comment with this phone's measured cost from the village arms (passes, encoder 'passes' ms, GPU busy × MHz with and without the split) instead of 'about 1 ms'.

Fence counts alone never delete it.

**Expected:** If deleted, in dense village and field frames:
- about 75-90 % fewer passes;
- about 36-42 ms less encoder CPU;
- an estimated 10-35 % less GPU work (the village arms measure it). On the Odin 3 that was +12-24 % fps.

Plausibly 9-11 fps instead of 7.4-8.6 in dense village views at status 3, and 17-22 instead of 14.7-17.9 in light views. These are estimates.

**Risk:** Scenery can blink again where the cure does not reach, for example zeros that persist such as cave holes; the user then ticks the box there. Two spots are a small sample.

**Check on the phone:** - The settings line reads 'Keep cave walls (Qualcomm) off (default)', with no 'env DM_VK_OQ_SPLIT_PASS=1' line.
- About 150-250 render passes a frame in the village in the 'replay up to frame' line.
- The flips line's 'passes closed by the split' reads 0.0.

### 15. Build 4: make the cure that an arm proved the default (code_default, flicker)

Gate: user action 9. Adopt only what an arm proved: a clean recording at a still camera, and, for a resend, LRZ or split arm, 'lost ... a frame' near 0 in the flips lines; a hold arm's log test is in (a) (*corrected 5 Dec 2026*: 'lost' is counted before the hold acts).

(a) Hold clean (A8 at S1, and B3 at S2 if walls go off), with 'zeros written 1' under about 10 % of the zero reports and draws a frame up by less than 5 %:
- In vka_exec.c oq_done, VKA_ENV("DM_VK_OQ_HOLD", 0) becomes VKA_ENV("DM_VK_OQ_HOLD", 2), and the env row's default text changes to match.
- A plain default, since the APK serves this phone; no vka_auto.h rule is needed.

(b) Dynamic-state resend clean (A5/A6, B4) and the hold not:
- picks.tsv: '16a21323410894936c28258f129631b8e658c273<TAB>dm/gfx/vk_android/vka_draw.c<TAB>refs/pull/653/head'. PR #653, merged 30 Nov, parent 1f5c4a60, adds dy_forget_ds() after the DY_SET macros and after the three graphics pipeline binds at our vka_draw.c:2699, 2713 and 2731, whose context matches upstream's.
- Then a fork patch, made on a new picks-only export (step 3's procedure):
  - 'static void dy_forget_ds(void);' next to 'void vka_dyn_invalidate(void);' (vka_draw.c:161);
  - vka_draw.c:722, 'R.on = 1; vka_n_rp++; if (g_dyn_filter == 2) vka_dyn_invalidate();', becomes '... if (g_dyn_filter == 2) vka_dyn_invalidate(); else if (V.driver_id == VK_DRIVER_ID_QUALCOMM_PROPRIETARY) dy_forget_ds();'. This is PR #772 commit 4dba2b85's line; nothing else of #772 is taken.
- The driver test sits in code, not in a VKA_ENV default, so no rule is needed.

(c) LRZ clean (A7, B5): vka_draw.c:678 VKA_ENV("DM_VK_LRZ_TOUCH", 0) becomes 1 (a plain default), and its env row changes to match.

(d) Only a closer split clean (A2 clean, A1 not): game.tsv line 135 'occlusion_split_every<TAB>3' becomes '<TAB>2', with the comment updated with the Fold 7 counts. It is not a key row. It costs about 11 % fps (Odin 3 field 16.2 → 14.4).

(e) A default that must differ by driver goes through a VKA_AUTO_ADD rule in vka_auto.h (with a new vka_auto_in field if it keys on the driver version), plus:
- a CHECK in dm/host/tests/t_android_auto.c: patch 0001's 'n == 3' for the empty Qualcomm profile becomes 'n == 4' with the new key;
- default text naming Qualcomm in its advanced_settings.tsv row (test_auto_defaults).

(f) Nothing clean, the occlusion-off restart arm R1 included: the fences are not occlusion zeros, and no default changes. Match the flash times against the arena, pool-read and pipeline lines, and A/B DM_VK_PUSH_AFTER_SET=0 and 1 at the Kokiri roots through Extra environment.

**Expected:** The flash's cause is fixed by default on this driver at the lowest cost. Costs by cure:
- hold: a few % more draws;
- resend: about 10-15 more state calls per bind (816-839 binds a frame) and per pass begin (333-522 a frame), roughly 1 ms of encoder time;
- LRZ: a texel copy per depth pass;
- every 2nd split: about 11 % fps.

**Risk:** Each branch rests on one or two spots, so choose only what the counts support. (a) is wrong if report addresses do not stay with one object: read the flips line's 'at an address seen before' share and the draws a frame first.

**Check on the phone:** - At the A/B spots with the new build: 'lost ... a frame' near 0, and no flashing in a 10-minute recording.
- Fps and GPU busy × MHz within ±3 % of the matching A/B arm.
- For (a), the flips line shows 'DM_VK_OQ_HOLD=2'.
- For (b), the pace cost line's 'dynamic state' calls rise from about 570 to several thousand a frame.

### 16. Build 4: fs_nan_zero rows for the NaN shaders the scan names (profile_row, flicker)

Gate: restart arm R3 (DM_VK_NANSCAN=1). For each pixel shader the scan names as writing NaN or infinite colour, other than 5ad65c0eefd09c7f and 04574e4e5bcc2948, add 'fs_nan_zero<TAB><key>' to dm/games/0400486024DEC000/game.tsv. At most 16 rows; this is not a key row, and it needs step 8's port.

**Expected:** Removes bright NaN blooms that the later passes spread, if the golden flashes are that kind. Two or so pipelines are rebuilt once.

**Risk:** Low. A key whose module hands an output pointer on is refused with a [RED] line and left unchanged.

**Check on the phone:** - At start, 'pixel shader <key>: NaN / infinite colour outputs written as 0 at N stores' for each new key.
- A NANSCAN rerun no longer names those shaders.

### 17. Build 4: retire the build-3 test sliders so a stored value is ignored (doc_row, stability)

In build 4, every build-3 test row that no default adopted (DM_VK_DYN_FILTER, DM_VK_LRZ_TOUCH, DM_VK_OQ_HOLD, DM_VK_OQ_SPLIT_EVERY) goes to tier internal:
- reason: 'build 3 A/B switch: Extra environment only';
- label, try_if, warn and live emptied.
AdvancedSettings.active() passes only editable rows, and internal rows are not shown, so a value the sliders stored is then ignored.

An adopted one becomes a plain advanced row with its new default text. Run advanced_switches.py's write mode.

**Expected:** No leftover A/B value, for example 'Dynamic state resend: Every draw', keeps costing CPU after the test. Extra environment lines still work for later tests.

**Risk:** None to the game. Testers lose the slider; Extra environment remains.

**Check on the phone:** The first build-4 log's '[adv]' lines name none of the four test switches.

### 18. Build 4, only if step 5's memory rule trips or overflows remain: PR #620 (arena per batch) (upstream_change, flicker)

Take it only if step 5's memory rule trips, or if 'submissions out of arena room' stays above 0 after the first minute of gameplay.

- Set DM_VK_MESH_EMU_SHARE_MB's default to 0.
- Take PR #620 (open, drew2388, head 33225fa4): commits 281aaf2a (parent ba6094da) and 33225fa4, from refs/pull/620/head, for vka_exec.c, vka_memu.c, vka_memu.h, vka_memu_abi.h, vka_memu_draw.inc and docs/env_switches.tsv, with docs/env_switches.tsv in the union column.
- The vka_memu* files are identical in v0.3.54, our tree and android HEAD (neither .stat file lists them). vka_exec.c may conflict (memu_walk reads vka_memu_batch_cap); if it does, hand-port those lines into a patch.
- DM_VK_MESH_EMU_RESET=0 (live) restores one arena per submission.
- Add DM_VK_MESH_EMU_RESET and DM_VK_MESH_EMU_BATCH to CHECK_SWITCHES, with their advanced rows.

**Expected:** The arena holds one batch (2.1-2.3 draws here) instead of a whole submission, so arenas stay small and overflow far less, with less memory than six 64 MiB slots. On an Odin 2 with Turnip, no batch went above 16 MiB in Castle Town, where submissions asked up to 76.3 MiB. Not zero, though: the PR's own Hyrule Field batches reached 64.5 MiB.

**Risk:** Open, mergeable:false, and run on Qualcomm (819.2) for only 12 minutes. Reusing the arena depends on the next batch's first full barrier ordering the earlier draws.

**Check on the phone:** - No line containing both 'of arena' and 'not drawn'.
- 'mesh draws through compute' counts similar to build 3's.
- '[vk] image cache limit' back near log3's levels.

### 19. Build 4, research, only if the occlusion-off arm alone removed the flashing: an opt-in 'fully visible' mode (DM_VK_OCCLUSION=2) (fork_patch, several)

File: vka_exec.c.
- oq_on reads 'int m = VKA_ENV("DM_VK_OCCLUSION", 1)'.
- m == 2 behaves like 0 (no queries, no splits), except that post_run's constant for SAMPLES_PASSED (vka_exec.c:390) is a large count, (uint64_t)1 << 24, instead of 1.
- It logs 'occlusion queries: off (DM_VK_OCCLUSION=2): every samples-passed report reads fully visible'.
- Update the DM_VK_OCCLUSION env row.

Opt-in only in build 4: the plain default stays 1. Before it can be a default it needs its own A/B of lights, lanterns, flares and fog. A default would be plain (no driver_id in the default expression); otherwise it needs a vka_auto.h rule, a t_android_auto CHECK and default text naming Qualcomm.

**Expected:** No occlusion queries (838-1,333 a frame) and no splits, so no false culls. But the game then draws what it really occludes (61 % of reports read 0 in log3), so GPU work can move either way. An Adreno 840 with the split off measured -6.9 ms of 42.7 with queries off.

Upstream saw lights and fog flicker with the constant 1. Whether a large count behaves differently is unknown: README L414 calls the constant 'a third state'.

**Risk:** Research grade, unmeasured anywhere. Lights, flares and fog that read the counts may show through walls or flicker, and dense views draw more.

**Check on the phone:** - 'occlusion queries: off (DM_VK_OCCLUSION=2): every samples-passed report reads fully visible'.
- The occlusion line reads '(not counted: ...)'.
- About 140-200 render passes a frame.
- Draws and GPU busy × MHz against the walls-on baseline.

### 20. Later, not in builds 3 or 4: an asynchronous final submit, only if light views stay recording-bound (fork_patch, fps)

Condition: after build 4's Keep cave walls decision, a status-2/3 log still shows an encoder drain of 10 ms or more in windows where replay recording exceeds GPU busy p50.

Change, in vka_exec.c sub_commit (lines 915-945):
- Stop waiting for the encoder at commit (vka_enc_stop).
- Hand vkEndCommandBuffer, the timestamp write and vka_submit_fence to the encoder ring as one call, as part_submit already does for chunk parts (lines 723-737, 824).
- Keep vka_up_flush first, on the replay thread, so queue order holds.
- At the next vka_rp_sub_begin, queue the new command buffer's reset and begin through the encoder, as vka_enc_switch does.
- Route the direct query-pool reset and write calls through the encoder as well.

Add a live switch DM_VK_ENC_ASYNC_COMMIT (1 the new path, 0 the old drain), with env and advanced rows.

**Expected:** Takes the encoder drain (11-16 ms a frame in light windows) off the replay thread's critical path. Estimated: log2's f1184 from 17.9 to about 21 fps, f1259 from 14.7 to about 18.5, up to the GPU limit. Nothing changes in GPU-bound windows. After the split is gone its value is unknown.

**Risk:** Medium-high complexity: ordering across uploads, gates, timeline signals, hang reports and every caller of vka_enc_sync (vka_tex.c:154, vka_draw.c:2199, chunk()). It cannot be tested here and needs a long phone run with the switch A/B.

**Check on the phone:** - At the same light spot, the pace cost 'commit X (encoder drain Y)' shows Y near 0, and 'replay recording' falls by the old drain.
- No '[RED]' fence or hang lines.

### 21. Later, optional: PR #777 (a suspended game is no longer the low-memory killer's first target) (upstream_change, stability)

picks.tsv: 'fd4029315734e582a24547e5e90ea031051ee653<TAB>android/app/src/main/java/dev/nxnative/android/GameKeepAlive.java android/app/src/main/java/dev/nxnative/android/GameActivity.java android/app/src/main/AndroidManifest.xml<TAB>refs/pull/777/head'.

Its parent is the post-squash 9d7456b0. If GameActivity.java or the manifest conflicts (likely after patch 0010), port it by hand: a specialUse foreground service in the :game process, started once the game runs and its screen is resumed, with its permission and property entries.

**Expected:** A backgrounded Ocarina ranks as perceptible: oom_score_adj 700 → 50 (200 with another app in front), measured on an Odin 3. Log1's kill came after the app went to the background during a 35.7 s frame. No change to fps or heat.

**Risk:** An open PR. It shows a notification while playing, Android 16's foreground-service rules are untested here, and it has no off switch.

**Check on the phone:** - After a minute in another app the game resumes in place, with no new launch header in its log.
- Optional: 'adb shell cat /proc/<game pid>/oom_score_adj' reads 50-200.

## User actions

1. Start every session cool, and keep the phone from heating.

Before launching:
- The phone is cool to the touch, off the charger, case off, and nothing else is running.
- Play only if the overlay's throttle dot is green or yellow. Red means thermal status 2 or worse, headroom 1.0 or more, or the main CPU cluster capped below 65 %. *Corrected 3 Dec 2026 ([report 12, 02](../../../research/12-fold7-heat-fix/02-start-cool-checklist.md), "The start check" and "Do not go by the dot"; chain D5.24, C5.7):* do not go by the dot. Samsung's 2.0 GHz CPU ceiling for this app is 57 % of the top clock, under the dot's red mark of 65 %, so the dot is expected to be red on this phone even when it is cool. Play only once the start check passes at the title screen: `thermal` 0, `headroom` 0.70 or less and a second `GPU MHz` number of 1200 on the five-second line, the battery at 35 °C or less and no CPU first number under 2.0 on the overlay (`f7 heat check` with a computer).
- If the dot is red, quit and let the phone cool for 20-30 minutes, screen off, on a hard surface. *Corrected 3 Dec 2026 (report 12, 02, "Why the start matters so much" and step 4; chain C5.10, O9.8):* if any reading of the start check fails, stop the game and let the phone cool with the game closed (screen off, unfolded, case off, unplugged) until the check passes. Use no fixed wait: the cool-down is measured in two runs only (the skin READY 3.0 minutes after run A, the battery's time constant about 13 minutes: chain D5.180; after run A2, open and bare, headroom 0.98 to 0.54 in 20 minutes: chain D5.256).

During play:
- Never play back to back.
- Play in a cool room out of the sun, holding the phone by its edges away from the camera bump.
- Don't charge while playing. If it must be plugged in, use a 25 W or stronger USB PD charger with PPS and at least 20 % battery, connect it before launching, and turn on Gaming Hub › More (⋮) › Game Booster › Pause USB PD charging when gaming. If Banana Native F7 is missing from Gaming Hub's games, add it there (the app declares itself a game).
- For more than about 5 minutes in the village, the field or Castle Town, use a clip-on (Peltier) cooler.

   *Why:* This is the largest lever for both frame rate and heat. At the same GPU work per draw:
- status 4 gave 160-222 MHz and 2.8-6.8 fps (log3; *Corrected* 3 Dec: not 0.5-6.8);
- status 3 gave 443-607 MHz and 6.0-17.9 fps (log2).

Log2 ended at status 3, and log3 started at status 4 only about 8 minutes later. No log has started below status 2, so how fast a cool phone heats up is unmeasured.

2. Free memory before each session:
- Restart the phone, open nothing else, and clear Recents.
- Optional: Settings › Device care › Memory › RAM Plus › Off, then restart. *Corrected 3 Dec 2026 ([report 12, 05](../../../research/12-fold7-heat-fix/05-samsung-settings.md), section 7; [its evidence W11-10](../../../research/12-fold7-heat-fix/evidence/W11-hidden-heat-sources-and-cooling-down.md); [report 11](../../../research/11-claude-fact-check-of-gemini-f7rk-unified.md), section 3, D28c; chain D10.55, C10.5):* leave RAM Plus at its default and record `/proc/swaps` (`adb shell cat /proc/swaps`) before the session. Off does not end compression: a Galaxy S25 Ultra kept a 3 GB zram floor with it off [8E], and Android's own guide says less swap brings its memory kills sooner [doc]. Compare default against off only once cool starts work, one change per run.
- Don't switch to other apps mid-session.

   *Why:* More free memory:
- keeps patch 0003's compile gate open: one compile under 4 GB available, one more for each 512 MB above;
- keeps the image cache's limit higher (log3 evicted images unused for only 9-10 frames at 0.9-1.5 GB available);
- puts less of the game in zram (1.1-4.4 GB in logs 2-3).

Log1 was killed after the game went to the background.

3. Finish F7's pipeline cache once, before playing.

(a) With a PC and adb, both apps force-stopped:
1. Compare the sizes of the official app's and F7's /sdcard/Android/data/<package>/files/temp/0400486024DEC000/vk_pipelines-fp0.bin. Go on only if the official one is larger (F7 read 66.5 MB in log3).
2. Back up F7's vk_pipelines-fp0.bin, .bin.lib, .bin.heavy and vk_pipelines-system.keys to /sdcard/Download/f7-cache-backup/.
3. adb shell cp the official app's vk_pipelines-fp0.bin, vk_pipelines-fp0.bin.lib (its stamp, which must travel with the cache) and vk_pipelines-fp0.bin.heavy into F7's folder. Keep F7's own .keys file.
4. Start F7. If its 'pipeline cache ... bytes read' line does not show the copied size, restore the backup.

(b) Either way, once:
1. Make sure the phone is cool, freshly restarted, with nothing else open.
2. For this run only, put DM_VK_PSO_MEM_KEEP_MB=0 in the game's Extra environment. It lets about 4 compiles run at the title screen's roughly 4.4 GB free instead of 1.
3. Start Ocarina in F7 and stay on the title screen without loading the save.
4. Wait for the line 'prewarm: N of 3469 pipeline keys in ... s ... made, ... already there', or a full minute with no new '(prewarm)' lines.
5. If the 'background pipeline compiles: ... MemAvailable' lines fall under about 1.5 GB, stop the run and redo it without the line.
6. Quit normally, delete the line, and let the phone cool before playing.

   *Why:* No session so far finished its prewarm. 200 compiles took 99-121 s of play, and vk-prewarm used 51.98 of 178.09 s of process CPU (log3 L1229). With a warm cache a key costs a few ms. This removes about one busy core early in each session, which means less heat, fewer hitches and fewer first-visit pop-ins.

4. Until build 3 is installed, on 775548bf: set Game settings › Advanced (Show developer options) › DM_VK_GPU_FLOOR_AUTO = 1, or add the Extra environment line DM_VK_GPU_FLOOR_AUTO=1. Leave Keep GPU clock up off. Remove the setting once build 3 is in, where it is the default.

   *Why:* Today the KGSL floor holds the GPU at its cap even in menus (607-660 MHz at 0.1-2.7 ms of GPU work in log2). AUTO=1 lets menus and loading fall to the governor after a few seconds of light frames, while gameplay frames keep the highest clock.

5. Set the content sliders per area (in-game panel › Performance; live, and kept for the next start).

Kokiri Forest:
- Foliage distance 25 %: today with the Extra environment line DM_OOT_FOLIAGE_DISTANCE=25; from build 3 the 'Lowest (25%)' stop, then delete the line.

Hyrule Field:
- Draw distance Medium (150), or Short (80) if it is still slow;
- Fog at the cut Light;
- Shadow range Short (100). Long and Medium do nothing in this game version, whose last shadow split is 160.

Castle Town:
- Draw distance Short (80) or Very short (40), with Fog Light.

Set Draw distance and Shadow range back to Auto in Kokiri and indoors.

   *Why:* Measured upstream:
- foliage 25 %: -13 % GPU in Kokiri (Odin 3, 9 of 9 pairs);
- Draw distance 150 in the field: draws 2,600 → 1,445, +23 % fps (Adreno 840);
- Draw distance 50 in Castle Town: GPU 33.4 → 24.7 ms.

The costs are visible pop-in nearer to Link and haze at the cut. These raise fps first, and lower heat only once frames fit under the 30 cap.

6. Keep cave walls (in-game panel, Performance section, live), until build 4 decides its default: *Corrected 3 Dec 2026 (v0.3.54 `SidePanel.java` and `game.tsv` line 210; no F7 patch changes the panel): Keep cave walls is a live checkbox in the in-game panel's Performance section, above the test sliders; General holds the panel's own settings, cheats, shaders, Hide everything and Pause.*
- Keep it on everywhere if blinking scenery bothers you more than frame rate.
- If frame rate matters more in the village, the field or Castle Town, turn it off there, knowing rocks, walls and fences may blink more.
- Always on in the Deku Tree, caves and Death Mountain Trail.

   *Why:* In dense frames on this phone it makes about 75-90 % of the passes and 36-42 ms of encoder CPU a frame. Off, the occlusion drop-outs come back (the user already saw rocks flash on v0.3.54). Whether it protects the fences on this driver is what the A/B measures.

7. Treat the panel rate as an A/B, not a blanket setting:
1. For one session, set Settings › Display › Motion smoothness › Standard (60 Hz), or Game Booster's Gaming motion smoothness 60 Hz.
2. Keep it only if play feels no choppier.
3. Keep brightness low, with Extra brightness off.

From build 3, the pace lines' 'panel ... Hz' values show the panel's real rate.

   *Why:* It saves about 0.1-0.3 W (estimated, unmeasured on the Fold 7). But at 3-18 fps a frame that misses its slot waits for the next refresh: up to 16.7 ms at 60 Hz against 8.3 ms at 120 Hz. Pacing gets coarser.

8. Install build 3 (sign it as before). In the first log, check:
- '[dm] build: commit <new>, shader chain c87c663335cf' (no new Prepare);
- '... the floor follows the frame (DM_VK_GPU_FLOOR_AUTO=1 by default ...)';
- 'prewarm: ... (graphics first, 1 heavy compute lane ...)';
- 'profile fs_nan_zero (2 shader keys): on';
- 'occlusion flips up to frame' lines every 5 s;
- '[vk] display refresh' lines in gameplay;
- a battery field on the overlay's throttle line;
- no '[RED] ... not a switch of this build'.
Remove the DM_VK_GPU_FLOOR_AUTO and DM_OOT_FOLIAGE_DISTANCE lines from Extra environment.

   *Why:* Confirms that every build-3 change is active and that the official pack still fits, before the A/B depends on them.

9. Run two fixed-spot A/B sessions on build 3.

Setup:
- Start each one cool (action 1), with a warm cache, after a fresh restart, with the overlay on.
- Turn on the screen recorder (Quick panel › Screen recorder, no sound).
- Stand still with the camera fixed and no input during an arm. Hold each arm 45-60 s (the flips line prints every 5 s).
- Compare frame cost only between arms next to each other in time, as GPU busy p50 × GPU MHz from the pace lines.
- Sliders are in the in-game panel › Performance; Keep cave walls is there too, as a checkbox above them. *Corrected 3 Dec 2026 (v0.3.54 `SidePanel.java` and `game.tsv` line 210; no F7 patch changes the panel): Keep cave walls is a live checkbox in the in-game panel's Performance section, above the test sliders; General holds the panel's own settings, cheats, shaders, Hide everything and Pause.*

Session 1, spot S1 (where fences or wooden objects flash):
- A1: baseline (all Auto, Keep cave walls on).
- A2: Cave walls split spacing › Every 2nd.
- A3: Every report.
- A4: Keep cave walls off. Then walls on and spacing Auto again.
- A5: Dynamic state resend › Each pass.
- A6: Every draw.
- A7: Drop stale LRZ depth › On.
- A8: Hold occlusion zeros › 2 reports.
- A9: baseline again, 30 s.

Restart arms, through Extra environment (remove each line afterwards):
- R1: DM_VK_OCCLUSION=0 (every report reads 1: no culling, queries or splits), 60 s at S1. Also watch the lanterns, lights and fog.
- R2: the build-3 fixes off: DM_VK_RD_GW=0, DM_VK_MESH_EMU_START_MB=16, DM_VK_MESH_EMU_SHARE_MB=0 and DM_VK_FS_NAN_ZERO=0, 60 s at S1.
- R3, only if golden flashes were seen: DM_VK_NANSCAN=1, with DM_VK_NANSCAN_FROM set to a frame number from a gameplay pace line of an earlier run. Run 2 minutes where they appear; it is slow and not for play.

Session 2 (another start, cool again), at a split-sensitive spot S2: the thin roots at the Kokiri Forest entrance or the canopy seen from the path (the Deku Tree B1 wall if reached):
- B1: walls on.
- B2: walls off.
- B3: walls off + Hold 2 reports (4 if A8 was not clean).
- B4: walls off + Dynamic state resend, at the value that helped in A5/A6.
- B5: walls off + Drop stale LRZ depth › On.
- Then walls on and sliders Auto again.
- Cost: in a dense village view, Keep cave walls on 30 s, off 30 s, on 30 s.

For each arm, note the frames in the recording where a fence, wood, house or plant is missing, flashing or golden. For golden flashes keep a screenshot and the time.

Afterwards:
- Set every slider back to Auto.
- Check that the next start's '[adv]' line names none of DM_VK_OQ_SPLIT_EVERY, DM_VK_DYN_FILTER, DM_VK_LRZ_TOUCH or DM_VK_OQ_HOLD.
- Share both logs (game page ⋯ › Share log) and the recordings.

Stop at a red overlay dot. *Corrected 3 Dec 2026 ([report 12, 02](../../../research/12-fold7-heat-fix/02-start-cool-checklist.md), "Do not go by the dot" and "During a session"; chain D5.24, L5.20, C5.7):* do not go by the dot. Samsung's 2.0 GHz CPU ceiling for this app is 57 % of the top clock, under the dot's red mark of 65 %, so the dot is expected to be red on this phone even when it is cool: the pair read 1,996 / 1,958 MHz at thermal status 0 on 2 Dec [F7]. Start only once the start check passes (`f7 heat check` with a computer). During the session, pause or stop when the five-second line shows `thermal` 2 or more or a second `GPU MHz` number below 1200, or when the overlay's first CPU number falls below 2.0. *Corrected 5 Dec 2026 (run E of 4 Dec; staged GRD5, GRL3):* neither cap is a fixed ceiling, and a GPU cap below 1200 is no sign of heat by itself: in Link's house from 03:15 to 03:24, at thermal status 0 (headroom 0.76–0.79), the GPU cap sat at 832–967 MHz while the game ran a median 29.5 fps against its 30 cap, and on the porch the CPU pair rose to the top, 3,532 / 4,473, at status 0–2. Pause on `thermal` 2 or more, or a CPU number below 2.0 (so far only at status 2 or 3).

   *Why:* Every published fix and split cadence was measured on driver 0x80320048. These sessions rank the flicker causes on this phone's 0x80320027, measure the split's real cost here, and decide every build-4 default (steps 14-19). The second spot keeps Keep cave walls from being dropped on fence counts alone.

10. Install build 4 when it is ready. Before the first start, set any test slider still shown back to Auto. Check that the log shows the adopted default (for example the flips line's 'DM_VK_OQ_HOLD=2', or 'Keep cave walls (Qualcomm) off (default)') and that no test switch is in the '[adv]' lines.

   *Why:* The test sliders store their values per game, and a leftover value would keep its cost. Build 4 also retires them (step 17).

11. For long play in the village, Hyrule Field or Castle Town, use an active clip-on cooler, and accept that without one the phone settles at thermal status 2-3 within minutes.

   *Why:* Only active cooling raises the clock budget. Upstream's phone reached status 3 within 5 minutes even from 40 °C. The Fold 7 sustains 45-64 % of its peak GPU score in stress loops.

## Not doing

- **PR #710 as merged (024b2509, floor_def)**: On this host-DCVS kernel it makes an unset DM_VK_GPU_FLOOR 0, which also sets the auto floor's top to 0. Borderline-30 scenes would then run on the governor alone. That is the state in which DKB stuck at 20 fps on the system driver (frame-rate.md), and Ocarina's own controller toggled its interval 76 times in log3. *Corrected 3 Dec 2026 (chain D7.33, D7.34; [FPS 05](../../../research/fps/05-frame-pacing-frame-generation-upscaling.md), "Added 3 Dec 2026 (chain link 7)"):* the 76 toggles are no sign of that state. They were the game's own requests (38 of them for 3 vsyncs), and at the 30 cap every present kept 2 vsyncs: all 26 pace lines of log3 read `interval 2 100 %`, and no `frame step: hold` line was logged [F7]. The frame step reaches 3 vsyncs (20 fps) only from a 60 cap; at a 30 cap a late frame waits for the next refresh instead. Step 4 keeps #710's menu savings and holds the highest clock in frames near the period.
- **Keep cave walls off by default now, before the A/B**: It brings back the rock, wall and root drop-outs already seen on v0.3.54. Upstream measured the Death Mountain Trail arch missing in 476 of 540 frames without the split. That the fences still flash with it on does not show the split protects nothing. Build 4 decides it at a split-sensitive spot.
- **Raising occlusion_split_every to 4-8**: At every 4th report, objects were lost (a stump in 11 of 48 screenshots, canopy pieces in 15 of 80), and the at-risk reports read 0 in 18-43 % of frames at n=4-8. That trades known pop-outs for little.
- **DM_VK_OCCLUSION=0 as a default**: Upstream: the geometry stays, but lights and fog flicker. It is only restart arm R1. A 'fully visible' variant stays research (step 19).
- **A live slider for DM_VK_PUSH_AFTER_SET**: A stored Off would silently undo PR #661's fix of the Kokiri root shards. The user did not report shards. If ever needed, an Extra environment line does it for one run.
- **Holding the prewarm while hot, or the boot hold (#576/#575)**: Holding moves compiles to the frame path or the async threads, which means more skipped draws and pop-in. Ocarina's 3,469 keys would exceed the boot hold's 300 s limit. A one-time warm cache (user action 3) removes the same compile heat.
- **A 20 fps cap, or a thermal 20-fps step**: At status 3 every gameplay window was already below 20 fps (6.0-17.9), so a cap would lock nothing. *Corrected 3 Dec 2026 (chain D5.4, D5.27; [report 12, 01](../../../research/12-fold7-heat-fix/01-log-analysis.md), section 8; the 08:05 record in [the Ocarina manifest](../../../kit/manifests/oot-switch2.json), `results`):* that holds for log2 (23:20), which stayed under 20 fps at status 3. The official app's 08:05 session of 1 Dec ran a median 20.7 fps in its last 80 s at status 3 [F7], so there a 20 fps step would have had a little to hold. Build 4 later took an opt-in 20 fps hold: patch 0015, Settings › Display › Automatic settings, off by default. Defining dm_thermal_now() on Android would also trigger the iOS cap at state 2.
- **Thermal-adaptive draw distance**: No adaptive benefit is shown on this phone, and a cut that changes mid-play adds the pop-in the user complains about.
- **Classic render passes (DM_VK_CLASSIC_RP=1)**: Every graphics pipeline (about 1,800 a run) would be remade against VkRenderPasses, one compile at a time under 4 GB free: a second cold warm-up, with log1's memory-kill risk. GPU time was unchanged on an Adreno 840. Revisit only as a CPU A/B after build 4.
- **PR #523 (mesh look-ahead across render conditions)**: About 1-2 ms at throttled clocks (Odin 3: -0.7 ms), mergeable:false against our vka_exec.c, and a wrong condition evaluation would skip or draw model draws and clears: a flicker risk for little gain.
- **PR #620 now**: An open, manual port with reuse-ordering risk. Step 5 removes most overflow frames first. #620 is the build-4 fallback (step 18).
- **PR #700's texture-cache give-back switches as defaults**: They are off upstream and were measured on Turnip on a 12 GB Odin 2 in two runs. An evicted GPU-written image comes back empty when used again, a one-frame glitch. With IMG_GPU_AVAIL_MB=1536 at 0.9-1.5 GB available, eviction would run through most of play.
- **PRs #601, #603, #604, #590, #612/#642, #754 and #703**: - #601: our logs bound its gain to 12-18 pass ends a frame.
- #603: rebased after the hand-over, and it gains little while the GPU is capped.
- #604: latency only, Turnip-measured.
- #590: nothing shows Ocarina writes FragDepth.
- #612/#642: no host hold sticks here, and it is a large hle_nvn.c port.
- #754: rebuilds every pipeline.
- #703: stacked on the FSR4-NPU PR.
- **Incremental descriptor pushes (DM_VK_PUSH_DELTA, #772's default) and the rest of #772**: This driver already needs #661's push workaround, and partial pushes risk wrong textures. The saving is unmeasured (pushes cost 4.6-7.6 ms of encoder time a frame, and a partial push still makes the call). Only RD_GW (step 7) and, conditionally, the rp_begin line (step 15) are taken.
- **An asynchronous final submit, or a second encoder thread, in builds 3 or 4**: Complex ordering work that cannot be tested here. Its value after the Keep cave walls decision is unknown, and a second busy core adds heat. It is step 20, gated on a later log.
- **Anything that changes the pack**: Hard constraint: the official app's pack must keep fitting. That rules out #762's build row, #657's patches.py, translator and chain PRs (#648, #765, #726, #733, #722, #608), rewriter PRs (#616, #611, #694, #756, #586), any nvn_* or shader_* row, the shader tables and the packer stage. check_pack_fit.py enforces it.
- **Resolution, upscaler or vegetation changes**: Performance, SGSR1 and Full vegetation off are already the fastest measured choices. GPU time barely follows scene size (Max performance 37.2 against Performance 39.0 ms), and a lower scene resolution would make thin fences shimmer more.
- **DM_VK_ENC_SPIN=0, DM_VK_EVENT_WAIT=0, DM_VK_PCACHE_SAVE_S/DM_MEM_RSSLOG tweaks, instanced draws, larger DM_VK_CHUNK, DM_VK_ADPF=0**: Unmeasured or small:
- spinning off can slow the hand-off in recording-bound light views;
- event waits off bring back ordering bugs;
- the save and RSS tweaks are 1-3 % of a core and fade with a warm cache;
- instanced runs end at every one of about 1,300 reports a frame;
- larger chunks mostly move End work to the commit.
- **Touch boost off or DEFAULT frame-rate compatibility as defaults**: At 3-18 fps a lower panel rate makes late frames wait longer for a refresh (about 17 ms on average at 30 Hz against 4 ms at 120 Hz), for an estimated 0.1-0.3 W. Both stay opt-in A/B switches (step 9).
- **Turnip as the daily driver**: About 20 % slower than the system driver in Kokiri on an Odin 3, and it would start with a cold cache. Use it as a control run only if the A/B leaves the cause open.
- **Speedhack (skip_layers 47eb514f6d5e9faf) as a default or an A/B arm**: Its GPU cost on Qualcomm's driver is unmeasured, it was judged by eye at only two spots, and it is not a flicker fix.

## Open questions

- What makes the fences and wood flash on driver 0x80320027? Candidates: occlusion false zeros, dropped dynamic state, stale LRZ, stale uniform words after pass breaks, or pool textures read as 0. Build 3's A/B ranks them.
- What does a golden flash look like? A flat sky-coloured silhouette points to a missing colour pass (arena, pipeline skip, state). An object that is drawn but lit wrong points to pool textures or NaN. One screenshot or recording timestamp decides; today it is inferred only.
- Do Ocarina's samples-passed report addresses stay with one object from frame to frame? This decides whether the zero-hold is cheap and safe. The flips line at a still camera answers it.
- Do texture pool reads work on this driver at all? Log3 printed one pool-read line in the whole run: 1 readback, 0 IDs (L965).
- Are Kokiri's fences mesh-drawn, so that arena overflows could drop them, or ordinary model draws?
- Does PR #697 apply on v0.3.54's vka_pso.c with a 3-way merge, and does patch 0003 still apply after it? Run A answers both.
- What does the occlusion split really cost on this phone (GPU busy × MHz, passes, encoder time) in the village? Session 2's on/off arms measure it.
- How high and how long does the GPU run from a cool start (status 0-1), with and without a clip-on cooler? No log started below status 2.
- Was the phone charging or heating between log2 and log3? Build 3's battery field answers it from the next sessions on.
- Does the official app's cache stamp load in F7, and what share of the 3,469 prewarm keys then hit?
- Does the panel stay at 30-60 Hz during touch play with DM_VK_FRAME_RATE_TOUCH=0 or DM_VK_FRAME_RATE_COMPAT=1, and is Pause USB PD charging offered on the SM-F966U1 with One UI 8?
- What is 'submission start: the rest' (11.7-14.7 ms a frame in heavy windows, about 1 ms per submission)? Command-buffer reset and begin, query reads, or descriptor-pool resets.

## Files

- `final.json`: the plan above
- `dossiers.json`: the specialists' findings and their verifications
- `plans.json`, `judgments.json`: the three candidate plans and their scores
- `patch-reviews.json`: build 3 patches' reviews and final reports
