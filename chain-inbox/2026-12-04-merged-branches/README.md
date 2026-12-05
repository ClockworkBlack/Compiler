# Facts from the branches merged on 4 December 2026, staged for the chain

On 4 December every branch with unmerged work was merged into the chain's branch. Five of them had changed `research/STATE.md` from an older copy; to keep the checked page whole, their STATE lines were not taken. This page holds those facts in the chain's form, so a session can fold each into its link and into STATE.md. Nothing here has been checked again at its source: check each line there before it becomes a chain line.

IDs use an M prefix (MD data, MO open items) so they cannot collide with the chain's. The Fold 7 runs of 3–4 December are staged beside this folder, in [2026-12-04-fold7-runs](../2026-12-04-fold7-runs/README.md).

## Data

| ID | Data | Label | Source | Belongs to |
|---|---|---|---|---|
| MD1 | GameNative F7 patch 0004 (Show CD key) ran on the phone on 3 Dec and said *Could not get the CD key: CancellationException*. JavaSteam cancels a request that has had no reply from Steam for 10 s, so Steam did not answer the app: neither a key nor `Fail`. Why is not known (the app not logged on at that moment, or Steam ignoring this client) | [F7]; [doc] (JavaSteam's timeout) | `kit/gamenative/README.md` (branch `ccr-12f6ec7e-spzl8x`) | link 8 (B8.2, D8.46); link 16 (D16.34: 0004 has now run) |
| MD2 | Full Steam client, route C (3 Dec): Valve's client updated itself to 1769731672 (January 2026) and runs, but stops at *steamwebhelper is not responding* and never reaches downloads or the launch | [F7] | `kit/gamenative/FULL-STEAM.md` (branch `ccr-7e75265a-4r6wa4`) | link 8 (C8.6 and its open item); STATE open item 7 |
| MD3 | A GameNative F7 build with patch 0006, `GameNative-F7-c0115b2`, was built (workflow run 47146998748) | [doc] | `kit/gamenative/README.md` (branch `ccr-0aa5721a-d6xw9a`) | link 16 (the F7 patches, B lines); STATE "GameNative F7 patches" says 0001–0005 |
| MD4 | The memory-map limit per process is 65,530 by inference, not read: apps are refused the read (errno 13 in the log) and `adb shell` almost certainly too. The kernel uses 4 KiB pages with Android's 16 KB compatibility on, so Banana Native's count includes at least 631 `[page size compat]` lines that are not maps: its percent reads about 1 point high | [F7] (the log); [inferred] (the limit) | [memory-maps/02](../../research/memory-maps/02-the-fold-7-limit.md) | link 10; link 18; STATE "The phone" |
| MD5 | The memory-map arena (#776) works on the phone: in the 23:30 test build (`775548b`) it held 2,236 blocks at 95 s and refused none, about 4,500 maps saved; 31,063 real maps (47 %), more than half Banana Native's own guest memory | [F7] | [memory-maps/03](../../research/memory-maps/03-the-fold-7-map-budget.md) | link 6 or 18 (#776) |
| MD6 | "About 2.6 host blocks a pipeline" is an Odin 3 figure (driver 512.800.72), not this phone's; with the arena the phone had 0.63–0.68 arena blocks a live pipeline while prewarm made pipelines and 1.13–1.19 after an area load. `/kgsl-3d0` maps: 3,613 at 95 s; which driver object owns them is open | [8E] (Odin 3); [F7] | [memory-maps/01](../../research/memory-maps/01-why-the-maps-fill.md), [04](../../research/memory-maps/04-what-to-watch-and-measure.md) | link 18; FPS 06 section 3.4 (stale rows listed in that branch's STATE diff) |
| MD7 | Kit: `f7 maps log` reads a Banana Native log's maps without the lines that are not maps; `f7 maps limit --probe f7-maplimit` measures the limit (the probe has not run on the phone) | [doc] | `kit/f7kit/maps.py`, `kit/tools/maplimit` | STATE "Kit"; open item 1 |
| MD8 | Samsung's server lists build `F966U1UESECZK2` (Android 17) for XAA and USC (3 Dec) | [vendor] | [pool](../../research/pool/README.md) | link 10 (the update lines); STATE "The phone" |
| MD9 | The source pool (`kit/pool`, digest `research/pool/DIGEST.md`) reads every cited project, pull request, page and feed on a schedule and commits what changed. Its daily run is off until the repository variable `POOL_ENABLED` is `true`, and GitHub runs scheduled workflows only from the default branch | [doc] | [pool/README](../../research/pool/README.md) | STATE "Kit" and a new open item (owner) |
| MD10 | Report 13 (measurement gaps): whether adb can read the GPU clock or its cap was never tested (the kit's "not readable" line came from a test fixture); whether Perfetto's `power/gpu_frequency` event exists on this kernel, and whether the phone reports measured energy, are unread | [doc]; a dash for the unread | [13-measurement-gaps/README](../../research/13-measurement-gaps/README.md) | link 11 (C11.5 says adb cannot read the clock: check it against this and against RD4 of the runs inbox, which read `gpuclk` Permission denied on 3 Dec) |
| MD11 | Report 13: report 12's "about 20 fps at full clock" is a lead (28–64 ms outer bound; 38–47 ms if the log's clock label lags), not a result. Its 13 proposed edits to reports 12, FPS 02 and FPS 07 are listed, not applied | [inferred] | [13-measurement-gaps/MERGE.md](../../research/13-measurement-gaps/MERGE.md), section 3 | link 5 (D5.5 and what rests on it); link 7 (D7.2) |
| MD12 | Report 13 for the kit: a Wilson interval and a late-event count in `floor_test`; no 1 % low in `compare` or `repeatability` under a cap; no winner below four runs per arm | [doc] | [13-measurement-gaps/README](../../research/13-measurement-gaps/README.md) | link 7 (C7.6, B7.x); STATE open item 5 |
| MD13 | Expert notes on Mesa (Turnip), FEX, DXVK and Dolphin, read in each project's code of 2–3 December, with each project's rules for AI help | [doc] | [expert/](../../expert/README.md) | links 12, 13, 14, 19 (as M lines first, then data) |

## Open items

| ID | The missing data | How to get it | Needs | It decides |
|---|---|---|---|---|
| MO1 | Why Steam did not answer Show CD key | The same tap with logcat running | phone, adb | whether 0004 can ever show a key (MD1) |
| MO2 | Whether Valve's client gets past its web helper | *Restart Steam with GPU Acceleration disabled*, sign in by hand if asked, then `connection_log.txt` and `content_log.txt` | phone | route C (MD2) |
| MO3 | The phone's real memory-map limit | `python3 kit/f7.py maps limit --probe f7-maplimit` | phone, adb | MD4 |
| MO4 | Report 13's five-minute probe and three CPU readings | `research/13-measurement-gaps/README.md`, sections 3 and 4 | phone, adb | MD10 |
