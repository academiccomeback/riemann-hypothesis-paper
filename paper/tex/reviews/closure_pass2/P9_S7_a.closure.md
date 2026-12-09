# Closure report: P9_S7_a (Pass 2, units P9.S7.R01, P9.S7.R02, P9.S7.R06)

File: `paper/tex/sections/P9_S7_a.tex`. Ledger remarks before: 1 (`res:P9.S7.R06.rem`, 2 items); after: 0 (`res:P9.S7.R06.rem` rewritten as an ordinary remark "Inputs of \cref{res:P9.S7.R06}"). Build: `P9_S7_a_close`, 32 pages (was 30), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 8pt); every undefined reference is in other sections.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P9.S7.R06.rem (1) | degree-one flag model of `res:P9.S7.R06.L4` (`SquareStatements.tie_of`, 625 decls: `flag_model_exists_of_given` 410, `base_metric_exists_of_given` 175, `HeightCancellation.stSing` 91) | (4) | written: new lemma `res:P9.S7.R06.L9` (Jacobi block-determinant cancellation for fundamental Hodge lines) before `L4`, and expanded Steps 1--4 of `res:P9.S7.R06.L4` (torsion-adjoined Hodge compactification, twisted generators and left inverses, generic unipotent Pl\"ucker model, Gram comparison and smoothed period charts, Cauchy--Binet uniformisation, and Jacobi cancellation via `L9`) |
| res:P9.S7.R06.rem (2) | adjacent-swap square systems of `res:P9.S7.R06.L5` (`flag_cover_realisation_pullback` 921 decls, `t_c_sqsys` 919, `flag_adjacent_swap_square_system` 495, `t_c_w_sec` 25) | (4) | written: new lemma `res:P9.S7.R06.L10` (incidence log resolutions, $2\times 2$ shear $\log\sin$ chart identity, and rational diagonal sections $g/h$ from left-inverse minors) before `L5`, and expanded `res:P9.S7.R06.L5` with the descent along the flag cover $\mathrm{Cv}\colon M'\to M$ |

Counts: kind (4): 2 (2 items, 0 remaining).

## CHANGED OR ADDED RESULTS

- `res:P9.S7.R06.L9` -- added: Jacobi block-determinant cancellation for fundamental Hodge lines; first Lean root `HeightCancellation.c4` (with `HeightCancellation.C4.pot_eq`, `HeightCancellation.C4.jacobi`, `HeightCancellation.C4.log_mu`, and wrapper `HeightCancellation.stSing`).
- `res:P9.S7.R06.L10` -- added: incidence log resolutions, $\log\sin$ chart identity, and rational diagonal sections for adjacent swaps; first Lean roots `GlobalTheory.T.flag_adjacent_swap_square_system` and `PositivityTheory.Xgp.t_c_w_sec`.
- `res:P9.S7.R06.rem` -- changed (remark, no mathematical statement): Ledger remark replaced by "Inputs of \cref{res:P9.S7.R06}", pointing to `res:P9.S7.R06.L6`--`L10`; label kept.
- No existing numbered statement was changed. Proof texts updated: `res:P9.S7.R06.L4` (Steps 1--4) and `res:P9.S7.R06.L5`.

## STILL OPEN

- None. (0 Ledger remarks remain in `P9_S7_a.tex`.)

## APPENDIX A REQUESTS

(Carried forward from Pass 1:)
- Complex uniformisation and theta functions of polarised abelian varieties (form used in `res:P9.S7.R06.L8`, Step 7; Lean `ReciprocityTheory.ChartRestriction.G.Geo.Tor.ThetaUnifAV`, proved in the archive as `GlobalTheory.T.theta_uniformisation_complex_abelian_varieties`). Statement: let $(A, L)$ be a principally polarised abelian variety of dimension $g$ over $\C$, with $L$ rigidified at the origin. Then there are a lattice $\Lambda$ in $\C^g$, a holomorphic surjective homomorphism $u: \C^g \to A(\C)$ with kernel $\Lambda$, a positive definite hermitian form $H$ on $\C^g$ and a semicharacter $\chi: \Lambda \to \U(1)$ such that: (i) $(H, \chi)$ are the Appell--Humbert data of $L$, compatibly with the rigidification; (ii) $u$ identifies $\C^g$ with the tangent space of $A$ at the origin; (iii) every endomorphism of $A$ lifts to a $\C$-linear endomorphism of $\C^g$; (iv) for every $n \ge 0$, global sections of $L^n$ correspond bijectively to theta functions of type $(nH, \chi^n)$; (v) $E := \im H$ is integer valued on $\Lambda$ and $E: \Lambda \to \Hom(\Lambda, \Z)$ is bijective; (vi) for every $k \ge 1$ and $a, b \in \Lambda$, the Weil pairing of $u(a/k), u(b/k)$ on the $k$-torsion is $\exp(-2\pi i E(a,b)/k)$. References: D. Mumford, Abelian varieties, Chapter I (sections 1--3: complex tori, the Appell--Humbert theorem, theta functions as sections), and the description of the Weil pairing over $\C$ by the Riemann form in the same book; C. Birkenhake and H. Lange, Complex abelian varieties, Chapters 2--3. Present `res:A.9.7`~(d) covers only the period map and the Riemann form; either extend (d) or add a new entry.

## REQUESTS TO OTHER FILES

- `reviews/label_index.tsv`: add the new labels `res:P9.S7.R06.L9` and `res:P9.S7.R06.L10` (file `P9_S7_a`).
- `P16_S13_a.tex`: `res:P9.S7.R06.rem` is no longer a Ledger remark (now "Inputs of \cref{res:P9.S7.R06}").
- `P16_S15.tex`: the Ledger census for Part 9 should count 0 Ledger remarks in `P9_S7_a`.
- `P15_S9.tex` (`res:A.9.7`): see APPENDIX A REQUESTS above.

## EDITORS' ITEMS

- None.
