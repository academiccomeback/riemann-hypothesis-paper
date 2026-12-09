# Proof-Level Second Review (Stage B / Pass 3): `P3_S1_b.tex`

## SUMMARY

- **Scope:** All 22 numbered results in `E:/Riemann Hypothesis/paper/tex/sections/P3_S1_b.tex` (16 main results `res:P3.S1.R10d`--`res:P3.S1.R10m`, `res:P3.S1.R11`, `res:P3.S1.R12`, `res:P3.S1.R13`, `res:P3.S1.R15`, `res:P3.S1.R18`, `res:P3.S1.R19` and 6 numbered helper lemmas `res:P3.S1.R10f.L1`, `res:P3.S1.R10f.L2`, `res:P3.S1.R10j.L1`, `res:P3.S1.R10j.L2`, `res:P3.S1.R10l.L1`, `res:P3.S1.R15.L1`).
- **Lean verification:** All 76 unique declarations listed in the 22 `\Lean{...}` blocks were batch-checked via `rhq.py sig` (0 missing; all `dom` counts lie in `1..36`, confirming no disguised outlines over large cones). All `Prop` definitions, proof bodies, and key helper lemmas were read via `rhq.py src` (`batch1.txt`--`batch4.txt` and targeted queries in `paper/tex/build/scratch_rev2_P3_S1_b/`). Every `\cref` target (30 unique labels) was verified in `P3_S1_b.tex` or `paper/tex/reviews/label_index.tsv` (0 missing).
- **Findings and repairs:** 0 blockers, 2 majors (`res:P3.S1.R10k`~(b) wrong justification for well-definedness; `res:P3.S1.R11`~(b) missing rank-one / `R16(a)` justification), 4 minors (`res:P3.S1.R10i`, `res:P3.S1.R15.L1`, `res:P3.S1.R18`, `res:P3.S1.R19`). All 6 proof repairs were applied in place in `P3_S1_b.tex`. Zero statements, labels, `\Origin` marks, or `\Lean` lines were changed. Zero Ledger remarks were needed.
- **Compilation (`build_section.py ... --name P3_S1_b_rev2`):** `OK`, 15 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character"` lines, 0 overfull boxes > 10pt (max 8pt), 0 non-ASCII characters in `P3_S1_b.tex`.

## PROOF REVIEW

### Finding 1 — `res:P3.S1.R10k`~(b) (`major`)
- **Issue:** In the proof of `(b)(ii)`, the text wrote:
  `Hence $p\rho(y)\mapsto\rho''(\pi y)$ is a well-defined ($\rho''$ is injective) norm-preserving additive bijection of $\rho(N)/\!\!/\rho(S)$ onto $\rho''(\pi N)$`.
  Injectivity of $\rho''$ does not establish well-definedness of $p\rho(y)\mapsto\rho''(\pi y)$ (one needs $p\rho(y_1)=p\rho(y_2)\implies\rho''(\pi y_1)=\rho''(\pi y_2)$). Both well-definedness and injectivity follow directly from the norm equality $\norm{p\rho(y_1-y_2)}=\norm{\rho''(\pi(y_1-y_2))}$ proved in the preceding sentence. This is also exactly how the formalization constructs the bijection.
- **Verbatim `rhq.py` evidence:**
  ```
  [def] Formalism.HN.QuotientRealization.transport  (Formalism/HarderNarasimhan/HarderNarasimhanProofs/QuotRealize.lean:26-44, dom=1)
      26| def transport (f : M →+ E) (g : M →+ F) (L1 : Submodule ℤ E) (L2 : Submodule ℤ F)
      27|     (h1 : ∀ y, y ∈ L1 ↔ ∃ m, f m = y) (h2 : ∀ y, y ∈ L2 ↔ ∃ m, g m = y)
      28|     (hn : ∀ m, ‖f m‖ = ‖g m‖) : L1 →+ L2 where
      29|   toFun y := ⟨g ((h1 y).1 y.2).choose, (h2 _).2 ⟨_, rfl⟩⟩
      30|   map_zero' := by
      31|     apply Subtype.ext
      32|     have hs := ((h1 _).1 (0 : L1).2).choose_spec
      33|     show g _ = 0
      34|     rw [← map_zero g]
      35|     exact eq_of_norm_eq f g hn (by rw [hs, map_zero]; rfl)
  ```
  ```
  [theorem] Formalism.HN.QuotientRealization.covol_eq_of_norm_eq  (Formalism/HarderNarasimhan/HarderNarasimhanProofs/QuotRealize.lean:52-87, dom=3)
      52| theorem covol_eq_of_norm_eq (f : M →+ E) (g : M →+ F) (L1 : Submodule ℤ E) (L2 : Submodule ℤ F)
      53|     [DiscreteTopology L1] [DiscreteTopology L2]
      54|     (h1 : ∀ y, y ∈ L1 ↔ ∃ m, f m = y) (h2 : ∀ y, y ∈ L2 ↔ ∃ m, g m = y)
      55|     (hn : ∀ m, ‖f m‖ = ‖g m‖) : Formalism.F.covol L1 = Formalism.F.covol L2 := by
  ```
- **Fix applied:** Replaced the sentence with `Since $\norm{p\rho(y_1-y_2)}=\norm{\rho''(\pi(y_1-y_2))}$, the map $p\rho(y)\mapsto\rho''(\pi y)$ is a well-defined norm-preserving additive bijection of $\rho(N)/\!\!/\rho(S)$ onto $\rho''(\pi N)$;`.

### Finding 2 — `res:P3.S1.R11`~(b) (`major`)
- **Issue:** In the proof of `(b)`, the text wrote:
  `The only saturated proper submodule of $\cO y$ is $0$ (\cref{res:P3.S1.R10a}~(b),(c)), so $\mumin^\rho(\cO y)=\operatorname{slope}_\rho(\cO y)\ge\theta$ and $y\in B_{\ge\theta}$ (\cref{res:P3.S1.R10d}~(c)). Thus $\mathbb KB_{\ge\theta}=\mathbb KB$; $B_{\ge\theta}$ is saturated (\cref{res:P3.S1.R10d}~(a)) of the rank of $B$, so equals $B$ (\cref{res:P3.S1.R10a}~(c))`.
  `\cref{res:P3.S1.R10a}~(b),(c)` alone does not imply that $0$ is the only saturated proper submodule of $\cO y$ (its $\Z$-rank is $[\mathbb K:\Q]\ge2$, so it has non-zero saturated proper $\Z$-submodules). The missing step is that any non-zero $\cO$-submodule $S\subseteq\cO y$ has $\rk_{\mathbb K}S=1=\rk_{\mathbb K}(\cO y)$, hence $\rk_\rho S=[\mathbb K:\Q]=\rk_\rho(\cO y)$ by `\cref{res:P3.S1.R16}~(a)`, and only then does `\cref{res:P3.S1.R10a}~(c)` force $S=\cO y$. Likewise, passing from $\mathbb KB_{\ge\theta}=\mathbb KB$ to $\rk_\rho B_{\ge\theta}=\rk_\rho B$ requires `\cref{res:P3.S1.R16}~(a)`.
- **Verbatim `rhq.py` evidence:**
  ```
  [theorem] Formalism.ExtensionFiltration.muMin_line  (Formalism/MeanHeightDescent/AverageDegreeBounds/SpanMuMin.lean:85-143, dom=1)
     116|     obtain ⟨-, hrkN, -⟩ := Formalism.HN.place_lattice_structure K V ι b X hX N hNFG
     117|     haveI : FiniteDimensional K V := Module.Finite.of_basis b
     118|     have hkN : rkK (K := K) N = 1 := by
  ...
     138|     rw [hkN, mul_one] at hrkN
     139|     have hrkNL : rk (Formalism.HermitianLatticesTheory.realize b X) N = rk (Formalism.HermitianLatticesTheory.realize b X) (Submodule.span (𝓞 K) ({x} : Set V)) := by
     140|       rw [hrkN, hrkL]
  ```
  ```
  [theorem] Formalism.ExtensionFiltration.span_min_slope  (Formalism/MeanHeightDescent/AverageDegreeBounds/SpanMuMin.lean:146-187, dom=3)
     172|   have hrkS := (place_lattice_structure K V ι b X hX S hSfg).2.1
     173|   have hspanEq : Submodule.span K (S : Set V) = Submodule.span K (B : Set V) := by
  ...
     177|   have hrkK : rkK (K := K) S = rkK (K := K) B := by
     178|     unfold rkK
     179|     rw [hspanEq]
     180|   have hBS : B = S :=
     181|     (saturation_basic_properties (𝓞 K) V _ ρ B hlat).2.2.1 S B hsat hsat.1 le_rfl (by rw [hrkB, hrkS, hrkK])
  ```
- **Fix applied:** Explicitly wrote that any non-zero $\cO$-submodule $S\subseteq\cO y$ has $\rk S=1=\rk(\cO y)$, hence $\rk_\rho S=\rk_\rho(\cO y)$ by `\cref{res:P3.S1.R16}~(a)`, so the only saturated proper $\cO$-submodule of $\cO y$ is $0$ (`\cref{res:P3.S1.R10a}~(c)`), and cited `\cref{res:P3.S1.R16}~(a)` when deducing $\rk_\rho B_{\ge\theta}=\rk_\rho B$ from $\mathbb KB_{\ge\theta}=\mathbb KB$.

### Finding 3 — `res:P3.S1.R10i` (`minor`)
- **Issue:** The proof wrote `Every $y\in\R\Lambda$ equals $\sum_i\langle y,e_i\rangle e_i^*$, so $\Lambda^*=\bigoplus\Z e_i^*$, with Gram matrix $\Gamma^{-1}$`, leaving the $\R$-linear independence of $(e_i^*)$, discreteness of $\Lambda^*$, $\R\Lambda^*=\R\Lambda$, and $\rk\Lambda^*=\rk\Lambda$ implicit.
- **Verbatim `rhq.py` evidence:**
  ```
  [theorem] Formalism.HN.duality_basic  (Formalism/HarderNarasimhan/HarderNarasimhanProofs/Duality.lean:155-192, dom=9)
     155| theorem duality_basic (L : Submodule ℤ E) [DiscreteTopology L] :
     156|     DiscreteTopology (dualZ L) ∧ Formalism.F.rk (dualZ L) = Formalism.F.rk L ∧
     157|     Formalism.F.deg (dualZ L) = - Formalism.F.deg L ∧ dualZ (dualZ L) = L := by
  ...
     164|   have hwli := duality_linIndep v w hvw
     165|   have hdual : dualZ L = span ℤ (Set.range w) := by
  ...
     183|   have hcw := Formalism.F.discreteTopology_span_range_and_covol w hwli
  ```
- **Fix applied:** Made $\R$-linear independence of $(e_i^*)$ (from $\langle e_i^*,e_l\rangle=\delta_{il}$), discreteness by (G1) after `\cref{res:P3.S1.R01}`, $\R\Lambda^*=\R\Lambda$, and $\rk\Lambda^*=\rk\Lambda$ explicit.

### Finding 4 — `res:P3.S1.R15.L1` (`minor`)
- **Issue:** The proof deduced $\operatorname{ht}(N_-)\le\operatorname{ht}(\varphi N)$ by citing `\cref{res:P3.S1.R16}~(e)` without separating the case $N_-=0$, whereas `\cref{res:P3.S1.R16}~(e)` assumes a non-zero module (`Let $N\ne0$`). When $N_-=0$, $\varphi N\subseteq N_-=0$ gives equality trivially; when $N_-\ne0$, $\varphi N\supseteq gN_-\ne0$ (as $g\ge1$), so `\cref{res:P3.S1.R16}~(e)` applies.
- **Verbatim `rhq.py` evidence:**
  ```
  [theorem] Formalism.ExtensionFiltration.good_bad_split  (Formalism/MeanHeightDescent/AverageDegreeBounds/GoodBadCut.lean:383-458, dom=14)
     403|     have h1 : ht b X Nb ≤ ht b X I := by
     404|       by_cases hb : Nb = ⊥
     405|       · have : I = Nb := by rw [hb]; exact le_bot_iff.1 (hb ▸ hIle)
     406|         rw [this]
     407|       · have hI0 : I ≠ ⊥ := by
     408|           intro h0
     409|           obtain ⟨y, hy, hy0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hb
     410|           have h2 : (g : K) • y ∈ I := smul_mem_map_cut e g N hy
     411|           rw [h0, Submodule.mem_bot] at h2
     412|           exact hy0 ((smul_eq_zero.1 h2).resolve_left hg0)
     413|         exact (size_maximal_slope K V ι b X hX I hIfg hI0).2.2.2.2.2 Nb hIle hNbfg hrk
  ```
- **Fix applied:** Explicitly handled $N_-=0$ before invoking `\cref{res:P3.S1.R16}~(e)` for $N_-\ne0$ (noting $\varphi N\supseteq gN_-\ne0$).

### Finding 5 — `res:P3.S1.R18` (`minor`)
- **Issue:** In Step 1, when passing from $\gamma\,l(\phi)=\alpha_w l(\phi')$ and $l(\phi)\ne0$ to $v_w(l(\phi))=-\tau_w+v_w(l(\phi'))-v_w(\gamma)\ge0$, the proof omitted noting that $\gamma\ne0$ (since $\gamma\notin\fp_w$) forces $l(\phi')\ne0$ (so $v_w(l(\phi'))$ is defined and $\ge\tau_w$). In Step 2, the case $B(\phi,z)=0$ was left tacit.
- **Verbatim `rhq.py` evidence:**
  ```
  [theorem] Formalism.DivisionValues.shift_pairing_formula  (Formalism/QuotientMetricDivisors/HermitianTwistDivisors/TwistedLatticeNaturality.lean:684-719, outside-cone)
     712|   have ht0 : t ≠ 0 := by
     713|     rintro rfl
     714|     exact ht' w.asIdeal.zero_mem
  ...
     728|       have hfψ : f ψ ≠ 0 := by
     729|         intro h
     730|         rw [h, mul_zero] at hft
     731|         exact hfφ ((mul_eq_zero.mp hft.symm).resolve_left htK)
  ```
  ```
  [theorem] Formalism.DivisionValues.divisor_into_dual_lattice  (Formalism/QuotientMetricDivisors/HermitianTwistDivisors/DivIntoDual.lean:49-62, outside-cone)
      51|   by_cases hBx : B x = 0
      52|   · rw [hBx]; exact ⟨0, map_zero _⟩
  ```
- **Fix applied:** Noted `(so $\gamma\ne0$ and $v_w(\gamma)=0$)` and `or $l(\phi')\ne0$ and ...` in Step 1, and `(if $B(\phi,z)=0$ it lies in $\cO$; assume $B(\phi,z)\ne0$)` in Step 2.

### Finding 6 — `res:P3.S1.R19`~(a),(c) (`minor`)
- **Issue:** (i) Line 323 contained two raw non-ASCII characters (`è` in `Algèbre` and `§` in `§9`). (ii) Part `(c)` is stated for "a fundamental domain", while the proof computed only the volume of the fundamental parallelepiped without citing invariance of volume across fundamental domains (`\cref{res:A.3.8}~(b)`).
- **Verbatim `rhq.py` evidence:**
  ```
  [theorem] Formalism.E.covolumeEqSqrtDetGram  (Formalism/FockGram/FockGramProofs/CovolGram.lean:10-33, dom=2)
      20|   have hcov : ZLattice.covolume (Submodule.span ℤ (Set.range b)) = |o.toBasis.det b| := by
      21|     rw [ZLattice.covolume_eq_measure_fundamentalDomain _ volume (ZSpan.isAddFundamentalDomain b volume),
      22|       measureReal_def, ZSpan.measure_fundamentalDomain b volume o.toBasis, hfd, mul_one,
      23|       ENNReal.toReal_ofReal (abs_nonneg _)]
  ```
- **Fix applied:** Replaced `Algèbre` and `§9` with pure ASCII `Alg\`ebre` and `\S9`, and added `, and every fundamental domain has the same volume (\cref{res:A.3.8}~(b), trivial if $\dim\mathcal E=0$)` in `(c)`.

### Other results verified clean (no repairs needed)
- `res:P3.S1.R10d` (`hnStep_of`, `dom=2`): supermodularity of $\gamma$, property (P), closure under finite sums, saturation via `R10a(e)` + (G3), strictness via `R10c(a)` — every inequality, sign, and edge case verified.
- `res:P3.S1.R10e` (`hnSlopes_of`, `dom=7`): key claim via least rank value on $(-\infty,\lambda_i)$, monotonicity, strong induction for (e) with $\eta>0$ interval bound, (c) at $\mumin^\rho(L)$ (and $L=0$), (d) via supermodularity and monotonicity of $\lambda_i$ — verified.
- `res:P3.S1.R10f.L1` (`rank_range_eq_and_degree_le`, `dom=2`), `res:P3.S1.R10f.L2` (`norm_starProjection_le`, `dom=1`, including both $C<0$ and $C\ge0$ branches), `res:P3.S1.R10f` (`slopeIneq_of`, `dom=11`): verified in full.
- `res:P3.S1.R10g` (`hnSum_of`, `hnSum_orth`, `dom=25`): modular law $N+A=A+B_N$, orthogonal covolume product, $\mumax$ and $\mumin$ bounds — verified.
- `res:P3.S1.R10h` (`shiftInvariance_of`, `dom=6`): rank criterion for saturation, slope/step/polygon shifts — verified.
- `res:P3.S1.R10j.L1` (`gram_block_determinant`, `dom=4`), `res:P3.S1.R10j.L2` (`place_decomposition`, `dom=5`), `res:P3.S1.R10j` (`htImage_of`, `sizeIneq_of`, `dom=21`): place splitting, quotient projection, Gram block bound via Hadamard (`res:A.3.6`), root extraction and size bounds (including $s_\varphi=0$ edge case) — verified.
- `res:P3.S1.R10k`~(a) (`lattice_rerealization`, `dom=2`): isometry extension $(\ast)$ holds for any norm-preserving additive bijection via polarisation, works over any number field — verified.
- `res:P3.S1.R10l.L1` and `res:P3.S1.R10l` (`DualPolygon.key_lemma`, `mu_dual`, `dual_polygon_identity`, `dom=33`): independent reduction (Origin R) via trace pairing $\operatorname{Tr}_{\mathbb K/\Q}f(z)=\langle 2\overline{\rho^\vee(f)},\rho(z)\rangle$, trace dual $A^\dagger$, different $\mathfrak D$ with $A^\vee=\mathfrak D A^\dagger$, `R10l.L1`, `R10h` ($c=-\log 2$), `R04(b)`, and double-dual recovery; every sign, factor of $2$, $|d_{\mathbb K}|$ exponent, $D=0$ case, and non-circularity with `R07` verified.
- `res:P3.S1.R10m` (`kappa_invariance`, `dual_lattice_measure`, `dom=36`): all five clauses, signs of $\pm\operatorname{mlog}(\tau)$, invertibility of $X_S$ for positive denominator, and automatic $D'\ge1$ from $\varphi\ne0$ — verified.
- `res:P3.S1.R11`~(a),(c) (`SlopeInequality`, `descent_slope`, `dom=1`): verified.
- `res:P3.S1.R12` (`slopeIneqMean_of`, `grid_lemma_A`, `dom=12`): zero-sum frame twist, `R10f`, `denIdeal` sign and `R04(c)` — verified.
- `res:P3.S1.R13` (`DescentFamily.descent`, `numeric`, `htMap_le_of_points`, `dom=27`): density of $\sigma_v(\mathbb K)$ in $\C$, block-diagonal frame (`R02(d)`), `R11(b),(c)`, and final algebra — verified.
- `res:P3.S1.R15` (`CutNum.slope_good_ge`, `numeric`, `selfAdj_of_pyth`, `dom=25`): self-adjointness from Pythagoras via non-real $\sigma_v(\vartheta)$, `R15.L1`, and numerical inequalities (including $\kappa_+>0$, $Q\ge0$) — verified.
- `res:P3.S1.R19`~(a),(b) (`indexEqNormDet`, `hermDual_of`, `dom=4`): matrix indices in $\beta_l^\#=\sum_{i'}(G^{-1})_{i'l}\beta_{i'}$ and $\beta_{i'}=\sum_l G_{li'}\beta_l^\#$, norm-determinant transitivity, Smith normal form (`res:A.3.4`), and Cayley--Hamilton unit criterion — verified.

## LEANREF POINTER AUDIT

- **Inline `\LeanRef{...}` count checked:** `0` (`P3_S1_b.tex` contains no `\LeanRef{...}` commands).
- **Invalid or misleading `\LeanRef` pointers found/fixed:** `0`.
- **Supplementary `\Lean{...}` block audit:** All `76` unique Lean declaration names across the `22` `\Lean{...}` blocks were checked via `rhq.py sig`; all `76` exist and match their results.

## CHANGED OR ADDED RESULTS

none

## LEDGER REMARKS

none

## REQUESTS TO OTHER FILES

none
