# Closure report (fourth pass, 9 Dec 2026): P7_S7_g (unit P7.S7.R13, Local Theorem I)

File: `paper/tex/sections/P7_S7_g.tex`. Build `--name P7_S7_g_close4`: OK, 80 pages (64 before this pass), 0 undefined control sequences, 0 multiply defined labels; every `\cref` target is a local label or in `label_index.tsv`; all Lean names on `\Lean` lines and in `\LeanRef` exist in `decls.sqlite`; 0 non-ASCII characters; CRLF line ends kept. Ledger remarks: 1 before (one item naming ten entry points), 1 after (label `res:P7.S7.R13.Ledger` kept). After run 1 the remark had two items naming four entry points (`(Adm9)` and the unused `b9`, `b10`, `b19`); after the follow-up run 2 (report `P7_S7_g.closure.run2.md`) it has one item naming two entry points, the unused `b9` and `b10`. Build after run 2: OK, 92 pages, 0 undefined control sequences, 0 multiply defined labels, all 574 Lean names exist, 0 non-ASCII characters.

## ITEMS

| Ledger label | item or entry point | kind | action |
|---|---|---|---|
| `res:P7.S7.R13.Ledger` | `(Adm11)`/`(Adm20)`: `Formalism.MainNotions.LemmaBAlt.canonical_translate_jet_identity` (dom 4) | (4) + (1) | Written: new `res:P7.S7.R13.L38` (column heights along Pieri paths, support/vanishing of the truncated recursion, plane--tangent splitting `plTanCol = SgW`, order bound) and `res:P7.S7.R13.L39`(b); the lifted order and congruence are `res:P7.S7.R40.L43` (P7_S7_e), whose hypotheses are L38 (a),(c),(d). Removed from the Ledger. |
| `res:P7.S7.R13.Ledger` | `(Adm8)`: `Formalism.MainNotions.LemmaBAlt.lemma_B2` (dom 9) | (4) | Written: `res:P7.S7.R13.L39`(a). Removed from the Ledger. |
| `res:P7.S7.R13.Ledger` | `(Adm15)`: `Formalism.MainNotions.G.ColumnFamilies.Top.a2` via `Formalism.InvariantFactorPaths.GelfandTsetlinBases.Top.psiPath_basis` (dom 20, ~760 declarations) | (4) + (2) | Written as a chain: `res:P7.S7.R13.L40`, `res:P7.S7.R13.L41`, `res:P7.S7.R13.L42`; classical inputs (Jacobi's complementary minors; standard bitableaux) cited and pointed to their from-scratch Lean proofs. Removed from the Ledger; `a2` upgraded from `\texttt` to `\LeanRef` in `L30`. |
| `res:P7.S7.R13.Ledger` | `(Adm5)`: `Formalism.MainNotions.LemmaBAlt.automorphicSideConclusion_of_pathBasis` (dom 55) | (4) | Written: `res:P7.S7.R13.L40`(d), `res:P7.S7.R13.L43`. Removed from the Ledger. |
| `res:P7.S7.R13.Ledger` | `Formalism.MainNotions.G.ColumnFamilies.Top.b15` / `admissible_lowerSet_span` (dom 5), `lower_set_types_span` (dom 12), gateway `admissible_word_basis` (dom 121) | (4) | Written: `res:P7.S7.R13.L44`, `res:P7.S7.R13.L45`; discharges the hypothesis of `res:P7.S7.R13.L37`(d); "modulo `b15`" removed from the proof of `L31`. Removed from the Ledger. |
| `res:P7.S7.R13.Ledger` | `(Adm6)`: `Formalism.MainNotions.G.ColumnFamilies.splitting_third_part_holds` (dom 110) | (4) | Written: `res:P7.S7.R13.L46` (including `word_valuation_bounds`, dom 67). Removed from the Ledger. |
| `res:P7.S7.R13.Ledger` | `(Adm9)`: `Formalism.MainNotions.LemmaBAlt.nested_sets_lemma_of_admitted` (dom 49) with `adm_fourteen` (dom 36) and `admissible_externalProduct` (dom 99) | (5) | Still open; kept as Ledger item (L1), rewritten (its lower-set input is now L44 (b), its `lemma_B2` input L39 (a)). |
| `res:P7.S7.R13.Ledger` | `Top.b9` (dom 70), `Top.b10` (dom 132), `Top.b19` (dom 59) | (5) | Still open; kept as Ledger item (L2); they belong to the statement of `L31` but are not used in the proofs of `L23` and `R13`. |
| `res:P7.S7.R13.Ledger` | (run 2) `(Adm9)`: `Formalism.MainNotions.G.ColumnFamilies.adm_fourteen` (dom 36) | (4) + (2) | Written: `res:P7.S7.R13.L47`(a), `res:P7.S7.R13.L48`(a)--(c), `res:P7.S7.R13.L49`. Removed from the Ledger. |
| `res:P7.S7.R13.Ledger` | (run 2) `(Adm9)`: `Formalism.MainNotions.LemmaBAlt.nested_sets_lemma_of_admitted` (dom 49) | (4) | Written: `res:P7.S7.R13.L51`, `res:P7.S7.R13.L52`. Removed from the Ledger. |
| `res:P7.S7.R13.Ledger` | (run 2) `(Adm9)`: `Formalism.MainNotions.G.ColumnFamilies.admissible_externalProduct` (dom 99) | (4) + (2) | Written: `res:P7.S7.R13.L47`(b), `res:P7.S7.R13.L48`(c),(d), `res:P7.S7.R13.L50`. Removed from the Ledger; `L30`(a) cites `L52`. |
| `res:P7.S7.R13.Ledger` | (run 2) `Formalism.MainNotions.G.ColumnFamilies.Top.b19` (dom 59) | (4) + (2) | Written: `res:P7.S7.R13.L53`. Removed from the Ledger; `L31` updated. |
| `res:P7.S7.R13.Ledger` | (run 2) `Top.b9` (dom 70), `Top.b10` (dom 132) | (5) | Still open; kept as the single Ledger item (L1); unused by `L23` and `R13`. |

## CHANGED OR ADDED RESULTS

- `res:P7.S7.R13.L38` added: column heights along Pieri paths, support and vanishing of the truncated column recursion, plane--tangent splitting, order bound.
- `res:P7.S7.R13.L39` added: (Adm8) and (Adm11)/(Adm20) of `res:P7.S7.R40.D1` hold ((Adm8) over every commutative ring).
- `res:P7.S7.R13.L40` added: torus weights and degrees of path polynomials, dominance of index weights, translates and brackets, highest-weight property of canonical path polynomials.
- `res:P7.S7.R13.L41` added: Jacobi's complementary minors, independence of standard bitableaux, independence of brackets, leading terms and independence of canonical path polynomials.
- `res:P7.S7.R13.L42` added: path basis over every field and every commutative ring, count of standard pairs; (Adm15).
- `res:P7.S7.R13.L43` added: (Adm5).
- `res:P7.S7.R13.L44` added: first-letter lower sets (any field; characteristic 0 isotypic form).
- `res:P7.S7.R13.L45` added: saturated lower-set spans (both conjuncts of the formal `SaturatedLowerSetSpan`), discharging the hypothesis of `res:P7.S7.R13.L37`(d).
- `res:P7.S7.R13.L46` added: (Adm6) over every integral domain and field, with the valuation bounds of path polynomials.
- `res:P7.S7.R13.L30`: statement unchanged; proof of (a) rewritten to cite L39, L42, L43, L46 (only (Adm9) left to the Ledger).
- `res:P7.S7.R13.L31`: statement unchanged; proof updated ((A8) now via L37 (d) and L45 (a)).
- `res:P7.S7.R13.Ledger`: rewritten (two items, four entry points).
- (run 2) `res:P7.S7.R13.L47` added: commuting decompositions with an adapted basis (dimension of joint components; joint lower-set spans).
- (run 2) `res:P7.S7.R13.L48` added: isotypic decompositions of polynomial gl_m-actions on blocks of columns (decomposition, dominance, multidegree, commutation, evaluation criterion).
- (run 2) `res:P7.S7.R13.L49` added: joint isotypic components along paths (formal `JointComponentsPaths`).
- (run 2) `res:P7.S7.R13.L50` added: paired path polynomials (formal `PairedPathIndependence`).
- (run 2) `res:P7.S7.R13.L51` added: degrees and paths of joint types.
- (run 2) `res:P7.S7.R13.L52` added: condition (Adm9) holds.
- (run 2) `res:P7.S7.R13.L53` added: biduality of the lattice generated by a highest weight vector (formal `WeylDualityLattice`, `Top.b19`).
- (run 2) `res:P7.S7.R13.L31` changed: statement says two (not three) auxiliary sub-clauses are not unfolded, the third being `L53`.
- (run 2) `res:P7.S7.R13.L30`: statement unchanged; proof of (a) cites `L52` for (Adm9).
- (run 2) `res:P7.S7.R13.Ledger`: rewritten (one item, two entry points).

## STILL OPEN

(State after run 2; the run-1 entries for `(Adm9)` and `b19` are closed.)

- `res:P7.S7.R13.Ledger` (L1): two auxiliary formal-package clauses in the statement of `res:P7.S7.R13.L31` (hence asserted by `res:P7.S7.R13.L24`), unused in the proofs of `res:P7.S7.R13.L23` and `res:P7.S7.R13`: `Formalism.MainNotions.G.ColumnFamilies.Top.b9` (`global_sections_schur`, dom 70) and `Formalism.MainNotions.G.ColumnFamilies.Top.b10` (`bracket_polynomial_span`, dom 132).

## INHERITED

None.

## APPENDIX A REQUESTS

1. **Jacobi's theorem on complementary minors of the inverse matrix.** Let $L$ be a commutative ring, $n\ge1$, $g\in\GL_n(L)$, and $A,A'\subseteq\{0,\dots,n-1\}$ with $\abs A=\abs{A'}$; write $[M]_{A,A'}$ for the minor of $M$ with rows $A$ and columns $A'$ (in increasing order) and $A^{\mathrm c}$ for the complement. Then $\det(g)\,[(g^{-1})^{\mathsf T}]_{A,A'}=(-1)^{\sum_{a\in A}a+\sum_{a'\in A'}a'}\,[g]_{A^{\mathrm c},A'^{\mathrm c}}$. Reference: F. R. Gantmacher, *The Theory of Matrices*, vol. 1, ch. I (formulas for the minors of the inverse matrix). Used in `res:P7.S7.R13.L41`(a); proved from scratch in the formalization (`Formalism.InvariantFactorPaths.GelfandTsetlinBases.JacobiMinor_proof'`).
2. **Linear independence of semistandard bideterminants with initial row sets.** Let $k$ be a field, $n,C\in\N$, and $\mathbf g=(g_{ab})_{a,b<n}$ a matrix of indeterminates. For subsets $T_0,\dots,T_{C-1}$ of $\{0,\dots,n-1\}$ write $T_t[a]$ for the $a$-th smallest element of $T_t$ ($:=n$ if $a\ge\abs{T_t}$) and call $(T_t)$ semistandard if $T_t[a]\le T_{t+1}[a]$ for all $t+1<C$ and $a<\abs{T_{t+1}}$. Then the products $\prod_{t<C}\det(g_{a,T_t[a']})_{a,a'<\abs{T_t}}$ over the semistandard families are $k$-linearly independent; more precisely each has, in the lexicographic order of exponent arrays with the variables ordered row by row, the leading monomial $\prod_t\prod_{a<\abs{T_t}}g_{a,T_t[a]}$ with coefficient $1$, and this monomial determines the semistandard family. Reference: P. Doubilet, G.-C. Rota, J. Stein, "On the foundations of combinatorial theory IX: Combinatorial methods in invariant theory", Stud. Appl. Math. 53 (1974) (standard basis theorem); C. De Concini, D. Eisenbud, C. Procesi, "Young diagrams and determinantal varieties", Invent. Math. 56 (1980). Could be added as a clause of `res:A.8.5`(i). Used in `res:P7.S7.R13.L41`(b); proved from scratch in the formalization (`Formalism.InvariantFactorPaths.GelfandTsetlinBases.path_basis_lemma`).

## REQUESTS TO OTHER FILES

- `paper/tex/reviews/label_index.tsv`: register the nine new labels `res:P7.S7.R13.L38`--`res:P7.S7.R13.L46` (all lemmas, file key `P7_S7_g`).
- Global generated inventories (`P16_S13_c.tex`, `P16_S15.tex`): refresh the Ledger summary for `res:P7.S7.R13.Ledger` (now two items: (Adm9), and the unused `b9`, `b10`, `b19`).
- `P14_S3_a.tex`, `P14_S3_b.tex` cite `res:P7.S7.R13.Ledger`; the label is kept, no dangling reference.
- (run 2) `paper/tex/reviews/label_index.tsv`: also register `res:P7.S7.R13.L47`--`res:P7.S7.R13.L53` (lemmas, file key `P7_S7_g`).
- (run 2) Global inventories (`P16_S13_c.tex`, `P16_S15.tex`): the Ledger of `res:P7.S7.R13` is now one item (the unused `b9`, `b10`); (Adm9) is proved in `res:P7.S7.R13.L52`.
- (run 2) `P7_S7_f.tex`: results assuming (Adm9) may cite `res:P7.S7.R13.L52` where a status sentence calls it open.

## EDITORS' ITEMS

None (no earlier text was found wrong against the Lean in the parts touched).
