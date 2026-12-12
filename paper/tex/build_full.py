#!/usr/bin/env python3
"""Build all parts and appendices with Tectonic.

    python -X utf8 paper/tex/build_full.py [--out book.pdf] [--name full]

Set TECTONIC to the executable if it is not on PATH. PyMuPDF is used to
compress the PDF, set its metadata and check the page bounds. Pass --no-finish
to keep the original compiler output. The default destination is
paper/out/paper.pdf. Use --parts 0,1,15 to test a selection of parts.
"""
import importlib.util
import io, os, re, sys, glob, shutil, subprocess

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))


FINISH = r'''
import sys
import pymupdf as p
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from pdf_navigation import fix_navigation
src, dst = sys.argv[1], sys.argv[2]
d = p.open(src)
metadata = d.metadata
metadata.update(title='The Lean proof of the Riemann hypothesis',
                subject='An exposition in ordinary mathematics (12 December 2026)',
                keywords='Riemann hypothesis, Dirichlet L-functions, Lean 4')
d.set_metadata(metadata)
changes=fix_navigation(d)
print('Aligned %d anchors including %d across a page break.' % (len(changes),sum(r['before']!=r['after'] for r in changes)))
wide = 0
for page in d:
    boxes = [rect for kind, rect in page.get_bboxlog() if kind in ('fill-text', 'stroke-text', 'fill-image') and all(abs(x) < 100000 for x in rect)]
    if not boxes:
        continue
    xmin = min(r[0] for r in boxes); xmax = max(r[2] for r in boxes)
    if xmin < 1 or xmax > 611:
        rect = page.mediabox
        page.set_mediabox(p.Rect(min(0, xmin - 16), rect.y0, max(612, xmax + 16), rect.y1)); wide += 1
d.save(dst, garbage=1, deflate=True, use_objstms=1)
d.close()
d = p.open(dst)
toc = d.get_toc()
print('finished: pages %d, widened pages %d, bookmarks %d (top level %d)' % (len(d), wide, len(toc), len([x for x in toc if x[0] == 1])))
'''


def natural(key):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', key)]


def opt(name, default=None):
    if name in sys.argv:
        return sys.argv[sys.argv.index(name) + 1]
    return default


def main():
    name = opt('--name', 'full')
    if not re.fullmatch(r'[A-Za-z0-9_-][A-Za-z0-9_.-]*', name):
        sys.exit('Invalid build directory name')
    front = opt('--front', os.path.join(HERE, 'front_full.tex'))
    out = os.path.abspath(opt('--out', os.path.join(ROOT, 'paper', 'out', 'paper.pdf')))
    parts = opt('--parts')
    parts = set(int(x) for x in parts.split(',')) if parts else None
    keys = sorted((os.path.basename(p)[:-4] for p in glob.glob(os.path.join(HERE, 'sections', '*.tex'))), key=natural)
    if parts is not None:
        keys = [k for k in keys if int(re.match(r'P(\d+)_', k).group(1)) in parts]
    print('files:', len(keys))
    raw = os.path.join(HERE, 'build', name, 'main.pdf')
    cmd = [sys.executable, '-X', 'utf8', os.path.join(HERE, 'build_standalone.py'), '--name', name, '--toc']
    if front and os.path.isfile(front):
        cmd += ['--front', front]
    r = subprocess.run(cmd + keys)
    if r.returncode != 0 or not os.path.isfile(raw):
        print('BUILD FAILED')
        return 1
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if '--no-finish' in sys.argv or importlib.util.find_spec("pymupdf") is None:
        shutil.copyfile(raw, out)
        print('copied WITHOUT the finishing step to', out, os.path.getsize(out), 'bytes')
        return 0
    script = os.path.join(HERE, 'build', name, 'finish_pdf.py')
    open(script, 'w', encoding='utf-8').write(FINISH)
    r = subprocess.run([sys.executable, script, raw, out])
    if r.returncode != 0:
        shutil.copyfile(raw, out)
        print('finishing step failed. Copied the unfinished PDF to', out)
        return 1
    print('written', out, os.path.getsize(out), 'bytes')
    return 0


if __name__ == '__main__':
    sys.exit(main())
