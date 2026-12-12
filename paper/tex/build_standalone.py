"""Build a STAND-ALONE PDF of some section files of the paper (an installment released before the whole paper exists).

  python paper/tex/build_standalone.py --name NAME [--front FRONT.tex] [--out FILE.pdf] [--toc] KEY [KEY ...]

KEY = stem of a file in paper/tex/sections (for example P0_S1). The section files are NOT edited. In build copies, every
\\cref / \\Cref to a numbered result that is not defined in the given files is replaced by words: the Part and the title
of that result, taken from paper/blueprint/results_part<N>.jsonl (for example: Part III (Theorem ``The master
inequality'')). References to results inside the installment stay live. FRONT.tex is body LaTeX printed before the first
section (title page, what the document is). The PDF is written to paper/tex/build/<NAME>/main.pdf and copied to --out.
Prints the page count, the number of references replaced per Part, and every reference it could not resolve.
"""
import sys, os, re, json, glob, shutil, subprocess, collections, io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BP = os.path.join(ROOT, "paper", "blueprint")
TECTONIC = os.environ.get("TECTONIC") or shutil.which("tectonic") or os.path.join(ROOT, "tools", "tectonic", "tectonic.exe")
ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V", 6: "VI", 7: "VII", 8: "VIII", 9: "IX", 10: "X", 11: "XI", 12: "XII",
         13: "XIII", 14: "XIV"}


def part_name(n):
    if n == 0:
        return "Part~0"
    if n in ROMAN:
        return "Part~" + ROMAN[n]
    if n == 15:
        return "Appendix~A of the full paper"
    return "the appendices of the full paper"


def load_blueprint():
    bp = {}
    for f in glob.glob(os.path.join(BP, "results_part*.jsonl")):
        for line in open(f, encoding="utf-8"):
            line = line.strip()
            if line:
                u = json.loads(line)
                bp[u["id"]] = u
    return bp


def clean_title(t):
    t = (t or "").strip().rstrip(".")
    t = re.sub(r"(?<!\\)([&%#])", r"\\\1", t)
    for a, b in (("–", "--"), ("—", "---"), ("’", "'"), ("‘", "`"), ("“", "``"), ("”", "''")):
        t = t.replace(a, b)
    return t


def describe(rid, bp):
    """Words for a result outside the installment; None if unknown."""
    u = bp.get(rid)
    sub = None
    if u is None:
        m = re.match(r"^(.*?)\.(L|D)\d+[a-z]?(?:\..*)?$", rid)
        base = m.group(1) if m else re.sub(r"\.[A-Za-z]+$", "", rid)
        u = bp.get(base)
        if u is None:
            return None
        sub = "a lemma within the" if (m and m.group(2) == "L") else ("a definition within the" if m else "a remark on the")
    kind = (u.get("kind") or "result").lower()
    title = clean_title(u.get("title"))
    n = u.get("part")
    if rid.startswith("A.") or n == 15:
        return "entry %s of Appendix~A of the full paper (``%s'')" % (u["id"], title)
    where = part_name(n)
    if sub:
        return "%s (%s %s ``%s'')" % (where, sub, kind, title)
    return "%s (%s ``%s'')" % (where, kind.capitalize(), title)


def join_words(items):
    if len(items) == 1:
        return items[0]
    return ", ".join(items[:-1]) + " and " + items[-1]


def break_lean_names(text):
    """Offer breakpoints in printed Lean names without changing the source or links."""
    def typeset(m):
        # Limit to simple arguments, skipping commands such as \cref and \label.
        arg = re.sub(r"(?<=[A-Za-z0-9])\.(?=[a-zA-Z])", lambda _: r".\allowbreak{}", m[2])
        arg = re.sub(r"\\_(?=[a-zA-Z0-9])", lambda _: r"\_\allowbreak{}", arg)
        return m[1] + arg + "}"
    clean = r"(?:[^{}\\]|\\[_.']|\\allowbreak(?:\{\}| )|\\(?:rho|kappa|zeta|ell|par)\b)*"
    return re.sub(r"(\\(?:Lean|LeanRef|texttt)\{)(" + clean + r")\}", typeset, text)


def typeset_headings(text):
    """Give mathematical headings readable Unicode PDF outlines."""
    names = {
        r"$\sigma$": "σ", r"$\ell$": "ℓ", r"$\leftrightarrow$": "↔",
        r"$M_u$": "M_u", r"$L_\eta$": "L_η", r"$_T$": "_T",
        r"$\GL_{\mathsf m+2}(\C)$": "GL(m+2, C)",
    }

    def heading(m):
        def replace_token(token):
            raw = token[0]
            if raw.startswith(r"\cref"):
                plain = "the comparison of cocycles"
            else:
                plain = names.get(raw, raw[1:-1])
                if "\\" in plain:
                    return raw
            return r"\texorpdfstring{" + raw + "}{" + plain.replace("_", r"\_") + "}"

        if r"\texorpdfstring" in m[0]:
            return m[0]
        return re.sub(r"\$[^$\n]+\$|\\cref\{res:P10\.S5\.R05\.L8\}", replace_token, m[0])
    text = re.sub(r"^\\(?:sub)*section\*?\{[^\n]+", heading, text, flags=re.M)
    # Let amsthm place its end mark after displays it cannot tag.
    return re.sub(r"\\qedhere(?=\s*\\end\{(?:aligned|multline\*)\})", "", text)


def main():
    args = sys.argv[1:]
    opt = {"--name": None, "--front": None, "--out": None}
    for k in list(opt):
        if k in args:
            i = args.index(k)
            opt[k] = args[i + 1]
            del args[i:i + 2]
    toc = "--toc" in args
    if toc:
        args.remove("--toc")
    keys = args
    if not keys or not opt["--name"]:
        print(__doc__)
        return 2
    name = re.sub(r"[^A-Za-z0-9_.-]", "_", opt["--name"])
    out = os.path.join(HERE, "build", name)
    os.makedirs(out, exist_ok=True)
    bodies = {}
    for k in keys:
        p = os.path.join(HERE, "sections", k + ".tex")
        if not os.path.isfile(p):
            print("no such section file:", p)
            return 2
        bodies[k] = open(p, encoding="utf-8").read()
    inside = set()
    for s in bodies.values():
        inside.update(re.findall(r"\\label\{([^}]*)\}", s))
    bp = load_blueprint()
    replaced = collections.Counter()
    unresolved = collections.Counter()
    other_undefined = collections.Counter()
    doubled = [0]
    prev_part = [None]
    # The public sources carry their own part titles.
    ptitles = {k:clean_title(t) for k,t in enumerate([
        'Introduction and conventions',
        'From a one-sided prime count to the Riemann hypothesis',
        'Hosts',
        'The skeleton: slopes of hermitian lattices and the master inequality',
        'Theta correspondence for unitary groups: the toolkit and Theorem K',
        'Three computations: periods, norms, masses',
        'The theta chain',
        'The CM theta kernel at inert primes: the gain link and the integrality of column periods',
        'Near-orthogonality of the columns',
        'Arithmetic geometry of unitary Shimura varieties: the covolume bound',
        'Galois representations: admissible local maps and Theorem G',
        'Congruence lengths at twisted places',
        'The weak Vandiver bound',
        'Division',
        'Assembly',
    ])}
    ptitles.setdefault(15, "Classical results in the form used")

    def repl(m):
        cmd, labs = m.group(1), [x.strip() for x in m.group(2).split(",") if x.strip()]
        keep = [x for x in labs if x in inside]
        outside = [x for x in labs if x not in inside]
        if not outside:
            return m.group(0)
        words = []
        for lab in outside:
            if lab.startswith("res:"):
                d = describe(lab[4:], bp)
                if d is None:
                    unresolved[lab] += 1
                    d = "a result of another Part of the full paper"
                else:
                    mm = re.match(r"^P(\d+)\.", lab[4:])
                    replaced[("Part " + (ROMAN.get(int(mm.group(1)), mm.group(1)))) if mm else "Appendix A"] += 1
                words.append(d)
            else:
                other_undefined[lab] += 1
                words.append("a passage of another Part of the full paper")
        parts = ([("\\%s{%s}" % (cmd, ",".join(keep)))] if keep else []) + words
        return join_words(parts)

    inputs = []
    for i, k in enumerate(keys):
        s = re.sub(r"\\([cC]ref)\{([^}]*)\}", repl, bodies[k])
        # The sources often write "Part~II (\cref{...})" or "Part~II, \cref{...}"; with the reference turned into words that
        # printed the Part twice ("Part II (Part II (Proposition ...))": 43 places in the second installment). Say it once.
        same = lambda m: m.group(1).replace(" ", "~") == m.group(2)
        s, n1 = re.subn(r"(Part[~ ](?:[IVX]+|0)) \((Part~(?:[IVX]+|0)) \(((?:(?!\)\)).)*?'')\)\)",
                        lambda m: (m.group(2) + " (" + m.group(3) + ")") if same(m) else m.group(0), s)
        s, n2 = re.subn(r"(Part[~ ](?:[IVX]+|0)),? (Part~(?:[IVX]+|0)) \(",
                        lambda m: (m.group(2) + " (") if same(m) else m.group(0), s)
        # "Part~II (Part~II (Definition ``T''), the definition of ...)" -> "Part~II (Definition ``T'', the definition of ...)"
        s, n3 = re.subn(r"(Part[~ ](?:[IVX]+|0)) \((Part~(?:[IVX]+|0)) \(((?:(?!''\)).)*?'')\)(?=[,;:])",
                        lambda m: (m.group(2) + " (" + m.group(3)) if same(m) else m.group(0), s)
        doubled[0] += n1 + n2 + n3
        # Parts are numbered on their own (26 Nov 2026): a heading at the first file of each Part, sections "0.1", "I.3",
        # "A.1", results "I.3.16". The prose says "Part I, Section 4" and the labels are res:P1.S4...; with one running
        # section count the appendix was Section 3 in the first installment and Section 8 in the second. Numbers printed
        # this way do not change when further Parts are added.
        pm = re.match(r"P(\d+)_", k)
        pn = int(pm.group(1)) if pm else None
        if pn is not None and pn != prev_part[0]:
            prev_part[0] = pn
            lbl = "0" if pn == 0 else ROMAN.get(pn, "A" if pn == 15 else "B")
            head = ("Part %s" % lbl) if pn <= 14 else ("Appendix %s" % lbl)
            title = ptitles.get(pn)
            if pn == 16:
                # The last files hold Appendices B, C and D, one \section each (30 Nov 2026): one divider page for the
                # three, and the sections are lettered B, C, D (results B.1, C.1, D.1) instead of "B.1 Appendix B: ...".
                head, title = "Appendices B--D", None
            full = head + (". " + title if title else "")
            numbering = ("\\setcounter{section}{1}\\renewcommand{\\thesection}{\\Alph{section}}" if pn == 16 else
                         "\\setcounter{section}{0}\\renewcommand{\\thesection}{%s.\\arabic{section}}" % lbl)
            inputs.append("\\clearpage%s"
                          "\\renewcommand{\\theHsection}{P%d.\\arabic{section}}\\phantomsection"
                          "\\addcontentsline{toc}{part}{%s}\n\\begin{center}{\\LARGE\\bfseries %s}%s\\end{center}\\bigskip"
                          % (numbering, pn, full, head, ("\\\\[6pt]{\\Large\\bfseries %s}" % title) if title else ""))
        if pn == 15:
            s = re.sub(r"\\section\{Appendix A\.\d+: ", r"\\section{", s)
        if pn == 16:
            s = re.sub(r"\\section\{Appendix [B-D]: (\w)", lambda m: "\\section{" + m.group(1).upper(), s)
        with open(os.path.join(out, "body%d.tex" % i), "w", encoding="utf-8") as fh:
            # Tectonic omits source boundaries in the transcript.
            fh.write(r"\typeout{PAPER-SECTION " + k + "}" + typeset_headings(break_lean_names(s)))
        inputs.append("\\input{body%d}" % i)
    for aux in ("preamble.tex", "macros.tex"):
        shutil.copyfile(os.path.join(HERE, aux), os.path.join(out, aux))
    front = ""
    if opt["--front"]:
        shutil.copyfile(os.path.abspath(opt["--front"]), os.path.join(out, "front.tex"))
        front = "\\input{front}\n"
    with open(os.path.join(out, "main.tex"), "w", encoding="utf-8") as fh:
        fh.write("\\documentclass[11pt]{amsart}\n\\input{preamble}\n\\begin{document}\n"
                 "\\makeatletter\\renewcommand{\\theHtheorem}{\\theHsection.\\arabic{theorem}}"
                 "\\renewcommand{\\theHequation}{\\theHsection.\\arabic{equation}}\\makeatother\n" + front +
                 ("\\tableofcontents\n\\bigskip\n" if toc else "") + "\n".join(inputs) + "\n\\end{document}\n")
    p = subprocess.run([TECTONIC, "-X", "compile", "main.tex", "--keep-logs", "--keep-intermediates"], cwd=out,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    lp = os.path.join(out, "main.log")
    log = open(lp, encoding="utf-8", errors="replace").read() if os.path.exists(lp) else ""
    pdf = os.path.join(out, "main.pdf")
    duplicates = [line for line in p.stderr.splitlines() if 'already defined' in line and 'Object @' in line]
    if duplicates:
        print('Duplicate PDF destinations', duplicates[:6])
        return 1
    ok = p.returncode == 0 and os.path.exists(pdf)
    m = re.search(r"Output written on .*?\((\d+) pages?", log)
    print("%s  %s  pages=%s" % ("OK" if ok else "FAILED", name, m.group(1) if m else "?"))
    lines = log.split("\n")
    for i in [i for i, l in enumerate(lines) if re.match(r"^! (?:[A-Za-z]|\\[a-zA-Z]+ error)", l)][:12]:
        print("  ERROR:", " | ".join(x.strip() for x in lines[i:i + 6] if x.strip())[:500])
    if not ok and "!" not in log:
        print("  tectonic said:", (p.stderr or p.stdout)[-1500:])
    undef = sorted(set(re.findall(r"Reference `([^']*)' on page", log)))
    over = [float(x) for x in re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log)]
    print("  references replaced by words: %d  %s" % (sum(replaced.values()), dict(sorted(replaced.items()))))
    print("  places where a Part named twice was reduced to once: %d" % doubled[0])
    print("  still undefined in the PDF: %d %s" % (len(undef), undef[:10]))
    print("  not found in the blueprint: %d %s" % (len(unresolved), list(unresolved)[:10]))
    print("  references to labels other than results outside the installment: %d %s" % (len(other_undefined), list(other_undefined)[:10]))
    print("  undefined control sequences: %d | missing characters: %d | overfull boxes > 10pt: %d (max %.0fpt)" % (
        len(re.findall(r"Undefined control sequence", log)), len(re.findall(r"Missing character", log)),
        sum(1 for x in over if x > 10), max(over) if over else 0))
    if ok and opt["--out"]:
        dst = os.path.abspath(opt["--out"])
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(pdf, dst)
        print("  copied to", dst)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
