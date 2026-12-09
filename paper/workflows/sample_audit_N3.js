export const meta = {
  name: 'rh-paper-sample-audit-N3-readonly',
  description: 'Read-only sample audit (Opus xhigh) of 45 statements changed or added by Gemini pass 3 waves 1 and 2; nothing in the paper is edited',
  phases: [{ title: 'Audit', detail: 'four Opus auditors, 6 to 14 results each, report only', model: 'opus' }],
}
const ROOT = 'E:/Riemann Hypothesis'
const BP = ROOT + '/paper/blueprint'
const TEX = ROOT + '/paper/tex'
const BATCHES = [
  { tag: 'N3_a', part: 9, keys: ['P15_S12', 'P4_S3_b', 'P9_S8_d', 'P9_S6_c'],
    only: 'P15_S12: res:A.12.6; P4_S3_b: res:P4.S3.R14.L8, res:P4.S3.R14.L11, res:P4.S3.R14.L14, res:P4.S3.R14.L16; P9_S8_d: res:P9.S8.R06c.L19, res:P9.S8.R06c.L21, res:P9.S8.R06c.L13, res:P9.S8.R06c.L22, res:P9.S8.R06c.L16; P9_S6_c: res:P9.S6.R11.L14, res:P9.S6.R11.L17, res:P9.S6.R11.L12, res:P9.S6.R11.L5b',
    proof: 'res:P9.S8.R06c.L22 in P9_S8_d' },
  { tag: 'N3_b', part: 11, keys: ['P11_S4_a', 'P11_S5_c'],
    only: 'P11_S4_a: res:P11.S4.R10.L18, res:P11.S4.R10.L19, res:P11.S4.R10.L20; P11_S5_c: res:P11.S5.R07b.L5, res:P11.S5.R07b.L6, res:P11.S5.R07b.L7',
    proof: 'res:P11.S4.R10.L18 in P11_S4_a' },
  { tag: 'N3_c', part: 7, keys: ['P7_S5_e', 'P7_S6_c', 'P7_S7_g'],
    only: 'P7_S5_e: res:P7.S5.R19.L25, res:P7.S5.R19.L18, res:P7.S5.R19.L22, res:P7.S5.R19.L11; P7_S6_c: res:P7.S6.R15.L13, res:P7.S6.R15.L16, res:P7.S6.R15.L17, res:P7.S6.R15; P7_S7_g: res:P7.S7.R13.L32, res:P7.S7.R13.L33, res:P7.S7.R13.L34, res:P7.S7.R13.L37',
    proof: 'res:P7.S5.R19.L22 in P7_S5_e' },
  { tag: 'N3_d', part: 8, keys: ['P8_S4_f', 'P8_S6_a', 'P8_S4_g'],
    only: 'P8_S4_f: res:P8.S4.R07, res:P8.S4.R07.L20, res:P8.S4.R07.L22, res:P8.S4.R07.L23, res:P8.S4.R07.L8; P8_S6_a: res:P8.S6.R05.L18, res:P8.S6.R05.L20, res:P8.S6.R05.L23, res:P8.S6.R05.L24, res:P8.S6.R05.L25; P8_S4_g: res:P8.S4.R31.L2, res:P8.S4.R31.L7, res:P8.S4.R31.L10',
    proof: 'res:P8.S4.R31.L2 in P8_S4_g' },
]
const prompt = (b) => `
PROJECT CONTEXT
We are writing ONE formal mathematics paper that presents, in ordinary mathematics, the Lean 4 proof of the Riemann Hypothesis and of GRH for Dirichlet L-functions formalized by L. Alpöge (READ-ONLY Lean source at ${ROOT}/lean-archive/lean/src; it is the only source of truth). The paper's design: ${BP}/blueprint.md (360 KB; never read it whole: Grep a heading, then Read with offset/limit; the section "## CONVENTIONS" matters here) and ${BP}/results_part${b.part}.jsonl (one JSON line per numbered result). Notation: ${TEX}/macros.tex. Meaning of the proof's objects and parameters: ${BP}/trace2/*.md, in particular ${BP}/trace2/parameters.md.
LOOKUP TOOLS (exact absolute paths; they only read):   python "${ROOT}/analysis/rhq.py" sig NAME | src NAME [--max N] | file PATH [--from L] [--to L] | sql "SELECT ..."     and     python -X utf8 "${ROOT}/analysis/rhx.py" show NAME | find SUBSTR | users NAME
"sig" prints a statement, "src" the whole declaration. Much content hides in structures: unfold them. Directory and file names in the archive mean nothing.

YOUR ASSIGNMENT: a READ-ONLY SAMPLE AUDIT of statements, batch ${b.tag}. You change nothing in the paper. You report.
On 5 Dec 2026 a closing editor (one AI model) changed or added numbered results in the section files below, and a second run of the SAME model then refereed them against the Lean and repaired statements and proofs in place. The results listed under SCOPE were drawn at random from what that pass changed or added. We want to know how often a statement AS IT NOW STANDS in the file differs from the Lean, so that we know how far that referee can be trusted. Judge each result strictly and on your own evidence only.
Faults that earlier audits of this paper found most often: a hypothesis or a clause of the first Lean root left out; a neighbouring statement printed instead of the first root, or a special case where the Lean is general; a Lean totality convention (x/0 = 0, log 0 = 0, truncated subtraction on naturals, junk values, limUnder) carried silently into a statement or silently dropped; quantifier order lost (a constant chosen before the data it depends on); one letter with two meanings inside one statement; an object used that is not defined at that point of the paper.
Files: ${b.keys.map(k => `${TEX}/sections/${k}.tex`).join(' ; ')}   (each is 230 to 350 KB: never read one whole; Grep for \\label{<label>} and Read with offset/limit).
SCOPE (audit ONLY these results, as they now stand): ${b.only}

METHOD, IN THIS ORDER, FOR EACH RESULT (the order matters: it keeps your reading of the Lean independent of the printed text):
1. Locate the result. Directly after its environment there is a \\Lean{...} line. Take the FIRST name on it.
2. Run sig on that name. Run src on every structure, predicate and definition its statement uses, as deep as needed to know exactly what the Lean statement says (a structure is read field by field). Write in your scratch notes, in ordinary mathematics, what the Lean statement says: every hypothesis, the order of the quantifiers, every constant and range, the conclusion.
3. Only now read the printed statement closely and compare it clause by clause with your notes. Also check that each object and letter in the printed statement is defined at that point of the paper (in the statement, earlier in the file, or by a reference it gives), and that no letter has two meanings.
4. Verdict: EXACT (the printed statement says the same, or is a correctly proved stronger form: say which) | DEVIATION (it differs from the Lean statement in a way that leaves it true: say how) | WRONG (false, ill-defined at some point of its range, or not what the Lean proves) | NOT CHECKED (you did not unfold enough to decide: never guess, and never call EXACT what you did not unfold).
You are auditing STATEMENTS; read a printed proof only where you need it to decide what a statement means, except for the one PROOF LOOK below.
Do NOT read, at any time, the reports of the editor and the referee you are checking: nothing under ${TEX}/reviews/closure/, ${TEX}/reviews/closure_pass2/, ${TEX}/reviews/closure_pass1/, no *.evidence.md file, no folder ${TEX}/build/scratch_ref3_* or ${TEX}/build/scratch_cl*: your verdicts must not lean on theirs.

PROOF LOOK (one result only: ${b.proof}). After its statement verdict, read its printed proof once, completely. Do not read the Lean proof body in full; you may open at most five of the declarations the proof points to with \\LeanRef, chosen where the argument leans hardest. Verdict: SOUND AS WRITTEN (every step that carries the argument is argued on the page, cited to an Appendix A entry, or delegated by a pointer; the pointers you opened state what they are used for; the argument proves the statement as printed) | OUTLINE (steps that carry the argument are asserted without argument, citation or pointer, yet the proof is presented as complete) | GAP (a specific step is false or circular, or a pointer you opened does not state what it is used for) | NOT READ. Name the step.

READ-ONLY RULES (hard). You may create and write files ONLY inside your own scratch folder ${TEX}/build/scratch_audit_${b.tag}/ . Nowhere else: never edit, create, move, rename or delete a section file, an evidence file, anything under ${TEX}/reviews/, ${ROOT}/paper/HANDOFF.md, label_index.tsv, the blueprint, macros.tex, preamble.tex. Do NOT run build_section.py, collect_ledger.py, label_index.py or any other project script: they write files. Run only rhq.py and rhx.py, plus plain read commands. Another AI system is editing OTHER section files of this folder right now (files of Parts XIV, VI, XIII): leave them alone. Note the byte size of each of your assigned files when you start and when you finish; if one changed, say so in the summary. The Lean archive is read-only. No git, no installs, no network; never touch a .claude folder; absolute paths; do not cd; never print a whole large file.

OUTPUT. Write ${TEX}/build/scratch_audit_${b.tag}/report.json with the Write tool: {"tag": "${b.tag}", "rows": [{"label", "file_key", "first_lean_root", "verdict", "differs", "lean_evidence", "suggested_correction"}], "proof_look": {"label", "verdict", "step", "detail"}, "file_sizes": {...}}. "lean_evidence" is PASTED from the tool output (the lines that decide the verdict, at most 25 lines), never retyped and never a name formed by analogy; for EXACT rows one line naming what you unfolded is enough. Write mathematics in the JSON strings in plain words and Unicode, WITHOUT backslashes (no LaTeX), so that the file is valid JSON; then check it: python -X utf8 -c "import json,sys; json.load(open(sys.argv[1], encoding='utf-8')); print('valid')" "${TEX}/build/scratch_audit_${b.tag}/report.json"
Return only the structured fields: one entry per result in "rows" (label, verdict, and "differs": at most 40 words, empty for EXACT), the proof look, and a summary of at most 80 words.`
const SCHEMA = { type: 'object', properties: {
  results_audited: { type: 'number' }, exact: { type: 'number' }, deviations: { type: 'number' }, wrong: { type: 'number' }, not_checked: { type: 'number' },
  rows: { type: 'array', items: { type: 'object', properties: { label: { type: 'string' }, verdict: { type: 'string', enum: ['EXACT', 'DEVIATION', 'WRONG', 'NOT CHECKED'] }, first_lean_root: { type: 'string' }, differs: { type: 'string', description: 'at most 40 words; empty for EXACT' } }, required: ['label', 'verdict', 'differs'] } },
  proof_look: { type: 'object', properties: { label: { type: 'string' }, verdict: { type: 'string', enum: ['SOUND AS WRITTEN', 'OUTLINE', 'GAP', 'NOT READ'] }, step: { type: 'string', description: 'at most 60 words' } }, required: ['label', 'verdict', 'step'] },
  files_changed_during_audit: { type: 'array', items: { type: 'string' } },
  report_written: { type: 'boolean' },
  summary: { type: 'string', description: 'at most 80 words: the kinds of fault found' } },
  required: ['results_audited', 'exact', 'deviations', 'wrong', 'not_checked', 'rows', 'proof_look', 'report_written', 'summary'] }
phase('Audit')
const res = await parallel(BATCHES.map(b => () => agent(prompt(b), { model: 'opus', effort: 'xhigh', label: `audit:${b.tag}`, phase: 'Audit', schema: SCHEMA }).then(r => { if (r) log(`${b.tag}: ${r.results_audited} audited, ${r.exact} exact, ${r.deviations} deviations, ${r.wrong} wrong, ${r.not_checked} not checked; proof look: ${r.proof_look.verdict}`); return r ? { tag: b.tag, ...r } : null })))
const ok = res.filter(Boolean)
return { batches: BATCHES.length, done: ok.length, audited: ok.reduce((a, r) => a + r.results_audited, 0), exact: ok.reduce((a, r) => a + r.exact, 0), deviations: ok.reduce((a, r) => a + r.deviations, 0), wrong: ok.reduce((a, r) => a + r.wrong, 0), not_checked: ok.reduce((a, r) => a + r.not_checked, 0), results: ok }
