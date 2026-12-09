# Statement audit, batch P7_b

Files: `sections/P7_S4_a.tex`, `sections/P7_S4_b.tex`, `sections/P7_S5_a.tex`.
Source of truth: the Lean archive (`lean-archive/lean/src`), read with `rhq.py sig/src/file`.
Scope: statements only (the first root of each `\Lean` line, the definitions and structures it unfolds to, and the further roots where a result has several parts). Lean proof bodies were not read. Proofs in the paper were read only where needed to decide what a statement means or whether a strengthened form is actually proved.

Verdicts: EXACT (same as Lean; or an instance of the Lean statement at the field fixed by the section; or a stronger form proved in the text: stated which), DEVIATION, WRONG, NOT CHECKED.

Totals: 48 labelled results (43 with a Lean line, 5 labelled remarks). EXACT 45, DEVIATION 3, WRONG 0. Statements changed: 3 (two in `P7_S4_a.tex`, one in `P7_S5_a.tex`); `P7_S4_b.tex` unchanged. No proof needs repair. Both changed files recompile with 0 undefined control sequences (`P7_S4_a_audit`, `P7_S5_a_audit`).

## Table

### P7_S4_a.tex

| id | first Lean root | verdict | what differed | change |
|---|---|---|---|---|
| P7.S4.R01 | `Formalism.BasicNotions.jetLogG` (+ `Loc`, `Loc1`, `KvalGe`, `B1`..`B4`, `BeData`, `BeStd`, `beMean`, `orbLoc`, `oneLoc`, `BeOK`, `ThetaExpansionAllPlaces`, `ThetaExpansionRealPlaces`) | DEVIATION (notation only) | Content agrees with Lean item by item. In item (7) the letter `t` is the rank step (`N_j=k+j(t+1)`) and also an element of `A` (`(0,t)`, `t∈Top`): fault (d). The restriction `β(0)=0` (Lean defines the expansions for every β, with a junk exponential) is declared in the remark after the definition. | one clause added in (7) saying which `t` is which |
| P7.S4.R02.L1 | `Formalism.L2.Th1.D.bMinus1` (`BMinus1`); parts: `TeichSigma`, `dual2`, `IPLemma`, `IPClosure`, `MulSpec`, `subst_xOfZ_zXY` | EXACT (parts of the roots, at K = completed maximal unramified extension) | (e) states only the first conclusion of `BMinus1` (integral `T` with `L_s(T)=Z_s`) and drops the hypothesis (TD), which its printed proof does not use: stronger form, proved. (a) is `TeichSigma` for every root of unity of order prime to p (equivalent). | none |
| P7.S4.R02.L2 | `Formalism.L2.Th1.D.pairRules` (`PairRules`) | EXACT (instance) | adds `A(0,H)=A(G,0)=0` (from `DivAB`) | none |
| P7.S4.R02.L3 | `Formalism.L2.Th1.D.meanSimeq` (`MeanSimeq`) | EXACT (second conjunct, instance) | first conjunct of `MeanSimeq` not stated (not used here) | none |
| P7.S4.R02 | `GlobalTheory.T.exists_integral_orbit_series` | EXACT | (a) is the root (no hypothesis on υ, as in Lean). (b) is an added homogeneity statement, proved. | none |
| P7.S4.R03 | `GlobalTheory.T.kvalGe_orbitGainWithoutOperator` | EXACT | `g_A` = `gainA` term by term (`alLoc`, `Loc.cap`, `lgN`, the exclusion `¬(e<d ∧ s+e∈TT)`); the `tsum` is convergent, as noted | none |
| P7.S4.R04.L1 | `Formalism.L2.KerInert.Jet.Hur` (+ `hur_subst`, `hur_mul`, `hur_substInv`, `hur_expF`, `hur_exp`, `hur_of_simeq0`) | EXACT | (b), (d) have no Lean root; proved in the text | none |
| P7.S4.R04.L2 | `GlobalTheory.T.addCoord_exponent_integral_jets_unramified` | EXACT | — | none |
| P7.S4.R04 | `GlobalTheory.T.standardOrbitSeries_valuationBound_zero` | EXACT (stronger: also `μ! c_μ(Θ)` integral, proved) | — | none |
| P7.S4.R05 | `GlobalTheory.KerStd.WordFree.wordFreeNumber_le_orbitBound` | DEVIATION (notation only) | Hypotheses (Sh1)-(Sh10) = the ten fields of `OrbitPlaces.Shape`, (R) = the three further hypotheses, prime hypotheses and conclusion as in Lean. Stated for arbitrary diagrams (Lean: an `Ent`, with prescribed rows): stronger, the proof does not use the rows. The letter `t` was the rank step in `N_j`, `κ_j` and an element of `A` in `a_t`, `(0,t)`, (Sh9), (R): fault (d), with `κ_j=½(k+(2j−1)(t+1))` printed directly after `t∈Top`. | `κ_j` written as `½(N_{j−1}+N_j−k)` with a clause identifying it and saying which `t` is which |
| P7.S4.R06 | `GlobalTheory.T.orbitBound_standardSeries_inertPlaces` (`OrbitBoundWithoutOperator`, `OrbGe`, `BeFam`) | EXACT | (G1) = `Ee.sg = fun _ _ => -1`, (G2) = `BeFam`; conclusion = `OrbGe … (max g0 0)` | none |

### P7_S4_b.tex

| id | first Lean root | verdict | what differed | change |
|---|---|---|---|---|
| P7.S4.R09.L1 | `Formalism.DworkPowerSeriesWeights.OddLevelGainBounds.proposition_six` (`PropSix7`); parts `LemmaFa`, `FlowAttained`, `LemmaFc`, `IncomingBound` | EXACT | (d) = `PropSix7`; (a) says the all-odd-`i` inequality for every dual point (Lean: for one optimal one): stronger, proved | none |
| P7.S4.R09.L2 | `…DworkPowerSeriesWeights.base_term_le_top_term` | EXACT | — | none |
| P7.S4.R09.L3 | `…OneLetterJetKernel.kernel_from_twist_holds` (`KernelFromExponentialTwist`); `KernelFromTwistOneLetter`, `TieB`, `wfrac_unram` | EXACT | (b) adds "β has no constant term" (Lean proves the identity for every β, with the junk exponential): explicit restriction, as convention C.1 (6) requires. (c) gives (G1)-(G4) = `BHyp` for every primitive root and `K_0` the unramified field (Lean: some `K_0`, ζ): stronger, proved. | none |
| P7.S4.R09.L4 | `…OneLetterJetKernel.tieFrame` (`TieFrame`, `TieFrameOne`) | EXACT (stronger) | hypothesis only for strictly increasing column choices (Lean: all maps); proved | none |
| P7.S4.R09.L5 | `Formalism.DworkPowerSeriesWeights.thmAGauss` (`ThmAGauss`) | EXACT | adds `N_0,N_1≥1` (harmless); no proof printed (declared in the ledger remark) | none |
| P7.S4.R09.L6 | `Formalism.DworkPowerSeriesWeights.oneLetterGauss` (`OneLetterGauss`) | EXACT | heights `0≤h_c≤N_0` as in Lean; no proof printed (declared) | none |
| P7.S4.R09.ledger | (remark) | EXACT where compared | items (i), (ii) compared with `LemmaS`, `LemmaSt`, `LemmaR`: agree. Item (iii) (chain of names) not compared. | none |
| P7.S4.R09 | `…DworkPowerSeriesWeights.split_bound_eleven_one` (`SplitConstantsUniformBound 11 1` = `Loc.AdmB → ThmA 1 ∧ Cor2 11 1`, `Loc1.AdmB → ThmOne 1`) | EXACT | `top`, `base`, `W`, `D_ℓ`, `dtop`, `F` = `topTerm`, `baseTerm`, `Wc`, `Dl`, `dTop`, `lpF`; `HidaSetting` as printed | none |
| P7.S4.R11.L1 | `PI.OrbJet.AU.kval_prod` | EXACT (stronger: any partition into blocks; Lean: orbits) | proved | none |
| P7.S4.R11.L2 | `PI.OrbAddUp` (`OrbitsAddLowerBound`), `PI.OrbAddOne` (`OrbitsAddAtConjugate`) | EXACT | — | none |
| P7.S4.R11.L3 | `PI.OrbRestr` (`OrbitRestriction`), `PI.OrbRestrOne` | EXACT | all `i≥0`, as in Lean | none |
| P7.S4.R11.L4 | `PI.EntAtD.W.PLapZero` (`cPr`) | EXACT | restricts to diagrams with at most `N_0` rows (harmless) | none |
| P7.S4.R11.L5 | `_root_.jet_bound_ramified_prime` (`PI.EntAtD.EntAtD`); `CoreBound`, `cPr_le_ctD` | EXACT | the root is the statement about the entry series (= R11 (f)); the lemma states its two ingredients, for a general finite `H`. `ShapeD` as printed (`‖S‖≤p^{1/2}`, `‖ut‖≤1`, `‖κ! σ'_κ‖≤1`, sign of the exponent). | none |
| P7.S4.R11.L6 | `PI.OrbBoundFW.orbit_place_term_le_sum`; `sum_Wc_le`, `loss_le`, `SumOrbCW.sumOrbC`, `UpperTheory.fInert_sub_eatI_le_orbit_average_sub_errors` | EXACT | (c) assumes only `c_6≥12` (Lean: `ce.Large` = `12≤c6 ∧ 3≤dig ∧ 10≤g`): stronger, proved | none |
| P7.S4.R11 | `…OrbitEntryBounds.orbit_entry_bounds_hold` (`OrbitLetterBoundsAll C6 C → ThetaKernelShapeAtD → Shape → CLarge → Core`) | EXACT | the four hypotheses and the eight components of `Core` in order; `errF`, `FOrb`, `FInert`, `EatC`, `EatI`, `EatX`, `lowCs`, `ctD`, `kindA/BC`, `repsPl`, `g0Pl`, `HasThetaProductForm` compared. (h2) stronger as in L6 (c). The sketch's clause "entries at inert places ≥ Σβ_I" is correctly not part of the statement (it is not in `Core`). | none |
| P7.S4.R11.ledger | (remark) | EXACT where compared | (i) = `UpperTheory.OrbitRadiiBounds.radii`, (ii) = `UpperTheory.norm_mfact_mul_coeff_le_of_B0S`: agree | none |

### P7_S5_a.tex

| id | first Lean root | verdict | what differed | change |
|---|---|---|---|---|
| P7.S5.R07.L1 | `Formalism.L2.Th1.C.IntMv` (+ `IsPt`, `LG`, `Cong`, `IsLogPair`, `fadd`, `fmul`, `FGInt`, `EndInt`, `be0`, `F1`, `PhNormAt`, `AdjAt`, `Dinv`, `jet`, `JetsIn1`, `OneUnit`, `GaussOne`) | EXACT | — | none |
| P7.S5.R07.L2 | `Formalism.L2.Th1.A.wSer` (+ `xS`, `yS`, `om`, `logSer`, `expSer`, `wpL`, `wpReg`, `nS`, `tDen`, `xPlus`, `wTr`, `prim`, `sigS`, `sgStar`, `phO`, `wOf`, `sigmaOneSeries`, `phE`, `e1W`, `kapW`, `wZeta`, `wSigma`, `wEta`, `area`, `s2`, `herm`, `opU`, `th0`, `taylor0`, `omegaK`, `HasCMBy`, `Unif`, `ptW`, `inW`, `px`, `IntCurve`, `InFormalGroupPoints`) | EXACT for the items compared | `n_P` agrees (`yS = −xS`); junk values of `ptW`, `px`, `th0` are replaced by explicit conventions. Not unfolded: `WFixed` (the equation of `w`), the closed formula `fgl` (the paper cites the formal group law; `Dict.law_eq` identifies it). | none |
| P7.S5.R07.L2rem | (remark) | EXACT | `wZeta`, `wFactor` at `l=0`; jets formula = `JetAdditive` | none |
| P7.S5.R07.L3 | `Formalism.L2.Th1.C.ptClosure` (`PtClosure`); `LogDerivInt`, `JetAdditive`, `JetLG`, `LGSubstMv`, `LGSubgroup`, `LGHalf` | EXACT | (b) assumes λ' integral also for the jet formula (Lean: any log pair): instance | none |
| P7.S5.R07.L4 | `Formalism.L2.Th1.C.curveFrame` (`CurveFrame`); `CurveSecondLogDerivative`, `PtWAdd`, `PtWZero`, `kernel_subgroup_*`, `MulStableIntegral`, `KappaSum` | EXACT for the parts with a Lean root | (a), (c), (d), (g, second identity) compared. (e) is stated for every prime and every integral curve with Δ≠0 (Lean roots: p=2, `Unif`, `IntCurve`); (b), the rest of (f) and the first identity of (g) have no root in the Lean line: classical statements, proved from the literature in the text; not compared with Lean. | none |
| P7.S5.R07.L5 | `…LCm.roots_two_adic_holds` (`RootsTwoAdic`) | EXACT | — | none |
| P7.S5.R07.L6 | `…KNorm.two_torsion_kernel_unique_holds` (`TwoTorsionKernelUnique`); `DupBig`, `TorsBound`, `KapNorm` | DEVIATION | the Lean hypothesis `IntCurve W` (`‖Δ‖=1`) of (a)-(c) was dropped: the lemma was printed for every integral `W` with `|a_1|=1`, including singular ones, for which the paper defines no group `W(C_2)` (and the printed proof quotes the duplication formula for elliptic curves). (b) is stronger than `DupBig` (`≥4|x(P)|` instead of `>4`), proved. | hypothesis "good integral" restored; note that (d) does not use it |
| P7.S5.R07.L7 | `…KKer.KernelIntegral_of` (`KernelIntegral`) | EXACT | — | none |
| P7.S5.R07.L8 | `…KFin.kernel_stable_of_integral_kernel` (`KernelStableUnderMultiplier`) | EXACT | — | none |
| P7.S5.R07.L9 | `…KFin.PointsTwoFinal_of` (`PointsTwoFinal`) | EXACT | — | none |
| P7.S5.R07.L10 | `Formalism.L2.Th1.B.th0TwoAnalytic` (`ThetaZeroTwoAnalytic`) | EXACT | `IntModel` only (no Δ, no `|a_1|=1`), as in Lean; no proof printed (declared) | none |
| P7.S5.R07.L11 | `Formalism.L2.Th1.E.shiftAnalyticW` (`ShiftAnalyticW`) | EXACT | no proof printed (declared) | none |
| P7.S5.R07 | `Formalism.L2.Th1.B.th0TwoCM` (`ThetaZeroTwoCM`); (b) `IntOpTwoOrth` | EXACT for the first root | (a) = `ThetaZeroTwoCM`; (b) = `IntOpTwoOrth` (`thetaZ`, `JetsIntegral`, `jetPair`). The second root of the unit, `GlobalTheory.ThLoc.LocJets.jetsTwo` (`IntOpTwoLoc`), is not stated in this file (declared in the Lean line and the ledger). | none |
| P7.S5.R07.Ledger | (remark) | EXACT where compared | the summary of `IntOpTwoLoc` agrees with its signature; declaration counts not checked | none |
| P7.S5.R08.L1 | `Formalism.L2.Th1.C.jetsShape` (`JetsShape`); `ThirdJetIntegral`, `JetNorm`, `JetOne`, `JetAdj`, `JetExpShape` | EXACT | the root is the conjunction of (a)-(d); (d) written in the logarithm coordinate, with `J(0)=1` added | none |
| P7.S5.R08.L2 | `Formalism.L2.Th1.C.endIntFromDatum` (`EndIntFromDatum`, `IsEndoR`, `IsEndoZ`) | EXACT (stronger) | Lean's datum carries the involution `neg`; the lemma does not assume it and its printed proof does not use it | none |
| P7.S5.R08.L3 | `Formalism.L2.Th1.C.phNormFromDatum` (`PhNormFromDatum`, `IsogenyFormula`) | EXACT | — | none |
| P7.S5.R08.L4 | `Formalism.L2.Th1.G.adjUnitNorm` (`AdjUnitNorm`) | EXACT | — | none |
| P7.S5.R08.L5 | `Formalism.L2.Th1.G.ramifiedShape` (`RamifiedShape`, `ShapeAt`) | EXACT | — | none |
| P7.S5.R08 | `Formalism.L2.Th1.G.curveRamified` (`CurveRamified`, `IsEndoCurve`, `ShapeAt`, `phO`) | EXACT | all eleven hypotheses and the three conclusions | none |
| P7.S5.R08.Ledger | (remark) | EXACT where compared | "third conclusion of `LogSigmaPullbackCocycle`" agrees (`Simeq (d1 F (cob F (phO s2 P l))) 0`) | none |

## Details of the deviations

### P7.S5.R07.L6 (hypothesis dropped)

Lean:

```
def TwoTorsionKernelUnique : Prop :=
  ∀ (K : Type) [NormedField K] [IsUltrametricDist K] (W : WeierstrassCurve K), IntCurve W →
    ‖(2 : K)‖ = 2⁻¹ → ‖W.a₁‖ = 1 →
    ∀ P Q : W.toAffine.Point, P ≠ 0 → P + P = 0 → InFormalGroupPoints P →
      ‖px W P‖ = 4 ∧ (Q ≠ 0 → Q + Q = 0 → InFormalGroupPoints Q → P = Q)
def DupBig : Prop := ∀ … (W : WeierstrassCurve K), IntCurve W → ‖(2 : K)‖ = 2⁻¹ →
    ∀ P, 4 ≤ ‖px W P‖ → P + P ≠ 0 → 4 < ‖px W (P + P)‖
def TorsBound : Prop := ∀ … (W : WeierstrassCurve K), IntCurve W → ‖(2 : K)‖ = 2⁻¹ →
    ∀ P (k : ℕ), (2 ^ k) • P = 0 → P + P ≠ 0 → ‖px W P‖ < 4
def KapNorm : Prop := ∀ … (W : WeierstrassCurve K), Formalism.L2.Th1.A.IntModel W → ‖(2 : K)‖ = 2⁻¹ → ∀ x, …
def IntCurve (W) : Prop := ‖W.a₁‖ ≤ 1 ∧ … ∧ ‖W.a₆‖ ≤ 1 ∧ ‖W.Δ‖ = 1
```

Printed before: "Let W be a Weierstrass curve over C_2 with |a_i| ≤ 1 for all i and |a_1| = 1." So `‖W.Δ‖ = 1` was missing in (a), (b), (c). With `|a_1| = 1` and integral coefficients Δ may vanish (`y²+xy=x³`), and then `2P`, `2^ℓP` are not defined by anything in the paper (the group `W(C_p)` is used in L4 (e) only for Δ≠0), and the proof of (b) cites the duplication formula of an elliptic curve.

Printed now: "Let W be a good integral Weierstrass curve over C_2 (that is, |a_i| ≤ 1 for all i and |Δ| = 1; in particular W is non-singular and W(C_2) is a group) with |a_1| = 1. … (Part (d) concerns the polynomial κ only and does not use |Δ| = 1.)" The lemma is used only in L7, where W is good integral. The printed proof is unchanged and valid. Remaining differences, all harmless: Lean's (b), (c) do not need `|a_1| = 1`; (b) is printed in a stronger form.

### P7.S4.R01 item (7) and P7.S4.R05 (one letter, two meanings)

No disagreement with Lean. Both statements began "ranks (k,m,t), N_j = k+j(t+1)" and then used `t` for an element of `A` (`(0,t) ↦ ρ_t`, `t∈Top`, `a_t`, `b_t`, (Sh9), (R)); in R05 the formula `κ_j = ½(k+(2j−1)(t+1))` (Lean `kaJ D j = (k + (2j−1)(t+1))/2`, `t = D.R.t`) stood directly after "ρ=(0,t) with t∈Top".

Changes: in R01 (7) a parenthesis after the ranks: the rank `t` enters only through `N_j`; elsewhere `t` is an element of `A`, as in P7.S1.R01. In R05 `κ_j` is printed as `½(N_{j−1}+N_j−k)` (equal to `½(k+(2j−1)(t+1))`, since `N_{j−1}+N_j−k = k+(2j−1)(t+1)`), identified with the number of P7.S1.R01 (6), with the same clause. The proofs do not change.

This overload is not local: P7.S1.R01 and the global notation table (ρ_t, a_t) use `t` for elements of `A` while C.1 reserves `t` for the rank step. It needs one decision for the whole Part; the two clauses above only remove the ambiguity inside these two statements.

## Items not checked, and notes

- Lean proof bodies: not read (statement audit).
- P7.S5.R07: the statement of the second Lean root `GlobalTheory.ThLoc.LocJets.jetsTwo` is not printed in this file, so there is nothing to compare; the ledger says it is to be stated in P7.S5.R05.
- P7.S5.R07.L2: `WFixed` and the closed formula `fgl` were not unfolded.
- P7.S5.R07.L4 (b), (e) in its general form, the extra claims of (f) (`α ᾱ ≥ 1`, `ᾱL ⊆ L`, finiteness) and the first identity of (g): classical statements with no root in the Lean line; not compared with Lean.
- P7.S4.R09.ledger (iii), and the declaration counts quoted in the ledger remarks: not checked.
- Objects imported from other sections were taken as defined there. Compared with Lean in this audit: `g0`, `dl`, `reps`, `fill`, `kaJ`, `al`, `cG`, `aL`, `bL`, `nP`, `posPl`, `partner`, `IsTopPl`. Not compared: `X''` against `x n X_♭`, `wPl`, `off`, `Sc`, `etaSz`, `LevelFree`/`Qp`, the classes `cls i`.
- Style (not corrected, no effect on content): P7.S4.R11.L1 uses `q` (a reserved letter, the auxiliary prime) for the number of blocks; P7.S4.R01 uses `r` as an index `1≤r≤ν` in (6) and as an orbit representative in (8), each bound locally.
- `P7_S4_a_audit` reports 2 overfull boxes above 10pt, at source lines 156-158 and 168-169 of the section (not at the edited lines).
