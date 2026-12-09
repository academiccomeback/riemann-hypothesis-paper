# Separate Referee Report of Stage D Edits in `P15_S6` (Appendix A.6)

- **Blind Lean notes:** `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_stageD_P15_S6/blind_lean_notes.md` (generated via `rhq.py sig`/`src` across all Lean roots and target `Prop` definitions of all 8 audited entries strictly prior to reading `stageD_P15_S6.md`, the printed statements in `P15_S6.tex`, or `P15_S6.evidence.md`).
- **Structural & guard check (`build/P15_S6_cit/body0.tex` vs `build/P15_S6_stD/body0.tex` vs `sections/P15_S6.tex`, and `reviews/label_index.tsv`):**
  - All untouched entries (`res:A.6.1`, `res:A.6.3`--`res:A.6.6`, `rem:A65-ledger`, `res:A.6.9`--`res:A.6.12`, `res:A.6.14`--`res:A.6.17`, `res:A.6.21`--`res:A.6.26`) and the section opening paragraphs: **byte-for-byte identical** to `build/P15_S6_cit/body0.tex`.
  - All `27` pre-existing labels (`res:A.6.1`--`res:A.6.26`, `rem:A65-ledger`), environment kinds, titles, `\Origin` tags, and `\Lean` lines: **exact match** to `reviews/label_index.tsv` and `build/P15_S6_cit/body0.tex`; `0` moved entries, `0` lost labels/`\Origin`/`\Lean` lines.
  - New entry `res:A.6.27` (`\Origin{C}`): verified free in `reviews/label_index.tsv` and appended strictly at the end of `P15_S6.tex` (lines 450--467).
  - Stage D diff confined exclusively to `res:A.6.2` (line 48), `res:A.6.7` (lines 148, 155), `res:A.6.8` (lines 172--174), `res:A.6.13` (lines 248--249, 253, 258), `res:A.6.18` (lines 323, 325), `res:A.6.19` (line 339), `res:A.6.20` (line 356), and new `res:A.6.27` (lines 450--467).
  - Referee diff confined exclusively to `res:A.6.2` (lines 48, 54, 58) and `res:A.6.7` (line 148).
  - Non-ASCII check on `P15_S6.tex`: `0` non-ASCII characters across the entire file. All `117` distinct Lean declaration names in `\Lean{...}` and `\LeanRef{...}` verified present via `rhq.py sig`. All `38` distinct cross-reference targets verified in `reviews/label_index.tsv` or local labels (`0` missing).
- **Scope audited:** `8` modified or added entries (`res:A.6.2`, `res:A.6.7`, `res:A.6.8`, `res:A.6.13`, `res:A.6.18`, `res:A.6.19`, `res:A.6.20`, `res:A.6.27`).
- **Pre-repair verdict summary:** `6` `EXACT` (`res:A.6.8`, `res:A.6.13`, `res:A.6.18`, `res:A.6.19`, `res:A.6.20`, `res:A.6.27`), `2` `DEVIATION` (`res:A.6.2`, `res:A.6.7` — both repaired cleanly in place), `0` `WRONG`, `0` `NOT CHECKED`; `2` statements corrected.
- **Compilation (`P15_S6_stDref`):** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P15_S6.tex" --name P15_S6_stDref` -> `OK`, `30` pages, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character:"` lines in `main.log`, `0` undefined `A.6` references (`38` expected external undefined references, all verified in `reviews/label_index.tsv`), `0` new overfull boxes `> 10pt` (`1` pre-existing `25.67pt` overfull box at untouched line 84 of `res:A.6.3`).

---

## STATEMENT AUDIT

### 1. `res:A.6.2` (theorem, line 46) — Verdict: `DEVIATION` (repaired in place)

**Metadata:** `[Harish-Chandra finiteness and modules, Casselman--Wallach, Dixmier--Malliavin]`, `\label{res:A.6.2}`, `\Origin{C}`, all 13 `\Lean` roots intact.

#### Mathematical & Lean verification
- **Stage D edit:** Added parenthetical `(and in $\mathcal H^\infty$ for its Fr\'echet topology, \cref{res:A.6.25}(b))` in part~(a). This addition is mathematically sound and matches `\cref{res:A.6.25}`(b).
- **Defects found in the writer's text BEFORE referee repairs:**
  1. **Missing hypothesis in (d) (genuine defect):** The second sentence of (d) asserted that for an irreducible cuspidal submodule $\mathcal V$ on $\GL_N(F)\backslash\GL_N(\A_F)$, open $U\le\GL_N(\A_{F,f})$, and "representation $\xi$ of $\mathrm{O}(N)^{[F:\Q]}$", the $U$-invariant vectors transforming under $\xi$ span a finite-dimensional space. Omitting **finite-dimensional** on $\xi$ makes the statement false for $N\ge 2$ (e.g., $\xi$ the regular representation of $\mathrm{O}(N)^{[F:\Q]}$). In Lean (`UpperTheory.V.Published.AdmissibleReal`), `∀ (d : ℕ) (ξ : TR.Kinf F a →* Matrix (Fin d) (Fin d) ℂ)` explicitly requires finite-dimensionality (which suffices even without continuity of $\xi$, since $\xi$ has at most $d$ composition factors).
  2. **Unstated Fr\'echet and continuity hypotheses in (b):** Part~(b) wrote "a complete Hausdorff locally convex $\U(J_\epsilon)$-representation $(\mathcal E,(p_i)_{i\in\N},\pi,d\pi)$" without explicitly stating that the topology of $\mathcal E$ is defined by the countable family $(p_i)_{i\in\N}$ (Fr\'echet space), that $\pi$ is strongly continuous by continuous linear operators, that $d\pi(X)$ is continuous linear, and that $M_i\in\N$. All of these are required for closed image and reverse Sobolev domination (and are present in Lean `GlobalTheory.SmoothGlob.IsSmoothModRep`).
  3. **Precision in (a) and (d):** In (a), "an admissible representation of $\U(J_\epsilon)$" omitted "continuous Hilbert (or Banach)" (cf. Lean `GlobalTheory.RealInd.IsAdmRep`). In (d), clarified "(of moderate growth)" for smooth automorphic forms on $\U(V)(F)\backslash\U(V)(\A_F)$ and identified $Z_\tau(l)$ ($l\ge 0$) as the degree-$(l+1)$ power-sum traces of `\cref{res:A.6.7}`(a) (matching `Formalism.L2.Theta.gelf`).
- **Soundness verified for remaining clauses:** Part~(c) Dixmier--Malliavin factorisation including $\operatorname{supp}(h_i)\subseteq\operatorname{supp}(\phi)$ holds because $h_i$ are obtained from $\phi$ by local differential/convergent derivative operators; Sobolev $\ell^1$-sum and $(1+\norm g_{\HS}^2)^{M_i}$ match `sobNorm` and `Formalism.REAL.hs`. All four points above were repaired cleanly in place on lines 48, 54, and 58.

#### Verbatim `rhq.py` Evidence (selected roots; full 13-root dump in `blind_lean_notes.md`)
```lean
[def] UpperTheory.V.Published.AdmissibleReal  (Development/AutomorphicArithmetic/AutomorphicVarieties/PublishedTheorems/GelfandKazhdanReal.lean:107-113, dom=1)
   107| def AdmissibleReal : Prop :=
   108|   ∀ (F : Type) [Field F] [NumberField F] [IsTotallyReal F] (a : ℕ) (π : TR.CuspSub F a)
   109|     (U : Subgroup (GL (Fin a) (Af F))), IsOpen (U : Set (GL (Fin a) (Af F))) →
   110|     ∀ (d : ℕ) (ξ : TR.Kinf F a →* Matrix (Fin d) (Fin d) ℂ), ∃ W : Submodule ℂ π.V, FiniteDimensional ℂ W ∧
   111|       ∀ f : (Fin d → ℂ) →ₗ[ℂ] π.V, (∀ k v, f (ξ k *ᵥ v) = π.op (.cpt k) (f v)) → (∀ u ∈ U, ∀ v, π.finPart u (f v) = f v) →
   112|         LinearMap.range f ≤ W

[structure] GlobalTheory.SmoothGlob.IsSmoothModRep  (Development/AbelianVarietyTheory/PublishedTheorems/AutomorphicForms₂/HasDRepIffHasDerivAt.lean:22-31, dom=1)
    22| structure IsSmoothModRep (ε : Fin n → Bool) (p : ℕ → Seminorm ℂ E)
    23|     (π dπ : Matrix (Fin n) (Fin n) ℂ → (E →L[ℂ] E)) : Prop where
    24|   withSeminorms : WithSeminorms p
    25|   map_one : π 1 = 1
    26|   map_mul : ∀ a ∈ UJset ε, ∀ b ∈ UJset ε, π (a * b) = (π a).comp (π b)
    27|   continuousOn : ∀ v : E, ContinuousOn (fun g => π g v) (UJset ε)
    28|   hasDRep : ∀ X ∈ lieSet ε, ∀ v : E, HasDRep π X v (dπ X v)
    29|   growth : ∀ i, ∃ (q : Seminorm ℂ E) (N : ℕ), Continuous q ∧
    30|     ∀ g ∈ UJset ε, ∀ v : E, p i (π g v) ≤ (1 + hs g) ^ N * q v

[def] GlobalTheory.RealInd.IsAdmRep  (Development/AbelianVarietyTheory/PublishedTheorems/TwistedTraceFormula/ExistsStandardIndModule.lean:129-132, dom=1)
   129| def IsAdmRep (π : Matrix (Fin n) (Fin n) ℂ → (H →L[ℂ] H)) : Prop :=
   130|   Formalism.QuantumDeterminants.IsCRepOn (UJset ε) π ∧ (∀ v, ContinuousOn (fun g => π g v) (UJset ε)) ∧
   131|     (∀ k ∈ Kset ε, ∀ v, ‖π k v‖ = ‖v‖) ∧ IsAdmissibleSub ε π ⊤
```

---

### 2. `res:A.6.7` (proposition, line 140) — Verdict: `DEVIATION` (repaired in place)

**Metadata:** `[Capelli's identity, compact Schur orthogonality, Weyl dimension, branching and Gelfand--Tsetlin]`, `\label{res:A.6.7}`, `\Origin{C}`, all 6 `\Lean` roots intact.

#### Mathematical & Lean verification
- **Stage D edit:** Appended the unfolding Schur-orthogonality identity $\dim W\int_X\overline{\langle a,f_1(x)\rangle}\,\langle a',f_2(x)\rangle\,dx=\langle a',a\rangle\int_X\langle f_1(x),f_2(x)\rangle\,dx$ for $f_1,f_2\in L^2(X,W)$ with $f_i(xk)=\rho(k)^{-1}f_i(x)$ on a $\sigma$-finite measure space with measurable measure-preserving right $K$-action, plus a one-line Fubini justification in the proof.
  - Independently verified conjugate-linearity in $(a',f_1)$ and linearity in $(a,f_2)$ (consistent with `res:A.6.1`), normalization $\dim W$, and invariance under $k\mapsto k^{-1}$ on compact $K$; expanding $f_i(xk)=\rho(k)^{-1}f_i(x)$ in an orthonormal basis of $W$ separates variables into a finite sum of continuous functions of $k$ times $L^2(X)$ functions, avoiding any measurability pitfall even without second countability of $K$. Matches `GlobalTheory.T.unfolding_schur_orthogonality_definite_coefficients` and `res:P6.S5.R05` verbatim.
- **Parts (a), (c), (d):** Verified Capelli quantum determinant $C(Y)$ commutation with $E_{12}, E_{21}$ and highest-weight eigenvalue $\prod_{s=1}^N(Y-\tfrac{N-1}{2}+\lambda_s)$ directly for $N=2,3$; verified Weyl dimension, Gelfand--Tsetlin count, and branching against `GlobalTheory.WeylDimU.weyl_dimension`, `Formalism.InvariantFactorPaths.BranchingDimensions.WeylGT`, `GlobalTheory.Published.WeylBranching`, and `PI.GTBranch`.
- **Defect found in pre-existing text of (b) BEFORE referee repair:** For the isotypic projection $P_\rho=\dim W\int_K\overline{\chi_\rho(k)}\pi(k)\,dk$, the text wrote "any unitary $K$-representation $\pi$" without requiring **strongly continuous** (for a discontinuous unitary representation of $K$, the integral need not even be measurable/defined). Repaired cleanly in place on line 148 by inserting `strongly continuous`.

#### Verbatim `rhq.py` Evidence
```lean
[theorem] GlobalTheory.T.unfolding_schur_orthogonality_definite_coefficients  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/UnfoldingSchurOrthogonalityDefiniteCoefficientsStatement.lean:9-11, dom=13)
     9| theorem _root_.GlobalTheory.T.unfolding_schur_orthogonality_definite_coefficients : ∀ (D : D7) (G : Type) [Group G] [Fintype G] (Pl0 T : Type) (A : FamIn D.what₂.LL G Pl0 T D.R.m) (Ks : Type) [Field Ks] [NumberField Ks] [Algebra Ks D.what₂.LL] (R : RealDat D A Ks) (F : Face D A), R.BaseW F → ∀ (t : T) (h h' : (R.HX t).H) (a a' : R.cX.W), IntegrableOn (fun g => star ⟪a, R.cX.ext ((R.HX t).e h) g⟫_ℂ * ⟪a', R.cX.ext ((R.HX t).e h') g⟫_ℂ) (R.fdX t) (R.νX t) ∧ (Module.finrank ℂ R.cX.W : ℂ) * ∫ g in R.fdX t, star ⟪a, R.cX.ext ((R.HX t).e h) g⟫_ℂ * ⟪a', R.cX.ext ((R.HX t).e h') g⟫_ℂ ∂(R.νX t) = ⟪a', a⟫_ℂ * ⟪h, h'⟫_ℂ
        (declaration spans 2 lines)

[theorem] GlobalTheory.WeylDimU.weyl_dimension  (Development/AbelianVarietyTheory/Proofs/FlagMeasures/ProdSubEqProdFactorial.lean:75-85, dom=15)
    75| theorem weyl_dimension : ∀ (k : ℕ) (u : Fin k → ℝ), IsHCParam u → (∀ (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] (π : Matrix (Fin k) (Fin k) ℂ → (H →L[ℂ] H)), IsHCTypeU k u π → (Module.finrank ℂ H : ℝ) = vand u / ∏ i ∈ Finset.range k, (i.factorial : ℝ)) ∧ (dimPiU k u : ℝ) = vand u / ∏ i ∈ Finset.range k, (i.factorial : ℝ)
        (declaration spans 10 lines)
```

---

### 3. `res:A.6.8` (theorem, line 159) — Verdict: `EXACT`

**Metadata:** `[Gapped discrete series of $\U(p,q)$: matrix coefficient decay and Bessel $\Xi$-majorants]`, `\label{res:A.6.8}`, `\Origin{R}` (with explicit note beneath `\Lean` that `\Origin{R}` applies to (a) while (b) is proved in full in Part~VI as `\cref{res:P6.S6.R43e}`, `\Origin{F}`), all 3 `\Lean` roots intact.

#### Mathematical & Lean verification
- **Stage D edit:** Clarified `\Origin{R}` vs.\ `\Origin{F}` for parts~(a)/(b) beneath `\Lean` and rewrote the proof of (b) to cite `\cref{res:P6.S6.R43e}`, `\cref{res:P6.S6.R43e.L15}`, `\cref{res:P6.S6.R43e.L7}`, `\cref{res:A.6.25}`(c), `\cref{res:P6.S6.R43d}`, `\cref{res:P8.S4.R31}`(A1)--(A2), and the alternate route `wuDecayOfGap_of_jsz` via `\cref{res:A.6.4}`.
- **Soundness:**
  - Part~(a): Verified by hand that $\omega=\sum_{a,b}E_{ab}\otimes E_{ba}^{\mathrm{std}}=\tfrac12(C_2(X\otimes\C^N)-C_2(X)\otimes 1-1\otimes C_2(\C^N))$ commutes with $E_{cd}$ and acts on the $(\chi+e_s)$-summand with eigenvalue $\tfrac12(2\chi_s+1-N)=\chi_s-\tfrac{N-1}{2}$; verified `GoodPath`, `FarLabels`, `HasChar`, and `L2Embedding` directly against `IsSimpleTriv.lean` and `L2Embedding.lean`.
  - Part~(b): Verified `GapHyp` (`1801 ≤ D.R.r` and `16 * r^19 ≤ b_{j+1} - b_j`), `WuDecay`, `N_1 = 4 n^2 sqrt(2 max_v q_v)`, and every cited Part~VI theorem in `P6_S6_g.tex`.

#### Verbatim `rhq.py` Evidence
```lean
[def] CompanionTheory.RgExh.Decay  (CompanionTheory/RealGroups/DiscreteSeries/DiscreteSeriesClassification/DiscreteSeriesExhaustion/L2Embedding.lean:24-30, dom=1)
    24| def Decay : Prop :=
    25|   ∀ n : ℕ, ∃ B : ℝ, ∀ (ε : Fin n → Bool) (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
    26|     (σ : Matrix (Fin n) (Fin n) ℂ → (H →L[ℂ] H)) (D : Submodule ℂ H) (E : Fin n → Fin n → Module.End ℂ D)
    27|     (hK : IsKMod ε σ D E) (χ : Fin n → ℂ) (ss : List (Fin n)),
    28|     Formalism.MainNotions.S.IsURepOn (Formalism.MainNotions.S.UJset ε) σ → Formalism.MainNotions.S.IsIrredOn (Formalism.MainNotions.S.UJset ε) σ → Formalism.MainNotions.S.IsSqIntOn ε σ →
    29|     HasChar ⟨D, E, hK.gl⟩ χ → GoodPath χ ss → FarLabels χ (pathEnd χ ss) B → L2Embedding ε (path ⟨D, E, hK.gl⟩ χ ss)

[def] Formalism.L2.SG.ConcreteSettingExists.GapHyp  (Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/ConcreteSettingExists.lean:13-16, dom=1)
    13| def GapHyp (D : D7) : Prop :=
    14|   1801 ≤ D.R.r ∧ ∀ (τ : D.what₂.Tau) (j : Fin D.R.m) (h : j.1 + 1 < D.R.m),
    15|     16 * (D.R.r : ℚ) ^ 19 ≤ (D.hc τ).b ⟨j.1 + 1, h⟩ - (D.hc τ).b j
```

---

### 4. `res:A.6.13` (theorem, line 240) — Verdict: `EXACT`

**Metadata:** `[Homogeneous spaces and Weil's integration formula]`, `\label{res:A.6.13}`, `\Origin{C}`, all 4 `\Lean` roots intact.

#### Mathematical & Lean verification
- **Stage D edit:** Clarified $\nu$-a.e. integrability of $h\mapsto\phi(gh)$ for $\phi\in L^1(G,\mu)$ in (b); added uniqueness of $\mu$, outer-integral clarification over $Gx_0$ / completion of $\nu$, and equivalent scaling form ("for every left Haar measure $\mu$ on $G$ there is a unique left Haar measure $\mu_H$ on $H$") in (c); replaced invalid `(Lusin--Souslin)` in the proof of (c) with the direct $\sigma$-compactness argument.
- **Soundness:**
  - `(a)` Second countable LCH $G$ is $\sigma$-compact, LCH $M$ is a Baire space, so Baire category makes $gH\mapsto gx_0$ open and hence a homeomorphism.
  - `(b)` Weil's quotient integral formula verified in both directions, including the unimodular $H\backslash G$ form via $g\mapsto g^{-1}$.
  - `(c)` Every open subset of second countable LCH $G/H$ is $\sigma$-compact, so its image under the continuous injection $G/H\to X$ is $K_\sigma$ in Hausdorff $X$, hence $F_\sigma$ and Borel; thus $Gx_0$ is Borel, $G/H\xrightarrow{\sim}Gx_0$ is a Borel isomorphism, and the transported measure is finite on compact sets of second countable LCH $G/H$, hence Radon. Uniqueness of $\mu$ (and equivalently of $\mu_H$ given $\mu$) verified via $\mathbf 1_{K_0}$ for a compact neighbourhood $K_0\ni 1$. Clarification that the outer integral is over $Gx_0$ (or for the completion of $\nu$) properly handles non-measurable choices of $s(y)$ on the null set $X\smallsetminus Gx_0$, matching Mathlib's outer-measure `lintegral` in `weil_formula` and `weil_orbit_u`.

#### Verbatim `rhq.py` Evidence
```lean
[theorem] GlobalTheory.GaugeWeil.weil_formula  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/WeilFormulaHaarOrbitStabilizer.lean:20-104, dom=2)
    20| theorem weil_formula : ∀ (G X : Type) [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [LocallyCompactSpace G] [SecondCountableTopology G] [T2Space G] [MeasurableSpace G] [BorelSpace G] [TopologicalSpace X] [T2Space X] [SecondCountableTopology X] [MeasurableSpace X] [BorelSpace X] [MulAction G X] [ContinuousSMul G X] (x₀ : X), ∀ (μ' : Measure (MulAction.stabilizer G x₀)) (ν : Measure X), μ'.IsHaarMeasure → IsFiniteMeasureOnCompacts ν → ν ≠ 0 → (∀ g : G, ν.map (fun y => g • y) = ν) → ν {y | ¬ ∃ g : G, g • x₀ = y} = 0 → ∃ μ : Measure G, μ.IsHaarMeasure ∧ ∀ f : G → ℝ≥0∞, Measurable f → ∀ s : X → G, (∀ y, (∃ g : G, g • x₀ = y) → s y • x₀ = y) → ∫⁻ g, f g ∂μ = ∫⁻ y, ∫⁻ h, f (s y * (h : G)) ∂μ' ∂ν
        (declaration spans 84 lines)

[theorem] PI.VolStabS.weil_orbit_u  (Formalism/PeriodIntegrals/UnitaryGroupMassFormula/StabilizerVolume/ExStabU.lean:185-261, dom=8)
   185| theorem weil_orbit_u (x0 : X) (hcl : IsClosed (MulAction.stabilizer G x0 : Set G))
   186|     (μ : Measure G) [μ.IsHaarMeasure]
   187|     (νX : Measure X) (hnull : νX {y | ¬ ∃ g : G, g • x0 = y} = 0)
   188|     (hinv : ∀ (g : G) (s : Set X), MeasurableSet s → νX ((fun y => g • y) ⁻¹' s) = νX s)
   189|     (hfin : ∀ K : Set X, IsCompact K → νX K < ⊤) (hne : νX ≠ 0)
   190|     (hemb : MeasurableEmbedding (fun q : G ⧸ MulAction.stabilizer G x0 => q.out • x0))
   191|     (hcont : Continuous (fun q : G ⧸ MulAction.stabilizer G x0 => q.out • x0)) :
   192|     ∃ μ' : Measure (MulAction.stabilizer G x0), μ'.IsHaarMeasure ∧
   193|       ∀ f : G → ℝ≥0∞, Measurable f → ∀ s : X → G, (∀ y, (∃ g : G, g • x0 = y) → s y • x0 = y) →
   194|         ∫⁻ g, f g ∂μ = ∫⁻ y, ∫⁻ h', f (s y * (h' : G)) ∂μ' ∂νX
        (declaration spans 76 lines)
```

---

### 5. `res:A.6.18` (theorem, line 322) — Verdict: `EXACT`

**Metadata:** `[Sobolev lemma on the adelic quotient of a unitary group]`, `\label{res:A.6.18}`, `\Origin{C}`, all 3 `\Lean` roots intact.

#### Mathematical & Lean verification
- **Stage D edit:** Clarified $l\ge 0$ (empty word acting as identity), independence of $C_x$ from $\Phi$ and $u$, and $0^0=1$ when $N=0$.
- **Soundness:**
  - Verified classical local Sobolev + arithmetic lattice-point counting proof: on a fixed compact ball $B\subseteq G_\infty$, multiplicity of $\gamma\in G(F)$ satisfying $\gamma y\in xu(B\times U)$ is bounded by $\#\bigl(G(F)\cap x(uB^2u^{-1}\times U)x^{-1}\bigr)=O_x(\norm u_\infty^{4N^2[F:\Q]})$, yielding polynomial growth $\norm u_\infty^{n_0}$ uniformly in $\Phi$ and $u\in G_\infty$.
  - Verified $N\ge 1$ lower bound $\norm u_\infty\ge 2\sqrt N\ge 2$ (by AM--GM on $\norm{u_\tau}_1\norm{u_\tau^{-1}}_1\ge N$) and $N=0$ edge case (take $n_0=0$, $\mathcal S=\{\emptyset\}$, $0^0=1$).
  - Verified derivative ordering `l.foldr` matches $dR(X_1)\cdots dR(X_l)$ and $\psi(g\exp(t_1X_1)\cdots\exp(t_lX_l))$, and `normInf` matches $\norm u_\infty$ verbatim.

#### Verbatim `rhq.py` Evidence
```lean
[def] Formalism.L2.Theta.normInf  (Formalism/LocalToGlobal/BesselHermitianTheta/TiedSmooth.lean:39-41, dom=1)
    39| def normInf (g : GA D V) : ℝ :=
    40|   ∑ τ, ∑ i, ∑ j, (‖infMat D.sp.cm.sig V.gram (θ τ) g i j‖ + ‖infMat D.sp.cm.sig V.gram (θ τ) g⁻¹ i j‖)

[theorem] GlobalTheory.T.sobolev_bound_for_smooth_vectors  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/SobolevBoundForSmoothVectorsStatement.lean:8-10, dom=15)
     8| theorem _root_.GlobalTheory.T.sobolev_bound_for_smooth_vectors : ∀ (D : D7) (θ : InfFam D) (V : HSp D), IsInfFam θ → ∀ (μ : Measure (GA D V)) (𝓕 : Set (GA D V)) (ρ : GA D V →* (Lp ℂ 2 (nuQ V μ 𝓕) →L[ℂ] Lp ℂ 2 (nuQ V μ 𝓕))), FinPair V μ 𝓕 → IsReg V μ 𝓕 ρ → ∀ U : Subgroup (GA D V), IsOpen (U : Set (GA D V)) → ∃ (N : ℕ) (S : List (List (D.what₂.Tau × Mt V.rank))), (∀ l ∈ S, ∀ p ∈ l, p.2 ∈ lieAt V p.1) ∧ ∀ x, ∃ C : ℝ, ∀ F ψ, IsSmoothVector' θ V ρ F → (∀ k ∈ U, k ∈ GfC V → ρ k F = F) → Continuous ψ → Repr V μ 𝓕 F ψ → ∀ u ∈ GinfC V, ‖ψ (x * u)‖ ≤ C * normInf θ V u ^ N * (S.map fun l => ‖l.foldr (dL2 θ V ρ) F‖).sum
        (declaration spans 2 lines)
```

---

### 6. `res:A.6.19` (theorem, line 336) — Verdict: `EXACT`

**Metadata:** `[Theorem of the highest weight for $\U(p)\times\U(q)$ and $\GL_N(\C)$; Weyl's character formula]`, `\label{res:A.6.19}`, `\Origin{C}`, `\Lean` root `ReciprocityTheory.ChartRestriction.TR.Weyl.weyl` intact.

#### Mathematical & Lean verification
- **Stage D edit:** Specified "on a Hilbert (or Banach) space" in part~(a).
- **Soundness:**
  - `(a)` For a compact group $K$ acting continuously on a Banach/Hilbert space $V$, Peter--Weyl gives a non-zero $K$-isotypic projection $P_\rho V$, any non-zero $v\in P_\rho V$ generates a finite-dimensional (hence closed) $K$-invariant subspace, so irreducibility forces $\dim V<\infty$ and averaging gives unitarisability. Uniqueness and multiplicity-one of the $\ell$-maximal weight for a regular linear functional $\ell$ verified via $\Phi^+_\ell=w(\Phi^+)$.
  - `(b)` Highest-weight classification for $\GL_N(\C)$ and $\U(N)$ and contragredient highest weight $-w_0\mu=(-\mu_N,\dots,-\mu_1)$ verified.
  - `(c)` Weyl character formula signs, $\rho_K(a)=\#\{b>a:b\text{ same block}\}$, and $\Delta_K(z)=\prod_{a<b\text{ same block}}(z_a-z_b)$ verified explicitly on $p=2,3$ and matched verbatim to Lean `WeylStatement`, `numK`, `wdenK`, and `rhoK`.

#### Verbatim `rhq.py` Evidence
```lean
[def] ReciprocityTheory.ChartRestriction.TR.Weyl.WeylStatement  (ReciprocityTheory/ReductiveGroups/SymplecticTraces/WeylCharacters/Statement.lean:35-39, dom=1)
    35| def WeylStatement : Prop :=
    36|   ∀ (n : ℕ) (ε : Fin n → Bool) (Λ : Fin n → ℤ), (∀ a b, a < b → ε a = ε b → Λ b ≤ Λ a) →
    37|     ∀ (T : KType ε (fun a => (Λ a : ℝ))) (k : KG ε) (t : Fin n → ℂ), toMK k = Matrix.diagonal t →
    38|       wdenK ε t * kChar T k = numK ε (Λ + rhoK ε) t
```

---

### 7. `res:A.6.20` (theorem, line 353) — Verdict: `EXACT`

**Metadata:** `[Highest weight theory for $\mathfrak{gl}$-modules in characteristic $0$]`, `\label{res:A.6.20}`, `\Origin{C}`, all 9 `\Lean` roots intact.

#### Mathematical & Lean verification
- **Stage D edit:** Added converse existence and uniqueness in (a): for every $\mu\in k^N$ with $\mu_a-\mu_b\in\N$ for all $a<b$ in the same block, there exists a finite-dimensional irreducible $\mathfrak k$-module (sum of weight spaces) of highest weight $\mu$, unique up to isomorphism.
- **Soundness:**
  - Verified the converse over an *arbitrary* field $k$ of characteristic $0$: each block $\mathfrak{sl}_{N_i}(k)$ has a split finite-dimensional irreducible highest-weight module $V_i$, the central scalar $\sum_{a\in\text{blk }i}\mu_a$ fixes the diagonal weights uniquely since $N_i\ne 0$ in $k$, and $V_1\otimes_k\dots\otimes_k V_s$ has a 1-dimensional space of highest weight vectors $k(h_1\otimes\dots\otimes h_s)$ and is irreducible over $k$.
  - Verified complete reducibility in (a), Casimir eigenvalue $\sum_a\mu_a^2+\sum_{a<b}(\mu_a-\mu_b)$ against `Formalism.GM.DimensionMonotonicity.GlW.casI`, locally finite decomposition in (b), tensor-product highest weight shift in (c) against `admQ7`/`highestWeight_tensor`, and PBW symmetrisation isomorphism in (d) against `admQ8`/`pbw_induced`.

#### Verbatim `rhq.py` Evidence
```lean
[def] Formalism.GM.DimensionMonotonicity.GlW.casI  (Formalism/MahlerMeasure/MahlerMeasureProofs/WeightSpaceDimensionMonotone.lean:201-203, dom=1)
   201| def casI (μ : Fin r → ℤ) : ℤ :=
   202|   ∑ a, ∑ b, (if a = b then μ a * μ a else if a < b then μ a - μ b else 0)

[def] Formalism.MainNotions.SchurIrreducible.admQ7  (Formalism/SharpRestriction/Divisibility/SchurIrreducible.lean:192-199, dom=1)
   192| def admQ7 : Prop := ∀ (p q : ℕ) (V₁ V₂ : Type) [AddCommGroup V₁] [Module ℂ V₁] [AddCommGroup V₂]
   193|     [Module ℂ V₂] (a₁ : Mat p q →ₗ[ℂ] Module.End ℂ V₁) (a₂ : Mat p q →ₗ[ℂ] Module.End ℂ V₂),
   194|   IsKLieAct a₁ → IsKLieAct a₂ → FiniteDimensional ℂ V₁ → FiniteDimensional ℂ V₂ →
   195|   (∀ v, v ∈ ⨆ w : Ix p q → ℚ, wtSub a₂ w) →
   196|   ∀ μ : Ix p q → ℚ, (∃ v, IsHW a₁ μ v) → (∀ W, KStable a₁ W → W = ⊥ ∨ W = ⊤) →
   197|   ∀ (ν : Ix p q → ℚ) (u : TensorProduct ℂ V₁ V₂), IsHW (tensAct a₁ a₂) ν u →
   198|     ∃ w : Ix p q → ℚ, wtSub a₂ w ≠ ⊥ ∧ ν = μ + w
```

---

### 8. `res:A.6.27` (theorem, line 451, newly appended) — Verdict: `EXACT`

**Metadata:** `[Poincar\'e series of integrable discrete-series matrix coefficients]`, `\label{res:A.6.27}`, `\Origin{C}`, `\Lean{UpperTheory.Lit.Cusp.poin_isCuspFun, UpperTheory.Lit.Cusp.fibre_integral_eq_zero}`, appended strictly at end of `P15_S6.tex`.

#### Mathematical, bibliographic, caller & Lean verification
- **Part (a) (arithmetic quotients):**
  - Integrability of $K$-finite matrix coefficients of a discrete series representation $\pi$ of $G=\mathbf G(\R)$ indeed forces $Z(G)$ to be compact (since $|c(zg)|=|c(g)|$ for $z\in Z(G)$ by Schur's lemma and $c\not\equiv 0$ for suitable $K$-finite $v,a$).
  - Compact reproduction $\pi(\alpha)a=a$ ($\alpha\in C_c^\infty(G)$) gives $c=c*\beta$ with $\beta(h)=\alpha(h^{-1})\in C_c^\infty(G)$ (holding even if $G=\mathbf G(\R)$ is disconnected, since $K$ meets every connected component); this yields absolute and locally uniform convergence of $P$ and all right Lie derivatives together with uniformly moderate growth (counting $\#(\Gamma\cap gS^{-1}Sg^{-1})$).
  - Unfolding over $\gamma\in\Gamma/(\Gamma\cap\mathbf N(\R))$ along the compact quotient $(\Gamma\cap\mathbf N(\R))\backslash\mathbf N(\R)$ is justified by Tonelli + local uniform convergence; each $\int_{\mathbf N(\R)}c(\gamma ng)\,dn$ vanishes because $c$ is a cusp form on $G$ (Harish-Chandra 1966, passing to $G^\circ$ if $G$ is disconnected); rapid decay on Siegel sets gives boundedness.
- **Part (b) (adelic unitary groups):**
  - Matches `res:P6.S9.R06.L18`(a) in `P6_S9_b.tex` and `GlobalTheory.SepPer.poin` exactly (same $g_1\gamma g$ convention and inner-product linearity).
  - For fixed $g_f$, non-zero terms run over at most one right coset of the arithmetic subgroup $\mathbf G(F)\cap g_{1,f}^{-1}K_fg_{1,f}$; finiteness of $\mathbf G(F)\backslash\mathbf G(\A_F)/(\mathbf G_\infty\times K_f)$ (`\cref{res:A.6.3}`(a)) promotes local uniformly moderate growth to global uniformly moderate growth and boundedness (`\cref{res:A.6.3}`(b)).
  - Unfolding along compact $\mathbf N(F)\backslash\mathbf N(\A_F)$ over $\mathbf G(F)/\mathbf N(F)$ (justified by Tonelli), whenever the finite-adelic factor is non-zero the archimedean integral factors over real places $w\mid\infty$ into $L^1(\mathbf N(F_w))$-integrals; for a maximal $F$-parabolic $\mathbf P\supseteq\mathbf Q$, $\mathbf N_{\mathbf P}\trianglelefteq\mathbf N_{\mathbf Q}$ and Weil's formula (`\cref{res:A.6.13}`(b)) reduces vanishing to `\cref{res:A.6.1}`(f)(ii).
- **Bibliographic verification:** All three primary citations independently verified (Harish-Chandra, *Acta Math.* 116 (1966), 1--111; A. Borel, *Proc. Sympos. Pure Math.* 9, AMS, 1966, 199--210; W. L. Baily and A. Borel, *Ann. of Math.* 84 (1966), 442--528). Zero fabricated theorem numbers.

#### Verbatim `rhq.py` Evidence
```lean
[theorem] UpperTheory.Lit.Cusp.poin_isCuspFun  (Development/AutomorphicArithmetic/ThetaCorrespondence/RealBands/ExistsMultTEqPoin.lean:15-70, dom=124)
    15| theorem poin_isCuspFun : ∀ (D : D7) (θ : InfFam D), IsInfFam θ → ∀ (V : HSp D) (S : D.what₂.Tau → SPar) (M : DSModel V S) (Λ : Lat V) (𝔪 : Ideal (𝓞 D.host.E)), IsSelfDualC V Λ → 𝔪 ≠ ⊥ → ∀ (v : ∀ τ, M.H τ), KDecay M v → ∀ c : GA D V, Nonempty D.what₂.Tau → ∀ a : GlobalTheory.IndefiniteRowSideFullHecke.KTypeExtension.KVec M, IsCuspFun V (poin θ M (congLev D.sp.cm V.gram Λ 𝔪) v c fun τ => a τ)
        (declaration spans 55 lines)

[theorem] UpperTheory.Lit.Cusp.fibre_integral_eq_zero  (Development/AutomorphicArithmetic/ThetaCorrespondence/RealBands/FibreIntegralEqZero.lean:58-102, dom=115)
    58| theorem fibre_integral_eq_zero : ∀ (D : D7) (θ : InfFam D), IsInfFam θ →
    59|     ∀ (V : HSp D) (S : D.what₂.Tau → SPar) (M : DSModel V S) (K : Subgroup (GL (Fin V.rank) (Lev.EAf D)))
    60|     (v a : ∀ τ, M.H τ), (∀ τ, DecayAt M τ (v τ) (v τ) (2 * V.rank ^ 2 + 1)) → (∀ τ, DecayAt M τ (v τ) (a τ) (2 * V.rank ^ 2 + 1)) →
    61|     ∀ (τ : D.what₂.Tau) (r : ℕ) (C : Matrix (Fin V.rank) (Fin r) D.host.E), IsIsoFrame V C →
    62|     ∃ P Q : Subgroup (NI V C), IsClosed (P : Set (NI V C)) ∧ IsClosed (Q : Set (NI V C)) ∧
    63|       (∀ p ∈ P, ∀ q ∈ Q, p * q = q * p) ∧ (∀ h, ∃ p ∈ P, ∃ q ∈ Q, h = p * q) ∧ (∀ h, h ∈ P → h ∈ Q → h = 1) ∧
    64|       ∀ ν : Measure P, ν.IsHaarMeasure → ∀ q ∈ Q, ∀ x y : GA D V,
    65|         ∫ p, coef θ M K v a (x * (((p : NI V C) * q : NI V C) : GA D V) * y) ∂ν = 0
        (declaration spans 44 lines)
```

---

## CHANGED OR ADDED RESULTS

- **Corrected by this referee (2):**
  - `res:A.6.2` (added missing `finite-dimensional` hypothesis on $\xi$ in (d); made Fr\'echet/continuity hypotheses explicit in (b), `continuous Hilbert (or Banach)` in (a), and `(of moderate growth)` / degree-$(l+1)$ power-sum trace identification of $Z_\tau(l)$ in (d))
  - `res:A.6.7` (added missing `strongly continuous` hypothesis on $\pi$ in (b) for the isotypic projection $P_\rho$)
- **Total Stage D changed or added results (Stage D + referee, 8):**
  - `res:A.6.2`
  - `res:A.6.7`
  - `res:A.6.8`
  - `res:A.6.13`
  - `res:A.6.18`
  - `res:A.6.19`
  - `res:A.6.20`
  - `res:A.6.27`
