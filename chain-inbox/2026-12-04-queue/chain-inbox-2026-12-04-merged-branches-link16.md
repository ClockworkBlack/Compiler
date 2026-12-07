# chain-inbox/2026-12-04-merged-branches, link 16: facts from the branches merged on 4 December

> **Slice:** `chain-inbox-2026-12-04-merged-branches-link16` · **Prefix:** `QB` · **Sections:** 1 · **Prepared:** 4 Dec 2026 · **Checked at the source:** 9 of 11 data lines (as staged: 13 of 15) (repo)

> **Folded into the chain on 6 Dec 2026:** Nothing new: every line is held by link 21 or 20 (QBD1 and QBD2 by D16.53, D8.50, QBD3 D8.51, QBD4 D16.59, QBD5 and QBD6 D10.135, QBD7 D18.99, QBD8 D18.86, D18.87, QBD9 D20.75, QBD10 D10.136, QBD11 D4.44, QBD12 and QBD13 D11.90 with L10.37, QBD14 D5.198, QBD15 D20.76 and D7.54; QBL1 to QBL3 by L8.20, O8.7, C8.6, L18.26; QBO1 to QBO4 by O8.6, O8.8, O10.16, O20.22). The section is cited from M25.1.

The merged-branches page's thirteen facts, each re-read in the repository file it names. The most important: GameNative F7 patch 0004 has now run on the phone and got no answer from Steam (`CancellationException`), so D16.34 and B8.2's "never run" are stale; and report 13's claim that the kit's "adb cannot read the GPU clock" came only from a test fixture is contradicted by the 3 Dec doctor reading of `gpuclk` Permission denied on the phone (QAD4 of the runs slice), while it is right that the cap files were never written down until then. Every line here also changes STATE.md, which the folding session must update.

## Sections read

| Section | Source | Staged as | Already in the chain |
|---|---|---|---|
| Data | [chain-inbox/merged-branches](../../chain-inbox/2026-12-04-merged-branches/README.md), "Data" | QBD1–QBD15 | D16.34, D8.46, B8.2 (0004 as code, never run); C8.6 (route C untested); D11.12 (gpuclk refused) |

## Data

| ID | Data | Label | Checked | Source | Belongs to |
|---|---|---|---|---|---|
| QBD2 | In JavaSteam, a `CancellationException` from `SteamApps.getLegacyGameKey` is a job that Steam did not answer within 10 s, or one pending when the connection dropped (`AsyncJobSingle.setFailed` cancels it on timeout, and a disconnect cancels every pending job); a refusal from Steam would read `Fail`. So 0004's first run says nothing about the key | [doc] | report | [chain-inbox/merged-branches](../../chain-inbox/2026-12-04-merged-branches/README.md), "Data"; `kit/gamenative/README.md` (JavaSteam is not in the pinned trees) | link 8: refines D8.46 and B8.2's expected *Steam answered Fail*; the dialog has no message for a timeout |
| QBD4 | GameNative F7 APK `GameNative-F7-c0115b2` was built on 3 Dec (workflow run 47146998748): patches 0001–0004 and 0006 on GameNative `c1dc119`, not 0005; package `app.gamenative.f7`, target SDK 36, 168 MB, on `refs/builds/gamenative-f7`; not signed and not run on the phone | [doc] | repo | [chain-inbox/merged-branches](../../chain-inbox/2026-12-04-merged-branches/README.md), "Data"; `kit/gamenative/README.md`, "Build" | link 16: a new B line state; STATE's "GameNative F7 patches" names only the 2 Dec APK |
| QBD5 | The per-process memory-map limit on the Fold 7 is 65,530 by inference, not read: Banana Native's log shows `/proc/sys/vm/max_map_count could not be read (open, errno 13): 65530, the kernel's default, assumed` | [inferred] | repo | [chain-inbox/merged-branches](../../chain-inbox/2026-12-04-merged-branches/README.md), "Data"; `research/memory-maps/02-the-fold-7-limit.md`, section 1 | link 10, link 18: every "of 65530" in a Banana Native log is the app's assumption |
| QBD7 | Banana Native's memory-map arena (upstream #776) works on the Fold 7: the 1 Dec test build `775548b` held 2,236 arena blocks at 95 s and refused none, about 4,500 maps saved; the process had 31,063 real maps (47.4 %) | [F7] | repo | [chain-inbox/merged-branches](../../chain-inbox/2026-12-04-merged-branches/README.md), "Data"; `research/memory-maps/03-the-fold-7-map-budget.md` (table row at log line 1488) | link 18: #776 in build 3 has phone evidence |
| QBD9 | Kit: `f7 maps log` reads a Banana Native log's map counts without the lines that are not maps; `f7 maps limit --probe f7-maplimit` (`kit/tools/maplimit/maplimit.c`) measures the real limit without root; the probe has not run on the phone | [doc] | repo | [chain-inbox/merged-branches](../../chain-inbox/2026-12-04-merged-branches/README.md), "Data"; `kit/f7kit/maps.py`, `kit/tools/maplimit/` | link 10: the way to close QBO3 |
| QBD10 | Samsung's firmware server lists build `F966U1UESECZK2` (Android 17) for the SM-F966U1 (USC and XAA), read 3 Dec | [vendor] | repo | [chain-inbox/merged-branches](../../chain-inbox/2026-12-04-merged-branches/README.md), "Data"; `research/pool/data/events.json` (event `fw:sm-f966u1:USC:…`) | link 10: the one-way update the owner holds off (D10.4, C10.1) |
| QBD11 | The source pool (`kit/pool`, digest `research/pool/DIGEST.md`) re-reads every cited project, pull request, page and feed and commits what changed; its daily run stays off until the repository variable `POOL_ENABLED` is `true`, and GitHub runs scheduled workflows only from the default branch | [doc] | repo | [chain-inbox/merged-branches](../../chain-inbox/2026-12-04-merged-branches/README.md), "Data"; `research/pool/README.md` | link 16 (housekeeping): an owner step |
| QBD12 | Report 13 (4 Dec) says whether adb can read the GPU clock or its cap "has never been tested" and that the kit's "not readable" line comes from a test fixture (`kit/tests/test_tools.py` line 138 holds that fixture). The 3 Dec doctor run on the phone did read `gpuclk` Permission denied and `max_pwrlevel` / `thermal_pwrlevel` readable (QAD4, from the owner's bundle, not stored) | [doc] | repo | [chain-inbox/merged-branches](../../chain-inbox/2026-12-04-merged-branches/README.md), "Data"; `research/13-measurement-gaps/README.md`, section 1 item 2; `kit/f7kit/doctor.py` line 48 | link 11: report 13 is wrong on the clock, right that the cap files were unwritten until 3 Dec; C11.5 should say the clock is refused and the power levels are readable |
| QBD13 | Report 13: Perfetto's `power/gpu_frequency` event is opened to adb on Android 16 retail builds and Qualcomm's driver (Galaxy S25+ kernel source, not the Fold 7's) emits it at every clock change; whether it exists on the Fold 7's kernel, and whether the phone reports measured energy, are unread | [doc] | repo | [chain-inbox/merged-branches](../../chain-inbox/2026-12-04-merged-branches/README.md), "Data"; `research/13-measurement-gaps/README.md`, section 1 item 1 | link 11: O11.2, O11.3; the only app-independent GPU clock for GameNative and Dolphin |
| QBD14 | Report 13: report 12's "about 20 fps at full clock" is a lead, not a result: the 160 MHz windows read 210–305 ms and the 222 MHz windows 209–346 ms a frame, so the outer bound at 1,200 MHz is 28–64 ms (16–36 fps), 38–47 ms if the clock label lags a window; its 13 edits to reports 12, FPS 02 and FPS 07 are listed in `MERGE.md` section 3, not applied | [inferred] | repo | [chain-inbox/merged-branches](../../chain-inbox/2026-12-04-merged-branches/README.md), "Data"; `research/13-measurement-gaps/README.md`, section 1 item 4; `MERGE.md` section 3 | link 5: D5.5 and L11.3 rest on it; run E's cool porch (QAD31, 48.6 ms at 1,200 MHz) now measures the dense case directly |
| QBD15 | Report 13 for the kit: add a Wilson interval and a late-event count to `floor_test()`; drop the 1 % low from `compare()` and `repeatability()` under a cap; print no winner below four runs per arm (three per arm cannot reach p < 0.10) | [doc] | report | [chain-inbox/merged-branches](../../chain-inbox/2026-12-04-merged-branches/README.md), "Data"; `research/13-measurement-gaps/README.md`, section 1 items 5–6 | link 7: C7.6 and STATE open item 5; not yet in `kit/f7kit/stats.py` |

## Logic

| ID | What follows | From | Belongs to |
|---|---|---|---|
| QBL1 | Show CD key cannot yet tell whether Steam holds a Legacy key: the request timed out rather than failed. Until a logged rerun gets `Fail` or a key, D8.10 (`steam-cdkey`'s `Fail`) is the only answer from Steam | QBD1, QBD2, D8.10 | link 8: B8.2's proof is still open |
| QBL2 | Route C moves the GTA V Legacy blocker from the client version to Valve's web helper on this Wine: the update is not the fault | QBD3, C8.6 | link 8 |
| QBL3 | The GPU clock over adb is refused but the KGSL power levels are not; with Perfetto's event untested, a GameNative or Dolphin run still has no logged GPU clock | QBD12, QBD13, QAD4, C11.5 | link 11: C11.5 needs rewording, not withdrawal |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| QBO1 | Why Steam did not answer Show CD key | The same tap with `adb logcat \| grep -i -E "CD key\|LegacyGameKey\|AsyncJob\|logged"` running | phone, adb | whether 0004 can ever show a key (QBL1, B8.2) |
| QBO2 | Whether Valve's updated client gets past its web helper | The dialog's *Restart Steam with GPU Acceleration disabled*, sign in by hand if asked, then share `connection_log.txt` and `content_log.txt` | phone | route C (QBL2, C8.6) |
| QBO3 | The Fold 7's real memory-map limit | `python3 kit/f7.py maps limit --probe f7-maplimit` | phone, adb | QBD5, the 50 % pause of D5.11 |
| QBO4 | Whether `power/gpu_frequency` exists on the Fold 7's kernel | `adb shell 'cat /sys/kernel/tracing/events/power/gpu_frequency/format'`, then a 20 s Perfetto trace (report 13, section 4) | phone, adb | QBL3, C11.5 |

## Corrections found

- `research/13-measurement-gaps/README.md`, section 1 item 2, says the kit's "adb cannot read the GPU clock" line "comes from a test fixture, not from the phone". The doctor run of 3 Dec on the phone read `gpuclk` Permission denied (runs data RD4; the bundle is not stored) and chain D11.12 records the same from 2 Dec. Its point that the cap files were never written down held until 3 Dec. Staged as QBD12.
- `chain-inbox/2026-12-04-merged-branches/README.md`, MD6, gives the arena blocks as "0.63–1.19 a pipeline" as one range; the source splits it into 0.63–0.68 during prewarm and 1.13–1.19 after an area load. Staged as QBD8.
