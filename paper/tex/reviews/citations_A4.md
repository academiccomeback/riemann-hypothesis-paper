# Citation and attribution check: Appendix A.4 (P15_S4.tex, res:A.4.1 to res:A.4.46)

Checked 2026-12-02 (group A4). The format follows `citations_P1.md`. Verdicts: VERIFIED = the work exists as cited and the numbered item, chapter or section was seen in a source I opened (a table of contents counts for a chapter or section; "chapter level" means the chapter was seen but not the section); PARTLY = the work is right (or very probably right) but the number or detail was not seen in a source I could open; WRONG = contradicted by what I saw; NOT FOUND = no trace.

## Limits of this check

- **Search budget.** The shared web-search budget for this run ran out after about 30 searches. After that I could only fetch pages whose address I already had. Many citations got no search of their own, so their verdict is PARTLY by default, not because anything was found against them.
- **Sources that could not be opened.** Springer (link.springer.com, front-matter PDFs), zbMATH, MAA reviews, the AMS journal pages, JSTOR-hosted articles and several library catalogues refused automated access (403/401/303 to a login). The fetch tool could not decode PDF files (compressed streams or scanned images without a text layer). Affected: Ribet's copy of Deligne–Ribet, the Numdam PDFs, Harcos–Soundararajan's PDF, Milne's Tokyo–Nikko contents file (too large) and a McGill course copy.
- **What worked.**
  - Google Books summary pages. The one for Neukirch's *Algebraic Number Theory* gave the full section list of all seven chapters. For each chapter, the chapter title stands in for its first section.
  - ar5iv HTML versions of arXiv papers, which I used for theorem numbers quoted by citing authors.
  - EuDML and Numdam bibliographic records.
  - Wikipedia reference lists.
- **Not checked at all.** No authorised copy of these books was opened, so none of their theorem or section numbers was seen: Cassels–Fröhlich (sections of Chs. II, VI, VII, XV), Serre's *Local Fields* / *Corps locaux* (chapter order only), Lang's *Algebra*, O'Meara, Scharlau, Curtis–Reiner, Serre's *Linear Representations* and *Abelian ℓ-adic Representations*, Neukirch–Schmidt–Wingberg, Borel (*Linear Algebraic Groups*, *Introduction aux groupes arithmétiques*), Jacobson, Folland, Hardy–Wright, Bourbaki, Dieudonné and Hahn–O'Meara.
- **Search-engine excerpts.** Where a statement is supported only by a search-engine excerpt of a page I did not open, the verdict is PARTLY and the note says so.
- **Evidence file.** A short log of what was opened is in `E:/Riemann Hypothesis/paper/tex/build/scratch_appx/work_cit_A4/evidence_log.md`.
- **How the Neukirch section numbers were derived.** The Google Books list (https://books.google.com/books?id=hS3qCAAAQBAJ&newbks=0) gives section titles with pages but no § numbers. I numbered them in order, taking each chapter title as standing for §1. Two checks make me confident in this. The sequence matches the known count (Ch. VI has 8 sections, Ch. VII has 13). A search excerpt of a second contents listing (Weltbild) independently gives "§5 The Global Reciprocity Law (p. 385), §6 Global Class Fields (p. 395), §7 The Ideal-Theoretic Version … (p. 405)". In the table this source is called "Neukirch TOC". It shows these sections:
  - **Ch. I:** §9 Hilbert's Ramification Theory; §10 Cyclotomic Fields.
  - **Ch. II:** §3 Valuations; §4 Completions; §5 Local Fields; §6 Henselian Fields; §7 Unramified and Tamely Ramified Extensions; §8 Extensions of Valuations; §9 Galois Theory of Valuations.
  - **Ch. III:** §2 Different and Discriminant.
  - **Ch. IV:** §3 Abstract Galois Theory.
  - **Ch. V:** §2 The Norm Residue Symbol over Q_p; §3 The Hilbert Symbol; §4 Formal Groups; §5 Generalized Cyclotomic Theory.
  - **Ch. VI:** §5 The Global Reciprocity Law; §6 Global Class Fields; §7 The Ideal-Theoretic Version of Class Field Theory.
  - **Ch. VII:** §5 The Dedekind Zeta Function; §6 Hecke Characters; §7 Theta Series of Algebraic Number Fields; §8 Hecke L-series; §11 The Artin Conductor; §13 Density Theorems.

## Table

| # | File, line | Entry | Citation as printed | Verdict | Evidence (URL; at most one short quotation, under 15 words) | Correction made / note |
|---|---|---|---|---|---|---|
| 1 | P15_S4 l.8 | Sources paragraph | Cassels–Fröhlich (1967), Neukirch (1999), Scharlau (1985), O'Meara (1973), Platonov–Rapinchuk (1994), Shimura (1971), Silverman (1994), Lang (1994), Serre (1977, 1989), Curtis–Reiner (1962) | PARTLY | Years seen: C–F first printed 1967 (Google Books, LMS 2010 reprint, https://books.google.com/books?vid=ISBN0950273422); P–R 1994 (https://books.google.com/books?vid=ISBN9780125581806); Shimura 1971; Silverman 1994; Lang *ANT* 1994; Serre *Linear Representations* 1977 and Curtis–Reiner 1962 (Wikipedia reference lists, rows 37, 47). Scharlau 1985 from a search excerpt only. O'Meara 1973 (the book first appeared 1963) and Serre 1989 not seen. | The sentence on markers was reworded, since some markers were removed (see CORRECTIONS MADE). The "works cited" list does not name the works cited by the 2 Dec entries (Lang *Algebra* and *Elliptic Functions*, Serre *Local Fields* and *Course in Arithmetic*, Hardy–Wright, Bourbaki, NSW, Borel, Jacobson, Folland, Weil, Dieudonné, Hahn–O'Meara, Kottwitz, Carayol). "Lang (1994)" is *ANT* only. Not edited. |
| 2 | l.19 | A.4.1 | Artin (1927) | VERIFIED | https://en.wikipedia.org/wiki/Artin_reciprocity_law : "Beweis des allgemeinen Reziprozitätsgesetzes", Abh. Math. Sem. Hamburg 5, 353–363 | none |
| 3 | l.19 | A.4.1 | Takagi (1920) | PARTLY | no source opened (search budget) | Standard attribution (J. Coll. Sci. Tokyo 41 (1920)); not checked. |
| 4 | l.19 | A.4.1 | Tate in Cassels–Fröhlich, Ch. VII (§§5–7) | PARTLY | Ch. VII = Tate, "Global class field theory", pp. 162–203, from search excerpts only | Section numbers not seen. |
| 5 | l.19 | A.4.1 | Neukirch, Ch. VI (Thms 5.5, 6.1, 6.3, Cor. 6.6) | PARTLY | https://ar5iv.labs.arxiv.org/html/2210.13412 : "Artin's reciprocity law [2] (cf. [11, Ch. VI, Th. 5.5])"; Neukirch TOC: §6 Global Class Fields | 5.5 confirmed (Artin reciprocity). 6.1, 6.3 and 6.6 not seen. Marker kept. |
| 6 | l.28 | A.4.2 | Chebotarev (1926) | VERIFIED | https://en.wikipedia.org/wiki/Chebotarev_density_theorem : Math. Ann. 95 (1926), 191–228 | none |
| 7 | l.28 | A.4.2 | Neukirch, Ch. VII, Thm 13.4 | VERIFIED | https://ar5iv.labs.arxiv.org/html/2210.13412 : "Chebotarev's density theorem [4, 5] (cf. [11, Ch. VII, Th. 13.4])" | Marker removed. |
| 8 | l.40 | A.4.3 | Hasse (1931) | VERIFIED | https://en.wikipedia.org/wiki/Hasse_norm_theorem : Nachr. Ges. Wiss. Göttingen, Math.-Phys. Kl. 1931, 64–69 | none |
| 9 | l.40 | A.4.3 | Tate in Cassels–Fröhlich, Ch. VII, §9 | PARTLY | as #4 | Section not seen. |
| 10 | l.40 | A.4.3 | O'Meara, §66 (Thm 66:1), §63 (Thm 63:19) | PARTLY | nothing opened; Springer refused | The content (Hasse–Minkowski; dimension ≥ 5 isotropic over local fields) is standard. Numbers not seen. |
| 11 | l.40 | A.4.3 | Landherr (1936) | PARTLY | search excerpt only (Ranicki's copy of the paper, described as Landherr's 1935 paper on hermitian forms) | Abh. Math. Sem. Hamburg 11 (1935/36). The year was not confirmed from an opened source. |
| 12 | l.40 | A.4.3 | Jacobowitz (1962) | PARTLY | no source opened | Amer. J. Math. 84 (1962) is standard; not checked. |
| 13 | l.40 | A.4.3 | Scharlau, Ch. 10 (§10.6, Thms 10.6.1, 10.6.2, 10.6.4) | PARTLY | search excerpt: Grundlehren 270 (1985), 10 chapters | Section and theorem numbers not seen. |
| 14 | l.51 | A.4.4 | Kneser (1965) | VERIFIED | https://ar5iv.labs.arxiv.org/html/1207.4425 bibliography: "Starke Approximation in algebraischen Gruppen. I., J. reine und angew. Math. 218(1965)" | none |
| 15 | l.51 | A.4.4 | Platonov (1969) | VERIFIED | same page: Izv. Akad. Nauk SSSR Ser. Mat. 33 (1969), 1211–1219 (strong approximation and Kneser–Tits) | none |
| 16 | l.51 | A.4.4 | Platonov–Rapinchuk, Thm 7.12 | VERIFIED | https://ar5iv.labs.arxiv.org/html/0906.3456 : "le théorème d'approximation forte (voir théorème 7.12 de [PR94])" | none |
| 17 | l.51 | A.4.4 | Platonov–Rapinchuk, Thm 7.7, Ch. 7 | PARTLY | not seen | Marker kept. |
| 18 | l.51 | A.4.4 | Borel (1963, Publ. Math. IHÉS 16, Thm 5.1) | PARTLY | https://www.numdam.org/item/PMIHES_1963__16__5_0 : "Some finiteness properties of adele groups over number fields", pp. 5–30 | Bibliographic data VERIFIED. Thm 5.1 not seen (Numdam PDF not decodable). |
| 19 | l.51 | A.4.4 | Platonov–Rapinchuk, Thm 5.1 | VERIFIED | https://ar5iv.labs.arxiv.org/html/0906.3456 : "la finitude du nombre de classes d'un tore (voir théorème 5.1 de [PR94])" | none |
| 20 | l.68 | A.4.5 | Shimura, Ch. 5 (Thms 5.4, 5.5, 5.7) | PARTLY (chapter VERIFIED) | https://books.google.com/books?vid=ISBN9780691080925 : chapter "Abelian extensions of imaginary quadratic fields and complex [multiplication]", p. 111 (fifth chapter) | Theorem numbers not seen. |
| 21 | l.68 | A.4.5 | Shimura, Ch. 7 (§7.3, Thm 7.9) | PARTLY (chapter VERIFIED) | same: "Zetafunctions of algebraic curves and abelian varieties", p. 167 | §7.3 and Thm 7.9 not seen. |
| 22 | l.68 | A.4.5 | Silverman, Ch. II (Thms II.4.3, II.5.6, II.6.1, II.8.2, §II.10) | PARTLY (chapter VERIFIED) | https://books.google.com/books?vid=ISBN9780387943282 : Ch. II, elliptic curves with CM, incl. class field theory, Hilbert class field, L-series | Theorem numbers not seen. |
| 23 | l.68 | A.4.5 | Lang, *Elliptic Functions*, Chs. 5, 10–12 | PARTLY | https://books.google.com/books?vid=ISBN9780387965086 : 2nd ed., Springer 1987, GTM 112 (chapter list hidden) | Chapter numbers not seen. |
| 24 | l.80 | A.4.6 | Hecke (1920) | PARTLY | no source opened | Math. Z. 6 (1920) is standard; not checked. |
| 25 | l.80 | A.4.6 | Tate (1950, Cassels–Fröhlich, Ch. XV, §§4–5) | PARTLY | Ch. XV = "Fourier Analysis in Number Fields and Hecke's Zeta-Functions", search excerpt only | Section numbers not seen. |
| 26 | l.80 | A.4.6 | Lang, Ch. XIV (Thms 1, 6, 8) and Ch. XV (§5) | PARTLY | https://books.google.com/books?vid=ISBN9780387942254 : Part Three, Ch. XIII p. 243; XIV–XVI on functional equations, Tauberian theorems, explicit formulas | Chapters consistent; theorem numbers and §XV.5 not seen. |
| 27 | l.92 | A.4.7 | Klingen (1962) | VERIFIED | https://eudml.org/doc/160910 : "Über die Werte der Dedekindschen Zetafunktion", Math. Ann. 145 (1962), 265–272 | none |
| 28 | l.92 | A.4.7 | Siegel (1969) | PARTLY | search excerpts only: "Berechnung von Zetafunktionen an ganzzahligen Stellen", Nachr. Akad. Wiss. Göttingen 1969, 87–102 | Attribution "Siegel and Klingen" for rationality confirmed (row 31 source). |
| 29 | l.92 | A.4.7 | Shintani (1976, J. Fac. Sci. Univ. Tokyo 23, Prop. 1, Thm 1) | PARTLY | https://ar5iv.labs.arxiv.org/html/1209.5018 bibliography: J. Fac. Sci. Univ. Tokyo Sect. IA Math. 23 (1976), 393–417 | Bibliographic data VERIFIED (journal section is "Sect. IA"). Prop. 1 and Thm 1 not seen. |
| 30 | l.92 | A.4.7 | Deligne–Ribet (1980, Invent. Math. 59, Thm 0.4, §1) | PARTLY | https://eudml.org/doc/142740 : Invent. Math. 59 (1980), 227–286 | Bibliographic data VERIFIED. Thm 0.4 not seen (Ribet's PDF is a scan). |
| 31 | l.92 | A.4.7 | Cassou-Noguès (1979) | VERIFIED | https://ar5iv.labs.arxiv.org/html/1209.5018 : Invent. Math. 51 (1979), 29–59, cited with Deligne–Ribet for p-adic L-functions | none |
| 32 | l.92 | A.4.7 | Hecke (1917) | VERIFIED (history) | https://en.wikipedia.org/wiki/Dedekind_zeta_function : "Hecke was first to prove analytic continuation and functional equation … in 1917" | The title of the 1917 paper was not seen. |
| 33 | l.92 | A.4.7 | Neukirch, Ch. VII, §5 | VERIFIED | Neukirch TOC: "The Dedekind Zeta Function", p. 457 | The marker on l.92 is kept (rows 28–30). |
| 34 | l.104 | A.4.8 | Weil (1956) | PARTLY | search excerpts only: Proc. Int. Symp. ANT Tokyo–Nikko 1955, pp. 1–7 (cited thus by Taniyama, JMSJ 1957) | Volume appeared 1956. Not opened. |
| 35 | l.104 | A.4.8 | Serre, *Abelian ℓ-Adic Representations*, Chs. II–III | PARTLY | not seen | — |
| 36 | l.104 | A.4.8 | Fontaine (1979/1982) | PARTLY | not seen | — |
| 37 | l.113 | A.4.9 | Brauer 1947 | PARTLY | search excerpts only: "On Artin's L-series with general group characters", Ann. of Math. 48 (1947), 502–514; Wikipedia (https://en.wikipedia.org/wiki/Brauer%27s_theorem_on_induced_characters) says the theorem was proved in 1946 | Year 1947 = publication. Fine. |
| 38 | l.113 | A.4.9 | Serre, *Linear Representations*, §10.5, Thm 19 | PARTLY (chapter VERIFIED) | same Wikipedia page cites Serre (1977), Part II, Chapter 10 for Brauer's theorem | §10.5 and Thm 19 not seen. |
| 39 | l.113 | A.4.9 | Deligne, *Modular Functions II*, 1973, Prop. 1.5 | PARTLY | not seen | — |
| 40 | l.125 | A.4.10 | Lubin–Tate, Ann. of Math. 81 (1965), 380–387 | VERIFIED | https://en.wikipedia.org/wiki/Kronecker%E2%80%93Weber_theorem references: "Formal complex multiplication in local fields", Ann. of Math. 81 (2): 380–387 | none |
| 41 | l.125 | A.4.10 | Serre in Cassels–Fröhlich, Ch. VI (§§1–3) | PARTLY | not seen | Marker kept. |
| 42 | l.125 | A.4.10 | Neukirch, Ch. V (§§2–5) | VERIFIED after correction | Neukirch TOC: Ch. V "Local Class Field Theory" p. 316; §2 Norm Residue Symbol over Q_p 327; §3 Hilbert Symbol; §4 Formal Groups; §5 Generalized Cyclotomic Theory | **Corrected to §§1–5.** §§4–5 carry Lubin–Tate theory. But local reciprocity, part (a), is in the chapter's opening §1 (pp. 316–326), which the printed range left out. |
| 43 | l.136 | A.4.11 | Furtwängler (1930) via Artin's transfer | VERIFIED | https://en.wikipedia.org/wiki/Principal_ideal_theorem : Abh. Math. Sem. Hamburg 7 (1): 14–36, dated 1929; Artin reduced it to the transfer | Vol. 7 is dated 1929/1930; 1930 is acceptable. |
| 44 | l.136 | A.4.11 | Neukirch, Ch. VI, Thm 7.6 | PARTLY | Neukirch TOC: §7 "The Ideal-Theoretic Version of Class Field Theory" | The theorem number was not seen. |
| 45 | l.136 | A.4.11 | Kronecker (1853), Weber (1886) | VERIFIED | https://en.wikipedia.org/wiki/Kronecker%E2%80%93Weber_theorem : "first stated by Kronecker (1853)"; Weber, Acta Math. 8 (1886) | The same page notes that the first complete proof is Hilbert (1896). Optional: add Hilbert. |
| 46 | l.136 | A.4.11 | Neukirch, Ch. V, Thm 1.10 (local); "Ch. I/VI globally" | PARTLY | Neukirch TOC: Ch. V §1 (pp. 316–326) | Thm 1.10 not seen. "Ch. I/VI globally" not confirmed: the Ch. I sections are classical algebraic number theory. Check, or cite Ch. VI only. |
| 47 | l.136 | A.4.11 | Brauer–Nesbitt (1941) | VERIFIED | https://en.wikipedia.org/wiki/Brauer%E2%80%93Nesbitt_theorem : "On the modular characters of groups", Ann. of Math. (2) 42 (1941), 556–590 | The page states the characteristic-polynomial form used in (c). |
| 48 | l.136 | A.4.11 | Curtis–Reiner, §30, Thm 30.16 | PARTLY | same page cites Curtis–Reiner (Wiley 1962) for the theorem, without a number | Number not seen. |
| 49 | l.146 | A.4.12 | Hasse (1931) | VERIFIED | as #8 | none |
| 50 | l.146 | A.4.12 | Tate in Cassels–Fröhlich, Ch. VII (§§7–9) | PARTLY | as #4 | — |
| 51 | l.146 | A.4.12 | Neukirch, Ch. VI (§§5–6) | VERIFIED | Neukirch TOC: §5 Global Reciprocity Law 385; §6 Global Class Fields 395 | none |
| 52 | l.146 | A.4.12 | Serre in Cassels–Fröhlich, Ch. VI, §2.4 | PARTLY | not seen | Marker kept. |
| 53 | l.155 | A.4.13 | Chevalley, J. Math. Soc. Japan 3 (1951), 36–44, Théorème 1 | PARTLY | https://ar5iv.labs.arxiv.org/html/2305.05041 bibliography: "Deux théorèmes d'arithmétique, J. Math. Soc. Japan 3 (1951), 36–44" | Bibliographic data VERIFIED. Which of the paper's two theorems is the unit theorem was not seen (Bilu treats the other one, on powers in cyclotomic extensions). Marker kept. |
| 54 | l.170 | A.4.14 | Lang, *Algebra*, Ch. V, §2 | PARTLY | not seen (Google Books page gives numerals only; catalogues refused) | — |
| 55 | l.170 | A.4.14 | Steinitz, J. reine angew. Math. 137 (1910) | VERIFIED | https://en.wikipedia.org/wiki/Ernst_Steinitz : "Algebraische Theorie der Körper", J. reine angew. Math. 137, 167–309 | The page says the paper proves existence and uniqueness of algebraic closures and introduces transcendence degree. Optional: add pp. 167–309. |
| 56 | l.170 | A.4.14 | Lang, *Algebra*, Ch. VIII, §1 | PARTLY | not seen | — |
| 57 | l.170 | A.4.14 | Bourbaki, *Algèbre*, Ch. V, §14 | PARTLY | not seen | Marker kept. |
| 58 | l.181 | A.4.15 | Neukirch, Ch. II, §4 (completions; extension of valuations of complete fields) | VERIFIED (section title) | Neukirch TOC: §4 "Completions", p. 123 | The extension theorem's number was not seen. Marker kept for row 59. |
| 59 | l.181 | A.4.15 | Cassels–Fröhlich, Ch. II (Cassels), §§10–11 | PARTLY | not seen | — |
| 60 | l.190 | A.4.16 | Neukirch, Ch. II, §4 (Hensel's lemma) | PARTLY | Neukirch TOC: §4 Completions; §6 "Henselian Fields" | The TOC does not show that Hensel's lemma is in §4 rather than §6. |
| 61 | l.190 | A.4.16 | Serre, *Local Fields*, Ch. II, §2 | PARTLY | https://en.wikipedia.org/wiki/Local_Fields : Part I = DVRs, Dedekind domains, completion | Section not seen. |
| 62 | l.199 | A.4.17 | Serre, *Corps locaux*, Ch. I, §4 and §§1–3 | PARTLY | as #61 (chapter order only) | — |
| 63 | l.210 | A.4.18 | Serre, *Local Fields*, Ch. II, §3 | PARTLY | as #61 | — |
| 64 | l.210 | A.4.18 | Neukirch, Ch. II, §8 | VERIFIED (section title) | Neukirch TOC: §8 "Extensions of Valuations", p. 160 | Marker kept (row 63). |
| 65 | l.225 | A.4.19 | Neukirch, Ch. III, §1 (product formula) | PARTLY | Neukirch TOC: Ch. III opens at p. 183; the §1 title was not shown | — |
| 66 | l.225 | A.4.19 | Cassels–Fröhlich, Ch. II (Cassels), §12 | PARTLY | not seen | — |
| 67 | l.225 | A.4.19 | Neukirch, Ch. II, §3 (approximation theorem) | VERIFIED (section title) | Neukirch TOC: §3 "Valuations", p. 116 | none |
| 68 | l.225 | A.4.19 | Cassels–Fröhlich, Ch. II, §6 | PARTLY | not seen | Marker kept. |
| 69 | l.237 | A.4.20 | Neukirch, Ch. III, §2 | VERIFIED | Neukirch TOC: §2 "Different and Discriminant", p. 194 | none |
| 70 | l.237 | A.4.20 | Serre, *Local Fields*, Ch. III, §§5–6 | PARTLY | Wikipedia (as #61): Part II begins "discriminant and different" | Sections not seen. Marker kept. |
| 71 | l.246 | A.4.21 | Neukirch, Ch. I, §9 | VERIFIED | Neukirch TOC: §9 "Hilbert's Ramification Theory", p. 53 | none |
| 72 | l.246 | A.4.21 | Serre, *Local Fields*, Ch. I, §7 | PARTLY | not seen | Marker kept. |
| 73 | l.255 | A.4.22 | Lang, *Algebra*, Ch. VI, §1 (Artin's theorem) | PARTLY | not seen | Marker kept. |
| 74 | l.264 | A.4.23 | Neukirch, Ch. II, §5 | VERIFIED (section title) | Neukirch TOC: §5 "Local Fields", p. 134 | The index formula's number was not seen. |
| 75 | l.264 | A.4.23 | Serre, *A Course in Arithmetic*, Ch. II, §3 | PARTLY | not seen | Marker kept. |
| 76 | l.273 | A.4.24 | Lagrange (1770) | VERIFIED | https://en.wikipedia.org/wiki/Lagrange%27s_four-square_theorem : "proven by Joseph-Louis Lagrange in 1770" | none |
| 77 | l.273 | A.4.24 | Hardy–Wright, Ch. XX | PARTLY | same page cites "Hardy & Wright 2008, Theorem 369" | Chapter number not seen. |
| 78 | l.273 | A.4.24 | Serre, *A Course in Arithmetic*, Ch. IV, Appendix | PARTLY | not seen | The appendix to Ch. IV is usually on sums of three squares. Check that it gives the four-square theorem. Marker kept. |
| 79 | l.284 | A.4.25 | Serre, *Local Fields*, Ch. IV, §2 | PARTLY | Wikipedia (as #61): Part II "ramification groups" | Section not seen. |
| 80 | l.284 | A.4.25 | Neukirch, Ch. II, §9 (tamely ramified extensions) | WRONG (corrected) | Neukirch TOC: §7 "Unramified and Tamely Ramified Extensions", p. 152; §9 "Galois Theory of Valuations", p. 166 | **Corrected to "Ch. II, §7 (unramified and tamely ramified extensions) and §9 (Galois theory of valuations)".** The union of the fields K^unr(ϖ^{1/n}) belongs to §7. The structure of the inertia group belongs to §9. |
| 81 | l.284 | A.4.25 | Neukirch–Schmidt–Wingberg, Ch. VII, §5 | PARTLY | not seen | Marker kept. |
| 82 | l.293 | A.4.26 | Serre, *Local Fields*, Ch. III, §5 | PARTLY | not seen | — |
| 83 | l.293 | A.4.26 | Neukirch, Ch. II, §7 | VERIFIED | Neukirch TOC: §7 "Unramified and Tamely Ramified Extensions" | Marker kept (row 82). |
| 84 | l.304 | A.4.27 | Neukirch, Ch. VI, §§6–7 (ray class fields) | VERIFIED (section titles) | Neukirch TOC: §6 Global Class Fields 395; §7 The Ideal-Theoretic Version of Class Field Theory 405 | Parenthesis made exact; marker removed. |
| 85 | l.313 | A.4.28 | Neukirch, Ch. VII, §11 (Artin conductor) and Ch. III, §2 | VERIFIED | Neukirch TOC: VII §11 "The Artin Conductor", p. 527; III §2 "Different and Discriminant" | none |
| 86 | l.313 | A.4.28 | Serre, *Local Fields*, Ch. VI, §3 | PARTLY | Wikipedia (as #61): Part II ends "Artin representation" | Section not seen. Marker kept. |
| 87 | l.322 | A.4.29 | Neukirch, Ch. I, §10 | VERIFIED | Neukirch TOC: §10 "Cyclotomic Fields", p. 58 | none |
| 88 | l.322 | A.4.29 | Neukirch, Ch. IV, §3 and Ch. V, §3 (Kummer theory) | PARTLY | Neukirch TOC: IV §3 "Abstract Galois Theory"; V §3 "The Hilbert Symbol" | It was not seen where Kummer theory, and the unramifiedness of Kummer extensions, sit. Marker kept. |
| 89 | l.331 | A.4.30 | Bauer (1916) | PARTLY | no source opened | Math. Ann. 77 (1916) is standard; not checked. |
| 90 | l.331 | A.4.30 | Neukirch, Ch. VII, §13 | VERIFIED | Neukirch TOC: §13 "Density Theorems", p. 542; Wikipedia (as #6) cites "Corollary VII.13.10": a Galois extension is determined by its split primes | Marker removed. |
| 91 | l.340 | A.4.31 | Hecke, Math. Z. 1 (1918) and 6 (1920) | PARTLY | no source opened | Standard data; not checked. Marker kept for the volume numbers. |
| 92 | l.340 | A.4.31 | Neukirch, Ch. VII, §§8 and 13 | VERIFIED | Neukirch TOC: §8 Hecke L-series; §13 Density Theorems | none |
| 93 | l.349 | A.4.32 | Weil, Tokyo–Nikko 1955 (title as printed) | PARTLY | as #34; the title as printed matches the excerpts | — |
| 94 | l.349 | A.4.32 | Serre, *Abelian ℓ-Adic Representations*, Ch. II, §2 | PARTLY | not seen | Marker kept. |
| 95 | l.358 | A.4.33 | Hecke, Math. Z. 6 (1920) | PARTLY | no source opened | — |
| 96 | l.358 | A.4.33 | Weil (Tokyo–Nikko 1955) | PARTLY | as #34 | — |
| 97 | l.358 | A.4.33 | Neukirch, Ch. VII, §6 | VERIFIED | Neukirch TOC: §6 "Hecke Characters", p. 470 | Marker removed. |
| 98 | l.367 | A.4.34 | Hecke (1920) | PARTLY | no source opened | — |
| 99 | l.367 | A.4.34 | Neukirch, Ch. VII, §§7–8 | VERIFIED | Neukirch TOC: §7 Theta Series of Algebraic Number Fields 484; §8 Hecke L-series 493 | Marker removed. |
| 100 | l.367 | A.4.34 | Lang, *Algebraic Number Theory*, Chs. XIII–XIV | VERIFIED (chapter level) | https://books.google.com/books?vid=ISBN9780387942254 : Ch. XIII (p. 243), Hecke's proof of the functional equation; XIV on functional equations | Marker removed. |
| 101 | l.376 | A.4.35 | Silverman, *Advanced Topics*, Ch. II, §5 | PARTLY (chapter VERIFIED) | as #22 | §II.5 not seen. |
| 102 | l.376 | A.4.35 | Lang, *Elliptic Functions*, Ch. 10 | PARTLY | as #23 | — |
| 103 | l.376 | A.4.35 | Shimura, Ch. 5 | VERIFIED (chapter) | as #20 | Marker kept (rows 101–102). |
| 104 | l.388 | A.4.36 | Tate, *Fourier analysis …*, Cassels–Fröhlich, Ch. XV, §§3–4 | PARTLY | as #25 | — |
| 105 | l.388 | A.4.36 | Weil, *Basic Number Theory*, Ch. IV, §2 | PARTLY (chapter VERIFIED) | https://en.wikipedia.org/wiki/Basic_Number_Theory : Ch. IV, adele ring with three main theorems (k discrete co-compact, self-duality) | §2 not seen. The chapter content matches the use. |
| 106 | l.388 | A.4.36 | Folland, *A Course in Abstract Harmonic Analysis*, Ch. 4 | PARTLY | not seen | Marker kept. |
| 107 | l.397 | A.4.37 | Serre, *Local Fields*, Ch. X, §1 | PARTLY | Wikipedia (as #61): Part III includes "Galois cohomology" | Section not seen. |
| 108 | l.397 | A.4.37 | Lang, *Algebra*, Ch. VI, §6 | PARTLY | not seen | Marker kept. |
| 109 | l.408 | A.4.38 | Scharlau, *Quadratic and Hermitian Forms*, Ch. 7 | PARTLY | as #13 | Marker kept. |
| 110 | l.417 | A.4.39 | Lang, *Algebra*, Ch. XV, §§4–7 | PARTLY | not seen | Marker kept. |
| 111 | l.431 | A.4.40 | Jacobowitz, *Hermitian forms over local fields*, Amer. J. Math. 84 (1962) | PARTLY | no source opened (JSTOR) | — |
| 112 | l.431 | A.4.40 | O'Meara, *Introduction to Quadratic Forms* (quadratic analogue) | PARTLY | search excerpt: Springer, Classics in Mathematics | — |
| 113 | l.431 | A.4.40 | Kottwitz, J. Amer. Math. Soc. 5 (1992) | PARTLY | no source opened | "Points on some Shimura varieties over finite fields", JAMS 5 (1992), 373–444 is standard; not checked. Marker kept. |
| 114 | l.442 | A.4.41 | Dieudonné, *La géométrie des groupes classiques*, Ch. II | PARTLY | not seen | — |
| 115 | l.442 | A.4.41 | Wall, Publ. Math. IHÉS 1 (1959) | PARTLY | search excerpt of the Numdam record: "The structure of a unitary factor group", PMIHES 1 (1959), 7–23 | Data match. Note: Wall determines a factor group of the unitary group. His paper is not itself a generation theorem, so as a reference for (a) it is supporting rather than primary. |
| 116 | l.442 | A.4.41 | Hahn–O'Meara, *The Classical Groups and K-Theory* | PARTLY | not seen | — |
| 117 | l.442 | A.4.41 | Platonov–Rapinchuk, §7.2 (Kneser–Tits) | PARTLY | not seen; the ar5iv source of #14 discusses Kneser–Tits citing Gille, not [PR] | Marker kept. |
| 118 | l.451 | A.4.42 | Platonov–Rapinchuk, Ch. 7 and Ch. 5 | VERIFIED (chapter level) | ar5iv sources of #14 and #16: "[33, §5.1]" on adeles, Thm 5.1 class numbers, Thm 7.12 strong approximation | The unipotent case itself was not seen. |
| 119 | l.451 | A.4.42 | Borel, *Introduction aux groupes arithmétiques*, §1 | PARTLY | not seen | Marker kept. |
| 120 | l.461 | A.4.43 | Borel, *Linear Algebraic Groups*, 2nd ed., Ch. V, §18 | PARTLY | not seen | Marker kept. |
| 121 | l.470 | A.4.44 | Jacobson, *Basic Algebra II*, Ch. 4 | PARTLY | not seen | Marker kept. |
| 122 | l.479 | A.4.45 | Burnside (1905) | PARTLY | no source opened | — |
| 123 | l.479 | A.4.45 | Lang, *Algebra*, Ch. XVII, §3 | PARTLY | not seen | — |
| 124 | l.479 | A.4.45 | Curtis–Reiner, §27 | PARTLY | not seen | Marker kept. |
| 125 | l.488 | A.4.46 | Carayol, *Formes modulaires et représentations galoisiennes à valeurs dans un anneau local complet*, Contemp. Math. 165 (1994), Théorème 1 | PARTLY | not seen (an ar5iv attempt via a citing paper found no citation) | Marker kept. |

Totals: 125 rows; VERIFIED 38 (including chapter-level and section-title verifications); PARTLY 86; WRONG 1 (row 80, corrected); NOT FOUND 0.

No attribution was found to be plainly wrong in substance. Notes on attribution:
- Row 46: "Ch. I/VI globally" is doubtful.
- Row 78: Serre's Ch. IV appendix may treat three squares, not four.
- Row 115: Wall's paper is supporting rather than primary for generation by unipotents.

## STATEMENTS TO REVIEW

No source I opened contradicts any statement of res:A.4.1 to res:A.4.46. I re-derived the following by hand and found them consistent:
- A.4.20 (c), the bound e₀² − 1;
- A.4.23, the order 4|2|_K^{-1};
- A.4.25 (b), the factorisation of an abstract χ through θ (P is pro-p, so its elements are (q−1)-th powers);
- A.4.28, the exponent N^{[M:Q]}.

The following come from the editors' requests (`requests_for/P15_S4.md`, `map_A4.json`; its `amend_reports` and `not_written` lists are empty):

1. **res:A.4.6 and a missing entry (request of P13_S5_a, passes 1 and 2).**
   - (i) Add an entry for Hecke's weight-two Eisenstein series. No such entry is in P15_S4: A.4.14 to A.4.46 contain none, and the map lists none.
   - (ii) Consider adding to res:A.4.6 the conductor property of the standard additive character, whose local conductor is given by the local different (`GlobalTheory.HeckeEps.psiAt_conductor`). res:P13.S5.R05.L14 cites this to Tate's thesis.
   - Neither is a reference correction, so I made neither. Not verified: the search budget ran out. Its place in Tate's thesis (Cassels–Fröhlich Ch. XV, the local additive characters) was not seen.
2. **res:A.4.3 (requests of P9_S6_d (b), (c), (e), (f) and P9_S7_b).** These ask for a new part (e) of A.4.3, on unimodular hermitian lattices. Per `map_A4.json` they are served by the new entry res:A.4.40, and A.4.3 was left untouched. The places of use should cite res:A.4.40, not A.4.3.
3. **res:A.4.5 (request of P13_S4_i).** This asks for the Weber-function form for arbitrary CM lattices. It is served by res:A.4.35; A.4.5 was not edited. res:P13.S4.R10a.L9 should cite A.4.35.
4. **res:A.4.33 (note in `map_A4.json`).** The entry carries the extra hypothesis "ℓ odd, ℓ ∤ d_K", as the Lean statement does. The note says the statement fails without it for K = Q(√−3), ℓ = 3. The chief editor should check that ℓ ∤ d_{K'} holds at the place of use, res:P12.S8.R40.L12 (Step 1).
5. **Requests of P6_S2 and P14_S2_e.** Per the map these are served by res:A.4.14, res:A.4.25 and res:A.4.43. No action is needed, provided the places of use cite those labels.

## CORRECTIONS MADE

All edits are in `E:/Riemann Hypothesis/paper/tex/sections/P15_S4.tex`, in proof environments or the Sources remark. No statement, label, `\Lean` line or entry order was changed. The file was rebuilt with `build_section.py … --name P15_S4_cit`: 23 pages, 0 undefined control sequences, 11 undefined references (expected, other sections).

References corrected (2):
1. l.125, res:A.4.10: "Neukirch, Ch. V (§§2–5)" became "Neukirch, Ch. V (§§1–5)". Local reciprocity, part (a), is in the chapter's opening §1.
2. l.284, res:A.4.25: "Neukirch, …, Ch. II, §9 (tamely ramified extensions)" became "Ch. II, §7 (unramified and tamely ramified extensions) and §9 (Galois theory of valuations)". The section titles were taken from the TOC.

Markers removed (5), each for a citation now VERIFIED:
- l.28, res:A.4.2: "(citation from memory; primary text to verify)" after "Neukirch, Ch. VII, Thm 13.4". Both Chebotarev (1926) and Thm 13.4 are verified.
- l.304, res:A.4.27: "(numbers to verify in the primary text)" removed, and the parenthesis "(ray class fields)" replaced by the exact section topics "(global class fields; the ideal-theoretic version of class field theory, with ray class fields)".
- l.331, res:A.4.30: "(number to verify in the primary text)" after "Ch. VII, §13".
- l.358, res:A.4.33: "(number to verify in the primary text)" after "Ch. VII, §6".
- l.367, res:A.4.34: "(numbers to verify in the primary text)" after "Neukirch, Ch. VII, §§7–8; Lang, *ANT*, Chs. XIII–XIV".

Other edit:
- l.8, Sources remark: "every theorem, chapter, or section number cited below is marked …" became "every theorem, chapter, or section number cited below that has not been checked against a published table of contents or a citing source is marked …". This keeps the remark true after the marker removals.

Not edited, but optional improvements whose data were seen in an opened source:
- Chebotarev: add "Math. Ann. 95 (1926), 191–228".
- Steinitz: add "pp. 167–309".
- Shintani: add "Sect. IA" and "393–417".
- Klingen: add "Math. Ann. 145 (1962), 265–272".
- Lubin–Tate: already complete.
- Kronecker–Weber: add "Hilbert (1896)" as the first complete proof.
