# Evidence for chunk P6_S9_b (writer)

Unit: **P6.S9.R06** "Separation by period functionals" (theorem, NOVEL; tag [Origin F | Mode prove | Evidence SR | Ready C | Split REQUIRED]).

Printed as: Definition `res:P6.S9.R06.D1` (+ Ledger), Lemmas `res:P6.S9.R06.L1` to `res:P6.S9.R06.L11` (Ledger remarks after L2, L3, L6, L7, L8, L9, L10), Theorem `res:P6.S9.R06` (+ final Ledger `res:P6.S9.R06.Ledger`).

Lean root of the unit: `UpperTheory.Lit.functionalsSeparate_of_howeUnram_of_siegelWeil` (proves `GlobalTheory.IndefiniteRowSideFullHecke.LevelPlusSubgroup.FunctionalsSeparate`; confirmed by reading).

## 1. Lean declarations read

### PROOF-READ (body read; the printed argument follows it)
- `UpperTheory.Lit.functionalsSeparate_of_howeUnram_of_siegelWeil` (theorem; assembly).
- `UpperTheory.Lit.real_functionals_separate_of_hypothesis` (theorem; assembly).
- `UpperTheory.Lit.bessel_separate_of_step_gap` (theorem; assembly: SizeGap, GoodRows, RowConv, WeakSep imply FunctionalsSeparate).
- `UpperTheory.Lit.Bur.separate_of_burGapPos` (theorem proof, choice of rho_0, xi_0 with alpha_w(rho_0,xi_0) != 0).
- `UpperTheory.Lit.Bur.factor_gap`, `topLine_gap`, `sepLine_gap`, `GlobalTheory.SepRows.mul_prod_of_separately`, `GlobalTheory.TopLineProof.bilin_prop` (L10 Steps 1, 5, 6, 7).
- `UpperTheory.Lit.Bur.topCfg` (L10 Step 2).
- `GlobalTheory.SepRows.SepProof.theta_lifts_separate_of_separating_data` (L10 Step 4; the three analytic facts it calls are statement-read).
- `UpperTheory.Lit.Bur.lastVertex_besselDatum_isFrame_isGeneric` (L10 Step 2; its three helpers statement-read).
- `UpperTheory.Lit.Bur.BurPos.burGapPos_of_bmu` (147 lines; L9).
- `GlobalTheory.SepRows.weakSep_of_steps`, `GlobalTheory.SepRows.WeakSepPf.exists_reach_of_span`, `integrableOn_corePeriod_rapidlyDecreasing`, `rapidDec_of_rapidRow`, `nonempty_coreVol` (L8).
- `GlobalTheory.SepRows.offQ_of_sizeRows` (L8, (OffQ) from (R1)).
- `GlobalTheory.SepRows.sizeGap_of_sizes`, `GlobalTheory.RowSizes.sizes_of_sizeRows` (L1).
- `GlobalTheory.SepRows.rowTower_of_step` (L4, induction on the row index).
- `GlobalTheory.SepRows.multT_apply_rapidDec`, `bplusConv_col` (L5).
- `GlobalTheory.Asc.ascent_of_rungs` (L7 induction on NZJ/NZB).
- `GlobalTheory.PeriodNePf.exists_kf`, `GlobalTheory.PeriodNePf.real_translate` (L6 Steps 2, 3).
- `GlobalTheory.SepRows.exists_model_of_enum` (L2 Step 1).
- `GlobalTheory.SepRows.Good.levRow_sub`, `Good.principalRowLevelCharacter_trivial`, `Good.congLev_le_Kg`, `Good.princGL_le_princAt`, `Good.g_mem` (L11).
- `UpperTheory.Lit.Bur.burGapPos` (L9 wrapper over `CompanionTheory.Bmu.besselMapUniqGap`).

### STATEMENT-READ (statement or definition read; body not reconstructed or not needed)
- Definitions unfolded for the statement pass (see Section 4): `FunctionalsSeparate`, `Separates`, `SizeRows`, `coefPlus`, `Cols`, `levPlus`, `rowForm`, `RealDat.EEat`, `RealDat.e0`, `Mult.goodPart`, `LevCh.dat0`, `LevelP.triv`, `SepRows.Rows`, `levRow`, `GridData.Weil.Over`, `GridData.RealVec`, `GridData.Datum`, `GridData.CosAt`, `ChiGrid.Cos`, `Weil.datum`, `Weil.cosVec`, `FunObj.liftP`, `PathConv`, `rowPath`, `thetaChi`, `ThetaConv`, `Bplus`, `BplusConv`, `besInt`, `pairVec`, `fPsiPhi`, `FConv`, `SepRows.part`, `RapidRow`, `per0`, `ChiGrid.gap`, `cloudLen`, `q0`, `q0Av`, `rPrAv`, `Bur.HasGap`, `GapAtLeast`, `IsHCParam`, `SepRows.SizeGap`, `RowModels`, `RowStep`, `RowTower`, `RowConv`, `RowRapid`, `CoreModels`, `PeriodNe`, `CoreOnto`, `Ascent`, `WeakSep`, `GoodRows`, `TopSep`, `SepBes`, `CoefTensor`, `Asc.NZB`, `Asc.NZJ`, `Asc.Rung0`, `Asc.RungB`, `Asc.RungJ`, `Asc.TowerEx`, `RealBessel.besselForms`, `IsBesselForm`, `IsFrame`, `IsGeneric`, `IsCharWith`, `unipRad`, `IsEmb`, `Bur.BurGapPos`, `CompanionTheory.Bmu.BesselMapUniqGap`.
- Parameter-record fields used: Q9 `heightBound_ge_rank_cubic`, Q10 `nodes_gap`, Q14 `level_split`; host axiom `pde_level`.
- `GlobalTheory.RowArrow.lifts_neg`, `GlobalTheory.PairLift.RuleLift.pairLifts`, `GlobalTheory.PairLift.cuspAll_of_lowAll`, `lowAll_of_lowFock`, `GlobalTheory.LowerMembersRule.lowFock`, `GlobalTheory.RealPlaceTheta.exists_record_theta_all`, `GlobalTheory.T.exists_seesaw_pair_of_theta_data`, `GlobalTheory.GridParD.pairPar_X`, `GlobalTheory.DatumFock.isFockVacAt_of_isThetaAt`, `GlobalTheory.VecTheta.isThetaFunO_of_thetaAt` (L3).
- `GlobalTheory.ChainModels.goodPar_parB`, `GlobalTheory.GridParDCount.isRegular_parD`, `card_parD`, `GlobalTheory.GridJoin.dualPar_shift_counts`, `exists_isEnum_of_regular`, `GlobalTheory.SepRows.isHCParam_dual_parV`, `GlobalTheory.SignedHC.Model.nMinus_parD`, `GlobalTheory.SepRows.coreModels_of_upq`, `GlobalTheory.T.exists_discreteSeriesModel_of_orthonormalBasis_cartan`, `GlobalTheory.Published.DiscreteSeriesUpqExists` (L2).
- `UpperTheory.Lit.Cusp.exists_cusp_form_theta_period_ne_zero` (451), `UpperTheory.Lit.realInputE_holds` (960), `UpperTheory.Lit.Branch.RealInputE`, `UpperTheory.Lit.Branch.periodNe_of_eigen` (652), `UpperTheory.Lit.Branch.packEx_of_eigen` (143), `GlobalTheory.T.gridDepth_pays_every_loss`, `GlobalTheory.T.integral_eq_zero_of_orthogonal_real_translates` (24), `GlobalTheory.T.period_eq_zero_of_vanishing_on_kFinite_values` (4), `exists_bound_multiplicity_value_exceeds_half`, `norm_cuspForm_le_of_shortLine`, `unipotentPeriod_value_lipschitz_realOneParameter`, `poincareSeries_pairing_ne_zero_of_large_level`, `exists_multT_eq_poin` (L6).
- `GlobalTheory.T.existsGoodGridFrames_of_depthFixed` (1352), `GlobalTheory.T.dependence_fixed` (30), `GlobalTheory.T.nonvanishing_thetaTower_bottom_rung`, `GlobalTheory.T.fourierJacobi_to_bessel_nonvanishing_tower` (71), `GlobalTheory.T.bessel_to_fourierJacobi_nonvanishing_tower` (120), `GlobalTheory.T.fockConjugates_span_depth_data` (226), `GlobalTheory.T.gridLiftsFixedByCongruenceDepth_of_depthData`, `GlobalTheory.T.firstRow_data_have_depth`, `GlobalTheory.Asc.Frames`, `Frames.Ends`, `Frames.Good` (L7; frame definitions not unfolded).
- `UpperTheory.Lit.Bur.frame_normal`, `isDSHpk_tr`, `UpperTheory.Lit.Bur.irreducible_unitary_rep_iso_harishChandraType`, `contIrred_compactUnitaryGroup_rep_isUnitarizable`, `contragredient_conj_definiteUnitary_isContIrred`, `chi_eq`, `casselmanWallachCont_finite_sum_sobolev_forms`, `CompanionTheory.Bmu.besselMapUniqGap`, `CompanionTheory.Lime.BM.uniqGap_holds` (L9).
- `UpperTheory.Lit.Bur.Gap.fit_gap`, `lowsOver_of_sizeRows`, `gapOver_parD`, `GlobalTheory.T.besselPeriodCorankOne_additive_bounded_compact`, `exists_compact_meets_besselTopRationalOrbits`, `besselPeriodCorankOne_simultaneous_rightTranslate`, `besselPeriodCorankOne_rightTranslate_unipotent`, `GlobalTheory.T.isBesselFrame_of_besselDatum_realPlace`, `besselCharacter_realPlace_unipotent_eq_trace`, `standardChar_trace_single_realPlace`, `GlobalTheory.CoefTensorProof.coefTensor`, `GlobalTheory.T.dualCoefSpace_isTensorOverRealPlaces` (L10).
- `UpperTheory.Ram.Fun.coprime_QSq_of_splitK`, `coprime_condN_of_splitK`, `not_dvd_of_splitK` (L8).
- `GlobalTheory.GLq.ESerTie`, `RealDat.grp_record` (H2, H11; statement only).

## 2. Disagreements between sketch and Lean
- The sketch speaks of a "Schwartz datum Phi". In Lean `Phi` is a coset datum: `Phi_i` in Hom(Lambda_{i+1,0}, Lambda_{i,0}) modulo m Hom (GridData.Datum / CosAt); the theta function used at step i is the coset vector of Phi_i, and the Schwartz-type freedom is carried by the real vector rho (polynomials in the matrix variables). The paper follows Lean (D1 (c)).
- The statement quantifies over the Eisenstein-series tie (H2) and the group record (H11), but neither is used in the proof (Lean `bessel_separate_of_step_gap` never consumes them). Recorded in the theorem statement.
- The theorem also assumes the theta local inputs, Howe duality for unramified pairs (A.5.10) and the convergent Siegel-Weil formula (A.5.4); these are hypotheses of the Lean root (`ThetaLocalInputs`, `HoweUnram`, `SiegelWeilUnitaryConvergent`), not mentioned in the sketch.
- x_0 can be taken to be the threshold x_1 of L6 (the Poincare-series step); `SizeGap` itself needs no lower bound on x (Lean gives x = 0 there).
- The separating pair (rho, xi) is chosen uniformly in phi (quantifier order of `Separates`: exists rho xi, for all t in EEat, ...); the sketch is ambiguous on this. The paper follows Lean.
- L10 Step 3 takes a different route from Lean `coefTensor`: the paper uses the explicit W^+ = tensor of nabla_N(Lambda_tau) (P6.S6.R10, P5.S2.R17) rather than a general tensor decomposition from irreducibility under commuting actions.
- L7: the description of frames (Bessel data B_s, Jacobi data J_s, lattices Gamma_s, end and goodness conditions) is partly INFERRED from the definitions of `NZB`, `NZJ`, `Rung0/RungB/RungJ` and the statement of `TowerEx`; the inner structure of `Frames`, `Frames.Ends`, `Frames.Good` was not unfolded.

## 3. Results used that are not in the unit's deps
Unit deps (blueprint): P2.S4.R01a, P3.S1.R16, P3.S1.R07, P3.S1.R19, P3.S4.R05, P4.S3.R11, P4.S3.R11d, P4.S3.R13, P4.S3.R13a, P4.S3.R13b, P4.S3.R13c, P5.S2.R08a, P5.S2.R11, P5.S2.R17, P6.S4.R02, P6.S6.R15, P6.S6.R17, P6.S6.R43a, A.4.3, A.5.1, A.8.5.

Cited and in deps: P3.S4.R05, P4.S3.R13c (c), P5.S2.R17, P6.S4.R02, A.8.5.

Cited but NOT in deps:
- P2.S4.R01b (f = 2n <= k), P3.S4.R01, P3.S4.R02, P3.S4.R03 (size data and Harish-Chandra data), P3.S4.R04a (parameter record Q1-Q14), P3.S4.R04b (block-length record).
- P6.S3.R01 (models, level groups, multiplicity spaces (M1)-(M5)), P6.S4.R05 (the action of Gamma at P_g), P6.S6.R08 (real data, row nodes, B^+, theta_chi), P6.S6.R10 (coefficient system W^+), P6.S6.R10b.Inputs (theta local inputs), P6.S6.R13 (Bessel and Jacobi data and periods), P6.S6.R18, P6.S6.R19 (unfolding identities, cited only in the L7 Ledger), P6.S6.R43d (i) (uniqueness of Bessel maps under a gap; source of L9).
- A.5.4, A.5.10, A.5.11 (Ledger of L3 only), A.6.1, A.6.2, A.6.3, A.6.7.

Deps not cited directly (used only through P6.S4.R02 or the ledgered statements): P2.S4.R01a, P3.S1.R07, P3.S1.R16, P3.S1.R19, P4.S3.R11, P4.S3.R11d, P4.S3.R13, P4.S3.R13a, P4.S3.R13b, P5.S2.R08a, P5.S2.R11, P6.S6.R15, P6.S6.R17, P6.S6.R43a, A.4.3, A.5.1.

## 4. STATEMENT PASS (Ready C)
Every predicate of the Lean statement of `FunctionalsSeparate` is printed in mathematical terms; no Lean identifier appears in the printed statement of `res:P6.S9.R06` or in D1.
- `SizeRows` (with `gap D 1`, `q0Av`, `rPrAv`, `cloudLen`, `q0`): unfolded into (R1)-(R13) of D1 (a), including h_gr = max(ceil(N_P^3 + n_R^7 + n_R^3 sqrt(l_cl)), 2N_P^3 + 2r + 15, ceil(48 n_R^2 sqrt m)) and the auxiliary primes q_0, p_*.
- `RealDat.EEat R R.triv` with `goodPart`, `levS` (= levG), `LevCh.dat0`, `LevelP.triv` (H = {1}, chi = 1), `RealDat.e0`: unfolded into K_Y, its trivial level character, e_0 and E(R) in D1 (b).
- `SepRows.Rows`, `levRow`: Rows(M) = Mult(M, K_Y(g_0 g_1)), D1 (b).
- `GridData.Weil.Over`: "lies over R", D1 (b).
- `GridData.RealVec`, `GridData.Datum`, `CosAt`, `Cos`, `Weil.datum`, `Weil.cosVec`, `liftP`, `rowPath`, `PathConv`, `thetaChi`, `ThetaConv`: real vectors, data, coset vectors, theta^{(i)}, Conv^{(i)}, D1 (c).
- `Cols`, `coefPlus`, `pairVec`, `Bplus`, `besInt`, `BplusConv`, `fPsiPhi`, `FConv`, `rowForm` (= PiTensorProduct.lift t w, i.e. the value phi(w)): the period pairing f and Conv_f, D1 (d), and the theorem display.
- `per0`, `RapidRow`, `SepRows.part`: D1 (c), (e).
- `Bur.HasGap`, `GapAtLeast`, `IsHCParam`: D1 (f).
- Left at name level (as in the Ledger remark after P6.S6.R08, recorded in `res:P6.S9.R06.D1.Ledger`): `RealDat` (100 fields), `FamIn`, `LevCh` / `LevCh.Is` (20 clauses), `GridData`, `GridData.Weil`, `FunObj.Vol`, `Vol.IsRow`, coset-vector axioms `Weil.cosVec_is`, internals of `coefPlus` (read in P6.S6.R10), `RealDat.e0` internals via `Lev.gaL` and `RealDat.eG`, `GLq.ESerTie` (H2), `RealDat.grp_record` (H11).

## 5. Ledger entries (not reconstructed; Lean entry points)
1. L2 (`res:P6.S9.R06.L2.Ledger`): enumerations of the row and core parameters by regular integral HC parameters with the right number of minus signs. Entry points `GlobalTheory.ChainModels.goodPar_parB` (i = 0), `GlobalTheory.GridParDCount.isRegular_parD`, `card_parD`, `GlobalTheory.GridJoin.dualPar_shift_counts`, `exists_isEnum_of_regular`, `GlobalTheory.SepRows.isHCParam_dual_parV`, `GlobalTheory.SignedHC.Model.nMinus_parD` (i >= 1), `GlobalTheory.SepRows.coreModels_of_upq` (core).
2. L3 (`res:P6.S9.R06.L3.Ledger`): the single-lift statement `GlobalTheory.RowArrow.lifts_neg` with `PairLift.RuleLift.pairLifts`, `cuspAll_of_lowAll`, `lowAll_of_lowFock`, `LowerMembersRule.lowFock`, `RealPlaceTheta.exists_record_theta_all`, `T.exists_seesaw_pair_of_theta_data` (archimedean stable-range theta correspondence, A.5.11); parameter relation `GridParD.pairPar_X`; Fock-vacuum property `DatumFock.isFockVacAt_of_isThetaAt`, `VecTheta.isThetaFunO_of_thetaAt`.
3. L6 (`res:P6.S9.R06.L6.Ledger`): Step 1 (Poincare series) `UpperTheory.Lit.Cusp.exists_cusp_form_theta_period_ne_zero` (451), from `UpperTheory.Lit.realInputE_holds` (960), `UpperTheory.Lit.Branch.packEx_of_eigen` (143), `GlobalTheory.T.gridDepth_pays_every_loss` (C_F >= 6510); the orthogonality statement `GlobalTheory.T.integral_eq_zero_of_orthogonal_real_translates` (24) and the density statement `GlobalTheory.T.period_eq_zero_of_vanishing_on_kFinite_values` (4).
4. L7 (`res:P6.S9.R06.L7.Ledger`): (T) `GlobalTheory.T.existsGoodGridFrames_of_depthFixed` (1352) with `GlobalTheory.T.dependence_fixed` (30); rungs `GlobalTheory.T.nonvanishing_thetaTower_bottom_rung`, `GlobalTheory.T.fourierJacobi_to_bessel_nonvanishing_tower` (71), `GlobalTheory.T.bessel_to_fourierJacobi_nonvanishing_tower` (120), with `GlobalTheory.T.fockConjugates_span_depth_data` (226), `GlobalTheory.T.gridLiftsFixedByCongruenceDepth_of_depthData`, `GlobalTheory.T.firstRow_data_have_depth`; frame definitions `GlobalTheory.Asc.TowerEx`, `Frames`, `Frames.Ends`, `Frames.Good`.
5. L8 (`res:P6.S9.R06.L8.Ledger`): `UpperTheory.Ram.Fun.coprime_condN_of_splitK` / `not_dvd_of_splitK` (a prime of split class does not divide Q_S q d), used at statement level.
6. L9 (`res:P6.S9.R06.L9.Ledger`): `UpperTheory.Lit.Bur.frame_normal` (normal form of frames; Gram-Schmidt sketch printed), `isDSHpk_tr` (transport printed), `UpperTheory.Lit.Bur.irreducible_unitary_rep_iso_harishChandraType`, `contIrred_compactUnitaryGroup_rep_isUnitarizable`, `contragredient_conj_definiteUnitary_isContIrred`, `chi_eq`, `casselmanWallachCont_finite_sum_sobolev_forms`; source `CompanionTheory.Bmu.besselMapUniqGap` (= P6.S6.R43d (i)).
7. L10 (`res:P6.S9.R06.L10.Ledger`): gap of the last row model `UpperTheory.Lit.Bur.Gap.fit_gap` (via `lowsOver_of_sizeRows`, `gapOver_parD`; about 300 lines of parameter-list combinatorics); the three properties of B^+ `GlobalTheory.T.besselPeriodCorankOne_additive_bounded_compact` (+ `exists_compact_meets_besselTopRationalOrbits`), `besselPeriodCorankOne_simultaneous_rightTranslate`, `besselPeriodCorankOne_rightTranslate_unipotent` (changes of variables printed); frame and genericity helpers `GlobalTheory.T.isBesselFrame_of_besselDatum_realPlace`, `besselCharacter_realPlace_unipotent_eq_trace`, `standardChar_trace_single_realPlace`.
8. D1 (`res:P6.S9.R06.D1.Ledger`): structures left at name level (see Section 4).

Fully proved in the text (relative to cited results and the ledger entries): L1, L2 Step 1, L4, L5, L6 Steps 2-3, L7 induction, L8, L9 reduction, L10 assembly (Steps 1, 3-7), L11, and the theorem from L1-L11.

## 6. Build
`python build_section.py sections/P6_S9_b.tex --name P6_S9_b`: OK, **pages = 19**, undefined control sequences 0, multiply defined labels 0, undefined references 62 (other sections), overfull boxes > 10pt: 1 (max 12pt).

## REVIEW RESPONSES (referee, repair pass)
- F1 (major, L10 Step 4 (i): uniform Sobolev bound asserted from (M5)): fixed. Step 4 (i) now proves the bound uniform on the compact set Omega by Banach-Steinhaus on the Frechet space of smooth vectors (pointwise continuity from (M5), pointwise boundedness from (M1) and compactness), the route of Lean `GlobalTheory.Core.Mi.sobolev_unif_bound` (PROOF-READ at outline level: `hT.cont` then `unif_model`); recorded in the L10 Ledger.
- F2 (minor, L10 statement a special case: "as in L8" forced constants (1,C_F,b)): fixed; L10 now has G with gap constant 1 and arbitrary other constants, as `UpperTheory.Lit.Bur.factor_gap`.
- F3 (minor, (OffQ) cited from a proof step of L8 in L10 and in the theorem): fixed; (R1) => (OffQ) moved into the statement and proof of L1 (Lean `GlobalTheory.SepRows.offQ_of_sizeRows` added to the L1 Lean line), L8 proof, L10 and the theorem now cite L1.
- F4 (minor, L8 Ledger entry "split class does not divide Q_S q d" unjustified): fixed; proved from P2.S4.R01d (1) (last sentence: in the last three classes p is odd and prime to N_H = Q_S q d), Lean `Formalism.BasicNotions.not_dvd_of_splitK` reads `primeClass`; entry removed from the L8 Ledger and from the final Ledger.
- F5 (minor, final Ledger listed three properties of B^+ as unestablished although proved in L5 (b) and L10 Step 4): fixed; L10 Ledger and final Ledger rewritten.
- F6 (minor, L7: frame description presented as a consequence of the vertex datum, inferred; m even uncited): fixed; the frames are described as the fields `Lz`, `oz`, `dB`, `oB`, `dJ`, `Ends.top/bot` of `GlobalTheory.Asc.Frames` (now STATEMENT-READ), rank identity rk V_{iota,0} - rk P_iota = iota - 1 from `rankV`, `rankP`; m even and m >= 2 cited from P2.S4.R01b (1) (Lean `D.R.m_even`, `two_le_m`).
- F7 (minor, L10 Step 3: "continuous automorphism of the compact group"; citation of a proof): fixed; irreducibility under U(P_m)_tau = B U(N) B^{-1} via conjugation by rho(B^{-T}) written out; the coefficient system cited as the definition VV(Lambda) recalled in the proof of P6.S6.R10 (a).
- F8 (minor, L6 Step 2: orthogonality statement described with "one non-zero value phi(w)"; Lean hypothesis is w != 0): fixed.
- F9 (minor, D1 notation: J both scale parameter and level set; N both norm and rank; c both coset vector and column form): fixed; level set written \mathcal K, rank in (f) and L2 Step 1 written \mathsf n, coset vectors written \mathrm{cv}_i(kappa) throughout (D1 (c), L3, L4).
- F10 (minor, D1 (R9): existence of p_*, q_0 not stated; Lean sInf convention): fixed; parenthesis added (exist under (R13) and primality of p_de, p'_de; Dirichlet).
- F11 (minor, L2: "P^row_0 is the parameter of M_Y" with no real datum in scope; core parameter's gap constant unstated): fixed (Lean `parRow_zero` holds for every gap constant; `Node.par D sc.cGap (.core i)`).
- F12 (minor, L9: gap condition referred to D1 (f), which is phrased for models): fixed; `IsGapDS` spelled out (signs, regular integral lambda with gap h, frame fr with fr^* diag(epsilon) fr = J, discrete series in the sense of P6.S3.R01 (4)).
- F13 (minor, L5 (b) extra clause stronger than `GlobalTheory.RowBplus.bplusConv_col`): aligned (G also right invariant under an open subgroup at finite level, as `IsAutFun`); the proof notes this hypothesis is not used; application to theta^{(m)} justified by (M1) via L4.
- F14 (out of chunk, not repaired): P6_S4_a.tex line 24 prints (Gap) with "1 <= l+1 < m" for the 1-indexed b of P3.S4.R01 (refers to b_0); Lean `CuspAlongSmoothLifts.Sizes` is 1 <= l < m (1-indexed), as in L1. For the owner of P6_S4_a.
- Build after repair: `build_section.py sections/P6_S9_b.tex --name P6_S9_b`: OK, 20 pages, 0 undefined control sequences, 0 multiply defined labels, 66 undefined references (other sections), 1 overfull box (12pt, pre-existing in D1 (a)).


## CLOSURE (closing editor, job P6_S9_b, 30 Nov 2026)

Ledger remarks before: 9 (`res:P6.S9.R06.D1.Ledger`, `.L2.Ledger`, `.L3.Ledger`, `.L6.Ledger`, `.L7.Ledger`, `.L8.Ledger`, `.L9.Ledger`, `.L10.Ledger`, `res:P6.S9.R06.Ledger`). After: 4 (`.L3.Ledger`, `.L6.Ledger`, `.L7.Ledger`, `res:P6.S9.R06.Ledger`), each rewritten to say only what remains.

New numbered results: `res:P6.S9.R06.L12` (parameter lists of the row and core nodes; placed before L2), `res:P6.S9.R06.L13` (uniform Sobolev bounds; vanishing on K-finite values), `res:P6.S9.R06.L14` (orthogonality to all archimedean translates); L13 and L14 are placed before L6. New remark `res:P6.S9.R06.D1.rem` replaces the D1 Ledger. No printed statement of an existing numbered result was changed.

### Per Ledger item

**D1.Ledger** (statement components at name level)
1. Real datum and family datum: kind (1). They are defined in `res:P6.S6.R08` (a). The new remark lists the components of a real datum that the proofs use. Lean `Formalism.IndefR.Links.RealDat`, `Formalism.L2.DIV.FamIn`: STATEMENT-READ (writer).
2. Level-and-twist datum and its base condition: kind (1), `res:P4.S3.R11c` (P6_S4_a cites the same axioms). Lean `LevCh`, `LevCh.Is`: STATEMENT-READ (writer).
3. Grid datum, Weil datum, volume datum, row conditions: kind (1), the conventions of the section of `res:P6.S4.R02` (P6_S4_a lines 26-36). STATEMENT-READ: `GlobalTheory.ChiGrid.LSp.IsV`, `GlobalTheory.ChiGrid.Node.neg`, `Node.par` (vertex datum: rank and negative index of every node).
4. Coset vectors: kind (1), P6_S4_a conventions (vacuum and coset vectors of a Weil datum) together with D1 (c).
5. Coefficient system (W+, rho+): kind (1), `res:P6.S6.R10`.
6. Operator e_0: kind (1). Defined in D1 (b), with the action of Gamma of `res:P6.S4.R05`.
7. (H2): kind (1), `res:P6.S6.R08` (a). The remark states it in words. It is not used in the proof (writer: PROOF-READ of `bessel_separate_of_step_gap`).
8. (H11): same as 7.
9. q_0: kind (1), the auxiliary prime of the places datum (P6_S4_a conventions).

**L2.Ledger** (enumerations of the row and core parameters)
1. i = 0: kind (1). `res:P4.S3.R11b` (a) at j = 0 gives distinct entries, floor(m/2) minus signs and integrality; `res:P3.S4.R01a` gives the signature of Y_0. Lean `GlobalTheory.ChainModels.goodPar_parB`: STATEMENT-READ. `GlobalTheory.SepRows.parRow_zero`: STATEMENT-READ.
2. 1 <= i <= m: kind (4), new `res:P6.S9.R06.L12` (a). The row lists D_{C,i} (Lean `SignedHC.GridData.parD i 0`, `ChiGrid.parV`) are defined in ordinary mathematics and the counts are proved. PROOF-READ: `GlobalTheory.SepRows.separating_models_of_separating_data`, `GlobalTheory.SepRows.isHCParam_dual_parV`. Definitions read: `SignedHC.GridData` (fields), `ofHCParam`, `parD`, `cloud`, `blockC`, `blockM`, `a`, `mid`, `ChiGrid.cen`, `ChiGrid.gap`, `sLen`, `rankV`, `num`. STATEMENT-READ: `mem_parD`, `GridParDCount.card_parD`, `isRegular_parD`, `SignedHC.Model.nMinus_parD`, `GridJoin.dualPar_shift_counts`, `GridJoin.exists_isEnum_of_regular`.
3. Core nodes: kind (4), `res:P6.S9.R06.L12` (b). The core lists Pi_{C,iota} (Lean `SignedHC.GridData.parPi`, `cloudHalf`, `blockC'`, `vHalf`) are defined and the counts proved. PROOF-READ: `GlobalTheory.SepRows.coreModels_of_upq`, `GlobalTheory.SepRows.isHCParam_parPi`, `GlobalTheory.PiCounts.nMinus_parPi` (head). STATEMENT-READ: `PiCounts.card_parPi`, `PiCounts.isRegular_parPi`, `ChiGrid.num_nearMid`, `SignedHC.GridData.NearMid`.

**L3.Ledger**
1. Single-lift statement (with `pairLifts`, `cuspAll_of_lowAll`, `lowAll_of_lowFock`, `lowFock`, `exists_record_theta_all`, `exists_seesaw_pair_of_theta_data`): kind (5), STILL OPEN. The Ledger now states the statement precisely, names its three parts and gives sizes. Dominated: lifts_neg 1, pairLifts 13, ptOf_injective 33, exists_mult 9, lowFock 5, lowAll_of_lowFock 8, cuspAll_of_lowAll 6, exists_record_theta_all 3, exists_seesaw_pair_of_theta_data 3. Transitive cones: pairLifts 3353, cuspAll_of_lowAll 4578, exists_record_theta_all 2633, exists_seesaw_pair_of_theta_data 9912, separatingFamily_extends_by_twisted_row 14219. PROOF-READ: `GlobalTheory.RowArrow.lifts_neg` (top level; transport to the negated model, then `PairLifts`), `GlobalTheory.RowArrow.separatingFamily_extends_by_twisted_row`. Partly read (first 60 lines): `GlobalTheory.PairLift.RuleLift.pairLifts`.
2. Parameter relation (i): kind (4) for its content. `res:P6.S9.R06.L12` (c) proves the block insertion and the position below the centre (Lean `GlobalTheory.GridParD.parD_succ`, `entries_parD_le`, STATEMENT-READ). The text of L3 (i) now uses it. The matching with the Lean relation `PairLift.PairPar` / `ThetaPar` (`GlobalTheory.GridParD.pairPar_X` PROOF-READ; `GlobalTheory.PairLift.FromSigned.thetaPar_partner`, 137 lines, STATEMENT-READ) belongs with item 1, because ThetaPar exists only as a hypothesis of the open statement. The L3 Ledger says so.
3. Fock-vacuum property (iv): kind (4), short argument written in the proof of L3 (iv): uniqueness of the place model, T + A o T. `GlobalTheory.DatumFock.isFockVacAt_of_isThetaAt`: PROOF-READ. STATEMENT-READ: `Formalism.IndefR.Datum.IsPlaceModel`, `IsThetaAt`, `IsFockVacAt`, `GlobalTheory.DatumFock.exists_annihLin`, `GlobalTheory.VecTheta.isThetaFunO_of_thetaAt`.

**L6.Ledger**
1. Step 1 (Poincare series at large level): kind (5), STILL OPEN. Ledger rewritten. `UpperTheory.Lit.Cusp.exists_cusp_form_theta_period_ne_zero`: PROOF-READ at top level (the chain: half-sup point, long point, adelic clauses, Poincare pairing at large level, membership of the coefficient Poincare series), dominated 451, cone 6251. `UpperTheory.Lit.realInputE_holds`: dominated 960, cone 10101. `packEx_of_eigen`: dominated 143, cone 1212. `gridDepth_pays_every_loss`: dominated 9, cone 579. `UpperTheory.Lit.Branch.periodNe_of_eigen`: PROOF-READ.
2. Orthogonality statement: kind (4), new `res:P6.S9.R06.L14`. PROOF-READ: `GlobalTheory.TransOrth.integral_eq_zero_of_translates`, `GlobalTheory.PeriodBound.period_bound`, `GlobalTheory.MultFinite.schur_multMap`, `GlobalTheory.MultFinite.schurMult`, `GlobalTheory.SmVec.schurLemma_equivariant_pair_boundedFunctions`, `GlobalTheory.DensityMultiPlace.multilinear_translates_zero`. STATEMENT-READ: `GlobalTheory.T.multilinear_zero_of_kills_translates_tensor`, `GlobalTheory.T.irreducibleUnitary_vector_density`, `GlobalTheory.SmVec.closable_of_smoothing`, `GlobalTheory.T.schur_inner_eq_pair_closable_normInvariant`, `GlobalTheory.SmVec.exists_l2_lift`, `GlobalTheory.T.exists_eq_const_mul_prod_inner_of_slotwise'`, `GlobalTheory.T.multiplicityMap_realTranslate_eq_rightTranslation`, `Formalism.IndefR.SchurOrthogonalityAlt.commutant_scalar`, `GlobalTheory.eq_zero_of_tprodInnerFun`, `GlobalTheory.Mem.Vol.FiniteVolume2` (definition; discharged by the theorem `GlobalTheory.Mem.VolFin.finVol`). Route: L14 Step 1 proves the Schur relation by closability (Garding smoothing) and the spectral theorem for the closure. This is the Lean route (closable_of_smoothing, then schur_inner_eq_pair_closable_normInvariant), written for the diagonal case only, which suffices for the bound. Step 2 uses Cauchy-Schwarz where Lean uses the AM-GM inequality; the bound is the same up to the constant. Step 3 proves the one-place lemma by the double commutant theorem; Lean proves it from scratch (the Lean proof body was not read). Step 4 is the induction of `multilinear_translates_zero`, PROOF-READ.
3. Density statement: kind (4), new `res:P6.S9.R06.L13`. Part (a) is the uniform bound (Banach-Steinhaus over the whole group); part (b) is the reduction to `res:P6.S6.R27.L2` (kind (1) for the last step). PROOF-READ: `GlobalTheory.SepPer.KFinPer.per_eq_zero_of_kF`, `GlobalTheory.SepPer.KFinPer.mult_bound`, `GlobalTheory.SepPer.KFinPer.isMultMap_bound`. STATEMENT-READ: `GlobalTheory.SobUnif.unif_model`, `GlobalTheory.CuspDecay.bounded_of_cuspForm`, `GlobalTheory.Core.Mi.eq_zero_of_sepCont`.

**L7.Ledger**: (T), (R_0), (R_B), (R_J): kind (5), STILL OPEN. Ledger kept, with dominated and transitive sizes added: existsGoodGridFrames_of_depthFixed 1352 / 7455; bottom rung 15 / 7837; FJ to Bessel 71 / 10518; Bessel to FJ 120 / 10533; dependence_fixed 30 / 4450. The phrase "not unfolded here" was replaced by an exact statement that the goodness conditions are part of what remains.

**L8.Ledger**: the remark recorded that nothing was missing. Kind (1): (R1) implies (OffQ) is proved in `res:P6.S9.R06.L1`. Remark removed.

**L9.Ledger** (the remark is removed; every item now has a pointer in the proof of L9)
1. Normal form of frames: kind (3), `UpperTheory.Lit.Bur.BurPos.frame_normal` (STATEMENT-READ; Gram-Schmidt).
2. Transport of the discrete-series condition: kind (3), `UpperTheory.Lit.Bur.BurPos.isDSHpk_tr` (STATEMENT-READ; the computation is printed).
3. Irreducible representations of U(N_0) are of Harish-Chandra type: kind (2), theorem of the highest weight, `res:A.6.7`, `res:A.8.5`. The formalization proves it from scratch: `UpperTheory.Lit.Bur.irreducible_unitary_rep_iso_harishChandraType` (STATEMENT-READ, dominated 52).
4. Unitarisability: kind (2), Weyl's unitarian trick (averaging). `UpperTheory.Lit.Bur.contIrred_compactUnitaryGroup_rep_isUnitarizable` (STATEMENT-READ, dominated 6).
5. Contragredient twisted by A is continuous and irreducible: kind (3), `UpperTheory.Lit.Bur.contragredient_conj_definiteUnitary_isContIrred` (STATEMENT-READ, dominated 2).
6. chi o Ad(Q) = psi_c: kind (3), `UpperTheory.Lit.Bur.BurPos.chi_eq` (PROOF-READ, 21 lines).
7. Continuity of B_beta: kind (3), `UpperTheory.Lit.Bur.casselmanWallachCont_finite_sum_sobolev_forms` (STATEMENT-READ, dominated 2), with `res:A.6.2` (b).
The source theorem `res:P6.S6.R43d` (i) was already cited (kind 1).

**L10.Ledger**: (1) gap of M_m: kind (4), `res:P6.S9.R06.L12` (a), (d), cited in L10 Step 2. PROOF-READ: `UpperTheory.Lit.Bur.Gap.fit_gap`, `gapOver_parD`, `gap_true`, `lowsOver_of_sizeRows`, `b_gap`. STATEMENT-READ: `cloud_gt`, `blockC_gt`, `GapOver`, `LowsOver`, `IsHCParam`, `GapAtLeast`, `IsEnum`, `dualPar`. Parameter-record fields used: Q7 (N_m m^10 <= Delta), Q9 (12b/l* + 2t + 8 <= h_0), Q10. The other sentences of the old remark were provenance notes; they are kept in Sections 1 and 2 above. The reference "(by construction, L10.Ledger)" in L10 Step 2 now points to `GlobalTheory.T.isBesselFrame_of_besselDatum_realPlace` and `UpperTheory.Lit.Bur.lastVertex_besselDatum_isFrame_isGeneric` (STATEMENT-READ).

**res:P6.S9.R06.Ledger** (final): kind (5) summary, rewritten. The theorem is established up to exactly the three open statements (L3, L6 Step 1, L7). Everything else in the old list is resolved. The status phrase "as the tracing queue of the blueprint predicted" was removed.

### Other edits
- L3 proof: "(not reconstructed here)" became "proved in the formalization and not reconstructed in this paper". Item (i) now cites L12 (c) and the gap argument of L12 (d) under (Gap). Item (iv) is written out.
- L6 proof: Steps 2 and 3 now cite L14 and L13 (b). The phrase "not reconstructed" in Step 1 was made precise.
- L7 proof: same rephrasing for the rungs.
- L9 proof: pointers and the unitarian trick added.
- Line breaks: `\allowbreak{}` added after `\_` inside every `\LeanRef`, and `\sloppy` added in the proofs of L9, L12, L13 and L14 against overfull lines.

### Build
`build_section.py sections/P6_S9_b.tex --name P6_S9_b_close`: OK, 26 pages (20 before), 0 undefined control sequences, 0 multiply defined labels, 90 undefined references (all to labels of other files present in label_index.tsv; checked by script), 1 overfull box > 10pt (12pt, the pre-existing one in D1 (a)).

## DELEGATED TO THE FORMALIZATION (closure pass)
- `GlobalTheory.GridParDCount.card_parD`: STATEMENT-READ. Counting the entries of a union of disjoint lists.
- `GlobalTheory.SignedHC.Model.nMinus_parD`: STATEMENT-READ. Counting the minus signs in a definition.
- `GlobalTheory.SepRows.isHCParam_dual_parV`: PROOF-READ. Parity check of the entries.
- `GlobalTheory.PiCounts.card_parPi`: STATEMENT-READ. Counting the entries.
- `GlobalTheory.PiCounts.nMinus_parPi`: PROOF-READ (head). Counting the minus signs.
- `GlobalTheory.SepRows.isHCParam_parPi`: PROOF-READ. Parity check of the entries.
- `GlobalTheory.GridParD.entries_parD_le`: STATEMENT-READ (head of proof read). Interval estimate; the estimate is printed.
- `UpperTheory.Lit.Bur.Gap.gapOver_parD`: PROOF-READ. Case check over the four kinds of entries; printed.
- `UpperTheory.Lit.Bur.Gap.lowsOver_of_sizeRows`: PROOF-READ. Numeric inequality from Q7, Q9, Q10, R3, R4; printed.
- `UpperTheory.Lit.Bur.Gap.fit_gap`: PROOF-READ. Assembly of L12 (a), (d) for the model M_m.
- `GlobalTheory.SepRows.parRow_zero`: STATEMENT-READ. Identification of the parameter of V_{0,0} with the level-0 parameter (definitions).
- `GlobalTheory.GridParD.pairPar_X`: PROOF-READ. Comparison of explicit lists with the relation ThetaPar. This pointer is flagged in the L3 Ledger as part of the open item, because ThetaPar is not defined in the paper.
- `GlobalTheory.VecTheta.isThetaFunO_of_thetaAt`: STATEMENT-READ. The automorphy condition of a coset vector (a theta function moved by finite-place operators).
- `GlobalTheory.DatumFock.isFockVacAt_of_isThetaAt`: PROOF-READ. The argument is printed; the pointer is to its formal proof.
- `UpperTheory.Lit.Bur.BurPos.frame_normal`: STATEMENT-READ. Gram-Schmidt normal form of a frame.
- `UpperTheory.Lit.Bur.BurPos.isDSHpk_tr`: STATEMENT-READ. Transport of a frame by Q; the computation is printed.
- `UpperTheory.Lit.Bur.contragredient_conj_definiteUnitary_isContIrred`: STATEMENT-READ. Contragredient of an irreducible representation, composed with an isomorphism.
- `UpperTheory.Lit.Bur.contIrred_compactUnitaryGroup_rep_isUnitarizable`: STATEMENT-READ. Weyl's unitarian trick (classical).
- `UpperTheory.Lit.Bur.irreducible_unitary_rep_iso_harishChandraType`: STATEMENT-READ. Theorem of the highest weight (classical; Lean proves it from scratch).
- `UpperTheory.Lit.Bur.BurPos.chi_eq`: PROOF-READ. Matrix computation of the character after conjugation.
- `UpperTheory.Lit.Bur.casselmanWallachCont_finite_sum_sobolev_forms`: STATEMENT-READ. A finite sum of Sobolev-continuous forms times vectors is Sobolev-continuous.
- `GlobalTheory.T.isBesselFrame_of_besselDatum_realPlace`, `UpperTheory.Lit.Bur.lastVertex_besselDatum_isFrame_isGeneric`: STATEMENT-READ. The orthogonality relations of a Bessel datum read at a real place.
- `GlobalTheory.SepPer.KFinPer.mult_bound`: PROOF-READ. Extension of the uniform bound from spanning maps to linear combinations; the argument is printed.
- `GlobalTheory.T.multiplicityMap_realTranslate_eq_rightTranslation`: STATEMENT-READ. Property (M4) read through the frames.
- `GlobalTheory.Mem.VolFin.finVol`: STATEMENT-READ (a theorem; referee's report). Finite covolume (reduction theory, A.6.3 (a)).
- `GlobalTheory.MultFinite.schur_multMap`: PROOF-READ. The argument (closability plus the spectral theorem) is printed; the pointer is to the formal proof.
- `GlobalTheory.T.irreducibleUnitary_vector_density`: STATEMENT-READ. Proved in the text by the double commutant theorem.
- `GlobalTheory.DensityMultiPlace.multilinear_translates_zero`: PROOF-READ. The induction is printed.
- `GlobalTheory.eq_zero_of_tprodInnerFun`: STATEMENT-READ. The product functionals separate the points of an algebraic tensor product of inner-product spaces.


## CLOSURE (second closing pass, closing editor, job P6_S9_b, 2 Dec 2026)

Ledger remarks before this pass: 4 (`res:P6.S9.R06.L3.Ledger`, `.L6.Ledger`, `.L7.Ledger`, `res:P6.S9.R06.Ledger`). After: 4, each rewritten and narrowed (the theorem-level remark is a pointer summary with no item of its own). Reading levels: PROOF-READ = the proof text was read (for long proofs: the top-level proof, with its named sub-statements read as statements); STATEMENT-READ = only the statement (and size); INFERRED is marked where used.

### L3.Ledger (single-lift statement behind L3)

Item 1. The pair of the arrow right(i,0) satisfies the parameter hypothesis of the lifting lemmas. Kind (4), written as the new lemma `res:P6.S9.R06.L15` (block relation along the row; paired step).
- PROOF-READ: `GlobalTheory.GridParD.pairPar_X` (the statement of L15 is its case j = 0), `GlobalTheory.StepRule.rulePar_of_pairPar` (37 lines), `GlobalTheory.RowArrow.lifts_neg`, `GlobalTheory.RowArrow.separatingFamily_extends_by_twisted_row`, `GlobalTheory.T.separating_family_extend_by_twist` (assembly).
- Definitions read in full: `GlobalTheory.PairLift.PairPar`, `GlobalTheory.PairLift.ThetaPar`, `Formalism.BasicNotions.TH.TPar.block`, `Formalism.BasicNotions.TH.HypA`, `HypG`, `HypGm`, `DataAR`, `DataARm`, `Formalism.IndefR.Mult.dualPar`, `GlobalTheory.PairLift.partner`, `GlobalTheory.PairLift.att`.
- STATEMENT-READ: `GlobalTheory.PairLift.FromSigned.thetaPar_partner`.

Item 2. Global factorisation of the lift through an intertwiner, cuspidality, vanishing of lower lifts. Kind (1), written elsewhere now: `res:P6.S6.R10b.L10` to `.L14` of P6_S6_b (added by its second-pass editor on 2 Dec; not yet in label_index.tsv; presence re-checked at the end of this pass). The proof of L3 was rewritten to apply `res:P6.S6.R10b.L14` to the pair (-B, A), with the model of the negated space and the frame change.
- STATEMENT-READ: `GlobalTheory.negModel_tr`, `GlobalTheory.FrameChange.ptF_frame_change`, `GlobalTheory.T.exists_seesaw_pair_of_theta_data`.

Item 3. Archimedean Rallis package for parameters in the block relation ((AR1), (AR2); existence of the intertwiner of the negated pair). Kind (5), still open; it is the item of `res:P6.S3.R03.ledger` and of `res:P6.S6.R10b.Ledger` (ii). The Ledger remark now states exactly this, with entry points.
- STATEMENT-READ (top level of the proof read for the first and the last): `GlobalTheory.RealPlaceTheta.exists_record_theta_all`, `GlobalTheory.PairLift.RuleLift.exists_local`, `GlobalTheory.PairIt.exists_seesaw_pair`; sizes from rhx.

### L6.Ledger (Step 1 of L6: one non-zero core period)

Item 1. Archimedean package of the bottom pair. Kind (4) for the reduction, kind (5) for the input. New lemma `res:P6.S9.R06.L16` (a) states the package (Lean `PackEx`); its proof reduces it to the archimedean branching input, which stays open and is stated in words in the Ledger.
- Definitions read in full: `GlobalTheory.SepPer.Pack`, `PackEx`, `UpperTheory.Lit.Branch.RealInputE` (BranchDefs.lean 1-40).
- PROOF-READ (top level): `UpperTheory.Lit.realInputE_holds`, `UpperTheory.Lit.Branch.locOK_of_eigen`, ProjExists.lean 40-90.
- STATEMENT-READ, sizes only: `UpperTheory.Lit.Branch.realInputE` (187), `ProjLarge`, `PositivityTheory.RgHe.occ` (419), `CompanionTheory.Lime.T3.analytic_estimates` (58), `UpperTheory.Lit.Branch.EigMap`, `GlobalTheory.CompanionTheory.RgHeA.eigA` (38).

Item 2. The depth of the modulus pays every loss. Kind (4), written in full as `res:P6.S9.R06.L16` (b), with an explicit choice of the scale.
- PROOF-READ: `GlobalTheory.SepPer.depth_pays` (DepthPays.lean 14-152). Note: the printed statement has the threshold x >= C + 1 (a stronger form, which the Lean proof gives; said in the proof). The numerical verification on the page is my own and was checked by hand; the formalization uses its own choice of the scale.

Item 3. A Lipschitz cusp form is small at a point whose lattice has a short vector. Kind (4), new lemma `res:P6.S9.R06.L17`; steps (2) variation and (3) cuspidality are written; step (1), the reduction, is used as stated and stays in the Ledger (kind (5)).
- PROOF-READ (top level): `GlobalTheory.ShortLineCusp.norm_le_of_not_long` (root `GlobalTheory.T.norm_cuspForm_le_of_shortLine`, dominated 54).
- STATEMENT-READ: `GlobalTheory.T.automorphicPoint_exists_isotropic_reduction_of_small_size` (dominated 16). The one-sentence description of its content in the text is a description of the statement, not of the proof.

Item 4. Coefficient Poincare series: membership, reproduction and separation of orbits, the identity term dominates. Kind (4), new lemma `res:P6.S9.R06.L18` (a), (b), (c), and Step 1 (i) to (vii) of the proof of L6.
- PROOF-READ (top level): `UpperTheory.Lit.Cusp.exists_cusp_form_theta_period_ne_zero`, `UpperTheory.Lit.Cusp.poin_isCuspFun`, `GlobalTheory.IdDom.identity_dominates`, UnipotentPeriodAdelicClausesOfReal.lean 230-362.
- STATEMENT-READ: `UpperTheory.Lit.Cusp.exists_multT_eq_poin`, `GlobalTheory.T.unipotentPeriod_adelic_clauses_of_real`, `AdelicAt`, `GlobalTheory.T.poincareSeries_pairing_ne_zero_of_large_level`, and the pointers listed below.
- Classical inputs named in the proofs: Harish-Chandra's theorem that Poincare series of integrable K-finite matrix coefficients of discrete series are cusp forms (Appendix A request in the closure report); `res:A.6.2`, `res:A.6.3` as before.

### L7.Ledger (Bessel ascent)

Item 1. The three rungs (R0), (RB), (RJ). Kind (4): written in the proof of L7, from the new lemmas L19 to L22.
- PROOF-READ: `GlobalTheory.Asc.ascent_of_depFixed`, `GlobalTheory.AscBottom.rung0`, `GlobalTheory.AscRungB.rungB`, `GlobalTheory.Asc.RungJac.rungJ`; definitions `NZJ`, `NZB`, `OnTower`, `Rung0`, `RungB`, `RungJ` (PartFixed.lean 14-107), `Tame`, `BesL`, `JacL`, `Loc`, `Irr`, `VanBF`, `VanFB`, `UpBF`, `UpFB`, `UpLast`, `LastLat`, `Frames`, `Ends`, `Good`, `TowerEx`, `FockTot` (TowerEx.lean 1-232).
- STATEMENT-READ: `GlobalTheory.T.linkedLineVectors_invertible_on_theta_functions`.
- INFERRED: the identification of the Lean period `JacL.per` with P_FJ(Y, G) for Y(h, w) = conj(phi(h)) (omega_z(h,1) Upsilon)(w) was made at the level of the integrand of `fjSrc` and `thetaJS`; the inner function `jacS` was not opened.

Item 2. Irreducibility of lattice vacua and tameness. Kind (4), new lemma `res:P6.S9.R06.L19`.
- PROOF-READ: `GlobalTheory.Irr.irr` (TameFunctionalVacuumIrreducibility.lean 18-78).
- STATEMENT-READ: `GlobalTheory.T.moyal_orthogonality_heisenberg_thetaFunctions` (dominated 40), `GlobalTheory.T.heisenbergVacuumCommutant_preserves_latticeVacua`, `GlobalTheory.T.thetaLift_periods_isTameThetaFunctional`. The proof of (M) printed in L19 (Fourier inversion on W(A)/W(E)) is my own derivation of the stated identity; the formal proof was not read. The uniform summability of the Fourier coefficients is asserted from (Theta 2), (Theta 4) and covered by the pointer.

Item 3. The three transfers of non-vanishing. Kind (4), new lemma `res:P6.S9.R06.L20`.
- PROOF-READ: `GlobalTheory.UpBessel.upBF`, `GlobalTheory.UpFromBessel.upFB` (file lines 14-84), `GlobalTheory.LastSeesaw.upLast`, `GlobalTheory.Asc.vanBF`, `GlobalTheory.StripVanish.integral_strip_eq_zero` with `tot_heisO_extY` (whole file).
- STATEMENT-READ: `GlobalTheory.T.continuousMean_vanishing_on_strips_at_one` (the argument printed in Step 1 (ii) is my own proof of the statement; the 190-line formal proof was not read), `GlobalTheory.T.thetaLift_unfolding_integrated_over_family`, `GlobalTheory.T.vanishing_descends_fourierJacobi_to_bessel` (dominated 97), `GlobalTheory.FlatHeis.flatAt_heisO`, `GlobalTheory.T.periodAllData_products_eq_fourierJacobiPeriod`, `GlobalTheory.T.besselHandedFunction_product_eq_coreLift_mul_pairing`, the two tameness statements, `GlobalTheory.T.fourier_uniqueness_realComponents_adelicHom`, `GlobalTheory.T.adelicStripSet_measurable_read_on_realPart`. The product formulas of Step 3 in (a) and (b) were re-derived on the page from `res:P6.S6.R19` (c), `res:P6.S6.R21.L1`, `res:P6.S6.R21.L2`.

Item 4. Conjugation dictionary, invariance of the row lifts, totality of the coset Fock vectors. Kind (4), new lemma `res:P6.S9.R06.L21`; the invariance (b) (2) is kind (1) (the paragraph "Invariance (iii)" in the proof of `res:P6.S4.R02.L7`, same Lean theorem).
- PROOF-READ: `GlobalTheory.ConjDataTotal.fockTot`, `GlobalTheory.FockTransl.tame_kills_real_translates`, `GlobalTheory.CosPerm.cosVec_perm`, `GlobalTheory.Asc.partFixed_of_depFixed`, `GlobalTheory.FirstRowDepth.datumDep`; definitions `ConjRead`, `PartFixed`, `DatumDep`, `DepFixed`, `Dep`, `depLat`, `lev`, `levCong`.
- STATEMENT-READ: `GlobalTheory.T.gridConjugation_weilData_inverseCharacter` (dominated 10), `GlobalTheory.T.coset_vectors_nonzero_depth_fock_vacua`, `GlobalTheory.T.dependence_fixed` (dominated 30), the four analytic statements of the Bargmann-Fock argument, the three sub-statements of `cosVec_perm`.

Item 5. Existence of frames with the end and goodness conditions. Kind (4) for the frames and the end condition, kind (5) for goodness. New lemma `res:P6.S9.R06.L22`; the Ledger keeps only the goodness (G1) to (G4) of the standard frames.
- PROOF-READ: `GlobalTheory.AscFin.towerEx_of_depFixed`, `GlobalTheory.AscFin.EndsPf.ends`, `top_gen`, `per_conj`, `scale_top` (StandardAuxiliaryFramesFitGridEnds.lean 200-296); definitions `Std`, `IsAuxiliaryVectorWittDec`, `lineLat`, `Pieces`, `Pieces.Is`, `cls`, `Cond`, `CondK`, `piecesOf`, `Splits`, `StdAt`, `GoodAt`, `CosetAt` (IsAuxiliaryVectorWittDec.lean 18-185), `Places.stA`, `stAbar`, `modul`.
- Top level only: `GlobalTheory.AscFin.GoodStd.std_good`, `loc_cls`.
- STATEMENT-READ, sizes: `GlobalTheory.T.standardAuxiliaryFrames_good_row_grids` (1300) and the entry points listed in the Ledger remark. None of the goodness proofs was read; the description (i) to (v) in the proof of L22 is the organisation read off the definitions and the top level, and is labelled as such in the text.

### res:P6.S9.R06.Ledger (theorem)
Kind (5), pointer summary: rewritten to list the three remaining inputs by reference. The sentence "established in this paper up to exactly three statements" was replaced by the list.

### Other edits of this pass
- Proof of L3 rewritten (items (i) to (v), the model of the negated space, the archimedean conditions, the intertwiner, conclusion).
- Step 1 of the proof of L6 rewritten as (i) to (vii); Steps 2 and 3 untouched.
- Proof of L7 rewritten (spreading, column chain, three rungs, conclusion); four names appended to its Lean line.
- Notation paragraphs added before L16 and before L19. Letters: theta functions are now written f, vartheta, varTheta, Upsilon in L19 to L22 and in the proof of L7, so that Phi, Xi, Psi, rho keep their meaning of D1.
- Overfull lines: displays split, `\sloppy` added in the statements of L16, L18 to L22 and in the proof of L6.
- Statements of existing results: none changed.

### Build
`build_section.py sections/P6_S9_b.tex --name P6_S9_b_close`: OK, 49 pages (26 before this pass), 0 undefined control sequences, 0 multiply defined labels, 141 undefined references, all to labels of other files present in label_index.tsv except `res:P6.S6.R10b.L10`, `.L11`, `.L13`, `.L14` (present in sections/P6_S6_b.tex, checked by grep on 2 Dec; not yet in the index), 1 overfull box > 10pt (12pt, the old one in D1 (b)). All 97 Lean names cited in the new text were checked to exist with rhx.

## DELEGATED TO THE FORMALIZATION (second closing pass)
- `GlobalTheory.negModel_tr`: STATEMENT-READ. Transport of a discrete-series model to the negated space (definitions).
- `GlobalTheory.FrameChange.ptF_frame_change`: STATEMENT-READ. Fock vectors for two adapted frames differ by a linear change of the polynomial.
- `GlobalTheory.PairIt.exists_seesaw_pair`: top level read. Existence of the intertwiner; NOT routine: it is part of the open item of the L3 Ledger and is flagged there.
- `GlobalTheory.T.thetaRowGrid_bottom_selfDual_lattices`: STATEMENT-READ. Self-duality and ranks at the bottom node, read off the axioms of the data.
- `GlobalTheory.T.exists_bound_multiplicity_value_exceeds_half`: STATEMENT-READ. A bounded non-zero function exceeds half its supremum somewhere.
- `GlobalTheory.T.unipotentPeriod_value_lipschitz_realOneParameter`: STATEMENT-READ. The Lipschitz bound of Step 1 (iv); the computation is printed.
- `GlobalTheory.T.coefficientDecay_kFinite_second_vector`: STATEMENT-READ. Decay of a coefficient passes from one K-finite vector to all (irreducibility of the Harish-Chandra module).
- `GlobalTheory.T.coefficientPoincareSeries_move_real_point`: STATEMENT-READ. Change of variable in every term of the series.
- `GlobalTheory.T.integrableOn_and_hasSum_tsum_subgroup`: STATEMENT-READ. Unfolding a sum over a group along cosets of a subgroup, with absolute convergence.
- `UpperTheory.Lit.Cusp.exists_multT_eq_poin`: STATEMENT-READ. The Poincare series as a multiplicity map; the argument is sketched in L18 (a).
- `GlobalTheory.T.heisenbergVacuumCommutant_preserves_latticeVacua`: STATEMENT-READ. Commutation relations of Heisenberg operators; the argument is printed as (P), (C).
- `GlobalTheory.T.moyal_orthogonality_heisenberg_thetaFunctions`: STATEMENT-READ. A proof is printed; the pointer covers the uniform summability used in it.
- `GlobalTheory.T.thetaLift_periods_isTameThetaFunctional`, `GlobalTheory.T.fourierJacobiPeriod_all_data_isTameThetaFunctional`, `GlobalTheory.T.besselPeriod_handedDown_isTameThetaFunctional`: STATEMENT-READ. Linearity, dominated convergence and Fubini for absolutely convergent period integrals.
- `GlobalTheory.T.thetaLift_unfolding_integrated_over_family`: STATEMENT-READ. The unfolding of `res:P6.S6.R17`, `res:P6.S6.R18` without cocompactness; the orbit computation is the same and rapid decay replaces compactness in the Fubini steps.
- `GlobalTheory.T.integral_strip_eq_zero_of_real_modulation_vanishing`: PROOF-READ. The argument is printed (character of the real modulation, Fourier uniqueness).
- `GlobalTheory.T.continuousMean_vanishing_on_strips_at_one`: STATEMENT-READ. A proof is printed.
- `GlobalTheory.T.vanishing_descends_bessel_to_fourierJacobi` (`GlobalTheory.Asc.vanBF`): PROOF-READ. Assembly of Step 1.
- `GlobalTheory.T.vanishing_descends_fourierJacobi_to_bessel`: STATEMENT-READ (dominated 97). The parallel statement for FB steps; the text says "parallel" and does not reprint the argument. This is the largest pointer of the pass after the open items.
- `GlobalTheory.FlatHeis.flatAt_heisO`: STATEMENT-READ. The flattening commutes with Heisenberg operators of the cores (change of variable in the defining integrals).
- `GlobalTheory.T.periodAllData_products_eq_fourierJacobiPeriod`, `GlobalTheory.T.besselHandedFunction_product_eq_coreLift_mul_pairing`: STATEMENT-READ. Product formulas; derived on the page from the tensor rules.
- `GlobalTheory.LastSeesaw.upLast`: PROOF-READ. Assembly of L20 (c); printed.
- `GlobalTheory.T.gridConjugation_weilData_inverseCharacter`: STATEMENT-READ. Unfolding of definitions under complex conjugation.
- `GlobalTheory.T.coset_vectors_nonzero_depth_fock_vacua`, `GlobalTheory.T.firstRow_data_have_depth`: STATEMENT-READ / PROOF-READ. Properties of the coset vectors read through the place models.
- `GlobalTheory.T.dependence_fixed`: STATEMENT-READ. Place-by-place invariance; described in P6_S4_a for the core pairs.
- `GlobalTheory.T.heisenbergCommutant_permutes_firstRowCosetVectors`: PROOF-READ (top level). The three sub-statements (scalar off the places, scalar at the conjugate places, permutation at the places) are used as stated; together dominated 54.
- `GlobalTheory.T.tameFunctional_kills_fockVacuum_realTranslates`: PROOF-READ (top level, dominated 140). The argument is printed; its four analytic sub-statements (`fock_gaussian_jets_at_origin_eq_fock_vectors` 42, `gaussian_conjMonomial_moment_eq_taylor_coefficient` 9, `fock_bargmann_reproducing_formula` 18, `integral_exp_bk_mul_eq_zero_of_moments_zero` 11, with `fockGaussianReading_differentiable` 23) are classical facts on the Bargmann-Fock space and are delegated.
- `GlobalTheory.T.exists_standardAuxiliaryFrames_allRowGrids`: STATEMENT-READ (dominated 16). Construction of the frames from the vertex datum; the recipe is printed from the definition `Std`.
- `GlobalTheory.T.standardAuxiliaryFrames_fit_grid_ends`: PROOF-READ. End condition; printed.
- `GlobalTheory.T.linkedLineVectors_invertible_on_theta_functions`: STATEMENT-READ (dominated 7). The map of `res:P6.S6.R21.L2` (b) is onto.
- `GlobalTheory.T.nonvanishing_thetaTower_bottom_rung`, `GlobalTheory.T.fourierJacobi_to_bessel_nonvanishing_tower`, `GlobalTheory.T.bessel_to_fourierJacobi_nonvanishing_tower`: PROOF-READ. The rungs; printed. The admissibility of the character pairs for the auxiliary Weil data on the lines, and the existence of the steps, are checked there and only asserted in the text.

## EDITORIAL, 2 DEC 2026

Editorial pass ED4_ab (job brief `build/scratch_appx/edit_for/P6_S9_b.md`).

**Appendix A citations (all in the proof of `res:P6.S9.R06.L14`).**
- `res:A.1.15` cited in Step 1 for von Neumann's theorem on $\bar A^\ast\bar A$ and the commutation of $\sigma_\tau(g_\tau)$ with its spectral projections, with $T=\bar A$ and $U=\sigma_\tau(g_\tau)$; it replaces the Reed--Simon reference. Hypotheses checked: $\bar A$ is closed and densely defined from $H_\tau$ to $L^2(\Gamma\backslash G)$ (domain $\supseteq H^\infty_\tau$, dense by `res:A.6.25` (a)); the domain is $\sigma_\tau$-stable, so each $\sigma_\tau(g_\tau)$, with inverse $\sigma_\tau(g_\tau^{-1})$, maps it onto itself (the extra hypothesis $U(\operatorname{dom}T)=\operatorname{dom}T$ of the entry, now said in the text); $\|\bar A\sigma_\tau(g_\tau)x\|=\|R(g_\tau^\infty)\bar Ax\|=\|\bar Ax\|$ as $R$ is unitary.
- `res:A.6.24` (a) cited at both uses of Schur's lemma (Step 1: spectral projections commuting with the irreducible $\sigma_\tau$; Step 3: commutant of the span of $\pi(\mathsf G)$); (b) cited at von Neumann's double commutant theorem (Step 3). Part (c) (Poulsen) is not used in this file.
- `res:A.6.25` (a) cited at G\aa rding's theorem in Step 1 ($\sigma_\tau(\phi)$ maps $H_\tau$ into $H^\infty_\tau$; the integral converges in $H^\infty_\tau$) and, by "loc. cit.", at the approximate identity for the right translations $R(g^\infty_\tau)$ on $L^2(\Gamma\backslash G)$. Parts (b)--(e) are not used in this file.

**Requests.**
- From P6_S6_a (pass 1), `res:P6.S9.R06.D1.rem`: already satisfied; the remark says (H2), (H11) are not used and states what they say, nowhere that they are undefined.
- From P6_S6_a (pass 2), `res:P6.S9.R06.D1` (c) and the row conditions: applied. (c) now cites `res:P6.S6.R08.D1` (d), (W5) and (W6) for the vacuum and coset vectors; "the row conditions on $\mathcal V$" now reads "(that $\mathcal V$ is a row volume, `res:P6.S6.R08.D1` (e))"; the remark adds that the axioms of grid, Weil and volume data are written out in `res:P6.S6.R08.D1` (a)--(e). Checked against the Lean: `GlobalTheory.IndefiniteRowSideFullHecke.LevelPlusSubgroup.FunctionalsSeparate` takes `M : Vol G` with `M.IsRow`, and `GlobalTheory.FunObj.Vol.IsRow` (src) has the fields `row` (level $K_{\mathfrak m}$ at the nodes $(i,0)$), `top` (level $K^+$ at the top node) and `unip` (unit volume of the Bessel unipotent), which is the row volume of `res:P6.S6.R08.D1` (e); the coset vector `GridData.Weil.cosVec` is (W6).

No printed statement changed except by these cross-references (no Lean statement changed).

**Build.** `P6_S9_b_ed2`: 0 undefined control sequences, 0 multiply defined labels; 149 undefined references, all to labels that exist in other section files; 1 overfull box > 10pt (12pt), as before this pass (no edit touches a display).


## CLOSURE (PASS 3)

Closing pass 3 (2026-12-06). Starting state: 4 open `Ledger` remarks (`res:P6.S9.R06.L3.Ledger`, `res:P6.S9.R06.L6.Ledger`, `res:P6.S9.R06.L7.Ledger`, `res:P6.S9.R06.Ledger`), 49 pages. Ending state: 0 open `Ledger` remarks (all 4 completely closed and deleted; verified by grep across all `P*.tex` excluding generated `P16_S15.tex` that no other non-generated section file references any of the 4 deleted Ledger labels), 68 pages (+19 pages). No existing non-Ledger result statements were altered; 10 new numbered lemmas `res:P6.S9.R06.L23` to `res:P6.S9.R06.L32` and two notation paragraphs were added, and the proofs of `res:P6.S9.R06.L3`, `res:P6.S9.R06.L16` (a), `res:P6.S9.R06.L17`, and `res:P6.S9.R06.L22` were updated to remove all Ledger dependencies.

### res:P6.S9.R06.L3.Ledger (closed and deleted)
Item: Archimedean Rallis package for parameters in the block relation of `res:P6.S9.R06.L15` — (AR1), (AR2) for $(-B, A)$, and the global real intertwiner $\mathrm{It}^-$ of the negated pair.
- Classification: Kind (1) (written elsewhere now in `P6_S3.tex`, Pass 2: `res:P6.S3.R03.L2`, `res:P6.S3.R03.L3`, `res:P6.S3.R03` (T2)–(T3) and (c); `res:P6.S6.R10b.L10` Step 3) + Kind (4) (short direct proof on the page of the mirror-case smaller-member non-occurrence `ArchimedeanRallisFourth` from `res:P6.S3.R03.L2`, Step 1 of `res:P6.S3.R03.L3`, and `res:A.5.22` (d)).
- PROOF-READ: `GlobalTheory.RealPlaceTheta.exists_record_theta_all`, `GlobalTheory.TowerDrop.archimedeanRallisFourth_of_discreteSeriesBlattner`, `GlobalTheory.StepRule.rulePar_of_pairPar`, `GlobalTheory.PairLift.RuleLift.exists_local` (top level), `GlobalTheory.PairIt.exists_seesaw_pair` (top level).
- STATEMENT-READ: `GlobalTheory.Chain.RealItLarge.exists_locIt_large`, `GlobalTheory.T.exists_globalFockIntertwiner_tensor_realPlaces`, `GlobalTheory.T.no_thetaLift_discreteSeries_smaller_tower_member`.
- Action: Rewrote paragraphs "The archimedean conditions" and "The intertwiner" in the proof of `res:P6.S9.R06.L3`, deriving (R0)–(R6) from `res:P6.S3.R03.L3`, proving the smaller-member no-occurrence bound $\Lambda(\lambda)_j+\mathsf z\le -s<0$ on all $|\delta|=\mathsf a''$ second-block entries via `res:P6.S3.R03.L2` and `res:A.5.22` (d), and transporting to $\mathsf M_B^-$, $\mathsf M_A$ and $\mathrm{It}^-$ via `res:P6.S3.R03` (T2)–(T3) and (c), `res:P6.S6.R10b.L10` Step 3, `res:A.6.2` and `res:A.5.21` (a). Deleted `res:P6.S9.R06.L3.Ledger`.

### res:P6.S9.R06.L6.Ledger (closed and deleted)
Item (1): The archimedean branching input (`UpperTheory.Lit.realInputE_holds`, dom=960).
- Classification: Kind (4) — structured as a chain of 6 numbered lemmas `res:P6.S9.R06.L23` to `res:P6.S9.R06.L28` (plus preceding notation paragraph) placed before `res:P6.S9.R06.L16`.
- PROOF-READ:
  * `L23`: `PositivityTheory.RgHe.FrameF.frame`, `PositivityTheory.RgHe.Frame`, `PositivityTheory.RgHe.FrameA.frame`, `GlobalTheory.CompanionTheory.RgHeFrame.build` (`ExistsUnitaryInterlacingRealization.lean` arrowhead + Cauchy partial-fraction construction).
  * `L24`: `PositivityTheory.RgHe3.far_closed`, `PositivityTheory.RgHe3.Far`, `PositivityTheory.RgHe3.far_of_trial_bound`, `PositivityTheory.RgHe3.trial_of_inputs`, `PositivityTheory.RgHe3.discrete_series_bound_of_inputs`, `PositivityTheory.RgHe3.casimir_bound_of_inputs` (top level).
  * `L25`: `PositivityTheory.RgHe.occ`, `PositivityTheory.RgHe.Occ`, `PositivityTheory.RgHe.Gp`, `PositivityTheory.RgHe.OccAt`, `PositivityTheory.RgHe3.base_of_far_models_frame`, `PositivityTheory.RgHe.Dec.occurrence_of_walk`, `PositivityTheory.RgHe.Dec.decomposition_existence_holds`, `PositivityTheory.RgHe.Sl.stepL_of`, `PositivityTheory.RgHe.SM.model_walk_of_inputs` (top level).
  * `L26`: `PositivityTheory.RgHe.A.Pf.momentP`, `PositivityTheory.RgHe.A.MomentP`, `GlobalTheory.CompanionTheory.PairingAnalysis.ForPairs`, `Par`, `HeWord`, `Intertw`, `PositivityTheory.UnitaryDecomposition.moment_higher_estimate_holds` (top level), `UpperTheory.Lit.Branch.projLarge_of`, `ProjLarge`, `IsEmb`, `PositivityTheory.RgHe.A.Pf.bigProjP`, `PositivityTheory.UnitaryDecomposition.X4.g0` (top level), `CompanionTheory.Lime.T3.analytic_estimates` (top level).
  * `L27`: `GlobalTheory.CompanionTheory.RgHeA.eigA`, `PositivityTheory.RgHe.A.EigA`, `GlobalTheory.CompanionTheory.RgHeA.TMapPf.tMap`, `PositivityTheory.RgHe.A.TMap`, `UpperTheory.Lit.Branch.mapSmooth`, `MapSmooth`.
  * `L28`: `UpperTheory.Lit.realInputE_holds`, `UpperTheory.Lit.Branch.RealInputE`, `UpperTheory.Lit.Branch.realInputE`, `UpperTheory.Lit.Branch.volDeg`, `GlobalTheory.SepReal.ForPair`, `Par`, `colLen`, `big`.
- STATEMENT-READ: `GlobalTheory.T.interlacing_signature_parity`, `GlobalTheory.T.partial_fraction_coefficient_signs`, `GlobalTheory.T.exists_unitary_interlacing_realization`, `PositivityTheory.RgHe3.square_identity_holds`, `PositivityTheory.RgHe3.discrete_series_data_holds`, `PositivityTheory.RgHe3.second_moment_of_bounds`, `PositivityTheory.RgHe3.identity_holds`, `PositivityTheory.RgHe.LowestKTypeModel.models`, `ofInt`, `seed`, `CompanionTheory.Lime.T3.kFiniteWordBound_indefUnitary`, `PositivityTheory.UnitaryDecomposition.Com.comatrix_word_bound`, `PositivityTheory.RgHe.A.Pf.seedB_of`, `PositivityTheory.UnitaryDecomposition.X4.standard_stabiliser_bound`, `GlobalTheory.T.formal_degree_matrix_coefficient_norm`, `matrix_coefficient_orthogonality_relation`, `formal_degree_schur_lower_bound`, `cyclic_vector_intertwiner_determined`, `GlobalTheory.CompanionTheory.RgHeA.TMapPf.exists_matrix_coefficient_intertwiner`, `GlobalTheory.T.lowest_Ktype_coefficient_explicit_power_decay`, `translateCoefficientIntegralBounds_of_unitary_laws`, `lowestKType_lieWord_normBound`, `translateCoefficientDerivativeIntegralBounds_of_laws`.
- Classical citations used: `res:A.6.1`, `res:A.6.23` (c), `res:A.6.26` (Zuckerman tensor product theorem), plus existing section results `res:P6.S3.R03.L1`, `res:P8.S6.R11.L1` (D4), `res:P8.S6.R11.L3`, `res:P8.S6.R11.L16`.
- Action: Added `res:P6.S9.R06.L23` to `res:P6.S9.R06.L28`; updated proof of `res:P6.S9.R06.L16` (a) to invoke `res:P6.S9.R06.L28`.

Item (2): Reduction step (1) of `res:P6.S9.R06.L17` (`GlobalTheory.T.automorphicPoint_exists_isotropic_reduction_of_small_size`, dom=16).
- Classification: Kind (4) (written directly in step (1) of the proof of `res:P6.S9.R06.L17`, citing `res:P8.S6.R11.L1` (D8) and comparing `res:P8.S6.R11.L22` (i)).
- PROOF-READ: `GlobalTheory.DeepPoint.deep_point`, `GlobalTheory.DeepPoint.exists_step`, `GlobalTheory.SmallFund.small_fundamental_set`, `GlobalTheory.UnipApprox.strong_approximation`.
- STATEMENT-READ: `GlobalTheory.exists_consecutive_ratio_le_rpow`, `GlobalTheory.T.nilradical_first_layer_covering_radius_le`, `GlobalTheory.T.nilradicalCenter_integral_covering_radius`.
- Action: Replaced the ledgered sentence in step (1) of the proof of `res:P6.S9.R06.L17` with the complete proof (canonical Harder-Narasimhan flag from `res:P8.S6.R11.L1`, pigeonhole ratio $\mathrm{hi}/\mathrm{lo}\le(2\mathsf l)^{1/\mathsf q}$ and $\mathrm{hi}^2\le\tfrac14(2\mathsf l)^{1/\mathsf q}$, strong approximation for $N_I$, 2-step Minkowski covering radius reduction in $\mathfrak n_I/\mathfrak z_I$ and $\mathfrak z_I$ with 2-step BCH giving $(\frac{1}{4\sqrt2}+\frac{1}{16})\le\frac14$). Deleted `res:P6.S9.R06.L6.Ledger`.

### res:P6.S9.R06.L7.Ledger (closed and deleted)
Item: Goodness (G1)–(G4) of the standard frames (`GlobalTheory.T.standardAuxiliaryFrames_good_row_grids`, `GlobalTheory.AscFin.GoodStd.std_good`, dom=1300).
- Classification: Kind (4) — structured as a chain of 4 numbered lemmas `res:P6.S9.R06.L29` to `res:P6.S9.R06.L32` (plus preceding notation paragraph) placed before `res:P6.S9.R06.L22`.
- PROOF-READ:
  * `L29`: `GlobalTheory.AscFin.GoodStd.loc_cls`, `GlobalTheory.AscFin.Pieces`, `Pieces.Is`, `cls`, `Cond`, `Splits`, `piecesOf`, `GlobalTheory.AscFinNe.flat_ne_zero` (top level).
  * `L30`: `GlobalTheory.AscFin.shiftId`, `latBig`, `Std`, `IsAuxiliaryVectorWittDec`, `lineLat`, `GlobalTheory.ChiGrid.Places.stA`, `stAbar`, `GlobalTheory.PcBF.pieces_bf`, `GlobalTheory.AscFin.piecesFB_is_and_splits`, `GlobalTheory.AscFin.pcBF_splits`, `GlobalTheory.T.fourierJacobiToBessel_lattice_splits` (top level).
  * `L31`: `GlobalTheory.AscFin.GoodStd.std_good` (full 122–188), `GlobalTheory.OneCosetGood.oneCoset_good`, `GlobalTheory.IwaPlace.iwasawa_at_place` (top level), `GlobalTheory.OneCosetBF.one_coset_bf`, `GlobalTheory.CosetFJ.one_coset_decomposition_base` (top level).
  * `L32`: `GlobalTheory.AscFin.BoxBF.main`, `GlobalTheory.BoxFB.vacG_boxT_fb`, `core_mem`, `line_mem`, `GlobalTheory.LastSeeSaw.lastLat_std`, `latCore_zero_split`.
- STATEMENT-READ: `GlobalTheory.T.doubleMixedModelSupportedClass_subset_splitLatticeVacua`, `doubleMixedModelClass_stable_flat_vacua`, `exists_unfolding_flatMap_ne_zero_fullRank`, `unfoldingConditions_of_flatMap_weilAction_ne_zero`, `besselToFourierJacobi_mixedPieces_admissible`, `fourierJacobi_step_pieces_admissible_splits`, `besselToFourierJacobi_depthLattice_splits`, `finite_lattice_standard_parabolic`, `besselToFourierJacobi_annihilatorPiece_compactOpen`, `bessel_step_pieces_B_finite_adelic_lattices`, `jacobi_to_bessel_pieces_finite_adelic_lattices`, `biduality_depth_lattice_piece_bessel_step`, `bessel_step_pieces_B_mutual_annihilators`, `fourierJacobiToBessel_pieces_mutual_annihilators`, `jacobi_to_bessel_pieces_mutual_annihilators`, `genericCharacter_trivial_besselStep_unitriangular`, `genericCharacter_trivial_fourierJacobi_step`, `bessel_step_core_piece_finite_nonzero_vacuum`, `jacobi_to_bessel_core_piece_nonzero_vacuum`, `exists_ne_zero_latticeVacuum_selfDual`, `goodPosition_and_incAdj_mem_latO_iff_mem_intAt`, `standard_frames_successive_levels`, `goodPlace_oneCoset_of_besselLevel`, `fourierJacobiLevel_oneCoset_at_goodPlace`, `goodPlace_pointCondition_torus_inverseDiag_integral`, `goodPlace_shiftCondition_torus_diag_integral`, `isotropic_condition_last_torus_diagonal_integral`, `CosetFJ.coset_of_places`, `OneCosetBF.assemble`, `splitPlace_tuples_one_orbit_mod_uniformizer_power`, `exists_level_element_off_place`, `besselStep_orbit_at_badPlace_eq_congruenceTranslate`, `besselLevel_oneCoset_at_exceptionalPlaces`, `one_coset_decomposition_statement`, `flatMapNonvanishingCondition_localise`, `latticeStabilizerAtPlace_mem_depthCongruence_gridNode`, `depthCongruenceSubgroup_compactOpen_places_to_adeles`, `boxDepthData_mul_lineVacua_besselLevel`, `besselStep_coreComponent_mem_depthLatticeGridCore`, `besselStep_lineComponent_eq_kappa_lattice_point`, `linked_line_hom_transport_lattice_vacua`, `fourierJacobi_depthDatum_mul_lineVacuum_isVacuum`, `jacobi_step_core_component_mem_core_depth_lattice`, `fourierJacobi_depth_lattice_line_components_mem`, `last_seesaw_lattices_nonzero_line_vacua`, `exists_ne_zero_vacuum_besselLineLattice_rankZero`, `grid_lattices_compact_selfDual_splitting`.
- Classical citations used: `res:A.5.14` (b), `res:A.5.16` (a), `res:A.5.30`, `res:A.5.34`.
- Statement fidelity verification note: Verified `lineLat` against `GlobalTheory.AscFin.lineLat` and `GlobalTheory.ChiGrid.Places.stA` / `stAbar`, confirming $\mathrm{stA}^s\cdot(\mathrm{stAbar}^s)^{-1}\cdot\mathrm{shiftId} = (\mathfrak a\bar{\mathfrak m}^{-1})^s(\bar{\mathfrak a}\mathfrak m^{-1})^{-s}\mathfrak m\bar{\mathfrak m}^{-1} = \mathfrak a^s\bar{\mathfrak a}^{-s}\mathfrak m^{s+1}\bar{\mathfrak m}^{-s-1}$, consistent with `res:P6.S9.R06.L22`.
- Action: Added `res:P6.S9.R06.L29` to `res:P6.S9.R06.L32`; updated proof of `res:P6.S9.R06.L22` to assemble (G1)–(G4) from `L29`–`L32`. Deleted `res:P6.S9.R06.L7.Ledger`.

### res:P6.S9.R06.Ledger (closed and deleted)
Pointer summary for the main theorem. With `L3.Ledger`, `L6.Ledger`, and `L7.Ledger` all closed, no open items remain. Deleted `res:P6.S9.R06.Ledger`.

### Build and automated checks (Pass 3)
- `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S9_b.tex" --name P6_S9_b_close3`: `OK`, `pages=68` (+19 pages over Pass 2's 49 pages), `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 1 (max 12pt)` (solely the pre-existing 11.89pt box in D1 (b); 0 overfull boxes > 10pt in any Pass 3 text), `0 Missing character`.
- Automated script verification: `0` non-ASCII characters; CRLF line endings preserved on all 891 lines (`lf_only = 0`); `0` occurrences of `Ledger`/`conditionally`/`remains open`; all 99 unique `\cref`/`\ref` targets exist in local labels or `label_index.tsv` (`0` missing refs); `0` label collisions of `L23`–`L32` with `label_index.tsv`; all 472 Lean names in Pass 3 text and untouched lines verified present in the SQLite index (the only 2 unfound names, `GlobalTheory.ChiGrid.GridData.Weil.cosVec` and `GlobalTheory.SepRows.multT_le_empty`, are pre-existing on untouched `\Lean{...}` lines).

## DELEGATED TO THE FORMALIZATION (PASS 3)

Each routine verification pointer added in Pass 3 is listed below (every statement was read via `rhq.py sig`/`src`, and every genuine mathematical argument carrying it is written on the page):
- L3 proof: `GlobalTheory.TowerDrop.archimedeanRallisFourth_of_discreteSeriesBlattner`, `GlobalTheory.RealPlaceTheta.exists_record_theta_all`, `GlobalTheory.StepRule.rulePar_of_pairPar`, `GlobalTheory.PairLift.RuleLift.exists_local`, `GlobalTheory.Chain.RealItLarge.exists_locIt_large`, `GlobalTheory.T.exists_globalFockIntertwiner_tensor_realPlaces`, `GlobalTheory.PairIt.exists_seesaw_pair` (the mathematical argument is now on the page via `res:P6.S3.R03.L2`, `res:P6.S3.R03.L3`, `res:P6.S3.R03`, `res:P6.S6.R10b.L10`, and `res:A.5.22` (d); pointers record the formal transport/packaging).
- L23 proof: `GlobalTheory.T.interlacing_signature_parity`, `GlobalTheory.T.partial_fraction_coefficient_signs`, `GlobalTheory.CompanionTheory.RgHeFrame.build`, `GlobalTheory.T.exists_unitary_interlacing_realization`, `PositivityTheory.RgHe.FrameA.frame` (sign counting, rational partial-fraction identities, and finite-dimensional compactness bound; argument printed).
- L24 proof: `PositivityTheory.RgHe3.square_identity_holds`, `PositivityTheory.RgHe3.discrete_series_data_holds`, `PositivityTheory.RgHe3.second_moment_of_bounds`, `PositivityTheory.RgHe3.trial_of_inputs`, `PositivityTheory.RgHe3.casimir_bound_of_inputs`, `PositivityTheory.RgHe3.identity_holds`, `PositivityTheory.RgHe3.discrete_series_bound_of_inputs`, `PositivityTheory.RgHe3.far_of_trial_bound`, `PositivityTheory.RgHe3.far_closed` (infinitesimal unitarity identities, $K$-finite approximation, Markov spectral cut, lowering descent, and scaling arithmetic; 3-step argument printed).
- L25 proof: `PositivityTheory.RgHe.LowestKTypeModel.models`, `ofInt`, `seed`, `PositivityTheory.RgHe3.base_of_far_models_frame`, `PositivityTheory.RgHe.Dec.decomposition_existence_holds`, `PositivityTheory.RgHe.Sl.stepL_of`, `PositivityTheory.RgHe.SM.model_walk_of_inputs`, `PositivityTheory.RgHe.Dec.occurrence_of_walk`, `PositivityTheory.RgHe.occ` (equivalence of models, Schur projection criterion, Zuckerman Casimir-Lagrange step identities, and monotone induction; 3-step argument printed).
- L26 proof: `CompanionTheory.Lime.T3.kFiniteWordBound_indefUnitary`, `PositivityTheory.UnitaryDecomposition.Com.comatrix_word_bound`, `PositivityTheory.UnitaryDecomposition.moment_higher_estimate_holds`, `PositivityTheory.RgHe.A.Pf.momentP`, `PositivityTheory.RgHe.A.Pf.seedB_of`, `CompanionTheory.Lime.T3.analytic_estimates`, `PositivityTheory.UnitaryDecomposition.X4.standard_stabiliser_bound`, `PositivityTheory.UnitaryDecomposition.X4.g0`, `PositivityTheory.RgHe.A.Pf.bigProjP`, `UpperTheory.Lit.Branch.projLarge_of` (Lie word bounds, ball-covering volume ratios, rank-2 boost disintegration, and constant bookkeeping; argument printed).
- L27 proof: `GlobalTheory.T.formal_degree_matrix_coefficient_norm`, `GlobalTheory.T.matrix_coefficient_orthogonality_relation`, `GlobalTheory.T.formal_degree_schur_lower_bound`, `GlobalTheory.T.cyclic_vector_intertwiner_determined`, `GlobalTheory.CompanionTheory.RgHeA.eigA`, `GlobalTheory.CompanionTheory.RgHeA.TMapPf.exists_matrix_coefficient_intertwiner`, `GlobalTheory.CompanionTheory.RgHeA.TMapPf.tMap`, `UpperTheory.Lit.Branch.mapSmooth` (Hilbert-Schmidt compactness, Schur Rayleigh lower bound, Riesz intertwiner, smoothness preservation; full proofs printed).
- L28 proof: `GlobalTheory.T.lowest_Ktype_coefficient_explicit_power_decay`, `GlobalTheory.T.translateCoefficientIntegralBounds_of_unitary_laws`, `GlobalTheory.T.lowestKType_lieWord_normBound`, `GlobalTheory.T.translateCoefficientDerivativeIntegralBounds_of_laws`, `UpperTheory.Lit.Branch.volDeg`, `UpperTheory.Lit.Branch.realInputE`, `UpperTheory.Lit.realInputE_holds` (explicit power decay from `res:P8.S6.R11.L3`, boost integration, Lie derivative bounds, and constant assembly; argument printed).
- L17 proof (step (1)): `GlobalTheory.exists_consecutive_ratio_le_rpow`, `GlobalTheory.DeepPoint.exists_step`, `GlobalTheory.UnipApprox.strong_approximation`, `GlobalTheory.T.nilradical_first_layer_covering_radius_le`, `GlobalTheory.T.nilradicalCenter_integral_covering_radius`, `GlobalTheory.SmallFund.small_fundamental_set`, `GlobalTheory.DeepPoint.deep_point` (pigeonhole step, strong approximation for $N_I$, 2-step Minkowski covering radius and BCH reduction; full argument printed).
- L29 proof: `GlobalTheory.T.doubleMixedModelSupportedClass_subset_splitLatticeVacua`, `GlobalTheory.T.doubleMixedModelClass_stable_flat_vacua`, `GlobalTheory.AscFinNe.flat_ne_zero`, `GlobalTheory.T.exists_unfolding_flatMap_ne_zero_fullRank`, `GlobalTheory.T.unfoldingConditions_of_flatMap_weilAction_ne_zero`, `GlobalTheory.AscFin.GoodStd.loc_cls` (Weyl commutation, mixed-model bump construction, and support extraction; 4-step proof printed).
- L30 proof: `GlobalTheory.T.finite_lattice_standard_parabolic`, `besselToFourierJacobi_annihilatorPiece_compactOpen`, `bessel_step_pieces_B_finite_adelic_lattices`, `jacobi_to_bessel_pieces_finite_adelic_lattices`, `biduality_depth_lattice_piece_bessel_step`, `bessel_step_pieces_B_mutual_annihilators`, `fourierJacobiToBessel_pieces_mutual_annihilators`, `jacobi_to_bessel_pieces_mutual_annihilators`, `genericCharacter_trivial_besselStep_unitriangular`, `genericCharacter_trivial_fourierJacobi_step`, `bessel_step_core_piece_finite_nonzero_vacuum`, `jacobi_to_bessel_core_piece_nonzero_vacuum`, `exists_ne_zero_latticeVacuum_selfDual`, `GlobalTheory.AscFin.pcBF_splits`, `GlobalTheory.T.besselToFourierJacobi_depthLattice_splits`, `GlobalTheory.T.fourierJacobiToBessel_lattice_splits`, `GlobalTheory.PcBF.pieces_bf`, `GlobalTheory.AscFin.piecesFB_is_and_splits` (place-by-place lattice integrality, Pontryagin duality via `res:A.5.34`, generic character checks, and Witt-coordinate splitting; mechanism printed).
- L31 proof: `GlobalTheory.T.goodPosition_and_incAdj_mem_latO_iff_mem_intAt`, `standard_frames_successive_levels`, `GlobalTheory.IwaPlace.iwasawa_at_place`, `GlobalTheory.T.goodPlace_pointCondition_torus_inverseDiag_integral`, `goodPlace_shiftCondition_torus_diag_integral`, `isotropic_condition_last_torus_diagonal_integral`, `GlobalTheory.OneCosetGood.oneCoset_good`, `GlobalTheory.T.fourierJacobiLevel_oneCoset_at_goodPlace`, `GlobalTheory.CosetFJ.coset_of_places`, `GlobalTheory.OneCosetBF.assemble`, `GlobalTheory.T.splitPlace_tuples_one_orbit_mod_uniformizer_power`, `exists_level_element_off_place`, `besselStep_orbit_at_badPlace_eq_congruenceTranslate`, `besselLevel_oneCoset_at_exceptionalPlaces`, `one_coset_decomposition_statement`, `flatMapNonvanishingCondition_localise`, `latticeStabilizerAtPlace_mem_depthCongruence_gridNode`, `depthCongruenceSubgroup_compactOpen_places_to_adeles` (local Iwasawa + 3-clause torus integrality off $S_0$, split-place congruence lifting on $S_0$, and restricted-product adelic assembly; full mechanism printed).
- L32 proof and L22 assembly: `GlobalTheory.T.besselStep_coreComponent_mem_depthLatticeGridCore`, `besselStep_lineComponent_eq_kappa_lattice_point`, `linked_line_hom_transport_lattice_vacua`, `GlobalTheory.AscFin.BoxBF.main`, `GlobalTheory.T.jacobi_step_core_component_mem_core_depth_lattice`, `fourierJacobi_depth_lattice_line_components_mem`, `GlobalTheory.BoxFB.vacG_boxT_fb`, `GlobalTheory.T.exists_ne_zero_vacuum_besselLineLattice_rankZero`, `grid_lattices_compact_selfDual_splitting`, `GlobalTheory.LastSeeSaw.latCore_zero_split`, `lastLat_std`, `GlobalTheory.AscFin.GoodStd.std_good`, `GlobalTheory.T.standardAuxiliaryFrames_good_row_grids` (coordinate projections of core/line vacua, self-duality of line lattices, and seesaw splitting; proofs printed).


## REFEREE 3

Independent blind-unfolding Pass 3 referee audit (2026-12-06). Private blind unfolding notes written first at `paper/tex/build/scratch_ref3_P6_S9_b/blind_lean_notes.md` before inspecting `P6_S9_b.tex`, `P6_S9_b.closure.md`, or `## CLOSURE (PASS 3)` above.

### Verification summary
- Diff check (`diff_changed_labels.py P6_S9_b`): 0 deleted non-Ledger labels, 0 lost `\Origin`/`\Lean` lines; 4 Ledger remarks deleted (`res:P6.S9.R06.L3.Ledger`, `.L6.Ledger`, `.L7.Ledger`, `res:P6.S9.R06.Ledger`); 0 dangling references to deleted Ledger labels across all non-generated section files (`P0`..`P15`, `P16_S13_a`, `P16_S13_b`, `P16_S14`).
- All 114 `\LeanRef` names introduced in Pass 3 plus 1 newly added `\LeanRef` (`GlobalTheory.T.matrix_coefficient_integrable_square`) verified present via `rhq.py sig`.
- All 14 audited results unfolded field-by-field (`EXACT`: 11, `DEVIATION`: 2 [`L27`, `L32`], `WRONG`: 1 [`L31` via notation type clash on `S_0`], `NOT CHECKED`: 0).
- All 4 deleted Ledger remarks are genuinely closed on the page without disguised outlines (`ledger_remarks_after = 0`).

### Lean declarations read (Referee 3)
- **STATEMENT-READ** (blind unfolding + companion checks): `GlobalTheory.T.separating_family_extend_by_twist`, `GlobalTheory.FunPr.ThetaLocalInputs` (53 fields), `GlobalTheory.SepRows.PairEx`, `RowModels`, `RowStep`, `Gap`, `OffQ`, `parRow`, `Ev`, `DepFixed`, `Dep`, `depLat`, `lev`, `CoreVol`, `GlobalTheory.IndefiniteRowSideFullHecke.CuspAlongSmoothLifts.Sizes`, `LevelPlusSubgroup.SizeRows`, `GlobalTheory.FunObj.Vol.IsRow`, `LiftConv`, `liftA`, `Formalism.IndefR.Links.IsItW`, `Formalism.IndefR.Mult.MultT`, `Formalism.IndefR.Datum.WO`, `latO`, `IsSelfDualC`, `Formalism.IndefR.Lev.levA`, `Formalism.L2.Theta.IsInfFam`, `IsAutFun`, `IsCuspFun`, `IsStdChar`, `GlobalTheory.ChiGrid.GridData`, `Places`, `Places.S0`, `Places.W0`, `Places.stA`, `Places.stAbar`, `Places.modulBar`, `S1`, `congLev`, `PositivityTheory.RgHe.FrameF.frame`, `Frame`, `Occ`, `ForGp`, `Gp` (8 fields), `OccAt`, `PositivityTheory.UnitaryDecomposition.Fits`, `HeWord`, `emb`, `Par`, `Dec`, `casT`, `Formalism.REAL.UJ`, `muG`, `hs` (squared HS norm), `Formalism.QuantumDeterminants.IsHCParam`, `GapAtLeast`, `lowK`, `Formalism.MainNotions.S.IsDS`, `IsLowUnit`, `lowKSub`, `vNormSq`, `IsKTypeOf`, `PI.PhMeasCore.smoothVecs`, `SmoothOnH`, `PositivityTheory.RgHe3.far_closed`, `Far`, `Over`, `PositivityTheory.RgHe.A.Pf.momentP`, `MomentP`, `EigA`, `TMap`, `GlobalTheory.CompanionTheory.PairingAnalysis.ForPairs`, `Par`, `Intertw`, `GlobalTheory.CompanionTheory.UnitaryFramesMetricPeriods.IsU`, `IsFd`, `IsIsoMap`, `IsMap`, `GlobalTheory.CompanionTheory.RgHeA.eigA`, `UpperTheory.Lit.realInputE_holds`, `UpperTheory.Lit.Branch.RealInputE`, `ProjLarge`, `MapSmooth`, `packEx_of_eigen`, `GlobalTheory.SepReal.ForPair`, `Par` (13 fields), `big`, `hsn`, `colLen`, `nbh`, `GlobalTheory.Ell.SmV`, `dR`, `lieOf`, `GlobalTheory.SepPer.PackEx`, `DepthPays`, `Pays`, `Pack`, `Pack.Base`, `Pack.RealAt`, `Pack.Is`, `Adapted`, `loss`, `Long`, `Lip`, `rdisc`, `latAt`, `GlobalTheory.T.norm_cuspForm_le_of_shortLine`, `GlobalTheory.T.gridDepth_pays_every_loss`, `GlobalTheory.AscFin.OnStd`, `Pieces`, `Pieces.Is`, `FinLat`, `cls`, `Cond`, `Splits`, `piecesOf`, `Std`, `IsAuxiliaryVectorWittDec`, `lineLat`, `shiftId`, `latBig`, `pcBF`, `pcFB`, `xFB`, `yBF`, `GlobalTheory.Asc.TowerEx`, `Frames`, `Frames.Ends`, `Frames.Good`, `Loc`, `LastLat`, `VacG`, `Ann`, `GlobalTheory.Unf.Step`, `Rgrp`, `GlobalTheory.MixModel.HypDec`, `OrthDec`, `extX`, `extY`, `incX`, `incY`, `incAdj`, `boxS`, `boxT`, `GlobalTheory.MixPer.xZero`, `yZero`, `xLast`, `flatAt`, `psiE`, `upSum`, `GlobalTheory.FinPl.grpAt`, `idOff`, `MxAt`, `InK`, `GlobalTheory.T.besselToFourierJacobi_mixedPieces_admissible`, `fourierJacobi_step_pieces_admissible_splits`, `besselLevel_oneCoset_at_exceptionalPlaces`, `one_coset_decomposition_statement`, `goodPlace_oneCoset_of_besselLevel`, `fourierJacobiLevel_oneCoset_at_goodPlace`, `depthCongruenceSubgroup_compactOpen_places_to_adeles`, `boxDepthData_mul_lineVacua_besselLevel`, `fourierJacobi_depthDatum_mul_lineVacuum_isVacuum`, `last_seesaw_lattices_nonzero_line_vacua`, `existsGoodGridFrames_of_depthFixed`, `partial_fraction_diagonal_identity`, `partial_fraction_square_identity`, `partial_fraction_off_diagonal_identity`, `formal_degree_schur_lower_bound`, `matrix_coefficient_integrable_square`, `lowest_Ktype_coefficient_explicit_power_decay`, `translateCoefficientIntegralBounds_of_unitary_laws`, `lowestKType_lieWord_normBound`, `translateCoefficientDerivativeIntegralBounds_of_laws`, `exists_adelicBump_periodic_under_adjointLattice`, `splitPlace_tuples_one_orbit_mod_uniformizer_power`, `PairLift.RuleLift.exists_local`, `Chain.RealItLarge.exists_locIt_large`, `exists_globalFockIntertwiner_tensor_realPlaces`, `PairIt.exists_seesaw_pair`.
- **PROOF-READ**: `GlobalTheory.RowArrow.separatingFamily_extends_by_twisted_row`, `GlobalTheory.TowerDrop.archimedeanRallisFourth_of_discreteSeriesBlattner`, `GlobalTheory.RealPlaceTheta.exists_record_theta_all`, `GlobalTheory.StepRule.rulePar_of_pairPar`, `GlobalTheory.Count.FirstLayer.main`, `GlobalTheory.Count.CentralCover.main`, `GlobalTheory.SmallFund.small_fundamental_set`, `GlobalTheory.DeepPoint.deep_point`, `GlobalTheory.CompanionTheory.RgHeFrame.build` (`ExistsUnitaryInterlacingRealization.lean` full), `PositivityTheory.RgHe.FrameA.frame`, `PositivityTheory.RgHe3.SquareIdentity` (`SquareIdentityHolds.lean`), `FarClosed.lean`, `CasimirBoundOfInputs.lean`, `MarkovInequalityHolds.lean`, `IdentityHolds.lean`, `DiscreteSeriesBoundOfInputs.lean`, `LargeParameterSqrtBound.lean`, `PositivityTheory.RgHe.Sl.stepL_of`, `PositivityTheory.RgHe.SM.model_walk_of_inputs`, `PositivityTheory.UnitaryDecomposition.momentHeA_of`, `PositivityTheory.UnitaryDecomposition.X4.standard_stabiliser_bound` (`IsFdAbs.lean`), `PositivityTheory.RgHe.A.Pf.bigProjP` (`IsFdOfSchurK.lean`), `UpperTheory.Lit.Branch.projLarge_of`, `GlobalTheory.CompanionTheory.RgHeA.eigA` (`ExistsEigOfLow.lean`), `GlobalTheory.CompanionTheory.RgHeA.TMapPf.tMap` & `exists_matrix_coefficient_intertwiner` (`ExistsMatrixCoefficientIntertwiner.lean`), `UpperTheory.Lit.Branch.mapSmooth`, `UpperTheory.Lit.Branch.realInputE` (`BranchInput.lean`), `UpperTheory.Lit.Branch.volDeg` (`BranchVol.lean`), `GlobalTheory.AscFin.GoodStd.loc_cls`, `GlobalTheory.AscFin.GoodStd.std_good`, `GlobalTheory.AscFinNe.flat_ne_zero`, `GlobalTheory.AscFinCond.cond_of_flatS_ne`, `GlobalTheory.PcBF.pieces_bf`, `GlobalTheory.AscFin.pcBF_splits`, `GlobalTheory.AscFin.piecesFB_is_and_splits`, `GlobalTheory.OneCosetGood.oneCoset_good`, `GlobalTheory.OneCosetBF.one_coset_bf`, `GlobalTheory.AscFin.BoxBF.main`, `GlobalTheory.BoxFB.vacG_boxT_fb`, `GlobalTheory.LastSeeSaw.lastLat_std`.

### Repairs applied to `P6_S9_b.tex`
1. **Blocker (Notation line 659 -> `res:P6.S9.R06.L31`, `L32`)**: Fixed false `$S_0=W_0\cup\overline{W_0}$` (places of $E$ vs $F$, directly clashing with L31's `$v\notin S_0$ of $F$`) to `places datum $(S_0,W_0)$ (where $S_0$ is the finite set of split places of $F$ and $W_0\cup\overline{W_0}$ are the places of $E$ lying over $S_0$, with one chosen place $w(v)\in W_0$ above each $v\in S_0$)`, and corrected `$\mathfrak a$ the fractional ideal of the places datum` to `$\mathfrak a$ the fractional ideal carried by the host` (`D.host.AA`).
2. **Major (`res:P6.S9.R06.L23` proof)**: Fixed sign error in partial-fraction identity `$\sum_j\frac{\mathrm{pfR}_j}{d_i-d'_j}=d_i-\mathrm{pfX}$` to `$\mathrm{pfX}-d_i$` (verified against `GlobalTheory.T.partial_fraction_diagonal_identity`).
3. **Major (`res:P6.S9.R06.L24` Step 2 proof)**: Replaced wrong `\cref{res:P8.S6.R11.L16}` ("Compression formula for the lowest $K$-type") with `\cref{res:P6.S8.R02.L16}` ("Layers above the lowest $K$-type"), and added the 1-line Markov bound `$\langle(1-T)y,y\rangle\le\frac{1}{4S}\langle(\kappa-\mathrm{Cas})y,y\rangle\le\frac14\norm y^2$`.
4. **Major (`res:P6.S9.R06.L27` (b) proof + statement deviation)**: Replaced the unjustified $L^2$-claim for $g\mapsto\langle x,\rho(g)v\rangle$ with the 3-line Bochner-integral / Young's-inequality proof (`\LeanRef{GlobalTheory.T.matrix_coefficient_integrable_square}`), separated the formal-degree hypothesis of (a)--(b) from (c) (renaming $\sigma$ to $\sigma'$ in (c) to avoid symbol clash), and added the explicit cyclic-vector adjoint-pairing step in (a).
5. **Major (`res:P6.S9.R06.L29` Step 4 proof + Step 3 & notation)**: Replaced the false multiplicative substitution `$u\mapsto u(1+N)$` in Step 4 with the true additive shift `$u\mapsto u+N$` on $U_\rho(\A_E)$ (matching `GlobalTheory.AscFinCond.cond_of_flatS_ne`), fixed the dimension mismatch `$y+B_2$` to `$y+B_2^{\rm adj}$` in Step 3 (`exists_adelicBump_periodic_under_adjointLattice`), and clarified `$1\le l<\rho$` in `(shift)`.
6. **Minors (`L25`, `L26`, `L28`, `L31`, `L32` proofs)**: Clarified the Casimir-difference operator in L25 Step 2; added the explicit $B_{\epsilon'}(1)$-thickening Fubini step in L26(b); clarified the $\mathrm{Ad}(g_0^{-1})$ conjugation in L28; corrected direct commutation of $\iota_{\mathfrak h_W}(\gamma)$ and $m(t)$ in L31(a); sharpened $\overline{\mathfrak I}=\mathfrak I^{-1}$ in L32(c).

### Build after Referee 3 repairs
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S9_b.tex" --name P6_S9_b_g`: `OK`, `pages=68`, `0 undefined control sequences`, `0 multiply defined labels`, `0 Missing character`, `0` non-ASCII bytes, CRLF preserved (890 lines), `1` pre-existing overfull box > 10pt (12pt in D1 (b)).

## REFEREE 4

Independent referee (9 Dec 2026) of the third closing pass. Statements of the ten added lemmas audited blind (Lean unfolded before the printed text was compared); proofs of L3, L16, L17, L22-L32 read against the Lean proof bodies. Report: `paper/tex/reviews/closure/P6_S9_b.referee4.md`. Backup of the file before this referee's edits: `paper/tex/build/scratch_ref4_P6_S9_b/P6_S9_b.before_ref4.tex`.

### Lean declarations read

- STATEMENT-READ (blind, with all predicates unfolded): `PositivityTheory.RgHe.Frame`, `PositivityTheory.UnitaryDecomposition.Fits`, `...HeWord`, `...emb`, `PositivityTheory.RgHe.blk0`, `PositivityTheory.RgHe.dg`, `Formalism.REAL.UJ`, `Formalism.REAL.inUJ`, `Formalism.REAL.Jm`, `Formalism.REAL.hs`; `PositivityTheory.RgHe3.Far`, `PositivityTheory.RgHe3.Over`, `Formalism.MainNotions.S.IsDS` (with `IsURepOn`, `IsIrredOn`, `IsSqIntOn`, `IsKTypeOf`, `vNormSq`, `UJset`, `lowKSub`, `IsLowUnit`, `IsFdeg`), `Formalism.QuantumDeterminants.IsHCParam`, `...GapAtLeast`, `...lowK`; `PositivityTheory.RgHe.Occ` (with `Gp`, `OccAt`, `IsHMap`, `ForGp`); `PositivityTheory.RgHe.A.MomentP` (with `GlobalTheory.CompanionTheory.PairingAnalysis.ForPairs`, `Par`, `Intertw`, `colSq`); `UpperTheory.Lit.Branch.ProjLarge` (with `GlobalTheory.SepReal.ForPair`, `Par`, `Signs`, `Interlaced`, `hsn`, `colLen`, `big`, `UpperTheory.Lit.Branch.IsEmb`, `GlobalTheory.SepReal.IsHMap`); `PositivityTheory.RgHe.A.EigA`, `PositivityTheory.RgHe.A.TMap` (with `GlobalTheory.CompanionTheory.UnitaryFramesMetricPeriods.IsU`, `IsFd`, `IsMap`, `IsIsoMap`), `UpperTheory.Lit.Branch.MapSmooth` (with `GlobalTheory.Ell.SmV`, `dR`, `lieOf`); `UpperTheory.Lit.Branch.RealInputE`; `GlobalTheory.AscFin.GoodStd.loc_cls` (with `GlobalTheory.AscFin.Pieces`, `Pieces.Is`, `FinLat`, `cls`, `Cond`, `Splits`, `piecesOf`, `MxOff`, `GlobalTheory.FinPl.idAt`, `idOff`, `MxAt`, `InK`, `grpAt`, `Pl`); `GlobalTheory.T.besselToFourierJacobi_mixedPieces_admissible`, `GlobalTheory.T.fourierJacobi_step_pieces_admissible_splits` (with `pcBF`, `pcFB`, `latBig`, `shiftId`, `GlobalTheory.ChiGrid.Places.modul`, `modulBar`, `GlobalTheory.MixPer.xZero`, `xLast`, `yZero`, `GlobalTheory.Asc.latRow`, `latCore`); `GlobalTheory.T.besselLevel_oneCoset_at_exceptionalPlaces`, `GlobalTheory.T.one_coset_decomposition_statement`, `GlobalTheory.T.goodPlace_oneCoset_of_besselLevel`, `GlobalTheory.T.fourierJacobiLevel_oneCoset_at_goodPlace`, `GlobalTheory.T.depthCongruenceSubgroup_compactOpen_places_to_adeles` (with `CosetAt`, `GoodAt`, `StdAt`); `GlobalTheory.T.boxDepthData_mul_lineVacua_besselLevel`, `GlobalTheory.T.fourierJacobi_depthDatum_mul_lineVacuum_isVacuum`, `GlobalTheory.T.last_seesaw_lattices_nonzero_line_vacua` (with `GlobalTheory.AscFin.lineLat`, `idLat`).
- PROOF-READ: `PositivityTheory.RgHe3.far_closed` and its dominator children (statements `Mom2`, `Trial`, `Cut`, `Ident`, `DSData`, `Core`, `HCOf`), `PositivityTheory.RgHe3.identity_holds`; `PositivityTheory.RgHe.Sl.stepL_of`, `PositivityTheory.RgHe.Sl.corner_val`, `PositivityTheory.RgHe.Dec.decomposition_existence_holds` (kids), `PositivityTheory.UnitaryDecomposition.Dec` (structure), `PositivityTheory.RgHe.SM.model_walk_of_inputs` (kids), `PositivityTheory.RgHe.LowestKTypeUnitIntegral.lowestKTypeModel`; `PositivityTheory.UnitaryDecomposition.momentHeA_of`, `...moment_higher_estimate_holds`, `...Com.comatrix_word_bound`, `...Comat`, `...DecEx`, `...DecB.unitary_decomposition_exists`, `...idem_avg`; `UpperTheory.Lit.Branch.projLarge_of`; `UpperTheory.Lit.realInputE_holds`, `UpperTheory.Lit.Branch.realInputE` (and kids), definitions `EmbLaws`/`Boost`/`PowInt`/`DecPow`/`IntBounds`/`DerBounds` file `OneMemNbh.lean`; `GlobalTheory.AscFin.GoodStd.std_good`; `GlobalTheory.T.automorphicPoint_exists_isotropic_reduction_of_small_size`, `GlobalTheory.SmallFund.small_fundamental_set` (statement).

### Findings and changes

1. **res:P6.S9.R06.L24 (major, repaired).** The identification step of Step 2 (a unitary representation containing a lowest K'-type killed by the non-compact lowering roots contains every discrete series of that parameter) was justified only by 'as in' P6.S3.R03.L1 and P6.S8.R02.L16. The Lean statement used:
```lean
Development/WeilBound/RepresentationTheoryGL/HolomorphicDiscreteSeries/HarishChandraDescent/Commutant.lean: 62 lines; showing 40-44
    40| def Ident : Prop := ForRep fun {n} ε H _ _ _ ρ => ∀ (mu : Fin n → ℝ) (h : ℝ), Formalism.QuantumDeterminants.IsHCParam mu → GapAtLeast ε mu h →
    41|   (n : ℝ) ^ 3 + 2 * n + 1 < h → ∀ V : Submodule ℂ (smD ε ρ), IsKIrrHW ε (smE ε ρ) (lowK ε mu) V →
    42|   NoDown ε (smE ε ρ) (lowK ε mu) V → ∀ (H' : Type) [NormedAddCommGroup H'] [InnerProductSpace ℂ H'] [CompleteSpace H']
    43|     (σ : Matrix (Fin n) (Fin n) ℂ → (H' →L[ℂ] H')), Formalism.MainNotions.S.IsDS ε mu σ →
    44|       ∃ j : H' →L[ℂ] H, j ≠ 0 ∧ ∀ g ∈ UJset ε, ∀ x, j (σ g x) = ρ g (j x)
```
   Change: the step is now written out (Cas = cas(mu) on V; P6.S8.R02.L16 (b) in M1 + M2 and the argument of the proof of P6.S3.R03.L1 give an injective g-map iota from the K'-finite vectors of sigma into U(g)V; A.6.25 (d) gives the invariant closure with K'-finite vectors iota(M2); A.6.2 (a) irreducibility; A.6.25 (e) the unitary intertwiner). Also corrected '>' to '\ge' in $L'_a-L'_b\ge\mathsf n^3+4\mathsf n+2$ (the hypothesis only gives the weak inequality, which is what `HCOf` needs).

2. **res:P6.S9.R06.L25 (blocker, not repairable in this run; Ledger added).** (i) 'Stepping mu down' (`PositivityTheory.RgHe.SM.stepM`, dominated subtree 75) was a single descriptive sentence. (ii) The displayed identity of 'Stepping lambda down' was asserted with 'through the Capelli/Casimir identity' and no derivation; it is the statement of
```lean
[theorem] PositivityTheory.RgHe.Sl.corner_val  (Development/WeilBound/RepresentationTheoryGL/HolomorphicDiscreteSeries/IntertwinerAdjoints/IntertwAdj.lean:24-85, dom=1)
    24| theorem corner_val {lam : Fin (n + 1) → ℝ} {mu : Fin n → ℝ} (hF : Fits ε ε' e) (hl : Formalism.QuantumDeterminants.IsHCParam lam)
    25|     (hm : Formalism.QuantumDeterminants.IsHCParam mu) (hπ : IsDS ε lam π) (hσ : IsDS ε' mu σ) (X : Dec ε lam π) (s : Fin (n + 1))
    26|     (hs : s ∈ X.S) (hκ : X.κ s = (lam s : ℂ) + (((n + 1 : ℕ) : ℂ) - 1) / 2) (P : H →L[ℂ] H') (hP : Intertw ε' e π σ P)
    27|     (η : H) (hη : η ∈ PI.PhMeasCore.smoothVecs (Jm ε) π) :
    28|     (∏ j ∈ univ.erase s, ((lam j - lam s : ℝ) : ℂ)) • P (X.p s (Pi.single (zi e) η) (zi e)) =
    29|       (∏ j, ((mu j - lam s + 1 / 2 : ℝ) : ℂ)) • P η
        (declaration spans 61 lines)
```
   (iii) The text applied the interpolation 'to the U(epsilon')-invariant vector e_star (x) eta', which is false (only the covector e_star is fixed). (iv) The Hilbert-space decomposition used (structure `Dec`: projections `p`, maps `pr`, constants `c`, form identity, Casimir-difference eigenvalues) is only cited as Zuckerman's theorem A.6.26, which is a statement about (g,K)-modules:
```lean
Development/WeilBound/CoreStatements/BranchingTraces/HeBranching.lean: 165 lines; showing 129-147
   129| structure Dec (ε : Fin m → Bool) (lam : Fin m → ℝ) (π : Matrix (Fin m) (Fin m) ℂ → (H →L[ℂ] H)) : Type 1 where
   130|   S : Finset (Fin m)
   131|   Hs : Fin m → Type
   132|   [nH : ∀ s, NormedAddCommGroup (Hs s)]
   133|   [iH : ∀ s, InnerProductSpace ℂ (Hs s)]
   134|   [cH : ∀ s, CompleteSpace (Hs s)]
   135|   πs : ∀ s, Matrix (Fin m) (Fin m) ℂ → (Hs s →L[ℂ] Hs s)
   136|   ds : ∀ s ∈ S, Formalism.QuantumDeterminants.IsHCParam (lam - Pi.single s 1) ∧ IsDS ε (lam - Pi.single s 1) (πs s)
   137|   p : Fin m → (Fin m → H) → Fin m → H
   138|   pr : ∀ s, (Fin m → H) → Hs s
   139|   c : Fin m → ℂ
   140|   κ : Fin m → ℂ
   141|   p_sm : ∀ s ∈ S, ∀ x ∈ SmT ε π, p s x ∈ SmT ε π
   142|   sum : ∀ x ∈ SmT ε π, ∑ s ∈ S, p s x = x
   143|   p_act : ∀ s ∈ S, ∀ g : UJ ε, ∀ x ∈ SmT ε π, p s (actT π (um g) x) = actT π (um g) (p s x)
   144|   pr_act : ∀ s ∈ S, ∀ g : UJ ε, ∀ x ∈ SmT ε π, pr s (actT π (um g) x) = πs s (um g) (pr s x)
   145|   form : ∀ s ∈ S, ∀ x ∈ SmT ε π, ∀ y ∈ SmT ε π, formT ε y (p s x) = c s * ⟪pr s y, pr s x⟫_ℂ
   146|   cas : ∀ s ∈ S, ∀ x ∈ SmT ε π, casT ε π (p s x) = κ s • p s x
   147|   κ_inj : Set.InjOn κ S
```
   Changes: corrected (iii); stated the corner identity explicitly as an input with pointer; flagged (iv) and (i) in the text; added `res:P6.S9.R06.L25.Ledger` with the three open inputs, Lean entry points and sizes.

3. **res:P6.S9.R06.L26 (a) (blocker: outline at the key estimate; repaired as far as possible, Ledger added).** The printed proof asserted that each summand is a matrix coefficient of pi_s and that 'the norm of the functional u -> <xi,u_{e_star}> on pi_s' is 'estimated using the reproducing property of eta and Lie-algebra word bounds ... bounded polynomially in T'. The Lean proof (`momentHeA_of`) instead builds a vector b' by averaging (`idem_avg`), proves the identity kappa<eta,xi><xi,(p_s x)_z> = c_s<b',pr_s x>, and uses the constants of
```lean
Development/WeilBound/CoreStatements/BranchingTraces/HeBranching.lean: 165 lines; showing 159-162
   159| def Comat : Prop := ForPairs fun {n} ε lam ε' _ B e H H' _ _ _ _ _ _ π σ _ => ∀ (X : Dec ε lam π), ∀ s ∈ X.S,
   160|   (∀ v ∈ lowKSub ε lam π, ∀ l c, ‖X.p s (Pi.single l v) c‖ ≤ (8 * ((n : ℝ) + 1) * B) ^ (4 * (n + 1)) * ‖v‖) ∧
   161|   ∃ γ : ℂ, ‖γ‖ ≤ (8 * ((n : ℝ) + 1) * B) ^ (n + 1) ∧ ∀ P : H →L[ℂ] H', Intertw ε' e π σ P →
   162|     ∀ η ∈ PI.PhMeasCore.smoothVecs (Jm ε) π, P (X.p s (Pi.single (zi e) η) (zi e)) = γ • P η
```
   Change: the proof of (a) is rewritten with this argument (identity (*), evaluation c_s|b'|^2 = kappa^2 gamma_s |<eta,xi>|^2 via the corner identity, Schur orthogonality for pi_s, |c_s| |pr_s(e_l (x) v)|^2 <= T^{4(n+1)} from the form identity and the comatrix bound, d_pi/d_s <= T^{n+1} from A.6.1 (e), Cauchy-Schwarz and summation). Remaining inputs (the Hilbert-space decomposition, `Comat`) are recorded in the new `res:P6.S9.R06.L26.Ledger`. Part (b) checked line by line (Markov step, boost factorisation, B(1)-thickening and Fubini, constants 4DK_0 <= big(100)^2): sound.

4. **res:P6.S9.R06.L28 (major, not repairable in this run; Ledger added).** The integral estimates (iii) and (iv) for translated lowest-K-type coefficients are each one sentence naming ingredients. Lean statements:
```lean
Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/OneMemNbh.lean: 242 lines; showing 146-156
   146| def IntBounds : Prop := ∀ C₀ : ℝ, 0 < C₀ → ∃ C : ℝ, 0 < C ∧ ForPair fun n e ε lam ε' _ B _ _ _ _ _ _ π _ => ∀ v₀, IsLowUnit ε lam π v₀ →
   147|   ∀ g₀ ∈ UJset ε, hsn g₀ ≤ (8 * ((n : ℝ) + 1) * B) ^ (C₀ * ((n : ℝ) + 1)) →
   148|     (∀ g ∈ UJset ε, Integrable (fun h => ⟪π g₀ v₀, π (g * embH e (umat h)) (π g₀ v₀)⟫_ℂ) (muG ε') ∧
   149|       ∫ h, ‖⟪π g₀ v₀, π (g * embH e (umat h)) (π g₀ v₀)⟫_ℂ‖ ∂muG ε' ≤
   150|         (muG ε' (nbh ε' (1 / 4))).toReal * big C n B * colLen e g ^ (-(2 * (n : ℝ) + 7))) ∧
   151|     ∃ A : ℝ, ∀ g ∈ UJset ε, ‖⟪π g₀ v₀, π g (π g₀ v₀)⟫_ℂ‖ ≤ A * hsn g ^ (-(20 * ((n : ℝ) + 1) ^ 2))
   152| 
   153| def DerBounds : Prop := ∀ C₀ : ℝ, 0 < C₀ → ∃ C : ℝ, 0 < C ∧ ForPair fun n e ε lam ε' _ B _ _ _ _ _ _ π _ => ∀ v₀, IsLowUnit ε lam π v₀ →
   154|   ∀ g₀ ∈ UJset ε, hsn g₀ ≤ (8 * ((n : ℝ) + 1) * B) ^ (C₀ * ((n : ℝ) + 1)) → ∀ X ∈ lieOf (Jm ε'), hsn X ≤ 1 →
   155|     Integrable (fun h => ⟪dR π (embL e X) (π g₀ v₀), π (embH e (umat h)) (π g₀ v₀)⟫_ℂ) (muG ε') ∧
   156|       ∫ h, ‖⟪dR π (embL e X) (π g₀ v₀), π (embH e (umat h)) (π g₀ v₀)⟫_ℂ‖ ∂muG ε' ≤ (muG ε' (nbh ε' (1 / 4))).toReal * big C n B
```
   Change: flagged in the text; added `res:P6.S9.R06.L28.Ledger` (entry points `translateCoefficientIntegralBounds_of_unitary_laws` 15, `boostDecompositionNormBound_of_embeddingLaws` 18, `negativeNormPowerIntegrable_of_ballVolume` 6, `volume_of_ball_bound` 10, `lowest_Ktype_coefficient_explicit_power_decay` 7, `translateCoefficientDerivativeIntegralBounds_of_laws` 19, `lowestKType_lieWord_normBound` 33). The assembly (choice of v_0, w_0, use of L26 (b) and L27, volume bound for d_sigma, constants C = C1+C3+C2+201) re-checked: sound.

5. **Theorem-level Ledger restored** as `res:P6.S9.R06.Ledger` (deleted by the third pass with 'all items closed'); it now lists only the archimedean branching items above (the Rallis package of L3, the reduction step of L17 and the goodness of the standard frames are on the page).

6. **res:P6.S9.R06.L27 (statement DEVIATION, not changed).** (a)-(b) add 'Hausdorff' to the hypotheses on Gamma; the Lean `EigA`/`TMap` do not assume it. Harmless: it is the standing convention of A.6.23, which the proof cites, and the only application is Gamma = U(epsilon'). Proofs of (a)-(c) checked (self-adjointness, Hilbert-Schmidt bound, cyclic-vector lower bound with <a,K_v a> the conjugate of <z,Q z>, spectral theorem; Riesz construction of T_0; smoothness): sound.

7. **Sound, no change:** L3 (mirror-case smaller-member computation Lambda(lambda)_j + z <= -s re-derived; A.5.22 (d) and P6.S3.R03.L2 read), L16, L17 (pigeonhole, strong approximation, BCH decomposition and the constant 1/(4 sqrt 2) + 1/16 <= 1/4 re-derived), L22 (assembly matches `std_good` line by line), L23 (arrowhead/Cauchy construction, both partial-fraction identities, sign parity, g in U(epsilon), X g = g diag(d), commutator bound re-derived), L29, L30, L31, L32 (compressed local lattice computations; key mechanisms on the page; sizes listed in the report).

### Build after Referee 4 repairs
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S9_b.tex" --name P6_S9_b_ref4`: `OK`, `pages=71`, `0 undefined control sequences`, `0 multiply defined labels`, 1 pre-existing overfull box > 10pt (12pt). All 103 `\cref`/`\ref` targets are local or in `label_index.tsv`; all `\LeanRef` and `\texttt` Lean names exist; 0 non-ASCII bytes; CRLF preserved (920 lines). Ledger remarks in the file: 4 (`res:P6.S9.R06.L25.Ledger`, `res:P6.S9.R06.L26.Ledger`, `res:P6.S9.R06.L28.Ledger`, `res:P6.S9.R06.Ledger`).
