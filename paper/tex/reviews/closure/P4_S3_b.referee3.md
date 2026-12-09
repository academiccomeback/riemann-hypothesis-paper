# Independent Blind-Unfolding Pass 3 Referee Report: `P4_S3_b`

- Blind Lean unfolding completed before reading `P4_S3_b.tex`, `P4_S3_b.closure.md`, or `P4_S3_b.evidence.md`: saved in `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P4_S3_b/blind_lean_notes.md`.
- Diff integrity check (`diff_changed_labels.py P4_S3_b`): 0 deleted non-Ledger labels, 0 lost `\Origin` or `\Lean` lines; Ledger remarks `1 -> 0`.
- Compile after referee repairs (`build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P4_S3_b.tex" --name P4_S3_b_g`): OK, 78 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character"` lines, 0 overfull boxes > 10pt (max 7pt), 0 non-ASCII bytes, pure CRLF.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P4.S3.R14.L1` | `PositivityTheory.Rg.Rsw.L.CfRel` | `EXACT` | Matches `CfRel` field-by-field (`PositivityTheory.Rg.Rsw.L.cfRel` in `LCfRel.lean:75`, indexed as root `cfRel` in sqlite due to `end LCfRel` on line 72). | none |
| `res:P4.S3.R14.L8` | `PositivityTheory.Rg.Rsw.mapsExist` | `WRONG` | In part `(b)`, wrong quantifier order (`∀ F` placed outside `∀ g, ∃ C_g`, contradicting Lean `PcBound` where $C_g$ is independent of $F$ and breaking uniform-in-$F$ uses in `L2`/`L10(b)`); symbol clash fixing $b_0$ in the lead-in of `(b)` and rebinding $b_0$ twice in `(b)(ii)`; `pc_{b_0}` in `L2` was defined only for $\det b_0 \ne 0$ whereas `PcBound` allows arbitrary $b_0 \in \mathrm{Herm}_\rho(E)$. | Rewrote `(b)` so $b_0$ and $F$ are quantified inside `(i)` and `(ii)` in Lean's exact quantifier order (`∀ g, ∃ C_g` independent of $F, b_0$), noted the `L2` formulas apply to any $b_0 \in \mathrm{Herm}_\rho(E)$, and replaced "conversely" with "and" in `(ii)` quantifying over every $(n_B,\lambda,\mathcal G)$. |
| `res:P4.S3.R14.L9` | `PositivityTheory.Rg.Rsw.rSec` | `EXACT` | Matches `RSec` and `FJEis` clause-by-clause. | none |
| `res:P4.S3.R14.L10` | `PositivityTheory.Rg.Rsw.sphBound` | `EXACT` | Matches `SphBound`, `ResMu`, and all 7 fields of `IsResMu`. | none |
| `res:P4.S3.R14.L11` | `GlobalTheory.PlaceGen.exists_levelOff_le` | `EXACT` | Matches `exists_levelOff_le`, `WMaj`, and `LatBound` clause-by-clause. | none |
| `res:P4.S3.R14.L12` | `GlobalTheory.CompanionTheory.Jp.jPos_of_idemEx` | `EXACT` | Matches `JPos` clause-by-clause (with `IdemEx` discharged by `L3(a)`). | none |
| `res:P4.S3.R14.L13` | `PositivityTheory.Rg.Rsw.L.bumpEx` | `EXACT` | Matches `BumpEx`, `Major`, `ThProd`, `RowTotal`, `GenG`, and `FixTh` clause-by-clause. | none |
| `res:P4.S3.R14.L14` | `GlobalTheory.CompanionTheory.RgTrans.idemEx_trans` | `EXACT` | Matches `Trans` and `NullSing` clause-by-clause. | none |
| `res:P4.S3.R14.L15` | `PositivityTheory.Rg.Rsw.Cell.muCell` | `WRONG` | In `(c)(ii)` (`ApproxId`), wrote "every closed subset $C\subset\{T\in\mathrm{Herm}_{\mathsf t}(e_S\A_E):T\ne 0\}$", which is false in the subspace topology of the punctured space $\{T\ne 0\}$ (taking $C=\{T\ne 0\}$ itself, $G_k(T)\to G_k(0)\to\infty$ as $T\to 0$); Lean `ApproxId` requires `IsClosed C` in `Mx D t t` (equivalently in $\mathrm{Herm}_{\mathsf t}(e_S\A_E)$). Also clarified covolume-$1$ $\mu$ in `(b)(ii)`. | Changed `(c)(ii)` to "every subset $C\subset\{T\in\mathrm{Herm}_{\mathsf t}(e_S\A_E):T\ne 0\}$ that is closed in $\mathrm{Herm}_{\mathsf t}(e_S\A_E)$", and added "covolume-$1$ $\mu$" in `(b)(ii)`. |
| `res:P4.S3.R14.L16` | `GlobalTheory.CompanionTheory.QKAvg.qk` | `EXACT` | Matches `QK` and `ThetaSideMeasure` clause-by-clause. | none |
| `res:P4.S3.R14` | `PositivityTheory.Rg.Rsw.resCore` | `EXACT` | Matches `ResCore` and `HasLevel` clause-by-clause. | none |

### Verbatim `rhq.py` evidence for `WRONG` statements

For `res:P4.S3.R14.L8` (`MapsExist.lean:163-168, 199-204`):
```lean
   163| def PcBound : Prop :=
   164|   ∀ (D : D7) (n ρ p : ℕ) (hn : ρ + p = n) (M : Maps D hn) (m : Meas D ρ p) ψ, IsCharAF D.host.F ψ → ∀ b₀ : HermE D ρ,
   165|     (∀ F : G D n → ℂ, Continuous F → LeftInv (GF D n) F → Continuous (pc M m ψ b₀ F)) ∧
   166|     ∀ g, ∃ C : Set (G D n), IsCompact C ∧ (∀ z x y, ∃ γ ∈ GF D n, γ * (M.nzx z 0 * (M.nzx 0 x * (M.sh y * g))) ∈ C) ∧
   167|       ∀ F : G D n → ℂ, Continuous F → LeftInv (GF D n) F → ∀ B : ℝ, (∀ c ∈ C, ‖F c‖ ≤ B) →
   168|         ∀ y, ‖pc M m ψ b₀ F (M.sh y * g)‖ ≤ B

   199| def PcFc : Prop :=
   200|   ∀ (D : D7) (n ρ p : ℕ) (hn : ρ + p = n) (M : Maps D hn) (m : Meas D ρ p) ψ, IsCharAF D.host.F ψ →
   201|   ∀ F : G D n → ℂ, Continuous F → LeftInv (GF D n) F →
   202|     ((∀ b₀ : HermE D ρ, IsDiagInv b₀ → ∀ g, pc M m ψ b₀ F g = 0) → RankLT ψ F ρ) ∧
   203|     (RankLT ψ F (ρ + 1) → ∀ b₀ : HermE D ρ, b₀.1.det ≠ 0 → ∀ β, IsExt hn b₀ β →
   204|       ∀ nb lam 𝓖, CoefData (D := D) (n := n) nb lam 𝓖 → ∀ g, pc M m ψ b₀ F g = fc ψ lam 𝓖 nb F β g)
```

For `res:P4.S3.R14.L15` (`WeakApproximationFinitePlace.lean:219-223`):
```lean
   219| def ApproxId : Prop := ∀ (D : D7) (t : ℕ) ψ, IsCharAF D.host.F ψ → ∀ (S : Finset (Pl D)) e, IsIdem S e →
   220|   ∀ lam : Measure (hermS D t e), lam.IsAddHaarMeasure → ∃ (g : ℕ → hermS D t e → ℂ) (G : ℕ → Mx D t t → ℝ),
   221|     (∀ k, Integrable (g k) lam ∧ (∀ x, ‖g k x‖ ≤ 1) ∧ ∀ T ∈ hermA D t, 0 ≤ G k T ∧ ∫ x, g k x * pch ψ x.1.1 T ∂lam = G k T) ∧
   222|     (∀ x, Tendsto (g · x) atTop (𝓝 1)) ∧
   223|     ∀ C : Set (Mx D t t), IsClosed C → (∀ T ∈ C, T ∈ hermA D t ∧ e • T = T ∧ T ≠ 0) → ∀ ε : ℝ, 0 < ε → ∀ᶠ k in atTop, ∀ T ∈ C, G k T ≤ ε
```

## PROOF REVIEW

All 61 distinct `\LeanRef` declarations appearing in lines 715–1210 were verified via `rhq.py sig` to exist and match their text; all `\cref` labels were verified against local labels and `label_index.tsv`. Every Pass-3 proof genuinely writes out the real mathematical argument (no disguised outlines). Findings before referee repair:

1. **`res:P4.S3.R14.L8` statement (`blocker`):** Wrong quantifier order in `(b)(i)` and $b_0$ symbol clash in `(b)(ii)` (see Statement Audit above). Repaired in place.
2. **`res:P4.S3.R14.L15` statement & `(c)(ii)` proof (`blocker`):** Ambient-space closedness error in `(c)(ii)` statement and proof ("closed subset of $e_S\A_F\setminus\{0\}$" instead of subset closed in $e_S\A_F$ / $\mathrm{Herm}_{\mathsf t}(e_S\A_E)$). Repaired in both statement and proof.
3. **`res:P4.S3.R14.L15` `(b)(ii)` proof (`blocker`):** Asserted the false identity "$(\Weil_V(\gamma)\Psi)(0)=\Psi(0)$ (for $\gamma\in G_{\mathrm{std},\mathsf n}(F)$)" (false e.g. for $\gamma=J_{\mathrm{std}}$). In Lean (`LPartFTA.lean:156-168` and `LPartFT.lean:66-71`), evaluation at $0$ is recovered by integrating the $G_{\mathrm{std},\mathsf n}(F)$-invariant theta distribution $\Theta(\mathrm H(0,y)\Psi)$ over $\mathcal F$, while $(\Weil_V(\gamma_Q)\Psi)(0)=\Psi(0)$ holds only for the rational Levi column-swap $\gamma_Q\in P_{\mathrm{std}}(F)$:
```lean
   156|   rw [GlobalTheory.T.eisenstein_vanishing D ψ hψ θ hθ V n μ 𝓕 hcov (ω γ Φ).1 (ω γ Φ).2,
   157|     ← GlobalTheory.T.eisenstein_unfolding_second_term D ψ hψ θ hθ V n r hr μ 𝓕 hcov μr hμr c a hc b Φ.1 Φ.2]
   161|   have h1 := covar_w hS γ hγ (HMul.hMul (zy y) (mat γ)) Φ
   162|     ⟨Heisenberg₂ ψ V (HMul.hMul (zy y) (mat γ)) Φ.1, hΨ⟩ rfl
   163|   have h2 := thetaInv_w hS ⟨Heisenberg₂ ψ V (HMul.hMul (zy y) (mat γ)) Φ.1, hΨ⟩ γ hγ
```
```lean
    67|   have step2 : (ω (M.emb w) Ψ).1 0 = (ω (γQ⁻¹ * M.emb w) Ψ).1 0 := by
    68|     conv_lhs => rw [show M.emb w = γQ * (γQ⁻¹ * M.emb w) by group]
    69|     rw [map_mul, Module.End.mul_apply]
    70|     exact levi_zero hS γQ (uP D hn) (mat_gQ hn hmQ) _
```
   **Fix applied:** Rewrote `L15(b)(ii)` proof with the true $\Psi(0)=\int_{\mathcal F}\Theta(\mathrm H(0,y)\Psi)\,d\mu(y)$ identity, Heisenberg covariance, $G_{\mathrm{std},\mathsf n}(F)$-invariance of $\Theta$ (`res:A.5.14(c)`), and the rational Levi column-swap $\gamma_Q\in P_{\mathrm{std}}(F)$.

4. **`res:P4.S3.R14.L9` `(a)` proof (`major`):** Wrong conjugation direction ($n_{\mathrm{sh}}(y)i_{\rho,\mathsf p}(g_2)=i_{\rho,\mathsf p}(g_2)n_{\mathrm{sh}}(ya)$) and wrong Jacobian sign ($\abs{\det a}_{\A_E}^\rho$ instead of $\abs{\det a}_{\A_E}^{-\rho}$ when substituting $y'=ya$, which is needed so $(z+\mathsf n/2)+\rho/2-\rho=z+\mathsf p/2$). **Fix applied:** Corrected both the conjugation identity and the Jacobian sign.
5. **`res:P4.S3.R14.L9` `(b)` Step 1 proof (`major`):** Misdescribed $K(q)$ as the kernel of "the rational lower-left $\rho\times\rho$ block restriction of $q$" and wrote $\mathrm{Herm}_\rho(F)$ instead of $\mathrm{Herm}_\rho(E)$. Verbatim Lean (`RowD.lean:50-63`, `CosetCell.lean:20-21`):
```lean
    20| def cellKer (x : Matrix (Fin (n + n)) (Fin (n + n)) D.host.E) : Submodule D.host.E (Fin n → D.host.E) :=
    21|   LinearMap.ker (lowerC x).mulVecLin
    50| def rowC (hn : ρ + p = n) (η : Matrix (Fin ρ) (Fin p) K) (a c : Matrix (Fin p) (Fin p) K) : Matrix (Fin n) (Fin n) K :=
    51|   bl hn (-1) (-(η * a)) 0 c
    53| def rowD (hn : ρ + p = n) (σ : K →+* K) (ζ : Matrix (Fin ρ) (Fin ρ) K) (η : Matrix (Fin ρ) (Fin p) K)
    54|     (b d : Matrix (Fin p) (Fin p) K) : Matrix (Fin n) (Fin n) K :=
    55|   bl hn (-ζ) (-(η * b)) (-cT σ η) d
    61| def zKer (hn : ρ + p = n) (x : Matrix (Fin (n + n)) (Fin (n + n)) D.host.E) : Submodule D.host.E (Fin ρ → D.host.E) :=
    62|   (cellKer x).comap (zinc hn)
```
   **Fix applied:** Corrected $K(q):=\{u\in E^\rho:C\binom{u}{0}=0\}$ (kernel of the first $\rho$ columns of the full lower-left $\mathsf n\times\mathsf n$ block $C$), fixed $\mathrm{Herm}_\rho(E)$, and displayed the explicit normal form $(C,D)$ of `rowC`/`rowD` so `GlobalTheory.T.heisenberg_cosets_param_rational` (`dom=80`) hides no linear algebra.

6. **`res:P4.S3.R14.L10` `(a)` Step 1 proof (`major`):** Defined $b_j$ as scaling $e$ by $e^{j/2}$ instead of $\lambda_j=e^{j/(2\mathsf p[F:\Q])}$ at every $\tau\in\Sigma$ (scaling by $e^{j/2}$ gives $h_0(b_j x)=e^{\mathsf p[F:\Q]j}h_0(x)\ne e^j h_0(x)$). Verbatim Lean (`MeasureHeightShellLeIsotropicFrameQuotient.lean:34-36`):
```lean
    34|     obtain ⟨β, hβ, e⟩ := hb.onX j
    35|     have e2 : h (b j * x) = Real.exp j * h x := by rw [hlaw _ β hβ, e]
```
   **Fix applied:** Corrected $\lambda_j:=e^{j/(2\mathsf p[F:\Q])}$, showing $\abs{\det a_P(b_j)}_{\A_E}=\prod_\tau\lambda_j^{2\mathsf p}=e^j$ and conjugation on $N_0(F_\infty)\cong\mathrm{Herm}_{\mathsf p}(E_\infty)$ multiplies by $\lambda_j^2$, scaling $\nu$ by $\lambda_j^{2\mathsf p^2[F:\Q]}=e^{\mathsf p j}$ so $\kappa_j=e^{-\mathsf p j}$.

7. **`res:P4.S3.R14.L10` `(a)` Step 1 proof (`major`):** Cited `\cref{res:A.6.3}` for finite volume of $[\mathrm{GL}_{\mathsf p}^1(E)]$, whereas `res:A.6.3` only proves finite volume of Siegel sets for unitary groups $\U(J)$; the exact Appendix A citation is `\cref{res:A.3.7}~(b)`. **Fix applied:** Changed `\cref{res:A.6.3}` to `\cref{res:A.3.7}~(b)`.

8. **`res:P4.S3.R14.L11` `(b)` proof (`major`):** Took a bump $\rho_0$ "supported in $\{1/2\le\norm{z}\le 2\}$" and put $F_\infty(z)=\sum_{j\ge 0}c_j\rho_0(2^{-j}z)$, which vanishes on $\{\norm{z}<1/2\}$ and fails to majorise near $0$. Verbatim Lean (`LWMajA.lean:129-131`):
```lean
   129|   let ρ : ContDiffBump (0 : Z) := ⟨1, 2, zero_lt_one, one_lt_two⟩
   130|   choose M hM0 hM using exists_bound_iteratedFDeriv ρ
   131|   let f : ℕ → Z → ℝ := fun j => cf S j • dy ρ j
```
   **Fix applied:** Replaced with non-negative $\rho_0\in C_c^\infty$ equal to $1$ on $\{\norm{z}\le 1\}$ and supported in $\{\norm{z}\le 2\}$, with $c_0:=\sup_{g\in C,X}\abs{(\Weil_V(g)\Phi)(X)}$ and $c_j$ for $j\ge 1$.

9. **`res:P4.S3.R14.L12` Step 4 proof (`major`):** Defined $\tau_\varpi:=\mathrm{diag}(\varpi I_{\mathsf n},I_{\mathsf n})$ (swapped blocks) and claimed $\tau_\varpi^{-1}$ acts on the first $\mathsf n$ columns; with that matrix $\tau_\varpi n_U(\ell(Y))\tau_\varpi^{-1}=n_U(\varpi\ell(Y))\ne n_U(\varpi^{-1}\ell(Y))$. Verbatim Lean (`LowerLeftBlock.lean:51`, `JpUnif.lean:22-23`):
```lean
    51| def tauM (w : Lˣ) : GL (Ix n) L := pM 1 (scM w) 0
```
```lean
    22|       h (inL κ * (tauM w)⁻¹) = (Fintype.card (IsLocalRing.ResidueField O) : ℝ≥0) ^ (2 * iD (resK κ)) /
    23|         (Fintype.card (IsLocalRing.ResidueField O) : ℝ≥0) ^ n
```
   **Fix applied:** Corrected to $\tau_\varpi:=\mathrm{diag}(I_{\mathsf n},\varpi I_{\mathsf n})$, acting on the last $\mathsf n$ columns $(c_\varkappa,\varpi^{-1}d_\varkappa)$ in `(b)`.

10. **`res:P4.S3.R14.L14` `(b)` proof (`major`):** Claimed $V_1,V_2$ are "neighbourhoods of $1$ in the unit group $U_f$" and then took $u\in V_1\cap V_2$ with $\abs{u}_{\A_E}\to 0$ (impossible in a neighbourhood of $1$). Verbatim Lean (`NullSingOfIdemEx.lean:109-110, 120`):
```lean
   109|   obtain ⟨κ₁, V₁, hV₁, hn₁⟩ := GlobalTheory.CompanionTheory.NullFr.Packing.net md hmd f hf.idem C C hC hC0
   110|   obtain ⟨κ₂, V₂, hV₂, hn₂⟩ := GlobalTheory.CompanionTheory.NullFr.Packing.net md hmd f hf.idem C₂ C hC₂ hC0
   120|   obtain ⟨u, hu, huV, hε⟩ := GlobalTheory.CompanionTheory.NullFr.exists_unit_small_module md hmd f hf hnd (1 / (κ + 1)) (by positivity) (V₁ ∩ V₂) (Filter.inter_mem hV₁ hV₂)
```
    **Fix applied:** Corrected $V_1,V_2$ to neighbourhoods of $0$ in $K_j=f\A_E$ with $fu\in V_1\cap V_2$, and fixed $c_k\to c'_k$ in matching $f(y_V(z)_{*,i}-\sum_{k\ne i}c'_k y_V(z)_{*,k})$.

11. **`res:P4.S3.R14.L16` `(a)` proof (`major`):** Wrote "substituting $q\mapsto q q_0^{-1}$ (which multiplies $\nu_Q$ by $\Delta_Q(q_0^{-1})$)", the inverse sign of what cancels $\Delta_Q(q)=\Delta_Q(q_0)^{-1}\Delta_Q(q')$. Verbatim Lean (`HaarMeasureSemidirectProductFormulaStatement.lean:7`):
```lean
     7| ... (∀ m ∈ M, νN.map (fun n : N => MulAut.conjNormal m n) = (δ m)⁻¹ • νN) → ∀ q : Q, Measure.modularCharacterFun q = δ q
```
    **Fix applied:** Corrected to $q'=q q_0$, under which $d\nu_Q(q)=\Delta_Q(q_0)\,d\nu_Q(q')$, cancelling $\Delta_Q(q)=\Delta_Q(q_0)^{-1}\Delta_Q(q')$.

12. **`res:P4.S3.R14.L16` `(b)` proof (`major`):** Wrote $[z_{\mathrm p}(h_W,\xi,y)]=(i_0 h_W^{-1}(x_0\oplus 0_{\mathsf t})+e\xi')\bigl(\begin{smallmatrix}I_{\mathsf r}&y\\0&I_{\mathsf t}\end{smallmatrix}\bigr)$ with $\xi':=(\xi_1,\xi_2-\xi_1 y)$, which cancels $e\xi_1 y$ and disagrees with $z_{\mathrm p}$ on line 1117. Verbatim Lean (`SigmaFiniteParameterProductMeasure.lean:34-37`):
```lean
    34| def zp (d : HypDec B W t) (hn : W.rank + t = n) (x₀ : Matrix (Fin W.rank) (Fin W.rank) D.host.E) (p : Par D n t W) :
    35|     Mx D B.rank W.rank × Mx D B.rank t :=
    36|   (mm d.jX (c1 hn p.2.1) + mm d.j0 (ww W x₀ p.1),
    37|     mm (mm d.jX (c1 hn p.2.1) + mm d.j0 (ww W x₀ p.1)) p.2.2 + mm d.jX (c2 hn p.2.1))
```
    **Fix applied:** Removed the bogus $\xi'$ shift; the identity holds directly with $\xi=(\xi_1,\xi_2)$.

13. **`res:P4.S3.R14.L8` `(b)(ii)` proof (`minor`):** Subscript mismatch $\mathrm{fc}_\beta(F)(q_a g)=\mathrm{fc}_{b_0\oplus\beta'}(F)(g)$ vs $\mathrm{pm}_{b_0}(\Phi_{q_a^{-1}g})\equiv 0$. Fixed to $\mathrm{fc}_\beta(F)(g)=\mathrm{fc}_{b_0\oplus\beta'}(F)(q_a^{-1}g)$.
14. **`res:P4.S3.R14.L8` `(d)` proof (`minor`):** Noted trivial $\mathsf p=0$ case before invoking Hermite density (`res:A.5.17(a)`, which requires $d\ge 1$).
15. **`res:P4.S3.R14.L10` `(b)` proof (`minor`):** Added the one-line justification that $\mathrm{res}_A(f(\cdot\,x))(1)=\mathrm{res}_A(f)(x)$ since $(H(kx)/H(k))^{\sigma-\mathsf p/2}\to 1$ uniformly on compact $C_0$.
16. **`res:P4.S3.R14.L13` `(a)(ii)` proof (`minor`):** Clarified that the dyadic majorant $F_0$ is applied to $z\mapsto(1+\norm{z})f_j(z)$ so that $\abs{f_j}/F_0\le(1+\norm{z})^{-1}\le\delta$ outside $B(0,\delta^{-1})$.
17. **`res:P4.S3.R14.L15` `(a)` and `(b)(i)` proof (`minor`):** Added the explicit construction $t_j=j P_S^k/q_0^m$ for small adelic rationals in `(a)` and renamed $\mathrm{fib}(E)\to\mathrm{fib}(B_0)$ in `(b)(i)` to avoid clashing with the CM field $E$.

## LEDGER REMARKS

none

(All 31 open items of `res:P4.S3.R14.ledger` and every dependency of `PositivityTheory.Rg.Rsw.resCore` in `ResCore.lean:44-65` are genuinely proved across `res:P4.S3.R14.L1`--`L16` and `res:P4.S3.R14`; `res:P4.S3.R14.ledger` is kept as a non-Ledger `[On the proof of \cref{res:P4.S3.R14}]` remark preserving its label so `P16_S15.tex` does not dangle prior to regeneration, and zero non-generated section files cite it.)

## CHANGED OR ADDED RESULTS

- `res:P4.S3.R14.L8`
- `res:P4.S3.R14.L9`
- `res:P4.S3.R14.L10`
- `res:P4.S3.R14.L11`
- `res:P4.S3.R14.L12`
- `res:P4.S3.R14.L13`
- `res:P4.S3.R14.L14`
- `res:P4.S3.R14.L15`
- `res:P4.S3.R14.L16`

## CHANGED BY THE REFEREE

- `res:P4.S3.R14.L8`
- `res:P4.S3.R14.L15`

## REQUESTS TO OTHER FILES

- `P16_S15.tex` / Appendix D: remove the open-Ledger entry for `res:P4.S3.R14.ledger` on next regeneration (`P4_S3_b.tex` has 0 remaining Ledger remarks).
