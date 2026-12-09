# Referee 4 report: P9_S4_b (referee 2 of 2, 9 Dec 2026)

Scope: 19 results: R09.L8, R09.L9 (added since 2 Dec); R11.L4, R11.L6, R11.L8, R11, R12.L7, R12.L8, R12.L9, R12, R09.L4, R09.L5, R09 (proof changed since 2 Dec); R11.L19, R11.L20, R11.L21, R11.L22, R11.L5, R11.L7 (fourth pass). Statements audited blind (first root by `rhq.py sig`/`src`, then `src` on every structure used) for the 8 results listed with "statement"; proofs read against the Lean proof bodies and the size (`dom`) of every pointer. Build `P9_S4_b_ref4`: OK, 85 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; 19 distinct undefined references, all in `label_index.tsv`. Evidence: section "REFEREE 4 (run 2)" of `sections/P9_S4_b.evidence.md`. Scratch: `build/scratch_referee4_2_P9_S4_b/` (pre-edit copy `P9_S4_b.before_ref4_2.tex`, scripts `apply_edits.py`, `fixkappa.py`, `fixL8.py`). CRLF and ASCII preserved.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P9.S4.R09.L8 | GlobalTheory.T.exists_mumford_family | DEVIATION | `IsBiRig` also requires P symmetric (`LBIso P (P.pull (lift (snd A A) (fst A A)).left)`), not stated; "algebraic idempotent factor embedding Q" (`Mum.PFactor`) defined only for degeneration data (R06.L1 (iii)); "positive on m_R" (`Data.IsPos`) undefined; refinement clause loosely worded | (i) rendered field by field (positivity, bi-rigidified and symmetric, refinement uniformisation with Lambda(L_{R'}) = pi_2^* P); (ii) cites R06.L1 (iii) with Q in place of D; letters D, G' of (i) renamed D_{R'}, G_{R'} |
| res:P9.S4.R09.L9 | GlobalTheory.T.trait_chart_generic_fibres_same | DEVIATION | hypotheses `IsMumPol`, `CanonOn` named by phrases not tied to R09.L8; "matching T.U along f" (`PolDeg.IsUnifAlong`) undefined | hypothesis stated as R09.L8 (i)-(ii); "matches T.U along f" defined in the Siegel trait paragraph before R09.L7 |
| res:P9.S4.R11.L19 | GlobalTheory.T.least_intCombination_minimiserCell_unitary | EXACT | none (`IsPolFan` without `NoSelfInt` = the paragraph's O_E-admissible fan; `balForms`, `evalZ`, class/minimiser definitions match) | none |
| res:P9.S4.R11.L20 | GlobalTheory.T.exists_generating_degenerationData_principalTriple | EXACT | none (`PsiEven`, `TauBimult` = symmetry, bimultiplicativity of R01 (3); `PsiUnitOn`, `TraceFormTwistIso`, `IsAbPart` match (ii)-(iv)) | none |
| res:P9.S4.R11.L21 | GlobalTheory.T.exists_localRing_linearHomScheme_lowerObject | EXACT | none (`fineRed`, `fineEps`, `dim` match (i)-(iii); `LowObj` = level l_low over K_{M'}) | none |
| res:P9.S4.R11.L22 | GlobalTheory.T.lowerDatumObject_comes_from_base_of_linearPoints | DEVIATION | the notion "lower unitary moduli base" (`UCanon.LowBase`) was rendered with `ab`, `fineRed`, `fineEps` only by name | definition paragraph before R11.L13: identification phi_{B,L} (group iso, O_E-compatible, generating polarisation iso) and both fineness conditions written out |
| res:P9.S4.R11.L5 | GlobalTheory.T.unitaryCompactification_exists_boundary_ideal (= `UIdealSt`) | DEVIATION | `UValOn` requires the semi-abelian triple t over W to have generic fibre identified with the pullback of the universal family (`SABMap tK t (jK W)`, `SABMap tK Xo.univ.t ...`); "carrying" left this implicit; d phi(beta) in N implicit | quantifiers over (y, t, P, beta) written out with the identification; "d phi(beta) lies in N" added |
| res:P9.S4.R11.L7 | GlobalTheory.T.exists_degenerating_monomialFamily_algClosed_residue (+ `exists_tautological_chart_versality`, `exists_canonical_family_through_degenerating_family`, `canonicalFamily_isPointRigid_tautologicalChart`) | WRONG | (ii) asserted that C factors through theta "via an isomorphism of degeneration data over V extending theta"; the Lean gives only `UCanon.Through` (generic points); (i) "monomial degeneration datum" undefined (it is `UChart.MonoFam`); (iii) weaker than `IsTautB` (omits `Inj` and the rigid coordinates, which R11.L2 uses); letter kappa used for the residue field and for morphisms | (i) the monomial unitary family with its fields; (ii) the `Through` clause (y_o, g_V with y_o o g_V = y_C); (iii) items (a)-(e) = `OpenCls`, `Inj`, `IsRigid` + point-rigidity, rigid coordinates (`TauIn`), dimension; morphisms renamed g_V, g_1, g_2 |

Totals before repair: 8 audited, 3 EXACT, 4 DEVIATION, 1 WRONG, 0 NOT CHECKED. Conventions-level structures (`Host`, `Datum`, `Level`, `Coeff`, `Obj`) were unfolded and compared with the conventions paragraph; `Obj.geom` (Tate/level conditions) was taken as rendered there.

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P9.S4.R11.L7 | REPAIRED | blocker (outline) | (i) one sentence for `UChartGeo.exists_monoFam_algClosed` (17), describing a "strict Henselisation" the Lean does not use; (ii) period coordinates (`exists_periods_monomialFamily_coords_over_base`, 24: `degData_differ_by_symmBalancedForm_of_psi_tau` + `exists_unit_coords_balancedSymmetric_roots`) asserted in one sentence; xi o Spec theta = xi_V not derived; (iii) dimension count (`canon_residue_dim`, with `finrank_balancedSymmIntBilinForms_eq`) only named | (i) written from the Lean (DVR through y; unitary trait by SGA 7 IX 3.6 + A.9.31; cone covering; ramified extension; non-trivial lattice by separatedness; DVR with algebraically closed residue field); (ii) rescaled lower datum, symmetric balanced q with g(y)^{-1} = q(y, varpi_0 y), M'-th roots, xi from `taut_exists_map`; (iii) rk Bal = [E:Q] r^2/2 and (1/2)[E:Q](p'q' + r(p'+q') + r^2) = d_H |
| res:P9.S4.R11.L5 | OPEN | major | passage from traits through U_0 to all traits hidden behind `T.divisor_orders_all_traits_over_moduli` (34; proof `AllTraits.orders_all`, proportional complete DVR + local period functions) | argument written out (a = iota phi(beta_W) re-derived); its input (c), local period functions `T.exists_unitary_local_periods_thetaModel` (18, on `GPeriods.main`, 16), added to Ledger item (1); earlier items (trait-order comparison, approximate Poincare series, Cartier descent) unchanged |
| res:P9.S4.R11.L4 | OPEN | major | three steps with real arguments behind one-phrase reasons: `T.thetaMap_finite_geometricFibres_of_large_level` (23), `T.uniformisedPoint_extends_along_thetaMap` (22), `T.thetaConstants_projectively_integral_normalModels` (19) | new `rem:P9.S4.R11.L4.ledger` after the proof; item (5) of `rem:P9.S4.R11.ledger` |
| res:P9.S4.R11.L6 | OPEN | major | besides the pre-system (Ledger (2)) and L12 (Ledger (4)): (ii) `T.exists_approximating_elements_normalCover_unitary` (34) and `T.poincareApprox_values_at_point_of_elements` (30, `Poinc.Sep.values_of_elements`, 177 lines) cited by pointer only; (i) `fourierTermSystem_four_of_galois_class_sums` (17), `fourierTermSystem_indexZero_coefficient_approx` (24) likewise | added to Ledger item (2); sentence in the proof points there |
| res:P9.S4.R09.L4 | OPEN | major | (i): `T.exists_stalk_elements_approx_leadingTerm_quotients` (40) and `T.poincareApprox_values_at_point_of_elements` (30) pointer-only | item (4) of `rem:P9.S4.R09.ledger`; proof's closing parenthesis and the remark's opening sentence updated |
| res:P9.S4.R11.L8 | REPAIRED | minor | common-cover condition of R11.L17 verified only by pointer `T.abelianSchemeDescentData_charts_common` (34) | sketched after `Desc.setup_common` (common regular local E, then A.9.7 (e), `CommonChart.iso_extend`); the ring construction `CommonChart.ring_setup` (23) recorded as Ledger item (6) |
| res:P9.S4.R09.L8 | REPAIRED | minor | preliminaries of (i) missing (regularity/normality of R, monomial periods and positivity of Q); symmetry of P not argued | added with `Taut.isRegularLocalRing_and_isRelParam`, `Taut.monomial_chart`, `Data.IsMonomialTau.isPos`; symmetry from f_tr* = f_tr (re-derived) |
| res:P9.S4.R09.L9 | SOUND | minor | uniqueness of the generic fibre cited to Faltings-Chai III and `exists_generic_iso_of_unif`; base change of the canonical family (`unif_pullback_of_canonical_on`, 60) sketched with its intermediate statement | none |
| res:P9.S4.R11.L19 | SOUND | -- | Steps 1-6 match `finite_types_unitary`, `CellCones.exists_finite_cones`; Step 3 induction and Step 2/4 inequalities re-derived | none |
| res:P9.S4.R11.L20 | SOUND | -- | balancing identity beta(by,z) = delta(b,y,z)^{-1} beta(y, b-bar z) and psi(y+z)psi(y)^{-1}psi(z)^{-1} = tau(y,z) re-derived | none |
| res:P9.S4.R11.L21 | SOUND | -- | Kottwitz/Lan and Conrad cited for the classical inputs; localisation and dimension formula correct | none |
| res:P9.S4.R11.L22 | SOUND | -- | assembly from L20, L21 matches `UCanon.lowBase_of_linearPoints` | none |
| res:P9.S4.R11 | SOUND | -- | assembly from L1-L3 | none |
| res:P9.S4.R12.L7 | SOUND | -- | uses L10, L11, L12; 2-cocycle argument on the page | none |
| res:P9.S4.R12.L8 | SOUND | minor | key idea (zero defect preserves theta series) stated; uses L5, L13, L14, L15 | none |
| res:P9.S4.R12.L9 | SOUND | -- | c_0 = -1 re-derived from R12.L17 (alpha = 0 cancels psi_0 and lambda) | none |
| res:P9.S4.R12 | SOUND | -- | Nakayama argument on the page | none |
| res:P9.S4.R09.L5 | SOUND | -- | uses R09.L7 (Ledger), L8, L9, L1 | none |
| res:P9.S4.R09 | SOUND | -- | assembly from R09.L2, R09.L3 | none |

Totals before repair: 19 reviewed, 14 without blocker or major (R11.L19, L20, L21, L22, R11, R12.L7, L8, L9, R12, R09.L5, R09, R09.L9, R11.L8, R09.L8; minor issues in R11.L8, R09.L8, R09.L9, R12.L8), 1 blocker (R11.L7), 4 majors (R11.L5, R11.L4, R11.L6, R09.L4), 4 minors, 1 outline (R11.L7 (i)). Repaired: 3 (R11.L7, R11.L8, R09.L8); R11.L5 partially (the passage to all traits is now on the page; its local-period input is open). R11.L8 keeps one recorded sub-item (Ledger item (6), the ring construction of the common chart).

## LEDGER REMARKS

- `rem:P9.S4.R11.L4.ledger` (new, restored form after the proof): the three theta-map inputs of R11.L4 (23, 22, 19 dominated declarations).
- `rem:P9.S4.R11.ledger` (kept, updated): opening sentence qualified (R11.L4 except item (5), R11.L8 except item (6); R11.L5 passage to all traits and R11.L7 monomial family, period coordinates and dimension count now written out); item (1) gains the local period functions `T.exists_unitary_local_periods_thetaModel` (18); item (2) gains the pointer-only steps of R11.L6 (17, 24, 34, 30); item (3) says the period coordinates are written out; new item (5) (R11.L4) and item (6) (`Desc.CommonChart.ring_setup`, 23, in R11.L8).
- `rem:P9.S4.R09.ledger` (kept, updated): new item (4), the approximating evaluation (40) and Poincare trait valuation comparison (30) in R09.L4 (i); opening sentence now "items (1), (2) and (4)", "all four".
- `rem:P9.S4.R11.L12.ledger`, `rem:P9.S4.R09.L7.ledger` (referee 1): unchanged.
- Inherited items: none (no remark of this file cites another file's Ledger label).

## CHANGED BY THE REFEREE

res:P9.S4.R09.L8
res:P9.S4.R09.L9
res:P9.S4.R11.L5
res:P9.S4.R11.L7
res:P9.S4.R11.L22

(R11.L22: printed wording unchanged; the definition of a lower unitary moduli base it relies on was unfolded; that paragraph also serves R11.L13-L15. R09.L9: the new definition of "matches T.U along f" in the Siegel trait paragraph also serves R09.L7.)

## REQUESTS TO OTHER FILES

- None required. Optional: an Appendix A entry for Grothendieck's semistable reduction theorem (SGA 7_I, Exp. IX, Thm. 3.6) in the unitary PEL form used in the proof of R11.L7 (i) (formalized as `GlobalTheory.T.exists_unitaryTrait_through_moduliGenericPoint`, together with A.9.31).
