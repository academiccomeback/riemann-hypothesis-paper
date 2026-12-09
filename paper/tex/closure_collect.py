#!/usr/bin/env python3
"""Collect the structured results of closing-pass workflow runs into paper/tex/reviews/closure/closure_results.json.

  python -X utf8 closure_collect.py RUN_ID [RUN_ID ...]

RUN_ID like wf_4e433a42-3a4 (the journals live under the session folders of this project, which a later session on
another account may not have: hence this copy). One entry per finished job: the job label, its file keys (read from the
closure reports the job wrote is not needed: taken from the label), and the fields the closer returned.
Appends to what the file already holds, replacing entries of the same job label.
"""
import io, os, re, sys, json, glob

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
BASE = os.path.expanduser('~/.claude/projects/E--Riemann-Hypothesis')
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'reviews', 'closure', 'closure_results.json')
JOBS = {}
for f in glob.glob(os.path.join(os.path.dirname(HERE), 'workflows', 'args', 'closure_[A-Z].json')):
    for j in json.load(open(f, encoding='utf-8')):
        JOBS[j['id']] = j

have = {}
if os.path.isfile(OUT):
    for r in json.load(open(OUT, encoding='utf-8')):
        have[r['id']] = r
for run in sys.argv[1:]:
    dirs = glob.glob(os.path.join(BASE, '*', 'subagents', 'workflows', run))
    if not dirs:
        print(run, 'not found')
        continue
    started = {}
    n = 0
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
                    r = None
            lab = started.get(d.get('agentId'), '')
            if not isinstance(r, dict) or not lab.startswith('close:'):
                continue
            jid = lab[len('close:'):]
            j = JOBS.get(jid, {})
            have[jid] = dict(r, id=jid, run=run, keys=j.get('keys', [jid]), model=j.get('model', ''))
            n += 1
    print(run, 'results:', n)
res = sorted(have.values(), key=lambda r: [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', r['id'])])
json.dump(res, open(OUT, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
f = lambda k: sum(int(r.get(k) or 0) for r in res)
print('jobs', len(res), 'files', sum(len(r['keys']) for r in res), '| Ledger remarks', f('ledger_remarks_before'), '->', f('ledger_remarks_after'),
      '| items', f('items'), 'elsewhere', f('written_elsewhere'), 'classical', f('classical'), 'routine', f('routine'), 'real', f('real_argument_written'),
      '| statements changed or added', sum(len(r.get('changed_or_added') or []) for r in res), '| not compiled', [r['id'] for r in res if not r.get('compiled')])
print('written:', OUT)
