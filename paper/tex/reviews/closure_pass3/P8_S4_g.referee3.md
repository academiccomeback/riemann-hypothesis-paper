# Pass 3 Referee Report: `P8_S4_g`

Blind unfolding notes written prior to reading `P8_S4_g.tex`, `P8_S4_g.closure.md`, or Pass 3 of `P8_S4_g.evidence.md`: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P8_S4_g/blind_lean_notes.md`.
Mechanical diff check (`diff_changed_labels.py P8_S4_g`): 0 deleted non-Ledger labels, 0 lost `\Origin`/`\Lean` lines, 1 Ledger remark before/after (`rem:P8.S4.R31.ledger`).
Build after referee repairs (`build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P8_S4_g.tex" --name P8_S4_g_g`): OK, 50 pages, 0 undefined control sequences, 0 multiply defined labels, 0 missing characters, 0 live dangling cross-references across all section files, 2 pre-existing overfull boxes > 10pt (max 16pt), 0 CRLF bytes, 0 new non-ASCII bytes.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P8.S4.R31.L2` | `ReciprocityTheory.ChartRestriction.DS.Mult1.TopH.minorsOn_of_DD` | EXACT | Statement unchanged in Pass 3; matches `MinorsOn D X` obtained by composing `minorsOn_of_DD` with `minors_DD` (its second `\Lean` root) as in `theoremM_of` under `IsDiag D`, `SqIntG D X`, `aM k r ≤ X.a`. Inner-product conventions converted consistently. | None to statement (proof Step 4(i) updated for `res:P8.S4.R27.L14` status). |
| `res:P8.S4.R31.L7` | `GlobalTheory.T.capelliEigenfunction_pow_smul_comp_polyFamily_eigenSum` | WRONG | Symbol clash in part (c): `$Y$` used simultaneously for the real spectral variable in `$\mathcal C(Y)f=\bigl(\prod_s(Y+\lambda'_s)\bigr)f$` and for the finite set `$Y\subset\R$` of word letters in the next sentence; also `$\mathsf A_0\in\R$`, `$P_0,d_A\in\N$`, `$\lambda'\in\R^N$` were unintroduced in (c). Parts (a) and (b) matched Lean exactly. | Renamed spectral variable in (c) from `$Y$` to `$y\in\R$` and explicitly quantified `$\mathsf A_0\in\R$`, `$P_0,d_A\in\N$`, `$\lambda,\lambda'\in\R^N$` in (c). |
| `res:P8.S4.R31.L8` | `GlobalTheory.WigSh.exists_shifted_types_lower_bound` | EXACT | All clauses of (a), (b), (c) match `exists_shifted_types_lower_bound`, `WigMap`, `amapsShExists` (`AmapsShExists`, `AmapsSh`), and `wignerShiftedPlacesExist_proof` (`ShiftExists`) field-by-field. | None to statement (proof of (a) strengthened). |
| `res:P8.S4.R31.L9` | `Formalism.FourierDecayAlt.P.lemma_s_of_parts` | EXACT | All clauses of (a) and (b) match `LemmaSOfSteps`, `StepOne`, `StepUp`, `CorSOfLemmaS`, `NormAtShOfAmaps`, `bigCellJetBound_shiftedTypePlace`, `JetBoundShifted.main`, and `JetConstSq.main`; explicit constants $C_2=40.5/\pi$ and $C_4=40+C_\Lambda+C_2+2C_3(C_0+9)$ are literally the witnesses proved in `MinLeTruncatedExponential.lean` and `ImportsAlt.lean`. | None. |
| `res:P8.S4.R31.L10` | `GlobalTheory.T.bigCell_integral_topDensity_eq_levelZero` | WRONG | Symbol clash in part (b): the compactly supported regular coefficient was denoted `$G$`, clashing with the fixed ambient unitary group `$G=\U(H)$` introduced at line 6 and used in the definition of compactly supported regular coefficient (line 302) and in L10(a),(c). Also `$\mathsf A\in\R$`, `$M\in\N$` in (a) and `$\mathsf A\in\R$` in (c) were not explicitly introduced. | Renamed the function `$G$` to `$H$` in L10(b) and its proof (lines 469, 492, 499), and explicitly quantified `$\mathsf A\in\R$`, `$M\in\N$` in (a) and `$\mathsf A\in\R$` in (c). |
| `res:P8.S4.R31.L11` | `GlobalTheory.T.wordBound_compactSupportCoefficients` | WRONG | Symbol clash in the statement: `$P$` was used simultaneously for the model parameter tuple `$P=(k,r_S,\mathsf T,\mathsf T',\mathbf u,\mathbf u')$` and for the scalar polynomial coefficient `$P(g)$` in `(each term having the form $P(g)R_u$ ...)` in the same sentence, with `$u$` unintroduced. Mathematical content matches `wordBound_compactSupportCoefficients` specialized via `basicOperators_polynomialLift_no_inversePower` (`a = fun _ => 0`). | Replaced `$P(g)R_u$` with `$q(g)R_{X_1}\cdots R_{X_s}$` (`$X_\iota\in\Lie G$`, `$s\le\abs wN$`, `$q$` polynomial of total degree `$\le8\abs w(r_S+1)N$` in `$(g_{ab},\bar g_{ab})$`, adjoint coefficient `$\overline{q(g)}$`). |
| `res:P8.S4.R31` | `GlobalTheory.BpDiscreteSeriesTwoInputs.pointwise_bound_discreteSeries` | EXACT | Statement unchanged in Pass 3; matches `ThmBpDS`, `pointwise_bound_eigenfunction`, `NFTopDomAll`, `xiExists`, `thmM`, `wave_bessel_period_threshold`, and `uniform_bessel_rank_three_of_inputs` field-by-field (`rem:P8.S4.R31.read`(a) explicitly notes that the first Lean root is the conditional form of (C) while the second root `discreteSeriesCoef_pointwiseBound` is the unconditional form). | None to statement. |

### Verbatim `rhq.py` evidence for WRONG results

1. **`res:P8.S4.R31.L7`** (first root + part (c) companion):
```lean
[theorem] GlobalTheory.T.capelliEigenfunction_pow_smul_comp_polyFamily_eigenSum  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/CapelliEigenfunctionPowSmulCompPolyFamilyEigenSuStatement.lean:8-10, dom=63)
     8| theorem _root_.GlobalTheory.T.capelliEigenfunction_pow_smul_comp_polyFamily_eigenSum : ∀ (k r : ℕ) (Wp Wq : Type) [NormedAddCommGroup Wp] [InnerProductSpace ℂ Wp] [NormedAddCommGroup Wq] [InnerProductSpace ℂ Wq] [FiniteDimensional ℂ Wp] [FiniteDimensional ℂ Wq] (Wq' : Type) [NormedAddCommGroup Wq'] [InnerProductSpace ℂ Wq'] [FiniteDimensional ℂ Wq'] (z z' : Fin (2 * r + k + 1) → ℂ) (lam : Fin (2 * r + k + 1) → ℝ) (A₀ : ℝ) (p₀ dA : ℕ) (f : B.Mat k r → (Wq →L[ℂ] Wp)) (Aop : B.Mat k r → (Wq' →L[ℂ] Wq)), (∀ s t, s ≠ t → 2 * (((2 * r + 2) * p₀ + dA : ℕ) : ℝ) < |lam s - lam t|) → (B.CkOn ⊤ (B.GV k r) (f) ∧ ∀ m : ℕ, B.InCC (A₀) m (f)) → (∀ Y : ℝ, ∀ g ∈ B.GV k r, Q.CV k r (Y : ℂ) (f) g = ((∏ s, (Y + lam s) : ℝ) : ℂ) • (f) g) → (∃ (n₁ : ℕ) (c : Fin n₁ → B.Mat k r → ℂ) (L : Fin n₁ → (Wq' →L[ℂ] Wq)), (∀ i, U.IsPolyDeg dA (c i)) ∧ ∀ g, Aop g = ∑ i, c i g • L i) → (∃ (N₀ : ℕ) (Fi : Fin N₀ → B.Mat k r → (Wq' →L[ℂ] Wp)) (ν : Fin N₀ → Fin (2 * r + k + 1) → ℤ), (∀ i s, |ν i s| ≤ (((2 * r + 2) * p₀ + dA : ℕ) : ℤ)) ∧ (∀ i, (B.CkOn ⊤ (B.GV k r) (Fi i) ∧ ∀ m : ℕ, B.InCC (A₀ - (((2 * r + 2) * p₀ + dA : ℕ) : ℝ)) m (Fi i))) ∧ (∀ i, (∀ Y : ℝ, ∀ g ∈ B.GV k r, Q.CV k r (Y : ℂ) (Fi i) g = ((∏ s, (Y + lam s + (ν i s : ℝ)) : ℝ) : ℂ) • (Fi i) g)) ∧ ∀ g ∈ B.GV k r, (fun g => ((Gf k r z z' g ^ p₀ : ℝ) : ℂ) • (f g).comp (Aop g)) g = ∑ i, Fi i g)

[theorem] GlobalTheory.energy_bound_gfPow_smul_comp_polyOp  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/EnergyBoundPolynomialWeightPowCapelliEigen.lean:12-38, dom=85)
    12| theorem energy_bound_gfPow_smul_comp_polyOp : GlobalTheory.HCXi.BesselXiIntegrable → ∀ (Wp Wq : Type) [NormedAddCommGroup Wp] [InnerProductSpace ℂ Wp] [NormedAddCommGroup Wq] [InnerProductSpace ℂ Wq] [FiniteDimensional ℂ Wp] [FiniteDimensional ℂ Wq] (Wf : Type) [NormedAddCommGroup Wf] [InnerProductSpace ℂ Wf] [FiniteDimensional ℂ Wf] (P : M.Par) (p : KB.Pl P Wp Wq) (lam lam' : Fin (2 * P.r + P.k + 1) → ℝ) (cs A₀ : ℝ) (p₀ dA : ℕ) (nn : ℝ → ℝ) (f : B.Mat P.k P.r → (Wf →L[ℂ] Wp)) (Aop : B.Mat P.k P.r → (Wq →L[ℂ] Wf)) (Y : Finset ℝ) (N : ℕ), (∃ (n₁ : ℕ) (c : Fin n₁ → B.Mat P.k P.r → ℂ) (L : Fin n₁ → (Wq →L[ℂ] Wf)), (∀ i, U.IsPolyDeg dA (c i)) ∧ ∀ g, Aop g = ∑ i, c i g • L i) → B.CkOn ⊤ (B.GV P.k P.r) f → (∀ m : ℕ, B.InCC A₀ m f) → (∀ Y : ℝ, ∀ g ∈ B.GV P.k P.r, Q.CV P.k P.r (Y : ℂ) (f) g = ((∏ s, (Y + lam' s) : ℝ) : ℂ) • (f) g) → (∀ s t, s ≠ t → 2 * cs ≤ |lam s - lam t|) → (∀ s, |lam' s - lam s| + (((2 * P.r + 2) * p₀ + dA : ℕ) : ℝ) ≤ cs - 1) → B.AB P.k P.r ≤ A₀ - (((2 * P.r + 2) * p₀ + dA : ℕ) : ℝ) → (∀ y : ℝ, ∏ s, (|y + lam s| + cs) ≤ nn y) → ∀ w, TBB.AdmW P p.l0 Y w → w.length ≤ N → (p.RR (fun g => ((Gf P.k P.r p.T.base.z p.T.base.z' g ^ p₀ : ℝ) : ℂ) • (f g).comp (Aop g)) 0 w [] []).re ≤ TBB.normC nn w * (B.beta p.T.base (fun g => ((Gf P.k P.r p.T.base.z p.T.base.z' g ^ p₀ : ℝ) : ℂ) • (f g).comp (Aop g)) (fun g => ((Gf P.k P.r p.T.base.z p.T.base.z' g ^ p₀ : ℝ) : ℂ) • (f g).comp (Aop g))).re
```
(In Lean, the inner `∀ Y : ℝ` shadows the outer `(Y : Finset ℝ)` cleanly by lexical scoping; in printed prose, reusing `$Y$` for both in the same paragraph is an ambiguous symbol clash.)

2. **`res:P8.S4.R31.L10`** (first root + part (b) companion):
```lean
[theorem] GlobalTheory.T.bigCell_integral_topDensity_eq_levelZero  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/BigCellIntegralTopDensityEqLevelZeroStatement.lean:8-10, dom=12)
     8| theorem _root_.GlobalTheory.T.bigCell_integral_topDensity_eq_levelZero : GlobalTheory.HCXi.BesselXiIntegrable → P5.ThmPActualCpt → ∀ Cb : ℝ, ∃ Cc : ℝ, ∀ (Wp Wq : Type) [NormedAddCommGroup Wp] [InnerProductSpace ℂ Wp] [NormedAddCommGroup Wq] [InnerProductSpace ℂ Wq] [FiniteDimensional ℂ Wp] [FiniteDimensional ℂ Wq] (P : M.Par) (p : KB.Pl P Wp Wq) (f : B.Mat P.k P.r → (Wq →L[ℂ] Wp)) (χ : ℝ → ℝ) (A : ℝ) (N : ℕ) (w : List C.Letter), KB.InDDplus2 P p.l0 p.T.base Cb p.Θ → C6.IsCut0 χ → B.CkOn ⊤ (B.GV P.k P.r) f → (∀ m : ℕ, B.InCC A m f) → Cc * ((P.r : ℝ) + 1) ^ 4 * ((N : ℝ) * (2 * (P.r : ℝ) + P.k + 1) ^ 2 + (2 * (P.r : ℝ) + P.k + 1) ^ 3) ≤ A → KB.CutWord P p.l0 w → w.length ≤ N → ((∀ᶠ ε in 𝓝[>] (0 : ℝ), AEStronglyMeasurable (fun c : Fin (P.r + 1) → ℂ => TBB.Ew p (fun _ => 1) (D.cutF p.T.base χ f ε) (P.r + 1) w (TBB.bigPt P.r c)) volume) ∧ ∃ h : (Fin (P.r + 1) → ℂ) → ℝ, Integrable h ∧ ∀ᶠ ε in 𝓝[>] (0 : ℝ), ∀ᵐ c : Fin (P.r + 1) → ℂ, ‖TBB.Ew p (fun _ => 1) (D.cutF p.T.base χ f ε) (P.r + 1) w (TBB.bigPt P.r c)‖ ≤ h c) → ∫ c : Fin (P.r + 1) → ℂ, TBB.Ew p (fun _ => 1) f (P.r + 1) w (TBB.bigPt P.r c) = (p.RR f 0 w [] []).re

[theorem] GlobalTheory.T.latticeSum_of_compactCoefficient_positivity  (Development/AbelianVarietyTheory/Proofs/FlagMeasures/LatticeSumOfCompactCoefficientPositivityStatement.lean:7-9, dom=81)
     7| theorem _root_.GlobalTheory.T.latticeSum_of_compactCoefficient_positivity : P5.ThmPActualCpt → ∀ (Wp Wq : Type) [NormedAddCommGroup Wp] [InnerProductSpace ℂ Wp] [NormedAddCommGroup Wq] [InnerProductSpace ℂ Wq] [FiniteDimensional ℂ Wp] [FiniteDimensional ℂ Wq] (P : M.Par) (p : KB.Pl P Wp Wq) (nn : ℝ → ℝ) (G : B.Mat P.k P.r → (Wq →L[ℂ] Wp)) (Y : Finset ℝ) (K N : ℕ) (Cb : ℝ), KB.InDDplus2 P p.l0 p.T.base Cb p.Θ → KB.CptCoef p.T.base G → (∀ y, 0 < nn y) → TBB.BlockGrowthBound p nn G Y K N
```
(In Lean, the ambient group is `B.GV P.k P.r`, so the function parameter `G` does not clash; in `P8_S4_g.tex`, `$G=\U(H)$` is fixed globally at line 6, so copying Lean's parameter name `$G$` into L10(b) creates a symbol clash.)

3. **`res:P8.S4.R31.L11`**:
```lean
[theorem] GlobalTheory.T.wordBound_compactSupportCoefficients  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/WordBoundCompactSupportCoefficientsStatement.lean:6-8, dom=341)
     6| theorem _root_.GlobalTheory.T.wordBound_compactSupportCoefficients : ∀ a : ℕ → ℕ, BasicLiftAll a → ∀ (Wp Wq : Type) [NormedAddCommGroup Wp] [InnerProductSpace ℂ Wp] [NormedAddCommGroup Wq] [InnerProductSpace ℂ Wq] [FiniteDimensional ℂ Wp] [FiniteDimensional ℂ Wq] (P : M.Par) (p : KB.Pl P Wp Wq) (w : List C.Letter), KB.CutWord P p.l0 w → ∃ (C : ℝ) (J : ℕ) (Θs : List (B.DiffOp P.k P.r Wp Wq)), WordBound p (a P.r) w C J Θs (fun φ f => ContDiff ℝ ((⊤ : ℕ∞) : WithTop ℕ∞) φ ∧ KB.CptCoef p.T.base f)

[def] Formalism.FourierDecayAlt.P.CutMP.PolyOp  (Formalism/HermitianCurvature/HermitianCurvatureProofs/CutJDHatOpA.lean:11-16, dom=1)
    11| def PolyOp {k r : ℕ} {Wp Wq : Type} [NormedAddCommGroup Wp] [InnerProductSpace ℂ Wp]
    12|     [NormedAddCommGroup Wq] [InnerProductSpace ℂ Wq] [FiniteDimensional ℂ Wq] (o κ : ℕ) (Θ : B.DiffOp k r Wp Wq) : Prop :=
    13|   ∀ Tm ∈ Θ, Tm.word.length ≤ o ∧ ∃ P : B.Mat k r → ℂ, U.IsPolyDeg κ P ∧
    14|     (∀ g, Tm.coef g = P g • ContinuousLinearMap.id ℂ (Wq →L[ℂ] Wp)) ∧
    15|     ∀ g, Tm.coefAdj g = star (P g) • ContinuousLinearMap.id ℂ (Wq →L[ℂ] Wp)

   252| structure DTerm (k r : ℕ) (Wp Wq : Type) ... where
   256|   word : List (Mat k r)
   257|   word_lie : ∀ X ∈ word, inLie k r X
   263| def opApply (Θ : DiffOp k r Wp Wq) (F : Mat k r → (Wq →L[ℂ] Wp)) (g : Mat k r) : Wq →L[ℂ] Wp :=
   264|   (Θ.map fun T => T.coef g (Rw T.word F g)).sum
```
(Copying `P` from `PolyOp` into the sentence that already fixes the parameter tuple `$P=(k,r_S,\mathsf T,\mathsf T',\mathbf u,\mathbf u')$` produced a direct symbol clash.)

---

## PROOF REVIEW

1. **`res:P8.S4.R31.L7`, `res:P8.S4.R31.L10`, `res:P8.S4.R31.L11` — severity `blocker` (3 statement symbol-clash findings)**
   - **Issue**: As documented in `## STATEMENT AUDIT` above: L7(c) clashed `$Y$` (real spectral variable vs finite letter set) and left `$\mathsf A_0, P_0, d_A, \lambda'$` unintroduced; L10(b) clashed `$G$` with the ambient group `$G=\U(H)$`; L11 clashed `$P$` (parameter tuple vs scalar polynomial `$P(g)$`) and left `$u$` in `$R_u$` unintroduced.
   - **Fix applied**: Repaired all three statements in place (and updated `$G\to H$` in the proof of L10(b),(c)).

2. **`res:P8.S4.R31.L7`(a) proof (line 338) — severity `major`**
   - **Issue**: Line 338 stated `$\mathcal C(Y)=\operatorname{qdet}E(Y-\tfrac{N-1}2)$` alongside `$\mu_s=\lambda_s+\nu_s-\tfrac{N-1}2$`. Evaluating $\operatorname{qdet}E(u)=\prod_s(u+\mu_s)$ at $u=Y-\tfrac{N-1}2$ would give $\prod_s(Y+\lambda_s+\nu_s-(N-1))$, contradicting line 14 and Lean `Q.uC`:
```lean
[def] Formalism.FourierDecayAlt.Q.CV  (Formalism/HermitianCurvature/StatementQ.lean:196-197, dom=1)
   196| def CV (k r : ℕ) (Y : ℂ) (f : Mx k r → E) : Mx k r → E := capL k r 0 (uC k r 0 Y) f
[def] Formalism.FourierDecayAlt.Q.uC  (Formalism/HermitianCurvature/StatementQ.lean:158-159, dom=1)
   158| def uC (k r : ℕ) (i : Fin (r + 1)) (Y : ℂ) : ℂ := Y + ((mdim k r i : ℂ) - 1) / 2
```
   - **Fix applied**: Corrected line 338 to `$\mathcal C(Y)=\operatorname{qdet}E(Y+\tfrac{N-1}2)$, so that at $u=Y+\tfrac{N-1}2$ one has $u+\mu_s=Y+\lambda_s+\nu_s$`.

3. **`res:P8.S4.R31.L8`(a) proof (lines 373, 379) — severity `major`**
   - **Issue**: Line 373 delegated `Formalism.FourierDecayAlt.P.branching_decomposition` (`dom=74`) solely to `\LeanRef` without citing the classical Weyl branching theorem `\cref{res:A.6.7}(d)`, and line 379 asserted the Gelfand--Tsetlin Wigner projection formula $(P_a(0,\dots,0,v))_n=w^+(\tilde L,\mathbf M,a)v$ behind `\LeanRef{pieri_step_raise}` without giving the actual last-row Capelli comatrix residue proof from Lean:
```lean
[theorem] GlobalTheory.T.capelli_comatrix_last_row_inverts_casimir  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/CapelliComatrixLastRowInvertsCasimirStatement.lean:6-8, dom=1)
     6| theorem _root_.GlobalTheory.T.capelli_comatrix_last_row_inverts_casimir : ... ∃ K : ℂ → ((PiLp 2 (fun _ : Fin (n + 1) => V)) →ₗ[ℂ] V), (∀ u x, K u ((u - 0) • x + Om x) = (∏ j, (u + m j)) • x (Fin.last n)) ∧ ∀ u v, K u (PiLp.single 2 (Fin.last n) v) = qdet (fun a b : Fin n => E a.castSucc b.castSucc) (u - 1) v

[theorem] GlobalTheory.T.starProjection_splitCasimir_raising_last  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/StarProjectionSplitCasimirRaisingLastStatement.lean:8-10, dom=6)
     8| theorem _root_.GlobalTheory.T.starProjection_splitCasimir_raising_last : ... (Module.End.eigenspace Om (β + L l + 0)).starProjection (PiLp.single 2 (Fin.last n) v) (Fin.last n) = (GlobalTheory.WigSh.wP L M l : ℂ) • v
```
   - **Fix applied**: Cited `\cref{res:A.6.7}(d)` for Weyl branching and `\cref{res:A.6.22}` for Pieri's rule, and wrote out the 4-line last-row Capelli comatrix residue proof of $(P_ax_0)_n=w^+(\tilde L,\mathbf M,a)v$ in Step~1 of L8(a).

4. **`res:P8.S4.R31.L10`(a) proof (lines 488, 490) — severity `major`**
   - **Issue**: (i) Line 488 wrote `$\mathcal C(\mathsf A_B,4)$` when citing continuity of $\beta_{\mathcal D}$ (`res:P8.S4.R27.L12`(a)), whereas `res:P8.S4.R27.L12`(a) and `LevelZeroApprox.beta_approx` use `$\mathcal C(\mathsf A_B,5)$`:
```lean
    81|   have lo : ∀ {F : B.Mat k r → (Wq →L[ℂ] Wp)} {c : ℝ},
    82|       B.CCle (B.AB k r) (5 + w.length * (2 * r + k + 1)) F c → B.CCle (B.AB k r) 5 F c :=
```
   (ii) Line 490 wrote the non-strict inequality `$\varepsilon_1\le\delta\varepsilon_2$` for differential-operator locality, whereas locality requires agreement on an open neighbourhood of $\operatorname{supp}(f_{\varepsilon_2})$, i.e. strict `$\varepsilon_1<\delta\varepsilon_2$`:
```lean
[theorem] GlobalTheory.T.levelZeroPairing_cutoff_locality  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/LevelZeroPairingCutoffLocalityStatement.lean:6-8, dom=2)
     6| theorem _root_.GlobalTheory.T.levelZeroPairing_cutoff_locality : ... 0 < ε → 0 < ε₁ → ε₁ < δ * ε → B.CkOn ⊤ (B.GV P.k P.r) F → B.beta p.T.base (List.foldr (fun (a : Bool × ℝ) G => s • Q.CV P.k P.r (a.2 : ℂ) G) ((D.cutF p.T.base χ F ε₁)) w) (D.cutF p.T.base χ F ε) = B.beta p.T.base (List.foldr (fun (a : Bool × ℝ) G => s • Q.CV P.k P.r (a.2 : ℂ) G) (F) w) (D.cutF p.T.base χ F ε)
```
   - **Fix applied**: Changed `$\mathcal C(\mathsf A_B,4)$` to `$\mathcal C(\mathsf A_B,5)$` on line 488 and rewrote Step~3 (line 490) using $\varepsilon_1=\delta\varepsilon/2<\delta\varepsilon$ directly (matching `BigCellIntegralTopDensityEqLevelZero.lean` lines 82–95).

5. **`res:P8.S4.R31.L11` proof (line 514) and `rem:P8.S4.R31.ledger` (L2) (line 717) — severity `major`**
   - **Issue**: Dangling cross-reference `\cref{rem:P8.S4.R27.L2.ledger}` (deleted in `P8_S4_d.tex` because `res:P8.S4.R27.L15`(ii)(a) is now proved there; verified live across all section `.tex` files).
   - **Fix applied**: Removed both references to `rem:P8.S4.R27.L2.ledger`, noting that `res:P8.S4.R27.L15`(ii)(a) is already proved.

6. **`res:P8.S4.R31.L11` Step 1 (line 516) and `rem:P8.S4.R31.ledger` (L2) (line 717) — severity `major`**
   - **Issue**: Line 516 delegated `GlobalTheory.T.pointwiseBounded_of_mem_boundedFactors_monoid` (`dom=36`) solely to `\LeanRef` without giving the Cauchy--Schwarz argument from $(SS^{\mathrm{act}}_l)^*SS^{\mathrm{act}}_l=\kappa^{\mathrm{act}}(c_l)$ or listing its non-trivial leaf `radialRaisingOperators_pointwiseAdjointPair` (`dom=28`) in Ledger `(L2)`:
```lean
[theorem] GlobalTheory.T.radialRaisingOperators_pointwiseAdjointPair  (Development/AbelianVarietyTheory/Proofs/JetHarmonics/RadialRaisingOperatorsPointwiseAdjointPairStatement.lean:6-8, dom=28)
     6| theorem _root_.GlobalTheory.T.radialRaisingOperators_pointwiseAdjointPair : ... ∀ l ∈ Finset.Icc 1 (P.k - 1), PtAdj P Bs (d.SS l)
```
   - **Fix applied**: Wrote out the 2-sentence Cauchy--Schwarz derivation of pointwise boundedness of $\mathcal B(d)$ in Step~1 of L11 and added `GlobalTheory.T.radialRaisingOperators_pointwiseAdjointPair` (28) to `rem:P8.S4.R31.ledger`~(L2).

7. **Minor findings (4 items, all fixed)**:
   - `res:P8.S4.R31.L2` Step 4(i) (line 86): updated outdated parenthetical saying `res:P8.S4.R27.L14` is an analytic leaf recorded in `rem:P8.S4.R27.L12.ledger` (it is now completely proved in `P8_S4_d.tex`, as `rem:P8.S4.R27.L12.ledger` records).
   - `res:P8.S4.R31.L7`(a) Step 1 (line 333): added one-line justification that each coefficient of $X(u)$ is a polynomial in $\Omega$, hence commutes with $\Omega$, justifying $(u+\Omega)X(u)v_s=(u+\mu_s)X(u)v_s$.
   - `res:P8.S4.R31.L7`(b) (line 344): corrected description of `beta_capelli_symm_of_bessel` from "via smooth compactly supported truncation and continuity of $\beta_{\mathcal D}$" to direct application of the second assertion of `\cref{res:P8.S4.R27.L12}(b)` on $U=G$ together with `\cref{res:P8.S4.R27.L12}(c)` (verified against `BetaCapelliSymmOfXiExists.lean` lines 135–166).
   - `rem:P8.S4.R31.ledger` (lines 716–717): added `(6)` for `GlobalTheory.PointwiseBound.extension_at_zero` and harmonized exact `dom` counts in `(L2)` (`hats_mem_nfSpan` (29), `mulRel_actual` (39), `prod_hats_mul_multiplier` (4)).

---

## LEDGER REMARKS

- `rem:P8.S4.R31.ledger` (lines 714–719): remains open with two sharply localized leaf items, verified against `rhq.py` entry points and `dom` counts:
  - `(L1)`: compact-support real-place analytic leaves beneath `res:P8.S4.R31.L10` (`GlobalTheory.CptBesselPairing.planeWave_formula` (15), `Formalism.FourierDecayAlt.P.germ_at_place` (49), `Formalism.FourierDecayAlt.P.phi_zero_hermitian_curvature` (482), `GlobalTheory.WeightedFormPos.radialModuleForm_of_xiExists` (2), `GlobalTheory.ListDuality.listDuality_cpt` through `Formalism.FourierDecayAlt.P.PBF.dk_radial` (132), `GlobalTheory.LiftBoundCpt.degLift_of_xiExists` (22, via `liftDegAll_of`, `right_average_smooth_comm`, `left_fubini_normalized_tower`), `GlobalTheory.PointwiseBound.extension_at_zero` (6), and `GlobalTheory.GivenXi.levelForm_cutoff_tendsto` (7)).
  - `(L2)`: explicit normal-form commutator, pointwise-adjointness, and quantum-minor lift leaves beneath `res:P8.S4.R31.L11` (`GlobalTheory.T.radialRaisingOperators_pointwiseAdjointPair` (28), `GlobalTheory.HatNF.word_mem_nfSpan` (33), `GlobalTheory.HatNF.hats_mem_nfSpan` (29), `GlobalTheory.HatNF.MulRelActual.mulRel_actual` (39), `GlobalTheory.HatNF.prod_hats_mul_multiplier` (4), `GlobalTheory.HatNF.polyLift_ahat` (54), `GlobalTheory.MirrorToda.polyLift_ahatv` (31), `GlobalTheory.HatNF.LiftR.polyLift_rh` (50), and `GlobalTheory.HatNF.MirrorLift.lift_regular` (67)).
  - Every other part of Pass 2 `(L1)`--`(L3)` (`stBetaInf`, `L7`, `L8`, `L9`, and the top-level chains of `L10` and `L11`) is genuinely closed and verified against Lean proof bodies.

---

## CHANGED OR ADDED RESULTS

- `res:P8.S4.R31.L7`
- `res:P8.S4.R31.L8`
- `res:P8.S4.R31.L9`
- `res:P8.S4.R31.L10`
- `res:P8.S4.R31.L11`

---

## CHANGED BY THE REFEREE

- `res:P8.S4.R31.L7`
- `res:P8.S4.R31.L10`
- `res:P8.S4.R31.L11`

---

## REQUESTS TO OTHER FILES

none
