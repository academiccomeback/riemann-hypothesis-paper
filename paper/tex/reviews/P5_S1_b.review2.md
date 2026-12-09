# Review 2 (Stage B, Proof-Level Second Read): `P5_S1_b.tex`

## SUMMARY

All 5 numbered results (`res:P5.S1.R17`, `res:P5.S1.R18`, `res:P5.S1.R19`, `res:P5.S1.R20.L1`, `res:P5.S1.R20`), Remark `rem:P5.S1.R19.faltings`, all 41 `\Lean` roots, and all 10 unique `\LeanRef` targets (11 occurrences post-repair; 9 unique / 10 occurrences pre-repair) were verified line-by-line against the read-only Lean 4 source (`E:/Riemann Hypothesis/lean-archive/lean/src/`) and cited statements (`P2_S5.tex`, `P3_S4_a.tex`, `P5_S1_a.tex`, `P15_S1.tex`, `P15_S8.tex`, `P15_S9.tex`).

- **Results reviewed:** 5 (`P5.S1.R17`, `P5.S1.R18`, `P5.S1.R19`, `P5.S1.R20.L1`, `P5.S1.R20`)
- **Findings:** **0 blockers**, **2 majors**, **3 minors** (all repaired in place in `P5_S1_b.tex`)
- **Proofs repaired:** 2 (`res:P5.S1.R19`, `res:P5.S1.R20`)
- **Statements changed or added:** 0 (all 5 numbered statements match Lean exactly)
- **Ledger remarks added:** 0 (dependency cones checked via `rhq.py sql` / `rhx.py deps`: max `dom` = 56 for `meanPeriodAt`, 20 for `lineR_eq`, 17 for `cmCurve_of_uniformisation`, 16 for `mean_logMet_eq`, 15 for `exists_ell_pos`; no disguised outlines)
- **`\LeanRef` pointers audited:** 10 unique targets (11 occurrences); 2 precision/style fixes applied; 0 invalid pointers; all confirmed genuinely routine
- **Final compilation (`build_section.py ... --name P5_S1_b_rev2`):** OK, 8 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character"` lines, 0 overfull `\hbox` > 10pt (max 8.07pt), 0 internal undefined references, 0 non-ASCII characters.

---

## PROOF REVIEW

### Finding 1 — `P5.S1.R20` proof `(b)` — **major**

- **Issue:** In the final sentence of proof `(b)` (formerly line 113), the printed text claimed that `P5.S1.R15`~(b) equates $[M:\Q]^{-1}\sum_s\log\operatorname{area}(L_{0,s|_{\cO_\Bbbk}})$ with "the class-group mean of `\cref{res:P5.S1.R05}`~(iii), so $\log\nu(s)=\log\pi-\log\operatorname{area}(L_{0,s|_{\cO_\Bbbk}})$ and `(a)` give `(3)`." This is **off by $\log\pi$**: `\cref{res:P5.S1.R15}`~(b) equates the conjugate log-area average to $\frac{1}{6h_K}\sum_C\log(\operatorname{area}(\Lambda_C)^6\abs{\Delta(\Lambda_C)})$, which equals $\log\pi+\frac{1}{h_K}\sum_C\ell(\Lambda_C)=\log\pi+\frac{1}{h_K}\sum_C\log(4\pi\im(\tau_C)\abs{\eta(\tau_C)}^4)$, NOT $\frac{1}{h_K}\sum_C\ell(\Lambda_C)$. Subtracting from $\log\pi$ in $\log\nu(s)=\log\pi-\log\operatorname{area}(L_{0,s|_{\cO_\Bbbk}})$ is precisely what cancels $\log\pi$ to match the hypothesis of `(a)`.
- **Verbatim `rhq.py` evidence:**
  ```
  [theorem] GlobalTheory.log_pi_sub_mean_log_latticeNormDisc  (Development/AbelianVarietyTheory/Proofs/CubicalLineBundles/LogPiSubMeanLogLatticeNormDisc.lean:55-90, dom=10)
      55| theorem log_pi_sub_mean_log_latticeNormDisc :
      56|     ∀ (K : Type) [Field K] [NumberField K], Module.finrank ℚ K = 2 → ∀ (σ₀ : K →+* ℂ), ¬ ComplexEmbedding.IsReal σ₀ → ∀ (𝔟 : ClassGroup (𝓞 K) → nonZeroDivisors (Ideal (𝓞 K))), ∀ (Lc : ClassGroup (𝓞 K) → PeriodPair), (∀ C, ClassGroup.mk0 (𝔟 C) = C) → (∀ C z, z ∈ (Lc C).lattice ↔ ∃ a ∈ (𝔟 C : Ideal (𝓞 K)), z = σ₀ (a : K)) → ∀ (σ : K →+* ℂ) (τ : ClassGroup (𝓞 K) → ℍ), (∀ C, IsIdealClassPoint σ C (τ C)) → Real.log Real.pi - (∑ C, Real.log (|((Lc C).ω₁ * starRingEnd ℂ (Lc C).ω₂).im| ^ 6 * ‖(Lc C).g₂ ^ 3 - 27 * (Lc C).g₃ ^ 2‖)) / (6 * Fintype.card (ClassGroup (𝓞 K))) = (∑ C, -Real.log (4 * Real.pi * (τ C).im * ‖ModularForm.eta (τ C)‖ ^ 4)) / classNumber K
          (declaration spans 35 lines)
  ```
  and in `GlobalTheory.mean_log_lieNormSq_eq_mean_log_eta` (`MeanLogLieNormSqEqMeanLogEta.lean:87-99`):
  ```
      87|   rw [← log_pi_sub_mean_log_latticeNormDisc K hK σ₀ h₀ 𝔟 Lc h𝔟 hLc σ τ hτ, ← key]
      88|   have hlog : ∀ s : M →+* ℂ, Real.log (n s) = Real.log Real.pi -
      89|       Real.log |((L₀ (s.comp (algebraMap (𝓞 M) M))).ω₁ *
      90|         starRingEnd ℂ (L₀ (s.comp (algebraMap (𝓞 M) M))).ω₂).im| := by
  ```
- **Fix applied:** Displayed the two-step identity explicitly:
  $$\frac{1}{[M:\Q]}\sum_{s\colon M\to\C}\log\operatorname{area}(L_{0,s|_{\cO_\Bbbk}})=\frac{1}{6h_K}\sum_C\log\bigl(\operatorname{area}(\Lambda_C)^6\abs{\Delta(\Lambda_C)}\bigr)=\log\pi+\frac{1}{h_K}\sum_C\log\bigl(4\pi\im(\tau_C)\,\abs{\eta(\tau_C)}^4\bigr)$$
  via `\cref{res:P5.S1.R01}`~(c) and `\cref{res:P5.S1.R05}`~(iii), so subtracting from $\log\pi$ in $\log\nu(s)=\log\pi-\log\operatorname{area}(L_{0,s|_{\cO_\Bbbk}})$ cancels $\log\pi$ and supplies the exact hypothesis of `(a)`.

---

### Finding 2 — `P5.S1.R20` proof `(c)` — **major**

- **Issue:** Proof `(c)` (formerly line 115) omitted several essential steps of the argument:
  1. **Missing descent from $\C$ to $\cO_M$ for adjointness:** It evaluated an unquantified $H_s$ "on complex fibres" and jumped directly to $D_2(\mathcal L;\alpha(z)\circ p_1,p_2)\cong D_2(\mathcal L;p_1,\alpha(\bar z)\circ p_2)$ on $A\times_{\cO_M}A$ without explaining why complex-fibre Weil-pairing adjointness descends to an isomorphism of line bundles over $\operatorname{Spec}\cO_M$ (in Lean: `lamEq_act_bar` $\to$ `lamEq_weilEq_over_ring` $\to$ `lbIso_of_field`, classically via rigidified $\mathrm{Pic}^0$ classification by $A^\vee/\cO_M$ and extension over the Dedekind base `\cref{res:A.9.7}`~(a)(ii),(e)).
  2. **Missing biadditivity calculation for $D_2(\mathcal L';y_1,y_2)\cong D_2(\mathcal L;y_1,y_2)$:** The core calculation expanding $D_2(\mathcal L';y_1,y_2)$ via biadditivity and symmetry of $D_2(\mathcal L;\cdot,\cdot)$, adjointness, and $\alpha(\omega_E)+\alpha(\overline{\omega_E})=\mathrm{id}_A$ was stated without derivation, as were rigidification $e^*\mathcal L'\cong\cO_{\operatorname{Spec}\cO_M}$ and symmetry $[-1]^*\mathcal L'\cong\mathcal L'$.
  3. **Omitted transfer of adjointness and `KTriv` to $\mathcal L'$:** After replacing $\mathcal L$ by $\mathcal L'$, the proof never stated that $\mathcal L'$ inherits adjointness $D_2(\mathcal L';\alpha(z)\circ p_1,p_2)\cong D_2(\mathcal L';p_1,\alpha(\bar z)\circ p_2)$ from $D_2(\mathcal L';y_1,y_2)\cong D_2(\mathcal L;y_1,y_2)$ or why $(A,\mathcal L')$ remains principally polarised ($\ker\lambda_{\mathcal L'}=\ker\lambda_{\mathcal L}=0$) and keeps a Lie squared norm at every $s$.
  4. **Implicit steps for $\alpha_M$, $\overline{\omega_E}=1-\omega_E$, and $(\mathcal L')^{\otimes2}\cong\mathcal L^{\otimes2}$:** Did not note $\Z[\omega_E]\cong\Z[X]/(X^2-X+\frac{1+d}{4})$, why CM conjugation negates $2\omega_E-1$, or why rigidified symmetric bundles satisfy $[2]^*\mathcal M\cong\mathcal M^{\otimes4}$ and $D_2(\mathcal M;\mathrm{id}_A,\mathrm{id}_A)\cong\mathcal M^{\otimes2}$.
- **Verbatim `rhq.py` evidence:**
  From `GlobalTheory.CurveAdjoint.lamEq_act_bar` (`CmActionPolarisedCurveAdjointConj.lean:126-141`):
  ```
     126|   let j : OK H →+* ℂ := RingHom.mk' ⟨⟨c, hone⟩, hmul⟩ hadd
     127|   have hj : c y = starRingEnd ℂ (c x) := map_bar H j x y hxy
     128|   have hQ : WeilEq Q.L (w x) (𝟙 Q.A) Q.L (𝟙 Q.A) (w y) (𝟙 (Sp ℂ)) := by
     129|     rw [GlobalTheory.T.weilEq_iff_hermForm_eq_complex hT hL Q Q Q Q u u u u Hm Hm χ χ hAH hAH (w x) (𝟙 Q.A) (𝟙 Q.A) (w y)
     130|       (c x • LinearMap.id) LinearMap.id LinearMap.id (c y • LinearMap.id)
     131|       (fun z => by simpa using hlift x z) (fun z => by simp) (fun z => by simp) (fun z => by simpa using hlift y z)]
     132|     intro z v
     133|     simp [hermForm, hj, smul_dotProduct, Matrix.mulVec_smul, dotProduct_smul, star_smul]
     134|   have hP : WeilEq P.L (a.act x) (𝟙 P.A) P.L (𝟙 P.A) (a.act y) (spMap σ) := by
     ...
     140|   exact (GlobalTheory.PairingFibre.lamEq_weilEq_over_ring hL R P P P P (a.act x) (𝟙 P.A) (𝟙 P.A) (a.act y)
     141|     (a.hom x) inferInstance inferInstance (a.hom y) ℂ σ).2 inferInstance hσ hP
  ```
  From `GlobalTheory.PrimNorm.exists_normalised_bundle` (`ExistsPrimitiveNormalisation.lean:330-342,360-369`):
  ```
     330| theorem exists_normalised_bundle (hG : Out.GlobalFnsSt) (hB : IsAbelianScheme B) (hM : M.IsLB)
     331|     (hT : ∃ t : LB.Gen (Theta B M), t.IsGen) (w w' : B ⟶ B) [IsMonHom w] [IsMonHom w'] (hw : w * w' = 𝟙 B)
     332|     (ha : LBIso (cubeLB B ![fst B B ≫ w, snd B B] M) (cubeLB B ![fst B B, snd B B ≫ w'] M)) :
     333|     ∃ (P : RigLB B) (_ : CubicalStr B P), P.L = cubeLB B ![𝟙 B, w] M ∧ P.IsSymmetric ∧
     334|       ∀ (T : Over S) (x y : T ⟶ B), LBIso (cubeLB B ![x, y] P.L) (cubeLB B ![x, y] M) := by
  ```
  From `GlobalTheory.CM.EllExists.exists_ell_pos` (`ExistsCmEllipticCurveIntegersWithPeriod.lean:139-146`):
  ```
     139|   refine ⟨M, inferInstance, ω, ⟨P', hg, a, v, hv, hc, GlobalTheory.T.cmAction_polarisedCurve_adjoint_conj hU hL E H (𝓞 M) _ P' a hσ hg, h₇⟩, -meanLog M n,
     140|     hω ▸ hw, fun Q ψ hψ u => ?_, ⟨n, fun s => ⟨hn0 s, fun r => ⟨key s r, fun e => ?_⟩⟩, rfl⟩, hx⟩
     141|   · refine isQuadLattice_of_isGrpPullback hU hL P hg _ (fun Q ψ hψ u => ?_) Q (hψ.1.trans hg) ψ hψ.2.1 u
     ...
     145|   · obtain ⟨r', hr'⟩ := exists_isLieNormSq hU hL.polBaseChange P' hvt (s.comp (algebraMap (𝓞 M) M))
     146|     rwa [e, ← key s r' hr']
  ```
- **Fix applied:** Rewrote proof `(c)` into three explicit paragraphs covering: (1) $\Z[\omega_E]\cong\Z[X]/(X^2-X+\frac{1+d}{4})$, $\alpha_M$, Dedekind extension $\alpha$ (`A.9.7`~(e)), and $w\in\cO_M$; (2) CM conjugation $\overline{\omega_E}=1-\omega_E\in\Z[\omega_E]$, complex fibre along $\iota\colon\cO_M\hookrightarrow\C$ with $H_\iota$, $c(\bar z)=\overline{c(z)}$, $H(c(z)z_1,z_2)=H(z_1,c(\bar z)z_2)$, and descent of $D_2(\mathcal L;\alpha(z)\circ p_1,p_2)\cong D_2(\mathcal L;p_1,\alpha(\bar z)\circ p_2)$ to $A\times_{\cO_M}A$ via rigidified $\mathrm{Pic}^0$ / $A^\vee/\cO_M$ (`A.9.7`~(a)(ii),(e)); (3) explicit biadditivity-symmetry-adjointness display for $D_2(\mathcal L';y_1,y_2)\cong D_2(\mathcal L;y_1,y_2)$, rigidification, symmetry, primitivity, transfer of adjointness to $\mathcal L'$, $(\mathcal L')^{\otimes2}\cong\mathcal L^{\otimes2}$ via $[2]^*\mathcal M\cong\mathcal M^{\otimes4}$, trivial kernel of $\lambda_{\mathcal L'}=\lambda_{\mathcal L}$, preservation of `(2)` (with existence via `R12`~(iii)) and `(3)`, and preservation of `(1)` by $\C$-linear equivalence of uniformisations of $A_\C(\C)$.

---

### Finding 3 — `P5.S1.R20` proof `(b)` — **minor**

- **Issue:** Several small precision/notation flaws in proof `(b)`: (i) wrote $L_{0,\iota_M}$ instead of $L_{0,\iota_\Bbbk}$ (since $L_{0,s}$ is indexed over $s\colon\cO_\Bbbk\to\C$); (ii) used reserved letter $t_C$ for the Lie basis of $Q_C$; (iii) did not explicitly state $\Delta(L_{C,s})=s(\delta_C)$ ($\delta_C=1$) or the $\cO_K$-endomorphisms needed for condition `(1)` of `\cref{res:P5.S1.R15}`~(b); (iv) omitted why any arbitrary holomorphic uniformisation $\mathrm{ex}\colon\C/\Lambda'\xrightarrow{\sim} P'(\C)$ has $d(\mathrm{ex})_0$ an isomorphism and unimodular $\im H_s$ (comparing with the rigidified uniformisation of `R12`~(iii)) and why equal Lie derivatives imply $W^2+\frac{1+d}{4}\mathrm{id}_{A_M}=W$ over $M$ (equal $\C$-linear lifts on the universal cover along $M\hookrightarrow\C$).
- **Verbatim `rhq.py` evidence:**
  From `GlobalTheory.AnyUnif.tangent_and_unimodular` (`HolomorphicUniformizationTangentUnimodularRiemann.lean:29-33`):
  ```
      29| theorem tangent_and_unimodular : ThetaUnifAV → ∀ (P : Out.PolAV (Sp ℂ)) (u : HolUnif P.A P.L P.g),
      30|     (∀ v, IsTangent v → ∃! w, u.IsDiff w v) ∧ (∀ w, ∃! v, IsTangent v ∧ u.IsDiff w v) ∧
      31|     ∀ (Hm : Matrix (Fin P.g) (Fin P.g) ℂ) (χ : u.Λ → ℂ), u.IsAH Hm χ →
      32|       ∃ Ef : LinearMap.BilinForm ℤ u.Λ, (∀ a b : u.Λ, (Ef a b : ℝ) = (hermForm Hm a b).im) ∧
      33|         Function.Bijective Ef := by
  ```
- **Fix applied:** Corrected $L_{0,\iota_M}\to L_{0,\iota_\Bbbk}$, renamed $t_C\to v_C$, explicitly verified all four conditions of `P5.S1.R15`~(b), explained the $\C$-linear lift equality for $W^2+\frac{1+d}{4}\mathrm{id}_{A_M}=W$, explained the comparison of an arbitrary uniformisation against `R12`~(iii), noted $H_s>0$, and cited `P5.S1.R08`~(i) for $\operatorname{area}(L_{0,s|_{\cO_\Bbbk}})=\abs{\im(\varpi_1\overline{\varpi_2})}$.

---

### Finding 4 — `P5.S1.R20` proof `(a)` — **minor**

- **Issue:** Proof `(a)` wrote "Since $d>4$ is squarefree with $d\equiv3\pmod4$, $d_K=-d$ and $\rd_K=\sqrt d$ (formalized as `\LeanRef{GlobalTheory.rootDiscr\_eq\_sqrt}`)." However, `GlobalTheory.rootDiscr_eq_sqrt` assumes `hD : discr K = -d` and proves only `rootDiscr K = √d`; the deduction `discr K = -d` is proved by `GlobalTheory.discr_eq_neg_of_sq_eq`.
- **Verbatim `rhq.py` evidence:**
  ```
  [theorem] GlobalTheory.discr_eq_neg_of_sq_eq  (Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/DedekindZetaEqSumRealEisenstein.lean:291-324, dom=1)
     291| theorem discr_eq_neg_of_sq_eq (h2 : finrank ℚ K = 2) (hsq : Squarefree d) (hd : d % 4 = 3)
     292|     {r : K} (hr : r ^ 2 = -d) : discr K = -d
          (declaration spans 33 lines)
  [theorem] GlobalTheory.rootDiscr_eq_sqrt  (Development/AbelianVarietyTheory/Proofs/CubicalLineBundles/OneMulConjFracOneEqInvDifferent.lean:185-188, dom=1)
     185| theorem rootDiscr_eq_sqrt (h2 : finrank ℚ K = 2) (hD : discr K = -d) : rootDiscr K = √d
          (declaration spans 3 lines)
  ```
- **Fix applied:** Split the pointer cleanly into `$d_K=-d$ (formalized as \LeanRef{GlobalTheory.discr\_eq\_neg\_of\_sq\_eq}) and hence $\rd_K=\sqrt d$ (formalized as \LeanRef{GlobalTheory.rootDiscr\_eq\_sqrt})`.

---

### Finding 5 — `P5.S1.R19` proof `(ii)` — **minor**

- **Issue:** Proof `(ii)` cited `\LeanRef{...mem\_imI\_iff}` directly as a mathematical premise ("by `\cref{res:P5.S1.R18}`~(ii) and `\LeanRef{...mem\_imI\_iff}`") rather than pointing to the mathematical criterion already proved in `P5.S1.R18`~(ii), and did not explicitly note why $y\in\ell_\tau(M)\implies y\in\ell_\tau(M\cdot M_0)$ or why $c_\tau\in\ell_\tau(M)$ (both follow from the integrality criterion in `ellT_eq_span`).
- **Verbatim `rhq.py` evidence:**
  From `GlobalTheory.MeanPeriodGenerator.ellT_eq_span` (`MeanLogMetricGeneratorEqMeanPeriod.lean:23-44`):
  ```
      24|     have hx' : (⟨(x : ℂ), (le_sup_left : M ≤ M ⊔ M₀) x.2⟩ : (M ⊔ M₀ : IntermediateField ℚ ℂ)) ∈
      25|         TaylorLogMetric.ellT D (M ⊔ M₀) τ := by
      26|       rw [GlobalTheory.Glob.mem_ellT_iff hM']
      27|       exact (GlobalTheory.Glob.mem_ellT_iff hM τ x).1 hx
      ...
      40|   · rw [Submodule.span_singleton_le_iff_mem, GlobalTheory.Glob.mem_ellT_iff hM]
      41|     have := (GlobalTheory.Glob.mem_ellT_iff hM₀ τ s).1 (hs ▸ Submodule.mem_span_singleton_self s)
      42|     rw [hsc] at this
      43|     exact this
  ```
- **Fix applied:** Rewrote the reference as "by `\cref{res:P5.S1.R18}`~(ii) together with the fractional-ideal criterion of its proof (since $(\mathfrak b^{-1}\mathfrak D_{E/\Kd})^{-1}=\bar{\mathfrak b}^{-1}=\overline{\mathfrak b^{-1}}$; formalized as `\LeanRef{...mem\_imI\_iff}`)", noted $c_\tau\in\ell_\tau(M')$ for the reverse inclusion, noted $y\in\ell_\tau(M)\implies y\in\ell_\tau(M\cdot M_0)$ and $c_\tau\sigma_\tau(\bar\alpha)\in\cO_{M_0}\cap M\subseteq\cO_M\implies c_\tau\in\ell_\tau(M)$, and added `\sloppy` to `\begin{proof}` to eliminate an overfull line on the long `\LeanRef`.

### Units Verified Clean Without Repair

- **`P5.S1.R17`**: All definitions (`logOmVal`, `chK`, `logDerivativeAtOne`, `mmM`, `ellT`, `logMet`, `meanLogOm`, `Host.rdE`, `Host.v`, `Host.AA0`, `logOmVal_eq`) verified exact; totality conventions guarded.
- **`P5.S1.R18`**: Parts `(i)`--`(iv)` and their complete proofs (including the induced CM type, left multiplication by $\mathrm{gal}(g)$ on $\Pl$, Dedekind linear-independence orthogonality $\sum_l\sigma_\tau(e_l)\sigma_\kappa(e'_l)=\delta_{\tau,\kappa}$, projective dual-basis substitution $\sum_\iota\sigma_\tau(\beta_\iota)\sigma_\kappa(z_\iota)=\delta_{\tau,\kappa}$, index identity, and tower formula) verified step-by-step against Lean with zero errors.
- **`P5.S1.R19`~(i) and Remark `rem:P5.S1.R19.faltings`**: Algebra, signs (`+2\deg`), and `\LeanRef` verified exact.
- **`P5.S1.R20.L1`**: Parts `(a)`--`(b)` and their complete proofs verified step-by-step (signs, factor of 2, tower formula, embedding restriction) against `lineHerm`, `deg_lineHerm`, `two_mul_deg_lineHerm_different`, `absNorm_extendedHom`, `exists_fractionalIdeal_eq_span_image`, `meanLog_comp`, `log_absNorm_conjFrac`, `log_rootDiscr_tower` with zero errors.

---

## LEANREF POINTER AUDIT

- **Total checked:** 10 unique `\LeanRef` targets across 11 occurrences (9 pre-existing unique targets across 10 occurrences + 1 newly added verified target `GlobalTheory.discr_eq_neg_of_sq_eq`).
- **Missing / broken targets:** 0 (every target verified via `rhq.py sig` and `rhq.py src`).
- **Misleading / non-routine targets:** 0 (all 10 targets are short, self-contained routine verifications with `dom` between 1 and 6).
- **Pointers fixed (2):**
  1. `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.B5.mem_imI_iff` (second occurrence in `P5.S1.R19`~(ii)): reformatted from bare citation into `(formalized as \LeanRef{...})` pointing to the mathematical criterion of `P5.S1.R18`~(ii).
  2. `GlobalTheory.rootDiscr_eq_sqrt` (in `P5.S1.R20`~(a)): split the claim so `$d_K=-d$` points to `GlobalTheory.discr_eq_neg_of_sq_eq` (`dom=1`, 33 lines) and `$\rd_K=\sqrt d$` points to `GlobalTheory.rootDiscr_eq_sqrt` (`dom=1`, 3 lines).

| # | Unit | Declaration | `dom` | Verdict |
|---|---|---|---:|---|
| 1 | `P5.S1.R18`~(i) | `GlobalTheory.InducedType.galK_bijective` | 3 | Valid & routine |
| 2 | `P5.S1.R18`~(ii) | `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.B5.dual_eq_inv_mul_different` | 1 | Valid & routine |
| 3 | `P5.S1.R18`~(ii), `P5.S1.R19`~(ii) | `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.B5.mem_imI_iff` | 6 | Valid & routine (R19~(ii) formatting fixed) |
| 4 | `P5.S1.R18`~(iii) | `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.B5.map_mulLeft_den_span_image_eq_map_num` | 2 | Valid & routine |
| 5 | `P5.S1.R18`~(iii) | `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.B5.absNorm_galois_smul'` | 1 | Valid & routine |
| 6 | `P5.S1.R19`~(i) | `GlobalTheory.isKroneckerChar_quadraticChar` | 1 | Valid & routine |
| 7 | `P5.S1.R20`~(a) | `GlobalTheory.discr_eq_neg_of_sq_eq` | 1 | Valid & routine (added for $d_K=-d$) |
| 8 | `P5.S1.R20`~(a) | `GlobalTheory.rootDiscr_eq_sqrt` | 1 | Valid & routine (scoped to $\rd_K=\sqrt d$) |
| 9 | `P5.S1.R20`~(b) | `GlobalTheory.ringOfIntegers_sqrt_neg_three_mod_four` | 1 | Valid & routine |
| 10 | `P5.S1.R20`~(b) | `GlobalTheory.half_one_add_sqrt_quadratic` | 1 | Valid & routine |

---

## CHANGED OR ADDED RESULTS

none

---

## LEDGER REMARKS

none

---

## REQUESTS TO OTHER FILES

none
