# Separate Referee Report of Stage D Edits in `P15_S1` (Appendix A.1)

- **Blind Lean notes:** `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_stageD_P15_S1/blind_lean_notes.md` (generated via `rhq.py` strictly prior to reading `stageD_P15_S1.md`, `P15_S1.tex`, or `P15_S1.evidence.md`).
- **Structural & guard check (`build/scratch_stageD_P15_S1/P15_S1.tex.orig` vs `sections/P15_S1.tex`):**
  - `res:A.1.1` through `res:A.1.7` (lines 1--187, 44,737 bytes): **byte-for-byte identical** (`0` bytes changed).
  - Existing entry numbering and order (`res:A.1.1`--`res:A.1.5`, `rem:A15-compare`, `res:A.1.6`--`res:A.1.17`): **unchanged**, `0` moved entries, `0` lost labels/`\Origin`/`\Lean` lines, `0` entries inserted in the middle.
  - Diff confined exclusively to `res:A.1.11` (parts `(e)`, `(f)`, proofs of `(d)`, `(e)`, `(f)`) and the Part~VIII Section~5 pointer on line~189.
  - Non-ASCII check: `0` non-ASCII characters in lines 188--350 (only pre-existing `é` in untouched line~49 of `res:A.1.2`).
- **Scope audited:** `1` modified entry (`res:A.1.11`).
- **Pre-repair verdict summary:** `1` `EXACT`, `0` `DEVIATION`, `0` `WRONG`, `0` `NOT CHECKED`; `0` blockers, `0` majors, `0` minors; `0` statements corrected (`P15_S1.tex` left unchanged).
- **Compilation (`P15_S1_stDref`):** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P15_S1.tex" --name P15_S1_stDref` -> `OK`, `19` pages, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines in `main.log`, `0` overfull boxes `> 10pt` (max `4pt`), `16` expected cross-section undefined references (all in untouched lines 1--125, pointing to Parts 0, I, X).

---

## STATEMENT AUDIT

### 1. `res:A.1.11` (theorem, line 238) — Verdict: `EXACT`

**Title / label / origin / `\Lean`:** `[Several variables: zero sets, the rank theorem, Sard's theorem, change of variables]`, `\label{res:A.1.11}`, `\Origin{C}`. Title matches `label_index.tsv`; `\Origin{C}` and all five Lean roots in `\Lean{...}` are preserved intact.

#### Mathematical verification (all parts `(a)`--`(f)` and preamble)

- **Preamble (line 239):** Fixes integers $N, N', M \ge 1$ and defines a subset of $\R^M$ or $\C^N = \R^{2N}$ to be *null* if it has Lebesgue measure zero. Excludes the degenerate $0$-dimensional counting-measure case cleanly.
- **Part `(a)` (Zero sets, line 241):** Open connected $O \subseteq \C^N$, $\Xi \colon O \to \C$ holomorphic and $\not\equiv 0$ on $O$ $\implies$ $\{z \in O : \Xi(z) = 0\}$ is null. Rigorous and true (reduction to $\re\Xi$ or $\im\Xi$ real-analytic and $\not\equiv 0$; verified primary citation B.~S.~Mityagin, *Math. Notes* 107 (2020), no.~3, 529--530). Matches citing site `P9_S1_c.tex:258` and Lean `ram_pull_null` (via `ReciprocityTheory.AnForm.volume_eq_zero_of_locally_in_analytic_zero_set`).
- **Part `(b)` (Countable fibres; the rank theorem, line 242):** Open non-empty $V \subseteq \C^N$, holomorphic $\Phi \colon V \to \C^{N'}$ with $\{z \in V : \Phi(z) = w\}$ countable for every $w \in \C^{N'}$ $\implies$ $\exists z \in V$ with $d\Phi(z)\colon \C^N \to \C^{N'}$ injective; in particular, if $N'=N$ and $\det d\Phi \equiv 0$ on $V$, some fibre is uncountable, hence infinite. Non-emptiness of $V$ is present; vacuous when $N' < N$. Matches `GlobalTheory.CountableFibres.exists_injective_fderiv` (for $E = \C^N$, $F = \C^{N'}$; complex $C^1$ on open $V$ is equivalent to holomorphic) and `exists_infinite_fibre` (used in `not_flat_pull`), as well as citing sites `P9_S1_c.tex:258` and `P9_S6_d.tex:77`.
- **Part `(c)` (Images of null sets; Sard's theorem, line 243):** Open $U \subseteq \R^M$, $C^1$ map $\Phi \colon U \to \R^M$ $\implies$ $\Phi(Z)$ is null for every null $Z \subseteq U$, and $\Phi(\{y \in U : \det D\Phi(y) = 0\})$ is null. Equal dimensions $M \to M$ requires only $C^1$ (verified primary citations: A.~Sard, *Bull. Amer. Math. Soc.* 48 (1942), 883--890; J.~Milnor, *Topology from the Differentiable Viewpoint*, 1965, §3). Matches `pullbackBadImage_holds.proof` and citing sites `P9_S1_c.tex:258,264`.
- **Part `(d)` (Change of variables for maps with finite fibres, lines 244--247):** $U, \Phi$ as in `(c)`, $Z \subseteq U$ null with $\det D\Phi(y) \ne 0$ on $U \setminus Z$ and $\Phi^{-1}(w) \setminus Z$ finite for all $w \in \R^M$; $G \colon U \to [0,\infty]$ measurable, or $G \colon U \to \C$ measurable with $G\,\abs{\det D\Phi}$ integrable on $U$. Countable cover of the open set $\{\det D\Phi \ne 0\} \supseteq U \setminus Z$ by $C^1$-diffeomorphism opens via `(f)`, Borel partition $E_k$, and preservation of Lebesgue measurability and null sets by $C^1$-diffeomorphisms (using `(c)`) yield pointwise-finite-sum Lebesgue measurability of $w \mapsto \sum_{y \in \Phi^{-1}(w)\setminus Z} G(y)$, integrability in the complex case via $\abs{G}$, and the exact equality $\int_U G(y)\abs{\det D\Phi(y)}\,dy = \int_{\R^M} \sum_{y \in \Phi^{-1}(w)\setminus Z} G(y)\,dw$. Matches `pushForward_null` and citing sites `P8_S5_b.tex:317` (with $Z = \emptyset$) and `P9_S1_c.tex:322`.
- **Part `(e)` (Holomorphic maps as real maps, line 248 — tightened by Stage D):** Stage D replaced *"As a map between open subsets of $\R^{2N}$"* with *"As a map $U \to \R^{2N}$"*, fixing the technical inaccuracy that a holomorphic map need not be open, and made similarity to an upper triangular matrix $P'$ explicit in the proof (line 262; multiplicativity gives invariance under similarity $S^{-1} P S$ even for singular $P$, and the real matrix of $P'$ in the basis $(e_1,ie_1,\dots,e_N,ie_N)$ is block upper triangular with $2 \times 2$ diagonal blocks of determinant $\abs{P'_{ii}}^2$). Matches `det_restrictScalars_eq_zero` and citing sites `P9_S1_c.tex:258,264,322`.
- **Part `(f)` (Inverse function theorem, line 249 — appended by Stage D):**
  - Real $C^1$ case: $U \subseteq \R^M$ open, $\Phi \colon U \to \R^M$ $C^1$, $y_0 \in U$, $\det D\Phi(y_0) \ne 0$ $\implies$ open neighbourhoods $V \subseteq U$ of $y_0$ and $V' \subseteq \R^M$ of $\Phi(y_0)$ with $\Phi \colon V \to V'$ bijective, $\Phi^{-1} \colon V' \to V$ $C^1$, and $D(\Phi^{-1})(\Phi(y)) = D\Phi(y)^{-1}$ for all $y \in V$ (invertibility of $D\Phi(y)$ throughout $V$ is automatic from $\Phi^{-1}\circ\Phi=\mathrm{id}_V$ and Rudin's theorem). Verified primary citation: W.~Rudin, *Principles of Mathematical Analysis*, 3rd ed., McGraw-Hill, 1976, Chapter~9, Theorem~9.24.
  - Holomorphic case: $U \subseteq \C^N$ open, $\Phi \colon U \to \C^N$ holomorphic, $z_0 \in U$, $\det d\Phi(z_0) \ne 0$ $\implies$ open neighbourhoods $V \subseteq U$ of $z_0$ and $V' \subseteq \C^N$ of $\Phi(z_0)$ with $\Phi \colon V \to V'$ bijective and $\Phi^{-1} \colon V' \to V$ holomorphic. Proof (line 264) via `(e)` ($\abs{\det d\Phi(z_0)}^2 \ne 0$), the real case, and $\C$-linearity of $D(\Phi^{-1})(\Phi(z)) = D\Phi(z)^{-1}$ at every point of $V'$ is complete, non-circular (`(e) -> (f) -> (d)`, `(c) -> (d)`), and fully rigorous.
  - Supplies the previously missing inverse function theorem cited at `P8_S5_b.tex:295` (`res:P8.S5.R24.L12`) and used in `P9_S1_c.tex:268` (`res:P9.S1.R23.L5` (d)), and line~189 now accurately records all three citing Parts/Sections (Part~VIII Section~5, Part~IX Sections~1 and~6).

#### Verbatim `rhq.py` Evidence

```lean
[theorem] GlobalTheory.CountableFibres.exists_injective_fderiv  (Development/AbelianVarietyTheory/Proofs/ModuliProofs/MvPolynomialEqZeroOfEventually.lean:14-165, dom=1)
    14| theorem _root_.GlobalTheory.CountableFibres.exists_injective_fderiv {E F : Type} [NormedAddCommGroup E] [NormedSpace ℂ E]
    15|     [NormedAddCommGroup F] [NormedSpace ℂ F] [FiniteDimensional ℂ E] [FiniteDimensional ℂ F]
    16|     {U : Set E} (hU : IsOpen U) (hne : U.Nonempty) {f : E → F}
    17|     (hf : ∀ z ∈ U, ContDiffAt ℂ 1 f z) (hc : ∀ z ∈ U, {z' ∈ U | f z' = f z}.Countable) :
    18|     ∃ z ∈ U, Function.Injective (fderiv ℂ f z)
        (declaration spans 151 lines)

[theorem] GroundTheory.Heights₂.Heights.Inter.pullbackPushforward_holds.ram_pull_null  (GroundTheory/HeightsAndTheta/Heights/Intersections/ProjectionPullbackZeroSetNull.lean:175-217, dom=2)
   175| theorem ram_pull_null (hGen : BlockGenFinite.Statement) (hv : IsBlockMap κ v)
   176|     (hP' : IsArithVar P' (n + 1)) (hP : IsArithVar (imageZ v P') (n + 1))
   177|     (Ψ : (((k : K) → ι k) → ℂ) →ₗ[ℂ] (Fin (n + 1) → ℂ)) (hΨ : IsGoodProj (imageZ v P') Ψ)
   178|     (j : Fin R.A.n) :
   179|     volume ((R.A.chart j).target ∩ (R.A.chart j).symm ⁻¹' {x | Ψ (segre (pullPt R v x)) 0 ≠ 0 ∧
   180|       ∃ k, x ∈ (R.A.chart k).source ∧
   181|         LinearMap.det (fderiv ℂ (pullQ R v Ψ ∘ (R.A.chart k).symm) (R.A.chart k x) :
   182|           (Fin n → ℂ) →ₗ[ℂ] (Fin n → ℂ)) = 0}) = 0
        (declaration spans 42 lines)

[theorem] GroundTheory.Heights₂.Heights.Inter.pullbackPushforward_holds.not_flat_pull  (GroundTheory/HeightsAndTheta/Heights/Intersections/ProjectionPullbackZeroSetNull.lean:24-78, dom=4)
    24| theorem not_flat_pull (hGen : BlockGenFinite.Statement) (hv : IsBlockMap κ v)
    25|     (hP' : IsArithVar P' (n + 1)) (hP : IsArithVar (imageZ v P') (n + 1))
    26|     (Φ : (((k : K) → ι k) → ℂ) →ₗ[ℂ] (Fin (n + 1) → ℂ)) (hΦ : IsGoodProj (imageZ v P') Φ)
    27|     (j : Fin R.A.n) {O : Set (Fin n → ℂ)} (hO : IsOpen O) (hOt : O ⊆ (R.A.chart j).target)
    28|     (hne : O.Nonempty) (h0 : ∀ u ∈ O, Φ (segre (pullPt R v ((R.A.chart j).symm u))) 0 ≠ 0)
    29|     (han : AnalyticOnNhd ℂ (pullQ R v Φ ∘ (R.A.chart j).symm) O)
    30|     (hdet : ∀ u ∈ O, LinearMap.det (fderiv ℂ (pullQ R v Φ ∘ (R.A.chart j).symm) u :
    31|       (Fin n → ℂ) →ₗ[ℂ] (Fin n → ℂ)) = 0) : False
        (declaration spans 54 lines)

[def] GroundTheory.Heights₂.Heights.Inter.pullbackBadImage_holds.Statement  (GroundTheory/HeightsAndTheta/Heights/Intersections/ImportsFurtherMore.lean:11-19, dom=1)
    11| def pullbackBadImage_holds.Statement : Prop :=
    12|   ∀ (K : Type) [Fintype K] (ι : K → Type) [∀ k, Fintype (ι k)]
    13|     (K' : Type) [Fintype K'] (ι' : K' → Type) [∀ k, Fintype (ι' k)]
    14|     (κ : K → K') (v : (Σ k, ι k) → (Σ k', ι' k')) (P' J' : Ideal (MRing ι')) (n : ℕ)
    15|     (R : AnLogRes P' J' n) (Ψ : (((k : K) → ι k) → ℂ) →ₗ[ℂ] (Fin (n + 1) → ℂ)),
    16|     IsBlockMap κ v → IsArithVar P' (n + 1) → IsArithVar (imageZ v P') (n + 1) →
    17|     IsGoodProj (imageZ v P') Ψ →
    18|     volume (pullQ R v Ψ '' (pullBad R v Ψ ∩ {x | Ψ (segre (pullPt R v x)) 0 ≠ 0})) = 0

[theorem] GroundTheory.Heights₂.Heights.Inter.pullbackBadImage_holds.proof  (GroundTheory/HeightsAndTheta/Heights/Intersections/DetRestrictScalarsEqZero.lean:75-121, dom=4)
    75| theorem pullbackBadImage_holds.proof : pullbackBadImage_holds.Statement
        (declaration spans 46 lines)

[theorem] ReciprocityTheory.ChartRestriction.G.Geo.pushForward_null  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/InterBridgeA.lean:29-39, dom=2)
    29| theorem pushForward_null [CompactSpace X] [T2Space X] (A : FinHolAtlas e X)
    30|     (Φ : Fin e → LocPot X) (hΦ : ∀ i, IsPotential A (Φ i)) (q : X → Fin e → ℂ) (S : Set X)
    31|     (hS : ∀ j, volume ((A.chart j).target ∩ (A.chart j).symm ⁻¹' S) = 0)
    32|     (hq : ∀ x ∉ S, ∀ j, x ∈ (A.chart j).source →
    33|       AnalyticAt ℂ (q ∘ (A.chart j).symm) (A.chart j x) ∧
    34|         LinearMap.det (fderiv ℂ (q ∘ (A.chart j).symm) (A.chart j x) :
    35|           (Fin e → ℂ) →ₗ[ℂ] (Fin e → ℂ)) ≠ 0)
    36|     (hfin : ∀ y, (q ⁻¹' {y} \ S).Finite) (g : X → ℝ) (hg : MIntegrable A Φ g) :
    37|     mInt A Φ g = ∫ y, ∑ᶠ x ∈ q ⁻¹' {y} \ S, g x * pushDens A Φ q x
        (declaration spans 10 lines)

[theorem] ReciprocityTheory.ChartRestriction.G.Geo.exists_infinite_fibre  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/InterBridgeK.lean:31-208, dom=2)
    31| theorem exists_infinite_fibre {W : Set (Fin e → ℂ)} (hW : IsOpen W) (hne : W.Nonempty)
    32|     {Q : (Fin e → ℂ) → (Fin e → ℂ)} (hQ : AnalyticOnNhd ℂ Q W)
    33|     (hdet : ∀ u ∈ W, LinearMap.det (fderiv ℂ Q u : (Fin e → ℂ) →ₗ[ℂ] (Fin e → ℂ)) = 0) :
    34|     ∃ y, (W ∩ Q ⁻¹' {y}).Infinite
        (declaration spans 177 lines)

[theorem] ReciprocityTheory.AnForm.volume_eq_zero_of_locally_in_analytic_zero_set  (ReciprocityTheory/AnalyticForms/AnalyticCharts/NullZero.lean:139-150, dom=1)
   139| theorem volume_eq_zero_of_locally_in_analytic_zero_set {D : ℕ} (S : Set (Fin D → ℂ))
   140|     (h : ∀ z ∈ S, ∃ W : Set (Fin D → ℂ), IsOpen W ∧ z ∈ W ∧ IsPreconnected W ∧
   141|       ∃ f : (Fin D → ℂ) → ℂ, AnalyticOnNhd ℂ f W ∧ (∃ w ∈ W, f w ≠ 0) ∧
   142|         ∀ w ∈ S ∩ W, f w = 0) :
   143|     volume S = 0 := by
```

No repairs needed in `P15_S1.tex`.

---

## CHANGED OR ADDED RESULTS

- **Changed or added by this referee:** none (`res:A.1.11` verified `EXACT`; `P15_S1.tex` left unchanged).
- **Total Stage D changed or added results (Stage D + referee):**
  - `res:A.1.11`
