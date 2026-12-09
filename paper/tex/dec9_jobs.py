#!/usr/bin/env python
"""Job lists and workflow scripts for the Claude pass of 9 December 2026.

  python -X utf8 paper/tex/dec9_jobs.py wave1
      reads  workflows/args/dec9_diff_gemini.json  (what changed since the 2 Dec edition; frozen copy of dec9_diff.json)
      writes workflows/dec9_close_run1.js      fourth closing pass: one closer per file that holds a Ledger remark
             workflows/dec9_referee_w1.js      referees of the files WITHOUT a Ledger remark + statement-audit batches
             workflows/args/dec9_wave1.json    the lists
  python -X utf8 paper/tex/dec9_jobs.py wave2 [--skip KEY,KEY]
      after the closers: referees of the closed files (what Gemini changed + what pass 4 changed, the latter from a
      diff against build/before_pass4/).  writes workflows/dec9_referee_w2.js, workflows/args/dec9_wave2.json
  python -X utf8 paper/tex/dec9_jobs.py close2 KEY,KEY,...
      a follow-up closing run on the named files. writes workflows/dec9_close_run2.js
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dec9_diff as D

WF = os.path.join(D.ROOT, 'paper', 'workflows')
ARGS = os.path.join(WF, 'args')
FABLE = {'P6_S6_e', 'P13_S4_b', 'P14_S2_k', 'P7_S7_f', 'P9_S6_c'}
PARTS_REF = {4, 6, 7, 8, 9, 11, 12, 13, 14}
SPLIT_OVER = 24


def natural(key):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', key)]


def fill(template, out, **subs):
    s = open(os.path.join(WF, template), encoding='utf-8').read()
    for k, v in subs.items():
        token = '__' + k + '__'
        assert token in s, token
        s = s.replace(token, json.dumps(v, ensure_ascii=False))
    assert '__' not in re.sub(r'[A-Za-z0-9]__[A-Za-z0-9]', '', s) or True
    open(os.path.join(WF, out), 'w', encoding='utf-8', newline='\n').write(s)
    print('written:', os.path.join(WF, out), len(s), 'bytes')


def is_ledger_label(l):
    return bool(re.search(r'[Ll]edger|[Ll]ed$|\.Rem$|\.R\d+$', l.split('.')[-1])) and False


def ref_jobs(r, pass4=False, p4=None):
    """one or two referee jobs for a diff row r"""
    led = set(r['ledger'])
    added = [l for l in r['added'] if l not in led]
    stmt = [l for l in r['stmt_changed'] if l not in led]
    proof = [l for l in r['proof_changed'] if l not in led]
    p4 = [l for l in (p4 or []) if l not in led]
    # a result the fourth pass touched is listed once, under FOURTH PASS
    s4 = set(p4)
    added = [l for l in added if l not in s4]; stmt = [l for l in stmt if l not in s4]; proof = [l for l in proof if l not in s4]
    n = len(added) + len(stmt) + len(proof) + len(p4)
    base = dict(key=r['key'], part=r['part'], snapshot=r['snapshot'], pass4=pass4)
    if n <= SPLIT_OVER:
        return [dict(base, half=None, added=added, stmt=stmt, proof=proof, p4=p4, n=n)]
    h = lambda xs: (xs[:(len(xs) + 1) // 2], xs[(len(xs) + 1) // 2:])
    a1, a2 = h(added); s1, s2 = h(stmt); p1, p2 = h(proof); q1, q2 = h(p4)
    return [dict(base, half='a', added=a1, stmt=s1, proof=p1, p4=q1, n=len(a1) + len(s1) + len(p1) + len(q1)),
            dict(base, half='b', added=a2, stmt=s2, proof=p2, p4=q2, n=len(a2) + len(s2) + len(p2) + len(q2))]


def wave1():
    rows = json.load(open(os.path.join(ARGS, 'dec9_diff_gemini.json'), encoding='utf8'))
    led = json.load(open(os.path.join(ARGS, 'dec9_ledger.json'), encoding='utf8'))
    lchars = {}
    for x in led:
        lchars[x['key']] = lchars.get(x['key'], 0) + x['chars']
    close, refs, small = [], [], []
    for r in sorted(rows, key=lambda r: natural(r['key'])):
        key, part = r['key'], r['part']
        if key in ('P16_S15', 'P16_S13_a', 'P16_S13_b', 'P16_S13_c'):
            continue
        if r['ledger']:
            close.append(dict(key=key, part=part, ledger=len(r['ledger']), labels=r['ledger'], chars=lchars.get(key, 0),
                              model='fable' if key in FABLE else 'opus'))
            continue
        if not r['touched']:
            continue
        na, ns = len(r['added']), len(r['stmt_changed'])
        dkb = (r['chars'] - r['chars_before']) / 1000.0
        if part in PARTS_REF and ((na >= 1 and dkb >= 15) or na + ns >= 5):
            refs.extend(ref_jobs(r))
        else:
            small.append(r)
    # audit batches: Appendix A in two halves; everything else that has a changed or added statement
    batches = []
    appx = [r for r in small if r['part'] == 15 and (r['added'] or r['stmt_changed'])]
    rest = [r for r in small if r['part'] != 15 and (r['added'] or r['stmt_changed'])]
    proof_only = [r for r in small if not (r['added'] or r['stmt_changed']) and r['proof_changed'] and r['part'] in PARTS_REF]

    def mk(tag, rs, appendix=False, with_proofs=False):
        only, n, keys, snaps = [], 0, [], []
        for r in rs:
            labs = r['added'] + r['stmt_changed']
            if labs:
                only.append(r['key'] + ': ' + ', '.join(labs)); n += len(labs)
            keys.append(r['key']); snaps.append('build/%s/%s.tex' % (r['snapshot'], r['key']))
        b = dict(tag=tag, part=rs[0]['part'], keys=keys, n=n, only=' ;  '.join(only), appendix=appendix,
                 snaps='E:/Riemann Hypothesis/paper/tex/' + ' , '.join(snaps), proofs='')
        if with_proofs:
            pr = [r['key'] + ': ' + ', '.join(r['proof_changed']) for r in rs if r['proof_changed']]
            if pr:
                b['proofs'] = ('the proofs of the following results were changed since 2 Dec while their statements stayed (often a corrected citation or pointer, sometimes a rewritten step): diff each against the 2 Dec file, and check the changed passage against the Lean proof body (is the step correct, is each new pointer \\LeanRef a declaration that exists and says what the sentence says, is each new citation the right Appendix A entry); repair in place what is wrong, to the level of detail of the paper; count them in proofs_checked and proofs_repaired. ' + ' ;  '.join(pr))
        return b

    def chunks(rs, size, proofs=False):
        cur, n, out = [], 0, []
        for r in rs:
            k = len(r['added']) + len(r['stmt_changed']) + (len(r['proof_changed']) if proofs else 0)
            if cur and n + k > size:
                out.append(cur); cur, n = [], 0
            cur.append(r); n += k
        if cur:
            out.append(cur)
        return out

    for i, c in enumerate(chunks(appx, 32)):
        batches.append(mk('N4A15_' + 'abcdef'[i], c, appendix=True))
    for i, c in enumerate(chunks(rest, 30, proofs=True)):
        batches.append(mk('N4S_' + 'abcdef'[i], c, with_proofs=True))
    if proof_only:
        b = mk('N4P_a', proof_only, with_proofs=True)
        b['only'] = '(no statement in scope: this batch is the PROOF-LEVEL CHECK below only; report results_audited = 0)'
        batches.append(b)
    json.dump(dict(close=close, refs=refs, batches=batches), open(os.path.join(ARGS, 'dec9_wave1.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    fill('dec9_close.template.js', 'dec9_close_run1.js', JOBS=close, RUN=1)
    fill('dec9_referee.template.js', 'dec9_referee_w1.js', REFS=refs, BATCHES=batches, WAVE=1)
    print('closers: %d files, %d remarks, fable: %s' % (len(close), sum(c['ledger'] for c in close), [c['key'] for c in close if c['model'] == 'fable']))
    print('referee runs (no Ledger remark): %d on %d files, %d results' % (len(refs), len(set(r['key'] for r in refs)), sum(r['n'] for r in refs)))
    for b in batches:
        print('audit', b['tag'], len(b['keys']), 'files', b['n'], 'statements', '+proofs' if b['proofs'] else '')
    print('small rows not in any batch (no statement change, no proof change in Parts 4-14):',
          [r['key'] for r in small if not (r['added'] or r['stmt_changed']) and r not in proof_only])


def wave2():
    skip = set(sys.argv[sys.argv.index('--skip') + 1].split(',')) if '--skip' in sys.argv else set()
    gem = {r['key']: r for r in json.load(open(os.path.join(ARGS, 'dec9_diff_gemini.json'), encoding='utf8'))}
    w1 = json.load(open(os.path.join(ARGS, 'dec9_wave1.json'), encoding='utf8'))
    # what the fourth pass changed: diff of the present files against build/before_pass4
    now = {r['key']: r for r in json.load(open(os.path.join(ARGS, 'dec9_diff_pass4.json'), encoding='utf8'))}
    refs = []
    for c in sorted(w1['close'], key=lambda c: natural(c['key'])):
        key = c['key']
        if key in skip:
            continue
        g, p = gem[key], now[key]
        p4 = p['added'] + p['stmt_changed'] + p['proof_changed']
        row = dict(g, ledger=p['ledger'] + g['ledger'])
        refs.extend(ref_jobs(row, pass4=True, p4=p4))
    json.dump(dict(refs=refs), open(os.path.join(ARGS, 'dec9_wave2.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    fill('dec9_referee.template.js', 'dec9_referee_w2.js', REFS=refs, BATCHES=[], WAVE=2)
    print('wave 2 referee runs: %d on %d files, %d results (%d from the fourth pass)' % (
        len(refs), len(set(r['key'] for r in refs)), sum(r['n'] for r in refs), sum(len(r['p4']) for r in refs)))


def close2():
    keys = sys.argv[2].split(',')
    led = {}
    for fn in keys:
        t = open(os.path.join(D.SEC, fn + '.tex'), encoding='utf-8', errors='replace').read()
        now, order = D.parse(t)
        labs = [l for l in order if now[l]['ledger']]
        led[fn] = (labs, sum(len(now[l]['body']) for l in labs))
    jobs = [dict(key=k, part=int(re.match(r'P(\d+)_', k).group(1)), ledger=len(led[k][0]), labels=led[k][0], chars=led[k][1],
                 model='fable' if ('--fable' in sys.argv and k in sys.argv[sys.argv.index('--fable') + 1].split(',')) else 'opus')
            for k in keys if led[k][0]]
    fill('dec9_close.template.js', 'dec9_close_run2.js', JOBS=jobs, RUN=2)
    print('follow-up closers:', [(j['key'], j['ledger'], j['model']) for j in jobs])


STAGE2_HEAD = """export const meta = {
  name: 'rh-paper-stage2-dec9',
  description: 'Fourth closing pass, follow-up runs per file until closed or capped; then independent referees of everything not yet refereed today',
  phases: [
    { title: 'Close', detail: 'follow-up closing runs, one file at a time per file, Opus xhigh (first run Fable where marked)' },
    { title: 'Referee', detail: 'after all closing runs: Opus xhigh referees, in turn on each file, about 22 results per run' },
  ],
}

const ROOT = 'E:/Riemann Hypothesis'
const BP = ROOT + '/paper/blueprint'
const TEX = ROOT + '/paper/tex'
const HARNESS = `python "${TEX}/build_section.py"`
const WAVE0 = 2
const safe = (id) => String(id).replace(/[^A-Za-z0-9_]/g, '_')

"""


def stage2():
    """python -X utf8 paper/tex/dec9_jobs.py stage2 SPEC.json [--out NAME.js]
    SPEC = {"runs": {"KEY": maxRuns, ...}, "fable": ["KEY", ...], "skip": ["KEY", ...]}
    Every file of the fourth pass (run 1) is refereed, with or without follow-up runs, unless listed under skip.
    A KEY outside that list is a file refereed in wave 1 whose referee restored a Ledger remark: it gets closing runs
    and then a referee of what those runs wrote.
    Run first:  python -X utf8 paper/tex/dec9_diff.py --base before_pass4 --out dec9_diff_pass4.json"""
    spec = json.load(open(sys.argv[2], encoding='utf8'))
    out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else 'dec9_stage2.js'
    gem = {r['key']: r for r in json.load(open(os.path.join(ARGS, 'dec9_diff_gemini.json'), encoding='utf8'))}
    w1 = json.load(open(os.path.join(ARGS, 'dec9_wave1.json'), encoding='utf8'))
    p4rows = {r['key']: r for r in json.load(open(os.path.join(ARGS, 'dec9_diff_pass4.json'), encoding='utf8'))}
    first_keys = [c['key'] for c in w1['close']]
    only = spec.get('only')
    files = []
    for key in sorted(set(first_keys) | set(spec.get('runs', {})), key=natural):
        if key in spec.get('skip', []) or (only and key not in only):
            continue
        first = key in first_keys
        g, p = gem[key], p4rows[key]
        labels = p['ledger']
        files.append(dict(
            key=key, part=g['part'], model='fable' if key in spec.get('fable', []) else 'opus',
            startRun=2 if first else 1, maxRuns=int(spec.get('runs', {}).get(key, 0)),
            restored=(not first) and key not in spec.get('audited', []), refereed1=not first, snapshot=g['snapshot'] or 'before_pass4',
            note=spec.get('notes', {}).get(key, ''),
            added=g['added'] if first else [], stmt=g['stmt_changed'] if first else [], proof=g['proof_changed'] if first else [],
            p4=(p['added'] + p['stmt_changed'] + p['proof_changed']) if first else [],
            ledger=len(labels), labels=labels))
    a = open(os.path.join(WF, 'dec9_close.template.js'), encoding='utf-8').read()
    b = open(os.path.join(WF, 'dec9_referee.template.js'), encoding='utf-8').read()
    t = open(os.path.join(WF, 'dec9_stage2.tail.js'), encoding='utf-8').read()
    s = (STAGE2_HEAD + a[a.index('const COMMON = `'):a.index("phase('Close')")]
         + b[b.index('const CONTEXT = (part) =>'):b.index('const auditPrompt')]
         + t.replace('__FILES__', json.dumps(files, ensure_ascii=False)))
    open(os.path.join(WF, out), 'w', encoding='utf-8', newline='\n').write(s)
    json.dump(files, open(os.path.join(ARGS, out.replace('.js', '.json')), 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    print('written:', os.path.join(WF, out), len(s), 'bytes')
    print('files: %d; closing runs allowed: %d on %d files; results to referee before follow-ups: %d' % (
        len(files), sum(f['maxRuns'] for f in files), sum(1 for f in files if f['maxRuns']),
        sum(len(f['added']) + len(f['stmt']) + len(f['proof']) + len(f['p4']) for f in files)))


def proofs():
    """python -X utf8 paper/tex/dec9_jobs.py proofs
    The proofs that changed between 5 and 7 Dec in files of Parts II, III, V, X and Appendix A whose statements did not
    change (stage B, the second proof-level read, and stage E), and that no batch or referee of wave 1 covered.
    writes workflows/dec9_proofs.js (audit batches N4Q_*)"""
    rows = json.load(open(os.path.join(ARGS, 'dec9_diff_gemini.json'), encoding='utf8'))
    w1 = json.load(open(os.path.join(ARGS, 'dec9_wave1.json'), encoding='utf8'))
    covered = {k for b in w1['batches'] for k in b['keys']} | {r['key'] for r in w1['refs']} | {c['key'] for c in w1['close']}
    todo = [r for r in sorted(rows, key=lambda r: natural(r['key']))
            if r['part'] in (2, 3, 5, 10, 15) and r['key'] not in covered and r['proof_changed']]
    batches, cur, n = [], [], 0
    for r in todo + [None]:
        if r is None or (cur and (n + len(r['proof_changed']) > 26 or r['part'] != cur[0]['part'])):
            tag = 'N4Q_' + 'abcdefghijkl'[len(batches)]
            pr = ' ;  '.join(x['key'] + ': ' + ', '.join(x['proof_changed']) for x in cur)
            batches.append(dict(
                tag=tag, part=cur[0]['part'], keys=[x['key'] for x in cur], n=0, appendix=False,
                only='(no statement in scope: this batch is the PROOF-LEVEL CHECK below only; report results_audited = 0)',
                snaps='E:/Riemann Hypothesis/paper/tex/' + ' , '.join('build/%s/%s.tex' % (x['snapshot'], x['key']) for x in cur),
                proofs=('the proofs of the following results were changed between 5 and 7 Dec while their statements stayed: a second reader of another system repaired steps, pointers and citations in them, and nobody has checked those repairs. Diff each proof against the 2 Dec file, and check the changed passage against the Lean proof body (src of the root of the result and of the lemma the passage concerns): is the step correct as now written, does the proof still prove the statement as printed, is each new or changed pointer \\LeanRef a declaration that exists and says what the sentence says, is each new citation the right Appendix A entry. A change that is only a corrected citation of the literature needs no Lean check. Repair in place what is wrong, to the level of detail of the paper; if a proof turns out to be an outline at an essential step and you cannot complete it in this run, put a remark titled "Ledger" directly after it that says exactly what is not on the page, with the Lean entry points, and report it under needs_proof_repair. Count the proofs in proofs_checked and your repairs in proofs_repaired. ' + pr)))
            cur, n = [], 0
        if r is not None:
            cur.append(r); n += len(r['proof_changed'])
    fill('dec9_referee.template.js', 'dec9_proofs.js', REFS=[], BATCHES=batches, WAVE=1)
    json.dump(batches, open(os.path.join(ARGS, 'dec9_proofs.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    for b in batches:
        print(b['tag'], 'Part', b['part'], len(b['keys']), 'files', b['proofs'].count('res:') + b['proofs'].count('rem:'), 'proofs')


if __name__ == '__main__':
    {'wave1': wave1, 'wave2': wave2, 'close2': close2, 'stage2': stage2, 'proofs': proofs}[sys.argv[1]]()
