export const meta = {
  name: 'chain-round-4c',
  description: 'Fold the last queued cross-link items into each free chain link, then have a second agent refute every change at its source',
  phases: [
    { title: 'Fold', detail: 'one agent per link: apply the queued items not yet done, verified at their sources, within the link budget' },
    { title: 'Check', detail: 'a second agent per link tries to refute each change and fixes what is wrong' },
  ],
}

const LINKS = args.links
const BRIEF = args.briefFile

const RULES = [
  `How to change the link (the chain's rules are in CLAUDE.md and chain/README.md, in your context):`,
  `- New data: one D line per fact, at the next free number (python3 /home/user/Compiler/kit/f7.py --no-log chain link N shows the numbers; never reuse an ID). Fact: what the source says, no more, in plain words. Label: [F7] (the owner's phone's own logs; name whose phone otherwise), [8E], [other], [doc], [vendor], [report], [inferred], [lead]. Source: the URL or repository path with the commit, section or lines, and 'read 3 Dec 2026'. Never cite a scratchpad, /tmp or /root path; leave out third parties' personal account names.`,
  `- A line that new evidence overturns keeps its ID and text and is marked "**Replaced by X.** Was: ..." or "**Partly replaced by X.**" (data), or gets its Status changed with the reason (conclusions); the lines that rest on it then name the new line (python3 /home/user/Compiler/kit/f7.py --no-log chain uses ID lists them). An answered open item starts its missing-data cell with "**Answered by X (desk read, 3 Dec).**" or "**Partly answered by X (3 Dec):**"; its We expect keeps the prediction word for word, followed by "Held:" or "Failed:" and one sentence.`,
  `- Never duplicate a line: search with python3 /home/user/Compiler/kit/f7.py --no-log chain find WORDS first. Menu paths exactly as the app shows them.`,
  `- Budget: the link must stay at or under 57,344 bytes (wc -c). Most links are within a few hundred bytes of it. To make room, first shorten wordy lines of this link (the chain states facts, not their story); if that is not enough, move detail into the report section the line cites: append it at the end of that report under a heading "Added 3 Dec 2026 (chain link N)" (create the heading once per report, or add to it if this link already has one), and leave the line its fact, label and source. Never drop a fact a line rests on, never shorten a Source cell below the path, section and date. Other agents are fixing statements inside the reports right now: re-read a report right before you append, touch nothing in it but your own section, and never edit chain links other than yours, research/STATE.md, research/STALE-FIXED.md, README.md, kit files or patch files (report what they need instead).`,
  `- Sources you can read from here: the repository; GameNative's code in a blobless clone at <scratch>/desk/O16-2/repo (git show <commit>:<path>; avoid whole-tree git grep) and a small-blob clone at .../desk/O16-2/q2/gn-small for tree-wide searches (commits: v1.4.1 = 14c590537e29b0e31a02a69490e464db48ec7f53, the moved 1.4.2 prerelease tag f674209e7dc2130f4f1495d51a1d7cb7da7550b1); Banana Native v0.3.54 at <scratch>/i3-src/bn (cite it as "Banana Native v0.3.54 (41b24b42ee), <path> lines N-M, read 3 Dec 2026"). Cite upstream repositories, never these local paths. git ls-remote, git clone, raw.githubusercontent.com and release downloads work; github.com pages and the GitHub API for other repositories are refused (the mcp__OpenResearch10__fetch tool, found with ToolSearch, can read public web pages). python3 /home/user/Compiler/kit/f7.py --no-log chain read ID prints a line's cited section.`,
  `- When done: cd /home/user/Compiler && python3 kit/f7.py --no-log chain check must report no fault in your link; cd kit/tests && F7_LOG_DIR=/tmp/f7-logs-4c-N python3 -m unittest test_chain must pass except for faults in other links (other agents are editing links 9, 12, 16, 17 and 19 and others of this round).`,
].join('\n')

const foldPrompt = (L) => [
  `You fold the last queued items into link ${L.n} of this project's chain of thought, chain/${L.file}. Today (3 Dec 2026) every line of this link was checked at its source and then had the desk reads and the exam's fixes folded in; keep that standard.`,
  `The items: read ${BRIEF}, key "${L.n}": a list of bullets queued for this link on 3 Dec by the other links' fold-ins, their checkers and the stale passes. Each starts with the section it came from in [brackets], which names the commit it followed. Many were queued before this link's last round, which may already have done them: for each, check the link as it stands (chain show ID, chain find) first; if it is done, say so and change nothing. A bullet that names several links is shared: do only this link's part, and report the rest. Optional bullets ("could", "may", "only if room") are for you to judge: do them only where the source holds the new text and the budget allows.`,
  `For each item you act on: confirm the new text at its source before you write it (the chain line it names, the code at the named commit, the report section), then change the link. If the source does not hold it, do not write it: report it.`,
  RULES.replace(/link N/g, `link ${L.n}`).replace(/4c-N/g, `4c-${L.n}`),
  `Return every change (ID and what changed), the predictions whose outcome you recorded (Held/Failed), the statements in reports or kit files that are now stale (file, said, now, source), the lines of research/STATE.md that need to change (quote and new text), and the problems you could not settle, with the items you found already done.`,
].join('\n')

const checkPrompt = (L, folded) => [
  `A first agent has just folded queued items into link ${L.n} of this project's chain of thought, chain/${L.file}; its edits are uncommitted (git diff chain/${L.file} shows them; any report section headed "Added 3 Dec 2026 (chain link ${L.n})" is its too). Its report is below. Your job is to refute it: check every change at its source, with the default that a change is wrong until the source shows it right.`,
  `For each change: does the new or changed line say exactly what its source holds (the code at the named commit, the report section, the chain line it names)? Is the label right? Is a menu path the app's own wording? Did it overstate or drop a qualifier? Did it break a line that rests on the changed one (chain uses ID)? Was an overturned line marked rather than rewritten, and a prediction kept word for word? Did it duplicate a line that already exists? Did moved detail land in the right report section, intact? Did it skip an item it should have done (the items are in ${BRIEF}, key "${L.n}")? Fix what is wrong in place.`,
  RULES.replace(/link N/g, `link ${L.n}`).replace(/4c-N/g, `4c-${L.n}c`),
  `Return: how many changes you checked, each fix you made (ID, what was wrong, what it says now), the corrected lists of stale report statements and STATE.md lines (ready to use), the problems left open, and the last lines of chain check and test_chain.`,
  ``,
  `The first agent's report:`,
  typeof folded === 'string' ? folded : JSON.stringify(folded),
].join('\n')

const FOLD_SCHEMA = {
  type: 'object',
  properties: {
    link: { type: 'number' },
    changes: { type: 'array', items: { type: 'object', properties: { id: { type: 'string' }, what: { type: 'string' } }, required: ['id', 'what'] } },
    already_done: { type: 'array', items: { type: 'string' } },
    predictions: { type: 'array', items: { type: 'object', properties: {
      item: { type: 'string' }, outcome: { type: 'string', enum: ['held', 'failed', 'partly held', 'no prediction'] }, note: { type: 'string' } },
      required: ['item', 'outcome', 'note'] } },
    stale: { type: 'array', items: { type: 'object', properties: {
      file: { type: 'string' }, said: { type: 'string' }, now: { type: 'string' }, source: { type: 'string' } }, required: ['file', 'said', 'now', 'source'] } },
    state: { type: 'array', items: { type: 'object', properties: {
      quote: { type: 'string' }, new_text: { type: 'string' }, why: { type: 'string' } }, required: ['quote', 'new_text', 'why'] } },
    moved: { type: 'array', items: { type: 'string' }, description: 'report sections you appended detail to' },
    problems: { type: 'array', items: { type: 'string' } },
    check: { type: 'string' },
  },
  required: ['link', 'changes', 'already_done', 'predictions', 'stale', 'state', 'moved', 'problems', 'check'],
}
const CHECK_SCHEMA = {
  type: 'object',
  properties: {
    link: { type: 'number' },
    checked: { type: 'number' },
    fixes: { type: 'array', items: { type: 'object', properties: { id: { type: 'string' }, wrong: { type: 'string' }, now: { type: 'string' } }, required: ['id', 'wrong', 'now'] } },
    stale: { type: 'array', items: { type: 'object', properties: {
      file: { type: 'string' }, said: { type: 'string' }, now: { type: 'string' }, source: { type: 'string' } }, required: ['file', 'said', 'now', 'source'] } },
    state: { type: 'array', items: { type: 'object', properties: {
      quote: { type: 'string' }, new_text: { type: 'string' }, why: { type: 'string' } }, required: ['quote', 'new_text', 'why'] } },
    problems: { type: 'array', items: { type: 'string' } },
    check: { type: 'string' },
  },
  required: ['link', 'checked', 'fixes', 'stale', 'state', 'problems', 'check'],
}

return await pipeline(
  LINKS,
  (L) => agent(foldPrompt(L), { label: `fold4c:link${L.n}`, phase: 'Fold', schema: FOLD_SCHEMA }),
  (folded, L) => agent(checkPrompt(L, folded), { label: `check4c:link${L.n}`, phase: 'Check', schema: CHECK_SCHEMA })
    .then((checked) => ({ link: L.n, folded, checked })),
)