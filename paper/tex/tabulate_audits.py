#!/usr/bin/env python3
"""Per Part: verdicts of the statement audits, read from the tables of reviews/audit_<tag>.md and of the second-pass
referee reports reviews/closure/<key>.referee2.md (one table row per result).

  python -X utf8 tabulate_audits.py FA                 the audits of the Parts that had none (tags FA4_*, FA5_*, ...)
  python -X utf8 tabulate_audits.py C2P FA9_03 ...     any tag prefixes
  python -X utf8 tabulate_audits.py --json OUT.json FA C2P W2B
A row counts once per label; its Part is read from the label (res:P9.S4.R11 -> IX, res:A.5.7 -> A). The verdict is the
first of WRONG, DEVIATION, NOT CHECKED, EXACT found in the cells after the label cell and the Lean cell (the verdict
BEFORE repair where a table has two verdict columns).
"""
import io, os, re, sys, glob, json, collections

HERE = os.path.dirname(os.path.abspath(__file__))
REV = os.path.join(HERE, 'reviews')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
LAB = re.compile(r'(?:res|def|rem):[A-Za-z0-9_.\-]+')
ROMAN = {0: '0', 1: 'I', 2: 'II', 3: 'III', 4: 'IV', 5: 'V', 6: 'VI', 7: 'VII', 8: 'VIII', 9: 'IX', 10: 'X', 11: 'XI',
         12: 'XII', 13: 'XIII', 14: 'XIV', 15: 'A', 16: 'B-D'}
WRITER = {4: 'Carbon', 5: 'Carbon', 15: 'Carbon', 9: 'Hydrogen', 10: 'Hydrogen', 12: 'Hydrogen', 6: 'Opus'}   # the user, 2 Dec: the 'flash' subagents were Hydrogen, not Neon


ID = re.compile(r'(?:(?:res|def|rem):)?(P\d+\.S\d+\.[A-Za-z0-9_.\-]+|[ABCD]\.\d+(?:\.[0-9a-z]+)?)')   # with or without the "res:" prefix


def part_of_label(l):
    l = re.sub(r'^(?:res|def|rem):', '', l)
    m = re.match(r'P(\d+)\.', l)
    if m:
        return int(m.group(1))
    if l.startswith('A.'):
        return 15
    if re.match(r'[BCD]\.', l):
        return 16
    return None


def verdict(cells):
    for c in cells:
        u = c.upper()
        for v in ('NOT CHECKED', 'WRONG', 'DEVIATION', 'EXACT'):
            if v in u:
                return v
    return None


def rows(path):
    out = collections.OrderedDict()
    for ln in open(path, encoding='utf-8', errors='replace').read().splitlines():
        if not ln.lstrip().startswith('|'):
            continue
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        if len(cells) < 3:
            continue
        m = ID.search(cells[0].replace('`', ''))
        if not m:
            continue
        v = verdict(cells[2:4]) or verdict(cells[1:])
        lab = m.group(1).rstrip('.')
        if v and lab not in out:
            out[lab] = v
    return out


args = [a for a in sys.argv[1:] if not a.startswith('--')]
jout = None
if '--json' in sys.argv:
    jout = sys.argv[sys.argv.index('--json') + 1]
    args = [a for a in args if a != jout]
prefixes = args or ['FA']
files = []
for pre in prefixes:
    if pre == 'REF2':
        files += sorted(glob.glob(os.path.join(REV, 'closure', '*.referee2.md')))
    else:
        files += sorted(glob.glob(os.path.join(REV, 'audit_%s*.md' % pre)))
per = collections.defaultdict(collections.Counter)
by_tag = {}
for p in dict.fromkeys(files):
    r = rows(p)
    tag = os.path.basename(p)[:-3]
    by_tag[tag] = dict(collections.Counter(r.values()))
    for lab, v in r.items():
        n = part_of_label(lab)
        per[n][v] += 1
print('reports read:', len(by_tag))
print('%-5s %-8s %8s %6s %10s %6s %12s %10s %8s' % ('Part', 'writer', 'audited', 'exact', 'deviation', 'wrong', 'not checked', 'corrected', 'rate'))
tot = collections.Counter()
table = []
for n in sorted(per, key=lambda x: (x is None, x)):
    c = per[n]
    a = sum(c.values())
    corr = c['DEVIATION'] + c['WRONG']
    tot.update(c)
    table.append({'part': ROMAN.get(n, '?'), 'writer': WRITER.get(n, ''), 'audited': a, 'exact': c['EXACT'], 'deviation': c['DEVIATION'],
                  'wrong': c['WRONG'], 'not_checked': c['NOT CHECKED'], 'corrected': corr})
    print('%-5s %-8s %8d %6d %10d %6d %12d %10d %7.1f%%' % (ROMAN.get(n, '?'), WRITER.get(n, ''), a, c['EXACT'], c['DEVIATION'], c['WRONG'], c['NOT CHECKED'], corr, 100.0 * corr / max(1, a)))
a = sum(tot.values())
print('%-5s %-8s %8d %6d %10d %6d %12d %10d %7.1f%%' % ('all', '', a, tot['EXACT'], tot['DEVIATION'], tot['WRONG'], tot['NOT CHECKED'], tot['DEVIATION'] + tot['WRONG'], 100.0 * (tot['DEVIATION'] + tot['WRONG']) / max(1, a)))
for w in ('Carbon', 'Hydrogen', 'Opus'):
    rs = [t for t in table if t['writer'] == w]
    if rs:
        A = sum(t['audited'] for t in rs); C = sum(t['corrected'] for t in rs); W = sum(t['wrong'] for t in rs)
        print('written by %-8s: Parts %-14s audited %4d, corrected %3d (%.1f%%), of which wrong %d' % (w, ', '.join(t['part'] for t in rs), A, C, 100.0 * C / max(1, A), W))
if jout:
    json.dump({'by_part': table, 'by_report': by_tag}, open(jout, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
