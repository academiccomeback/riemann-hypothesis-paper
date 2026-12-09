# Evidence for chunk P8_S4_g (unit P8.S4.R31)

Unit: P8.S4.R31, proposition, "Pointwise bounds for matrix coefficients of gapped discrete series and for Capelli
eigenfunctions; uniform Bessel bounds". Tag [Origin R | Mode reduce | Evidence INF | Ready B]. Printed with \Origin{R}
as instructed, but see "Origin" below: the printed proof follows the formalization; no reduction to a published
theorem covers the explicit statements.

Output: `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_g.tex` (label `res:P8.S4.R31`; remarks
`rem:P8.S4.R31.read`, `rem:P8.S4.R31.lit`, `rem:P8.S4.R31.ledger`; equations `eq:P8.S4.R31.Bp`, `eq:P8.S4.R31.TBoth`,
`eq:P8.S4.R31.minors`).

## Structure of the printed result

Six parts, one per group of Lean roots:
- (A) Xi-majorant: `ReciprocityTheory.ChartRestriction.DS.Xi.xiExists : Formalism.FourierDecayAlt.B.XiExists`
  (= `GlobalTheory.HCXi.BesselXiIntegrable`).
- (B) rank-one multiplicity one: `ReciprocityTheory.ChartRestriction.DS.Mult1.thmM : ThmM`.
- (C) coefficients of gapped discrete series: `GlobalTheory.discreteSeriesCoef_pointwiseBound : BpJoin.ThmBpDS`
  and its conditional form `GlobalTheory.BpDiscreteSeriesTwoInputs.pointwise_bound_discreteSeries`
  (BesselXiIntegrable -> ThmPActualCpt -> ThmBpDS).
- (D) Capelli eigenfunctions: `GlobalTheory.BpEigen.pointwise_bound_eigenfunction` (conditional on
  BesselXiIntegrable and ThmPActualCpt; both discharged: `GlobalTheory.besselXiIntegrable_holds` := xiExists,
  `GlobalTheory.actualClasses_compactSupport` := `Formalism.FourierDecayAlt.P.CutSE.actual_compact_theorem`, the root
  of P8.S4.R21).
- (E) domination of top densities: `GlobalTheory.T.topDensity_cutoff_dominated_of_HC_xi`
  (BesselXiIntegrable -> `Formalism.FourierDecayAlt.P.CutBP.NFTopDomAll`).
- (F) uniform Bessel bounds: `CompanionTheory.WaveGrid.wave_bessel_period_threshold` (F1) and
  `CompanionTheory.WaveGrid.uniform_bessel_rank_three_of_inputs` (F2), both conditional on `WEnd.In91`, (F2) also on
  `OneBesselTor` for all point data.

The first Lean root (`pointwise_bound_discreteSeries`) is the conditional statement of (C); confirmed at statement
level. Remark rem:P8.S4.R31.read (a) explains the conditional/unconditional forms.

## Lean declarations read

PROOF-READ (proof body read and the printed text follows it):
- `GlobalTheory.BpDiscreteSeriesTwoInputs.pointwise_bound_discreteSeries` (whole body: the main line of "(C) from (D)").
- `GlobalTheory.discreteSeriesCoef_pointwiseBound` (one line).
- `GlobalTheory.BpEigen.pointwise_bound_eigenfunction` (case split, uses NFTopDomAll).
- `GlobalTheory.capelliEigenfunction_pointwiseBound_of_differentTypes.thmBp_eigen_different_types` (assembly level).
- `GlobalTheory.T.topDensity_cutoff_dominated_of_HC_xi`, `GlobalTheory.HatNF.topDensity_cut_dominated_all` (assembly).
- `ReciprocityTheory.ChartRestriction.DS.Xi.xiExists`, `xiExists_of_in`, `xiExists_of_induction_steps`, `xiExists_of`,
  `aAll_of`, `bAll_of`, `bStepBase_of`, `aStepBase_of` (body read), `bStepSucc_of` (first 70 lines), `aStepSucc_of`.
- `ReciprocityTheory.ChartRestriction.DS.Xi.tBothH` (body read: tLeftH + fsE_right + right invariance).
- `ReciprocityTheory.ChartRestriction.DS.Xi.CB.coefStepC` (first 40 lines: DET at H x^{-1} g y H, conjugation by H, TBoth).
- `ReciprocityTheory.ChartRestriction.DS.Xi.xiIntH`, `XI.side` (first 30 lines: bound K on H_z, C = prod (K^{l+1})^{s_l},
  conjugation invariance of mu_N).
- `ReciprocityTheory.ChartRestriction.DS.Mult1.thmM`, `thmM_of_xi`, `theoremM_of` (whole body),
  `TopH.multOne_of_minors` (first 40 lines; printed Step 4 of (B) follows it; the degenerate case is my own short
  argument from the minors and hermitian symmetry), `TopH.minors_DD` (first 40 lines, structure only).
- `CompanionTheory.WaveGrid.wave_bessel_period_threshold`, `uniform_bessel_rank_three_of_inputs`,
  `weighted_bound_rotated_uniform_of_cubic_threshold`, `uniqueness_global`, `thrS_lt`, `thrS_le` (whole file).
- `CompanionTheory.WaveGrid.WEnd.wBp_of` (whole body, 200 lines: structure only; numerics not checked line by line).
- `GlobalTheory.CoefRegG.eigDec_of_isKFinCoefT` (assembly).
- `Formalism.FourierDecayAlt.P.regularity_at_place` (one line, := `TBBx4.regularity_at_place_of_expansion`) and the
  lemmas `ew_nonneg`, `ew_zero_of`, `V_zero`, `pt_bound` of the same file (confirm E = n * ||V||_HS^2 at top level and
  the triangle/Cauchy-Schwarz argument printed).

STATEMENT-READ (definitions and statements unfolded):
- `BpJoin.ThmBpDS`, `TBB.ThmBpAt`, `TBB.RegularityBoundBigCell`, `TBB.Gp`, `TBB.Ew`, `TBB.NP`, `TBB.jN2`, `TBB.TTp`,
  `TBB.Tq`, `TBB.nPt`, `TBB.bigPt`, `TBB.AdmW`, `TBB.bigCellDetWeightedEnergyIntegral` (file StatementTBB.lean).
- `M.Par`, `KB.Pl` (fields), `KB.Pl.RR`, `KB.Pl.V`, `KB.InDDplus2`, `C.LPt`, `C.Letter`, `C.nAux`, `D.IsLocPt`,
  `D.ptSize`, `D.ptEntry`, `D.ptMatN`, `D.ptG`, `D.ptGG`, `D.cutF`, `GlobalTheory.HatNF.mulG`.
- `Formalism.MainNotions.S.ThB.StdHyp`, `AllGaps`, `l1`, `ShapeS`, `IsCloud`, `HasSeparatingGap`, `HasCut`, `IsCutS`,
  `InterlaceS`; `Formalism.QuantumDeterminants.IsHCParam`, `GapAtLeast`; `PI.BesselPeriodGGP.eps48`;
  `BranchingSupport.Rep`, `Rep.IsDS`, `PI.UpqRep.IsDSHpk`, `PI.UpqRep.IsKFinHpk`, `PI.CapelliEig.IsKFinCoefT`,
  `IsKFinCoefH`.
- `BpJoin.StdNum`, `GridNum`, `Cases`, `EigDec`; `Formalism.FourierDecayAlt.Q.CV`, `capL`, `uC` (Capelli operator, only
  its shape).
- `Formalism.FourierDecayAlt.B.XiExists`, `RealPlaceData`, `AB`, `CoefBound`, `XiInt`, `gN`, `lam`, `IsHaarOn`,
  `Formalism.QuantumDeterminants.{UH, Hpk, inWb, Tz, Nset, UWset, ell, psi, cStd, Zhat, Dmin, Gf, IsCRepOn}`,
  `StatementRP.IsSection`.
- `ReciprocityTheory.ChartRestriction.DS.Xi.{phiV, phiV', Ga, Del, Dl, s0, SAdm, xiR, xiN, FsE, fsR, JInt, IInt, AAt,
  BAt, IW, TLeft, TBoth, DET, CoefStep, XiIntStep, AStepBase, AStepSucc, BStepBase, BStepSucc}`;
  `Formalism.FourierDecayAlt.B2.GNIntSharp`.
- `ReciprocityTheory.ChartRestriction.DS.Mult1.{ThmM, SigData, IsDiag, SqIntG, IsFdegG, VflA, Vfl, mc, beInt, beOp,
  rk1, IsSMapOn, IsMultOneMap, psiD, aM, AG, AS, StPairs, StBeConv, StBeEquiv, StBeHerm, StRepro, StDichoG, StInvGroup,
  StInvChar, StReps, StSymBeta, StBetaInf, StMixed}`, `TopH.MinorsOn`;
  `Formalism.MainNotions.S.{IsURepOn, IsIrredOn}`.
- `Formalism.FourierDecayAlt.P.CutBP.{NFTopDomAll, NFHyp, NFTopDom, topD}`, `C6.IsCut0`.
- `Formalism.FourierDecayAlt.ThreeDimData.{GapOK, aOf}`.
- `CompanionTheory.WaveGrid.WEnd.{In91, WBp, gapY}`, `CompanionTheory.WaveGrid.HypType`, `MomL.mnr`,
  `CompanionTheory.LimBd.Main.{ZuckT, ZuckDualT}`, `PI.ZuckTensor.TensorDS`, `ReciprocityTheory.ChartRestriction.DS.G2.thrS`,
  `Formalism.MainNotions.FrameBoundFromBesselTorus.OneBesselTor`,
  `Formalism.MainNotions.RotatedPoints.{WeightedBoundRotatedUniform, theoremBRotated}`.
- `Formalism.FourierDecayAlt.P5.ThmPActualCpt` (statement of P8.S4.R21; only its role used).
- Signatures of the lemmas named in the main lines: `GlobalTheory.T.pointwiseBound_capelli_eigenfunction`,
  `GlobalTheory.T.capelliEigenfunction_pointwiseBound_of_differentTypes`, `GlobalTheory.T.capelli_eigenfunction_bound_three_places`,
  `GlobalTheory.T.discreteSeries_KFinite_coeff_capelli_eigen_decay`, `GlobalTheory.T.discreteSeries_coefficient_expansion_bound_ball'`,
  `GlobalTheory.BpStdNum.num_of_stdHyp`, `GlobalTheory.StdGrid.std_grid`, `GlobalTheory.margin_arith_closing`,
  `GlobalTheory.NumFam.num_fam`, `GlobalTheory.hcParam_sub_integral`, `GlobalTheory.capelliParam_mem_int_add_half`,
  `ReciprocityTheory.ChartRestriction.DS.Xi.iwB`.

Census read: sweep_S06 D1.b (lines 250-272, 1006, 1083-1092); sweep_S18 items 8, 9 (lines 78-89), B4 (lines 279-286),
threshold note (line 348).

## Disagreements between sketch and Lean (Lean followed)

1. The sketch speaks of bounds "by Harish-Chandra's Xi-function". The Lean majorant is not Harish-Chandra's Xi_G but the
   power function Xi_s = prod_l Delta_l^{-s_l} (Delta_l = norm of x phi_0 ^ ... ^ x phi_l, phi_a = f_a, phi_r = (e_r +
   e_{r+k})/sqrt 2) with s just below s^0 = (2,...,2,k). The pointwise bound (C) is not a bound by Xi at all: it is a
   bound of the energy E_varpi(F)(gamma) at local points gamma of a model place datum by b^{C4(2r+2)^4} G_varpi(gamma)^{-(2p0+n0)}
   j_varpi(F).
2. "Existence of the Xi-majorant on the Bessel subgroup": the Lean statement (A) has two parts: a convolution bound for
   functions decaying like ||g||^{-A}, A >= 2(k+r)(r+1)+1, and integrability over H_z x N_r against (1+|lambda_z|)^{-2}.
3. "Multiplicity one of Bessel functionals under the gap": thmM has no gap hypothesis; it assumes square-integrability
   and decay of the coefficient of w at rate a >= 4N^3, and concludes the rank-one form B(u,u') = l(u) (x) l(u')^* on the
   space V of vectors whose coefficient against w decays at rate a.
4. "Uniform bound for Bessel periods of rank three above a threshold": the Lean roots are conditional statements
   (In91, OneBesselTor); "rank three" appears only in the declaration name; the threshold is thrS <= 43 n^3 (cubic).
5. Gap thresholds are not harmonised (listed in rem:P8.S4.R31.read (b)), as the note of the unit warned.

## Results used that are not in the unit's deps

- P8.S4.R12 (the Capelli operator C(y), used in (D)); P8.S4.R21 (Theorem P, discharging ThmPActualCpt);
  P8.S4.R27 (model place datum, radial kernel, admissible words, operator-degree condition); A.6.7 (Schur
  orthogonality; Capelli's identity). All are earlier in file order or in Appendix A.
- P8.S5.R14 is referenced for the STATEMENT of the conclusion of (F2) ("Theorem B rotated"), which is a later unit:
  this is a forward reference to a definition, not the use of a result; the editors may prefer to move the
  definition of the uniform weighted bound before this unit.
- Classical, quoted by name: the integral formula for the Cartan decomposition (Helgason, Groups and Geometric
  Analysis, Ch. I, Thm 5.8, ref to verify) for the finiteness of int_G ||g||^{-A} for A >= A_B (my computation:
  2 rho(H) <= 2pq |H|_inf for U(p,q), p = r+k, q = r+1; ||a|| >= e^{|H|_inf}/sqrt 2). The formalization has this as the
  structural fact `Formalism.FourierDecayAlt.B2.GNIntSharp` (proved inside `heisenbergHaarFacts_hold`, not read).
  Witt's theorem and Gram-Schmidt for the isotropic-frame decomposition IW.
- Deps not used in the text: P5.S2.R11, P6.S6.R43e, P7.S1.R01, P8.S4.R30, A.8.5 (the first, P7.S1.R01 and A.8.5 are
  probably reached only inside the unreconstructed sub-proofs, e.g. Pieri rules; INFERRED).

## Statement pass (performed although the unit is Ready B)

- (A), (B): fully unfolded to standard notions (the Bessel setting of P6.S6.R43d, Haar measures, unitary
  representations). The real place datum's section `IsSection` and cutoff chi do not enter the conclusions.
  Conventions converted: Mathlib inner products (conjugate-linear in the first slot) to the paper's (linear in the
  first slot); `mc X u v g = <sigma(g)u, v>`; `rk1 a b = (eta -> <eta, b> a)`; psiD = psi_c with c = -2i, i.e.
  psi_z(n) = exp(i lambda_z(n)), lambda_z = 2 Im ell_z.
- (C), (D): numerical predicates fully unfolded (StdHyp, StdNum/GridNum, Cases, EigDec, AllGaps, GapAtLeast, ShapeS,
  HasSeparatingGap, HasCut, InterlaceS); local points, gauge, top-level energy (E = n_P * ||V||_HS^2, confirmed by
  `TBBx2.Tri.Ew_top` as used in `ew_nonneg`), j_varpi, the weight n_P (from `C.nAux`). NOT unfolded: the model place
  datum `KB.Pl` beyond its list of fields, the radial kernel `D.RRplace` / radial value `D.vecV`, the dimension
  `Mlev`; these are taken from P8.S4.R27 (itself Ready D).
- (E): NFHyp and NFTopDom unfolded; `KB.InDDplus2` described by content (differential operators of order <= C_b|w|N,
  coefficient degree <= C_b(r+1)o), `CutWord` not unfolded.
- (F): WBp unfolded (gapY, HypType, mnr read; `C7.LamInterlaces` assumed to be the interlacing of InterlaceS, not
  checked); In91, OneBesselTor, TensorDSd, theoremBRotated/BData/BSumR/jSqG recorded by content only (ledger (L9)).
- Lean totality conventions: ENNReal.ofReal on the energy is harmless since E >= 0 (`ew_nonneg`); F_s may take the value
  +infinity where D'_l vanishes (stated as [0, infinity]-valued).
- Notation: the archive's r (number of hyperbolic pairs) is r_S as in P6.S6.R43d; b, T, A, n0, p0, a (decay rate) are
  printed as sans-serif b, T, A and N_0, P_0, alpha_sigma (fixed letters of C.1); varpi for the place datum; epsilon^natural
  for `eps48`; K_G = G cap U(N).

## Origin

The unit is tagged Origin R / mode reduce. No published theorem covers (A) (the weight in (A2) decays in one direction
only), (C)-(F) (explicit dependence on the gap, gauge powers, b^{C(2r+2)^4}); (B) would follow from Jiang-Sun-Zhu
multiplicity one only if the functionals u -> B(u,u')eta were known to be continuous on smooth vectors, which V (a decay
class) does not give. The printed proof therefore follows the formalization (main line with ledger entries). The
editors may wish to change the origin mark to F (with ledger) or to split the unit.

Steps printed in full (my reconstruction, following Lean): Step 1(a) (DET with constant 1, Hadamard); Step 1(b)
(TBoth from IW); Step 2 of (A) (coefStepC); Step 4 of (A) (XI.side); Step 1 of (B) (decay of pairs via Schur
orthogonality and the norm trick ||gx||^{-a} <= (||g||/||x||)^{a-beta}: same exponent a - N^2 - 1 as `StPairs`; this
is my reconstruction of StPairs, whose proof `stPairs` (dom 2, through `UnitaryGroupStructuralFacts`) was not read);
Step 4 of (B) (multOne_of_minors); the numerical layer of (C); the regularity argument (pt_bound).

## DELEGATED TO THE FORMALIZATION (pointers of kind (c))

1. `ReciprocityTheory.ChartRestriction.DS.Xi.det_of` - STATEMENT-READ (DET) - Hadamard bound of minors; argument given in one sentence.
2. `ReciprocityTheory.ChartRestriction.DS.Xi.iwB` - STATEMENT-READ (IW) - Witt + Gram-Schmidt for isotropic frames.
3. `ReciprocityTheory.ChartRestriction.DS.Xi.tBothH` - PROOF-READ - invariance computation (argument printed).
4. `ReciprocityTheory.ChartRestriction.DS.Xi.CB.coefStepC` - PROOF-READ (first part) - assembly of DET and TBoth (printed).
5. `ReciprocityTheory.ChartRestriction.DS.Xi.XI.side` - PROOF-READ (first part) - compactness of H_z, change of variables.
6. `ReciprocityTheory.ChartRestriction.DS.Xi.xiExists_of` - PROOF-READ - assembly.
7. `ReciprocityTheory.ChartRestriction.DS.Mult1.stBeConv` - STATEMENT-READ - integrability of a power of the norm on a unipotent group.
8. `ReciprocityTheory.ChartRestriction.DS.Mult1.stBeEquiv` - STATEMENT-READ - change of variables.
9. `ReciprocityTheory.ChartRestriction.DS.Mult1.stBeHerm` - STATEMENT-READ (dom 23) - change of variables (inversion).
10. `GlobalTheory.hcParam_sub_integral` - STATEMENT-READ (dom 1) - difference of two HC parameters is integral.
11. `GlobalTheory.capelliParam_mem_int_add_half` - STATEMENT-READ (dom 1) - half-integrality of types.
12. `GlobalTheory.StdGrid.std_grid` - STATEMENT-READ (dom 5) - numerical implications of StdHyp.
13. `GlobalTheory.BpStdNum.num_of_stdHyp` - STATEMENT-READ (dom 8) - numerical choice of bv, ga, h.
14. `GlobalTheory.NumFam.num_fam` - STATEMENT-READ (dom 4) - numerical family property of lambda + nu.
15. `GlobalTheory.margin_arith_closing` - STATEMENT-READ (dom 1) - arithmetic margins for Cg large.
16. `Formalism.FourierDecayAlt.P.regularity_at_place` - PROOF-READ (via `pt_bound`) - triangle and Cauchy-Schwarz, integration.
17. `CompanionTheory.WaveGrid.thrS_lt` - PROOF-READ - elementary inequality 16n^2+16n+1 < 43n^2.

## Ledger entries (real arguments not reconstructed; Lean entry points)

- (L1) Finiteness of J(A,s) = int_G ||g||^{-A} F_s: `ReciprocityTheory.ChartRestriction.DS.Xi.aStepBase_of` (104),
  `aStepSucc_of` -> `StepA.aStep_fin` (259), `FormulaFAux.formulaF_all` (76).
- (L2) Finiteness of I_z(s,delta) = int_{N_r} Xi_s (1+|lambda_z|)^{-delta}: `ReciprocityTheory.ChartRestriction.DS.Xi.bStepSucc_of`
  (148), `oscillatoryBound'` (84), `quadraticSublevelDecay'`, Heisenberg inputs `heisenbergHaarFacts_hold`.
- (L3) Positivity of the Bessel operator: `ReciprocityTheory.ChartRestriction.DS.Mult1.stBePos` (97).
- (L4) Vanishing of the 2x2 minors (Gelfand-Kazhdan): `ReciprocityTheory.ChartRestriction.DS.Mult1.TopH.minors_DD`,
  `stSym`, `stSymBeta`, `stReps`, `stTransM`, `stDichoG`, `stDichoW`, `stMixed`, `stBetaInf`, `TopH.minorsOn_of_DD`,
  `stRepro`; whole: `theoremM_of` (162).
- (L5) Decay of all derivatives of K-finite DS coefficients at rate a(h)-1: `Gp91.GlobalTheory.T.smooth_and_inCC_of_isCoef_of_gap`
  (21) inside `GlobalTheory.CoefRegG.eigDec_of_isKFinCoefT`; comparison with A.6.8 not made.
- (L6) Big-cell derivative expansion: `GlobalTheory.T.discreteSeries_coefficient_expansion_bound_ball'`.
- (L7) Three-places bound and its inputs: `GlobalTheory.T.capelli_eigenfunction_bound_three_places` (351),
  `GlobalTheory.WithRightAction.exists_place_other_right_type`, `GlobalTheory.WigSh.amapsShExists`,
  `GlobalTheory.T.grids_at_place_longCut_normaliserPositive`, `GlobalTheory.T.capelliEigenfunction_pointwiseBound_of_equalTypes`.
- (L8) Domination of top densities: `GlobalTheory.HatNF.top_density_dominated` (373).
- (L9) (F): `CompanionTheory.WaveGrid.WEnd.wBp_of`, `asymptotic_different_types`, `asymptotic_equal_types`,
  `CompanionTheory.Zuck.zuckT_thrS`, `zuckDualT_thrS`, `CompanionTheory.WaveGrid.uniqueness_global`,
  `CompanionTheory.WaveGrid.WGlue.weighted_uniform_rotated_of_expansion_alt_alt` (128); statement pass of In91,
  OneBesselTor, TensorDSd incomplete.

## Build

`python build_section.py P8_S4_g.tex --name P8_S4_g`: OK, pages = 10, undefined control sequences 0, undefined
references 20 (other sections), multiply defined labels 0, one overfull box (51pt, a long Lean name in a pointer).

## DELEGATED TO THE FORMALIZATION (added by the referee's repair)

18. `CompanionTheory.WaveGrid.WEnd.num_of` - STATEMENT-READ (17 lines) - the numerical condition Num from the hypotheses of WB (inequalities only).
19. `GlobalTheory.HatNF.ld_cut_pow` - STATEMENT-READ (18 lines) - Euler derivatives of chi(y/eps) y^{P0} are O(y^{P0}) uniformly in eps (Leibniz; chi' supported in [delta,1]).
20. `GlobalTheory.HatNF.dom_real_bound` - PROOF-READ - elementary algebra combining (E1)-(E3) (Cauchy-Schwarz in a finite sum, G^m <= 1 + G^{2P0}).
21. `Formalism.FourierDecayAlt.P.CutMP.class_lower_decay_holds` - STATEMENT-READ (`JDCCLower`) - a differential operator with polynomial coefficients of degree <= d maps smooth C(A,m) (all m) into C(A-d,m) (Leibniz, |P(g)| <= C ||g||^d).

## Lean declarations read by the referee (for the repair)

PROOF-READ: `GlobalTheory.capelliEigenfunction_pointwiseBound_of_differentTypes.thmBp_eigen_different_types` (whole),
`GlobalTheory.capelliEigenfunction_pointwiseBound_of_equalTypes.thmBp_eig_eq` (whole), `GlobalTheory.HatNF.topDensity_cut_dominated_all`,
`GlobalTheory.HatNF.top_density_dominated` (whole, with `dom_real_bound`, `dom_thr`), `CompanionTheory.WaveGrid.WEnd.wBp_of` (whole),
`CompanionTheory.WaveGrid.weighted_bound_rotated_uniform_of_cubic_threshold`, `CompanionTheory.WaveGrid.WEnd.wave_inputs_of_hypotheses_global`,
`ReciprocityTheory.ChartRestriction.DS.Mult1.TopH.minorsOn_of_DD`, `ReciprocityTheory.ChartRestriction.DS.Xi.xiIntH`.
STATEMENT-READ: `GlobalTheory.T.capelli_eigenfunction_bound_three_places`, `GlobalTheory.WithRightAction.exists_place_other_right_type`,
`GlobalTheory.T.grids_at_place_longCut_normaliserPositive`, `Formalism.FourierDecayAlt.P.CutBPEq.PolyOp`, `CutBP2.shP`,
`GlobalTheory.T.wordBound_smooth_decaying_coefficients`, `GlobalTheory.HatNF.WordBound`, `CutPow`, `mulG`, `LE.ld`,
`GlobalTheory.TopDensityBound.top_density_le`, `GlobalTheory.T.integrable_emptyWordDensity_decayingCoefficients`, `CutMP.JDCCLower`, `CutMP.PolyOp`,
`CompanionTheory.WaveGrid.EndDiffW`, `CompanionTheory.WaveGrid.WAt.weighted`, `CompanionTheory.LimBd.Main.Wsp`, `WEnd.In91`,
`BranchingSupport.Num`, `IsFam`, `IsCoef`, `Rep.TK`, `Rep.KFin`, `CompanionTheory.WaveGrid.BallW.CoefOf`, `MomL.momL`, `MomL.mnr`,
`C7.LamInterlaces`, `HypType`, `CutBP.KFinDSCoef`, `ThreeDimData.GapOK/aOf/AG/AS/Mexp`, `ReciprocityTheory.ChartRestriction.DS.S7.q0`, `DS.pOf`, `DS.qOf`,
`C.Mlev`, `TBB.normC`, `Q.IsPlace`, `M.Par.OK`, `QuantumDeterminants.IsSection`, `Mult1.TopH.Mn`, `Mult1.TopH.MinorsOn`, `Mult1.AG/AS/nR/aM`.
INFERRED (marked so in the text only by not asserting more): in `thmBp_eig_eq` the shifted data have l_0 = l+1 (for u'_{l+1}+N_0) and l_0 = l
(for u'_l - N_0), read from the rewriting `rw [a1]`/`rw [b1]` against `GridNum ... (l+1)` / `GridNum ... l`; the field names a1, b1 of
`WigSh.ShiftExists` were not unfolded.
Not in the text (for the editors): `WEnd.In91` is derived in the formalization from `BranchingSupport.HypsG`
(`wave_inputs_of_hypotheses_global`), and `OneBesselTor D Cgf` is proved for every point datum with the constant of
`Formalism.MainStatements.RankOne.one_bessel_torus_bound` (`weighted_bound_rotated_uniform_of_hypsG`); not traced further.

## REVIEW RESPONSES

- F1 (major, (D) cases inverted): fixed. The (D) paragraph is rewritten from `thmBp_eigen_different_types` (one re-equipped datum
  varpi_l with l_0 = l, Wigner maps of degree 0) and `thmBp_eig_eq` (two shifted data varpi^+-, l_0 = l+1 / l, degree d = N_0(r+1)).
- F2 (major, main lines of (D), (E), (F) absent): fixed for the top-level assemblies: (D) states the three-places bound and how both
  cases meet its hypotheses; (E) is written as (E1)-(E5) from `top_density_dominated`; (F1) as (W1)-(W6) from `wBp_of`. The
  sub-results (three-places bound, top-density bound, word bound, integrability of empty-word densities, end bounds, Zuckerman
  weighting) remain in the Ledger (L7)-(L9) with their Lean entry points.
- F3 (major, u = u' as sequences): fixed. Parameters now carry sequences (u_i)_{i in N} as in R27.D2(b); in WB the equal-type case
  reads "u = u' (as sequences)"; in (C), (D) the equalities are restricted to 1 <= i <= k as in Lean.
- F4 (major, (F) imprecise): partly fixed. Num(lambda,u;b,v,varsigma,h,q_0), the big-cell derivative expansion and the inputs (I1),
  (I2)(a),(b) are now stated precisely (`In91` unfolded). NOT repaired: the one-Bessel-torus identity and the uniform weighted bound
  ("Theorem B rotated") remain by reference (the latter to the later unit P8.S5.R14); Remark (a) now says so explicitly.
- F5 (major, theta_0 undefined, n >= 1): fixed (q_0(epsilon) = min of the two signature counts; n >= 1 added).
- F6 (major, weight): fixed (n_P is the positive part of the product; positivity where G > 0 is proved in one line).
- F7 (minor, terminology): fixed ("top place datum" of R27.D7(a); operator-degree condition = class D^+ of R27.D7(b); cut words and
  admissible words defined; M_j = k+1+2(r_S+1-j); types of R27.D2(c); real place datum and C(A,m) referred to R27.D1(c),(g), C(A,m)
  with a uniform constant).
- F8 (minor, interlacing in (F)): fixed (stated explicitly, with strict monotonicity).
- F9 (minor, conventions): fixed (( , ) and Hilbert inner products stated).
- F10 (minor, Schur citation): fixed (A.6.1).
- F11 (minor, notation clash): fixed (vectors of H renamed v, v', v_i; Schur vectors w_i; vectors of W_p in the minors eta_i; the
  Num gap parameter is varsigma, to avoid the local points gamma; the Euler operator is written y d/dy; 2r_S+2 is sans-serif m in (F1)).
- F12 (minor, conjugate): fixed (det(tau_{<=l})).
- F13 (minor, (A) gaps): fixed (admissible s defined in the statement; reason for the conjugation invariance of mu_N; "for every Haar
  measure mu_N").
- F14 (minor, (B) Step 4): fixed (the eta_i of the first substitution given).
- F15 (minor, (C) measurability): fixed (the expansion includes the measurability; both sides vanish off local points with G > 0).
- F16 (minor, section mu(zeta)): fixed (<z_b, mu(zeta) z'_b>_H = zeta, unitary for the form on W_b, smooth).
- F17 (minor, unsupported "level 0" sentence): fixed (replaced by "the domination (E) is a further input of its proof").
- F18 (minor, overfull box): fixed (breaks allowed in `\LeanRef` arguments; two displays split).
- Build after repair: `build_section.py P8_S4_g.tex --name P8_S4_g`: OK, 14 pages, 0 undefined control sequences, 0 multiply
  defined labels, 28 undefined references (all to other chunks or Appendix A: R27.D1/D2/D3/D7, R12, R21, R27, R43d, A.6.x, P8.S5.R14),
  0 overfull boxes > 10pt.

## CLOSURE (closing editor, job P8_S4_g)

The single Ledger remark `rem:P8.S4.R31.ledger` had nine items (L1)-(L9) (drafting numbering); (L9) is split below into
six sub-items. Result: one Ledger remark remains, renumbered (L1)-(L5): drafting (L1), (L2), (L7), (L8) still open, plus
the unfolding identity (new (L5)), an input of the new Lemma L2 whose proof is recorded with `res:P8.S4.R27.L12`.
Build: `build_section.py ... --name P8_S4_g_close`: OK, 22 pages (was 14), 0 undefined control sequences, 0 multiply
defined labels, 0 overfull boxes > 10pt; 53 undefined references, all to labels of other files present in
`label_index.tsv`.

Per item (kind; Lean read; action):
- (L1) finiteness of J(A,s): kind (5) STILL OPEN (new (L1)). Read: `Xi.aStepBase_of` (PROOF-READ), `Xi.aStepSucc_of`
  (PROOF-READ), `Xi.StepA.aStep_fin` (PROOF-READ, structure), `StepA.inner_c_le`, `StepA.eInt_bound`, `StepA.cInt_fin`,
  `StepA.th_fin`, `StepA.FsE_oneStep`, `CHCond`, `FormulaF`, `StepA.{mw,EInt,Psi,Dx,Yx,Qf,phi2}`, `hcoord`, `de`,
  `ptw`, `avg_key` (STATEMENT-READ). The one-step decomposition and the Heisenberg tail theory (`TailInt`: `Xp`, `de`,
  `CHCond`) were not reconstructed; the Ledger entry names the chain (base case; one-step integration with Jacobian
  |c|^{2(2r_S+k-1)}; fibre bound; Heisenberg integral) with sizes.
- (L2) finiteness of I_z(s,delta): kind (5) STILL OPEN (new (L2)); entry points as before, with full names.
- (L3) positivity of the Bessel operator: kind (4), WRITTEN as Lemma `res:P8.S4.R31.L1` (added). PROOF-READ:
  `Mult1.stBePos`, `bePos_identity`, `bePos_inner_eq`, `bePos_coef`, `BesselPositivity.phi_eq`, `.fold` (whole),
  `.fold_sq`, `.intPhi`, `.fubini1`, `stSInt` (reduces to `bc_lintegral_S_pow_AB`, not read). STATEMENT-READ: `StBePos`,
  `BesselPositivity.{Bv,bet,rho,Den,Aq,phi,Kf,PiO,sP,Hyp,Coef}`. The printed proof follows the Lean: Schur
  orthogonality, Fubini, the folding identity with the weight rho/Den, the square identity. The estimate
  ||g||^{-b}||gs||^{-b} <= ||g||^{-b/2}||s||^{-b/2} (integrability, as in `intPhi`) is printed.
- (L4) the 2x2 minors: kind (4), WRITTEN as Lemma `res:P8.S4.R31.L2` (added), a structured proof in 8 steps following
  `theoremM_of` -> `TopH.minors_DD`, `TopH.minorsOn_of_DD`. PROOF-READ: `theoremM_of`, `TopH.minors_DD`, `TopH.gi_of`,
  `TopH.pq_of`, `TopH.sep_minors`, `TopH.minorsOn_of_DD`, `TopH.ext1`, `TopH.vanish_core`, `TopH.lemB_of`, `stCut4`,
  `stSymBeta`, `stDichoG` (structure: `schurDichotomy` applied to theta), `stSym` and the trace argument of namespace
  `SymE` (UuInv.lean lines 100-145). STATEMENT-READ: `StSym`, `StSymBeta`, `StBetaInf`, `StDichoG`, `StDichoW`,
  `StMixed`, `StReps`, `StTransM`, `StInvGroup`, `StInvChar`, `StInvCC`, `StFrame`, `StCut0`, `StCut1`, `StCut2`,
  `StCut3`, `StCut4`, `TopH.beta_val`, `TopH.beta_zero`, `DDinf`, `TopH.Mn`, `TopH.MinorsOn`, `th`, `gbar`,
  `IsZFrame`, `g0`, `mud`, `UUset`, `B.{beta,betaInf,betaInfTau,JF,gq,Qset,xiTau,Ph,rho,sgs,hsInner,normSq}`,
  `QuantumDeterminants.besselJ`, `B2.{LemmaBAny,LemmaBFromXi,LemmaBFromXiFromParts}`, `UnitaryGroupStructuralFacts`,
  `AG`, `aM`, `nR`. Conventions converted (Mathlib inner products conjugate-linear in the first slot, the paper's
  linear in the first): `mc X u v g = <sigma(g)u,v>`; `hsInner A B = <A,B>_HS`; hC1 `<<y, sigma(theta g) x>> =
  <<C x, sigma g (C y)>>` becomes <sigma(theta g)x,y> = <sigma(g)Cy,Cx>; `ka A B = <B(u_A,u_B)e_B,e_A>`, `al`, `ga`
  checked against the printed alpha, gamma. One input stays open: the unfolding identity beta_D = c_D times the
  regularised pairing (`TopH.lemB_of`, from `LemmaBAny`), part of the Bessel pairing lemma whose proof is recorded with
  `res:P8.S4.R27.L12`: new Ledger item (L5). The dichotomy for G cites the orthogonality of inequivalent
  square-integrable representations (Appendix A request).
- (L5) decay of derivatives of K-finite coefficients at rate a(h/2)-1: kind (1), WRITTEN ELSEWHERE: cited
  `res:P8.S5.R14.L7`(a),(b) with the threshold theta_0 of `res:P8.S5.R14.L4`(c); the numerical check
  theta_0(N,eps)+ceil(a(h/2)) < h/2 (h/2 >= 240N^3, N >= 3) and the stability of C(A,m), A >= 0, under two-sided
  translation are printed. Read: `Gp91.GlobalTheory.T.smooth_and_inCC_of_isCoef_of_gap` (STATEMENT-READ),
  `GlobalTheory.CoefRegG.eigDec_of_isKFinCoefT` (PROOF-READ). The formalization obtains the class through `HypsG`
  (decay in the infinite range); the paper uses the Zuckerman induction of `res:P8.S5.R14.L7` (the Lean route of
  `kDecay_of_zuckT`), which gives the statement used.
- (L6) big-cell derivative expansion: kind (1), WRITTEN ELSEWHERE: it is the input (I2)(a), which holds by
  `res:P8.S5.R14.L4`(a). PROOF-READ: `GlobalTheory.T.discreteSeries_coefficient_expansion_bound_ball'` and
  `GlobalTheory.discreteSeries_coefficient_expansion_bound_ball` (both reduce to
  `Gp91.WG.bigCellDerivativeExpansion_of_isDS_of_coefOf`), `CompanionTheory.WaveGrid.WEnd.wave_inputs_of_hypotheses_global`
  (its (I2)(a) half is the same lemma). STATEMENT-READ: `WEnd.In91`, `BallW.CoefOf`, `PI.CapelliEig.IsKFinCoefT`. The
  form required in (I2) is checked in the text for the two-sided translate F.
- (L7) three-places bound and its inputs: kind (5) STILL OPEN (new (L3)). Read: `GlobalTheory.EigenThreePlaces.main`
  (PROOF-READ: assembly of `jetBound_equalTypes_threePlaces_of_xiIntegrable` (61),
  `tendsto_levelZero_form_cutoff_pow_mul_of_domination` (111), `levelZeroEnergyBound_decayingCasimirEigenfunction`
  (88), `latticeSum_of_compactCoefficient_positivity` (81)), `GlobalTheory.T.capelli_eigenfunction_bound_three_places`
  (STATEMENT-READ).
- (L8) domination (E): kind (5) STILL OPEN (new (L4)). STATEMENT-READ: `TopDensityBound.top_density_le`,
  `T.wordBound_smooth_decaying_coefficients`, `T.integrable_emptyWordDensity_decayingCoefficients`,
  `T.basicOperators_polynomialLift_no_inversePower`, `TopVec.aestronglyMeasurable_tv`.
- (L9a) end bounds of (F1) (`EndDiffW`, `EndEqW`, from `asymptotic_different_types` = `thmBpAt_top` and
  `asymptotic_equal_types` = `thmBpAt_eqR_top`; PROOF-READ at that level): kind (4), WRITTEN by another argument: (W3) is
  now deduced from (D) of the same proposition, with (C,C_3,C_0) = (0, C/2+6, 2), P_0 = 2(r_S+1), c = C_g m^4/2,
  A_0 = e + C_c(r_S+1)^4(3(r_S+1)N^2+N^3); every hypothesis of (D) is verified in the text (SN from strict interlacing
  and half-integrality, Cs from the case hypothesis of WB, the class from `res:P8.S5.R14.L7`, the regularity from
  (I2)(a) as in (C)). The open content of (W3) is thereby that of (D), i.e. new (L3), (L4). This route is my own
  (INFERRED, checked hypothesis by hypothesis); the Lean does not take it.
- (L9b) uniqueness of discrete series: kind (2), cited `res:A.6.1`(b), pointer `CompanionTheory.WaveGrid.uniqueness_global`
  (PROOF-READ: `discrete_series_unique_large_gap` with the bound pOf*qOf*N <= N^3).
- (L9c) weighting (W4): kind (4), WRITTEN as Lemma `res:P8.S4.R31.L3` (added). PROOF-READ:
  `CompanionTheory.WaveGrid.WAt.weighted` (whole), `SpanBall.mul_mem_sumOn`, `SpanBall.card_ball`, `SpanBall.ball` and
  `steps` (ball = l^1-ball; steps contain 0), `WAt.V_dmin`, `WAt.V_sum` (first part), `LimBd.Main.wsp_orth` (first
  part), `WAt.normSq_le_sum` (first part). STATEMENT-READ: `MomL.mnr`, `MomL.momL`, `LimBd.Main.Wsp`,
  `LimBd.Main.KDecay`, `GlobalTheory.T.jN2_eq_normSq_base`, `B.normSq`. (W4) now cites the lemma and verifies its
  hypotheses.
- (L9d) Zuckerman tensor theorems above theta_0: kind (1), cited `res:P8.S5.R14.L4`(c).
- (L9e) the (F2) assembly (`WGlue.weighted_uniform_rotated_of_expansion_alt_alt`): kind (1): the uniform weighted bound is
  `res:P8.S5.R14`, whose proof in P8_S5_f is the same assembly and uses (F1) but not (F2); (F2) now follows from it.
  STATEMENT-READ: `uniform_bessel_rank_three_of_inputs`.
- (L9f) objects not unfolded (one-Bessel-torus identity, uniform weighted bound, dual tensor datum): kind (1).
  STATEMENT-READ `Formalism.MainNotions.FrameBoundFromBesselTorus.OneBesselTor`: for a point datum, every local Bessel
  datum with c = -2i kappa_0, 0 < kappa_N < infinity, eps = eps^natural, gaps >= C_gf gp(k,r_S), and every K-finite
  coefficient f, there are f_1 and C != 0 with the two identities (big cell, orbital integrals): exactly the conclusion
  of `res:P8.S5.R14.L6`(a) with 100 replaced by C_gf. The statement (F2) now defines the identity by this reference;
  the uniform weighted bound is the statement of `res:P8.S5.R14`; the dual tensor theorem is described in words in (F).

Other changes: (B) Step 2 cites Lemma L1, Step 3 cites Lemma L2 (a short sketch kept); the opening sentence of the
proof says that (W3) is deduced from (D); remark `rem:P8.S4.R31.read`(a) says that (I) is `res:P8.S5.R14.L4`(a) and the
one-Bessel-torus identity with constant 100 is `res:P8.S5.R14.L6`(a); remark `rem:P8.S4.R31.lit` cites Lemmas L1, L2
for (B) and `res:P8.S5.R14.L7` for the decay; citations made precise (Helgason, Chapter I, section 5, instead of an
unverified theorem number; Jiang-Sun-Zhu by title; the decay references by A.6.8).

## DELEGATED TO THE FORMALIZATION (closing pass)

22. `ReciprocityTheory.ChartRestriction.DS.Mult1.stSInt` - STATEMENT-READ (proof reduces to `bc_lintegral_S_pow_AB`) -
    integrability of ||s||^{-b} on S_z = N_r H_z for b >= A_B (Lebesgue measure on N_r, dim N_r < A_B).
23. `...Mult1.BesselPositivity.fold` - PROOF-READ - folding identity (Fubini and a measure-preserving substitution; printed).
24. `...Mult1.BesselPositivity.fold_sq` - PROOF-READ - the square identity (printed).
25. `...Mult1.TopH.dd_mem`, `...Mult1.stCut0`, `...Mult1.TopH.incc_dd` - STATEMENT-READ - test vectors lie in V, are
    G-stable, and their coefficients lie in C(A_1,5).
26. `...Mult1.stFrame`, `stInvGroup`, `stInvChar`, `stInvCC` - STATEMENT-READ - properties of the anti-involution theta.
27. `...Mult1.stReps`, `stTransM`, `SymA.big_cell_commute_frame_element` - STATEMENT-READ - theta-fixed representatives
    of the big cell up to H_z x H_z; theta on H_z is conjugation by an element commuting with them.
28. `...Mult1.stDichoG` (via `schurDichotomy`), `stDichoW`, `stMixed` - PROOF-READ (stDichoG), STATEMENT-READ (others) -
    Schur dichotomies for sigma and pi; decay of C v.
29. `...Mult1.stCut1`, `stCut2`, `TopH.beta_val`, `stCut3`, `TopH.beta_zero` - STATEMENT-READ - evaluation of the local
    pairing on coefficient functions (Schur orthogonality, Fubini; formula printed).
30. `...Mult1.stSymBeta`, `stSym` - PROOF-READ (structure) - theta-symmetry (substitution and trace argument printed).
31. `...Mult1.TopH.gi_of`, `TopH.pq_of`, `stCut4`, `TopH.sep_minors` - PROOF-READ - the algebra of Step 7 (printed).
32. `...Mult1.stRepro`, `TopH.vanish_core`, `TopH.ext1`, `TopH.minorsOn_of_DD` - PROOF-READ (the last three) -
    reproducing formula and extension to V (printed).
33. `CompanionTheory.WaveGrid.SpanBall.card_ball`, `SpanBall.mul_mem_sumOn`, `WAt.V_sum`, `WAt.V_dmin`,
    `CompanionTheory.LimBd.Main.wsp_orth`, `WAt.normSq_le_sum`, `GlobalTheory.T.jN2_eq_normSq_base` - PROOF-READ
    (card_ball, mul_mem_sumOn), STATEMENT-READ (others) - counting, iterated tensor decomposition, additivity and minor
    factor of radial values, orthogonality, energy norm.
34. `CompanionTheory.WaveGrid.uniqueness_global` - PROOF-READ - uniqueness of the discrete series with given parameter.
Pointers 25-32 sit inside the structured proof of Lemma L2; each is accompanied by the statement it proves and its
reason. The only step of Lemma L2 whose idea is not fully on the page is the unfolding identity (Ledger (L5)).


## CLOSURE (PASS 2)

Pass 2 read all 148 Lean declarations behind Pass 1 items (L1) and (L2), inspected the cones of (L3) and (L4), and resolved Pass 1 (L1) and (L2) in full while shrinking Pass 1 (L3) and (L4) substantially. One open Ledger remark `rem:P8.S4.R31.ledger` remains, narrowed from 5 items to 3 renumbered items (L1)--(L3).
Build: `build_section.py P8_S4_g.tex --name P8_S4_g_close`: OK, 30 pages (was 22 in Pass 1), 0 undefined control sequences, 0 multiply defined labels, 3 overfull boxes > 10pt (max 16pt), 60 undefined references (all to labels of other files listed in `label_index.tsv`).

Per Pass 1 Ledger item (kind; Lean read; action):
- Pass 1 (L1) finiteness of J(A,s): kind (4), WRITTEN as Lemma `res:P8.S4.R31.L4` (part (a): `ch_of`, `tailFin_of`) and Lemma `res:P8.S4.R31.L5` (`aAll_of`). PROOF-READ: `Xi.aAll_of`, `Xi.aStepBase_of`, `Xi.aStepSucc_of`, `Xi.StepA.aStep_fin`, `Xi.ch_of`, `Xi.tailFin_of`, `Xi.c1`, `Xi.J2.ch_base`, `Xi.J2.ch_step`, `Xi.J2.cond_step`, `Xi.Base0.bnd`, `Xi.Base0.outer_eq`, `Xi.Base0.haarIntegralConstant_lt_top`, `Xi.Base0.lint_Bset_lt_top`, `Xi.ptw`, `Xi.StepA.eInt_bound`, `Xi.StepA.inner_eq` (70 lines), `Xi.StepA.Qf_le`, `Xi.StepA.cInt_fin`, `Xi.StepA.th_fin`, `Xi.StepA.th_ident`, `Xi.StepA.weight_eq`, `Xi.FormulaFAux.formulaF_all` (del_formula, hcoord_mp). STATEMENT-READ: `Xi.Base0.fsE_avg`, `Xi.StepA.FsE_oneStep`, `Xi.StepA.heisenberg_rankOne_decomposition`, `Formalism.FourierDecayAlt.P.stabilizer_integration_formula`, `Formalism.FourierDecayAlt.P.rank_one_coordinates_formula`, `Xi.J2.tail_eq`, `Xi.J2.kc_lt_top`. Base case U(k,1) uses U_0-averaging and Helgason Ch. I, section 5; inductive step uses rank-one stabilizer integration, Heisenberg rank-one decomposition, fibre E(c',g) bound in direct and conjugated orderings, and coordinate integral CH_{1+r',k-1}.
- Pass 1 (L2) finiteness of I_z(s,delta): kind (4), WRITTEN as Lemma `res:P8.S4.R31.L4` (part (b): `oscillatoryBound'`) and Lemma `res:P8.S4.R31.L6` (`bAll_of`). PROOF-READ: `Xi.oscillatoryBound'`, `Xi.quadraticSublevelDecay'`, `Xi.planarKernelBound'`, `Xi.slowWeightBound'`, `Xi.OSAux.tail_bound`, `Xi.OSAux.lintegral_insertFiber_le`, `Xi.OSAux.beta_bound`, `Xi.bAll_of`, `Xi.bStepBase_of`, `Xi.bStepSucc_of`, `Xi.BL.cz_ne`, `Xi.BL.lev_data`, `Xi.BL.inner_bound`. STATEMENT-READ: `Formalism.FourierDecayAlt.P.unipotent_haar_recursion`. Statement rule note: `L4`, `L5`, `L6` statements match `CH`/`TailFin`/`OS`, `aAll_of`, `bAll_of` verbatim (`e_S(delta) > 0` for all `delta in (0, 1/2]`, `0 < s^0_l - s_l <= 1/10` in `L5`).
- Pass 1 (L3) three-places bound and case inputs in (D): partially resolved, narrowed to new `(L1)`. PROOF-READ: `GlobalTheory.EigenThreePlaces.main`, `GlobalTheory.JetConstSq.main`, `GlobalTheory.exists_grid_five_apart_on_cut`. STATEMENT-READ: `GlobalTheory.T.tendsto_levelZero_form_cutoff_pow_mul_of_domination`, `GlobalTheory.T.levelZero_cutoff_eq_bigCell_integral`, `GlobalTheory.T.bigCell_integral_topDensity_eq_levelZero`, `GlobalTheory.T.levelZeroEnergyBound_decayingCasimirEigenfunction`, `GlobalTheory.T.capelliEigenfunction_pow_smul_comp_polyFamily_eigenSum`, `GlobalTheory.levelZero_energy_le_of_eigen_sum`, `GlobalTheory.T.latticeSum_of_compactCoefficient_positivity`, `GlobalTheory.PointwiseBoundDecay.main`, `GlobalTheory.T.jetBound_equalTypes_threePlaces_of_xiIntegrable`, `GlobalTheory.JetBoundShifted.main`, `GlobalTheory.NormaliserCutBound.main`, `GlobalTheory.T.waveGrid_liftGrid_of_layout_normaliserBound`, `GlobalTheory.WigSh.amapsShExists`, `GlobalTheory.T.wignerShiftedPlacesExist_proof`. Proof now states the explicit chain (T1)-(T4), proves (T1) from (E) + dominated convergence and the exponent inequality of (T4) (`JetConstSq.main`), and delegates the grid existence on the cut (`exists_grid_five_apart_on_cut`, `NormaliserCutBound.main`, `waveGrid_liftGrid_of_layout_normaliserBound`). The core analytic steps of (T2)-(T4) and Wigner shift maps stay in new `(L1)`.
- Pass 1 (L4) domination (E): partially resolved, narrowed to new `(L2)`. PROOF-READ: `GlobalTheory.TopDensityBound.top_density_le`, `GlobalTheory.T.integrable_emptyWordDensity_decayingCoefficients`, `GlobalTheory.HatNF.EmptyWordL2.integrable_weight_normSq`. STATEMENT-READ: `GlobalTheory.HatNF.wordBound_decay`, `GlobalTheory.HatNF.vecV_cut_polyOp`, `GlobalTheory.T.wordBound_compactSupportCoefficients`, `Formalism.FourierDecayAlt.P.jacquet_smooth_coordinates`. Now written: proof of (E1) (`top_density_le`), reduction of smooth decaying (E2) to compactly supported coefficients (`wordBound_decay`, `vecV_cut_polyOp` via `Real.smoothTransition` cutoffs on `||g|| <= n+1` / `<= 2(n+1)`), and proof of (E5) (`jN2_eq_normSq_base`, `jacquet_smooth_coordinates`, `res:P8.S4.R27.L12`(a)). The radial normal-form word bound (`wordBound_compactSupportCoefficients` / `normal_form_actual` ~3700 decls) stays in new `(L2)`.
- Pass 1 (L5) unfolding identity `TopH.lemB_of`: STILL OPEN, renumbered `(L3)` (belongs to `res:P8.S4.R27.L12` in `P8_S4_d.tex`).

## DELEGATED TO THE FORMALIZATION (PASS 2)

35. `ReciprocityTheory.ChartRestriction.DS.Xi.J2.ch_base`, `c1`, `J2.ch_step`, `J2.tail_eq`, `J2.kc_lt_top` - PROOF-READ (except `tail_eq`, `kc_lt_top` STATEMENT-READ) - base case on C^m x R, completing-the-square polynomial identity, polar integration of w, coordinate scaling on TailInt, finiteness of 2D integral.
36. `ReciprocityTheory.ChartRestriction.DS.Xi.OSAux.tail_bound`, `quadraticSublevelDecay'`, `planarKernelBound'`, `slowWeightBound'` - PROOF-READ - elementary three-stage coordinate integration (planar kernel, slow weight, TailFin) and three elementary integral bounds printed in full in `L4`(b).
37. `ReciprocityTheory.ChartRestriction.DS.Xi.Base0.fsE_avg`, `Base0.bnd`, `Base0.haarIntegralConstant_lt_top`, `Base0.lint_Bset_lt_top`, `ptw` - PROOF-READ (last four), STATEMENT-READ (`fsE_avg`) - U(k,1) base-case identity, rotational invariance bound on U_0, shell integrability for s_0 < k, and double-integral bound.
38. `Formalism.FourierDecayAlt.P.stabilizer_integration_formula`, `Formalism.FourierDecayAlt.P.rank_one_coordinates_formula`, `Formalism.FourierDecayAlt.P.unipotent_haar_recursion` - STATEMENT-READ - structural stabilizer, rank-one coordinate, and unipotent Heisenberg measure decompositions in U(r_S+k, r_S+1).
39. `ReciprocityTheory.ChartRestriction.DS.Xi.StepA.FsE_oneStep`, `StepA.heisenberg_rankOne_decomposition`, `StepA.inner_eq`, `StepA.eInt_bound`, `FormulaFAux.formulaF_all` - PROOF-READ (`inner_eq`, `eInt_bound`, `formulaF_all`), STATEMENT-READ (`FsE_oneStep`, `heisenberg_rankOne_decomposition`) - F_s transformation, Iwasawa + rank-one factorization of h(x)^{-1} w_0(c), inner integral separation, H_{r'} fibre bound, and measure-preserving coordinate bijection H_{r'} -> X_{1+r',k-1}.
40. `ReciprocityTheory.ChartRestriction.DS.Xi.bStepBase_of`, `BL.cz_ne`, `BL.lev_data`, `BL.inner_bound` - PROOF-READ - rank-0 singleton finiteness, nonzero pairing <phi_0, f_vec(z_1)_0> from T_{z_1} > 0, determinant scaling under m in N_{r'}, and H_{r'}-fibre oscillatory bound.
41. `GlobalTheory.T.levelZero_cutoff_eq_bigCell_integral`, `GlobalTheory.JetConstSq.main`, `GlobalTheory.exists_grid_five_apart_on_cut`, `GlobalTheory.NormaliserCutBound.main`, `GlobalTheory.T.waveGrid_liftGrid_of_layout_normaliserBound` - PROOF-READ (`JetConstSq`, `exists_grid_five_apart_on_cut`), STATEMENT-READ (others) - big-cell energy integral identity for cut-off functions, explicit exponent arithmetic, 5-separated grid construction on a long cut interval, normaliser comparison on SN, and wave/lift grid existence.
42. `GlobalTheory.TopDensityBound.top_density_le`, `GlobalTheory.HatNF.wordBound_decay`, `GlobalTheory.HatNF.vecV_cut_polyOp`, `Formalism.FourierDecayAlt.P.jacquet_smooth_coordinates`, `GlobalTheory.T.integrable_emptyWordDensity_decayingCoefficients`, `GlobalTheory.HatNF.EmptyWordL2.integrable_weight_normSq` - PROOF-READ (`top_density_le`, `integrable_emptyWordDensity_decayingCoefficients`, `integrable_weight_normSq`), STATEMENT-READ (others) - top-density inequality from R27.D7, smooth-to-compact cutoff limit under decay margin, continuity of Jacquet transforms on good set, and integrability of empty-word base energy.


## PASS 2 REFEREE

Statement audit of `res:P8.S4.R31.L4`, `res:P8.S4.R31.L5`, `res:P8.S4.R31.L6`, `res:P8.S4.R31.L3`, and `res:P8.S4.R31`: all EXACT against their Lean roots (`CH`/`TailFin`/`OS`, `aAll_of`, `bAll_of`, `weighted`, `pointwise_bound_discreteSeries`). Label uniqueness verified (16 local labels, 0 duplicates, 0 missing `\cref` targets).

Repairs applied in `P8_S4_g.tex`:
1. `res:P8.S4.R31.L2` Step 4(i) (line 86): updated missed cross-reference `(L5)` -> `(L3)` in `rem:P8.S4.R31.ledger`.
2. `res:P8.S4.R31.L4`(b) stage (2) (line 210): corrected $c_\beta = -\im b_1(\tilde x)|_{\beta=0}$, derived $A_l = q_l^{1/2} \ge L_1(\tilde x)$, applied slow weight with $R = L_1(\tilde x)$ (matching `DeZeroBounds.beta_bound`), and wrote the split of $\mathrm{de}_0(\tilde x)^{-(\gamma-e_0)}$ explicitly.
3. `res:P8.S4.R31.L6` (lines 265–273): fixed inner-product argument order to match the conjugate-linear-in-first-variable convention of line 6 (`\langle f_{\mathrm{vec}}(z_1)_0,\varphi_0\rangle_H`, `\langle w,\varphi_0\rangle_H`, matching `InnerBound.lean`).

Build `P8_S4_g_g`: OK, 31 pages, 0 undefined control sequences, 0 multiply defined labels, 2 overfull boxes > 10pt (max 16pt), 60 undefined references (external).

## EDITORIAL, 2 DEC 2026

Job ED8_a (editorial pass).

**Appendix A citations.**
- `res:A.6.15`(c) (with (b)): cited in the paragraph before res:P8.S4.R31.L1 (finiteness of the integral of norm(g)^{-b} for b >= A_B), in the base case of the proof of res:P8.S4.R31.L5 (p = k, q = 1, A >= 2k+1 > 2k; the Helgason reference replaced) and in Step 3 of the proof of (A) of res:P8.S4.R31 (Helgason reference replaced). Hypotheses checked: H is hermitian and unitary of signature (r_S+k, r_S+1), so a unitary matrix conjugates G = U(H) onto U(J_epsilon) with p = r_S+k, q = r_S+1; the Hilbert-Schmidt norm is unitarily invariant; A_B = 2pq+1 > 2pq.
- `res:A.6.23`(a), (b): cited in Step 3 of the proof of res:P8.S4.R31.L2 (the dichotomy (Z)/(C); the Dixmier reference replaced); the conventions agree (the entry gives the form for inner products linear in the first variable, which is the convention of this file); theta is a continuous anti-involution preserving mu_G, sigma irreducible square-integrable, H nonzero. `res:A.6.23`(a): cited in Step 3 of the proof of res:P8.S4.R31.L3 (orthogonality of the coefficients of the inequivalent discrete series with parameters lambda+nu != lambda+nu').
- `res:A.6.26`(b): cited in the proof of (F2) of res:P8.S4.R31 as the classical form of "the Zuckerman tensor theorems hold above theta_0" (j = 1: the standard representation and its dual; the gap hypothesis >= 2 holds since theta_0 >= 2n). Checked against `PI.ZuckTensor.TensorDS` and `PI.ZuckTensor.GapAtLeast` (rhq src): the fields Sm, ds (lambda+e_s a Harish-Chandra parameter with a discrete series), inequiv, toSum, ofSum are A.6.26(a), (b) for F^+_1, and the gap is |lambda_a - lambda_b| for epsilon_a != epsilon_b. The statements of (F) and of res:P8.S4.R31.L3, where the tensor theorems are a hypothesis, are not changed.

**Requests.**
- P8_S4_d (pass 2), cite res:P8.S4.R27.L12(d) for the unfolding identity: applied in Step 4(i) of the proof of res:P8.S4.R31.L2 and in ledger item (L3). Lean read: `ReciprocityTheory.ChartRestriction.DS.Mult1.TopH.lemB_of` (sig: beta D F F' = c * betaInf D F F' for F, F' in InCC A 5, A >= AB, c > 0), `ReciprocityTheory.ChartRestriction.DS.Mult1.StBetaInf` (src: betaInf D F F' = integral of xiTau D (1,1) p * Ph D F F' p when Ph is integrable), `Formalism.FourierDecayAlt.B.xiTau` (src) and `Formalism.FourierDecayAlt.P.xi_eq_xiTau_one_one` (src: xiTau D (1,1) is the character psi_z(n) conj(psi_z'(n'))). The text now says that the unfolding identity of Step 4(i) is res:P8.S4.R27.L12(d) combined with stBetaInf; ledger (L3) records that the unreconstructed part is the analytic lemma res:P8.S4.R27.L14 (rem:P8.S4.R27.L12.ledger).
- P8_S5_f (passes 1 and 2), Capelli continuity and decay: already satisfied (ledger items (L5), (L9) no longer exist; the proofs cite res:P8.S5.R14.L7(a), (b) and res:P8.S5.R14.L4(c)).
- P8_S4_d (pass 1), placement of the proof of res:P8.S4.R27.L12: not for this file.

**Changed statements.** None (all edits are in proofs, in the paragraph before res:P8.S4.R31.L1 and in the ledger remark).

**Build.** `build_section.py ... --name P8_S4_g_ed2`: OK, 31 pages, 0 undefined control sequences, 0 multiply defined labels, 70 undefined references (other files).


## CLOSURE (PASS 3)

Pass 3 closed Pass 2 Ledger item `(L3)` in full and resolved the entire upper and middle architecture of Pass 2 Ledger items `(L1)` and `(L2)` by writing five numbered intermediate lemmas (`res:P8.S4.R31.L7`--`res:P8.S4.R31.L11`), shrinking `rem:P8.S4.R31.ledger` from 3 items `(L1)`--`(L3)` to 2 sharply localized leaf items `(L1)`--`(L2)`.

Build: `build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P8_S4_g.tex" --name P8_S4_g_close3`: OK, 49 pages (was 31 after editorial pass, +18 pages; 18 added pages of genuine proofs and 5 numbered lemmas), 0 undefined control sequences, 0 multiply defined labels, 0 missing characters, 2 overfull boxes > 10pt (both pre-existing ~16pt on lines 152 and 241; 0 new overfull boxes > 5pt), 0 missing `\cref` targets across all 202 references, 0 CRLF bytes, 0 new non-ASCII bytes, 239/239 `\Lean`/`\LeanRef` names verified present in `rhq.py`.

Per Pass 2 Ledger item (kind; Lean read; action):

- **Pass 2 `(L3)` unfolding identity `TopH.lemB_of` + `stBetaInf` in `res:P8.S4.R31.L2` Step 4(i)**: kind `(1)` + `(4)`, CLOSED completely (removed from `rem:P8.S4.R31.ledger`).
  - PROOF-READ: `ReciprocityTheory.ChartRestriction.DS.Mult1.BetaInfA.betaInf_eq_of` (dom=13), `ReciprocityTheory.ChartRestriction.DS.Mult1.BetaInfA.fubini_cf`, `ReciprocityTheory.ChartRestriction.DS.Mult1.stBetaInf`.
  - STATEMENT-READ: `ReciprocityTheory.ChartRestriction.DS.Mult1.TopH.lemB_of` (already `res:P8.S4.R27.L12`(d) in `P8_S4_d.tex`, with analytic leaf `res:P8.S4.R27.L14` in `rem:P8.S4.R27.L12.ledger`).
  - Action: Cited `res:P8.S4.R27.L12`(d) for $\beta_{\mathcal D}=c_{\mathcal D}\beta_\infty$ and wrote the complete proof of `stBetaInf` in `res:P8.S4.R31.L2` Step 4(i) from `res:P8.S4.R27.L14`(ii)(1)--(2), dominated convergence, Fubini (`BetaInfA.fubini_cf`), and uniqueness of continuous functions on $(0,\infty)^2$. Verified no circularity (`res:P8.S4.R27.L12`/`L14` only use `res:P8.S4.R31`(A)).

- **Pass 2 `(L1)` core of the three-places bound in `(D)`**: largely CLOSED via kind `(4)` in four new numbered lemmas `res:P8.S4.R31.L7`--`res:P8.S4.R31.L10`; genuinely deep compact-support real-place analytic leaves beneath `L10` narrowed to new `(L1)` (kind `(5)`).
  - **`res:P8.S4.R31.L7` (Capelli eigenfunction expansion and level-zero energy bound — 100% CLOSED)**:
    - PROOF-READ: `GlobalTheory.T.capelliEigenfunction_pow_smul_comp_polyFamily_eigenSum` (dom=63), `GlobalTheory.gfPow_smul_comp_polyOp_eigenSum`, `GlobalTheory.qdet_vector_multiplier_shift_plus` (dom=17), `GlobalTheory.qdet_mul_vector`, `GlobalTheory.exists_sum_eigen_split_of_resolvent`, `GlobalTheory.conj_entry_smul_eigenSum`, `GlobalTheory.covector_multiplier_shift`, `GlobalTheory.inv_entry_smul_eigen_split`, `GlobalTheory.levelZero_energy_le_of_eigen_sum` (dom=19), `GlobalTheory.beta_capelli_symm_of_bessel`, `GlobalTheory.gram_blockDiagonal_energy_bound`, `GlobalTheory.energy_bound_gfPow_smul_comp_polyOp`, `GlobalTheory.limBd_fpm_and_fpmSh`, `GlobalTheory.T.levelZeroEnergyBound_decayingCasimirEigenfunction` (dom=88).
    - STATEMENT-READ: `GlobalTheory.T.capelli_left_comatrix_qminor_eq`.
  - **`res:P8.S4.R31.L8` (Wigner shift operators and shifted top place data — 100% CLOSED modulo `res:P8.S4.R07.L18`(ii))**:
    - PROOF-READ: `GlobalTheory.WigSh.exists_shifted_types_lower_bound` (dom=119), `GlobalTheory.WigSh.chain_raise`, `GlobalTheory.T.exists_wignerContraction_chain_lowering`, `GlobalTheory.WigSh.wigner_step_raise`, `GlobalTheory.WignerStepLower.wigner_step_lowering`, `GlobalTheory.WigSh.ContrPlus.contraction_wigMap`, `GlobalTheory.ContractLinear.wigMap_contract`, `GlobalTheory.WigSh.inv_sq_le_wP`, `GlobalTheory.T.inv_sq_le_wignerCoeffSqLowering`, `GlobalTheory.WigSh.chain_lower_bound`, `GlobalTheory.norm_sq_adjoint_add_ge_of_joint_eigenspaces`, `GlobalTheory.WigSh.lower_bound_spreads`, `GlobalTheory.WigSh.exists_wigMap_pair_of_isType`, `GlobalTheory.WigSh.OmgNorm.omg_norm`, `GlobalTheory.WigSh.wigMap_omg`, `GlobalTheory.WigSh.orbital_comp_lemma_2`, `GlobalTheory.WigSh.contraction_maps_at_representatives`, `GlobalTheory.WigSh.amapsShExists` (dom=20), `GlobalTheory.WithRightAction.exists_place_other_right_type`, `GlobalTheory.T.wignerShiftedPlacesExist_proof` (dom=9).
    - STATEMENT-READ: `Formalism.FourierDecayAlt.P.branching_decomposition`, `GlobalTheory.WigSh.pieri_step_raise`, `GlobalTheory.T.pieri_lowering_step_gl_tensor_dual_standard`, `GlobalTheory.WigSh.WigMap`, `GlobalTheory.WigSh.AmapsShExists`, `Formalism.FourierDecayAlt.P.CutBP2.AmapsSh`, `GlobalTheory.WigSh.ShiftExists`.
  - **`res:P8.S4.R31.L9` (Single-place block induction (Lemma S) and three-places energy transfer — 100% CLOSED)**:
    - PROOF-READ: `Formalism.FourierDecayAlt.P.lemma_s_of_parts`, `Formalism.FourierDecayAlt.P.TBBx1.lemmaSOfSteps`, `Formalism.FourierDecayAlt.P.lemma_s_induction_base`, `Formalism.FourierDecayAlt.P.TBBx1.stepOne`, `Formalism.FourierDecayAlt.P.lemma_s_induction_up`, `Formalism.FourierDecayAlt.P.TBBx1.stepUp`, `Formalism.FourierDecayAlt.P.corSOfLemmaS_statement`, `Formalism.FourierDecayAlt.P.CutBP2.normaliser_across_places`, `GlobalTheory.JetBoundShifted.bigCellJetBound_shiftedTypePlace`, `GlobalTheory.JetBoundShifted.main`.
    - STATEMENT-READ: `Formalism.FourierDecayAlt.TBB.LemmaSOfSteps`, `TBB.CorSOfLemmaS`, `TBB.LemmaS`, `TBB.CorS`, `TBB.PosAt`, `TBB.HeadContinuityAtZero`, `TBB.KernelFourierIntegralBound`, `TBB.KernelArgumentHypothesisScalar`, `TBB.BlockGrowthBound`, `TBB.PtBound`, `TBB.ThmBpAt`, `TBB.RegularityBoundBigCell`, `TBB.AdmW`, `TBB.IsExt`, `TBB.Ew`, `TBB.NP`, `TBB.nPt`, `TBB.TTp`, `TBB.Tq`, `C.nAux`, `D.ptGG`, `CutBP2.NormAtSh`, `CutBP2.NormAtShOfAmaps`, `Formalism.HermitianLatticeCounting.P.sup_bound_of_truncated_integral`, `Formalism.HermitianLatticeCounting.P.gaussian_lattice_cutoff_sum`.
  - **`res:P8.S4.R31.L10` (Big-cell integral identity, lattice-sum positivity, and single-place pointwise bound — top-level chains proved; compact-support real-place leaves in new `(L1)`)**:
    - PROOF-READ: `GlobalTheory.T.bigCell_integral_topDensity_eq_levelZero` (dom=12), `GlobalTheory.TopVec.integral_topDensity_eq_levelZero`, `GlobalTheory.TopVec.levelZero_eq_integral_topVector_of_cpt`, `GlobalTheory.TopVecPol.beta_eq_integral_inner_tv`, `GlobalTheory.beta_word_cutF_eq_integral_inner_tv`, `GlobalTheory.TopVec.tv_approx_tendsto_L2`, `GlobalTheory.LevelZeroApprox.beta_approx`, `GlobalTheory.T.latticeSum_of_compactCoefficient_positivity` (dom=81), `GlobalTheory.LatticeGerm.latticeSum_of_cptCoef`, `GlobalTheory.LatticeGerm.germAtPD_of_cptCoef`, `GlobalTheory.LatticeGerm.exists_pd_of_germData`, `Formalism.FourierDecayAlt.P.PBK.GermD.germLoc_tail`, `Formalism.FourierDecayAlt.P.CutBP.block_growth_bound_of_positive_germ`, `GlobalTheory.PointwiseBoundDecay.main` (dom=55), `GlobalTheory.PointwiseBoundDecay.ptBound_of_xiExists`, `Formalism.FourierDecayAlt.P.CutBP.corS_of_apx`, `Formalism.FourierDecayAlt.P.point_bound_of_corollary_s`, `GlobalTheory.planeWave_bound_of_xiExists`, `GlobalTheory.LiftBoundCpt.liftBound_of_xiExists`, `GlobalTheory.LiftBoundCpt.liftBound_at`, `GlobalTheory.PointwiseBoundDecay.levelZero_limit_of_xiExists`, `GlobalTheory.LevelZeroLimit.limE_of_limEvT_of_xiExists`.
    - STATEMENT-READ: `Formalism.FourierDecayAlt.KB.CptCoef`, `Formalism.FourierDecayAlt.P.CutBP.LimBd`, `CutBP.LimEvT`, `CutBP.limTopN_cut_of_inCC`, `CutBP.lemB_one`, `CutBP.lattice_poissonPD`, `TBBx5.WaveGrid`, `TBBx5.LiftGrid`, `TBBx5.GridOK`, `F7.lagCo`, `KB.plusW`, `KB.minusW`, `GlobalTheory.T.levelModuleForm_eq_integral_of_compactCoeff`, `GlobalTheory.WeightedFormPos.posAt_of_cptCoef_of_xiExists`, `GlobalTheory.PointwiseBound.waveIsometry_of_radial`, and the remaining Ledger `(L1)` leaves (`CptBesselPairing.planeWave_formula`, `germ_at_place`, `phi_zero_hermitian_curvature`, `WeightedFormPos.radialModuleForm_of_xiExists`, `ListDuality.listDuality_cpt`, `PBF.dk_radial`, `LiftBoundCpt.degLift_of_xiExists`, `PointwiseBound.extension_at_zero`, `GivenXi.levelForm_cutoff_tendsto`).

- **Pass 2 `(L2)` radial normal-form word bound in `(E2)`**: reduced to explicit commutator and quantum-minor lift leaves via kind `(1)` + `(4)` in new Lemma `res:P8.S4.R31.L11`; explicit normal-form commutator/lift leaves narrowed to new `(L2)` (kind `(5)`).
  - PROOF-READ: `GlobalTheory.T.wordBound_compactSupportCoefficients` (dom=341), `GlobalTheory.HatNF.wordBound_cptCoef` (dom=340), `GlobalTheory.T.wordOperator_radial_pointwise_bound` (dom=302), `GlobalTheory.HatNF.RadBound.word_bound`, `GlobalTheory.HatNF.RadBound.span_bd`, `GlobalTheory.T.pointwiseBounded_of_mem_boundedFactors_monoid`, `GlobalTheory.T.basicOperators_polynomialLift_no_inversePower` (dom=229), `GlobalTheory.HatNF.basicLiftAll_zero`, `GlobalTheory.HatNF.MirrorLift.polyLift_rhv`, `GlobalTheory.T.rightOperatorDual_mem_of_infinite`, `GlobalTheory.HatNF.polyLift_listProd`, `GlobalTheory.T.radial_picture_smul_cutoff_G_multiplier`, `GlobalTheory.T.bigCellVector_norm_eq_radialValue_norm`.
  - STATEMENT-READ: `GlobalTheory.HatNF.WordBound`, `GlobalTheory.HatNF.BasicLiftAll`, `Formalism.FourierDecayAlt.P.CutMP.PolyOp`, `Formalism.FourierDecayAlt.P.normal_form_actual` (already `res:P8.S4.R27.L15`(ii)(a)), and the remaining Ledger `(L2)` leaves (`HatNF.word_mem_nfSpan`, `HatNF.hats_mem_nfSpan`, `HatNF.MulRelActual.mulRel_actual`, `HatNF.prod_hats_mul_multiplier`, `HatNF.polyLift_ahat`, `MirrorToda.polyLift_ahatv`, `HatNF.LiftR.polyLift_rh`, `HatNF.MirrorLift.lift_regular`).

## DELEGATED TO THE FORMALIZATION (PASS 3)

43. `ReciprocityTheory.ChartRestriction.DS.Mult1.BetaInfA.fubini_cf`, `BetaInfA.betaInf_eq_of`, `stBetaInf` - PROOF-READ - Fubini interchange on $\R^2\times\mathbf S$ and identification of $\beta_\infty(F,F')$ with $\int_{\mathbf S}\chi_\psi\mathrm{Ph}_{F,F'}$ in `res:P8.S4.R31.L2` Step 4(i) (argument printed in full).
44. `GlobalTheory.T.capelli_left_comatrix_qminor_eq`, `qdet_mul_vector`, `exists_sum_eigen_split_of_resolvent`, `qdet_vector_multiplier_shift_plus`, `covector_multiplier_shift`, `inv_entry_smul_eigen_split`, `conj_entry_smul_eigenSum`, `gfPow_smul_comp_polyOp_eigenSum` - PROOF-READ (except `capelli_left_comatrix_qminor_eq` STATEMENT-READ) - left Laplace expansion of quantum determinant, vector/covector multiplier commutators, resolvent eigen-splitting, and monomial induction in `res:P8.S4.R31.L7`(a) (argument printed).
45. `GlobalTheory.beta_capelli_symm_of_bessel`, `gram_blockDiagonal_energy_bound`, `levelZero_energy_le_of_eigen_sum`, `energy_bound_gfPow_smul_comp_polyOp`, `limBd_fpm_and_fpmSh` - PROOF-READ - symmetry of $\mathcal C(Y)$ for $\beta_{\mathcal D}$, block-diagonal Gram matrix bound, and assembly of `res:P8.S4.R31.L7`(b),(c) (argument printed).
46. `Formalism.FourierDecayAlt.P.branching_decomposition`, `GlobalTheory.WigSh.pieri_step_raise`, `GlobalTheory.T.pieri_lowering_step_gl_tensor_dual_standard`, `WigSh.ContrPlus.contraction_wigMap`, `WigSh.wigner_step_raise`, `ContractLinear.wigMap_contract`, `WignerStepLower.wigner_step_lowering`, `WigSh.chain_raise`, `T.exists_wignerContraction_chain_lowering` - PROOF-READ (except `branching_decomposition`, `pieri_step_raise`, `pieri_lowering_step_gl_tensor_dual_standard` STATEMENT-READ) - $\U(n+1)\downarrow\U(n)$ branching, one-step Pieri raising/lowering contractions, and $N_0$-step Wigner chains in `res:P8.S4.R31.L8`(a).
47. `GlobalTheory.WigSh.inv_sq_le_wP`, `T.inv_sq_le_wignerCoeffSqLowering`, `WigSh.chain_lower_bound`, `norm_sq_adjoint_add_ge_of_joint_eigenspaces`, `WigSh.lower_bound_spreads`, `WigSh.exists_wigMap_pair_of_isType`, `WigSh.OmgNorm.omg_norm`, `WigSh.wigMap_omg`, `WigSh.orbital_comp_lemma_2`, `WigSh.contraction_maps_at_representatives`, `WigSh.amapsShExists`, `WithRightAction.exists_place_other_right_type`, `T.wignerShiftedPlacesExist_proof` - PROOF-READ - Gelfand--Tsetlin Wigner weight lower bounds, $\U(n+1)$ sphere transitivity, $\langle\omega(g),\omega(g)\rangle_H=\mathcal G(g)/T_{z'}$, equivariant orbital-integral pullout, and shifted place assembly in `res:P8.S4.R31.L8`(a),(b),(c) (arguments printed).
48. `Formalism.HermitianLatticeCounting.P.sup_bound_of_truncated_integral`, `gaussian_lattice_cutoff_sum`, `Formalism.FourierDecayAlt.P.lemma_s_induction_base`, `lemma_s_induction_up`, `lemma_s_of_parts`, `corSOfLemmaS_statement`, `CutBP2.normaliser_across_places`, `GlobalTheory.JetBoundShifted.bigCellJetBound_shiftedTypePlace`, `JetBoundShifted.main` - PROOF-READ (except the two `HermitianLatticeCounting` classical estimates STATEMENT-READ) - Fourier inversion bound on $\C$, Gaussian lattice tail sum $\le40.5$, Lemma S and Corollary S inductions, and three-places energy transfer in `res:P8.S4.R31.L9`(a),(b) (arguments printed).
49. `GlobalTheory.T.levelModuleForm_eq_integral_of_compactCoeff`, `TopVec.levelZero_eq_integral_topVector_of_cpt`, `TopVecPol.beta_eq_integral_inner_tv`, `LevelZeroApprox.beta_approx`, `TopVec.tv_approx_tendsto_L2`, `beta_word_cutF_eq_integral_inner_tv`, `TopVec.integral_topDensity_eq_levelZero`, `LatticeGerm.exists_pd_of_germData`, `LatticeGerm.germAtPD_of_cptCoef`, `LatticeGerm.latticeSum_of_cptCoef`, `Formalism.FourierDecayAlt.P.PBK.GermD.germLoc_tail`, `CutBP.lattice_poissonPD`, `CutBP.block_growth_bound_of_positive_germ` - PROOF-READ (except `levelModuleForm_eq_integral_of_compactCoeff`, `lattice_poissonPD` STATEMENT-READ) - top-vector $L^2$ approximation, polarisation, invariant-mean positive-definite germ extraction, and Herglotz lattice bound in `res:P8.S4.R31.L10`(a),(b) (top-level chains printed; compact-support leaves in `rem:P8.S4.R31.ledger`~(L1)).
50. `GlobalTheory.WeightedFormPos.posAt_of_cptCoef_of_xiExists`, `PointwiseBound.waveIsometry_of_radial`, `planeWave_bound_of_xiExists`, `LiftBoundCpt.liftBound_at`, `LiftBoundCpt.liftBound_of_xiExists`, `Formalism.FourierDecayAlt.P.CutBP.limTopN_cut_of_inCC`, `CutBP.corS_of_apx`, `CutBP.lemB_one`, `CutBP.point_bound_of_corollary_s`, `GlobalTheory.PointwiseBoundDecay.levelZero_limit_of_xiExists`, `LevelZeroLimit.limE_of_limEvT_of_xiExists`, `PointwiseBoundDecay.ptBound_of_xiExists`, `PointwiseBoundDecay.main`, `T.grids_at_place_longCut_normaliserPositive` - PROOF-READ (except `posAt_of_cptCoef_of_xiExists`, `waveIsometry_of_radial`, `limTopN_cut_of_inCC`, `lemB_one`, `grids_at_place_longCut_normaliserPositive` STATEMENT-READ) - Lagrange grid interpolation, $n\to\infty$ and $\varepsilon\to0^+$ pigeonhole limits, and assembly of `res:P8.S4.R31.L10`(c) (compact-support leaves in `rem:P8.S4.R31.ledger`~(L1)).
51. `GlobalTheory.T.pointwiseBounded_of_mem_boundedFactors_monoid`, `HatNF.RadBound.span_bd`, `HatNF.RadBound.word_bound`, `T.wordOperator_radial_pointwise_bound`, `T.rightOperatorDual_mem_of_infinite`, `HatNF.MirrorLift.polyLift_rhv`, `HatNF.basicLiftAll_zero`, `T.basicOperators_polynomialLift_no_inversePower`, `HatNF.polyLift_listProd`, `T.radial_picture_smul_cutoff_G_multiplier`, `T.bigCellVector_norm_eq_radialValue_norm`, `HatNF.wordBound_cptCoef`, `T.wordBound_compactSupportCoefficients` - PROOF-READ - pointwise boundedness of $\mathcal B(d)$, radial normal-form span bound, Lagrange interpolation in $y$ for $\mathrm{rh}^\vee(y)$, composition of polynomial lifts, and big-cell radial-norm transfer in `res:P8.S4.R31.L11` (explicit commutator and quantum-minor lift leaves in `rem:P8.S4.R31.ledger`~(L2)).


## REFEREE 3

Independent blind-unfolding Pass 3 referee audit of `P8_S4_g.tex` (blind unfolding notes written first to `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P8_S4_g/blind_lean_notes.md` before reading `P8_S4_g.tex`, `P8_S4_g.closure.md`, or Pass 3 of `P8_S4_g.evidence.md`).

### Lean declarations read
- **STATEMENT-READ** (blindly unfolded field-by-field before reading printed statements):
  - `ReciprocityTheory.ChartRestriction.DS.Mult1.TopH.minorsOn_of_DD`, `TopH.minors_DD`, `TopH.lemB_of`, `stSymBeta`, `schurDichotomy`, `SigData`, `Vfl`, `VflA`, `mc`, `beOp`, `beInt`, `DDinf`, `IsTestG`, `sigInt`, `TopH.Mn`, `TopH.MinorsOn`, `ThmM`, `Formalism.FourierDecayAlt.B.RealPlaceData`, `B.IsHaarOn`, `B.GV`, `B.gN`, `B.AB`, `B.CkOn`, `B.CCle`, `B.InCC`, `B.XiExists`, `B.DTerm`, `B.DiffOp`, `B.opApply`, `B2.GNIntSharp`, `Formalism.MainNotions.S.IsURepOn`, `S.IsIrredOn`, `Formalism.QuantumDeterminants.{Hpk, UH, UWset, Nset, IsCRepOn, psi, inWb, Tz, Gf, Dmin, herm, IsHCParam, GapAtLeast}`.
  - `GlobalTheory.T.capelliEigenfunction_pow_smul_comp_polyFamily_eigenSum`, `GlobalTheory.levelZero_energy_le_of_eigen_sum`, `GlobalTheory.T.levelZeroEnergyBound_decayingCasimirEigenfunction`, `GlobalTheory.gfPow_smul_comp_polyOp_eigenSum`, `GlobalTheory.energy_bound_gfPow_smul_comp_polyOp`, `GlobalTheory.limBd_fpm_and_fpmSh`, `Formalism.FourierDecayAlt.Q.{CV, capL, uC, IsType, CapParam, IsPlace}`, `U.IsPolyDeg`, `C7.principalHermitianLattice`, `M.Par`, `M.Par.OK`, `KB.{Pl, Pl.RR, CutWord, InDDplus2, CptCoef, IsTopLift2}`, `D.{IsBaseFrame, cutF, ptGG}`, `C.nAux`, `P.CutBP.{LimBd, LimEvT, apx, LimE, LemB, NFTopDomAll, NFHyp, NFTopDom}`, `P.TBBx5.{WaveGrid, LiftGrid, GridOK}`, `F7.lagCo`, `P.CutBP2.{NormAtSh, NormAtShOfAmaps, shP}`, `P.CutBP.cutN`.
  - `GlobalTheory.WigSh.{exists_shifted_types_lower_bound, WigMap, amapsShExists, AmapsShExists, ShiftExists, wP}`, `GlobalTheory.T.wignerShiftedPlacesExist_proof`, `GlobalTheory.WithRightAction.exists_place_other_right_type`, `Formalism.FourierDecayAlt.P.CutBP2.AmapsSh`.
  - `Formalism.FourierDecayAlt.P.{lemma_s_of_parts, lemma_s_induction_base, lemma_s_induction_up, corSOfLemmaS_statement, point_bound_of_corollary_s}`, `TBB.{LemmaSOfSteps, StepOne, StepUp, CorSOfLemmaS, PtBoundOfCorS, LemmaS, CorS, PosAt, HeadContinuityAtZero, KernelFourierIntegralBound, KernelArgumentHypothesisScalar, BlockGrowthBound, InDual, PtBound, VecCutAt, LimZeroAt, NormAt, RegularityBoundBigCell, ThmBpAt, AdmW, IsExt, normC, mn, NP, Ew, jN2, bigCellDetWeightedEnergyIntegral}`, `P5.{fsv, ThmPActualCpt}`, `C6.IsCut0`.
  - `GlobalTheory.T.bigCell_integral_topDensity_eq_levelZero`, `GlobalTheory.T.latticeSum_of_compactCoefficient_positivity`, `GlobalTheory.PointwiseBoundDecay.{main, ptBound_of_xiExists}`, `GlobalTheory.T.wordBound_compactSupportCoefficients`, `GlobalTheory.T.wordOperator_radial_pointwise_bound`, `GlobalTheory.T.basicOperators_polynomialLift_no_inversePower`, `GlobalTheory.T.rightOperatorDual_mem_of_infinite`, `GlobalTheory.HatNF.{BasicLiftAll, WordBound, PolyLift, mulG, nfSpan, basics, IsNF, bset, bmon, rh, rhv}`, `CutMP.PolyOp`, `LE.{ld, SmoothLog}`.
  - `GlobalTheory.BpDiscreteSeriesTwoInputs.pointwise_bound_discreteSeries`, `GlobalTheory.discreteSeriesCoef_pointwiseBound`, `GlobalTheory.BpEigen.pointwise_bound_eigenfunction`, `BpJoin.{ThmBpDS, StdNum, GridNum, Cases, EigDec}`, `Formalism.MainNotions.S.ThB.{StdHyp, AllGaps, l1, ShapeS, IsCloud, HasSeparatingGap, HasCut}`, `S.{InterlaceS, IsCutS}`, `PI.BesselPeriodGGP.eps48`, `BranchingSupport.{Rep, Rep.IsDS}`, `PI.UpqRep.IsDSHpk`, `PI.CapelliEig.{IsKFinCoefT, IsKFinCoefH}`.
  - Verified all 100 Pass-3 added `\Lean`/`\LeanRef` names and all 22 Ledger `(L1)`/`(L2)` entry points via `rhq.py sig`.
- **PROOF-READ** (full proof bodies audited against the printed arguments):
  - `ReciprocityTheory.ChartRestriction.DS.Mult1.TheoremMOf` (`theoremM_of`), `Mult1.BetaInfA.{fubini_cf, betaInf_eq_of}`.
  - `GlobalTheory.qdet_vector_multiplier_shift_plus`, `GlobalTheory.gfPow_smul_comp_polyOp_eigenSum` (lines 1–110), `GlobalTheory.exists_sum_eigen_split_of_resolvent`, `GlobalTheory.T.aeval_neg_eq_zero_of_resolvent_identity`, `GlobalTheory.beta_capelli_symm_of_bessel`, `GlobalTheory.levelZero_energy_le_of_eigen_sum`, `GlobalTheory.energy_bound_gfPow_smul_comp_polyOp`.
  - `GlobalTheory.WigSh.{pieri_step_raise, wigner_step_raise, OmgNorm.omg_norm, orbital_comp_lemma_2}`, `GlobalTheory.{comatrix_last_row_inverts_casimir, splitCasimirStd_eigenvalue, starProjection_splitCasimirStd_last}`, `GlobalTheory.WithRightAction.exists_place_other_right_type`.
  - `Formalism.FourierDecayAlt.P.TBBx1.{stepOne, stepUp, lemmaSOfSteps, corSOfLemmaS}`, `Formalism.FourierDecayAlt.P.CutBP2.normaliser_across_places`, `GlobalTheory.JetBoundShifted.{bigCellJetBound_shiftedTypePlace, main}`, `GlobalTheory.JetConstSq.main`.
  - `GlobalTheory.TopVec.integral_topDensity_eq_levelZero`, `GlobalTheory.LevelZeroApprox.beta_approx`, `GlobalTheory.T.levelZeroPairing_cutoff_locality`, `GlobalTheory.LatticeGerm.{germAtPD_of_cptCoef, latticeSum_of_cptCoef}`, `GlobalTheory.PointwiseBoundDecay.{levelZero_limit_of_xiExists, ptBound_of_xiExists, main}`.
  - `GlobalTheory.HatNF.BoundedFactors.ptB_of_mem_bmon`, `GlobalTheory.T.radialRaisingOperators_pointwiseAdjointPair`, `GlobalTheory.HatNF.RadBound.word_bound`, `GlobalTheory.HatNF.MirrorLift.polyLift_rhv`, `GlobalTheory.RhvPoly` (`RightOperatorDualMemOfInfinite`), `GlobalTheory.T.polyLift_one_mono_mul`.

### Summary of verdicts and repairs applied to `P8_S4_g.tex`
- Statement audit (before repair): 7 audited (`L2`, `L7`, `L8`, `L9`, `L10`, `L11`, `R31`); 4 `EXACT` (`L2`, `L8`, `L9`, `R31`), 0 `DEVIATION`, 3 `WRONG` (`L7`, `L10`, `L11`, all due to symbol clashes in printed statements).
- Statement repairs:
  1. `res:P8.S4.R31.L7`(c): eliminated symbol clash of `$Y$` (real spectral variable vs finite letter set `$Y\subset\R$`) by writing `$y\in\R$` for the Capelli variable, and explicitly quantified `$\mathsf A_0\in\R$`, `$P_0,d_A\in\N$`, `$\lambda,\lambda'\in\R^N$`.
  2. `res:P8.S4.R31.L10`(b) (and (a),(c)): eliminated symbol clash of `$G$` (compactly supported regular coefficient vs fixed ambient group `$G=\U(H)$`) by renaming the coefficient to `$H$` in (b) and its proof (lines 469, 492, 499), and explicitly quantified `$\mathsf A\in\R$`, `$M\in\N$` in (a) and `$\mathsf A\in\R$` in (c).
  3. `res:P8.S4.R31.L11`: eliminated symbol clash of `$P$` (parameter tuple vs polynomial coefficient `$P(g)$` in the same sentence) and undefined `$u$` in `$R_u$` by writing `$q(g)R_{X_1}\cdots R_{X_s}$` with `$X_\iota\in\Lie G$`, `$s\le\abs wN$`, and adjoint coefficient `$\overline{q(g)}$`.
- Proof & Ledger repairs:
  1. `res:P8.S4.R31.L7`(a) proof: fixed wrong Capelli shift sign `$\mathcal C(Y)=\operatorname{qdet}E(Y-\tfrac{N-1}2)$` -> `$\operatorname{qdet}E(Y+\tfrac{N-1}2)$` (matching `Q.uC k r 0 Y = Y + (N-1)/2` and line 14); added one-line justification that $X(u)$ commutes with $\Omega$; in (b) corrected description of `beta_capelli_symm_of_bessel` (direct application of `res:P8.S4.R27.L12`(b) on $U=G$ + (c), not via compactly supported truncation).
  2. `res:P8.S4.R31.L8`(a) proof: cited `\cref{res:A.6.7}(d)` for Weyl branching (`branching_decomposition`, `dom=74`) and `\cref{res:A.6.22}` for Pieri's rule, and wrote out the 4-line last-row Capelli comatrix residue derivation of $(P_ax_0)_n=w^+(\tilde L,\mathbf M,a)v$ (`capelli_comatrix_last_row_inverts_casimir`, `starProjection_splitCasimir_raising_last`).
  3. `res:P8.S4.R31.L10`(a) proof: corrected `$\mathcal C(\mathsf A_B,4)$` -> `$\mathcal C(\mathsf A_B,5)$` (matching `res:P8.S4.R27.L12`(a) and `beta_approx`), and tightened Step~3 locality from `$\varepsilon_1\le\delta\varepsilon_2$` to `$\varepsilon_1=\delta\varepsilon/2<\delta\varepsilon$` (`levelZeroPairing_cutoff_locality`, matching `BigCellIntegralTopDensityEqLevelZero.lean`).
  4. `res:P8.S4.R31.L11` proof and `rem:P8.S4.R31.ledger` (L2): removed dangling cross-reference `\cref{rem:P8.S4.R27.L2.ledger}` (deleted in `P8_S4_d.tex` since `res:P8.S4.R27.L15`(ii)(a) is now proved there); added the 2-sentence Cauchy--Schwarz derivation of pointwise boundedness of $\mathcal B(d)$ in Step~1 and recorded the non-trivial pointwise-adjointness leaf `GlobalTheory.T.radialRaisingOperators_pointwiseAdjointPair` (28) in Ledger `(L2)`; updated outdated parenthetical in `res:P8.S4.R31.L2` Step~4(i) (`res:P8.S4.R27.L14` is now proved in `P8_S4_d.tex`) and harmonized exact `dom` counts in Ledger `(L1)`/`(L2)`.
- Build: `build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P8_S4_g.tex" --name P8_S4_g_g`: OK, 50 pages, 0 undefined control sequences, 0 multiply defined labels, 0 missing characters, 0 live dangling cross-references across all section files, 2 pre-existing overfull boxes > 10pt (max 16pt), 0 CRLF bytes, 0 new non-ASCII bytes.

## CLOSURE (fourth pass, 9 Dec 2026)

Pass 4 resolved the 17 entry points of the Pass 3 Ledger `rem:P8.S4.R31.ledger` (8 in `(L1)`, 9 in `(L2)`). The Ledger keeps one narrowed item: the four polynomial quantum-minor lifts of Step 2 of `res:P8.S4.R31.L11`, entry `GlobalTheory.HatNF.basicLiftAll_zero` (228). Its old `(L1)` is removed: each of its leaves is either a result already printed in `P8_S4_f.tex` (`res:P8.S4.R07.L19`(iv), `res:P8.S4.R07.L23`(iii)), written in this pass (extension at 0), or the same statement as an open item of `rem:P8.S4.R07.ledger` (inherited). Its old `(L2)` keeps only the lifts; the abstract normal-form algebra and the actual-operator facts are written as the new `res:P8.S4.R31.L12` and `res:P8.S4.R31.L13`, placed between `L10` and `L11`.

Build: `build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P8_S4_g.tex" --name P8_S4_g_close4`: OK, 59 pages (49 after pass 3, so 10 pages added), 0 undefined control sequences, 0 multiply defined labels, 2 overfull boxes > 10pt (both from before this pass, about 16pt, at source lines 152 and 241). Each of the 44 undefined references is a label defined in another section file. The 302 Lean names in `\Lean`/`\LeanRef` were all found by `rhq.py sig`. No new non-ASCII bytes, LF line ends kept.

Per entry point (kind; what was read; action):

- `(L1)` `GlobalTheory.CptBesselPairing.planeWave_formula` (15). Kind (6) inherited. PROOF-READ (proof term): it is `planeWave_of_parts hP (radHead_of_cpt ...) head_top ...`. STATEMENT-READ: `Formalism.FourierDecayAlt.P.PBO.pStd_cpt_of_parts`, which has the same conclusion. From the tool output:
  `(∀ c : ℂ, c ≠ 0 → φ c = (KB.levW P (j + 1) c : ℂ) * p.RR F (j + 1) w (h ++ [(1, c)]) (h' ++ [(1, c)])) ∧`
  This is the compact-support standard pairing identity of `rem:P8.S4.R07.ledger` (L2) (`StandardPairingDecay.pStdC_of`, `radial_head`, `pb_headTop_of_mkTop`). Action: Step 1 of `L10`(a) now cites that item.
- `(L1)` `Formalism.FourierDecayAlt.P.germ_at_place` (49): kind (6) inherited from `rem:P8.S4.R07.ledger` (L4), which lists it by name. `(L1)` `Formalism.FourierDecayAlt.P.phi_zero_hermitian_curvature` (482): kind (6) inherited from (L3), which lists it by name. Action: `L10`(b) cites those items.
- `(L1)` `GlobalTheory.WeightedFormPos.radialModuleForm_of_xiExists` (2). Kind (1). PROOF-READ (proof term): `radial_module_form_of_parts (radialBetaPos_of_xiExists hXi) radial_module_action bessel_function_finite_class bessel_module module_regularity`. PROOF-READ: `Formalism.FourierDecayAlt.P.radial_module_form`, which is `radial_module_form_of_parts radial_beta_pos ...` and has the same statement `JC.RadialModuleForm`, listed in the `\Lean` line of `res:P8.S4.R07.L19`. PROOF-READ (first lines): `radialBetaPos_of_xiExists`, the same argument as `radial_beta_pos` under the hypothesis `B.XiExists` (= (A)). Action: `L10`(c)(i) cites `res:P8.S4.R07.L19`(iv).
- `(L1)` `GlobalTheory.ListDuality.listDuality_cpt` through `PBF.dk_radial` (132). Kind (6) inherited. STATEMENT-READ: `listDuality_cpt (hRMF : Formalism.FourierDecayAlt.JC.RadialModuleForm) : Formalism.FourierDecayAlt.KB.SizeStdCpt`, and `Formalism.FourierDecayAlt.P.size_standard_compact : Formalism.FourierDecayAlt.KB.SizeStdCpt`. These are the same statement, and `size_standard_compact` is named in `rem:P8.S4.R07.ledger` (L2). Action: `L10`(c)(iii) says so.
- `(L1)` `GlobalTheory.LiftBoundCpt.degLift_of_xiExists` (22). Kind (6) inherited. STATEMENT-READ: `degLift_of_xiExists (hXi : B.XiExists) : KB.DegLift` and `Formalism.FourierDecayAlt.P.degree_of_lift_pairing : Formalism.FourierDecayAlt.KB.DegLift`, which is named in `rem:P8.S4.R07.ledger` (L2). Action: `L10`(c)(iv) says so.
- `(L1)` `GlobalTheory.PointwiseBound.extension_at_zero` (6). Kind (4), real argument, written in `L10`(c)(ii): the weight `nPt` of `h ++ [(1,c)]` factors (`PBD.weight_product_append`); the last factor is `levW P (j+1) c`, up to a constant, except at the top level with $|c|^2\le\mathsf T\mathsf T'$, where the kernel vanishes (`PBD.rrTop_zero`). The pairing function $\varphi_0$ comes from the inherited (L2) identity. STATEMENT-READ: `extension_at_zero`, `PBD.weight_product_append`, `PBD.rrTop_zero`, `TBB.NP`, `TBB.nPt`, `C.nAux`, `KB.levW`. Before the context reset, the weight computation was also PROOF-READ against the `extension_at_zero` proof.
- `(L1)` `GlobalTheory.GivenXi.levelForm_cutoff_tendsto` (7). Kind (1) plus (6). PROOF-READ (first 13 lines): `levelForm_cutoff_tendsto (hΞ : B.XiExists) : Formalism.FourierDecayAlt.KB.FormLimit`, assembled from `levelForm_cutoff_tendsto_below` and `PBE.formLimit_top`. `KB.FormLimit` is the statement of `res:P8.S4.R07.L23`(iii), whose remaining leaf `PBE.sliceQ` is `rem:P8.S4.R07.ledger` (L1). Action: `L10`(c) cites `res:P8.S4.R07.L23`(iii).
- `(L2)` `GlobalTheory.HatNF.prod_hats_mul_multiplier` (4). Kind (4), written as `L12`(a),(b). Statements of `taylor_plus`, `taylor_minus` and `T.hatLetters_prod_mul_multiplier_leibniz` STATEMENT-READ, quoted:
  `∃ ts : List (ℕ × ℂ × List A), (∀ t ∈ ts, t.1 ≤ H.length * (r + 1) ∧ t.2.2.length = H.length ∧ ∀ h ∈ t.2.2, h ∈ hats L) ∧ ∀ m : ℕ → A, MulRel L m → ∀ q, H.prod * m q = (ts.map fun t => t.2.1 • (m (q + t.1) * t.2.2.prod)).sum`
  The Taylor-degree induction and the Vandermonde inversion were PROOF-READ before the context reset.
- `(L2)` `GlobalTheory.T.radialRaisingOperators_pointwiseAdjointPair` (28). Kind (4), written as `L13`(b),(c). PROOF-READ: `GlobalTheory.HatNF.RaiseAdj.ptAdj_SS` (lines 140-211; uses `ss_formula` at `Complex.I`, `normal_form_order_zero` for multiplication by functions of $\zeta$, `pairAt_t_adj_cpt'`, `triple`, `zeta_vanish`), `GlobalTheory.HatNF.RaiseFormula.ss_formula`, `GlobalTheory.HatNF.kappa_ptAdj_ptB` (uses `P5.kappaFibrePos`, `ev_adj`, `ev_le`). STATEMENT-READ: `zeta_vanish`, `doubleCoset_of_zeta_eq`, `normal_form_order_zero`, `NFx4.NO.nFOrder0OfParts`, `ev_le`, `ev_symm_of_nonneg`.
- `(L2)` `GlobalTheory.HatNF.hats_mem_nfSpan` (29). Kind (4), written as `L12`(c),(d). PROOF-READ: `GlobalTheory.HatNF.GenPlus.plus_hats_pass_generators` (lines 149-188, the case split over the generators of `bset`, using `hat_ζi`, `gen_ζi_R`, `gen_DD_A/R`, `gen_DbD_A/R`, `kappa_comm`, `ssn_rule`, `star_ssn_rule`). STATEMENT-READ: `hats_mul_bmon_mem_nfSpan`, `SpanMul.span_mul`, `Den.hat_den`, `r0_mem_nfSpan_basics`, `HatCommutators.rh_eq`/`rhv_eq`, `hatExp_exists_nodes`, `T.Ahat_mul_and_R0_mul_mem_nfSpan_hats`, `T.Ahatv_mul_and_R0v_mul_mem_nfSpan_hats`, `T.hatLetters_mem_normalFormProductSpan`. The four rules `P.gaugeConjugation` (RuleG), `P.shiftConjugation` (RuleD), `P.intertwinerConjugation` (RuleSS) and `R.PInv.ruleInv` were STATEMENT-READ, and each identity printed in `L12`(c) was checked by hand from the level-datum relations.
- `(L2)` `GlobalTheory.HatNF.word_mem_nfSpan` (33). Kind (4), written as `L12`(e). STATEMENT-READ: `T.wordOperator_column_mem_normalFormProductSpan` (quoted: `((ofWord L st w).F * TL.bTA L w) e e1 ∈ nfSpan d (hats d.L) w.length 0 w.length`), `word_mul_mem_nfSpan`, `LetterEntries.letterCol_mem`, `start_normalForm`, `WordL.word_l_shape`, `T.word_m_decomposition_self_adjoint`, `P.word_recursion`, `P.l_shape`. The start-frame and letter-column computations were PROOF-READ before the context reset.
- `(L2)` `GlobalTheory.HatNF.MulRelActual.mulRel_actual` (39). Kind (4), written as `L13`(d). PROOF-READ: `mulRel_actual` (lines 97-158), `GlobalTheory.HatNF.MulRelAlg.nab_rel` (lines 77-130; it is the argument printed: $G_0x(Y)Z=m\Sigma_{21}-\Sigma_{21}m$, then `eq_zero_of_blocks`, `proj_raising_sum_proj_eq_zero`, invertibility of $G_0x(Y)$). STATEMENT-READ: `MulCoord.euler_mul` (quoted: `pOp l (fun x => ((LE.ld q φ (Complex.normSq (∏ a, x a) * γ) : ℝ) : ℂ) • f x) c =`), `MulCoord.mul_coord`, `nf_t_mul_mulG` (quoted: `X.t Y 1 0 * W q = W q * X.t Y 1 0 - X.fn 2 * X.fn 5 * W (q + 1) * X.t Y 1 1`), `MulRelActual.commute_of_ptAdj`, `MulRelAlg.mulRel_of_entries`, `T.radialMultipliers_satisfy_normalForm_relations`.
- `(L2)` `L13`(a): `GlobalTheory.HatNF.hatHyp_and_tie_of_isNF` and `GlobalTheory.HatNF.kappa_commute_of_qq` (the latter PROOF-READ: Lagrange interpolation at a separating real $Y_0$ from `P5.Kfp.sep_real`, with `kappa_aeval`). STATEMENT-READ: `P.actual_algebra_facts : TL.ActualAlg`, `P5.HerA.star_site_ops`, `P5.IsData`, `Q.IsActualLevel`, `M.sgn` (quoted: `def sgn (l : ℕ) : ℂ := (-1) ^ (P.k - l)`).
- `(L2)` the four lifts `GlobalTheory.HatNF.polyLift_ahat` (54), `GlobalTheory.MirrorToda.polyLift_ahatv` (31), `GlobalTheory.HatNF.LiftR.polyLift_rh` (50) and `GlobalTheory.HatNF.MirrorLift.lift_regular` (67). Kind (5), still open, kept as the single narrowed Ledger item under `GlobalTheory.HatNF.basicLiftAll_zero` (228). PROOF-READ (first 33 lines): `polyLift_ahatv`, which goes through `MinorPoly.minor_polyOp`, `cell_radial`, `jf_aav`, `C3.AAvop` and `bessel_function_finite_class`. A full account needs the quantum-minor differential operators on $G$ and the radial picture of Bessel transforms, a separate block of about 200 declarations.

INFERRED: two facts are taken from the proof of `res:P8.S4.R21.L7` and the formalization (`P5.Kfp.sep_real`) without re-reading the paper proof: the $\rho_i$ of a type are pairwise distinct, and the values $x_\rho(Y_0)$ separate types for some real $Y_0$. These are used in `L13`(a),(c).

## DELEGATED TO THE FORMALIZATION (fourth pass)

52. `GlobalTheory.HatTaylorPlus.Deg.mul`, `deg_Ahat`, `forwardTaylorDegree_plusHatR`, `taylor_plus`, `HatNF.TaylorMinus.taylor_minus`, `vecPoly_mem_span_values`: STATEMENT-READ. These are the bookkeeping of the Taylor-degree induction and the Vandermonde inversion in `L12`(a),(b); the argument is printed.
53. `Formalism.FourierDecayAlt.P.gaugeConjugation`, `P.shiftConjugation`, `P.intertwinerConjugation`, `R.PInv.ruleInv`: STATEMENT-READ, with each identity checked by hand from the level-datum relations. These are the four conjugation rules in `L12`(c), each stated in one sentence with its derivation.
54. `GlobalTheory.HatNF.Den.hat_den`, `hats_mul_bmon_mem_nfSpan`, `GenPlus.plus_hats_pass_generators` (PROOF-READ), `T.Ahatv_mul_and_R0v_mul_mem_nfSpan_hats`, `SpanMul.span_mul`: the generator-by-generator case analysis and the span bookkeeping in `L12`(c).
55. `GlobalTheory.HatNF.HatCommutators.rh_eq`, `rhv_eq`, `r0_mem_nfSpan_basics`, `hatExp_exists_nodes`, `hats_mem_nfSpan`: STATEMENT-READ. These are the identities and the interpolation in `L12`(d).
56. `Formalism.FourierDecayAlt.P.word_recursion`, `P.l_shape`, `GlobalTheory.HatNF.start_normalForm`, `WordL.word_l_shape`, `T.word_m_decomposition_self_adjoint`, `LetterEntries.letterCol_mem`, `word_mul_mem_nfSpan`, `word_mem_nfSpan`: STATEMENT-READ. These are the frame and letter-column computations in `L12`(e).
57. `GlobalTheory.HatNF.hatHyp_and_tie_of_isNF`, `kappa_commute_of_qq` (PROOF-READ), `P.actual_algebra_facts`, `P5.HerA.star_site_ops`: the verification of (NF) and comparability in `L13`(a).
58. `GlobalTheory.HatNF.kappa_ptAdj_ptB` (PROOF-READ), `ev_symm_of_nonneg`, `ev_le`: polarization and idempotent bound in `L13`(b).
59. `Formalism.FourierDecayAlt.P.actual_zeta_smooth_alt`, `P.NFx4.NO.nFOrder0OfParts`, `P.normal_form_order_zero`, `GlobalTheory.HatNF.RaiseFormula.ss_formula` (PROOF-READ), `RaiseAdj.triple`, `doubleCoset_of_zeta_eq`, `ZetaVanish.zeta_vanish`, `RaiseAdj.ptAdj_SS` (PROOF-READ): the three steps of `L13`(c). The measure-theoretic localisation in `zeta_vanish` is given in outline: continuity, a bump function, positivity of Haar measure on open sets.
60. `GlobalTheory.HatNF.MulCoord.euler_mul`, `mul_coord`, `MulRelActual.commute_of_ptAdj`, `nf_t_mul_mulG`, `MulRelAlg.nab_rel` (PROOF-READ), `mulRel_of_entries`, `mulRel_actual` (PROOF-READ): `L13`(d).
61. `Formalism.FourierDecayAlt.P.PBD.weight_product_append`, `P.PBD.rrTop_zero`, `GlobalTheory.PointwiseBound.extension_at_zero`: STATEMENT-READ. This is the weight factorisation in `L10`(c)(ii).

## CLOSURE (fourth pass, 9 Dec 2026), run 2

Run 2 of the fourth pass closes the one narrowed item that run 1 left in `rem:P8.S4.R31.ledger`: the four polynomial lifts of Step 2 of the proof of `res:P8.S4.R31.L11`, entry `GlobalTheory.HatNF.basicLiftAll_zero` (228). Proof term, pasted from `rhq.py src`:
  `theorem basicLiftAll_zero : BasicLiftAll (fun _ => 0) := by`
  `· exact mem_nfSpan_zero_zero_one_of_mem d _ (h ▸ GlobalTheory.T.exists_polyDiffOp_radialPart_eq_shiftedOperator Wp Wq P Bs X μ L st l0 d hD hN y)`
The four `T.` statements are one-line wrappers of `HatNF.polyLift_ahat`, `MirrorToda.polyLift_ahatv`, `HatNF.LiftR.polyLift_rh` and `HatNF.MirrorLift.polyLift_rhv`. The lift predicate (definition, pasted):
  `∃ Θ : B.DiffOp P.k P.r Wp Wq, Formalism.FourierDecayAlt.P.CutMP.PolyOp o κ Θ ∧ TL.RadIs P Bs Θ a.1`
with `TL.RadIs`: `∀ F, KB.CptCoef Bs F → ∀ Φ, Top.IsRadOf P Bs Φ F → Top.IsRadOf P Bs (T Φ) (B.opApply Dop F)` and `Top.IsRadOf`: `(Φ : Q.Fn P.k P.r (Wq →L[ℂ] Wp)) x.1 x.2 = Q.resG P.k P.r (Fin.last P.r) (B.JF Bs F) x.1 x.2` on `Q.DomR`. These are rendered in the new paragraph "Polynomial lifts of the basic operators" (radial image, polynomial differential operator, polynomial lift).

The four entry points were written out in full, smallest first, as five new lemmas placed between `L13` and `L11`:

- `res:P8.S4.R31.L14` (lifting principle). PROOF-READ: `GlobalTheory.HatNF.SmoothLift.opApply_JF` (lines 16-68) and `GlobalTheory.HatNF.SmoothLift.polyLift_of_smooth_comm` (lines 70-90); hypothesis pasted: `(hres : ∀ J ∈ Q.FFl P.k P.r Bs.z Bs.z' Bs.π Bs.π' 0 (Q.OmPlus P.k P.r Bs.z Bs.z'),`. STATEMENT-READ: `JF.JWords` (= `res:P8.S4.R27.L8`(ii), pasted: `B.dLR u v (B.JF D F) g =`), `JF.TransportedAlt` (pasted: `((2 * r + k + 1 : ℕ) : ℝ) ^ 2 < (A - 6 * (r : ℝ) * (m : ℝ)) / (9 * ((r : ℝ) + 1))`, i.e. Th(A,m)), `P.JFxG.thr_big`, `TL.CptFacts`, `JC.JFInFF`, `JC.NiceCoef`, `KB.CptCoef`, `Q.OmPlus`, `JF.Om`, `B.GPos`, `Q.FFl`, `P.WordIntegralScaling.rw_scale` (PROOF-READ, 5 lines). Kind (4).
- `res:P8.S4.R31.L15` (Toda operators on the big cell). PROOF-READ: `GlobalTheory.HatNF.TodaLift.ahat_apply` (lines 259-317), `res_mn_succ` (109-158), `res_ap_torus` (78-98), `res_AAop` (159-185), `pref_succ`, `prod_c_apply`, `qminor_commute`, `mn_zero`, `mn_one`; `GlobalTheory.MirrorToda.cell_radial` (524-580), `aav_cell` (490-520), `la_step` (414-465), `la_torus`, `chain_mirror` (350-390), `quantumMinor_mirror` (477-485), `mq_zero`, `mq_one`, `gauge_bar` (149-177), `cell_inv_vec`, `drb_apply`, `radial_chain` (statement and first 14 lines), `tm_emir`, `mirror_apply_block`; `Formalism.FourierDecayAlt.P.SignAntidiagonal.chain_first_identity` (first 95 of 99 lines). STATEMENT-READ: `C3.LastColumnChain`, `C3.RightRuleFn`, `C3.LeftRuleBig`, `C3.InNp`, `C3.dpsiP`, `Q.ExpLastCol`, `Q.ExpFirstRow`, `REAL.QSkewRow`, `P.LevelPointCoordinates.RuleOfEq`, `HatNF.CellRules.left_rule`, `torus_rule`, `row_es`, `MirrorToda.left_star` (PROOF-READ, lines 32-92), `torus_star`, `P.PBG.Emir_gl`, `Q.LeftEq`, `Q.RightEq`, `Q.SmoothLev`, `Q.IsActualLevel`, `Q.resG`, `Q.mdim`, `QuantumDeterminants.pOp`, `pbOp`. Pasted conclusions: `resG k r (Fin.last r) (C3.AAop k r r le_rfl (Y + ((2 * r + k : ℕ) : ℂ) / 2) J) x.1 x.2 := by` and `resG k r (Fin.last r) (AAvop k r r le_rfl (Y - ((2 * r + k : ℕ) : ℂ) / 2) J) c g := by`. The conjugation identities in rule (L) and the torus substitutions in rule (T) were also checked by hand. Kind (4).
- `res:P8.S4.R31.L16` (lifts of the hats). PROOF-READ: `GlobalTheory.HatNF.polyLift_ahat` (328-346), `GlobalTheory.MirrorToda.polyLift_ahatv` (720-753), `jf_aav` (660-689), `qminor_jf` (592-659), `coefV`, `coefV_poly`, `HatNF.TodaLift.exists_polyOp_AAop` (204-222), `isPolyDeg_pluecker`, `Formalism.FourierDecayAlt.P.PBG.rho_AA` (789-822). STATEMENT-READ: `HatNF.MinorPoly.minor_polyOp`, `C3.OperatorsCommuteTranslations` (the Cauchy-Binet invariance; argued in the proof of `res:P8.S4.R27.L20`(i)), `P.Qx3.uh_inv_eq`, `P.Qx8.JF_congr`, `C3.AAop`, `C3.AAvop`, `C3.keyS`, `C3.sR`, `C3.xR`. Kind (4).
- `res:P8.S4.R31.L17` (leading coefficients of conjugated Capelli operators). PROOF-READ: `GlobalTheory.HatNF.LiftR.group_identity` (578-646), `GlobalTheory.CapelliLead.lead_conj_qdet` (261-288), `lead_std` (152-249), `conj_pow`, `conj_prod`, `der_det_col`, `der_det_zero`, `pt_ofFn`, `pt_sum`, `alt_average`, `exists_completion`; `GlobalTheory.HatNF.MirrorLift.group_identity` (202-303), `row_mul_det` (157-183), `coef`, `coef_poly`; `GlobalTheory.CapelliTop.top_coefficient` (93-135), `GlobalTheory.ScalarColsMinor.antisym_prod_eq_sum_qminor` (93-115). STATEMENT-READ: `T.capelliDet_conjugate_top_coefficient`, `T.antisym_prod_eq_sum_quantumMinor`, `T.exists_dual_matrix_frame_fvec`, `LiftR.inv_leibniz`, `flag_cov_indep`, `star_zhat` (name), `dBar`, `dBar_ne` (PROOF-READ), `invL_pd`, `TL.PT`, `TL.PT.lag` (PROOF-READ), `F7.lagCo` (pasted: `def lagCo {d : ℕ} (y : Fin (d + 1) → ℝ) (j : Fin (d + 1)) : ℝ := ∏ i ∈ univ.erase j, (y j - y i)⁻¹`), `Q.uC`, `Q.CV`. Statement (a) pasted from `group_identity`:
  `∑ s : Fin (r + 2), ((F7.lagCo (fun j : Fin (r + 2) => ((j : ℕ) : ℝ)) s : ℝ) : ℂ) •`
  `dBar k r z z' g ^ (r + 1 - (s : ℕ)) • CV k r Y (fun x => dBar k r z z' x ^ (s : ℕ) • F x) g =`
  `dBar k r z z' g ^ r • ∑ i, co i g • qminorOp (EabH (Hpk k r)) (a i) (b i) (uC k r 0 Y) F g`
  Kind (4).
- `res:P8.S4.R31.L18` (lifts of rh and rh^vee). PROOF-READ: `GlobalTheory.HatNF.LiftR.polyLift_rh` (805-842), `db_pow_rh` (758-800), `b_top` (352-391), `nf_zetab` (304-351), `radOp_cap` (735-757), `radOp_db_pow`, `mulAt_db_pow`, `jf_dBar_pow`, `RadOp.mul/add/smul`, `radOp_sum`; `GlobalTheory.HatNF.MirrorLift.polyLift_rhv` (537-580), `lift_regular` (432-534), `rad_cap` (376-402), `act_fns`, `jf_mul_det`, `jf_sum`, `cpt_cap`, `cpt_mul`, `dZ_ne`, `dZ_eq`; `GlobalTheory.RhvPoly.rhv_mem_of_infinite` (161-204). STATEMENT-READ: `TL.BFromCap` (pasted second half: `bM L st Y = -∑ s : Fin (r + 2), ((F7.lagCo (fun j : Fin (r + 2) => ((j : ℕ) : ℝ)) s : ℝ) : ℂ) •`), `TL.CapConj`, `TL.ZetaQQ`, `TL.ptM` (pasted: `PT r (fun s => L.Avr (Y - s)) (algebraMap ℂ A ((-1) ^ r)) ∧ PT r (fun s => L.Bvr (Y - s)) 0`), `TL.ptP`, `TL.AHyp`, `TL.cst`, `TL.ActualAlg` (pasted: `AHyp L st ∧ (∀ Y : ℂ, star Y = Y → P5.QQi L st 0 Y 0 0 = cst L st Y) ∧`), `P.JCx2.rma_QQi`, `P.JCx2.rma_sandw`, `P.JCx2.bcGood_tL`, `Q.ChainAll`, `P.chain_recursion_all_levels` (pasted: `theorem chain_recursion_all_levels : Formalism.FourierDecayAlt.Q.ChainAll := qx_chainAllBoth.1`), `P.TLB.op_zero_off`, `T.quantumMinor_sum_polynomialOperator`, `T.rightOperatorDual_mem_of_infinite`. Statement (a) pasted from `db_pow_rh`:
  `L.Db ^ P.r * rh d y = (M.sgn P l0 * (-1) ^ P.r) • ∑ s : Fin (P.r + 2),`
  Kind (4), except one step, kind (6): the chain recursion in (b).

Per item of `rem:P8.S4.R31.ledger` as left by run 1:
- `GlobalTheory.MirrorToda.polyLift_ahatv` (31): kind (4); written in `L15`(ii), `L16`.
- `GlobalTheory.HatNF.LiftR.polyLift_rh` (50): kind (4); written in `L17`(a), `L18`(a)-(c). One step, the chain recursion `P.chain_recursion_all_levels` (= `qx_chainAllBoth.1`), is kind (6): it is the Lean declaration behind item (3) of `rem:P8.S4.R27.L2.ledger` in `P8_S4_d.tex`, which that file lists as not derived. The remark now says so in one sentence, item (I2).
- `GlobalTheory.HatNF.polyLift_ahat` (54): kind (4); written in `L14`, `L15`(i), `L16`.
- `GlobalTheory.HatNF.MirrorLift.lift_regular` (67), with `polyLift_rhv` (82): kind (4); written in `L17`(b), `L18`(b),(c), with the same kind (6) step.
- The assembly `basicLiftAll_zero`: Step 2 of `L11` rewritten. It cites `L16` and `L18`(c), and `mem_nfSpan_zero_zero_one_of_mem` (STATEMENT-READ).

Sentences rewritten (kind B): the "Origin" sentence before (A) of the proof of `res:P8.S4.R31`, the parenthesis at the start of the proof of (E), and the last sentence of the proof of (E). They no longer refer to an open item of this unit. `rem:P8.S4.R31.ledger` is rewritten. It now holds only the two inherited items (I1) (`rem:P8.S4.R07.ledger` (L1)-(L4), unchanged from run 1) and (I2) (item (3) of `rem:P8.S4.R27.L2.ledger`). That label is not in `label_index.tsv` (dated 7 Dec), so it is named in `\texttt` next to `\cref{res:P8.S4.R27.L2}`, not cited by `\cref`.

Statements: `L14` to `L18` are new; no existing printed statement was changed. `L16` states a correctly proved stronger form: the lifts have order and degree $\le r$ (the `PolyOp r r` from `minor_polyOp` with `isPolyDeg_pluecker`/`coefV_poly`, before `pd_mono`), and it names the lifting operators. In `L17`(b), `w` is existential as in the Lean (the proof gives $w=u-(r+1)$). In `L18`(a),(b) `P5.QQi L st 0 y 0 0` is replaced by $c_{\rm st}(y)$ for real $y$, which is `actual_algebra_facts` (2nd component). `L18`(b) is stated for real $y$ only, a weaker form of `rad_cap` (all complex $Y$), and it is all that is used.

Editorial: two raw U+2014 characters (in the proof of `res:P8.S4.R31.L3`, from an earlier pass) were replaced by `---`, so the file is now ASCII. The overfull boxes created by the new text were removed by splitting displays (multline/align) and shortening one inline formula.

Build: `build_section.py ... --name P8_S4_g_close4`: OK, 70 pages (59 after run 1), 0 undefined control sequences, 0 multiply defined labels; overfull boxes > 10pt: 2, both from before this pass (lines 152 and 241). Every undefined reference is a label of another file present in `label_index.tsv`, except `eq:P8.S4.R21.zjet`. That label was already used before this run and is defined in `P8_S4_c.tex`. The 107 Lean names of the new block were all found by `rhq.py sig`.

## DELEGATED TO THE FORMALIZATION (fourth pass, run 2)

62. `Formalism.FourierDecayAlt.P.WordIntegralScaling.rw_scale` (PROOF-READ): rescaling letters to unit words in `L14`(a).
63. `Formalism.FourierDecayAlt.P.rewrite_rho_action`, `P.jacquet_derivative_formula` (STATEMENT-READ, = `res:P8.S4.R27.L8`(ii)): chain rule for $\rho_{\mathbf p}$ and differentiation under the Bessel integral, cited in `L14`(a).
64. `Formalism.FourierDecayAlt.P.compact_support_facts`, `P.bessel_function_finite_class`, `P.TLB.wCell_gv`, `P5.Rad.wCell_mem_omPlus`, `P.JCx2.rma_isDom_omPlus` (STATEMENT-READ): a compactly supported regular coefficient is in every decay class; cell points of `DomR` lie in $G\cap\Omega$; $\Omega$ is $N_r$-stable. Routine.
65. `Formalism.FourierDecayAlt.P.rule_of_eq`, `HatNF.TodaLift.leftEq_adjoin` (STATEMENT-READ): differentiation of the right equation along root vectors, and stability of the left equation under right-invariant operators (rules (R), (L) of `L15`).
66. `HatNF.CellRules.left_rule`, `torus_rule`, `row_es`, `MirrorToda.left_star` (PROOF-READ), `torus_star`, `cell_inv_vec` (PROOF-READ): the conjugation and torus computations at the cell point, whose mechanism is printed in `L15` Step 1.
67. `Formalism.FourierDecayAlt.P.expansion_last_column`, `P.expansion_first_line`, `Formalism.REAL.quantumMinorRowSkew_holds`, `HatNF.TodaLift.qminor_commute`, `P.PBG.Emir_gl`, `MirrorToda.mirror_apply_block`, `MirrorToda.quantumMinor_mirror` (STATEMENT-READ): column/row expansions, row antisymmetry, commutation and reflection duality of quantum minors under the $\mathfrak{gl}_N$ relations. The formalization proves them; they are standard properties of quantum minors.
68. `HatNF.TodaLift.pref_succ`, `prod_c_apply`, `res_AAop`, `MirrorToda.radial_chain`, `drb_apply`, `gauge_bar`, `la_torus`, `aav_cell` (PROOF-READ): site-matrix recursions, action of $D_r,\bar D_r$ and of the weight on the radial side, and evaluation of the coefficients of $\operatorname{AA}_r,\operatorname{AA}^\vee_r$ at a cell point (`L15` Steps 3, 4).
69. `HatNF.MinorPoly.minor_polyOp`, `T.quantumMinor_sum_polynomialOperator`, `HatNF.TodaLift.isPolyDeg_pluecker`, `exists_polyOp_AAop`, `MirrorToda.coefV_poly`, `HatNF.MirrorLift.coef_poly`, `LiftR.invL_pd`, `P.Qx3.uh_inv_eq` (STATEMENT-READ): expansion of quantum minors into words of right derivatives, and polynomiality of the coefficients (`L16`, `L17`, `L18`(c)).
70. `Formalism.FourierDecayAlt.P.Qx8.JF_congr`, `MirrorToda.qminor_jf`, `jf_aav` (PROOF-READ): the Bessel transform depends only on values on $G$, and commutes with $\operatorname{AA}^\vee_r$ by the argument of `L14`(a) (`L16`).
71. `GlobalTheory.CapelliLead.conj_pow`, `der_det_col`, `pt_ofFn`, `pt_sum`, `alt_average`, `exists_completion`, `Formalism.FourierDecayAlt.TL.PT.lag` (PROOF-READ): the algebraic bookkeeping of `L17`(a) (conjugation formula, polynomiality in $t$, block averaging, basis completion, Lagrange extraction). The argument itself is printed.
72. `HatNF.LiftR.inv_leibniz`, `flag_cov_indep`, `star_zhat`, `dBar_ne`, `HatNF.MirrorLift.row_mul_det` (PROOF-READ), `T.exists_dual_matrix_frame_fvec`, `GlobalTheory.CapelliTop.top_coefficient` (PROOF-READ), `ScalarColsMinor.antisym_prod_eq_sum_qminor` (PROOF-READ): the Leibniz rules and frames of `L17`(a),(b).
73. `HatNF.LiftR.nf_zetab` (PROOF-READ), `TL.ptM`, `TL.ptP`, `TL.capConj`, `TL.bFromCap` (STATEMENT-READ; also cited in the proof of `res:P8.S4.R07.L20`(iii)(a)), `P.actual_algebra_facts`: the $\bar\zeta$- and $\zeta$-commutation rules of the transfer entries, degrees in $t$ of the site products, and the conjugation formulas, all printed in `L18`(a),(c).
74. `HatNF.LiftR.radOp_sum`, `radOp_db_pow`, `mulAt_db_pow`, `jf_dBar_pow`, `MirrorLift.act_fns`, `jf_mul_det`, `dZ_ne`, `P.TLB.op_zero_off`, `P.JCx2.rma_QQi`, `P.JCx2.bcGood_tL` (= `res:P8.S4.R27.L8`(iii)): radial action of $D,\bar D$, invariance of $D_{r+1}$ under $s_{\mathbf p}^{-1}\cdot s'_{\mathbf p}$, locality, and the closure of radial images under sums and products (`L18`(b),(c)).
75. `GlobalTheory.T.rightOperatorDual_mem_of_infinite`, `RhvPoly.rhv_mem_of_infinite` (PROOF-READ): a polynomial map into a quotient vector space with infinitely many zeros vanishes (`L18`(c)).

## REFEREE 4 (independent referee, 9 Dec 2026)

Scope: `res:P8.S4.R31.L2` (proof), `L7`, `L8`, `L9`, `L10`, `L11`, `L12`, `L13`, `L14`, `L15`, `L16`, `L17`, `L18`, `rem:P8.S4.R31.read`, and `rem:P8.S4.R31.ledger`. Every Lean declaration below was read with `rhq.py sig`/`src` or `rhx.py deps/kids/users` in this run.

1. `res:P8.S4.R31.L7`. STATEMENT-READ: `GlobalTheory.T.capelliEigenfunction_pow_smul_comp_polyFamily_eigenSum`, `GlobalTheory.levelZero_energy_le_of_eigen_sum`, `GlobalTheory.T.levelZeroEnergyBound_decayingCasimirEigenfunction`; unfolded `Formalism.FourierDecayAlt.U.IsPolyDeg`, `C7.principalHermitianLattice` (the word acts by `w.foldr (fun a H => s • CV a.2 H) F`), `P.CutBP.LimBd`, `P.CutBP2.fpmSh`, `P.CutBP2.shP`, `P.TBBx4.fpm`, `GlobalTheory.HCXi.BesselXiIntegrable` (= `B.XiExists`), `TBB.AdmW`, `TBB.normC`. Verdict EXACT. Proof: checked the Laplace/commutator computation of Step 1 (including the shifted eigenvalue $\prod_{t}(u+\mu_t+\delta_{ts})$), the right-derivative rules for $g_{ic}$ and $(g^{-1})_{cj}$, and the block-diagonal Gram argument of (b). SOUND. No change.
2. `res:P8.S4.R31.L8`. STATEMENT-READ: `GlobalTheory.WigSh.exists_shifted_types_lower_bound`, `WigSh.WigMap`, `WigSh.AmapsShExists`, `P.CutBP2.AmapsSh`, `WigSh.ShiftExists`, `TBB.Gp`, `TBB.Tq` (= $T_{z'}$); PROOF-READ: `wignerShiftedPlacesExist_proof.shiftExists_of`, `WithRightAction.exists_place_other_right_type` (its $C_b$ is that of `P.top_lift_exists`, i.e. `res:P8.S4.R07.L18`(ii)). Finding: in (b) the Lean root `AmapsShExists` quantifies over arbitrary first type sequences `up`, `um` of the shifted places; the printed (b) wrote $P^\pm=(k,r_S,\mathsf T,\mathsf T',\mathbf u^\pm,\mathbf u'^\pm)$, which read with the shifted $\mathbf u^\pm$ of (a) makes (b) vacuous for $N_0>0$ (the shared $\pi$ has type $\mathbf u$) and breaks the use of (b) in the proof of (c), where the first sequence is $\mathbf u$. DEVIATION. Changed: (b) now reads $P^\pm=(k,r_S,\mathsf T,\mathsf T',\mathbf u_\pm,\mathbf u'^\pm)$ "for arbitrary real sequences $\mathbf u_\pm$". Proof SOUND (re-checked the Wigner-weight lower bound and $\langle\omega(g),\omega(g)\rangle_H=\mathcal G(g)/T_{z'}$; minor: the parenthetical count of indices in Step 2 says $a$ appears once, it appears twice for $0<a<n$, harmless as $d_a=1$).
3. `res:P8.S4.R31.L9`. STATEMENT-READ: `P.lemma_s_of_parts` (= `TBB.LemmaSOfSteps`), `P.corSOfLemmaS_statement` (= `TBB.CorSOfLemmaS`), `TBB.PosAt`, `HeadContinuityAtZero`, `KernelFourierIntegralBound`, `KernelArgumentHypothesisScalar`, `BlockGrowthBound`, `LemmaS`, `CorS`, `TBB.StepUp`; `GlobalTheory.JetBoundShifted.main`, `P.CutBP2.NormAtSh`, `P.CutBP2.NormAtShOfAmaps`, `TBB.TTp`, `TBB.PtBound`, `TBB.RegularityBoundBigCell`, `TBB.ThmBpAt`. PROOF-READ: `P.TBBx1.lemmaSOfSteps` (witness `max (3/π) Cu`), `P.TBBx1.stepUp` (witness `40.5/π`), `GlobalTheory.JetConstSq.main` (witness `40 + CΛ + C₂ + 2*C₃*(C₀+9)`). (b) is the composition of `normaliser_across_places` with `JetBoundShifted.main`. EXACT (explicit $C_2$, $C_4$: correctly proved stronger form). Proof SOUND (re-did the Plancherel factor $\pi^{-2}$, $\int\min(1,(\Lambda/\abs s)^3)=3\pi\Lambda^2$, and the exponent bookkeeping for $C_4$).
4. `res:P8.S4.R31.L2` (proof only). Read the new Step 4(i) against the printed `res:P8.S4.R27.L14`(ii)(1)--(2) (convention $\hat w(x)=\int w(\tau)e^{i\tau x}d\tau$) and `BetaInfA.fubini_cf`, `betaInf_eq_of`. SOUND.
5. `res:P8.S4.R31.L10`. STATEMENT-READ: `GlobalTheory.T.bigCell_integral_topDensity_eq_levelZero`, `GlobalTheory.T.latticeSum_of_compactCoefficient_positivity`, `GlobalTheory.PointwiseBoundDecay.main` (PROOF-READ: its $C_2$ is the witness of `lemma_s_of_parts`, i.e. $40.5/\pi$, and (A) is discharged inside by `P.exists_auxiliary_xi`), `P5.ThmPActualCpt`, `C6.IsCut0`, `KB.CptCoef`, `D.cutF`, `P.CutBP.apx`, `P.CutBP.cutN`, `P.CutBP.LimEvT`, `P.TBBx5.WaveGrid`, `P.TBBx5.LiftGrid`, `P.TBBx5.GridOK`. Verdict EXACT (the extra hypothesis (A) in (b), (c) is harmless). PROOF-READ: `GlobalTheory.planeWave_bound_of_xiExists`, `GlobalTheory.planeWave_grid_bound_lemma` (uses `P.degree_of_plane_wave` = `KB.DegWave` directly), `GlobalTheory.shiftedPairing_bound_lemma_4`, `GlobalTheory.PointwiseBound.waveIsometry_of_radial` (statement `KB.VIsoCpt`, the statement of `P.vector_isomorphism_compact_support`), `GlobalTheory.WeightedFormPos.posAt_of_cptCoef_of_xiExists` (calls `P.slice_compact_support_coefficient`), `rhx.py users P.slice_compact_support_coefficient` (29 users in the cone, among them `LatticeGerm.latticeSum_of_cptCoef`, `np_psd`, `shiftedPairing_bound_lemma_4`, `LiftBoundCpt.slice_cv`, `CptBesselPairing.radHead_of_cpt`, `planeWave_top`, `planeWave_below`), `rhx.py kids LatticeGerm.germAtPD_of_cptCoef` (55 dom: `rate_top` 6, `rate_low` 4, `exists_pd_of_germData` 4, `np_psd`), `rhx.py deps LatticeGerm.rate_low` (applies `P.germ_at_place`), `rhx.py deps LatticeGerm.top_core` (applies `P.phi_zero_hermitian_curvature`, `GermRateSplit.vec_om`, `GermRateSplit.rho_bound`), compared `LatticeGerm.top_core` with `P.GermRateSplit.top_core` (same bound, single place vs Hida setting), compared `CptBesselPairing.planeWave_formula` with `PBO.pStd_cpt_of_parts` (identical statements). Findings: (i) the list of inherited inputs at the beginning of the proof omitted the degree of the plane wave, the vector isomorphism (both item (L2) of `rem:P8.S4.R07.ledger`) and the compact-support slice regularity (item (L6) there), all used; MAJOR, repaired in the text. (ii) In (b) the germ data at a single place ($U(x)$, $A(x)$, block positivity, limits, and the top-level $O(\abs x^{-1})$ vector-sum bound `LatticeGerm.top_core`) are asserted with pointers but not derived, and the top-level bound is a single-place copy, not the upstream declaration; MAJOR, OPEN: recorded as item (L1) of `rem:P8.S4.R31.ledger` and flagged in the text of (b). Changed: first paragraph of the proof, one sentence added in (b), one clause in (c)(i).
6. `res:P8.S4.R31.L11`. STATEMENT-READ: `GlobalTheory.T.wordBound_compactSupportCoefficients`, `HatNF.BasicLiftAll`, `HatNF.WordBound`, `HatNF.basicLiftAll_zero`. EXACT (the $a=0$ instance). Proof SOUND; it obtains $d$ from `P.normal_form_actual` (`res:P8.S4.R27.L18`(ii)), whose open steps are item (1) of `rem:P8.S4.R27.L2.ledger`: added as (I3) of the Ledger.
7. `res:P8.S4.R31.L12`. STATEMENT-READ: `HatTaylorPlus.taylor_plus`, `HatNF.TaylorMinus.taylor_minus`, `HatNF.prod_hats_mul_multiplier`, `HatNF.Den.hat_den`, `HatNF.hats_mul_bmon_mem_nfSpan`, `HatNF.SpanMul.span_mul`, `T.normalFormProductSpan_left_mul_closed`, `HatNF.hats_mem_nfSpan` (PROOF-READ), `HatNF.word_mem_nfSpan`; unfolded `HatNF.HatHyp`, `MulRel`, `hats`, `bset`, `bmon`, `ssn`, `nfSpan`, `basics`, `rh`, `rhv`, `SameFns`, `Comparison₂`, `Q.NFData`, `Q.NFData.Rel`, `Q.NFData.QQ`, `weightedSumBis`, `S12`, `Q.NFData.x`, `Fr.IsStarLevel`, `TL.gI`, `TL.siteOps`, `M.Up`, `R.LevelData.l0/m0/Ahat/R0/Ahatv/R0v/Di`. EXACT. Proof SOUND (re-did the Taylor coefficients of $l_0,m_0$, the rule $(\mathrm R_D)$ including the $T_L\bar D_rD^{-1}\widehat A$ term, $(\mathrm R_{\rm inv})$, $GD^{-2}=\bar DD^{-1}-T_L\bar DD^{-1}\bar\zeta^{-1}\zeta^{-1}$, and the identity for $\mathrm{rh}(y)$).
8. `res:P8.S4.R31.L13`. STATEMENT-READ: `HatNF.hatHyp_and_tie_of_isNF`, `HatNF.kappa_ptAdj_ptB`, `HatNF.RaiseAdj.ptAdj_SS`, `HatNF.MulRelActual.mulRel_actual`, `HatNF.IsNF`, `PtAdj`, `PtB`, `IsMulG`, `gR`, `LE.SmoothLog`, `LE.ld`, `M.sgn`. EXACT ((b) gives the explicit constant $\sum_\rho\abs{f(\rho)}$, a correctly proved stronger form of `PtB`). Proof SOUND (re-did the block computations of (c) Step 1 and the identity $G_0x(Y)Z=m_q\Sigma_{21}-\Sigma_{21}m_q$ of (d)). Minor: the choice of $Y_0$ with distinct $x_\rho(Y_0)$ cites the proof of `res:P8.S4.R21.L7`.
9. `res:P8.S4.R31.L14`. STATEMENT-READ: `HatNF.SmoothLift.opApply_JF`, `HatNF.SmoothLift.polyLift_of_smooth_comm`, `HatNF.PolyLift`, `TL.RadIs`, `Top.IsRadOf`, `P.CutMP.PolyOp`, `JF.TransportedAlt` ($N^2<(\mathsf A-6rm)/(9(r+1))$). EXACT; proof SOUND.
10. `res:P8.S4.R31.L15`. STATEMENT-READ: `HatNF.TodaLift.ahat_apply`, `MirrorToda.cell_radial`, `C3.AAop`, root `herm` (linear in the first argument). EXACT ((i) is stated for any $L'$ sharing site operators, functions and number with an actual level datum, which is immediate since the hats only involve these). Proof SOUND at the level checked (recursions of Steps 2--4; the constants of (L), (T) were not recomputed).
11. `res:P8.S4.R31.L16`. STATEMENT-READ: `HatNF.polyLift_ahat`, `MirrorToda.polyLift_ahatv`. EXACT (the printed order/degree $\le r$ is a stronger form, proved in the text). Proof SOUND (minor: the invariance cites "the argument of the proof of" `res:P8.S4.R27.L20`(i)).
12. `res:P8.S4.R31.L17`. STATEMENT-READ: `HatNF.LiftR.group_identity`, `HatNF.MirrorLift.group_identity`, `HatNF.MirrorLift.coef_poly` (degree $r+1+(r+k)=N$), `Q.uC` ($u=Y+(N-1)/2$ at level 0). EXACT; proof SOUND.
13. `res:P8.S4.R31.L18`. STATEMENT-READ: `HatNF.LiftR.polyLift_rh`, `HatNF.MirrorLift.polyLift_rhv`, `HatNF.LiftR.db_pow_rh`, `HatNF.LiftR.radOp_cap`; PROOF-READ `P.chain_recursion_all_levels` (`qx_chainAllBoth.1`). EXACT. Proof SOUND (re-did $Q^{\rm nf}_{11}\bar\zeta=\bar\zeta Q^{\rm nf}_{11}+Q^{\rm nf}_{21}$, $\chi(n_P(Y,0))=n_P(Y,0)+b^+(Y)$, the $t^{r+1}$ coefficient, and $\mathrm{rh}=s_0\bar Db^+$, $\mathrm{rh}^\vee=s_0Db^-$); (b) rests on (I2).
14. `rem:P8.S4.R31.read`. Not changed in pass 4. Verified that `res:P8.S5.R14.L4`(a) is (I), `res:P8.S5.R14.L6`(a) is the one-Bessel-torus identity with constant 100, and that `res:P6.S6.R43d` has the threshold $120N^3$. No change.
15. `rem:P8.S4.R31.ledger`. Upstream status read today: `rem:P8.S4.R07.ledger` still lists (L1), (L2), (L3), (L4), (L6), (L9); `rem:P8.S4.R27.L2.ledger` (in `P8_S4_d.tex`, not in the label index) still lists items (1)--(3). Changed: opening sentence (no longer claims that every argument of this unit is on the page); new item (L1) (single-place germ data of `L10`(b), entry `GlobalTheory.LatticeGerm.germAtPD_of_cptCoef`, 55 dom); (I1) now names (L1)--(L4) and (L6); (I2) kept; new (I3) (item (1) of `rem:P8.S4.R27.L2.ledger`, through `res:P8.S4.R27.L18`(ii)). Two sentences of the proof of `res:P8.S4.R31` that pointed to the Ledger were adjusted accordingly.

Build `P8_S4_g_ref4`: OK, 71 pages, 0 undefined control sequences, 0 multiply defined labels.
