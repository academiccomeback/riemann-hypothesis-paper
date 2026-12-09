# Evidence: chunk P7_S7_e (unit P7.S7.R40, "Local model and flatness results")

Output: `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_e.tex` (1 unit, split into lemmas res:P7.S7.R40.L1 to .L19, the
proposition res:P7.S7.R40, remark .R1 (fields of other units) and remark .R2 (Ledger, 10 entries)).

## 0. Structure of the Lean root and the split

First root `Formalism.L2.G.local_model_results (h : Loc) : Loc6` (PROOF-READ, 18 lines) and
`Formalism.L2.G.local_flatness_results (h : Loc) : Loc8` (PROOF-READ), `Formalism.L2.G.extremal_projector_tools_of_loc`
(PROOF-READ). Structures `Formalism.MainNotions.G.Loc6` (17 fields), `Loc8` (12 fields), `Formalism.L2.G.Loc` (1 field `p14R`),
`ExtremalProjectorTools` (1 field): STATEMENT-READ (all fields read). Every field quantified over `D : D7` is a predicate whose
`D` argument is unused (`_D`); the dependence on the point is suppressed in the text.

Partition of the 30 fields:
- Other units (not treated; remark R1): `Loc6.p14R` (= `h.p14R`, hypothesis `Loc`, proved by `Formalism.L2.G.loc_proved`, root of
  P7.S7.R33), `Loc6.p39B` (`SelectionLemmas.Pf.secondPartClosed`, root of P7.S7.R33), `Loc8.p13B`
  (`flipOneThree.Pf.theorem_I_closed_form_holds`, root of P7.S7.R13), `Loc8.p13A` (`GramWindowAlt.theorem_A_closed_form_holds`, root
  of P7.S7.R21).
- Proved here (16 Lean statements): rationalPlanesClauseThree/Four/Five (L15), dualInclusionLattices (L7), bePerfect (L8),
  lpOneEvery (L10), dualHeightBasis (L5), hlSpans (L6), wittIdent (L16), criterionClauseThirtyFive (L14c), criterionClauseThirtySix
  (L11), windowClauseTwo (L14b), windowClauseThree (L14a), lWeylV (L14c), tCartanDomain (L13), tCartanOnto (L12).
- Proved conditionally: testSide (L18, under hypothesis (FC) = `Formalism.L2.G.Model.FormCore`, exactly as Lean's
  `testSide_of_core`).
- Partially proved: criterionClauseTwentyTwo (adm22): clauses 1, 3, 4, 5 (L19); clauses 2, 6, 7, 8, 9 in Ledger (L5).
- Ledger (statement pass done, proof not reconstructed): FormCore (L1), flatTop (L2), tFlatHH (L3), criterionClauseElevenB (L4),
  adm22 clauses 2,6-9 (L5), tKP2 = flipOneThree.adm5 (L6), tKP3 = adm6 (L7), tRES = adm7 (L8), extremal projector (L9),
  p15 = ExtendedClosedForm (L10; statement pass NOT completed).

## 1. Per lemma: declarations read

L1 (standard monomial package, Origin C): `Formalism.GradedWeylDivisibility.SSBasis`, `IsWeightBasis`, `NablaLKBasis`, `NablaLDiag`,
`TensorBasis`, `rowWt`, `ssIdx`, `Interlaced`, `dualWeyl`, `rowAct`, `tensorLat`, `blockEmb` STATEMENT-READ;
`Formalism.MainNotions.G.LatticeSystems.lb_basis` PROOF-READ (dominance bound via `bidetDominance`, STATEMENT-READ);
`Formalism.L2.G.Model.finrank_dualWeyl` PROOF-READ, `card_ssIdx`, `weylQ` STATEMENT-READ (weylQ reduces to
`BranchingDimensions.Top.weylGT`). Cited: A.8.5 (in deps), P5.S2.R11 (in deps), A.6.7 (NOT in deps). Part (b) is proved directly
(elementary), part (e) via Bourbaki (not in deps). The archive's own proofs of `sSBasis`, `nablaLKBasis`, `tensorBasis`, `weylGT` are
not reproduced (W4).

L2 (twisted lattices): `nablaLTw`, `nablaL`, `H0`, `H0IndepOfBasis` STATEMENT-READ; `la_indep` PROOF-READ; `H0_eq_twisted_nabla`
PROOF-READ; `la_factor`, `dualWeylRowStable`, `nablaLTwMem` STATEMENT-READ. Part (c) (the transport map): `je_loc`, `je_g`,
`lo_loc_inv` PROOF-READ, `je_rho`, `je_Hten'` NOT read; the explicit formula T_y F = det(y)^{-lambda_m} F o y^{-1} is INFERRED from the
proof of `lo_loc_inv` and then proved directly in the text.

L3 (edge bases): `IsEdge`, `IsEdgeBasis`, `Edge`, `LeAt`, `extO`, `colSpan`, `IsLattice` STATEMENT-READ;
`lb_edgeLat_of_basis` PROOF-READ; `restEdgeBasis` PROOF-READ (calls `lc_main`, STATEMENT-READ only by its use); existence of the
edge basis is proved in the text by the elementary divisor theorem (A.3.4, NOT in deps) instead of `lc_main`. `la_extO_G`
STATEMENT-READ.

L4 (weighted bases): `Formalism.L2.G.Model.pos_basis` PROOF-READ, `ten_basis` PROOF-READ, `nablaLDiag` STATEMENT-READ. The text
re-derives `nablaLDiag` from L1(a) and L2(a) (equivalent route).

L5 (DualHeightBasis): `Formalism.L2.G.Model.dualHeightBasis` PROOF-READ, `elementary_divisor_basis` PROOF-READ, `dualLat_span`
PROOF-READ, `scale_span` PROOF-READ, `edgeLat` PROOF-READ.

L6 (HLSpans): `Formalism.L2.G.Model.hlSpans` PROOF-READ; `jm_HL_basis` PROOF-READ (uses `la_basis` + `tensorBasis`; the text uses L4
with c = 1, equivalent).

L7 (DualHeightInclusion): `dualInclusionLattices` PROOF-READ; `lb_H_le_Re`, `lb_Hdual_le_Re'`, `lb_steps` PROOF-READ; `lb_pos`,
`lb_tensor` STATEMENT-READ. Text route: via the basis of L5 (same content as lb_steps + lb_pos).

L8 (BePerfect): `Formalism.L2.G.Model.bePerfect` PROOF-READ, `mem_span_of_coord` PROOF-READ, `w_ne`, `p_eq` PROOF-READ.

L9 (transport): `je_locV`, `je_HL`, `je_HLe`, `je_H_ext`, `je_H_Le`, `je_extO`, `je_LeAt`, `je_twist` PROOF-READ (as wrappers);
`lo_isEdge`, `lo_Re`, `lo_edge`, `lo_edge_inv'`, `lo_locV_inv`, `lo_blockAct_comp` PROOF-READ; `lo_Nsrc`, `lo_Ntgt` STATEMENT-READ
(first lines only). `je_Hten'`, `je_V`, `je_rho` NOT read: statement (b) is proved in the text from L2(b),(c).

L10 (LPOneEvery): `Formalism.L2.G.Model.lPOneEvery` PROOF-READ, `lo_at` PROOF-READ, `lo_trans` PROOF-READ; definitions `LPprimeAt`,
`LPprime`, `LPprimeOne`, `Nsrc`, `Ntgt`, `GoodRankK`, `be` STATEMENT-READ.

L11 (LevelPrimesProviso): `products_sections_integral` PROOF-READ, `mul_mem_riemannRochSpace_add` PROOF-READ; `tensorLat_mul`,
`lamAt_add`, `nablaLTw_mul`, `dualWeyl_mul` STATEMENT-READ (the text proves them directly; elementary).

L12 (CartanOnto): `cartanOnto_proved` PROOF-READ; `dualWeyl_le_prod`, `bidet_mem_prod`, `split_om`, `sub_om`, `shapeDeg_succ`,
`initMinor_mem`, `prodSpan_mul_left/right` PROOF-READ.

L13 (CartanDomain): `cartanDomain_proved` PROOF-READ; `dualWeylSat` STATEMENT-READ (proved in text).

L14 (dimensions): `weyl_dual_weight_admissible`, `weyl_dualWeyl`, `gl_branching_dimension`, `weylV_proved`, `fewBadOrbits`,
`finrank_tensor'`, `lamAt_antitone'` PROOF-READ; `dGT`, `gtBox` STATEMENT-READ.

L15 (index families): `weyl_dimension_formula_index_sets`, `branching_rule_count_form`, `pieri_rule_count_form`, `stCount_eq_dGT`,
`antitone_of_succ`, `strip_up/down_antitone` PROOF-READ; `IsSt`, `tabCol`, `colH`, `colRange`, `pEnd`, `HStrip`, `stCount` STATEMENT-READ;
`restStd`, `hstrip_iff` PROOF-READ (partially); `stdCountGT`, `gtPieri` STATEMENT-READ (archive proofs of classical theorems, not
reproduced). Text route: encoding as semistandard tableaux (proved in text) + classical Weyl/branching/Pieri (A.6.7 and Macdonald,
NOT in deps).

L16 (WittIdent): `wittIdentity_holds`, `wittIdent_of` PROOF-READ, `PI.WittUnram`, `IsWittIdent` STATEMENT-READ, `witt_unramified`
(dom 22) NOT read. Text: citation of Serre, Local Fields II.5 (textbook; Origin C).

L17 (dual edges): `Edge.dual`, `latDual` STATEMENT-READ, `dual_edge` PROOF-READ (head), `latDual_colSpan`, `dual_edgeBasis`,
`isEdge_of_basis` STATEMENT-READ. Proof in text direct.

L18 (TestSide from FC): `testSide_of_core` PROOF-READ; `FormCore`, `PosCore`, `expN`, `kap1`, `nabO` STATEMENT-READ;
`posCore_of_form` (first 30 of 69 lines) and `ten_side` (first 30 of 121 lines) partially read; `psi_exists`, `latBasis`,
`leAt_of_basis`, `tw_invT`, `invT_mul_D`, `dE_sq_D`, `extO_colSpan` STATEMENT-READ by use. Steps 1 and 2 of the text are a
reconstruction (INFERRED route, mathematically complete given (FC)); Step 3 follows `testSide_of_core` line by line.

L19 (coarse units, clauses 1,3,4,5): `coarse_units_lemma` PROOF-READ (top level), `adm22`, `cUnit`, `harm`, `powSum` STATEMENT-READ;
the clause proofs (`F2.coarse_unit_product_prime_power`, `F3.padic_val_harmonic_lower_bound`, `F3.power_sum_polynomial_exists`,
`F3.padic_val_harmonic_term_bound`) NOT read; the text gives elementary proofs (INFERRED route).

## 2. Disagreements between the sketch and Lean

1. The sketch presents the unit as "29 statements"; four fields of the packages are the main theorems of P7.S7.R13, R21, R33 (two
   of them later in file order and depending on R40), and the package `Loc6` is built from the hypothesis `Loc` (= Theorem II).
   The unit cannot state the packages as such without forward references; it states the 26 remaining statements individually.
2. Sketch item "a rank-one LP statement at every lattice": Lean `LPOneEvery` says LP' at one lattice implies LP' at every lattice
   (homogeneity under GL_{m+1}(Q)); no rank-one condition.
3. Sketch items "few bad orbits" and "Weyl module lattices": Lean `FewBadOrbits` and `WeylV` are the same statement, the Weyl
   dimension formula for V(lambda_0); they say nothing about orbits or lattices.
4. Sketch item "integrality of products of sections" = `LevelPrimesProviso` (any ring O, arbitrary submodules Lambda_s).
5. Sketch item "admissible dual weights" = `ColumnSystems.adm3`: Weyl dimension of nabla_K(nu).
6. Sketch omits `Loc8.p15` (`ExtendedClosedForm`, a closed-form theorem of the column systems under twenty admissions) and the
   coarse-units lemma (`adm22`); both are recorded (Ledger L10, L5; L19).
7. Lean `adm2`, `adm3` require char 0; the proofs work over any field (noted in text).
8. The note's claim "Evidence PR" is not borne out for the deep fields (FormCore, flat models, adm5-7, extremal projector,
   ExtendedClosedForm, FilteredProjectionCriterion): their proof bodies were not read here.

## 3. Results used that are not in the unit's deps

A.6.7 (Weyl dimension formula, branching, Gelfand-Tsetlin; L1(d), L14, L15), A.3.4 (elementary divisors; L3), Serre, Local Fields
II.5 Thm 3 and Prop 10 (L16), Bourbaki Algebra II.3.7 (tensor products of free modules; L1(e)), Macdonald, Symmetric functions,
I.3 Ex. 4 and I.(5.16) (L15), Ireland-Rosen 15.1 (Faulhaber; L19). Forward references occur only in remark R1 (P7.S7.R13, R33)
and are not used in any proof. The deps P1.S2.R01, P1.S5.R09, P2.S4.R01a, P3.S4.R02, P3.S4.R03 are not used: the point D is a dummy
argument of every statement. P5.S2.R10 (definition of nabla), P5.S2.R11, P7.S7.R01, A.8.5 are used.

## 4. STATEMENT PASS (Ready C)

All 26 statements were unfolded to: the Hida setting (fields of `HidaSetting`), lattices (`colSpan`, `IsLattice`), `extO`
(L^{(s)}), `LeAt` (L_e^{(s)} = src^{(s)} + w tgt^{(s)}), `lamAt` (lambda_s), `nuOf`, `dualWeyl` (nabla, = P5.S2.R10), `rowAct`
(F o g), `nablaL`, `nablaLTw` (nabla_O(lambda; g)), `H0` (empty-intersection convention = whole ring), `Hten`, `tensorLat`, `Vsp`
(V), `toV` (intersection with V), `HL`, `HLe`, `Ar` (A_r), `scale`, `Re`, `Re'` (R_e, R'_e), `dualLat` (M^sharp), `be` (<F,G> =
G(p^{A_r}F), independent of the edge), `order`, `latDual` (L^sharp), `Edge.dual`, `kap1`/`expN`/`deF`/`N0`/`ellWt` (kappa_1, N(lambda)),
`Nsrc`, `Ntgt`, `GoodRankK`, `LPprimeAt`, `LPprime`, `LPprimeOne`, `IsSt`/`tabCol`/`colH`/`colRange`/`pEnd`/`stCount` (index families),
`HStrip` (horizontal strips), `IsWittIdent`, `IsFlat`/`letterWt`/`flatLetters`/`liftSubst`/`sigMat`/`InA`/`InWj`/`InWjRg`/`Pol`/`KK`/`matQ`
(flat models), `hhDeg`/`hhWt`/`HHten`/`VHH`/`HHL`/`ReHH`/`AHH` (pair models), `glAct`/`divPow`/`divPowMono`/`fock`/`ellOf`/`isoSub`/
`IsIsoProj`/`jointComp`/`degIn`/`UniformizedDVR`/`AdmissibleDVR` (joint projectors), `cUnit`/`dUnit`/`harm`/`powSum`/`plog`/`mahlerCoef`/
`BinomDecay`/`VGe` (coarse units), `GLCoord`/`genMat`/`HB`/`chiB`/`g0r`/`evalG`/`resMat` (restriction lemmas), `GLOps`/`IsGLRep`/
`weightSp`/`divPowE`/`ppFac`/`pp`/`NormalOrder`/`nMinus` (extremal projector). No Lean identifier remains in the printed statements.
EXCEPTION: `ExtendedClosedForm` (Ledger L10): its ten conclusions (`ExtendedAllConclusions`), the twenty admissions (`admitted`)
and the closedness predicate were not unfolded.

## 5. Ledger entries (with Lean entry points)

- L1 FormCore (hypothesis (FC) of L18): `Formalism.L2.G.Model.formCore` := `TS.Top.formCoreSK`, proof `TS.formCoreSK_of`
  `TS.weyl_form_nondegenerate_global`.
- L2 FlatTop: `Formalism.L2.G.Model.flatTop` (gen_equiv, gen_A, gen_R, tens_Le, tensor_lattice_twist_eq, edgePlane).
- L3 FlatHH: `Formalism.L2.G.Model.flatHH`.
- L4 FilteredProjectionCriterion: `Formalism.MainNotions.G.Joints.joint_types_corollary_sentences`.
- L5 adm22 clauses 2, 6-9: `Formalism.MainNotions.G.Joints.coarse_units_lemma` (F2.padic_log_unit_factor_series, F1.plog_prod,
  F4.binomial_decay_*, F5.binomial_basis_approximation).
- L6 flipOneThree.adm5: `Formalism.MainNotions.G.Joints.saturated_restriction_holds`.
- L7 flipOneThree.adm6: `Formalism.MainNotions.G.Joints.restriction_dimension_holds`.
- L8 flipOneThree.adm7: `Formalism.MainNotions.G.CountingStatementReduction.residue_division_transfer`.
- L9 CovariantDegrees.adm5: `Formalism.MainNotions.G.ExtremalProjector.extremal_projector_statement`.
- L10 ExtendedClosedForm (statement pass incomplete): `Formalism.MainNotions.ColumnSystems.Pf.extendedClosedForm`.

## 6. Notation notes for the editors

- The local DVR is called W (as in the sketch of P7.S7.R01), which collides with the window set W of C.2; m, r, t follow P7.S7.R01's
  LP'(r,t,D,kappa,c*). Local symbols introduced: sans-serif Q, K (fraction fields), Pi_c (diagonal matrices), HL, HL_e, R_e, R'_e,
  <.,.>, ord, kappa_1, N(lambda), Wy, st, sans-serif b (strip size), varrho, upsilon. To be harmonised with P7.S7.R01.
- Lean names appear only in \Lean lines and in the Ledger remark (as entry points, required by the assignment).

## 7. Build

`build_section.py ... --name P7_S7_e`: OK, pages = 17, undefined control sequences 0, undefined references 12 (other sections),
overfull boxes > 10pt: 5 (max 30pt).

## REVIEW RESPONSES (referee, chunk P7_S7_e)

Backup of the writer's draft: `paper/tex/build/scratch_P7_S7_e_referee/orig_P7_S7_e.tex` (and `orig_P7_S7_e.evidence.md`).
Notation alignment done by the script `paper/tex/build/scratch_P7_S7_e_referee/rename.py` (math-mode letters only; Lean lines,
labels and references protected), then by hand.

- B1 (packages not established: FormCore, FlatTop, FlatHH, FilteredProjectionCriterion, adm22 2/6-9, flipOneThree.adm5/6/7,
  CovariantDegrees.adm5, ExtendedClosedForm): NOT REPAIRED. Scope paragraph and proposition now say explicitly that the formal
  packages are not established in full (16 proved, 1 under (FC), 1 in part, 8 only stated). All entry points are archive theorems
  (no sorry/axiom in their files); reconstruction requires a W9 lemma list and new editor ids (census estimate 45 pp.).
- M1 ("base weight" vs R01(b) IsBaseWeight): fixed; "dominant weight" everywhere, defined by reference to R01(b) (= IsDominant),
  with a sentence that base weights do not occur in this section.
- M2 (ledger L10 ExtendedClosedForm without statement): NOT REPAIRED (statement pass of admitted = adm1..adm20,
  ExtendedAllConclusions (10 conjuncts) and Closed still to be done; confirmed adm16 = WittIdent, adm17 = FlatTop, adm18 = FlatHH).
- m1 (second definition of R01's objects, other symbols, fixed letters): fixed; W -> sans W, O -> sans O, w -> varpi, z -> bold y,
  m -> sans m (k = m+1), r -> sans r, t -> sans t, rows -> sans h, x_I -> sans v_I, b_I -> sans B_I, R_e -> cal R_e,
  HL_e -> HL(e), L_e^{(s)} -> cal L_s(e), Witt ring -> bold W(F_{p^n'}); dictionary to R01 for nabla = D, M^sharp = M^vee,
  lambda_s = lambda^{(s)}, A_r = Ar_r, V = V_{lambda_0}; local Frobenius datum (F1)-(F5) of R01(a) used as (S).
- m2 (LP' restated with "integer rho"): fixed; LP' is now taken from R01(f),(g) with its data (N, e_i, F_i, n, u, Z); proof of L10
  rewritten clause by clause (LP1)-(LP4); re-checked against LPprimeAt/LPprime/LPprimeOne (PROOF-READ lPOneEvery).
- m3 (Scope claim on D-independence too general): fixed; restricted to L1-L19 and ledger (L1)-(L9) (all `_D`), not claimed for
  (L10) and the forward fields.
- m4 (citations outside Appendix A): L1(e) now proved directly (coefficient-matrix rank and induction on |S|; no Bourbaki);
  L19(c) now proved directly (telescoping (i+1)^{s+1}-i^{s+1}; no Ireland-Rosen). Still cited: Macdonald (L15 Pieri, L15(a)) and
  Serre, Local Fields II.5 (L16): editors to add Appendix A entries; A.6.7 and A.3.4 to be added to the deps of P7.S7.R40.
- m5 (origin of L15): fixed; \Origin{R} (reduction written for the exposition; Appendix B.2).
- m6 (L14 lost n = 0): fixed; n in N, trivial case treated in the proof (Lean adm2/adm3 quantify over all n : N).
- m7 (L15 formal bound): fixed; sentence on B = sum_{i<=N} sum_beta |mu_{i,beta}| (admB3) and B = sum |lambda_beta| (stCount).
- m8 (L19(c) 0^0 = 1): fixed; convention stated.
- m9 (ledger conventions): fixed; (L5) tsum convention (non-summable -> 0) stated; (L7) finrank convention stated.
- m10 (ledger notation): fixed; (L3) tau, star, sans a', sans b'; (L4) divided-power exponent sans l; (L5) indices sans l, sans j;
  (L8) residue matrix sans M; (L9) index sans l.
- m11 ((L9) normal order undefined): fixed; definition from Lean NormalOrder added.
- m12 ("Lean" in running text): fixed; "the formalization", "formal statement(s)".
- m13 (proposition "Assume (S)", proper part): fixed.
- m14 (W9: writer-numbered sub-lemma ids P7.S7.R40.L1-L19, .R1, .R2 not in the blueprint): NOT REPAIRABLE in the chunk;
  editors to register the list of section 1 of this file and re-run the order check.
- m15 (W5: L18 Steps 1-2 and L19 by the writer's route, archive lemmas partly read): referee re-derived every step; status
  "verified, INFERRED route" (not PROOF-READ). No text change.

Referee checks (all STATEMENT-READ against `rhq.py src`): DualHeightBasis, DualHeightInclusion, BePerfect, HLSpans, LPOneEvery and
LPprimeAt/LPprime/LPprimeOne/Nsrc/Ntgt/GoodRankK, LevelPrimesProviso, CartanOnto, CartanDomain, adm2, adm3, WeylV, FewBadOrbits,
admB3, ColumnFamilyLowerSet, GenericProjectionCriterion (IsSt, colH, colRange, pEnd, tabCol, HStrip, stCount), WittIdent
(IsWittIdent, PI.WittUnram; archive proof PI.WittUnramWork.wittUnram_main read), TestSide, FormCore (nabO, expN, kap1, N0, deF,
ellWt), adm22 (cUnit, dUnit, harm, powSum, plog, BinomDecay, mahlerCoef, VGe), FlatTop (IsFlat, InA, InWj, InWjRg, liftSubst,
sigMat, matQ, KK, Pol, flatLetters), flipOneThree.adm5/adm6 (HB, chiB, g0r, GLCoord), CovariantDegrees.adm5 (pp, ppFac,
divPowE, nMinus, NormalOrder, IsGLRep, weightSp), ExtendedClosedForm (admitted, ExtendedAllConclusions), HidaSetting, IsDominant,
Edge, IsEdge, extO, LeAt, lamAt, HL, HLe, Re, Re', be, order, Vsp, dimV, Ar, H0, Hten, IsLattice, colSpan, nuOf, scale, toV,
twistVec, dualLat, tensorLat, nablaL, nablaLTw, rowAct, latDual, Edge.dual. PROOF-READ: local_model_results,
local_flatness_results, extremal_projector_tools_of_loc, products_sections_integral, cartanOnto_proved, testSide_of_core,
coarse_units_lemma (top level), wittIdentity_holds, wittIdent_of, formCore, testSide, formCoreSK_of.

Build after repair: `build_section.py ... --name P7_S7_e`: OK, pages = 18, undefined control sequences 0, undefined references 21
(all to other sections), overfull boxes > 10pt: 2 (max 30pt).

## CLOSURE (closing editor, job P7_S7_e)

Backup of the text before this pass: `paper/tex/build/scratch_close_P7_S7_e/orig_P7_S7_e.tex` (and `orig_P7_S7_e.evidence.md`).
The Ledger remark `res:P7.S7.R40.R2` had ten items (L1)-(L10). Nine are resolved by thirteen new lemmas
`res:P7.S7.R40.L20` - `L32`; one item (L10) remains, rewritten. Build: `--name P7_S7_e_close`, OK, 33 pp. (18 before),
0 undefined control sequences, 43 undefined references (all to other sections; every label is in the file or in
`label_index.tsv`), 2 overfull boxes > 10pt (max 30pt, in the old proof of L19).

### Per Ledger item

- (L1) FormCore = hypothesis (FC) of L18. Kind (4), real argument: WRITTEN (L20, L21, L22, L23, L24; sentence before L18).
  PROOF-READ: `Model.formCore`, `TS.Top.formCoreSK`, `TS.formCoreSK_of`, `TS.weyl_form_nondegenerate_global`,
  `TS.formCoreG_of`, `TS.weylPair_of`, `TS.dualWeylIn_of`, `TS.nondegK_of`, `TS.tsc_coeff_pair`, `TS.tsc_word_pair`,
  `TS.fock_pairing_row_action`, `TS.lower_triangular_over_field`, `INST.Top.sandwichLocal`, `sandwichDomain`, `sandwichZ`,
  `sandwichZp`, `unitsOfLocal`, `INST.sandwichDomain_of`, `INST.coreQp_of`, `INST.descent_over_integers`,
  `INST.ascent_domain_holds`, `PW.weylInt_of`, `PW.invariant_integral_holds` with `Om_eq_pow`, `Om_insert`, `Om_int`,
  `Pstep_int`, `norm_pow_log_div_choose` (whole file InvInt.lean), `PW.Om_rec`, `Om_E`, `Om_vanish`, `cc_rec`,
  `E_Om_apply`, `E_Pstep_apply` (InvInv.lean lines 160-345; `lower_kill` first 15 lines; the rest of the file by its
  declaration list).
  STATEMENT-READ: `FormCore`, `TS.FormCoreG`, `FockRRowAct`, `FockRWordAdj`, `FockRRowDivAdj`, `HWNorm`,
  `FockPairingHighestWeight`, `GradedWeylDivisibility.CoeffWord`, `wordOf`, `LowerTri`, `transposeWord`, `idFrame`, `hw`,
  `rowDiv`, `applyWord`, `TS.LowerTriK`, `WeylPair`, `DualWeylIn`, `NondegK`, `INST.sExp`, `LBound`, `PrimeToPUnits`,
  `SandwichZp`, `SandwichZ`, `SandwichDomain`, `SandwichLocal`, `Spread`, `SpreadTop`, `SpreadSquare`, `RowGlOne`,
  `RowGlDiv`, `SwpWt`, `SwpPol`, `SwpInt`, `CoreQp`, `DescentZ`, `AscentDomain`, `PW.WeylInt`, `LatData`, `IsoW`,
  `DeltaLat`, `HasLatBasis`, `GlRel`, `Om`, `Pstep`, `InvOp`, `homAct`, `DivStable`, `HomLat`, `ZpClosed`, `InvInv`,
  `InvNat`, `InvInt`, `HomRel`, `HomDiv`, `HomTrace`, `SchurTrace`, `GM.DimensionMonotonicity.GlW` (all fields), `IsWt`,
  `IsHW`, `FinW`, `gS`, `Stable`, `PW.wl_transport`, `Om_comm_S`, `diag_comm_omega`.
  NOT read: the proofs of `TS.fock_pairing_highest_weight_proof`, `TS.coeffWord'`, of `SchurTrace`, `PW.wl_key`,
  `wl_transport`, `INST.spread_top_holds`, `spread_square_holds`, `cor_W_le_iso`, `cor_delta_le`, `cor_latData`,
  `dsc_denominator`, `dsc_approx`, `dsc_divide`. For these steps the text gives its own complete arguments (INFERRED
  route, checked against the statements): L20(c) (pairing with the highest weight vector, via the standard basis),
  L20(d) (the coefficient word), L22 Steps 1-3 (trace formula; the highest-weight facts are cited from Humphreys),
  L23 Step 1 (weights of nabla, identification of Iso and Delta) and Step 2 (descent).
  Notes. L20(c) is stated for every field (Lean: CharZero); L22 omits the unused hypothesis `LatData.basis` (said in
  the proof) and `finW` (automatic for finite-dimensional W); L21(a) is the Lean `InvInv` for a list of distinct indices.
- (L2) FlatTop and (L3) FlatHH. Kind (4): WRITTEN as one lemma L31 for a general system of flat letters, with the two
  cases (Top), (Pairs) in the preceding paragraph. PROOF-READ: `Model.flatTop`, `Model.flatHH`, `Pf14.edgePlane` (first
  clause), `Model.edgePlane`. STATEMENT-READ: `G.FlatTop`, `ColumnSystems.FlatHH`, `G.EdgePlane`, `IsFlat`, `letterWt`,
  `flatLetters`, `hhLetters`, `hhDegs`, `InA`, `InWj`, `InWjRg`, `liftSubst`, `sigMat`, `matQ`, `Pol`, `Model.thF`, `Th0`,
  `Lin`, `Aa`, `Nv`, `kapR`, `VS`, `Mx`, `lb_D`, `gen_equiv`, `gen_A`, `gen_R` (statement and first lines), `tens_Le`,
  `tensor_lattice_twist_eq`. NOT read: the proofs of `gen_equiv`, `gen_A`, `gen_R` (`key_iff`), `tens_Le`; `hhDeg` (taken
  from the referee-checked ledger text); the objects `VHH`, `HHL`, `ReHH`, `AHH` were identified through the proof of
  `flatHH` (`hV : VS .. = VHH := rfl`, `hA : Avec = AHH`), not unfolded. The text's proof uses the same map (`thF`:
  Theta = Th0 o Lin(Aa(h_s^{-1}))) and verifies the lattice identities directly (INFERRED route for the verifications).
- (L4) FilteredProjectionCriterion. Kind (2)+(3): WRITTEN as L32 (complete reducibility and highest weight theory cited
  from Humphreys; the rest short arguments). PROOF-READ: `Joints.joint_types_corollary_sentences`, `F6.c1`, `F6.c2`,
  `F6.ellOf_le`, `F6.c3`, `F6.c8`, `F7.proj_eq_sum`, `F7.sys_of`, `F7.big_preserves`, `F7.comm_big`, `F7.cross_preserve`,
  `F7.ellWt_le`, `F7.clause4`, `clause5`, `clause6`. STATEMENT-READ: `tableLineDegreeFive.FilteredProjectionCriterion`,
  `jointComp`, `G.IsIsoProj`, `isoSub`, `IsHWV`, `Umon`, `ellOf`, `wtsOf`, `rootW`, `degIn`, `glAct`, `divPow`,
  `divPowMono`, `fock`, `multideg`, `UniformizedDVR`, `AdmissibleDVR`, `N0`, `deF`, `ellWt`. NOT read: `isoDecomp`,
  `glAct_pow_eq_factorial_divPow`, `fock_form_contravariant`, `polynomial_weight_difference_le` (the text proves the
  weight bound directly).
- (L5) adm22 clauses 2, 6-9. Kind (4) (elementary p-adic arguments): WRITTEN as L30. PROOF-READ: `coarse_units_lemma`,
  the wrappers `F3.*`, `F4.binomDecay_of_dec`, `F4.binomial_decay_unit_factor`, `_inv`, `binomial_decay_second_factor`,
  `F5.binomial_basis_approximation`, `F5.dec_of_binomDecay`, `GLWeightTheory.hDec_of`, `hdU_proved`, `mah_unitFn_half`.
  STATEMENT-READ: `adm22`, `plog`, `BinomDecay`, `mahlerCoef`, `VGe`, `harm`, `HdU`, `binomial_expansion_coeff_padic_dvd`,
  `unit_product_eq_choose`, `choose_shift_binomial_expansion`, `F1.plog_mul`, `F1.plog_prod`. NOT read:
  `F2.padic_log_unit_factor_series` (body), `mah_inv`, `mah_running`, `mah_one_add`, `asm_multi`, `asm_q_ge`. The text's
  proof follows the same chain (du_rho is a binomial coefficient whose Mahler coefficients are divisible by p^l; inverse;
  running product; Newton expansion) with its own estimates, which give the decay rate 1 for du and 1/2 for cu (the
  formalization: 1/2, weakened to 1/4). `dUnit` itself was not unfolded (its closed form is `unit_product_eq_choose`;
  statement of clause 8 as in the referee-checked ledger).
- (L6) flipOneThree.adm5: kind (4), WRITTEN as L27 with L26. PROOF-READ: `saturated_restriction_holds`,
  `KP.sizes_bound_of_log_estimates`, `KP.top_right_division_lift`, `KP.lift_of`, `KP.residue_span_lift_bideterminant`.
  STATEMENT-READ: `adm5`, `HB`, `chiB`, `g0r`, `evalG`, `KP.TopRightDivisionDomain`, `TopRightCancelConstant`, `PolyHB`,
  `Lift`, `RedKer`, `RedHB`, `BideterminantInHighestWeight`, `HBLin`, `HBMul`, `HBDet`, `kr_HB_of_smul`.
  NOT read: proofs of `kp1Dom`, `g0rCancel`, `polyHB`, `bidetHB`, `redKer` (arguments given in the text, L26).
- (L7) flipOneThree.adm6: kind (4), WRITTEN as L28 with L26(f). PROOF-READ: `restriction_dimension_holds`,
  `KP.lattice_count_of_highest_weight`, `KP.restriction_dimension_of_division`. STATEMENT-READ: `adm6`, `KP.sC`, `BR`,
  `Shift`, `Diff`, `FinrankHB`, `finrank_quotient_add_eq` (head). NOT read: `finrankHB_of`, `br`, `diff_of`, `shift_of`
  (the text derives them from L1(a),(d), L14(b)).
- (L8) flipOneThree.adm7: kind (4), WRITTEN as L29. PROOF-READ: `residue_division_transfer`, `cellFormula`, `res_inj`,
  `res_div`, `res_sat`, and the definitions `g00`, `CA`, `genA`, `gam`, `cW`, `cD`. STATEMENT-READ: `adm7`, `resMat`,
  `cell_pow_dvd`. NOT read: `res_coeff` (52 lines; the text's argument for (b) is the block identity
  M(X,y'g') = diag(1,y')M(X,g')), `bigcell`, `RES_eval`. (c) is proved without the formal hypothesis on the coefficients
  of F (a stronger form; said in the proof).
- (L9) CovariantDegrees.adm5 (extremal projector): kind (2), classical (Asherova-Smirnov-Tolstoy): L25, Origin C, with
  the reduction of the formal statement to the classical identities written out. STATEMENT-READ: `CovariantDegrees.adm5`,
  `G.pp`, `ppFac`, `divPowE`, `nMinus`, `NormalOrder`, `IsGLRep`, `weightSp`. NOT read: the proof
  (`ExtremalProjector.extremal_projector_statement`, dom 148).
- (L10) ColumnSystems.ExtendedClosedForm: kind (5), STILL OPEN; Ledger remark rewritten. STATEMENT-READ:
  `ExtendedClosedForm`, `admitted` (adm1..adm20 by name), `Closed`, `ExtendedAllConclusions`, `HerrExtensionClass`,
  `ExtendedKappaBound`, `PointsLemma`, `Conclusion4`, `ExtendedDichotomy`, `ExtendedModelRank`, `ExtendedOrderBound`,
  `ExtendedDigitRankBound`, `SegmentMarginBound`, `RootMultiplicityTwo`, `FreeTopRankBound`, `WindowHypotheses`, `InWin`,
  `HIext`, `CBound`, `DjHyp`, `D1num`, `rankOnDigits`, `dimMM`, `symDim`. PROOF-READ (top level only):
  `Pf.extendedClosedForm`, `extendedClosedForm_of_interfaceConditions`, `stmtEExt_of_15c`. Not unfolded: the fifteen
  admissions `CovariantDegrees.*`, `GoodShare`, `RhoGE`, `CCe`, `beHH`, `kapP`, `Kept`, `DigitsOK`, `blockRank`, `segLat`.
  The account of the conclusions in the remark is a description, not a statement; the relation of the first two
  conclusions to (A2), (A3) of `res:P7.S7.R13.L16a` is stated only as "derived from", the derivation was not read.

### B, C, D, E
- B: Scope paragraph, proposition `res:P7.S7.R40` (statement and proof) and its `\Lean` line (field table) rewritten to
  the present state; a sentence before L18 says that (FC) is supplied by L24. L18 itself is unchanged.
- C: `audit_P7_f.md` flags no proof repair for the unit. Review blocker B1: repaired for nine of the ten items. Review
  finding M2 (statement of (L10)): repaired in part (quantifier structure, hypotheses, first two conclusions; the rest
  described in words).
- D: see the closure report (`reviews/closure/P7_S7_e.closure.md`).
- E: remark R1 no longer speaks of the ledger of another unit; the header comment of the file lists L1-L32.

### DELEGATED TO THE FORMALIZATION (new pointers of this pass)
- `Formalism.InvariantFactorPaths.PW.Om_comm_S`, `Formalism.InvariantFactorPaths.PW.diag_comm_omega` - STATEMENT-READ -
  commutation of Omega_q with gl(S) and with E_zz, by induction on q from the relations.
- `Formalism.MainNotions.G.Joints.KP.hbLin`, `hbMul`, `hbDet`, `redHB` - STATEMENT-READ (definitions `HBLin`, `HBMul`,
  `HBDet`, `RedHB`) - the defining identity is linear, multiplicative and compatible with base change (2 to 27 lines).
- `Formalism.MainNotions.G.Joints.KP.bidetHB` - STATEMENT-READ - direct check on minors (14 lines).
- `Formalism.GradedWeylDivisibility.standardMonomialSpanDomain` - STATEMENT-READ - standard monomial theory in the form
  "nabla is spanned by the bideterminants" for every column degree; used together with L1(a) (classical, A.8.5).
- `Formalism.MainNotions.G.CountingStatementReduction.cell_pow_dvd` - STATEMENT-READ - a prime element which does not
  divide the denominators; the argument is given in the text.
- `Formalism.MainNotions.G.Joints.F6.c1` - PROOF-READ (2 lines, over `glAct_pow_eq_factorial_divPow`, not read) -
  computation on monomials by induction.
- Pointers to formal proofs of classical facts (not of kind (c); the classical source is cited in the same sentence):
  `Formalism.InvariantFactorPaths.PW.wl_transport` (STATEMENT-READ), `Formalism.MainNotions.G.Joints.F1.plog_mul`
  (STATEMENT-READ), `Formalism.MainNotions.G.Joints.F7.sys_of` (PROOF-READ, 5 lines over `isoDecomp`),
  `Formalism.MainNotions.G.ExtremalProjector.extremal_projector_statement` (statement `CovariantDegrees.adm5`
  STATEMENT-READ).


## AUDIT REPAIR

Audit report: `E:/Riemann Hypothesis/paper/tex/reviews/audit_FC7_01.md` (items 7 and 9). Neither corrected statement required modification.

### `res:P7.S7.R40.L20`
- **Lean declarations read**:
  - `PROOF-READ`: `Formalism.L2.G.Model.TS.fock_pairing_row_action`, `fock_pairing_divided_adjoint`, `highest_weight_norm`, `fockR_hw_norm`, `fockR_int_self_pos`, `fock_pairing_highest_weight_proof`, `hw_dom`, `hw_kill`, `eval_idFrame_hw`, `coeffWord'`, `cw_wordOf`, `cw_mem_letters`, `cw_letters_pairwise`, `cw_prod_pt`, `cw_ext`, `cwl_coeffT_Phi`, `cw_eval_Phi`, `cw_foldl_point`, `lower_triangular_over_field`, `lowerTri_of_interlaced`, `weylPair_of`, `dualWeylIn_of`, `nondegK_of`, `tsc_word_pair`, `tsc_coeff_pair`, `tsc_norm_ne`, `tsc_applyWord_mem`, `tsc_eval_map`.
  - `STATEMENT-READ`: `Formalism.L2.G.Model.TS.FockRRowAct`, `FockRRowDivAdj`, `FockRWordAdj`, `HWNorm`, `FockPairingHighestWeight`, `LowerTriK`, `Formalism.GradedWeylDivisibility.CoeffWord`, `wordOf`, `idFrame`, `LowerTri`, `dualWeyl`, `weyl`, `hw`, `SSBasis`, `StandardMonomialSpanDomain`, `hwLine`, `sSBasis`, `standardMonomialSpanDomain`.
- **What was added**:
  - Handled the boundary cases $\mathsf h\mathsf n = 0$ inline in (a) (trivial action of row matrices and words on $R[\mathbf y] = R$), (b) ($\mathrm{hw}_{()} = 1$ and $c_0 = 1$ for $\mathsf n = 0$), (c) ($\nabla_K(()) = K$, $\mathrm{hw}_{()} = 1$, $c_0 = 1$ for $\mathsf n = 0$, reducing the `L1(a)` basis argument to $1 \le \mathsf n \le \mathsf h$), (d) (unique exponent $\eta = 0$ and empty word $w_0 = 1$ for $\mathsf h\mathsf n = 0$), (e) ($\nabla_R(\nu) = R$ if $\nu = 0$ and $0$ otherwise, with unique lower-triangular exponent $\eta = 0$, reducing to $\mathsf h, \mathsf n \ge 1$), and (f) ($\Delta_{\mathsf O}(()) = \nabla_{\mathsf O}(()) = \mathsf O$, $\nabla_{\mathsf K}(()) = \mathsf K$, $c_0 = 1$, $\langle P, Q \rangle_{\mathsf K} = PQ$ for $\mathsf n = 0$, reducing to $1 \le \mathsf n \le \mathsf h$).
  - In (d) for $\mathsf h, \mathsf n \ge 1$, restricted the product in $w^{(s)} := \prod_{s < a < \mathsf h} E^{(\eta_{as})}_{sa}$ to $s < a < \mathsf h$ (matching `wordOf`, empty for $s \ge \mathsf h - 1$, in particular when $\mathsf n > \mathsf h$ and $s \ge \mathsf h$, where lower triangularity gives $\eta_{as} = 0$ for all $a < \mathsf h$ and hence $\nu_s = 0$ and $\gamma_{as} = 0$), terminating the elimination at $w^{(\min(\mathsf h, \mathsf n) - 1)}$.
  - In (e) for $\mathsf h, \mathsf n \ge 1$, aligned the deduction that an interlaced exponent is lower triangular with `lowerTri_of_interlaced` (applying the interlacing inequality at row $\alpha < \beta$ rather than at a diagonal row index, so it holds without $\mathsf n \le \mathsf h$).
  - Deleted the auditor's `Ledger` remark following the proof of `res:P7.S7.R40.L20`.
- **What remains**: Nothing (`res:P7.S7.R40.L20` is completely proved).

### `res:P7.S7.R40.L23`
- **Lean declarations read**:
  - `PROOF-READ`: `Formalism.InvariantFactorPaths.INST.Top.sandwichDomain`, `sandwichLocal`, `unitsOfLocal`, `sandwichZp`, `sandwichZ`, `sandwichModel`, `sandwichModelLocal`, `Formalism.InvariantFactorPaths.INST.sandwichDomain_of`, `coreQp_of`, `cor_delta_le`, `cor_gen`, `cor_L_div`, `spread_top_holds`, `spread_square_holds`, `spr_rowDeg_bidet`, `spr_count_le`, `spr_one_le_count`, `spr_bidet_le`, `spr_le_bidet`, `descent_over_integers`, `dsc_denominator`, `dsc_split`, `dsc_approx`, `dsc_divide`, `ascent_domain_holds`, `asc_map_weyl`.
  - `STATEMENT-READ`: `Formalism.InvariantFactorPaths.INST.SandwichDomain`, `SandwichLocal`, `UnitsOfLocal`, `PrimeToPUnits`, `SandwichZp`, `SandwichZ`, `LBound`, `sExp`, `Formalism.GradedWeylDivisibility.dualWeyl`, `weyl`, `hw`, `SSBasis`, `StandardMonomialSpanDomain`.
- **What was added**:
  - Added the inline $\mathsf n = 0$ ($\nu = ()$) check at the start of the proof ($\mathrm{hw}_{()} = 1$, words act trivially on $\mathsf O[\mathbf y] = \mathsf O$, and the column conditions are empty, so $\Delta_{\mathsf O}(()) = \nabla_{\mathsf O}(()) = \mathsf O$ and both inclusions hold), reducing Steps 1--3 to $1 \le \mathsf n \le \mathsf h$ (where $\mathsf h, \mathsf n \ge 1$, so `L1(a)` and `P5.S2.R11(c)` apply).
  - Deleted the auditor's `Ledger` remark following the proof of `res:P7.S7.R40.L23`.
- **What remains**: Nothing for `res:P7.S7.R40.L23` (the pre-existing unit-level `Ledger` remark `res:P7.S7.R40.R2` for `Loc8.p15` is untouched).

### DELEGATED TO THE FORMALIZATION
- None added in this pass (all missing boundary cases and index bounds are proved directly inline).

## CLOSURE (PASS 2)

Pass-2 resolution of Ledger remark `res:P7.S7.R40.R2` (item `(L10)`, `Formalism.MainNotions.ColumnSystems.ExtendedClosedForm` / `Loc8.p15`). Because the transitive dependency cone of `Formalism.MainNotions.ColumnSystems.Pf.extendedClosedForm` has 3,875 declarations (2,712 under `Formalism/SharpRestriction/GrowthBounds/`), this pass fully unfolded the definitions (`res:P7.S7.R40.D1`, `res:P7.S7.R40.D2`), stated the extended closed form (`res:P7.S7.R40.L33`), proved the complete five-stage top-level reduction chain (`res:P7.S7.R40.L34`–`res:P7.S7.R40.L38`) down to the three deep internal sub-cones, updated `res:P7.S7.R40`, and shortened `res:P7.S7.R40.R2` to record only those three internal sub-cones. Build: `build_section.py ... --name P7_S7_e_close`, OK, 48 pp. (33 before Pass 2), 0 undefined control sequences, 44 undefined references (all to other sections), 0 multiply defined labels.

### Lean declarations read (Pass 2)

- **STATEMENT-READ**: `ColumnSystems.lean` (`Loc`, `D1num`, `HI`, `CBound`, `DjHyp`, `aux_3`, `Conclusion2`, `PointsLemma`, `symDim`, `dimMM`, `digitBlock`, `rankOnDigits`, `Conclusion4`, `DegreeDichotomy`, `ModelLatticeRank`, `OrderBoundDigits`, `adm1`–`adm20`, `admitted`, `ExportAllConjugates`, `Closed`, `WindowHypotheses`, `InWin`, `HIext`, `HerrExtensionClass`, `ExtendedKappaBound`, `ExtendedDigitRankBound`, `ExtendedDichotomy`, `ExtendedModelRank`, `ExtendedOrderBound`, `SegmentMarginBound`, `RootMultiplicityTwo`, `FreeTopRankBound`, `ExtendedAllConclusions`, `ExtendedClosedForm`), `CovariantDegrees.lean` (all 20 classes), `StatementOfDegreeAndBound.lean`, `ConclusionA2.lean` (`HyperplaneRank`), `ObjPol.lean` (`DigitClassL`, `LiftLetters`, `liftSubst`, `InWj`, `InA`, `InWjRg`, `ratPlane`, `cUnit`, `dUnit`), `ObjSeg.lean`, `ObjBridge.lean`, `BinomialRatio/CountDefs.lean`, `BinomialRatio/RankDefs.lean`, `BinomialRatio/ThresholdLowerBounds.lean` (`std_of`), `CoarseMultiplicity/RestBlockForm.lean`, `CoarseMultiplicity/CoarseMultiplicityAtIdentity.lean`, `StandardPolynomials/ColsDef.lean`, `StandardPolynomials/PreDef.lean`, `StandardPolynomials/TCoreDef.lean`, `StandardPolynomials/ColGen.lean`, `CoarseMultiplicity/Loc4DivOf.lean`.
- **PROOF-READ**: `StandardPolynomials.lean` (`extendedClosedForm`, `extendedClosedForm_of_interfaceConditions`), `StandardPolynomials/RestAssumptionsOfThreeInterfaces.lean` (`LvDat.exists_std`, `psi_facts`, `facSysAt_of`, `restFacSys_of`), `StandardPolynomials/LatticeLeSpanPsiImage.lean` (`lattice_le_span_psi_image`, `xiSpan`, `genSet_le`, `symFam_span`, `restAsmRT_of_facSys`), `CoarseMultiplicity.lean` (`stmtEExt_of_15c`, `stmtEExt_of_rawTail1`, `restForm`, `witt_identification_of_admitted`), `CoarseMultiplicity/RestRawTail1Of.lean` (`restRawTail1_of`, `kSkey`, `kWkey`, `locC`, `locR`, `IsFac.mul`), `CoarseMultiplicity/KeyOne.lean` (`liftSubst_one_X`, `key3One_S`, `key_lift_identity_lower`, `loc4One`, `third_key_of_order`, `local_fourth_of_order`), `CoarseMultiplicity/KeyMinorDvd.lean` (`key_pow_dvd`, `kS_ord`, `key_minor_dvd`, `kW_ord`, `key3Ord`), `CoarseMultiplicity/Loc4ResOfLine.lean` (`loc4Res_of`, `resPowAt`, `resTelAt`), `CoarseMultiplicity/PsiRes0Ne.lean` (`psiRes0_ne`, `resLineAt`, `loc4Res`), `CoarseMultiplicity/BFFinal.lean` (`restForm_of_oplus`), `CoarseMultiplicity/OPlusAtOf.lean` (`oPlusAt_of`, `restOPlus`), `CoarseMultiplicity/Beyond44OfRestRawTail.lean` (`beyond44_of_restRawTail`), `CoarseMultiplicity/Lemma44IdentityOfRawTail.lean` (`ssg_int`, `t44`, `lemma44_at_body`, `lemma44_identity_of_raw_tail`), `CoarseMultiplicity/PairedLiftAtOfIdentity.lean` (`testFlatAt1`, `srcHalf1_of`, `paired_lift_at_of_identity`, `paired_lifts_of_identity`), `BinomialRatio.lean` (`stmtEExt_of`, `closed_extendedAllConclusions`, `dimYAt_of_adm`, `extended_fourth_of_upper_bound`), `BinomialRatio/ExtendedStatementOfParts.lean` (`closed_of_rests`), `BinomialRatio/CoarseDegreeAlternative.lean` (`sg_le_of_std`), `BinomialRatio/TopDegreeLeTwoB.lean` (`ord_all`), `BinomialRatio/FinrankTensor.lean` (`dimHH_of`, `rank_alternative_lower`), `BinomialRatio/RankOnDigitsCast.lean` (`blockRank_cast`, `rankOnDigits_cast`, `restUp_of`, `restLow_of`), `BinomialRatio/CardEqChainSum.lean` (`dimY_of`), `BinomialRatio/StWeyl.lean` (`numBranch_of`, `stWeylAt`), `BinomialRatio/ChainDim.lean` (`finrank_Pol`, `chainDim_of`), `BinomialRatio/PartnersFactorsOfKernelSmith.lean` (`blockDiag_of_smith`, `rank_le_of_ker`, `countSmithAt_of`, `kerSmithAt_of`, `bilinAt_all`, `partners_factors_of_smith_bases`).
- **D-independence check**: All twenty predicates `adm1`–`adm20` in `Formalism.MainNotions.CovariantDegrees` and all ten conclusion predicates in `ExtendedAllConclusions` take `_D : Formalism.BasicNotions.D7` as an unused argument.
- **Sibling cross-file check (`P7_S7_f.closure.md`)**: Verified `Model.ten_basis` and `DualHeightBasis` (`L4`, `L5`) do not assert the lower bound $\pi_I \ge \rho \sum \lambda_{s,m}$; `L4` and `L5` remain untouched.

### DELEGATED TO THE FORMALIZATION (new pointers of Pass 2)
- `Formalism.MainNotions.ColumnSystems.Pf.std_of` — `STATEMENT-READ` (200 lines, dom=4) — algebraic derivation of the standard window inequalities from `(W)`, `(CB)` and the threshold $T_2$.
- `Formalism.MainNotions.ColumnSystems.Pf.ord_all` — `PROOF-READ` (`TopDegreeLeTwoB.lean`) — direct summation of per-segment order bounds over kept blocks (`C7`).
- `Formalism.MainNotions.ColumnSystems.Pf.rank_alternative_lower` — `PROOF-READ` (`FinrankTensor.lean`) — product of per-segment rank lower bounds with `(Adm3)`/`dimHH_of` and Bernoulli's inequality (`C6`).
- `Formalism.MainNotions.ColumnSystems.Pf.loc4Div_of`, `Formalism.MainNotions.ColumnSystems.Pf.loc4Ord_of` — `STATEMENT-READ` (`Loc4DivOf.lean`, `LiftSubstStart.lean`) — lifting vanishing mod $\varpi$ of `locR` to $\varpi$-divisibility in `InWjRg`.
- *(Internal proof-step citations via `\LeanRef` in `L35`–`L38`, each `PROOF-READ` or `STATEMENT-READ` in the list above, linking named mathematical steps in the text to their exact formalizations: `numBranch_of`, `stWeylAt`, `dimY_of`, `chainDim_of`, `rankOnDigits_cast`, `bilinAt_all`, `kerSmithAt_of`, `blockDiag_of_smith`, `restKeptBL`, `ssg_int`, `lemma44_identity_of_raw_tail`, `beyond44_of_restRawTail`, `testFlatAt1`, `srcHalf1_of`, `paired_lift_at_of_identity`, `key_pow_dvd`, `key_minor_dvd`, `key3Ord`, `key3One_S`, `key_lift_identity_lower`, `resPowAt`, `psiRes0_ne`, `resLineAt`, `loc4Res`, `loc4One`, `third_key_of_order`, `local_fourth_of_order`, `restRawTail1_of`, `LvDat.exists_std`, `psi_facts`, `facSysAt_of`, `restFacSys_of`, `lattice_le_span_psi_image`, `xiSpan`, `genSet_le`, `symFam_span`, `restAsmRT_of_facSys`.)*

## PASS 2 REFEREE

Referee report: `E:/Riemann Hypothesis/paper/tex/reviews/closure/P7_S7_e.referee2.md`.
- **Lean declarations checked (`rhq.py sig`/`src`/`file`)**: `ColumnSystems.ExtendedClosedForm`, `admitted`, `adm1`–`adm20`, `ExtendedAllConclusions`, `Closed`, `CovariantDegrees.adm1`–`adm3`, `adm5`, `ValuationLemmaField`, `AutomorphicSideConclusion`, `DefiniteRankOne`, `RotatedSumBound`, `PathWeightComponents`, `ConclusionB3`, `CoefficientDependence`, `CanonicalTranslateJetIdentity`, `UnitFunctionExpansion`, `FactorialUnitDecomposition`, `DegreeTruncationLemma`, `DerivativeValuationBound`, `DerivativeDigitExpansion`, `TrueDerivativeDigitClass`, `HyperplaneRank`, `ObjPol.*` (`KKc`, `KKstate`, `letG`, `powSubst`, `polWts`, `FF`, `UniformizedDVR.SqP`, `sigPow`, `DigitClassL`, `IsGLRep`, `divDer`), `ObjSeg.*` (`RhoGE`, `FactorsLE`, `CCe`, `CCe'`, `beHH`, `DigitsOK`, `blockOrd`, `vO`), `UnramifiedQuadraticSetting`, `Pf.closed_extendedAllConclusions`, `std_of`, `ord_all` / `SegHyp.seg_ord`, `rank_alternative_lower`, `numBranch_of`, `dimY_of`, `chainDim_of`, `rankOnDigits_cast`, `partners_factors_of_smith_bases`, `RestUp`, `RestLow`, `PartnersToFactors`, `RestLift`, `RestPairLift`, `PairLift.liftVecAt_of`, `RestSmith`, `SmithData`, `RawTailBody`, `IsCleanAwayFromPlane`, `ordFam`, `FormAt`, `zTen`, `TestFlatAt1`, `srcHalf1_of`, `paired_lifts_of_identity`, `key3Ord`, `loc4Res`, `restRawTail1_of`, `kSkey`, `kWkey`, `locC`, `locR`, `ColSys`/`ColsAt`/`RestCols`, `PreAt`/`RestPre`, `LvDat`/`TCoreAt`/`RestTCore`, `colGens`/`FacSysAt`, `restFacSys_of`, `restAsmRT_of_facSys`, `restCols`, `restPre`, `restTCore`, `blockRankAt`, `restTail_of`, `upper_count_of_top_rows`, `restCountLow_of`, `smithAt_all`, `restForm_of_oplus`, `testFlatAt1`, plus all 42 Pass 2 `\LeanRef` pointers.
- **Repairs applied in `P7_S7_e.tex`**:
  1. `res:P7.S7.R40.D1`: removed broken `\cref{res:P7.S7.R31}` and unfolded `KK_c` and `powSubst_z` directly (`ObjPol.lean`); fixed `(Adm4)` `polWts` precision, `(Adm12)`/`(Adm13)` $p$-integrality and factorial-product binomial approximations, and `(Adm14)` $\gamma_l\in\Z$, commutative ring $R$, $P_k\ge 1$.
  2. `res:P7.S7.R40.L34`: clarified existential $H$ in $\mathcal T(P)$; defined $\mathrm{be}$ and $E_0/a+Q/a$ absorption in `(a)` (`C5`), defined $R$ and summarized `seg_ord` in `(a)` (`C7`), and treated $n=0$ and $M:=(I+\varpi N)^{-1}\operatorname{diag}(u_J)$ in `(c)`.
  3. `res:P7.S7.R40.L36`: fixed `clean at (g,o)` from $\varpi^{\floor{2o}_+}F$ to $\varpi^o F$ (`IsCleanAwayFromPlane`), and fixed `FormAt` from $P^{I,1}-\mathrm{symFam}$ to $P-\mathrm{symFam}$ (`RestBlockForm.FormAt`).
  4. `res:P7.S7.R40.L37`: clarified $\theta_{\mathsf S,0}:=\theta_{0,0}$ in the cyclic product of `(b)`.
  5. `res:P7.S7.R40.L38`: moved universal quantifiers `(X,\mathsf O,w,\mu,n,\beta)` inside `(i)`–`(iii)`, dropped spurious `(L37)` hypotheses, fixed `(i)` `RestCols` from $\exists 0\ne G_j$ to $\forall y$ (`ColsAt`) and updated `(a)` proof accordingly, and fixed `(iii)` `RestTCore` truncated differences and missing `Pol_{\mathsf K}` hypothesis (`TCoreAt`).
  6. `res:P7.S7.R40.R2`: removed already-proved `partners_factors_of_smith_bases` from open items and corrected `restCountLow_of''` to `restCountLow_of`.
- **Build**: `build_section.py ... --name P7_S7_e_g`: OK, 49 pp., 0 undefined control sequences, 0 multiply defined labels, 43 undefined references (all in `label_index.tsv`; `missing_crefs = []`).




## AUDIT REPAIR (job R1_P7_S7_b+2)

Audit report: `E:/Riemann Hypothesis/paper/tex/reviews/audit_C2P7_c.md` (unit `res:P7.S7.R40.L34`). The corrected statement (hypothesis $\mathcal T(\mathrm{Rk})$ removed from (c)) was confirmed against `closed_extendedAllConclusions` and left unchanged.

### `res:P7.S7.R40.L34`
- **Lean declarations read**:
  - `PROOF-READ`: `Formalism.MainNotions.ColumnSystems.Pf.closed_extendedAllConclusions` (no Rk hypothesis; uses `restExt_of restRk ...`), `restRk`, `rkAt_all` (the setting, `HIext` and `CBound` hypotheses are introduced and unused), `finrank_segLat`, `finrank_lattice`, `finrank_pi_supp`, `TransportedAlt.mono`, `thr_std`.
  - `STATEMENT-READ`: `Formalism.MainNotions.ColumnSystems.Pf.RestRk`, `RkAt`, `Lj`, `rkj`, `kf_kept_finite`; `Formalism.MainNotions.G.segLat`, `segRank`, `blockRank`; `Formalism.MainNotions.G.CountingStatementReduction.RestRk`, `restRk_proved`.
- **What was added**: in the proof of (c), a proof of $\mathrm{Rk}$ ($\rk_{\mathsf O}\mathbf L_j(m_0)=\mathrm{srk}_j(m_0)$), valid for every $X$, setting, $j<\mathsf S$ and all constants: $X$ with the setting, segment index $j$ and margin $m_0(C_m)$ is a local segment instance (`res:P7.S7.R21.L1`; window extensions do not enter `R21.L3`/`R21.L4`), its segment lattice at the top inputs of segment $j$ and last input $a_{\mathsf T}(\theta_{j+1})$ is $\mathbf L_j(m_0)$, and `res:P7.S7.R21.L7`(c) gives the rank identity (same argument as `finrank_segLat`: rank of a lattice spanning a finite-dimensional space, finitely many kept blocks). Deleted the Ledger remark `rem:P7.S7.R40.L34.ledger`.
- **Consequential edit**: item (4) of the unit Ledger remark `res:P7.S7.R40.R2` ("Also open: the rank identity Rk ... see `rem:P7.S7.R40.L34.ledger`"), added by the same audit, was removed: it referred to the deleted remark and recorded as open what is now proved. The remark `res:P7.S7.R40.R2` itself and its items (1)-(3) are unchanged.
- **What remains**: nothing for `res:P7.S7.R40.L34`.
- **Build**: `build_section.py ... --name P7_S7_e_rep`: OK, 50 pp., 0 undefined control sequences, 0 multiply defined labels; 20 distinct undefined references, all labels of other files (in `label_index.tsv`).

## EDITORIAL, 2 DEC 2026 (job ED7_b)

- **Appendix A cited** (7 entries of the brief, all used here; each checked against the place of use):
  - `res:A.6.22` (Schur polynomials at (1,...,1), Pieri): proof of `res:P7.S7.R40.L15`. Encoding paragraph: st(lambda) = s_{lambda-lambda_{n-1}}(1^n) by the tableau formula, \cref{res:A.6.22}~(a). Part (a): s_theta(1^n) = Wy(theta) for partitions with at most n parts, \cref{res:A.6.22}~(a) (product formula; same product as Wy) with "cf. the Weyl dimension formula, \cref{res:A.6.7}"; the reference "Macdonald, I.3, Example 4" dropped. Part (c): Pieri's rule \cref{res:A.6.22}~(b) in m+1 variables (its horizontal strips mu_1 >= theta_1 >= mu_2 >= ... are the paper's strips (nu,mu)), and h_b(1^{m+1}) = binom(b+m,m) is \cref{res:A.6.22}~(c) with N=m+1; "Macdonald, I.(5.16)" dropped.
  - `res:A.8.17` (c),(d) and `res:A.10.10` (a),(b) (strict p-rings, Witt vectors): proof of `res:P7.S7.R40.L16`, replacing "Serre, Local Fields, II, Sec. 5, Theorem 3 and Proposition 10". W is a complete DVR with uniformiser p and finite (perfect) residue field, hence a strict p-ring; W(F_{p^{n'}}) is strict; existence, uniqueness and bijectivity of the lift of the residue isomorphism, and uniqueness used for sigma.phi = phi.F, are A.8.17 (c),(d), equivalently A.10.10 (b) with (a) for the Witt Frobenius. Both entries cited because they duplicate each other (see the report).
  - `res:A.6.20` (a): proof of `res:P7.S7.R40.L22`, Step 1 (X finite-dimensional, sum of weight spaces with integral weights; irreducibility of U_h, U_h cap V_lambda = Q_p h, weights below lambda, d_lambda independent of h), with k=Q_p, s=1, N=n, and "for n=0, U_h = Q_p h"; the reference to Humphreys dropped.
  - `res:A.6.20` (b) (locally finite modules): proof of `res:P7.S7.R40.L32`, paragraph "Decomposition": K[y] is the direct sum of the finite-dimensional stable spaces Pol_d, each a sum of weight spaces, so A.6.20 (b) with k=K, s=1, N=n gives K[y] = (+)_lambda Iso_S(lambda), Iso_S(lambda) being the submodule generated by the highest weight vectors of weight lambda as in the entry; "Humphreys, loc. cit." dropped.
  - `res:A.6.21` (extremal projector): proof of `res:P7.S7.R40.L25`: the second claim is now cited as "in the form \cref{res:A.6.21} (with k=K, N=n, V=V'; for n=0 the sum is 0)"; the derivation from the Asherova--Smirnov--Tolstoy form is kept as an outline; the bibliographic block (Asherova--Smirnov--Tolstoy, Zhelobenko, Molev) dropped, the entry carries it. The entry has exactly the hypotheses of L25 (finite-dimensional, integral weights, c_ab >= 1, normal order, T' >= dim V, binomial normalisation) for N >= 1; n = 0 is trivial.
  - `res:A.8.16` and `res:A.10.11` (p-adic logarithm on 1+pZ_p): proof of `res:P7.S7.R40.L30` (a), replacing "Koblitz, ..., Chapter IV"; the LeanRef to plog_mul is kept. Both entries state convergence, multiplicativity and the finite product formula on 1+pZ_p, which is what (a) uses (the factors 1+Pi/y lie in 1+pZ_p).
- **Requests (list B).**
  - P7_S7_f pass 1, R40.R2 item (L2) "flat models at the top": obsolete; R40.R2 has no such item, flatness at the top is `res:P7.S7.R40.L31` (Top), proved here.
  - P7_S7_f pass 1, lower bound pi_I >= rho sum_s lambda_{s,m} in the statement of L4 (and the bound on ord in L5): not applied. Lean read: `Formalism.L2.G.Model.ten_basis` (sig): its conclusion is only `forall i, pi i <= Ar r lam0` and the span identity; the statement of `DualHeightBasis` (L5) likewise has no such bound (as P7_S7_e pass 2 found). P7_S7_f pass 2 cites the construction in the proof of L4 instead. Obsolete.
  - P7_S7_f pass 1 and pass 2, R40.R1 sentence on the plane-counting theorem: the sentence stays correct; a cross-reference added: "...on which its proof rests; the plane-counting theorem is \cref{res:P7.S7.R33.L14}" (L14's Lean line carries `plane_count_theorem_with_constants` and `SelectionLemmas.Pf.secondPartClosed`, the field `Loc6.p39B`). Applied (remark, not a numbered statement).
  - P7_S7_g pass 1, revisit (L3) of R13.Ledger if the extended closed form and the extremal projector are closed: already satisfied here; the extremal projector is proved (L25), the extended closed form stays open in R40.R2, which says so; (L3) of R13.Ledger in P7_S7_g is current.
  - P7_S8 pass 1, (GC): obsolete (unfolded in `res:P7.S8.R08.D1`, (L1)--(L3) proved in P7_S8).
  - P7_S7_g pass 2, register labels in label_index.tsv: not for this file.
  - P7_S7_g pass 2, (L3) depends on the three open sub-cones recorded in R40.R2: already satisfied (R40.R2 records them).
- **Printed statements changed:** none.
- **Build:** `build_section.py ... --name P7_S7_e_ed2`: OK, 50 pp., 0 undefined control sequences, 0 multiply defined labels; 61 undefined references (labels of other files; every cited label exists in some section file).


## CLOSURE (PASS 3)

Pass-3 resolution of the single remaining Ledger remark `res:P7.S7.R40.R2` (the three internal sub-cones of `Formalism.MainNotions.ColumnSystems.Pf.extendedClosedForm` / `Loc8.p15`, covering ~2,100 declarations across `BinomialRatio/`, `CoarseMultiplicity/`, `FrobeniusPaths/`, and `StandardPolynomials/`). Backup of the pre-Pass-3 files: `E:/Riemann Hypothesis/paper/tex/build/scratch_close3_P7_S7_e/orig_P7_S7_e.tex` and `orig_P7_S7_e.evidence.md`.

### Per Ledger item

- **`res:P7.S7.R40.R2` item (1) — Combinatorial counting and Smith-kernel sub-cone (`BinomialRatio/`, ~450 declarations):** Kind (4) real argument + kind (2) classical (`res:A.3.4`, Smith normal form over a PID): CLOSED via `res:P7.S7.R40.L39` (block rank decomposition, saturation, and orthogonal DVR bases) and `res:P7.S7.R40.L40` (chain upper bound, exponential tail of non-kept pairs, and chain lower bound).
  - **PROOF-READ:** `blockRankAt`, `blockRankAt_of`, `restInj`, `tau_inj`, `ell_eq_tau`, `ppi_base`, `eExp_inj`, `ltot_inj`, `bb_coeff`, `fg_inter`, `blockFG_all`, `smith_block`, `smithData_seg`, `smithAt_all`, `restSmith`, `partners_to_factors_holds`, `upper_count_of_top_rows`, `top_rows_bound_holds`, `restSTopRows_of`, `restCountUp_of_STop`, `restCountUp_of_rows`, `restCountUp_of`, `countUp_of`, `restMatchUp_of`, `matchUp_of`, `wtBound_of`, `restPairFacts_of`, `nk_vi`, `brk_core`, `bracket_of`, `restBracket_of`, `nk_core`, `notKeptWt_of`, `restNotKeptWt_of`, `pairCount_of_std`, `restPairCount`, `tail_core`, `tail_num`, `tail_of`, `restTail_of`, `kept_blocks_holds`, `kept_blocks_of_S_line`, `kept_blocks_of_three_lines`, `kept_blocks_of_kept_pairs`, `kept_blocks_of_parts`, `kept_block_at_of_pair_level_chain_threshold`, `kept_pairs_of_three_lines`, `kept_pair_of_three_lines`, `matchLow_of`, `restMatchLow_of`, `restMatch_of`, `cl_hockey_low`, `cl_sd_margin`, `countLow_of`, `restCountLow_of`, `restCountLow_of'`, `restCountLow_of''`.
  - **STATEMENT-READ:** `TransportedAlt`, `BlockRankAt`, `RestCountUp`, `RestCountLow`, `RestTail`, `RestLift`, `RestPairLift`, `sdXi`, `kLetters`, `pairMap`, `muOf`, `fstOf`, `Formalism.InvariantFactorPaths.KP.smithPairing`, `restFirstRows_of`, `srcInjAt`, `coarse_degrees_large_holds`, `restNUp`, `kept_levels_hold`, `kept_thresholds_hold`.
- **`res:P7.S7.R40.R2` item (2) — Orthogonal block form and flat-model duality sub-cone (`CoarseMultiplicity/` and `GLWeightTheory`, ~900 declarations):** Kind (4) real argument: CLOSED via `res:P7.S7.R40.L39`(b) (saturation `satAt`/`sat_block`), `res:P7.S7.R40.L41` (end-order bound `restOPlus`, block separation `sep`/`orthAt`/`ioFockAt`, Euler--binomial threshold shift `cth_SSt`/`op_SSt`/`gThetaAt`, factorial unit decomposition `lemma_five_two_first_holds`, and single-block Fock congruence `restBlockForm_of`), and `res:P7.S7.R40.L42` (orthogonal block form `restForm` and flat-model duality `testFlatAt1`).
  - **PROOF-READ:** `satAt`, `sat_block`, `restOPlus`, `oPlusAt_of`, `ioFockAt`, `sep`, `orthAt`, `tie_mem`, `cth_gen`, `cth_SSt`, `op_SSt`, `gThetaAt`, `Formalism.MainNotions.G.GLWeightTheory.lemma_five_two_first_holds`, `unit_function_mahler_decay_of`, `coarseMultAt_of`, `kapNumAt_of`, `restKapNum_of`, `kapAt_of`, `factAt_of`, `blockFormAt_of`, `restBlockForm_of`, `restForm`, `restForm_of_oplus`, `symbol_form_of_block_parts`, `symbol_form_of_orthogonality`, `restForm_of'`, `formAt_of`, `prodAt`, `symPolAt_of`, `restSymPol_of`, `intAt`, `numAt`, `zProdAt`, `testFlatAt1`, `testFlatAt`, `TF.multDiv_kapFl`, `TF.sandwich`, `TF.FD_HL`, `TF.FD_edge`, `TF.Xi_CC`, `TF.pairing`.
  - **STATEMENT-READ:** `OPlusAt`, `BlockFormAt`, `RestBlockForm`, `RestForm`, `TestFlatAt1`, `lgSeg`, `facSeg`, `zSeg`, `Nblk`, `vLEO_iff`, `dvdAt`, `homAt`, `eigAt`, `trueDegAt_of`, `segVars_disj`, `shift_mem`, `TF.XiH`, `TF.lift_one`, `paired_lifts_of_identity`.
- **`res:P7.S7.R40.R2` item (3) — Column-polynomial interface theorems (`FrobeniusPaths/` and `StandardPolynomials/`, ~750 declarations):** Kind (4) real argument: CLOSED via `res:P7.S7.R40.L43` (lifted column order `lifted_column_order` and congruence `lifted_column_congruence` for canonical translate jets), `res:P7.S7.R40.L44` (`restCols`), `res:P7.S7.R40.L45` (`restPre`), and `res:P7.S7.R40.L46` (`restTCore`).
  - **PROOF-READ:** `Formalism.MainNotions.LemmaBAlt.step1`, `mkTS`, `Ord_main`, `lifted_column_order`, `lift_KKc`, `Inv_main`, `lifted_column_congruence`, `restCols`, `colsAt_of`, `GenusGluing.column_numerics_holds`, `GenusGluing.m1num_of_std`, `GenusGluing.ph_seg`, `colFac`, `col_sym_eq`, `restPre`, `preAt_of`, `restRoom`, `room_of_std`, `lemmaRData`, `column_polynomial_covector_zero`, `soft_height_bound_segment_power`, `softHseg`, `softMk`, `cleaned_product_order_family_eq`, `restTCore`, `restNumCore`, `numCore_of_std`, `restSegCore_of_num`, `segCoreAt_of_num`, `ycond_mEps`, `ycond_pairs`, `restTCore_of_seg`, `tcoreAt_of_seg`.
  - **STATEMENT-READ:** `ColOK`, `NmH`, `SgVanish`, `condUS`, `nomL`, `abelian₂`, `column_kernel_components_integral`, `ColSys`, `ColsAt`, `RestCols`, `PreSys`, `PreAt`, `RestPre`, `GenusGluing.Kprod_seg`, `GenusGluing.dKsum_seg`, `hKey`, `hTop`, `EhatT`, `fMk`, `oMk`, `multMk`, `std_eq`, `multidegree_sum_eq_target_degrees`, `order_sum_eq_order_family`, `tcx_room`, `rowInc_le`, `tg_mono_split`.
- **Consequential edits:** Aligned $\mathcal T(P)$ in `res:P7.S7.R40.L34` with Lean's `TransportedAlt` (which is required by $C_0\ge 880$ in `L40`(b), $C_m\ge 13$ in `L36`(b), $C_m\ge 17$ in `L41`(c), and $C_{E1},C_{E2}\ge 17$ in `L45`); added the assembly proof to `res:P7.S7.R40.L33`; added the cross-reference to `L42`(b) in `L36`(b)'s proof; updated `Scope`, the pre-`D1` paragraph, and `res:P7.S7.R40`; converted `res:P7.S7.R40.R2` from `[Ledger]` to `[Note]` retaining `\label{res:P7.S7.R40.R2}` so cross-file references in `P7_S7_g.tex` and `P16_S13_a.tex` remain valid with 0 dangling references.

### DELEGATED TO THE FORMALIZATION (new pointers of Pass 3)
- `Formalism.InvariantFactorPaths.KP.smithPairing` — `STATEMENT-READ` (`dom=3`) — Smith normal form diagonalisation of a matrix over $\mathsf K$ by $\GL_n(\mathsf O)$ matrices (classical, cited via \cref{res:A.3.4}).
- `Formalism.MainNotions.ColumnSystems.Pf.top_rows_bound_holds` — `PROOF-READ` (`dom=4`) — algebraic derivation of the partial width bounds $\sum_{l\le i}w_l\le\mathrm{cap}_j(b,i),\mathrm{cap}_j(b,i+1)$ from standard window inequalities and geometric decay.
- `Formalism.MainNotions.ColumnSystems.Pf.coarse_degrees_large_holds`, `Formalism.MainNotions.ColumnSystems.Pf.restNUp` — `STATEMENT-READ` (`dom=3`, `dom=7`) — lower bounds $\mathsf k^3\le A,A_i,C_i$ and prefix-sum bounds $\sum_{l<i}A_l\le(4/p^2)A_i$, $\sum_{l<i}C_l\le(4/p^2)C_i$ from standard inequalities.
- `Formalism.MainNotions.ColumnSystems.Pf.kept_blocks_holds` — `PROOF-READ` (via `kept_blocks_of_S_line`, `kept_blocks_of_three_lines`, `kept_pair_of_three_lines`, `kept_levels_hold`, `kept_thresholds_hold`) — verification from the standard inequalities that the inverted block, level, and chain of a kept pair satisfy the kept-block, valid-level, and margin-$m$ threshold conditions.
- `Formalism.MainNotions.ColumnSystems.Pf.segVars_disj` — `STATEMENT-READ` (`dom=4`) — routine disjointness of variable index sets across distinct segments $j\ne j'$.
- `Formalism.MainNotions.LemmaBAlt.mkTS` — `PROOF-READ` — verification of functoriality of exterior powers $\Lambda(\sigma^s(M))$ intertwining column wedge/contraction and Witt Frobenius congruence.
- `Formalism.MainNotions.ColumnSystems.Pf.GenusGluing.column_numerics_holds` — `PROOF-READ` (`dom=11`) — algebraic verification of $a_{0,\Z}\ge0$ and $\sum_{l\le i}w_l\le a_{0,\Z}$ from standard inequalities and $\mathrm{BL}_k$.
- `Formalism.MainNotions.ColumnSystems.Pf.col_sym_eq` — `PROOF-READ` (`dom=13`) — direct unfolding of $\mathrm{rename}(\phi_S)\circ\mathrm{powSubst}_{z_S}$ on $\mathrm{plTanCol}_{\mathsf O}$ into $X^{P_c}\widetilde K_c$.
- `Formalism.MainNotions.ColumnSystems.Pf.restRoom` — `PROOF-READ` (`dom=5`) — algebraic exponent budget $\mathrm{usedX}(\mathrm{rot}(j))\le a^+_j-o_+(\beta_j)$ from $E_0$ for $C_{E1},C_{E2}\ge17$.
- `Formalism.MainNotions.ColumnSystems.Pf.std_eq`, `Formalism.MainNotions.ColumnSystems.Pf.multidegree_sum_eq_target_degrees`, `Formalism.MainNotions.ColumnSystems.Pf.order_sum_eq_order_family` — `STATEMENT-READ` (`dom=5`, `dom=3`, `dom=3`) — direct exponent, multidegree, and order accounting for `PreSys`.
- `Formalism.MainNotions.ColumnSystems.Pf.tcx_room` — `STATEMENT-READ` (`dom=2`) — algebraic bound $c(\mathrm{ka}_1+2Q+3\mathsf k)+4\le\frac{\mathrm{de}}{4}A_{j,i}(b)$ from standard inequalities.
- `Formalism.MainNotions.ColumnSystems.Pf.rowInc_le` — `STATEMENT-READ` (`dom=2`) — linear upper bound $(N_1+1)(\mathsf k+Qe)$ on the combined weight shift of $m_\varepsilon$ and pair contractions.
- `Formalism.MainNotions.ColumnSystems.Pf.tg_mono_split` — `STATEMENT-READ` (`dom=2`) — factoring a monomial $X^A$ across disjoint segment variable sets.
- *(Traceability pointers in `L41`(c) to theorems proved in full on the page: `Formalism.MainNotions.ColumnSystems.Pf.restBlockForm_of`, `Formalism.MainNotions.G.GLWeightTheory.lemma_five_two_first_holds`, `Formalism.MainNotions.ColumnSystems.Pf.restKapNum_of`.)*

### Build (Pass 3)
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S7_e.tex" --name P7_S7_e_close3`: **OK**, `66` pages (`50` before Pass 3; `+16` pages), `0` undefined control sequences, `0` multiply defined labels, `0` `Missing character` lines in `main.log`, `0` non-ASCII characters, `0` open `Ledger` remarks, `62` undefined references (all to labels of other sections verified in `label_index.tsv`; `missing_refs = []`).


## REFEREE 3

Independent blind-unfolding Pass 3 referee audit of `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_e.tex`. Blind unfolding notes written prior to reading the section or closure reports at `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P7_S7_e/blind_lean_notes.md`; full referee report at `E:/Riemann Hypothesis/paper/tex/reviews/closure/P7_S7_e.referee3.md`.

### Lean declarations read (Pass 3 Referee)

- **STATEMENT-READ (blind unfolding + field-by-field checks):**
  - `ColumnSystems.lean`: `ExtendedClosedForm`, `Closed`, `ExtendedAllConclusions`, `admitted`, `adm1`--`adm20`, `Loc`, `D1num`, `HI`, `WindowHypotheses`, `InWin`, `HIext`, `CBound`, `DjHyp`, `aux_3`, `Conclusion2`, `PointsLemma`, `symDim`, `dimMM`, `digitBlock`, `rankOnDigits`, `Conclusion4`, `DegreeDichotomy`, `ModelLatticeRank`, `OrderBoundDigits`, `HerrExtensionClass`, `ExtendedKappaBound`, `ExtendedDigitRankBound`, `ExtendedDichotomy`, `ExtendedModelRank`, `ExtendedOrderBound`, `SegmentMarginBound`, `RootMultiplicityTwo`, `FreeTopRankBound`, `FlatHH`.
  - `BinomialRatio/`: `TransportedAlt`, `Std`, `UpAt`, `LowAt`, `RestUp`, `RestLow`, `PartnersToFactorsAt`, `PartnersToFactors`, `LiftAt`, `RestLift`, `LiftVecAt`, `PairLiftAt`, `BlockRankAt`, `ChainDimAt`, `NumBranchAt`, `SecondKernelAtLevel`, `LeadingRowsBeyondThreshold`, `CountUpAt`, `RestCountUp`, `CountLowAt`, `RestCountLow`, `mmB`, `lowFac`, `BlockDiag`, `Lj`, `SmithAt`, `SmithData`, `IsPair`, `pairC`, `pairTail`, `pairRho`, `pairO`, `pairW`, `pairSg`, `pairN`, `pairD`, `KeptPair`, `keptPairSum`, `TailAt`, `RestTail`, `NotKeptWtAt`, `RestPairS`, `WdimUpAt`.
  - `CoarseMultiplicity/` & `CovariantDegrees`: `RawTailAt1`, `KeptBLAt`, `CoarseMultiplicityAtIdentity`, `RawTailBody`, `BLk`, `IsCleanAwayFromPlane`, `genSet`, `InGen`, `ordFam`, `SSg`, `symFam`, `FactorialUnitDecomposition`, `RestKapNum`, `KapNumAt`, `RestBlockForm`, `BlockFormAt`, `RestForm`, `FormAt`, `TestFlatAt`, `TestFlatAt1`, `lgSeg`, `facSeg`, `zSeg`, `SatAt`, `OrthAt`, `TieOK`, `OddV`, `cdeg`, `PhiB`, `mu0`, `mu0F`, `IsFac`.
  - `FrobeniusPaths/` & `ObjPol`/`ObjSeg`: `FrobCong`, `ColOK`, `IsUsed`, `IsCostly`, `oc`, `KKc`, `KKstate`, `colH`, `InWj`, `InWjRg`, `liftSubst`, `UniformizedDVR`, `UniformizedDVR.SqP`, `LiftLetters`, `IsGLW`, `ratPlane`, `SgW`, `SgVanish`, `nomL`, `NmH`, `BlockData`, `BlockData.LevelOK`, `BlockData.lettersAt`, `BlockData.SSZ`, `BlockData.gens`, `BlockData.Ehat`, `BlockData.Eplus`, `Yjt`, `YCond`, `chWt`, `chPol`, `chStable`, `ChainLetters`, `TieData`, `BVar`, `SegData`, `SegBlock`, `Kept`, `DigitsOK`, `blockOrd`, `cap`, `oEff`, `coarseA`, `coarseC`, `Oplus`, `specConst`, `blockLat`, `bbSpec`, `segForm`, `segLat`, `GoodSub`, `GoodShare`, `FactorsLE`, `RhoGE`, `vLEO`, `finPos`, `degUS`, `uTop`, `HidaSetting`, `UnramifiedQuadraticSetting`.
  - `StandardPolynomials/`: `ColSys`, `ColsAt`, `RestCols`, `PreSys`, `PreAt`, `RestPre`, `TCoreAt`, `RestTCore`, `LvDat`, `SSe`, `HomW`, `ndM`, `ndHom`, `topStart`, `topOdd`, `topEnd`, `l2x`, `l2P`, `fMk`, `multMk`, `oMk`, `LLseg`, `posS`, `zS`, `Col.Jc`, `rig`, `rig0`, `l2sR`.
  - `AdmissibleFamilyNoKernel.lean` & `PlaneCountTheoremWithConstants.lean`: `Formalism.L2.G.Loc`, `SecondTheoremReduced`, `Loc6` (all 17 fields), `Loc8` (all 12 fields), `ExtremalProjectorTools` (1 field), `SelectionLemmas.SecondPartClosed`, `admB3`, `ColumnFamilyLowerSet`, `GenericProjectionCriterion`, `DualHeightInclusion`, `BePerfect`, `LPOneEvery`, `FlatTop`, `DualHeightBasis`, `HLSpans`, `TestSide`, `WittIdent`, `tableLineDegreeFive.FilteredProjectionCriterion`, `adm22`, `FewBadOrbits`, `LevelPrimesProviso`, `flipOneThree.SecondPartClosed`, `IntegralityFromMetricForLargeConstants`, `WeylV`, `CartanDomain`, `CartanOnto`, `flipOneThree.adm5`, `adm6`, `adm7`, `CovariantDegrees.adm5`.
- **PROOF-READ:**
  - `closed_extendedAllConclusions`, `closed_of_rests`, `std_of`, `kap_core`, `rest2`, `ord_all`, `restFree`, `restLift_of`, `restLiftVec_of`, `paired_lifts_of_identity`, `testFlatAt1`, `testFlatAt`, `satAt`, `smithAt_all`, `partners_to_factors_holds`, `upper_count_of_top_rows`, `top_rows_bound_holds`, `restTail_of`, `tail_core`, `tail_num`, `nk_vi`, `nk_core`, `wtBound_of`, `wdimUp_of`, `notKeptWt_of`, `pairCount_of_std`, `matchUp_of`, `countLow_of`, `kept_blocks_holds`, `kept_levels_hold`, `kept_thresholds_hold`, `pairS_at`, `restOPlus`, `ioFockAt`, `sep`, `orthAt`, `cth_gen`, `cth_SSt`, `op_SSt`, `gThetaAt`, `yjtZ_cth`, `ycond_op`, `isMult_XX`, `restBlockForm_of`, `lemma_five_two_first_holds`, `coarseMultAt_of`, `kapNumAt_of`, `TF.Xi_CC`, `TF.pairing`, `TF.dualM`, `LemmaBAlt.step1`, `mkTS`, `Ord_main`, `lifted_column_order`, `Inv_main`, `lifted_column_congruence`, `column_kernel_components_integral`, `frobCong`, `SgVanish_of`, `plTanCol_eq_SgW`, `colsAt_of`, `colFac`, `col_sym_eq`, `column_numerics_holds`, `lemmaRData`, `preAt_of`, `restPre`, `restRoom`, `room_of_std`, `threshold_standard_seventeen`, `numCore_of_std`, `segCoreAt_of_num`, `tcoreAt_of_seg`, `ycond_mEps`, `ycond_pairs`, `rowInc_le`, `local_model_results`, `local_flatness_results`, `extremal_projector_tools_of_loc`.

### Findings & Repairs Applied in `P7_S7_e.tex`

1. **`res:P7.S7.R40.L34`(a)** (`WRONG`, `blocker`): added missing hypotheses $C_m \ge 0$ and $C_\kappa > 0$ required by `kap_core`/`rest2` for `(C2)` (counterexample without them: $c = 0, C_\kappa = 1, C_m = -100$ gives $\kappa_P(1) > 0 > -80 = C_s$), and phrased the universal conclusions `(C3)`, `(C10)`, `(C5)`, `(C2)`, `(C7)` cleanly.
2. **`res:P7.S7.R40.L36`** (`DEVIATION`, `minor`): tightened `InGen` to level generators of $\mathrm{SSZ}_j(m,\beta_j)$, tightened `FormAt` to explicitly state kept $\beta,\beta'$ and $\mathbf L_j(m_0(C_m))$, included the fixed-constants form of `(a)` matching `lemma44_identity_of_raw_tail`, and harmonized $e^\vee \to e^\sharp$ in proof `(b)`.
3. **`res:P7.S7.R40.L38`(iii) & `res:P7.S7.R40.L46`** (`DEVIATION` + `major` proof fixes): replaced $Y_{\mathsf K}(\mathcal L_{L,j}, J_j, \vartheta_j + N_1 e)$ with $Y_{\mathsf K}((\epsilon_{L,j}, d_{u,j}), J_j, \vartheta_j + N_1 e)$ for arbitrary $d_{u,j} \le \deg(\mathcal L_{L,j})$ (matching `TCoreAt`; the old notation forced $d_{u,j} = \deg(\mathcal L_{L,j})$ for nonzero $G_{u,j}$), harmonized $\theta_{j,1} \to \theta_{j+1}$ in `L38`(iii), fixed $j_{u,i} \to j_{u,i-\sigma_j}$ in `L46` Step 2, made Step 1 shifts explicit instead of $O(\mathsf k + Qe)$, wrote out the binomial expansion of $(Z_l S_l)^{y_{0,\sigma_j+l}} = (\widehat E_l - W_{\sigma_j+l}\cdot E_{\sigma_j+l})^{y_{0,\sigma_j+l}}$, and tightened the `rowInc_le` bound to $(s_j+1)Qe \le (N_1+1)(\mathsf k+Qe)$.
4. **`res:P7.S7.R40.L40`** (`WRONG`, `blocker` + `major` proof fixes): fixed ill-defined index $N_i := -\lambda_{r-s+i}$ ($r-s+i < r$, negative when $s > r$) to truncated subtraction $(r \dot- s) + i < r$ matching `pairN`; clarified `(with threshold T_0 \ge 880)` in `(b)`; added the $(2r+1)$-step chain construction (`wdimUp_of`) in `(b)` Step 2; added the factor-$2$ justification $\max(\tilde c_{i_0},\widehat A_{i_0}) \le 2\max(c_{i_0},A_{i_0})$ in `(b)` Step 3; removed the unexplained $(8a+\mathsf k)^{(2N_1+2)^2}$ padding in `(b)` Step 4; added `\LeanRef`s to `kept_levels_hold` and `kept_thresholds_hold` alongside `kept_blocks_holds` in `(c)`.
5. **`res:P7.S7.R40.L41`** (`WRONG`, `blocker` + 2 `major` proof fixes): unfolded the five tie-validity conditions (`TieOK`) and the definition of non-end variables (`OddV`) in `(b)`; clarified `(with threshold T_1 \ge 17)` in `(c)`; replaced the handwavy `(cf. (Adm14)(i))` reference in proof `(b)` with the self-contained 4-line $\mathfrak{gl}_r$-commutator proof for $X^\alpha\partial^{(\beta)}$ on $Y_{\mathrm{Cond}}$ (valid in arbitrary characteristic) and corrected $X_v m' = \delta\,\widehat E_i \pm q_0$; defined the reference exponent $\mu_0$ (`mu0F`) explicitly in proof `(c)` Step 2 so its support over each letter has size $\le 2$.
6. **`res:P7.S7.R40.L42`** (`DEVIATION`, `minor`): quantified $\Top_{\mathrm{loc}}, a_{\mathsf T}, b_{\mathsf T}$ in `(b)`, stated explicitly that $e^\sharp$ is of type $1$, stated the `IsFlatTheta` compatibility with $g_e, g'_{e^\sharp}$ matching $e, e^\sharp$ at $g = I$, and harmonized $e^\vee \to e^\sharp$ in statement and proof.
7. **`res:P7.S7.R40.L44`** (`major` proof fixes): fixed the lifted-letter positions from the wrap-around-failing $\theta_{j,0}, \pi_{j,i}, \theta_{j+1}$ ($z_S := \theta_{j+1}$) to the unwrapped integer positions $\theta_{j,0}, \theta_{j,0}+d_{j,i}, z_S := \theta_{j,0}+G_j$ (`posS`, `zS`), fixed $J_c$ to contain $0$ iff $1 \le c \le \nu_S(2s_j+2)$ (`Col.Jc`), and added the inductive justification of `SgVanish` and `plTanCol = SgW` (`SgVanish_of`, `plTanCol_eq_SgW`).
8. **`res:P7.S7.R40.L45`** (`WRONG`, `blocker` + `major` proof fixes): defined $h_{\mathrm{top}}(x)$ in the statement, corrected the tie-level factors from $h_{\mathrm{top}}(\pi_{j,i})^{P_{j,i}}$ of order $P_{j,i}$ to $h_{\mathrm{top}}(\pi_{j,\sigma_j+i})^{P_{j,\sigma_j+i}}$ of order $P_{j,\sigma_j+i}$ ($i < t_j := s_j \dot- \sigma_j$, matching `l2x`/`l2P`/`uTop`) in both statement and proof, removed the spurious $\sum$ in $Q_{j'} a_{0,j'}$, and described $\mathrm{rig}_0$ accurately (including the normal-degree-$0$ factors of $\prod_j \mathrm{std}_j(L)$ alongside the start-coordinate remainders).

### Verification & Build (Referee 3)

- Verified all 23 `\LeanRef` pointers in `L39`--`L46` via `rhq.py sig` (all exist, `rc=0`) and all 52 distinct `\cref`/`\ref` targets in lines 1370--1828 (`missing = []`).
- Verified `0` non-ASCII characters in `P7_S7_e.tex`, `0` deleted non-Ledger labels, `0` lost `\Origin`/`\Lean` lines, and `0` open `Ledger` remarks (`res:P7.S7.R40.R2` retained as non-Ledger `[Note]` so cross-file references in `P7_S7_g.tex`, `P16_S13_a.tex`, `P16_S15.tex` stay intact).
- Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S7_e.tex" --name P7_S7_e_g`: **OK**, `68` pages, `0` undefined control sequences, `0` multiply defined labels, `0` `Missing character` lines in `main.log`, `62` expected cross-section undefined references.

## REFEREE 4

Independent referee, 9 Dec 2026, of the Pass-3 work on the unit P7.S7.R40 (results L33, L34, L36, L38, L39--L46, R40, R2). The Lean was unfolded before the printed statements were compared; verbatim `rhq.py` output of every declaration listed below is in `E:/Riemann Hypothesis/paper/tex/build/scratch_ref4_P7_S7_e/blind_lean_notes_ref4.md` (generated by `dump_lean.py` in the same folder). Build after repair: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S7_e.tex" --name P7_S7_e_ref4`: OK, 71 pp., 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character`, 0 non-ASCII characters, LF line ends kept; the 27 distinct undefined references all lie in `label_index.tsv`; all 87 `\LeanRef` names in L33--R40 exist (`check_refs4.py`); 0 remarks titled Ledger.

### Lean declarations read

- L33: `Pf.extendedClosedForm`, `Pf.extendedClosedForm_of_interfaceConditions`, `Pf.growthBoundInterfaceConditions`, `Pf.stmtEExt_of_15c`, `Pf.stmtEExt_of_rawTail1`, `Pf.stmtEExt_of` (PROOF-READ: the assembly chain matches the printed proof).
- L34: `Pf.closed_extendedAllConclusions`, `Pf.closed_of_rests`, `Pf.TransportedAlt`, `Pf.TransportedAlt.of_explicit`, `Pf.closed_of_thr`, `Pf.rest2`, `Pf.kap_core` (STATEMENT-READ), `Pf.std_of` (STATEMENT-READ), `Pf.T2`, `Pf.restFree`, `Pf.remainderSegmentBoundFirst`, `Pf.restAlt3`, `Pf.segment_statement_holds`, `Pf.restAlt2_of`, `Pf.UpAt`, `Pf.LowAt`, `Pf.lowFac`, `Pf.PartnersToFactorsAt`, `Pf.LiftAt`, `Pf.restLift_of`, `Pf.restLiftVec_of`, `Pf.RestPairLift`, `Pf.PairLiftAt`, `ColumnSystems.ExtendedKappaBound` (PROOF-READ where a proof body is shown).
- L36: `Pf.lemma44_identity_of_raw_tail`, `Pf.RawTailAt1`, `Pf.KeptBLAt`, `Pf.CoarseMultiplicityAtIdentity`, `Pf.RawTailBody`, `Pf.IsCleanAwayFromPlane`, `Pf.SSg`, `Pf.InGen`, `Pf.BLk`, `Pf.localOrderCap`, `Pf.ordFam`, `Pf.ka1`, `Pf.paired_lifts_of_identity`, `Pf.RestForm`, `Pf.FormAt`, `Pf.ioBlock`, `Pf.ioA`, `Pf.ioD`, `Pf.digitMon`, `Pf.sTopMon`, `Pf.symVar`, `Pf.symLev`, `Pf.ndM`, `G.degUS`, `ColumnSystems.hhLetters`, `ColumnSystems.hhDegs`, `G.hhDeg` (STATEMENT-READ).
- L38: `Pf.restFacSys_of`, `Pf.facSysAt_of`, `Pf.FacSysAt`, `Pf.FacSys`, `Pf.TCoreAt`, `Pf.RestTCore`, `Pf.SSe`, `G.Yjt`, `G.YCond`, `G.chWt`, `G.chStable`, `G.ChainLetters`, `Pf.LvDat`, `Pf.LvDat.stdPoly`, `Pf.LvDat.head`, `Pf.PreSys.toFacSys`, `Pf.PreSys.core`, `Pf.PreSys.ident`, `Pf.ycond_factor`, `G.PolBridge.mem_ycond_iff` (STATEMENT-READ), `G.GLWeightTheory.valuationsAdditive_D7` (STATEMENT-READ), `CovariantDegrees.ValuationsAdditive`, `CovariantDegrees.ValuationLemmaField`, `ColumnSystems.ArchimedeanSignatureMatching`, `ColumnSystems.admitted`, `Pf.restAsmRT_of_facSys`, `Pf.asmRTAt_of_facSys`, `Pf.FacSys.liftable`, `Pf.tail_cls`, `Pf.TCls`, `Pf.liftSub`, `LemmaBAlt.lift_substitution_coeff_divisible` (STATEMENT-READ) (PROOF-READ otherwise).
- L39: `Pf.blockRankAt`, `Pf.BlockRankAt`, `Pf.SatAt`, `Pf.satAt` (STATEMENT-READ), `Pf.smithAt_all`, `Pf.SmithAt`, `Pf.SmithData`, `Pf.smithData_seg`, `Pf.smith_block`, `InvariantFactorPaths.KP.smithPairing` (STATEMENT-READ), `Pf.blockFG_all`, `Pf.partners_to_factors_holds`, `G.BlockData`, `G.TieData`, `G.BVar`, `G.BlockData.lettersAt`, `G.BlockData.LevelOK`, `G.BlockData.gens`, `G.BlockData.SSZ`, `G.BlockData.Ehat`, `G.BlockData.Eplus`, `G.XiPolZ`, `G.blockBase`, `G.blockData`.
- L40: `Pf.upper_count_of_top_rows`, `Pf.RestCountUp`, `Pf.CountUpAt`, `Pf.RestTail`, `Pf.TailAt`, `Pf.restTail_of`, `Pf.keptPairSum`, `Pf.KeptPair`, `Pf.IsPair`, `Pf.pairC`, `Pf.pairRho`, `Pf.pairO`, `Pf.pairN`, `Pf.kLetters`, `ColumnSystems.dimMM`, `Pf.CountLowAt`, `Pf.restCountLow_of''`, `Pf.chainCount`, `Pf.clA`.
- L41: `Pf.restBlockForm_of`, `Pf.RestBlockForm`, `Pf.BlockFormAt`, `Pf.RestOPlus`, `Pf.OPlusAt`, `Pf.ioFockAt`, `Pf.IoFockAt`, `Pf.orthAt`, `Pf.OrthAt`, `Pf.cth_SSt` (STATEMENT-READ), `Pf.op_SSt` (STATEMENT-READ), `Pf.cth`, `Pf.TieOK`, `Pf.OddV`, `Pf.SSt`, `Pf.GThetaAt`, `Pf.gThetaAt`, `Pf.zSeg`, `Pf.lgSeg`, `Pf.facSeg`, `G.vLEO`, `Pf.RestKapNum`, `Pf.KapNumAt`, `Pf.restKapNum_of`.
- L42: `Pf.restForm`, `Pf.restForm_of_oplus`, `Pf.symbol_form_of_block_parts`, `Pf.symbol_form_of_orthogonality`, `Pf.restForm_of'`, `Pf.TestFlatAt1`, `Pf.testFlatAt1`, `Pf.zTen`.
- L43: `LemmaBAlt.lifted_column_order`, `LemmaBAlt.lifted_column_congruence`, `LemmaBAlt.column_kernel_components_integral`, `LemmaBAlt.ColOK`, `LemmaBAlt.SgVanish`, `LemmaBAlt.SgW`, `LemmaBAlt.nomL`, `LemmaBAlt.condUS`, `LemmaBAlt.FrobCong`, `LemmaBAlt.frobCong`.
- L44: `Pf.restCols`, `Pf.RestCols`, `Pf.ColsAt`, `Pf.ColSys`, `Pf.colsAt_of`, `Pf.IsFac`, `Pf.HomW`, `Pf.ndHom`, `Pf.psiR`, `Pf.GenusGluing.ph_seg`, `Pf.Col.PH` (PROOF-READ).
- L45: `Pf.restPre`, `Pf.PreAt`, `Pf.PreSys`, `Pf.preAt_of`, `Pf.lemmaRData`, `Pf.hTop`, `Pf.IM`, `Pf.fMk`, `Pf.multMk`, `Pf.oMk`, `Pf.aMk`, `Pf.lift1`.
- L46: `Pf.restTCore`, `Pf.SegCoreAt`, `Pf.restSegCore_of_num`, `Pf.segCoreAt_of_num` (PROOF-READ).
- R40: `L2.G.local_model_results`, `L2.G.local_flatness_results`, `G.Loc8` (field `p15 := ColumnSystems.Pf.extendedClosedForm`).

### Findings and changes

1. L36 (statement, WRONG, inherited from before Pass 3). `G.hhDeg aT bT s vec := if vec then (if Even s then aT s else bT s) else (if Even s then bT s else aT s)`, so at an odd place the vector letter has degree `bT` and the covector letter `aT`; the printed definition gave `a_T`/`b_T` at every place. The block embedding `ioBlock` (hence `symFam`) was used but never defined in the paper, and `symFam` was asserted to lie in `Pol(hhDegs)` for all families. Changed: parity-correct `hhDegs`; definitions of `R^HH`, the normal degree `nd` (= `degUS` with r=1), the algebra map `io_j` (= `ioA`: `symVar`, `symLev`) and `ioBlock` (= `digitMon * sTopMon * ioA`), copied from the Lean; `symFam` now in `R^HH`. Proof (a): the inclusion "kept implies BL_k(0)" is now said to be a hypothesis (supplied under T by `restKeptBL`).
2. L38 (statement DEVIATION; proof BLOCKER, inherited). Statement items (i),(ii) were given by the Lean structure names `ColSys`, `PreSys` (Lean identifiers, not rendered); `std_j`, `head_j` and the lift were undefined. Changed: (i),(ii) point to the field-by-field statements of L44 and L45; `std_j(L) := ioBlock(j,beta_j, prod Z^z Z_+^{z_+} xi^gamma)` and `head_j := io_j(prod Ehat^ju E_+^jp G)` (`LvDat.stdPoly`, `LvDat.head`); `(Adm4)` added to the hypotheses (the Lean root `restFacSys_of` assumes all of `admitted D`, whose fourth conjunct contains `ValuationsAdditive`). Proof: the essential steps were hidden behind `facSysAt_of` / `restAsmRT_of_facSys`, whose content is `PreSys.core` (with the division lemma `ycond_factor`) and `FacSys.liftable` (with `tail_cls`). Written out: (a) the identity of `PreSys.ident`, the division property of YC (from (Adm4)(i) and `mem_ycond_iff`), the covector count `<= N_1 e`, the Std-difference bounds, and the degree/normal-degree bookkeeping; (b) the evaluation of a factorisation system: `F_raw := varpi^{-o} F` is clean, the tail classes of `t_a`, the binomial expansion and the sorting of terms by `e = max(sum u, nd - sum u o)` into the core clause or `varpi^n O[X]`. L33's proof now cites (Adm4) for L38(b).
3. L39 (statement DEVIATION). The general block datum of (a),(b) was undefined (only segment blocks are defined in P7_S7_d). Added the definition from `G.BlockData`, `TieData`, `BVar`, `Ehat` (with the clamp `min(a,N)`), `Eplus`, `LevelOK` (clamp `min(k,N-1)`), `lettersAt` (truncated subtractions), `gens`, `SSZ`, and the identification with the segment block data (`blockBase`: `uPos = 2s`, `B = bPlus`). Proof: sound.
4. L40 (statement WRONG). In (b) the parenthesis "A_{j,i} := A_{j,i}(rho^z)" made `A_{j,0}` the odd-place coarse degree at `i = 0`, while the range of `A` uses the start-place coarse degree `(X.seg ..).A0` (`TailAt`). Changed: the start-place degree is written `A^st_j := floor((a-E_0)/p^{G_j})` throughout L40 (statement and proof). Proof: sound; added the justification of `theta^{r-1} <= e^{2-Lambda/5}` (uses `k >= 4 Lambda >= 10`) and the pointer `srcInjAt`.
5. L41 (statement DEVIATION). (a) printed a special case: `IoFockAt` holds for every field and every block, `OrthAt` over every integral domain with `D1num`; generalised. Proof: sound (computations of Step 2 rechecked against `KapNumAt`).
6. L42 (EXACT). Proof: `kappa(beta) := 1` (and `s = s' = 0`) for non-kept families made explicit; pointers `TF.Xi_CC`, `TF.pairing`, `testFlatAt1` added.
7. L43 (statement DEVIATION). The column-step conditions `ColOK` were assumed for the whole lemma; `column_kernel_components_integral` needs no hypothesis and `lifted_column_congruence` needs neither `ColOK` nor `SqP`. Restated accordingly.
8. L44 (statement DEVIATION; proof MAJOR). The lift `K~_a` was undefined (now `io_j(K_a)`). The key bound `P^{(t+1)} <= nu_S(t+1)` cited L40(a), whose statement contains no first-row bound, and column-step compatibility of `mu_P` was asserted. Written out from `GenusGluing.ph_seg` / `Col.PH` (first-row bound for `l < sigma_j`, thresholds `floor(cap - mu') = nu_S(2l+1)` otherwise) and the short argument for column-step compatibility and strict positions; pointers `plSum_seg`, `oSum_seg`, `dKsum_seg`, `Kprod_seg`, `ColF.colHomC` added for the sums.
9. L45 (statement DEVIATION). The printed list omitted the symbols, the normal-degree homogeneity and the multidegree conditions of the factors, and the rigid symbol conditions (`facH`, `homH`, `liftH`, `polH`, `homM`, `liftM`, `polM`, `liftC`, `plY`, `rigHom`, `rigPol`, `rigInt`, `degEq`). Rewritten as (i)--(iii) following `PreSys` and `lemmaRData` (orders, multiplicities and symbols of the key/residue factors from `oMk`, `multMk`, `aMk`).
10. L46 (EXACT). Proof: `chW_i`, `chU` defined; the threshold shift attributed to the first paragraph of the proof of L41(b) with pointers `ycond_mEps`, `ycond_pairs`, `uTot_mem`, `segMon_eq`.
11. L34 (EXACT; proof minor): justification `k^3 Q Y <= b'` added for the term `k^2 Q N_1/b'`.
12. L33, R40, R2: sound / exact; no Ledger remark is needed after the repairs above (none restored).
