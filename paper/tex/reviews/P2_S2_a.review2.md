# Second Proof-Level Audit: `P2_S2_a.tex` (Stage B, Pass 3)

## SUMMARY

- **Scope:** All 12 numbered results of `E:/Riemann Hypothesis/paper/tex/sections/P2_S2_a.tex` (`res:P2.S2.R01`, `R02`, `R03`, `R11`, `R08`, `R05`, `R07`, `R12`, `R13`, `R14`, `R15`, `R16`), plus the section introduction and conventions paragraph.
- **Verdict:** **0 blockers, 1 major, 5 minors** — all 6 findings repaired in place in `P2_S2_a.tex`. Every proof (including the rewritten `P2.S2.R15` proof via `R12`/`R13`, the contour proof of `R12(a)`, the Gallagher zero-sum proof of `R12(c)`, `R14`, and `R16`) was checked line by line for signs, constants, exponents, quantifier order, edge cases, totality conventions, and match against Appendix A (`P15_S1.tex`, `P15_S2.tex`), Part I (`P1_S1.tex`, `P1_S2.tex`), and the Lean 4 source (`rhq.py sig`/`src`). No statement changes and no Ledger remarks were required.
- **Compilation:** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P2_S2_a.tex" --name P2_S2_a_rev2` succeeds cleanly: **23 pages**, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines (all 21 undefined references are expected cross-section links to Part I and Appendix A; all 20 overfull boxes > 10pt lie strictly in `\Lean{...}` lines).

## PROOF REVIEW

### Finding 1 — `res:P2.S2.R12` (part (a)), severity: `major`

- **Issue:** In the contour-integration proof of `res:P2.S2.R12`~(a), the text wrote:
  `Then $\Sramp{\chi}(y)/y-K-\delta_\chi(\log y-1)+\sum_{\rho\in Z}\mathfrak m(\rho)y^{\rho-1}/(\rho(\rho-1))=y^{-1}(I_1+I_2+I_3)$, where $I_1$ is the integral over $\re s=c_y$, $\abs{\im s}>T'$, $I_2$ over the horizontal sides and $I_3$ over the left side, with the orientation of the boundary.`
  This omitted the factor $\frac{1}{2\pi i}$ from $I_1,I_2,I_3$ and gave the opposite orientation sign for $I_2$ and $I_3$: by the residue theorem on the positively oriented rectangle, $\frac{1}{2\pi i}\int_{(c_y)} - \sum\operatorname{Res} = \frac{1}{2\pi i}\int_{\text{tails}} - \frac{1}{2\pi i}\int_{\text{horiz (ccw)}} - \frac{1}{2\pi i}\int_{\text{left (ccw)}}$. Moreover, the immediately following bound $\abs{I_1}/y \le e(\log y + C_\zeta)/(\pi T')$ depends on the $\frac{1}{2\pi}$ factor ($\frac{1}{2\pi}\cdot\frac{2}{T'} = \frac{1}{\pi T'}$).
- **Verbatim `rhq.py` evidence (`ExplicitS` and `smoothed_explicit_formula`):**
```lean
[def] Formalism.HermitianLattices.Ext.PrimesInProgressions.ExplicitS  (Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/DeuringHeilbronnM.lean:53-67, dom=1)
    53| def ExplicitS : Prop :=
    54|   ∀ κ : ℝ, 0 < κ → κ ≤ 1 / 20 → ∃ C : ℝ, 0 < C ∧
    55|     ∀ (M : ℕ) [NeZero M] (χ : DirichletCharacter ℂ M) (T : ℝ), 3 ≤ M → 2 ≤ T →
    56|     ∃ (Z : Finset ℂ) (m : ℂ → ℕ) (K : ℂ),
    57|       (∀ ρ ∈ Z, IsLZero χ ρ ∧ 1 - κ < ρ.re ∧ |ρ.im| ≤ T + 1) ∧
    58|       (∀ ρ : ℂ, IsLZero χ ρ → 1 - κ / 2 ≤ ρ.re → |ρ.im| ≤ T → ρ ∈ Z) ∧
    59|       (∀ ρ ∈ Z, 1 ≤ m ρ) ∧
    60|       (∀ ρ ∈ Z, deriv (DirichletCharacter.LFunction χ) ρ ≠ 0 → m ρ = 1) ∧
    61|       (∀ t : ℝ, ((∑ ρ ∈ Z.filter (fun ρ => |ρ.im - t| ≤ 1), m ρ : ℕ) : ℝ) ≤
    62|         C * Real.log ((M : ℝ) * (|t| + 2))) ∧
    63|       ∀ y : ℝ, 2 ≤ y →
    64|         ‖Formalism.ZeroFreeDirichlet.Schi χ y / (y : ℂ) - K - (if χ = 1 then ((Real.log y - 1 : ℝ) : ℂ) else 0) +
    65|                   ∑ ρ ∈ Z, (m ρ : ℂ) * (y : ℂ) ^ (ρ - 1) / (ρ * (ρ - 1))‖ ≤
    66|           C * (((M : ℝ) * T) ^ C * y ^ (-(κ / 2)) + Real.log y * Real.log ((M : ℝ) * T) ^ 2 / T)
```
- **Fix applied:** Replaced the definition clause on line 246 with: `where $I_1$, $-I_2$ and $-I_3$ are $\frac1{2\pi i}$ times the integrals of $F(s)y^s/(s(s-1))$ over the tails $\re s=c_y$, $\abs{\im s}>T'$ (upwards), over the horizontal sides and over the left side, respectively, the latter two with the positive orientation of the boundary of the rectangle.`

### Finding 2 — `res:P2.S2.R12` (part (a)), severity: `minor`

- **Issue:** On line 236, the constant in $-\frac{\zeta'}{\zeta}(\sigma)\le\frac1{\sigma-1}+C_\zeta$ ($1<\sigma\le3$) was introduced as `with an absolute $C_\zeta$` without stating $C_\zeta\ge0$, while the bound on line 253 absorbs $C_\zeta$ via $C_\zeta\le (C_\zeta/\log 2)\log y$ for $y\ge2$.
- **Verbatim `rhq.py` evidence:** Same target declaration `Formalism.HermitianLattices.Ext.PrimesInProgressions.ExplicitS` as in Finding 1.
- **Fix applied:** Changed `with an absolute $C_\zeta$` to `with an absolute $C_\zeta\ge0$`.

### Finding 3 — `res:P2.S2.R16`, severity: `minor`

- **Issue:** On line 507 of the proof of `res:P2.S2.R16`, the prose wrote `by \cref{res:P2.S2.R02}~(b) with $\varepsilon=1$, $\beta_1\le1-c/m_0$`. In `res:P2.S2.R02`, the parameter is $\delta$ (and line 495 of `res:P2.S2.R16` already wrote `with $\delta=1$`), whereas $\varepsilon>0$ is the arbitrary bound parameter of `res:P2.S2.R16` itself.
- **Verbatim `rhq.py` evidence (`count_a`, `ExcBound`):**
```lean
[def] Formalism.ZeroFreeDirichlet.ExcBound  (Formalism/LandauZeroFreeBounds/LogDerivRegionChiOf.lean:50-53, dom=1)
    50| def ExcBound : Prop :=
    51|   ∀ ε : ℝ, 0 < ε → ∃ c : ℝ, 0 < c ∧ ∀ (q : ℕ) [NeZero q] (χ : DirichletCharacter ℂ q) (β : ℝ),
    52|     χ ^ 2 = 1 → χ ≠ 1 → DirichletCharacter.LFunction χ (β : ℂ) = 0 → β ≤ 1 - c * (q : ℝ) ^ (-ε)
[theorem] Formalism.HermitianLattices.Ext.LogarithmicIntegralBounds.count_a  (Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/MSqCount.lean:346-398, dom=7)
   346| theorem count_a (hP : PNTAPRelW) (hE : Formalism.ZeroFreeDirichlet.ExcBound) (ε : ℝ) (hε : 0 < ε) : ...
   352|   obtain ⟨c0, hc0, hcb0⟩ := hE 1 one_pos
```
- **Fix applied:** Changed `with $\varepsilon=1$` to `with $\delta=1$`.

### Finding 4 — `res:P2.S2.R16`, severity: `minor`

- **Issue:** On line 503 of the proof of `res:P2.S2.R16`, the prose wrote `So \cref{res:P2.S2.R15} applies to $X=U$, $M=m_0$, $b=a_0$`. The residue-class parameter of `res:P2.S2.R15` is $l_0$ (not $b$, which is a reserved C.1 letter).
- **Verbatim `rhq.py` evidence (`PNTAPRelW` and `count_pos`):**
```lean
[def] Formalism.HermitianLattices.Ext.LogarithmicIntegralBounds.PNTAPRelW  (Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/MeanSquareHypWIff.lean:38-47, dom=1)
    43|       ∀ (X : ℝ) (b : ℕ), 2 ≤ X → C₀ * Real.log M * Real.log (Real.log M + 2) ≤ Real.log X → b.Coprime M →
    44|         |(piAP X M b : ℝ) - mainAP e b X| ≤ ...
[theorem] Formalism.HermitianLattices.Ext.LogarithmicIntegralBounds.count_pos  (Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/MSqCount.lean:275-345, dom=6)
   315|   have hmain := he3 X a₀ hX2 hrange hcop
```
- **Fix applied:** Changed `$b=a_0$` to `$l_0=a_0$`.

### Finding 5 — `res:P2.S2.R07`, severity: `minor`

- **Issue:** Line 180 of the proof of `res:P2.S2.R07` introduced a local real variable `$a=(1-\beta_1)\log(NT)$`, reusing the reserved C.1 letter $a$.
- **Verbatim `rhq.py` evidence (`DeuringHeilbronnMB`, `GlobalTheory.Lin.Repulsion.repulsion`):**
```lean
[def] Formalism.HermitianLattices.Ext.PrimesInProgressions.DeuringHeilbronnMB  (Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/PNTDHBSt.lean:11-18, dom=1)
    11| def DeuringHeilbronnMB : Prop :=
    12|   ∃ (c₀ c₁ c₂ : ℝ) (B : ℕ), 0 < c₀ ∧ 0 < c₁ ∧ 0 < c₂ ∧
    13|     ∀ (M : ℕ) [NeZero M] (χ₁ χ : DirichletCharacter ℂ M) (β₁ T : ℝ) (ρ : ℂ),
    14|     3 ≤ M → 2 ≤ T → χ₁ ^ 2 = 1 → χ₁ ≠ 1 → DirichletCharacter.LFunction χ₁ (β₁ : ℂ) = 0 →
    15|     1 - c₁ / Real.log ((M : ℝ) * T) < β₁ → β₁ < 1 →
    16|     IsLZero χ ρ → 1 - c₀ ≤ ρ.re → |ρ.im| ≤ T → (χ, ρ) ≠ (χ₁, (β₁ : ℂ)) →
    17|     c₂ * Real.log (c₁ / ((1 - β₁) * Real.log ((M : ℝ) * T) ^ B)) / Real.log ((M : ℝ) * T) ≤ 1 - ρ.re
```
- **Fix applied:** Renamed the local dummy variable `$a$` to `$\alpha$` on line 180.

### Finding 6 — `res:P2.S2.R11` (remark), severity: `minor`

- **Issue:** Line 102 (in the remark following `res:P2.S2.R11`) contained the raw non-ASCII letter `á` in `Halász--Montgomery` (inconsistent with `Tur\'an` and `S\'os` elsewhere in the file).
- **Verbatim `rhq.py` evidence (`ZeroDensityBox`, `ZD.zero_density_box`):**
```lean
[theorem] Formalism.HermitianLattices.Ext.PrimitiveCharacterCasts.ZD.zero_density_box  (Formalism/GL3MeanSquares/GenusMeanAsymptotics/JacobiCharacterSums/CountZAll.lean:13-16, dom=44)
    13| theorem zero_density_box : Formalism.HermitianLattices.Ext.PrimitiveCharacterCasts.ZeroDensityBox :=
    14|   final_bound_of_assembly (coefficient_square_bound Formalism.FX.divisor_weight_bound) (zero_detection mollifier_identity)
    15|     (blockCountOf_statement duality_inequality (pair_twist_bound pair_sum_bound)) numeric_constants
```
- **Fix applied:** Replaced `Halász--Montgomery` with `Hal\'asz--Montgomery` in the remark on line 102. (The theorem title on line 82 was left untouched to match `label_index.tsv` and avoid an unnecessary statement edit; `pdflatex` produces 0 `"Missing character"` lines.)

### Verification notes on units with no findings

- **`res:P2.S2.R01`:** Verified against `ZFRDirichlet`, `InRegion`, `IsLZero`, `page_across`, `GlobalTheory.ExceptionalPair.main`, `GlobalTheory.Lin.IsExc`, `ZeroFreePrincipal.zero_free`, `ZeroFreeComplex.zero_free_region`, `RealZeroNearOne.main`, `exists_dirichletLFunction_zero_gap_near_one`, and `res:A.2.1` (a),(b). All four parts (a)–(d), including the level change via \eqref{eq:P2S2a-F0} and $N^{3/2}\ge\log(3N)$ for $N\ge3$, are completely sound.
- **`res:P2.S2.R02`:** Verified against `SiegelLower`, `ExcBound`, `res:A.2.2`, and `res:P1.S1.R04`. The elementary proof of $\varphi(N)\ge 2^{-2^{1/\delta}}N^{1-\delta}$ and both parts (a),(b) (including $\beta\le0$) are completely sound.
- **`res:P2.S2.R03`:** Verified line by line against `GlobalTheory.exists_prod_abs_sub_ge_on_segment` (42 lines). The Lagrange-interpolation proof of Chebyshev's leading-coefficient bound is complete and holds for all $N\ge1$ (and $N=0$ is handled separately).
- **`res:P2.S2.R11`:** Verified against `ZeroDensityBox`, `ZeroFreeBox`, `QH.count_bad`, `QH.count_bad_core`, and `res:A.2.4` (a). Both the reduction of (a) ($\frac9{400}+\frac{91}{400}=\frac14$) and the injectivity argument of (b) are completely sound.
- **`res:P2.S2.R08`:** Verified against `LogDensityM`, `GlobalTheory.Lin.LogFree.zero_density`, `zerosBox`, `ord`, `res:A.2.4` (a),(b), and `res:A.2.6` (a). Covering $[-T,T]$ by $\le\lceil T\rceil+1\le 2T$ unit windows centered in $[-T,T]$ and taking $\eta=\min(\eta_G,\frac12)$ are completely sound.
- **`res:P2.S2.R05`:** Verified against `DHTuran2`, `turan_power_sum_bound`, `GlobalTheory.powerSum_second_main`, and `res:A.2.3`. Both parts (a),(b) (including the all-zero case) are completely sound.
- **`res:P2.S2.R12` (parts (b),(c)):** Verified against `SharpenS`, `differenced_explicit_formula`, `ZeroSum`, `ZeroSumOfB`, `zero_sum_bound_lossy`, `eOf`, `etaOf`, `excW`, `IsExcPair`, `cZ`. All differencing inequalities in (b) and all four steps of Gallagher's zero-sum argument in (c) are completely sound.
- **`res:P2.S2.R13`:** Verified against `PI.ExplicitFormulaWith`, `PI.ZerosWindowWith`, `PI.psi0`, `GlobalTheory.ExplicitFormulaRight.explicit_formula_right`, `GlobalTheory.T.norm_psi0_add_zsum_le`, `res:A.2.6` (a),(c), and `res:A.1.1`. All constants (including $2(1+\log T)\log(N(T+2))\le 10\log^2(NT)$ and $N^2\log^2(3N)\le N^3\log^2(NyT)$ for $NyT\ge 4N$) are completely sound.
- **`res:P2.S2.R14`:** Verified line by line against `QH.psi_thin`, `QH.NoExc`, `QH.pt_zero_free`, `QH.pt_zero_symm`, `QH.pt_core`, `QH.pt_zero_sum`. All four steps (including Step 3 at $T=1$ and $\log(T+3)\le w+2$) are completely sound.
- **`res:P2.S2.R15`:** Verified line by line against `PNTAPRelW`, `mainAP`, `piAP`, `liX`, `pnt_progressions_relative_weak_holds`, `psi_relative_near_range`, `psi_relative_far_range`, `glue_ranges`, `prime_count_of_psi`, `etaOf_lower`, `zero_in_region`. Every inequality in (E1)–(E2), Step 1a (near range via `R13(c)`/`R13(b)`/`R01(a)`), Step 1b (far range via `R12(a)(b)(c)`), Step 1c (gluing), and Step 2 (partial summation from $\psi$ to $\pi$, including $0\le E'\le 3\sqrt X$, $\psi-\vartheta\le 3\sqrt v\log v$, and $15\sqrt X\le E_5E$) is completely sound; Gallagher's Theorem 7 is not used.

## LEANREF POINTER AUDIT

- **Inline `\LeanRef{...}` pointers checked:** `0` (`P2_S2_a.tex` contains `0` inline `\LeanRef{...}` calls).
- **Invalid or misleading `\LeanRef{...}` pointers found/fixed:** `0`.
- **Supplementary check of `\Lean{...}` blocks:** All `91` Lean declaration names across the `12` `\Lean{...}` lines of `P2_S2_a.tex` were batch-checked via `rhq.py sig` (`E:/Riemann Hypothesis/paper/tex/build/scratch_rev2_P2_S2_a/sigs.txt`); all `91` exist (`rc=0`) and match the corresponding units.

## CHANGED OR ADDED RESULTS

none

## LEDGER REMARKS

none

## REQUESTS TO OTHER FILES

none
