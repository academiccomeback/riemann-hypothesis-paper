# Referee 3 Report: `P6_S7_a`

Independent blind-unfolding referee audit of Pass 3 closure edits to `E:/Riemann Hypothesis/paper/tex/sections/P6_S7_a.tex` (6 Dec 2026).

- **Blind unfolding notes (written strictly before reading `P6_S7_a.tex`, `P6_S7_a.closure.md`, or `P6_S7_a.evidence.md`)**: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P6_S7_a/blind_lean_notes.md` (149,692 bytes; all 101 `\Lean`-line declarations and shared predicates unfolded verbatim via `rhq.py`).
- **Pre-repair mechanical integrity check** (`diff_changed_labels.py P6_S7_a`): 0 deleted non-Ledger labels, 0 lost `\Origin`/`\Lean` lines, Ledger remarks `2 -> 0` (labels `res:P6.S7.R05.ledger` and `res:P6.S7.R06.ledger` preserved on ordinary remarks); 18 audit items (14 numbered results with `\Lean` lines + 4 remarks without `\Lean` lines).
- **Verdicts below describe the closer's Pass 3 text BEFORE referee repair.** All identified statement and proof defects were subsequently repaired in place in `P6_S7_a.tex` and re-compiled cleanly (`P6_S7_a_g`, 61 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines, 0 non-ASCII characters, 250/250 `\LeanRef`s verified in Lean DB, 69/69 `\cref` targets valid).

---

## STATEMENT AUDIT

Summary across the 18 audited items (before repair): **16 `EXACT`**, **1 `DEVIATION`**, **1 `WRONG`**, **0 `NOT CHECKED`**.

| # | Label | Kind | Verdict (before repair) | Primary Lean root(s) checked |
|---|---|---|---|---|
| 1 | `res:P6.S7.R01.rem` | remark (changed) | `EXACT` | `GlobalTheory.SqTop.fieldDat`, `GlobalTheory.FunObj.SqNum.Model.isValChar_nu` |
| 2 | `res:P6.S7.R05.L4` | lemma (added) | `EXACT` | `GlobalTheory.T.theta_parameters_match`, `GlobalTheory.ReadMatch.bottom_layer_parameters_match` |
| 3 | `res:P6.S7.R05.L5` | lemma (added) | `EXACT` | `GlobalTheory.T.smallStage_bottomKernel_eq_term`, `GlobalTheory.BotSmallDict.bottomKernel_eq_classSum_term` |
| 4 | `res:P6.S7.R05.L2` | lemma (reported_only) | `EXACT` | `GlobalTheory.T.bottomTheta_kernel_finiteDimensional`, `GlobalTheory.KerFin.bottomTheta_kernel_finite`, `GlobalTheory.T.smallStage_bottomKernel_eq_term` |
| 5 | `res:P6.S7.R05.L2.rem` | remark (changed) | `EXACT` | `GlobalTheory.T.weil_datum_finite_part_moves_vacuum_as_theta_model` |
| 6 | `res:P6.S7.R05.L6` | lemma (added) | `EXACT` | `GlobalTheory.SquareLM.twisted_square_local_matching`, `GlobalTheory.RealQuot.twist_quotient_isReal`, `GlobalTheory.SquareLM.productForm` |
| 7 | `res:P6.S7.R05.L7` | lemma (added) | `EXACT` | `GlobalTheory.SquareAgree.twisted_theta_integrals_agree`, `GlobalTheory.T.vanishing_of_definite_small_irreducible`, `GlobalTheory.T.theta_lift_vanishes_of_irreducible_defect` |
| 8 | `res:P6.S7.R05.L8` | lemma (added) | **`DEVIATION`** | `GlobalTheory.T.theta_bottom_finite_place_matching`, `GlobalTheory.T.theta_finiteData_match_each_stage`, `GlobalTheory.T.theta_stage_nonzero_at_finite_places` |
| 9 | `res:P6.S7.R05.L9` | lemma (added) | `EXACT` | `GlobalTheory.T.real_quotient_bottom_invariants_equiv`, `GlobalTheory.RealQuotBot.real_quotient_invariants_equiv` |
| 10 | `res:P6.S7.R05.L10` | lemma (added) | `EXACT` | `GlobalTheory.T.bottom_degree_match_real_quotient`, `GlobalTheory.SchurQuot.quot_minor_eq_const_smul_compl` |
| 11 | `res:P6.S7.R05` | proposition (reported_only) | `EXACT` | `GlobalTheory.T.theta_bottom_formula_large`, `GlobalTheory.T.theta_bottom_formula_small`, `GlobalTheory.T.rallis_bottom_minor_matching` |
| 12 | `res:P6.S7.R05.ledger` | remark (changed) | `EXACT` | `GlobalTheory.BotFormula.{rallis_bottom_formula_large_rank, rallis_bottom_formula_small_rank}`, `GlobalTheory.BotMatch.theta_bottom_minor_match` |
| 13 | `res:P6.S7.R06.L2` | lemma (added) | `EXACT` | `GlobalTheory.T.{theta_integral_stage_convergent, theta_stage_kernel_characterization, theta_stage_liftable, theta_small_rank_stage_holds}` |
| 14 | `res:P6.S7.R06.L3` | lemma (added) | **`WRONG`** | `GlobalTheory.T.tower_stage_fit_factor_alt`, `GlobalTheory.T.exists_realEmbeddings_sharedBase_towerStage`, `GlobalTheory.T.tower_stage_successor_coefficients_alt`, `GlobalTheory.SqStepBig.theta_tower_step_norm_identity` |
| 15 | `res:P6.S7.R06.L4` | lemma (added) | `EXACT` | `GlobalTheory.SqTower.TopGridExists.square_tower_grid_exists`, `GlobalTheory.SqCompare.theta_square_comparison`, `GlobalTheory.T.theta_square_norm_comparison` |
| 16 | `res:P6.S7.R06.L5` | lemma (added) | `EXACT` | `GlobalTheory.T.{definiteBottom_stage_transport_same_constants, definiteBottom_lattice_change_constants_awayUnit, definiteBottom_framesChange_stageZero, definiteBottom_tower_constants_differ_by_factor}` |
| 17 | `res:P6.S7.R06` | lemma (reported_only) | `EXACT` | `GlobalTheory.T.{exists_factor_of_isStageC, witt_tower_norm_step_of_small_rank, witt_tower_norm_step_of_large_rank, witt_tower_top_stage_theta_norm_formula, witt_tower_constant_ratio_eq_bottom}`, `GlobalTheory.SqTower.descent` |
| 18 | `res:P6.S7.R06.ledger` | remark (changed) | `EXACT` | `GlobalTheory.StageFactor.theta_tower_stage_norm_factorization`, `GlobalTheory.SqStep.theta_tower_norm_step_small_rank`, `GlobalTheory.SqStepBig.theta_tower_norm_step_large_rank`, `GlobalTheory.SqTower.{descent, theta_tower_top_stage_norm_eq}`, `GlobalTheory.T.witt_tower_constant_ratio_eq_bottom` |

### Detailed justification for non-`EXACT` statements (with verbatim `rhq.py` output)

#### 1. `res:P6.S7.R05.L8` — `DEVIATION` (repaired)
- **Defect in Pass 3 text**: Part `(a)` binds $p,p'$ as the linear maps of a matching datum $(\Pi_{\rm i},r_f,r_\ell,p,p')$, and Part `(b)` says "For every stage $(p,q)$ triangle $X$ over $(\mathsf A,\mathsf A',\mathsf W)$ for $(i,j)$, under the same hypotheses, ...", overloading $p$ for both the stage index and the matching-datum map $p$ in the same sentence. (Lean's `theta_finiteData_match_each_stage` shadows `p` via nested `∀` binders, which is syntactically legal in Lean but invalid/ambiguous in prose mathematics; `finite_place_theta_matching` uses `(a b : ℕ)` instead.)
- **Verbatim Lean signatures (`rhq.py sig`)**:
```lean
[theorem] GlobalTheory.T.theta_finiteData_match_each_stage  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/ThetaFiniteDataMatchEachStage.lean:69-82, dom=4)
    69| theorem _root_.GlobalTheory.T.theta_finiteData_match_each_stage : _root_.GlobalTheory.FunPr.ThetaLocalInputs → GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.ThetaIntegralsAgree → GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.LocalMatching →
    70|     GBig fun {D} {T} {Lc} {sc} G _ _ _ _ => ∀ (W : G.Weil) (i j : Fin D.R.m) (p q : ℕ) (A A' WW : HSp D)
    71|     (X : Tri T A A' WW), GlobalTheory.SqTower.IsStageC W i j p q X →
    72|     ∀ (FA : GlobalTheory.ChainFr.Fr A) (FA' : GlobalTheory.ChainFr.Fr A') (FW : GlobalTheory.ChainFr.Fr WW) (t : T),
    73|     GlobalTheory.SquareComm.IsFinF W.ψ W.θ true FA FW (X.f t) → GlobalTheory.SquareComm.IsFinF W.ψ W.θ false FA' FW (X.f' t) →
    74|     ∀ (Pi : ModuleCat.{0} ℂ) rf rl p p', GlobalTheory.SquareComm.IsMatch W.ψ W.θ FA FA' FW (Lc.mu t (j + 1) * Lc.eta ^ (rankV D i j % 2))
    75|       (G.ch.chi (D.R.m - i) * Lc.eta ^ (rankV D i j % 2)) (X.ω t) (X.ω' t) Pi rf rl p p' →
    76|     ∀ (Pr Pf : ModuleCat.{0} ℂ) (q : PolF D WW.rank A.rank →ₗ[ℂ] Pr) (q' : PolF D WW.rank A'.rank →ₗ[ℂ] Pr)
    77|       (r : (WO A WW → ℂ) →ₗ[ℂ] Pf) (r' : (WO A' WW → ℂ) →ₗ[ℂ] Pf) (e : Pr ⊗[ℂ] Pf ≃ₗ[ℂ] Pi),
    78|       Function.Surjective q → Function.Surjective q' →
    79|       (∀ f, GlobalTheory.SquareComm.IsFinF W.ψ W.θ true FA FW f → ∀ P, p (GlobalTheory.SquareComm.fockF W.ψ W.θ true FA FW f P) = e (q P ⊗ₜ r f)) →
    80|       (∀ f, GlobalTheory.SquareComm.IsFinF W.ψ W.θ false FA' FW f → ∀ P, p' (GlobalTheory.SquareComm.fockF W.ψ W.θ false FA' FW f P) = e (q' P ⊗ₜ r' f)) →
    81|       ∃ κ : ℂ, κ ≠ 0 ∧ r (X.f t) = κ • r' (X.f' t)
```
```lean
[theorem] GlobalTheory.T.finite_place_theta_matching  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/ExistsFinitePlaceThetaMatch.lean:408-446, dom=64)
   408| theorem _root_.GlobalTheory.T.finite_place_theta_matching : _root_.GlobalTheory.FunPr.ThetaLocalInputs → GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.ThetaIntegralsAgree → GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.LocalMatching →
   409|     GBig fun {D} {T} {Lc} {sc} G _ _ _ _ => ∀ (W : G.Weil) (i j : Fin D.R.m) (a b : ℕ) (A A' WW : HSp D)
   410|     (X : Tri T A A' WW), GlobalTheory.SqTower.IsStageC W i j a b X →
```
- **Repair**: Renamed the stage indices in `(b)` and Steps 1–2 of the proof to $(a_0,b_0)$ so $p$ has a single meaning throughout `res:P6.S7.R05.L8`.

#### 2. `res:P6.S7.R06.L3` — `WRONG` (repaired)
- **Defects in Pass 3 text**:
  1. **Quantifier/variable rebinding clash**: the umbrella sentence fixed `all $p,q\in\N$ and every stage $(p,q)$ triangle $X$ ... with a factor $\lambda$`, while `(c)` immediately rebound `$X$` as a stage `$(p,q+1)$` or `$(p+1,0)$` triangle.
  2. **Omitted `EmbCM Bs` hypothesis/conclusion of `SqStepBig.Fit`**: Part `(a)` asserted only "a choice of complex embeddings of $E$ above the infinite places of $\Ep$" without specifying that these are the conjugate row-datum embeddings $\varphi_\rho=\overline{\iota_\rho}$ (`EmbCM Bs`), and Part `(b)` therefore dropped `EmbCM Bs` from its hypothesis on $B$ (even though `tower_stage_fit_factor_alt` requires `Fit G W i j t μ₀ Bs A.rank A'.rank`, which includes `EmbCM Bs`, and the archimedean gap inequality was stated only generically without writing $\rk\mathsf A+\rk\mathsf A'<m_\alpha(w)-m_\beta(w)$).
  3. **Circular forward reference and missing rank hypothesis in `(c)`**: `(c)` specified the relation between $X$ and $Y$ only via forward references `(as in Step~1 of \cref{res:P6.S7.R06}(b))` and `(as in Step~1 of \cref{res:P6.S7.R06}(c))` (even though `res:P6.S7.R06`(b),(c) invoke `res:P6.S7.R06.L3`(c) in their Step 2!), failed to state the self-dual lattice hyperbolic-plane splitting predicate (`SqStepK.IsStepB` / `SqStepK.PlaneSplit`) for the small-rank step and the adapted matrix-plane splitting of $(V_0,W_0)$ over $(B_0,\Gamma_0)$ for the large-rank step, and omitted $\rk\mathsf A=\rk\mathsf A'+2e$ in the $(p+1,0)$ branch.
- **Verbatim Lean definitions and signatures (`rhq.py src` / `rhq.py sig`)**:
```lean
[def] GlobalTheory.SqStepBig.EmbCM  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/DownRight.lean:30-31, dom=1)
    30| def EmbCM (Bs : Base D.host.F D.host.E) : Prop := ∀ w, ∃ τ, ∀ x, (Bs.emb w).1 x = starRingEnd ℂ (tauE D τ x)

[def] GlobalTheory.SqStepBig.Fit  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/DownRight.lean:44-47, dom=1)
    44| def Fit (G : GridData Lc sc) (W : G.Weil) (i j : Fin D.R.m) (t μ₀ : T) (Bs : Base D.host.F D.host.E) (a a' : ℕ) : Prop :=
    45|   GlobalTheory.SqStep.BaseFits G W i j t Bs ∧ Bs.IsGood D.sp.cm.sig ∧ EmbCM Bs ∧ (GlobalTheory.SqStep.chs G i j t).IsGood Bs a a' ∧
    46|     (GlobalTheory.SqStep.chs G i j μ₀).IsGood Bs a a' ∧ ∀ w, ((a + a' : ℕ) : ℤ) < Bs.mα w - Bs.mβ w

[def] GlobalTheory.SqStepK.PlaneSplit  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/PlaneSplit.lean:30-36, dom=1)
    30| def PlaneSplit (S S₁ : HSp D) (Λ : Submodule (𝓞 D.host.E) (Fin S.rank → D.host.E))
    31|     (Λ₁ : Submodule (𝓞 D.host.E) (Fin S₁.rank → D.host.E)) (ι : S₁.V →ₗ[D.host.E] S.V) (x y : S.V) : Prop :=
    32|   S.rank = S₁.rank + 2 ∧ Formalism.BasicNotions.HSpace.IsIsomEmb S₁ S ι ∧ S.hD x x = 0 ∧ S.hD y y = 0 ∧ S.hD x y = 1 ∧
    33|     (∀ u, S.hD (ι u) x = 0 ∧ S.hD (ι u) y = 0) ∧ (∀ u, InLat S₁ Λ₁ u ↔ InLat S Λ (ι u)) ∧
    34|     ∀ z, InLat S Λ z → ∃ (s r : D.host.E) (u : S₁.V), InLat S Λ (s • x) ∧ InLat S Λ (r • y) ∧ InLat S₁ Λ₁ u ∧
    35|       z = s • x + ι u + r • y

[def] GlobalTheory.SqStepK.IsStepB  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/PlaneSplit.lean:37-39, dom=1)
    37| def IsStepB {T : Type} {A A' WW B' WW₁ : HSp D} (X : Tri T A A' WW) (Y : Tri T A B' WW₁) : Prop :=
    38|   Y.rA = X.rA ∧ (∃ ι x y, PlaneSplit A' B' X.rA'.Λ Y.rA'.Λ ι x y) ∧ ∃ ι x y, PlaneSplit WW WW₁ X.rW.Λ Y.rW.Λ ι x y

[theorem] GlobalTheory.T.tower_stage_fit_factor_alt  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/QuadraticTowerLargeStepStageDictionary.lean:83-94, dom=64)
    83| theorem _root_.GlobalTheory.T.tower_stage_fit_factor_alt : _root_.GlobalTheory.FunPr.ThetaLocalInputs → GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.ThetaIntegralsAgree → GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.LocalMatching →
    84|   GBig fun {D} T _ _ G μ₀ _ _ _ => ∀ (W : G.Weil), IsStdChar D W.ψ (-1) → ∀ (i j : Fin D.R.m) (p q : ℕ) (A A' WW : HSp D)
    85|     (X : Tri T A A' WW) (lam : T → ℂ) (t : T) (Bs : GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.Base D.host.F D.host.E), GlobalTheory.SqTower.IsStageC W i j p q X →
    86|       Factor X W.ψ W.θ lam → GlobalTheory.SqStepBig.Fit G W i j t μ₀ Bs A.rank A'.rank →
    87|       ∃ Γ : GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.Geo D.sp.cm.sig A.rank A'.rank, GlobalTheory.SqStepBig.Over X Γ ∧ Γ.p = p ∧ Γ.q = q ∧ Γ.IsGood Bs ∧
    88|         ∀ R om om' Rf om₀ om₀' Rf₀ (c c₀ : ℂ), GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.IsMatched Bs Γ (GlobalTheory.SqStep.chs G i j t) om om' R Rf →
    89|           GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.IsMatched Bs Γ (GlobalTheory.SqStep.chs G i j μ₀) om₀ om₀' R Rf₀ →
    90|           GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.IsConst Bs Γ (GlobalTheory.SqStep.chs G i j t) om om' R Rf c →
    91|           GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.IsConst Bs Γ (GlobalTheory.SqStep.chs G i j μ₀) om₀ om₀' R Rf₀ c₀ →
    92|           ∃ k : (GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.AE D.host.F D.host.E)ˣ, c * lam μ₀ =
    93|             (((GlobalTheory.SqStep.chs G i j t).ν k / (GlobalTheory.SqStep.chs G i j μ₀).ν k : Circle) : ℂ) * (c₀ * lam t)
```
- **Repair**: Moved `p,q,X` quantification out of the umbrella into `(a)` and `(b)`; stated $\varphi_\rho=\overline{\iota_\rho}$ (`EmbCM`) and $\rk\mathsf A+\rk\mathsf A'<m_\alpha(w)-m_\beta(w)$ explicitly in `(a)` and referenced them in `(b)`; defined *lattice-adapted hyperbolic-plane splitting* (`PlaneSplit`) directly in `(c)` and separated `(c)` into clean, non-circular sub-clauses `(c1)` (small-rank step, `tower_stage_successor_coefficients_alt`) and `(c2)` (large-rank step, `SqStepBig.theta_tower_step_norm_identity`), updating `res:P6.S7.R06`(b),(c) Step 2 accordingly.

---

## PROOF REVIEW

Summary of proof defects in Pass 3 text (before repair): **0 `blocker`**, **4 `major`**, **4 `minor`**. All 4 majors and 4 minors have been repaired in place (`needs_proof_repair = []`).

### Major proof findings (all repaired)

#### Major 1 — `res:P6.S7.R05.L10` Step 1: swapped slots in Fock inner product $\langle\cdot,\cdot\rangle_{\rm F}$
- **Issue**: `(N5)` defines $\langle P,P'\rangle_{\rm F}=\sum_\alpha P_\alpha\overline{P'_\alpha}\,\alpha!$ (linear in the 1st slot, conjugate-linear in the 2nd). Pass 3 wrote $c_{\rm F}P(x_0)=\langle D,P(x_0\,\cdot)\rangle_{\rm F}=\langle D(x_0^*\,\cdot),P\rangle_{\rm F}=\sum_\Sigma\langle\Delta_\Sigma,P\rangle_{\rm F}\,\Delta_\Sigma(x_0)$, copying Lean's `Formalism.L2.DIV.fockS` (which is conjugate-linear in the 1st slot and linear in the 2nd). Under `(N5)`'s convention, the middle expressions are conjugate-linear in $P$ (false).
- **Verbatim Lean source (`rhq.py src`)**:
```lean
[def] Formalism.L2.DIV.fockS  (Formalism/LocalToGlobal/Divisibility/CoefMod.lean:21-23, dom=1)
    21| def fockS (f g : MvPolynomial σ K) : K :=
    22|   ∑ m ∈ f.support, star (f.coeff m) * g.coeff m * (mfact m : K)

[theorem] GlobalTheory.MinorFrame.inv_le_span_prodMinors  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/FockDetCharInvariantsLeSpanProdMaximalMinors.lean:45-70, dom=53)
    52|   have key : c • P = ∑ T : Tup ι a d n, Formalism.L2.DIV.fockS (prodMinors T) P • prodMinors T := by
```
- **Repair**: Swapped slots to match `(N5)`: $c_{\rm F}P(x_0)=\langle P(x_0\,\cdot),D\rangle_{\rm F}=\langle P,D(x_0^*\,\cdot)\rangle_{\rm F}=\sum_\Sigma\langle P,\Delta_\Sigma\rangle_{\rm F}\,\Delta_\Sigma(x_0)$ (using conjugate-linearity in the second slot on $D(x_0^*X)=\sum_\Sigma\overline{\Delta_\Sigma(x_0)}\Delta_\Sigma(X)$).

#### Major 2 — `res:P6.S7.R06.L3`(b) Step 2: misdescription of `reG` and the origin of the transition idele $k_0$
- **Issue**: Pass 3 claimed $\Gamma$ and $\Gamma_2=\mathrm{reG}(\Gamma,V,V',Z)$ differ "only in their archimedean Cartan involutions and real matching maps $R,R_2$", then asserted that transporting Theorem~K along archimedean Cartan conjugation scales constants by $l_0$ times $X.\nu(k_0)$. In Lean, `GlobalTheory.ThK.reS` changes BOTH archimedean Cartan involutions `θ` AND local split bases `bas` at finite places $v\in B.P$, and the finite-adelic transition idele $k_0=\mathrm{kapId}(B,\Gamma,V,V',Z)$ comes specifically from changing `bas` at $v\in B.P$ via `GlobalTheory.ReBase.rebase_finite_scalar` and the ramified zeta-integral criterion (`res:P4.S6.R06`), while archimedean Cartan conjugation produces the $X$-independent scalar $l_0$.
- **Verbatim Lean source (`rhq.py src`)**:
```lean
[def] GlobalTheory.ThK.reS  (Development/AbelianVarietyTheory/Definitions/Divisors/CTSmallCone.lean:110-111, dom=1)
   110| def reS {n : ℕ} (X Y : Spc F E n) : Spc F E n := { X with θ := Y.θ, bas := Y.bas }
```
```lean
[theorem] GlobalTheory.ReBase.rebase_finite_scalar  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/DvReBaseMain.lean:19-50)
    19| theorem rebase_finite_scalar (hP : _root_.GlobalTheory.FunPr.ThetaLocalInputs) {R R₂ : RealMaps F a a'} {Rf S : FinMaps F a a'}
    20|     (hM : IsMatched B G X om om' R Rf) (hM₂ : IsMatched B (reG G V V' Z) X om om' R₂ S) :
    21|     ∃ (ψ : ∀ v, Rf.Pi v ≃ₗ[ℂ] S.Pi v) (l : Pl F → ℂ), (∀ v ∉ X.T, l v = 1) ∧
    22|       (∀ v, ∀ φ ∈ SB (Fin a × Fin (a + a') → Fv F v), S.p v φ = ψ v (Rf.p v φ)) ∧
    23|       (∀ v, ∀ φ ∈ SB (Fin a' × Fin (a + a') → Fv F v), S.p' v φ = l v • ψ v (Rf.p' v φ)) ∧
    24|       ∏ v ∈ X.T, l v = X.ν (kapId B G V V' Z) := by
```
```lean
[theorem] GlobalTheory.ReBase.rebase_constants_agree  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/DvReBaseMain.lean:51-116, dom=53)
    67|     {c d : ℂ} (hc : IsConst B G X om om' R Rf c) (hd : IsConst B (reG G V V' Z) X om om' R₂ S d) :
    68|     d = l₀ * X.ν (kapId B G V V' Z) * c := by
```
- **Repair**: Rewrote Step 2 of `res:P6.S7.R06.L3`(b) to present both the finite split-basis change (`ReBase.rebase_finite_scalar`, ramified zeta-integral criterion `res:P4.S6.R06`) and the archimedean Cartan conjugation (`ReBase.real_maps_transport`, `ReBase.real_maps_unique`), combining to $d=l_0\,X.\nu(k_0)\,c$ (`ReBase.rebase_constants_agree`) and eliminating $l_0$; updated `(c)` proof to match `(c1)` and `(c2)`.

#### Major 3 — `res:P6.S7.R06.L4`(b) Step 3: over-compression of `T.thetaFlip_involutive_correspondence` (`dom=289`)
- **Issue**: Pass 3 compressed `GlobalTheory.T.thetaFlip_involutive_correspondence` (`dom=289`) into a single summary sentence omitting the real steps `TopFlip.zeta_std` (`dom=40`, local integral change-of-variables yielding local units $x_w\in\cO_w^\times$ with $\zeta_A(\mathrm{locFst}_w)=\nu_{\mathfrak t,i,j,w}(x_w)\zeta_B(\mathrm{locSnd}_w)$), `TopFlip.thetaFlip_tuple_match` (`dom=99`, local mixed-model Fourier comparison against flipped grid data introducing $u(\mathfrak t)\prod_{w\in\mathrm{loc}(\mathfrak t)}\mathrm{levVol}_w$), `TopFlip.MeasW.exists_ratio` & `TopFlip.MeasLevel.measure_mul_levVol` ($s=s_0$ and $s'\prod\mathrm{levVol}_w=c_{\rm lev}$), and `TopFlipNu.nu_arith` (splitting $\mathrm{loc}(\mathfrak t)=W_0\sqcup(\mathrm{loc}(\mathfrak t)\smallsetminus W_0)$ to prove the away-unit ratio of $u(\mathfrak t)/u(\mathfrak t_0)$).
- **Verbatim Lean source (`rhq.py src`)**:
```lean
[theorem] GlobalTheory.T.thetaFlip_involutive_correspondence  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/ThetaFlipInvolutiveCorrespondence.lean:164-242, dom=289)
   198|   obtain ⟨h, hh, cA, cB, y, hcA, hcB, hmv⟩ := GlobalTheory.TopFlip.exists_move hL hst S.B ρ hTG hI hV hV₁
   199|   obtain ⟨x, hx⟩ := GlobalTheory.TopFlip.zeta_std hL W S.B X hst (hTG.1 ▸ hI.rigA.2.1) (hTG.2.1 ▸ hI.rigA'.2.1)
   200|     (by have := hI.rigW.2.1; rwa [hTG.2.2.1] at this)
   201|   obtain ⟨s₀, hs₀, hs⟩ := GlobalTheory.TopFlip.MeasW.exists_ratio (G := G) hL i j X.m hI.meas.1
   202|   obtain ⟨c₁, hc₁, hc⟩ := GlobalTheory.TopFlip.MeasLevel.measure_mul_levVol (G := G) hL hst i j X.m' hI.meas'.1
   203|   set u : T → ℂ := fun t => ∏ w ∈ locPl G t, (((locGrid G t w).nu i j (x w) : ℂˣ) : ℂ) with hu
   ...
   208|   refine ⟨fun t => ((s₀ : ℝ) : ℂ) * cA⁻¹ * cB * (c₁ : ℂ)⁻¹ * ((Lc.xi t y : Circle) : ℂ) * (u t)⁻¹, fun t => ⟨?_, ?_⟩, ?_⟩
   ...
   211|   · obtain ⟨z, hz, ez⟩ := GlobalTheory.TopFlipNu.nu_arith hL hN.chars i j x t fun w hw => (hx t w hw).1
```
- **Repair**: Expanded Step 3 of `res:P6.S7.R06.L4`(b) with all four explicit finite sub-steps, exact measure-scaled matching identity $s\,p(\mathsf p\otimes\mathrm{datum}_A(\tau))=(\kappa_1(\mathfrak t)\,s'\,g)\,p'(\mathsf p'\otimes\mathrm{datum}_B(\tau'))$, and the explicit splitting formula for $u(\mathfrak t)/u(\mathfrak t_0)$.

#### Major 4 — `res:P6.S7.R06.L5`(c): unsupported claim that $c_1(\mathfrak t),c_2(\mathfrak t)$ are individually roots of unity in $\sigma_0(\LL)$
- **Issue**: Pass 3 stated that $c_1(\mathfrak t)=\nu_{\mathfrak t,i,j}(x_{1,\mathfrak t})\beta_{ij}(y_{\mathfrak t})^{-1}$ and $c_2(\mathfrak t)=\nu_{\mathfrak t,i,j}(x_{2,\mathfrak t})\alpha_{\mathfrak t,i,j}(y_{\mathfrak t})^{-1}$ are *individually* roots of unity in $\sigma_0(\LL)$. However, `GlobalTheory.RowTest.CharsIn` assumes `LocIn σ` only for `mu0`, `xi`, `chi`, and assumes only `ValuesIn (1/2) σ` for `eta` (NOT `LocIn σ eta`). In Lean (`BottomFrames.frames_change`), the common $\eta^{\rk_{ij}\bmod 2}$ factor cancels ONLY in the ratio $v_2(\mathfrak t)=c_1(\mathfrak t)/c_2(\mathfrak t)=\nu_{\mathfrak t,i,j}(x_{1,\mathfrak t})\nu_{\mathfrak t,i,j}(y_{\mathfrak t})\nu_{\mathfrak t,i,j}(x_{2,\mathfrak t})^{-1}$, which is then a root of unity in $\sigma_0(\LL)$ via `GlobalTheory.T.gridSquareCharQuotient_finiteUnitIdele_rootOfUnity`.
- **Verbatim Lean source (`rhq.py src`)**:
```lean
[structure] GlobalTheory.RowTest.CharsIn  (Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/MemHalfCosetSelf.lean:49-64, dom=1)
    49| structure CharsIn : Prop where
    51|   mu0 : ∀ j, LocIn σ (L.C.mu0 j)
    53|   xi : ∀ t, LocIn σ (L.xiH t)
    55|   chi : ∀ i, 1 ≤ i → i ≤ D.R.m → LocIn σ (G.ch.chiH i)
    57|   eta : L.C.eta.ValuesIn (1 / 2) σ
```
```lean
[theorem] GlobalTheory.T.gridSquareCharQuotient_finiteUnitIdele_rootOfUnity  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/GridSquareCharQuotientFiniteUnitIdeleRootOfUnityStatement.lean:20-26, dom=3)
    20| theorem _root_.GlobalTheory.T.gridSquareCharQuotient_finiteUnitIdele_rootOfUnity : ∀ {D : D7} {T : Type} {Lc : LevCh D T} {sc : GlobalTheory.ChiGrid.Consts} {G : GridData Lc sc} (μ₀ : T), Lc.Is μ₀ →
    21|     CharsIn G D.what₂.embLL → ∀ (i j : Fin D.R.m) (t : T) (x : (AE D)ˣ), Formalism.L2.Pj.FinUnit x →
    22|     ∃ ζ : D.what₂.LL, (∃ n : ℕ, 0 < n ∧ ζ ^ n = 1) ∧
    23|       D.what₂.embLL ζ = (((Lc.mu t (j + 1) * Lc.eta ^ (rankV D i j % 2) /
    24|         (G.ch.chi (D.R.m - i) * Lc.eta ^ (rankV D i j % 2))) x : Circle) : ℂ)
```
- **Repair**: Corrected `res:P6.S7.R06.L5`(c) to cancel $\eta^{\rk_{ij}\bmod 2}$ in the ratio $v_2(\mathfrak t)=c_1(\mathfrak t)/c_2(\mathfrak t)=\nu_{\mathfrak t,i,j}(x_{1,\mathfrak t})\nu_{\mathfrak t,i,j}(y_{\mathfrak t})\nu_{\mathfrak t,i,j}(x_{2,\mathfrak t})^{-1}$ and cite `\LeanRef{GlobalTheory.T.gridSquareCharQuotient_finiteUnitIdele_rootOfUnity}`.

### Minor proof/exposition findings (all repaired)
1. **`res:P6.S7.R05.L4` Step 2**: added that $\abs v=1$ (equal $L^2$-norm $N_{\rm vac}(\mathsf a,\mathsf d)>0$), so $\overline v=v^{-1}$ enjoys the same everywhere-$p$-adic-unit property as $v$.
2. **`res:P6.S7.R05.L5` Step 2**: corrected typo "indicator of $\bar{\mathfrak m}\bar{\mathfrak m}^{-1}$ at $0$" to "indicator of the $\bar{\mathfrak m}$-coset at $0$" (matching `cosetFn (cA D e) (D.host.conj • modul P c) 0`).
3. **Preamble before `res:P6.S7.R05.L6` `(T4)`**: clarified the half-integer convention of `Formalism.L2.Theta.HasInfExp` ($2a_\rho,2b_\rho\in\Z$, $(z/\abs z)^{2a_\rho}$ in $\vartheta_\rho$, half the integer convention of `(N5)`).
4. **`res:P6.S7.R06`(b) Step 2**: corrected index slip `$p_1=p$, $q_1+1=q$` (where $X$ has negative indices $(p,q+1)$ and $Y$ has $(p,q)$) to "negative indices $(p,q+1)$ and $(p,q)$ with $V_1=V$".

---

## LEDGER REMARKS

- **Before Pass 3**: 2 Ledger remarks (`res:P6.S7.R05.ledger`, `res:P6.S7.R06.ledger`).
- **After Pass 3 (and after Referee 3 repair)**: **0 Ledger remarks**. Both labels `res:P6.S7.R05.ledger` and `res:P6.S7.R06.ledger` are preserved on ordinary non-Ledger remarks (`Formal sources of ...`).
- **Justification**: Every remaining item from the Pass 2 Ledger remarks is now proved in full on the page through `res:P6.S7.R05.L4`–`res:P6.S7.R05.L10` and `res:P6.S7.R06.L2`–`res:P6.S7.R06.L5`, with all statement defects and proof errors/compressions repaired in place; no unproved step or disguised outline remains in `P6_S7_a.tex`. All 250 unique `\LeanRef` declarations exist in the Lean DB and accurately match their surrounding sentences, and all 69 unique `\cref` targets resolve to valid labels.

---

## CHANGED OR ADDED RESULTS

All 18 labels changed or added across Pass 3 + Referee 3 (unchanged set from Pass 3; Referee 3 repaired existing Pass 3 labels in place and added no new labels):
- `res:P6.S7.R01.rem`
- `res:P6.S7.R05.L4`
- `res:P6.S7.R05.L5`
- `res:P6.S7.R05.L2`
- `res:P6.S7.R05.L2.rem`
- `res:P6.S7.R05.L6`
- `res:P6.S7.R05.L7`
- `res:P6.S7.R05.L8`
- `res:P6.S7.R05.L9`
- `res:P6.S7.R05.L10`
- `res:P6.S7.R05`
- `res:P6.S7.R05.ledger`
- `res:P6.S7.R06.L2`
- `res:P6.S7.R06.L3`
- `res:P6.S7.R06.L4`
- `res:P6.S7.R06.L5`
- `res:P6.S7.R06`
- `res:P6.S7.R06.ledger`

---

## CHANGED BY THE REFEREE

- `res:P6.S7.R05.L4` (proof Step 2 minor polish: $\abs v=1 \Rightarrow \overline v=v^{-1}$)
- `res:P6.S7.R05.L5` (proof Step 2 minor typo fix: $\bar{\mathfrak m}\bar{\mathfrak m}^{-1} \to \bar{\mathfrak m}$-coset)
- `res:P6.S7.R05.L8` (statement `(b)` and proof Steps 1–2: renamed stage indices $(p,q)\to(a_0,b_0)$ to eliminate clash with matching-datum map $p$)
- `res:P6.S7.R05.L10` (proof Step 1 major fix: corrected Fock inner-product slot order to match `(N5)`)
- `res:P6.S7.R06.L3` (statement umbrella, `(a)`, `(b)`, `(c)` rewritten as `(c1)`/`(c2)` to fix rebinding clash, add `EmbCM` and explicit gap inequality, remove circular forward references to `res:P6.S7.R06`; proof `(b)` Step 2 rewritten for finite split-basis change + archimedean Cartan conjugation, proof `(c)` updated for `(c1)`/`(c2)`)
- `res:P6.S7.R06.L4` (proof `(b)` Step 3 expanded with the four explicit finite sub-steps of `T.thetaFlip_involutive_correspondence` and `TopFlipNu.nu_arith`)
- `res:P6.S7.R06.L5` (proof `(c)` major fix: cancelled $\eta^{\rk_{ij}\bmod 2}$ in $v_2(\mathfrak t)=c_1(\mathfrak t)/c_2(\mathfrak t)$ via `T.gridSquareCharQuotient_finiteUnitIdele_rootOfUnity`)
- `res:P6.S7.R06` (proof `(b)` Step 2 and `(c)` Step 2: updated references to `res:P6.S7.R06.L3`(c1)/(c2) and fixed index slip `$p_1=p$, $q_1+1=q$`)
- (Also clarified the half-integer `HasInfExp` convention in the unlabelled preamble paragraph `(T4)` immediately preceding `res:P6.S7.R05.L6`.)

---

## REQUESTS TO OTHER FILES

- **`P13_S5_b.tex`** (lines 106 and 153): both lines still cite `item~(3) of \cref{res:P6.S7.R05.ledger}` (the former Ledger item for transport of local matching and Theorem~K to hermitian triples). The label `res:P6.S7.R05.ledger` is preserved in `P6_S7_a.tex` (so there is no dangling LaTeX reference), but it is now a single-paragraph non-Ledger remark without numbered items, and the transport is now proved in `\cref{res:P6.S7.R05.L6,res:P6.S7.R05.L7,res:P6.S7.R05.L8}`. Editors of `P13_S5_b.tex` should update those two prose citations to `\cref{res:P6.S7.R05.L6,res:P6.S7.R05.L7,res:P6.S7.R05.L8}` (or drop "item~(3) of").
- **`P16_S15.tex`** (lines 70–71): check whether the summary table entry referencing `res:P6.S7.R05.ledger` and `res:P6.S7.R06.ledger` should reflect that both units are now closed (`0` Ledger remarks in `P6_S7_a.tex`).
