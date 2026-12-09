#!/usr/bin/env python3
"""Appendix B was made before the closing pass and cites some Ledger remarks by label. Where the closing pass removed
such a remark, the \\cref is replaced by words. Rerun after any pass that removes Ledger remarks.

  python -X utf8 fix_removed_ledger_refs.py        (edits sections/P16_S13_a.tex, P16_S13_b.tex, P16_S14.tex in place)
"""
import io, os, re, sys, glob

HERE = os.path.dirname(os.path.abspath(__file__))
SEC = os.path.join(HERE, 'sections')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
labels = set()
for p in glob.glob(os.path.join(SEC, '*.tex')):
    labels.update(re.findall(r'\\label\{([^}]*)\}', open(p, encoding='utf-8', errors='replace').read()))
REF = re.compile(r'\\([cC]ref)\{([^}]*)\}')
total = 0
for key in ('P16_S13_a', 'P16_S13_b', 'P16_S14'):
    p = os.path.join(SEC, key + '.tex')
    s = open(p, encoding='utf-8', newline='').read()
    n = [0]

    def repl(m):
        labs = [x.strip() for x in m.group(2).split(',') if x.strip()]
        gone = [x for x in labs if x not in labels]
        if not gone:
            return m.group(0)
        keep = [x for x in labs if x in labels]
        n[0] += len(gone)
        words = ', '.join('the Ledger remark formerly labelled \\texttt{%s} (resolved in the closing pass)' % g.replace('_', '\\_') for g in gone)
        return (('\\%s{%s}, ' % (m.group(1), ','.join(keep))) if keep else '') + words

    t = REF.sub(repl, s)
    if n[0]:
        open(p, 'w', encoding='utf-8', newline='').write(t)
    print(key, 'references replaced by words:', n[0])
    total += n[0]
print('total', total)
