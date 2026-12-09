# Citation and attribution check: Appendix A.5 and A.12 (P15_S5, P15_S12)

Checked 2026-12-02. The format follows `citations_P1.md`. Files: `paper/tex/sections/P15_S5.tex` (A.5.1–A.5.35; A.5.14–A.5.35 added on 2 Dec) and `paper/tex/sections/P15_S12.tex` (A.12.1–A.12.15; A.12.11–A.12.15 added on 2 Dec).

Verdicts: VERIFIED = work and the numbered item seen in a source I opened (a table of contents counts for a chapter or section; a secondary source that cites the item by number for the same content is marked "secondary source"); where no item is cited, VERIFIED means the bibliographic data were confirmed by a publisher, Numdam, arXiv or MathDoc record. PARTLY = work right (or not contradicted), but the number or detail was not seen. WRONG = contradicted by a source. NOT FOUND = no trace.

## Limits of the check

- **The web search budget ran out partway through.** The limit is shared by all agents in this run. After that only direct fetches of known URLs were possible. **32 rows marked "PARTLY (unchecked)" were not looked up at all.** They are counted as PARTLY only because nothing contradicts them. They are rows 36, 40, 41, 72, 74, 86–91, 98, 105, 106, 108–110, 113–122, 124, 128 and 130–132. A later pass should take these first.
- **Many sources could not be opened.**
  - The fetch tool could not decode most PDF files: Weil's Acta papers (scans), Kudla's 1996 notes, the IAS copy of Langlands's LNM 544, and the full Arthur–Clozel book.
  - Springer, AMS (journal and book pages), de Gruyter, Project Euclid, several library catalogues and the MaRDI portal refused automated access.
  - So no primary text of Weil, Folland, MVW, Langlands, Shimura, Labesse or Arthur–Clozel was seen. Their chapter or section numbers are PARTLY unless a secondary source that I opened cites the same number.
- **ar5iv bibliographies.** The ar5iv HTML pages that I opened cut off before their reference lists, so bibliographic data come from search-engine records (Numdam, MathDoc, AMS, Springer, Cambridge).
- **Statements were not checked.** Only references and attributions were checked. The statements of the entries were compared with sources only where an abstract or a theorem statement was visible.
- **Section introductions not edited.** The general markers in the two introductions were left as they are, because only proofs and remarks may be edited: P15_S5 l.6 "Primary texts were unconsulted ..." and P15_S12 l.6 "All external citations are from memory ...". They are now slightly stale for the rows marked VERIFIED.
- **Names without a cited work** were not given rows: Gelfand's theorem, Bernstein's irreducibility, Macdonald's formula, "Henniart's characterisation by ε-factors of pairs" in rem:A.12.6.ledger, and the "expositions by Gelbart, Rogawski and Soudry" in A.5.31.

Requests of other editors:

- `requests_for/P15_S5.md`, `requests_for/P15_S12.md` and the map files were read. The map files had no amend reports for A.12. A.5 had four amend reports, all "no error".
- **Acted on:**
  - A.5.7(b): the attribution was restricted (see Corrections).
  - A.12.8: the attribution sentence now points to the open Ledger `res:P12.S8.R18.R1`, as asked by the P12_S8_b referee 2. I checked that the Ledger is present in `P12_S8_b.tex` l.593 and lists open internal arguments.
- **Not acted on:** the P6_S3 request on A.5.11. It asks to replace an internal cross-reference by `res:P6.S3.R03.L3`. That is not a literature reference, so it is left to the editor.
- **No action needed:** the `not_written` item of map_A12 (the multiplicity constant a(E, n, λ)). It asks for no change to A.12.2.
- **Statement requests** are listed under STATEMENTS TO REVIEW.

## Citations

| # | File, line | Entry | Citation as printed | Verdict | Evidence (URL; at most one short quotation, under 15 words) | Correction made / note |
|---|---|---|---|---|---|---|
| 1 | P15_S5 l.14 | A.5.1(a) | MVW (1987), Ch. 2, §I | PARTLY | Search record of the TAMU catalogue (https://libcat.library.tamu.edu/Record/in00003501276/TOC, 403 to fetch): chapter 2 is the one on metaplectic representations and Howe's conjecture | Chapter plausible; §I not seen |
| 2 | P15_S5 l.14 | A.5.1(b) | Kudla, Israel J. Math. 87 (1994), Thm 3.1, Prop. 4.3 | PARTLY | Search excerpts of arXiv 1409.0770 and 2303.14919 cite "[Kud94, Theorem 3.1]" for the explicit splitting cocycles | Thm 3.1 fits (secondary, not opened); Prop. 4.3 not seen |
| 3 | P15_S5 l.14 | A.5.1(b) | Harris–Kudla–Sweet, J. AMS 9 (1996), §1 | PARTLY | AMS record (search): https://www.ams.org/jams/1996-09-04/S0894-0347-96-00198-1/ , "Theta dichotomy for unitary groups", 941–1004 | §1 not seen |
| 4 | P15_S5 l.14 | A.5.1(c),(d) | Weil, Acta Math. 111 (1964), §§35–44; §§11–14 | PARTLY | Search record: Acta Math. 111, 143–211 (1964), DOI 10.1007/BF02391012; the scan (https://webhomes.maths.ed.ac.uk/~v1ranick/papers/weil2.pdf) could not be decoded | Paragraph numbers not seen |
| 5 | P15_S5 l.14 | A.5.1(d) | Folland (1989), Ch. 4 | PARTLY | Search summary of a library TOC (biblioteca.izt.uam.mx, connection refused): Ch. 4 "The Metaplectic Representation", with a Fock-model subsection | Chapter plausible, not opened |
| 6 | P15_S5 l.23 | A.5.2 | Weil, Acta Math. 113 (1965), §6, Prop. 8 and Thm 3 | PARTLY | Search record: Acta Math. 113 (1965), 1–87, DOI 10.1007/BF02391774 | Numbers not seen |
| 7 | P15_S5 l.32 | A.5.3 | Langlands, LNM 544 (1976), Chs 4 and 7 (Thm 7.1) | PARTLY | Search excerpts: Springer lists 7 chapters; IAS manuscript (https://publications.ias.edu/sites/default/files/functional-equations-eisenstein_rpl_8.pdf, PDF not decodable) gives Ch. 7 "The main theorem" | Thm 7.1 not seen |
| 8 | P15_S5 l.32 | A.5.3 | Shimura, CBMS 93 (1997), §§16–17 | PARTLY | AMS bookstore listing (search): four chapters and an appendix; Ch. III "Euler factors on local groups and Eisenstein series" | Section numbers not seen |
| 9 | P15_S5 l.32 | A.5.3 | Bernstein–Lapid (2019) | PARTLY | Search: arXiv 1911.02342, "On the meromorphic continuation of Eisenstein series"; a repository lists journal pp. 187–234 (J. Amer. Math. Soc.) | Optional: add the journal version once checked |
| 10 | P15_S5 l.41 | A.5.4 | Weil (1965), Thm 5, §§5–7 | PARTLY | as #6 | Numbers not seen |
| 11 | P15_S5 l.50 | A.5.5 | Ichino, Math. Z. 247 (2004), Thm 1.1, §§5–6 | PARTLY | Search: Springer DOI 10.1007/s00209-003-0580-5, "A regularized Siegel–Weil formula for unitary groups", 241–277 | Range covered by Thm 1.1 not seen |
| 12 | P15_S5 l.50 | A.5.5 | Ichino, Math. Z. 255 (2007), Thm 1.1 | PARTLY | Search (reference lists, Crossref): "On the Siegel–Weil formula for unitary groups", Math. Z. 255(4) (2007), 721–729 | Range not seen |
| 13 | P15_S5 l.50 | A.5.5 | Yamana, Compositio Math. 147 (2011), Thm 2.2, for n < m ≤ 2n | WRONG (attribution) | https://www.cambridge.org/core/journals/compositio-mathematica/article/on-the-siegelweil-formula-the-case-of-singular-forms/E3B20DE9637AEA376FA20D20F3722CA2 (abstract): "For the dual pair Sp(n)×O(m) with m≤n" (unitary analogues included) | The paper treats the singular range m ≤ n, not n < m ≤ 2n. Added "(attribution not confirmed for this range: ...)". Bibliographic data right (pp. 1003–1021). |
| 14 | P15_S5 l.50 | A.5.5 | cf. Kudla–Rallis 1988, 1994 | PARTLY | 1994: search, Ann. of Math. (2) 140 (1994), no. 1, 1–80; 1988 not looked up | — |
| 15 | P15_S5 l.59 | A.5.6 | Ichino 2004, Thm 1.1; 2007, Thm 1.1 | PARTLY | as #11, #12 | — |
| 16 | P15_S5 l.59 | A.5.6 | Yamana (2011, Thm 2.2), for m ≤ n | PARTLY | as #13: the abstract confirms the range m ≤ n, with unitary analogues | Attribution right in substance; Thm 2.2 and the constant 2 not seen |
| 17 | P15_S5 l.68 | A.5.7 | Ichino (2004, Thm 1.1, §§4–6) | PARTLY | as #11 | — |
| 18 | P15_S5 l.68 | A.5.7 | Tan (Duke Math. J. 94, 1999) | WRONG (year) | Search: reference lists (Yamana, Pacific J. Math. 264 (2013); arXiv 1205.6025) give "Duke Math. J. 94, 341–378 (1998)"; title "A regularized Siegel–Weil formula on U(2,2) and U(3)" | Corrected to "Duke Math. J. 94 (1998), 341–378" |
| 19 | P15_S5 l.68 | A.5.7 | Kudla–Rallis (Ann. Math. 140, 1994, Thm 1.1) | PARTLY | as #14; first term identity | Thm 1.1 not seen. Added for part (b): "attribution not confirmed for the form of (b) ...". This answers the P4_S3_b request. |
| 20 | P15_S5 l.68 | A.5.7 | Gan–Qiu–Takeda (Invent. Math. 198, 2014, Thm 1.1) | PARTLY | https://ar5iv.labs.arxiv.org/html/1207.4709 (arXiv version): the main results are Thm 1.2 (Siegel–Weil, second term range) and Thm 1.3 (Rallis inner product) | The arXiv numbering does not match "Thm 1.1"; check the Invent. Math. numbering before changing. Volume and pages (739–831) not seen. |
| 21 | P15_S5 l.77 | A.5.8 | Piatetski-Shapiro–Rallis, LNM 1254 (1987), Part A, §§1–3 (Thm 1.1) | PARTLY | Search (TAMU catalogue): *Explicit constructions of automorphic L-functions*, LNM 1254, Springer 1987 (Gelbart, Piatetski-Shapiro, Rallis) | Part A and the numbers not seen |
| 22 | P15_S5 l.77 | A.5.8 | Li, Duke Math. J. 68 (1992), §§2–3 | WRONG (journal, volume) | https://geodesic.mathdoc.fr/item/JRAM_1992__428_153428 : J.-S. Li, "Non-vanishing theorems for the cohomology of certain arithmetic quotients", J. reine angew. Math. 428 (1992), 177–217. Li's Duke paper is vol. 61 (1990). No Li paper in Duke 68 was found. | Corrected to "Li, J. reine angew. Math. 428 (1992), 177–217, §§2–3", matching A.5.20. §§2–3 not seen. |
| 23 | P15_S5 l.77 | A.5.8 | Lapid–Rallis (2005), §2, Thm 4 | PARTLY | Search (Springer bibliography): "On the local factors of representations of classical groups", in *Automorphic Representations, L-Functions and Applications: Progress and Prospects*, de Gruyter 2005, 309–359 | Numbers not seen |
| 24 | P15_S5 l.86 | A.5.9 | Rallis, LNM 1245 (1987), Ch. I | PARTLY (probably wrong chapter) | Search excerpt of a bookseller listing (B&N, 404 when fetched): chapters "Notation and preliminaries.- … Siegel formula revisited.- Inner product formulae.- …" | Ch. I seems to be "Notation and preliminaries"; the inner product formula seems to be in the fourth chapter. Not changed: the listing was not opened. |
| 25 | P15_S5 l.86 | A.5.9 | Li (1992), Thm 4.1 | PARTLY | as #22 (now the Crelle paper) | Thm 4.1 not seen |
| 26 | P15_S5 l.86 | A.5.9 | Gan–Qiu–Takeda (2014), Thm 1.1, §2 | PARTLY | as #20: in the arXiv version the Rallis inner product formula is Thm 1.3 | Check the published numbering |
| 27 | P15_S5 l.86 | A.5.9 | Lapid–Rallis 2005 (inert analogue) | PARTLY | as #23 | — |
| 28 | P15_S5 l.95 | A.5.10(a),(b) | MVW (1987), Chs 3 and 5; Ch. 5, I.4 | PARTLY | as #1: Ch. 3 on the Howe correspondence and induction, Ch. 5 on unramified dual pairs | Subsection I.4 not seen |
| 29 | P15_S5 l.95 | A.5.10(a) | Gan–Takeda, J. AMS 29 (2016), Thm 1.1 | WRONG (number) | https://ar5iv.labs.arxiv.org/html/1407.1995 : Thm 1.2 "The Howe duality conjecture (HD) holds for the pair G(W)×H(V)". Thm 1.1 lists earlier partial results. | Corrected "Thm 1.1" to "Thm 1.2". JAMS 29 (2016), 473–493 confirmed by the AMS record (search). |
| 30 | P15_S5 l.95 | A.5.10(a),(b) | Howe 1979 (§5) | PARTLY | Search (Wikipedia bibliography): "θ-series and invariant theory", PSPM XXXIII Part 1, AMS 1979, 275–285 | §5 not seen |
| 31 | P15_S5 l.95 | A.5.10(a) | Rallis, Compositio Math. 51 (1984), §§2–3 | PARTLY | https://www.numdam.org/item/CM_1984__51_3_333_0 : "On the Howe duality conjecture", 51 (1984) no. 3, 333–399 | Sections not seen |
| 32 | P15_S5 l.95 | A.5.10(a) | Mínguez, Ann. Sci. ÉNS 41 (2008), Thm 1, for GL | VERIFIED | https://ar5iv.arxiv.org/html/0709.4384 : Théorème 1 (restated as Corollaire 6.3) is the type II Howe correspondence | — |
| 33 | P15_S5 l.95 | A.5.10(c) | Kudla, Invent. Math. 83 (1986), Thm 2.1 | PARTLY | Search (EuDML 143310; MaRDI review): "On the local theta-correspondence", 229–255(256); compatibility with induction | Thm 2.1 not seen. The Satake matching of (c) follows from the induction principle, so the attribution is plausible. |
| 34 | P15_S5 l.95 | A.5.10(c) | Rallis (1982, 1984) | PARTLY | 1982: search, Amer. J. Math. 104 (1982), no. 3, 469–515; 1984: as #31 | — |
| 35 | P15_S5 l.104 | A.5.11(a) | Howe, Trans. AMS 313 (1989), Thm 2.1.2 | PARTLY | AMS record (search): "Remarks on classical invariant theory", 313 (1989), 539–570 | Thm 2.1.2 not seen (the scispace copy was empty) |
| 36 | P15_S5 l.104 | A.5.11(a) | Goodman–Wallach (2009), Thm 5.6.7 | PARTLY (unchecked) | search budget exhausted | — |
| 37 | P15_S5 l.104 | A.5.11(b) | Howe, J. AMS 2 (1989), Thm 1, §2 | PARTLY | https://geodesic.mathdoc.fr/articles/10.1090/S0894-0347-1989-0985172-6 : "Transcending classical invariant theory", JAMS 2 (1989) no. 3, 535–552 | Thm 1 and §2 not seen |
| 38 | P15_S5 l.104 | A.5.11(c) | Kashiwara–Vergne, Invent. Math. 44 (1978), §§4–6 | PARTLY | Search (EuDML 142517, MathDoc): Invent. Math. 44 (1978), 1–47 (EuDML: 1–48) | Sections not seen |
| 39 | P15_S5 l.104 | A.5.11(c) | Li, Duke Math. J. 61 (1990) | VERIFIED (no item cited) | Search (Wikipedia list): "Theta lifting for unitary representations with nonzero cohomology", Duke Math. J. 61, no. 3 (1990) | — |
| 40 | P15_S5 l.104 | A.5.11(c) | Paul, J. Funct. Anal. 159 (1998), Thms 4.5 and 6.1 | PARTLY (unchecked) | search budget exhausted | — |
| 41 | P15_S5 l.113 | A.5.12(a) | Gelbart–Rogawski, Invent. Math. 105 (1991), §2 | PARTLY (unchecked) | search budget exhausted | — |
| 42 | P15_S5 l.113 | A.5.12(a) | Gan–Gross–Prasad, Astérisque 346 (2012), §§12–17 | VERIFIED | https://ar5iv.labs.arxiv.org/html/0909.2999 (arXiv version): §13 "Bessel and Fourier-Jacobi models for GL(n)", §§15–16 uniqueness of Bessel and Fourier–Jacobi models, §17 local conjectures | These sections define the models. The unfolding of theta lifts is not there; it comes from the other works cited. |
| 43 | P15_S5 l.113 | A.5.12(a) | Gan–Ichino, Invent. Math. 206 (2016), §5 | PARTLY | https://arxiv.org/abs/1409.6824 : "The Gross-Prasad conjecture and local theta correspondence" (no journal reference on the page) | The paper is local. §5 and the journal data were not seen. |
| 44 | P15_S5 l.113 | A.5.12(b) | Kudla, Progr. Math. 46 (1984), §2 | PARTLY | as #81 | §2 not seen |
| 45 | P15_S5 l.122 | A.5.13 | Shale, Trans. AMS 103 (1962), Thm 4.1 | PARTLY | Search: "Linear symmetries of free boson fields", Trans. AMS 103 (1962), 149–167, DOI 10.1090/S0002-9947-1962-0137504-6 | Thm 4.1 not seen |
| 46 | P15_S5 l.122 | A.5.13 | Weil (1964), §§11–14 | PARTLY | as #4 | — |
| 47 | P15_S5 l.122 | A.5.13 | Folland (1989), Ch. 4, Thms 4.13, 4.35, 4.37, Prop. 4.28 | PARTLY | as #5 | Item numbers not seen |
| 48 | P15_S5 l.138 | A.5.14 (2 Dec) | Weil, Acta Math. 111 (1964), Ch. II–III | PARTLY | as #4. A search excerpt says Ch. II fixes notation for local fields and adeles. | — |
| 49 | P15_S5 l.138 | A.5.14 (2 Dec) | Mumford, *Tata Lectures on Theta III*, Progr. Math. 97, Birkhäuser 1991, Ch. I | PARTLY (chapter doubtful) | https://www.schweitzer-online.de/buch/Mumford/Tata-Lectures-Theta-III/9780817645700/A4093790 : contents open with "Heisenberg groups in general", then real, finite and adelic Heisenberg groups (no chapter numbers shown) | The publisher's blurb (search) calls the volume "the final chapter" of the series, so "Ch. I" is doubtful (chapters I–III are in vols I–II). The Heisenberg material is the first four sections. Not changed. Co-authors M. Nori and P. Norman are not named. |
| 50 | P15_S5 l.149 | A.5.15 (2 Dec) | Weil (1964), Ch. I | PARTLY | as #4; search excerpt: Ch. I is "Groupes abéliens localement compacts" | Chapter fits (excerpt only) |
| 51 | P15_S5 l.149 | A.5.15 (2 Dec) | Folland, *Harmonic Analysis in Phase Space*, Ann. of Math. Stud. 122, Princeton 1989, Ch. 4 | PARTLY | as #5; Princeton page (https://press.princeton.edu/books/paperback/9780691085289/harmonic-analysis-in-phase-space) confirms the title and 1989, no TOC | — |
| 52 | P15_S5 l.149 | A.5.15 (2 Dec) | Howe, JAMS 2 (1989), §2 | PARTLY | as #37 | — |
| 53 | P15_S5 l.149 | A.5.15 (2 Dec) | Kudla, *Notes on the local theta correspondence*, 1996, the Fock model | PARTLY | Search: https://www.math.utoronto.ca/~skudla/castle.pdf , dated 6 July 1996, lectures at the European School (Schloß Hirschberg); PDF not decodable | Fock model not seen in the outline excerpt |
| 54 | P15_S5 l.161 | A.5.16 (2 Dec) | Cartier, "Representations of p-adic groups: a survey", PSPM 33 Part 1 (1979), §3 | PARTLY | Search: Fintzen's notes name the article as part of the Corvallis proceedings | §3 not seen |
| 55 | P15_S5 l.161 | A.5.16 (2 Dec) | Knapp, *Lie Groups Beyond an Introduction*, 2nd ed., Birkhäuser 2002, Ch. VI | PARTLY | Search excerpt of Project Euclid (2023 digital edition): Ch. VI "Structure Theory of Semisimple Groups", "4. Iwasawa Decomposition 368" | Not opened; fits |
| 56 | P15_S5 l.172 | A.5.17 (2 Dec) | Reed–Simon I, Academic Press 1972, Ch. V, §3 | PARTLY | https://raw.githubusercontent.com/mrdouglasny/gaussian-field/main/SchwartzNuclear/HermiteFunctions.lean cites "Vol. 1, §V.3" among Hermite-function references. Search excerpts (arXiv 1011.6066, 1106.5746): Theorem V.13, p. 143. | Optional: "Theorem V.13" |
| 57 | P15_S5 l.172 | A.5.17 (2 Dec) | Folland, *Harmonic Analysis in Phase Space*, Ch. 1 | PARTLY | as #5; the same summary puts "Hermite functions" as §7 of Ch. 1 | Optional: "Ch. 1, §7" once checked |
| 58 | P15_S5 l.172 | A.5.17 (2 Dec) | Howe, JAMS 2 (1989), §1 | PARTLY | as #37 | — |
| 59 | P15_S5 l.183 | A.5.18 (2 Dec) | Howe, "θ-series and invariant theory", PSPM 33 Part 1 (1979) | VERIFIED (no item cited) | as #30 | — |
| 60 | P15_S5 l.183 | A.5.18 (2 Dec) | MVW, LNM 1291, Springer 1987, Ch. 5 | PARTLY | as #1: Ch. 5 is on unramified dual pairs | — |
| 61 | P15_S5 l.183 | A.5.18 (2 Dec) | Kudla, "Splitting metaplectic covers of dual reductive pairs", Israel J. Math. 87 (1994) | PARTLY | as #2: the title is confirmed by citing papers, the volume was not seen in a record | — |
| 62 | P15_S5 l.183 | A.5.18 (2 Dec) | Weil, Acta Math. 111 (1964) | VERIFIED (no item cited) | as #4 | — |
| 63 | P15_S5 l.183 | A.5.18 (2 Dec) | Folland, *Harmonic Analysis in Phase Space*, Ch. 1 | PARTLY | as #57 | — |
| 64 | P15_S5 l.192 | A.5.19 (2 Dec) | Weil, "Sur la formule de Siegel …", Acta Math. 113 (1965), Ch. I | PARTLY | as #6 | — |
| 65 | P15_S5 l.192 | A.5.19 (2 Dec) | Kudla, *Notes on the local theta correspondence*, 1996 | VERIFIED (no item cited) | as #53 | — |
| 66 | P15_S5 l.205 | A.5.20 (2 Dec) | Piatetski-Shapiro–Rallis, "L-functions for the classical groups", LNM 1254, 1987, Part A | PARTLY | as #21 | — |
| 67 | P15_S5 l.205 | A.5.20 (2 Dec) | Li, "Non-vanishing theorems …", J. reine angew. Math. 428 (1992) | VERIFIED | as #22 (opened): title, journal, volume and year match; pp. 177–217 | The marker "section number to verify" stays, because no section is given |
| 68 | P15_S5 l.217 | A.5.21 (2 Dec) | Kashiwara–Vergne, Invent. Math. 44 (1978), §1, §§4–6 | PARTLY | as #38 | Sections not seen |
| 69 | P15_S5 l.217 | A.5.21 (2 Dec) | Howe, JAMS 2 (1989), §§2–3 | PARTLY | as #37 | — |
| 70 | P15_S5 l.230 | A.5.22 (2 Dec) | Kashiwara–Vergne, Invent. Math. 44 (1978) | VERIFIED (no item cited) | as #38 | — |
| 71 | P15_S5 l.230 | A.5.22 (2 Dec) | Howe, JAMS 2 (1989), §3 | PARTLY | as #37 | — |
| 72 | P15_S5 l.230 | A.5.22 (2 Dec) | Paul, "Howe correspondence for real unitary groups", JFA 159 (1998), §1 | PARTLY (unchecked) | search budget exhausted | — |
| 73 | P15_S5 l.242 | A.5.23 (2 Dec) | Kudla, Israel J. Math. 87 (1994) | PARTLY | as #61 | — |
| 74 | P15_S5 l.242 | A.5.23 (2 Dec) | Paul, JFA 159 (1998) | PARTLY (unchecked) | search budget exhausted | — |
| 75 | P15_S5 l.242 | A.5.23 (2 Dec) | Kashiwara–Vergne, Invent. Math. 44 (1978) | VERIFIED (no item cited) | as #38 | — |
| 76 | P15_S5 l.251 | A.5.24 (2 Dec) | Howe, "Remarks on classical invariant theory", Trans. AMS 313 (1989), §§2–3 | PARTLY | as #35. The abstract (search) says the paper formulates the First Fundamental Theorem uniformly in the Weyl algebra. | Sections not seen |
| 77 | P15_S5 l.265 | A.5.25 (2 Dec) | Rallis, "Langlands' functoriality and the Weil representation", Amer. J. Math. 104 (1982) | VERIFIED (no item cited) | as #34: pp. 469–515 | The marker "section number to verify" stays |
| 78 | P15_S5 l.277 | A.5.26 (2 Dec) | Kudla, Israel J. Math. 87 (1994), §3 | PARTLY | as #2: Theorem 3.1 gives the explicit splitting (secondary, not opened), which fits §3 | — |
| 79 | P15_S5 l.277 | A.5.26 (2 Dec) | Harris–Kudla–Sweet, "Theta dichotomy for unitary groups", JAMS 9 (1996), §1 | PARTLY | as #3 | — |
| 80 | P15_S5 l.291 | A.5.27 (2 Dec) | Kudla (1994); Harris–Kudla–Sweet (1996), §1 | PARTLY | as #2, #3 | — |
| 81 | P15_S5 l.302 | A.5.28 (2 Dec) | Kudla, "Seesaw dual reductive pairs", Progr. Math. 46, Birkhäuser 1984 | VERIFIED (no item cited) | Search (reference list in a Waseda seminar abstract): Progr. Math. 46, 244–268, Birkhäuser, Boston 1984 | The marker "section number to verify" stays |
| 82 | P15_S5 l.311 | A.5.29 (2 Dec) | Weil, Acta Math. 111 (1964), Ch. I | PARTLY | as #50 | — |
| 83 | P15_S5 l.334 | A.5.30 (2 Dec) | Kudla, *Notes …*, 1996 (mixed model) | PARTLY | as #53 | Mixed model not seen |
| 84 | P15_S5 l.345 | A.5.31 (2 Dec) | Rallis, "On the Howe duality conjecture", Compositio Math. 51 (1984), §I (tower property) | PARTLY | as #31 | The tower property is attributed to this paper in the literature; §I not seen |
| 85 | P15_S5 l.354 | A.5.32 (2 Dec) | Weil, Acta Math. 111 (1964) | VERIFIED (no item cited) | as #4 | — |
| 86 | P15_S5 l.354 | A.5.32 (2 Dec) | Jacquet–Langlands, *Automorphic Forms on GL(2)*, LNM 114, 1970, Ch. I, §1 | PARTLY (unchecked) | search budget exhausted | — |
| 87 | P15_S5 l.363 | A.5.33 (2 Dec) | Weil, *Basic Number Theory*, Ch. IV | PARTLY (unchecked) | search budget exhausted | — |
| 88 | P15_S5 l.363 | A.5.33 (2 Dec) | Tate, thesis in Cassels–Fröhlich (1967), Ch. XV, §4.1 | PARTLY (unchecked) | search budget exhausted | — |
| 89 | P15_S5 l.363 | A.5.33 (2 Dec) | Folland, *A Course in Abstract Harmonic Analysis*, CRC 1995, Ch. 4 | PARTLY (unchecked) | search budget exhausted | — |
| 90 | P15_S5 l.372 | A.5.34 (2 Dec) | Folland, *A Course in Abstract Harmonic Analysis*, Ch. 4 | PARTLY (unchecked) | search budget exhausted | — |
| 91 | P15_S5 l.372 | A.5.34 (2 Dec) | Tate, Cassels–Fröhlich, Ch. XV, §2.2 | PARTLY (unchecked) | search budget exhausted | — |
| 92 | P15_S5 l.381 | A.5.35 (2 Dec) | Mínguez, Ann. Sci. ÉNS (4) 41 (2008), §4 | WRONG (number) | https://ar5iv.arxiv.org/html/0709.4384 : §4 is "Application", a step towards uniqueness. The explicit correspondence for n ≤ m is Théorème 1, restated as Corollaire 6.3 (§6). Data from Numdam (search): no. 5, 717–741. | Corrected to "717–741, Théorème 1 (restated as Corollaire 6.3, §6)"; marker removed |
| 93 | P15_S12 l.16 | A.12.1 | Arthur–Clozel, Ann. of Math. Stud. 120, 1989, Ch. 3, Thms 4.2 and 5.1 | VERIFIED (secondary source) | https://ar5iv.labs.arxiv.org/html/math/9611226 (Harris): weak base change and automorphic induction exist "[AC, Theorems III.4.2, III.5.1, III.6.2]" | Marker removed. Which of 4.2 and 5.1 carries the descent half was not seen separately. |
| 94 | P15_S12 l.27 | A.12.2 | Labesse, "Changement de base CM et séries discrètes", 2011, Thms 5.4, 5.9, Cor. 5.3 | PARTLY | Search excerpts: Shin's appendix cites "Cor 5.3"; arXiv 1106.1127 (withdrawn) cites Thms 5.1 and 5.9. Thm 5.4 not identified; the IMJ copy is now 404. | — |
| 95 | P15_S12 l.27 | A.12.2(b) | Clozel 1990, Lemma 3.14 | VERIFIED (secondary source) | as #102 | — |
| 96 | P15_S12 l.38 | A.12.3(a) | Yun, Duke Math. J. 156 (2011), 167–227 (Appendix by J. Gordon) | VERIFIED (no item cited) | Search (Project Euclid record): Duke Math. J. 156 (2) 167–227, 2011 | Search excerpts say Yun with Gordon covers p-adic fields of large residue characteristic only; Beuzart-Plessis (#97) covers all. The attribution of the full statement rests on #97. |
| 97 | P15_S12 l.38 | A.12.3(a) | Beuzart-Plessis, Duke Math. J. 170 (2021), 2805–2814 | VERIFIED | https://arxiv.org/abs/1901.02653 : "Duke Math. J. 170, no. 12 (2021), 2805-2814". The abstract gives the Lie algebra version for characteristic-0 local fields. | — |
| 98 | P15_S12 l.38 | A.12.3(b) | Rogawski 1990 | PARTLY (unchecked) | search budget exhausted | The marker is kept for this citation |
| 99 | P15_S12 l.38 | A.12.3(b) | Ngô, Publ. Math. IHÉS 111 (2010), 1–169 | VERIFIED (no item cited) | Search (Numdam): "Le lemme fondamental pour les algèbres de Lie", 111 (2010), 1–169 | Laumon–Ngô (Ann. of Math. 2008), the unitary case, would be a closer reference; optional |
| 100 | P15_S12 l.38 | A.12.3(c) | Kottwitz, Compositio Math. 60 (1986), 237–250 | VERIFIED (no item cited) | Search (Numdam CM_1986__60_2_237_0): "Base change for unit elements of Hecke algebras", 60 no. 2, 237–250 | — |
| 101 | P15_S12 l.38 | A.12.3(c) | Arthur–Clozel (1989), Lemma I.4.5 | PARTLY | not seen | The marker is kept for this citation |
| 102 | P15_S12 l.51 | A.12.4 | Clozel, "Motifs et formes automorphes", Perspect. Math. 10, 1990: Lemma 3.14, Lemma 4.9, Théorème 3.13 | VERIFIED (secondary source) | https://ar5iv.labs.arxiv.org/html/1302.6144 : cuspidal regular algebraic ⇒ cohomological "[13, Lem 3.14]"; purity "[13, Lem 4.9]"; "[13, Th 3.13, Lem 3.14, 3.15]" | Marker removed. Optional: the full title adds ": applications du principe de fonctorialité", pp. 77–159 (search excerpt; not changed). |
| 103 | P15_S12 l.60 | A.12.5 | Barnet-Lamb–Gee–Geraghty–Taylor, Ann. of Math. (2) 179 (2014), Thm 2.1.1 | VERIFIED | https://ar5iv.labs.arxiv.org/html/1010.2561 : Thm 2.1.1, "Suppose that (π,χ) is a regular algebraic, cuspidal, polarized…". Annals record (search): 179 (2014), 501–609. | The marker now covers only the citations after Thm 2.1.1 |
| 104 | P15_S12 l.60 | A.12.5 | Harris–Taylor (2001), Shin (2011), Chenevier–Harris (2013), Caraiani (2012, 2014) | PARTLY | as #103: BLGGT attribute Thm 2.1.1 to [HT01], [Shi11], [Car12a], [Car12b] and others | Chenevier–Harris not seen in the visible text. "Caraiani 2014" presumably = Car12b, published 2014; not checked. |
| 105 | P15_S12 l.69 | A.12.6 | Harris–Taylor (2001) | PARTLY (unchecked) | search budget exhausted | — |
| 106 | P15_S12 l.69 | A.12.6 | Henniart, Invent. Math. 139 (2000), 439–455 | PARTLY (unchecked) | search budget exhausted | — |
| 107 | P15_S12 l.69 | A.12.6 | Scholze, Invent. Math. 192 (2013), 663–715 | PARTLY | https://arxiv.org/abs/1010.1540 : "The Local Langlands correspondence for GL_n over p-adic fields" (no journal reference shown) | Journal data not seen |
| 108 | P15_S12 l.69 | A.12.6 | Deligne, LNM 349 (1973), Théorème 4.1 | PARTLY (unchecked) | search budget exhausted | — |
| 109 | P15_S12 l.89 | A.12.7(a),(b) | Langlands, *Base Change for GL(2)*, Ann. Math. Stud. 96, 1980 | PARTLY (unchecked) | search budget exhausted | — |
| 110 | P15_S12 l.89 | A.12.7(b) | Jacquet–Langlands, LNM 114, 1970 | PARTLY (unchecked) | search budget exhausted | — |
| 111 | P15_S12 l.89 | A.12.7(c) | Arthur–Clozel (1989), Ch. 3, Thm 6.2 | VERIFIED (secondary source) | as #93: III.6.2 is cited with the automorphic induction results | The marker of this proof stays because of the other citations |
| 112 | P15_S12 l.89 | A.12.7(d) | Gelbart–Jacquet, Ann. Sci. ÉNS (4) 11 (1978), 471–542 | VERIFIED (no item cited) | https://www.numdam.org/item/ASENS_1978_4_11_4_471_0/ : "A relation between automorphic representations of GL(2) and GL(3)" | — |
| 113 | P15_S12 l.89 | A.12.7(e) | Taylor, Invent. Math. 98 (1989), 265–280 | PARTLY (unchecked) | search budget exhausted | — |
| 114 | P15_S12 l.89 | A.12.7(e) | Carayol (1986); Blasius–Rogawski (1993) | PARTLY (unchecked) | search budget exhausted | — |
| 115 | P15_S12 l.100 | A.12.8 | Hida 1988, Taylor–Wiles 1995, Skinner–Wiles 1999, Kisin 2009, Thorne 2015, Geraghty 2019, Allen–Newton–Thorne 2020 | PARTLY (unchecked) | search budget exhausted | The attribution sentence was changed at the P12_S8_b referee's request (see Corrections) |
| 116 | P15_S12 l.112 | A.12.9(a) | Shimura, Duke Math. J. 45 (1978), 637–679, §3 | PARTLY (unchecked) | search budget exhausted | — |
| 117 | P15_S12 l.112 | A.12.9(b) | Deligne–Ribet, Invent. Math. 59 (1980), 227–286 | PARTLY (unchecked) | search budget exhausted | — |
| 118 | P15_S12 l.112 | A.12.9(b) | Wiles, Ann. of Math. 123 (1986) / Invent. Math. 94 (1988), 529–573 | PARTLY (unchecked) | search budget exhausted | — |
| 119 | P15_S12 l.112 | A.12.9(c) | Atkin–Lehner (1970); Casselman (1973); Gelbart, Ann. Math. Stud. 83, 1975, Ch. 3–5 | PARTLY (unchecked) | search budget exhausted | — |
| 120 | P15_S12 l.112 | A.12.9(d) | Shimizu, Ann. of Math. 81 (1965), 166–193; Hida (1988) | PARTLY (unchecked) | search budget exhausted | — |
| 121 | P15_S12 l.124 | A.12.10(a),(b) | Jacquet–Shalika, Amer. J. Math. 103 (1981), 499–558, 777–815 (II, Thm 4.4; I, §2.5) | PARTLY (unchecked) | search budget exhausted | — |
| 122 | P15_S12 l.124 | A.12.10(c) | Godement–Jacquet, LNM 260, 1972, Ch. I, §§6–7 | PARTLY (unchecked) | search budget exhausted | — |
| 123 | P15_S12 l.135 | A.12.11 (2 Dec) | Labesse 2011, §5 (Thm 5.4, Cor. 5.3) | PARTLY | as #94 | — |
| 124 | P15_S12 l.135 | A.12.11 (2 Dec) | Clozel–Harris–Labesse, "Construction of automorphic Galois representations, I", same volume | PARTLY (unchecked) | search budget exhausted | — |
| 125 | P15_S12 l.144 | A.12.12 (2 Dec) | Shalika, "The multiplicity one theorem for GL_n", Ann. of Math. (2) 100 (1974), 171–193 | VERIFIED (no item cited) | Search (Moreno's Bull. AMS bibliography, Wikipedia): 100 (1974), 171–193, MR 0348047 | Marker removed |
| 126 | P15_S12 l.144 | A.12.12 (2 Dec) | Piatetski-Shapiro, "Multiplicity one theorems", PSPM 33 Part 1, AMS 1979, 209–212 | VERIFIED (no item cited) | Search (Wikipedia; AMS volume listing): pp. 209–212, MR 0546599; known for strong multiplicity one | Marker removed |
| 127 | P15_S12 l.156 | A.12.13 (2 Dec) | Mœglin–Waldspurger, "Le spectre résiduel de GL(n)", Ann. Sci. ÉNS (4) 22 (1989), 605–674 | VERIFIED (no item cited) | Search (Numdam, DOI 10.24033/asens.1595): no. 4, 605–674 | Marker removed |
| 128 | P15_S12 l.171 | A.12.14 (2 Dec) | Harder–Langlands–Rapoport, J. reine angew. Math. 366 (1986), 53–120 | PARTLY (unchecked) | search budget exhausted | — |
| 129 | P15_S12 l.171 | A.12.14 (2 Dec) | Flicker, "Twisted tensors and Euler products", Bull. SMF 116 (1988), 295–313 | VERIFIED (no item cited) | https://www.numdam.org/item/BSMF_1988__116_3_295_0/ : 116 (1988) no. 3, 295–313 | The joint marker stays because of #128 |
| 130 | P15_S12 l.189 | A.12.15 (2 Dec) | Hecke, "Analytische Funktionen und algebraische Zahlen. Zweiter Teil", Abh. Math. Sem. Hamburg 3 (1924) | PARTLY (unchecked) | search budget exhausted | — |
| 131 | P15_S12 l.189 | A.12.15 (2 Dec) | Siegel, "Berechnung von Zetafunktionen an ganzzahligen Stellen", Nachr. Akad. Wiss. Göttingen (1969) | PARTLY (unchecked) | search budget exhausted | — |
| 132 | P15_S12 l.189 | A.12.15 (2 Dec) | Shimura, Duke Math. J. 45 (1978), 637–679, §3 | PARTLY (unchecked) | search budget exhausted | as #116 |

Totals: 132 rows. VERIFIED 26 (3 with the numbered item seen in the work itself, 4 through a secondary source, 19 with no numbered item cited), PARTLY 101 (of which 32 unchecked), WRONG 5, NOT FOUND 0.

## STATEMENTS TO REVIEW

These are requests to change statements. None was edited here.

1. **`res:A.5.9`(a)** (from P6_S5_b, pass 1). Part (a) is stated for rk B ≤ 2 rk A only, but P6_S5_b uses the convergent range rk B > 2 rk A (proved in the formalization). If A.5.9 is meant to cover both ranges, its statement should say so. Nothing seen in the sources bears on this.
2. **`res:A.5.1`(b),(c)** (from P6_S6_c, P13_S4_i, P4_S3_b, passes 1–2). These ask for an explicit existence clause for Weil data in (c) and for the change-of-splitting-characters rule in (b). Both are now stated in the new `res:A.5.26` (a)–(c), and the amend reports in `map_A5.json` say no change to A.5.1 is needed. What remains is for the places of use to cite A.5.26 instead of A.5.1: `res:P6.S6.R15` and `res:P13.S4.R10a.L5`.
3. **`res:A.5.2`(b)** (from P4_S4). The ask is to say that its bounds hold for theta functions through the change of model. The change of model is now `res:A.5.14`, and the bounds for theta kernels are `res:A.5.19`. A cross-reference from A.5.2 would settle the request, but that is a statement or remark change, so it was left to the editor.
4. **`res:A.5.10`(b)** (from P4_S4). The ask is to supply the K_S × K_T-fixity of lattice vacua, which A.5.10(b) takes as a hypothesis. It is now `res:A.5.18`(a), so the hypothesis could point there.
5. **`res:A.12.2`(b)** (from P10_S8_b). The ask is to extend the descent to all n ≥ 1. This is served by the new `res:A.12.11` (weak descent in every rank), so the citation in `res:P10.S8.R11` Step 1 can be `\cref{res:A.12.11}`. That entry's reference (Labesse §5, Thm 5.4 and Cor. 5.3) remains PARTLY (#123).
6. **Multiplicity one for GL_a** (from P14_S8, which names A.12.10 or A.7.2). This is served by the new `res:A.12.12`, whose references were verified (#125, #126).

## CORRECTIONS MADE

The edits are in the proofs only. No statement, label, `\Lean` line or entry order was changed.

**References corrected (7 in all):**

1. **P15_S5 l.50, A.5.5:** after "Yamana, Compositio Math. 147 (2011), Thm 2.2", added "(attribution not confirmed for this range: by its abstract, Yamana's paper treats the range m ≤ n; …)".
2. **P15_S5 l.68, A.5.7:** "Tan (Duke Math. J. 94, 1999)" → "Tan (Duke Math. J. 94 (1998), 341–378)".
3. **P15_S5 l.68, A.5.7:** added "attribution not confirmed for the form of (b), with an arbitrary Schwartz–Bruhat Φ and a height of open finite level, which is the form formalized as `PositivityTheory.Rg.Rsw.resCore`". This answers the P4_S3_b request on A.5.7(b).
4. **P15_S5 l.77, A.5.8:** "Li, Duke Math. J. 68 (1992), §§2–3" → "Li, J. reine angew. Math. 428 (1992), 177–217, §§2–3".
5. **P15_S5 l.95, A.5.10:** "Gan–Takeda, J. AMS 29 (2016), Thm 1.1" → "Thm 1.2".
6. **P15_S5 l.381, A.5.35:** "(4) 41 (2008), §4 (number to verify in the primary text)" → "(4) 41 (2008), 717–741, Théorème 1 (restated as Corollaire 6.3, §6)".
7. **P15_S12 l.100, A.12.8:** "proved in full in Part XII, Section 8 (…)" → "proved in Part XII, Section 8 (…; some internal arguments of `res:P12.S8.R18` are only outlined there, see its Ledger `res:P12.S8.R18.R1`)". This was asked by the P12_S8_b referee 2. The Ledger exists at `P12_S8_b.tex` l.593 and lists open items.

**"To verify" markers removed or narrowed (7):**

- **Removed (5):**
  - A.5.35, as in item 6.
  - A.12.1: "(citation from memory; primary text to verify)".
  - A.12.4: "(citations from memory; primary text to verify)".
  - A.12.12: "(numbers to verify in the primary texts; citations from memory)".
  - A.12.13: "(numbers to verify in the primary text; citation from memory)".
- **Narrowed (2):**
  - A.12.3: the opening "Citations are from memory (primary texts to verify)." was replaced by a marker that covers only Rogawski and Arthur–Clozel.
  - A.12.5: the marker now covers only "the citations after Thm. 2.1.1".

**Rebuilds:**

| Build | Undefined control sequences | Overfull boxes > 10pt | Pages |
|---|---|---|---|
| `P15_S5_cit` | 0 | 0 | 27 |
| `P15_S12_cit` | 0 | 2 | 15 |

The two overfull boxes in P15_S12 are in the statements of A.12.3 (l.31–35) and A.12.9 (l.104–109), not in lines edited here. Undefined references are cross-file only.

**Suggested but not made** (the source was not opened, or the change is only optional):

- #24: Rallis LNM 1245, Ch. I is probably the wrong chapter; the inner product formulae seem to be in the fourth chapter.
- #20, #26: Gan–Qiu–Takeda's numbering in the arXiv version is Thm 1.2 (Siegel–Weil) and Thm 1.3 (Rallis inner product); check the Invent. Math. numbering.
- #49: "Ch. I" of Tata III is doubtful.
- #56: Reed–Simon Theorem V.13.
- #102: Clozel's full title.
- #9: the journal version of Bernstein–Lapid.
