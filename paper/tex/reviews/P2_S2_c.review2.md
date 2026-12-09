# Review 2 (Stage B — Proof-Level Second Read): `P2_S2_c`

File reviewed: `E:/Riemann Hypothesis/paper/tex/sections/P2_S2_c.tex` (with `P2_S2_c.evidence.md` and prior report `P2_S2_c.review.md`).
Numbered results reviewed (11): `res:P2.S2.R17l`, `res:P2.S2.R17m`, `res:P2.S2.R17n`, `res:P2.S2.R17o`, `res:P2.S2.R17p`, `res:P2.S2.R20`, `res:P2.S2.R22.L1`, `res:P2.S2.R22.L2`, `res:P2.S2.R22.L3`, `res:P2.S2.R22`, `res:P2.S2.R23`.

## SUMMARY

All 11 numbered results in `P2_S2_c.tex` were independently audited at proof level against the Lean 4 source (`rhq.py sig` and `rhq.py src`). Every statement accurately matches its Lean root (or states a proved stronger explicit form, as already documented), every printed proof is mathematically complete and sound with no disguised outlines over large Lean cones, all 21 `\cref` targets exist in `label_index.tsv` with matching statements, and there are `0` `\LeanRef` pointers in the file.

- Blockers: `0`
- Majors: `0`
- Minors: `5` (all repaired in place; 2 numbered-result proofs plus the notation paragraph before `res:P2.S2.R22.L2`)
- Statements changed or added: `0`
- Ledger remarks added: `0`
- Build (`build_section.py ... --name P2_S2_c_rev2`): `OK`, `17` pages, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines, `0` overfull boxes `> 10pt` (max `9pt`), `0` non-ASCII characters.

## PROOF REVIEW

### Findings (all minor, repaired in place)

1. **Unit `res:P2.S2.R17n` — Severity: `minor`**
   - **Issue:** In part (d) of the kernel bound (line 107), for $T\abs{\log y} > 1$ the text cited `(b) gives`, whereas the estimate $\Theta(y) \le y^\sigma/(\pi T\abs{\log y})$ for $y \ne 1$ comes from both (a) ($0 < y < 1$) and (b) ($y > 1$).
   - **Verbatim `rhq.py` evidence:**
     ```text
     [theorem] GlobalTheory.PerronKernel.truncated_perron_kernel  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/TruncatedPerronKernel.lean:346-403, dom=13)
        346| theorem truncated_perron_kernel : ∃ C : ℝ, 0 < C ∧ ∀ y c T : ℝ, 0 < y → y ≠ 1 → 0 < c → 1 ≤ T → ‖(1 / (2 * Real.pi) : ℂ) * (∫ t in (-T)..T, (y : ℂ) ^ ((c : ℂ) + t * I) / ((c : ℂ) + t * I)) - (if 1 < y then 1 else 0)‖ ≤ C * y ^ c * min 1 (1 / (T * |Real.log y|))
     ...
        372|       exact mul_le_mul_of_nonneg_left (far_pos hLp hc hT0) (by positivity)
        373|     · have hLn : L < 0 := Real.log_neg hy (lt_of_le_of_ne (not_lt.mp h1) hy1)
        374|       rw [sub_zero, norm_mul, hn]
        375|       exact mul_le_mul_of_nonneg_left (far_neg hLn hc hT0) (by positivity)
     ```
   - **Fix applied:** Replaced `and (b) gives` with `and (a) and (b) give`.

2. **Unit `res:P2.S2.R17n` — Severity: `minor`**
   - **Issue:** Line 117 wrote `the left-hand side $\Delta$ of the lemma satisfies $\abs\Delta\le2\sum_{n\ge2}\log n\cdot\Theta(u/n)$`, even though the displayed left-hand side of the lemma already carries absolute value bars ($\abs\Delta$, not $\Delta$).
   - **Verbatim `rhq.py` evidence:**
     ```text
     [theorem] GlobalTheory.PerronCoeff.truncated_perron_of_le_two_vonMangoldt  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/TruncatedPerronOfLeTwoVonMangoldt.lean:9-158, dom=1)
          9| theorem truncated_perron_of_le_two_vonMangoldt : ∃ C : ℝ, 0 < C ∧ ∀ (c : ℕ → ℂ) (u T : ℝ), (∀ n, ‖c n‖ ≤ 2 * Λ n) → 2 ≤ T → T ≤ u → ‖(∑ n ∈ Finset.Icc 1 ⌊u⌋₊, c n) - (1 / (2 * Real.pi) : ℂ) * ∫ t in (-T)..T, LSeries c (((1 + 1 / Real.log u : ℝ) : ℂ) + t * I) * (u : ℂ) ^ (((1 + 1 / Real.log u : ℝ) : ℂ) + t * I) / (((1 + 1 / Real.log u : ℝ) : ℂ) + t * I)‖ ≤ C * (u * Real.log u ^ 2 / T + Real.log u)
     ```
   - **Fix applied:** Replaced `the left-hand side $\Delta$ of the lemma` with `the difference $\Delta$ on the left-hand side of the lemma`.

3. **Notation paragraph before `res:P2.S2.R22.L2` — Severity: `minor`**
   - **Issue:** Line 287 defined $N(I) = \abs{\cO_K/I}$ for a non-zero ideal $I$, and then wrote `then $N(w\cO_K)=\abs w^2$ for $w\in\cO_K$`, omitting $w \ne 0$ (for $w = 0$, $0\cO_K$ is the zero ideal, not a non-zero ideal).
   - **Verbatim `rhq.py` evidence (norm used on non-zero principal ideals in `aRay_eq_ncard_qForm`):**
     ```text
        270|     have hy0 : y ≠ 0 := by
     ...
        277|     have hne : Ideal.absNorm (Ideal.span {y}) ≠ 0 := by
        278|       rw [Ne, Ideal.absNorm_eq_zero_iff, Ideal.span_singleton_eq_bot]
        279|       exact hy0
     ```
   - **Fix applied:** Changed `for $w\in\cO_K$` to `for $w\in\cO_K\setminus\{0\}$`.

4. **Unit `res:P2.S2.R22.L3` (part (i)) — Severity: `minor`**
   - **Issue:** Line 339 cited `\cref{res:A.3.1}` without specifying part `(c)` (in `P15_S3.tex`, `res:A.3.1` has parts `(a)` Minkowski's second theorem, `(b)` Euclidean/linear-forms variants, and `(c)` the ideal-norm / discriminant bound).
   - **Verbatim `rhq.py` evidence:**
     ```text
     [theorem] GlobalTheory.classNumber_le_four_mul_abs_discr  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ClassNumberLeAbsDiscrOfFinrankEqTwo.lean:27-34, dom=1)
         27| theorem _root_.GlobalTheory.classNumber_le_four_mul_abs_discr :
         28|     ∀ (K : Type) [Field K] [NumberField K], Module.finrank ℚ K = 2 →
         29|       (NumberField.classNumber K : ℝ) ≤ 4 * |(NumberField.discr K : ℝ)|
     ```
   - **Fix applied:** Refined `\cref{res:A.3.1}` to `\cref{res:A.3.1}\,(c)`.

5. **Unit `res:P2.S2.R22.L3` (part (iv)) — Severity: `minor`**
   - **Issue:** Line 353 wrote `For $w_0\in\{0,1,-1\}$ and an integer $e\ge0$, $\sum_{i=0}^ew_0^i\ge0$ and $\sum_{i=0}^{2e}w_0^i\ge1$`, relying implicitly on $0^0 = 1$ when $w_0 = 0$ (matching $\chi^\flat(\mathfrak P^0) = \chi^\flat(\cO_K) = 1$, and Lean's `0 ^ 0 = 1` in `RaySq.geom_bounds`).
   - **Verbatim `rhq.py` evidence:**
     ```text
     [lemma] GlobalTheory.Hk.RaySq.r_bounds  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ConvRealChar.lean:137-191, dom=7)
        137| lemma r_bounds (f : Ideal (𝓞 K) → ℝ) (h1 : f 1 = 1) (hf : ∀ I J, f (I * J) = f I * f J)
        138|     (hv : ∀ I, f I = 0 ∨ f I = 1 ∨ f I = -1) (C : Ideal (𝓞 K)) (hC : C ≠ 0) : 0 ≤ r f C ∧ 1 ≤ r f (C ^ 2)
     ...
        184|     obtain ⟨g1, g2⟩ := geom_bounds (hv P) k
     ```
   - **Fix applied:** Added `\textup(with $0^0=1$\textup)` after `an integer $e\ge0$`.

### Verification summary for all 11 numbered results (with verbatim `rhq.py sig` roots)

- **`res:P2.S2.R17l`** — Verified sound; no errors. Steps 1–4 match `GlobalTheory.Hk.ShortInt.zeros` (`key`, `keyR`, `uniq`, `gap`, `ex`), constants $c_0 = \min(\frac1{20}, c_{\mathrm{zf}}, c_{\mathrm{ex}})$, $A_9 = 46$, $c_9 = \min(c_\beta, 1)$ verified against `P2_S2_b.tex` (`R17g`, `R17h`, `R17k`).
  ```text
  [lemma] GlobalTheory.Hk.ShortInt.zeros  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/TrivialClassShortInterval.lean:20-102, dom=70)
      20| lemma zeros : ∃ c₀ A c : ℝ, 0 < c₀ ∧ c₀ ≤ 1 / 20 ∧ 0 < A ∧ 0 < c ∧ c ≤ 1 ∧ ∀ 𝓕 : LFam,
      21|     ∃ Z : AddChar 𝓕.G ℂ → Finset ℝ, (∀ χ, 𝓕.ExcZ χ c₀ (Z χ)) ∧
      22|       (∀ χ ψ β β', β ∈ Z χ → β' ∈ Z ψ → χ = ψ ∧ β = β') ∧
      23|       ∀ χ, ∀ β ∈ Z χ, 3 / 4 ≤ β ∧ c / 𝓕.B ^ A ≤ 1 - β
  ```

- **`res:P2.S2.R17m`** — Verified sound; no errors. Both cases ($\re s \ge 7/4$ and $3/4 \le \re s < 7/4$, with three subcases for $Z$) and constant $C = C_{\mathrm{loc}} + 4 C_{\mathrm{loc}}/c_0 + C_\Lambda + 13$ match `GlobalTheory.Hk.LogDerivHalf.logDeriv_sub_exceptional_le` and its helpers.
  ```text
  [theorem] GlobalTheory.Hk.LogDerivHalf.logDeriv_sub_exceptional_le  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/LogDerivSubExceptionalLe.lean:92-261, dom=7)
      92| theorem logDeriv_sub_exceptional_le : ∀ c₀ : ℝ, 0 < c₀ → c₀ ≤ 1 / 20 → ∃ C : ℝ, 0 < C ∧ ∀ (𝓕 : LFam) (χ : AddChar 𝓕.G ℂ) (Z : Finset ℝ), 𝓕.ExcZ χ c₀ Z → ∀ s : ℂ, 1 - c₀ / 2 / 𝓕.ell s.im ≤ s.re → s.re ≤ 3 → (∀ β ∈ Z, s ≠ (β : ℂ)) → ‖deriv (𝓕.F χ) s / 𝓕.F χ s - ∑ β ∈ Z, 1 / (s - (β : ℂ))‖ ≤ C * 𝓕.ell s.im ^ 2
  ```

- **`res:P2.S2.R17n`** — Verified sound (2 minor wording fixes above). Kernel bound with $C_P = 2$, interchange, far/near splitting, harmonic bound, and final constant $768$ all re-verified. Remark accurately records the bookkeeping difference vs Lean's `480 * C`.
  ```text
  [theorem] GlobalTheory.PerronCoeff.truncated_perron_of_le_two_vonMangoldt  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/TruncatedPerronOfLeTwoVonMangoldt.lean:9-158, dom=1)
       9| theorem truncated_perron_of_le_two_vonMangoldt : ∃ C : ℝ, 0 < C ∧ ∀ (c : ℕ → ℂ) (u T : ℝ), (∀ n, ‖c n‖ ≤ 2 * Λ n) → 2 ≤ T → T ≤ u → ‖(∑ n ∈ Finset.Icc 1 ⌊u⌋₊, c n) - (1 / (2 * Real.pi) : ℂ) * ∫ t in (-T)..T, LSeries c (((1 + 1 / Real.log u : ℝ) : ℂ) + t * I) * (u : ℂ) ^ (((1 + 1 / Real.log u : ℝ) : ℂ) + t * I) / (((1 + 1 / Real.log u : ℝ) : ℂ) + t * I)‖ ≤ C * (u * Real.log u ^ 2 / T + Real.log u)
  ```

- **`res:P2.S2.R17o`** — Verified sound; no errors. Choice of $\sigma \in [1-4\eta, 1-2\eta]$, open neighbourhood of $\mathcal R$ avoiding zeros outside $Z'$, residues $-\delta_\chi$ at $1$ and $1$ at $\beta \in Z'$, orientation and sign of $+\sum_{\beta\in Z} u^\beta/\beta$, edge bounds $9 M_T u/T$ and $4 T M_T u^\sigma$, and remaining-zero term $2 u^{1-2\eta}$ all match `GlobalTheory.Hk.PsiExc.contour` and `shift`.
  ```text
  [theorem] GlobalTheory.Hk.PsiExc.contour  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/RayClassFamilyPsiWithExceptionalZero.lean:181-356, dom=5)
     181| theorem contour (𝓕 : LFam) (χ : AddChar 𝓕.G ℂ) (Z : Finset ℝ) (c₀ C u T d : ℝ) (hc₀ : 0 < c₀)
     182|     (hc₁ : c₀ ≤ 1 / 20) (hC : 0 < C) (hZ : 𝓕.ExcZ χ c₀ Z) (hu : 2 ≤ u) (hT : 1 ≤ T)
     183|     (hd : d = c₀ / (8 * 𝓕.ell T))
     184|     (hb : ∀ s : ℂ, 1 - c₀ / 2 / 𝓕.ell s.im ≤ s.re → s.re ≤ 3 → (∀ β ∈ Z, s ≠ (β : ℂ)) →
     185|       ‖deriv (𝓕.F χ) s / 𝓕.F χ s - ∑ β ∈ Z, 1 / (s - (β : ℂ))‖ ≤ C * 𝓕.ell s.im ^ 2) :
     186|     ‖(1 / (2 * Real.pi) : ℂ) * (∫ t in (-T)..T,
     187|         LSeries (𝓕.lamChi χ) (((1 + 1 / Real.log u : ℝ) : ℂ) + t * I) *
     188|           (u : ℂ) ^ (((1 + 1 / Real.log u : ℝ) : ℂ) + t * I) /
     189|           (((1 + 1 / Real.log u : ℝ) : ℂ) + t * I))
     190|       - (if χ = 1 then (u : ℂ) else 0) + ∑ β ∈ Z, (u : ℂ) ^ (β : ℂ) / (β : ℂ)‖ ≤
     191|       18 * ((C * 𝓕.ell T ^ 2 + 2 / d) * u / T) + 4 * (T * (C * 𝓕.ell T ^ 2 + 2 / d) * u ^ (1 - 2 * d))
     192|         + 2 * u ^ (1 - 2 * d)
  ```

- **`res:P2.S2.R17p`** — Verified sound; no errors. Trivial case ($\vartheta\mathcal W \le 1$, via `res:P1.S4.R08`(i) giving $9u \le 18 u e^{-c\mathcal W}$) and main case ($\vartheta\mathcal W \ge 1$, $T = e^{\vartheta\mathcal W}$, $\ell(T) \le 3\mathcal W$, $M_T \le C_{\mathrm{sh}}\mathcal W^4$, $Y \le u/T^2$, and Taylor bound $\mathcal W^4 e^{-\vartheta\mathcal W} \le 24(64/c_0)^4 e^{-c\mathcal W}$) all re-verified against `GlobalTheory.Hk.PsiExc.psi_exceptional`.
  ```text
  [theorem] GlobalTheory.Hk.PsiExc.psi_exceptional  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/RayClassFamilyPsiWithExceptionalZero.lean:438-503, dom=28)
     438| theorem psi_exceptional : ∀ c₀ : ℝ, 0 < c₀ → c₀ ≤ 1 / 20 → ∃ c C : ℝ, 0 < c ∧ 0 < C ∧ ∀ (𝓕 : LFam) (χ : AddChar 𝓕.G ℂ) (Z : Finset ℝ) (u : ℝ), 𝓕.ExcZ χ c₀ Z → 2 ≤ u → Real.log 𝓕.B ≤ Real.sqrt (Real.log u) → ‖𝓕.psi χ u - (if χ = 1 then (u : ℂ) else 0) + ∑ β ∈ Z, (u : ℂ) ^ (β : ℂ) / (β : ℂ)‖ ≤ C * u * Real.exp (-c * Real.sqrt (Real.log u))
  ```

- **`res:P2.S2.R20`** — Verified sound; no errors. Character orthogonality, exceptional-term upper bound $hX(1 - \Delta_B/2)$, error bound $3BC_7\mathcal E \le h\Delta_B/4$, and constants $A = A_9 + 1 = 47$, $c = \min(1, c_7/(2(A_9+2)), c_7 c_9/(24 C_7))$, $c' = c_9/4$ match `GlobalTheory.Hk.ShortInt.trivialClass_shortInterval`.
  ```text
  [theorem] GlobalTheory.Hk.ShortInt.trivialClass_shortInterval  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/TrivialClassShortInterval.lean:218-282, dom=148)
     218| theorem trivialClass_shortInterval : ∃ A c c' : ℝ, 0 < A ∧ 0 < c ∧ 0 < c' ∧ ∀ (𝓕 : LFam) (X h : ℝ), 1 ≤ X → Real.log 𝓕.B ≤ c * Real.sqrt (Real.log X) → Real.exp (-c * Real.sqrt (Real.log X)) ≤ h → h ≤ 1 → c' * h * X / 𝓕.B ^ A ≤ ∑ n ∈ Finset.Ioc ⌊X⌋₊ ⌊X * (1 + h)⌋₊, 𝓕.lam 0 n
  ```

- **`res:P2.S2.R22.L1`** — Verified sound; no errors. Row counting, monotone sum-vs-integral comparison on both half-lines, ellipse area, total error $\le 7\sqrt y \le 10\sqrt y$, Poisson summation, $\sum_{z\ne 0} e^{-\pi^2 z^2/s} \le s^2$, and Tonelli combination all re-verified against `GlobalTheory.Hk.qForm_count`, `theta_qForm`, and `ShiftedTheta.shifted_theta_bound`.
  ```text
  [theorem] GlobalTheory.Hk.qForm_count  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/QFormCount.lean:215-327, dom=5)
     215| theorem qForm_count : ∀ α γ l θ₁ θ₂ x : ℝ, 1 ≤ α → 1 ≤ γ → 1 ≤ x →
     216|     {v : ℤ × ℤ | qForm α γ l θ₁ θ₂ v ≤ x}.Finite ∧
     217|     |(({v : ℤ × ℤ | qForm α γ l θ₁ θ₂ v ≤ x}.ncard : ℕ) : ℝ) - Real.pi / Real.sqrt (α * γ) * x|
     218|       ≤ 10 * Real.sqrt x

  [theorem] GlobalTheory.Hk.theta_qForm  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ThetaQForm.lean:53-83, dom=9)
      53| theorem theta_qForm : ∀ α γ l θ₁ θ₂ t : ℝ, 0 < α → 0 < γ → 0 < t → Summable (fun v : ℤ × ℤ => Real.exp (-(t * qForm α γ l θ₁ θ₂ v))) ∧ |∑' v : ℤ × ℤ, Real.exp (-(t * qForm α γ l θ₁ θ₂ v)) - Real.pi / Real.sqrt (α * γ) / t| ≤ Real.pi / Real.sqrt (α * γ) / t * ((α * t) ^ 2 + (γ * t) ^ 2 + (α * t) ^ 2 * (γ * t) ^ 2)
  ```

- **`res:P2.S2.R22.L2`** — Verified sound (1 minor domain fix in the preceding notation paragraph). Unit check, bijection $X_{\mathfrak b} \leftrightarrow \bigcup_n \mathcal I(g,n)$, lattice coset $w_0 + M\mathfrak b$ of covolume $V = M^2 N(\mathfrak b)\sqrt d/2$, Lagrange--Gauss short basis $\abs{\beta_1}^2 \le 2V/\sqrt 3 \le 2V$, and lower bounds $\varrho_1 \ge M^2 \ge 1$, $\varrho_2 \ge M^2\sqrt d/4 \ge 1$, $\varrho_1\varrho_2 = dM^4/4$ all re-verified against `GlobalTheory.Hk.RayForm.aRay_eq_ncard_qForm`.
  ```text
  [theorem] GlobalTheory.Hk.RayForm.aRay_eq_ncard_qForm  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/RayClassIdealCountEqNcardShiftedBinaryForm.lean:183-344, dom=17)
     183| theorem aRay_eq_ncard_qForm : ∀ (K : Type) [Field K] [NumberField K] (d M : ℕ) (x : K), d.Prime → d % 4 = 3 → 100 ≤ d → x ^ 2 = -(d : K) → Module.finrank ℚ K = 2 → 3 ≤ M → ∀ D : RayData K M, ∀ g : D.G, ∃ α γ l θ₁ θ₂ : ℝ, 1 ≤ α ∧ 1 ≤ γ ∧ α * γ = d * (M : ℝ) ^ 4 / 4 ∧ (∀ v : ℤ × ℤ, ∃ n : ℕ, 1 ≤ n ∧ qForm α γ l θ₁ θ₂ v = n) ∧ ∀ n : ℕ, aRay D g n = (({v : ℤ × ℤ | qForm α γ l θ₁ θ₂ v = n}.ncard : ℕ) : ℝ)
  ```

- **`res:P2.S2.R22.L3`** — Verified sound (2 minor fixes above). All five parts: (i) $|\mathrm{Cl}_M| \le h_K M^2 \le d M^2 \le 4dM^2$, (ii) $\sum_{N(I)=n}\vM_K(I) \le 2\vM(n)$, (iii) convolution identity (F6), (iv) real-character convolution inequalities (F7), and (v) $\mathcal I([\cO_K], p) \ne \emptyset \implies p \in \mathcal N_{d,M}$ re-verified against `card_ray_le`, `LamRay.lamRay_props`, `aRay_mul_log`, and `RaySq.conv_real_char`.
  ```text
  [theorem] GlobalTheory.Hk.card_ray_le  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ExistsLFamRay.lean:50-64, dom=27)
      50| theorem card_ray_le (hK : Module.finrank ℚ K = 2) (hM : M ≠ 0) :
      51|     (Fintype.card D.G : ℝ) ≤ 4 * |(discr K : ℝ)| * (M : ℝ) ^ 2

  [theorem] GlobalTheory.Hk.LamRay.lamRay_props  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/SumLamIdealLe.lean:135-171, dom=11)
     135| theorem lamRay_props : ∀ (K : Type) [Field K] [NumberField K] (d M : ℕ) (x : K), d.Prime → d % 4 = 3 → 100 ≤ d → x ^ 2 = -(d : K) → Module.finrank ℚ K = 2 → 3 ≤ M → ∀ D : RayData K M, (∀ g n, 0 ≤ lamRay D g n) ∧ (∀ n : ℕ, ∑ g : D.G, lamRay D g n ≤ 2 * Λ n) ∧ ∀ p : ℕ, p.Prime → lamRay D 1 p ≠ 0 → GlobalTheory.Mem.An.NormOne d M p

  [theorem] GlobalTheory.Hk.aRay_mul_log  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/FiniteIdealsIn.lean:82-135, dom=5)
      82| theorem aRay_mul_log : ∀ (K : Type) [Field K] [NumberField K] (M : ℕ), 2 ≤ M → ∀ (D : RayData K M) (g : D.G) (n : ℕ), aRay D g n * Real.log n = ∑ h : D.G, ∑ p ∈ n.divisorsAntidiagonal, lamRay D h p.1 * aRay D (g / h) p.2

  [theorem] GlobalTheory.Hk.RaySq.conv_real_char  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ConvRealChar.lean:361-417, dom=19)
     361| theorem conv_real_char : ∀ (K : Type) [Field K] [NumberField K] (M : ℕ), 2 ≤ M → ∀ (D : RayData K M) (ε : D.G → ℝ), ε 1 = 1 → (∀ g h, ε (g * h) = ε g * ε h) → (∀ g, ε g = 1 ∨ ε g = -1) → ∀ n : ℕ, 0 ≤ ∑ p ∈ n.divisorsAntidiagonal, (∑ g, aRay D g p.1) * ∑ g, ε g * aRay D g p.2 ∧ ∑ g, aRay D g n ≤ ∑ p ∈ (n ^ 2).divisorsAntidiagonal, (∑ g, aRay D g p.1) * ∑ g, ε g * aRay D g p.2
  ```

- **`res:P2.S2.R22`** — Verified sound; no errors. Axioms (F1)–(F7) of `res:P2.S2.R17a` and the $\mathcal N_{d,M}$ conclusion assemble cleanly from `R22.L1`–`R22.L3`, matching `GlobalTheory.Hk.exists_lFam_ray` and `rayCountTheta`.
  ```text
  [theorem] GlobalTheory.Hk.exists_lFam_ray  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ExistsLFamRay.lean:73-129, dom=125)
      73| theorem exists_lFam_ray : ∀ d M : ℕ, d.Prime → d % 4 = 3 → 100 ≤ d → 3 ≤ M → ∃ 𝓕 : LFam, 𝓕.B = (4 * (d : ℝ) * (M : ℝ) ^ 2) ∧
      74|     ∀ p : ℕ, p.Prime → 𝓕.lam 0 p ≠ 0 → GlobalTheory.Mem.An.NormOne d M p
  ```

- **`res:P2.S2.R23`** — Verified sound; no errors. Prime-power bound $C_1 = 30$ via `res:P1.S4.R08`(i), $C_2 = 8(C_1+1)/e_R$, $c = \min(c_R, (2(1+A)+2+C_2)^{-1}) < 1$, $c' = e_R/8$, lower bound from `R20`+`R22`, and upper bound $4\log X \cdot N + 4(C_1+1)\sqrt X$ all re-verified against `GlobalTheory.Hk.normPrimes_short_interval_lower` and `UpperTheory.T3.shortNorm`.
  ```text
  [theorem] UpperTheory.T3.shortNorm  (Development/AutomorphicArithmetic/ShortNorms/Primes.lean:5-6, dom=281)
       5| theorem UpperTheory.T3.shortNorm : UpperTheory.T3.ShortNorm

  [theorem] GlobalTheory.Hk.normPrimes_short_interval_lower  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/NormPrimesImagQuadShortIntervalLowerBound.lean:98-148, dom=279)
      98| theorem normPrimes_short_interval_lower : ∃ A c c' : ℝ, 0 < A ∧ 0 < c ∧ 0 < c' ∧ ∀ (d M : ℕ) (X h : ℝ), d.Prime → d % 4 = 3 → 100 ≤ d → 3 ≤ M → 1 ≤ X → Real.log (4 * (d : ℝ) * (M : ℝ) ^ 2) ≤ c * Real.sqrt (Real.log X) → Real.exp (-c * Real.sqrt (Real.log X)) ≤ h → h ≤ 1 → c' * h * X / ((4 * (d : ℝ) * (M : ℝ) ^ 2) ^ A * Real.log X) ≤ ((GlobalTheory.Mem.An.normPrimes d M X (X * (1 + h))).card : ℝ)
  ```

## LEANREF POINTER AUDIT

- Unique `\LeanRef{...}` pointers checked: `0` (there are no `\LeanRef` calls in `P2_S2_c.tex`; every proof is written out in ordinary mathematics).
- Invalid or misleading `\LeanRef` pointers found and fixed: `0`.
- Supplemental check of `\Lean{...}` lines: all `123` unique declaration names across the 11 `\Lean{...}` lines were batch-checked via `rhq.py sig` (output saved to `E:/Riemann Hypothesis/paper/tex/build/scratch_rev2_P2_S2_c/all_lean_sigs.txt`); `122` resolve in the archive index and match their units, and the sole remaining entry `Chebyshev.psi_sub_theta_le_mul_sqrt` is a Mathlib theorem confirmed called verbatim on line 100 of `NormPrimesImagQuadShortIntervalLowerBound.lean`.

## CHANGED OR ADDED RESULTS

none

## LEDGER REMARKS

none

## REQUESTS TO OTHER FILES

none
