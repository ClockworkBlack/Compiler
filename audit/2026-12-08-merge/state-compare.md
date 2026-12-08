# STATE compared, fact by fact: the merge of 8 December 2026

## The result

The merged `research/STATE.md` is this tree's page (BASE, `40ab3525`) with every fact the other lineage (OURS, `c7e9806c`) had that BASE lacked or had older. **BASE was newer on most facts**: it holds the phone's adb reads of 5 Dec, run A2 (5 Dec), the owner's decisions of 8 Dec (both hand-overs public, the pointer route for the source) and the testing guide, so OURS' statements on those were stale and were not taken. **OURS added 29 facts BASE lacked**, mostly from the expert and research notes it folded on 8 Dec: Turnip V30's fork is archived, so V30 never gets its fixes; no driver here is a Vulkan 1.4 one; keep DXVK 2.4.1-gplasync on Qualcomm's driver; the DXVK ladder changes one thing a step; FEX's Intermediate preset also turns on reduced x87 precision; Use FEX code caches stays off; 120 GameNative sessions of Enhanced on other people's Fold 7s; Dolphin's warm-up and the game's own rate before NFL Street's target; Android's sideloading rules; menu paths for the Banana Native backup. **Four real disagreements**, each settled by the newer evidence: what moves Samsung's CPU caps (BASE: run E's caps by status), the start mark (BASE: 0.55, from run A2 of 5 Dec), whether patch 0001 can go to Wine (BASE: Wine refuses LLM-written code) and the DXVK ladder (OURS: one change a step, from the 3 Dec audit's fix of 8 Dec).

To make room (BASE's page was 31,418 bytes of 32,768), the long phone and GPU reads moved word for word to a new topic page, [research/STATE.phone.md](../../research/STATE.phone.md), and other moved detail to [STATE.open-items.md](../../research/STATE.open-items.md), [STATE.fixes.md](../../research/STATE.fixes.md) and [STATE.history.md](../../research/STATE.history.md); STATE.md is now 30,693 bytes. BASE's "Last updated" paragraph (resume 28) moved to the top of STATE.history.md. STALE-FIXED.md has a new table for this merge (20 rows) and OURS' five tables of 8 Dec; README's corrections log has 19 of OURS' 22 new rows (three dropped, below).

OURS' new chain lines (`ours-new-ids.txt`) stand in the pages as placeholders for the orchestrator to map, except those the links 13/14/19 port had already mapped when this was written, which are cited by their merged IDs: the DXVK ladder C14.12, L14.80–L14.83; Dolphin's orientation L19.72; Dolphin's checks C19.10; NFL Street's own rate O19.28 (`map-links-13-14-19.tsv`). Every other ID cited is BASE's or existed at `95fce4bb`.

## Fact by fact

"Newer" is by the date of the evidence, not of the commit. "BASE" = this tree; "OURS" = `c7e9806c`.

| Fact | OURS says (evidence date) | BASE says (evidence date) | Kept | Why |
|---|---|---|---|---|
| Last updated | 8 Dec: OURS' fold-in (step 5) | 8 Dec: resume 28 | New line: the merge | BASE's line moved to STATE.history.md |
| Cooler | Ran once, run E, magnetic sheet, Intelligent (4 Dec) | Same, plus own 40 W charger, camera-side back (4 Dec) | BASE | Same fact, BASE fuller |
| When to update the firmware | Wait until v1.4.2 (7 Dec), which has #2520, is reported run with custom drivers on Android 17 (D16.52, 7 Dec) | "a GameNative release (not prerelease) with PR #2520" (before 7 Dec) | Both: BASE's text naming v1.4.2 | OURS names the release (7 Dec), newer |
| Bootloader binary to 14 | Dropped | Kept | BASE | Nothing overturned it |
| Firmware facts (vendor API, lock, GLES, driver packages, CPU features) | "Not yet read on this phone" (report 13) | Read on the phone, 5 Dec | BASE (moved in full to STATE.phone.md) | Phone's own reads, newer |
| V30's missing fixes | Also the lost-wait, rollover and 1 GiB fixes; fork archived by 4 Dec; 1.4.2 keeps V30; no present timing in GameNative's list (L12.24–L12.26, L15.21, L15.23, D12.76; 4–8 Dec) | Zero-timeout and LRZ fixes only | OURS added | BASE lacked them |
| Vulkan 1.4 coverage | 14 of 16 promoted extensions (One UI 9); no A830 driver is 1.4; plan on 1.3 (L11.36, L11.37; 8 Dec) | "most 1.4 features" | OURS | More exact, newer read |
| DXVK on Qualcomm's driver | Keep 2.4.1-gplasync; `maxDeviceMemory` changes only the description (L14.24, D14.58, L14.26; 8 Dec) | Not stated | OURS added (detail on STATE.phone.md) | BASE lacked it |
| Sideloading rules | Verification from 30 Sep 2026, global 2027, adb exempt (D4.42) | Not stated | OURS added | BASE lacked it |
| GPU clock over adb | Only from Banana Native's lines; caps read as levels (3 Dec) | Clock, cap, busy share, temperature read over adb (5 Dec) | BASE | Phone's reads of 5 Dec, newer |
| Phantom-process limit | "Still on" (2 Dec doctor) | Unread: the doctor read only the global setting (L17.16, O17.12) | BASE | BASE found the 2 Dec read cannot show it |
| Kernel 6.6.57, 4 KB pages | Read 3 Dec | Read 3 and 5 Dec | BASE | Same, BASE newer |
| Map limit 65,530 | Assumed (D10.68) | Inferred (D10.118) | BASE | Same fact |
| Heat table, headroom formula | 3–4 Dec | 3 Dec, again 5 Dec | BASE | Same, BASE re-read |
| What moves Samsung's CPU caps | The skin: top clocks below 0.73, 1,996 / 1,958 a warm skin's step near 0.80 (L5.29, C5.17; 4 Dec) | The app's load as well as heat [inferred]: run E had the top pair at status 2 (headroom 0.89) and 2,400 / 2,438 at status 0 (0.77); what moves them is open (D5.105, L5.37, C5.14, O9.21) | BASE | **Conflict.** Same runs; BASE's per-status medians of run E contradict a skin-only rule. OURS' L5.29 and C5.17 should be marked by the link-5 agent |
| Rest reading | 15 min unplugged, screen off: 0.47, 29.1 °C (D5.63; 4 Dec) | Not in STATE (rested values open, O9.15) | OURS added | BASE lacked it; fully rested still open on both |
| A cap is not the clock | 2,745 MHz under a 3,532 cap at the porch (D10.61; 4 Dec) | Not in STATE | OURS added | BASE lacked it |
| RAM Plus write-back | Unread; next `backing_dev` | Writes back: `loop50`, about 8.4 GiB (5 Dec) | BASE | Phone's read, newer |
| ntsync, refresh rate unread | Unread | Unread, with the kernel-source reason | BASE | Same, BASE fuller |
| Export last run metrics | Records refresh, thermal, charging, battery (D16.26) | Same | BASE | Same fact |
| 128-wide waves | Pairs of 64-wide waves that can diverge (L12.33; 8 Dec) | Third-party test, [8E: AYANEO Pocket FIT Elite] | Both | OURS adds the mechanism, BASE the device label |
| One UI 9's six presentation extensions | A bullet of its own | Folded into C11.2 | BASE | Same fact |
| Samsung's kernel source | Fold 7's own unread; revision 2 [inferred]; cooling device at overcurrent | Fold 7's SM-F966U package read (mirror); `gpu_model` reads Adreno830v2 (5 Dec); cooling device at 10 % charge | BASE | Phone's read of 5 Dec; BASE's checked correction |
| Legacy: blocked by | "The account, not by code" | "Most likely the account; the Steam session is not ruled out" (L8.20, L8.21 of BASE) | BASE | BASE's later analysis (the exam of 5 Dec) |
| Legacy: route C | Stopped at steamwebhelper (D8.50) | Same (D8.51) | BASE | Same fact |
| Legacy: route B | Patch 0005 rebuilt on 1.4.2 (O8.2) | Patch 0005; Steam Type Normal by hand (L16.28) | Both | Complementary |
| Legacy: routes test only a start | Routes C and B test a start and, with `steam-cdkey`, a key | Not stated | OURS added | Clarifies what a pass shows |
| Enhanced: GameNative never started it | Other owners' Fold 7s: 120 sessions, median 59, Works, no gameplay shown (L8.21; to 6 Dec) | "Never started" (D8.48) | Both: never on this phone, on others' it has | OURS' telemetry newer |
| Enhanced: driver eligibility, maxStorageBufferRange, D15.50 | Not stated | Stated | BASE (moved to STATE.open-items.md, item 3) | BASE newer |
| Ocarina: warm-up | Finished on this install, 3 Dec (D18.51) | Let it finish before each run (D18.44) | Both | Compatible; a new driver build empties the cache (D3.21) |
| Ocarina: runs A, E | 22 / 12 fps; house 29–30 cooled; encoder 60 ms vs 50 ms (C5.19) | 21.9 / 12.2; house 29–30; host's frame and 1,820 pass calls set the porch | BASE, plus OURS' 60 ms figure | Same runs; OURS' encoder figure adds the margin |
| Ocarina: run A2 | Not known | 5 Dec, status 2 at 50 s, 21.3 / 11.6 | BASE | Phone's run of 5 Dec, newer |
| Ocarina: run C settings | Shadow range Medium | Shadow range Short (Medium changes nothing); an arm with Keep cave walls off | BASE | BASE's checked correction |
| Ocarina: start mark | 0.70 and 35 °C "cool enough" (C5.14 OURS; 4 Dec) | 0.70 is no cool start; 0.55 (C5.29; run A2, 5 Dec) | BASE | **Conflict**, settled by run A2 (5 Dec) |
| NFL Street: Dolphin warm-up, own rate, Turnip log, orientation | Stated (O19.8, C19.10, L19.26, C19.4; 8 Dec) | Only 2609b's hang fix (D19.389) | Both | OURS from the Dolphin notes; BASE's hang fix kept |
| F7 Wine: FEX file form; SMCCHECKS | "1" and "0", the form FEX reads; `full` keeps the faults (D13.70, D13.68; 8 Dec) | Not stated | OURS added | BASE lacked it |
| #142's gain | +35 % dropped | +29 to +47 %, one hot run per arm | BASE | Checked figure |
| GameNative F7 APKs | Three APKs; 0004's Show CD key timed out; do not test (#2562); all six apply to v1.4.2 | Only 0004 has run; do not sign for route B; rebase on master or v1.4.2 | Both | Compatible; OURS adds the v1.4.2 apply check (7 Dec) and CI-key signing |
| Banana Native F7 builds | Build 4 ran run A | Build 5 built, `47cfc84` (8 Dec); runs A, E, A2 on build 4 | BASE | Newer |
| Licence: where the source goes | In this repository's own release, the upstream tree itself | The owner's pointer route of 8 Dec | BASE | The owner's decision; OURS' packer-stage fact is in BASE's ITEM11 (D18.82) |
| Kit tests | 224 (24 chain) | 403 (59 chain) | BASE | Newer |
| Source pool | Expert-gap sources, page history (8 Dec) | Not in STATE | OURS added (STATE.fixes.md) | BASE lacked it |
| GTA V cold uncapped reading | From Export last run metrics with `f7 report FILE`, not `f7 bench` (L7.38) | Not stated | OURS added | BASE lacked it |
| FEX Intermediate preset | Also reduced x87 precision (D17.50, L17.16) | TSO and Multiblock only | OURS added | Newer read of the presets |
| NFL Street target | Read the game's own rate first (O19.8) | No basis yet | Both | OURS adds the step |
| A/B size | About 9 pairs for 2 fps (L7.34, C7.11) | Four an arm or six pairs | Both | OURS adds the power figure |
| Open item 1 | Perfetto trace, battery counters, map-limit probe | Rested values, one-sitting script, GPU files twice, Vulkan report | Both | BASE's O9.21 already holds the Perfetto trace |
| Open item 3: FEX code caches | Off until a baseline (L17.15) | Not stated | OURS added | BASE lacked it |
| Open item 3: DXVK ladder | One change a step; bisect with tilerMode off first (C14.4, L14.15 of OURS, merged as C14.12, L14.80, L14.82; 8 Dec) | 2.7.1-1, 3.1.1, 3.2; repeat on the Banners-AIO if 2.7.1-1 loses | Both, OURS' order | **Conflict.** OURS applies the 3 Dec audit's fix (8 Dec): BASE's step 2.7.1-1 → 3.1.1 changes two things |
| Open item 4: patch 0001 | Can go in during the code freeze (L13.10) | Cannot go: Wine refuses LLM-written code (D13.256–D13.258; 4–5 Dec) | BASE, plus OURS' rc1 and 11.0-3 still have the bug | **Conflict.** BASE's policy read blocks it outright; OURS' L13.10 was not ported (links 13/14/19 port), and its text is not carried into any STATE page |
| Open item 5: floor gaps | Gaps 2–9 open or partly | Closed or partly closed (6 and 8 Dec) | BASE, plus OURS' FEX_PROFILESTATS lead | Newer kit |
| Open item 6: lean Wine | A third run with `WINE_F7_FEX_EXACT`; `Launcher.exe.json` | 11.0-3 for anti-cheat only | Both | Complementary |
| Open item 8: heat measured | Run E about 8 W; cooler +7.0 fps not yet its effect; not 1/f (C5.20, C5.21, C11.13) | Cool-down after A and A2; 48.6 ms | Both | Complementary |
| Open item 9: backup paths | Saves › Back up saves; Storage › Export pack… (C18.5) | No paths | OURS added | Owner rule: exact menu paths |
| Open item 10 | A lead | Closed 5 Dec: a shell | BASE | Phone's read |
| Open item 12 | Release APK only, record SHA-256, upstream_ref `5e5103b…`, decide uploads before the baseline | Release holds #2562; F7 app on master `41de9fd` | Both | Compatible |
| Open item 13: test 6 | First start of 1.4.2 or an F7 APK on it | F7 APK's first start | OURS' wording | Covers both |
| Housekeeping: exam, branches, privacy | 16 / 52; 4 Dec branches | Third sitting 8 Dec; merges 5–6 Dec | BASE (branches and privacy detail moved to STATE.history.md) | Newer |
| Owner's testing guide | Not in OURS | `handoff/2026-12-08-fold/OWNER-TESTING-GUIDE.md` (8 Dec) | BASE, now linked from Housekeeping | Kept per the brief |

## The corrections log and STALE-FIXED

- **README corrections log:** 19 of OURS' 22 new rows added, IDs placeholdered. Dropped: "Samsung holds Banana Native's CPU near 2.0 GHz" (BASE's row on the same assumption rests on run E's caps by status, which OURS' reading does not explain); "an F7 APK on `c1dc119`'s archives loads V30" and "`FEX_SMCCHECKS=full` avoids the faults" (BASE has rows for both). The Corresponding Source row's current position now names the owner's pointer route.
- **STALE-FIXED.md:** a new top table, "the merge of the two lineages (STATE)", with 20 rows (16 where OURS' STATE was stale, 4 where BASE's was); then OURS' five tables of 8 Dec, retitled as the other lineage's. OURS' "Privacy" section was not copied: BASE keeps the same list in `audit/2026-12-05`, "Privacy".

## Missing sources

None of the links on the STATE pages, STALE-FIXED.md's new tables or this page is broken on the working tree at the time of writing. OURS' rows cite chain IDs and report paths as text; the chain agents check those.
