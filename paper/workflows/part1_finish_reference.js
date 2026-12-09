export const meta = {
  name: 'rh-paper-part1-finish',
  description: 'Finish Part I: Fable referees sections 3 and 5 blind (two drafts each), Opus produces the final text of sections 2, 3 and 5',
  phases: [
    { title: 'Referee', detail: 'Fable compares the two drafts of sections 3 and 5 against the Lean' },
    { title: 'Finalize', detail: 'Opus applies every finding to the better draft and grafts from the other' },
  ],
}
const ROOT = 'E:/Riemann Hypothesis'
const BP = ROOT + '/paper/blueprint'
const TEX = ROOT + '/paper/tex'
const HARNESS = `python "${TEX}/build_section.py"`
const COMMON = `
PROJECT CONTEXT
We are writing ONE formal mathematics paper that presents, in ordinary mathematics, completely and with no gaps, the Lean 4 proof of the Riemann Hypothesis and of GRH for Dirichlet L-functions formalized by L. Alpöge (175,187 Lean files, no comments; READ-ONLY at ${ROOT}/lean-archive/lean/src). The Lean source is the only source of truth.
The BLUEPRINT: ${BP}/blueprint.md (360 KB: never read it whole; Grep for a heading, then Read with offset/limit; sections "## STRATEGY", "## CONVENTIONS", "## STYLE RULES FOR WRITERS" (rules W1 to W12, BINDING)); ${BP}/results_part1.jsonl (one JSON line per numbered result, "unit": id, section, kind, title, status, statement_sketch, deps, lean_roots, census, est_pages, note); ${TEX}/macros.tex (global notation macros) and ${TEX}/preamble.tex (theorem environments).
LOOKUP TOOLS over the declaration index (exact absolute paths):
    python "${ROOT}/analysis/rhq.py" <cmd> ...            cmds: src NAME [--max N] | sig NAME | path A B | file PATH [--from L] [--to L] | sql "SELECT ..."
    python -X utf8 "${ROOT}/analysis/rhx.py" <cmd> ...   cmds: show NAME | deps NAME | users NAME | find SUBSTR
"sig" prints a statement, "src" the declaration with its proof. Directory and file names in the archive mean nothing; only statements and proof bodies count.
RULES: READ-ONLY everywhere except the output files named in your assignment and a private scratch directory ${TEX}/build/scratch_<section>_<role>/. Never edit the blueprint, macros.tex, preamble.tex or the drafts. Never delete, move or rename anything. No git, no installs, no network; never touch a .claude folder; absolute paths; do not cd. Never print a whole large file. Mark evidence as PROOF-READ / STATEMENT-READ / INFERRED and never paper over a step. Your final answer is consumed by a program: return only the structured fields requested.
`
const SECS = [
  { k: 2, title: 'Ramp sums, the detector, and its pole data', referee: false },
  { k: 3, title: 'The windowed one-sided Landau criterion', referee: true },
  { k: 5, title: 'From the gap bound to the detector bound', referee: true },
]
const TALLY = { type: 'object', properties: { blockers: { type: 'number' }, majors: { type: 'number' }, minors: { type: 'number' }, wrong_statements: { type: 'number' }, units_fully_correct: { type: 'number' } }, required: ['blockers', 'majors', 'minors'] }
const REF = { type: 'object', properties: { winner: { type: 'string', enum: ['X', 'Y'] }, X: TALLY, Y: TALLY, units_total: { type: 'number' }, summary: { type: 'string', description: 'at most 120 words: the mathematical quality of each draft and the characteristic errors of each' } }, required: ['winner', 'X', 'Y', 'summary'] }
const FIN = { type: 'object', properties: { compiled: { type: 'boolean' }, pages: { type: 'number' }, base_draft: { type: 'string' }, findings_fixed: { type: 'number' }, unresolved: { type: 'array', items: { type: 'string' } } }, required: ['compiled'] }

const refereePrompt = (s) => `${COMMON}
YOUR ASSIGNMENT: you are the referee of Section ${s.k} of Part I, "${s.title}" (the units of results_part1.jsonl with "section" ${s.k}). Two independent drafts of the same section exist; you do not know who wrote which and it must not matter:
  draft X: ${TEX}/drafts/P1_S${s.k}.X.tex      draft Y: ${TEX}/drafts/P1_S${s.k}.Y.tex      (evidence files, where present: same names with .evidence.md)
Output file: ${TEX}/reviews/P1_S${s.k}.review.md.
Assume every statement and proof is wrong until checked against the Lean. Read STYLE RULES FOR WRITERS and CONVENTIONS first. Then, unit by unit, for each draft: (1) STATEMENT: read the Lean statement of the unit's first root and the definitions it uses; does the draft state exactly that in ordinary mathematics (every hypothesis, quantifier order, every constant, edge cases, Lean totality conventions made explicit, not silently dropped or assumed)? (2) PROOF: read the Lean proof body; is every step correct and justified by an earlier numbered result, an Appendix A entry or a shown computation; anything asserted without proof; anything used that is unavailable at that point; does it prove the stated statement? Redo the key computations. (3) rules W1 to W12. (4) BUILD each draft: ${HARNESS} <draft> --name P1_S${s.k}_ref_<X or Y> (a draft may be unfinished: report it).
Severity: blocker = wrong statement, or invalid or missing essential proof step; major = real gap, missing hypothesis, wrong constant, unjustified interchange; minor = style, notation, exposition.
Review file: per draft and per unit: verdict, evidence (Lean name and what it says), exact fix; then the comparison: which draft is mathematically more reliable, unit by unit which has the better statement and the better proof (so an editor can graft), the characteristic kinds of error of each, and the winner.`
const finalizePrompt = (s) => `${COMMON}
YOUR ASSIGNMENT: produce the FINAL text of Section ${s.k} of Part I, "${s.title}" (the units of results_part1.jsonl with "section" ${s.k}, in file order).
A referee compared two drafts, ${TEX}/drafts/P1_S${s.k}.X.tex and ${TEX}/drafts/P1_S${s.k}.Y.tex, in ${TEX}/reviews/P1_S${s.k}.review.md. Start from the draft the review names as winner; fix EVERY finding that concerns the text you keep (re-read the Lean yourself for each blocker and major; if a finding is mistaken, say why in the evidence file); graft from the other draft wherever the review says its statement or proof is better; make the notation agree with the already final sections ${TEX}/sections/P1_S1.tex and P1_S4.tex and with macros.tex; make sure every unit is present with \\label{res:<id>}, origin mark and \\Lean line, and that cross-references use \\cref{res:<id>}.
Output files: ${TEX}/sections/P1_S${s.k}.tex (BODY ONLY) and ${TEX}/sections/P1_S${s.k}.evidence.md (per unit: Lean declarations read with evidence level; per review finding: fixed how or rejected why; anything still open as ledger entries).
Compile until it builds with 0 undefined control sequences: ${HARNESS} "${TEX}/sections/P1_S${s.k}.tex" --name P1_S${s.k}_final`
const out = await pipeline(SECS,
  async (s) => s.referee ? await agent(refereePrompt(s), { label: `referee:P1.S${s.k}`, phase: 'Referee', effort: 'xhigh', schema: REF }) : { skipped: true },
  async (rev, s) => {
    const fin = await agent(finalizePrompt(s), { label: `finalize:P1.S${s.k}`, phase: 'Finalize', model: 'opus', effort: 'xhigh', schema: FIN })
    log(`P1.S${s.k}: ${rev && rev.winner ? 'winner draft ' + rev.winner : 'review on file'}; final ${fin ? (fin.pages || '?') + ' pp' : 'FAILED'}`)
    return { section: `P1.S${s.k}`, review: rev, final: fin }
  })
return { note: 'Draft mapping: S2 X=Opus Y=Fable; S3 X=Fable Y=Opus; S5 X=Fable Y=Opus', sections: out }
