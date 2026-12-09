# Statement audit W2B6_b (2 Dec 2026)

Files: P6_S5_a.tex, P6_S5_b.tex, P6_S6_a.tex, P6_S6_b.tex, P6_S6_c.tex; only the 47 results named in the batch scope.
Totals: 47 audited: 39 EXACT, 3 DEVIATION, 0 WRONG, 5 NOT CHECKED. 2 statements corrected (res:P6.S5.R08, res:P6.S6.R11); no proof needs repair.
Builds after the edits: `P6_S5_b_audit` OK, 35 pages, 0 undefined control sequences, 88 undefined references (other files);
`P6_S6_b_audit` OK, 38 pages, 0 undefined control sequences, 133 undefined references (other files). P6_S5_a, P6_S6_a, P6_S6_c unchanged.

Conventions used in the comparisons: Mathlib's inner product is conjugate-linear in the first variable; P6_S5_a states that its
inner products are linear in the first variable, P6_S5_b and P6_S6 state the opposite; each comparison below was made with the
convention of the file.

## Table

| id | first Lean root | verdict | what differed | change |
|---|---|---|---|---|
| res:P6.S5.R03.L4 | GlobalTheory.T.exists_charts_at_twist_places_chain | EXACT (stronger in (e)) | (a)-(d) checked against splitPlaceChart_parahoric_level_stabiliser_height and lower_block_parameter_twist_L_factor (blockL, zinv, lFactor, invNormFactor, segL, IsHgt, LiftsChar, IsTame, IsUnram all unfolded); (e) is stated without the node gap of `ForStepQ`, which is introduced but never used in coef_split / linearModel_at_twist | none |
| res:P6.S5.R03.L8 | GlobalTheory.T.parahoricBiTransforming_lowerUnipotent_diag_value | EXACT | IsBiType, lowU, emb2 unfolded | none |
| res:P6.S5.R03.L9 | GlobalTheory.T.lowerUnipotent_diag_doubleCoset_representatives | EXACT (equivalent form) | Lean gives an R' with the sum identity for every F, which forces R' to be the explicit injective family printed | none |
| res:P6.S5.R03.L10 | GlobalTheory.T.card_filter_lowerHecke_reps_eq_relIndex_pow | EXACT | relIndex of preLat/mLat equals ix_m(g); (ii), (iii) match index_identity, hgt_mul_index | none |
| res:P6.S5.R03.L11 | GlobalTheory.T.lowerBlockCoefficient_isSphericalHeckeEigen | EXACT | Lean divides by sqrt(H)^r; H>0 makes this H^{-r/2}; genVal q 0 N = N_v^{|s|(N-|s|)/2} e_|s| | none |
| res:P6.S5.R03.L5 | GlobalTheory.T.unramifiedDoublingIntegral_twisted_place_eigenvector | EXACT | om, datum/InSupp, ip, IsUnitVol, parahoric, typeSpace, IsGen/IsTOp/IsReps, IsCoType, mtor unfolded | none |
| res:P6.S5.R04.L3 | GlobalTheory.ChainTw.Check.const_eq | EXACT (stronger) | proved for arbitrary complex vol, I, d^S, d^{S_0} (Lean: the specific volQ, integral, dS) | none |
| res:P6.S5.R04 | GlobalTheory.T.twistedThetaChain_step_adjoint_scalar | EXACT | (i) = StepExactNS, (ii) = StepLam (IsMet, IsPar, IsQ, NSAt, IsHval, kapOf, IsAdjVec unfolded); node gap assumed; the hypotheses SoftQ ... Restore of the root are discharged by cited results | none |
| res:P6.S5.R05.L1 | GlobalTheory.T.twistedChain_realZeta_nonvanishing | EXACT | RealZetaQ under ForStepQ (node gap), HarishChandraModules (A.6.2) | none |
| res:P6.S5.R05 | GlobalTheory.T.realDatumNormShrink_of_scalarHypotheses | EXACT | (i) RChain, RangeX, NormX; (ii) RMeas, RVol, RNrm (first root); (iii) RUnif/IsUnif; (iv) RowPar, IPDict/IsMultIP | none |
| res:P6.S5.R07.L1 | GlobalTheory.ChainScalar.inner_adjoint | EXACT | StepScalar, TopScalar, IsUp, IsUpTop, reached unfolded; index shift Lambda_{j+1} = Lean Lambda j | none |
| res:P6.S5.R08 | Formalism.BasicNotions.DV.nuRow | DEVIATION | letter e used for the lift weights e_j(rho) and for the embeddings e: LL -> C of kappa_R(e) in one statement | embedding renamed sigma |
| res:P6.S5.R11.L3 | GlobalTheory.AdelicScalar.form_of_classSums | EXACT | l2 = Lift.pet unfolded | none |
| res:P6.S5.R11 | GlobalTheory.LowRow.AdelC | EXACT | Sizes, IsEmbOverK, mainTerm/aPl/aMi, Lp, IsLift, typePart, adjLev unfolded; published inputs match adelC_of_parameter_choice_stdV | none |
| res:P6.S5.R12.L1 | GlobalTheory.mul_norm_sq_le_norm_proj_apply_sq_of_spanning_parts | EXACT | same | none |
| res:P6.S5.R12.L2 | GlobalTheory.ker_le_span_image_ker_of_semilinear | EXACT | same | none |
| res:P6.S5.R12.L3 | GlobalTheory.LowForm.conjLift_lower_six | DEVIATION | neighbouring statement: the root bounds the lift of a conjugate datum; the lemma states the step exists_full_lift_six + parts_scalar_six + lower_of_parts for an arbitrary self-adjoint idempotent with spanning type parts assumed; true and proved; documented in the note after the Lean line | none (see details) |
| res:P6.S5.R12 | GlobalTheory.BigTop.LambdaLowerBound₂ | EXACT (stronger) | l6 = l6m - C*l6u with l6u = 0 for the zsc scale, l6m = sum logHook - C_sz f n_V^2 Lp; adds the closed conjunct l_j <= lowB_j | none |
| res:P6.S6.R05.L1 | GlobalTheory.T.iso_twist_detU_pow_irr_of_weight_shift | EXACT (stronger in (i)) | all N in N (N = 0 covered in the proof); (v) is the inline argument of contracts_fockOne | none |
| res:P6.S6.R08 | GlobalTheory.RowClaim.Big | NOT CHECKED | definition with several dozen bundled predicates; spot checks only (Big and the eventual witnesses, ProjAt, levTop) | none |
| res:P6.S6.R08.D1 | GlobalTheory.ChiGrid.GridData | NOT CHECKED | axioms of grid, Weil, volume data and grid choices not unfolded field by field; toPair checked | none |
| res:P6.S6.R09 | GlobalTheory.RowReal.exists_fock_transport | EXACT | toPair (.top no swap, .chi swap), ptTop/ptGrid/kappaTop unfolded | none |
| res:P6.S6.R10a.D1 | GlobalTheory.FunObj.listedWt | NOT CHECKED | definition block not unfolded | none |
| res:P6.S6.R10a | GlobalTheory.RowTest.ConvK | NOT CHECKED | (a) ConvK = FConv and ProjAt checked; the eleven SumOK clauses and the four steps not unfolded | none |
| res:P6.S6.R10b.L10 | GlobalTheory.PairLift.RuleLift.exists_local | EXACT (composite) | (AR2) = kFin <= sm, AbsIrr, LocKer of exists_local; (AR1) = pairing_eq_zero; RulePar for each arrow kind from contragredientThetaParams_* and rulePar_of_pairPar, assembled in cuspAlong_of_pairLifts | none |
| res:P6.S6.R10b.L11 | GlobalTheory.LowerMembersRule.lowFock | EXACT (stronger) | LowFock under RulePar; printed under (AR1) + smooth K-finite vectors; M(M) = MultT theta M emptyset 1 (IsMultMap with empty level) | none |
| res:P6.S6.R10b.L12 | GlobalTheory.PairLift.lowAll_of_lowFock | EXACT (stronger) | LowAll, same remark | none |
| res:P6.S6.R10b.L13 | GlobalTheory.PairLift.cuspAll_of_lowAll | EXACT (stronger) | CuspAll; no model of S needed | none |
| res:P6.S6.R10b.L14 | GlobalTheory.PairLift.RuleLift.pairLifts | EXACT (stronger) | PairLifts/LiftsM/IsVacVec unfolded; (AR1), (AR2) instead of RulePar | none |
| res:P6.S6.R10b.L15 | GlobalTheory.T.twisted_thetaLift_cuspidal | EXACT | (LC) = LiftsCuspidal = CuspAlong for the five arrow kinds | none |
| res:P6.S6.R10b | GlobalTheory.T.cuspidal_lift_smooth_at_cusps | EXACT | (a) LiftsCuspidalSmoothAt/CuspAlongSmooth/LiftsSmooth; (b) cuspStep_of_large_flipRun (Big, M.Is t, CuspStep); (LC) discharged by L15 | none |
| res:P6.S6.R10b.Inputs | GlobalTheory.FunPr.ThetaLocalInputs | EXACT | 53 fields mapped one by one: 52 to the Appendix A entries named, plus gKGlobalisation (proved: gkGlobalisation_holds) | none |
| res:P6.S6.R11 | GlobalTheory.RowReal.genPer_multilinear | DEVIATION | (iii) used "level-character datum admissible at a base tuple", a phrase defined nowhere; the hypothesis is LevCh.Is mu0, called "based at mu0" in (H5) of R08 (a) and in R09 | wording aligned with R08 (H5) |
| res:P6.S6.R13 | GlobalTheory.Unf.JacLev.per | NOT CHECKED | (c) (W1)-(W6) with splitFacO/ResEta, (h) IsQuasiFam, (i) P_FJ (jacS, fjSrcKer) checked; (a), (b), (d)-(g), (j)-(o) not unfolded | none |
| res:P6.S6.R16 | GlobalTheory.Unf.Flat.flatLaw | EXACT | (a) FlatLaw; (b), (c), (d) match the three other roots (fl/flFun unfolded) | none |
| res:P6.S6.R19.L1 | GlobalTheory.T.fourierBesselBasePoint_isUnfoldingBasePoint_spec | EXACT | the explicit Gram matrix is a stronger, proved form | none |
| res:P6.S6.R19.L2 | GlobalTheory.T.jacobiToBesselFlat_intertwines_weilAction | EXACT (stronger) | Lean assumes `Descent D`, proved unconditionally (res:P6.S6.R15) | none |
| res:P6.S6.R19.L3 | GlobalTheory.T.fourierBesselThetaIntegrand_isUnfoldingTheta | EXACT | th, Quasi, laws unfolded; the bound sup|Y_0| is the proved minimal form of Lean's "exists M" | none |
| res:P6.S6.R19.L4 | GlobalTheory.T.unfoldedTerm_basePoint_eq_flatMap_pairing | EXACT | Lean's bound is a lintegral; the printed double integral is finite by res:P6.S6.R16.L5, so the convention of res:P6.S6.R13 never applies | none |
| res:P6.S6.R21.L2 | GlobalTheory.T.weilRep_sourceLine_eq_opposite_targetLine | EXACT (stronger in (d)) | (d) "iff" where Lean states one direction; the converse is proved | none |
| res:P6.S6.R26.L2 | GlobalTheory.T.seeSawWeilBiAction_commutes | EXACT | BiAct, IsBiTheta unfolded | none |
| res:P6.S6.R26.L3 | GlobalTheory.T.exists_unit_weight_real_center_action_fock_monomial | EXACT | (a), (b), (c) roots compared | none |
| res:P6.S6.R26.L4 | GlobalTheory.T.centralEigenTheta_isFockVector_bounded_degree | EXACT | CenFock unfolded | none |
| res:P6.S6.R26.L5 | GlobalTheory.CenAvg.exists_central_average_uniform | EXACT | same | none |
| res:P6.S6.R26.L6 | GlobalTheory.T.realCentre_acts_by_character_on_isotypic_slices | EXACT (stronger in (a)) | Lean (a) also quantifies over an unused k'; (b) = exists_uniform_isotypic_average_real_centre | none |
| res:P6.S6.R26.L7 | GlobalTheory.T.centralEigen_realDatum_finite_sum_fockProducts | EXACT | (b) = doubleLift_fockSum_eq_sum_iteratedLifts | none |
| res:P6.S6.R26.L1 | GlobalTheory.T.doubleLift_reduction_to_fockVectors_uniform | EXACT | BiAct, CenFock, LiftSum proved unconditionally | none |

## Details

### res:P6.S5.R08 (DEVIATION, corrected)
Lean: `nuRow D u j τ i = srcPar D u τ i + wSz D j τ - (N(j-1) + N j - 1 - 2 i)/2`, `srcPar` uses `(D.hcW u τ).e`, `wSz` uses
`(D.hc ρ).e (j-1)`; `kerPlace`, `SizeData₂.MAIN`, `kernelPlaceMeanBound`, `L6lo`, `SZbP`, `meanE g = (∑ σ, g σ)/[LL:Q]`,
`hExpl6 = SZbP + ∑_j kernelPlaceMeanBound - ∑_j L6lo - meanE (log ∘ kapR)`. The printed formulas agree with these (index shift
i = i'+1; e^u = e by the definition of words in res:P3.S4.R01). Fault (d): the remark used e both for the weights e_j(rho),
e_{l+1}(rho) and for the embeddings e: LL -> C in kappa_R(e) and the sum over e. Change: kappa_R(sigma) (sigma: LL -> C, "written
there kappa_R(e)") and the sum over sigma: LL -> C. The proof is unaffected.

### res:P6.S5.R12.L3 (DEVIATION, not corrected)
First root `GlobalTheory.LowForm.conjLift_lower_six (hA : AdelC R F) (h : Hk3.Core R F) (i) (hb : Sizes D i b) (ht : PrimeToHost R A.μ0)
(hσ : IsEmbOverK D σ s) (hv : IsExtVec ..) (hlog : logHookSum i (lab σ) = logHookSum i id) (hd : IsConjDatum R i σ ... th) :
∀ x ∈ (ker th)ᗮ, exp(lowB D i b) * ‖x‖^2 ≤ ‖th x‖^2`: a statement about the lift th of a conjugate datum. Its proof writes
th = projH ∘ T with a theta lift T (`exists_full_lift_six`, from `AdelC`), gets the scalars on the parts `partH = typePart ... A.μ0 R.triv`
(`parts_scalar_six`, `typePart_base`, `adjLev_triv`, `hookPlus_le`) and concludes with `lower_of_parts` (res:P6.S5.R12.L1). The printed
lemma states this middle part for an arbitrary self-adjoint idempotent and with the spanning of the type parts as hypothesis (i)
(Lean proves the spanning for projH from the core conditions). It is true and its printed proof (R11 (b) + R12.L1) is complete,
and the note after the Lean line says what was done. Restating the root would need the conjugate datum, which is introduced only in
Step (O3) of the proof of res:P6.S5.R12; no change was made. Editors: either accept the note, or move the lemma's Lean line to
name `parts_scalar_six`/`lower_of_parts` first and cite `conjLift_lower_six` as the formal context.

### res:P6.S6.R11 (DEVIATION, corrected)
Lean `GlobalTheory.RowReal.genPer_move (ch : Choice R) {μ0} (hL : R.toLevCh.Is μ0) ...`. The printed (iii) called the hypothesis "the
level-character datum is admissible at a base tuple mu_0", a phrase not defined in the paper (in Part VI "admissible" is defined for
choices only); the same Lean predicate `LevCh.Is μ0` is called "based at mu_0" in (H5) of res:P6.S6.R08 (a), in res:P6.S6.R09 and in
the proof of (i). Change: "whose level-character datum is based at a tuple $\mu_0$ (as in (H5) of \cref{res:P6.S6.R08}~(a))". The
rest of (i)-(iv) matches `genPer_conv` (witnesses C_F0 = x0 = 0 in the proof), `genPer_multilinear`, `genPer_move` (toPair: no swap for
`.top`, swap for `.chi`) and `gen_left` (witnesses 0, 0). For the editors (outside the batch): the definition of a row base in
P6_S6_b (line 108) and the proof of (iii) (line 1298) also say "admissible at mu_0"; `LevCh.Is` (19 clauses) is not spelled out in
the files read.

### NOT CHECKED
res:P6.S6.R08, res:P6.S6.R08.D1, res:P6.S6.R10a.D1, res:P6.S6.R10a, res:P6.S6.R13 are definitions of several dozen components each;
I unfolded only the parts named in the table and found no fault there. Not unfolded: R08 (a) H1-H18 and (c)-(d) beyond `Big`;
R08.D1 (a)-(h) field by field against `ChiGrid.GridData` and the Weil, volume and grid-choice records; R10a.D1 entirely; R10a (b)-(f)
(the SumOK clauses and FlipAt, UnfoldAt, JetsAt); R13 (a), (b), (d)-(g), (j)-(o).

### Notes on EXACT verdicts that rest on a stronger or composite form
- res:P6.S5.R03.L4 (e): the node gap hypothesis of `ForStepQ` is passed by `TwistCoef.coef_split` to
  `TwistLinModel.linearModel_at_twist`, whose proof names `hgap` only in its `intro` line (no `assumption`-style use).
- res:P6.S5.R04: the published inputs listed (A.5.8, A.6.3, A.5.9 via P4.S4.R03) are fewer than those used on the Lean path
  (`scalars_of_given_all` also uses HarishChandraFinite, DiscreteSeriesCover, HarishChandraModules, CasselmanWallach, HoweUnram); they
  enter through the cited results of P6_S3, whose statements do not list them either. The statement is true; not changed.
- res:P6.S6.R10b.L11-L14: stated under (AR1) (+ (AR2) for L14) and smoothness instead of `RulePar`, and L11-L13 without the
  Harish-Chandra input of `PairLift.Inputs`; the printed proofs use only these hypotheses.
