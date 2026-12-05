# Grading key: Switch 2 recompiles and Banana Native (Ocarina of Time) (`switch`)

**For graders only.** An answerer must not read this file. The must-have points are the examiner's of 3 December 2026; where the grader found the examiner wrong or out of date, the note is in the section of the grader's notes and wins over the point it names; points that newer evidence overturned are marked in the last section, "Marked 5 December 2026", which wins too. Check every point again at its sources before you grade: newer evidence wins (CLAUDE.md).

Questions: [questions.md](../questions.md), section 10. What the examiner read: research/13-banana-native/README.md, research/objects/README.md, banana/README.md.

**Score on 3 December 2026:** 0 correct, 4 partly of 4.

## Q1 (mechanism)

The owner's three Banana Native F7 sessions of 1 December logged two kinds of lost draws on the Fold 7. The unproven fence flicker is a separate matter. Name both losses and explain each down to the driver and the code path, with the counts each log recorded. Then explain three things: why a lost draw in Kokiri Forest can look sky-coloured or 'gold' instead of simply missing, and how sure that link is; what the F7 builds changed for each loss, and at what cost; and which log readings would make you back out the arena change.

**Must have:**

1. Qualcomm 512.800.39 has no VK_EXT_mesh_shader (log L155–156) [F7]. So Banana Native draws task and mesh programs through compute (vka_memu, from Hokkaido, v0.3.12), into six per-submission arenas that start at 16 MiB and grow only after they themselves run out.
2. Arena loss: when a submission runs out, alloc() finds no room and place() gives 0 indices, so every later mesh draw of that submission draws nothing that frame. Logs 1–3 had 1, 5 and 4 such submissions, with asks of 21.0–46.7 MiB [F7]. Which objects were lost is not logged.
3. Pipeline-skip loss: without the bounded waits, a draw whose background pipeline is still compiling is skipped. log1 skipped 7,379; log2 had running totals of 52 by frame 900 and 62 by frame 1200; log3, with the waits, had 0 by frame 1800 [F7].
4. Sky or gold look: the game draws the sky, then a depth-only pass, then EQUAL-tested lit draws. A missing colour draw over an intact depth silhouette shows the yellow-white Kokiri sky, brightened by fog and bloom. This is a low-confidence inference: there is no screenshot, and the NaN cloud (#662) and the shards (#661) look similar.
5. F7 fixes. Against the skips: the bounded waits (200 ms a draw, 100 ms shared a frame; blended draws also wait at the 960×540 Performance scene), patch 0003 and PR #697. Against the arena: patch 0006 starts arenas at 32 MiB and shares sizes up to 64 MiB, so 1/5/4 overflows become 0/1/1, at 192 MiB at the start (+96 MiB) and up to 384 MiB.
6. Back-out rule: an image-cache limit more than about 300 MiB below log3's, more 'evicted ... unused for 9+ frames' lines, or arena overflows after the first minute mean DM_VK_MESH_EMU_SHARE_MB=0 and PR #620 (an arena per batch).

**Sources:**

- research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log, lines 155–156 (no mesh shaders), 1413 (0 draws skipped waiting) and 1425 (13,871 mesh draws in 6,143 batches)
- banana/research/2026-12-02-build3/README.md, Root causes: 'Objects sometimes flash golden before returning to their correct colours' and 'Objects rapidly pop in and out'
- banana/research/2026-12-02-build3/README.md, Implementation steps, 5 (patch 0006: mechanism, the asks per log, memory, risk, decision rule) and 18 (PR #620 fallback)
- banana/README.md, the per-change table (bounded pipeline waits, patch 0003, PR #697 and patch 0006 rows) and 'Your prepared game keeps working' (check_pack_fit.py)
- research/objects/README.md, the F7-build update table (200 ms waits cover targets up to 960×540; PR #620 not carried) and 'What the owner sees' (the two measured losses)
- research/objects/02-gold-flash.md, section 4.1 (sky, depth-only pass, exact-depth lit draws; why it could look gold; NX2navi)
- research/13-banana-native/01-identity-and-history.md, version history (v0.3.12 compute mesh fallback from Hokkaido); research/13-banana-native/README.md, key finding 4 (no CPU translation; mesh through compute)

**Graded 3 Dec:** partly; cause of the misses: chain lacks the line.

Missed:

- The sky/gold mechanism: the game draws the sky first, then a depth-only pass, then lit draws that must hit exactly that depth (EQUAL test). A missing colour draw over an intact depth silhouette therefore shows the yellow-white Kokiri sky, brightened by fog and bloom. The answer reached a similar depth-pass idea only by its own inference ('cleared sky colour'), with no EQUAL test and no Kokiri sky colour.
- The back-out rule's readings: '[vk] image cache limit' lines more than about 300 MiB below log3's at comparable points; more frequent '[vk] image cache pruned: evicted ... unused for 9+ frames' lines; or 'submissions out of arena room' above 0 after the first minute of play. Any of these means DM_VK_MESH_EMU_SHARE_MB=0 plus PR #620. The answer used the 'texture pool reads ... evicted and read again' line instead, gave no 300 MiB mark and no first-minute condition, and did not name SHARE_MB=0 as the back-out.
- Minor: the fallback's origin (vka_memu, ported from Hokkaido in v0.3.12), and that an upstream arena slot grows only after that slot has itself run out.

The grader's fix went to links 6, 18 (folded in on 3 Dec; each link's check note lists it).

## Q2 (cross-discipline)

In the 1 December F7 logs, the Fold 7's GPU sat at the system's clock cap (443–660 MHz) through the title, menus and loading, while it was busy at most 2.7 ms a frame. Explain why, following the path from Banana Native's GPU clock floor through Qualcomm's driver to Samsung's KGSL kernel. Then answer five more points: - why v0.3.51's 'floor and power hint follow the frame cap' saved nothing on this phone; - why the F7 build did not take upstream's PR #710, even though it turns the floor off; - what patch 0005 does instead, and how its thresholds relate to Ocarina's 60/30/20 frame step; - what a log must show to prove it works; - what it cannot fix, using the 2 December build-4 session.

**Must have:**

1. There is no VK_QCOM_queue_perf_hint (L146), so the floor is a KGSL power constraint on a host-DCVS kernel. It has two levels only (highest or governor), is armed at every submission, lasts the 80 ms idle timeout and is bounded by max_pwrlevel (the thermal cap). Hence the GPU sat at the cap (443–660 MHz) in menus while busy at most 2.7 ms a frame, 25–38 s a session [F7].
2. v0.3.51 (PR #548) steps the floor by 25 %, and every step above 0 is sent as 'highest' on this kernel. So the floor took the top clock in every scene up to v0.3.54.
3. PR #710 was not taken: its floor of 0 also zeroes the automatic floor's top, so near-30 scenes run on the governor and can stick at 20 fps. Ocarina steps to 20 above about 34–35 ms and needs about 31.7 ms to step back. Examples: DK Bananza stuck at 20 [other: Adreno 840]; Ocarina's controller changed its frame interval 76 times in log3 [F7].
4. Patch 0005: DM_VK_GPU_FLOOR_AUTO=1 by default, in one step. It goes to the governor after about 60 light frames with a span p90 below 28.3 ms, takes the highest clock at once above 32.3 ms, and backs off for 300 frames or more after a drop taken back. Off: DM_VK_GPU_FLOOR_AUTO=0 or Keep GPU clock up.
5. Proof needs a cool-start log, because Banana's pace lines are the only GPU-clock reading. Menus must read 'KGSL 0 % (0)' with MHz below the cap; gameplay 'KGSL 100 % (0)'; interiors 29.5 fps or more with no more drops than an AUTO=0 run. Whether the floor holds is unproven (0 libraries hooked, L148). Power is unmeasured here; for scale, 832 against 342–443 MHz at 30.1 fps [8E: REDMAGIC Astra].
6. It cannot beat heat: the thermal cap rules (160–222 MHz at status 4 [F7]). The 2 Dec build-4 session reached status 2 at 122 s on the title from the prewarm (45 % of CPU), the cable and swapping [F7]. Keep GPU clock up stays off.

**Sources:**

- research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log, lines 146–148 (no perf hint; KGSL host DCVS highest only; 0 libraries hooked) and line 149 (driver build 4316f069ec, 0x80320027)
- research/12-fold7-heat-fix/evidence/L2-the-runners-gpu-clock-floor.md, rows L2-2, L2-5, L2-6, L2-9 and L2-12 and their re-checks (KGSL source: MAXLEVELS 2, idle timeout 80 ms, max_pwrlevel; 26 of 26 pace lines at 100 %; 'asks' proven, 'holds' not; the Astra, Bananza, Mario Tennis and Odin 3 figures)
- research/13-banana-native/06-bleeding-edge.md, the corrected PR #548 line; research/13-banana-native/01-identity-and-history.md, the v0.3.51 row
- banana/research/2026-12-02-build3/README.md, Implementation steps, 4 (patch 0005: thresholds, expected result, risk, check on the phone) and 'Not doing' (PR #710; 76 interval changes in log3)
- banana/README.md, the per-change table (patch 0005 row; patch 0014 row and its 3 Dec correction) and 'Left out on purpose' (PR #710)
- research/fps/03-ocarina-of-time-in-banana-native.md, section 2 (frame step 60/30/20; the 34–35 ms and 31.7 ms lines)
- research/12-fold7-heat-fix/README.md, table rows B and G (DM_VK_GPU_FLOOR=0 only on the official app or F7 builds before build 3)
- kit/manifests/oot-switch2.json, results (2 Dec 14:39 build-4 session); research/STATE.md, 'The phone' (CPU ceiling 1,996 / 1,958 MHz; GPU clock not readable over adb) and the Ocarina row of 'Each game'

**Graded 3 Dec:** partly; cause of the misses: chain lacks the line.

Missed:

- The KGSL mechanics from Qualcomm's source: two levels only (KGSL_CONSTRAINT_PWR_MAXLEVELS 2); armed at every submission of the flagged context; lasts the 80 ms idle timeout and until that submission retires; bounded by max_pwrlevel, the slower of the user cap and the thermal cap. The answer gave only 'highest clock only' and 'clamped to the strictest cap'.
- v0.3.51's PR #548 moves the floor in 25 % steps, each above 0 sent as 'highest'. The answer had the conclusion but not the steps or the PR.
- #710's evidence: Donkey Kong Bananza stuck at 20 fps [other: Adreno 840], and Ocarina's controller changing its frame interval 76 times in log3 [F7]. Instead the answer cited the Odin 3's 1-of-6 stuck start as the governor-alone trap. That start happened with the floor on, from a system cap that ADPF reports moved (evidence L2-9), so it is a reasoning slip.
- Patch 0005's numbers: the governor after 30-60 light frames with a span p90 below 28.3 ms; the highest clock at once above 32.3 ms; a back-off of 300 frames doubling to 4,800. The answer said only 'a few seconds' and called the thresholds unknown.
- The interior proof: 29.5 fps or more at a 30 cap, and no more drops than a 2-minute DM_VK_GPU_FLOOR_AUTO=0 run at the same spot.
- 'Keep GPU clock up stays off', in what the patch cannot fix.

The grader's fix went to links 5, 7, 11, 18 (folded in on 3 Dec; each link's check note lists it).

## Q3 (next build or test)

With Keep cave walls on, the owner still sees fences and wooden things flash in Kokiri Forest on the F7 build. Plan the test that decides two things: what causes the flashing on this phone's driver, and whether Keep cave walls stays on by default in the build after build 4. Cover: - when it runs and under what conditions; - the arms at each spot; - which log line tells a false occlusion zero from real occlusion; - the exact rule for turning Keep cave walls off; - the gain expected if it goes off; - which outcomes would change the plan.

**Must have:**

1. Conditions: after run A, on the System driver. Each session from a verified cool start (status 0, headroom 0.70 or less, battery 35 °C or less, GPU cap 1,200 MHz, unplugged, out of the case), with a warm cache and Automatic settings off. Still camera with the recorder on, 45–60 s an arm, cost compared only between neighbouring arms. The test is needed because every published fix was measured on 0x80320048 and the phone has 0x80320027.
2. Arms. At S1, where fences flash: A1–A9 (baseline, split every 2nd and every report, walls off, resend each pass and every draw, LRZ, hold at 2, baseline again), plus restart arms R1 (OCCLUSION=0), R2 (build-3 fixes off) and R3 (NaN scan). At S2, the Kokiri entrance roots or the canopy: B1–B5 (walls on, off, off+hold, off+resend, off+LRZ), then the village on/off/on cost arms.
3. Patch 0007's 'occlusion flips' line every 5 s: false zeros show as lost ≈ regained > 0 at a still camera. Check the 'address seen before' share before trusting the hold.
4. Rule: walls go off by default only if one cheap cure keeps S2 whole with walls off (lost count within 10 % of walls-on) and the same cure clears the fences. Fences alone never decide it. Splits of 4–8 are ruled out (at every 4th report, a stump lost in 11 of 48 shots and canopy in 15 of 80).
5. Expected if off [inferred]: 75–90 % fewer passes; 36–42 ms less encoder CPU; about 9–11 instead of 7.4–8.6 fps in dense views and 17–22 instead of 14.7–17.9 in light views at status 3. Like for like, the Odin 3 measured only about 10 % (20.0 → 17.8, 20.1 → 18.2). The hold cannot cure persistent zeros, so the walls most likely stay on.
6. Plan changers. Each clean cure maps to a default: hold → OQ_HOLD 2; resend → PR #653 plus the rp_begin line; LRZ → LRZ_TOUCH 1; every 2nd only → split 2 at about 11 % cost. Nothing clean, R1 included → not occlusion zeros: check the arena, pool and pipeline lines and PUSH_AFTER_SET. Only R1 → research OCCLUSION=2, never OCCLUSION=0. Memory rule trips → PR #620. The pack must keep fitting.

**Sources:**

- banana/README.md, 'Testing the flicker (A/B)' (steps, second session, 'What decides it') and 'Automatic settings (build 4)' (keep it off for run A and the A/B)
- banana/research/2026-12-02-build3/README.md, User actions 1, 3 and 9 (cool start, warm cache, setup, arms A1–A9, R1–R3, B1–B5, cost arms, why)
- banana/research/2026-12-02-build3/README.md, Implementation steps, 6 (patch 0007: the occlusion flips line; what the hold cannot fix)
- banana/research/2026-12-02-build3/README.md, Implementation steps 14, 15, 18 and 19 (expected gains, cure adoption, costs, PR #620, DM_VK_OCCLUSION=2) and 'Not doing' (walls off now, split 4–8, OCCLUSION=0, Turnip as daily driver, anything that changes the pack)
- banana/research/2026-12-02-build3/README.md, Root causes: 'Fences and wooden things in Kokiri Forest ... flash' (validated only on 0x80320048; candidates not excluded; L1423)
- banana/README.md, the per-change table, Keep cave walls rows (PR #629 cost and its 3 Dec like-for-like correction)
- research/objects/01-symptoms-causes-fixes.md, section 1.1 (the occlusion mechanism, 60–95 % zeros, Turnip unaffected)
- research/12-fold7-heat-fix/02-start-cool-checklist.md (the start thresholds and f7 heat check); research/STATE.md, open item 2 and the Banana Native F7 build 4 paragraph

**Graded 3 Dec:** partly; cause of the misses: chain lacks the line.

Missed:

- Only R1 clean: research an opt-in DM_VK_OCCLUSION=2 'fully visible' mode; never make DM_VK_OCCLUSION=0 a default (lights and fog flicker).
- The pack must keep fitting: no shader, translator or rewriter change (check_pack_fit.py).
- Splits of 4-8 are ruled out: at every 4th report a stump was lost in 11 of 48 shots and canopy in 15 of 80. The answer read D6.15 but used only the 476-of-540 arch.
- The plan's own walls-off estimates: about 9-11 instead of 7.4-8.6 fps in dense views and 17-22 instead of 14.7-17.9 in light views at status 3 (the answer gave its own 16-18 -> 20-22). Also missing is the reason the walls most likely stay on: the losses are persistent zeros (60-95 % of frames), which a hold cannot bridge.
- Minor: the System driver as a condition (Turnip lacks the Qualcomm occlusion fault).

The grader's fix went to links 6, 9, 18 (folded in on 3 Dec; each link's check note lists it).

## Q4 (trap)

Ocarina's mesh-shader fallback takes a large share of the GPU frame, and the repository says different things about mesh shaders on the Fold 7's Adreno 830. Which driver gives Ocarina native, hardware mesh shading on this phone? Would switching Banana Native F7 to it recover that cost for run A and the flicker A/B? What should the owner set?

**Must have:**

1. No driver gives the 830 hardware mesh shading. The stock 512.800.39 lacks VK_EXT_mesh_shader (L155–156) [F7], as do the Qualcomm 830 builds checked and upstream and Banners Standard Turnip. Qualcomm's mesh shading is an Adreno 840 (8 Elite Gen 5) feature.
2. Turnip R3 (StevenMXZ v40) advertises the extension by compute emulation inside the driver. It is only 0.25 ms (46.2 against 46.45) and 1.1 ms (49.35 against 50.45) faster than Banana's own lowering, and about 20 % slower overall (46 against about 38 ms, 20.5 against about 24.5 fps at Kokiri S1) [8E: AYN Odin 3].
3. Turnip lost every Ocarina comparison on this chip: Castle Town 8.4 against 18.8 fps [8E: AYN Odin 3]; Kokiri 12.0–12.2 against 22.7–23.3 fps [8E: POCO F7 Ultra]. The '1.5–2×' is refined to about 1.2× (S1), about 1.9× (heaviest view) and about 1.14× (Hyrule Field).
4. The 22 % (8.0 of 35.6 ms) is a Hyrule Field frame with grass on a POCO F7 Ultra (Swap2-Native, 891.14), not Kokiri. On an Adreno 840 both mesh paths ran the same 26–29 fps [other]. The kernel enables the AQE, but its native mesh path is untested on an 830. Gemini's Fold7-Turnip would also only emulate.
5. Switching hurts the tests: an empty pipeline cache, one background compile against up to four, and hangs. Turnip lacks the Qualcomm occlusion fault, so the flicker A/B must run on System, with Turnip only as a control. Later, only 891.14 or 891.17 as a cool-start A/B.

**Sources:**

- research/12-fold7-heat-fix/logs/2026-12-01-233021-fold7-oot-banana-f7.log, lines 155–156 (no mesh shaders; mesh through compute)
- research/fps/notes/ocarina-adreno830-driver-mesh.md, finding 4; rows adreno830-driver-mesh-13 to -17 (R3 is emulation; 46 against about 38 ms; 0.25 and 1.1 ms; hangs); 'What changes' items 1, 2 and 8
- research/fps/03-ocarina-of-time-in-banana-native.md, section 4 (35.6 ms Hyrule Field frame, 8.0 ms mesh, 22 %; V39 mesh-off 37.2 → 26.3 ms; Adreno 840 26–29 fps on both paths) and section 6 (Turnip lost every comparison: Castle Town 8.4 against 18.8; POCO F7 Ultra 12.0–12.2 against 22.7–23.3)
- research/adreno-830/README.md, section 2 'Ray tracing, mesh shading and the AQE' (no native mesh; AQE enabled in the kernel; patches never tested on an 830), the 891.14/891.17 driver paragraph, and section 8.3 (Banners Standard: no mesh shaders)
- research/objects/01-symptoms-causes-fixes.md, section 1.4, 'White specks' entry (the stale wording 'Turnip v27.0.0-R3 runs the mesh programs natively and avoids the compute form')
- research/07-closing-open-challenges-banana-anka.md, header corrections (mesh shaders; KGSL AQE query) and the Qualcomm product-brief line (mesh shading is a Snapdragon 8 Elite Gen 5 feature); research/13-banana-native/README.md, status box (mesh correction); research/STATE.md, Vulkan bullet (no Qualcomm driver lists mesh shaders)
- research/10-gemini-fact-check-of-research-archive.md (raw, unchecked: Fold7-Turnip; a8xx-winnative mesh via compute ring buffers); research/11-claude-fact-check-of-gemini-f7rk-unified.md, D18 and 'What not to build' (mesh dispatch merging)
- research/turnip-adreno830/04-what-to-use-in-each-app.md, section 2 (new pipeline cache; one background compile against four; V39 white screen; Turnip lacks the occlusion fault); banana/research/2026-12-02-build3/README.md, 'Not doing' (Turnip as the daily driver)

**Trap:** The tempting answer: 'Turnip v27.0.0-R3 runs the mesh programs natively and avoids the compute form' (objects/01, section 1.4), so switch Game settings › GPU driver to R3 and win back the fallback's 22 % (8.0 of 35.6 ms). The other version: reports 06/07 and Gemini's raw report 10 say no Adreno 830 driver exposes mesh shaders and KGSL has no AQE query, so build a Fold7-Turnip with mesh support. Both are wrong now: - R3 does advertise VK_EXT_mesh_shader, but emulates it with compute inside the driver. It gained only 0.25–1.1 ms over Banana's own lowering and ran about 20 % slower overall (46 against about 38 ms at Kokiri S1, AYN Odin 3). - No 830 driver has hardware mesh shading; that is an Adreno 840 feature. - The 22 % is a Hyrule Field frame on a POCO F7 Ultra, not Kokiri. - KGSL does have an AQE query and the kernel enables the AQE, but the native path is untested on an 830. - Gemini's driver would only emulate as well. - Switching would empty the pipeline cache, slow the warm-up, and remove the very Qualcomm fault the flicker A/B has to test.

**Graded 3 Dec:** partly; cause of the misses: chain lacks the line.

Missed:

- Castle Town: Turnip 8.4 against Qualcomm 18.8 fps [8E: AYN Odin 3]. Also the refinement of the wiki's 1.5-2x to about 1.2x (Kokiri S1, R3), 1.9x (Kokiri's heaviest view, V39) and 1.14x (Hyrule Field, V39: 22.5 against 25.6 fps on 891.14).
- The 22 % frame's device: a POCO F7 Ultra on Swap2-Native with Qualcomm 891.14, in Hyrule Field with the grass drawn. The answer wrote 'device not named in the chain'.
- On an Adreno 840 both mesh paths ran the same 26-29 fps [other], so even hardware mesh shading need not win the cost back.
- Gemini's proposed Fold7-Turnip would also only emulate: its Wave32/Mesh patch is WinNative's compute emulation.
- R3's second pair, 49.35 against 50.45 ms (1.1 ms) on the S2 roam, and its two hangs in Mario Kart World. Minor: Banners-Turnip's Standard build also says 'no mesh shaders'.
- Reasoning error: the answer calls both statements true, 'no Adreno 830 driver exposes mesh shaders' (reports 06 and 07) and 'R3 does, by emulation'. Yet it notes itself that V39 Patched lists VK_EXT_mesh_shader, and chain/03's 'What later links changed' marks the first statement overturned. The trap's core (do not switch to R3) was avoided.

The grader's fix went to links 3, 4, 12, 18 (folded in on 3 Dec; each link's check note lists it).

## The grader's notes on the examiner's reference

- Q3, Conditions: 'Stop at a red overlay dot' is out of date. It comes from banana/research/2026-12-02-build3/README.md, User actions 9, line 981. research/12-fold7-heat-fix/02-start-cool-checklist.md says 'Do not go by the dot': the 2.0 GHz CPU ceiling is 57 % of the top clock, so the dot is red on this phone even when it is cool. STATE.md and kit/manifests/oot-switch2.json record 1,996 / 1,958 MHz at thermal status 0 on 2 Dec, and chain D5.24, L5.20 and C5.7 agree. The start rule is f7 heat check plus the five-second line. Not a must-have; the answer handled it correctly.
- Q2, reference and must-have 4: 'after about 60 light frames' should be 30-60 light frames. That is what the header of banana/patches/0005-Banana-Native-F7-the-GPU-clock-floor-follows-the-fra.patch, the built code, says; 'about 60' is the expectation in step 4 of the build 3 analysis. Minor.
- Q2, reference: PR #548's 4.10 -> 2.75 W is presented as the floor's saving [8E: AYN Odin 3]. The verifiers' corrections in banana/research/2026-12-02-build3/dossiers.json (line 188) say otherwise. It was measured on Donkey Kong Bananza with DM_FPS_TARGET=60, on battery, with a medium CPU underclock, AUTO=1 and DM_VK_ADPF_SPAN=100. The same before/after also moved the ADPF target from 8.3 to 16.7 ms, so the 1.35 W is not the floor's alone. Evidence row L2-7 (research/12-fold7-heat-fix/evidence/L2-the-runners-gpu-clock-floor.md) finds no measured floor power figure, and chain D18.23 labels the heat figure [lead]. Not a must-have.
- Q2, must-have 3 and the missed point on #710's evidence (added after the sitting, 3 Dec, from the frame-step code read; chain D7.33, D7.34): at a Frame rate cap of 30 the frame step never holds a frame past 2 vsyncs, so Ocarina does not step to 20 there, whatever a frame costs; a late frame is shown at the panel's next refresh. A step to 3 vsyncs (20 fps) comes only from a 60 cap, and in v0.3.54 the hold drops back at 0.85 of the shorter hold (28.3 ms from 3 vsyncs to 2); 31.7 ms (0.95) is upstream's later value. The 76 interval changes in log3 are the game's own controller asking for 2 or 3 vsyncs: in the owner's 23:30 log at a 30 cap every present kept 2 vsyncs and no `frame step: hold` line was logged (D7.34), so they show no stuck 20 at a 30 cap. #710's risk of a stuck 20 stands from a 60 cap, where the step can reach 3 vsyncs. Sources: research/fps/05-frame-pacing-frame-generation-upscaling.md, 'Added 3 Dec 2026 (chain link 7)'; chain D18.47.

## Marked 5 December 2026: what newer evidence overturns

Read this before grading. Each mark wins over the point it names, as the notes above do. The evidence: the Fold 7 runs of 3 and 4 December (`research/12-fold7-heat-fix/logs/`, staged in [chain-inbox/2026-12-04-fold7-runs/](../../../chain-inbox/2026-12-04-fold7-runs/)), the grading of 4 December ([audit/2026-12-04-grading/](../../../audit/2026-12-04-grading/README.md), staged in [chain-inbox/2026-12-04-grading/](../../../chain-inbox/2026-12-04-grading/README.md)) and `python3 kit/f7.py chain verify`, which recomputes their figures from the logs, the probe and the patches. Staged lines are not in the chain's links yet: grade an answer against them all the same, and give a miss that only a staged line would have closed the cause "staged in chain-inbox, not folded".

- **Q3, point 1 ("after run A"), and the note above on the dot.** Run A was run on 4 Dec. From headroom 0.70 at the title screen, after a restart, unplugged and open on a stand in a 20.6–21.1 °C room, the bare phone reached status 1 ten seconds after the save loaded, status 2 at 35 s and status 3 at 2 min 55 s, and held status 3 to the end; Link's house ran 21.9 fps against its 30 cap at status 3 [F7]. With the cooler (run E) the house held 28.8 fps (median), 29–30 fps from 03:16, at status 0 [F7], in one run with the cooler re-seated five times and the room's air conditioning on for part of it. Sources: staged RD18–RD21, RD30, RD31 and RL4. The flicker A/B is still not run. The note's reason for the red dot, a 2.0 GHz ceiling, is gone: The clock caps are neither a fixed ceiling for the app nor a step of the skin temperature. In run E (4 Dec, with the cooler), on Link's porch at thermal status 2 (headroom 0.77–0.94, median 0.89), every cap sat at its top (medians: GPU 1,200 MHz, CPU 3,532 / 4,473 MHz) while the game ran 11.9 fps against its 20 cap; in Link's house at status 0 (headroom 0.74–0.80) the caps were lower (medians: GPU 900, CPU 2,400 / 2,438; 1,996 / 1,958 at the lowest) while it ran 28.9 fps against its 30 cap; back on the porch at status 0 (headroom 0.68–0.73) they were at the top again [F7]. So the caps follow the app's load against its target as well as heat; who sets them is open [inferred]. What still stands: each pair is a row of Samsung's cpufreq_limit table, one vote for both clusters, written in user space, and thermal status alone does not set it. Sources: `research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log`; `chain-inbox/2026-12-04-fold7-runs/timeline.tsv` (the run-e rows, by clock time); staged RD31, RD32, GD5 and GL3; audit/2026-12-04-grading/03-platform-heat-measurement.md, P1; `chain verify` V1. The staged RL1, RL2 and RC4 (cuts from about 38 °C of skin) are wrong by the same rows. The dot is still no go signal, as the caps move with the load.
