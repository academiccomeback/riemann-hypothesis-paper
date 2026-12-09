"""Render pages of the built PDF to PNG, and print basic facts.  py -3.12 dec9_peek.py PDF OUTDIR PAGE [PAGE ...]
Needs PyMuPDF: set PYTHONPATH to paper/tex/build/working_20261129/fitz_runtime."""
import os, sys
import fitz

pdf, outdir = sys.argv[1], sys.argv[2]
os.makedirs(outdir, exist_ok=True)
doc = fitz.open(pdf)
print('pages', doc.page_count)
for a in sys.argv[3:]:
    n = int(a)
    page = doc[n - 1]
    pix = page.get_pixmap(dpi=70)
    out = os.path.join(outdir, 'page_%05d.png' % n)
    pix.save(out)
    print(n, out, len(page.get_text()), 'chars')
