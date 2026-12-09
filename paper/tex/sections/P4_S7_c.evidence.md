# Evidence for P4_S7_c (units P4.S7.R10 and P4.S7.R11, with helper lemmas P4.S7.R10.L1--L8 and P4.S7.R11.L1)

Chunk 3 of 5 of Part IV, Section 7 ("Theorem K: the base case and the induction on Witt indices").
Body file: `E:/Riemann Hypothesis/paper/tex/sections/P4_S7_c.tex`.
Census sources: `audit_C11#C11-R44` (`P4.S7.R10`), `audit_C11#C11-R45` (`P4.S7.R11`).

---

## Lean declarations read

### Shared definitions and hypotheses
- `PositivityTheory.ThKG.LocB'`, `PositivityTheory.ThKG.LocA'`, `PositivityTheory.ThKG.Below`, `PositivityTheory.ThKG.Claim`, `PositivityTheory.ThKG.LeviEx` (`Development/WeilBound/ThetaLifts/ConeHypotheses/PolDense.lean:12-65`) — STATEMENT-READ / DEFINITIONS READ IN FULL.
- `PositivityTheory.ThKG.KeyB`, `PositivityTheory.ThKG.KeyA`, `PositivityTheory.ThKG.RelA` (`Development/WeilBound/ThetaLifts/ConeHypotheses/KeyAOf.lean:23-36, 72-87`) — STATEMENT-READ / DEFINITIONS READ IN FULL.
- `GlobalTheory.ThK.WeilConv`, `SoDecay`, `SoCont`, `EvZero`, `EvCone`, `StabEx`, `MatchEx`, `SplitEx`, `CTBigZero`, `CTSmallCone`, `CTBigCone`, `CTSmallZero`, `FacNe`, `AnAll` (`Development/AbelianVarietyTheory/Definitions/Divisors/CTSmallCone.lean:153-298`) — STATEMENT-READ / DEFINITIONS READ IN FULL.
- `GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.IsConst`, `IsMatched`, `Decay`, `OneConst`, `Coinv`, `Plane`, `Plane.IsAdapted`, `stepFac`, `StepBeta`, `StepAlpha`, `ThetaIntegralsAgree` (`Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilTensorModels.lean:491-592`) — STATEMENT-READ / DEFINITIONS READ IN FULL.

### Distribution of `P4.S7.R10.lean_roots` and `P4.S7.R11.lean_roots` across `P4_S7_c`
- **Helper Lemma `P4.S7.R10.L1`** (`res:P4.S7.R10.L1`):
  - `PositivityTheory.ThKF.kills0_of` (`Development/WeilBound/ThetaLifts/CartanFactorisation/Kills0Of.lean:54-86`) — PROOF-READ.
  - `PositivityTheory.ThKG.Loc.lams` (`Development/WeilBound/ThetaLifts/LocalTheory/Cross.lean:48-91`) — PROOF-READ.
  - `PositivityTheory.ThKG.Loc.br_of`, `nz_pure`, `bump_pt`, `mem_polData`, `fac_ev`, `fac_cone`, `ev_pol`, `pt_of` (`Development/WeilBound/ThetaLifts/LocalTheory/MemPolData.lean:22-158`) — PROOF-READ.
  - `PositivityTheory.ThKF.injPure_of` (`CuspidalClassOfWeilConvergence.lean:260-374`), `PositivityTheory.ThKF.injGen` (`CuspidalClassOfWeilConvergence.lean:72-176`), `PositivityTheory.ThKG.Loc.side_of`, `sideV`, `side_condition_vanishing`, `sideSo`, `so_slice` (`AdmissiblePureTensorSchwartz.lean:113-287`), `kerF`, `kerI`, `eqF`, `eqK`, `eqN`, `eqL` (`ISmulEqZero.lean:164-268`) — PROOF-READ.
- **Helper Lemma `P4.S7.R10.L2`** (`res:P4.S7.R10.L2`):
  - `PositivityTheory.ThKG.Loc.Cone.coneIntegralFactorisation_of`, `coneFacB_of`, `coneFactorisation_of_codimension_two` (`Development/WeilBound/ThetaLifts/LocalTheory/ConeShifts/ConeFactorisationOfCodimensionTwo.lean:32-85`) — PROOF-READ.
  - `PositivityTheory.ThKG.Loc.Cone.Id.idealId0`, `idealId'`, `lines`, `memA`, `memB` (`Development/WeilBound/ThetaLifts/LocalTheory/ConeShifts/IdealId0.lean:17-74`) — PROOF-READ.
  - `PositivityTheory.ThKG.Loc.Cone.gen` (`PureIte.lean:63-189`), `ideleFub`, `uLocP`, `tail`, `lim_tw`, `euler` (`FubMain.lean:23-286`), `measEx_of` (`ContinuousFc.lean:228-261`), `PositivityTheory.ThKG.Loc.Bump.archCone_of` (`SlicePol.lean:290-330`) — PROOF-READ; `Fin.tate`, `Fin.finCone2_of` (`KAtCompact.lean:61-218`) — STATEMENT-READ (full signatures verified).
- **Helper Lemma `P4.S7.R10.L3`** (`res:P4.S7.R10.L3`):
  - `PositivityTheory.ThKG.Loc.FL.tate'`, `int_lin`, `ev_loc`, `rv_add`, `span_soLoc` (`Development/WeilBound/ThetaLifts/LocalTheory/UnramifiedCohomology/SpanSoLoc.lean:21-183`) — PROOF-READ.
  - `PositivityTheory.ThKG.Loc.FL.point`, `fLocB_of` (`FLocBOf.lean:21-229`), `PositivityTheory.ThKCT.soStab_of` (`SoStab.lean:25-29`), `PositivityTheory.ThKCT.soEv_of'` (`SoZeroAOf.lean:6-7`) — PROOF-READ; `PositivityTheory.ThKG.Loc.KInv.push`, `htEx`, `part_comm`, `kInv` (`KAtCompact.lean:20-331`), `PositivityTheory.ThKF.unimodularity_holds` (`Unimod.lean:102-109`) — STATEMENT-READ (full signatures verified).
- **Helper Lemma `P4.S7.R10.L4`** (`res:P4.S7.R10.L4`):
  - `PositivityTheory.ThKG.Loc.Bump.bumpA_fin`, `bumpB_fin` (`BumpAFin.lean:8-13`), `genA`, `genB`, `kap_ex` (`Development/WeilBound/ThetaLifts/LocalTheory/ArchimedeanBumps/BumpAOf.lean:27-291`) — PROOF-READ.
  - `PositivityTheory.ThKG.Loc.Bump.coreA`, `coreB` (`Development/WeilBound/ThetaLifts/LocalTheory/ArchimedeanBumps/ContinuousOnRationalWeight.lean:61-191`) — PROOF-READ.
  - `PositivityTheory.ThKG.Loc.Bump.tate`, `FT_gm` (`Development/WeilBound/ThetaLifts/LocalTheory/ArchimedeanBumps/IntegrableConjPowGaussian.lean:160-274`) — PROOF-READ.
  - `eiDense_of` (`ArchHeisOf.lean:114-159`), `core_bump` (`ExistsDensity.lean:12-64`) — STATEMENT-READ (full signatures verified).
- **Helper Lemma `P4.S7.R10.L5`** (`res:P4.S7.R10.L5`):
  - `PositivityTheory.ThKG.CayleyTransformDarboux.realUniq`, `cayley`, `darboux_ext`, `weilB_eq`, `good_unit`, `exists_rot` (`DarbouxExt.lean:24-265`), `exists_unit` (`ExistsTorus.lean:69-77`) — PROOF-READ; `PositivityTheory.ThKF0.schur` (`EqZeroOfTheta.lean:110-116`) — STATEMENT-READ (full signature verified).
- **Helper Lemma `P4.S7.R10.L6`** (`res:P4.S7.R10.L6`, covers `PositivityTheory.ThKG.Loc.ArchimedeanMultiplicityOne`):
  - `PositivityTheory.ThKG.CayleyTransformDarboux.archimedean_multiplicity_one_of`, `archimedean_multiplicity_one_of_lie`, `core`, `FD`, `FD.levi`, `FD.unip` (`ArchimedeanMultiplicityOneOf.lean:33-328`; `ArchimedeanMultiplicityOneOfLie.lean:12-16`), `IsPar`, `par_zero`, `par_line` (`ParZero.lean:50-197`), `exists_torus` (`ExistsTorus.lean:99-116`) — PROOF-READ.
- **Helper Lemma `P4.S7.R10.L7`** (`res:P4.S7.R10.L7`, covers `PositivityTheory.ThKG.Loc.UnramifiedMultiplicityOneProportional`, `UnramifiedDeterminedBySpherical`, `RamifiedMultiplicityOne`, and `PositivityTheory.BernsteinRamification.Close.ramifiedMultiplicityOne`):
  - `PositivityTheory.ThKG.Loc.unramifiedProportional_holds`, `unramifiedDeterminedBySpherical_holds`, `parDec` (`UnramifiedDeterminedBySphericalHolds.lean:20-161`), `PositivityTheory.BernsteinRamification.Close.ramifiedMultiplicityOne` (`RamifiedMultiplicityOne.lean:15-17`; geometric filtration route), `PositivityTheory.ThKG.LocalRamifiedLeviRestriction.ramifiedMultiplicityOne_of_bernstein`, `pair_multiplicity_one_ramified` (`RamifiedMultiplicityOneOfBernstein.lean:59-311`), `trans_inv`, `mod_inv`, `swap_mid`, `red`, `aug_ker`, `local_multiplicity_one_irreducible_GL` (`LocalMultiplicityOneIrreducibleGL.lean:61-274`), `PositivityTheory.KCo.irr_ind` (`TopOfMap.lean:96-140`) — PROOF-READ; `dixmier_commutant_scalar`, `irrF'`, `rank_SB` (`SlopeTestRemainingChoices.lean:33-180`) — STATEMENT-READ (full signatures verified).
- **Helper Lemma `P4.S7.R10.L8`** (`res:P4.S7.R10.L8`):
  - `PositivityTheory.ThKG.Std.stdB`, `stdA`, `data`, `nu_data`, `eps_eq` (`ExistsVol.lean:85-288`), `std_mul`, `pRam_low`, `pRam_ne`, `std_pair`, `omA_std`, `omB_std` (`SmallFSing.lean:33-241`), `lin_uniq`, `ev0W`, `ev0B`, `evA`, `evB`, `cone_val` (`ConeVal.lean:25-203`), `detB`, `detA`, `int_ev`, `int_cone` (`SplitProd.lean:16-258`), `gI_small`, `gI_big`, `gI_gauss` (`IntIndPow.lean:128-252`), `idele_int` (`IdeleInt.lean:148-189`) — PROOF-READ.
- **Proposition `P4.S7.R10`** (`res:P4.S7.R10`, covers `LocB'`, `LocA'`, `stepFac` ingredients of `R10`):
  - `PositivityTheory.ThKG.Loc.locB_of` (`Development/WeilBound/ThetaLifts/LocalTheory/LocBOf.lean:17-250`) — PROOF-READ (full proof read line by line).
  - `PositivityTheory.ThKG.Loc.locA_of` (`Development/WeilBound/ThetaLifts/LocalTheory/LocAOf.lean:17-174`) — PROOF-READ (full proof read line by line).
  - `PositivityTheory.ThKG.Loc.Cone.coneFac_of` (`Development/WeilBound/ThetaLifts/LocalTheory/ConeShifts/ConeFacOf.lean:17-20`) — PROOF-READ.
  - `PositivityTheory.ThKG.Loc.Hyp2`, `wT`, `stepFac_eq`, `prod_w`, `nu_eq`, `hasExp_div`, `cone_sum`, `pure_smul`, `ex_p_ne`, `one_const` (`Development/WeilBound/ThetaLifts/LocalTheory/StepFacEq.lean:17-96`) — PROOF-READ.
  - `PositivityTheory.ThKG.Loc.hyp_of` (`Development/WeilBound/ThetaLifts/LocalTheory/HypOf.lean:13-18`) — PROOF-READ.
  - `PositivityTheory.ThKG.Loc.coneI_eq`, `tens_step` (`Development/WeilBound/ThetaLifts/LocalTheory/MemPolData.lean:161-201`) — PROOF-READ.
  - Downstream consumer verification: `PositivityTheory.ThKG.Loc.Cone.coneIntegralFactorisation_of` (`P4_S7_d.tex` line 294 cites `res:P4.S7.R10`; proved in `res:P4.S7.R10.L2`~(A)).
- **Helper Lemma `P4.S7.R11.L1`** (`res:P4.S7.R11.L1`, covers `GlobalTheory.ThK.AnAll` / `PositivityTheory.ThKF.anAll_of` needed by `keyA_of`):
  - `PositivityTheory.ThKF.anAll_of`, `exists_enlarge`, `kill_aug` (`Development/WeilBound/ThetaLifts/CartanFactorisation/ExistsEnlarge.lean:12-118`) — PROOF-READ (full proof read line by line).
  - `PositivityTheory.ThKF.pure_mem_So` (`Development/WeilBound/ThetaLifts/CartanFactorisation/Factor.lean:64-90`) — PROOF-READ.
  - `PositivityTheory.ThKF.iLeft` (`InjPure.lean:28-30`) — STATEMENT-READ (full signature verified).
- **Proposition `P4.S7.R11`** (`res:P4.S7.R11`, covers `KeyB`, `KeyA`, `RelA`, `keyB_of`, `keyA_of`, `LeviEx`, `EvZero`, `EvCone`, `StabEx`):
  - `PositivityTheory.ThKG.keyB_of`, `keyA_of`, `alg_B`, `alg_A`, `KeyB`, `KeyA`, `RelA` (`Development/WeilBound/ThetaLifts/ConeHypotheses/KeyAOf.lean:12-127`) — PROOF-READ (full proof read line by line).
  - `PositivityTheory.ThKG.Tow.leviEx` (`TowerModels/LeviEx.lean:102-103`) — PROOF-READ.

---

## Sketch vs Lean Disagreements (and Resolutions)

1. **First root of `P4.S7.R10` vs proposition statement**: `results_part4.jsonl` puts `PositivityTheory.BernsteinRamification.Close.ramifiedMultiplicityOne` as the first entry of `P4.S7.R10.lean_roots`, whereas the mathematical statement of `P4.S7.R10` is the conjunction of `PositivityTheory.ThKG.LocB'` and `PositivityTheory.ThKG.LocA'` (`PolDense.lean:46-65`), proved by `locB_of` and `locA_of`. Accordingly, `ramifiedMultiplicityOne` is placed on `\Lean{...}` of Helper Lemma `res:P4.S7.R10.L7`, while `LocB'`, `LocA'`, `locB_of`, `locA_of` lead `\Lean{...}` of Proposition `res:P4.S7.R10`.
2. **Vacuity branch and outer binders**: Lean's `LocB'`, `LocA'`, `KeyB`, and `KeyA` quantify over arbitrary `F, E, σ, B, G, G₁, R, R₁` satisfying only `CfgB`/`CfgA` (without requiring `∃ X ω ω', IsTriple B G X ω ω'` up front), returning `C = 1` vacuously if no triple exists (`LocBOf.lean:21-22`, `LocAOf.lean:21-22`, `KeyAOf.lean:41-43, 92-94`). Both Proposition `res:P4.S7.R10` and Proposition `res:P4.S7.R11` state this vacuity clause explicitly alongside the non-vacuous content.
3. **Explicit universal signs and ideal signs**: Lean wraps `(e₁, e₂, s : ℤˣ)` existentially in `LocB'`, `LocA'`, `KeyB`, `KeyA`. In the proof (`IdealId0.lean:49-50` and `ExistsVol.lean:162-288`), `(e₁, e₂, s)` equals `(-1, -1, 1)` in Case~(B) and `(1, 1, 1)` in Case~(A), with fractional ideal $\mathfrak{a}=\mathfrak{b}_H^{-1}\overline{\mathfrak{b}_{H'}}$ in Case~(B) and $\mathfrak{a}=\mathfrak{b}_H\mathrm{codiff}_E\overline{\mathfrak{b}_{H'}}^{-1}$ in Case~(A). Both existentially quantified statements and the explicit sign choices in the proofs are recorded.
4. **Codimension-$2$ cone factorisation for arbitrary $q$**: In `P4.S7.R10.L2` Case~(A) and Step~(3), `coneIntegralFactorisation_of` (`ConeFactorisationOfCodimensionTwo.lean:32-56`) proves the cone factorisation without assuming $q = 0$, and `coneFactorisation_of_codimension_two` (`lines 82-85`) specialises it to `CfgA` ($q = q_1 = 0$). `P4.S7.R10.L2` states Case~(A) for arbitrary $q = q_1$ (`q = q₁ = 0` as special case) so downstream `P4_S7_d.tex` (which cites `\cref{res:P4.S7.R10}` at line 294 for arbitrary-$q$ codimension-2 cone factorisation) is fully supported.
5. **Parameter dependencies of $C$ and `Below`**: In `P4.S7.R10` (`LocB'`/`LocA'`), $C$ depends on `(F, E, σ, B, a, b (or a'), G, G₁, H, H', R, R₁, e, e', K, μ_K, μ)`; in `P4.S7.R11` (`KeyB`/`KeyA`), `keyB_of`/`keyA_of` eliminate `e, e', K, μ_K, μ` internally (`C := C₂ * C₁ / C₀`), so $C$ depends only on `(F, E, σ, B, a, b (or a'), G, G₁, H, H', R, R₁)`. Both dependency sets are printed verbatim, and `Below (p+q)` is unfolded completely before `res:P4.S7.R10`.
6. **Notation clashes ($T_X$ vs $T$, $\sigma$, $L^{S_0}$-argument)**: $\sigma$ is preserved exclusively for field conjugation $E/F$; the step factor is written $\mathrm{SF}_{B,X}(e_1,e_2,s;\mathfrak{b},\mathfrak{c};z_0)$ matching `P4_S7_e.tex`; $T_X := S_0 \cup Q$ is kept distinct from summation support $T \supseteq T_X$; and in Case~(B) the partial $L$-value is evaluated at $\frac{a-(b+2)}{2}+1 = \frac{a-b}{2}$ (`LocB'`, `KeyB`).
7. **Placement of `AnAll` (`P4.S7.R11.L1`)**: `PositivityTheory.ThKG.keyA_of` (`KeyAOf.lean:88-89`) explicitly requires `(hA : AnAll)`, whereas `results_part4.jsonl` places `anAll_of` in `P4.S7.R19.lean_roots` (`P4_S7_e.tex`, chunk 5). To keep Section~7's dependency order strictly acyclic, `AnAll` is proved directly in Lemma `res:P4.S7.R11.L1` from `P4.S1.R04`, `P4.S1.R05`, and `P4.S6.R08`~(a) prior to `res:P4.S7.R11`, using a label (`res:P4.S7.R11.L1`) distinct from chunk~5's `res:P4.S7.R19.L1`.
8. **Tate constant in `bumpB` (`L4`)**: `Bump.tate` (`IntegrableConjPowGaussian.lean:176-274`) proves the functional equation with `∃ Z : ℂ` without asserting `Z ≠ 0`; `Bump.coreB` (`ContinuousOnRationalWeight.lean:177-191`) uses `Z` to obtain `∫ = (Z * c) * 0 = 0`, directly contradicting `hφ : ∫ ≠ 0` from `core_bump`. `P4.S7.R10.L4` Case~(B) follows this exact structure.

---

## Extra Dependencies Used (not in `P4.S7.R10.deps` or `P4.S7.R11.deps`)

All extra references point strictly earlier in Part~IV or Appendix~A (preserving topological order):
- `P4.S1.R01` (`Base`, `Base.IsGood`, CM extension $E/F$, $v_1$, $\tau_1$, $P$, $\tau_v$, $\psi$),
- `P4.S1.R02` (`Plane`, `Plane.IsAdapted`, dual-pair axioms),
- `P4.S1.R03` (Weil representations, Darboux coordinates, vacuum vectors $\varphi_v^0, {\varphi'_v}^0$, linear models),
- `P4.S1.R04` (`ThetaBasic`, left invariance of theta series $\theta,\theta'$),
- `P4.S1.R05` (`WeilConv` and unimodularity of $U(V')(\A_F)$, used in `P4.S7.R10.L1`, `R10.L3`, `R10`, `R11.L1`),
- `P4.S1.R06` ($S_o$, $S_{o,v_1}$, and continuity/convergence on $S_o$),
- `P4.S6.R01` (`Geo`, `Geo.IsGood`, `Chars`, `Chars.IsGood`, `IsTriple`, `IsMatched`, `PolData`, `PolMatch`, `PolConst`),
- `P4.S6.R09` (`Kills` / `Factor`, used in `P4.S7.R10.L1` and `R10` via `HypOf.lean:13`),
- `P4.S7.R07` (`CfgB`, `CfgA`, codimension-2 configuration),
- `P4.S7.R16`~(b) (`FacNe`, non-vanishing of $L^{S_0}(z,\nu)$ for integers $z \ge 2$ and of `stepFac`, used via `HypOf.lean:14` in `LocBOf`/`LocAOf`),
- `A.5.1` (Stone--von Neumann uniqueness of irreducible Heisenberg representations),
- `A.7.1` (Bernstein irreducibility of unitary parabolic induction $\mathrm{ind}(\mathbf{1}_{\GL_n}\boxtimes\mathbf{1}_{\GL_{d_1-n}})$).

---

## STATEMENT PASS (`P4.S7.R10` and `P4.S7.R11`, tagged `Ready C`)

| Lean identifier | Unfolded mathematical meaning in `P4_S7_c.tex` |
|---|---|
| `F, E, σ, B : Base F E` | Number fields $E/F$ with $\sigma\in\mathrm{Aut}_F(E)$ and base data $B=(\psi,(\mathrm{emb}_w)_{w\mid\infty},m_\alpha,m_\beta,P,(\tau_v)_{v\in P},v_1,\tau_1)$ (`P4.S1.R01`) |
| `G : Geo σ a a'`, `G₁ : Geo σ a₁ a'₁` | Geometric data $(p,q,V,V',W,M,M')$ of ranks $(a,a')$ and $(a_1,a'_1)$ (`P4.S6.R01`) |
| `X : Chars F E`, `X.ν`, `X.S₀`, `X.T` | Character data $(\alpha,\beta,S_0,Q)$ with quotient $\nu=\alpha/\beta$ and ramification set $T_X=S_0\cup Q$ (`P4.S6.R01`) |
| `R : RealMaps`, `Rf : FinMaps`, `IsMatched` | Archimedean maps $(\Pi_\infty,p_\infty,p'_\infty)$ (`P4.S6.R04`), finite-place maps $(\Pi_v,p_v,p'_v)_v$ (`P4.S6.R07`), locally matched admissible triples (`P4.S6.R01`) |
| `CfgB`, `CfgA`, `H.IsAdapted`, `H'.IsAdapted` | Configuration~B / configuration~A data with adapted hyperbolic planes $H,H'$ at positions $(0,b+1)$ and $(a,a+b+1)$ / $(0,b+1)$ (`P4.S7.R07`, `P4.S1.R02`) |
| `IsEv`, `iso0`, `isoB`, `isoA` | Evaluation operators $e, e'$ satisfying Heisenberg--lattice--tensor compatibility (`P4.S7.R08`) |
| `IsStab`, `K`, `μK`, `μ`, `cone`, `shiftB`, `shiftA` | Stabiliser subgroup $K$ fixing $\widehat{L}_Y$ and commuting with archimedean Cartan involutions, Haar measures $\mu_K,\mu$, and adelic cone integral `cone_B`/`cone_A` (`P4.S7.R08`) |
| `Below (G.p + G.q)`, `Claim` | Inductive hypothesis below $p+q$ (`PolConst`, non-vanishing polynomial $I_{G_0}\neq 0$ and $I'_{G_0}\neq 0$ on $S_o(G_0)$ for all matched triples with $p_0+q_0 < p+q$) |
| `PolData`, `PolMatch`, `PolConst`, `M'.So` | Polynomial Fock vectors, polynomially matched pairs $(\Phi,\Phi')$, proportionality $I_1(\Phi_1)=c_1 I'_1(\Phi'_1)$ on $S_o(G_1)$, and $S_o$ space (`P4.S1.R06`, `P4.S6.R01`) |
| `stepFac`, `charL` | Explicit step factor $\mathrm{SF}_{B,X}(e_1,e_2,s;\mathfrak{b}_H,\mathfrak{b}_{H'};z_0)$ and partial Hecke $L$-value $L^{S_0}(z,\nu)$ defined in preamble before `res:P4.S7.R10` |
| `LocB'`, `LocA'` | Parts~(B) and~(A) of Proposition `res:P4.S7.R10` |
| `AnAll` | Lemma `res:P4.S7.R11.L1` |
| `Split2`, `IsLevi`, `RelA`, `KeyB`, `KeyA` | Constant-term splittings $(f_\alpha,f_\beta)$, $(1,h_1)$-Levi elements $l\in U(W)(\A_F)$ along $H'$ (`P4.S7.R08`), parts~(B) and~(A) of Proposition `res:P4.S7.R11` |

No Lean identifier or census tag remains in any printed statement.

---

## DELEGATED TO THE FORMALIZATION (all 98 unique `\LeanRef` pointers of kind (c))

1. `PositivityTheory.ThKG.Loc.so_slice` (`Development/WeilBound/ThetaLifts/LocalTheory/AdmissiblePureTensorSchwartz.lean:113-137`) — PROOF-READ; slicing off the $v_1$-component of a pure tensor in $S_o(G)$ places it in $\mathrm{span}_\C S_o^{\mathrm{loc}}(G)$.
2. `PositivityTheory.ThKF.injGen` (`Development/WeilBound/ThetaLifts/CartanFactorisation/CuspidalClassOfWeilConvergence.lean:72-176`) — PROOF-READ; packaging finite-place kernel irreducibility and archimedean $(\mathfrak{u}(W_\infty), K_{W,\infty})$-irreducibility into contrapositive pure-tensor non-vanishing.
3. `PositivityTheory.ThKG.Loc.sideV` (`Development/WeilBound/ThetaLifts/LocalTheory/AdmissiblePureTensorSchwartz.lean:233-240`) — PROOF-READ; instantiating the local descent side-condition record on the $V$-side from matching and Weil convergence.
4. `PositivityTheory.ThKG.Loc.side_condition_vanishing` (`Development/WeilBound/ThetaLifts/LocalTheory/AdmissiblePureTensorSchwartz.lean:241-249`) — PROOF-READ; instantiating the local descent side-condition record on the $V'$-side when $q=0$ using `kills0_of`.
5. `PositivityTheory.ThKG.Loc.sideSo` (`Development/WeilBound/ThetaLifts/LocalTheory/AdmissiblePureTensorSchwartz.lean:256-287`) — PROOF-READ; instantiating the local descent side-condition record on $S_o$ when $q\ge 1$.
6. `PositivityTheory.ThKG.Loc.kerF` (`Development/WeilBound/ThetaLifts/LocalTheory/ISmulEqZero.lean:164-171`) — PROOF-READ; kernel descent $\ker \pi_f \cap S_v \subseteq \ker(\pi_{1,f}\circ \Lambda_v)$ obtained by varying the $v$-component of a test pure tensor against `inj`.
7. `PositivityTheory.ThKG.Loc.kerI` (`Development/WeilBound/ThetaLifts/LocalTheory/ISmulEqZero.lean:172-179`) — PROOF-READ; kernel descent $\ker \pi_\infty \cap \mathrm{Pol} \subseteq \ker(\pi_{1,\infty}\circ L)$ obtained by varying the archimedean component of a test pure tensor.
8. `PositivityTheory.ThKG.Loc.eqF` (`Development/WeilBound/ThetaLifts/LocalTheory/ISmulEqZero.lean:180-195`) — PROOF-READ; finite-place parabolic equivariance of $\lambda_v$ deduced from the theta-integral transformation law and injectivity at $N_1$.
9. `PositivityTheory.ThKG.Loc.eqN` (`Development/WeilBound/ThetaLifts/LocalTheory/ISmulEqZero.lean:217-236`) — PROOF-READ; annihilation of $\lambda_\infty$ on unipotent Lie derivatives deduced by differentiating along constant paths $t=1$.
10. `PositivityTheory.ThKG.Loc.eqL` (`Development/WeilBound/ThetaLifts/LocalTheory/ISmulEqZero.lean:237-268`) — PROOF-READ; Lie-algebraic Levi equivariance of $\lambda_\infty$ obtained from the product rule on $\chi(\tau(s))\abs{\tau(s)}_{\A_E}^{\mathsf r_0}$ at $s=0$.
11. `PositivityTheory.ThKG.Loc.eqK` (`Development/WeilBound/ThetaLifts/LocalTheory/ISmulEqZero.lean:196-216`) — PROOF-READ; equivariance of $\lambda_\infty$ under $K_{W,\infty}\cap\mathrm{Levi}_{H'}$ deduced from the theta-integral transformation law.
12. `PositivityTheory.ThKG.Loc.Cone.measEx_of` (`Development/WeilBound/ThetaLifts/LocalTheory/ConeShifts/ContinuousFc.lean:228-261`) — PROOF-READ; constructing local product Haar measure data for a compact stabiliser $K$ and $\A_E^\times$.
13. `PositivityTheory.ThKG.Loc.Cone.Id.idealId0` (`Development/WeilBound/ThetaLifts/LocalTheory/ConeShifts/IdealId0.lean:41-48`) — PROOF-READ; converting lattice membership of local shifts $1_v\,\mathrm{sh}(l)$ into fractional ideal bounds via adapted-plane duality (`lines`, `memA`, `memB`).
14. `PositivityTheory.ThKG.Loc.Cone.Id.idealId'` (`Development/WeilBound/ThetaLifts/LocalTheory/ConeShifts/IdealId0.lean:49-74`) — PROOF-READ; evaluating $\nu(\mathfrak{a})=\nu(\mathfrak{b}_H)^{e_1}\nu(\mathfrak{b}_{H'})^{e_2}$ using parity of $a+a'$ and unramifiedness of $E/F$ at $P$ and $\mathrm{codiff}_E$.
15. `PositivityTheory.ThKG.Loc.Cone.ideleFub` (`Development/WeilBound/ThetaLifts/LocalTheory/ConeShifts/FubMain.lean:189-286`) — PROOF-READ; Fubini factorisation of Haar measures on $K$ and $\A_E^\times$ into infinite and finite local components up to a non-zero normalisation constant.
16. `PositivityTheory.ThKG.Loc.Cone.Fin.tate` (`Development/WeilBound/ThetaLifts/LocalTheory/ConeShifts/KAtCompact.lean:61-135`) — STATEMENT-READ; integrability and Schwartz preservation of the local $\A_{E,v}^\times$-cone integral at a finite place $v$ when $z\ge 2$.
17. `PositivityTheory.ThKG.Loc.Cone.Fin.finCone2_of` (`Development/WeilBound/ThetaLifts/LocalTheory/ConeShifts/KAtCompact.lean:136-218`) — STATEMENT-READ; compact $K_v$-averaging preserves Schwartz space and defines the finite local cone operators $\Lambda_v$.
18. `PositivityTheory.ThKG.Loc.Cone.uLocP` (`Development/WeilBound/ThetaLifts/LocalTheory/ConeShifts/FubMain.lean:23-35`) — PROOF-READ; evaluating the unramified local zeta sum over $\varpi_w^{\operatorname{ord}_w(\mathfrak{a})}\cO_{E,w}\setminus\{0\}$ into $(1-\nu_w(\varpi_w)N(w)^{-z})^{-1}$.
19. `PositivityTheory.ThKG.Loc.Cone.tail` (`Development/WeilBound/ThetaLifts/LocalTheory/ConeShifts/FubMain.lean:70-143`) — PROOF-READ; absolute convergence of the tail product outside $T$ to the partial Euler product as $T'\supseteq T$ grows.
20. `PositivityTheory.ThKG.Loc.Cone.lim_tw` (`Development/WeilBound/ThetaLifts/LocalTheory/ConeShifts/FubMain.lean:42-67`) — PROOF-READ; finite-set limit evaluation of twisted local Euler factors into `charL`.
21. `PositivityTheory.ThKG.Loc.Cone.euler` (`Development/WeilBound/ThetaLifts/LocalTheory/ConeShifts/FubMain.lean:145-185`) — PROOF-READ; combining finite unramified factors in $T\setminus T_X$ with the tail product and cancelling $\mathfrak{a}$-valuation factors outside $P$.
22. `PositivityTheory.ThKG.Loc.FL.tate'` (`Development/WeilBound/ThetaLifts/LocalTheory/UnramifiedCohomology/SpanSoLoc.lean:21-95`) — PROOF-READ; finiteness of range, local constancy, and integrability of $l\mapsto e'_{v_1}(\rho(1_{v_1}u(l))\varphi)$ on $\A_{E,v_1}^\times$.
23. `PositivityTheory.ThKG.Loc.FL.int_lin` (`Development/WeilBound/ThetaLifts/LocalTheory/UnramifiedCohomology/SpanSoLoc.lean:96-112`) — PROOF-READ; commutation of linear functionals with finite-range locally constant Bochner integrals.
24. `PositivityTheory.ThKG.Loc.FL.rv_add` (`Development/WeilBound/ThetaLifts/LocalTheory/UnramifiedCohomology/SpanSoLoc.lean:157-175`) — PROOF-READ; additivity of the Heisenberg action along isotropic vectors with $\langle x_{H'},x_{H'}\rangle=0$.
25. `PositivityTheory.ThKG.Loc.FL.ev_loc` (`Development/WeilBound/ThetaLifts/LocalTheory/UnramifiedCohomology/SpanSoLoc.lean:113-150`) — PROOF-READ; local equivariance of $e_{v_1}$ derived from global intertwining on pure tensors.
26. `PositivityTheory.ThKG.Loc.KInv.push` (`Development/WeilBound/ThetaLifts/LocalTheory/UnramifiedCohomology/KAtCompact.lean:20-29`) — STATEMENT-READ; pushforward of Haar measure along a surjective continuous homomorphism of compact groups.
27. `PositivityTheory.ThKG.Loc.KInv.htEx` (`Development/WeilBound/ThetaLifts/LocalTheory/UnramifiedCohomology/KAtCompact.lean:150-230`) — STATEMENT-READ; constructing the continuous right-$K$-invariant parabolic modular height function from the Iwasawa decomposition.
28. `PositivityTheory.ThKG.Loc.KInv.part_comm` (`Development/WeilBound/ThetaLifts/LocalTheory/UnramifiedCohomology/KAtCompact.lean:231-251`) — STATEMENT-READ; decomposing an element $k\in K$ at place $v$ into its $v$-projection idempotent factor and complementary factor.
29. `PositivityTheory.ThKF.unimodularity_holds` (`Development/WeilBound/ThetaLifts/CartanFactorisation/Unimod.lean:102-109`) — STATEMENT-READ; unimodularity of the global and local unitary groups.
30. `PositivityTheory.ThKCT.soStab_of` (`Development/WeilBound/ThetaLifts/SmallCones/SoStab.lean:25-29`) — STATEMENT-READ; stability of $S_o$ under rank-$1$ Heisenberg shifts $\rho(u)$.
31. `PositivityTheory.ThKCT.soEv_of'` (`Development/WeilBound/ThetaLifts/SmallCones/SoZeroAOf.lean:6-7`) — STATEMENT-READ; preservation of $S_o$ by the evaluation map $e'$.
32. `PositivityTheory.ThKG.Loc.FL.span_soLoc` (`Development/WeilBound/ThetaLifts/LocalTheory/UnramifiedCohomology/SpanSoLoc.lean:176-183`) — PROOF-READ; closure of $S_o^{\mathrm{loc}}(G_1)$ under finite $\C$-linear combinations via full-rank linear model kernels.
33. `PositivityTheory.ThKG.Loc.Bump.kap_ex` (`Development/WeilBound/ThetaLifts/LocalTheory/ArchimedeanBumps/BumpAOf.lean:256-266`) — PROOF-READ; extracting integer archimedean weight exponents $\kappa_w > a+a'$ of $\nu$ from `IsTriple`.
34. `PositivityTheory.ThKG.Loc.Bump.core_bump` (`Development/WeilBound/ThetaLifts/LocalTheory/ArchimedeanBumps/ExistsDensity.lean:12-64`) — STATEMENT-READ; constructing a Schwartz bump function concentrating near $x_0$ to detect strictly positive real-part integrals.
35. `PositivityTheory.ThKG.CayleyTransformDarboux.darboux_ext` (`Development/WeilBound/ThetaLifts/LocalTheory/ToralCohomology/DarbouxExt.lean:96-101`) — PROOF-READ; extensionality criterion for Darboux identifications from equality on basis elements.
36. `PositivityTheory.ThKF0.schur` (`Development/WeilBound/ThetaLifts/LeviDeterminants/EqZeroOfTheta.lean:110-116`) — STATEMENT-READ; Stone--von Neumann Schur lemma on Schwartz--Bruhat space over $\A_F$.
37. `PositivityTheory.ThKG.CayleyTransformDarboux.good_unit` (`Development/WeilBound/ThetaLifts/LocalTheory/ToralCohomology/DarbouxExt.lean:159-182`) — PROOF-READ; invertibility and finite-place-triviality of $\mathsf t = \tfrac{1}{2}(g+1)$ when $\det(g_w+1)\neq 0$ at infinity.
38. `PositivityTheory.ThKG.CayleyTransformDarboux.cayley` (`Development/WeilBound/ThetaLifts/LocalTheory/ToralCohomology/DarbouxExt.lean:24-91`) — PROOF-READ; explicit $2\times 2$ block matrix factorisation $g_d = w n_d w^{-1} p_d$ in the doubled unitary group.
39. `PositivityTheory.ThKG.CayleyTransformDarboux.exists_rot` (`Development/WeilBound/ThetaLifts/LocalTheory/ToralCohomology/DarbouxExt.lean:184-212`) — PROOF-READ; existence of a unit-circle scalar $z$ avoiding roots of $\det(z g_w + 1)$ at all real places simultaneously.
40. `PositivityTheory.ThKG.CayleyTransformDarboux.exists_unit` (`Development/WeilBound/ThetaLifts/LocalTheory/ToralCohomology/ExistsTorus.lean:69-77`) — PROOF-READ; weak approximation at infinity lifting a family of norm-$1$ scalars to a pure archimedean idèle in $\A_E^\times$.
41. `PositivityTheory.ThKG.CayleyTransformDarboux.FD` (`Development/WeilBound/ThetaLifts/LocalTheory/ToralCohomology/ArchimedeanMultiplicityOneOf.lean:33-41`) — PROOF-READ; structure bundling compatible Fock diagonal frames along an adapted hyperbolic plane $H'$.
42. `PositivityTheory.ThKG.CayleyTransformDarboux.exists_torus` (`Development/WeilBound/ThetaLifts/LocalTheory/ToralCohomology/ExistsTorus.lean:99-116`) — PROOF-READ; weak approximation lifting $(e^{\varsigma l_w})_{w\mid\infty}$ to a smooth one-parameter subgroup of $\A_{E,\infty}^\times$ and computing the derivative of $\chi(\mathsf t(\varsigma))\abs{\mathsf t(\varsigma)}_{\A_E}^{\mathsf r_0}$.
43. `PositivityTheory.ThKG.CayleyTransformDarboux.FD.levi` (`Development/WeilBound/ThetaLifts/LocalTheory/ToralCohomology/ArchimedeanMultiplicityOneOf.lean:75-104`) — PROOF-READ; matrix-entry computation identifying infinitesimal Levi generators along $H'$ in Fock coordinates.
44. `PositivityTheory.ThKG.CayleyTransformDarboux.FD.unip` (`Development/WeilBound/ThetaLifts/LocalTheory/ToralCohomology/ArchimedeanMultiplicityOneOf.lean:105-130`) — PROOF-READ; matrix-entry computation identifying infinitesimal unipotent generators along $H'$ in Fock coordinates.
45. `PositivityTheory.ThKG.CayleyTransformDarboux.IsPar` (`Development/WeilBound/ThetaLifts/LocalTheory/ToralCohomology/ParZero.lean:50-59`) — PROOF-READ; predicate recording the Lie-algebraic parabolic intertwining and annihilation relations.
46. `PositivityTheory.ThKG.Loc.parDec` (`Development/WeilBound/ThetaLifts/LocalTheory/UnramifiedCohomology/UnramifiedDeterminedBySphericalHolds.lean:20-99`) — PROOF-READ; local parabolic decomposition $p = \mathsf u \mathsf m$ in $\U(W)(F_v)$ for $v\notin T_X$.
47. `PositivityTheory.ThKG.LocalRamifiedLeviRestriction.trans_inv` (`Development/WeilBound/ThetaLifts/LocalTheory/DixmierCommutants/LocalMultiplicityOneIrreducibleGL.lean:61-91`) — PROOF-READ; translation invariance along the last column $z_2$ induced by right multiplication by unipotent matrices along $H'$.
48. `PositivityTheory.ThKG.LocalRamifiedLeviRestriction.mod_inv` (`Development/WeilBound/ThetaLifts/LocalTheory/DixmierCommutants/LocalMultiplicityOneIrreducibleGL.lean:99-106`) — PROOF-READ; left $\GL_{\mathsf n}$-modular invariance on the $z_2$-column from left coinvariance.
49. `PositivityTheory.ThKG.LocalRamifiedLeviRestriction.swap_mid` (`Development/WeilBound/ThetaLifts/LocalTheory/DixmierCommutants/LocalMultiplicityOneIrreducibleGL.lean:107-113`) — PROOF-READ; replacing the $z_1$-column indicator function while preserving $L$-values using $\GL_{\mathsf n}$-invariance at ramified $\nu_v$.
50. `PositivityTheory.ThKG.LocalRamifiedLeviRestriction.aug_ker` (`Development/WeilBound/ThetaLifts/LocalTheory/DixmierCommutants/LocalMultiplicityOneIrreducibleGL.lean:184-214`) — PROOF-READ; verification that twisted $\GL_{\mathsf n}$-coinvariants supported on full-rank $\mathsf n\times\mathsf d_1$ matrices lie in $\ker(L\circ \mathrm{tn}_1)$.
51. `PositivityTheory.KCo.irr_ind` (`Development/WeilBound/CoreStatements/LocallyConstantCoinvariants/TopOfMap.lean:96-140`) — PROOF-READ; reformulation of Bernstein's irreducibility theorem for $\mathrm{ind}(\mathbf{1}_{\GL_{\mathsf n}}\boxtimes\mathbf{1}_{\GL_{\mathsf d_1-\mathsf n}})$ in terms of $S_{\mathrm{full}}$ and coinvariants.
52. `PositivityTheory.ThKG.LocalRamifiedLeviRestriction.irrF'` (`Development/WeilBound/ThetaLifts/LocalTheory/DixmierCommutants/SlopeTestRemainingChoices.lean:108-143`) — STATEMENT-READ; specialisation of `irr_ind` to submodules $N\supseteq \mathrm{aug}_{\mathsf n}$ of matrix Schwartz functions.
53. `PositivityTheory.ThKG.LocalRamifiedLeviRestriction.rank_SB` (`Development/WeilBound/ThetaLifts/LocalTheory/DixmierCommutants/SlopeTestRemainingChoices.lean:146-180`) — STATEMENT-READ; countable $\C$-dimension bound on $\mathcal{S}(V)$ over a second countable Hausdorff space via compact-open bases.
54. `PositivityTheory.ThKG.LocalRamifiedLeviRestriction.dixmier_commutant_scalar` (`Development/WeilBound/ThetaLifts/LocalTheory/DixmierCommutants/SlopeTestRemainingChoices.lean:33-100`) — STATEMENT-READ; Dixmier's Schur lemma over $\C$ for irreducible representations of countable $\C$-dimension.
55. `PositivityTheory.ThKG.Std.nu_data` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/ExistsVol.lean:145-151`) — PROOF-READ; extracting ramified conductor $c_v = \kappa + 1 \ge 1$ and $\nu_{\tau_v\circ\sigma}=\nu_v^{-1}$ at $v\in T_X$.
56. `PositivityTheory.ThKG.Std.std_mul` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/SmallFSing.lean:33-62`) — PROOF-READ; direct matrix evaluation of $\mathrm{std}_{\bullet}(gY)$ restricting $g\in\GL_{\mathsf n}(F_v)$ to the maximal compact subgroup.
57. `PositivityTheory.ThKG.Std.pRam_low` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/SmallFSing.lean:135-149`) — PROOF-READ; evaluating the ramified zeta integral $Z_v(\mathrm{std}_A)$ on lower-triangular unipotent elements.
58. `PositivityTheory.ThKG.Std.std_pair` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/SmallFSing.lean:173-219`) — PROOF-READ; verifying $Z_v(\mathrm{std}_A)=Z'_v(\mathrm{std}_B)$ on all Cartan shells and lower-triangular blocks.
59. `PositivityTheory.ThKG.Std.pRam_ne` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/SmallFSing.lean:168-172`) — PROOF-READ; non-vanishing of $Z_v(\mathrm{std}_A)$ at the identity.
60. `PositivityTheory.ThKG.Std.omA_std` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/SmallFSing.lean:231-235`) — PROOF-READ; $\GL_a(\cO_{F_v})$-invariance of $\mathrm{std}_A$.
61. `PositivityTheory.ThKG.Std.omB_std` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/SmallFSing.lean:237-241`) — PROOF-READ; $\GL_{a'}(\cO_{F_v})$-invariance of $\mathrm{std}_B$.
62. `PositivityTheory.ThKG.Std.data` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/ExistsVol.lean:101-144`) — PROOF-READ; transferring `std_A`, `std_B` via adapted split linear models to $K_v$-invariant vectors $(\varphi,\varphi')$ with $p_v(\varphi)=p'_v(\varphi')\neq 0$.
63. `PositivityTheory.ThKG.Std.lin_uniq` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/ConeVal.lean:25-44`) — PROOF-READ; uniqueness of linear models determined by prescribed Darboux splitting characters.
64. `PositivityTheory.ThKG.Std.ev0W` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/ConeVal.lean:49-63`) — PROOF-READ; coordinate integral formula for $e_v$ in the adapted linear model in Case~(B).
65. `PositivityTheory.ThKG.Std.ev0B` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/ConeVal.lean:64-81`) — PROOF-READ; coordinate integral formula for $e'_v$ in the adapted linear model in Case~(A).
66. `PositivityTheory.ThKG.Std.evA` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/ConeVal.lean:88-121`) — PROOF-READ; coordinate integral formula for cone evaluation $e_v$ in Case~(A).
67. `PositivityTheory.ThKG.Std.evB` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/ConeVal.lean:122-155`) — PROOF-READ; coordinate integral formula for cone evaluation $e'_v$ in Case~(B).
68. `PositivityTheory.ThKG.Std.int_ev` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/SplitProd.lean:129-153`) — PROOF-READ; product evaluation integrating out the single plane column in $\mathrm{std}$.
69. `PositivityTheory.ThKG.Std.detB` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/SplitProd.lean:16-30`) — PROOF-READ; cofactor expansion along first row and first column of a $(b+2)\times(b+2)$ matrix.
70. `PositivityTheory.ThKG.Std.detA` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/SplitProd.lean:31-42`) — PROOF-READ; cofactor expansion along last column and last row of a $(b+2)\times(b+2)$ matrix.
71. `PositivityTheory.ThKG.Std.int_cone` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/SplitProd.lean:154-258`) — PROOF-READ; Fubini factorisation separating the Gauss integral $g_I$ from $r_{\mathrm{side}}$ off-diagonal $\fp_v^{c_v}$-integrals.
72. `PositivityTheory.ThKG.Std.gI_small` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/IntIndPow.lean:128-146`) — PROOF-READ; character orthogonality showing $g_I(y)=0$ when $\abs{y}_v \le N(v)^{c_v-1}$.
73. `PositivityTheory.ThKG.Std.gI_big` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/IntIndPow.lean:147-161`) — PROOF-READ; support vanishing $g_I(y)=0$ when $\abs{y}_v > N(v)^{c_v}$.
74. `PositivityTheory.ThKG.Std.idele_int` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/IdeleInt.lean:148-189`) — PROOF-READ; evaluating the $\A_{E,v}^\times$-integral of $\mathrm{dl}_{\nu_v}(l_{\tau_v})g_I(\mathsf m_v,\psi_v,\nu_v,l_{\tau_v\circ\sigma})\nu(l)\abs{l}_{\A_E}^z$ to $\cO_{F_v}^\times\times\cO_{F_v}^\times$.
75. `PositivityTheory.ThKG.Std.cone_val` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/ConeVal.lean:158-203`) — PROOF-READ; assembling `int_cone` and `idele_int` to compute the cone integral on $\mathrm{std}_B$/$\mathrm{std}_A$.
76. `PositivityTheory.ThKG.Std.gI_gauss` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/IntIndPow.lean:213-252`) — PROOF-READ; coset sum decomposition equating $g_I(\varpi_v^{-c_v})$ with $N(v)^{-c_v} g(\psi_v,\nu_v)$.
77. `PositivityTheory.ThKG.Std.eps_eq` (`Development/WeilBound/ThetaLifts/LocalTheory/StandardValuations/ExistsVol.lean:85-100`) — PROOF-READ; algebraic identification of the collected local powers with $\epsilon_v(1-z)$.
78. `PositivityTheory.ThKG.Loc.nu_eq` (`Development/WeilBound/ThetaLifts/LocalTheory/StepFacEq.lean:51-56`) — PROOF-READ; agreement of $X.\nu$ and $X'.\nu$ on pure archimedean idèles for good characters over the same base $B$.
79. `PositivityTheory.ThKG.Loc.hasExp_div` (`Development/WeilBound/ThetaLifts/LocalTheory/StepFacEq.lean:57-63`) — PROOF-READ; archimedean weight exponent of $\chi/\chi'$ equals $k-k'$.
80. `PositivityTheory.ThKG.Loc.coneI_eq` (`Development/WeilBound/ThetaLifts/LocalTheory/MemPolData.lean:161-188`) — PROOF-READ; extensionality of the archimedean cone operator $L$ across pairs sharing $\Weil(k,1)$ and $\nu|_{\A_{E,\infty}^\times}$.
81. `PositivityTheory.ThKG.Loc.fac_ev` (`Development/WeilBound/ThetaLifts/LocalTheory/MemPolData.lean:51-62`) — PROOF-READ; single-place update factorisation of an evaluation operator $e$ on pure tensors.
82. `PositivityTheory.ThKG.Loc.br_of` (`Development/WeilBound/ThetaLifts/LocalTheory/MemPolData.lean:25-50`) — PROOF-READ; packaging kernel preservation and parabolic equivariance into the bridge structure `Br`.
83. `PositivityTheory.ThKG.Loc.ev_pol` (`Development/WeilBound/ThetaLifts/LocalTheory/MemPolData.lean:93-111`) — PROOF-READ; surjectivity of $\mathrm{ei}_{\mathrm{nc}}$ on $\mathrm{Pol}$ deduced from `(PolData B M).map e = PolData B M₁`.
84. `PositivityTheory.ThKG.Loc.fac_cone` (`Development/WeilBound/ThetaLifts/LocalTheory/MemPolData.lean:63-92`) — PROOF-READ; single-place update factorisation of $\mathrm{cone}$ deduced from `cone_gen` over a finite place set $T\supseteq T_X\cup\{v_0\}$.
85. `PositivityTheory.ThKG.Loc.nz_pure` (`Development/WeilBound/ThetaLifts/LocalTheory/MemPolData.lean:145-158`) — PROOF-READ; extracting a non-vanishing pure tensor from a non-vanishing finite linear combination in a `Side` module.
86. `PositivityTheory.ThKG.Loc.bump_pt` (`Development/WeilBound/ThetaLifts/LocalTheory/MemPolData.lean:125-144`) — PROOF-READ; pairing a non-vanishing theta integral on $G_1$ with archimedean non-vanishing and polynomial density to find $f\in\mathrm{Pol}$ with $q_{1,\infty}(Lf)\neq 0$.
87. `PositivityTheory.ThKG.Loc.one_const` (`Development/WeilBound/ThetaLifts/LocalTheory/StepFacEq.lean:85-96`) — PROOF-READ; extracting a single non-zero constant $c_*$ common to all data tuples $\mathbf{i}\in\mathcal{I}$ from a unique archimedean operator $L$.
88. `PositivityTheory.ThKG.Loc.tens_step` (`Development/WeilBound/ThetaLifts/LocalTheory/MemPolData.lean:189-201`) — PROOF-READ; multilinear bookkeeping transferring placewise scalar multipliers across a finite tensor matching identity.
89. `PositivityTheory.ThKG.Loc.cone_sum` (`Development/WeilBound/ThetaLifts/LocalTheory/StepFacEq.lean:64-75`) — PROOF-READ; distributing $\mathrm{cone}$ across finite sums of Schwartz--Bruhat pure tensors.
90. `PositivityTheory.ThKG.Loc.stepFac_eq` (`Development/WeilBound/ThetaLifts/LocalTheory/StepFacEq.lean:36-43`) — PROOF-READ; rewriting `stepFac` via $\nu(\mathfrak{b}_H)^{e_1}\nu(\mathfrak{b}_{H'})^{e_2}\prod_{v\in T_X} w_T(B,X,s,z,v)$ using $T_X\subseteq P$.
91. `PositivityTheory.ThKF.iLeft` (`Development/WeilBound/ThetaLifts/CartanFactorisation/InjPure.lean:28-30`) — STATEMENT-READ; deriving left $U(V')(\A_F)$-invariance of $I'$ from left invariance of $\theta'$ and unimodularity.
92. `PositivityTheory.ThKF.pure_mem_So` (`Development/WeilBound/ThetaLifts/CartanFactorisation/Factor.lean:64-90`) — PROOF-READ; replacing the $v_1$-component of a pure tensor by an element of $\mathrm{span}_\C S_o^{\mathrm{loc}}$ yields an element of $S_o$.
93. `PositivityTheory.ThKF.exists_enlarge` (`Development/WeilBound/ThetaLifts/CartanFactorisation/ExistsEnlarge.lean:12-39`) — PROOF-READ; extending the finite place set $T$ to $T\cup\{v_1\}$ inside a tensor product of local modules.
94. `PositivityTheory.ThKF.kill_aug` (`Development/WeilBound/ThetaLifts/CartanFactorisation/ExistsEnlarge.lean:43-66`) — PROOF-READ; factoring out components outside $v_1$ to show $I'$ annihilates $v_1$-augmentation elements.
95. `PositivityTheory.ThKG.alg_B` (`Development/WeilBound/ThetaLifts/ConeHypotheses/KeyAOf.lean:12-16`) — PROOF-READ; algebraic scalar division identity $(C_2 C_1/C_0) s l (C_0 x) = c (C_1 y)$ from $C_2 s l x = c y$ and $C_0\neq 0$.
96. `PositivityTheory.ThKG.Tow.leviEx` (`Development/WeilBound/ThetaLifts/TowerModels/LeviEx.lean:102-103`) — PROOF-READ; existence of a $(1,h_1)$-Levi lift $\mathsf l\in\U(W)(\A_F)$ for every $h_1\in\U(W_1)(\A_F)$ along an adapted plane $H'$.
97. `PositivityTheory.ThKG.alg_A` (`Development/WeilBound/ThetaLifts/ConeHypotheses/KeyAOf.lean:17-19`) — PROOF-READ; algebraic identity $C_1(c(C_2 s l y)) = (C_2 C_1/C_0) s l c (C_0 y)$ when $C_0\neq 0$.
98. `PositivityTheory.BernsteinRamification.Close.ramifiedMultiplicityOne` (`Development/WeilBound/CoreStatements/TemperedRepresentationTheory/BernsteinNarrowness/BernsteinClosure/RamifiedMultiplicityOne.lean:15-17`) — PROOF-READ; geometric-filtration proof of `RamifiedMultiplicityOne` (cited side-by-side with `ramifiedMultiplicityOne_of_bernstein` in `P4.S7.R10.L7`).

---

## Ledger entries

None. Every real argument in `P4.S7.R10.L1`--`L8`, `P4.S7.R10`, `P4.S7.R11.L1`, and `P4.S7.R11` is reconstructed directly from Lean declarations, with no unproven gaps or unverified steps papered over.

---

## Build check

Compiled after final repair with `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P4_S7_c.tex" --name P4_S7_c`:
- Status: `OK` (`pages=28`, below the ~30-page ceiling; `pdf=E:\Riemann Hypothesis\paper\tex\build\P4_S7_c\main.pdf`).
- Undefined control sequences: `0`.
- Multiply defined labels: `0`.
- Overfull `\hbox` > 10pt: `0` (`max 0pt`).
- Undefined references: `135` (all external to earlier Part~IV units `res:P4.S1.*`, `res:P4.S5.*`, `res:P4.S6.*`, `res:P4.S7.R07`, `res:P4.S7.R08`, `res:P4.S7.R16`, `res:A.5.1`, `res:A.7.1`; `0` internal undefined references across `res:P4.S7.R10.L1`--`L8`, `eq:P4S7R10L4-zero`, `res:P4.S7.R10`, `res:P4.S7.R11.L1`, `res:P4.S7.R11`).
- Lean identifier audit: all `155` unique Lean identifiers (`78` occurrences / `76` unique in `\Lean{...}` and `103` occurrences / `98` unique in `\LeanRef{...}`) resolved against `E:/Riemann Hypothesis/analysis/index/decls.sqlite` with `0` missing declarations.

---

## REVIEW RESPONSES

Referee review in `E:/Riemann Hypothesis/paper/tex/reviews/P4_S7_c.review.md` identified `0` blockers, `4` major issues (`P4.S7.R10.L1`, `P4.S7.R10.L7`, `P4.S7.R10.L8`, `P4.S7.R10`), `1` `WRONG` statement (`P4.S7.R10.L1`), `9` `DEVIATION` statements (`P4.S7.R10.L2`--`L8`, `P4.S7.R10`, `P4.S7.R11`), and `1` `EXACT` statement (`P4.S7.R11.L1`). All findings were repaired in place across `P4_S7_c.tex` and `P4_S7_c.evidence.md`:

1. **Conventions opener & global symbol alignment**: Added a concise standing-conventions paragraph at the top of `P4_S7_c.tex` introducing $S_o(G)$, $S_o^{\mathrm{loc}}(G)$, $\varphi_v^0, {\varphi'_v}^0$, $\mathrm{PolData}(B,M)$, $\A_{E,v}^\times$, $\cO_{E,v}^\times$, $\A_{E,\infty}^\times$, $K_v, K_\infty$, $\varpi_w, \varpi_v$, $N(w), N(v)$, $\widehat{L}_Y$, and `P4.S7.R08` notation ($N(H'), \mathrm{Levi}_{H'}, I_0, I_A, I_B, \mathrm{sh}_A, \mathrm{sh}_B$), and adopted `\U(...)` (`macros.tex`) throughout.
2. **`P4.S7.R10.L1` (`WRONG` -> `EXACT`)**: Removed the spurious nonzero constant $C_*$ from `L1(c)` and its proof (matching `Br.rule`, which has no scalar prefactor); eliminated the `q`/`q_\infty, q_f` and C.1 `q, n, n_1, r, t, u` clashes via $\pi_\infty, \pi_f, \pi_{1,\infty}, \pi_{1,f}, \mathsf r_0, \mathsf t, \mathsf u$; corrected the `Br.fac` proportionality direction to $\Lambda_v(\varphi_v)=a_{\varphi,v}\psi_{\varphi,v}$ ($a_{\varphi,v}\in\C$); made the $N_1$ non-vanishing hypothesis explicit in the third bullet; unpacked finite-place equivariance cleanly via $N(H')\cap\U(W)(F_v)$ and $\mathrm{Levi}_{H'}(\mathsf t,h_1)\cap\U(W)(F_v)$; replaced `x` -> `\zeta_0` and tightened the `so_slice` explanation in the proof.
3. **`P4.S7.R10.L2` (`DEVIATION` -> `EXACT`)**: Defined $(Y,Y_1,N,N_1,e_{\mathrm{ev}},\mathrm{sh},\nu_{\mathrm{rep}},\nu_{1,\mathrm{rep}},\rho_N,\varphi_{Y,v}^0,\varphi_{Y_1,v}^0)$ explicitly inside~(B) and~(A) using `I_B, I_A, \mathrm{sh}_B, \mathrm{sh}_A` (removing `u(l)` clash); quantified $X=(\alpha,\beta,S_0,Q)$ ($\nu:=\alpha/\beta$) cleanly before~(i)--(iii); explicitly recorded Lean totality for $z$; replaced `q_w` with `N(w)` in Step~1.
4. **`P4.S7.R10.L3` (`DEVIATION` -> `EXACT`)**: Defined $\Lambda_{v_1}$ via arbitrary normalised local Haar measures $m_{K,v_1}(K_{v_1})=m_{\A_E,v_1}(\cO_{E,v_1}^\times)=1$ matching `FLocB` (noting agreement with `L2`); fixed `m^{-1}y_H = \sigma(\mathsf t)y_H` and inserted the missing $\sigma(s)$ on $\sigma(s)\iota_H(g_1^{-1}z_u)$ in the proof to match `FL.point`.
5. **`P4.S7.R10.L4` (`DEVIATION` -> `EXACT`)**: Unpacked $(Y,Y_1,N,N_1,e_{\mathrm{ev}},\mathrm{sh},\nu_{\mathrm{rep}},\nu_{1,\mathrm{rep}},z)$ and normalised local archimedean measures inside `L4`, matching `BumpA` ($q=q_1=0$) and `BumpB`; fixed `(\iota_H\otimes\iota_{H'})(\mathsf z)` and renamed proof test functions $H, H_k \to F, F_k$ and $b \to h_0$.
6. **`P4.S7.R10.L5` (`DEVIATION` -> `EXACT`)**: Switched general dual-pair data to $(X_0,W_0,M_0)$ of ranks $(\mathsf n,\mathsf d)$ and weight exponent $\mathsf m_W$, unpacked `HasExp` and $g_{\mathrm{fin}}=1$, fixed $C_{\mathrm{cay}}^{\mathsf T}J + J\overline{C_{\mathrm{cay}}}=0$ (`DarbouxExt.lean:46`), and removed C.1-reserved proof symbols.
7. **`P4.S7.R10.L6` (`DEVIATION` -> `EXACT`)**: Weakened hypotheses from `CfgB`/`CfgA` to exact `StepTy` ($\beta$-step / $\alpha$-step) plus adapted $H'$, explicitly unpacked `IsArchimedeanLocalEquivariantMap` (`unip`, `levi`, `cpt`), changed `"four parabolic nilpotent combinations"` to `"three classes of parabolic nilpotent combinations"` (`cen`, `n_1`, `n_2` in `IsPar`), and cleared C.1 proof symbols.
8. **`P4.S7.R10.L7` (`MAJOR` -> `EXACT`)**: Added omitted primary `\Lean` roots (`PositivityTheory.BernsteinRamification.Close.ramifiedMultiplicityOne`, `UnramifiedMultiplicityOneProportional`, `UnramifiedDeterminedBySpherical`, `unramifiedDeterminedBySpherical_holds`, `RamifiedMultiplicityOne`) plus parenthetical note on the geometric filtration route; aligned hypotheses to `StepTy` + adapted $H'$ + `IsFiniteLocalEquivariantMap`; added explicit `c_0=0 \implies \lambda_1=0` clause in~(a); cleaned C.1 symbols and clarified surjectivity in `rank_SB`.
9. **`P4.S7.R10.L8` (`MAJOR` -> `EXACT`)**: Explicitly introduced both evaluation maps $e, e'$ (and $(e_v,e'_v)$) and normalised local measures defining $\Lambda_v$; aligned sign $s$ to `∃ s ∈ \{\pm 1\}` (`s=1`); renamed $\epsilon_v(w)\to\epsilon_v(z_0)$; added totality note for division by $2$; fixed proof measure symbol $m\to\mathsf m_v$, separated phase multiplication by $-l_{\tau_v\circ\sigma}$ from top-right matrix entry shift by $l_{\tau_v}$, and corrected `"translating l_{\tau_v\circ\sigma} by \varpi_v^{-c_v}"` to multiplicative rescaling.
10. **`P4.S7.R10` & `Below` preamble (`MAJOR` -> `EXACT`)**: Completed `Below` with `good base datum B_0`, explicit `h\in\U(W_0)(\A_{F_0})`, and `m_0`; moved `(G,G_1,R,R_1,e,e',K,\mu_K,\mu)` and the vacuity clause inside~(B) and~(A), dropped the extraneous `"and Haar measures"` phrase, replaced `iso_*`/`shift_*`/`u` with `I_0, I_B, I_A, \mathrm{sh}_B, \mathrm{sh}_A`, and noted exactness of truncated integer division.
11. **`P4.S7.R11.L1` (`EXACT`) & `P4.S7.R11` (`DEVIATION` -> `EXACT`)**: Moved `(G,G_1,R,R_1)` and vacuity inside~(B) and~(A), renamed C.1-reserved $k \to \kappa_0$, added totality note for $z_0, z$, fixed `"compact open stabiliser K"` to `"compact stabiliser K"` (`StabEx`), and verified all `98` unique `\LeanRef` and `76` unique `\Lean` identifiers (`0` missing).
