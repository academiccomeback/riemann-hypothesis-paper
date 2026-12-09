# Closure report: P8_S4_d (closing editor Pass 2, job P8_S4_d+1, 2026-12-01)

Unit P8.S4.R27 ("The model-place theorem and the built bounds"). Ledger remarks before Pass 2: 4 (`rem:P8.S4.R27.L12.ledger`, `rem:P8.S4.R27.L2.ledger`, `rem:P8.S4.R27.L4.ledger`, `rem:P8.S4.R27.ledger`). Ledger remarks after Pass 2: 3 (`rem:P8.S4.R27.L12.ledger`, `rem:P8.S4.R27.L2.ledger`, `rem:P8.S4.R27.L4.ledger`, each narrowed; `rem:P8.S4.R27.ledger` retitled as non-Ledger status remark keeping its label). Four new numbered lemmas added (`res:P8.S4.R27.L13`--`res:P8.S4.R27.L16`). Build `P8_S4_d_close`: OK, 42 pages (was 33), 0 undefined control sequences, 0 multiply defined labels, 41 undefined references (all to labels of other sections), 3 overfull boxes > 10pt (max 102pt).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P8.S4.R27.ledger | letter operators, slices, orbital vectors of the Gram kernel (`D.vLet`, `D.uwG`, `D.sliceAt`, `D.vecV`, `D.orbJ`) | (4) | unfolded and written out in `rem:P8.S4.R27.D4.RR` |
| rem:P8.S4.R27.ledger | top lift, type projectors, top kernel, class $\mathcal D^+$ (`Top.TopLift`, `KB.IsTopLift2`, `Top.TypeProj`, `Top.topOf`, `KB.InDDplus2`) | (4) | unfolded and written out in `res:P8.S4.R27.D7`(a)--(b); `rem:P8.S4.R27.ledger` retitled as non-Ledger status remark |
| rem:P8.S4.R27.L12.ledger | (c) formal adjoint of $sC(Y)$ (`P.hermitian_haar_invariance` / `qnHermHaar`, `ER.capacity_adjoint_from_integral`) | (4) | completely proved via new `res:P8.S4.R27.L13` and Step 4 of `res:P8.S4.R27.L12` |
| rem:P8.S4.R27.L12.ledger | (a), (b), (d) Bessel pairing and unfolding identity (`B2.LemmaBAny`, `P.b_any_of_xi`, `P.lemma_B_of_components`) | (4) chain + (5) leaves | unfolding identity added as `res:P8.S4.R27.L12`(d) (defining $\beta_\infty$ in `rem:P8.S4.R27.anconv`); intermediate chain written in `res:P8.S4.R27.L14`; assembly and polynomial-coefficient adjointness proved in Steps 1--3 of `res:P8.S4.R27.L12`; measure-theoretic and regularised-pairing leaves kept in narrowed `rem:P8.S4.R27.L12.ledger` |
| rem:P8.S4.R27.L2.ledger | rotation statement (`GC.rotation_K_invariance_holds`) | (4) | completely proved as `res:P8.S4.R27.L15`(i) |
| rem:P8.S4.R27.L2.ledger | (4) descent and transport of coordinate vectors (`gauge_transition_chain_holds`, `gauge_vector_transition_holds`, `gauge_conj_vector_transition`) | (4) | completely proved as `res:P8.S4.R27.L15`(iii) and Step 4 of `res:P8.S4.R27.L2`; removed from Ledger |
| rem:P8.S4.R27.L2.ledger | (1) normal form, (2) frame modifications (b), (c), (3) truncation | (4) chain + (5) leaves | intermediate chains written in `res:P8.S4.R27.L15`(ii)--(iii) and `gCore_of_genTransfer` assembly proved; deep leaves kept in narrowed `rem:P8.S4.R27.L2.ledger` |
| rem:P8.S4.R27.L4.ledger | (S) star/group adjoints and (A) assembly (`star_operator_transfer_holds`, `group_adjoint_transfer_holds`, `local_class_transfer_holds`, `jAdjTrQQ_of_three`) | (4) | completely proved in `res:P8.S4.R27.L16`(iii) and `res:P8.S4.R27.L4`; removed from Ledger |
| rem:P8.S4.R27.L4.ledger | (H) hat operators and (B) bounded operators | (4) chain + (5) leaves | algebraic splitting, node choice, Lagrange interpolation in (H) and chain bound / case assembly in (B) proved in `res:P8.S4.R27.L16`(i)--(ii); narrowed to `capelli_minors_holds`, `residue_operator_holds`, and the radial fibre leaves in `rem:P8.S4.R27.L4.ledger` |

## CHANGED OR ADDED RESULTS

- `rem:P8.S4.R27.D4.RR`: changed (unfolded letter operators $v^{\rm let}_j$, $U_e(w)$, slices $\mathrm{slice}_p$, and orbital vectors $V(p)$).
- `rem:P8.S4.R27.anconv`: changed (added definitions of $\lambda_z$, $\kappa_{\rm dil}$, $a_{\rm dil}$, $\Phi_{\mathcal D}$, $R_{\mathcal D}$, $\beta_{\infty,\tau}$, $\beta_\infty$).
- `res:P8.S4.R27.L13`: added (hermitian symmetry of $C(Y)$ for Haar measure; Lean `P.hermitian_haar_invariance`, `qnHermHaar`, `PI.QnHermHaar.hermitian_algebra_generation`, `elementary_generator_adjoint`, `glue_holds_var`).
- `res:P8.S4.R27.L14`: added (intermediate steps for the Bessel pairing: Haar integration formula scaling $c_{\mathcal D}>0$, conjugation/dilation/integrability, regularised pairing properties (1)--(4), and phase-function adjointness; Lean `P.normalisation_unique_every_setting`, `P.lemma_B_of_components`, etc.).
- `res:P8.S4.R27.L12`: changed (added $c_{\mathcal D}>0$ satisfying the big-cell Haar integration formula and part (d) $\beta_{\mathcal D}(F,F')=c_{\mathcal D}\beta_\infty(F,F')$ for $F,F'\in C^A_5$; rewrote proof to prove (c) from `L13` and assemble (a), (b), (d) from `L14`).
- `rem:P8.S4.R27.L12.ledger`: changed (narrowed; part (c) and assemblies removed).
- `res:P8.S4.R27.L15`: added (rotation invariance `GTRRotK`, normal-form and generator chain, and coordinate-vector descent and truncation assembly; Lean `GC.rotation_K_invariance_holds`, `Gauge.gauge_transition_chain_holds`, `Gauge.gauge_vector_transition_holds`, `Gauge.gauge_conj_vector_transition`, `GC.gCore_of_genTransfer`).
- `res:P8.S4.R27.L2`: changed (proof updated to cite `res:P8.S4.R27.L15`).
- `rem:P8.S4.R27.L2.ledger`: changed (narrowed; rotation statement and item (4) removed).
- `res:P8.S4.R27.L16`: added (transfer of hat operators, bounded operators, and adjoints; Lean `jDHatOpQQ_of_opA_opR_residue_splitting`, `JA.jABddOpQQ_of_bddLeaves`, `JA.star_operator_transfer_holds`, `JA.group_adjoint_transfer_holds`, `JA.local_class_transfer_holds`, `JA.jAdjTrQQ_of_open`, `JA.quadratic_assembly_holds`).
- `res:P8.S4.R27.L4`: changed (proof updated to cite `res:P8.S4.R27.L16`, completing (S) and (A)).
- `rem:P8.S4.R27.L4.ledger`: changed (narrowed; (S) and (A) and the algebraic parts of (H) and (B) removed).
- `res:P8.S4.R27.D7`: changed (unfolded `TopLift`, `IsTopLift2`, `TypeProj`, `topOf`, and `InDDplus2` in (a)--(b)).
- `rem:P8.S4.R27.ledger`: changed (retitled "Status of the statement and proof"; statement ledger removed, no longer a Ledger remark).

## STILL OPEN

- `rem:P8.S4.R27.L12.ledger`: analytic proofs of `res:P8.S4.R27.L14` (the Bruhat big-cell Haar integration formula, conjugation invariance, dilation Jacobian and $L^1(G)$ integrability in `P.b_any_of_xi`, transitive cone about 3460 including ~2030 for `xiExists` = `res:P8.S4.R31`(A); and regularised pairing estimates and phase-function adjointness in `P.lemma_B_of_components`, cone about 1000).
- `rem:P8.S4.R27.L2.ledger`: (1) `P.normal_form_actual` (about 430 dominated declarations, transitive cone ~3700); (2) `GC.genTransfer_of_rotK` (1021 dominated, transitive cone ~5760), specifically `gauge_kappa_holds`, `gTConn_of_rotK` (433), `second_shift_gauge_holds` (552); (3) truncation/section leaves feeding into `GC.gauge_construction_of_truncation` (`gauge_section_exists`, `section_move_holds`, `family_locality_holds`, `model_locality_holds`, `radial_space_smoothness`, `raw_gauge_smoothness_holds`, `quadratic_local_family_holds`, `assumption_on_sections_holds`).
- `rem:P8.S4.R27.L4.ledger`: in (H), `capelli_minors_holds` (8 dominated) and `residue_operator_holds` (31 dominated; transitive cone of `hat_quadratic_operator_holds` ~3230); in (B), radial fibre representation leaves `JA.SSn.Rep.Core.TC.PR.polynomial_radial_holds` (489), `JA.rho_projection_existence` (66), `modular_constancy_holds` (76), `second_shift_geometry_holds` (245), `bounded_scalar_transfer_holds`, `kappa_quadratic_bound_holds`.

## APPENDIX A REQUESTS

None (carried forward from Pass 1: `res:A.6.11` covers elliptic regularity; `res:A.6.7`(a) covers centrality of Capelli determinants).

## REQUESTS TO OTHER FILES

- `label_index.tsv` (editors): add `res:P8.S4.R27.L13`, `res:P8.S4.R27.L14`, `res:P8.S4.R27.L15`, `res:P8.S4.R27.L16`.
- `P8_S4_g.tex`, `rem:P8.S4.R31.ledger` item (L5): the unfolding identity $\beta_{\mathcal D}(F,F')=c_{\mathcal D}\beta_\infty(F,F')$ requested by `P8_S4_g.closure.md` is now stated as `res:P8.S4.R27.L12`(d) (with $c_{\mathcal D}>0$ and $\beta_\infty$ defined in `rem:P8.S4.R27.anconv`); `P8_S4_g.tex` can cite `res:P8.S4.R27.L12`(d) directly.
- `P16_S15.tex`: `rem:P8.S4.R27.ledger` is no longer a Ledger remark (its label is preserved on a status remark; open items live in `rem:P8.S4.R27.L2.ledger`, `rem:P8.S4.R27.L4.ledger`, `rem:P8.S4.R27.L12.ledger`).
- Carried forward from Pass 1: `P8_S4_f.tex` `res:P8.S4.R07.L6` (part (B) cites it); `P8_S4_c.tex` `res:P8.S4.R21.ledger`(1) (`normal_form_actual` shared with `L2` Step 1).

## EDITORS' ITEMS

- All Pass 1 editors' items remained applied/dismissed as recorded in `closure_pass1/P8_S4_d.closure.md`.
- `P8_S4_g.closure.md` request on `res:P8.S4.R27.L12`: applied (`res:P8.S4.R27.L12`(d) added).
