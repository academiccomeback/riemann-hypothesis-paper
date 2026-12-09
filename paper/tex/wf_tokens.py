#!/usr/bin/env python3
"""Token use of workflow runs of this session, per agent and per model (reads the agent logs of a run).

  python -X utf8 wf_tokens.py RUN_ID [RUN_ID ...] [--rows]

RUN_ID like wf_82cec9be-efd. Looks under every session folder of this project for subagents/workflows/RUN_ID.
Prints per run: agents started / finished, output tokens by model, and with --rows one line per agent.
"""
import io, os, sys, json, glob, collections

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
BASE = os.path.expanduser('~/.claude/projects/E--Riemann-Hypothesis')
rows_wanted = '--rows' in sys.argv
for run in [a for a in sys.argv[1:] if not a.startswith('--')]:
    dirs = glob.glob(os.path.join(BASE, '*', 'subagents', 'workflows', run))
    if not dirs:
        print(run, 'not found')
        continue
    w = dirs[0]
    started, fin = collections.OrderedDict(), set()
    for ln in open(os.path.join(w, 'journal.jsonl'), encoding='utf-8'):
        try:
            d = json.loads(ln)
        except Exception:
            continue
        if d.get('type') == 'started':
            started[d['agentId']] = d['label']
        elif d.get('type') == 'result':
            fin.add(d.get('agentId'))
    rows = []
    for a, label in started.items():
        out = cw = cr = 0
        model = ''
        try:
            for ln in open(os.path.join(w, 'agent-%s.jsonl' % a), encoding='utf-8'):
                try:
                    d = json.loads(ln)
                except Exception:
                    continue
                m = d.get('message') or {}
                u = m.get('usage') if isinstance(m, dict) else None
                if u and d.get('type') == 'assistant':
                    out += u.get('output_tokens', 0); cr += u.get('cache_read_input_tokens', 0); cw += u.get('cache_creation_input_tokens', 0)
                    model = m.get('model', model)
        except FileNotFoundError:
            pass
        rows.append((label, model, out, cw, cr, a in fin))
    agg = collections.defaultdict(lambda: [0, 0, 0, 0, 0])
    for r in rows:
        g = agg[r[1]]
        g[0] += 1; g[1] += 1 if r[5] else 0; g[2] += r[2]; g[3] += r[3]; g[4] += r[4]
    print(run, 'started', len(rows), 'finished', sum(1 for r in rows if r[5]))
    for m, g in agg.items():
        print('   %-18s agents %d (done %d)  output %.2fM  cache-write %.1fM  cache-read %.0fM' % (m, g[0], g[1], g[2] / 1e6, g[3] / 1e6, g[4] / 1e6))
    if rows_wanted:
        for r in sorted(rows, key=lambda r: -r[2]):
            print('     %-18s %-16s out=%4.0fk done=%s' % (r[0], r[1].replace('claude-', ''), r[2] / 1000, r[5]))
