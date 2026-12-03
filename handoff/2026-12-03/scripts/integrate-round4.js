export const meta = {
  name: 'chain-integrate-4',
  description: 'Fold the exam graders\' fixes and the late cross-link findings into each chain link, then report what reports and STATE.md need',
  phases: [{ title: 'Integrate', detail: 'one agent per link: new data lines, answered open items with their predictions scored, overturned lines marked' }],
}

const LINKS = args.links

const prompt = (L) => [
  `You fold new evidence into link ${L.n} of this project's chain of thought, chain/${L.file}. Today (3 Dec 2026) every line of this link was checked at its source; keep that standard. The chain's rules are in CLAUDE.md and chain/README.md (in your context).`,
  ``,
  `The evidence: read ${args.briefFile}, key "${L.n}" (JSON). It holds desk_keys, problems_from_other_checkers (verbatim bullets from the other links' checkers), exam_fixes (verbatim bullets from the exam's graders) and extra (facts the main session settled today and what to do with them).`,
  `1. Desk reads of open items, done on 3 Dec at the projects' own code, release files and build recipes, are in ${args.deskFile} under the desk_keys named (if any). Each has the item it answers, the answer, findings (fact, label, source), prediction_held (did the item's We expect hold) and moves (what the reader proposes for chain lines). Apply the moves that touch link ${L.n} only; moves for other links belong to other agents. Read the moves critically: check each finding you turn into a line at its source where you can (git ls-remote, git clone, raw.githubusercontent.com and release downloads work here; github.com pages and the GitHub API for other repositories are refused; python3 /home/user/Compiler/kit/f7.py --no-log chain read ID prints a line's cited section).`,
  `2. The problems from other checkers concern this link: settle each at its source and fix the line, or say why it stands.`,
  `3. The extra: apply it as it says.`,
  `4. The exam fixes: on 3 Dec a fresh agent answered hard questions from the chain alone and a grader checked the answers at the research's sources. Each bullet names the question, the grade, the cause, what the answer missed and the grader's proposed fix. Apply what touches link ${L.n}: check each fact at its source first (a grader can be wrong too, and a later round may already have added the line: search with f7 chain find before you add, and never duplicate); then add the missing line, correct the wrong one, or make the existing one findable (the word the question used, a From link from the neighbouring line). A bullet that names several links is shared: do only this link's part and report the rest as problems. The aim is that the next answerer finds the fact from the question's words.`,
  ``,
  `How to change the link:`,
  `- New data: one D line per fact the link needs, at the next free number (python3 /home/user/Compiler/kit/f7.py --no-log chain link ${L.n} shows the numbers; never reuse a deleted or replaced ID). Fact: what the source says, no more, in plain words. Label: the research labels ([F7] measured on a Fold 7, naming whose phone when it is not the owner's; [8E], [other], [doc], [vendor], [report], [inferred], [lead]). Source: the URL or repository path with the commit, section or lines, and 'read 3 Dec 2026'. Never cite a scratchpad, /tmp or /root path, and leave out third parties' personal account names (e.g. the local user names inside an archive).`,
  `- A line the new evidence overturns keeps its ID and text and is marked "**Replaced by X.** Was: ..." (data) or gets its Status changed with the reason (conclusions), as the chain's rule says; lines that rest on it then name the new line. A line the evidence only makes stronger keeps its claim, with the new line added to its From and, where it changes, a new label (e.g. [inferred] to [doc]).`,
  `- An answered open item stays in the table: start its "The missing data" cell with "**Answered by X (desk read, 3 Dec).**" or, when only part is answered, "**Partly answered by X (3 Dec):**" and keep only what is still open. In its We expect cell keep the prediction as written and add after it "Held:" or "Failed:" with one sentence on what was found; this record is how the owner learns how good the predictions are, so never rewrite the prediction itself.`,
  `- Redo every logic, conclusion, setting and build line whose ground moved (python3 /home/user/Compiler/kit/f7.py --no-log chain uses ID), and the link's header and "Changed by later links" if they no longer hold.`,
  `- Keep the link under 56 KB (57,344 bytes); check with wc -c. If your additions push it over, first shorten wordy lines (the chain states facts, not their story), then move detail into the report section the line cites (marked "Added 3 Dec 2026" there) and leave the line its fact, label and source; never drop a fact a line rests on, and never shorten a Source cell below the path, section and date.`,
  args.noReports
    ? `- Edit only chain/${L.file}. Other agents are editing the other links and the reports right now, so do not edit any report or kit file in this round, even to make room: shorten lines instead, and if that is not enough, stop at the budget and report which lines' detail should move to which report section. Do not edit research/STATE.md, research/STALE-FIXED.md or README.md: report what they need instead.`
    : `- Edit only chain/${L.file}, plus a report section you move detail into. Other agents are editing the other links now. Do not edit research/STATE.md, research/STALE-FIXED.md or README.md: report what they need instead.`,
  `- When done: cd /home/user/Compiler && python3 kit/f7.py --no-log chain check must report no fault in link ${L.n}; cd kit/tests && F7_LOG_DIR=/tmp/f7-logs-i${L.n} python3 -m unittest test_chain must pass except for faults in other links.`,
  ``,
  `Return every change, the statements in reports or kit files that the evidence makes stale (file, what it says, what it should say, the source), the lines of research/STATE.md that need to change (quote and new text), and the problems you could not settle.`,
].filter(Boolean).join('\n')

const SCHEMA = {
  type: 'object',
  properties: {
    link: { type: 'number' },
    changes: { type: 'array', items: { type: 'object', properties: {
      id: { type: 'string' }, what: { type: 'string' } }, required: ['id', 'what'] } },
    predictions: { type: 'array', items: { type: 'object', properties: {
      item: { type: 'string' }, outcome: { type: 'string', enum: ['held', 'failed', 'partly held', 'no prediction'] }, note: { type: 'string' } },
      required: ['item', 'outcome', 'note'] } },
    stale: { type: 'array', items: { type: 'object', properties: {
      file: { type: 'string' }, said: { type: 'string' }, now: { type: 'string' }, source: { type: 'string' } },
      required: ['file', 'said', 'now', 'source'] } },
    state: { type: 'array', items: { type: 'object', properties: {
      quote: { type: 'string' }, new_text: { type: 'string' }, why: { type: 'string' } }, required: ['quote', 'new_text', 'why'] } },
    problems: { type: 'array', items: { type: 'string' } },
    check: { type: 'string', description: 'the last lines of f7 chain check and of test_chain' },
  },
  required: ['link', 'changes', 'predictions', 'stale', 'state', 'problems', 'check'],
}

phase('Integrate')
return await pipeline(LINKS, L => agent(prompt(L), { label: `integrate:link${L.n}`, phase: 'Integrate', schema: SCHEMA }))
