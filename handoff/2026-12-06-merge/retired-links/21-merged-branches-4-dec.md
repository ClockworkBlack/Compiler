# Link 21: What the branches merged on 4 December found

**Question.** On 4 December, five branches were merged into the chain's branch without their STATE lines. What did they find about GTA V's Steam routes, Banana Native's memory maps, the next firmware, the kit, and the gaps in measurement? And what does that change in links 5, 7, 8, 10, 11, 16 and 18?

**Rests on:** D8.46, B8.2, C8.6, D16.34, C16.9, C7.6, D5.5, D7.2, C11.5, link 18 (#776). **Leads to:** [link 8](../../../chain/08-gta-v-on-the-phone.md) (routes B and C), [link 9](../../../chain/09-next-data.md) (the next reads), [link 45](45-phone-runs-and-reads.md).

**Read in full:** the staged lines it folds in, [chain-inbox: merged branches](../../../chain-inbox/2026-12-04-merged-branches/README.md) (MD1–MD13, MO1–MO4); `kit/gamenative/README.md`, the paragraph on `0004` and the section on patch 0006; `kit/gamenative/FULL-STEAM.md`, route C; [memory-maps/02](../../../research/memory-maps/02-the-fold-7-limit.md) and [03](../../../research/memory-maps/03-the-fold-7-map-budget.md); [pool/DIGEST](../../../research/pool/DIGEST.md); [13-measurement-gaps](../../../research/13-measurement-gaps/README.md) and its [MERGE.md](../../../research/13-measurement-gaps/MERGE.md).

Written on 5 December 2026. The last section lists each change it makes in earlier links; each is also marked in place.

## How it works

- Show CD key has run once, and Steam did not answer it in time D21.1. So the key is still unknown, neither shown nor refused L21.1.
- Route C got Valve's client to update, but its web helper hung D21.2. The route's next step is with GPU acceleration off L21.2.
- Banana Native's memory maps have room on this phone. The arena works D21.5, and the limit of 65,530 is inferred, not read D21.4 L21.3.
- Android 17 is on Samsung's server for this model D21.8. That does not change the hold on updates (C10.1) L21.4.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D21.1 | **Partly replaced by D16.53.** Was: "GameNative F7 patch 0004 (Show CD key) ran on the phone on 3 Dec and said *Could not get the CD key: CancellationException*. JavaSteam cancels a request that has had no reply within 10 s (`AsyncJobSingle.setFailed` on timeout); a refusal from Steam would read `Fail`. Why Steam did not answer is not known" | [F7]; [doc] (JavaSteam) | `kit/gamenative/README.md`, the paragraph on `0004` |
| D21.2 | Route C (3 Dec): Valve's client updated itself from the December 2022 client to manifest 1769731672 (updater of 29 Jan 2026), restarted with `-applaunch 271590`, then showed *steamwebhelper, a critical Steam component, is not responding*; `content_log.txt` and `gameprocess_log.txt` gained no lines | [F7] | `kit/gamenative/FULL-STEAM.md`, route C |
| D21.3 | `GameNative-F7-c0115b2` was built on 3 Dec (run 47146998748): patches 0001–0004 and 0006 on `c1dc119`, not 0005, as `app.gamenative.f7`, not yet signed. 0006 keeps the CPU awake (a partial wake lock) while any store's download transfers; its five tests passed in the build workflow; it has not run on the phone | [doc] | `kit/gamenative/README.md`, the build list and "Downloads in the background: patch 0006" |
| D21.4 | The limit of 65,530 memory maps per process is inferred, not read: apps are refused the read (errno 13 in the log). With 4 KiB pages and Android's 16 KB compatibility on, Banana Native's map table holds at least 631 `[page size compat]` lines that are not maps (463 of 64 KiB or less, 168 of 4 KiB or less), so its "N of 65530" reads 631 or more too high | [F7] (the log); [inferred] (the limit) | [memory-maps/02](../../../research/memory-maps/02-the-fold-7-limit.md), sections 1 and 4 |
| D21.5 | The memory-map arena (#776) in the test build `775548b` (2 Dec 23:30) held 2,236 blocks at 94.8 s and refused none, saving about 4,500 maps. There were 31,063 real maps (47.4 %), 18,271 of them Banana Native's guest memory, and 3,613 `/kgsl-3d0` maps; 34,467 were to spare | [F7] | [memory-maps/03](../../../research/memory-maps/03-the-fold-7-map-budget.md), the table at line 1488 |
| D21.6 | "About 2.6 host blocks a pipeline" is an Odin 3 figure (driver 512.800.72). With the arena, this phone had 0.63–0.68 arena blocks per live pipeline while prewarm made pipelines, and 1.13–1.19 after an area load. Which driver object owns the `/kgsl-3d0` maps is open | [other]; [F7] | [memory-maps/01](../../../research/memory-maps/01-why-the-maps-fill.md), [04](../../../research/memory-maps/04-what-to-watch-and-measure.md) |
| D21.7 | Kit: `f7 maps log` counts a Banana Native log's maps without the lines that are not maps; `f7 maps limit --probe f7-maplimit` measures the limit (not yet run on the phone) | [doc] | `kit/f7kit/maps.py`, `kit/tools/maplimit` |
| D21.8 | Samsung's server lists `F966U1UESECZK2/F966U1OYMECZK2/F966U1UESECZK2`, Android 17, for SM-F966U1 on XAA and USC (3 Dec) | [vendor] | [pool/DIGEST](../../../research/pool/DIGEST.md) |
| D21.9 | The source pool (`kit/pool`) reads every cited project, pull request, page and feed and commits what changed. Its daily run is off until the repository variable `POOL_ENABLED` is `true`, and GitHub runs scheduled workflows only from the default branch | [doc] | [pool/README](../../../research/pool/README.md) |
| D21.10 | **Partly replaced by D11.89.** Was: "Report 13: whether adb can read the GPU clock had never been tested (the kit's "not readable" line came from a test fixture); Perfetto's `power/gpu_frequency` and measured energy on this kernel were unread" | [doc] | [13-measurement-gaps/README](../../../research/13-measurement-gaps/README.md) |
| D21.11 | Report 13: report 12's "about 20 fps at full clock" is a lead (28–64 ms a frame as the outer bound; 38–47 ms if the log's clock label lags), not a result. Its 13 proposed edits to reports 12, FPS 02 and FPS 07 are listed, not applied | [inferred] | [13-measurement-gaps/MERGE.md](../../../research/13-measurement-gaps/MERGE.md), section 3 |
| D21.12 | Report 13 for the kit: a Wilson interval and a late-event count in `floor_test`; no 1 % low in `compare` or `repeatability` under a cap; no winner below four runs per arm. Done 5 Dec: D21.13 | [doc] | [13-measurement-gaps/README](../../../research/13-measurement-gaps/README.md) |
| D21.13 | **Partly replaced by D20.79.** Was: "Kit, 5 Dec: `floor_test` gives the late share's 95 % Wilson interval and late events (runs of late frames), overall and per minute; `compare` names no winner below four runs per arm (`MIN_RUNS_FOR_WINNER`; `ab` runs four by default) and, like `repeatability`, leaves out the 1 % low when the runs had a cap" | [doc] | `kit/f7kit/stats.py` (`wilson`, `late_events`, `compare`, `repeatability`) |

## Logic

| ID | From | Therefore |
|---|---|---|
| L21.1 | D21.1, D8.46, D8.10 | Show CD key timed out, so it neither showed a key nor confirmed `steam-cdkey`'s `Fail`. B8.2 has run but has not answered; the Legacy row's block stands on D8.10 alone |
| L21.2 | D21.2, C8.6 | Route C passed its own step (the client updated) and failed at the next one (the web helper). Retry it with GPU acceleration off before route B |
| L21.3 | D21.4, D21.5, D21.6 | At 95 s Banana Native used under half the inferred limit with the arena on, and its own count reads about a point high. Maps are not what limits Ocarina here; heat and work per frame are (L45.3) |
| L21.4 | D21.8, C10.1, D10.54 | Android 17 is offered to this model, but nothing in it is shown to run cooler or bring GPU clock control. C10.1 holds: no update until a cool baseline exists |
| L21.5 | D21.10, D45.11 | Report 13's open question about adb and the GPU clock is answered by link 45: only `gpuclk` is refused |
| L21.6 | D21.11, D45.5 | Run E's porch figures (GPU 48.5 ms at the top clock) fall in report 13's 38–47 ms band, so "about 20 fps at full clock" was too high outdoors: 12 fps there |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|
| C21.1 | L21.1 | Show CD key cannot yet settle the Legacy key. Tap it again with logcat running before calling it a fault of the patch or of the account | holds (5 Dec) |
| C21.2 | L21.2 | Route C's next step: *Restart Steam with GPU Acceleration disabled*, then read `connection_log.txt` and `content_log.txt`; route B only after it | holds (5 Dec) |
| C21.3 | L21.3 | Memory maps need no work for Ocarina on this phone with #776; measure the limit once with `f7 maps limit` | holds (5 Dec) |
| C21.4 | L21.4 | Leave the firmware on F966U1UES5AYJ3; Android 17 changes nothing in C10.1 | holds (5 Dec) |

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|
| O21.1 | Why Steam did not answer Show CD key | The same tap with `adb logcat \| grep -i -E "CD key\|LegacyGameKey\|AsyncJob\|logged"` running | phone, adb | The app was not logged on at that moment (a reply in time reads `Fail`, as `steam-cdkey` did) | C21.1, B8.2 |
| O21.2 | Whether Valve's client gets past its web helper | *Restart Steam with GPU Acceleration disabled*, sign in by hand if asked, then `connection_log.txt` and `content_log.txt` | phone | It gets further, then meets the same CDN refusal as route A (C8.6) | C21.2 |
| O21.3 | The phone's real memory-map limit | `python3 kit/f7.py maps limit --probe f7-maplimit` | phone, adb | 65,530 (D21.4) | C21.3 |
| O21.4 | Report 13's five-minute probe and three CPU readings | `research/13-measurement-gaps/README.md`, sections 3 and 4 | phone, adb | The GPU parts are answered by D45.11; the CPU readings are not | D21.10 |

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
| M21.1 | Expert notes on Mesa (Turnip), FEX, DXVK and Dolphin, read in each project's code of 2–3 Dec, with each project's rules for AI help | [expert/](../../../expert/README.md) | Links 12, 13, 14 and 19 in more depth |
| M21.2 | Report 13's 13 proposed edits | [13-measurement-gaps/MERGE.md](../../../research/13-measurement-gaps/MERGE.md), section 3 | Edits to reports 12, FPS 02 and FPS 07, not applied |
| M21.3 | The staged lines this link folds in | [merged branches](../../../chain-inbox/2026-12-04-merged-branches/README.md) | MD1–MD13, MO1–MO4, each with its source branch |

## What this link changes in earlier links

Each line named below was also marked in place on 5 Dec (long quotes of old text were shortened to make room; the full text is in git history).

- **Link 5 and 7:** D5.5 and D7.2's "about 20 fps at full clock" is a lead (D21.11), and outdoors it is 12 (L21.6). C7.6's floor test lacked report 13's interval and late-event count (D21.12); it has them since 5 Dec (D21.13).
- **Link 8:** B8.2 has run (D21.1, C21.1); C8.6's route C has run to the web helper (D21.2, C21.2).
- **Link 10:** D21.8 is the Android 17 build; C10.1 stands (C21.4). The map limit is inferred (D21.4).
- **Link 11:** D21.10's question is answered by D45.11 (L21.5).
- **Link 16:** D16.34 and C16.9 ("none has run"): 0004 has run once (D21.1). There is a sixth patch, 0006, built in `c0115b2` (D21.3).
- **Link 18:** #776 works on this phone (D21.5); the 2.6 blocks a pipeline is an Odin 3 figure (D21.6).
