export const meta = {
  name: 'rh-paper-proof-repair',
  description: 'Opus completes proofs whose statements a Fable auditor corrected (ledger notes left after each proof)',
  phases: [{ title: 'Repair', detail: 'one Opus agent per affected section file' }],
}
const ROOT = 'E:/Riemann Hypothesis'
const BP = ROOT + '/paper/blueprint'
const TEX = ROOT + '/paper/tex'
const ITEMS = Array.isArray(args) ? args : []
const prompt = (it) => `
PROJECT CONTEXT
We are writing ONE formal mathematics paper that presents, in ordinary mathematics, the Lean 4 proof of the Riemann Hypothesis and of GRH for Dirichlet L-functions formalized by L. Alpöge (READ-ONLY Lean source at ${ROOT}/lean-archive/lean/src; it is the only source of truth). Design: ${BP}/blueprint.md (360 KB; never read it whole: Grep a heading, then Read with offset/limit; "## STYLE RULES FOR WRITERS" rules W1 to W12 are BINDING, "## CONVENTIONS" fixes notation) and ${BP}/results_part${it.part}.jsonl (one JSON line per numbered result). Notation macros: ${TEX}/macros.tex. Meaning of the proof's objects: ${BP}/trace2/*.md.
LOOKUP TOOLS (exact absolute paths):   python "${ROOT}/analysis/rhq.py" sig NAME | src NAME [--max N] | file PATH [--from L] [--to L] | sql "SELECT ..."     and     python -X utf8 "${ROOT}/analysis/rhx.py" show NAME | find SUBSTR | users NAME
"sig" prints a statement, "src" a declaration with its proof.

YOUR ASSIGNMENT: complete proofs in ${TEX}/sections/${it.key}.tex. An auditor compared the printed statements with the Lean and corrected ${it.units.length === 1 ? 'the statement of the result' : 'the statements of the results'} ${it.units.join(' and ')}; ${it.units.length === 1 ? 'its' : 'each'} printed proof no longer covers the whole statement, and a remark titled "Ledger" directly after the proof says what is missing. The auditor's report with the Lean evidence is ${TEX}/reviews/audit_${it.audit}.md (Grep for the unit id).
What is missing: ${it.issue}
For each of these results: read the Lean statement and the Lean proof body of its roots (the \\Lean line) and of the lemmas they call; then complete or restructure the printed proof so that it proves the whole corrected statement, each step justified by an earlier numbered result (\\cref{res:<id>}), an Appendix A entry or a computation shown; if a needed earlier result lives in another file, cite it by \\cref and do not edit that file. When the proof is complete, delete the Ledger remark; if something still cannot be established, keep a Ledger remark that says exactly what, with the Lean entry point. Do not change the corrected statement unless the Lean shows the auditor was mistaken (then say so in the evidence file). Change nothing else in the file.
Append to ${TEX}/sections/${it.key}.evidence.md a section "AUDIT REPAIR" (per result: Lean declarations read, what was added, what remains). Recompile until it builds with 0 undefined control sequences:  python "${TEX}/build_section.py" "${TEX}/sections/${it.key}.tex" --name ${it.key}
RULES: edit only those two files and a scratch directory ${TEX}/build/scratch_${it.key}_auditrepair/. Never delete, move or rename anything; no git, no installs, no network; never touch a .claude folder; absolute paths; do not cd; never print a whole large file. Never paper over a step. Return only the structured fields.`
const SCHEMA = { type: 'object', properties: { compiled: { type: 'boolean' }, repaired: { type: 'array', items: { type: 'string' } }, ledger_kept: { type: 'array', items: { type: 'string' } }, notes: { type: 'string' } }, required: ['compiled', 'repaired', 'ledger_kept'] }
const res = await parallel(ITEMS.map(it => () => agent(prompt(it), { label: `repair:${it.key}`, phase: 'Repair', model: 'opus', effort: 'xhigh', schema: SCHEMA }).then(r => r ? { key: it.key, ...r } : null)))
const ok = res.filter(Boolean)
return { items: ITEMS.length, done: ok.length, repaired: ok.flatMap(r => r.repaired), ledger_kept: ok.flatMap(r => r.ledger_kept.map(x => r.key + ': ' + x)), results: ok }
