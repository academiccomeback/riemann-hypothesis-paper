# Evidence Report for Chunk `P9_S7_c` (`P9.S7.R13`)

**Output TeX file:** `E:/Riemann Hypothesis/paper/tex/sections/P9_S7_c.tex`  
**Compiled PDF:** `E:/Riemann Hypothesis/paper/tex/build/P9_S7_c/main.pdf`  
**Compiled page count:** 24 pages (`0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes $> 10\text{pt}$, `max 7pt`; the `19` undefined references are solely to the seven external targets `res:P9.S1.R01`, `res:P9.S1.R03`, `res:P9.S1.R16`, `res:P9.S6.R01.D1`, `res:P9.S6.R01.D3`, `res:A.9.7`, and `res:A.9.11`).

---

## 1. Units and Split Structure

This chunk covers the single blueprint unit `P9.S7.R13` (*Hodge and Hodge–Tate structures at a good prime*, `[Origin F | Mode prove | Evidence SR | Ready C | Split REQUIRED]`), split into nine numbered helper lemmas and the main theorem:

- `P9.S7.R13.L1` — Cutting by an effective divisor (`GlobalTheory.T.cut_effective_divisor`)
- `P9.S7.R13.L2` — Flag-model independence and Chern classes on a flag pair (`GlobalTheory.T.flag_model_value_independent`, `GlobalTheory.T.flag_independence`, `GlobalTheory.T.flag_model_root_independent`, `GlobalTheory.T.chern_class_on_flag_pair`)
- `P9.S7.R13.L3` — Intersection identity for sandwiched Hodge–Lie bundles (`GlobalTheory.T.hodge_lie_bundle_intersection`, `GlobalTheory.T.dvr_bundle_statement_d`, `GlobalTheory.T.chart_bundle_extension_intersection`)
- `P9.S7.R13.L4` — Normal chart lifting and graded annihilator bounds (`GlobalTheory.T.lattice_facts_of_normal_holds`, `GlobalTheory.T.hodge_annihilator_lattice_holds`, `GlobalTheory.T.hodge_image_lattice`, `GlobalTheory.T.hodge_divisor_ideal_lattice`, `GlobalTheory.T.injective_mod_p_lattice_character_bound`)
- `P9.S7.R13.L5` — Birational descent and $\operatorname{ck}$-relations for a lattice family (`GlobalTheory.T.arithmetic_relations_statement_holds`, `GlobalTheory.CompanionTheory.Ar.Num.RelationsStatement`, `GlobalTheory.T.lattice_family_ckRelations`, `GlobalTheory.T.model_over_mod_p_lattice_eigen_split`, `GlobalTheory.T.model_over_mod_p_lattice_character`, `GlobalTheory.T.model_over_mod_p_lattice_permuted`, `GlobalTheory.T.uniformizer_model_perm_module_lattice`, `GlobalTheory.T.model_over_prime_perm_module_lattice`)
- `P9.S7.R13.L6` — Orbit recursion and signature splitting (`GlobalTheory.T.local_comparison_of_orbits_holds`, `GlobalTheory.T.flag_m3_from_local`)
- `P9.S7.R13.L7` — Flag comparison for tight Hopf orders and direct factors (`GlobalTheory.T.flag_comparison_theorem`, `GlobalTheory.T.abelian_factor_tight_field_action`, `GlobalTheory.T.quotient_zarhin_hodge_tate_subquotient`)
- `P9.S7.R13.L8` — Test-point verification on ordinary charts at a good prime (`GlobalTheory.T.ordinary_curve_hodge_prime`, `GlobalTheory.CompanionTheory.Relay.ordinary_curve_model_relay`)
- `P9.S7.R13.L9` — Existence of a positive chart family of Lie lattices (`GlobalTheory.T.family_pos_of_hodge_tate_inputs`, `GlobalTheory.CompanionTheory.Ar.Num.FamilyExistsPos`)
- `P9.S7.R13` — Hodge and Hodge–Tate structures at a good prime (`GlobalTheory.T.model_on_hodge_from_family`, `GlobalTheory.CompanionTheory.Ar.HodgeLatticeFlagBound`, `GlobalTheory.CompanionTheory.Ar.Num.FlagChernComparison`, `GlobalTheory.CompanionTheory.Ar.Num.HodgeModel.model_on_hodge_of_family_pos`)

All twelve `lean_roots` of `P9.S7.R13` in `results_part9.jsonl` appear in the `\Lean{...}` lines of `P9_S7_c.tex`.

---

## 2. Lean Declarations Read

### PROOF-READ (both statement and full proof body read directly from Lean source)

- `GlobalTheory.T.model_on_hodge_from_family` & `GlobalTheory.CompanionTheory.Ar.Num.HodgeModel.model_on_hodge_of_family_pos` (`ModelOnHodgeFromFamilyStatement.lean`, `ModelOnHodgeFromFamily.lean`)
- `GlobalTheory.CompanionTheory.Ar.Num.model_descends_from_dvr_ext` (`ModelDescentIntegralClosure.lean`)
- `GlobalTheory.T.family_pos_of_hodge_tate_inputs` & `GlobalTheory.CompanionTheory.Ar.Num.FamEx.familyExistsPos_holds` (`FamilyPosOfHodgeTateInputsStatement.lean`, `FamilyPosOfHodgeTateInputs.lean`)
- `GlobalTheory.CompanionTheory.Ar.Num.FamEx.Orbit.orbit_abstract`, `exists_point`, `sub_one_pow_eq` (`ArithVarietyHodgePrimeBound.lean`)
- `GlobalTheory.T.ordinary_curve_hodge_prime` & `GlobalTheory.CompanionTheory.Ar.Num.FamEx.TestPt.testFacts` (`OrdinaryCurveHodgePrimeStatement.lean`, `OrdinaryCurveHodgePrime.lean`)
- `GlobalTheory.CompanionTheory.Relay.ordinary_curve_model_relay` & `PositivityTheory.Xgn.test_group_point_exists` (`OrdinaryCurveModelRelay.lean`, `TestGroupPointExists.lean`)
- `PositivityTheory.Xgn.TestGroupPoint.typed` (`Typed.lean`)
- `GlobalTheory.CompanionTheory.Ar.Num.pt_af_type_main` (`PtAfTypeMain.lean`)
- `GlobalTheory.CompanionTheory.Ar.Num.flagStatement_holds` / `GlobalTheory.CompanionTheory.Ar.GR.flagStatement_holds` (`FlagComparisonTheorem.lean:146-319`)
- `GlobalTheory.CompanionTheory.Ar.GR.flagConcl_directFactor_of_subquotient` (`AbelianFactorTightFieldAction.lean:24-35`)
- `GlobalTheory.CompanionTheory.Ar.GR.subquotientStatement_of_quotient_zarhin_hodgeTate` (`QuotientZarhinHodgeTateSubquotient.lean:25-43`)
- `GlobalTheory.T.local_comparison_of_orbits_holds` & `GlobalTheory.CompanionTheory.Ar.Num.local_comparison_of_orbits` (`LocalComparisonOfOrbitsHoldsStatement.lean`, `LocalComparisonOfOrbitsHolds.lean`)
- `GlobalTheory.T.flag_m3_from_local` & `GlobalTheory.CompanionTheory.Ar.Num.flag_m3_of_local_m3` (`FlagM3FromLocalStatement.lean`, `FlagM3FromLocal.lean`)
- `GlobalTheory.T.arithmetic_relations_statement_holds` & `TopRel.relations` (`ArithmeticRelationsStatementHoldsStatement.lean`, `ArithmeticRelationsStatementHolds.lean`)
- `GlobalTheory.T.lattice_family_ckRelations` & `CkTop.ckRelations_of_model`, `descend`, `stage1–stage5` (`DescentRelationsFromModelsStatement.lean`, `DescentRelationsFromModels.lean`)
- `GlobalTheory.T.model_over_mod_p_lattice_eigen_split` & `GoodModel.relations` (`ModelOverModPLatticeEigenSplitStatement.lean`, `ModelOverModPLatticeEigenSplit.lean`)
- `GlobalTheory.T.model_over_mod_p_lattice_character` & `RelH.relH_main` (`ModelOverModPLatticeCharacterStatement.lean`, `ModelOverModPLatticeCharacter.lean`)
- `GlobalTheory.T.model_over_mod_p_lattice_permuted` & `RelK.main` (`ModelOverModPLatticePermutedStatement.lean`, `ModelOverModPLatticePermuted.lean`)
- `GlobalTheory.T.uniformizer_model_perm_module_lattice` & `CkRelations.main`, `CkRelations.key` (`UniformizerModelPermModuleLatticeStatement.lean`, `UniformizerModelPermModuleLattice.lean`)
- `GlobalTheory.T.lattice_facts_of_normal_holds` (`LatticeFactsOfNormalHoldsStatement.lean`, `LatticeFactsOfNormalHolds.lean`)
- `GlobalTheory.T.hodge_annihilator_lattice_holds` (`HodgeAnnihilatorLatticeHoldsStatement.lean`, `HodgeAnnihilatorLatticeHolds.lean`)
- `GlobalTheory.T.hodge_image_lattice` (`HodgeImageLatticeStatement.lean`, `HodgeImageLattice.lean`)
- `GlobalTheory.T.hodge_divisor_ideal_lattice` (`HodgeDivisorIdealLatticeStatement.lean`, `HodgeDivisorIdealLattice.lean`)
- `GlobalTheory.T.injective_mod_p_lattice_character_bound` & `RelSeq.relSeq` (`InjectiveModPLatticeCharacterBoundStatement.lean`, `InjectiveModPLatticeCharacterBound.lean`)
- `GlobalTheory.T.hodge_lie_bundle_intersection` & `HodgeTate.main` (`HodgeLieBundleIntersectionStatement.lean`, `HodgeLieBundleIntersection.lean`)
- `GlobalTheory.T.dvr_bundle_statement_d` & `Constants.main` (`DvrBundleStatementDStatement.lean`, `DvrBundleStatementD.lean`)
- `GlobalTheory.T.chart_bundle_extension_intersection` & `QuotAdd.main` (`ChartBundleExtensionIntersectionStatement.lean`, `ChartBundleExtensionIntersection.lean`)
- `GlobalTheory.T.chern_class_on_flag_pair` & `ChernClassOnFlagPair.proof` (`ChernClassOnFlagPairStatement.lean`, `PTwinCkOnFlagPair.lean`)
- `GlobalTheory.T.flag_model_value_independent` & `FlagModelValue.main`, `FlagModelValueIndependence.proof`, `FlagModelCommonModel.proof` (`FlagModelValueIndependentStatement.lean`, `FlagModelValueIndependent.lean`, `PTwinFlagModelValueIndep.lean`, `PTwinFlagModelCommonModel.lean`)
- `GlobalTheory.T.flag_model_root_independent` & `RootIndep.main`, `FlagModelRootIndependence.proof` (`FlagModelRootIndependentStatement.lean`, `FlagModelRootIndependent.lean`, `PTwinFlagModelRootIndep.lean`)
- `GroundTheory.Heights₂.Heights.NumbersDVR.PairNumberExpansionIndependence.proof` (`PPairNumberExpansionIndependence.lean`)
- `GlobalTheory.T.cut_effective_divisor` & `CutClosed.main`, `BlowUpVerticalFibre.proof`, `BlowUpFibreDegree.proof`, `BlowUpDivisorPush.proof`, `HorizontalComponentModel.proof`, `sup_span_C_ne_top_of_multiHomog` (`CutEffectiveDivisorStatement.lean`, `CutEffectiveDivisor.lean`, `PBlowUpVerticalFibre.lean`, `PBlowUpFibreDegree.lean`, `PBlowUpDivisorPush.lean`, `PHorizontalComponentModel.lean`)

### STATEMENT-READ (definitions and signatures read directly from Lean source or `rhq.py sig`)

- Core definitions: `HodgeLatticeFlagBound`, `HodgeCpt.Flag.TwoLevels`, `IsLatFlagPair`, `IsFrobLabels`, `overPrime`, `AtPlacesOver`, `LocPair`, `cycList`, `cycNum`, `LocPair.ck`, `laNum`, `Relations`, `LabelChernComparison`, `BundleChernComparison`, `FlagChernComparison`, `FamilyExistsPos`, `RelationsStatement`, `NormalCharts`, `IsLatticeFamily`, `HasBundles`, `CkRelations`, `IsQuotHom`, `QuotEquiv`, `QuotExact`, `IsScaled`, `IsLine`, `SameGeneric`, `SameGenericFibre`, `LatLE`, `ChartBundle`, `LieLatticeData`, `CharData`, `Base`, `Good₁`, `Good₂`, `TestFacts`, `Facts`, `IsTestPt`, `IsPreFamily`, `IsFamilyOf`, `MRing`, `IsMultiHomog`, `IsMultiProjPrime`, `divCycle`, `ratDiv`, `cycEval`, `intNum`, `vNum`, `gNum`, `IsModelOver`, `IsVerticalDivisor`, `segreVec`, `IsFlagFrame`, `IsPairExpansion`, `pairNum`, `IsFlagPair`, `CutByEffectiveDivisor.Statement`, `FlagModelValueIndependence.Statement`, `FlagIndependence.Statement`, `FlagModelRootIndependence.Statement`, `ChernClassOnFlagPair.Statement`, `Bd.Statement`, `FlagModel.value`, `ck`, `rootNum`, `fnField`, `FarguesHodgeTate`, `QuotientByFiniteFlatStatement`, `ZarhinStatement`, `HodgeTateDatumStatement`, `OrdinaryCurveStatement`, `SubquotientStatement`, `FlagStatement`, `FlagConcl`, `IsTight`, `IsAbFactor`, `IsFund`, `FStable`, `AFQuot`, `afFun`, `linFun`, `invFun`, `GenAF`, `OmType`, `stepOrder`, `stepOrderRes`, `idealX`, `idealD`, `flagSub`, `HTFree`, `SeqHyp`, `DualSeq`, `labelPair`, `omPair`, `dualRev`.
- `rhq.py sig` checked for every theorem cited via `\LeanRef{...}` or in `Ledger` remarks (134 unique Lean names verified).

---

## 3. Sketch vs. Lean Disagreements

1. **Variable conventions (`D.p, D.q` vs `p`):** `results_part9.jsonl` sketches PEL signatures as $(p,q)$ while simultaneously using $p$ for the good prime. In Lean, the unitary datum has signature `(D.p, D.q)` and the good prime is `p`. Following Blueprint Convention C.1 (fixed letters), the printed LaTeX denotes the signature by $(s^+,s^-)$ with total rank $\mathsf N:=s^++s^-$ and reserves $p$ exclusively for the prime. Likewise, no bare C.1 forbidden letters (`x, \varepsilon, b, a, m, k, t, n, f, r, o, q, d, u, u_0, j`) are reused in math.
2. **External inputs & `FamilyExistsPos -> HodgeLatticeFlagBound`:** `results_part9.jsonl` lists only `deps: ["P9.S1.R01", "P9.S1.R03", "P9.S6.R01", "A.9.11"]`, whereas `family_pos_of_hodge_tate_inputs` explicitly assumes five foundational/abelian-scheme inputs (`FarguesHodgeTate` \cref{res:A.9.11}, `QuotientByFiniteFlatStatement` and `ZarhinStatement` \cref{res:A.9.7}, `HodgeTateDatumStatement`, and `OrdinaryCurveStatement`). \cref{res:P9.S7.R13} states these inputs cleanly and cites \cref{res:P9.S7.R13.L9} to discharge `FamilyExistsPos`. Notice also that `TrivFlagOnHodge` (`TrivFlagAt`) is not part of `HodgeLatticeFlagBound`.
3. **Degenerate signature `s^+ + s^- = 0`:** `HodgeLatticeFlagBound` does not assume `0 < D.p + D.q` explicitly; `model_on_hodge_of_family_pos` dispatches the `D.p + D.q = 0` case separately (Case 1 of \cref{res:P9.S7.R13}).
4. **Dualisation (`dotDual`, `dualRev`) on `\Lambda^{\mathrm{om}}` and `omPair`:** In `IsFamilyOf` and `flag_pair_chart_bundle_compat`, the `\Lambda^{\mathrm{om}}` and `\Lambda^{\mathrm{om},\mathrm{HT}}` components are `dotDual` of the coordinate lattices of `\mathrm{dR}` and `\mathrm{HT}_p` on the swapped sheet `s^\star`, paired with `omPair s := dualRev (labelPair s.swap)` rather than un-dualised bundles.

---

## 4. Extra Dependencies

Beyond `deps: ["P9.S1.R01", "P9.S1.R03", "P9.S6.R01", "A.9.11"]` listed in `results_part9.jsonl`, `P9_S7_c.tex` cites:
- `\cref{res:P9.S1.R16}` (multiprojective intersection numbers over a field and projection formula over $\kappa_O$, in \cref{res:P9.S7.R13.L1} and introductory DVR formalism);
- `\cref{res:A.9.7}` (abelian schemes, Zarhin's isogeny/semisimplicity theorem, quotients by finite flat subgroup schemes, alongside \cref{res:A.9.11} and the Hodge--Tate datum / ordinary-curve inputs in \cref{res:P9.S7.R13.L7,res:P9.S7.R13.L8,res:P9.S7.R13.L9,res:P9.S7.R13}).

---

## 5. STATEMENT PASS (Unfolding of `Ready C` Predicates and Structures)

All bundled Lean predicates (`IsModelOver`, `IsVerticalDivisor`, `ChartBundle`, `SameGeneric`, `SameGenericFibre`, `QuotExact`, `QuotEquiv`, `IsFlagFrame`, `IsFlagPair`, `LieLatticeData`, `Base`, `Good₁`, `Good₂`, `Facts`, `TestFacts`, `IsPreFamily`, `IsFamilyOf`, `IsTight`, `FStable`, `GenAF`, `IsFund`, `FlagConcl`, `SubquotientStatement`, `IsOrbit`, `IsSec`, `SeqHyp`, `DualSeq`, `TwoLevels`, `HTFree`, `IsFrobLabels`, `AtPlacesOver`, `FlagChernComparison`) are unfolded in mathematical terms without Lean identifiers or dot syntax.

---

## 6. DELEGATED TO THE FORMALIZATION

Every inline `\LeanRef{...}` pointer outside `remark[Ledger]` cites a declaration verified via `rhq.py sig` or direct source read to be routine algebraic bookkeeping, scaling, permutation invariance, linearity, or definitional unpacking:

1. `GroundTheory.Heights₂.Heights.NumbersDVR.sup_span_C_ne_top_of_multiHomog` — `PROOF-READ` (`PHorizontalComponentModel.lean:16-37`, `dom=1`) — degree-$0$ extraction showing $W+(\varpi)\ne(1)$ when $W\cap O=(0)$.
2. `GroundTheory.Heights₂.Heights.NumbersDVR.HorizontalComponentModel.proof` — `PROOF-READ` (`PHorizontalComponentModel.lean:114-141`, `dom=3`) — height/dimension drop by $1$ in the regular catenary ring $O[\mathbf X]$.
3. `GlobalTheory.T.projection_formula_degree` — `STATEMENT-READ` (`rhq.py sig`, `dom=1`) — projective projection formula over $\kappa_O$.
4. `GroundTheory.Heights₂.Heights.NumbersDVR.FlagModelCommonModel.proof` — `PROOF-READ` (`PTwinFlagModelCommonModel.lean:14-29`, `dom=1`) — bundling join coordinates of two flag models into one common model.
5. `GroundTheory.Heights₂.Heights.NumbersDVR.PairNumberExpansionIndependence.proof` — `PROOF-READ` (`PPairNumberExpansionIndependence.lean:53-122`, `dom=13`) — Koszul relation vanishing for two pair expansions of a fixed homogeneous polynomial.
6. `GlobalTheory.T.flag_model_root_independent` — `PROOF-READ` (`FlagModelRootIndependentStatement.lean`, `PTwinFlagModelRootIndep.lean:232-255`, `dom=14`) — dummy degree-$0$ coordinate trick reducing `rootNum` independence to `flag_model_value_independent`.
7. `GroundTheory.Heights₂.Heights.NumbersDVR.ChernClassOnFlagPair.proof` — `PROOF-READ` (`PTwinCkOnFlagPair.lean:74-183`, `dom=2`) — unpacking `FlagModel.value`, `pairNum`, `rootNum`, and `psumExpansion` via an auxiliary point coordinate.
8. `GlobalTheory.T.scalar_quotient_statement` — `STATEMENT-READ` (`rhq.py sig`, `dom=14`) — $\varpi^{\mathsf a}$ scalar-quotient scaling of intersection numbers.
9. `GlobalTheory.T.chart_bundle_extension_comparison` — `STATEMENT-READ` (`rhq.py sig`, `dom=2`) — extracting an intermediate bundle $\mathcal E'\subseteq\mathcal E''\subseteq\mathcal E$ from `QuotExact`.
10. `GlobalTheory.T.chart_bundle_intersection_symmetry` — `STATEMENT-READ` (`rhq.py sig`, `dom=41`) — equality of $\operatorname{ck}$ across a chart-bundle quotient isomorphism `QuotEquiv`.
11. `GlobalTheory.T.dvr_bundle_statement_a` — `STATEMENT-READ` (`rhq.py sig`, `dom=40`) — cocycle additivity and antisymmetry of $\operatorname{ck}$ for three generically equal bundles.
12. `GlobalTheory.T.same_generic_linear_equiv` — `STATEMENT-READ` (`rhq.py sig`, `dom=5`) — transport of $\operatorname{ck}$ and $\operatorname{rt}$ across an $\Omega$-linear equivalence.
13. `GlobalTheory.T.locally_free_test_point_membership` — `STATEMENT-READ` (`rhq.py sig`, `dom=1`) — height-$1$ valuation criterion for membership in a locally free module over a Noetherian normal domain.
14. `GlobalTheory.T.lattice_good_base_change` — `STATEMENT-READ` (`rhq.py sig`, `dom=1`) — transport of `Base` and `Good₁` along a test-point inclusion $R\hookrightarrow R_C$.
15. `GlobalTheory.T.lattice_family_injective_model` — `STATEMENT-READ` (`rhq.py sig`, `dom=19`) — preservation of `IsLatticeFamily`, `Good₁`, `Good₂`, `IsLine`, and `HasBundles` under a coordinate join.
16. `GlobalTheory.T.model_over_prime_perm_module_lattice` — `STATEMENT-READ` (`rhq.py sig`, `dom=3`) — downward descent of `CkRelations` across a birational join.
17. `GlobalTheory.T.model_refinement_exists` — `STATEMENT-READ` (`rhq.py sig`, `dom=10`) — existence of a birational join with integrally closed chart rings `NormalCharts`.
18. `GlobalTheory.T.dual_lattice_coordinate_generator` — `STATEMENT-READ` (`rhq.py sig`, `dom=6`) — inverse diagonal coordinate generators for $\operatorname{dotDual} R L$.
19. `GlobalTheory.T.ck_eq_sum_ck_line_summands` — `STATEMENT-READ` (`rhq.py sig`, `dom=6`) — splitting upper-triangular flag-pair $\operatorname{ck}$ into rank-$1$ line summands.
20. `GlobalTheory.T.line_bundle_chart_generic_comparison` — `STATEMENT-READ` (`rhq.py sig`, `dom=23`) — homogeneity exponent $\mathsf m^{\mathsf k}$ scaling of $\operatorname{ck}$ on rank-$1$ line bundles.
21. `GlobalTheory.T.dual_bundle_intersection` — `STATEMENT-READ` (`rhq.py sig`, `dom=19`) — sign $(-1)^{\mathsf j}$ relating $\operatorname{rt}$ of dual chart bundles.
22. `GlobalTheory.T.uniformizer_model_perm_module_lattice` — `PROOF-READ` (`UniformizerModelPermModuleLattice.lean:1-101`, `dom=11`) — encoding a list $Q$ via the all-ones monomial `allOne` to convert `CkRelations` to `Relations`.
23. `GlobalTheory.T.local_pair_split_sum` — `STATEMENT-READ` (`rhq.py sig`, `dom=6`) — splitting `LocPair.ck` across a block sum `j + j'`.
24. `GlobalTheory.T.divisor_cycle_substitution` — `STATEMENT-READ` (`rhq.py sig`, `dom=11`) — linear substitution of classes inside `cycNum`.
25. `GlobalTheory.T.cycle_number_rename` — `STATEMENT-READ` (`rhq.py sig`, `dom=5`) — variable renaming inside `cycNum`.
26. `GlobalTheory.T.cycle_number_linear` — `STATEMENT-READ` (`rhq.py sig`, `dom=3`) — $\R$-multilinearity of `cycNum`.
27. `GlobalTheory.T.teichmuller_character_order_generates` — `STATEMENT-READ` (`rhq.py sig`, `dom=1`) — multiplicative order $p^{\mathsf f_0}-1$, Frobenius conjugates, and unit differences of a fundamental character.
28. `GlobalTheory.T.product_inequalities_force_equality` — `STATEMENT-READ` (`rhq.py sig`, `dom=4`) — real-number inequality forcing equality in product identities.
29. `GlobalTheory.T.hopf_order_retract_restriction` — `STATEMENT-READ` (`rhq.py sig`, `dom=2`) — restriction of a Hopf order along a direct-factor group retract.
30. `GlobalTheory.T.hopf_order_retract_elementary` — `STATEMENT-READ` (`rhq.py sig`, `dom=2`) — preservation of `IsTight` under elementary-$p$ retract restriction.
31. `GlobalTheory.T.lattice_base_change_larger_ring_holds` — `STATEMENT-READ` (`rhq.py sig`, `dom=2`) — transport of `CharData` and `Base` to a test point $R_c\hookrightarrow R_C$.
32. `PositivityTheory.Xgn.TestGroupPoint.typed` — `PROOF-READ` (`Typed.lean:11-224`, `dom=1`) — Jacobson-radical Nakayama lifting and dual valuation bounds identifying `imH` and `kerH`.
33. `GlobalTheory.T.hodge_kernel_image_lattice` — `STATEMENT-READ` (`rhq.py sig`, `dom=7`) — assembling `imH` and `kerH` equalities from exact chart maps.
34. `GlobalTheory.T.arith_variety_coord_ideal` — `STATEMENT-READ` (`rhq.py sig`, `dom=7`) — Dedekind domain / integrally closed localisation / `fnField = ⊤` for the integral closure of $\Z$ in $\Omega$.
35. `GlobalTheory.T.localization_model_over_place` — `STATEMENT-READ` (`rhq.py sig`, `dom=13`) — transferring `IsModelOver` and verticality off $S$ to $P_O(y)$.
36. `GlobalTheory.T.flag_basis_lin_indep_span` — `STATEMENT-READ` (`rhq.py sig`, `dom=3`) — projecting linear independence and span from `Fl.b`.
37. `GlobalTheory.T.exists_dvr_extension_field` — `STATEMENT-READ` (`rhq.py sig`, `dom=4`) — adjunction of a primitive $M_{\mathrm{cyc}}$-th root of unity and DVR extension $O'/O$.
38. `GlobalTheory.T.model_over_dvr_extension` — `STATEMENT-READ` (`rhq.py sig`, `dom=15`) — lifting `IsModelOver` from $O$ to $O'$.
39. `GlobalTheory.T.function_field_dvr_extension` — `STATEMENT-READ` (`rhq.py sig`, `dom=2`) — preserving `fnField = ⊤` under primitive-root adjunction.
40. `GlobalTheory.T.model_descent_generic_fibre` — `STATEMENT-READ` (`rhq.py sig`, `dom=21`) — upgrading `IsPreFamily` over $O$ to `IsLatticeFamily` over $O'$ via Teichmüller lifts.
41. `GlobalTheory.T.hodge_flag_outside_prime_fibres` — `STATEMENT-READ` (`rhq.py sig`, `dom=2`) — equality $\mathrm{HT}_p = \Lambda^{\mathrm{dR}}$ away from all prime fibres.
42. `GlobalTheory.T.hodge_flag_cm_type_degree` — `STATEMENT-READ` (`rhq.py sig`, `dom=16`) — constructing `IsLatFlagPair` on $(\Lambda^{\mathrm{dR}}, \mathrm{HT}_p, \mathrm{Fl}.b, \operatorname{labelPair})$ from `TwoLevels`.
43. `GlobalTheory.T.model_descent_valuation_fibre` — `STATEMENT-READ` (`rhq.py sig`, `dom=22`) — base-changing `IsFlagPair` from $O$ to $O'$.
44. `GlobalTheory.T.local_number_permutation_invariant` — `STATEMENT-READ` (`rhq.py sig`, `dom=5`) — permutation invariance of `laNum` under `Fin.revPerm`.
45. `GlobalTheory.T.model_over_ramified_extension` — `STATEMENT-READ` (`rhq.py sig`, `dom=28`) — scaling of special-fibre cycle evaluation by ramification multiplicity $\mathsf e\ge 1$.
46. `GlobalTheory.T.model_descent_integral_closure` — `PROOF-READ` (`ModelDescentIntegralClosure.lean:184-229`, `dom=43`) — cancellation of $\mathsf e>0$ to descend `FlagChernComparison` from $O'$ to $O$.

---

## 7. Ledger (Non-Reconstructed Sub-Cones)

Seven remarks titled `Ledger` appear in `P9_S7_c.tex` for substantive internal sub-cones cited at their specification boundaries:

1. **`rem:P9.S7.R13.L1.ledger` (`P9.S7.R13.L1`):** Disjoint-support base case (`GroundTheory.Heights₂.Heights.AutoClose.NumbersDVR_C3NoCommon`), blow-up strict transform and excess-drop induction (`ReesAlgebraDim.full`, `BlowUpStrictTransform.proof`, `AutoClose.NumbersDVR_C3BlowUpExcessDrop`), semilocal blow-up fibre degree formula (`GlobalTheory.T.blow_up_fibre_semilocal`, `FiniteBirationalLength.full`, `BlowUpFibreDegree.proof`), and horizontal blow-up correspondence (`BlowUpModel.full`, `BlowUpVerticalFibre.proof`, `BlowUpDivisorPush.proof`, `AutoClose.NumbersDVR_BlowUpHorizontalCorresp`).
2. **`rem:P9.S7.R13.L2.ledger` (`P9.S7.R13.L2`):** Single-model flag-pair value invariance (`GlobalTheory.T.flag_plain_value_independent`, `GlobalTheory.T.flag_further_term_independent_statement`) and Segre flag-closure geometric cutting (`GlobalTheory.T.pair_number_pullback`, `GlobalTheory.T.exists_heckeCorrespondence_on_integral_shimuraModel`, `GroundTheory.Heights₂.Heights.NumbersDVR.SegreFlagClosureCut.Statement`).
3. **`rem:P9.S7.R13.L5.ledger` (`P9.S7.R13.L5`):** Geometric birational refinement Stages 1, 2, 3 (`GlobalTheory.T.lattice_family_model_facts`, `GlobalTheory.T.lattice_family_model_comparison`, `GlobalTheory.T.lattice_family_model_chern`) and the pullback descent lemma (`GlobalTheory.T.model_over_prime_perm_module_lattice` alongside `CkTop.stage1–stage4`).
4. **`rem:P9.S7.R13.L7.ledger` (`P9.S7.R13.L7`):** Internal rank-$1$ and $\F$-stable Hopf-order lemmas (`stable_hopf_order_subgroup_translation`, `character_ideal_principal_eigen`, `fundamental_ideal_frobenius_product`, `fundamental_ideal_frobenius_valuation`, `stable_hopf_order_fundamental_lengths`, `stable_hopf_order_fundamental_ideal`, `non_fundamental_eigen_le_square_augmentation`, `stable_hopf_order_basis_lengths`, `stable_hopf_order_subgroup_generation`, `stable_hopf_order_basis_ideals`, `stable_hopf_order_basis_colength`) and `GlobalTheory.T.abelian_scheme_torsion_augmentation`.
5. **`rem:P9.S7.R13.L8.ledger` (`P9.S7.R13.L8`):** Abelian-scheme test-point constructions (`PositivityTheory.Xgn.test_group_point_exists`, `test_order_sections`, `TestGroupPoint.point_data`, `pt_af_type_main`), relay lemmas (`arith_variety_prime_global_relay`, `arith_variety_model_hodge_relay`, `arith_variety_prime_hodge_total`), annihilator/$\Theta$ estimates (`arith_variety_model_prime_total`, `arith_variety_prime_hodge_estimate`, `chartD_th_sqIdeal_mem_and_smul_mem_and_eig_mem_sqIdeal`), and the three inductive step proofs (`PtDx.main`, `stepGraph_snd_eq_kk`, `PtInj.kernel_stepGraph`).
6. **`rem:P9.S7.R13.L9.ledger` (`P9.S7.R13.L9`):** Transfer of Fargues's comparison to chart coordinate lattices (`arith_variety_model_prime_bound`) and geometric chart-package / base-condition constructions (`arith_variety_hodge_prime_bound`, `arith_variety_hodge_prime_degree`, `arith_variety_hodge_prime_height`, `arith_variety_model_prime_degree`, `arith_variety_hodge_prime_count`, `arith_variety_hodge_prime_total`, `arith_variety_model_prime_height`).
7. **`rem:P9.S7.R13.ledger` (`P9.S7.R13`):** Chart-bundle realisation (`GlobalTheory.T.arith_variety_dedekind_constants`) and dualised flag-pair compatibility (`GlobalTheory.T.flag_pair_chart_bundle_compat`).

---

## REVIEW RESPONSES

All defects identified in `E:/Riemann Hypothesis/paper/tex/reviews/P9_S7_c.review.md` have been resolved in place:

1. **Introductory Formalism & Global Style (Major):**
   - Fixed `ChartBundle` to require local freeness and power-of-ratio overlap $(s_c/s_{c'})^{\mathsf m} v \in \mathcal B_{c'}$ (`Bundle.lean:14-27`), distinguished `SameGeneric` vs `SameGenericFibre`, properly introduced polynomial/divisor-list arguments $(L,Q)$ and arbitrary $c_0 \in O\setminus\{0\}$ in $\operatorname{ck}, \operatorname{rt}$, and corrected the homogeneity condition in $\operatorname{cycNum}_Z(\gamma, H, Q)$ to $\deg H + \len(Q) = \mathsf d$.
   - Corrected `LieLatticeData` domain from $\F\to\Omega$ to $\F^{\mathsf n}\to\Omega$, fixed the multiplier in $\Lambda^{\mathrm{om},\mathrm{HT}} \subseteq \Lambda^{\mathrm{om}} \subseteq w^{-1}\Lambda^{\mathrm{om},\mathrm{HT}}$ from $p$ to $w$, unfolded all `Base`, `Good₁`, `Good₂`, `TestFacts`, `Facts`, `IsPreFamily`, `QuotExact`, and `QuotEquiv` axioms, and removed all Lean names and dot syntax from prose and statements.
   - Resolved macro collisions (`\mathcal T` vs `\Top` renamed to `\mathcal U` in `L3` and `\mathcal O_{\mathsf n}` in `L5`), eliminated all C.1 variable-letter clashes (`d_E -> \operatorname{disc}(E)`, `u_{\tau,i} -> \mathsf u_{\tau,i}`, `d_{i,s} -> \mathsf d_{i,s}`, `q_{\mathcal P} -> \mathsf q_{\mathcal P}`, `o -> z_0`, etc.), eliminated all US spellings and em-dashes, and standardised $0$-based indexing `{0,\dots,\mathsf N-1}` and $\tau_+,\tau_-$ notation across `L2`–`R13` to match `P9_S6_a.tex` and `P9_S7_d.tex`.

2. **Unit-by-Unit Repairs:**
   - **`P9.S7.R13.L1` (Minor):** Explicit $\mathsf d \ge 0$ (`\mathsf d = 0` empty tuple) and finite minimal-prime support; described equal-multidegree blow-up `blowUpOf` accurately; moved `GlobalTheory.T.blow_up_fibre_semilocal` and `.AutoClose` internal sub-cones into `rem:P9.S7.R13.L1.ledger`.
   - **`P9.S7.R13.L2` (Major, `WRONG` -> fixed):** Fixed all four sub-statements (exact homogeneity degrees $\mathsf c\le\mathsf d+1$ / $\mathsf d-\mathsf c$ / $\mathsf d-\mathsf m$, separated `FlagModelValueIndependence`, `FlagIndependence`, `FlagModelRootIndependence`, `ChernClassOnFlagPair`, generalized $\operatorname{rt}$ to all $c_0\in O\setminus\{0\}$ and $0\le\mathsf m\le\mathsf d$, removed false pair-expansion claim in~(i)); rewrote proof with dummy degree-$0$ trick in~(ii) and added `rem:P9.S7.R13.L2.ledger`.
   - **`P9.S7.R13.L3` (Blocker, `WRONG` -> fixed):** Corrected the sign error in `Bd.Statement` to $+\mathsf k\,\operatorname{rt}(\mathcal B;p_{\mathsf k-1};L,Q;g)$ for general $g\in O\setminus\{0\}$ and $g^{\mathsf m}=z_{\mathrm{u}} h^{\mathsf n'}$ ($\mathsf m\ge 1, \mathsf n'\ge 0$); ordered `(i)` to match `hodge_lie_bundle_intersection`; unfolded `QuotExact` and `IsScaled`; renamed $\mathcal T\to\mathcal U$; rewrote proofs via `Constants.main`, `QuotAdd.main`, and `HodgeTate.main` (`same_generic_linear_equiv` included).
   - **`P9.S7.R13.L4` (Major, `WRONG` -> fixed):** Stated `(i)` for arbitrary Noetherian integrally closed $R\subseteq\Omega$ with $\operatorname{Frac}(R)=\Omega$, explicitly unfolded the first and second splitting conditions (`Good₁`, `Good₂`) and all six exactness conclusions, and stated `(ii)` (`injective_mod_p_lattice_character_bound`) cleanly as `QuotExact`; rewrote proof via height-$1$ primes / test-point domination and reflexivity.
   - **`P9.S7.R13.L5` (Major):** Added $\operatorname{fnField}_O(y)=\Omega$ and chartwise bundle matching (`HasBundles`); completely rewrote Steps 1–3 following the five descending stages (`CkTop`), `RelH.relH_main`, `RelK.main`, and `CkRelations.main` (`allOne` monomial encoding), removing fabricated modules and adding `rem:P9.S7.R13.L5.ledger`.
   - **`P9.S7.R13.L6` (Minor):** Adjusted hypotheses in~(i) (`p\ge 2`, arbitrary covering $(\Upsilon',e,\varphi')$) and~(ii) (`(p:O)\ne 0`, $\len(Q)+\mathsf k=\mathsf d+1$ in `laNum` hypothesis) and added exact `\LeanRef`s in~(ii).
   - **`P9.S7.R13.L7` (Major):** Restricted $p$-adic completeness of $R_C$ to~(ii); unfolded `IsTight`, `FStable`, `GenAF`, `IsFund`, `FlagConcl`, `SubquotientStatement`; stated all three abelian-scheme inputs in~(ii); rewrote the proof of~(i) faithfully following `flagStatement_holds` and added `rem:P9.S7.R13.L7.ledger`.
   - **`P9.S7.R13.L8` (Major):** Added the 5 foundational/subquotient inputs, unfolded `IsOrbit`, `IsSec`, `GenTors`, `ChartPack`, `SeqHyp`, `DualSeq`, fixed the $\operatorname{aug}(\mathcal{AW})^2$ implication, covered all six `Facts` fields (`le_af`, `im`, `ker`, `dx`, `onto`, `inj`), and updated `rem:P9.S7.R13.L8.ledger`.
   - **`P9.S7.R13.L9` (Major, `WRONG` -> fixed):** Added the missing `(\cdot)^{\bullet R_c}` dualisation on $\Lambda^{\mathrm{om}}(\tau)$ and $\Lambda^{\mathrm{om},\mathrm{HT}}(\tau)$ in the statement; included all 4 classical/abelian-scheme inputs; unfolded `IsPreFamily`; tightened Steps 1–2 and added `rem:P9.S7.R13.L9.ledger`.
   - **`P9.S7.R13` (Major):** Clarified inheritance of the classical inputs via `L9`, fixed $Y/O_0$ to `normal, flat, projective`, unfolded `TwoLevels` and `HTFree`, and rewrote Case 2 Steps 1–3 to match `ModelOnHodgeFromFamily.lean` (`arith_variety_coord_ideal`, `localization_model_over_place`, `model_descent_generic_fibre`, `hodge_flag_outside_prime_fibres`, `hodge_flag_cm_type_degree`, `arith_variety_dedekind_constants`, `flag_pair_chart_bundle_compat` dualisation, `model_descent_valuation_fibre`, `local_number_permutation_invariant`, `model_over_ramified_extension`, `model_descent_integral_closure`) plus `rem:P9.S7.R13.ledger`.

3. **Evidence Report Audit & Final Polish:** Replaced all five inaccurate `\LeanRef` summaries in Section 6, ensured Section 6 (46 non-`Ledger` inline `\LeanRef`s) and Section 7 (7 `Ledger` remarks) match `P9_S7_c.tex` 1-to-1, verified all 134 unique Lean names referenced in `P9_S7_c.tex` via `rhq.py sig`, refined the Step 3 description of `local_number_permutation_invariant` at `L451` against `ModelOnHodgeFromFamily.lean:159-165`, standardised $0$-based indexing `(L_0,\dots,L_{\mathsf q-1})`, and broke wide displays so `build_section.py --name P9_S7_c` compiles cleanly to `24` pages with `0` undefined control sequences, `0` multiply defined labels, and `0` overfull boxes $>10\text{pt}$ (`max 7pt`).


---

## CLOSURE (closing edit, job P9_S7_c)

Ledger remarks before: 7. After: 4 (`rem:P9.S7.R13.L2.ledger`, `rem:P9.S7.R13.L7.ledger`, `rem:P9.S7.R13.L8.ledger`, `rem:P9.S7.R13.L9.ledger`, each rewritten to say exactly what remains). Removed: `rem:P9.S7.R13.L1.ledger`, `rem:P9.S7.R13.L5.ledger`, `rem:P9.S7.R13.ledger`. No other section file cites a removed label (grep of sections/*.tex). Added results: `res:P9.S7.R13.L10`, `res:P9.S7.R13.L11`, `res:P9.S7.R13.L12` (labels checked free in label_index.tsv). No existing printed statement changed. Build `P9_S7_c_close`: 31 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; the only undefined references are to `res:P9.S1.R01/R03/R16`, `res:P9.S6.R01.D1/D3`, `res:A.9.7`, `res:A.9.11`, all present in the label index.

### rem:P9.S7.R13.L1.ledger (Cutting by an effective divisor) -- removed
- Items: disjoint-support base case (`AutoClose.NumbersDVR_C3NoCommon`); Rees blow-up strict transform and excess-drop induction (`ReesAlgebraDim.full`, `BlowUpStrictTransform.proof`, `AutoClose.NumbersDVR_C3BlowUpExcessDrop`); semilocal fibre length formula (`T.blow_up_fibre_semilocal`, `FiniteBirationalLength.full`, `BlowUpFibreDegree.proof`); horizontal blow-up correspondence (`BlowUpModel.full`, `BlowUpVerticalFibre.proof`, `BlowUpDivisorPush.proof`, `AutoClose.NumbersDVR_BlowUpHorizontalCorresp`).
- Kind (2) CLASSICAL for all four. The lemma is the commutativity of intersection classes D.[D'] = D'.[D] for the pseudo-divisor D = (O(delta), special fibre, f/g) and the effective Cartier divisor D' = div(s) (Fulton, Intersection Theory, Section 2.4), valid over a DVR (Fulton, Section 20.1), after identifying nu_W with degrees of products of first Chern classes (uniqueness in res:P9.S1.R16(a)). The four items are internal steps of the formalization's from-scratch proof (Fulton's blow-up route). The proof now does the translation on the page and describes the formal route in one paragraph. Appendix A request 1.
- Lean: `GlobalTheory.T.cut_effective_divisor` STATEMENT-READ (as printed); `GlobalTheory.CompanionTheory.Ar.Num.CutClosed.main` STATEMENT-READ (dom 454; its proof was PROOF-READ by the drafter, see section 2); `HorizontalComponentModel.proof`, `sup_span_C_ne_top_of_multiHomog` PROOF-READ earlier (pointers kept).

### rem:P9.S7.R13.L2.ledger (Flag-model independence) -- narrowed, still open
- Item "plain value independent" (`T.flag_plain_value_independent`): kind (3), reduction to part (ii) applied to the flag pairs with trivial auxiliary slots appended. PROOF-READ `GlobalTheory.CompanionTheory.CommAlg.FlagPlainValue.main` (calls `T.flag_independence`, `FlagPairCharacterisation.proof`, `VerticalDivisorSupportFibre.proof`).
- Item "further-term independence" (`T.flag_further_term_independent_statement`, about 115 decls): kind (2) CLASSICAL. Symmetric functions of the classes of the graded pieces of a full flag of a vector bundle on a projective variety over a field depend only on the bundle (Whitney sum formula, Fulton Section 3.2). PROOF-READ: `GroundTheory...FlagPairValueIndependence.proof` (split into plain value plus one further term per auxiliary slot), `GlobalTheory.CompanionTheory.Ar.Num.flag_further_term_independent` and `FurtherIndep.segreFlagIndep` (reduction to `T.sum_intNumL_classList_eq_of_isSymmetric`, dom 31, STATEMENT-READ through its use; restriction of the flag to a vertical component via `FullFlagRestriction.proof`, STATEMENT-READ). Appendix A request 2.
- Item "flag independence / Segre flag closure" (`CommAlg.FlagIndependence.main`, about 233 decls: `T.pair_number_pullback` 82, `SegreFlagClosureCut.Statement` proved as `T.exists_heckeCorrespondence_on_integral_shimuraModel` 126, `A_s_flagindep.of_items` 64): kind (5) STILL OPEN; remark rewritten. STATEMENT-READ (assembly line of `FlagIndependence.main`).

### rem:P9.S7.R13.L5.ledger (birational refinement stages) -- removed
- Stage 1 (`T.lattice_family_model_facts`), Stage 2 (`T.lattice_family_model_comparison`), Stage 3 (`T.lattice_family_model_chern`): kind (4) REAL ARGUMENT, written as the new `res:P9.S7.R13.L12` (flattening by Pluecker coordinates) plus the stage-by-stage application in Step 1 of L5. PROOF-READ: `PositivityTheory.Xgn.t_flatten_many` (XFlattenMany.lean:52-180: twisted generators, Pluecker join of maximal minors, Cramer's rule via `A_flatten_many.locFree_of_minor`), `GlobalTheory.CompanionTheory.Ar.FamGood1.flatten_summand` and `FamGood1.main` (LatticeFamilyModelFacts.lean:190-290), `PositivityTheory.Xgn.t_flatten_lines` (XFlattenLines.lean:65-123), `FamLines.main` (LatticeFamilyModelChern.lean:57-89), `PositivityTheory.Xgn.t_fam_good2` (SmulMemSpan.lean:204-277), `t_coherent_gens` (XCoherentGens.lean:47-78), `CkTop.stage1` to `stage5` and `CkTop.descend` (DescentRelationsFromModels.lean). STATEMENT-READ: `t_join_model`, `t_chart_noeth_frac`, `summand_iff_locFree_quot` (through its use), `t_fam_constr`, `kernel_lattice_base_change`, `image_lattice_base_change`, `T.line_lattice_family_model`, `T.lattice_family_model_bundles`.
- Pull-back descent (`T.model_over_prime_perm_module_lattice`): kind (3) ROUTINE given L2(i). PROOF-READ `BiratJoin.ckRelations_descend` (ModelOverPrimePermModuleLattice.lean:18-42) and `CkPullBirat.main` (SameGenericBaseExtension.lean:173-234: common flag model and `same_generic_flag_difference`); pointer `T.same_generic_base_extension` added in Step 1.
- Wording fixed in Step 1: the earlier generator description of Stage 3 (a product of ratios) is replaced by u s_c(y)^a, as in `IsLine`.

### rem:P9.S7.R13.L7.ledger (Hopf orders) -- narrowed, still open
- Rank-one lemmas (`T.character_ideal_principal_eigen`, `T.fundamental_ideal_frobenius_product`, `T.fundamental_ideal_frobenius_valuation`, `T.non_fundamental_eigen_le_square_augmentation`): kind (2) CLASSICAL (Raynaud's classification of F-vector space schemes of rank one, Bull. SMF 102 (1974), Section 1), stated as (R1)-(R4) in the proof of L7(i) with the formal proofs pointed to. STATEMENT-READ (full statements read from the Statement files). Appendix A request 3.
- Abelian-scheme torsion augmentation (`T.abelian_scheme_torsion_augmentation`): kind (4) for the reduction. PROOF-READ `GlobalTheory.CompanionTheory.Ar.GR.sub_abelianScheme` (AbelianSchemeTorsionAugmentation.lean:35-76): finite flat subgroup H of K-torsion, quotient by H, Zarhin's trick, kernel of j = i o q equals H, invariant suborder = pull-back of the Hopf order of the principally polarised P, generation pulled back (`T.generation_along_invariants`, STATEMENT-READ). Written in the proof of L7(ii). The residual input (Hopf order of torsion evaluation functions, `T.torsion_points_hopf_order` about 30 decls; generation and tightness for principally polarised schemes from the Hodge-Tate datum, `GR.gp_polAV` about 22 via `T.polarised_augmentation_theorem` about 13; STATEMENT-READ) is item (3) of the rewritten remark.
- Step orders (`T.stable_hopf_order_subgroup_translation`) and the flag statements (`T.stable_hopf_order_fundamental_lengths`, `_fundamental_ideal`, `_basis_lengths`, `_subgroup_generation` with `_subgroup_quotient`, `_subgroup_length`, `T.hopf_order_ideals_eq_top`, `_basis_ideals`, `_basis_colength`; about 95 decls): kind (5) STILL OPEN; each now stated precisely in the remark. `GR.idealX_le_idealD` PROOF-READ (its structure is recorded in the remark).

### rem:P9.S7.R13.L8.ledger and rem:P9.S7.R13.L9.ledger -- rewritten, still open
- All items kind (5) STILL OPEN (about 650 and 420 declarations). Sizes measured with rhx.py (`test_group_point_exists` 176, `arith_variety_model_hodge_relay` 276, `arith_variety_model_prime_degree` 144, `arith_variety_hodge_prime_total` 77, `arith_variety_model_prime_bound` 67, and so on). The remarks now list the steps that remain and what is on the page.

### rem:P9.S7.R13.ledger (main theorem, Step 2) -- removed
- Chart-bundle realisation (`T.arith_variety_dedekind_constants`): kind (4), new `res:P9.S7.R13.L10`. PROOF-READ: `CoordRead.flagPair_coord` (ArithVarietyDedekindConstants.lean:102-137), `LatFlag.flag_pair_of_lat` (DedekindConstantsDegreeTwo.lean:586-727), `LatChart.exists_chartBundle_of_isFlagVBOn` (DedekindConstantsDegreeOne.lean:538-635), `LatChart.exists_lift` (317-372). STATEMENT-READ: `chart_prime`, `chart_frac`, `chart_basic`, `exists_frames`, `exists_pow_smul_sec`, `LatFlag.vertical_of_local`, `LatFlag.chart_point`, `LatFlag.flag_sections`, `LatFlag.exists_pow_mul_mem`, and the definitions `Lat`, `Cpt`, `regAt`, `overPrime`, `InFibre`, `InChart`, `CoordTie`, `HasConstants`, `coordLat`, `Lat.IsFlagVBOn`, `Lat.gr`, `Lat.IsDegOn`, `Lat.IsFrameAt`, `IsFlagPair`, `IsVerticalDivisor`.
- Dual flag pair (`T.flag_pair_chart_bundle_compat`): kind (4), new `res:P9.S7.R13.L11`. PROOF-READ `HodgeModel.DualPair.dualPair`, `dualBundle`, `isVerticalDivisor_swap` (FlagPairChartBundleCompat.lean:19-97); STATEMENT-READ the five lemmas it calls.
- Step 2 of R13 rewritten to apply L10 (hypotheses (a)-(c) from `hodge_flag_cm_type_degree`, (d) from `hodge_flag_outside_prime_fibres`, A from `arith_variety_coord_ideal`, as in ModelOnHodgeFromFamily.lean:54-97) and L11.

### Flagged proofs, editors' items, status sentences
- The referee blocker (sign in L3) was already repaired in the text (+k rt); no audit file covers P9.S7.R13. No lines addressed to "the editors" in this evidence file. No status sentences found.

## DELEGATED TO THE FORMALIZATION (added in the closing edit)
47. `GlobalTheory.CompanionTheory.Ar.CoordRead.flagPair_coord` - PROOF-READ - pull-back of lattices along the coordinate map of a linearly independent family.
48. `GlobalTheory.CompanionTheory.Ar.Num.LatChart.chart_prime`, `.chart_frac`, `.chart_basic`, `.chartPts_subset_overPrime` - STATEMENT-READ - dictionary between an affine chart over O and Spec of its localised coordinate ring.
49. `GlobalTheory.CompanionTheory.Ar.Num.LatChart.exists_frames` - STATEMENT-READ - sections of a vector bundle over an affine chart are locally free (finitely many basic opens with frames).
50. `GlobalTheory.CompanionTheory.Ar.Num.LatChart.exists_pow_smul_sec` - STATEMENT-READ - a section over a basic open set extends after multiplication by a power of f.
51. `GlobalTheory.CompanionTheory.Ar.Num.LatChart.exists_lift` - PROOF-READ - the ideal argument, written out in L10 Step 3.
52. `GlobalTheory.CompanionTheory.Ar.Num.LatFlag.vertical_of_local` - STATEMENT-READ (dom 19) - dehomogenisation: chartwise unit condition implies vertical divisor.
53. `GlobalTheory.CompanionTheory.Ar.Num.LatFlag.chart_point` - STATEMENT-READ - every prime of a chart ring over O is the centre of a point whose local ring is the localisation.
54. `GlobalTheory.T.chart_bundle_finitely_generated`, `GlobalTheory.T.chart_bundle_local_generation`, `GlobalTheory.T.chart_bundle_lattice_generators` - STATEMENT-READ - the dual of a chart bundle is a chart bundle.
55. `GlobalTheory.T.exists_reversed_dual_basis`, `GlobalTheory.T.dual_lattice_flag_frame`, `GlobalTheory.T.reversed_dual_triangular` - STATEMENT-READ - linear algebra of the reversed dual basis and of the inverse transpose of a triangular matrix.
56. `PositivityTheory.Xgn.t_coherent_gens` - PROOF-READ - twisted global generators (Step 1 of L12, written out).
57. `PositivityTheory.Xgn.t_join_model` - STATEMENT-READ - a join by coordinates algebraic over the function field keeps the base dimension.
58. `PositivityTheory.Xgn.t_chart_noeth_frac` - STATEMENT-READ - chart rings are Noetherian with fraction field Omega and grow under joins.
59. `PositivityTheory.Xgn.A_flatten_many.locFree_of_minor` - PROOF-READ - Cramer's rule.
60. `PositivityTheory.Xgn.summand_iff_locFree_quot` - STATEMENT-READ - a projective quotient yields a projection onto the subspace preserving the lattice.
61. `PositivityTheory.Xgn.t_fam_constr`, `PositivityTheory.Xgn.kernel_lattice_base_change`, `PositivityTheory.Xgn.image_lattice_base_change` - STATEMENT-READ - the chartwise constructions glue and commute with extension of chart rings.
62. `GlobalTheory.T.same_generic_base_extension` - STATEMENT-READ, top level PROOF-READ (`CkPullBirat.main`) - ck and rt are invariant under a birational coordinate join, by L2(i).
63. `GlobalTheory.T.lattice_family_model_facts`, `GlobalTheory.T.lattice_family_model_comparison`, `GlobalTheory.T.lattice_family_model_chern` - PROOF-READ at top level - assembly of L12 for the three stages.
64. `GroundTheory.Heights_2.Heights.NumbersDVR.FlagPairValueIndependence.proof` - PROOF-READ - splitting off the auxiliary slots.
65. `GlobalTheory.T.flag_plain_value_independent` - PROOF-READ (assembly) - reduction to part (ii).
66. `GroundTheory.Heights_2.Heights.NumbersDVR.FullFlagRestriction.proof` - STATEMENT-READ - restriction of a flag frame to a vertical component.
67. `GlobalTheory.T.torsion_points_finite_flat_subgroup`, `GlobalTheory.T.torsion_points_isogeny_hopf_order`, `GlobalTheory.T.torsion_points_homomorphism_compatible`, `GlobalTheory.T.hopf_order_pullback_along_hom`, `GlobalTheory.T.generation_along_invariants` - STATEMENT-READ - bookkeeping steps of the reduction written in L7(ii).
(Pointed to by name as from-scratch proofs of classical results, not as routine steps: `CutClosed.main`, `flag_further_term_independent_statement`, `sum_intNumL_classList_eq_of_isSymmetric`, and the four rank-one Hopf-order lemmas.)


---

## CLOSURE (PASS 2)

Ledger remarks before Pass 2: 4 (`rem:P9.S7.R13.L2.ledger`, `rem:P9.S7.R13.L7.ledger`, `rem:P9.S7.R13.L8.ledger`, `rem:P9.S7.R13.L9.ledger`). After Pass 2: 0 (`[Ledger]` remarks converted to `Inputs of ...` keeping existing labels because `P16_S15.tex` references them). Added numbered helper lemmas: `res:P9.S7.R13.L13`, `res:P9.S7.R13.L14` (before `L2`), `res:P9.S7.R13.L15`, `res:P9.S7.R13.L16` (before `L7`), `res:P9.S7.R13.L17`, `res:P9.S7.R13.L18`, `res:P9.S7.R13.L19` (before `L8`), `res:P9.S7.R13.L20`, `res:P9.S7.R13.L21` (before `L9`), all checked free in `label_index.tsv`. Existing printed theorem/lemma statements unchanged. Build `P9_S7_c_close`: 40 pages (was 31 after Pass 1; +9 pages added), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 7pt); 28 undefined references, all external to `res:P9.S1.R01/R03/R16`, `res:P9.S6.R01.D1/D3`, `res:A.9.7`, `res:A.9.8`, `res:A.9.11`. All 234 `\Lean`/`\LeanRef` occurrences (206 unique names) verified via `rhq.py sig`.

### rem:P9.S7.R13.L2.ledger (Flag independence via Segre flag closure) -- resolved
- Kind (4) REAL ARGUMENT, written as `res:P9.S7.R13.L13` (pullback formula for pair numbers along multiprojective extensions), `res:P9.S7.R13.L14` (Segre flag closure, hyperplane cutting, and complete-homogeneous invariance), and the symmetric-span / telescoping step in the proof of `res:P9.S7.R13.L2(ii)`. Remark converted to `Inputs of \cref{res:P9.S7.R13.L2}`.
- PROOF-READ: `PositivityTheory.Xgn.t_s_pullback` (`XSPullback.lean:290-331`, `dom=80`), `PositivityTheory.Xgn.A_s_flagindep.of_items` (`XSFlagindep.lean:42-50`), `GenericProjClosureModel.proof` (`PGenericProjClosureModel.lean:12-24`), `A_s_flagindep.flagClosureModel` (`XSFlagindep.lean:39-41`), `SegreFlagClosurePullback.proof` (`PSegreFlagClosurePullback.lean:160-242`), `SegreFlagCutSection.proof` (`PSegreFlagCutSection.lean:15-76`), `SegreFlagCutContraction.proof` (`PSegreFlagCutContraction.lean:110-135`), `SegreFlagClosureCut.proof` (`PSegreFlagClosureCut.lean:12-378`), `SegreClosureNumber.proof` (`PSegreClosureNumber.lean:156-401`), `HsymmPairFlagIndependence.proof` (`PHsymmPairFlagIndependence.lean:12-49`), `SymmetricSpanHsymm.proof` (`PSymmetricSpanHsymm.lean:86-116`), `FlagIndependence.proof` (`PFlagIndependence.lean:32-188`). STATEMENT-READ: `GlobalTheory.T.multi_projective_prime_intersection`, `GlobalTheory.T.field_extension_intersection_invariance`, `SegreFlagClosureCut.Statement`, `flagCoord`, `flagClosurePt`, `pairProjCoord`, `flagHsymm`.

### rem:P9.S7.R13.L7.ledger (Hopf orders and ppav tightness/generation) -- resolved
- Kind (4) REAL ARGUMENT, written as `res:P9.S7.R13.L15` (step orders, flag filtration estimates, and Frobenius ideal containment) and `res:P9.S7.R13.L16` (torsion Hopf order, tightness, and $p$-additive generation for ppav's), and applied directly in the proof of `res:P9.S7.R13.L7(i)–(ii)`. Remark converted to `Inputs of \cref{res:P9.S7.R13.L7}`.
- PROOF-READ: `PositivityTheory.HtPt.Rc.step` (`RcFlag.lean:200-239`), `PositivityTheory.HtPt.Rb.flag_D` (`RbAflat.lean:295-340`), `PositivityTheory.HtPt.Rc.om_split` (`ProdIccFin.lean:139-205`), `PositivityTheory.HtPt.Rc.om_step` (`ProdIccFin.lean:103-138`), `PositivityTheory.HtPt.Rd.gr_partial` (`RdFlagFin.lean:20-23`), `PositivityTheory.HtPt.Rc.flag_colen` (`RcFlag.lean:240-260`), `PositivityTheory.HtPt.Rom.a_nonunit_of` / `Rd.a_nonunit_rom_of`, `GlobalTheory.CompanionTheory.Ar.GR.idealX_le_idealD` (`StableHopfOrderSubgroupGeneration.lean:18-139`), `PositivityTheory.HtPt.Rf.tors_hopf` (`RfTors.lean:54-87`), `GlobalTheory.CompanionTheory.Ar.GR.gp_polAV` (`ExistsAddEquiv.lean:257-273`), `GlobalTheory.CompanionTheory.Ar.GR.polarisedAF` (`PolarisedAugmentationTheorem.lean:92-166`). STATEMENT-READ: `hopf_order_ideals_eq_top`, `stable_hopf_order_subgroup_quotient`, `stable_hopf_order_subgroup_length`, `symplectic_period_matrix_integrality`, `augmentation_length_colength_bound`.

### rem:P9.S7.R13.L8.ledger (Test-point constructions and step graphs) -- resolved
- Kind (4) REAL ARGUMENT, written as `res:P9.S7.R13.L17` (test-point Hopf order, tightness via Raynaud/Mumford semiabelian uniformisation \cref{res:A.9.8}(a) and `OrdinaryCurveStatement`, and fundamental character), `res:P9.S7.R13.L18` (leaf $p$-additive inclusion, Teichm\"uller $\Theta$-compatibility, and differential chart lifting), and `res:P9.S7.R13.L19` (inductive exactness of step graphs, ideals, and Frobenius kernels), and applied in the proof of `res:P9.S7.R13.L8`. Remark converted to `Inputs of \cref{res:P9.S7.R13.L8}`.
- PROOF-READ: `PositivityTheory.Xgn.test_order_sections` (`TestOrderSections.lean:236-259`), `PositivityTheory.Xgn.tight_hopf_order_test` (`SplitMultiplicativeHopfOrder.lean:990-1114`), `PositivityTheory.HtPt.Stight.BadRed.main` (`StightBad.lean:507-525`), `PositivityTheory.Xgn.TestLeafLattice.leaf_abFactor` (`TestLeafLattice.lean:124-143`) and `test_leaf_lattice` (`235-274`), `PositivityTheory.Xgn.teichmuller_test_function` (`TeichmullerTestFunction.lean:540-618`), `PositivityTheory.Xgn.TestGroupPoint.point_data` (`ReducesAtOfWithE.lean:165-199`), `PositivityTheory.Xgn.test_group_point_exists` (`TestGroupPointExists.lean:46-195`), `PtDx.main` (`MemFirstLatticeIff.lean:315-331`), `stepGraph_snd_eq_kk` (`HopfOrderLatticeBase.lean:137-241`), `PtInj.kernel_stepGraph` (`ValMulLeOfCyclicKer.lean:488-677`). STATEMENT-READ: `PositivityTheory.Xgn.TightHopfOrder.exists_unif`, `GlobalTheory.T.arith_variety_prime_global_relay`, `GlobalTheory.T.arith_variety_prime_hodge_total`, `GlobalTheory.T.arith_variety_prime_hodge_estimate`, `TestGroupPoint.typed`.

### rem:P9.S7.R13.L9.ledger (Fargues coordinate lattice sandwich and chart package construction) -- resolved
- Kind (4) REAL ARGUMENT, written as `res:P9.S7.R13.L20` (Fargues sandwich and local freeness on chart coordinate lattices) and `res:P9.S7.R13.L21` (generating torsion datum, chart packages, dual sequence maps, and gluing of $\mathcal D_{\mathrm{chart},c}$), and applied in Step 2 of `res:P9.S7.R13.L9`. Remark converted to `Inputs of \cref{res:P9.S7.R13.L9}`.
- PROOF-READ: `GlobalTheory.CompanionTheory.Ar.Num.FamLat.lat_main` (`ArithVarietyModelPrimeBound.lean:187-228`), `FamEx.nonempty_genTors` (`ArithVarietyHodgePrimeDegree.lean:332-373`), `FamEx.PackEx.chartPack_exists` (`ArithVarietyHodgePrimeHeight.lean:78-158`), `FamEx.Seq.seq_holds` (`ArithVarietyModelPrimeDegree.lean:70-128`), `FamEx.chartD_fun_clauses` (`ArithVarietyHodgePrimeCount.lean:438-596`), `FamEx.Over.funfam_holds` (`ArithVarietyHodgePrimeTotal.lean:746-789`), `FamEx.SeqFam.seqfam_holds` (`ArithVarietyModelPrimeHeight.lean:254-442`). STATEMENT-READ: `exists_sandwich_of_hodge_tate_free`, `cp_ratio_unramified_odd_prime`, `generic_torsion_unramified_prime`, `cm_flag_unramified_prime`, `coordLat_family`.

### DELEGATED TO THE FORMALIZATION (Pass 2)
68. `GlobalTheory.T.multi_projective_prime_intersection` — `STATEMENT-READ` (`rhq.py sig`, `dom=8`) — projection-formula vanishing on positive-dimensional vertical fibres for classes pulled back from the base.
69. `GlobalTheory.T.field_extension_intersection_invariance` — `STATEMENT-READ` (`rhq.py sig`, `dom=53`) — degree-one birational pushforward invariance of special-fibre vertical intersection numbers.
70. `GroundTheory.Heights_2.Heights.NumbersDVR.SymmetricSpanHsymm.proof` — `PROOF-READ` (`PSymmetricSpanHsymm.lean:86-116`, `dom=12`) — $\Z$-span of symmetric homogeneous polynomials by products of complete homogeneous symmetric polynomials $h_{\mathsf a}$.
71. `PositivityTheory.HtPt.Rc.step` — `PROOF-READ` (`RcFlag.lean:200-239`, `dom=4`) — quotient-and-restriction construction showing $\mathcal S(\mathcal A,K,y_0)=\mathcal S_{\mathrm{res}}(\mathcal A,K,y_0)$ is an $\F$-stable Hopf order.
72. `PositivityTheory.HtPt.Rb.flag_D` — `PROOF-READ` (`RbAflat.lean:295-340`, `dom=22`) — Hermite/Smith triangularisation over the valuation ring producing $\mathsf d_{i,s}$ and the $\mathcal Q_{\mathrm{af}}$ length product.
73. `PositivityTheory.HtPt.Rc.om_split` — `PROOF-READ` (`ProdIccFin.lean:139-205`, `dom=6`) — idempotent character-projector decomposition of $\Omega_{\mathcal A}$.
74. `PositivityTheory.HtPt.Rc.om_step` — `PROOF-READ` (`ProdIccFin.lean:103-138`, `dom=7`) — submultiplicativity of $\Omega(\chi)$-lengths across $\mathcal A^K\hookrightarrow\mathcal A\twoheadrightarrow\mathcal A|_K$.
75. `PositivityTheory.HtPt.Rd.gr_partial` — `PROOF-READ` (`RdFlagFin.lean:20-23`, `dom=5`) — equality propagation to intermediate flag restrictions $\mathcal A|_{K_{i'}}$.
76. `PositivityTheory.HtPt.Rc.flag_colen` — `PROOF-READ` (`RcFlag.lean:240-260`, `dom=5`) — inductive colength product along a flag of $\F$-subspaces.
77. `GlobalTheory.T.hopf_order_ideals_eq_top`, `GlobalTheory.T.stable_hopf_order_subgroup_quotient`, `GlobalTheory.T.stable_hopf_order_subgroup_length` — `STATEMENT-READ` / `PROOF-READ` (`StableHopfOrderSubgroupGeneration.lean`, `ANonunit.lean`) — Frobenius-orbit steps for $\mathcal I^{\mathrm{x}}\subseteq\mathcal I^{\mathrm{d}}_p$.
78. `PositivityTheory.HtPt.Rf.tors_hopf` — `PROOF-READ` (`RfTors.lean:54-87`, `dom=28`) — evaluation Hopf order of $G[p](R_C)$ from Cartier duality.
79. `GlobalTheory.T.symplectic_period_matrix_integrality`, `GlobalTheory.T.augmentation_length_colength_bound` — `STATEMENT-READ` (`rhq.py sig`) — symplectic period matrix integrality and Cartier-dual/augmentation length-colength inequalities for ppav's.
80. `PositivityTheory.Xgn.TightHopfOrder.exists_unif` — `STATEMENT-READ` (`SplitMultiplicativeHopfOrder.lean:441-495`, `dom=3`) — passage to a $p$-adically complete normal local ring with generic polarisation extension.
81. `GlobalTheory.T.generic_torsion_unramified_prime`, `GlobalTheory.T.cm_flag_unramified_prime`, `GlobalTheory.T.exists_sandwich_of_hodge_tate_free`, `GlobalTheory.T.cp_ratio_unramified_odd_prime`, `GlobalTheory.CompanionTheory.Ar.Num.FamLat.coordLat_family` — `STATEMENT-READ` (`rhq.py sig` + `ArithVarietyModelPrimeBound.lean`) — chartwise local freeness, glueing, and Fargues sandwich transfer.

---

## PASS 2 REFEREE

- **Referee report:** `E:/Riemann Hypothesis/paper/tex/reviews/closure/P9_S7_c.referee2.md`.
- **Lean & label verification:** All 206 unique Lean names in `P9_S7_c.tex` verified in `decls.sqlite`; all Pass 2 added results (`res:P9.S7.R13.L13`--`L21`, converted `Inputs of ...` remarks) audited against `sig`/`src`.
- **Repairs applied in `P9_S7_c.tex`:**
  - `res:P9.S7.R13.L14` (proof): clarified variables $U_0,\dots,U_{\mathsf N-1},T_0,\dots,T_{\mathsf n-1}$ in $R'$.
  - `res:P9.S7.R13.L16`~(ii): removed Lean identifier `\operatorname{GenAF}_p(\mathcal A_P,\{0\})` from the statement.
  - `res:P9.S7.R13.L17`: removed dot syntax `.M` and "chart abelian scheme" in~(i); unfolded `IsAbFactor` in~(ii).
  - `res:P9.S7.R13.L18`~(iii): replaced vague Nakayama/valuation phrase with the explicit $\Delta_{R_C}(\tau)$ and $\Gamma_{R_C}(\tau)$ equivalences from `arith_variety_prime_hodge_estimate`.
  - `res:P9.S7.R13.L19`: removed dot syntax `.M`, added $v(p)<1$, and fixed `\Omega\times\{0\}` $\to$ `C\times\{0\}` in~(iii).
  - `res:P9.S7.R13.L8` (proof): clarified retraction composition applying `L7`~(ii).
  - `res:P9.S7.R13.L21`: removed forward reference to "Step~1 of `L9`" in the statement, and fixed $w\mid p$ (from $w^{p-1}=z_{\mathrm{u}}p$, $p\ge 3$) in the proof.
- **Post-repair build (`P9_S7_c_g`):** OK, 40 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 7pt).

---

## AUDIT REPAIR (job R1_P9_S7_c, 2 December 2026)

Input: the Ledger remarks left by the statement audit `reviews/audit_FA9_04c.md` for `res:P9.S7.R13.L14`, `res:P9.S7.R13.L16`, `res:P9.S7.R13.L7`. All three Ledger remarks (`rem:P9.S7.R13.L14.audit.ledger`, `rem:P9.S7.R13.L16.audit.ledger`, `rem:P9.S7.R13.L7.audit.ledger`) were deleted after the proofs were completed. No statement was changed; the auditor's corrected statements agree with the Lean roots read below. Nothing else in the file was changed (outside the three proofs and the three deleted Ledger remarks). Scratch copies and scripts: `paper/tex/build/scratch_repair_R1_P9_S7_c/`.

Build: `build_section.py ... --name P9_S7_c_rep`: OK, 49 pages, 0 undefined control sequences, 0 multiply defined labels, 29 undefined references (all to other files: A.9.7, A.9.8, A.9.11, P9.S1.R01/R03/R16, P9.S6.R01.D1/D3), 1 overfull box > 10pt (the pre-existing 14pt one at the unbreakable name `QuotientByFiniteFlatStatement` in the statement of L7(ii)).

### res:P9.S7.R13.L14 (clause (i), the hyperplane-cut identity) -- repaired, Ledger deleted

Lean declarations read (prefix `GroundTheory.Heights₂.Heights.NumbersDVR.` unless stated):
- PROOF-READ: `SegreFlagClosureCut.proof` (all 366 lines; the printed proof of (i) follows it step by step), `GlobalTheory.CompanionTheory.CommAlg.SegreFlag.segreFlagClosureCut` (wiring of the root), `SegreFlagCutSection.proof`, `SegreFlagCutContraction.proof`, `SegreFlagCutProjection.proof`, `SegreFlagCutLiesOver.proof`, `SegreFlagCutDivisor.proof`, `SegreFlagCutChart.proof`, `SegreFlagDegreeZero.proof`, `SegreFlagClosureModel.proof` (to the construction of the vertical divisor), `SegreFlagCutForms.proof` and `SegreFlagCutForms.chart_pair`, `SegreFlagCutPreimage.proof` (opening: use of `TwistedDualGensExpress` and `core`), `SegreFlagCutChartSection.proof` (structure; `chart_data` STATEMENT-READ), `PairNumberExpansionIndependence.proof` (Koszul reduction to `VerticalDivisorsCommute`), `VerticalDivisorsCommute.proof` (header: from `CutByEffectiveDivisor` = L1 and `Representative`), `SegreClosureNumber.proof` (header: the induction step of (ii) uses `SegreFlagClosureCut`).
- STATEMENT-READ: `SegreFlagClosureCut.Statement` (= root `GlobalTheory.T.exists_heckeCorrespondence_on_integral_shimuraModel`), `SegreFlagClosureModel.Statement`, `SegreFlagCutSection.Statement`, `SegreFlagCutForms.Statement`, `SegreFlagCutDivisor.Statement`, `SegreFlagDegreeZero.Statement`, `SegreFlagCutContraction.Statement`, `SegreFlagCutProjection.Statement`, `SegreFlagCutLiesOver.Statement`, `SegreFlagProjSpecialDim.Statement`, `SegreFlagCutChart.Statement`, `SegreFlagCutChartSection.Statement`, `SegreFlagCutPreimage.Statement`, `SegreFlagCutSpecialize.Statement`, `SegreFlagClosurePullback.Statement`, `PairNumberExpansionIndependence.Statement`, `VerticalDivisorsCommute.Statement`, `Representative.Statement`, `MultAtOfSaturated.Statement`, `koszul_homogeneous`, `ratDiv_eq_of_sub_mem`, `ratDiv_mul`, `GenericProjClosureDivisor.cross_mem`, `IsVerticalDivisor.restrict`, `IsVerticalDivisor.liftPair`, `pairNum_congr_ratDiv`, `pairNum_mul_pairSum`, `pairNum_cut_section`, `flagLineCoord_flag`, `SegreFlagCutContraction.vNumL_eq_zero_of_contract`, and the definitions `flagCoord`, `flagClosurePt`, `flagLineCoord`, `flagProjPt`, `closureDeg`, `closureForm` (zetaFirst/zetaSecond as recorded by the auditor).

What was added: a complete proof of (i) for the given vertical divisors $(f_1,g_1)$, $(f_2,g_2)$, placed before the proof of (ii): notation and the identity $\lambda=\langle w'_k,w_k^*\rangle\lambda'$; two elementary facts (cross-multiplication of ratDiv; restriction of vertical divisors, with the one-line argument); five properties of flag-closure points with their key steps ((a) models/specialisation, (b) chart description of the cut, (c) horizontal part of div(s/h): $[P_0]$ for $k>0$, nothing for $k=0$, (d) vertical contraction via projection to $K\sqcup\{\star\}$ resp. $K\sqcup\{\star'\}$ and the projection formula, (e) choice of $(s,h)$, $(f_3,g_3)$ with avoidance); the evaluation identity $(\ast)$; expansion independence (Koszul + commutativity of two vertical divisors from L1); then Steps 1-5: replace $(f_1,g_1)$ by $(f_3,g_3)$; the expansion $E^{(1)}+E^{(2)}$ of $(T_0+T_{1+k})H$; L1 applied to $s$ and $h$ (identity $(\ast\ast)$); cancellation of all vertical contributions through $\tilde s=s f_3 f_k^\sharp$, $\tilde h=h g_3 g_k^\sharp$ (of type $\lambda$) and (d); identification of the horizontal contribution with $\mathrm{pair}_{P_0}$ (k>0) or 0 (k=0) by (c), and back to $(f_2,g_2)$. The proof of (ii) now cites (i) in its induction step (the sentence that pointed to `SegreFlagCutSection`/`SegreFlagCutContraction`/`SegreFlagClosureCut` was replaced), and its N=0 case cites the expansion independence proved in (i).

INFERRED (sketch level, consistent with the statements read but proof bodies not read line by line): the transcendence count in (a) (`SegreFlagClosureTrdeg`, `TwistedDualGensSpan` not read); the dimension bound in (d) (`SegreFlagProjSpecialDim.proof`, via `PrimeDimLeTrdeg`, `FlagProjTrdegLe`, only the header read); the "prime avoidance" description of `exists_pair_not_mem`; the Krull-principal-ideal argument standing for `mem_minimalPrimes_sup_span_of_mem`; the reference Fulton Prop. 2.5(c) for `vNumL_eq_zero_of_contract` (whose Lean proof goes through `IntNumVanish`, a dimension vanishing). What remains: nothing for the Ledger's demand; the five geometric properties are given as key-step sketches with pointers to their formal proofs (about 60-400 lines each), not as full proofs.

### res:P9.S7.R13.L16 (clause (i)) -- repaired, Ledger deleted

Lean declarations read:
- PROOF-READ: `GlobalTheory.T.torsion_points_hopf_order` -> `GlobalTheory.CompanionTheory.Relay.torsion_points_hopf_order` -> `PositivityTheory.HtPt.Rf.tors_hopf` (whole proof), `PositivityTheory.HtPt.Rf.hopfalg` (whole proof), `PositivityTheory.HtPt.Rf.evGen_bij` (whole proof), `PositivityTheory.HtPt.Rf.tors_alg` (construction of Δ, ε, S from the universal property), `PositivityTheory.HtPt.Rf.pt_zero`, `pt_nsmul`, `exists_pts`, `mem_torsFun`.
- STATEMENT-READ: `GlobalTheory.CompanionTheory.Ar.GR.TorsRep` (A finite free, universal point y with y^p = 1 representing p-torsion points), `IsTorsPts` (injective, additive, range = p-torsion points), `torsFun`, `PositivityTheory.HtPt.Rf.tors_pow`, `tors_ext`, `lift_comul`, `GlobalTheory.isReduced_of_hopfAlgebra_of_isAlgClosed` (Cartier).

What was added: the proof of (i) now reads $A_G$ as the coordinate ring of $G[p]$ (universal point), builds the Hopf structure from the universal property, proves the bijection $x\mapsto\varphi_x$ and the multiplicativity of $\varphi$, derives $px=0$ from $\mathrm{pt}(px)=\mathrm{pt}(x)^p=1=\mathrm{pt}(0)$ and injectivity, proves separation (Cartier: $C\otimes A_G$ reduced, hence a product of copies of $C$; points are integral hence in $R_C$; Dedekind-Artin for surjectivity; freeness for injectivity of $A_G\to C\otimes A_G$), and checks the Hopf-order axioms (lattice, $1$, products, comultiplication, antipode) as in `hopfalg`. What remains: nothing. Proof of (ii) unchanged.

### res:P9.S7.R13.L7 (clause (ii), direct factors) -- repaired, Ledger deleted

Lean declarations read:
- PROOF-READ: `GlobalTheory.T.abelian_factor_tight_field_action` -> `GlobalTheory.CompanionTheory.Ar.GR.flagConcl_directFactor_of_subquotient` (whole proof), `GlobalTheory.T.quotient_zarhin_hodge_tate_subquotient` -> `GlobalTheory.CompanionTheory.Ar.GR.subquotientStatement_of_quotient_zarhin_hodgeTate` (whole proof: GenAF for the direct factor at K from GenAF for torsFun at `K.map i`), `GlobalTheory.T.hopf_order_retract_restriction` -> `GlobalTheory.CompanionTheory.Ar.GR.ret_hopf_factor` -> `PositivityTheory.HtPt.Re.ret_hopf` (whole proof of the transfer clause).
- STATEMENT-READ: `GlobalTheory.CompanionTheory.Ar.GR.IsAbFactor`, `SubquotientStatement`, `GenAF`, `invFun`, `afFun`, `addFun`, `GlobalTheory.T.abelian_scheme_torsion_augmentation` (GenAF for torsFun at every subgroup), `GlobalTheory.T.hopf_order_retract_elementary`.

What was added: a transfer statement for retracts ($N_2\to N_1\to N_2$, $\mathcal B$ stable under $h\mapsto h\circ\iota_0\circ\pi_0$: the axiom for $\mathcal B$ at $\iota_0(K_2)$ gives it for $\iota_0^*\mathcal B$ at $K_2$), proved in full as in `ret_hopf`; the existing argument now proves the axiom for $\mathcal A_0$ at every subgroup $K_0\subseteq N_0$ (renamed the abelian-scheme maps to $u,u',\tilde q$ to avoid the clash with the statement's $j,r$); the transfer with $(j,r,\mathcal A_0)$ and $K_0:=j(K)$ gives the axiom for $\mathcal A=j^*\mathcal A_0$; the transfer with $(\iota,\pi,\mathcal A)$ gives it for $\mathcal A|_{N_w}$ at the $K_i$. Note: the Ledger proposed $K':=j(K)+\ker r$; Lean (and the printed proof) use $K_0:=j(K)$, which suffices because only $j(K)$-invariance of $h\circ r$ is needed. What remains: nothing.

## EDITORIAL, 2 DEC 2026

Job ED9_b (editorial pass: new Appendix A entries; requests from other files: none for this file).

Cited:
- `res:A.9.24` (Fulton's intersection theory), proof of `res:P9.S7.R13.L1`: part (c) at the opening sentence (commutativity of intersections with pseudo-divisors on a scheme of finite type over a DVR; replaces the references to Fulton, Sec. 2.4 and Sec. 20.1) and at the closing degree comparison (with Z = X_{kappa_O}, M_i = O(L_i), k = d); part (b) for the identification of nu_V with degrees of products of first Chern classes (replaces "Fulton, op. cit., Sec. 2.5"); part (a) for the projection formula over kappa_O in the description of the formal route (the citation of `res:P9.S1.R16` kept for the numbers). Hypotheses checked at the place of use: X integral and projective over the DVR O; D' the effective Cartier divisor of s (s not in P); D = (O(delta), X_{kappa_O}, f/g) a pseudo-divisor whose Z lies in the special fibre (verticality); the degrees are taken on the special fibre, of dimension d. For (a): the Lean statement used there, `GroundTheory.Heights₂.Heights.FieldNumbers.ProjectionFormulaDegree.Statement` (root of `GlobalTheory.T.projection_formula_degree`, read with rhq sig/src), assumes relDim P' = n = relDim (contractPrime j P'), the same-dimension form of A.9.24 (a).
- `res:A.9.24`, proof of `res:P9.S7.R13.L2` (i): part (b) for the identification of nu_W with Chern degrees, part (d) for the Whitney sum formula (replaces "Fulton, Intersection Theory, Sec. 3.2"); E_W carries a full flag by subbundles with line-bundle quotients O(alpha_i)|_W, as (d) requires.
- `res:A.10.13` (Raynaud, F-vector space schemes of rank one): proof of `res:P9.S7.R13.L7` (i) (replaces the bibliographic reference; the sentence now records that R_C is a local domain of characteristic 0, so the rank-one hypothesis on the eigenspaces holds, contains the (|F|-1)-th roots of unity, has |F|-1 a unit since v(p) < 1, and sigma is a fundamental character in the sense of the entry); proof of `res:P9.S7.R13.L15` (iv) (Frobenius relation c_s^p = delta_s c_{s+1}); remark `rem:P9.S7.R13.L7.ledger`. (R1)-(R4) are read off the presentation, the monomial basis and the cotangent consequences stated in the entry.

Not cited:
- `res:A.9.24` (a) is not cited for the projection formula in the item "Vertical contraction" of the proof of `res:P9.S7.R13.L14` (Fulton, Proposition 2.5(c)): there pi contracts W_{kappa_O} (dim pi(W_{kappa_O}) < dim W_{kappa_O}) and the conclusion used is pi_*[W_{kappa_O}] = 0, while A.9.24 (a) assumes a surjective morphism between integral proper schemes of the same dimension. The reference to Fulton is left as it was.

No numbered statement changed. Build: `build_section.py ... --name P9_S7_c_ed2`: 0 undefined control sequences, 0 multiply defined labels.
