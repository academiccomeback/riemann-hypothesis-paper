# Evidence for P6_S5_b (units P6.S5.R08, P6.S5.R11 with lemmas L1-L15, P6.S5.R12)

Conventions: PROOF-READ = Lean proof body read and the text follows it; STATEMENT-READ = statement only; INFERRED = from names/structure.
Lean indexing is 0-based (lift `i : Fin m`); the text uses j = i+1 throughout.

## P6.S5.R08 (remark, Per-lift ledger) -- Ready C

Lean read:
- `Formalism.BasicNotions.DV.nuRow`, `.kerPlace`, `.srcPar`, `.wSz`, `.SZbK`, `.SZbP`, `.hExpl` (DataDIVDefs.lean 56-92): PROOF-READ (definitions, whole file read).
- `Formalism.BasicNotions.SizeData₂.MAIN` (DataParams₂.lean 232-235): PROOF-READ (definition).

STATEMENT PASS: nuRow = srcPar + wSz - (N(j-1)+N(j)-1-2i')/2 with i'=i-1 gives (E1) of P3.S4.R06 exactly
(srcPar: u_{i'} for i'<k, else -e_{q'} + (t+2-2(s'+1))/2 = -e_{q'+1 (1-based)} + (t-2s')/2); wSz D j τ = e_j(τ) for 1<=j<=m (0 otherwise);
kerPlace = sum_{i'<N(j-1)} phF(nu) - (sum nu)*logOm; MAIN as in P3.S4.R03 (ph = phF, log Ω = logOm). No Lean identifier left.
Content added: the regrouping of h^expl_u(C) of P3.S4.R15 (H) into per-lift contributions Lf_j and the factor m in MAIN(u) (proved from the printed
formulas of P3.S4.R03 and P3.S4.R15; the comparison of (H) with the Lean `hExpl`/`hExpl6` was not re-done here: STATEMENT-READ of the P3 text).

Sketch vs Lean: the sketch ("as in audit 6.12") agrees. The unit is a remark without a theorem (audit 6.12 (b)); "to be moved to the size chapter" not acted on.
Results used not in deps: P3.S4.R03, P3.S4.R06, P3.S4.R15 (the definitions live there); the listed dep P4.S3.R11b is not needed for the printed text.
First Lean root `nuRow` is a definition used by the remark (OK for a remark).

## P6.S5.R11 (theorem) -- Ready C, Split REQUIRED

Root check: the FIRST Lean root `GlobalTheory.HarmModule.harmonicModule_of` is NOT the statement of the unit; it is an input of ingredient (4)
(harmonic module). The statement of the unit is `GlobalTheory.LowRow.AdelC` (second root), proved by
`GlobalTheory.T.adelC_of_parameter_choice_stdV` = `GlobalTheory.LowRowAdel.adelC_of_siegelWeil_of_doubling_alt` -> `GlobalTheory.T.adelicLift_scalar_of_innerProductFormula`
= `GlobalTheory.LowRow.adelC_of_innerProductFormula`. The \Lean line puts AdelC first. Editors: reorder lean_roots.

Lean PROOF-READ (body read, text follows):
- `GlobalTheory.LowRowAdel.adelC_of_siegelWeil_of_doubling_alt` (assembly of the nine ingredients; `_hSWc` unused: the convergent Siegel-Weil hypothesis is NOT used, confirmed).
- `GlobalTheory.LowRow.adelC_of_innerProductFormula`, `exists_isLift_lowC`, `form_key_lowC`, `term_eval_lowC`, `scalar_bound_lowC`, `scalar_of_form_key_lowC`, `inner_HW_lowC`, `exists_covol_lowC`, `exists_frames_lowC` (whole file AdelCOfInnerProductFormula.lean).
- `GlobalTheory.AdelicScalar.scalar_of_form`, `scalar_adjLev`, `form_algebra`, `eq_of_value`, `zeta_eval`, `coef_translate`, `form_of_classSums` (L3, read in full), `form_eq_sum`, `exists_upVec`, `exists_linear_lift`, `pet_eq`, `inner_eq_pet`, `inner_law`.
- `UpperTheory.Mu.numeric_bound`, `GlobalTheory.lamLow_numerical_end` (L15; my derivation reorganises the same inequalities, constants checked: bracket <= 7/4 f n^2 L').
- `GlobalTheory.AdelicScalar.SizeBounds.sizes`, `one_le_b`, `one_le_rdE`, `lam_bounds`, `toNat_floor_le`, `aPl_le`, `aMi_le`, `degAt_le` (L14).
- `GlobalTheory.AdelicScalar.eulerOff_lower`, `dOff_bound`, `dLoc_bound`, `quad_bound`, `abs_quadTerm_le`, `sum_bound`, `two_le_absNorm`, `finrank_E`, `finrank_F_le`, `one_le_dimK`, `hookOf_pos`, `sig_add` (L13 and Step 5).
- `GlobalTheory.LowRow.formalDegreeUpperC_of_hypotheses`, `GlobalTheory.LowRow.formalDeg_div_volU_log_bound`, `volU_ge_inv_pow_of_formalDeg` (L12).
- `GlobalTheory.LowRow.StdMass.massLower_of_stdV` (L11; `card_stab_le` read partially, lines 81-119), `UpperTheory.Mu.host_torsionOrder_le`.
- `GlobalTheory.VolIndex.vol_eq_index_mul_mass` (read; the text derives the same identity via L2 instead of `measure_toReal` -- different but equivalent route, recorded in the text).
- `GlobalTheory.LowRow.CuspLift.liftIsCuspC`, `GlobalTheory.SourceLaw.sourceLevelLaw`, `GlobalTheory.innerProductFormula_of_hypotheses`, `GlobalTheory.FockCoeffImage.fockCoefficientC`,
  `GlobalTheory.LowRowAdel.deltaNorm_all`, `GlobalTheory.LowRow.finiteZetaC_of_finiteZetaL`, `GlobalTheory.FinZeta.finiteZetaL` (first 40 lines): top level only (they define the
  reductions described in the proofs of L4-L10; their sub-lemmas are ledgered).
Lean STATEMENT-READ: `GlobalTheory.LowRow.AdelC` (full), `GlobalTheory.LiftRows.IsLiftDataC`, `ForLiftDataC`, `SourceLevelLawC`, `InnerProductFormulaC`, `FockCoefficientC`,
`LevelIndexNormC`, `GlobalTheory.LowRow.LiftIsCuspC`, `FiniteZetaC`, `FormalDegreeUpperC`, `StdV`, `GlobalTheory.AdelicScalar.DeltaNorm`, `MassLower`, `dLoc`, `dOff`, `eulerOff`, `degAt`,
`upLift`, `petW`, `levW`, `levV`, `Frames`, `IsFrames`, `realMat`, `realElt`, `FinCos`; TwistedLevelValues.lean lines 1-160 (`IsEmbOverK`, `hookOf`, `pW`, `qW`, `aPlAt`, `aMiAt`, `mainTerm`,
`Lp`, `Sizes`, `deltaAtEmb`, `IsLocalLevel`, `datV`, `grpOf`, `chrOf`, `IsLevelVec`, `finS`, `PrimeToHost`, `IsConjChars`, `ptAt`, `IsLift`, `typePart`, `adjLev`); `Formalism.IndefR.Links.HMod`, `.Is`,
`IsMeasDef`, `CoefA`, `CoefA.Is`, `CoefA.ext`, `IsIoW`, `aPl`, `aMi`, `lab`, `labE`, `labLL`; `Formalism.IndefR.Bridge.AdForms`, `adInner`, `IsReps`, `stab`; `Formalism.IndefR.Datum.thetaKO`,
`IsCovolOne`, `nrm2`, `delta`, `deltaAt`, `minorPlus`, `minorMinus`; `Formalism.IndefR.Mult.ipM`, `IsMultIP`, `Mult`, `partFull`, `Hecke₂`, `OffS`; `Formalism.IndefR.Lev.IsMinf`, `IsMeasLevW`, `IsMeasLevDef`;
`Formalism.E.fock`; `Formalism.L2.NTheta.lamAt`; `GlobalTheory.RecordWeightVec.aPl_eq_aPlusQ` (body read); `GlobalTheory.Published.WeilSiegelFormulaUnitary`, `CuspRapidDecay`, `FormalDegreeCompactDual`;
`GlobalTheory.T.thetaInnerProductFormulaDefinite_of_rallisConvergent`, `rallisInnerProduct_convergent_of_weilSiegelFormula`, `inv_integral_sq_discreteSeries_coefficient_compactDual`,
`standardMeasure_unitaryPQ_eq_volume_smul_compactDual`, `formalDegree_div_volume_unitaryGroup_log_bound`, `liftModelParameter_decreasing_halfIntegral_width`, `integral_unitary_matrices_finite_card_le`,
`fockForm_minorProduct_eq_prod_hookProducts`; `GlobalTheory.AdelicScalar.integral_eq_classSum` (body read: calls `integral_eq_classSum_of_hom`, not read), `theta_classSum`;
`GlobalTheory.PrimeSquareSum.summable_absNorm_inv_sq`, `GlobalTheory.exp_neg_le_norm_tprod_one_sub_inv`, `GlobalTheory.tprod_inv_one_sub_pos_and_le_exp`, `UpperTheory.Mu.torsionOrder_le`.

Own arguments (INFERRED as to route; mathematically complete): L2 (class-sum formula: written from scratch; Lean route `integral_eq_classSum_of_hom` not read);
L11 (Kronecker argument for |U(n)(O_E)| <= w^n n! and w_E <= 8 f^2 via phi(w) >= sqrt(w/2); Lean statements read, bodies `integral_unitary_matrices_finite_card_le`,
`TorsionTotientBound.torsionOrder_le` not read); L13 (sum_w N w^{-2} <= [L:Q], elementary product bounds; Lean statements read); the invariance verifications in Step 2 (iii),(vi)
(follow from the statements of L5, (D11) and the definition of phi^sharp; Lean `kernel_law`, `theta_classSum` bodies not read).

STATEMENT PASS (Ready C): AdelC unfolded to: setting (point, host, lift pair (V_j,W_j), hook products, a^± via lamAt/aPl/aMi with the label permutation ℓ_σ = `lab σ`,
H_j(σ) = `mainTerm`, Lp = `Lp`, size condition Sz = `Sizes`), realisation components (R1)-(R5), lift datum (D1)-(D11) = the eleven conjuncts of `IsLiftDataC`
(Core, PrimeToHost, IsEmbOverK, IsLocalLevel, IsConjChars, IsWeilDatumO, IsONBasis, IsLevelVec, PtTheta, CoefA.Is, IsIoW), measured level = `IsMeasDef` (IsMeasLevDef + fundamental domain;
the text keeps only m_V(K G_inf)=1, which is all that L2 uses), Hilbert structure on algebraic forms = `Bridge.IsReps` + `HMod.Is (AdForms) (adInner)`, theta lift = `IsLift`,
type part = `typePart` (comap of `partFull`), adj_l = `adjLev`. NOT unfolded (kept by name, recorded in the Ledger remark): the core conditions `GlobalTheory.Hk3.Core R F` (fields lev, grp, fam,
models, chain, thP), the components of `RealDat` (HW, MW, Wall, θ, ψ, βV, βW, datWp, Q, Pg, ΛV, ΛW, BV, νW, fdW, MW.lam), `Datum.IsWeilDatumO` (Weil datum; referred to P6.S3.R01),
`Datum.IsVacO`, `Datum.IsThetaAt`, `Datum.IsONBasis`, `Lift.PtTheta` (one-level descriptions only), the Hecke operators of `Hecke₂`. RealDat/Face are bundles of Part XIV
(P14.S4.O00b): forward notions in the statement (as flagged in the blueprint note for sibling units); the text refers to P6.S3.R01 (stage data) for the objects instead.

Disagreements sketch vs Lean: (1) first root (above). (2) Sketch says "for each twist prime to the host data"; Lean quantifies over all twist indices t with `PrimeToHost R t` and all
lift data, measured levels and Hilbert structures; conclusion has two parts: existence of a lift (∃ th, IsLift) and, for EVERY th with IsLift, the scalar on each nonzero type part.
(3) The scalar is for th ∘ adjLev with adjLev = |H_l|^{-1} th^*, not th ∘ th^*. (4) The hook products are at the LABELLED places ℓ_σ(ρ) (`lab σ ρ`); at σ_0 the labels are the
identity (`LiftFormsMainTerm.lab_base`, statement read). (5) Lean also requires `∃ L, Nonempty (ParameterChoice' D L)` and `StdV D` (frames orthonormal, lattice = span of frame); both are
hypotheses of the printed theorem. (6) Classical hypotheses of the Lean theorem: CuspRapidDecay (A.6.3), WeilSiegelFormulaUnitary (A.5.4), DoublingMethodLocalZetaIntegrals (A.5.8, used to
get SiegelEisensteinContinuation A.5.3 by `ResidueKilled.sec_of_dm`), UnramifiedDoublingGL (A.5.8), BernsteinZelevinskyFiniteness (A.7.1), FormalDegreeCompactDual (A.6.1);
SiegelWeilUnitaryConvergent is a hypothesis but unused.

Lemmas delivered (Split REQUIRED): L1 scalar_of_form/scalar_adjLev; L2 integral_eq_classSum; L3 form_of_classSums; L4 LiftIsCuspC; L5 SourceLevelLawC; L6 InnerProductFormulaC; L7 FockCoefficientC;
L8 DeltaNorm; L9 FiniteZetaC; L10 LevelIndexNormC; L11 MassLower; L12 FormalDegreeUpperC; L13 Euler factor bounds; L14 SizeBounds.sizes; L15 numeric_bound. Labels res:P6.S5.R11.L1 ... L15.
Editors: these need numbering and an order check (all are proved in Lean before AdelC).

Results used not in deps: A.6.3, A.5.3, A.5.8 (both forms), A.7.1, A.6.1, P5.S2.R08a (finite class sets, mass), P5.S2.R01 (corner minors), P6.S3.R01 (stage data), P4.S4.R00a, P3.S4.R01,
P3.S4.R02, P3.S4.R03, P3.S4.R15, P2.S4.R01b. Listed deps used: P4.S3.R11 (form of A.5.4), P4.S3.R13a, P4.S3.R13b, A.5.4.

Ledger entries (also printed in Remark rem:P6.S5.R11.ledger):
- (L4) `GlobalTheory.DefLift.ThetaMap.exists_member` + hypotheses `GlobalTheory.T.liftModel_holomorphic_overReflexField`, `GlobalTheory.T.lowering_part_kills_fock_product_minors`,
  `GlobalTheory.PrincipalLevelFock.levW_fix_ptAt`, `GlobalTheory.T.levelFockVector_heisenbergAverage_isotropic_eq_zero` (dom of liftIsCuspC: 16).
- (L5) `GlobalTheory.SourceLaw.om_src_law`, `GlobalTheory.FiniteFock.om_pureTensorO_of_finite`; inputs `GlobalTheory.SingleBlock.localIntegralSingleBlock` (61), `GlobalTheory.PlaceTensor.placeModels` (99).
- (L6) `GlobalTheory.T.rallisInnerProduct_convergent_of_weilSiegelFormula` (25), `GlobalTheory.T.thetaInnerProductFormulaDefinite_of_rallisConvergent` (26), `ResidueKilled.sec_of_dm`.
- (L7) `GlobalTheory.T.thetaLiftDatum_isNonzeroFockVacuum`, `GlobalTheory.T.jointHarmonics_lowest_KType_coefficient_real`, `GlobalTheory.T.fockMatrixCoefficient_splits_real_finite_factors`,
  `GlobalTheory.HarmModule.harmonicModule_of` (197; TRACING QUEUE items `GlobalTheory.T.lowestKType_of_irreducible_generated_module`, `GlobalTheory.HarmModule.exists_lowest`, and
  `HarmModule.globalize`, `harmonicMinorProductDelta_mem_highestWeight_second`, `harmonicMinorProductDelta_extremal_first_member`; inputs `FockDecay.harmonicDecay`, `CartanInt.coshIntegral`). NOT traced in this pass.
- (L8) `GlobalTheory.T.fockForm_minorProduct_eq_prod_hookProducts` (75).
- (L9) `GlobalTheory.FinZeta.finiteZetaL` (124) and `GlobalTheory.LowRow.ZetaProd.zetaParams`, `norm_zetaParams_le`, `eulerOff_zetaParams`.
- (L10) `GlobalTheory.LevelIndex.levelIndexNormC` (105).
- (L12) `GlobalTheory.T.liftModelParameter_decreasing_halfIntegral_width` (7); `GlobalTheory.LowRow.CompactDualScale.isMinf_eq_volU_smul_cd` (3).
- (S1) `GlobalTheory.LowRow.integrableOn_isLift_lowC` / `integrableOn_lift`; `GlobalTheory.AdelicScalar.kernel_law`, `theta_classSum`, `inner_law`.
Status: the assembly (Steps 1-5), the constant bookkeeping into 8 f n_V^2 log(b rd_E g0 g1 n_V) (old outline: "not traced") and L1-L3, L11, L13-L15 are PROOF-READ and complete;
L12 complete modulo (L12); L4-L10 are reductions to ledgered sub-lemmas.

## P6.S5.R12 (theorem) -- Ready A

Root check: the FIRST Lean root `GlobalTheory.T.conjugatesOfRationalThetaLift_from_characterisation` is NOT the statement (it is the Galois input ConjRatLift5, dom 618);
the statement is `GlobalTheory.BigTop.LambdaLowerBound₂` (second root) with `Formalism.L2.Indef.IndefData.L6`. \Lean line puts LambdaLowerBound₂ first. Editors: reorder.

Lean PROOF-READ: `GlobalTheory.BigTop.LambdaLowerBound₂` (def), `GlobalTheory.BigTop.EventuallyAtPoints`, `Formalism.L2.Indef.IndefData.L6`, `Formalism.L2.Indef.IndefNum` (structure),
`GlobalTheory.BigTop.lamLow_of_hypotheses_alt_alt`, `GlobalTheory.T.finiteness_inputs_real_data_three_alt`, `GlobalTheory.LowRow.lamLow_closing_alt`,
`GlobalTheory.T.liftEigenvalueLowerBound_of_weakCharacterisation`, `GlobalTheory.LowRow.lamLow_of_weak`, `Formalism.MainNotions.DIV.closed_Csz_ge`, `GlobalTheory.LowRow.weightSizes_along`,
`GlobalTheory.LowRow.primeToHost_base`, `GlobalTheory.T.hookLogSum_sub_sizeTerm_le_lowerBound`, `GlobalTheory.LowMainTerm.main_le_lowB`, `sum_logHook_eq`, `hook_term`, `logHook_congr`,
`GlobalTheory.BigOn.lowB`, `LowTop`, `LowForm`, `GlobalTheory.LiftLower.hookPlus`, `GlobalTheory.LowTopCore.lowTop_ofCore`, `scalar_on_part_ofCore`, `scalar_of_lift_ofCore`,
`exists_lift_ofCore`, `isLift_of_ofCore`, `isConjChars_base_ofCore`, `isLevelVec_base_ofCore`, `chr_base_ofCore`, `GlobalTheory.LowTopBound.hookPlus_le_mainTerm`,
`GlobalTheory.LowRow.l6m_le_log_lam3_base_place`, `GlobalTheory.LowOff.l6m_le_log_lam3_other_places`, `le_log_of_inner_eq`, `partAt_iff`, `GlobalTheory.LowForm.lowForm_six` (top level),
`Formalism.IndefR.BaseLiftsPackageOfPrimitiveLinks` lines 40-110 (`PPos`, `PThmA`).
STATEMENT-READ: `GlobalTheory.mul_norm_sq_le_norm_adjoint_sq_of_spanning_parts`, `GlobalTheory.LowTopBound.le_eigenvalue`, `scalar_of_ne_bot` (the text proves both linear-algebra facts directly),
`GlobalTheory.T.splitPart_baseLinks_of_primitiveRows` (prover `baseLinks_of_prims` not read), `GlobalTheory.T.principalLevel_eigenparts_and_conjugate_characters`, `GlobalTheory.ShNums.size_rel`,
`GlobalTheory.Ggeo.bT_le_five_quarters`, `GlobalTheory.IndefiniteRowSideFullHecke.LiftFormsMainTerm.lab_base`, `GlobalTheory.BigTop.FamHyp`, `GlobalTheory.BigTop.PtAt` fields and
`PointConditions'`, `CompatibilityConditions`, `RealisedCondition` (field names only).

Sketch vs Lean: agrees; precisions: (1) ℓ_j = l6 = l6m - C*0 with l6m = sum_ρ logHook(a+_{j,ρ}) - C_sz f n_V^2 Lp (definitional, since the proof feeds the hookLogSum lemma as the proof of
l6m <= lowB); so ℓ_j <= lowB_j requires C_sz >= 8, which is exactly what `closed_Csz_ge FamHyp 8` supplies. (2) The conventions λ = exp(ℓ_j) on empty parts (clauses `scal.abs0`, `scal.abs` of
the weak characterisation) are part of the statement. (3) The class FamHyp plays no role in the proof (closedness of C_sz>=8 holds on every class).
(4) Sketch's "for large x along every admissible family" = closed on FamHyp of an EventuallyAtPoints property.

Results used not in deps: P3.S4.R05 (level prime sizes), P3.S4.R15 (a+ and Hook), P6.S5.R11.L14, C.3 (d). Deps P4.S3.R11d, P5.S2.R11, P5.S2.R16, P5.S2.R17, A.4.3, A.8.5, A.9.7 are not used
in the printed text: they sit inside the ledgered Galois transport (ConjRatLift5, 618 declarations) and inside R11's ledgered ingredients (INFERRED from the index; not checked).

Ledger entries (also printed in Remark rem:P6.S5.R12.ledger):
- (R12) bound (eq. lowform) at v != v0: `GlobalTheory.T.rationalLift_lowerBound_off_basePlace` = `GlobalTheory.LowForm.lowForm_six` (32: `lowForm_of_emb_six`, `lower_overK_six`), with hypothesis
  supplied by `GlobalTheory.T.conjugatesOfRationalThetaLift_from_characterisation` (618).
- (P) `GlobalTheory.T.splitPart_baseLinks_of_primitiveRows` (body of prover not read), `GlobalTheory.T.principalLevel_eigenparts_and_conjugate_characters`, `GlobalTheory.ShNums.size_rel`,
  `GlobalTheory.Ggeo.bT_le_five_quarters` (statements used).
- (F) realised points / point conditions / lift eigenvalues are Part XIV bundles (forward notions; blueprint note flags P9.S6.R01, P9.S4.R01, P13.S1.R03).

## Build

`python build_section.py P6_S5_b.tex --name P6_S5_b`: OK, 21 pages, 0 undefined control sequences, 0 multiply defined labels; 49 undefined references, all to results of other
sections (A.5.3, A.5.4, A.5.8, A.6.1, A.6.3, A.7.1, P2.S4.R01b, P3.S4.R01, P3.S4.R02, P3.S4.R03, P3.S4.R05, P3.S4.R06, P3.S4.R15, P4.S3.R11, P4.S3.R13a, P4.S3.R13b, P4.S4.R00a,
P5.S2.R01, P5.S2.R08a, P6.S3.R01); 11 overfull boxes, max 23pt (inline formulas).

Page count reported by the harness: 21.

## REVIEW RESPONSES (referee P6_S5_b; findings as numbered in reviews/P6_S5_b.review.md)

- M1 (core conditions / realisation datum undefined, forward Part XIV): partly fixed. The setting and the last paragraph of rem:P6.S5.R11.ledger now say that these are forward notions, name the six conditions of Hk3.Core (lev, grp, fam, models, chain, thP), and state that the theorem is precise only relative to them. NOT unfolded: this needs the RealDat statement pass of Part XIV.
- M2 ((D8) level vector imprecise): fixed. Rewritten after IsLevelVec = IsVacO ∧ ∃ idempotent sum 𝖾 on P_g∪Q, IsThetaAt (for every 𝖾-place model T on φ°, φ = T(h)), with h(Z) = 1[𝖾Z=Z, Z♮ integral]·ω_G·ω_Q of the reduction of Z♮ = β_V⁻¹G_V⁻¹ᵗZ̄G_Wβ_W (frMapAdj, IsHalf, IsIntM read; STATEMENT-READ), referred to P6.S3.R01 (9).
- M3 (Step 1 linearity gap): fixed. Choose y_i for a basis of H_V and extend linearly, as in exists_linear_lift / exists_linear_section (PROOF-READ).
- M4 (L8 ledgered although it is P5.S2.R06; antitonicity unproved): fixed. L8 now cites P5.S2.R06 (first root fockForm_minorProduct_eq_prod_hookProducts) with p=s⁺, q=s⁻, s⁺+s⁻=r≤n_V. Antitonicity is proved from P3.S4.R01 (a), following lift_rows_antitone / lam_step (PROOF-READ). Ledger entry (L8) removed; the ledger intro was updated.
- M5 (L4–L7, L9, L10 ledgered; tracing queue untraced): not repaired. The ledger now says explicitly that the tracing queue (lowestKType_of_irreducible_generated_module, exists_lowest) was not traced.
- m1 (R08 \Lean line SZbK): fixed. Replaced by kernelPlaceMeanBound, L6lo, hExpl6, and the proof of (c) names the two per-lift summands.
- m2 (R08 ph convention): fixed. log y = log|y| (y≠0), log 0 = 0 is stated.
- m3 ((R4) Petersson product existence): fixed. The 0-convention of ipM is stated, together with the x+y existence argument (isMultiplicityInner_of_model, PROOF-READ).
- m4 (ℓ_{σ0} = id unproved): fixed. Argument from labE_base, the injectivity of τ ↦ g_τ and xi_zero_im_pos (lab_base PROOF-READ).
- m5 (Macdonald citation): fixed. Now cites P5.S2.R06 (Frobenius form; hookOf_pos_log).
- m6 ((D5) wording): fixed. Explicit formula after IsGalConj / twVal.
- m7 (fixed-letter reuse): fixed for L1 (a,E → λ_0,z_0), L15 (n,E → 𝗇,𝒵), the Euler product E^S → 𝓔^S, the variable on U(s⁺,s⁻) b → υ, the basis b_κ → w_ι, the divisor list d → 𝐝, the Euler factors d_v,d^S,d_O,d_S → 𝔡, the group elements k,u → ϰ (L2, Step 2, Step 5), and Step 4 a → λ_0. Not changed: x for vectors of H_V and coset representatives.
- m8 (κ double meaning in L3): fixed. The basis index is now ι (L3 and Steps 2–4).
- m9 (L3 extra linearity hypothesis): fixed. Removed (form_of_classSums has none).
- m10 (L2 extra measurability hypothesis): fixed. Removed; the proof notes that Φ is locally constant.
- m11 (L9 special case): fixed. Introduced Mult_j(σ)[c] (= partFull); L9 quantifies U_1 over it, and the type part is defined as its pullback by e_W.
- m12 (L15 \Lean line): fixed. Removed lamLow_numerical_end, whose statement differs.
- m13 (R12 (Λ) attribution): fixed. The text now says they are supplied by the scalar clauses of the characterisation carried by p (IsScal: lam0, abs0, off, abs) together with the primitivity rows (STATEMENT-READ).
- m14 (R12 x double meaning): fixed. The rational vector is now z in (Λ2) and in the proof.
- m15 (R12 a⁺ positivity): fixed. Explicit entries, integrality (t odd), non-increase (proof of L8), last entry e_j−b_j−(t+1)/2 ≥ 1 (consistent with rows_sizes, statement read).
- m16 (R12 idempotent unsourced, ε clash): fixed. Renamed ϖ; ledger (P) now cites lowTop_ofCore (body read: thP.thG, eC_idem, adjoint_idem).
- Build after repair: build_section.py --name P6_S5_b gives OK, 22 pages, 0 undefined control sequences, 0 multiply defined labels, undefined references to other sections only.

## CLOSURE (closing editor, job P6_S5_b, 2026-11-30)

Ledger remarks before: 2 (rem:P6.S5.R11.ledger, rem:P6.S5.R12.ledger). res:P6.S5.R08 ("Per-lift ledger") is a numbered remark whose blueprint title contains the word; it is not a Ledger remark and is unchanged (Appendix D, P16_S15, already lists it as such). Ledger remarks after: 2, one per result, each rewritten to say only what remains.

### Items of rem:P6.S5.R11.ledger

- (L4) cuspidality of the theta lift. Kind (4): proof of res:P6.S5.R11.L4 written in five steps (analytic properties of the definite lift; K_W-invariance and K-equivariance; holomorphy via mixed Laplacians killing delta and (D11); vanishing of constant terms via the Heisenberg average of the level vector at a level place, the Heisenberg invariance of transvection integrals, and centrality of Z_xi in N_{Y0}; the multiplicity map via the correspondence between holomorphic-type functions and holomorphic discrete series vectors). Lean: PROOF-READ GlobalTheory.LowRow.CuspLift.liftIsCuspC, GlobalTheory.DefLift.ThetaMap.exists_extension, GlobalTheory.DefLiftCusp.zcusp_lift, GlobalTheory.TransvCusp.isCuspFun_of_zCusp, GlobalTheory.LevelSupport.sum_heisO_along_eq_zero_level, GlobalTheory.LevelSupport.exists_sum_heisO_eq_zero (body, first half), GlobalTheory.LevelSupport.exists_sum_zero (statement and first lines), GlobalTheory.TransvConst.constantTerm_heisO_along (skimmed: average along xi⊗y and Heisenberg invariance), GlobalTheory.BackForm.exists_multMap (skimmed: realisation in the right regular representation). STATEMENT-READ: GlobalTheory.DefLift.ThetaMap.exists_member, GlobalTheory.T.thetaLift_definite_constantTerm_eq_zero, GlobalTheory.T.levelFockVector_heisenbergAverage_isotropic_eq_zero, GlobalTheory.T.integral_om_heisO_along_eq_integral_om, GlobalTheory.T.liftModel_holomorphic_overReflexField, GlobalTheory.T.lowering_part_kills_fock_product_minors, GlobalTheory.T.mixed_laplacian_kills_product_of_minors, GlobalTheory.T.lowestKType_values_killed_by_loweringPart, GlobalTheory.T.holomorphicDiscreteSeries_lowestKType_smooth_irreducible, GlobalTheory.T.definiteThetaLift_continuous_invariant_hasDerivAt, GlobalTheory.T.thetaLift_definite_smooth_moderate_growth_annihilated, GlobalTheory.T.bounded_of_smooth_cuspidal_uniform_moderate, GlobalTheory.T.holomorphicType_at_extremal_of_kEquivariant_loweringKilled, GlobalTheory.T.boundedHolomorphicForm_eq_multiplicitySpace_value, GlobalTheory.PrincipalLevelFock.levW_fix_ptAt, GlobalTheory.IndefiniteRowSideFullHecke.VectorLevelCharacters.principalLevelCharacter_eq_one (body read), GlobalTheory.ThetaIntegrand.form_continuous (body read). The text does not claim where the definiteness of V enters the transvection average (not traced).
- (L5) source level law. Kind (4): proof written in four steps (vacuum law; law of the level weight; transport through e-place models: T' = c0^{-1} Weil(kappa,1) T(h((kappa,1)·)) is again a place model; character bookkeeping det = det A det D). To make the statement precise, (R5) now defines K_V(xi,l,vartheta) = Lev(beta_V, L_V) and chi_V = chi_{L_V} with L_V = (1, P_g, Q(xi), l, (vartheta_P), (vartheta_P)) of P6.S3.R01 (3), with the explicit block description (read off datV: s = 1, cg = m, xq = m; dBlk index 1 = the t-block). Lean: PROOF-READ GlobalTheory.SourceLaw.sourceLevelLaw, GlobalTheory.SourceLaw.om_src_law (whole body, including the final bookkeeping), GlobalTheory.IndefiniteRowSideFullHecke.TwistedLevelValues.datV (definition). STATEMENT-READ: GlobalTheory.StepVecLaw.om_vac, GlobalTheory.T.weilRep_theta_datum_half_eq_smul, GlobalTheory.SourceLaw.levelDatum_target_under_sourceLevel_element, GlobalTheory.T.conjugatedThetaCharacters_restriction_ramification, GlobalTheory.FiniteFock.om_pureTensorO_of_finite. The place-model argument of step (iii) is my reconstruction of the proof of weilRep_theta_datum_half_eq_smul from its statement (checked: omega(g,h)f = (c c')f when Phi(act(g^-1,h^-1)x) = c' Phi(x)); its body was not read.
- (L6) inner product formula. Kind (4) with classical inputs: Step 1 is Rallis' inner product formula in Weil's convergent range (rk B > 2 rk A), proved in the formalization from A.6.3, A.5.4, A.5.3 by seesaw (A.5.12 (b)(ii)), Fubini, Weil's formula (P4.S3.R11), the doubling basic identity (P4.S3.R13a, A.5.8) and the identification of the Siegel-Weil section on the doubling embedding with the matrix coefficient; Step 2 specialises and decomposes G_W(A) into K_W-cosets. The normalisation of m_W (core condition models.nuW: IsMeasLev for K_W with standard measures, for every frame, AllSome) is now stated before L4. A.5.9 (a) covers only rk B <= 2 rk A, so it is not cited for this range (GlobalTheory.Published.RallisInnerProductConvergent read). Lean: PROOF-READ GlobalTheory.innerProductFormula_of_hypotheses, GlobalTheory.Proof.Corev.convergent_both_orientations, GlobalTheory.Core.Rk.IP.innerProduct_convergent_conj, GlobalTheory.Core.Rk.IP.innerProduct_convergent, GlobalTheory.IPFConv.innerProductFormulaC_of_convergent; definitions GlobalTheory.IndefiniteRowSideFullHecke.SphericalVolumeLift.Convergent, Formalism.IndefR.Lev.IsMeasLev, IsMeasLevW, Formalism.MainNotions.GlobalTheoryTheory.GenusMassVolumes.AllSome, Formalism.IndefR.Links.RealDat.models_νW. STATEMENT-READ: GlobalTheory.T.rallisInnerProduct_convergent_of_weilSiegelFormula, GlobalTheory.T.thetaInnerProductFormulaDefinite_of_rallisConvergent, GlobalTheory.T.unitary_theta_innerProduct_formula_convergent_range, GlobalTheory.T.seesaw_fubini_two_lifts_moderate_growth_kernels, GlobalTheory.T.siegelWeilSection_doubling_eq_matrixCoefficient, GlobalTheory.T.integral_unitaryAdelic_eq_sum_finiteCosets_realIntegrals, GlobalTheory.T.petersson_principal_level_continuous_right_invariant, GlobalTheory.T.thetaDatum_fockVectors_areFockVectors, GlobalTheory.T.liftPair_positiveDefinite_wittIndexZero_cartan, GlobalTheory.T.principalLevel_fixes_fockVectors_finiteDatum.
- (L7) Fock matrix coefficient. Kind (4): proof written in six steps (finite/archimedean factorisation; holomorphic type at an extremal vector; uniqueness of holomorphic coefficients with the torus law: big cell x0 n b, torus conjugation, Taylor series, identity theorem; propagation over the lowest K-type; Schur in the coefficient variable; Fock isometry of pure tensors). Finding: the harmonic module theorem (GlobalTheory.HarmModule.harmonicModule_of, 197 declarations, containing the blueprint's tracing queue lowestKType_of_irreducible_generated_module, exists_lowest) is a hypothesis of GlobalTheory.FockCoeffImage.fockCoefficientC passed to GlobalTheory.FockCoefReal.fock_coef_real, whose first binder is the anonymous `_` (unused). So L7 does not depend on it; the tracing queue is not needed. Lean: PROOF-READ GlobalTheory.FockCoeffImage.fockCoefficientC, GlobalTheory.FockCoefReal.fock_coef_real, GlobalTheory.RawLift.FockPair.coef_one_vector, GlobalTheory.RawLift.FockCoef.coef_eq, GlobalTheory.HolDict.InterpolationCoefficientsInL2.eq_const_mul, GlobalTheory.HolDict.Uniq.eq_zero_of_torus_law (lines 228-270 of 400: Gram-Schmidt decomposition x = u x0 b, the torus law for P), definitions HolFn, HolSec. STATEMENT-READ: GlobalTheory.T.jointHarmonics_lowest_KType_coefficient_real, GlobalTheory.T.fockCoefficient_eq_const_mul_lowestKTypeCoefficient, GlobalTheory.T.thetaLiftPairing_lowestWeight_schur_polarisation, GlobalTheory.T.harmonicFockVectors_killed_by_lowering_adaptedBasis, GlobalTheory.T.mixed_laplacian_kills_product_of_minors, GlobalTheory.T.fockMatrixCoefficient_splits_real_finite_factors, GlobalTheory.T.discreteSeriesModel_holomorphic_positiveSignsFirst, GlobalTheory.T.thetaLiftDatum_isNonzeroFockVacuum, GlobalTheory.RawLift.FockCoef.holAd_coef, GlobalTheory.FockIsometry.ipO_pureTensorO, GlobalTheory.IndefiniteRowSideFullHecke.MatrixMinorProducts.HarmonicModule (definition). INFERRED: the Taylor-series mechanism of Step 3 is my description of eq_zero_of_torus_law / local_zero (structure read: torus law of P, local vanishing near x0, identity theorem on the connected domain frDoms); local_zero (10 declarations) not read.
- (L9) finite zeta integral. Kind (4) with classical inputs A.6.3, A.7.1, A.5.8 / P4.S3.R13b: proof written in four steps (Satake parameters and z_{w,a} = beta chi_mu(w)^{-1} Nw^{-s0}; J-invariance, support in the saturation, unramified factorisation of the coefficient; local sums = L_v/d_v; Euler product over cosets and passage to K-cosets with index |H_l|). Lean: PROOF-READ GlobalTheory.FinZeta.finiteZetaL, GlobalTheory.FinZeta.zeta_sum, GlobalTheory.LowRow.finiteZetaC_of_finiteZetaL, GlobalTheory.LowRow.ZetaProd.zetaParams (definition). STATEMENT-READ: GlobalTheory.T.principalLevel_relIndex_liftLevel_eq_card, GlobalTheory.T.datumLevel_hyperspecial_off_finite_places, GlobalTheory.T.exists_satake_parameters_bounded_eigenfunction, GlobalTheory.LowRow.ZetaProd.norm_zetaParams_le, GlobalTheory.LowRow.ZetaProd.eulerOff_zetaParams, GlobalTheory.T.finiteLevelDatumVector_transforms_by_levelCharacter, GlobalTheory.T.thetaTranslate_orthogonal_of_support_moved_off, GlobalTheory.T.mem_level_of_levelDatum_ne_zero_translate, GlobalTheory.T.weilMatrixCoefficient_vacua_unramifiedPlace, GlobalTheory.T.weilOperator_keeps_latticeVacuum_of_trivialAt, GlobalTheory.T.boundedAutomorphicRightTranslation_unitarisable_bounded, GlobalTheory.T.hasSum_localSphericalZeta_unramified, GlobalTheory.T.hasSum_unramifiedZetaSum_unitary_inert, GlobalTheory.T.localZetaSums_absolutely_convergent_uniform, GlobalTheory.T.hasSum_cosets_eulerProduct_alt, GlobalTheory.T.hasProd_localTwistedLFactor_div_unitaryLocalFactor, GlobalTheory.T.hasSum_cosets_smaller_level_relIndex_mul_alt.
- (L10) level index times Schwartz norm. Kind (4): proof written (K_xi in K_0; splitting and disjointness of the places; index = product of parabolic indices; finite Plancherel formula for the e-place model: phi_z = T(1_{x_z+ker red}) orthogonal, of equal norm, summing to the vacuum; |w_P| = indicator of (lower block 0, upper block in H_P); product = prod (1 - q^{-i}) = d_v^{-1}). Lean: PROOF-READ GlobalTheory.LevelIndex.levelIndexNormC, GlobalTheory.LevelVecNorm.levelVector_squareNorm_eq_prod_localVolumes_alt, GlobalTheory.PlancherelHalf.normSq_thetaAt_halfProd (whole body), GlobalTheory.PlancherelHalf.norm_sq_product_extension_matrix_family_sum, GlobalTheory.LevelVecNorm.suppInd (definition). STATEMENT-READ: GlobalTheory.T.levelVector_squareNorm_eq_prod_localVolumes, GlobalTheory.T.relIndex_level_selfDual_stabilizer_eq_prod_local, GlobalTheory.T.card_GL_div_parabolic_index_finiteField, GlobalTheory.T.levelAndTwistPlaces_split_distinct, GlobalTheory.T.normSq_productDatumTheta_conjugateHalf, GlobalTheory.T.norm_finiteThetaDatum_eq_indicator_product, GlobalTheory.T.lowerZeroUpperBlockIndicator_sq_sum_eq_card, GlobalTheory.T.level_le_stabilizer_selfDual_lattice_frame, GlobalTheory.T.exists_dual_half_lattice_detecting_character. The finite Plancherel argument follows the hypotheses passed to finite_plancherel_schrodinger_intertwiner_alt in normSq_thetaAt_halfProd (that lemma's body not read).
- (L12) width bound and normalisation. Kind (4) for (i) (written: entries of lambda are the varsigma^+ at ell_sigma(rho); integrality, r odd by P2.S4.R01b; floor estimates; case j = m via P3.S4.R01 (a)); kind (2) inside (ii) (volume of U(r), Macdonald 1980, proved in the formalization: omegaDensity_main, 71 declarations). The standard Haar measure m_rho is now defined (density 2^{-r(r-1)/2} at the identity relative to the self-dual Lebesgue measure; read from Formalism.IndefR.Lev.IsMinf, Formalism.BasicNotions.OmegaDensity, Formalism.L2.Theta.minfDensity). Lean: PROOF-READ GlobalTheory.LowRow.lam_par_width, GlobalTheory.LowRow.ParWidth.width_le, mem_holPar_kapW, lamAt_anti, GlobalTheory.LowRow.CompactDualScale.isMinf_eq_volU_smul_cd, Formalism.L2.NTheta.lamAt, holPar, ReciprocityTheory.ChartRestriction.DS.volU. STATEMENT-READ: GlobalTheory.T.liftModelParameter_decreasing_halfIntegral_width, ReciprocityTheory.ChartRestriction.DS.PolarCoordinateComparison.omegaDensity_main, Formalism.IndefR.Eqv.MU.isMinf_exists, Formalism.IndefR.Eqv.MU.isMinf_unique, Formalism.IndefR.Links.parAt (signature; its if-branch read from the use in lam_par_width).
- (S1) integrability of the theta integrands and invariance checks in R11. Kind (3): pointers in Step 1 and Step 2 (iii), (vii). Lean: PROOF-READ GlobalTheory.LowRow.integrableOn_isLift_lowC, GlobalTheory.AdelicScalar.integrableOn_lift, GlobalTheory.DefiniteQuotient.integrableOn_theta (compact quotient, continuous invariant integrand), GlobalTheory.AdelicScalar.kernel_law, theta_classSum, inner_law.
- (Core) the core conditions (D1) of the realisation datum. Kind (5): STILL OPEN. Checked: no unit of the paper defines them (P14.S4.O00b and P14.S4.D07a describe the bundle and the real datum to the first level only; P6_S5_a's ledger asks for the same defining unit). Lean: STATEMENT-READ GlobalTheory.Hk3.Core (six fields), Formalism.IndefR.Links.RealDat.IsModels (21 fields), models_νW; namespace sizes by rhq sql: Formalism.IndefR.Links.RealDat.% 238 declarations, GlobalTheory.Hk3.% 625. Action: the setting now cites P14.S4.O00b (b), P14.S4.D07a for the realisation datum and face and states the consequences used; the Ledger remark is rewritten to this item alone.

### Items of rem:P6.S5.R12.ledger

- (R12) the bound (eq:P6S5R12.lowform) off the base place. Kind (5): STILL OPEN; remark rewritten with the reduction read at top level. Lean: PROOF-READ (top level) GlobalTheory.LowForm.lowForm_six, GlobalTheory.LowForm.lower_overK_six, GlobalTheory.LowRow.GalOut (definition); STATEMENT-READ GlobalTheory.T.conjugatesOfRationalThetaLift_from_characterisation (dominated subtree 618).
- (P) derivations from the point conditions, the spanning by type parts, theta_j = varpi o theta^sharp, size relations, b_t <= 5/4 b'. Kind (3), with a two-sentence argument for the spanning (commuting family stable under adjoints, simultaneously diagonalisable). Lean: PROOF-READ GlobalTheory.PrincipalDecomp.mult_le_of_parts, GlobalTheory.Ggeo.bT_le_five_quarters, GlobalTheory.ShNums.size_rel (statement; proof tail), GlobalTheory.LowTopCore.lowTop_ofCore (earlier pass); STATEMENT-READ GlobalTheory.T.splitPart_baseLinks_of_primitiveRows, GlobalTheory.LowRow.primeToHost_base, GlobalTheory.T.principalLevel_eigenparts_and_conjugate_characters.
- (F) realised points, point conditions, lift eigenvalues. Kind (1): now cited in the statement of R12: points and point conditions res:P14.S4.R14b (its \Lean line contains GlobalTheory.BigTop.PtAt.PointConditions', whose seventeen fields I read and matched with (P1)-(P17)); lift eigenvalues as the numbers lambda_j(tau,varpi,v) of the indefinite data of the realisation, res:P14.S4.O00b (a), (b). That C_hyp plays no role is already in the proof ("closed on every class").

### Other repairs

- Wrong item numbers: the file cited P6.S3.R01 (9) for the lattice vacuum, the e-place models and the weights omega_G, omega_Q; these are item (10) (step vectors) of P6.S3.R01, item (9) being the Fock operators. Corrected (three citations in (D8)).
- Referee finding M5 (L4-L7, L9, L10 ledgered) is repaired by the proofs above. M1 (core conditions) remains as the single Ledger item of R11.
- All 96 \LeanRef names were checked to exist in the declaration index (rhq sql). All \cref targets are in the file or in label_index.tsv.

### Build

python build_section.py ... --name P6_S5_b_close: OK, 29 pages (22 before), 0 undefined control sequences, 0 multiply defined labels, 82 undefined references, all to labels of other files present in label_index.tsv; 6 overfull boxes > 10pt (max 23pt). Proof environments now start with \sloppy, and \allowbreak{} is inserted after the dots and underscores of the \LeanRef names, as in other files.

## DELEGATED TO THE FORMALIZATION (new pointers of this closure)

Format: declaration; reading; why routine (or: entry point followed / classical result proved in the formalization).
- Formalism.IndefR.Eqv.MU.isMinf_exists; STATEMENT-READ; existence of a Haar measure with prescribed density at 1 (smooth positive density of a Haar measure in a chart).
- Formalism.IndefR.Eqv.MU.isMinf_unique; STATEMENT-READ; Haar measures with equal density coincide.
- Formalism.IndefR.Links.parAt; STATEMENT-READ (definition, branch read from its use); definition of the model parameter.
- GlobalTheory.LowRow.lam_par_width, GlobalTheory.LowRow.ParWidth.width_le, GlobalTheory.LowRow.ParWidth.mem_holPar_kapW; PROOF-READ; entry point followed / floor arithmetic.
- GlobalTheory.LowRow.CompactDualScale.isMinf_eq_volU_smul_cd; PROOF-READ; entry point followed (density comparison).
- ReciprocityTheory.ChartRestriction.DS.PolarCoordinateComparison.omegaDensity_main; STATEMENT-READ; classical volume of U(N), proved in the formalization (named in the text as classical).
- GlobalTheory.DefLift.ThetaMap.exists_member, GlobalTheory.LowRow.CuspLift.liftIsCuspC; STATEMENT-READ / PROOF-READ; entry points followed.
- GlobalTheory.T.definiteThetaLift_continuous_invariant_hasDerivAt, GlobalTheory.T.thetaLift_definite_smooth_moderate_growth_annihilated, GlobalTheory.ThetaIntegrand.form_continuous; STATEMENT-READ (last: PROOF-READ); continuity, invariance, differentiation under the integral over a compact quotient.
- GlobalTheory.PrincipalLevelFock.levW_fix_ptAt, GlobalTheory.IndefiniteRowSideFullHecke.VectorLevelCharacters.principalLevelCharacter_eq_one; STATEMENT-READ / PROOF-READ; the principal level fixes the pure tensors; extension of the trivial character is trivial.
- GlobalTheory.T.liftModel_holomorphic_overReflexField, GlobalTheory.T.holomorphicDiscreteSeries_lowestKType_smooth_irreducible; STATEMENT-READ; holomorphic shape of the lift model over K and the A.6.1 (f)(i) properties of its lowest K-type.
- GlobalTheory.T.mixed_laplacian_kills_product_of_minors; STATEMENT-READ; direct computation on products of corner minors (1 declaration).
- GlobalTheory.T.lowering_part_kills_fock_product_minors, GlobalTheory.T.lowestKType_values_killed_by_loweringPart; STATEMENT-READ; p^- as second-order operators in an adapted basis; propagation by K-equivariance.
- GlobalTheory.LevelSupport.sum_heisO_along_eq_zero_level; PROOF-READ; character-sum argument written in the text; the pointer covers the transport through Weil(h,g).
- GlobalTheory.TransvConst.constantTerm_heisO_along; skimmed; Heisenberg invariance of the transvection average (idea in the text).
- GlobalTheory.DefLiftCusp.zcusp_lift, GlobalTheory.TransvCusp.isCuspFun_of_zCusp; PROOF-READ; Fubini with bounded integrand; Z_xi central in N_{Y0}.
- GlobalTheory.T.bounded_of_smooth_cuspidal_uniform_moderate; STATEMENT-READ; rapid decay (A.6.3) gives boundedness.
- GlobalTheory.T.holomorphicType_at_extremal_of_kEquivariant_loweringKilled; STATEMENT-READ; unfolding of "holomorphic type" (1 declaration).
- GlobalTheory.T.boundedHolomorphicForm_eq_multiplicitySpace_value; STATEMENT-READ (prover skimmed, 64 declarations); classical correspondence holomorphic-type functions / holomorphic discrete series vectors, named as classical in the text.
- GlobalTheory.DefLift.ThetaMap.exists_extension; PROOF-READ; extension from the extremal vector by irreducibility of the lowest K-type.
- GlobalTheory.FiniteFock.om_pureTensorO_of_finite; STATEMENT-READ; finite Weil operators commute with the archimedean Fock operators.
- GlobalTheory.SourceLaw.om_src_law; PROOF-READ; entry point followed.
- GlobalTheory.StepVecLaw.om_vac, GlobalTheory.T.conjugatedThetaCharacters_restriction_ramification; STATEMENT-READ; lattice stabilisers act on the lattice vacuum through the splitting characters of the determinant; restriction of the characters at P_g u Q.
- GlobalTheory.SourceLaw.levelDatum_target_under_sourceLevel_element; STATEMENT-READ; block-triangular bookkeeping of the level weight (formula printed).
- GlobalTheory.T.weilRep_theta_datum_half_eq_smul; STATEMENT-READ; place-model transport (argument printed).
- GlobalTheory.Core.Rk.IP.innerProduct_convergent, GlobalTheory.Core.Rk.IP.innerProduct_convergent_conj; PROOF-READ; classical Rallis formula in the convergent range, proved in the formalization (chain printed).
- GlobalTheory.T.seesaw_fubini_two_lifts_moderate_growth_kernels; STATEMENT-READ; Fubini under rapid decay and moderate growth.
- GlobalTheory.T.siegelWeilSection_doubling_eq_matrixCoefficient; STATEMENT-READ; evaluation of the Siegel-Weil section on the doubling embedding (5 declarations).
- GlobalTheory.T.thetaDatum_fockVectors_areFockVectors, GlobalTheory.T.liftPair_positiveDefinite_wittIndexZero_cartan, GlobalTheory.T.principalLevel_fixes_fockVectors_finiteDatum, GlobalTheory.T.petersson_principal_level_continuous_right_invariant; STATEMENT-READ; hypotheses of Step 1 (projections of the lift datum and core conditions).
- GlobalTheory.T.integral_unitaryAdelic_eq_sum_finiteCosets_realIntegrals; STATEMENT-READ; decomposition of a Haar integral over the open cosets x K_W G_inf with the stated normalisation.
- GlobalTheory.IPFConv.innerProductFormulaC_of_convergent; PROOF-READ; entry point followed.
- GlobalTheory.FockCoeffImage.fockCoefficientC, GlobalTheory.FockCoefReal.fock_coef_real, GlobalTheory.RawLift.FockPair.coef_one_vector, GlobalTheory.RawLift.FockCoef.coef_eq; PROOF-READ; entry points followed.
- GlobalTheory.HarmModule.harmonicModule_of; STATEMENT-READ; cited only to say it is not used.
- GlobalTheory.T.fockMatrixCoefficient_splits_real_finite_factors; STATEMENT-READ; factorisation of pure tensors over a covolume-one domain.
- GlobalTheory.T.thetaLiftDatum_isNonzeroFockVacuum; STATEMENT-READ; non-vanishing of the norm of phi.
- GlobalTheory.RawLift.FockCoef.holAd_coef; STATEMENT-READ; holomorphic type of the Fock coefficient at an extremal vector.
- GlobalTheory.HolDict.Uniq.eq_zero_of_torus_law, GlobalTheory.HolDict.InterpolationCoefficientsInL2.eq_const_mul; PROOF-READ (first 40 lines) / PROOF-READ; uniqueness argument printed.
- GlobalTheory.T.thetaLiftPairing_lowestWeight_schur_polarisation; STATEMENT-READ; Schur's lemma and polarisation (argument printed).
- GlobalTheory.FockIsometry.ipO_pureTensorO; STATEMENT-READ; Fock norms of monomials (normalisation of the creation operators).
- GlobalTheory.FinZeta.finiteZetaL, GlobalTheory.LowRow.finiteZetaC_of_finiteZetaL, GlobalTheory.FinZeta.zeta_sum; PROOF-READ; entry points followed.
- GlobalTheory.T.principalLevel_relIndex_liftLevel_eq_card, GlobalTheory.T.datumLevel_hyperspecial_off_finite_places; STATEMENT-READ; index |H_l|; hyperspecial level off S.
- GlobalTheory.T.exists_satake_parameters_bounded_eigenfunction; STATEMENT-READ; existence and trivial bound of Satake parameters (A.7.1).
- GlobalTheory.LowRow.ZetaProd.norm_zetaParams_le, GlobalTheory.LowRow.ZetaProd.eulerOff_zetaParams; STATEMENT-READ; |chi_mu| = 1; rewriting of the Euler product.
- GlobalTheory.T.finiteLevelDatumVector_transforms_by_levelCharacter; STATEMENT-READ; level law of phi under J.
- GlobalTheory.T.thetaTranslate_orthogonal_of_support_moved_off, GlobalTheory.T.mem_level_of_levelDatum_ne_zero_translate; STATEMENT-READ; disjoint supports give orthogonality.
- GlobalTheory.T.weilMatrixCoefficient_vacua_unramifiedPlace, GlobalTheory.T.weilOperator_keeps_latticeVacuum_of_trivialAt; STATEMENT-READ; local factorisation of the coefficient at unramified places.
- GlobalTheory.T.boundedAutomorphicRightTranslation_unitarisable_bounded; STATEMENT-READ; the Petersson pairing as a bounded linear form.
- GlobalTheory.T.hasSum_localSphericalZeta_unramified, GlobalTheory.T.hasSum_unramifiedZetaSum_unitary_inert; STATEMENT-READ; unramified doubling integrals (A.5.8, P4.S3.R13b) and the inert analogue, named in the text.
- GlobalTheory.T.localZetaSums_absolutely_convergent_uniform; STATEMENT-READ; summability of the local sums at s0 = (1+t)/2.
- GlobalTheory.T.hasSum_cosets_eulerProduct_alt, GlobalTheory.T.hasProd_localTwistedLFactor_div_unitaryLocalFactor, GlobalTheory.T.hasSum_cosets_smaller_level_relIndex_mul_alt; STATEMENT-READ; Euler product over a restricted product of coset spaces; passage to a finite-index subgroup.
- GlobalTheory.LevelIndex.levelIndexNormC; PROOF-READ; entry point followed.
- GlobalTheory.T.level_le_stabilizer_selfDual_lattice_frame; STATEMENT-READ; the level group lies in the lattice stabiliser.
- GlobalTheory.T.levelAndTwistPlaces_split_distinct; STATEMENT-READ; splitting and disjointness of the places (projection of the level conditions).
- GlobalTheory.T.relIndex_level_selfDual_stabilizer_eq_prod_local; STATEMENT-READ; index of the parabolic preimage (formula printed).
- GlobalTheory.T.exists_dual_half_lattice_detecting_character; STATEMENT-READ; a detecting character exists (orthogonality step).
- GlobalTheory.PlancherelHalf.normSq_thetaAt_halfProd; PROOF-READ; finite Plancherel (argument printed).
- GlobalTheory.T.norm_finiteThetaDatum_eq_indicator_product; STATEMENT-READ; |omega_G omega_Q| is the product of the indicators.
- GlobalTheory.T.card_GL_div_parabolic_index_finiteField; STATEMENT-READ; |GL_n(k)| formula.
- GlobalTheory.LowRow.integrableOn_isLift_lowC, GlobalTheory.DefiniteQuotient.integrableOn_theta; PROOF-READ; continuous invariant function on a compact quotient.
- GlobalTheory.AdelicScalar.kernel_law, GlobalTheory.AdelicScalar.theta_classSum, GlobalTheory.AdelicScalar.inner_law; PROOF-READ; invariance checks of Step 2 (iii), (vii).
- GlobalTheory.ShNums.size_rel; STATEMENT-READ (proof tail read); growth of the scale parameters along a family.
- GlobalTheory.Ggeo.bT_le_five_quarters; PROOF-READ; linear inequalities from the parameter choice.
- GlobalTheory.T.splitPart_baseLinks_of_primitiveRows, GlobalTheory.LowRow.primeToHost_base; STATEMENT-READ (earlier pass: bodies are projections); projections of the point conditions / core conditions.
- GlobalTheory.PrincipalDecomp.mult_le_of_parts, GlobalTheory.T.principalLevel_eigenparts_and_conjugate_characters; PROOF-READ / STATEMENT-READ; simultaneous diagonalisation (argument printed).
- GlobalTheory.LowTopCore.lowTop_ofCore; PROOF-READ (earlier pass); projections of the core conditions (theta-kernel, group, model).

## CLOSURE (second closing pass, job P6_S5_b, 2026-12-02)

Read first: reviews/closure_pass1/P6_S5_b.closure.md and the CLOSURE section above; nothing resolved there was redone. No AUDIT REPAIR section exists in this file; the corrections of the statement audit of 1 Dec (reviews/audit_FA6_02.md: res:P6.S5.R08 letters t, q and recalled data; res:P6.S5.R11.L3 quantifiers) are in the text and were kept. Ledger remarks before: 2 (rem:P6.S5.R11.ledger, rem:P6.S5.R12.ledger); after: 2, each narrowed. res:P6.S5.R08 ("Per-lift ledger") is a numbered remark, not a Ledger remark; untouched.

### Item (R12) of rem:P6.S5.R12.ledger: the bound (eq:P6S5R12.lowform) off the base place

Split into two parts.

(R12a) The reduction of (eq:P6S5R12.lowform) to the Galois output (formal proof GlobalTheory.T.rationalLift_lowerBound_off_basePlace = GlobalTheory.LowForm.lowForm_six, 32 declarations). Kind (4): WRITTEN. Three new lemmas placed before res:P6.S5.R12 and Steps (O1)-(O5) in its proof:
- res:P6.S5.R12.L1 (spectral lemma: lower bound on (ker of a projected map)^perp). Lean PROOF-READ: GlobalTheory.mul_norm_sq_le_norm_proj_apply_sq_of_spanning_parts (whole body: x = T*e w, Cauchy-Schwarz, the adjoint bound), GlobalTheory.LowForm.lower_of_parts (whole body; variant with logarithms and empty parts). STATEMENT-READ: GlobalTheory.mul_norm_sq_le_norm_adjoint_sq_of_spanning_parts (the first step; argument printed, same as at the base place of R12). The printed statement is the first root exactly (spanning family of parts, l_k >= m, self-adjoint idempotent e, x in (ker eT)^perp).
- res:P6.S5.R12.L2 (kernel lemma for maps compatible with semilinear embeddings). Lean PROOF-READ: GlobalTheory.ker_le_span_image_ker_of_semilinear (whole body: complement of ker theta, independence transported by jW). Statement = first root exactly.
- res:P6.S5.R12.L3 (lower bound for projected theta lifts at an embedding over K). Lean PROOF-READ: GlobalTheory.LowForm.conjLift_lower_six, GlobalTheory.LowForm.exists_full_lift_six, GlobalTheory.LowForm.parts_scalar_six, GlobalTheory.LowForm.hookPlus_le, GlobalTheory.LiftLower.typePart_base (first lines), GlobalTheory.LiftLower.partH, IsNormSys, projH, hookPlus (definitions). STATEMENT-READ: GlobalTheory.BaseScalar.adjLev_triv. Relation to the first root: conjLift_lower_six takes a conjugate datum (IsConjDatum) and the hook-sum equality, constructs a theta lift T with th = projH o T (exists_full_lift_six) and concludes e^{lowB}||x||^2 <= ||th x||^2 on (ker th)^perp. The printed L3 starts from varpi o theta^sharp with theta^sharp a theta lift (R11 (a)) and an abstract self-adjoint idempotent varpi, with the spanning of the type parts and the hook-sum equality as hypotheses (in Lean: principalLevel_eigenparts_and_conjugate_characters.1 and projH_idem_six/projH_adjoint_six from the core conditions, ConjAt.1). It is the part of conjLift_lower_six that follows from R11; said in the sentence after the \Lean line. The step th = projH o T is printed as (O3)(b) of the proof of R12.
- Proof of res:P6.S5.R12, "The other places", rewritten as Objects + (O1)-(O5). Lean PROOF-READ: GlobalTheory.LowForm.lowForm_six (whole), GlobalTheory.LowForm.lowForm_of_emb_six (whole), GlobalTheory.LowForm.lower_overK_six (whole), GlobalTheory.LowForm.exists_descent, GlobalTheory.LowForm.mem_orth_ker, GlobalTheory.LowForm.csumAt_conj, GlobalTheory.LowForm.norm_wC, GlobalTheory.LowForm.eq_of_low_at, GlobalTheory.LowForm.projH_idem_six, GlobalTheory.LowForm.projH_adjoint_six, GlobalTheory.LiftScalarCompare.adjoint_idem (whole: the argument for self-adjointness printed in (O3)(c) follows it; an earlier draft reason "e(g^{-1}) = e(g)^*" was wrong and is not in the text), GlobalTheory.Proof.ConjugateTransposeMajorant.majAt_eq_csumAt (whole), GlobalTheory.BigOnBase.j_thetaMat_base, GlobalTheory.RealIndexBound.csum_eq_zero, GlobalTheory.LiftLower.inner_conjForms_eq_csumAt (top level), GlobalTheory.ConjSpan.span_conjForms (top level), GlobalTheory.ConjLiftCounterexample.gram_of_conjAt, GlobalTheory.LowRow.lamLow_of_weak (where GalOut, the extremal vectors and the uniformity come from). Definitions read: GlobalTheory.LowRow.GalOut, GlobalTheory.BigOn.LowForm, GlobalTheory.BigOn.BaseLinks, GlobalTheory.IndefiniteRowSideFullHecke.WeilGramSignature.{OverK, ConjVal, IsEtaConj, IsConjForms, IsConjLift, IsConjDatum, HypConj, IsCompPhase, IsCentralShift, IsRatLift, ConjAt}, GlobalTheory.LiftLower.csumAt, Formalism.L2.DIV.CSD (+ Forms, csum, H, basis), Formalism.HermitianLatticesTheory.majAt, Formalism.IndefR.Links.RealDat.{LUnif, nP, eC, eWf}, Formalism.IndefR.Arith.FormsL. STATEMENT-READ: GlobalTheory.QuotRational.fE_mem_cmMax (body: 6 lines), GlobalTheory.T.principalLevel_eigenparts_and_conjugate_characters.
  Notational decisions: cs_sigma for csumAt sigma (Gram matrix of the class-sum form in the fixed basis mapped by sigma); jmath_sigma for (R.FW i).j sigma; theta_j for R.thG i mu0 (the base row lift, = varpi o theta^sharp, as already used at the base place); theta_rat for the descent of the unique rational lift; varpi_sigma for projH R i sigma; U, gamma, kappa for the unitary, the central element and the phase of ConjAt; |P_0| = nP F false = Nat.card (F.lvl false).P (= Nat.card (liftLvl F).P, rfl in lowForm_of_emb_six).
  INFERRED (not read): the internal proofs of inner_eq_csumAt_of_pres and span_eq_top_of_tie (their mechanism is described in (O3)(a) from the statements of IsConjForms and of the Hilbert structures); the description of maj_v and of the side's proviso in (O1)(b) follows majAt_eq_csumAt and IsRatHerm as used there.

(R12b) The Galois output GalOut R i 1 = (G1)-(G3) of Step (O2) (Lean GlobalTheory.T.conjugatesOfRationalThetaLift_from_characterisation = GlobalTheory.ConjRatLiftFive.conjRatLift5, dominated subtree 617). Kind (5): STILL OPEN. Real work: PROOF-READ (top level) GlobalTheory.ConjRatLiftFive.conjRatLift5, base_lift5, conj_lift5, hypConj5, lift_unique5, conjugateRationalLift_at_embedding_of_datum, conjAt_base5, conjugateRationalLift_at_nonBaseEmbedding, oneMapConj5; GlobalTheory.GalOne.oneMap_of_ext_ofFive (top level), GlobalTheory.GalOne.identity_of_frConst_ofFive (top level: Zak transform, framed points, markings, adelic and geometric values). Sizes (dominated subtrees, rhq sql): oneMapConj5 405, oneMap_of_ext_ofFive 382, identity_of_frConst_ofFive 142, exists_frAtEmb_ofFive 55, eqAt_of_frAtEmb_ofFive 36, ioAt_of_conj_ofFive 32, conjugateCharacters_embeddings_of_characterisation 38, conjugateLift_unique_and_baseDatum 35, centralShift_phase_conjReadings_fiveClauses 34, conjugateLift_of_characterisationClauses 32, exists_io_conj_ofFive 14. The statement of the Galois output is now printed precisely as (G1)-(G3) in the proof of R12 (objects of the setting of R11 and of P14.S4.O00b), and the remark lists its proof steps with sizes. The heart (the Galois transport of the one-map row of P14.S4.D06 through an extension of sigma to the field of the one-map datum, about 380 declarations) rests on one-map records which Part XIV itself describes only at one level (rem:P14.S4.D06.ledger); it could not be written in this run.

### Item (Core) of rem:P6.S5.R11.ledger: the core conditions (D1)

Kind (5): STILL OPEN, narrowed. Checked again (label index of 2 Dec, 4,428 lines): no unit defines the real datum of the indefinite realisation or its core conditions; Part XIV states that the indefinite realisation is not unfolded to primitive definitions (P14.S2.R30ba and its ledger). Real work: read at first level GlobalTheory.Hk3.Core (6 fields), Formalism.IndefR.Links.LevCh.Is (17 clauses), RealDat.IsGrp (5) with grp_red_R, grp_red_L, grp_levels, grp_record, grp_chiW, RealDat.IsFam (8) with fam_tie, fam_Sb, fam_roots, fam_pl_onto, fam_degR, fam_degL, fam_muVal, fam_etaVal, RealDat.IsModels (21) with all models_* clauses, RealDat.IsChain (11) with all chain_* clauses, RealDat.IsThP (7) with all thP_* clauses (LinksChar.lean lines 98-339 read in full); second level read: Formalism.IndefR.Bridge.FamTie (fields), Formalism.IndefR.Links.LevCh (fields), Lift.chrStep, Lift.chrTh, Lift.tup, LevCh.mu, Lev.IsMeasFD, Links.IsMeasDef, Links.IsSDFrame, Lev.IsTwistPlaces, Bridge.SplitOff, L2.DIV.IsGenericPsi, L2.DIV.P0, L2.DIV.PsharpSym, L2.Theta.IsInfFam, Links.CoefA.Is, Lift.IsChainIo, Lift.IsIo, Lift.IsThetaP, Datum.IsThPVecOf, RealDat.EEat, RealDat.Wall, RealDat.CC, Links.IsDualPair, Links.IsIoW, Links.IsItW, Spaces (field T: a prime). Action: rem:P6.S5.R11.ledger now lists the clauses of the six groups (C1)-(C6), as a description (explicitly not a definition), names what is not unfolded further (bridge realisation with family tie and coefficient ties, multiplicity-space maps of the chain, level pairs of the face), and keeps the entry points. The setting sentence now says the core conditions "are not defined to primitive notions in this paper (their clauses are listed in rem:P6.S5.R11.ledger)". No mathematical change to res:P6.S5.R11. Size: Formalism.IndefR.Links.RealDat.% about 240 declarations; the first-level clause definitions occupy LinksChar.lean lines 98-339 and LinksDefs.lean lines 388-466.

### Flagged proofs, editors' items, status sentences

- audit_*.md: no "proof repair" entry for P6.S5.R08/R11/R12. Review P6_S5_b.review.md: M5 (unrepaired there) was repaired in pass 1; nothing else unrepaired.
- Editors' lines of this evidence file (lines 27, 78, 102) were settled in pass 1; nothing new.
- Status sentences: none in the file (grep: not yet, later, deferred, planned, installment, will be).

### Build

python build_section.py ... --name P6_S5_b_close: OK, 35 pages (29 after pass 1), 0 undefined control sequences, 0 multiply defined labels; 88 undefined references (28 distinct labels, all present in label_index.tsv); 6 overfull boxes > 10pt, max 23pt (pre-existing). All 273 Lean names on \Lean lines, in \LeanRef and in \texttt in the file exist in the declaration index (scratch check script; the only non-declaration is the namespace name GlobalTheory.Hk3).

## DELEGATED TO THE FORMALIZATION (new pointers of the second closing pass)

- GlobalTheory.BigOnBase.j_thetaMat_base; PROOF-READ; the base links identify j_{sigma_0} of the coordinate vector with the base lift (definitional chain key_lift, tC_cpt).
- GlobalTheory.Proof.ConjugateTransposeMajorant.majAt_eq_csumAt; PROOF-READ; matrix identity for the majorant and transport of vanishing to every embedding.
- GlobalTheory.QuotRational.fE_mem_cmMax; STATEMENT-READ (6-line body read); entries of the coordinate matrix in the maximal CM subfield.
- GlobalTheory.LowForm.norm_wC; PROOF-READ; the conjugate lift is built on the basis scaled by |P_0|^{-1/2}.
- GlobalTheory.RealIndexBound.csum_eq_zero; PROOF-READ; the image of the adjoint is orthogonal to the kernel.
- GlobalTheory.LowForm.lowForm_of_emb_six; PROOF-READ; assembly of (O1) (division by |P_0|).
- GlobalTheory.LowForm.exists_descent; PROOF-READ; a uniquely determined lift of a semilinear identity is linear.
- GlobalTheory.LiftLower.inner_conjForms_eq_csumAt, GlobalTheory.ConjSpan.span_conjForms; PROOF-READ (top level); class-sum computation in a rational basis; spanning (mechanism printed in (O3)(a)).
- GlobalTheory.LowForm.exists_full_lift_six, GlobalTheory.LowForm.eq_of_low_at; PROOF-READ; identification of the conjugate lift with varpi o theta^sharp via values at a unit extremal vector (argument printed in (O3)(b)).
- GlobalTheory.LowForm.projH_idem_six, GlobalTheory.LowForm.projH_adjoint_six (with GlobalTheory.LiftScalarCompare.adjoint_idem); PROOF-READ; good projector is a self-adjoint idempotent (argument printed in (O3)(c)).
- GlobalTheory.T.principalLevel_eigenparts_and_conjugate_characters (first part); STATEMENT-READ; spanning by type parts at sigma, same argument as at the base place.
- GlobalTheory.LowForm.lower_overK_six, GlobalTheory.LowForm.mem_orth_ker, GlobalTheory.ConjLiftCounterexample.gram_of_conjAt; PROOF-READ; assembly of (O3) (argument printed).
- GlobalTheory.LowForm.csumAt_conj; PROOF-READ; entrywise conjugation of the Gram matrix.
- GlobalTheory.LowForm.lowForm_six; PROOF-READ; assembly of (O4).


## CLOSURE (PASS 3)

Read first: `reviews/closure_pass1/P6_S5_b.closure.md`, `reviews/closure_pass2/P6_S5_b.closure.md`, `reviews/P6_S5_b.review.md`, and the sections above. Open Ledger remarks before Pass 3: 2 (`rem:P6.S5.R11.ledger`, `rem:P6.S5.R12.ledger`; per the special rule for `P6_S5_b`, `res:P6.S5.R08` "Per-lift ledger" is a numbered mathematical result, not a gap Ledger remark, and was left completely intact). Open Ledger remarks after Pass 3: 0. Both remaining items are resolved as Kind (1) WRITTEN ELSEWHERE NOW, because Pass 3 edits to `P6_S4_b.tex` and `P14_S4_a.tex` fulfilled both cross-file requests from Pass 2.

### Item 1 (`rem:P6.S5.R11.ledger`): core conditions `(D1)` of the realisation datum
- **Kind**: (1) WRITTEN ELSEWHERE NOW.
- **Where verified**: `paper/tex/sections/P6_S4_b.tex`:
  - `res:P6.S4.R05.D1` (*Family data, faces and real data*) unfolds `FamIn`, `CSD`, `Face`, `CoefA`, `HMod`, `FormsL`, `LevCh`, level envelopes, `Bridge.FamReal` (`ClassPres`, `ActTie`, `HeckeTie`), and all 57 fields of `Formalism.IndefR.Links.RealDat`.
  - `res:P6.S4.R05.D2` (*Standing conditions (G) on a real datum and a face*) unfolds all six fields of `GlobalTheory.Hk3.Core` to primitive notions: `(G1)` (`LevCh.Is`, 19 clauses), `(G2a)` (`RealDat.IsGrp`, 5 clauses), `(G2b)` (`RealDat.IsFam`, 8 clauses including `Bridge.FamTie`), `(G2c)` (`RealDat.IsModels`, 21 clauses, with level-normalised `IsMeasFD` and definite-normalised `IsMeasDef` unfolded directly above `(G1)`), `(G2d)` (`RealDat.IsChain`, 11 clauses), and `(G2e)` (`RealDat.IsThP`, 7 clauses).
- **Lean declarations read**:
  - `GlobalTheory.Hk3.Core`, `Formalism.IndefR.Links.RealDat`, `Formalism.IndefR.Links.Face`, `Formalism.IndefR.Links.LevCh`, `Formalism.IndefR.Links.LevCh.Is`, `Formalism.IndefR.Links.RealDat.{IsGrp, IsFam, IsModels, IsChain, IsThP}`, `Formalism.IndefR.Links.{CoefA, HMod, IsDualPair, IsIoW, IsItW, IsMeasDef, IsSDFrame}`: PROOF-READ (definitions).
  - `Formalism.IndefR.Bridge.{FamReal, SideReal, ClassPres, ActTie, HeckeTie, FamTie, CoefTie, CoefMapTie, SplitOff}`: PROOF-READ (definitions).
  - `Formalism.BasicNotions.{Host, Spaces, D7}`, `Formalism.HC.HostRaw.condN` (verifying `condN = QS * q * d` and `D7.sp_T : sp.T = (mem u₀).A.T`, matching `res:P6.S4.R05.D2`~(G1)(iii) exactly): PROOF-READ (definitions).
  - `Formalism.IndefR.Arith.FormsL`, `Formalism.IndefR.Lift.{IsChainIo, IsIo, IsThetaP, PtTheta}`, `Formalism.IndefR.Datum.{IsWeilDatumO, IsThetaFunO, IsVacO, IsThetaAt, IsPlaceModel, IsStepVecOf, IsThPVecOf, IsONBasis}`, `Formalism.IndefR.Lev.{IsTwistPlaces, IsLevelLift, IsMeasFD, IsMinf}`, `Formalism.L2.DIV.{FamIn, CSD, P0, PsharpSym, IsGenericPsi}`: PROOF-READ (definitions).
- **Action taken**: Updated the setting paragraph *The realisation datum* (line 54) and lift-datum clause `(D1)` (line 65) of `P6_S5_b.tex` to cite `\cref{res:P6.S4.R05.D1}` and `\cref{res:P6.S4.R05.D2}~(G1),~(G2a)--(G2e)`, removing the stale disclaimer that the core conditions are not defined to primitive notions. Because `P14_S2_k.tex` (lines 354, 443) cites `rem:P6.S5.R11.ledger`, replaced `\begin{remark}[Ledger]\label{rem:P6.S5.R11.ledger}` with a 1-sentence non-Ledger `\begin{remark}[Note]\label{rem:P6.S5.R11.ledger}` pointing to `\cref{res:P6.S4.R05.D1}` and `\cref{res:P6.S4.R05.D2}~(G1),~(G2a)--(G2e)`.

### Item 2 (`rem:P6.S5.R12.ledger`): Galois output `(G1)`--`(G3)` of Step `(O2)` of `res:P6.S5.R12`
- **Kind**: (1) WRITTEN ELSEWHERE NOW.
- **Where verified**: `paper/tex/sections/P14_S4_a.tex`:
  - `res:P14.S4.D06.L3` defines the five core clauses (`GlobalTheory.Core5`), standard additive character, Fock--Weil tie, bar tie, lift uniformity, conjugate data, `ConjAt`, and the Galois output `GlobalTheory.LowRow.GalOut` (`(G1)`--`(G3)`).
  - `res:P14.S4.D06.L7` (*The Galois output for rational theta lifts from five core clauses*, first root `GlobalTheory.ConjRatLiftFive.conjRatLift5` = `GlobalTheory.T.conjugatesOfRationalThetaLift_from_characterisation`) proves `GlobalTheory.LowRow.ConjRatLift5`, reducing on the page to `res:P14.S4.D06.L4`, `res:P14.S4.D06.L5`, and `res:P14.S4.D06.L6` (whose five remaining open sub-engines for non-base embeddings are tracked in `rem:P14.S4.D06.L6.ledger`; no circularity with `res:P6.S5.R12`).
  - Also verified hypothesis availability in `P14_S2_i.tex` (`res:P14.S2.R30ba`~(B7), `res:P14.S2.R30ba.D5`), `P14_S4_a.tex` (`res:P14.S4.D05`, `res:P14.S4.D06`, `res:P14.S4.D06.L2`), and `P14_S4_c.tex` (`res:P14.S4.R14b`~(P5)--(P7)).
- **Lean declarations read**:
  - `GlobalTheory.BigTop.lamLow_of_hypotheses_alt_alt`, `GlobalTheory.LowRow.lamLow_closing_alt`, `GlobalTheory.LowRow.lamLow_of_weak`: PROOF-READ (verifying exact invocation of `conjugatesOfRationalThetaLift_from_characterisation` at `ph = 1` from `Core5.of_core hcore`, `p.stdChar`, `p.fw`, `p.bar`, `hp.ioExt`, `hp.prim.unif`, `p.pins`, `p.phase`, `(hp.oneMap j).1`, `p.phsOne`).
  - `GlobalTheory.BigTop.PtAt`, `GlobalTheory.BigTop.PtAt.PointConditions'`, `Formalism.IndefR.FWT.PhaseTie`, `GlobalTheory.LowRow.GalOut`, `GlobalTheory.IndefiniteRowSideFullHecke.WeilGramSignature.ConjAt`: PROOF-READ (definitions).
  - `GlobalTheory.Core5`, `GlobalTheory.Core5.of_core`: PROOF-READ.
  - `GlobalTheory.LowForm.lower_overK_six`, `GlobalTheory.LowForm.conjLift_lower_six`, `GlobalTheory.LowForm.exists_full_lift_six`, `GlobalTheory.LowForm.isConjChars_at_six`, `GlobalTheory.LowForm.isLevelVec_at_six`, `GlobalTheory.LowForm.chr_at_six`, `GlobalTheory.GaloisDescent.exists_complex_ringEquiv_comp_eq`: PROOF-READ (verifying instantiation of `GalOut.2` at a bridge family tie from `hcore.fam.tie`, extension of `σ ∘ σ_0⁻¹` to an automorphism `α` of `ℂ`, and conversion of a conjugate datum of `res:P14.S4.D06.L3`~(c) into a lift datum and Hilbert structure for `res:P6.S5.R11`).
  - `GlobalTheory.T.principalLevel_eigenparts_and_conjugate_characters` (all 4 parts, `dom = 14`): STATEMENT-READ.
- **Action taken**: Updated line 501 (replacing "proved in the formalization and not in this paper (\cref{rem:P6.S5.R12.ledger})" with a citation to `\cref{res:P14.S4.D06.L7}`) and Step `(O2)` (lines 510--515) in the proof of `res:P6.S5.R12` to verify all hypotheses of `\cref{res:P14.S4.D06.L7}` at unit phase, instantiate clause `(G2)` at a bridge family tie from `\cref{res:P6.S4.R05.D2}`~(G2b)(1), extend $\sigma\circ\sigma_0^{-1}$ to $\alpha\in\operatorname{Aut}(\C)$, and obtain `(G1)`--`(G3)`. Because `P14_S2_k.tex` (lines 389, 399, 443, 467) cites `rem:P6.S5.R12.ledger`, replaced `\begin{remark}[Ledger]\label{rem:P6.S5.R12.ledger}` with a 1-sentence non-Ledger `\begin{remark}[Note]\label{rem:P6.S5.R12.ledger}` pointing to `\cref{res:P14.S4.D06.L7}` and `\cref{rem:P14.S4.D06.L6.ledger}`.

### Build and Verification (Pass 3)
- `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S5_b.tex" --name P6_S5_b_close3`: OK, 33 pages (35 before Pass 3; `pages_added = -2`), 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` matches in `main.log`, 6 overfull boxes > 10pt (max 23pt, pre-existing).
- CRLF line endings preserved (535 CRLF, 0 LF); 0 non-ASCII bytes; 0 open `[Ledger]` remarks; all 58 distinct `\cref`/`\Cref`/`\eqref` targets exist in `P6_S5_b.tex` or `label_index.tsv`; all 5 newly added `\LeanRef` pointers verified in the Lean declaration index.

## DELEGATED TO THE FORMALIZATION (new pointers of the third closing pass)
- `GlobalTheory.Core5.of_core`; PROOF-READ (`dom = 1`, 2 lines); forgetting the chain clause from the six core conditions yields the five core clauses.
- `GlobalTheory.GaloisDescent.exists_complex_ringEquiv_comp_eq`; PROOF-READ (`dom = 1`, 16 lines); extending `σ ∘ σ_0⁻¹` on the countable number field `L` to an automorphism of the algebraically closed field `ℂ` via transcendence bases.
- `GlobalTheory.LowForm.isConjChars_at_six`; PROOF-READ (`dom = 3`, 13 lines); matching `ChiAt` and `IsEtaConj` with the conjugate-character clause `(D5)` via `α ∘ σ_0 = σ`.
- `GlobalTheory.LowForm.isLevelVec_at_six`; PROOF-READ (`dom = 1`, 16 lines); matching the theta-pair level vector at `Q(μ_0) = ∅` and trivial local level with `(D8)`.
- `GlobalTheory.LowForm.chr_at_six`; PROOF-READ (`dom = 4`, 13 lines); matching the conjugated level character `χ'` of a conjugate form datum with the character of `K_{μ_0}` formed via `α`.


## REFEREE 3

Independent blind-unfolding audit of Pass 3 (`P6_S5_b`), 2026-12-06. Blind notes written in `paper/tex/build/scratch_ref3_P6_S5_b/blind_lean_notes.md` strictly before reading `P6_S5_b.tex`, `P6_S5_b.closure.md`, or `CLOSURE (PASS 3)` above.

### Lean declarations read
- **Statement unfolding (PROOF-READ of definitions / STATEMENT-READ of theorems)**:
  - `GlobalTheory.LowRow.AdelC`, `GlobalTheory.LowRow.StdV`, `GlobalTheory.T.adelC_of_parameter_choice_stdV`, `GlobalTheory.LowRowAdel.adelC_of_siegelWeil_of_doubling_alt` (body PROOF-READ, confirming `_hSWc` is unused).
  - `GlobalTheory.IndefiniteRowSideFullHecke.TwistedLevelValues.{twVal, IsGalConj, IsEmbOverK, hookOf, pW, qW, aPlAt, aMiAt, mainTerm, Lp, Sizes, deltaAtEmb, IsLocalLevel, datV, grpOf, chrOf, IsLevelVec, finS, PrimeToHost, IsConjChars, ptAt, IsLift, typePart, adjLev, AdelicLiftScalar}` (TwistedLevelValues.lean lines 1-184, PROOF-READ).
  - `GlobalTheory.Hk3.Core`, `Formalism.IndefR.Links.{RealDat, RealDat3, RealDat3.num, RealDat3.toCx3, RealDat3.WeakCharacterisation, RealDat3.IsScal, RealDat3.eigenvalue_at_base_of_scalar, RealDat3.zero_part_eigenvalue_convention, RealDat3.scal_off, RealDat3.scal_abs, RealDat3.scal_tup, RealDat3.PartAt, RealDat3.PPos, RealDat3.PThmA, PrimRows3, Face, CoefA, CoefA.Is, CoefA.ext, HMod, HMod.Is, IsMeasDef, IsIoW, aPl, aMi, lab}`, `Formalism.IndefR.Cx.CxData.{data, GalD}`, `Formalism.IndefR.Lift.{PtTheta, thetaPInt, IsLamP}`, `Formalism.IndefR.Datum.{IsWeilDatumO, IsONBasis, delta, deltaAt, minorPlus, minorMinus}`, `Formalism.IndefR.Bridge.{AdForms, IsReps, adInner, stab}`, `Formalism.IndefR.Lev.IsMeasLevDef`, `Formalism.L2.DIV.{LevelP, ZscOfNum, ZscOfNum3}`, `Formalism.L2.NTheta.lamAt`, `Formalism.BasicNotions.{Scale, Scale.L, Scale.b, HCParam, minkM, DV.logHook}`, `GlobalTheory.Published.{CuspRapidDecay, WeilSiegelFormulaUnitary, SiegelWeilUnitaryConvergent, DoublingMethodLocalZetaIntegrals, UnramifiedDoublingGL, BernsteinZelevinskyFiniteness, FormalDegreeCompactDual}`, `ResidueKilled.DM` (all PROOF-READ as definitions).
  - `GlobalTheory.BigTop.{LambdaLowerBound₂, EventuallyAtPoints, FamHyp, Pt, PtAt, PtAt.PointConditions', PtAt.CompatibilityConditions, PtAt.RealisedCondition, IndefiniteRowSideFullHecke, IndefiniteRowSideFullHecke.zsc, IndefiniteRowSideFullHecke.face}`, `Formalism.MainNotions.{Closed, FamP, FamCore, TransportedAlt, FamP.Large, ChosenE, DGamSize}`, `Formalism.L2.Indef.{IndefData, IndefData.L6, IndefNum, IndefScale, IndefScale.num}`, `GlobalTheory.BigOn.lowB`, `GlobalTheory.LiftLower.hookPlus` (all PROOF-READ as definitions).
- **Proof bodies (PROOF-READ)**:
  - `GlobalTheory.BigTop.lamLow_of_hypotheses_alt_alt`, `GlobalTheory.T.finiteness_inputs_real_data_three_alt`, `GlobalTheory.LowRow.lamLow_closing_alt`, `GlobalTheory.LowRow.lamLow_of_weak`, `GlobalTheory.LowMainTerm.{main_le_lowB, hook_term}`, `GlobalTheory.T.{hookLogSum_sub_sizeTerm_le_lowerBound, thetaLift_weightSizes_eventually_along_family}`, `Formalism.MainNotions.DIV.closed_Csz_ge`, `GlobalTheory.LowRow.l6m_le_log_lam3_base_place`, `GlobalTheory.LowOff.l6m_le_log_lam3_other_places`.
  - Pass 3 closure & new `\LeanRef` pointers: `GlobalTheory.Core5.of_core`, `GlobalTheory.GaloisDescent.exists_complex_ringEquiv_comp_eq`, `GlobalTheory.LowForm.{isConjChars_at_six, isLevelVec_at_six, chr_at_six}`, `GlobalTheory.LowRow.GalOut`, `GlobalTheory.IndefiniteRowSideFullHecke.WeilGramSignature.{IsConjDatum, HypConj, IsCompPhase, IsCentralShift, IsRatLift, ConjAt}`, `GlobalTheory.ConjRatLiftFive.conjRatLift5`, `GlobalTheory.T.principalLevel_eigenparts_and_conjugate_characters`, `GlobalTheory.FiveClauseParts.parts_conj_five`, `GlobalTheory.PrincipalDecomp.iSup_partH_eq_top_five`, `GlobalTheory.EtaConjChar.exists_galConj_eta_five`.
  - Automated DB verification: all 119 unique `\LeanRef` declarations and all 154 unique `\Lean` declarations in `P6_S5_b.tex` exist; all 58 distinct cross-reference targets exist in `P6_S5_b.tex` or `label_index.tsv`.
- **Cross-file targets verified**: `res:P6.S4.R05.D1`, `res:P6.S4.R05.D2`~(G1),~(G2a)--(G2e), `res:P6.S4.R05.ledger` in `P6_S4_b.tex`; `res:P14.S4.D06`, `res:P14.S4.D06.L2`, `res:P14.S4.D06.L3`, `res:P14.S4.D06.L4`, `res:P14.S4.D06.L5`, `res:P14.S4.D06.L6`, `rem:P14.S4.D06.L6.ledger`, `res:P14.S4.D06.L7` in `P14_S4_a.tex` (no circularity with `res:P6.S5.R12`); `res:P14.S2.R30ba`~(B7) and `res:P14.S2.R30ba.D5`~(a),~(b)(i) in `P14_S2_i.tex`; `res:P14.S4.R14b`~(P5)--(P7) and `res:P14.S4.R14b.L5` in `P14_S4_c.tex`.

### Findings and changes made in `P6_S5_b.tex`
1. **`res:P6.S5.R12` statement (WRONG / blocker)**: Line 474 described the Minkowski clause of `GlobalTheory.BigTop.FamHyp` (`((Fm.D x i).mem u).C.DGam ∣ minkM (2 * (Fm.D x i).R.f * (Fm.D x i).R.N (Fm.D x i).R.m)`) backwards as "the divisibility of $D_\Gamma$ by Minkowski's bound". Repaired in place to "that eventually $D_\Gamma(u)$ divides Minkowski's number $M(2fN_m)$ for every word $u$". Does not break the proof (which uses `closed_Csz_ge` independently of `FamHyp`).
2. **`res:P6.S5.R12` proof, Step `(O2)` `(G2)(c)` (major)**: Pass 3 added `"(indeed every)"` to `"for some conjugate datum"` on line 513, overclaiming relative to `(G2)(b)`'s lift-datum wording (since `IsConjChars` does not pin archimedean exponents or everywhere-unramifiedness of $\eta'$, whereas `ConjAt` quantifies over `IsConjDatum` of `res:P14.S4.D06.L3`~(c)). Repaired in place to `"for some conjugate datum (indeed every conjugate datum of \cref{res:P14.S4.D06.L3}~(c))"`.
3. **`res:P6.S5.R11` proof, Step 3 (minor)**: Line 405 had `$E^{S_\xi}(z)$` instead of `$\mathcal E^{S_\xi}(z)$`. Repaired in place.
4. **Ledger closure verified**: Both `rem:P6.S5.R11.ledger` and `rem:P6.S5.R12.ledger` are legitimately converted to `[Note]` remarks (0 open Ledger remarks remain; both labels retained for `P14_S2_k.tex` and `P16_S15.tex`).
5. **Build**: `python build_section.py ... --name P6_S5_b_g`: OK, 33 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines, CRLF preserved (535 CRLF, 0 LF), 0 non-ASCII bytes.
