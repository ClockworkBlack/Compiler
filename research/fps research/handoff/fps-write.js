export const meta = {
  name: 'fps-research-write',
  description: 'Write FPS research reports from the fact-checked notes, then have an adversarial reviewer check every claim and fix the file',
  phases: [
    { title: 'Write', detail: 'one writer per report, working from the notes and the fact-check files' },
    { title: 'Review', detail: 'one adversarial reviewer per report, who checks every claim against the evidence and fixes the file' },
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

// ---------------------------------------------------------------- the reports

const DOCS = {
  '02': {
    file: '02-fold-7-heat-power-and-samsung-limits.md',
    title: 'The Fold 7 as a heat and power problem, and what Samsung\'s software does to a sideloaded game',
    inputs: ['device-fold7-thermal-envelope', 'device-samsung-software-levers', 'device-cooling-charging', 'gap-power-budget', 'prior-device'],
    alsoRead: ['kit/README.md (what the bench records)'],
    outline: `1. What the hardware can sustain: the cooling hardware (no vapour chamber), one table of every published stress run with test name, best loop, lowest loop, stability and conditions, the time course of the fall, the temperature ceiling, the conflicting CPU data, and the watt budget if the power notes give one.
2. The headroom rule: how much cold capacity a scene needs to hold a 30, 40 or 20 fps cap once the phone is hot, with the working shown and its limits stated (it is inferred; a capped load is not a stress test; CPU-bound and GPU-bound scenes differ).
3. Heat or policy: Samsung's clock clamp on sideloaded launchers (what was measured, on which devices, what did not lift it), how it differs from thermal throttling, and the no-root reads that tell the two apart on the owner's phone.
4. Software switches: one table of every Samsung and Android switch found (name as shown, where it is, what it does, evidence, and a verdict of use, test, or skip), followed by short notes on the ones that matter: adding the app as a game, the per-game frame cap, the refresh-rate setting for games, the Android game-mode frame cap over adb, the Samsung Performance SDK and its limits, Thermal Guardian, the Good Lock clock limiter. Name the popular tips that are myths or unproven.
5. Coolers: the measured effects on comparable phones in one table, where a cooler must sit on this phone and why, how it can be mounted folded and unfolded, risks, and the inferred size of the gain.
6. Charging: battery play, bypass charging and its exact conditions, the battery-protection limit as a pass-through, and what is measured about each.
7. Passive measures and posture: room temperature, case, brightness, folded against unfolded, with what is measured and what is not.`,
  },
  '03': {
    file: '03-ocarina-of-time-in-banana-native.md',
    title: 'Ocarina of Time (Switch 2) in Banana Native: what holds 30 fps and what does not',
    inputs: ['ocarina-banana-state', 'ocarina-measurements', 'ocarina-adreno830-driver-mesh', 'cross-framegen-upscaling', 'cross-memory-stability', 'cross-pacing-measurement', 'prior-ocarina'],
    alsoRead: ['kit/manifests/oot-switch2.json (the settings the kit currently records, some of which are now out of date)'],
    outline: `1. Where the project stands: its home, the hand-over, the newest release and what code it really contains, what is merged but unreleased and why that matters for this game, and which build to use today.
2. How the frame rate works in this game: the frame step (60, 30 or 20 fps), the line a frame must stay under to show 30, what a miss looks like, the cap list and which entries are real, the default cap, game speed, and what the real console does.
3. What has been measured on this chip: a scene ladder (scene, device, driver, settings, fps, GPU time, source) separating fan-cooled or large devices from warm thin phones, plus the thermal records and how short they are.
4. Why outdoor scenes sit at 20: where the GPU time goes, how much of it is the mesh-shader fallback, the role of the CPU replay thread and of clocks.
5. The levers, ranked: one table (setting as the app shows it, where it is, value, measured effect, on which device, cost in picture quality, evidence), then notes on the combinations that were measured and on what was measured to do nothing or to hurt.
6. Driver: the Fold 7's stock driver and what it lacks, why the system driver is still the choice, what Turnip and the custom Qualcomm builds did, and how to check which driver really ran.
7. Heat and clocks: what warm Samsung phones did, the GPU clock a trimmed frame needs, "Keep GPU clock up" and when to use it.
8. Session survival in brief (memory kills, the memory-map crash, the unreleased fixes), pointing to report 06.
9. Other runners as a plan B: what each offers that Banana Native lacks, what was measured, and the caveats.
10. What to expect on a Fold 7, scene by scene, bare and cooled, marked as inferred with the working shown.`,
  },
  '04': {
    file: '04-gta-v-in-gamenative.md',
    title: 'GTA V in GameNative: holding 30 fps under translation',
    inputs: ['gtav-gamenative-state', 'gtav-measurements', 'gtav-settings', 'gtav-translation-stack', 'gap-gtav-enhanced', 'cross-pacing-measurement', 'cross-memory-stability', 'cross-framegen-upscaling', 'prior-gtav'],
    alsoRead: ['kit/gamenative/README.md and kit/wine/README.md (the owner\'s activation problem and the kit\'s patches)', 'kit/manifests/gtav-legacy.json (the settings the kit currently records, some of which are now out of date)'],
    outline: `1. Where things stand: the newest release and what is only on master, the defaults GameNative gives an Adreno 830 phone, what starts switched off on a Fold 7, and which edition the owner can start today.
2. What limits the frame rate: the thread and GPU readings that show a CPU-bound game, on which device they were taken, and what that means for which settings can help.
3. What has been measured: one table of every attributable measurement (device, cooling, app, settings, fps, duration), the crowd telemetry and how to read it, the cold-to-sustained ratio on a bare phone, and the inferred expectation for a Fold 7.
4. The cap: 30 against 40, with the one measured comparison and the pacing argument side by side; what the game's own "VSync Half" really does; the adaptive cap's ladder and why its rungs matter; the recommended setting and the A/B that would settle it.
5. Stack settings: one table of every container, FEX, Proton, DXVK and driver setting with evidence of an effect (setting, where it is, value, measured effect and device, evidence), including the ones measured to hurt, and the A/B items that remain.
6. In-game settings: which ones remove CPU work, which only remove GPU work or memory, with a ranked table; the settings file and launch options that matter; how settings silently reset and how to stop it.
7. Session survival: the DXVK memory budget, the launcher's memory burst, 12 GB against 16 GB, child-process limits, pointing to report 06.
8. The Enhanced edition: whether it runs, in which container, what it costs, its own settings, and a first-test protocol for the owner.
9. Frame generation and scaling in GameNative in brief, pointing to report 05.`,
  },
  '05': {
    file: '05-frame-pacing-frame-generation-upscaling.md',
    title: 'Frame pacing, where to cap, and what frame generation and upscaling can and cannot do',
    inputs: ['cross-pacing-measurement', 'cross-framegen-upscaling', 'device-samsung-software-levers', 'gtav-gamenative-state', 'ocarina-banana-state'],
    alsoRead: ['kit/gamenative/README.md (the kit\'s cap-ladder patch)'],
    outline: `1. What a capped 30 looks like on this phone: frame times are quantised, what one missed refresh costs at a 30 cap, at a 40 cap and in Banana Native's frame step, and why an average cannot show it.
2. Refresh-rate facts: which rate the panel may really be in while a game runs (the Android default for games, Samsung's setting, heat), which caps pace evenly in every state and which only at 120 Hz, and how to read the mode.
3. Where to cap, per stack: the limiter in GameNative and how it works, the game's own options, DXVK's limiter, the operating-system cap over adb, Samsung's per-game cap, and Banana Native's own cap; one table with what each does, its evidence and a recommendation.
4. Adaptive caps: GameNative's ladder, the kit's patch, and what Banana Native has and lacks.
5. Frame generation: what it adds and what it costs (GPU time, latency by base rate), the traps specific to these two stacks, what each needs from the user, and a plain verdict for each stack on whether it can help hold a rendered 30, only a displayed 60, or neither.
6. Upscaling and resolution: what resolution is worth in each game and why, and the scaling options that exist.
7. Counting frames honestly: what each measurement source counts when generation or a compositor sits in the path.`,
  },
  '06': {
    file: '06-memory-and-platform-stability.md',
    title: 'Memory and platform stability: what ends a 30-minute session before heat does',
    inputs: ['cross-memory-stability', 'cross-android17-platform', 'ocarina-banana-state', 'device-samsung-software-levers', 'ocarina-adreno830-driver-mesh'],
    alsoRead: ['kit/f7kit/doctor.py (what the kit already checks)'],
    outline: `1. Why memory belongs in a frame-rate study: kills, swap and page faults as causes of frame-rate collapse, with the measured cases.
2. Android 17's per-app memory limit: the tiers and numbers, where both games sit against them, the adb commands that read and lift it, and what is not known for One UI 9.
3. Ocarina on 12 GB and on 16 GB: the measured kills, the settings that exist today, the switches that are merged but unreleased, the memory-map crash, its measured cause and fix, and what to watch in the log.
4. GTA V: the DXVK memory budget, the launcher's helper processes, resolution and texture settings as memory levers.
5. Process and background limits: child-process restrictions, background rules, what persists across reboots.
6. Firmware and platform: the build timeline of the SM-F966U1, the Android base it sits on, what the custom-driver crash really depends on, which paths are exposed, Auto Blocker, sideloading rules, and what Android 17 does and does not add for performance.
7. Two checklists, one for the 12 GB model and one for the 16 GB model, each item with its evidence label, and a short list of what to re-check after every firmware update.`,
  },
  '07': {
    file: '07-proving-a-30-fps-floor.md',
    title: 'Proving a 30 fps floor: definition, tools, protocol and the order of experiments',
    inputs: ['cross-pacing-measurement', 'prior-device', 'device-cooling-charging', 'device-samsung-software-levers', 'gap-power-budget', 'cross-memory-stability', 'gtav-measurements', 'ocarina-banana-state'],
    alsoRead: ['kit/README.md', 'kit/f7kit/stats.py', 'kit/f7kit/bench.py', 'kit/f7kit/thermal.py', 'kit/f7kit/doctor.py', 'kit/manifests/gtav-legacy.json', 'kit/manifests/oot-switch2.json'],
    outline: `1. The definition: a strict and a practical test of "holds at least 30 fps" at a 30 cap on a 120 Hz panel, why average and median frame rate cannot prove it, and how the definition changes for a 40 cap and for Banana Native's frame step.
2. Tools without root: each source of frame data (SurfaceFlinger latency and timestats, the apps' own logs and overlays, the game's built-in benchmark) with what it counts and its blind spots.
3. The kit today: what its bench records and how its verdict is computed, read from the code, and each place where it falls short of a floor test (the pass rule, the default target, the thermal rule, charging over the USB cable, the sign of the power reading, missing clamp diagnostics). Give a concrete list of changes to make, each tied to a file. Do not edit the kit.
4. Day-one reads: the facts to read off the phone once, each with its command and what the answer decides.
5. The run protocol: start temperature, room temperature, charge state, posture, the scene or route for each game, length, what to leave out, how many repeats.
6. The order of experiments: one ranked list across both games of the A/B tests worth running, each with the question, the two arms, the expected size of the effect from the evidence, and what would be decided by the result. Put first the experiments that could change the whole plan.
7. Reading a failed run: a short decision table that tells policy clamp from heat from memory from pacing, from the logs.`,
  },
}

// ---------------------------------------------------------------- schemas

const WRITE_SCHEMA = {
  type: 'object',
  properties: {
    file: { type: 'string' },
    words: { type: 'number' },
    summary: { type: 'string' },
    not_in_evidence: { type: 'array', items: { type: 'string' } },
    disagreements_with_shared_conclusions: { type: 'array', items: { type: 'string' } },
  },
  required: ['file', 'summary'],
}

const REVIEW_SCHEMA = {
  type: 'object',
  properties: {
    file: { type: 'string' },
    verdict: { type: 'string', enum: ['sound-after-fixes', 'needs-author'] },
    claims_checked: { type: 'number' },
    fixes: {
      type: 'array',
      items: {
        type: 'object',
        properties: { what: { type: 'string' }, why: { type: 'string' }, evidence: { type: 'string' } },
        required: ['what', 'why'],
      },
    },
    unresolved: { type: 'array', items: { type: 'string' } },
    disagreements_with_shared_conclusions: { type: 'array', items: { type: 'string' } },
  },
  required: ['file', 'verdict', 'fixes', 'unresolved'],
}

// ---------------------------------------------------------------- prompts

const A = args || {}
const ids = Array.isArray(A.docs) ? A.docs : []
const BRIEF_FILE = '/home/user/Compiler/research/fps research/handoff/shared-conclusions.md'
const brief = 'They are in the file ' + BRIEF_FILE + ' . Read that file in full before anything else: it is part of your instructions. Do not copy it into the report as it stands, and do not link to it (it is a working file).'
if (!ids.length) throw new Error('args.docs (list of report numbers) is required')
ids.forEach(id => { if (!DOCS[id]) throw new Error('unknown report ' + id) })

const inputList = d => d.inputs.map(n => {
  const base = '- notes/' + n + '.md'
  return n.startsWith('prior-') ? base + ' (ledger of the earlier reports)' : base + ' and notes/verification/' + n + '.verify.md (if it exists)'
}).join('\n')

function writePrompt(id) {
  const d = DOCS[id]
  return [
    'You are the writer of one report in a research compilation. Work alone, write the file, and return data, not a chat reply.',
    QUESTION,
    WHERE,
    'SHARED CONCLUSIONS (the folder-wide position; your report gives the detail and the evidence behind its part of it. If your evidence contradicts a point here, write what the evidence says and report the disagreement in your result.)\n' + brief,
    EVIDENCE,
    STYLE,
    FILES,
    `YOUR REPORT: FPS research ${id}: ${d.title}
Output file: ${FOLDER}/${d.file}
Read these in full before writing (paths are relative to "${FOLDER}"):
${inputList(d)}
Also read: ${d.alsoRead.join('; ')}.
Use Grep on the other notes when you need a fact from another angle.
Cover these parts, in this order, as numbered sections after "Bottom line":
${d.outline}`,
    `METHOD
1. Read the fact-check files first, so that you know which claims were corrected or refuted before you read the notes.
2. Build each table from the notes' own tables; keep the numbers exact, with units, device and date.
3. Write the report with the Write tool. Then re-read it once against the evidence rules and fix what breaks them.
4. Return: "file" (the path), "words", a "summary" of 5-8 lines, "not_in_evidence" (things the outline asked for that the evidence does not contain), and "disagreements_with_shared_conclusions".`,
  ].join('\n\n')
}

function reviewPrompt(id, written) {
  const d = DOCS[id]
  return [
    'You are the adversarial reviewer of one report in a research compilation. Your job is to find and fix everything in it that the evidence does not support. Return data, not a chat reply.',
    QUESTION,
    WHERE,
    'SHARED CONCLUSIONS (the folder-wide position the report must agree with, unless the evidence contradicts it; in that case keep what the evidence says and report the disagreement)\n' + brief,
    EVIDENCE,
    STYLE,
    FILES,
    `THE REPORT UNDER REVIEW: FPS research ${id}: ${d.title}
File: ${FOLDER}/${d.file}
Its evidence (paths relative to "${FOLDER}"):
${inputList(d)}
Also: ${d.alsoRead.join('; ')}.
The writer reported: ${JSON.stringify({ summary: written && written.summary, not_in_evidence: written && written.not_in_evidence, disagreements: written && written.disagreements_with_shared_conclusions })}`,
    `METHOD
1. Read the fact-check files, then the report. List every statement that carries a number, a version, a date, a setting name, a menu path, a command or a recommendation.
2. Trace each one to the notes or fact-check files (Grep for the number, the claim id or a keyword). Check the number and unit; the device and its GPU; the label (for example [8E] must not sit on an Adreno 840 or a Dimensity result, and [F7] only on a Fold 7 measurement); the date; the conditions (capped or uncapped, cold or sustained, cooled or bare, frame generation on or off, released or unreleased build); and that fact-check verdicts were applied (refuted claims not used as evidence, unverifiable ones only as leads marked "not re-checked").
3. Check the reasoning: each [inferred] step must follow from what it cites; recommendations must be no stronger than their evidence; nothing may promise a 30 fps floor the evidence does not support; estimates must not read as measurements.
4. Check that a reader can act on it: setting names and menu paths as the notes give them, commands exact, risks stated next to any step that adds heat, changes system settings or needs a reinstall.
5. Check structure and style against the house style, that every link points to a file that exists or is in the file list, and that the Sources section lists exactly the sources the text uses, with dates.
6. Fix the file in place with Edit. Correct or remove what fails; add a missing caveat or a missing decisive fact from the evidence where its absence would mislead. Do not rewrite passages that are sound, do not add facts that are not in the evidence, and do not browse the web.
7. Return: "file"; "verdict" ("sound-after-fixes", or "needs-author" if a section must be rewritten); "claims_checked" (a count); "fixes" (what you changed, why, and the evidence file or claim id); "unresolved" (problems you could not fix from the evidence); and "disagreements_with_shared_conclusions".`,
  ].join('\n\n')
}

// ---------------------------------------------------------------- run

log('Writing reports ' + ids.join(', '))

const FALLBACK_MODEL = 'opus'
const fallbacks = []
async function robustAgent(prompt, opts) {
  const first = await agent(prompt, opts)
  if (first) return first
  log('"' + opts.label + '" returned nothing on the session model; retrying once on ' + FALLBACK_MODEL)
  fallbacks.push(opts.label)
  return agent(prompt, Object.assign({}, opts, { model: FALLBACK_MODEL, label: opts.label + ' [' + FALLBACK_MODEL + ']' }))
}

const out = await pipeline(
  ids,
  id => robustAgent(writePrompt(id), { label: 'write:' + id, phase: 'Write', schema: WRITE_SCHEMA }),
  (written, id) => {
    if (!written) {
      log('Report ' + id + ' was not written; nothing to review')
      return { id, failed: true }
    }
    return robustAgent(reviewPrompt(id, written), { label: 'review:' + id, phase: 'Review', schema: REVIEW_SCHEMA })
      .then(review => ({ id, written, review }))
  }
)

return {
  ran_on_fallback_model: fallbacks,
  reports: out.map((r, i) => {
    const id = ids[i]
    if (!r || r.failed) return { id, failed: true }
    return {
      id,
      file: DOCS[id].file,
      words: r.written.words,
      summary: r.written.summary,
      not_in_evidence: r.written.not_in_evidence || [],
      writer_disagreements: r.written.disagreements_with_shared_conclusions || [],
      review: r.review ? {
        verdict: r.review.verdict,
        claims_checked: r.review.claims_checked,
        n_fixes: (r.review.fixes || []).length,
        fixes: r.review.fixes || [],
        unresolved: r.review.unresolved || [],
        disagreements: r.review.disagreements_with_shared_conclusions || [],
      } : null,
    }
  }),
}
