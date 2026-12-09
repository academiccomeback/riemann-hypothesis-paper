"""Save the first N pages of the built PDF as a small file.  py -3.12 dec9_frontpdf.py IN.pdf OUT.pdf N
Needs PyMuPDF: set PYTHONPATH to paper/tex/build/working_20261129/fitz_runtime."""
import sys
import fitz

src = fitz.open(sys.argv[1])
n = int(sys.argv[3])
out = fitz.open()
out.insert_pdf(src, from_page=0, to_page=n - 1)
out.save(sys.argv[2], garbage=4, deflate=True)
print('pages in source', src.page_count, '-> wrote', out.page_count, 'pages to', sys.argv[2])
