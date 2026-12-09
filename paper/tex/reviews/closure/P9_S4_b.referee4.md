# Referee 4 report: P9_S4_b (referee 1 of 2, 9 Dec 2026)

Scope: the 19 results added by the third pass (R11.L10--L18, R12.L10--L17, R09.L6, R09.L7). Statements were audited blind (first root by `rhq.py sig`, then `src` on every structure the statement uses), proofs against the Lean proof bodies. Build `P9_S4_b_ref4`: OK, 80 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; 17 distinct undefined references, all in `label_index.tsv`. Evidence: section "REFEREE 4" of `sections/P9_S4_b.evidence.md`; scratch: `build/scratch_referee4_P9_S4_b/` (pre-edit copy `P9_S4_b.before_ref4.tex`, edit script `apply_edits.py`).

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P9.S4.R11.L10 | GlobalTheory.T.thetaKeyFormula_normalCover_rational_thetaConstants | EXACT | none (ThMap/HasTh/ThList/ThG/RatModel/hodge unfolded; the preamble paragraph renders them) | none |
| res:P9.S4.R11.L11 | GlobalTheory.T.thetaTerm_coefficient_sq_eq_monomial_subfield | DEVIATION | "system of level-N theta Fourier terms" (IsThetaTerms), "unit-rescaled period trivialisations factoring tau" (UChart.Gens/TauIn) and "descends over W_0" (UChart.FromBase) defined nowhere | definitions (iv), (v) of the new terminology paragraph |
| res:P9.S4.R11.L12 | GlobalTheory.T.abelianPart_descends_of_thetaTerms_ratios | DEVIATION | theta Fourier terms undefined; otherwise DescAt rendered field by field | definition (v) |
| res:P9.S4.R11.L13 | GlobalTheory.T.mumford_family_from_regular_base_coordinates | DEVIATION | "unitary semi-abelian triple" (SAB), "PEL uniformisation" (PELUnif), "monomial periods" (IsMonomial) undefined | definitions (i)--(iii) |
| res:P9.S4.R11.L14 | GlobalTheory.T.classified_on_open_of_specialises_to_classified | DEVIATION | PEL-uniformised unitary semi-abelian triple undefined | definitions (i)--(ii) |
| res:P9.S4.R11.L15 | GlobalTheory.T.canonical_data_rigid_along_stratum | EXACT | none (MonoFam + Canon match the paragraph; IsRigid matches R11 (v)) | none |
| res:P9.S4.R11.L16 | GlobalTheory.Desc.ampleDiv_closure_on_chart | EXACT | "relatively ample" vs AmpleDiv: equivalent over the affine base | none |
| res:P9.S4.R11.L17 | GlobalTheory.T.nonempty_descentSeparatedEmbedding | EXACT | none (Desc.Setup, Common, Emb unfolded field by field) | none |
| res:P9.S4.R11.L18 | GlobalTheory.T.exists_localGroup_range_union_closedFibres | EXACT | minor: letter E also the CM field; "separated embedding" not tied to L17 | E renamed calligraphic, tied to the conclusion of L17 (minor) |
| res:P9.S4.R12.L10 | GlobalTheory.T.exists_weightZeroCocycle_eq_logDerivative_comb_add_coboundary | EXACT | none (Ray unfolded) | none |
| res:P9.S4.R12.L11 | GlobalTheory.T.exists_connection_matrix_invariant_basis | EXACT | none | none |
| res:P9.S4.R12.L12 | GlobalTheory.T.exists_polynomial_defect_heatOperator_monomial | DEVIATION | "monomial periods" undefined (Heat/IsBasic/HasDefect match the paragraph before it) | definition (iii) |
| res:P9.S4.R12.L13 | GlobalTheory.T.exists_formalPoint_origin_smoothCommGroupScheme | EXACT | none | none |
| res:P9.S4.R12.L14 | GlobalTheory.T.heatOperators_kodairaSpencer_formal_point_values | DEVIATION | unitary semi-abelian scheme, PEL uniformisation, monomial periods undefined | definitions (i)--(iii) |
| res:P9.S4.R12.L15 | GlobalTheory.T.heatOperator_symbol_unique_principalPolarisation | EXACT | none (setting of L14) | none |
| res:P9.S4.R12.L16 | GlobalTheory.T.heatOperators_symbol_zero_torsion_points_horizontal | DEVIATION | as L14 | definitions (i)--(iii) |
| res:P9.S4.R12.L17 | GlobalTheory.T.unitPart_psi_tau_tangent_vector_variation | DEVIATION | "unit-part generator" undefined; IsUnitPart also requires gamma_i(mu,mu) = 2 n_i | inline definitions of both generators, with that clause |
| res:P9.S4.R09.L6 | GlobalTheory.T.eighthPower_thetaCoefficient_eq_const_mul_monomial | DEVIATION | "polarised degeneration datum" (PolDeg.Data), "sharply refining Q^{(x)W}" (SharpRef), Siegel unit-rescaled trivialisations and base descent (Poinc.Sep.Gens/TauIn/FromBase), theta Fourier terms undefined | Siegel definitions appended to the Siegel paragraph; definition (v) |
| res:P9.S4.R09.L7 | GlobalTheory.T.exists_degeneration_data_tautologicalChart_of_trait | EXACT | none ("refines" in "comes from" was undefined: now defined in the Siegel paragraph) | none to the statement |

Totals before repair: 19 audited, 10 EXACT, 9 DEVIATION, 0 WRONG, 0 NOT CHECKED. Conventions-level structures (Host, Datum, Level, Moduli) were taken as rendered by the conventions paragraph; Model, Coeff and SAB were spot-checked against it.

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P9.S4.R11.L10 | REPAIRED | major | Step 1: existence of h asserted "since M_Z is normal", with the pointer `UMin.key_on_cover` (the whole proof); the argument is `UMin.hasDiv_of_hasDiv_symTup`. Step 3: the exact key formula (N(g)=1) was called a "strengthening" of res:A.8.8(i), which gives only some N(g); the Lean proves it as `KeyFam.keyFormula_holds` (about 198 declarations), cited nowhere | Step 1 written out (valuation rings, minimum valuation, locality, integral closure) with the three specific pointers; Step 3 cites Moret-Bailly's formula for principal polarisations (Asterisque 129 Ch. VIII; Faltings--Chai I.5.1, flagged "from memory") + Appendix A request |
| res:P9.S4.R11.L11 | SOUND | -- | sketch matches `USep.Coef.coef_sq_mem_monomial`; the identity psi(e mu)^2 = sym tau(e mu,-e mu)^{-1} rig^{-2} and Step 3 re-derived | none |
| res:P9.S4.R11.L12 | OPEN | blocker (outline) | k_0-model step asserted from an unproved, uncited "separation" property; Lean: `T.polarisedAbelianPart_model_over_subfield` (31) on `ZM.exists_tObj_of_veryDense` (90, shared) and `T.geometric_fibre_thetaConstants_ratios_mem_subfield` (26) | Ledger `rem:P9.S4.R11.L12.ledger`; item (4) in `rem:P9.S4.R11.ledger` |
| res:P9.S4.R11.L13 | SOUND | -- | matches `UCanon.FamFrom.main`; twist computations 2 eps(y, w0 y) = eps(y,y) and the tau rescaling re-checked | none |
| res:P9.S4.R11.L14 | SOUND | minor | two steps of `clsOpen` (properness over U; spreading of the moduli object) had no pointer | pointers added |
| res:P9.S4.R11.L15 | SOUND | -- | matches `UCanon.isRigid_canon`; linear independence of the dlog relation re-checked | none |
| res:P9.S4.R11.L16 | REPAIRED | major | Step 2's mechanism ("rank-1 projections perturbed into lattice-preserving endomorphisms") is not valid (End is discrete); Lean `Desc.HermComb.main` uses gamma = H_L^{-1}H_M, its rationality, 1 = c0 gamma + sum c_i p_i(gamma)^2 gamma, F_i = D p_i(gamma) | Step 2 rewritten as in the Lean; N = 2D^3, a_0 = 2D^3 c_0, a_i = 2 D c_i re-checked |
| res:P9.S4.R11.L17 | SOUND | -- | sketch of `Desc.nonempty_emb` (Gauss property, spans, Proj model, open immersions) | none |
| res:P9.S4.R11.L18 | SOUND | minor | notation only | see statement table |
| res:P9.S4.R12.L10 | SOUND | minor | passing from the affine refinement back to the given cover (injectivity of Cech H^1) left implicit | none |
| res:P9.S4.R12.L11 | SOUND | minor | "as in R12.L2(ii)" is a forward analogy; the step is carried by its pointer; Theta algebra re-checked | none |
| res:P9.S4.R12.L12 | SOUND | -- | defect form 2k w + 2k^2 pi + 2k pi' re-derived from the monomial factor | none |
| res:P9.S4.R12.L13 | SOUND | -- | Taylor map, Krull intersection and the extension of d re-checked | none |
| res:P9.S4.R12.L14 | SOUND | -- | final Leibniz computation re-derived | none |
| res:P9.S4.R12.L15 | REPAIRED | major | Step 2 (pointer to `HeatSym.vertical_symbol_zero`, 138) lacked its intermediate statement: the dictionary between the value spaces and generic-fibre sections | dictionary (`T.polarisation_value_spaces_generic_point_dictionary`), generic point and fields at xi, and the rescaling computation (re-derived) written out; Step 1 identity re-derived |
| res:P9.S4.R12.L16 | SOUND | -- | rigidity step (alpha = T_w, x_1 = x_2) checked | none |
| res:P9.S4.R12.L17 | SOUND | minor | Step 1 "dual-number connection" informal | none |
| res:P9.S4.R09.L6 | SOUND | -- | sketch matches `Poinc.Sep.Coef.coef_monomial` | none |
| res:P9.S4.R09.L7 | OPEN | blocker | Step 1's lifting across thickenings is pointed to `T.line_bundle_thickening_square_theorem` (8), whose proof calls `T.exists_lineBundle_lift_squareZero_of_mumfordBundle` (150, shared, not in the paper or Appendix A) | Ledger `rem:P9.S4.R09.L7.ledger`; item (3) in `rem:P9.S4.R09.ledger` |

Totals before repair: 19 reviewed, 14 sound, 2 blockers (R11.L12, R09.L7), 3 majors (R11.L10, R11.L16, R12.L15), 5 minors (R11.L14, R11.L18, R12.L10, R12.L11, R12.L17), 1 outline (R11.L12). Repaired: 3.

## LEDGER REMARKS

- `rem:P9.S4.R11.L12.ledger` (new): construction of the k_0-model in R11.L12 (`T.polarisedAbelianPart_model_over_subfield`, about 31, on `ZM.exists_tObj_of_veryDense`, about 90).
- `rem:P9.S4.R09.L7.ledger` (new): square-zero lifting of line bundles with prescribed biextension bundle in Step 1 of R09.L7 (`T.exists_lineBundle_lift_squareZero_of_mumfordBundle`, about 150).
- `rem:P9.S4.R11.ledger` (kept): items (1)--(3) unchanged (results not in my list). Item (4) added for R11.L12, and the sentence that listed R11.L12 among the results written out was qualified.
- `rem:P9.S4.R09.ledger` (kept): items (1)--(2) unchanged. Item (3) added for R09.L7, and the "full proofs ... R09.L5 (via R09.L7, ...)" sentence was qualified.
- Restored: none (no Ledger remark had been removed for an item of my list). Inherited items: none (no Ledger remark of this file cites another file's Ledger label).

## CHANGED BY THE REFEREE

res:P9.S4.R11.L11
res:P9.S4.R11.L12
res:P9.S4.R11.L13
res:P9.S4.R11.L14
res:P9.S4.R12.L12
res:P9.S4.R12.L14
res:P9.S4.R12.L16
res:P9.S4.R12.L17
res:P9.S4.R09.L6

(For all but R12.L17 the printed wording is unchanged and the change is the new definitions they now rely on: the paragraph "Further unfolded terminology for degenerations" after the conventions, and the definitions appended to the opening paragraph of the Siegel subsection. These definitions also serve results outside my list: R11.L4--L7, R11.L20--L22, R09.L1--L5, R09.L8, R09.L9, R11, R12.L5--L9. R11.L18's statement got a notation-only change.)

## REQUESTS TO OTHER FILES

- Appendix A (P15_S8, res:A.8.8): (i) provides only some N(g) >= 1, but R11.L10 (this file) and Step 3 of the proof of R04.L2 in P9_S9_a (`eq:P9.S9.R04.L2-fibre`) use the exact form N(g) = 1 for principal polarisations (exponents 8 and 4; Moret-Bailly, Pinceaux, Ch. VIII; Faltings--Chai Ch. I Thm 5.1; formalized as `GlobalTheory.KeyFam.keyFormula_holds`). Please state that case, with a verified reference.
- Appendix A (optional): a statement on lifting a line bundle on an abelian scheme across a square-zero thickening when its Mumford biextension bundle lifts (`GlobalTheory.T.exists_lineBundle_lift_squareZero_of_mumfordBundle`) would close `rem:P9.S4.R09.L7.ledger` if a precise classical reference exists.
- Referee 2 of this file: the new terminology paragraph defines notions also used, until now undefined, in results on that list (PEL uniformisation, monomial periods, theta Fourier terms, sharp refinement, refines).
