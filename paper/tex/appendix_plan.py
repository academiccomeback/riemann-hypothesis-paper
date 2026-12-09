#!/usr/bin/env python3
"""Appendix A merge plan: gather the classifications build/scratch_appx/classified_<i>.json into one list per
Appendix A section.

  python -X utf8 appendix_plan.py [--titles N]

Writes build/scratch_appx/plan_section_<n>.json (n = 1..12): the records with kind "entry", "amend" or "lean" that no
existing entry covers, each with the chunk file that holds the full text of the proposal; records covered by an
existing entry and "pointer" records go to build/scratch_appx/plan_covered.json (the places of use cite the existing
entry). --titles N prints the titles of section N.
"""
import io, os, re, sys, json, glob, collections

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(HERE, 'build', 'scratch_appx')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
man = json.load(open(os.path.join(S, 'manifest.json'), encoding='utf-8'))
chunk_of = {h[4:] if h.startswith('### ') else h: v['chunk'] for h, v in man.items()}
per, covered, bad = collections.defaultdict(list), [], 0
for p in sorted(glob.glob(os.path.join(S, 'classified_*.json'))):
    for r in json.load(open(p, encoding='utf-8')):
        src = str(r.get('src', '')).replace('### ', '').strip()
        r['src'] = src
        r['chunk_file'] = 'requests_chunk_%s.md' % chunk_of.get(src, '?')
        try:
            n = int(r.get('section'))
        except Exception:
            n = 0
        if r.get('kind') == 'pointer' or (r.get('existing') or '').strip():
            covered.append(r)
        elif 1 <= n <= 12:
            per[n].append(r)
        else:
            bad += 1
for n in range(1, 13):
    json.dump(per.get(n, []), open(os.path.join(S, 'plan_section_%d.json' % n), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
json.dump(covered, open(os.path.join(S, 'plan_covered.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('to write:', sum(len(v) for v in per.values()), '| covered or pointer:', len(covered), '| unplaced:', bad)
for n in range(1, 13):
    v = per.get(n, [])
    k = collections.Counter(r.get('kind') for r in v)
    print('  A.%-2d %3d records  %s  dup-marked %d  from %d files' % (n, len(v), dict(k), sum(1 for r in v if (r.get('same_as') or '').strip()), len({r['src'] for r in v})))
if '--titles' in sys.argv:
    n = int(sys.argv[sys.argv.index('--titles') + 1])
    for r in per.get(n, []):
        print('   -', r['src'], '#%s' % r.get('no'), '|', r.get('kind'), '|', r.get('title'), '|', (r.get('note') or '')[:90])
