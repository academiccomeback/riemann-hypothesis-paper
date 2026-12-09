export const meta = {
  name: 'rh-paper-closure-pass2',
  description: 'Closing pass of the paper: one closing editor per section file (or small group) resolves every Ledger remark against the Lean, repairs flagged proofs and updates status sentences',
  phases: [
    { title: 'Close', detail: 'one closing editor per job: Opus xhigh; Fable xhigh where earlier referees could not complete a proof' },
  ],
}

const ROOT = 'E:/Riemann Hypothesis'
const BP = ROOT + '/paper/blueprint'
const TEX = ROOT + '/paper/tex'
const HARNESS = `python "${TEX}/build_section.py"`
const JOBS = [{"id": "P6_S2", "part": 6, "keys": ["P6_S2"], "ledger": 1, "chars": 2507, "model": "opus"}, {"id": "P6_S3", "part": 6, "keys": ["P6_S3"], "ledger": 3, "chars": 6177, "model": "fable"}, {"id": "P6_S4_a", "part": 6, "keys": ["P6_S4_a"], "ledger": 2, "chars": 6567, "model": "opus"}, {"id": "P6_S4_b", "part": 6, "keys": ["P6_S4_b"], "ledger": 1, "chars": 2705, "model": "opus"}, {"id": "P6_S5_a", "part": 6, "keys": ["P6_S5_a"], "ledger": 2, "chars": 2812, "model": "opus"}, {"id": "P6_S5_b", "part": 6, "keys": ["P6_S5_b"], "ledger": 2, "chars": 3497, "model": "opus"}, {"id": "P6_S6_a", "part": 6, "keys": ["P6_S6_a"], "ledger": 2, "chars": 5742, "model": "opus"}, {"id": "P6_S6_b", "part": 6, "keys": ["P6_S6_b"], "ledger": 2, "chars": 7921, "model": "opus"}, {"id": "P6_S6_c", "part": 6, "keys": ["P6_S6_c"], "ledger": 2, "chars": 3338, "model": "opus"}, {"id": "P6_S6_e", "part": 6, "keys": ["P6_S6_e"], "ledger": 7, "chars": 12747, "model": "fable"}, {"id": "P6_S6_f", "part": 6, "keys": ["P6_S6_f"], "ledger": 1, "chars": 2920, "model": "opus"}, {"id": "P6_S6_g", "part": 6, "keys": ["P6_S6_g"], "ledger": 2, "chars": 6922, "model": "opus"}, {"id": "P6_S7_a", "part": 6, "keys": ["P6_S7_a"], "ledger": 2, "chars": 7555, "model": "opus"}, {"id": "P6_S7_b", "part": 6, "keys": ["P6_S7_b"], "ledger": 2, "chars": 5488, "model": "opus"}, {"id": "P6_S7_c", "part": 6, "keys": ["P6_S7_c"], "ledger": 1, "chars": 5108, "model": "opus"}, {"id": "P6_S7_d", "part": 6, "keys": ["P6_S7_d"], "ledger": 1, "chars": 7690, "model": "opus"}, {"id": "P6_S8_d", "part": 6, "keys": ["P6_S8_d"], "ledger": 2, "chars": 7153, "model": "fable"}, {"id": "P6_S9_a", "part": 6, "keys": ["P6_S9_a"], "ledger": 1, "chars": 5256, "model": "opus"}, {"id": "P6_S9_b", "part": 6, "keys": ["P6_S9_b"], "ledger": 4, "chars": 12257, "model": "fable"}, {"id": "P6_S9_c", "part": 6, "keys": ["P6_S9_c"], "ledger": 1, "chars": 6880, "model": "opus"}, {"id": "P6_S10_a", "part": 6, "keys": ["P6_S10_a"], "ledger": 1, "chars": 1670, "model": "opus"}, {"id": "P11_S5_d", "part": 11, "keys": ["P11_S5_d"], "ledger": 1, "chars": 2478, "model": "opus"}]
const NOTE = "SECOND CLOSING PASS (2 Dec 2026). The numbers in the paragraph STATE OF THE PAPER above are those of 30 Nov; now 119 Ledger remarks remain, in 64 files, and the label index has 4,428 lines. A first closing editor (30 Nov) and, in Part VI, a statement auditor of another system (1 Dec) have been through your file. READ FIRST: E:/Riemann Hypothesis/paper/tex/reviews/closure_pass1/<key>.closure.md (the first closing editor's report: what it resolved, what it left and why) and the sections CLOSURE and AUDIT REPAIR of the evidence file. Do not redo what is resolved. What remains are real arguments the first editor could not put on the page in one run: spend the whole run on them, largest first. Where the Lean cone under an item has over about 1,500 declarations, write the chain of intermediate statements, each stated precisely, each link proved or delegated by a pointer of kind (c); an item is closed when every idea that carries it is on the page, not when every declaration is rendered. Parts VII to XIV were closed a second time on 1 Dec, and many objects that were missing on 30 Nov are defined now: Grep the label index again before you keep an item open. The guide on added pages in your assignment is doubled for this pass. Where the assignment says a job is one of the hardest, read it as: the open items of your file are among the largest of the paper (its review may or may not record a blocker). YOUR CLOSURE REPORT reviews/closure/<key>.closure.md REPLACES the first-pass report in that folder (its copy is kept in reviews/closure_pass1/, which you must not edit): list in it only what THIS pass did, and under CHANGED OR ADDED RESULTS only the results this pass changed or added. If a write under reviews/ is refused, write the report under the same file name in your scratch directory and say so in notes. STATEMENT AUDIT OF 1 DEC: the auditor corrected printed statements in the Part VI files (reports reviews/audit_FA6_*.md: Grep your unit ids). Keep those corrections unless the Lean shows one to be mistaken (then say so in the evidence file); the Lean blocks quoted in those reports are not always verbatim (some declaration names were formed by analogy), so read the declaration yourself (rhq.py src) before relying on one. The remark titled \"Per-lift ledger\" (res:P6.S5.R08, in P6_S5_b) is a numbered mathematical result, not a gap remark: leave it. Never change a statement of Part 0 or Part I; what they should change goes under REQUESTS TO OTHER FILES. FOR THE EDITOR OF P6_S7_c ONLY: the Setting (near line 53) still defines Fin(t, X) as \"the conjunction of the finiteness conditions\", while the corrected statements res:P6.S7.R18.L11, res:P6.S7.R18 and res:P6.S7.R19 assume SumOK(t, X_a), \"written Fin in the proof\"; the Lean hypothesis is the whole structure GlobalTheory.FunObj.GridChoice.SumOK (clauses flat, flatA, fin, ex, vec, indep, cls, gam, wts, br, read), not only its finiteness clauses. Make the file consistent: one name, defined once as that whole structure with a reference to res:P6.S6.R10a(d), and check that each proof uses only what it states. FOR THE EDITOR OF P6_S7_a ONLY: the audit found that (N5) \"Definite theta pairs\" and (N6) \"Adelic realisations\" of the Notation left out axioms that the Lean structures of a definite theta pair and of its realisation carry; the missing clauses were patched inside res:P6.S7.R02 and by references to it. Compare (N5) and (N6) with the Lean structures field by field, put the missing clauses into (N5) and (N6) themselves, simplify res:P6.S7.R02 accordingly without changing what it asserts, and check that res:P6.S7.R03.L1 states the same exactness clauses."
const safe = (id) => String(id).replace(/[^A-Za-z0-9_]/g, '_')

const COMMON = `
PROJECT CONTEXT
We are finishing ONE formal mathematics paper that presents, in ordinary mathematics, the Lean 4 proof of the Riemann Hypothesis and of GRH for Dirichlet L-functions formalized by L. Alpöge (175,187 Lean files, 17.5M lines, no comments; READ-ONLY at ${ROOT}/lean-archive/lean/src). The Lean source is the only source of truth.
STATE OF THE PAPER. The whole paper now exists as a complete first text: 300 body-only LaTeX files ${TEX}/sections/<key>.tex (key = P<part>_S<section>[_<letter>]; Parts 0 to 14; P15 = Appendix A, the classical theorems in the form used; P16 = Appendices B to D), about 5,400 pages. Each has an evidence file ${TEX}/sections/<key>.evidence.md and a referee review ${TEX}/reviews/<key>.review.md; several Parts also have statement audits ${TEX}/reviews/audit_P<part>_<letter>.md. The Parts were drafted one after another by different writers. A writer who needed an object or a fact of a Part that was not yet written, or who could not reconstruct an argument from the Lean, left a remark titled "Ledger". 429 such remarks remain, in 158 files. THIS PASS REMOVES THEM, so that the paper can be released as finished.
- ${TEX}/reviews/label_index.tsv : EVERY label of the paper (columns: label, file key, environment, title; 3,737 lines). Grep it (by label prefix such as "res:P10.S3", or by a word of a title) to find where an object is defined or a fact is proved NOW. To read a result: Grep its label in ${TEX}/sections/<file key>.tex, then Read around that line.
- ${BP}/blueprint.md (360 KB: never read it whole; Grep a heading, then Read with offset/limit): "## STRATEGY", "## CONVENTIONS" (global notation C.2, parameter hierarchy C.4), "## STYLE RULES FOR WRITERS" (rules W1 to W12, BINDING), "## APPENDIX A LIST". ${BP}/results_part<N>.jsonl : one JSON line per planned result of Part N (id, title, statement_sketch, deps, lean_roots, note).
- ${BP}/trace2/*.md and ${BP}/trace2/parameters.md : tables Lean predicate -> mathematical meaning, and the parameters of the proof with their hierarchy.
- ${TEX}/macros.tex (the global notation as LaTeX macros: use these and nothing else for the symbols they define; \\LeanRef, \\Lean, \\Origin are defined there) and ${TEX}/preamble.tex (theorem environments theorem, proposition, lemma, corollary, definition, construction, remark).
- Census reports ${ROOT}/paper/census/audit_C*.md, top_T*.md, sweep_S*.md: earlier traces of the Lean. Fallible hints; the Lean decides.

LOOKUP TOOLS over a prebuilt declaration index (use these exact absolute paths, from any directory):
    python -X utf8 "${ROOT}/analysis/rhx.py" <cmd> ...   cmds: show NAME [--max N] | deps NAME | users NAME | kids NAME | up NAME | find SUBSTR | files SUBSTR | infile PATH   (all take --limit N)
    python "${ROOT}/analysis/rhq.py" <cmd> ...            cmds: src NAME [--max N] | sig NAME | top PREFIX | dirs PREFIX | path A B | depsin NAME PREFIX | file PATH [--from L] [--to L] | sql "SELECT ..."
"sig" prints only the statement, "src" the whole declaration with its proof. The index is textual: it misses dot-notation calls; "no path" answers are not evidence. Directory and file names in the archive are scrambled and mean nothing; only statements and proof bodies count. Much content hides in structures with many fields: unfold them (src on the structure).

RULES
- READ-ONLY everywhere except the output files named in your assignment and your private scratch directory (named in the assignment; create it if needed). Never edit the blueprint files, macros.tex, preamble.tex, label_index.tsv, or a section file that is not yours. Never delete, move or rename anything. No git, no installs, no network. Never touch a .claude folder. Absolute paths; do not cd.
- Protect your context: never print a whole large file; use sig, src --max, Grep, Read with offset/limit.
- Honesty about evidence: PROOF-READ (you read the Lean proof body and your text follows it), STATEMENT-READ, INFERRED. Never present an inference as fact. Never paper over a step: an honest open item is acceptable in the final paper, a false "complete" is not.
- Your final answer is consumed by a program: return only the structured fields requested, briefly.

LEVEL OF DETAIL (fixed by the user; where it differs from rule W1, W3 or W7 of the blueprint, THIS PARAGRAPH WINS)
The paper is a careful research paper, not a line-by-line rendering of the Lean. Statements stay exactly faithful to the Lean. The steps of a proof are of three kinds, treated differently:
 (a) REAL ARGUMENT (an idea, a construction, an estimate that carries the proof, a case distinction that matters, an interchange of limits that needs a reason, any step a specialist would not see at once): written out following the Lean, or, when it is long, sketched so that every key step and every intermediate statement is on the page.
 (b) CLASSICAL RESULT: cited precisely (an Appendix A entry, or a named theorem of a standard textbook).
 (c) ROUTINE VERIFICATION (algebraic bookkeeping, unfolding of definitions, a direct computation, a standard estimate whose method is evident, a check of finitely many cases, a measurability or integrability check with no idea in it): ONE sentence that says what is verified and by which method, ending with a pointer to the Lean declaration that proves it, in the form "(formalized as \\LeanRef{Full.Lean.name})" (underscores escaped as \\_). Such a pointer is a legitimate justification and is NOT a gap. It is allowed only when you have read the statement of that declaration (sig) and it says what your sentence says, and when you are confident, from its proof body or from its size and the lemmas it calls, that no real argument hides in it. List every new pointer in the evidence file under "DELEGATED TO THE FORMALIZATION" (declaration; STATEMENT-READ or PROOF-READ; one phrase saying why it is routine).
Never hide a real argument behind a pointer of kind (c).
${NOTE ? '\nNOTE FROM THE EDITORS FOR THIS RUN (binding)\n' + NOTE + '\n' : ''}`

const prompt = (j) => {
  const files = j.keys.map(k => `${TEX}/sections/${k}.tex`).join(' ; ')
  const pages = Math.max(6, Math.min(30, Math.round(j.chars / 1000 * 1.2) + 4))
  const hard = j.model === 'fable' ? `
THIS JOB WAS GIVEN TO YOU BECAUSE IT IS ONE OF THE HARDEST: the review of this file records a proof that the first writer and the referee could not complete (a "blocker"). Read ${TEX}/reviews/${j.keys[0]}.review.md first. Spend your effort on that proof: reconstruct the real argument from the Lean and put it on the page, at research-paper level, with every key step and intermediate statement; delegate only what is routine.` : ''
  return `${COMMON}
YOUR ASSIGNMENT (closing editor, job ${j.id}). Bring to final form: ${files}. ${j.keys.length > 1 ? 'They are files of the same Part; treat each in turn.' : ''} You are the last editor of ${j.keys.length > 1 ? 'these files' : 'this file'}; there are ${j.ledger} remarks titled "Ledger" in ${j.keys.length > 1 ? 'them' : 'it'} (Grep for "Ledger").${hard}
Private scratch directory: ${TEX}/build/scratch_close_${safe(j.id)}/

A. RESOLVE EVERY LEDGER REMARK. A Ledger remark usually lists several items. Take each item on its own. Find out what it is by READING THE LEAN (sig, then src, of the entry points it names and of what they call) and by looking the object up in the label index. Then act according to its kind:
 (1) WRITTEN ELSEWHERE NOW. The object is defined, or the fact proved, in a file of the paper (often a Part that did not exist when your file was drafted). Open that result and read its printed statement: it must give what your text uses, under hypotheses your text has available. Then cite it by \\cref{<label>} at the place of use and drop the item. If it gives less than needed (a hypothesis, a range, a normalization differs), close the difference here by an argument, or keep the item and say exactly what differs.
 (2) CLASSICAL RESULT (a theorem of the literature, in the form in which the Lean states or uses it). Cite it precisely at the place of use: by the Appendix A entry (labels res:A.<n>.<m>, files P15_S*.tex; Grep the label index) when one covers it; when none does, name the theorem and a standard reference in the sentence, and write a complete proposed Appendix A entry (the statement in the form used, with all hypotheses; the reference by author, title, chapter or section; never a theorem number you are not sure of) under "APPENDIX A REQUESTS" in your closure report. When the Lean PROVES a classical result from scratch, say so in one sentence and point to the declaration by \\LeanRef.
 (3) ROUTINE VERIFICATION: one sentence and a pointer, kind (c) of the LEVEL OF DETAIL.
 (4) REAL ARGUMENT: WRITE IT. Follow the Lean: read the proof body of the entry point and the lemmas it calls, find the real steps, and put them on the page as numbered lemmas placed before the result that uses them (labels res:<unit id>.L<n>, continuing the numbering already used for that unit in the file; check in the label index that the label is free), each with \\Origin{F}, a \\Lean{...} line with the full Lean names (underscores as \\_), and a proof. When the Lean development under an item is large (hundreds or thousands of declarations; count them with rhq.py sql or rhx.py kids), write a structured proof: the chain of intermediate statements in order, each stated precisely, each proved or reduced to the next, the routine layers delegated by pointers of kind (c). Every idea that carries the argument must be on the page.
 (5) STILL OPEN: only when, after real work with the Lean, a real argument cannot be put on the page in this run. Keep ONE remark titled "Ledger" for that result, rewritten to say exactly what remains unexplained, with the Lean entry points and their approximate size (number of declarations or lines), and nothing that has been resolved.
B. WHAT LEANED ON THE LEDGER. Proofs and sentences that leaned on a ledgered fact ("holds conditionally", "modulo the Ledger", "entered in the ledger (Appendix D)", "not unfolded here", "is not reconstructed") are rewritten to say what is now true. A printed statement that names an object only by a Lean identifier (\\texttt{...}) gets the object defined in ordinary mathematics, or cited where the paper defines it.
C. FLAGGED PROOFS. Grep ${TEX}/reviews/audit_*.md for the unit ids of your file(s) together with "proof repair"; read the summary of ${TEX}/reviews/<key>.review.md for findings the referee could not repair (blocker, unrepaired, not repaired) and the section "REVIEW RESPONSES" of the evidence file. What is still unrepaired in the text: repair it now, to the standard of A (4).
D. EDITORS' ITEMS. The evidence file contains lines addressed to "the editors" (unresolved items). Apply those that concern the printed text of your file(s): a wrong or missing reference, a notation clash, a citation to make precise, an order problem inside the file. Do not act on blueprint-only items. Record each as applied or dismissed, with the reason.
E. STATUS SENTENCES. The whole paper exists now. A sentence saying that a Part, section or result is not yet written, will be written later, is deferred, belongs to a later installment, or is "planned", is replaced by the true cross-reference (label index) or removed.

STATEMENTS. Do not change the printed statement of an existing numbered result unless the Lean shows it to be wrong or the resolution of a Ledger item requires it (an object now defined, a hypothesis made explicit). For every statement you change or add: no Lean identifier in it; Lean totality conventions (x/0 = 0, log 0 = 0, truncated subtraction on naturals, junk values) made explicit and never silently carried or dropped; exactly the hypotheses, quantifier order, constants and ranges of the first Lean root on its \\Lean line (or a correctly proved stronger form: say so); one letter, one meaning; every object defined at that point of the paper. An independent auditor will compare each changed or added statement with the Lean.
KEEP all existing labels, origin marks and \\Lean lines, and the order of the results. Do not rewrite text that has no fault: this is a closing edit, not a redraft. LENGTH: a few lines per item of kinds (1) to (3); for kind (4) what the argument needs, as a research paper prints it; as a guide, at most about ${pages} added pages for this job.

OUTPUT FILES (edit only these):
- the section file(s) named above;
- the evidence file(s) ${TEX}/sections/<key>.evidence.md: APPEND a section "CLOSURE" (per Ledger item: kind (1) to (5); the Lean declarations read, each PROOF-READ or STATEMENT-READ; the action), and the new pointers under "DELEGATED TO THE FORMALIZATION";
- one closure report per file, ${TEX}/reviews/closure/<key>.closure.md, with exactly these headings: "## ITEMS" (table: Ledger label | item | kind | action), "## CHANGED OR ADDED RESULTS" (one label per line, marked changed or added, with one phrase; this list goes to the auditor: omit nothing), "## STILL OPEN" (label; what; Lean entry points; size), "## APPENDIX A REQUESTS" (complete entries), "## REQUESTS TO OTHER FILES" (what a file you may not edit should change: label and reason), "## EDITORS' ITEMS" (applied / dismissed).
BUILD each file after editing until it compiles with 0 undefined control sequences:  ${HARNESS} "${TEX}/sections/<key>.tex" --name <key>_close   (undefined references to results of OTHER files are expected when a file is compiled alone; but a \\cref to a label that is in neither your file nor the label index is an error: fix it).
In the structured answer: count the Ledger ITEMS by the kind you gave them; "still_open" lists the labels of the Ledger remarks that remain, each with a phrase; "changed_or_added" lists the labels of every numbered result whose printed statement you changed or which you added.`
}

const SCHEMA = { type: 'object', properties: {
  compiled: { type: 'boolean' },
  ledger_remarks_before: { type: 'number' },
  ledger_remarks_after: { type: 'number' },
  items: { type: 'number' },
  written_elsewhere: { type: 'number' },
  classical: { type: 'number' },
  routine: { type: 'number' },
  real_argument_written: { type: 'number' },
  still_open: { type: 'array', items: { type: 'string' } },
  changed_or_added: { type: 'array', items: { type: 'string' } },
  flagged_proofs_repaired: { type: 'number' },
  appendix_requests: { type: 'number' },
  pages_added: { type: 'number' },
  notes: { type: 'string', description: 'at most 60 words: anything the chief editor must know' },
}, required: ['compiled', 'ledger_remarks_before', 'ledger_remarks_after', 'still_open', 'changed_or_added'] }

phase('Close')
log(`Closing pass: ${JOBS.length} jobs, ${JOBS.reduce((a, j) => a + j.keys.length, 0)} files, ${JOBS.reduce((a, j) => a + j.ledger, 0)} Ledger remarks; ${JOBS.filter(j => j.model === 'fable').length} jobs on Fable`)
const res = await parallel(JOBS.map(j => () => {
  const opts = j.model === 'fable' ? { effort: 'xhigh' } : { model: 'opus', effort: 'xhigh' }
  return agent(prompt(j), { ...opts, label: `close:${j.id}`, phase: 'Close', schema: SCHEMA }).then(r => {
    if (r) log(`${j.id}: Ledger ${r.ledger_remarks_before} -> ${r.ledger_remarks_after}; ${(r.changed_or_added || []).length} statements changed or added; ${r.compiled ? 'compiled' : 'NOT COMPILED'}`)
    return r ? { id: j.id, keys: j.keys, model: j.model, ...r } : null
  })
}))
const ok = res.filter(Boolean)
return {
  jobs: JOBS.length, done: ok.length,
  failed: JOBS.filter((j, i) => !res[i]).map(j => j.id),
  ledger_before: ok.reduce((a, r) => a + (r.ledger_remarks_before || 0), 0),
  ledger_after: ok.reduce((a, r) => a + (r.ledger_remarks_after || 0), 0),
  real_arguments_written: ok.reduce((a, r) => a + (r.real_argument_written || 0), 0),
  changed_or_added: ok.reduce((a, r) => a + (r.changed_or_added || []).length, 0),
  not_compiled: ok.filter(r => !r.compiled).map(r => r.id),
  results: ok,
}
