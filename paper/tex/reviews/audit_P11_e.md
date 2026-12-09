# Statement Audit Report — Batch `P11_e`

Audited files:
- `paper/tex/sections/P11_S5_a.tex` (7 numbered results: `P11.S5.R02.L1`–`L5`, `P11.S5.R02`, `P11.S5.R03`)
- `paper/tex/sections/P11_S5_b.tex` (9 numbered results: `P11.S5.R03a.L1`–`L6`, `P11.S5.R03a`, `P11.S5.R04`, `P11.S5.R05`)
- `paper/tex/sections/P11_S5_c.tex` (13 numbered results: `P11.S5.R07.D1`, `P11.S5.R07.L1`–`L7`, `P11.S5.R07`, `P11.S5.R07a`, `P11.S5.R07b.D1`, `P11.S5.R07b`, `P11.S5.R08`)

Sole authority: Read-only Lean 4 formalization under `lean-archive/lean/src`.

## Summary Counts

| File | Total Audited | EXACT | DEVIATION | WRONG | Statements Corrected | `needs_proof_repair` |
|---|---:|---:|---:|---:|---:|---:|
| `P11_S5_a.tex` | 7 | 4 | 3 | 0 | 3 | 1 (`P11.S5.R02.L1`) |
| `P11_S5_b.tex` | 9 | 7 | 2 | 0 | 2 | 0 |
| `P11_S5_c.tex` | 13 | 4 | 7 | 2 | 9 | 3 (`P11.S5.R07.L5`, `L6`, `P11.S5.R07`) |
| **Total** | **29** | **15** | **12** | **2** | **14** | **4** |

---

## Summary Table

| ID | First Lean Root | Verdict | What Differed | What Changed |
|---|---|---|---|---|
| `P11.S5.R02.L1` | `GlobalTheory.NLink.starAD_of_global` | **DEVIATION** | Referred broadly to "hypotheses of `res:P11.S4.R04`", pulling in `(iii)` (a family `FamP`) and over-hypothesizing `C₂ ≥ 1`, `Conclusion2`, `JointParametersHubConditions`, `(U1)–(U6)`. | Narrowed hypotheses to match `starAD_of_global` (`DataAD`, `StepAD`, inert/split Theorem N5 Selmer implications, `admG2` off `{g₀,g₁}` on `Zgood`, `(U7)–(U8)`); added `Ledger` remark after proof for lines 81/88 citing `res:P11.S4.R04`. |
| `P11.S5.R02.L2` | `GlobalTheory.T.invariantsBoundNonsplit_of_setup` | **DEVIATION** | Referred to "hypotheses of `res:P11.S4.R04`", wrongly including `C₂ ≥ 1`, Cor A (`Conclusion2`), `JointParametersHubConditions`, design conditions `(ii)`, and family `(iii)`. | Replaced with classical inputs `(I)` and set-up `(U1)–(U8)` for `(L, n, H, X, C₂)` with `C₂ ∈ ℝ`, matching `SetupAlt`. Proof unchanged and complete. |
| `P11.S5.R02.L3` | `GlobalTheory.T.nonPlacePart_localBound_le_middleRange` | **EXACT** | Weakens `DataAD` to used `(X1)–(X2)` and exhibits intermediate `48 c f n t^2 n_V L_x` (4th Lean root) alongside `60 c ... L_x^2` (`BBLe`). | None. |
| `P11.S5.R02.L4` | `GlobalTheory.NLink.RowA.main` | **EXACT** | Bundles `(A)–(D)` (roots 1, 3, 5 in `\Lean`) using canonical `(320,25,23)` from `(X4)` so `C ≥ max(3C₂+1, 22365)` gives `RowK.Le C`; `ratIn` emptiness handled in `(X4)`. | None. |
| `P11.S5.R02.L5` | `GlobalTheory.T.localBoundTableFromData_bandCondition` | **EXACT** | Drops unused `(X1)–(X4)` and reduces `RowK.Le C` to `C ≥ 6C_B+1 = 1921` (`C_B=320` in `(X5)`). | None. |
| `P11.S5.R02` | `GlobalTheory.T.star_ad_and_bb_le_of_joint_cond` | **EXACT** | Exact match across all 7 inputs of `Hypotheses₂`, `SetupAlt`, `1 ≤ C₂`, `Conclusion2`, `JointParametersHubConditions`, and `(i)–(iii)`. | None. |
| `P11.S5.R03` | `GlobalTheory.T.exists_localPositionData_off_exceptional_primes` | **DEVIATION** | (1) Part `(a)` omitted `AdmissibleParameterJ.JumpConditions`; (2) Part `(b)(WP)` reused `\rho ∈ \Pl` colliding with Galois family `\rho`; (3) Part `(c)` omitted `∃ x₀` from `excludedPrimes_few_and_small_along_family`. | Added `JumpConditions` ref (`P11.S4.R04a.L3`) in `(a)`; renamed place `\rho` to `\varrho` in `(WP)` and Section 5a conventions; added `There is x_0 such that for every x ≥ x_0` in `(c)`. Also cleaned fixed letters `a, x` in Section 5a conventions. |
| `P11.S5.R03a.L1` | `GlobalTheory.T.exists_globalStep_objects_of_cyclotomic_generator_inertia` | **EXACT** | Exact match (`(U7)` follows from `CharpolyCoeffsInSubalgebra` via `P11.S3.R05.L1` inside proof). | Cleaned fixed letter `a` (`\mathsf a`, `\mathsf s`) in preceding conventions (`lines 18–24`). |
| `P11.S5.R03a.L2` | `GlobalTheory.T.length_heckeValueIdeal_le_determinant_bound` | **EXACT** | Specializes `Xs = Set.univ` (`X_i`), matching Section 5b set-up and `CutCoreUnit.main`. | None. |
| `P11.S5.R03a.L3` | `GlobalTheory.T.length_cutCoboundaryModule_le_unitDelta` | **EXACT** | Specializes `Xs = Set.univ` and states `del_sq_smul` / vanishing from `δ(\tildeπ) ∈ \cO^\times` (already `(U6)`). | None. |
| `P11.S5.R03a.L4` | `GlobalTheory.Proof.LocalGlobalSelmer.main` | **EXACT** | Bundles 4 `\Lean` roots specialized to `Xs = X_i`; `(iv)` `\cO_w`-span matches `InCut`. | None. |
| `P11.S5.R03a.L5` | `GlobalTheory.UseLoc.main` | **DEVIATION** | (1) `(GB)` reused fixed letter `a ∈ \Z`; (2) `(R)` referred only to "residual representations and cyclotomic inertia" of `L1`, omitting `AbsIrrDistinct` (1st conjunct of `admG3`). | Changed `a` to `\mathsf a` in `(GB)`; explicitly added `every r_z ⊗ K_i is a direct sum of pairwise non-isomorphic absolutely irreducible representations` to `(R)`. |
| `P11.S5.R03a.L6` | `GlobalTheory.T.globalCongruenceCount_of_rootDifference_unit` | **EXACT** | Exact match to `CutCoreUnit.main`. | None. |
| `P11.S5.R03a` | `GlobalTheory.T.eventually_congBound_of_facts` | **EXACT** | Exact match (`Hypotheses₂`, `FamP`, `NormChoiceFacts`, `CongBound_at`). | None. |
| `P11.S5.R04` | `UpperTheory.N.bound_smallPrime_of_splitBound_cyclotomic_of_level_eq` | **DEVIATION** | (1) Missing Lean totality convention `\floor{\log_\ell 0} := 0` in `λ_N(ℓ,h)` (`h_1,h_2,h_3 : \N` can be `0`); (2) Fixed letter `k` reused in `δ_ℓ`; (3) Non-negativity `0 ≤ h₁,h₂,h₃` implicit in `(i)`; (4) Misleading last sentence in `(i)` suggested full bound applies whenever `ℓ_i | Q_S`. | Added `(with \floor{\log_\ell 0}:=0)` to `\lambda_N`; changed `k` to `c` in `δ_ℓ`; wrote `non-negative integers h₁,h₂,h₃`; clarified `"The hypothesis s_0(i) = sl(ℓ_i) holds in particular..."`. |
| `P11.S5.R05` | `GlobalTheory.NLink.starG_of_thmB` | **EXACT** | Exact match across `(i)` (`starG_of_thmB`) and `(ii)` (`specialPrimes_small_along_family`). | None. |
| `P11.S5.R07.D1` | `Formalism.BasicNotions.NTypes` | **DEVIATION** | (1) `(T3)` omitted hypothesis `hS` (`G_{E_w}` preserves `K_0(K') ⊆ B`); (2) Reused fixed letters `x` (scale), `a`, `b`, `d`, `u`, plus `\sigma` collision in `(T3)`. | Added `hS` condition on `K_0(K')` in `(T3)`; renamed local variables `x → \mathsf x`, `a → c` in `(b)` and `\mathsf a` in `(c)`, `b → \mathsf b`, `d → \mathsf m`, `u → \mathsf u`, `\sigma → \gamma` in `(T3)` (and `\mathsf x` in preamble). |
| `P11.S5.R07.L1` | `GlobalTheory.Pass.CentralElt` | **EXACT** | Exact match. | None. |
| `P11.S5.R07.L2` | `GlobalTheory.PassOp.onMt_e0_eq_self_of_mem_zgood_and_eq_zero_of_notMem` | **DEVIATION** | Reused fixed letters `a ≥ 1` in `(B1),(B3)` and `x ∈ Z_i`. | Renamed to `\mathsf a ≥ 1` and `\mathsf x` in statement and proof. |
| `P11.S5.R07.L3` | `GlobalTheory.T.admBC_of_serLoc` | **DEVIATION** | Reused fixed letters `b ∈ \cO\setminus\{0\}` and `x ∈ X^\pi` (`V_x`). | Renamed to `\mathsf b` and `\mathsf x` in statement and proof. |
| `P11.S5.R07.L4` | `GlobalTheory.EtaFromCut.etaBound_of_cut` | **DEVIATION** | (1) Omitted `\pi ∈ Z_i` (required by `CutAt` and used in proof `\pi ∈ Y_\pi`); (2) Reused fixed letter `b_\pi`; (3) Stated only `\nu ≥ 0` length bound without the `etaBound_of_cut` (`LocalCongruenceBound` / `EtaBound`) wrapper. | Added `Z^{good}_i ⊆ Z_i` (`\pi ∈ Z_i`), renamed `b_\pi → \mathsf b_\pi` (and proof `a_\pi → \mathsf a_\pi`), and added explicit `In particular` consequence matching `etaBound_of_cut` while keeping general `\nu ≥ 0` form so `P11.S5.R07` Step 1 remains intact. |
| `P11.S5.R07.L5` | `GlobalTheory.Pass.cutBound_of_steps_alt` | **WRONG** | Printed internal steps `(a)` `StepDeg`, `(b)` `LocBoundP`, `(c)` `HfChar` with `C_T=40` instead of `cutBound_of_steps_alt` (from `NoCutStatement` with arbitrary `C_T ∈ \N`); prelude also reused fixed letter `a`. | Generalized prelude (`C_T ∈ \N`, `\mathsf a` in jump condition); rewrote `L5` statement to match `cutBound_of_steps_alt`; added `Ledger` remark after proof. |
| `P11.S5.R07.L6` | `GlobalTheory.Pass.GlobalStatement` | **WRONG** | Printed level-prime / type-locus specialization (`\ell_i=g_h`, `2f(2r+2t)e_{max}`, "In situation of `L5`") instead of general `GlobalStatement` / `globalPass_of_globalArtinReciprocity` (arbitrary `i, Y ∋ π, e_ρ, e_χ`, `#\{w\mid\ell\}(e_ρ+te_χ)`). | Rewrote `L6` to match `globalPass_of_globalArtinReciprocity` / `GlobalStatement`; added `Ledger` remark after proof. |
| `P11.S5.R07.L7` | `GlobalTheory.TypePrimeEta.val_cardG0g_le` | **EXACT** | Exact match across `(a)` (`val_cardG0g_le`) and `(b)` (`first_le`). | None. |
| `P11.S5.R07` | `GlobalTheory.T.exists_bound_tieChi_of_prints` | **DEVIATION** | (1) Omitted `local finiteness` from `Hypotheses₂`; (2) Hardcoded `C_T = 40, C ≥ 320` instead of existential `∃ C_T ∈ \N` (`C = 8 C_T`); (3) Fixed letter `x` in `(\rho_x)_{x∈X_i}`. | Added `local finiteness`, replaced hardcoded `C_T=40` by `There exists C_T ∈ \N ... C=8C_T (and C≥8C_T)`, renamed `x → \mathsf x`, and added Step 2 update note to `P11.S5.R07.ledger`. |
| `P11.S5.R07a` | `GlobalTheory.ExtraFromFacts.main_alt_alt` | **DEVIATION** | Hardcoded `(C,C_T) = (320,40)` instead of `∃ C ≥ 0, ∃ C_T ∈ \N`; inherited omitted `local finiteness` from `R07`; reused fixed letter `x`. | Replaced `(320,40)` with `∃ C ≥ 0, C_T ∈ \N`, renamed `x → \mathsf x` (and inherits fixed `R07` inputs). |
| `P11.S5.R07b.D1` | `UpperTheory.GalC.CutD` | **DEVIATION** | Undefined `"the threshold of the record"` in `(c)` (in Lean `UpperTheory.GalS.thr w dim` is an explicit function, not a record field). | Explicitly defined `\mathrm{thr}(w,\mathsf d)` in `(c)` matching `UpperTheory.GalS.thr`. |
| `P11.S5.R07b` | `UpperTheory.GalC.exists_good_cut_facts_tie4` | **EXACT** | `(i)` matches `etaJ_le`, `(ii)` matches `exists_good_cut_facts_tie4`, `(iii)` sharpens `linkN_of_gd` to `w ∈ supp` and explicit `C+C_1, max(x_0,x_1,x_2,\xF+1)`. | None. |
| `P11.S5.R08` | `Formalism.MainNotions.TwistedPlaces.admissibleMeanCondition_holds` | **EXACT** | Exact match. | None. |

---

## Lean Evidence for Every `DEVIATION` and `WRONG` Result

### 1. `P11.S5.R02.L1` — DEVIATION (`GlobalTheory.NLink.starAD_of_global`)
- **Lean source**: `Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/StarInequalityRowsADOfGlobalTheorems.lean:8-17`
```lean
theorem starAD_of_global : ∀ (D : D7) (L : SizeData₂ D) (HW : HWOf D.loc) (X : KillingConditions.HubData D) (R : KillingConditions.RowK),
    KillingConditions.DataAD L HW X R → KillingConditions.StepAD L X → TruncatedSeriesCountingIdentities.IntegralityFromMetric D →
    (∀ (i : D.nd.Loc) (r : D.nd.X i → (GE D.nd →* GL (Fin D.R.nV) (D.nd.O i)))
      (ρ : D.nd.X i → (GE D.nd →* GL (Fin D.R.r) (D.nd.O i))) (π : D.nd.X i) (dc : TruncatedSeriesCountingIdentities.Decl D i) (ep : Bool) (e' : ℕ)
      (c0 : HeightOneSpectrum (𝓞 D.host.E) → ℕ) (cB : ℕ), EmbeddingTypes.admitted i r ρ π dc ep e' c0 cB →
      (D.nd.l i ≠ D.host.g 0 → D.nd.l i ≠ D.host.g 1 → π ∈ D.nd.Z i → TruncatedSeriesCountingIdentities.admG2 i r ρ π) →
      EmbeddingTypes.aux₃ i r ρ π dc ep e' c0 cB) →
    (∀ i, D.nd.l i ∉ TwistedPlaces.gset D → ∀ π ∈ D.nd.Zgood i, TruncatedSeriesCountingIdentities.admG2 i (X.r i) (X.ρ i) π) →
    KillingConditions.KillAt X.ρ → TwistedPlaces.ShaFinOdd D →
    KillingConditions.StarAD L X
```
- **Why**: Printed TeX said "Assume the hypotheses of `\cref{res:P11.S4.R04}`", which includes part `(iii)` (quantifying over a family `FamP` and scale `x_0`) as well as `C_2 ≥ 1`, `Conclusion2 D C_2`, `JointParametersHubConditions`, and `(U1)–(U6)`. None of those appear in `starAD_of_global`.
- **Proof impact**: `L1`'s printed proof (`P11_S5_a.tex`) still appeals to `"By \cref{res:P11.S4.R04}"` in two places; `res:P11.S5.R02.L1.Ledger` was added and `P11.S5.R02.L1` is listed in `needs_proof_repair`.

### 2. `P11.S5.R02.L2` — DEVIATION (`GlobalTheory.T.invariantsBoundNonsplit_of_setup`)
- **Lean source**: `Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ImportsFurtherRestStatement.lean:11-12` and `BoundAtTwoThreeFamilyFon.lean:13-21`:
```lean
theorem _root_.GlobalTheory.T.invariantsBoundNonsplit_of_setup :
    Hypotheses₂ → ∀ (D : D7) (L : SizeData₂ D) (P : ParameterChoice' D L) (nch : NChoice D)
    (HW : HWOf D.loc) (F : FonOf D.loc D.locA HW) (Cm : CmpOf D.loc D.locA HW F)
    (X : KillingConditions.HubData D) (C₂ : ℝ),
    _root_.GlobalTheory.NLink.SetupAlt L nch HW X C₂ →
    KillingConditions.InvariantsBoundsWithCoarseColumnConstant L X 120
```
- **Why**: `SetupAlt` (`(U1)–(U8)` of `P11.S4.R04.D1(e)`) plus `Hypotheses₂` (`(I)`) are the sole hypotheses; `1 ≤ C₂`, `Conclusion2 D C₂`, `JointParametersHubConditions`, design conditions `(ii)`, and family `(iii)` of `res:P11.S4.R04` are not required.

### 3. `P11.S5.R03` — DEVIATION (`GlobalTheory.T.exists_localPositionData_off_exceptional_primes`)
- **Lean source**:
  - `ExistsLocalSlotDataOffExceptionalPrimesStatement.lean:11-13`:
    `∀ {eps : ℝ} (Fm : FamP eps), ∃ x0 : ℝ, ∀ x ≥ x0, Fm.x1 < x → ∀ (a : Fm.Ix x), AdmissibleParameterJ.JumpConditions (Fm.L x a) → ...`
  - `ParametersExcludedPrimesFewAndSmallAlongFamilyStatement.lean:13-15`:
    `∀ {eps : ℝ} (Fm : FamP eps), ∃ x0 : ℝ, ∀ x ≥ x0, Fm.x1 < x → ∀ i : Fm.Ix x, ∃ exc : Finset ℕ, ...`
  - `AdmissibleParameterJ.lean:173-174`: `JumpConditions`.
- **Why**: `(a)` omitted `JumpConditions` (explicitly remarked only in proof line 299); `(b)(WP)` reused `\rho ∈ \Pl` in the same proposition where `\rho` denotes `(\rho_{i,\pi})`; `(c)` omitted `∃ x_0 : ℝ, ∀ x ≥ x_0`.

### 4. `P11.S5.R03a.L5` — DEVIATION (`GlobalTheory.UseLoc.main`)
- **Lean source**: `Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/AdmissibleOfLargeResidueChar.lean:24-53` and `Formalism/SharpRestriction/LevelLetterCocycles/DecompositionData.lean:191-197`:
```lean
def admG3 : Prop :=
  (∀ x, AbsIrrDistinct (repK D.nd i r x)) ∧
  (∀ x (g : GE D.nd), (mapM (IsLocalRing.residue (D.nd.O i)) (rO D.nd i r x) g).charpoly = ...) ∧
  Submodule.span (kk D.nd i) (Set.range (mapM (IsLocalRing.residue (D.nd.O i)) (rhoO D.nd i ρ π))) = ⊤
```
- **Why**: `(GB)` reused fixed letter `a ∈ \Z`; `(R)` cited only residual-representation and cyclotomic-inertia conditions of `L1`, omitting the first conjunct `AbsIrrDistinct (repK D.nd i r x)` of `admG3`.

### 5. `P11.S5.R04` — DEVIATION (`UpperTheory.N.bound_smallPrime_of_splitBound_cyclotomic_of_level_eq`)
- **Lean source**: `Development/AutomorphicArithmetic/ResidueCharacters/NumRow.lean:70-81`:
  `h₁ h₂ h₃ : ℕ`, `lambdaN` uses `Nat.log l (2 * h)` where `Nat.log l 0 = 0`; `localLevel_eq_smallPrimeLevel` proves only `l ∣ small → s0 i = sl D l`; `DataN.vdel` (`DataN.lean:232-233`) sums over `Finset.Ioo 0 R.t`.
- **Why**: `(i)` used `h_1, h_2, h_3` without non-negativity (`h_k ∈ \N`) and without the Lean totality convention `\floor{\log_\ell 0} := 0`; `δ_ℓ` reused fixed letter `k`; last sentence of `(i)` was ambiguous (`"This applies in particular..."` vs only `s_0(i) = sl(\ell_i)`).

### 6. `P11.S5.R07.D1` — DEVIATION (`Formalism.BasicNotions.NTypes` & `GlobalTheory.Pass.TieInePoly`)
- **Lean source**: `Development/AbelianVarietyTheory/Definitions/NonGaloisDescent/CentralIdemCoeff.lean:66-84`:
```lean
def TieInePoly (D : D7) : Prop :=
  ∀ (i : D.nd.Loc) (w : HeightOneSpectrum (𝓞 D.host.E)) (hw : w ∈ placesOver D.host.E (D.nd.l i))
    (K' : FinExt (D.nd.l i)) (h : (D.nbr i w hw).Kw.1 ≤ K'.1) (hN : (GKin h).Normal)
    (hF : (GKin h).FiniteIndex)
    (hS : ∀ (g : ↥(GK (D.nbr i w hw).Kw)) (c : ↥(K0 K')), ∃ c' : ↥(K0 K'),
      ((D.loc (D.nd.l i)).PD (D.nbr i w hw).Kw).actB g (algebraMap ↥(K0 K') (D.loc (D.nd.l i)).R.B c) =
        algebraMap ↥(K0 K') (D.loc (D.nd.l i)).R.B c')
    ...
```
- **Why**: `(T3)` omitted the Galois-invariance condition `hS` on `K_0(K') ⊆ B`; `D1` reused fixed letters `x` (scale), `a`, `b`, `d`, `u`, and collided `\sigma` (parameter vs inertia element in `(T3)`).

### 7. `P11.S5.R07.L2` — DEVIATION (`GlobalTheory.PassOp.onMt_e0_eq_self_of_mem_zgood_and_eq_zero_of_notMem`)
- **Lean source**: `Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EigenActionAtGoodPoint.lean:45-50`.
- **Why**: Reused fixed letters `a` (in `(B1)`, `(B3)`) and `x` (`x ∈ Z_i`). (Note: TeX unfolds `provisionFortyOne, tie0, adm1, adm5` into `(B1)–(B3)` and states intermediate steps formalized in roots 2–3.)

### 8. `P11.S5.R07.L3` — DEVIATION (`GlobalTheory.T.admBC_of_serLoc`)
- **Lean source**: `Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/BcAllStatement.lean:11-12` and `BcAll.lean:37-161`.
- **Why**: Reused fixed letters `b ∈ \cO\setminus\{0\}` and `x ∈ X^\pi`. (Note: `CentralElt` is supplied by `L1` since `Pend D` is assumed.)

### 9. `P11.S5.R07.L4` — DEVIATION (`GlobalTheory.EtaFromCut.etaBound_of_cut`)
- **Lean source**: `LenUnitLeOfFamily.lean:107-109` and `CongruenceSingleEndomorphism.lean:88-94, 127-142`:
```lean
def CutAt ... := π ∈ Xs ∧ π ∈ D.nd.Z i ∧ (∀ x ∈ Xs, x ∈ D.nd.Z i → x ∈ D.nd.Zgood i) ∧ ...
def CongruenceLocalDecomposition ... :=
  ∃ Xs β b, ∀ π ∈ D.nd.Zgood i, CutAt i k π (Xs π) (β π) (b π) ∧ LocalCongruenceBound CT eta i ρ π (vccCut i (Xs π) π)
theorem etaBound_of_cut : ... CongruenceLocalDecomposition CT i k ρ eta → EtaBound CT i k ρ eta
```
- **Why**: (1) `L4` omitted `\pi ∈ Z_i` (explicit in `CutAt` and required in `L4`'s proof line 95 `\pi ∈ Y_\pi`, since `\pi ∈ X^\pi` leaves `Y_\pi = Z_i \cup (X_i\setminus X^\pi)` without `\pi` if `\pi ∉ Z_i`, in which case `perPoint` fails); (2) reused fixed letter `b_\pi`; (3) omitted the `etaBound_of_cut` wrapper (`LocalCongruenceBound` / `EtaBound` for `\nu = v_{g_h}(\abs G)`).

### 10. `P11.S5.R07.L5` — WRONG (`GlobalTheory.Pass.cutBound_of_steps_alt`)
- **Lean source**: `Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/CutBoundOfSteps.lean:15-78` and `StepsNoCut.lean:38-40`:
```lean
theorem cutBound_of_steps_alt : _root_.GlobalTheory.Pass.NoCutStatement →
    ∀ (D : D7) (P : Pend D) (HW : HWOf D.loc) (F : FonOf D.loc D.locA HW) (CT : ℕ),
    SumRepresentations.adm5 D → ElementDenominator.adm12 D → TieInePoly D → admT (D := D) CT →
    LocalPushoutProposition (D := D) → ResidualAbsIrreducible (D := D) → TypePrimeChoiceLemmas (D := D) →
    admDZ P → GaloisFamilyConditions' (D := D) → admG5 (D := D) → admG6 (D := D) →
    admTB (D := D) HW F → admBK (D := D) → admBC (D := D) →
    LocalGlobalCompatibility' (D := D) → FontaineAtPlacesOverL (D := D) → SumRepresentations.tie0 D → tieChi (D := D) →
    CongruenceAtTypePrimes' (D := D) CT fun i k ρ eta =>
      ∀ π ∈ D.nd.Zgood i, ∀ Xs : Set (D.nd.X i), π ∈ Xs → TypeLocus P i k Xs → LocalCongruenceBound CT eta i ρ π (vccCut i Xs π)
```
- **Why**: Criterion (c)/(b) — printed internal helper claims `(a)` `StepDeg`, `(b)` `LocBoundP`, `(c)` `HfChar` with `C_T = 40` instead of `cutBound_of_steps_alt`. Also prelude reused fixed letter `a`.
- **Proof impact**: `L5.Ledger` added; `P11.S5.R07.L5` listed in `needs_proof_repair`.

### 11. `P11.S5.R07.L6` — WRONG (`GlobalTheory.Pass.GlobalStatement` / `GlobalTheory.T.globalPass_of_globalArtinReciprocity`)
- **Lean source**: `StepsNoCut.lean:18-32` and `ImportsMoreMoreStatement.lean:11-12`:
```lean
def GlobalStatement : Prop :=
  ∀ (D : D7) (i : D.nd.Loc) (r : D.nd.X i → ...) (ρ : D.nd.X i → ...) (π : D.nd.X i) (Xs : Set (D.nd.X i)) (eρ eχ : ℕ),
    GoodR D.nd i r → admG1 i r → ResSpan i ρ π → admG4 i r → admG5 i r →
    TameGeneratorConditions i → admG6 i r → SemisimpleDecomposition i r ρ π → LocalCoefficientCompatibility i →
    (∃ S : IdempotentChoiceData D.nd i, GoodCongruenceObjects D.nd r ρ π S) → π ∈ D.nd.Z i → π ∈ Xs →
    (∀ w (hw : w ∈ placesOver D.host.E (D.nd.l i)), HfChar i w hw ∧
      LocBoundP i w hw r Xs (WpO D.nd i ρ π) eρ ∧ ∀ c ∈ Finset.Icc 1 D.R.t, LocBoundP i w hw r Xs (chiRatO D.nd i c) eχ) →
    Br.sFin D.loc D.nbr i ρ π →
    (∀ e ∈ Finset.Ioo 0 D.R.t, shaLen (D.nd.ldat (D.nd.l i)) (e : ℤ) < ⊤) →
    vccCut i Xs π ≤ (((placesOver D.host.E (D.nd.l i)).ncard * (eρ + D.R.t * eχ) : ℕ) : ℚ) + ...
```
- **Why**: Printed a specialized corollary (`\ell_i = g_h`, `TypeLocus`, `2f(2r+2t)e_{max}`, "In situation of `L5`") instead of general `GlobalStatement` / `globalPass_of_globalArtinReciprocity`.
- **Proof impact**: `L6.Ledger` added; `P11.S5.R07.L6` listed in `needs_proof_repair`.

### 12. `P11.S5.R07` — DEVIATION (`GlobalTheory.T.exists_bound_tieChi_of_prints`)
- **Lean source**: `ImportsFurtherLastStatement.lean:12-13`, `BoundAtTwoAndThreeForFamily.lean:18-26`, `LocalGlobalCompatibility.lean:15-27`:
```lean
theorem _root_.GlobalTheory.T.exists_bound_tieChi_of_prints : Hypotheses₂ → ∃ CT : ℕ,
    ∀ (D : D7) (nch : NChoice D), NormChoiceFacts D nch →
    (tieChi (D := D) ∧ (∃ Q : Pend D, admDZ Q ∧ EigSpan Q) ∧ TieInePoly D ∧ SerLoc D) →
    PairedCharacterConditionAlt (D := D) (8 * (CT : ℝ)) CT
```
- **Why**: Omitted `fin : LocalFinitenessK` of `Hypotheses₂`; hardcoded `C_T = 40` (`C ≥ 320`) in the theorem statement instead of `∃ CT : ℕ` (`C = 8 C_T`, from which `C ≥ 8 C_T` follows); reused fixed letter `x` in `(\rho_x)_{x∈X_i}`.
- **Proof impact**: Updated `res:P11.S5.R07.ledger` noting Step 2's appeal to `L6` now passes through `L5` (`cutBound_of_steps_alt`) + `NoCutStatement` (including `L6`), and listed `P11.S5.R07` in `needs_proof_repair`.

### 13. `P11.S5.R07a` — DEVIATION (`GlobalTheory.ExtraFromFacts.main_alt_alt`)
- **Lean source**: `Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ImportsExtraAlt.lean:18-27`:
```lean
theorem main_alt_alt : Hypotheses₂ → ∃ (C : ℝ) (CT : ℕ), 0 ≤ C ∧
    ∀ (D : D7) (nch : NChoice D), NormChoiceFacts D nch → ... → ExtraAlt D C CT
```
- **Why**: Hardcoded `(C,C_T) = (320,40)` instead of `∃ C ≥ 0, ∃ CT ∈ \N`; inherited omitted `local finiteness` from `R07`; reused fixed letter `x` in `V_{i,x}`.

### 14. `P11.S5.R07b.D1` — DEVIATION (`UpperTheory.GalC.CutD` & `UpperTheory.GalS.thr`)
- **Lean source**: `RhoBar.lean:46-57` (`CutD.Good.nice`), `AutomorphicGaloisAdmissible.lean:18-20` (`Sqf`), and `Transported.lean:11-13`:
```lean
def thr {E : Type} [Field E] [NumberField E] (w : HeightOneSpectrum (𝓞 E)) (n : ℕ) : ℕ :=
  if ∃ p : ℕ, p.Prime ∧ w ∈ placesOver E p ∧ (placesOver E p).ncard = Module.finrank ℚ E ∧ (n = 1 ∨ 16 * n ^ 2 < p) then 2 else 1
```
- **Why**: Criterion (e) — `"the threshold of the record"` was undefined anywhere in Part XI and in Lean is an explicit function `thr(w, dim)`, not a record field.

---

## Proof Repairs Needed (`needs_proof_repair`)

1. **`P11_S5_a` / `P11.S5.R02.L1`**: Proof appeals twice to `"By \cref{res:P11.S4.R04}"` and mentions the set-up, whereas the narrowed statement assumes `StepAD` and the inert/split Theorem N5 implications directly (`res:P11.S5.R02.L1.Ledger`).
2. **`P11_S5_c` / `P11.S5.R07.L5`**: Printed proof proves only the old internal steps `(a)` (`StepDeg`), `(b)` (`LocBoundP`), `(c)` (`HfChar`) and does not assemble `cutBound_of_steps_alt` from `NoCutStatement` (`res:P11.S5.R07.L5.Ledger`).
3. **`P11_S5_c` / `P11.S5.R07.L6`**: Printed proof handles only the level-prime specialization (`#\{w\mid\ell\}=2f`, `e_ρ=2re_{max}`, `e_χ=2e_{max}`) and remains to be generalized to arbitrary `(i, Y, e_ρ, e_χ)` alongside the un-reconstructed block bounds (`res:P11.S5.R07.L6.Ledger`).
4. **`P11_S5_c` / `P11.S5.R07`**: Step 2 of the proof appeals directly to the old level-prime specialization of `P11.S5.R07.L6` (`e_{max}` with `N = n_V+1`, `r' = \floor{N^2/4}`); after correcting `L5` and `L6`, Step 2 should invoke `L5` (`cutBound_of_steps_alt`) with `NoCutStatement` supplied via global Artin reciprocity (`res:P11.S5.R07.ledger`).
