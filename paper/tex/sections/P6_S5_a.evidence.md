# Evidence for P6_S5_a (units P6.S5.R03 to P6.S5.R07)

Chunk: section "The scalar of a lift: positive multiples of $L$-values", first half.
Output: `paper/tex/sections/P6_S5_a.tex` (body only). Build: OK, 24 pages, 0 undefined control sequences, 63 undefined references (other sections, expected), 34 overfull boxes (all in `\Lean` lines and Lean names in ledgers; max 68pt).

Notation: the section opens with a "Notation of the section" block recalling, in mathematical form, the objects of P6.S3.R01 used here (chain datum, twist datum, stage, multiplicity space, metric with Schur relation, step, upward integral, adjoint vectors, covolume-one pair, doubling height, flat doubling integrand, real zeta function and real convergence, parameters, stepPar/chainPar, partial L-functions, holomorphic value, lower-block parameter, the constants zinv/blockL/locQ/idxQ/volOne, Hecke values, the constant kappa). These were read from the Lean definitions (STATEMENT-READ): `GlobalTheory.ChainOnto.Com`, `Com.Is`, `Com.S`, `PiLocalization₂`, `PiLocalization₂.Is`, `.CC`, `.KF`, `.pet`, `Step`, `Step.up`, `Step.pt`, `IsMet`, `ParFun`, `IsPar`, `stepPar`, `chainPar`, `intOff`, `coefW`; `GlobalTheory.ChainTw.Twist`, `Twist.Is`, `IsStage`, `IsStep`, `ForStageQ`, `ForStepQ`, `qPar`, `IsQFun`, `IsQ`, `blockL`, `zinv`, `locQ`, `levSet`, `IsLevMeas`, `zReal`, `IsMajOf`, `RealConv`, `flatInt`, `IsAdjVec`, `IsHval`, `dS`, `idxQ`, `volOne`, `Twist.S₀`, `kapOf` (file `Definitions/LatticeFrames/IsLevMeas.lean`, read in full); `GlobalTheory.Core.Rk.IP.integrand`, `wcoef`, `rcoef`, `hgtL`, `openOff`, `up`; `Formalism.IndefR.Lev.datY`, `levG`, `levChi`; `Formalism.L2.DIV.lev`, `parLev`, `LevDat`; `GlobalTheory.LFun.Bounded`, `Converges`, `LSD`, `dSfun`, `eulerProd`, `seg`; `GlobalTheory.Cont.HolValueAt`; `Formalism.IndefR.Lift.IsSchur`; `GlobalTheory.Core.Rk.IP.hgtL_props` (statement: continuity, 0 < ht <= 1, product formula on openOff).
Notation note for the editors: letters with fixed meaning are not reused; the Lean step index k is written as the lift index j (step from level j-1 to j), the twist index (Lean `t : T`) is written $\varsigma\in\mathrm{Tup}$ (t is the step rank), elements of multiplicity spaces are $\upsilon$ (u is a word), the finite test function is $\Phi^{\rm fin}$ (f = 2n), the majorant is $\mathfrak h$ (a = xb), the residue cardinality is $N_v$ (q is the auxiliary prime). New local notation (to be proposed to the editors): $\Xi_z$, $z_{\mathbb R}$, $\mathcal L_{\mathfrak s}$, $\mathcal U^S_{\mathfrak s}$, $\zeta^{-1}_P(a,c)$, $\mathrm{bl}_j$, $\mathrm{loc}_Q$, $\mathrm{idx}_P$, $\mathrm{vo}_P$, $\kappa(\varphi,\mathbf v;H_0)$, "Petersson ratio", "upward lift", "top lift", reached sets $\mathrm{Re}_\varsigma(c,h)$, $H_E(S',c)$.

---------------------------------------------------------------------

## P6.S5.R03 Proposition (Twist places: peeling the local doubling integral) — Split REQUIRED

Statement: Lean `GlobalTheory.ChainTw.QPeel` (part (i)) and `GlobalTheory.ChainTw.LevInt` (part (ii)), proved by `GlobalTheory.T.chainTwistPlacesIntegralPeel_of_doubling` (= `GlobalTheory.ChainTw.Peel.qPeel_holds`) and `GlobalTheory.T.chainLevelIntegralRealZeta_of_twisted_transform_laws` (= `GlobalTheory.ChainTw.LevIntProof.levInt`). The first Lean root `chainTwistPlacesIntegralPeel_of_doubling : UnramifiedDoublingGL -> CuspRapidDecay -> ∀ D, QPeel D` is the statement of part (i): confirmed (STATEMENT-READ, wrapper PROOF-READ).
Disagreement with the sketch: the statement_sketch was empty ("kind: proposition. Status:"); the statement was taken from Lean. The census (C6-R25) states LevInt with `(∫ z_R) * conj<u1,u2>`; Lean agrees.

Lemma list (the "real lemmas" of the proof, labels res:P6.S5.R03.L1 ... L7):
- L1 Integration over one place: `GlobalTheory.T.integral_split_finite_place_fubini` = `GlobalTheory.Core.Rk.FubiniPlace.integral_split_place` — PROOF-READ (whole proof, lines 25-166); written proof follows it (product measure, skew maps, Fubini).
- L2 The level set: `GlobalTheory.T.thetaChainStage_finiteLevel_eq_product_localLevels` = `GlobalTheory.ChainTw.LevLoc.levLoc` — PROOF-READ (lines 87-196 with `mem_lev_iff`, `red_local`, `finE_gAt_mem_St`). Sub-lemmas STATEMENT-READ: `GlobalTheory.T.finitePart_mem_frameStabilizer_iff_local_stabilizer`, `latticeReduction_eq_one_of_local_component_one`, `exists_open_principal_congruence_finitely_many_primes`, `isCompact_finite_adelic_subgroup_integral_open`, `map_restrict_isHaar_of_open_product_compact`. The written proof replaces the last two by the standard facts (closed subgroup of compact stabiliser; image of Haar measure on G_inf x K) — equivalent route.
- L3 Support at the principal places: `GlobalTheory.T.twistedChain_coefficient_supported_principal_level` = `GlobalTheory.TwSuppLev.supp_at_principal` — PROOF-READ (structure: by contradiction, support-disjointness, Heisenberg relations, vanishing). Sub-lemmas STATEMENT-READ only: `GlobalTheory.TwSuppLev.gAt_mem_levG_of_supp` (via `principalPlace_component_stabilises_lattice_twisted`, `principalPlace_component_mem_level_of_reduction`), `GlobalTheory.T.heisenberg_fix_and_kill_theta_off_support_move`, `GlobalTheory.T.heisenberg_combination_comm_fockPolynomialVectors`, `GlobalTheory.T.weilMatrixCoefficient_eq_zero_of_heisenberg_relations`. LEDGER (rem:P6S5a.ledgerR03 (a)).
- L4 Local data at a twist place: STATEMENT-READ only: `GlobalTheory.T.exists_charts_at_twist_places_chain` (dom 1), `GlobalTheory.T.splitPlaceChart_parahoric_level_stabiliser_height` (dom 100), `GlobalTheory.T.lower_block_parameter_twist_L_factor` (dom 25), `GlobalTheory.T.weilCoefficient_splits_localFactor_twistPlace` (dom 6); `GlobalTheory.T.linearModel_splitPlace_twist_schwartzBruhat` (lean_root; not opened). LEDGER (rem:P6S5a.ledgerR03 (b)). The written "proof" of L4 states that it is not reproduced.
- L5 Twisted doubling integral at a split place: `GlobalTheory.T.unramifiedDoublingIntegral_twisted_place_eigenvector` = `GlobalTheory.TwistedZeta.local_zeta_twisted` — PROOF-READ (lines 213-381), and `GlobalTheory.TwistedZeta.lower_eigen` — PROOF-READ (lines 137-211). The local definitions read: `GlobalTheory.ParHecke.IsGen`, `IsCoType`, `IsTOp`, `IsReps`, `IsHgt`, `genVal`, `typeSpace`, `GlobalTheory.IndefiniteRowSideFullHecke.VolumeFlatSection.parahoric`, `mem_parahoric`, `InSupp`, `datum`, `GlobalTheory.SplitWeil.om`, `ip`, `IsUnitVol`, `KO`, `IsTame`, `GlobalTheory.GLDoubling.lFactor`, `invNormFactor`. Ingredients: (a) `GlobalTheory.T.biInvariant_eigenfunction_eq_mul_zonalSpherical` (dom 77) — STATEMENT-READ, cited as Macdonald's theory of zonal spherical functions (my citation; the archive proves it, `GlobalTheory.ZonalUnique.eq_mul_zonalInt`, dom 76); (b) `GlobalTheory.T.twistedPlace_doubleCoset_volume_and_disjoint` (dom 47) — STATEMENT-READ, LEDGER; (c) `GlobalTheory.T.weilRep_chainStep_matrixCoefficient_twisted` (dom 38) and `GlobalTheory.T.support_parahoricBiTransforming_doubleCosets` — STATEMENT-READ, LEDGER; (d) `lower_eigen` PROOF-READ, resting on `GlobalTheory.T.lowerBlockCoefficient_isSphericalHeckeEigen` (= tracing-queue item `GlobalTheory.LowerHeckeEig.coeff_isEigen`, dom 88) and `GlobalTheory.T.unramifiedTwist_sphericalFunction_reindex` (dom 9) — both STATEMENT-READ, LEDGER; (e) `GlobalTheory.T.unramified_doubling_sum_GL_convergent_L_value` (dom 17, uses `Published.UnramifiedDoublingGL`) — STATEMENT-READ, cited as A.5.8; (f) `GlobalTheory.integral_biInvariant_hasSum_doubleCoset` — STATEMENT-READ, replaced in the text by countable additivity over double cosets.
- L6 Local factorisation at a twist place: `GlobalTheory.T.flatIntegrand_localFactor_splits_twistPlace` = `GlobalTheory.ChainTw.OnePlace.local_factor` — PROOF-READ (lines 164-252) with `transport`, `exists_haar`, `rcoef_eq_coef`, `val_type`, `hgt_split`, `hgt_one` (all PROOF-READ). Inputs: L4, L5, A.6.3 (`memL2_of_cusp_form`), `conj_multiplicityValue_mem_cuspFormsArchimedeanKFinite` (STATEMENT-READ).
- L7 Level integral: `GlobalTheory.ChainTw.LevIntProof.levInt`, `flatInt_mul_lev`, `pet_tr`, `hgtL_real_lev`, `rcoef_conj`, `leftInv_val` — PROOF-READ. Inputs STATEMENT-READ: `GlobalTheory.ChainOnto.ZetaNeProof.coefW_mul_lev`, `GlobalTheory.ChainOnto.mult_equiv_real`, `hgtL_props`, `hgt_one_components`. The transformation law (`LevelLawQ`, P6.S3.R05) is a hypothesis.
- Proposition: `GlobalTheory.ChainTw.Peel.qPeel_holds` — PROOF-READ (lines 27-140): induction over subsets of Q, Fubini at each twist place, vanishing off the level set at principal places. Uses `GlobalTheory.LevelPlaces.injOn_under` (STATEMENT-READ).

Tracing queue: `GlobalTheory.LowerHeckeEig.coeff_isEigen` (88) — located as the proof of `lowerBlockCoefficient_isSphericalHeckeEigen`; its statement is used (fact (d) of L5 via `lower_eigen`); proof not read. Sub-cone `GlobalTheory.ZonalUnique.eq_mul_zonalInt` (76): fact (a) of L5, cited.
Results used not in deps: A.5.8 and A.6.3 (hypotheses of the Lean root; deps list only P6.S3.R01/R04/R05 — please add A.5.8, A.6.3); P6.S3.R02 is not used here.
Ledger entries (rem:P6S5a.ledgerR03): (a) the three steps of L3; (b) L4; (c) facts (b), (c), (d) of L5.

---------------------------------------------------------------------

## P6.S5.R04 Proposition (Exact formula for one step)

First Lean root `GlobalTheory.T.twistedThetaChain_step_adjoint_scalar : ∀ D, SoftQ D → UpParQ D → UpQ D → QOfVal D → UpVal D → StepExactNS D → LFull D → Restore D → StepLam D` — confirmed as the statement of part (ii) (StepLam). Part (i) is `StepExactNS`, root `GlobalTheory.T.thetaLiftChainStep_exact_innerProduct : ∀ D, HeckeFormNS D → SoftQ D → QPeel D → LevInt D → StepExactNS D`.
Sketch empty; statement from Lean.
- `GlobalTheory.ChainTw.stepLam_of_ns` — PROOF-READ (lines 27-58).
- `GlobalTheory.ChainTw.ExactNS.stepExactNS` — PROOF-READ (lines 77-170); helper statements `ExactNS.up_conj`, `petersson_conj`, `up_leftInv` (STATEMENT-READ; elementary).
- `GlobalTheory.Core.Rk.SW.HeckeFormNS`, `NSAt`, `GlobalTheory.Core.Rk.IP.up` — definitions read (the form of A.5.9 used).
- L1 `GlobalTheory.ChainTw.invFam_bounded` — PROOF-READ (lines 59-95); its inputs `GlobalTheory.LFun.ConjPlace.map_inv_of_isParamVec`, `eq_map_inv_of_isParamVec`, `GlobalTheory.T.firstMemberParameter_inv_of_chainParameter_inv`, `conjPl_ne_of_isSplit` STATEMENT-READ (ledger).
- L2 `GlobalTheory.ChainNS.ChainNS` (definition read), `GlobalTheory.T.chain_each_step_splitPlace_without_excludedParams` (dom 24) — STATEMENT-READ only; LEDGER.
- L3 `GlobalTheory.ChainTw.Check.const_eq` — PROOF-READ; `idx_vol` STATEMENT-READ, re-proved in the text from the definitions (one line).
- Other inputs (STATEMENT-READ): `GlobalTheory.T.chain_stage_forms_twisted_level_le_finer_level`, `GlobalTheory.ChainOnto.conj_stage_val_mem_A0_and_cartan_frame`, `GlobalTheory.ChainOnto.WittTwo.wittIndex_lt_and_two_split` (= P4.S4.R00b), `GlobalTheory.T.twistedChainStep_fockVectors_spherical_offS`, `GlobalTheory.ChainOnto.LevelFacts.levFacts`, `GlobalTheory.hermitian_adjoint_exists_unique`.
Results used not in deps: P4.S4.R00b (Witt index, places above 2); P6.S5.R03 lemmas; A.5.8, A.6.3 (through R03). P6.S3.R03a items (i) LFull and (iv) Restore are used (in deps).
Ledger (rem:P6S5a.ledgerR04): L2; the conjugation symmetry in L1; three P6.S3.R01-level facts in (i) (to be stated in P6.S3.R01 if they are not there).

---------------------------------------------------------------------

## P6.S5.R05 Proposition (The constants do not depend on the twist) — Ready C

First Lean root `GlobalTheory.T.realDatumNormShrink_of_scalarHypotheses : Given R F → RNrm R` — this is only the norm statement (part of (ii)). The unit also states RChain, RangeX, NormX, RMeas, RVol, RUnif, RowPar, IPDict (definitions in lean_roots) with their proving theorems from the census: `realTupleTwistedChain_of_scalarHypotheses`, `realFormsRangeMultiplicity_of_scalarHypotheses`, `realLastStageNormalized_of_scalarHypotheses`, `realMeasureUniformInTuple_of_thetaLiftScalar`, `realQuotientVolumeGrowth_of_scalarHypotheses`, `twistedChain_step_constants_tuple_indep`, `rows_of_part_have_part_params_first_chain_member`, `schurProduct_typings_agree_thetaChain`. Disagreement with the sketch: RUnif needs, besides `Given`, the node gap, `RealZetaQ` (P6.S3.R03) and `Restore` (P6.S3.R03a(iv)), and is derived from RMeas, RVol, RNrm; the printed statement adds the node gap in (iii).

STATEMENT PASS (partial). Unfolded: the definitions in `Definitions/LatticeFrames/StepExactNS.lean` (read in full: `trivAt`, `comR`, `twR`, `stY`, `stX`, `RangeX`, `stepY`, `stepX`, `toCC`, `RChain`, `NormX`, `RMeas`, `RVol`, `RNrm`, `IsUnif`, `RUnif`, `RowPar`, `IPDict`), `Formalism.IndefR.Mult.IsMultIP` ("Petersson ratio"), `LabelSettingScalars.rowPart`, `badPl`. The realisation datum `Formalism.IndefR.Links.RealDat` (LinksDefs.lean 516-623, fields read) and `GlobalTheory.LiftRows.Given` (fields: core, params, irr, types, guard, gapR) with `GlobalTheory.Hk3.Core` (lev, grp, fam, models, chain, thP) and the structures `RealDat.IsGrp`, `IsFam`, `IsModels`, `IsChain`, `IsThP` (LinksChar.lean 100-339, read) are described in the text by the components used and by "the realisation hypotheses (G)"; they are NOT unfolded field by field. Remaining Lean bundles in the statement: the realisation datum and (G); also "row part" and "Satake parameter of an eigensystem" (`IsSysParamD`) are referred to P6.S6.R43a / P6.S3.R01. This is recorded as a LEDGER (rem:P6S5a.ledgerR05): a defining unit for the indefinite realisation datum is missing (natural place: Part XIV, P14.S2.R31).

Proofs read:
- `GlobalTheory.ChainTw.RNrmProof.rNrm_of_given` — PROOF-READ (lines 29-84); key input `GlobalTheory.T.nrm2_twisted_eq_untwisted_mul_prod_zinv` STATEMENT-READ (ledger).
- `GlobalTheory.ChainTw.rChain_of_given` → `GlobalTheory.ChainTw.RModel.rChain`, `stages`, `steps`, `twist_of` — PROOF-READ; `com_is`, `xiR_ne` partially read (first lines), STATEMENT-READ otherwise.
- `GlobalTheory.ChainTw.rangeX_of_given` — PROOF-READ (one line, `GlobalTheory.DefiniteMult.range_top` STATEMENT-READ).
- `GlobalTheory.ChainTwNorm.normX` — PROOF-READ (lines 51-110): delta = finrank W * prod ||v0_tau||^2 / ||a||^2; inputs `top_injective`, `unfolding_schur_orthogonality_definite_coefficients`, `baseW_of_given` STATEMENT-READ.
- `GlobalTheory.RealMeasOne.one_real_measure` — PROOF-READ (lines 169-189); `models_good`, `eq_map_of_lev`, `eq_of_measLevW` STATEMENT-READ.
- `GlobalTheory.ChainTw.VolScale.rVol_of_given` — PROOF-READ (lines 126-155); `twistedLevel_relIndex_eq_prod_parabolicIndices`, `vol_step` STATEMENT-READ.
- `GlobalTheory.ChainTw.UnifFree.rUnif_of` via `unifY`, `unifX`, `mu_ratio`, `isHval_tuple`, `ipTh_self` — PROOF-READ (lines 30-208); inputs `GlobalTheory.FockCoefIndep.coef_indep_exponents`, `GlobalTheory.ChainTw.StepExpTw.twStepExpVac`, `GlobalTheory.FockProdCoef.ipTh_ptOf_glue`, `GlobalTheory.Size.exists_isCovolOne` STATEMENT-READ.
- `GlobalTheory.ChainTw.IPDictPf.main` / `ipDict`, `isInnerProduct_of_isMet'`, `exists_vec`, `exists_tprod_ne` — PROOF-READ.
- `GlobalTheory.ChainTw.rowPar_of_chain` (lines 103-219) — NOT read; only the list of called lemmas was extracted (`heckeOperator_inverseCoset_conj_eigenvalue`, `isParamFunV_iff_isSysParamD_of_level`, `level_spherical_off_S`, `exists_param_bounded`, `CuspRapidDecay`). The proof of (iv) "row parameters" in the text is INFERRED from these names and statements; ledger.
Mechanism statements of (ii) (normalisation by the level, index of the parahoric, measure of the support of the twisted vector) are INFERRED from the statements of the cited lemmas; flagged in the ledger.
Results used not in deps: P6.S3.R03 (RealZetaQ), P6.S3.R03a(iv) (Restore), P6.S5.R03.L2, P6.S5.R03.L5 (vector delta), A.6.3, P6.S6.R43a, P14.S2.R31 (pointer only).

---------------------------------------------------------------------

## P6.S5.R06 Theorem (Each lift scales Petersson products by a positive multiple of an L-value)

First Lean root `GlobalTheory.T.thetaChainStep_positive_scalar_standingHypotheses : DiscreteSeriesCover → HarishChandraFinite → HarishChandraModules → CasselmanWallach → CuspRapidDecay → HoweUnram → WeilSiegelFormulaUnitary → (∀ D', HeckeFormNS D') → SiegelEisensteinContinuation → UnramifiedDoublingGL → … → Given R F → D.host.ccK = ⊤ → Scalars R` — confirmed (statement of the unit). The proof (`GlobalTheory.Core.Rk.ScalarsRow.scalars`, PROOF-READ) discards WeilSiegelFormulaUnitary, SiegelEisensteinContinuation and ccK = ⊤ (stated in the text).
Definitions read: `Scalars`, `ScalarsWith`, `StepScalar`, `TopScalar`, `IsUp`, `IsUpTop`, `topStep`, `reached`, `IsLValue`, `rowPart`, `badPl`, `EigSys`.
Proofs read:
- `GlobalTheory.Core.Rk.ScalarsRow.scalars_of_heckeFormNS` — PROOF-READ (node gap from `P.nodeGap_ge_cubic_rank` via `harishChandraNodesFarApart_of_cubic_node_gap`).
- `GlobalTheory.ChainTw.scalars_of_given_all` — PROOF-READ (lines 48-68, the assembly of all inputs).
- `GlobalTheory.ChainTw.scalars_of_realisation` and the whole file `ChainStepScalarsOfRealisation.lean` — PROOF-READ: `sesq_eq_of_tprod`, `adjVec_unique`, `eq_zero_of_ip`, `isUp_iff`, `isUpTop_iff`, `GoodAt`, `reached_good`, `conj_step`, `pos_ratio`, `mid_scalar`, `top_key`, `top_scalar`. This resolves the census open point: kappa_j = K / <w0,w0>'_D, real and positive by `pos_ratio`, independent of the tuple because the adjoint vector w0 is determined by It_j (independent of the tuple) and the pure-tensor metric (unique, `sesq_eq_of_tprod`), and K is the uniform constant of RUnif; the top scalar is (K/<w0,w0>)/delta.
- Inputs used as numbered results: P6.S3.R02 (SoftQ, MetEx, FinDim), P6.S3.R03 (node gap, RealZetaQ), P6.S3.R03a (LFull, LPos, Restore), P6.S3.R04 (UpParQ, UpQ, QOfVal), P6.S3.R05 (LevelLawQ, UpSpan, UpAdj, UpVal), P6.S5.R03, R04, R05.
Disagreement with the sketch: the sketch says "every reached element at stage j-1 has an adjoint lift at stage j"; Lean (StepScalar) also says the Petersson ratio of the lifts is kappa_j l_j times that of the sources, for ALL pairs of reached elements, and the top step goes to the definite Hilbert module H_{X'} with the inner product of H (not the multiplicity metric). Printed as in Lean.
Results used not in deps: P4.S5.R01 (HoweUnram, hypothesis), A.6.1, A.6.2 (hypotheses passed to P6.S3 results), A.5.8, A.5.9.

---------------------------------------------------------------------

## P6.S5.R07 Corollary (The chain operator; injectivity of its adjoint; comparison with the pair scalars) — Ready C

First Lean root `GlobalTheory.T.thetaLift_adjoint_scalarFormula_injective : … → Given R F → D.host.ccK = ⊤ → R.Sb = R.Pg → (∀ t P, Good R t P → conjPl P = P → FixAll R t P) → ∀ SF, IsSF R SF → BForm R SF ∧ UpInj R` — confirmed; the printed statement is (i) BForm and (ii) UpInj. AForm, Scal, MatchUp, UpInjW, IsLval (lean_roots, definitions) are STATEMENT-READ; AForm/Scal are discussed in rem:P6S5a.pairs and not proved here (census: "AForm proved elsewhere"; `GlobalTheory.ScalAll.scal_of_aForm_bForm` not resolved in the index, as the note says). Disagreement with the sketch: items (iii) AForm and (iv) Scal of the sketch are not part of the first root; they are described in a remark only.
STATEMENT PASS: `BForm`, `UpInj`, `IsLval`, `Hk3.EEc`, `Hk3.IsSF`, `Hk3.Good`, `Hk3.FixAll`, `Hk3.VacFix`, `Hk3.SchurAll`, `Hk3.Wcc` read and unfolded to: the c-eigenpart H_E(S',c) of the row Hilbert module, S_F = places below P_R, the vacuum-fixing condition at conjugation-stable good primes. The hypothesis R.Sb = R.Pg is printed (Sb described as the finite set of primes of the realisation containing P_R, by `fam_Sb`) and flagged as unused (`_hSb` in the proof). Remaining Lean bundles: (G) as for R05.
Proofs read:
- `GlobalTheory.Core.Rk.UpInjRow.upInj` — PROOF-READ (lines 32-39).
- `GlobalTheory.ChainScalar.bForm` — PROOF-READ (lines 350-385); `eq_smul_of_inner`, `eq_adjoint_of_inner`, `Lifts`, `exists_lifts`, `top_dn`, `top_eq_adjoint`, `mem_rowPart`, `inner_adjoint`, `eec_le` — PROOF-READ (lines 109-125, 257-346).
- `GlobalTheory.Core.Rk.upInj_of_bForm`, `GlobalTheory.Core.Rk.UpInjScal.exists_lvals` — PROOF-READ.
- STATEMENT-READ only (ledger rem:P6S5a.ledgerR07): `GlobalTheory.T.thetaLift_adjoint_keeps_spherical_parts_off_tuple` (dom 14), `GlobalTheory.Hk3.schurAll_of_cuspRapidDecay`, `schurConstant_goodRow_projector_invariant`, `isInnerProduct_zero_iff_isMultiplicityInner`, `GlobalTheory.SchurPolar.isMultiplicityInner_inner`, `GlobalTheory.Hk3.OpsRows.exists_opsE`, `GlobalTheory.AdjointInjectiveOfParts.adjoint_inj_of_parts` (replaced in the text by the finite-dimensional argument: the image of Theta Theta* contains every part, so it is surjective).
- New lemma written: res:P6.S5.R07.L1 (the adjoint of the chain operator is the top lift) = `inner_adjoint` with `exists_lifts`, `top_eq_adjoint`.
Results used not in deps: P6.S5.R05, P4.S5.R01, A.6.3; P5.S2.R08a (in deps) is not used by the proof that was read.

---------------------------------------------------------------------

## Ledger entries (Appendix D), with Lean entry points
1. P6.S5.R03.L3 support at principal places: `GlobalTheory.TwSuppLev.gAt_mem_levG_of_supp`, `GlobalTheory.T.heisenberg_fix_and_kill_theta_off_support_move`, `GlobalTheory.T.weilMatrixCoefficient_eq_zero_of_heisenberg_relations`.
2. P6.S5.R03.L4 local data at a twist place: `GlobalTheory.T.exists_charts_at_twist_places_chain`, `GlobalTheory.T.splitPlaceChart_parahoric_level_stabiliser_height`, `GlobalTheory.T.lower_block_parameter_twist_L_factor`, `GlobalTheory.T.weilCoefficient_splits_localFactor_twistPlace`.
3. P6.S5.R03.L5 facts (b), (c), (d): `GlobalTheory.T.twistedPlace_doubleCoset_volume_and_disjoint`, `GlobalTheory.T.weilRep_chainStep_matrixCoefficient_twisted`, `GlobalTheory.T.lowerBlockCoefficient_isSphericalHeckeEigen` (= `GlobalTheory.LowerHeckeEig.coeff_isEigen`, the tracing-queue item), `GlobalTheory.T.unramifiedTwist_sphericalFunction_reindex`.
4. P6.S5.R04.L2 split place without excluded parameters: `GlobalTheory.T.chain_each_step_splitPlace_without_excludedParams`; and in L1 `GlobalTheory.T.firstMemberParameter_inv_of_chainParameter_inv`.
5. P6.S5.R05: realisation datum and (G) not unfolded (`Formalism.IndefR.Links.RealDat`, `GlobalTheory.LiftRows.Given`, `GlobalTheory.Hk3.Core`); inputs listed in rem:P6S5a.ledgerR05, including `GlobalTheory.T.nrm2_twisted_eq_untwisted_mul_prod_zinv` and `GlobalTheory.ChainTw.rowPar_of_chain` (not read).
6. P6.S5.R07: `GlobalTheory.T.thetaLift_adjoint_keeps_spherical_parts_off_tuple`, `GlobalTheory.Hk3.OpsRows.exists_opsE`, `schurConstant_goodRow_projector_invariant`.

## Page count
Harness: OK, pages = 24 (planned about 24).

---------------------------------------------------------------------

## REVIEW RESPONSES (referee, review file paper/tex/reviews/P6_S5_a.review.md)

Rebuilt under the name P6_S5_a: OK, 29 pages, 0 undefined control sequences, 85 undefined references (all to other sections or Appendix A), 15 overfull boxes (Lean lines; max 66pt). All 157 Lean names in Lean lines resolve (rhq sig).

- R04.1 (major, Restore cited as non-existent "P6.S3.R03a(iv)"): fixed. New lemma res:P6.S5.R04.L0 (Restoring the Euler factors at the twist places), statement = Lean `GlobalTheory.ChainTw.Restore` (STATEMENT-READ; `restore_holds` PROOF-READ; sub-lemmas `twistEulerFactors_restore_quotientLValues`, `twistEulerFactors_restore_normalizingFactor`, `chainTwistPlaces_split_unramifiedQuotients` STATEMENT-READ), proved in the text from P6.S3.R03a(i), (C3),(C4),(C7), L4(c), the identity theorem and the Euler product of d^S (formula of d^S added to the notation block, read from `LFun.dSfun`, `dv`, `etaFam`, `eulerFac`). Citations in R04(ii), R05(iii), R06 now point to it. EDITORS: `GlobalTheory.T.chainTwistEulerFactorsRestore_proof` was in no unit; please register res:P6.S5.R04.L0 and re-run the order check.
- R04.2 (minor, "R03a(i)" for item (ii)): fixed; the proof now cites P6.S3.R03a(ii) with H = H_{j-1}.
- R04.3 (minor): R04(i) split-place hypothesis written out (NSAt unfolded); R04(ii) now states that L^S((1+t)/2, B (x) mu_j^{-1}) converges absolutely and is non-zero (proved in the proof via P6.S3.R03a(ii)).
- R04.4, R04.5 (minor): "(second Lean lemma)" replaced by a ledger reference; ledger remark rewritten without Lean names, with the remark on how the descent could be derived; Lean line added after the remark.
- R05.2 (major, RealZetaQ cited to P6.S3.R03): fixed. New lemma res:P6.S5.R05.L1 (Non-vanishing of the archimedean zeta integral) = Lean `ChainTw.RealZetaQ`, theorem `GlobalTheory.T.twistedChain_realZeta_nonvanishing`; proof follows `RealZetaTw.realZetaTw` (PROOF-READ, lines 34-151): joint harmonics and zeta law from P6.S3.R03(b), highest weight vectors from A.6.2, factorisation (F), Haar product (H), coefficient bound (B) used as stated (ledger). R05(iii) now assumes A.6.2 besides the node gap. EDITORS: register the lemma (missing unit).
- R05.3 (major, (iv) row parameters inferred): fixed. `ChainTw.rowPar_of_chain` (lines 103-219) PROOF-READ; the printed proof follows it; inputs `ConjVal.conj_values_hecke`, `heckeOperator_inverseCoset_conj_eigenvalue`, `isParamFunV_iff_isSysParamD_of_level`, `FinZeta.ParamBound.exists_param_bounded` STATEMENT-READ (ledger). (iv) now assumes A.6.3 for its first sentence (Lean `rows_of_part_have_part_params_first_chain_member` has `CuspRapidDecay`).
- R05.4 (minor, mechanism of (ii) inferred): the proof now says explicitly that the three mechanisms are the statements of the ledgered inputs.
- R05.1 / R06.1 / R07.1 (major, realisation datum and (G) undefined): NOT REPAIRED (needs a defining unit for `Formalism.IndefR.Links.RealDat`, `GlobalTheory.LiftRows.Given`, `GlobalTheory.Hk3.Core`, row part and eigensystems; outside this chunk). Pointers corrected: P14.S2.R31 is described as the later existence theorem, the remark states that no defining unit exists.
- R06.2 (minor, "c_K = T" printed): replaced by "a condition on the host field".
- R06.3 (minor): Step 1 now cites R05(iv) for the existence of B; q_j, q_m renamed kappa'_j, kappa'_m (q is a fixed letter).
- R06.4 (minor): inputs cite res:P6.S5.R04.L0 and res:P6.S5.R05.L1.
- R07.2 (minor): L1 now assumes A.6.3 and says which assertions of R06 (a),(b) are used; finite-dimensionality of H_E, H_{X'} attributed to (G).
- R03.1 (major, L4 wholly ledgered): (c) and (d) now proved (closed form (eq:P6S5a.qclosed) of qPar by induction, L-factor computation); (c),(d) generalised to all 0 <= i < m as in Lean; (a),(b),(e) and the existence data remain in the ledger, with `linearModel_splitPlace_twist_schwartzBruhat` recorded as the input of (e).
- R03.2 (minor, L3 Step 3): written out from the Heisenberg equivariance (P6.S3.R01 (8)) and the translation law of the pairing (`ThetaPairingLaws.ipO_laws`, ledger), following `ChainOnto.coef_zero_of_heis_relations` (PROOF-READ). Step 2 restated with Z_h = (g,1)^{-1}.(-y_h) as in Lean.
- R03.3 (minor, L5 fact (a)): psi_alpha now described as a Borel-spherical function (Lean `IsBorelSph`), omega_alpha as the zonal spherical function; marked as having no Appendix A entry (EDITORS: add an entry, Macdonald ch. IV), ledgered.
- R03.4 (minor): L5 assumes A.5.8; L6 assumes A.5.8 and A.6.3.
- R03.5 (minor): L1 stated for any hermitian space V (Lean `HSp D`).
- R03.6 (minor): R03(ii) now quantifies the covolume-one pair and the majorant.
- R03.7, R03.8 (minor): ledger remark R03 rewritten without Lean names; Lean line added after it; "Lean lemmas" removed from the proofs of L3, L4.
- Whole file, letters (minor): idele x -> y_varpi (notation block, L4, L6, as in P6.S3), generic vector x of L5 -> Psi, d (determinants) -> gamma_0 / explicit determinants, q_j -> kappa'_j, exponent kappa of "bounded" -> rho_1 (rank rho_0). NOT REPAIRED, proposed to the editors (W6): a for Petersson ratios and a_s, x/y for lifts and elements of H_{X'}, u_i in H_E, b in the proof of R07.L1, f_0,f_1,f_2 and n in the proofs of L1, L3, k_P for residue fields.
- Whole file, notation (minor): dictionary to the notation of P6.S3.R01 added at the start of the notation block; value chi(w) at a fixed uniformiser made explicit.
- Whole file, Lean names in ledger remarks (minor): all four ledger remarks now carry their entry points in a Lean line after the remark.
- Deps to add (for the editors): R03: A.5.8, A.6.3; R04: P4.S4.R00b, A.5.8, A.6.3; R05: A.6.2, A.6.3, P6.S3.R02, P6.S3.R03; R06: A.6.1, A.6.2, A.6.3, A.5.8, A.5.9, P4.S5.R01; R07: A.6.3, P4.S5.R01.


## CLOSURE (closing editor, job P6_S4_b+1, 2026-11-30)

Ledger remarks: 4 before (rem:P6S5a.ledgerR03, R04, R05, R07); 2 after (rem:P6S5a.ledgerR03 rewritten to one item; rem:P6S5a.ledgerR05
rewritten to the definitional gap). rem:P6S5a.ledgerR04 and rem:P6S5a.ledgerR07 are kept with their labels and Lean lines and retitled
"Formal sources of ..." (no open item). PR = PROOF-READ, SR = STATEMENT-READ. Build `P6_S5_a_close`: 33 pages (29 before), 0 undefined
control sequences, 106 undefined references (all to labels of other files present in label_index.tsv, plus the equation label
eq:P6S3:closed of P6_S3.tex).

| Ledger | item | kind | Lean read | action |
|---|---|---|---|---|
| R03 (a) | L3 Step 1 | (3) | `TwSuppLev.gAt_mem_levG_of_supp` SR, `principalPlace_component_stabilises_lattice_twisted`, `principalPlace_component_mem_level_of_reduction` SR | sentence + pointer |
| R03 (a) | L3 Step 2 | (4) | `HalfSep.sep` PR, `IsThetaAt`, `IsSBHalf` PR (definitions) | finite Fourier argument written |
| R03 (a) | translation law | (3) | `ThetaPairingLaws.ipO_laws` SR | sentence + pointer |
| R03 (b) | L4 existence of varpi, y_varpi, charts, mu_chi | (3) | `T.exists_charts_at_twist_places_chain` SR | sentence + pointer |
| R03 (b) | L4 (a), (b) | (3) | `ChartTwist.chart_dict` PR (top level), children sizes | sentences + pointer |
| R03 (b) | L4 (e) | (3) | `T.weilCoefficient_splits_localFactor_twistPlace` SR, `T.linearModel_splitPlace_twist_schwartzBruhat` SR | linear model + factorisation sentence + pointers |
| R03 (c) | L5 fact (a) (zonal spherical functions) | (2) | `T.biInvariant_eigenfunction_eq_mul_zonalSpherical` SR | Macdonald ch. IV; App. A request; proved in Lean |
| R03 (c) | L5 fact (b) (double cosets) | (3) | `T.twistedPlace_doubleCoset_volume_and_disjoint` SR | method sentence + pointer |
| R03 (c) | L5 fact (c) (Weil coefficient) | (3) | `T.weilRep_chainStep_matrixCoefficient_twisted` SR, `T.support_parahoricBiTransforming_doubleCosets` SR | method sentence + pointers |
| R03 (c) | L5 fact (d) (lower-block eigenfunction) | (5) | `LowerHeckeEig.coeff_isEigen` PR (lines 81-159), `T.unramifiedTwist_sphericalFunction_reindex` SR | sketched; STILL OPEN (rem:P6S5a.ledgerR03) |
| R04 | L1 conjugation symmetry | (1) | `LFun.ConjPlace.eq_map_inv_of_isParamVec`, `map_inv_of_isParamVec` SR | cited res:P6.S3.R02.ledger (ii) + pointers |
| R04 | L1 descent from chainPar to B | (4) | `T.firstMemberParameter_inv_of_chainParameter_inv` SR | cancellation argument from eq:P6S3:closed written |
| R04 | L2 as a whole | (4) | `ChainNS.chainNS_holds` PR, `ChainOnto.QuotVal.val_quot_ne_one` PR, `T.heckeChar_value_split_prime_not_root_of_unity` SR, `T.small_entries_and_strings_avoid_excluded_norm_powers` SR | proof written (Chebotarev split prime, closed form, absolute values, Hecke value not a root of unity) |
| R04 | R04 (i) inclusion of multiplicity spaces | (1) | `T.chain_stage_forms_twisted_level_le_finer_level` SR | cited res:P6.S3.R02 (j) + pointer |
| R04 | R04 (i) Cartan datum and majorant | (3) | `ChainOnto.conj_stage_val_mem_A0_and_cartan_frame` SR | sentence + pointer |
| R04 | R04 (i) Fock tensors spherical off S | (3) | `T.twistedChainStep_fockVectors_spherical_offS` SR | sentence + pointer |
| R05 | realisation datum, (G), row part, eigensystems not defined | (5) | `Formalism.IndefR.Links.RealDat`, `LiftRows.Given`, `Hk3.Core` (field names) | identified with the real datum of P6_S4_a and with (G1)-(G7) of P6_S4_b; full clause lists STILL OPEN (rem:P6S5a.ledgerR05) |
| R05 | L1 exponents, Fock vacuum | (3) | `T.twisted_chain_step_weil_exponents_fock_vacuum` SR | sentence + pointer |
| R05 | L1 (F) | (3) | `T.thetaInner_fockProduct_eq_prod_realPlaces` SR | sentence + pointer |
| R05 | L1 (H) | (3) | `T.integral_realUnitary_haar_eq_prod_Upq_haar` SR | uniqueness of Haar measure + pointer |
| R05 | L1 (B) | (3) | `T.realMatrixCoeff_fockVectors_le_doublingHeight_pow` SR | estimate sentence + pointer |
| R05 | (i) chain datum, stages, steps | (3) | `ChainTw.RModel.com_is`, `stages`, `steps` SR | pointers |
| R05 | (i) non-triviality of the twist characters | (3) | `ChainTw.RModel.xiR_ne` SR | pointer |
| R05 | (i) range statement | (3) | `DefiniteMult.range_top` SR | pointer |
| R05 | (i) Schur orthogonality of definite coefficients | (2) | `T.unfolding_schur_orthogonality_definite_coefficients` SR | A.6.7 (compact Schur orthogonality) + pointer |
| R05 | (ii) normalisation of measures by the level | (3) | `RealMeasOne.models_good` SR | pointer |
| R05 | (ii) index of the twisted level | (3) | `T.twistedLevel_relIndex_eq_prod_parabolicIndices` SR | Grassmannian count sentence + pointer |
| R05 | (ii) norm of the twisted step vector | (3) | `T.nrm2_twisted_eq_untwisted_mul_prod_zinv` SR | volume sentence + pointer |
| R05 | (iii) comparison of archimedean coefficients | (3) | `FockCoefIndep.coef_indep_exponents`, `ChainTw.StepExpTw.twStepExpVac`, `FockProdCoef.ipTh_ptOf_glue` SR | sentence + pointers |
| R05 | (iv) level groups at level 0 | (3) | `ChainTw.rowPar_of_chain` (evidence: PR by the referee) | sentence + pointer |
| R05 | (iv) conjugation law of Hecke eigenvalues | (3) | `T.heckeOperator_inverseCoset_conj_eigenvalue`, `ConjVal.conj_values_hecke` SR | sentence + pointers |
| R05 | (iv) comparison of parameters | (3) | `LFun.isParamFunV_iff_isSysParamD_of_level` SR | sentence + pointer |
| R05 | (iv) existence of parameters of bounded eigenfunctions | (2) | `FinZeta.ParamBound.exists_param_bounded` SR | res:P6.S3.R02.ledger (i) + pointer |
| R07 | invariance of H_E(S,c) under Theta Theta^* | (4) | `T.thetaLift_adjoint_keeps_spherical_parts_off_tuple` SR, `KeptRows.kept` PR (top level, skimmed) | argument written (partners on vacua, intertwining, adjoints) |
| R07 | Schur relations on all stages | (3) | `Hk3.schurAll_of_cuspRapidDecay` SR | sentence (A.6.3 + Schur's lemma) + pointer |
| R07 | top lift = adjoint via good-row projector | (3) | `ChainScalar.schurConstant_goodRow_projector_invariant`, `ChainScalar.isInnerProduct_zero_iff_isMultiplicityInner` SR | sentences + pointers |
| R07 | spanning of H_E by eigenparts | (3) | `Hk3.OpsRows.exists_opsE` SR | commuting normal family sentence + pointer |
| R07 | unused hypotheses (host field, A.5.3, A.5.4, S_b = P_R) | (3) | (as in the writer's evidence) | not a gap; kept in the retitled remark |

No printed statement of a numbered result was changed and no result was added. The paragraph "Realisation data" now identifies a
realisation datum with a real datum (paragraph Real data before res:P6.S4.R03.L1) and the realisation hypotheses (G) with (G1)-(G7) of
the paragraph before res:P6.S4.R05.L1 (same Lean records `RealDat`, `LiftRows.Given`): definition-only change for res:P6.S5.R05,
res:P6.S5.R06, res:P6.S5.R07.L1, res:P6.S5.R07. INFERRED (statement read, method phrase from the statement and the names of the lemmas
called): (B) of R05.L1, the index and norm computations of R05 (ii), facts (b), (c) of R03.L5, R03.L4 (a), (b), (e).

Editors' items of this file: notation note (line 7, letters and new local notation) - dismissed (no printed change; global notation
pass); "register res:P6.S5.R04.L0 / res:P6.S5.R05.L1" (lines 114, 118) - dismissed, blueprint-only (labels are in label_index.tsv);
Appendix A entry for Macdonald's uniqueness of spherical functions (line 128) - applied as an Appendix A request; reuse of the letters
a, x, u, b, f, n, k (line 133) - dismissed (local, bound in each statement or proof; renaming would change printed statements without a
Lean reason); deps to add (line 136) - dismissed, blueprint-only.

### DELEGATED TO THE FORMALIZATION (new pointers)
- `GlobalTheory.TwSuppLev.gAt_mem_levG_of_supp` (SR) - reduction comparison at a principal place.
- `GlobalTheory.PlaceTensor.halfWaves_span` (SR) - finite Fourier analysis on a finite abelian group.
- `GlobalTheory.T.heisenberg_fix_and_kill_theta_off_support_move` (PR via `HalfSep.sep`) - argument printed.
- `GlobalTheory.T.heisenberg_combination_comm_fockPolynomialVectors` (SR) - finite and archimedean parts commute.
- `GlobalTheory.ThetaPairingLaws.ipO_laws` (SR) - translation invariance of the pairing.
- `GlobalTheory.T.exists_charts_at_twist_places_chain` (SR) - existence of local data.
- `GlobalTheory.T.splitPlaceChart_parahoric_level_stabiliser_height` (SR; `chart_dict` PR top level) - chart dictionary.
- `GlobalTheory.T.linearModel_splitPlace_twist_schwartzBruhat` (SR, 44 declarations) - linear model at a split place (restricted tensor product).
- `GlobalTheory.T.weilCoefficient_splits_localFactor_twistPlace` (SR) - factorisation of the coefficient.
- `GlobalTheory.T.biInvariant_eigenfunction_eq_mul_zonalSpherical` (SR, 77 declarations) - classical (Macdonald) proved in the Lean.
- `GlobalTheory.T.twistedPlace_doubleCoset_volume_and_disjoint` (SR, 47) - coset count.
- `GlobalTheory.T.weilRep_chainStep_matrixCoefficient_twisted` (SR, 38), `GlobalTheory.T.support_parahoricBiTransforming_doubleCosets` (SR) - explicit computation.
- `GlobalTheory.T.unramified_doubling_sum_GL_convergent_L_value` (SR) - A.5.8 (b) summed over the Cartan cosets.
- `GlobalTheory.T.lowerBlockCoefficient_isSphericalHeckeEigen`, `GlobalTheory.T.unramifiedTwist_sphericalFunction_reindex`, `GlobalTheory.TwistedZeta.lower_eigen` - cited for the open item, not routine delegations.
- `GlobalTheory.LFun.ConjPlace.eq_map_inv_of_isParamVec`, `GlobalTheory.LFun.ConjPlace.map_inv_of_isParamVec` (SR) - as in P6_S3.
- `GlobalTheory.T.firstMemberParameter_inv_of_chainParameter_inv` (SR) - argument printed.
- `GlobalTheory.SplitChoice.exists_split_prime` (SR) - Chebotarev.
- `GlobalTheory.T.heckeChar_value_split_prime_not_root_of_unity` (SR, 13), `GlobalTheory.T.heckeCharQuotient_ne_one_completelySplitPrime` (PR via `val_quot_ne_one`) - classical property of algebraic Hecke characters.
- `GlobalTheory.T.chain_each_step_splitPlace_without_excludedParams` (PR via `chainNS_holds`) - assembly, printed.
- `GlobalTheory.T.chain_stage_forms_twisted_level_le_finer_level`, `GlobalTheory.ChainOnto.conj_stage_val_mem_A0_and_cartan_frame`, `GlobalTheory.T.twistedChainStep_fockVectors_spherical_offS` (SR) - facts on the objects of P6.S3.R01.
- `GlobalTheory.T.twisted_chain_step_weil_exponents_fock_vacuum`, `GlobalTheory.T.thetaInner_fockProduct_eq_prod_realPlaces`, `GlobalTheory.T.integral_realUnitary_haar_eq_prod_Upq_haar`, `GlobalTheory.T.realMatrixCoeff_fockVectors_le_doublingHeight_pow` (SR) - inputs of R05.L1.
- `GlobalTheory.ChainTw.RModel.com_is`, `GlobalTheory.ChainTw.RModel.stages`, `GlobalTheory.ChainTw.RModel.steps`, `GlobalTheory.ChainTw.RModel.xiR_ne`, `GlobalTheory.DefiniteMult.range_top`, `GlobalTheory.T.unfolding_schur_orthogonality_definite_coefficients` (SR) - R05 (i).
- `GlobalTheory.RealMeasOne.models_good`, `GlobalTheory.T.twistedLevel_relIndex_eq_prod_parabolicIndices`, `GlobalTheory.T.nrm2_twisted_eq_untwisted_mul_prod_zinv` (SR) - R05 (ii).
- `GlobalTheory.ChainTw.StepExpTw.twStepExpVac`, `GlobalTheory.FockCoefIndep.coef_indep_exponents`, `GlobalTheory.FockProdCoef.ipTh_ptOf_glue` (SR) - R05 (iii).
- `GlobalTheory.ChainTw.rowPar_of_chain`, `GlobalTheory.T.heckeOperator_inverseCoset_conj_eigenvalue`, `GlobalTheory.ConjVal.conj_values_hecke`, `GlobalTheory.LFun.isParamFunV_iff_isSysParamD_of_level`, `GlobalTheory.FinZeta.ParamBound.exists_param_bounded` (SR) - R05 (iv).
- `GlobalTheory.Hk3.schurAll_of_cuspRapidDecay`, `GlobalTheory.ChainScalar.schurConstant_goodRow_projector_invariant`, `GlobalTheory.ChainScalar.isInnerProduct_zero_iff_isMultiplicityInner`, `GlobalTheory.Hk3.OpsRows.exists_opsE`, `GlobalTheory.T.thetaLift_adjoint_keeps_spherical_parts_off_tuple` (SR) - R07.


## CLOSURE (second closing pass, 2 Dec 2026)

Ledger remarks: 2 before (rem:P6S5a.ledgerR03 with one item, rem:P6S5a.ledgerR05 with the definitional item); 0 after. Both
remarks keep their labels and Lean lines and are retitled "Formal sources of ..." (no open item). Build `P6_S5_a_close`: 38 pages
(33 after the first pass), 0 undefined control sequences, 108 undefined references (labels of other files, all in label_index.tsv,
plus the equation label eq:P6S3:closed of P6_S3.tex, as before). PR = PROOF-READ, SR = STATEMENT-READ.

| Ledger | item | kind | Lean read | action |
|---|---|---|---|---|
| R03 | fact (d) of the proof of res:P6.S5.R03.L5: the lower-block coefficient of a generic vector is a spherical Hecke eigenfunction (89 declarations under `LowerHeckeEig.coeff_isEigen`) | (4) | `TwistedZeta.lower_eigen` PR (lines 137-212); `LowerHeckeEig.coeff_isEigen` PR (lines 81-223); `LowerHeckeSupp.biType_lowU_emb` PR; `ParHeckeSupp.support_levi` PR; `ParHeckeSupp.eq_zero_of_mixed` PR; `ParHeckeCap.lowerUni_mem_cap` PR; `LowerHecke.repsBuild` PR; `HeckeLatIndex.index_identity` PR; `LowerHeckeCount.card_filter_eq` PR; definitions `ParHecke.IsReps`, `IsRepsK`, `IsGen`, `IsCoType`, `IsHgt`, `genVal`, `indic`, `ZonalCellDecomposition.IsBiType`, `LowerHecke.lowU`, `blockDet`, `mLat`, `preLat`, `SplitWeil.IsTame`, `IsUnram`, `KO`, `VolumeFlatSection.parahoric`, `CuspidalSupportClasses.unipLevel` PR; statements SR: `T.parahoricBiTransforming_lowerUnipotent_diag_value`, `T.lowerUnipotent_diag_doubleCoset_representatives`, `T.exists_finset_reps_maximalIdealMatrix_mod_mul`, `T.lowerUnipotent_blockDiag_cosets_distinct`, `T.exists_lowerUnipotent_blockDiag_coset_rep`, `T.card_filter_lowerHecke_reps_eq_relIndex_pow`, `T.unramifiedHeight_lattice_index_identity`, `HeckeLatIndex.hgt_mul_index`, `TypeDim.IwahoriBruhat.iwahori_bruhat`, `ParahoricLowerBlock.lower_block_tame`, `T.unramifiedTwist_sphericalFunction_reindex`, `TwistedZeta.twist_transport`, `T.lowerBlockCoefficient_isSphericalHeckeEigen` | written: local notation paragraph (eq:P6S5a.lu) and four new lemmas res:P6.S5.R03.L8 (vanishing of a bi-transforming function at lu(nu)j(m) off M_p + m M_p: Iwahori-Bruhat support argument with a unit torus element, block computation), L9 (coset representatives lu(nu)j(kappa_g) of P/(P cap a_s P a_s^{-1})), L10 (count ix_m(g)^r; height identity ix^2 H(mg) = q^{abs s} H(m); H(h)[..][..] = 1), L11 (eigenfunction identity of the normalised lower-block coefficient; unramified twist); fact (d) rewritten as a consequence of L11 and fact (a) |
| R05 | realisation datum and (G) not fully unfolded (full clause lists of the laws) | (1) | `Formalism.IndefR.Links.RealDat.IsChain` and its 11 clause abbreviations PR (LinksChar.lean 255-304); `RealDat.IsModels` and its 21 clauses PR (LinksChar.lean 165-254); `HMod`, `HMod.Is` PR (LinksDefs.lean 161-174); `RealDat.e0`, `EEat`, `CC`, `thDn` PR (LinksDefs.lean 630-655); `ScalarOnPartsFull.goodPart` PR; `Bridge.adInner` PR; `ChainTw.RModel.steps` PR; `ChainTw.RModel.stages` PR; `ChainTw.RModel.com_is` PR (skimmed: uses (G1), models_inf, chain_omegaX, chain_vX) | the object is defined in P6_S4_a (paragraph Real data) and (G) in P6_S4_b ((G1)-(G7)); the paragraph "Realisation data" now states the eleven chain laws and the model laws used in this section in ordinary mathematics (Weil data, twisted step vectors, theta functions, intertwiners, downward maps, Theta = e_0 o downward maps o iota; archimedean family, coefficient system and dual pairing of X', H_{X'} and H_E as Hilbert modules with their embeddings and inner products, Haar measures with fundamental domains); the remaining definitional item (complete clause lists of all laws of a real datum and of (G1)-(G7)) belongs to the defining units and is recorded there (rem:P6.S4.R03.ledger (ii), res:P6.S4.R05.ledger (iii)); request filed |

INFERRED (statement read, computation done here): the block computations in the proof of res:P6.S5.R03.L9 (they follow the statements
of `lowerUnipotent_blockDiag_cosets_distinct` and `exists_lowerUnipotent_blockDiag_coset_rep`, whose proofs were not read); the proof of
L10 (iii) (statement of `hgt_mul_index` read; Cartan reduction and diagonal computation written here). The proofs of L8, L10 (i), (ii),
L11 (i) and fact (d) follow the Lean proofs read. Note: the Lean `coeff_isEigen` treats the case H <= 0 separately; L10 (iii) shows
that a height function is positive, so the printed f uses H^{-r/2} without a junk value.

Changed statements: none. Added results: res:P6.S5.R03.L8, res:P6.S5.R03.L9, res:P6.S5.R03.L10, res:P6.S5.R03.L11 (first roots:
`T.parahoricBiTransforming_lowerUnipotent_diag_value`, `T.lowerUnipotent_diag_doubleCoset_representatives` with
`T.exists_finset_reps_maximalIdealMatrix_mod_mul` for (i), `T.card_filter_lowerHecke_reps_eq_relIndex_pow` for (i) with
`T.unramifiedHeight_lattice_index_identity` for (ii) and `HeckeLatIndex.hgt_mul_index` for (iii), `T.lowerBlockCoefficient_isSphericalHeckeEigen`
for (i) with `T.unramifiedTwist_sphericalFunction_reindex` for (ii)). L8-L11 are stated over an arbitrary non-archimedean local field,
as in the Lean (no characteristic restriction). Definition paragraph "Realisation data" elaborated (no statement changed); one phrase
in the paragraph before res:P6.S5.R07.L1 corrected (finite-dimensionality of H_E, H_{X'} is part of the definition of the Hilbert
modules, `HMod.fH`, not a model law).

Flagged proofs (task C): no unit of this file is flagged "proof repair" in audit_*.md; the referee's unrepaired items (R05.1, R06.1,
R07.1: realisation datum and (G) undefined) are the R05 item above. Editors' items (task D): none new in the evidence file since the
first pass (its decisions stand). Status sentences (task E): none found.

### DELEGATED TO THE FORMALIZATION (new pointers, second pass)
- `GlobalTheory.TypeDim.IwahoriBruhat.iwahori_bruhat` (SR) - classical Iwahori-Bruhat decomposition, proved from scratch in the formalization (Appendix A request).
- `GlobalTheory.T.exists_finset_reps_maximalIdealMatrix_mod_mul` (SR) - finiteness of M_p / g M_p (g M_p contains varpi M_p).
- `GlobalTheory.T.lowerUnipotent_diag_doubleCoset_representatives` (SR; `LowerHecke.repsBuild` PR) - block computation printed in the proof of L9.
- `GlobalTheory.HeckeLatIndex.hgt_mul_index` (SR) - Cartan reduction and diagonal computation, printed.
- `GlobalTheory.HeckeLatIndex.index_identity` (PR) - multiplicativity of indices, printed.
- `GlobalTheory.LowerHeckeCount.card_filter_eq` (PR) - column-wise count, printed.
- `GlobalTheory.LowerHeckeEig.coeff_isEigen` (PR) - the computation of L11 (i), printed.
- `GlobalTheory.T.unramifiedTwist_sphericalFunction_reindex` (SR, 9 declarations) - twist by an unramified character, printed.
- `GlobalTheory.TwistedZeta.lower_eigen` (PR) - assembly of fact (d), printed.

Note on the chain laws printed in "Realisation data": the individual predicates `IsWeilDatumO`, `IsStepVecOf`, `IsThetaFunO`, `IsItW`,
`Lift.IsChainIo`, `Lift.IsIo` were not unfolded here; their reading as "Weil datum / twisted step vector / theta function /
intertwiner / downward map in the sense of res:P6.S3.R01" rests on `ChainTw.RModel.steps` (PR), which packs exactly these clauses into
the step conditions `IsStep` of the twisted chain. The description of `HMod.Is`, `goodPart`, `e0`, `thDn`, `adInner` is PROOF-READ
from their definitions.

## EDITORIAL, 2 DEC 2026

Appendix A citations (job ED6_a):
- `res:A.7.7` cited at fact (a) of the proof of `res:P6.S5.R03.L5` (replacing the Macdonald reference and "it has no entry in Appendix A (an entry is requested)") and in `rem:P6S5a.ledgerR03`. Not used in `res:P6.S5.R03.L11`, which proves the eigen-identities only; its operators T_s are those of A.7.7.
- `res:A.7.8` (b) cited in the proof of `res:P6.S5.R03.L4` (height values), fact (b) of `res:P6.S5.R03.L5`, `res:P6.S5.R03.L10` (iii); (c) in the proof of `res:P6.S5.R03.L8` (the entry's form g = u x u' with u, u' in I_1 gives the u, u' upper triangular modulo p used there; Iwahori--Matsumoto reference replaced); (b), (c) in `rem:P6S5a.ledgerR03`.

Requests:
- P6_S6_f passes 1, 2: APPLIED in the proof of `res:P6.S5.R05.L1`: input (F) now cites `res:P6.S6.R42a.L12` (from the one-place identity `res:P6.S6.R42a.L11`), input (B) cites `res:P6.S6.R42a.L13` (doubling route) instead of "a direct estimate of the Gaussian integral"; "routine verifications" changed to "used". The Lean names printed here (`thetaInner_fockProduct_eq_prod_realPlaces`, `realMatrixCoeff_fockVectors_le_doublingHeight_pow`) are the first Lean roots of L12 and L13.
- P6_S3 passes 1, 2 and P6_S4_b pass 2: already satisfied. P6_S6_a pass 1: needs a writer.

No printed statement of a numbered result changed. Build P6_S5_a_ed2: 0 undefined control sequences, 0 multiply defined labels.

## STAGE C (NEEDS_WRITER)

Assigned row from `NEEDS_WRITER.md`:
- Line 49 (`[ED6_a]`, from `P6_S6_a` p1): `realisation-data unit should close P6.S6.R08.ledger items` — **Disposition: `ALREADY_SATISFIED`**.

Verification against Pass 3 (`P6_S4_b.tex`, `P6_S6_a.tex`, `P14_S2_i.tex`, `P11_S5_c.tex`, `P0_S2_b.tex`), Stage C Batch C1 (`P6_S4_a.stageC.md`, `P6_S6_a.stageC.md`), and verbatim `rhq.py` Lean source:
- All items formerly open in `rem:P6.S6.R08.ledger` (Pass 1 items (1)--(4), Pass 2 items (1)--(3)) and all realisation-data / standing-conditions `(G)` definitions were unfolded field-by-field in Stage A Pass 3 (5--6 Dec 2026) and independently audited in `P6_S4_b.referee3.md` and `P6_S6_a.referee3.md`:
  - `res:P6.S4.R05.D1` (`P6_S4_b.tex`): `FamIn`, `CSD`, `Face`, `CoefA`, `HMod`, `FormsL`, `LevCh` (17 fields), `Bridge.FamReal`, `RealDat` (56 additional fields);
  - `res:P6.S4.R05.D2` (`P6_S4_b.tex`): `LiftRows.Given` and `Hk3.Core` (`LevCh.Is` 19 clauses, `IsGrp` 5, `IsFam` 8 + `FamTie`, `IsModels` 21, `IsChain` 11, `IsThP` 7, `ParameterChoice'` citing `res:P0.S2.R04d`, `IsAbsIrrChar`, `GoodTypes`, `FWT.QGuard`/`QHalf`, `lamAt` gap);
  - `res:P6.S4.R05.D3` (`P6_S4_b.tex`): `WeilFull.IsWeilFull`, `RealDat.FullP`, `SphInertAtO`, `RealAtO`;
  - `res:P14.S2.R30ba.D1`~(a) (`P14_S2_i.tex`): `Formalism.L2.DIV.FamIn`;
  - `res:P11.S5.R07.D1`~(b) (`P11_S5_c.tex`): `Formalism.BasicNotions.NTypes.e0`;
  - `res:P6.S6.R08.D1`--`D6` and `res:P6.S6.R08.L1` (`P6_S6_a.tex`, plus `res:P6.S6.R10b.D2` in `P6_S6_b.tex`): grid/Weil/volume/choice axioms (`GridData`), realisation data and core laws (`RealDat`, `LevCh`, `Face`, `FamTie`, `SumChoice`, `LevCh.Is`, `Hk3.Core`), `WeilFull.RealAtO`, `oddE0`, local unfolding model (`unfTerm`, `FlatIntegrable`, `Tflip`, `aaScalar`), `IsSquareConst`, chain-vector identity (`RowTest.form_Th`), and `GridPre`; `rem:P6.S6.R08.ledger` was converted from `[Ledger]` to a non-Ledger `[Note]` remark.

Lean declarations read via `rhq.py` in Stage C:
- `rhq.py src`: `Formalism.IndefR.Links.RealDat`, `LevCh`, `LevCh.Is`, `Face`, `HMod.Is`, `RealDat.e0`, `RealDat.EEat`, `RealDat.thDn`, `RealDat.IsGrp`, `RealDat.IsFam`, `RealDat.IsModels`, `RealDat.IsChain`, `RealDat.IsThP`, `RealDat.models_HX`, `RealDat.models_HE`, `RealDat.chain_Th`; `Formalism.IndefR.Bridge.adInner`; `GlobalTheory.Hk3.Core`; `GlobalTheory.LiftRows.Given`; `GlobalTheory.IndefiniteRowSideFullHecke.CommutingLevelOperators.GoodTypes`; `Formalism.IndefR.FWT.QGuard`, `QHalf`; `Formalism.L2.DIV.IsAbsIrrChar`, `FamIn`; `Formalism.BasicNotions.NTypes.e0`; `Formalism.IndefR.WeilFull.RealAtO`; `GlobalTheory.RowClaim.HidaSetting`; `GlobalTheory.IndefiniteRowSideFullHecke.LabelSettingScalars.rowPart`, `EigSys`; `GlobalTheory.LFun.IsSysParamD`.
- `rhq.py file`: `Formalism/LocalToGlobal/IndefiniteReal/LinksChar.lean` (lines 85--340: all 5 `grp_*`, 8 `fam_*`, 21 `models_*`, 11 `chain_*`, and 7 `thP_*` clauses).
- `rhq.py sig`: `GlobalTheory.T.realDatumNormShrink_of_scalarHypotheses`, `GlobalTheory.T.thetaChainStep_positive_scalar_standingHypotheses`, `GlobalTheory.T.thetaLift_adjoint_scalarFormula_injective`, `GlobalTheory.ChiGrid.GridData`, `Formalism.MainNotions.StandardLatticesGL3.oddE0`, `GlobalTheory.FunObj.unfTerm`, `GlobalTheory.FunObj.IsSquareConst`, `GlobalTheory.RowTest.form_Th`, `GlobalTheory.Grid.GridPre`.

Local `\cref` updates in `P6_S5_a.tex`:
- Prose paragraph *Realisation data* (line 454): updated cross-references to point directly to `res:P6.S4.R05.D1`, `res:P6.S4.R05.D2`, `res:P0.S2.R04d`, `res:P14.S2.R30ba.D1`~(a), and `res:P6.S6.R08.D2`~(a)--(c), (e)--(j), (h)(M3), (M5).
- Non-Ledger remark `rem:P6S5a.ledgerR05` (line 487): removed stale sub-item reference `\cref{res:P6.S4.R05.ledger}~(iii)` and updated pointers directly to `res:P6.S4.R05.D1,res:P6.S4.R05.D2,res:P6.S4.R05.D3`, `res:P0.S2.R04d`, `res:P6.S6.R08.D2,res:P6.S6.R08.D3`, `res:P14.S2.R30ba.D1`~(a), `res:P11.S5.R07.D1`~(b), `rem:P6.S4.R03.ledger`~(ii), `res:P6.S4.R05.ledger`, and `rem:P6.S6.R08.ledger`.

No printed statement of a numbered result was changed and no numbered result was added. Ledger remarks: 0 before, 0 after (`ledger_delta = 0`).
Build `P6_S5_a_stC`: OK, 38 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character:` lines, 0 non-ASCII bytes, pure CRLF (560/560), 0 overfull boxes in edited lines, 75/76 unique `\cref`/`\eqref` targets in local labels or `label_index.tsv` (remaining 1 is `eq:P6S3:closed` in `P6_S3.tex`).


## STAGE C REFEREE

Blind Lean unfolding written first to `paper/tex/build/scratch_ref_stageC_P6_S5_a/blind_lean_notes.md` (all fields of `Formalism.IndefR.Links.LevCh`, `LevCh.Is`, `RealDat`, `RealDat.IsModels` (21 clauses), `RealDat.IsChain` (11 clauses), `IsGrp`, `IsFam`, `IsThP`, `HMod`, `HMod.Is`, `RealDat.e0`, `thDn`, `GlobalTheory.Hk3.Core`, `GlobalTheory.LiftRows.Given`, `CommutingLevelOperators.GoodTypes`, `FWT.QGuard`/`QHalf`, `LabelSettingScalars.rowPart`/`EigSys`, `LFun.IsSysParamD`/`IsSysParamOff`/`IsSysParam`, `ChainTw.Twist`/`Twist.Is`/`IsStage`/`IsStep`/`ForStepQ`/`RChain`/`RangeX`/`RowPar`, and all 33 declarations in the `\Lean` line of `rem:P6S5a.ledgerR05`, plus `Bridge.adInner`/`AdForms` and `Mult.IsMultIP`/`ipM`).

Audit of Stage C edits (`rem:P6S5a.ledgerR05` at line 486--489 and companion prose *Realisation data* at line 454) and `NEEDS_WRITER.md` row 49:
- Mechanical diff check vs `before_stageC/P6_S5_a.tex`: `0` deleted labels, `0` added labels, `22/22` `\Origin` lines preserved, `26/26` `\Lean` lines preserved, `0` open Ledger remarks before and after.
- `NEEDS_WRITER.md` row 49 (`ALREADY_SATISFIED`): independently confirmed against `P6_S4_b.tex` (`res:P6.S4.R05.D1`--`D3`, `res:P6.S4.R05.ledger`), `P6_S4_a.tex` (`rem:P6.S4.R03.ledger`~(ii)), `P6_S6_a.tex` (`res:P6.S6.R08.D2`--`D3`, `rem:P6.S6.R08.ledger`), `P14_S2_i.tex` (`res:P14.S2.R30ba.D1`~(a)), `P11_S5_c.tex` (`res:P11.S5.R07.D1`~(b)), and `label_index.tsv` (`res:P0.S2.R04d`). Every sub-item pointer added by Stage C (`(G2c)(3), (5)`, `(a)--(c)`, `(e)--(j)`, `(h)(M3), (M5)`, `(a)`, `(b)`, `(ii)`) verified verbatim in the target `.tex` files.
- Verdict on `rem:P6S5a.ledgerR05` before repair: `DEVIATION` (minor; `0` blockers, `0` majors). All mathematical/Lean claims and all 33 Lean entry points match Lean verbatim, but the final sentence of `rem:P6S5a.ledgerR05` (line 487) and the opening sentence of *Realisation data* (line 454) retained the stale pre-Pass-3 positional pointer `the paragraph before \cref{res:P6.S4.R05.L1}`, which now refers to `\emph{The criterion} (DN)` (`P6_S4_b.tex:236--239`) rather than the introductory paragraphs (`P6_S4_b.tex:4--18`, `51--75`) preceding `res:P6.S4.R05.D1`.
- Repair applied in place: updated line 454 to `the labels $\mu\in\mathrm{Tup}$ of \cref{res:P6.S4.R05.D1} and the opening paragraph before it` and line 487 to `in the paragraph \emph{Hecke operators and eigensystems} before \cref{res:P6.S4.R05.D1}`.
- Compile (`P6_S5_a_stCref`): `OK`, 38 pages, `0` undefined control sequences, `0` multiply defined labels, `0` `Missing character:` lines in `main.log`, `0` non-ASCII bytes, pure CRLF (560/560), `0` overfull boxes on edited lines, `74/75` unique `\cref`/`\eqref` targets resolved locally or in `label_index.tsv` (remaining `1` is pre-existing `eq:P6S3:closed` in `P6_S3.tex`).
