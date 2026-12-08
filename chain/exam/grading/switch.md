# Grading key: Switch 2 recompiles and Banana Native (Ocarina of Time) (`switch`)

**For graders only.** An answerer must not read this file. The must-have points are the examiner's of 3 December 2026; where the grader found the examiner wrong or out of date, the note is in the section of the grader's notes and wins over the point it names; points that newer evidence overturned are marked in the last section, "Marked 5 December 2026", which wins too. Check every point again at its sources before you grade: newer evidence wins (CLAUDE.md).

Questions: [questions.md](../questions.md), section 10. What the examiner read: research/13-banana-native/README.md, research/objects/README.md, banana/README.md.

**Score on 3 December 2026:** 0 correct, 4 partly of 4.

**Score on 5 December 2026:** first set 3 correct, 1 partly of 4; fresh set 1 partly of 1

**Score on 8 December 2026:** first set 3 correct, 1 partly of 4; fresh set 1 partly of 1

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

**Graded 5 Dec (second sitting):** correct; cause of the misses: none.

**Graded 8 Dec (third sitting):** correct; cause of the misses: none.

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

**Graded 5 Dec (second sitting):** correct; cause of the misses: chain lacks the line.

Missed:

- Point 4 (minor): patch 0005's back-off length, a drop taken back within 300 frames making the next drop wait 300 frames, doubling up to 4,800 while that repeats, set back to 300 by a drop that holds 600 frames; and Game settings › Keep GPU clock up (at launch) as its second off switch beside DM_VK_GPU_FLOOR_AUTO=0 (live). The answer has only 'with a back-off' and 'Keep GPU clock up stays off'.
- Slip, not a must-have: among the cases 'with no floor at all' the answer again lists the Odin 3 start stuck at 20 after a menu that Keep GPU clock up cured; D18.23, which it cites, says that start had the floor on, under a cap that ADPF reports moved. (reasoning error)

The grader's fixes are staged as ED36 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** correct; cause of the misses: reasoning error.

Missed:

- Point 6 (minor): 'Keep GPU clock up stays off' as advice in what patch 0005 cannot fix; the answer names Keep GPU clock up only as an off switch of the automatic floor, not as a setting to keep off (STATE, Decisions, Ocarina: 'Keep GPU clock up off (it adds heat)').
- Point 5 (minor): power is unmeasured on the Fold 7, and for scale only the REDMAGIC Astra's 832 against 342-443 MHz at 30.1 fps [8E]. The answer says the saving is unmeasured (unsure) but gives no Astra figure though it cites D18.90 and D18.128.
- Point 6 (minor): the prewarm took about 45 % of the CPU in the 2 Dec build-4 session; the answer names the prewarm, the cable and swapping but no share. (line exists but was not found)

## Q3 (next build or test)

With Keep cave walls on, the owner still sees fences and wooden things flash in Kokiri Forest on the F7 build. Plan the test that decides two things: what causes the flashing on this phone's driver, and whether Keep cave walls stays on by default in the build after build 4. Cover: - when it runs and under what conditions; - the arms at each spot; - which log line tells a false occlusion zero from real occlusion; - the exact rule for turning Keep cave walls off; - the gain expected if it goes off; - which outcomes would change the plan.

**Must have:**

1. Conditions: after run A, on the System driver. Each session from a verified cool start (status 0, headroom 0.70 or less, battery 35 °C or less, GPU cap 1,200 MHz, unplugged, out of the case), with a warm cache and Automatic settings off. Still camera with the recorder on, 45–60 s an arm, cost compared only between neighbouring arms. The test is needed because every published fix was measured on 0x80320048 and the phone has 0x80320027. *(Marked 5 Dec: see the last section.)*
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

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain lacks the line.

Missed:

- Point 3: check the flips line's 'at an address seen before' share (and the draws a frame) before trusting the hold, which works per report address and fails if addresses do not stay with one object. Not in the answer; run E shows why it matters (see reference_errors).
- Point 5: like for like the Odin 3 lost only about 10 % to the split, at every 4th report (village 20.0 → 17.8, field 20.1 → 18.2). The answer gave the field's 16.2 at every 3rd (and 14.4, 11.9, 17.2) as the split's cost without D6.5's 'separate sweep on a warm phone', which overstates it.
- Point 1 (minor): compare frame cost only between arms next to each other in time, as GPU busy p50 × GPU MHz from the pace lines. The answer's on/off/on cost arms follow the rule, but it neither states it nor names the measure.
- Point 4 (minor): the figures that rule out splits of 4–8 (at every 4th report a stump lost in 11 of 48 screenshots, canopy pieces in 15 of 80). D6.15 holds them and was cited. (reasoning error)

The grader's fixes are staged as ED37, ED38, ED39 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** correct; cause of the misses: reasoning error.

Missed:

- Point 6 (minor): whatever cure is adopted must keep the official pack fitting (no shader, translator, rewriter or packer change; check_pack_fit.py). D6.32 holds it and was cited.
- Point 4 (minor): the figures that rule out splits of 4-8 (at every 4th report a stump lost in 11 of 48 screenshots, canopy pieces in 15 of 80). D6.15 holds them and was cited.
- Point 4 (minor): for a resend or LRZ cure, 'lost ... a frame' within 10 % of the walls-on arm (the answer: 'lost near 0'); since the 5 Dec correction the recording decides, so this is wording, not substance.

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

**Graded 5 Dec (second sitting):** correct; cause of the misses: reasoning error.

Missed:

- Point 5 (minor): the hangs. R3's mesh path hung twice in Mario Kart World and ran it at 52.8 against Turnip v32's 58.1 fps on an AYN Odin 3; that game needs DM_VK_MESH_EMU=1 on a Turnip that advertises the extension. D18.14 cites the row but leaves the hangs out. (chain lacks the line)
- Point 3 (minor): Castle Town 8.4 against 18.8 fps on another Turnip (Odin 3). D18.13 holds it and was cited.
- Point 4 (minor): Gemini's Fold7-Turnip would also only emulate mesh shaders through compute; D4.39 says so and was cited, but the answer calls it only a lead.

The grader's fixes are staged as ED40 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- Point 3: Turnip lost every Ocarina comparison on this chip with its pairs: Castle Town 8.4 against 18.8 fps (Banners-AIO, Odin 3 [8E]); Kokiri's heaviest view 12.0-12.1 against 22.7-23.3 fps (V39 against 891.14, POCO F7 Ultra [8E]); the wiki's 1.5-2x refined to about 1.2x, 1.9x and 1.14x. The answer gives only 'about 20 % slower' (Kokiri S1) and one mesh program's 19.2 against 2.1 ms; D18.13 holds the rest and was cited. (reasoning error)
- Point 4: Gemini's proposed Fold7-Turnip would also only emulate mesh shaders through compute (its 'Wave32/Mesh' patch is WinNative's compute emulation, as in R3). Not in the answer.
- Point 5: Turnip compiles one background pipeline at a time against up to four on Qualcomm's driver (a slower warm-up, beyond the empty cache). D18.19 holds it and was cited. (reasoning error)
- Point 5: later, a driver speed A/B only with Qualcomm's 891.14 or 891.17 from a cool start, not Turnip. Not in the answer.

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## Q5 (cross-discipline)

In run E (4 December; Banana Native F7 build 4 on the phone's own Qualcomm driver 512.800.39, Keep cave walls on, cap 20, the cooler on), Ocarina's view from Link's porch over Kokiri village ran about 18 fps in its first pace lines (03:25:19–03:25:44), at thermal status 2 with the clocks held below their tops (GPU 1,100 MHz, CPU caps 2,745 / 2,841 MHz). From 03:25:49 the same view slowed, and from 03:26:14 to the end of the session (03:41) it ran 11–12 fps with the caps at or near their tops (1,200 MHz; 3,532 / 4,473 MHz), from 03:34:33 at thermal status 0. Using the runner's pace, cost, replay, encoder and occlusion lines, say what the two phases share and what differs, down to the encoder's driver calls, the replay thread's own steps and the clock each CPU cluster actually ran at. What does the order of events say about what moves the clock caps, and about the kit's rule that a CPU pair below 1,996 / 1,958 MHz means heat? What most likely made the same work cost about 1.5 times as much CPU time at higher caps, what is ruled out, and what is still unproven? Then say how run C (the village with less work a frame, and an arm with Keep cave walls off) must be run and read so that this swing is not taken for a setting's effect, and what to record to settle the cause.

**Must have:**

1. **Same work and the same GPU work; half again the CPU time.** [F7] Both phases record the same frame: 3,075–3,086 draws, 907–908 render passes, 10.0 submissions (14.0 parts), about 20,433 encoder calls, about 2,466 occlusion reports and 788–789 passes closed by Keep cave walls' split a frame. GPU busy time follows the clock: 51.9–52.5 ms with the GPU mostly at 1,100 MHz, 48.5 ms at 1,200. The CPU side does not. The replay's own CPU rose from 25.7–27.3 ms to about 43 ms a frame. The encoder was busy 39.73 ms against 59.84 ms for the same 20,433 calls: 1.94 against 2.93 µs a call, ×1.51. Every busy call class rose by ×1.3–1.7: passes 12.0–12.4 µs a call (22.11 ms over 1,821) against 18.6 µs (33.81 ms over 1,820); push descriptors 1.07 against 1.76 µs; draws 0.58 against 0.97 µs; part submits 0.23–0.26 against 0.32 ms. Barriers stayed at 0.18 ms a frame. The replay thread's own draw path rose alike, from 2.24–3.21 to 5.92 µs a draw, with each timed step ×1.6–2 (resolve 0.09 to 0.15 µs, images+pass+key 0.67 to 1.11, pipeline 0.12 to 0.20). In both phases the frame interval equals the replay's recording time (54.8 ms at 18.2 fps; 88.8 ms at 11.2 fps). In the fast phase the GPU's 52 ms nearly matched it; in the slow one the GPU idled about 40 ms a frame.
2. **The caps rose after the slowdown and did not cause it.** [F7] The replay's CPU time reached 33.9 ms at 03:25:49 and 40.8 ms at 03:25:54, with the CPU caps still at 2,745 / 2,841 MHz and headroom flat at 0.94. The caps rose only afterwards: the prime cap to 3,072 at 03:25:59, 3,072 / 3,840 at 03:26:14, and 3,532 / 4,473 by 03:26:29. At the same 2,745 / 2,841 pair the view ran 17.6–18.2 fps at 03:25:24–44, while at 03:29:56, 03:30:21 and 03:30:26 the replay needed 40.1–45.6 ms a frame (12.6–15.3 fps). [doc] The runner holds one ADPF hint session (1 thread), with a 50 ms target at the 20 cap, and reports its work with GPU time. [inferred] A governor that lifts limits when the reported work misses its target fits this order (the staged GRL3), and a skin-step table does not. So a CPU pair is not a heat reading here: the top caps came with the struggling app, at status 0. The kit's heatlog reads it the other way ("Below this pair is heat"; "A cooler phone gets higher caps"), as do heat.py's start rule (no cluster below 1,996 / 1,958 MHz) and the proof plan's "a lower pair is heat". That CPU rule waits on GRO1.
3. **Ruled out: heat, memory, compiles, waiting for a core.** [F7] The fast phase ran at status 2 (headroom 0.92–0.94). The slow one held 11.3–14.7 fps (median 12.0) over 78 pace lines at status 0 (headroom 0.68–0.74), after the cooler was re-seated at 3:30 and the AC went off at 3:34. The process's memory was the same on both sides: 920 against 908 MiB resident, 5,052 against 5,058 MiB in swap. No pipeline was being made at the onset. Waiting for a core rose only from 0.0 ms to 1.4 ms (replay) and 2.9 ms (encoder), against +17 ms and +20 ms of time on a core. Preempted switches went from 0 to 6 and 11.
4. **Most likely: the busy threads ran on slower cores.** The clocks are [F7]; the placement is [inferred]. Each pace line gives each cluster's clock now and its cap. In the fast lines the prime pair (cpu6–7) ran at its cap (2,649–2,841 MHz) in 6 of 6, and the performance cluster (cpu0–5) read 1,152 MHz in 4 of 6. In the slow phase the prime pair read 1,017 MHz in 100 of 177 lines (43 of 78 at status 0), although its cap had risen to 4,473. That is the lowest clock it shows in any of the phone's logs. The performance cluster read mostly 2,745 MHz (77 lines), under its 3,532 cap. With two busy threads, an idle prime pair means the work ran on the performance cores, so the cap rise reached cores the threads no longer used. The even rise across the runner's own code and every driver call fits a slower core better than a change inside Qualcomm's driver: about ×1.5 at nearly the same clock (2,841 against 2,745 MHz). The two clusters have separate 12 MB L2 caches [report]. Still unproven:
   - the log names no CPU;
   - the onset (03:25:49–03:26:09) began while the prime pair still ran at its cap, so the move was not one clean step;
   - what moved the threads is unknown: the scheduler, Samsung's policy or the hint session;
   - ×1.5 is more than the 6–30 % the project assumes a performance core costs.
5. **Run C must hold this state fixed, or measure it.** [inferred] The swing, 18 against 12 fps and 26 against 43 ms of replay CPU with nothing changed, is as large as the effects run C is meant to show. RO1 expects host CPU to fall from 43 ms to 25–30 ms, which the fast lines already read (25.7–27.3). The Keep cave walls-off forecast is 18–20 fps, which the fast lines reached with it on (17.6–18.4). In the fast state the GPU (52 of 55 ms) nearly bounds the frame; in the slow state the CPU does. So a setting that saves only GPU time or only CPU time shows a different effect in each state. Run C should:
   - stay at one spot and run A-B-A, with the baseline repeated, each arm a minute or more after it settles;
   - report each arm's per-call cost (encoder busy over calls; passes ms over pass calls; replay CPU over draws) and the prime pair's clock now, beside fps;
   - show from the counts of passes, split passes and draws that the setting changed the work;
   - credit no arm whose per-call cost moved with its fps.

   Proof-plan item K (`DM_VK_AFF_ALL=63`, threads off the prime cores) may cost this view a third of its frame rate, not 6–30 %.
6. **What to record.** [doc] GRO1's trace during play: Perfetto with `sched/sched_switch` (which CPU 'vk-enc' and 'vk-replay' run on), `power/cpu_frequency`, `power/cpu_frequency_limits` and `power/gpu_frequency`, plus `dumpsys performance_hint`. The build's live affinity switches give a direct A/B at the porch: `DM_VK_AFF_ALL=<mask>` for every thread, `DM_VK_AFF_REPLAY=<mask>` for the replay worker; 192 is the prime pair and 63 the performance cores. If placement is the cause, the per-call cost should follow the mask: about 12 µs a pass call on the prime pair, about 18.6 µs on the performance cores [inferred]. One arm with `DM_VK_ADPF=0` (no hint session; needs a restart) shows whether the caps stop following the frame (audit 01's gap 2).

**Sources:**

- 1: `research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log`:
  - lines 10759–10760, 10769–10770 and 10816–10817 (fast pace and cost lines);
  - lines 12958–12959 (slow);
  - lines 10780–10781 and 11057–11058 (replay and encoder per 300 frames);
  - lines 10785 and 11062 (occlusion: reports and split passes);
  - `chain-inbox/2026-12-04-fold7-runs/timeline.tsv`, run-e rows 03:25:19–03:25:44 (GPU ms and clocks).
- 2:
  - `chain-inbox/2026-12-04-fold7-runs/timeline.tsv`, run-e rows 03:25:24–03:26:29 and 03:29:56–03:30:26 (log lines 10746–11024 and 11855–12003);
  - the run E log, lines 172 ("report with GPU time yes"), 178 ("ADPF session ... 1 threads") and 10579 ("ADPF target 50.00 ms");
  - `chain-inbox/2026-12-04-grading/README.md` GRD5, GRL3 and GRO1 (lines 15, 30, 39);
  - `audit/2026-12-04-grading/01-gpu-stack.md` errors, item 2 (lines 119–128);
  - `kit/f7kit/heatlog.py` lines 48–52, 451 and 457;
  - `kit/f7kit/heat.py` lines 1–5;
  - `research/12-fold7-heat-fix/08-proof-plan.md` line 45.
- 3:
  - `research/12-fold7-heat-fix/logs/2026-12-04-run-e-notes.md` lines 9 and 22–25 (cooler, AC) and 36;
  - the run E log, lines 10796 and 11040 (`[mem] rss`), 10849 ("being made now: no pipeline"), 10770 and 12959 (waits and preemptions);
  - my count of the run E log's pace lines 12994–14549 (status 0).
- 4:
  - the run E log's pace lines 10737–10816 (fast) and 10940–14549 (slow): the `CPU MHz now/cap now/cap` field, counted;
  - `research/12-fold7-heat-fix/01-log-analysis.md` line 24 ("each CPU pair is clock now / cap");
  - the prime pair's lowest clock: my count over every `research/12-fold7-heat-fix/logs/*.log`;
  - `research/13-fold7-firmware-and-android/02-android-architecture.md` line 15 (cpu0–5 and cpu6–7 on separate L2s);
  - `research/13-fold7-firmware-and-android/07-verification-ledger.md` line 73 (arch-02: 12 MB L2 per cluster);
  - `research/13-measurement-gaps/README.md` line 81 (6 % to about 30 %).
- 5:
  - `chain-inbox/2026-12-04-fold7-runs/open.md` RO1 (line 7);
  - `audit/2026-12-04-grading/01-gpu-stack.md` gap 1 (lines 141–146: the 18–20 fps forecast);
  - `chain-inbox/2026-12-04-grading/README.md` GRL4 (line 31);
  - `research/12-fold7-heat-fix/08-proof-plan.md` line 70 (item K).
- 6:
  - `chain-inbox/2026-12-04-grading/README.md` GRO1 (line 39);
  - `audit/2026-12-04-grading/01-gpu-stack.md` gap 2 (lines 147–150);
  - `banana/withdrawn/0005-Banana-Native-F7-the-GPU-clock-floor-follows-the-fra.patch` lines 166–167 (`DM_VK_AFF_ALL`, `DM_VK_AFF_REPLAY`: live);
  - `research/12-fold7-heat-fix/evidence/L4-where-the-runner-uses-the-cpu-and-the-cool-profile.md` line 16 (masks 63 and 192);
  - `banana/patches/0015-Banana-Native-F7-automatic-settings-Settings-Automat.patch` line 435 (`DM_VK_ADPF=0`: "the replay reports no work durations").

The fresh set's question, written on 5 December 2026 by a new examiner from the reports and the evidence ([questions-2.md](../questions-2.md)); check every point at its sources.

**Graded 5 Dec (second sitting):** partly; cause of the misses: chain lacks the line.

Missed:

- Point 1: the measured per-phase costs. Encoder busy 39.73 against 59.84 ms for the same 20,434 and 20,433 calls (1.94 against 2.93 µs a call, ×1.51); per class, passes 12.0–12.4 against 18.6 µs a call, push descriptors 1.06–1.07 against 1.76, draws 0.57–0.58 against 0.97, part submits 0.23–0.26 against 0.32 ms, barriers flat at 0.18 ms a frame; the replay's own draw path 2.24–3.21 against 5.92 µs a draw; the fast replay CPU 25.7–27.3 ms; the frame interval equal to the recording time in both phases. The answer inferred about 25 µs a call and 'as if at 1.4–1.7 GHz', which the log refutes, and left as unproven whether driver calls and the replay's own steps rose alike, which the log shows they did.
- Point 2: the evidence for the order of events. The replay's CPU reached 33.9 ms at 03:25:49 and 40.8 ms at 03:25:54 with the caps still 2,745 / 2,841 and headroom flat at 0.94; at the same pair at 03:29:56–03:30:26 it needed 40.1–45.6 ms; one ADPF session (1 thread) reports with GPU time against a 50 ms target at the 20 cap. The answer had the order (caps rose after the slowdown) and the governor reading, not this evidence.
- Point 3: memory and core waits ruled out. The process held 920 against 908 MiB resident and 5,052 against 5,058 MiB in swap (MemAvailable 1,855 against 1,842); no pipeline was being made at the onset; waiting for a core rose only to 1.4 and 2.9 ms against +17 and +20 ms on a core; status 0 held 11.3–14.7 fps (median 12.0) over 78 lines. The answer offered memory pressure as its second candidate.
- Point 4: the clock-now readings. Fast lines: the prime pair at its cap in 6 of 6, the performance cluster at 1,152 MHz in 4 of 6; slow lines: the prime pair at 1,017 MHz in 100 of 177 (43 of 78 at status 0) under a cap of up to 4,473, the performance cluster mostly 2,745; separate 12 MB L2s. The answer reached the placement idea (an idle prime pair at 1,017 means the threads ran on cpu0–5) but without the readings.
- Point 4: the limits of the placement reading. The onset began with the prime pair still at its cap (2,841–3,283 MHz), so the move was not one clean step; what moved the threads (scheduler, Samsung's policy or the hint session) is unknown; the log names no CPU; ×1.5 exceeds the 6–30 % a performance core is assumed to cost.
- Point 5: the swing's size against run C's forecasts. RO1's host CPU of 25–30 ms is already read in the fast lines (25.7–27.3), and the walls-off forecast of 18–20 fps was reached with the walls on (17.6–18.4); the GPU nearly bounds the fast frame (52 of 55 ms) and the CPU the slow one; credit no arm whose per-call cost moved with its fps; item K may cost this view a third of its frame rate. The answer's method (A-B-A, counts and per-call costs, clocks beside fps) was there.
- Point 6: the live affinity A/B at the porch (DM_VK_AFF_ALL and DM_VK_AFF_REPLAY, masks 192 for the prime pair and 63 for the performance cores; about 12 against 18.6 µs a pass call expected if placement is the cause) and the DM_VK_ADPF=0 arm (no hint session; restart). The answer had GRO1's trace and dumpsys performance_hint, and only run K's mask 63.

The grader's fixes are staged as ED41, ED42, ED43, ED44, EL24, EL25, EO11 in [chain-inbox/2026-12-05-exam/](../../../chain-inbox/2026-12-05-exam/README.md), not yet folded in.

**Graded 8 Dec (third sitting):** partly; cause of the misses: line exists but was not found.

Missed:

- Point 2: the evidence for the order of events. The replay's CPU reached 33.9 ms and, five seconds later, 40.8 ms with the caps still 2,745 / 2,841 and headroom flat at 0.94; the caps rose after (prime to 3,072 ten seconds after the 33.9 ms line, 3,072 / 3,840 after 25 s, the tops 3,532 / 4,473 only after 40 s, so the answer has the tops 15 s early); at the same 2,745 / 2,841 pair about four minutes later the replay needed 40.1-45.6 ms; one ADPF session (1 thread) reports its work with GPU time against a 50.00 ms target at the 20 cap. The answer has the order and the governor reading, not this evidence.
- Point 3: memory and compiles ruled out: the process 920 against 908 MiB resident, 5,052 against 5,058 MiB in swap, no change across the onset; no pipeline being made at the onset; preempted switches 0 to 6 and 11. The answer's ruled-out list has more work, heat, core waits and the GPU, not memory or compiles.
- Point 4 (minor): the two clusters have separate 12 MB L2 caches. D10.114 holds it and was cited. (reasoning error)
- Point 5 (minor): proof-plan item K (DM_VK_AFF_ALL=63) may cost this view a third of its frame rate, not 6-30 %. L20.36 holds it and was cited. (reasoning error)

The grader's fixes are staged in chain-inbox/2026-12-08-exam/ (not folded).

## The grader's notes on the examiner's reference

- Q3, Conditions: 'Stop at a red overlay dot' is out of date. It comes from banana/research/2026-12-02-build3/README.md, User actions 9, line 981. research/12-fold7-heat-fix/02-start-cool-checklist.md says 'Do not go by the dot': the 2.0 GHz CPU ceiling is 57 % of the top clock, so the dot is red on this phone even when it is cool. STATE.md and kit/manifests/oot-switch2.json record 1,996 / 1,958 MHz at thermal status 0 on 2 Dec, and chain D5.24, L5.20 and C5.7 agree. The start rule is f7 heat check plus the five-second line. Not a must-have; the answer handled it correctly.
- Q2, reference and must-have 4: 'after about 60 light frames' should be 30-60 light frames. That is what the header of banana/withdrawn/0005-Banana-Native-F7-the-GPU-clock-floor-follows-the-fra.patch, the built code, says; 'about 60' is the expectation in step 4 of the build 3 analysis. Minor.
- Q2, reference: PR #548's 4.10 -> 2.75 W is presented as the floor's saving [8E: AYN Odin 3]. The verifiers' corrections in banana/research/2026-12-02-build3/dossiers.json (line 188) say otherwise. It was measured on Donkey Kong Bananza with DM_FPS_TARGET=60, on battery, with a medium CPU underclock, AUTO=1 and DM_VK_ADPF_SPAN=100. The same before/after also moved the ADPF target from 8.3 to 16.7 ms, so the 1.35 W is not the floor's alone. Evidence row L2-7 (research/12-fold7-heat-fix/evidence/L2-the-runners-gpu-clock-floor.md) finds no measured floor power figure, and chain D18.23 labels the heat figure [lead]. Not a must-have.
- Q2, must-have 3 and the missed point on #710's evidence (added after the sitting, 3 Dec, from the frame-step code read; chain D7.33, D7.34): at a Frame rate cap of 30 the frame step never holds a frame past 2 vsyncs, so Ocarina does not step to 20 there, whatever a frame costs; a late frame is shown at the panel's next refresh. A step to 3 vsyncs (20 fps) comes only from a 60 cap, and in v0.3.54 the hold drops back at 0.85 of the shorter hold (28.3 ms from 3 vsyncs to 2); 31.7 ms (0.95) is upstream's later value. The 76 interval changes in log3 are the game's own controller asking for 2 or 3 vsyncs: in the owner's 23:30 log at a 30 cap every present kept 2 vsyncs and no `frame step: hold` line was logged (D7.34), so they show no stuck 20 at a 30 cap. #710's risk of a stuck 20 stands from a 60 cap, where the step can reach 3 vsyncs. Sources: research/fps/05-frame-pacing-frame-generation-upscaling.md, 'Added 3 Dec 2026 (chain link 7)'; chain D18.47.
- Graded 5 Dec: Q3, point 3 (qualified, not overturned): run E (4 Dec, build 4, walls on) shows the flips line does not read as the point assumes at a held view on this phone. On Link's porch facing the village (03:25–03:41, 187 lines) only 21–23 % of about 2,450–2,490 reports a frame were at an address seen before, and lost ran 6–8 times regained (110.7–123.0 against 13.9–19.7 a frame); in the house (155 lines) 28–53 %, lost 36.0–71.8 against 6.9–23.3. 'Lost about equal to regained, above 0' never appeared, so the point's second sentence (check the seen-before share first) carries the weight [F7]. Sources: research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log, the 'occlusion flips' lines 10745–14551 and 2343–10613; banana/research/2026-12-02-build3/README.md line 731.
- Graded 5 Dec: Q3, point 1, and the plan it cites: like the dot (the 5 Dec mark), the corrected in-session stop rule of User actions 9, 'pause or stop when the five-second line shows thermal 2 or more or a second GPU MHz number below 1200', reads load as heat. Run E's house would have tripped it in all 114 pace rows of 03:15–03:24, every one at thermal status 0 (headroom 0.76–0.79, GPU cap 832–967 MHz, 24.6–30.3 fps at its 30 cap, median 29.5) [F7]; the kit's heatlog counts the same caps as cuts (a GPU cap under 85 % of the top, kit/f7kit/heatlog.py lines 541–555). The start condition (GPU cap 1,200 at the title screen) held in 43 of run E's 47 title rows. Sources: banana/research/2026-12-02-build3/README.md line 983; chain-inbox/2026-12-04-fold7-runs/timeline.tsv, run-e rows 03:07–03:24 (log lines 512–10411); staged GRD5, GRL3.
- Graded 5 Dec: Q5, point 1, precision (the point stands): not every timed draw-path step rose ×1.6–2: sets rose ×2.0–3.6 (1.14–2.09 → 4.08 µs; their driver segments 0.07–1.00 → 2.26). Of the encoder's classes, part submits rose ×1.23–1.39 and queries ×2.3–2.5 (0.17–0.18 → 0.42 ms a frame over 4,939–4,952 calls). Over all six fast pace lines GPU busy read 51.1–54.2 ms at end-of-window GPU samples of 1,050–1,200 MHz, line 10805 reading 52.1 ms at 1,200/1,200, so 'GPU time follows the clock' holds only roughly. Source: research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log, lines 10737–10817 and 12958–12959.
- Graded 5 Dec: Q5, point 3, a limit (the point stands): 'memory ruled out' rests on the [mem] totals (lines 10796, 11040). The long-frame lines agree, with about the same page faults a frame (slow: median 1.5 major and 15,966 minor over 130 lines; the fast phase has only one long frame, 3 and 17,305), but a few slow ones spiked (200 and 102 major at lines 11802–11803, about 03:29, the minute the cooler likely slid and the AC came on). Source: research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log, the '[longframe]' lines 10799 and 10940–14549; research/12-fold7-heat-fix/logs/2026-12-04-run-e-notes.md, 'Times'.
- Graded 5 Dec: Q2, point 5 (stands for the clock): the pace lines are still the only reading of the GPU clock now (gpuclk: Permission denied), but the 3 Dec doctor read max_pwrlevel and thermal_pwrlevel over adb, so the KGSL heat path's cap is readable from the shell as a step index. Sources: staged RD4 (chain-inbox/2026-12-04-fold7-runs/data.md line 14; its raw doctor files are not stored); audit/2026-12-04-grading/01-gpu-stack.md, error 3. The answer used it.
- Graded 8 Dec: Q2, point 5: 'Whether the floor holds is unproven (0 libraries hooked, L148)' is out of date. The 4 Dec runs show it held (run A log lines 506 and 540: 342/1200 and 160/1200 MHz at floor 0 %; line 3656: 1100/1100 MHz on 3.3 ms of GPU at floor 100 %; run E line 1220), and line 148's 'added to 0' is the expected reading on the system driver, whose contexts already carry KGSL_CONTEXT_PWR_CONSTRAINT (chain D5.186, D18.177, D18.178; Banana Native v0.3.54 docs/reference/frame-rate.md lines 561-566). Also, patch 0005 was withdrawn on 4 Dec (in play its floor sat at 100 % and bought nothing; build 5 takes PR #710's floor: research/STATE.md, 'Fixes', Banana Native F7; chain L18.23, D18.91). The question still stands as a mechanism question.
- Graded 8 Dec: Q3, point 1: the start conditions are out of date beyond the 5 Dec mark: a cool start is now headroom 0.55 or lower (chain C5.29, provisional; research/STATE.md, Ocarina row), not 0.70, and the flicker A/B now comes after run C and the clean cooler A/B (research/STATE.md, open item 2), not 'after run A'. The answer used the current conditions.
- Graded 8 Dec: Q5, point 2: 'The kit's heatlog reads it the other way ("Below this pair is heat"; "A cooler phone gets higher caps"), as do heat.py's start rule (no cluster below 1,996 / 1,958 MHz) and the proof plan's "a lower pair is heat"' is out of date. kit/f7kit/heatlog.py lines 81-88 now report caps 'not judged' (CAPS_NOT_HEAT), kit/f7kit/heat.py lines 242-243 excuse no pair and read caps only with the game closed, and research/12-fold7-heat-fix/08-proof-plan.md line 45 marks the rule withdrawn (corrected 5 Dec). The answer stated the current kit (chain D5.115, D5.192, C5.14).
- Graded 8 Dec: Q5, point 4: 'x1.5 is more than the 6-30 % the project assumes a performance core costs' is out of date as a premise: chain L5.75 (the 6-30 %) is partly replaced by D5.181, which reads from runs A and E that a prime core did about 1.5 times a performance core's work a MHz; L10.35 notes that this reading assumes the same placement, so it does not prove it. The answer gave this current reading.

## Marked 5 December 2026: what newer evidence overturns

Read this before grading. Each mark wins over the point it names, as the notes above do. The evidence: the Fold 7 runs of 3 and 4 December (`research/12-fold7-heat-fix/logs/`, staged in [chain-inbox/2026-12-04-fold7-runs/](../../../chain-inbox/2026-12-04-fold7-runs/)), the grading of 4 December ([audit/2026-12-04-grading/](../../../audit/2026-12-04-grading/README.md), staged in [chain-inbox/2026-12-04-grading/](../../../chain-inbox/2026-12-04-grading/README.md)) and `python3 kit/f7.py chain verify`, which recomputes their figures from the logs, the probe and the patches. Staged lines are not in the chain's links yet: grade an answer against them all the same, and give a miss that only a staged line would have closed the cause "staged in chain-inbox, not folded".

- **Q3, point 1 ("after run A"), and the note above on the dot.** Run A was run on 4 Dec. From headroom 0.70 at the title screen, after a restart, unplugged and open on a stand in a 20.6–21.1 °C room, the bare phone reached status 1 ten seconds after the save loaded, status 2 at 35 s and status 3 at 2 min 55 s, and held status 3 to the end; Link's house ran 21.9 fps against its 30 cap at status 3 [F7]. With the cooler (run E) the house held 28.8 fps (median), 29–30 fps from 03:16, at status 0 [F7], in one run with the cooler re-seated five times and the room's air conditioning on for part of it. Sources: staged RD18–RD21, RD30, RD31 and RL4. The flicker A/B is still not run. The note's reason for the red dot, a 2.0 GHz ceiling, is gone: The clock caps are neither a fixed ceiling for the app nor a step of the skin temperature. In run E (4 Dec, with the cooler), on Link's porch at thermal status 2 (89 of its 107 five-second lines: headroom 0.83–0.94, median 0.89; its one line at 0.77 was at status 0, *corrected 5 Dec from 0.77–0.94, the whole porch's range*), every cap sat at its top (medians: GPU 1,200 MHz, CPU 3,532 / 4,473 MHz) while the game ran 11.9 fps against its 20 cap; in Link's house at status 0 (headroom 0.74–0.80) the caps were lower (medians: GPU 900, CPU 2,400 / 2,438; 1,996 / 1,958 at the lowest) while it ran 28.9 fps against its 30 cap; back on the porch at status 0 (headroom 0.68–0.73) they were at the top again [F7]. So the caps follow the app's load against its target as well as heat; who sets them is open [inferred]. What still stands: each pair is a row of Samsung's cpufreq_limit table, one vote for both clusters, written in user space, and thermal status alone does not set it. Sources: `research/12-fold7-heat-fix/logs/2026-12-04-030731-fold7-oot-run-e-cooler.log`; `chain-inbox/2026-12-04-fold7-runs/timeline.tsv` (the run-e rows, by clock time); staged RD31, RD32, GRD5 and GRL3; audit/2026-12-04-grading/03-platform-heat-measurement.md, P1; `chain verify` V1. The staged RL1, RL2 and RC4 (cuts from about 38 °C of skin) are wrong by the same rows. The dot is still no go signal, as the caps move with the load.
