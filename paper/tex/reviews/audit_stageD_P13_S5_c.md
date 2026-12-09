# Stage D Blind Audit — `P13_S5_c` (`W2D12_a` Unchecked Rows #30 and #33)

- **Section file**: `E:/Riemann Hypothesis/paper/tex/sections/P13_S5_c.tex`
- **Source of truth**: read-only Lean 4 archive at `E:/Riemann Hypothesis/lean-archive/lean/src`
- **Blind unfolding archive**: `E:/Riemann Hypothesis/paper/tex/build/scratch_stageD_P13_S5_c/blind_lean_notes.md` (written strictly before reading `P13_S5_c.tex` or `audit_W2D12_a.md`)
- **Targets audited**:
  1. `res:P13.S5.R11.L20` (`GlobalTheory.T.sumOKK_of_theta_local_inputs` and companion roots `twisted_local_factor_away_from_level`, `depthK_of_sumOKK`, `sum_size_dictionary`) — prior `W2D12_a` #30 (`NOT CHECKED`)
  2. `res:P13.S5.R11.L9` (`GlobalTheory.T.leafMinimalMass_of_setAt` and all 10 leaf roots `(i)`–`(x)`) — prior `W2D12_a` #33 (`NOT CHECKED`)
- **Totals**: `2` checked, `0` `EXACT`, `2` `DEVIATION`, `0` `WRONG`, `0` `NOT CHECKED`; `2` target statements repaired (plus supporting symbol definition in Convention `(V2)` and bound-variable alignment in `res:P13.S5.R11.L4`~(Q3)).

---

## STATEMENT AUDIT

| # | Label | First Lean root | Verdict (before repair) | Summary of findings |
|---|---|---|---|---|
| 1 | `res:P13.S5.R11.L20` | `GlobalTheory.T.sumOKK_of_theta_local_inputs` | **DEVIATION** | (1) `tw_G` (`GlobalTheory.SqTop.twPl`), `W_0` (`Places.W0`), `locPl`, `Q_G^{tw}` (`SqTop.Qn`) were undefined in `P13_S5_c.tex` (and `L4` (Q3) indexed `Q_G^{tw}` by `v` instead of a place `\mathfrak P` of `E`). (2) Part (a) placed `SumOKK` (`Big`, no `C` and no `FieldOK`) under the `BigC` quantifier template of `L5` and gave an incomplete/inaccurate gloss of `GridChoice.SumOK`'s 11 fields (omitting `flatA`, `fin`, `vec`; misnaming `Classes` as "coset-expansion classes"; omitting exact forms of `gam`, `wts`, `br`, `read`). (3) Part (d) (`DictK`/`DictAt`) evaluated `jetTab` at `(x,y)` instead of `(x * u_{p_small}, y * u_{p_big})`, called algebraic scalars `r_i ∈ Qbar` "vectors", omitted `κ ∈ Qbar`, omitted `k s_i ∈ La(L_s, L_t)`, omitted the `k`-integrality exponent `f·rk(p_S)·rk(p_T)`, and only vaguely referenced the `ℓ¹`, `q`-adic matching, and Taylor–log–metric jet clauses. (4) Parts (b) (`AwayK`) and (c) (`DepthK`) matched `AwayAt` and `DepthAt`. |
| 2 | `res:P13.S5.R11.L9` | `GlobalTheory.T.leafMinimalMass_of_setAt` | **DEVIATION** | Full unfolding of all 10 leaf theorems `(i)`–`(x)`: (1) Clause `(ix)` (`LeafTHB` / `leaf_theta_bound_of_set_at`) referred to `(THB)` of `P13.S5.R13`, whose numbered item restricts `s` to `1 ≤ s ≤ hd(ij)`, whereas Lean's `LeafTHB` asserts both height bounds for **all** `s ∈ ℤ` (and non-vanishing for `1 ≤ s ≤ hd(ij)`). (2) Clause `(iv)` (`ThA` / `toric_ratio_family_estimate'`) depended on the undefined symbol `tw_G` in `L4` (Q3). (3) Clause `(x)` (`LeafWt` / `weight_of_size_bound'`) appended "for `C ≥ 10`" after the colon, blurring whether `C ≥ 10` is a clause inside `LeafWt` or the outer `LeafConditions` threshold `C_0 = 10` (with `c_0 = 0`). (4) Clauses `(ii)` (`LeafFP`), `(v)` (`LeafOneSquare`), `(vii)` (`LeafINT`), `(viii)` (`LeafARCH`), `(ix)` (`LeafTHB`) were previously named only by cross-reference; all clauses have now been unfolded and verified field-by-field (`LeafMM` 4 clauses, `LeafFP` 3 clauses, `LeafHeightMapBound`, `ThA`, `LeafOneSquare` 8 clauses, `PrimeCountingSumBound` 3 clauses, `LeafINT` 5 clauses, `LeafARCH` 2 clauses, `LeafTHB` 3 clauses, `LeafWt` 3 clauses). |

### Verbatim `rhq.py` Evidence for Target 1 (`res:P13.S5.R11.L20` & `tw_G`)

```lean
[theorem] GlobalTheory.T.sumOKK_of_theta_local_inputs  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/RowSumOfHyp.lean:39-40, dom=1)
    39| theorem _root_.GlobalTheory.T.sumOKK_of_theta_local_inputs : _root_.GlobalTheory.FunPr.ThetaLocalInputs → GlobalTheory.RowClaim.SumOKK

[def] GlobalTheory.RowClaim.Big  (Development/AbelianVarietyTheory/Statements/HeckeThetaIntegrals/FormulaAt.lean:68-72)
    68| def Big (Q : ChP) : Prop :=
    69|   ∃ CF0 : ℝ, ∀ ε CF : ℝ, CF0 ≤ CF → ∃ x₀ : ℝ, ∀ (D : D7) (large₂ : SizeData₂ D), large₂.sc.eps = ε → x₀ ≤ large₂.sc.x →
    70|     ∀ (Γ : Type) [Group Γ] [Fintype Γ] (Pl0 T : Type) (A : FamIn D.what₂.LL Γ Pl0 T D.R.m)
    71|       (Ks : Type) [Field Ks] [NumberField Ks] [Algebra Ks D.what₂.LL] (R : RealDat D A Ks) (F : Face D A), HidaSetting large₂ R F →
    72|       ∀ ch : Choice R, ch.Is → ch.AtScale CF large₂.sc.b → Q ch

[def] GlobalTheory.RowClaim.SumOKK  (Development/AbelianVarietyTheory/Statements/HeckeThetaIntegrals/FormulaAt.lean:80-81, dom=1)
    80| def SumOKK : Prop := Big fun ch => ∀ t a, ch.S.SumOK t (ch.Phi a)

[structure] GlobalTheory.FunObj.GridChoice.SumOK  (Development/AbelianVarietyTheory/Definitions/Divisors/InvVolConjLevelOne.lean:304-328, outside-cone)
   304| structure SumOK : Prop where
   306|   flat : ∀ w ∈ locPl G t, FlatIntegrable (G := locGrid G t w) one_le_sLen (psiAt W w) (unitVol w) (Tflip W S.B t Φ w)
   308|   flatA : ∀ w ∈ S.PA, FlatIntegrable (G := bareGrid w) one_le_sLen (psiAt W w) (unitVol w) (aaVac w)
   310|   fin : (S.supp t Φ).Finite
   312|   ex : ∀ β ∈ S.supp t Φ, ∃ τ, S.IsExpansion t Φ β τ
   314|   vec : ∀ β τ, S.IsExpansion t Φ β τ → ∀ d ∈ τ.support, (∀ j, S.Z.HasVec (d.1 j)) ∧ ∀ i, S.Z.HasVec (d.2 i)
   316|   indep : ∀ β τ τ', S.IsExpansion t Φ β τ → S.IsExpansion t Φ β τ' → ∀ c : S.Classes t Φ β, S.pairAt τ c = S.pairAt τ' c
   318|   cls : ∀ β, Finite (S.Classes t Φ β)
   320|   gam : ∀ β (c : S.Classes t Φ β), S.invGam c ≠ 0
   322|   wts : ∀ i, i < D.R.m → WtOK G (.top t i) ∧ WtOK G (.chi i D.R.m)
   324|   br : ∀ τ, Formalism.L2.Col.Br.Interlace G.sp.topDec.rank.symm (wt G (.top D.R.m) τ) (listedWt G (.grid D.R.m D.R.m) τ) ∧
   325|     Formalism.L2.Col.Br.SameShift (wt G (.top D.R.m) τ) (listedWt G (.grid D.R.m D.R.m) τ)
   327|   read : ReadOK (listedWt G (.grid 0 D.R.m)) ∧ ReadOK (listedWt G (.grid D.R.m D.R.m))

[theorem] GlobalTheory.Adopt.twisted_local_factor_away_from_level  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/TwistedLocalFactorAwayFromLevel.lean:51-52, dom=2)
    51| theorem _root_.GlobalTheory.Adopt.twisted_local_factor_away_from_level : _root_.GlobalTheory.FunPr.ThetaLocalInputs → AwayK

[theorem] GlobalTheory.T.depthK_of_sumOKK  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/DepthOfSumBound.lean:46-47, dom=50)
    46| theorem _root_.GlobalTheory.T.depthK_of_sumOKK : _root_.GlobalTheory.FunPr.ThetaLocalInputs → SumOKK → DepthK

[theorem] GlobalTheory.T.sum_size_dictionary  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/LocalTypeDictionary/SumSizeDictionaryOfLocalBounds.lean:22-23, dom=3)
    22| theorem _root_.GlobalTheory.T.sum_size_dictionary : _root_.GlobalTheory.FunPr.ThetaLocalInputs → (∀ D, GlobalTheory.NormSum.Inp D) → DictK

[def] GlobalTheory.SumSize.DictAt  (Development/AbelianVarietyTheory/Statements/PlaceShiftStatements/DictAt.lean:21-37)
    21| def DictAt : Prop := ∀ (t : T) (p : GlobalTheory.ChiGrid.Pair T), DefPair D.R.m p → ∀ (k : ℕ) (d : FinDatum ch.G t p), 0 < k → IsCosetDatum k d →
    22|   d.z = 1 → d.P = locPl ch.G t → ∀ (x : FinPt ch.G p.small) (y : FinPt ch.G p.big),
    23|     ∃ (Ls : Submodule (𝓞 D.host.E) (Fin (ch.G.pS p).rank → D.host.E)) (Lt : Submodule (𝓞 D.host.E) (Fin (ch.G.pT p).rank → D.host.E))
    24|       (κ : ℂ) (n : ℕ) (r : Fin n → Qbar) (s : Fin n → VC D (ch.G.pS p).rank (ch.G.pT p).rank),
    25|       SD D Ls ∧ SD D Lt ∧ Mod1All κ ∧ (∀ i, k • s i ∈ Formalism.MainNotions.TaylorLogMetric.La D (tor0 D D.host.ccK ch.S.Z.δ) Ls Lt) ∧
    26|       (∀ i, IsIntegral ℤ ((k : Qbar) ^ (D.R.f * (ch.G.pS p).rank * (ch.G.pT p).rank) * r i)) ∧
    27|       (∀ ρ : Qbar →+* ℂ, ∑ i, ‖ρ (r i)‖ ≤ 1) ∧
    28|       (∀ (q : ℕ) [Fact q.Prime], EqAt D q (latAt ch.S.toGridChoice p.small x) (stdL D _) →
    29|         EqAt D q (latAt ch.S.toGridChoice p.big y) (stdL D _) →
    30|           EqAt D q Ls (stdL D _) ∧ EqAt D q Lt (stdL D _) ∧ ∀ lam : Qbar →+* ℂ_[q], ‖lamC lam κ‖ = 1) ∧
    31|       ∀ mon, jetTab ch.W ch.S.N.frC p (ch.S.Z.vec d) (x * ch.S.N.u _) (y * ch.S.N.u _) mon =
    32|         ch.S.Z.c0 p * opp p (((mon.mapDomain (fvar ch.G p)).prod fun v e => period ch.S.Z.δ v.1 ^ e) *
    33|           Formalism.MainNotions.GL3Theta.applyAt0 D (MvPolynomial.monomial (mon.mapDomain (fvar ch.G p)) 1) fun z => κ * ∑ i, (r i : ℂ) *
    34|             Formalism.MainNotions.TaylorLogMetric.U D (tor0 D D.host.ccK ch.S.Z.δ) (s i)
    35|               (Iop D (tor0 D D.host.ccK ch.S.Z.δ) (La0 D (tor0 D D.host.ccK ch.S.Z.δ) _ _)
    36|                 (Formalism.MainNotions.TaylorLogMetric.La D (tor0 D D.host.ccK ch.S.Z.δ) Ls Lt) (ch.S.Z.e0 p)) z)
    40| def DictK : Prop := BigC fun _ ch _ _ => DictAt ch

-- Places / locPl / twPl / Qn:
    70| def S0 : Finset (Pl D.host.F) := insert P.v0 (S1 D)
    74| def W0 : Finset (Pl D.host.E) := P.S0.image P.w
   114| def locPl (G : GridData L sc) (t : T) : Finset (Pl D.host.E) := G.pl.W0 ∪ L.Q t
    50| def twPl (t : T) : Finset (HeightOneSpectrum (𝓞 D.host.E)) := (locPl G t).filter fun w => w ∉ G.pl.W0
    52| def Qn (t : T) : ℕ := ∏ w ∈ twPl G t, Ideal.absNorm w.asIdeal
```

### Verbatim `rhq.py` Evidence for Target 2 (`res:P13.S5.R11.L9`, all 10 leaf theorems)

```lean
[theorem] GlobalTheory.T.leafMinimalMass_of_setAt  (ThirdPlaceSeries/MmTieStatement.lean:11-12, dom=121)
    11| theorem _root_.GlobalTheory.T.leafMinimalMass_of_setAt : _root_.GlobalTheory.BigTop.Fun.SettingAtPoint → _root_.GlobalTheory.BigTop.Fun.LeafMinimalMass @GlobalTheory.BigTop.Fun.Comparison₂

[def] Formalism.L2.Indef.Tree.LeafMM  (FunctionalLowerBoundOfConditionsNumeric.lean:158-160, dom=1)
   158| def LeafMM (O : FunData K Df) (C : ℝ) : Prop :=
   159|   O.M.FG ∧ O.M ≠ ⊥ ∧ (∀ v, IsUnit (O.X' v).det) ∧ muMaxDef (Pi.basisFun K (Fin O.n)) O.X' O.M ≤ O.EMM C

[def] Formalism.L2.Indef.Tree.LeafFP  (FunctionalLowerBoundOfConditionsNumeric.lean:168-173)
   168| def LeafFP (O : FunData K Df) (μ : Pl K → Bs.Tup) (C b : ℝ) : Prop :=
   169|   (∀ w : Pl K, Formalism.HermitianLatticesTheory.localization₂ w.asIdeal (matLat (O.vmu (μ w)) (Df.Mt (μ w))) ≤
   170|       Formalism.HermitianLatticesTheory.localization₂ w.asIdeal (Formalism.HermitianLatticesTheory.idealSmul
   171|         (((w.asIdeal : FractionalIdeal (nonZeroDivisors (𝓞 K)) K) ^ (-(O.dF w)) :
   172|           FractionalIdeal (nonZeroDivisors (𝓞 K)) K) : Submodule (𝓞 K) K) O.M)) ∧
   173|     (∀ w : Pl K, w ∉ O.Tf → O.dF w = 0) ∧ 2 * ∑ w ∈ O.Tf, lw w * (O.dF w : ℝ) ≤ O.bFP C b

[def] GlobalTheory.BigTop.Fun.LeafHeightMapBound  (ThirdPlaceSeries/LeafInfinitePlaceBound.lean:29-33)
    29| def LeafHeightMapBound (Comparison₂ : TieT) : Prop := _root_.GlobalTheory.BigTop.Fun.LeafConditions (Fitted Comparison₂) fun p _ d C _ =>
    30|   ∀ vb : Matrix (Fin d.n) (Fin ((Df p).dQ p.P.A3.fam3.base3.μ0)) _,
    31|     vb * (Df p).Pq p.P.A3.fam3.base3.μ0 = d.V p.P.A3.fam3.base3.μ0 →
    32|       Formalism.HN.htMap (Pi.basisFun _ (Fin ((Df p).dQ p.P.A3.fam3.base3.μ0))) ((Df p).XQ p.P.A3.fam3.base3.μ0)
    33|         (Pi.basisFun _ (Fin d.n)) d.X' (Matrix.mulVecLin vb) ≤ d.O.bIPa C p.Z.b

[def] GlobalTheory.SqTop.ThA  (NormSmall.lean:66-70)
    66| def ThA (μ₀ : T) (μ : Formalism.PairingDivisionLocalBalance.Pl D.what₂.LL → T) : Prop :=
    67|   ∀ w, μ w ≠ μ₀ → (Qn G (μ w) : 𝓞 D.what₂.LL) ∉ w.asIdeal ∧ ∀ l : ℕ, l.Prime → (l : 𝓞 D.what₂.LL) ∈ w.asIdeal →
    68|     ∀ (i j : Fin D.R.m) (s : ℕ) (Λ Λd : ℂ → ℂ) (z : D.what₂.LL), 1 ≤ s → s ≤ halfRank D i j → IsHeckeL (nuH G (μ w) i j) Λ →
    69|       IsHeckeL (nuH G μ₀ i j * Lc.C.delAt l) Λd → D.what₂.embLL z * Λd s = Λ s →
    70|         (vw w z : ℝ) ≤ (vw w (l : D.what₂.LL) : ℝ) / (l : ℝ) ^ 2

[def] Formalism.L2.Indef.Tree.LeafOneSquare  (FunctionalLowerBoundOfConditionsNumeric.lean:182-191)
   182| def LeafOneSquare (O : FunData K Df) (μ : Pl K → Bs.Tup) (C b : ℝ) : Prop :=
   183|   (∀ ij, O.rq Bs.μ0 ij = 1) ∧ (∀ w ij, O.rq (μ w) ij ≠ 0) ∧ (∀ l ∈ O.Se, l.Prime) ∧
   184|     (∀ ij, O.dd ij = 2 * O.hd ij) ∧ (∀ ij, O.dd ij ≤ 2 * O.N) ∧ (∀ ij, O.yy ij + 1 ≤ O.m) ∧
   185|     (∀ q ∈ O.S0, O.cc q ≤ O.ee C b q) ∧
   186|     ∀ w : Pl K, ∀ ij, (vw w (O.rq (μ w) ij) : ℝ) ≤ |(vw w (O.zA ij) : ℝ)| + |(vw w (O.zA' ij) : ℝ)| +
   187|       4 * (∑ s ∈ Icc (1 : ℤ) (O.hd ij), (|((vw w (O.zT ij s) + O.gT ij s w : ℤ) : ℝ)| +
   188|         |((vw w (O.zTd ij (O.ch w) s) + O.gT ij s w : ℤ) : ℝ)|)) +
   189|       5 * (∑ s ∈ Icc (1 : ℤ) (O.hd ij), wt O.Sd (O.N0 ij s) w) +
   190|       O.dd ij * wt O.Se (fun l => 1 / (l : ℝ) ^ 2) w + 6 * O.dl w +
   191|       O.yy ij * (2 * ∑ q ∈ O.S0, (O.cc q : ℝ) * (vw w (O.qq q : K) : ℝ))

[def] Formalism.L2.Indef.Tree.PrimeCountingSumBound  (FunctionalLowerBoundOfConditionsNumeric.lean:193-195)
   193| def PrimeCountingSumBound (O : FunData K Df) (C x b : ℝ) : Prop :=
   194|   (∀ l ∈ O.Sd, l.Prime) ∧ ∀ ij, ∀ s : ℤ, 1 ≤ s → s ≤ O.hd ij →
   195|     (∀ l ∈ O.Sd, 0 ≤ O.N0 ij s l) ∧ ∑ l ∈ O.Sd, O.N0 ij s l * Real.log l ≤ O.bTH C x b

[def] Formalism.L2.Indef.Tree.LeafINT  (FunctionalLowerBoundOfConditionsNumeric.lean:197-200)
   197| def LeafINT (O : FunData K Df) (C b : ℝ) : Prop :=
   198|   (∀ w, 0 ≤ O.dl w) ∧ (∀ F : Finset (Pl K), ∑ w ∈ F, lw w * O.dl w ≤ O.bDel C b) ∧
   199|     ∀ ij, O.zA ij ≠ 0 ∧ O.zA' ij ≠ 0 ∧
   200|       ∀ w, -(3 * O.dl w) ≤ (vw w (O.zA ij) : ℝ) ∧ -(3 * O.dl w) ≤ (vw w (O.zA' ij) : ℝ)

[def] Formalism.L2.Indef.Tree.LeafARCH  (FunctionalLowerBoundOfConditionsNumeric.lean:202-204)
   202| def LeafARCH (O : FunData K Df) (C b : ℝ) : Prop :=
   203|   ∀ ij, meanInf K (fun v => Real.posLog ‖v.embedding (O.zA ij)‖) ≤ O.bArch C b ∧
   204|     meanInf K (fun v => Real.posLog ‖v.embedding (O.zA' ij)‖) ≤ O.bArch C b

[def] Formalism.L2.Indef.Tree.LeafTHB  (FunctionalLowerBoundOfConditionsNumeric.lean:206-208)
   206| def LeafTHB (O : FunData K Df) (C x b : ℝ) : Prop :=
   207|   (∀ ij, ∀ s : ℤ, 1 ≤ s → s ≤ O.hd ij → O.zT ij s ≠ 0 ∧ ∀ c, O.zTd ij c s ≠ 0) ∧
   208|     (∀ ij s, HtLe (O.gT ij s) (O.zT ij s) (O.bTH C x b)) ∧ ∀ ij c s, HtLe (O.gT ij s) (O.zTd ij c s) (O.bTH C x b)

[def] Formalism.L2.Indef.Tree.LeafWt  (FunctionalLowerBoundOfConditionsNumeric.lean:224-226, dom=1)
   224| def LeafWt (O : FunData K Df) (C b : ℝ) : Prop :=
   225|   1 ≤ O.Bw ∧ O.Bw ≤ C * b ∧ Real.log O.Bw ≤ C * Real.log b

[theorem] GlobalTheory.T.weight_of_size_bound'  (ThirdPlaceSeries/WtTieStatement.lean:11-12, dom=3)
    11| theorem _root_.GlobalTheory.T.weight_of_size_bound' : _root_.GlobalTheory.BigTop.Fun.SizeAtAlt → _root_.GlobalTheory.BigTop.Fun.LeafWeightBound @GlobalTheory.BigTop.Fun.Comparison₂
```

---

## PROOF CHECK

1. **`res:P13.S5.R11.L20` proofs (a)–(d)**:
   - **(a)** Matches `rowSum_of_hypotheses_alt` (`RowSumOfHyp.lean:12-32`): discards `ThetaLocalInputs`, takes `CF0 = x₀ = 0`, invokes `GridChoice.sumOK_classes`, `GridChoice.sumOK_flat_fin_ex`, `GridChoice.sumOK_ex`, `flatIntegrable_aaVac_of_conductor` + `hasConductor_psiAt_AA`, and `gridKernelPairing_independent_of_expansion`, delegated to `res:P6.S6.R10c`~(a). Verified.
   - **(b)** Matches `twist_trivial_away_from_level` (`TwistedLocalFactorAwayFromLevel.lean:16-44`): case split on `w ∈ R.twPl` (contrapositively `μ(w) ≠ μ_0` from ramification of `ξ_H(μ(w))` at `P`), split on unramifiedness of `δ_{l_w}` at `P`, contradiction with `hψ.atl`. Verified.
   - **(c)** Matches `depthK_of_hypotheses_alt` (`DepthOfSumBound.lean:12-39`). **Minor proof fix applied**: line 393 previously wrote "By (SumOK), there exists a coset expansion $(\tau_0,e)$ of $\beta$"; in Lean (`DepthOfSumBound.lean:26`), `GridChoice.sumOK_ex` yields a plain expansion $(\tau_0,e)$ of $\beta$, which `exists_cosetIndicatorExpansion_of_depthPeriodic` converts into a depth-$K$ coset expansion. Corrected to "an expansion $(\tau_0,e)$ of $\beta$".
   - **(d)** Matches `twisted_dictionary_eventually_large` (`TwistedDictionaryEventuallyLarge.lean:23-70`) and `sum_size_dictionary_of_local_bounds` (`SumSizeDictionaryOfLocalBounds.lean:10-15`). **Proof fix applied**: both occurrences of "at $(x,y)$" repaired to "at $(x\,u_{p_{\mathrm{small}}},y\,u_{p_{\mathrm{big}}})$", `opp_p` aligned to `op_p` (matching `res:P13.S5.R06.L12`), and the embedding from `Big` into `BigC` with `C_0 = 0` recorded explicitly.
2. **`res:P13.S5.R11.L9` proofs (i)–(x)**:
   - **(i)** Matches `mm_tie_alt` (`MmTie.lean:23-26`) and `leafMM_of_test` (`MultiplicityAtFittedPoints.lean:94-138`): `CF0 = 0`, `C0 = 1`, `La_sub_le` + `ga_mono` + `Lc_eq` + `np_eq` + `gridTestLattice_largestSlope_bound`. Verified.
   - **(ii)** Matches `fp_tie_alt` (`LeafFixedPointOfFinKAwayK.lean:23-46`) and `leaf_at` / `sum_clause` (`FiniteAndAwayFormula.lean:95-137`). Verified.
   - **(iii)** Matches `leafHeightMapBound_tie_of_infK` (`IpaTie.lean:22-50`) and `htMap_quot` / `bound_le` (`InfinitePartIdentity.lean:64-107`). Verified.
   - **(iv)** Matches `thmA_upper_alt` (`ThmAUpper.lean:17-29`), calling `qn_not_mem_alt` and `cm_abelian_field_data_of_toric_ratio_alt` (`L26`, `L27`). Verified.
   - **(v)** Matches `oneSq_of_log_derivative_bound_thA` (`OneSqTie.lean:23-79`): parity of `k, m, t` gives `dd(ij) = 2 hd(ij)`, rank arithmetic gives `dd(ij) ≤ 2 N`, `yy(ij) + 1 = m - j ≤ m`, `c_v ≤ e_v`. Verified.
   - **(vi)** Matches `den_tie_alt` (`DenTie.lean:14-26`). Verified.
   - **(vii)** Matches `int_tie_alt` (`IntTie.lean:17-76`). **Minor proof clarification applied**: made explicit that taking $c\ge1$ (`gBig_dep`) ensures $X\ge0$ from $0\le cX$ (evaluated at $F=\emptyset$), giving $cX\le CX=b_\delta(C,b)$ for $C\ge c$.
   - **(viii)** Matches `arch_tie_of_logDeriv_bound` (`ArchTie.lean:14-47`) and `archimedeanBound_bottomPairs_norms_grid` (`ArchimedeanBoundBottomPairsNormsGridStatement.lean:8-10`). Verified.
   - **(ix)** Matches `thb_tie_alt` (`ThbTie.lean:16-60`): handles both $1\le s\le\mathrm{hd}(ij)$ via `(Q2)` and $s\notin[1,\mathrm{hd}(ij)]$ via `(T3)` (`z_T=z^{c'}_T=1`, `g_T=0`, height $0\le b_{TH}$), matching all 3 clauses of `LeafTHB` for all $s\in\Z$. Verified.
   - **(x)** Matches `wt_tie_alt` (`WtTie.lean:20-41`) and `maxWt_le` (`WeightOfSizeBound.lean:92-129`): `CF0 = 0`, `C0 = 10`, `1 ≤ maxWt D 1 ≤ 10 b`, `675 ≤ b`, hence `log Bw ≤ log 10 + log b ≤ 2 log b ≤ C log b`. Verified.

---

## CHANGED OR ADDED RESULTS

- **Convention `(V2)` (`P13_S5_c.tex`)**: added explicit definitions of $S_{\rm b}=\{\varsigma_*\}\cup S_1$, $W_0=\{w(v):v\in S_{\rm b}\}$, $\mathrm{locPl}(G,\tau)=W_0\cup Q(\tau)$, $\mathrm{tw}_G(\tau)=\mathrm{locPl}(G,\tau)\setminus W_0=Q(\tau)\setminus W_0$, and $Q_G^{\rm tw}(\tau)=\prod_{\mathfrak P\in\mathrm{tw}_G(\tau)}N\mathfrak P$.
- **`res:P13.S5.R11.L4`~(Q3) (`P13_S5_c.tex`)**: aligned dummy index in $Q_G^{\rm tw}(\mu(w))=\prod_{\mathfrak P\in\mathrm{tw}_G(\mu(w))}N\mathfrak P$ (was $v$).
- **`res:P13.S5.R11.L20` (`P13_S5_c.tex`)**:
  - Separated quantifier templates: part (a) in `Big` (`res:P6.S6.R08`~(a), no $C$, no field condition, $c_0=x_0=0$), parts (b)–(d) in `BigC` (`res:P13.S5.R11.L5`, with $c_0=C_0=x_0=0$ for (b) and $C_0=0$, no field condition needed, for (d)), and clarified CM-theta inputs are needed only for (d).
  - Unfolded all 11 fields of `GridChoice.SumOK` in (a) (`flat`, `flatA`, `fin`, `ex`, `vec`, `indep`, `cls`, `gam`, `wts`, `br`, `read`).
  - Clarified `Away` in (b) and level-$k$ coset expansion in (c).
  - Unfolded all 8 clauses of `DictAt` in (d) with shifted evaluation point $(x\,u_{p_{\mathrm{small}}},y\,u_{p_{\mathrm{big}}})$, algebraic scalars $r_i\in\Qbar$, $\kappa\in\Qbar$ with $\abs{\sigma'(\kappa)}=1$, $k s_i\in\mathrm{La}(L_s,L_t)$, $k^{f\,\rk(p_S)\rk(p_T)}r_i$ integral over $\Z$, $\sum_i\abs{\rho(r_i)}\le1$, $q$-adic matching with $\abs{\lambda_C(\kappa)}_q=1$, and the exact jet-table identity.
  - Fixed proof (c) ("an expansion $(\tau_0,e)$") and proof (d) (evaluation at $(x\,u_{p_{\mathrm{small}}},y\,u_{p_{\mathrm{big}}})$ and embedding `Big` $\to$ `BigC`).
- **`res:P13.S5.R11.L9` (`P13_S5_c.tex`)**:
  - Unfolded all clauses of all 10 leaves `(i)`–`(x)` directly in the statement: `(MM)` (all 4 clauses + `c_0=0, C_0=1`), `(FP)` (all 3 clauses), `(IP_a)`, `(ThA)`, `(Sq)` (all 8 clauses of `LeafOneSquare`), `(N0)` (all 3 clauses of `PrimeCountingSumBound`), `(INT)` (all 5 clauses of `LeafINT`), `(ARCH)` (both bounds of `LeafARCH`), `(THB)` (all 3 clauses of `LeafTHB`, explicitly stating the height bounds for **all** $s\in\Z$), and `(Wt)` (all 3 clauses of `LeafWt`, unambiguously stating thresholds $c_0=0, C_0=10$).
  - Clarified $c\ge1 \Rightarrow X\ge0$ in proof (vii).
- **Added results**: none (`0`).
- **Build verification**: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P13_S5_c.tex" --name P13_S5_c_stD` — `OK`, `pages=67`, `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt (max 9pt), `0` `Missing character:` lines, `0` non-ASCII characters, `46/46` labels / `39/39` `\Origin` / `39/39` `\Lean` preserved.
