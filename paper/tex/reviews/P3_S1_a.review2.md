# Stage B Proof-Level Second Read: `P3_S1_a.tex`

## SUMMARY

All 16 numbered results in `paper/tex/sections/P3_S1_a.tex` (`res:P3.S1.R01`, `res:P3.S1.R16`, `res:P3.S1.R02`, `res:P3.S1.R03`, `res:P3.S1.R04`, `res:P3.S1.R05`, `res:P3.S1.R06`, `res:P3.S1.R07`, `res:P3.S1.R17`, `res:P3.S1.R08`, `res:P3.S1.R08a`, `res:P3.S1.R09`, `res:P3.S1.R10`, `res:P3.S1.R10a`, `res:P3.S1.R10b`, `res:P3.S1.R10c`) and the unnumbered geometry-of-numbers facts (G1)--(G5) were re-audited at full proof depth against the Lean 4 source (`rhq.py sig`/`src`/`file`/`sql`, `rhx.py deps`).

- **Results reviewed:** 16 of 16. Every statement matches its Lean root(s) with totality conventions properly handled; every proof is mathematically sound at every step (signs, constants, exponents, domain/edge cases including $D=0$, $s=0$, $N=0$, $S=\emptyset$, $M=N$, non-commutative $\mathcal R$, and totally complex vs.\ arbitrary number field hypotheses), and no proof conceals a disguised outline (maximum root `dom` in the archive is 19, for `Formalism.HN.height_gram_determinant`).
- **Findings:** 0 blockers, 0 majors, 9 minors (1 mis-pointed section-intro cross-reference, 7 proof-level clarity/citation/reserved-letter fixes across 7 proofs, and 2 in `P3.S1.R08a`). All 9 minors were repaired in place in `P3_S1_a.tex`.
- **Statements changed or added:** none.
- **Ledger remarks added:** none (existing 0 Ledger remarks preserved).
- **Compilation (`build_section.py --name P3_S1_a_rev2`):** OK, 22 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character"` lines, 0 overfull boxes $>10\text{pt}$ (max $9\text{pt}$), 8 undefined external references (all verified in `label_index.tsv`: `res:P3.S3.R11`, `res:P3.S1.R10l` $\times 3$, `res:A.3.4`, `res:A.3.2` $\times 3$).

## PROOF REVIEW

### Finding 1 — Section introduction (line 6)
- **Unit:** Section 1 introduction (before `res:P3.S1.R01`).
- **Severity:** `minor`.
- **Issue:** The intro cited `in the skeleton inequality (\cref{res:P3.S3.R01})`. In `paper/tex/reviews/label_index.tsv`, `res:P3.S3.R01` is the definition `Skeleton record and constants`, whereas the skeleton inequality theorem is `res:P3.S3.R11` (`Skeleton inequality at each class`, verified in `P3_S3.tex`).
- **Fix applied:** Changed `\cref{res:P3.S3.R01}` to `\cref{res:P3.S3.R11}`.

### Finding 2 — `res:P3.S1.R16`~(f) (Twist)
- **Unit:** `res:P3.S1.R16`.
- **Severity:** `minor`.
- **Issue:** At the end of the proof of (f), the prose stated: `so every quotient slope increases by $\bar c$ and $\mumin^{\rho'}(N)=\mumin^\rho(N)+\bar c$. The normalised slopes increase by $2\bar c$. Applying the last statement to every non-zero $N_1\subseteq N$ in place of $N$: $\mumin^{\rho'}(N_1)\ge\theta+\bar c$ if and only if $\mumin^\rho(N_1)\ge\theta$`. The phrase "Applying the last statement" grammatically referred to the $2\bar c$ shift of the normalised slopes, whereas the canonical step `hnStep` is defined in the realised normalisation and shifts by $\bar c$ (`t` in Lean), as verified in `Formalism.HN.twist_of`:
```lean
[theorem] Formalism.HN.twist_of  (Formalism/HarderNarasimhan/HarderNarasimhanProofs/TwistFinrankEq.lean:29-100, dom=1)
    29| theorem twist_of (h1 : RescaleCovol) (h2 : PlLat) (h3 : ShiftInvariance.{0, 0, 0, 0}) : Twist
   ...
    97|   refine ⟨hslope, hmu, fun hne => ?_, fun θ => hstep θ⟩
    98|   simp only [muDef, muMaxDef, muMinDef, hslope hne, (hmu hne).1, (hmu hne).2]
    99|   refine ⟨by ring, by ring, by ring⟩
```
and `Formalism.HN.Twist` (`StatementPl.lean:142-146`):
```lean
   142|       (L ≠ ⊥ → muMax (Formalism.HermitianLatticesTheory.realize b X') L = muMax (Formalism.HermitianLatticesTheory.realize b X) L + t ∧
   143|         muMin (Formalism.HermitianLatticesTheory.realize b X') L = muMin (Formalism.HermitianLatticesTheory.realize b X) L + t) ∧
   144|       (L ≠ ⊥ → muDef b X' L = muDef b X L + 2 * t ∧ muMaxDef b X' L = muMaxDef b X L + 2 * t ∧
   145|         muMinDef b X' L = muMinDef b X L + 2 * t) ∧
   146|       ∀ θ : ℝ, hnStep (Formalism.HermitianLatticesTheory.realize b X') L (θ + t) = hnStep (Formalism.HermitianLatticesTheory.realize b X) L θ
```
- **Fix applied:** Replaced `Applying the last statement` with `Applying the identity for $\mumin^{\rho'}$`.

### Finding 3 — `res:P3.S1.R03` (Sum of place weights over a prime)
- **Unit:** `res:P3.S1.R03`.
- **Severity:** `minor`.
- **Issue:** In the proof of the inequality $\sum_{w\in F}\ell_w\le\sum_{p\in P}\log p$, the fibre $F_p$ was described as `the set of $w\in F$ above $p$ (empty unless $p$ is prime)`. Since "above $p$" was defined in `res:P3.S1.R01`~(vi) for primes $p$ by $p\in\fp_w$, applying the word "above" to a composite $p\in P$ risks confusion with $p\in\fp_w$. In Lean, `Formalism.MainNotions.J.sum_lwP_le_primes` partitions strictly by `resChar w = p`:
```lean
[theorem] Formalism.MainNotions.J.sum_lwP_le_primes  (Formalism/SharpRestriction/AdmissibleParameterJoins/SumLogPrimeFactorsLe.lean:303-315, dom=2)
   303| theorem sum_lwP_le_primes (D : D7) (S : Finset D.what₂.places.Pl) (P : Finset ℕ)
   304|     (h : ∀ w ∈ S, D.what₂.places.resChar w ∈ P) :
   305|     ∑ w ∈ S, SizeData₂.lwP w ≤ ∑ p ∈ P, Real.log p := by
   306|   classical
   307|   rw [← Finset.sum_fiberwise_of_maps_to h]
   308|   refine Finset.sum_le_sum fun p _ => ?_
   309|   by_cases hp : p.Prime
   310|   · exact sum_lwP_le D p hp _ (fun w hw => (Finset.mem_filter.1 hw).2)
   311|   · have : S.filter (fun w => D.what₂.places.resChar w = p) = ∅ :=
   312|       Finset.filter_eq_empty_iff.2 (fun w _ hw => hp (hw ▸ D.what₂.places.resChar_prime w))
   313|     rw [this, Finset.sum_empty]
   314|     exact Real.log_natCast_nonneg _
```
- **Fix applied:** Reworded to `where $F_p$ is the set of $w\in F$ of residue characteristic $p$ (empty unless $p$ is prime, in which case these are the $w\in F$ above $p$)`.

### Finding 4 — `res:P3.S1.R05` (Index formula for slopes)
- **Unit:** `res:P3.S1.R05`.
- **Severity:** `minor`.
- **Issue:** After defining $Q_w$ for $w\mid\vartheta$, the proof wrote `so the localisation of $Q$ at $w$ is $Q_w$, and it is $0$ if $\vartheta\notin\fp_w$. Localisation is exact, so $Q_w=M_{(w)}/N_{(w)}$.` This wrote $Q_w = M_{(w)}/N_{(w)}$ without distinguishing $w\mid\vartheta$ vs.\ $\vartheta\notin\fp_w$, and silently identified the abstract localisations of $M,N$ with the submodules $M_{(w)},N_{(w)}\subseteq V$ (which holds because $M,N\subseteq V$ are torsion-free). In Lean, `DV.lenLoc` uses the abstract `LocalizedModule` of `↥M ⧸ N.comap M.subtype`:
```lean
[def] Formalism.BasicNotions.DV.lenLoc  (Formalism/LocalRingCardinality/DataDIVDefs.lean:39-44, dom=1)
    39| def lenLoc {K : Type} [Field K] [NumberField K] {V : Type} [AddCommGroup V] [Module (𝓞 K) V]
    40|     (w : HeightOneSpectrum (𝓞 K)) (A B : Submodule (𝓞 K) V) : ℕ∞ :=
    41|   letI : w.asIdeal.IsPrime := w.isPrime
    42|   Module.length (Localization.AtPrime w.asIdeal)
    43|     (LocalizedModule w.asIdeal.primeCompl (↥B ⧸ A.comap B.subtype))
```
and `Formalism.L2.GlobalTheoryTheory.Places.mu_index_sum`:
```lean
[theorem] Formalism.L2.GlobalTheoryTheory.Places.mu_index_sum  (Formalism/LocalToGlobal/GlobalTheory/PlacesP.lean:61-103, dom=11)
    61| theorem mu_index_sum (b : Basis ι K V) (X : InfinitePlace K → Matrix ι ι ℂ) (hX : ∀ v, IsUnit (X v).det)
    62|     {M N : Submodule (𝓞 K) V} (hM : M.FG) (hNM : N ≤ M) (hN0 : N ≠ ⊥) (hrk : rkK N = rkK M) :
    63|     (∀ v, DV.lenLoc v N M ≠ ⊤) ∧ ∀ S : Finset (HeightOneSpectrum (𝓞 K)), (∀ v, v ∉ S → DV.lenLoc v N M = 0) →
    64|       muDef b X N = muDef b X M - (∑ v ∈ S, 2 * lw K v * ((DV.lenLoc v N M).toNat : ℝ)) / (rkK M : ℝ)
```
- **Fix applied:** Replaced `Localisation is exact, so $Q_w=M_{(w)}/N_{(w)}$.` with `Localisation is exact and identifies the localisations of the torsion-free modules $M,N\subseteq V$ with $M_{(w)},N_{(w)}$, so $M_{(w)}/N_{(w)}\cong Q_w$ for $w\mid\vartheta$ and $M_{(w)}/N_{(w)}=0$ otherwise.`

### Finding 5 — `res:P3.S1.R08`~(i) (Shift of a lattice by a divisor)
- **Unit:** `res:P3.S1.R08`.
- **Severity:** `minor`.
- **Issue:** The proof cited `(fact (L1) in the proof of \cref{res:P3.S1.R17})`, citing an unnumbered internal fact inside another proof (W3 violation). The step needed—$N'\subseteq(\alpha N)_{(w)} \implies N'_{(w)}\subseteq(\alpha N)_{(w)}$—is immediate from multiplicativity of $\cO\setminus\fp_w$. Lean root verified:
```lean
[theorem] Formalism.DivisionValues.shift_existence  (Formalism/QuotientMetricDivisors/HermitianTwistDivisors/TwistedLatticeNaturality.lean:649-663, outside-cone)
   649| theorem shift_existence : ShiftEx := by
   650|   intro K _ _ _ d N hN σ hσ
   651|   have hI := shift_shiftIdeal_ne_zero σ
   652|   have hsh : IsShift N (Formalism.HermitianLatticesTheory.idealSmul (shiftIdeal σ : Submodule (𝓞 K) K) N) σ := by
   653|     intro w
   654|     obtain ⟨a, ha, hv⟩ := shift_exists_val w (-σ w)
   655|     exact ⟨a, ha, hv, localizationAt_fractionalIdeal_smul_eq_smul _ hI w N ha (by rw [hv, shift_count_shiftIdeal σ hσ])⟩
```
- **Fix applied:** Replaced `(fact (L1) in the proof of \cref{res:P3.S1.R17})` with `(since $\cO\setminus\fp_w$ is multiplicative)`.

### Finding 6 — `res:P3.S1.R08a`~(a) (Local invariants of a glued lattice)
- **Unit:** `res:P3.S1.R08a`.
- **Severity:** `minor`.
- **Issue:** The proof of (a) used the globally reserved letter `u` (`macros.tex`, line 5) as a dummy finite place index in `\alpha\cO=\prod_u\fp_u^{v_u(\alpha)}`. Lean root verified:
```lean
[theorem] Formalism.DivisionValues.valuation_basic_properties  (Formalism/QuotientMetricDivisors/HermitianTwistDivisors/ValBasic.lean:148-152, dom=2)
   148| theorem valuation_basic_properties : ValBasic := by
   149|   intro K _ _ _ w
   150|   exact ⟨fun a b ha hb => vw_mul w a b ha hb, vw_star w, lw_conjPl w, conjPl_conjPl w,
   151|     vw_one w, vw_inv w, vw_int_nonneg w⟩
```
- **Fix applied:** Replaced dummy index $u$ by $w_1$ (`\prod_{w_1}\fp_{w_1}^{v_{w_1}(\alpha)}` and `\prod_{w_1}\fp_{\bar w_1}^{v_{w_1}(\alpha)}`).

### Finding 7 — `res:P3.S1.R08a`~(d) (Local invariants of a glued lattice)
- **Unit:** `res:P3.S1.R08a`.
- **Severity:** `minor`.
- **Issue:** In the finite-places part of (d), the matrix $\gamma\in\GL_D(\mathbb K)$ may have entries outside $\cO_{(w)}$, yet the proof applied the elementary divisor theorem over $\cO_{(w)}$ directly to $\gamma$ without mentioning clearing denominators by a power of a uniformiser $\pi$ (nor stating $c_1,\dots,c_D\in\Z$ or citing `res:A.3.4`~(a)). In Lean, `Formalism.DivisionValues.index_change_formula` establishes `IdxChange` for arbitrary invertible $\gamma\in M_D(\mathbb K)$:
```lean
[theorem] Formalism.DivisionValues.index_change_formula  (Formalism/QuotientMetricDivisors/HermitianTwistDivisors/IdxChange.lean:681-695, dom=5)
   681| theorem index_change_formula : IdxChange := by
   682|   intro K _ _ _ d L _ e he w γ hloc
   683|   obtain ⟨he', hl⟩ := hloc
   684|   have hdet : γ.det ≠ 0 := idxChange_det_ne_zero (e := e) (γ := γ) he'
   ...
   694|   exact ⟨idxChange_at w L e he γ hdet h1, idxChange_at (conjPl w) L e he γ hdet h2⟩
```
- **Fix applied:** Rewrote the sentence to: `Clearing denominators by a power of a uniformiser $\pi$ of $\cO_{(w)}$ and applying the elementary divisor theorem over the discrete valuation ring $\cO_{(w)}$ (\cref{res:A.3.4}~(a)), we write $\gamma=U\operatorname{diag}(\pi^{c_1},\dots,\pi^{c_D})U'$ with $U,U'\in\GL_D(\cO_{(w)})$ and $c_1,\dots,c_D\in\Z$;`.

### Finding 8 — `res:P3.S1.R10a`~(e) (Sublattices, saturation and finiteness of sums)
- **Unit:** `res:P3.S1.R10a`.
- **Severity:** `minor`.
- **Issue:** The proof of (e) used the globally reserved letter `r` (`macros.tex`, line 5) for a ring scalar `r\in\mathcal R`. Lean root verified:
```lean
[theorem] Formalism.HN.real_saturation_property  (Formalism/HarderNarasimhan/HarderNarasimhanProofs/ExistsSmulMemOfFinrankEq.lean:29-89, dom=1)
    29| theorem real_saturation_property : SatR
   ...
    65|     have h1 : a • (c • x) ∈ N := by
    66|       rw [smul_comm]
    67|       exact N.smul_mem c haxN
```
- **Fix applied:** Replaced $r\in\mathcal R$ by $\alpha\in\mathcal R$.

### Finding 9 — `res:P3.S1.R10c`~(a) (Characterisation of the extreme slopes)
- **Unit:** `res:P3.S1.R10c`.
- **Severity:** `minor`.
- **Issue:** The proof cited `(proof of \cref{res:P3.S1.R10a})` to justify that $N\mapsto\rho(N)$ is injective on submodules of $L$ (W3 violation: cite definitions/statements, not proofs). Injectivity follows immediately from `Set.InjOn ρ (L : Set V)` in the definition of a $\rho$-lattice (`res:P3.S1.R10`~(ii)), exactly as in `Formalism.HN.ratioMax_of`:
```lean
[theorem] Formalism.HN.ratioMax_of  (Formalism/HarderNarasimhan/HarderNarasimhanProofs/RatioMax.lean:25-114, dom=10)
    25| theorem ratioMax_of (h1 : SatR.{u, v, w}) (h2 : SatBasic.{u, v, w}) : RatioMax.{u, v, w} := by
   ...
    77|     · intro A hA B hB hAB
    78|       have hA' := ((hmemT A).1 hA).1.1
    79|       have hB' := ((hmemT B).1 hB).1.1
    80|       exact le_antisymm
    81|         (le_of_imageLattice_le ρ L A B hinj hA' hB' hAB.le)
    82|         (le_of_imageLattice_le ρ L B A hinj hB' hA' hAB.ge)
```
- **Fix applied:** Replaced `(proof of \cref{res:P3.S1.R10a})` with `(as $\rho$ is injective on $L$)`.

### Verification of remaining units (no findings)
- **`res:P3.S1.R01`**, **(G1)--(G5)**: All definitions and geometry-of-numbers facts checked against Lean (`HLat`, `HN.*`, `HermitianLatticesTheory.*`, `F.*`, `SizeData₂.sz`) and verified mathematically (including $s=0$ edge cases, $c_\Lambda\in(0,1]$, Loewner monotonicity).
- **`res:P3.S1.R02`**: All four clauses (a)--(d) checked against `bridge_hn_mu_holds`, `log_covolume_slope_mu`, `slope_le_max_slope`, `power_slope_mu`; direct inductive proof of (d) via (G3), (G5) verified line by line.
- **`res:P3.S1.R04`**: All three clauses (a)--(c) checked against `mu_smul_ideal`, `mu_frac`, `twist_index`, `muMaxDef_fractional_le`, `Places.muMax_le`; Steinitz index and denominator-clearing verified.
- **`res:P3.S1.R06`**: Clauses (a)--(b) checked against `muMaxDef_mono`, `le_prod_smul`, `exists_prod_notMem`, `Lnk.mem_of_locally` (including $S=\emptyset$ and $\kappa_w=0$).
- **`res:P3.S1.R07`**: Checked against `bridge_dual_mu_holds` and `DualPl`. Proof reduces (D$_L$) to `res:P3.S1.R10l` in `P3_S1_b.tex`, whose proof (`res:P3.S1.R10l`, `res:P3.S1.R10l.L1`) was inspected and confirmed strictly non-circular (never cites `res:P3.S1.R07`).
- **`res:P3.S1.R17`**: Clauses (a)--(c) checked against `shift_eq_of_locP`, `lattice_gluing`, `glueLat_spec`, `glue_spec`, `RR_spec` (both); (L1)--(L3), $D=0$, $F=\emptyset$ verified.
- **`res:P3.S1.R09`**: Clauses (i)--(ii) and floor corollary checked against `shift_index_formula`, `shift_slope_mu`, `mu_log_conductor`, `DivClausesR`; verified that (i) holds for arbitrary $\cO$-submodules $N'$ (not assumed lattices) and both $c\ge 0$, $c<0$ cases work.
- **`res:P3.S1.R10`**, **`res:P3.S1.R10b`**: Verified against `Statement.lean`, `DegSupermodZ.lean`, `degree_supermodular`, `degSupermod_of`, `degree_supermodular_integral`, and `res:A.3.2` in `P15_S3.tex` (2-line reduction from $\mathcal R$-submodules to the classical $\Z$-lattice case of `res:A.3.2` is non-circular and exact).

## LEANREF POINTER AUDIT

- **`\LeanRef{...}` pointers checked:** `0` (`paper/tex/sections/P3_S1_a.tex` contains no `\LeanRef{...}` macros; every proof step is written out explicitly or cites an earlier result / Appendix A entry / classical textbook reference).
- **Invalid or misleading `\LeanRef{...}` pointers found / fixed:** `0` / `0`.
- **Supplementary check of `\Lean{...}` lines:** All 220 entries (206 unique project declarations) across the 16 `\Lean{...}` lines were batch-checked via `rhq.py sig`; all 206 project declarations exist in the Lean archive, and the 1 Mathlib input (`Ideal.sum_ramification_inertia_eq_finrank`) was verified directly inside `Formalism.MainNotions.J.sum_e_f` (`SumLogPrimeFactorsLe.lean:207`).

## CHANGED OR ADDED RESULTS

none

## LEDGER REMARKS

none

## REQUESTS TO OTHER FILES

1. **Ordering of `res:P3.S1.R07` (`blueprint/results_part3.jsonl` and `P3_S1_b.tex`, carried over from earlier audit):** `res:P3.S1.R07` cites `res:P3.S1.R10l` (which lives in `P3_S1_b.tex`, matching the real Lean edge `bridge_dual_mu_holds -> dualPl`). Move `P3.S1.R07` after `P3.S1.R10l` in the final section order so all citations run strictly backward.
2. **Notation edge case for `ht(N, S)` (`P3_S1_b.tex`, `res:P3.S1.R10j`~(a)):** `res:P3.S1.R01`~(iii) writes `for $S$ saturated in $N$ with $\rk S<\rk N$, $\operatorname{ht}(N,S)=\dots$, $\operatorname{size}(N,S)=\dots$`, whereas `res:P3.S1.R10j`~(a) in `P3_S1_b.tex` applies $\operatorname{ht}(A,S)$ to $S=A\cap\ker\varphi$ which equals $A$ when $\varphi(A)=0$. Either note in `P3_S1_b.tex` that $\operatorname{ht}(A,A)=1$ when $\varphi(A)=0$ (or widen the $\operatorname{ht}(N,S)$ definition in `R01` to all saturated $S\subseteq N$ at the final editorial pass).
3. **Unnumbered (G1)--(G5) and `Origin` marks of `R10a`/`R10c` (editorial, carried over from `P3_S1_a.review.md`):** Consider numbering the `(G1)--(G5)` geometry-of-numbers block (or moving it into Appendix A.3), and decide whether to switch `R10a`/`R10c` from `\Origin{C}` to `\Origin{F}` / `\Origin{R}` since full proofs for general $\mathcal R$-submodules are given.
