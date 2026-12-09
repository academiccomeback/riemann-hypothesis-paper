export const meta = {
  name: 'rh-paper-stage2-dec9',
  description: 'Fourth closing pass, follow-up runs per file until closed or capped; then independent referees of everything not yet refereed today',
  phases: [
    { title: 'Close', detail: 'follow-up closing runs, one file at a time per file, Opus xhigh (first run Fable where marked)' },
    { title: 'Referee', detail: 'after all closing runs: Opus xhigh referees, in turn on each file, about 22 results per run' },
  ],
}

const ROOT = 'E:/Riemann Hypothesis'
const BP = ROOT + '/paper/blueprint'
const TEX = ROOT + '/paper/tex'
const HARNESS = `python "${TEX}/build_section.py"`
const WAVE0 = 2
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

const prompt = (j, RUN, restored) => {
  const hard = j.model === 'fable' ? `
THIS JOB WAS GIVEN TO THE STRONGEST EDITOR BECAUSE THE OPEN ITEMS OF THIS FILE ARE AMONG THE LARGEST AND HARDEST OF THE PAPER (three passes did not get them onto the page). Reconstruct the real arguments from the Lean and write them, at research-paper level, with every key step and intermediate statement; delegate only what is routine. Depth before breadth: one sub-engine fully written is worth more than a survey of all of them.` : ''
  const again = RUN > 1 ? `
THIS IS A FOLLOW-UP RUN OF THE FOURTH PASS ON THIS FILE: an editor worked on it earlier today and made progress but did not finish. Its report is ${TEX}/reviews/closure/${j.key}.closure.md and (kept copy) ${TEX}/reviews/closure/${j.key}.closure.run${RUN - 1}.md: read it first, continue with the entry points it left open, and do not redo what it wrote. Your own report goes to ${TEX}/reviews/closure/${j.key}.closure.run${RUN}.md (same headings), and you also APPEND your rows to the tables of ${TEX}/reviews/closure/${j.key}.closure.md so that it describes the whole fourth pass.` : ''
  const rest = restored ? `
TODAY AN INDEPENDENT REFEREE READ THIS FILE (its report: ${TEX}/reviews/closure/${j.key}.referee4.md, with ${j.key}.referee4_2.md if it exists: read the sections PROOF REVIEW and LEDGER REMARKS first). Where a proof of the third pass was only an outline it put a remark titled "Ledger" directly after that proof, saying what is not on the page. Those remarks are your work: write what they name.` : ''
  return `${COMMON}
YOUR ASSIGNMENT (closing editor, fourth pass, file ${j.key}). Bring to final form: ${TEX}/sections/${j.key}.tex. It holds ${j.ledger} remark${j.ledger === 1 ? '' : 's'} titled "Ledger" (Grep for "Ledger")${j.labels && j.labels.length ? ': ' + j.labels.join(', ') : ''}.${hard}${again}${rest}${j.note ? ' NOTE FOR THIS FILE (binding): ' + j.note : ''}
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

const CONTEXT = (part) => `
PROJECT CONTEXT
We are finishing ONE formal mathematics paper that presents, in ordinary mathematics, the Lean 4 proof of the Riemann Hypothesis and of GRH for Dirichlet L-functions formalized by L. Alpöge (READ-ONLY Lean source at ${ROOT}/lean-archive/lean/src; it is the only source of truth). The paper is 301 body-only LaTeX files ${TEX}/sections/<key>.tex (Parts 0 to XIV = P0 to P14; Appendix A = P15: the classical results in the form used, labels res:A.<n>.<m>; Appendices B to D = P16). The paper's design: ${BP}/blueprint.md (360 KB; never read it whole: Grep a heading, then Read with offset/limit; sections "## CONVENTIONS" and "## STYLE RULES FOR WRITERS" matter here) and ${BP}/results_part${part}.jsonl (one JSON line per planned result). Notation: ${TEX}/macros.tex. Meaning of the proof's objects and parameters: ${BP}/trace2/*.md. Every label of the paper: ${TEX}/reviews/label_index.tsv (columns: label, file key, environment, title); to read a result of another file, Grep its label in ${TEX}/sections/<file key>.tex and Read around that line.
LOOKUP TOOLS (exact absolute paths):   python "${ROOT}/analysis/rhq.py" sig NAME | src NAME [--max N] | file PATH [--from L] [--to L] | sql "SELECT ..."     and     python -X utf8 "${ROOT}/analysis/rhx.py" show NAME | deps NAME | kids NAME | find SUBSTR | users NAME
"sig" prints a statement, "src" the whole declaration with its proof. Much content hides in structures with many fields: unfold them (src on the structure). Directory and file names in the archive mean nothing.
LEVEL OF DETAIL OF THE PAPER (fixed by the user): a careful research paper, not a line-by-line rendering of the Lean. Statements are exactly faithful to the Lean. In a proof, (a) a REAL ARGUMENT (an idea, a construction, an estimate that carries the proof, a case distinction that matters, an interchange of limits that needs a reason, any step a specialist would not see at once) is written out, or sketched so that every key step and every intermediate statement is on the page; (b) a CLASSICAL RESULT is cited precisely (an Appendix A entry res:A.<n>.<m>, or a named theorem with a standard reference); (c) a ROUTINE VERIFICATION gets one sentence and a pointer "(formalized as \\LeanRef{Full.Lean.name})", which is a legitimate justification and not a gap, provided the declaration's statement says what the sentence says and no real argument hides in it.
WORKING RULES: the section files are large (100 to 300 KB): never Read one whole; Grep a label, then Read around it with offset/limit. A Python script that contains a backslash must be written to a file in your scratch directory with the Write tool and run from there (a shell heredoc or a quoted one-liner loses backslashes). Every piece of Lean you quote in a report is pasted from the lookup tool's output, never retyped. ASCII only in the .tex file (accents and symbols by LaTeX commands). Never delete, move or rename anything; no git, no installs, no network; never touch a .claude folder; absolute paths; do not cd. Never change a statement of Part 0 or Part I. Return only the structured fields.`

const list = (xs) => xs.length ? xs.join(', ') : '(none)'

const refPrompt = (r) => {
  const idx = r.idx || (r.half === 'b' ? 2 : 1), of = r.of || (r.half ? 2 : 1)
  const rep = r.rep || 'referee4'
  const sfx = idx > 1 ? '_' + idx : ''
  const WAVE = r.wave || WAVE0
  const split = of > 1 ? `
THE LIST OF THIS FILE IS SPLIT BETWEEN ${of} REFEREES WHO WORK ONE AFTER THE OTHER. You are number ${idx}.${idx > 1 ? ' The earlier ones have finished and repaired in place (reports ' + TEX + '/reviews/closure/' + r.key + '.' + rep + '*.md): do not redo their work.' : ''} Check only your list; the rest of the list is another referee's.` : ''
  const p4 = r.pass4 ? `
TODAY a fourth closing editor (a Claude model, in one or several runs before you) worked on the remaining Ledger remarks of this file. Its reports: ${TEX}/reviews/closure/${r.key}.closure.md and ${r.key}.closure.run<N>.md where they exist. What it changed or added is in your list under FOURTH PASS; nobody has checked it. The file as it stood before that editor: ${TEX}/build/before_pass4/${r.key}.tex.${r.refereed1 ? ' Everything else in this file was refereed earlier today (report ' + TEX + '/reviews/closure/' + r.key + '.referee4.md): do not redo it.' : ''}` : ''
  return `${CONTEXT(r.part)}

YOUR ASSIGNMENT (independent referee of ONE section file, 9 Dec 2026): ${TEX}/sections/${r.key}.tex.
Since the edition of 2 Dec 2026 this file was edited by a closing editor and a referee of ANOTHER system (5 to 7 Dec: a third closing pass that wrote new lemmas and proofs in place of remarks titled "Ledger", the open items of the paper; some files also received new definitions and corrected citations). Nobody outside that system has checked that work. You are the independent check, and you did not write this file.${p4}
- The file as it stood on 2 Dec: ${TEX}/build/${r.snapshot}/${r.key}.tex (read-only; diff a result against it when you need to see exactly what changed).
- The third pass's reports (claims, not facts): ${TEX}/reviews/closure_pass3/${r.key}.closure.md and ${r.key}.referee3.md; that referee's notes with pasted Lean: ${TEX}/build/scratch_ref3_${r.key}/blind_lean_notes.md (may be absent; large: Grep it). Evidence file: ${TEX}/sections/${r.key}.evidence.md.
- MEASURED on 6 Dec, in a random sample of 45 statements of that pass audited by a Claude model: 16% needed a correction after that system's own referee (a hypothesis or clause of the Lean root left out; a neighbouring statement or a special case printed; one letter with two meanings; an object never defined; a Lean totality convention carried or dropped silently), and of the four longest proofs looked at, TWO WERE OUTLINES whose key steps were asserted without argument or pointer. So the proofs are where the risk is. Quoted "Lean evidence" in that system's reports is not always verbatim: read every declaration yourself.${split}
RESULTS TO CHECK (${r.n}):
 ADDED since 2 Dec (statement and proof): ${list(r.added)}
 STATEMENT CHANGED since 2 Dec (statement and proof): ${list(r.stmt)}
 PROOF CHANGED since 2 Dec, statement as it was (proof only; small changes may be a corrected citation or pointer): ${list(r.proof)}${r.pass4 ? '\n FOURTH PASS, changed or added today (statement and proof): ' + list(r.p4 || []) : ''}
1. STATEMENT AUDIT, for the results listed with "statement". Work BLIND: for each result run sig on the first name of its \\Lean line, then src on every structure and predicate that statement uses, and write into your scratch notes what the Lean says BEFORE you read the printed statement closely. Then compare and decide: EXACT (says the same, or is a correctly proved stronger form: say which), DEVIATION (differs in a way that leaves it true: say how), WRONG (false, ill-defined at some point of its range, or not what the Lean proves), or NOT CHECKED (what you did not unfold is NOT CHECKED, never EXACT). Check every hypothesis, the order of quantifiers, every constant and range, the edge cases, that a structure with many fields is rendered field by field, and that each object is defined at that point of the paper. Correct each DEVIATION or WRONG statement in place (minimal change; keep labels, origin marks and \\Lean lines; no Lean identifier in a printed statement; Lean totality conventions made explicit).
2. PROOF REVIEW, for every result listed. Read the printed proof against the Lean proof body (src of the root and of the lemmas it calls, to the depth needed). THE OUTLINE TEST: for each step ask whether it is (i) proved on the page, (ii) an earlier numbered result (look it up in the label index and read its printed statement: it must give what is used, under hypotheses available here), (iii) an Appendix A entry that states it, or (iv) a routine verification with a pointer \\LeanRef whose declaration exists, whose statement says what the sentence says, and which hides no real argument (look at its size: rhx.py kids or deps; a pointer to a declaration that dominates hundreds of declarations is not routine unless the page says what happens inside it). A step that is none of the four is a gap. Does the proof prove the statement as it now stands? Redo the key computations. Severity: blocker = a wrong statement, a proof that is invalid or missing at an essential step, a real argument hidden behind a pointer at the essential step, or an outline presented as a proof; major = a real gap in a step, a missing hypothesis, a wrong constant, a wrong pointer or citation; minor = style, notation, exposition.
3. REPAIR IN PLACE every blocker and major that you can repair from the Lean in this run, to the LEVEL OF DETAIL above (write the missing step, or the missing lemma with label res:<unit id>.L<n> continuing the unit's numbering, checked free in the label index and in the file); re-check against the Lean whatever you change. What you cannot repair: put directly after the proof ONE remark titled "Ledger" that says exactly what remains unproved on the page, with the Lean entry points and their approximate size (number of declarations they dominate), and report the result under needs_proof_repair. If an editor removed a Ledger remark whose item is not in fact on the page, restore it in that form. Never paper over a step: an honest open item is acceptable in the final paper, a false "complete" is not.
4. LEDGER REMARKS STILL IN THE FILE (Grep "Ledger"): each must say exactly what is open, with Lean entry points and size, and list nothing that is resolved.${WAVE === 2 ? ' INHERITED ITEMS: a remark, or an item of one, that only records dependence on an open item of ANOTHER file (it cites that file\'s Ledger label): every closing editor has finished, so look at that file NOW (label index, then Grep the label in its section file). If the upstream remark is gone, or no longer lists that item, replace the sentence by a \\cref to the result that now proves it and drop the item (drop the whole remark if nothing else is in it, and rewrite the sentences that leaned on it); if it is still open there, keep ONE sentence citing it.' : ''}
Do not rewrite text that has no fault, and change nothing outside the listed results, except a fault you prove against the Lean (record it).
OUTPUT FILES: (i) ${TEX}/sections/${r.key}.tex, edited in place (keep its line ends as they are); (ii) append to ${TEX}/sections/${r.key}.evidence.md a section "REFEREE 4${sfx ? ' (run ' + idx + ')' : ''}" (per finding: the Lean declarations read, each PROOF-READ or STATEMENT-READ; what you changed); (iii) the report ${TEX}/reviews/closure/${r.key}.${rep}${sfx}.md with the headings "## STATEMENT AUDIT" (table: id | first Lean root | verdict before repair | what differed | fix applied), "## PROOF REVIEW" (table: id | verdict: SOUND, REPAIRED or OPEN | severity | the issue with the Lean evidence | the fix), "## LEDGER REMARKS" (what remains and why; what you restored; inherited items resolved), "## CHANGED BY THE REFEREE" (the labels of results whose printed statement you changed or which you added, one per line), "## REQUESTS TO OTHER FILES". If a write under reviews/ is refused, write the report under the same file name in your scratch directory and say so in notes.
BUILD after editing, until 0 undefined control sequences and 0 multiply defined labels:  python "${TEX}/build_section.py" "${TEX}/sections/${r.key}.tex" --name ${r.key}_ref4   (undefined references to results of OTHER files are expected when a file is compiled alone; a \\cref to a label that is in neither this file nor the label index is an error: fix it).
EDIT ONLY those three files and a scratch directory ${TEX}/build/scratch_${rep}${sfx}_${r.key}/. Never edit the blueprint, macros.tex, preamble.tex, label_index.tsv or another section file.
In the structured answer: results_audited, exact, deviations, wrong, not_checked count the statement audit BEFORE your repair; proofs_reviewed, proofs_sound, blockers, majors, minors, outlines_found describe the proofs BEFORE your repair; proofs_repaired what you repaired; ledger_restored the Ledger remarks you put (back); ledger_remarks_after is the number of remarks titled "Ledger" in the file when you finish, still_open their labels, each with a phrase; changed_by_referee the labels of results whose statement you changed or which you added.`
}

const REF_SCHEMA = { type: 'object', properties: {
  compiled: { type: 'boolean' },
  results_audited: { type: 'number' }, exact: { type: 'number' }, deviations: { type: 'number' }, wrong: { type: 'number' }, not_checked: { type: 'number' },
  statements_corrected: { type: 'number' },
  proofs_reviewed: { type: 'number' }, proofs_sound: { type: 'number' },
  blockers: { type: 'number' }, majors: { type: 'number' }, minors: { type: 'number' }, outlines_found: { type: 'number' },
  proofs_repaired: { type: 'number' }, ledger_restored: { type: 'number' }, inherited_resolved: { type: 'number' },
  needs_proof_repair: { type: 'array', items: { type: 'object', properties: { file_key: { type: 'string' }, unit: { type: 'string' }, issue: { type: 'string' } }, required: ['file_key', 'unit', 'issue'] } },
  ledger_remarks_after: { type: 'number' },
  still_open: { type: 'array', items: { type: 'string' } },
  changed_by_referee: { type: 'array', items: { type: 'string' } },
  notes: { type: 'string', description: 'at most 60 words: what the chief editor must know' },
}, required: ['compiled', 'results_audited', 'exact', 'deviations', 'wrong', 'not_checked', 'proofs_reviewed', 'proofs_sound', 'blockers', 'majors', 'outlines_found', 'proofs_repaired', 'needs_proof_repair', 'ledger_remarks_after', 'still_open'] }


// ---------------------------------------------------------------------------------------------------------------
// STAGE 2 of the Claude pass of 9 Dec 2026: per file, follow-up closing runs (a loop that stops when the file is
// closed, when a run writes nothing, or at the cap set for the file), then, after ALL closing loops have ended, the
// independent referee of everything that has not been refereed today.
// ---------------------------------------------------------------------------------------------------------------
const FILES = [{"key": "P10_S5_a", "part": 10, "model": "opus", "startRun": 1, "maxRuns": 2, "restored": false, "refereed1": true, "snapshot": "before_stageB", "note": "This file had no Ledger remark until today. Its one remark, rem:P10.S5.R05.L8.ledger, was placed TODAY by an independent proof auditor (report E:/Riemann Hypothesis/paper/tex/reviews/audit_N4Q_e.md, or audit_N4Q_f.md / audit_N4Q_g.md: Grep P10.S5.R05.L8): in the proof of res:P10.S5.R05.L8, Step 1 (the congruence, Lean zAct_of via PTheta and PCmp) and Step 2 (the comparisons of the local classes c_loc: yBig_of, yCmpT_of, yCmpG_of, K3) are only outlined; the Koszul-Cech bicomplexes, the signs and the gluing and descent principles they use are not written. Write those two steps out from the Lean proof bodies, as lemmas before res:P10.S5.R05.L8 or inside its proof, then remove the remark. It is the ONLY open item of Part X: closing it brings the whole Part to zero, so finish it. Change nothing else in the file.", "added": [], "stmt": [], "proof": [], "p4": [], "ledger": 1, "labels": ["rem:P10.S5.R05.L8.ledger"]}]
const CHUNK = 24
const isLedgerLabel = (l) => /ledger|led$/i.test(String(l).split(':').pop())

phase('Close')
log(`Stage 2: ${FILES.length} files; follow-up closing runs allowed: ${FILES.reduce((a, f) => a + f.maxRuns, 0)} at most, on ${FILES.filter(f => f.maxRuns > 0).length} files`)

const closeLoop = async (f) => {
  const p4 = [...(f.p4 || [])]
  let run = f.startRun, n = 0, last = null
  while (n < f.maxRuns) {
    const model = (n === 0 && f.model === 'fable') ? 'fable' : 'opus'
    const j = { key: f.key, part: f.part, model, ledger: last ? last.ledger_remarks_after : f.ledger, labels: last ? [] : (f.labels || []), note: f.note || '' }
    const opts = model === 'fable' ? { effort: 'xhigh' } : { model: 'opus', effort: 'xhigh' }
    const r = await agent(prompt(j, run, f.restored), { ...opts, label: `close4:${f.key}:run${run}`, phase: 'Close', schema: SCHEMA })
    n++; run++
    if (!r) break
    last = r
    for (const l of (r.changed_or_added || [])) if (!p4.includes(l)) p4.push(l)
    const own = (r.ledger_remarks_after || 0) - (r.inherited || []).length
    log(`${f.key} run ${run - 1}: Ledger ${r.ledger_remarks_before} -> ${r.ledger_remarks_after} (${(r.inherited || []).length} inherited); entry points ${r.entry_points_written} written, ${r.entry_points_open} open; ${r.compiled ? 'compiled' : 'NOT COMPILED'}`)
    if ((r.entry_points_open || 0) === 0 || own <= 0) break
    if ((r.entry_points_written || 0) === 0) break
  }
  return { key: f.key, p4, runs: n, after: last ? last.ledger_remarks_after : f.ledger, open: last ? last.entry_points_open : null, written: last ? last.entry_points_written : 0, compiled: last ? last.compiled : true }
}
const closed = await parallel(FILES.map(f => () => f.maxRuns > 0 ? closeLoop(f) : Promise.resolve({ key: f.key, p4: f.p4 || [], runs: 0, after: f.ledger, open: null, written: 0, compiled: true })))

phase('Referee')
const refFile = async (f, c) => {
  const p4 = ((c && c.p4) || f.p4 || []).filter(l => !isLedgerLabel(l))
  const s4 = new Set(p4)
  const items = [
    ...(f.added || []).filter(l => !s4.has(l) && !isLedgerLabel(l)).map(l => ['added', l]),
    ...(f.stmt || []).filter(l => !s4.has(l) && !isLedgerLabel(l)).map(l => ['stmt', l]),
    ...(f.proof || []).filter(l => !s4.has(l) && !isLedgerLabel(l)).map(l => ['proof', l]),
    ...p4.map(l => ['p4', l]),
  ]
  if (!items.length && !f.sweep) return []
  const m = Math.max(1, Math.ceil(items.length / CHUNK))
  const size = Math.max(1, Math.ceil(items.length / m))
  const out = []
  for (let i = 0; i < m; i++) {
    const part = items.slice(i * size, (i + 1) * size)
    const pick = (k) => part.filter(x => x[0] === k).map(x => x[1])
    const rep = f.refereed1 ? 'referee4c' : 'referee4'
    const r = { key: f.key, part: f.part, snapshot: f.snapshot, pass4: true, refereed1: !!f.refereed1, rep, idx: i + 1, of: m, wave: 2, added: pick('added'), stmt: pick('stmt'), proof: pick('proof'), p4: pick('p4'), n: part.length }
    const lab = `${rep}:${f.key}${m > 1 ? ':' + (i + 1) + '/' + m : ''}`
    const x = await agent(refPrompt(r), { model: 'opus', effort: 'xhigh', label: lab, phase: 'Referee', schema: REF_SCHEMA })
    if (x) {
      log(`${lab}: ${x.results_audited} audited: ${x.exact} exact, ${x.deviations} dev, ${x.wrong} wrong, ${x.not_checked} n/c; proofs ${x.proofs_reviewed}: ${x.proofs_sound} sound, ${x.blockers} blockers, ${x.majors} majors, ${x.outlines_found} outlines, ${x.proofs_repaired} repaired; Ledger now ${x.ledger_remarks_after}; ${x.compiled ? 'compiled' : 'NOT COMPILED'}`)
      out.push({ key: f.key, idx: i + 1, of: m, ...x })
    } else out.push(null)
  }
  return out
}
const refRes = await parallel(FILES.map((f, i) => () => refFile(f, closed[i])))
const okC = closed.filter(Boolean)
const okR = (refRes || []).filter(Boolean).flat().filter(Boolean)
const sum = (xs, f) => xs.reduce((a, r) => a + (r[f] || 0), 0)
const lastOf = {}
for (const r of okR) lastOf[r.key] = r
return {
  files: FILES.length,
  closing_runs: sum(okC, 'runs'),
  close_rows: okC.filter(c => c.runs > 0).map(c => `${c.key} runs${c.runs} ledger${c.after} open${c.open}`),
  referee_runs: okR.length, referee_failed: (refRes || []).flat().filter(x => x === null).length,
  audited: sum(okR, 'results_audited'), exact: sum(okR, 'exact'), deviations: sum(okR, 'deviations'), wrong: sum(okR, 'wrong'), not_checked: sum(okR, 'not_checked'),
  proofs_reviewed: sum(okR, 'proofs_reviewed'), proofs_sound: sum(okR, 'proofs_sound'), blockers: sum(okR, 'blockers'), majors: sum(okR, 'majors'), outlines: sum(okR, 'outlines_found'), proofs_repaired: sum(okR, 'proofs_repaired'), ledger_restored: sum(okR, 'ledger_restored'), inherited_resolved: sum(okR, 'inherited_resolved'),
  ledger_after: Object.values(lastOf).reduce((a, r) => a + (r.ledger_remarks_after || 0), 0),
  needs_proof_repair: okR.reduce((a, r) => a + (r.needs_proof_repair || []).length, 0),
  not_compiled: okR.filter(r => !r.compiled).map(r => r.key + ':' + r.idx),
}
