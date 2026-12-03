export const meta = {
  name: 'stale-fifth-pass',
  description: 'Fix the statements the late fold-ins, the exam graders and the fourth pass\'s checkers found stale in reports and kit files, then check every edit at its source',
  phases: [
    { title: 'Apply', detail: 'one agent per group of files: re-read each spot, confirm at its source, correct in place' },
    { title: 'Check', detail: 'a second agent per group tries to refute each edit at its source and fixes what is wrong' },
  ],
}

const S = '<scratch>'
const BRIEF = S + '/chainwork/stale5-split.json'
const GN = [S + '/desk/O16-2/repo (blobless clone of GameNative: git show <commit>:<path> works; avoid whole-tree git grep, which fetches blobs one by one)',
            S + '/desk/O16-2/q2/gn-small (a small-blob clone for tree-wide searches)',
            S + '/gn/14c5905, ' + S + '/gn/645da3f, ' + S + '/gn/f674209 (extracted sources at those commits)'].join('; ')
const BN = S + '/i3-src/bn (Banana Native v0.3.54, the tagged commit 41b24b42ee94b833e90d25be37cd73d75e5926d5, from its public mirror; cite it as the chain does: "Banana Native v0.3.54 (41b24b42ee, public mirror github.com/Kaoz625/BananaNative), <path> lines N-M, read 3 Dec 2026")'

const OWN = {
  A1: 'banana/** (but never banana/patches/*, banana/pins.env, banana/picks.tsv or banana/scripts/*: those are build inputs), research/12-fold7-heat-fix/**, research/13-banana-native/**, research/objects/**, kit/manifests/oot-switch2.json, kit/manifests/templates/switch2-runner.json, research/06-switch-2-games-natively-alongside-windows-stack.md, research/07-closing-open-challenges-banana-anka.md, research/fps/01-action-plan.md, research/fps/02-fold-7-heat-power-and-samsung-limits.md, research/fps/03-ocarina-of-time-in-banana-native.md, research/fps/notes/ocarina-banana-state.md and its verification file',
  A2: 'research/13-fold7-firmware-and-android/**, research/fps/07-proving-a-30-fps-floor.md, research/fps/08-claims-ledger.md, research/11-claude-fact-check-of-gemini-f7rk-unified.md, kit/README.md, kit/f7kit/nfl.py, kit/manifests/soh-oot-n64.json, kit/manifests/nfl-street-reborn.json, kit/manifests/templates/gamecube-dolphin.json',
  B1: 'research/adreno-830/**',
  B2: 'research/02-cutting-edge-fixes-build-vs-use-roadmap.md, research/03-running-recompiled-ports-and-open-questions.md, research/fps/05-frame-pacing-frame-generation-upscaling.md, research/fps/06-memory-and-platform-stability.md, research/fps/notes/** except ocarina-banana-state.md, gtav-*.md, gap-gtav-enhanced.md and their verification files, research/turnip-adreno830/**, research/upstream-dxvk/**, research/vulkan/**',
  C: 'research/gamenative/**, research/13-wine-proton/**, research/05-day-one-system-for-new-recompilations.md, research/fps/04-gta-v-in-gamenative.md, research/fps/notes/gtav-*.md, research/fps/notes/gap-gtav-enhanced.md and their verification files (research/fps/notes/verification/gtav-*.verify.md, gap-gtav-enhanced.verify.md), kit/gamenative/** (but never kit/gamenative/patches/*), kit/wine/** (but never kit/wine/patches/*), kit/manifests/gtav-legacy.json, kit/manifests/templates/gamenative-x64.json',
}
const GROUPS = [
  { key: 'A1', name: 'Banana Native, Ocarina, heat and the objects pages' },
  { key: 'A2', name: 'report 13 firmware, FPS 07 and 08, report 11, the kit README, NFL Street and Ship of Harkinian files' },
  { key: 'B1', name: 'the Adreno 830 report and its notes' },
  { key: 'B2', name: 'reports 02 and 03, FPS 05 and 06, the FPS notes, Turnip, DXVK and Vulkan reports' },
  { key: 'C', name: 'GameNative reports, Wine and Proton, report 05, FPS 04 and the GTA V notes, the GameNative and Wine kit files' },
]
const ownership = Object.keys(OWN).map(k => `${k}: ${OWN[k]}`).join('\n')

const RULES = [
  'House style for a correction in a report: keep the claim where the page has a correction convention, and add right after it "*Corrected 3 Dec 2026 (source):* what is true now", or rewrite the sentence and append "(*corrected 3 Dec 2026*, source)" where the page already does that. Plain words, the result first, exact menu paths as the app shows them. Label any figure not from the Fold 7\'s own logs ([F7] only for the owner\'s phone\'s own logs; [8E], [other], [doc], [vendor], [report], [inferred], [lead] otherwise). If the page opens with a note like "N statements below were overturned", raise N by the number of statements you overturn on that page.',
  'Never cite a scratchpad, /tmp or /root path in the repository; cite the upstream repository, commit and file (and lines) instead, or the chain line (e.g. "chain D13.56"). Leave out third parties\' personal account names in prose, and never add a local clock time or time zone next to a public CI run.',
  `File ownership. Five agents run at once, one per group, and each may edit only its own group's files:\n${ownership}\nIf an item, or your search for the same claim, lands in a file of another group or of no group, do not edit it: report it as a problem with the file, place and fix. Do not edit chain/, research/STATE.md, research/STALE-FIXED.md, the root README.md, .github/workflows/* or any patch file; return the rows those need instead.`,
  'Other agents are folding evidence into chain links right now (links 12, 14, 16, 17, 18 and 19). They may add a section headed "Added 3 Dec 2026 (chain link N)" at the end of a report: that section is not yours, leave it alone. Re-read a file right before each edit, since another agent may have changed it. A chain line you cite may be mid-edit: print it with python3 /home/user/Compiler/kit/f7.py --no-log chain show ID (chain read ID prints its cited section); if an ID is missing, cite the item\'s own source instead and report it.',
  'Items marked CANDIDATES are searches: fix only where a page still says the claim. Items marked optional or "a suggestion" are for you to judge: do them only where the source holds the new text and the page reads better for it. If a spot already carries a 3 Dec correction that says the same, leave it and say so.',
  'A kit file (kit/manifests/*.json, kit/f7kit/*.py) must stay valid and its tests must pass: cd /home/user/Compiler && python3 kit/f7.py --no-log validate; cd kit/tests && F7_LOG_DIR=/tmp/f7-logs-s5 python3 -m unittest (failures that name chain/ links other agents are editing are not yours). Read the kit README and the tests before changing a manifest field\'s shape.',
  'Sources you can read from here. GameNative code: ' + GN + '. Commits: v1.4.1 = 14c590537e29b0e31a02a69490e464db48ec7f53; the moved 1.4.2 prerelease tag = f674209e7dc2130f4f1495d51a1d7cb7da7550b1; the tag on 2 Dec = 645da3f. Banana Native: ' + BN + '. raw.githubusercontent.com, git ls-remote, git clone and GitHub release downloads work from here; github.com pages and the GitHub API for other repositories are refused.',
]

const applyPrompt = (g) => [
  `You fix stale statements in this project's reports and kit files (group ${g.key}: ${g.name}). Today is 3 Dec 2026. The chain of thought under chain/ was checked line by line today at its sources and then had the desk reads, the exam's grading and the other links' checks folded in; where a report disagrees with a standing chain line or with the code, the report is stale.`,
  `Your items: read ${BRIEF}, key "${g.key}" (a JSON list). Each item has file (with the places), said (the stale claim), now (what is true), source, and from (who found it). Some items name several files or places; cover each place named that your group owns, and search each named file for the same claim elsewhere.`,
  `For each item: open the file and find the place (line numbers may have shifted); confirm the "now" at its source (the chain line, the code at the named commit, the release file) before you write it, and write only what the source holds; then correct the place. If the source does not hold the "now", do not write it: report the item as a problem with what you found.`,
  ...RULES,
  `Return: every edit (file, place, what it said, what it says now, the source you checked); the rows for research/STALE-FIXED.md (| file and places | said | now |) and, for a claim that overturns what an earlier report concluded, a row for the corrections log in README.md (| assumption | made in | corrected by | current position |); and the items you could not settle, with why.`,
].join('\n')

const checkPrompt = (g, applied) => [
  `A first agent has just corrected stale statements in this project's reports and kit files (group ${g.key}: ${g.name}); its edits are uncommitted in the working tree (git diff shows them, among other agents' edits, which are not yours). Its report is below. Your job is to refute it: check every edit at its source, with the default that an edit is wrong until the source shows it right.`,
  `For each edit: is the new text exactly what the source holds (the code at the named commit, the chain line, the release file)? Is the label right? Is the menu path the app's own wording? Did it overstate or drop a qualifier? Did it break the page's style or its opening count of overturned statements? Did it miss a place the item named (search each named file again for the same claim)? Did it edit a file outside its group? Fix what is wrong in place. Also check the proposed rows for STALE-FIXED and the corrections log, and correct them in your answer (do not write those files).`,
  `The items it was given are in ${BRIEF}, key "${g.key}".`,
  ...RULES,
  `Run the kit tests at the end and report the result.`,
  `Return: what you checked (count), each fix you made (file, place, what was wrong, what it says now), the corrected rows (STALE-FIXED and corrections log, ready to paste), and the problems left open.`,
  ``,
  `The first agent's report:`,
  typeof applied === 'string' ? applied : JSON.stringify(applied),
].join('\n')

const APPLY_SCHEMA = {
  type: 'object',
  properties: {
    edits: { type: 'array', items: { type: 'object', properties: {
      file: { type: 'string' }, place: { type: 'string' }, said: { type: 'string' }, now: { type: 'string' }, source: { type: 'string' } },
      required: ['file', 'place', 'said', 'now', 'source'] } },
    stale_rows: { type: 'array', items: { type: 'string' } },
    log_rows: { type: 'array', items: { type: 'string' } },
    problems: { type: 'array', items: { type: 'string' } },
  },
  required: ['edits', 'stale_rows', 'log_rows', 'problems'],
}
const CHECK_SCHEMA = {
  type: 'object',
  properties: {
    checked: { type: 'number' },
    fixes: { type: 'array', items: { type: 'object', properties: {
      file: { type: 'string' }, place: { type: 'string' }, wrong: { type: 'string' }, now: { type: 'string' } },
      required: ['file', 'place', 'wrong', 'now'] } },
    stale_rows: { type: 'array', items: { type: 'string' } },
    log_rows: { type: 'array', items: { type: 'string' } },
    tests: { type: 'string' },
    problems: { type: 'array', items: { type: 'string' } },
  },
  required: ['checked', 'fixes', 'stale_rows', 'log_rows', 'tests', 'problems'],
}

const results = await pipeline(
  GROUPS,
  (g) => agent(applyPrompt(g), { label: `apply5:${g.key}`, phase: 'Apply', schema: APPLY_SCHEMA }),
  (applied, g) => agent(checkPrompt(g, applied), { label: `check5:${g.key}`, phase: 'Check', schema: CHECK_SCHEMA })
    .then((checked) => ({ group: g.key, applied, checked })),
)
return results