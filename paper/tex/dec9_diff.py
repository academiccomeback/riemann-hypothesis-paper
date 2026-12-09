#!/usr/bin/env python
"""What changed in each section file since the edition of 2 December 2026.

For every section file, the earliest snapshot among the Gemini stage folders
(build/before_pass3, before_stageB, before_stageC, before_stageD, before_stageE,
before_stageF) is the file as it stood in the edition of 2 December. Each numbered
environment with a label is compared with that snapshot:
  added          the label did not exist
  stmt_changed   the environment body differs
  proof_changed  the body is the same, the proof that follows differs
Writes paper/workflows/args/dec9_diff.json and prints a table.
Run from the project root:  python -X utf8 paper/tex/dec9_diff.py
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TEX = os.path.join(ROOT, 'paper', 'tex')
SEC = os.path.join(TEX, 'sections')
SNAPS = ['before_pass3', 'before_stageB', 'before_stageC', 'before_stageD', 'before_stageE', 'before_stageF']
ENVS = ['theorem', 'proposition', 'lemma', 'corollary', 'definition', 'construction', 'remark']
BEGIN = re.compile(r'\\begin\{(' + '|'.join(ENVS) + r')\}')
LABEL = re.compile(r'\\label\{([^}]+)\}')
WS = re.compile(r'\s+')


def norm(s):
    return WS.sub(' ', s).strip()


def parse(text):
    """label -> dict(env, title, body, proof, ledger)"""
    out = {}
    order = []
    pos = 0
    items = []
    while True:
        m = BEGIN.search(text, pos)
        if not m:
            break
        env = m.group(1)
        end = text.find('\\end{' + env + '}', m.end())
        if end < 0:
            break
        body = text[m.end():end]
        items.append((m.start(), end + len('\\end{' + env + '}'), env, body))
        pos = end
    for i, (a, b, env, body) in enumerate(items):
        lm = LABEL.search(body)
        if not lm:
            continue
        label = lm.group(1)
        nxt = items[i + 1][0] if i + 1 < len(items) else len(text)
        between = text[b:nxt]
        pm = re.search(r'\\begin\{proof\}', between)
        proof = ''
        if pm:
            pe = between.rfind('\\end{proof}')
            proof = between[pm.start():pe] if pe > pm.start() else between[pm.start():]
        tm = re.match(r'\s*\[((?:[^\[\]]|\[[^\]]*\])*)\]', body)
        title = tm.group(1) if tm else ''
        out[label] = dict(env=env, title=title, body=norm(body), proof=norm(proof),
                          ledger=(env == 'remark' and 'Ledger' in title))
        order.append(label)
    return out, order


def earliest_snapshot(key):
    for s in SNAPS:
        p = os.path.join(TEX, 'build', s, key + '.tex')
        if os.path.exists(p):
            return s, p
    return None, None


def main():
    global SNAPS
    out_name = 'dec9_diff.json'
    if '--base' in sys.argv:        # compare with ONE snapshot folder under build/ instead of the 2 Dec state
        SNAPS = [sys.argv[sys.argv.index('--base') + 1]]
    if '--out' in sys.argv:
        out_name = sys.argv[sys.argv.index('--out') + 1]
    rows = []
    for fn in sorted(os.listdir(SEC)):
        if not fn.endswith('.tex'):
            continue
        key = fn[:-4]
        m = re.match(r'P(\d+)_', key)
        part = int(m.group(1)) if m else -1
        now_text = open(os.path.join(SEC, fn), encoding='utf-8', errors='replace').read()
        now, order = parse(now_text)
        snap, sp = earliest_snapshot(key)
        row = dict(key=key, part=part, results=len(now), chars=len(now_text), snapshot=snap,
                   ledger=[l for l in order if now[l]['ledger']])
        if sp is None:
            row.update(touched=False, added=[], stmt_changed=[], proof_changed=[], removed=[], chars_before=len(now_text))
        else:
            old_text = open(sp, encoding='utf-8', errors='replace').read()
            old, _ = parse(old_text)
            added = [l for l in order if l not in old]
            stmt = [l for l in order if l in old and old[l]['body'] != now[l]['body']]
            proof = [l for l in order if l in old and old[l]['body'] == now[l]['body'] and old[l]['proof'] != now[l]['proof']]
            removed = [l for l in old if l not in now]
            row.update(touched=(old_text != now_text), added=added, stmt_changed=stmt, proof_changed=proof,
                       removed=removed, chars_before=len(old_text))
        rows.append(row)
    outp = os.path.join(ROOT, 'paper', 'workflows', 'args', out_name)
    json.dump(rows, open(outp, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    tot = dict(files=0, added=0, stmt=0, proof=0, removed=0, ledger=0)
    by_part = {}
    for r in rows:
        if not r['touched']:
            continue
        tot['files'] += 1
        p = by_part.setdefault(r['part'], dict(files=0, added=0, stmt=0, proof=0, removed=0, ledger=0, dchars=0))
        p['files'] += 1
        for k, f in (('added', 'added'), ('stmt', 'stmt_changed'), ('proof', 'proof_changed'), ('removed', 'removed'), ('ledger', 'ledger')):
            p[k] += len(r[f]); tot[k] += len(r[f])
        p['dchars'] += r['chars'] - r['chars_before']
    print('Part  files  added  stmt_changed  proof_changed  removed  ledger_now  chars_added')
    for part in sorted(by_part):
        p = by_part[part]
        print('%4d  %5d  %5d  %12d  %13d  %7d  %10d  %11d' % (part, p['files'], p['added'], p['stmt'], p['proof'], p['removed'], p['ledger'], p['dchars']))
    print(' all  %5d  %5d  %12d  %13d  %7d  %10d' % (tot['files'], tot['added'], tot['stmt'], tot['proof'], tot['removed'], tot['ledger']))
    print('untouched files with a snapshot:', sum(1 for r in rows if r['snapshot'] and not r['touched']),
          '; files with no snapshot:', sum(1 for r in rows if not r['snapshot']))
    print('written:', outp)


if __name__ == '__main__':
    main()
