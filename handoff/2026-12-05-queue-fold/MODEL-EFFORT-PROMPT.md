# Prompt: choose the model and effort for each kind of agent work, then apply it

Paste this into a new session on branch `ccr-5756739d-dxf694`:

---

Read `CLAUDE.md`, then `handoff/2026-12-05-queue-fold/QUEUE-FOLD.md`, `fold-brief.md`, `verify-brief.md` and `plan.json` in the same folder.

**Step 1: evaluate.** Decide, with evidence, which model (Haiku, Sonnet or Opus) and which effort level (low, medium, high) each kind of agent work in this repository should use. The kinds are:
1. folding staged lines into a chain link;
2. second-reader checking of a folded link;
3. staging unread report sections (`chain-inbox/README.md`, "The job of a preparing agent");
4. sitting the chain exam (`chain/exam/README.md`);
5. the lead's own work: planning, review, commits.

Measure, don't guess:
- Pick one finished slice and one small unfolded link.
- Run the same fold with Haiku at default effort, Sonnet at low and at default effort, and Opus at default effort, each into a scratch copy (not the repository).
- Have a strong checker (Opus) grade every row of each result at its sources. Count rows wrong, facts missed, duplicates, and form errors (`python3 kit/f7.py chain check`).
- Record each run's tokens from the agent's usage.
- Do the same, smaller, for a check run on a link with a few planted errors: does each model find them?

Then give a table: kind of work → model and effort, expected tokens per unit (per 120 staged lines, per link checked, per section staged, per exam question), and the error rate measured. Prefer the cheapest setting whose error rate is near zero after the check. Set the effort level only as the measurement shows; the owner has asked for this choice to be made here.

**Step 2: estimate.** Using that table, estimate the tokens for everything left:
- the queue fold (links 23–44, `QUEUE-FOLD.md`);
- staging the 853 unread sections;
- the exam.

State the estimate as a range, and the share for checking.

**Step 3: apply.**
- Write the choices into `fold-brief.md`, `verify-brief.md` and the handoff.
- Ask the owner once whether to go ahead at that cost.
- Then continue the queue fold as `QUEUE-FOLD.md` says, with each agent at the model and effort chosen.
- Commit and push after each verified link, and stop and update the handoff at 99 % usage.

Rules: push only to `ccr-5756739d-dxf694`, no pull request, no edits under `banana/`, no history rewrites, no personal details, never renumber chain IDs.

---
