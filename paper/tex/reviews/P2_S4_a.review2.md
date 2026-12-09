# Stage B Review 2 (Pass 3): `P2_S4_a`

File reviewed: `E:/Riemann Hypothesis/paper/tex/sections/P2_S4_a.tex`
Evidence updated: `E:/Riemann Hypothesis/paper/tex/sections/P2_S4_a.evidence.md`
Build verified: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P2_S4_a.tex" --name P2_S4_a_rev2` -> `OK`, `pages=20`, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines, `0` overfull boxes `> 10pt` (`max 8pt`), `25` external undefined references (to other sections, all verified in `label_index.tsv`).

## SUMMARY

All 15 numbered results (`res:P2.S4.R01`, `R01a`, `R01b`, `R01c`, `R01d`, `R02`, `R03`, `R05`, `R05a`, `R05b`, `R09.L1`, `R09.L2`, `R09.L3`, `R09.L4`, `R09`) were independently audited against `lean-archive/lean/src` (signatures and full proof bodies read via `rhq.py`), all external `\cref` targets were checked against the printed statements in `P1_S5.tex`, `P2_S1_a.tex`, `P2_S2_b.tex`, `P2_S2_c.tex`, and `P15_S2.tex`, and all numerical inequalities and edge cases were re-verified by hand and script.

- **Blockers:** 0
- **Majors:** 1 (repaired in place: false inequality $100^{8/\varepsilon} > 2$ for arbitrary $\varepsilon > 0$ in the proof of `res:P2.S4.R09.L3`~(b))
- **Minors:** 5 (4 repaired in place: section overview summary of `res:P2.S4.R09`, empty-set edge case in `res:P2.S4.R01`~(b2), `\nu` -> `\pg` in `res:P2.S4.R02`~(b3), explicit `~(b)` reference to `res:P2.S4.R09.L3` in `res:P2.S4.R09`; 1 editorial notation sync in `res:P2.S4.R01d` logged without changing the statement)
- **Proofs repaired:** 4 (`res:P2.S4.R01`, `res:P2.S4.R02`, `res:P2.S4.R09.L3`, `res:P2.S4.R09`, plus the section overview paragraph)
- **Changed or added result statements:** none
- **Ledger remarks added:** none (every Lean cone in this chunk has small `dom` count, max `dom=88` for `topsFrame`, and every intermediate lemma is proved in full on the page)

## PROOF REVIEW

### Finding 1 — `res:P2.S4.R09.L3` (part (b) proof) — Severity: `major` (FIXED)

- **Issue:** Line 455 of `P2_S4_a.tex` asserted that $N_\ast - 1 = \lceil \max(6eG_\ast\delta, (\vartheta+3)\log_2 x)\rceil$ satisfies $N_\ast - 1 \ge 1$ "because $x \ge 100^{8/\varepsilon} > 2$". However, the statement of `res:P2.S4.R09.L3`~(b) (and its Lean root `UpperTheory.BernoulliSumsFrobeniusOrbits.orbit_terms`) holds for *every* real $\varepsilon > 0$, with no upper bound on $\varepsilon$. Whenever $\varepsilon \ge 8\log_2(100) \approx 53.15$, the inequality $100^{8/\varepsilon} > 2$ is false (for example, at $\varepsilon = 60$, $100^{8/60} \approx 1.848 < 2$).
- **Verbatim `rhq.py` evidence:**
```lean
[theorem] UpperTheory.BernoulliSumsFrobeniusOrbits.orbit_terms  (Development/AutomorphicArithmetic/ThickFrames/orbitTerms.lean:97-262, dom=4)
    97| theorem UpperTheory.BernoulliSumsFrobeniusOrbits.orbit_terms :
    98|     ∀ eps Co Lb : ℝ, 0 < eps → ∃ Cb x₀ : ℝ, 0 < Cb ∧ ∀ x ≥ x₀, ∀ n L₂ : ℕ, x ^ (eps / 4) ≤ (n : ℝ) → (n : ℝ) ≤ Co * x ^ hE eps →
    99|       (L₂ : ℝ) ≤ Lb →
...
   132|   refine ⟨A * (B + 2), max (max y₀ 1) ((100 : ℝ) ^ (8 / eps)), mul_pos hApos (by linarith), ?_⟩
...
   228|     have hN1 : Formalism.MainNotions.G.orbitWindowCount r δ h x - 1
   229|         = ⌈max (6 * Real.exp 1 * (Formalism.MainNotions.G.goodG' r δ h x : ℝ) * δ) ((h + 3) * Real.logb 2 x)⌉₊ := by
   230|       simp only [Formalism.MainNotions.G.orbitWindowCount, Nat.add_sub_cancel]
   231|     have hT3 : binUpper (Formalism.MainNotions.G.goodG' r δ h x) δ (Formalism.MainNotions.G.orbitWindowCount r δ h x - 1) ≤ x ^ (-(h + 3)) := by
   232|       rw [hN1]
   233|       refine le_trans (ot_binUpper_le _ _ δ hδpos.le hδ1 (le_trans (le_max_left _ _) (Nat.le_ceil _))) ?_
   234|       apply hexpb
   235|       have hl2 : Real.log x ≤ Real.logb 2 x := by
   236|         rw [Real.logb, le_div_iff₀ (Real.log_pos one_lt_two)]
   237|         have := Real.log_two_lt_d9
   238|         nlinarith
   239|       calc (h + 3) * Real.log x ≤ (h + 3) * Real.logb 2 x := mul_le_mul_of_nonneg_left hl2 (by linarith)
   240|         _ ≤ max (6 * Real.exp 1 * (Formalism.MainNotions.G.goodG' r δ h x : ℝ) * δ) ((h + 3) * Real.logb 2 x) :=
   241|             le_max_right _ _
   242|         _ ≤ _ := Nat.le_ceil _
```
(In Lean, `ot_binUpper_le` handles $N=0$ as well via lines 10--24, so Lean did not need $N_\ast - 1 \ge 1$.)
- **Fix applied:** In `P2_S4_a.tex` line 455, replaced `because $x\ge100^{8/\eps}>2$` with `because $x\ge100^{8/\eps}>1$ gives $(\vartheta+3)\log_2x>0$`. Since $8/\varepsilon > 0$ for every $\varepsilon > 0$, $100^{8/\varepsilon} > 1$ holds unconditionally, giving $\log_2 x > 0$, $(\vartheta+3)\log_2 x > 0$, and hence $\lceil \max(\dots) \rceil \ge 1$.

### Finding 2 — Section overview prose (line 6, referencing `res:P2.S4.R09`) — Severity: `minor` (FIXED)

- **Issue:** The section overview stated that `res:P2.S4.R09` constructs $\mathcal{T}$ "in which the pattern of $\mathcal{T}$ along every long Frobenius orbit is good in the sense of \cref{res:P2.S4.R05a} (\cref{res:P2.S4.R09})". In fact, `res:P2.S4.R09`~(iii) and `topsGroup` do not assert that *every* long Frobenius orbit is good; they bound the weighted count of elements $t \in \mathcal{T}$ whose pattern fails to be good by $4 C_b x^{-2} \delta_1 |A| \sum_{p \in \mathcal{P}} \omega_p$.
- **Verbatim `rhq.py` evidence:**
```lean
[theorem] UpperTheory.BernoulliSumsFrobeniusOrbits.topsGroup  (Development/AutomorphicArithmetic/ThickFrames/topsGroup.lean:64-144, dom=85)
    73|         ∑ p ∈ PP, ω p * (({t : A | t ∈ TT ∧ ¬ Formalism.MainNotions.G.IsGoodOrbit (addOrderOf (hp p))
    74|             (Finset.univ.filter (fun i : Fin (addOrderOf (hp p)) => bs (hp p) t + (i : ℕ) • hp p ∈ TT)) L₂ (KE eps) (rE eps)
    75|             (dE eps x) (hE eps) x}.ncard : ℕ) : ℝ) ≤ 4 * (Cb * x ^ (-2 : ℝ)) * dE eps x * Fintype.card A * ∑ p ∈ PP, ω p := by
```
- **Fix applied:** Reworded line 6 to "and in which the weighted count of elements of $\Top$ whose pattern along a long Frobenius orbit fails to be good in the sense of \cref{res:P2.S4.R05a} is $O(x^{-2}\dOne|A|)$ times the total weight (\cref{res:P2.S4.R09})."

### Finding 3 — `res:P2.S4.R01` (proof of (b), subclaim `(b2)`) — Severity: `minor` (FIXED)

- **Issue:** Subclaim `(b2)` was stated only for a *non-empty* finite set $T'$, whereas `(b3)` immediately applied `(b2)` to each $s \in \{1,\dots,L\}$ without noting the empty-set case.
- **Verbatim `rhq.py` evidence:**
```lean
[theorem] GlobalTheory.card_exc_fixed_le  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/DivLeRpowThreeQuarters.lean:66-141, dom=3)
    66| theorem card_exc_fixed_le (hR : Formalism.CyclotomicNorms.RootsOfUnityCount) (Y : ℝ) (hY : 2 ≤ Y) (ℓ d : ℕ)
    67|     (hd : 1 ≤ d) (T : Finset ℕ)
    68|     (hT : ∀ g ∈ T, Y ≤ g ∧ (g : ℝ) ≤ 2 * Y ∧ Formalism.CyclotomicNorms.Exc g d ℓ) :
    69|     (T.card : ℝ) ≤ 2 * d * (Y ^ ((3 : ℝ) / 4) + 1) := by
...
    72|   rcases T.eq_empty_or_nonempty with rfl | hne
    73|   · rw [Finset.card_empty, Nat.cast_zero]
    74|     exact mul_nonneg (by positivity) (by linarith)
```
- **Fix applied:** Dropped "non-empty" in `(b2)` and added "The bound is trivial if $T'=\emptyset$; otherwise" before taking the minimum $w$.

### Finding 4 — `res:P2.S4.R02` (proof of (b3), line 230) — Severity: `minor` (FIXED)

- **Issue:** Line 230 used raw `2^{\nu+2}` instead of the global macro `2^{\pg+2}` (used on line 143 and defined in `macros.tex` as `\newcommand{\pg}{\nu}`).
- **Verbatim `rhq.py` evidence:**
```lean
[theorem] GlobalTheory.HostSplit.split_of_one_mod  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/NcardPrimesOverOfStabilizer.lean:73-111, dom=2)
    81|   have h4Q : 4 ∣ H.QS := (show (2 : ℕ) ^ 2 ∣ 2 ^ (R.e + 2) from pow_dvd_pow 2 (by omega)).trans H.tower_dvd
```
- **Fix applied:** Changed `2^{\nu+2}` to `2^{\pg+2}` on line 230.

### Finding 5 — `res:P2.S4.R09` (proof, lines 501 and 509) — Severity: `minor` (FIXED)

- **Issue:** Lines 501 and 509 cited `\cref{res:P2.S4.R09.L3}` without specifying part `~(b)` (after `res:P2.S4.R09.L3` was split into `(a)` and `(b)`, the constants $C_b, x_1$ and bound $C_b x^{-2}$ reside specifically in `(b)`).
- **Verbatim `rhq.py` evidence:**
```lean
[theorem] UpperTheory.BernoulliSumsFrobeniusOrbits.topsGroup  (Development/AutomorphicArithmetic/ThickFrames/topsGroup.lean:64-144, dom=85)
    77|   obtain ⟨Cb, x₀, hCb, hnum⟩ := UpperTheory.BernoulliSumsFrobeniusOrbits.orbit_terms eps Co Lb he
...
   106|       obtain ⟨h1, h2⟩ := hnum x hxx0 (addOrderOf (hp p)) L₂ (hPP p hpp) hn hL
```
- **Fix applied:** Updated both citations to `\cref{res:P2.S4.R09.L3}~(b)`.

### Finding 6 — `res:P2.S4.R01d` (statement, lines 143 and 155) — Severity: `minor` (NOT CHANGED IN STATEMENT; EDITORIAL NOTE)

- **Issue:** `res:P2.S4.R01d` writes "with elements written $(g_1,g_2,t)$ as in \cref{res:P2.S1.R01}; for $\gamma=(g_1,g_2,t)\in G$ we write $g_1(\gamma)=g_1$, $g_2(\gamma)=g_2$, $t(\gamma)=t$" and later $\varphi_p = t(\sigma)$, $\varphi_p = t(\mathrm{art}(p))$. Meanwhile `P2_S1_a.tex` (`res:P2.S1.R01`~(2) and `res:P2.S1.R06`~(iii)) now writes $(g_1, g_2, g_A)$ and $g_A(\sigma)$ (avoiding collision with the fixed rank letter $t$), and `P2_S4_b.tex` line 96 also writes $(g_1,g_2,g_A)$.
- **Verbatim `rhq.py` evidence:**
```lean
[def] Formalism.BasicNotions.primeClass  (Formalism/LocalRingCardinality/DataHost.lean:33-38, dom=1)
    33| noncomputable def primeClass {φ : Formalism.HC.Frame} (H : Formalism.HC.HostRaw φ) (p : ℕ) : PrimeClass :=
    34|   if p ∈ H.small then .ram2 else if p = H.q then .ramQ else if p = H.d then .ramD
    35|   else if jacobiSym (-(H.d : ℤ)) p = 1 then .splitK
    36|   else if H.psAt p = 1 then .signal
    37|   else .inertClass
[def] GlobalTheory.EX.hPH  (Development/AbelianVarietyTheory/Definitions/GlobalTwisting/ThinScalesIffHostBound.lean:19-23, dom=1)
    19| def hPH (H : Host R) (p : ℕ) : R.A :=
    20|   R.iotaInv (Classical.epsilon (fun g => g ∈
    21|     {g : R.GG | ∃ (P : Ideal (𝓞 H.E)) (_ : P.IsPrime) (_ : P.LiesOver (Ideal.span {(p : ℤ)}))
    22|       (σ : H.E ≃ₐ[ℚ] H.E), IsArithFrobAt ℤ σ P ∧ H.galE σ = g})).2
```
- **Action:** The definition itself is mathematically self-consistent and matches Lean exactly. Per the Stage B rule against unnecessary statement edits (to avoid triggering an unnecessary blind-unfolding pass), the statement of `res:P2.S4.R01d` is left unchanged; a cosmetic editorial pass may align `(g_1,g_2,t)` -> `(g_1,g_2,g_A)` jointly with `P2_S1_b.tex` lines 92 and 94.

### Verification of all remaining units (no issues found)
- `res:P2.S4.R01a`, `res:P2.S4.R01b`, `res:P2.S4.R01c`, `res:P2.S4.R03`, `res:P2.S4.R05`, `res:P2.S4.R05a`, `res:P2.S4.R05b`, `res:P2.S4.R09.L1`, `res:P2.S4.R09.L2`, `res:P2.S4.R09.L4`: every statement, constant, exponent, sign, quantifier order, edge case, and proof step was checked against the Lean source (`rhq.py src`) and verified completely sound.

## LEANREF POINTER AUDIT

- Unique `\LeanRef{...}` pointers in `E:/Riemann Hypothesis/paper/tex/sections/P2_S4_a.tex`: **0** (all proofs in this section are written out in full without delegating routine steps via `\LeanRef`).
- Invalid or misleading `\LeanRef` pointers found/fixed: **0**.
- In addition, all **141** Lean archive declarations cited across the 15 `\Lean{...}` lines (plus 1 explicitly labelled Mathlib input `Behrend.exists_large_sphere`) were batch-checked via `rhq.py sig`: all 141 resolve cleanly and match the corresponding results and proofs.

## CHANGED OR ADDED RESULTS

none

## LEDGER REMARKS

none

## REQUESTS TO OTHER FILES

- Cosmetic notation sync (editorial, non-blocking): `P2_S1_b.tex` (lines 92 and 94) still writes `t(\mathrm{art}(u))` (like `res:P2.S4.R01d` in `P2_S4_a.tex`), whereas `P2_S1_a.tex` (`res:P2.S1.R01`, `res:P2.S1.R06`) and `P2_S4_b.tex` (line 96) use `g_A` for the $A$-component of $G = \{\pm1\}\times\{\pm1\}\times A$. A paper-wide editorial pass can align `t(\cdot)` -> `g_A(\cdot)` in both files together.
