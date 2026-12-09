#!/usr/bin/env python3
"""Write paper/workflows/full_audit.js: statement_audit.js with the batches of
paper/workflows/args/full_audit_batches.json embedded (Opus auditors), ready for Workflow({scriptPath}).

  python -X utf8 full_audit_batches.py [--size 42]     first, to (re)make the batch list
  python -X utf8 make_full_audit_wf.py [--first N] [--skip-tags TAG,TAG]
--first N keeps only the first N batches (a trial run); --skip-tags leaves out batches already done.
"""
import io, os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
WF = os.path.join(os.path.dirname(HERE), 'workflows')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
b = json.load(open(os.path.join(WF, 'args', 'full_audit_batches.json'), encoding='utf-8'))
if '--skip-tags' in sys.argv:
    skip = set(sys.argv[sys.argv.index('--skip-tags') + 1].split(','))
    b = [x for x in b if x['tag'] not in skip]
if '--first' in sys.argv:
    b = b[:int(sys.argv[sys.argv.index('--first') + 1])]
NOTE = ('These results have never been compared with the Lean in a pass separate from their first review. A random sample of '
        'such results, audited on 30 Nov 2026, found one in seven needing a correction; the usual faults were a hypothesis of '
        'the Lean root dropped, a clause of the root left out, a Lean totality convention carried into the statement, and one '
        'letter with two meanings. Judge each result strictly and on its own evidence: read the first Lean root on its Lean '
        'line and unfold every structure and predicate in it before deciding; what you did not unfold is NOT CHECKED, never '
        'EXACT. Do not touch anything outside the listed results.')
out = [{'tag': x['tag'], 'part': x['part'], 'keys': x['keys'], 'only': x['only'], 'note': NOTE, 'model': 'opus'} for x in b]
js = open(os.path.join(WF, 'statement_audit.js'), encoding='utf-8').read()
old = 'const BATCHES = Array.isArray(args) ? args : []'
sent = 'They were changed or added by a later edit, after an earlier audit had found the rest exact: '
assert old in js and sent in js
js = js.replace(old, 'const BATCHES = ' + json.dumps(out, ensure_ascii=False))
js = js.replace("name: 'rh-paper-statement-audit'", "name: 'rh-paper-full-audit'").replace(sent, 'They have not been audited in a separate pass: ')
open(os.path.join(WF, 'full_audit.js'), 'w', encoding='utf-8').write(js)
print('batches', len(out), 'results', sum(x['n'] for x in b), 'written', os.path.join(WF, 'full_audit.js'), len(js), 'bytes')
