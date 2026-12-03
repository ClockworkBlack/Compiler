# Audit 02: Ocarina's runner and Banana Native (links 3, 18)

Audited on 3 December 2026. Nothing in the repository was changed except this file.

What I read:
- each line's cited sources in the repository;
- the F7 build files in `banana/`;
- the kit: `kit/f7kit/heatlog.py`, `kit/f7kit/doctor.py` and `kit/manifests/oot-switch2.json`;
- the one stored session log, of 1 December, in `research/12-fold7-heat-fix/logs/` ("the stored log" below).

Some lines cite upstream code "read 3 Dec 2026". That code is not in the repository, so I checked those lines against the reports that restate it. "Manifest result N" counts the `results` entries of `oot-switch2.json` from 1.

**Result.**
- **Data lines:** I checked 73 (23 in link 3, 50 in link 18).
  - 64 match.
  - 7 drift slightly: D3.11, D18.1, D18.7, D18.13, D18.15, D18.17 and D18.45.
  - None is wrong or unsupported.
  - 2 rest only on upstream code (D3.21, D3.22).
- **Logic and conclusion lines:** 5 of 63 have a problem, and none of them overturns a decision.
- **Ratings:** depth 4/5, accuracy 4/5, extensiveness 4/5, thoroughness 4/5.
- **The most important finding:** run A cannot start until the warm-up finishes, and that warm-up is the least prepared step in these two links.
  - O18.2 gives it no expected length.
  - S18.12 leaves out build 3's tested steps.
  - The kit cannot tell when the warm-up has finished.
  - Everything needed to fix all three is already in the repository.

## Findings, most important first

### 1. The warm-up before run A has no expected length, no full method and no kit support (high)

**Where:** O18.2, S18.12, C3.7 and B18.4; `kit/f7kit/heatlog.py` lines 221–223.

**Evidence:**
- **O18.2 says "how long: no basis" (chain/18 line 151), but the repository has a basis:**
  - D18.8, from the app's own guide: "On a cold cache Ocarina takes about 2.5–3 minutes to reach play" [doc].
  - The stored log has 3,469 keys on the prewarm list (line 363) and "(1930 pipelines made this run)" at the last save (line 1585) [F7].
  - Report 12/01 line 105 gives the cost at thermal status 4: "199 cache misses took 120.8 s (median 453 ms, longest 6.4 s); never finished" [F7].
  - Objects 03 line 117 gives "about 30–60 ms for a graphics pipeline at full clocks, but 1–4.5 s for a new effect's compute pipeline", and line 134 gives "150–500 ms with the CPU capped at 1 GHz". Both are [8E], from an Odin 3.
  - Objects 01 line 133 shows what a finished warm-up looks like at the next start: "A Galaxy S25 warm start rebuilt 3,634 graphics pipelines from the cache in 1.5 s" [8E].
- **D5.29 expects "several starts", "since the build pauses these compiles at half the memory-map limit".** No record reaches that limit (about 32,765 maps) at the title screen:
  - 10,822 maps when the compiles began (log line 380) [F7];
  - 21,029 (32 %) about 30 s into another 1 Dec session (manifest result 2) [F7];
  - the official app's session passed half only once play began: 33,488, 51 % (manifest result 1) [F7].
- **Four threads are not four compiles at once.** C3.7 says the prewarm runs "on 4 threads here (D18.44)".
  - On 1 Dec it compiled one pipeline at a time. D5.11: "It ran one compile at a time, because under 4,608 MiB was free".
  - F7 patch 0003 sets the number by free memory. Report 12/03 line 89: "under 4,608 MiB available the build compiles one pipeline at a time, each further 512 MiB allows one more, and from 5,632 MiB it runs four".
- **S18.12 and O18.2 leave out build 3's own warm-up steps** (`banana/research/2026-12-02-build3/README.md` lines 877–882):
  - a fresh restart with nothing else open;
  - `DM_VK_PSO_MEM_KEEP_MB=0` for the warm-up run only, which "lets about 4 compiles run at the title screen's roughly 4.4 GB free instead of 1";
  - a stop if free memory falls under about 1.5 GB.
- **They also leave out the on-screen log.** Report 12/03 line 90 turns on the in-game panel's Controls › **Show the log over the game**, which shows the end line on the phone. So O18.2's need, "a computer to read the log", may not hold.
- **Build 3's other stop signal is unsafe.** Line 881 says to stop after "a full minute with no new '(prewarm)' lines". But only the first 200 slow compiles are logged (12/03 line 95; `heatlog.py` line 63), so those lines stop while compiling goes on.
- **The kit cannot see the end.**
  - `heatlog.py` reads only the start line, with the patterns `prewarm: (\d+) pipeline keys` and `on (\d+) background threads`.
  - The end line, `prewarm: N of M pipeline keys in X s …` (D18.44), matches neither pattern.
  - If the end line carries the same `[vk] prewarm:` tag as the start line (likely, not verified), it also resets the reported thread count to 0.

**Fix:**
- **Give O18.2 an expectation [inferred].** Suppose about 1,500 keys are still unmade: 3,469 on the list, 1,930 made on 1 Dec, and how many the 2 Dec session made is unknown. Then one start at the title screen should take:
  - about 0.5–3 minutes with four compiles at once;
  - about 1.5–11 minutes at one at a time;
  - about 25 minutes at one at a time if the cache was lost and all 3,469 keys compile.
  The next start should then end its list within seconds.
- **Fold build 3's steps into S18.12:** the restart, nothing else open, and `DM_VK_PSO_MEM_KEEP_MB=0` for that run only. Make the end line the only finish signal, never a quiet log.
- **Teach `heat log` the end line:** report N of M, the seconds and the keys left out, without overwriting the thread count.
- **B18.4 can begin as the on-screen log** that already exists.

### 2. D18.13's Turnip gap leaves out the newest same-chip reading (medium)

**Where:** D18.13, and the lines that rest on it: L3.20, L18.3 and S18.2.

**Evidence:**
- **Two Turnip readings in Kokiri on the POCO F7 Ultra** [8E] (`research/fps/notes/ocarina-measurements.md` line 59):
  - 21 Nov: "Turnip V39 12.0-12.1";
  - 22 Nov: "Turnip 19.4-20.8 fps (GPU 40.1-40.7 ms)". Table M3 repeats it (line 175).
- **The comparison:** Qualcomm's 891.14 ran 22.7–23.3 fps at 36.7 ms at Link's porch on 21 Nov (mesh note line 44). Against that, the 22 Nov reading puts Turnip about 1.1–1.2× behind, not 1.9×. Neither the view nor the build of the 22 Nov run is stated, so it may have been a lighter spot.
- **An inference labelled as data:** "the gap follows the scene's mesh compute" is the mesh note's own reading (line 176, item 8), not a measurement, yet D18.13 labels it only [8E].
- **The Odin 3 pair** (46 against about 38 ms) ran "under the same settings", but the source does not say which. The stock arm at the same spot on the same day read 30.0 ms (`research/fps/notes/verification/ocarina-banana-state.verify.md` line 23).

**Fix:**
- Add the 22 Nov reading to D18.13, marked "view and build not stated".
- Label the mesh-compute sentence [inferred].
- In L3.20, L18.3 and S18.2, write the range as "about 1.1–2.2×, by scene and Turnip build".
- No decision changes: Turnip loses every pair.

### 3. The chain records 891.x's skipped draws but not the fix reported for them (medium)

**Where:** D18.17; L3.22; C18.1's later 891.14 arm.

**Evidence:**
- **The fix claim.** Report 07 line 217: "The foliage compute `d731a68214175cbc` returned -13 (Qualcomm compiler rejection). Banana's 'two-pass build-host adaptation' now creates it on both, with 145 compute pipelines and no failures **[M]**."
- **It is repeated.** `research/fps/notes/prior-ocarina.md` line 179: "Banana's two-pass adaptation later built all 145 compute pipelines".
- **The fault, as the chain has it.** Objects 03 line 83 and 13/04 line 48 still give "16–49 %" of draws skipped, with no word of the fix.
- **The gap.** No source says which release has the adaptation.

**Fix:**
- Record both statements in D18.17 as a conflict.
- In L3.22, weigh the skip as "reported fixed; release unknown".
- Before the 891.14 arm's frame rate counts, check its log for a refused compute pipeline (a -13 result) and for skipped draws.
- The other reasons against 891.14 in L3.22 stand: no gain shown, two GPU losses, stalls of seconds.

### 4. The licence plan leaves out the packer stage that the F7 build copies as binaries (medium)

**Where:** B18.1, D18.39, L18.16 and C18.6.

**Evidence:**
- **The stage is copied, not built.** `banana/pins.env` lines 11–12: the official APK's "packer libraries (embedded Python, the shader translator, SPIRV-Tools, zbic, Capstone) are reused as the build's 'stage'".
- **What is copied.** `banana/scripts/stage_from_apk.py` lines 24–25 take six libraries and a Python home out of the official APK: `libpython3.14.so`, `libnxpack.so`, `libzbicdec.so`, `libcra.so`, `libdmsh_xlate.so` and `libSPIRV-Tools-shared.so`.
- **What the plan covers.** B18.1 copies only `android/NOTICE.md`, `lsfg/LICENSE.md` and `COPYING`, and study 06's checklist names no part of the stage.
- **Where the inputs come from.** The build fetches the upstream tree and the official APK from upstream's own server (pins.env lines 6 and 14). Upstream's GitHub home has already vanished once (D3.17).
- **What the licences require:**
  - GPLv3 section 1 counts as Corresponding Source "all the source code needed to generate, install, and (for an executable work) run the object code and to modify the work, including scripts to control those activities".
  - Section 6 adds: "Regardless of what server hosts the Corresponding Source, you remain obligated to ensure that it is available".
  - Permissively licensed parts still need their notices when shipped as binaries: Python's licence, Apache-2.0's licence and NOTICE for SPIRV-Tools, and the BSD notice for Capstone.

**Fix:** B18.1's archive should:
- hold the upstream tree at `BASE_COMMIT` itself, not a link to it;
- say that the stage came from the official APK, give that APK's SHA-256 from pins.env, and name upstream's `android/ondevice` scripts as what builds the stage;
- include those scripts' pinned third-party sources, or at least their exact versions.

Then check whether `android/NOTICE.md` names Python, SPIRV-Tools, Capstone and zbic. If it does not, add their licences to `LICENSES/`.

Confidence: medium, because `android/NOTICE.md`'s full text is not in the repository.

### 5. Run A's record will repeat build 4's gaps unless the kit reads more of the log (medium)

**Where:** D18.31, S18.15, B18.3, B18.5, O18.1 and O18.4; `kit/f7kit/heatlog.py` and `kit/f7kit/doctor.py`.

**Evidence:**
- **What build 4's record lacks.** D18.31 lists, among others, "the settings beyond Automatic settings off", "how it ended", "the panel's rate" and "whether build 4 was installed over the earlier F7 build".
- **The log already holds most of it:**
  - line 58 prints every setting ("GPU driver system (recommended), … Hold 60 fps off (default), Frame rate cap 30 (yours), … Keep cave walls (Qualcomm) on (recommended)");
  - line 361 gives the cache read ("66505497 bytes read");
  - lines 423, 549, 1310 and 1375 give the panel's rate.
- **What the kit reads:**
  - `heatlog.py` reads none of those lines; it reads swapchain sizes, the clock floor, compiles, heat and memory.
  - `doctor.py` asks `dumpsys package` only for `versionName` (line 200).
  - No kit command captures O18.4's `dumpsys activity exit-info`.
- **Why the install question matters.** If a CI run signs with a new key, the old F7 app must be uninstalled first (`banana/README.md` line 109). That empties its pipeline cache, so the next session becomes a warm-up without anyone noticing.

**Fix, before run A:**
- **`heat log`:** print the settings line, the driver line, the cache-read line and a summary of the panel's rate. A cache read of "0 bytes read" or "another driver's" marks a warm-up; that is the core of B18.3.
- **The doctor:** for `dev.nxnative.android.f7`, record only whether `firstInstallTime` equals `lastUpdateTime`, never the times themselves. Equal means a fresh install, so the cache started empty. This settles S18.15 without any signer hash.
- **End of session:** add the exit-info command to the steps.

### 6. D3.11's "about 9–10 GB" is Anka Native's figure, applied to the game in general (low)

**Where:** D3.11 and L3.18.

**Evidence:**
- Report 06 line 119, about Anka Native on a 12 GB POCO F8 Pro: "about 10 of the phone's 10.9 GiB in use". Report 07 line 100 files it under "A" (Anka), and prior-ocarina line 145 grades it "[M] (Anka README)".
- D3.11 labels the figure [doc].
- Banana Native's own figures are smaller:
  - a Fold 8 "footprint about 5.6 GB" (ocarina-measurements line 33) [other];
  - the owner's first session ended at 975 MiB resident plus 4,961 MiB in swap (manifest result 1) [F7].

**Fix:** write "Anka Native holds about 9–10 GB on a 12 GB POCO F8 Pro [8E]". L3.18's conclusion still stands on the Galaxy S25 kills.

### 7. D18.15 gives the official app two switches that only the F7 build has (low)

**Evidence:** `banana/README.md` names the source of each:
- line 13: `DM_VK_HOSTMEM_ARENA` is "upstream PR #776 (merged 1 Dec 2026)";
- line 14: `DM_VK_PUSH_AFTER_SET` is "upstream PR #661 (open, not merged yet)".

The log lines D18.15 cites (158–160) are the F7 build's. So the official v0.3.54, which ran the first session of 1 Dec, had neither switch, and so not #776's memory-map arena.

**Fix:** say that those two come from F7 picks.

### 8. D18.1's reason for setting Hokkaido aside is weaker than it reads (low)

**Evidence:**
- Ocarina-measurements line 69: Hokkaido "tests on a Galaxy S25 (12 GB) from 0.6.5" and "embeds Banana Native since 0.7.0".
- `research/13-banana-native/07-alternatives-comparison.md` line 10: "Snapdragon works".
- What Hokkaido lacks is an Ocarina figure on an Adreno 830, not Adreno 830 testing as such.

**Fix:** "no Ocarina figure on an Adreno 830, and it embeds Banana Native itself, so it adds no route".

### 9. D18.7 gives only the low end of the pack size (low)

**Evidence:**
- 13/02 line 20 gives 250–400 MB, for the PC packer's `android-pack`.
- Report 06 lines 91 and 297 give "About 1 GB pack + 2 GB temporary".
- 13/03 line 14 gives "about 1 GB per prepared game".
- Objects 03 line 125 gives about 720 MB for the full shader library [player logs].

**Fix:** give the range, and say which pack each figure describes.

### 10. D18.45's "39 inputs" cites files that do not hold the number (low)

**Evidence:**
- The 39 is in 12/04 line 13: "all 39 pack-key inputs match the official APK".
- `check_pack_fit.py` prints its count only when it runs (line 106).

**Fix:** cite 12/04, or store one CI output.

### 11. D18.40 stops at February's DMCA notice (low)

**Evidence:** report 06 line 405: "Nintendo filed four DMCA notices at GitHub on 6 Nov 2026. One formally targeted a single repository, but GitHub blocked that repository's whole network of forks". The F7 APKs sit on refs of a public GitHub repository.

**Fix:** add the November notices. They are one more reason to keep the source archive in this repository's own releases (finding 4) and to keep game files out.

### 12. The manifest's driver A/B is still a Turnip speed test (low)

**Evidence:**
- `kit/manifests/oot-switch2.json`, the `ab_tests` entry "driver", asks "System driver or Turnip?".
- C3.1, L3.22 and C18.1 make the speed A/B 891.14 or 891.17, and keep Turnip only for faults that Qualcomm's driver alone shows.
- O18.5 notes the mismatch, but the file has not changed.

**Fix:** add an 891.14 arm with finding 3's log check, and relabel the Turnip arm as the fault check.

### 13. D3.19 does not say that the quoted S25 log ran other settings (low)

**Evidence:**
- Ocarina-measurements line 38 (issue #264) lists "DM_FPS_HOLD60=1, DM_VK_VEGETATION=0, DM_VK_OQ_SPLIT_PASS=1, DM_VK_INSTANCE=1, DM_VK_CLASSIC_RP=1, DM_MEM_FILEBACK=1".
- C18.3's set-up keeps Instanced draws and Classic render passes off.

**Fix:** add those settings, so the median of 30 is not read as coming from the owner's set-up.

## Every data line

| ID | Verdict | Note |
|---|---|---|
| D3.1 | Match | 06 §2.2, 07 §2; wiki figures, device not named [other] |
| D3.2 | Match | Replaced by D3.19; the record is accurate |
| D3.3 | Match | 06 §1 and §3.3 |
| D3.4 | Match | 06 §2.2 (Anka on a POCO F8 Pro) |
| D3.5 | Match | 06 §4 |
| D3.6 | Match | 06 line 110; 13/01 §1.2 |
| D3.7 | Match | The gate row shows in patch 0002's context; its reason in 06 and 07 |
| D3.8 | Match | 06 §3.1 [other] |
| D3.9 | Match | 06 §3.1 |
| D3.10 | Match | 06 lines 117–119; 07 line 100 |
| D3.11 | Minor drift | 9–10 GB is Anka's, labelled [doc] (finding 6) |
| D3.12 | Match | Partly replaced by D3.21; the rest stands |
| D3.13 | Match | 06 §3.3 |
| D3.14 | Match | Partly replaced by D7.33; the rest stands |
| D3.15 | Match | Replaced; the record is accurate |
| D3.16 | Match | Partly replaced; the rest stands |
| D3.17 | Match | 06 line 109 counts "at the time of reading"; 13/README line 33 has 2,049 commits on 2 Dec |
| D3.18 | Match | Ocarina-measurements row 01 |
| D3.19 | Match | Rows 08–09, W12-10, L5-12, Q1; #264's settings not given (finding 13) |
| D3.20 | Match | FPS 03 §4; mesh check, claims 21, 24 and 25 |
| D3.21 | Not checkable offline | Upstream code; stored log lines 361 and 363 show a cache and a list per driver |
| D3.22 | Not checkable offline | Upstream code; objects 03 line 17 and D18.20 agree |
| D3.23 | Match | Patch 0002's context: "No Hold 60 fps: fps_steps is not set" |
| D18.1 | Minor drift | Hokkaido is tested on a Galaxy S25 (finding 8) |
| D18.2 | Match | FPS 03 §1; 13/01 §1.1 |
| D18.3 | Match | 13/01 §1.2; Adreno 830 §8.4 |
| D18.4 | Match | Objects 03 §2; study 01, P10 |
| D18.5 | Match | doctor.py lines 15–26 and 50: no `app.gamenative.f7`; list-modes only for `app.gamenative`; "oot" is inside "bluetooth" |
| D18.6 | Match | 13/02 §2.2 |
| D18.7 | Minor drift | Gives only the low end of the pack size (finding 9) |
| D18.8 | Match | 13/04 §4.3; 13/08 §8 |
| D18.9 | Match | Stock-driver check, Q1 and row 73 |
| D18.10 | Match | 13/05 §5.1; study README |
| D18.11 | Match | Study 02 |
| D18.12 | Match | Gate row in patch 0002's context; log line 58, "GPU driver system (recommended)" |
| D18.13 | Minor drift | Leaves out the 22 Nov reading; an inference labelled as data (finding 2) |
| D18.14 | Match | Log lines 155–156 and 1425; mesh note rows 15–16 |
| D18.15 | Minor drift | Two of the three switches are F7 picks (finding 7) |
| D18.16 | Match | 13/03 §3.4 |
| D18.17 | Minor drift | Matches its sources but leaves out report 07's fix (finding 3) |
| D18.18 | Match | 13/04; Turnip 02 |
| D18.19 | Match | Turnip 04 lines 60–65 |
| D18.20 | Match | Objects 03 §1; 12/03 §3; the code lines are upstream |
| D18.21 | Match | Objects 03 line 17; the code lines are upstream |
| D18.22 | Match | 13/04 §4.5 |
| D18.23 | Match | L2-7, L2-9; build 3 README line 337 |
| D18.24 | Match | Log lines 146–147 and 240 |
| D18.25 | Match | 13/02 §2.3; 13/04 §4.2 and §4.5 |
| D18.26 | Match | Objects 03 §1 |
| D18.27 | Match | Log lines 423, 549, 1310, 1375 and 1469–1478 |
| D18.28 | Match | Adreno 830 §4.3 and §5.2 |
| D18.29 | Match | Pacing check, new finding 2; Adreno 830 lines 400 and 488 |
| D18.30 | Match | Vulkan 04 line 125; log lines 171–172 and 177. Not recorded: line 367 moves the ADPF target to 33.33 ms at the cap |
| D18.31 | Match | Manifest result 6; the log is not in the repository |
| D18.32 | Match | Manifest results 5–6; the 200 limit is per kind of pipeline (heatlog.py line 63) |
| D18.33 | Match | banana/README lines 107–109; firmware 04 line 86 |
| D18.34 | Match | Manifest results 2–3 |
| D18.35 | Match | banana/README; check_pack_fit.py lines 10–13 |
| D18.36 | Match | banana/README; pins.env, NDK 28.2 (whether it is still supported: link 10) |
| D18.37 | Match | Study 06 §1 |
| D18.38 | Match | Study 06 line 11 |
| D18.39 | Match | Study 06 §2 and its checklist, as the study reads them (finding 4 adds to it) |
| D18.40 | Match | Study 06 line 47 (13 names); November's notices missing (finding 11) |
| D18.41 | Match | Log lines 163, 183 and 1469–1478; on "the driver reports", see the expert review |
| D18.42 | Match | Manifest result 1 |
| D18.43 | Match | Objects README line 52 |
| D18.44 | Match | Log lines 362 and 365; 12/03 line 91 restates the end line |
| D18.45 | Minor drift | The "39" comes from 12/04 line 13 (finding 10) |
| D18.46 | Match | Patch 0005 lines 38–48; build 3 README lines 335–349 |
| D18.47 | Match | L2-9, L2-10; build 3 README line 60 and "Not doing" |
| D18.48 | Match | Study 06 §1 |
| D18.49 | Match | Workflow lines 195–203 |
| D18.50 | Match | Study README line 26 (corrected 3 Dec); the code is upstream |

## Logic and conclusions

I checked 63 lines: 44 logic lines and 19 conclusions. Five have a problem:

- **L3.18** rests on D3.11's Anka figure for "the game holds about 9–10 GB". Its conclusion still stands on the Galaxy S25 kills in D3.11 and on D5.12 (finding 6).
- **L3.20:** "V39 at about half the speed of Qualcomm's 891.14" comes from one day's porch reading. The next day's Turnip reading was within 1.2× (finding 2). The range "about 1.2× to 2×" still holds, but its top end is thin.
- **L3.22** counts 891.x's 16–49 % skip without the fix that report 07 records (finding 3).
- **L18.3:** "same-chip Turnip runs 1.14–2.2× slower". The newest pair is about 1.1× (finding 2).
- **C3.7:** "on 4 threads here" reads as four compiles at once. On 1 Dec one compile ran at a time (D5.11), and patch 0003 sets that number by free memory (finding 1).

All other lines follow from their grounds, and no status is stronger than its grounds:
- C18.4 and C18.8 say plainly that no figure from a cool start exists.
- C18.5 and C18.6 are marked Open.
- Replaced lines (L3.10, L3.19) name the lines that replaced them.

## Preparedness: settings, builds, open items

**Settings (S18.1–S18.16).**
- The menu paths agree with each other and with their sources: D3.22, D18.20, D18.21, objects 03 line 17, and the manifest's `in_app` strings.
- The states are honest: "unknown" for S18.8 and S18.15, and "untested" wherever nothing has run.
- Problems: S18.12 (finding 1), S18.15 (finding 5), and the ratio in S18.2 (finding 2).

**Builds (B18.1–B18.13).**
- **B18.3 (marking warm-ups) and the small part of B18.5 (doctor fixes):** both are still ideas, but run A's record depends on them, so do them first (finding 5).
- **B18.4 (warm-up progress on screen)** has two cheaper routes:
  - The on-screen log that already exists (12/03 line 90).
  - Upstream's "Compiling shaders" hold, which the F7 build does not have (12/04 line 49: "Not in our build"). The same line says upstream marks it "not yet run on Qualcomm's driver", and that upstream made one seed compile opt-in because it "stalled a cold Qualcomm run".
  - For scale: the official hold waits at most 90 s on Preview and 300 s on upstream's branch, and Stable, the owner's channel, has none (objects 01 line 133).
- **B18.1:** see finding 4.
- **B18.7 and B18.8** are rejected, each with a condition for reopening, as they should be.

**Open items.**

| Item | Prediction, with a reason | A method the owner can follow | Does the kit capture the data? |
|---|---|---|---|
| O18.1 panel rate | Yes, from 1 Dec's readings | Yes: patch 0010's live reading; Developer options › Show refresh rate | No: `heat log` does not summarise the "display refresh" lines |
| O18.2 warm-up | Partly: "several starts", and "how long: no basis" | Partly: no restart, no memory step, no on-screen log (finding 1) | No: the end line is not read |
| O18.3 build 4's log | Yes: floor 0 % in menus, 0–2 overflows | Needs the owner's file | Partly: floor lines yes; mesh-arena, skipped-draw and flip lines no |
| O18.4 how a session ended | Yes: a user exit or a memory kill | Yes: one adb command, right after the session | No command for it (finding 5) |
| O18.5 the A/B tests | Yes | One pair of cool-start runs per test | `f7 ab` judges medians; the driver arm is out of step (finding 12) |
| O18.6 fold and unfold | Partly held | Simple | Not needed |
| O18.7 front-end launch | Yes | `adb shell am start` with each form | The manifest's launch package is not set yet (B18.5) |
| O18.8 lsfg-vk licence | Answered | — | — |

## Coverage: what the sources hold that the chain lacks

**`research/13-banana-native/07-alternatives-comparison.md`** (the chain never links it; 2.5 KB):
- Nothing in it changes links 3 or 18.
- Its Hokkaido row ("Snapdragon works") softens D18.1 (finding 8).
- Peanuts Native, also listed, runs only Switch 1 games.
- Its front-end note (ES-DE, Daijisho or Pegasus "since v0.1.1") is already in O18.7 and D18.50.
- Its GameNative "v0.8.x" is stale, and the file itself says so.

**`research/fps/notes/prior-ocarina.md`** (never linked; a ledger of the 30 Nov reports):
- Row 98 holds the 891.x fix (finding 3).
- Row 74 names Anka as the source of the 9–10 GB (finding 6).
- The rest is covered or superseded:
  - the driver gate's reason (D3.7);
  - game speed and Unlocked frame rate (L3.26, D7.33);
  - Prepare times (D18.7, C3.7);
  - the old pass rule (replaced by link 7's floor test).

**Elsewhere in the repository, not yet in links 3 or 18:**
- The 22 Nov Turnip reading (finding 2).
- The warm-up material (finding 1): the Galaxy S25's 1.5 s warm start, build 3's warm-up steps and the on-screen log.
- The F7 build has no "Compiling shaders" hold (12/04 line 49), so the owner has to wait at the title screen by hand.
- In the stored log, the ADPF target moves to 33.33 ms at the cap (line 367), and frames report their GPU time (line 379). D18.30 could cite both.
- November's DMCA notices (finding 11).
- The packer stage's own licences (finding 4).

## Expert review

**(a) Wrong or outdated claims**
- **O18.2's "no basis" is wrong:** a basis exists (finding 1). High confidence.
- **C3.7's four threads are not four compiles at once.** High confidence.
- **D18.13's 1.9× may be the worst case, not the typical gap** (finding 2). Medium confidence, because the 22 Nov view is unknown.
- **D18.17's skipped draws may already be history** (finding 3). Medium-low confidence, because report 07 names no release.
- **D18.41, and D18.30 through it, say "the driver reports display timing".** On Android, the platform's own Vulkan layer (the swapchain code in AOSP's libvulkan) provides `VK_GOOGLE_display_timing`. It turns it on when SurfaceFlinger supports present timestamps, whatever the GPU driver. So Turnip in Banana Native would get the same pacing tool. This comes from general knowledge of AOSP, not from a source in the repository. Medium-high confidence.
- **Beyond what I can check:** anything after mid-2026. That includes:
  - the hand-over of 30 Nov, the new key and its release date;
  - the PR numbers and merges;
  - both DMCA waves;
  - lsfg-vk's licence change of 27 Aug 2026;
  - Android 17's present timing.
- **What I can check agrees with the chain:**
  - GPLv3's wording (D18.39: no signing key has to be disclosed);
  - Android's limit on `install -d` (D18.33);
  - `cmd game` needing the game category (D18.29).

**(b) Missing considerations**
- **Free memory, not the thread count, sets the warm-up's speed.** A fresh restart is the cheapest gain, worth up to four times the speed (finding 1).
- **Nothing notices whether an F7 install kept its cache** (finding 5). A new CI key silently turns the next session into a warm-up.
- **The official app's cache could seed the F7 build's.** Build 3 README lines 871–875 describe this, with the stamp file that must travel with the cache. The chain does not record the option; it is not needed if the F7 warm-up finishes.
- **The Corresponding Source has to outlive upstream's server** (finding 4).

**(c) Ratings**
- **Depth 4/5.**
  - The chain reads code and logs line by line where it matters:
    - the cache tied to the driver's header (D3.21);
    - the clock floor on this kernel (D18.24, D18.46, D18.47);
    - presentation (D18.41);
    - whole-pipeline compiles on the stock driver (L18.18).
  - Not 5: O18.2 and D18.13 rest on less than the data allow.
- **Accuracy 4/5.** 64 of 73 data lines match, and none is wrong. The seven drifts include one unrecorded conflict (D18.17) and a mix-up between the F7 build and the official app (D18.15).
- **Extensiveness 4/5.**
  - Covered: the hand-over, signing, the licence, the settings map, the driver gate, presentation, the warm-up and front-end launch (D18.2–D18.50).
  - Missing: the 22 Nov reading, the 891.x fix, November's notices, the packer stage's licences, build 3's warm-up steps.
- **Thoroughness 4/5.**
  - Every line cites a file and a section.
  - Replaced lines keep their history (D3.2, D3.12, D18.30, D18.47).
  - But the open items that run A depends on have no support in the kit (O18.2, O18.4, S18.15, B18.3).

## Fix queue

| Where | Change | Evidence |
|---|---|---|
| chain/18 O18.2 | Add an expected length: about 0.5–3 min at four compiles at once, 1.5–11 min at one at a time, about 25 min if the cache was lost. Finish signal: the end line only. Needs: the phone, through the on-screen log | 12/01 line 105; log lines 363, 380, 1585; objects 03 lines 117, 134; objects 01 line 133; 12/03 lines 90, 95 |
| chain/18 S18.12 | Add the restart, nothing else open, `DM_VK_PSO_MEM_KEEP_MB=0` for the warm-up run only, and a stop if memory runs short | Build 3 README lines 877–882; 12/03 line 89 |
| chain/03 C3.7 | Write "on 4 threads, one compile at a time under 4,608 MiB free" | D5.11; 12/03 line 89 |
| kit/f7kit/heatlog.py | Read the prewarm end line (N of M, seconds, left out) without zeroing the thread count. Print the settings, driver and cache-read lines and a summary of the panel's rate | heatlog.py lines 221–223; log lines 58, 361, 423, 1375 |
| kit/f7kit/doctor.py | For the F7 package, record only whether `firstInstallTime` equals `lastUpdateTime`; also B18.5's fixes | doctor.py lines 26, 50, 200; S18.15 |
| kit, end of session | Capture `dumpsys activity exit-info dev.nxnative.android.f7` | O18.4 |
| chain/18 D18.13, L18.3, S18.2; chain/03 L3.20 | Add the 22 Nov reading; label the mesh sentence [inferred]; give the range as about 1.1–2.2× | Ocarina-measurements lines 59, 175; mesh note lines 44, 176 |
| chain/18 D18.17; chain/03 L3.22 | Record report 07's fix as a conflict; check the 891.14 arm's log for a -13 refusal and for skipped draws | 07 line 217; prior-ocarina line 179; objects 03 line 83 |
| chain/18 B18.1, D18.39 | The archive holds the upstream tree itself, says where the stage came from and how it is built, and has the pinned sources or their versions; licences for Python, SPIRV-Tools, Capstone and zbic | pins.env lines 6, 11–15; stage_from_apk.py lines 24–25; GPLv3 §1 and §6 |
| chain/03 D3.11, L3.18 | Name Anka and the POCO F8 Pro, label [8E], add Banana Native's own figures | 06 line 119; 07 line 100; ocarina-measurements line 33 |
| chain/18 D18.15 | Mark `DM_VK_HOSTMEM_ARENA` and `DM_VK_PUSH_AFTER_SET` as F7 picks | banana/README lines 13–14 |
| chain/18 D18.1 | Reword the Hokkaido reason | Ocarina-measurements line 69; 13/07 line 10 |
| chain/18 D18.7 | Give the pack-size range and say which pack each figure is | 13/02 line 20; 06 lines 91, 297; objects 03 line 125 |
| chain/18 D18.45 | Cite 12/04 for the 39 | 12/04 line 13 |
| chain/18 D18.40 | Add the notices of 6 Nov 2026 | 06 line 405 |
| chain/18 D18.41 (D18.30) | Write "Android's Vulkan layer offers display timing", not "the driver reports" it | Expert review (a), from general knowledge |
| chain/18 D18.30 | Cite log lines 367 (ADPF target 33.33 ms at the cap) and 379 | The stored log |
| kit/manifests/oot-switch2.json | Driver A/B: add an 891.14 arm for speed; relabel Turnip as the fault check | C18.1; O18.5 |
| chain/03 D3.19 | Note the #264 log's settings | Ocarina-measurements line 38 |

## Outside my scope

- D5.29 (link 5) expects "several starts" because the compiles pause at half the memory-map limit. No record reaches that limit at the title screen (log line 380; manifest results 1–2).
- D6.27 (link 6) calls `d4f981c9` a bounded wait. It is PR #659, which saves the cache after slow background pipelines (`banana/README.md` line 16; `banana/research/2026-12-02-build3/dossiers.json` line 2889). D6.22 describes the behaviour correctly.
- D18.36 and B18.10 rest on link 10's claims about NDK versions (that r28c is unsupported, and r30's version number), which I did not check.
- S18.2's Mesa route (`debug.mesa.tu.debug` without root) is link 12's open item O12.6.
- B18.12 (cache packs for DXVK, VKD3D and FEX) is a GameNative build filed in the Banana Native link; it belongs with links 16 and 17.
- `heat log` reads no mesh-arena, skipped-draw or flip lines, which link 6's flicker A/B (O9.3) needs.
- Report 06 line 165 says "About 9–10 GB resident on a 12 GB device" without saying the figure is Anka Native's; the report itself could name it.
