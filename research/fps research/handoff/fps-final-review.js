export const meta = {
  name: 'fps-research-final-review',
  description: 'Final pass over the FPS research folder: adversarial review of the action plan and READMEs, then cross-report consistency and a cold-reader walk-through',
  phases: [
    { title: 'Review', detail: 'adversarial reviewers for the action plan and for the two README files' },
    { title: 'Consistency', detail: 'one reader of all eight reports who finds and fixes contradictions between them' },
    { title: 'Walk-through', detail: 'one cold reader who follows the action plan as the owner would and reports what cannot be done as written' },
  ],
}

const ROOT = '/home/user/Compiler'
const FOLDER = ROOT + '/research/fps research'
const NOTES = FOLDER + '/notes'
const VERIFY = NOTES + '/verification'

// ---------------------------------------------------------------- shared blocks

const QUESTION = `THE COMPILATION
One question: how to MAINTAIN AT LEAST 30 FPS (a floor that holds through a 20-30 minute session, not a cold peak) on a Samsung Galaxy Z Fold 7, US unlocked model SM-F966U1 (Snapdragon 8 Elite for Galaxy, Adreno 830, 12 GB or 16 GB RAM, One UI 9 / Android 17, no root, normally a bare phone with no cooler), in two workloads:
1. "Ocarina" = the 2026 Nintendo Switch 2 remake of The Legend of Zelda: Ocarina of Time, run from the owner's own dump by the Android runner Banana Native (the owner calls this "Ocarina of Time recompiled on native banana").
2. "GTA V" = Grand Theft Auto V story mode (Legacy DX11 edition and Enhanced DX12 edition) in GameNative.
"Games like" these matter too: say where a finding carries over to other Banana Native titles or other PC games in GameNative.
The reader is the owner of the phone and of this repository: technically able (uses adb, builds forks), wants to know what to do, in what order, what to expect, and how sure each statement is. The study was done on 2 December 2026.`

const WHERE = `WHERE THINGS ARE
- Repository: ${ROOT}. Its earlier research is research/01-*.md to research/11-*.md (all dated 30 Nov 2026), with a corrections log in README.md; the measurement kit is in kit/.
- The new folder is "${FOLDER}" (the folder name contains a space: quote paths in shell commands).
- Researchers' notes: ${NOTES}/*.md (one file per angle; ${NOTES}/README.md lists them). The three prior-*.md files are ledgers of what reports 01-11 already said, including the inconsistencies between them.
- Fact-check files: ${VERIFY}/*.verify.md. Each one covers the claims a researcher marked as decisive: a verdict (confirmed, partly-confirmed, refuted, unverifiable), what the source actually says, and the corrected statement to use. ${VERIFY}/README.md lists them and says which notes were not fact-checked.
- The shared conclusions that every report in the folder must agree with are given below under SHARED CONCLUSIONS.`

const EVIDENCE = `EVIDENCE RULES
1. Use only what is in the notes, the fact-check files, the ledgers and the repository's own files. Add no fact from memory and do not browse the web. If something a reader needs is not in the evidence, say that it is not known.
2. Where a fact-check file covers a claim, use its corrected statement and its grade. A refuted claim is not used as evidence (mention it only under "What changes against the earlier reports" when an earlier report relied on it). An unverifiable claim may appear only as a lead, with the words "not re-checked".
3. Every number carries where it was measured and an evidence label. Use exactly these labels, in square brackets, after the statement they qualify:
   [F7] measured on a Galaxy Z Fold 7; [8E] measured on another Snapdragon 8 Elite / Adreno 830 device (name it); [other] measured on different hardware (name it); [doc] read in a project's source, release notes, wiki or official platform documentation; [vendor] a vendor's statement about its own product; [report] a user report without a stated method; [inferred] reasoning from sourced facts, with the working shown; [lead] an unverified lead.
4. Keep apart things that are easy to conflate: Adreno 830 (the Fold 7) vs Adreno 840 vs Adreno 750 and older; GTA V Legacy vs Enhanced; rendered frames vs frame-generated frames; capped vs uncapped runs; cold vs after 20 minutes; fan-cooled devices vs bare phones; a released build vs changes that are merged but unreleased.
5. Never present an estimate as a measurement, and never promise a 30 fps floor that the evidence does not support. Nobody has measured either game on a Fold 7: say so where it matters.
6. Cite sources by URL in a "Sources" section at the end, each with its date, and only sources that the text uses. Take URLs and dates from the notes; do not invent or shorten them.
7. Banana Native has look-alike copies. Name only the project's own home as the notes establish it, tell the reader that copies exist, and do not name or link the copies. Nothing in the report may point to game files, dumps, keys, or ways around DRM or anti-cheat.`

const STYLE = `HOUSE STYLE (match the repository's earlier reports)
- Plain English, British spelling, short sentences, active voice. No first person, no hype, no filler, no rhetorical questions.
- Start with one "# FPS research NN: <title>" heading, then a short block quote giving the date (2 December 2026), the device, what the report covers and the label legend in one line, then "## Bottom line" with 5-10 bullets a reader can act on.
- Numbered "## " sections after that. Tables for comparisons and for settings (columns such as: setting as the app shows it, where it is, value to use, measured effect, evidence). Exact setting names as the apps show them, in bold. Commands in code blocks.
- End with these sections, in this order: "## What changes against the earlier reports" (a table: earlier statement, where it was made, what holds now, evidence), "## Open questions and what would settle them", "## Sources".
- Link other reports in this folder by file name (for example [report 02](02-fold-7-heat-power-and-samsung-limits.md)), the notes as notes/<file>.md, and earlier reports as ../NN-<name>.md. Use only links to files that exist or that are in the file list below.
- Length: about 2,500-4,000 words. Completeness matters for settings, numbers and caveats; do not pad, and send the reader to the notes file for the long tables.`

const FILES = `FILES IN THE FINISHED FOLDER (for cross-references)
- README.md: entry point and summary
- 01-action-plan.md: what to do, in order, for both games
- 02-fold-7-heat-power-and-samsung-limits.md
- 03-ocarina-of-time-in-banana-native.md
- 04-gta-v-in-gamenative.md
- 05-frame-pacing-frame-generation-upscaling.md
- 06-memory-and-platform-stability.md
- 07-proving-a-30-fps-floor.md
- 08-claims-ledger.md: every decisive claim with its fact-check verdict
- notes/ (researchers' notes) and notes/verification/ (fact-check files)`


const BRIEF_FILE = '/home/user/Compiler/research/fps research/handoff/shared-conclusions.md'
const BRIEF = 'SHARED CONCLUSIONS\nThe folder-wide position after the fact-check is in the file ' + BRIEF_FILE + ' . Read it in full first: it is part of your instructions. It is a working file, so no report may link to it.'

const REVIEW_SCHEMA = {
  type: 'object',
  properties: {
    files: { type: 'array', items: { type: 'string' } },
    verdict: { type: 'string', enum: ['sound-after-fixes', 'needs-author'] },
    claims_checked: { type: 'number' },
    fixes: { type: 'array', items: { type: 'object', properties: { file: { type: 'string' }, what: { type: 'string' }, why: { type: 'string' }, evidence: { type: 'string' } }, required: ['what', 'why'] } },
    unresolved: { type: 'array', items: { type: 'string' } },
  },
  required: ['verdict', 'fixes', 'unresolved'],
}

const WALK_SCHEMA = {
  type: 'object',
  properties: {
    blockers: { type: 'array', items: { type: 'object', properties: { where: { type: 'string' }, problem: { type: 'string' }, suggestion: { type: 'string' } }, required: ['where', 'problem'] } },
    unclear: { type: 'array', items: { type: 'object', properties: { where: { type: 'string' }, problem: { type: 'string' }, suggestion: { type: 'string' } }, required: ['where', 'problem'] } },
    missing_warnings: { type: 'array', items: { type: 'string' } },
    good: { type: 'array', items: { type: 'string' } },
  },
  required: ['blockers', 'unclear', 'missing_warnings'],
}

const REVIEW_METHOD = `METHOD
1. Read the fact-check files that bear on the text (${VERIFY}/*.verify.md), then the text under review. List every statement that carries a number, a version, a date, a setting name, a menu path, a command or a recommendation.
2. Trace each one to the notes or fact-check files (Grep for the number, the claim id or a keyword), or to the report in this folder that it summarises. Check the number and unit; the device and its GPU; the label ([8E] must not sit on an Adreno 840, Adreno 740 or Dimensity result, and [F7] only on a Fold 7 measurement); the date; the conditions; and that fact-check verdicts were applied.
3. Check the reasoning: each [inferred] step must follow from what it cites; recommendations must be no stronger than their evidence; nothing may promise a 30 fps floor that the evidence does not support; estimates must not read as measurements.
4. Check that a reader can act on it: setting names and menu paths as the notes give them, commands exact, risks stated next to any step that adds heat, changes system settings or needs a reinstall.
5. Check house style, that every relative link points to a file that exists, and that nothing names or links a look-alike copy of Banana Native or points to game files, dumps, keys, or ways around DRM or anti-cheat.
6. Fix the files in place with Edit. Correct or remove what fails; add a missing caveat or decisive fact from the evidence where its absence would mislead. Do not rewrite passages that are sound, do not add facts that are not in the evidence, do not browse the web, and do not touch any file other than the ones named as under review.
7. Return "files", "verdict", "claims_checked", "fixes" (file, what, why, evidence) and "unresolved".`

const planPrompt = [
  'You are the adversarial reviewer of the action plan of a research compilation. Find and fix everything in it that the evidence does not support. Return data, not a chat reply.',
  QUESTION, WHERE, BRIEF, EVIDENCE, STYLE, FILES,
  `UNDER REVIEW: ${FOLDER}/01-action-plan.md (the only file you may edit). It was written by the study's lead from the shared conclusions, so check it against the notes and fact-check files themselves, not only against those conclusions. It is deliberately shorter than the house length and has no "What changes" or "Sources" section: it points to reports 02-07 for evidence, so every step must be backed by one of them or by the notes. Reports 02-07 in the same folder are being finished by other agents: read them, but do not edit them.`,
  REVIEW_METHOD,
].join('\n\n')

const readmePrompt = [
  'You are the adversarial reviewer of two README files of a research compilation. Find and fix everything in them that the evidence does not support. Return data, not a chat reply.',
  QUESTION, WHERE, BRIEF, EVIDENCE, STYLE, FILES,
  `UNDER REVIEW (the only files you may edit):
1. ${FOLDER}/README.md: the folder's entry page (short answer, file table, how the study was done, what changes in the earlier reports).
2. ${ROOT}/README.md: the repository's main page. Review ONLY the parts this study added: the section "FPS research (2 December 2026)" with its table, the sentence added to the corrections log's introduction, and the corrections-log rows whose "Corrected by" column starts with "FPS". Run "git diff README.md" in ${ROOT} to see exactly what was added. For each added corrections-log row check three things: that the earlier assumption really is in the reports or kit files named under "Made in" (Grep ${ROOT}/research/*.md and ${ROOT}/kit, and use the ledgers notes/prior-*.md); that the current position matches the fact-checked evidence; and that the FPS report named under "Corrected by" covers it. Do not change any other line of that file.
The counts on both pages (16 angles, 752 claims, 192 decisive, 97 confirmed, 93 corrected, 1 refuted, 1 not confirmed) must match ${FOLDER}/08-claims-ledger.md.`,
  REVIEW_METHOD,
].join('\n\n')

const consistencyPrompt = [
  'You are the consistency editor of a research compilation of eight reports. Find the places where the reports contradict each other and fix them. Return data, not a chat reply.',
  QUESTION, WHERE, BRIEF, EVIDENCE, STYLE, FILES,
  `YOUR TASK
Read all of these in full: ${FOLDER}/README.md, 01-action-plan.md, 02-fold-7-heat-power-and-samsung-limits.md, 03-ocarina-of-time-in-banana-native.md, 04-gta-v-in-gamenative.md, 05-frame-pacing-frame-generation-upscaling.md, 06-memory-and-platform-stability.md and 07-proving-a-30-fps-floor.md (08-claims-ledger.md is generated: do not edit it).
Build a table of every fact, number, setting name, menu path, command, threshold and recommendation that appears in more than one report, and compare the versions. Typical trouble spots: the stress-test range and median; the watt budget and its bands; the 30-against-40 cap advice and the adaptive ladder; what "VSync Half" does; Banana Native's cap list, default cap and the frame-time line for 30 fps; the Kokiri, Hyrule Field and Castle Town figures and which device they come from; GPU clock steps; the memory limiter's numbers and which Android base they belong to; firmware build names; the definition of a late frame and the pass thresholds; version numbers and dates of Banana Native, GameNative, FEX, DXVK and VKD3D; evidence labels on the same fact; and the names of settings.
For each disagreement decide which version is right from the fact-check files and notes (not by majority), and fix the other reports with Edit at the point of least change. Where the reports are consistent but one of them repeats at length what another report owns, leave it: do not restructure. Also fix every broken relative link and every reference to a section number that does not exist in the target report. Do not add new facts and do not browse the web.
Return "files" (those you edited), "verdict", "claims_checked" (facts compared), "fixes" (file, what, why, evidence) and "unresolved" (disagreements you could not settle from the evidence).`,
].join('\n\n')

const walkPrompt = [
  'You are a cold reader testing an action plan. You play the owner of the phone. Report problems; do not edit any file. Return data, not a chat reply.',
  QUESTION,
  `YOUR TASK
Read ${FOLDER}/README.md and then ${FOLDER}/01-action-plan.md as the owner would, with a Galaxy Z Fold 7, a computer with adb, Banana Native and GameNative installed, and no other knowledge of this study. Follow the plan from the first step to the last and, at each step, ask: could I do this right now from what is written here and in the report it points to (open reports 02-07 in the same folder when the plan sends you there)? You may also read ${ROOT}/kit/README.md, because the plan refers to the kit.
Report:
- "blockers": steps that cannot be carried out as written (a command that needs a value the reader is never told how to find, such as a package name; a menu path that the plan or the reports give in two different forms; a step that depends on a tool or setting never introduced; an instruction whose order would spoil a later measurement).
- "unclear": steps a careful reader could misread, terms never explained (for example "throttle dot", "frame step", "pass 4"), thresholds given without saying how to read the number, and places where the plan and a report disagree.
- "missing_warnings": steps that add heat, change a system setting, reinstall an app, risk saves or data, or lower security, and that carry no warning or no way to undo.
- "good": up to five things that work well and should not be changed.
For each item say where it is (section and the words it starts with) and suggest the smallest fix. Do not check facts against sources: other reviewers do that. Do not browse the web.`,
].join('\n\n')

const FALLBACK_MODEL = 'opus'
const fallbacks = []
async function robustAgent(prompt, opts) {
  const first = await agent(prompt, opts)
  if (first) return first
  log('"' + opts.label + '" returned nothing on the session model; retrying once on ' + FALLBACK_MODEL)
  fallbacks.push(opts.label)
  return agent(prompt, Object.assign({}, opts, { model: FALLBACK_MODEL, label: opts.label + ' [' + FALLBACK_MODEL + ']' }))
}

phase('Review')
// the two reviewers edit different files, so they can run side by side
const [plan, readme] = await parallel([
  () => robustAgent(planPrompt, { label: 'review:action-plan', phase: 'Review', schema: REVIEW_SCHEMA }),
  () => robustAgent(readmePrompt, { label: 'review:readmes', phase: 'Review', schema: REVIEW_SCHEMA }),
])

// barrier on purpose: the consistency editor edits the same files, so it must start after the reviewers have finished
// the cold reader only reads, so it can run beside the consistency editor
const [consistency, walk] = await parallel([
  () => robustAgent(consistencyPrompt, { label: 'consistency', phase: 'Consistency', schema: REVIEW_SCHEMA }),
  () => robustAgent(walkPrompt, { label: 'walk-through', phase: 'Walk-through', schema: WALK_SCHEMA }),
])

return { ran_on_fallback_model: fallbacks, plan, readme, consistency, walk }
