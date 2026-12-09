# Pass 3 Referee Report — `P6_S7_d`

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P6.S7.R21.L11` | `GlobalTheory.SplitLinear.om_model_of_base` | `EXACT` | None. Every hypothesis (`IsWeilDatumO`, `IsSelfDualC`, $e^2=e$, `infPart = 0`, `IsThetaFunO`, `IsPlaceModel` with constant $1$, `IsSBHalf`, `actO S T g⁻¹ h⁻¹ x = h⁻¹ x g`) and conclusion match the unfolded Lean signature. | None (statement unchanged). |
| `res:P6.S7.R21.L12` | `GlobalTheory.T.weilLatticeVacuum_eq_prod_splitPlace_factors` | `EXACT` | None. Matches `IsWeilDatumO`, `IsSelfDualC`, `IsIdemAt`, pairwise distinct places of $F$ below $P$, `CharUnramAt` off $P$, finite lattice stabilisers, `IsThetaFunO`, `IsLatVac` (explicitly unfolded), and `splitFacO χS χT (detIdl e_w S g) (detIdl e_w T h) = χ_T(\det_{e_w}(g))^{-1} χ_S(\det_{e_w}(h))`. | None (statement unchanged). |
| `res:P6.S7.R21.L13` | `GlobalTheory.T.splitThetaGrid_isAdmissible_flipTensor` | `EXACT` | None. Part (a) matches `splitThetaGrid_isAdmissible_flipTensor` (`e ≥ 1`, `HasConductor ψ`, `IsUnif ϖ`, `CondLE`, `PassesThrough`, open subgroup of `GL(O_k)` at every vertex `X ∈ N^2`, `IsAdmissible` of depth `e`). Part (b) matches sequential application (`TopLevelInv.isAdmissible_flips` + `FirstRowEndLaw.flips_law`). | None (statement unchanged). |
| `res:P6.S7.R21.L14` | `GlobalTheory.T.flatTensor_moveArguments_lastRow_vertex` | `EXACT` | None. Part (a) matches `flatTensor_moveArguments_lastRow_vertex` (`s ≥ 1`, `j ∈ N`, `j+1 < m`, `|det κ| = 1`, `v ∈ symN_k`, `toFrame_{j+1}(g) = v diag(κ,1)`, `colMove_j`); part (b) matches `TopZeroFirst.flatTensor_moveEnd` (`m ≥ 2`). Bochner non-integrable $=0$ convention is stated explicitly in the recall paragraph at line 762. | None (statement unchanged). |
| `res:P6.S7.R21.L15` | `GlobalTheory.TopLevelInv.datum_colMove` | `DEVIATION` | Parts (a) and (c) wrote `$j+1<m$` without explicitly binding `$j\in\N$` (for $j=-1$, vertices $(m,0)$ and $(0,m)$ are boundary vertices excluded from `datum_colMove` / `flat_move`); part (d) referenced `$x$` without quantifying `$x\in\mathrm{ColArgs}(\Gamma)$`. | Bound `$j\in\N$` explicitly in (a) and (c), and bound `$x,x'\in\mathrm{ColArgs}(\Gamma)$` in (d). |
| `res:P6.S7.R21.L16` | `GlobalTheory.T.expansion_product_invariant_inner_vertex_level` | `DEVIATION` | Parts (a) and (c) wrote `($j+1<m$)` without binding `$j\in\N$` (taking $j=-1$ in (c) would give $V_{0,m}$, where `(PI_X)` fails without the level character $\chi_t$ of `res:P6.S7.R21.L17`). | Changed `($j+1<m$)` to `($j\in\N$, $j+1<m$)` in (a) and (c). |
| `res:P6.S7.R21.L17` | `GlobalTheory.T.twist_first_coefficient_law` | `EXACT` | Correctly proved stronger form: `twist_first_coefficient_law` takes `SumOKK` alongside `ThetaLocalInputs`, and the proof immediately discharges `SumOKK` via `res:P6.S6.R10c`~(a) (`GlobalTheory.T.sumOKK_of_theta_local_inputs`). All other hypotheses and conclusion match verbatim. | None (statement unchanged). |
| `res:P6.S7.R21.L5` | `GlobalTheory.T.normalisedKernelExpansionSum_levelInvariant` | `EXACT` | None. Statement was unchanged in Pass 3; matches `normalisedKernelExpansionSum_levelInvariant` for (a)--(d) and `FirstRowLaw.first_row_invariant_under_twist` for (e). | None (statement unchanged). |

### Verbatim `rhq.py` evidence for `DEVIATION` results

#### `res:P6.S7.R21.L15`

```lean
[theorem] GlobalTheory.TopLevelInv.datum_colMove  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/UnfoldingExpansionProductFunctionLocalInvariant.lean:72-108, dom=68)
    72| theorem datum_colMove (hs : 1 ≤ Γ.s) (ψ : AddChar k Circle) (ν : Measure k) [ν.IsAddHaarMeasure] {J : Γ.Level} (keep : Bool)
    73|     (ρ : Reps hs J) {F : Γ.Args → ℂ} (hF : Γ.IsAdmissible .one (oppositePath Γ.m) J F) (β : Cosets hs J) {j : ℕ}
    74|     (hj : j + 1 < Γ.m) (hJ : J (Γ.m, j + 1) ≤ KO k _) {κ : GL (Fin (topRank Γ (j + 1))) k}
    75|     (hκ : κ ∈ (unfTerm ψ ν keep ρ F β).pr (j + 1) j.succ_pos hj) (x : ColArgs Γ) (y : RowArgs Γ) :
    76|     (Γ.mu (j + 1) (gdet κ) : ℂ) * (((Γ.mu (j + 1 + 1) (gdet κ))⁻¹ : ℂˣ) : ℂ) *
    77|       (unfTerm ψ ν keep ρ F β).datum (colMove j κ x) y = (unfTerm ψ ν keep ρ F β).datum x y
        (declaration spans 36 lines)
```

```lean
[theorem] GlobalTheory.FlatRowMove.flat_move  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/TermDatumRowMoveLevelEdgeFactors.lean:64-84, dom=3)
    64| theorem flat_move (G : Grid k) (hs : 1 ≤ G.s) (ψ : AddChar k Circle) (ν : Measure k) (keep : Bool)
    65|     (g : G.VertexGroup) (T : G.Args → ℂ) {j : ℕ} (hj : j + 1 < G.m) (κ : GL (Fin (G.rank (j + 1, G.m))) k)
    66|     (hg : g (j + 1, G.m) = 1)
    67|     (hT : G.pathAct .one (oppositePath G.m) (Pi.mulSingle (j + 1, G.m) κ) T = T) (x : ColArgs G) (y : RowArgs G) :
    68|     ((oppositePath G.m).map (G.edgeFactor .one (Pi.mulSingle (j + 1, G.m) κ))).prod *
    69|       flatTensor hs ψ ν (GlobalTheory.FunObj.moved G keep g T) x
    70|         (Function.update (Function.update y j (y j * κ.val)) (j + 1) (κ⁻¹.val * y (j + 1))) =
    71|       flatTensor hs ψ ν (GlobalTheory.FunObj.moved G keep g T) x y
        (declaration spans 20 lines)
```

```lean
[theorem] GlobalTheory.LastVertexLoc.datum_moved  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExpansionSumProdLastVertexMovedEq.lean:148-185, dom=4)
   148| theorem datum_moved (hs : 1 ≤ Γ.s) (ψ : AddChar k Circle) (ν : Measure k) {J : Γ.Level} (keep : Bool)
   149|     (ρ : Reps hs J) {F : Γ.Args → ℂ} (hF : Γ.IsAdmissible .one (oppositePath Γ.m) J F) (β : Cosets hs J) {j : ℕ}
   150|     (hj : j + 1 = Γ.m) (hJ : J (Γ.m, Γ.m) ≤ KO k _) {κ : GL (Fin (Γ.rank (Γ.m, Γ.m))) k} (hκ : κ ∈ J (Γ.m, Γ.m))
   151|     {x x' : ColArgs Γ} {y y' : RowArgs Γ} (hx : ColMoved hs hj κ x x') (hy : RowMoved hj κ y y') (h0 : y Γ.m = 0) :
   152|     (Γ.mu Γ.m (gdet κ) : ℂ) * (((Γ.chi 1 (gdet κ))⁻¹ : ℂˣ) : ℂ) *
   153|       (unfTerm ψ ν keep ρ F β).datum x' y' = (unfTerm ψ ν keep ρ F β).datum x y
        (declaration spans 37 lines)
```

#### `res:P6.S7.R21.L16`

```lean
[theorem] GlobalTheory.T.expansion_product_invariant_inner_vertex_level  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExpansionProductInvariantInnerVertexLevelStatement.lean:9-20, dom=315)
     9| theorem _root_.GlobalTheory.T.expansion_product_invariant_inner_vertex_level : ∀ {D : D7} {T : Type} {L : LevCh D T} {sc : Consts} {G : GridData L sc} {W : G.Weil} {U : Set T} (S : GridChoice W U) {t : T}
    10|     {Φ : G.Datum} {β : CosFam G t} {τ : PureDat G t →₀ ℂ} {μ₀ : T},
    11|     L.Is μ₀ → (Nat.Coprime D.host.pde (D.host.QS * D.host.q) ∧ Nat.Coprime D.host.pde' (D.host.QS * D.host.q)) → (∀ P ∈ L.Q t, ((Ideal.absNorm D.host.ccK : ℕ) : 𝓞 D.host.E) ∉ P.asIdeal) → t ∈ U → β ∈ S.supp t Φ → S.IsExpansion t Φ β τ →
    12|     (∀ d ∈ τ.support, (∀ j, S.Z.HasVec (d.1 j)) ∧ ∀ i, S.Z.HasVec (d.2 i)) →
    13|     ∀ (j : ℕ) (hj : j + 1 < D.R.m) (k : FinPt G (.top (j + 1))), finG (G.V (.top (j + 1))) k ∈ S.levTop t Φ β (j + 1) hj →
    14|     ∀ (w : ∀ j' : Fin D.R.m, WO (G.pS (.top t j' : Pair T)) (G.pT (.top t j' : Pair T)))
    15|       (z : ∀ i : Fin D.R.m, WO (G.pS (.chi i D.R.m : Pair T)) (G.pT (.chi i D.R.m : Pair T))),
    16|       (τ.sum fun d a => a * (∏ j', movedCol S d j hj ((S.N.u (.top (j + 1)))⁻¹ * k * S.N.u (.top (j + 1))) j' (w j')) *
    17|           ∏ i, S.Z.vec (d.2 i) (z i)) =
    18|         τ.sum fun d a => a * (∏ j', S.Z.vec (d.1 j') (w j')) * ∏ i, S.Z.vec (d.2 i) (z i)
        (declaration spans 11 lines)
```

```lean
[theorem] GlobalTheory.T.expansionTensorSum_invariant_gridRowLevel  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExpansionTensorSumInvariantGridRowLevelStatement.lean:10-13, dom=55)
    10| theorem _root_.GlobalTheory.T.expansionTensorSum_invariant_gridRowLevel : ∀ {D : D7} {T : Type} {L : LevCh D T} {sc : Consts} {G : GridData L sc} {W : G.Weil} {U : Set T} (S : GridChoice W U) {t : T} {Φ : G.Datum} {β : CosFam G t} {τ : PureDat G t →₀ ℂ} {μ₀ : T},
    11|     L.Is μ₀ → (Nat.Coprime D.host.pde (D.host.QS * D.host.q) ∧ Nat.Coprime D.host.pde' (D.host.QS * D.host.q)) → (∀ P ∈ L.Q t, ((Ideal.absNorm D.host.ccK : ℕ) : 𝓞 D.host.E) ∉ P.asIdeal) → t ∈ U → β ∈ S.supp t Φ → S.IsExpansion t Φ β τ → (∀ d ∈ τ.support, (∀ j, S.Z.HasVec (d.1 j)) ∧ ∀ i, S.Z.HasVec (d.2 i)) → ∀ (j : ℕ) (hj : j + 1 < D.R.m) (k : FinPt G (.grid (j + 1) D.R.m)), finG (G.V (.grid (j + 1) D.R.m)) k ∈ S.levRow t (j + 1) hj.le → ∀ z : ∀ a, WO (G.pS (positionPair t D.R.m a)) (G.pT (positionPair t D.R.m a)), (τ.sum fun d c => c * ∏ a, moveV S j hj k (vecOf S d) a (z a)) = τ.sum fun d c => c * ∏ a, vecOf S d a (z a)
        (declaration spans 3 lines)
```

## PROOF REVIEW

All proofs added or rewritten in Pass 3 (`res:P6.S7.R21.L11`--`L17`, `res:P6.S7.R21.L5`) are genuine mathematical arguments matching the Lean proof bodies (0 disguised outlines, 0 blockers). All 90 `\LeanRef`s and 66 `\Lean`-line names in lines 746--1105 exist in `decls.sqlite`, all 24 `\cref` targets exist in `P6_S7_d.tex` or `label_index.tsv`, and zero references to the removed `res:P6.S7.R21.Ledger` dangle in non-generated section files. Six issues (3 `major`, 3 `minor`) were identified and repaired in place:

### P1 — `res:P6.S7.R21.L11` (proof) — **major**
- **Issue**: The closer defined the wave as $w_{x,y}(z)=\psi(\langle z,y\rangle)\,\mathbf 1_{\Lambda_e}(z+x)$ (omitting $+x$ in the character argument) and wrote $w_{x,y}((g,h)^{-1}\cdot z)=\psi(\langle z,(g,h)\cdot y\rangle)\,\mathbf 1_{\Lambda_e}((g,h)^{-1}\cdot(z+(g,h)\cdot x))$, then claimed $T_m(w_{x,y})=\mathrm H(x)\mathrm H(y)f_0$ and $\mathrm H((g,h)\cdot x)\mathrm H((g,h)\cdot y)T_m(\mathbf 1_{\Lambda_e}\circ(g,h)^{-1})=T_m(w_{x,y}\circ(g,h)^{-1})$. Because translating $z\mapsto z+x$ shifts the character factor as well, both identities are off by the phase factor $\psi(B(x,y))$. In addition, $\langle\cdot,\cdot\rangle$ in `res:P6.S3.R01`~(8) denotes the half-form `symplOH`, whereas `IsPlaceModel` uses the full alternating form `symplO`, and the justification that $\mathrm H(y)f_0$ is a theta function (needed for the first application of Heisenberg intertwining) was omitted.
- **Verbatim Lean evidence**:
```lean
[theorem] GlobalTheory.SchrodSubst.placeModel_wave  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/WeilRepSchrodingerModelHalfSubstitution.lean:45-62, dom=2)
    45| theorem placeModel_wave {ψ : AddChar (AF D.host.F) ℂ} {e : AE D} {Λ : AddSubgroup (WO S T)}
    46|     (hLL' : ∀ u ∈ Λ ⊓ half S T e, ∀ y ∈ Λ ⊓ half S T (cA D e), ψ (symplO S T u y) = 1)
    47|     (hden : ∀ y ∈ half S T (cA D e), ∃ k : ℕ, 0 < k ∧ k • y ∈ Λ)
    48|     {f₀ : WO S T → ℂ} {T₁ : (WO S T → ℂ) →ₗ[ℂ] (WO S T → ℂ)}
    49|     (h₁ : IsPlaceModel ψ (symplO S T) (heisO ψ S T) e Λ 1 f₀ T₁) {x y : WO S T} (hx : IsHalf e x)
    50|     (hy' : IsHalf (cA D e) y) :
    51|     T₁ (wave (fun x y : WO S T => ψ (symplO S T x y)) (Λ ⊓ half S T e) x y) =
    52|       heisO ψ S T x (heisO ψ S T y f₀) := by
    53|   obtain ⟨m, hm, hmy⟩ := hden y ((GlobalTheory.PlaceModel.isHalf_iff S T).1 hy')
    54|   have hΦ0 : IsSBHalf e Λ (halfInd e Λ) := GlobalTheory.isSBHalf_halfInd e Λ
    55|   have hΨ := isSBHalf_psi_mul_halfInd hLL' ((GlobalTheory.PlaceModel.isHalf_iff S T).1 hy') hm hmy
    56|   have hwave : wave (fun x y : WO S T => ψ (symplO S T x y)) (Λ ⊓ half S T e) x y =
    57|       fun t => ψ (symplO S T (t + x) y) * halfInd e Λ (t + x) := by
    58|     funext t
    59|     simp only [GlobalTheory.PlaceModel.wave, GlobalTheory.PlaceModel.halfInd_eq_ind]
    60|   have hvac : T₁ (halfInd e Λ) = f₀ := by simpa using h₁.vac
    61|   rw [hwave, h₁.trans _ hΨ x hx, h₁.modul _ hΦ0 y hy', hvac]
```
```lean
[theorem] GlobalTheory.SplitLinear.wave_act  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/OmEqSumLattice.lean:76-83, dom=1)
    76| theorem wave_act (e : AE D) (Λ : AddSubgroup (WO S T)) (g : GA D S) (h : GA D T) (x y : WO S T) :
    77|     (fun t => wave (fun x y : WO S T => ψ (symplO S T x y)) (Λ ⊓ half S T e) x y (actO S T g⁻¹ h⁻¹ t)) =
    78|       fun t => (fun t => ψ (symplO S T t (actO S T g h y)) * halfInd e Λ (actO S T g⁻¹ h⁻¹ t)) (t + actO S T g h x) := by
    79|   funext t
    80|   beta_reduce
    81|   rw [← symplO_actO S T g⁻¹ h⁻¹, act_add, actO_inv_actO, actO_inv_actO, halfInd_eq_ind]
    82|   rfl
```
- **Fix applied**: Named the full alternating form $B(u,v)=\operatorname{tr}_{\A_E/\A}(\xi_0\,\mathrm h(u,v))$ explicitly (noting it is twice the half-form of `res:P6.S3.R01`~(8)); corrected $w_{x,y}(z)=\psi(B(z+x,y))\,\mathbf 1_{\Lambda_e}(z+x)$ and $w_{x,y}((g,h)^{-1}\cdot z)=\psi(B(z+(g,h)\cdot x,(g,h)\cdot y))\,\mathbf 1_{\Lambda_e}((g,h)^{-1}\cdot(z+(g,h)\cdot x))$; noted that $\mathrm H(y)f_0$ is a theta function because $y\in\bar eW$ has zero archimedean component.

### P2 — `res:P6.S7.R21.L13` (proof, Step 1) — **major**
- **Issue**: In Step 1 (row-block equivariance of $\mathcal A$), the closer wrote: "For $Z=X_\sigma(h^{\mathsf T})^{-1}$, left multiplication by $u^{\mathsf T}$ replaces $h$ by $h_1=h\,\operatorname{diag}(u^{-1},1)$ (in the splitting $\sigma$), which fixes $Y_\sigma h$." The multiplication order is backwards: right multiplication by $\operatorname{diag}(u^{-1},1)$ does not fix $Y_\sigma h$ and does not produce $u^{\mathsf T}Z$. Left multiplication $h_1=\operatorname{diag}(u^{-1},1)\,h$ is required, giving $Y_\sigma h_1=Y_\sigma h$ and $X_\sigma(h_1^{\mathsf T})^{-1}=X_\sigma\operatorname{diag}(u^{\mathsf T},1)(h^{\mathsf T})^{-1}=u^{\mathsf T}Z$.
- **Verbatim Lean evidence**:
```lean
[theorem] GlobalTheory.FFunLeftInv.fFun_transpose_mul_of_mem_KO  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/FrameTestFunctionTransposeIntegralGLMulEqChar.lean:11-45, dom=1)
    11| theorem fFun_transpose_mul_of_mem_KO : ∀ {k : Type} [Field k] [ValuativeRel k] [TopologicalSpace k] [IsNonarchimedeanLocalField k] [MeasurableSpace k] [BorelSpace k] {A A' D : Type} [Fintype A] [DecidableEq A] [Fintype A'] [DecidableEq A'] [Fintype D] [DecidableEq D]
    12|     (μ : Measure (GL A' k)) [μ.IsHaarMeasure] (σ : A ⊕ A' ≃ D) (ν : kˣ →* ℂˣ) (Ψ : Matrix A' D k → ℂ) (u : GL A k), u ∈ KO k A → ∀ h : GL D k,
    13|       (ν (gdet u) : ℂ) * fFun μ σ ν Ψ (u.valᵀ * (X0 k σ * (invT h).val)) = fFun μ σ ν Ψ (X0 k σ * (invT h).val) := by
    14|   intro k _ _ _ _ _ _ A A' D _ _ _ _ _ _ μ _ σ ν Ψ u hu h
    15|   classical
    16|   let P : Matrix A A k → Matrix D D k := fun X => (fromBlocks X 0 0 (1 : Matrix A' A' k)).submatrix σ.symm σ.symm
    17|   have hP : ∀ X Y, P X * P Y = P (X * Y) := fun X Y => by
    18|     simp only [P, Matrix.submatrix_mul_equiv, fromBlocks_multiply]; simp
    19|   have hP1 : P 1 = 1 := by simp [P, fromBlocks_one]
    20|   let m : GL D k := ⟨P u.valᵀ, P (u⁻¹).valᵀ, by rw [hP, ← transpose_mul, Units.inv_mul, transpose_one, hP1],
    21|     by rw [hP, ← transpose_mul, Units.mul_inv, transpose_one, hP1]⟩
    22|   set h' : GL D k := invT m * h with hh'
    23|   have e1 : u.valᵀ * (X0 k σ * (invT h).val) = X0 k σ * (invT h').val := by
    24|     rw [hh', map_mul, invT_invT, Units.val_mul, ← Matrix.mul_assoc, ← Matrix.mul_assoc]
    25|     congr 1
    26|     ext i j
    27|     rw [frameMatrixFirstColumnBlock_mul_apply]
    28|     obtain ⟨j | j, rfl⟩ := σ.surjective j <;> simp [m, P, X0, Matrix.mul_apply, eq_comm]
    29|   have e2 : Y0 k σ * h'.val = Y0 k σ * h.val := by
    30|     rw [hh', Units.val_mul, ← Matrix.mul_assoc]
    31|     congr 1
    32|     ext i j
    33|     rw [invT_val]
    34|     obtain ⟨j | j, rfl⟩ := σ.surjective j <;> simp [m, P, Y0, Matrix.mul_apply, one_apply, eq_comm]
```
- **Fix applied**: Replaced $h_1=h\,\operatorname{diag}(u^{-1},1)$ with $h_1=\operatorname{diag}(u^{-1},1)\,h$.

### P3 — `res:P6.S7.R21.L16` (proof preamble) and `res:P6.S7.R21.L17` (proof) — **major**
- **Issue**: In the preamble of the proof of `res:P6.S7.R21.L16`, the closer claimed that at every $w\in\mathrm{loc}(t)$, $\mathrm{givenStage}_{t,w}$ is admissible of depth $d_w$ and $\nu_{i,j}$ has conductor at most $\varpi_w^{d_w}$, and invoked `res:P6.S7.R21.L13`~(a). For every twist place $w\in\mathcal Q_t\smallsetminus W_0$, however, $d_w=\mathrm{cosExp}_G(w)=0$, which violates the hypothesis $e\ge 1$ of `res:P6.S7.R21.L13`~(a), and $\xi_{t,w}$ is ramified of conductor $\varpi_w^1$ (not $\varpi_w^0$). Lean uses `depthAt G w = max (cosExp G w) 1 ≥ 1` throughout `givenStage_isAdmissible` and `isAdmissible_Tflip`.
- **Verbatim Lean evidence**:
```lean
[def] GlobalTheory.FunObj.cosExp  (Development/AbelianVarietyTheory/Definitions/Divisors/ExistsGivenStageEqOne.lean:118-119, dom=1)
   118| def cosExp (G : GridData L sc) (w : Pl D.host.E) : ℕ := if w ∈ G.pl.W0 then G.pl.depth sc (w.under (𝓞 D.host.F)) else 0
```
```lean
[def] GlobalTheory.FunObj.depthAt  (Development/AbelianVarietyTheory/Definitions/Divisors/ExistsGivenStageEqOne.lean:120-121, dom=1)
   120| def depthAt (G : GridData L sc) (w : Pl D.host.E) : ℕ := max (cosExp G w) 1
```
```lean
[theorem] GlobalTheory.FunObj.GivenAdm.givenStage_isAdmissible  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/UnderMemAndPlaceAboveEqOfMem.lean:516-522, dom=11)
   516| theorem givenStage_isAdmissible {D : D7} {T : Type} {L : LevCh D T} {sc : Consts} {μ₀ : T} (hL : L.Is μ₀)
   517|     {G : GridData L sc} (B : Frames G) (t : T) (Φ : G.Datum) {w : Pl D.host.E} (hw : w ∈ locPl G t) :
   518|     (givenStage t w B Φ).IsAdmissible .one (unifAt w) (depthAt G w)
        (declaration spans 6 lines)
```
- **Fix applied**: Defined $e_w=\max(d_w,1)\ge 1$ ($d_w$ for $w\in W_0$, $1$ for $w\in\mathcal Q_t\smallsetminus W_0$) in the proof of `res:P6.S7.R21.L16` and stated admissibility of $\mathrm{givenStage}_{t,w}$, the conductor bound $\varpi_w^{e_w}$, and the invocation of `res:P6.S7.R21.L13`~(a) at depth $e_w$; also noted `at depth $e_w=\max(d_w,1)\ge 1$` when invoking `res:P6.S7.R21.L13`~(b) in `res:P6.S7.R21.L17`.

### P4 — `res:P6.S7.R21.L12` (proof) — **minor**
- **Issue**: In the inductive step, the closer stepped straight from the splitting law of `res:P6.S3.R01`~(8) (which is a law on $\bar e_w$-Heisenberg-invariant linear functionals) to the vector equation $\omega(g_v,h_v)f=r\,\chi_T(\det_{e_w}(g))^{-1}\chi_S(\det_{e_w}(h))\,f$, citing `GlobalTheory.SplitHecke.om_eq_smul_sum` without explaining the separation step (`GlobalTheory.SplitHecke.exists_invariant_form'`) that turns the functional identity into a vector identity. In the base case, the phrasing "the subgroup generated by the single-place components is dense in the finite points" was slightly loose compared to `GlobalTheory.LevelClosure.mem_of_isClosed`.
- **Verbatim Lean evidence**:
```lean
[theorem] GlobalTheory.SplitHecke.exists_invariant_form'  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/ExistsInvariantForm.lean:129-181, dom=2)
   129| theorem exists_invariant_form' {Λ : AddSubgroup (WO S T)} {e : AE D} (he : IsSplitIdem D e)
   130|     (hd : ∀ y, IsHalf e y → y ∉ Λ → ∃ l ∈ Λ, IsHalf (cA D e) l ∧ ψ (symplO S T l y) ≠ 1)
   131|     {f : WO S T → ℂ} (hf0 : f ≠ 0) (hf1 : ∀ u ∈ Λ, IsHalf e u → heisO ψ S T u f = f)
   132|     (hf2 : ∀ u ∈ Λ, IsHalf (cA D e) u → heisO ψ S T u f = f) :
   133|     ∃ ℓ : (WO S T → ℂ) →ₗ[ℂ] ℂ, ℓ f ≠ 0 ∧
   134|       ∀ y, IsHalf e y → ∀ φ, IsThetaFunO ψ S T φ → ℓ (heisO ψ S T y φ) = ℓ φ
        (declaration spans 52 lines)
```
```lean
[theorem] GlobalTheory.LevelClosure.mem_of_isClosed  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/EvalVCutIdemOfNotMem.lean:133-138, dom=7)
   133| theorem mem_of_isClosed {H : Subgroup (GAd σ J)} (hH : IsClosed (H : Set (GAd σ J))) {g : GAd σ J}
   134|     (hg : g ∈ finPts σ J) (h : ∀ v, emb σ J v (proj σ J v g) ∈ H) : g ∈ H
        (declaration spans 5 lines)
```
- **Fix applied**: Added the three-sentence separation argument for $\Delta=\omega(g_v,h_v)f-r\,\chi_T(\det_{e_w}(g))^{-1}\chi_S(\det_{e_w}(h))\,f$ (citing `GlobalTheory.SplitHecke.exists_invariant_form'` alongside `om_eq_smul_sum`) and tightened the base-case closure sentence to "every finite point lies in the closure of the subgroup generated by its single-place components."

### P5 — `res:P6.S7.R21.L16` (proof, parts (a) and (b)) — **minor**
- **Issue**: In (b), writing $\kappa_w\equiv 1\pmod{\varpi_w^{d_w}}$ with $d_w=0$ for $w\notin W_0$ omitted stating $\kappa_w\in\GL_{n_0}(\cO_w)$ (needed for integrality and $u_w\in J_{t,w}(m,0)$). In (a), passing from $\mathbf 1_{\Lambda_e}\circ(1,g_\varepsilon)^{-1}$ to $\mathbf 1_{\Lambda_e}\circ(1,g)^{-1}$ omitted the one-clause justification that $g_{1-\varepsilon}$ acts trivially on $eW$.
- **Fix applied**: Added `lies in $\GL_{n_0}(\cO_w)$` in (b) and `noting that $g_{1-\varepsilon}$ acts trivially on $eW$` in (a).

### P6 — `res:P6.S7.R21.L15` and `res:P6.S7.R21.L16` (statements) — **minor**
- **Issue**: Omitted explicit $j\in\N$ bounds in `res:P6.S7.R21.L15`~(a),(c) and `res:P6.S7.R21.L16`~(a),(c), and left $x\in\mathrm{ColArgs}(\Gamma)$ unbound in `res:P6.S7.R21.L15`~(d). (Verbatim Lean evidence above under `## STATEMENT AUDIT`.)
- **Fix applied**: Added explicit quantifiers in both statements.

## LEDGER REMARKS

none

## CHANGED OR ADDED RESULTS

- `res:P6.S7.R21.L11` (added in Pass 3; proof repaired by referee)
- `res:P6.S7.R21.L12` (added in Pass 3; proof repaired by referee)
- `res:P6.S7.R21.L13` (added in Pass 3; proof repaired by referee)
- `res:P6.S7.R21.L14` (added in Pass 3)
- `res:P6.S7.R21.L15` (added in Pass 3; statement repaired by referee)
- `res:P6.S7.R21.L16` (added in Pass 3; statement and proof repaired by referee)
- `res:P6.S7.R21.L17` (added in Pass 3; proof clarified by referee)
- `res:P6.S7.R21.L5` (proof rewritten in Pass 3; statement unchanged; former `res:P6.S7.R21.Ledger` removed)

## CHANGED BY THE REFEREE

res:P6.S7.R21.L15
res:P6.S7.R21.L16

## REQUESTS TO OTHER FILES

none
