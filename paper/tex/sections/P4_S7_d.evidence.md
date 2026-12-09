# Evidence for P4_S7_d (units P4.S7.R14, P4.S7.R15, P4.S7.R12, P4.S7.R18, with split helper lemmas and corollary P4.S7.R12.C1)

Chunk 4 of 5 of Part IV, Section 7 ("Theorem K: the base case and the induction on Witt indices").
Body file: `E:/Riemann Hypothesis/paper/tex/sections/P4_S7_d.tex`.
Blueprint source: `E:/Riemann Hypothesis/paper/blueprint/results_part4.jsonl` (file indices 50--53).

---

## Lean declarations read

### Definitions and bundled specifications (shared across P4.S7.R14--R18)
- `GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels` (`Base`, `Spc`, `Geo`, `Chars`, `Model`, `Model.Pol`, `Model.So`, `Model.SoLoc`, `PolData`, `IsTriple`, `IsMatched`, `PolMatch`, `Match`, `I`, `Decay`, `OneConst`, `Coinv`, `ThetaIntegralsAgree`) (`Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean:1-606`) — STATEMENT-READ (definitions read in full).
- `GlobalTheory.ThK` (`PolData`, `Sig`, `Split2`, `IsCT`, `HasLaw`, `IsLevi`, `IsAut`, `IsCusp`, `SqInt`, `EndA`, `EndB`, `reG`) (`Development/AbelianVarietyTheory/Definitions/Divisors/CTSmallCone.lean:1-363`) — STATEMENT-READ (definitions read in full).
- `PositivityTheory.ThKEnd` (`FinK`, `unip`, `Iwa`, `IAut`, `CTBasic`, `LineMove`, `MatchStab`, `AlphaZero`, `BetaZero`, `AlphaLow`, `TwoStep`, `CuspOfLine`, `OrthIso`, `OrthAn`, `Perp`, `PerpZero`) (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/PlaneRemovalConfiguration.lean:1-156`) — STATEMENT-READ (definitions read in full).
- `PositivityTheory.ThKEnd.Comp` (`RealVanish`, `IZero`, `PolStab`, `ConePol`, `SoMove`) (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/EigenKilling/ConeIntegralFactorisation.lean:1-84`) — STATEMENT-READ (definitions read in full).
- `GlobalTheory.ThK.KConst` (`Development/AbelianVarietyTheory/Definitions/Divisors/MatchingOfParts.lean:12-15`) — STATEMENT-READ.

### Helper Lemmas and Proposition P4.S7.R14 (`res:P4.S7.R14.L1`--`L5`, `res:P4.S7.R14`)
- `PositivityTheory.ThKG.Tow.Levi.exists_loc`, `exists_stab`, `PositivityTheory.ThKG.Tow.iwa` (`Development/WeilBound/ThetaLifts/TowerModels/LeviEx.lean:20-138`) — PROOF-READ.
- `PositivityTheory.ThKG.polData_le`, `pure_eq_pureA` (`Development/WeilBound/ThetaLifts/ConeHypotheses/PureEqPureA.lean:81-93`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Grp.iAut_of`, `perpZero_of` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/UnipotentGroups/PerpZeroOf.lean:29-65`) — PROOF-READ.
- `PositivityTheory.ThKEst.sigRapid` (`Development/WeilBound/ThetaLifts/FrameEstimates/CuspRapid.lean:35-39`) — STATEMENT-READ.
- `PositivityTheory.ThKEst.CuspR.exists_herm`, `unipRad_eq`, `level`, `cuspRapid_of` (`Development/WeilBound/ThetaLifts/FrameEstimates/CuspRapidOf.lean:41-62, 153-178, 224-237, 313-331`) — PROOF-READ.
- `PositivityTheory.ThKEst.LinDerPf.adj_iff`, `mainM`, `uat_prod`, `uat_ext`, `linDer_of` (`Development/WeilBound/ThetaLifts/FrameEstimates/LinDer.lean:35-165`) — PROOF-READ.
- `PositivityTheory.ThKEst.LinDerPf.coords` (`Development/WeilBound/ThetaLifts/FrameEstimates/LinDerA.lean:171-231`) — PROOF-READ.
- `PositivityTheory.ThKEst.umg_cj_mem`, `umgSmooth_of` (`Development/WeilBound/ThetaLifts/FrameEstimates/UMGSmooth.lean:24-49`) — PROOF-READ.
- `PositivityTheory.ThKEst.UMGS.contDiff_comp_pr` (`Development/WeilBound/ThetaLifts/FrameEstimates/UMGSmoothA.lean:155-183`) — PROOF-READ.
- `PositivityTheory.ThKEst.exists_soFin`, `polData_sum`, `sig_nice`, `sigRapid_of` (`Development/WeilBound/ThetaLifts/FrameEstimates/SigRapid.lean:21-134`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Cusp.cuspOfLine_of_keys`, `wh_two` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/CuspidalAverages/CuspOfLineOfKeys.lean:90-199`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Cusp.Key.acts_of_reads`, `exists_loc`, `keyThree_of_locThree`, `exists_torus`, `two`, `keyTwo_of_locTwo_vacBar` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/CuspidalAverages/ActsOfReads.lean:23-708`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Cusp.Key.yy` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/CuspidalAverages/ExistsCond.lean:129-130`) — STATEMENT-READ.
- `PositivityTheory.ThKEnd.Cusp.av_line` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/CuspidalAverages/AvLine.lean:31-56`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Cusp.locSupp`, `locThree` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/CuspidalAverages/LocalFieldT2Space.lean:191-257`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Cusp.dead` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/CuspidalAverages/ZariskiLocallyAffineLine.lean:167-204`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Cusp.kill_coef` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/CuspidalAverages/KillCoef.lean:14-61`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Orth.orthIso_fin` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/OrthogonalDecomposition/SigThConstFin.lean:25-29`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Orth.sigThConst_of`, `orthIso_of` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/OrthogonalDecomposition/SigThConstOf.lean:22-65`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Orth.locDecomp_of` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/OrthogonalDecomposition/LocDecompOf.lean:151-186`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Orth.pairLoc_of` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/OrthogonalDecomposition/PairLocOf.lean:123-147`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Orth.qht_unbdd`, `thZero_of` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/OrthogonalDecomposition/QhtUnbdd.lean:25-110`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Orth.gen_cont`, `gen_perp`, `rapid_bound`, `thAut_of`, `thPerp_of` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/OrthogonalDecomposition/RapidBound.lean:24-128`) — PROOF-READ.
- `GlobalTheory.ThK.Dbl.cusp_lift`, `cusp_re`, `isCT_of_cusp`, `orthAn_of` (`Development/WeilBound/ThetaLifts/LatticeBasics/OrthAn.lean:73-410`) — PROOF-READ.
- `GlobalTheory.ThK.Dbl.unfoldC` (`Development/WeilBound/ThetaLifts/LatticeBasics/UnfoldC.lean:109-201`) — PROOF-READ.
- `GlobalTheory.ThK.Dbl.ct_zero` (`Development/WeilBound/ThetaLifts/LatticeBasics/CuspLift.lean:52-163`) — PROOF-READ.
- `PositivityTheory.ThKEst.Sq.triplePair_holds`, `sqInt_of_leaves` (`Development/WeilBound/ThetaLifts/FrameEstimates/InitialPairs/TriplePairHolds.lean:21-32`) — PROOF-READ.
- `PositivityTheory.ThKEst.Sq.square_integrable_of_lattice_torus` (`Development/WeilBound/ThetaLifts/FrameEstimates/InitialPairs/SquareIntegrableOfLatticeTorus.lean:134-152`) — PROOF-READ.
- `PositivityTheory.ThKEst.Sq.square_integrable_integral_holds` (`Development/WeilBound/ThetaLifts/FrameEstimates/InitialPairs/SquareIntegrableIntegralHolds.lean:72-93`) — PROOF-READ.
- `PositivityTheory.KCo.nu_statement` (`Development/WeilBound/CoreStatements/LocallyConstantCoinvariants/ContinuousFinId.lean:198-268`) — PROOF-READ (nontriviality of $\nu_{v_1}$ at $v_1$).
- `GlobalTheory.ThK.Dbl.goodNe` (`Development/WeilBound/ThetaLifts/LatticeBasics/GoodNe.lean:61-63`) — PROOF-READ.
- `CompanionTheory.LimBd.URep.SqInt` (`CompanionTheory/AutomorphicTheory/SchurLimitBounds/SchurOrthogonality/SchurOrthogonality.lean:63-64`) — STATEMENT-READ (confirmed false census root, unrelated to theta-integral square-integrability).

### Helper Lemma and Proposition P4.S7.R15 (`res:P4.S7.R15.L1`, `res:P4.S7.R15`)
- `PositivityTheory.ThKEnd.Grp.decomp_of`, `match_inf`, `match_fin`, `matchStab_of` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/UnipotentGroups/TendstoIndMul.lean:189-353`) — PROOF-READ.
- `PositivityTheory.ThKEnd.comp_zero`, `baseB`, `stepB`, `sumB`, `diff_data`, `endB_of`, `endA_of` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/TowerCodimensionTwo.lean:52-223`) — PROOF-READ.

### Helper Lemmas, Proposition P4.S7.R12, and Corollary P4.S7.R12.C1 (`res:P4.S7.R12.L1`--`L5`, `res:P4.S7.R12`, `res:P4.S7.R12.C1`)
- `PositivityTheory.ThKEnd.Grp.exists_abs_gt`, `ctBasic`, `lineMove` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/UnipotentGroups/ExistsAbsGt.lean:92-169`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Comp.PR.polRange_of` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/EigenKilling/PolRange.lean:97-165`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Comp.fockAction_first_eq`, `noForm` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/EigenKilling/FockActionFirstEq.lean:135-202`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Comp.realVanish_of` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/EigenKilling/RealVanishOf.lean:60-113`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Comp.dom_conv`, `iZero_of`, `soMove_of`, `conePol_of` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/EigenKilling/SubMemKer.lean:84-252`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Comp.SoL.eigen_kill_set`, `corank_one`, `lift`, `soLower_of` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/EigenKilling/EigenKillSet.lean:76-813`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Comp.bigAny_of`, `smallAny_of` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/EigenKilling/SmallAnyOf.lean:16-21`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Comp.small`, `alphaZero_of`, `betaZero_of`, `alphaLow_of`, `polStab_of` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/EigenKilling/AlphaZeroOf.lean:50-189`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Two.sigMod_of`, `sigSplit_of` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/SignatureSplitting/SigSplitOf.lean:14-60`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Two.two_orders`, `two_kill` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/SignatureSplitting/SpanPairIff.lean:115-253`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Two.Bump.zero`, `kill_ind` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/SignatureSplitting/ConvCont.lean:53-73, 183-200`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Two.twoStep_of'`, `twoStep_of` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/SignatureSplitting/TwoStepOf.lean:22-105`) — PROOF-READ.
- `PositivityTheory.Sph.Tr.endAB_sph` (`Development/WeilBound/ThetaLifts/SphericalLattices/SphericalClosure/EndCore.lean:64-251`) — PROOF-READ.

### Theorem P4.S7.R18 (`res:P4.S7.R18`)
- `PositivityTheory.ThKG.Leaves.nz_move`, `const_of`, `nzV`, `claim_of`, `below`, `polConst_of`, `isConst_of`, `kConst` (`Development/WeilBound/ThetaLifts/ConeHypotheses/CtSmallCone.lean:59-199`) — PROOF-READ.
- `PositivityTheory.ThKG.agree_of_leaves` (`Development/WeilBound/ThetaLifts/AgreeOfLeaves.lean:7-9`) — PROOF-READ.
- `PositivityTheory.Sph.Tr.closeSph` (`Development/WeilBound/ThetaLifts/SphericalLattices/SphericalClosure/CloseSph.lean:28-194`) — PROOF-READ.
- `PositivityTheory.ThKR.theoremK_head2_of_mod`, `theoremK_head2` (`Development/WeilBound/ThetaLifts/Reductions/FiniteClosure/TheoremKOfMod.lean:14-28`) — PROOF-READ.

---

## Sketch vs Lean Disagreements (and Resolutions)

1. **`P4.S7.R14` — Scope of `OrthAn` and splitting**:
   - The blueprint sketch/note implied `OrthAn` covers the purely anisotropic corner ($p=q=0$) or stated it without explicitly distinguishing which side is anisotropic. In Lean (`PlaneRemovalConfiguration.lean:142-147`, `OrthAn.lean:333-410`), `OrthAn` asserts vanishing of $\int_{\mathcal F} I(\Phi)\,\overline f\,d\mu$ whenever $p=0$ and $q\ge 1$, and vanishing of $\int_{\mathcal F} I'(\Phi')\,\overline f\,d\mu$ whenever $q=0$ and $p\ge 1$. Combined with `OrthIso` ($p\ge 1$ on $V$, $q\ge 1$ on $V'$), orthogonality of cuspidal differences in $\mathcal V$ holds on **both** sides whenever $p+q\ge 1$. Printed verbatim from Lean.
   - `P4.S7.R14.lean_roots` included `CompanionTheory.LimBd.URep.SqInt`, which is an unrelated definition in Schur orthogonality; the actual theta-integral square-integrability predicate is `GlobalTheory.ThK.SqInt`, proved via `PositivityTheory.ThKEst.Sq.sqInt_of_leaves`.
   - Resolved the `Split REQUIRED` / tracing queue (`cuspRapid_of`, `umgSmooth_of`, `linDer_of`, plus `OrthAn`) into five numbered helper lemmas `res:P4.S7.R14.L1`--`L5` placed directly before `res:P4.S7.R14`.

2. **`P4.S7.R15` — Named hypotheses and `MatchStab`**:
   - The `note` of `P4.S7.R15` flagged `NAMED HYPOTHESES: P4.S7.R12`, but Lean's `endB_of` and `endA_of` require five explicit fields `AlphaZero`, `BetaZero`, `AlphaLow`, `TwoStep`, and `LineMove`, plus `Iwa` and `MatchStab`. In `P4_S7_d.tex`, `Iwa` and `MatchStab` are proved directly before `R15` (as `res:P4.S7.R14.L1` and `res:P4.S7.R15.L1`), while `AlphaZero`, `BetaZero`, `AlphaLow`, `TwoStep`, and `LineMove` are stated as the explicit hypotheses `(H1)`--`(H5)` of `res:P4.S7.R15` and discharged unconditionally by `res:P4.S7.R12` and `res:P4.S7.R12.C1`.

3. **`P4.S7.R12` — Unsplit tracing queue and `endAB_sph`**:
   - Tagged `UNSPLIT (8 pp)` in the blueprint. Full reading of `ExistsAbsGt`, `RealVanishOf`, `FockActionFirstEq`, `PolRange`, `SubMemKer`, `EigenKillSet`, `SmallAnyOf`, `AlphaZeroOf`, `SigSplitOf`, `SpanPairIff`, `ConvCont`, `TwoStepOf`, and `EndCore` resolves the proof into five numbered helper lemmas `res:P4.S7.R12.L1`--`L5` proving `(H5)` and `(H4)` and reducing `(H1)`--`(H3)` to clean applications of `res:P4.S7.R08` and archimedean functional vanishing `res:P4.S7.R12.L2`.
   - Because `PositivityTheory.Sph.Tr.endAB_sph` (`EndCore.lean:64-251`) assembles the unconditional endgame propositions `EndA` and `EndB` from `R15` and `R12` (whereas `P4.S7.R15` precedes `P4.S7.R12` in file order), `endAB_sph`, `GlobalTheory.ThK.EndA`, and `GlobalTheory.ThK.EndB` are formulated cleanly as Corollary `res:P4.S7.R12.C1` immediately following `res:P4.S7.R12`.

4. **`P4.S7.R18` — Bundle boundary with `P4.S7.R19`**:
   - In Lean, `ThetaIntegralsAgree` (`WeilTensorModels.lean`) bundles `(Decay ∧ OneConst ∧ Coinv)` (`kConst` / `KConst`) together with `StepBeta` and `StepAlpha`, so `CtSmallCone.lean`, `AgreeOfLeaves.lean`, `CloseSph.lean`, and `TheoremKOfMod.lean` prove `kConst`, `kBeta`, and `kAlpha` inside the same strong induction on $p+q$. Following the blueprint partition into `P4.S7.R18` (Statement of Theorem K: convergence/rapid decay, unique non-zero proportionality constant on matched pairs, coinvariants and $S_o$-stability) and `P4.S7.R19` (step formulas along hyperbolic planes, written in `P4_S7_e.tex`), `res:P4.S7.R18` proves `Decay`, `OneConst`, and `Coinv` without making any forward reference to `P4.S7.R19`.
   - `P4.S7.R03` sits at file order index 47 (before index 53 `P4.S7.R18`), so `P4.S7.R06`'s explicit constancy hypothesis is already discharged unconditionally before `R18`'s base case $p=q=0$.

---

## Extra Dependencies Used (beyond JSONL `deps`)

All references point strictly earlier in Part IV or Appendix A (valid topological order):
- **For `P4.S7.R14`** (JSONL `deps`: `P4.S2.R06`, `P4.S3.R10`, `P4.S3.R13a`, `P4.S7.R02`, `P4.S7.R08`, `P4.S7.R03`):
  Also uses `P4.S1.R01`, `P4.S1.R02`, `P4.S1.R03`, `P4.S1.R04` (`ThetaBasic`), `P4.S1.R05` (`SiegelSetUnitary`, `WeilConv`, `FinVolU`), `P4.S1.R06` (`SoDecay`, `SoCont`, `KDecay`), `P4.S6.R01`, `P4.S6.R07`, `P4.S6.R08`, `P4.S7.R01` (`LocDist`), `P4.S7.R07` (`TowerA`/`B`, `Levi`, Cartan realignment), `P4.S7.R17` (`NonZeroAn`, used by `orthAn_of`), and `A.6.3` (rapid decay of cuspidal smooth automorphic forms of uniform moderate growth on Siegel sets).
- **For `P4.S7.R15`** (JSONL `deps`: `P4.S7.R07`, `P4.S7.R08`, `P4.S7.R14`):
  Also uses `P4.S1.R03` (open-compact finite stabilisation in `R15.L1`), `P4.S1.R06` ($S_o$-stability), `P4.S6.R04` ($K_\infty$-equivariance in `R15.L1`), and `P4.S6.R07` (`LocalMatching` in `R15.L1`). (And hypotheses `(H1)`--`(H5)` are explicitly discharged in `P4.S7.R12` / `P4.S7.R12.C1`, as noted in the statement preamble; no forward `\cref` appears inside the proof of `R15`.)
- **For `P4.S7.R12`** (JSONL `deps`: `P4.S1.R06`, `P4.S3.R13b`, `P4.S6.R04`, `P4.S6.R07`, `P4.S7.R01`, `P4.S7.R02`, `P4.S7.R08`, `P4.S7.R16`, `P4.S7.R14`, `P4.S7.R15`, `A.4.3`):
  Also uses `P4.S1.R03`, `P4.S1.R04`, `P4.S1.R05` (`WeilConv`, unimodularity, Siegel bounds), `P4.S6.R01`, `P4.S6.R08` (`MatchEx`, `PolDense`), `P4.S7.R07` (`CfgA`, `CfgB`, `Levi`), and `P4.S7.R10` (`ConeIntegralFactorisation`, used in `conePol_of`).
- **For `P4.S7.R18`** (JSONL `deps`: includes `P4.S1.R03`, `R05`, `R06`, `P4.S6.R04`, `R07`, `R08`, `P4.S7.R07`, `R08`, `R16`, `R17`, `R06`, `R03`, `R11`, `R14`, `R15`, `R12`):
  Also uses `P4.S6.R01` (definitions of `Admissible`, `Matched`, `PolMatch`).

---

## STATEMENT PASS (`Ready C` unfolding tables)

### Unit `P4.S7.R14`
| Lean identifier | Unfolded mathematical formulation in `P4_S7_d.tex` |
|---|---|
| `Sig B G om om'` | Difference space $\mathcal V(B,G,\Weil,\Weil') := \{I(\Phi)-I'(\Phi') \mid \Phi\in\mathrm{PolData}(B,M),\ \Phi'\in\mathrm{PolData}(B,M')\cap S_o(M',\psi,\tau_1)\}$ |
| `IsCusp G.W f` | Continuous left $\U(W)(F)$-invariant function whose integral over any fundamental domain of $[N_U]$ vanishes for every non-zero totally isotropic subspace $U\subseteq W$ |
| `sigRapid` | Every cuspidal $f\in\mathcal V$ is $C^\infty$ along finite tuples of real one-parameter unitary curves and satisfies $\abs{f(h)}\,\mathrm{qht}(h)^N\le C_N$ |
| `CuspOfLine` | Vanishing of the constant term along $N_{H'}$ for a single adapted hyperbolic plane $H'$ in $W$ implies cuspidality of $f\in\mathcal V$ |
| `OrthIso`, `OrthAn` | $L^2(\mathcal F,\mu)$-orthogonality of cuspidal $f\in\mathcal V$ to all $I(\Phi)$ (whether $p\ge 1$ or $p=0,q\ge 1$) and $I'(\Phi')$ (whether $q\ge 1$ or $q=0,p\ge 1$) |
| `SqInt`, `PerpZero` | Square-integrability of every $I(\Phi)$ and $I'(\Phi')$ on $\mathcal F$; orthogonal vanishing in $\mathcal V$ |

### Unit `P4.S7.R15`
| Lean identifier | Unfolded mathematical formulation in `P4_S7_d.tex` |
|---|---|
| `FinK σ B G.W` | Subgroup $K_{W,\mathrm{fin}}\le\U(W)(\A_F)$ of elements commuting at every real place $w$ with the Cartan involution $\theta_w$ |
| `MatchStab` | Helper Lemma `res:P4.S7.R15.L1`: $\Weil'(1,k)$ preserves $S_o(M',\psi,\tau_1)$ and $(\Weil(1,k)\Phi,\Weil'(1,k)\Phi')$ remains polynomially matched for $k\in K_{W,\mathrm{fin}}$ |
| `AlphaZero`, `BetaZero`, `AlphaLow`, `TwoStep`, `LineMove` | Explicit numbered hypotheses `(H1)`--`(H5)` in `res:P4.S7.R15` |
| `Split2 W₁ H' X ...`, `IsLevi H' 1 h₁ l` | Constant-term splitting $(f_\alpha,f_\beta)$ along $N_{H'}$ and Levi elements $l(h_1)$ acting as $(1,h_1)$ on $H'\oplus W_1$ |
| `EndB`, `EndA` | Clauses `(a)` ($q\ge 1$, $\beta$-part proportionality forces $I(\Phi)=c\,I'(\Phi')$) and `(b)` ($q=0,p\ge 1$, $\alpha$-part proportionality forces $I(\Phi)=c\,I'(\Phi')$) |

### Unit `P4.S7.R12`
| Lean identifier | Unfolded mathematical formulation in `P4_S7_d.tex` |
|---|---|
| `CTBasic`, `LineMove` | Helper Lemma `res:P4.S7.R12.L1`: existence of $\abs{t}_{\A_E}>1$, $\C$-linearity and individual $N_{H'}$-invariance of split constant terms, and Witt-conjugation transport `(H5)` |
| `RealVanish`, `IZero` | Helper Lemma `res:P4.S7.R12.L2`: vanishing of archimedean $\U(X)(F_\infty)$-invariant continuous functionals under $\abs{m(w)}>d$ and $\min(r',s')<\min(r,s)$, and resulting vanishing of $I$ |
| `SoMove` | Helper Lemma `res:P4.S7.R12.L3`: modifying $\Phi'$ modulo $\mathrm{aug}_{v_1}(\Weil')$ so that $I'(\Psi)=I'(\Phi')$ and $e_0(\Psi)\in S_o(M_1,\psi,\tau_1)$ |
| `PolStab`, `ConePol`, `small` | Helper Lemma `res:P4.S7.R12.L4`: stability of $\mathrm{PolData}$ under $K_{W,\mathrm{fin}}$, cone polynomiality $C_{\mathrm{cone}}(\Phi)\in\mathrm{PolData}(B,M_1)$, and $V'$-side reduction of $f_\alpha$ |
| `TwoStep` | Helper Lemma `res:P4.S7.R12.L5`: $\mathrm{SL}_2$-contraction discharging `(H4)` |
| `AlphaZero`, `BetaZero`, `AlphaLow`, `TwoStep`, `LineMove` | Proposition `res:P4.S7.R12`: unconditional discharge of `(H1)`--`(H5)` |
| `endAB_sph`, `EndA`, `EndB` | Corollary `res:P4.S7.R12.C1`: unconditional validity of conclusions `(a)` and `(b)` of `res:P4.S7.R15` |

### Unit `P4.S7.R18`
| Lean identifier | Unfolded mathematical formulation in `P4_S7_d.tex` |
|---|---|
| `Decay` | Clause `(a)`: absolute convergence of $I(\Phi)$ on $\mathcal S((V\otimes W)(\A_F))$, rapid decay in $\mathrm{qht}(g)$ and moderate growth in $\mathrm{ht}(h)$ of $\theta'(\Phi';g,h)$ for $\Phi'\in S_o(M',\psi,\tau_1)$ |
| `OneConst` | Clause `(b)`: for any local matching $(B,G,X,\Weil,\Weil',R,R_f)$, existence of non-vanishing $\Phi'\in S_o(M',\psi,\tau_1)$ and unique $c\in\C^\times$ with $I(\Phi)=c\,I'(\Phi')$ on all matched pairs |
| `Coinv` | Clause `(c)`: kernels of $p_v,p'_v$ equal $\mathrm{aug}_v(\Weil),\mathrm{aug}_v(\Weil')$ at good split $v\notin T_X$, surjectivity of $p'_v|_{S_o^{\mathrm{loc}}}$, factorisation of $\mathrm{aug}_v(\Weil')$-invariant functionals, and $\Weil'$-invariance of $S_o(M',\psi,\tau_1)$ |

No Lean identifier or census label remains in any printed statement or running text outside `\Lean{...}` and `\LeanRef{...}`.

---

## DELEGATED TO THE FORMALIZATION (routine verifications of kind (c))

Every inline `(formalized as \LeanRef{...})` in `P4_S7_d.tex` corresponds 1-to-1 to a verified routine declaration below:

1. `PositivityTheory.ThKG.polData_le` (`PureEqPureA.lean:87-93`) — PROOF-READ; unfolding the $\C$-span definition places every $\Phi\in\mathrm{PolData}(B,M)$ in $\mathcal S((V\otimes W)(\A_F))$.
2. `PositivityTheory.ThKEst.LinDerPf.adj_iff` (`LinDer.lean:35-50`) — PROOF-READ; direct matrix conjugate-transpose algebra showing $J_\infty^{-1}Y^T\overline{J_\infty}=-Y \iff Y_w^T J_w+J_w\overline{Y_w}=0$ for every real place $w$.
3. `PositivityTheory.ThKEst.LinDerPf.uat_ext` (`LinDer.lean:121-133`) — PROOF-READ; two adelic unitary elements trivial at all finite places and equal at every archimedean embedding are equal.
4. `PositivityTheory.ThKEst.umg_cj_mem` (`UMGSmooth.lean:24-35`) — PROOF-READ; conjugation by an adelic unitary element preserves real one-parameter unitary curves.
5. `PositivityTheory.ThKEst.CuspR.exists_herm` (`CuspRapidOf.lean:41-62`) — PROOF-READ; scaling a skew-hermitian form matrix $J$ by $c=\sigma(x)-x\in E^\times$ produces a non-degenerate hermitian form matrix $c J^\sigma$.
6. `PositivityTheory.ThKEst.CuspR.unipRad_eq` (`CuspRapidOf.lean:153-178`) — PROOF-READ; unfolding definitions identifies $N_U$ for isotropic column spans with the unipotent radical predicate of Siegel reduction.
7. `PositivityTheory.ThKEst.CuspR.level` (`CuspRapidOf.lean:224-237`) — PROOF-READ; topological extraction of an open compact finite-place stabiliser subgroup from right invariance on an identity neighbourhood among finite-place elements.
8. `PositivityTheory.ThKEst.polData_sum` (`SigRapid.lean:65-76`) — PROOF-READ; unfolding the span definition writes any $\Phi\in\mathrm{PolData}(B,M)$ as a finite sum of pure Schwartz--Bruhat tensors.
9. `PositivityTheory.ThKEst.Sq.triplePair_holds` (`TriplePairHolds.lean:21-28`) — PROOF-READ; elementary arithmetic verifying the convergent-range inequalities $2p+(a+a')<2a$, $a+(p+q)<a+a'$, $2(p+q)+2\le a'$, and $2a'<a+a'$ from goodness of $G$.
10. `PositivityTheory.ThKEnd.diff_data` (`TowerCodimensionTwo.lean:163-181`) — PROOF-READ; $\C$-linearity of $I'$ and of constant-term splittings places $I(\Phi)-c\,I'(\Phi')$ in $\mathcal V$ with splitting $(f_\alpha-c\,f'_\alpha,\ f_\beta-c\,f'_\beta)$.
11. `PositivityTheory.ThKEnd.comp_zero` (`TowerCodimensionTwo.lean:52-59`) — PROOF-READ; by Iwasawa decomposition, left $N_{H'}$-invariance and a Levi equivariance law propagate vanishing on $l(h_1)k$ ($k\in K_{W,\mathrm{fin}}$) to all of $\U(W)(\A_F)$.
12. `PositivityTheory.ThKEnd.Grp.exists_abs_gt` (`ExistsAbsGt.lean:92-108`) — PROOF-READ; explicit construction of an idele equal to $2$ at archimedean places and $1$ at finite places giving adelic norm $>1$.
13. `PositivityTheory.ThKEnd.Comp.dom_conv` (`SubMemKer.lean:84-113`) — PROOF-READ; dominated convergence in the archimedean Schwartz variable gives continuity of $f\mapsto I(f\otimes\varphi)(h)$ for fixed convergent finite-place $\varphi$.
14. `PositivityTheory.ThKEnd.Comp.smallAny_of` (`SmallAnyOf.lean:19-21`) — PROOF-READ; routine assembly unboxing the small-cone evaluation-at-$(\alpha,a'/2)$ constant-term formula from its component hypotheses.
15. `PositivityTheory.ThKEnd.Comp.bigAny_of` (`SmallAnyOf.lean:16-18`) — PROOF-READ; routine assembly unboxing the big-cone evaluation-at-$(\beta,a/2)$ constant-term formula from its component hypotheses.
16. `PositivityTheory.ThKG.pure_eq_pureA` (`PureEqPureA.lean:81-86`) — PROOF-READ; identifying a placewise finite-place pure tensor with its restricted adelic product presentation inside $\mathcal S((V\otimes W)(\A_F))$.

---

## Ledger entries

None. Every unit (`P4.S7.R14`, `P4.S7.R15`, `P4.S7.R12`, `P4.S7.R18`), helper lemma (`P4.S7.R14.L1`--`L5`, `P4.S7.R15.L1`, `P4.S7.R12.L1`--`L5`), and corollary (`P4.S7.R12.C1`) has its full mathematical proof reconstructed from `PROOF-READ` Lean sources.

---

## Build check

Compiled after referee repairs with `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P4_S7_d.tex" --name P4_S7_d` and audited with `E:/Riemann Hypothesis/paper/tex/build/scratch_P4_S7_d_referee/lint.py`:
- Status: `OK` (`pages=28`; `pdf=E:\Riemann Hypothesis\paper\tex\build\P4_S7_d\main.pdf`).
- Undefined control sequences: `0`.
- Multiply defined labels: `0`.
- Overfull `\hbox` > 10pt: `0` (`max 8pt`).
- Undefined references: `129` (all external references to `res:P4.S1.*`, `res:P4.S2.*`, `res:P4.S3.*`, `res:P4.S6.*`, `res:P4.S7.R01`--`R11`, `res:P4.S7.R16`, `res:P4.S7.R17`, `res:P4.S7.R19`, and `res:A.6.3`; every internal label `res:P4.S7.R12*`, `res:P4.S7.R14*`, `res:P4.S7.R15*`, `res:P4.S7.R18` resolves cleanly and every `\cref` exists in `sections/*.tex` or `res:A.6.3`).
- Total Lean declarations in `\Lean{...}` and `\LeanRef{...}` verified against `rhq.py sql`: `149` total (`133` in `\Lean{...}` + `16` `\LeanRef` pointers), `0` missing.

---

## REVIEW RESPONSES

Referee review recorded in `E:/Riemann Hypothesis/paper/tex/reviews/P4_S7_d.review.md` (`STATEMENT AUDIT` before repair: `4` `EXACT`, `7` `DEVIATION`, `5` `WRONG` across 16 numbered results; `0` blockers, `6` major issues). All identified issues were repaired in place in `E:/Riemann Hypothesis/paper/tex/sections/P4_S7_d.tex`:

1. **`P4.S7.R14.L1` (C.1 symbols and `IsPlane` phrasing):** Replaced reserved letters `d,d_1,r,s,x,u,t,m,k` in part `(a)` with `\mathsf d,\mathsf d_1,\mathsf r,\mathsf s,\mathsf g,\mathsf t,\mathsf m,\mathsf k` and stated the non-degeneracy and hyperbolic-plane splitting relations of `Iwa` explicitly alongside the orthogonal direct sum.
2. **`P4.S7.R14.L2` (`UMG` hypotheses, `adj` conjugation, and `\Lean` first root — MAJOR):**
   - Removed the false *"translation-invariant"* and single uniform-$C$ claims in part `(a)`, replacing them with Lean's exact `UMG` hypotheses (per-element moderate-growth constant $C_{f_1}$ with shared exponent $\mathsf k$, and closure under real one-parameter directional derivatives at every basepoint $h$, over CM data $(E/F,\sigma,(\mathrm{emb}_w)_w)$); added `UMGSmooth`, `umgSmooth_of`, `CuspRapid`, `cuspRapid_of` to `\Lean` ahead of `sig_nice`/`sigRapid`.
   - Rewrote the part `(a)` coordinate/conjugation proof using evaluation at general basepoints $h$ and conjugation invariance `umg_cj_mem` instead of translation invariance, and corrected the anti-involution formula to $a(Y)_w := \overline{J_w^{-1} Y_w^{\mathsf T} J_w}$ matching `LinDerPf.adj_iff`.
   - Rewrote part `(b)` proof to apply `polData_sum`, finite-place $S_o$-projection, and differentiation within the polynomial-Fock family `{I(f_1 \otimes \varphi_i)}`, `{I'(f'_1 \otimes \psi'_j)}`.
3. **`P4.S7.R14.L3` (Statement `IsPlane`, proof $\chi_v$ sign, and symbol clashes — MAJOR):**
   - Relaxed *"adapted hyperbolic plane"* to *"hyperbolic plane splitting ... with non-degenerate orthogonal complement"* (`IsPlane`).
   - Corrected the column-shift equivariance law from $\chi_v(\rho(e_{i+1}))^{-1}$ to $\chi_v(\rho(c_{i+1}))$ (no inverse) matching `ActsOfReads.wh_transv` and `LocalFieldT2Space.locThree`.
   - Resolved internal symbol clashes (`r` -> `\mathsf j` / `\varrho`, `e_i` -> `c_i` / `\mathbf e_{c_i}`, `c` -> `\mathsf c_0`) and wrote the cutoff explicitly using `\pos{2i-\mathsf c_0+1}`.
4. **`P4.S7.R14.L4` (Proof citations):** Replaced erroneous citations `\cref{res:P4.S6.R01}` for $\nu_{v,\tau}(\varpi_v)\ne 1$ and $\nu_{v_1}\ne 1$ with `\cref{res:P4.S7.R03}`~(a) (`GoodNe.goodNe`).
5. **`P4.S7.R14.L5` & `P4.S7.R14` (Quantifier scope, `ExpSo` $\tfrac12$-factor, and `\Lean` roots — MAJOR):**
   - Moved the universal quantifier binding $(\mu,\mathcal F)$ before `(a)`--`(c)` in `R14.L5` and scoped $(\mu,\mathcal F)$ explicitly in `R14`~(b) and~(c); added `sig_nice` and `UMGSmooth` to `R14` `\Lean` and relaxed `(a)` to `IsPlane`.
   - In `R14.L5`~(a), renamed double-coset representative `q` -> `\xi` and added `(e)` to `\cref{res:P4.S7.R08}`~(a),(e) for Configuration~A.
   - In `R14.L5`~(b), introduced distinct rank bound $\mathsf r_{V'}$ and restored the exact `ExpSo` inequality $\tfrac12 Q(a',\mathsf d;s,t) - m_0 E_{\mathrm{exc}}(s,t) \le \rho_2(a',s) + \tfrac12\rho_2(\mathsf d,t) - \dots$ and scaling $N_0 := \ceil{2Dm_0}$ ($D=[E:\Q]$) matching `SquareIntegrableOfLatticeTorus.lean`.
6. **`P4.S7.R15` & `P4.S7.R12.L1`, `L5`, `R12`, `R12.C1` (`AlphaZero`/`AlphaLow`/`TwoStep`/`LineMove` faithfulness):**
   - Restored `W₁.IsSkew` of signature $\sig{\mathsf r}{\mathsf s}$ in `(H1)`, general `PlaneRemovalConfiguration` with admissible triples in `(H3)`, universal quantification over all $f_1\in\mathcal V(G_1)$ satisfying `IsLow` in `(H4)`, and `IsPlane` (hyperbolic plane splitting with non-degenerate complement) in `(H4)`, `(H5)`, and `R12.L1`~(b)--(c); noted $0$-indexed positions $(i_0,i_1)$ in `R15` and `R12.C1` and replaced $t^k$ ($k\to\pm\infty$) in `R12.L1`~(b) proof with the single idele $\mathsf t$ (`\abs{\mathsf t}_{\A_E}>1`) argument of `ExistsAbsGt.lean`.
7. **`P4.S7.R12.L2` (Fock derivation sign and block choice — MAJOR):**
   - Renamed C.1 reserved letters to `\mathsf n,\mathsf d,\mathsf r,\mathsf s,\mathsf r',\mathsf s',\mathsf m` and wrote $\mathcal S((X\otimes W)(F_\infty))$ in `(a)`.
   - Corrected the scalar sign $\kappa_\epsilon := -\frac{\mathsf m(w)}{2}-\epsilon\,\frac{\mathsf r'-\mathsf s'}{2}$, the sign regimes ($\kappa_\epsilon>0$ when $\mathsf m(w)<-(\mathsf r'+\mathsf s')$ vs $\kappa_\epsilon<0$ when $\mathsf m(w)>\mathsf r'+\mathsf s'$), and the reversed block selection via `D_{-\epsilon}^{\mathrm{opp}}(w_0,v)=-D_\epsilon(v,w_0)` matching `FockActionFirstEq.lean:78-201`.
8. **`P4.S7.R12.L3` & `P4.S7.R12.L4` (Missing $K(\widehat{L_V})=\widehat{L_V}$, `(r₁,s₁)`/`IsPair`, and undefined `I'_1` — MAJOR):**
   - Removed the redundant hypothesis `\mathsf d_1\ge 1` in `R12.L3` and restored the skew-hermitian signature $\sig{\mathsf r_1}{\mathsf s_1}$ on $W_1$ and good Weil-pair datum $(B,M_1,\alpha,\alpha/\beta,\Weil_1)$ in `R12.L3` and `R12.L4`~(c); fixed `\cref{res:P4.S7.R03}`~(a) in `R12.L3` proof.
   - Restored the lattice-stabiliser condition $g(\widehat{L_V})=\widehat{L_V}$ (`IsStab B K`), Haar measures $d\mathsf k, d^\times l$, admissibility on $G_1$, and integer parity of $(b+2-a')/2\ge 2$ in `R12.L4`~(b).
   - Defined $I_1:=I_{M_1,\Weil_1}$ and replaced undefined `I'_1` in `R12.L4`~(c) (and defined $I'_1:=I_{M'_1,\Weil'_1}$ alongside $I_1$ in `R12`~(H3)).
9. **`P4.S7.R18` (Unbound `R_f`, reserved letter `t`, and `kConst`/`theoremK_head2` split — MAJOR):**
   - Quantified `(c)` over every local matching $(B,G,X,\Weil,\Weil',R,R_f)$, renamed `t: E\hookrightarrow F_v` to `\tau`, and wrote `\mathsf k_N` in `(a)`.
   - Clarified in the prose introduction before `\cref{res:P4.S7.R18}` how `(a)`--`(c)` prove `(Decay, OneConst, Coinv)` of Theorem K unconditionally from Part IV inputs while the hyperbolic-plane step formulas appear in `\cref{res:P4.S7.R19}`.
10. **Cleanliness & Typesetting Polish:** Removed all markdown artifacts (`*every*`), backticked Lean identifiers (`Low`), field dot-notation (`G_1.W`), and overfull `\hbox` warnings $>10\text{pt}$. All `16` inline `\LeanRef` pointers remain verified `PROOF-READ` and routine.
