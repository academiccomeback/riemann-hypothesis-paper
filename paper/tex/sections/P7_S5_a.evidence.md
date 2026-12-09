# Evidence for chunk P7_S5_a (units P7.S5.R07, P7.S5.R08)

Both units are Ready D; R07 is "Split REQUIRED" with tracing queue `Formalism.L2.Th1.B.frobStickLog` (118).
Split lemmas written: `res:P7.S5.R07.L1` to `L11` (plus remark `L2rem`, remark `Ledger`), `res:P7.S5.R08.L1` to `L5` (plus remark `Ledger`).
L1, L3, L4 of R07 are shared notation and calculus used by R08 as well (R07 precedes R08 in file order).

Markers: PR = PROOF-READ (Lean body read, text follows it); SR = STATEMENT-READ; INF = inferred.

## Unit P7.S5.R07

### Root check
- First root `Formalism.L2.Th1.B.th0TwoCM : ThetaZeroTwoCM` (SR of statement, PR of the one-line proof `:= LCm.theta_zero_two_complex_mult`). It is the statement of part (a) of the theorem. Matches the title.
- Second root `GlobalTheory.ThLoc.LocJets.jetsTwo : Formalism.L2.Th1.GD.IntOpTwoLoc` (SR). Its statement was NOT unfolded (see Ledger item 4). The text prints instead, as part (b), `Formalism.L2.Th1.Top.IntOpTwoOrth` (`integral_operator_two_orthogonal`), the case of jets at 2 that Lean proves directly from (a). Disagreement recorded: the second root is not printed as a statement.

### STATEMENT PASS (ThetaZeroTwoCM)
Lean: for `d % 8 = 7`, `HasCMBy d L` (omegaK d * L ⊆ L, omegaK d = (1 + i sqrt d)/2), `ι : ℂ ≃+* ℂ_[2]`, `W` over ℂ_[2] with `Unif 2 L ι W` (g₂ W = c₄/12 = ι g₂(L), g₃ W = c₆/216 = ι g₃(L)), `IntCurve W` (|a_i| ≤ 1, |Δ| = 1), `‖W.a₁‖ = 1`, `ω₀ ∈ L`, `omegaK d * (ω₀/2) ∉ L`, `conj(omegaK d) * (ω₀/2) ∉ L`:
1. `Simeq (evenSigmaLogAtTwoTorsion W (ι s2 L) (px W (ptW 2 L ι W (ω₀/2)))) 0`: unfolded to: Φ^ev(X) = Ψ(log_W X), Ψ = I²(e₁ + κ·z²(1+z²(℘_reg − e₁))⁻¹) + (s₂*/2) z², e₁ = x_ϖ + b₂/12, κ = 3e₁² − g₂(W)/4 (`phE`, `sigmaOneSeries = −prim(prim(C e1 + C kap * w))`, `wOf e1 P = X²(1 + X²P − e1 X²)⁻¹`, `e1W`, `kapW`); Simeq f 0 = (f(0) = 0 ∧ exp f integral).
2. `OneUnit (inW 2 ι W (th0 L (ω₀/2)))`: inW f = (ι(taylor0 f))∘logSer W; th0 L t z = opU L t sgStar z / opU L t sgStar 0; opU L x F z = F(z+x) exp(−π herm(z,x) − π herm(x,x)/2), herm z w = z·conj w / area; sgStar L z = wSigma L z · exp(−s2 L z²/2); s2 L = (η(ω₁) conj ω₂ − η(ω₂) conj ω₁)/(ω₁ conj ω₂ − ω₂ conj ω₁), η = R-linear with η(ω_i) = 2 ζ(ω_i/2). OneUnit = constant coefficient 1 and all |coeff| ≤ 1.
3. `∀ s M, 0 < M → ¬2∣M → M s ∈ L → GaussOne (inW 2 ι W (opU L s (th0 L (ω₀/2))))`; GaussOne = integral with some coefficient of norm 1.
Junk-value conventions: `wSigma`/`wZeta` sum over all of L including 0, where Lean's c/0 = 0 gives factor 1 and term 1/z: the standard functions (remark L2rem). `th0 L t` divides by `opU L t sgStar 0`, non-zero for t ∉ L (stated in Definition L2(d)). `ptW` returns 0 unless the point is nonsingular; with Unif and Δ ≠ 0 it is the uniformisation point (L4(d)).
No Lean identifier remains in the printed statement.

### Declarations read
- `Formalism.L2.Th1.B.ThetaZeroTwoCM`, `ThetaZeroTwoTrace`, `QuadTwoAdic`, `RootsTwoAdic` (StatementL.lean): SR (full file read).
- `Formalism.L2.Th1.B.LCm.theta_zero_two_complex_mult`: PR (d = 8k+7, α = ω_K, T = 1, N = 2k+2).
- `Formalism.L2.Th1.B.LCm.theta_zero_two_adic_trace`: PR (case split on the Hensel roots; second case swaps α and conj α via `mulStable_conj`).
- `LCm.quadratic_two_adic_holds`, `LCm.roots_two_adic_holds`, `LCm.norm_odd`, `LCm.norm_even`, `LCm.mulStable_conj`: PR (Lemma L5).
- `Formalism.L2.Th1.B.ThetaZeroAtTwo`, `PointsTwoFinal`, `KernelIntegral`, `KernelStableUnderMultiplier`, `TwoTorsionKernelUnique`, `DupBig`, `TorsBound`, `KapNorm`, `KappaSum` (StatementK.lean): SR.
- `Formalism.L2.Th1.B.KFin.Th0TwoFinal_of`: PR (used in the proof of the theorem, part (a), first paragraph).
- `Formalism.L2.Th1.B.KFin.PointsTwoFinal_of`: PR (Lemma L9 follows it line by line).
- `Formalism.L2.Th1.B.KKer.KernelIntegral_of`: PR at top level (one line: `not_in_kernel_of_multiplier_torsion h1 h2 h3 h4 ...` with h1..h4 = TwoTorsionKernelUnique, TorsBound, KapNorm, KappaSum). The body of `not_in_kernel_of_multiplier_torsion` NOT read; the proof of Lemma L7 is a reconstruction that uses exactly these four inputs (route INF).
- `KNorm.two_torsion_kernel_unique_holds`, `KNorm.torsion_norm_bound_holds`, `KNorm.kappa_norm_holds`, `KSum.kappa_sum_holds`: SR only. Lemma L6 (a)-(d) and L4(g) proofs are reconstructions (Newton-polygon/ultrametric argument on ψ₂, duplication formula, explicit κ); the Lean helper names (`psi_eq`, `tb2`, `tb4`, `n4`, `nadd_le`, `add_self_iff`, `negY_iff`) suggest the same route (INF). Lemma L6 is stated with weaker hypotheses than Lean (|Δ| = 1 not needed; field = ℂ₂).
- `Formalism.L2.Th1.B.ThetaZeroTwoAnalytic` (StatementJ.lean): SR. `th0TwoAnalytic`: SR of the one-line assembly; subtree not read (Ledger item 2).
- `Formalism.L2.Th1.E.ShiftAnalyticW` (StatementW.lean, read with `AnalyticTransW`, `PtWAdd`, `PtWZero`, `gW`, `phW`): SR. `shiftAnalyticW`: not read (Ledger item 3).
- `Formalism.L2.Th1.Top.IntOpTwoOrth`: SR. `IntOpTwoOrth_of`: PR (part (b) follows it: integrality of T_{κ,i} from (iii), product `E.prodInt`, `G.jetsIn_toZ`, identification `KJ.toZ_thetaProd`, `jets_in_norm_holds`, jetPair bound).
- `Formalism.L2.Th1.Top.thetaZ`, `Formalism.L2.Th1.E.thetaProd`, `DworkPowerSeriesWeights.JetsIntegral`, `jetPair`, `G.toZ`, `G.jetsIn_toZ` (statement): SR.
- `GlobalTheory.ThLoc.LocJets.jets_two_of`: PR at top level (described in Ledger item 4). `Formalism.L2.Th1.GD.IntOpTwoLoc`, `LocNorm`, `InMul`, `thetaLin`, `frameM`, `F.cmTheta`: SR (definitions only; `CmOK`, `cmL`, `matH`, `Th`, `alphaQ`, `IsSelfDual`, `tens4`, `kernel4` not read).
- Definitions of Definition L1/L2 (all SR, sources read): `C.IntMv, IntPS, IsPt, mvExp, LG, Cong, IsOneUnit, IsLogPair, mulBy, fadd, fmul, be0, FGInt, EndInt, Frame, PhNormAt, AdjAt, F1, Dinv, jet`, `G.JetsIn1`, `A.wSer, wU, xS, yS, om, fw, logSer, expSer, fgl, wpL, wpReg, xZ, g₂, g₃, tDen, nS, xPlus`, `C.wTr`, `B.prim, sigS, sgStar, phO, fLog, lU, fExp, phE, wOf, sigmaOneSeries`, `B.e1W, kapW, evenSigmaLogAtTwoTorsion`, `F.wZeta, wSigma, wEta, area, s2, sgStar, herm, opU, th0, taylor0, MulStable, IsKerReps`, `CM.omegaK, HasCMBy`, `E.Unif, ptW, inW, px, IntCurve, OneUnit, GaussOne, IntS`, `ELL.InFormalGroupPoints`, `G7.Simeq, d1, cob`, `B.LawLog`, `DworkPowerSeriesWeights.Integral`.

### Results used that are not in the unit's deps
- `P7.S3.R03` (the relation ≃): cited in Definition L1(f) only for the name of the relation (and in the statement of part (a)(i)); no proof step depends on it.
- Standard facts quoted in Lemma L4 (Silverman AEC III.1, III.2.3, IV.1-IV.5, IV.3.2, VI.3.6, VII.2.2; Whittaker-Watson 20.53; Stanley EC2 5.1.6 in L3(e)). Lean entry points: `C.curveFrame`, `A.logSpec`, `A.expSpec`, `A.coeffMem`, `C.Dict.law_eq`, `C.CurveSecondLogDerivative`, `E.ptWAdd`, `E.ptWZero`, `B.KFin.kernel_subgroup_add_mem/neg_mem`, `ELL` formal-group torsion, `F.mulStableIntegral`, `KSum.kappa_sum_holds` — SR / not read.
- The dep `A.8.4` listed for R07 is not used in the printed part of R07 (it is presumably used inside the unread subtree of L10); it is used in R08.

### Ledger (Remark res:P7.S5.R07.Ledger)
1. Lemma L8 (KernelStableUnderMultiplier): proof not reconstructed. Entry: `Formalism.L2.Th1.B.KFin.kernel_stable_of_integral_kernel` (dom 10).
2. Proposition L10 (ThetaZeroTwoAnalytic): proof not given. Entry: `Formalism.L2.Th1.B.th0TwoAnalytic` = `An2.Th0TwoAnalytic_of halfFibreExists fibreZInstance halfShiftSeries fibreMap` (dom 483); subtrees `th0Vanish` (370) ⊃ `cubeE` (323) ⊃ `frobStickLog` (118, the tracing-queue entry); `A.bridgeTwoMore` (52); `twoAdicScalars` (11); `fibreZInstance` (12); `fibreMap` (6).
3. Proposition L11 (ShiftAnalyticW): proof not given. Entry: `Formalism.L2.Th1.E.shiftAnalyticW` = `shift_analytic_model` (`ShiftAnalyticW_of`, dom 33-36).
4. Second root `jetsTwo : IntOpTwoLoc`: statement pass not done; derivation `jets_two_of fourth_power_theta gram_transfer FrameCompose_proof jets_linear` read at top level only; the four inputs (shared with `jetsOdd`) not read.
5. (Not printed as a ledger item but recorded here.) The Lean bodies behind Lemma L6 and L7 were not read; the printed proofs are reconstructions along the Lean decomposition.

## Unit P7.S5.R08

### Root check
`Formalism.L2.Th1.G.curveRamified : CurveRamified` (SR statement; PR proof `CurveRamified_of_shape ramifiedShape adjUnitNorm invEndInt` → `CurveRamified_of`). Matches the title. The census excerpt ("ShapeAt at primes dividing d, endomorphism α with (α−ᾱ)² = −d, |α| = 1") agrees with Lean. Note: `CurveRamified_of` does not use its `InvEndInt` argument (`_hI`); `inverse_endo_integral_holds` is used inside `adjoint_unit_norm_holds` instead.

### STATEMENT PASS (CurveRamified)
Lean: K normed, ultrametric, char 0; `CoeffIn (unitBall K) W` (a_i integral); `‖2‖ = 1`; s2, al, albar ∈ K; d ∈ ℕ, t ∈ ℤ; finite type ι with `neg : ι → ι`, `xP yP : ι → K`; `IsEndoCurve W neg xP yP al` = (points on W) ∧ (neg involution) ∧ (xP(neg P) = xP P, yP(neg P) = negY) ∧ (C(al²)·rescale al (wpReg W) = wpReg W + Σ_P (wTr W (xP P) (yP P) − C(xP P + b₂/12))), with wTr = xPlus∘expSer + b₂/12; ‖xP‖, ‖yP‖ ≤ 1; al·albar = card ι + 1; ‖al‖ = 1; al + albar = t; (al − albar)² = −d; d ≠ 0; ‖(al² − 1) b₂/12‖ ≤ 1; al(al − albar) s2 = Σ (xP + b₂/12). Conclusion `ShapeAt (logSer W) (expSer W) (phO s2 (wpReg W) (logSer W)) d` = ‖jet 2‖ ≤ ‖d‖^(−1/2) ∧ (∀ i ≥ 1, i ≠ 2, ‖jet i‖ ≤ 1) ∧ ∃ J, JetsIn1 J (n!·coeff_n ∈ O) ∧ J(0) = 1 ∧ subst expSer (exp(−ph)) = exp(−C(jet 2/2) X²)·J. Printed with α' for albar, tr for t, 𝒫 for ι, P^- for neg P. The statement is purely formal: 𝒫 need not be a kernel (remark in Ledger). No Lean identifier remains.

### Declarations read
- `G.CurveRamified`, `RamifiedShape`, `ShapeAt`, `InvEndInt`, `AdjUnitNorm`, `HalfValuation`, `CurveNegNorm`, `WeierstrassBiadditiveModEquiv` (StatementR.lean, full file): SR.
- `G.curveRamified`, `G.CurveRamified_of_shape`, `G.CurveRamified_of`: PR (Theorem proof follows `CurveRamified_of`: curveFrame, phOIsPh, α ≠ 0 and α^{±1} ∈ O, curveEndoR + endIntFromDatum for EndInt α, ptClosure + endInt_int for α' = t − α, phNormFromDatum, F1 via hF, adjUnitNorm with N = card+1, ramifiedShape with CurveNegNorm).
- `G.ramified_shape_holds`: PR (Lemma R08.L5 and L1(d) follow it, including the substitution of linv and `jets_of_dist_jets_holds`).
- `C.jets_shape`: PR (assembly of jetOne', third_jet_integral, jetAdjoint', jetExpShape', logDeriv).
- `C.jetNorm'`, `C.jetOne'` (via jetNorm'): PR (L1(b): jetExpIntegral' on ph∘[a] − ab·ph, jet_sub, jet_mulBy, jet_smul).
- `C.third_jet_integral`, `C.FormalGroupJetIntegrality.integral_third_invariant_derivative`, `C.jetAdjoint'`, `C.jetExpShape'`, `C.FormalGroupJetIntegrality.logDeriv`: dependency lists read, bodies NOT read; the printed proofs of L1(a), L1(c), L1(d), L3(a) are reconstructions consistent with the dependency lists (`intMv_pderiv`, `cc_pderiv_Q`, `addDefect_eq`, `jet_exp`, `formalExpLaws'`, `jet_sq`) (route INF).
- `G.half_valuation_holds`: SR (trivial).
- `G.adjoint_unit_norm_holds`: PR. `C.adjoint_from_norm_form`: PR (L4 adjointness step follows it: y' = [a⁻¹]y, fmul_fadd, phNorm_pt at three points, ZLinAt). `G.inverse_endo_integral_holds`: PR at top level (`intPS_of_left_inverse`). `C.zLinInt` (`scalarLinearInt'`): SR; the induction in L4 is a reconstruction.
- `C.integral_endomorphism_from_datum`: dependency list read; `C.velu_x_coordinate_integral`: PR (`int_of_eq` with 2⁻¹ ∈ R: the coefficient induction of L2 is a reconstruction of `int_of_eq`, body not read); `C.VeluIntegralX`, `C.VeluXFromZ`, `C.veluXs`: SR. The derivation of the Vélu identity in L2 is a reconstruction of `veluXOfSigma'` (not read).
- `C.phi_norm_from_datum`: PR (isogenyIffBar.mpr, then phNormUnit). `C.IsogenyIffBar`, `C.IsogenyFormula`, `C.IsogenyU`, `C.PhNormUnit`, `C.LGHalf`, `C.IsEndoZ`, `C.IsEndoR`, `C.HasSecondLogDeriv`, `C.wpShift`, `C.sgStar`, `C.lam`, `C.dblInt`, `C.XIsWp`, `C.IsPh`, `C.PhOIsPh`: SR. The Δ'' computation of L3 (proof of `isogenyIffBar_of`), the substitution (`isogenyU_of`) and the halving (`lGHalf_of`, `phNormUnit_of`) are reconstructions (bodies not read).
- `G.curve_neg_norm_holds`, `G.WeierstrassCurveSeries.endoCurve_neg_one`, `endInt_int`, `inv_mem_unitBall`, `rescale_neg_one_of_even`: PR (the (Nm_{−1,−1}) step: datum with α = −1, ι = ∅, evenness of wpReg from `A.wpShape`).
- `G.curve_formal_first_level_holds`: PR (curveFrame, phOIsPh, `A.bridgeLaw`, `B.f1O` with `A.bridgeWp`, `A.bridgeCurve`, then `first_level_from_universal_law`). `B.f1O`: PR at top level (cobRules, cube, parO). `B.LogSigmaPullbackCocycle`, `C.FirstLevelFromUniversal`, `G7.d1`, `G7.cob`, `B.LawLog`: SR. `first_level_from_universal_holds`: dependency list read (lGSubstMv, law_eq, substitution lemmas); the specialisation argument in the theorem proof is a reconstruction.
- `C.CurveFrame`, `C.CurveEndoR`, `C.EndIntFromDatum`, `C.PhNormFromDatum`, `C.PtClosure`, `C.CurveSecondLogDerivative`, `C.CoeffIn`, `C.IsEndoCurve`, `C.wTr`: SR.

### Disagreements sketch vs Lean
- The sketch said "statement not yet established"; the printed statement is the unfolded Lean statement. The Lean deps list is empty, but the Lean proof uses `B.f1O`, which is the cocycle part of Appendix entry A.8.4 (`first_level_all_formal_groups`, a different Lean declaration with the same first four conclusions and the extra hypothesis CurveHyp3). Reported: **A.8.4 is used by R08 and is not in its deps**. The form cited is the Lean statement `f1O` (third conclusion) for an integral Weierstrass curve with |2| = 1.
- The paper statements of L2, L3 are specialised to the curve (Lean's `EndIntFromDatum`, `PhNormFromDatum` are stated for an abstract datum (e, l, A, c0, w, xs)); L4 is stated with N an arbitrary integer as in Lean.

### Results used that are not in the unit's deps
- `A.8.4` (see above). `P7.S5.R07.L1`, `L3`, `L4` (this chunk). Standard facts of R07.L4(a)-(c).

### Ledger (Remark res:P7.S5.R08.Ledger)
1. A.8.4 cited in the form of `Formalism.L2.Th1.B.f1O` (third conclusion of `LogSigmaPullbackCocycle`), applied through `A.bridgeLaw`, `A.bridgeWp`, `A.bridgeCurve`; comparison with the published statements pending (A.8.4 RefCheck pending).
2. Standard facts R07.L4(a)-(c) quoted; Lean proofs `C.curveFrame`, `A.wpShape`, `CurveSecondLogDerivative` proof, `C.Dict.law_eq` not read.

## Build
`python build_section.py .../P7_S5_a.tex --name P7_S5_a`: OK, **16 pages**, 0 undefined control sequences, 0 multiply defined labels, 6 undefined references (other chunks: P7.S5.R05, P7.S5.R13, P7.S3.R03, A.8.4), 0 overfull boxes > 10pt.

## REVIEW RESPONSES (referee, chunk P7_S5_a)
1. [major] L8 unproved but reconstructable: FIXED. Proof written following `KFin.kernel_stable_of_integral_kernel` (PROOF-READ): L7 + `F.isogenyP` at t + norm bounds |1-β²| ≤ 1/8, |b₂/12| ≤ 4 + ultrametric inequality. Ledger item removed; L10, L11 now items 1, 2; second root item 3.
2. [major] L10 proof missing (dom 483): NOT REPAIRED (ledger item 1 kept; justified by size).
3. [major] L11 proof missing (dom 33-36): NOT REPAIRED; ledger item 2 now records the top-level split `TransW.shiftCase` (p = 2) / `oddCase` via `AnalyticSysW`, `shiftPtsInt`, `hW_prod` (read at top level only).
4. [major] Second root `jetsTwo : IntOpTwoLoc` not stated: NOT REPAIRED; ledger item 3 now says that IntOpTwoLoc/jetsTwo are also roots of P7.S5.R05 and that the statement belongs there (blueprint change for the editors).
5. [minor] pt(z) definition and Δ ≠ 0: FIXED. Def L2(e) gives both branches of `ptW`; L4(d) drops Δ(W) ≠ 0 and proves Δ(W) = g₂³ − 27g₃² = ιΔ(L) ≠ 0 (`PtWAdd`, `PtWZero` assume only `Unif`, SR).
6. [minor] L4(e) lacked Δ(W) ≠ 0: FIXED (hypothesis added; L7 cites L4(d)).
7. [minor] L4(g) domain: FIXED ("for every z with αz ∉ L", as in `IsogenyP`, SR).
8. [minor] R07 statement, ϖ ∉ L: FIXED (parenthesis derived from CM hypothesis).
9. [minor] Evidence status of L6/L7: FIXED. `KKer.not_in_kernel_of_multiplier_torsion` now PROOF-READ by referee (text follows it); L6 and KappaSum bodies still unread (printed proofs written for this text, checked by referee); ledger sentence rewritten.
10. [minor] Fixed letters reused: FIXED for named quantities (k removed from d = 8k+7; ℓ for exponents/orders and exp series; c ∈ Z in R08.L4; N = |P|+1 in R08.L3; h, v for f, u in R07.L3 and R08.L3). Running indices and Weierstrass a_i, b_i, x-coordinates kept.
11. [minor] Duplicate definition of logarithm pair (P7.S2): FIXED (cross-reference sentence in Def L1(b)).
12. [major] Bil via A.8.4 "in the form of f1O" (archive's own proof, 21 declarations; A.8.4 mode reduce, no reduction): NOT REPAIRED. The form used is displayed in ordinary mathematics (s₂-independence shown), the Lean name is removed from the proof, and the R08 ledger item (1) states that the step is not established.
13. [minor] Finite set vs finite indexed family of points: FIXED in R08, L2, L3 (Lean ι is an arbitrary Fintype; repetitions allowed).
14. [minor] Lean name `f1O` in the running proof text: FIXED.
Referee checks: x_P^+ formula verified numerically against the addition law (scratch_P7_S5_a_referee/xplus_num.py); all Definition L1/L2 objects compared with their Lean sources; R08 proof chain PROOF-READ against `CurveRamified_of`, `ramified_shape_holds`, `jets_shape`.
Build after repair: `build_section.py ... --name P7_S5_a`: OK, 17 pages, 0 undefined control sequences, 0 multiply defined labels, 9 undefined references (external: A.8.4, P7.S2.R05, P7.S3.R03, P7.S5.R05, P7.S5.R13), 0 overfull boxes > 10pt.


## CLOSURE (closing editor, job P7_S5_a+1, 30 Nov 2026)

Ledger remarks before: 2 in this file (res:P7.S5.R07.Ledger with 3 items; res:P7.S5.R08.Ledger with 2 items). After: 0. Both labels are kept; the remarks are retitled and say only what is now true.

### res:P7.S5.R07.Ledger, item 1: proof of P7.S5.R07.L10 (ThetaZeroTwoAnalytic). Kind (4), WRITTEN (structured proof).
New lemmas, placed before L10: L17 (three-point relation of F_W), L18 (sigma-cocycle at every prime, no halving), L19 (comparison of Phi^ev with phi_{W,s2} at a 2-division point), L20 (isogeny formula at a 2-division point and norm relation), L21 (vanishing at the prime 2). Proof of L10 in five steps (fibre over varpi, transport to C_2, the three conditions, (i), (ii)).
Lean read:
- `Formalism.L2.Th1.B.th0TwoAnalytic` = `An2.Th0TwoAnalytic_of halfFibreExists fibreZInstance halfShiftSeries fibreMap`: PROOF-READ (whole body, 85 lines). The proof of L10 follows it step by step.
- `Formalism.L2.Th1.B.ThetaZeroTwoAnalytic`, `IsHalfFibre`, `HalfFibreExists`, `FibreZInstance`, `HalfShiftSeries`, `FibreMap` (StatementJ): STATEMENT-READ.
- `Formalism.L2.Th1.B.th0Vanish` = `Van.Th0Vanish_of cubeE phENorm`: PROOF-READ (phEDef, CubeE, first_level_from_universal_law, PhENorm, split_vanishing_at_two, LG -> Simeq). `ThetaZeroVanishing`, `PhENorm`, `Th0Isogeny`, `TwoAdicScalars`, `NotReduce` (StatementI): STATEMENT-READ.
- `Formalism.L2.Th1.B.cubeE` = `BeE.CubeE_of beESim first_cocycle_simeq_zero`: PROOF-READ (first_level_all_formal_groups + BeESim + transitivity). `CubeE`, `BeESim`, `GCob`, `LDiv`, `WAdd`, `SAdd`, `WPrimeU`, `CocycleDiffExpEquiv`, `JetsSeries` (StatementE): STATEMENT-READ. FinalE (wAdd, wPrimeU, gCob, lDiv, beESim): read (one-line assemblies).
- `Formalism.L2.Th1.B.first_level_all_formal_groups` = `E3.log_sigma_pullback_cocycle_jets_of_parallelogram_and_cube parThree cubeFromPars`; FinalD (frobStickLog = Fs.FrobStickLog_of shearLemma tauRule detRule, frobStick, frobStickStar, fIUnit, parThree, cubeFromPars): read. `StatementD` (WronskLemma, ShearLemma, TauRule, DetRule, FrobStickLog, FrobStick, FrobStickStar, FIUnit, ParThree, CubeFromPars, LogSigmaPullbackCocycleJets): STATEMENT-READ. `E2.ParThree_of`: PROOF-READ (exp(-par3) = -e / N with N the product of the n's from FIUnit). `det3`, `wp3`, `vand3`, `fsE`, `par3`, `F3`, `lawDifferenceThree`, `CurveHyp3`: definitions read. The identity of the cube relation in L18 was checked by hand against `CubeFromPars` (route INF for the exact signed combination: d1 = par(x0+x1,x2) - par3(x0,x1,-x2) + par(x0,x1) - 3 par(0,x2), verified algebraically).
- `Formalism.L2.Th1.B.Split.split_vanishing_at_two`: PROOF-READ (biextension_vanishes_split, phNorm_natCast, phNorm_intCast, closure arguments). L21 follows it. `G.SplitVanishTwo`, `C.IsBinomScalar`, `C.F1`, `C.FirstLevelFromUniversal`: STATEMENT-READ.
- `A.BridgeCurve3` (StatementR) STATEMENT-READ; `A.bridgeCurve3` dominates `three_curves_relation` (79 declarations, body not read). The proof of L17 is written for this text (division argument as in R08.L6 + collinearity of the chord); route INF.
- `Formalism.L2.Th1.E.inWTh0` (InWTh0): STATEMENT-READ; the computation of log theta_varpi in Step 5 is written for this text (Legendre relation, zeta odd).
- `Formalism.L2.Th1.F.QuasiPeriodConstIsogeny`: STATEMENT-READ.
- `DiffPh`, `ParO.DiffPh_of`: STATEMENT-READ; the computation (log u)'' = 2u - 2 kappa w in L19(b) is written for this text (checked by hand).
Size: th0TwoAnalytic dominates 483 declarations (th0Vanish 370 > cubeE 323 > first_level_all_formal_groups 214 > parThree 168 > frobStickLog 118; bridgeTwoMore/bridgeCurve3 ~80; twoAdicScalars 11). The routine layers (formal Frobenius-Stickelberger identity, Euler addition theorem, coefficient bookkeeping) are delegated by pointers below; every idea of the argument (no halving at 2: three-point relation; comparison via the 2-division point; norm relation from the fibre; 2-adic splitting with the two Hensel roots) is on the page.

### res:P7.S5.R07.Ledger, item 2: proof of P7.S5.R07.L11 (ShiftAnalyticW). Kind (4), WRITTEN.
New: L12 (definition: translation systems, shift systems), L13 (local algebra: closed product formula, roots, Gauss, parallelogram sums, reduction, shape of the factors), L14 (torsion translates are units), L15 (shift systems), L16 (the analytic translation system). Proof of L11: odd case and case p = 2, following `TransW.oddCase` and `TransW.shiftCase`.
Lean read:
- `E.ShiftAnalyticW_of`, `TransW.oddCase`, `TransW.shiftCase`: PROOF-READ. `TransW.hW_sim` (body read, lines 190-255), `TransW.hW_prod` (statement), `TransW.gW_gauss` (body), `TransW.opU_add_lattice` (statement): read.
- `E.TransUnit_of`, `E.TransGauss_of`, `Main.fac_exists`: PROOF-READ (L14 follows them).
- `E.shift_unit'`, `Shift.tele`, `E.shifted_points_integral`: PROOF-READ (L15 follows them).
- `E.analytic_translate_system_model`, `AnaSysW.prod_notMem`, `AnaSysW.transW`, `AnaSysW.transC`: PROOF-READ (L16(a) follows them; the identification of the translate of wp with x^+ is presented through the uniformisation instead of the flow-uniqueness argument of `transC`, route INF).
- StatementS (IsShiftSys, ShiftUnit, ShiftPtsInt), StatementT (XTShape, FacShape, FacShapeZero, TransPower, TransUnit, TransGauss, ParSum, ParSumTwo, TransPar), StatementU (NonsingNorm, UnitKap, UnitPsi2, UnitDiff, IntRules, UnitAtRules, RootInt, GaussMul), IsTransSys.lean (IntS, OneUnit, GaussOne, UnitAt, IntCurve, px, py, xT, x2, psi2, kapP, IntPts, IsTransSys), StatementW (Unif, ptW, inW, phW, gW, PtWAdd, PtWZero, AnalyticSysW, AnalyticTransW, ShiftAnalyticW), StatementA (curveL, ptOf, phL, inU, gT, phPrime, TorsionIntegral, AnalyticSys, AnalyticTrans, OpUTh0Root, ThetaZeroAnalytic): STATEMENT-READ (full files).
- `F.TranslateProduct`, `F.AltEInt`, `F.altE`: STATEMENT-READ.
- `E.FacShape_of` and the UnitDiff/UnitPsi2/UnitKap bodies were not read: the proof of L13(e),(f) (slopes of the two chords through P and +-Q, tangent slope, non-singularity of the reduction) is written for this text, route INF.

### res:P7.S5.R07.Ledger, item 3: second Lean root `GlobalTheory.ThLoc.LocJets.jetsTwo`. Kind (1), WRITTEN ELSEWHERE NOW.
Its statement `Formalism.L2.Th1.GD.IntOpTwoLoc` is printed and proved as res:P7.S5.R05 (iv) (file P7_S5_b), with the objects defined in res:P7.S5.R05.D1, D2; checked: (iv) is the jets-at-2 statement for theta series on frames under the fourfold CM decomposition at 2, and its proof uses R07 (a)(iii) through res:P7.S5.R05.L13 (e). The R07 \Lean line now says "stated and proved as \cref{res:P7.S5.R05}(iv)"; the remark res:P7.S5.R07.Ledger is retitled "The second Lean root" and says exactly this.

### res:P7.S5.R08.Ledger, item 1: bilinearity (Bil) through A.8.4 in the f1O form. Kind (4), WRITTEN.
New: R08.L6 (parallelogram relation X1^2 A(X0) - X0^2 A(X1) = c (X0+X1)(X0-X1), c(0) = -1), R08.L7 (exp(-par phi) = -c), R08.L8 (cube identity with halving: par log-unit => three-variable coboundary log-unit => (Bil)). The theorem's Bilinearity paragraph now cites L7, L8 and points to `B.f1O`.
Lean read: `B.f1O` PROOF-READ; `B.Cube_of` PROOF-READ (A = x0 + B, B = half(x1+x2), C = half(x1-x2)); `B.cube_identity` STATEMENT-READ (identical to the printed identity); `B.ParO.ParO_of` PROOF-READ (par_eq, simeqLog of -c); `B.AddSgStar_of` PROOF-READ; `B.AddSgStar`, `AddSigma`, `CurveHyp`, `par`, `FI`, `LawLog`, `IsInv`, `IsWp`, `phO`, `sgStar`, `sigS`: definitions read; `A.bridgeCurve_of` PROOF-READ; `A.CubeTwoR`, `A.cube_two_relation`, `A.CubeR.two_univ`, `ELL.CubeTwo`: STATEMENT-READ; `ELL.cube_two` / `CubeTwoAlt.main`: PROOF-READ at the level of the chord/Vieta argument. The proof of R08.L6 printed here is a different, shorter argument (division by X1 - [-1]X0 and X1 - X0, evenness of x), route INF, with a pointer to the formal proof.

### res:P7.S5.R08.Ledger, item 2: standard facts R07.L4 (a)-(c). Kind (2), CLASSICAL.
They were already cited precisely (Silverman III.1, IV.1-IV.5; Whittaker-Watson 20.53). One sentence added at the end of the proof of L4: the formalization proves (a), (b) and the first identity of (c) from scratch: `C.curveFrame` (CurveFrame: log pair, XIsWp, A_W and log_W' integral 1-units, FGInt; STATEMENT-READ), `A.wpShape` (WpShape: wp = u^-2 + reg, even, coefficients g2/20, g3/28; STATEMENT-READ), `C.curve_second_log_derivative` (CurveSecondLogDerivative; STATEMENT-READ).
The remaining sentence of the old remark (the family (x_P, y_P) is arbitrary data) is kept as a plain remark under the same label.

### B. What leaned on the Ledger
- Section introduction (line 5): rewritten; says what the two groups of lemmas prove.
- L10, L11: "The proof is not given here" replaced by proofs.
- R08 theorem, Bilinearity paragraph: rewritten (no "not compared with a published statement").
- In P7_S5_b: res:P7.S5.R05.L13 (a) cited A.8.4 "in the form used for the bilinearity step": now cites R08.L7, L8 (see the evidence of P7_S5_b).

### C. Flagged proofs
Referee review P7_S5_a.review.md: items 2, 3, 4, 12 were NOT REPAIRED; all four are repaired now (items 2, 3, 12 by the proofs above, item 4 by the cross-reference to R05 (iv)). No audit file flags P7.S5.R07 or R08 for "proof repair".

### D. Editors' items
- Review response 4 ("the editors move the root to P7.S5.R05", blueprint change): APPLIED in the printed text as a cross-reference (R05 already prints and proves IntOpTwoLoc as (iv)); the blueprint itself is not ours to change.
- "A.8.4 is used by R08 and is not in its deps" (Disagreements): DISMISSED as blueprint-only; moreover R08 no longer uses A.8.4 (L10 now uses A.8.4 (ii), the isogeny formula of sigma*).

### Order notes
- The lemmas L17-L21 (before L10) cite R08.L6 and R08.L7, printed later in this file; the proofs of R08.L6, L7 use only R07.L1-L4, so there is no circularity (stated in the text).
- L16 and L10 cite res:P7.S5.R05.L5 (a), (e) and res:P7.S5.R05.L12 (a) (file P7_S5_b, later in the section) for the Heisenberg relation, Legendre's relation and the s2 identity; these proofs are independent of R07.

## DELEGATED TO THE FORMALIZATION
- `Formalism.L2.Th1.B.cube_identity` — STATEMENT-READ — signed combination of four parallelogram terms, checked by expanding in log coordinates.
- `Formalism.ELL.cube_two` — PROOF-READ (chord/Vieta level) — named only as the formal proof of R08.L6, whose printed proof is complete.
- `Formalism.L2.Th1.B.addSgStar` — STATEMENT-READ — formal sigma addition formula, classical (Whittaker-Watson 20.53), transfer by polynomial identities.
- `Formalism.L2.Th1.B.f1O` — PROOF-READ — named as the formal counterpart of R08.L6-L8.
- `Formalism.L2.Th1.C.curveFrame`, `Formalism.L2.Th1.A.wpShape`, `Formalism.L2.Th1.C.curve_second_log_derivative` — STATEMENT-READ — classical facts proved in the archive (kind (2) sentence).
- `Formalism.L2.Th1.E.Power.closed` — STATEMENT-READ — induction on k for the closed product formula.
- `Formalism.L2.Th1.E.root_integral_alt` — STATEMENT-READ — coefficient induction.
- `Formalism.L2.Th1.E.gauss_multiplicative` — STATEMENT-READ — Gauss's lemma by reduction modulo the maximal ideal.
- `Formalism.L2.Th1.E.XTShape_holds` — STATEMENT-READ — reading the first coefficients of x^+_P from its formula.
- `Formalism.L2.Th1.E.Shift.tele` — PROOF-READ — the telescoping step of L15(b).
- `Formalism.L2.Th1.F.altEInt` — STATEMENT-READ — Im H_L(w,w') is an integer for lattice vectors (determinant).
- `Formalism.L2.Th1.F.translateProduct` — STATEMENT-READ — complex addition formula for U-translates of sigma*; the Gaussian/Heisenberg factor bookkeeping.
- `Formalism.L2.Th1.E.AnaSysW.transW` — PROOF-READ — Taylor series of wp(.+P) transported is x^+_{pt P} + b2/12.
- `Formalism.L2.Th1.E.TransW.hW_prod` — STATEMENT-READ — combination of roots of unity in the shift-system identity.
- `Formalism.L2.Th1.A.three_curves_relation` — STATEMENT-READ (via BridgeCurve3) — named as the formal proof of R07.L17, whose printed proof is complete.
- `Formalism.L2.Th1.B.frobStickLog` — STATEMENT-READ — formal Frobenius-Stickelberger identity, classical, transfer by polynomial identities.
- `Formalism.L2.Th1.B.E2.ParThree_of` — PROOF-READ — cancellation in (FS) after substitution.
- `Formalism.L2.Th1.B.E3.cube_relation_from_parallelograms` — STATEMENT-READ (CubeFromPars) — signed combination of par and par3 terms, checked by expansion.
- `Formalism.L2.Th1.B.diffPh` — STATEMENT-READ — the double integration in L19(b) (the idea, (log u)'' = 2u - 2 kappa w, is printed).
- `Formalism.L2.Th1.B.wAdd` — STATEMENT-READ — Euler's addition theorem for the quartic, classical.
- `Formalism.L2.Th1.B.wPrimeU` — STATEMENT-READ — direct computation of w' in formal coordinates.
- `Formalism.L2.Th1.B.lDiv` — STATEMENT-READ — division of LT by X0+X1 (vanishing on the antidiagonal printed).
- `Formalism.L2.Th1.B.gCob` — STATEMENT-READ — combination of (i)-(iii) in L19(c).
- `Formalism.L2.Th1.B.th0Isogeny` — STATEMENT-READ — Delta'' = 0 computation printed; pointer for the formal integration.
- `Formalism.L2.Th1.B.halfFibreExists`, `Formalism.L2.Th1.B.fibreZInstance`, `Formalism.L2.Th1.B.halfShiftSeries`, `Formalism.L2.Th1.B.fibreMap` — STATEMENT-READ — complex fibre bookkeeping and transport by iota (arguments printed).
- `Formalism.L2.Th1.F.quasiPeriodConstIsogeny` — STATEMENT-READ — s2 identity from the isogeny formula (A.8.4 (ii)), as in R05.L12 (a).
- `Formalism.L2.Th1.B.cubeE`, `Formalism.L2.Th1.C.first_level_from_universal_law`, `Formalism.L2.Th1.B.th0Vanish` — PROOF-READ (top level) — assembly steps of L10.
- `Formalism.L2.Th1.E.inWTh0` — STATEMENT-READ — theta_varpi^{iota,W} = exp(-Phi^ev); the computation is printed.
- `Formalism.L2.Th1.B.twoAdicScalars` — STATEMENT-READ — scalar conditions from beta, beta' in Z_2.
- `Formalism.L2.Th1.Top.integral_operator_two_orthogonal` — STATEMENT-READ (previous writer) — named in the retitled remark.

## Build (closure)
`build_section.py .../P7_S5_a.tex --name P7_S5_a_close`: OK, 31 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 9pt); undefined references only to labels of other files, all present in label_index.tsv (A.8.4, P7.S2.R05, P7.S3.R03, P7.S5.R05, R05.D1, R05.D2, R05.L5, R05.L12, R05.L13, P7.S5.R13).

## AUDIT REPAIR (audit CL7_a, item D2; 30 Nov 2026)

### P7.S5.R07.L17 (three-point relation; identity for wp_W')

Lean declarations read:
- `Formalism.L2.Th1.A.three_curves_relation` (PROOF-READ, top level): proves `BridgeCurve3`; first conjunct of `CurveHyp3` is `weierstrass_p_prime_unit K W`, second conjunct from `cube_mem'` (determinant relation, already printed).
- `Formalism.L2.Th1.A.bridgeCurve3` (= three_curves_relation), `Formalism.L2.Th1.A.BridgeCurve3`, `Formalism.L2.Th1.B.CurveHyp3` (STATEMENT-READ, via the audit report and the root line).
- `Formalism.L2.Th1.A.WpPrimeInU` (STATEMENT-READ): for every field K of char 0 and every Weierstrass curve W, X^3(-2 + logSer^3 * (wpReg)'(logSer)) = logSer^3(-2 xS + a1 X xS + a3 X^3); no integrality hypothesis. Here `xS` = inverse of `wU` = w/X^3, i.e. xS = A_W (`Formalism.L2.Th1.A.xS`, `wU`, PROOF-READ as definitions).
- `Formalism.L2.Th1.A.weierstrass_p_prime_unit` (PROOF-READ): substitutes logSer into `Rr.wpPrimeInZ` and uses exp(log X) = X.
- `Formalism.L2.Th1.A.Rr.wpPrimeInZ` (PROOF-READ): the same identity in the variable z (cleared by exp^3), from `wpODE` first conjunct and `wpPrimeShape`, by `linear_combination`.
- `Formalism.L2.Th1.A.WpODE`, `wpODE`, `wpODE_of` (PROOF-READ): d/dz wpL = 2 yZ + a1 xZ + a3, obtained from `flowZ_of` + `flowWeierstrassForm`.
- `Formalism.L2.Th1.A.FlowZ`, `flowZ_of`, `Wp.isFlow_sig`, `Wp.isFlowUW_sig`, `chartFlowToFlow`, `IsFlow`, `IsFlowUW`, `fw`, `fu`, `fwAt`, `fuAt`, `D` (PROOF-READ): with D = fw * d/dX (fw = 1/omega_W), D X = fw and D w = fu (from differentiating the equation of w); in the chart x = X v, y = -v, v = 1/w, the flow equations D x = 2y + a1 x + a3, D y = 3x^2 + 2 a2 x + a4 - a1 y follow by `linear_combination`.
- `Formalism.L2.Th1.A.ChainZ` (STATEMENT-READ): d/dz f(exp z) = (D f)(exp z). `Formalism.L2.Th1.A.LogSpec` (STATEMENT-READ): logSer' = om, D logSer = 1. `Formalism.L2.Th1.A.om` (= inverse of fw). `Formalism.L2.Th1.A.WpPrimeShape` (STATEMENT-READ): d/dz wpL = -2 z^{-3} + (wpReg)'. `xZ`, `yZ`, `yS` = -xS, `wpL` = xZ + b2/12 (definitions read).

What was added (proof of the second assertion of the corrected statement; the statement was not changed, the audit was right):
- The proof now has two labelled parts. "The determinant relation" is the earlier text, unchanged.
- "The identity for wp_W'": with f = omega_W^{-1} and g = 3X^2 + a1 w + 2 a2 X w + a4 w^2, differentiating the defining equation of w gives f w' = g (shown); x = X/w, y = -1/w; f x' = (f w - X g)/w^2, and f w - X g = -2w + a1 X w + a3 w^2 by expanding and substituting the defining equation for 3X^3 (computation shown). Hence x' = omega_W (2y + a1 x + a3), i.e. omega_W dX is the expansion of dx/(2y + a1 x + a3). Then the chain rule for Laurent series composed with log_W (justified: X-adic convergence, d/dX a continuous derivation of K((X))) and log_W' = omega_W (definition, R07.L2(a)) applied to wp_W(log_W X) = x(X) + b2/12 (R07.L4(b)) gives wp_W'(log_W X) omega_W = x', so the identity after cancelling the unit omega_W. Equivalence with the cleared power-series form of Lean from wp_W = z^{-2} + wp_W^reg (R07.L4(b)) and X^3 log_W^3 != 0. Results cited: R07.L2(a), R07.L4(b) only (both earlier in this file); no integrality used, matching the Lean statement.
- The route is the one in the X variable rather than Lean's z variable (Lean: flow equations along exp_W, then substitute log_W); the two are the same computation read through the chain rule. The algebraic identity f w - X g = -2w + a1 X w + a3 w^2 + 3(w - RHS of the w-equation) and the identity x'/omega_W = 2y + a1 x + a3 (to order 10, random rational a_i) were checked with sympy (scratch `build/scratch_P7_S5_a_auditrepair/check.py`).
- A one-sentence pointer to `Formalism.L2.Th1.A.weierstrass_p_prime_unit` was added at the end of the proof (\LeanRef). The \Lean line of the lemma was not changed.
- Remark `res:P7.S5.R07.L17.ledger` deleted (the proof now covers the whole statement).

What remains: nothing for L17. Note for the owner of `sections/P16_S15.tex`: line 98 of its ledger table cites `\cref{res:P7.S5.R07.L17.ledger}`, a label that no longer exists; that row should be removed there (not edited here, by the rules of this job). The proofs of R07.L18 and R07.L19 still state wp'(u_j) = 2y + a1 x + a3 "in passing"; they could now cite R07.L17, but were left unchanged (change nothing else).

Build: `build_section.py .../P7_S5_a.tex --name P7_S5_a`: OK, 32 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 9pt); undefined references only to labels of other files (A.8.4, P7.S2.R05, P7.S3.R03, P7.S5.R05, R05.D1, R05.D2, R05.L5, R05.L12, R05.L13, P7.S5.R13), the same set as before.

## EDITORIAL, 2 DEC 2026

Job ED7_a. Brief: build/scratch_appx/edit_for/P7_S5_a.md.

### Appendix A citations
- `res:A.8.9` (Weierstrass functions): cited
  - proof of `res:P7.S5.R07.L4` (c): the addition formula, (d) (Whittaker-Watson reference dropped);
  - proof of `res:P7.S5.R07.L4` (g): (f) for "the difference is a constant", (a), (c) for the expansion of wp and wp'' = 6 wp^2 - g_2/2;
  - proof of `res:P7.S5.R07.L16`: (b) for quasi-periodicity and Legendre's relation (sg_Lambda = psi_L), (d) for the addition formula in (T3), now applied at u = z+P not in L and extended by continuity in z (the entry requires u, v not in Lambda);
  - proof of `res:P7.S5.R07.L18`: (e), the three-point Frobenius-Stickelberger formula (same sign and same product of sigma(u_a - u_b));
  - proof of `res:P7.S5.R08.L7`: (d) for (A) and (a) for sigma_L(z) = z exp(-I^2(wp_L - z^{-2})) near 0.
- `res:A.8.11` (Euler's addition theorem for the quartic): cited in the proof of `res:P7.S5.R07.L19` (c)(i), formal-power-series form over the characteristic-0 field K with (beta, kappa) = (3 e_1, kappa); the Whittaker-Watson reference and the "transferred as in R08.L7" clause dropped, since the entry carries the formal form.

### Requests (list B)
- P7_S5_c (pass 1 and pass 2): `res:P7.S5.R08.L7`, `L8` are cited by `res:P7.S5.R11.L9`; no change requested. Already satisfied.

No printed statement changed. Build `P7_S5_a_ed2`: 0 undefined control sequences, 0 multiply defined labels.
