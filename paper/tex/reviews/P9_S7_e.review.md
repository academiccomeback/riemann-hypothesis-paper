# Referee Review: `P9_S7_e.tex` (Chunk 5 of 5 of Part IX, Section 7: units `P9.S7.R20` to `P9.S7.R21`)

- **TeX reviewed**: `E:/Riemann Hypothesis/paper/tex/sections/P9_S7_e.tex`
- **Evidence reviewed**: `E:/Riemann Hypothesis/paper/tex/sections/P9_S7_e.evidence.md`
- **Standalone build (`P9_S7_e_ref`)**: `OK`, `pages=10`, `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes `> 10pt` (`max 10pt`), `96` expected undefined references to earlier Part IX sections and Appendix A.
- **Pre-repair tallies**: `0` blockers, `3` majors, `6` minors (`3` statement `DEVIATION`s, `0` `WRONG` statements, `0` `NOT CHECKED`).

---

## STATEMENT AUDIT

| ID | First Lean root | Verdict | What differed |
|---|---|---|---|
| `P9.S7.R20.L1` | `GlobalTheory.T.test_polynomial_shift_total` | **DEVIATION** | Adds "non-empty" on $\Psi$ (`Let $\Psi$ be a finite non-empty set`), whereas `GlobalTheory.T.test_polynomial_shift_total` (and `RootFieldNumerics.test_polynomial_shift_values`, `RootFieldNumerics.TF.jPos`) holds for any finite set $\Psi$ without `[Nonempty Ψ]`. All polynomial definitions, homogeneity, positivity of $\mathrm{testDeg}_j$, and case formulas (i)--(iv) are exact. |
| `P9.S7.R20` | `GlobalTheory.CompanionTheory.Ar.Top.test_height_bound_slope_flat` | **EXACT** | Statement matches `test_height_bound_slope_flat` (including `[Nonempty Ψ]`, real division $\min(j, N-j)/2$ verified via `lower_bound_key_inequality`, and general $(hh,\varphi,C,C',\rd,L_{\mathrm{val}})$). Minor wording improvements: note that $hh=h_{Fl}$ requires $I$ to be a *full* arithmetic intersection system (`P9.S5.R04`), state that $\varphi_p(\tau,n)$ is an arbitrary labelling as in `P9.S5.R01` (not requiring `P9.S7.R14`), clarify "integer $B$" in `(b)`, and use `macros.tex` macros `\vol`, `\rd`. |
| `P9.S7.R21.L1` | `GlobalTheory.CompanionTheory.Ar.Top.tower_T2_of_inputs` | **EXACT** | Matches `tower_T2_of_inputs` and `mean_slope_of_proportional_volume` (including allowing $\Psi=\emptyset$). Minor wording improvements: add "for all $\tau\in\Psi$" in the `WeightHyp` parenthetical, clarify that "change of cutoff for $\varphi$" and "Galois-averaged Theorem B for $hh$" denote the general forms (`RootTower.Prop6`, `RootTower.ThmBA`) with $\delta_p(j,\tau,\varphi_p(\tau),\dots)$ and $hh$ in place of $\varphi_p^{n+1}(\tau_+)$ and $h_{Fl}$, and use `\vol`, `\rd`. |
| `P9.S7.R21.L2` | `GlobalTheory.CompanionTheory.Ar.Top.chain_tower` | **DEVIATION** | (1) Omits the 6 ambient input hypotheses of `chain_tower` (`PB.FlagHeight`, `PB.Inputs`, `SuccessiveMinimaLowerBound`, `SuccessiveMinimaUpperBound`, `AntisymPerturbation.Statement`, `GrassmannianHeightZTwo.Statement`, i.e., `P9.S1.R01`--`P9.S3.R04`, `P9.S2.R25`, `P9.S5.R03`, `P9.S5.R04`) from the statement while invoking them in the proof. (2) Hypothesis `(6)` says "Galois averaging (\cref{res:P9.S7.R08})", whereas `chain_tower` assumes `T.PropA II` (transitive permutation invariance, `\cref{res:P9.S7.R08}\textup{(a)}`) and deduces `ThmBA` in the proof. (3) Hypothesis `(2)` calls `(I1)--(I2)` "convergence, coefficient agreement", whereas `I1` is the logarithmic monomial bound and `I2` is quantitative agreement (and `Conv` is not a separate hypothesis of `chain_tower`). (4) Conclusion cites `\eqref{eq:R21L1-T2}` and `\eqref{eq:R21L1-MeanSlope}` without quantifying over all admissible $(u,g,B)$. |
| `P9.S7.R21` | `GlobalTheory.CompanionTheory.Ar.Top.VolumeTheoremX` | **DEVIATION** | (1) Omits the standing ambient geometric, Arakelov, Hilbert--Samuel, toroidal, and PEL hypotheses under which `VolumeTheoremX` (proved via `final_theorem_of_inputs_right` / `volumeTheoremX_of_inputs`) and the constants $C_h, C_u$ of `P9.S6.R12a` hold. (2) **Letter clash inside statement**: `c` is bound as the coefficient datum (`let $c$ be a coefficient datum`) and reused as the summation index over tower components (`\sum_{c\in\mathcal{C}}\mathrm{slope}(B,c,u)`). (3) **Undefined symbol**: writes `over $\cO_F$` without introducing $F$ as the coefficient field of the coefficient datum. |

---

## Per-Unit Review

### `res:P9.S7.R20.L1` (Shift and total derivatives of the test polynomial)
- **Verdict**: **minor**
- **Lean evidence**: **PROOF-READ** `GlobalTheory.T.test_polynomial_shift_total`, `GlobalTheory.CompanionTheory.Ar.Top.testPoly_facts`, `RootFieldNumerics.test_polynomial_shift_values`, `RootFieldNumerics.TF.jPos` (`TestPolynomialShiftValues.lean`, 17--251), `Formalism.L2.Geo.WeylPolynomialAlgebra.{weyl_coeff, apol_pow, polarization, apol, apol_self_pos, linRoot_eW, linRoot_nuT}` (`WeylPolynomialAlgebra.lean`, 16--409), `Formalism.L2.Geo.BlockVandermondeForms.{dS, dS_apply, dS_X, d_prod_zero, card_smallBlock, card_top}`, `Formalism.L2.Geo.flag_integral_kills_power_sums` (`BlockVandermondeForms.lean`, 16--98).
- **Findings**:
  1. *(Statement deviation / minor)*: Remove "non-empty" on $\Psi$ in line 5 (`Let $\Psi$ be a finite set`); verify the proof works unchanged when $\Psi=\emptyset$ (empty product $\mathrm{fib}=1\ne 0$, $s_0=0$, $K_0=1$, $\mathrm{testDeg}_j=1>0$, (iii)--(iv) vacuous).
  2. *(Minor, C.1 / Lean-name leak)*: Proof line 44 defines `$a_0\mu_j$`, directly echoing Lean `Formalism.L2.Geo.a0Mu`, reusing reserved letters $a$ and $\mu$ (`\slope`), and reading like a product $a_0 \cdot \mu_j$. Replace `$a_0\mu_j$` everywhere in `R20.L1` with `$\mathrm{mu}_0$` (matching `\mathrm{muSmall}_j`).
  3. *(Minor, proof precision)*: On line 44, the sign-reversing involution acts on pairs $(\sigma, i)$ with $\sigma_\tau(i) < N-1$ via $(\sigma_\tau, i) \mapsto (\sigma_\tau\circ(i\ i'), i')$ (replacing only $\sigma_\tau$ without changing $i$ would not preserve the extracted monomial of $G$). Also on line 75 note why $\mathrm{fib}\ne 0$ ($RP$ is an integral domain and each linear factor $x_{\tau,i_1}-x_{\tau,i_2}$ is non-zero, while an empty product is $1$).
  4. *(Routineness of `\LeanRef` pointers)*: All 3 pointers (`weyl_coeff`, `apol_pow`, `polarization`) exist, were **PROOF-READ**, and are genuinely routine algebraic identities.

### `res:P9.S7.R20` (Lower bound for $A_0$)
- **Verdict**: **major**
- **Lean evidence**: **PROOF-READ** `GlobalTheory.CompanionTheory.Ar.Top.test_height_bound_slope_flat`, `lower_bound_key_inequality`, `lower_bound_finite_arith` (`TestHeightBound.lean`, 17--143), `GlobalTheory.T.test_height_bound`, `GlobalTheory.T.cutoff_coefficients_bound`, `GlobalTheory.CompanionTheory.Ar.Top.flat_85_bound` (`CutoffCoefficientsBound.lean`, 15--81), `GlobalTheory.T.tower_height_identity_expansion`, `RootFieldNumerics.tower_point_count_identity` (`TowerPointCountIdentity.lean`, 33--54); **STATEMENT-READ** `RootTower.IdentAt`, `RootTower.LowerBoundAtBase`, `RootTower.PropF`, `RootTower.SlopeLower`, `RootTower.Proportional`, `I9`, `GlobalTheory.T.test_polynomial_remainder_bound`, `GlobalTheory.T.flag_height_test_bound`. (Also verified directly in `TestHeightBound.lean` lines 32, 82--83, 101 that `(min T.j (N - T.j) : ℕ) / 2 * Real.log (N + 1)` uses real division.)
- **Findings**:
  1. *(Major, proof gap / wrong citation)*:
     - Line 118 cites `\cref{res:P9.S7.R16}` to expand~\eqref{eq:R20-identAt} over $\mathrm{testPoly}_j = \sum_{\tau,k} p_k(\tau)Q_{\tau,k}$, whereas `\cref{res:P9.S7.R16}` was stated only for $hh=h_{Fl}$ on a good global tower; the expansion is simply $\R$-linearity of $PP_{B_0}$, $hh$, $\mathrm{Sh}_{j,\sigma}$, and $\mathrm{Tot}_\sigma$ (formalized as `\LeanRef{GlobalTheory.T.tower_height_identity_expansion}`).
     - Line 127 cites `\cref{res:P9.S5.R04}~(iii)` (which applies to $h_{Fl}$, not abstract $hh$) and `\cref{res:P9.S7.R16}` (which was stated for $C'=4, hh=h_{Fl}$) to obtain $\abs{jA_0 + Nb_0}\le C'N\Lambda$, omitting the 5-line proof for general $(hh, C')$ from `flat_85_bound` (testing~\eqref{eq:R20-identAt} at $k=1$ on $Q_1 := (-1)^{d_{Fl}}\prod_{\tau',i} x_{\tau',i}^{N-1-i}$ with $\deg_{Fl}(Q_1)=1$, using hypothesis $hh(p_1(\tau)Q_1)=0$, $\mathrm{restSum}_{j,\mathrm{bad},\varphi}(B_0,\tau,1,Q_1)=0$, $\sum_\sigma\mathrm{Sh}_{j,\sigma}(p_1(\tau)Q_1)=j$, $\sum_\sigma\mathrm{Tot}_\sigma(p_1(\tau)Q_1)=N$, and~(b)).
  2. *(Minor, statement wording & macros)*: Clarify `(when $I$ is a full arithmetic intersection system, $hh=h_{Fl}$ satisfies these hypotheses by \cref{res:P9.S5.R04})`, write "be an arbitrary labelling (as in the remainder sum of \cref{res:P9.S5.R01})" instead of citing `\cref{res:P9.S7.R14}`, clarify "for all integers $B\ge 2$" and "whenever $B\ge 128$ is an integer", and use `\vol`, `\rd` macros.
  3. *(Proof check)*: Redid the numerical bounds ($4\abs{\Psi}N^2\ge N+1$, $1.6 < 7\log 2 = \log 128$, $l/2+1.6\le \frac{3}{2}\Lambda$, Cases 1 and 2 sign checks on $A_0, b_0$); all algebra and inequalities are exact.

### `res:P9.S7.R21.L1` (Weight inequality and mean slope from the base lower bound)
- **Verdict**: **major**
- **Lean evidence**: **PROOF-READ** `GlobalTheory.CompanionTheory.Ar.Top.tower_T2_of_inputs`, `label_term_lower`, `GlobalTheory.T.tower_T2` (`TowerT2.lean`, 23--165), `RootFieldNumerics.mean_slope_of_proportional_volume`, `GlobalTheory.T.mean_slope_proportional_volume`, `GlobalTheory.CompanionTheory.Ar.Top.mean_slope_of_volume_eq` (`MeanSlopeOfProportionalVolume.lean`, 13--40), `GlobalTheory.CompanionTheory.Ar.Top.exists_identAt`, `exists_finite_identity`, `tendsto_coeffs_of_tests`, `eq_of_tendsto_coeffs` (`TowerIdentityAtCutoff.lean`, 37--191), `GlobalTheory.CompanionTheory.Ar.Top.deltaTerm_eq` (`PowerSumDeltaDecomposition.lean`, 57--90), `restTerm_bound_and_tendsto` (`RemainderTermSummable.lean`, 14--15); **STATEMENT-READ** `GlobalTheory.T.{lin_root_remainder_bound, dominant_partial_sum_bounds, flag_shift_total_lin_root_power, homogeneous_power_sum_decomposition}`, `RootTower.{T2, MeanSlope, bracket, Prop6, ThmBA, VolEq}`.
- **Findings**:
  1. *(Major, proof gap / out-of-scope citations)*:
     - Line 192 cites `\cref{res:P9.S7.R16}` for `IdentAt` at $(B, A_0, b_0)$ and for $\abs{jA_0+Nb_0}\le C'N\Lambda_B$ for general $(hh, \varphi, C')$, whereas `\cref{res:P9.S7.R16}` was stated on a good global tower with $hh=h_{Fl}$ and $C'=4$. Fix by summarizing the Step-3 limit argument of `\cref{res:P9.S7.R16}` in the general setting (`GlobalTheory.T.tower_identity_at_cutoff`) and citing the general bound $\abs{jA_0+Nb_0}\le C'N\Lambda_B$ proved in `\cref{res:P9.S7.R20}` (and likewise using `\LeanRef{GlobalTheory.T.tower_height_identity_expansion}` instead of `\cref{res:P9.S7.R16}` on line 194).
     - Line 201 cites `\cref{res:P9.S5.R04}~(ii)` instead of the non-negativity hypothesis assumed on $hh$.
  2. *(Minor, empty $\Psi$ case for~\eqref{eq:R21L1-MeanSlope})*: Line 190 handles $\Psi=\emptyset$ only for~\eqref{eq:R21L1-T2} and then assumes $\Psi\ne\emptyset$; note also that when $\Psi=\emptyset$, $\mathrm{flagDeg}(u)=1>0$ (`\cref{res:P9.S5.R01}`) and $PP_{B,c}(0)=0$, so both sides of~\eqref{eq:R21L1-MeanSlope} vanish as well.
  3. *(Minor, statement wording & macros)*: Add "for all $\tau\in\Psi$" in the `WeightHyp` parenthetical; clarify that "change of cutoff for $\varphi$" and "Galois-averaged Theorem~B for $hh$" refer to the identities of `\cref{res:P9.S7.R14}\textup{(ii)}` (with $\delta_p(j,\tau,\varphi_p(\tau),\dots)$) and `\cref{res:P9.S7.R08}\textup{(b)}` (with $hh$ in place of $h_{Fl}$); use `\vol`, `\rd`.
  4. *(Proof check)*: Verified `label_term_lower` and partial-sum rearrangement $A_0\mathsf{s}_\sigma+b_0\mathsf{t}_\sigma = A_0(\mathsf{s}_\sigma - \frac{j}{N}\mathsf{t}_\sigma) + (jA_0+Nb_0)\frac{\mathsf{t}_\sigma}{N}$ and division by $(d_{Fl}+1)\vol_T\mathrm{flagDeg}(u)>0$. All inequalities are exact.

### `res:P9.S7.R21.L2` (Assembly of the tower inputs)
- **Verdict**: **major**
- **Lean evidence**: **PROOF-READ** `GlobalTheory.CompanionTheory.Ar.Top.chain_tower` (`TowerWeilInputsCombined.lean`, 22--54), `GlobalTheory.T.tower_weil_inputs_combined`; **STATEMENT-READ** `GlobalTheory.T.{tower_I3_of_semipositive_nef, tower_T1_limit, tower_weil_theorem, flag_height_I9_properties, tower_theorem_B, flag_height_label_invariant, tower_theorem_B_averaged, flag_height_test_bound, flag_variety_boundary_dimension_drop}`.
- **Findings**:
  1. *(Major, statement deviation)*:
     - Add the 6 ambient input hypotheses of `chain_tower` (`\cref{res:P9.S1.R01}--\cref{res:P9.S3.R04}`, `\cref{res:P9.S2.R25}`, `\cref{res:P9.S5.R03,res:P9.S5.R04}`) to the statement.
     - Replace "Galois averaging (\cref{res:P9.S7.R08})" in `(6)` with "permutation invariance under a transitive subgroup $\Gamma\le\operatorname{Sym}(\Psi)$ (\cref{res:P9.S7.R08}\textup{(a)})" (matching `T.PropA II`), and update line 260 in the proof accordingly.
     - Fix `(2)` to "the regularised-metric monomial bound~(I1), quantitative agreement~(I2), and semipositivity~(A1) (\cref{res:P9.S6.R06})".
     - Add "for all admissible $u,g,B$ as in \cref{res:P9.S7.R21.L1}" to the conclusion so `\eqref{eq:R21L1-T2}` and `\eqref{eq:R21L1-MeanSlope}` are properly quantified.
  2. *(Minor)*: Clarify on line 262 that `\cref{res:P9.S7.R20}` also uses `\cref{res:P9.S5.R04}\textup{(v)}`; use `\rd` macro.

### `res:P9.S7.R21` (One-sided arithmetic volume theorem on good towers)
- **Verdict**: **major**
- **Lean evidence**: **PROOF-READ** `GlobalTheory.CompanionTheory.Ar.Cusp.{volumeTheoremX_of_inputs, slopeLower_mono_top}` (`VolumeTheoremOfInputs.lean`, 55--122), `GlobalTheory.CompanionTheory.Ar.Top.goodTower_and_volume` (`GoodTowerVolumeTheorem.lean`, 36--51), `GlobalTheory.CompanionTheory.Ar.Link.given_of_use` (`GivenOfUse.lean`, 11--18), `GlobalTheory.CompanionTheory.Ar.Top.given_of_inputs` (`FinalTheoremOfInputsLeft.lean`, 22--26), `GlobalTheory.CompanionTheory.Ar.Top.goodTower_volume_of_reduced` (`FinalTheoremOfInputsRight.lean`, 28--40), `GlobalTheory.CompanionTheory.Ar.Top.HostNumbers.host_numbers` and helpers (`CmHostRankBounds.lean`, 23--210), `GlobalTheory.CompanionTheory.Ar.Cusp.TopNine.nineGeoU_of_given` (`ExistsGeometricHeightConstants.lean`, 17--25); **STATEMENT-READ** `GlobalTheory.CompanionTheory.Ar.Top.{VolumeTheoremX, GoodOrigin.Extra, IsGlobal, Given}`, `GlobalTheory.CompanionTheory.Ar.{hostRd, hostLval, TowerOrigin, RootOrigin, FixedData}`, `ReciprocityTheory.ChartRestriction.G.Geo.Tor.{Host, Datum}`, `GlobalTheory.T.{final_theorem_of_inputs_left, final_theorem_of_inputs_right, good_tower_intersection_extra, good_tower_real_extra, good_tower_global_conditions, good_tower_propA_of_global_extra, PropFTop_holds, slope_lower_base_settings, base_setting_of_good_tower}`, `GlobalTheory.IndefiniteRowSideFullHecke.ComponentMean.VolEq` (confirmed to be the Section 8 cover-side predicate, rightly omitted from `\Lean`).
- **Findings**:
  1. *(Major, statement deviation / letter clash / undefined symbol)*:
     - Add the standing ambient hypothesis clause (`\cref{res:P9.S1.R01}--\cref{res:P9.S4.R13}`, `\cref{res:P9.S5.R03,res:P9.S5.R04}`, `\cref{res:P9.S6.R09}`, `\cref{res:A.9.1}--\cref{res:A.9.11}`, specifically the inputs of `\cref{res:P9.S6.R04}--\cref{res:P9.S7.R16}`) matching `final_theorem_of_inputs_right` / `volumeTheoremX_of_inputs` and `P9.S6.R12a`.
     - Rename the coefficient datum from `$c$` to `$c_0$` with coefficient field $F_{c_0}$ (and model over $\cO_{F_{c_0}}$), eliminating both the letter clash with the summation variable $c\in\mathcal{C}$ in~\eqref{eq:R21-slope} and the undefined symbol $F$.
  2. *(Minor)*:
     - On line 300, clarify `\cref{res:P9.S7.R08}\textup{(a)}` for `PropA` (`$T$ satisfies transitive permutation invariance of $PP_B$`).
     - On line 302, add `(when $Y$ has split components)` in the parenthetical remark combining `\cref{res:P9.S7.R21}` with `\cref{res:P9.S6.R04}` (since `GoodTowerExistsX` requires `SplitComps Y`).
     - Use `\macros.tex` macros `\rd`, `\LdL{\chid}`, `\vol`.
  3. *(Routineness of `\LeanRef` pointers)*: All 6 pointers in `R21` (`given_of_use`, `final_theorem_of_inputs_left`, `host_numbers`, `slopeLower_mono_top`, `goodTower_and_volume`, `final_theorem_of_inputs_right`) exist, were **PROOF-READ**, and are genuine routine wiring/arithmetic/monotonicity verifications.

---

## Completeness, Order, Style Rules W1--W12, and Ledger Check
- All 2 units (`P9.S7.R20`, `P9.S7.R21`) and 3 split helper lemmas (`R20.L1`, `R21.L1`, `R21.L2`) are present in valid dependency order, properly labelled `res:<id>`, with `\Origin{F}` and `\Lean{...}` lines.
- No Ledger remarks are present or needed: every real argument is reconstructed cleanly from the Lean proofs.
- Fix British spelling (`factorising` on line 44) and `macros.tex` compliance (`\vol`, `\rd`, `\LdL{\chid}`).
