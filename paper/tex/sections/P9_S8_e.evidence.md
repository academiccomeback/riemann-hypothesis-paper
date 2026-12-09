# P9_S8_e evidence (chunk P9_S8_e: Part IX, Section 8, units P9.S8.R08, R09, R11)

Output: `E:/Riemann Hypothesis/paper/tex/sections/P9_S8_e.tex` (body only; chunk 5 of 8 of Section 8 "Deep covers", no `\section` header).

Build:
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S8_e.tex" --name P9_S8_e`
-> `OK  P9_S8_e  pages=16` (planned ~20.4 pages; ceiling ~33 pages); undefined control sequences: `0`; multiply defined labels: `0`; overfull boxes > 10pt: `25` (max `61pt`, arising from camelCase Lean identifiers inside `\LeanRef{...}`).
All `34` undefined references (12 unique labels) point to external units outside this chunk: `res:A.4.1`, `res:A.9.1`, `res:A.9.3`, `res:A.9.6`, `res:A.9.7`, `res:A.9.8`, `res:A.9.10`, `res:A.9.12` (Part XV Section 9 `P15_S9.tex`), `res:P3.S4.R05`, `res:P3.S4.R09`, `res:P3.S4.R21` (Part III Section 4), and `res:P6.S4.R02a` (Part VI Section 4). Zero undefined internal references. All `158` unique `\Lean` and `\LeanRef` identifiers resolve cleanly against `analysis/index/decls.sqlite` (`Missing: []`).

Evidence key:
- `PROOF-READ`: Lean declaration signature AND full proof body (or full structure/definition body) read directly in this session.
- `STATEMENT-READ`: Lean signature (and unfolded structure/predicate definitions) read directly; full underlying proof body not read end-to-end (including `GlobalTheory.T.*Statement.lean` wrappers whose underlying target proof body was not read in full).

---

## Added helper results (`Split REQUIRED` on `P9.S8.R08` and `P9.S8.R11`)
- `res:P9.S8.R08.L1` (Lemma: Denominator clearing on charts and key-rule valuations; Origin F) — reconstructs `GlobalTheory.FlatDenom.Cover.chart_bound` (and `exists_denom`), `GlobalTheory.KeyValAny.key_unit_any` / `key_valuation_nonneg`, `GlobalTheory.FlatDenom.unit_pow_clears_denominator_flat_model`, `GlobalTheory.KeyInvInt.exists_inverse_integral_invariant`, and `GlobalTheory.WtMatchBar.exists_pow_mul_mem_cuspForms_of_weight_match`.
- `res:P9.S8.R08.L2` (Lemma: Regularity of dominant and shifted cusp lattices; Origin F) — reconstructs `GlobalTheory.CovTop.GoodDom.weight_lattice_fg_on_domain`, `weight_lattice_span_on_domain`, `covering_regular_at_domain`, `CovTop.ShiftFG.weight_lattice_pow_fg`, `GenShift.span_weight_lattice_of_weights`, and `CovTop.ShiftGood.covering_goodAt_shift`.
- `res:P9.S8.R08.L3` (Lemma: Logarithmic Kodaira--Spencer, Čech gluing, and open-locus base-point freeness; Origin F) — placed before `res:P9.S8.R08` because `deepGood_alt_alt` (`R08`) depends genuinely on `hodge_bundle_base_point_free_on_open` -> `log_canonical_criterion_boundary` -> `cechDeformation_gluing_of_logKodairaSpencer` / `cech_kodaira_spencer_class_constant` / `etale_bigCellCoordinates_flagSpace` / `kodaira_spencer_iso_flag_tangent_psi_set` (see Disagreements below).
- `res:P9.S8.R08.L4` (Lemma: Existence of good covers and bounded-norm generators at minimal level; Origin F) — reconstructs `GlobalTheory.CovTop.SizedCover.exists_good_sized`, `CovGmin.minimal_level_cover_is_good`, `CovTop.good_comp_nonempty`, and `CovSum.sum_deg_div_le_mu`.
- `res:P9.S8.R11.L1` (Lemma: Birationality of cusp maps for large consecutive gaps; Origin F) — reconstructs `GlobalTheory.CentreCusp.exists_cusp_with_generic_value_ne_zero`, `SepCusp.cuspRatioField_eq_top_of_toroidalCompactification`, `SepCusp.cusp_values_separate_general_points`, and `DegVal.birOn_of_weight_gaps_large`.
- `res:P9.S8.R11.L2` (Lemma: Triviality of determinant lines and valuation multiplicity along a consecutive run; Origin F) — reconstructs `GlobalTheory.DetLine.detLineTrivial_of_toroidal`, `DetLine.exists_of_snc`, `ValMultRun.valuation_multiplicity_of_consecutive_run_alt`, `ThetaSteep.exists_section_of_theta_datum`, and `HSApp.exists_subspace_vanishing_order_le_phi_alt` / `ValMultRun.valMult_of_section`.

---

## Per-unit evidence and statement pass

### P9.S8.R08 (Proposition: Deep covers exist and are good at the needed weights; Origin F, Mode prove, Ready C, Split REQUIRED)
- `PROOF-READ`:
  - `GlobalTheory.CovTop.DeepExistence`, `DeepGoodness`, `DeepGoodAt`, `SumAt` (definitions)
  - `GlobalTheory.CovTop.DeepExist.exists_deep_covering_level_alt`, `GlobalTheory.T.covering_deepEx_of_prints`
  - `GlobalTheory.CovTop.DeepGoodAll.deepGood_alt_alt`, `GlobalTheory.T.deepGood_of_toroidal_and_semiabelian`
  - `GlobalTheory.T.rank_pos_negative_weight_bundle_on_covers`, `GlobalTheory.CovTop.LowPos.lowered_rank_pos_alt_alt`, `GlobalTheory.CovTop.LowNonzero.exists_cusp_value_ne_zero_low_level`, `GlobalTheory.CovTop.LowPos.exists_twist_ne_zero_of_lowered`
  - `GlobalTheory.CovTop.sumC_of_deepGood_alt`, `GlobalTheory.T.sum_c_of_deep_good`, `GlobalTheory.CovSum.sum_deg_div_le_mu`
  - `GlobalTheory.CovTop.GoodDom.weight_lattice_fg_on_domain`, `weight_lattice_span_on_domain`, `covering_regular_at_domain`
  - `GlobalTheory.CovTop.ShiftFG.weight_lattice_pow_fg`, `GlobalTheory.GenShift.span_weight_lattice_of_weights`, `GlobalTheory.CovTop.ShiftGood.covering_goodAt_shift`
  - `GlobalTheory.CovTop.SizedCover.exists_good_sized`, `GlobalTheory.CovGmin.minimal_level_cover_is_good`, `GlobalTheory.CovTop.good_comp_nonempty`
  - `GlobalTheory.KeyValAny.key_unit_any`, `key_valuation_nonneg`, `GlobalTheory.FlatAnyLevel.exists_flat_unit_bounded_any_level`, `GlobalTheory.FlatDenom.unit_pow_clears_denominator_flat_model`, `GlobalTheory.KeyInvInt.exists_inverse_integral_invariant`, `GlobalTheory.WtMatchBar.exists_pow_mul_mem_cuspForms_of_weight_match`
  - `GlobalTheory.FlagTan.kodaira_spencer_iso_flag_tangent_psi_set`, `GlobalTheory.T.etale_bigCellCoordinates_flagSpace`, `GlobalTheory.T.cechDeformation_gluing_of_logKodairaSpencer`, `GlobalTheory.T.cech_kodaira_spencer_class_constant`, `GlobalTheory.T.log_canonical_criterion_boundary`, `GlobalTheory.T.hodge_bundle_base_point_free_on_open`
- `STATEMENT-READ`:
  - `GlobalTheory.FlatDenom.Cover.chart_bound` (first 100+ lines read), `GlobalTheory.FlatDenom.Cover.exists_denom` (first 100+ lines read), `GlobalTheory.CovGmin.span_thFam` (signature + first 20 lines read), `GlobalTheory.GeomIrr.compNe_and_exists_fnAlgClosed`, `GlobalTheory.LogPole.exists_kodaira_spencer_comparison_log_pole`, and `GlobalTheory.T.*` wrappers whose underlying targets are listed in `DELEGATED TO THE FORMALIZATION`.
- Route: Parts (a) (`DeepExistence`) via `R08.L4`~(a) (`exists_good_sized` + host/core bounds); (b)(i) (`DeepGoodness`, four weights `\kappa_j, \kappa_j \pm c_0\eta, u_M`) via `R08.L2`~(a)--(b) built on `R08.L1` (denominator clearing, key-rule valuations, flat units, power-matching); (b)(ii) (`\rk \Lambda_{\kappa_j - c_0\eta}(Y) > 0`) via `R08.L3`~(d) producing a nonzero cusp form of weight `u_M` on a component `Z`, followed by twisting by an inverse flat/key-root section down to `\kappa_j - c_0\eta`; (b)(iii) and (c) (`SumAt`) via `R08.L4`~(c).
- Disagreements (sketch vs Lean) & dependency note:
  1. **Cross-unit Lean dependency / bundling (`R08` vs `R09` and `R11`, rule W8)**: By `rhq.py path`, `deepGood_alt_alt` (`R08`) calls `rank_pos_negative_weight_bundle_on_covers` -> `exists_cusp_value_ne_zero_low_level` -> `GlobalTheory.T.hodge_bundle_base_point_free_on_open` -> `log_canonical_criterion_boundary` -> `cechDeformation_gluing_of_logKodairaSpencer`, `cech_kodaira_spencer_class_constant`, `etale_bigCellCoordinates_flagSpace`, and `kodaira_spencer_iso_flag_tangent_psi_set`. In `results_part9.jsonl`, those Kodaira--Spencer / log-canonical declarations were placed in the tracing queue of `P9.S8.R11` (after `R08`). Moreover, `exists_cusp_value_ne_zero_low_level` calls `covering_topology_refinement` to unwrap `PublishedHodgeBundleTheorems` (`R09`) into `Hypotheses''`, even though `rhq.py path` confirmed NO dependency path from `hodge_bundle_base_point_free_on_open` or `log_canonical_criterion_boundary` to `MumfordProportionality` (`p16`). To keep the paper acyclic without forward references, we isolated the Kodaira--Spencer / Čech / log-canonical / open-locus base-point-freeness chain in `res:P9.S8.R08.L3` (before `R08`) using only its actual classical hypotheses (`A.9.1`, `A.9.3`, `A.9.6`, `A.9.7`, `A.9.8`, `A.9.12`).
  2. **Bundled `P11`/`P13` vs individual Lean conclusions**: In `DeepGoodness`, `Y.GoodAt` at `\kappa_j, \kappa_j \pm c_0\eta, u_M` also packs component goodness and lattice bounds across the four weights; `R08` states every mathematical component (`GoodAt` unfolded, positive rank at `\kappa_j - c_0\eta`, component finiteness/nonemptiness and component goodness at `u_M`, plus `SumAt`).
- Extra deps used beyond `results_part9.jsonl`: `P3.S4.R05`, `P3.S4.R09`, `P3.S4.R21` (standing family/host/size conditions); `P6.S4.R02a` (normal projective model); `A.4.1`, `A.9.1`, `A.9.3`, `A.9.6`, `A.9.7`, `A.9.8`, `A.9.12` (classical inputs). Note `P9.S8.R08.L3` is placed prior to `R08` to eliminate the forward dependence on `R11`.
- STATEMENT PASS (Ready C):
  - `DeepExistence`: `∃ Y : Deep T j, Y.Good e (391 * z_base^2)` -> good deep cover `Y` at signature `(p_j,q_j)=(k+j-1,m-j)`, level `15^e` (`e = \floor{3\Lx/\log 3}`), `\operatorname{fieldSz}(F_Y) \le 391 z_{\mathrm{base}}^2`.
  - `DeepGoodAt` / `GoodAt G`: unfolded `GoodW Y.U (xiR D) (fun _ => D.sp.W j) Y.dict G` = `HasGram (Y.nrm G) ∧ (latW Y.U G).FG ∧ Submodule.span F_Y (latW Y.U G) = V G` (Petersson norms admit a Gram frame, integral cusp lattice finitely generated over `\cO_{F_Y}` and spanning `S_G(Y)` over `F_Y`).
  - `DeepGoodness` / `GoodOn Z u_M`: finite non-empty `\operatorname{Comp}(Y)`, component goodness at `u_M`, and `\rk_{\cO_{F_Y}} \Lambda_{\kappa_j - c_0\eta}(Y) > 0`.
  - `SumAt`: `2 * (\sum_Z \widehat{\deg}_Z(u_M) / \sum_Z \rk_Z(u_M)) \le \mu_{\mathrm{sq}}(\Lambda_{u_M}(Y))` (where `slopeW_sq = 2 * slope` with quotient `0` when `\sum_Z \rk_Z(u_M) = 0`).
  Zero Lean identifiers in the printed statements. PASS.

---

### P9.S8.R09 (Theorem: Proportionality on toroidal compactifications in Chern-root form; Origin R, Mode reduce, Ready B)
- `PROOF-READ`:
  - `GlobalTheory.T.hodgeMetric_lieGram_isGood_mumford`, `GlobalTheory.LieBaseGood.lieGram_isGood`
  - `GlobalTheory.T.hodgeMetric_chernIntegral_eq_covolume_mul_flagDegree`, `GlobalTheory.LieBase.hasChernIntegral_covol_flagDeg`
  - `GlobalTheory.LieBase.exists_goodBase`, `GlobalTheory.LieBase.exists_base_of_flagCpt`, `GlobalTheory.LieBase.isMetricOn_lieGram`
  - `GlobalTheory.Proportionality.mumfordProportionality_of_goodChernWeil`, `GlobalTheory.T.toroidalFlagProportionality_of_goodChernWeil`
  - `GlobalTheory.T.proportionality_principle_compactification`, `GlobalTheory.T.compactification_top_chern_eq_volume`
  - `GlobalTheory.CompProport.invariant_volume_eq_covolume`, `GlobalTheory.CompProport.proportionality_of_local_charts`
  - `GlobalTheory.CompEqVol.equal_volume_of_compactification`
  - `GlobalTheory.CovTop.PublishedHodgeBundleTheorems.toClassicalTheorems`, `GlobalTheory.Published.GoodChernWeil`
- `STATEMENT-READ`: `GlobalTheory.T.complexUniformisation_components_covolume_eq`.
- Route: Mode reduce to `res:A.9.10` (`GoodChernWeil`: Mumford goodness + Chern-Weil integral = top intersection on complete flag varieties). Parts (a)--(b) construct the holomorphic period chart factorization (`Q_\tau \mathrm{hodgeGram}^{-1} Q_\tau^*`), transfer Mumford goodness across the frame change, identify the point-class Chern integral as `\covol(U.X_\iota)`, and use the compact dual flag relation ideal to scale pointwise to `\operatorname{flagDeg}(\lambda)\cdot \covol(U.X_\iota)`; part (c) applies `GoodChernWeil` uniqueness of the Chern integral; part (d) combines nef Riemann--Roch (`A.9.6`) and semi-abelian `\Lie` semi-negativity (`A.9.12`) with equal component covolumes at good level primes.
- Disagreements: None (`Hypotheses''` is assembled by `PublishedHodgeBundleTheorems.toClassicalTheorems`, and all printed items match the Lean statements).
- Extra deps used beyond `results_part9.jsonl`: `A.9.6`, `A.9.7`, `A.9.8`, `A.9.10`, `A.9.12` (classical inputs from `P15_S9.tex`).
- STATEMENT PASS (Ready B): Checked `(a)`–`(d)` against `lieGram_isGood`, `hasChernIntegral_covol_flagDeg`, `toroidalFlagProportionality_of_goodChernWeil`, `invariant_volume_eq_covolume`, `equal_volume_of_compactification`. PASS.

---

### P9.S8.R11 (Proposition: Degrees of the images of components; Origin F, Mode prove, Ready C, Split REQUIRED)
- `PROOF-READ`:
  - `GlobalTheory.CovTop.DegAt`, `GlobalTheory.CovTop.DegProof.covering_degree_eq_alt`, `GlobalTheory.T.coverDegree_of_grothendieck_deformation`
  - `GlobalTheory.T.componentImageDegree_between_of_proportionality`, `GlobalTheory.DegVal.compDeg_between`, `GlobalTheory.DegTop.compDeg_le`, `GlobalTheory.DegVal.growthOn_le_compDeg`, `GlobalTheory.CompHt.rhoOf_lt_one`
  - `GlobalTheory.CentreCusp.exists_cusp_with_generic_value_ne_zero`, `GlobalTheory.SepCusp.cuspRatioField_eq_top_of_toroidalCompactification`, `GlobalTheory.SepCusp.cusp_values_separate_general_points`, `GlobalTheory.DegVal.birOn_of_weight_gaps_large`
  - `GlobalTheory.DetLine.detLineTrivial_of_toroidal`, `GlobalTheory.DetLine.exists_of_snc`
  - `GlobalTheory.T.valuation_multiplicity_run_estimate_alt`, `GlobalTheory.ValMultRun.valuation_multiplicity_of_consecutive_run_alt`, `GlobalTheory.ValMultRun.valMult_of_section`
  - `GlobalTheory.T.exists_nonzero_section_weight_bound_alt_alt`, `GlobalTheory.ThetaSteep.exists_section_of_theta_datum`, `GlobalTheory.ThetaSteep.exists_theta_section_alt_alt`
  - `GlobalTheory.T.exists_section_order_bound_hilbertSamuel_alt`, `GlobalTheory.HSApp.exists_subspace_vanishing_order_le_phi_alt`, `GlobalTheory.T.exists_phi_pos_of_centred_off_U0`
- `STATEMENT-READ`: `GlobalTheory.T.cuspFormsRatioOnComponent_of_birational`, `GlobalTheory.T.isIntegralInConeDegree_of_valuativeBound`, `GlobalTheory.T.cuspFormGrowthOnComponent_nsmul`, `GlobalTheory.T.weight_parameter_strict_antitone_alt`.
- Route: Part (a) (`compDeg_between`) proves `\deg_Z(u) \le \operatorname{topDeg}_{Z'}(u') / (1 - \rho_B(u))` via Chow-form cone growth vs `S_{Nu}(Z)` dimension growth (`compDeg_le`), and `\operatorname{topDeg}_{Z'}(u') \le \deg_Z(u)` via `ValMult` + Chow-form integrality (`growthOn_le_compDeg`). Part (b) (`covering_degree_eq_alt`) applies `weight_parameter_strict_antitone_alt` and `wtBig_run_alt` to trigger `R11.L1` (birationality of `S_{u_1}(Z)` from large consecutive gaps), `R11.L2`~(b) (`ValMult` from `u_1'` to `u_1` with multiplier `\mathsf a = 8` and `\theta_{\mathrm{mult}} = \theta^3`), and `R09`~(d) (proportionality and equal volumes).
- Disagreements (sketch vs Lean):
  1. **`ValMult` constants in `R11.L2`~(b)**: Reading `GlobalTheory.ValMultRun.valMult_of_section` (`ValuationMultiplicityWeight.lean:315-395`) shows that `ValMult` is proved with multiplier `\mathsf a = 8` and section `\theta_{\mathrm{mult}} = \theta^3` (using `3 \cdot (8r\eta) + 8u_1' = 8u_1`, matching the discrete order bound `3 m_\theta \ge 24\varphi/625 > 8\varphi/2500 \ge 8 m_w`), rather than `\mathsf a = 1`. Both `R11.L2`~(b) and `R11`~(a),(b) record the exact multiplier `\mathsf a = 8`.
  2. **Dependence on `R08.L3`**: Both `R11.L1` and `R11.L2`~(b) use `R08.L3`~(c),(d) (Kodaira--Spencer, Čech gluing, log-canonical criterion, open-locus base-point freeness), cleanly available earlier in the file without duplication.
- Extra deps used beyond `results_part9.jsonl`: `A.9.1`, `A.9.3`, `A.9.6`, `A.9.7`, `A.9.8`, `A.9.10`, `A.9.12` (classical inputs).
- STATEMENT PASS (Ready C):
  - `DegAt` / `compDeg U Z (wtOf Dw u₁ 0)`: unfolded `CompHt.topDeg` (`v_0(Z')\operatorname{Vdm}(u_1')`), `CompHt.rhoOf` (`\rho_B(u_1) = 1 - \operatorname{Vdm}(u_1')/\operatorname{Vdm}(u_1)`), `BirOn` (generic non-vanishing + ratio field generates `\Omega(Z)`), and `ValMult` (`∃ \mathsf a \ge 1, \theta`, `\operatorname{genVal}_Z(\theta) \ne 0`, `\theta^\ell \mathsf f \in S_{\mathsf a\ell u}(Z)` and `ValBound` `\nu(\operatorname{genVal}_Z(\theta^\ell \mathsf f)) \le \nu(\operatorname{genVal}_Z(w))^{\mathsf a\ell}`). Zero Lean identifiers in the printed statements. PASS.

---

## DELEGATED TO THE FORMALIZATION

Every `\LeanRef{...}` pointer in `P9_S8_e.tex` (113 unique declarations) is listed below with its read status and the routine verification it records:

| Lean declaration | Evidence | Why routine / delegated |
|---|---|---|
| `GlobalTheory.AntisymmChern.antisymm_eq_chernRoots_mul_rootDiscr` | PROOF-READ | Polynomial Weyl-antisymmetrisation divisibility by `\Delta_{\mathrm{root}}` via elementary root swaps and symmetric polynomial theorem |
| `GlobalTheory.CechKS.isKSValue_of_isCechKS` | PROOF-READ | Direct linear-algebraic pairing computation expressing `k - \sum \theta_{ab}\psi(f,h_b)h_a \in \operatorname{Fil} A` from `c_1 = \sum \mathrm{cup}(c_k,\omega_k)` |
| `GlobalTheory.CentreCusp.exists_cusp_with_generic_value_ne_zero` | PROOF-READ | Wrapper passing open-locus non-vanishing at a generic/open point |
| `GlobalTheory.CompEqVol.equal_volume_of_compactification` | PROOF-READ | Rewrites `v_0(Z)` in terms of `covol(U.X_\iota)` and substitutes `complexUniformisation_components_covolume_eq` |
| `GlobalTheory.CompHt.rhoOf_lt_one` | PROOF-READ | Elementary inequality `1 - a/b < 1` from `a > 0, b > 0` (`vdm_pos`) |
| `GlobalTheory.CompProport.invariant_volume_eq_covolume` | PROOF-READ | Unpacks `growth_eq_covolume` and cancels nonzero `Vdm(std)` factor to express `v_0` as `covol * d_Fl! / Vdm(std)` |
| `GlobalTheory.CompProport.proportionality_of_local_charts` | PROOF-READ | Positivity of `v_0(Z) = covol * d_Fl! / Vdm(std)` from `covol_pos` and `vdm_pos` |
| `GlobalTheory.CovGmin.span_thFam` | STATEMENT-READ | Theta-series finite spanning verification at unimodular lattices with polynomial norm bound |
| `GlobalTheory.CovSum.sum_deg_div_le_mu` | PROOF-READ | Divides `2 deg <= rk * mu_sq` by rank (or handles `rk = 0` via `slope_sq_nonneg_of_rk_zero`) |
| `GlobalTheory.CovTop.DeepExist.exists_deep_covering_level_alt` | PROOF-READ | Algebraic assembly combining `exists_good_cover_over_sized_field`, `hostN_alt`, and `core_size_le` |
| `GlobalTheory.CovTop.LowNonzero.exists_cusp_value_ne_zero_low_level` | PROOF-READ | Evaluates an open-locus non-vanishing cusp section at a dense open point on connected component `Y_0(Z)` |
| `GlobalTheory.CovTop.LowPos.exists_twist_ne_zero_of_lowered` | PROOF-READ | Combines flat section with key-root twisting section to multiply a cusp form of weight `u` to shifted weight `u + parWt w_0` |
| `GlobalTheory.CovTop.LowPos.lowered_rank_pos_alt_alt` | PROOF-READ | Combines `weight_conditions_at_index'`, `abs_flat_c1_...`, and `exists_ne_zero_cuspOn_of_covers` over sufficiently large `x` |
| `GlobalTheory.CovTop.RecTied.core_size_le` | PROOF-READ | Combines `h.core_size p` with the scale arithmetic bound `two_PO_le` |
| `GlobalTheory.CovTop.ShiftFG.weight_lattice_pow_fg` | PROOF-READ | Replicates CM-point evaluation embedding into integral functionals for shifted-power weights |
| `GlobalTheory.CovTop.SizedCover.exists_good_sized` | PROOF-READ | Constructs the good cover field `F_0 \sqcup R` and checks the `20(\log M_2 + \log d + 1)` field-size arithmetic |
| `GlobalTheory.CovTop.Sizes.hostN_alt` | PROOF-READ | Unpacks family scale bounds (`x^\varepsilon`, `exp`, `log(g_k)`) into the host numerical record |
| `GlobalTheory.CovTop.sumC_of_deepGood_alt` | PROOF-READ | Applies `sum_component_degrees_div_le_latticeSlope` to the fields bundled inside `DeepGoodness` |
| `GlobalTheory.CoverHalf.exists_coverLevel` | PROOF-READ | Constructs `l_2` by multiplying `M` and `M_b` by `pd` and `I` and checking coprimality/product identities |
| `GlobalTheory.Deep.finiteDimensional_V_of_good` | PROOF-READ | Instantiates `cuspW_finiteDimensional_of_isUnf` from `hY.unf` |
| `GlobalTheory.DegTop.compDeg_le` | PROOF-READ | Compares `hilb` growth at step `a=1` with `topDeg` via `cone_degree_growth_chowForm_integrality` and `growth_hilb_le` |
| `GlobalTheory.DegTop.growth_hilb_le` | PROOF-READ | Monotonicity transfer from `hilb(a*k)` to `dim S_{ak*u}` growth rate |
| `GlobalTheory.DegVal.birOn_of_weight_gaps_large` | PROOF-READ | Adjoins generators of `B \le A` to conclude `\Omega(Z)` lies in the ratio field |
| `GlobalTheory.DegVal.degree_valuation_phi_pos` | PROOF-READ | Constructs a complete DVR reading the centred boundary valuation `ν` and obtains positive `PhiAt` bound `\varphi > 0` |
| `GlobalTheory.DegVal.growthOn_le_compDeg` | PROOF-READ | Applies `cone_degree_growth_chowForm_integrality` and `isIntegralInConeDegree_of_valuativeBound` to bound `growthOn` by `compDeg` |
| `GlobalTheory.DetLine.detLineTrivial_of_toroidal` | PROOF-READ | Dispatches `p+q = 0` (`exists_of_rank_zero`) vs `p+q >= 1` (`exists_of_snc`) and checks uniqueness |
| `GlobalTheory.DetLine.exists_of_rank_zero` | PROOF-READ | Vacuous triviality on empty index sets (`det_isEmpty = 1`) when `p+q = 0` |
| `GlobalTheory.DetLine.exists_of_snc` | PROOF-READ | Restricts non-vanishing determinant section from compactified variety `B` and matches horizontal Lie coordinates across embeddings |
| `GlobalTheory.FlagTan.kodaira_spencer_iso_flag_tangent_psi_set` | PROOF-READ | Packages universal family, uniqueness, and existence into the equivalence `KSIso` |
| `GlobalTheory.FlatAnyLevel.exists_flat_unit_bounded_any_level` | PROOF-READ | Instantiates `archEx` on each component and checks boundedness of `homN` using `cInf` |
| `GlobalTheory.FlatDenom.Cover.chart_bound` | STATEMENT-READ | Localisation/minor-cofactor matrix bookkeeping clearing denominators on an affine normal Noetherian chart |
| `GlobalTheory.FlatDenom.Cover.exists_denom` | STATEMENT-READ | Finite subcover of compact normal projective model `M'` by charts carrying tangent bases |
| `GlobalTheory.FlatDenom.unit_pow_clears_denominator_flat_model` | PROOF-READ | Compares ratio of two bounded nowhere-vanishing sections to a constant via Koecher principle and clears its denominator |
| `GlobalTheory.GenShift.span_weight_lattice_of_weights` | PROOF-READ | Transports `F_Y`-spanning from shift `0` to shift `\mathsf m` using `\mathsf m`-th power of a twisting section |
| `GlobalTheory.GeomIrr.compNe_and_exists_fnAlgClosed` | STATEMENT-READ | Nonemptiness of components and closure of coefficient field for algebraic points on Noetherian smooth scheme `X_0` |
| `GlobalTheory.GoodMetric.hasChernIntegral_of_eq_mul` | PROOF-READ | Scales positive/negative signed Radon measures of Chern top densities by a scalar `t` |
| `GlobalTheory.GrassTop.grass_top` | PROOF-READ | Reduces to relation ideal + `mem_span_of_chernClassesOfRoots_eq_zero` to prove `L(R) = flagDeg * L(pointPoly)` |
| `GlobalTheory.HSApp.exists_cusp_value_le_phi_of_hilbertSamuel_alt` | PROOF-READ | Extracts `1/2500` jet bound at `u_1` and `u_b` from `jets_constant_section_eq_alt` and `jetNum` bounds |
| `GlobalTheory.HSApp.exists_subspace_vanishing_order_le_phi_alt` | PROOF-READ | Factors stalk evaluation via unit factor `u` from `stalk_local_hom_germ_factorization` to transfer `vV <= phi/2500` to `ν`-order |
| `GlobalTheory.HSApp.goodOn_of_goodAt` | PROOF-READ | One-line idempotent/component restriction of `GoodW` to `GoodOn` |
| `GlobalTheory.HSApp.hasGram_nrm_of_good` | PROOF-READ | Translates `exists_semilinear_L2_independent` into a Gram frame `HasGram (Y.nrm G)` |
| `GlobalTheory.HSApp.wtBig_run_alt` | PROOF-READ | Algebraic verification of consecutive-gap and run-size inequalities from `runSizes_quotientGaps_large` |
| `GlobalTheory.HodgeRelation.chernTop_lieGram_rel_mul` | PROOF-READ | Pulls Lie Gram locally to `modelGram` and cancels via `chernPolyTopDensity_grassmannRelation_origin_zero` |
| `GlobalTheory.KeyInvInt.exists_inverse_integral_invariant` | PROOF-READ | Scales fourth root `\rho` of inverse key section by an integer to make valuations non-negative |
| `GlobalTheory.KeyTwDeep.twSec_keyRoot` | PROOF-READ | Combines fourth root `\rho`, different-valuation bounds, and `2\pi` norm computation into `TwSec` |
| `GlobalTheory.KeyValAny.key_unit_any` | PROOF-READ | Case splits on good prime (`key_unit_at`) vs bad prime (`thetaKeyRule_isUnit_at_bad_level_place`) |
| `GlobalTheory.KeyValAny.key_valuation_nonneg` | PROOF-READ | Combines tied determinant expression `\det(U)^4 u` with `colength_dvd` and `nval_bounds` |
| `GlobalTheory.LieBase.exists_base_of_flagCpt` | PROOF-READ | Assembles connected-component open variety, tied `EigFrame`, and graded frame refinement |
| `GlobalTheory.LieBase.exists_goodBase` | PROOF-READ | Combines `exists_base_of_flagCpt`, `isMetricOn_lieGram`, `lieGram_isGood`, and Chern integral calculation |
| `GlobalTheory.LieBase.hasChernIntegral_pointPoly_covol` | PROOF-READ | Checks finiteness/evaluation of positive and zero negative measure parts of `pointPoly` |
| `GlobalTheory.LieBase.isMetricOn_lieGram` | PROOF-READ | Rewrites `lieGram = gramOf` and applies smoothness `eigenMetricGram_smooth_in_familyFrames` |
| `GlobalTheory.LieBaseGood.lieGram_isGood` | PROOF-READ | Unfolds `exists_hodgeMetric_periodChart_at_boundaryPoint` and feeds orthogonal summands to `mumfordGoodGrowthBound_frameChange_orthogonalSummands` |
| `GlobalTheory.LogCanonicalReflexive.logCanonical_refl_of_boundary` | PROOF-READ | Verifies divisor cancellation of a simple log pole along the reduced Cartier boundary on `M_0 = id` |
| `GlobalTheory.LogPole.exists_kodaira_spencer_comparison_log_pole` | STATEMENT-READ | Combines `cech_kodaira_spencer_class_constant`, `cechDeformation_gluing_of_logKodairaSpencer`, and block balance into `KSCompare` |
| `GlobalTheory.PointHodge.pointwise_hodge` | PROOF-READ | Applies `compactDual_linearForm_flagDegree_pointClass` to the top Chern linear functional at an interior point |
| `GlobalTheory.Proportionality.mumfordProportionality_of_goodChernWeil` | PROOF-READ | Matches intersection number of `L_w(\lambda)` on `C` with `hint la R hR` via `hasChernIntegral_unique` |
| `GlobalTheory.RawThetaSup.homN_smul_raw_le` | PROOF-READ | Scales raw theta supremum norm bound `homN_raw_le` by reflex-ideal scalar `s` |
| `GlobalTheory.SepCusp.cuspRatioField_eq_top_of_toroidalCompactification` | PROOF-READ | Applies two-embedding contradiction + Angehrn--Siu section `g` + generic stalk transfer |
| `GlobalTheory.SepCusp.cusp_values_separate_general_points` | PROOF-READ | Extracts finitely generated subalgebras `B <= A \subset \Omega(Z)` separating complex points from `L = \Omega(Z)` |
| `GlobalTheory.SepCusp.gapGe_sub_kap` | PROOF-READ | Elementary integer arithmetic showing `(dimFlag+3)^2 + 2(p+q) - gap(\kappa_{\mathrm{tan}}) >= (dimFlag+2 choose 2)` |
| `GlobalTheory.SupFull.exists_smul_nonneg_of_pow` | PROOF-READ | Uses integral closure / finite module localization to pass integrality from `f^{k+1}` to a scalar multiple of `f` |
| `GlobalTheory.T.abs_flat_c1_add_logOm_le_and_logSum_badPrimes_le` | STATEMENT-READ | Wrapper unpacking flat `c_1` degree bound and bad-prime `logSum <= 40 L` from `FlatDegreeCondition` |
| `GlobalTheory.T.boundary_divisor_has_reduced_equation` | STATEMENT-READ | Wrapper constructing local reduced defining equation `t` for the boundary divisor `Y_0(Z)\setminus U_0(Z)` |
| `GlobalTheory.T.canonicalExtension_birational_invariance` | PROOF-READ | Wrapper verifying pullback/birational invariance of canonical global sections across smooth proper modifications |
| `GlobalTheory.T.cechDeformation_gluing_of_logKodairaSpencer` | PROOF-READ | Wrapper transferring log-derivation `D` and matrix `\Theta` to Čech cocycle on dual-number pullback |
| `GlobalTheory.T.cechGluing_of_kodairaSpencer_relation` | PROOF-READ | Wrapper identifying Čech transition cocycles on an abelian-scheme pullback from local KS relation |
| `GlobalTheory.T.cech_kodaira_spencer_class_constant` | PROOF-READ | Wrapper supplying nonzero rational constant `s \in \Q^\times` (from `isKSValue_of_isCechKS`) |
| `GlobalTheory.T.chernTop_pointClass_hodge_metric_lie_nonneg` | PROOF-READ | Wrapper verifying non-negativity of point-class Chern density on open locus |
| `GlobalTheory.T.cmPoint_detects_dominant_covering` | PROOF-READ | Wrapper detecting nonzero evaluation of nonzero cusp forms at good CM points |
| `GlobalTheory.T.complexUniformisation_components_covolume_eq` | STATEMENT-READ | Wrapper proving equal covolumes of all complex uniformisation components at good primes |
| `GlobalTheory.T.componentDegrees_sum_le_total_degree` | PROOF-READ | Wrapper summing component ranks and comparing component Arakelov degrees with total degree |
| `GlobalTheory.T.cone_degree_growth_chowForm_integrality` | PROOF-READ | Wrapper relating `hilb` growth to Chow-form `IsImageDeg` and integral cone bounds |
| `GlobalTheory.T.cuspFormGrowthOnComponent_nsmul` | STATEMENT-READ | Wrapper homogeneity `growthOn(a*G) = a^D * growthOn(G)` |
| `GlobalTheory.T.cuspFormsRatioOnComponent_of_birational` | STATEMENT-READ | Wrapper transferring `BirOn` to `RatioOn` |
| `GlobalTheory.T.cusp_germ_transfer_of_boundary` | PROOF-READ | Wrapper producing stalk-compatibility map from `H^0(\omega \otimes L_0(b))` to `Cusp Z U s` |
| `GlobalTheory.T.divisor_multiple_nonneg_eventually` | PROOF-READ | Wrapper clearing denominators for cusp forms of sufficiently large weight `n >= 4[E:\Q]r+4` |
| `GlobalTheory.T.dualNumberReduction_tangent_framedPoint` | PROOF-READ | Wrapper checking reduction modulo `\varepsilon` of a dual-number lift along `D` |
| `GlobalTheory.T.effective_generation_canonical_nef_numberField` | PROOF-READ | Wrapper for effective base-point freeness of `\omega \otimes L(m N + N')` from Nadel vanishing |
| `GlobalTheory.T.etale_bigCellCoordinates_flagSpace` | PROOF-READ | Wrapper establishing étaleness of relative big-cell coordinates over base `U` |
| `GlobalTheory.T.exists_bounded_integer_goodCover_thetaSeries_integral` | PROOF-READ | Wrapper bounding denominator `N_a` making short theta series integral at all places |
| `GlobalTheory.T.exists_form_nonvanishing_at_cusp` | PROOF-READ | Wrapper transferring canonical-twist section non-vanishing at `z` to boundary-vanishing section |
| `GlobalTheory.T.exists_frame_denominator_dominant_weight_cm` | PROOF-READ | Wrapper producing common CM-point frame denominator `N_z` for dominant-weight integral cusp forms |
| `GlobalTheory.T.exists_good_cover_over_sized_field` | PROOF-READ | Wrapper producing good deep cover over ray class field with explicit `fieldSz` bound |
| `GlobalTheory.T.exists_hodgeMetric_periodChart_at_boundaryPoint` | PROOF-READ | Wrapper constructing holomorphic period chart factorization around boundary points |
| `GlobalTheory.T.exists_kodaira_spencer_flag_tangent` | PROOF-READ | Wrapper extracting flag tangent map `M` from first-order deformation `x'` |
| `GlobalTheory.T.exists_open_immersion_big_cell_base_affine_coords` | PROOF-READ | Wrapper producing nonempty open subset of big cell where cell coordinates are an open immersion |
| `GlobalTheory.T.exists_phi_pos_of_centred_off_U0` | PROOF-READ | Wrapper exporting positive `\varphi > 0` for any centred valuation on boundary complement |
| `GlobalTheory.T.exists_semiAbelian_pullback_framed_tangent` | PROOF-READ | Wrapper transporting semi-abelian pullback and line bundle isomorphism across framed tangent point |
| `GlobalTheory.T.exists_simple_log_pole_along_boundary` | STATEMENT-READ | Wrapper establishing simple logarithmic pole of `\omega_0` along reduced boundary equation |
| `GlobalTheory.T.firstChern_eq_sum_cup_invariantForms` | STATEMENT-READ | Wrapper expressing `c_1` of polarisation bundle as `\sum \mathrm{cup}(c_k, \omega_k)` |
| `GlobalTheory.T.flag_deformations_eq_of_kodaira_spencer_eq` | PROOF-READ | Wrapper proving injectivity of Kodaira--Spencer map on flag deformations |
| `GlobalTheory.T.flag_tangent_kodaira_spencer_unique` | PROOF-READ | Wrapper proving uniqueness of Kodaira--Spencer map associated to `x'` |
| `GlobalTheory.T.grassmannProductIntegral_eq_flagDegree_weight` | PROOF-READ | Wrapper identifying integral on dual Grassmannian with `flagDeg(\lambda)` |
| `GlobalTheory.T.grassmannProduct_topDegree_eq_smul_pointClass` | PROOF-READ | Wrapper identifying top weighted degree polynomials modulo relation ideal as multiples of `pointPoly` |
| `GlobalTheory.T.hodgeMetric_pointClassForm_mass_eq_covolume` | PROOF-READ | Wrapper equating total point-class mass on open locus with `covol(U.X_k)` |
| `GlobalTheory.T.inv_hodgeMetricGram_mumfordGoodGrowth_boundaryChart` | PROOF-READ | Wrapper verifying smoothness and Mumford good growth of inverse Hodge period Gram matrix |
| `GlobalTheory.T.isIntegralInConeDegree_of_valuativeBound` | STATEMENT-READ | Wrapper translating multiplicative valuation bound `ValBound` into cone integrality `IsIntDeg` |
| `GlobalTheory.T.isOpenImmersion_specMap_of_quasiFinite_of_normal` | PROOF-READ | Wrapper for Zariski's main theorem on finite-type quasi-finite maps into normal Noetherian bases |
| `GlobalTheory.T.kodaira_spencer_universal_family` | PROOF-READ | Wrapper constructing universal dual-number family on `Hom(HIx, K)` |
| `GlobalTheory.T.locallyQuasiFinite_bigCell_to_base_prod_affineSpace` | PROOF-READ | Wrapper checking zero-dimensional fibres of relative big-cell coordinates |
| `GlobalTheory.T.logKodairaSpencer_det_eq_const_mul_horizontal` | PROOF-READ | Wrapper equating determinant of logarithmic derivations with nonzero rational multiple of horizontal Lie determinant |
| `GlobalTheory.T.log_shortThetaSeriesDenominatorBound_le` | PROOF-READ | Wrapper bounding `\log(intZ)` by `C (fr L_\flat)^2 \operatorname{size}_K` |
| `GlobalTheory.T.mumfordGoodGrowthBound_frameChange_orthogonalSummands` | PROOF-READ | Wrapper verifying stability of `GoodBound` under orthogonal block holomorphic frame change |
| `GlobalTheory.T.thetaKeyRule_isUnit_at_bad_level_place` | STATEMENT-READ | Wrapper verifying unit-valuedness of admissible key-rule evaluations at bad level primes |
| `GlobalTheory.T.weight_conditions_at_index'` | PROOF-READ | Wrapper checking rank/parity/antitone/gap conditions at `u_M` and `\kappa_j + s\eta` |
| `GlobalTheory.T.weight_parameter_strict_antitone_alt` | STATEMENT-READ | Wrapper checking strict antitone property of `u_1` and `u_1'` and gap/weight relations |
| `GlobalTheory.ThetaSteep.exists_section_of_theta_datum` | PROOF-READ | Extends steep theta section across normal boundary and records `8\varphi/625` vanishing order |
| `GlobalTheory.ThetaSteep.exists_theta_multiplication_rule` | PROOF-READ | Constructs `thetaOn` section of weight `8(p_j+q_j)\eta` with `8\varphi/625` valuation bound at level `5^4 \mid M` |
| `GlobalTheory.ThetaSteep.exists_theta_section_alt_alt` | PROOF-READ | Specializes `exists_section_of_theta_datum` to `u_1` and `u_b` in a family at large `x` |
| `GlobalTheory.TwoPoint.exists_two_embeddings` | PROOF-READ | Routine countable field Galois/embedding extension separating `a \notin L` into two complex embeddings `i_1 \ne i_2` |
| `GlobalTheory.ValMultRun.valMult_of_section` | PROOF-READ | Raises discrete valuation bound `3 m_\theta >= 8 m_w` to arbitrary valuations (`exists_le_of_discrete`) and sets `a = 8, \theta_{mult} = \theta^3` |
| `GlobalTheory.WtMatchBar.exists_pow_mul_mem_cuspForms_of_weight_match` | PROOF-READ | Matches weight of `f^{k+1} u^M \varphi` to dominant cusp weight `(a, 2M)` for large `k` |
| `GlobalTheory.fg_of_integral_functionals` | PROOF-READ | Finite-dimensional linear algebra + integral functional embedding proves Noetherian `\cO_K`-lattice finite generation |

---

## Ledger

None — all main mathematical arguments in `P9.S8.R08`, `P9.S8.R09`, and `P9.S8.R11` (including helper lemmas `P9.S8.R08.L1`–`L4` and `P9.S8.R11.L1`–`L2`) have been reconstructed from the Lean proofs and classical inputs.


---

## REVIEW RESPONSES

All issues identified in the referee report [P9_S8_e.review.md](file:///E:/Riemann%20Hypothesis/paper/tex/reviews/P9_S8_e.review.md) have been repaired in place in `E:/Riemann Hypothesis/paper/tex/sections/P9_S8_e.tex`:

1. **Quantifiers and domain in `P9.S8.R08`, `P9.S8.R11.L2(b)`, `P9.S8.R11(b)` (`WRONG` fixed)**:
   Replaced the erroneous `"family of parameter \varepsilon \in (0, 1/52)"` and `"in the window set"` wording with the exact Lean semantics of `Closed FamHyp` and `EventuallyAtAllPoints` (`RowsTAlt`): closed on the admissible family class $\cls_{\Fam}$ (meaning $\exists \eps_1 > 0$, $\forall \eps \in (0, \eps_1]$, $\exists \mathbf K$ for $\mathbf K$-large families), eventually for all scales $x \ge \max(x_0, \xF)$ and all admissible compatibility-tied points $\mathsf P$ at scale $x$.
2. **`P9.S8.R09` factorial, limit, polynomial ring, and Lean syntax (`WRONG` fixed)**:
   - Restored the missing factor $d_{\mathrm{Fl}}!$ and changed $\lim$ to $\limsup$ in `R09(d)` so it matches `CompHt.growthOn` (`v_0(Z)\mathrm{vdm}(\lambda)`).
   - Fixed the Chern polynomial ring in `R09(b)` from $\R[\Phi\times\N]$ to $\R[(E\hookrightarrow\C)\times\N]$ and the linear form to $-\sum_{\rho,i}\mathrm{wt}(\lambda,0)(\rho,i)X_{\rho,i}$.
   - Added missing `GoodEmb`, `IsUnf U`, `IsLieBase`, `LawsJ T`, and `\cref{res:A.9.10}` hypotheses, defined `L_w(\lambda)`, `antisymm`, `chRoots`, `\Delta_{\mathrm{root}}`, and removed raw Lean syntax `U.X_\iota` in favour of $X_{\sigma,\iota}$.
3. **`P9.S8.R08.L1(a)`–`(c)` valuation/integrality hypotheses (`WRONG` fixed)**:
   Corrected `(a)` from `"unramified over F_0"` to `"valuation v_T trivial on F_0^\times (i.e., F_0 \subseteq \cO_T, residue characteristic 0)"` for the hypothesis (`chart_bound`), while noting the chart conclusion applies to complete DVRs of arbitrary residue characteristic; restored `[IsDomain R] [IsIntegrallyClosed R] [IsNoetherianRing R]` and `l'.A = 1` in `(a)`, added characteristic-`0` extension / `e`-tied framing in `(b)` and published inputs (`A.9.2, A.9.7, A.9.8`) + Borel weight `(0,1)` / even parity details in `(c)`. Explained `vV_eq_zero` accurately in the proof of `(a)`.
4. **`P9.S8.R08.L2(b)` central weight (`WRONG` fixed)**:
   Restored the central weight $\mathsf n/2$ in `(b)` (`\mathrm{wt}(\lambda_0(\alpha,\mathsf n)+s\eta, \mathsf n/2)` matching `shiftG`) and added missing `LawsJ T` and published Hodge-bundle inputs.
5. **`P9.S8.R11.L2` valuations and uniqueness (`WRONG` fixed)**:
   Changed `"discrete/multiplicative valuation"` in `(b)` and `R11(a)` to `"every \R_{\ge 0}-valued multiplicative valuation \nu"` (`Valuation (Om Z) ℝ≥0`), added normal-compactification uniqueness among all weight-$\chi_\tau$ sections in `(a)`, noted $e \ge 4 \implies 5^4 \mid M_Y$ in `(b)` proof, and added missing classical citations (`A.9.2, A.9.5, A.9.6(b), A.9.10`).
6. **Classical input completeness & local notation (`R08.L3`, `R08.L4`, `R08`, `R11.L1`, `R11`)**:
   Added all missing Appendix A citations matching the Lean signatures (`A.4.1, A.7.3, A.9.1, A.9.2, A.9.3, A.9.5, A.9.6, A.9.7, A.9.8, A.9.10, A.9.11, A.9.12, A.10.6`); eliminated raw Lean names (`fieldSz` -> `\mathrm{sz}`, `b_s` -> `B_{\mathrm{spl}}`, `R_{\mathrm{ul}}` -> `\mathrm{Rul}`, `\operatorname{Vdm}` -> `\mathrm{vdm}`, `\operatorname{growth}` -> explicit `d_{\mathrm{Fl}}!\limsup`); introduced all local symbols (`\kappa_{\mathrm{tan}}, c_0, \kappa_j, u_M, u_1, u_1', \eta, \Omega(Z), \operatorname{genVal}_Z, M_Y, L_\flat`) before use; resolved local letter clashes and updated `\LeanRef` precision (`exists_cusp_uM_alt_alt`, `hodge_bundle_ample_at_regular_point`).
7. **Upgraded `STATEMENT-READ` -> `PROOF-READ` & added pointers**:
   During referee verification, full Lean proof bodies were read (`PROOF-READ`) for: `GlobalTheory.CovGmin.span_thFam`, `GlobalTheory.FlatDenom.Cover.chart_bound`, `GlobalTheory.FlatDenom.Cover.exists_denom`, `GlobalTheory.GeomIrr.compNe_and_exists_fnAlgClosed`, `GlobalTheory.LogPole.exists_kodaira_spencer_comparison_log_pole`, `GlobalTheory.BdEquation.exists_reduced_boundary_equation` (and `T.boundary_divisor_has_reduced_equation`), `GlobalTheory.EqCovol.covol_eq_of_isUnf` (and `T.complexUniformisation_components_covolume_eq`), `GlobalTheory.GrowthMul.growthOn_nsmul` (and `T.cuspFormGrowthOnComponent_nsmul`), `GlobalTheory.DegVal.ratioOn_of_birOn` (and `T.cuspFormsRatioOnComponent_of_birational`), `GlobalTheory.LogPole.log_pole_along_boundary_is_simple` (and `T.exists_simple_log_pole_along_boundary`), `GlobalTheory.PolForm.chern_eq_sum_cup_form` (and `T.firstChern_eq_sum_cup_invariantForms`), `GlobalTheory.DegVal.ValInt.isIntDeg_of_valBound` (and `T.isIntegralInConeDegree_of_valuativeBound`), `GlobalTheory.KeyBadPrime.key_unit_bad` (and `T.thetaKeyRule_isUnit_at_bad_level_place`), and `GlobalTheory.QuoWt.weights_at_point_alt` (and `T.weight_parameter_strict_antitone_alt`). Newly cited auxiliary `\LeanRef`s verified in `decls.sqlite`:
   - `GlobalTheory.CovTop.LowNonzero.exists_cusp_uM_alt_alt` | `PROOF-READ` | Combines `weight_conditions_at_index'`, `weight_parameter_strict_antitone_alt`, and `wtBig_run_alt` via `gapGe_wt_add_parWt` to apply open-locus base-point freeness at `u_M`.
   - `GlobalTheory.HSApp.hodge_bundle_ample_at_regular_point` | `STATEMENT-READ` | Supplies a positive multiple `m' \cdot u_{\mathrm{std}} = (m'\cdot u_{\mathrm{std}}-\mu)+\mu` dominating an ample bundle modulo a nef weight `\mu` at a regular open point.

8. **Final post-repair build & index verification**:
   - `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S8_e.tex" --name P9_S8_e` -> `OK  P9_S8_e  pages=18` | `undefined control sequences: 0` | `multiply defined labels: 0` | `overfull boxes > 10pt: 0` (all `98` undefined references belong to the `22` external `\cref` targets in other sections; `0` missing internal or external `\cref` targets; `161` unique `\Lean`/`\LeanRef` names verified with `Missing: []` in `decls.sqlite`).
