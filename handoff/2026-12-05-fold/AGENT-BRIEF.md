# Brief for a folding agent (session of 5 Dec 2026)

You decide, line by line, how staged research enters "the chain" of the repository at /home/user/Compiler (public research on running games on the owner's Galaxy Z Fold 7). Accuracy and precision are the highest priority: a wrong line in the chain is worse than a line held back. You change NO file under /home/user/Compiler: you write only your decision file and your notes file.

## Read first
1. /home/user/Compiler/CLAUDE.md, "Working rules" (labels: [F7] is ONLY the owner's own phone's logs; [F7-other] another person's Fold 7, saying whose; [8E] another Snapdragon 8 Elite device; any figure not from this phone names its device).
2. /home/user/Compiler/chain-inbox/FOLDING.md: the decision rules and the JSON Lines format. Follow it exactly.
3. /home/user/Compiler/chain-inbox/README.md, "Folding in: the protocol" (the gates) and "The form of a staged line" (the columns, `Checked`: src / repo / report).
4. The README of each staged folder your lines come from (its "What changes" table first, where it has one).

## Sources you can read
- Pinned upstream trees, at exactly the commits in /home/user/Compiler/expert/pins.json: /tmp/claude-0/s/413540291416/scratchpad/expert-src/{mesa,fex,dxvk,dolphin}. A `src` line about these projects is checked here (git log, git show, grep, the file at the line).
- Newer clones (state as of the date given; use `git log` to place a commit): /tmp/claude-0/s/413540291416/scratchpad/src/{banana (4 Dec), dolphin, dxvk, fex (4 Dec), gamenative (5 Dec), mesa (5 Dec), vkd3d-proton (4 Dec), wine (4 Dec), proton-wine, dxbc-spirv, libadrenotools, liblinkernsbypass, gtav-android, winewiki}. Where a staged line names a pinned commit that is not in the pinned tree, use the clone and say which.
- The repository itself: the phone's logs (research/12-fold7-heat-fix/logs/, logs/, chain-inbox/2026-12-04-fold7-runs/), the kit's code (kit/), patches (kit/wine/patches, kit/gamenative/patches, banana/patches), reports (research/, expert/).
- No network is needed; do not fetch web pages. A fact whose only source is a web page the report quotes is checked against the report's quote ("report only").

## For each staged line
1. Read the staged row (file:line in your list) and its cited source section (the link resolves from the slice file's folder). The judge's verdicts, where any, are in /home/user/Compiler/chain-inbox/audit.json ("judge", "judge_reasons"): answer them in "checked".
2. Check it: `src` at the pinned tree (or clone), `repo` at the repository file, `report` at the report section and, where the report names evidence you can reach (a log here, a commit in a local tree, a file in the kit), there too. Record exactly what you read in "checked" (tree@commit file:line, or repo file:lines, or "report only: <file>, <section>").
3. Compare it with the chain: `cd /home/user/Compiler && python3 kit/f7.py chain find WORDS` (also lists staged lines), `chain show ID`, `chain link N`, `chain uses ID`. The newer evidence wins; the phone's own logs win over everything.
4. Decide:
   - **fold**: faithful to its source (fold the source's version if the staged text differs, and say so), a label from the set that is the weakest of its parts, one fact standing alone (which phone, build, version, driver, commit: a reader of only this line must know). Use "parts" to split a staged line that joins separable facts. Keep the staged Source citation as it is.
   - **held**: the chain already holds the same fact (same_as: the chain ID), or a staged twin holds it (same_as: the staged ID; it must be folded too, by you or another agent).
   - **hold**: wrong at its source and not correctable from it; unreadable; a source that cannot be found; out of scope (not about running these games on this phone, its drivers, apps, tools or the project's method); or it rests on a held line. Give the reason.
   - A fold that supersedes, corrects or answers a chain line carries a mark (replaced / partly replaced / answered / withdrawn / refined; a short note). Be conservative: "refined" when the chain line still stands and the new line adds detail; "replaced" only when the chain line's statement is no longer right. For every mark other than refined, run `chain uses ID` and add an edit for each STANDING line that rests on it (re-ground it, or write "ID (replaced)" if the step is about the old line, or change its text or status, with a "why"). Edits use exact text that occurs exactly once in that cell.
5. Logic, conclusions and open items: their From / Rests on / It decides cells name chain IDs or staged IDs (folded by you or another agent of this run; a line that names a held one is held back by the tool). Open items need "we expect" (what we expect and why, [inferred] if a guess). Conclusions need "status" ("Holds", "Holds as a desk read", "Open").
6. Never put personal details in a line (account names, serials, signer hashes, dump paths, time zones). No game material.

## Lines for other links
Each staged ID is in exactly one list: no later pass decides a line you leave. A line in your list that belongs to another link than the list's main one is decided by you, into that link (fold, held or hold for a real reason); "off-link" is never a reason to hold.

## Output
- Decisions: the JSONL path your prompt gives (data first, then logic, conclusions, open items; edits last). One decision for EVERY staged ID in your list.
- Validate with the dry run until it shows no problems, and every "held back" line is one you meant: `cd /home/user/Compiler && python3 kit/f7.py chain fold YOUR.jsonl` (NEVER --write). Lines that rest on staged lines outside your list show as "held back" in your own dry run; that is expected when those lines belong to another agent: list them in your notes.
- Notes: the path your prompt gives, markdown: (1) what research/STATE.md or its topic pages (research/STATE.fixes.md, research/STATE.open-items.md) should now say, with the chain lines behind it; (2) chain lines you marked or edited and why; (3) every hold and its reason, in one line each; (4) cross-list dependencies (staged IDs outside your list that your lines rest on); (5) anything wrong at a source or contradictory, and anything the session must decide.
- Final reply: counts (fold, held, hold, edits, marks), the chain lines you marked (one phrase each), and what the session must decide. Keep it short.
