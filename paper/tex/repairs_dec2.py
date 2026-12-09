#!/usr/bin/env python3
"""Proof repairs after the statement audits of 2 Dec 2026, grouped: one repairer per group of up to 3 results in up to
3 files of one Part.

  python -X utf8 repairs_dec2.py --round 1 [--busy KEY,KEY,...] [--busy-tags TAG,TAG,...]

Reads reviews/closure/needs_repair_dec2.json (written by record_wave_dec2.py) and takes the entries that come from a
statement AUDIT (source "audit:<tag>"); the entries of the second-pass referees are open items recorded in Ledger
remarks (proofs that are outlines over cones of thousands of declarations), not repairs of this kind. Entries already
given to an earlier round (workflows/args/repairs_dec2_assigned.json) are skipped, and so are files that are busy:
--busy lists keys, --busy-tags the audit batches still running (their files are read from
workflows/args/audit_wave_dec2.json and audit_wave_dec2b*.json). Writes workflows/proof_repair_dec2_r<round>.js.
"""
import io, os, re, sys, json, glob, collections

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = os.path.dirname(HERE)
WF = os.path.join(PAPER, 'workflows')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')


def opt(name, default=''):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def natural(key):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', key)]


def part_of(key):
    return int(re.match(r'P(\d+)_', key).group(1))


rnd = opt('--round', '1')
busy = set(opt('--busy').split(',')) - {''}
tags = set(opt('--busy-tags').split(',')) - {''}
batches = json.load(open(os.path.join(WF, 'args', 'audit_wave_dec2.json'), encoding='utf-8'))['batches']
for p in glob.glob(os.path.join(WF, 'args', 'audit_wave_dec2b*.json')):
    batches += json.load(open(p, encoding='utf-8'))
for b in batches:
    if b['tag'] in tags:
        busy.update(b['keys'])

ap = os.path.join(WF, 'args', 'repairs_dec2_assigned.json')
assigned = json.load(open(ap, encoding='utf-8')) if os.path.isfile(ap) else {}
need = json.load(open(os.path.join(HERE, 'reviews', 'closure', 'needs_repair_dec2.json'), encoding='utf-8'))
todo, waiting = collections.OrderedDict(), []
for x in need:
    if not x['source'].startswith('audit:') or not x.get('file_key') or not os.path.isfile(os.path.join(HERE, 'sections', x['file_key'] + '.tex')):
        continue
    eid = '%s|%s|%s' % (x['source'], x['file_key'], x['unit'])
    if eid in assigned:
        continue
    if x['file_key'] in busy:
        waiting.append(eid)
        continue
    todo.setdefault(x['file_key'], []).append({'unit': x['unit'], 'issue': x['issue'], 'audit': x['source'].split(':', 1)[1], 'eid': eid})

jobs, cur, n = [], [], 0


def flush():
    global cur, n
    if cur:
        jobs.append({'id': 'R%s_%s' % (rnd, cur[0]['key']) + ('+%d' % (len(cur) - 1) if len(cur) > 1 else ''), 'part': part_of(cur[0]['key']), 'files': cur})
    cur, n = [], 0


for k in sorted(todo, key=natural):
    u = todo[k]
    if cur and (part_of(cur[0]['key']) != part_of(k) or n + len(u) > 3 or len(cur) >= 3):
        flush()
    cur.append({'key': k, 'units': [{'unit': x['unit'], 'issue': x['issue'], 'audit': x['audit']} for x in u]})
    n += len(u)
    if n >= 3:
        flush()
flush()
for k, u in todo.items():
    for x in u:
        assigned[x['eid']] = 'round %s' % rnd
json.dump(assigned, open(ap, 'w', encoding='utf-8'), indent=0, ensure_ascii=False)

JS = r'''export const meta = {
  name: 'rh-paper-proof-repair-dec2',
  description: 'Opus completes proofs whose statements a statement auditor corrected (a Ledger remark after each proof says what is missing)',
  phases: [{ title: 'Repair', detail: 'one Opus xhigh repairer per group of up to three results of one Part' }],
}
const ROOT = 'E:/Riemann Hypothesis'
const BP = ROOT + '/paper/blueprint'
const TEX = ROOT + '/paper/tex'
const JOBS = __JOBS__
const safe = (id) => String(id).replace(/[^A-Za-z0-9_]/g, '_')
const prompt = (j) => `
PROJECT CONTEXT
We are finishing ONE formal mathematics paper that presents, in ordinary mathematics, the Lean 4 proof of the Riemann Hypothesis and of GRH for Dirichlet L-functions formalized by L. Alpöge (READ-ONLY Lean source at ${ROOT}/lean-archive/lean/src; it is the only source of truth). Design: ${BP}/blueprint.md (360 KB; never read it whole: Grep a heading, then Read with offset/limit; "## STYLE RULES FOR WRITERS" rules W1 to W12 are BINDING, "## CONVENTIONS" fixes notation) and ${BP}/results_part${j.part}.jsonl (one JSON line per planned result). Notation macros: ${TEX}/macros.tex. Meaning of the proof's objects: ${BP}/trace2/*.md. Every label of the paper: ${TEX}/reviews/label_index.tsv (label, file key, environment, title).
LOOKUP TOOLS (exact absolute paths):   python "${ROOT}/analysis/rhq.py" sig NAME | src NAME [--max N] | file PATH [--from L] [--to L] | sql "SELECT ..."     and     python -X utf8 "${ROOT}/analysis/rhx.py" show NAME | find SUBSTR | users NAME
"sig" prints a statement, "src" a declaration with its proof.
LEVEL OF DETAIL OF THE PAPER (fixed by the user): a careful research paper, not a line-by-line rendering of the Lean. In a proof, a REAL ARGUMENT (an idea, a construction, an estimate that carries the proof, a case distinction that matters, any step a specialist would not see at once) is written out, or sketched with every key step and intermediate statement on the page; a CLASSICAL RESULT is cited precisely (an Appendix A entry res:A.<n>.<m>, or a named theorem with a standard reference); a ROUTINE VERIFICATION gets one sentence and a pointer "(formalized as \\LeanRef{Full.Lean.name})" (underscores as \\_), allowed only after you have read the statement of that declaration and it says what your sentence says. Never hide a real argument behind a pointer.

YOUR ASSIGNMENT (proof repair, job ${j.id}). A statement auditor compared printed statements with the Lean and corrected them. For each result listed below, the printed proof no longer covers the whole corrected statement, and a remark titled "Ledger" directly after the proof says what is missing.
${j.files.map(f => `FILE ${TEX}/sections/${f.key}.tex\n${f.units.map(u => `  - result ${u.unit} (auditor's report: ${TEX}/reviews/audit_${u.audit}.md, Grep the unit id). What is missing: ${u.issue}`).join('\n')}`).join('\n')}
For each of these results: read the Lean statement and the Lean proof body of its roots (the \\Lean line) and of the lemmas they call; then complete or restructure the printed proof so that it proves the whole corrected statement, each step justified by an earlier numbered result (\\cref{res:<id>}; look it up and read its printed statement), an Appendix A entry, a computation shown, or a pointer of the routine kind. If a needed earlier result lives in another file, cite it by \\cref and do not edit that file. When the proof is complete, delete the Ledger remark that the auditor left for THIS result (never another Ledger remark of the file). If something still cannot be established in this run, keep that Ledger remark and make it say exactly what remains, with the Lean entry points and their approximate size. Do not change the corrected statement unless the Lean shows the auditor was mistaken (then say so in the evidence file and in notes). Change nothing else in the files.
For each file append to ${TEX}/sections/<key>.evidence.md a section "AUDIT REPAIR" (per result: the Lean declarations read, each PROOF-READ or STATEMENT-READ; what was added; what remains). Recompile each file until it builds with 0 undefined control sequences and 0 multiply defined labels:  python "${TEX}/build_section.py" "${TEX}/sections/<key>.tex" --name <key>_rep   (undefined references to results of other files are expected).
RULES: edit only the section files named above, their evidence files and a scratch directory ${TEX}/build/scratch_repair_${safe(j.id)}/. Never change a statement of Part 0 or Part I. Never delete, move or rename a file; no git, no installs, no network; never touch a .claude folder; absolute paths; do not cd; never print a whole large file. Never paper over a step: an honest open item is acceptable, a false "complete" is not. Return only the structured fields: repaired = the results whose proof is now complete and whose Ledger remark you deleted; ledger_kept = those where a Ledger remark stays, each with a phrase.`
const SCHEMA = { type: 'object', properties: { compiled: { type: 'boolean' }, repaired: { type: 'array', items: { type: 'string' } }, ledger_kept: { type: 'array', items: { type: 'string' } }, statements_changed: { type: 'array', items: { type: 'string' } }, notes: { type: 'string', description: 'at most 60 words' } }, required: ['compiled', 'repaired', 'ledger_kept'] }
phase('Repair')
const res = await parallel(JOBS.map(j => () => agent(prompt(j), { model: 'opus', effort: 'xhigh', label: `repair:${j.id}`, phase: 'Repair', schema: SCHEMA }).then(r => { if (r) log(`${j.id}: repaired ${r.repaired.length}, Ledger kept ${r.ledger_kept.length}; ${r.compiled ? 'compiled' : 'NOT COMPILED'}`); return r ? { id: j.id, ...r } : null })))
const ok = res.filter(Boolean)
return { jobs: JOBS.length, done: ok.length, failed: JOBS.filter((j, i) => !res[i]).map(j => j.id), repaired: ok.reduce((a, r) => a + r.repaired.length, 0), ledger_kept: ok.flatMap(r => r.ledger_kept.map(x => r.id + ': ' + String(x).slice(0, 90))), statements_changed: ok.flatMap(r => r.statements_changed || []), not_compiled: ok.filter(r => !r.compiled).map(r => r.id) }
'''
out = os.path.join(WF, 'proof_repair_dec2_r%s.js' % rnd)
open(out, 'w', encoding='utf-8').write(JS.replace('__JOBS__', json.dumps(jobs, ensure_ascii=False)))
print('round', rnd, '| jobs', len(jobs), '| results', sum(len(f['units']) for j in jobs for f in j['files']), '| files', sum(len(j['files']) for j in jobs),
      '| waiting for a busy file:', len(waiting), '| busy files:', len(busy))
print('by Part:', dict(collections.Counter(j['part'] for j in jobs)))
print('written', out)
