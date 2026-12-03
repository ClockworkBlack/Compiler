# Audit 07: Turnip and driver loading (link 12)

**Result.** Link 12 has 75 data lines. 71 match their sources and 4 drift slightly (D12.23, D12.28, D12.34, D12.42); none is wrong or unsupported. Of its 35 logic and conclusion lines, 7 have a problem, and none of those problems is fatal. Two matter most before GTA V Enhanced's first start:
- C12.3 starts the game on V30's 128-wide waves, although the link's own data mark them as a known defect with a free fix.
- The driver A/B (O12.2), as written, cannot produce the "both pairs" that its own decision rule needs.

The kit also cannot yet record which driver a probe or a game actually ran on. Ratings, out of 5: depth 4, accuracy 4, extensiveness 4, thoroughness 4.

I checked every line against the repository's own sources. For the desk reads D12.59–D12.75, that means the fact-check's quotes of upstream code; I did not re-read the upstream code itself.

## Findings, most important first

**1. C12.3: the first start runs on the wave setting the link itself calls a defect.**
- **Problem:** C12.3 starts Enhanced on V30 with its 128-wide waves. Its reason, "a pass makes a driver eligible, not better", is about switching to other drivers. The 64-wide switch is not another driver: it is one setting, back to Mesa's own value. Nothing in the chain explains why the first start keeps 128.
- **Evidence:**
  - D12.22: all 660 subgroup tests failed at 128 on an Adreno 830 [report: Banners-Turnip, device unnamed]. D12.9: Mesa turned 128 off for every gen 8 GPU.
  - research/adreno-830/README.md line 105: Mesa's header says dual-wave dispatch "replaces THREAD128 (supports_double_threadsize) on newer devices".
  - research/vulkan/05-shaders-spirv-slang-hlsl.md line 110: "Mesa 26.0 notes that gen8 (Adreno 8xx) does not support double thread size".
  - L12.5: going back to 64 costs nothing known.
  - research/adreno-830/notes/verification/silicon-architecture.verify.md line 92: V30 advertises required subgroup sizes for every stage, so a shader model 6.6 game "may ask for `WaveSize(128)`".
- **Fix:** change C12.3, and with it STATE's Enhanced row and open item 3, to one of two things:
  - If V30 with `FD_DEV_FEATURES=supports_double_threadsize=0` reads lanes 64–64 in O12.1 and passes every must line, start Enhanced on it.
  - If not, start on V30 and take O12.3's scene pairs in that first session.

  Otherwise, add an L line that gives the reason for keeping 128.
- **Severity:** medium.

**2. O12.2: as written, the A/B cannot give "both pairs".**
- **Problem:**
  - O12.2 runs "A, B, A, B … count each arm's second run", and C12.3 switches drivers only if B wins "in both pairs". If B's first run serves only to warm its shader caches, only one valid pair is left.
  - The run length is not stated. f7 bench defaults to 10 minutes (kit/f7kit/cli.py line 883). STATE open item 5 says a verdict, and each A/B arm, needs 21 minutes or more, because minute 1 is not judged.
- **Evidence:** research/turnip-adreno830/06-test-plan.md line 47: "The first start on each driver builds new shader caches, so count the **second** run of each arm". Line 65 of the same file: "if B beats A on the late-frame verdict in both pairs".
- **Fix:** in O12.2 and 06 line 47, write: "First, one uncounted warm-up run on each new driver. Then A, B, A, B, all counted, each started by hand, with `f7 bench --minutes 21`."
- **Severity:** medium.

**3. L12.20 and O12.2 predict the KGSL wait's effect without its mechanism, and mislabel the DXVK clause.**
- **Problem:**
  - The chain quotes "we starved GPU" (D12.10), but never says what a zero timeout does on KGSL: it waits forever. So on V30, a status check that should return at once waits for the GPU instead [inferred from the two quotes below].
  - L12.20 and O12.2 rest only on D12.23. That line labels DXVK's "was not throttled" as [doc] and drops the condition it was measured under.
- **Evidence:**
  - research/adreno-830/notes/verification/custom-drivers.verify.md line 206 quotes the V38 recipe's patch: "KGSL treats a zero timeout as 'wait forever'".
  - research/adreno-830/notes/custom-drivers.md line 389 gives Mesa 26.3.0's commit title: "Prevent indefinite wait times for 0 timeout waits".
  - README line 217: "was not throttled" was measured with DXVK 2.4.1-gplasync on an AYANEO Pocket FIT (Adreno 750); whether the fix helps DXVK 2.5 or later "is untested [lead]".
  - Link 15's D15.20 already carries both points, labelled [other].
- **Fix:**
  - L12.20 cites D15.20.
  - O12.2's "We expect" reads:
    - "Legacy on DXVK 2.4.1-gplasync: no change [other, Adreno 750]."
    - "Enhanced: most likely a gain in CPU-heavy scenes, where V30's waits stop the CPU from feeding the GPU; size unknown [inferred]."
  - D12.23 labels its DXVK clause [other] and adds "with DXVK 2.4.1-gplasync".
- **Severity:** medium.

**4. O12.3 and the "64 lanes" lines: Banners-AIO is not a 64-lane arm.**
- **Problem:** O12.3 compares V30 with "a 64-lane arm (V30 with the switch, or Banners-AIO)". D12.74 says AIO reports subgroups of 32 to 64, forces nocb, emulates mesh shaders and turns per-sample interpolation off. A difference against AIO therefore could not show whether 128-wide waves broke the picture. Three lines also still say "64" without a mark against D12.74: D12.25 ("64 lanes"), S12.3 ("64-wide waves") and C12.6 ("Mesa's 64 lanes").
- **Evidence:** D12.74. L12.7: "its arm tests a package". custom-drivers.verify.md lines 247–248: "half-wave subgroups (a minimum subgroup size of 32 on 64-wide waves …)".
- **Fix:**
  - O12.3's comparison arm becomes V30 with the switch only.
  - Mark D12.25 "partly replaced by D12.74".
  - S12.3 and C12.6 say "64-wide waves, subgroups 32 to 64".
- **Severity:** medium.

**5. O12.1: nothing in the kit records which driver ran.**
- **Problem:**
  - The probe's adapter name cannot tell every driver apart (D12.72; 06-test-plan.md line 27: it "may not tell V38 from V30").
  - A driver that fails to load falls back to System, and only a log line says so.
  - The probe prints the TU_ variables but not the ADRENOTOOLS_ variables that name the driver GameNative handed over (D12.71).
  - The list of files to send in ENHANCED.md has no log line, and no kit code reads probe files.
- **Evidence:**
  - kit/wine/tools/d3d12probe/f7d3d12probe.c line 387: `prefixes[] = { "VKD3D_", "DXVK_", "FEX_", "TU_", "MESA_", "WRAPPER_", "ZINK_", "GALLIUM_", "VK_", "WINEDLLOVERRIDES", "WINE_F7_" }`.
  - kit/wine/ENHANCED.md line 45 lists the probe txt, `vkd3d-f7d3d12probe.log` and `wine-events.log`.
  - README line 846 has test 6's logcat check for "Falling back to System driver".
- **Fix:**
  - Before O12.1 runs, add `"ADRENOTOOLS_"` to that list. This is the cheapest part of B12.2, and the CI artifact rebuilds on push. The variables are most likely visible to the probe, since TU_DEBUG from the same environment is [inferred].
  - In O12.1 and ENHANCED.md step 2 item 6, add: after each probe, run test 6's logcat check.
- **Severity:** medium.

**6. O12.5, S12.9 and D12.42 describe the run-time aids without their limits.**
- **Problem:**
  - O12.5 tries `TU_AUTOTUNE_ALGO=profiled`, and S12.9 offers biasing towards tiles. Either moves DirectX passes off Turnip's prefer_sysmem and back into tiled (GMEM) rendering. That is where builders report the A830's "write page faults" (D12.35), with no fix in Mesa (D12.67). It is the same risk S12.11 rules out for `TU_DEBUG=gmem`.
  - `profiled` may not work on KGSL at all.
  - S12.9 and D12.42 omit TU_DEBUG_FILE's limits.
  - D12.42 cites sections that do not mention TU_DEBUG_FILE.
- **Evidence:** research/adreno-830/notes/custom-drivers.md:
  - Lines 349–353: `nolrz` set at run time "will still result in LRZ allocation"; "The folder containing the file should exist prior to running the application"; options already in TU_DEBUG "cannot be changed at runtime".
  - Line 379: 26.1.0's "Disable features using performance counter for KGSL".
  - Line 526: TU_AUTOTUNE_ALGO's runtime column reads "no".

  TU_DEBUG_FILE is described in 06-test-plan.md line 72 and in the custom note's Q6, not in Turnip 04 §1 or README §3.5.
- **Fix:**
  - O12.5's "We expect": "`profiled` may fall back on KGSL; any tile-shaped glitch is the known GMEM fault, not a speed effect."
  - S12.9: add the three TU_DEBUG_FILE limits, and say the file's folder must exist before the app starts.
  - D12.42: cite the custom note (Q6) and Turnip 06 §4.
- **Severity:** low to medium.

**7. C12.6: the rule rejects its own second pick.**
- **Problem:** the rule asks for "Mesa main of 24 Nov 2026 or later, Mesa's 64 lanes". R3 is from 23 Nov (D12.29), and both AIO and R3 report subgroups of 32 to 64 (D12.74). Yet R3 is arm C of O12.2 and the Turnip arm of O12.7.
- **Fix:** "Mesa main of 24 Nov or later (R3, a day short, as the named exception); 64-wide waves; 32 KiB."
- **Severity:** low.

**8. L12.10 and arm B2: the LRZ test measures AIO's own patched LRZ.**
- **Problem:** B2 against B is read as whether "LRZ is worth having". But AIO carries LRZ patches of its own. D12.65's "no public gen8 patch set touches LRZ" covers only mesa-tu8, mesa-unified and Patchs2.
- **Evidence:** research/turnip-adreno830/03-community-builds.md:
  - line 46, AIO: "LRZ controls reset after the end-of-pass flush, Qualcomm's resolve and LRZ colour-mask values";
  - line 23, R3's LRZ values;
  - line 27, DD-Turnip's "A8xx LRZ flush".

  custom-drivers.verify.md line 215 gives the patch-set scope.
- **Fix:** L12.10 and O12.2's "It decides": "B2 decides LRZ for that AIO build only."
- **Severity:** low.

**9. D12.28: V39 did not add the Patched variant.**
- **Problem:** the line says V39 "adds a 'Patched' variant". The V38 release already held `Turnip_Gen8_V38_Patched.zip`. The line's base commit (2648b205) and "with mesh shaders" come from Turnip 03, not from the section it cites.
- **Evidence:**
  - custom-drivers.verify.md line 33 lists the V38 release's assets.
  - research/13-wine-proton/02-open-questions-answered.md line 226: V38's "release holds two A8xx zips".
  - D12.62 gives the Patched zip's size.
  - The cited section's V39 row (line 227) has neither the base nor mesh shaders; Turnip 03 line 24 has both.
- **Fix:** "V39 (7 Nov, base 2648b205), like V38, comes as a plain and a Patched zip; V39's Patched adds mesh shaders." Cite Turnip 03 §1.
- **Severity:** low.

**10. D12.34: "generic pre-8xx" is the guide's word, not the build's.**
- **Problem:** the only v26.0.0 R8 anywhere in the research is K11MCH1's beta A8xx build, the same build D12.4 cites. It most likely did claim A8xx support and still failed to start.
- **Evidence:** custom-drivers.md line 426: "K11MCH1's only A8xx build: 'v26.0.0 - Revision 8 + super beta 8xx support'". README line 239 calls it "generic pre-8xx".
- **Fix:** "K11MCH1's v26.0.0 R8 (beta 8xx support, Mesa 26.0-devel) did not start Vulkan on an AYN Odin 3." L12.9's exclusion still stands, on its date. The line also supports L12.8: a build that claims A8xx support can still fail here.
- **Severity:** low.

**11. L12.9, S12.10 and C12.6: "842.6 and 842.8 out by age" is a weak reason.**
- **Problem:** the phone's own driver is older than both: 512.800.39 is a build of 25 April 2025 [F7] (custom-drivers.md line 469). And S12.7 keeps qcom-800.64, which is no newer.
- **Fix:** give the reason as "superseded for the A8xx by the 891.x line, the only extracted line with profiles on A830 phones (D12.44, D12.47)".
- **Severity:** low.

**12. O12.4: the "desk read" was refused from here.**
- **Problem:** O12.4 says it needs "nothing on the phone: a desk read". But GameNative's download host refused the research sessions: custom-drivers.verify.md line 203 says "`downloads.gamenative.app` refused the connection". Link 15's O15.2 routes the same kind of check through the Chromebook.
- **Fix:** "On the Chromebook, download GameNative's `Turnip_Gen8_V38.zip` and run `sha256sum`. Compare the result with the fact-check's line 203, or run `unzip -v` and compare the library's CRC-32 with line 200."
- **Severity:** low.

**13. O12.7 and L12.16: "about 20 %" is the low end of the range.**
- **Problem:** D18.13 gives 1.14×, 1.2× and 1.9× slower by scene [8E: AYN Odin 3, POCO F7 Ultra], and says the gap follows the scene's mesh compute.
- **Fix:** O12.7's "We expect": "1.14× to 1.9× slower by scene, most at heavy mesh compute [8E]."
- **Severity:** low.

## Every data line

Of the 75 lines, 71 Match and 4 are Minor drift. None is a Mismatch, Unsupported or Not checkable offline.

| ID | Verdict | Note |
|---|---|---|
| D12.1 | Match | Adreno 830 report §3. |
| D12.2 | Match | The library's name comes from meta.json's libraryName (custom-drivers.md line 447); Turnip zips use libvulkan_freedreno.so. |
| D12.3 | Match | The label follows Turnip 02 §2's [doc]; the basis there is press checks of other units. |
| D12.4 | Match | [other] (an Adreno 840) is right. |
| D12.5 | Match | Marked partly replaced by D7.29. After mid-2026: checked against the sources only. |
| D12.6 | Match | |
| D12.7 | Match | |
| D12.8 | Match | |
| D12.9 | Match | Turnip 01 lines 20 and 51. |
| D12.10 | Match | Mesa's own title, "Prevent indefinite wait times for 0 timeout waits" (custom-drivers.md line 389), is missing: finding 3. |
| D12.11 | Match | |
| D12.12 | Match | Marked partly replaced by D12.66. |
| D12.13 | Match | |
| D12.14 | Match | |
| D12.15 | Match | |
| D12.16 | Match | Marked partly replaced by D12.73. |
| D12.17 | Match | It also supports D12.73 and L12.8, which do not cite it (Coverage 6). |
| D12.18 | Match | |
| D12.19 | Match | custom-drivers.verify.md line 35. |
| D12.20 | Match | |
| D12.21 | Match | |
| D12.22 | Match | [report] is right; the device is unnamed. |
| D12.23 | Minor drift | README line 217: "'was not throttled' was measured with DXVK 2.4.1-gplasync", on an AYANEO Pocket FIT (Adreno 750). So the DXVK clause should be labelled [other], as D15.20 labels it, not [doc], and its condition is missing. |
| D12.24 | Match | |
| D12.25 | Match | Matches Turnip 03 line 46, but drops AIO's LRZ patches; "64 lanes" needs a "partly replaced by D12.74" mark (finding 4). |
| D12.26 | Match | |
| D12.27 | Match | |
| D12.28 | Minor drift | custom-drivers.verify.md line 33: the V38 release's assets include "Turnip_Gen8_V38_Patched.zip". The base and "with mesh shaders" come from Turnip 03 line 24, not the cited §10 (line 227). |
| D12.29 | Match | |
| D12.30 | Match | |
| D12.31 | Match | |
| D12.32 | Match | |
| D12.33 | Match | |
| D12.34 | Minor drift | README line 239: "generic pre-8xx builds: v26.0.0 R8". The research's only v26.0.0 R8 is "Revision 8 + super beta 8xx support" (custom-drivers.md line 426). |
| D12.35 | Match | |
| D12.36 | Match | The source says "approximately 60 FPS in some scenes" and "after approximately two minutes" (emulator-ecosystem.verify.md line 37). |
| D12.37 | Match | |
| D12.38 | Match | |
| D12.39 | Match | |
| D12.40 | Match | |
| D12.41 | Match | |
| D12.42 | Minor drift | TU_DEBUG_FILE is not in Turnip 04 §1 or README §3.5. custom-drivers.md line 451: options already in TU_DEBUG "cannot be changed through the file"; line 526: TU_AUTOTUNE_ALGO's runtime column reads "no". |
| D12.43 | Match | |
| D12.44 | Match | [F7] for another owner's Fold 7 follows the chain's label rule, since the line says whose. |
| D12.45 | Match | |
| D12.46 | Match | Vulkan 05 §7. |
| D12.47 | Match | "min-LOD" means the core feature shaderResourceMinLod; the extension table lists VK_EXT_image_view_min_lod for 891.14, so the line should name the feature. |
| D12.48 | Match | |
| D12.49 | Match | Label as D12.44. |
| D12.50 | Match | Agrees with Android's updatable-driver rules as I know them. |
| D12.51 | Match | |
| D12.52 | Match | D12.17 is an upstream run on a Samsung A830 under Android 16, not a community build, so the line stands. |
| D12.53 | Match | Omits Turnip 05 line 84, item 6 (SnapAlloc in GameNative's own path). |
| D12.54 | Match | |
| D12.55 | Match | |
| D12.56 | Match | |
| D12.57 | Match | |
| D12.58 | Match | [lead] is right. |
| D12.59 | Match | custom-drivers.verify.md lines 193–197. |
| D12.60 | Match | Same file, lines 188–192. |
| D12.61 | Match | Same file, lines 195–197. |
| D12.62 | Match | Same file, lines 198–200. |
| D12.63 | Match | Same file, line 206. |
| D12.64 | Match | Same file, line 210. |
| D12.65 | Match | Same file, line 215, scopes the claim to mesa-tu8, mesa-unified and Patchs2. AIO, R3 and DD-Turnip carry LRZ patches of their own (finding 8). |
| D12.66 | Match | |
| D12.67 | Match | |
| D12.68 | Match | |
| D12.69 | Match | Same file, line 230. |
| D12.70 | Match | kit/watch/projects.json; kit/f7kit/watch.py lines 41–47. |
| D12.71 | Match | f7d3d12probe.c line 387. |
| D12.72 | Match | |
| D12.73 | Match | |
| D12.74 | Match | Same file, lines 247–251. |
| D12.75 | Match | |

## Logic and conclusions

I checked 35 lines: 23 L and 12 C.

**Problems:**
- **C12.3:** the first start on 128-wide waves (finding 1).
- **L12.20:**
  - The Legacy half holds only for DXVK 2.4.1-gplasync.
  - The Enhanced half, "perhaps a gain", is weaker than the mechanism allows (finding 3).
- **L12.7 and C12.6:** "64 lanes" contradicts D12.74 (finding 4). C12.6 also contradicts D12.29 (finding 7).
- **L12.9:** "out by age" (finding 11).
- **L12.10:** B2 tests AIO's own patched LRZ (finding 8).
- **L12.16:** "about 20 %" is the low end of D18.13's range (finding 13).

**Caveats, not errors:**
- **L12.4:** "most likely cheap" holds because DirectX passes go direct (D12.61).
  - The README's tile table (lines 85–97) gives one tile at 1280×720 only for frames of 8–12 bytes per pixel [inferred]; GTA V's G-buffer passes are wider.
  - Any autotune change (O12.5) brings tiled passes, and concurrent binning with them, back.
- **L12.12:** assumes a SnapAlloc fault would show in GameNative. Whether GameNative's presentation (Gamescope by default on Adreno since 1.4.0, README line 281) ever hands Turnip an Android window buffer is open (Turnip 05 line 84). The probe's present test draws flat colours, which most likely cannot show a wrong tile layout [inferred].
- **L12.8:** "Banners' zips are CI-only" is true of the daily zips, but the AIO recipe and the 64-wide patch were run on an Adreno 830 (D12.22, D12.24). The conclusion is unchanged.

**No problem found:**
- L12.1–L12.3, L12.5, L12.6, L12.11, L12.13–L12.15, L12.17–L12.19 and L12.21–L12.23.
- C12.1, C12.2, C12.4, C12.5 and C12.7–C12.12.

## Preparedness: settings, builds, open items

**Settings.**
- **Menu paths:** these match their sources:
  - S12.1 and S12.5: the game's menu › Edit container › Graphics › Graphics Driver Version.
  - S12.2: Settings › Emulation › Driver Manager › Import ZIP from device.
  - S12.8 and S12.11: Edit container › Environment, the TU_DEBUG pick-list of 26 names. It has no nocb, forcecb, a, al or all (custom-drivers.verify.md line 253).
  - S12.13: Use Adrenotools Turnip.
  - S12.14: Developer options.
- **S12.3:** add "subgroups 32 to 64" and AIO's own LRZ patches.
- **S12.6:** for GameNative, the plain DD-Turnip zip is DroidDeck's PC-game build; "DD-Turnip-Emu" is the one for emulators (Turnip 03 line 27). So -Emu belongs with Banana Native and Dolphin.
- **S12.9:** add the TU_DEBUG_FILE limits and the GMEM risk (finding 6).

**Builds.**
- **B12.2:** its cheapest part, one prefix in the probe, should land before O12.1 (finding 5). The rest can wait.
- **B12.4:** built. The watch does not follow faux123, Swap2-Turnip or WinNative, which S12.6 names as fallbacks. That is acceptable while they stay fallbacks.
- **B12.1, B12.3 and B12.5–B12.7:** status and reopen conditions are clear.

**Open items.**

| Item | Method the owner can follow | Prediction and its reason | Does the kit capture it? |
|---|---|---|---|
| O12.1 | Yes: M12.7 §1 and ENHANCED.md step 2, about 2 minutes per driver | Yes, one per driver; for V30 with the switch, "64 if the fork honours it" | No driver identity, no log line, no probe reader (finding 5) |
| O12.2 | Mostly; the warm-up run and the run length are missing (finding 2) | Legacy: yes, but the condition is missing. Enhanced: weak (finding 3). B2: "no basis" | f7 bench per run, compared by hand (L7.27). No GPU clock on this firmware (C11.5), so thermal status is the only control |
| O12.3 | Screenshots of "the same scenes", with no scenes named. Suggest one scene with the game's upscaler on and off: upscalers commonly use wave operations [inferred] | "No basis", yet D12.22 and README line 105 give one: wrong results wherever a shader uses wave operations | Nothing beyond screenshots |
| O12.4 | Blocked as a desk read (finding 12) | "No basis" is fair | Not needed |
| O12.5 | "A path Wine and Android both reach": name the folder, which must exist before the app starts | Could say that profiled may fall back, and warn of GMEM glitches (finding 6) | Nothing |
| O12.6 | Concrete: test 9 (README line 877), setprop, start, then grep logcat | UBWC 5, from the kernel sources | By hand, through logcat |
| O12.7 | Clear: after run A and the flicker A/B | Too narrow (finding 13) | f7 heat log and Banana Native's own lines |
| O12.8 | Clear (M12.13). It duplicates link 10's O10.3 | Sound | Not needed |
| O12.9 | Needs a small Vulkan test that the kit lacks; stated as such | "No basis" is fair | No |
| O12.10 | Clear; it includes the "Driver not found" check | Sound | Partly |
| O12.11 | Mesa tags by `git ls-remote` on a mirror (STATE); GameNative's default checked by hand | Held so far | f7 watch cannot see Mesa (D12.70) |

## Coverage: what the sources hold that the chain lacks

1. **What a zero timeout does on KGSL:** it waits forever (custom-drivers.verify.md line 206). This is Mesa's "indefinite wait" (custom-drivers.md line 389). See finding 3.
2. **Why gen 8 has no 128-wide waves:**
   - Dual-wave dispatch replaces THREAD128 (README line 105; Vulkan 05 line 110).
   - Even where 128 is real, Mesa limits some games to 64 to "work around games assuming desktop GPU 32/64 sizes" (silicon-architecture.verify.md line 91).
   - The chain has the setting and the tests, but not this hardware reason.
3. **Open A8xx issues in Mesa's tracker, the closest to Enhanced's path** (Turnip 05 lines 17–32). None is in the chain, and Enhanced's stop rules could name them.
   - #16970: on an AYANEO Pocket FIT Elite (Adreno 830, Android 16 KGSL), Turnip 27.0-devel with sysmem ran out of memory while compiling shaders for a DirectX game. Open.
   - #16460: GPU hangs in DirectX 12 games under Winlator on the Adreno 840. Open.
4. **Correctness beyond waves:** FauxVkDB's `compute_udiv` check "fails on most Turnip builds" but passes on stock and on faux123's and Qualcomm's custom builds. FauxVkDB also warns that GameNative's wrapper "can hide a missing feature" (README line 246).
5. **DroidDeck #2768's other results** (emulator-ecosystem.verify.md line 37): noubwc "improves visible corruption but does not prevent device loss", and nolrz and nobin "still crashes". This is the only game report of those switches on an Adreno 830 [8E: OnePlus PJZ110].
6. **The TriFold report (D12.17) as evidence:** a Samsung Adreno 830 on Android 16 ran upstream Turnip with ray queries (Turnip 02 line 87). That supports D12.73's "fuse reads on" and tempers L12.8.
7. **SnapAlloc in GameNative's own path** is unmeasured (Turnip 05 line 84), and D12.53 does not list it.
8. **Swap2-Turnip's patch 0003:** in some apps "TU_DEBUG cannot be passed there", because they load the driver before setting the game's environment (custom-drivers.md line 179). For Banana Native, the property route (O12.6) may be the only route.
9. **research/turnip-adreno830/data/freedreno-commits-by-domain.tsv**, which no chain line links. It counts Mesa freedreno commits from 1 Jun to 2 Dec 2026 by e-mail domain:
   - Igalia: 349.
   - Qualcomm: 274 (oss.qualcomm.com 228, qti.qualcomm.com 46).
   - Collabora: 89.

   The rows add up to 889, against the header's 899. So about 31 % of commits come from Qualcomm addresses and 39 % from Igalia's. It supports L12.21's view that A8xx fixes will keep arriving through Mesa main [inferred], and changes no decision.

## Expert review

| Measure | Score (of 5) | Why |
|---|---|---|
| Depth | 4 | Traces V30's binning, LRZ and KGSL wait down to source lines, and the V38, AIO and R3 recipes down to their patches. It lacks the mechanisms behind two of its key data (the KGSL wait, the wave width). |
| Accuracy | 4 | 71 of 75 data lines match, 4 drift slightly, and none is wrong. A few lines contradict newer lines in the same link (finding 4, finding 7). |
| Extensiveness | 4 | Covers loading, upstream, community and Qualcomm builds, Samsung's traps, the switches and Android's driver route. It misses the open tracker issues, `compute_udiv` and the commit-share file. |
| Thoroughness | 4 | Every line is sourced, and there are desk reads and a section on disagreements. Weaker where data becomes a test plan: the warm-up run, the run length and the driver identity. |

**Technical notes** (mine, labelled):
- **Wave width.** On gen 8, dual-wave dispatch replaces THREAD128 [doc]. A shader built for 128 lanes most likely runs as two 64-lane halves, so any subgroup operation sees only half the lanes it expects [inferred]. That fits all 660 tests failing, and it makes 128 a defect rather than a tuning choice.
- **The switch reaches the compiler.** Mesa applies FD_DEV_FEATURES to the same device table that Turnip hands its shader compiler. So the switch most likely changes the compiled wave size too, not just the reported lanes [inferred, from Mesa's code as I know it to mid-2026; V30's fork unchecked]. The probe can read only the reported lanes.
- **The KGSL wait at a 30 fps cap.** There, the cost of a blocking status check is lost overlap between CPU and GPU, not the check itself. So it matters most in CPU-heavy scenes, and GTA V is paced by its main thread (D7.5) [inferred].
- **Half-wave subgroups in AIO and R3.** Making 32-lane subgroups on 64-wide waves is a software layer, and the sources cite no conformance result for it. VKD3D-Proton passes the smaller minimum, 32, to the game, which may then choose different shader paths than on V30 [inferred]. A picture difference between arms A and B can come from that alone.
- **Autotune.** Under DXVK and VKD3D-Proton, Turnip draws every pass direct. Any autotune change brings back tiled passes and concurrent binning, which is where the A830's reported write faults sit.
- **Shader caches.** Turnip's and VKD3D-Proton's pipeline caches depend on the driver build [inferred], so every driver change starts cold. Hence the warm-up run in finding 2.

**Limits of this review.** My own knowledge runs to about mid-2026. These are all past it:
- Mesa 26.1.0 and later;
- the community builds of May–December 2026;
- GameNative 1.4.x;
- the Android 17 loader crash;
- the FauxVkDB figures.

For those, I checked only that the chain matches the repository's sources, not that the sources are right. Everything I could check from my own knowledge agrees with the link:
- adrenotools' per-app loading and the meta.json format;
- Android's updatable-driver rules;
- LRZ, UBWC, GMEM and sysmem;
- the TU_DEBUG names;
- Mesa's lookup of Android properties.

## Fix queue

Link 12 is 57,318 bytes, 26 under its page budget (audit 00). Most of these changes will need a trim elsewhere in the link, for example the settled list under "Where the sources disagree".

| Where | Change | Evidence |
|---|---|---|
| C12.3; STATE Enhanced row and open item 3 | Start on V30 with the switch if its probe reads 64–64 and passes every must line; otherwise start on V30 and take O12.3's pairs in that session | D12.9, D12.22, L12.5; README line 105; Vulkan 05 line 110 |
| O12.2; Turnip 06 lines 47 and 65 | One uncounted warm-up run per new driver, then A, B, A, B, all counted, started by hand, `f7 bench --minutes 21` | 06 lines 47 and 65; cli.py line 883; STATE open item 5 |
| L12.20; O12.2 "We expect" | Cite D15.20. Legacy: "with DXVK 2.4.1-gplasync [other]". Enhanced: a gain most likely in CPU-heavy scenes [inferred] | custom-drivers.verify.md line 206; custom-drivers.md line 389; README line 217 |
| D12.23 | Label the DXVK clause [other] and add its DXVK version | README line 217; D15.20 |
| O12.3 | Comparison arm: V30 with the switch only; name scenes, one with the upscaler on and off | D12.74; custom-drivers.verify.md lines 247–248 |
| D12.25, S12.3, C12.6 | Mark D12.25 partly replaced by D12.74; write "64-wide waves, subgroups 32 to 64" | D12.74 |
| kit/wine/tools/d3d12probe/f7d3d12probe.c line 387 | Add `"ADRENOTOOLS_"` to the prefixes | D12.71; B12.2 |
| O12.1; kit/wine/ENHANCED.md line 45 | After each probe, test 6's logcat check for "Falling back to System driver" | README lines 274 and 846; D16.20 |
| O12.5; S12.9; D12.42 | Add the GMEM risk, profiled on KGSL and the TU_DEBUG_FILE limits; re-cite D12.42 | custom-drivers.md lines 349–353, 379, 451, 526; D12.35 |
| C12.6 | R3 as the named exception to the date; "64-wide waves" | D12.29; D12.74 |
| L12.10; O12.2 "It decides" | "B2 decides LRZ for that AIO build only" | Turnip 03 line 46; custom-drivers.verify.md line 215 |
| D12.28 | "Like V38, plain and Patched; V39's Patched adds mesh shaders"; cite Turnip 03 §1 | custom-drivers.verify.md line 33; Wine and Proton 02 lines 226–227; Turnip 03 line 24 |
| D12.34 | Name K11MCH1's R8 and its beta 8xx support | custom-drivers.md line 426 |
| L12.9; S12.10 | Replace "out by age" with "superseded for the A8xx by 891.x" | custom-drivers.md line 469; D12.44; D12.47 |
| O12.4 | Needs: the Chromebook (download, `sha256sum` or `unzip -v`), as O15.2 does | custom-drivers.verify.md lines 200 and 203 |
| O12.7; L12.16 | "1.14× to 1.9× slower by scene" | D18.13 |
| D12.53 | Add "SnapAlloc in GameNative's own path" | Turnip 05 line 84 |
| New D line, link 12 | Open A8xx issues #16970 and #16460, as context for Enhanced's stop rules | Turnip 05 lines 23 and 30 |
| S12.6 | Plain DD-Turnip for GameNative; -Emu for the emulators | Turnip 03 line 27 |

## Outside my scope

- **Link 15, S15.5** ("not part of the first start") makes the same choice as C12.3 and needs the same fix as finding 1.
- **Link 17, O17.6** ("in Enhanced, if any, a gain from V38's KGSL fix") could be sharpened as in finding 3.
- **Link 10's O10.3** and link 12's O12.8 are the same look inside the pre-release package; keep one.
- **research/turnip-adreno830/04-what-to-use-in-each-app.md line 45** says TU_AUTOTUNE_ALGO's prefer modes are for "Current Mesa main builds only". They came in 26.1.0 (custom-drivers.md line 387), so V30 most likely has them [inferred].
- **research/turnip-adreno830/01-upstream-mesa.md line 12** says Mesa 26.3.1 "has" the KGSL sync fixes. That is true, but they first shipped in 26.3.0 (line 25 of the same file).
- **The commit-share file's header** (899 commits) still disagrees with its rows (889); the gap was never recounted (Turnip README line 35).
