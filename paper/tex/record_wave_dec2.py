#!/usr/bin/env python3
"""Record the structured results of the workflows of the Claude session of 2 Dec 2026 in the JSON files the front page
and Appendix D are generated from. Idempotent: a record already present (same id / label) is replaced.

  python -X utf8 record_wave_dec2.py RUN_ID [RUN_ID ...]

Per finished agent of a run (label in its journal):
  close:<key>      -> reviews/closure/closure_pass2_results.json and closure_results.json (kept identical): the closer's
                      record, "run": "Claude pass 2 (2 Dec 2026)", "model": "opus" | "fable"
  referee2:<key>   -> the same two files: one record for the file, "model": "hydrogen-high" (its closer), "referee_model": "opus",
                      the closer's counts as the referee read them from its report, the referee's tallies
  audit:<tag>      -> reviews/closure/audit_runFA_results.json for tags FA*, reviews/closure/audit_run4_results.json for the
                      others (C2P*: what pass 2 changed or added; W2B*: Part VI after its closers)
  repair:<key>     -> reviews/closure/repair_run4_results.json
Prints totals and every needs_proof_repair entry (also saved to reviews/closure/needs_repair_dec2.json).
"""
import io, os, re, sys, json, glob, collections

HERE = os.path.dirname(os.path.abspath(__file__))
CLO = os.path.join(HERE, 'reviews', 'closure')
CL1 = os.path.join(HERE, 'reviews', 'closure_pass1')
SEC = os.path.join(HERE, 'sections')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
BASE = os.path.expanduser('~/.claude/projects/E--Riemann-Hypothesis')
LEDGER = re.compile(r'\\begin\{remark\}\[([^\]]*[Ll]edger[^\]]*)\]')
NOT_GAP = {'Per-lift ledger', 'Gap ledger'}


def load(p, default):
    return json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else default


def save(p, d):
    json.dump(d, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)


def results(run):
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
                    r = None
            if isinstance(r, dict):
                out.append((started.get(d.get('agentId'), '?'), r))
    return out


def ledger_now(key):
    s = open(os.path.join(SEC, key + '.tex'), encoding='utf-8', errors='replace').read()
    return len([t for t in LEDGER.findall(s) if t.strip() not in NOT_GAP])


def before_from_reports(key):
    """Ledger remarks in the file before pass 2: the first-pass record if the job was that file alone, else the
    'N before' of the header of the second-pass report."""
    for r in load(os.path.join(CL1, 'closure_results.json'), []):
        if r.get('keys') == [key]:
            return r.get('ledger_remarks_after')
    p = os.path.join(CLO, key + '.closure.md')
    if os.path.isfile(p):
        m = re.search(r'(\d+)\s+before', open(p, encoding='utf-8', errors='replace').read()[:1500])
        if m:
            return int(m.group(1))
    return None


MODEL_OF = {k: j['model'] for j in load(os.path.join(os.path.dirname(HERE), 'workflows', 'args', 'pass2_claude_jobs.json'), {'jobs': []})['jobs'] for k in j['keys']}
p2 = load(os.path.join(CLO, 'closure_pass2_results.json'), [])
fa = load(os.path.join(CLO, 'audit_runFA_results.json'), [])
r4 = load(os.path.join(CLO, 'audit_run4_results.json'), [])
r5 = load(os.path.join(CLO, 'audit_run5_results.json'), [])
rep = load(os.path.join(CLO, 'repair_run4_results.json'), [])
repairs = load(os.path.join(CLO, 'needs_repair_dec2.json'), [])


def put(lst, key_field, rec):
    for i, x in enumerate(lst):
        if x.get(key_field) == rec[key_field]:
            lst[i] = rec
            return
    lst.append(rec)


def note_repairs(source, items):
    for x in items or []:
        e = {'source': source, 'file_key': x.get('file_key'), 'unit': x.get('unit'), 'issue': x.get('issue')}
        if not any(y['source'] == source and y['file_key'] == e['file_key'] and y['unit'] == e['unit'] for y in repairs):
            repairs.append(e)


seen = collections.Counter()
for run in sys.argv[1:]:
    for lab, r in results(run):
        kind, _, name = lab.partition(':')
        seen[kind] += 1
        if kind == 'close':
            rec = {'id': name, 'run': 'Claude pass 2 (2 Dec 2026)', 'keys': [name], 'model': MODEL_OF.get(name, 'opus')}
            rec.update({k: r.get(k) for k in ('compiled', 'ledger_remarks_before', 'ledger_remarks_after', 'items', 'written_elsewhere', 'classical',
                                             'routine', 'real_argument_written', 'still_open', 'changed_or_added', 'flagged_proofs_repaired',
                                             'appendix_requests', 'pages_added', 'notes')})
            put(p2, 'id', rec)
        elif kind == 'referee2':
            rec = {'id': name, 'run': 'Step B wave 3 closer of 1 Dec (Hydrogen-high), Claude Opus referee of 2 Dec 2026', 'keys': [name], 'model': 'hydrogen-high', 'referee_model': 'opus',
                   'compiled': r.get('compiled'), 'ledger_remarks_before': before_from_reports(name), 'ledger_remarks_after': ledger_now(name),
                   'items': r.get('closer_items'), 'written_elsewhere': r.get('closer_written_elsewhere'), 'classical': r.get('closer_classical'),
                   'routine': r.get('closer_routine'), 'real_argument_written': r.get('closer_real_argument_written'),
                   'still_open': r.get('still_open') or [], 'changed_or_added': r.get('changed_by_referee') or [],
                   'flagged_proofs_repaired': r.get('proofs_repaired'), 'appendix_requests': r.get('closer_appendix_requests'), 'pages_added': None,
                   'referee_blockers': r.get('blockers'), 'referee_majors': r.get('majors'), 'referee_wrong_statements': r.get('wrong'),
                   'referee_results_audited': r.get('results_audited'), 'referee_exact': r.get('exact'), 'referee_deviations': r.get('deviations'),
                   'referee_statements_corrected': r.get('statements_corrected'), 'notes': r.get('notes')}
            put(p2, 'id', rec)
            note_repairs(lab, r.get('needs_proof_repair'))
        elif kind == 'audit':
            rec = dict(r, label=lab)
            put(fa if name.startswith('FA') else r5 if name.startswith('W2D') else r4, 'label', rec)   # W2D*: the last batch (re-checks)
            note_repairs(lab, r.get('needs_proof_repair'))
        elif kind == 'repair':
            put(rep, 'label', dict(r, label=lab))
save(os.path.join(CLO, 'closure_pass2_results.json'), p2)
save(os.path.join(CLO, 'closure_results.json'), p2)
save(os.path.join(CLO, 'audit_runFA_results.json'), fa)
if r4:
    save(os.path.join(CLO, 'audit_run4_results.json'), r4)
if r5:
    save(os.path.join(CLO, 'audit_run5_results.json'), r5)
    print('run 5 (last batch: statements left NOT CHECKED, statements the editors changed): %d batches, audited %d, corrected %d, wrong %d, not checked %d' % (
        len(r5), sum(int(x.get('results_audited') or 0) for x in r5), sum(int(x.get('statements_corrected') or 0) for x in r5),
        sum(int(x.get('wrong') or 0) for x in r5), sum(int(x.get('not_checked') or 0) for x in r5)))
if rep:
    save(os.path.join(CLO, 'repair_run4_results.json'), rep)
save(os.path.join(CLO, 'needs_repair_dec2.json'), repairs)

s = lambda rows, f: sum(int(x.get(f) or 0) for x in rows)
print('agents read:', dict(seen))
print('pass 2 records: %d files; Ledger %s -> %s; real arguments written %s; changed or added %d' % (
    sum(len(x['keys']) for x in p2), s(p2, 'ledger_remarks_before'), s(p2, 'ledger_remarks_after'), s(p2, 'real_argument_written'),
    sum(len(x.get('changed_or_added') or []) for x in p2)))
print('   by closer:', dict(collections.Counter(x.get('model') for x in p2)), '| not compiled:', [x['id'] for x in p2 if x.get('compiled') is False])
for name, rows in (('FA (Parts never audited, incl. step A of 1 Dec)', fa), ('run 4 (pass 2 results, Part VI wave B)', r4)):
    print('%s: %d batches, audited %d, exact %d, deviations %d, wrong %d, not checked %d, corrected %d' % (
        name, len(rows), s(rows, 'results_audited'), s(rows, 'exact'), s(rows, 'deviations'), s(rows, 'wrong'), s(rows, 'not_checked'), s(rows, 'statements_corrected')))
print('needs proof repair: %d entries in %d files' % (len(repairs), len({x['file_key'] for x in repairs})))
for x in repairs:
    print('   %-18s %-10s %-22s %s' % (x['source'], x['file_key'], x['unit'], (x['issue'] or '')[:150]))
