# Evidence for P4_S7_a (units P4.S7.R01, P4.S7.R02, P4.S7.R07, P4.S7.R08 with L1--L5, and P4.S7.R16)

Chunk 1 of 5 of Part IV, Section 7 ("Theorem K: the base case and the induction on Witt indices"), written in file order of `E:/Riemann Hypothesis/paper/blueprint/results_part4.jsonl` (lines 39--43).
Body file: `E:/Riemann Hypothesis/paper/tex/sections/P4_S7_a.tex` (564 lines; 559 lines pre-repair).
Census sources: `audit_C11#C11-R36` (`R01`), `C11-R37` (`R02`), `C11-R42` (`R07`), `C11-R43` (`R08`), `C11-R49` (`R16`).

---

## Global Notation and Convention Choices (W6 / Blueprint C.2)

- Reserved letters `x, \varepsilon, b, a, m, k, t, n, f, r, o, q, d, u, u_0, j` follow `macros.tex` and `blueprint.md` C.2.
- Following `P4.S6.R01` and downstream `P4_S7_e.tex`, the symbols $a,a',p,q$ are reserved exclusively for an admissible complementary triple $(B,G,X,\Weil,\Weil')$. In general dual-pair results (`R01`, `R02`, `R07`, `R08.L1--L5`), arbitrary ranks and signatures use $\mathsf n,\mathsf d,\mathsf n_1,\mathsf d_1,\mathsf r,\mathsf s,\mathsf b\in\N$ (where $\mathsf b$ replaces Lean's rank variable `b` in Configurations A and B), arbitrary nonarchimedean local fields use $\mathsf k$ with uniformiser $\varpi$, id\'elic Levi scalings use $\mathsf t,\mathsf t'$, unipotent elements use $\mathsf u$, isotropic vectors use $\mathsf x$, and hyperbolic bases use $(v_+,v_-)$ and $(w_+,w_-)$.
- Since `\thetaSum` is not a global macro in `macros.tex`, the rational theta series of $\Phi\in\mathcal S((X_0\otimes W_0)(\A_F))$ is written $\vartheta(\Phi):=\sum_{\xi\in(X_0\otimes W_0)(F)}\Phi(\xi)$, matching `P4_S7_e.tex`.
- Constant-term splittings along an adapted hyperbolic plane $H'$ in $W$ are written $(f_\alpha,f_\beta)$ (and $(f'_\alpha,f'_\beta)$), matching downstream citations in `P4_S7_e.tex`.
- In `R16`, Lean's integer evaluation exponent `k >= 2` is denoted $\ell\ge 2$ (reserving $k$ per C.2), and $\mathrm{SF}_{B,X}$ / $L^{S_0}(s,\nu)$ match `P4_S7_e.tex`.

---

## Lean Declarations Read and Root Alignment

### Unit `P4.S7.R01` (`res:P4.S7.R01`, *Twisted-equivariant distributions on matrix space*)
Root alignment confirmed (`locDist` proves `LocDist` directly).
- `GlobalTheory.ThK.Dbl.LocDist` (`Development/WeilBound/ThetaLifts/LatticeBasics/PairsStable.lean:80-86`) — STATEMENT-READ (definition).
- `GlobalTheory.ThK.Dbl.locDist` (`Development/WeilBound/ThetaLifts/LatticeBasics/LocDist.lean:11-22`) — PROOF-READ.
- `GlobalTheory.ThK.Dbl.LD.bump_ratio`, `kill_loc` (`Development/WeilBound/ThetaLifts/LatticeBasics/LocDistA.lean:100-158`) — PROOF-READ.
- `GlobalTheory.ThK.Dbl.LD.left_of_right` (`LocDistB.lean:53-141`) — PROOF-READ.
- `GlobalTheory.ThK.Dbl.LD.step_chart`, `step_row`, `step_closed`, `claim` (`LocDistD.lean:21-149`) — PROOF-READ.
- `GlobalTheory.ThK.Dbl.LD.top_cell`, `lt_case`, `eq_case` (`LocDistE.lean:37-144`) — PROOF-READ.

### Unit `P4.S7.R02` (`res:P4.S7.R02`, *Invariance at all good places implies constancy*)
Root alignment confirmed (`constOfGood_of` and standalone `PositivityTheory.SA.constOfGood` both prove `ConstOfGood`).
- `GlobalTheory.ThK.Dbl.ConstOfGood` (`Development/WeilBound/ThetaLifts/LatticeBasics/PairsStable.lean:91-95`) — STATEMENT-READ (definition).
- `GlobalTheory.ThK.Dbl.constOfGood_of` (`Development/WeilBound/ThetaLifts/LatticeBasics/ConstOfGood.lean:131-148`) — PROOF-READ.
- `GlobalTheory.ThK.Dbl.exists_split`, `cA_eIdele`, `exists_h90_eq_of_normOne`, `normOne_mem` (`ConstIdele.lean:1-185`) — PROOF-READ.
- `GlobalTheory.ThK.Dbl.hchar_eq_one`, `closed_eq_top` (`ConstHecke.lean:1-114`) — PROOF-READ.
- `GlobalTheory.Published.StrongApprox.not_isCompact_split` (`Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/NotIsCompactUnivFv.lean:160-232`) — PROOF-READ.
- `GlobalTheory.Published.HeckeLEntireAndNonzeroAtOne_holds` (`Development/AbelianVarietyTheory/Proofs/TwistedOperators/HeckeLEntireAndNonzeroAtOneHolds.lean:112-135`) — PROOF-READ.
- `PositivityTheory.SA.constOfGood` (`Development/WeilBound/CoreStatements/AbelianHeightsDuality/UnitaryDensity/EqTopOfLines.lean:302-319`) — PROOF-READ (self-contained alternative formalization noted in `\ref{rem:P4.S7.R02}`).
- `GlobalTheory.T.unitaryMatrix_eq_prod_quasiReflections` (`Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/UnitaryMatrixEqProdQuasiReflectionsStatement.lean:7-9`) — STATEMENT-READ.

### Unit `P4.S7.R07` (`res:P4.S7.R07`, *Witt-tower configurations and change of model*)
Root alignment confirmed (`TowerB`, `TowerA`, `TowerCodimensionTwo`, `PolRe`, `SigRe`, proved by `towerB_of`, `towerA_of`, `towerCodimensionTwo_of`, `polRe_of2T`, `sigRe_of`).
- `GlobalTheory.ThK.reS`, `reG`, `CfgB`, `CfgA`, `TowerB`, `TowerA`, `PolRe` (`Development/AbelianVarietyTheory/Definitions/Divisors/CTSmallCone.lean:110-202, 317-322`) — STATEMENT-READ (definitions).
- `PositivityTheory.ThKEnd.SigRe`, `TowerCodimensionTwo`, `PlaneRemovalConfiguration` (`Development/WeilBound/ThetaLifts/EigenvalueEndgame/PlaneRemovalConfiguration.lean:95-105`) — STATEMENT-READ (definitions).
- `PositivityTheory.ThKG.Tow.towerB_of`, `towerA_of`, `towerCodimensionTwo_of` (`Development/WeilBound/ThetaLifts/TowerModels/TowerCodimensionTwoOf.lean:32-176`) — PROOF-READ.
- `PositivityTheory.ThKG.Tow.Pln.exists_plane` (`PlaneMain.lean:26-137`) — PROOF-READ.
- `GlobalTheory.UTrans.exists_isotropic_of_indefinite` (`Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/ExistsIsotropicOfIndefinite.lean:117-148`) — STATEMENT-READ.
- `PositivityTheory.ThKG.Tow.Pln.real_plane` (`PlaneReal.lean:94-202`) — PROOF-READ.
- `PositivityTheory.ThKG.Tow.Pln.exists_basis` (`PlaneBas.lean:50-143`) — PROOF-READ.
- `PositivityTheory.ThKG.Tow.modelEx` (`ModelEx.lean:15-35`) — PROOF-READ.
- `PositivityTheory.ThKW.S.weilEx` (`Development/WeilBound/ThetaLifts/Reductions/WeilPairs/WeilPairExistence/WeilEx.lean:49-50`) — PROOF-READ.
- `PositivityTheory.ThKF.cartanMove_of` (`CartanFactorisation/Cartan.lean:79-135`), `PositivityTheory.ThKF.Cart.exists_conj` (`CartanA.lean:311-322`) — PROOF-READ.
- `PositivityTheory.ThKF.real_trans`, `I_move` (`RealTrans.lean:104-139`) — PROOF-READ.
- `PositivityTheory.ThKF.archimedean_matched_maps_compare` (`Reductions/ArchimedeanMatchedMapsCompare.lean:38-63`) — PROOF-READ.
- `PositivityTheory.HoweDualityUnitaryAlt.polRe_of2T` (`MaxFinTOfPublished.lean:6-7`), `GlobalTheory.CompanionTheory.ThetaK.polRe_of2T`, `cmp_finT` (`Development/AutomorphicSpectrum/Proofs/BlockDecomposition/PolReOf2T.lean:31-116`) — PROOF-READ.
- `PositivityTheory.Sph.maxFinT_of` (`SphericalLattices/ThetaSubSup.lean:112-117`) — PROOF-READ.
- `PositivityTheory.ThKCT.soStab_of` (`SmallCones/SoStab.lean:25-29`) — PROOF-READ.
- `PositivityTheory.ThKEnd.Grp.sigRe_of` (`UnipotentGroups/SigReOf.lean:55-66`) — PROOF-READ.

### Helper Lemmas `P4.S7.R08.L1--L5` and Proposition `P4.S7.R08` (*Constant terms of theta integrals along an isotropic line*)
Root alignment confirmed (`cone`, `SplitEx`, `CTBasic`, `CTBigZero`, `CTSmallCone`, `CTBigCone`, `CTSmallZero`, proved via `splitEx_of`, `ctBigZero_of`, `ctSmallCone_of`, `ctBigCone_of`, `ctSmallZero_of`, `ctBasic`). Split into five self-contained helper lemmas (`L1`--`L5`):
- Definitions in `Development/AbelianVarietyTheory/Definitions/Divisors/CTSmallCone.lean:1-268` (`cone`, `shiftA`, `shiftB`, `unip`, `IsCT`, `IsLevi`, `HasLaw`, `Split2`, `ModelChange`, `EvZero`, `EvCone`, `SplitEx`, `CTBigZero`, `CTSmallCone`, `CTBigCone`, `CTSmallZero`) and `PlaneRemovalConfiguration.lean:75-80` (`CTBasic`) — STATEMENT-READ.
- **`L1` (`res:P4.S7.R08.L1`)**:
  - `PositivityTheory.ThKF0.exists_frOK`, `splitR`, `splitL` (`LeviDeterminants/EvFrame.lean:21-39, 72-102`) — STATEMENT-READ.
  - `PositivityTheory.ThKF0.exists_model0` (`ExistsModel0.lean:14-86`) — PROOF-READ.
  - `PositivityTheory.ThKF0.evZero` (`EvZero.lean:4-5`), `evZero_of_adapted` (`EvCone.lean:7-9`), `exists_adapted_model_evaluation` (`ExistsAdaptedModelSkewPlane.lean:12-29`), `adapted_plane_model_compatibility` (`ExistsAdaptedModelTwoPlanes.lean:14-105`) — PROOF-READ.
  - `PositivityTheory.Mix.adelic_estimates_holds` (`MixedModels/AdelicEstimatesHolds.lean:7-9`), `PositivityTheory.ThKF0.isEv_bij_of_adel`, `evCone_of_adel` (`EvAdel.lean:12-80`), `modelChange_of_parts` (`ModelChangeOf.lean:94-157`) — PROOF-READ.
  - `PositivityTheory.ThKCT.Ker.mixAB_of` (`SmallCones/MixABOf.lean:14-56`), `lawsA`, `lawsB` (`ConeLawAB.lean:79-154`, `ConeLaw.lean:1-90`) — PROOF-READ.
- **`L2` (`res:P4.S7.R08.L2`)**:
  - `PositivityTheory.ThKCT.slice_of` (`SmallCones/NormLeSum.lean:192-201`) — PROOF-READ.
  - `PositivityTheory.ThKCT.thetaExp_of`, `evUniq_of` (`SliceSummable.lean:73-142`) — PROOF-READ.
  - `PositivityTheory.ThKCT.Ker.twoExp_of` (`TwoExp.lean:121-188`) — PROOF-READ.
- **`L3` (`res:P4.S7.R08.L3`)**:
  - `PositivityTheory.ThKCT.ctFub_of` (`IntegrableProdOfBound.lean:20-57`) — PROOF-READ.
  - `PositivityTheory.ThKCT.Ker.exists_eich` (`KerUni.lean:72-78`) — PROOF-READ.
  - `PositivityTheory.ThKCT.Ker.constant_term_rational_unipotent_invariant`, `constant_term_anisotropic_integral_zero` (`ConstantTermRationalUnipotentInvariant.lean:117-158`) — PROOF-READ.
  - `PositivityTheory.ThKCT.Ker.constant_term_cone_integral_eq`, `ctKernel_of` (`Kernel.lean:75-178`) — PROOF-READ.
- **`L4` (`res:P4.S7.R08.L4`)**:
  - `PositivityTheory.ThKCT.unipEx_of` (`UnipEx.lean:15-45`), `iwaEx_of` (`IwaExOf.lean:10-15`), `IwaG.iwa_glob` (`IwaGlob.lean:193-208`) — STATEMENT-READ (`iwaEx_of` PROOF-READ).
  - `PositivityTheory.ThKCT.Unf.haar_eq`, `Unf.fold` (`UnfAbs.lean:33-174`), `unfold_of` (`Unfold.lean:44-114`) — PROOF-READ.
  - `PositivityTheory.ThKCT.tateAbs` (`TateAbs.lean:117-139`), `schInt` (`SchInt.lean:127-141`), `lineInt_of` (`LineInt.lean:86-118`) — PROOF-READ.
  - `PositivityTheory.ThKCT.cone_core`, `coneA_of`, `coneB_of` (`ConeCore.lean:22-104`, `ConeAB.lean:54-104`) — PROOF-READ.
- **`L5` (`res:P4.S7.R08.L5`)**:
  - `PositivityTheory.ThKCT.soStab_of` (`SoStab.lean:25-29`) — PROOF-READ.
  - `PositivityTheory.ThKCT.So.so_kill` (`SoKill.lean:134-201`) — PROOF-READ.
  - `PositivityTheory.ThKCT.So.ev_zero`, `soEv_of` (`FormSwapZero.lean:113-229`) — PROOF-READ.
  - `PositivityTheory.ThKCT.soZeroA'_of` (`SoZero.lean:10-24`) — PROOF-READ.
- **Main Assembly (`res:P4.S7.R08`)**:
  - `PositivityTheory.ThKCT.kFinData_of` (`KFinDataOf.lean:117-154`) — PROOF-READ.
  - `PositivityTheory.ThKEnd.Grp.exists_abs_gt`, `ctBasic` (`ExistsAbsGt.lean:92-131`) — PROOF-READ.
  - `PositivityTheory.ThKCT.split_uniq`, `theta_kernel_general_identity` (`ThetaKernelGeneralIdentity.lean:103-162`) — PROOF-READ.
  - `PositivityTheory.ThKCT.dom_change`, `zero_term`, `genAniso_of`, `genBig_of` (`GenAnisoOf.lean:17-125`) — PROOF-READ.
  - `PositivityTheory.ThKCT.genSmall_of` (`GenSmallOf.lean:18-129`), `orbit_sum` (`IsoActFree.lean:23-39`) — PROOF-READ.
  - `PositivityTheory.ThKCT.splitEx_of`, `ctBigZero_of`, `ctSmallZero_of`, `ctBigCone_of`, `ctSmallCone_of` (`Leaves.lean:18-143`) — PROOF-READ.

### Unit `P4.S7.R16` (`res:P4.S7.R16`, *Non-vanishing of the Hecke $L$-values and of the step factors*)
Root alignment confirmed (`LInt2`, `FacNe`, proved by `heckeL_ne_zero`/`lInt2`, `facNe`, `gauss_ne_zero`, `converges_charFam`).
- `GlobalTheory.ThK.Dbl.LInt2` (`LatticeBasics/ExistsIsHeckeLOfCompleted.lean:175-179`), `GlobalTheory.ThK.FacNe` (`CTSmallCone.lean:289-293`) — STATEMENT-READ (definitions).
- `GlobalTheory.ThK.Dbl.lInt2` (`WeightConstants/ConstOfGood.lean:16-34`), `PositivityTheory.ThKRed.HK.heckeL_ne_zero` (`WeightConstants/Bridge.lean:173-220`) — PROOF-READ.
- `PositivityTheory.ThK.Close.exists_unit_chrW_ne`, `facNe` (`WeilDomination/ExistsUnitChrWNe.lean:18-52`) — PROOF-READ.
- `PositivityTheory.ThK.GaussNe.gS_eq_zero_of_lt`, `gS_one_ne_zero`, `gauss_ne_zero` (`WeilDomination/FacNeGauss.lean:168-494`) — PROOF-READ.
- `GlobalTheory.LFun.converges_charFam` (`Development/AbelianVarietyTheory/Definitions/Foundations/NotIsSplitOfIsInertAt.lean:405-407`) — STATEMENT-READ.

---

## Sketch vs Lean Disagreements (and Resolutions)

1. **`P4.S7.R01` (Weak hypothesis / non-continuity)**: The sketch wrote "let $\xi$ be a character of $F_v^\times$ with $\xi(\varpi)\notin\mathbb R_{>0}$ and $l$ a linear form on $\mathcal S(M_{n\times d}(F_v))$". Lean (`LocDist`) requires only that $\chi:\mathsf k^\times\to\C^\times$ is a group homomorphism with $\chi(\varpi)\ne \mathsf t$ for all real $\mathsf t>0$ and $\ell$ is $\C$-linear (no smoothness of $\chi$ and no continuity assumption on $\ell$); the inductive Step~1 establishes the stronger "weakly $\chi$-equivariant" vanishing criterion with $\mathsf t>0$. Followed Lean verbatim.
2. **`P4.S7.R02` (Two proofs & exact character step)**: The census note and `results_part4.jsonl` cite `PositivityTheory.SA.constOfGood` (`EqTopOfLines.lean`) as a root alongside `GlobalTheory.ThK.Dbl.ConstOfGood`, whereas `constOfGood_of` (`ConstOfGood.lean`) is the proof matching `deps: [P4.S1.R01, A.4.4, A.4.6]` via `HeckeLEntireAndNonzeroAtOne` + `StrongApproxSU`, while `PositivityTheory.SA.constOfGood` gives a self-contained proof without `StrongApproxSU` or $\mathsf n\ge 2$ using quasi-reflection factorisation (`unitaryMatrix_eq_prod_quasiReflections`). We follow `constOfGood_of` as main proof (adding `hchar_eq_one`, `closed_eq_top`, `normOne_mem`) and record the self-contained proof in `\ref{rem:P4.S7.R02}`.
3. **`P4.S7.R07` (Census identifiers and `PolRe` target)**:
   - `results_part4.jsonl` listed census names `reG`, `modelEx`, and omitted `PositivityTheory.ThKW.S.weilEx`; exact Lean identifiers are `GlobalTheory.ThK.reG`, `GlobalTheory.ThK.reS`, `PositivityTheory.ThKG.Tow.modelEx`, `PositivityTheory.ThKW.S.weilEx`, `GlobalTheory.CompanionTheory.ThetaK.polRe_of2T`, and `PositivityTheory.ThKEnd.Grp.sigRe_of`.
   - Crucially, `PolRe` and `SigRe` compare $G$ against a modified triple $\widetilde G=\mathrm{re}(G;\widetilde V,\widetilde V',\widetilde W)$ obtained by changing archimedean Cartan involutions and split bases at $P$ on the same spaces and lattices, rather than against $G_1$. In (a)--(c), admissibility forces $a>\mathsf b\ge 2$ (`TowerB`) and $\mathsf b>a'\ge 2$ (`TowerA`), which is preserved on passage to $(B,G_1,X)$.
4. **`P4.S7.R08` (`Split REQUIRED`, `"cone"`, Levi scaling, and exact $z$)**:
   - The unit's first root in `results_part4.jsonl` was `"cone"` without namespace (bare `cone` in the index hits an unrelated SelmerComplex object; the intended definition is `GlobalTheory.ThK.cone`), and `CTBigZero`, `CTSmallCone`, `CTBigCone`, `CTSmallZero` evaluate at Levi elements `IsLevi H' 1 h₁ p` ($\mathsf m\in\mathrm{Levi}_{H'}(1,h_1)$) rather than arbitrary $\mathsf t$; general $(\mathsf t,h_1)$ scaling is covered by `SplitEx`.
   - `CTSmallCone` uses $z=((a-(\mathsf b+2))/2+1)$ and `CTBigCone` uses $z=((\mathsf b+2-a')/2)$ (exact integers $\ge 2$ because $a+a'$ is even and $2(p+q)+1<\floor{(a-a')/2}$).
   - Unsplit proof (~10 pp plan) decomposed into five explicit helper lemmas `res:P4.S7.R08.L1` through `res:P4.S7.R08.L5` preceding `res:P4.S7.R08`.
5. **`P4.S7.R16` (Notation and explicit `stepFac`)**:
   - The sketch used `stepFac` without unpacking its formula and used $k\ge 2$ (reserved under W6/C.2). We unpack $\mathrm{SF}_{B,X}(e_1,e_2,s;\mathfrak b,\mathfrak c;z)$ explicitly in prose right before `res:P4.S7.R16` (matching `P4_S7_e.tex`), and use $\ell\ge 2$ in part~(b). Note that Lean's `FacNe` proves $\mathrm{SF}_{B,X}\ne 0$ for all $z\in\Z$, signs $e_1,e_2,s\in\{\pm 1\}$, and fractional ideals $\mathfrak b,\mathfrak c$, and $L^{S_0}(\ell,\nu)\ne 0$ for all integers $\ell\ge 2$ (including those used in `P4_S7_e.tex`).

---

## Extra Dependencies Used (beyond `deps` in `results_part4.jsonl`)

- **`P4.S7.R01`** (`deps: []`): None (truly self-contained).
- **`P4.S7.R02`** (`deps: [P4.S1.R01, A.4.4, A.4.6]`): Adds `P4.S1.R02` (`X.IsHerm`, signature $\sig{\mathsf r}{\mathsf s}$) to state the hermitian space hypothesis without Lean predicates.
- **`P4.S7.R07`** (`deps: [P1.S5.R09, P2.S4.R01b, P3.S4.R02, P4.S1.R01]`): Directly uses and cites earlier Part~IV units `P4.S1.R02`, `P4.S1.R03`, `P4.S1.R04`, `P4.S1.R05`, `P4.S5.R03`, `P4.S5.R04`, `P4.S6.R01`, `P4.S6.R04`, `P4.S6.R06`, `P4.S6.R07`, `P4.S6.R08`, plus `A.4.3` (Landherr / Witt / real Cartan conjugacy) and `A.5.1` (used indirectly via `P4.S1.R03`).
- **`P4.S7.R08` (and `L1--L5`)** (`deps: [P4.S1.R03, P4.S1.R04, P4.S1.R05, P4.S1.R06, P4.S7.R07]`): Additionally uses `P4.S1.R01` (`Base.IsGood`), `P4.S1.R02` (`Plane.IsAdapted`), `P4.S6.R01` (`Geo.IsGood`, `Chars.IsGood`, `IsTriple`), `A.4.3` (Witt / Fubini / real unitary decompositions), and `A.5.1` (Stone--von Neumann / Heisenberg irreducibility / theta-distribution uniqueness).
- **`P4.S7.R16`** (`deps: [P4.S1.R01, A.4.6]`): Uses `P4.S6.R01` (admissible triple, `Geo.IsGood`, `Chars.IsGood`, infinity-type gap $|m_\alpha(w)-m_\beta(w)|>a+a'$ and ramification of $\nu$ on $T_X$).

---

## STATEMENT PASS (`Ready C` units: `P4.S7.R07`, `P4.S7.R08` with `L1--L5`, `P4.S7.R16`)

| Lean identifier | Unfolded mathematical meaning in `P4_S7_a.tex` |
|---|---|
| `Base.IsGood σ`, `Geo.IsGood B`, `IsTriple B G X om om'` | Good base, geometric, and character data `(B, G, X, \Weil, \Weil')` as in `P4.S1.R01`, `P4.S6.R01` (ranks $(a,a')$, $a>a'>0$, $a+a'$ even, $2(p+q)+1<\min(a',\floor{(a-a')/2})$, signatures, CM/unramified assumptions) |
| `reS Y Y'`, `reG G V V' W` | Modified spaces/triple $\mathrm{re}(G;\widetilde V,\widetilde V',\widetilde W)$ sharing underlying vector spaces, Gram matrices, lattices, and $(\mathrm{co},\mathrm{vac},\mu,\mathrm{dom})$, changing only archimedean Cartan involutions and split bases at $P$ |
| `TowerB`, `TowerA`, `TowerCodimensionTwo` | Parts (a), (b), (c) of Lemma `res:P4.S7.R07` with explicit $0$-indexed positions $(0,\mathsf b+1)$, $(a,a+\mathsf b+1)$ |
| `SigRe`, `PolRe` | Parts (d)(i) and (d)(ii) of Lemma `res:P4.S7.R07` in terms of $\mathrm{Sig}(G,\Weil,\Weil')$ and $G$-polynomially matched pairs (`P4.S6.R01`, `P4.S6.R07`) |
| `IsEv`, `EvZero`, `EvCone`, `ModelChange`, `HasLaw` | Unfolded into intertwining of Heisenberg action $\rho$, annihilation of $\rho(I_0)-1$/$\rho(I_A)-1$/$\rho(I_B)-1$, vacuum & pure-tensor preservation, $\vartheta$-proportionality, and Levi/shift equivariance laws in `res:P4.S7.R08.L1` |
| `iso0`, `isoA`, `isoB`, `shiftA`, `shiftB` | Explicit rank-$1$ subspace sets $I_0(X,H')$, $I_A(H,H')$, $I_B(H,H')$ and shifts $\mathrm{sh}_A(H,H';l)=l(v_+\otimes w_-)$, $\mathrm{sh}_B(H,H';l)=\sigma(l)(v_-\otimes w_+)$ |
| `unip`, `IsLevi H' t h₁ m` | Unipotent radical $N(H')\subset U(W)(\A_F)$ and Levi subgroup $\mathrm{Levi}_{H'}(\mathsf t,h_1)\subset U(W)(\A_F)$ defined explicitly on $(w_+,w_-,\iota')$ |
| `CTBasic`, `Split2`, `SplitEx`, `cone` | Linearity, unipotent invariance, unique $(\alpha,\beta)$-splitting $(f_\alpha,f_\beta)$ with exponents $a'/2$ and $a/2$ along $\mathrm{Levi}_{H'}(\mathsf t,1)$, and explicit cone integral operator in `res:P4.S7.R08` |
| `CTBigZero`, `CTSmallCone`, `CTBigCone`, `CTSmallZero` | Parts (b), (c), (d), (e) of `res:P4.S7.R08` evaluated at $\mathsf m\in\mathrm{Levi}_{H'}(1,h_1)$ with explicit constant dependence and $z\ge 2$ |
| `LInt2`, `FacNe`, `stepFac`, `charL` | Completed $L$-function non-vanishing for $2z\ge -(a+a')$, explicit $\mathrm{SF}_{B,X}(e_1,e_2,s;\mathfrak b,\mathfrak c;z)\ne 0$, and $L^{S_0}(\ell,\nu)\ne 0$ for $\ell\in\Z_{\ge 2}$ in `res:P4.S7.R16` |

No Lean identifier, internal tag, or census label appears in any printed statement.

---

## DELEGATED TO THE FORMALIZATION (all 37 `\LeanRef{...}` pointers of kind (c))

1. `GlobalTheory.ThK.Dbl.LD.bump_ratio` — PROOF-READ; translation-invariant linear functionals on Schwartz--Bruhat functions over a locally compact nonarchimedean group take fixed positive ratios on non-zero compact-open indicator functions via finite-index box averaging.
2. `GlobalTheory.ThK.Dbl.LD.kill_loc` — PROOF-READ; compact-open partition-of-unity gluing shows that a linear functional on nonarchimedean Schwartz--Bruhat functions vanishes if it vanishes locally around every point of support.
3. `GlobalTheory.ThK.Dbl.exists_split` — PROOF-READ; converting a prime of $E$ of prime norm outside finitely many bad primes into a completely split finite place $v_0\notin S$ of $F$ with idempotent splitting in $\A_{F,E}$.
4. `GlobalTheory.Published.StrongApprox.not_isCompact_split` — PROOF-READ; verifying that $\SU(X)(F_{v_0})\cong\mathrm{SL}_{\mathsf n}(F_{v_0})$ is non-compact when $\mathsf n\ge 2$ and $v_0$ splits in $E$.
5. `GlobalTheory.ThK.Dbl.exists_h90_eq_of_normOne` — PROOF-READ; surjectivity of the Hilbert 90 norm-$1$ quotients $\A_E^\times\to\A_{F,E}^{\mathrm{N}=1}$ applied to norm-$1$ elements.
6. `GlobalTheory.ThK.Dbl.cA_eIdele` — PROOF-READ; the real scalar scaling id\`ele $(e,\dots,e;1)\in\A_E^\times$ is fixed by $\sigma$ (lying in $\ker \mathsf h_{90}$).
7. `GlobalTheory.T.unitaryMatrix_eq_prod_quasiReflections` — STATEMENT-READ (`UnitaryMatrixEqProdQuasiReflectionsStatement.lean:7-9`); every unitary matrix over a CM extension factors as a finite product of anisotropic quasi-reflections (Cartan--Dieudonn\'e verification in Remark `\ref{rem:P4.S7.R02}`).
8. `PositivityTheory.ThKG.Tow.Pln.exists_plane` — PROOF-READ; packaging of adapted hyperbolic plane extraction, signature decrement $(\mathsf r-1,\mathsf s-1)$, and self-dual lattice update for arbitrary $(\varepsilon,\kappa,\mathcal D)$.
9. `GlobalTheory.UTrans.exists_isotropic_of_indefinite` — STATEMENT-READ (`ExistsIsotropicOfIndefinite.lean:117-148`); existence of a non-zero isotropic vector over $E$ for an indefinite hermitian form of rank $\mathsf n\ge 3$.
10. `PositivityTheory.ThKG.Tow.Pln.real_plane` — PROOF-READ; finite-dimensional Hermitian block arithmetic building an adapted $(1,1)\oplus(\mathsf r-1,\mathsf s-1)$ Cartan involution from a Cartan involution on the complement.
11. `PositivityTheory.ThKG.Tow.Pln.exists_basis` — PROOF-READ; block-column basis assembly in $\GL_{\mathsf n}(F_v)$ extending a split basis of $L_{Y_1,v}$ by $(v_+,v_-)$ at indices $(i_0,i_1)$.
12. `PositivityTheory.ThKG.Tow.modelEx` — PROOF-READ; routine verification that the parameter tuples of the reduced spaces $(V_1,W_1)$ and $(V'_1,W_1)$ satisfy the good Schrödinger model construction of `P4.S1.R03`.
13. `PositivityTheory.ThKW.S.weilEx` — PROOF-READ; routine verification that the reduced good Schrödinger models carry global Weil representations via `P4.S1.R03` with parity invariance $\eta^{\mathsf b+2}=\eta^{\mathsf b}$.
14. `PositivityTheory.ThKF.Cart.exists_conj` — PROOF-READ; conjugacy in $U(Y)_\infty$ of any two Cartan involutions associated to the same indefinite hermitian matrix at all infinite places.
15. `PositivityTheory.ThKCT.soStab_of` — PROOF-READ; archimedean Weil operators act away from the finite place $v_1$ and therefore preserve $S_o$.
16. `PositivityTheory.ThKF.I_move` — PROOF-READ; formal integral invariance identity $I(\Weil(g,h_0)\Phi)(h)=I(\Phi)(h h_0)$ by changing variables by $g^{-1}\in U(V)(\A_F)$.
17. `PositivityTheory.Sph.maxFinT_of` — PROOF-READ; maximal-submodule comparison at finite places tying spherical/local theta quotients into `PolRe`.
18. `PositivityTheory.ThKF0.exists_frOK` — PROOF-READ (`Development/WeilBound/ThetaLifts/LeviDeterminants/EvFrame.lean:72-102`); local/global Darboux frame assembly for an adapted hyperbolic plane $H$ over $\cO_E$, $P$, and $\R$.
19. `PositivityTheory.ThKF0.splitR` — PROOF-READ (`Development/WeilBound/ThetaLifts/LeviDeterminants/EvFrame.lean:21-30`); block-matrix algebraic identity splitting the symplectic pairing on $X\otimes(W_1\oplus\langle w_+,w_-\rangle)$.
20. `PositivityTheory.ThKF0.splitL` — PROOF-READ (`Development/WeilBound/ThetaLifts/LeviDeterminants/EvFrame.lean:31-39`); block-matrix algebraic identity splitting the symplectic pairing on $(X_1\oplus\langle v_+,v_-\rangle)\otimes W_1$.
21. `PositivityTheory.ThKF0.exists_model0` — PROOF-READ; direct coordinate construction of the adapted model $M_a$ and zero-hyperplane restriction map $e:M_a\to M_{01}$ (or $M_{11}$) checking pure-tensor and vacuum compatibility.
22. `PositivityTheory.Mix.adelic_estimates_holds` — PROOF-READ; assembly of the archimedean polynomial and nonarchimedean partial Fourier Schwartz estimates bridging two good Schrödinger models on the same space.
23. `PositivityTheory.ThKF0.isEv_bij_of_adel` — PROOF-READ; packaging of `adelic_estimates_holds` into a bijection on $\mathcal S((X\otimes W)(\A_F))$ satisfying Heisenberg/Weil intertwining and $\vartheta$-proportionality.
24. `GlobalTheory.T.unitary_fixing_vector_preserves` — STATEMENT-READ (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/UnitaryFixingVectorPreservesStatement.lean:13-24`); elementary block-matrix conjugation identity $\mathsf m(\mathsf t)\mathsf v\mathsf m(\mathsf t)^{-1}=\mathsf v^{\mathsf t^2}$ for $\mathsf v:=\mathsf u^{-2}(\mathsf m(2)\mathsf u\mathsf m(2)^{-1})$ in the parabolic subgroup of $H$.
25. `PositivityTheory.ThKCT.slice_of` — PROOF-READ; adelic Schwartz seminorm majorisation of rational theta sums along a rational isotropic line slice $\rho(\mathsf z(y))\Phi$.
26. `PositivityTheory.ThKCT.Ker.exists_eich` — PROOF-READ; explicit matrix verification that every element of the unipotent radical $N(H')$ has inverse equal to an Eichler transformation $E_{H'}(z,a_0)$ solving the skew-symmetric constraint.
27. `PositivityTheory.ThKCT.Unf.fold` — PROOF-READ; abstract measurability/Tonelli folding of a compactly normal $N$-cocompact fundamental domain sum into an integral over $\mathcal F_{X_1}$.
28. `PositivityTheory.ThKCT.Unf.haar_eq` — PROOF-READ; computation of the parabolic Iwasawa Haar-measure decomposition and modulus factor $\abs{\mathsf t}_E^{\mathsf n-1}$ on $U(X)(\A_F)=N(H)\cdot\mathrm{Levi}_H\cdot K_X$.
29. `PositivityTheory.ThKCT.kFinData_of` — PROOF-READ; finite-place compact-open stability and finite-dimensional archimedean $K_\infty$-type finiteness for all $\Phi\in\mathrm{PolData}(B,M_0)$.
30. `PositivityTheory.ThKEnd.Grp.exists_abs_gt` — PROOF-READ; construction of an id\`ele $\mathsf t_0\in\A_{F,E}^\times$ with $\abs{\mathsf t_0}_E>1$ by scaling a single real place.
31. `PositivityTheory.ThKCT.split_uniq` — PROOF-READ; algebraic elimination of a $2\times 2$ Vandermonde system to deduce uniqueness of the $(\alpha,\beta)$-splitting.
32. `PositivityTheory.ThKCT.dom_change` — PROOF-READ; proportionality of integrals of rational-left-invariant functions over two Haar fundamental domains on $[U(X)]$.
33. `PositivityTheory.ThKCT.zero_term` — PROOF-READ; verification that the $\mathsf x=0$ constant-term integral satisfies the $\chi_X(\mathsf t)\abs{\mathsf t}_E^{\mathsf n/2}$ scaling law and evaluates to $C_0 c\,I_1(e_0(\Weil(1,h)\Phi))(h_1)$ on $\mathrm{Levi}_{H'}(1,h_1)$.
34. `PositivityTheory.ThKCT.orbit_sum` — PROOF-READ; reindexing an unconditionally summable series over a free group action $\mathrm{Iso}(X)$ into orbits $E^\times\backslash\mathrm{Iso}(X)$.
35. `PositivityTheory.ThK.Close.exists_unit_chrW_ne` — PROOF-READ; extracting a local congruence unit $\mathsf u_0\in 1+\varpi_v^{c_v-1}\cO_{F_v}$ on which a ramified character $\nu_v$ ($c_v\ge 1$) is non-trivial.
36. `PositivityTheory.ThK.GaussNe.gS_eq_zero_of_lt` — PROOF-READ; change of variables $\tilde y\mapsto \tilde y\mathsf u_0$ showing that the local Gauss sum $g(\mathsf x)$ vanishes whenever $\abs{\mathsf x}_v<1$.
37. `GlobalTheory.LFun.converges_charFam` — STATEMENT-READ (`Development/AbelianVarietyTheory/Definitions/Foundations/NotIsSplitOfIsInertAt.lean:405-407`); absolute convergence of the partial unitary Hecke $L$-series Euler product for $\re s>1$.

---

## Ledger entries

None. All real mathematical arguments in `P4.S7.R01`, `P4.S7.R02`, `P4.S7.R07`, `P4.S7.R08.L1--L5`, `P4.S7.R08`, and `P4.S7.R16` are reconstructed completely from the formalized Lean proofs (`PROOF-READ` / `STATEMENT-READ`).

---

## Build check

Compiled after final referee repair with `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P4_S7_a.tex" --name P4_S7_a`:
- Status: `OK` (`pages=30`, output at `E:\Riemann Hypothesis\paper\tex\build\P4_S7_a\main.pdf`).
- Undefined control sequences: `0`.
- Multiply defined labels: `0`.
- Overfull `\hbox` > 10pt: `0` (`max 9pt`).
- Undefined references: `59` (all pointing to units outside this standalone chunk: `res:A.*`, `res:P4.S1.*`, `res:P4.S5.*`, `res:P4.S6.*`, `res:P4.S7.R18`, `res:P4.S7.R19`; every internal label `res:P4.S7.R01`, `res:P4.S7.R02`, `rem:P4.S7.R02`, `res:P4.S7.R07`, `res:P4.S7.R08.L1`--`res:P4.S7.R08.L5`, `res:P4.S7.R08`, `res:P4.S7.R16` resolves).
- All 127 unique Lean identifiers (91 `\Lean{...}` items + 37 `\LeanRef{...}` unique names across 39 occurrences, 1 overlap `PositivityTheory.ThKCT.soStab_of`) were verified present in the archive via `E:/Riemann Hypothesis/analysis/rhq.py sig`.

---

## REVIEW RESPONSES

All blockers, major defects, wrong/deviating statements, and minor issues identified in [`P4_S7_a.review.md`](file:///E:/Riemann%20Hypothesis/paper/tex/reviews/P4_S7_a.review.md) have been repaired in `P4_S7_a.tex` and reconciled here:

1. **`P4.S7.R08.L5` (Blocker & Major repaired)**:
   - Statement `(b)` falsely asserted $e_A(\Phi)=0$ on $S_o(X,W)$ (`v_+\otimes w_-\notin I_A(H,H')`); replaced with the Lean theorem (`PositivityTheory.ThKCT.So.ev_zero`) for any adapted evaluation map $e$ killing $v_+\otimes W(\A_F)$ (specifically single-plane $e_X$ along $H$ and two-plane $e_B$ relative to $I_B(H,H')$), preserving $e_B(\rho(\mathsf a(v_-\otimes w_+))\Phi)\in S_o(X_1,W_1)$ (`soEv_of`) and `(c)` (`soZeroA'_of`).
   - Rewrote the `(b)` proof removing the false $e_A$ `so_kill` claim, fixing the dropped $\tau_1(w_-)$ term in the $\mathsf e_{i_1}\in F_{v_1}^{\mathsf d}$ basis expansion (`two_rows` / `plane_span`), and replacing bare reserved `\varepsilon` / `s_1` with $\varsigma$ / $\mathsf s_1$ (Rule W6 / C.2).
2. **`P4.S7.R08.L4` (Blocker & Major repaired)**:
   - Statement `(b)(ii)` now specifies $\nu_0=\chi_W^{-1}$ for $e_A$ and $\nu_0=\chi_W$ for $e_B$ (`ConeAB.lean:72,98`), removes $\nu_0$ from the independence clause, and explicitly defines $I_{11}$ as the theta integral of $(M_{11},\Weil_{11})$.
   - Statement `(b)(i)` and Step 2 now accurately follow Lean (`LineInt` + `LineOK.coneI_eq` in `ConeEx.lean:60-78`): the inner $\A_{F,E}^\times$-integral defines $\Lambda(\Psi)\in\mathcal S$ for every $\Psi\in\mathcal S((X\otimes W)(\A_F))$, and consequently $\mathrm{cone}(\Phi)\in\mathcal S$ commuting with $\lambda$ for every $K_X$-finite $\Phi\in\mathcal S((X\otimes W)(\A_F))$.
   - Replaced `"compact-open stabiliser"` for global $K_X$ with `"compact stabiliser"`.
3. **`P4.S7.R08` (Major & Deviations repaired)**:
   - Moved $(G,X,\Weil,\Weil')$ from the proposition preamble into `(a)`, explicitly introduced $H$ in `(b)`, and placed $\forall X,\Weil,\Weil',\Weil_1,\Weil'_1$ inside $\exists C\in\C^\times$ in `(b)--(e)` matching `CTBigZero`, `CTSmallCone`, `CTBigCone`, `CTSmallZero`.
   - Qualified $K$ as compact and $\Phi$ as $K$-finite in the preamble `cone` definition; changed `"compact-open"` to `"compact"` at all occurrences; refined `(e)` to state explicitly that $(f'_\alpha,0)$ is the unique constant-term splitting of $I'(\Phi')$ along $H'$.
4. **`P4.S7.R08.L2` (Major proof error repaired)**:
   - Fixed Step 2 (`twoExp_of` / `KerPol.lean:93,115`) so $v_A$ maps $X(F)\times W_1(F)\hookrightarrow (X\otimes W)(F)$ via $(y,z_1)\mapsto y\otimes w_-+v_-\otimes\iota'(z_1)$ and $v_B$ maps $W(F)\times X_1(F)\hookrightarrow (X\otimes W)(F)$ via $(z,y_1)\mapsto v_-\otimes z+\iota(y_1)\otimes w_-$, with the full orthogonality characterization against $A_\cap$. Clarified `for part (b)` and $B_{X,W}(\mathsf z_{i_1},\mathsf u_{i_2})=\delta_{i_1 i_2}$ in the lemma statement.
5. **`P4.S7.R08.L3` (Major citation/W3 & minor fixes)**:
   - Removed the erroneous `\cref{res:A.4.3}` citation on Fubini's theorem and the Rule W3 forward reference to `L4`(a) in Step 1, giving the direct 3-line Eichler-coordinate cocompactness proof for $N(F)\backslash N$. Clarified $\forall(\mu_N,\mathcal F_N)$ in `(a)`, fixed `\operatorname{tr}_{\A_{F,E}/\A_F}(a_0)` in Step 2, and added the explicit $w\ne 0$ Eichler shift killing non-zero $W_1(F)$ terms in Step 3.
6. **`P4.S7.R02` (Major proof formula & minor remark fix)**:
   - Corrected the $U(X)(F_{v_0})\cong\GL_{\mathsf n}(F_{v_0})$ formula in Step 1 via $F_{v_0}\otimes_F E\cong F_{v_0}\times F_{v_0}$, $J_X=(J_1,J_1^{\mathsf T})$, and $M\mapsto (M,J_1^{-1}(M^{\mathsf T})^{-1}J_1)$ supported at $v_0$; noted the unitary Cartan--Dieudonn\'e theorem and changed `\mathsf j_*(1)` to `\mathrm{cut}_*(1)` in `rem:P4.S7.R02`.
7. **`P4.S7.R16` (Deviation & minor polish)**:
   - Added **non-zero** to fractional $\cO_E$-ideals $\mathfrak b,\mathfrak c$ in prose and `(b)` (matching `FractionalIdeal (𝓞 E)⁰ E` in `stepFac`/`FacNe`), specified `good base data B`, and clarified $v_w(\mathfrak a)\in\Z$.
8. **`P4.S7.R01`, `P4.S7.R07`, `P4.S7.R08.L1`, & Evidence hygiene (Minors repaired)**:
   - Fixed the backwards kernel implication in `R01` Step 1(iii); clarified `reS` off-$P$ basis freedom in standing notation, explained the $\delta_0 J_Y$ skew-to-hermitian rescaling before `exists_isotropic_of_indefinite`, clarified unique maximal proper admissible submodules phrasing, and split the `13.2pt` overfull display in `R07`; removed bare reserved letters `b, t` and Lean syntax `H.\iota` in `L1` proof; added `GlobalTheory.T.unitary_fixing_vector_preserves`, updated `EvFrame.lean` declarations to `PROOF-READ`, and note that shorter directory names in lines 26--28, 34--35, 46--58, 64--101 of this evidence file abbreviate paths under `Development/WeilBound/ThetaLifts/` (with `Development/AbelianVarietyTheory/Definitions/Divisors/CTSmallCone.lean`, `Development/WeilBound/ThetaLifts/Reductions/...` / `LatticeBasics/...` / `WeightConstants/...` / `WeilDomination/...`).

## AUDIT REPAIR

Job R1_P4_S7_a (2 Dec 2026), following `reviews/audit_FA4_02.md`, section "P4.S7.R08.L4 (a): clauses of the first root left out".

### `P4.S7.R08.L4` (Ledger `rem:P4.S7.R08.L4.ledger`: clauses of the first root `unipEx_of`)

Statement: unchanged. The auditor's corrected part (a) was compared with `PositivityTheory.ThKCT.UnipEx` (ThetaUniq.lean:157-169) and matches it: Y hermitian **or** skew-hermitian with adapted plane; Haar measure with a measurable fundamental domain of measure 1 for `ratU ∩ unip`; compact `C` with `∀u ∃γ rational, γu ∈ C`; `unip` closed; every Haar measure right invariant; continuous homomorphism `lev` with `IsLevi H t g (lev (t,g))` and uniqueness; `u x = x` and `u y = y + ι y' + c x` on `unip`; an idele `t` with `1 < |t|`.

Lean declarations read:
- `PositivityTheory.ThKCT.UnipEx` (def): STATEMENT-READ. `PositivityTheory.ThKCT.unipEx_of`: PROOF-READ.
- Definitions `unip`, `IsLevi` (CTSmallCone.lean:82-92), `UA`, `ratU`, `mat`, `cA` (WeilTensorModels.lean:42-56), `Plane`, `Plane.IsAdapted` (WeilTensorModels.lean:518-548): STATEMENT-READ.
- `PositivityTheory.ThKCT.Fr.isFr`: PROOF-READ. Structure `PositivityTheory.ThKCT.Fr.IsFr` and defs `fr`, `gr`, `dg` (ColsOfMul.lean:11-22): STATEMENT-READ.
- `PositivityTheory.ThKCT.Fr.exists_levi`, `PositivityTheory.ThKCT.Fr.IsFr.levi`: PROOF-READ.
- `PositivityTheory.ThKCT.Fr.levi_uniq`, `PositivityTheory.ThKCT.Fr.IsFr.ext`, `PositivityTheory.ThKCT.Fr.levi_mul`: PROOF-READ.
- `PositivityTheory.ThKCT.Fr.IsFr.fix_y`: PROOF-READ (its helper `mul_fr_eq_fr_mul_fromBlocks_and_preserves_gr` used at statement level). The dependency index marks it "outside-cone"; this is a dot-notation miss (W8): `unipEx_of` calls it as `h.ad.fix_y`.
- `PositivityTheory.ThKCT.Fr.mem_unip`: PROOF-READ.
- `PositivityTheory.ThKEnd.Grp.unipGood`, `unipLine`, `line_iff`, `mem_unip`, `form_yx`, `par_of`, `exists_decomp_of_fa_incV_x_eq_zero` (IsFrPlane.lean): PROOF-READ. Structure `UnipGood`, def `UnipUGood` (UnipUGood.lean): STATEMENT-READ.
- `PositivityTheory.ThKEnd.Grp.unipUGood`, `unipU_eq`, `gen_iff`, `triG`, `triG_closed`, `lie_cocompact`, `expG`, `expG_rat`, `triG_cov`, `unipGood_of` (ContinuousExpG.lean): PROOF-READ.
- `PositivityTheory.ThKEnd.Grp.ker_cocompact`, `fd_fin`, `right_of_fd`, `Tri`, `ex`, `ex_neg`, `ex_unit`, `log_skew`, `Tri.grp`, `Tri.inv`, `Tri.log`, `Tri.zero_mul` (KerCocompact.lean): PROOF-READ.
- `GlobalTheory.RationalUnitaryDomains.isDiscreteWithDomains_of_discrete`: PROOF-READ (calls `GlobalTheory.FundDomDiscrete.exists_measurable_section`, used at statement level); def `IsDiscreteWithDomains`: STATEMENT-READ.
- `GlobalTheory.UnitaryAdelicTop.lcsc_UA`, `PositivityTheory.ThKF.discrete_ratU`, `PositivityTheory.ThKF.countable_ratU`: STATEMENT-READ (printed counterpart: `res:P4.S1.R05` (a)).
- `GlobalTheory.Eis.Conv.absE_halfE`, `norm_halfE`, `evFin_halfInf`, `nnnorm_evInf_halfInf`: PROOF-READ.
- `GlobalTheory.AdeleCocompact.exists_compact_adele`: STATEMENT-READ.

What was added (proof of `res:P4.S7.R08.L4`):
- New **Step 1** "The unipotent radicals, the Levi maps, and an idèle of absolute value > 1", for Y = X (hermitian) and Y = W (skew-hermitian) at once, sign ε = ±1:
  - (1a) frame `Fr = (ι | x | y)` invertible over E with Gram matrix diag(J_{Y_1}, [[0,1],[ε,0]]) (follows `isFr`; uses `res:P4.S1.R02` (b),(d)).
  - (1b) Levi maps `m(t,h_1) = Fr·diag(h_1, t, σ(t)^{-1})·Fr^{-1}`: unitarity computed, membership in Levi, uniqueness, homomorphism, continuity of the map and of its inverse (follows `exists_levi`, `IsFr.levi`, `levi_uniq`, `unipEx_of`; the homomorphism property is read off the block formula instead of `levi_mul` + uniqueness, same content).
  - (1c) action on y (computation ⟨uy,x⟩ = b⟨y,x⟩ forces b = 1, follows `IsFr.fix_y`); generating set is a group, so N is that set (`Fr.mem_unip`); N = 𝒩(A_F) for the unipotent F-group 𝒩 of block upper unitriangular unitary matrices in the frame basis; closedness from the frame coordinates; rational cocompactness N = N_F·C by `res:A.4.42` (b) (classical, W4) plus the open-projection argument. The formalization's direct proof (`triG_cov`: truncated exponential and logarithm, the two-step decomposition through the part killing x^⊥, `ker_cocompact` with compactness of A_F/F) is mentioned in a parenthetical, not reproduced.
  - (1d) lcsc and countable discrete rational points from `res:P4.S1.R05` (a); explicit Borel section construction (pointer `isDiscreteWithDomains_of_discrete`); 0 < μ(𝓕) < ∞ computed (follows `fd_fin`); normalisation to measure 1 (follows `unipGood_of`); right invariance via equality of measures of fundamental domains and uniqueness of Haar measure (follows `right_of_fd`).
  - (1e) idèle t_0 = 2 at archimedean places, 1 at finite places, |t_0|_E = 4^{[F:Q]} > 1 (follows `absE_halfE`, which treats t_0^{-1}).
- Old Steps 1 and 2 renumbered Steps 2 and 3. In Step 2 the parenthetical "(and also establishes cocompactness of N(H') in U(W) by the same local coordinate argument for skew-hermitian spaces)" was removed (inaccurate; now covered by Step 1), and "N(H)-cocompactness" now points to Step 1.
- Ledger remark `rem:P4.S7.R08.L4.ledger` deleted.

Citations added: `res:P4.S1.R02` (b),(d); `res:P4.S1.R05` (a); `res:A.4.42` (b). All are earlier than this unit (Part IV Section 1; Appendix A).

What remains: nothing for the clauses of `unipEx_of`. The other roots of the unit (`iwaEx_of`, `IwaG.iwa_glob`, `unfold_of`, `tateAbs`, `schInt`, `lineInt_of`, `cone_core`, `coneA_of`, `coneB_of`) were outside this job's ledger and were not re-audited here.

Build (`build_section.py ... --name P4_S7_a_rep`): OK, 32 pages; undefined control sequences 0; multiply defined labels 0; overfull boxes > 10pt: 0 (max 9pt); undefined references 65 (all external: `res:A.*`, `res:P4.S1.*`, and the other Part IV units, as before plus the new `res:A.4.42`). The single "ERROR" line the script prints is the underfull-box message at source lines 454-455 (statement of `P4.S7.R08`, where ω′ is typeset as "!" in the log); the same line appears in the earlier `P4_S7_a_audit` build and is not an error.
