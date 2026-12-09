export const meta = {
  name: 'rh-paper-referee-dec9',
  description: 'Independent referees (statement audit, proof review against the Lean, repair in place) of the section files edited since the edition of 2 Dec, and statement audits of the scattered changes',
  phases: [
    { title: 'Referee', detail: 'one Opus xhigh referee per file (two in turn on the largest files)' },
    { title: 'Audit', detail: 'one Opus xhigh auditor per batch of statements changed elsewhere' },
  ],
}

const ROOT = 'E:/Riemann Hypothesis'
const BP = ROOT + '/paper/blueprint'
const TEX = ROOT + '/paper/tex'
const REFS = __REFS__
const BATCHES = __BATCHES__
const WAVE0 = __WAVE__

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

const auditPrompt = (b) => `${CONTEXT(b.part)}

YOUR ASSIGNMENT (statement audit, batch ${b.tag}). The results in scope were changed or added between 5 and 7 Dec 2026 by an editor of ANOTHER system and checked only by a referee of that same system; in a random sample of that work, 16% of the statements needed a correction. The usual faults: (a) a Lean totality convention (x/0 = 0, log 0 = 0, junk values, truncated subtraction on naturals) carried silently into a statement, or the case it covers silently dropped; (b) a hypothesis or a clause of the first Lean root left out; (c) a neighbouring statement printed instead of the first Lean root, or a special case where the Lean is general; (d) one letter with two meanings; (e) an object used that is not defined at that point of the paper.
Files: ${b.keys.map(k => `${TEX}/sections/${k}.tex`).join(' ; ')}
The files as they stood on 2 Dec (read-only; diff a result against them to see what changed): ${b.snaps}
SCOPE: audit ONLY the following results, as they now stand in the files: ${b.only}
For each: work BLIND: read the Lean statement of the first root named in its \\Lean line (sig), and the definitions and structures it uses (src), as deep as needed to know exactly what the Lean statement says, and note it in your scratch directory BEFORE you read the printed statement closely; then decide: EXACT (the printed statement says the same, or is a correctly proved stronger form: say which), DEVIATION (differs in a way that leaves it true: say how), WRONG (false, ill-defined at some point of its range, or not what the Lean proves), NOT CHECKED (what you did not unfold; never guess). Check every hypothesis, the order of quantifiers, every constant and range, edge cases, and that each object in the statement is defined at that point of the paper.${b.appendix ? ' APPENDIX A ENTRIES state classical theorems IN THE FORM THE LEAN USES; the first name on the \\Lean line is the declaration that states (and proves) that form. Audit the printed entry against it exactly as above. The bibliographic citation is not your subject; but if the printed statement is not what the cited theorem says in the literature as you know it, note it in the report under "CITATION DOUBTS".' : ''}
Then CORRECT: for each DEVIATION or WRONG result, edit the statement in the .tex file so that it agrees with the Lean (minimal change; keep labels, origin marks, \\Lean lines; no Lean identifier in a printed statement). If the correction makes the printed proof incomplete or invalid, do not rewrite the proof: put directly after the proof a remark titled "Ledger" saying what the proof still has to cover, and report the result under needs_proof_repair.${b.proofs ? '\nPROOF-LEVEL CHECK (in addition; where it conflicts with the instruction above not to rewrite proofs, THIS PARAGRAPH WINS): ' + b.proofs : ''}
Recompile each file you changed: python "${TEX}/build_section.py" "<file>" --name <key>_audit4  (0 undefined control sequences and 0 multiply defined labels required; undefined references to other files are expected).
Write the audit report ${TEX}/reviews/audit_${b.tag}.md: a table with one row per result (id, first Lean root, verdict, what differed, what you changed), then details with the pasted Lean for every DEVIATION and WRONG. If a write under reviews/ is refused, write it under the same file name in your scratch directory and say so in the summary.
EDIT ONLY the listed section files, the report and a scratch directory ${TEX}/build/scratch_audit_${b.tag}/. Never edit the blueprint, macros.tex, preamble.tex, label_index.tsv. Never an existing entry res:A.1.1 to res:A.1.7.`

const AUD_SCHEMA = { type: 'object', properties: { results_audited: { type: 'number' }, exact: { type: 'number' }, deviations: { type: 'number' }, wrong: { type: 'number' }, not_checked: { type: 'number' }, statements_corrected: { type: 'number' }, proofs_checked: { type: 'number' }, proofs_repaired: { type: 'number' }, needs_proof_repair: { type: 'array', items: { type: 'object', properties: { file_key: { type: 'string' }, unit: { type: 'string' }, issue: { type: 'string' } }, required: ['file_key', 'unit', 'issue'] } }, summary: { type: 'string', description: 'at most 80 words: the kinds of fault found' } }, required: ['results_audited', 'exact', 'deviations', 'wrong', 'not_checked', 'needs_proof_repair', 'summary'] }

// group the referee jobs by file: the halves of one file run one after the other
const groups = {}
for (const r of REFS) (groups[r.key] = groups[r.key] || []).push(r)
const keys = Object.keys(groups)
log(`Referee wave ${WAVE0}: ${REFS.length} referee runs on ${keys.length} files (${REFS.reduce((a, r) => a + r.n, 0)} results); ${BATCHES.length} audit batches (${BATCHES.reduce((a, b) => a + b.n, 0)} statements)`)

const runGroup = async (key) => {
  const out = []
  for (const r of groups[key].sort((a, b) => String(a.half || '').localeCompare(String(b.half || '')))) {
    const lab = `referee4:${r.key}${r.half ? ':' + r.half : ''}`
    const x = await agent(refPrompt(r), { model: 'opus', effort: 'xhigh', label: lab, phase: 'Referee', schema: REF_SCHEMA })
    if (x) {
      log(`${lab}: ${x.results_audited} audited: ${x.exact} exact, ${x.deviations} dev, ${x.wrong} wrong, ${x.not_checked} n/c; proofs ${x.proofs_reviewed}: ${x.proofs_sound} sound, ${x.blockers} blockers, ${x.majors} majors, ${x.outlines_found} outlines, ${x.proofs_repaired} repaired; Ledger now ${x.ledger_remarks_after}; ${x.compiled ? 'compiled' : 'NOT COMPILED'}`)
      out.push({ key: r.key, half: r.half || '', ...x })
    } else out.push(null)
  }
  return out
}

const [refRes, audRes] = await Promise.all([
  parallel(keys.map(k => () => runGroup(k))),
  parallel(BATCHES.map(b => () => agent(auditPrompt(b), { model: 'opus', effort: 'xhigh', label: `audit:${b.tag}`, phase: 'Audit', schema: AUD_SCHEMA }).then(x => {
    if (x) log(`${b.tag}: ${x.results_audited} audited, ${x.exact} exact, ${x.deviations} deviations, ${x.wrong} wrong, ${x.not_checked} n/c, ${x.needs_proof_repair.length} need proof repair`)
    return x ? { tag: b.tag, ...x } : null
  }))),
])
const flat = (refRes || []).filter(Boolean).flat()
const okR = flat.filter(Boolean), okA = (audRes || []).filter(Boolean)
const sum = (xs, f) => xs.reduce((a, r) => a + (r[f] || 0), 0)
return {
  referee_runs: REFS.length, referee_done: okR.length,
  referee_failed: REFS.length - okR.length,
  audited: sum(okR, 'results_audited'), exact: sum(okR, 'exact'), deviations: sum(okR, 'deviations'), wrong: sum(okR, 'wrong'), not_checked: sum(okR, 'not_checked'),
  proofs_reviewed: sum(okR, 'proofs_reviewed'), proofs_sound: sum(okR, 'proofs_sound'), blockers: sum(okR, 'blockers'), majors: sum(okR, 'majors'), outlines: sum(okR, 'outlines_found'), proofs_repaired: sum(okR, 'proofs_repaired'), ledger_restored: sum(okR, 'ledger_restored'),
  ledger_after: okR.filter(r => r.half !== 'a').reduce((a, r) => a + (r.ledger_remarks_after || 0), 0),
  needs_proof_repair: okR.reduce((a, r) => a + (r.needs_proof_repair || []).length, 0),
  not_compiled: okR.filter(r => !r.compiled).map(r => r.key + r.half),
  audit_batches: BATCHES.length, audit_done: okA.length,
  a_audited: sum(okA, 'results_audited'), a_exact: sum(okA, 'exact'), a_deviations: sum(okA, 'deviations'), a_wrong: sum(okA, 'wrong'), a_not_checked: sum(okA, 'not_checked'),
  a_needs_proof_repair: okA.reduce((a, r) => a + (r.needs_proof_repair || []).length, 0),
}
