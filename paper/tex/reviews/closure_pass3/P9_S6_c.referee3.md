# Pass 3 Referee Report: `P9_S6_c`

Independent blind-unfolding referee audit of Pass 3 edits to [`P9_S6_c.tex`](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P9_S6_c.tex). Blind Lean unfolding notes were written prior to reading the printed statements, closure report, or Pass 3 evidence log in [`blind_lean_notes.md`](file:///E:/Riemann%20Hypothesis/paper/tex/build/scratch_ref3_P9_S6_c/blind_lean_notes.md).

Mechanical diff integrity check (`diff_changed_labels.py P9_S6_c`): `0` deleted non-Ledger labels, `0` lost `\Origin`/`\Lean` lines, Ledger remarks `2 -> 1` (remaining: `res:P9.S6.R09.Rem`; `res:P9.S6.R11.Rem` converted to a 1-sentence `[Note]` remark retaining its label).

---

## STATEMENT AUDIT

Audited all `15` numbered lemma statements added or changed in Pass 3 (plus verified the two non-`\Lean` remarks `res:P9.S6.R09.Rem` and `res:P9.S6.R11.Rem` in `PROOF REVIEW` and `LEDGER REMARKS` below).

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P9.S6.R09.L10` | `GlobalTheory.KeyFamUnit.famUnit` | `EXACT` | Exact match to `famUnit`, `Rule`, `Funct`, `UnitSp`, `FamUnit`, `IsValue`, and `KeyIn`. | None. |
| `res:P9.S6.R09.L7` | `GlobalTheory.T.exists_unit_thetaKeyRule_open_model_chart` | `WRONG` | Undefined object "chart $M$ on $Y$" (`GChart Y`) and "matching $z$ in $M$" (`KeyAt`) at this point in the paper, with raw Lean dot-projection `M.U` in the printed statement; cited `\cref{res:A.8.8}` (arbitrary weight $N(g) \ge 1$) instead of a weight-$1$ key rule (`IsKeyRule`). Part `(ii)` matches `GlobalTheory.GenExt.extend_of_integral_at_dvr`. | Defined weight-$1$ key rule (`IsKeyRule`) and generating chart $M = (U_M, \theta_M, v_M, \rho_M)$ / matching key datum (`GChart`, `KeyAt`) in the Conventions paragraph; replaced `M.U` by $U_M$ and specified weight-$1$ key rule. |
| `res:P9.S6.R09.L11` | `GlobalTheory.T.isUnit_thetaKeyScalar_goodReduction_chart` | `WRONG` | Backwards/ill-typed morphism composition $y \circ j_\Q = z|_{\operatorname{Spec} K}$ copied from Lean diagrammatic `y ≫ Y.j` (must be $j_\Q \circ y$); also undefined "chart $M$", raw Lean `M.U`, and unspecified weight-$1$ key rule. | Fixed composition to $j_\Q \circ y = z|_{\operatorname{Spec} K}$; used generating chart $M$ with locus $U_M$ and weight-$1$ key rule. |
| `res:P9.S6.R09.L12` | `GlobalTheory.T.exists_arcData_of_badReduction_finiteExtension` | `WRONG` | Two backwards/ill-typed morphism compositions copied from Lean diagrammatic `≫`: $z \circ j_\Q = y'|_{\operatorname{Spec} K_T}$ (must be $j_\Q \circ z$) and $\operatorname{Spec} g \circ y'$ (must be $y' \circ \operatorname{Spec} g$). | Fixed both compositions to $j_\Q \circ z = y'|_{\operatorname{Spec} K_T}$ and $y' \circ \operatorname{Spec} g$, and made compatibility of $b$ and $\iota_0$ on $W$ explicit. |
| `res:P9.S6.R09.L13` | `GlobalTheory.ArcNormal.arc_normal_form` | `WRONG` | Undefined object "chart $M$ on $Y$" and raw Lean dot-projections `M.U` and `\mathsf x.P.\mathsf g` in the printed statement. | Replaced by generating chart $M$ with locus $U_M$ and relative dimension $\mathsf g \ge 1$. |
| `res:P9.S6.R09.L8` | `GlobalTheory.KeyUnitModels.exists_chart_unit` | `WRONG` | Undefined object "chart $M$ on $Y$" / raw Lean `M.U`, and omitted the weight-$1$ hypothesis (`IsKeyRule`) while citing `\cref{res:A.8.8}` (arbitrary weight $N(g) \ge 1$), whereas the proof explicitly uses weight-$1$ exponents $c_\theta^{-8}$ and $(\det M_x)^4$. | Specified weight-$1$ key rule and generating chart $M$ with locus $U_M$. |
| `res:P9.S6.R09.L9` | `GlobalTheory.T.thetaKeyScalar_isUnit_on_integralModels` | `WRONG` | Omitted the weight-$1$ hypothesis (`IsKeyRule`: $N(g) \equiv 1$) while citing `\cref{res:A.8.8}` (where $N(g) \ge 1$ is arbitrary), making part `(ii)` ($a\,\kappa(K, \mathsf x)^{N/8} \in V^\times$) literally false when $N(g) > 1$ and $\theta$ is non-generating; also omitted "nontrivially valued" on the non-Archimedean field $K$ (`NontriviallyNormedField`). | Specified weight-$1$ key rule and nontrivially valued complete algebraically closed non-Archimedean field $K$. |
| `res:P9.S6.R11.L9` | `GlobalTheory.familyUnif_of_laws` | `DEVIATION` | Omitted $\mathsf n_{\mathrm{FU}} \ge 1$ (`n_pos`), the mod-$M'$ congruence maps $t_i$, and the explicit constant half-integral characteristic theta-frame clause (`FamilyUnif.theta`); used Lean dot-projection `(X_o.\mathrm{univ})_y`. | Added $\mathsf n_{\mathrm{FU}} \ge 1$, $t_i\colon D.\Lambda \to \Lambda_i$ mod $M'$, and the explicit constant-characteristic theta-frame clause; replaced `(X_o.\mathrm{univ})_y` by $A_y$. |
| `res:P9.S6.R11.L14` | `GlobalTheory.CompanionTheory.Ar.Flat.exists_logPeriods_isRiem` | `EXACT` | Every field of `BdryChart`, `LogPeriods` (including coisotropicity of $W$), and `BdryChart.IsRiem` (including the factor $\pi$ and $\rho z$ rescaling) matches verbatim. | None (statement unchanged). |
| `res:P9.S6.R11.L15` | `GroundTheory.Heights₂.Heights.Regular.ImTauBounds.cond` | `EXACT` | Unconditional form combining `ImTauBounds.cond`, `Tau0Holomorphic.cond`, and the three verified unconditional `.proof` theorems (`RiemannExtensionSlices.proof`, `PuncturedExpOrder.proof`, `LogCoverDescent.proof`), with exact domain $\overline{\Delta}^n(\rho_1)$ ($0<\rho_1<1$), $c>0$, and $r_a(z) = e + \sum_{j<a}\log(\abs{z_j}^{-2})$ with totality conventions noted. | None. |
| `res:P9.S6.R11.L16` | `GlobalTheory.T.period_matrix_local_trivialization` | `EXACT` | Exact match to `period_matrix_local_trivialization`, including congruence $A(\mathrm{exp}_a(w)) H_L(\mathrm{exp}_a(w)) A(\mathrm{exp}_a(w))^* = (\im\tau(w))^{-1}$ and $\det A(0)\neq 0$. | None. |
| `res:P9.S6.R11.L17` | `GlobalTheory.T.hodge_gram_bound_near_boundary` | `EXACT` | Exact match to `hodge_gram_bound_near_boundary`, including existence of $\Gamma$, upper bound $\abs{\det\Gamma}\le K$, and polynomial-log lower bound $1 \le K (1 + \sum_{i<a}\abs{\log\abs{z_i}})^N \abs{\det\Gamma}$. | None. |
| `res:P9.S6.R11.L12` | `GlobalTheory.T.eigen_frames_analytic` | `WRONG` | **False eigenline bundle in `(i)`**: wrote $\mathsf f_0(\bigwedge^p\mathsf b_1)\otimes(\bigwedge^q\mathsf b_2)$ generating $L_{\tau,\bar\tau} := \det(\Lambda_\tau)\otimes\det(\Lambda_{\bar\tau})$ instead of the determinant-ratio bundle $\det(\Lambda_\tau)\otimes\det(\Lambda_{\bar\tau})^{-1}$ (`IsLineGenOn` has $\alpha = \beta$, which cancels in the ratio, not the tensor product!). Also over-assumed all of `\cref{res:P9.S6.R11.L10}` instead of `\cref{res:P9.S6.R11.L10}`(i) (`IsUnitAn`), and wrote "algebraic over $O$" instead of "algebraic over $F$". | Corrected `(i)` to $\mathsf f_0(\bigwedge^p\mathsf b_1)\otimes(\bigwedge^q\mathsf b_2)^{-1}$ generating $L_{\tau,\bar\tau} := \det(\Lambda_\tau)\otimes\det(\Lambda_{\bar\tau})^{-1}$ (and gave the explicit `IsCoeffAt` characterisation); weakened $\Phi$ hypothesis to `\cref{res:P9.S6.R11.L10}`(i) and wrote "algebraic over $F$". |
| `res:P9.S6.R11.L13` | `GlobalTheory.T.flat_zero_from_resolution_and_gaga` | `WRONG` | Inherited the wrong bundle $L_{\tau,\bar\tau} = \det(\Lambda_\tau)\otimes\det(\Lambda_{\bar\tau})$ from `R11.L12` instead of $\det(\Lambda_\tau)\otimes\det(\Lambda_{\bar\tau})^{-1}$, and omitted the quotient representation ($\alpha/\kappa'$) from `Represents`; also omitted "non-vanishing" in `(ii)`. | Explicitly specified $\mathsf a_Z\otimes\mathsf b_Z^{-1}$ generating $\det(\Lambda_\tau)\otimes\det(\Lambda_{\bar\tau})^{-1}$ and the quotient evaluation $\alpha/\kappa'$ in `(i)`, and added "non-vanishing" in `(ii)`. |
| `res:P9.S6.R11.L5b` | `GlobalTheory.T.flat_unit_of_split_root_lines` | `DEVIATION` | Wrote "$Y$ be as in `\cref{res:P9.S6.R01.D1}`" without explicitly specifying that $Y$ is a model over $\cO_F$ (`Model Xo c (algebraMap (𝓞 c.F) c.F)`), whereas `P9.S6.R01.D1`(d) defines models over arbitrary $\beta\colon\cO\to F$. | Explicitly stated "$Y$ be a model of $X_o(l)$ over $\cO_F$ (`\cref{res:P9.S6.R01.D1}`(d))". |

### Verbatim `rhq.py` Evidence for Every `WRONG` and `DEVIATION`

#### 1. `IsKeyRule`, `GChart`, `KeyAt`, `UnitAt`, `AtValuedPoints` (`R09.L7`, `R09.L11`, `R09.L13`, `R09.L8`, `R09.L9`)
```lean
[def] GlobalTheory.IndefiniteRowSideFullHecke.FibreFramesOnModels.IsKeyRule  (Development/AbelianVarietyTheory/BlockTheory/DivisorBase/FibreFramesOnModels.lean:15-39, dom=1)
    15| def IsKeyRule (κ : KeyRule) : Prop :=
    16|     (∀ (K : Type) [Field K] [CharZero K] (P : Out.PolAV (Sp K)) (hg rig hr th hth v hv th' hth' v' hv') (a : K)
    17|       (M : Matrix (Fin P.g) (Fin P.g) K), (∀ i, LB.Sec.f th' i = constFn P.A.hom _ a * LB.Sec.f th i) →
    18|       (∀ i, IsLieComb (M i) v (v' i)) →
    19|       a ^ 8 * (κ K ⟨P, hg, rig, hr, th', hth', v', hv'⟩ : K) = M.det ^ 4 * κ K ⟨P, hg, rig, hr, th, hth, v, hv⟩) ∧
...
    32|     ∀ (x : KeyIn ℂ) (u : HolUnif x.P.A x.P.L x.P.g) (Hm W : Matrix (Fin x.P.g) (Fin x.P.g) ℂ) (χ : u.Λ → ℂ)
    33|       (θ : (Fin x.P.g → ℂ) → ℂ) (Fd : Set (Fin x.P.g → ℂ)) (nth nη : ℝ),
    34|       u.IsAH Hm χ → u.IsRig x.rig → u.IsFn x.th θ → (∀ i, u.IsDiff (W i) (x.v i)) →
    35|       IsAddFundamentalDomain u.Λ Fd volume →
    36|       nth = (∫ z in Fd, ‖θ z‖ ^ 2 * Real.exp (-Real.pi * (z ⬝ᵥ Hm.mulVec (star z)).re)) / (volume Fd).toReal →
    37|       nη = (volume Fd).toReal / (Real.pi ^ x.P.g * ‖W.det‖ ^ 2) →
    38|       ‖(κ ℂ x : ℂ)‖ * nth ^ 4 * nη ^ 2 = (2 * Real.pi) ^ (2 * x.P.g)

[structure] GlobalTheory.FlagMod.GChart  (Development/AbelianVarietyTheory/Definitions/Divisors/ExistsChartOfIsLocalRing.lean:361-365, dom=1)
   361| structure GChart (Y : Model Xo c β) extends MChart Y where
   362|   gen : ∀ (W : Y.X.Opens) (hW : W ≤ U), ∀ s ∈ secOn Y.t.PP.L (Y.t.G.hom ⁻¹ᵁ W), ∃! a : Γ(Y.X, W), ∀ i,
   363|     s i = (Y.t.G.hom.appLE W (Y.t.G.hom ⁻¹ᵁ W ⊓ Y.t.PP.L.U i) inf_le_left).hom a *
   364|       resG Y.t.G.left (inf_le_inf_right _ (Y.t.G.hom.preimage_mono hW)) (θ i)

[structure] GlobalTheory.Reg.MChart  (Development/AbelianVarietyTheory/Definitions/RegularCharts/MatrixTwoByTwoCongr.lean:20-34, dom=1)
    20| structure MChart (Y : Model Xo c β) where
    21|   U : Y.X.Opens
    22|   hU : IsAffineOpen U
    23|   dom : IsDomain Γ(Y.X, U)
    24|   θ : ∀ i, Γ(Y.t.G.left, Y.t.G.hom ⁻¹ᵁ U ⊓ Y.t.PP.L.U i)
    25|   θ_mem : θ ∈ secOn Y.t.PP.L (Y.t.G.hom ⁻¹ᵁ U)
    26|   θ_ne : ∀ y ∈ U, ∃ (g : Y.t.G.left) (i : Y.t.PP.L.ι), Y.t.G.hom g = y ∧ g ∈ Y.t.G.left.basicOpen (θ i)
    27|   n : ℕ
    28|   v₀ : Fin n → (Sp (DualNumber Γ(Y.X, U)) ⟶ Y.t.G.left)
    29|   ρ : 𝓞 E → Matrix (Fin n) (Fin n) Γ(Y.X, U)
    30|   lie : ∀ (R' : Type) [CommRing R'] (f : Γ(Y.X, U) →+* R') (t' : SAB H (Sp R'))
    31|     (m : SABMap t' Y.t (spMap f ≫ hU.fromSpec)), ∃ v' : Fin n → (epsR R' ⟶ t'.G),
    32|       (∀ j, (v' j).left ≫ m.φ = spMap (ReciprocityTheory.ChartRestriction.G.Chart.dualMapR f) ≫ v₀ j) ∧ IsLieBasis v' ∧
    33|         ∀ a j, IsLieComb (fun i => f (ρ a i j)) v' (v' j ≫ t'.act.act a)

[def] GlobalTheory.IndefiniteRowSideFullHecke.FibreFramesOnModels.UnitAt  (Development/AbelianVarietyTheory/BlockTheory/DivisorBase/FibreFramesOnModels.lean:114-123)
   121|         ∀ N : ℕ, 8 ∣ N → ∀ (σ : (boxLB t.G t.PP.L N).Sec) (a : V), Generates (X := pow t.G N) σ →
   122|           IsMul (X := pow t.G N) (boxSec t.G θ N) a σ →
   123|           ∃ u : Vˣ, algebraMap V K a * (κ K x : K) ^ (N / 8) = algebraMap V K u

[def] GlobalTheory.IndefiniteRowSideFullHecke.FibreFramesOnModels.AtValuedPoints  (Development/AbelianVarietyTheory/BlockTheory/DivisorBase/FibreFramesOnModels.lean:125-129)
   128|   ∀ (V C : Type) [CommRing V] [NontriviallyNormedField C] [IsUltrametricDist C] [CompleteSpace C] [IsAlgClosed C]
   129|     [CharZero C] [Algebra V C], IsUnitBall V C → Q V C
```

#### 2. Diagrammatic composition order in `R09.L11` and `R09.L12`
```lean
[theorem] GlobalTheory.T.isUnit_thetaKeyScalar_goodReduction_chart  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/IsUnitThetaKeyScalarGoodReductionChartStatement.lean:12-14, dom=4)
    12| theorem _root_.GlobalTheory.T.isUnit_thetaKeyScalar_goodReduction_chart : ... (z : Sp R ⟶ Y.X) (hz : ⊤ ≤ z ⁻¹ᵁ M.U) (y : Sp K ⟶ Xo.XF c), y ≫ Y.j = spMap (algebraMap R K) ≫ z → Set.range z ⊆ abLocus Y.t.G → ∀ x : KeyIn K, KeyAt M (spMap (algebraMap R K) ≫ z) (le_preimage_comp _ hz) x → ∃ u : Rˣ, (κ K x : K) = algebraMap R K u

[theorem] GlobalTheory.T.exists_arcData_of_badReduction_finiteExtension  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsArcDataOfBadReductionFiniteExtensionStatement.lean:10-12, dom=33)
    10| theorem _root_.GlobalTheory.T.exists_arcData_of_badReduction_finiteExtension : ... (y' : Sp T.V ⟶ Y.X) (z : Sp T.Fr ⟶ Xo.XF c), (algebraMap T.V T.Fr).comp b = io.comp V.subtype → y' ≫ Y.s = spMap b → z ≫ pullback.snd _ _ = spMap io → z ≫ Y.j = spMap (algebraMap T.V T.Fr) ≫ y' → ¬ Set.range y' ⊆ abLocus Y.t.G → ∃ (T' : CDVR) (g : T.V →+* T'.V) (ϖ : T'.V) (a : ArcIn Dw l V.subtype T'.V (g.comp b)), Function.Injective g ∧ g.Finite ∧ Irreducible ϖ ∧ Y.HasArcData a (Ideal.span {ϖ}) (RingHom.id T'.V) ϖ (spMap g ≫ y')
```

#### 3. `FamilyUnif` fields (`R11.L9`)
```lean
structure FamilyUnif {D : Datum H} {l : Level H} (Xo : Moduli D l) (σ : KA l →+* ℂ) {g : ℕ}
    (ty : Fin g → (E →+* ℂ)) where
  n : ℕ
  n_pos : 0 < n
  Di : Fin n → Datum H
  sig : ∀ i, (Di i).p = D.p ∧ (Di i).q = D.q
  t : ∀ i, D.La →ₗ[𝓞 E] (Di i).La
  t_inj : ∀ i a, (∃ b, t i a = l.M' • b) ↔ ∃ b, a = l.M' • b
  t_surj : ∀ i b, ∃ a e, b = t i a + l.M' • e
...
  theta : ∀ i (m : ℕ) (B : Set (Fin m → ℂ)) (P : (Fin m → ℂ) → ((Di i).La →+ (Fin g → ℂ)))
    (bas : (Fin g ⊕ Fin g → ℤ) ≃ₗ[ℤ] (Di i).La) (sgn : ℤˣ) (h τ : (Fin m → ℂ) → Matrix (Fin g) (Fin g) ℂ),
    IsOpen B → IsPreconnected B → IsHolPeriods (Di i) ty B P →
    (∀ a b, (Di i).EF (bas a) (bas b) = sgn * omegaStd a b) →
    (∀ b ∈ B, ((τ b).map Complex.im).PosDef ∧ ∀ k,
      (h b).mulVec (P b (bas (Pi.single (.inl k) 1))) = Pi.single k 1 ∧
      (h b).mulVec (P b (bas (Pi.single (.inr k) 1))) = (τ b).mulVec (Pi.single k 1)) →
    ∃ c₁ c₂ : Fin g → ℂ, (∀ k, c₁ k = 0 ∨ c₁ k = 1 / 2) ∧ (∀ k, c₂ k = 0 ∨ c₂ k = 1 / 2) ∧
      IsThetaFrame Xo.univ.t.PP B (fun b => u i (P b)) (fun b z => (ex i (P b) z).left)
        (fun b z => thetaChar (τ b) c₁ c₂ ((h b).mulVec z))
```

#### 4. Determinant-ratio eigenline `IsLineGenOn` / `IsCoeffAt` / `Represents` (`R11.L12`, `R11.L13`)
```lean
[def] GlobalTheory.CompanionTheory.Ar.Flat.IsCoeffAt  (Development/AutomorphicSpectrum/Definitions/GlobalGeometry/IsLineGenOn.lean:13-15)
    13| def IsCoeffAt (A B : Lat ξ E) (p q : ℕ) (a : ⋀[Ω]^p E) (b : ⋀[Ω]^q E) (x : Cpt ξ) (f : Ω) : Prop :=
    14|   ∃ α β : Ω, α ≠ 0 ∧ β ≠ 0 ∧ A.wedge p x = Submodule.span (regAt ξ x) {α • a} ∧
    15|     B.wedge q x = Submodule.span (regAt ξ x) {β • b} ∧ f * α = β

[def] GlobalTheory.CompanionTheory.Ar.Flat.IsLineGenOn  (Development/AutomorphicSpectrum/Definitions/GlobalGeometry/IsLineGenOn.lean:17-18)
    17| def IsLineGenOn (A B : Lat ξ E) (p q : ℕ) (a : ⋀[Ω]^p E) (b : ⋀[Ω]^q E) (T : Set (Cpt ξ)) : Prop :=
    18|   a ≠ 0 ∧ b ≠ 0 ∧ ∀ x ∈ T, IsCoeffAt A B p q a b x 1

[def] GlobalTheory.CompanionTheory.Ar.Flat.Represents  (Development/AutomorphicSpectrum/Definitions/GlobalGeometry/IsFlatAnIffIsConstMul.lean:121-129)
   121| def Represents (Y : Model Xo c β) (U : Set (Xo.XF c)) (τ : E →+* ℂ) {Ω : Type} [Field Ω] {ξ : Sp Ω ⟶ Y.X}
   122|     {V : Type} [AddCommGroup V] [Module Ω V] (M : LieModel Y.t.G ξ V) (a : ⋀[Ω]^D.p V) (b : ⋀[Ω]^D.q V)
   123|     (φ : FrameFn Xo c) : Prop :=
   124|   ∀ (F : Type) [Field F] (βF : c.F →+* F) (y : Sp F ⟶ Xo.XF c) (v : Vecs y D.p) (w : Vecs y D.q)
   125|     (b₁ : Fin D.p → V) (b₂ : Fin D.q → V) (α κ : Ω), IsFramed U τ βF y v w →
   126|     a = α • exteriorPower.ιMulti Ω D.p b₁ → b = κ • exteriorPower.ιMulti Ω D.q b₂ →
   127|     (∀ i, ∃ v', M.ValAt (y ≫ Y.j) (b₁ i) v' ∧ SameVec Y y (v i) v') →
   128|     (∀ j, ∃ w', M.ValAt (y ≫ Y.j) (b₂ j) w' ∧ SameVec Y y (w j) w') →
   129|     ValAt ξ (y ≫ Y.j) (α / κ) (φ F y v w)

[theorem] GlobalTheory.T.eigen_frames_analytic  (Development/AutomorphicSpectrum/Proofs/GeometryProofs/EigenFramesAnalyticStatement.lean:15-17, dom=238)
    15| theorem _root_.GlobalTheory.T.eigen_frames_analytic : Geo.ResK.ResKStatement → GagaSections → ... Z.IsGeom → IsUnitAn τ σ Φ → ... → ∃ (f : Z.Ω) (κ : ℂ) (W : (Xo.XF c).Opens), κ ≠ 0 ∧ genPt Z.ξ₀ ∈ W ∧ IsLineGenOn (Z.eig τ) (Z.eig (ComplexEmbedding.conjugate τ)) D.p D.q (f • exteriorPower.ιMulti Z.Ω D.p b₁) (exteriorPower.ιMulti Z.Ω D.q b₂) Z.genFib ∧ ...
```

#### 5. Base ring $\cO_F$ in `R11.L5b`
```lean
[theorem] GlobalTheory.T.flat_unit_of_split_root_lines  (Development/AutomorphicSpectrum/Proofs/GeometryProofs/FlatUnitOfSplitRootLinesStatement.lean:11-13, dom=24)
    11| theorem _root_.GlobalTheory.T.flat_unit_of_split_root_lines : Flat.FlatLineGenerator → ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (H : Host E) (D : Datum H) (l : Level H) (Xo : Moduli D l) (c : Coeff l) (Y : Model Xo c (algebraMap (𝓞 c.F) c.F)) (S : Finset ℕ) (R : Top.RootModel (CMType H) (D.p + D.q)) (𝔐 : HodgeCpt Y S R.y) (Fl : 𝔐.Flag) (e : CMType H × Fin (D.p + D.q) → R.Ω), 1 ≤ D.p + D.q → SplitComps Y → Fl.RootLines R.xdeg e → Ht.FlatUnit R
```

---

## PROOF REVIEW

All 9 newly added or rewritten Pass 3 proofs (`R09.L10`, `R09.L7`, `R09.L11`, `R09.L12`, `R09.L13`, `R09.L8`, `R09.L9`, `R11.L9`, `R11.L14`--`L17`) and updated proofs (`R11.L12`, `R11.L13`, `R11.L5b`) were checked against their Lean proof bodies. None are disguised outlines: every deep step either is proved in full on the page, reduces cleanly to classical Appendix A laws (`res:A.9.1`, `res:A.9.2`, `res:A.9.7`, `res:A.9.8`, `res:A.9.15`, `res:A.9.18`, `res:A.9.26`, `res:A.9.28`, plus the two genuinely classical Appendix A requests recorded in `P9_S6_c.closure.md`), or cites an earlier proved Part IX result (`res:P9.S8.R06a.L2`(c), acyclic). All 373 unique Lean declarations referenced in `P9_S6_c.tex` exist in `decls.sqlite`.

Findings (pre-repair severity):

1. **Statements (`R09.L7`, `R09.L11`, `R09.L12`, `R09.L13`, `R09.L8`, `R09.L9`, `R11.L12`, `R11.L13`) — `blocker` (8 statement blockers)**
   - Summarised with verbatim Lean evidence in `## STATEMENT AUDIT` above (false tensor-product bundle $\det(\Lambda_\tau)\otimes\det(\Lambda_{\bar\tau})$ instead of determinant-ratio bundle $\det(\Lambda_\tau)\otimes\det(\Lambda_{\bar\tau})^{-1}$ in `R11.L12`/`R11.L13`; omitted weight-$1$ hypothesis making `R09.L9`(ii) false for $N(g)>1$; undefined generating chart `GChart` and raw Lean `M.U` / `\mathsf x.P.\mathsf g` across `R09.L7`/`L11`/`L13`/`L8`; backwards morphism compositions `y \circ j_\Q`, `z \circ j_\Q`, `\operatorname{Spec} g \circ y'` in `R09.L11`/`L12`).
   - **Fix applied:** All 8 statements (and the Conventions paragraph) repaired in place.

2. **`res:P9.S6.R09.L11` (Proof, Step 2) — `major`**
   - **Issue:** (a) Cited `\cref{res:A.9.26}`(c) (which already assumes $L$ is relatively ample) instead of the theorem of the cube `\cref{res:A.9.7}`(a)(i) when establishing global generation of $P^{\otimes 2d}$ on $G_{O_1}$; (b) claimed without proof that a special-fibre $n$-torsion point $x \in G_k[n] \cap K(P_k)$ lifts directly to a section of $G_{O_1}$ *in the kernel of $P_{O_1}$*, omitting the cubical Weil-pairing + $n$-th-root rigidity argument of `GlobalTheory.GoodPol.eq_one_of_triv`; (c) omitted the quasi-finiteness deduction in `GlobalTheory.AmpleCrit.relAmple_of_effective` showing how trivial $n$-torsion kernel ($n \nmid 2d$) makes $P_k$ ample. Also had backwards $z_T := \operatorname{Spec} i \circ z$ in the opening paragraph.
   - **Verbatim Lean evidence:**
     ```lean
     [theorem] GlobalTheory.GoodPol.eq_one_of_triv  (Development/AbelianVarietyTheory/Proofs/ModuliProofs/EqOneOfTriv.lean:44-99)
        89|     obtain ⟨ex, -, pow, pull, -⟩ := cubWeil_basic S A L c n (Over.mk p)
        90|     obtain ⟨ζ, hζ, -⟩ := ex X Y hX hY
        94|     have h₂ := KerPair.cubWeil_of_gen hL.globalFns S A hA L c n _ x (ρk ≫ Y) hx hYk ht
        96|     have h₄ : ζ = 1 := unit_eq_one hnO (pow X Y ζ hζ).2 h₃
        97|     have h₅ := pull _ ρK X Y ζ hζ
        98|     rwa [h₄, map_one, hYy] at h₅
     ```
     ```lean
     [theorem] GlobalTheory.AmpleCrit.relAmple_of_effective  (Development/AbelianVarietyTheory/Proofs/UniformizationProofs/ExistsSecPullNeZero.lean:153-228, dom=22)
       200|   have hqf' : LocallyQuasiFinite φ'.left := by
       201|     refine GlobalTheory.T.locallyQuasiFinite_of_cubical_pow_iso_pull hcount K B' hB' ((cubeMapOf h).rigLB L hL' hr) c' (2 * k) n hn hnK hnk ...
       219|   have : IsFinite φ := IsFinite.of_isProper_of_locallyQuasiFinite φ
     ```
   - **Fix applied:** Rewrote Step 2 to cite `\cref{res:A.9.7}`(a)(i) (`SquareGenerated.exists_secs_sq_generate`), give the full Weil-pairing + $\mu_n(O_1)$ rigidity + `\cref{res:A.9.26}`(d) non-degeneracy argument (`GoodPol.eq_one_of_triv`), and state the quasi-finite/finite morphism deduction (`AmpleCrit.relAmple_of_effective`); fixed $z_T := z \circ \operatorname{Spec} i$.

3. **`res:P9.S6.R11.L12` (Proof, Steps 1 and 3) — `major`**
   - **Issue:** Step 1 repeated the false tensor product $(\bigwedge^p\mathsf b_1)\otimes(\bigwedge^q\mathsf b_2)$, and Step 3 wrote "By Step~2, $T_p\cdot F$ extends across $U_p\setminus W_\C$ to a nowhere-vanishing holomorphic chart section $H_p$, and on overlaps $H_p = (T_{p'}/T_p) H_{p'}$" — algebraically inconsistent ($T_p F / (T_{p'} F) = T_p/T_{p'}$, not $T_{p'}/T_p$!). In Lean (`gaga_rat_C` and `overlapping_analytic_charts_ratio`), $H_p = F / T_p$, which matches Step 2 ($F/(\alpha/\kappa_0)$) and satisfies $H_p = (T_{p'}/T_p) H_{p'}$.
   - **Verbatim Lean evidence:**
     ```lean
     [theorem] GlobalTheory.T.overlapping_analytic_charts_ratio  (Development/AutomorphicSpectrum/Proofs/GeometryProofs/OverlappingAnalyticChartsRatioStatement.lean:21-23, dom=2)
         21| theorem _root_.GlobalTheory.T.overlapping_analytic_charts_ratio : ... HChart s ξ W U F T B Y H → HChart s ξ W U' F T' B' Y' H' → ... ValAt ξ (Y b₁) (T' / T) r → H b₁ = r * H' b₂
     ```
   - **Fix applied:** Fixed Step 1 to $(\bigwedge^p\mathsf b_1)\otimes(\bigwedge^q\mathsf b_2)^{-1}$ and Step 3 to "$F / T_p$ extends across $U_p\setminus W_\C$ to $H_p$". Also updated `R11.L13`'s proof to write the ratio generator $\mathsf a_Z \otimes \mathsf b_Z^{-1}$ consistently.

4. **`res:P9.S6.R11.L9` (Statement DEVIATION & Proof Steps 1, 6) — `major`**
   - **Issue:** Statement omitted $\mathsf n_{\mathrm{FU}} \ge 1$, the mod-$M'$ maps $t_i$, and the constant-characteristic theta-frame clause; Step 1 used an unbound integer $N$ ("coprime to $N$"); Step 6 attributed closedness of the characteristic fibres to holomorphicity rather than continuity on limits (`exists_fibreFrame_of_mem_closure`) followed by slicewise holomorphicity of the quotient.
   - **Verbatim Lean evidence:**
     ```lean
     [theorem] GlobalTheory.SimMult.exists_sim_trivial_of_mult  (Development/AbelianVarietyTheory/Proofs/ModuliProofs/ExistsSimTrivialOfMult.lean:379-448, dom=1)
        380| ... ∀ (E : Type) ... (l : Level H) (N : ℕ) (ν : ℤ), 0 < N → IsCoprime ν (N : ℤ) → (l.A : ℤ) ∣ ν - 1 → ∃ g : Sim D, ...

     [theorem] GlobalTheory.ThetaFamily.exists_thetaFrame_of_preconnected  (Development/AbelianVarietyTheory/Proofs/ModuliProofs/ExistsThetaFrameOfPreconnected.lean:56-167, dom=11)
        147|   have const := eq_of_finite_of_closed_fibres hc fin c ...
        153|       have r := exists_fibreFrame_of_mem_closure ...
     ```
   - **Fix applied:** Repaired the statement, bound $N \ge 1$ in Step 1, and sharpened Step 6 to match Lean.

5. **`res:P9.S6.R09.L12` (Proof) — `major`**
   - **Issue:** Repeated the backwards morphism composition $\operatorname{Spec}(g_2\circ g_1)\circ y'$ at the end of the proof.
   - **Fix applied:** Corrected to $y' \circ \operatorname{Spec}(g_2\circ g_1)$.

6. **`res:P9.S6.R11.L5b` (Statement DEVIATION) — `major`**
   - **Issue:** Omitted specifying that $Y$ is a model over $\cO_F$ (`Model Xo c (algebraMap (𝓞 c.F) c.F)`). Also verified the proof's claim "$k = 1$" against `GlobalTheory.CompanionTheory.Ar.Ht.FlatGen.flat_unit_of_root_lines` line 261 (`refine ⟨1, d₁ / d₂ / ∏ i, e (τ, i), c', one_pos, ?_, ?_⟩`), which is exact!
   - **Fix applied:** Explicitly specified "$Y$ a model of $X_o(l)$ over $\cO_F$".

7. **`res:P9.S6.R11.L14` (Proof, Step 4) — `minor`**
   - **Issue:** Cited `torsion_periods_finite_quotient` for $T_N$ and "counting modulo $N$" without stating the semi-abelian Weil-radical origin of $T_N$ ($\abs{T_0[N]} = N^d$, $\abs{G_{\mathcal C,0}[N]} = N^{2\mathsf g_{\mathcal C}-d}$) and the mod-$N$ annihilator comparison forcing $W^\perp \subseteq W + N\Lambda_i$ for all $N \ge 1$.
   - **Fix applied:** Added the two explanatory clauses in Step 4.

8. **`res:P9.S6.R09.Rem` (Declaration count) — `minor`**
   - **Issue:** Listed `GlobalTheory.Ex.arcFam` with `dom = 925` instead of `922` (`arcFam_closed` has `dom = 925`, `Ex.arcFam` has `dom = 922`).
   - **Fix applied:** Corrected `925` to `922`.

---

## LEDGER REMARKS

- **`res:P9.S6.R09.Rem`** (only remaining Ledger remark in `P9_S6_c.tex`): Remains open because inside `PositivityTheory.HtPt.Kftwo.key_integral`, while the unit theorem on integral models (`GlobalTheory.T.thetaKeyScalar_isUnit_on_integralModels` = `GlobalTheory.KeyUnitModels.keyUnitOnModels`) is now proved unconditionally from Appendix A laws in `res:P9.S6.R09.L7`--`L13`, the single global moduli-system construction `GlobalTheory.partI_closed` (via `GlobalTheory.partI_of_semistableReduction`: `modelsSt_of_semistableReduction` [`exists_fullLevelAmpleModel_of_semistableReduction`, 1,160 dom; `exists_localModelSystems_ampleFrames`, 137], `arcFam_closed` [`Ex.arcFam`, 922], `modelSystems_jointProperties_of_laws`, 171; ~2,450 dominated declarations in all) is genuinely not yet proved on the page. Verified all listed Lean entry points and `dom` counts against `decls.sqlite`.
- **`res:P9.S6.R11.Rem`**: Properly converted to a 1-sentence `[Note]` remark (label retained; no dangling references in `P9_S7_d.tex`, `P16_S13_a.tex`, or any other file). No Ledger items remain for `P9.S6.R11`.

---

## CHANGED OR ADDED RESULTS

- `res:P9.S6.R09.L10`
- `res:P9.S6.R09.L7`
- `res:P9.S6.R09.L11`
- `res:P9.S6.R09.L12`
- `res:P9.S6.R09.L13`
- `res:P9.S6.R09.L8`
- `res:P9.S6.R09.L9`
- `res:P9.S6.R09.Rem`
- `res:P9.S6.R11.L9`
- `res:P9.S6.R11.L14`
- `res:P9.S6.R11.L15`
- `res:P9.S6.R11.L16`
- `res:P9.S6.R11.L17`
- `res:P9.S6.R11.L12`
- `res:P9.S6.R11.L13`
- `res:P9.S6.R11.L5b`
- `res:P9.S6.R11.Rem`

---

## CHANGED BY THE REFEREE

- `res:P9.S6.R09.L7`
- `res:P9.S6.R09.L11`
- `res:P9.S6.R09.L12`
- `res:P9.S6.R09.L13`
- `res:P9.S6.R09.L8`
- `res:P9.S6.R09.L9`
- `res:P9.S6.R11.L9`
- `res:P9.S6.R11.L12`
- `res:P9.S6.R11.L13`
- `res:P9.S6.R11.L5b`

---

## REQUESTS TO OTHER FILES

- Confirm the two Appendix A requests recorded in `P9_S6_c.closure.md` (converse Raynaud--Mumford complete-DVR semi-abelian uniformisation `GlobalTheory.LN.uDvrSt_holds` and Bochner--Martin biholomorphicity `GlobalTheory.InjHol.bijective_fderiv_of_injOn`), plus `P16_S13_a.tex` / `P16_S15.tex` summary table regeneration reflecting that `res:P9.S6.R11.Rem` is closed (`[Note]`) and `res:P9.S6.R09.Rem` isolates only `GlobalTheory.partI_closed`. (Note: `P9_S7_d.tex` line 385 already references `res:P9.S6.R11.Rem` without a sub-item, so no dangling sub-item exists.)
