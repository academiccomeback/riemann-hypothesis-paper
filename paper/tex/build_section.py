"""Compile one or more BODY-ONLY section files of the paper into a standalone PDF, to check that they build.

  python "E:/Riemann Hypothesis/paper/tex/build_section.py" FILE.tex [FILE2.tex ...] [--name NAME]

Each FILE contains only body LaTeX (sections, numbered results, proofs). The harness wraps the files with the shared
preamble (preamble.tex + macros.tex), compiles with Tectonic in  paper/tex/build/<NAME>/  (NAME defaults to the stem of
the first file) and prints: OK or FAILED, the page count, every TeX error with its context, and counts of warnings.
Undefined references to results of OTHER sections are expected when a section is compiled alone and are only counted.
Never edits the input files.
"""
import sys, os, re, shutil, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
TECTONIC = os.path.join(os.path.dirname(os.path.dirname(HERE)), "tools", "tectonic", "tectonic.exe")


def main():
    args = sys.argv[1:]
    name = None
    if "--name" in args:
        i = args.index("--name")
        name = args[i + 1]
        del args[i:i + 2]
    if not args:
        print(__doc__)
        return 2
    files = [os.path.abspath(a) for a in args]
    for f in files:
        if not os.path.isfile(f):
            print("no such file:", f)
            return 2
    name = name or os.path.splitext(os.path.basename(files[0]))[0]
    name = re.sub(r"[^A-Za-z0-9_.-]", "_", name)
    out = os.path.join(HERE, "build", name)
    os.makedirs(out, exist_ok=True)
    for aux in ("preamble.tex", "macros.tex"):
        shutil.copyfile(os.path.join(HERE, aux), os.path.join(out, aux))
    inputs = []
    for k, f in enumerate(files):
        dst = "body%d.tex" % k
        shutil.copyfile(f, os.path.join(out, dst))
        inputs.append("\\input{body%d}" % k)
    with open(os.path.join(out, "main.tex"), "w", encoding="utf-8") as fh:
        fh.write("\\documentclass[11pt]{amsart}\n\\input{preamble}\n\\begin{document}\n" + "\n".join(inputs) + "\n\\end{document}\n")
    p = subprocess.run([TECTONIC, "-X", "compile", "main.tex", "--keep-logs", "--keep-intermediates"], cwd=out, capture_output=True, text=True, encoding="utf-8", errors="replace")
    log = ""
    lp = os.path.join(out, "main.log")
    if os.path.exists(lp):
        log = open(lp, encoding="utf-8", errors="replace").read()
    pdf = os.path.join(out, "main.pdf")
    ok = p.returncode == 0 and os.path.exists(pdf)
    m = re.search(r"Output written on .*?\((\d+) pages?", log)
    print("%s  %s  pages=%s  pdf=%s" % ("OK" if ok else "FAILED", name, m.group(1) if m else "?", pdf if ok else "-"))
    lines = log.split("\n")
    errs = [i for i, l in enumerate(lines) if l.startswith("!")]
    for i in errs[:12]:
        print("  ERROR:", " | ".join(x.strip() for x in lines[i:i + 6] if x.strip())[:500])
    if not ok and not errs:
        print("  tectonic said:", (p.stderr or p.stdout)[-1500:])
    undef_ref = len(re.findall(r"Reference `[^']*' on page", log))
    undef_cs = len(re.findall(r"Undefined control sequence", log))
    multi = sorted(set(re.findall(r"Label `([^']*)' multiply defined", log)))
    over = [float(x) for x in re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log)]
    print("  undefined references (expected for other sections): %d | undefined control sequences: %d | multiply defined labels: %d %s | overfull boxes > 10pt: %d (max %.0fpt)" % (
        undef_ref, undef_cs, len(multi), multi[:6] if multi else "", sum(1 for x in over if x > 10), max(over) if over else 0))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
