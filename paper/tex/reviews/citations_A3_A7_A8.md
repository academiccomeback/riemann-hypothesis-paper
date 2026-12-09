# Citation check: Appendix A.3, A.7, A.8 (P15_S3, P15_S7, P15_S8)

Checked 2026-12-02. The format follows `citations_P1.md`.

Verdicts. VERIFIED: the work exists as cited, and the numbered item, chapter or section was seen in a source I opened (a table of contents counts for a chapter or section). PARTLY: the work is right, but the number or detail was not seen in a source I could open. WRONG: contradicted by what I saw. NOT FOUND: no trace of the work.

## Limits of this check

- **Search budget ran out.** The web-search budget, which is shared with the other agents in this run, was used up about two-thirds of the way through. After that I could only fetch URLs I already knew. So many 2 Dec entries got one search or none, and their rows say "not checked".
- **Many sources could not be read.**
  - Most PDFs came back as compressed or scanned streams that could not be decoded: the Bernstein–Zelevinsky 1976 scan, Grayson's paper, Jacquet–Shalika, Serre's *Bounds* PDF and the Banaszczyk citers.
  - Springer, AMS, Elsevier/ScienceDirect, JSTOR, De Gruyter and a TAMU catalogue refused automated access.
  - So I saw no table of contents for Neukirch, Cassels, Lang, Jantzen, Koblitz, Humphreys, Mumford, Hazewinkel or Weil's *Elliptic Functions*.
- **Two PDFs were readable** with the local reader and were read in full:
  - the Cambridge front matter of Horn–Johnson, 2nd ed.;
  - Silverman's own *Preface, TOC, Intro* PDF for AEC, 2nd ed.
- **Search excerpts are not evidence.** Where a number appears only in a search-engine excerpt of a page I did not open, the verdict is PARTLY.
- **Statements were not changed.** I edited reference text only.
- **Evidence notes:** `E:/Riemann Hypothesis/paper/tex/build/scratch_appx/work_cit_A3_A7_A8/notes.md`.

## Table

| # | File, line | Entry | Citation as printed | Verdict | Evidence (URL; at most one short quotation, under 15 words) | Correction made / note |
|---|---|---|---|---|---|---|
| 1 | P15_S3 l.7 | Sources | Serre (*Group Theory*, EPFL, 2007) | WRONG | https://arxiv.org/abs/1011.0346 : comments say "Notes of lectures published in 'Group Representation Theory', Lausanne, EPFL Press 2007" | Corrected to "in *Group Representation Theory*, EPFL Press, 2007". |
| 2 | P15_S3 l.19 | A.3.1 (a) | Cassels, Ch. VIII §4 Thm V; Ch. III Thm II | PARTLY | no table of contents reachable (Springer refused) | Marker kept. |
| 3 | P15_S3 l.19 | A.3.1 (c) | Neukirch, Ch. I, Theorem (6.4) | PARTLY | Search excerpt only: Ch. I "§6. The Class Number 34". The UCSB copy is too large to fetch, and Springer front matter was refused. | Marker kept. |
| 4 | P15_S3 l.33 | A.3.2 | Stuhler, Arch. Math. 27 (1976), §§1–2 | PARTLY | search: Arch. Math. 27 (1976) 604–610 (Springer record); sections not seen | Optional: add pages 604–610. |
| 5 | P15_S3 l.33 | A.3.2 | Grayson, Comment. Math. Helv. 59 (1984), §1 | PARTLY | https://pazuki.perso.math.cnrs.fr/index_fichiers/grayson1.pdf (scan, metadata only: "Reduction theory using semistability"); pages 600–634 by search | none |
| 6 | P15_S3 l.33 | A.3.2 (d) | Bost, Astérisque 237 (1996), Appendice A | VERIFIED (appendix) | Part 0 check, row 12 (local `bost.pdf`, https://www.numdam.org/item/SB_1994-1995__37__115_0/ ): Appendix A defines normalised Arakelov degree and slope | I did not check that the Harder–Narasimhan filtration itself is in App. A. |
| 7 | P15_S3 l.33 | A.3.2 (d) | Gaudron 2008 (Rend. Sem. Mat. Univ. Padova 119) | VERIFIED | https://numdam.org/item/RSMUP_2008__119__21_0 : "Pentes des Fibrés Vectoriels Adéliques sur un Corps Global", 119 (2008) 21–95 | none |
| 8 | P15_S3 l.33 (and l.7) | A.3.2 (d) | Chen 2010 (Mém. Soc. Math. Fr. 120) | VERIFIED | https://www.numdam.org/item/MSMF_2010_2_120__1_0/ : "Convergence des polygones de Harder-Narasimhan", Mém. SMF 120 (2010) | none |
| 9 | P15_S3 l.46 | A.3.3 (a) | Bost, Astérisque 237, Appendice A (slope inequality) | PARTLY | appendix exists (row 6); whether it states the slope inequality was not seen | Marker kept. |
| 10 | P15_S3 l.46 | A.3.3 (a) | Bost, Publ. Math. IHÉS 93 (2001), §4.1 | PARTLY | https://www.numdam.org/item/PMIHES_2001__93__161_0/ : "Algebraic leaves of algebraic foliations over number fields", 161–221; no table of contents | Marker kept. |
| 11 | P15_S3 l.48 | A.3.3 (c) | Bost–Künnemann, Adv. Math. 223 (2010), §5 | WRONG (section) | arXiv TOC, https://ar5iv.labs.arxiv.org/html/math/0701343 : §5 "Invariance of the size under base change and Voronoi cells of euclidean lattices"; slopes are in §3 | Changed to "§3, on slopes of hermitian vector bundles over arithmetic curves; attribution of this filtered form not confirmed". This uses the arXiv numbering; the journal data (Adv. Math. 223) were not seen. |
| 12 | P15_S3 l.61 | A.3.4 (a) | Jacobson, *Basic Algebra I*, §3.7, Thm 3.8 | PARTLY | not checked (no source reachable) | Marker kept. |
| 13 | P15_S3 l.61 | A.3.4 (b) | Lang, *Algebra*, Ch. III, Thm 7.8 | PARTLY | https://en.wikipedia.org/wiki/Elementary_divisors cites "Chap. III.7, p.153 of Lang ... Algebra (Third ed.)" for this material; theorem number not seen | Marker kept. |
| 14 | P15_S3 l.75 | A.3.5 (a) | Minkowski, J. reine angew. Math. 101 (1887), 196–202 | VERIFIED | https://eudml.org/doc/148690 : "Zur Theorie der positiven quadratischen Formen", 101, 196–202, keyword "the number of automorphs of a positive quadratic form" | Marker removed (with row 15). |
| 15 | P15_S3 l.75 | A.3.5 (a) | Serre, *Bounds for the orders of the finite subgroups of G(k)*, Theorem 1 | VERIFIED | https://ar5iv.labs.arxiv.org/html/1011.0346 §1.1: "Theorem 1 (Minkowski)", "If A is a finite subgroup of GL_n(Q), we have v_ℓ(A) ≤ M(n,ℓ)". The exponent M(n,ℓ) = Σ⌊n/(ℓ^k(ℓ−1))⌋ matches e_p(N). | Added "§1.1" and "stated there for the finite subgroups of GL_N(Q)". Marker removed. |
| 16 | P15_S3 l.90 | A.3.6 (a) | Horn–Johnson, Theorem 7.8.1 | PARTLY | Cambridge front matter, 2nd ed., https://assets.cambridge.org/97805218/39402/frontmatter/9780521839402_frontmatter.pdf : "7.8 Inequalities involving positive definite matrices 505". "Theorem 7.8.1 = Hadamard, p. 505" was seen only in search excerpts of citing papers. | Marker kept (likely right). |
| 17 | P15_S3 l.90 | A.3.6 (b) | Cassels, Ch. III (packing) | PARTLY | not checked | Marker kept. |
| 18 | P15_S3 l.102 | A.3.7 (a) | Siegel, Ann. of Math. 46 (1945), Theorem 1 | PARTLY | search: "A mean value theorem in geometry of numbers", Ann. Math. 46 (1945) 340–347; theorem not seen | Marker kept. |
| 19 | P15_S3 l.102 | A.3.7 (a) | Weil, Summa Brasil. Math. 1 (1946) | PARTLY | search excerpt (J-STAGE reference list): "Sur quelques résultats de Siegel", Summa Brasil. 1 (1946) 21–38; not opened | Optional: add title and pages. |
| 20 | P15_S3 l.102 | A.3.7 (a) | Cassels, Ch. XI | PARTLY | not checked | Marker kept. |
| 21 | P15_S3 l.102 | A.3.7 (b) | Weil, *Adeles and Algebraic Groups*, Ch. III | PARTLY | not checked | Marker kept. |
| 22 | P15_S3 l.118 | A.3.8 (a) | Neukirch, Ch. I, §4, Proposition (4.2) | PARTLY | search excerpts: "§4. Lattices 23"; a course note places the lattice/discrete equivalence in "[Neu99, Chapter 1, Part 4]"; (4.2) not seen | Marker kept. |
| 23 | P15_S3 l.118 | A.3.8 (b)(c) | Cassels, *Introduction to the Geometry of Numbers*, Ch. I | PARTLY | not checked | Marker kept. |
| 24 | P15_S3 l.134 | A.3.9 | Stein–Weiss, Ch. VII §2; Ch. I §1 | PARTLY | Search excerpts of the JSTOR and De Gruyter contents list Ch. VII "Multiple Fourier Series", "2. The Poisson summation formula 250". JSTOR gave an error and De Gruyter refused (405). | Marker kept (Ch. VII §2 is very likely right). |
| 25 | P15_S3 l.147 | A.3.10 | Banaszczyk, Math. Ann. 296 (1993), 625–635, §2, Thm 2.1 | WRONG (pages) | https://eudml.org/doc/165105 : Math. Ann. 296, no. 4 (1993), "625-636". Thm 2.1 was seen only in search excerpts; one excerpt disagreed. The result is Banaszczyk's. | Pages corrected to 625–636; marker kept for "Theorem 2.1". |
| 26 | P15_S3 l.156 | A.3.11 | Cassels, *Rational Quadratic Forms*, chapter on reduction | PARTLY | not checked | Marker kept. |
| 27 | P15_S3 l.170 | A.3.12 | Neukirch, Ch. III §2; Ch. I §6 | PARTLY | search excerpt of the 1999 contents: III "§2. Different and Discriminant 194", I "§6. The Class Number 34"; not opened | Marker kept. |
| 28 | P15_S3 l.184 | A.3.13 | Lang, *Algebra*, 3rd ed., Ch. XV §4, §5 | PARTLY | not seen (no contents page reachable) | Marker kept. |
| 29 | P15_S3 l.197 | A.3.14 | Horn–Johnson, 2nd ed., §2.6 | VERIFIED | front matter as #16: "2.6 Unitary equivalence and the singular value decomposition 149" | Marker removed; the gloss now gives the section title. |
| 30 | P15_S3 l.210 | A.3.15 | Horn–Johnson, 2nd ed., §7.5 | VERIFIED | front matter as #16: "7.5 The Schur product theorem 477" | Marker removed. |
| 31 | P15_S3 l.228 | A.3.16 | Schrijver, Ch. 7, §7.4 | PARTLY | search excerpt of a Scribd copy of the contents: "7.4 Linear programming, 90" | Marker kept. |
| 32 | P15_S7 l.37 | A.7.1 (a)(b) | Bernstein–Zelevinsky (1976), Thms 3.25, 3.20, Prop. 1.9 | PARTLY | Work confirmed: Russ. Math. Surveys 31:3 (1976) 1–68 (mathdoc, by search). The authors' PDF https://www.math.tau.ac.il/~bernstei/Publication_list/publication_texts/B-Zel-RepsGL-Usp.pdf is an undecodable scan. | Marker kept. |
| 33 | P15_S7 l.37 | A.7.1 (c) | Casselman, §4 (Thm 4.4.4 / Prop. 4.7) | PARTLY | not checked; the citation gives no title or year (presumably Casselman's unpublished notes on admissible representations) | Suggest giving the title. |
| 34 | P15_S7 l.37 | A.7.1 (d)(i) | Bernstein–Zelevinsky (1977), Thm 5.2, Lemma 4.5 | PARTLY | https://en.wikipedia.org/wiki/Bernstein%E2%80%93Zelevinsky_classification : Ann. Sci. ÉNS (4) 10 (1977) 441–472; numbers not seen | Marker kept. |
| 35 | P15_S7 l.37 | A.7.1 (e)–(g),(m) | Zelevinsky (1980), §3, Thms 4.2, 6.1, Prop. 8.5, Thm 9.7 | PARTLY | Same page: Ann. Sci. ÉNS (4) 13 (1980) 165–210. A Jacquet–Shalika excerpt (search) cites "Theorem 9.7 of [B-Z]" as the classification of generic representations. | Marker kept. Check that 9.7 is in Zelevinsky 1980, not in BZ 1977. |
| 36 | P15_S7 l.37 | A.7.1 (h) | Bernstein (1984), §0.2 / §4 | PARTLY | not checked | — |
| 37 | P15_S7 l.37 | A.7.1 (j)–(l) | Rodier (1982, Sém. Bourbaki 587); Jacquet (1977) | PARTLY | not checked | — |
| 38 | P15_S7 l.37 | A.7.1 (n) | Tadić (1986), Thm D | PARTLY | https://www.numdam.org/item/ASENS_1986_4_19_3_335_0/ : Ann. Sci. ÉNS (4) 19 (1986) 335–382; Thm D not seen | Marker kept. |
| 39 | P15_S7 l.37 | A.7.1 (o) | S. I. Gelfand (1970), §2 / Prop. 2.3, Lemma 4.1 | PARTLY | not checked | — |
| 40 | P15_S7 l.53 | A.7.2 (a) | Shalika (1974), Thm 5.9 | PARTLY | not checked | — |
| 41 | P15_S7 l.53 | A.7.2 (b),(e)(i) | Jacquet–Shalika (1981), Part II Thm 4.4; Part I Cor. 2.5 | PARTLY | search: Amer. J. Math. 103 (1981) 499–558 and 777–815; numbers not seen (the Columbia PDFs are scans) | Marker kept. |
| 42 | P15_S7 l.53 | A.7.2 (c) | Jacquet–Piatetski-Shapiro–Shalika (1983), §§2–5 | PARTLY | not checked | — |
| 43 | P15_S7 l.53 | A.7.2 (d),(e)(ii) | Gelfand–Kazhdan (1975), Thm 2 | PARTLY | not checked | — |
| 44 | P15_S7 l.69 | A.7.3 (a) | Green (1955), Thm 12 / §7 | PARTLY | not checked | — |
| 45 | P15_S7 l.69 | A.7.3 (c) | Digne–Michel, Ch. 14 | VERIFIED | https://cambridge.org/core/books/representations-of-finite-groups-of-lie-type/contents/F72981B962CC42031950ED6EEEA49813 : "14 Regular elements; Gelfand-Graev representations" | The GL_n examples are in Ch. 15 "Examples"; optional "Chs. 14–15". |
| 46 | P15_S7 l.69 | A.7.3 (d) | Gelfand–Graev (1962), Thm 1; Zelevinsky 1981, §13 | PARTLY | not checked | — |
| 47 | P15_S7 l.86–89 | A.7.4 (a)(c)(d) | Moy–Prasad (1996), Prop. 6.7, Thm 5.2, Prop. 6.8 | PARTLY | not checked | — |
| 48 | P15_S7 l.86 | A.7.4 (a) | Bushnell–Kutzko 1998, §§6–8 | PARTLY | not checked | — |
| 49 | P15_S7 l.89 | A.7.4 (d) | Henniart (1993, Thm 1.1); Harris–Taylor 2001; Henniart 2000 | PARTLY | not checked | — |
| 50 | P15_S7 l.89–90 | A.7.4 (d)(e) | Bushnell–Henniart 2006 §34, 2005 Thm 2.1, 2010; Henniart 1992 Thm 2; Silberger–Zink 2005 | PARTLY | not checked | — |
| 51 | P15_S7 l.99 | A.7.5 | Henniart (1993, Thm 1.1); JPSS (1983, §2) | PARTLY | not checked | — |
| 52 | P15_S7 l.117 | A.7.6 (a) | Satake, Publ. Math. IHÉS 18 (1963) | VERIFIED | https://www.numdam.org/item/PMIHES_1963__18__5_0/ : "Theory of spherical functions on reductive algebraic groups over p-adic fields", 5–69 | none (no item cited) |
| 53 | P15_S7 l.117 | A.7.6 (a)(c) | Cartier, Proc. Sympos. Pure Math. 33, Part 1 (1979), §IV | PARTLY | not seen (search found citations only) | — |
| 54 | P15_S7 l.117 | A.7.6 (a) | Casselman, Compositio Math. 40 (1980), §§2–3 | PARTLY | https://www.numdam.org/item/CM_1980__40_3_387_0/ : "The unramified principal series of p-adic groups. I. The spherical function", 387–406; sections not seen | — |
| 55 | P15_S7 l.117 | A.7.6 (c)(d) | Macdonald, *Spherical Functions on a Group of p-adic Type*, Madras (1971), Ch. IV | PARTLY | Search excerpt: Publ. Ramanujan Inst. 2, Madras 1971. Chapter titles not seen. | — |
| 56 | P15_S7 l.117 | A.7.6 (d) | Tadić, Ann. Sci. ÉNS 19, 1986 | VERIFIED | as #38 | none |
| 57 | P15_S7 l.126 | A.7.7 | Macdonald (1971), Ch. IV; Cartier, §IV | PARTLY | as #53, #55 | — |
| 58 | P15_S7 l.140 | A.7.8 (a) | Digne–Michel, LMS Student Texts 21 (1991), Ch. 1 | VERIFIED | Cambridge contents as #45: "1 The Bruhat decomposition; parabolic subgroups" | The general marker of the proof stays for the other citations. |
| 59 | P15_S7 l.140 | A.7.8 (a) | Bump, *Lie Groups*, chapter on the Bruhat decomposition | PARTLY | not checked | — |
| 60 | P15_S7 l.140 | A.7.8 (b) | Bourbaki, *Algèbre*, Ch. VII §4 | PARTLY | not checked | — |
| 61 | P15_S7 l.140 | A.7.8 (b) | Macdonald (1971), Ch. II | PARTLY | not checked | — |
| 62 | P15_S7 l.140 | A.7.8 (c) | Iwahori–Matsumoto, Publ. Math. IHÉS 25 (1965), §2 | PARTLY | https://www.numdam.org/item/PMIHES_1965__25__5_0/ : title as printed, 5–48; §2 not seen | — |
| 63 | P15_S7 l.149 | A.7.9 | Gelfand–Kazhdan, in *Lie Groups and their Representations* (Budapest 1971), Halsted (1975) | PARTLY | not checked | — |
| 64 | P15_S7 l.149 | A.7.9 | Bernstein–Zelevinsky, Russian Math. Surveys 31:3 (1976), §7 | PARTLY | work as #32; §7 not seen | — |
| 65 | P15_S7 l.162 | A.7.10 | Serre, *Linear Representations*, §7.2, §7.3 | PARTLY | search excerpt only: Ch. 7 "Induced representations; Mackey's criterion"; the McGill copy and TAMU contents refused (404/403) | — |
| 66 | P15_S7 l.162 | A.7.10 | Curtis–Reiner, *Methods I*, §10 | PARTLY | not checked | — |
| 67 | P15_S7 l.175 | A.7.11 | Serre, §2.6, Theorem 8 | PARTLY | not seen | Check whether Thm 8 (canonical decomposition) is in §2.6 or §2.7. |
| 68 | P15_S7 l.175 | A.7.11 | Isaacs, Ch. 2, Thm 2.12 | PARTLY | NAU copy refused (certificate error) | — |
| 69 | P15_S7 l.184 | A.7.12 | Bass, *Algebraic K-Theory* (1968), Ch. V §9 | PARTLY | not checked | — |
| 70 | P15_S7 l.184 | A.7.12 | Hahn–O'Meara (1989) | PARTLY | not checked | — |
| 71 | P15_S7 l.200 | A.7.13 (a)–(d) | Harish-Chandra, *Eisenstein series over finite fields* (1970) | PARTLY | not checked | — |
| 72 | P15_S7 l.200 | A.7.13 (a)–(d) | Digne–Michel, chapters on Harish-Chandra induction and on the Mackey formula | VERIFIED | contents as #45: "4 Harish-Chandra induction and restriction", "5 The Mackey formula" | Chapter numbers added: "Chapters 4 (...) and 5 (...)". |
| 73 | P15_S7 l.200 | A.7.13 (d) | Howlett–Lehrer, Invent. Math. 58 (1980) | PARTLY | not checked | — |
| 74 | P15_S7 l.200 | A.7.13 (d) | Zelevinsky, LNM 869 (1981), Ch. III; Springer–Zelevinsky, J. LMS (2) 30 (1984) | PARTLY | not checked | — |
| 75 | P15_S7 l.200 | A.7.13 (e) | Green, Trans. AMS 80 (1955); Macdonald, *Symmetric Functions*, Ch. IV | PARTLY | not checked | — |
| 76 | P15_S7 l.217 | A.7.14 | Bernstein–Zelevinsky (1976), Ch. III (mirabolic subgroup) | PARTLY | Search excerpt of the MathNet abstract: Chapter III studies the Gelfand–Kazhdan approach by restriction to P_n. Not opened. | — |
| 77 | P15_S7 l.217 | A.7.14 | S. I. Gelfand, Math. USSR Sb. 12 (1970) | PARTLY | not checked | — |
| 78 | P15_S7 l.217 | A.7.14 (c) | Gelfand–Graev (1962); Steinberg, *Lectures on Chevalley Groups*, Yale 1967 | PARTLY | not checked | — |
| 79 | P15_S8 l.38 | A.8.1 (i) | Kronecker 1863; Weil, *Elliptic Functions*, ch. IX | PARTLY | contents not reachable (search budget exhausted) | — |
| 80 | P15_S8 l.38 | A.8.1 (ii) | Lerch (1897); Chowla–Selberg, J. reine angew. Math. 227 (1967) | PARTLY | not checked | — |
| 81 | P15_S8 l.38 | A.8.1 (iii) | Deligne, Sém. Bourbaki 616 (1985) | VERIFIED | https://www.numdam.org/item/SB_1983-1984__26__25_0/ : "Preuve des conjectures de Tate et de Shafarevitch", exp. 616, Astérisque 121–122 (1985) 25–41 | none |
| 82 | P15_S8 l.38 | A.8.1 (iii) | Nakkajima–Taguchi 1991; Colmez 1993 | PARTLY | not checked | — |
| 83 | P15_S8 l.50 | A.8.2 (i) | Serre–Tate, Ann. of Math. 88 (1968), Thms 1–2 | WRONG (incomplete for (c)) | https://arxiv.org/html/2405.13414v1 cites Serre–Tate, Ann. of Math. 88:492–517, "[32, Theorem 6]" and "[32, Corollary 3]" for CM potential good reduction | Now reads "88 (1968), 492–517, Thms. 1–2, and for (c) Thm. 6 with Cor. 3". Thms 1–2 for (a)(b) not seen; marker kept. |
| 84 | P15_S8 l.50 | A.8.2 (ii) | Deuring (1941); Gross, LNM 776 (1980), §11 | PARTLY | not checked | — |
| 85 | P15_S8 l.50 | A.8.2 (iii) | Silverman, *Advanced Topics*, II.4–II.6 | PARTLY | not checked | — |
| 86 | P15_S8 l.64 | A.8.3 | Lubin–Tate, Ann. of Math. 81 (1965) | PARTLY | not checked | — |
| 87 | P15_S8 l.64 | A.8.3 | Honda, J. Math. Soc. Japan 22 (1970), Thms 1–4 | PARTLY | search: 22, no. 2 (1970) 213–246; theorems not seen | — |
| 88 | P15_S8 l.64 | A.8.3 | Hazewinkel, *Formal Groups*, §§2, 10 | PARTLY | Search excerpt: the book has a section "The Higher Dimensional Functional Equation Lemma". Numbers not seen; Elsevier gave no contents, ScienceDirect refused (403). | — |
| 89 | P15_S8 l.64 | A.8.3 (iii) | Dwork, Amer. J. Math. 82 (1960), Lemma 1 | PARTLY | search: 82 (1960) 631–648; lemma number not seen | — |
| 90 | P15_S8 l.95 | A.8.4 (i) | Mazur–Tate, Duke Math. J. 62 (1991), §3; Bernardi 1981 | PARTLY | not checked | See the P7_S5_a request under STATEMENTS TO REVIEW. |
| 91 | P15_S8 l.95 | A.8.4 (ii) | Frobenius–Stickelberger 1877; Weil, *Elliptic Functions*, ch. II | PARTLY | not checked | — |
| 92 | P15_S8 l.108 | A.8.5 (i) | Doubilet–Rota–Stein 1974; De Concini–Eisenbud–Procesi, Invent. Math. 56 (1980); Akin–Buchsbaum–Weyman, Adv. Math. 44 (1982) | PARTLY | not checked | — |
| 93 | P15_S8 l.108 | A.8.5 (ii) | Jantzen, II.8 | PARTLY | AMS contents refused (403) | — |
| 94 | P15_S8 l.122 | A.8.6 (i) | Siegel, Ann. of Math. 36 (1935); Braun 1941; Shimura 1997; Gan–Hanke–Yu, Duke Math. J. 107 (2001) | PARTLY | Search: GHY in Duke 107(1) (2001) 103–133; Braun, "Zur Theorie der hermitischen Formen", Abh. Math. Sem. Hamburg 14 (1941) 61–150. | Note: Siegel 1935 is the quadratic-form mass formula; the hermitian extension is Braun's. The wording "Siegel's mass formula for hermitian lattices (Siegel 1935; Braun 1941; ...)" is acceptable as a lineage. |
| 95 | P15_S8 l.122 | A.8.6 (ii) | Lidl–Niederreiter, *Finite Fields*, ch. 6 | PARTLY | not checked | — |
| 96 | P15_S8 l.130 | A.8.7 | Weil, *Adeles* (1982); Kottwitz, Ann. of Math. 127 (1988); Prasad, Publ. IHÉS 69 (1989) | PARTLY | not checked | — |
| 97 | P15_S8 l.146 | A.8.8 (i)(ii) | Moret-Bailly, Astérisque 129 (1985), Thm 0.2, VIII.3.2 | PARTLY | http://www.numdam.org/item/AST_1985__129__1_0/ : "Pinceaux de variétés abéliennes", Astérisque 129 (1985); numbers not seen | — |
| 98 | P15_S8 l.146 | A.8.8 (iii) | Mumford, *Abelian Varieties*, §§2, 17 | PARTLY | not checked | — |
| 99 | P15_S8 l.173 | A.8.9 | Chandrasekharan, *Elliptic Functions*, Grundlehren 281 (1985), Chs. I–IV | PARTLY | not checked | — |
| 100 | P15_S8 l.173 | A.8.9 (d) | Whittaker–Watson, Ch. XX, §20.53; Misc. Examples | PARTLY | Cambridge 5th-ed. front matter not decodable by fetch; https://cdlbb.github.io/WandW/CMA00-FrontMN.html lists chapter titles only, in another numbering | Marker kept. |
| 101 | P15_S8 l.173 | A.8.9 | Silverman, *AEC*, Ch. VI §§2–3 and Exercise 6.4 | PARTLY (sections VERIFIED) | Silverman's own TOC (2nd ed.), https://www.math.brown.edu/~jhs/AEC/AECPrefaceTOCIntro.pdf : "§2. Elliptic Functions 161", "§3. Construction of Elliptic Functions 165"; exercise not seen | Marker (for the exercise) kept. |
| 102 | P15_S8 l.173 | A.8.9 (e) | Frobenius–Stickelberger, J. reine angew. Math. 83 (1877) | PARTLY | not checked | Marker kept. |
| 103 | P15_S8 l.187 | A.8.10 | Silverman, *AEC*, Prop. VI.3.6, §VI.4, §III.2, Cor. III.6.4, Exercise 3.7 | PARTLY (sections VERIFIED) | TOC as #101: "§4. Maps Analytic and Maps Algebraic", "§2. The Group Law"; §III.6 is "The Dual Isogeny". The preface says numbering is kept from the 1st ed. Numbered items not seen. | Marker kept. |
| 104 | P15_S8 l.187 | A.8.10 | Silverman, *Advanced Topics*, Ch. II §§1–2 | PARTLY | not checked | Marker kept. |
| 105 | P15_S8 l.200 | A.8.11 | Whittaker–Watson, Ch. XXII | PARTLY | as #100 | Marker kept. |
| 106 | P15_S8 l.209 | A.8.12 | Silverman, *AEC*, §III.8 | VERIFIED | TOC as #101: "§8. The Weil Pairing 92" | none |
| 107 | P15_S8 l.209 | A.8.12 | Serre, Invent. Math. 15 (1972), §5 | PARTLY | not checked | Marker kept. |
| 108 | P15_S8 l.228 | A.8.13 | Chandrasekharan, Ch. V and the eta chapter | PARTLY | not checked | Marker kept. |
| 109 | P15_S8 l.228 | A.8.13 (iii) | Whittaker–Watson, Ch. XXI | PARTLY | as #100 | Marker kept. |
| 110 | P15_S8 l.228 | A.8.13 (iv) | Weber, *Lehrbuch der Algebra* III, §34 | PARTLY | not checked | — |
| 111 | P15_S8 l.228 | A.8.13 | Cox, *Primes of the Form x²+ny²*, §12 | PARTLY | not checked | Marker kept. |
| 112 | P15_S8 l.240 | A.8.14 | Silverman, *AEC*, Ch. IV §§1–2, Ch. IV §7, Ch. V §3 | VERIFIED | TOC as #101: "§1. Expansion Around O", "§2. Formal Groups", "§7. Formal Groups in Characteristic p 132", V "§3. The Endomorphism Ring 144" | Marker removed. |
| 113 | P15_S8 l.254 | A.8.15 | Bosch–Güntzer–Remmert, Grundlehren 261 (1984), §5.1 | PARTLY | not checked | Marker kept. |
| 114 | P15_S8 l.267 | A.8.16 | Koblitz, GTM 58, Ch. IV §1 | PARTLY | not checked (Springer refused) | Marker kept. |
| 115 | P15_S8 l.283 | A.8.17 | Serre, *Local Fields*, GTM 67, Ch. II §§4–6; Ch. III §5 | PARTLY | Search excerpt of the contents: Ch. II ends with "Witt Vectors" as §6, after "Structure of Complete Discrete Valuation Rings I/II"; "Unramified Extensions" is a §5. Not opened. | Marker kept. Section titles look consistent. |
| 116 | P15_S8 l.296 | A.8.18 | Jantzen, 2nd ed., AMS Surveys 107 (2003), Part II Chs. 5–6; Part I Ch. 2 | PARTLY | AMS bookstore and AMS book page refused (403) | Marker kept. |
| 117 | P15_S8 l.311 | A.8.19 | Jantzen, Part II Chs. 2, 5; Fulton–Harris, Lectures 6, 15 | PARTLY | not checked | Marker kept. |
| 118 | P15_S8 l.325 | A.8.20 | Humphreys, *Lie Algebras*, §6, §§20–21 | PARTLY | not checked | — |
| 119 | P15_S8 l.325 | A.8.20 | Fulton–Harris, Lectures 6, 15; Macdonald, *Symmetric Functions*, Ch. I §5 | PARTLY | not checked | Marker kept. |
| 120 | P15_S8 l.342 | A.8.21 | Halmos, *Measure Theory*, Ch. VII; Cassels–Fröhlich, Ch. XV | PARTLY | not checked | Marker kept. |
| 121 | P15_S8 l.363 | A.8.22 | Bourbaki, *Intégration*, Ch. VII §2; Weil (1940); Folland, §2.6 | PARTLY | not checked | Marker kept. |

Totals: 121 rows. 15 VERIFIED, 102 PARTLY, 4 WRONG, 0 NOT FOUND.

## STATEMENTS TO REVIEW

None of the sources I opened showed a statement in these files to be false or to need an extra hypothesis. The items below come from the editors' request files and the map lists. Each asks for a statement or an entry, not for a reference correction, so I did not act on them.

1. **P15_S7, from P8_S7 (pass 1).** Add an entry, or a part of A.7.1 or A.7.3, so that res:P8.S7.R02.L4, Steps 3 and 4, can cite it by label. Not acted on.
2. **P15_S7, from P14_S2_k (passes 1 and 2).** Add a series partition of Irr GL_n(F_g). A.7.13 (e), added on 2 Dec, now states exactly this partition by labels. The P14_S2_k editor should check whether the request can be closed.
3. **P15_S12 / P15_S7 (A.7.2), from P14_S8 (pass 1).** Add a multiplicity-one entry. Not acted on.
4. **P15_S7 / P15_S12, from P12_S8_b (referee 2), with map_A7.json "not_written".** A depth-zero types entry would have to state the N = 0 condition: Schneider–Zink K-types refining Bushnell–Kutzko. A multiplicity entry needs a checked reference for a(E, n, λ). The writer left this unwritten as too imprecise. I did not check either source.
5. **P15_S3, from P14_S2_e (pass 2).** Three Appendix A entries proposed under "APPENDIX A REQUESTS". Not acted on.
6. **P15_S8, res:A.8.4, from P7_S5_a (pass 1).** Part (i) is now proved in the paper, and the request is to cite those proofs instead of the memory citation:
   - res:P7.S5.R07.L17–L18, at every prime;
   - res:P7.S5.R08.L6–L8, when |2| = 1.

   All five labels exist (P7_S5_a.tex, l.172, 199, 546, 562, 579). Adding internal cross-references is not a literature correction, so I left it to the A.8 editor. The literature citation (Mazur–Tate §3, row 90) remains unverified.

## CORRECTIONS MADE

1. **P15_S3 l.7 (Sources).** "Serre (*Group Theory*, EPFL, 2007)" → "Serre (in *Group Representation Theory*, EPFL Press, 2007)".
2. **P15_S3 l.75 (A.3.5).** Serre's Theorem 1 now reads "§1.1, Theorem 1, stated there for the finite subgroups of GL_N(Q)". The marker "(citations from memory; primary texts to verify)" was deleted, since Minkowski 1887 and Serre's Theorem 1 were both seen.
3. **P15_S3 l.48 (A.3.3 (c)).**
   - Before: "Bost–Künnemann, Adv. Math. 223 (2010), §5; citation from memory; primary text to verify".
   - After: "§3, on slopes of hermitian vector bundles over arithmetic curves; attribution of this filtered form not confirmed".
   - Reason: §5 of that paper treats Voronoi cells.
4. **P15_S3 l.147 (A.3.10).** Banaszczyk pages 625–635 → 625–636. The marker for "Theorem 2.1" is kept.
5. **P15_S8 l.50 (A.8.2).** Serre–Tate now reads "88 (1968), 492–517, Thms. 1–2, and for (c) Thm. 6 with Cor. 3". The marker is kept.
6. **P15_S7 l.200 (A.7.13).** "the chapters on Harish-Chandra induction and restriction and on the Mackey formula" → "Chapters 4 (Harish-Chandra induction and restriction) and 5 (the Mackey formula)".

Markers deleted for citations now VERIFIED:
- P15_S3 A.3.5 (l.75);
- P15_S3 A.3.14 (l.197; the gloss now gives the section title "unitary equivalence and the singular value decomposition");
- P15_S3 A.3.15 (l.210);
- P15_S8 A.8.14 (l.240).

The marker in A.3.3 (c) was replaced by "attribution not confirmed", not deleted.

**Rebuilds.**
- P15_S3_cit: 14 pages, 0 undefined control sequences (38 undefined references to other sections, expected).
- P15_S7_cit: 16 pages, 0 undefined control sequences.
- P15_S8_cit: 19 pages, 0 undefined control sequences.
