# Proof-Level Second Review (`P5_S1_a.tex`, Pass 3)

## SUMMARY

All 16 numbered results (`P5.S1.R01`–`P5.S1.R16`) and all 10 unique `\LeanRef` pointers (11 occurrences) in `E:/Riemann Hypothesis/paper/tex/sections/P5_S1_a.tex` were audited line-by-line against the Lean 4 source (`rhq.py sig`/`src`/`file` and `rhx.py show`/`find`), against Appendix A (`P15_S4.tex`, `P15_S8.tex`, `P15_S9.tex`), and against downstream consumers (`P5_S1_b.tex`).

- **Results reviewed**: `16` (`P5.S1.R01`–`P5.S1.R16`)
- **Unique `\LeanRef` pointers checked**: `10` (11 occurrences); **repaired**: `2` (`HasRationalTorsion.exists_splitCurve_sq` and `HasRationalTorsion.exists_deuringCurve`, whose hidden algebraic-geometry constructions were written out in full)
- **Findings fixed in place**: `1` blocker (`P5.S1.R16` double sign error in Step 3), `8` majors (`R02`, `R03`, `R05`, `R07`, `R08`, `R11`, `R12`, `R13`), `10` minors (`R01`, `R04`, `R05`, `R07`, `R09`, `R10`, `R11`, `R12`, `R13`, `R16`)
- **Proofs repaired**: `12` (`R02`, `R03`, `R04`, `R05`, `R07`, `R08`, `R09`, `R10`, `R11`, `R12`, `R13`, `R16`, plus remark `R01.rem`)
- **Changed or added result statements**: `2` (`res:P5.S1.R08`, `res:P5.S1.R12`; all other 14 statements are exact and left untouched)
- **Ledger remarks added**: `0` (all `Origin F` results have complete proofs from first principles; `Origin C` results cite Appendix A accurately; `Origin R` results have verified explicit reductions to Appendix A)
- **Compilation (`build_section.py ... --name P5_S1_a_rev2`)**: `OK`, `pages=26`, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines, `0` overfull boxes `> 10pt`, `0` non-ASCII characters, `0` unresolved cross-references against `label_index.tsv`.

---

## PROOF REVIEW

### 1. `res:P5.S1.R16` — `blocker` — Double sign error in Step 3
**Issue.** Step 3 computed
$\log\pi - \frac{1}{6}\log(\operatorname{area}(\Lambda_C)^6\abs{\Delta(\Lambda_C)}) = -\log(4\pi\im(\tau_C)\abs{\eta(\tau_C)}^4)$,
and then wrote
$\frac{1}{[M:\Q]}\sum_{\rho:M\to\C}\log\frac{\operatorname{area}(\Lambda^\rho)}{\pi} = \log\pi - \frac{1}{6h}\sum_C\log(\operatorname{area}(\Lambda_C)^6\abs{\Delta(\Lambda_C)}) = \gamma+\log\frac{2\pi}{\sqrt{d}}-\re\frac{L'}{L}(1,\chi)$.
Both equalities are false by a minus sign: by `\eqref{eq:P5S1R16-meanN}` and `\eqref{eq:P5S1R16-MN}`, $\frac{1}{[M:\Q]}\sum_\rho\log(\operatorname{area}(\Lambda^\rho)/\pi) = \frac{1}{6h}\sum_C\log(\operatorname{area}(\Lambda_C)^6\abs{\Delta(\Lambda_C)}) - \log\pi$, while $\log\pi - \frac{1}{6h}\sum_C\log(\dots)$ equals $-\bigl(\gamma+\log\frac{2\pi}{\sqrt{d}}-\re\frac{L'}{L}(1,\chi)\bigr)$. Lean negates both sides via `linarith`:
```lean
[theorem] GlobalTheory.PeriodMean.mean_log_area  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/MeanLogPeriodConjugatesEqChowlaSelberg.lean:141-196, dom=5)
   182|   have e6 := log_pi_sub_mean_log_latticeNormDisc K h2 σ hσ 𝔟 Lc h𝔟 hLc σ τ hτ
   186|   rw [← key, Finset.sum_neg_distrib, neg_div, e7, ← Module.finrank_mul_finrank ℚ M N] at e6
   192|   simp only [Real.log_div (latticeArea_pos _).ne' Real.pi_ne_zero, Finset.sum_sub_distrib, Finset.sum_const,
   193|     Finset.card_univ, Embeddings.card, nsmul_eq_mul]
   194|   rw [sub_div, mul_div_cancel_left₀ _ hM]
   195|   linarith
```
**Fix applied.** Corrected both displays in Step 3 to $\frac{1}{6}\log(\operatorname{area}(\Lambda_C)^6\abs{\Delta(\Lambda_C)})-\log\pi = \log(4\pi\im(\tau_C)\abs{\eta(\tau_C)}^4)$ and $\frac{1}{[M:\Q]}\sum_\rho\log(\operatorname{area}(\Lambda^\rho)/\pi) = \frac{1}{6h}\sum_C\log(\operatorname{area}(\Lambda_C)^6\abs{\Delta(\Lambda_C)})-\log\pi = \frac{1}{h}\sum_C\log(4\pi\im(\tau_C)\abs{\eta(\tau_C)}^4) = \gamma+\log\frac{2\pi}{\sqrt{d}}-\re\frac{L'}{L}(1,\chi)$.

---

### 2. `res:P5.S1.R02` — `major` — Type mismatch in maximal-ideal factorisation and missing proof of inert case
**Issue.** The proof wrote $(e_1-\varphi(e_1))(e_1-\varphi'(e_1))\in\mathfrak{P}$, multiplying elements of $\cO_\Kd$ with $\varphi(e_1)\in\F_p$; it also asserted without proof that when $\kappa_p=-1$, every maximal ideal $\mathfrak{P}$ over $p$ equals $p\cO_\Kd$, and omitted why $\ker\varphi_\beta\ne\ker\varphi_{\beta'}$ when $\beta\ne\beta'$. Verbatim Lean proof:
```lean
[theorem] GlobalTheory.QuadraticZeta.eq_ker_or  (Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/ExistsIsKroneckerCharOfDiscr.lean:217-236, dom=2)
   219|   obtain ⟨c, hc⟩ := ZMod.intCast_surjective (φ (b 1))
   220|   obtain ⟨c', hc'⟩ := ZMod.intCast_surjective (φ' (b 1))
   226|   have : (b 1 - c) * (b 1 - c') ∈ P := by
[theorem] GlobalTheory.QuadraticZeta.eq_span_of_no_root  (Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/ExistsIsKroneckerCharOfDiscr.lean:177-201, dom=1)
   177| theorem eq_span_of_no_root (h : ∀ β : ZMod p, β ^ 2 ≠ t * β - n) :
   178|     P = Ideal.span {(p : 𝓞 K)} := by
   182|     have h1 : ((x ^ 2 + t * x * y + n * y ^ 2 : ℤ) : 𝓞 K) ∈ P := by
```
**Fix applied.** Introduced integer lifts $c_0,c_0'\in\Z$ of $\varphi(e_1),\varphi'(e_1)$, proved $\ker\varphi\subseteq\mathfrak{P}$ (hence equality by maximality), added the norm argument proving $\mathfrak{P}=p\cO_\Kd$ of norm $p^2$ when $\kappa_p=-1$, and justified distinctness of $\ker\varphi_\beta,\ker\varphi_{\beta'}$ via $e_1-c_0\in\ker\varphi_\beta\setminus\ker\varphi_{\beta'}$.

---

### 3. `res:P5.S1.R03` — `major` — Sign error in $\im(\sigma(v_1)\overline{\sigma(v_0)})$
**Issue.** With $\sigma(v_0)=\omega\tau$ and $\sigma(v_1)=\omega$, the proof wrote $\im(\sigma(v_1)\overline{\sigma(v_0)})=\abs{\omega}^2\im\tau$, whereas $\sigma(v_1)\overline{\sigma(v_0)}=\abs{\omega}^2\overline{\tau}$ has imaginary part $-\abs{\omega}^2\im\tau<0$. Verbatim Lean proof:
```lean
[theorem] GlobalTheory.QuadraticZeta.absNorm_eq_of_image  (Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/ExistsBasisEmbedding.lean:203-215, dom=1)
   210|   rw [e0, e1, show (ω * conj (ω * τ)).im = -(‖ω‖ ^ 2 * τ.im) by
   211|     simp [Complex.sq_norm, Complex.normSq_apply]; ring, abs_neg,
   212|     abs_of_nonneg (by positivity)] at this
```
**Fix applied.** Corrected to $\sigma(v_1)\overline{\sigma(v_0)}=\abs{\omega}^2\overline{\tau}$ so its imaginary part has absolute value $\abs{\omega}^2\im\tau$; also justified $\abs{\im(\sigma(1)\overline{\sigma(e_1)})}=\sqrt{d}/2$, the fractional-ideal change-of-basis determinant ($\mathfrak{a}=m_0^{-1}I_0$), the converse ideal bijection, and absolute convergence of $E(\tau_C,s)$ for $s>1$.

---

### 4. `res:P5.S1.R05` — `major` — Spurious $(2\pi)^{12}$ factor in discriminant formula
**Issue.** Under `Conventions` (L9), $\Delta_{\mathrm{mod}}(\tau)=(2\pi)^{12}\eta(\tau)^{24}$. Yet `R05` wrote $g_2(L_C)^3-27g_3(L_C)^2=(2\pi/\omega_C)^{12}\Delta_{\mathrm{mod}}(\tau_C)$ with $\Delta_{\mathrm{mod}}(\tau_C)=(2\pi)^{12}\eta(\tau_C)^{24}$, duplicating $(2\pi)^{12}$ and contradicting the next display. Verbatim Lean proof (noting Mathlib's `ModularForm.discriminant` is $\eta^{24}$, without $(2\pi)^{12}$):
```lean
[theorem] GlobalTheory.latticeLogPeriod_eq  (Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/DedekindZetaEqSumRealEisenstein.lean:198-209, dom=2)
   198| theorem latticeLogPeriod_eq {L : PeriodPair} {a : ℂ} {τ : ℍ} (ha : a ≠ 0)
   199|     (h : ∀ x, x ∈ L.lattice ↔ ∃ m n : ℤ, a * (m * (τ : ℂ) + n) = x) :
   200|     latticeLogPeriod L = Real.log (4 * π * τ.im * ‖ModularForm.eta τ‖ ^ 4) := by
```
**Fix applied.** Replaced with $g_2(L_C)^3-27g_3(L_C)^2=\omega_C^{-12}\Delta_{\mathrm{mod}}(\tau_C)=(2\pi/\omega_C)^{12}\eta(\tau_C)^{24}\ne 0$.

---

### 5. `res:P5.S1.R07` — `major` — Spurious $(2\pi)^{12}$ factor in two discriminant displays
**Issue.** Same duplication of $(2\pi)^{12}$ as in `R05`, writing $\Delta(\phi_0(\mathfrak{c}))=(2\pi/\omega)^{12}\Delta_{\mathrm{mod}}(\tau)$ and $\Delta(\Lambda)=(2\pi/(\delta\omega))^{12}\Delta_{\mathrm{mod}}(\tau)$. Verbatim Lean proof:
```lean
[theorem] GlobalTheory.CurveLattice.lattice_of_curve  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/IdealPeriodLatticeOfCurveDatum.lean:136-158, dom=5)
   141|   have hδ' : δ ^ 12 = (2 * π / a) ^ 12 * ModularForm.discriminant τ := hδ.trans h1
```
**Fix applied.** Replaced with $\omega^{-12}\Delta_{\mathrm{mod}}(\tau)=(2\pi/\omega)^{12}\eta(\tau)^{24}$ and $(\delta\omega)^{-12}\Delta_{\mathrm{mod}}(\tau)=\delta^{-12}\Delta(\phi_0(\mathfrak{c}))=1$.

---

### 6. `res:P5.S1.R08` — `major` — Missing $\wp_L,\wp'_L$ statement clause, two $(2\pi)^{12}$ errors, and missing proof steps
**Issue.** (1) The first Lean root `GlobalTheory.T.latticeInvariants_periodPair_dictionary` explicitly asserts the Weierstrass series identification `wpF Λ z = L.weierstrassP z ∧ wpD Λ z = L.derivWeierstrassP z`, omitted from the statement of `R08(i)` while $\wp_L,\wp'_L$ were used undefined in the proof of `(i)`. (2) The proof of `(i)` wrote $\Delta(L)=(2\pi/\omega)^{12}(2\pi)^{12}\eta(\tau)^{24}$ (extra $(2\pi)^{12}$) and omitted justification of surjectivity and sign-matching of $\wp_{L'}$ (`exists_weierstrassP_eq_and_derivWeierstrassP_eq`), connectedness of $\C\setminus(L\cup(L'-c_0))$, and $\Lambda'\ne\{0\}$. (3) The proof of `(ii)` wrote $j_{\mathrm{mod}}(\tau)=E_4(\tau)^3/\Delta_{\mathrm{mod}}(\tau)$ (off by $(2\pi)^{12}$ from $j(\Z\tau+\Z)$ under `Conventions`) and asserted non-existence of negative-weight modular forms without proof. Verbatim Lean evidence:
```lean
[theorem] GlobalTheory.T.latticeInvariants_periodPair_dictionary  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/LatticeInvariantsPeriodPairDictionaryStatement.lean:8-10, dom=1)
     8| theorem _root_.GlobalTheory.T.latticeInvariants_periodPair_dictionary : ∀ (L : PeriodPair) (Λ : AddSubgroup ℂ), (∀ z, z ∈ Λ ↔ z ∈ L.lattice) → g2 Λ = L.g₂ ∧ g3 Λ = L.g₃ ∧ TaylorLogMetric.discr Λ ≠ 0 ∧ area Λ = |(L.ω₁ * starRingEnd ℂ L.ω₂).im| ∧ (∀ z, z ∉ Λ → wpF Λ z = L.weierstrassP z ∧ wpD Λ z = L.derivWeierstrassP z) ∧ (∀ (Λ' : AddSubgroup ℂ), g2 Λ' = g2 Λ → g3 Λ' = g3 Λ → Λ' = Λ) ∧ ∀ a b : ℂ, a ^ 3 - 27 * b ^ 2 ≠ 0 → ∃ (L' : PeriodPair), L'.g₂ = a ∧ L'.g₃ = b
[theorem] GlobalTheory.exists_E₄_cube_div_discriminant_eq  (Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/ExistsVariableChangeEqLatticeCurve.lean:155-188, dom=2)
   155| theorem exists_E₄_cube_div_discriminant_eq (c : ℂ) :
   156|     ∃ τ : ℍ, E₄ τ ^ 3 / discriminant τ = c := by
```
**Fix applied.** Added the $\wp_L,\wp'_L$ absolute-convergence statement to `R08(i)`; corrected $\Delta(L)=\omega^{-12}\Delta_{\mathrm{mod}}(\tau)=(2\pi/\omega)^{12}\eta(\tau)^{24}$; filled in all four details in `(i)` citing `\cref{res:A.8.9}`; introduced $\Delta_0(\tau):=\eta(\tau)^{24}=(2\pi)^{-12}\Delta_{\mathrm{mod}}(\tau)$ and $j_{\mathrm{mod}}(\tau):=E_4(\tau)^3/\Delta_0(\tau)$ with the complete maximum-modulus proof of surjectivity in `(ii)`.

---

### 7. `res:P5.S1.R11` — `major` — Two `\LeanRef` pointers hid real mathematical constructions in Step 1
**Issue.** Step 1 delegated the existence of $c_1^2=P$, $c_2^2=PQ(P-Q)$ on $W_2$ and $\delta_3^3=A_0^3-27B_0$ on $W_3$ to one-sentence `\LeanRef`s (`HasRationalTorsion.exists_splitCurve_sq` and `HasRationalTorsion.exists_deuringCurve`), hiding two non-routine algebraic-geometry arguments: constructing the $4$-torsion point $(\alpha\beta,\alpha\beta(\alpha+\beta))$ with tangent through $(0,0)$ to prove $-P$ is a square (`isSquare_neg`), and using a $3$-division cubic root $z_0\in F_0$ to form $\delta_3=A_0+3B_0/z_0$. Verbatim Lean evidence:
```lean
[theorem] GlobalTheory.HasRationalTorsion.isSquare_neg  (Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/HasRationalTorsionIffMemRange.lean:279-326, outside-cone)
   289|   have hP : ((splitCurve A B).baseChange L).toAffine.Nonsingular (α * β) (α * β * (α + β)) := by
   312|   obtain ⟨⟨p, hp⟩, ⟨q, hq⟩⟩ := hasRationalTorsion_iff.mp h _ _ hP h4
   320|   refine ⟨(p - A) * p / q, (algebraMap K L).injective ?_⟩
[theorem] GlobalTheory.HasRationalTorsion.exists_deuringCurve  (Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/HasRationalTorsionIffMemRange.lean:185-228, outside-cone)
   219|   have hz₀ : 3 * z₀ ^ 3 + a ^ 2 * z₀ ^ 2 + 3 * a * b * z₀ + 3 * b ^ 2 = 0 := by
   225|   refine ⟨_, a, b, a + 3 * b / z₀, rfl, e, ?_⟩
```
**Fix applied.** Wrote out both constructions explicitly in Step 1 so the two `\LeanRef` pointers now cover only routine Weierstrass coordinate-change algebra.

---

### 8. `res:P5.S1.R12` — `major` — Two statement typos, wrong Appendix A subpart, and inverted isomorphism in `(ii)`
**Issue.** (1) Statement `(i)` wrote `v \circ \operatorname{Spec}(\rho'[T])` instead of `v \circ \operatorname{Spec}(\rho'[T]/(T^2))` (ill-typed since `v` has domain $\operatorname{Spec}(R[T]/(T^2))$). (2) Statement `(iii)` wrote `\im H : \Lambda'\times\Lambda'\xrightarrow{\sim}\Z`, misusing `\xrightarrow{\sim}` on a bilinear form rather than stating it is a unimodular symplectic alternating form inducing $\Lambda'\xrightarrow{\sim}\Hom_\Z(\Lambda',\Z)$. (3) The proof cited `\cref{res:A.8.8}~(a)` (Moret-Bailly homogeneity) instead of `\cref{res:A.8.8}~(iii)` and `\cref{res:A.9.7}~(d)` for Appell--Humbert/complex uniformisation, and attributed rigidity solely to `\cref{res:A.9.7}~(a)`. (4) The proof of `(ii)` claimed $\Phi_s^{-1}\circ\mathrm{ex}$ is $z\mapsto w'z$ giving $\Lambda'=w'L_s$ — inverted! Since $d(\mathrm{ex})_0(w')=v_s=d(\Phi_s)_0(1)$, it is $\mathrm{ex}^{-1}\circ\Phi_s$ that has derivative $w'$ at $0$ and maps $L_s$ onto $\Lambda'=w'L_s$. Verbatim Lean evidence:
```lean
[def] GlobalTheory.IsVecOver  (Development/AbelianVarietyTheory/Statements/PrincipalLattices/LogHermFormOfUnitDiscriminant.lean:24-27, dom=1)
    24| def IsVecOver (f : R →+* R') {A : Over (Sp R)} {A' : Over (Sp R')} (φ : A'.left ⟶ A.left) (v : epsR R ⟶ A)
    25|     (v' : epsR R' ⟶ A') : Prop :=
    26|   v'.left ≫ φ = spMap (Chart.dualMapR f) ≫ v.left
[def] ReciprocityTheory.ChartRestriction.G.Geo.Tor.ThetaUnifAV  (ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/BirationalGeometry/ToroidalCompactification/ThetaUnifAV.lean:29-41, dom=1)
    37|       (∀ a b : u.Λ, (Ef a b : ℝ) = (hermForm Hm a b).im) ∧ Function.Bijective Ef ∧
```
**Fix applied.** Fixed both statement typos in `(i)` and `(iii)`, corrected the Appendix A citations to `\cref{res:A.8.8}~(iii)`, `\cref{res:A.9.7}~(d)`, and Mumford \S4, Cor.~1 / Faltings--Chai Ch.~I, \S1, and inverted $\Phi_s^{-1}\circ\mathrm{ex}$ to $\mathrm{ex}^{-1}\circ\Phi_s$ in `(ii)`.

---

### 9. `res:P5.S1.R13` — `major` — Gap in specialisation descent in `(i)`
**Issue.** The proof spread $\phi_\C$ to a finitely generated $\Bbbk$-subalgebra $R_0\subset\C$ and specialised $R_0\to\overline{\Bbbk}\subset\C$ over $\Bbbk$, claiming the specialised homomorphism agrees with $\phi_\C$ on $\Lie$. An arbitrary $\Bbbk$-homomorphism $R_0\to\overline{\Bbbk}\subset\C$ need not fix $\beta\in R_0$ (e.g., it may send $\beta\in\overline{\Bbbk}\setminus\Bbbk$ to a different Galois conjugate). Verbatim Lean proof:
```lean
[theorem] GlobalTheory.specialisation_numberField_and_countable_values  (Development/AbelianVarietyTheory/Proofs/CubicalLineBundles/SpecialisationNumberFieldAndCountableValues.lean:145-183, dom=1)
   145| theorem _root_.GlobalTheory.specialisation_numberField_and_countable_values :
   146|     ∀ (k : IntermediateField ℚ ℂ) [FiniteDimensional ℚ k] (R : Subalgebra k ℂ), R.FG →
   147|     ∀ (c r : R), r ≠ 0 →
   148|     (∃ (K₁ : IntermediateField k ℂ) (ρ : R →ₐ[k] K₁), FiniteDimensional k K₁ ∧ ρ r ≠ 0 ∧
   149|       (IsAlgebraic k c → (ρ c : ℂ) = c)) ∧
   150|     (∀ S : Set ℂ, S.Countable → (∀ ρ : R →ₐ[k] ℂ, ρ c ∈ S) → IsAlgebraic k c)
```
**Fix applied.** Replaced with the two-step proof matching `SpecialisationNumberFieldAndCountableValues.lean`: (1) every $\Bbbk$-homomorphism $\sigma:R_0\to\C$ sends $\beta$ into the countable set $S_\C=\Lambda(L_{1,s_0},L_{2,s_0})$, forcing $\beta$ to be algebraic over $\Bbbk$ (otherwise Nullstellensatz extension of $\Bbbk(\beta)\xrightarrow{\sim}\Bbbk(z)$ would place all $z\in\C\setminus\Qbar$ inside $S_\C$); (2) specialising $A_1=\Bbbk(\beta)\cdot R_0$ over $\Bbbk(\beta)$ via a maximal ideal and embedding $A_1/\mathfrak{m}\hookrightarrow\C$ over $\Bbbk(\beta)$ fixes $\beta$ and yields $K_\beta\subset\C$ finite over $\Bbbk$ with $(d\phi_{K_\beta})_0(v_{1,K_\beta})=\beta\,v_{2,K_\beta}$.

---

### 10–19. Minor findings (10)
10. **`res:P5.S1.R01` (`minor`)**: In `res:P5.S1.R01.rem`, added the one-clause explanation why $\sigma$ is non-real ($\operatorname{disc}\Kd=-d<0$) and cited `\cref{res:P5.S1.R08}~(i)` for $\Delta(L)\ne 0$.
11. **`res:P5.S1.R04` (`minor`)**: Specified `\cref{res:A.8.1}~(i)`.
12. **`res:P5.S1.R05` (`minor`)**: Replaced bare reserved letter `o(s-1)` with the explicit difference-quotient limits matching `GlobalTheory.QuadraticZeta.compare_expansions`, and specified `\cref{res:A.8.1}~(ii)`.
13. **`res:P5.S1.R07` (`minor`)**: Noted that $d\equiv 7\pmod{16}$ prime implies $d\equiv 3\pmod 4$ squarefree, hence $\operatorname{disc}\Kd=-d$.
14. **`res:P5.S1.R09` (`minor`)**: Explicitly concluded both equalities $L'=\{z'\in\C:\beta^{-1}\sigma(y)z'\in L\ \forall y\in\mathfrak{b}\}=\beta\,\sigma(\mathfrak{b}^{-1})L$ in `(ii)`, and added the fractional-ideal determinant justification via `\cref{res:P5.S1.R03}` and `\cref{res:P5.S1.R08}~(i)`.
15. **`res:P5.S1.R10` (`minor`)**: Specified `\cref{res:A.4.5}~(b),~(d)` together with `\cref{res:P5.S1.R09}~(i)` and `\cref{res:P5.S1.R08}~(iii)` in the proof, and repaired the garbled matrix-stabiliser phrasing in `res:P5.S1.R10.rem` (matching `GlobalTheory.isIntegral_modularJ_of_quadratic`).
16. **`res:P5.S1.R11` (`minor`)**: Noted $c_2\ne 0$ (since $16c_2^4=\Delta(W)\ne 0$) and that scaling by $(\delta_0,0,0,0)$ is an $F_0$-isomorphism preserving $j(W)\in\cO_{F_0}$ and $12$-torsion rationality.
17. **`res:P5.S1.R12` (`minor`)**: Added the local expansions $Z_0=X_0^3+O(X_0^4)$ justifying $\omega_W|_{0_E}=-dX_0|_{0_E}$ and $X/Z=z^{-2}+O(1)$, $Y/Z=-z^{-3}+O(z^{-2})$ justifying $-X_0=z+O(z^2)$.
18. **`res:P5.S1.R13` (`minor`)**: Specified `\cref{res:A.9.2}~(d)` in `(i)` and explicitly wrote out the lift $F(w'_1)=s(\alpha)w'_2$ on $\Lambda'_i=w'_i L_{i,s|_{\cO_\Bbbk}}$ in `(ii)` (matching `GlobalTheory.EllipticHom.multiplier_iff_exists_hom`).
19. **`res:P5.S1.R16` (`minor`)**: Stated the identification $\Kd\cong\sigma(\Kd)\subseteq\Bbbk\subseteq N$ before (1)–(4) in Step 1, verified $\Delta(\Lambda^\rho)=1$ and $\Delta(L_{0,s})=s(\Delta_I)\ne 0$ in Step 2, and noted in Step 4 that $\mathfrak{c}$ is invertible because $\cO_\Kd$ is a Dedekind domain and $\mathfrak{c}\ne(0)$.

---

## LEANREF POINTER AUDIT

All **10 unique `\LeanRef` targets** (11 total occurrences in `P5_S1_a.tex`) were batch-checked via `rhq.py sig` and individually read in full via `rhq.py src`:

| # | `\LeanRef` target | Unit | Exists & matches | Routine check |
|---|---|---|---|---|
| 1 | `GlobalTheory.QuadraticZeta.discr_eq` | `R02` | Yes (`ExistsIsKroneckerCharOfDiscr.lean:23-41`) | Genuine routine ($2\times 2$ trace-matrix determinant). |
| 2 | `GlobalTheory.QuadraticZeta.exists_ringHom` | `R02` | Yes (`ExistsIsKroneckerCharOfDiscr.lean:42-61`) | Genuine routine ($\Z$-basis ring homomorphism). |
| 3 | `GlobalTheory.LatticeInvariants.area_eq` | `R08` | Yes (`LatticeInvariantsPeriodPairDictionary.lean:61-91`) | Genuine routine (infimum over integer determinants). |
| 4 | `GlobalTheory.LatticeInvariants.discrete_of_eisG_ne_zero` | `R08` | Yes (`LatticeInvariantsPeriodPairDictionary.lean:94-116`) | Genuine routine (summable terms tend to $0$). |
| 5 | `GlobalTheory.LatticeInvariants.discr_of_cyclic` | `R08` | Yes (`LatticeInvariantsPeriodPairDictionary.lean:131-143`) | Genuine routine ($\zeta(4),\zeta(6)$ evaluation). |
| 6 | `GlobalTheory.exists_scale_of_j_eq` (2 uses) | `R08` | Yes (`LatticeDeterminedByInvariants.lean:55-91`) | Genuine routine (complex root/ratio extraction). |
| 7 | `GlobalTheory.HasRationalTorsion.exists_splitCurve_sq` | `R11` | Yes (`HasRationalTorsionIffMemRange.lean:327-350`) | **Fixed**: hid the $4$-torsion point construction $(\alpha\beta,\alpha\beta(\alpha+\beta))$ (`isSquare_neg`); now written out in Step 1 so the pointer covers only routine coordinate-change algebra. |
| 8 | `GlobalTheory.HasRationalTorsion.exists_deuringCurve` | `R11` | Yes (`HasRationalTorsionIffMemRange.lean:185-228`) | **Fixed**: hid the $3$-division cubic root trick $\delta_3=A_0+3B_0/z_0$; now written out in Step 1 so the pointer covers only routine coordinate-change algebra. |
| 9 | `GlobalTheory.HasRationalTorsion.exists_pow_twelve_eq_Δ` | `R11` | Yes (`HasRationalTorsionIffMemRange.lean:351-370`) | Genuine routine ($\delta_0=B_0\delta_3/(2c_2)$). |
| 10 | `GlobalTheory.IsIdealClassPoint.exists_lattice_eq` | `R16` | Yes (`LogPiSubMeanLogLatticeNormDisc.lean:10-54`) | Genuine routine (principal scaling between representatives of the same ideal class). |

Count: **10 checked**, **2 fixed** (misleading scope hiding real arguments), **0 broken/nonexistent**.

---

## CHANGED OR ADDED RESULTS

res:P5.S1.R08
res:P5.S1.R12

---

## LEDGER REMARKS

none

---

## REQUESTS TO OTHER FILES

none
