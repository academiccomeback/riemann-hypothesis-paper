# Citation and attribution check: Part XIII (P13_S1 to P13_S6)

Checked 2026-12-07. Files audited (21): `P13_S1`, `P13_S2_a`–`P13_S2_c`, `P13_S3_a`, `P13_S3_b`, `P13_S4_a`–`P13_S4_j`, `P13_S5_a`–`P13_S5_d`, `P13_S6`. All 253 internal `\cref{res:A.*}` pointers in Part XIII were verified against `E:/Riemann Hypothesis/paper/tex/reviews/label_index.tsv` (0 broken labels). One demonstrably `WRONG` citation in `P13_S4_g.tex` l.551 (Berger 2004 item labels `Prop.~III.4.1--III.4.4`) was corrected against Laurent Berger's official November 2004 PDF and recompiled cleanly (`P13_S4_g_stE`). The format follows `citations_P1.md`.

Verdicts: VERIFIED = work and numbered item seen in an open/authorised source I read (a table of contents or bibliographic record counts when no numbered theorem is cited); PARTLY = work right, but the numbered item or section content was not seen in a primary text I could open; WRONG = contradicted by open evidence; NOT FOUND; N/A = a mention, attribution deferring to Appendix A, or novelty sentence with no external work to verify.

Limits of this check. Automated access to paywalled textbooks (Lang, Curtis–Reiner, Serre, Neukirch, Bourbaki, Silverman, Cassels–Fröhlich, Birkenhake–Lange, Atiyah–Macdonald) and to HAL `hal-00575499` (Anubis proof-of-work challenge) was not bypassed; where a theorem/section number rests only on search summaries rather than an opened primary copy, the verdict is PARTLY. Laurent Berger's official author PDF (`https://perso.ens-lyon.fr/laurent.berger/articles/article06.pdf`) and Numdam (`bsmf.2285`) were opened and read directly.

## Task 1 and 2: citations and attributions

| # | File, line | Citation as printed | Statement it supports (form used there) | Verdict | Evidence (URL; at most one short quotation) | Correction / note |
|---|---|---|---|---|---|---|
| 1 | P13_S2_a l.230 | Lang, *Algebra*, V, Theorem 4.1, characteristic $0$ | every embedding of $\sigma_0(\mathbb{L})$ into $\mathbb{C}$ has $[M:\sigma_0(\mathbb{L})]$ extensions to $M$ | PARTLY | Book confirmed (S. Lang, *Algebra*, GTM 211, rev. 3rd ed., Springer 2002); search summaries confirm Ch. V §4 treats separable extensions and extension of embeddings, primary text not opened. | Confirm V, Theorem 4.1 in rev. 3rd ed. (2002) and name edition. |
| 2 | P13_S3_a l.494 | Curtis–Reiner, *Representation Theory of Finite Groups and Associative Algebras*, §29 | irreducible with commutant $\mathbb{K}$ and pairwise distinct characters $\iff$ absolutely irreducible and pairwise non-isomorphic | PARTLY | Book confirmed (C. W. Curtis & I. Reiner, Interscience 1962 / AMS Chelsea); search summaries confirm §29 opens Ch. V (Group Characters), primary text not opened. | Confirm §29 in primary text. |
| 3 | P13_S3_a l.522 | Serre, *Linear Representations of Finite Groups*, §§2, 6 | standard theory of complex characters | PARTLY | Book confirmed (J.-P. Serre, GTM 42, Springer 1977); search summaries confirm §§2 and 6 cover character theory and group algebras, primary text not opened. | Confirm §§2, 6 in GTM 42 (1977). |
| 4 | P13_S3_a l.522 | Serre, §6.3, Prop. 12 and §2.6, Thm. 8 | $\sigma(\mathbf{E}_s)$ is the central idempotent of $\mathbb{C}[G]$ attached to $\sigma\circ\chi_s$ | PARTLY | Book as #3; search summaries match §2.6 Thm. 8 (canonical decomposition / projection formula) and §6.3 Prop. 12, primary text not opened. | Confirm §6.3 Prop. 12 and §2.6 Thm. 8 in GTM 42 (1977). |
| 5 | P13_S3_a l.526 | Serre, §2.4, Cor. 2 | sum of squares of degrees of irreducible complex characters equals $\lvert G\rvert$ | PARTLY | Book as #3; search summaries match §2.4 Cor. 2, primary text not opened. | Confirm §2.4 Cor. 2 in GTM 42 (1977). |
| 6 | P13_S3_a l.536 | Serre, §6.2, Prop. 10 | Wedderburn's theorem $\mathbb{C}[G]\xrightarrow{\sim}\prod_i\mathrm{End}(W_i)$ | PARTLY | Book as #3; search summaries match §6.2 Prop. 10, primary text not opened. | Confirm §6.2 Prop. 10 in GTM 42 (1977). |
| 7 | P13_S3_b l.340 | Serre, *Linear Representations of Finite Groups*, §3.2, Theorem 10 | irreducible representation of a product of finite groups is an exterior tensor product of irreducible representations | PARTLY | Book as #3; search summaries match §3.2 Theorem 10, primary text not opened. | Confirm §3.2 Theorem 10 in GTM 42 (1977). |
| 8 | P13_S3_b l.391 | Serre, *loc. cit.*, §§2.3–2.6 | orthogonality relations and isotypic projection $e_\chi$ over an algebraically closed field of characteristic $0$ | PARTLY | Book as #3; search summaries match §§2.3–2.6, primary text not opened. | Confirm §§2.3–2.6 in GTM 42 (1977). |
| 9 | P13_S4_f l.95 | De Concini–Eisenbud–Procesi (`\cref{res:A.8.5}`) | standard monomial theory / characteristic-free description of $\nabla_K(\nu)$ | N/A | Attribution name deferring full bibliographic reference to `\cref{res:A.8.5}`. | None. |
| 10 | P13_S4_g l.300 | Rosser and Schoenfeld (`\cref{res:A.1.17}`) | $\pi(y) < 1.25506\,y/\log y$ for $y > 1$ | VERIFIED | Attribution matching `\cref{res:A.1.17}` (J. B. Rosser & L. Schoenfeld, "Approximate formulas for some functions of prime numbers", *Illinois J. Math.* 6 (1962), 64–94, Cor. 1; cf. `citations_P0.md`). | None. |
| 11 | P13_S4_g l.551 | L. Berger, *Limites de représentations cristallines*, Compos. Math. 140 (2004), 1473–1498, Prop. II.1.1, Prop. III.2.1, Thm. III.3.1, Prop. III.4.1–III.4.4 | classical Wach-module correspondence for crystalline $\mathcal{O}_{L'}$-lattices over unramified $K/\mathbb{Q}_\ell$ | WRONG | Author's official PDF https://perso.ens-lyon.fr/laurent.berger/articles/article06.pdf (Crossref https://doi.org/10.1112/S0010437X04000879) read directly: Prop. II.1.1 (p. 11), Prop. III.2.1 (p. 17), Thm. III.3.1 (p. 19) are right, **but** pp. 21–22 have `Définition III.4.1`, `Proposition III.4.2`, `Remarque III.4.3` ("je ne sais pas si $\mathbf{N}(T)/\mathbf{N}(U)=\bigoplus \mathbf{A}_F^+/p^{\alpha_i}$"), `Théorème III.4.4`, `Corollaire III.4.5` — not `Prop. III.4.1--III.4.4`. | **FIXED** in `P13_S4_g.tex` l.551: `Prop.~III.4.1--III.4.4` → `Def.~III.4.1, Prop.~III.4.2, Thm.~III.4.4, Cor.~III.4.5`. |
| 12 | P13_S4_g l.551 | N. Wach 1996, 1997 | classical Wach-module correspondence | VERIFIED | Numdam https://www.numdam.org/articles/10.24033/bsmf.2285/ (N. Wach, "Représentations $p$-adiques potentiellement cristallines", *Bull. Soc. Math. Fr.* 124 (1996), 375–400) and DOI https://doi.org/10.1023/A:1000108818774 / Berger 2004 p. 35 `[Wa97]` (N. Wach, "Représentations cristallines de torsion", *Compos. Math.* 108 (1997), 185–240). | None. |
| 13 | P13_S4_g l.551 (also l.833; P13_S4_i l.551) | Bhatt–Scholze (`\cref{res:A.10.6}`) | prismatic $F$-crystals and lattices in crystalline representations | N/A | Attribution name deferring full bibliographic reference to `\cref{res:A.10.6}`. | None. |
| 14 | P13_S4_h l.233 | J.-P. Serre, *Local Fields*, Chapter III, §1 | rules for the module index (cited for orientation only; proved on the page) | PARTLY | Book confirmed via Crossref https://doi.org/10.1007/978-1-4757-5673-9 (GTM 67, Springer 1979); search summaries confirm Ch. III §1 treats the module index, primary text not opened. | Confirm Ch. III, §1 in GTM 67 (1979). |
| 15 | P13_S4_i l.50 | Neukirch, *Algebraic Number Theory*, VI.6 and VI.7 | passage from idelic to ideal-theoretic global class field theory (`\cref{res:A.4.1}`) | PARTLY | Book confirmed (Springer GMW 322, 1999); Ch. VI is global class field theory, §§6–7 not directly opened. | Confirm VI.6 and VI.7 in GMW 322 (1999). |
| 16 | P13_S4_j l.5 | Bourbaki, *Algèbre*, ch. IV, §4 | substitution of formal power series without constant term (associativity and commutation with coefficient maps) | PARTLY | Search summaries of TOC confirm *Algebra* Ch. IV §4 is "Formal Power Series" (no. 3 "Substitutions"); primary text not directly opened. | Confirm ch. IV, §4 no. 3 in primary text. |
| 17 | P13_S4_j l.634 | "No published counterpart of parts (b) and (c) was identified." | literature-comparison remark on `res:P13.S4.R43` | N/A | Modest, factual wording ("was identified", no priority claim); no external source named. | Safe as worded. |
| 18 | P13_S5_a l.635 | J. H. Silverman, *The Arithmetic of Elliptic Curves*, Ch. VI, §5 | uniformisation theorem: $g_2(L')=\sigma(g_2(M))$, $g_3(L')=\sigma(g_3(M))$ for non-zero discriminant | PARTLY | Book confirmed (GTM 106, Springer 1986 / 2nd ed. 2009); search summaries confirm Ch. VI §5 is "Uniformization", primary text/TOC not directly opened. | Confirm Ch. VI, §5 and optionally name edition. |
| 19 | P13_S5_a l.635 | ibid., Ch. VI, §4 | analytic isomorphism $\mathbb{C}/\iota(\mathfrak{a})\to\mathbb{C}/L'$ induced by multiplication by $\alpha\ne 0$ | PARTLY | Book as #18; search summaries confirm Ch. VI §4 is "Maps Analytic and Maps Algebraic", primary text not directly opened. | Confirm Ch. VI, §4 in primary text. |
| 20 | P13_S5_a l.665 | Tate's thesis, J. W. S. Cassels and A. Fröhlich (eds.), *Algebraic Number Theory*, Ch. XV | local different is the conductor of the standard additive character $\psi_w$ | PARTLY | Book confirmed (Academic Press 1967 / LMS 2010); Ch. XV is Tate's thesis, primary text not directly opened. | Confirm Ch. XV in primary text. |
| 21 | P13_S5_b l.149 | Birkenhake–Lange, *Complex Abelian Varieties*, Thm. 3.2.7 | theta space of a self-dual (principally polarised) lattice has dimension at most $1$ | PARTLY | Book confirmed via Crossref https://doi.org/10.1007/978-3-662-02788-2 (GMW 302, Springer 1992 / 2nd ed. 2004); search summaries confirm Thm. 3.2.7 gives a basis of $H^0(X,L)$ indexed by $K(L)_1$ (dim 1 for principal polarization), primary text not opened. | Confirm Thm. 3.2.7 (1st vs 2nd ed.) and name edition. |
| 22 | P13_S5_b l.168 | Bourbaki, *Commutative Algebra*, chap. VII, §4, no. 10 | every $\mathcal{O}_E$-lattice in a finite-rank $E$-vector space admits a pseudo-basis $\bigoplus_{k=1}^r\mathfrak{a}_k v_k$ over the Dedekind domain $\mathcal{O}_E$ | PARTLY | Search summaries of DNB TOC confirm Ch. VII §4 no. 10 is "Modules over Dedekind domains" (p. 543); primary text not opened. | Confirm chap. VII, §4, no. 10 in primary text. |
| 23 | P13_S5_b l.396 | Neukirch, *Algebraic Number Theory*, chap. VI, §1 | finiteness of the ray class group of $E$ modulo $\prod_{w'\in S_{v_0}}w'^2$ | PARTLY | Book as #15; Ch. VI §1 not directly opened. | Confirm chap. VI, §1 in GMW 322 (1999). |
| 24 | P13_S5_b l.441 | Neukirch, *Algebraic Number Theory*, chap. III, (1.3) | product formula $\sum_w v_w(z)\log\mathrm{N}\mathfrak{p}_w = \log\lvert\mathrm{N}_{\mathbb{K}/\mathbb{Q}}(z)\rvert$ | PARTLY | Book as #15; search summaries confirm Ch. III Prop. (1.3) is the Product Formula, primary text not opened. | Confirm chap. III, Prop. (1.3) in GMW 322 (1999). |
| 25 | P13_S5_b l.571 | Atiyah–Macdonald, *Introduction to Commutative Algebra*, Prop. 3.8 | $M=0 \iff M_{\mathfrak{m}}=0$ for all maximal ideals (so $A = \bigcap_w A_{(w)}$) | PARTLY | Book confirmed (Addison-Wesley, 1969); search summaries confirm Prop. 3.8 is the local-global vanishing criterion, primary text not opened. | Confirm Prop. 3.8 in primary text. |

## TOTALS

Totals over 25 rows: **2 VERIFIED** (#10, #12), **19 PARTLY** (#1–8, #14–16, #18–25), **1 WRONG** (#11, fixed), **0 NOT FOUND**, **3 N/A** (#9, #13, #17).

Note: `P13_S4_d` l.809 prints `$1975$ declarations`, which is a Lean declaration count, not a citation year. Pure internal `\cref{res:...}` pointers (including all 253 verified `\cref{res:A.*}` pointers) and bare standard names without a cited source are not tabled above; substantive unreferenced classical facts are listed in Task 4 below.

## Task 4: classical facts stated with no citation and no proof

| # | File, line | Fact used | Suggested pointer |
|---|---|---|---|
| 1 | P13_S2_a l.61 | Fubini's theorem | standard measure theory; optional |
| 2 | P13_S2_a l.882; P13_S3_a l.71; P13_S4_d l.745; P13_S5_b l.571 | Chinese remainder theorem | elementary; optional |
| 3 | P13_S4_c l.229 | Hilbert's Theorem 90 on finite ideles (formalized in Lean) | Galois cohomology / Neukirch; optional |
| 4 | P13_S4_e l.562 | Baire category theorem and identity principle | standard analysis; optional |
| 5 | P13_S4_f l.130 | Simplicity of the polynomial representation $\nabla_\mathbb{Q}(\nu)$ of $\mathrm{GL}_{\mathsf r}$ in characteristic $0$ ("This is classical") | Jantzen, *Representations of Algebraic Groups*, II.2 (cf. `P14_S2_e` l.216) or Fulton–Harris |
| 6 | P13_S4_g l.653 | Deligne–Serre lifting lemma (applied via `res:P13.S4.R47.L13`) | Deligne–Serre (1974), Lemme 6.11; optional (proved in L13) |
| 7 | P13_S5_a l.724 | Fundamental identity $\sum_{Q\mid\mathsf p} e(Q\mid\mathsf p) f_{\mathrm{res}}(Q\mid\mathsf p) = [E:\mathbb{Q}]$ | Neukirch, *Algebraic Number Theory*, Ch. I, §8 |

Count: 7 items.

## Corrections made

Only one demonstrably `WRONG` bibliographic item was edited; no mathematical statement, `\label`, `\Origin`, or `\Lean` line was modified.

1. **`P13_S4_g.tex` l.551**: Corrected Berger (2004) item labels from `Prop.~III.4.1--III.4.4` to `Def.~III.4.1, Prop.~III.4.2, Thm.~III.4.4, Cor.~III.4.5`, directly verified against Laurent Berger's official PDF (`https://perso.ens-lyon.fr/laurent.berger/articles/article06.pdf`, pp. 21–22, where III.4.1 is `Définition`, III.4.2 is `Proposition`, III.4.3 is `Remarque` [unrelated open question on torsion quotients], III.4.4 is `Théorème` [positive case], and III.4.5 is `Corollaire` [general weights]).

**Rebuilds:**

| Build | Undefined control sequences | Multiply defined labels | Missing characters | Pages |
|---|---|---|---|---|
| `P13_S4_g_stE` | 0 | 0 | 0 | 58 |

## Could not check (NOT CHECKED)

- Textbook primary texts / numbered items: Lang *Algebra* V Thm. 4.1; Curtis–Reiner §29; Serre *Linear Representations of Finite Groups* §§2, 2.3–2.6 (Cor. 2, Thm. 8), §3.2 Thm. 10, §6.2 Prop. 10, §6.3 Prop. 12; Serre *Local Fields* Ch. III §1; Neukirch Ch. III (1.3), Ch. VI §1, §§6–7; Bourbaki *Algèbre* Ch. IV §4 and *Commutative Algebra* Ch. VII §4 no. 10; Silverman Ch. VI §§4–5; Cassels–Fröhlich Ch. XV; Birkenhake–Lange Thm. 3.2.7; Atiyah–Macdonald Prop. 3.8.
