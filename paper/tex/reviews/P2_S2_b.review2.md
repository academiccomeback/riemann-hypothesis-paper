# Proof-level second read (Stage B / Pass 3): `P2_S2_b.tex`

## SUMMARY

- **File reviewed:** `E:/Riemann Hypothesis/paper/tex/sections/P2_S2_b.tex` (12 numbered results: `res:P2.S2.R17` through `res:P2.S2.R17k`).
- **Outcome:** All 12 statements match their Lean 4 declarations exactly (0 statement edits needed, 0 Ledger remarks needed). Every proof body in the Lean archive for all 12 units was read in full, and all algebraic and numerical inequalities were independently re-verified (including exact rational arithmetic checks in `scratch_rev2_P2_S2_b/audit_check.py`).
- **Findings & repairs:** 0 `blocker`, 1 `major`, 6 `minor`. All 7 findings were repaired in place inside `\begin{proof}...\end{proof}` (proofs repaired: `res:P2.S2.R17b`, `R17c`, `R17e`, `R17f`, `R17h`, `R17i`, `R17k`).
- **Build:** `build_section.py ... --name P2_S2_b_rev2` succeeded cleanly: **13 pages**, **0 undefined control sequences**, **0 multiply defined labels**, **0 `"Missing character"` lines**, **0 overfull boxes > 10pt** (max 8pt); all 12 undefined references are cross-section labels (`res:A.1.2`, `res:A.1.6`, `res:A.2.8`, `res:P2.S2.R15`, `res:P2.S2.R20`) verified in `label_index.tsv`.

## PROOF REVIEW

### Finding 1 — `res:P2.S2.R17c` (`major`)

- **Issue:** The proof relied on three unverified book theorem numbers quoted from memory (`P2_S2_b.evidence.md` explicitly flagged them as `RefCheck pending`):
  - `(Apostol, \emph{Introduction to Analytic Number Theory}, Theorems~11.12 and~11.5)` for holomorphy/termwise differentiation and Dirichlet-convolution multiplication of absolutely convergent Dirichlet series;
  - `(Apostol, \emph{loc.\ cit.}, Theorem~11.7)` for the Euler product $\zeta(\sigma)=\prod_p(1-p^{-\sigma})^{-1}$ (in Apostol Chapter 11, the Euler product is in §11.5 / Theorem 11.6, not Theorem 11.7).
- **Verbatim `rhq.py` evidence:** Lean proves `logDeriv_F` and `norm_ge_of_conv` directly from Mathlib's Dirichlet-series differentiation/convolution lemmas and the exponential identity (`eq_exp_of_conv`):
```text
[theorem] GlobalTheory.Hk.LogDeriv.logDeriv_F  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/RayClassFamilyLogDerivReGtOne.lean:255-295, dom=13)
   255| theorem logDeriv_F : ∀ (𝓕 : LFam) (χ : AddChar 𝓕.G ℂ) (s : ℂ), 1 < s.re → LSeriesSummable (𝓕.lamChi χ) s ∧ ((s.re - 1) / s.re) ^ 2 ≤ ‖LSeries (𝓕.aChi χ) s‖ ∧ 𝓕.F χ s ≠ 0 ∧ -(deriv (𝓕.F χ) s / 𝓕.F χ s) + (if χ = 1 then 1 / (s - 1) else 0) = LSeries (𝓕.lamChi χ) s
        (declaration spans 40 lines)

Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/RayClassFamilyLogDerivReGtOne.lean: 297 lines; showing 125-146
   125| lemma norm_ge_of_conv {a l : ℕ → ℂ} (ha : ∀ s : ℂ, 1 < s.re → LSeriesSummable a s)
   126|     (hl : ∀ n, ‖l n‖ ≤ 2 * Λ n) (a1 : a 1 = 1)
   127|     (hc : ∀ n : ℕ, n ≠ 0 → Complex.log n * a n = (l ⍟ a) n) {s : ℂ} (hs : 1 < s.re) :
   128|     ((s.re - 1) / s.re) ^ 2 ≤ ‖LSeries a s‖ := by
   129|   have l1 : l 1 = 0 := by simpa using hl 1
   130|   have hl' : ∀ z : ℂ, 1 < z.re → LSeriesSummable l z := fun z hz => summable_of_le hl z hz
   131|   have hΛs : ∀ z : ℂ, 1 < z.re → LSeriesSummable (↗Λ) z := fun z hz =>
   132|     LSeriesSummable_vonMangoldt hz
   133|   have h1s : ∀ z : ℂ, 1 < z.re → LSeriesSummable (1 : ℕ → ℂ) z := fun z hz =>
   134|     LSeriesSummable_one_iff.mpr hz
   135|   have hΛ1 : (↗Λ) 1 = 0 := by simp
   136|   have hcz : ∀ n : ℕ, n ≠ 0 → Complex.log n * (1 : ℕ → ℂ) n = ((↗Λ) ⍟ (1 : ℕ → ℂ)) n := by
   137|     intro n _
   138|     rw [LSeries.convolution_def]
   139|     simp only [Pi.one_apply, mul_one]
   140|     rw [Nat.sum_divisorsAntidiagonal (fun x _ => ((Λ x : ℝ) : ℂ)), ← Complex.ofReal_sum,
   141|       vonMangoldt_sum, Complex.natCast_log]
   142|   have hσc : 1 < ((s.re : ℝ) : ℂ).re := by simpa using hs
   143|   have hζ := eq_exp_of_conv h1s hΛs (by simp) hΛ1 hcz hσc
   144|   have hA := eq_exp_of_conv ha hl' a1 l1 hc hs
```
- **Fix applied:** Removed all three unverified Apostol theorem numbers and replaced them with self-contained justifications: (a) uniform convergence on every closed half-plane $\re s\ge\sigma_0>1$ (hence on every compact subset of $\{\re s>1\}$) + Weierstrass's theorem (`\cref{res:A.1.6}~(j)`) for holomorphy and termwise differentiation, and term-by-term multiplication grouped by $n_1n_2=n$ (by absolute convergence) for Dirichlet convolution; (b) expansion of the finite products $\prod_{p\le X}(1-p^{-\sigma})^{-1}=\sum_{p\mid n\Rightarrow p\le X}n^{-\sigma}$ by unique factorisation and letting $X\to\infty$ (cf.\ `\cref{res:A.1.2}`) for the Euler product of $\zeta(\sigma)$.

### Finding 2 — `res:P2.S2.R17b` (`minor`)

- **Issue:** In part (ii), the two partial-summation displays wrote `\sum_{n\le Y}` without the lower limit `1\le n`, although $n^{-\sigma}$ and $n^{-s}$ are undefined at $n=0$ (elsewhere in the proof the lower bound $1\le n$ is written explicitly).
- **Verbatim `rhq.py` evidence:**
```text
[theorem] GlobalTheory.Hk.RayCont.continuation_growth  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/RayClassLFunctionFamilyContinuationGrowth.lean:206-250, dom=19)
   206| theorem continuation_growth : ∀ (𝓕 : LFam) (χ : AddChar 𝓕.G ℂ), AnalyticOnNhd ℂ (𝓕.F χ) {s | 1 / 2 < s.re} ∧ (∀ s : ℂ, 1 < s.re → LSeriesSummable (𝓕.aChi χ) s ∧ 𝓕.F χ s = (if χ = 1 then s - 1 else 1) * LSeries (𝓕.aChi χ) s) ∧ (∀ s : ℂ, 11 / 20 ≤ s.re → ‖𝓕.F χ s‖ ≤ 300 * 𝓕.B * (‖s‖ + 1) ^ 2) ∧ (χ * χ = 1 → ∀ s : ℂ, 𝓕.F χ ((starRingEnd ℂ) s) = (starRingEnd ℂ) (𝓕.F χ s))
        (declaration spans 44 lines)
```
- **Fix applied:** Changed `\sum_{n\le Y}` to `\sum_{1\le n\le Y}` in both displays.

### Finding 3 — `res:P2.S2.R17e` (`minor`)

- **Issue:** Step 1 cited the Borel--Carath\'eodory theorem solely via Titchmarsh \S5.5 (flagged in `P2_S2_b.evidence.md` as to verify from memory) and omitted explicitly verifying that the Cauchy disc $\abs{u-z}\le(R'-r')/2$ lies inside $\abs u<R'$; Steps 1 and 2 also did not link Cauchy's estimate, the identity theorem, and finite-order factorisation to `\cref{res:A.1.6}`.
- **Verbatim `rhq.py` evidence:**
```text
[theorem] GlobalTheory.LogDerivZeros.norm_logDeriv_le  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/NormOneSubConjMul.lean:49-107, dom=1)
    49| theorem norm_logDeriv_le {r R K : ℝ} (hr : 0 < r) (hrR : r < R) (hK : 0 < K) {g : ℂ → ℂ}
    50|     (hg : DifferentiableOn ℂ g (Metric.ball 0 R)) (h0 : ∀ z ∈ Metric.ball (0 : ℂ) R, g z ≠ 0)
    51|     (hb : ∀ z ∈ Metric.ball (0 : ℂ) R, ‖g z‖ ≤ ‖g 0‖ * Real.exp K) {z : ℂ} (hz : ‖z‖ ≤ r) :
    52|     ‖deriv g z / g z‖ ≤ (8 * R / (R - r) ^ 2) * K
        (declaration spans 58 lines)
[theorem] GlobalTheory.LogDerivZeros.main  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/NormOneSubConjMul.lean:125-242, dom=7)
   125| theorem main : ∀ r R : ℝ, 0 < r → r < R → R < 1 → ∃ C : ℝ, 0 < C ∧ ∀ (f : ℂ → ℂ) (M : ℝ), AnalyticOnNhd ℂ f (Metric.closedBall 0 1) → f 0 ≠ 0 → (∀ z ∈ Metric.closedBall (0 : ℂ) 1, ‖f z‖ ≤ M) → ({w : ℂ | ‖w‖ ≤ R ∧ f w = 0}.Finite ∧ (∑ᶠ w ∈ {w : ℂ | ‖w‖ ≤ R ∧ f w = 0}, (analyticOrderNatAt f w : ℝ)) ≤ C * (1 + Real.log (M / ‖f 0‖))) ∧ ∀ z : ℂ, ‖z‖ ≤ r → f z ≠ 0 → ‖deriv f z / f z - ∑ᶠ w ∈ {w : ℂ | ‖w‖ ≤ R ∧ f w = 0}, (analyticOrderNatAt f w : ℂ) / (z - w)‖ ≤ C * (1 + Real.log (M / ‖f 0‖))
        (declaration spans 117 lines)
```
- **Fix applied:** Included the 3-line self-contained proof of Borel--Carath\'eodory for $h(0)=0$, $\re h\le H$ via $g(u)=h(u)/(2H-h(u))$, removable singularity of $g(u)/u$ at $0$ (`\cref{res:A.1.6}~(i)`), and the maximum principle (retaining the Titchmarsh \S5.5 attribution); stated $\abs u\le(R'+r')/2<R'$ for $\abs{u-z}\le(R'-r')/2$ and cited `\cref{res:A.1.6}~(k)` and `\cref{res:A.1.6}~(h)`.

### Finding 4 — `res:P2.S2.R17f` (`minor`)

- **Issue:** In justifying $\abs{\phi(0)}=\abs{s_t-1}^{\delta_\chi}\abs{\sum_n\alpha_\chi(n)n^{-s_t}}\ge\frac14\cdot\frac1{25}=\frac1{100}$, the proof only wrote `because \abs{s_t-1}\ge\re(s_t-1)=\frac14`, omitting the $\chi\ne1$ ($\delta_\chi=0$) branch where the prefactor is $1\ge\frac14$.
- **Verbatim `rhq.py` evidence:**
```text
Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/RayClassLFunctionLogDerivLocalFormula.lean: 159 lines; showing 48-61
    48|   have hlow : 1 / 100 ≤ ‖𝓕.F χ (c + ρ * 0)‖ := by
    49|     have h1 : 1 < c.re := by rw [hcre]; norm_num
    50|     have h2 := (GlobalTheory.T.rayClassFamily_logDeriv_re_gt_one 𝓕 χ c h1).2.1
    51|     rw [hcre] at h2
    52|     rw [mul_zero, add_zero, (hLS c h1).2, norm_mul]
    53|     have h3 : 1 / 4 ≤ ‖(if χ = 1 then c - 1 else 1 : ℂ)‖ := by
    54|       split_ifs
    55|       · have := (le_abs_self _).trans (Complex.abs_re_le_norm (c - 1))
    56|         rw [sub_re, hcre, one_re] at this
    57|         linarith
    58|       · norm_num
    59|     have h4 : 1 / 25 ≤ ‖LSeries (𝓕.aChi χ) c‖ := le_trans (by norm_num) h2
    60|     calc (1 / 100 : ℝ) = (1 / 4) * (1 / 25) := by norm_num
    61|       _ ≤ _ := by gcongr
```
- **Fix applied:** Added `(and $\abs{s_t-1}^0=1\ge\frac14$ when $\chi\ne1$)`.

### Finding 5 — `res:P2.S2.R17h` (`minor`)

- **Issue:** In Case $\chi=\chi'$, the text wrote `Suppose $\beta\ne\beta'$ or $(F_\chi)'(\beta)=0$. In the first case let $T=\{\beta,\beta'\}$; in the second, $\beta=\beta'$ is a zero of order $\ge2$, and let $T=\{\beta\}$.` The wording "in the second" did not explicitly exclude the first case (so $\beta=\beta'$ was asserted without stating `otherwise`), nor did it state why $(F_\chi)'(\beta)=0$ implies $\operatorname{ord}_\beta F_\chi\ge2$.
- **Verbatim `rhq.py` evidence:**
```text
Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/RayClassLFunctionUniqueSimpleExceptionalZero.lean: 261 lines; showing 184-210
   184|   by_cases hcp : χ = ψ
   185|   · subst hcp
   186|     refine ⟨rfl, ?_⟩
   187|     by_contra hbad
   188|     obtain ⟨T, hT, hXT⟩ : ∃ T : Finset ℝ, (∀ x ∈ T, 3 / 4 ≤ x ∧ 𝓕.F χ x = 0) ∧
   189|         2 * (𝓕.ell 0 / (3 * c)) ≤ ∑ x ∈ T, (analyticOrderNatAt (𝓕.F χ) x : ℝ) / (σ - x) := by
   190|       by_cases hne : β = β'
   191|       · have hd : deriv (𝓕.F χ) β = 0 := by
   192|           by_contra hd
   193|           exact hbad ⟨hne, hd⟩
   194|         refine ⟨{β}, sg χ β hβ hz, ?_⟩
   195|         rw [Finset.sum_singleton]
   196|         have h2 := tb χ β 2 hβ hc1 hz (by
   197|           intro i hi
   198|           interval_cases i
   199|           · simpa using hz
   200|           · simpa using hd)
   201|         exact_mod_cast h2
   202|       · refine ⟨{β, β'}, ?_, ?_⟩
   203|         · intro x hx
   204|           rw [Finset.mem_insert, Finset.mem_singleton] at hx
   205|           rcases hx with rfl | rfl
   206|           · exact ⟨hβ, hz⟩
   207|           · exact ⟨hβ', hz'⟩
   208|         · rw [Finset.sum_pair hne]
   209|           linarith
```
- **Fix applied:** Rewrote as: `If $\beta\ne\beta'$, let $T=\{\beta,\beta'\}$; otherwise $\beta=\beta'$ and $(F_\chi)'(\beta)=0$, so $\beta$ is a zero of order $\ge2$ (as $F_\chi$ is holomorphic on $\re s>\frac12$ and not identically zero, by \cref{res:P2.S2.R17b}~(i) and \cref{res:P2.S2.R17c}~(iii)), and let $T=\{\beta\}$.`

### Finding 6 — `res:P2.S2.R17i` (`minor`)

- **Issue:** First, the proof asserted $\abs{\alpha_\chi(n)}\le 14Bn$ for $n\ge0$ citing `\eqref{eq:R17a-14n}` (which was stated for $n\ge1$) and `(F1)`, without citing `(F2)` for $n=0$. Second, in part (ii), interchanging summation and integration did not explicitly mention $\alpha_\chi(0)=0$ or cite `\cref{res:A.1.6}~(c)`.
- **Verbatim `rhq.py` evidence:**
```text
[theorem] GlobalTheory.Hk.LFam.exp_sum_bounds  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ExpSumBounds.lean:255-292, dom=1)
   255| theorem LFam.exp_sum_bounds : ∃ C : ℝ, 0 < C ∧ ∀ (𝓕 : LFam) (χ : AddChar 𝓕.G ℂ), (∀ t : ℝ, 0 < t → Summable (fun n : ℕ => ‖𝓕.aChi χ n‖ * Real.exp (-(t * n))) ∧ ‖∑' n : ℕ, 𝓕.aChi χ n * (Real.exp (-(t * n)) : ℂ) - 𝓕.res χ / t‖ ≤ C * 𝓕.B ^ 11 * min t (1 / t)) ∧ (χ ≠ 1 → (∀ t : ℝ, 1 ≤ t → ‖∑' n : ℕ, 𝓕.aChi χ n * (Real.exp (-(t * n)) : ℂ)‖ ≤ C * 𝓕.B * Real.exp (-(t / 2))) ∧ ∫ t in Set.Ioi (0 : ℝ), ∑' n : ℕ, 𝓕.aChi χ n * (Real.exp (-(t * n)) : ℂ) = 𝓕.F χ 1)
        (declaration spans 37 lines)
```
- **Fix applied:** Added `(F2) (for $n=0$)` to the opening bound, and stated `since $\alpha_\chi(0)=0$ and $\sum_{n\ge1}\abs{\alpha_\chi(n)}e^{-tn}<\infty$, termwise integration (\cref{res:A.1.6}~(c)) gives $\vartheta_\chi(t)=\int_1^\infty A_\chi(y)\,te^{-ty}\,dy$`.

### Finding 7 — `res:P2.S2.R17k` (`minor`)

- **Issue:** Cauchy's estimate was invoked without citing `\cref{res:A.1.6}~(k)`.
- **Verbatim `rhq.py` evidence:**
```text
[theorem] GlobalTheory.Hk.LFam.real_zero_far_from_one  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ExistsRayClassLFunctionRealZeroFarFromOne.lean:47-77, dom=36)
    47| theorem LFam.real_zero_far_from_one : ∃ A c : ℝ, 0 < A ∧ 0 < c ∧ ∀ (𝓕 : LFam) (χ : AddChar 𝓕.G ℂ) (β : ℝ), χ * χ = 1 → 3 / 4 ≤ β → 𝓕.F χ β = 0 → c / 𝓕.B ^ A ≤ 1 - β
        (declaration spans 30 lines)
```
- **Fix applied:** Added `(\cref{res:A.1.6}~(k))` at the invocation of Cauchy's estimate.

## LEANREF POINTER AUDIT

- **Unique `\LeanRef` pointers checked:** `0` (`P2_S2_b.tex` contains 0 `\LeanRef{...}` pointers; every mathematical step is written out explicitly or cites an earlier numbered result / Appendix A entry).
- **Invalid or misleading `\LeanRef` pointers found/fixed:** `0`.
- **Bonus check on `\Lean{...}` roots:** All 47 unique declarations listed in `\Lean{...}` lines across the 12 units were batch-checked via `rhq.py sig` (`scratch_rev2_P2_S2_b/audit_check.py`); 47/47 exist and match their respective units.

## CHANGED OR ADDED RESULTS

none

## LEDGER REMARKS

none

## REQUESTS TO OTHER FILES

none
