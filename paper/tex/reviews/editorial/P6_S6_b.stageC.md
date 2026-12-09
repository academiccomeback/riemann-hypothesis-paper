# Stage C Editorial Backlog Report: `P6_S6_b`

## SUMMARY

Processed the 1 assigned `NEEDS_WRITER.md` row (line 61, from `P6_S9_b` p2) for `P6_S6_b.tex` after reading Pass 3 (`P6_S6_b.tex`, `closure/P6_S6_b.closure.md`, `closure/P6_S6_b.referee3.md`, `P6_S9_b.tex`) and verifying all relevant Lean declarations verbatim via `rhq.py`.

- **1 row written (`WRITTEN`):** Line 61 requested a numbered `(AR1)`, `(AR2)` statement for arbitrary pairs in the block relation / paired step of `res:P6.S9.R06.L15` (Lean `PairLift.rulePar_of_pairPar`, `PairLift.RuleLift.exists_local`, `LowerMembersRule.pairing_eq_zero`), keeping labels `L10`, `L11`, `L13`, `L14`. While Pass 3 had already added `res:P6.S6.R10b.L16` (the block relation along all four grid arrow families) and `res:P6.S6.R10b.L17` (the archimedean Rallis package for paired steps), `res:P6.S6.R10b.L10` still specialized `(AR1)` and `(AR2)` to grid arrows under `(Sz)`. We therefore added and completely proved the new numbered lemma **`res:P6.S6.R10b.L20`** (*The archimedean conditions `(AR1)` and `(AR2)` for paired steps*, right after `res:P6.S6.R10b.L17` and before `res:P6.S6.R10b.L10`), assuming only discrete series covers and Harish-Chandra modules (`res:A.6.1`, `res:A.6.2`):
  - Part `(a)` establishes smoothness/stability of $\mathrm{KF}_\tau(\mathsf M_T)$ and `(AR1)` for any pair $(S,T)$ whose parameters $(\mathbf P_S,\mathbf P_T)$ form a paired step with exponents $(c_S,c_T)$ in the sense of `res:P6.S9.R06.L15` (with $\mathsf M_T$ a model of $T$ and signature $(s^+,s^-)$ of $S$ at $\tau$ equal to the sign counts of $\mathbf P_S$, requiring no model $\mathsf M_S$ of $S$, matching `LowerMembersRule.lowFock` and `pairing_eq_zero`).
  - Part `(b)` establishes both `(AR1)` and `(AR2)` for any pair of discrete series models $(\mathsf M_S,\mathsf M_T)$ whose parameters $(\mathbf P_S,\mathbf P_T)$ at $\tau$ form a paired step with exponents $(c_S,c_T)$ (matching `PairLift.RuleLift.exists_local` + `LowerMembersRule.pairing_eq_zero` composed with `PairLift.rulePar_of_pairPar`, `RealPlaceTheta.exists_record_theta_all`, and `CoverModel.modelsAreCoverSeries_all`).
- **Existing labels preserved:** All existing `\label`, `\Origin`, and `\Lean` lines (in particular `res:P6.S6.R10b.L10`, `L11`, `L13`, `L14`, `L15`) are completely intact. A single clarifying sentence was added in the unnumbered paragraph *The archimedean conditions* noting that `(AR1)` and `(AR2)` depend on $\chi_S,\chi_T$ only through their exponents $(c_S,c_T)\in\Q^2$ at $\tau$; Steps 2 and 3 of the proof of `res:P6.S6.R10b.L10` were streamlined to invoke `res:P6.S6.R10b.L17` and `res:P6.S6.R10b.L20`~(b) (keeping the Step 1/2/3 structure cited by `P6_S9_b.tex` line 152); and the three non-Ledger remarks `res:P6.S6.R10b.Ledger` (`[Note]`), `res:P6.S6.R10b.Inputs`, and `res:P6.S6.R10b.AssemblyLedger` had their range updated to include `L20`.
- **Compilation:** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S6_b.tex" --name P6_S6_b_stC` succeeded cleanly (`OK`, `61` pages, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character:"` lines in `main.log`, `0` non-ASCII characters, CRLF preserved, `0` overfull boxes `> 10pt` in added/edited lines, `32/32` Lean names in `L20`/`L10` verified verbatim via `rhq.py sig`, all references resolved against local labels or `label_index.tsv` except pre-existing `tab:B3-recF`).

## ROW DISPOSITIONS

| Row line | Request | Disposition | Labels / Notes |
|---|---|---|---|
| 61 | numbered `(AR1)`, `(AR2)` statement for pairs in the block relation; cite `P6.S9.R06.L15` | `WRITTEN` | Added and proved `res:P6.S6.R10b.L20` (parts `(a)` for `(AR1)` and `(b)` for `(AR1)`+`(AR2)` for arbitrary paired steps of `res:P6.S9.R06.L15` with exponents $(c_S,c_T)$); streamlined Steps 2--3 of the proof of `res:P6.S6.R10b.L10` to cite `res:P6.S6.R10b.L17` and `res:P6.S6.R10b.L20`~(b). All existing labels (`L10`, `L11`, `L13`, `L14`, `L15`) and their statements/`\Origin`/`\Lean` lines kept intact. |

### Verbatim `rhq.py` evidence

```lean
[def] GlobalTheory.PairLift.PairPar  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/CartFrSgn.lean:42-45, dom=1)
    42| def PairPar (S S' : SPar) (aS aT : ℚ) : Prop :=
    43|   ∃ (t : ℕ) (P P' : SPar), S = dualPar P ∧ S' = dualPar P' ∧
    44|     ((ThetaPar t P P' aT aS ∧ GlobalTheory.SignedHC.FarFrom aT (((t : ℚ) + 3) / 2) P) ∨ ThetaPar t P' P aS aT)

[def] GlobalTheory.PairLift.RulePar  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/CartFrSgn.lean:32-36, dom=2)
    32| def RulePar (X : ProvA) (S S' : SPar) (aS aT : ℚ) : Prop :=
    33|   ∃ (p q r s : ℕ) (l₁ l₂ l₁' l₂' : List ℚ), l₁.length = p ∧ l₂.length = q ∧ l₁'.length = r ∧ l₂'.length = s ∧
    34|     Rule X (ofBlocks l₁ l₂ : Ix p q → ℚ) (ofBlocks l₁' l₂' : Ix r s → ℚ) ∧
    35|     S = dualPar (signed l₁ l₂ aT) ∧ S' = dualPar (signed l₁' l₂' aS)

[structure] GlobalTheory.PairLift.Rule  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/CartFrSgn.lean:23-31, dom=1)
    23| structure Rule (X : ProvA) {p q r s : ℕ} (lam : Ix p q → ℚ) (lam' : Ix r s → ℚ) : Prop where
    24|   pos : 1 ≤ p + q
    25|   pos' : 1 ≤ r + s
    26|   par : IsParam lam
    27|   par' : IsParam lam'
    28|   down : Formalism.MainNotions.SchurIrreducible.ARiiiDown X lam lam'
    29|   line : Formalism.MainNotions.SchurIrreducible.ARiiiLine X lam lam'
    30|   low : NoLow X p q lam'

[def] GlobalTheory.PairLift.NoLow  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/CartFrSgn.lean:18-22, dom=1)
    18| def NoLow (X : ProvA) (p q : ℕ) {r s : ℕ} (lam' : Ix r s → ℚ) : Prop :=
    19|   ∀ i : ℕ, 1 ≤ i → i ≤ p → i ≤ q → ∀ (MM : GKMod (p - i) (q - i))
    20|     (f : Pol (p - i) (q - i) r s →ₗ[ℂ] TensorProduct ℂ MM.V (X.ds r s lam').HK.V),
    21|     Formalism.BasicNotions.TH.IsIntw (X.fock (p - i) (q - i) r s) MM (X.ds r s lam').HK f → f = 0

[theorem] GlobalTheory.RealPlaceTheta.exists_record_theta_all  (Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/ExistsRealDiscreteSeriesDataThetaProperties.lean:19-25, dom=3)
    19| theorem exists_record_theta_all :
    20|     GlobalTheory.Published.DiscreteSeriesCover → GlobalTheory.Published.HarishChandraModules → ∃ X : ProvA, ChosenSeries X ∧ Formalism.MainNotions.SchurIrreducible.ArchimedeanRallisFirst X ∧ Formalism.MainNotions.SchurIrreducible.ArchimedeanRallisSecond X ∧ Formalism.MainNotions.SchurIrreducible.ArchimedeanRallisUpDownLine X ∧ Formalism.MainNotions.SchurIrreducible.ArchimedeanRallisFourth X ∧ Formalism.MainNotions.SchurIrreducible.ArchimedeanRallisFifth X := by

[theorem] GlobalTheory.PairLift.rulePar_of_pairPar  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/CuspAlongOfPairLifts.lean:33-69, dom=1)
    33| theorem rulePar_of_pairPar {X : ProvA} (h3 : Formalism.MainNotions.SchurIrreducible.ArchimedeanRallisUpDownLine X) (h4 : Formalism.MainNotions.SchurIrreducible.ArchimedeanRallisFourth X) (h5 : Formalism.MainNotions.SchurIrreducible.ArchimedeanRallisFifth X)
    34|     {S S' : SPar} {aS aT : ℚ} (h : PairPar S S' aS aT) : RulePar X S S' aS aT := by

[theorem] GlobalTheory.CoverModel.modelsAreCoverSeries_all  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaModelsAreCoverDiscreteSeriesOfHarishChandra.lean:9-13, dom=8)
     9| theorem modelsAreCoverSeries_all :
    10|     GlobalTheory.Published.DiscreteSeriesCover → GlobalTheory.Published.HarishChandraModules →
    11|       ∀ D : Formalism.BasicNotions.D7, GlobalTheory.IndefiniteRowSideFullHecke.BarMatrix.ModelsAreCoverSeries D :=
    12|   modelsAreCoverSeries

[theorem] GlobalTheory.PairLift.RuleLift.exists_local  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/PairThetaLiftFactorsThroughIntertwiner.lean:78-97, dom=1)
    78| theorem exists_local {X : ProvA} (hX : ChosenSeries X) (h5 : GlobalTheory.Published.HarishChandraModules)
    79|     (hB : ModelsAreCoverSeries D) (M : DSModel V S) (M' : DSModel W S') (τ : D.what₂.Tau) {aS aT : ℚ}
    80|     (hR : RulePar X (S τ) (S' τ) aS aT) :
    81|     (kFin M τ ≤ M.sm τ ∧ kFin M' τ ≤ M'.sm τ) ∧ ∃ a a', IsKAct M τ a ∧ IsKAct M' τ a' ∧
    82|       AbsIrr (fun X : lieAt V τ => a X) ∧ LocKer M M' τ aS aT a' := by

[theorem] GlobalTheory.LowerMembersRule.pairing_eq_zero  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/LowerTowerLiftsVanishOnFock.lean:28-77, dom=3)
    28| theorem pairing_eq_zero : ∀ (X : ProvA) (p q r s : ℕ) (lam' : Ix r s → ℚ), Formalism.MainNotions.SchurIrreducible.AdmGK (X.ds r s lam').HK →
    29|     GlobalTheory.PairLift.NoLow X p q lam' → ∀ i : ℕ, 1 ≤ i → i ≤ p → i ≤ q →
    30|     ∀ (D : D7) (V W : HSp D) (S' : D.what₂.Tau → SPar) (M' : DSModel W S') (τ : D.what₂.Tau) (ε : Fin V.rank → Bool)
    31|     (e : Ix (p - i) (q - i) ≃ Fin V.rank) (e' : Ix r s ≃ Fin W.rank) (m' : ℤ) (aS : ℚ)
    32|     (U' : M'.H τ ≃ₗᵢ⋆[ℂ] (X.ds r s lam').U.H) (a' : Matrix (Fin W.rank) (Fin W.rank) ℂ → Module.End ℂ (kFin M' τ))
    33|     (b : LPol W.rank V.rank →ₗ[ℂ] kFin M' τ →ₗ[ℂ] ℂ), SignCompat ε e → SignCompat (M'.ε τ) e' → (m' : ℚ) = 2 * aS →
    34|     Matches (X.ds r s lam') M' τ (plainMat e') m' U' → GlobalTheory.Chain.IoLift.IsKAct M' τ a' →
    35|     (∀ Y ∈ lieAt W τ, ∀ P y, b (locT ε (M'.ε τ) (M'.fr τ * Y * (M'.fr τ)⁻¹) P + ((aS : ℂ) * Y.trace) • P) y +
    36|       b P (a' Y y) = 0) → b = 0 := by

[structure] GlobalTheory.Chain.IoLift.IsKAct  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/FiniteSupport.lean:96-100, dom=1)
    96| structure IsKAct (τ : D.what₂.Tau) (a : Matrix (Fin V.rank) (Fin V.rank) ℂ → Module.End ℂ (kFin M τ)) : Prop where
    97|   der : ∀ X ∈ lieAt V τ, ∀ v : kFin M τ,
    98|     HasDerivAt (fun t : ℝ => M.rep τ (NormedSpace.exp (t • X)) (v : M.H τ)) (a X v : M.H τ) 0
    99|   skew : ∀ X ∈ lieAt V τ, ∀ v w : kFin M τ, ⟪a X v, w⟫_ℂ + ⟪v, a X w⟫_ℂ = 0

[def] GlobalTheory.Chain.IoLift.AbsIrr  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/FiniteSupport.lean:21-24, dom=1)
    21| def AbsIrr {G K : Type} [AddCommGroup K] [Module ℂ K] (a : G → Module.End ℂ K) : Prop :=
    22|   (∀ N : Submodule ℂ K, (∀ g, ∀ x ∈ N, a g x ∈ N) → N = ⊥ ∨ N = ⊤) ∧
    23|     ∀ T : Module.End ℂ K, (∀ g, T ∘ₗ a g = a g ∘ₗ T) → ∃ c : ℂ, T = c • LinearMap.id

[def] GlobalTheory.Chain.IoLift.LocKer  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/FiniteSupport.lean:124-129, dom=1)
   124| def LocKer (τ : D.what₂.Tau) (aS aT : ℚ) (a' : Matrix (Fin W.rank) (Fin W.rank) ℂ → Module.End ℂ (kFin M' τ)) : Prop :=
   125|   ∀ (Z₁ Z₂ : Type) [NormedAddCommGroup Z₁] [InnerProductSpace ℂ Z₁] [NormedAddCommGroup Z₂] [InnerProductSpace ℂ Z₂]
   126|     (B₁ : LPol W.rank V.rank →ₗ[ℂ] kFin M' τ →ₗ[ℂ] Z₁) (B₂ : LPol W.rank V.rank →ₗ[ℂ] kFin M' τ →ₗ[ℂ] Z₂),
   127|     IsLocPair M M' τ aS aT a' B₁ → IsLocPair M M' τ aS aT a' B₂ → B₁ ≠ 0 →
   128|       KerLe (fun P y => B₁ P y) fun P y => B₂ P y

[theorem] GlobalTheory.Chain.IoLift.CoverKernel.coverKer_of_down  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/CoverKerOfDown.lean:122-251, dom=10)
   122| theorem coverKer_of_down : ∀ (X : ProvA) (p q r s : ℕ) (lam : Ix p q → ℚ) (lam' : Ix r s → ℚ), Formalism.MainNotions.SchurIrreducible.ARiiiDown X lam lam' → Formalism.MainNotions.SchurIrreducible.IrrGK (X.ds p q lam).HK → UnitaryImage p q r s → FiniteSupport p q (X.ds r s lam') → TensorForm → CoverKer p q (X.ds r s lam').HK := by

[theorem] GlobalTheory.NoInvPairing.eq_zero_of_noIntw'  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/NoInvariantPairingSmallerFockSource.lean:218-224, dom=29)
   218| theorem eq_zero_of_noIntw' {T₀ : GrpData (p * r + q * s) (p * s + q * r)} {T₁ : GrpData p q}
   219|     (F : FockData T₀ T₁ T₂) (hadm : AdmGK R.HK)
   220|     (hno : ∀ (M : GKMod p q) (f : Pol p q r s →ₗ[ℂ] TensorProduct ℂ M.V R.HK.V),
   221|       IsIntw F M R.HK f → f = 0)
   222|     (b : Pairing p q R) (hb : IsInvPairing R b) : b = 0 :=
   223|   eq_zero_of_noIntw R hadm (fun M f h1 h2 => hno M f ⟨h1, h2⟩) b hb
```

## CHANGED OR ADDED RESULTS

res:P6.S6.R10b.L20

## LEDGER IMPACT

none (`P6_S6_b.tex` already had 0 Ledger remarks before Stage C and still has 0 after Stage C; the non-Ledger `[Note]` remark `res:P6.S6.R10b.Ledger` and explanatory remarks `res:P6.S6.R10b.Inputs` and `res:P6.S6.R10b.AssemblyLedger` were updated to include `res:P6.S6.R10b.L20` in their range).
