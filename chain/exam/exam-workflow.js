export const meta = {
  name: 'chain-exam',
  description: 'Answer each discipline\'s exam questions from the chain alone, then grade the answers at the sources',
  phases: [
    { title: 'Answers', detail: 'a fresh agent answers four questions from the chain alone' },
    { title: 'Grading', detail: 'a grader checks each must-have at its sources, grades the answer and names what the chain lacks' },
  ],
}

// The exam of chain/exam/ (README.md there has the rules and how to record a sitting).
// args = { disciplines: ["heat", "gpu", ...] }  (the keys in questions.md; omit for all thirteen)
const ALL = ['heat', 'gpu', 'turnip', 'vulkan', 'wine', 'dxvk', 'dx12', 'gamenative', 'android', 'switch', 'measurement', 'architecture', 'dolphin']
const KEYS = (args && args.disciplines && args.disciplines.length) ? args.disciplines : ALL
const ROOT = '/home/user/Compiler'
const TOOL = `python3 ${ROOT}/kit/f7.py --no-log chain`

const ASCHEMA = {
  type: 'object',
  properties: {
    answers: { type: 'array', items: { type: 'object', properties: {
      n: { type: 'number' }, answer: { type: 'string' },
      ids: { type: 'array', items: { type: 'string' }, description: 'the chain lines the answer rests on' },
      calls: { type: 'number', description: 'tool calls spent on this question' },
      unsure: { type: 'string', description: 'what the chain did not settle, or empty' },
    }, required: ['n', 'answer', 'ids', 'calls', 'unsure'] } },
  },
  required: ['answers'],
}

const GSCHEMA = {
  type: 'object',
  properties: {
    discipline: { type: 'string' },
    grades: { type: 'array', items: { type: 'object', properties: {
      n: { type: 'number' },
      grade: { type: 'string', enum: ['correct', 'partly', 'wrong', 'reference wrong'] },
      missed: { type: 'array', items: { type: 'string' }, description: 'must-have points the answer missed or got wrong' },
      cause: { type: 'string', enum: ['none', 'chain lacks the line', 'chain line wrong', 'line exists but was not found', 'reasoning error', 'reference wrong'] },
      fix: { type: 'string', description: 'what to add or change in the chain (link, the new or corrected line with its fact, label and source path and section), or how to make an existing line findable; empty if none' },
    }, required: ['n', 'grade', 'missed', 'cause', 'fix'] } },
    score: { type: 'string', description: 'e.g. 3 correct, 1 partly of 4' },
    reference_errors: { type: 'array', items: { type: 'string' }, description: 'where a must-have point is wrong or out of date, with the source' },
  },
  required: ['discipline', 'grades', 'score', 'reference_errors'],
}

const aPrompt = (k) => [
  `Answer four exam questions about this project from its chain of thought ALONE.`,
  `The questions are in ${ROOT}/chain/exam/questions.md, in the section whose heading ends in (\`${k}\`). Read that file and answer only that section's four questions.`,
  `Allowed: what CLAUDE.md loads into your context (research/STATE.md and chain/README.md), the link files chain/NN-*.md, and the chain tool: ${TOOL} find WORDS | link N | show ID | read ID (prints the report section a line cites) | trace ID | uses ID | open | gaps | sources FILE.`,
  `Not allowed: anything under chain/exam/ except questions.md (chain/exam/grading/ holds the grading key), opening any other file directly (nothing under research/, kit/, banana/ or templates/), git log, or the web.`,
  `For each question give the answer an expert would give, with numbers and their labels ([F7] measured on the owner's Fold 7 only; [F7-other] on another person's, saying whose; [8E] another 8 Elite device, not a Fold 7; [other], [doc], [vendor], [report], [inferred], [lead]), the chain IDs it rests on, and the number of tool calls you spent on it. If the chain does not settle something, say so in "unsure" rather than guess.`,
].join('\n')

const gPrompt = (k, a) => [
  `You grade an exam on this project's chain of thought (discipline key: ${k}).`,
  `The grading key is ${ROOT}/chain/exam/grading/${k}.md: each question's must-have points, sources and trap, earlier grades, and, at the end, notes on points found wrong or out of date (a note wins over the point it names). A second agent answered the questions from the chain alone; its answers are below.`,
  `For each question:`,
  `1. Check each must-have point at its sources first (the files it cites; the phone's own logs and newer evidence win, per CLAUDE.md). If a point is wrong or out of date, grade against what the sources hold now and say so in reference_errors with the source; grade "reference wrong" only if the question itself no longer stands.`,
  `2. Grade the answer against the points that stand: correct (all), partly (some), wrong (the core is missing or wrong).`,
  `3. Find the cause of each miss with ${TOOL} find WORDS (and show, link, trace): "chain lacks the line": name the link that should hold it and write the line (fact, label, source path and section, as the chain's rules ask); "chain line wrong": name the ID and what it should say, with the source; "line exists but was not found": name the ID and what would have led the answerer to it (a word in its text, a row in chain/README.md's tracing table, a link from another line); "reasoning error": what the answerer got wrong from good lines.`,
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
