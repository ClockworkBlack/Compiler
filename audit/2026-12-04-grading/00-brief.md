# Common brief for every reviewer

*Kept as given to the five reviewers on 4 Dec 2026, so a later grading can use the same scale. The reviewers wrote their files outside the repository; the copies here differ only in that working paths were removed.*

## The project
Repository: this one (public GitHub repo "Compiler"). Today is 4 December 2026. It is a research knowledge base plus tools for running games on the owner's Samsung Galaxy Z Fold 7 (SM-F966U1, Snapdragon 8 Elite, Adreno 830, 16 GB, Android 16, no root): GTA V (Legacy and Enhanced) in GameNative (Wine/Proton arm64ec + FEX + DXVK/VKD3D-Proton + Turnip), Ocarina of Time Switch 2 recompile in "Banana Native", NFL Street Reborn in Dolphin, Ship of Harkinian. Start with CLAUDE.md, research/STATE.md and chain/README.md (the "chain": 19 link files of data D / logic L / conclusions C / settings S / builds B / open items O / map M lines with IDs). `python3 kit/f7.py chain ...` queries it (find, show, read, trace, uses, open, weak, gaps). chain-inbox/2026-12-04-fold7-runs/ holds the newest phone measurements (3-4 Dec), not yet folded into the chain.

## Your job
You are a reviewer at a level beyond the top 1% of practitioners in your disciplines (think: core maintainer / the person other experts call). Grade how the knowledge compiled here compares to that level, on a 0-100 scale, and critique every gap you find.

Score anchors (use the whole scale; be calibrated, not polite):
- 95-100: beyond top 1%: what the field's leading people know and would write; source-level mechanisms, quantitative models with uncertainty, first-hand measurement on the target, nothing material missing or wrong.
- 85-94: top 1% specialist; a few non-trivial gaps.
- 70-84: strong senior specialist; correct, deep in places, clear gaps in mechanism, rigor or coverage.
- 55-69: competent practitioner; mostly correct, shallow in places, notable gaps.
- 35-54: informed enthusiast; correct-ish summaries, little mechanism.
- below 35: superficial or often wrong.

Give for each discipline: an overall score and sub-scores (0-100) for accuracy, mechanism depth, breadth/coverage, empirical grounding on the target phone, quantitative rigor, judgment/actionability, currency. Then:
1. Strengths (3-6), each with evidence (file:line).
2. Errors: claims you believe are wrong or overstated, with your evidence and how you verified (see below).
3. Gaps: what a beyond-top-1% expert knows or would do that the knowledge base lacks. Be specific and concrete (the mechanism, the tool, the measurement, the source), with severity critical/high/medium/low and where it should live (file or chain link).
4. What the project's own audit and exam missed or rated too generously in your area (read them only AFTER forming your own view; they are listed in your scope). Do not repeat their findings unless you disagree or can sharpen them.

## Verification rules
- Mark every finding: [verified at source] (you read the code, log, quoted source or page), [expertise] (from your own knowledge; give confidence high/medium/low), or [unverifiable] (e.g. events after your knowledge cutoff of about June 2026 that the repo's evidence does not settle).
- Your memory ends around mid-2026; many facts here are dated later (Mesa 26.3, Wine 12.0-rc1, GameNative 1.4.2, Banana Native, Dolphin 2609b). Do not mark those wrong from memory. Check them in the repo's own evidence, or on the web (WebSearch / web fetch) sparingly for the few that matter most. Never put the owner's personal details (names, emails, serials) in a web query.
- Sample deeply rather than skim widely: pick the claims that carry decisions and check them hard. Prefer reading the chain links in your scope in full, then the reports and code behind the lines that matter.

## Constraints
- Read-only on the repository: do not edit, create or commit files in the repository. Do not run the exam workflow.
- Write your full review to the file named in your scope (in this folder). Markdown, plain words.
- Your final message: a summary of at most 1,200 words with the scores table, the top errors and the top gaps (with file:line), and the path of your full review.
