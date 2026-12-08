# Chain inbox: research staged for the chain

Facts wait here, in the chain's form, until a session folds them into `chain/` and `research/STATE.md`. Nothing in this folder is part of the chain yet, and nothing here changes what `STATE.md` says.

## What is here

Folded on 8 December 2026 and gone from here: the phone's runs of 3–4 Dec (now [research/12-fold7-heat-fix/runs-2026-12-04](../research/12-fold7-heat-fix/runs-2026-12-04/README.md)), the expert pass on the measurement gaps (now [research/14-expert-measurement-gaps/staged-2026-12-05](../research/14-expert-measurement-gaps/staged-2026-12-05/README.md)) the facts of the branches merged on 4 Dec (checked at their sources and folded into links 5, 7, 8, 10, 11, 16 and 18), and the source pool's digest of 4–7 Dec, staged as `2026-12-08-pool-digest` (GameNative 1.4.2 and its #2562, Enhanced's crowd telemetry, Wine 12.0-rc1, FEX-2612, VKD3D-Proton 3.2, Banners-Turnip v27, mesa-tu8 archived; folded into links 7, 8, 12, 13, 15, 16, 17 and 18, the IDs D7.45, D8.51, L8.21, D12.76–D12.78, L12.24, D13.58–D13.61, D15.45, D15.46, L15.20, D16.52–D16.57, L16.22, L16.23, C16.12, O16.7, D17.46, D18.54 and O18.10). Also folded and gone: the 3 Dec audit's fix queue, staged as `2026-12-08-audit-queue` (about 150 exact edits and 25 new rows, items 5, 7–13, 16 and 19, and the 152 short-name citations of item 18); what was applied and skipped is under the [audit's fix queue](../audit/2026-12-03/README.md), "Fix queue, in order". Also folded and gone (step 5): the eight folders staged on 8 Dec from the Mesa, DXVK, FEX and Dolphin expert notes and from the Adreno 830, Vulkan, upstream DXVK and FPS research (210 staged lines, folded into links 2, 3, 5, 7, 8, 9–15 and 17–19); where each line went is in [the fold-in record](../audit/2026-12-08-fold-in/README.md).

| Folder | Holds | State |
|---|---|---|
| [pool](pool/README.md) | The source pool's findings as staged lines (PD IDs), written by `chain prep` from `research/pool/data/` | Staged automatically; each needs reading at its source. PD1–PD265 (4–7 Dec) were read on 8 Dec: those that move a chain line went in through the staged digest (above); the rest touch no chain line |
| [AUDIT.md](AUDIT.md), `audit.json` | The audit of every staged line, written by `chain prep` (below) | Rewritten on each run; read it before folding anything in |

The research itself stays in its own folders. Each of those has a `CHAIN-QUEUE.json`: every section no chain line cites yet, with its file and line, its labels, the chain links it most likely belongs to and a status. `python3 kit/f7.py chain queue` prints the totals; `python3 kit/f7.py chain queue FOLDER --status ready --link 12` prints one slice.

| Status | Meaning | What it needs |
|---|---|---|
| ready | The section holds facts and they carry a label (its own, or its folder's) | Reading, then staging here |
| needs a label | Facts, but nothing says where they come from | The source found in the text or its file, then a label |
| nothing to fold in | A heading over its subsections, contents, sources, a few words | Nothing |

## The job of a preparing agent

A session that prepares research for the chain does this and no more:

1. Take one slice of the queue: one folder and one link, at most 20 sections.
2. Read each section at its `file:line`. For each fact the chain does not already hold (`python3 kit/f7.py chain find WORDS`), write one staged line.
3. Put the lines in a new folder here, `YYYY-MM-DD-queue-FOLDER-linkN/README.md`, in the tables below. Run `python3 kit/f7.py chain index --write` and the tests, then commit and push to the session's branch.

It never edits `chain/`, `research/STATE.md` or a report, never renumbers anything, and never opens a pull request. Folding in is a separate step that the owner starts.

### The form of a staged line

IDs take a prefix of the folder's own (two letters and the kind, such as `QD1`, `QL1`, `QO1`) so they cannot collide with the chain's.

| Table | Columns |
|---|---|
| Data | ID · Data (one fact, with its figure and unit) · Label · Source (the file and its section, as a link) · Belongs to (the link, and the chain lines it adds to or contradicts) |
| Logic | ID · What follows · From (staged or chain IDs) · Belongs to |
| Open items | ID · The missing data · How to get it · Needs · It decides |

Rules for every line:

- **One label**, from the project's set: [F7] this phone's own logs, [8E] another Snapdragon 8 Elite device, [other], [doc], [vendor], [report], [inferred], [lead]. A figure not from this phone names the device it came from.
- **Checked or not.** Say whether the line was read again at its outside source (the code, the page) or only in the report. Unchecked lines stay marked so.
- **Contradictions are the point.** When a section disagrees with a chain line, name that line's ID in "Belongs to" and say which is newer.
- **No game material and no personal details**: no account names, serials, signer hashes, dump paths, time zones or local clock times.

## The audit (no AI)

`.github/workflows/chain-prep.yml` runs on GitHub's runners after each source pool run, on every push of research and daily. It runs `python3 kit/f7.py chain prep`: stages the pool here, rewrites every index and queue, and checks every staged line (unique ID, a label, links that open, chain IDs that exist, no personal details). The result is [AUDIT.md](AUDIT.md) and `audit.json`. It commits only those files, never `chain/` or STATE.md. Read the audit before folding anything in.

## Checking the form

`python3 kit/f7.py chain index` fails when an index or a queue is out of date; `cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest` runs it with the other tests. A section leaves the queue when a chain line cites it, so the queue shrinks only when facts are really folded in.
