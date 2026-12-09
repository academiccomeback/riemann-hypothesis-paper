# Evidence for P8_S4_e (unit P8.S4.R30; chunk 5 of 7 of P8.S4 "The archimedean carrier")

File: `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_e.tex`. Build (harness `build_section.py --name P8_S4_e`): OK, **17 pages**, 0 undefined control sequences, 0 undefined references, 0 multiply defined labels. 47 overfull boxes > 10pt remain; all but a handful are caused by long unbreakable `\LeanRef{...}` names (up to 95 characters in `\ttfamily`), the rest are short inline formulas (< 50pt). All wide displays were broken.

## Structure delivered ("Split REQUIRED" / tracing queue)

The unit was split, after reading the Lean proof, into nine lemmas placed before the theorem:

| label | content | Lean entry point (statement Prop) |
|---|---|---|
| `res:P8.S4.R30.L1` | absolute convergence of the block and long orbital integrals | `P.orbital_integral_converges_abs` (`G.OmConverges`) |
| `res:P8.S4.R30.L2` | tails: (a) TailBound, (b) TailStep, (c) large t | `P.tailBound_statement`, `P.orbit_tail_estimate`, `P.germ_large_parameter` (`G.TailBound`, `G.TailStep`, `G.GermLargeT`) |
| `res:P8.S4.R30.L3` | coordinates adapted to the critical points (corner relation, solved entry, phase split) | `P.change_of_variables_xy` (`G.InnerXY`), `P.det_matrix_xy` (`G.DetMXY`) |
| `res:P8.S4.R30.L4` | the phase function: critical points, Hessian, gradient bounds, Morse bound, relative derivatives | `P.phase_function_critical_points`, `P.hessian_*`, `P.gradient_lower_bound`, `P.G1.gradSmall6`, `P.phase_near_critical`, `P.phase_relative_deriv` |
| `res:P8.S4.R30.L5` | amplitude: localisation, far/critical derivative bounds, continuity | `P.cofactor_lower_bound_radius`, `P.product_lower_bound`, `P.amplitude_bound_far`, `P.amplitude_bound_critical`, `P.amplitude_continuous_at_critical` |
| `res:P8.S4.R30.L6` | (a) non-stationary phase, (b) stationary phase | `P.nonstationary_phase` (`G.NonStatPhase`), `P.stationary_phase_holomorphic` (`G.StationaryPhase`) |
| `res:P8.S4.R30.L7` | integral away from critical points is `O(K|t|^{m+2})` | `P.nonstationary_estimate` (`G.NonStatStep`) |
| `res:P8.S4.R30.L8` | integral near a critical point (stationary phase in x, then y) | `P.stationary_estimate` (`G.StatStep`) |
| `res:P8.S4.R30.L9` | amplitude at the critical point tends to the long-orbit integrand at rate `O(K|t|)`; substitution to `I^long` | `P.amplitude_limit` (`G.AmpLimit`), `P.limit_integral` (`G.LimitIntegral`) |
| `res:P8.S4.R30` | Theorem (germ expansion with rate) | `P.germ_rate` : `G.GermRate`, assembly `P.germ_rate_of_estimates` : `G.GermRateOfSteps` |

(`P.` = `Formalism.FourierDecayAlt.P.`, `G.` = `Formalism.FourierDecayAlt.G.`.) One unnumbered notation block (N1)–(N7) precedes the lemmas, and one remark `res:P8.S4.R30.rem` follows the theorem.

## Root check and statement

- First Lean root `Formalism.FourierDecayAlt.P.germ_rate : G.GermRate` (STATEMENT-READ, body is the one-line application of `germ_rate_of_estimates` to the 13 step theorems, PROOF-READ). `G.GermRate` unfolded completely from `StatementG.lean` lines 1–107 (`psi`, `mu`, `muPi`, `UT`, `strictUpper`, `upper`, `wMat`, `blk`, `ptLong`, `ptBlock`, `lowRow`, `superSum`, `subSum`, `Mat`, `detM`, `OmLong`, `BlockCoord`, `muBlock`, `blockIntegrand`, `OmBlock`, `DerivBound`, `rootSet`, `detSet`, `mainTerm`, `remainder`). The printed statement contains no Lean identifier. Lean's `(-1)^(m+3)` is printed as `(-1)^(m+1)`; `ph = fun _ => 1` (the `GermRate` form) is used.
- **Disagreements sketch vs Lean.** (1) The sketch says the derivative bound holds "on the set det ∈ K_c"; Lean: on `det Z ∈ detSet (m+1) Kc = det(w_{m+1})·Kc` (factor ±1). Followed Lean. (2) The unit title mentions "Theorem U"; the Lean roots carry only `G.GermRate`. The census (sweep_S13 H11) lists `U.TheoremU` (theorem_u, dom 246) as a separate statement which is **not** a root of this unit and is not stated here. Title kept as given. (3) Sketch is silent on the explicit constants; the proof gives `C1 = 946`, `C2 = 5` (PROOF-READ: `germ_rate_of_estimates` takes `C1 = E1+E2+3(C0+2)+3`, `C2 = C2(NonStat)+2 = 5`; `E1 = 172+2` (StatStep: `E_crit+2`, `E_crit = 4(a+2b)`), `E2 = 4(a+b)+1 = 109` (AmpLimit), `C0 = 2(C9+1) = 218`, `C9 = 4(a+b) = 108` (AmpBoundFar), with `(a,b) = (11,16)` from `EtaleIntegralityFacts.core`). Printed as "the proof gives"; only existence is asserted.
- Readiness B: no statement pass required; the unfolding above serves as one. The qualitative `G.Germ` (`germExpansion_true`, outside the cone) is not stated.

## Declarations read, by lemma

**Theorem / assembly** — PROOF-READ: `P.germ_rate`, `P.germ_rate_of_estimates` (StationaryPhaseEstimates.lean 687–876), `DiagonalPointSigmaFinite.{inner_osc, gr_term, gr_block_split, gr_osc_split, root_bound, root_ne_zero, K_nonneg, derivBound_mono, singleton_subset_detSet, integrable_cut_smul, abs_nonstationaryCutoff_le, one_le_tau}`; `G.GermRateOfSteps` and all step Props in `StatementG.lean` 108–748 STATEMENT-READ.

**L1** — PROOF-READ: `G7.omConverges`, `G7.{min_le_bracket, integrable_comp_bracket, muBlock_eq, finrank_block, norm_coord_le, norm_long_le}`. STATEMENT-READ: `G7.jacobian`, `P.matrix_entries`, `P.det_orbit`, `P.det_weyl_matrix`, `P.scale_product_measure`.

**L2** — PROOF-READ: `OrbitTailEstimates.{tailBound, tail_haar, tail_smul, maxpow_scale, integrable_maxpow, min_le_maxpow, norm_coordMap_le, norm_orbM_ge, tailStepOfBound, pow_arith, pow_arith', germLargeT, norm_omLong_le, integrable_long, detM_longM}`.

**L3** — PROOF-READ: `G7.{omReduced, pointwise_red, blockIntegrand_eq, affine_fibre, integral_affine_fibre, mp_consMap, cof_single, ae_cof_ne, ae_cof_ne', injective_coordMap, signature_first_coordinate}`, `CuspidalIrreducibleSubrep.{innerXYOfReduced, redIntegrable}`, `P.amplitude_eq`, `P.split_xy_coordinates` (top level), `EtaleIntegralityFacts.{cofXY_eq, remainder_eq_mul_first, top_eq, sum_shift}`. STATEMENT-READ: `P.phase_formula`, `G7.cornerRelation`, `G7.cornerSplit`, `P.split_xy_matrix`, `P.det_matrix_xy`, `P.leading_cofactor`. Note: `P.jacobian_formula`, `P.corner_relation`, `P.corner_split` are outside the cone; the cone uses the `G7.*` versions, which are the ones cited.

**L4** — PROOF-READ: `P.phase_function_critical_points`, `P.hessian_at_critical`, `P.hessian_determinant`, `P.G1.gradSmall6`, `P.gradient_lower_bound`, `P.phase_relative_deriv` (body; uses `a_prod_bound`, STATEMENT-READ), `PhaseFunctionDerivatives.{b_root_sep, b_pow_sub_one, b_near}`, `P.phase_near_critical`, `P.phase_function_deriv` (first half), `WhittakerVanishingImpliesZero.root_sep`, `P.root_set_characterization`, `P.stationary_leading_constant`.

**L5** — PROOF-READ: `P.cofactor_lower_bound_radius`, `P.product_lower_bound`, `P.amplitude_bound_far` (1119–1304), `EtaleIntegralityFacts.{core, card_range_inf_torsion_le_index_pow (body of core), Far.supp, Far.exists_derivBound_nonstationaryCutoff, Far.le_norm_sub_of_nonstationaryCutoff_ne_zero, Far.arith, Crit.cof_lower, rhoXY_ext, gRem_eq, amp_eq_ampE, corner_XY, MXY_eq}`, `EtaleIntegralityFacts.Crit.main` (lines 1392–1480 read; the remainder 1480–1580 is the same pattern, STATEMENT-READ), `PhaseFunctionDerivatives.d_ampCrit_of` (= `P.amplitude_continuous_at_critical`). STATEMENT-READ: `EtaleIntegralityFacts.DB`, `G6.remainder_norm_le_strict_upper`, `G6.rpow_bound`, `WhittakerVanishingImpliesZero.{norm_cof_rest_le, cof_split}`, `P.cutoff_phase_bound`, `P.matrix_cutoff_spec`, `P.critical_cutoff_spec`.

**L6** — PROOF-READ: `WirtingerIntegrationByParts.{nonStatPhase, main_induction, ibp_identity}`, `P.stationary_phase_holomorphic` (top level: translation to `x0 = 0` and `StationaryPhaseModel.F_zero`). STATEMENT-READ: `WirtingerIntegrationByParts.{wirtingerIBP, bk, bk_sum, bk_bound, fk_bound, Bd}`. NOT READ: `StationaryPhaseModel.F_zero` (dom 238; the Lean's own proof of stationary phase through `GaussMulti`, `Takagi`, `UnitaryInvariant`, `GaussOneDamped`).

**L7** — PROOF-READ: `P.nonstationary_estimate_of_parts` (314–499), `DiagonalPointSigmaFinite.{ns_phase_bounds, ns_arith, ns_mu_closedBall, ns_muPi_closedBall, ns_Om, ns_Fs, rpow_decay_arith, ns_vpow, ns_card_UT}`.

**L8** — PROOF-READ: `P.stationary_estimate_of_parts` (500–614). STATEMENT-READ: `P.majorant_y` (body = scaling lemma `PhaseFunctionDerivatives.c_general`, not read), `G.MajorantY`.

**L9** — PROOF-READ: `EtaleIntegralityFacts.Lim.{ampLimit, geom, diff_key, diff_bound, int_bound}`, `EtaleIntegralityFacts.gExt_zero`, `EtaleIntegralityFacts.Lim.ampE_zero`, `P.reduced_phase_critical_points`, `P.limit_integral`, `P.limit_matrix`, `StandardCharacterExists.scalePi`. STATEMENT-READ: `Lim.{f_bound, g_bound, f_eq, cont_g, arith}`.

## Routes that differ from the Lean (equivalent)

1. **L6(b) stationary phase**: cited as Hörmander, *The Analysis of Linear Partial Differential Operators I*, Theorem 7.7.5 (k = d+1, real phase `Re(λ0 g)` on R^{2d}), with the hypotheses verified in the text (real Hessian signature (d,d) and determinant via Takagi; uniformity of the constant via Cauchy estimates and the bound on |x−x0|/|f'(x)|; Banach-valued amplitudes via Hahn–Banach; the terms j' = 1..d absorbed for |t| ≤ 1; trivial bound for |t| ≥ 1). The Lean proves it from scratch (`F_zero`). Kind (b), classical citation; not a ledger entry. There is no Appendix A entry for stationary phase; editors may wish to add one (Hörmander 7.7.1 and 7.7.5).
2. **L6(a) non-stationary phase**: follows the Lean (q-fold Wirtinger integration by parts with `b_l = conj(∂_l g)/Σ|∂g|²`), with the remark that this is the method of Hörmander Theorem 7.7.1.
3. **L9 Step 2**: the derivative `p'_0 = sd^+(N(y))/z` is derived from `det H_τ = D'` (L3(a), `det_matrix_xy`) by Jacobi's formula; the Lean differentiates the explicit quotient for the solved entry (`reduced_phase_critical_points`, `gExt_zero`). INFERRED route, rigorous; the Lean result is cited by pointer as well.
4. Convention: the paper sets the amplitude to 0 on `{Π x_l = 0}` (Lean uses junk values there); the set is null and, for |t| ≤ t0, Lean's amplitude vanishes there anyway (L5(a)), as noted in L3.

## Results used that are not in the unit's deps

The unit has no deps. Used (all classical, quoted by name in the text): Fubini's theorem; integrability of `(1+|q|)^{-A}` on R^N for A > N; Hörmander Theorem 7.7.5 (stationary phase) and the method of Theorem 7.7.1; Takagi's factorisation; Cauchy's estimates; Jacobi's formula for the derivative of a determinant; Hahn–Banach; the mean value inequality. No numbered result of the paper is used.

## Notation (proposed to the editors; local to this subsection)

Sans-serif for all Lean parameters that clash with the fixed italic letters of C.1: `𝗆, 𝗍, 𝖼, 𝖣, 𝖣', 𝗄, 𝖪, 𝖠, 𝖥, 𝖵, 𝗑, 𝖺, 𝖻, 𝗐_s, 𝖴, 𝖭, 𝖲_s, 𝖷, 𝖡, 𝗌', 𝗌_0, 𝗉_𝗍, 𝗋_𝗍, 𝖳, 𝗃, 𝗊, 𝖽, 𝖢_*`; also `𝐞_β` (character; ψ is taken), `𝖫_β` (measure; μ is taken), `sd^±`, `𝓘^long_β`, `𝓘^blk_β`, `Main_β`, `Rem_β`, `𝒵(𝖣)`, `(DB)_𝗄(𝒟;𝖪,𝖠)`, `Ξ_τ`, `Ξ^crit`, `Ξ^far`, `κ_𝗍`, `ϰ_𝗍`, `φ_{𝖣'}`, `𝔞_𝗍`, `H_𝗍`, `T(𝗑,y)`, `ϱ` (critical radius), `α` (cut-off exponent; Lean's ε), `ι,ι'` (matrix indices), `l` (vector indices), `e` (summation index), `i'`, `j'` (local indices in two proofs). No macro was defined.

## DELEGATED TO THE FORMALIZATION (pointers of kind (c); 65 occurrences, 64 distinct declarations; `majorant_y` occurs twice)

All names below are `Formalism.FourierDecayAlt.P.<name>`; each was checked to exist with `rhq.py sig`.

| declaration | evidence | why routine |
|---|---|---|
| scale_product_measure | STATEMENT-READ | Jacobian of a scalar dilation of C^I |
| det_weyl_matrix | STATEMENT-READ | determinant of antidiagonal permutation |
| det_orbit | STATEMENT-READ | determinant of a product of unipotent and monomial matrices |
| root_set_characterization | PROOF-READ | (m+2)-th roots of a non-zero number |
| DiagonalPointSigmaFinite.K_nonneg | PROOF-READ | evaluate the bound at one matrix |
| matrix_cutoff_spec | STATEMENT-READ | properties of a product of smooth cut-offs |
| cutoff_phase_bound | STATEMENT-READ | Leibniz rule with cut-off derivatives ≤ Cτ^{-j} ≤ C |
| exists_small_delta | PROOF-READ | compactness, |z|^{m+2} = |D| |
| critical_cutoff_spec | STATEMENT-READ | cut-off properties and root separation |
| EtaleIntegralityFacts.Far.le_norm_sub_of_nonstationaryCutoff_ne_zero | PROOF-READ | disjoint supports of the critical cut-offs |
| matrix_entries | STATEMENT-READ | block matrix multiplication |
| G7.norm_coord_le | PROOF-READ | coordinates occur among matrix entries |
| G7.jacobian | STATEMENT-READ | Jacobian of an explicit linear bijection |
| G7.norm_long_le | PROOF-READ | coordinates occur among matrix entries |
| OrbitTailEstimates.tail_haar | PROOF-READ | scaling of ∫max(T,|q|)^{-A} |
| OrbitTailEstimates.norm_orbM_ge | PROOF-READ | the (0,m) entry equals t |
| OrbitTailEstimates.norm_omLong_le | PROOF-READ | dominated bound of the long integral |
| phase_formula | STATEMENT-READ | sum of superdiagonal entries |
| G7.cornerRelation | STATEMENT-READ | Neumann series for a unipotent inverse (derivation written) |
| G7.cornerSplit | STATEMENT-READ | splitting a sum by the first coordinate |
| G7.ae_cof_ne' | PROOF-READ | a non-zero linear form vanishes on a null set |
| G7.omReduced | PROOF-READ | Fubini plus the two substitutions written in the text |
| reduced_integrand_integrable | PROOF-READ | same substitutions for the norm |
| split_xy_coordinates | PROOF-READ (top) | coordinate permutation preserves product measure |
| split_xy_matrix | STATEMENT-READ | comparison of entries |
| amplitude_eq | PROOF-READ | additivity of the character |
| det_matrix_xy | STATEMENT-READ | determinant identity from the block form |
| leading_cofactor | STATEMENT-READ | powers of a strictly upper triangular matrix |
| EtaleIntegralityFacts.cofXY_eq | PROOF-READ | split off the e = m term |
| EtaleIntegralityFacts.remainder_eq_mul_first | PROOF-READ | the e = m term vanishes |
| phase_function_critical_points | PROOF-READ | solving ∇φ = 0 |
| hessian_at_critical | PROOF-READ | second derivatives of φ |
| hessian_determinant | PROOF-READ | det(1+J) by rank-one update |
| phase_near_critical | PROOF-READ | assembly of the argument written in L4(d) |
| phase_relative_deriv | PROOF-READ | derivatives of Π x^{-1} (argument written) |
| EtaleIntegralityFacts.Far.supp | PROOF-READ | non-vanishing forces κ ≠ 0 and the cut-off ≠ 0 |
| G6.remainder_norm_le_strict_upper | STATEMENT-READ | counting terms of a polynomial |
| cofactor_lower_bound_radius | PROOF-READ | argument written in L5(a) |
| product_lower_bound | PROOF-READ | argument written in L5(a) |
| EtaleIntegralityFacts.rhoXY_ext | PROOF-READ | field identity |
| EtaleIntegralityFacts.core | PROOF-READ | Leibniz/chain/quotient-rule jet calculus, exponents (11,16) |
| EtaleIntegralityFacts.Far.exists_derivBound_nonstationaryCutoff | PROOF-READ | finite sum of cut-offs |
| amplitude_bound_far | PROOF-READ | assembly: localisation + core (written) |
| EtaleIntegralityFacts.Crit.cof_lower | PROOF-READ | κ = (−1)^m Πx + tκ¹ with small tκ¹ (written) |
| EtaleIntegralityFacts.Crit.main | PROOF-READ (partly) | assembly: localisation + core (written) |
| amplitude_continuous_at_critical | PROOF-READ | continuity check (argument written) |
| WirtingerIntegrationByParts.wirtingerIBP | STATEMENT-READ | integration by parts for compact support |
| WirtingerIntegrationByParts.ibp_identity | PROOF-READ | Σ b_l ∂_l g = 1 and IBP |
| WirtingerIntegrationByParts.bk_bound | STATEMENT-READ | quotient and chain rule bounds for b_l |
| WirtingerIntegrationByParts.fk_bound | STATEMENT-READ | Leibniz rule |
| DiagonalPointSigmaFinite.inner_osc | PROOF-READ | integrability via L1, L3 and (N7) |
| DiagonalPointSigmaFinite.ns_phase_bounds | PROOF-READ | inequality chain written in L7 |
| DiagonalPointSigmaFinite.ns_arith | PROOF-READ | arithmetic of exponents (written) |
| majorant_y (×2) | STATEMENT-READ | polynomial majorant integrable above the dimension; scaling for the tail |
| limit_integral | PROOF-READ | substitution y = zv |
| EtaleIntegralityFacts.Lim.geom | PROOF-READ | explicit bounds at x = z̄ (sketched in the text) |
| reduced_phase_critical_points | PROOF-READ | derivative of an explicit quotient at t = 0 |
| EtaleIntegralityFacts.gExt_zero | PROOF-READ | uniqueness of the derivative |
| EtaleIntegralityFacts.Lim.ampE_zero | PROOF-READ | evaluation at t = 0 |
| EtaleIntegralityFacts.Lim.f_eq | STATEMENT-READ | cut-off equals 1 on the region |
| EtaleIntegralityFacts.Lim.diff_bound | PROOF-READ | mean value inequality + core |
| EtaleIntegralityFacts.Lim.f_bound | STATEMENT-READ | |κ|^{-2} ≤ (2/c)^2 and the decay bound |
| EtaleIntegralityFacts.Lim.g_bound | STATEMENT-READ | same at t = 0 |
| DiagonalPointSigmaFinite.gr_term | PROOF-READ | triangle inequality and exponent bookkeeping |

## Ledger entries

None. Every real argument of the Lean proof is written out (L1–L5, L6(a), L7–L9, Theorem) or replaced by a precise classical citation (L6(b), Hörmander 7.7.5). The only Lean proof not read is `StationaryPhaseModel.F_zero` (the formalization's own proof of the cited classical theorem).

## Page count

Harness: **17 pages** (planned 15; limit 24).

## REVIEW RESPONSES (referee of chunk P8_S4_e, 2026-11-23; report: `E:/Riemann Hypothesis/paper/tex/reviews/P8_S4_e.review.md`)

Re-checked against the Lean for every changed statement or proof: `G.DerivBound` / `ContDiffAt` (F1), `G.AmpCritContinuous` (F2), `G.StationaryPhase` and `G.NonStatPhase` with `WirtingerIntegrationByParts.main_induction` (F3, F4 in L6), `G.CutMSpec` (F8), `G.DetMatch` (F7), `G.DetMXY` via `CuspidalIrreducibleSubrep.detMXY` (F10), `rho1`/`MXY`/`amp` (F5), `EtaleIntegralityFacts.gExt`, `Lim.geom`, `reduced_phase_critical_points` (F6). Constants unchanged (C1 = 946, C2 = 5; 218, 3, 108, 172, 174, 109 re-derived from the Lean bodies).

- F1 (minor, (N6)): fixed; "for k = 0 the condition asks continuity of F on a neighbourhood of each such Z" (ContDiffAt R 0 = continuity on a neighbourhood).
- F2 (minor, L5(d)): fixed; hypothesis now "F continuous on a neighbourhood of every Z with det Z in det(w_{m+1})K (the condition (DB)_0 without its bound)", as in `G.AmpCritContinuous`; proof unchanged.
- F3 (minor, W4, L6): fixed; L6 now `\Origin{R}`, with a first sentence in the proof: (a) follows the formalization, (b) is a reduction to Hormander ALPDO I, Thm 7.7.5. EDITORS: list L6(b) in Appendix B.2; consider an Appendix A entry for Hormander 7.7.1/7.7.5.
- F4 (minor, W6): fixed; renamed: radius r' -> s ((N2), L4(e)); d_K -> delta_K throughout; dummy q -> w (L1, L2); r_* -> s_* (L2(c)); "small d" -> eta' (L4(d)); b_y -> frak a^far_y (L5(b), L7); in L6: x -> sans-serif x, x_0 -> x^circ, a -> sans-serif u, b_l -> frak b_l, f -> h (test function) and g_R (real phase), k -> "integer parameter d+1" (C^{3d+4}), n -> q', j' -> i', W -> U_0, Omega -> script U; L7: Omega -> script U, r -> s_1, n_y -> N_y, a -> u; L8: x_0 -> x^circ, a -> u; theorem proof: psi_z -> vartheta_z. New local symbols for the editors' notation list: s, s_*, s_1, delta_K, eta', frak a^far_y, frak b_l, sans-serif u, x^circ, g_R, U_0, script U, q', i', N_y, vartheta_z.
- F5 (minor, L3): fixed; p_t and H_t defined on {kappa_t != 0}, r_t and the amplitude on the part where moreover prod x_l != 0 (phi_{D'} wherever prod x_l != 0).
- F6 (minor, L9 Step 2): fixed; regularity stated where kappa_tau(zbar,y) != 0 (at and near tau = 0, and on |tau| <= |t| when ||y|| <= 2T); "det H_tau = D' for tau near 0".
- F7 (nit, (N3)): fixed; w_s^2 = 1 justified in words (matrix of the involution iota -> s-1-iota); pointer kept for the determinant.
- F8 (nit, (N7)): fixed; 0 <= Xi_tau <= 1 added (part of `CutMSpec`).
- F9 (nit, layout): fixed; `\allowbreak{}` after every "." and "\_" inside the 65 `\LeanRef` arguments (as in the Part XI sections); the IBP identity of L6(a) displayed; the bound in L5(b) split (with c_Q, c_W >= 1 stated). Overfull boxes > 10pt: 47 (max 424pt) -> 21 (max 54pt), the rest being unbreakable CamelCase segments and inline formulas.
- F10 (nit, L3(a) proof): fixed; the determinant identity extends to t = 0 by continuity in t (p_tau rational, regular near 0 when kappa_0 != 0).
- F11 (nit, L2(a)): fixed; "whenever p = (a,v,b) satisfies ||M(p)|| < tau".
- F12 (nit, L3): fixed; "Let beta, t, D in C".

Final build (harness `build_section.py --name P8_S4_e`): OK, 17 pages, 0 undefined control sequences, 0 undefined references, 0 multiply defined labels. Nothing left unrepaired.
