# Compiler: notes for Claude

Research and tools for running Windows PC games (GTA V in GameNative), Switch 2 recompiles (Ocarina of Time in Banana Native) and emulated games (NFL Street Reborn in Dolphin) on the owner's Galaxy Z Fold 7 (SM-F966U1, 16 GB, Android 16, no root).

## Where things are

- **The current state, loaded below:** [research/STATE.md](research/STATE.md). Read it before answering anything about the phone, a game or a fix.
- **The map of every report and evidence file:** [research/README.md](research/README.md).
- **The chain of thought, loaded below:** [chain/README.md](chain/README.md). Nineteen links: 1–9 the story from the first question to today, 10–19 the disciplines under it (the phone, the GPU and its driver, Turnip, Wine and FEX, DXVK, VKD3D-Proton, GameNative's app and its settings, Banana Native, Dolphin and the ports). Each link's file holds its data (D), logic (L), conclusions (C), settings (S), builds (B), open items (O, each with what we expect) and a map (M) into the reports, with IDs that trace a conclusion back to its evidence. `python3 kit/f7.py chain` queries it (`find`, `trace`, `uses`, `read`, `open`, `depth`). Reason from it; open the reports for detail.
- **The exam:** [chain/exam/](chain/exam/README.md), 52 questions answered from the chain alone and graded at the sources (3 Dec: 16 correct, 35 partly, none wrong; the fixes are folded in). Sit it again after a large change to the chain.
- **The audit of 3 Dec:** [audit/2026-12-03/](audit/2026-12-03/README.md), every chain line checked at its sources, ratings per discipline and a fix queue, in order. Work the queue before adding to a full link.
- **What changed in our sources:** [research/pool/DIGEST.md](research/pool/DIGEST.md), the same facts as JSON in `research/pool/data/` (`state.json` says when it last ran). Written by `kit/pool`: change `research/pool/registry/`, never the generated files. Check it before stating a project's newest release or a pull request's state.
- **Staged for the chain:** [chain-inbox/](chain-inbox/) holds facts not yet folded into `chain/` or STATE.md (the Fold 7 runs of 3–4 Dec, and facts from the branches merged on 4 Dec). Fold a line in, then delete it there. [chain-inbox/README.md](chain-inbox/README.md) is the brief for preparing more: the form of a staged line and what a preparing agent may touch.
- **Tools:**
  - `kit/`: the `f7` command line, manifests, the F7 Wine and GameNative patches;
  - `banana/`: the Banana Native F7 build.
- **Device results:**
  - GTA V: `kit/wine/README.md` and `kit/gamenative/README.md`;
  - Ocarina: `research/12-fold7-heat-fix/` and the `results` in `kit/manifests/oot-switch2.json`.

@research/STATE.md

@chain/README.md

## Working rules

- **Start every task at the chain, the pool and the web, in that order.** Before analysing a run, proposing a fix or building anything:
  1. ask the chain what it already holds on the topic (`python3 kit/f7.py chain find WORDS`, then `show` or `trace`), its conclusions and open items included: a planned first choice must not be skipped for its fallback;
  2. read [research/pool/DIGEST.md](research/pool/DIGEST.md) for the projects involved, and when `state.json`'s last run is older than a day, or the topic is moving, read the project's newest commits at its source as well (the pool missed GameNative #2609 by hours on 11 Dec);
  3. search the web for what the chain and the pool do not answer, label what comes back ([report], [doc], the device it was seen on) and never state a search summary as a page you read.
  Afterwards put what was learned back: new facts into `chain-inbox/` (or the link), and a source that helped and is not in the pool into `research/pool/registry/`. Say in the answer which of the three each main point came from.
- **Newer evidence wins.** A measurement from the phone's own logs beats any report. Newer reports beat older ones. Raw Gemini reports (09, 10) are unchecked.
- **Label where a number comes from.** A figure not from the Fold 7's own logs names the device it came from. Reports use the FPS research labels: [F7], [8E], [other], [doc], [vendor], [report], [inferred], [lead].
- **No game material in the repository.** No game binaries, assets, dumps, keys, firmware, caches, generated code or GPU driver blobs. The repository is public: take personal details out of logs (account names, serials, signer hashes, dump paths, time zones) *before* the first commit.
- **Write for the owner.** They read on the phone: plain words, the result first, exact menu paths as the app shows them.
- **Keep the memory current.** When a session learns something that changes a fact, a status, a decision or an open item, update `research/STATE.md` in the same commit, and when you correct a stale statement anywhere, add a row to `research/STALE-FIXED.md`. Add a row to the corrections log in `README.md` when an earlier report is overturned.
- **Keep the chain true.** When new data arrives or a conclusion moves, add or mark the line in its `chain/` link (never renumber or reuse an ID) in the same commit as the STATE.md change.
- **Keep the indexes current.** Every research folder has a `CHAIN-INDEX.md`, written by `python3 kit/f7.py chain index --write`: each file and section against the chain lines that cite it. Run it after editing a report or a link, and read a folder's index before its reports. Beside each index it writes `CHAIN-QUEUE.json`, the sections no chain line cites yet, each with its likely link and whether it is ready to fold in (`python3 kit/f7.py chain queue`).
- **Tests:** `cd kit/tests && F7_LOG_DIR=/tmp/f7-logs python3 -m unittest`; the source pool: `cd kit/pool/tests && python3 -m unittest` (after `pip install -r kit/pool/requirements.txt`).
- **Git:** push only to the branch the session is given; open a pull request only when the owner asks.
