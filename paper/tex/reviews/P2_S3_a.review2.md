# Stage B Proof-Level Second Read: `P2_S3_a` (`P2.S3.R01`–`P2.S3.R07`)

## SUMMARY

All 7 numbered results (`res:P2.S3.R01` through `res:P2.S3.R07`) in `E:/Riemann Hypothesis/paper/tex/sections/P2_S3_a.tex` were independently audited at proof level against the Lean 4 source (`rhq.py sig`/`src`/`file` and `rhx.py deps`), against all cited external statements (`res:P0.S2.R06`, `res:P1.S4.R08`, `res:P2.S2.R01`, `res:P2.S2.R15`, `res:P2.S2.R16`, `res:A.1.4`, `res:A.2.6`, `res:A.2.10`), and by re-verifying every algebraic, analytic, and numerical step.

- **Findings:** 0 blockers, 0 majors, 5 minors (4 proofs repaired in place: `res:P2.S3.R02`, `res:P2.S3.R04`, `res:P2.S3.R05`, `res:P2.S3.R06`).
- **Statements changed or added:** none (every statement matches its Lean root(s) verbatim or in a cleanly proved explicit/stronger form).
- **Disguised outlines / Ledger remarks:** none. Every proof is complete in ordinary mathematics, and the cone sizes (`dom`) of all roots correspond directly to the steps written on the page.
- **`\LeanRef` pointers:** 0 present in `P2_S3_a.tex` (all 49 `\Lean{...}` root declarations were additionally batch-verified via `rhq.py sig` and all 49 resolved cleanly).
- **Compilation (`build_section.py ... --name P2_S3_a_rev2`):** OK, 16 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines, 0 overfull boxes, 0 non-ASCII characters.

## PROOF REVIEW

### Finding 1 — `res:P2.S3.R02` (b) (severity: `minor`)
- **Issue:** The statement asserts that the integer $a_0$ "depends only on $m_0(y,q)$", while the proof previously invoked the Chinese remainder theorem for "an integer $a_0$ with $a_0\equiv7\ (16)$ and $a_0\equiv-1\ (M)$" without fixing a canonical representative modulo $16M$ or explicitly noting $M=m_0(y,q)/16$.
- **Verbatim Lean evidence (`rhq.py src QH.exists_coprime_primePairSetSecond_eq_PPset` and `ExistsCoprimePrimePairSetSecondEqPPset.lean`):**
```lean
    14| private theorem chineseRemainder_finiteCover (M : ℕ) (h : Nat.Coprime 2 M) : ∃ a : ℕ, a.Coprime (16 * M) ∧
    15|     ∀ d : ℕ, (d % 16 = 7 ∧ M ∣ d + 1) ↔ d % (16 * M) = a % (16 * M) := by
...
    23|   obtain ⟨c, hc1, hc2⟩ := Nat.chineseRemainder h16 7 (M - 1)
...
    56| theorem exists_coprime_primePairSetSecond_eq_PPset :
    57|     ∀ (z z' : ℝ) (q : ℕ), q.Prime → q ≠ 2 → ∃ a₀ : ℕ, a₀.Coprime (16 * oddM z q) ∧
    58|       primeSetTwoBounds z z' q = PPset (16 * oddM z q) a₀ (Real.exp z') := by
```
- **Fix applied:** Replaced "an integer $a_0$" with "a unique integer $a_0\in\{0,\dots,16M-1\}$" and clarified "since $M=m_0(y,q)/16$, it depends only on $m_0(y,q)$".

### Finding 2 — `res:P2.S3.R04` Step 5 (5.3) (severity: `minor`)
- **Issue:** In bounding the even prime-power contribution to $\Sigma_*$, the proof stated: "The prime powers $p^{2\beta}\le N$ are the squares $l^2$ of the prime powers $l=p^\beta\le N$". As a set equality this is false (a prime power $l=p^\beta$ with $\sqrt N < l \le N$ has $l^2 > N$). Note that Lean (`QH.RR_le`) uses a subset inclusion `(Icc 1 N).filter ... ⊆ (Icc 1 N).image (fun m => m ^ 2)` rather than an equality, so the downstream inequality $\sum_{l\le M'} g(l) \le \sum_{l\ge 1} \min(1,y/l^2) \le 3\sqrt y$ still held, making this a minor proof-wording bug.
- **Verbatim Lean evidence (`rhq.py src QH.RR_le`):**
```lean
    30|     have hsub : (Icc 1 N).filter (fun n => IsPrimePow n ∧ Even (n.factorization n.minFac))
    31|         ⊆ (Icc 1 N).image (fun m => m ^ 2) := by
    32|       intro n hn
    33|       simp only [Finset.mem_filter, Finset.mem_Icc] at hn
    34|       obtain ⟨⟨hn1, hnN⟩, hpp, hev⟩ := hn
    35|       obtain ⟨p, k, hp, hk, rfl⟩ := (isPrimePow_nat_iff _).1 hpp
    36|       rw [Nat.pow_minFac hk.ne', hp.minFac_eq, Nat.factorization_pow_self hp] at hev
    37|       obtain ⟨j, rfl⟩ := hev
    38|       refine Finset.mem_image.2 ⟨p ^ j, ?_, by ring⟩
    39|       have h1 : 1 ≤ p ^ j := Nat.one_le_pow _ _ hp.pos
    40|       have h2 : p ^ j ≤ p ^ (j + j) := Nat.pow_le_pow_right hp.pos (by omega)
    41|       exact Finset.mem_Icc.2 ⟨h1, h2.trans hnN⟩
```
- **Fix applied:** Changed `of the prime powers $l=p^\beta\le N$` to `of the prime powers $l=p^\beta\le\sqrt N$` and explicitly invoked the Abel-summation bound with $M'=\floor{\sqrt N}\ge1$.

### Finding 3 — `res:P2.S3.R05` (c) (severity: `minor`)
- **Issue:** At the end of the proof of (c), the text wrote "because the factor in front of $\abs P$ decreases in $Y$ and is at most $\eta$ at $Y_0$." Since the statement allows $C=0$ (`0 ≤ C` in `QH.bad_share`), the factor $\frac{32C}{\tau}Y^{-\tau}(1-2^{-\tau})^{-1}$ is identically $0$ when $C=0$, hence non-increasing rather than strictly decreasing.
- **Verbatim Lean evidence (`rhq.py sig QH.bad_share`):**
```lean
   251| theorem bad_share :
   252|     ∀ C τ η : ℝ, 0 ≤ C → 0 < τ → 0 < η → ∃ Y₀ : ℝ, ∀ Y ≥ Y₀, ∀ (X Z : ℝ) (P B : Finset ℕ) (κ : ℕ → ℂ),
   253|       (∀ n, ‖κ n‖ ≤ 1) → MeanSq C Z P (Set.Icc Y X) → B ⊆ P →
   254|       (∀ q ∈ B, ∃ y ∈ Set.Icc Y X, y ^ (1 / 2 + τ) / 2 < ‖S Z y q κ‖) → (B.card : ℝ) ≤ η * P.card
```
- **Fix applied:** Changed `decreases in $Y$` to `is non-increasing in $Y$`.

### Finding 4 — `res:P2.S3.R06` (L2) (severity: `minor`)
- **Issue:** In reducing `res:P2.S3.R06` (a) to the classical input `\cref{res:A.2.6}` (the paper's replacement for Lean's `landau_lemma_lfunction_zeros` / `landau_local3` in `tail_box_negLD`), the text introduced a single constant $C_W\ge1$ for both the zero count and the local partial-fraction bound, whereas `\cref{res:A.2.6}` names these two constants $C_W$ and $C_W'$.
- **Verbatim Lean evidence (`rhq.py sig Formalism.HermitianLattices.Ext.BoxTail.tail_box_negLD`):**
```lean
    35| theorem tail_box_negLD (δ : ℝ) (hδ : 0 < δ) : ∃ K : ℝ, 0 ≤ K ∧
    36|     ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (Q : ℝ), χ ≠ 1 → 2 ≤ Q → (N : ℝ) ≤ Q →
    37|       Formalism.HermitianLattices.ZeroFreeRegionGL2.ZeroFreeBox Q χ →
    38|       ∀ s : ℂ, 1 - 1 / 400 + δ ≤ s.re → |s.im| ≤ Q - 1 →
    39|         ‖Formalism.ZeroFreeDirichlet.negLD χ s‖ ≤ K * Real.log Q
```
- **Fix applied:** Explicitly wrote `(taking $C_W\ge1$ to be the larger of the constants $C_W,C_W'$ of \cref{res:A.2.6})`.

### Finding 5 — `res:P2.S3.R06` (b), Perron kernel computation (severity: `minor`)
- **Issue:** In computing $J(X)=\frac{1}{2\pi i}\int_{c-i\infty}^{c+i\infty}X^w\frac{dw}{w(w-1)}=(X-1)_+$ (the paper's explicit evaluation of the kernel underlying Lean's `perron_formula_character` called by `tail_shift_identity`):
  1. Absolute convergence on $\re w=c>1$ cited only $\abs{w(w-1)}\ge(\im w)^2$, omitting that $\abs{w(w-1)}\ge c(c-1)>0$ rules out any singularity at $\im w=0$.
  2. For $X\ge1$, "On its horizontal sides $\abs{X^w}\le X^c$ and $\abs{w(w-1)}\ge T'^2$, so they contribute at most $(c+R)X^c/T'^2$ in absolute value" was ambiguous by a factor of $2$: to the raw contour integral $\int_\partial$ (which is what the adjacent left-side bound $\int_{\R}dv/(R^2+v^2)=\pi/R$ estimates, without the $\frac{1}{2\pi}$ factor), *each* horizontal side contributes at most $(c+R)X^c/T'^2$ (and both together at most $2(c+R)X^c/T'^2$). The identical ambiguity occurred for $X<1$ with $(R-c)X^c/T'^2$ alongside $\pi X^R/(R-1)$.
- **Verbatim Lean evidence (`rhq.py src Formalism.HermitianLattices.Ext.BoxTail.tail_shift_identity`):**
```lean
    20| theorem tail_shift_identity {N : ℕ} [NeZero N] (χ : DirichletCharacter ℂ N) (hχ : χ ≠ 1) (y σ₁ T : ℝ)
    21|     (hy : 1 ≤ y) (hσ₁ : 0 < σ₁) (hσ₁' : σ₁ < 1) (hT : 0 < T)
    22|     (hzf : ∀ w : ℂ, σ₁ ≤ w.re → w.re ≤ 2 → |w.im| ≤ T → DirichletCharacter.LFunction χ w ≠ 0) :
    23|     (2 * Real.pi : ℂ) * (Formalism.ZeroFreeDirichlet.Schi χ y - Formalism.ZeroFreeDirichlet.negLD χ 1 * y) =
    24|       (∫ t in (Set.Ioc (-T) T)ᶜ, Formalism.ZeroFreeDirichlet.Fchi χ y (((2 : ℝ) : ℂ) + (t : ℂ) * I))
    25|       + I * ((∫ x in σ₁..2, Formalism.ZeroFreeDirichlet.Fchi χ y ((x : ℂ) + ((-T : ℝ) : ℂ) * I))
    26|           - ∫ x in σ₁..2, Formalism.ZeroFreeDirichlet.Fchi χ y ((x : ℂ) + (T : ℂ) * I))
    27|       + ∫ u in (-T)..T, Formalism.ZeroFreeDirichlet.Fchi χ y ((σ₁ : ℂ) + (u : ℂ) * I) := by
    28|   obtain ⟨hint, hS⟩ := Formalism.ZeroFreeDirichlet.perron_formula_character N χ y hy 2 (by norm_num)
```
- **Fix applied:** Changed the convergence bound on $\re w=c$ to $\abs{w(w-1)}\ge\max(c(c-1),(\im w)^2)$, and changed "so they contribute at most $(c+R)X^c/T'^2$ in absolute value" (resp. "the horizontal sides contribute at most $(R-c)X^c/T'^2$") to "so each contributes at most $(c+R)X^c/T'^2$ in absolute value to the contour integral" (resp. "each horizontal side contributes at most $(R-c)X^c/T'^2$ to the contour integral").

### Additional units audited with 0 findings
- **`res:P2.S3.R01`:** Verified against `UpperTheory.Top.WinPair` (all 10 fields), `QH.Rows`, `QH.primePairSetFirst`, `QH.primeSetTwoBounds`, `oddM`, `PPset`. Exact match.
- **`res:P2.S3.R03`:** Verified end-to-end against `QH.twistK`, `QH.final_ineqK`, `twist_one`, `twist_decomp`, `MSqTwistA.lean`, `MSqTwistB.lean`, `jacobi_class` (`MSqJac.lean`), `jacobi_separate` (`MSqOrth.lean`), `liX_pow_le`, `page_across`, and `res:P2.S2.R01` / `res:P2.S2.R15` / `res:P2.S2.R16`. All inequalities (1.1)–(1.4), (N1)–(N4), choice of fixed $e(M)$, residue-class decomposition, main-term cancellation, and final combination check out exactly.
- **`res:P2.S3.R07`:** Verified end-to-end against `Kappa4Loglog.lean` (`kappa4_num`, `kappa4_loglog`, `kappa4`), `TailKExp.lean` (`tailK_exp`, `tailK_num`, `tailK`), `kappaC.lean` (`kappaC`), `finite_splitting_of_group`, `BoxOfS.lean` (`num_box`, `box_of_S`), `mertensUpper.lean` (`mertens_upper_sum_log`, `mertens_upper_log_le`, `mertens_upper_psi_bound`, `mertens_upper_nat`, `Deduction.mertens_upper`), and `QH.GoodC`/`QH.Box`. All numerical estimates (including $N'\ge25$ and $N'\le24$ in (f), $l_0=20000$ in (a), $400000$ and $200/52+2/13=4$ in (b), $3K_\delta\le Y^{\eps/4}$ and $403\log Y$ in (c), boundary $0<y<1$ in (d), and $2Y^\eps\le y^{1/2+\tau}$ for $Y\ge16$ in (e)) were verified analytically and numerically.

## LEANREF POINTER AUDIT

- **`\LeanRef{...}` inline pointers checked:** 0 (none appear in `P2_S3_a.tex`; every proof writes out its verification steps directly without delegating to `\LeanRef`).
- **Invalid or misleading `\LeanRef` pointers found/fixed:** 0.
- **Supplementary `\Lean{...}` root audit:** All 49 Lean declaration names across the seven `\Lean{...}` lines of `P2_S3_a.tex` were batch-checked via `rhq.py sig`; all 49 exist (`rc=0`) and match their respective units.

## CHANGED OR ADDED RESULTS

none

## LEDGER REMARKS

none

## REQUESTS TO OTHER FILES

none
