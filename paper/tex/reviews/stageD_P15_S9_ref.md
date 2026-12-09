# Separate Referee Report of Stage D Edits in `P15_S9` (Appendix A.9)

- **Blind Lean notes:** `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_stageD_P15_S9/blind_lean_notes.md` (generated via `rhq.py sig`/`src` strictly prior to reading `stageD_P15_S9.md`, `P15_S9.tex`, or `P15_S9.evidence.md` for all listed `\Lean` roots; `res:A.9.25`'s `\Lean` declarations sit outside `\end{theorem}` and were appended transparently once located).
- **Structural & guard check (`build/before_stageD/P15_S9.tex` vs pre-referee and post-referee `sections/P15_S9.tex`, and `label_index.tsv`):**
  - All `30` existing labels (`res:A.9.1`--`res:A.9.30`), environment kinds (`theorem` / `proposition`), `\Origin{...}` tags, and `\Lean{...}` lines: **exact match** to `before_stageD/P15_S9.tex` and `label_index.tsv`; `0` moved entries, `0` lost labels/`\Origin`/`\Lean` lines.
  - Both newly added entries (`res:A.9.31`, `res:A.9.32`) were appended strictly at the end of `P15_S9.tex` (before `\endgroup`), neither collides with `label_index.tsv`, and both carry `\Origin{C}` and verified `\Lean{...}` lines.
  - Stage D diff (`scratch_ref_stageD_P15_S9/stageD_diff.patch`) touched strictly the 13 listed entries (`res:A.9.2`, `res:A.9.8`, `res:A.9.11`, `res:A.9.16`, `res:A.9.17`, `res:A.9.18`, `res:A.9.23`, `res:A.9.24`, `res:A.9.25`, `res:A.9.28`, `res:A.9.30`, `res:A.9.31`, `res:A.9.32`); all 19 other existing entries (`res:A.9.1`, `A.9.3`--`A.9.7`, `A.9.9`, `A.9.10`, `A.9.12`--`A.9.15`, `A.9.19`--`A.9.22`, `A.9.26`, `A.9.27`, `A.9.29`) are byte-for-byte unchanged.
  - Non-ASCII check: `0` non-ASCII characters in any of the 13 Stage D entries or referee edits (the sole non-ASCII character in `P15_S9.tex` is a pre-existing `é` on line 36 in untouched `res:A.9.3`).
- **Scope audited:** `13` modified or newly appended entries (`res:A.9.2`, `res:A.9.8`, `res:A.9.11`, `res:A.9.16`, `res:A.9.17`, `res:A.9.18`, `res:A.9.23`, `res:A.9.24`, `res:A.9.25`, `res:A.9.28`, `res:A.9.30`, `res:A.9.31`, `res:A.9.32`).
- **Pre-repair verdict summary:** `11` `EXACT`, `1` `DEVIATION` (`res:A.9.8`), `1` `WRONG` (`res:A.9.30`), `0` `NOT CHECKED`; `2` statements corrected in place (`res:A.9.8`, `res:A.9.30`).
- **Compilation (`P15_S9_stDref`):** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P15_S9.tex" --name P15_S9_stDref` -> `OK`, `24` pages, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character:"` lines in `main.log`, `0` overfull boxes `> 10pt` (`max 0pt`), `63` expected cross-section undefined references.

---

## STATEMENT AUDIT

### 1. `res:A.9.2` (theorem, line 18) — Verdict: `EXACT`

**Metadata:** `[Serre, Chow, formal functions, existence, GAGA, Snapper, Kleiman]`, `\label{res:A.9.2}`, `\Origin{C}`, `\Lean{PositivityTheory.FormalThickening.formalAlgebraisation, GlobalTheory.Published.FormalAlgebraisation, GroundTheory.Arith.SchemeCoh.finite_H_of_isProper, GlobalTheory.Published.SerreHolomorphicSections, GlobalTheory.Published.serreHolomorphicSections_holds, GlobalTheory.T.nefLineBundleNumericalTheorems_proof}`. Preserved intact.

- **Stage D edit (lines 22, 27):** Extended `(d)` from projective to proper $Y/\C$ (and smooth proper $Y/\C$) and cited *SGA 1* (Exp. XII, §4, Thm. 4.4) alongside Serre (1956, Thm. 1).
- **Verification:** Coherent-sheaf equivalence and cohomology comparison for proper $Y/\C$ are classical GAGA (*SGA 1* Exp. XII §4, Thm. 4.4 / Thm. 4.2); `SerreHolomorphicSections` proves smooth projective global-section bijectivity and `GlobalTheory.CompanionTheory.Gaga.gagaSections` proves smooth proper line-bundle section surjectivity (`GagaSections`). Parts `(a)`, `(b)`, `(c)`, `(e)` verified against `finite_H_of_isProper`, `FormalAlgebraisation.Morphisms`/`Schemes`, and `NefNumerics`. No repairs needed.

#### Verbatim `rhq.py` Evidence
```lean
[def] GlobalTheory.Published.SerreHolomorphicSections  (Development/AbelianVarietyTheory/PublishedTheorems/Divisors₂/SerreHolomorphicSections.lean:15-20, dom=1)
    15| def SerreHolomorphicSections : Prop :=
    16|   ∀ (Y : Scheme.{0}) (p : Y ⟶ Sp ℂ) (D : ℕ), SmoothOfRelativeDimension D p → IsProjOver p →
    17|     ∀ (R : AnRead p (RingHom.id ℂ) D) (B : LB Y), B.IsLB →
    18|       Function.Bijective fun s : B.Sec =>
    19|         (⟨secVal p (RingHom.id ℂ) s, R.secVal_mem_holSec s⟩ : R.holSec B)

[def] GlobalTheory.CompanionTheory.Ar.Flat.GagaSections  (Development/AutomorphicSpectrum/PublishedTheorems/Geometry₂/GagaSections.lean:10-18, dom=1)
    10| def GagaSections : Prop :=
    11|   ∀ (X : Scheme.{0}) (s : X ⟶ Sp ℂ), IsProper s → Smooth s → ∀ (L : LB X), L.IsLB →
    12|     ∀ h : L.ι → (Sp ℂ ⟶ X) → ℂ,
    13|       (∀ (i : L.ι) (m : ℕ) (B : Set (Fin m → ℂ)) (y : (Fin m → ℂ) → (Sp ℂ ⟶ X)), IsOpen B → IsHolTo B y →
    14|         (∀ b ∈ B, y b ≫ s = 𝟙 _ ∧ ⊤ ≤ y b ⁻¹ᵁ L.U i) → DifferentiableOn ℂ (fun b => h i (y b)) B) →
    15|       (∀ (i j : L.ι) (x : Sp ℂ ⟶ X), x ≫ s = 𝟙 _ → ⊤ ≤ x ⁻¹ᵁ (L.U i ⊓ L.U j) →
    16|         h i x = valAt' x (L.U i ⊓ L.U j) (L.g i j).val * h j x) →
    17|       ∃ σ : L.Sec, ∀ (i : L.ι) (x : Sp ℂ ⟶ X), x ≫ s = 𝟙 _ → ⊤ ≤ x ⁻¹ᵁ L.U i → valAt' x (L.U i) (σ.f i) = h i x

[theorem] GlobalTheory.CompanionTheory.Gaga.gagaSections  (Development/AutomorphicSpectrum/Proofs/GlobalProofs/GagaSections.lean:104-139, dom=48)
   104| theorem gagaSections : GlobalTheory.CompanionTheory.Ar.Flat.GagaSections
```

---

### 2. `res:A.9.8` (theorem, line 98) — Verdict: `DEVIATION` (repaired in place)

**Metadata:** `[Mumford uniformisation, toroidal compactifications, log KS, key formula]`, `\label{res:A.9.8}`, `\Origin{R}`, `\Lean{GlobalTheory.Published.ToroidalCharts, ..., GlobalTheory.KeyTop.exists_keyRule_charHalf}`. Preserved intact.

- **Stage D edit (line 100):** Added `\cref{res:A.9.29}` identifying the fine moduli scheme $\mathcal A_{g,1,l}/\mathcal R_l$ (pairing $\zeta_l^2$, matching the odd-$l$ fibre over $\zeta\mapsto\zeta_l^2$ in `res:A.9.29`). That cross-reference is valid.
- **Pre-repair deviation found in `(b)` (line 100):** Part `(b)` described the polarisation function $\varphi$ as `convex piecewise-linear \varphi`. Both Lean's `GlobalTheory.PolFan.IsPolFanOn` (`superadd : evalR φ B + evalR φ B' ≤ evalR φ (B + B')`) and `res:A.9.30`~(iii) (`superadditive`, $\varphi \le \ell_\sigma$) / `P9_S4_b.tex:9` use **superadditive (concave / upper-convex)** positively homogeneous functions (Faltings--Chai Ch. V Def. 5.1 calls upper-convex functions "convex", opposite to standard real-analysis convexity). Leaving unqualified `convex` in `(b)` conflicts directly with `res:A.9.30`~(iii) in the same file.
- **Repair applied in place (`P15_S9.tex`, line 100):** Replaced `convex piecewise-linear $\varphi$` with `superadditive (upper-convex) piecewise-linear $\varphi$`. All other clauses of `(a)`--`(d)` verified against `Mum.has_of_base`, `SiegelToroidalIntegral`, `SiegelToroidalPolCharts`, `ToroidalForFanKS`, and `KeyTop.exists_keyRule_charHalf`.

#### Verbatim `rhq.py` Evidence
```lean
[structure] GlobalTheory.PolFan.IsPolFanOn  (Development/AbelianVarietyTheory/Definitions/AutomorphicMembership/SumMulEqZeroOfSumToReal.lean:405-423, dom=1)
   405| structure IsPolFanOn : Prop where
   406| 
   407|   homog : ∀ B ∈ psdCone bar X, ∀ t : ℝ, 0 ≤ t → evalR φ (t • B) = t * evalR φ B
   408| 
   409|   superadd : ∀ B ∈ psdCone bar X, ∀ B' ∈ psdCone bar X, evalR φ B + evalR φ B' ≤ evalR φ (B + B')
   410| 
   411|   integral : ∀ β ∈ balForms bar X, (∀ y, 0 ≤ β y y) → ∃ n : ℤ, φ.evalZ β = n
   412| 
   413|   pos : ∀ β ∈ balForms bar X, (∀ y, 0 ≤ β y y) → β ≠ 0 → 0 < φ.evalZ β

[def] GlobalTheory.Published.SiegelToroidalPolCharts  (Development/AbelianVarietyTheory/PublishedTheorems/Divisors₂/SiegelToroidalPolCharts.lean:13-23, dom=1)
    13| def SiegelToroidalPolCharts : Prop :=
    14|   ∀ g : ℕ, 1 ≤ g → ∀ φ : InvFun ℤ, IsPolFan id g φ → NoSelfInt id g φ → ∀ n : ℕ, 3 ≤ n → Odd n →
    15|     ∃ (F : SFam g n (zetaAway n)) (S : Scheme.{0}) (s : S ⟶ Sp (cycAway n)) (j : F.X ⟶ S) (_ : IsOpenImmersion j)
    16|       (G : Over S) (_ : GrpObj G) (e : F.univ.A.left ⟶ G.left) (BD : EffCartierData S) (d N : ℕ),
    17|       IsProjOver s ∧ SmoothOfRelativeDimension (g * (g + 1) / 2) s ∧ j ≫ s = F.s ∧
    18|       (∀ x : S, x ∈ closure (Set.range j ∩ s ⁻¹' {s x})) ∧
    19|       IsSemiAbelian G ∧ SmoothOfRelativeDimension g G.hom ∧ IsGrpPullback F.univ.A G j e ∧ abLocus G = Set.range j ∧
    20|       1 ≤ d ∧ (∀ x : S, GlobalTheory.PolDeg.HasPolChart F s j e φ BD d x) ∧
    21|       1 ≤ N ∧ IsGenerated (lbPow (hodge G g) N) ∧
    22|       ∃ k : ℕ, IsAmpleLB (CechPic.tens (lbPow (hodge G g) (N * k)) (CechPic.dual BD.lb))
```

---

### 3. `res:A.9.11` (theorem, line 131) — Verdict: `EXACT`

**Metadata:** `[Hodge--Tate sequence over $\cO_C$ and integral orthogonality]`, `\label{res:A.9.11}`, `\Origin{R}`, `\Lean{UpperTheory.Lit.farguesExact, GlobalTheory.CompanionTheory.Ar.HT.FarguesHodgeTate, GlobalTheory.CompanionTheory.Ar.HT.hodge_tate_cokernel_sharp}`. Preserved intact.

- **Stage D edit (line 132):** Clarified that $v$ is a "multiplicative non-archimedean absolute value", matching `v : Valuation C NNReal` (`v(p) < 1`, `v(κ)^(p-1) ≤ v(p)`).
- **Verification:** Exact match to `HodgeTateCokerSharp` (sharp annihilator $v(\kappa)^{p-1} \le v(p)$ for all primes $p$, including $p=2$ where $v(4)=v(2)^2<v(2)$), `FarguesHodgeTate`, and `FarguesExact`. No repairs needed.

#### Verbatim `rhq.py` Evidence
```lean
[def] GlobalTheory.CompanionTheory.Ar.HT.HodgeTateCokerSharp  (Development/AutomorphicSpectrum/Statements/GeometryStatements/HodgeTateCokerSharp.lean:10-16, dom=1)
    10| def HodgeTateCokerSharp : Prop :=
    11|   ∀ (p : ℕ) [Fact p.Prime] (C : Type) [Field C] [IsAlgClosed C] [CharZero C] (v : Valuation C NNReal)
    12|     (O : Type) [CommRing O] [Algebra O C] [Algebra ℤ_[p] O], v.Integers O → v (p : C) < 1 →
    13|     IsAdicComplete (Ideal.span {(p : O)}) O → ∀ G : PDivGroup p O,
    14|     ∀ κ : O, v (algebraMap O C κ) ^ (p - 1) ≤ v (p : C) →
    15|       ∀ w : G.dual.omega, κ • w ∈ LinearMap.range (hodgeTateLinear G)

[def] GlobalTheory.CompanionTheory.Ar.HT.FarguesExact  (Development/AutomorphicSpectrum/PublishedTheorems/Algebra₂/FarguesExact.lean:10-19, dom=1)
    10| def FarguesExact : Prop :=
    11|   ∀ (p : ℕ) [Fact p.Prime] (C : Type) [Field C] [IsAlgClosed C] [CharZero C] (v : Valuation C NNReal)
    12|     (O : Type) [CommRing O] [Algebra O C] [Algebra ℤ_[p] O], v.Integers O → v (p : C) < 1 →
    13|     IsAdicComplete (Ideal.span {(p : O)}) O → ∀ G : PDivGroup p O,
    14|     ∀ (ζ : ℕ → O) (h0 : ζ 0 = 1) (h : ∀ n, ζ (n + 1) ^ p = ζ n), ζ 1 ≠ 1 →
    15|       ∀ B : O ⊗[ℤ_[p]] G.Tate →ₗ[O] O ⊗[ℤ_[p]] G.dual.Tate →ₗ[O] O,
    16|         (∀ (x : G.Tate) (χ : G.dual.Tate), ∃ a : ℤ_[p], pairing G O x χ = a • muTate O ζ h0 h ∧
    17|           B (1 ⊗ₜ x) (1 ⊗ₜ χ) = algebraMap ℤ_[p] O a) →
    18|         ∀ x, hodgeTateLinear G x = 0 ↔ ∀ y, dlogLinear G y = 0 → B x y = 0
```

---

### 4. `res:A.9.16` (theorem, line 185) — Verdict: `EXACT`

**Metadata:** `[Valuative criterion of properness]`, `\label{res:A.9.16}`, `\Origin{C}`, `\Lean{RootFieldNumerics.RF.pointEx}`. Preserved intact.

- **Stage D edit (line 188):** Fixed a genuine mathematical bug in `(b)`: required fixing the extension $\operatorname{Spec} V \to S$ and stated uniqueness of the centre compatible with $\operatorname{Spec} V \to S$ (and absolute uniqueness on $X$ when $S$ is separated over $\operatorname{Spec}\Z$).
- **Verification:** For any separated scheme $S$, the equalizer of two morphisms $\operatorname{Spec}V\to S$ agreeing on the generic point $\operatorname{Spec}\kappa(X)$ is a closed subscheme of the integral scheme $\operatorname{Spec}V$ containing the generic point, hence equals $\operatorname{Spec}V$ (without requiring $S\to\operatorname{Spec}\Z$ to be of finite type); thus every centre's induced morphism $\operatorname{Spec}V\to X$ is automatically an $S$-morphism when $S/\Z$ is separated. Hartshorne Ch. II Thms. 4.3, 4.7 and Ex. 4.5 verified. Matches `RootFieldNumerics.RF.pointEx` (line 308: `existsUnique_valuationRing_lift`). No repairs needed.

#### Verbatim `rhq.py` Evidence
```lean
[theorem] RootFieldNumerics.RF.pointEx  (Development/WeilBound/CoreStatements/FlagImmersions/ExistsLiftGenFibre.lean:253-333, dom=18)
   253| theorem pointEx : PointEx
        (declaration spans 80 lines)
```

---

### 5. `res:A.9.17` (theorem, line 196) — Verdict: `EXACT`

**Metadata:** `[Primitive elements, integral closure, Nagata rings, lengths, isolated points]`, `\label{res:A.9.17}`, `\Origin{C}`, `\Lean{(none: cited from the literature at the places of use)}`. Preserved intact.

- **Stage D edit (lines 199, 206):** Broadened `(c)` to include fields, $\Z$, char-$0$ Dedekind domains, and complete Noetherian local rings (in particular complete DVRs) as Nagata rings closed under finitely generated algebras and localisations (resolving caller `P13_S4_c.tex:183`), and corrected the proof reference from Matsumura *Commutative Ring Theory* §33 (wrong book/section) to Matsumura *Commutative Algebra* Ch. 12 §31 Thm. 72.
- **Verification:** Every part `(a)`--`(f)` is classically true and complete: char-$0$ Dedekind domains are Nagata (quotients by nonzero primes are fields; finite extensions of fraction field are separable); complete Noetherian local rings are Nagata; finitely generated algebras and localisations of Nagata rings are Nagata (Matsumura *Commutative Algebra*, Ch. 12, §31, (31.H) Thm. 72); `(d)` holds for arbitrary (not necessarily Noetherian) local $A$ and finite $A$-algebra $B$. No repairs needed.

---

### 6. `res:A.9.18` (theorem, line 210) — Verdict: `EXACT`

**Metadata:** `[Height-one localisations and the Gauss valuation]`, `\label{res:A.9.18}`, `\Origin{C}`, `\Lean{PositivityTheory.HtPt.Gc.test_incl, GlobalTheory.isIntegral_of_forall_mem_discreteValuationSubring}`. Preserved intact.

- **Stage D edit (line 213):** Appended the power-series Gauss valuation clause for $O[[X]]_{(\varpi)}$ and its $\varpi$-adic completion to `(c)` (resolving caller `P13_S4_i.tex:227`).
- **Verification:** Since $O$ is a DVR with uniformiser $\varpi$, $O[[X]]$ is a 2-dim regular local ring (hence Noetherian normal), $O[[X]]/(\varpi) \cong (O/\varpi)[[X]]$ is a domain so $\varpi O[[X]]$ is a height-1 prime, $O[[X]]_{(\varpi)}$ and its $\varpi$-adic completion are DVRs with uniformiser $\varpi$ in which $X\notin\varpi O[[X]]$ is a unit, and for every nonzero $\sum_{n\ge0}c_n X^n\in O[[X]]$ we have $v(c_n)\in\N\cup\{\infty\}$ with at least one finite value so $m=\min_n v(c_n)\in\N$ is attained and $v'(\sum c_n X^n)=m$. Parts `(a)`--`(b)` match `PositivityTheory.HtPt.Gc.test_incl` and `GlobalTheory.isIntegral_of_forall_mem_discreteValuationSubring`; `(c)` matches `GlobalTheory.T.exists_gaussPoint'`. No repairs needed.

#### Verbatim `rhq.py` Evidence
```lean
[theorem] PositivityTheory.HtPt.Gc.test_incl  (Development/WeilBound/CoreStatements/HodgeTatePoints/GcIncl.lean:26-97, dom=1)
    26| theorem test_incl : ∀ (A K : Type) [CommRing A] [IsDomain A] [IsNoetherianRing A] [IsIntegrallyClosed A] [Field K] [Algebra A K] [IsFractionRing A K] (Ω : Type) [AddCommGroup Ω] [Module K Ω] [Module A Ω] [IsScalarTower A K Ω] (M : Submodule A Ω) (x : Ω), M.IsLattice K → Module.Projective A M → (∀ 𝔮 : Ideal A, 𝔮.IsPrime → 𝔮.height = 1 → ∃ s : A, s ∉ 𝔮 ∧ s • x ∈ M) → x ∈ M

[theorem] GlobalTheory.isIntegral_of_forall_mem_discreteValuationSubring  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/IsIntegralOfForallMemDiscreteValuationSubring.lean:8-25, dom=1)
     8| theorem isIntegral_of_forall_mem_discreteValuationSubring : ∀ (S K : Type) [CommRing S] [IsDomain S] [IsNoetherianRing S] [Field K] [Algebra S K] [IsFractionRing S K] (t : K), (∀ V : ValuationSubring K, IsDiscreteValuationRing V → (∀ s : S, algebraMap S K s ∈ V) → t ∈ V) → IsIntegral S t

[theorem] GlobalTheory.T.exists_gaussPoint'  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/ExistsGaussPointStatement.lean:6-8, dom=7)
     6| theorem _root_.GlobalTheory.T.exists_gaussPoint' : ∀ (T : CDVR) (ϖ : T.V), Irreducible ϖ → ∃ (T' : CDVR) (ev : PowerSeries T.V →+* T'.V) (i : T.Fr →+* T'.Fr), Function.Injective ev ∧ IsUnit (ev PowerSeries.X) ∧ (∀ s, ev (PowerSeries.C ϖ) ∣ ev s → PowerSeries.C ϖ ∣ s) ∧ (∀ a, i (algebraMap T.V T.Fr a) = algebraMap T'.V T'.Fr (ev (PowerSeries.C a))) ∧ ∀ x, vV T'.V (i x) = vV T.V x
```

---

### 7. `res:A.9.23` (theorem, line 261) — Verdict: `EXACT`

**Metadata:** `[Local structure of smooth morphisms; formal \'etaleness]`, `\label{res:A.9.23}`, `\Origin{C}`, `\Lean{(none: cited from the literature at the places of use)}`. Preserved intact.

- **Stage D edit (lines 263, 267):** Added `smooth implies formally smooth` alongside `étale implies formally étale` in `(b)` and proof (resolving caller `P13_S4_j.tex:319`).
- **Verification:** Both `(a)` (standard étale local structure of smooth morphisms, EGA IV$_4$ §17 / BLR §2.2) and `(b)` (smooth $\implies$ formally smooth, étale $\implies$ formally étale against nilpotent ideals) are classically exact. No repairs needed.

---

### 8. `res:A.9.24` (theorem, line 271) — Verdict: `EXACT`

**Metadata:** `[Fulton's intersection theory: projection formula, Snapper numbers, pseudo-divisors, Whitney sum]`, `\label{res:A.9.24}`, `\Origin{C}`, `\Lean{GroundTheory.Heights₂.Heights.ForSecondHalf.projDeg_all}`. Preserved intact.

- **Stage D edit (line 275):** Replaced the ill-typed support `$|\alpha|$` of a cycle class with a cycle class $\alpha$ on a closed subscheme $W\subseteq X$ in $A_*(|D|\cap|D'|\cap W)$, clarified $\mathcal S = \operatorname{Spec}O$ for a DVR $O$, and added $k\ge0$.
- **Verification:** All four parts `(a)`--`(d)` match Fulton §§1.4, 2.4, 2.5, 3.2, 18.3, 20.1 exactly; `(a)` matches `GroundTheory.Heights₂.Heights.ForSecondHalf.projDeg_all` (`ProjDegStatement`). No repairs needed.

#### Verbatim `rhq.py` Evidence
```lean
[theorem] GroundTheory.Heights₂.Heights.ForSecondHalf.projDeg_all  (GroundTheory/HeightsAndTheta/Heights/SemipositiveHeights/SemilocResidueDegOfFibreIncomp.lean:33-44, dom=1)
    33| theorem projDeg_all :
    34|     ∀ (F : Type) [Field F] (K : Type) [Fintype K] (ι : K → Type) [∀ k, Fintype (ι k)]
    35|       (K' : Type) [Fintype K'] (ι' : K' → Type) [∀ k, Fintype (ι' k)],
    36|       ReciprocityTheory.ChartRestriction.G.AI.I1.ProjDegStatement F ι ι'

[def] ReciprocityTheory.ChartRestriction.G.AI.I1.ProjDegStatement  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ArithmeticIntersection/MultihomogeneousIdeals/ExistsUniqueStatement.lean:42-48, dom=1)
    42| def ProjDegStatement : Prop :=
    43|   ∀ (I : IFamily F ι) (I' : IFamily F ι'), IsFieldIntersection I → IsFieldIntersection I' →
    44|     ∀ (κ : K → K') (v : (Σ k, ι k) → (Σ k', ι' k')) (V' : Ideal (MRingOver F ι')) (e : ℕ)
    45|       (L : Fin e → K → ℤ) (i' : ∀ k', ι' k'), IsBlockMap κ v → IsProjVarF V' e →
    46|       IsProjVarF (imageVar F v V') e → IsChart V' i' →
    47|       I' V' e (fun j => pullDeg κ (L j)) = (fnDeg v V' i' : ℤ) * I (imageVar F v V') e L
```

---

### 9. `res:A.9.25` (theorem, line 284) — Verdict: `EXACT`

**Metadata:** `[Fubini--Study heights and Chow forms]`, `\label{res:A.9.25}`, `\Origin{C}`, `\Lean{ChowFormHeightComparison₂.CF.chowFormHeight_of_arch, PositivityTheory.UnitarySelfGeneration.ChowFormHeight}`. Preserved intact.

- **Stage D edit (line 294):** Fixed matrix notation typo $C=gB_\sigma \to C=\sigma(g)B_\sigma$ in the proof.
- **Verification:** Independently verified every sign, transpose, conjugation condition ($B_{\bar\sigma}=\overline{B_\sigma}W_\sigma \implies h_{\bar\sigma}(\bar x)=h_\sigma(x)$), sphere integral ($\int_{S^{2n-1}}\log|u_1|\,d\mu_S = -H_{n-1}/2$ and projection shift $-(H_{n-1}-H_{N-1})/2$), $d=0$ rational and non-geometrically-irreducible cases ($Z=\operatorname{Spec}\Z[\sqrt 2]\hookrightarrow\mathbb P^1_\Z$ gives $\log 3$ on both sides), and `formHeight` definition in `res:P9.S3.R05` and Lean `ChowFormHeight` / `archSize`. No repairs needed.

#### Verbatim `rhq.py` Evidence
```lean
[def] PositivityTheory.UnitarySelfGeneration.ChowFormHeight  (Development/WeilBound/CoreStatements/HomogeneousNonvanishing/VuSelfKnownTheorem.lean:12-26, dom=1)
    12| def ChowFormHeight : Prop :=
    13|   ∀ (K Ω : Type) [Field K] [NumberField K] [Field Ω] [Algebra K Ω] (d N m δ : ℕ) (g : Matrix (Fin N) (Fin m) K)
    14|     (A : (K →+* ℂ) → Matrix (Fin N) (Fin N) ℂ), Submodule.span K (Set.range g.col) = ⊤ → (∀ σ, (A σ).det ≠ 0) →
    15|     ConjCompat A → ∀ (y : Fin N → Ω) (Z : GlobalTheory.ZH.RatModel (𝓞 K) Ω),
    16|     Z.IsCl (fun k => ∑ j, algebraMap K Ω (g j k) * y j) → GlobalTheory.IsArithVar Z.s d →
    17|     ∀ (Φ : MvPolynomial (Fin (d + 1) × Fin N) K), IsChowFormInt (GlobalTheory.CompHt.coneIdeal K y) d δ Φ →
    18|     ∀ (H : LB Z.Z) (hH : H.IsLB) (e : H.ι → Ω), Z.GenTriv H e → ∀ (s : Fin m → H.Sec),
    19|     (∀ k, Z.HasVal e (s k) (∑ j, algebraMap K Ω (g j k) * y j)) →
    20|     ∀ (hs : ⨆ k, ReciprocityTheory.ChartRestriction.G.Out.nonzeroLocus (s k) = ⊤) (Mt : (𝓞 K →+* ℂ) → Matrix (Fin m) (Fin m) ℂ)
    21|       (hdet : ∀ σ, (Mt σ).det ≠ 0)
    22|       (hc : ∀ σ, ∃ U ∈ Matrix.unitaryGroup (Fin m) ℂ, Mt ((starRingEnd ℂ).comp σ) = (Mt σ).map (starRingEnd ℂ) * U),
    23|       (∀ (σ : K →+* ℂ) (x : Fin N → ℂ), ∑ a, ‖∑ k, Mt (σ.comp (algebraMap (𝓞 K) K)) k a * ∑ j, σ (g j k) * x j‖ ^ 2 =
    24|         GlobalTheory.Adelic.archSize (A σ) x ^ 2) →
    25|       (GlobalTheory.HermLB.fs Z.s hH s hs Mt hdet hc).IsSelfInter ((Module.finrank ℚ K : ℝ) * formHeight δ g A Φ)
```

---

### 10. `res:A.9.28` (theorem, line 323) — Verdict: `EXACT`

**Metadata:** `[Complex abelian varieties: Appell--Humbert, theta functions, Frobenius, Weil pairing]`, `\label{res:A.9.28}`, `\Origin{C}`, `\Lean{ReciprocityTheory.ChartRestriction.G.Geo.Tor.ThetaUnifAV, GlobalTheory.T.theta_uniformisation_complex_abelian_varieties, GlobalTheory.T.theta_space_selfDual_pair_at_most_line, GlobalTheory.ThetaLine.theta_line}`. Preserved intact.

- **Stage D edit (lines 324--326):** Specified that $H$ is $\C$-linear in the first variable (required for holomorphicity of $e_a(z)$ and matching `hermForm Hm z w := z ⬝ᵥ Hm.mulVec (star w)` in `ThetaUnifAV.lean`), added ampleness $\iff H>0$ and $[-1]^*L(H,\chi)\cong L(H,\chi^{-1})$ (so symmetry $\iff \chi(\Lambda)\subseteq\{\pm 1\}$) to `(a)`, and corrected "(the Pfaffian of $E|_\Lambda$)" to "(the absolute value of the Pfaffian of $E|_\Lambda$)" in `(b)`.
- **Verification:** Cocycle identity $e_a(z+b)e_b(z) = e_{a+b}(z)$ verified using $H(b,a)-H(a,b) = -2\mathrm i E(a,b)$ and $e^{-\pi\mathrm i E(a,b)} = e^{+\pi\mathrm i E(a,b)}$ for $E(a,b)\in\Z$; $[-1]^*$ formula verified via $\chi(-a)=\chi(a)^{-1}$; Frobenius formula and Weil pairing sign $\varsigma=-1$ match `ThetaUnifAV` verbatim. No repairs needed.

#### Verbatim `rhq.py` Evidence
```lean
[def] ReciprocityTheory.ChartRestriction.G.Geo.Tor.ThetaUnifAV  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/ToroidalCompactification/ThetaUnifAV.lean:29-41, dom=1)
    29| def ThetaUnifAV : Prop :=
    30|   ∀ (P : Out.PolAV (Sp ℂ)) (rig : LB.Gen (P.L.pull (eSec P.A))), rig.IsGen →
    31|     ∃ (u : HolUnif P.A P.L P.g) (Hm : Matrix (Fin P.g) (Fin P.g) ℂ) (χ : u.Λ → ℂ) (Ef : LinearMap.BilinForm ℤ u.Λ),
    32|       u.IsAH Hm χ ∧ u.IsRig rig ∧
    33|       (∀ v, IsTangent v → ∃! w, u.IsDiff w v) ∧ (∀ w, ∃! v, IsTangent v ∧ u.IsDiff w v) ∧
    34|       (∀ f : P.A ⟶ P.A, IsMonHom f → ∃ F : (Fin P.g → ℂ) →ₗ[ℂ] (Fin P.g → ℂ), ∀ z, u.ex (F z) = u.ex z ≫ f) ∧
    35|       (∀ n : ℕ, (∀ s, ∃! θ, u.IsThetaFn Hm χ n θ ∧ u.IsFnPow n s θ) ∧
    36|         ∀ θ, u.IsThetaFn Hm χ n θ → ∃! s, u.IsFnPow n s θ) ∧
    37|       (∀ a b : u.Λ, (Ef a b : ℝ) = (hermForm Hm a b).im) ∧ Function.Bijective Ef ∧
    38|       ∀ (k : ℕ) (a b : u.Λ) (c : ℂˣ), 0 < k →
    39|         (c : ℂ) = Complex.exp (-(2 * Real.pi * Complex.I) * (Ef a b : ℂ) / k) →
    40|         Out.WeilIs P.A P.L k (u.ex ((k : ℂ)⁻¹ • (a : Fin P.g → ℂ))) (u.ex ((k : ℂ)⁻¹ • (b : Fin P.g → ℂ))) (unitOn c)
```

---

### 11. `res:A.9.30` (theorem, line 344) — Verdict: `WRONG` (repaired in place)

**Metadata:** `[Smooth projective admissible cone decompositions without self-intersections]`, `\label{res:A.9.30}`, `\Origin{C}`, `\Lean{GlobalTheory.T.exists_invariant_smoothProjFan_noSelfIntersections, GlobalTheory.PolFan.exists_fine_invariant_fan}`. Preserved intact.

- **Stage D edit (line 345):** Specified rational supporting linear forms $\ell_\sigma\in B(X)^\vee\otimes\Q$ (matching `IsStrict` in Lean and `P9_S4_b.tex:9`) and clarified that the maximal domains of linearity of $\varphi$ are the maximal cones of $\Sigma_X$. Both of those refinements are mathematically sound (verified directly from `IsStrict` and relative-interior concavity).
- **Pre-repair mathematical falsehood found in `(iii)` (line 345):** Part `(iii)` claimed that $\varphi\colon C(X)\to\R_{\ge 0}$ is **continuous** (on all of $C(X)$). This is **false for every $q_0 \ge 2$**!
  - **Counterexample ($O=\Z$, $X=\Z^2$, $q_0\ge 2$):** Put $B_0 := e_1 e_1^T = \bigl(\begin{smallmatrix}1 & 0 \\ 0 & 0\end{smallmatrix}\bigr) \in (B(X)\cap C(X))\setminus\{0\}$, so $\varphi(B_0) \in \Z_{\ge 1}$. For each integer $k\ge 1$, put $v_k := (k,1)^T$ and $B_k := k^{-2} v_k v_k^T = \bigl(\begin{smallmatrix}1 & k^{-1} \\ k^{-1} & k^{-2}\end{smallmatrix}\bigr) \in C(X)$ (and even strictly positive definite $B_k'' := k^{-2}(v_k v_k^T + e_1 e_1^T) = \bigl(\begin{smallmatrix}1+k^{-2} & k^{-1} \\ k^{-1} & k^{-2}\end{smallmatrix}\bigr) \in C(X)^\circ$). Then $B_k, B_k'' \to B_0$ in $B(X)\otimes\R$, while the matrix $g_k = \bigl(\begin{smallmatrix}k & 1 \\ 1 & 0\end{smallmatrix}\bigr)\in\GL_2(\Z)$ gives $v_k v_k^T = g_k B_0 g_k^T$ and $k^2 B_k'' = g_k I_2 g_k^T$, so $\GL_2(\Z)$-invariance and positive homogeneity force $\varphi(B_k) = \varphi(B_0)/k^2 \to 0 < \varphi(B_0)$ and $\varphi(B_k'') = \varphi(I_2)/k^2 \to 0 < \varphi(B_0)$.
  - Neither Lean (`GlobalTheory.PolFan.IsPolFanOn`) nor `P9_S4_b.tex:9` assumes continuity of $\varphi$ on $C(X)$; what holds is continuity on the interior $C(X)^\circ$ of positive definite forms (automatic for any real-valued concave function on an open convex cone) and linearity (hence continuity) on each cone $\sigma\in\Sigma_X$.
- **Repair applied in place (`P15_S9.tex`, line 345):** Replaced `continuous, $\operatorname{Aut}_O(X)$-invariant, positively homogeneous, superadditive functions $\varphi\colon C(X)\to\R_{\ge0}$` with `$\operatorname{Aut}_O(X)$-invariant, positively homogeneous, superadditive functions $\varphi\colon C(X)\to\R_{\ge0}$ (continuous on the interior of $C(X)$ and linear on each cone of $\Sigma_X$)`.

#### Verbatim `rhq.py` Evidence
```lean
[theorem] GlobalTheory.T.exists_invariant_smoothProjFan_noSelfIntersections  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsInvariantSmoothProjFanNoSelfIntersectionsStatement.lean:12-14, dom=239)
    12| theorem _root_.GlobalTheory.T.exists_invariant_smoothProjFan_noSelfIntersections : ∀ g : ℕ, ∃ φ : InvFun ℤ, IsPolFan (id : ℤ → ℤ) g φ ∧ NoSelfInt (id : ℤ → ℤ) g φ

[theorem] GlobalTheory.PolFan.exists_fine_invariant_fan  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/ExistsFineInvariantFan.lean:17-47, dom=153)
    17| theorem exists_fine_invariant_fan {E : Type} [Field E] [NumberField E] [IsCMField E] (H : Host E) {g q : ℕ} {φs : InvFun ℤ}
    18|     (hφ : IsPolFan (id : ℤ → ℤ) g φs) (hq : Module.finrank ℚ E * q ≤ g) (𝒩 : Finset ℕ) (h𝒩 : ∀ N ∈ 𝒩, 1 ≤ N) :
    19|     ∃ φ' : InvFun (𝓞 E), IsPolFan H.bar q φ' ∧ NoSelfInt H.bar q φ' ∧ IsTwInv H φ' ∧ IsPosFn H φ' ∧
    20|       (∀ (n k : ℕ) (B : (Fin n → 𝓞 E) → (Fin n → 𝓞 E) → ℝ), φ'.toFun n (fun a b => k * B a b) = k * φ'.toFun n B) ∧
    21|       ∀ (X : Type) [AddCommGroup X] [Module (𝓞 E) X] [Module.Finite (𝓞 E) X] [Module.Projective (𝓞 E) X],
    22|         Module.finrank (𝓞 E) X ≤ q → ∀ (m : ℕ) (γ : Fin m → LinearMap.BilinForm ℤ X), IsCone H.bar φ' γ →
    23|           (restr (𝓞 E) φs).LinearOn γ ∧ ∀ N ∈ 𝒩, IsFine N γ
```

---

### 12. `res:A.9.31` (added, theorem, line 355) — Verdict: `EXACT`

**Metadata:** `[Converse Raynaud--Mumford uniformisation over complete DVRs]`, `\label{res:A.9.31}`, `\Origin{C}`, `\Lean{GlobalTheory.LN.uDvrSt_holds}`. Appended cleanly at end of file; label free in `label_index.tsv`.

- **Verification:** Mathematically true as a classical theorem (Faltings--Chai, *Degeneration of Abelian Varieties*, Ch. II §§1--2, Ch. III §§6--7, Thm. 7.1 and Cor. 7.2: equivalence $\mathrm{DEG}_{\mathrm{ample}} \simeq \mathrm{DD}_{\mathrm{ample}}$ and $\mathrm{DEG}_{\mathrm{pol}} \simeq \mathrm{DD}_{\mathrm{pol}}$ over complete Noetherian normal local domains, with functoriality transporting the $\cO_E$-action and Rosati compatibility, principal polarisation forcing $\phi\colon Y_{\mathrm{tor}}\xrightarrow{\sim}X_{\mathrm{tor}}$, and $X_{\mathrm{tor}}=0$ yielding $G\cong B$ an abelian scheme and hence proper). Matches caller `res:P9.S6.R09.L11` Step 1 (`P9_S6_c.tex:83`) and Lean `GlobalTheory.LN.uDvrSt_holds` (`GlobalTheory.LN.UDvrSt`). No repairs needed.

#### Verbatim `rhq.py` Evidence
```lean
[theorem] GlobalTheory.LN.uDvrSt_holds  (Development/AbelianVarietyTheory/Proofs/ModuliProofs/UniformisationTriplesCompleteDVRTorsion.lean:29-36, dom=3)
    29| theorem LN.uDvrSt_holds : GlobalTheory.LN.UDvrSt

[def] GlobalTheory.LN.UDvrSt  (Development/AbelianVarietyTheory/Definitions/Degenerations/AdmissiblePadicIntMaximalIdeal.lean:41-44, dom=1)
    41| def UDvrSt : Prop := ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (H : Host E)
    42|   (V : Type) [CommRing V] [IsDomain V] [IsLocalRing V], CDvr V → ∀ t : SAB H (Sp V), PolAt t (jK V) →
    43|   SplitOver t.G (IsLocalRing.maximalIdeal V) → ∃ P : PELUnif (IsLocalRing.maximalIdeal V) t, P.TorsionIso
```

---

### 13. `res:A.9.32` (added, theorem, line 364) — Verdict: `EXACT`

**Metadata:** `[Biholomorphicity of injective holomorphic maps]`, `\label{res:A.9.32}`, `\Origin{C}`, `\Lean{GlobalTheory.InjHol.bijective_fderiv_of_injOn}`. Appended cleanly at end of file; label free in `label_index.tsv`.

- **Verification:** Mathematically exact classical theorem (Osgood / Bochner--Martin Ch. III / Narasimhan Ch. 5; no fabricated theorem numbers printed). Verified cross-reference `\cref{res:A.1.11}~(f)` in `P15_S1.tex:249` is indeed the holomorphic inverse function theorem, and verified caller `res:P9.S6.R11.L9` Step 5 (`P9_S6_c.tex:743`). Matches Lean `GlobalTheory.InjHol.bijective_fderiv_of_injOn` verbatim. No repairs needed.

#### Verbatim `rhq.py` Evidence
```lean
[theorem] GlobalTheory.InjHol.bijective_fderiv_of_injOn  (Development/AbelianVarietyTheory/Proofs/ModuliProofs/NotInjOnOfFderivEqZero.lean:368-377, dom=1)
   368| theorem bijective_fderiv_of_injOn :
   369|     ∀ (n : ℕ) (U : Set (Fin n → ℂ)) (f : (Fin n → ℂ) → (Fin n → ℂ)), IsOpen U →
   370|       DifferentiableOn ℂ f U → Set.InjOn f U → ∀ a ∈ U, Function.Bijective (fderiv ℂ f a)
```

---

## CHANGED OR ADDED RESULTS

- **Changed by this referee (2 statement repairs in `P15_S9.tex`):**
  - `res:A.9.8` (line 100: replaced `convex piecewise-linear $\varphi$` with `superadditive (upper-convex) piecewise-linear $\varphi$` for consistency with `res:A.9.30`~(iii) and Lean `GlobalTheory.PolFan.IsPolFanOn.superadd`).
  - `res:A.9.30` (line 345: removed the false claim that $\varphi$ is continuous on all of $C(X)$, specifying instead that $\varphi$ is continuous on the interior of $C(X)$ and linear on each cone of $\Sigma_X$).
- **Total Stage D changed or added results (Stage D + referee):**
  - `res:A.9.2`
  - `res:A.9.8`
  - `res:A.9.11`
  - `res:A.9.16`
  - `res:A.9.17`
  - `res:A.9.18`
  - `res:A.9.23`
  - `res:A.9.24`
  - `res:A.9.25`
  - `res:A.9.28`
  - `res:A.9.30`
  - `res:A.9.31`
  - `res:A.9.32`
