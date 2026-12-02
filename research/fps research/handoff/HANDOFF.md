# Handoff: FPS research

State at 13:30 UTC on 2 December 2026. The session that did this work stopped at the owner's request (usage limit). This file is for the session that finishes it.

## The request

"Research maintaining at least 30 fps on Galaxy Z Fold 7 SM-F966U1 when playing games like Ocarina of Time recompiled on native banana or GTA on Gamenative. Compile research in 'fps research' folder in Compiler research."

- Branch: `ccr-84d428a5-4pxu2m`. Commit and push there; no pull request unless asked.
- Commit style: `[Claude] <summary>`, ending with your own session's attribution lines.
- The owner had Ultracode on: workflows with adversarial verification were expected. Usage ran out twice, so spend with care.

## What is finished (committed and pushed)

| Item | State |
|---|---|
| `notes/` (19 research notes) and `notes/verification/` (16 fact-check files) | Final |
| `08-claims-ledger.md` | Final. Generated from session-local workflow journals that no longer exist: do not try to regenerate it, edit by hand if needed |
| `handoff/shared-conclusions.md` | The fact-checked position every report must agree with. Read it first |
| `01-action-plan.md`, `README.md` (this folder), the FPS section and the 20 "FPS" rows of the corrections log in the repository's main `README.md` | Written by the lead session from the shared conclusions. **Not reviewed** |

## What is not finished

Reports 02–07 exist as **first drafts**. Each was written by one agent from the notes and fact-check files. Their adversarial reviewers were stopped part-way, so a draft may be unreviewed, or half-edited by a reviewer. Nobody has read them end to end.

| File | Words (approx.) | Review |
|---|---|---|
| `02-fold-7-heat-power-and-samsung-limits.md` | 6,500 | interrupted |
| `03-ocarina-of-time-in-banana-native.md` | 5,200 | interrupted |
| `04-gta-v-in-gamenative.md` | 6,600 | interrupted |
| `05-frame-pacing-frame-generation-upscaling.md` | 5,500 | interrupted |
| `06-memory-and-platform-stability.md` | 5,800 | interrupted |
| `07-proving-a-30-fps-floor.md` | 6,000 | interrupted |

They are longer than the 2,500–4,000 words asked for. Trimming is optional; accuracy comes first.

## Pending work, in order

1. **Review each of reports 02–07 against the evidence** and fix in place: every number, version, date, setting name and recommendation traced to `notes/` and `notes/verification/`; labels correct ([8E] only for Adreno 830 devices, [F7] only for a Fold 7); fact-check verdicts applied; nothing promising a 30 fps floor the evidence does not support. The reviewer prompt is in `handoff/fps-write.js` (function `reviewPrompt`).
2. **Review `01-action-plan.md`, this folder's `README.md` and the main `README.md` additions** the same way (prompts in `handoff/fps-final-review.js`; run `git diff 7e3d0e8 -- README.md` at the repository root to see what was added to the main README).
3. **Consistency pass across all eight reports** (same script): one fact must read the same everywhere. Known trouble spots are listed in the script's `consistencyPrompt`.
4. **Cold-reader walk-through of the action plan** (same script), then apply its findings.
5. **Mechanical check:** `python3 "research/fps research/handoff/check_folder.py"` from the repository root. It checks relative links, section structure, evidence labels, look-alike names and leaked local paths. It must end with `problems: 0`.
6. **Read every report once yourself**, then remove the status line at the top of this folder's `README.md`, delete this `handoff/` folder (or keep it if the owner wants it), commit and push.
7. **Tell the owner** what was not done: reports 01–11 and the kit were not edited for the corrections (the main README's corrections log says so), and the kit's manifests still carry old values (GTA V cap 40, Ocarina caps 60/30/20/15, "Keep GPU clock up" attribution, Banana Native's old address). Report 07 should list the kit changes; check that it does.

## How to run the scripts

Both workflow scripts read the shared conclusions from `handoff/shared-conclusions.md` at `/home/user/Compiler/research/fps research/handoff/`. If the repository is cloned elsewhere, change the `ROOT` and `BRIEF_FILE` constants at the top of each script.

- `fps-write.js` takes `args: {"docs": ["02", "05"]}` and runs a writer and then a reviewer per report. **The drafts already exist, so do not rerun the writers.** To review only, change the first pipeline stage to return a stub (`id => ({ file: DOCS[id].file, summary: 'draft exists' })`) or copy `reviewPrompt` into a short script of your own.
- `fps-final-review.js` takes no args: two reviewers side by side (action plan; READMEs), then a consistency editor beside a read-only cold reader.
- This machine has 4 CPUs, so a workflow runs 2 agents at a time. Three workflows of two reports each ran in parallel before.
- **Cost:** at maximum effort each research or review agent used roughly 250,000–500,000 tokens. Six reviewers plus the four final agents is about 3–5 million tokens. Consider a lower effort for the reviewers (`effort: 'high'` in the agent options), or doing the consistency pass yourself.
- Each script retries a failed agent once on another model (`FALLBACK_MODEL`).

## Decisions already made (do not reopen)

- The folder is named `fps research`, with a space, as the owner wrote it. Links from outside use `fps%20research`.
- Raw notes stay in `notes/`; the reports follow the fact-check files where the two differ.
- Evidence labels: [F7], [8E], [other], [doc], [vendor], [report], [inferred], [lead].
- Reports name only Banana Native's own home (`git.eden-emu.dev/Wick3dPhant0m/BananaNative`) and never the look-alike copies.
- The kit and reports 01–11 are not edited by this study.
- The honest bottom line stays: nobody has measured either game on a Fold 7; GTA V Legacy at a 30 cap is a guess to test; Ocarina holds 30 in light scenes and sits at 20 in the heavy outdoor ones; a 30 fps floor everywhere on a bare Fold 7 is not supported by evidence.

## Things to watch in the drafts

- "VSync Half": two fact-checkers inferred different results (30 on the one measured device, 60 in a 120 Hz Gamescope session). The agreed wording is "unmeasured on a Fold 7; do not rely on it".
- Watts: use "plan on about 4 W, plausible 3–6 W". The split "4.5 W unfolded, 3.5 W folded" was rejected by the fact-check and must not appear.
- Time to throttle: do not write "floor by loop 10" as fact; the time course was never measured.
- The ROG Phone 9 Pro cooler figure (45% to 98.5%) must not be used as a multiplier.
- The Android 17 memory limiter: the 8,192 / 10,240 MiB tiers belong to a later Android base than the Fold 7's.
- The DXVK memory-budget death at 8 minutes was Mali-specific.
- The mesh-shader claim "a tenth of the GPU time" was refuted: it is about 8 of 35.6 ms in Hyrule Field.
