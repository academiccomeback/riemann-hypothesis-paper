#!/usr/bin/env python3
"""Index of every label of the paper: paper/tex/reviews/label_index.tsv

One line per label of kind res:, def:, rem: found in paper/tex/sections/*.tex:
    label <TAB> file key <TAB> environment <TAB> title of the environment (may be empty)

Use it to find where an object or a result of another Part is defined or proved:
    grep -i "res:P10.S3" reviews/label_index.tsv        grep -i "period ring" reviews/label_index.tsv

Usage:  python -X utf8 label_index.py
"""
import io, os, re, sys, glob

HERE = os.path.dirname(os.path.abspath(__file__))
SEC = os.path.join(HERE, 'sections')
OUT = os.path.join(HERE, 'reviews', 'label_index.tsv')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

ENVS = 'theorem|proposition|lemma|corollary|definition|construction|remark'
BEGIN = re.compile(r'\\begin\{(' + ENVS + r')\}(\[)?')
LABEL = re.compile(r'\\label\{((?:res|def|rem):[^}]*)\}')


def natural(key):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', key)]


def title_at(src, pos):
    """src[pos] is the '[' that opens an optional argument: return its balanced content."""
    depth, i, out = 0, pos, []
    while i < len(src):
        c = src[i]
        if c == '[' and depth == 0 and i == pos:
            i += 1
            continue
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
        elif c == ']' and depth <= 0:
            break
        out.append(c)
        i += 1
        if i - pos > 400:
            break
    return re.sub(r'\s+', ' ', ''.join(out)).strip()


rows, seen, dup = [], {}, []
for path in sorted(glob.glob(os.path.join(SEC, '*.tex')), key=lambda p: natural(os.path.basename(p))):
    key = os.path.basename(path)[:-4]
    src = open(path, encoding='utf-8', errors='replace').read()
    begins = [(m.start(), m.group(1), title_at(src, m.end() - 1) if m.group(2) else '') for m in BEGIN.finditer(src)]
    bi = 0
    for m in LABEL.finditer(src):
        while bi + 1 < len(begins) and begins[bi + 1][0] < m.start():
            bi += 1
        env, title = '', ''
        if begins and begins[bi][0] < m.start() and m.start() - begins[bi][0] < 700:
            env, title = begins[bi][1], begins[bi][2]
        lab = m.group(1)
        if lab in seen:
            dup.append((lab, seen[lab], key))
        seen[lab] = key
        rows.append((lab, key, env, title))

with open(OUT, 'w', encoding='utf-8') as f:
    f.write('label\tfile\tenvironment\ttitle\n')
    for r in rows:
        f.write('\t'.join(r) + '\n')
print('labels:', len(rows), 'written:', OUT)
print('duplicate labels:', len(dup))
for d in dup[:40]:
    print('  ', d)
