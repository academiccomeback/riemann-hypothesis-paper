# Closure report: P8_S4_d (closing editor Pass 3, 2026-12-05)

Unit P8.S4.R27 ("The model-place theorem and the built bounds"). Ledger remarks before Pass 3: 3 (`rem:P8.S4.R27.L12.ledger`, `rem:P8.S4.R27.L2.ledger`, `rem:P8.S4.R27.L4.ledger`). Ledger remarks after Pass 3: 0 (all three closed; `rem:P8.S4.R27.L12.ledger` converted to a 1-sentence non-Ledger `[Note]` remark retaining its label because `P8_S4_g.tex:472` references it; `rem:P8.S4.R27.L2.ledger` and `rem:P8.S4.R27.L4.ledger` deleted after confirming 0 references in all other sections). Five new numbered lemmas added (`res:P8.S4.R27.L17`--`res:P8.S4.R27.L21`), all verified against Lean (`250/250` full Lean names in lines 341--810 present in Lean DB). Build `P8_S4_d_close3`: OK, 61 pages (was 43; +18 pages), 0 undefined control sequences, 0 multiply defined labels, 0 missing characters in log, 0 non-ASCII lines, CRLF preserved (968/968), 60 undefined references (all present in `label_index.tsv`), 3 overfull boxes > 10pt (all 3 pre-existing from Pass 2; 0 new).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P8.S4.R27.L12.ledger | Bruhat big-cell Haar integration formula, conjugation invariance, dilation Jacobian, $L^1(G)$ integrability (`P.integration_formula_constant`, `conjugation_invariance_every_setting`, `dilation_jacobian_every_setting`, `matrix_coefficient_integrable_all`) | (4) + (2) | proved in new `res:P8.S4.R27.L17` using Haar uniqueness (`res:A.6.12`(a)) and sharp matrix-coefficient integrability (`res:A.6.15`(c)) |
| rem:P8.S4.R27.L12.ledger | $\Xi$-majorant (`ReciprocityTheory.ChartRestriction.DS.Xi.xiExists`), regularised pairing estimates (1)--(4), and phase-function adjointness (`P.lemma_B_of_components`) | (1) + (4) | cited `res:P8.S4.R31`(A) (proved independently in `P8_S4_g.tex`) and wrote complete proof of `res:P8.S4.R27.L14`(i)--(iii); converted `rem:P8.S4.R27.L12.ledger` to non-Ledger `[Note]` retaining label for `P8_S4_g.tex:472` |
| rem:P8.S4.R27.L2.ledger | (1) normal form of the actual transfer matrix (`P.normal_form_actual`, `theorem_S_ring`, `NFx2.sb_main`/`sc_main`/`sn_main`) | (4) + (1) + (2) | proved in new `res:P8.S4.R27.L18` using Capelli centrality (`res:A.6.7`(a)), spectral decomposition (`res:P8.S4.R21.L21`), and the 5-step algebraic normal form in $\mathrm{Pr}(\mathrm{RadSp})$ |
| rem:P8.S4.R27.L2.ledger | (2) generator gauge transfer (`GC.genTransfer_of_rotK`: `gauge_kappa_holds`, `gTConn_of_rotK`, `second_shift_gauge_holds`) and (3) truncation/section leaves (`GC.gCore_of_genTransfer`) | (4) + (1) + (2) | proved in new `res:P8.S4.R27.L19` using `res:P8.S4.R21.L20`(ii), Weyl branching (`res:A.6.7`(d)), Schur's lemma (`res:A.6.24`(a)), curvature/holonomy/annulus primitive lifting, box-cocycle gauging, and section-move/locality; updated `res:P8.S4.R27.L15` and `res:P8.S4.R27.L2`; deleted `rem:P8.S4.R27.L2.ledger` |
| rem:P8.S4.R27.L4.ledger | (H) Capelli-minor and residue-operator representations (`CutMP.capelli_minors_holds`, `CutMP.residue_operator_holds`) | (4) | proved in new `res:P8.S4.R27.L20` (Toda/Capelli-minor operators and exact $(\mathsf r+\mathsf k)\times(\mathsf r+\mathsf k)$ quantum-minor residue operators `rhatOp`/`rvhatOp` with Cauchy--Binet invariance and three-term unipotent recursion) |
| rem:P8.S4.R27.L4.ledger | (B) scalar multipliers, fibre geometry, type projectors, and geometric raising operators (`JA.bounded_scalar_transfer_holds`, `second_shift_geometry_holds`, `rho_projection_existence`, `kappa_quadratic_bound_holds`, `modular_constancy_holds`, `line_nonvanishing_holds`, `polynomial_radial_holds`, `ssnRep_of_polyS`) | (4) | proved in new `res:P8.S4.R27.L21` (quotient bounds on $\{G_f\ge\varepsilon\}$, cofactor fibre map with $\norm{\omega_W}_H^2=G_f/\mathsf T$, Gram--Schmidt Lagrange projectors, bilinear $\theta$ with modulus constancy, Lie radial polynomiality, phase extraction, and polynomial constancy); updated `res:P8.S4.R27.L16` and `res:P8.S4.R27.L4`; deleted `rem:P8.S4.R27.L4.ledger` |

## CHANGED OR ADDED RESULTS

- `rem:P8.S4.R27.anconv`: changed (added `res:P8.S4.R27.L17` to the list of analytic lemmas fixing $\mathcal D$).
- `res:P8.S4.R27.L17`: added (Bruhat big-cell, rank-one, and unipotent measure formulas; Lean `Formalism.FourierDecayAlt.P.integration_formula_constant`, `conjugation_invariance_every_setting`, `dilation_jacobian_every_setting`, `matrix_coefficient_integrable_all`).
- `res:P8.S4.R27.L14`: changed (statement unchanged; replaced outline with complete proof of (i), (ii)(1)--(4), and (iii) using `res:P8.S4.R27.L17` and `res:P8.S4.R31`(A)).
- `rem:P8.S4.R27.L12.ledger`: changed (converted from `[Ledger]` to 1-sentence non-Ledger `[Note]` remark retaining label for cross-reference from `P8_S4_g.tex:472`).
- `res:P8.S4.R27.L18`: added (normal form of the actual transfer matrix on $\mathrm{RadSp}$; Lean `Formalism.FourierDecayAlt.P.normal_form_actual`, `theorem_S_ring`, `NFx2.sb_main`, `NFx2.sc_main`, `NFx2.sn_main`).
- `res:P8.S4.R27.L19`: added (gauge construction for the generators and truncation to radial families; Lean `Formalism.FourierDecayAlt.P.CutMP.Gauge.GC.genTransfer_of_rotK`, `gauge_kappa_holds`, `gTConn_of_rotK`, `second_shift_gauge_holds`, `gCore_of_genTransfer`).
- `res:P8.S4.R27.L15`: changed (fixed Pass 2 typo $t^{(\mathsf r)}_{11}(Y)\to t^{(\mathsf r)}_{22}(Y)$ in (ii)(a); replaced Ledger citation in (iii) with `res:P8.S4.R27.L19`(iv); updated proofs of (ii) and (iii) to cite `res:P8.S4.R27.L18,res:P8.S4.R27.L19`).
- `res:P8.S4.R27.L2`: changed (statement unchanged; updated proof Steps 1, 2, 4 to cite `res:P8.S4.R27.L18,res:P8.S4.R27.L19,res:P8.S4.R27.L15`; deleted `rem:P8.S4.R27.L2.ledger`).
- `res:P8.S4.R27.L20`: added (Capelli-minor and residue-operator representations for (H); Lean `Formalism.FourierDecayAlt.P.CutMP.capelli_minors_holds`, `residue_operator_holds`).
- `res:P8.S4.R27.L21`: added (scalar multipliers, fibre geometry, type projectors, and geometric raising operators for (B); Lean `Formalism.FourierDecayAlt.P.CutMP.JA.bounded_scalar_transfer_holds`, `second_shift_geometry_holds`, `rho_projection_existence`, `kappa_quadratic_bound_holds`, `ssnRep_of_polyS`).
- `res:P8.S4.R27.L16`: changed (statement unchanged; updated proofs of (i) and (ii) to cite `res:P8.S4.R27.L20,res:P8.S4.R27.L21` and expanded abbreviated `\LeanRef` pointers in (ii)).
- `res:P8.S4.R27.L4`: changed (statement unchanged; updated proof steps (H) and (B) to cite `res:P8.S4.R27.L20,res:P8.S4.R27.L21`; deleted `rem:P8.S4.R27.L4.ledger`).
- `rem:P8.S4.R27.ledger`: changed (updated status remark: all analytic leaves of Part (A) are now proved in `res:P8.S4.R27.L1`--`L21`, using `res:P8.S4.R31`(A)).

## STILL OPEN

none

## APPENDIX A REQUESTS

none (all classical inputs are already present in Appendix A: `res:A.6.12`(a) Haar uniqueness, `res:A.6.15`(c) sharp matrix-coefficient $L^1(G)$ integrability on $\U(p,q)$, `res:A.6.7`(a),(d) Capelli centrality and $\U(\mathsf k)\downarrow\U(\mathsf k-1)$ Weyl branching, `res:A.6.24`(a) Schur's lemma, and `res:A.6.11` elliptic regularity).

## REQUESTS TO OTHER FILES

- `label_index.tsv` (editors): add `res:P8.S4.R27.L17`, `res:P8.S4.R27.L18`, `res:P8.S4.R27.L19`, `res:P8.S4.R27.L20`, `res:P8.S4.R27.L21`.
- `P8_S4_g.tex` (line 472, `rem:P8.S4.R31.ledger` item (L3)): `res:P8.S4.R27.L14` is now completely proved in `P8_S4_d.tex` (using `res:P8.S4.R31`(A)); the note saying it is open in `rem:P8.S4.R27.L12.ledger` can be dropped on the next pass (the label `rem:P8.S4.R27.L12.ledger` is kept on a 1-sentence `[Note]` remark in `P8_S4_d.tex`, so there are 0 dangling references now).
- `P8_S4_c.tex` (`rem:P8.S4.R21.ledger`(1)): `Formalism.FourierDecayAlt.P.normal_form_actual` is now proved in `res:P8.S4.R27.L18` of `P8_S4_d.tex` (if `P8_S4_c.tex` still keeps an item for `normal_form_actual`, it can cite `res:P8.S4.R27.L18` or move the shared lemma as editors prefer).
- `P16_S15.tex`: all 3 former Ledger remarks of `P8_S4_d` (`rem:P8.S4.R27.L12.ledger`, `rem:P8.S4.R27.L2.ledger`, `rem:P8.S4.R27.L4.ledger`) are now closed (`0` open Ledger remarks remain in `P8_S4_d.tex`).

## EDITORS' ITEMS

none (all Pass 1 and Pass 2 editors' items and audit repairs remained preserved).
