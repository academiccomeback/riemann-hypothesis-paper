# Referee Review of `P5_S1_b.tex` (Units `P5.S1.R17` to `P5.S1.R20` + `P5.S1.R20.L1`)

Reviewed against the Lean 4 archive (`E:/Riemann Hypothesis/lean-archive/lean/src/`) and `E:/Riemann Hypothesis/paper/blueprint/results_part5.jsonl`, `blueprint.md`, `macros.tex`, `preamble.tex`, and `P5_S1_b.evidence.md`.

---

## STATEMENT AUDIT

| Unit ID | First Lean Root | Verdict | What Differed |
|---|---|---|---|
| `P5.S1.R17` | `Formalism.MainNotions.TaylorLogMetric.logOmVal` | EXACT | Matches `logOmVal`, `chK`, `logDerivativeAtOne`, `mmM`, `ellT`, `logMet`, `meanLogOm`, `logOmVal_eq`, `Host.rdE`, `Host.v`, `Host.AA0`. Totality/junk values (`liftM`, `L(1,\chid)\ne 0`, positivity of `rd_E`, `v`, `area`) are explicitly guarded. (Minor wording polish only: clarify `\chid` vs `P5.S1.R01` and cite `P3.S4.R02` alongside `P3.S4.R01e` for `\sigma_\tau`; add `Host.v` to `\Lean`.) |
| `P5.S1.R18` | `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.B5.lineR_eq` | EXACT | Matches `lineR_eq`, `index_lineR`, `br_b_spec`, `absNorm_inv_mul_different`, `natAbs_discr_eq`, `sum_emb_dualBasis_complex`, `two_log_brN`, `induced_type`, `admG1`. (Minor wording polish: replace "$\Kd$-embeddings $E\to\C$" with "embeddings $E\to\C$ extending $\phi_0|_\Kd$", and untangle "containing all $\sigma_\tau(E)$ and every $\tau\in\Pl$" in `(ii)`.) |
| `P5.S1.R19` | `GlobalTheory.MeanPeriodClosed.meanPeriodAt` | EXACT | Matches `meanPeriodAt`, `meanPeriod`, `meanLogPeriod_chowlaSelberg`, `br_meanLogOm_eq`, `mean_logMet_eq`, `mean_logMetric_generator_eq_meanPeriod`, `ellT_eq_span_of_le`, `ellT_eq_span`, `isKroneckerChar_quadraticChar`. Misplaced root `kerSide_chainS` (Part XIII consumer) was properly excluded. |
| `P5.S1.R20.L1` | `GlobalTheory.lineHerm` | DEVIATION | (1) **Letter clash inside one statement**: $\nu\colon\Hom(L,\C)\to(0,\infty)$ is quantified in the lemma preamble and re-quantified with domain $\Hom(M,\C)$ in part `(b)`. (2) **Over-restricted hypothesis**: `(b)` assumed $K$ is a quadratic field, whereas `GlobalTheory.two_mul_deg_lineHerm_different` holds for any number field $K$ and CM extension $E\supseteq K$ (with $\overline{\mathfrak A}$ under complex conjugation of $E$). |
| `P5.S1.R20` | `GlobalTheory.chowla_selberg_lie_lines` | DEVIATION | (1) **Omitted `principally`**: preamble and `(b)` wrote "polarised abelian scheme(s)" whereas `Out.PolAV` includes `KTriv` (principally polarised, as in `P5.S1.R12` and `statement_sketch`). (2) **Letter clash inside `(a)`**: both class points $\tau_C\in\mathbb H$ and the homomorphism $\tau\colon E\to L$ used $\tau$. (3) **Quantifier in `(a)`**: text assumes "for some $\sigma\colon K\to\C$ and class points $\tau_C\in\mathbb H$" whereas `chowla_selberg_of_mean_log` has `∀ σ τ` (mathematically equivalent via `P5.S1.R05`~(ii) and `P5.S1.R01.rem`, and Lean's proof only instantiates at one pair). (4) **Minor precision**: clarify `at s|_{\cO_M}` in `(b)`(2), $f_1,f_2\colon T\to A$ (not undefined $A_S$), projections $p_1,p_2$, $\alpha(\omega_E)$ acting on $v$ by $w$, and CM field $E'\supseteq K$ for `(3)` inside `(c)`. |

---

## Summary Tallies (BEFORE Repair)

- **Blockers found:** 0
- **Majors found:** 2 (`P5.S1.R19` Remark `rem:P5.S1.R19.faltings` sign error; `P5.S1.R20.L1` proof `(b)` factor-of-2 error + statement $\nu$-clash/over-restriction)
- **Statement verdicts:** 3 `EXACT`, 2 `DEVIATION`, 0 `WRONG`, 0 `NOT CHECKED`
- **Minors found:** 8 (across `R17`, `R18`, `R19`, `R20.L1`, `R20`)
- **Initial build (`build_section.py --name P5_S1_b_ref`):** OK, 6 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt, 42 undefined external references (18 unique keys outside `P5_S1_b`).
- **Lean index & `\LeanRef` audit:** All 49 declarations (40 in `\Lean`, 9 in `\LeanRef`) exist in `E:/Riemann Hypothesis/analysis/index/decls.sqlite`. All 9 `\LeanRef` declarations were `PROOF-READ` and confirmed genuinely routine.

---

## Unit-by-Unit Referee Report

### 1. `P5.S1.R17` — Definition: $\log\Om$, the lines $\ell_\tau$, the mean log period
- **Verdict:** **correct**
- **Lean evidence:**
  - `PROOF-READ` / `READ (body)`: `Formalism.MainNotions.TaylorLogMetric.{chK, logDerivativeAtOne, logOmVal, mmM, ellT, logMet, meanLogOm}`, `Formalism.BasicNotions.Host.{rdE, v, AA0}`, `GlobalTheory.IndefiniteRowSideFullHecke.MeanPeriodLogarithms.logOmVal_eq`.
  - Checked `chK` uses `(quadraticChar (ZMod D.host.d)).ringHomComp (Int.castRingHom ℂ)`, `logDerivativeAtOne` takes `(L'/L(1, chK)).re` (non-zero denominator explicitly justified via `P5.S1.R05` and `A.1.2`), `rdE` and `v = rdE/2` are strictly positive, and requiring $M\subset\C$ to contain all $\sigma_\tau(E)$ eliminates `liftM` junk values.
- **Exact fix (minor polish):**
  - Clarify in `(a)` that quadratic reciprocity identifies the Legendre symbol modulo~$d$ with the Kronecker character $\chid$ for~$-d$ (`P5.S1.R01`).
  - Cite `\cref{res:P3.S4.R02}` alongside `\cref{res:P3.S4.R01e}` for $\sigma_\tau:=\phi_0\circ\mathrm{gal}^{-1}(\tau)$, and add `Formalism.BasicNotions.Host.v` to `\Lean{...}`.

### 2. `P5.S1.R18` — Lemma: The lines $\ell_\tau$ and the norm of $\mathfrak b$
- **Verdict:** **minor**
- **Lean evidence:**
  - `PROOF-READ`: `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.B5.{lineR_eq, index_lineR, br_b_spec, absNorm_inv_mul_different, natAbs_discr_eq, sum_emb_dualBasis_complex, dual_eq_inv_mul_different, mem_imI_iff, mem_mmR_iff, map_mulLeft_den_span_image_eq_map_num, index_imI, index_imI_ext, index_image_ideal, absNorm_galois_smul'}`, `GlobalTheory.MeanPeriodClosed.two_log_brN`, `GlobalTheory.InducedType.{induced_type, galK_bijective, restrict_K, sum_eq_trace, permutes}`, `Formalism.MainNotions.StandardLatticesGL3.{admG1, FixK}`.
  - All 5 `\LeanRef` pointers verified as routine. Recomputed the dual-basis orthogonality identity $\sum_l\sigma_\tau(e_l)\sigma_\kappa(e'_l)=\delta_{\tau,\kappa}$, projective decomposition orthogonality $\sum_\iota\sigma_\tau(\beta_\iota)\sigma_\kappa(z_\iota)=\delta_{\tau,\kappa}$, index identity, and tower formula.
- **Exact fix:**
  - Statement `(i)` & proof `(i)`: replace "all $\Kd$-embeddings $E\to\C$" / "$\Hom_\Kd(E,\C)$" with "all embeddings $E\to\C$ extending $\phi_0|_\Kd$" so no canonical $\Kd$-algebra structure on $\C$ is assumed.
  - Statement `(ii)`: change "containing all $\sigma_\tau(E)$ and every $\tau\in\Pl$" to "containing $\sigma_{\tau'}(E)$ for all $\tau'\in\Pl$, and every $\tau\in\Pl$".
  - Proof `(i)`: note explicitly that $1\in\Pl$ gives $\sigma_1=\phi_0$ so $\phi_0(E)\subseteq M$ (matching `InducedTypeThetaGenusOnePermutes.lean:56-58`).
  - Proof `(ii)`: explicitly state that expanding $e_l$ via $(z_\iota,\lambda_\iota)$ and $\beta_\iota$ in $(e'_l)$ gives $\sum_{\iota\in S_0}\sigma_\tau(\beta_\iota)\sigma_\kappa(z_\iota)=\sum_l\sigma_\tau(e'_l)\sigma_\kappa(e_l)=\delta_{\tau,\kappa}$ and $w_\kappa=\sum_\tau w_\tau\delta_{\tau,\kappa}=\sum_\iota c_\iota\sigma_\kappa(z_\iota)$.

### 3. `P5.S1.R19` — Theorem: The mean log period equals $\log\Om$ (plus Remark `rem:P5.S1.R19.faltings`)
- **Verdict:** **major**
- **Lean evidence:**
  - `PROOF-READ`: `GlobalTheory.MeanPeriodClosed.{meanPeriodAt, meanPeriod}`, `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.B5.{br_meanLogOm_eq, br_sum_log_norm_sq}`, `GlobalTheory.PeriodMean.mean_log_period`, `GlobalTheory.MeanPeriodGenerator.{mean_logMet_eq, ellT_eq_span}`, `GlobalTheory.EigenlineBaseChange.{ellT_eq_span_of_le, span_eq_top}`, `GlobalTheory.Glob.{mem_ellT_iff, meanLogOm_eq_of_gen}`, `GlobalTheory.isKroneckerChar_quadraticChar`.
  - `STATEMENT-READ`: `GlobalTheory.T.{meanLogPeriod_chowlaSelberg, mean_logMetric_generator_eq_meanPeriod}`.
  - Confirmed `GlobalTheory.KernelHalfS.kerSide_chainS` is a Part XIII consumer (`P13_S2_a.tex:295`) and is properly omitted from `R19`. Recomputed both `(i)` and `(ii)`.
- **Issues & exact fix:**
  - **Major (sign error in Remark `rem:P5.S1.R19.faltings`)**: Line 69 writes that the left-hand side of `R19`~(i) equals $-2\deg(\ell_\tau(M))$ for the Arakelov metric $\pi\abs{\rho(s)}^2/\operatorname{area}(\Lambda^\rho)$. In `P5.S1.R20.L1`~(a) (`ConjSymm.lean:48-50`), $\deg(\mathfrak c,\mathcal H_\nu)=\frac{1}{[L:\Q]}\bigl(\log[\mathfrak c:\cO_L y_0]-\frac12\sum_\sigma\log(\nu(\sigma)\abs{\sigma(y_0)}^2)\bigr)$, so with $\nu(\rho)=\pi/\operatorname{area}(\Lambda^\rho)$, the left-hand side of `R19`~(i) equals **$+2\deg(\ell_\tau(M))$** (matching $+2\deg$ in `P5.S1.R20`~(a) and `A.8.1`~(c)). Change $-2\deg(\ell_\tau(M))$ to $2\deg(\ell_\tau(M))$ and cross-reference `P5.S1.R20.L1`.
  - **Minor (proof `(ii)`)**: Explicitly note why $y\in\ell_\tau(M')\iff y\sigma_\tau(\bar\alpha)\in\cO_{M'}$ for all $\alpha\in\mathfrak b^{-1}$ (via `P5.S1.R18`~(ii), `mem_imI_iff`, and $(\mathfrak b^{-1}\mathfrak D_{E/\Kd})^{-1}=\bar{\mathfrak b}^{-1}=\overline{\mathfrak b^{-1}}$), why $\mathfrak I\subseteq\cO_{M_0}$ is a non-zero integral ideal ($1\in\mathfrak b^{-1}$), and rename $\zeta$ to $z$ to avoid confusion with $\zeta(s)$.

### 4. `P5.S1.R20.L1` — Helper Lemma: Degree of rank-one hermitian lines and different-dual ideals
- **Verdict:** **major**
- **Lean evidence:**
  - `PROOF-READ`: `GlobalTheory.{lineHerm, deg_lineHerm, two_mul_deg_lineHerm_different, absNorm_extendedHom, exists_fractionalIdeal_eq_span_image, meanLog_comp, log_absNorm_conjFrac, log_rootDiscr_tower}`, `ReciprocityTheory.GeometryOfNumbersTheory.{deg, degreeOfFamily, meanLog, arakelovDegree_eq_degreeOfFamily}`.
- **Issues & exact fix:**
  - **Major (factor-of-2 error in proof `(b)`)**: Line 89 asserts "$2\log\mathrm N(\mathfrak A\mathfrak D_{E/K})=\log\mathrm N(\mathfrak D_{E/K})$. By the discriminant-different tower identity $\abs{d_E}=\mathrm N(\mathfrak D_{E/K})\,\abs{d_K}^{[E:K]}$, this equals $\frac12[E:\Q](\log\rd_E-\log\rd_K)$." In fact, dividing $\log\abs{d_E}=\log\mathrm N(\mathfrak D_{E/K})+[E:K]\log\abs{d_K}$ by $[E:\Q]=[K:\Q][E:K]$ gives $\log\mathrm N(\mathfrak D_{E/K})=[E:\Q](\log\rd_E-\log\rd_K)$, so $2\log\mathrm N(\mathfrak A\mathfrak D_{E/K})=[E:\Q](\log\rd_E-\log\rd_K)$ (twice the claimed value; it is $\log\mathrm N(\mathfrak A\mathfrak D_{E/K})$ without the $2$ that equals $\frac12[E:\Q](\log\rd_E-\log\rd_K)$). Fix the displayed factor and also note $\mathfrak A\ne(0)$ (so $\mathfrak c\ne(0)$) and viewing $L$ as an $E$-extension via $\tau$ and $M$-extension via $\iota$.
  - **Statement deviations**: Move $\nu\colon\Hom(L,\C)\to(0,\infty)$ from the lemma preamble into part `(a)` so it does not clash with $\nu\colon\Hom(M,\C)\to(0,\infty)$ in part `(b)`; and in `(b)`, relax "a CM extension of a quadratic field $K$" to "Let $K$ be a number field, $E\supseteq K$ a CM field with complex conjugation $y\mapsto\bar y$" to match `two_mul_deg_lineHerm_different`.

### 5. `P5.S1.R20` — Proposition: Abelian-scheme form of Chowla--Selberg (Lie lines)
- **Verdict:** **minor** (with `DEVIATION` in statement audit)
- **Lean evidence:**
  - `PROOF-READ`: `GlobalTheory.{chowla_selberg_of_mean_log, chowla_selberg_lie_lines, cmCurve_of_uniformisation, cmCurve_closed, rootDiscr_eq_sqrt, ringOfIntegers_sqrt_neg_three_mod_four, half_one_add_sqrt_quadratic, isLieNormSq_iff_eq_pi_div_covolume, hermForm_principal_dim_one}`, `GlobalTheory.CM.EllExists.exists_ell_pos`, `GlobalTheory.CM.{exists_okAct_of_equation, exists_oAct_extend_dedekind, exists_normalised_polarisation, kTriv_of_lamEq}`, `GlobalTheory.PrimNorm.{exists_normalised_bundle, hasGen_iff, lbIso_iff}`, `GlobalTheory.CurveAdjoint.lamEq_act_bar`, `GlobalTheory.CommonField.exists_common_field`, `GlobalTheory.isIntegral_of_hom_derivative`, `GlobalTheory.NormHom.lieNormSq_comp`, `GlobalTheory.thetaUnifAV_all`, `GlobalTheory.polBaseChange_holds`, `GlobalTheory.homExtension_semiAbelian_dvr_unconditional`.
  - `READ (body)`: `GlobalTheory.{CMCurve, IsPolFibre, IsVecOver, IsLieNormSq, PureType.IsQuadLattice}`, `GlobalTheory.CM.{LamEq, WeilEq, OK, wK, Ell, Ell.IsPrincipalAt, Ell.HasPeriod}`, `ReciprocityTheory.ChartRestriction.G.Geo.Tor.{Host, HolUnif, hermForm}`, `ReciprocityTheory.ChartRestriction.G.Semi.cubeLB`, `ReciprocityTheory.ChartRestriction.G.Out.{PolAV, Rigidified, Sym, RelAmple, KTriv}`.
  - `STATEMENT-READ`: `GlobalTheory.T.{exists_numberField_defining_cm_curve_homs, exists_cmAdjoin_action_of_equation, isIntegral_derivative_curve_hom_good_reduction, cmAction_polarisedCurve_adjoint_conj, mean_log_lieNormSq_eq_mean_log_eta_alt}`.
- **Issues & exact fix:**
  - **Statement deviations**:
    1. Restore **principally** in `principally polarised abelian scheme(s)` in the preamble and `(b)` to match `Out.PolAV` (`KTriv`) and `P5.S1.R12`.
    2. Resolve the letter clash in `(a)` between class points $\tau_C\in\mathbb H$ and the homomorphism $\tau\colon E\to L$ by renaming $\tau\colon E\to L$ in `(a)` to $\kappa\colon E\to L$. (Keep "for some $\sigma\colon K\to\C$ and class points $\tau_C\in\mathbb H$" as mathematically equivalent to `∀ σ τ` in `chowla_selberg_of_mean_log` via `P5.S1.R05`~(ii) and `P5.S1.R01.rem`.)
    3. Clarify `at $s|_{\cO_M}$` in `(b)`(2), write $f_1,f_2\colon T\to A$ (instead of undefined $A_S$) and name the projections $p_1,p_2\colon A\times_{\cO_M}A\to A$ in `(c)`, specify "extending $W$ (meaning $\alpha(\omega_E)_M=W$) with $\alpha(\omega_E)$ acting on $v$ by $w$", and clarify `(c)` retains `(1)--(3)` "(with the second identity of `(a)` valid for every CM field $E'\supseteq K$)" so $E$ in `(c)` does not obscure the quantifier in `(a)`.
  - **Proof fixes (minor)**:
    1. In `(b)` proof: note $\sigma_0(K)\subseteq\Bbbk\subseteq M$ directly gives $\kappa\colon K\hookrightarrow M$; note `P5.S1.R13`~(i) is applied to $(P,P)$, $(P,Q_C)$, and $(Q_C,P)$; write $L_{0,s|_{\cO_\Bbbk}}$, $L_{C,s|_{\cO_\Bbbk}}$ explicitly; cite `\cref{res:P5.S1.R12}`~(iii) and `\cref{res:A.8.8}` (instead of `\cref{res:A.9.7}`) for existence of a uniformisation and unimodularity of $\im H_s$.
    2. In `(c)` proof: apply `(b)` directly to the given $K$ (with $\sigma_0(\vartheta)=i\sqrt d$) rather than redefining $K=\Q(i\sqrt d)$; define $H(z_1,z_2):=z_1^{\mathsf T}H_s\overline{z_2}$ before writing $\im H(\dots)$; explain $c(\bar z)=\overline{c(z)}$ from $\overline{\omega_E}=1-\omega_E$; and record why $\mathcal L'$ keeps relative ampleness ($(\mathcal L')^{\otimes 2}\cong\mathcal L^{\otimes 2}$ from $D_2(\mathcal L';\mathrm{id}_A,\mathrm{id}_A)\cong D_2(\mathcal L;\mathrm{id}_A,\mathrm{id}_A)$ and symmetry) and $\nu(s)$ (equality of Weil pairings / complex Hermitian forms $H_s$ via $D_2(\mathcal L';p_1,p_2)\cong D_2(\mathcal L;p_1,p_2)$).
