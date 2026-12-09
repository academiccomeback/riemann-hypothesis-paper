# Closure report: P8_S5_f.tex (unit P8.S5.R14) — Pass 2

Closing editor, Pass 2, job `P8_S5_c+2`, 2026-12-01. Ledger remarks before: 1 (`rem:P8.S5.R14.ledger`, items (L1) to (L4)). Ledger remarks after: 0 (`rem:P8.S5.R14.ledger` removed).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| `rem:P8.S5.R14.ledger` | (L1) input `(I2)` of `P8.S4.R31` and infinite-range decay (`L4 (a)`) | (4) real argument | Written as new Lemma `res:P8.S5.R14.L9` before `L4` (`DecS.decay`, `DecS.decay_infinite_range`, `bigCellDerivativeExpansion_of_isDS_of_coefOf`, and full induction of `momL_le`); `L4 (a)` cites `L9`. Dropped. |
| `rem:P8.S5.R14.ledger` | (L2) top-level identity `n O_L(F;gamma) = pi^{2|Pi|} E_varpi(F)(tilde gamma)` (`L5` Step 4(i)) | (4) real argument | Written in full as new Lemma `res:P8.S5.R14.L8` before `L5` (`topLevelBesselHypothesis`, `orbJ_eq`, `quotient_exists`, `orbital_norm_independence`); `L5` Step 4(i) cites `L8`. Dropped. |
| `rem:P8.S5.R14.ledger` | (L3) integrability on cells and non-vanishing on translates (`L6 (a)`) | (4) chain (>1500 cones) | Written as intermediate-statement chain `res:P8.S5.R14.L10` before `L6` (`cell_big`, `cell_small`, `amp_core'`, `side_nz`, `nz_translate`, `k_finite_dense`); `L6` Steps 2 and 3 cite `L10`. Dropped. |
| `rem:P8.S5.R14.ledger` | (L4) existence of tied top place datum (`L5` Step 3) | (4) chain (>1500 cone) | Written as six-step chain `res:P8.S5.R14.L11` before `L5` (`TypeHC.exists_place` and its six component declarations); `L5` Step 3 cites `L11`. Dropped. |

## CHANGED OR ADDED RESULTS

- `res:P8.S5.R14.L8` — added — top-level identity between the orbital norm and the energy ($O_L(F;\gamma)=\pi^{2\abs{\Pi(\gamma)}}\norm{V_\varpi(F)(\tilde\gamma)}^2$).
- `res:P8.S5.R14.L9` — added — infinite-range decay (`DecS.decay_infinite_range`), big-cell derivative expansion `(I2)(a)`, and moment bound `(I2)(b)` (`momL_le`).
- `res:P8.S5.R14.L10` — added — big-cell and small-cell integrability, Schur factorisation on cells (`amp_core'`), and non-vanishing on translates of $K$-finite vectors (`side_nz`).
- `res:P8.S5.R14.L11` — added — six-step construction of a tied top place datum (`TypeHC.exists_place`).
- `res:P8.S5.R14.L4`, `res:P8.S5.R14.L5`, `res:P8.S5.R14.L6` — proofs updated to cite `L8`--`L11` and remove Ledger citations; statements unchanged.

## STILL OPEN

None.

## APPENDIX A REQUESTS

Carried forward from Pass 1:
1. Zuckerman's tensor product theorem for discrete series of $\U(p,q)$ (proposed entry, section A.6). Let $G = \U(J_\epsilon)$, $N = p+q$, $\sigma$ a discrete series of $G$ with Harish-Chandra parameter $\lambda$ (strictly decreasing, $\lambda_a - (N-1)/2 \in \Z$) and signs $\epsilon$, and $F$ an irreducible finite-dimensional representation of $G$ whose weights $\mu$ (counted with multiplicity) have entries in $\{-1, 0, 1\}$, for instance the standard representation $\C^N$ (weights $e_s$), its dual (weights $-e_s$), or an exterior power of $\C^N$ (weights $e_I = \sum_{s \in I} e_s$, multiplicity one). Assume $\abs{\lambda_a - \lambda_b} > 2$ whenever $\epsilon_a \ne \epsilon_b$. Then, on $K$-finite vectors, $\sigma \otimes F$ is isomorphic, as a $(\mathfrak g, K)$-module, to the direct sum over the weights $\mu$ of $F$ for which $\lambda + \mu$ is strictly decreasing of the discrete series with parameter $\lambda + \mu$ and signs $\epsilon$ (the summands for which $\lambda + \mu$ has two equal entries vanish); in particular every product of a $K$-finite coefficient of $\sigma$ with a coefficient of $F$ is a finite sum of $K$-finite coefficients of these discrete series, and conversely. Reference: G. Zuckerman, *Tensor products of finite and infinite dimensional representations of semisimple Lie groups*, Ann. of Math. (2) 106 (1977); D. Vogan, *Representations of Real Reductive Lie Groups* (Birkhäuser, 1981), chapter on translation functors. Formalized as `CompanionTheory.Zuck.zuckT_thrS`, `zuckDualT_thrS`, `zuckerman_gap`.
2. Schur's lemma for invariant forms on smooth vectors (Poulsen). Let $(\sigma, \mathcal H)$, $(\sigma', \mathcal H')$ be irreducible unitary representations of a real reductive group $G$ (here $\U(p,q)$), and $B$ a sesquilinear form on $\mathcal H^\infty \times \mathcal H'^\infty$, $G$-invariant, and continuous for the Sobolev seminorms of `res:A.6.2` (b). If $\sigma = \sigma'$, then $B$ is a scalar multiple of the inner product on $\mathcal H^\infty$; if $B \ne 0$, then $\sigma$ and $\sigma'$ are unitarily equivalent. Reference: N. S. Poulsen, *On $C^\infty$-vectors and intertwining bilinear forms for representations of Lie groups*, J. Funct. Anal. 9 (1972). Formalized as `CompanionTheory.PieriExpansion.poulsen_discrete_series`.
3. Density of $K$-finite vectors among smooth vectors. For an admissible (in particular irreducible unitary) representation $(\sigma, \mathcal H)$ of $G = \U(J_\epsilon)$, the $K_\epsilon$-finite vectors are dense in $\mathcal H^\infty$ for the topology of the Sobolev seminorms of `res:A.6.2` (b). Reference: Harish-Chandra; N. R. Wallach, *Real Reductive Groups I* (Academic Press, 1988), chapters 1 and 3. Proposed as an additional clause of `res:A.6.2` (a).

No new Pass 2 Appendix A requests.

## REQUESTS TO OTHER FILES

Carried forward / updated from Pass 1:
- `reviews/label_index.tsv` (editors): add the new labels `res:P8.S5.R14.L7` (Pass 1) and `res:P8.S5.R14.L8` to `res:P8.S5.R14.L11` (Pass 2, all `lemma`, `P8_S5_f`), as well as `res:P8.S5.R18.L10` (`P8_S5_g`).
- `P8_S5_g.tex`: update the citation of `rem:P8.S5.R14.ledger` (item (L1)) to cite `res:P8.S5.R14.L9` (since `rem:P8.S5.R14.ledger` has been removed).
- `P16_S15.tex` (Appendix D): remove the obsolete row citing `rem:P8.S5.R14.ledger`.
- `P8_S4_g.tex`, `rem:P8.S4.R31.ledger` (L9) and (L5): may cite `res:P8.S5.R14.L7` and `res:P8.S5.R14.L4` (b) (noting forward reference in file order).
- `P15_S6.tex`, `res:A.6.1` (b): clarify multiplicity one of the lowest $K_\epsilon$-type.
- Blueprint (`results_part8.jsonl`) / File order: place `P8.S5.R14` before `P8.S5.R11` (or revise `P8.S5.R11`'s roots).

## EDITORS' ITEMS

- Carried forward from Pass 1: ORDER-CHECK FINDING (`R11` depends on `R14`) and Referee F7 (notation agreement with `P6.S6.R43d` and `P8.S4.R31`) both remain as recorded in Pass 1.
