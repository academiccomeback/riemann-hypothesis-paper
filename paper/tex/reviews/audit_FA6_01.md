# Statement audit, batch FA6_01 (30 Nov 2026)

Scope: the 46 labels listed in the batch scope across `sections/P6_S1.tex` (2), `sections/P6_S2.tex` (16), `sections/P6_S3.tex` (5), `sections/P6_S4_a.tex` (20), and `sections/P6_S4_b.tex` (3). Every printed statement was compared against the Lean statement of the first root named on its `\Lean` line (`rhq.py sig/src`) and unfolded through all underlying definitions, structures, and predicates in `lean-archive/lean/src`.

Files changed:
- `sections/P6_S1.tex`: no changes (byte-identical to `build/scratch_audit_FA6_01/orig/P6_S1.tex`).
- `sections/P6_S2.tex`: `res:P6.S2.R06b.L1` (plus `Ledger` remark `res:P6.S2.R06b.L1.ledger`), `res:P6.S2.R06b.L2`, `res:P6.S2.R06b.L3`, `res:P6.S2.R08` (plus `Ledger` remark `res:P6.S2.R08.iii.ledger`).
- `sections/P6_S3.tex`: `res:P6.S3.R01`, `res:P6.S3.R04`.
- `sections/P6_S4_a.tex`: `res:P6.S4.R02.L3`, `res:P6.S4.R02.L5` (plus `Ledger` remark `rem:P6.S4.R02.L5.ledger`), `res:P6.S4.R02`, `res:P6.S4.R04.L2`, `res:P6.S4.R04.L4`, `res:P6.S4.R04.L7`.
- `sections/P6_S4_b.tex`: `res:P6.S4.R05.L1`, `res:P6.S4.R05.L2`, `res:P6.S4.R05.L5`.

Recompilation (`build_section.py`):
- `P6_S2_audit`: OK, 32 pages, 0 undefined control sequences, 0 multiply defined labels (37 undefined cross-section references).
- `P6_S3_audit`: OK, 22 pages, 0 undefined control sequences, 0 multiply defined labels (31 undefined cross-section references).
- `P6_S4_a_audit`: OK, 34 pages, 0 undefined control sequences, 0 multiply defined labels (75 undefined cross-section references).
- `P6_S4_b_audit`: OK, 16 pages, 0 undefined control sequences, 0 multiply defined labels (49 undefined cross-section references).

Counts: **46** audited; **31** `EXACT`; **7** `DEVIATION`; **8** `WRONG`; **0** `NOT CHECKED`; **15** statements corrected; **3** needing proof repair (`res:P6.S2.R06b.L1`, `res:P6.S2.R08`, `res:P6.S4.R02.L5`).

## Table

| id | first Lean root | verdict | what differed | what you changed |
|---|---|---|---|---|
| res:P6.S1.R03.L1 | `GlobalTheory.LocalNormNegOne.exists_eq_neg_one` | EXACT (same; over local ring $(\mathcal V,\mathfrak m)$, `IsUnit (Quotient.mk 𝔪 (g' ω₀))` in `HenselianRing` is equivalent to $g'(\omega_0)\in\mathcal V^\times$) | -- | -- |
| res:P6.S1.R03 | `GlobalTheory.Mem.DiagSp.spacesStd` | EXACT (same, combined with companions `neg_one_norm_from_cmField_finiteAdeles`, `sign_congr`, `exists_spaces`; 1-based shifts verified) | -- | -- |
| res:P6.S2.R01 | `Formalism.BasicNotions.ColumnChain` | EXACT (definition; matches `Kmap`, `K`, `col`, `TupleData`, `twist`, `ownData`, `colTw`) | -- | -- |
| res:P6.S2.R02 | `Formalism.MainNotions.GL3Theta.LiftObj` | EXACT (definition; matches `LiftObj`, `rhoOf`, `rhoOf'`, `CarriesTupleCharacters`, `rhoThreeOf`, `RelDetPinned`, `N1`, `detId`, `ellT`, `mmM`) | -- | -- |
| res:P6.S2.R02.rem | (remark on `R02`; covers `member_chain_has_characters`, `lift_eqC`, `RelDetIdeal.relDet`) | EXACT (same) | -- | -- |
| res:P6.S2.R03 | `Formalism.MainNotions.TaylorLogMetric.IsDiscriminantTwelfthRootOfIdealLattice` | EXACT (correctly proved stronger form in (iv): generalises `GL3Theta.lift_formula` from $\mathcal Q=\mathcal P_\C(N_i)$ to arbitrary $\mathcal Q\subseteq\mathcal P_\C(N_i)$; (a)--(h) and (i)--(iii) match the listed roots) | -- | -- |
| res:P6.S2.R04 | `GlobalTheory.KerWt.jet_in_vv_of_weight` | EXACT (same, combined with `VV_le_WtPol`, `weight_in_vv`, `vv_in_weight`, `jet_weight`, `map_jetMap`, `jetMap_shift`, `jetMap_scal`; $1\le N\le N'$ explicitly avoids the $N=0$ `detShift = 0` convention per C.1(6)) | -- | -- |
| res:P6.S2.R05 | `GlobalTheory.T.trueWeight_consecutive_steps_partition` | EXACT (same; 1-based conversion of `nuRow_head`, `nuRow_block`, `nuRow_int`, `nuRow_anti`, `nuRow_last_pos`, `NuTIs` verified) | -- | -- |
| res:P6.S2.R06 | `GlobalTheory.T.pair_kernel_maps_step_weight_values` | EXACT (same, combined with `KerJ.Kmap_isVal` and `TiedOnModels`) | -- | -- |
| res:P6.S2.R06a | `ReciprocityTheory.ChartRestriction.L1.cm1` | EXACT (same; `d % 4 = 3` on `d : ℕ` forces $D_0>0$) | -- | -- |
| res:P6.S2.R06b.L1 | `GlobalTheory.OddTheta.sgStar_laws` | DEVIATION | omitted the 4th and 5th conjuncts of `sgStar_laws`: the addition formula for $\sigma^\ast_\Lambda$ and the homogeneity $\sigma^\ast_{c\Lambda}(cz)=c\,\sigma^\ast_\Lambda(z)$ ($c\in\C^\times$) | added both clauses to the statement (using $z_1,z_2\notin\Lambda$ and citing `res:P5.S1.R06` for $\wp_\Lambda$); added `Ledger` remark `res:P6.S2.R06b.L1.ledger`; reported in `needs_proof_repair` |
| res:P6.S2.R06b.L2 | `GlobalTheory.ThetaConj.latticeTranslationOperator_add_exists_const` | WRONG | $\theta_{\Lambda,\tau}=U_\tau\sigma^\ast_\Lambda/(U_\tau\sigma^\ast_\Lambda)(0)$ is defined in the preamble only for $\tau\notin\Lambda$ (Lean `GL3Theta.th0` uses $x/0=0$ at $\tau\in\Lambda$, fault (a)), yet (i) wrote $\theta_{\Lambda,\tau+\omega}=\theta_{\Lambda,\tau}$ after quantifying $\tau\in\C$, and (ii) wrote $\theta_{\bar\Lambda,\bar\tau}(z)=\overline{\theta_{\Lambda,\tau}(\bar z)}$ and $\operatorname{coef}_l(\theta_{\bar\Lambda,\bar\tau})=\overline{\operatorname{coef}_l(\theta_{\Lambda,\tau})}$ without $\tau\notin\Lambda$ | added `$\tau\notin\Lambda$` in (i) and `for $\tau\notin\Lambda$ and $l\in\N$,` in (ii) (printed proof already assumes $\tau\notin\Lambda$) |
| res:P6.S2.R06b.L3 | `GlobalTheory.T.admJ_and_torsion_data_algebraic` | DEVIATION | omitted the first conjunct `GL3Theta.admJ D` (`IsIntegral ℤ (1728 * g2 Λ ^ 3)`) of `admJ_and_torsion_data_algebraic` (`admG1 D` is unconditional via `induced_type`) | added `$1728\,g_2(\Lambda)^3$ is an algebraic integer` to (i) (already proved in line 290 via $\mathscr J(\Lambda)$ and $\Delta(\Lambda)=1$) |
| res:P6.S2.R06b | `GlobalTheory.T.forall_use1` | EXACT (same; `admG1 D` is unconditional, and every admissible two-torsion point $\tau'_0$ of $\Lambda^\varsigma$ satisfies $\tau'_0\notin\Lambda^\varsigma$ for all $\varsigma$) | -- | -- |
| res:P6.S2.R07.L1 | `GlobalTheory.KerJ.applyAt0_polD_eigen` | EXACT (correctly proved stronger form: requires holomorphy of $G$ and $G(\gamma z)=\varkappa_GG(z)$ only near $0$, combined with `applyAt0_comp`) | -- | -- |
| res:P6.S2.R07 | `GlobalTheory.T.kernelClassSums_carry_chainComplexForms` | EXACT (same, unbundled from Part-VII kernel records per C.1(5)/`rem:P6.S2.R07.ledger`: (i) = `pair_kernel_term_target_stabiliser_law`, (ii) = `kernelOperator_maps_stabiliserEquivariant_forms`, (iii) = `memberForms_stable_of_reference_tuple`) | -- | -- |
| res:P6.S2.R08.L1 | `Formalism.L2.Ker.jet_local_rationality` | EXACT (correctly proved stronger form: drops `[Infinite K]`) | -- | -- |
| res:P6.S2.R08 | `GlobalTheory.PdvKm.kmapRat_kerEntC'` | WRONG | (ii) left $\U_{J_0}$ undefined as an $F$-group and wrote $\U_{J_0}(E)$ instead of $\U_{J_0}(F)$ alongside $\U_{J_0}(\mathbb A_f)$ (`DataLevel.UPts` vs `UJ`); (iii) omitted that $U^{\mathrm T_{\mathfrak c,\delta}}_{\tau''}\mathscr B^\chi_{N,N',L,L'}$ is entire (`Differentiable ℂ` in `Ker.TransAlg` / `ta_thMoved`), leaving Taylor coefficients at $0$ ill-defined under the section convention (fault (a)) | defined $\U_{J_0}(R)=\{g\in\GL_k(E\otimes_FR):\bar g^{\mathsf T}J_0g=J_0\}$ and replaced $\U_{J_0}(E)$ by $\U_{J_0}(F)$ in (ii) (and line 483); added entireness in (iii); added `Ledger` remark `res:P6.S2.R08.iii.ledger`; reported in `needs_proof_repair` |
| res:P6.S3.R01 | `GlobalTheory.ChainOnto.PiLocalization₂` | WRONG | in (3), $\chi_L(g)$ wrote $\prod_{c\le j_L}c_{c,P}(\det_c\mathrm{red}_Pg)$; since $0\in\N$ and block $0$ is the upper left $r\times r$ block, $\prod_{c\le j_L}$ wrongly included block $0$, whereas `Formalism.L2.DIV.levFn` multiplies over `c + 1` for `c ∈ range j_L`, i.e. $1\le i\le j_L$; moreover $c_{c,P}$ reused $c$ both as the character family name $(c_{i,P})$ and as the block index in (3) and (10) (fault (d)) | changed $\prod_{c\le j_L}c_{c,P}(\det_c\mathrm{red}_Pg)$ to $\prod_{i=1}^{j_L}c_{i,P}(\det_i\mathrm{red}_Pg)$ (and $\det_c\to\det_i$) in (3), and $\prod_{c=1}^jc_{c,P}(\det_cg_P)$ to $\prod_{i=1}^jc_{i,P}(\det_ig_P)$ in (10) |
| res:P6.S3.R03 | `GlobalTheory.T.archimedeanThetaCorrespondence_towers_real_data` | EXACT (same; matches `ChainLower`, `PairLower`, `NodeGap`, `ChainTop`, `PairTop`, `ItLaw`, `IoLaw`, and $\Delta_j$) | -- | -- |
| res:P6.S3.R03a | `GlobalTheory.HeckeRatio.heckeRatioPos` | EXACT (correctly proved stronger form in (i): proves $\mathcal Z(p)>0$ for all integers $p\ge1$ and arbitrary finite $S'$; (ii) = `LFull`, (iii) = `LPos`) | -- | -- |
| res:P6.S3.R04 | `GlobalTheory.T.chainThetaLiftUpLowerBlockParameter_proof` | DEVIATION | quantified `Let $\mathfrak c,\mathfrak w$ be admissible` upfront even for the untwisted branch `(or for \mathfrak c)` (`ChainOnto.UpPar`), which forces $\chi_H=1$ and $H=\{h:h_P=1\ (P\in P_g')\}$ on $\mathfrak c$ via `R01(2)`, whereas `UpPar` holds for arbitrary admissible $\mathfrak c$ | changed quantifier to `Let $\mathfrak c$ be admissible, $0\le j<m$, $\mathfrak s,\mathfrak s'$ stages of levels $j,j+1$ for $(\mathfrak c,\mathfrak w)$ with $\mathfrak w$ an admissible twist \textup{(}or for $\mathfrak c$\textup{)},` |
| res:P6.S3.R05 | `GlobalTheory.T.twistedChain_thetaLiftUpSpan` | EXACT (same, combined with `UpAdjQ`, `UpVal`, `LevelLawQ`, `IsAdjVec`) | -- | -- |
| res:P6.S4.R02.L1 | `GlobalTheory.T.surjective_of_adjoint_separates_labelled_parts` | EXACT (same) | -- | -- |
| res:P6.S4.R02.L2 | `GlobalTheory.T.twist_even_surjective_of_representatives` | EXACT (same; all 11 classical hypotheses and all clauses of `OntoAll`, `Com.Is`, `PiLocalization₂.Is`, `Step.Is`, `Reach` match) | -- | -- |
| res:P6.S4.R02.L3 | `GlobalTheory.T.testGridCommonData_properties_hold` | WRONG | invoked `(Gap)` (`P6_S4_a.tex:24`), which wrote $1\le l+1<m$ for the 1-based vector $\mathbf b(\tau)=(b_1(\tau),\dots,b_m(\tau))$ of `res:P3.S4.R01`, referencing undefined $b_0(\tau)$ at $l=0$ and omitting $b_m(\tau)-b_{m-1}(\tau)>2N_{\mathsf P}^3$ at $l=m-1$ (`CuspAlongSmoothLifts.Sizes` has 0-based `j + 1 < m`, i.e. $1\le l<m$) | specified `(Gap) read with $1\le l<m$ (so $b_{l+1}(\tau)-b_l(\tau)>2N_{\mathsf P}^3$ for every $\tau$ and $1\le l<m$)` in the statement (proof does not use `(Gap)`) |
| res:P6.S4.R02.L4 | `GlobalTheory.T.testGridStageLatticesProperties_proof` | EXACT (correctly proved stronger form: conjunction of `StageOK` and `ReLatLaw`) | -- | -- |
| res:P6.S4.R02.L5 | `GlobalTheory.T.core_chain_composites_exist_lift_combinations` | WRONG | same `(Gap)` index-range error ($1\le l+1<m$ instead of $1\le l<m$, referencing undefined $b_0(\tau)$ and dropping $b_m(\tau)-b_{m-1}(\tau)>2N_{\mathsf P}^3$, which step $\iota=0$ needs) | specified `(Gap) read with $1\le l<m$` in the statement; added `Ledger` remark `rem:P6.S4.R02.L5.ledger` noting that out-of-scope `res:P6.S4.R02.L7` cited in step (C2) must likewise be read with $1\le l<m$; reported in `needs_proof_repair` |
| res:P6.S4.R02.L6 | `GlobalTheory.T.definiteTopSpace_columnValues` | EXACT (same; matches `TopCols` and `FunObj.pairVec`) | -- | -- |
| res:P6.S4.R02 | `GlobalTheory.T.twist_core_surjective` | WRONG | same `(Gap)` index-range error ($1\le l+1<m$ instead of $1\le l<m$); note that dropping the 52 unprojected fields of `FunPr.ThetaLocalInputs` and keeping only `DiscreteSeriesUpqExists` (`res:A.6.1`) via `coreModels_of_upq` is a proved strengthening matching `blueprint.md` deliberate difference (3) | specified `(Gap) \textup{(}read with $1\le l<m$\textup{)}` in the statement (its proof cites `L2`--`L6`, not `L7`, so is valid once `L3` and `L5` are corrected) |
| res:P6.S4.R02a.L1 | `GlobalTheory.T.exists_siegelFamily_cyclotomicAway_odd_level` | EXACT (same; over $\mathcal R_{n_0}=\Z[\zeta_{n_0},n_0^{-1}]$, `(s' x).asIdeal = ⊥` is equivalent to $\operatorname{char}\kappa(x)=0$) | -- | -- |
| res:P6.S4.R02a.L2 | `GlobalTheory.T.minimalSiegelCompactification_exists` | EXACT (same; matches `MinSt5`, `MinAt5`, `IsThetaCompact`, `IsE8`, `ThetaInt`) | -- | -- |
| res:P6.S4.R02a.L3 | `GlobalTheory.T.normalisedBlowup_ampleDivisor_compactification` | EXACT (same; matches `PoinSt`, `IsPolFan`, `ValOn`, `IsNormBl`, `Trait`; `IsPolFanOn.integral` and `pos` give $\mathsf d\varphi(\beta)\in\N$ on positive semi-definite monodromy forms $\beta$) | -- | -- |
| res:P6.S4.R02a | `GlobalTheory.T.exists_siegelFamily_cyclotomicAway_odd_level` | EXACT (correctly proved stronger form: conjunction of `L1`, `L2`, and `L3`) | -- | -- |
| res:P6.S4.R03.L1 | `GlobalTheory.AdSpan.mem_range_of_value` | EXACT (same) | -- | -- |
| res:P6.S4.R03.L2 | `GlobalTheory.AdSpan.eq_zero_of_value` | EXACT (same) | -- | -- |
| res:P6.S4.R03.L4 | `GlobalTheory.T.thetaSeries_eq_thetaLift_definiteGroup_form` | EXACT (same; unfullness of `RealDat`/`IsModels`/`IsThP` in Part VI is documented in `rem:P6.S4.R03.ledger`(ii)) | -- | -- |
| res:P6.S4.R03.L5 | `GlobalTheory.AdSpan.value_mem_span` | EXACT (same; `SizeOK` matches $8fr+4\le r+t$) | -- | -- |
| res:P6.S4.R04.L1 | `GlobalTheory.T.exists_sum_hyperbolicPlanes_orthogonal_wittDecomposition` | EXACT (same) | -- | -- |
| res:P6.S4.R04.L2 | `GlobalTheory.T.exists_vacuumVector_principalCongruenceSupport` | DEVIATION | wrote $\U(\mathsf A)_Z$ before its definition in `res:P6.S4.R04.L7` (only $\U(\mathsf A)_S$ for $S$ a set of places of $F$ had been defined), and bound the reserved global letter $f$ ($=[F:\Q]$, C.1(1)) for a theta function in the second sentence (`definite_real_group_fixes_split_space_weil_vacuum`, fault (d)) | wrote `$g\in\U(\mathsf A)_Z:=\U(\mathsf A)_{Z_F}$ \textup{(}for $L_{\mathsf A}$\textup{)}` and renamed bound theta function $f$ to $\varphi$ in the statement |
| res:P6.S4.R04.L3 | `GlobalTheory.T.boxProducts_orthogonalSum_target_cartan_fock` | EXACT (correctly proved stronger form: conjunction with `weilCoefficient_externalProduct_eq_mul_orthogonalSum`) | -- | -- |
| res:P6.S4.R04.L4 | `GlobalTheory.T.doubling_integrals_vanish_of_all_lifts_vanish` | DEVIATION | used $F$ with two meanings inside one sentence (`Let $F$ be continuous on $\U(\mathsf A)(\A_F)$ and left $\U(\mathsf A)(F)$-invariant`, fault (d)), and left $W$ implicitly restricted by the paragraph assumptions $\rk W\ge1$ and admissible signature | quantified `$W$ a hermitian space,` explicitly and renamed the function $F$ to $F_0$ in `res:P6.S4.R04.L4` and its proof |
| res:P6.S4.R04.L7 | `GlobalTheory.T.levelPlaces_integral_nonzero_constant` | DEVIATION | used $F$ with two meanings inside one statement (both the automorphic form $F$ and the subfield $F=E^+$ in $Z_F$, fault (d)), and left $W$ implicitly restricted by $\rk W\ge1$ and admissible signature | quantified `$\mathsf B=W\oplus H$ an orthogonal decomposition of hermitian spaces,` explicitly and renamed the automorphic form $F$ to $F_0$ in `res:P6.S4.R04.L7` and its proof |
| res:P6.S4.R05.L1 | `GlobalTheory.T.doublingEulerProductFarRight_of_rapidDecay_unramified` | WRONG | misattributed "doubling pair" to `res:P4.S4.R04`, wrote `of any signatures` (dropping `HSpace.SigOK A'`), and wrote `with Cartan frames` instead of a Cartan frame $c_{A'}$ on $A'$, Cartan involutions $s_{A'},s_{B'}$ with $c_{A'}s_{A'}=J_{p,q}c_{A'}$, and majorant $\alpha$ with $\alpha_\tau^\ast(\mathrm{Gram}_\tau s_{A',\tau})\alpha_\tau=1$ (`Core.Rk.IP.Pair` / `HidaSetting`) | cited the paragraph *Hypotheses* before `res:P6.S4.R04.L1` and stated the exact conditions of `Core.Rk.IP.Pair` on $(A',B')$ |
| res:P6.S4.R05.L2 | `GlobalTheory.LiftPoleObj.simplePole_of_hecke` | DEVIATION | omitted the hypothesis `HeckeLPartialContinuation` (`res:A.4.6`) of `simplePole_of_hecke`, and reused the fixed global rank letters $r,t$ alongside `\mathrm{str}_w(z_w)` from `(2)` (which had been defined with the point's rank $t$, fault (d)) | added `Assume the continuation of partial Hecke $L$-functions \textup{(\cref{res:A.4.6})}.`, replaced $r,t$ by $\mathsf r,\mathsf t$ in `res:P6.S4.R05.L2` and its proof, and wrote out $\{z_w(\mathrm Nw)^{(\mathsf t-1)/2-l}:0\le l<\mathsf t\}$ explicitly |
| res:P6.S4.R05.L5 | `GlobalTheory.T.thetaLift_generation_at_realPlaces` | WRONG | assumed standing condition `(G)`, whose clause `(G7)` refers to "the Harish-Chandra parameter $(\lambda_0(\tau),\dots,\lambda_{r-1}(\tau))$ of $\mathsf P$", an object nowhere defined in `P6_S4_b.tex` or `res:P3.S4.R01` (Lean `Formalism.L2.NTheta.lamAt (D.hc τ)` is $(v_1(\tau),\dots,v_{k-1}(\tau),-b_1(\tau),\dots,-b_m(\tau))$, and `(G7)` also bound reserved letter $n$); also omitted `HoweUnram` (`res:P4.S5.R01`~(b)) for companion root `thetaLift_generation_finitePlaces` in (ii) | specified $(\lambda_0(\tau),\dots,\lambda_{r-1}(\tau))=(v_1(\tau),\dots,v_{k-1}(\tau),-b_1(\tau),\dots,-b_m(\tau))$ from `res:P3.S4.R01` (with index $0\le\iota\le r-2$) for `(G7)` and stated `assume Howe's lemma (\cref{res:P4.S5.R01}~(b)) for (ii)` |

---

## Details for DEVIATION and WRONG results

### 1. `res:P6.S2.R06b.L1` (`sections/P6_S2.tex`) — DEVIATION (needs proof repair)

First Lean root (`Development/AbelianVarietyTheory/Proofs/ComplexMultiplication/OddThetaFunctionExistenceUniqueness.lean:115-124`):
```lean
theorem sgStar_laws {L : AddSubgroup ℂ} (hL : IsLat L) :
    (Differentiable ℂ (sgStar L) ∧ deriv (sgStar L) 0 = 1 ∧ (∀ z, sgStar L (-z) = -sgStar L z) ∧
      ∀ w ∈ L, U1 L w (sgStar L) = sg L w • sgStar L) ∧
    (∀ z, sgStar L z = 0 ↔ z ∈ L) ∧
    (∀ f : ℂ → ℂ, Differentiable ℂ f → (∀ w ∈ L, U1 L w f = sg L w • f) → f = deriv f 0 • sgStar L) ∧
    (∀ u ∉ L, ∀ v ∉ L,
      (wpF L u - wpF L v) * sgStar L u ^ 2 * sgStar L v ^ 2 = -sgStar L (u + v) * sgStar L (u - v)) ∧
    ∀ c : ℂ, c ≠ 0 → ∀ z, sgStar (scaleLat c L) (c * z) = c * sgStar L z
```
The printed statement of `res:P6.S2.R06b.L1` included only the first three conjuncts of `sgStar_laws` and relegated the addition formula and the scaling homogeneity to a parenthetical remark at the end of the proof. Both missing clauses were added to the statement (using $z_1,z_2\notin\Lambda$ to avoid the reserved letter $u$, and citing `res:P5.S1.R06` for $\wp_\Lambda$). Because the printed proof defers the addition formula to `res:P6.S2.R06b.L4`~(ii) and does not prove the homogeneity, a `Ledger` remark (`res:P6.S2.R06b.L1.ledger`) was placed directly after the proof and the unit is reported under `needs_proof_repair`.

---

### 2. `res:P6.S2.R06b.L2` (`sections/P6_S2.tex`) — WRONG

Lean (`Formalism/MainNotions/GL3Theta.lean:806-807` and `Development/AbelianVarietyTheory/Proofs/ComplexMultiplication/CmThetaTaylorCoeffAlgebraicAndConjugate.lean:77-80, 148-158`):
```lean
noncomputable def th0 (L : AddSubgroup ℂ) (τ : ℂ) : ℂ → ℂ :=
  fun z => U1 L τ (sgStar L) z / U1 L τ (sgStar L) 0

theorem evenTheta_add_lattice_mem {L : AddSubgroup ℂ} (hL : IsLat L) {τ ω : ℂ} (hτ : τ ∉ L) (hω : ω ∈ L) :
    th0 L (τ + ω) = th0 L τ

theorem evenTheta_conjugateLattice {L : AddSubgroup ℂ} (hL : IsLat L) (τ z : ℂ) :
    th0 (lamConj L) (conj τ) z = conj (th0 L τ (conj z))
```
In Lean, `th0 L τ` is total on all `τ : ℂ` via `x / 0 = 0`, so `evenTheta_conjugateLattice` needs no `τ ∉ L` hypothesis (while `evenTheta_add_lattice_mem` explicitly assumes `hτ : τ ∉ L`). In `P6_S2.tex:264`, however, $\theta_{\Lambda,\tau}=U_\tau\sigma^\ast_\Lambda/(U_\tau\sigma^\ast_\Lambda)(0)$ was defined **only for $\tau\notin\Lambda$** (at $\tau\in\Lambda$, $(U_\tau\sigma^\ast_\Lambda)(0)=\sigma^\ast_\Lambda(\tau)e^{-\pi\abs{\tau}^2/(2A)}=0$). Part~(i) then quantified $\tau,\omega\in\C$ and wrote `and $\theta_{\Lambda,\tau+\omega}=\theta_{\Lambda,\tau}$ for $\omega\in\Lambda$` without $\tau\notin\Lambda$, and part~(ii) wrote $\theta_{\bar\Lambda,\bar\tau}(z)=\overline{\theta_{\Lambda,\tau}(\bar z)}$ and $\operatorname{coef}_l(\theta_{\bar\Lambda,\bar\tau})=\overline{\operatorname{coef}_l(\theta_{\Lambda,\tau})}$ without quantifying $\tau$ or restricting to $\tau\notin\Lambda$, leaving $\theta_{\Lambda,\tau}$ ill-defined at $\tau\in\Lambda$ (fault (a)). Added `for $\tau\notin\Lambda$` in both (i) and (ii). The printed proof is already valid for $\tau\notin\Lambda$.

---

### 3. `res:P6.S2.R06b.L3` (`sections/P6_S2.tex`) — DEVIATION

First Lean root (`Development/AbelianVarietyTheory/Proofs/ComplexMultiplication/IntegralJAndAlgebraicDataStatement.lean:8-10` and `Formalism/MainNotions/GL3Theta.lean:824-827`):
```lean
theorem _root_.GlobalTheory.T.admJ_and_torsion_data_algebraic :
    ∀ D : D7, admG1 D → admJ D ∧ admCurve D ∧ admTor D

def admJ (D : D7) : Prop :=
  ∀ cc δ, IsCurveIdeal D.host cc → IsDiscriminantTwelfthRootOfIdealLattice D.host cc δ →
    IsIntegral ℤ (1728 * g2 (lamOf D cc δ) ^ 3)
```
Here `admG1 D` holds unconditionally (`GlobalTheory.InducedType.induced_type`). Part~(i) of `res:P6.S2.R06b.L3` stated `admCurve D` and `admTor D` (`g_2(\Lambda),g_3(\Lambda)\in\Qbar` and $\wp_\Lambda(\tau),\wp'_\Lambda(\tau)\in\Qbar$) together with `lattice_of_curve`, but omitted the first conjunct `admJ D` (`$1728\,g_2(\Lambda)^3$ is an algebraic integer`), mentioning it only after the proof. Added `$1728\,g_2(\Lambda)^3$ is an algebraic integer` to part~(i); the printed proof of (i) already proves that $\mathscr J(\Lambda)$ is an algebraic integer and $\Delta(\Lambda)=1$, $g_2(\Lambda)^3=\mathscr J(\Lambda)/1728$, so no proof repair is needed.

---

### 4. `res:P6.S2.R08` (`sections/P6_S2.tex`) — WRONG (needs proof repair)

Lean (`Formalism/LocalRingCardinality/DataLevel.lean:146-148, 172-174`, `Formalism/LocalToGlobal/InertKernelTheory/FirstKernelLawReading.lean:382-385`, `Development/AbelianVarietyTheory/Proofs/ThetaKernel/VacuumEntireAndNormalizedJetsAlgebraic.lean:262-265`):
```lean
abbrev UPts (E F : Type) [Field E] [Field F] [Algebra F E] (bar : E →+* E) (k : ℕ)
    (J : Matrix (Fin k) (Fin k) E) (R : Type) [CommRing R] [Algebra F R] : Subgroup (GL (Fin k) (E ⊗[F] R)) := ...

abbrev UJ (bar : E →+* E) {k : ℕ} (J : Matrix (Fin k) (Fin k) E) : Subgroup (GL (Fin k) E) := ...

def TransAlg (D : D7) : Prop :=
  ∀ cc δ, IsCurveIdeal D.host cc → IsDiscriminantTwelfthRootOfIdealLattice D.host cc δ →
    ∀ (B : Base D cc δ) χ, IsChi D χ → ∀ N N' L L', admitted D N N' L L' →
      ∀ τ, (∃ a : ℕ, 0 < a ∧ (a : ℤ) • τ ∈ La (tor0 D cc δ) D.host.AA0 L L') →
        Differentiable ℂ (U (tor0 D cc δ) τ (B.thMoved χ L L')) ∧
          ∀ m, taylor (U (tor0 D cc δ) τ (B.thMoved χ L L')) m ∈ algebraicClosure ℚ
```
Two issues made `res:P6.S2.R08` `WRONG`:
1. In (ii), $\U_{J_0}$ was not defined as an algebraic group over $F=\Ep$ and was evaluated inconsistently at the $F$-algebra $\mathbb A_f$ ($\U_{J_0}(\mathbb A_f)$, Lean `UPts ... (AF F)`) and at $E$ ($\U_{J_0}(E)$ instead of $\U_{J_0}(F)$, Lean `UJ bar J0`). Defined $\U_{J_0}(R)=\{g\in\GL_k(E\otimes_FR):\bar g^{\mathsf T}J_0g=J_0\}$ for a commutative $F$-algebra $R$ and replaced $\U_{J_0}(E)$ by $\U_{J_0}(F)$ in (ii) (and consistently on line 483 of its proof).
2. In (iii), `TransAlg` proves both `Differentiable ℂ` (entireness) and algebraicity of all Taylor coefficients at $0$ of $U^{\mathrm T_{\mathfrak c,\delta}}_{\tau''}\mathscr B^\chi_{N,N',L,L'}$. The printed statement omitted entireness; because the section convention (`P6_S2.tex:9`) defines Taylor coefficients only for functions holomorphic near $0$, and `res:P6.S2.R03.rem` defines $\theta_B$ via a choice operator without establishing ($\Theta1$)--($\Theta2$) there, "all Taylor coefficients at $0$ of $U^{\mathrm T_{\mathfrak c,\delta}}_{\tau''}\mathscr B^\chi_{N,N',L,L'}$" was ill-defined as stated (fault (a)). Added that $U^{\mathrm T_{\mathfrak c,\delta}}_{\tau''}\mathscr B^\chi_{N,N',L,L'}$ is entire, added `Ledger` remark `res:P6.S2.R08.iii.ledger`, and reported `res:P6.S2.R08` in `needs_proof_repair`.

---

### 5. `res:P6.S3.R01` (`sections/P6_S3.tex`) — WRONG

Lean (`Formalism/LocalToGlobal/Divisor/DefGroup.lean:699-704`):
```lean
def levFn {E : Type} [Field E] [NumberField E] {C : Type} [CommGroupWithZero C]
    {n : ℕ} (β : GL (Fin n) (EAf E)) (D : LevDat E C n) (g : GL (Fin n) (EAf E)) : C :=
  D.P.χ (fun PP => ulBlk D.r (redFn β PP.1 g)) *
    (∏ PP ∈ D.Pg, ∏ c ∈ Finset.range D.s, D.cg (c + 1) PP (dBlk (blkOf D.r D.t) (c + 1) (redFn β PP g))) *
    ∏ PP ∈ D.Q, D.cQ PP (dBlk (blkOne D.r) 1 (redFn β PP g))
```
In `res:P6.S3.R01`~(3), `blkOf r t` (`\mathrm{bl}_{r,t}`) assigns block $0$ to indices $l<r$ (the upper left $r\times r$ block) and blocks $1,2,\dots$ to the $t\times t$ blocks for $l\ge r$. Because $\N$ contains $0$, the printed product $\prod_{c\le j_L}c_{c,P}(\det_c\mathrm{red}_Pg)$ in (3) included $c=0$ (even at $j_L=0$), contradicting `Finset.range D.s` with `c + 1` in `levFn` (which multiplies over $1,\dots,j_L$, matching `(10)`). In addition, $c_{c,P}$ reused the letter $c$ both as the name of the character family $(c_{i,P})$ of $L$ and as the bound block index in (3) and (10) (fault (d)). Changed the block index to $i$ and the range in (3) to $\prod_{i=1}^{j_L}c_{i,P}(\det_i\mathrm{red}_Pg)$ (with $\det_i$, and $\prod_{i=1}^jc_{i,P}(\det_ig_P)$ in (10)).

---

### 6. `res:P6.S3.R04` (`sections/P6_S3.tex`) — DEVIATION

Lean (`Development/AbelianVarietyTheory/Definitions/LatticeFrames/ChainParSucc.lean:191-193` and `Development/AbelianVarietyTheory/Definitions/LatticeFrames/IsLevMeas.lean:146-148`):
```lean
def UpPar (D : D7) : Prop :=
  ForStep D fun c j s s' p => ∀ (u : s.CC c) (v : s.KF) (P : PolF D s'.Y.rank s.Y.rank) B,
    IsPar u B → p.up P (PiLocalization₂.val u v) ≠ 0 →
      ParFun c s' (p.up P (PiLocalization₂.val u v)) (stepPar (c.chS (j + 1)) (c.chT (j + 1)) D.R.t B)

def UpParQ (D : D7) : Prop :=
  ForStepQ D fun c w j s s' p => ∀ (u : s.CC (flat c w)) (v : s.KF) (P : PolF D s'.Y.rank s.Y.rank),
    (∀ w', IsQ c w j s (PiLocalization₂.val u w')) → IsQ c w (j + 1) s' (p.up P (PiLocalization₂.val u v))
```
Line 194 wrote `Let $\mathfrak c,\mathfrak w$ be admissible, $0\le j<m$, $\mathfrak s,\mathfrak s'$ stages of levels $j,j+1$ for $(\mathfrak c,\mathfrak w)$ \textup{(}or for $\mathfrak c$\textup{)}`. By `res:P6.S3.R01`~(2), the existence of an admissible twist $\mathfrak w$ for $\mathfrak c$ forces $\chi_H=1$ and $H=\{h:h_P=1\ (P\in P_g')\}$ in $\mathfrak c$, whereas the untwisted branch `UpPar` (`or for \mathfrak c`) holds for any admissible $\mathfrak c$ with no twist $\mathfrak w$. Reworded the quantifier to `Let $\mathfrak c$ be admissible, $0\le j<m$, $\mathfrak s,\mathfrak s'$ stages of levels $j,j+1$ for $(\mathfrak c,\mathfrak w)$ with $\mathfrak w$ an admissible twist \textup{(}or for $\mathfrak c$\textup{)},`.

---

### 7. `res:P6.S4.R02.L3`, `res:P6.S4.R02.L5`, and `res:P6.S4.R02` (`sections/P6_S4_a.tex`) — WRONG (`L5` needs proof repair)

Lean (`Development/AbelianVarietyTheory/BlockTheory/TwistedDiscreteSeries/CuspAlongSmoothRows.lean:21-24` and `Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/OffQOfSizeRows.lean:92-94`):
```lean
def Sizes : Prop :=
  1800 < D.R.r ∧ ∀ (τ : D.what₂.Tau) (j : ℕ) (hj : j + 1 < D.R.m),
    2 * (bigN D : ℚ) ^ 3 < (D.hc τ).b ⟨j + 1, hj⟩ - (D.hc τ).b ⟨j, by omega⟩

def Gap (Q : GP) : Prop :=
  ∀ (D : D7), OffQ D → GlobalTheory.IndefiniteRowSideFullHecke.CuspAlongSmoothLifts.Sizes D →
    ∀ (T : Type) (L : LevCh D T) (μ0 : T), L.Is μ0 → ∀ (sc : Consts), sc.cGap = 1 →
      ∀ (G : GridData L sc) (W : G.Weil) (M : Vol G), M.IsRow → Q W M
```
In `res:P3.S4.R01` (`P3_S4_a.tex:16`), $\mathbf b(\tau)=(b_1(\tau),\dots,b_m(\tau))\in\Z^m$ is **1-based** (shifted from Lean's 0-based `Fin D.R.m → ℤ`). Thus Lean's `0 ≤ j` with `j + 1 < m` translates to **$1\le l<m$** (i.e. $b_2-b_1,\dots,b_m-b_{m-1}$). Instead, the section's shared item `(Gap)` (`P6_S4_a.tex:24`, outside the individual result environments) printed `$1\le l+1<m$`: since $0\in\N$, $l=0$ satisfies $1\le l+1<m$ and references the **undefined** entry $b_0(\tau)$, while $l=m-1$ ($l+1=m$) is **dropped**, omitting $b_m(\tau)-b_{m-1}(\tau)>2N_{\mathsf P}^3$ (which step $\iota=0$ at block $m-\iota=m$ requires!).

Without touching text outside the audited result environments, `(Gap)` was qualified inside the statements of `res:P6.S4.R02.L3`, `res:P6.S4.R02.L5`, and `res:P6.S4.R02` as `(Gap) read with $1\le l<m$`. The proof of `L3` does not use `(Gap)`, and the proof of `R02` cites only `L2`--`L6` (not out-of-scope `L7`); the proof of `L5` cites `res:P6.S4.R02.L7` in step (C2), so `Ledger` remark `rem:P6.S4.R02.L5.ledger` was added directly after `L5`'s proof and `res:P6.S4.R02.L5` is reported under `needs_proof_repair`.

---

### 8. `res:P6.S4.R04.L2` (`sections/P6_S4_a.tex`) — DEVIATION

Lean (`Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ExistsVacuumVectorPrincipalCongruenceSupportStatement.lean:19-21` and `DefiniteRealGroupFixesSplitSpaceWeilVacuumStatement.lean:19-21`):
```lean
theorem _root_.GlobalTheory.T.exists_vacuumVector_principalCongruenceSupport :
  ... → ∀ ν 𝓕, IsCovolOne (ratL H A) ν 𝓕 → ∀ g ∈ openOff A (frameLat A) (under Z), g ∉ prinInf A β Z → wcoef om ν 𝓕 f f g = 0

theorem _root_.GlobalTheory.T.definite_real_group_fixes_split_space_weil_vacuum :
  ... → ∀ f, IsThetaFunO ψ A H f → (∀ τ, IsFockVacAt (heisO ψ A H) θ τ (cplxO 1 (sH τ)) f) → ∀ b ∈ GinfC A, om (b, 1) f = f
```
Two deviations were present in `res:P6.S4.R04.L2`: (1) it wrote $g\in\U(\mathsf A)_Z$ for a set $Z$ of places of $E$, whereas up to that point (`P6_S4_a.tex:328`) only $\U(\mathsf A)_S$ for a set $S$ of places of $F$ had been defined, and $\U(\mathsf A)_Z:=\U(\mathsf A)_{Z_F}$ (for $L_{\mathsf A}$) was defined only 78 lines later in `res:P6.S4.R04.L7`; (2) the second sentence bound the reserved global letter $f$ ($=[F:\Q]$, C.1(1)) for a theta function (fault (d)). Defined $\U(\mathsf A)_Z:=\U(\mathsf A)_{Z_F}$ (for $L_{\mathsf A}$) inline and renamed the bound theta function in the statement from $f$ to $\varphi$.

---

### 9. `res:P6.S4.R04.L4` and `res:P6.S4.R04.L7` (`sections/P6_S4_a.tex`) — DEVIATION

Lean (`Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/DoublingIntegralsVanishOfAllLiftsVanishStatement.lean:19-21` and `LevelPlacesIntegralNonzeroConstantStatement.lean:19-21`):
```lean
theorem _root_.GlobalTheory.T.doubling_integrals_vanish_of_all_lifts_vanish :
  ∀ (D : D7) (ψ : AddChar (AF D.host.F) ℂ) (A W : HSp D) (χA χW : (AE D)ˣ →* Circle)
    (om : WRep A W) (omh : WRep (dblSp A) W),
    HSpace.SigOK A → HSpace.IsPosDef A → IsWeilDatumO ψ A W χA χW om → IsWeilDatumO ψ (dblSp A) W 1 χW omh →
    ∀ m : Measure (GA D A), m.IsHaarMeasure → ∀ u : GA D A → ℂ, Continuous u → (∀ γ ∈ GQ A, ∀ g, u (γ * g) = u g) →
    NoLift ψ om m u → Kills ψ χW omh m u

theorem _root_.GlobalTheory.T.levelPlaces_integral_nonzero_constant :
  ∀ (D : D7) (ψ : AddChar (AF D.host.F) ℂ) (θ : InfFam D) (A : HSp D) (cA : CptF A) (a : GL (Fin A.rank) (AE D)),
    Defin θ A cA a → ∀ (B W H : HSp D) (o : OrthDec B W H) ...
```
In both `res:P6.S4.R04.L4` (`Let $F$ be continuous on $\U(\mathsf A)(\A_F)$ and left $\U(\mathsf A)(F)$-invariant`) and `res:P6.S4.R04.L7` (`$F$ a smooth $K_\infty$-finite automorphic form ... $v\notin Z_F$`), the letter $F$ was used with two meanings inside the same statement: both the function/automorphic form on $\U(\mathsf A)(\A_F)$ and the totally real subfield $F=E^+$ fixed in the section conventions (fault (d)). In addition, neither lemma quantified $W$ as a general hermitian space, leaving $W$ implicitly restricted by the paragraph assumptions $\rk W\ge1$ and admissible signature (`P6_S4_a.tex:304`), whereas neither Lean root assumes `1 ≤ W.rank` or `HSpace.SigOK W`. Quantified $W$ explicitly (`$W$ a hermitian space` in `L4`; `$\mathsf B=W\oplus H$ an orthogonal decomposition of hermitian spaces` in `L7`) and renamed the function $F$ to $F_0$ consistently in the statements and proofs of `L4` and `L7`.

---

### 10. `res:P6.S4.R05.L1` (`sections/P6_S4_b.tex`) — WRONG

Lean (`Development/AbelianVarietyTheory/Definitions/LatticeFrames/IntegrandSZero.lean:60-73, 152-164` and `Development/AbelianVarietyTheory/BlockTheory/TwistedDiscreteSeries/SphericalVolumeLift.lean:75-79`):
```lean
def HidaSetting (t : ℕ) (cA : CptF A) : Prop :=
  1 ≤ A.rank ∧ 1 ≤ t ∧ B.rank = A.rank + t ∧ IsInfFam θ ∧ HSpace.SigOK A ∧ IsCartanFrame A cA ∧
    (∀ τ, IsCartanInv (gramAt D A τ) (sA τ)) ∧ (∀ τ, IsCartanInv (gramAt D B τ) (sB τ)) ∧
    ∀ τ, cA τ * sA τ = Formalism.UG.Jpq (A.sig (tauE D τ)).1 (A.sig (tauE D τ)).2 * cA τ

structure Pair (ψ : AddChar (AF D.host.F) ℂ) (θ : InfFam D) (A B : HSp D) (χA χB : (AE D)ˣ →* Circle)
    (sA : RealMat A) (sB : RealMat B) (t : ℕ) (cA : CptF A) (a : GL (Fin A.rank) (AE D))
    (om : WRep A B) (ν : Measure (WO A B)) (𝓕 : Set (WO A B)) : Prop where
  setting : HidaSetting θ A B sA sB t cA
  maj : IsMaj A a
  maj_eq : ∀ τ, (compAt θ τ a.1)ᴴ * (gramAt D A τ * sA τ) * compAt θ τ a.1 = 1
  weil : IsWeilDatumO ψ A B χA χB om
  covol : IsCovolOne (ratL B A) ν 𝓕
```
Lines 135--137 of `P6_S4_b.tex` described $(A',B')$ as `a doubling pair at $\mathsf P$ in the sense of \cref{res:P4.S4.R04} (hermitian spaces with $\rk A'\ge1$ and $\rk B'=\rk A'+t'$, $t'\ge1$, of any signatures, with Cartan frames, a majorant, ...)`:
1. `res:P4.S4.R04` does not define "doubling pair" (it was defined in the paragraph *Hypotheses* before `res:P6.S4.R04.L1`, `P6_S4_a.tex:324`).
2. Saying `of any signatures` dropped `HSpace.SigOK A'` ($A'$ must have admissible signature so that `Jpq (A.sig τ)` and `A0 θ A cA` match `gramAt D A τ`).
3. Saying `with Cartan frames` misrepresented the data: $A'$ carries a Cartan frame $c_{A'}$, $A',B'$ carry Cartan involutions $s_{A'},s_{B'}$ with $c_{A'}s_{A'}=J_{p,q}c_{A'}$ ($B'$ needs no Cartan frame), and the majorant $\alpha$ satisfies $\alpha_\tau^\ast(\mathrm{Gram}_\tau s_{A',\tau})\alpha_\tau=1$.

Updated lines 135--137 to cite the paragraph *Hypotheses* before `res:P6.S4.R04.L1` and state the exact conditions of `Core.Rk.IP.Pair`.

---

### 11. `res:P6.S4.R05.L2` (`sections/P6_S4_b.tex`) — DEVIATION

First Lean root (`Development/AbelianVarietyTheory/Proofs/TwistedOperators/SimplePoleOfHecke.lean:8-10` and `Development/AbelianVarietyTheory/BlockTheory/TwistedDiscreteSeries/SimplePoleTwistedLift.lean:33-57`):
```lean
theorem simplePole_of_hecke (hH : GlobalTheory.Published.HeckeLPartialContinuation) :
    GlobalTheory.IndefiniteRowSideFullHecke.SimplePoleTwistedLift.SimplePole :=
  GlobalTheory.LiftPole.simplePole_of_hecke hH
```
Two deviations were present: (1) unlike `res:P6.S4.R05.L1`, the statement omitted the explicit classical hypothesis `HeckeLPartialContinuation` (`res:A.4.6`) of `simplePole_of_hecke` (used in part~(iii) of its proof and listed in `res:P6.S4.R05`); (2) it re-quantified the fixed global rank letters $r,t$ (C.1(1)) and wrote $\mathrm{str}_w(z_w)$ with the caveat `the string \eqref{eq:P6S4b-str} being formed with the present $t$`, colliding with the section's rank $t$ in `\eqref{eq:P6S4b-str}` (fault (d)). Added `Assume the continuation of partial Hecke $L$-functions \textup{(\cref{res:A.4.6})}.`, renamed $r,t$ to $\mathsf r,\mathsf t$ in `res:P6.S4.R05.L2` and its proof, and wrote $\{z_w(\mathrm Nw)^{(\mathsf t-1)/2-l}:0\le l<\mathsf t\}$ explicitly.

---

### 12. `res:P6.S4.R05.L5` (`sections/P6_S4_b.tex`) — WRONG

Lean (`Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ThetaLiftGenerationAtRealPlacesStatement.lean:17-19`, `ThetaLiftGenerationFinitePlacesStatement.lean:17-19`, `Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/RealLowestKTypeCoeffSquareIntegrable.lean:28-36`, and `Formalism/LocalToGlobal/HeckeThetaElements/DefsWt.lean:9-11`):
```lean
theorem _root_.GlobalTheory.T.thetaLift_generation_at_realPlaces :
  ... → GlobalTheory.LiftRows.Given R F → R.FullP → ∀ i t, GenInf R i t

theorem _root_.GlobalTheory.T.thetaLift_generation_finitePlaces :
  GlobalTheory.Hk3.HoweUnram → ... → GlobalTheory.LiftRows.Given R F → R.FullP → ∀ i t, GenFin R i t

structure Given (F : Face D A) : Prop where
  ...
  gapR : ∀ (τ : D.what₂.Tau) (n : ℕ), n + 1 < D.R.r →
    100 * (D.R.r : ℚ) ^ 4 ≤ Formalism.L2.NTheta.lamAt (D.hc τ) n - Formalism.L2.NTheta.lamAt (D.hc τ) (n + 1)

def lamAt {R : Ranks} (h : HCParam R) (n : ℕ) : ℚ :=
  if hn : n < R.k - 1 then h.v ⟨n, hn⟩ else if hm : n - (R.k - 1) < R.m then -h.b ⟨n - (R.k - 1), hm⟩ else 0
```
`res:P6.S4.R05.L5` assumes standing condition `(G)` (`LiftRows.Given R F`). Clause `(G7)` (`P6_S4_b.tex:116-117`) reads: `at every real place $\tau$ the Harish-Chandra parameter $(\lambda_0(\tau),\dots,\lambda_{r-1}(\tau))$ of $\mathsf P$ satisfies $\lambda_n(\tau)-\lambda_{n+1}(\tau)\ge100r^4$ for $0\le n\le r-2$`. Nowhere in `P6_S4_b.tex` (or in `res:P3.S4.R01`, where the Harish-Chandra parameter is the quadruple $(\mathbf u,\mathbf v,\mathbf b,\mathbf e)$) is the $r$-tuple $(\lambda_0(\tau),\dots,\lambda_{r-1}(\tau))$ defined (unlike `P6_S3.tex:69`, which explicitly defines $(\lambda_l)$ as the entries of $\mathbf v_\tau$ followed by $-\mathbf b_\tau$), leaving `(G7)` ill-defined at `res:P6.S4.R05.L5` (and reusing reserved letter $n$). In addition, companion root `thetaLift_generation_finitePlaces` (part~(ii)) carries `HoweUnram` (`res:P4.S5.R01`~(b)). Without touching lines outside `res:P6.S4.R05.L5`, specified $(\lambda_0(\tau),\dots,\lambda_{r-1}(\tau))=(v_1(\tau),\dots,v_{k-1}(\tau),-b_1(\tau),\dots,-b_m(\tau))$ from `res:P3.S4.R01` (with index $0\le\iota\le r-2$) for `(G7)` and added `assume Howe's lemma (\cref{res:P4.S5.R01}~(b)) for (ii)`.
