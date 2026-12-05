export const meta = {
  name: 'chain-exam',
  description: 'Answer each discipline\'s exam questions from the chain alone, then grade the answers at the sources',
  phases: [
    { title: 'Answers', detail: 'a fresh agent answers its discipline\'s questions from the chain alone' },
    { title: 'Grading', detail: 'a grader checks the must-have points at their sources, grades the answers and names what the chain lacks' },
  ],
}

// The exam of chain/exam/ (README.md there has the rules and how to record a sitting).
// args = { disciplines: ["heat", "gpu", ...], set: "both" }
//   disciplines: the keys of questions.md and questions-2.md; omit for all fourteen
//   set: "first" (the 52 of 3 Dec, questions.md), "fresh" (the 15 of 5 Dec, questions-2.md) or "both" (the default)
const FIRST = ['heat', 'gpu', 'turnip', 'vulkan', 'wine', 'dxvk', 'dx12', 'gamenative', 'android', 'switch', 'measurement', 'architecture', 'dolphin']
const ALL = [...FIRST, 'engineering']   // engineering has only the fresh set's two questions
const SET = (args && args.set) || 'both'
const KEYS = ((args && args.disciplines && args.disciplines.length) ? args.disciplines : ALL)
  .filter(k => SET !== 'first' || FIRST.includes(k))
const ROOT = '/home/user/Compiler'
const TOOL = `python3 ${ROOT}/kit/f7.py --no-log chain`

const CAUSES = ['none', 'chain lacks the line', 'staged in chain-inbox, not folded', 'chain line wrong',
  'line exists but was not found', 'reasoning error', 'reference wrong']

const ASCHEMA = {
  type: 'object',
  properties: {
    answers: { type: 'array', items: { type: 'object', properties: {
      set: { type: 'string', enum: ['first', 'fresh'] },
      n: { type: 'number' }, answer: { type: 'string' },
      ids: { type: 'array', items: { type: 'string' }, description: 'the chain lines the answer rests on, staged IDs included' },
      calls: { type: 'number', description: 'tool calls spent on this question' },
      unsure: { type: 'string', description: 'what the chain did not settle, or empty' },
    }, required: ['set', 'n', 'answer', 'ids', 'calls', 'unsure'] } },
  },
  required: ['answers'],
}

const GSCHEMA = {
  type: 'object',
  properties: {
    discipline: { type: 'string' },
    grades: { type: 'array', items: { type: 'object', properties: {
      set: { type: 'string', enum: ['first', 'fresh'] },
      n: { type: 'number' },
      grade: { type: 'string', enum: ['correct', 'partly', 'wrong', 'reference wrong'] },
      missed: { type: 'array', items: { type: 'string' }, description: 'must-have points the answer missed or got wrong' },
      cause: { type: 'string', enum: CAUSES, description: 'the main cause of the misses' },
      causes: { type: 'array', items: { type: 'string', enum: CAUSES }, description: 'the cause of each miss, in the order of missed' },
      fixes: { type: 'array', items: { type: 'object', properties: {
        link: { type: 'number' },
        kind: { type: 'string', enum: ['D', 'L', 'C', 'O', 'S', 'B'] },
        changes: { type: 'string', description: 'the chain or staged ID this corrects or makes findable, or empty for a new line' },
        text: { type: 'string', description: 'the line as it should read' },
        label: { type: 'string', description: '[F7], [8E], [other], [doc], [vendor], [report], [inferred] or [lead]; for L, C and O lines the IDs it rests on' },
        source: { type: 'string', description: 'repository path and section or line, checked by you' },
      }, required: ['link', 'kind', 'changes', 'text', 'label', 'source'] }, description: 'one per miss that the chain should close; none for a reasoning error' },
    }, required: ['set', 'n', 'grade', 'missed', 'cause', 'causes', 'fixes'] } },
    score: { type: 'string', description: 'per set, e.g. "first: 3 correct, 1 partly of 4; fresh: 1 correct of 1"' },
    reference_errors: { type: 'array', items: { type: 'string' }, description: 'where a must-have point is wrong or out of date, with the source' },
  },
  required: ['discipline', 'grades', 'score', 'reference_errors'],
}

const which = (k) => [
  (SET !== 'fresh' && FIRST.includes(k)) ? `the four questions (Q1-Q4) in ${ROOT}/chain/exam/questions.md, in the section whose heading ends in (\`${k}\`)` : '',
  (SET !== 'first') ? `the question${k === 'engineering' ? 's (Q1-Q2)' : ' (Q5)'} in ${ROOT}/chain/exam/questions-2.md, in the section whose heading ends in (\`${k}\`)` : '',
].filter(Boolean).join(', and ')

const aPrompt = (k) => [
  `Answer four exam questions about this project from its chain of thought ALONE.`,
  `The questions are in ${ROOT}/chain/exam/questions.md, in the section whose heading ends in (\`${k}\`). Read that file and answer only that section's four questions.`,
  `Allowed: what CLAUDE.md loads into your context (research/STATE.md and chain/README.md), the link files chain/NN-*.md, the staged lines in chain-inbox/ (the tables of its folders' .md files), and the chain tool: ${TOOL} find WORDS [--limit N] | link N | show ID | read ID (prints the report section a line cites) | trace ID | uses ID | open | gaps | sources FILE. find matches word forms, US and UK spellings and synonyms, ranks the best first, lists standing lines before replaced ones, and lists staged lines apart; show and read take a staged ID too.`,
  `Not allowed: anything under chain/exam/ except questions.md (chain/exam/grading/ holds the grading key), opening any other file directly (nothing under research/, kit/, banana/ or templates/), git log, or the web.`,
  `For each question give the answer an expert would give, with numbers and their labels ([F7] measured on the owner's Fold 7 only; [F7-other] on another person's, saying whose; [8E] another 8 Elite device, not a Fold 7; [other], [doc], [vendor], [report], [inferred], [lead]), the chain IDs it rests on, and the number of tool calls you spent on it. If the chain does not settle something, say so in "unsure" rather than guess.`,
  `Answer exam questions about this project from its chain of thought ALONE: ${which(k)}. Read those files and answer only those questions; give each answer its set ("first" for questions.md, "fresh" for questions-2.md) and its number.`,
  `A staged line is not checked or folded in yet, and the grading of 4 Dec corrected some: when an answer rests on one, say so ("[staged RD32]") and give the chain line it would change, if any.`,
  `Not allowed: anything under chain/exam/ except the two question files (chain/exam/grading/ holds the grading keys); opening any other file directly (nothing under research/, expert/, audit/, kit/, banana/ or templates/, and none of chain-inbox's .tsv, .json or .py files, nor chain-inbox/AUDIT.md, which carries chain verify's results); ${TOOL} recall (its cases come from the exam's misses) or verify (it reads the evidence, not the chain); git log; the web.`,
].join('\n')

const gPrompt = (k, a) => [
  `You grade an exam on this project's chain of thought (discipline key: ${k}).`,
  `The grading key is ${ROOT}/chain/exam/grading/${k}.md: each question's must-have points, sources and trap, the earlier grades, the grader's notes (a note wins over the point it names) and, last, the section "Marked 5 December 2026" (each mark wins over the point it names). Q1-Q4 are the first set (3 Dec), Q5 the fresh set (5 Dec); engineering.md holds the fresh set's Q1-Q2 only. A second agent answered from the chain alone, staged lines allowed; its answers are below.`,
  `For each question:`,
  `1. Check the must-have points at their sources (the files they cite; the phone's own logs and newer evidence win, per CLAUDE.md). The fresh set is new: check every point. The first set was checked at its sources on 3 Dec and its overturned points are marked: check again the points the answer contradicts or leaves out, the marked ones, and any you doubt. If a point is wrong or out of date, grade against what the sources hold now and say so in reference_errors with the source; grade "reference wrong" only if the question itself no longer stands.`,
  `2. Grade the answer against the points that stand: correct (all), partly (some), wrong (the core is missing or wrong).`,
  `3. Find the cause of each miss with ${TOOL} find WORDS (and show, link, trace): "chain lacks the line" (no chain line and no staged line holds it); "staged in chain-inbox, not folded" (only a staged line holds it, and the answer missed it); "chain line wrong" (a chain line, or a staged line the answer used, says what the sources refute: name the ID); "line exists but was not found" (a chain line holds it: name the ID and what would have led the answerer to it: a word in its text, a row in chain/README.md's tracing table, a link from another line); "reasoning error" (what the answerer got wrong from good lines).`,
  `4. Write each fix as a line the session can stage: its link, kind, the ID it changes (if any), its text, label and source, read by you at the source.`,
  `Do not edit any file.`,
  ``,
  `The answers:`,
  JSON.stringify(a ? a.answers : []),
].join('\n')

phase('Answers')
return await pipeline(KEYS,
  k => agent(aPrompt(k), { label: `exam:a:${k}`, phase: 'Answers', schema: ASCHEMA }),
  (a, k) => agent(gPrompt(k, a), { label: `exam:g:${k}`, phase: 'Grading', schema: GSCHEMA }).then(g => ({ discipline: k, a, g })),
)
