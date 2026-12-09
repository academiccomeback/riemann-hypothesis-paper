# Citation and attribution check: Appendix A.9 and A.10 (P15_S9, P15_S10)

Checked 2026-12-02. The format follows `citations_P1.md`. Files edited: `sections/P15_S9.tex`, `sections/P15_S10.tex` (reference text only). Both rebuilt: `P15_S9_cit` and `P15_S10_cit`, 0 undefined control sequences.

Verdicts: VERIFIED = the work and the numbered item were seen in a source I opened (a table of contents counts for a chapter or section). PARTLY = the work's bibliographic data were seen, but the number or detail was not. WRONG = contradicted by a source I opened. NOT FOUND = no trace of the work as cited. UNCHECKED = no source opened for this row (see limits), so this is no verdict on the citation.

## Limits of this check

1. **Search budget.** The shared web-search budget for this turn ran out after about 20 searches. From then on I only fetched pages whose address I already knew: arXiv and ar5iv, numdam, J-STAGE, Wikipedia, publisher front matter, and zbMATH records found before the budget ran out. So 62 rows are UNCHECKED, most of them in the older A.9 entries: Lazarsfeld, Faltings–Chai, GIT, Lan, Griffiths–Harris, Shafarevich, SGA, Milne, Bourbaki, BLR, Kunz, Birkenhake–Lange and several journal papers. These rows need a second pass.
2. **Blocked or unreadable sources.** Springer, CUP (Weibel), Project MUSE, the AMS journal pages and zbmath.org's own web interface refused automated access. Several library catalogues did too. For textbook section numbers, I saw a table of contents only for AMRT (CUP front matter) and for Matsumura's §§1–30, the latter through B. Yu's chapter-by-chapter notes (https://byeongsuyu.github.io/_pdf/Matsumura_note.pdf). I extracted text from PDF front matter with `pypdf`; the text files are in `build/scratch_appx/work_cit_A9_A10/`.
3. **Search-engine excerpts.** As in `citations_P1.md`, a number seen only in a search-engine excerpt of a page I did not open gives PARTLY. Several catalogue tables of contents (Lang, Hartshorne) were seen this way only.
4. **Secondary sources.** Where a number was seen only in another paper that cites it, the row says so.
5. **Requests.** The requests in `requests_for/P15_S9.md` and `P15_S10.md`, and the `not_written` lists of `map_A9.json` and `map_A10.json`, were read. Both `amend_reports` lists are empty. Each request is acted on in the table or listed under STATEMENTS TO REVIEW.

## Table

| # | File, line | Entry | Citation as printed | Verdict | Evidence (URL; at most one short quotation, under 15 words) | Correction made / note |
|---|---|---|---|---|---|---|
| 1 | P15_S9 l.14 | A.9.1 | Hironaka (1964) | PARTLY | Search excerpts only: Ann. of Math. 79 (1964), 109–326 | Not opened. |
| 2 | P15_S9 l.14 | A.9.1 | Włodarczyk (2005) | PARTLY | Search excerpts only (record https://geodesic.mathdoc.fr/articles/10.1090/S0894-0347-05-00493-5): J. Amer. Math. Soc. 18 (2005), 779–822, *Simple Hironaka resolution in characteristic zero* | Not opened. |
| 3 | P15_S9 l.14 | A.9.1 | Kollár, *Res. Sing.*, Ch. 3, Thms 3.26, 3.27, 3.35 (marker) | VERIFIED | https://ar5iv.labs.arxiv.org/html/math/0508332 (arXiv version of *Lectures on Resolution of Singularities*): 3.26 Principalization III, 3.27 Resolution II, 3.35 Principalization IV | Marker deleted; title written out. Numbering seen in the arXiv version; the book is Ann. Math. Studies 166 (2007). |
| 4 | P15_S9 l.27 | A.9.2 (a)–(b) | EGA III₁, Thms 3.2.1, 4.1.5 | PARTLY | 4.1.5 seen: https://en.wikipedia.org/wiki/Theorem_on_formal_functions cites EGA III 4.1.5 for the theorem; 3.2.1 not seen | — |
| 5 | P15_S9 l.27 | A.9.2 (b) | EGA II, §5.6 | VERIFIED | https://en.wikipedia.org/wiki/Chow%27s_lemma cites EGA II 5.6.1 (Chow's lemma) | — |
| 6 | P15_S9 l.27 | A.9.2 (c) | EGA III₁, Thm 5.1.4, Cor 5.4.5 | PARTLY | https://en.wikipedia.org/wiki/Grothendieck_existence_theorem: EGA III₁, section 5; numbers not seen | — |
| 7 | P15_S9 l.27 | A.9.2 (d) | Serre, *Ann. Inst. Fourier* 6, 1956, Thm 1 | PARTLY | https://en.wikipedia.org/wiki/GAGA: Ann. Inst. Fourier 6 (1956), 1–42; Thm 1 not seen | See STATEMENTS TO REVIEW (request: the proper case, SGA 1 Exp. XII). |
| 8 | P15_S9 l.27 | A.9.2 (e) | Snapper (1959–60) | UNCHECKED | — | — |
| 9 | P15_S9 l.27 | A.9.2 (e) | Kleiman, *Ann. Math.* 84, 1966, Ch. I §§1, 4, Ch. III Thm 1 | UNCHECKED | — | — |
| 10 | P15_S9 l.40 | A.9.3 (a) | Nadel, *Ann. Math.* 132, 1990, Thm 2.1 | UNCHECKED | https://en.wikipedia.org/wiki/Multiplier_ideal cites only Nadel 1989 (PNAS) | — |
| 11 | P15_S9 l.40 | A.9.3 (a),(c) | Lazarsfeld, *Pos. II*, Thms 9.4.8, 9.4.17, 10.4.2 | UNCHECKED | — | — |
| 12 | P15_S9 l.40 | A.9.3 (b) | Kawamata (1982, Thm 1) | PARTLY | https://en.wikipedia.org/wiki/Kawamata%E2%80%93Viehweg_vanishing_theorem: Math. Ann. 261 (1982), 43–46 | — |
| 13 | P15_S9 l.40 | A.9.3 (b) | Viehweg (1982, Thm I) | PARTLY | same page: J. reine angew. Math. 335 (1982), 1–8 | — |
| 14 | P15_S9 l.40 | A.9.3 (c) | Angehrn–Siu, *Invent. Math.* 122, 1995, Thm 0.1 | UNCHECKED | — | — |
| 15 | P15_S9 l.40 | A.9.3 (d) | Ohsawa–Takegoshi (1987); Demailly (*Compos. Math.* 1996) | UNCHECKED | — | I do not recall Demailly's L² extension work appearing in Compositio in 1996 (from memory, not checked). Check this reference first. |
| 16 | P15_S9 l.40 | A.9.3 (e) | Hörmander, *Acta Math.* 113, 1965, Thm 2.2.1′ | UNCHECKED | — | — |
| 17 | P15_S9 l.40 | A.9.3 (e) | Skoda, *Ann. Sci. ÉNS* 5, 1972, Thm 1 | PARTLY | https://www.numdam.org/item/ASENS_1972_4_5_4_545_0/ : Ann. Sci. ÉNS (4) 5 (1972), 545–579 | — |
| 18 | P15_S9 l.52 | A.9.4 (a) | Lelong (1957) | UNCHECKED | — | — |
| 19 | P15_S9 l.52 | A.9.4 (a),(b) | Griffiths–Harris, Ch. 3 §2; Ch. 0 §2 | UNCHECKED | — | — |
| 20 | P15_S9 l.52 | A.9.4 (a) | Bost–Gillet–Soulé (1994, §1.3) | UNCHECKED | — | — |
| 21 | P15_S9 l.52 | A.9.4 (c) | Berman, *Bull. Sci. Math.* 133, 2009, Thms 1.1, 1.4 | NOT FOUND | Three searches found no Berman paper in that volume. His Bergman-kernel papers of those years: arXiv 0704.1640, https://arxiv.org/abs/0710.4375 (no journal ref shown), Indiana Univ. Math. J. 58 (2009) | Not changed (marker kept). From memory, not seen: arXiv 0710.4375 may be Amer. J. Math. 131 (2009). Confirm before replacing. |
| 22 | P15_S9 l.52 | A.9.4 (c) | Tian (1990), Bouche (1990), Zelditch (1998) | UNCHECKED | — | — |
| 23 | P15_S9 l.62 | A.9.5 (a) | Gillet–Soulé, *IHÉS* 72, 1990, §§3–4 | PARTLY | https://www.numdam.org/item/PMIHES_1990__72__93_0/ : *Arithmetic intersection theory*, 72 (1990), 93–174 | — |
| 24 | P15_S9 l.62 | A.9.5 (a),(b) | Bost–Gillet–Soulé, *JAMS* 7, 1994, §§2–3; §§1.2, 4.1 | UNCHECKED | — | — |
| 25 | P15_S9 l.62 | A.9.5 (a) | Faltings (1991) | UNCHECKED | — | — |
| 26 | P15_S9 l.62 | A.9.5 (b) | Philippon (1991–95) | UNCHECKED | — | — |
| 27 | P15_S9 l.74 | A.9.6 (a) | Kleiman (1966, Ch. III Thm 1) | UNCHECKED | — | — |
| 28 | P15_S9 l.74 | A.9.6 (a) | Lazarsfeld, *Pos. I*, §1.4, Thm 2.2.16 | UNCHECKED | — | — |
| 29 | P15_S9 l.74 | A.9.6 (b) | Gillet–Soulé, *Invent. Math.* 110, 1992, Thm 8 | UNCHECKED | — | — |
| 30 | P15_S9 l.74 | A.9.6 (b) | Abbes–Bouche (1995, Thm A) | PARTLY | https://www.numdam.org/item/AIF_1995__45_2_375_0/ : Ann. Inst. Fourier 45 (1995), 375–401; the abstract gives "a new direct proof of the arithmetic Hilbert-Samuel theorem" | "Thm A" not seen. |
| 31 | P15_S9 l.74 | A.9.6 (b) | Zhang, *JAMS* 8, 1995, Thm 1.4 | PARTLY | Search excerpts (https://www.ams.org/journals/jams/1995-08-01/S0894-0347-1995-1254133-7/): JAMS 8 (1995), 187–221 | — |
| 32 | P15_S9 l.74 | A.9.6 (b),(c) | Moriwaki (2009, Thm 4.3) | PARTLY | https://arxiv.org/abs/math/0612269 : the abstract derives an arithmetic Hilbert–Samuel formula for nef sheaves | Journal and year not shown there. |
| 33 | P15_S9 l.74 | A.9.6 (c) | Yuan, *Invent. Math.* 173, 2008, Thm 2.2 | PARTLY | https://arxiv.org/abs/math/0612424 : journal ref Invent. Math. 173 (2008), 603–649 | — |
| 34 | P15_S9 l.74 | A.9.6 (c) | Zhang, *Ann. Math.* 141, 1995, Thm 5.2 | NOT FOUND | No Zhang paper in Ann. of Math. 141 appeared in the sources I consulted; his 1995 paper seen is JAMS 8 (row 31) | Not changed (marker kept). Possibly *Small points and adelic metrics* (J. Alg. Geom. 4, 1995): from memory, not seen. |
| 35 | P15_S9 l.74 | A.9.6 (d) | Roy–Thunder (1996), Zhang (1996) | UNCHECKED | — | — |
| 36 | P15_S9 l.94 | A.9.7 (a),(d) | Mumford, *Ab. Var.*, §§6, 8, 13; §§1–2 | PARTLY | zbMATH 0223.14022 (record from the zbMATH API): TIFR Studies 5 (1970); chapters on the analytic theory, the theory via varieties and via schemes, endomorphisms | Section numbers not seen. |
| 37 | P15_S9 l.94 | A.9.7 (a),(e) | Faltings–Chai, Ch. I §1, Prop. 2.7 | UNCHECKED | — | — |
| 38 | P15_S9 l.94 | A.9.7 (b) | Oda (1969, §§4–5) | PARTLY | https://www.numdam.org/item/ASENS_1969_4_2_1_63_0/ : Ann. Sci. ÉNS (4) 2 (1969), 63–135 | — |
| 39 | P15_S9 l.94 | A.9.7 (b),(c) | Mazur–Messing LNM 370 Ch. I; Berthelot LNM 407 Ch. V; Messing LNM 264 Ch. V Thm 1.6; Grothendieck (1968) | UNCHECKED | — | — |
| 40 | P15_S9 l.94 | A.9.7 (d) | Deligne (1970) | UNCHECKED | — | — |
| 41 | P15_S9 l.94 | A.9.7 (e) | SGA 7 I, Exp. IX Thm 3.6 | UNCHECKED | — | — |
| 42 | P15_S9 l.94 | A.9.7 (f) | Zarhin (1974, §2) | UNCHECKED | — | — |
| 43 | P15_S9 l.106 | A.9.8 (a) | Mumford, *Compos. Math.* 24, 1972, §4 | PARTLY | https://www.numdam.org/item/CM_1972__24_3_239_0/ : 24 (1972), 239–272 | — |
| 44 | P15_S9 l.106 | A.9.8 (a),(b) | Faltings–Chai, Ch. III Thm 7.1; Ch. IV–V | UNCHECKED | — | — |
| 45 | P15_S9 l.106 | A.9.8 (b) | Mumford, *GIT*, Ch. 7 §3 | UNCHECKED | — | — |
| 46 | P15_S9 l.106 | A.9.8 (b) | AMRT, Ch. IV | VERIFIED | CUP front matter, 2nd ed. (2010), https://assets.cambridge.org/97805217/39559/frontmatter/9780521739559_frontmatter.pdf : "IV Further developments … 2 Projectivity of D/Γ" | The construction itself is Ch. III ("Statement of the Main Theorem"); Ch. IV gives projectivity. No change. |
| 47 | P15_S9 l.106 | A.9.8 (c) | Lan (2013, Thms 6.4.1.1, 7.3.3.4) | UNCHECKED | — | — |
| 48 | P15_S9 l.106 | A.9.8 (d) | Moret-Bailly, *Astérisque* 129, 1985 | VERIFIED | https://www.numdam.org/item/AST_1985__129__1_0/ : *Pinceaux de variétés abéliennes*, Astérisque 129 (1985) | No item cited. |
| 49 | P15_S9 l.116 | A.9.9 (a) | Kottwitz, *JAMS* 5, 1992, §5 | UNCHECKED | — | — |
| 50 | P15_S9 l.116 | A.9.9 (a) | Harris–Taylor (2001, Ch. III §III.4); Lan (2013, Ch. 5) | UNCHECKED | — | — |
| 51 | P15_S9 l.116 | A.9.9 (b) | Deligne–Pappas, *Compos. Math.* 90, 1994, Thm 2.2, §3 | PARTLY | https://www.numdam.org/item/CM_1994__90_1_59_0/ : 90 (1994), 59–79 | — |
| 52 | P15_S9 l.116 | A.9.9 (b) | Rapoport (1978) | VERIFIED | https://www.numdam.org/item/CM_1978__36_3_255_0/ : *Compactifications de l'espace de modules de Hilbert-Blumenthal*, Compositio 36 (1978), 255–335 | No item cited. |
| 53 | P15_S9 l.127 | A.9.10 | Mumford, *Invent. Math.* 42, 1977, Thms 1.4, 3.2 | UNCHECKED | Wikipedia page fetch returned 404 | — |
| 54 | P15_S9 l.138 | A.9.11 | Tate (1967, §4, Cor. 2 to Prop. 11) | PARTLY | zbMATH 0157.27601: *p-divisible groups*, Proc. Conf. Local Fields (Driebergen 1966), 158–183 (1967) | — |
| 55 | P15_S9 l.138 | A.9.11 | Fargues (*Astérisque* 319, 2008, §3) | WRONG | https://ar5iv.labs.arxiv.org/html/1211.6357 (Scholze–Weinstein) attributes the O_C case to "[FGL08, Théorème II.1.1]". I found no Fargues paper in Astérisque 319. | Replaced by "Fargues (in Fargues–Genestier–Lafforgue, *L'isomorphisme entre les tours de Lubin–Tate et de Drinfeld*, Progr. Math. 262, 2008, Thm. II.1.1)". The expansion of FGL08 was seen only in a search excerpt. |
| 56 | P15_S9 l.138 | A.9.11 | Scholze–Weinstein (*Camb. J. Math.* 1, 2013, Thm 5.2.1) | WRONG (item) | Same ar5iv page: §5.2 is "Classification of p-divisible groups" (Theorem B, pairs (T, W)); the Hodge–Tate sequence over (T, T⁺), cohomology killed by p^{1/(p−1)+ε}, is Prop. 4.3.6 | Changed to "Prop. 4.3.6" (numbering of the arXiv version). The journal data were not seen; marker kept. |
| 57 | P15_S9 l.147 | A.9.12 | Griffiths (1970) | UNCHECKED | — | — |
| 58 | P15_S9 l.147 | A.9.12 | Fujita (1978, Thm 2.7) | PARTLY | https://www.jstage.jst.go.jp/article/jmath1948/30/4/30_4_779/_article : *On Kähler fiber spaces over curves*, J. Math. Soc. Japan 30 (1978), 779–794 | — |
| 59 | P15_S9 l.147 | A.9.12 | Kawamata (1981, Thm 5) | PARTLY | https://www.numdam.org/item/CM_1981__43_2_253_0/ : *Characterization of abelian varieties*, Compositio 43 (1981), 253–276 | — |
| 60 | P15_S9 l.147 | A.9.12 | Zucker (1982) | VERIFIED | https://www.jstage.jst.go.jp/article/jmath1948/34/1/34_1_47/_article : *Remarks on a theorem of Fujita*, J. Math. Soc. Japan 34 (1982), 47–54 | No item cited. |
| 61 | P15_S9 l.155 | A.9.13 (remark) | Bost (1996, 2001), Graftieaux (2001), Gaudron–Rémond (2014) | UNCHECKED | — | — |
| 62 | P15_S9 l.168 | A.9.14 (a) | Demailly (*J. Alg. Geom.* 1, 1992); Bedford–Taylor | UNCHECKED | — | — |
| 63 | P15_S9 l.168 | A.9.14 (b) | Burgos–Kramer–Kühn (*Duke* 128, 2005, §§5–6) | WRONG | https://ems.press/journals/dm/articles/8965132 : *Arithmetic characteristic classes of automorphic vector bundles*, Doc. Math. 10 (2005), 619–716 | Journal corrected to "*Doc. Math.* 10, 2005". §§5–6 not seen; marker kept. |
| 64 | P15_S9 l.168 | A.9.14 (b) | Burgos–Kramer–Kühn (*JIMJ* 6, 2007, Ch. 1–5) | PARTLY | https://arxiv.org/abs/math/0404122 (*Cohomological arithmetic Chow rings*); J. Inst. Math. Jussieu 6 (2007), 1–172 per search excerpt | — |
| 65 | P15_S9 l.168 | A.9.14 (b) | Berman–Freixas i Montplet (*Compos. Math.* 150, 2014, Thm A, §§3–4) | UNCHECKED | — | — |
| 66 | P15_S9 l.181 | A.9.15 (a) | Shafarevich, *BAG 2*, Ch. VII §§1–2 | UNCHECKED | — | — |
| 67 | P15_S9 l.181 | A.9.15 (a) | Griffiths–Harris, Ch. 0 §2 | UNCHECKED | — | — |
| 68 | P15_S9 l.181 | A.9.15 (a) | Auslander–Buchsbaum; Matsumura, *CRT*, §20 | VERIFIED | https://en.wikipedia.org/wiki/Auslander%E2%80%93Buchsbaum_theorem (PNAS 45 (1959), 733–734); Yu's notes on Matsumura: "20 UFDs", with the proof of Theorem 20.3 | — |
| 69 | P15_S9 l.181 | A.9.15 (b) | Mumford, *Red Book*, Ch. I §10 | UNCHECKED | — | — |
| 70 | P15_S9 l.181 | A.9.15 (c) | Hartshorne, Ch. II §8 | PARTLY | Search excerpt of the table of contents only (Ch. II includes "Differentials") | — |
| 71 | P15_S9 l.181 | A.9.15 (c) | EGA IV₄, §17 | UNCHECKED | — | — |
| 72 | P15_S9 l.192 | A.9.16 | Hartshorne, Ch. II, Thms 4.3, 4.7, Ex. 4.5 | VERIFIED (secondary) | https://arxiv.org/html/2410.22512 : "by the criteria of Theorem II.4.3 and Theorem II.4.7"; also cites Ex. II.4.5 | — |
| 73 | P15_S9 l.192 | A.9.16 | EGA II, §7.3 (marker) | PARTLY | https://en.wikipedia.org/wiki/Valuative_criterion cites EGA II without a number | Marker kept. |
| 74 | P15_S9 l.206 | A.9.17 (a) | Lang, *Algebra*, Ch. V §4 | PARTLY | Catalogue contents of GTM 211 in a search excerpt: "4. Separable extensions 239" | Not opened. |
| 75 | P15_S9 l.206 | A.9.17 (b),(e) | Atiyah–Macdonald, Ch. 5; Ch. 6, Prop. 6.9 | PARTLY | https://en.wikipedia.org/wiki/Introduction_to_Commutative_Algebra : Addison-Wesley 1969; no contents listed | — |
| 76 | P15_S9 l.206 | A.9.17 (c) | Matsumura, *CRT*, §33; Nagata, *Local Rings* | PARTLY | Yu's notes list §§1–30 only; https://en.wikipedia.org/wiki/Nagata_ring : Nagata, *Local rings*, Interscience 1962 | §33 not seen. |
| 77 | P15_S9 l.206 | A.9.17 (d) | Fulton, *Intersection Theory*, App. A.1 | PARTLY | zbMATH 0541.14005 / 0885.14002: Ergebnisse 3. Folge 2 (1984; 2nd ed. 1998) | — |
| 78 | P15_S9 l.206 | A.9.17 (f) | Mumford, *Red Book*, Ch. I §10; Hartshorne, Ch. I, Prop. 1.5 | UNCHECKED | — | — |
| 79 | P15_S9 l.217 | A.9.18 (a) | Matsumura, *CRT*, §11 | VERIFIED | Yu's notes: "11 DVRs and Dedekind rings", with Theorem 11.5 and its corollary (A normal ⇒ A = ∩ A_p over height-one p) | — |
| 80 | P15_S9 l.217 | A.9.18 | Bourbaki, *Comm. Alg.*, Ch. VII §1, §4 no. 2; Ch. VI §10 no. 1 | UNCHECKED | — | Marker kept. |
| 81 | P15_S9 l.228 | A.9.19 | Matsumura, *CRT*, Ch. 3, §7 and §8 (marker) | VERIFIED | Yu's notes: "7 Flatness", "8 Completion and the Artin-Rees lemma" (Thm 8.8: Â flat). Chapter list: https://www.cambridge.org/core/books/commutative-ring-theory/preface/90CB809DA6E98EB22E411242C59847C9 ("3 Properties of extension rings") | Marker deleted. |
| 82 | P15_S9 l.239 | A.9.20 (a) | Matsumura, *CRT*, §22, §7 | VERIFIED | https://en.wikipedia.org/wiki/Local_criterion_for_flatness : "Matsumura 1989, Ch. 8, § 22"; Yu's notes: "7 Flatness" | — |
| 83 | P15_S9 l.239 | A.9.20 (b),(c) | Matsumura, Thm 8.4 (complete Nakayama) | PARTLY | §8 title seen (row 81); the number was not | Marker kept for this. |
| 84 | P15_S9 l.239 | A.9.20 (c) | Matsumura, Thm 23.1 | VERIFIED (secondary) | Yu's notes: "23 Flatness and fibres", commenting on the proof of Theorem 23.1 (regular A) | — |
| 85 | P15_S9 l.248 | A.9.21 | Lang, *Algebra*, Ch. VI §1 (Artin's theorem) | PARTLY | Catalogue chapter list in a search excerpt ("VI Galois Theory"); § not seen | — |
| 86 | P15_S9 l.248 | A.9.21 | Matsumura, *CRT*, §7 (faithfully flat descent) | VERIFIED | Yu's notes: "7 Flatness" | — |
| 87 | P15_S9 l.257 | A.9.22 | Tate, appendix to Mazur–Roberts, *Invent. Math.* 9 (1970) | UNCHECKED | — | — |
| 88 | P15_S9 l.257 | A.9.22 | Scheja–Storch, *J. reine angew. Math.* 278/279 (1975) | UNCHECKED | — | — |
| 89 | P15_S9 l.257 | A.9.22 | Kunz, *Kähler Differentials*, Appendix | UNCHECKED | — | — |
| 90 | P15_S9 l.267 | A.9.23 | EGA IV₄, §17 | UNCHECKED | — | — |
| 91 | P15_S9 l.267 | A.9.23 | Bosch–Lütkebohmert–Raynaud, *Néron Models*, §2.2 | UNCHECKED | — | — |
| 92 | P15_S9 l.280 | A.9.24 | Fulton, §§1.4, 2.4, 2.5, 3.2, 18.3, 20.1 | PARTLY | zbMATH 0541.14005: the review covers intersection classes, bivariant theory and Riemann–Roch for singular varieties | Section numbers not seen. |
| 93 | P15_S9 l.294 | A.9.25 | Bost–Gillet–Soulé, *JAMS* 7 (1994), §4 | UNCHECKED | — | — |
| 94 | P15_S9 l.294 | A.9.25 | Philippon, *Sur des hauteurs alternatives III*, *JMPA* 74 (1995) | UNCHECKED | — | — |
| 95 | P15_S9 l.308 | A.9.26 | Mumford, *Ab. Var.*, §4, §§6, 8, §§16–17, §§12, 20, 23 | PARTLY | zbMATH 0223.14022: "The last two sections cover the theory of theta groups and the Riemann form" | Section numbers not seen. |
| 96 | P15_S9 l.308 | A.9.26 | Mumford–Fogarty–Kirwan, *GIT*, Ch. 6 §1 | UNCHECKED | — | — |
| 97 | P15_S9 l.308 | A.9.26 | Faltings–Chai, Ch. I §1 | UNCHECKED | — | — |
| 98 | P15_S9 l.308 | A.9.26 | *SGA 3*, Exp. V | UNCHECKED | — | — |
| 99 | P15_S9 l.319 | A.9.27 | Mumford, *Ab. Var.*, Chs. II–III (§§8, 13) | PARTLY | zbMATH 0223.14022: Ch. II "algebraic theory via varieties", Ch. III "via schemes" | § numbers not seen. |
| 100 | P15_S9 l.319 | A.9.27 | Faltings–Chai, Ch. I §1 | UNCHECKED | — | — |
| 101 | P15_S9 l.331 | A.9.28 | Mumford, *Ab. Var.*, Ch. I §§1–3; §§23–24 | PARTLY | zbMATH 0223.14022: Ch. I is the analytic theory; the last two sections are theta groups and the Riemann form | § numbers not seen. |
| 102 | P15_S9 l.331 | A.9.28 | Birkenhake–Lange, Chs. 2–3, 6 | UNCHECKED | — | — |
| 103 | P15_S9 l.340 | A.9.29 | Mumford–Fogarty–Kirwan, *GIT*, 3rd ed., Ch. 7 §3, Ch. 6 §2 | UNCHECKED | — | — |
| 104 | P15_S9 l.340 | A.9.29 | Faltings–Chai, Ch. I §4 | UNCHECKED | — | — |
| 105 | P15_S9 l.349 | A.9.30 | AMRT, Ch. II, Ch. IV | VERIFIED | CUP front matter (as #46): "II Polyhedral reduction theory in self-adjoint cones"; "IV … 2 Projectivity of D/Γ" | — |
| 106 | P15_S9 l.349 | A.9.30 | Faltings–Chai, Ch. IV §2, Ch. V §5 | UNCHECKED | — | — |
| 107 | P15_S9 l.349 | A.9.30 | Lan, *Arithmetic Compactifications*, Chs. 6–7 | UNCHECKED | — | — |
| 108 | P15_S10 l.23 | A.10.1 (a)–(e) | SGA 4 (Exp. III–IV, VII §5, X 2.1, XII 5.1, XV 2.1, XVI 3.7, XVIII 3.2.5), SGA 4½ (Th. finitude 1.1), SGA 5 (I, VII) | UNCHECKED | — | — |
| 109 | P15_S10 l.23 | A.10.1 | Milne, *Étale Cohomology* (1980), III §§1–2, VI §2, §5, Cor. 2.8, Thm 11.1 | UNCHECKED | — | — |
| 110 | P15_S10 l.23 | A.10.1 | Gabber (Henselian invariance) | UNCHECKED | — | — |
| 111 | P15_S10 l.23 | A.10.1 (f) | Clozel, Perspect. Math. 10, 1990, Thm 3.14, Lemme 4.9 | PARTLY | zbMATH 0705.11029: *Motifs et formes automorphes*, Perspect. Math. 10, 77–159 (1990) | — |
| 112 | P15_S10 l.36 | A.10.2 | Atiyah–Bott, Ann. of Math. 88 (1968), Thm 4.12 | PARTLY | https://en.wikipedia.org/wiki/Atiyah%E2%80%93Bott_fixed-point_theorem and zbMATH 0167.21703: 88 (1968), 451–491 | — |
| 113 | P15_S10 l.36 | A.10.2 | Toledo–Tong, 108 (1978), Thm 3.2 | PARTLY | zbMATH 0413.32006: Ann. of Math. 108 (1978), 519–538, "II: The holomorphic Lefschetz formula" | Added the journal name "Ann. of Math." (the volume was printed without a journal). |
| 114 | P15_S10 l.36 | A.10.2 | Donovan, Bull. Soc. Math. France 97 (1969) | VERIFIED | zbMATH 0185.49401: BSMF 97 (1969), 257–273 | No item cited. |
| 115 | P15_S10 l.45 | A.10.3 | Faltings, JAMS 1 (1988), Thms I.4.1, III.2.1 | PARTLY | zbMATH 0764.14012: *p-adic Hodge theory*, 255–299 | — |
| 116 | P15_S10 l.45 | A.10.3 | Faltings, *Algebraic Analysis, Geometry, and Number Theory*, 1989, Thm 5.3 | PARTLY | zbMATH 0805.14008: *Crystalline cohomology and p-adic Galois-representations*, 25–80 | — |
| 117 | P15_S10 l.45 | A.10.3 | Tsuji, Invent. Math. 137 (1999), Thm 0.2 | PARTLY | zbMATH 0945.14008: 233–411 | — |
| 118 | P15_S10 l.54 | A.10.4 (a) | Berger, Invent. Math. 148 (2002), Thm 0.7 | PARTLY | zbMATH 1113.14016: *Représentations p-adiques et équations différentielles*, 219–284 | — |
| 119 | P15_S10 l.54 | A.10.4 | André; Mebkhout (148 (2002)) | VERIFIED | zbMATH 1081.12003 (André, Invent. 148, 285–317); zbMATH 1071.12004 (Mebkhout, Invent. 148, 319–351) | No item cited. |
| 120 | P15_S10 l.54 | A.10.4 | Kedlaya, Ann. of Math. 160 (2004), Thm 6.13 | PARTLY | https://arxiv.org/abs/math/0110124 : journal ref Annals 160 (2004), 93–184 | — |
| 121 | P15_S10 l.68 | A.10.5 (a) | Kisin, Progr. Math. 253 (2006), Prop. 2.1.12, Thm 2.3.1 | PARTLY | Search excerpt of the Springer record: *Crystalline representations and F-crystals*, Progr. Math. 253 (2006) | — |
| 122 | P15_S10 l.68 | A.10.5 (a) | Liu, Ann. Sci. ÉNS 40 (2007), Thm 2.3.1 | PARTLY | https://www.numdam.org/item/ASENS_2007_4_40_4_633_0 : 40 (2007), 633–674 | — |
| 123 | P15_S10 l.68 | A.10.5 (b),(c) | Kisin, Invent. Math. 178 (2009), §2 (closedness, Frobenius continuity in families) | WRONG (attribution) | https://dash.harvard.edu/entities/publication/73120378-e139-6bd4-e053-0100007fdf3b : Invent. 178 is *Modularity of 2-adic Barsotti-Tate representations*, a modularity lifting theorem. The deformation-ring paper is JAMS 21 (2008), 513–546 (https://geodesic.mathdoc.fr/export_citation/10_1090_S0894_0347_07_00576_0/bib). | Replaced by "Kisin (*Potentially semi-stable deformation rings*, J. Amer. Math. Soc. 21 (2008), 513–546)", as the P10_S7_c request asked. Its contents were not seen beyond the search summary; marker kept. |
| 124 | P15_S10 l.77 | A.10.6 (a) | Bhatt–Scholze, Camb. J. Math. 11 (2023), Thms 1.2, 5.6 | VERIFIED | https://ar5iv.labs.arxiv.org/html/2106.14735 : Thm 1.2 is the equivalence of prismatic F-crystals with crystalline Z_p-representations; the introduction ties Thm 5.6 to it | Journal data (11 (2023), 507–562) seen in a search excerpt only. |
| 125 | P15_S10 l.77 | A.10.6 (b) | Anschütz–Le Bras, Forum Math. Pi 11 (2023), e2, Thms 1.4.4, 4.7.1, §4 | PARTLY | https://geodesic.mathdoc.fr/export_citation/10_1017_fmp_2022_22/bib (11 (2023), e2); https://ar5iv.arxiv.org/html/1907.10525 : Thm 1.4.4 is the antiequivalence; §4.7 is "The prismatic Dieudonné modules of Q_p/Z_p and μ_{p^∞}" | Thm 4.7.1 not seen. |
| 126 | P15_S10 l.77 | A.10.6 (b) | cf. Fargues; Scholze–Weinstein 2013 | PARTLY | https://arxiv.org/abs/1211.6357 (*Moduli of p-divisible groups*) | — |
| 127 | P15_S10 l.77 | A.10.6 (a) | Wach 1996, Berger 2004 (Wach modules) | UNCHECKED | — | — |
| 128 | P15_S10 l.86 | A.10.7 (a) | Ax, J. Algebra 15 (1970), Thm 1 | PARTLY | zbMATH 0216.04703: 417–428 | — |
| 129 | P15_S10 l.86 | A.10.7 (a) | Sen, Ann. of Math. 90 (1969), Thm 2; Invent. Math. 62 (1980), §2 | PARTLY | zbMATH 0199.36301 (90 (1969), 33–46); zbMATH 0463.12005 (62 (1980), 89–116) | — |
| 130 | P15_S10 l.86 | A.10.7 (a) | Tate, *Proc. Conf. Local Fields*, 1967, §3, Prop. 8, Cor. 2 | PARTLY | zbMATH 0157.27601: 158–183 | — |
| 131 | P15_S10 l.86 | A.10.7 (b) | Serre, Astérisque 65 (1979), §1, Thm 1 | PARTLY | zbMATH 0446.20028: *Groupes algébriques associés aux modules de Hodge-Tate*, 155–187 | — |
| 132 | P15_S10 l.86 | A.10.7 (c) | Taylor, Duke Math. J. 63 (1991), Thm 1 | PARTLY | zbMATH 0810.11033: 281–332 | — |
| 133 | P15_S10 l.86 | A.10.7 (c) | Chenevier, LMS LNS 414, 2014, §1 | PARTLY | https://arxiv.org/abs/0809.0415 : to appear in the Durham Symposium proceedings | Volume number not seen. |
| 134 | P15_S10 l.97 | A.10.8 (a) | Fontaine, Astérisque 223 (1994), Exp. II–III, §2–5 | PARTLY | https://www.numdam.org/item/AST_1994__223__59_0/ (Exp. II, 59–101); https://www.numdam.org/item/AST_1994__223__113_0/ (Exp. III, 113–184) | §§ not seen. |
| 135 | P15_S10 l.97 | A.10.8 (b) | Bloch–Kato, Progr. Math. 86 (1990), Prop. 3.8, Cor. 3.8.4 | PARTLY | zbMATH 0768.14001: Grothendieck Festschrift I, 333–400 | — |
| 136 | P15_S10 l.97 | A.10.8 (c) | Fontaine, Progr. Math. 87 (1990), §3, Thm 3.4.3 | PARTLY | zbMATH 0743.11066: *Représentations p-adiques des corps locaux I*, 249–309 | — |
| 137 | P15_S10 l.97 | A.10.8 (c) | Herr, Bull. Soc. Math. France 126 (1998), §2, Thm 2.1 | PARTLY | https://www.numdam.org/item/BSMF_1998__126_4_563_0/ : 126 (1998), 563–600 | — |
| 138 | P15_S10 l.109 | A.10.9 (a) | Lang, *Algebra*, Ch. V, §2 (marker) | PARTLY | Catalogue contents in a search excerpt: "2. Algebraic closure 229" | Not opened; marker kept. |
| 139 | P15_S10 l.109 | A.10.9 (b) | Lang, *Algebra*, Ch. VIII, §1 (marker) | PARTLY | Same excerpt: "1. Transcendence bases 355" | Marker kept. |
| 140 | P15_S10 l.121 | A.10.10 | Serre, *Local Fields*, Ch. II §4, §5, §6 (marker) | PARTLY | https://en.wikipedia.org/wiki/Witt_vector cites *Local fields*, GTM 67, "section II.6"; §§4–5 not seen | Marker kept. |
| 141 | P15_S10 l.134 | A.10.11 | Koblitz, *p-adic Numbers, …*, Ch. IV (marker) | UNCHECKED | — | Marker kept. |
| 142 | P15_S10 l.143 | A.10.12 | Bosch–Güntzer–Remmert, *Non-Archimedean Analysis*, §3.4 (marker) | PARTLY | zbMATH 0539.14017: Grundlehren 261 (1984) | Marker kept. |
| 143 | P15_S10 l.152 | A.10.13 | Raynaud, BSMF 102 (1974), 241–280, §1 (marker) | VERIFIED (secondary) | https://www.numdam.org/item/BSMF_1974__102__241_0 (bibliographic data); https://ar5iv.labs.arxiv.org/html/2202.01018 states the classification as "([Ray74] théorème 1.4.1)" | Marker deleted; "Thm. 1.4.1" added. |
| 144 | P15_S10 l.163 | A.10.14 (a) | Roos, C. R. Acad. Sci. Paris 252 (1961) (marker) | PARTLY | Search excerpts (Wikipedia on Roos, Laudal, arXiv 2106.11758): 252 (1961), 3702–3704 | Pages not added (not opened). Marker kept. |
| 145 | P15_S10 l.163 | A.10.14 (a) | Bousfield–Kan, LNM 304, Ch. XI, §§6–7 (marker) | PARTLY | Search excerpt: LNM 304, Springer 1972 | §§ not seen. |
| 146 | P15_S10 l.163 | A.10.14 (a) | Grothendieck, Tôhoku Math. J. 9 (1957), Ch. I | PARTLY | https://www.jstage.jst.go.jp/article/tmj1949/9/2/9_2_119/_article : *Sur quelques points d'algèbre homologique*, 9 (1957), no. 2, 119–183 | — |
| 147 | P15_S10 l.163 | A.10.14 (b) | Weibel, Ch. 2, §2.3 (marker) | UNCHECKED | CUP front matter refused (HTTP 403) | Marker kept. |
| 148 | P15_S10 l.174 | A.10.15 | Fontaine, *Le corps des périodes p-adiques*, Astérisque 223 (1994), Exposé II (marker) | VERIFIED | https://www.numdam.org/item/AST_1994__223__59_0/ : "Exposé II : Le corps des périodes p-adiques", 59–101 | Marker deleted; pages 59–101 added. |
| 149 | P15_S10 l.174 | A.10.15 | Fontaine–Ouyang, *Theory of p-adic Galois Representations* (marker) | UNCHECKED | — | Marker kept. |
| 150 | P15_S10 l.185 | A.10.16 | Fontaine, *Représentations p-adiques semi-stables*, Astérisque 223 (1994), Exposé III, §3 (marker) | PARTLY | https://www.numdam.org/item/AST_1994__223__113_0/ : "Exposé III : Représentations p-adiques semi-stables", 113–184 | §3 not seen; marker kept. |

Tally: 150 rows. VERIFIED 19, PARTLY 63, WRONG 4 (rows 55, 56, 63, 123), NOT FOUND 2 (rows 21, 34), UNCHECKED 62.

Attribution notes:
- Row 123 is a wrong attribution with correct bibliographic data: the Invent. 178 paper is about 2-adic modularity, not closedness in families.
- Row 55: the integral Hodge–Tate result over O_C is credited, by the very paper the entry cites, to Fargues's chapter in the Fargues–Genestier–Lafforgue book.
- No other attribution was contradicted by a source I opened.

## STATEMENTS TO REVIEW

1. **res:A.9.2 (d).** Request from P9_S7_d (referee 2). The statement covers projective complex varieties only. The formal hypothesis `GagaSections`, used in res:P9.S7.R15.L7, res:P9.S7.R15 and res:P9.S6.R11.L12, is GAGA for sections on *proper* smooth complex schemes. That case is in SGA 1, Exp. XII: https://en.wikipedia.org/wiki/GAGA cites Exp. XII, §4, "Théorèmes de comparaison cohomologique et théorèmes d'existence", with the comparison isomorphism for proper f. Consider stating (d) for proper schemes and citing SGA 1, Exp. XII. Not edited.
2. **res:A.9.8 (b).** Request from P10_S3_a. Part (b) presupposes that A_{g,1,l} represents the moduli functor. Entry res:A.9.29, added 2 Dec, now states this. Consider a cross-reference from (b) to res:A.9.29. Not edited.
3. **res:A.10.3.** Request from P10_S4_c. It asks for the integral A_cris comparison as a part (c) or a new entry. `map_A10.json` lists it as not written: no published statement in the descent form is known. The integral form stays a result of Part X (res:P10.S4.R13.L3.rem). No action on references.
4. **Requests not written (map_A9.json).**
   - P9_S6_d #1 and P9_S7_d #2: complex uniformisation of unitary PEL moduli.
   - P9_S7_d #1: integral toroidal compactification at good primes. Its reason says the requested form is the formalization's construction, not the theorem of Faltings–Chai and Lan (2013, Thms. 6.4.1.1, 7.3.3.4) that res:A.9.8 (c) cites.
   - P10_S3_c #1: prime-to-p Hecke action.

   These are statement matters for the editors of Parts IX–X. No reference was affected.
5. **res:A.9.11 (a)** (notation only; request from P9_S6_c says no change is needed). Here v is a multiplicative absolute value: "v(p)<1", "v(κ)^{p−1}≤v(p)". In res:A.10.12, v is an additive valuation. In the multiplicative reading, (a) agrees with the source now cited (FGL08, Thm. II.1.1: the cokernel is killed by p^{1/(p−1)}, per Scholze–Weinstein). Consider saying "absolute value" in A.9.11 to avoid confusion. Not edited.

The requests from P9_S7_a and P9_S7_c point to "Appendix A requests above" in their own files. They concern the existence of entries (A.9.7 and further entries), not references. Nothing to act on here.

## CORRECTIONS MADE

Corrections to references (8):

1. P15_S10, res:A.10.5 proof. "Kisin (Invent. Math. 178 (2009), §2; …)" became "Kisin (*Potentially semi-stable deformation rings*, J. Amer. Math. Soc. 21 (2008), 513–546; …)". Wrong attribution; see row 123 and the P10_S7_c request.
2. P15_S10, res:A.10.13 proof. "§1 (classification of F-vector space schemes; number to verify in the primary text)" became "§1, Thm. 1.4.1 (classification of F-vector space schemes)". Number added; marker deleted.
3. P15_S10, res:A.10.15 proof. "Exposé II (…; section and number to verify in the primary text)" became "Exposé II, 59–101 (…)". Pages added; marker deleted.
4. P15_S10, res:A.10.2 proof. "Toledo–Tong (108 (1978), …" became "Toledo–Tong (Ann. of Math. 108 (1978), …". Journal name added.
5. P15_S9, res:A.9.1 proof. "Kollár (*Res. Sing.*, Ch. 3, Thms. 3.26, 3.27, 3.35; citation from memory; primary text to verify)" became "Kollár (*Lectures on Resolution of Singularities*, Ch. 3, Thms. 3.26, 3.27, 3.35)". Title written out; marker deleted.
6. P15_S9, res:A.9.11 proof. "Fargues (*Astérisque* 319, 2008, §3)" became "Fargues (in Fargues–Genestier–Lafforgue, *L'isomorphisme entre les tours de Lubin–Tate et de Drinfeld*, Progr. Math. 262, 2008, Thm. II.1.1)".
7. P15_S9, res:A.9.11 proof. "Scholze–Weinstein (… Thm. 5.2.1)" became "(… Prop. 4.3.6)", using the numbering of the arXiv version.
8. P15_S9, res:A.9.14 proof. "Burgos–Kramer–Kühn (*Duke* 128, 2005, §§5–6; …" became "(*Doc. Math.* 10, 2005, §§5–6; …".

Markers deleted (4):
- A.9.1: Kollár.
- A.9.19: Matsumura §§7–8.
- A.10.13: Raynaud.
- A.10.15: Fontaine, Exposé II.

No statement, label, `\Lean` line or entry order was changed.
