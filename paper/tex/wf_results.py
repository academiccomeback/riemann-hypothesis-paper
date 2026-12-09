#!/usr/bin/env python3
"""Print the structured results of a workflow run of this session, compactly (one line per finished agent).

  python -X utf8 wf_results.py RUN_ID [--fields a,b,c] [--json OUT.json]

Default fields suit statement_audit.js: results_audited, exact, deviations, wrong, not_checked, statements_corrected,
and the needs_proof_repair list. --json saves all results (label + returned object).
"""
import io, os, sys, json, glob

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
BASE = os.path.expanduser('~/.claude/projects/E--Riemann-Hypothesis')
run = sys.argv[1]
fields = (sys.argv[sys.argv.index('--fields') + 1] if '--fields' in sys.argv else 'results_audited,exact,deviations,wrong,not_checked,statements_corrected').split(',')
dirs = glob.glob(os.path.join(BASE, '*', 'subagents', 'workflows', run))
started, out = {}, []
for ln in open(os.path.join(dirs[0], 'journal.jsonl'), encoding='utf-8'):
    try:
        d = json.loads(ln)
    except Exception:
        continue
    if d.get('type') == 'started':
        started[d['agentId']] = d['label']
    elif d.get('type') == 'result':
        r = d.get('result')
        if isinstance(r, str):
            try:
                r = json.loads(r)
            except Exception:
                r = {'text': r[:300]}
        out.append((started.get(d.get('agentId'), '?'), r or {}))
tot = {f: 0 for f in fields}
for lab, r in out:
    vals = []
    for f in fields:
        v = r.get(f)
        if isinstance(v, (int, float)):
            tot[f] += v
        vals.append('%s=%s' % (f, v if not isinstance(v, list) else len(v)))
    print(lab, ' '.join(vals))
    for x in r.get('needs_proof_repair') or []:
        print('    REPAIR', x.get('file_key'), x.get('unit'), '|', (x.get('issue') or '')[:260])
    if r.get('summary'):
        print('    ', r['summary'][:400])
print('TOTAL', tot, 'finished', len(out), 'started', len(started))
if '--json' in sys.argv:
    json.dump([dict(r, label=lab) for lab, r in out], open(sys.argv[sys.argv.index('--json') + 1], 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
