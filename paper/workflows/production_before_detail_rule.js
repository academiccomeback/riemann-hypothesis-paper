export const meta = {
  name: 'rh-paper-production',
  description: 'Write the paper chunk by chunk with Opus: draft, independent Opus referee against the Lean, repair',
  phases: [
    { title: 'Write', detail: 'one Opus writer per chunk of consecutive results' },
    { title: 'Referee', detail: 'an independent Opus referee checks every statement and proof against the Lean' },
    { title: 'Repair', detail: 'the findings are fixed in place and the chunk is recompiled' },
  ],
}

const ROOT = 'E:/Riemann Hypothesis'
const BP = ROOT + '/paper/blueprint'
const TEX = ROOT + '/paper/tex'
const HARNESS = `python "${TEX}/build_section.py"`
// args.audit_in_referee = true: the referee also does the statement audit (used for Parts that get no separate Fable audit)
const STRICT = !!(args && !Array.isArray(args) && args.audit_in_referee)
let CHUNKS = Array.isArray(args) ? args : (args && args.chunks) || []
if (!CHUNKS.length && args && args.prefixes) {
  const got = await agent(`Read the JSON file ${BP}/manifest.json (a list of objects). Select, keeping file order, every object whose "key" starts with one of these prefixes: ${args.prefixes.join(', ')}. Do the selection with a small Python script (python -X utf8) that prints the selected objects reduced to exactly the fields key, part, sec, title, first, last, n, pp, of, i, values unchanged. Return that list completely and exactly; do not omit, reorder or alter any entry. Read-only task: write no files except a scratch script under ${TEX}/build/scratch_manifest/.`,
    { label: 'load-manifest', model: 'sonnet', effort: 'low', schema: { type: 'object', properties: { chunks: { type: 'array', items: { type: 'object', properties: { key: { type: 'string' }, part: { type: 'number' }, sec: { type: 'number' }, title: { type: 'string' }, first: { type: 'string' }, last: { type: 'string' }, n: { type: 'number' }, pp: { type: 'number' }, of: { type: 'number' }, i: { type: 'number' } }, required: ['key', 'part', 'sec', 'title', 'first', 'last', 'n', 'pp', 'of', 'i'] } } }, required: ['chunks'] } })
  CHUNKS = (got && got.chunks) || []
}

const COMMON = `
PROJECT CONTEXT
We are writing ONE formal mathematics paper that presents, in ordinary mathematics, completely and with no gaps, the Lean 4 proof of the Riemann Hypothesis and of GRH for Dirichlet L-functions formalized by L. Alpöge (175,187 Lean files, 17.5M lines, no comments; READ-ONLY at ${ROOT}/lean-archive/lean/src). The Lean source is the only source of truth.
The design of the paper is fixed in the BLUEPRINT:
- ${BP}/blueprint.md (360 KB: never read it whole; use Grep for a heading, then Read with offset/limit). Sections: "## STRATEGY" (about 200 lines: the top-level derivation of the main theorem), "## CONVENTIONS" (about 105 lines: principles C.1, global notation C.2, uniformity notions C.3, parameter hierarchy C.4), "## STYLE RULES FOR WRITERS" (about 28 lines: rules W1 to W12, BINDING), "## APPENDIX A LIST" (classical theorems in the form used).
- ${BP}/results_part<N>.jsonl : one JSON line per numbered result of Part N (a "unit") with keys id, part, section, section_title, kind, title, status, statement_sketch, deps, lean_roots, census, est_pages, note. The note begins with a tag [Origin F|C|R | Mode prove|reduce|cite | Evidence PR|SR|INF | Ready A|B|C|D]. Origin F = statement and proof follow the formalization; C = cited; R = reduction to a cited theorem written for this exposition. Units are in FILE ORDER, which is a valid order of dependencies; ids are NOT in numeric order everywhere.
- ${BP}/trace2/*.md : reports of a recent statement pass (tables: Lean predicate -> mathematical meaning -> proving theorem), and ${BP}/trace2/parameters.md : the complete table of the parameters and constants of the proof with their hierarchy. Consult them for the meaning of any object of the proof.
- ${TEX}/macros.tex (the global notation as LaTeX macros: use these and nothing else for the symbols they define) and ${TEX}/preamble.tex (packages and the theorem environments theorem, proposition, lemma, corollary, definition, construction, remark).
- Census reports ${ROOT}/paper/census/audit_C*.md, top_T*.md, sweep_S*.md: detailed traces of the Lean made earlier. The "census" field of a unit points into them ("audit_C3#C3-R14" is result C3-R14 of audit_C3.md; Grep for the label). Fallible hints; Lean decides.

LOOKUP TOOLS over a prebuilt declaration index (use these exact absolute paths, from any directory):
    python -X utf8 "${ROOT}/analysis/rhx.py" <cmd> ...   cmds: show NAME [--max N] | deps NAME | users NAME | kids NAME | up NAME | find SUBSTR | files SUBSTR | infile PATH   (all take --limit N)
    python "${ROOT}/analysis/rhq.py" <cmd> ...            cmds: src NAME [--max N] | sig NAME | top PREFIX | dirs PREFIX | path A B | depsin NAME PREFIX | file PATH [--from L] [--to L] | sql "SELECT ..."
"sig" prints only the statement, "src" the whole declaration with its proof. The index is textual: it misses dot-notation calls; "no path" answers are not evidence. Directory and file names in the archive are scrambled and mean nothing; only statements and proof bodies count. Much content hides in structures with many fields: unfold them (src on the structure).

RULES
- READ-ONLY everywhere except the output files named in your assignment and your private scratch directory ${TEX}/build/scratch_<your chunk key>_<your role>/ (create it if needed). Never edit the blueprint files, macros.tex, preamble.tex, or another agent's files. Never delete, move or rename anything. No git, no installs, no network. Never touch a .claude folder. Absolute paths; do not cd.
- Protect your context: never print a whole large file; use sig, src --max, Grep, Read with offset/limit.
- Honesty about evidence: PROOF-READ (you read the Lean proof body and your text follows it), STATEMENT-READ, INFERRED. Never present an inference as fact. Never paper over a step: if something cannot be established, say exactly what and where.
- Your final answer is consumed by a program: return only the structured fields requested, briefly.
`

const scope = (c) => `the ${c.n} units of section ${c.sec} of ${BP}/results_part${c.part}.jsonl that begin at the unit with id ${c.first} and end at the unit with id ${c.last}, in FILE ORDER (chunk ${c.i} of ${c.of} of the section "${c.title}")`

const writePrompt = (c) => `${COMMON}
YOUR ASSIGNMENT (chunk ${c.key}): write, in LaTeX, ${scope(c)}: each unit as a numbered result with a COMPLETE proof.
Output files: ${TEX}/sections/${c.key}.tex (BODY ONLY: no \\documentclass, no \\begin{document}) and ${TEX}/sections/${c.key}.evidence.md.

Procedure.
1. Read the STYLE RULES FOR WRITERS (binding), CONVENTIONS, and STRATEGY of the blueprint (in STRATEGY at least S.1, S.2 and the paragraphs that mention your Part), and macros.tex. Read your units. Read the statement_sketch of every unit yours depend on (the ids in "deps", in this or other results files) so that you use them exactly as stated.
2. For each unit: read the Lean statement AND proof body of every declaration in lean_roots (sig, then src), and of the lemmas those proofs call, down to Mathlib or to another unit of the paper. Read the census entry. Confirm that the first Lean root really is the statement of the unit; if the sketch and Lean disagree, follow Lean and record the disagreement.
   - Unit tagged Ready C: first do the statement pass yourself: unfold every Lean predicate and structure until only notions defined earlier in the paper, or standard mathematics, remain; no Lean identifier may remain in the printed statement. Record the result under "STATEMENT PASS" in the evidence file.
   - Unit tagged Ready D: print what is established, and a remark titled "Ledger" saying exactly what is not, with the Lean entry point.
   - Unit whose note says "Split REQUIRED" or carries a TRACING QUEUE: read the proof first, decide the real lemmas, and write them as numbered lemmas before the unit (labels res:<unit id>.L1, res:<unit id>.L2, ...), each with its own \\Lean line and complete proof.
3. Write. ${c.i === 1 ? `Begin with \\section{${c.title}} and one short paragraph saying what the section proves and where it is used.` : `You are not the first chunk of the section: do NOT write \\section; begin directly with your first unit.`} Then each unit: the environment for its kind (theorem / proposition / lemma / corollary / definition / construction / remark) with the unit title as optional argument, then \\label{res:<unit id>} and the origin mark \\Origin{F} (or C or R, as in the unit's tag); the statement; after the environment a line \\Lean{...} with the full Lean names (escape underscores as \\_; long lists may be wrapped in {\\raggedright ...}); then \\begin{proof} ... \\end{proof} (a definition has no proof, but every term in it must be defined). Refer to any other numbered result ONLY as \\cref{res:<its id>} (results of other chunks will be undefined when your chunk is compiled alone: that is expected). A classical theorem listed in deps as an Appendix A entry (ids A....) is cited as \\cref{res:<that id>} together with its usual name; standard facts at the level of Mathlib or a graduate textbook are quoted by name with a reference in the sentence.
   STANDARD OF PROOF: a real mathematical proof that a referee can check line by line. Every inequality is derived, every interchange of sum, integral and limit justified, every constant explicit, every case treated, and Lean's totality conventions (division by zero, log 0, junk values) replaced by explicit hypotheses or conventions. Follow the route of the Lean proof; where you take a different but equivalent route, say so in the evidence file. Mathematics, not a transcription of tactic steps. None of the forbidden phrases of rule W3. If a step cannot be reconstructed, do not improvise: stop that proof there and add a remark titled "Ledger" stating exactly what is missing, with the Lean entry point.
   DENSITY: this is a research paper, not a textbook. The planned length of your chunk is about ${c.pp} pages; stay below about ${Math.max(6, Math.round(c.pp * 1.6))} pages. Standard definitions and standard facts are recalled in one sentence with a reference, never re-derived; routine verifications take the fewest lines that leave no step unjustified. Spend the space on the steps that are specific to this proof.
4. Compile until it builds with 0 undefined control sequences: ${HARNESS} "${TEX}/sections/${c.key}.tex" --name ${c.key}
5. Evidence file (markdown), per unit: the Lean declarations you read, each marked PROOF-READ or STATEMENT-READ; disagreements between sketch and Lean; results used that are not in the unit's deps; STATEMENT PASS results; ledger entries with Lean entry points. End with the page count reported by the harness.`

const refereePrompt = (c) => `${COMMON}
YOUR ASSIGNMENT (chunk ${c.key}): you are the referee of a freshly written piece of the paper: ${TEX}/sections/${c.key}.tex (evidence file ${TEX}/sections/${c.key}.evidence.md), which covers ${scope(c)}. You did not write it. Output file: ${TEX}/reviews/${c.key}.review.md.
Assume every statement and every proof is wrong until you have checked it against the Lean. Read the STYLE RULES FOR WRITERS and CONVENTIONS of the blueprint first. Then, unit by unit:
 (1) STATEMENT. Read the Lean statement of the unit's first root and of the definitions it uses (sig, src). Does the text state exactly that, in ordinary mathematics? Check every hypothesis, the order of quantifiers, every constant, the edge cases, and that Lean totality conventions were made explicit and not silently dropped or assumed. No Lean identifier may remain in a printed statement.${STRICT ? ` NO LATER AUDITOR WILL RE-CHECK THE STATEMENTS OF THIS CHUNK: you are the last check. Do this for EVERY numbered result in the file, including the lemmas split off inside a unit (res:<id>.L1, ...), each against the first Lean root on its own \\Lean line. Earlier audits of this paper found one printed statement in six deviating from the Lean after a referee like you had passed it; the faults were: (a) a Lean totality convention (x/0 = 0, log 0 = 0, junk values, truncated subtraction on naturals) carried silently into the statement, or the case it covers silently dropped; (b) the blueprint's statement_sketch followed where the Lean statement differs slightly (a hypothesis, a quantifier order, a constant, a range); (c) a neighbouring statement printed instead of the first Lean root, or a special case where the Lean is general; (d) one letter with two meanings inside a statement; (e) an object used in a statement that is not defined at that point of the paper. Begin the review file with a table "STATEMENT AUDIT": one row per numbered result (id, first Lean root, verdict EXACT / DEVIATION / WRONG / NOT CHECKED, what differed). Never guess: what you did not unfold is NOT CHECKED.` : ''}
 (2) PROOF. Read the Lean proof body. Is every step of the written proof correct, and justified by an earlier numbered result, an Appendix A entry or a computation shown? Is anything asserted without proof? Does it use something not available at that point (a later result, an unstated hypothesis)? Does it prove the stated statement and not a neighbouring one? Redo the key computations yourself.
 (3) COMPLETENESS: all ${c.n} units present, in file order, labelled res:<id>, with origin marks and \\Lean lines; every Ledger remark justified (could the step in fact be reconstructed from the Lean? if so, say how).
 (4) RULES W1 to W12 and the density rule (research-paper density: flag textbook re-derivations to cut, and flag proofs that are too thin).
 (5) BUILD: run ${HARNESS} "${TEX}/sections/${c.key}.tex" --name ${c.key}_ref
Severity: blocker = a statement that is wrong, or a proof that is invalid or missing at an essential step; major = a real gap in a step, a missing hypothesis, a wrong constant, an unjustified interchange; minor = style, notation, exposition, length.
Write the review file: per unit a verdict (correct / minor / major / blocker), the evidence (the Lean name and what its statement or proof says) and the exact fix.
THEN REPAIR IT YOURSELF. For this step you may edit ${TEX}/sections/${c.key}.tex and ${TEX}/sections/${c.key}.evidence.md. Fix every finding in place (keep all units, labels, origin marks and \\Lean lines; re-check against the Lean each statement and proof you change; cut textbook re-derivations you flagged), append to the evidence file a section "REVIEW RESPONSES" with one line per finding (fixed how), and recompile with the harness under the name ${c.key} until it builds with 0 undefined control sequences. In the structured answer return every finding as you found it BEFORE repair, so that the tallies describe the writer's draft; name in the summary anything you could not repair.`

const fixPrompt = (c, findings) => `${COMMON}
YOUR ASSIGNMENT (chunk ${c.key}): repair, in place, the text ${TEX}/sections/${c.key}.tex (and update ${TEX}/sections/${c.key}.evidence.md), which covers ${scope(c)}. An independent referee found the problems below; the full review with the Lean evidence is ${TEX}/reviews/${c.key}.review.md.
For EVERY finding: re-read the Lean yourself, then fix the text; if the finding is mistaken, leave the text and record why in the evidence file under "REVIEW RESPONSES" (one line per finding: fixed how / rejected why). Re-check each proof you change. Keep all units, labels, origin marks and \\Lean lines. The STYLE RULES FOR WRITERS of the blueprint are binding.
Compile until it builds with 0 undefined control sequences: ${HARNESS} "${TEX}/sections/${c.key}.tex" --name ${c.key}

FINDINGS
${findings.map(f => `- [${f.severity}] ${f.unit}: ${f.issue}\n    fix: ${f.fix}`).join('\n')}`

const WRITE_SCHEMA = { type: 'object', properties: { compiled: { type: 'boolean' }, pages: { type: 'number' }, units_written: { type: 'number' }, statement_passes: { type: 'number' }, ledger_entries: { type: 'array', items: { type: 'string' } }, notes: { type: 'string' } }, required: ['compiled', 'units_written'] }
const REVIEW_SCHEMA = { type: 'object', properties: { blockers: { type: 'number' }, majors: { type: 'number' }, minors: { type: 'number' }, units_fully_correct: { type: 'number' }, wrong_statements: { type: 'number' }, summary: { type: 'string', description: 'at most 80 words' }, findings: { type: 'array', items: { type: 'object', properties: { unit: { type: 'string' }, severity: { type: 'string', enum: ['blocker', 'major', 'minor'] }, issue: { type: 'string' }, fix: { type: 'string' } }, required: ['unit', 'severity', 'issue', 'fix'] } } }, required: ['blockers', 'majors', 'minors', 'findings'] }
const FIX_SCHEMA = { type: 'object', properties: { compiled: { type: 'boolean' }, pages: { type: 'number' }, fixed: { type: 'number' }, rejected: { type: 'number' }, unresolved: { type: 'array', items: { type: 'string' } } }, required: ['compiled'] }

const OPUS = { model: 'opus', effort: 'xhigh' }
log(`Production: ${CHUNKS.length} chunks, ${CHUNKS.reduce((a, c) => a + c.n, 0)} units, about ${Math.round(CHUNKS.reduce((a, c) => a + c.pp, 0))} planned pages`)
const results = await pipeline(CHUNKS,
  async (c) => {
    const w = await agent(writePrompt(c), { ...OPUS, label: `write:${c.key}`, phase: 'Write', schema: WRITE_SCHEMA })
    if (!w) throw new Error('writer failed: ' + c.key)
    return { key: c.key, write: w }
  },
  async (r, c) => {
    const rev = await agent(refereePrompt(c), { ...OPUS, label: `referee:${c.key}`, phase: 'Referee', schema: REVIEW_SCHEMA })
    return { ...r, review: rev ? { blockers: rev.blockers, majors: rev.majors, minors: rev.minors, correct: rev.units_fully_correct, wrong_statements: rev.wrong_statements, summary: rev.summary } : null, _findings: rev ? rev.findings : [] }
  },
  async (r, c) => {
    const f = r._findings || []
    let fix = null
    if (false && f.length) fix = await agent(fixPrompt(c, f), { ...OPUS, label: `repair:${c.key}`, phase: 'Repair', schema: FIX_SCHEMA })
    const out = { key: r.key, n: c.n, planned_pp: c.pp, pages: (fix && fix.pages) || r.write.pages, ledger: r.write.ledger_entries || [], review: r.review, repaired: !!fix, unresolved: (fix && fix.unresolved) || [] }
    log(`${c.key}: ${out.pages || '?'} pp (planned ${c.pp}); review ${r.review ? r.review.blockers + 'B/' + r.review.majors + 'M/' + r.review.minors + 'm' : 'FAILED'}; ledger ${out.ledger.length}`)
    return out
  },
)
const ok = results.filter(Boolean)
return { chunks: CHUNKS.length, done: ok.length, failed: CHUNKS.filter((c, i) => !results[i]).map(c => c.key), pages: ok.reduce((a, r) => a + (r.pages || 0), 0), blockers: ok.reduce((a, r) => a + ((r.review && r.review.blockers) || 0), 0), majors: ok.reduce((a, r) => a + ((r.review && r.review.majors) || 0), 0), results: ok }
