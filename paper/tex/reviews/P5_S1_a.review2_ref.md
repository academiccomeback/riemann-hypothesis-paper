# Blind-Unfolding Stage B Referee Report (`P5_S1_a`, Review 2)

- **Section audited**: `E:/Riemann Hypothesis/paper/tex/sections/P5_S1_a.tex`
- **Blind unfolding notes (written strictly before reading `P5_S1_a.tex`, `P5_S1_a.review2.md`, or `P5_S1_a.evidence.md`)**: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_rev2_P5_S1_a/blind_lean_notes.md`
- **Integrity check**: 0 deleted non-Ledger labels, 0 lost `\Origin`/`\Lean` lines (preserved after referee repairs).
- **Results audited**: `4` (`res:P5.S1.R01.rem`, `res:P5.S1.R08`, `res:P5.S1.R10.rem`, `res:P5.S1.R12`)
- **Pre-repair verdicts on `review2` text**: `2` `EXACT`, `2` `DEVIATION`, `0` `WRONG`, `0` `NOT CHECKED`
- **Defects found and repaired**: `0` blockers, `3` majors (`res:P5.S1.R08` subfield-vs-number-field restriction; `res:P5.S1.R12` wrong Appendix A citations; `res:P5.S1.R12` characteristic-2-invalid division by $2$ in $\omega_W$), plus statement precision in `res:P5.S1.R12`~(iii) and minor proof clarifications.
- **Compilation (`build_section.py ... --name P5_S1_a_rev2ref`)**: `OK`, `pages=26`, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines, `0` overfull boxes `> 10pt`, `0` non-ASCII characters, `0` missing labels against `label_index.tsv`.

---

## STATEMENT AUDIT

### 1. `res:P5.S1.R01.rem` (remark, line 35) — Verdict: `EXACT`

No `\Lean` roots are attached directly to this remark; it records the content of `GlobalTheory.exists_lattice_eq_mul_tau` and `GlobalTheory.exists_isIdealClassPoint` from `\cref{res:P5.S1.R01}`:

```lean
[theorem] GlobalTheory.exists_isIdealClassPoint  (Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/DedekindZetaEqSumRealEisenstein.lean:77-82, dom=2)
    77| theorem exists_isIdealClassPoint (h2 : finrank ℚ K = 2) (hD : discr K = -d) (σ : K →+* ℂ)
    78|     (c : ClassGroup (𝓞 K)) : ∃ τ, IsIdealClassPoint σ c τ := by
    79|   obtain ⟨𝔞, L, h1, hL⟩ := exists_classRep_periodPair h2 hD σ c
    80|   obtain ⟨ω, τ, -, h⟩ := exists_lattice_eq_mul_tau L
    81|   exact ⟨τ, 𝔞, ω, h1, fun z => by rw [← hL, SetLike.mem_coe, h]⟩

[theorem] GlobalTheory.exists_lattice_eq_mul_tau  (Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/ExistsVariableChangeEqLatticeCurve.lean:37-63, dom=1)
    37| theorem exists_lattice_eq_mul_tau (L : PeriodPair) :
    38|     ∃ (a : ℂ) (τ : ℍ), a ≠ 0 ∧ ∀ x, x ∈ L.lattice ↔ ∃ m n : ℤ, a * (m * (τ : ℂ) + n) = x
```

Every assertion (setting $\omega=\omega_2$ and $\tau=\pm\omega_1/\omega_2\in\mathbb{H}$, non-reality of $\sigma$ from $\operatorname{disc}\Kd=-d<0$, $\R$-linear independence of $\sigma(v_1),\sigma(v_2)$, and $\Delta(L)\ne 0$ via `\cref{res:P5.S1.R08}~(i)`) is exact and matches Lean. No edits required.

---

### 2. `res:P5.S1.R08` (lemma, line 275) — Verdict: `DEVIATION` (`major`, repaired)

Verbatim Lean roots:
```lean
[theorem] GlobalTheory.T.latticeInvariants_periodPair_dictionary  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/LatticeInvariantsPeriodPairDictionaryStatement.lean:8-10, dom=1)
     8| theorem _root_.GlobalTheory.T.latticeInvariants_periodPair_dictionary : ∀ (L : PeriodPair) (Λ : AddSubgroup ℂ), (∀ z, z ∈ Λ ↔ z ∈ L.lattice) → g2 Λ = L.g₂ ∧ g3 Λ = L.g₃ ∧ TaylorLogMetric.discr Λ ≠ 0 ∧ area Λ = |(L.ω₁ * starRingEnd ℂ L.ω₂).im| ∧ (∀ z, z ∉ Λ → wpF Λ z = L.weierstrassP z ∧ wpD Λ z = L.derivWeierstrassP z) ∧ (∀ (Λ' : AddSubgroup ℂ), g2 Λ' = g2 Λ → g3 Λ' = g3 Λ → Λ' = Λ) ∧ ∀ a b : ℂ, a ^ 3 - 27 * b ^ 2 ≠ 0 → ∃ (L' : PeriodPair), L'.g₂ = a ∧ L'.g₃ = b

[theorem] GlobalTheory.exists_isHomothetic_of_j_eq  (Development/AbelianVarietyTheory/Proofs/CubicalLineBundles/LatticeDeterminedByInvariants.lean:92-107, dom=1)
    92| theorem exists_isHomothetic_of_j_eq {L L' : PeriodPair}
    93|     (e : L.g₂ ^ 3 * (L'.g₂ ^ 3 - 27 * L'.g₃ ^ 2) = L'.g₂ ^ 3 * (L.g₂ ^ 3 - 27 * L.g₃ ^ 2)) :
    94|     ∃ c : ℂ, IsHomothetic c L L'

[theorem] GlobalTheory.IsHomothetic.latticeNormDisc_eq  (Development/AbelianVarietyTheory/Proofs/CubicalLineBundles/MeanLogCovolumeEqMeanClassGroup.lean:30-38, outside-cone)
    30| theorem IsHomothetic.latticeNormDisc_eq {L L' : PeriodPair} {c : ℂ} (h : IsHomothetic c L L') :
    31|     latticeNormDisc L' = latticeNormDisc L

[def] Formalism.MainNotions.TaylorLogMetric.lamConj  (Formalism/SharpRestriction/GlobalSchurBounds/GeneralLinearActions/IsDiscriminantTwelfthRootOfIdealLattice.lean:125-128, dom=1)
   125| def lamConj (M : IntermediateField ℚ ℂ) (ρ : M →ₐ[ℚ] ℂ) (Λ : AddSubgroup ℂ) : AddSubgroup ℂ :=
   126|   Classical.epsilon (fun Λ' : AddSubgroup ℂ =>
   127|     g2 Λ' = ρ (liftM M (g2 Λ)) ∧ g3 Λ' = ρ (liftM M (g3 Λ)))

[theorem] GlobalTheory.Glob.area_lamConj_pos  (Development/AbelianVarietyTheory/Definitions/GlobalTwisting/ExistsPowPrincipalFractionalIdeal.lean:89-95, dom=1)
    89| theorem area_lamConj_pos (h : Crv D cc δ) (hM : DataIn D (tor0 D cc δ) M) (ρ : M →ₐ[ℚ] ℂ) :
    90|     0 < area (lamConj M ρ (lamOf D cc δ))
```

**Audit findings.**
- Parts `(i)`–`(iv)` match Lean verbatim: `Δ(L) ≠ 0`, `area(L) = |Im(ω₁ ω̄₂)| > 0`, the newly added absolute convergence of `\wp_L` and `\wp'_L` (`wpF`, `wpD`) for `z ∈ ℂ \ L`, uniqueness of `L` among **all** additive subgroups `Λ' ⊆ ℂ` (relying on Lean's totality convention that non-summable `tsum = 0` and cyclic subgroups have `Δ = 0`), surjectivity of `(g_2, g_3)` onto `{A_0^3 - 27 B_0^2 ≠ 0}`, `j`-homothety equivalence, and homothety invariance of `area(L)^6 |Δ(L)|`.
- **Major statement deviation (repaired)**: The concluding sentence restricted `M` to *"any number field $M\subset\C$"*, whereas Lean's `lamConj` and `area_lamConj_pos` both quantify over an arbitrary subfield `M : IntermediateField ℚ ℂ` (without `[NumberField M]`), the proof does not use `[M:\Q]<\infty`, and downstream consumers (`P6_S2.tex:249`, `P6_S2.tex:408`, `P13_S2_a.tex:591`) explicitly apply `res:P5.S1.R08` to arbitrary subfields $M\subseteq\C$, to $\C$ itself, and to $\Qbar\cdot M'$.
- **Repair applied**: Changed *"any number field $M\subset\C$"* to *"any subfield $M\subseteq\C$"* in `res:P5.S1.R08` (line 290).

---

### 3. `res:P5.S1.R10.rem` (remark, line 366) — Verdict: `EXACT`

No `\Lean` roots are attached directly to this remark; it summarises `GlobalTheory.CMCurves.finite_latticeJ` and `GlobalTheory.isIntegral_modularJ_of_quadratic` / `GlobalTheory.isIntegral_modularJ_of_fixed`:

```lean
[theorem] GlobalTheory.CMCurves.finite_latticeJ  (Development/AbelianVarietyTheory/Proofs/CubicalLineBundles/ExistsFieldCmCurvesUnitDiscriminant.lean:151-168, dom=2)
   161|   have inj : Function.Injective (fun j : S => ClassGroup.mk0 (f j)) := by

[theorem] GlobalTheory.isIntegral_modularJ_of_quadratic  (Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/ModularJExpansionAndPolynomialAndIsIntegral.lean:249-282, dom=14)
   270|   refine isIntegral_modularJ_of_fixed (n := n) ?_
   271|     ⟨!![k - b, -c; a, k], by rw [← hn, Matrix.det_fin_two_of]; ring⟩ ?_

[theorem] GlobalTheory.isIntegral_modularJ_of_fixed  (Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/ModularJExpansionAndPolynomialAndIsIntegral.lean:195-248, dom=13)
   214|   let Φ : ℍ → ℂ := ∏ G ∈ hfin.toFinset, fun τ ↦ modularJ τ - G τ
```

Both the injectivity of $[L]_{\mathrm{hom}}\mapsto[\mathfrak{a}]\in\mathrm{Cl}(\cO_\Kd)$ and the non-square-determinant stabiliser + $\mathrm{SL}_2(\Z)$-coset product construction accurately match Lean. No edits required.

---

### 4. `res:P5.S1.R12` (proposition, line 417) — Verdict: `DEVIATION` (repaired)

Verbatim Lean roots:
```lean
[theorem] GlobalTheory.T.exists_ellipticCurve_polarised_lattice_family  (Development/AbelianVarietyTheory/Proofs/CubicalLineBundles/ExistsEllipticCurvePolarisedLatticeFamilyStatement.lean:10-12, dom=13)
    10| theorem _root_.GlobalTheory.T.exists_ellipticCurve_polarised_lattice_family : ThetaUnifAV → Out.PolBaseChangeSt → (∀ (R : Type) [CommRing R] (W : WeierstrassCurve R), IsUnit W.Δ → ∃ (P : Out.PolAV (Sp R)) (v : epsR R ⟶ P.A) (Lf : (R →+* ℂ) → PeriodPair), (P.g = 1 ∧ IsLieBasis ![v] ∧ (∀ (R' : Type) [CommRing R'] (f' : R →+* R') (P' : Out.PolAV (Sp R')) (φ' : P'.A.left ⟶ P.A.left) (v' : epsR R' ⟶ P'.A), IsPolFibre f' P P' φ' → IsVecOver f' φ' v v' → IsLieBasis ![v']) ∧ ∀ s' : R →+* ℂ, (∀ (P' : Out.PolAV (Sp ℂ)) (φ' : P'.A.left ⟶ P.A.left) (v' : epsR ℂ ⟶ P'.A) (u' : HolUnif P'.A P'.L P'.g) (w' : Fin P'.g → ℂ), IsPolFibre s' P P' φ' → IsVecOver s' φ' v v' → u'.IsDiff w' v' → w' ≠ 0 ∧ ∀ z : ℂ, z ∈ (Lf s').lattice ↔ z • w' ∈ u'.Λ)) ∧ ∀ s : R →+* ℂ, s W.c₄ = 12 * (Lf s).g₂ ∧ s W.c₆ = 216 * (Lf s).g₃ ∧ s W.Δ = (Lf s).g₂ ^ 3 - 27 * (Lf s).g₃ ^ 2)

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

[def] ReciprocityTheory.ChartRestriction.G.Out.PolBaseChangeSt  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ExtensionDescent/GlobalSectionsRankAlgClosed.lean:160-165, dom=1)
[def] ReciprocityTheory.ChartRestriction.G.Out.RigiditySt  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/ExtensionDescent/GlobalSectionsRankAlgClosed.lean:99-102, dom=1)
    99| def RigiditySt : Prop :=
   100|   ∀ (S : Scheme.{0}) (A B : Over S) [GrpObj A] [GrpObj B], IsAbelianScheme A → IsAbelianScheme B →
   101|     ∀ f : A ⟶ B, η[A] ≫ f = η[B] → IsMonHom f
```

**Audit findings.**
- Preamble, witnesses `(P, v, L_s)`, part `(i)` (including `review2`'s fix `\operatorname{Spec}(\rho'[T]/(T^2))`), and part `(ii)` (all three Weierstrass invariant equations `12 g_2`, `216 g_3`, `g_2^3 - 27 g_3^2`, plus `w' ≠ 0` and `Λ' = w' L_s`) match Lean accurately.
- **Statement deviation in `(iii)` (repaired)**:
  1. The `review2` text stated *"any rigidification section of $\mathcal{L}'$ at the zero section determines a holomorphic uniformisation $\mathrm{ex}:\C^g/\Lambda'\xrightarrow{\sim} A'(\C)$"*. A rigidification at $0$ does **not** uniquely determine $\mathrm{ex}$ (which is only unique up to $\GL_g(\C)$); `ThetaUnifAV` asserts **existence** (`∃ u Hm χ Ef, u.IsAH Hm χ ∧ u.IsRig rig ∧ ...`) of a holomorphic uniformisation whose analytic trivialisations of $\mathcal{L}'$ are compatible with the rigidification (`u.IsRig rig`).
  2. `ThetaUnifAV` holds for arbitrary `g : ℕ` (not restricted to `g ≥ 1`) and also includes the bijection between global sections of $(\mathcal{L}')^{\otimes N}$ and theta functions of type $(NH, \chi_{\Lambda'}^N)$ for every $N\in\N$ (`IsThetaFn` / `IsFnPow`).
- **Repair applied**: Rewrote `(iii)` to state existence of $\mathrm{ex}$ with analytic trivialisations compatible with the rigidification, dropped the unnecessary `$g\ge 1$` restriction, and included the theta-section identification for $(\mathcal{L}')^{\otimes N}$ ($N\in\N$).

---

## PROOF REVIEW

### 1. `res:P5.S1.R08` (proof, lines 294–310) — Complete and verified (minor polish applied)
- All signs and normalisations checked: $\Delta(L)=\omega^{-12}\Delta_{\mathrm{mod}}(\tau)=(2\pi/\omega)^{12}\eta(\tau)^{24}\ne 0$, $\im(\overline{w_1}w_2)=(n_2p_1-n_1p_2)\im(\omega_1\overline{\omega_2})$, surjectivity and sign-matching of $\wp_{L'}$ via `\cref{res:A.8.9}~(a),(c),(f)`, discreteness and $\Delta(\Z w_0)=0$ via $\zeta(4)=\pi^4/90$ and $\zeta(6)=\pi^6/945$, and maximum-modulus surjectivity of $j_{\mathrm{mod}}=E_4^3/\Delta_0$ with $\Delta_0=\eta^{24}=(2\pi)^{-12}\Delta_{\mathrm{mod}}$.
- Minor polish applied on line 309: clarified that `(ii)` and `(i)` produce a lattice $\Lambda^\rho\subset\C$ that is unique among all additive subgroups of~$\C$ (matching the statement).

### 2. `res:P5.S1.R12` (proof, lines 438–452) — Two `major` defects found and repaired
1. **`major` — Wrong Appendix A citations (lines 439, 441)**: `review2` cited `\cref{res:A.8.8}~(iii)` and `\cref{res:A.9.7}~(d)` for existence of complex Appell--Humbert uniformisation and `\cref{res:A.9.7}~(a)` for rigidity. Checking `P15_S8.tex:142` and `P15_S9.tex:85,88,301,327` directly shows that `\cref{res:A.8.8}~(iii)` and `\cref{res:A.9.7}~(d)` *assume* a uniformisation $\C^g/\Lambda\xrightarrow{\sim}A(\C)$ rather than proving its existence, and `\cref{res:A.9.7}~(a)` does not state rigidity; meanwhile Appendix A already contains **`\cref{res:A.9.28}~(c)`** (literally formalising `ThetaUnifAV`) and **`\cref{res:A.9.26}~(b)`** (literally formalising rigidity in `abelianSchemeLaws_all`).
   - **Fix applied**: Replaced `\cref{res:A.8.8}~(iii), \cref{res:A.9.7}~(d)` with `\cref{res:A.9.28}~(c)` (with Mumford \S\S2--3, 23--24), and replaced `\cref{res:A.9.7}~(a)` for rigidity with `\cref{res:A.9.26}~(b)` (together with Mumford--Fogarty--Kirwan, *GIT*, Ch.~6, \S1 and Faltings--Chai, Ch.~I, \S1 for arbitrary bases), retaining `\cref{res:A.9.7}~(a)` where it genuinely applies (theorem of the cube and autoduality of elliptic curves).
2. **`major` — Characteristic-2-invalid division by $2$ in $\omega_W$ (line 445)**: Over an arbitrary commutative ring $R$ (possibly of characteristic $2$, or where $2$ is a zero-divisor), the `review2` formula $\omega_W=(Z_0\,dX_0-X_0\,dZ_0)/(Z_0(2+a_1X_0+a_3Z_0))=(-1+O(X_0))\,dX_0$ divides by $2$ at $0_E$ ($2+a_1X_0+a_3Z_0\equiv 0$ at $0_E$ mod~$2$).
   - **Fix applied**: Replaced with the characteristic-free calculation from $F_0(X_0,Z_0):=Z_0+a_1X_0Z_0+a_3Z_0^2-X_0^3-a_2X_0^2Z_0-a_4X_0Z_0^2-a_6Z_0^3=0$: $\omega_W=-d(Y/Z)/(a_1(Y/Z)-3(X/Z)^2-2a_2(X/Z)-a_4)=dZ_0/(\partial F_0/\partial X_0)=-dX_0/(\partial F_0/\partial Z_0)$, which restricts to $-dX_0|_{0_E}$ since $(\partial F_0/\partial Z_0)|_{0_E}=1$, valid over every commutative ring $R$ without inverting $2$.
3. **Minor proof clarifications**: Noted explicitly that $0_E^*\mathcal{L}\cong\Lie(A/S)$ is globally trivialised by $v$ (global rigidification of $\mathcal{L}=\cO_A(0_E)$ over $\operatorname{Spec} R$), that any Cartesian pullback $(P',\phi',v')$ is canonically isomorphic over $S'$ to the base change $(A_{S'},v_{S'})$ in `(i)` and `(ii)`, and that $d(\mathrm{ex})_0(w')=v_s\ne 0$ forces $d(\mathrm{ex})_0:\C\to\Lie(A_s/\C)$ to be an isomorphism (hence $\mathrm{ex}$ a biholomorphism) in `(ii)`.

---

## CHANGED OR ADDED RESULTS

res:P5.S1.R08
res:P5.S1.R12
