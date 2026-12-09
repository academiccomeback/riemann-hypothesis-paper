# Citation and attribution check: Appendix A.6 and A.11 (P15_S6, P15_S11)

Checked 2026-12-02. Files: `sections/P15_S6.tex` (A.6.1 to A.6.26) and `sections/P15_S11.tex` (A.11.1 to A.11.10). The format follows `citations_P1.md`. Edits were made to the reference text only (see the last section); both files rebuild with 0 undefined control sequences (`build/P15_S6_cit`, `build/P15_S11_cit`).

Verdicts: VERIFIED = work as cited, and the numbered item (or chapter/section) seen in a source I opened (a table of contents or a review listing the chapters counts for a chapter or section; "secondary" means the number was seen in a citing source I opened, not in the book); PARTLY = work right, number or detail not seen in an opened source; WRONG = contradicted by what I saw; NOT FOUND = no trace. For a citation by author and year only, VERIFIED means the work was identified unambiguously and fits the topic.

Limits of this check.
- No PDF could be decoded by the fetch tool (Milne's ADT, NSW, Knapp's books, lecture notes); a PDF's bookmark outline was readable once (Milne). Springer, De Gruyter, Project Euclid, JSTOR, AMS bookstore, the TUM and OEAW catalogues refused automated access. No printed book was seen.
- Main sources actually opened: zbMATH Open API records (`https://api.zbmath.org/v1/document/_search?search_string=...`, author/title queries; "zbMATH" below), which give journal, volume, year, pages and, for older books, reviews listing the chapters; Elsevier's catalogue page for Wallach, *Real Reductive Groups I* (full table of contents); Routledge's page for Folland (2nd ed.); Knapp's own page for *Lie Groups Beyond an Introduction*; Numdam (Grothendieck, Kato); arXiv abstract pages and ar5iv HTML renderings of arXiv papers (Jiang–Sun–Zhu; Wallach 2014; Geisser–Schmidt; a 2020 paper citing Wiles; a 2021 paper on Dixmier–Malliavin); Wikipedia (*Local Euler characteristic formula*, *Tate duality*).
- The shared web-search quota was exhausted part-way through; the remaining checks used direct fetches of known URLs only. So many theorem numbers inside books stay PARTLY: the work and the chapter are right, the number was not seen.
- Chapter numbers inferred from the order of a listing (Folland 2nd ed.; Knapp LGBI digital 2nd ed.; Kadison–Ringrose from the exercise volume III) are marked as such in the evidence.
- `map_A6.json` has three `not_written` items (P6_S6_g #1, P9_S9_c #2, P12_S8_h #2). They concern entries that were not written, not references in these files; nothing to check. `map_A11.json` has no `amend_reports` or `not_written` items.

## Table

| # | File, line | Entry | Citation as printed | Verdict | Evidence (URL; at most one short quotation, under 15 words) | Correction made / note |
|---|---|---|---|---|---|---|
| 1 | P15_S6 l.7 | Sources | Knapp RTSG (PUP 1986); Wallach RRG I, II (AP 1988, 1992); Weyl, Classical Groups (PUP 1946); Zhelobenko; Borel, Intro. groupes arithm. (Hermann 1969); Moeglin–Waldspurger (CUP 1995); Reutenauer (OUP 1993); Hörmander I, III | VERIFIED | zbMATH records for each (Knapp: Princeton Math. Ser. 36, 1986; Weyl 2nd ed. 1946, Zbl 1024.20502; Borel: Act. Sci. Ind. 1341, 1969; MW: Cambridge Tracts 113, 1995; Reutenauer: LMS Monogr. 7, 1993; Hörmander III: Grundlehren 274, 1985); Elsevier for Wallach I (1988), II (1992) | Hörmander Vol. I not looked up separately. Sentence on "flagged accordingly" reworded (see Corrections). |
| 2 | P15_S6 l.42 | A.6.1(a) | Godement (1947) | VERIFIED | zbMATH: Godement, *Sur les relations d'orthogonalité de V. Bargmann* I, II, C. R. Acad. Sci. Paris 225 (1947), 521–523, 657–659 | none |
| 3 | P15_S6 l.42 | A.6.1(a) | Knapp, Ch. IX, §3 (Thm. 9.3) | PARTLY | zbMATH review of Knapp (1986) describes Ch. 9 as discrete series; §3 and Thm. 9.3 not seen | marker kept |
| 4 | P15_S6 l.42 | A.6.1(b,c,f) | Harish-Chandra (1965–1966) | VERIFIED | zbMATH: Discrete series I, Acta Math. 113 (1965) 241–318; II, Acta Math. 116 (1966) 1–111 | none |
| 5 | P15_S6 l.42 | A.6.1(b,c,f) | Hecht–Schmid (1975) | VERIFIED | zbMATH: *A proof of Blattner's conjecture*, Invent. Math. 31 (1975) 129–154 | none |
| 6 | P15_S6 l.42 | A.6.1(b,c,f) | Knapp, Ch. VI, IX, XII (Thms. 9.20, 12.21) | PARTLY | zbMATH review: Ch. 6 holomorphic discrete series, Ch. 9 discrete series, Ch. 12 exhaustion and limits of discrete series; theorem numbers not seen | marker kept |
| 7 | P15_S6 l.42 | A.6.1(b,c,f) | Wallach I, Ch. 6–7 | VERIFIED | Elsevier ToC, https://shop.elsevier.com/books/real-reductive-groups-i/wallach/978-0-12-732960-4 : 6.8 "Temperedness and square integrability", 7.7 "Square integrable representations revisited" | none |
| 8 | P15_S6 l.42 | A.6.1(b) | Vogan, *Representations of Real Reductive Lie Groups*, Birkhäuser 1981; Knapp, Ch. XV | VERIFIED | zbMATH: Progress in Math. 15, Birkhäuser 1981; zbMATH review of Knapp: Ch. 15 minimal K-types | marker deleted |
| 9 | P15_S6 l.42 | A.6.1(e) | Harish-Chandra (1956, 1966) | VERIFIED | zbMATH: Representations of semisimple Lie groups V, VI, Amer. J. Math. 78 (1956) 1–41, 564–628 (VI: integrable and square-integrable reps); Discrete series II (1966) | none |
| 10 | P15_S6 l.42 | A.6.1(e) | Knapp, Ch. IX, §7; Wallach I, Ch. 7 | PARTLY | Wallach Ch. 7 as #7; Knapp §7 not seen | marker kept |
| 11 | P15_S6 l.63 | A.6.2(a) | Harish-Chandra (1953) | VERIFIED | zbMATH: Trans. AMS 75 (1953) 185–243 | none |
| 12 | P15_S6 l.63 | A.6.2(a) | Knapp, Ch. VIII (Thm. 8.1, Cor. 8.8) | PARTLY | zbMATH review: Ch. 8 action of Z(g) on K-finite vectors, subrepresentation theorem; numbers not seen | marker kept |
| 13 | P15_S6 l.63 | A.6.2(a) | Wallach I, Ch. 3–4 | VERIFIED | Elsevier ToC as #7: Ch. 3 "The Basic Theory of (g,K)-Modules" (3.4 "A basic theorem of Harish-Chandra"), Ch. 4 asymptotics | none |
| 14 | P15_S6 l.63 | A.6.2(b) | Casselman (1989) | VERIFIED | zbMATH: Canad. J. Math. 41 (1989) 385–438; review: unique smooth moderate-growth globalisation | none |
| 15 | P15_S6 l.63 | A.6.2(b) | Wallach II, Ch. 11 (Thm. 11.6.7) | PARTLY | Wallach, arXiv:1403.3658 (ar5iv HTML) locates the proof in RRG II, Ch. 11 (cites 11.4.1, 11.7.2–11.7.4, 11.9.2); 11.6.7 not seen | marker kept |
| 16 | P15_S6 l.63 | A.6.2(c) | Dixmier–Malliavin (1978), Thm. 3.3 | PARTLY | zbMATH: Bull. Sci. Math. (2) 102 (1978) 305–330; arXiv:2103.05495 (ar5iv) states the theorem but gives no number, pages 307–330 | Theorem number not seen. Page range differs between zbMATH (305) and arXiv:2103.05495 (307); not printed in the text. |
| 17 | P15_S6 l.63 | A.6.2(c) | Wallach I, §1.6 | PARTLY | Elsevier ToC: 1.6 "C∞ vectors and analytic vectors"; the factorisation itself not seen there | section title fits |
| 18 | P15_S6 l.63 | A.6.2(d) | Harish-Chandra, LNM 62 (1968), Ch. I, Thm. 1 | PARTLY | zbMATH: LNM 62, notes by J. G. M. Mars, 1968, x+138 pp.; Ch. I and Thm. 1 not seen | marker kept |
| 19 | P15_S6 l.84 | A.6.3(a) | Borel–Harish-Chandra (1962), §§6–9 (Thms. 6.5, 7.8, 9.4) | PARTLY | zbMATH: Ann. of Math. 75 (1962) 485–535; review covers Siegel domains, finite volume; numbers not seen | marker kept |
| 20 | P15_S6 l.84 | A.6.3(a) | Godement (1966), Exp. 12–14 | NOT FOUND | zbMATH lists Godement's 1966 items: PSPM 9, 211–224 and 225–234, and Sém. Bourbaki exp. 278 (1964/65); no work with exposés 12–14 on reduction theory | "(attribution not confirmed)" added |
| 21 | P15_S6 l.84 | A.6.3(a) | Borel (1969), §13 | PARTLY | zbMATH review (E. Abe): §§10–16 construct fundamental domains for reductive groups; §13 itself not seen | marker kept |
| 22 | P15_S6 l.84 | A.6.3(b) | Gelfand–Piatetski-Shapiro (1959) | VERIFIED | zbMATH: Uspekhi Mat. Nauk 14 no. 2 (1959) 171–194, representation theory and automorphic functions | none |
| 23 | P15_S6 l.84 | A.6.3(b) | Godement (1966) | VERIFIED | zbMATH: *The spectral decomposition of cusp-forms*, PSPM 9 (1966) 225–234 | none |
| 24 | P15_S6 l.84 | A.6.3(b) | Harish-Chandra (1968), Ch. I, §2 (Thm. 2) | PARTLY | as #18 | marker kept |
| 25 | P15_S6 l.84 | A.6.3(b) | Moeglin–Waldspurger, §I.2.12 | PARTLY | zbMATH review (Schwermer): Ch. I general theory of automorphic forms; I.2.12 not seen | marker kept |
| 26 | P15_S6 l.84 | A.6.3(c) | Gelfand–Piatetski-Shapiro (1962) | VERIFIED | zbMATH: Dokl. Akad. Nauk SSSR 147 (1962) 17–20 and 275–278 (unitary reps in G/Γ) | none |
| 27 | P15_S6 l.84 | A.6.3(c) | Harish-Chandra (1968), Ch. I, Thm. 1 and Cor. | PARTLY | as #18 | marker kept |
| 28 | P15_S6 l.84 | A.6.3(c) | Borel–Jacquet (1979), §4 | PARTLY | zbMATH: PSPM 33 Part 1 (1979) 189–202; §4 not seen | marker kept |
| 29 | P15_S6 l.93 | A.6.4 | Jiang–Sun–Zhu, GAFA 20 (2010), Thm. A | VERIFIED | https://ar5iv.labs.arxiv.org/html/0908.1728 (arXiv:0908.1728): Theorem A, "dim Hom_{S_r}(π ⊗̂ π_0, χ_{S_r}) ≤ 1 holds"; zbMATH: GAFA 20 (2010) 690–709 | marker deleted, pages added. Thm. A covers U(p,q) with the Bessel data of the entry. |
| 30 | P15_S6 l.110 | A.6.5(a) | Clozel–Delorme, Ann. Sci. ÉNS 23 (1990), Thm. 1 | PARTLY | zbMATH: *Le théorème de Paley-Wiener invariant ... II*, Ann. Sci. ÉNS (4) 23 (1990) 193–228; Thm. 1 not seen | marker kept |
| 31 | P15_S6 l.110 | A.6.5(a) | "C. R. Acad. Sci. 1984" | WRONG (year) | zbMATH: the Clozel–Delorme CRAS notes are C. R. Acad. Sci. Paris Sér. I 300 (1985), 331–333 (function with trace 1 on δ₀, 0 on the other basic reps) and 385–387 (pseudo-coefficients and cohomology); their 1984 paper is Invent. Math. 77, 427–453 | corrected to "C. R. Acad. Sci. Paris Sér. I 300 (1985), 331–333" |
| 32 | P15_S6 l.136 | A.6.6(a) | Bernstein (1974), Thm. 2 | PARTLY | zbMATH: *All reductive p-adic groups are tame*, Funct. Anal. Appl. 8 (1974) 91–93; Thm. 2 not seen | marker kept |
| 33 | P15_S6 l.136 | A.6.6(b) | Flath, PSPM 33 Part 1 (1979), 179–183, Thm. 1 | PARTLY | zbMATH Zbl 0414.22019: *Decomposition of representations into tensor products*, PSPM 33 Part 1, 179–183 (data right); Thm. 1 not seen | marker kept |
| 34 | P15_S6 l.155 | A.6.7(a) | Capelli (1887) | VERIFIED | zbMATH: Math. Ann. 29 (1887) 331–338 (Cayley's Ω and polar operations) | none |
| 35 | P15_S6 l.155 | A.6.7(a) | Weyl, Ch. II, §4 | PARTLY | JFM 65.0058.02 (review with ToC): Ch. II "Vector invariants"; Zbl 0020.20601: the fundamental theorems are proved with Capelli's identity; §4 not seen | marker kept |
| 36 | P15_S6 l.155 | A.6.7(b) | Knapp, Ch. I, §5 (Cor. 1.10) | PARTLY | zbMATH review: Ch. 1 basic results on representations; §5, Cor. 1.10 not seen | marker kept |
| 37 | P15_S6 l.155 | A.6.7(c,d) | Weyl, Ch. VII | VERIFIED | JFM 65.0058.02: Ch. VII "Characters" | none |
| 38 | P15_S6 l.155 | A.6.7(c,d) | Zhelobenko, Ch. X, §66 | PARTLY | zbMATH: AMS Transl. Math. Monogr. 40 (1973), Nauka 1970; no chapter list | marker kept |
| 39 | P15_S6 l.155 | A.6.7(c,d) | Gelfand–Tsetlin, Dokl. 71 (1950), 825–828 | VERIFIED | zbMATH: *Finite-dimensional representations of the group of unimodular matrices*, Dokl. Akad. Nauk SSSR 71 (1950) 825–828 | none |
| 40 | P15_S6 l.173 | A.6.8 | Harish-Chandra (1966), §18 | PARTLY | paper as #4; §18 not seen | marker kept |
| 41 | P15_S6 l.173 | A.6.8 | Trombi–Varadarajan, Acta Math. 129 (1972), Thms. 2.1, 3.1 | PARTLY | zbMATH: Acta Math. 129 (1972) 237–280 (asymptotics of eigenfunctions, discrete spectrum); numbers not seen | marker kept |
| 42 | P15_S6 l.173 | A.6.8 | Wallach I, Ch. 4, 7 (§§7.2–7.4) | WRONG (sections) | Elsevier ToC: 7.2 "The Harish-Chandra transform", 7.3 and 7.4 orbital integrals; the decay material is 4.3 "Asymptotic behavior of matrix coefficients", 4.5, 7.1, 7.7 | corrected to "Wallach I, Ch. 4 and 7" |
| 43 | P15_S6 l.173 | A.6.8 | Miličić, Duke Math. J. 44 (1977) | VERIFIED | zbMATH: *Asymptotic behaviour of matrix coefficients of the discrete series*, Duke 44 (1977) 59–88 | none |
| 44 | P15_S6 l.182 | A.6.9 | Harish-Chandra, LNM 62, Ch. I, Thm. 1 | PARTLY | as #18 | marker kept |
| 45 | P15_S6 l.182 | A.6.9 | Borel–Jacquet (1979), §4, Thm. 4.3 | PARTLY | as #28 | marker kept |
| 46 | P15_S6 l.195 | A.6.10 | Radford, J. Algebra 58 (1979), 432–454, Thm. 3.1.1 | PARTLY | zbMATH: *A natural ring basis for the shuffle algebra...*, J. Algebra 58 (1979) 432–454 (data right); Thm. 3.1.1 not seen | marker kept |
| 47 | P15_S6 l.195 | A.6.10 | Reutenauer, Ch. 6, Thm. 6.1 | PARTLY | zbMATH Zbl 0798.17001 review: Ch. 6 "Shuffle algebra and subwords" shows the shuffle algebra is polynomial on Lyndon words; Thm. 6.1 not seen | marker kept |
| 48 | P15_S6 l.220 | A.6.11 | Hörmander, Vol. I, Ch. VIII | PARTLY | not looked up (quota) | marker kept |
| 49 | P15_S6 l.220 | A.6.11 | Hörmander, Vol. III, Ch. 18, Cor. 18.1.32 | PARTLY | zbMATH Zbl 0601.35001 review: Ch. XVIII "Pseudodifferential operators"; Cor. 18.1.32 not among the numbers listed | marker kept; Hörmander numbers the chapter XVIII |
| 50 | P15_S6 l.235 | A.6.12(a) | Weil, *L'intégration...*, Hermann 1940, Ch. II | VERIFIED | zbMATH/JFM review (Köthe): Ch. II Haar measure, homogeneous spaces; Act. Sci. Ind. 869, 1940 | marker deleted (with #51) |
| 51 | P15_S6 l.235 | A.6.12(a) | Folland, CRC 1995, §2.2 | VERIFIED | https://www.routledge.com/A-Course-in-Abstract-Harmonic-Analysis/Folland/p/book/9781498727136 : Ch. 2 lists Topological Groups, Haar Measure, ..., Modular Function, ..., Homogeneous Spaces (2nd ed., 2015; numbers by position) | marker deleted. 1st-ed. numbering inferred to be the same. |
| 52 | P15_S6 l.235 | A.6.12(b) | Folland, §2.4 | VERIFIED | as #51 (4th item "The Modular Function") | marker deleted (with #53) |
| 53 | P15_S6 l.235 | A.6.12(b) | Knapp, *Lie Groups Beyond an Introduction*, 2nd ed., 2002, Ch. VIII | VERIFIED | https://www.math.stonybrook.edu/~aknapp/books/beyond2digital.html : after the Introduction, the 8th chapter is "Integration" | none |
| 54 | P15_S6 l.235 | A.6.12(c) | Weil, *Adeles and Algebraic Groups*, Birkhäuser 1982, Ch. I | VERIFIED | zbMATH Zbl 0493.14028 (Dieudonné): Progress in Math. 23, 1982; Ch. I adelization of varieties and algebraic groups | marker deleted |
| 55 | P15_S6 l.257 | A.6.13(a) | Helgason, DGLGSS 1978, Ch. II, §3 | PARTLY | zbMATH: Pure Appl. Math. 80, AP 1978; no chapter list | marker kept |
| 56 | P15_S6 l.257 | A.6.13(b) | Weil, *L'intégration*, Ch. II | VERIFIED | as #50 | (marker shared with #57, kept) |
| 57 | P15_S6 l.257 | A.6.13(b) | Bourbaki, *Intégration*, Ch. VII, §2 | PARTLY | zbMATH Zbl 0156.03204: Fasc. XXIX, Ch. 7 "Mesure de Haar", Ch. 8, Hermann 1963; §2 not seen | marker kept |
| 58 | P15_S6 l.257 | A.6.13(b) | Folland, §2.6 | VERIFIED | as #51 (6th item "Homogeneous Spaces") | none |
| 59 | P15_S6 l.269 | A.6.14 | Halmos, *Measure Theory*, 1950, Ch. VII | VERIFIED | zbMATH review (Haupt): Ch. VII product measures, including infinitely many factors | marker deleted |
| 60 | P15_S6 l.269 | A.6.14 | Tate's thesis in Cassels–Fröhlich, AP 1967, Ch. XV | VERIFIED | zbMATH Zbl 0153.07403: 15th chapter, Tate, "Fourier analysis in number fields and Hecke's zeta-functions", 305ff. | marker deleted |
| 61 | P15_S6 l.292 | A.6.15(a) | Knapp, LGBI, Ch. I, polar decomposition proposition | PARTLY | Ch. I "Lie Algebras and Lie Groups" exists (#53); the proposition not seen | marker kept |
| 62 | P15_S6 l.292 | A.6.15(b) | Helgason, GGA 1984, Ch. I, §5 | PARTLY | zbMATH Zbl 0543.58001 review: Ch. I includes classical integral formulas for semisimple groups; §5 not seen | marker kept |
| 63 | P15_S6 l.292 | A.6.15(b) | Helgason, DGLGSS, Ch. X | PARTLY | as #55; St Andrews page quotes the preface citing "§5, Chapter X" for classification, not restricted roots of U(p,q) | marker kept |
| 64 | P15_S6 l.305 | A.6.16(a) | Raghunathan 1972, Ch. I | PARTLY | zbMATH: Ergebnisse 68, Springer 1972; no chapter list | marker kept |
| 65 | P15_S6 l.305 | A.6.16(b) | Raghunathan, Ch. II | PARTLY | as #64 | marker kept |
| 66 | P15_S6 l.305 | A.6.16(b) | Borel, *Introduction aux groupes arithmétiques*, 1969 | VERIFIED | as #21 | none |
| 67 | P15_S6 l.305 | A.6.16(b,c) | Platonov–Rapinchuk 1994, Ch. 5 | PARTLY | zbMATH Zbl 0841.20046: Pure Appl. Math. 139, AP 1994; adele groups among topics; Ch. 5 not seen | marker kept |
| 68 | P15_S6 l.305 | A.6.16(c) | Ono, Ann. of Math. 74 (1961) | VERIFIED | zbMATH: *Arithmetic of algebraic tori*, Ann. of Math. 74 (1961) 101–139 | none |
| 69 | P15_S6 l.305 | A.6.16(c) | Borel–Harish-Chandra, Ann. of Math. 75 (1962) | VERIFIED | zbMATH review: compactness and finite-measure criteria for G_R/G_Z | none |
| 70 | P15_S6 l.317 | A.6.17(a) | Hua, Transl. Math. Monogr. 6, AMS 1963 | PARTLY | zbMATH: TMM 6, AMS, record dated 1979 (iv+186 pp.); the 1963 date not seen | marker kept |
| 71 | P15_S6 l.317 | A.6.17(b) | Borel–Harish-Chandra (1962) | VERIFIED | as #69 | none |
| 72 | P15_S6 l.317 | A.6.17(b) | Borel, §13 | PARTLY | as #21 | marker kept |
| 73 | P15_S6 l.331 | A.6.18 | Harish-Chandra, LNM 62, Ch. I | PARTLY | as #18 | marker kept |
| 74 | P15_S6 l.331 | A.6.18 | Moeglin–Waldspurger, Ch. I | VERIFIED | as #25 (Ch. I: general theory of automorphic forms) | marker shared with #73, kept |
| 75 | P15_S6 l.348 | A.6.19 | Knapp, LGBI, Ch. IV–V | VERIFIED | as #53: 4th and 5th chapters "Compact Lie Groups", "Finite-dimensional Representations" | none |
| 76 | P15_S6 l.348 | A.6.19 | Bröcker–tom Dieck, GTM 98, 1985, Ch. VI | PARTLY | zbMATH Zbl 0581.22009 (Vogan): highest weights, Weyl character formula covered; Ch. VI not seen | marker kept |
| 77 | P15_S6 l.348 | A.6.19(b) | Goodman–Wallach, GTM 255, 2009, Ch. 3 (§3.2) | PARTLY | zbMATH review: Ch. 3 Cartan's highest-weight theory; §3.2 not seen | marker kept |
| 78 | P15_S6 l.348 | A.6.19(b) | Weyl, Ch. VII | VERIFIED | as #37 | none |
| 79 | P15_S6 l.363 | A.6.20(a,b) | Jacobson, *Lie Algebras*, 1962, Ch. III, Ch. VII | PARTLY | zbMATH (Freudenthal): Interscience Tracts 10, 1962; complete reducibility and irreducible reps covered; chapters not listed | marker kept |
| 80 | P15_S6 l.363 | A.6.20 | Humphreys, GTM 9, §6.3, §§20–21, §17.3 | PARTLY | zbMATH: GTM 9, 1972; no section list | marker kept |
| 81 | P15_S6 l.363 | A.6.20(c) | Dixmier, *Enveloping Algebras*, 1977, Ch. 7 | PARTLY | zbMATH review (GSM 11 reprint): Ch. 7 reps linked to a Cartan subalgebra; tensor-product weights not seen there | marker kept |
| 82 | P15_S6 l.363 | A.6.20(d) | Dixmier, Ch. 2 (PBW) | VERIFIED | same review: Ch. 2 "Enveloping algebras"; North-Holland Math. Library 14, 1977 | marker deleted |
| 83 | P15_S6 l.376 | A.6.21 | Asherova–Smirnov–Tolstoy, Mat. Zametki 26 (1979) | VERIFIED | zbMATH: Mat. Zametki 26 (1979) 15–25 (projection operators for semisimple complex Lie algebras) | marker (shared) kept |
| 84 | P15_S6 l.376 | A.6.21 | Zhelobenko, Izv. 52 (1988) | VERIFIED | zbMATH Zbl 0659.17010: Izv. 52 no. 4 (1988) 758–773 | none |
| 85 | P15_S6 l.376 | A.6.21 | Molev, Handbook of Algebra 4, 2006, §2 | PARTLY | https://arxiv.org/abs/math/0211289 : Handbook of Algebra 4 (2006) 109–170; §2 not seen | marker kept |
| 86 | P15_S6 l.390 | A.6.22 | Macdonald, 2nd ed. 1995, Ch. I: (5.12), §3 Ex. 4, (5.16) | PARTLY | zbMATH: OUP 1995, 2nd ed.; formula numbers not seen | marker kept |
| 87 | P15_S6 l.404 | A.6.23(a) | Godement, CRAS 225 (1947) | VERIFIED | as #2 | none |
| 88 | P15_S6 l.404 | A.6.23(a) | Dixmier, *Les C\*-algèbres...*, 1964, Ch. 14 | PARTLY | zbMATH: Gauthier-Villars 1964, xi+382 pp.; no chapter list | marker kept |
| 89 | P15_S6 l.404 | A.6.23(c) | Knapp RTSG, Ch. IX | VERIFIED | as #3 (Ch. 9 discrete series) | marker deleted |
| 90 | P15_S6 l.417 | A.6.24(a) | Dixmier, *C\*-algèbres*, Ch. 2 | PARTLY | as #88 | marker kept |
| 91 | P15_S6 l.417 | A.6.24(b) | Dixmier, *Algèbres d'opérateurs...*, 1957, Ch. I, §3 | PARTLY | zbMATH: Cahiers Sci. XXV, Gauthier-Villars 1957; no chapter list | marker kept |
| 92 | P15_S6 l.417 | A.6.24(b) | Kadison–Ringrose I, 1983, Ch. 5 | VERIFIED (secondary) | zbMATH: Pure Appl. Math. 100, AP 1983, keywords include double commutant theorem; exercise vol. III lists 5th chapter "Elementary von Neumann algebra theory" | marker shared with #91, kept |
| 93 | P15_S6 l.417 | A.6.24(c) | Poulsen, J. Funct. Anal. 9 (1972) | VERIFIED | zbMATH: *On C∞-vectors and intertwining bilinear forms...*, JFA 9 (1972) 87–120 | marker deleted, pages added |
| 94 | P15_S6 l.433 | A.6.25(a) | Gårding, PNAS 33 (1947) | VERIFIED | zbMATH: PNAS 33 (1947) 331–332 | none |
| 95 | P15_S6 l.433 | A.6.25(a,b,d) | Wallach I, Ch. 1 and 3 | VERIFIED | Elsevier ToC: 1.6 "C∞ vectors and analytic vectors"; Ch. 3 (g,K)-modules | marker shared with #96, kept |
| 96 | P15_S6 l.433 | A.6.25(a,b,d) | Warner I, 1972, Ch. 4 | PARTLY | zbMATH: Grundlehren 188, Springer 1972; no chapter list | marker kept |
| 97 | P15_S6 l.433 | A.6.25(c) | Harish-Chandra, Trans. AMS 75 (1953) | VERIFIED | as #11 | none |
| 98 | P15_S6 l.446 | A.6.26 | Zuckerman, Ann. of Math. 106 (1977) | VERIFIED | zbMATH: Ann. of Math. 106 (1977) 295–308 | marker shared with #99, kept |
| 99 | P15_S6 l.446 | A.6.26 | Vogan 1981, chapter on translation functors | PARTLY | as #8; chapter not seen | marker kept |
| 100 | P15_S6 l.446 | A.6.26 | Knapp RTSG, Ch. XII (limits of discrete series) | VERIFIED | zbMATH review: Ch. 12 exhaustion and limits of discrete series | marker deleted |
| 101 | P15_S11 l.19 | A.11.1 | Tate (1962) | VERIFIED | zbMATH: *Duality theorems in Galois cohomology over number fields*, Proc. ICM 1962, 288–295 | none |
| 102 | P15_S11 l.19 | A.11.1 | Milne, ADT, Ch. I, §2, Thms. I.2.1, I.2.6, I.2.8 | PARTLY | https://en.wikipedia.org/wiki/Local_Euler_characteristic_formula cites Milne 2006, Thm. I.2.8 for the local Euler characteristic; I.2.1, I.2.6 not seen | marker kept |
| 103 | P15_S11 l.19 | A.11.1 | NSW, Ch. VII, §§2–3 | PARTLY | Geisser–Schmidt, arXiv:1709.06913 (ar5iv): local duality is NSW (7.2.6), (7.2.17); zbMATH: Ch. VII local fields; §3 not seen | marker kept |
| 104 | P15_S11 l.44 | A.11.2 | Poitou (1967) | VERIFIED | zbMATH: *Cohomologie galoisienne des modules finis*, Dunod 1967 | none |
| 105 | P15_S11 l.44 | A.11.2 | Milne, ADT, Ch. I, §§4–5 | VERIFIED | bookmark outline of https://mail.jmilne.org/math/Books/ADTnot.pdf : §4 "Global fields", §5 "Global Euler-Poincaré characteristics" | marker deleted (with #106) |
| 106 | P15_S11 l.44 | A.11.2 | NSW, Ch. VIII, Thm. 8.6.10 | VERIFIED (secondary) | Geisser–Schmidt, arXiv:1709.06913 (ar5iv): cite NSW (8.6.7), (8.6.10) for Poitou–Tate duality and the exact sequence | marker deleted |
| 107 | P15_S11 l.44 | A.11.2(d) | Wiles 1995, Ann. of Math. 141, Prop. 1.6 | VERIFIED (secondary) | arXiv:2011.04374 (ar5iv), proof of its Thm. 3.4: "This is [38] Proposition 1.6", [38] = Wiles, Modular elliptic curves...; zbMATH: 141 (1995) 443–551 | marker deleted |
| 108 | P15_S11 l.56 | A.11.3(a) | Ferrero–Washington (1979, Ann. of Math. 109) | VERIFIED | zbMATH: Ann. of Math. 109 (1979) 377–395 | none |
| 109 | P15_S11 l.56 | A.11.3(a) | Washington, Thm. 7.15, §13.2, Thm. 13.13 | PARTLY | zbMATH reviews (1st, 2nd ed.): Ch. 7 contains μ = 0; Ch. 13 §3 Iwasawa's μpⁿ+λn+ν; numbers not seen | marker kept. If §13.2 is meant for Iwasawa's formula, the review places it in §13.3. |
| 110 | P15_S11 l.56 | A.11.3(b) | Sinnott (1984, Invent. Math. 75, §2) | PARTLY | zbMATH (Washington's review): Invent. Math. 75 (1984) 273–282, new proof of μ = 0 by a proposition on rational functions; §2 not seen | marker kept |
| 111 | P15_S11 l.77 | A.11.4 | Stickelberger 1890 | VERIFIED | zbMATH: Math. Ann. 37 (1890) 321–367 | marker deleted (one marker for #111–117) |
| 112 | P15_S11 l.77 | A.11.4 | Coates–Sinnott 1974 | VERIFIED | zbMATH: Invent. Math. 24 (1974) 149–161, Stickelberger for higher K-groups | as #111 |
| 113 | P15_S11 l.77 | A.11.4 | Mazur–Wiles 1984 | VERIFIED | zbMATH: Invent. Math. 76 (1984) 179–330 | as #111 |
| 114 | P15_S11 l.77 | A.11.4 | Wiles 1990 | VERIFIED | zbMATH: Ann. of Math. 131 (1990) 493–540 | as #111 |
| 115 | P15_S11 l.77 | A.11.4 | Kolyvagin 1990 | VERIFIED | zbMATH: *Euler systems*, Grothendieck Festschrift II, PM 87 (1990) 435–483 | as #111 |
| 116 | P15_S11 l.77 | A.11.4 | Rubin 1990 | VERIFIED | zbMATH: appendix "The main conjecture" to Lang, *Cyclotomic Fields I and II*, GTM 121 (1990) | as #111 |
| 117 | P15_S11 l.77 | A.11.4 | Greither 1992 | VERIFIED | zbMATH: Ann. Inst. Fourier 42 (1992) 449–500 | as #111 |
| 118 | P15_S11 l.95 | A.11.5 | Borel (1974) | VERIFIED | zbMATH: *Stable real cohomology of arithmetic groups*, Ann. Sci. ÉNS (4) 7 (1974) 235–272 | marker deleted (one for #118–122) |
| 119 | P15_S11 l.95, l.97 | A.11.5 | van der Kallen (1980), Invent. Math. 60 (1980) | VERIFIED | zbMATH Zbl 0415.18012: *Homology stability for linear groups*, Invent. Math. 60 (1980) 269–295 | marker at l.97 deleted, pages added |
| 120 | P15_S11 l.95 | A.11.5 | Soulé (1979) | VERIFIED | zbMATH: Invent. Math. 55 (1979) 251–295 | as #118 |
| 121 | P15_S11 l.95 | A.11.5 | Soulé (2003) | VERIFIED | zbMATH: *A bound for the torsion in the K-theory of algebraic integers*, Doc. Math. Extra Vol. Kato (2003) 761–788 | as #118 |
| 122 | P15_S11 l.95 | A.11.5 | Dwyer–Friedlander (1985) | VERIFIED | zbMATH: Trans. AMS 292 (1985) 247–280 | as #118 |
| 123 | P15_S11 l.120 | A.11.6.L2 | Wiles, Ann. of Math. 141 (1995) | VERIFIED | as #107 | marker shared with #124, kept |
| 124 | P15_S11 l.120 | A.11.6.L2 | Darmon–Diamond–Taylor, §2 | PARTLY | zbMATH: Current Developments in Math. 1995, 1–107; §2 not seen | marker kept |
| 125 | P15_S11 l.136, l.153, l.186 | A.11.6.L4, rem. | Rubin, *Euler Systems*, Ann. of Math. Stud. 147, Ch. II and IV | PARTLY | https://press.princeton.edu/node/15108 : book data (AM-147, 2000) right; chapter list not on the page | marker kept; the book numbers chapters 1–9 in arabic |
| 126 | P15_S11 l.181 | A.11.6 comparison | Kato, Astérisque 295 (2004), §14 | PARTLY | https://www.numdam.org/item/AST_2004__295__117_0 : Astérisque 295 (2004) 117–290; §14 not seen | cross-reference to A.11.10 added (request of P12_S7) |
| 127 | P15_S11 l.186 | rem. A.11.6 | Flach, Invent. Math. 109 (1992) | VERIFIED | zbMATH: Invent. Math. 109 (1992) 307–327, extends Kolyvagin's method to the symmetric square | marker shared with #125, kept |
| 128 | P15_S11 l.186 | rem. A.11.6 | Greenberg, Adv. Stud. Pure Math. 17 (1989) | VERIFIED | zbMATH: *Iwasawa theory for p-adic representations*, ASPM 17 (1989) 97–137 | as #127 |
| 129 | P15_S11 l.198 | A.11.7 | Borel 1983, Duke Math. J. 50 | VERIFIED | zbMATH: *Regularization theorems in Lie algebra cohomology. Applications*, Duke 50 (1983) 605–623 | marker shared with #130, kept |
| 130 | P15_S11 l.198 | A.11.7 | Borel–Wallach, Ch. VII | PARTLY | zbMATH review of the 2nd ed. (2000): Ch. VII relates cohomology of discrete subgroups to (g,K)-cohomology, for cocompact subgroups | note: for the non-cocompact GL_a(E) the injectivity rests on Borel 1983; not edited |
| 131 | P15_S11 l.217 | A.11.8 | NSW, Ch. I, §4 | PARTLY | zbMATH: Ch. I cohomology of profinite groups; §4 not seen | marker kept |
| 132 | P15_S11 l.234 | A.11.9 | Grothendieck, Sém. Bourbaki exp. 195 (1960), §3 | PARTLY | https://numdam.org/item/SB_1958-1960__5__369_0/ : exp. 195, Sém. Bourbaki 5, 369–390 (1960); §3 not seen | marker kept |
| 133 | P15_S11 l.247 | A.11.10 | Kato, Astérisque 295 (2004), 117–290, §§12–14 | PARTLY | as #126 (pages right; zbMATH review: Euler system, explicit reciprocity law) | marker kept |
| 134 | P15_S11 l.247 | A.11.10 | Scholl, LMS Lecture Note Ser. 254, 1998 | VERIFIED | zbMATH Zbl 0952.11015: *An introduction to Kato's Euler systems*, LMS LNS 254 (1998) 379–460 | none |
| 135 | P15_S11 l.247 | A.11.10 | Rubin, *Euler Systems* (2000), Ch. II–IV | PARTLY | as #125 | marker kept |
| 136 | P15_S11 l.247 | A.11.10 | Shimura (1971), Ch. 6 | PARTLY | zbMATH: Publ. Math. Soc. Japan 11, Iwanami/Princeton 1971; no chapter list | (no marker on this item) |
| 137 | P15_S11 l.247 | A.11.10 | Coleman, Invent. Math. 53 (1979) | VERIFIED | zbMATH: *Division values in local fields*, Invent. Math. 53 (1979) 91–116 | none |

Totals: 137 rows; VERIFIED 70 (3 of them secondary: rows 92, 106, 107), PARTLY 64, WRONG 2, NOT FOUND 1.

Attributions. Where a source showed the content (Jiang–Sun–Zhu Thm. A; Casselman's globalisation; Coates–Sinnott; Clozel–Delorme's CRAS note on pseudo-coefficients; Kato's Euler system; Flach; Borel–Harish-Chandra), the result attributed in the entry is the one the work proves. One case is open: Borel–Wallach Ch. VII is described by its zbMATH review as treating cocompact discrete subgroups, while A.11.7 needs Borel's injectivity for the non-cocompact GL_a(E); that is Borel 1983, cited alongside (row 130).

## STATEMENTS TO REVIEW

No source I opened shows a statement in these files to be false. The following requests from other editors ask for changes to statements or to the form of entries; I did not edit them.

1. `res:A.6.8`(b), requests of P6_S6_g (passes 1 and 2): (b) restates `res:P6.S6.R43e` as a result of the literature; the request is to cite `res:P6.S6.R43e` (and `res:P6.S6.R43e.L15` for the non-vanishing) instead. Both labels exist (`sections/P6_S6_g.tex` l.385 and l.278). That changes what A.6.8(b) claims to rest on, and possibly its origin mark, so it is the editor's call.
2. `res:A.6.7`(b), request of P6_S5_a (passes 1 and 2): add a sentence covering the unfolding over a definite unitary group used in `res:P6.S5.R05`(i) (Lean `GlobalTheory.T.unfolding_schur_orthogonality_definite_coefficients`), if (b) does not already cover it. This would be a change to the statement.
3. `res:A.6.2`(a), request of P6_S8_d (optional): add "K-finite vectors are dense in the smooth vectors (Fréchet topology)". `res:A.6.25`(b) already states this density; a cross-reference may be enough.
4. `res:A.6.1`(b), requests of P8_S5_f and P8_S5_g: state multiplicity one of the lowest K_ε-type explicitly. The current statement already says "with multiplicity one: exactly one irreducible K_ε-invariant subspace ... has highest weight Λ". No change seems needed; listed so that the request can be closed.

Other requests seen, not about statements or references: P6_S8_b (no change needed; an optional list of what Part VI uses from A.6.2(a)); P6_S8_c (optional addition to `rem:A65-ledger`); P9_S6_d (c), (d) (finite covolume, bounded symmetric domain) are already entry `res:A.6.17`.

## CORRECTIONS MADE

Reference corrections (3):
1. P15_S6 l.110 (`res:A.6.5`(a)): "C. R. Acad. Sci. 1984" → "C. R. Acad. Sci. Paris Sér. I 300 (1985), 331–333" (row 31).
2. P15_S6 l.173 (`res:A.6.8`): "Wallach I, Ch. 4, 7 (§§7.2–7.4)" → "Wallach I, Ch. 4 and 7" (row 42).
3. P15_S6 l.84 (`res:A.6.3`(a)): "Godement (1966), Exp. 12–14" flagged "(attribution not confirmed)" (row 20).

Markers deleted (16): P15_S6 l.42 (Vogan/Knapp XV), l.93 (Jiang–Sun–Zhu; pages 690–709 added), l.235 (three: Weil/Folland §2.2; Folland §2.4/Knapp VIII; Weil, Adeles Ch. I), l.269 (two: Halmos Ch. VII; Cassels–Fröhlich Ch. XV), l.363 (Dixmier Ch. 2), l.404 (Knapp Ch. IX), l.417 (Poulsen; pages 87–120 added), l.446 (Knapp Ch. XII); P15_S11 l.44 (two: Milne/NSW 8.6.10; Wiles Prop. 1.6), l.77 (A.11.4 attribution list), l.95 (A.11.5 attribution list), l.97 (van der Kallen; pages 269–295 added).

Other edits to reference text:
- P15_S6 l.7: the sentence saying every number "is cited from memory and flagged accordingly" now says that numbers which could not be checked against a table of contents, review or citing source are flagged. Numbers checked here are no longer flagged.
- P15_S11 l.181 (`res:A.11.6`, Comparison): cross-reference `\cref{res:A.11.10}` added after "yield this system", per the request of P12_S7. The theorem number it asked to drop was no longer in the text.

No statement, label, `\Lean` line or entry order was changed.
