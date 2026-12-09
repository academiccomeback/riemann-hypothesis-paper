export const meta = {
  name: 'rh-paper-closure-pass4',
  description: 'Fourth closing pass of the paper: one closing editor per section file writes the sub-engines that the remaining Ledger remarks name',
  phases: [
    { title: 'Close', detail: 'one closing editor per file: Opus xhigh; Fable xhigh on the files whose open items are the largest' },
  ],
}

const ROOT = 'E:/Riemann Hypothesis'
const BP = ROOT + '/paper/blueprint'
const TEX = ROOT + '/paper/tex'
const HARNESS = `python "${TEX}/build_section.py"`
const JOBS = [{"key": "P6_S6_c", "part": 6, "ledger": 1, "labels": ["res:P6.S6.R19.L5.ledger"], "chars": 1666, "model": "opus"}, {"key": "P6_S6_e", "part": 6, "ledger": 6, "labels": ["res:P6.S6.R42.L8led", "res:P6.S6.R42.L9led", "res:P6.S6.R42.L12led", "res:P6.S6.R42.L13led", "res:P6.S6.R42.L15led", "res:P6.S6.R42.Ledger"], "chars": 21733, "model": "fable"}, {"key": "P7_S5_d", "part": 7, "ledger": 2, "labels": ["res:P7.S5.R13.L9.ledger", "res:P7.S5.R13.ledger"], "chars": 4978, "model": "opus"}, {"key": "P7_S5_e", "part": 7, "ledger": 4, "labels": ["res:P7.S5.R19.L2.ledger", "res:P7.S5.R19.L5.ledger", "res:P7.S5.R19.L6.ledger", "res:P7.S5.R19.ledger"], "chars": 7972, "model": "opus"}, {"key": "P7_S6_c", "part": 7, "ledger": 1, "labels": ["res:P7.S6.R15.Ledger"], "chars": 4043, "model": "opus"}, {"key": "P7_S7_f", "part": 7, "ledger": 1, "labels": ["rem:P7.S7.R33.ledger"], "chars": 6404, "model": "fable"}, {"key": "P7_S7_g", "part": 7, "ledger": 1, "labels": ["res:P7.S7.R13.Ledger"], "chars": 3905, "model": "opus"}, {"key": "P8_S4_f", "part": 8, "ledger": 1, "labels": ["rem:P8.S4.R07.ledger"], "chars": 9244, "model": "opus"}, {"key": "P8_S4_g", "part": 8, "ledger": 1, "labels": ["rem:P8.S4.R31.ledger"], "chars": 3808, "model": "opus"}, {"key": "P8_S5_a", "part": 8, "ledger": 1, "labels": ["res:P8.S5.R03.Ledger"], "chars": 3990, "model": "opus"}, {"key": "P8_S5_b", "part": 8, "ledger": 1, "labels": ["rem:P8.S5.R24.ledger"], "chars": 2021, "model": "opus"}, {"key": "P8_S5_g", "part": 8, "ledger": 1, "labels": ["res:P8.S5.R18.ledger"], "chars": 3774, "model": "opus"}, {"key": "P8_S6_a", "part": 8, "ledger": 1, "labels": ["rem:P8.S6.R05.ledger"], "chars": 2790, "model": "opus"}, {"key": "P9_S4_b", "part": 9, "ledger": 2, "labels": ["rem:P9.S4.R11.ledger", "rem:P9.S4.R09.ledger"], "chars": 4666, "model": "opus"}, {"key": "P9_S6_c", "part": 9, "ledger": 1, "labels": ["res:P9.S6.R09.Rem"], "chars": 3293, "model": "fable"}, {"key": "P9_S8_d", "part": 9, "ledger": 1, "labels": ["res:P9.S8.R06c.R1"], "chars": 5107, "model": "opus"}, {"key": "P10_S5_b", "part": 10, "ledger": 1, "labels": ["rem:P10.S5.R08.L1.ledger"], "chars": 3386, "model": "opus"}, {"key": "P10_S5_c", "part": 10, "ledger": 2, "labels": ["rem:P10.S5.R11.L1.ledger", "rem:P10.S5.R12.ledger"], "chars": 3841, "model": "opus"}, {"key": "P10_S8_c", "part": 10, "ledger": 2, "labels": ["rem:P10.S8.R17.L2.ledger", "rem:P10.S8.R19.L3.ledger"], "chars": 5634, "model": "opus"}, {"key": "P11_S4_b", "part": 11, "ledger": 1, "labels": ["rem:P11.S4.R04.ledger"], "chars": 6531, "model": "opus"}, {"key": "P12_S8_b", "part": 12, "ledger": 1, "labels": ["res:P12.S8.R18.R1"], "chars": 2684, "model": "opus"}, {"key": "P13_S4_b", "part": 13, "ledger": 7, "labels": ["rem:P13.S4.R23.L5.ledger", "rem:P13.S4.R23.L6.ledger", "rem:P13.S4.R23.L7.ledger", "rem:P13.S4.R23.L8.ledger", "rem:P13.S4.R23.L9.ledger", "rem:P13.S4.R23.L11.ledger", "rem:P13.S4.R23.ledger"], "chars": 16961, "model": "fable"}, {"key": "P13_S4_c", "part": 13, "ledger": 3, "labels": ["rem:P13.S4.R02.L15.ledger", "rem:P13.S4.R02.L7.ledger", "rem:P13.S4.R02.L18.ledger"], "chars": 2905, "model": "opus"}, {"key": "P13_S4_d", "part": 13, "ledger": 1, "labels": ["res:P13.S4.R39.R3"], "chars": 5760, "model": "opus"}, {"key": "P13_S5_b", "part": 13, "ledger": 1, "labels": ["rem:P13.S5.R06.ledger"], "chars": 3957, "model": "opus"}, {"key": "P14_S2_c", "part": 14, "ledger": 1, "labels": ["rem:P14.S2.R26.L2.ledger"], "chars": 1510, "model": "opus"}, {"key": "P14_S2_e", "part": 14, "ledger": 1, "labels": ["rem:P14.S2.R14.ledger"], "chars": 3682, "model": "opus"}, {"key": "P14_S2_h", "part": 14, "ledger": 1, "labels": ["rem:P14.S2.R30.ledger"], "chars": 2899, "model": "opus"}, {"key": "P14_S2_i", "part": 14, "ledger": 1, "labels": ["res:P14.S2.R30ba.ledger"], "chars": 3391, "model": "opus"}, {"key": "P14_S2_j", "part": 14, "ledger": 1, "labels": ["rem:P14.S2.R31b.ledger"], "chars": 5210, "model": "opus"}, {"key": "P14_S2_k", "part": 14, "ledger": 7, "labels": ["rem:P14.S2.R31e.L15.ledger", "rem:P14.S2.R31e.L16.ledger", "rem:P14.S2.R31e.L1.ledger", "rem:P14.S2.R31e.L3.ledger", "rem:P14.S2.R31e.L17.ledger", "rem:P14.S2.R31e.L19.ledger", "rem:P14.S2.R31e.ledger"], "chars": 12702, "model": "fable"}, {"key": "P14_S4_a", "part": 14, "ledger": 1, "labels": ["rem:P14.S4.D15.ledger"], "chars": 2914, "model": "opus"}, {"key": "P14_S4_c", "part": 14, "ledger": 1, "labels": ["res:P14.S4.R14b.L1.ledger"], "chars": 3866, "model": "opus"}]
const RUN = 1
const safe = (id) => String(id).replace(/[^A-Za-z0-9_]/g, '_')

const COMMON = `
PROJECT CONTEXT
We are finishing ONE formal mathematics paper that presents, in ordinary mathematics, the Lean 4 proof of the Riemann Hypothesis and of GRH for Dirichlet L-functions formalized by L. Alpöge (175,187 Lean files, 17.5M lines, no comments; READ-ONLY at ${ROOT}/lean-archive/lean/src). The Lean source is the only source of truth.
STATE OF THE PAPER (9 Dec 2026). The whole paper exists: 301 body-only LaTeX files ${TEX}/sections/<key>.tex (key = P<part>_S<section>[_<letter>]; Parts 0 to 14; P15 = Appendix A, the classical theorems in the form used; P16 = Appendices B to D), about 9,000 pages, about 4,800 numbered results. Each has an evidence file ${TEX}/sections/<key>.evidence.md. A remark titled "Ledger" marks an open item: an argument of the Lean that is not yet on the page. Three closing passes (30 Nov; 1 to 2 Dec; 5 to 7 Dec) removed 368 of 427 such remarks. 59 REMAIN, IN 33 FILES. THIS FOURTH PASS WRITES WHAT THEY NAME, so that the paper can be released as finished.
- ${TEX}/reviews/label_index.tsv : EVERY label of the paper (columns: label, file key, environment, title; about 5,150 lines). Grep it (by label prefix such as "res:P10.S3", or by a word of a title) to find where an object is defined or a fact is proved NOW. To read a result: Grep its label in ${TEX}/sections/<file key>.tex, then Read around that line.
- ${BP}/blueprint.md (360 KB: never read it whole; Grep a heading, then Read with offset/limit): "## STRATEGY", "## CONVENTIONS" (global notation C.2, parameter hierarchy C.4), "## STYLE RULES FOR WRITERS" (rules W1 to W12, BINDING), "## APPENDIX A LIST". ${BP}/results_part<N>.jsonl : one JSON line per planned result of Part N.
- ${BP}/trace2/*.md and ${BP}/trace2/parameters.md : tables Lean predicate -> mathematical meaning, and the parameters of the proof with their hierarchy.
- ${TEX}/macros.tex (the global notation as LaTeX macros: use these and nothing else for the symbols they define; \\LeanRef, \\Lean, \\Origin are defined there) and ${TEX}/preamble.tex (theorem environments theorem, proposition, lemma, corollary, definition, construction, remark).

LOOKUP TOOLS over a prebuilt declaration index (use these exact absolute paths, from any directory):
    python -X utf8 "${ROOT}/analysis/rhx.py" <cmd> ...   cmds: show NAME [--max N] | deps NAME | users NAME | kids NAME | up NAME | find SUBSTR | files SUBSTR | infile PATH   (all take --limit N)
    python "${ROOT}/analysis/rhq.py" <cmd> ...            cmds: src NAME [--max N] | sig NAME | top PREFIX | dirs PREFIX | path A B | depsin NAME PREFIX | file PATH [--from L] [--to L] | sql "SELECT ..."
"sig" prints only the statement, "src" the whole declaration with its proof. The index is textual: it misses dot-notation calls; "no path" answers are not evidence. Directory and file names in the archive are scrambled and mean nothing; only statements and proof bodies count. Much content hides in structures with many fields: unfold them (src on the structure).

RULES
- READ-ONLY everywhere except the output files named in your assignment and your private scratch directory (named in the assignment; create it if needed). Never edit the blueprint files, macros.tex, preamble.tex, label_index.tsv, or a section file that is not yours. Never delete, move or rename anything. No git, no installs, no network. Never touch a .claude folder. Absolute paths; do not cd.
- Protect your context: the section files are large now (100 to 300 KB): never Read one whole; Grep a label, then Read around it with offset/limit. Use sig, src --max. A Python script that contains a backslash must be written to a file in your scratch directory with the Write tool and run from there (a shell heredoc or a quoted one-liner loses backslashes).
- Honesty about evidence: PROOF-READ (you read the Lean proof body and your text follows it), STATEMENT-READ, INFERRED. Never present an inference as fact. Never paper over a step: an honest open item is acceptable in the final paper, a false "complete" is not. AN OUTLINE IS NOT A PROOF: a paragraph that names the steps of a Lean development without proving them or delegating each to a declaration whose statement you have read does not close an item.
- Every piece of Lean you quote in a report or in the evidence file is pasted from the lookup tool's output, never retyped or formed by analogy.
- ASCII only in the .tex file (accents and symbols by LaTeX commands): a raw Unicode character is lost in the build.
- Your final answer is consumed by a program: return only the structured fields requested, briefly.

LEVEL OF DETAIL (fixed by the user; where it differs from rule W1, W3 or W7 of the blueprint, THIS PARAGRAPH WINS)
The paper is a careful research paper, not a line-by-line rendering of the Lean. Statements stay exactly faithful to the Lean. The steps of a proof are of three kinds, treated differently:
 (a) REAL ARGUMENT (an idea, a construction, an estimate that carries the proof, a case distinction that matters, an interchange of limits that needs a reason, any step a specialist would not see at once): written out following the Lean, or, when it is long, sketched so that every key step and every intermediate statement is on the page.
 (b) CLASSICAL RESULT: cited precisely (an Appendix A entry, or a named theorem of a standard textbook).
 (c) ROUTINE VERIFICATION (algebraic bookkeeping, unfolding of definitions, a direct computation, a standard estimate whose method is evident, a check of finitely many cases, a measurability or integrability check with no idea in it): ONE sentence that says what is verified and by which method, ending with a pointer to the Lean declaration that proves it, in the form "(formalized as \\LeanRef{Full.Lean.name})" (underscores escaped as \\_). Such a pointer is a legitimate justification and is NOT a gap. It is allowed only when you have read the statement of that declaration (sig) and it says what your sentence says, and when you are confident, from its proof body or from its size and the lemmas it calls, that no real argument hides in it. List every new pointer in the evidence file under "DELEGATED TO THE FORMALIZATION" (declaration; STATEMENT-READ or PROOF-READ; one phrase saying why it is routine).
Never hide a real argument behind a pointer of kind (c).

WHAT THIS PASS IS (binding)
Three closing editors have been through your file. Their reports: ${TEX}/reviews/closure_pass1/<key>.closure.md (30 Nov), ${TEX}/reviews/closure_pass2/<key>.closure.md and <key>.referee2.md where it exists (1 to 2 Dec), ${TEX}/reviews/closure_pass3/<key>.closure.md and <key>.referee3.md (5 to 7 Dec; that pass wrote most of the lemmas now around the open items). READ the pass-3 report and its referee report first, then the last CLOSURE sections of the evidence file. The pass-3 referee's notes, with Lean pasted from the lookup tool, are in ${TEX}/build/scratch_ref3_<key>/blind_lean_notes.md when they exist (large: Grep them, never read them whole); they save unfolding again, but they are another editor's notes: check what you use.
Do not redo what is resolved, and do not rewrite what earlier passes wrote unless you prove it wrong against the Lean (then repair it and record it under EDITORS' ITEMS).
WHAT REMAINS are the sub-engines that three editors did not put on the page. Each remaining remark names its Lean entry points with their size ("dom N", or "N dominated declarations", is the number of declarations the entry point dominates in the dependency graph). They are finite, named developments, and YOUR WHOLE RUN GOES TO WRITING THEM:
 - Take the entry points ONE AT A TIME, smallest first, and finish each before you start the next. For each: sig, then src; list what it calls (rhx.py deps, kids); read the proof bodies level by level until you hold the argument; then put it on the page as numbered lemmas placed before the result that uses them, each with a faithful statement, \\Origin{F}, a \\Lean{...} line and a proof at the LEVEL OF DETAIL above. For an entry point that dominates more than about 300 declarations, write the chain of intermediate statements in order, each stated precisely, each link proved or delegated by a pointer of kind (c): the item is closed when every idea that carries it is on the page, not when every declaration is rendered.
 - When an entry point is written, remove it from the remark. When all entry points of a remark are written, remove the remark and rewrite the sentences that leaned on it. A remark that named five sub-engines and now names two, with three written, is progress; five half-written ones are not.
 - Before you write an argument, Grep the label index: another file may prove it now (then cite it by \\cref and drop the item, after reading that result's printed statement).
UPSTREAM ITEMS. Some remarks, or items of a remark, only record that a result depends on an open item of ANOTHER file (they cite that file's Ledger label by \\cref). You cannot edit that file, and another editor is closing it during this same pass. Do not write the upstream development here. Leave such an item as ONE sentence that cites the upstream label, and list it under "## INHERITED" in your report (your remark's label; the upstream label). A referee who runs after all editors have finished will remove the inherited items whose upstream is closed.
Never change a statement of Part 0 or Part I; what they should change goes under REQUESTS TO OTHER FILES.
`

const prompt = (j) => {
  const hard = j.model === 'fable' ? `
THIS JOB WAS GIVEN TO THE STRONGEST EDITOR BECAUSE THE OPEN ITEMS OF THIS FILE ARE AMONG THE LARGEST AND HARDEST OF THE PAPER (three passes did not get them onto the page). Reconstruct the real arguments from the Lean and write them, at research-paper level, with every key step and intermediate statement; delegate only what is routine. Depth before breadth: one sub-engine fully written is worth more than a survey of all of them.` : ''
  const again = RUN > 1 ? `
THIS IS A FOLLOW-UP RUN OF THE FOURTH PASS ON THIS FILE: an editor worked on it earlier today and made progress but did not finish. Its report is ${TEX}/reviews/closure/${j.key}.closure.md and (kept copy) ${TEX}/reviews/closure/${j.key}.closure.run${RUN - 1}.md: read it first, continue with the entry points it left open, and do not redo what it wrote. Your own report goes to ${TEX}/reviews/closure/${j.key}.closure.run${RUN}.md (same headings), and you also APPEND your rows to the tables of ${TEX}/reviews/closure/${j.key}.closure.md so that it describes the whole fourth pass.` : ''
  return `${COMMON}
YOUR ASSIGNMENT (closing editor, fourth pass, file ${j.key}). Bring to final form: ${TEX}/sections/${j.key}.tex. It holds ${j.ledger} remark${j.ledger === 1 ? '' : 's'} titled "Ledger" (Grep for "Ledger"): ${j.labels.join(', ')}.${hard}${again}
Private scratch directory: ${TEX}/build/scratch_close4_${safe(j.key)}/

A. RESOLVE THE LEDGER REMARKS. A remark usually lists several items or entry points. Take each on its own, and act according to its kind:
 (1) WRITTEN ELSEWHERE NOW. The object is defined, or the fact proved, in a file of the paper. Open that result and read its printed statement: it must give what your text uses, under hypotheses your text has available. Then cite it by \\cref{<label>} at the place of use and drop the item. If it gives less than needed, close the difference here by an argument, or keep the item and say exactly what differs.
 (2) CLASSICAL RESULT (a theorem of the literature, in the form in which the Lean states or uses it). Cite it at the place of use by the Appendix A entry (labels res:A.<n>.<m>, files P15_S*.tex; Grep the label index) when one covers it; when none does, name the theorem and a standard reference in the sentence, and write a complete proposed Appendix A entry (the statement in the form used, with all hypotheses; the reference by author, title, chapter or section; never a theorem number you are not sure of) under "APPENDIX A REQUESTS" in your report. When the Lean PROVES a classical result from scratch, say so in one sentence and point to the declaration by \\LeanRef.
 (3) ROUTINE VERIFICATION: one sentence and a pointer, kind (c) of the LEVEL OF DETAIL.
 (4) REAL ARGUMENT: WRITE IT, as described under WHAT THIS PASS IS. New lemmas get labels res:<unit id>.L<n>, continuing the numbering already used for that unit in the file (check in the label index AND in the file that the label is free), \\Origin{F}, a \\Lean{...} line with the full Lean names (underscores as \\_), and a proof.
 (5) STILL OPEN: only what, after real work with the Lean, cannot be put on the page in this run. Keep ONE remark titled "Ledger" for that result, rewritten to say exactly what remains unexplained, with the Lean entry points and their size, and nothing that has been resolved.
 (6) INHERITED from another file: see UPSTREAM ITEMS.
B. WHAT LEANED ON THE LEDGER. Proofs and sentences that leaned on a ledgered fact ("holds conditionally", "modulo the Ledger", "not unfolded here", "is not reconstructed", "outline") are rewritten to say what is now true.

STATEMENTS. Do not change the printed statement of an existing numbered result unless the Lean shows it to be wrong or the resolution of an item requires it. For every statement you change or add: no Lean identifier in it; Lean totality conventions (x/0 = 0, log 0 = 0, truncated subtraction on naturals, junk values) made explicit and never silently carried or dropped; exactly the hypotheses, quantifier order, constants and ranges of the first Lean root on its \\Lean line (or a correctly proved stronger form: say so); a structure with many fields is rendered field by field; one letter, one meaning; every object defined at that point of the paper. An independent referee will compare each changed or added statement with the Lean and read each new proof against the Lean proof body.
KEEP all existing labels, origin marks and \\Lean lines, and the order of the results. LENGTH: what the arguments need, as a research paper prints them; as a guide, at most about 40 added pages for this run.

OUTPUT FILES (edit only these):
- ${TEX}/sections/${j.key}.tex (keep its line ends as they are);
- ${TEX}/sections/${j.key}.evidence.md: APPEND a section "CLOSURE (fourth pass, 9 Dec 2026)" (per item: kind (1) to (6); the Lean declarations read, each PROOF-READ or STATEMENT-READ; the action), and the new pointers under "DELEGATED TO THE FORMALIZATION";
- the report ${TEX}/reviews/closure/${j.key}.closure.md (it REPLACES the third-pass report in that folder; a copy of that one is kept in reviews/closure_pass3/, which you must not edit), with exactly these headings: "## ITEMS" (table: Ledger label | item or entry point | kind | action), "## CHANGED OR ADDED RESULTS" (one label per line, marked changed or added, with one phrase; this list goes to the referee: omit nothing), "## STILL OPEN" (label; what; Lean entry points; size), "## INHERITED" (label of your remark; upstream label), "## APPENDIX A REQUESTS" (complete entries), "## REQUESTS TO OTHER FILES" (what a file you may not edit should change: label and reason), "## EDITORS' ITEMS". List only what THIS pass did. If a write under reviews/ is refused, write the report under the same file name in your scratch directory and say so in notes.
BUILD after editing until it compiles with 0 undefined control sequences and 0 multiply defined labels:  ${HARNESS} "${TEX}/sections/${j.key}.tex" --name ${j.key}_close4   (undefined references to results of OTHER files are expected when a file is compiled alone; but a \\cref to a label that is in neither your file nor the label index is an error: fix it).
In the structured answer: entry_points_written and entry_points_open count the Lean entry points (sub-engines) named by the remarks that you wrote out in full, and those still named as open in your file (not counting inherited ones); "still_open" lists the labels of the Ledger remarks that remain because of open work IN THIS FILE, each with a phrase; "inherited" the labels of remarks or items that remain only because an upstream file is open, each with the upstream label; "changed_or_added" the labels of every numbered result whose printed statement you changed or which you added.`
}

const SCHEMA = { type: 'object', properties: {
  compiled: { type: 'boolean' },
  ledger_remarks_before: { type: 'number' },
  ledger_remarks_after: { type: 'number' },
  entry_points_written: { type: 'number' },
  entry_points_open: { type: 'number' },
  written_elsewhere: { type: 'number' },
  classical: { type: 'number' },
  routine: { type: 'number' },
  real_argument_written: { type: 'number' },
  still_open: { type: 'array', items: { type: 'string' } },
  inherited: { type: 'array', items: { type: 'string' } },
  changed_or_added: { type: 'array', items: { type: 'string' } },
  appendix_requests: { type: 'number' },
  pages_added: { type: 'number' },
  notes: { type: 'string', description: 'at most 60 words: anything the chief editor must know' },
}, required: ['compiled', 'ledger_remarks_before', 'ledger_remarks_after', 'entry_points_written', 'entry_points_open', 'still_open', 'inherited', 'changed_or_added'] }

phase('Close')
log(`Fourth closing pass, run ${RUN}: ${JOBS.length} files, ${JOBS.reduce((a, j) => a + j.ledger, 0)} Ledger remarks; ${JOBS.filter(j => j.model === 'fable').length} on Fable`)
const res = await parallel(JOBS.map(j => () => {
  const opts = j.model === 'fable' ? { effort: 'xhigh' } : { model: 'opus', effort: 'xhigh' }
  return agent(prompt(j), { ...opts, label: `close4:${j.key}`, phase: 'Close', schema: SCHEMA }).then(r => {
    if (r) log(`${j.key}: Ledger ${r.ledger_remarks_before} -> ${r.ledger_remarks_after} (${(r.inherited || []).length} inherited); entry points ${r.entry_points_written} written, ${r.entry_points_open} open; ${(r.changed_or_added || []).length} results changed or added; ${r.compiled ? 'compiled' : 'NOT COMPILED'}`)
    return r ? { key: j.key, model: j.model, before: r.ledger_remarks_before, after: r.ledger_remarks_after, written: r.entry_points_written, open: r.entry_points_open, inherited: (r.inherited || []).length, changed: (r.changed_or_added || []).length, compiled: r.compiled } : null
  })
}))
const ok = res.filter(Boolean)
return {
  jobs: JOBS.length, done: ok.length,
  failed: JOBS.filter((j, i) => !res[i]).map(j => j.key),
  ledger_before: ok.reduce((a, r) => a + (r.before || 0), 0),
  ledger_after: ok.reduce((a, r) => a + (r.after || 0), 0),
  entry_points_written: ok.reduce((a, r) => a + (r.written || 0), 0),
  entry_points_open: ok.reduce((a, r) => a + (r.open || 0), 0),
  changed_or_added: ok.reduce((a, r) => a + (r.changed || 0), 0),
  not_compiled: ok.filter(r => !r.compiled).map(r => r.key),
  rows: ok.map(r => `${r.key} ${r.model} ${r.before}->${r.after} inh${r.inherited} w${r.written} o${r.open} ch${r.changed}`),
}
