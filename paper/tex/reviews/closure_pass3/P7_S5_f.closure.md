# Closure report (Pass 2): P7_S5_f (unit P7.S5.R20)

File: `paper/tex/sections/P7_S5_f.tex`. Build `P7_S5_f_close`: OK, 25 pages (18 before), 0 undefined control sequences, 0 multiply defined labels, 1 overfull box > 10pt (max 18pt); all `\cref` targets are in the file or in `reviews/label_index.tsv`. Ledger remarks: 1 before, 0 after.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| `res:P7.S5.R20.L1.ledger` | (4) curve dictionary `(CD)` | 4 (with Pass-1 `(2)`/`(3)` helpers) | written: new lemma `res:P7.S5.R20.L6`, proving `(CD)` from `(CM2)` (`res:P7.S2.R04`), `res:P7.S2.R09`, `res:P7.S2.R10`~(a), `res:P7.S5.R05`~(i),(vii), `res:A.4.5`, `res:A.8.4`~(ii) |
| `res:P7.S5.R20.L1.ledger` | (5), `(I-c)` algebraicity | 4 / 1 | written: new lemma `res:P7.S5.R20.L7`, deriving `(I-c)`~(i),(ii) from `res:P6.S2.R06b`~(i),(ii), `res:P6.S2.R03.rem`, `res:P6.S2.R08`~(iii), `res:A.8.4`~(ii), and `PI.GalTorsConj.W.wp_isAlgebraic` |
| `res:P7.S5.R20.L1.ledger` | (5), `(I-b)` change of basis | 4 | written: new lemma `res:P7.S5.R20.L8`, proving local unit substitution and frame/basis invariance under `(CM2)` via `res:P7.S5.R20.L6` and `res:P7.S5.R11.L10` |
| `res:P7.S5.R20.L1.ledger` | (5), `(I-a)` one copy | 4 | written: new lemma `res:P7.S5.R20.L9`, proving one-copy log-integrality via `local_orthonormal_basis`, fourfold Hermitian frame (`hermFrame_holds`), inert formal-coordinate integrality (`factors`), and fourth-root extraction under `(CM2)` |
| `res:P7.S5.R20.L1.ledger` | (5), `(I-d)` unitary covariance | 4 (chain of 6 links) | written: new lemma `res:P7.S5.R20.L10`, giving the full 6-step chain from `local_cartan_pair`, `square_pair_local`, `square_pair_glue`, `(SqP)`/`(Tr0L)`/`(Tr0R)` (`tripleMu_eq_one`), `(J1)`/`(J2)` (`split_host`, `const_copies`, `gaussRow_of`), to `B.EqP` |

## CHANGED OR ADDED RESULTS

- `res:P7.S5.R20.L6` added: Curve dictionary `(CD)` proved under `(CM2)` (\cref{res:P7.S2.R04}).
- `res:P7.S5.R20.L7` added: Algebraicity statement `(I-c)` of \cref{res:P7.S5.R20.L5}.
- `res:P7.S5.R20.L8` added: Frame and basis invariance `(I-b)` of \cref{res:P7.S5.R20.L5} under `(CM2)`.
- `res:P7.S5.R20.L9` added: One-copy log-integrality `(I-a)` of \cref{res:P7.S5.R20.L5} under `(CM2)`.
- `res:P7.S5.R20.L10` added: Unitary covariance `(I-d)` of \cref{res:P7.S5.R20.L5} (via the 6-step chain for `eulerProduct_eq_of_curve_ideal`).

Unchanged statements: `res:P7.S5.R20.D1`, `res:P7.S5.R20.L5`, `res:P7.S5.R20.L1`, `res:P7.S5.R20.L4`, `res:P7.S5.R20.L2`, `res:P7.S5.R20.L3`, `res:P7.S5.R20`.
Proofs changed: `res:P7.S5.R20.L1` (items (4) and (5) now cite `L6` and `L5` + `L7`--`L10`), `res:P7.S5.R20` (first sentence now cites `L5`--`L10`).
Removed: `res:P7.S5.R20.L1.ledger` (all items resolved).

## STILL OPEN

None (0 Ledger remarks remain in `P7_S5_f.tex`). Note that `res:P7.S5.R20.L7` uses properties ($\Theta 1$) and ($\Theta 2$) of \cref{res:P6.S2.R03.rem} (corresponding to item `(I)` of `res:P6.S2.R08.ledger` in `P6_S2.tex`), which is already stated as a theorem in `P6_S2.tex` and imported via item (2) of `res:P7.S5.R20.L1`.

## APPENDIX A REQUESTS

Carried forward from Pass 1:
1. Lagrange's four-square theorem: every integer $n \ge 0$ is a sum $a^2 + b^2 + c^2 + d^2$ of four squares of integers. Reference: G. H. Hardy and E. M. Wright, *An Introduction to the Theory of Numbers*, Chapter XX. Used in `res:P7.S5.R20.L5`, Step 7 (Lean: Mathlib `Nat.sum_four_squares`, called in `Formalism.L2.KerInert.MMOnb.globONB_of`).
2. Local uniqueness of unimodular hermitian lattices at unramified places: let $E$ be a totally complex number field with an involution induced by complex conjugation at every complex embedding, and such that for every maximal ideal $P$ of $\cO_E$ there is $\theta \in \cO_E$ with $\theta - \bar\theta \notin P$; let $n \ge 0$ and let $N \subseteq E^n$ be a finitely generated $\cO_E$-submodule spanning $E^n$ which is unimodular for $\sum \bar x_i y_i$; then for every maximal ideal $P$ there is an isometry $g$ of the standard form with $g(\cO_E^n)$ and $N$ having the same localisation at $P$. Reference: R. Jacobowitz, Hermitian forms over local fields, *American Journal of Mathematics* 84 (1962). Proved from scratch in Lean (`unimodular_genus_unique`, 29 declarations); used in `res:P7.S5.R20.L5`, Step 2 and `res:P7.S5.R20.L10`, Step 2.

No additional Appendix A entries are required in Pass 2 (`res:A.4.4`, `res:A.4.5`, `res:A.8.4` already exist in Appendix A and are cited directly).

## REQUESTS TO OTHER FILES

- `P7_S5_e.tex` (lines 401, 455) and `P16_S15.tex` (line 110): update/remove citations to `res:P7.S5.R20.L1.ledger`, which is now resolved and removed; cite `res:P7.S5.R20.L6`, `res:P7.S5.R20.L5`, and `res:P7.S5.R20.L7`--`res:P7.S5.R20.L10` instead.
- `P7_S2` (`res:P7.S2.R10`), `P7_S5_c` (`res:P7.S5.R11.P1`), `P7_S5_e` (`res:P7.S5.R19`), `P6_S2` (`res:P6.S2.R03.rem`): pass-1 coordination notes on shared statements (`(CD)`, `(Int)`, `(CE)`, `(I-d)`/`eq22`) remain unchanged from `reviews/closure_pass1/P7_S5_f.closure.md`.

## EDITORS' ITEMS

- Pass 1 editors' items checked and unchanged (`P14` definitions already resolved; no references to other files' Ledger remarks; existing unit statements unchanged).
- Page count: +7 pages over pre-closure Pass-2 baseline (25 pages vs 18 before; +3 pages used in `P7_S5_c`, total +10 added pages so far across the assignment).
