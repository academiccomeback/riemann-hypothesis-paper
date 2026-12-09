# Closure report: P8_S4_b (closing editor, Pass 2, job P8_S2_a+2)

Ledger remarks before: 1 (5 items). After: 0 (resolved all 5 items). Build `P8_S4_b_g` (post-referee): OK (`pages=30`), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; 14 undefined references only to other files (`res:P8.S4.R12`, `res:P8.S4.R12.L3`, and `res:P8.S4.R21.L2`, `L3`, `L5`, `L6`, `L19` of `P8_S4_c.tex`).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P8.S4.R16.ledger | (1) adjointness (H5) and `L6`(c) (`P.adjoint_bounded`, `P.theorem_P_adjoint`) | (4) | Added `res:P8.S4.R16.L8` (`\Origin{F}`, normal form $\mathcal N_{d,\ell}$, $\mathfrak B$-boundedness, $\mathcal Z_{\mathsf m}$-adjointness, and quadratic-form adjointness). Rewrote `(H5)` in `L5` and `L6`(c) to apply `L8`. |
| res:P8.S4.R16.ledger | (2) integrability/continuity (H8) and `L6`(c) terms (`P.fourth_identity_dual`, `P.MAx3.PG.term_integrable`) | (4) | Added `res:P8.S4.R16.L9` (`\Origin{F}`, pointwise $\Delta^d|x\Psi|\le C\sum|H_m\Psi|$, cut-off integrability `chi_bound`/`term_integrable`, and (H8) via Lagrange interpolation on $\{0,\dots,\mathsf r+1\}$ and dominated convergence). Rewrote `(H8)` in `L5` and `L6`(c) to apply `L9`. |
| res:P8.S4.R16.ledger | (3) entry bounds and partial-fraction estimate for (H10) (`R.Ctx.let_entry`, `R.Ctx.ss_entry`, `R.core_SS`) | (4) | Added `res:P8.S4.R16.L10` (`\Origin{F}`, `core_SS` via `Side.deriv_bounds` and `g_far`, start-matrix entry bound via `xpoly_up`/`ss_weight`, and letter-matrix entry bound via `let_weight`/`h_ratio`/`multS_bound`). Updated `(H10)` in `L5` to apply `L10`. |
| res:P8.S4.R16.ledger | (4) construction of `B_Y` and `mon_y` in `L6`(a) (`P.factor_exists`) | (4) | Added `res:P8.S4.R16.L11` (`\Origin{F}`, recursive $2\times2$ block triangular construction of $B_{\mathbf y}, B_{\mathbf y}^{-1}$ over $\C\langle\mathfrak b\rangle$, $G^s$-conjugation `factor_id`, and polynomial expansion `monPoly`). Updated `L6`(a) to cite `L11`. |
| res:P8.S4.R16.ledger | (5) integrability of coefficient pairings in `L6`(b) (`MAx3.I1.first_identity_of_form`) | (4) | Written directly in `L6`(b): expand $C_l(y_{N'-1})\cdots C_l(y_0)$, express each coefficient integrand on the $(\mathsf n_0+1)^{N'}$ product box grid via `coeff_of_grid`, and conclude integrability at grid points from `L4`(c), `L8`(c) and `L9`(b) (`intForm`). |

## CHANGED OR ADDED RESULTS

- Added `res:P8.S4.R16.L8` (`\Origin{F}`, lemma: Normal form and adjointness in $\mathcal A_P$).
- Added `res:P8.S4.R16.L9` (`\Origin{F}`, lemma: Pointwise bounds, cut-off integrability and (H8)).
- Added `res:P8.S4.R16.L10` (`\Origin{F}`, lemma: Residue entry bounds and partial-fraction estimate for (H10)).
- Added `res:P8.S4.R16.L11` (`\Origin{F}`, lemma: Recursive factorisation of $\mathcal X_{\mathbf Y}$).
- Proofs updated (statements unchanged): `res:P8.S4.R16.L5` (`(H5), (H8)` and `(H10)`), `res:P8.S4.R16.L6` (`(a)`, `(b)`, `(c)`).
- Removed `res:P8.S4.R16.ledger` completely.

## STILL OPEN

None.

## APPENDIX A REQUESTS

None. (Carried forward from Pass 1: none. Classical facts cited: A. A. Markov's inequality via Borwein--Erd\'elyi GTM 161 Theorem 5.1.8, Cauchy's estimates, Fatou's lemma, dominated convergence, monotone convergence, Fubini's theorem, Cauchy--Schwarz inequality, Lagrange/Vandermonde interpolation.)

## REQUESTS TO OTHER FILES

- `label_index.tsv` (editors): add `res:P8.S4.R16.L8` (P8_S4_b, lemma, Normal form and adjointness in $\mathcal A_P$), `res:P8.S4.R16.L9` (P8_S4_b, lemma, Pointwise bounds, cut-off integrability and (H8)), `res:P8.S4.R16.L10` (P8_S4_b, lemma, Residue entry bounds and partial-fraction estimate for (H10)), `res:P8.S4.R16.L11` (P8_S4_b, lemma, Recursive factorisation of $\mathcal X_{\mathbf Y}$), and remove `res:P8.S4.R16.ledger` (and carry forward Pass 1 request to add `res:P8.S4.R16.L7` and `res:P8.S4.R21.L19`).

## EDITORS' ITEMS

All Pass 1 editors' items were already disposed of; no new editors' items.
