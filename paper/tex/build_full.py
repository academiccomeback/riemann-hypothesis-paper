#!/usr/bin/env python3
"""Build the WHOLE paper: every file of paper/tex/sections in blueprint order (Parts 0 to XIV, Appendix A, Appendices
B to D), one PDF.

  python -X utf8 "E:/Riemann Hypothesis/paper/tex/build_full.py" [--name full] [--front paper/tex/front_full.tex]
                                                              [--out paper/out/paper.pdf] [--no-finish] [--parts 0,1,15]

Steps: (1) build_standalone.py over all keys in natural order (it prints pages, undefined references, undefined control
sequences, overfull boxes); (2) unless --no-finish: the pages on which typeset material runs past the paper edge are
widened so that nothing is cut off (the method of the working manuscript of 29 Nov 2026), and the file is saved
compressed. Step (2) needs PyMuPDF, which is on disk only for Python 3.12:
paper/tex/build/working_20261129/fitz_runtime (run through "py -3.12"). Without it the unfinished PDF is copied.
--parts builds only those Parts (a test build; references to the other Parts are then printed as words).
"""
import io, os, re, sys, glob, shutil, subprocess

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
RUNTIME = os.path.join(HERE, 'build', 'working_20261129', 'fitz_runtime')

FINISH = r'''
import sys
import pymupdf as p
src, dst = sys.argv[1], sys.argv[2]
d = p.open(src)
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
    if '--no-finish' in sys.argv or not os.path.isdir(RUNTIME):
        shutil.copyfile(raw, out)
        print('copied WITHOUT the finishing step to', out, os.path.getsize(out), 'bytes')
        return 0
    script = os.path.join(HERE, 'build', name, 'finish_pdf.py')
    open(script, 'w', encoding='utf-8').write(FINISH)
    env = dict(os.environ, PYTHONPATH=RUNTIME)
    r = subprocess.run(['py', '-3.12', script, raw, out], env=env)
    if r.returncode != 0:
        shutil.copyfile(raw, out)
        print('finishing step failed; copied the unfinished PDF to', out)
        return 0
    print('written', out, os.path.getsize(out), 'bytes')
    return 0


if __name__ == '__main__':
    sys.exit(main())
