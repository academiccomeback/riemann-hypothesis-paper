# Separate Referee Report of Stage D Edits in `P15_S8` (Appendix A.8)

- **Blind Lean notes:** `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_stageD_P15_S8/blind_lean_notes.md` (generated via `rhq.py sig`/`src`/`file` strictly prior to reading `stageD_P15_S8.md`, `P15_S8.tex`, or `P15_S8.evidence.md`).
- **Structural & guard check (`build/P15_S8_cit/body0.tex` vs pre-referee `sections/P15_S8.tex`, and `label_index.tsv`):**
  - All `22` existing labels (`res:A.8.1`--`res:A.8.22`), environment kinds (`theorem`), titles, `\Origin{C}` tags, and `\Lean{...}` lines: **exact match** to `label_index.tsv` and `build/P15_S8_cit/body0.tex`; `0` moved entries, `0` lost labels/`\Origin`/`\Lean` lines, `0` entries inserted out of order (all 2-Dec entries `res:A.8.9`--`res:A.8.22` remain strictly at the end of `P15_S8.tex`).
  - Stage D diff (`P15_S8_cit/body0.tex` vs pre-referee `sections/P15_S8.tex`) was confined strictly to: line 27 (`res:A.8.1`), line 95 (`res:A.8.4`), lines 160 and 168 (`res:A.8.9`), line 272 (`res:A.8.17`), line 342 (`res:A.8.21`), and lines 347--349, 354, 363--364 (`res:A.8.22`). All `16` untouched entries (`res:A.8.2`, `A.8.3`, `A.8.5`--`A.8.8`, `A.8.10`--`A.8.16`, `A.8.18`--`A.8.20`) were **byte-for-byte identical**.
  - Non-ASCII check: `0` non-ASCII characters inside any of the 6 Stage D entries or referee edits (only 5 pre-existing `§` characters in untouched proofs at lines 50, 64, 146).
- **Scope audited:** `6` modified entries (`res:A.8.1`, `res:A.8.4`, `res:A.8.9`, `res:A.8.17`, `res:A.8.21`, `res:A.8.22`).
- **Pre-repair verdict summary:** `4` `EXACT` (`res:A.8.1`, `res:A.8.4`, `res:A.8.9`, `res:A.8.17`), `2` `DEVIATION` (`res:A.8.21`, `res:A.8.22`, minor proof/Lean-attribution discrepancies repaired cleanly in place), `0` `WRONG`, `0` `NOT CHECKED`; `0` statements corrected (all six theorem statements are mathematically rigorous and true as classical theorems; both referee repairs are confined to the proof paragraphs of `res:A.8.21` and `res:A.8.22`).
- **Compilation (`P15_S8_stDref`):** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P15_S8.tex" --name P15_S8_stDref` -> `OK`, `19` pages, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character:"` lines in `main.log`, `0` overfull boxes in lines 149--364 (the `14` overfull boxes `> 10pt`, max `83pt`, are all pre-existing in lines 26--144, primarily inside `\Lean{...}` lines), `6` expected cross-section undefined references (`res:P7.S5.R07.L17`, `L18`, `res:P7.S5.R08.L1`, `L6`, `L7`, `L8`, all verified present in `label_index.tsv` and `P7_S5_a.tex`).

---

## STATEMENT AUDIT

### 1. `res:A.8.1` (theorem, line 5) — Verdict: `EXACT`

**Title / label / origin / `\Lean`:** `[Kronecker's first limit formula, class number formula, and Chowla--Selberg]`, `\label{res:A.8.1}`, `\Origin{C}`, `\Lean{GlobalTheory.tendsto_realEisenstein_sub_pole, GlobalTheory.LFunction_one_and_mean_log_eta, GlobalTheory.chowla_selberg_eta, GlobalTheory.MeanPeriodClosed.meanPeriod, GlobalTheory.chowla_selberg_lie_lines}`. All metadata preserved intact and match `label_index.tsv`.

#### Mathematical & Lean verification
- **Stage D edit (line 27):** Repaired a genuine mathematical falsehood and Lean mismatch in part `(iii)`: the previous text claimed that *all* complex fibres $P_s(\C)$ ($s : M_0 \hookrightarrow \C$) have period lattices homothetic to $\Z + \Z w$, which fails whenever $h_{\Kd} > 1$ (conjugates range over all ideal classes of $\cO_{\Kd}$) and contradicted `GlobalTheory.chowla_selberg_lie_lines`. Stage D restricted the $\Z + \Z w$ homothety to the complex fibre along the inclusion $M_0 \hookrightarrow \C$ and stated positivity/independence of uniformisation for $n(s) := \pi\re H_s(w_s, w_s) > 0$ at every embedding $s : M_0 \hookrightarrow \C$.
- **Independent verification of all parts:**
  - `(i)` Kronecker's first limit formula verified at $\tau = iy$ ($y \to \infty$): residue $\pi$, constant term $2\pi(\gamma-\log 2) - \pi\log y + \frac{\pi^2}{3} y + O(e^{-2\pi y})$ matches $-2\pi\log\abs{\eta(iy)}^2 = \frac{\pi^2}{3} y + O(e^{-2\pi y})$. Matches `GlobalTheory.tendsto_realEisenstein_sub_pole` verbatim.
  - `(ii)` For imaginary quadratic $K$ of discriminant $-d$ ($d > 4$, so $\cO_K^\times = \{\pm 1\}$), $\chi(n) = \bigl(\frac{-d}{n}\bigr)$ on odd $n$ uniquely determines the Dirichlet character $\chi$ modulo $d$ for both odd and even fundamental discriminants; comparing Laurent expansions of $\zeta_K(s) = \zeta(s)L(s,\chi) = \frac{1}{2}(2/\sqrt{d})^s \sum_c E(\tau_c, s)$ at $s=1$ gives $L(1,\chi) = \pi h_K / \sqrt{d}$ and $\frac{1}{h_K}\sum_c \log(4\pi(\im\tau_c)\abs{\eta(\tau_c)}^4) = \gamma + \log(2\pi/\sqrt{d}) - \frac{L'}{L}(1,\chi)$. Matches `LFunction_one_and_mean_log_eta` and `chowla_selberg_eta` verbatim.
  - `(iii)` First half (`MeanPeriodClosed.meanPeriod`): scaling $\Lambda = \delta\varphi_0(\mathfrak{c})$ with $\delta^{12}=\Delta(\varphi_0(\mathfrak{c}))$ gives $\Delta(\Lambda)=\delta^{-12}\Delta(\varphi_0(\mathfrak{c}))=1$, well-defined $\operatorname{area}(\Lambda^\rho) = 4\pi^2(\im\tau_c)\abs{\eta(\tau_c)}^4$, equidistribution of $\rho(j(\Lambda))$ over $\mathrm{Cl}(\cO_{\Kd})$ for arbitrary number fields $M \supseteq \Q(g_2(\Lambda), g_3(\Lambda))$, and $\ell_\tau = \tau(\overline{\mathfrak{b}})\cO_M$ giving $[\ell_\tau : \cO_M s]^{[E:\Q]} N(\overline{\mathfrak{b}})^{[M:\Q]} = \abs{N_{M/\Q}(s)}^{[E:\Q]}$ and hence $\frac{1}{[M:\Q]}(2\log[\ell_\tau:\cO_M s] - \sum_\rho \log(\pi\abs{\rho(s)}^2/\operatorname{area}(\Lambda^\rho))) = \gamma + \log(2\pi/\rd_E) - \re\frac{L'}{L}(1,\chi) = \log\Om$.
  - `(iii)` Second half (`chowla_selberg_lie_lines`): $w=(1+i\sqrt{d})/2$ satisfies $w^2 - w + \frac{1+d}{4}=0$ (matching `(W ≫ W) * (𝟙 P₀.A) ^ ((1 + d) / 4) = W` in `MonObj` additive-as-multiplicative notation); principal-polarisation Hermitian norm $n(s) = \pi H_s(w_s, w_s) = \pi\abs{w_s}^2/\operatorname{area}(\Lambda_s)$ gives $\abs{\Delta(\Lambda_s/w_s)} = (4\pi(\im\tau_s)\abs{\eta(\tau_s)}^4 n(s))^6$ and $\Delta(P,v)\in\cO_{M_0}^\times$ yields $-\frac{1}{[M_0:\Q]}\sum_s \log n(s) = \gamma + \log(2\pi/\sqrt{d}) - \frac{L'}{L}(1,\chi)$; for $\mathfrak{A}\overline{\mathfrak{A}}=\mathfrak{D}_{E'/\Kd}^{-1}$ and $\mathfrak{c}_L = \cO_L\varsigma(\mathfrak{A}\mathfrak{D}_{E'/\Kd})$, $-\frac{2}{[L:\Q]}\log N(\mathfrak{c}_L) = \log\sqrt{d} - \log\rd_{E'}$, yielding the Arakelov-degree identity. Verified `cmCurve_closed` supplies `CMCurve` from theorem declarations (`thetaUnifAV_all`, `polBaseChange_holds`, `homExtension_semiAbelian_dvr_unconditional`).
- **No repairs needed in `res:A.8.1`.**

#### Verbatim `rhq.py` Evidence
```lean
[theorem] GlobalTheory.tendsto_realEisenstein_sub_pole  (Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/TendstoRealEisensteinSubPole.lean:352-375, dom=15)
   352| theorem tendsto_realEisenstein_sub_pole (τ : UpperHalfPlane) :
   353|     Tendsto (fun s : ℝ =>
   354|         (∑' p : {p : ℤ × ℤ // p ≠ 0}, τ.im ^ s / ‖(p.1.1 * τ + p.1.2 : ℂ)‖ ^ (2 * s))
   355|           - π / (s - 1)) (𝓝[>] 1)
   356|       (𝓝 (2 * π * (Real.eulerMascheroniConstant - Real.log 2) - π * Real.log τ.im
   357|         - 2 * π * Real.log (‖ModularForm.eta τ‖ ^ 2)))
        (declaration spans 23 lines)

[theorem] GlobalTheory.LFunction_one_and_mean_log_eta  (Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/DedekindZetaEqSumRealEisenstein.lean:117-155, dom=56)
   117| theorem LFunction_one_and_mean_log_eta [NeZero d] (h2 : finrank ℚ K = 2) (hD : discr K = -d)
   118|     (hd : 4 < d) {χ : DirichletCharacter ℂ d} (hχ : IsKroneckerChar χ)
   119|     (σ : K →+* ℂ) {τ : ClassGroup (𝓞 K) → ℍ} (hτ : ∀ c, IsIdealClassPoint σ c (τ c)) :
   120|     χ.LFunction 1 = (π * classNumber K / √d : ℝ) ∧
   121|     (((∑ c, Real.log ((τ c).im * ‖ModularForm.eta (τ c)‖ ^ 4)) / classNumber K : ℝ) : ℂ)
   122|       = (Real.eulerMascheroniConstant - Real.log (2 * √d) : ℝ)
   123|         - deriv χ.LFunction 1 / χ.LFunction 1
        (declaration spans 38 lines)

[theorem] GlobalTheory.chowla_selberg_eta  (Development/AbelianVarietyTheory/Proofs/HomogeneousIdeals/DedekindZetaEqSumRealEisenstein.lean:222-244, dom=57)
   222| theorem chowla_selberg_eta {τ : ClassGroup (𝓞 K) → ℍ} (hτ : ∀ c, IsIdealClassPoint σ c (τ c)) :
   223|     (((∑ c, Real.log (4 * π * (τ c).im * ‖ModularForm.eta (τ c)‖ ^ 4)) / classNumber K : ℝ) : ℂ)
   224|       = (Real.eulerMascheroniConstant + Real.log (2 * π / √d) : ℝ)
   225|         - deriv χ.LFunction 1 / χ.LFunction 1
        (declaration spans 22 lines)

[theorem] GlobalTheory.MeanPeriodClosed.meanPeriod  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/MeanLogPeriodChowlaSelberg.lean:84-86, dom=57)
    84| theorem meanPeriod : GlobalTheory.IndefiniteRowSideFullHecke.MeanPeriodLogarithms.MeanPeriod
        (declaration spans 2 lines)

[theorem] GlobalTheory.chowla_selberg_lie_lines  (Development/AbelianVarietyTheory/Proofs/CubicalLineBundles/OneMulConjFracOneEqInvDifferent.lean:218-245, dom=5)
   218| theorem chowla_selberg_lie_lines (hC : CMCurve) (h7 : 7 ≤ d) (hs : Squarefree d) (h4 : d % 4 = 3)
   219|     (h2 : finrank ℚ K = 2) (hr : ∃ r : K, r ^ 2 = -(d : K)) {χ : DirichletCharacter ℂ d} (hχ : IsKroneckerChar χ) :
   220|     ∃ (M : IntermediateField ℚ ℂ) (_ : NumberField M) (w : M) (P : Out.PolAV (Sp (𝓞 M))) (v : epsR (𝓞 M) ⟶ P.A),
   221|       (w : ℂ) = (1 + Complex.I * √d) / 2 ∧ P.g = 1 ∧ IsLieBasis ![v] ∧
   222|       (∃ (P₀ : Out.PolAV (Sp M)) (φ : P₀.A.left ⟶ P.A.left) (v₀ : epsR M ⟶ P₀.A) (W : P₀.A ⟶ P₀.A),
   223|         IsPolFibre (algebraMap (𝓞 M) M) P P₀ φ ∧ IsVecOver (algebraMap (𝓞 M) M) φ v v₀ ∧ IsLieBasis ![v₀] ∧
   224|         IsMonHom W ∧ (W ≫ W) * (𝟙 P₀.A) ^ ((1 + d) / 4) = W ∧ IsLieComb ![w] ![v₀] (v₀ ≫ W)) ∧
   225|       (∀ (P' : Out.PolAV (Sp ℂ)) (φ : P'.A.left ⟶ P.A.left),
   226|         IsPolFibre ((algebraMap M ℂ).comp (algebraMap (𝓞 M) M)) P P' φ → ∀ u : HolUnif P'.A P'.L P'.g,
   227|         ∃ c : ℂ, c ≠ 0 ∧ ∀ z, z ∈ u.Λ ↔ ∃ m n : ℤ, z = fun _ => c * (m + n * (w : ℂ))) ∧
   228|       ∃ (n : (M →+* ℂ) → ℝ) (hn : ∀ s, 0 < n s),
   229|         (∀ s r, IsLieNormSq P v (s.comp (algebraMap (𝓞 M) M)) r ↔ r = n s) ∧
   230|         ((-meanLog M n : ℝ) : ℂ) =
   231|           (Real.eulerMascheroniConstant + Real.log (2 * Real.pi / √d) : ℝ) - deriv χ.LFunction 1 / χ.LFunction 1 ∧
   232|         ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] [Algebra K E] (𝔄 : FractionalIdeal (𝓞 E)⁰ E),
   233|           𝔄 * conjFrac 𝔄 = (differentIdeal (𝓞 K) (𝓞 E) : FractionalIdeal (𝓞 E)⁰ E)⁻¹ →
   234|           ∀ (L : Type) [Field L] [NumberField L] (j : M →+* L) (τ : E →+* L),
   235|           ((2 * deg (lineHerm (fun s => n (s.comp j)) fun _ => hn _)
   236|               (Submodule.span (𝓞 L) (τ '' (𝔄 * differentIdeal (𝓞 K) (𝓞 E) : FractionalIdeal (𝓞 E)⁰ E))) : ℝ) : ℂ) =
   237|             (Real.eulerMascheroniConstant + Real.log (2 * Real.pi / rootDiscr E) : ℝ)
   238|               - deriv χ.LFunction 1 / χ.LFunction 1
        (declaration spans 27 lines)
```

---

### 2. `res:A.8.4` (theorem, line 67) — Verdict: `EXACT`

**Title / label / origin / `\Lean`:** `[The $p$-adic sigma cocycle and the Frobenius--Stickelberger isogeny formula]`, `\label{res:A.8.4}`, `\Origin{C}`, `\Lean{Formalism.L2.Th1.B.first_level_all_formal_groups, Formalism.L2.Th1.F.isogenySigma}`. All metadata preserved intact and match `label_index.tsv`.

#### Mathematical & Lean verification
- **Stage D edit (line 95):** Replaced the unverified memory citation `(Mazur--Tate, Duke Math. J. 62 (1991), §3; Bernardi 1981; citation from memory; primary text to verify)` (flag item 6 of `citations_A3_A7_A8.md`) with internal cross-references to the paper's own proofs (`\cref{res:P7.S5.R07.L17,res:P7.S5.R07.L18}` at every prime, `\cref{res:P7.S5.R08.L6,res:P7.S5.R08.L7,res:P7.S5.R08.L8}` when $\abs{2}=1$, and `\cref{res:P7.S5.R08.L1}`~(a) for higher jets in `(c)`), and removed raw Unicode `§`.
- **Verification of statement, proof, and non-circularity:**
  - Part `(i)` matches `Formalism.L2.Th1.B.LogSigmaPullbackCocycleJets` (`StatementD.lean:67-74`, `CurveHyp.lean`, `LawDifferenceThree.lean`) hypothesis for hypothesis and sign for sign ($c(0,0)=-1$, $e(0,0,0)=-1$ verified at lowest order: $\det(X_j^3, X_j, -1)_{j=0,1,2} = -(X_0+X_1+X_2)(X_0-X_1)(X_0-X_2)(X_1-X_2)$; $l'(X)$ is automatically an integral $1$-unit from `LawLog`).
  - Part `(ii)` matches `Formalism.L2.Th1.F.IsogenySigma` (`TranslateProduct.lean:62-67`, `SemiChar.lean:20-23`) verbatim; verified divisors (including $2$-torsion points where $\wp'(P)=0$ gives a double zero), quasi-periodicity multipliers using $\abs{S}+1 = \abs{\alpha}^2$, and leading term $\alpha^2 z^2$ at $z=0$.
  - All six cited labels in `P7_S5_a.tex` exist in `label_index.tsv`, prove the exact claimed steps, and do not depend on `res:A.8.4` (zero circularity).
- **No repairs needed in `res:A.8.4`.**

#### Verbatim `rhq.py` Evidence
```lean
[theorem] Formalism.L2.Th1.B.first_level_all_formal_groups  (Formalism/LocalToGlobal/TorsionIntegrality/FrobeniusFibreCurves/FinalD.lean:23-24, dom=214)
    23| theorem first_level_all_formal_groups : LogSigmaPullbackCocycleJets
        (declaration spans 1 lines)

[def] Formalism.L2.Th1.B.LogSigmaPullbackCocycleJets  (Formalism/LocalToGlobal/TorsionIntegrality/FrobeniusFibreCurves/StatementD.lean:67-74, dom=1)
    67| def LogSigmaPullbackCocycleJets : Prop :=
    68|   ∀ (K : Type) [NormedField K] [IsUltrametricDist K] [CharZero K] (g2 g3 s2 c0 a1 a3 : K)
    69|     (P l i ep : PowerSeries K) (F : MvPowerSeries (Fin 2) K),
    70|     IsWp g2 g3 P → LawLog F l → IsInv l i → CurveHyp F i l P ep c0 → CurveHyp3 F l P ep a1 a3 →
    71|     DivAB (cob F (phO s2 P l)) ∧ swap2 (cob F (phO s2 P l)) = cob F (phO s2 P l) ∧
    72|       Simeq (d1 F (cob F (phO s2 P l))) 0 ∧ Simeq (d1 F (swap2 (cob F (phO s2 P l)))) 0 ∧
    73|       ∀ n : ℕ, 3 ≤ n → ‖PowerSeries.constantCoeff ((Dinv l)^[n] (phO s2 P l))‖ ≤ 1

[theorem] Formalism.L2.Th1.F.isogenySigma  (Formalism/LocalToGlobal/TorsionIntegrality/EisensteinTranslationProducts/MulStableIntegral.lean:18-19, dom=43)
    18| theorem isogenySigma : IsogenySigma
        (declaration spans 2 lines)

[def] Formalism.L2.Th1.F.IsogenySigma  (Formalism/LocalToGlobal/TorsionIntegrality/EisensteinTranslationProducts/TranslateProduct.lean:62-67, dom=1)
    62| def IsogenySigma : Prop :=
    63|   ∀ (L : PeriodPair) (α : ℂ) (S : Finset ℂ), α ≠ 0 → MulStable L α → IsKerReps L α S →
    64|     ∀ z, z ∉ L.lattice →
    65|       sgStar L (α * z) ^ 2
    66|         = α ^ 2 * sgStar L z ^ (2 * (S.card + 1)) * ∏ P ∈ S, (L.weierstrassP z - L.weierstrassP P)
```

---

### 3. `res:A.8.9` (theorem, line 152) — Verdict: `EXACT`

**Title / label / origin / `\Lean`:** `[Weierstrass functions: quasi-periodicity, Legendre's relation, the differential equation, the addition and Frobenius--Stickelberger formulas]`, `\label{res:A.8.9}`, `\Origin{C}`, `\Lean{(none: cited from the literature at the places of use)}`. All metadata preserved intact and match `label_index.tsv`.

#### Mathematical verification
- **Stage D edits (lines 160, 168):** Restricted $\zeta(z+\omega)=\zeta(z)+\eta(\omega)$ in `(b)` to $z\in\C\setminus\Lambda$ (avoiding poles of $\zeta$ at $\Lambda$), while keeping $z\in\C$ for the entire function $\sigma$; clarified in `(f)` that poles in a fundamental parallelogram are counted once per coset modulo $\Lambda$.
- **Independent verification of `(a)`--`(f)`:**
  - `(a)` $\sigma$ entire and odd, $\sigma'(0)=1$, simple zeros on $\Lambda$; $\wp(z) = z^{-2} + \frac{g_2}{20}z^2 + O(z^4)$ and $\sigma(z) = z\exp(-\int_0^z\!\int_0^u (\wp(t)-t^{-2})\,dt\,du)$ near $z=0$.
  - `(b)` Quasi-periodicity with $\operatorname{sg}_\Lambda(\omega) = 1$ iff $\omega/2\in\Lambda$, $-1$ otherwise; Legendre's relation sign $\eta(\omega_1)\omega_2 - \eta(\omega_2)\omega_1 = 2\pi i$ verified directly by positive contour integration around the oriented fundamental parallelogram ($\im(\omega_2/\omega_1) > 0$).
  - `(c)` $\wp'^2 = 4\wp^3 - g_2\wp - g_3$, $\wp'' = 6\wp^2 - g_2/2$, $g_2^3 - 27g_3^2 \ne 0$.
  - `(d)` Addition formula $\sigma(u+v)\sigma(u-v) = \sigma(u)^2\sigma(v)^2(\wp(v)-\wp(u))$ ($u,v\in\C\setminus\Lambda$): sign verified as $u\to 0$ (both sides $-\sigma(v)^2$) and $v\to 0$ (both sides $+\sigma(u)^2$).
  - `(e)` 3-point Frobenius--Stickelberger determinant: sign and factor $-2$ verified at leading order as $u_j\to 0$ (both sides $-2(u_0+u_1+u_2)(u_0-u_1)(u_0-u_2)(u_1-u_2)/(u_0u_1u_2)^3$) and via quasi-periodicity in $u_0$.
  - `(f)` Liouville theorem and residue sum over cosets modulo $\Lambda$.
  - Proof's `\LeanRef` pointers `Formalism.L2.Th1.B.addSgStar` and `Formalism.L2.Th1.B.frobStickLog` verified to exist via `rhq.py sig`; all unverified section/volume citations keep explicit verification markers.
- **No repairs needed in `res:A.8.9`.**

---

### 4. `res:A.8.17` (theorem, line 271) — Verdict: `EXACT`

**Title / label / origin / `\Lean`:** `[Multiplicative representatives, strict $p$-rings and Witt vectors]`, `\label{res:A.8.17}`, `\Origin{C}`, `\Lean{(none: cited from the literature at the places of use)}`. All metadata preserved intact and match `label_index.tsv`.

#### Mathematical verification
- **Stage D edit (line 272):** Added the missing `commutative` hypothesis on $A$ in the definition of $p$-ring (necessary for perfection of $A/pA$ and standard in Serre, *Local Fields*, II.\S5).
- **Independent verification of `(a)`--`(e)`:**
  - `(a)` Existence and uniqueness of Teichm\"uller representative $\tau(y) = \lim_m \hat{y}_m^{p^m}$ via $a\equiv b\pmod{p^k A} \implies a^p\equiv b^p\pmod{p^{k+1} A}$, multiplicativity, and the $y^{p^n}=y$ formula.
  - `(b)` Unique $p$-adic Teichm\"uller expansion $x=\sum_{i\ge 0} p^i\tau(x_i)$ in a strict $p$-ring ($p$ not a zero divisor).
  - `(c)` Existence and uniqueness of lifts $g\colon A\to A'$ of $f\colon A/pA\to A'/pA'$ ($g$ is automatically $p$-adically continuous since $g(p^m A)\subseteq p^m A'$, so $g(\tau(y))=\tau(f(y))$ by uniqueness in `(a)`), and isomorphism lifting when $A'$ is strict.
  - `(d)` $\mathbf{W}(\Bbbk)$ for perfect field $\Bbbk$ of char $p$, Witt Frobenius $\mathrm{F}$ as unique automorphism lifting $y\mapsto y^p$, and uniqueness of complete DVRs with uniformiser $p$ and residue field $\Bbbk$.
  - `(e)` Boundedness hypothesis $\abs{\iota(x)}\le 1$ is essential (ruling out wild discontinuous embeddings $\mathsf{W}\hookrightarrow\C_p$) and forces $p$-adic continuity, sending $\tau(y)$ ($y\in\F_{p^n}$) to $0$ or $(p^n-1)$-st roots of unity in $\cO_{\Q_p^{\mathrm{unr}}}$, hence $\iota(\mathsf{W})\subseteq W(\overline{\F}_p)$ and $\iota\circ\sigma_{\mathsf{W}} = \mathrm{Fr}\circ\iota$.
- **No repairs needed in `res:A.8.17`.**

---

### 5. `res:A.8.21` (theorem, line 329) — Verdict: `DEVIATION` (pre-repair; proof repaired cleanly in place)

**Title / label / origin / `\Lean`:** `[Restricted products of measures]`, `\label{res:A.8.21}`, `\Origin{C}`, `\Lean{PI.VolStabS.rpAbs_holds}`. All metadata preserved intact and match `label_index.tsv`.

#### Mathematical & Lean verification
- **Statement (lines 330--338):** `EXACT` as a classical theorem. For countable $I$, $\sigma$-finite $(W_v, m_v)$, measurable $L_v\subseteq W_v$ with $m_v(L_v)<\infty$, and unconditional convergence of $\prod_{v\in I\setminus T} m_v(L_v)$ to a finite limit in $[0,\infty)$ for every finite $T\subseteq I$, the compatible pieces $\rho_T$ on $\mathcal{R}_T = \{x : x_v\in L_v\text{ for }v\notin T\}$ (taking $\rho_T=0$ whenever $\prod_{v\notin T} m_v(L_v)=0$, verified compatible across $T\subseteq T'$ in all zero and non-zero cases) define a genuinely **$\sigma$-finite** measure $\rho$ on $\prod_v W_v$ (each $\rho_T$ is $\sigma$-finite, there are countably many finite $T\subseteq I$, and $\rho(\prod_v W_v \setminus \bigcup_T \mathcal{R}_T)=0$) satisfying `(a)`--`(c)`. Matches caller `P8_S5_b.tex:391` (`res:P8.S5.R24.L8`).
- **Pre-repair deviation found in Proof (line 342):**
  - Stage D properly guarded the division by $m_v(L_v)$ against the $m_v(L_v)=0$ / vanishing-tail-product case, but left the closing sentence *"The formalization proves the statement from scratch (formalized as \LeanRef{PI.VolStabS.rpAbs\_holds})"* unqualified.
  - In Lean, `PI.VolStabS.RPAbs` (`RestrProdSt.lean:13-25`) asserts only `SFinite ρ` (countable sum of finite measures, sufficient for Fubini in Mathlib) rather than `SigmaFinite ρ`, whereas the printed theorem asserts $\sigma$-finiteness (and the proof had not explained why $\rho$ is $\sigma$-finite).
- **Repair applied in place (`P15_S8.tex`, line 342):** Added the one-clause justification of $\sigma$-finiteness (each piece is $\sigma$-finite and their countable union over finite $T\subseteq I$ carries $\rho$) and qualified the closing sentence to state accurately that `PI.VolStabS.rpAbs_holds` proves the statement from scratch with $s$-finiteness of $\rho$, while the same disjoint-piece decomposition makes $\rho$ $\sigma$-finite. Theorem statement left untouched (`0` statements corrected).

#### Verbatim `rhq.py` Evidence
```lean
[theorem] PI.VolStabS.rpAbs_holds  (Formalism/PeriodIntegrals/UnitaryGroupMassFormula/StabilizerVolume/RpAbsHolds.lean:11-121, dom=20)
    11| theorem rpAbs_holds : RPAbs
        (declaration spans 110 lines)

[def] PI.VolStabS.RPAbs  (Formalism/PeriodIntegrals/UnitaryGroupMassFormula/StabilizerVolume/RestrProdSt.lean:13-25, dom=1)
    13| def RPAbs : Prop :=
    14|   ∀ (ι : Type) [Countable ι] (W : ι → Type) [∀ i, MeasurableSpace (W i)]
    15|     (m : ∀ i, Measure (W i)) [∀ i, SigmaFinite (m i)] (L : ∀ i, Set (W i)),
    16|     (∀ i, MeasurableSet (L i)) → (∀ i, m i (L i) ≠ ⊤) →
    17|     (∀ S : Finset ι, ∃ c : ENNReal, c ≠ ⊤ ∧ HasProd (fun i : {i // i ∉ S} => m i.1 (L i.1)) c) →
    18|     ∃ ρ : Measure (∀ i, W i), SFinite ρ ∧
    19|       ρ {x | ¬ ∀ᶠ i in Filter.cofinite, x i ∈ L i} = 0 ∧
    20|       (∀ i (C : Set (W i)), MeasurableSet C → m i Cᶜ = 0 → ρ {x | x i ∉ C} = 0) ∧
    21|       ∀ f : ∀ i, W i → ℂ, (∀ i, Integrable (f i) (m i)) →
    22|         (∀ᶠ i in Filter.cofinite, f i = (L i).indicator 1) →
    23|         Integrable (fun x => ∏ᶠ i, f i (x i)) ρ ∧
    24|         HasProd (fun i => ∫ w, f i w ∂(m i)) (∫ x, ∏ᶠ i, f i (x i) ∂ρ)
```

---

### 6. `res:A.8.22` (theorem, line 346) — Verdict: `DEVIATION` (pre-repair; proof repaired cleanly in place)

**Title / label / origin / `\Lean`:** `[Weil's integration formula for homogeneous spaces and orbits]`, `\label{res:A.8.22}`, `\Origin{C}`, `\Lean{PI.VolStabS.weil_orbit_u}`. All metadata preserved intact and match `label_index.tsv`.

#### Mathematical & Lean verification
- **Statement (lines 347--359):** `EXACT` as a classical theorem.
  - Stage D's edits to the statement are all mathematically essential and correct: specifying **left** Haar measures $\mu, \mu'$ and **left** $G$-invariance of $\nu, \nu_X$ (verified on the non-unimodular $ax+b$ group and in general: left invariance of $\mu'$ makes $gH \mapsto \int_H f(gh)\,d\mu'(h)$ well-defined, left invariance of $\nu$ makes $m(f) = \int_{G/H}\int_H f(gh)\,d\mu'(h)\,d\nu(gH)$ left $G$-invariant, and comparing $\int_G f(xh_0^{-1})\,d\mu(x)$ forces $\Delta_G|_H = \Delta_H$), specifying the quotient topology and Borel $\sigma$-algebra on $G/H$, adding uniqueness of $\mu'$ in `(b)`, and weakening "compact sets" to "compact measurable sets" for $\nu_X$ in `(b)`.
  - Measurability of $y\mapsto\int_H f(s(y)h)\,d\mu'(h)$ for arbitrary sections $s\colon Gx_0\to G$ holds without any measurability hypothesis on $s$ because the inner integral depends only on $gH = \iota^{-1}(y)$, $g\mapsto \int_H f(gh)\,d\mu'(h)$ is Borel on $G$ by Tonelli, and for locally compact second countable Hausdorff $G$ and closed $H$ the quotient $\sigma$-algebra on the Polish space $G/H$ coincides with the Borel $\sigma$-algebra $\mathcal{B}(G/H)$ (by Suslin's theorem). Matches caller `P8_S5_c.tex:78` (`res:P8.S5.R06.L2`).
- **Pre-repair deviation found in Proof (line 363):**
  - After adding uniqueness of $\mu'$ and weakening "compact sets" to "compact measurable sets" in `(b)`, Stage D left the closing sentence *"The formalization proves~(b) (formalized as \LeanRef{PI.VolStabS.weil\_orbit\_u})"* unqualified.
  - In Lean, `PI.VolStabS.weil_orbit_u` (`ExStabU.lean:185-194`) states **existence** (`∃ μ'`, not `∃! μ'`) of a left Haar measure $\mu'$ on `MulAction.stabilizer G x0` (assuming `∀ K, IsCompact K → νX K < ⊤` in Mathlib's outer-measure sense, rather than only compact measurable sets).
- **Repair applied in place (`P15_S8.tex`, line 363):** Noted the coincidence of quotient and Borel $\sigma$-algebras on $G/H$ (justifying measurability of the inner integral in $y$), qualified the formalisation sentence to state accurately that `PI.VolStabS.weil_orbit_u` proves the existence of $\mu'$ in `(b)` for $\nu_X$ finite on compact sets, and noted that uniqueness of $\mu'$ follows directly from `(a)` (or from uniqueness of left Haar measure on $H$ applied to a compact neighbourhood of $1$ in $G$). Theorem statement left untouched (`0` statements corrected).

#### Verbatim `rhq.py` Evidence
```lean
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

## CHANGED OR ADDED RESULTS

- **Changed or added by this referee (proof refinements only; `0` statements altered):**
  - `res:A.8.21` (proof, line 342: justified $\sigma$-finiteness via the countable union of compatible $\sigma$-finite pieces and accurately qualified `PI.VolStabS.rpAbs_holds` as proving $s$-finiteness of $\rho$).
  - `res:A.8.22` (proof, line 363: noted coincidence of quotient and Borel $\sigma$-algebras on $G/H$, accurately qualified `PI.VolStabS.weil_orbit_u` as proving existence of $\mu'$ in `(b)` for $\nu_X$ finite on compact sets, and noted uniqueness from `(a)` / uniqueness of left Haar measure on $H$).
- **Total Stage D changed or added results (Stage D + referee):**
  - `res:A.8.1`
  - `res:A.8.4`
  - `res:A.8.9`
  - `res:A.8.17`
  - `res:A.8.21`
  - `res:A.8.22`
