# Blind-Unfolding Referee Audit of Stage B (`review2`) Edits for `P5_S2_a`

Target file: `E:/Riemann Hypothesis/paper/tex/sections/P5_S2_a.tex`
Evidence file: `E:/Riemann Hypothesis/paper/tex/sections/P5_S2_a.evidence.md`
Blind unfolding notes (written prior to reading `P5_S2_a.tex`, `P5_S2_a.review2.md`, or `P5_S2_a.evidence.md`): `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_rev2_P5_S2_a/blind_lean_notes.md`
Integrity check: 0 deleted non-Ledger labels (all 18 labels `res:P5.S2.R01`--`res:P5.S2.R15.rem` intact), 0 lost `\Origin`/`\Lean` lines (17 `\Origin`, 17 `\Lean`).
Build command: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P5_S2_a.tex" --name P5_S2_a_rev2ref`
Build result: **OK, 26 pages**, **0 undefined control sequences**, **0 multiply defined labels**, **0 `"Missing character"` lines**, **0 non-ASCII characters**, **0 overfull boxes > 10pt** (max 9pt), **10 expected external undefined references**.

---

## STATEMENT AUDIT

Verdicts below describe the `review2` text **before** this referee pass's in-place repairs.

| Label | Environment | Pre-repair verdict | Severity | Summary |
|---|---|---|---|---|
| `res:P5.S2.R11` | `proposition` | `DEVIATION` | `minor` | All 9 Lean roots are mathematically true as printed, but `(a)` omitted the row-weight homogeneity clause `IsWeightBasis` present in `sSBasis`; the parenthetical phrasing conflated multiplicity entries $\gamma(\alpha,\beta)$ with row indices listed with multiplicity and left conjugate column heights $s_h=\abs{\{\beta:\nu_\beta\ge h\}}$ implicit; `R` appeared before quantification in the setup sentence and `(b)` omitted "commutative". Repaired in place to exact match. |
| `res:P5.S2.R15.rem` | `remark` | `EXACT` | `minor` (exposition) | Every mathematical claim and all 4 `\LeanRef` pointers (`factSqActMul`, `factSqStable`, `bridge_normFock_extremal_holds`, `factNormFockUnitary`) match Lean accurately. Applied minor precision polishes (explicit "image of $P(g^{\mathsf T}X)$", self-contained local-ring pivot step explaining why adding row $i$ to row $\gamma$ makes $M_{\gamma,\gamma}$ a unit when non-unit, fixing variable-introduction order for $c\in R_{\mathfrak m}$, and noting reversal of matrix products under row substitution). |

Counts: `results_audited = 2`, `exact = 1`, `deviations = 1`, `wrong = 0`, `not_checked = 0`, `blockers = 0`, `majors = 0`, `statements_corrected = 2`.

### Verbatim `rhq.py` evidence for `res:P5.S2.R11`

```text
[theorem] Formalism.GradedWeylDivisibility.leadInterlaced  (Formalism/GradedWeylDivisibility/FinalC.lean:36-36, dom=71)
    36| theorem leadInterlaced : LeadInterlaced
[def] Formalism.GradedWeylDivisibility.LeadInterlaced  (Formalism/GradedWeylDivisibility/StatementC.lean:135-138, dom=1)
   135| def LeadInterlaced : Prop :=
   136|   ∀ (B : Type) [CommRing B] [IsDomain B] (r n : ℕ) (ν : Fin n → ℕ) (f : MvPolynomial (Fin r × Fin n) B),
   137|     f ∈ dualWeyl B r n ν → f ≠ 0 → Interlaced ((colLex r n).degree f)
[theorem] Formalism.GradedWeylDivisibility.sSBasis  (Formalism/GradedWeylDivisibility/FinalD.lean:18-18, dom=3)
    18| theorem sSBasis : SSBasis
[def] Formalism.GradedWeylDivisibility.SSBasis  (Formalism/GradedWeylDivisibility/StatementD.lean:24-31, dom=1)
    24| def SSBasis : Prop :=
    25|   ∀ (R : Type) [CommRing R] [IsDomain R] (k n : ℕ) (ν : Fin n → ℕ),
    26|     ∃ b : ssIdx k n ν → MvPolynomial (Fin k × Fin n) R,
    27|       IsWeightBasis R k n ν b (fun m => rowWt m.1) ∧
    28|       ∀ m : ssIdx k n ν, (colLex k n).degree (b m) = m.1 ∧ (colLex k n).leadingCoeff (b m) = 1 ∧
    29|         ∃ (K : ℕ) (sz : Fin K → ℕ) (hsz : ∀ i, sz i ≤ n) (I : ∀ i, Fin (sz i) → Fin k),
    30|           shapeDeg sz = ν ∧ (∀ i, StrictMono (I i)) ∧ b m = bideterminant R sz hsz I
[def] Formalism.GradedWeylDivisibility.IsWeightBasis  (Formalism/GradedWeylDivisibility/StatementD.lean:14-17)
    14| def IsWeightBasis (R : Type*) [CommRing R] (k n : ℕ) (ν : Fin n → ℕ) {ι : Type*}
    15|     (b : ι → MvPolynomial (Fin k × Fin n) R) (μ : ι → (Fin k → ℕ)) : Prop :=
    16|   LinearIndependent R b ∧ Submodule.span R (Set.range b) = dualWeyl R k n ν ∧
    17|     ∀ i, IsWeightedHomogeneous (rowW k n) (b i) (μ i)
[theorem] Formalism.GradedWeylDivisibility.sSIdxFinite  (Formalism/GradedWeylDivisibility/FinalD.lean:17-17, dom=4)
    17| theorem sSIdxFinite : SSIdxFinite
[def] Formalism.GradedWeylDivisibility.SSIdxFinite  (Formalism/GradedWeylDivisibility/StatementD.lean:32-34, dom=1)
    32| def SSIdxFinite : Prop :=
    33|   ∀ (k n : ℕ) (ν : Fin n → ℕ), (ssIdx k n ν).Finite
[theorem] Formalism.L2.DIV.we_nabla_fg  (Formalism/LocalToGlobal/Columns/CoefficientsModP/WeTransposeWordTransposeWord.lean:205-210, dom=1)
   205| theorem we_nabla_fg (r n : ℕ) (ν : Fin n → ℕ) : (dualWeyl ℤ r n ν).FG
[theorem] Formalism.GradedWeylDivisibility.dualWeylMap  (Formalism/GradedWeylDivisibility/DualWeylDominanceOf.lean:39-39, dom=1)
    39| theorem dualWeylMap : DualWeylMap
[def] Formalism.GradedWeylDivisibility.DualWeylMap  (Formalism/GradedWeylDivisibility/StatementA.lean:124-128, dom=1)
   124| def DualWeylMap : Prop :=
   125|   ∀ (R S : Type) [CommRing R] [CommRing S] (φ : R →+* S) (r n : ℕ) (ν : Fin n → ℕ)
   126|     (f : MvPolynomial (Fin r × Fin n) R),
   127|     f ∈ dualWeyl R r n ν → map φ f ∈ dualWeyl S r n ν
[theorem] Formalism.GradedWeylDivisibility.dualWeylIntRat  (Formalism/GradedWeylDivisibility/DualWeylDominanceOf.lean:40-40, dom=4)
    40| theorem dualWeylIntRat : DualWeylIntRat
[def] Formalism.GradedWeylDivisibility.DualWeylIntRat  (Formalism/GradedWeylDivisibility/StatementA.lean:129-132, dom=1)
   129| def DualWeylIntRat : Prop :=
   130|   ∀ (r n : ℕ) (ν : Fin n → ℕ) (f : MvPolynomial (Fin r × Fin n) ℤ),
   131|     f ∈ dualWeyl ℤ r n ν ↔ map (Int.castRingHom ℚ) f ∈ dualWeyl ℚ r n ν
[theorem] Formalism.GradedWeylDivisibility.weylLeDual  (Formalism/GradedWeylDivisibility/DualWeylDominanceOf.lean:41-48, dom=1)
    41| theorem weylLeDual : WeylLeDual
[def] Formalism.GradedWeylDivisibility.WeylLeDual  (Formalism/GradedWeylDivisibility/StatementA.lean:133-136, dom=1)
   133| def WeylLeDual : Prop :=
   134|   ∀ (R : Type) [CommRing R] (r n : ℕ) (hn : n ≤ r) (ν : Fin n → ℕ), Antitone ν →
   135|     weyl R r n hn ν ≤ dualWeyl R r n ν
[theorem] Formalism.GradedWeylDivisibility.weylEqNablaQ  (Formalism/GradedWeylDivisibility/FinalB.lean:24-25, dom=2)
    24| theorem weylEqNablaQ : WeylEqNablaQ
[def] Formalism.GradedWeylDivisibility.WeylEqNablaQ  (Formalism/GradedWeylDivisibility/StatementB.lean:58-60, dom=1)
    58| def WeylEqNablaQ : Prop :=
    59|   ∀ (r n : ℕ) (hn : n ≤ r) (ν : Fin n → ℕ), Antitone ν → weyl ℚ r n hn ν = dualWeyl ℚ r n ν
[theorem] Formalism.L2.DIV.we_span_weyl  (Formalism/LocalToGlobal/Columns/CoefficientsModP/WeTransposeWordTransposeWord.lean:211-220, dom=1)
   211| theorem we_span_weyl (hν : Antitone ν) :
   212|     Submodule.span ℚ (((weyl ℤ r n hn ν).map (intQ r n) : Submodule ℤ _) : Set (MvPolynomial (Fin r × Fin n) ℚ)) =
   213|       dualWeyl ℚ r n ν
```

### Verbatim `rhq.py` evidence for `res:P5.S2.R15.rem`

```text
[def] Formalism.BasicNotions.FactSqActMul  (Formalism/LocalRingCardinality/DataCoeff.lean:100-103)
   100| def FactSqActMul : Prop := ∀ (R : Type) [CommRing R] (N : ℕ) (lam : DomWeight N)
   101|   (g h : GL (Fin N) R) (f : MvPolynomial (Fin N × Fin N) R),
   102|   sqAct R N lam (g * h) f = sqAct R N lam g (sqAct R N lam h f) ∧
   103|   roundAct R N lam (g * h) f = roundAct R N lam g (roundAct R N lam h f)
[def] Formalism.BasicNotions.FactSqStable  (Formalism/LocalRingCardinality/DataCoeff.lean:105-108)
   105| def FactSqStable : Prop := ∀ (R : Type) [CommRing R] (N : ℕ) (lam : DomWeight N)
   106|   (g : GL (Fin N) R),
   107|   (∀ f ∈ nablaSq R N lam, sqAct R N lam g f ∈ nablaSq R N lam) ∧
   108|   (∀ f ∈ delSq R N lam, sqAct R N lam g f ∈ delSq R N lam)
[def] Formalism.BasicNotions.bridge_normFock_extremal  (Formalism/LocalRingCardinality/DataCoeff.lean:118-119)
   118| def bridge_normFock_extremal : Prop := ∀ (N : ℕ) (lam : DomWeight N),
   119|   normFock lam (extremal ℂ N lam) (extremal ℂ N lam) = 1
[def] Formalism.BasicNotions.FactNormFockUnitary  (Formalism/LocalRingCardinality/DataCoeff.lean:121-124)
   121| def FactNormFockUnitary : Prop := ∀ (N : ℕ) (lam : DomWeight N) (g : GL (Fin N) ℂ),
   122|   (g : Matrix (Fin N) (Fin N) ℂ) ∈ Matrix.unitaryGroup (Fin N) ℂ →
   123|   ∀ f h : MvPolynomial (Fin N × Fin N) ℂ,
   124|     normFock lam (roundAct ℂ N lam g f) (roundAct ℂ N lam g h) = normFock lam f h
[lemma] Formalism.UG.P.wlocal_eval_rowGen  (Formalism/SatakeDualWeyl/AdelicIwasawaHecke/Wlocal.lean:56-57)
    56| lemma wlocal_eval_rowGen {r n : ℕ} (a b : Fin r) (c : R) (f : MvPolynomial (Fin r × Fin n) R) :
    57|     Polynomial.eval (C c) (rowGen R b a f) = rowAct R (wlocal_E a b c) f := by
[theorem] Formalism.UG.P.wlocal_global  (Formalism/SatakeDualWeyl/AdelicIwasawaHecke/Wlocal.lean:539-570)
   539| theorem wlocal_global : Formalism.UG.WeylGLStable := by
   540|   intro R _ r n hn ν g f hf
   541|   obtain ⟨J, hJdef⟩ : ∃ J : Ideal R,
   542|       J = Submodule.comap (LinearMap.toSpanSingleton R _ (dwAct R r n g f)) (weyl R r n hn ν) := ⟨_, rfl⟩
[lemma] Formalism.GradedWeylDivisibility.LFocks_subAdj  (Formalism/GradedWeylDivisibility/FockSpaceTableaux/FockSubAdj.lean:10-12)
    10| lemma LFocks_subAdj {σ : Type*} [Fintype σ] [DecidableEq σ] (U : Matrix σ σ ℂ)
    11|     (f g : MvPolynomial σ ℂ) :
    12|     fockF (sub U f) g = fockF f (sub U.conjTranspose g) := by
```

---

## PROOF REVIEW

### 1. `res:P5.S2.R11` (`Origin C`, lines 422--437 of `P5_S2_a.tex`)

- **Statement fixes applied:**
  1. Added `Over any commutative ring $R$,` before defining $\Delta_I \in R[Z_{\alpha,\beta}]$ so $R$ is in scope before part `(a)`.
  2. Tightened the parenthetical tableau equivalence for interlaced $\gamma$: clarified that for each column $\beta$, listing every row index $\alpha\in\{1,\dots,\mathsf r\}$ with multiplicity $\gamma(\alpha,\beta)$ in non-decreasing order gives $x^{(\beta)}_1\le\dots\le x^{(\beta)}_{\nu_\beta}$ with $x^{(\beta)}_q<x^{(\beta+1)}_q$ ($1\le q\le\nu_{\beta+1}$, $1\le\beta<\mathsf n$), and explicitly defined the conjugate column heights $s_h=\abs{\{\beta:\nu_\beta\ge h\}}$ ($1\le h\le K$, with $K=\nu_1$ if $\mathsf n>0$ and $K=0$ if $\mathsf n=0$) and columns $I^{(h)}=(x^{(1)}_h,\dots,x^{(s_h)}_h)$ giving the canonical semistandard bideterminant $b_\gamma=\prod_{h=1}^K\Delta_{I^{(h)}}$.
  3. Added the missing `IsWeightBasis` conjunct from `sSBasis` to `(a)`: each $b_\gamma$ is homogeneous of row multidegree $\bigl(\sum_{\beta=1}^{\mathsf n}\gamma(\alpha,\beta)\bigr)_{1\le\alpha\le\mathsf r}$.
  4. Specified "homomorphism $\phi\colon R\to S$ of commutative rings" and "the induced coefficientwise map" in `(b)`.
- **Proof fixes applied:**
  1. In `(a)`, explicitly derived finiteness of the interlaced index set from $0\le\gamma(\alpha,\beta)\le\nu_\beta$, deduced `leadInterlaced` from the triangular bideterminant basis of `\cref{res:A.8.5}`~(i), and closed the bridge to the *canonical* semistandard bideterminants $(b_\gamma)$ by verifying membership in $\nabla_R$, row multidegree, column-lexicographic leading term $1\cdot Z^\gamma$ (via the least $\epsilon$ with $\sigma(\epsilon)\ne\epsilon$ in each $\Delta_{I^{(h)}}$, matching `MinorExpLt.lean`), linear independence, and spanning by finite $<_{\mathrm{col\text{-}lex}}$-reduction on monomials of column multidegree $\nu$ (matching `SSBasis.lean`).
  2. In `(b)`, noted that injectivity of $\Z\hookrightarrow\Q$ reflects both column homogeneity and the equations $\mathrm{coladd}_{l,s}(P)=P$ (matching `DualWeylIntRat.lean`).
  3. In `(c)`, explicitly noted $\pos{\nu_s-\nu_{s+1}}=\nu_s-\nu_{s+1}$ from monotonicity of $\nu$, non-vanishing $\mathrm{hw}_\nu(E_0)=1\ne0$ for $E_0=(\delta_{\alpha,\beta})$, closure of $\Delta_\Q$ under the $\mathfrak{gl}_{\mathsf r,\Q}$-derivations $E_{\alpha,\beta}^{(1)}$, and irreducibility of $\nabla_\Q$ as a $\mathfrak{gl}_{\mathsf r,\Q}$-module (equivalently $\GL_{\mathsf r,\Q}$-module; trivially $1$-dimensional when $\mathsf r=\mathsf n=0$).

### 2. `res:P5.S2.R15.rem` (lines 569--571 of `P5_S2_a.tex`)

- All four parts of the remark (multiplicativity of $\cdot_\lambda$ and $\star_\lambda$, $\nabla_R$ and $\Delta_R$ stability via conductor-ideal localisation and local-ring Gaussian elimination with unified `rowgen` evaluation, $\langle\mathrm{hw}_\lambda,\mathrm{hw}_\lambda\rangle_\lambda=1$, and $\U(N)$-invariance of $\langle\cdot,\cdot\rangle_\lambda$ under $\star_\lambda$ via `LFocks_subAdj`/`fockRowAdj` with $g^{-1}(g^{-1})^\ast=I_N$) were independently verified line-by-line against `DataCoeff.lean`, `RankBoundMonotoneInDimension.lean`, `Wlocal.lean`, `FockSubAdj.lean`, and `FockRowAdj.lean` and found completely sound.
- Applied minor exposition polishes in place: wrote "membership of the image of $P(g^{\mathsf T}X)$ in $\Delta_{R_{\mathfrak m}}(N;\lambda)$", made the local-ring pivot step self-contained (explaining $(M^{-1}M)_{\gamma,\gamma}=1$ with $(M^{-1})_{\gamma,i}=0$ for $i<\gamma$, and why adding row $i$ to row $\gamma$ when $M_{\gamma,\gamma}$ is a non-unit makes the $(\gamma,\gamma)$-entry a unit without altering columns $1,\dots,\gamma-1$), placed `and $c\in R_{\mathfrak m}$` before the parenthetical referencing $c=\zeta-1$, and noted that row substitution reverses matrix products so stability under elementary factors implies stability under $\GL_N(R_{\mathfrak m})$.

---

## CHANGED OR ADDED RESULTS

res:P5.S2.R11
res:P5.S2.R15.rem
