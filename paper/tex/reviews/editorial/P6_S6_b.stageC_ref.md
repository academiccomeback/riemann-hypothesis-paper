# Stage C Blind-Unfolding Referee Report: `P6_S6_b`

Separate blind-unfolding referee pass (Rule 6) auditing Stage C edits to `E:/Riemann Hypothesis/paper/tex/sections/P6_S6_b.tex`.
Blind Lean unfolding notes written BEFORE reading `P6_S6_b.tex`, `P6_S6_b.stageC.md`, or `P6_S6_b.evidence.md`:
`E:/Riemann Hypothesis/paper/tex/build/scratch_ref_stageC_P6_S6_b/blind_lean_notes.md`.

Integrity check (`before_stageC/P6_S6_b.tex` vs post-repair `sections/P6_S6_b.tex`):
- 0 deleted non-Ledger labels (1 added: `res:P6.S6.R10b.L20`).
- 0 lost `\Origin` lines (`31 -> 32`) and 0 lost `\Lean` lines (`32 -> 33`).
- `23/23` unique Lean identifiers in Stage C edits verified via `rhq.py sig`.
- 0 non-ASCII characters in `P6_S6_b.tex`; CRLF preserved (`1603` CRLF, `0` LF-only).
- Compilation `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S6_b.tex" --name P6_S6_b_stCref`: `OK`, `62` pages, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character:"` lines in `main.log`, `0` overfull hboxes `> 10pt` in edited lines (`L20`, `L10`, `Ledger`, `AssemblyLedger`).

---

## STATEMENT AUDIT

Summary of pre-repair verdicts across the 4 audited items:
- `results_audited = 4`: `exact = 1`, `deviations = 1`, `wrong = 2`, `not_checked = 0` (`blockers = 0`, `majors = 2`, `statements_corrected = 3`).

| Label | Kind | Pre-repair verdict | Severity | Summary of finding and in-place repair |
|---|---|---|---|---|
| `res:P6.S6.R10b.L20` | lemma (added) | `DEVIATION` | minor | Hypotheses and `(AR1)`/`(AR2)` conclusions match the composed Lean theorems (`exists_record_theta_all` + `modelsAreCoverSeries_all` + `rulePar_of_pairPar` + `pairing_eq_zero` + `exists_local`), except that the first root `GlobalTheory.PairLift.RuleLift.exists_local` explicitly concludes `IsKAct M τ a ∧ IsKAct M' τ a'` (stability of `kFin M τ` and `kFin M' τ` under the skew-adjoint operators `dπ_τ`), whereas `(a)` omitted skew-adjointness and `(b)` omitted explicit `dπ_τ`-stability/skew-adjointness (leaving it implicit in `(AR2)`). **Repaired in place**: made `IsKAct` (smoothness, stability, and skew-adjointness of `dπ_τ` on `KF_τ(M_T)` in `(a)` and on both `KF_τ(M_S)` and `KF_τ(M_T)` in `(b)`) explicit in the statement. |
| `res:P6.S6.R10b.Ledger` | remark (changed) | `EXACT` | none | Accurately states that `D2` defines grids, `L16`, `L17`, and `L20` prove Steps 1--3 of `L10`, and `L18`, `L19` prove grid realisation and transfer. No open Ledger entry needs restoration. |
| `res:P6.S6.R10b.Inputs` | remark (changed) | `WRONG` | major | Stage C changed `\cref{res:P6.S6.R10b.L1} to \cref{res:P6.S6.R10b.L19}` to `\cref{res:P6.S6.R10b.L1} to \cref{res:P6.S6.R10b.L20}`. In document order (`main.aux`), `L4` is Lemma 0.3, `L5` is Lemma 0.4, `L1` is Lemma 0.5, `L20` is Lemma 0.14, and `L19` is Lemma 0.22; thus the edited text literally printed **"Lemma 0.5 to Lemma 0.14"**, falsely dropping 10 of the 20 lemmas (`L4, L5` and `L10`--`L15, L18, L19`). **Repaired in place** to `\cref{res:P6.S6.R10b.L4} to \cref{res:P6.S6.R10b.L19}` (prints **"Lemma 0.3 to Lemma 0.22"**, covering all 20 lemmas contiguously including `L20` = Lemma 0.14). |
| `res:P6.S6.R10b.AssemblyLedger` | remark (changed) | `WRONG` | major | Same broken document-order range: `\cref{res:P6.S6.R10b.L1}--\cref{res:P6.S6.R10b.L20}` literally printed **"Lemma 0.5--Lemma 0.14"**, excluding Lemmas 0.3--0.4 (`L4, L5`) and Lemmas 0.15--0.22 (`L10`--`L15, L18, L19`) that the proof of Proposition `res:P6.S6.R10b` directly uses. **Repaired in place** to `\cref{res:P6.S6.R10b.L4}--\cref{res:P6.S6.R10b.L19}` (prints **"Lemma 0.3--Lemma 0.22"**). |

### Verbatim `rhq.py` Evidence (Blind Unfolding)

```lean
[theorem] GlobalTheory.PairLift.RuleLift.exists_local  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/PairThetaLiftFactorsThroughIntertwiner.lean:78-97, dom=1)
    78| theorem exists_local {X : ProvA} (hX : ChosenSeries X) (h5 : GlobalTheory.Published.HarishChandraModules)
    79|     (hB : ModelsAreCoverSeries D) (M : DSModel V S) (M' : DSModel W S') (τ : D.what₂.Tau) {aS aT : ℚ}
    80|     (hR : RulePar X (S τ) (S' τ) aS aT) :
    81|     (kFin M τ ≤ M.sm τ ∧ kFin M' τ ≤ M'.sm τ) ∧ ∃ a a', IsKAct M τ a ∧ IsKAct M' τ a' ∧
    82|       AbsIrr (fun X : lieAt V τ => a X) ∧ LocKer M M' τ aS aT a'

[theorem] GlobalTheory.LowerMembersRule.pairing_eq_zero  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/LowerTowerLiftsVanishOnFock.lean:28-77, dom=3)
    28| theorem pairing_eq_zero : ∀ (X : ProvA) (p q r s : ℕ) (lam' : Ix r s → ℚ), Formalism.MainNotions.SchurIrreducible.AdmGK (X.ds r s lam').HK →
    29|     GlobalTheory.PairLift.NoLow X p q lam' → ∀ i : ℕ, 1 ≤ i → i ≤ p → i ≤ q →
    30|     ∀ (D : D7) (V W : HSp D) (S' : D.what₂.Tau → SPar) (M' : DSModel W S') (τ : D.what₂.Tau) (ε : Fin V.rank → Bool)
    31|     (e : Ix (p - i) (q - i) ≃ Fin V.rank) (e' : Ix r s ≃ Fin W.rank) (m' : ℤ) (aS : ℚ)
    32|     (U' : M'.H τ ≃ₗᵢ⋆[ℂ] (X.ds r s lam').U.H) (a' : Matrix (Fin W.rank) (Fin W.rank) ℂ → Module.End ℂ (kFin M' τ))
    33|     (b : LPol W.rank V.rank →ₗ[ℂ] kFin M' τ →ₗ[ℂ] ℂ), SignCompat ε e → SignCompat (M'.ε τ) e' → (m' : ℚ) = 2 * aS →
    34|     Matches (X.ds r s lam') M' τ (plainMat e') m' U' → GlobalTheory.Chain.IoLift.IsKAct M' τ a' →
    35|     (∀ Y ∈ lieAt W τ, ∀ P y, b (locT ε (M'.ε τ) (M'.fr τ * Y * (M'.fr τ)⁻¹) P + ((aS : ℂ) * Y.trace) • P) y +
    36|       b P (a' Y y) = 0) → b = 0

[theorem] GlobalTheory.PairLift.rulePar_of_pairPar  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/CuspAlongOfPairLifts.lean:33-69, dom=1)
    33| theorem rulePar_of_pairPar {X : ProvA} (h3 : Formalism.MainNotions.SchurIrreducible.ArchimedeanRallisUpDownLine X) (h4 : Formalism.MainNotions.SchurIrreducible.ArchimedeanRallisFourth X) (h5 : Formalism.MainNotions.SchurIrreducible.ArchimedeanRallisFifth X)
    34|     {S S' : SPar} {aS aT : ℚ} (h : PairPar S S' aS aT) : RulePar X S S' aS aT

[theorem] GlobalTheory.CoverModel.modelsAreCoverSeries_all  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/ThetaModelsAreCoverDiscreteSeriesOfHarishChandra.lean:9-13, dom=8)
     9| theorem modelsAreCoverSeries_all :
    10|     GlobalTheory.Published.DiscreteSeriesCover → GlobalTheory.Published.HarishChandraModules →
    11|       ∀ D : Formalism.BasicNotions.D7, GlobalTheory.IndefiniteRowSideFullHecke.BarMatrix.ModelsAreCoverSeries D

[theorem] GlobalTheory.Chain.IoLift.kFin_smooth_isKAct  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsIsKActOfStable.lean:38-49, dom=2)
    38| theorem kFin_smooth_isKAct : ∀ (D : D7) (V : HSp D) (S : D.what₂.Tau → SPar) (M : DSModel V S) (τ : D.what₂.Tau) (p q : ℕ) (T : GrpData p q) (R : DSRep T) (φ : Mat p q → Matrix (Fin V.rank) (Fin V.rank) ℂ) (m : ℤ) (U : M.H τ → R.U.H), GlobalTheory.IndefiniteRowSideFullHecke.BarMatrix.Matches R M τ φ m U → kFin M τ ≤ M.sm τ ∧ ∃ a : Matrix (Fin V.rank) (Fin V.rank) ℂ → Module.End ℂ (kFin M τ), IsKAct M τ a

[theorem] GlobalTheory.KFinIrr.absIrr_kFin  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/AbsIrrOfEquiv.lean:82-120, dom=8)
    82| theorem absIrr_kFin : ∀ (D : D7) (V : HSp D) (S : D.what₂.Tau → SPar) (M : DSModel V S) (τ : D.what₂.Tau) (p q : ℕ) (T : GrpData p q) (R : DSRep T) (φ : Mat p q → Matrix (Fin V.rank) (Fin V.rank) ℂ) (m : ℤ) (U : M.H τ ≃ₗ[ℂ] R.U.H) (a : Matrix (Fin V.rank) (Fin V.rank) ℂ → Module.End ℂ (kFin M τ)), GlobalTheory.IndefiniteRowSideFullHecke.BarMatrix.Matches R M τ φ m U → Formalism.MainNotions.SchurIrreducible.IrrGK R.HK → Formalism.MainNotions.SchurIrreducible.AdmGK R.HK → IsKAct M τ a → AbsIrr fun X : lieAt V τ => a X

[theorem] GlobalTheory.Chain.IoLift.UImg.unitaryImage  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsUnitaryImage.lean:131-133, dom=3)
   131| theorem unitaryImage : ∀ p q r s : ℕ, UnitaryImage p q r s

[theorem] GlobalTheory.Chain.IoLift.CoverKernel.coverKer_of_down  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/CoverKerOfDown.lean:122-251, dom=10)
   122| theorem coverKer_of_down : ∀ (X : ProvA) (p q r s : ℕ) (lam : Ix p q → ℚ) (lam' : Ix r s → ℚ), Formalism.MainNotions.SchurIrreducible.ARiiiDown X lam lam' → Formalism.MainNotions.SchurIrreducible.IrrGK (X.ds p q lam).HK → UnitaryImage p q r s → FiniteSupport p q (X.ds r s lam') → TensorForm → CoverKer p q (X.ds r s lam').HK

[theorem] GlobalTheory.Chain.IoLift.KerTransfer.locKer_of_coverKer  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/LocKerOfCoverKer.lean:17-84, dom=1)
    17| theorem locKer_of_coverKer (D : D7) (V W : HSp D) (S S' : D.what₂.Tau → SPar) (M : DSModel V S) (M' : DSModel W S')
    18|     (τ : D.what₂.Tau) (p q r s : ℕ) (T₁ : GrpData p q) (T₂ : GrpData r s) (R₁ : DSRep T₁) (R₂ : DSRep T₂)
    19|     (e : Ix p q ≃ Fin V.rank) (e' : Ix r s ≃ Fin W.rank) (m m' : ℤ) (aS aT : ℚ) (U : M.H τ → R₁.U.H)
    20|     (U' : M'.H τ ≃ₗᵢ⋆[ℂ] R₂.U.H) (κ : LPol W.rank V.rank ≃ₗ[ℂ] Pol p q r s)
    21|     (a' : Matrix (Fin W.rank) (Fin W.rank) ℂ → Module.End ℂ (kFin M' τ)) (hm' : (m' : ℚ) = 2 * aS)
    22|     (h₁ : Matches R₁ M τ (barMat e) m U) (h₂ : Matches R₂ M' τ (plainMat e') m' U')
    23|     (hκ : IsPolyIso (M.ε τ) (M'.ε τ) e e' κ) (ha : IsKAct M' τ a') (hC : CoverKer p q R₂.HK) :
    24|     LocKer M M' τ aS aT a'

[theorem] GlobalTheory.T.no_invariant_pairing_smaller_fock_discreteSeries  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/NoInvariantPairingSmallerFockDiscreteSeriesStatement.lean:10-12, dom=2)
    10| theorem _root_.GlobalTheory.T.no_invariant_pairing_smaller_fock_discreteSeries : ∀ (X : ProvA) (p q r s : ℕ) (lam' : Ix r s → ℚ), Formalism.MainNotions.SchurIrreducible.AdmGK (X.ds r s lam').HK → NoLow X p q lam' → ∀ i : ℕ, 1 ≤ i → i ≤ p → i ≤ q → ∀ b : Formalism.BasicNotions.TH.Pol (p - i) (q - i) r s →ₗ[ℂ] (X.ds r s lam').HK.V →ₛₗ[starRingEnd ℂ] ℂ, (∀ Z ∈ upq r s, ∀ P y, b (fockAct2 (p - i) (q - i) r s Z P) y + b P ((X.ds r s lam').HK.act Z y) = 0) → b = 0

[theorem] GlobalTheory.NoInvPairing.eq_zero_of_noIntw'  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/NoInvariantPairingSmallerFockSource.lean:218-224, dom=29)
   218| theorem eq_zero_of_noIntw' {T₀ : GrpData (p * r + q * s) (p * s + q * r)} {T₁ : GrpData p q}
   219|     (F : FockData T₀ T₁ T₂) (hadm : AdmGK R.HK)
   220|     (hno : ∀ (M : GKMod p q) (f : Pol p q r s →ₗ[ℂ] TensorProduct ℂ M.V R.HK.V),
   221|       IsIntw F M R.HK f → f = 0)
   222|     (b : Pairing p q R) (hb : IsInvPairing R b) : b = 0

[theorem] GlobalTheory.InvPairingTensor.exists_tensor_map  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/ExistsFiniteDimensionalKill.lean:186-249, dom=3)
   186| theorem exists_tensor_map : ∀ (p q r s : ℕ) (T₂ : GrpData r s) (R₂ : DSRep T₂), AdmGK R₂.HK → ∀ (N : Type) [AddCommGroup N] [Module ℂ N] (B : Pol p q r s →ₗ[ℂ] R₂.HK.V →ₛₗ[starRingEnd ℂ] N), (∀ Z ∈ upq r s, ∀ P y, B (fockAct2 p q r s Z P) y + B P (R₂.HK.act Z y) = 0) → ∃ f : Pol p q r s →ₗ[ℂ] TensorProduct ℂ N R₂.HK.V, (∀ Y, f ∘ₗ fockAct2 p q r s Y = TensorProduct.map LinearMap.id (R₂.HK.act Y) ∘ₗ f) ∧ (∀ P y, B P y = TensorProduct.rid ℂ N (TensorProduct.map LinearMap.id (innerₛₗ ℂ (R₂.ι y) ∘ₗ R₂.ι) (f P))) ∧ ∀ (c : Module.End ℂ (Pol p q r s)) (a : Module.End ℂ N), (∀ P y, B (c P) y = a (B P y)) → f ∘ₗ c = TensorProduct.map a LinearMap.id ∘ₗ f
```

Key unfolded structures verified field-by-field (`BarMatrix.lean`, `FiniteSupport.lean`, `CartFrSgn.lean`, `ModelsAreCoverSeries.lean`):
```lean
structure IsKAct (τ : D.what₂.Tau) (a : Matrix (Fin V.rank) (Fin V.rank) ℂ → Module.End ℂ (kFin M τ)) : Prop where
  der : ∀ X ∈ lieAt V τ, ∀ v : kFin M τ,
    HasDerivAt (fun t : ℝ => M.rep τ (NormedSpace.exp (t • X)) (v : M.H τ)) (a X v : M.H τ) 0
  skew : ∀ X ∈ lieAt V τ, ∀ v w : kFin M τ, ⟪a X v, w⟫_ℂ + ⟪v, a X w⟫_ℂ = 0

def LocKer (τ : D.what₂.Tau) (aS aT : ℚ) (a' : Matrix (Fin W.rank) (Fin W.rank) ℂ → Module.End ℂ (kFin M' τ)) : Prop :=
  ∀ (Z₁ Z₂ : Type) [NormedAddCommGroup Z₁] [InnerProductSpace ℂ Z₁] [NormedAddCommGroup Z₂] [InnerProductSpace ℂ Z₂]
    (B₁ : LPol W.rank V.rank →ₗ[ℂ] kFin M' τ →ₗ[ℂ] Z₁) (B₂ : LPol W.rank V.rank →ₗ[ℂ] kFin M' τ →ₗ[ℂ] Z₂),
    IsLocPair M M' τ aS aT a' B₁ → IsLocPair M M' τ aS aT a' B₂ → B₁ ≠ 0 →
      KerLe (fun P y => B₁ P y) fun P y => B₂ P y

-- ModelsAreCoverSeries.lean:520-530
let P : SignedPar V.rank := ⟨nr (M.lam τ), fun a => M.ε τ a.rev,
  GlobalTheory.DSParam.isHCParam_of_isDS _ _ _ _ _ (isEnum_dual (M.enum τ)).1 hσ'⟩
have hP : ∀ a, blockPar P e₁ a = (ofBlocks l₁ l₂ : Ix p q → ℚ) a + c := ...
```

---

## PROOF REVIEW

- **`res:P6.S6.R10b.L20`**: Genuine, complete, step-by-step proof matching the Lean proof architecture (`rulePar_of_pairPar` -> `modelsAreCoverSeries_all` -> `kFin_smooth_isKAct` -> `exists_tensor_map` / `eq_zero_of_noIntw'` / `pairing_eq_zero` for `(a)`; `absIrr_kFin` + `locKer_of_coverKer` + `unitaryImage` + `finiteSupport_of_admissible` + `tensorForm` + `coverKer_of_down` + `exists_local` for `(b)`). Every sign, conjugate-linearity flip (`\overline{c_S \operatorname{tr} Y} = -c_S \operatorname{tr} Y`), trace cancellation (`-c_T \operatorname{tr} X' = c_T \operatorname{tr} X \in i\R`), and adjoint identity (`X^* = J_{s^+,s^-} X^{\mathsf H} J_{s^+,s^-}`) was independently verified against Lean. Four minor exposition/precision defects were repaired in place:
  1. Part `(a)` previously wrote "Comparing the Harish-Chandra parameter of $\mathsf M_T$ with $\lambda_T$ (which differ by the constant shift $c_S$)"; since $\mathbf P_T = \mathrm{signed}(l'_1,l'_2,c_S)^\vee$, it is the **dual** $\mathbf P_T^\vee$ (the parameter of the complex-conjugate model of $\mathsf M_T$) that differs from $\lambda_T$ by $+c_S$ (`ModelsAreCoverSeries.lean:520-530, 547-548`). Repaired, and also clarified on the source side why `barMat` negates $\mathbf P_S$ to $\mathbf P_S^\vee$ while remaining $\C$-linear (`ModelsAreCoverSeries.lean:544-546`).
  2. Part `(a)` previously wrote "with the dual $\mathfrak g_{s^+-i,s^--i}$-action $Z\cdot\mathrm{ev}(\tilde p,v)=\mathrm{ev}(Z\cdot\tilde p,v)$" without noting that precomposition on $\mathrm{Inv}$ is a *right* action (so its transpose is a *left* action without a minus sign, `NoInvariantPairingSmallerFockSource.lean:67-83`), and wrote "a finite-dimensional $K$-isotypic subspace" instead of "a finite sum of $K$-isotypic subspaces of $\mathcal H_T$ (finite-dimensional by admissibility)" (`ExistsFiniteDimensionalKill.lean:115-124`). Both repaired, and the inner-product convention (conjugate-linear in the first slot) noted explicitly.
  3. Opening paragraph now cites both `res:P6.S9.R06.L15` and `res:P6.S6.R10b.L17`~(a)--(b) for $s^++s^-\ge 1$, $t^++t^-\ge 1$ and regularity of $\lambda_S,\lambda_T$.
  4. Part `(b)` now explicitly notes the complexification and $K$-highest-weight-space eigenvalue step for Schur's lemma (`AbsIrrOfEquiv.lean`) and explains why the kernel of the direct-sum evaluation map in `unitaryImage` is $\mathfrak g_{s^+,s^-}$-stable (`ExistsUnitaryImage.lean`).
- **`res:P6.S6.R10b.L10`** (streamlined proof): Steps 1--3 legitimately assemble `res:P6.S6.R10b.L16`~(a)--(d), `res:P6.S6.R10b.L17`~(a)--(b), and `res:P6.S6.R10b.L20`~(b), with all five arrow families `(X), (th), (up), (dn), (col)` matching the oriented data and preserving the Step 1/2/3 structure cited by `P6_S9_b.tex` line 152.
- **No disguised outlines**: No Ledger remark needs restoration.

---

## CHANGED OR ADDED RESULTS

- `res:P6.S6.R10b.L20`
- `res:P6.S6.R10b.Ledger`
- `res:P6.S6.R10b.Inputs`
- `res:P6.S6.R10b.AssemblyLedger`
