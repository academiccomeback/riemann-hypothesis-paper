# Separate Referee Report of Stage D Edits in `P15_S3` (Appendix A.3)

- **Blind Lean notes:** `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_stageD_P15_S3/blind_lean_notes.md` (generated via `rhq.py` strictly prior to reading `stageD_P15_S3.md`, `P15_S3.tex`, or `P15_S3.evidence.md`).
- **Structural & guard check (`build/P15_S3_cit/body0.tex` vs `sections/P15_S3.tex`, and `label_index.tsv`):**
  - Lines 1--107 (`res:A.3.1`--`res:A.3.7` and intro) and untouched 2-Dec entries (`res:A.3.9`--`res:A.3.11`, `res:A.3.13`--`res:A.3.15`): **byte-for-byte identical** (`0` bytes changed).
  - All `16` existing labels (`res:A.3.1`--`res:A.3.16`), environment kinds, titles, `\Origin` tags, and `\Lean` lines: **exact match** to `label_index.tsv` and `build/P15_S3_cit/body0.tex`; `0` moved entries, `0` lost labels/`\Origin`/`\Lean` lines, `0` entries inserted out of order.
  - Diff confined exclusively to `res:A.3.8` (lines 109, 112, 118), `res:A.3.12` (lines 163, 170), and `res:A.3.16` (lines 215, 228).
  - Non-ASCII check on `P15_S3.tex`: `0` non-ASCII characters across the entire file.
- **Scope audited:** `3` modified entries (`res:A.3.8`, `res:A.3.12`, `res:A.3.16`).
- **Pre-repair verdict summary:** `3` `EXACT`, `0` `DEVIATION`, `0` `WRONG`, `0` `NOT CHECKED`; `0` blockers, `0` majors, `0` minors; `0` statements corrected (`P15_S3.tex` left unchanged).
- **Compilation (`P15_S3_stDref`):** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P15_S3.tex" --name P15_S3_stDref` -> `OK`, `14` pages, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines in `main.log`, `0` overfull boxes `> 10pt` (max `3pt`), `38` expected external undefined references (all in untouched lines 5--103 pointing to Parts 0, II, III, VI, VII, VIII, XIII, XIV).

---

## STATEMENT AUDIT

### 1. `res:A.3.8` (theorem, line 108) — Verdict: `EXACT`

**Title / label / origin / `\Lean`:** `[Discrete subgroups of real vector spaces, fundamental domains, and dual lattices]`, `\label{res:A.3.8}`, `\Origin{C}`, `\Lean{GlobalTheory.ThetaSupPair.covolume_eq_one}`. Title, label, `\Origin`, and `\Lean` match `label_index.tsv` and pre-Stage-D source identically.

#### Mathematical & caller verification
- **Stage D edit:** Dimension extended from $N \ge 1$ to $N \ge 0$ (line 109); part `(b)` adds the explicit $N=0$ convention "(for $N=0$, $\vol(\{0\})=1$ and empty determinants are $1$)" (line 112); proof of `(c)` explicitly states "whence $\covol(\Gamma)=1$ since $\covol(\Gamma)>0$" (line 118).
- **Soundness for all $N \ge 0$:**
  - `(a)` For $N=0$, $V=\{0\}$, $U=\{0\}$ is a neighbourhood of $0$ with $\Gamma\cap U=\{0\}$, $s=0$, empty basis, free $\Z$-module of rank $0 \le 0$, bounded sets meet $\{0\}$ finitely, and $s=N=0 \iff \Gamma=\{0\}$ spans $V$. For $N\ge 1$, classical characterization of discrete subgroups of $\R^N$ (Neukirch Ch.~I, \S4, Prop.~(4.2), honestly marked citation from memory).
  - `(b)` Under $\vol(\{0\})=1$ and empty determinant $1$ (matching Mathlib's counting-measure volume on a $0$-dimensional real inner product space), the empty parallelotope is $\{0\}$ of volume $1=\covol(\{0\})$, and every fundamental domain of $\{0\}$ in $\{0\}$ must be $\{0\}$ (since $\varnothing$ is the only null set). For $N\ge 1$, $\covol(\Gamma) = (\det G)^{1/2} > 0$ is basis-independent ($\det A = \pm 1$ for $A\in\GL_N(\Z)$), and countable additivity + translation invariance over countable $\Gamma$ yield $\vol(\mathcal D) = \sum_\gamma \vol(\mathcal D\cap(\gamma+\mathcal P)) = \sum_\gamma \vol((\mathcal D-\gamma)\cap\mathcal P) = \vol(\mathcal P) = \covol(\Gamma)$.
  - `(c)` Dual basis $(v_i^*)$ has Gram matrix $G^{-1}$, giving $\Gamma^{**}=\Gamma$ and $\covol(\Gamma^*)=\covol(\Gamma)^{-1}$ (matching `res:A.3.2`~(c)(ii), $\deg\Lambda^*=-\deg\Lambda$, including $N=0$). In finite dimension, a linear isometry $J$ of $V$ is bijective (`E ≃ₗᵢ[ℝ] E`), so $J(\Gamma^*)=\Gamma \iff (\forall y,\; y\in\Gamma^*\iff J(y)\in\Gamma)$; hence $\covol(\Gamma)=\covol(J\Gamma^*)=\covol(\Gamma^*)=\covol(\Gamma)^{-1}$ and $\covol(\Gamma)>0$ forces $\covol(\Gamma)=1$.
- **Lean & callers:** Matches `GlobalTheory.ThetaSupPair.covolume_eq_one` (which has no $N\ge 1$ assumption) and all citing passages (`P13_S2_a.tex:401`, `P13_S4_b.tex:811`, `P3_S1_b.tex:325`, `P8_S5_b.tex:128`, `P15_S3.tex:139,156`).

#### Verbatim `rhq.py` Evidence
```lean
[theorem] GlobalTheory.ThetaSupPair.covolume_eq_one  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/SupLeEuclidean.lean:19-33, dom=8)
    19| theorem covolume_eq_one {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    20|     [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E] (L : Submodule ℤ E)
    21|     [DiscreteTopology L] [IsZLattice ℝ L] (J : E ≃ₗᵢ[ℝ] E)
    22|     (h : ∀ y, y ∈ GlobalTheory.dualLattice L ↔ J y ∈ L) : ZLattice.covolume L = 1
        (declaration spans 14 lines)
```

---

### 2. `res:A.3.12` (theorem, line 160) — Verdict: `EXACT`

**Title / label / origin / `\Lean`:** `[The different, trace duals of fractional ideals, and the discriminant]`, `\label{res:A.3.12}`, `\Origin{C}`, `\Lean{Formalism.FourierDecayAlt.P.dual_lattice_subset, Formalism.FourierDecayAlt.P.scaledIdealNorm, Formalism.SA.P.sqrt_absNorm_le_prod}`. Title, label, `\Origin`, and `\Lean` match `label_index.tsv` and pre-Stage-D source identically.

#### Mathematical & caller verification
- **Stage D edit:** Added to part `(a)` the local complementary-module identity: "Moreover, for every finite place $v$ of $E$ lying over a rational prime $p$, localising gives $\{y\in E_v:\operatorname{Tr}_{E_v/\Q_p}(y\cO_{E,v})\subseteq\Z_p\}=\mathfrak d_v^{-1}:=\mathfrak d^{-1}\cO_{E,v}$" (line 163), with the tensor-product derivation in the proof (line 170).
- **Soundness:**
  - `(a)` Global: since $\operatorname{Tr}_{E/\Q}$ is non-degenerate and $\cO_E$ is free over $\Z$ of rank $[E:\Q]$, $\cO_E^\vee$ is a fractional ideal containing $\cO_E$, so $\mathfrak d=(\cO_E^\vee)^{-1}$ is a non-zero integral ideal, and $\operatorname{Tr}_{E/\Q}(y\mathfrak c)\subseteq\Z \iff y\mathfrak c\subseteq\cO_E^\vee=\mathfrak d^{-1} \iff y\in\mathfrak d^{-1}\mathfrak c^{-1}$ (as $y\mathfrak c$ is an $\cO_E$-module).
  - `(a)` Local: taking a $\Z$-basis $(e_i)$ of $\cO_E$ and trace-dual $\Q$-basis $(e_i^*)$ of $E$ gives $\cO_E^\vee=\bigoplus_i\Z e_i^*$; tensoring with $\Z_p$ inside $E\otimes_\Q\Q_p\cong\prod_{v\mid p}E_v$ with $\cO_E\otimes_\Z\Z_p\cong\prod_{v\mid p}\cO_{E,v}$ and $\operatorname{Tr}_{E/\Q}\otimes\Q_p=\sum_{v\mid p}\operatorname{Tr}_{E_v/\Q_p}$ holds unconditionally for every prime $p$ (including $p=2$ and wildly ramified places) because $E/\Q$ is separable and $\cO_E$ is finite free over $\Z$. Projecting to the $v$-component yields $\{y\in E_v:\operatorname{Tr}_{E_v/\Q_p}(y\cO_{E,v})\subseteq\Z_p\} = \mathfrak d^{-1}\cO_{E,v} = (\mathfrak d\cO_{E,v})^{-1} = \mathfrak d_v^{-1}$.
  - `(b)` $\mathrm N\mathfrak d = \abs{d_E}$ and $\mathrm N(y\cO_E)=\abs{\mathrm N_{E/\Q}(y)}$ for $y\in E^\times$ (both with absolute values); for $0\ne y\in\mathfrak c$, $y\mathfrak c^{-1}\subseteq\cO_E$ is non-zero integral, so $\abs{\mathrm N_{E/\Q}(y)}=\mathrm N\mathfrak c\,\mathrm N(y\mathfrak c^{-1})\ge\mathrm N\mathfrak c$.
  - `(c)` $\operatorname{Tr}_{E/\Q}\circ\sigma=\operatorname{Tr}_{E/\Q}$ and $\sigma(\cO_E)=\cO_E$ give $\sigma(\cO_E^\vee)=\cO_E^\vee$, hence $\sigma(\mathfrak d)=\mathfrak d$.
  - Citations (Neukirch Ch.~III, \S2 and Ch.~I, \S6) are explicitly marked "(citation from memory; sections and numbers to verify in the primary text)".
- **Lean & callers:** The proof accurately notes that the formalization proves the instances used (`dual_lattice_subset`, `scaledIdealNorm`, `sqrt_absNorm_le_prod`); independently verified `Formalism.L2.SG.Pf.conductor_inverse_different` and `Formalism.L2.SG.Pf.LocTr.local_trace_duality` for the local identity cited at `P8_S5_b.tex:480, 718` (`res:P8.S5.R24.L13`, `res:P8.S5.R24.L18`; minor note: `stageD_P15_S3.md` line 26 mislabels line 718 as `L16` instead of `L18`, which does not affect `P15_S3.tex`). Also verified callers `P8_S5_b.tex:128`, `P8_S5_d.tex:116,135`, `P13_S2_a.tex:764`.

#### Verbatim `rhq.py` Evidence
```lean
[theorem] Formalism.FourierDecayAlt.P.dual_lattice_subset  (Formalism/HermitianCurvature/HermitianCurvatureProofs/LocalisationScaledIdealMemIff.lean:589-591, dom=10)
   589| theorem dual_lattice_subset : Formalism.FourierDecayAlt.S6.DualSubset
        (declaration spans 2 lines)

[def] Formalism.FourierDecayAlt.S6.DualSubset  (Formalism/HermitianCurvature/PrimeToDifferent.lean:121-124, dom=1)
   121| def DualSubset : Prop :=
   122|   ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (g : ℕ) (ν : ℤ) (s : ℕ), 0 < g →
   123|     dualLat E g (perLat E g ν s) ≤ twLat E (dualIdl E g ν) (idl E g 0 (-(ν + 1))) (s + 1)

[theorem] Formalism.FourierDecayAlt.P.scaledIdealNorm  (Formalism/HermitianCurvature/HermitianCurvatureProofs/PeriodLatticeFactsSplitOfGeneral.lean:122-159, dom=1)
   122| theorem scaledIdealNorm : Formalism.FourierDecayAlt.S6.NormIdl
        (declaration spans 37 lines)

[def] Formalism.FourierDecayAlt.S6.NormIdl  (Formalism/HermitianCurvature/PrimeToDifferent.lean:130-133, dom=1)
   130| def NormIdl : Prop :=
   131|   ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (g : ℕ) (k ν : ℤ), 0 < g →
   132|     √(FractionalIdeal.absNorm (idl E g k ν) : ℝ) = ((g : ℝ) ^ k * rd E ^ ν) ^ deg E

[theorem] Formalism.SA.P.sqrt_absNorm_le_prod  (Formalism/LatticeRigidity/HeightMinimum/SqrtAbsNormLeProd.lean:47-62, dom=2)
    47| theorem sqrt_absNorm_le_prod (b : FractionalIdeal (nonZeroDivisors (𝓞 E)) E) (hb : b ≠ 0)
    48|     (l : E) (hl : l ∈ b) (hl0 : l ≠ 0) :
    49|     √(FractionalIdeal.absNorm b : ℝ) ≤ ∏ w : InfinitePlace E, w l
        (declaration spans 15 lines)

[theorem] Formalism.L2.SG.Pf.conductor_inverse_different  (Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/UnitaryHaarProducts/CondAllPf.lean:7-8, dom=21)
     7| theorem conductor_inverse_different : Formalism.L2.SG.Pf.NcVal.CondAll := condAll_of_locTrDual LocTr.local_trace_duality

[def] Formalism.L2.SG.Pf.CondStd.LocTrDual  (Formalism/LocalToGlobal/SiegelLatticeTheory/HaarTransversals/UnitaryHaarProducts/CondStd.lean:117-122, dom=1)
   117| def LocTrDual : Prop :=
   118|   ∀ (F : Type) [Field F] [NumberField F] (v : HeightOneSpectrum (𝓞 F)) (x : Fv F v),
   119|     (∀ y ∈ v.adicCompletionIntegers F, ∀ q : F,
   120|         singleV F v (x * y) - algebraMap F (Af F) q ∈ Formalism.UG.intAd F → ∃ n : ℤ, Algebra.trace ℚ F q = n) ↔
   121|       Formalism.L2.SG.LocVol.dV v * x ∈ v.adicCompletionIntegers F
```

---

### 3. `res:A.3.16` (theorem, line 214) — Verdict: `EXACT`

**Title / label / origin / `\Lean`:** `[Duality theorem of linear programming]`, `\label{res:A.3.16}`, `\Origin{C}`, `\Lean{UpperTheory.exists_maxFlow_attained_and_isOptDual, Formalism.IncomingBounds.strongDuality}`. Title, label, `\Origin`, and `\Lean` match `label_index.tsv` and pre-Stage-D source identically.

#### Mathematical & caller verification
- **Stage D edit:** Extended $s_1, s_2 \ge 1$ to $s_1, s_2 \ge 0$ with the explicit convention "(with $\R^0=\{0\}$ and empty sums equal to $0$ when $s_1=0$ or $s_2=0$)" (line 215), and added the degenerate-dimension verification to the proof: "When $s_2=0$, (P) is feasible if and only if $\beta\ge 0$, in which case both optima are $0$ (attained at $\xi=0,\eta=0$), whereas if some $\beta_i<0$ then (D) is unbounded below; the case $s_1=0$ is dual." (line 228).
- **Soundness across all four cases of $(s_1, s_2)$:**
  - $s_1, s_2 \ge 1$: Classical LP weak duality `(a)`, strong duality `(b)`, and Farkas-lemma boundedness implication `(c)` (Schrijver Ch.~7, \S7.4, honestly marked citation from memory).
  - $s_2 = 0, s_1 \ge 1$: $A\xi = 0\in\R^{s_1}$, $\gamma^{\mathsf T}\xi = 0$, $\eta^{\mathsf T}A \ge \gamma^{\mathsf T}$ vacuous; so `(D)` is always feasible ($\eta\in\R_{\ge 0}^{s_1}$), while `(P)` is feasible iff $\beta \ge 0$. If $\beta\ge 0$, both optima are $0$ (attained at $\xi=0,\eta=0$) and `(a)`--`(c)` hold; if some $\beta_i < 0$, `(P)` is infeasible and `(D)` is unbounded below ($\eta = t e_i \implies \eta^{\mathsf T}\beta = t\beta_i \to -\infty$), so `(a)`--`(c)` hold vacuously.
  - $s_1 = 0, s_2 \ge 1$: Exact dual under $(A,\beta,\gamma,\xi,\eta) \mapsto (-A^{\mathsf T}, -\gamma, -\beta, \eta, \xi)$, swapping `(P)` with $-\text{(D)}$ and `(D)` with $-\text{(P)}$.
  - $s_1 = 0, s_2 = 0$: $\beta\ge 0$ and $\gamma\le 0$ hold vacuously, both `(P)` and `(D)` are feasible with unique point $0$ and objective $0$, so `(a)`--`(c)` hold and the proof sentence remains valid.
- **Lean & callers:** Matches both `UpperTheory.exists_maxFlow_attained_and_isOptDual` (for all $d \ge 1$, including $d=1$ where `oddLevels 1 = ∅` gives $s_1=1, s_2=0$) and `Formalism.IncomingBounds.strongDuality : LemmaFa` (for even $d \ge 2$, where `IsDualAll` follows from `IsDual` via parity in `P7_S4_b.tex:124-126`). Covers both callers `P7_S4_b.tex:119` (`res:P7.S4.R09.L1`~(a)) and `P7_S4_b.tex:1203` (`res:P7.S4.R11.L7`, valid for all $\mathsf n\ge 1$).

#### Verbatim `rhq.py` Evidence
```lean
[theorem] UpperTheory.exists_maxFlow_attained_and_isOptDual  (Development/AutomorphicArithmetic/OrbitLabellings/ExistsMaxFlowAttainedAndIsOptDual.lean:8-18, dom=1)
     8| theorem UpperTheory.exists_maxFlow_attained_and_isOptDual :
     9|     ∀ (l d : ℕ) [NeZero d], 3 ≤ l → ∀ D : ZMod d → ℝ, 0 ≤ D →
    10|     (∃ x, IsFlow l d D x ∧ flowVal d x = maxFlow l d D) ∧ ∃ sig, IsOptDual l d D sig
        (declaration spans 10 lines)

[theorem] Formalism.IncomingBounds.strongDuality  (Formalism/IncomingBounds/FlowDegreeBounds/MaxFlowValueAttained.lean:430-448, dom=3)
   430| theorem strongDuality : LemmaFa
        (declaration spans 18 lines)

[def] Formalism.IncomingBounds.LemmaFa  (Formalism/IncomingBounds/IncomingBound.lean:56-62, dom=1)
    56| def LemmaFa : Prop :=
    57|   ∀ (l d : ℕ) [NeZero d], 3 ≤ l → 2 ≤ d → Even d → ∀ D : ZMod d → ℝ, 0 ≤ D →
    58|     (∃ sig, IsDual l d sig ∧ IsDualAll l d sig ∧
    59|         Fnum l d D = ∑ s : ZMod d, D s * (gam l - sig s)) ∧
    60|       IsGreatest {t : ℝ | ∃ sig, IsDual l d sig ∧ t = ∑ s : ZMod d, D s * (gam l - sig s)}
    61|         (Fnum l d D)
```

No repairs needed in `P15_S3.tex`.

---

## CHANGED OR ADDED RESULTS

- **Changed or added by this referee:** none (`res:A.3.8`, `res:A.3.12`, `res:A.3.16` all verified `EXACT`; `P15_S3.tex` left unchanged).
- **Total Stage D changed or added results (Stage D + referee):**
  - `res:A.3.8`
  - `res:A.3.12`
  - `res:A.3.16`
