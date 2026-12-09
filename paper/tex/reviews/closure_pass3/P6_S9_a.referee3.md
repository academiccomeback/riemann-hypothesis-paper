# Pass 3 Referee Report: `P6_S9_a`

Blind Lean unfolding completed first in `paper/tex/build/scratch_ref3_P6_S9_a/blind_lean_notes.md` before reading `P6_S9_a.tex`, `P6_S9_a.closure.md`, or `CLOSURE (PASS 3)` of `P6_S9_a.evidence.md`.
Build verification after repairs: `build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P6_S9_a.tex" --name P6_S9_a_g`: OK, 45 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines in `main.log`, 0 non-ASCII characters, 41/41 external references verified in `label_index.tsv`.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P6.S9.R01.L12` | `GlobalTheory.T.torsionPoint_localHeight_eq_one` | `DEVIATION` | Defined $c(v), x_W(v)$ via an extension $\iota \colon \C \cong \C_p$ of $\lambda$ without stating $(U^\Lambda_v\sigma^\ast_\Lambda)(0), \wp_\Lambda(v) \in \Qbar$ (so matching Lean's `cval`/`xAt` defined via `lamC g.lam` was left implicit); omitted unused formal-group fields `wq, ex` and added $\abs u_p = 1$. | Added explicit algebraicity of $(U^\Lambda_v\sigma^\ast_\Lambda)(0)$ and $\wp_\Lambda(v)$ in statement and proof (from `res:P6.S2.R06b`~(i) and `res:P6.S2.R06b.L3`~(i)), so $c(v)$ and $x_W(v)$ depend only on $\lambda$. |
| `res:P6.S9.R01.L13` | `GlobalTheory.ThetaJets.jetsPh_all` | `EXACT` | Matches `GL3Theta.jetsPh` clause-for-clause in (a) and strengthens with `GL3Theta.splitZero` and `ThetaParam.theta_param_integral` in (b). | None to statement. |
| `res:P6.S9.R01.L14` | `GlobalTheory.PullBackSplit.pull_back_split` | `EXACT` | Unconditional form dropping `Inp D` (proved for all $D$). | None to statement. |
| `res:P6.S9.R01.L15` | `GlobalTheory.T.torsionTranslate_theta_jets_denominator_bound` | `EXACT` | Unconditional form dropping `Inp D`; matches every hypothesis and bound. | None to statement. |
| `res:P6.S9.R01.L6` | `GlobalTheory.ProductJets.jets_translate_product` | `DEVIATION` | Pre-existing (`reported_only`; statement unchanged in Pass 3): specialises the curve ideal $\mathfrak c$ to $\cO_\Kd$ per the section Notation and omits `Inp D`. | None (pre-existing section convention). |
| `res:P6.S9.R01.L16` | `GlobalTheory.T.weilRepresentation_comm_heisenbergIntertwiner` | `WRONG` | In part (a), $e_0$ appeared unquantified ("for $(\mathfrak c,\delta,\mathsf a,\mathsf d,e_0)$"); moreover `(W1),(W3)` and $\mathrm{La}(L,L')$ were defined in Notation only for a fixed pair $\mathcal P$ with $\mathfrak c = \cO_\Kd$, not for general $\mathfrak c$. | Defined $\mathrm{La}(L,L')$, $\mathrm{La}_0$, $\mathrm{La}_\beta$, $\mathcal T_{\mathfrak c,\delta,\mathsf a,\mathsf d}$ and general-$\mathfrak c$ Weil representations before `L16`; quantified $e_0 \colon V_{\mathsf a,\mathsf d} \to \C$ and specified $\mathcal T_{\mathfrak c,\delta,\mathsf a,\mathsf d}$ in `L16`~(a). |
| `res:P6.S9.R01.L17` | `GlobalTheory.T.thetaTripleConstant_eq_neg_one_pow` | `EXACT` | Matches first root in (b) (unfolded `Trip` and `TriDat` clause-by-clause), plus proved (a) (`NormGauss.finsum_norm_neg`) and (c) (`thetaTripleData_of_neighbourTriple`, `thetaTripleDiagonalData_of_selfDualNeighbourTriple`). | None to statement (repaired $h_E$ definition and proof of (c) in Proof Review). |
| `res:P6.S9.R01.L18` | `GlobalTheory.T.weilRepresentation_vacuum_sign_inert_places` | `EXACT` | Matches `odd3 D` unconditionally (also handles $e_0 = 0$). | Clarified via the general-$\mathfrak c$ Weil representation definition added before `L16`. |
| `res:P6.S9.R01.L11` | `GlobalTheory.T.vacuum_under_adelic_pair_modulus_one` | `DEVIATION` | Pre-existing (`reported_only`; statement unchanged in Pass 3): specialises to a definite theta pair ($\mathfrak c = \cO_\Kd$) and omits `Inp D`. | None (pre-existing section convention). |
| `res:P6.S9.R01.L19` | `GlobalTheory.T.absNorm_cmPrime_inertPrime_sign` | `EXACT` | Matches first root in (a) clause-for-clause (including $v_\ell(0)=0, \mathrm{sgn}(0)=1$), plus proved (b) and (c). | None to statement. |
| `res:P6.S9.R01.L20` | `GlobalTheory.EquivConst.const_of_equivariant` | `EXACT` | Matches first root in (b) clause-for-clause (commuting with $\mathrm{scal}(b)$ for $b \in \cO_E$ is equivalent to $b \in E$ by $\C$-linearity of $u$), plus proved (a) (`HermGauss.gauss_sum_sign`). | None to statement. |
| `res:P6.S9.R01.L21` | `GlobalTheory.OddRank.exact_equivariance` | `WRONG` | Used undefined $\mathcal P$ ($F \in \mathcal T_{\mathcal P}$ and characters $\chi_{\mathcal P},\chi'_{\mathcal P}$) for an arbitrary curve ideal $\mathfrak c$, when $\mathcal P$ is not a parameter of `L21` and $\mathcal T_{\mathcal P}$ was defined for $\mathfrak c = \cO_\Kd$. (Mathematically matches the stronger `OddRank.oddEq_of_mem`.) | Replaced $\mathcal T_{\mathcal P}$ by $\mathcal T_{\mathfrak c,\delta,\mathsf a,\mathsf d}$ and $\chi_{\mathcal P},\chi'_{\mathcal P}$ by $\chi,\chi'$ in statement and proof. |
| `res:P6.S9.R01.L3` | `GlobalTheory.T.definiteThetaPair_terms_norms_independent_representatives` | `DEVIATION` | Pre-existing (`reported_only`; statement unchanged in Pass 3): specialises curve ideal $\mathfrak c$ to $\cO_\Kd$, omits `Inp D`, and adds immediate $\norm{\mathcal P} \ge 0$. | None (pre-existing section convention). |

### Verbatim `rhq.py` evidence for every `DEVIATION` and `WRONG`

- **`res:P6.S9.R01.L12` (`DEVIATION`):**
```lean
[theorem] GlobalTheory.T.torsionPoint_localHeight_eq_one  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/TorsionPointLocalHeightEqOneStatement.lean:12-14, dom=30)
    12| theorem _root_.GlobalTheory.T.torsionPoint_localHeight_eq_one : ∀ (D : D7) (p : ℕ) [Fact p.Prime] (cc : Ideal (𝓞 D.host.K)) (δ : ℂ) (g : GL3Theta.G1 p), GL3Theta.At D cc δ g → ∀ v : ℂ, InRationalLattice g.abelian₂ v → v ∉ g.abelian₂ → ‖GlobalTheory.ThetaTransl.cval g v‖ ^ 2 * max 1 ‖xAt g v‖ = 1
[def] GlobalTheory.ThetaTransl.cval  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/Cval.lean:18-19, dom=1)
    18| def cval (g : GL3Theta.G1 p) (s : ℂ) : ℂ_[p] := lamC g.lam (U1 g.abelian₂ s (sgStar g.abelian₂) 0)
[def] GlobalTheory.EvenTheta.xAt  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/DifferentiableSqTh.lean:32-34, dom=1)
    32| def xAt {p : ℕ} [Fact p.Prime] (g : GL3Theta.G1 p) (v : ℂ) : ℂ_[p] :=
    33|   ((g.C.u⁻¹ : ℂ_[p]ˣ) : ℂ_[p]) ^ 2 * (lamC g.lam (wpF g.abelian₂ v) - g.C.r)
```

- **`res:P6.S9.R01.L6` (`DEVIATION`, `reported_only`):**
```lean
[theorem] GlobalTheory.ProductJets.jets_translate_product  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/JetsTorsionTranslatesCmThetaProduct.lean:268-302, dom=126)
   268| theorem jets_translate_product : ∀ (D : D7), Inp D → ∀ (p : ℕ) [Fact p.Prime] (lam : Qbar →+* ℂ_[p]) (cc : Ideal (𝓞 D.host.K)) (δ : ℂ), Crv D cc δ → Nat.Coprime (Ideal.absNorm cc) p → ∀ t0, GL3Theta.IsTwoTorsionPointUnkilled D (lamOf D cc δ) t0 → ∀ (a d r : ℕ) (b : Fin r → Matrix (Fin d) (Fin a) D.host.E), OnB D b → LocBasis D p (YYl D (stdL D a) (stdL D d)) b → ∀ (s : VC D a d) (Nn : ℕ), 0 < Nn → Nn • s ∈ LaB D (tor0 D cc δ) b → (p ∣ Nn → SplitIn D p) → ∀ (n : ℕ) (y : Fin n → Matrix (Fin d) (Fin a) D.host.E), (∀ i, y i ∈ YYl D (stdL D a) (stdL D d)) → iteratedFDeriv ℂ n (U D (tor0 D cc δ) s (pullB D (tor0 D cc δ) b (GL3Theta.th0 (lamOf D cc δ) t0))) 0 (fun i => embV D (tor0 D cc δ) (y i)) ∈ Qbar ∧ ‖lamC lam (iteratedFDeriv ℂ n (U D (tor0 D cc δ) s (pullB D (tor0 D cc δ) b (GL3Theta.th0 (lamOf D cc δ) t0))) 0 (fun i => embV D (tor0 D cc δ) (y i)))‖ ≤ (‖(Nn : ℂ_[p])‖⁻¹) ^ n * (if p = D.host.d then (p : ℝ) ^ ((n : ℝ) / 4) else 1)
```

- **`res:P6.S9.R01.L16` (`WRONG`):**
```lean
[theorem] GlobalTheory.T.weilRepresentation_comm_heisenbergIntertwiner  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/WeilRepresentationCommHeisenbergIntertwinerStatement.lean:7-9, dom=1)
     7| theorem _root_.GlobalTheory.T.weilRepresentation_comm_heisenbergIntertwiner : ∀ (D : D7) (cc : Ideal (𝓞 D.host.K)) (δ : ℂ), Crv D cc δ → δ ≠ 0 → ∀ (N N' : ℕ) (e0 : VC D N N' → ℂ) (W : WeilO D cc δ N N' e0) (g h k : GA D N) (g' h' k' : GA D N') (L₁ L₂ M₁ M₂ : Lat D N) (L₁' L₂' M₁' M₂' : Lat D N'), Moves D (h : GL (Fin N) (AE D)) L₁ → Moves D (h' : GL (Fin N') (AE D)) L₁' → Moves D ((g * h : GA D N) : GL (Fin N) (AE D)) L₂ → Moves D ((g' * h' : GA D N') : GL (Fin N') (AE D)) L₂' → Moves D (k : GL (Fin N) (AE D)) M₁ → Moves D (k' : GL (Fin N') (AE D)) M₁' → Moves D ((g * k : GA D N) : GL (Fin N) (AE D)) M₂ → Moves D ((g' * k' : GA D N') : GL (Fin N') (AE D)) M₂' → ∀ F ∈ Th D (tor0 D cc δ) L₁ L₁', W.Om g g' (Iop D (tor0 D cc δ) (La D (tor0 D cc δ) L₁ L₁') (La D (tor0 D cc δ) M₁ M₁') F) = Iop D (tor0 D cc δ) (La D (tor0 D cc δ) L₂ L₂') (La D (tor0 D cc δ) M₂ M₂') (W.Om g g' F)
```

- **`res:P6.S9.R01.L11` (`DEVIATION`, `reported_only`):**
```lean
[theorem] GlobalTheory.T.vacuum_under_adelic_pair_modulus_one  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/VacuumUnderAdelicPairModulusOneStatement.lean:8-10, dom=1)
     8| theorem _root_.GlobalTheory.T.vacuum_under_adelic_pair_modulus_one : ∀ (D : D7), Inp D → ∀ (cc : Ideal (𝓞 D.host.K)) (δ : ℂ), Crv D cc δ → ∀ (N N' : ℕ), Even (N * N') → ∀ e0 ∈ Th D (tor0 D cc δ) (stdL D N) (stdL D N'), ∀ (W : WeilO D cc δ N N' e0) (g : GA D N) (g' : GA D N') L₁ L₁', Moves D (g : GL (Fin N) (AE D)) L₁ → Moves D (g' : GL (Fin N') (AE D)) L₁' → ∃ c : ℂ, Mod1All c ∧ (W.Om g g' e0 = fun z => c * Iop D (tor0 D cc δ) (La0 D (tor0 D cc δ) N N') (La D (tor0 D cc δ) L₁ L₁') e0 z) ∧ ∀ (p : ℕ) [Fact p.Prime] (lam : Qbar →+* ℂ_[p]) (k' : GA D N'), k' ∈ intG D N' → TrivAt D p (g : GL (Fin N) (AE D)) → TrivAt D p ((g' * k' : GA D N') : GL (Fin N') (AE D)) → ‖lamC lam c‖ = 1
```

- **`res:P6.S9.R01.L21` (`WRONG`):**
```lean
[theorem] GlobalTheory.OddRank.exact_equivariance  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/InertPrimeOrderParitySignRadicalIntegralForm.lean:457-460, dom=1)
   457| theorem exact_equivariance : ∀ (D : D7) (cc : Ideal (𝓞 D.host.K)) (δ t0 : ℂ) (N N' : ℕ) (e0 : VC D N N' → ℂ),
   458|     Crv D cc δ → GL3Theta.IsTwoTorsionPointUnkilled D (lamOf D cc δ) t0 → Even (N * N') → oddE0 D cc δ t0 N N' e0 → oddEq D cc δ N N' e0
[theorem] GlobalTheory.OddRank.oddEq_of_mem  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/InertPrimeOrderParitySignRadicalIntegralForm.lean:440-456, dom=116)
   440| theorem oddEq_of_mem (hc : Crv D cc δ) (hN : Even (N * N')) {e0 : VC D N N' → ℂ}
   441|     (he : e0 ∈ Th D (tor0 D cc δ) (stdL D N) (stdL D N')) : oddEq D cc δ N N' e0
[def] Formalism.MainNotions.StandardLatticesGL3.oddEq  (Formalism/SharpRestriction/GlobalSchurBounds/StandardLatticesGL3.lean:612-620, dom=1)
   612| def oddEq (D : D7) (cc : Ideal (𝓞 D.host.K)) (δ : ℂ) (N N' : ℕ) (e0 : VC D N N' → ℂ) : Prop :=
   613|   ∀ (W : WeilO D cc δ N N' e0) (γA : GA D N) (γA' : GA D N') (γ : Matrix (Fin N) (Fin N) D.host.E)
   614|     (γ' : Matrix (Fin N') (Fin N') D.host.E) (a a' : D.what₂.Tau → ℤ),
   615|     IsRat D (γA : GL (Fin N) (AE D)) γ → IsRat D (γA' : GL (Fin N') (AE D)) γ' →
   616|     (∀ τ, 2 * a' τ = W.ep * W.chV.n τ + (N : ℤ)) → (∀ τ, 2 * a τ = W.ep' * W.chV'.n τ - (N' : ℤ)) →
   617|     ∀ F ∈ TT D (tor0 D cc δ) N N',
   618|       W.Om γA γA' F = fun z => (∏ τ, embT D τ γ.det ^ (-(a τ)) * embT D τ γ'.det ^ (-(a' τ))) *
   619|         pull D (tor0 D cc δ) γ γ' F z
```

- **`res:P6.S9.R01.L3` (`DEVIATION`, `reported_only`):**
```lean
[theorem] GlobalTheory.T.definiteThetaPair_terms_norms_independent_representatives  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/DefiniteThetaPairTermsNormsIndependentRepresentaStatement.lean:8-10, dom=1)
     8| theorem _root_.GlobalTheory.T.definiteThetaPair_terms_norms_independent_representatives : ∀ (D : D7), Inp D → ∀ (cc : Ideal (𝓞 D.host.K)) (δ : ℂ) (t0 : ℂ) (Q : ℕ), Crv D cc δ → GL3Theta.IsTwoTorsionPointUnkilled D (lamOf D cc δ) t0 → ∀ (P : Pair D cc δ t0 Q), 0 < Q → (∀ γ ∈ ratG D P.a, ∀ k ∈ intG D P.a, ∀ x h T, P.term (γ * x * k) h T = P.term x h T) ∧ (∀ γ ∈ ratG D P.d, ∀ j ∈ P.J, ∀ h, P.sq (γ * h * j) = P.sq h) ∧ (∀ (s : Cls D P.a (intG D P.a) → GA D P.a), (∀ q, DoubleCoset.mk (ratG D P.a) (intG D P.a) (s q) = q) → ∀ h T, P.coord h T = ∑ᶠ q, ((gam D (intG D P.a) (s q) : ℂ))⁻¹ * P.term (s q) h T) ∧ (∀ (s : Cls D P.d P.J → GA D P.d), (∀ q, DoubleCoset.mk (ratG D P.d) P.J (s q) = q) → P.norm = ∑ᶠ q, ((gam D P.J (s q) : ℝ))⁻¹ * P.sq (s q)) ∧ ((∃ h T, P.coord h T ≠ 0) → 0 < P.norm)
```

## PROOF REVIEW

1. **Unit:** `res:P6.S9.R01.L16` | **Severity:** `blocker`
   - **Issue:** Statement (a) left $e_0$ unquantified, and both statement and proof referenced $\mathcal T_{\mathcal P}$ and $\mathrm{La}(L,L')$ defined only for a fixed definite theta pair $\mathcal P$ with $\mathfrak c = \cO_\Kd$, whereas `weilRepresentation_comm_heisenbergIntertwiner` takes an arbitrary curve ideal $\mathfrak c$ and $e_0 \colon V_{\mathsf a,\mathsf d} \to \C$ (verbatim signature above).
   - **Fix applied:** Defined $\mathrm{La}(L,L')$, $\mathrm{La}_0$, $\mathrm{La}_\beta$, $\mathcal T_{\mathfrak c,\delta,\mathsf a,\mathsf d}$ and general-$\mathfrak c$ Weil representations in the paragraph before `L16`, quantified $e_0 \colon V_{\mathsf a,\mathsf d} \to \C$, and replaced $\mathcal T_{\mathcal P}$ with $\mathcal T_{\mathfrak c,\delta,\mathsf a,\mathsf d}$.

2. **Unit:** `res:P6.S9.R01.L21` | **Severity:** `blocker`
   - **Issue:** Statement and proof referenced undefined $\mathcal P$ in $\mathcal T_{\mathcal P}$ and $\chi_{\mathcal P},\chi'_{\mathcal P}$ while quantifying over an arbitrary curve ideal $\mathfrak c$ (verbatim signature of `oddEq` above uses `TT D (tor0 D cc δ) N N'` and `W.chV, W.chV'`).
   - **Fix applied:** Replaced $\mathcal T_{\mathcal P}$ by $\mathcal T_{\mathfrak c,\delta,\mathsf a,\mathsf d}$ (abbreviated $\mathcal T$ in the proof) and $\chi_{\mathcal P},\chi'_{\mathcal P}$ by $\chi,\chi'$.

3. **Unit:** `res:P6.S9.R01.L17` / `res:P6.S9.R01.L18` | **Severity:** `blocker`
   - **Issue:** The definition before `L17` wrote $h_E(v,w) = \sum_{l=1}^n \bar v_l w_l$ (conjugate-linear in the first variable), contradicting Lean's `GlobalTheory.InertSign.hE` (linear in the first variable). Under that convention, the transvection $s_0(v) = v + \lambda_0 h_E(v,w)w$ in `L18` Step~2 is not $E$-linear, $y \mapsto h_E(y,x) \bmod \cO_E$ in `L18` Step~1 is not $\cO_E$-linear, and `L17`~(c) wrote $h_E(x,b)$ in both the column and row cases (and $h_E(b,v)$ for $\sum_l \bar b_l v_l$). Verbatim Lean evidence:
```lean
    16| def hE (D : D7) {n : ℕ} (x y : Fin n → D.host.E) : D.host.E := ∑ i, x i * D.host.conj (y i)
    43| theorem pair_cv (t : D.host.E) (y w : Fin n → D.host.E) : ∑ j, (t • cv D y) j * w j = t * hE D w y := by
```
   - **Fix applied:** Changed the definition before `L17` to $h_E(v,w) = \sum_{l=1}^n v_l \bar w_l$ (explicitly stating linearity in the first variable and conjugate-linearity in the second), and updated the row case of `L17`~(c) to $(at_0\bar b^\top)v = at_0 h_E(v,b)$ and $\varphi_i(c) = \frac{\abs\delta^2}{A_\Lambda}\phi_0(\operatorname{Tr}_{E/\Kd}(c t_0\bar t_0 h_E(b,x)))$.

4. **Unit:** `res:P6.S9.R01.L16`~(c) | **Severity:** `major`
   - **Issue:** In the proof of the second distributive configuration $(\mathrm{La}(L_1,L'), \mathrm{La}(L_2,L'), \mathrm{La}(L_3,L'))$, the closer claimed that for self-dual $L_1,L_3 \subseteq E^{\mathsf a}$ the hermitian adjoint $\pi^\ast$ satisfies the same inclusions on $L_1$ and $L_3$ as $\pi$. That is false ($\pi^\ast$ swaps $L_1$ and $L_3$: $\pi(L_3)\subseteq L_1$ gives $\pi^\ast(L_1)\subseteq L_3$). Lean uses right multiplication by $1-\pi$ and $\pi$ directly, without taking an adjoint:
```lean
   129|   · intro L₁ L₂ L₃ L' s1 s3 hb x hx y _ _
   130|     obtain ⟨P, h1, h2, h3⟩ := GlobalTheory.T.exists_matrix_projection_selfDual_lattices D N L₁ L₃ s1 s3
   131|     have k := bet_proj hb h1 h2 h3
   132|     rw [← rgt_add P x, add_comm]
   133|     refine add_mem (AddSubgroup.mem_sup_left ⟨rgt_mem cc δ _ (fun v hv => ?_) hx,
   134|       rgt_mem cc δ _ (fun v hv => ?_) hx⟩) (AddSubgroup.mem_sup_right
   135|         ⟨rgt_mem cc δ P (fun v hv => (k v hv).2.1) hx,
   136|           rgt_mem cc δ P (fun v hv => hb.2 ⟨h1 v (Submodule.mem_sup_right hv), h2 v hv⟩) hx⟩)
   137|     · rw [one_sub_mulVec]; exact hb.2 ⟨L₁.sub_mem hv (h1 v (Submodule.mem_sup_left hv)), h3 v hv⟩
   138|     · rw [one_sub_mulVec]; exact L₂.sub_mem hv (k v hv).2.1
```
   - **Fix applied:** Rewrote the second configuration using $X = X(1-\pi) + X\pi$ directly, matching `GlobalTheory.DistLa.dist_La`.

5. **Unit:** `res:P6.S9.R01.L16`~(a) | **Severity:** `major`
   - **Issue:** The proof asserted properties (ii) and (iii) of the correspondence $f \colon B_1 \to B_2$ by merely gesturing to `L9` Step~3 (which constructs only a single translate and does not establish coset preservation or surjectivity) and omitted noting $\omega(g,g')F \in \mathrm{Th}(A_2)$ (needed for coset independence of $I_{A_2,B_2}\omega(g,g')F$). Verbatim Lean evidence (`GlobalTheory.WeilCorr.exists_corr` and `GlobalTheory.WeilInter.om_iop`):
```lean
    92|   have hG := GlobalTheory.T.weilRepresentation_theta_moved_lattice D cc δ hc N N' e0 W g h g' h' L₁ L₂ L₁' L₂' a1 a1' a2 a2' F hF
   143|   have step : ∀ z : Matrix (Fin N') (Fin N) D.host.E, ∃ z' : Matrix (Fin N') (Fin N) D.host.E,
   144|       W.Om g g' (Wd D (tor0 D cc δ) (pt D (tor0 D cc δ) δ z) F) =
   145|         Wd D (tor0 D cc δ) (pt D (tor0 D cc δ) δ z') (W.Om g g' F) ∧
   146|       (∀ i j, (mv ((g * h : GA D N) : GL (Fin N) (AE D)) ((g' * h' : GA D N') : GL (Fin N') (AE D)) z' -
   147|         mv (h : GL (Fin N) (AE D)) (h' : GL (Fin N') (AE D)) z) i j ∈ IhE D cc) ∧
   148|       ∀ i j, (mv ((g * k : GA D N) : GL (Fin N) (AE D)) ((g' * k' : GA D N') : GL (Fin N') (AE D)) z' -
   149|         mv (k : GL (Fin N) (AE D)) (k' : GL (Fin N') (AE D)) z) i j ∈ IhE D cc := by
```
   - **Fix applied:** Wrote out the simultaneous strong-approximation conditions for (i)--(iii) and explicitly noted $\omega(g,g')F \in \mathrm{Th}(A_2)$ by Step~3 of `L9`.

6. **Unit:** `res:P6.S9.R01.L12` | **Severity:** `major`
   - **Issue:** Step~3 miscited `\cref{res:A.8.9}`~(c) for the duplication formula $\wp_\Lambda(2v) = \phi_2^{E_\Lambda}(\wp_\Lambda(v))/\psi_2^{E_\Lambda}(\wp_\Lambda(v))$; `res:A.8.9`~(c) states only the differential equations $\wp'^2 = 4\wp^3 - g_2\wp - g_3$, $\wp'' = 6\wp^2 - g_2/2$, and $g_2^3 - 27 g_3^2 \ne 0$.
   - **Fix applied:** Derived the duplication formula in one line by taking $-\frac{d^2}{dz^2}\log$ of Step~2's $\sigma^\ast_\Lambda(2z) = -\wp'_\Lambda(z)\sigma^\ast_\Lambda(z)^4$ and substituting `res:A.8.9`~(a),~(c).

7. **Unit:** `res:P6.S9.R01.L13` | **Severity:** `major`
   - **Issue:** Step~2 cited only `\cref{res:P7.S5.R05.L12}`~(a) for $S \subset \alpha^{-1}\Lambda \smallsetminus \Lambda$ (and then used $\alpha P \in \Lambda$ for $P \in S$), whereas `res:P7.S5.R05.L12`~(a) states only $\mathrm N P \in \Lambda$; the exact statement $S \subset \alpha^{-1}\Lambda \smallsetminus \Lambda$ is `\cref{res:P7.S5.R07.L4}`~(g).
   - **Fix applied:** Cited `\cref{res:P7.S5.R07.L4}`~(g) alongside `\cref{res:P7.S5.R05.L12}`~(a).

8. **Unit:** `res:P6.S9.R01.L12` | **Severity:** `minor`
   - **Issue:** Proof did not note the algebraicity of $g_2(\Lambda), g_3(\Lambda), \wp_\Lambda(v), (U^\Lambda_v\sigma^\ast_\Lambda)(0)$ (matching Lean's `lamC` in `wModel`, `cval`, `xAt`).
   - **Fix applied:** Added one opening sentence citing `res:P6.S2.R06b.L3`~(i) and `res:P6.S2.R06b`~(i).

9. **Unit:** `res:P6.S9.R01.L20`~(a) and `res:P6.S9.R01.L21` Step~4 | **Severity:** `minor`
   - **Issue:** Both invoked `res:P6.S9.R01.L19`~(a) for $q \ne d$ / $d$ not conjugation-inert, which is proved inside `L19`~(a)'s proof via `res:P2.S1.R06`~(vii) rather than written in `L19`~(a)'s statement.
   - **Fix applied:** Added explicit citation to `\cref{res:P2.S1.R06}`~(vii) at both places.

10. **Unit:** `res:P6.S9.R01.ledger` | **Severity:** `minor`
    - **Issue:** Final sentence could be read loosely regarding which fields of `GlobalTheory.NormSum.Inp` remain only in `inp_all`.
    - **Fix applied:** Clarified that the *remaining* fields of the 22-field bundle (not used in `P6_S9_a`) are proved at every point in `GlobalTheory.NormSum.inp_all`.

All 63 distinct `\LeanRef` pointers in `L12`--`L21` were checked against `rhq.py sig`; all 63 exist and accurately match the claims they annotate, and no disguised outlines remain.

## LEDGER REMARKS

none (0 `[Ledger]` remarks remain in `P6_S9_a.tex`; all three items previously open in `res:P6.S9.R01.ledger` are genuinely proved on the page by `L12`--`L21`, and `res:P6.S9.R01.ledger` is retained as a brief non-Ledger `[Note]` remark so external citations in `P6_S7_a.tex` and `P13_S5_c.tex` do not dangle. The pre-existing non-Ledger remark `res:P6.S9.R02.rem` recording the unused archimedean companion `ArchSt` remains unchanged and honest.)

## CHANGED OR ADDED RESULTS

- `res:P6.S9.R01.L12`
- `res:P6.S9.R01.L13`
- `res:P6.S9.R01.L14`
- `res:P6.S9.R01.L15`
- `res:P6.S9.R01.L16`
- `res:P6.S9.R01.L17`
- `res:P6.S9.R01.L18`
- `res:P6.S9.R01.L19`
- `res:P6.S9.R01.L20`
- `res:P6.S9.R01.L21`

## CHANGED BY THE REFEREE

- `res:P6.S9.R01.L12`
- `res:P6.S9.R01.L16`
- `res:P6.S9.R01.L21`

## REQUESTS TO OTHER FILES

- `P13_S5_c.tex` (lines 175, 193, 243, 264, 297, 345) and `P6_S7_a.tex` (line 107): both cite `res:P6.S9.R01.ledger`; the label is preserved on the non-Ledger `[Note]` remark so no dangling references arise, and their prose can be updated to reflect that all CM-theta inputs used in `P6_S9_a` are proved unconditionally (`L2`, `L5`--`L21`).
- `P16_S13_a.tex` (Appendix D) and `P16_S15.tex` (gap ledger D.1): add rows for `res:P6.S9.R01.L5`--`L21` and remove the gap-ledger row for `res:P6.S9.R01.ledger`.
