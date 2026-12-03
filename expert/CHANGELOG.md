# Changes to the expert files

Newest first. Add a line whenever a pin moves or a statement is corrected, so a reader can tell how fresh a file is and what was once wrong.

| Date | File | What changed |
|---|---|---|
| 3 Dec 2026 | all | First version, checked against the commits in [pins.json](pins.json) |
| 3 Dec 2026 | 00-ai-rules.md | Mesa's first AI rule dated 6 Apr 2026 (`f015600c89a`, disclosure in the contribution guide, written 15 Mar), not 15 Sep 2026, which is when `AGENTS.md` was written; history dates marked as author dates |
| 3 Dec 2026 | dolphin/07-android-app.md | Android strings: no sign in the tree that they are translated through Transifex (`.tx/config` covers only `Languages/po`) |
| 3 Dec 2026 | dxvk/06, dxvk/09 | `d3d11.maxFeatureLevel` replaces the computed maximum at device creation and can raise it, not only cap it |
| 3 Dec 2026 | mesa/05, mesa/12, mesa/15 | The 4 GiB rollover workaround never took effect on KGSL before `df911094d36` (12 Nov 2026), so 26.3.0 and 26.3.1 on phones lack it rather than carry a broken one; `5b2db4b8e3e` was picked into 26.3.0 and 26.2.7 |
