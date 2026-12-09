# Evidence for chunk P6_S6_e (unit P6.S6.R42: the family laws hold for the true geometry)

Output: `paper/tex/sections/P6_S6_e.tex`. One unit, split (note: "Split REQUIRED", TRACING QUEUE) into
P6.S6.R42.L1 (construction), L2 to L15 (lemmas), then the theorem `res:P6.S6.R42`, plus ledger remarks
(`res:P6.S6.R42.L5led`, `L6led`, `L7led`, `L8led`, `L9led`, `L10led`, `L11led`, `L12led`, `L13led`, `L14led`,
`L15led`) and the consolidated ledger `res:P6.S6.R42.Ledger`, and the scope remark `res:P6.S6.R42.L1r`.

## Root check
The first Lean root `GlobalTheory.MiTop.famAllQ_of_allTrue_alt` (FamAllQOfAllTrue.lean:38-54, dom 9658) is the
statement of the unit: four classical inputs (CuspRapidDecay, DiscreteSeriesCover, HarishChandraModules,
StrongApproxSU) => for a real package W over a template point `I.rec7 l Z` with `AllFamilyConditions W`,
`1 <= B.R.rS` and `OntoAll (I.rec7 l Z)`: `FamilyAllConditions W`. STATEMENT-READ and PROOF-READ.
`FamilyAllConditions` unfolded (FamAllQ.lean:29-31): exists z in GfC(Y0), central, and for all u exist f, d with
`d.Pin z ∧ LawsX f.t ∧ LinkVanishes f d ∧ LinkTailCondition f ∧ LinkDescends f ∧ LinkSurjective f ∧ LinkCommutes f ∧
FamilyRatioCondition f`. Agrees with the sketch.

## Disagreements between sketch and Lean (follow Lean)
1. The point is not an arbitrary point: Lean quantifies over `B : Mem.Base`, `X : PreX`, `I : TC B X`, `l : I.Laws`,
   `Z : TC.Later`, and the point is `I.rec7 l Z` (a point built from a column template). The printed statement says
   "a point built from a column template". The sketch omits this.
2. `OntoAll` is a hypothesis on the point (not a property of the package); the sketch lists it as if a condition.
   Printed as hypothesis (O).
3. The ratio condition (FR) in Lean is stated with the reference twist index `W.P.A3.A.μ0 : W.P.T` (written s_0) and
   the prime set `qPrime_alt W t` (primes p lying in some PP ∈ Q(t)); `UnitRatio S x y` means y ≠ 0 and
   (x/y)^n = r ∈ Q^× with v_p(r) ≠ 0 ⇒ S p. The sketch's "unit ratio at the prime of t" is made precise accordingly.
4. LinkVanishes, LinkDescends, LinkSurjective are stated for m = 2n+2 (so n = r_S); LinkTail, LinkCommutes,
   FamilyRatioCondition for m = 2n (n = m/2). The printed conditions keep these index conventions.
5. The forward references the note announced are real: the statement involves components of the real package
   (`RealPackAlt`: `R : RecTAlt`, `S : STiesRAlt`, `P : RowSideFamily`, `Dcf`, `Spf`, `Zscf`, `Ks`,
   `Q : IndefiniteRealisation`) built in Parts XIII/XIV, and the Bessel setting (P6.S6.R43a, R43g). These are
   recorded by role in Construction L1 (a)-(e), see STATEMENT PASS.
6. P6.S6.R42a's first Lean root `GlobalTheory.T.true_geometry_family_row_data_alt` (dom 9659) is the statement
   wrapper of THIS unit's root (it delegates to `famAllQ_of_allTrue_alt`; seen in `rhx.py up`). The editors should
   re-check the root of P6.S6.R42a (it is flagged ROOT-CHECK there).

## STATEMENT PASS (Ready C)
- Conclusion: fully unfolded to the level of objects of P6.S6.R25 (common data, tuples, per, col, up, dn, cTop,
  cBot, tail), P6.S6.R13 (level Bessel period), P6.S6.R32 (finite-place data) and the components (a1)-(a5), (b) of
  the package/point. Definitions read: `FamilyAllConditions`, `LinkVanishes`, `LinkTailCondition`, `LinkDescends`,
  `LinkSurjective`, `LinkCommutes`, `FamilyRatioCondition`, `ChartAtZeroCondition`, `qPrime_alt`, `col0_alt`,
  `descentToLevelZero`, `BottomData`, `BottomData.Pin`, `BottomData.per`, `BaseRowSpace`, `rJ_z`, `realCharacter`,
  `rowFormOfTuple`, `leadingLinearMap`, `FamilyCharacter`, `FamilyCharacter.c/.t`, `tailCoefficient`,
  `LeadingReadAt`, `ReadsCoefficients`, `Geo` (all fields), `SBes` (all fields), `Framed`, `Matches`,
  `translationElement`, `IsTranslate'`, `PlacedAlt`, `PlacedConditions`, `UnitRatio`, `Tup.cTop`, `Tup.cBot`,
  `Tup.per`, `Tup.perF`, `Tup.col`, `Tup.up`, `Tup.dn`, `Comm.B`, `LawsX`, `KerX`, `RdX`, `RealEq`, `ClsPinD`,
  `Tup.Is` (all fields), `PlaceLaws` and the place-law predicates `OffLaw`, `GSupp`, `GValue`, `VacLaw`, `TLaw`,
  `QLaw`, `QLast`, `QFin`, `CVEq`, `TopSph` (PlaceLaws.lean:168-285), `VCom`/`VTup` field lists, `QTw.resc`,
  `QPinU`, `TOfShape`, `FamilyConstants`, `ColumnOutputCondition` (all fields), `GeometricFamily` (fields),
  `OntoAll`, `AllFamilyConditions` (fields), `PackageHypotheses`, `ValidRealPackage`, `GeometricFamilyConditions`,
  `TwStdAlt`, `LevelCondition'`, the four `Published.*` statements, data fields `Mu`, `perCol`, `eMu`,
  `perCol_tie` of the point (DataRows.lean, RhoDetPrimeEqMuTildeMulChiPow.lean).
- No Lean identifier remains in printed statements (Lean names only in \Lean lines and ledger remarks).
- INCOMPLETE (ledger item (12)): the hypotheses (W1)-(W6) and the components (a), (b), (e) of L1 are described
  by role, one line each; their full unfolding needs the definitions of the real package (Parts XIII/XIV) and of
  the Bessel setting (P6.S6.R43a/g), which come after this section. Not unfolded field by field:
  `BottomHypotheses`, `LevelHypothesis`, `ExAt`, `NodeGap`, `QAllAlt`, `I.Ok`, `TC.Pins`, `I.IsTw`, `I.StdC`,
  `ChrEq`, `LeadingReadStatement` (one level only), `IndefiniteRealisationRecursion`, `IsTransportAdelicCorrection`,
  `SBes.Adapted`, `GeometricFamily.Is`, `GeometricFamily.True`, `RowCh`, `ColCh`, `commOf`, `tupOf`, `GeoMeas`,
  `CommutingVectorTie`, `ShapeOff`, `GPin`, `LocalGroupReading`, `LocalBottomCompatibility`, `PrimTop`,
  `FamilyColumnCondition`, `RationalVectorCondition`, `VectorFunctionCondition`, `QLevAlt`, `ReadS`, `TDat.mono`.

## Per lemma: declarations read
Legend: PR = PROOF-READ (proof body read, text follows it); SR = STATEMENT-READ; INF = inferred.

- L1 (construction): all definitions listed in the STATEMENT PASS: SR (definitions are their own content).
- L2 unit ratios: `GlobalTheory.Fam.unitRatio_laws` SR (statement read; its sub-lemmas `unitRatio_mul`,
  `unitRatio_div`, `unitRatio_of_pow_eq`, `unitRatio_prod`, `unitRatio_ne_zero`, `unitRatio_refl` not read). The
  printed proof is elementary and written for the exposition (route INF, statement exact).
- L3 total ratio: `GlobalTheory.T.seeSaw_totalConstant_ratio_of_factor_ratios` SR, `GlobalTheory.SeeSaw.ratio_total_unitRatio_of_parts` PR
  (62 lines; text follows it, including the case split i+1 = n / sigma = n-i-2 and rho = n-i-1).
- L4 vanishing link: `GlobalTheory.T.linkZero_of_chartZero'` SR, `GlobalTheory.MiTop.linkZero_of_chartZero_alt` PR. `besLev_per_congr` SR (by use).
- L5 tail link: `GlobalTheory.MiTop.linkTail_of_topReadAt_alt` PR (29 lines); `...TailColumnRecursion.reads_uniq` PR
  (35 lines; the Claim follows it); `...referenceTuple_familyPeriod_eq_period` PR (14 lines); `...rec_chain` PR;
  `...pos_0` PR at top (uses `PerRed.exists_orthonormal_frame₂`, `eW_rep_o`, `pos_core`, not read);
  `...tcol_alt` SR; `pos_G`, `sg_eq`, `fic_val` SR by use. Structure (M1)-(M3) read from the hypotheses of
  `reads_uniq` (`hper`, `hpos`, `hjM`, `hval`, `ReadsG` via `h1 c v h hh` with the factor `Nat.card stabilizer₂`).
- L6 descent link: `GlobalTheory.T.linkDown_of_famCh` SR, `GlobalTheory.MiTop.linkDown_of_ok` PR;
  `vector_of_mem_extra_projection`, `RowDescent.down_eq_thDn`, `e_zero_theta_descent_eval_alt_alt`,
  `RowDescent.piTensorProduct_lift_postOn_eq_of_fixed` SR. The description of the chain identity in (iii) is
  INF from the rewrite `e3 := congrArg PiTensorProduct.lift (hC.Th t y)` and `e2 := rfl`.
- L7 surjectivity link: `GlobalTheory.T.linkOnto_of_ontoAll'` SR, `GlobalTheory.BaseChain.linkOnto_of_ontoAll_third_place_series` PR;
  `GlobalTheory.ChainOnto.OntoAll` SR. Reach lemmas: SR by use only.
- L8 central pin: `GlobalTheory.T.exists_botDat_of_placedP_framed` SR, `GlobalTheory.MiTop.exists_botDat_pin_of_placed_of_framed` PR
  (46 lines; printed proof follows it, including the case "no placed framed triple", the central-element computation
  `x⁻¹ * (q⁻¹ * p) * b = x⁻¹ * q⁻¹ * x * (x⁻¹ * p * b)`, and the final datum `⟨B, f.g.b 0, b₀, a₁, k₀ * k⟩`).
  Inputs SR: `exists_isAt_of_placed_framed`, `matching_translates_bottom_alt`, `placed_bessel_compatibility_alt`,
  `botHyp_match_alt` (statement), `matches_mul_of_mem_rJ'`.
- L9 geometric families: `GlobalTheory.T.all_true_family_datum_alt` SR, `GlobalTheory.GeoExists.exists_geoAll_alt` PR at top (13 lines);
  `all_true_family_geometry_alt`, `core_data_of_point`, `all_true_family_geometry_column_alt` SR by use. The proof is
  printed as "Structure of the proof" and is ledgered.
- L10 row choices: `GlobalTheory.T.exists_pairwise_same_choices_at_geo` SR,
  `GlobalTheory.Fam.LiftSide.exists_characters_is_and_same_of_pkHyp` PR, `GlobalTheory.Fam.FamInhab.rowOf_is` PR (27 lines),
  `...rowOf_same` PR. `vec_lev`, `top_vec`, `ioY_mem`, `top_mem`, `cp_le`, `cxp_le`, `Lift.chrStep` SR by use.
- L11 coherence: `GlobalTheory.T.famCh_is_and_tuples_is_of_colOK` SR, `GlobalTheory.Fam.IsFam.main_alt_alt` PR (29 lines);
  `Tup.Is` SR (all fields). Inputs (`itSpans_MY_succ`, `itSpans_MY_last_MX`, `lift_s_eq_ci_smul_io`,
  `lift_s_last_eq_ci_succ_smul_io`, `GeoMeas.cIOf_ne_zero`, `theta_pureTensorO`, `coCpt_of_isAniso_or_posDef`,
  `StepX.gram_posDef_X`) SR by use.
- L12 finite-integral laws: `GlobalTheory.T.seeSaw_latticeFramePins_finiteIntegralLaws` SR, `GlobalTheory.SeeSaw.pins_finiteIntegrals` PR
  (17 lines); `GlobalTheory.T.seesaw_place_laws_give_finite_integral_laws` SR (= root of P6.S6.R32);
  `seesaw_levelPrime_law_all_tuples` / `TOfShape` SR; `seeSawUnfolded_support_and_value_at_fixed_level`,
  `seesaw_support_off_level_of_lattice_shape`, `seeSawUnfoldedVacuaOfShape_proof`, `SeeSawAll.*` SR by use.
- L13 column side: `GlobalTheory.T.true_geometry_family_invariance_alt` SR (statement wrapper), `GlobalTheory.Fam.colSide_alt` PR
  (188 lines read; the construction of the constants cQf, cTf, cK, cP, cV, of col, F, w0, w, and the verification of
  cK, cP (hroot), CVEq (hcv), the singleton channel set (hone) follow it); `GlobalTheory.T.true_geometry_family_final_alt` SR,
  `GlobalTheory.QColLaws.laws_resc_alt` PR, `GlobalTheory.T.seeSawTwistPlaceLaws_of_rootOfUnityRescaling` SR,
  `GlobalTheory.QTw.laws_of_pin_resc` PR, `GlobalTheory.T.seeSawIteratedIntegralLaw_at_twist_of_factorisation` SR,
  `GlobalTheory.QLawPf.qLaw_of_pin` PR (18 lines), `GlobalTheory.T.doubleStep_adelicIntegral_finiteTwistPlaces` SR
  (statement `∀ D, ValQ D`; the predicate `ValQ` itself was not located in the index, see ledger), `QTw.resc` SR,
  `ColumnOutputCondition`, `FamilyConstants` SR. All inputs (I1)-(I6) SR by use only.
- L14 placed conditions: `GlobalTheory.T.placed_p_of_true_geometry` SR, `GlobalTheory.FamPlaced.placedP_of_allTrue` PR (41 lines);
  `PlacedConditions` SR.
- L15 laws and links: `GlobalTheory.T.true_geometry_family_column_data_alt` SR (wrapper),
  `GlobalTheory.Fam.lawsLinks_of_geo_rows_cols_alt` PR (154 lines); `kerX_of_clsPinD` PR at top,
  `rdX_of_clsPinD` PR at top, `realEq_of_colOK_alt` PR; `nonzero_scalars_roots_of_unity_alt`,
  `cls_pin_d_of_true_family`, `type_data_unit_shift_relation_alt`, `seeSaw_totalConstant_ratio_of_factor_ratios`,
  `seeSawKernelLiftCombination_of_definiteClassData`, `seeSawLastPeriodFactorization_of_classData`,
  `seeSaw_scalarForms_continuous_automorphic_central`, `realEq_of_colOK'`, `mono_unitRatio`, `unitRatio_laws` SR.
  Step 7 second relation of (d): the identity c_I^s(j) ∏_i idx_i(j+1) = c_I^{s0}(j) is INF from the rewrite chain
  `rw [(hCO.same tt).2.2.2.1, (hCO.pins tt).cQ j _, ← hci tt j _, ← hci tt (j + 1) _, prod_inv_distrib, prod_mul_distrib, ...]`
  in the proof of `hq` (the statement of `cI_mul_prod_idx_eq_cI_mu0` was not printed in full).
- Theorem: `GlobalTheory.MiTop.famAllQ_of_allTrue_alt` PR (17 lines); the printed proof follows it step by step.

## Routes differing from Lean
- L2: own elementary proof (Lean proof of the sub-lemmas not read).
- L4: identical route.
- L13 (C8): the unit-ratio argument is printed with exponents N1 N2 exactly as `hroot` in `colSide_alt`.
- L15 Step 7 (c): printed with exponents N1 N2 exactly as in `hsc` of `lawsLinks_of_geo_rows_cols_alt`.

## Results used that are not in the unit's deps
- P6.S6.R13 (Bessel/Jacobi data, level periods) — used in L1 (per_j, B(j,ρ), P_d). Not in deps.
- P6.S6.R43a, P6.S6.R43b, P6.S6.R43g (Bessel setting, column spaces, split Bessel data) — LATER units, used only
  in the Construction L1 to name objects (the note announced these as notions introduced later).
- P6.S6.R42a — LATER unit, cited only to say that hypothesis (O) is its statement (iv); not used in any proof.
- P3.S4.R14 (bottom lattice) — in deps.
- Appendix A: A.6.1, A.6.2, A.4.4 are used (as in Lean); deps list A.4.3, A.6.3, A.8.5 only. A.6.1, A.6.2, A.4.4
  should be added to the deps. A.4.3 and A.8.5 were not seen to be used at the levels read.
- Deps listed but not used at the levels read: P2.S4.R01a, P3.S1.R19, P3.S4.R03, P4.S3.R11d, P4.S3.R13c,
  P5.S1.R07, P5.S1.R08, P5.S2.R08a, P5.S2.R11, P5.S2.R16, P5.S2.R17, P5.S2.R20, P5.S2.R28, P5.S3.R01, P5.S3.R14,
  P6.S2.R02, P6.S2.R06b, P6.S6.R04, P6.S6.R15, P6.S6.R16, P6.S6.R21, P6.S6.R22 (they lie inside the ledgered
  sub-cones; nothing is declared unused, rule W8).

## Ledger entries (Lean entry points; all also listed in `res:P6.S6.R42.Ledger`)
1. L5: `GlobalTheory.MiTop.TailColumnRecursion.{pos_0, pos_G, sg_eq, fic_val, tcol_alt}` (positivity of the period
   pairing on ptC, twisted value map, range statement, column recursion).
2. L6: `GlobalTheory.T.vector_of_mem_extra_projection` (7), `GlobalTheory.RowDescent.down_eq_thDn` (4),
   `RealDat.chain_of_weak`, `GlobalTheory.T.e_zero_theta_descent_eval_alt_alt` (5).
3. L7: `GlobalTheory.T.baseChain_com_z_is_of_pkHyp`, `...baseChain_stageY_is_of_pkHyp_of_lt`,
   `...baseChain_stageX_is_of_pkHyp`, `GlobalTheory.BaseChain.reach_stageY_dn`, `...chainX_is_succ_succ`,
   `...transitionToSpaceX`, `GlobalTheory.T.mem_stageY_zero_cc_of_mem_zero_set` (~57).
4. L8: (A) `GlobalTheory.T.exists_isAt_of_placed_framed` (457), (B) `GlobalTheory.MiTop.botHyp_match_alt`,
   `matches_mul_of_mem_rJ'` (3), (C) `GlobalTheory.T.matching_translates_bottom_alt` (200), (D)
   `GlobalTheory.T.placed_bessel_compatibility_alt` (265).
5. L9: `GlobalTheory.T.all_true_family_geometry_alt`, `GlobalTheory.GeoExists.core_data_of_point`,
   `GlobalTheory.T.all_true_family_geometry_column_alt` (~720).
6. L10: `GlobalTheory.Fam.FamInhab.{vec_lev, top_vec, ioY_mem, top_mem, cp_le, cxp_le}`, `Lift.chrStep`.
7. L11: `GlobalTheory.T.itSpans_MY_succ`, `GlobalTheory.T.itSpans_MY_last_MX`, `GlobalTheory.T.lift_s_eq_ci_smul_io`,
   `GlobalTheory.T.lift_s_last_eq_ci_succ_smul_io`, `GlobalTheory.Fam.GeoMeas.cIOf_ne_zero`,
   `GlobalTheory.Chain.InnerSteps.theta_pureTensorO`, `GlobalTheory.Unf.CoCptOf.coCpt_of_isAniso_or_posDef`.
8. L12: `GlobalTheory.T.seesaw_levelPrime_law_all_tuples` (568), `GlobalTheory.T.seeSawUnfolded_support_and_value_at_fixed_level`,
   `GlobalTheory.T.seesaw_support_off_level_of_lattice_shape`, `GlobalTheory.T.seeSawUnfoldedVacuaOfShape_proof`
   (with L12 total ~1,120).
9. L13: `GlobalTheory.T.exists_quadratic_extension_reads_of_true` (357), `GlobalTheory.T.true_geometry_row_pair_relation_alt_alt_alt` (483),
   `GlobalTheory.T.true_geometry_exists_volume_data_alt` (309), `...true_geometry_exists_kernel_alt`,
   `...true_geometry_twist_local_value_alt`, `GlobalTheory.Fam.finComb3`, `...true_geometry_joint_twist_relation_alt` (91),
   `...true_geometry_twist_local_data_alt`, `...true_geometry_joint_twist_data_alt`, `...true_geometry_joint_twist_identity_alt` (90),
   `...true_geometry_joint_twist_value_alt`, `...true_geometry_joint_twist_bound_alt` (67),
   `...true_geometry_quadratic_twist_level_alt` (36), `GlobalTheory.T.chainKernel_preserves_ramifiedForms_liveCharts` (126),
   `GlobalTheory.T.weilOK_of_rank_one_gram'` (26), `GlobalTheory.QTw.RescTest.laws_of_qpinU`,
   `GlobalTheory.T.seeSawIteratedIntegralLawLastSteps_of_localFactorisation`,
   `GlobalTheory.T.seeSawFiniteCells_at_twistPlaces_of_localFactorisation`, `GlobalTheory.QLawPf.oneChart` (617) containing
   `GlobalTheory.T.doubleStep_adelicIntegral_finiteTwistPlaces` (588; predicate `ValQ` not resolved by the index:
   `rhq sig GlobalTheory.SeeSaw.ValQ` fails, candidates `GlobalTheory.QVal.valQ`), `isIteratedQuotientIntegral_finset_sum`,
   `per_sum` (~3,200 in all).
10. L14: `prim_std`, `GlobalTheory.Fam.lattice_eq_base_off_twist_alt`, `GlobalTheory.T.true_geometry_local_data_alt`,
    `GlobalTheory.T.true_geometry_reduction_level_alt` (~180); the scalar `host.xi0` not read.
11. L15: `GlobalTheory.T.nonzero_scalars_roots_of_unity_alt` (233), `...weilOK_of_rank_one_gram'`,
    `...quadratic_family_level_identity_alt` (41), `...cls_pin_d_of_true_family` (519),
    `...thetaLifts_all_charts_eq_classSum`, `GlobalTheory.KJAvg.avg_span`, `...seeSawLastPeriodFactorization_of_classData` (57),
    `...seesaw_scalar_forms_laws_on_class_data`, `GlobalTheory.KJInf.valC_poly`, `GlobalTheory.RealEqWeil.weilDatum_realEq`,
    `GlobalTheory.Chain.StepVac.hasInfExp_of_order`, `...type_data_unit_shift_relation_alt` (145) with
    `GlobalTheory.FinPl.RamUnit.ramUnitary_holds`, `...seeSawTuple_kernelBack_of_classKernelData`,
    `...lastPeriodClasses_give_tailReading`, `...definiteLift_comm_levelPrimeOperators` (17),
    `...splitLiftExactConstant_proof`, `...type_data_local_relation_alt`, `...root_of_unity_theta_twist_alt`,
    `GlobalTheory.SeeSaw.{mono_unitRatio, mono_ne_zero, mono_pow_eq}`, `...cI_mul_prod_idx_eq_cI_mu0` (18),
    `GlobalTheory.Mem.Col2.TC.stepZeroTwist_reference_tuple_eq_id` (~1,200).
12. Statement pass of (W1)-(W6) and of L1 (a), (b), (e) (see STATEMENT PASS, INCOMPLETE).

Summary of evidence: the theorem's assembly and all 15 lemma assemblies are PROOF-READ at the top level
(except L2 and L9, see above); L2, L3, L4 are complete; L5, L8 and Step 7 of L15 are complete given SR inputs.
About 9,000 of the 9,658 dominated declarations sit in the ledgered sub-cones and were not read.

## Harness
`python build_section.py sections/P6_S6_e.tex --name P6_S6_e` : OK, pages=24, undefined control sequences: 0,
undefined references 62 (all to other sections and Appendix A), multiply defined labels 0, overfull boxes > 10pt: 5
(max 50pt).

## REVIEW RESPONSES
Referee pass (review: `paper/tex/reviews/P6_S6_e.review.md`). Lean re-read for every change: `IsJ`, `LeadingReadAt`,
`ReadsCoefficients`, `ReadsG`, `LevelCondition`, `LevG`, `GeometricFamilyConditions.top1`, `ChartAtZeroCondition`,
`GeometricFamily.Is/.True`, `ColumnOutputCondition`, `QFam.Pins`, `QLevAlt`, `colSide_alt` (FX/FT := Set.mem_univ,
FY := Iff.rfl), `lawsLinks_of_geo_rows_cols_alt` (all steps), `pins_finiteIntegrals`, `PlaceLaws` (field order = PL1..PL12),
`FamilyRatioCondition` + `UnitRatio`, `ratio_total_unitRatio_of_parts`, `Ranks.rS` (= m/2-1; `m_even`, `two_le_m`),
`Framed`, `RowsAut.g : Nat`, `FamilyCharacter.ColOK`, `cI_mul_prod_idx_eq_cI_mu0`, `root_of_unity_theta_twist_alt`,
`mono_unitRatio`, `placedP_of_allTrue`.
1. [major] L1 (R1) "reading map": fixed. Now injective + range equal to the value space of u + archimedean equivariance (`IsJ.inj/.range/.eqv`).
2. [major] L1 (W3) "leading read at level 1": fixed. Now (R1)-(R3) at (u, j, 1), 1 the identity of U(X')(A) (`top1 : LeadingReadAt W u j 1`, third argument x : GA D X'). Same fix in the proof of L9.
3. [major] L4 chart-at-zero condition missing the surjectivity conjunct: fixed (clause added; the L4 proof notes it is unused there; it is now cited in L15 Step 6, Lean `h4`).
4. [major] L9 (i) missing `top` (leading read at (u, j_a, b_T)) and beta_a = b_0: fixed. (i), (ii) now list the fields of `GeometricFamily.Is/.True` in order.
5. [major] L13 (C5) missing FX/FT, (C3) "pins" without content: fixed. (C3) states Q(w0) = places of Q_s and c_Q(w0)(j) = prod_i (idx_i(j+1) idx_i(j+2))^{-1} (`Pins.places/.cQ`); (C5) now has level, rational vectors, typed sets (FY, FT), forms (FX), combinations/translates/kernel coefficients. Proof of L13 notes FX, FT are the full sets (mem_univ) and FY is definitional.
6. [major] L15 Step 5 used L5 without its hypothesis; Step 4 attributed the class pin data to "the leading read in (W2)": fixed. Both now cite the leading-read clause of L9(i) (Lean `ha.top`); Step 5 says j_f = j_a, g_f = g_a.
7. [major] L15 Step 7 used "the formula for c_Q in L13" (a proof-internal construction): fixed. Now cites (C3) (pins formula, w agrees with w0 in c_Q) and the comparison lemma with idx_i the local orders of Q_s (inputs: (W1), row-coherence, coherence of v_a, vector tie, (C3), level clause of (C5)).
8. [major] Statement pass of (W1)-(W6) and L1 (a), (b), (e) by role only: NOT repaired (needs Parts XIII/XIV and P6.S6.R43a/b/g, which come later). Consolidated ledger item (12) updated to say so.
9. [minor] (FR) quotient with possibly zero denominator (Lean x/0 = 0): fixed. (FR) and theorem (viii) now include c_Bot(t_s) != 0, c_Bot(t_s0) != 0, with a sentence on the equivalence with the Lean form; L15 Step 7 concludes it from L3.
10. [minor] L3 restricted to the twist set of W (Lean: arbitrary index type): fixed (arbitrary index set frak S; kappa_j(sigma) defined when j+2(sigma+1)+2=m).
11. [minor] Lean identifier rec_7 / "in Lean" in L1: removed.
12. [minor] L1 said the template restriction is needed in L11 (false: L11 is for any point) and omitted L9: fixed (L9, L13, L14, L15 and the theorem; L11 now says "D arbitrary").
13. [minor] L1(b) asserted e^0_{u,mu0} = id as data: removed; it is cited in L15 Step 5 as the quoted theorem for template points (`TC.stepZeroTwist_reference_tuple_eq_id`, ledger L15).
14. [minor] Remark L1r asserted Q(s_0) = empty without evidence (unused): removed; replaced by the (true) remark that 1 <= r_S is a separate hypothesis.
15. [minor] Notation not that of R25/R32 although claimed: fixed by a dictionary paragraph at the head (CT = CC_Upsilon, io_T = io^Upsilon_{m-2}, e_{j,alpha} = e_j(alpha), rd_j = r_j, per_j = per_{j,rho}, e*phi), the law names (com) ... (RdX) of R25, place laws (PL1)-(PL12) and "admissible place-wise description" of R32.L1 (used in L3, L12, L13, L15), common data written frak c, place data frak v, frak w; twist-place family renamed Q_s (F^X, F^Y, F^T are sets of R32).
16. [minor] Fixed letters reused: psi (columns, additive character) -> varsigma, e_W; epsilon (units) -> upsilon; o (type datum) -> sans-serif o; j (reading map) -> sans-serif j; q' -> frak q; k' -> l; varrho double meaning in L1 -> row form renamed rw_s(F), (LC) scalar c_Sigma; L13 rescaling scalars varsigma_s -> varkappa_s. Not renamed: the decorated r', e', n' (kept as primed symbols).
17. [minor] L1 (R3) "level condition of the leading map" and "reads" undefined: fixed (precise level condition `LevG` and the reading identity lambda(v)(h b) = |Stab(c)| period(e_W^{-1}(delta_c j(v)), G), `ReadsG`); the member structure (classes, Wrow, e_W, period, column period) moved to L1(b); L5 (M3) now derived from this definition.
18. [minor] up^i "composition in increasing i'" ambiguous: fixed (recursive definitions of col_i, up^i as in `Tup.col`, `Tup.up`).
19. [minor] L13 (C8) used c_0(j) != 0 without citation: fixed (pinned-data clause of the truth of a, Lean `haT.pinX.mv`).
20. [minor] L15 Step 3 misattributed the top sphere law and under-cited the vector form; Step 6 omitted inputs: fixed (top sphere from the quadratic family level identity; vector form clause by clause with (C3), (C5), (C6), (C7), shape condition, vector tie; Step 6 lists coherence of v', vector form, shape condition for v_k, chart-at-zero clauses incl. surjectivity).
21. [minor] Evidence tags (PROOF-READ, statement read) printed in ledger remarks: reworded ("the proof above follows ...", "used as stated and not reconstructed").
22. [minor] L14 primitivity sentence garbled: rewritten (coordinate pi_u with pi_u * conj(pi_u) = T_u, T_u not in p; criterion of `prim_std`); proof now attributes every clause to the clause of L9(i) it uses.
23. [minor] Conventions said conditions on m/2 are empty for m odd: fixed (m even, m >= 2, r_S = m/2-1, m = 2r_S+2 always; index n of the formalization explained).
24. [minor] "Framed" used (.)^{-1} silently, g_X stated in O_F: fixed (g_X is a natural number; explicit convention 0^{-1} := 0).
25. [minor] Real package over an extra datum of D (sizes, ties, instances, constants, division data) not mentioned: added in L1(a) and the theorem.
Harness after repair: `python build_section.py sections/P6_S6_e.tex --name P6_S6_e`: OK, pages=27, undefined control
sequences 0, undefined references 72 (all to other sections and Appendix A: A.4.4, A.6.1-3, P2.S4.R01b, P3.S4.R14,
P6.S2.R01, P6.S3.R01, P6.S6.R13, R25, R30, R32, R32.L1, R42a, R43a/b/g), multiply defined labels 0, overfull > 10pt: 3.

## CLOSURE
Closing edit (job P6_S6_e). 12 Ledger remarks before; 7 after (`L8led`, `L9led`, `L12led`, `L13led`, `L14led`,
`L15led`, `Ledger`). The labels `L5led`, `L6led`, `L7led`, `L10led`, `L11led` are kept on remarks retitled
"Formal sources of ..." (the appendix table P16_S13_a cites them). New lemmas: `res:P6.S6.R42.L16` (positivity of the
period form), `L17` (step vectors under level lifts), `L18` (level translations along the chain), `L19` (the
archimedean transports span). Build: 35 pages, 0 undefined control sequences, every \cref resolves in the file or in
the label index.
Legend: PR = PROOF-READ, SR = STATEMENT-READ.

Per Ledger item (kind; declarations read; action):
- L5led (M2) positivity: kind 4. `TailColumnRecursion.pos_0` PR, `pos_G` PR, `pos_core` PR,
  `Formalism.L2.Forms.ValuationAtPrimes` (fields `eW`, `ptC`, `ipP`) SR, `PerRed.eW_rep_o` PR,
  `PerRed.exists_orthonormal_frame₂` PR (top), `LvT.PendExample.nfAll_pos` PR, `nfAll`, `REAL.fockF` (defs) SR.
  Written as L16 with the period-form paragraph before it; (V1), (V2) are properties of the valuation data supplied by
  the real package (`W.R.T.cols.forms u`, `W.R.T.tw.pt.val`).
- L5led twisted value map `sg_eq`: kind 3 (PR). Range `fic_val`: kind 3 (PR). Column recursion `tcol_alt`,
  `rec_chain`: kind 3 (PR). Reference-tuple identity `referenceTuple_familyPeriod_eq_period`: kind 3 (rewrite by the
  field `perCol_base_eq_PtilCol` and the Claim). Pointers placed in the proof of L5.
- L6led (i) `vector_of_mem_extra_projection`: kind 4. `TopLevelP.vector_of_mem_cxp` PR, `mem_CXP_of_good` PR,
  `exists_lift_eigen` PR, `toMap_eigen` PR, `toMap_shift` PR, `mem_multT_withP` PR, `FormAction.act_eq_translate` PR,
  `opF_goodAt_type` SR. Written in the proof of L6 (properties (A) action tie, (B) good part) with L18(c).
- L6led (ii) `RowDescent.down_eq_thDn`: kind 3 (PR). (iii) `RealDat.chain_of_weak` PR, `RealDat.IsChain` SR: kind 3
  (weak chain + existence give a chain; the chain identity is a defining clause).
- L6led (iv) `e_zero_theta_descent_eval_alt_alt`: kind 4. `GoodFix.e_zero_theta_descent_eval_alt_bis` PR, `good_fix` PR,
  `goodProjector_fixes_compositeThetaLift_of_fixed` PR, `thDn_act` PR, `ChainLiftEquiv.thDn_shift` PR, `stepX` PR,
  `ChainEquiv.step` PR, `multT_eq_zero_of_apply_eq_zero` PR, `MultFinite.schurMult` PR, `RealDat.e0`, `gaL`, `actL`,
  `eC`, `Lev.IsLevelLift`, `actG0`, `flagL`, `flag1L` (defs) SR, `StepVecLaw.stepVec_lifts` PR, `StepVecLaw.step_law` PR,
  `lastVector_lift_pair_flagLevel_characters` SR, `liftsExist_chain` PR, `parahoricLevel_liftsExist` SR,
  `finiteGroupAction_preserves_principalFlagMultiplicity` SR, `FockVecSum.fockVec_eq_sum_alt` SR,
  `LiftVol.lift_levelP_alt` PR, `chain_projection_level_character_alt` SR, `Fam.Inhab.step_eigen` PR. Written as L17,
  L18 and step (iv) of L6. The separation of multiplicity spaces is cited as P6.S3.R02(d),(j) (written elsewhere).
- L7led coherence of base chain data and stages: kind 3 (`BaseChain.com_is_alt` PR, `stage_y_is` PR); reach:
  `reach_stageY_dn` PR, `chainX_is_succ_succ` PR, `stepY_is_alt` PR, `stepY_isIo_alt` PR (lift identity with measure
  |H|^{-1} nu: kind 4, written through L18(e)); `initial_tuples_mem_stageY_zero_CC` PR: kind 3.
- L8led (B) `botHyp_match_alt` PR, `matches_mul_of_mem_rJ'` SR: kind 3 (proof sentence added in item (B)).
- L8led (C) `matching_translates_bottom_alt` SR, `matches_differ_central_alt` PR, `LevNorm.matches_differ` PR: reduction
  to the normaliser statement (N) written in L8; (N) `LevNorm.setting_normaliser` PR (top) remains: kind 5 (about 195).
- L8led (A) `exists_isAt_of_placed_framed` SR, `MiTop.exists_isAt_alt` PR (top): kind 5 (about 456).
  (D) `placed_bessel_compatibility_alt` SR (via `matching_coset_alt`): kind 5 (about 264).
- L9led: `all_true_family_geometry_alt` SR (138), `core_data_of_point` SR (539), `all_true_family_geometry_column_alt`
  SR (35), `exists_geoAll_alt` PR: kind 5 (two items); ledger rewritten with the content of each.
- L10led `vec_lev` PR, `top_vec` PR, `PlaceDatum.stepVecExists` PR, `ChainEquiv.places_sep` SR: kind 3. `ioY_mem` PR,
  `top_mem` PR: kind 4 (L18(d)). `cp_le`, `cxp_le`, `cp_iff` PR: kind 3. `Lift.chrStep` PR (definition): kind 3; the
  step character of a Bessel step is chi_{T,j+1} = mu_{j+1}(s) by P6.S3.R01(1).
- L11led spanning `itSpans_MY_succ`, `itSpans_MY_last_MX` SR, `SpanY.itSpans_pk_alt` PR, `ItOnto.kfinSpan_le_span_it` PR:
  kind 4 (L19), classical inputs A.6.1, A.6.2 cited.
- L11led lift identities `lift_s_eq_ci_smul_io` SR, `LiftVol.liftS_pt_eq_cI_smul_io` PR: kind 4 (L18(e) + measure
  normalisation, c_I(j) = |H| kappa_{j+1} vol_j). `GeoMeas.cIOf_ne_zero` PR: kind 3. `theta_pureTensorO` PR: kind 3.
  `coCpt_of_isAniso_or_posDef` SR: kind 2 (A.6.3(a)).
- L12led `kap_ne_zero` PR, `is_withCG` PR, `weilOK_of_tau` PR, `unrOn_mono` PR: kind 3. Laws (1)
  `seesaw_levelPrime_law_all_tuples` (568), (2) `seeSawUnfolded_support_and_value_at_fixed_level` (196), (3)
  `seesaw_support_off_level_of_lattice_shape` (83), (4) `seeSawUnfoldedVacuaOfShape_proof` / `VacShape.vacOfShape`
  PR (top): kind 5 (four items).
- L13led: inputs (I1)-(I6), the column-data sources and the (C4) twist-place laws: kind 5 (three items); wording
  finalised, nothing removed.
- L14led `FamPlaced.prim_std` PR: kind 4 (primitivity argument written). `lattice_eq_base_off_twist_alt` PR: kind 4
  (inclusions T_u L in L_b in L, written). `Host.xi0` PR (definition): kind 1 (xi_0 = -(N c_K sqrt(-d))^{-1} from the host,
  res:P2.S5.R05; the element of P6.S3.R01(8)). `true_geometry_local_data_alt` SR (via `levTrace_mem_alt` PR top),
  `true_geometry_reduction_level_alt` SR: kind 5 (two items); their statements are now printed in the ledger.
- L15led `stepZeroTwist_reference_tuple_eq_id` PR: kind 3 (Step 5). `mono_unitRatio` PR, `TDat.mono` (def) PR: kind 3.
  `root_of_unity_theta_twist_alt` SR, `TupRoot.weil_tuple_root_alt` PR: kind 3 (mu_i(s) = mu_i(s_0) xi_s, xi_s of finite
  order by the level hypothesis). `cI_mul_prod_idx_eq_cI_mu0` SR, `StepConst.cI_mul_idx_alt` PR (first 40 lines): kind 4
  (volume-index argument written in Step 7). Remaining (non-zero scalars, Weil condition, level identity, real equality,
  class pin data and its consumers, unit shift relation): kind 5 (six items).
- Ledger (consolidated) items (1)-(11): duplicates of the per-lemma items above. Item (12) statement pass of (W1)-(W6)
  and of L1 (a), (b), (e): kind 5; remark rewritten (node gap cited as defined after P6.S3.R01, checked: the field
  `PackageHypotheses.gap` is `ThetaSourceAction.NodeGap`; R43a/b/g cited).

### DELEGATED TO THE FORMALIZATION
- `GlobalTheory.PerRed.eW_rep_o` (PR): values of point vectors are polynomial functions; unfolding of ptC.
- `GlobalTheory.PerRed.exists_orthonormal_frame₂` (PR): a positive definite Gram matrix is congruent to 1.
- `GlobalTheory.MiTop.TailColumnRecursion.pos_core` (PR): a sum of non-negative reals vanishes only if each term does.
- `GlobalTheory.MiTop.TailColumnRecursion.tcol_alt`, `.rec_chain` (PR): same recursion on both sides.
- `GlobalTheory.MiTop.TailColumnRecursion.fic_val` (PR): membership unfolding.
- `GlobalTheory.MiTop.TailColumnRecursion.sg_eq` (PR): both signatures equal the HC parameter minus rho (fields).
- `GlobalTheory.MiTop.TailColumnRecursion.referenceTuple_familyPeriod_eq_period` (PR): rewriting by a field and the Claim.
- `Formalism.IndefR.Links.RealDat.chain_of_weak` (PR): conjunction of weak chain property and existence.
- `GlobalTheory.StepVecLaw.om_vac`, `GlobalTheory.T.typePlaceDatum_blockTriangular_move`,
  `GlobalTheory.T.twistPlaceDatum_parabolic_move`, `GlobalTheory.T.weilRep_theta_datum_half_eq_smul`,
  `GlobalTheory.T.lastVector_lift_pair_flagLevel_characters` (SR): character bookkeeping of the Weil action on the
  e-place model and of the block characters (the computation is described in the proof of L17(a)).
- `GlobalTheory.StepVecSum.stepVec_eq_sum`, `GlobalTheory.FockVecSum.fockVec_eq_sum_alt` (SR): decomposition of the
  H-character factor into translates (described in L17(b)).
- `GlobalTheory.ChainLiftEquiv.liftsExist_chain` (PR), `GlobalTheory.T.parahoricLevel_liftsExist` (SR): surjectivity of
  reduction GL_n(O_P) -> GL_n(F_P) at split places.
- `GlobalTheory.FlagAction.finiteGroupAction_preserves_principalFlagMultiplicity` (SR),
  `Formalism.IndefR.Lev.level_action_spec` (SR): conjugation by level lifts preserves the principal level.
- `GlobalTheory.ChainOnto.LevelWithP.mem_multT_withP_iff` (SR): unfolding of (M3) for the level with H'.
- `GlobalTheory.FiniteFock.om_pureTensorO_of_finite`, `GlobalTheory.thetaKO_rat_left_and_eigen_right`,
  `GlobalTheory.ChainEquiv.integral_shift_lift` (SR): finite-adelic Weil operators commute with archimedean creation
  operators; change of variables on a fundamental domain.
- `GlobalTheory.T.chain_projection_level_character_alt` (SR), `GlobalTheory.Fam.LiftVol.lift_levelP_alt` (PR): (M3) at
  level elements; finite sum.
- `GlobalTheory.FormAction.act_eq_translate` (PR), `GlobalTheory.TopLevelP.toMap_shift` (PR): action tie of the real
  datum transported to the top map.
- `Formalism.IndefR.CxPass.LevelOperators.opF_goodAt_type` (SR), `GlobalTheory.GoodFix.good_fix` (PR): group-algebra
  computations with the good idempotent.
- `GlobalTheory.TopLevelP.mem_CXP_of_good`, `GlobalTheory.GoodFix.thDn_act`,
  `GlobalTheory.GoodFix.goodProjector_fixes_compositeThetaLift_of_fixed`,
  `GlobalTheory.RowDescent.piTensorProduct_lift_postOn_eq_of_fixed`, `GlobalTheory.RowDescent.down_eq_thDn` (PR):
  formal assemblies of the argument written in L6.
- `GlobalTheory.T.baseChain_com_z_is_of_pkHyp`, `..._stageY_is_of_pkHyp_of_lt`, `..._stageX_is_of_pkHyp`,
  `GlobalTheory.T.mem_stageY_zero_cc_of_mem_zero_set`, `GlobalTheory.BaseChain.reach_stageY_dn`,
  `GlobalTheory.BaseChain.stepY_is_alt`, `GlobalTheory.BaseChain.stepY_isIo_alt`, `GlobalTheory.BaseChain.chainX_is_succ_succ`
  (PR top): clause-by-clause verification of stages and steps; induction on the reach.
- `GlobalTheory.Fam.FamInhab.vec_lev`, `.top_vec`, `.ioY_mem`, `.top_mem`, `.cp_le`, `.cxp_le` (PR),
  `GlobalTheory.PlaceDatum.stepVecExists` (PR), `GlobalTheory.ChainEquiv.places_sep` (SR): construction T(h_fin), unfoldings.
- `GlobalTheory.T.kFinite_vectors_discrete_series_smooth_absolutely_irreducible` (SR; from A.6.2(a)),
  `GlobalTheory.T.real_intertwiner_values_kFinite` (SR), `GlobalTheory.T.lieAction_fockOperators_scalars_trace` (SR:
  Fock-model formula for the Lie action), `GlobalTheory.T.exists_realIntertwiner_ne_zero_KFinite_tensor` (SR: density),
  `GlobalTheory.T.piTensor_submodule_eq_top_of_absolutely_irreducible_stable` (SR: tensor product of absolutely
  irreducible modules), `GlobalTheory.Chain.StepVac.stepsOK` (SR).
- `GlobalTheory.Fam.LiftVol.liftS_pt_eq_cI_smul_io` (PR), `GlobalTheory.Fam.GeoMeas.cIOf_ne_zero` (PR),
  `GlobalTheory.Chain.InnerSteps.theta_pureTensorO` (PR), `GlobalTheory.Unf.CoCptOf.coCpt_of_isAniso_or_posDef` (SR).
- `GlobalTheory.MiTop.botHyp_match_alt` (PR), `GlobalTheory.MiTop.matches_mul_of_mem_rJ'` (SR).
- `GlobalTheory.SeeSawAll.kap_ne_zero`, `.is_withCG`, `.weilOK_of_tau`, `.unrOn_mono` (PR).
- `GlobalTheory.FamPlaced.prim_std` (PR), `GlobalTheory.Fam.lattice_eq_base_off_twist_alt` (PR).
- `GlobalTheory.Mem.Col2.TC.stepZeroTwist_reference_tuple_eq_id` (PR), `GlobalTheory.SeeSaw.mono_unitRatio` (PR),
  `GlobalTheory.T.root_of_unity_theta_twist_alt` (SR; `TupRoot.weil_tuple_root_alt` PR),
  `GlobalTheory.T.cI_mul_prod_idx_eq_cI_mu0` (SR; `StepConst.cI_mul_idx_alt` PR, first 40 lines: index of the local
  level group, bookkeeping of the argument written in Step 7).

### Editors' items (closure)
- "re-check the root of P6.S6.R42a": dismissed (concerns P6_S6_f / blueprint).
- "A.6.1, A.6.2, A.4.4 should be added to the deps": dismissed (blueprint-only).
- Review: e^0_{u,mu0} = id to be cited where used: applied (Step 5 of L15, with its one-line reason).
- Review item 8 (statement pass by role): kept open as item (12) of `res:P6.S6.R42.Ledger`; node gap now cited.


## AUDIT REPAIR

Audit report: `paper/tex/reviews/audit_FA6_04.md` (items 3, 4 and 5 on `res:P6.S6.R42.L9`, `res:P6.S6.R42.L9led` and `res:P6.S6.R42.L12`; items 1, 2 and 6 on `res:P6.S6.R42.L2`, `res:P6.S6.R42.L3` and `res:P6.S6.R42.L13` required no proof changes). Neither corrected statement required modification, and no in-file helper lemma required statement alignment.

### `res:P6.S6.R42.L9` (and Step (1) of `res:P6.S6.R42`)
- **Statement verification**: Checked against `GlobalTheory.T.all_true_family_datum_alt` (`CoreDataOfPointStatement.lean:19-20`) and `GlobalTheory.GeoExists.exists_geoAll_alt` (`CoreDataOfPoint.lean:133-145`); clause (iii) is `∀ r s, (a.g.oT B.R.m rfl).iA r s = if r.val = s.val then 1 else 0`, matching the auditor's corrected first-matrix condition $(i_1)_{l,l'}=\delta_{l,l'}$ (`res:P6.S6.R13`(d)).
- **Lean declarations read**:
  - `PROOF-READ`: `GlobalTheory.T.all_true_family_datum_alt`, `GlobalTheory.GeoExists.exists_geoAll_alt`, `GlobalTheory.GeoExists.core_data_of_point` (`CoreDataOfPoint.lean:50-145`), `GlobalTheory.MiTop.famAllQ_of_allTrue_alt` (`FamAllQOfAllTrue.lean:38-54`).
  - `STATEMENT-READ`: `GlobalTheory.T.all_true_family_geometry_alt` (`ExistsXgeoStatement.lean:17-18`), `GlobalTheory.T.all_true_family_geometry_column_alt` (`DataPreTStatement.lean:16-17`), `GlobalTheory.Mem.Col2.base_fields_primes_ok` (`BaseFieldsPrimesOk.lean:18-23`), `Formalism.L2.Col.T_notMem_vGs` (`DecoFin.lean:1907-1912`), `GlobalTheory.Mem.Col2.TC.Q_notMem_of_ok` (`IsTwIffCanonEq.lean:78-80`); definitions `GlobalTheory.Fam.GeometricFamily`, `GeometricFamily.Is`, `GeometricFamily.True`, `GlobalTheory.GeoExists.geometricDatumOfFamily` (`GeoAll.lean:28-78`, `CoreDataOfPoint.lean:50`).
- **What was added**:
  - Updated the proof sketch of `res:P6.S6.R42.L9` following `exists_geoAll_alt`: Step 1 (`all_true_family_geometry_alt`) supplies coherent definite data $(x_j)$ ($j\le m$) and vacua pinned to the template lattices with constants $c_0(j)$, $\mathbf b_T=1$, an orthogonal decomposition $X_m=X'\perp L_z$ whose first matrix $i_1\in M_{\rk X_m\times\rk X'}(E)$ (`res:P6.S6.R13`(d)) has $(l,l')$-entry $\delta_{l,l'}$, the lattice of $X'$, the line vector $\zeta_0\in L_z$ of norm $T_u$, the top embedding and $z_0$ clauses, orthogonal lattice decompositions at all finite places, and standard local frames at the level and twist places; Step 2 (`core_data_of_point` with `all_true_family_geometry_column_alt`, using `base_fields_primes_ok`, `T_notMem_vGs` and `Q_notMem_of_ok`) extends this datum while retaining $(x_j)$, the vacua, $L_z$, the orthogonal decomposition $X_m=X'\perp L_z$, $\zeta_0$, $\mathbf b_T$, the lattice of $X'$ and $c_0(j)$ (`geometricDatumOfFamily A = a`, `A.c₀ = c₀`), assembling (i), (ii), (iii) and (iv).
  - Updated Step (1) of the proof of `res:P6.S6.R42` (`famAllQ_of_allTrue_alt`) to state that the orthogonal decomposition $X_m=X'\perp L_z$ of $\mathsf a$ has first matrix $i_1$ (`res:P6.S6.R13`(d)) with $(l,l')$-entry $\delta_{l,l'}$, matching `res:P6.S6.R42.L9`(iii) and the hypothesis of `res:P6.S6.R42.L13` in Step (3).
  - Deleted the temporary audit-repair sentence appended by the auditor at the end of `res:P6.S6.R42.L9led`.
- **What remains**: The audit-repair discrepancy is resolved. The pre-existing ledgered constructions `(1)` `GlobalTheory.T.all_true_family_geometry_alt` (dom 138), `(2)` `GlobalTheory.GeoExists.core_data_of_point` (dom 539) and `(3)` `GlobalTheory.T.all_true_family_geometry_column_alt` (dom 35) remain recorded in `res:P6.S6.R42.L9led` (about 720 declarations, unchanged from closure).

### `res:P6.S6.R42.L12`
- **Statement verification**: Checked against `GlobalTheory.T.seeSaw_latticeFramePins_finiteIntegralLaws` (`SeeSawLatticeFramePinsFiniteIntegralLawsStatement.lean:13-15`) and `PlaceLaws.lean` / `VacOfShape.lean`; all audit corrections (bi-operators $\mathrm{op}_j$ on $\mathrm W(X_j,X_{j+1})\times\mathrm W(X_{j+1},X_{j+2})$, $\kappa_j(\mathfrak v)=\varpi_j(\sigma)$, step/top unramifiedness `UnrOn (offP v (w s))` outside $P_G(\mathfrak v)\cup Q(\mathfrak w_s)$, kernel unramifiedness `UnrK (· ∈ v.tP)` of $\kappa\omega_j$ at $P_T(\mathfrak v)$, and target splitting character $\chi^s_W(j,\rho)$ for $j,\rho\in\N$ with $j+2\rho+2=m$) match the Lean statement.
- **Lean declarations read**:
  - `PROOF-READ`: `GlobalTheory.T.seeSaw_latticeFramePins_finiteIntegralLaws`, `GlobalTheory.SeeSaw.pins_finiteIntegrals`, `GlobalTheory.SeeSawAll.real_pos_of_open_compact`, `GlobalTheory.SeeSawAll.level_open_compact`, `GlobalTheory.SeeSawAll.vr_ne_zero`, `GlobalTheory.SeeSawAll.kap_ne_zero`, `GlobalTheory.SeeSawAll.is_withCG`, `GlobalTheory.SeeSawAll.weilOK_of_tau`, `GlobalTheory.SeeSawAll.unrOn_mono` (`SeeSawLatticeFramePinsFiniteIntegralLaws.lean:25-126`), `GlobalTheory.SeeSaw.VacShape.vacOfShape` (`SeeSawUnfoldedVacuaOfShapeProof.lean:24-58`).
  - `STATEMENT-READ`: `GlobalTheory.T.seesaw_levelPrime_law_all_tuples`, `GlobalTheory.T.seeSawUnfolded_support_and_value_at_fixed_level`, `GlobalTheory.T.seesaw_support_off_level_of_lattice_shape`, `GlobalTheory.T.seeSawUnfoldedVacuaOfShape_proof`, `GlobalTheory.T.seesaw_place_laws_give_finite_integral_laws`; definitions `GlobalTheory.SeeSaw.{BiOp, VCom, VTup, VCom.K, VCom.vr, VCom.kap, VCom.Is, offP, VForm, WeilOK, GSupp, GValue, VacLaw, TLaw, QLaw, QLast, QFin, CVEq, TopSph, PlaceLaws, Tup.UnrOn, Tup.UnrK, OffOfShape, VacOfShape, TOfShape}` (`PlaceLaws.lean:20-285`, `VacOfShape.lean:98-121`), `GlobalTheory.FinPl.Pl` (`IsSumFrame.lean:19`).
- **What was added**:
  - Rewrote the proof of `res:P6.S6.R42.L12` following `pins_finiteIntegrals`: stated `(1)` (`TOfShape`) with bi-operators $\mathrm{op}_j$, coherence of $\mathfrak v_T$, both step/top unramifiedness (`UnrOn`) and kernel unramifiedness (`UnrK`, for $j<m$ each $\kappa\omega_j$ is a Weil datum with splitting characters unramified at $P_T(\mathfrak v)$) at $P_T(\mathfrak v)$, and the formula for $c_T(\mathfrak w)(j)$ in terms of $\chi_W(j,\rho)$; stated `(2)` (`seeSawUnfolded_support_and_value_at_fixed_level`), coherence of $\mathfrak v'$ (`is_withCG`), and the compact-open Haar positivity argument for $\kappa_j(\mathfrak v)=\varpi_j(\sigma)\ne0$ (`kap_ne_zero`); stated `(3)` (`OffOfShape`) with $Q(\mathfrak w)\cap P_T(\mathfrak v)=\emptyset$ and step/top unramifiedness outside $P_G(\mathfrak v)\cup Q(\mathfrak w)$, and `(4)` (`VacOfShape`); then verified `(PL1)` to `(PL12)` for $(\mathfrak v',\mathfrak w_s)$, deducing step/top unramifiedness at $P_T(\mathfrak v)$ by restricting from the complement of $P_G(\mathfrak v)\cup Q(\mathfrak w_s)$ via $P_G(\mathfrak v)\cap P_T(\mathfrak v)=\emptyset$ and $Q(\mathfrak w_s)\cap P_T(\mathfrak v)=\emptyset$ (`unrOn_mono`) and citing the separate hypothesis on $\kappa\omega_j$ at $P_T(\mathfrak v)$ (`UnrK`) in `(1)` before applying `res:P6.S6.R32`.
  - Deleted the temporary unlabelled `Ledger` remark added by the auditor immediately after `\end{proof}` of `res:P6.S6.R42.L12`.
- **What remains**: The audit-repair discrepancy is resolved. The four pre-existing ledgered place laws `(1)` `GlobalTheory.T.seesaw_levelPrime_law_all_tuples` (dom 568), `(2)` `GlobalTheory.T.seeSawUnfolded_support_and_value_at_fixed_level` (dom 196), `(3)` `GlobalTheory.T.seesaw_support_off_level_of_lattice_shape` (dom 83) and `(4)` `GlobalTheory.T.seeSawUnfoldedVacuaOfShape_proof` remain recorded in `res:P6.S6.R42.L12led` (about 850 declarations, unchanged from closure).

### DELEGATED TO THE FORMALIZATION (added in AUDIT REPAIR)
- `GlobalTheory.Mem.Col2.base_fields_primes_ok` (`STATEMENT-READ`): template prime-datum fields hold (in particular $T_u$ is prime, hence non-zero).
- `Formalism.L2.Col.T_notMem_vGs` (`STATEMENT-READ`): the level prime $T_u$ lies in no base level place.
- `GlobalTheory.Mem.Col2.TC.Q_notMem_of_ok` (`STATEMENT-READ`): twist places of a good template are disjoint from the base level places.
- (`GlobalTheory.SeeSawAll.{kap_ne_zero, is_withCG, weilOK_of_tau, unrOn_mono}` were already listed under `DELEGATED TO THE FORMALIZATION` above and are now `PROOF-READ` in full and cited directly inside the proof of `res:P6.S6.R42.L12`.)

Build after audit repair: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S6_e.tex" --name P6_S6_e_g` gives OK, pages=37, undefined control sequences: 0, multiply defined labels: 0 (0 overfull boxes in edited paragraphs; CRLF preserved).

## CLOSURE (second closing pass, 2 Dec 2026)
Second closing edit (job P6_S6_e). Ledger remarks before this pass: 7 (`L8led`, `L9led`, `L12led`, `L13led`, `L14led`,
`L15led`, `Ledger`); after: 7 (every one of them still carries at least one item whose real argument is not on the
page; each was rewritten to list only what remains). New numbered results: `res:P6.S6.R42.L20` (lemma, the normaliser of
the row level), `res:P6.S6.R42.L21` (definition, the commuting vector tie), `res:P6.S6.R42.L22` (lemma, Weil condition,
unramified characters and the places), `res:P6.S6.R42.L23` (lemma, real equality). No statement of an existing numbered
result was changed in content (L1(e') gained a cross-reference to L21). Build: `build_section.py ... --name P6_S6_e_close`:
OK, 47 pages (was 37), 0 undefined control sequences, 0 multiply defined labels; every \cref resolves in the file or in
the label index (script `build/scratch_close_P6_S6_e/chk.py`). Legend: PR = PROOF-READ, SR = STATEMENT-READ, PR(top) =
proof body read at its top level (the chain of `have`/`obtain` steps), not every calculation.

Why the count did not drop: all remaining items bottom out in Lean structures that the paper records "by role" (the
type datum `TDat`, the shape condition, the local group data `GLoc` with about 50 fields, the G-pin condition, the
local group reading, the twist-place families `QFam`/`QStep`, the quadratic-extension reads, the class data of the
columns). Proving them on the page needs these structures unfolded first; this pass unfolded the one that the new
proofs use (`CommutingVectorTie`, now L21) and proved what can be proved with it.

Per Ledger item (kind; declarations read; action):
- L8led (N) normaliser of the row level: kind 4. `LevNorm.setting_normaliser` PR, `LevNorm.inst_normaliser` PR,
  `LevNorm.frame_normaliser` PR (first 90 lines and the end), `LevNorm.normaliser_core` PR (lines 157-226),
  `ScalInt.isScal_of_normalises` PR(top), `SymNorm.normaliser_unipSym_char` PR (lines 259-308; the remaining case
  analysis by structure), `SymNorm.hC_of` SR, `ScalW.scalar_diag_mod_g` PR(top), `T.scalar_complement_frame_diag_mod_conductor`
  SR, `FlagBasis.read_in_frame` SR (dom 91), `T.character_residueFields_eq_prod_genericShift` SR, `LevNorm.loc_split` SR,
  `T.symEdge_stable_submodule_eq_top` SR, `T.isScalarMulIntegral_of_conj_integral_generators` SR,
  `T.adjoin_range_GL_eq_top_matrix` SR, `T.adjoin_unitaryGroup_hermitian_local_eq_top` SR, `LevNorm.loc_inert` SR,
  `T.unitary_scalarMulIntegral_local_to_global` SR, `T.exists_normOne_with_residues_at_splitPlaces` SR,
  `Core.Mi.PinModel.exists_isTypePlaces` SR, `T.genus_type_places_pairwise_not_conjugate` SR,
  `T.exists_latticeFrame_lifting_spanning_vectors_mod` SR; definitions `LevNorm.midDiag`, `LevNorm.edgeVal`, `LevNorm.Keeps`,
  `L2.DIV.unipSym`, `unipCol`, `unip`, `symEdge`, `SymNorm.Prec`, `PoincareSetting.Hfin`. Written as Lemma L20 with a
  six-step proof; (C) in L8 now cites it. Hypothesis `X.B.I = instOf D` rendered as "the unitary group datum of the
  setting is the one attached to the point" (`instOf` itself not unfolded: by role). INFERRED and marked as explanation
  only: the order of the frame vectors after z^0, and the sentence that the (C7) congruences at the conjugate places
  follow from unitarity (it is forced by the equivalence proved in `read_in_frame`).
- L8led (D) compatibility: reduction written (kind 4) following `MiTop.matching_coset_alt` PR and
  `MiTop.mem_rJ_of_red_alt` PR; `MiTop.rJ_z` (def) SR. What remains, (D1) `T.placed_bessel_pair_relation_alt` SR (206) and
  (D2) `T.placed_bessel_pair_identity_alt` SR (51): kind 5.
- L8led (A) existence of translates: kind 5. `MiTop.exists_isAt_alt` PR (all 34 lines); its inputs named in the ledger
  with sizes (`exists_central_stab_of_transport_correction` 268, `central_adapted_element_property_alt` 33,
  `central_adapted_element_value_alt` 57, `indexZeroLevel_generated_by_local_unipotents` 70).
- L9led: kind 5 (two items). `XGeoStd.exists_xgeo_alt` PR (all 47 lines): the geometry is the explicit standard one;
  A.4.4 enters only through `T.exists_const_movedVacuum_all_tuples` (the constants c_0(j)). Ledger text sharpened.
- L12led: kind 5 (four items). `SeeSaw.VacShape.vacOfShape` PR (all), `SeeSaw.VacOfShape` SR: the vacuum law is derived
  from three statements on vacua which are not in the paper (`flatMapPreservesVacuum_proof`,
  `besselThetaContraction_extendByZero_vacuum_smooth`, `lastSeeSawDatum_of_vacua_is_vacuum_both`); recorded in the ledger.
  The sentence listing routine verifications (already pointers in the proof since the audit repair) was removed from the
  ledger.
- L13led (C4): `QColLaws.laws_resc_alt` PR, `QTw.laws_of_pin_resc` PR, `QTw.RescTest.laws_of_qpinU` PR with `qlaw_resc`,
  `qlast_resc`, `qfin_resc`, `inner` PR, `QLawPf.qLaw_of_pin` PR, `QLawPf.oneChart` PR, `QPl.ValQ` SR, `QPl.QStep` SR
  (fields), `QVal.ValQr` SR, `QVal.valQr_succ` PR, `T.doubleStep_adelicIntegral_finiteTwistPlaces` SR. Written in the
  proof of L13 as steps (1) rescaling (kind 4; note: only non-vanishing of the scalars is used, the periods being
  bilinear), (2) one chart (kind 3), (3) factorisation over the twist places and (4) induction on the number of places
  (kind 4, chain of intermediate statements). Remaining: the evaluation of the inner integral at one split place
  (`T.iteratedInnerIntegral_at_first_of_splitPlaces`, 259), the auxiliary statements of step (4), (PL9), (PL10) for pinned
  data: kind 5.
- L13led inputs (I1)-(I6) and the sources of (C1)-(C3), (C5), (C6), (C9): kind 5 (two items). `Fam.colSide_alt` PR (all
  188 lines, again), `QuadraticExtensionData` SR, `.Reads` SR (29 clauses), `Fam.readsExists_alt` PR,
  `QuadraticExtensionData.dat_exists` PR. Not reconstructible without unfolding the column chain objects (`TwDat`, `QExt`,
  live charts, rational data).
- L14led: kind 5 (two items). `FamTrace.levTrace_mem_alt` PR, `T.true_geometry_final_identity_alt` SR,
  `..._final_value_alt` SR, `..._final_relation_alt` SR, `..._final_property_alt` SR, `FamTrace.InLevelGroup`,
  `InLevelGroupOfY`, `LevelAtElement`, `KeepsPairsAlt`, `TraceAtElement` (defs) SR, `FamTraceChi.trace_chi_alt` PR,
  `T.true_geometry_reduction_level_alt` SR. The ledger now states the four comparisons and the character comparison
  precisely.
- L15led Weil-condition lemma: kind 4. `T.weilOK_of_rank_one_gram'` SR, `FamChars.weilOK_of_rank_one_gram` PR (all 72
  lines), `FamChars.eta_unr_alt` PR, `Fam.WeilTup.weilOK_fam_alt` PR (all 75 lines), `MuUnrOff.mu_charUnramAt_alt` PR,
  `T.charUnramAt_of_not_under_pk` SR, `ConjOverQuad.div_or_conj_div` SR, `SeeSaw.WeilOK` SR, `Tup.UnrOn`, `Tup.UnrK`,
  `offP`, `CharUnramAt` (defs) SR, `IndefR.Links.LevCh.Is` SR (22 clauses), `IndefR.Lev.IsTwistPlaces` SR,
  `RealDat3.Char3` SR, `WeilDatumExistence.weilDatumExists` PR, `WeilDatumExists` SR, `SeeSaw.GLoc.Chars` SR,
  `TupChars.gLoc_chars_of_gRead` SR (kind 3 pointer for clause (v)). Written as Lemma L22; L15 Step 3 and L13 (C4) cite
  it. The existence of Weil data with prescribed splitting characters is proved in the formalization (kind 2, pointer).
- L15led real-equality lemma: kind 4. `T.realEq_of_colOK'` SR, `Fam.realEq_of_colOK_alt` PR, `RealEqWeil.weilDatum_realEq`
  PR, `Chain.StepVac.hasInfExp_of_order` PR, `WeilChange.exists_weilDatum_twist` SR, `OneMapRef.RealMove.exists_root` SR,
  `WeilUniq.weilDatum_unique` SR, `SeeSaw.RealEq` SR. Written as Lemma L23; L15 Step 4 cites it. (W1) is a hypothesis of
  the Lean statement but is unused in its proof (`intro ... _ f hf`); the text says so.
- L15led non-zero scalars: kind 5. `StepVacForm.main_alt_alt` PR (all 50 lines); three inputs named in the ledger.
- L15led quadratic family level identity: kind 5. `T.quadratic_family_level_identity_alt` SR.
- L15led class pin data and consumers; unit shift relation: kind 5 (two items); `Fam.lawsLinks_of_geo_rows_cols_alt`
  re-read at the call sites (lines 43-144).
- Ledger (statement pass): the commuting vector tie of L1(e') is now defined (L21; `Fam.CommutingVectorTie` SR all nine
  fields, `FinPl.Moves`, `latV`, `latMul`, `idAt`, `CombAt` SR): kind 4. First-level unfolding of (W1)-(W6) written in
  the Ledger remark from `Fam.AllFamilyConditions`, `Fam.PackageHypotheses`, `MiTop.BottomHypotheses`,
  `MiS.HypothesisAtPackage`, `MiS.LevelHypothesis`, `Fam.ValidRealPackage`, `Fam.GeometricFamilyConditions`,
  `AdForm.TwStdAlt`, `Fam.LevelCondition'` (all SR); `res:P14.S4.R14d` and `res:P14.S4.R10ae.L3` cited (kind 1). The
  field-by-field unfolding of the components below this level: kind 5.
- Checked and left: `Fam.LocalGroupReading` SR, `SeeSaw.GLoc` SR, `SeeSaw.GPin` SR (too large to unfold in this run;
  needed by L12, L14, L15 items).

Label index re-checked for objects that might be written elsewhere now (real package, bottom hypotheses, level
hypothesis, template, type datum, twist places, place laws, quadratic-extension reads, class pin, unit shift,
normaliser, Weil data): only `res:P14.S4.R10ae.L3` (true packages), `res:P14.S4.R14d`, `res:P6.S3.R01`,
`res:P6.S6.R43a/b/g`, `res:P6.S6.R32.L1` apply; `P6_S6_g` (ledger of R44) refers back to L1(h) for the same hypotheses.

### DELEGATED TO THE FORMALIZATION (second closing pass)
- `GlobalTheory.Core.Mi.PinModel.exists_isTypePlaces`, `GlobalTheory.T.genus_type_places_pairwise_not_conjugate` (SR):
  existence of a set of type places, no two conjugate; properties of the host primes.
- `GlobalTheory.T.exists_latticeFrame_lifting_spanning_vectors_mod` (SR): a basis of a free module lifting a basis modulo g.
- `GlobalTheory.FlagBasis.read_in_frame` (SR; dom 91), `GlobalTheory.T.character_residueFields_eq_prod_genericShift` (SR):
  translation of the congruences defining (K_2, chi_2) into matrix terms; the two ideas (unitarity at the conjugate
  places, factorisation of the additive character over the residue fields) are stated in the text.
- `GlobalTheory.LevNorm.loc_split` (SR): an integral local matrix at a non-self-conjugate place extends to a unitary
  integral adelic matrix supported at the place and its conjugate.
- `GlobalTheory.T.symEdge_stable_submodule_eq_top` (SR), `GlobalTheory.ScalInt.isScal_of_normalises` (PR top): finite
  linear algebra and matrix computations of the argument written in Step 2(a) of L20.
- `GlobalTheory.T.isScalarMulIntegral_of_conj_integral_generators`, `GlobalTheory.T.adjoin_range_GL_eq_top_matrix` (SR):
  GL_n(O) generates M_n(O); an element conjugating M_n(O) into itself is scalar times integral.
- `GlobalTheory.LevNorm.loc_inert`, `GlobalTheory.T.adjoin_unitaryGroup_hermitian_local_eq_top` (SR): the normaliser of a
  hyperspecial stabiliser at a self-conjugate place (standard fact; the formalization proves it from scratch).
- `GlobalTheory.T.unitary_scalarMulIntegral_local_to_global` (SR): gluing the local scalars to a norm-one scalar.
- `GlobalTheory.SymNorm.normaliser_unipSym_char` (PR first part): case analysis over the finite field written in Step 4.
- `GlobalTheory.T.exists_normOne_with_residues_at_splitPlaces` (SR): norm-one integral elements with prescribed residues.
- `GlobalTheory.ScalW.scalar_diag_mod_g` (PR top): the element c + (1-c) pr and its matrix modulo g.
- `GlobalTheory.MiTop.mem_rJ_of_red_alt` (PR): unfolding of the base level for a central element with trivial reductions.
- `GlobalTheory.MiTop.matching_coset_alt` (PR): group-theoretic assembly of the reduction of (D).
- `GlobalTheory.WeilDatumExistence.weilDatumExists` (PR; classical statement proved in the formalization).
- `GlobalTheory.TupChars.gLoc_chars_of_gRead` (SR; dom 10): comparison of local components of characters on units.
- `GlobalTheory.Chain.StepVac.hasInfExp_of_order` (PR), `GlobalTheory.WeilChange.exists_weilDatum_twist` (SR),
  `GlobalTheory.OneMapRef.RealMove.exists_root` (SR), `GlobalTheory.WeilUniq.weilDatum_unique` (SR): twisting and
  uniqueness of Weil data (classical; proved in the formalization).
- `GlobalTheory.QTw.RescTest.laws_of_qpinU` (PR), `GlobalTheory.QLawPf.qLaw_of_pin` (PR), `GlobalTheory.QLawPf.oneChart`
  (PR), `GlobalTheory.QVal.valQr_succ` (PR): the four steps of the reduction of (C4); bilinearity, additivity, the
  dictionary between the pinned datum and the local data, the induction step.

### Editors' items (second closing pass)
- Review item 8 / pass-1 open item (statement pass of (W1)-(W6) and of L1 (a), (b), (e)): partly applied (the vector tie
  defined as L21; first level of (W1)-(W6) written in `res:P6.S6.R42.Ledger`); the rest kept open there.
- "re-check the root of P6.S6.R42a", "A.6.1, A.6.2, A.4.4 should be added to the deps": dismissed as in pass 1
  (other file / blueprint-only).
- Audit FA6_04 corrections (L2, L3, L9, L12, L13): kept; none found mistaken.

### Inferences in the new text (second closing pass)
- L20 Step 2(a), (c): the mechanism behind `LevNorm.loc_split` (an integral local matrix at a non-self-conjugate place is a component of an element of the level supported at the place and its conjugate) is INFERRED from its hypotheses (`Q != Q'`, `Q' not in T`) and conclusion; its statement is SR and is what the argument uses.
- L20 Step 1: the order of the frame vectors after z^0 and the role of beta_i versus beta_i^vee at the two places of a conjugate pair are INFERRED from the definitions of `unipSym`, `symEdge` and of K_2, chi_2 in res:P6.S6.R43a (C7); the text only says that the frame is ordered as the flag.
- L20 Step 6: integrality of the projector at the places dividing g is given with its reason ((C3), (C4), T_u a unit there); the formal proof (`ScalW.scalar_diag_mod_g`) was read at its top level (multipliers prime to g), not line by line.
- L22 (e): the comparison of local components is described from the definitions `GLoc.Chars` and `LocalGroupReading.mu` (SR); the proof body of `TupChars.gLoc_chars_of_gRead` was not read.
- L13 (C4) step (3): the dictionary between the pinned datum and the local data is described from the fields of `QPl.QStep` and the proof of `QLawPf.oneChart` (PR); the names "local channels", "local volume constants" are the paper's, for `A_1`, `A_2`, `volJ`.

## EDITORIAL, 2 DEC 2026

Job ED6_c.

Appendix A citations:
- res:A.5.26 (a) cited in the proof of res:P6.S6.R42.L22, step (d) (existence of Weil data with given admissible splitting characters; Lean GlobalTheory.WeilDatumExistence.weilDatumExists).
- res:A.5.26 (c) and (b) cited in Step 2 of the proof of res:P6.S6.R42.L23 (twist by (chi, chi) and uniqueness on theta functions). Checked against `rhq src GlobalTheory.RealEqWeil.weilDatum_realEq`: the twist characters are the ratios chi_S'/chi_S, chi_T'/chi_T, trivial on A_F^x by resEta_mul_inv of the two splitting characters, which is the hypothesis nu trivial on A_F^x of A.5.26 (c); a parenthesis saying so was added. The formula nu_T(x)^{-1} nu_S(y) of A.5.26 (c) with nu_S = nu_T = chi is the printed factor chi(x_a)^{-1} chi(y_b).

Requests:
- From P6_S9_c (pass 2), res:P6.S6.R42.L18 (d): applied as a sentence at the end of the proof of (d) (not in the statement): of (W1) the proof uses only the chain, the coherence of the level characters and the place models of the step vectors, with the Schur relation; Lean GlobalTheory.ChainLiftEquiv.thDn_shift has hypotheses R.toLevCh.Is, R.IsModels, R.IsChain and SchurMult (read with `rhq sig` and `rhx show`); (d) is used in this form in res:P6.S9.R07.L4.
- From P6_S6_g (passes 1 and 2): define (B1)-(B7), the level hypothesis, column forms and pairings at z t_S: needs a writer (first-level unfolding already printed in res:P6.S6.R42.Ledger; Lean GlobalTheory.MiTop.BottomHypotheses, GlobalTheory.MiS.HypothesisAtPackage, GlobalTheory.MiS.LevelHypothesis).
No numbered statement changed. Build P6_S6_e_ed2: 0 undefined control sequences, 0 multiply defined labels.

## CLOSURE (PASS 3)

Third closing pass (6 Dec 2026). Ledger remarks before: 7 (`L8led`, `L9led`, `L12led`, `L13led`, `L14led`, `L15led`, `Ledger`).
Ledger remarks after: 2 (`res:P6.S6.R42.L13led`, `res:P6.S6.R42.Ledger`). Five Ledger remarks (`L8led`, `L9led`, `L12led`, `L14led`, `L15led`) are completely closed and converted to non-Ledger `[Formal sources]` remarks (retaining their `\label` because `P16_S13_a.tex` cites them).
Nineteen new numbered results (`res:P6.S6.R42.L24` through `res:P6.S6.R42.L42`) were added. Build `P6_S6_e_close3`: OK, 82 pages (was 47; +35 pages), 0 undefined control sequences, 0 multiply defined labels, 0 missing characters, 0 non-ASCII characters, pure CRLF, 0 missing `\cref` targets.

### Item-by-item audit log

1. **Unfolding finite-place structures (`res:P6.S6.R42.Ledger` -> `res:P6.S6.R42.L24`, kind 4):**
   - STATEMENT-READ & DEFINITION-UNFOLDED (`rhq.py src`): `GlobalTheory.FinPl.SplitPt`, `GlobalTheory.FinPl.Frame`, `GlobalTheory.FinPl.IsSumFrame`, `GlobalTheory.LatPair.Pair`, `GlobalTheory.LatPair.gluedS`, `GlobalTheory.LatPair.FFStar`, `GlobalTheory.LatPair.FF`, `GlobalTheory.LatPair.dia`, `GlobalTheory.LatPair.EqForm`, `GlobalTheory.LatPair.Mram`, `GlobalTheory.FinPl.RamAt`, `GlobalTheory.FinPl.sOp`, `GlobalTheory.SeeSaw.TDat`, `GlobalTheory.SeeSaw.TDat.Ram`, `GlobalTheory.SeeSaw.TDat.S`, `GlobalTheory.SeeSaw.TDat.mono`, `GlobalTheory.SeeSaw.PreT`, `GlobalTheory.SeeSaw.ShapeOff`, `GlobalTheory.SeeSaw.GoodAt`, `GlobalTheory.SeeSaw.SplitAt`, `GlobalTheory.FinPl.GluedCore`, `GlobalTheory.SeeSaw.GLoc`, `GlobalTheory.SeeSaw.GLoc.Mat`, `GlobalTheory.SeeSaw.GLoc.Chars`, `GlobalTheory.SeeSaw.GPin`, `GlobalTheory.Fam.LocalGroupReading`.
   - Action: Added Definition `res:P6.S6.R42.L24` right after `L7led`.

2. **Closure of `res:P6.S6.R42.L8led` (kind 4 -> `L25`, `L26`):**
   - PROOF-READ (`rhq.py src`): `GlobalTheory.T.exists_isAt_of_placed_framed`, `GlobalTheory.MiTop.exists_isAt_alt`, `GlobalTheory.T.placed_bessel_pair_relation_alt`, `GlobalTheory.T.placed_bessel_pair_identity_alt`, `GlobalTheory.MiTop.PlacedAlt`, `GlobalTheory.MiTop.PlacedConditions`, `GlobalTheory.MiTop.IsTranslate'`, `GlobalTheory.MiTop.Framed`, `GlobalTheory.MiTop.IsBesselFrame`.
   - STATEMENT-READ (`rhq.py sig`): `GlobalTheory.T.exists_central_stab_of_transport_correction`, `GlobalTheory.T.central_adapted_element_property_alt`, `GlobalTheory.T.central_adapted_element_value_alt`, `GlobalTheory.MiTop.finM_embA_stab_alt`, `GlobalTheory.MiTop.red_central_ratio_alt`.
   - Action: Added Lemmas `res:P6.S6.R42.L25` (matching `PlacedAlt` without `PrimTop`) and `res:P6.S6.R42.L26` (matching `PlacedConditions = PlacedAlt ∧ PrimTop`); updated `(A)` and `(D)` before the proof of `L8`; converted `res:P6.S6.R42.L8led` to `[Formal sources of \cref{res:P6.S6.R42.L8}]`.

3. **Closure of `res:P6.S6.R42.L9led` (kind 4 + kind 2 `res:A.4.4` -> `L27`, `L28`):**
   - PROOF-READ (`rhq.py src`): `GlobalTheory.T.all_true_family_geometry_alt`, `GlobalTheory.XGeoStd.exists_xgeo_alt`, `GlobalTheory.T.all_true_family_geometry_column_alt`, `GlobalTheory.GeoExists.core_data_of_point`, `GlobalTheory.SplitDec.exists_rat_split_stab`.
   - STATEMENT-READ (`rhq.py sig`): `GlobalTheory.T.exists_const_movedVacuum_all_tuples`, `GlobalTheory.T.exists_true_geometric_family_of_allTrue`, `GlobalTheory.Fam.GeometricFamily.Is`, `GlobalTheory.Fam.GeometricFamily.True`.
   - Action: Added Lemmas `res:P6.S6.R42.L27` (citing `res:A.4.4` strong approximation for SU in `SplitDec.exists_rat_split_stab`) and `res:P6.S6.R42.L28`; upgraded `L9` proof from `[Structure of the proof]` to full `\begin{proof}`; converted `res:P6.S6.R42.L9led` to `[Formal sources of \cref{res:P6.S6.R42.L9}]`.

4. **Closure of `res:P6.S6.R42.L12led` (kind 4 -> `L29`, `L30`, `L31`, `L32`):**
   - PROOF-READ (`rhq.py src`): `GlobalTheory.SeeSaw.VacOfShape`, `GlobalTheory.SeeSaw.OffOfShape`, `GlobalTheory.SeeSaw.TOfShape`, `GlobalTheory.SeeSaw.GSupp`, `GlobalTheory.SeeSaw.GValue`, `GlobalTheory.SeeSaw.TLaw`, `GlobalTheory.SeeSaw.VacShape.vacOfShape`, `GlobalTheory.FinPl.FlatVacuum.flatVac`, `GlobalTheory.ContrComb.contr_comb_main`, `GlobalTheory.LastVacPf.lastVac`, `GlobalTheory.SeeSaw.offOfShape_all`, `GlobalTheory.FinPl.suppFirst_all`, `GlobalTheory.FinPl.suppSecond_holds`, `GlobalTheory.SeeSawLaws.gLaws`, `GlobalTheory.SeeSaw.GValAll.gValue_common`, `GlobalTheory.SeeSaw.GValMid.gValue_mid`, `GlobalTheory.LevelLast.last_value`, `GlobalTheory.SeeSaw.GSuppAsm.gsupp_of_local`, `GlobalTheory.SeeSawLaws.gsupp1_all`, `GlobalTheory.SeeSawLaws.gsupp2_all`, `GlobalTheory.LevPrimeAll.lawLevelPrime_all`, `GlobalTheory.LevPrimeAll.exists_choice`, `GlobalTheory.LevPrimeMid.lawLevelPrime_double`, `GlobalTheory.FinPl.TLastAll.main`.
   - STATEMENT-READ (`rhq.py sig`): `GlobalTheory.T.seeSawUnfoldedVacuaOfShape_proof`, `GlobalTheory.T.seesaw_support_off_level_of_lattice_shape`, `GlobalTheory.T.seeSawUnfolded_support_and_value_at_fixed_level`, `GlobalTheory.T.seesaw_levelPrime_law_all_tuples`, `GlobalTheory.T.placewise_to_adelicDecomposition_forall`, `GlobalTheory.T.jacobiToBesselFlatMapSupport_proof`, `GlobalTheory.T.threeOrbits_gluedCore_atPlace`, `GlobalTheory.T.seeSaw_fixedLevel_element_eq_prod_local_parts`, `GlobalTheory.T.seeSaw_fixedLevel_combination_eq_single_place_on_vacuum`, `GlobalTheory.T.trivialAtPlace_comm_seeSawCombination_keeps_vacuum`, `GlobalTheory.T.seesaw_first_flatMap_support_at_level_place`, `GlobalTheory.T.seeSaw_flatMap_contraction_support_at_level_place`, `GlobalTheory.T.selfDualLattice_prescribed_finitelyManySplitPlaces`, `GlobalTheory.T.vacuumChangeAtSplitPlaces_proof`, `GlobalTheory.T.extensionByZeroAtSplitPlaces_proof`, `GlobalTheory.T.contractionOfVacuumCombinations_proof`, `GlobalTheory.T.biVacuumOperator_zero_or_left_invertible`, `GlobalTheory.T.doubleStepSmallPairsValueAllGluedSplitPlaces_proof`, `GlobalTheory.T.lastKernelDatum_in_lastLineFrame_at_levelPrime`, `GlobalTheory.T.lastSeeSaw_combinations_operatorDatum`, `GlobalTheory.T.lastSeeSaw_doubleLift_additive`, `GlobalTheory.T.smallPairPairingAllGluedPlaces_proof`, `GlobalTheory.T.epsilonFourierProduct_bijective_gluedPlaces`.
   - Action: Added Lemmas `res:P6.S6.R42.L29` (PL6), `L30` (PL3), `L31` (PL4--PL5), `L32` (PL7); updated `L12` proof; converted `res:P6.S6.R42.L12led` to `[Formal sources of \cref{res:P6.S6.R42.L12}]`.

5. **Partial closure and honest shortening of `res:P6.S6.R42.L13led` (kind 4 -> `L33`, `L34`, plus kind 5 remaining ~2,600 decls):**
   - PROOF-READ (`rhq.py src`): `GlobalTheory.Fam.QuadraticExtensionData.Dat`, `GlobalTheory.Fam.QuadraticExtensionData.dat_exists`, `GlobalTheory.QLastPf.qLast_of_pin`, `GlobalTheory.QLastPf.alg_of_core`, `GlobalTheory.QFinMain.qFin_of_pin`, `GlobalTheory.QValInner.innerVal_iter2`, `GlobalTheory.QPl.QPin`, `GlobalTheory.QPl.QFam.Pins`.
   - STATEMENT-READ (`rhq.py sig`): `GlobalTheory.T.true_geometry_row_pair_relation_alt_alt_alt`, `GlobalTheory.T.true_geometry_row_pair_relation_alt_alt`, `GlobalTheory.T.true_geometry_twist_quadratic_level_alt`, `GlobalTheory.T.true_geometry_row_pair_property_alt`, `GlobalTheory.T.true_geometry_twist_quadratic_value_alt`, `GlobalTheory.T.seeSawIteratedIntegralLawLastSteps_of_localFactorisation`, `GlobalTheory.T.seeSawFiniteCells_at_twistPlaces_of_localFactorisation`, `GlobalTheory.T.iteratedInnerIntegral_at_first_of_splitPlaces`, `GlobalTheory.T.twistPlace_normalisedCombinations_preserve_thetaFunctions`, `GlobalTheory.T.lastDoubleThetaLift_integrable_linear`, `GlobalTheory.T.twistPlace_last_two_level_indices_ne_zero`, `GlobalTheory.T.seeSaw_last_two_steps_all_twist_places`, `GlobalTheory.T.twistChainLevelProductOverPlaces_compact_open`, `GlobalTheory.T.twistChainLevelProduct_inverse_scalar_laws`, `GlobalTheory.T.firstVariable_support_finite_cells_at_twist_places`, `GlobalTheory.T.heisenbergComb_awayFromPlace_keeps_vacuum`, `GlobalTheory.T.splitPlace_local_group_closedEmbedding_integral`, `GlobalTheory.T.splitPlaceDoubleStepLocalIteratedIntegral_proof`.
   - Action: Added Lemmas `res:P6.S6.R42.L33` (inductive root-of-unity chart rescaling for (I2)) and `L34` (reductions of (PL9) and (PL10) to their local twist-place evaluations); expanded `L13` Step (4) with the first-place separation reduction `innerVal_iter2`; honestly shortened `res:P6.S6.R42.L13led` to the remaining ~2,600 declarations.

6. **Closure of `res:P6.S6.R42.L14led` (kind 4 -> `L35`):**
   - PROOF-READ (`rhq.py src`): `GlobalTheory.FamTrace.levTrace_mem_alt`, `GlobalTheory.FamTrace.levU_iff_inLevG_alt`, `GlobalTheory.FamTrace.conj_mem_rows_iff_alt`, `GlobalTheory.FamTrace.Rows.main_alt_alt`, `GlobalTheory.OffTrace.embA_moves_off_level_iff_alt`, `GlobalTheory.TraceAtG.levAtG_embA_iff_alt`, `GlobalTheory.FamTraceChi.trace_chi_alt`, `GlobalTheory.FamTraceChiCol.colChi_mul_prod_lam_alt`, `GlobalTheory.FamTraceChiCol.lam_eq_colLam_alt`, `GlobalTheory.FamTraceChiCol.trace_chi_col_factor_alt`.
   - STATEMENT-READ (`rhq.py sig`): `GlobalTheory.T.true_geometry_local_data_alt`, `GlobalTheory.T.true_geometry_reduction_level_alt`, `GlobalTheory.FamTrace.LatFwd.lattice_forward_preserves_base_alt`, `GlobalTheory.FamTrace.keepsPairs_of_mem_level_alt`, `GlobalTheory.FamTrace.PairsFwd.stdPair_fixed`, `GlobalTheory.FamTrace.TraceFwd.traceAtG_of_mem_alt`, `GlobalTheory.FamTrace.uloc_T_of_inLevG_alt`, `GlobalTheory.FamTrace.mem_Uloc_badG_alt`, `GlobalTheory.FamTrace.bc_prV_mem_Uloc_off_alt`, `GlobalTheory.FamTrace.Rows.mem_rJ_iff_finE_mem_St_and_block_mem`, `GlobalTheory.OffTrace.carriesLattice_wittEmbedding_iff_core`, `GlobalTheory.OffTrace.glued_stab_iff`, `GlobalTheory.T.splitPlace_unitary_stabilizes_selfDual_lattice_iff`, `GlobalTheory.T.carriesLatticeCompletion_on_off_iff_all_finitePlaces`, `GlobalTheory.T.unitFormUnitary_integralEntries_of_levelLattice`, `GlobalTheory.FamTraceChi.rChi_eq_lvP_chi_of_mem`, `GlobalTheory.T.true_geometry_final_vector_alt`, `GlobalTheory.T.symmetricLevelCharacter_eq_addChar_superdiagSum`, `GlobalTheory.T.true_geometry_final_volume_alt`.
   - Action: Added Lemma `res:P6.S6.R42.L35`; updated `L14` proof; converted `res:P6.S6.R42.L14led` to `[Formal sources of \cref{res:P6.S6.R42.L14}]`.

7. **Closure of `res:P6.S6.R42.L15led` (kind 4 -> `L36`--`L42`):**
   - PROOF-READ (`rhq.py src`): `GlobalTheory.RowLevel.main_alt_alt`, `GlobalTheory.StepVacForm.main_alt_alt`, `GlobalTheory.GVecAt.main_alt_alt`, `GlobalTheory.StepSplit.main_alt_alt`, `GlobalTheory.TupRoot.weil_tuple_root_alt`, `GlobalTheory.SeeSaw.ClsPinD`, `GlobalTheory.SeeSaw.RealD`, `GlobalTheory.SeeSaw.RealD.Is`, `GlobalTheory.SeeSaw.ClsK`, `GlobalTheory.SeeSaw.ClsK.Forms`, `GlobalTheory.SeeSaw.ClsK.Real`, `GlobalTheory.SeeSaw.ClsK.Lev`, `GlobalTheory.SeeSaw.ClsK.Core`, `GlobalTheory.SeeSaw.ClsK.Kval`, `GlobalTheory.SeeSaw.ClsK.Is`, `GlobalTheory.SeeSaw.ClsT`, `GlobalTheory.SeeSaw.ClsT.Is`, `GlobalTheory.AdForm.clsPinD_of_famCol_of_trueW`, `GlobalTheory.KerLaws.clsKL_is`, `GlobalTheory.KerTup.kernel_identity_tuple`, `GlobalTheory.AdForm.exists_clsT_of_pinTop`, `GlobalTheory.SeeSaw.kerX_of_clsPinD`, `GlobalTheory.SeeSaw.perX_of_clsPinD`, `GlobalTheory.SeeSaw.rdX_of_clsPinD`, `GlobalTheory.SeeSaw.scalarForm_laws`, `GlobalTheory.SeeSaw.lift_eq_classSum`, `GlobalTheory.FinPl.RamUnitary`, `GlobalTheory.FinPl.RamUnit.ramUnitary_holds`, `GlobalTheory.SeeSaw.kBack_of_classData`, `GlobalTheory.SeeSaw.tailRd_of_clsT`, `GlobalTheory.SeeSaw.liftS_of_exact`, `GlobalTheory.FinPl.liftExact`, `GlobalTheory.Fam.kom_weil_unram_alt`, `GlobalTheory.MiTop.linkComm_of_laws_alt`, `GlobalTheory.RamStepZero.opsStepZero_norm`, `GlobalTheory.SeeSaw.commX_of_laws`, `GlobalTheory.SeeSaw.MoveZero.stepC`, `GlobalTheory.SeeSaw.Tup.KBack`, `GlobalTheory.SeeSaw.Tup.TailRd`, `GlobalTheory.SeeSaw.LiftS`, `GlobalTheory.SeeSaw.ReadS`, `GlobalTheory.SeeSaw.VForm`.
   - STATEMENT-READ (`rhq.py sig`): `GlobalTheory.T.quadratic_family_level_identity_alt`, `GlobalTheory.RowLevel.Std.lift_laws`, `GlobalTheory.RowLevel.g_lev_alt`, `GlobalTheory.RowLevel.off_lev_alt`, `GlobalTheory.RowLevel.top_lev_alt`, `GlobalTheory.T.nonzero_scalars_roots_of_unity_alt`, `GlobalTheory.GVecAt.datum_top_alt`, `GlobalTheory.T.self_dual_frame_vacuum_step_alt`, `GlobalTheory.T.exists_ne_zero_scalars_gVec`, `GlobalTheory.T.exists_descent_data_chain_alt`, `GlobalTheory.T.cls_pin_d_of_true_family`, `GlobalTheory.T.exists_translates_of_values_frames`, `GlobalTheory.T.trueColumns_realData_spec`, `GlobalTheory.T.chartLevels_reps_represent_unitaryDoubleCosets`, `GlobalTheory.T.scalarForms_on_charts_of_trueColumnTuple`, `GlobalTheory.T.chartLevelPair_action_finiteDatum_law`, `GlobalTheory.T.exists_rowForm_reading_levelForm_lastSpace`, `GlobalTheory.T.seeSawKernelLiftCombination_of_definiteClassData`, `GlobalTheory.T.seeSawLastPeriodFactorization_of_classData`, `GlobalTheory.T.seeSaw_scalarForms_continuous_automorphic_central`, `GlobalTheory.T.seesaw_scalar_forms_laws_on_class_data`, `GlobalTheory.KJInf.valC_poly`, `GlobalTheory.T.thetaLifts_all_charts_eq_classSum`, `GlobalTheory.KJAvg.avg_span`, `GlobalTheory.KJInf.subY_eq_sum_averages`, `GlobalTheory.T.unitaryAverage_translate_eq_smul_branchingMap`, `GlobalTheory.T.seeSawTuple_kernelBack_of_classKernelData`, `GlobalTheory.T.lastPeriodClasses_give_tailReading`, `GlobalTheory.T.definiteLift_comm_levelPrimeOperators`, `GlobalTheory.T.splitLiftExactConstant_proof`, `GlobalTheory.T.type_data_local_relation_alt`, `GlobalTheory.T.type_data_unit_shift_relation_alt`, `GlobalTheory.T.levelPrime_operators_stepZero_scale_norms`, `GlobalTheory.RamStepZero.normStepZero`, `GlobalTheory.T.seeSawKernelChain_levelPrimeOperator_to_step_zero`.
   - Action: Added Lemmas `res:P6.S6.R42.L36`, `L37`, Definition `L38`, Lemmas `L39`, `L40`, `L41`, `L42`; updated `L15` Steps 2, 3, 4, 6; converted `res:P6.S6.R42.L15led` to `[Formal sources of \cref{res:P6.S6.R42.L15}]`.

8. **Tightening `res:P6.S6.R42.Ledger` (kind 1 + kind 5):**
   - Verified `res:P6.S6.R44.L1` in `P6_S6_g.tex` (unfolds `BottomHypotheses`, `HypothesisAtPackage`, `LevelHypothesis`) and `res:P14.S2.R31b.L1` in `P14_S2_j.tex` (unfolds template predicates `TC.{Laws,Pins,Law0,IsTw,Later}`).
   - DEFINITION-UNFOLDED (`rhq.py src`): `GlobalTheory.Fam.ValidRealPackage`, `GlobalTheory.Fam.GeometricFamilyConditions`, `GlobalTheory.AdForm.TwStdAlt`, `GlobalTheory.Fam.LevelCondition'`, `GlobalTheory.Fam.QLevAlt`, `GlobalTheory.Fam.RationalVectorCondition`, `GlobalTheory.Fam.VectorFunctionCondition`, `GlobalTheory.AdForm.FamilyColumnCondition`.
   - Action: Updated subsection intro paragraph and tightened `res:P6.S6.R42.Ledger` to reflect closure of `L8led`, `L9led`, `L12led`, `L14led`, `L15led`, cite `res:P6.S6.R44.L1` and `res:P14.S2.R31b.L1`, unfold `(W2)`--`(W5)` and `QLevAlt`/`RationalVectorCondition`/`VectorFunctionCondition`, and keep only `L13led` (~2,600 decls) plus the deep twist-place sub-records and (W6) recursion open.

### DELEGATED TO THE FORMALIZATION (Pass 3)
All new `\LeanRef` pointers were verified by `rhq.py sig` (and `src` where noted above) to exist in the Lean archive and represent either routine algebraic/local bookkeeping or the formalizations of the real arguments written out in `L24`--`L42`:
- `L25`/`L26`: `GlobalTheory.T.exists_central_stab_of_transport_correction`, `GlobalTheory.T.central_adapted_element_property_alt`, `GlobalTheory.T.central_adapted_element_value_alt`, `GlobalTheory.MiTop.exists_isAt_alt`, `GlobalTheory.T.placed_bessel_pair_relation_alt`, `GlobalTheory.T.placed_bessel_pair_identity_alt`.
- `L27`/`L28`: `GlobalTheory.XGeoStd.exists_xgeo_alt`, `GlobalTheory.SplitDec.exists_rat_split_stab`, `GlobalTheory.T.exists_const_movedVacuum_all_tuples`, `GlobalTheory.T.all_true_family_geometry_column_alt`, `GlobalTheory.GeoExists.core_data_of_point`.
- `L29`--`L32`: `GlobalTheory.FinPl.FlatVacuum.flatVac`, `GlobalTheory.ContrComb.contr_comb_main`, `GlobalTheory.LastVacPf.lastVac`, `GlobalTheory.T.placewise_to_adelicDecomposition_forall`, `GlobalTheory.FinPl.suppFirst_all`, `GlobalTheory.T.jacobiToBesselFlatMapSupport_proof`, `GlobalTheory.T.threeOrbits_gluedCore_atPlace`, `GlobalTheory.FinPl.suppSecond_holds`, `GlobalTheory.SeeSaw.GValMid.gValue_mid`, `GlobalTheory.LevelLast.last_value`, `GlobalTheory.SeeSaw.GValAll.gValue_common`, `GlobalTheory.T.seeSaw_fixedLevel_element_eq_prod_local_parts`, `GlobalTheory.T.seeSaw_fixedLevel_combination_eq_single_place_on_vacuum`, `GlobalTheory.T.trivialAtPlace_comm_seeSawCombination_keeps_vacuum`, `GlobalTheory.T.seesaw_first_flatMap_support_at_level_place`, `GlobalTheory.SeeSawLaws.gsupp1_all`, `GlobalTheory.T.seeSaw_flatMap_contraction_support_at_level_place`, `GlobalTheory.SeeSawLaws.gsupp2_all`, `GlobalTheory.SeeSaw.GSuppAsm.gsupp_of_local`, `GlobalTheory.LevPrimeAll.exists_choice`, `GlobalTheory.LevPrimeMid.lawLevelPrime_double`, `GlobalTheory.T.selfDualLattice_prescribed_finitelyManySplitPlaces`, `GlobalTheory.T.vacuumChangeAtSplitPlaces_proof`, `GlobalTheory.T.extensionByZeroAtSplitPlaces_proof`, `GlobalTheory.T.contractionOfVacuumCombinations_proof`, `GlobalTheory.T.biVacuumOperator_zero_or_left_invertible`, `GlobalTheory.T.doubleStepSmallPairsValueAllGluedSplitPlaces_proof`, `GlobalTheory.FinPl.TLastAll.main`, `GlobalTheory.T.lastKernelDatum_in_lastLineFrame_at_levelPrime`, `GlobalTheory.T.lastSeeSaw_combinations_operatorDatum`, `GlobalTheory.T.lastSeeSaw_doubleLift_additive`, `GlobalTheory.T.smallPairPairingAllGluedPlaces_proof`, `GlobalTheory.T.epsilonFourierProduct_bijective_gluedPlaces`, `GlobalTheory.LevPrimeAll.lawLevelPrime_all`.
- `L33`/`L34`/`L13`: `GlobalTheory.T.twistPlace_normalisedCombinations_preserve_thetaFunctions`, `GlobalTheory.T.lastDoubleThetaLift_integrable_linear`, `GlobalTheory.T.twistPlace_last_two_level_indices_ne_zero`, `GlobalTheory.QLastPf.alg_of_core`, `GlobalTheory.QLastPf.qLast_of_pin`, `GlobalTheory.T.twistChainLevelProductOverPlaces_compact_open`, `GlobalTheory.T.twistChainLevelProduct_inverse_scalar_laws`, `GlobalTheory.QFinMain.qFin_of_pin`, `GlobalTheory.T.splitPlace_local_group_closedEmbedding_integral`, `GlobalTheory.T.heisenbergComb_awayFromPlace_keeps_vacuum`, `GlobalTheory.QValInner.innerVal_iter2`.
- `L35`: `GlobalTheory.FamTrace.levTrace_mem_alt`, `GlobalTheory.T.unitFormUnitary_integralEntries_of_levelLattice`, `GlobalTheory.FamTrace.LatFwd.lattice_forward_preserves_base_alt`, `GlobalTheory.FamTrace.keepsPairs_of_mem_level_alt`, `GlobalTheory.FamTrace.PairsFwd.stdPair_fixed`, `GlobalTheory.FamTrace.TraceFwd.traceAtG_of_mem_alt`, `GlobalTheory.FamTrace.uloc_T_of_inLevG_alt`, `GlobalTheory.FamTrace.mem_Uloc_badG_alt`, `GlobalTheory.FamTrace.bc_prV_mem_Uloc_off_alt`, `GlobalTheory.FamTrace.levU_iff_inLevG_alt`, `GlobalTheory.FamTrace.Rows.mem_rJ_iff_finE_mem_St_and_block_mem`, `GlobalTheory.FamTrace.conj_mem_rows_iff_alt`, `GlobalTheory.FamTrace.Rows.main_alt_alt`, `GlobalTheory.OffTrace.carriesLattice_wittEmbedding_iff_core`, `GlobalTheory.OffTrace.glued_stab_iff`, `GlobalTheory.T.splitPlace_unitary_stabilizes_selfDual_lattice_iff`, `GlobalTheory.OffTrace.embA_moves_off_level_iff_alt`, `GlobalTheory.TraceAtG.levAtG_embA_iff_alt`, `GlobalTheory.T.carriesLatticeCompletion_on_off_iff_all_finitePlaces`, `GlobalTheory.FamTraceChi.rChi_eq_lvP_chi_of_mem`, `GlobalTheory.T.true_geometry_final_vector_alt`, `GlobalTheory.T.symmetricLevelCharacter_eq_addChar_superdiagSum`, `GlobalTheory.T.true_geometry_final_volume_alt`, `GlobalTheory.FamTraceChiCol.lam_eq_colLam_alt`, `GlobalTheory.FamTraceChiCol.colChi_mul_prod_lam_alt`, `GlobalTheory.FamTraceChiCol.trace_chi_col_factor_alt`, `GlobalTheory.FamTraceChi.trace_chi_alt`.
- `L36`--`L42`: `GlobalTheory.RowLevel.main_alt_alt`, `GlobalTheory.RowLevel.off_lev_alt`, `GlobalTheory.RowLevel.Std.lift_laws`, `GlobalTheory.RowLevel.g_lev_alt`, `GlobalTheory.RowLevel.top_lev_alt`, `GlobalTheory.StepVacForm.main_alt_alt`, `GlobalTheory.StepSplit.main_alt_alt`, `GlobalTheory.T.exists_descent_data_chain_alt`, `GlobalTheory.T.self_dual_frame_vacuum_step_alt`, `GlobalTheory.GVecAt.datum_top_alt`, `GlobalTheory.GVecAt.main_alt_alt`, `GlobalTheory.T.exists_ne_zero_scalars_gVec`, `GlobalTheory.TupRoot.weil_tuple_root_alt`, `GlobalTheory.AdForm.clsPinD_of_famCol_of_trueW`, `GlobalTheory.T.exists_translates_of_values_frames`, `GlobalTheory.T.trueColumns_realData_spec`, `GlobalTheory.T.chartLevels_reps_represent_unitaryDoubleCosets`, `GlobalTheory.T.scalarForms_on_charts_of_trueColumnTuple`, `GlobalTheory.T.chartLevelPair_action_finiteDatum_law`, `GlobalTheory.KerTup.kernel_identity_tuple`, `GlobalTheory.KerLaws.clsKL_is`, `GlobalTheory.T.exists_rowForm_reading_levelForm_lastSpace`, `GlobalTheory.AdForm.exists_clsT_of_pinTop`, `GlobalTheory.SeeSaw.scalarForm_laws`, `GlobalTheory.T.seesaw_scalar_forms_laws_on_class_data`, `GlobalTheory.KJInf.valC_poly`, `GlobalTheory.SeeSaw.rdX_of_clsPinD`, `GlobalTheory.SeeSaw.lift_eq_classSum`, `GlobalTheory.T.thetaLifts_all_charts_eq_classSum`, `GlobalTheory.KJAvg.avg_span`, `GlobalTheory.KJInf.subY_eq_sum_averages`, `GlobalTheory.SeeSaw.kerX_of_clsPinD`, `GlobalTheory.T.unitaryAverage_translate_eq_smul_branchingMap`, `GlobalTheory.SeeSaw.perX_of_clsPinD`, `GlobalTheory.FinPl.RamUnit.ramUnitary_holds`, `GlobalTheory.SeeSaw.kBack_of_classData`, `GlobalTheory.SeeSaw.tailRd_of_clsT`, `GlobalTheory.FinPl.liftExact`, `GlobalTheory.T.splitLiftExactConstant_proof`, `GlobalTheory.SeeSaw.liftS_of_exact`, `GlobalTheory.Fam.kom_weil_unram_alt`, `GlobalTheory.MiTop.linkComm_of_laws_alt`, `GlobalTheory.SeeSaw.MoveZero.stepC`, `GlobalTheory.SeeSaw.commX_of_laws`, `GlobalTheory.T.seeSawKernelChain_levelPrimeOperator_to_step_zero`, `GlobalTheory.RamStepZero.normStepZero`, `GlobalTheory.RamStepZero.opsStepZero_norm`, `GlobalTheory.T.levelPrime_operators_stepZero_scale_norms`.

## REFEREE 3

Independent blind-unfolding Pass 3 referee audit (6 Dec 2026). Full report in `paper/tex/reviews/closure/P6_S6_e.referee3.md`; blind unfolding notes written prior to reading `P6_S6_e.tex`, `closure.md`, or `evidence.md` in `paper/tex/build/scratch_ref3_P6_S6_e/blind_lean_notes.md`.

### Verification summary
- **Blind unfolding & statement audit (25 numbered results + 5 changed remark labels `L8led`, `L9led`, `L12led`, `L14led`, `L15led` omitted from `closure.md`, plus `Ledger`)**:
  - Pre-repair verdicts: 16 `EXACT`, 2 `DEVIATION` (`L28`, `L29`), 7 `WRONG` (`L24`, `L25` + preceding "matches" definition, `L27`, `L36`, `L37`, `L38`, `L41`), 0 `NOT CHECKED`.
  - All 9 faulty statements were repaired in place in `paper/tex/sections/P6_S6_e.tex`.
- **Lean source read during Referee 3 (`rhq.py src`/`file`/`sig` and `rhx.py`)**:
  - DEFINITION-UNFOLDED & STATEMENT-READ: `GlobalTheory.LatPair.{Pair,gluedS,FF,FFStar,dia,EqForm,Mram}`, `GlobalTheory.FinPl.{SplitPt,SplitPt.UnitAA,Frame,IsSumFrame,RamAt,sOp,GluedCore}`, `GlobalTheory.MixPer.IsLineVec`, `GlobalTheory.LocMod.MovedTo`, `GlobalTheory.SeeSaw.{TDat,TDat.Ram,TDat.S,TDat.mono,TDat.cL,TDat.cS,PreT,ShapeOff,GoodAt,SplitAt,GLoc,GLoc.Mat,GLoc.Chars,GPin,VacOfShape,VacLaw,OffOfShape,TOfShape,GSupp,GValue,TLaw,ClsPinD,RealD,RealD.Is,ClsK,ClsK.Forms,ClsK.Real,ClsK.Lev,ClsK.Core,ClsK.Kval,ClsK.Is,ClsT,ClsT.Is,IsReps,LiftS,ReadS,CommX}`, `GlobalTheory.KJInf.OntoUni`, `GlobalTheory.Core.Mi.{Matches,rowJ,rowChi}`, `Formalism.IndefR.AutomorphicEvaluation.ConjLevel`, `GlobalTheory.Fam.{LocalGroupReading,RationalVectorCondition,VectorFunctionCondition,QLevAlt,FamilyColumnCondition}`, `GlobalTheory.Fam.QuadraticExtensionData.Dat`.
  - PROOF-READ (`rhq.py src`/`file`): `GlobalTheory.MiTop.exists_isAt_alt`, `GlobalTheory.LevZero.StabMatch.exists_center_stab_at_of_transport_correction`, `GlobalTheory.LevZeroMem.mem_rowJ_iff_rTup_alt`, `GlobalTheory.LevZeroChr.row_character_eq_extension_alt`, `GlobalTheory.MiTop.{finE_centralRatio_mem_St_alt,centralRatio_stabLoc_atLevel_alt,centralRatio_stab_atT_alt,centralRatio_unit_gen_alt,centralRatio_red_eq_one_alt,base_moves_vector_z_alt_bis}`, `GlobalTheory.XGeoStd.exists_xgeo_alt`, `GlobalTheory.AdForm.VacAll.{vacT_all,vacT_one,vacT_twist}`, `GlobalTheory.SplitDec.exists_rat_split_stab`, `GlobalTheory.LevPrimeData.data_preT_alt`, `GlobalTheory.GeoExists.core_data_of_point`, `GlobalTheory.Fam.LatShape.exists_shape_integral_in_normal_frames_alt`, `GlobalTheory.SeeSaw.VacShape.vacOfShape`, `GlobalTheory.FinPl.FlatVacuum.flatVac`, `GlobalTheory.ContrComb.contr_comb_main`, `GlobalTheory.LastVacPf.lastVac`, `GlobalTheory.SeeSaw.offOfShape_all`, `GlobalTheory.FinPl.{suppFirst_all,suppSecond_holds}`, `GlobalTheory.SeeSawLaws.{gLaws,gsupp1_all,gsupp2_all}`, `GlobalTheory.SeeSaw.GValAll.gValue_common`, `GlobalTheory.SeeSaw.GValMid.gValue_mid`, `GlobalTheory.LevelLast.last_value`, `GlobalTheory.SeeSaw.GSuppAsm.gsupp_of_local`, `GlobalTheory.LevPrimeAll.{lawLevelPrime_all,exists_choice}`, `GlobalTheory.LevPrimeMid.lawLevelPrime_double`, `GlobalTheory.FinPl.TLastAll.main`, `GlobalTheory.Fam.QuadraticExtensionData.dat_exists`, `GlobalTheory.QLastPf.{qLast_of_pin,alg_of_core}`, `GlobalTheory.QFinMain.qFin_of_pin`, `GlobalTheory.QValInner.innerVal_iter2`, `GlobalTheory.FamTrace.{levTrace_mem_alt,levU_iff_inLevG_alt,conj_mem_rows_iff_alt,Rows.main_alt_alt}`, `GlobalTheory.FamTrace.AtG.mem_Uloc_badG_alt`, `GlobalTheory.OffTrace.embA_moves_off_level_iff_alt`, `GlobalTheory.TraceAtG.levAtG_embA_iff_alt`, `GlobalTheory.FamTraceChi.trace_chi_alt`, `GlobalTheory.FamTraceChiCol.{lam_eq_colLam_alt,colChi_mul_prod_lam_alt,trace_chi_col_factor_alt}`, `GlobalTheory.RowLevel.{main_alt_alt,off_lev_alt,g_lev_alt,top_lev_alt}`, `GlobalTheory.StepVacForm.main_alt_alt`, `GlobalTheory.StepSplit.main_alt_alt`, `GlobalTheory.GVecAt.{main_alt_alt,datum_mid_alt,datum_top_alt}`, `GlobalTheory.TupRoot.weil_tuple_root_alt`, `GlobalTheory.AdForm.{clsPinD_of_famCol_of_trueW,exists_clsT_of_pinTop}`, `GlobalTheory.KerTup.kernel_identity_tuple`, `GlobalTheory.KerLaws.clsKL_is`, `GlobalTheory.SeeSaw.{scalarForm_laws,kerX_of_clsPinD,perX_of_clsPinD,rdX_of_clsPinD,lift_eq_classSum,kBack_of_classData,tailRd_of_clsT,liftS_of_exact,commX_of_laws}`, `GlobalTheory.FinPl.{RamUnit.ramUnitary_holds,liftExact}`, `GlobalTheory.Fam.kom_weil_unram_alt`, `GlobalTheory.MiTop.linkComm_of_laws_alt`, `GlobalTheory.SeeSaw.MoveZero.{stepK,stepB,stepC}`, `GlobalTheory.RamStepZero.{normStepZero,opsStepZero_norm}`.
- **Statement repairs (9)**:
  - `L24`: fixed swapped `FF`/`FFStar`, left multiplication vs conjugation in `MovedTo` (GR3/GR4), `UnitAA`, `IsLineVec` norm $\ne 0$, `PT7`, `S2`, `S3`, `GLoc.Chars`, and `GR5`.
  - `L25` (preceding "matches" definition): fixed inverted conjugation ($\tau\kappa\tau^{-1}$ instead of $\tau^{-1}\kappa\tau$) and restored complex conjugate $\overline{\chi_2}$.
  - `L27`: removed raw dot-notation in `(b)` and restored `IsLineVec` ($\rk L_z=1$ and $\zeta_0^* G_{L_z}\zeta_0 \ne 0$).
  - `L28`: restored `v.τ = y.τ`, Gram-matrix scaling, and $\rk L_z = 1$ in the contravariant hypothesis.
  - `L29`: clarified `(PL6)` is specifically `P = (· ∉ v.tP)`.
  - `L36`: replaced undefined raw Lean identifier `\mathrm{offP}(\mathfrak v,\mathfrak w)` with inline definition of $P_{\mathrm{off}}$.
  - `L37`: unfolded "rational vector condition" and "vector function condition" inside the statement.
  - `L38`: restored omitted archimedean factors $\U(X_j)(F_\infty), \U(\Upsilon)(F_\infty)$ in double-coset quotients, compact open finite-adelic $U_j(\beta), U_T$, continuity/homomorphism in `OntoUni`, totality conventions, and eliminated 9 raw Lean identifiers.
  - `L41`: defined $c_L(\mathsf o, j)$ explicitly in `(iv)` and replaced ambiguous $\bar\chi$ with $\chi_{\rm res}$ in `(i)`.
- **Major & minor proof repairs (9 majors + 5 minors, 15 proofs/remarks repaired)**:
  - Fixed `L25` Steps 1 & 3 (non-glued $\Lambda_{\rm row}$, true role of `MemMatch.exists_read`); `L27(a)` (`vacT_twist` uses splitting-factor cancellation, not finite-order twist); `L28` Step 3 (logical bridge to `(S2)`/`(S3)` at $S_{\rm all}$); `L29` Step 1 (`ext0`); `L30` (accurate `(PL3)` statement + Step 3 Case 2 ramification vanishing via `gluedPlace_doubleStep_vanish_targetCoreLattice`); `L32` (Case 1(d) true `biVacuumOperator_zero_or_left_invertible` dichotomy + Case 2 `lastSeeSawDatumAtSplitPlaces_proof`); `L35` (repaired non-existent `\LeanRef{GlobalTheory.FamTrace.mem_Uloc_badG_alt}` -> `GlobalTheory.FamTrace.AtG.mem_Uloc_badG_alt`, which Pass 3 had wrongly recorded above as `STATEMENT-READ`, plus Step 3 `diag(g_i,1)` and notation); `L36(iii)` (true `top_lev_alt` proof of `(PL12)`); `L37` Step 1/2 (`self_dual_frame_vacuum_step_alt` and `datum_mid_alt`); `L40(i)` (removed extraneous converse pullback `subY_eq_sum_averages`, moved to `L41(ii)`); `L41(iv)` (fixed sign error in exponent $(\rk X_{j+1} - \rk X_j)/2$); `L42` Step 1 (fixed wrong $c_S$ formula and backwards induction via `MoveZero.{stepK,stepB,stepC}`).
- **Ledger status audit (4 blockers repaired -> 6 Ledger remarks after repair)**:
  - Verified `res:P6.S6.R42.L14led` IS genuinely closed via `L35` (all leaf `dom <= 19`).
  - Restored `res:P6.S6.R42.L8led` (~450 hidden decls in `L25`/`L26`), `res:P6.S6.R42.L9led` (~400 hidden decls in `L28` Step 3), `res:P6.S6.R42.L12led` (~650 hidden decls in `L30`--`L32`), and `res:P6.S6.R42.L15led` (~750 hidden decls in `L37`/`L39`/`L40`/`L42`) to `[Ledger]` remarks with exact entry points and dominator sizes; updated `res:P6.S6.R42.Ledger` and the subsection intro paragraph accordingly. `res:P6.S6.R42.L13led` remains honestly open.
- **Automated integrity & build verification**:
  - SQL verification of all 325 distinct `\LeanRef` names (193 added) and 317 distinct `\Lean` names: **0 missing**.
  - Cross-reference check of all 512 `\cref`/`\ref`/`\eqref` targets against `P6_S6_e.tex` + `label_index.tsv`: **0 unresolved**.
  - Encoding/line-ending check: pure CRLF (`CRLF=3766, LF_only=0`), **0 non-ASCII characters**.
  - Build `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S6_e.tex" --name P6_S6_e_g`: **OK**, **86 pages**, **0 undefined control sequences**, **0 multiply defined labels**, **0 missing characters**.


## STAGE C (NEEDS_WRITER)

Stage C editorial backlog pass (7 Dec 2026) for `P6_S6_e` (`NEEDS_WRITER.md` lines 63--64; full report in `paper/tex/reviews/editorial/P6_S6_e.stageC.md`, scratch evidence in `paper/tex/build/scratch_stageC_P6_S6_e/rhq_evidence.txt`).

### Assigned `NEEDS_WRITER.md` row dispositions
- **Line 63** (`[ED6_c] | from P6_S6_g p1 | define (B1)-(B7), level hypothesis, column forms, pairings`; Lean: `GlobalTheory.MiTop.BottomHypotheses`, `GlobalTheory.MiS.HypothesisAtPackage`, `GlobalTheory.MiS.LevelHypothesis`, `GlobalTheory.MiTop.botRel_of_pin_of_mem_center`): **`ALREADY_SATISFIED`**.
  - On 6 Dec 2026 (Stage A Pass 3 on `P6_S6_g`, independently verified and repaired by Referee 3), `P6_S6_g.tex` defined all requested structures field-by-field in `res:P6.S6.R44.L1` (part `(a)`: all 7 fields `(B1)`--`(B7)` of `BottomHypotheses`, with `(B1)` unfolding all 5 conjuncts of `HypothesisAtPackage`; part `(b)`: all 3 clauses `(L1)`--`(L3)` of `LevelHypothesis`; part `(c)`: `columnOfCoordinates`, `ColumnCoordinateCondition`, `IsColumnForm`, `IsPairing'` with exact a.e. equality on $\mathcal F_{\mathsf X}$ and totality convention $\Pu{u}T := 0$, `IsShiftOperator`, `PairingFormCondition`, and `BottomRelation`) and proved `botRel_of_pin_of_mem_center` completely on the page in `res:P6.S6.R44.L9` (0 open Ledger items remaining in `P6_S6_g.tex`).
- **Line 64** (`[ED6_c] | from P6_S6_g p2 | same, repeated`): **`ALREADY_SATISFIED`** (duplicate of line 63; satisfied by `res:P6.S6.R44.L1` and `res:P6.S6.R44.L9`).

### Lean declarations read (`rhq.py sig`/`src`/`file`)
- `DEFINITION-UNFOLDED` / `STATEMENT-READ`:
  - `GlobalTheory.MiTop.BottomHypotheses` (`FormsAtZero.lean:73-80`)
  - `GlobalTheory.MiS.HypothesisAtPackage` (`RealPack.lean:36-38`)
  - `GlobalTheory.MiS.LevelHypothesis` (`RealPack.lean:40-45`)
  - `GlobalTheory.MiTop.IsColumnForm` (`FormsAtZero.lean:87-88`)
  - `GlobalTheory.MiTop.IsPairing'` (`FormsAtZero.lean:70-72`)
  - `GlobalTheory.MiTop.BottomRelation` (`FormsAtZero.lean:100-105`)
  - `GlobalTheory.MiTop.columnOfCoordinates` (`FormsAtZero.lean:81-82`)
  - `GlobalTheory.MiTop.ColumnCoordinateCondition` (`FormsAtZero.lean:83-86`)
  - `GlobalTheory.MiTop.IsShiftOperator` (`FormsAtZero.lean:96-99`)
  - `GlobalTheory.MiTop.PairingFormCondition` (`FormsAtZero.lean:89-95`)
  - `GlobalTheory.Fam.PackageHypotheses` (`TrueW.lean:26-36`)
  - `GlobalTheory.Core.Mi.IdE` (`ThetaIdentityOfMapsAll.lean:66-67`)
  - `GlobalTheory.Count.GapGe` (`LayerProd.lean:88-89`)
  - `Formalism.L2.SG.PackageTie2.FinX` (`ParametersTermRelations.lean:170-185`)
  - `Formalism.IndefR.RecTie.Used0` (`RecTie.lean:189-190`)
  - `Formalism.IndefR.Links.RealDat3.Char3` (`ZeroPartEigenvalueConvention.lean:243-258`)
  - `Formalism.IndefR.Mi.FramesOKg2` (`FramesOKg2.lean:27-28`)
  - `GlobalTheory.MiS.DcPtG` (`CxTiesOf.lean:23-28`)
  - `Formalism.IndefR.Cx.CxData.RatZ` (`PartsOrth.lean:218-221`)
  - `Formalism.IndefR.CxPass.GUnit3` (`LiftGoodPartComplexEqRangeFamily.lean:18-19`)
  - `Formalism.IndefR.Cx.GEquiv3` (`PrimitiveStatementsWithPassage.lean:58-60`)
  - `Formalism.IndefR.Cx.PrincipalLevelBijectivity` (`PrimitiveStatementsWithPassage.lean:85-90`)
  - `Formalism.IndefR.Cx.LevType3` (`PrimitiveStatementsWithPassage.lean:91-93`)
- `PROOF-READ`:
  - `GlobalTheory.MiTop.botRel_of_pin_of_mem_center` (`BotRelTwo.lean:32-136`, dom=124)

### Local cross-reference pointers added in `P6_S6_e.tex`
- `res:P6.S6.R42.L1`(h)(W1): added citation-only pointer `(\cref{res:P6.S6.R44.L1}(a),~(b))` right after "the bottom hypotheses and the level hypothesis of $\mathsf W$" (matching the Pass 3 cross-file request from `P6_S6_g.closure.md` / `P6_S6_g.referee3.md`; no change of mathematical content).
- `res:P6.S6.R42.L1r`: updated scope sentence to cite `\cref{res:P6.S6.R43a,res:P6.S6.R43b,res:P6.S6.R43g}` and `\cref{res:P6.S6.R44.L1}(a),~(b)`.
- `res:P6.S6.R42.Ledger`: sharpened the `res:P6.S6.R44.L1` reference to specify `(a),~(b)` for `(B1)--(B7)` (including hypothesis at the package) and `(L1)--(L3)`, `(c)` for column forms, pairings and bottom relation, and `\cref{res:P6.S6.R44.L9}` for the proof of the bottom relation. Open Ledger count unchanged (`ledger_delta = 0`, 6 open Ledger remarks).
- Build `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S6_e.tex" --name P6_S6_e_stC`: OK, 86 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character:` lines, 0 non-ASCII characters, pure CRLF (`CRLF=3770, LF_only=0`), 0 unresolved `\cref`/`\ref`/`\eqref` targets.


## STAGE C REFEREE

Independent blind-unfolding referee pass on Stage C edits (7 Dec 2026). Full report in `paper/tex/reviews/editorial/P6_S6_e.stageC_ref.md`; blind unfolding notes written prior to reading `P6_S6_e.tex`, `P6_S6_e.stageC.md`, or `P6_S6_e.evidence.md` in `paper/tex/build/scratch_ref_stageC_P6_S6_e/blind_lean_notes.md`.

### Integrity & Stage C verification
- Mechanical diff check (`before_stageC/P6_S6_e.tex` vs `sections/P6_S6_e.tex`): 0 deleted labels, 0 lost `\Origin` lines (43/43), 0 lost `\Lean` lines (43/43); all 49 Lean identifiers on `res:P6.S6.R42.L1` verified via `rhq.py sig` (0 missing).
- Verified Stage C's `ALREADY_SATISFIED` disposition for `NEEDS_WRITER.md` lines 63--64 and the added cross-references `\cref{res:P6.S6.R44.L1}(a),~(b)` and `\cref{res:P6.S6.R44.L9}` against `P6_S6_g.tex` (all 7 fields `(B1)`--`(B7)` of `BottomHypotheses`, 5 conjuncts of `HypothesisAtPackage`, 3 clauses `(L1)`--`(L3)` of `LevelHypothesis`, auxiliary period predicates, and complete proof of `botRel_of_pin_of_mem_center`).

### Blind unfolding & statement audit (pre-repair verdicts)
- Audited 2 items: `res:P6.S6.R42.L1` (`WRONG`, 3 pre-existing major mathematical errors + secondary deviations, all repaired in place; Stage C's added citation pointer itself was exact) and `res:P6.S6.R42.L1r` (`EXACT`, minor explicitness addition `(c), (d')`).
- **Repairs applied to `P6_S6_e.tex`**:
  1. `res:P6.S6.R42.L1`(d')(R1) (`GlobalTheory.Core.Rk.Top.IsJ.eqv`, `Formalism.L2.Forms.IsTr`): fixed inverted group-action direction from "$y'$ is the translate of $y$ by $g$ at $\tau$" to "$y$ is the translate of $y'$ by $g$ at $\tau$ (i.e.\ $y_\tau=g\,y'_\tau$ and $y_{\tau'}=y'_{\tau'}$ for $\tau'\ne\tau$)".
  2. `res:P6.S6.R42.L1`(b), (d'), (d')(R3) (`GlobalTheory.Core.Rk.Top.HasMat`, `GlobalTheory.Fam.ReadsG`, `GlobalTheory.Fam.LevG`, `Formalism.L2.Forms.ClassesAtPrimes`) and matching auxiliary line in `L5`: restored the omitted trivial-archimedean requirement $h\in\U(X')(\A)_f$ in both `ReadsG` and `LevG`, replaced "frame representative" with finite-adelic matrix representative, and clarified in `(b)` that the level group/character belongs to the member rather than each class.
  3. `res:P6.S6.R42.L1`(h)(W5) (`GlobalTheory.Fam.LevelCondition'`): fixed wrong character identification ("the level characters agree with the twist characters") to "for every twist $s\in\mathfrak T$ the twist Hecke character of the real datum equals the Hecke character of the template at $\mu(s)$" (`(pk_z W).xiH t = I.xi (W.P.I.tup t)`).
  4. `res:P6.S6.R42.L1`(c), (d), (h)(W1), (h)(W2), and `L1r`: separated `Geo` measures from `GeoMeas` Haar/volume-scaling conditions in `(c)`/`(d)`, sharpened `RealDat.ExAt`, `PackageHypotheses.hTop` (`datXt t` trivial level-$P$ structure), and `ValidRealPackage.std` (`I.StdC l Z W.R.T.cols`), fixed 4 doubled `\mathfrak \mathfrak c(\mathsf f)` typos in `L1`, and listed `(c), (d')` explicitly in `L1r`.
- **Lean declarations read (`rhq.py sig`/`src`/`file`, `rhx.py deps`/`find`)**: `GlobalTheory.MiS.RealPackAlt`, `HypothesisAtPackage`, `LevelHypothesis`, `packageCoefficientSpace`, `Formalism.L2.RecTAlt`, `STiesRAlt`, `RowSideFamily`, `DefSub`, `DefCols`, `SPer`, `IndefScale`, `IndefiniteRealisation`, `IndefiniteRealisationRecursion`, `RealDat`, `RealDat.ExAt`, `LevCh`, `LevCh.datXt`, `GlobalTheory.Fam.{pk_z, complexLevelStructure, Geo, GeoMeas, RowCh, RowCh.Is, RowCh.Same, ColCh, commOf, tupOf, datXP, FamilyCharacter, FamilyCharacter.c, FamilyCharacter.t, FamilyCharacter.RowOK, FamilyCharacter.ColOK, tailCoefficient, ReadsCoefficients, ReadsG, LevelCondition, LevG, LeadingReadAt, LeadingReadStatement, leadingLinearMap, UnitRatio, AllFamilyConditions, PackageHypotheses, ValidRealPackage, GeometricFamilyConditions, LevelCondition', QAllAlt}`, `GlobalTheory.Core.Rk.Top.{HasMat, IsJ}`, `Formalism.L2.Forms.{IsTr, ClassesAtPrimes}`, `Formalism.BasicNotions.{Host, PeriodMap, PeriodMap.Ptil}`, `GlobalTheory.Core.Mi.{SBes, SBes.Adapted, IsTransportAdelicCorrection, IsTypePlaces}`, `GlobalTheory.MiTop.{rowFormOfVector, rowFormOfTuple, col0_alt, descentToLevelZero, BaseRowSpace, rJ_z, realCharacter, formsAtZero, Framed, BottomData, BottomData.per, BottomData.Pin, BottomHypotheses, LinkVanishes, LinkTailCondition, LinkDescends, LinkSurjective, LinkCommutes, FamilyRatioCondition, FamilyAllConditions, qPrime_alt, PlacedConditions, PlacedAlt, famAllQ_of_allTrue_alt}`, `GlobalTheory.AdForm.TwStdAlt`, `GlobalTheory.ChainOnto.OntoAll`, `GlobalTheory.SeeSaw.{Comm, Tup, Tup.per, Tup.up, Tup.col, Tup.dn, Tup.cTop, Tup.cBot, LawsX}`, `GlobalTheory.IndefiniteRowSideFullHecke.ThetaSourceAction.NodeGap`.
- **Final build verification**: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S6_e.tex" --name P6_S6_e_stCref` -> **OK**, **86 pages**, **0** undefined control sequences, **0** multiply defined labels, **0** `Missing character:` lines in `main.log`, **0** non-ASCII characters, pure CRLF (`CRLF=3774, LF_only=0`), **0** unresolved `\cref`/`\ref`/`\eqref` targets.

## CLOSURE (fourth pass, 9 Dec 2026)

Closing editor, fourth pass, file `P6_S6_e` (unit `P6.S6.R42`). Ledger remarks before: 6 (`L8led`, `L9led`, `L12led`, `L13led`, `L15led`, `Ledger`). After: 6 (none could be removed whole; ten of the entry points they named were resolved, and `L8led`, `L9led`, `L12led`, `L15led`, `Ledger` were rewritten to name only what remains). New results: `res:P6.S6.R42.L43` to `res:P6.S6.R42.L48` (six lemmas). No printed statement of an existing numbered lemma, theorem or definition was changed. Build `P6_S6_e_close4`: OK, 98 pages (was 86), 0 undefined control sequences, 0 multiply defined labels, ASCII only, CRLF kept, every `\cref` target is in the file or in `label_index.tsv`, every Lean name of the file is in the declaration index (the one pre-existing artefact `exists_orthonormal_frame$_2$` is not mine).

Evidence levels: PROOF-READ = the Lean proof body was read with the lookup tool (or from the source file) and the text follows it; STATEMENT-READ = only the statement (`sig`) was read.

### Per item

**res:P6.S6.R42.L12led (a): `GlobalTheory.ContrComb.contr_comb_main` (41), `GlobalTheory.LastVacPf.lastVac` (21)** : kind (1), written elsewhere now.
- Read: `GlobalTheory.SeeSaw.VacShape.vacOfShape` (PROOF-READ, 35 lines: it is the assembly of `T.flatMapPreservesVacuum_proof`, `T.besselThetaContraction_extendByZero_vacuum_smooth`, `T.lastSeeSawDatum_of_vacua_is_vacuum_both`); `GlobalTheory.SeeSaw.GoodAt`, `GlobalTheory.SeeSaw.SplitAt`, `GlobalTheory.FinPl.FlatVac` (definitions, read).
- Printed statements read: `res:P6.S7.R18.L25` (a),(b),(c) (Lean roots `T.flatMapPreservesVacuum_proof`, `FinPl.FlatVacuum.flatVac`), `res:P6.S7.R18.L26`(c) (`ContrComb.contr_comb_main`), `res:P6.S7.R18.L27` (`LastVacPf.lastVac`), in `P6_S7_c.tex`. They give exactly the three inputs of `vacOfShape`, under hypotheses available in `res:P6.S6.R42.L29` ((S2) = BF/FB-adaptedness, (S3) = orthogonal splitting, (PT4), (PT5)).
- Action: proof of `res:P6.S6.R42.L29` rewritten (Steps 1 to 3 now cite the three results; the earlier heuristic sentences about "partial Fourier transforms leaving indicators invariant" are gone). `L29` is now completely proved.

**res:P6.S6.R42.L12led (b): `GlobalTheory.FinPl.suppFirst_all` (69)** : kind (1).
- Printed statement read: `res:P6.S7.R18.L21` (a),(b),(c) (Lean roots `T.besselToJacobiFirstStepFlatMapSupport_all`, `FinPl.suppFirst_all`), and `res:P6.S7.R18.L22` (`T.jacobiToBesselFlatMapSupport_proof`).
- Read: `GlobalTheory.SeeSaw.offOfShape_all` and `offOfShape_of_supp` (PROOF-READ), `GlobalTheory.FinPl.SuppSecond` (definition).
- Action: Steps 2 and 3 of the proof of `res:P6.S6.R42.L30` cite them.

**res:P6.S6.R42.L12led (b): `GlobalTheory.T.threeOrbits_gluedCore_atPlace` (27)** : kind (4), written: `res:P6.S6.R42.L43`.
- PROOF-READ: `GlobalTheory.FinPl.orbitGlued`, `GlobalTheory.FinPl.zero_col_mem`, `GlobalTheory.FinPl.glued_last_integral` (with `GluedInt.form_frame`, `GluedInt.row_orth`, `GluedInt.cAe_smul`), `GlobalTheory.GluedOrbit.smul_gluedS_cases`, `GlobalTheory.GluedOrbit.eq_gluedS_of_mem`, `GlobalTheory.GluedOrbit.gluedS_zero_eq_lastPair_lat`, `GlobalTheory.LevelUnfold.oneOrbit`.
- Definitions read: `GlobalTheory.FinPl.OrbitGlued`, `GlobalTheory.FinPl.GluedCore`, `GlobalTheory.LatPair.gluedS`, `GlobalTheory.IndefiniteRowSideFullHecke.AppendedVectorData.lastKer`, `...lastPair`, `GlobalTheory.FinPl.Frame`, `Frame.IsLat`, `Frame.IsLatMoved`, `IsSumFrame`, `latV`, `latA`, `InK`, `Moves`, `grpAt`, `SplitPt.UnitAA`, `GlobalTheory.LatPair.IsGlue`, `isGlue_iff`, `GlobalTheory.RootEx.embX`, `GlobalTheory.MixPer.vecB`.
- STATEMENT-READ: `GlobalTheory.T.splitPlaceHermitianFrame_properties`, `GlobalTheory.T.orthogonalEmbedding_splitPlace_blockDiagonal`, `GlobalTheory.FinPl.FrameLat.csec_mem_iff`, `GlobalTheory.FinPl.FrameLat.pairing_inv`.
- The statement of `L43` renders `OrbitGlued` with the four fields of `GluedCore` spelled out as (G1) to (G4) (`unit`, `sum`, `norm`, `lat`); `lastKer Λ` is `Λ ⊕ O e_*`, `(lastPair q Λ).lat` is `Λ ⊕ q^{-1} O e_*` (`gluedS_zero_eq_lastPair_lat`).

**res:P6.S6.R42.L12led (b): `GlobalTheory.T.gluedPlace_doubleStep_vanish_targetCoreLattice` (29)** : kind (5), still open.
- PROOF-READ: `GlobalTheory.FinPl.vertexGlued_vanish_lastLat` (12 lines) and the second clause of `GlobalTheory.FinPl.Vertex.vertexGlued` (lines 486 to 611). Definitions read: `VertexGlued`, `SourceGlued`, `Contraction`, `OverBasic`, `Over`.
- Why open: the proof is a combination of `T.splitPlace_lineComponents_contraction` (dom 85), `T.sourceLiftAtGluedPlace_proof`, `T.gluedLattice_finite_expansions_localField` (19), `T.splitPlace_baseVacuum_datum_exists_unique` (13), `T.splitPlace_linearModel_latticeVacuum_base` (11) and three Fourier-pairing computations; none of these is on the page anywhere in the paper (checked by name in all section files), and they are real arguments. The remark now names them. The use of the theorem in `L30` Step 3, Case 2 is stated precisely, with the four routine links around it delegated (list below).

**res:P6.S6.R42.L12led (c): `allPositions_holds` (49), `gsupp1_all` (14), `gsupp2_all` (5)** : kind (5), still open, unchanged.
- STATEMENT-READ: `GlobalTheory.LocMod.GSupp2`, `GlobalTheory.SeeSawLaws.gsupp2_all` (PROOF-READ, 10 lines: an assembly), `GlobalTheory.SymChain.allPositions_holds` (PROOF-READ, 6 lines: an assembly of five `T.symmetricLevelChain_*` statements), `GlobalTheory.LocFlat.symCollapse_of_allPositions`, `GlobalTheory.LocFlat.SymCollapse`, `GlobalTheory.T.support_levelPlace_symmetricChain_secondHalf`.
- Why open: the symmetric local datum (`SymData`, its `Pattern`, `SupportAt`, `ClassAt`, `OneIndexAt`) is not defined in the paper, and its theory (cone of `allPositions_holds`: 204 theorems, about 2,900 lines) could not be put on the page in this run.

**res:P6.S6.R42.L12led (d): `GlobalTheory.T.biVacuumOperator_zero_or_left_invertible` (30)** : kind (4), written: `res:P6.S6.R42.L44` (abstract lemma) and `res:P6.S6.R42.L45`.
- PROOF-READ: `GlobalTheory.isolate_abstract` (149 lines), `GlobalTheory.FinPl.biInv_main` (74 lines), the whole of `BiVacuumOperatorZeroOrLeftInvertible.lean` (`ZeroOrInv.twoT`, `twoT_mul`, `twoT_comm`, `bet`, `chi`, `kOp`, `app_eq`, `kOp_good`, `ofK`, `ofK_app`, `ofK_at`, `comp_part`), `GlobalTheory.FinPl.VacSign.latO_acts_by_signs` (86 lines), `GlobalTheory.SelfDualAt.latO_ann_at` (26 lines), `GlobalTheory.LatVac.signGroup`.
- Definitions read: `GlobalTheory.FinPl.BiInv`, `GlobalTheory.SeeSaw.BiOp`, `BiOp.app`, `GlobalTheory.FinPl.OpAt`, `CombAt`, `MxAt`, `Places`, `BiVacAt`, `Vac`.
- STATEMENT-READ: `GlobalTheory.T.eq_zero_or_exists_inverse_combination_of_separating`, `GlobalTheory.T.homLatticeCompletion_splitPlaces_acts_by_signs`, `GlobalTheory.SplitVac.idem_latO`, `GlobalTheory.HeisComb.main`, `GlobalTheory.ProdLocInv.biComb_comp`.
- Uses in `L32`: Case 1(c) uses clause (a) (`SeeSawLevelPrimeLawDoubleStep.lean:171`, `.1`), Case 2 uses clause (b) (`LevelPrimeLawLastTwoStepsAllTuples.lean:78`, `.2`); both checked in the source.

**res:P6.S6.R42.L12led (d): `extensionByZeroAtSplitPlaces_proof` (88), `contractionOfVacuumCombinations_proof` (118), `lastSeeSawDatumAtSplitPlaces_proof` (153)** : kind (5), still open, not opened in this run.

**res:P6.S6.R42.L9led (a): `GlobalTheory.T.local_component_measure_relation_alt` (19)** : kind (4), written: `res:P6.S6.R42.L46`.
- PROOF-READ: `GlobalTheory.CoreLat.exists_selfDual_core_alt` (75 lines). STATEMENT-READ: `CoreLat.selfDualFor_map` (with its first lines), `CoreLat.selfDualFor_sum`, `CoreLat.line_mat_eq`, `CoreLat.isSelfDualC_iff`; definitions `CoreLat.SelfDualFor`, `GlobalTheory.Unf.Link`.
- `L46` is stated in a stronger form than the Lean root (fewer hypotheses: only those the Lean proof uses, namely `hIs` for the self-duality of the `L_j`, `hTau`, the norm of `ζ₀`, and the existence of a self-dual lattice of `L_z` at a place not containing `T_u`); this is said in the statement. Use checked in `ExistsShapeIntegralInNormalFrames.lean:67`.

**res:P6.S6.R42.L9led (a): `exists_lattices_goodPosition_all_places` (95), `local_component_measure_bound_alt` (77), `..._scalar_alt` (39), `..._equation_alt` (39)** : kind (5), still open, not opened in this run.

**res:P6.S6.R42.L9led (b): `GlobalTheory.T.standardPairs_exist_at_levelPrime` (20)** : kind (4), written: `res:P6.S6.R42.L47`.
- PROOF-READ: the whole of `StandardPairsExistAtLevelPrime.lean` (`StdExProof.stdEx'`, `pr_int`, `val_pr_eq_one`, `isLat_std`, `scPair`, `scPair_hasVal`, `qt_facts`, `not_sq_dvd`, `places_over`), `GlobalTheory.AdForm.StdT.places_injective`.
- Definitions read: `GlobalTheory.AdForm.StdEx'`, `GlobalTheory.AdForm.StdT`.
- STATEMENT-READ: `GlobalTheory.InhPt.exists_splitPt_frame_char`, `GlobalTheory.FinPl.UnitAt.unitAA_level`, `GlobalTheory.St.G.record_facts`, `GlobalTheory.StdFrames.exists_isIdemAt`, `GlobalTheory.IdemUnder.under_eq_of_isIdemAt`.
- The facts on `T_u`, `π_u` quoted in the statement (`T` prime, `π π̄ = T`, coprimality, norm `T` of the primes dividing `π`, `T` splits completely) are the template laws `l.pr.T_prime`, `l.pr.piT_norm`, `l.pr.piT_cop`, `l.pr.vT_norm` and `record_facts`, as used in the Lean proof; they are presented as consequences of the template laws, not as hypotheses.

**res:P6.S6.R42.L9led (b): `GlobalTheory.T.true_family_vacuum_data_alt` (21)** : kind (3), routine verification.
- PROOF-READ: `GlobalTheory.XGeoStd.Frames.exists_locX_std_alt` (84 lines): the frames are identity matrices reindexed by block orderings and one diagonal frame; the five fields (`last`, `latX`, `latM`, `latT`, `frameTop`) are checked entry by entry. No real argument. STATEMENT-READ: `GlobalTheory.XGeoPlace.exists_index_place_eq_of_readsStd_of_mem` (supplies the split point with the four properties; use checked in `ExistsXgeo.lean:63-64`).
- Action: the sentence for clause (v) in the proof of `res:P6.S6.R42.L27`(a) now says what is constructed and what is verified, with the two pointers.

**res:P6.S6.R42.L9led (b): `movedVacuum_invariant_under_singleSplitPlace` (22), `RatDec.exists_yRat_alt` (28), `RLatMove.move_main_alt` (29), `CommonVac.exists_common_vacua_alt` (30)** : kind (5), still open. Their direct dependencies were listed (`rhx deps`); `moveT_split` (146 lines) rests on `Mem.ChiIdeal.isChi_chiId`, `StdStepsT.stdPair_steps_all`, `ThetaMove.SeamMoves.moves_ambOf`; `exists_yRat_alt` on `Core.Mi.exists_sBes_scaled_dual` (dom 98). Not written in this run.

**res:P6.S6.R42.L8led (b): `GlobalTheory.T.level_place_frame_exists_alt` (26)** : kind (4), written: `res:P6.S6.R42.L48`.
- PROOF-READ: `GlobalTheory.LineAtG.line_atG_alt` (33 lines), `GlobalTheory.LevelLine.line_indep_alt`, `GlobalTheory.LevelLine.single_alt` (80 lines), `GlobalTheory.LevelLine.line_bes` (77 lines), `GlobalTheory.LevelLine.line_moved` (65 lines), `GlobalTheory.LevelLine.cond_iff`, `small_iff`, `int_pr`; definitions `LevelLine.Small`, `LevelLine.Cond`.
- STATEMENT-READ: `GlobalTheory.T.placed_bessel_pair_central_alt`, `GlobalTheory.T.exists_unit_multipliers_line_in_movedLattice_split`, `GlobalTheory.LineAtG.tOf_fix_first_alt`, `GlobalTheory.LineAtG.mem_latLoc_line_iff`, `GlobalTheory.LineIdeal.first_vec`, `GlobalTheory.LevelLine.sc_mul`.
- The statement of `L48` is the statement of the Lean root with `PlacedAlt` rendered as "the placed conditions without the top-primitivity clause" (the wording of `res:P6.S6.R42.L25`) and `IsTranslate'` as "translate". INFERRED (not re-checked in this pass): that the paper's "translate" of the paragraph before `L25` is `IsTranslate'`; it is the correspondence used by the third-pass referee for `L26`.

**res:P6.S6.R42.L8led (a) and `line_ideal_atT_alt` (77)** : kind (5), still open, not opened in this run.

**res:P6.S6.R42.L15led (c): `GlobalTheory.T.howeSpan_families_of_places` (50, inside `GlobalTheory.KJAvg.avg_span`, 51)** : kind (1), written elsewhere now; the remaining argument of `avg_span` written in the proof of `res:P6.S6.R42.L40`(i).
- `T.howeSpan_families_of_places` is `GlobalTheory.KJInf.howeSpan_all` (`src`: a three-line wrapper), which is the first Lean root of `res:P6.S7.R21.L6` ("Equivariant maps are combinations of substitutions", `P6_S7_d.tex`); its printed statement was read and is the definition `GlobalTheory.KJInf.HoweSpan` (read).
- PROOF-READ: `GlobalTheory.KJAvg.avg_span` (62 lines): expansion of the substituted polynomial in monomials, the averaged map `Q`, its equivariance by left invariance and surjectivity of `r` (`OntoUni`), then `HoweSpan`. The paragraph added to `L40` follows it.

**res:P6.S6.R42.L13led, and the other items of res:P6.S6.R42.L15led** : kind (5), still open, not opened in this run (`L13led` is unchanged; `L15led` lost item (c), first entry).

**res:P6.S6.R42.Ledger** : first paragraph rewritten to the present state (complete lemmas now include `L29`, `L43` to `L48`; sizes of the clusters updated). The statement-level paragraph is unchanged.

### DELEGATED TO THE FORMALIZATION (new pointers of this pass)

| Declaration | Read | Why routine |
|---|---|---|
| `GlobalTheory.T.splitPlaceHermitianFrame_properties` | STATEMENT-READ | standard description of the unitary group at a split place in a frame (image of `GL`, stabiliser of a carried lattice) |
| `GlobalTheory.FinPl.zero_col_mem` | PROOF-READ | the step is written on the page; pointer names its formal source |
| `GlobalTheory.FinPl.FrameLat.csec_mem_iff` | STATEMENT-READ | self-duality read as the pairing of the two halves of a split place |
| `GlobalTheory.FinPl.FrameLat.pairing_inv` | STATEMENT-READ | invariance of the hermitian pairing under a unitary element, in coordinates |
| `GlobalTheory.FinPl.GluedInt.form_frame` | PROOF-READ | direct computation with the columns of a sum frame |
| `GlobalTheory.FinPl.glued_last_integral` | PROOF-READ | written on the page |
| `GlobalTheory.GluedOrbit.eq_gluedS_of_mem`, `GlobalTheory.GluedOrbit.smul_gluedS_cases` | PROOF-READ | written on the page |
| `GlobalTheory.LevelUnfold.oneOrbit` | PROOF-READ | transitivity of `GL_n(K)` on lattice pairs (adapted basis) |
| `GlobalTheory.T.orthogonalEmbedding_splitPlace_blockDiagonal` | STATEMENT-READ | block-diagonal form of `o_B(a,1)` in a sum frame |
| `GlobalTheory.T.secondFlatMap_moved_core_lattice_vacuum` | STATEMENT-READ | the flattening of a moved vacuum is a vacuum of the moved self-dual core lattice |
| `GlobalTheory.T.splitPlaceFrameLattice_of_movedLattice` | STATEMENT-READ | unfolding of "moves" and "carries" |
| `GlobalTheory.T.secondFlatMap_unipotent_stabilizer_translate_scalar` | STATEMENT-READ | equivariance of the flattening under the flag unipotent and invariance under the stabiliser |
| `GlobalTheory.T.besselDoubleStep_linear_in_secondDatum` | STATEMENT-READ | linearity |
| `GlobalTheory.T.unitNormVectors_one_orbit_selfDualLattice_split` (`FinPl.OrbitSplit`) | STATEMENT-READ | the split-core analogue of `L43`; as in `res:P6.S7.R18.L6`, from `res:A.4.40`(c) |
| `GlobalTheory.T.besselUnfolding_orbit_mem_parabolic_mul_stabiliser` | STATEMENT-READ | regrouping of a product into Bessel group times stabiliser |
| `GlobalTheory.SelfDualAt.latO_ann_at` | PROOF-READ | restriction to `P` of the self-duality of the adelic lattice `Λ(L,L')` |
| `GlobalTheory.SplitVac.idem_latO` | STATEMENT-READ | `Λ_{{v}}` is stable under the split idempotent |
| `GlobalTheory.FinPl.VacSign.latO_acts_by_signs` | PROOF-READ | written on the page |
| `GlobalTheory.HeisComb.main` | STATEMENT-READ | a product of Heisenberg combinations is a combination supported on sums |
| `GlobalTheory.CoreLat.selfDualFor_map`, `selfDualFor_sum`, `line_mat_eq` | STATEMENT-READ | transport of a self-dual lattice by a similitude of factor ±1; orthogonal sums; 1x1 matrices |
| `GlobalTheory.CoreLat.exists_selfDual_core_alt` | PROOF-READ | written on the page |
| `GlobalTheory.StdFrames.exists_isIdemAt` | STATEMENT-READ | a prime different from its conjugate has an idempotent |
| `GlobalTheory.InhPt.exists_splitPt_frame_char` | STATEMENT-READ | the completion at an unramified degree-one prime as a split point; frames with prescribed matrices; a tied character of conductor 1 |
| `GlobalTheory.IdemUnder.under_eq_of_isIdemAt` | STATEMENT-READ | the place under a prime carrying an idempotent |
| `GlobalTheory.T.places_dvd_norm_iff_under_primes_dvd` | STATEMENT-READ (through `StdExProof.places_over`) | primes over a norm |
| `GlobalTheory.FinPl.UnitAt.unitAA_level` | STATEMENT-READ | local unit scaling at the places over the level prime |
| `GlobalTheory.AdForm.StdT.places_injective`, `StdExProof.val_pr_eq_one`, `StdExProof.isLat_std`, `StdExProof.stdEx'` | PROOF-READ | written on the page |
| `GlobalTheory.XGeoPlace.exists_index_place_eq_of_readsStd_of_mem` | STATEMENT-READ | existence of a split point with unit scaling at a level or twist place where `π_u` is a unit |
| `GlobalTheory.T.true_family_vacuum_data_alt` | PROOF-READ | identity and diagonal frames; entrywise checks |
| `GlobalTheory.T.exists_unit_multipliers_line_in_movedLattice_split` | STATEMENT-READ | the multipliers of a non-zero vector into a lattice at a split place form a principal ideal |
| `GlobalTheory.LineAtG.mem_latLoc_line_iff` | STATEMENT-READ | local and adelic formulations of the same membership |
| `GlobalTheory.LineAtG.tOf_fix_first_alt` | STATEMENT-READ | `g_u` and `emb_B` fix the first isotropic vector |
| `GlobalTheory.LineIdeal.first_vec` | STATEMENT-READ | the first isotropic vector of the split Bessel datum in terms of `e_R(0)` |
| `GlobalTheory.LevelLine.sc_mul` | STATEMENT-READ | product of the scale and of the image of `μ` |
| `GlobalTheory.LevelLine.line_moved`, `line_bes`, `cond_iff`, `single_alt`, `line_indep_alt` | PROOF-READ | written on the page |

### Cross-file check
Names of all entry points of the six remarks were searched in every section file (`fn.py` in the scratch directory): only `contr_comb_main` (`P6_S6_d`, `P6_S7_c`), `lastVac`, `suppFirst_all`, `flatVac`, `contrFactor` (`P6_S7_c`) and `KJInf.howeSpan_all` / `KJAvg.avg_span` (`P6_S7_d`) occur outside this file; all were followed up above.

## REFEREE 4 (independent referee no. 1 of 2, 9 Dec 2026)

Scope: statements of `L1`, `L1r`, `L24`, `L25`, `L31`, `L33`--`L39`, `L41`, `L42`; proofs of `L25`, `L31`, `L33`--`L37`, `L39`, `L41`, `L42`, `L9`, `L12`; the Ledger remarks `L8led`, `L9led`, `L12led`, `L15led`, `Ledger` where they concern these results. Every declaration below was read with `rhq.py sig/src/file` in this run (scratch: `paper/tex/build/scratch_referee4_P6_S6_e/`, dumps `L24_src.txt`, `L24_sub.txt`, `L24_sub2.txt`, `L1_src.txt`, `L1_src2.txt`, `L1f_src.txt`, `L25_src.txt`, `L38_src.txt`, `L41_src.txt`, `roots_sig.txt`, `roots_src.txt`, `vcom.txt`). Patches: `patch1.py` to `patch4.py`; the file before this run is `P6_S6_e.orig.tex` there.

### Findings and changes

| finding | Lean read | kind | change |
|---|---|---|---|
| L24(b): the residue characters `chi_{res,i}` were used undefined | `GlobalTheory.LatPair.resChar` | STATEMENT-READ (def) | defined: `chi_{res,i}(a)=chi_i(q^{-1} a-hat)` |
| L24(b): the monomial takes any character of the ideles, not only Hecke characters | `GlobalTheory.SeeSaw.TDat.mono`, `GlobalTheory.FinPl.SplitPt.idele` | STATEMENT-READ | "Hecke character" replaced by "character of `A_E^x` with values in `S^1`" |
| L24(c)(S2): the gloss of good/adapted position dropped the clause `last` (for `rho>0`) and called the psi-primitivity of consecutive isotropic columns "primitivity of the line vector" | `GlobalTheory.SeeSaw.GoodAt`, `GlobalTheory.FinPl.GoodBF`, `GlobalTheory.FinPl.AdaptFB`, `MonoAt`, `PrimAt`, `ColsAt`, `Tame` | STATEMENT-READ | rewritten clause by clause |
| L24(c)(S3): the hom-lattices of the tau-clause were not named | `GlobalTheory.SeeSaw.SplitAt`, `OrthAt`, `Formalism.IndefR.Datum.latO`, `GlobalTheory.FinPl.kap` | STATEMENT-READ | lattices `(L_{j+1},L_z')` and `(L'_{j,0},L_{j+1})` named |
| L24(d): characters `mu_j` of `GLoc.Chars` take values in `C^x`, not `S^1` | `GlobalTheory.SeeSaw.GLoc.Chars` | STATEMENT-READ | corrected |
| L24(d): the symmetric local datum is not defined in the paper; the local combinations were glossed | `GlobalTheory.SeeSaw.GLoc` (fields `eg_is`, `egT_is`, `cg_mid`, `cg_pen`, `cg_top`), `GlobalTheory.SymChain.SymData` | STATEMENT-READ | the five realisation clauses stated; the datum declared recorded by role (also in `Ledger`) |
| L24(d): ranges of (GP3); quantifier of (GR5) | `GlobalTheory.SeeSaw.GPin`, `GlobalTheory.Fam.LocalGroupReading` | STATEMENT-READ | ranges `j+1<m`, `j+2=m`, `j<m` added; "for every such choice of the x_i" |
| L1 changed clauses (b), (d) row-coherence, (d') reads, (R1), (R3), (W1), (W2), (W5); also (e), (f), (g) | `GlobalTheory.Fam.FamilyCharacter.RowOK`, `GlobalTheory.Fam.GeoMeas`, `GlobalTheory.Fam.ReadsG`, `GlobalTheory.Core.Rk.Top.HasMat`, `GlobalTheory.Core.Rk.Top.IsJ`, `Formalism.L2.Forms.IsTr`, `GlobalTheory.Fam.LevelCondition`, `GlobalTheory.Fam.LevG`, `GlobalTheory.Fam.PackageHypotheses`, `Formalism.IndefR.Links.LevCh.datXt`, `GlobalTheory.Fam.ValidRealPackage`, `GlobalTheory.Fam.LevelCondition'`, `GlobalTheory.Fam.GeometricFamilyConditions`, `GlobalTheory.AdForm.TwStdAlt`, `GlobalTheory.Fam.AllFamilyConditions`, `GlobalTheory.MiTop.Link*`, `GlobalTheory.MiTop.FamilyRatioCondition`, `GlobalTheory.Fam.UnitRatio`, `GlobalTheory.MiTop.BottomData.Pin`, `GlobalTheory.MiTop.Framed` | STATEMENT-READ | none (EXACT) |
| L1r: `1 <= r_S` separate hypothesis | `GlobalTheory.MiTop.famAllQ_of_allTrue_alt`, `GlobalTheory.MiTop.FamilyAllConditions` | STATEMENT-READ | none |
| L25 statement | `GlobalTheory.T.exists_isAt_of_placed_framed`, `GlobalTheory.MiTop.PlacedAlt`, `IsTranslate'`, `translationElement`, `GlobalTheory.Core.Mi.Matches`, `Formalism.IndefR.AutomorphicEvaluation.ConjLevel`, `GlobalTheory.Core.Mi.rowChi` (`= star chi2`), `rowJ`, `IsTransportAdelicCorrection` | STATEMENT-READ | none (EXACT; the conjugate character is right) |
| L25 proof: Step 1 asserted the local constructions without saying they are open | `GlobalTheory.MiTop.exists_isAt_alt` (PROOF-READ), `GlobalTheory.LevZeroMem.mem_K_two_iff_of_family_character` (PROOF-READ) | minor | one sentence: Step 1 is recorded in `L8led`(a) |
| L31 statement | `GlobalTheory.T.seeSawUnfolded_support_and_value_at_fixed_level`, `GlobalTheory.SeeSaw.VCom`, `VCom.withCG`, `WeilOK`, `GSupp`, `GValue` | STATEMENT-READ | none (EXACT) |
| L31 proof: the single-place value identities (Part 1) are real arguments hidden behind `gValue_mid`/`last_value`; they rest on `SymCollapse`/`allPositions_holds` and `gval_of_laws`; `L12led`(c) recorded only the support side | `GlobalTheory.SeeSawLaws.gLaws`, `gsupp1_all`, `gsupp2_all`, `GlobalTheory.SeeSaw.GValAll.gValue_common`, `GlobalTheory.SeeSaw.GValMid.gValue_mid`, `GValMid.one_place`, `GlobalTheory.LevelLast.last_value` (all PROOF-READ); `LocFlat.symCollapse_of_allPositions` (users) | blocker, not repairable here | proof says what is asserted; `L12led`(c) now lists `allPositions_holds` (49), `symCollapse_of_allPositions` (47), `gsupp1_all` (14), `gsupp2_all` (5), `GValMid.one_place` (7, via `gval_of_laws`, 6), `LevelLast.one_place` (4); last-step constant is 1 in the Lean |
| L33 statement and proof | `GlobalTheory.T.true_geometry_row_pair_relation_alt_alt_alt`, `GlobalTheory.Fam.QuadraticExtensionData.Dat`, `QuadraticExtensionData.dat_exists` (PROOF-READ) | -- | none; EXACT with the stronger `rho_j=1` proved; arithmetic redone; local inputs in `L13led`(a) |
| L34, L36: "pinned by a twist-place family" was never defined | `GlobalTheory.QPl.QPin`, `GlobalTheory.QPl.QFam`, `GlobalTheory.QPl.QFam.Pins`, `GlobalTheory.QPl.QAt`, `QAt.Typed`, `QAt.eT` | STATEMENT-READ | new paragraph "Twist-place families" before `L34` (all 13 clauses of `Pins`; `QAt` recorded by role); `L36` points to it |
| L34 proof | `GlobalTheory.T.seeSawIteratedIntegralLawLastSteps_of_localFactorisation`, `seeSawFiniteCells_at_twistPlaces_of_localFactorisation` (src), sizes of all pointers | -- | none; local inputs in `L13led`(c) |
| L35 | `true_geometry_local_data_alt`, `true_geometry_reduction_level_alt` (sig); sizes of all 27 pointers (max 129 for the root, leaves <= 35) | -- | none; SOUND |
| L36 | `quadratic_family_level_identity_alt` (src), `GlobalTheory.RowLevel.main_alt_alt` (kids), `RowLevel.Std.lift_laws`, `Std.tgt_law` (PROOF-READ) | minor | none |
| L37 statement and proof | `nonzero_scalars_roots_of_unity_alt`, `GlobalTheory.Fam.RationalVectorCondition`, `GlobalTheory.Fam.VectorFunctionCondition`, `GlobalTheory.FinPl.CombAt` (STATEMENT-READ); `StepVacForm.main_alt_alt` (kids), `StepSplit.main_alt_alt`, `FamSplit.split_datum_alt` (PROOF-READ) | minor | none; Step 2 recorded in `L15led`(a) |
| L38: `sh(w)` is the last entry `w_N` (`detShift`), not `max(0,-w_N)` | `Formalism.BasicNotions.DomWeight.detShift`, `Formalism.L2.Forms.shiftOf`, `GlobalTheory.SeeSaw.RealD.Is` | WRONG | corrected |
| L38: the matrix action and `sub_y` were transposed | `GlobalTheory.KJInf.mvZ`, `GlobalTheory.KJInf.subY`, `GlobalTheory.KJInf.evalAt`, `GlobalTheory.KJInf.lft`, `GlobalTheory.KJInf.FP`, `PY` | WRONG | `(A,B).P` substitutes `B^T Z A^T`; `sub_y` substitutes `Z^T y^{(a)}`; consistent with `res:P6.S7.R21.L6` |
| L38: `vol` measured `U` itself (measure zero in `U(V)(A)`); `stab` counted `U(V)(F) cap hUh^{-1}` | `GlobalTheory.SeeSaw.volLev`, `GlobalTheory.SeeSaw.stabOrd`, `GlobalTheory.SeeSaw.IsReps` | WRONG | `vol(U)=mu(U(V)(F_inf) U)`; `stab_U(h)=#{gamma: gamma h in h U(V)(F_inf) U}` |
| L38 remaining fields | `GlobalTheory.SeeSaw.ClsPinD`, `RealD`, `RealD.Is`, `ClsK`, `ClsK.Forms/Real/Lev/Core/Kval/Is`, `ClsT`, `ClsT.Is`, `GlobalTheory.KJInf.OntoUni` | STATEMENT-READ | none |
| L39 statement | `GlobalTheory.T.cls_pin_d_of_true_family` | STATEMENT-READ | none (EXACT) |
| L39 proof: (CK2) and (CK5) had no justification; the scale factors rest on a jet formula (43) on no page and in no Ledger | `GlobalTheory.AdForm.clsPinD_of_famCol_of_trueW`, `GlobalTheory.KerLaws.clsKL_is`, `GlobalTheory.AdForm.ClsKLive.kval`, `GlobalTheory.AdForm.JetScales.exists_jetS` (PROOF-READ) | major | pointers added for (CK2), (CK5) and the scale factors; jet formula recorded in `L15led`(b) |
| L41 statement: (iii) carried hypotheses the Lean does not need | `GlobalTheory.T.lastPeriodClasses_give_tailReading`, `GlobalTheory.SeeSaw.Tup.TailRd` | DEVIATION | (iii) states that no coherence/admissibility is needed |
| L41 statement (i), (ii), (iv), (v) | `GlobalTheory.FinPl.RamUnitary`, `GlobalTheory.SeeSaw.Tup.KBack`, `GlobalTheory.SeeSaw.LiftS`, `GlobalTheory.SeeSaw.TDat.cL`, `GlobalTheory.FinPl.LiftExact`, `GlobalTheory.T.splitLiftExactConstant_proof`, `GlobalTheory.T.type_data_local_relation_alt` | STATEMENT-READ | none (`LiftExact` is proved for every point, so (iv) without it is right) |
| L41 proof (i): the identity `FF o FF* = q^n` on ramified families was asserted (pair-operator engine, 58 decls, on no page) | `GlobalTheory.FinPl.RamUnit.ramUnitary_holds`, `GlobalTheory.PairOp.FF_FFStar`, `PairOp.FF_FFStar_ram`, `GlobalTheory.LatPair.FF`, `FFStar`, `cross`, `dia`, `Nm`, `Mram`, `sumOp`, `GlobalTheory.FinPl.RamUnit.sum_pet_FFStar` (PROOF-READ), `GlobalTheory.FinPl.RamBijective` | major, repaired | the character-sum computation written on the page; the adjointness and the cardinality `q^n-1` justified |
| L41 proof (iv): the single-place identity `liftExact` is the essential step and rests on the split-place linear models, on no page | `GlobalTheory.FinPl.liftExact` (PROOF-READ, 47 direct deps), sizes of `linearModel_splitPlace_characterEquivariance` (18), `splitPlace_linearModel_latticeVacuum_base` (11), `splitPlace_baseVacuum_datum_exists_unique` (13), `kernelsCommuteExplicitConstAlt` | blocker, not repairable here | proof says what is asserted; `L15led`(e) added; summary `Ledger` moves `L41` to the open clusters |
| L42 statement: the non-vanishing of `c_K` (part of `Tup.KBack`) was missing from the hypotheses, but the proof cancels `c_K(j)` | `GlobalTheory.T.type_data_unit_shift_relation_alt`, `GlobalTheory.SeeSaw.Tup.KBack`, `GlobalTheory.SeeSaw.ReadS`, `GlobalTheory.SeeSaw.MoveZero.stepC` | WRONG | hypothesis `c_K(t_s)(j) != 0 (j<m)` added |
| L9 proof | `GlobalTheory.GeoExists.exists_geoAll_alt` (PROOF-READ), `GlobalTheory.T.all_true_family_datum_alt` | -- | none; SOUND as assembly |
| L12 proof | `GlobalTheory.SeeSaw.pins_finiteIntegrals` (PROOF-READ), `SeeSawAll.is_withCG`, `kap_ne_zero`, `weilOK_of_tau`, `unrOn_mono` (PROOF-READ) | -- | none; SOUND as assembly |
| L9led: two entry points abbreviated with `\dots` | `GlobalTheory.T.local_component_measure_scalar_alt`, `..._equation_alt` (sql) | minor | full names |

Line ends of `P6_S6_e.tex` kept CRLF. Build `P6_S6_e_ref4`: OK, 101 pages, 0 undefined control sequences, 0 multiply defined labels; every `\cref` resolves in the file or in `label_index.tsv`; every Lean name added exists in the declaration index.

## REFEREE 4 (run 2)

Independent referee no. 2 of 2, 9 Dec 2026. Scope: statements and proofs of `L48`, `L47`, `L46`, `L43`, `L44`, `L45`, `L26`, `L27`, `L28`, `L29`, `L30`, `L32`, `L40` (fourth pass); proofs of `L13`, `L14`, `L15`; the Ledger remarks insofar as they concern these results. Every declaration below was read in this run with `rhq.py sig/src` or `rhx.py kids/deps/users`; patch, check scripts and the file before this run (`P6_S6_e.orig.tex`) are in `paper/tex/build/scratch_referee4_2_P6_S6_e/`.

### Findings and changes

| finding | Lean read | kind | change |
|---|---|---|---|
| L48 statement: EXACT (`PlacedAlt` = placed conditions without `TopPrim`; `IsTranslate'` = translate; `intLoc`, `latLoc` = ring of integers and completion at `v`) | `GlobalTheory.T.level_place_frame_exists_alt`, `GlobalTheory.LineAtG.line_atG_alt`, `GlobalTheory.MiTop.PlacedAlt`, `GlobalTheory.MiTop.PlacedPrimitiveConditions`, `GlobalTheory.MiTop.IsTranslate'`, `GlobalTheory.MiTop.translationElement`, `GlobalTheory.AdelicU.intLoc`, `GlobalTheory.AdelicU.latLoc` | STATEMENT-READ | none |
| L48 proof: Steps 1-4(a),(b) follow the Lean exactly (`exists_unit_multipliers_line_in_movedLattice_split`, `mem_latLoc_line_iff`, `tOf_fix_first_alt`, `LevelLine.single_alt`, `cond_iff`, `small_iff`, `line_moved`, `line_bes`, `sc_mul`, `val_nat`); but Step 4(c) asserts `e_0(B_{0,rS}) = s mu g^{rS} e_R(0)` behind the pointer `LineIdeal.first_vec` (9), whose proof (`FirstVec.first_eq`, 7, 90 lines: equal flag groups and Bessel characters force the change of isotropic basis to have first column `e_0`) is a real argument on no page | `GlobalTheory.LineAtG.line_atG_alt`, `GlobalTheory.LevelLine.line_indep_alt`, `GlobalTheory.LevelLine.single_alt`, `GlobalTheory.LevelLine.line_bes`, `GlobalTheory.LevelLine.line_moved`, `GlobalTheory.LineIdeal.first_vec`, `GlobalTheory.FirstVec.first_eq` (all PROOF-READ) | major | Step 4(c) now says what the comparison is and that it is asserted; `L8led`(c) added |
| L47 statement and proof: EXACT; SOUND (`Places`, `HasConductor`, `IsChar`, `resCard`, valuations, `StdT` unfolded; template facts `T_prime`, `piT_cop`, `piT_norm`, `vT_norm`, `record_facts` used as stated) | `GlobalTheory.T.standardPairs_exist_at_levelPrime`, `GlobalTheory.AdForm.StdEx'`, `GlobalTheory.AdForm.StdT`, `GlobalTheory.FinPl.Places`, `GlobalTheory.LatPair.Pair.HasVal`, `GlobalTheory.AdForm.StdExProof.stdEx'` (PROOF-READ) | -- | none |
| L46 statement: a correctly proved stronger form of `local_component_measure_relation_alt` (only the hypotheses used: (H1) `hIs.x`, (H2) `YRat.Tau`, (H3) `hzeta`, (H4) self-dual `LZ` off `T_u`; `Link` = `tau`, `map`, `norm`); proof SOUND (rank argument, transport with `s=-1` then `s=1`, `line_mat_eq`, block sum) | `GlobalTheory.T.local_component_measure_relation_alt`, `GlobalTheory.CoreLat.exists_selfDual_core_alt` (PROOF-READ), `GlobalTheory.SeeSaw.YRat` fields, `YRat.Tau`, `Link` (IsThetaFam.lean) | -- | none |
| L43 statement: EXACT (`OrbitGlued`; `GluedCore` = `unit`, `sum`, `norm`, `lat`; `latA`/`latV`/`grpAt`/`InK`/`IsLatMoved`; `lastKer`, `(lastPair q L).lat = gluedS q 1 L 0`); proof SOUND | `GlobalTheory.FinPl.OrbitGlued`, `GlobalTheory.FinPl.orbitGlued`, `GlobalTheory.FinPl.zero_col_mem`, `GlobalTheory.FinPl.glued_last_integral`, `GlobalTheory.GluedOrbit.gluedS_zero_eq_lastPair_lat`, `GlobalTheory.T.splitPlaceHermitianFrame_properties` (all PROOF-READ) | minor | none (the parenthetical "that is, a glued core ... (S4)" omits the `unit` clause of `GluedCore`, which (G1) states) |
| L44 statement: EXACT; proof SOUND (both inductions redone) | `GlobalTheory.T.eq_zero_or_exists_inverse_combination_of_separating`, `GlobalTheory.isolate_abstract` (PROOF-READ) | -- | none |
| L45 statement: EXACT; "bi-vacuum at P" was defined in `res:P6.S6.R32.L1` only for the chain spaces | `GlobalTheory.FinPl.BiInv`, `GlobalTheory.FinPl.Places`, `BiOp`, `BiOp.app`, `OpAt`, `CombAt`, `BiVacAt`, `biComb`, `IsLatVac` | STATEMENT-READ | (a): one parenthetical unfolds `BiVacAt` |
| L45 proof: SOUND | `GlobalTheory.FinPl.biInv_main`, `GlobalTheory.FinPl.VacSign.latO_acts_by_signs`, `GlobalTheory.SplitVac.idem_latO`, `GlobalTheory.SelfDualAt.latO_ann_at`, `GlobalTheory.HeisComb.main` (PROOF-READ) | -- | none |
| L26 statement: EXACT (`placed_bessel_pair_relation_alt` for (i), `placed_bessel_pair_identity_alt` for (ii); `PlacedConditions` with `PrimTop`) | `GlobalTheory.T.placed_bessel_pair_relation_alt`, `GlobalTheory.T.placed_bessel_pair_identity_alt`, `GlobalTheory.Fam.pk_z`, `GlobalTheory.MiTop.rJ_z` | STATEMENT-READ | none |
| L26 proof: case (1) by `L48` is correct (`centralRatio_stabLoc_atLevel_alt`); case (3) asserts the common line ideal behind `LineIdeal.common_line_alt` (8), whose proof is `LineIdeal.single_alt` + the descent of the line ideal along the chain `LineIdeal.all_ideal` (12; `last_ideal` 10, `top_line`, `step_down`, `prim_down`) + `first_vec` (9): a real argument at an essential step, recorded nowhere; `all_ideal` and `first_vec` also enter case (2) through `mul_incA_eR_zero_mem_latV_iff_mem_intAt` but were outside the 77 of `L8led`(b) | `GlobalTheory.MiTop.finE_centralRatio_mem_St_alt`, `GlobalTheory.MiTop.centralRatio_stabLoc_atLevel_alt`, `GlobalTheory.MiTop.centralRatio_stab_atT_alt`, `GlobalTheory.MiTop.centralRatio_unit_gen_alt`, `GlobalTheory.LineIdeal.common_line_alt`, `GlobalTheory.LineIdeal.single_alt`, `GlobalTheory.LineIdeal.all_ideal`, `GlobalTheory.LineIdeal.last_ideal`, `GlobalTheory.MiTop.base_moves_vector_z_alt_bis` (kids) | blocker | case (3) now says what is computed and that it is asserted; `L8led`(c) added; summary Ledger updated |
| L27 statement (b): "the standard template ones" undefined; `StdT` includes `L_j = O_E^{rk}` (j<=m) | `GlobalTheory.T.all_true_family_geometry_alt`, `GlobalTheory.T.all_true_family_geometry_column_alt`, `GlobalTheory.AdForm.StdT`, `GlobalTheory.LevPrimeData.data_preT_alt` (PROOF-READ: `hPin.xs` gives the standard lattices) | DEVIATION | defined by `L_j=O_E^{rk X_j}` and `L47`(g); proof of (b) says why `L47` applies |
| L28 statement: EXACT; Step 3 (`L46`) correct | `GlobalTheory.GeoExists.core_data_of_point`, `GlobalTheory.Fam.lattices_frames_basePoints_exist_alt`, `GlobalTheory.Fam.LatShape.exists_shape_integral_in_normal_frames_alt`, `GlobalTheory.SeeSaw.ShapeExProof.shapeEx` (kids) | minor | none (see the report: `L9led` may understate the cone of `L28` by about 180 declarations of small local verifications) |
| L29 statement: EXACT (`VacOfShape`, `VacLaw`; stronger "every P disjoint from P_T" proved on the page from results stated for any P); proof SOUND | `GlobalTheory.SeeSaw.VacOfShape`, `GlobalTheory.SeeSaw.VacLaw`, `GlobalTheory.SeeSaw.VacShape.vacOfShape` (PROOF-READ) | -- | none |
| L30 statement: EXACT (`OffOfShape`, `Tup.UnrOn`, `offP`); proof correct up to the vanishing theorem recorded in `L12led`(b) | `GlobalTheory.SeeSaw.OffOfShape`, `GlobalTheory.SeeSaw.offOfShape_all`, `GlobalTheory.FinPl.suppSecond_holds` (kids) | -- | none |
| L32 statement: EXACT (`TOfShape`: `WeilOK`, `UnrOn`, `UnrK`, `cT` formula); proof an outline: besides the three entry points of `L12led`(d), the local inputs `vacuumChangeAtSplitPlaces_proof` (13), `doubleStepSmallPairsValueAllGluedSplitPlaces_proof` (15), `lastKernelDatum_in_lastLineFrame_at_levelPrime` (8), `lastSeeSaw_combinations_operatorDatum` (19), `smallPairPairingAllGluedPlaces_proof` (13), `epsilonFourierProduct_bijective_gluedPlaces` (5), `seesawLastStage_chars_unramified_at_levelPrime` (30), `gluedPlaceSourceConstant_proof` (9), `ExtZero.extFun_tensRow` (6), `extFun_tensCol_sum` (5) were cited by pointer as if routine | `GlobalTheory.SeeSaw.TOfShape`, `GlobalTheory.LevPrimeAll.lawLevelPrime_all`, `GlobalTheory.LevPrimeAll.exists_choice`, `GlobalTheory.LevPrimeMid.lawLevelPrime_double`, `GlobalTheory.FinPl.TLastAll.main` (kids) | major | Case 2 status sentence added; `L12led`(d) lists all of them with sizes; summary Ledger updated |
| L40 statement: EXACT; the new averaging argument of (KerX) matches `KJAvg.avg_span` and the hypothesis of `res:P6.S7.R21.L6`; (PerX) rests on `L15led`(c) | `GlobalTheory.T.seeSawKernelLiftCombination_of_definiteClassData`, `..._LastPeriodFactorization_of_classData`, `..._scalarForms_continuous_automorphic_central` (sig), `GlobalTheory.KJAvg.avg_span` (PROOF-READ) | -- | none |
| L13 proof: assembly faithful to `Fam.colSide_alt`; open items in `L13led`, whose 21 entry points were abbreviated with `\dots` | names verified in the declaration index | minor | `L13led`: all `\dots` replaced by the full names |
| L14 proof: SOUND (`placedP_of_allTrue`, `prim_std`, `lattice_eq_base_off_twist_alt`; local data via `L35`) | `GlobalTheory.FamPlaced.placedP_of_allTrue` (PROOF-READ) | -- | none |
| L15 proof: assembly correct; ratio computation of Step 7(d) redone | `GlobalTheory.Fam.lawsLinks_of_geo_rows_cols_alt` (via the printed lemmas) | -- | none |

Build `build_section.py ... --name P6_S6_e_ref4`: OK, 103 pages, 0 undefined control sequences, 0 multiply defined labels; every `\cref` target is in the file or in `label_index.tsv`; every Lean name printed in the 16 results and in the Ledger remarks exists in the declaration index; CRLF kept; ASCII only.
