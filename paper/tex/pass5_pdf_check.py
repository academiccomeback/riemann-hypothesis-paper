"""Check navigation and text extents on every page of a built manuscript.

Run with Python 3.12 and the same PyMuPDF runtime as build_full.py.
Pass a PDF and optionally the name of a JSON report. No PDF is modified.
"""
import collections
import hashlib
import json
import sys
from pathlib import Path

import pymupdf as pdf

source = Path(sys.argv[1])
pdf.TOOLS.mupdf_display_errors(False)
pdf.TOOLS.mupdf_display_warnings(False)
doc = pdf.open(str(source))
n = len(doc)
toc = doc.get_toc()
names = doc.resolve_names()
issues = collections.defaultdict(list)
stats = collections.Counter()
sizes = collections.Counter()
margin = [float("inf")] * 4
for name, dest in names.items():
    if not 0 <= dest.get("page", -1) < n:
        issues["invalid_destinations"].append(name)
for level, title, page in toc:
    if not 1 <= page <= n or not title.strip() or "\ufffd" in title:
        issues["bookmarks"].append((level, title, page))
for page in doc:
    i = page.number + 1
    w, h = page.rect.width, page.rect.height
    sizes[(round(w, 1), round(h, 1))] += 1
    boxes = [r for kind, r in page.get_bboxlog()
             if kind in ("fill-text", "stroke-text", "fill-image")]
    if boxes:
        x0, y0, x1, y1 = zip(*boxes)
        extents = (min(x0), min(y0), w-max(x1), h-max(y1))
        margin = [min(a,b) for a,b in zip(margin, extents)]
        if min(extents) < -0.1:
            issues["clipped_pages"].append((i, extents))
    else:
        issues["blank_pages"].append(i)
    for link in page.get_links():
        if "uri" in link:
            stats["external_links"] += 1
            continue
        stats["internal_links"] += 1
        dest = link.get("nameddest")
        j = link.get("page", -1)
        if not 0 <= j < n or (dest and names.get(dest, {}).get("page") != j):
            issues["links"].append((i, dest, j))
        if not page.rect.intersects(link["from"]):
            issues["links_outside_page"].append((i, dest))
report = {
    "sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
    "bytes": source.stat().st_size, "title": doc.metadata.get("title"),
    "pages": n, "bookmarks": len(toc), "top_level": sum(t[0]==1 for t in toc),
    "named_destinations": len(names), **stats,
    "page_sizes_pt": {str(k): v for k,v in sizes.items()},
    "min_margins_pt_left_top_right_bottom": [round(x,2) for x in margin],
    "issue_counts": {k:len(v) for k,v in issues.items()},
    "examples": {k:v[:10] for k,v in issues.items()}
}
doc.close()
s = json.dumps(report, indent=2, ensure_ascii=False)
print(s)
if len(sys.argv) > 2:
    Path(sys.argv[2]).write_text(s+"\n", encoding="utf8")
sys.exit(1 if issues else 0)
