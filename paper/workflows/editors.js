export const meta = {
  name: 'rh-paper-editors',
  description: 'Single-purpose editors for the finishing stage of the paper (status revision, appendix merges, appendix regeneration): one agent per task given in args',
  phases: [
    { title: 'Edit', detail: 'one editor per task, on the files named in the task' },
  ],
}

const ROOT = 'E:/Riemann Hypothesis'
const BP = ROOT + '/paper/blueprint'
const TEX = ROOT + '/paper/tex'
const TASKS = Array.isArray(args) ? args : (args && args.tasks) || []

const COMMON = `
PROJECT CONTEXT
We are finishing ONE formal mathematics paper that presents, in ordinary mathematics, the Lean 4 proof of the Riemann Hypothesis and of GRH for Dirichlet L-functions formalized by L. Alpöge (175,187 Lean files, no comments; READ-ONLY at ${ROOT}/lean-archive/lean/src). The Lean source is the only source of truth.
STATE OF THE PAPER. The whole paper exists: 300 body-only LaTeX files ${TEX}/sections/<key>.tex (key = P<part>_S<section>[_<letter>]; Parts 0 to 14; P15 = Appendix A, the classical theorems in the form used; P16 = Appendix B (concordance with the Lean, files P16_S13_a, P16_S13_b), Appendix C (parameters, P16_S14), Appendix D (gap ledger, P16_S15)), about 5,400 pages, built into one PDF by ${TEX}/build_full.py. Each file has an evidence file ${TEX}/sections/<key>.evidence.md and a referee review ${TEX}/reviews/<key>.review.md. A CLOSING PASS is under way or just finished: closing editors resolved the remarks titled "Ledger" (gaps left by the first writers) file by file; each wrote a report ${TEX}/reviews/closure/<key>.closure.md with the headings "## ITEMS", "## CHANGED OR ADDED RESULTS", "## STILL OPEN", "## APPENDIX A REQUESTS", "## REQUESTS TO OTHER FILES", "## EDITORS' ITEMS".
- ${TEX}/reviews/label_index.tsv : every label of the paper (label, file key, environment, title). Regenerate it with:  python -X utf8 "${TEX}/label_index.py"
- ${TEX}/collect_ledger.py (python -X utf8): counts per Part of files, numbered results, Ledger remarks, \\LeanRef pointers; writes ${TEX}/reviews/ledger_index.md. ${TEX}/closure_status.py (python -X utf8): state of the closing pass per Part.
- ${BP}/blueprint.md (360 KB: never read it whole; Grep a heading, then Read with offset/limit): "## CONVENTIONS", "## STYLE RULES FOR WRITERS" (W1 to W12, binding), "## APPENDIX A LIST". ${TEX}/macros.tex, ${TEX}/preamble.tex.
- Build one file:  python "${TEX}/build_section.py" "${TEX}/sections/<key>.tex" --name <key>_ed   (0 undefined control sequences required; undefined references to other files are expected when a file is compiled alone).
LOOKUP TOOLS over the Lean declaration index:
    python -X utf8 "${ROOT}/analysis/rhx.py" show NAME | deps NAME | users NAME | kids NAME | find SUBSTR     python "${ROOT}/analysis/rhq.py" src NAME [--max N] | sig NAME | top PREFIX | file PATH [--from L] [--to L] | sql "SELECT ..."
RULES
- Edit ONLY the files your task names, plus a private scratch directory ${TEX}/build/scratch_ed_<your task label>/. Never edit the blueprint files, macros.tex, preamble.tex. Never delete, move or rename anything. No git, no installs. Never touch a .claude folder. Absolute paths; do not cd. Never print a whole large file.
- Statements of numbered results stay exactly faithful to the Lean. Never present an inference as fact; never paper over a gap: an honest open item is acceptable, a false "complete" is not.
- Keep all existing labels, origin marks and \\Lean lines.
- Your final answer is consumed by a program: return only the structured fields requested, briefly.
`

const SCHEMA = { type: 'object', properties: {
  done: { type: 'boolean' },
  compiled: { type: 'boolean' },
  files_edited: { type: 'array', items: { type: 'string' } },
  statements_changed: { type: 'array', items: { type: 'string' }, description: 'labels of numbered results whose printed statement changed or which were added' },
  counts: { type: 'string', description: 'the numbers the chief editor needs (what was applied, added, dismissed), at most 80 words' },
  open: { type: 'array', items: { type: 'string' }, description: 'what could not be done, each with the reason' },
}, required: ['done', 'files_edited', 'statements_changed', 'counts', 'open'] }

phase('Edit')
log(`Editors: ${TASKS.length} task(s): ${TASKS.map(t => t.label).join(', ')}`)
const res = await parallel(TASKS.map(t => () => {
  const opts = t.model === 'fable' ? { effort: 'xhigh' } : { model: 'opus', effort: 'xhigh' }
  return agent(`${COMMON}\nYOUR TASK (label ${t.label})\n${t.prompt}`, { ...opts, label: `edit:${t.label}`, phase: 'Edit', schema: SCHEMA }).then(r => {
    if (r) log(`${t.label}: ${r.done ? 'done' : 'NOT DONE'}; ${r.files_edited.length} files; ${r.statements_changed.length} statements changed; open ${r.open.length}`)
    return r ? { label: t.label, ...r } : null
  })
}))
return { tasks: TASKS.length, done: res.filter(Boolean).length, failed: TASKS.filter((t, i) => !res[i]).map(t => t.label), results: res.filter(Boolean) }
