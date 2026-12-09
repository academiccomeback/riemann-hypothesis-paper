# Citation and attribution check: Part IV (P4_S1 to P4_S7_e)

Checked 2026-12-07. Scope: all 13 section files of Part IV (`sections/P4_S1.tex`, `P4_S2.tex`, `P4_S3_a.tex`, `P4_S3_b.tex`, `P4_S4.tex`, `P4_S5.tex`, `P4_S6_a.tex`, `P4_S6_b.tex`, `P4_S7_a.tex`, `P4_S7_b.tex`, `P4_S7_c.tex`, `P4_S7_d.tex`, `P4_S7_e.tex`). Six files (`P4_S1`, `P4_S2`, `P4_S3_a`, `P4_S3_b`, `P4_S5`, `P4_S6_a`) contain external bibliographic citations or attributions; the other seven (`P4_S4`, `P4_S6_b`, `P4_S7_a`–`P4_S7_e`) contain internal `\cref` pointers only. All 187 internal `\cref{res:A.*}` pointers in Part IV were checked against `reviews/label_index.tsv` (0 missing). Edits were made to reference markers in `P4_S2.tex` only (removing two `"to verify"` markers whose cited works were verified); `P4_S2.tex` rebuilt cleanly via `build_section.py --name P4_S2_stE` (0 undefined control sequences, 0 multiply defined labels, 0 missing characters). The format follows `citations_P1.md`.

Verdicts: VERIFIED = work and numbered item (or chapter/section) seen in a source I opened (for author–year-only citations, the work was identified unambiguously in zbMATH/arXiv and matches the stated result; "secondary source" means a numbered item was seen in an opened citing paper rather than the original book); PARTLY = work right, but the numbered item or section was not seen in a source I could open; WRONG = contradicted by an opened source; NOT FOUND = no trace; N/A = a mention or attribution with no specific work named, so there is nothing bibliographic to verify.

Limits of this check. Project Euclid returned an Incapsula anti-bot challenge on Weil (1965) and was abandoned immediately per policy; SpringerLink and Cambridge Core book-text endpoints are paywalled. Sources actually opened and read: zbMATH Open API records (`https://api.zbmath.org/v1/document/_search?...`, cached in `build/scratch_stageE_P4_P5/zb_reviews.txt`), arXiv abstract pages (`arxiv.org/abs/1911.02342`), ar5iv HTML renderings (`ar5iv.labs.arxiv.org/html/1207.4709`, `1512.03866`, `2210.16218`), Cambridge University Press TOC PDF for Lidl–Niederreiter (`9780521392310_toc.pdf`), Nolan Wallach's Luminy lecture notes (`luminy-port2.pdf`), and Stephen Kudla's Kyoto survey (`kyoto.pdf`).

## Task 1 and 2: citations and attributions

| # | File, line | Citation as printed | Statement it supports (form used there) | Verdict | Evidence (URL; at most one short quotation) | Correction / note |
|---|---|---|---|---|---|---|
| 1 | P4_S1 l.102 | Weil 1964/1965 | continuity, admissibility, rational-group invariance, and moderate growth of the theta distribution | VERIFIED | zbMATH Zbl 0203.03305 (*Acta Math.* 111 (1964), 143–211) & Zbl 0161.02304 (*Acta Math.* 113 (1965), 1–87); Kudla, https://www.math.toronto.edu/~skudla/kyoto.pdf , pp. 3, 43 (`[40]`, `[41]`) | none (author–year only; accompanies `\cref{res:A.5.1}(c)`). |
| 2 | P4_S2 l.40 | Borel, *Boulder*, 1966; citation from memory; primary text to verify | Godement's convergence criterion for Siegel Eisenstein series on $\mathrm{U}(\mathsf n,\mathsf n)$ | VERIFIED (secondary source) | zbMATH Zbl 0191.09601 (A. Borel, *Introduction to automorphic forms*, *Proc. Sympos. Pure Math.* 9 (1966), 199–210); Wallach, https://mathweb.ucsd.edu/~nwallach/luminy-port2.pdf , p. 82: "a method of Godement explained by A. Borel ... Proceedings of Symposia in Pure Mathematics, 9 ... Lemma 11.1" | **Edited (`P4_S2.tex` l.40)**: removed `; citation from memory; primary text to verify`. |
| 3 | P4_S2 l.62 | Langlands 1976 (with `; citations from memory; primary texts to verify`) | meromorphic continuation of Eisenstein series on $\mathrm{U}(\mathsf n,\mathsf n)$ | VERIFIED | zbMATH Zbl 0332.10018: R. P. Langlands, *On the functional equations satisfied by Eisenstein series*, LNM 544, Springer 1976 | **Edited (`P4_S2.tex` l.62)**: removed `; citations from memory; primary texts to verify` (shared with #4–#7). |
| 4 | P4_S2 l.62 | Kudla--Rallis 1988, 1994 | meromorphic continuation and poles of Siegel Eisenstein series | VERIFIED | zbMATH Zbl 0644.10021 (*J. Reine Angew. Math.* 387 (1988), 1–68), Zbl 0644.10022 (391 (1988), 65–84), Zbl 0818.11024 (*Ann. of Math.* 140 (1994), 1–80); Kudla as #1, refs `[18]`, `[19]`, `[23]` | Marker removed (#3). Note: Kudla–Rallis treat $\mathrm{Sp}_n$; $\mathrm{U}(n,n)$ is covered by Tan (#5) and Shimura (#6). |
| 5 | P4_S2 l.62 | Tan 1999 | poles and meromorphic continuation of Siegel Eisenstein series on $\mathrm{U}(\mathsf n,\mathsf n)$ | VERIFIED | zbMATH Zbl 0963.11028: V. Tan, *Poles of Siegel Eisenstein series on $U(n,n)$*, *Canad. J. Math.* 51 (1999), 164–175 | Marker removed (#3). |
| 6 | P4_S2 l.62 | Shimura 1997 | analytic properties of Siegel Eisenstein series on unitary groups | VERIFIED | zbMATH Zbl 0906.11020: G. Shimura, *Euler Products and Eisenstein Series*, CBMS Regional Conf. Ser. Math. 93, AMS 1997 | Marker removed (#3). |
| 7 | P4_S2 l.62 | Bernstein--Lapid 2019 | meromorphic continuation of Eisenstein series | VERIFIED | https://arxiv.org/abs/1911.02342 : J. Bernstein & E. Lapid, *On the meromorphic continuation of Eisenstein series*, Nov. 2019 (published *J. Amer. Math. Soc.* 37 (2024), 187–234, Zbl 1554.11048) | Marker removed (#3). Optional: update to `2024` (or `2019/2024`) to reflect JAMS publication. |
| 8 | P4_S3_a l.59 | Lidl--Niederreiter, *Finite Fields*, Theorem 5.15 | evaluation of non-degenerate quadratic Gauss sums over finite fields of odd characteristic | VERIFIED (secondary source) | CUP TOC (2nd ed., 1997), https://assets.cambridge.org/97805213/92310/toc/9780521392310_toc.pdf ("5.2 Gaussian Sums 192"); https://ar5iv.labs.arxiv.org/html/1512.03866 , Lemma 1: "Lemma 1 (Theorem 5.15, [21]) ... $G(\eta,\chi_1) = (-1)^{m-1}\sqrt{-1}^{(p-1)^2 m/4}\sqrt{q}$" | Optional: name the edition (2nd ed., CUP 1997; Zbl 0866.11069). |
| 9 | P4_S3_a l.148 | Weil 1965 (for $m>2n$) | unitary Siegel–Weil formula in the convergent range $m>2n$ | VERIFIED | as #1 (Zbl 0161.02304); Gan–Qiu–Takeda, https://ar5iv.labs.arxiv.org/html/1207.4709 , §7.1: "The convergent Siegel-Weil formula is due to Weil [We1], Kudla-Rallis [KR1], Ichino [I3] and Yamana [Y2]" | none. |
| 10 | P4_S3_a l.148 | Ichino, *Math. Z.* 255 (2007) (for $n<m\le 2n$) | unitary Siegel–Weil formula in the range $n<m\le 2n$ | VERIFIED | zbMATH Zbl 1223.11056: A. Ichino, *On the Siegel–Weil formula for unitary groups*, *Math. Z.* 255 (2007), 721–729; Gan–Qiu–Takeda as #9 (`[I3]`) | none (no item number cited). |
| 11 | P4_S3_a l.148 | Ichino, *Math. Z.* 247 (2004) (for $m\le n$, paired with Yamana 2011) | regularised unitary Siegel–Weil formula for $m\le n$ (central boundary $m=n$ and complementary residues) | VERIFIED | zbMATH Zbl 1071.11022: A. Ichino, *A regularized Siegel–Weil formula for unitary groups*, *Math. Z.* 247 (2004), 241–277; https://ar5iv.labs.arxiv.org/html/2210.16218 Prop. 2.3 (`[Ich04, Theorem 4.2]`, 1-dim $V$); Gan–Qiu–Takeda as #9 §7.2 (`[I2, Theorems 4.1 and 4.2]`) | Accurate as a pair with Yamana (#12): Ichino 2004 covers the central point $m=n$ (and complementary second-term residues), while Yamana 2011 covers all $m\le n$. |
| 12 | P4_S3_a l.148 | Yamana, *Compos. Math.* 147 (2011) (for $m\le n$) | unitary Siegel–Weil formula for $m\le n$ | VERIFIED | zbMATH Zbl 1255.11026: S. Yamana, *On the Siegel–Weil formula: the case of singular forms*, *Compos. Math.* 147 (2011), 1003–1021; Gan–Qiu–Takeda as #9 Thm. 7.4 (`[Y2, Theorem 2.2]`) | none (no item number cited). |
| 13 | P4_S3_a l.267 | Weil 1965, § VI | Weil's convergence criterion for the adelic theta integral | PARTLY | Work verified (#1, *Acta Math.* 113 (1965), 1–87, Zbl 0161.02304; Kudla as #1 p. 4 cites `[41]` for Weil's convergence criterion), but section numbering `§ VI` was not seen in an opened source (Project Euclid blocked by anti-bot challenge) | Confirm against a library copy of *Acta Math.* 113 (1965) whether the convergence criterion is numbered `§ VI` or Arabic / Chapter I. |
| 14 | P4_S3_a l.267 | Weil, *Acta Math.* 113 (1965) | Weil's Siegel formula in the absolutely convergent range | VERIFIED | as #1 (Zbl 0161.02304: *Acta Math.* 113 (1965), 1–87) | none (no item number cited). |
| 15 | P4_S3_b l.46 | Ichino 2007 | regularised Siegel–Weil theorem for unitary groups ($n<m\le 2n$) | VERIFIED | as #10 (*Math. Z.* 255 (2007), 721–729, Zbl 1223.11056) | none. |
| 16 | P4_S3_b l.150 | Weil's and Mumford's models of the Heisenberg representation | attribution of the lattice/theta-function vs. Schrödinger models and intertwiners | N/A | name-only attribution accompanying `\cref{res:A.5.14}` (no specific work/year cited here) | none (Weil 1964 verified in #1; Mumford's theta-group references are in A.5.14). |
| 17 | P4_S3_b l.293 | Piatetski-Shapiro--Rallis 1987 | doubling method basic identity and local zeta integrals | VERIFIED | Kudla as #1, pp. 30–31, 42 ref `[30]`: I. I. Piatetski-Shapiro & S. Rallis, *L-functions for classical groups*, LNM 1254, Springer 1987, pp. 1–52 (see also Zbl 0566.10022 for their 1984 announcement) | none. |
| 18 | P4_S3_b l.293 | Li 1992 | doubling method for unitary groups | VERIFIED | zbMATH Zbl 0749.11032: J.-S. Li, *Non-vanishing theorems for the cohomology of certain arithmetic quotients*, *J. Reine Angew. Math.* 428 (1992), 177–217 | none (author–year only; accompanies `\cref{res:A.5.8}`). |
| 19 | P4_S3_b l.293 | Lapid--Rallis 2005 | local doubling zeta integrals and functional equations | VERIFIED | zbMATH Zbl 1188.11023: E. M. Lapid & S. Rallis, *On the local factors of representations of classical groups*, OSU Math. Res. Inst. Publ. 11, de Gruyter 2005, pp. 309–359 | none. |
| 20 | P4_S3_b l.350 | Piatetski-Shapiro--Rallis 1987 | unramified split and inert local doubling computations | VERIFIED | as #17 | none. |
| 21 | P4_S3_b l.350 | Li 1992 | unramified split and inert local doubling computations | VERIFIED | as #18 | none. |
| 22 | P4_S3_b l.353 | MacDonald/Casselman--Shalika formula | attribution for evaluating the Cartan double-coset volume sum at an inert place | N/A | name-only attribution (no work/year cited; proved internally in Lean via Gaussian-binomial closed form) | Spelling note: `MacDonald` -> `Macdonald` (I. G. Macdonald). |
| 23 | P4_S3_b l.1157 | Kudla--Rallis 1994 | classical regularised Siegel–Weil theorem | VERIFIED | as #4 (*Ann. of Math.* 140 (1994), 1–80, Zbl 0818.11024) | none. |
| 24 | P4_S3_b l.1157 | Ichino 2004 | classical regularised Siegel–Weil theorem for unitary groups | VERIFIED | as #11 (*Math. Z.* 247 (2004), 241–277, Zbl 1071.11022) | none. |
| 25 | P4_S5 l.26 | Moeglin, Vignéras, and Waldspurger 1987, ch. 5 | Howe's lemma for unramified unitary dual pairs | VERIFIED | zbMATH Zbl 0642.22002 (LNM 1291, Springer 1987) review: "The proof of Howe's conjecture presented in Chapter V is indeed limited to unramified pairs" | Optional: the book uses Roman `Ch. V` (and `Mœglin`). |
| 26 | P4_S5 l.61 | Rallis 1982 | unramified parameter transfer for local theta correspondence | VERIFIED | zbMATH Zbl 0532.22016: S. Rallis, *Langlands' functoriality and the Weil representation*, *Amer. J. Math.* 104 (1982), 469–515 | none. |
| 27 | P4_S5 l.61 | Kudla 1986 | unramified parameter transfer for local theta correspondence | VERIFIED | zbMATH Zbl 0583.22010: S. S. Kudla, *On the local theta-correspondence*, *Invent. Math.* 83 (1986), 229–255 | none. |
| 28 | P4_S5 l.61 | Moeglin, Vignéras, and Waldspurger 1987, ch. 5 | unramified parameter transfer for local unitary theta correspondence | VERIFIED | as #25 | as #25. |
| 29 | P4_S6_a l.208 | Howe 1989 | Fock joint-multiplicity theorem of Howe duality | VERIFIED | zbMATH Zbl 0716.22006 (*J. Amer. Math. Soc.* 2 (1989), 535–552, *Transcending classical invariant theory*) & Zbl 0674.15021 (*Trans. Amer. Math. Soc.* 313 (1989), 539–570, *Remarks on classical invariant theory*) | none. |
| 30 | P4_S6_a l.208 | Kashiwara--Vergne 1978 | Fock joint-multiplicity theorem of Howe duality | VERIFIED | zbMATH Zbl 0375.22009: M. Kashiwara & M. Vergne, *On the Segal–Shale–Weil representations and harmonic polynomials*, *Invent. Math.* 44 (1978), 1–47 | none. |
| 31 | P4_S6_a l.233 | Howe 1989 | Fock joint-multiplicity and harmonic-degree theorems | VERIFIED | as #29 | none. |
| 32 | P4_S6_a l.233 | Kashiwara--Vergne 1978 (first occurrence) | Fock joint-multiplicity and harmonic-degree theorems | VERIFIED | as #30 | none. |
| 33 | P4_S6_a l.233 | Kashiwara--Vergne 1978 (second occurrence) | Fock harmonic splitting theorem | VERIFIED | as #30 | none. |

## TOTALS

Totals over 33 rows (Part IV):
- **VERIFIED**: 30 (2 rest on a secondary source: #2, #8)
- **PARTLY**: 1 (#13)
- **WRONG**: 0
- **NOT FOUND**: 0
- **N/A**: 2 (#16, #22)

Names used purely as standard terminology with no source named and no bibliographic claim beyond the label are not tabled (e.g., Plücker minors, Stone–von Neumann uniqueness accompanied by `\cref{res:A.5.1}`, Godement–Jacquet unramified zeta integral, Cartan involution, Iwasawa decomposition, Witt index, Satake parameter).

## Unreferenced classical facts stated without citation or proof

Routine analysis/algebra facts invoked inside Part IV proofs with neither an external citation nor a `\cref{res:A.*}` pointer (most are standard undergraduate/first-year graduate tools and are formalized in Mathlib; listed for completeness in the style of `citations_P1.md` Task 4):

| # | File, line | Fact used | Suggested pointer |
|---|---|---|---|
| 1 | P4_S1 l.163 | adelic Poisson summation on $F^{\mathsf n\mathsf d}\subset\mathbb{A}_F^{\mathsf n\mathsf d}$ | `\cref{res:A.3.9}` / `\cref{res:A.5.1}` |
| 2 | P4_S2 l.42, l.44 | generalised tube lemma; dominated convergence; Cauchy's derivative bound on nested discs | `\cref{res:A.1.6}` (standard analysis) |
| 3 | P4_S2 l.70, l.72 | Banach–Steinhaus theorem on $\ell^\infty(\mathbb{N})^*$; Schwarz's lemma; Lindelöf property of $\mathbb{C}$; maximum modulus principle | `\cref{res:A.1.6}` / standard functional & complex analysis |
| 4 | P4_S3_a l.131 | diagonalisation of non-degenerate quadratic forms over $\mathbb{F}_{q_v}$ ($q_v$ odd) | elementary; optional |
| 5 | P4_S3_a l.238; P4_S3_b l.473, l.475, l.477, l.704, l.775, l.1170 | maximum modulus, Morera's theorem, Cauchy integral formula, identity theorem / uniqueness of analytic continuation | `\cref{res:A.1.6}` |
| 6 | P4_S3_b l.392, l.402, l.432, l.592, l.642, l.737, l.750, l.1066, l.1124; P4_S7_d l.116, l.148, l.162, l.313 | Fubini/Tonelli theorems, dominated convergence, uniqueness of analytic continuation | `\cref{res:A.1.6}` |
| 7 | P4_S3_b l.996 | Witt cancellation / Artin–Witt hyperbolic completion for hermitian spaces | elementary linear algebra; optional |
| 8 | P4_S6_a l.118, l.319; P4_S6_b l.41; P4_S7_a l.175; P4_S7_b l.264, l.270, l.272 | Sylvester's law of inertia, Schur's lemma, Frobenius reciprocity, Baire category / Riesz representation theorem | elementary / `\cref{res:A.6.20}` / `\cref{res:A.1.6}` |

Count: 8 grouped items. No substantive mathematical gap found; every non-elementary automorphic/representation-theoretic input in Part IV already carries an explicit `\cref{res:A.*}` pointer (all 187 checked against `label_index.tsv`).

## Corrections made / in one list

1. **Edited `P4_S2.tex` l.40**: removed `; citation from memory; primary text to verify` after `Borel, \emph{Boulder}, 1966` (verified via Zbl 0191.09601 and Wallach p. 82).
2. **Edited `P4_S2.tex` l.62**: removed `; citations from memory; primary texts to verify` after `Langlands 1976; Kudla--Rallis 1988, 1994; Tan 1999; Shimura 1997; Bernstein--Lapid 2019` (all six works verified via zbMATH and arXiv:1911.02342).
3. **Optional polish (not edited)**: `P4_S3_b.tex` l.353 `MacDonald` -> `Macdonald`; `P4_S2.tex` l.62 `Bernstein--Lapid 2019` -> optionally note 2024 JAMS publication; `P4_S3_a.tex` l.59 optionally name 2nd ed. (1997) of Lidl–Niederreiter; `P4_S5.tex` l.26, l.61 optionally `Ch. V` and `Mœglin`.
4. **Before release, confirm against a library copy**: `Weil 1965, § VI` (`P4_S3_a.tex` l.267).

## Could not check (NOT CHECKED)

- The section numbering `§ VI` in A. Weil, *Sur la formule de Siegel dans la théorie des groupes classiques*, *Acta Math.* 113 (1965), 1–87 (Project Euclid returned an Incapsula anti-bot page and was not bypassed).
- The primary text of Lidl–Niederreiter (Theorem 5.15 verified via CUP TOC + secondary source `arXiv:1512.03866`) and Borel's 1966 Boulder article (verified via zbMATH + Wallach's Luminy notes).
