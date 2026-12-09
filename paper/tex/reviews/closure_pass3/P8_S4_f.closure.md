# Pass 3 Closure Report for `P8_S4_f` (`P8.S4.R07`)

Build (`build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex" --name P8_S4_f_close3`): **OK**, 69 pages (+24 pages over 45-page Pass 2 baseline), 0 undefined control sequences, 0 multiply defined labels, 0 Missing character, 0 undefined local `P8.S4.R07.*` references, 0 dangling references, 26/26 first `\Lean` roots verified in `decls.sqlite`, 414/414 unique full Lean names and 44/44 unique `...suffix` names verified in `decls.sqlite`.

## ITEMS

| Ledger label | item | kind | action |
| :--- | :--- | :--- | :--- |
| `rem:P8.S4.R07.ledger` | (L1) Convergence of truncated module forms | (4)+(5) REAL ARGUMENT + STILL OPEN (narrowed) | Proved top-level convergence (`PBE.formLimit_top`) unconditionally, level-form continuity (`PBE.formLev_limit`) unconditionally, and below-top assembly (`PBE.belowTop`, `limit_of_module_forms`) in `res:P8.S4.R07.L23` (with `JCx2.pd_cut_ccle` in `res:P8.S4.R07.L19`(iii)). Narrowed (L1) to the single quantitative slice bound `PBE.sliceQ` (shared with `PosCoreQ` in (L6)). |
| `rem:P8.S4.R07.ledger` | (L2) Local wave and lift bounds (LW), (LL) | (5) STILL OPEN | Kept honestly in `rem:P8.S4.R07.ledger` (`waveLocB_of_cpt`, `liftLocB_of_cpt`, `pStdC_of`, `radial_head`, `pb_headTop_of_mkTop`, `degree_of_lift_pairing`). |
| `rem:P8.S4.R07.ledger` | (L3) Remaining inputs of local top bounds | (4)+(5) REAL ARGUMENT + STILL OPEN (narrowed) | Proved `top_ratio`, `radial_raising_top`, `polynomial_top`, `kloosterman_density` / `density_constant`, and `degree_top_of_parts` in `res:P8.S4.R07.L22`. Narrowed (L3) to the single leaf `phi_zero_hermitian_curvature` (dom=482). |
| `rem:P8.S4.R07.ledger` | (L4) Positivity, integral forms, uniform decay, germs for truncations | (4)+(5) REAL ARGUMENT + STILL OPEN (narrowed) | Proved `positivity_bound` unconditionally from Theorem P, `integral_bound_of_parts` from `PStdC` + uniform decay, `wave_difference_form` + `uniform_decay_of_heads` + `uniform_decay_of_place` via the $\sigma=i\pi/(2c)$ third-difference Fourier inversion proof, Kolmogorov fibre realisation (`germ_parts_compact_support`, `germLocB_of`), and the `germ_rate_bound` split in `res:P8.S4.R07.L24`. Narrowed (L4) to `kernel_continuity_built`, `germ_at_place`, and `GermRateSplit.top_core`. |
| `rem:P8.S4.R07.ledger` | (L6) Analytic inputs at a real place | (4)+(5) REAL ARGUMENT + STILL OPEN (narrowed) | Proved 4 of 6 leaves (`radial_measure_is_haar`, `level_form_sesquilinear_moderate`, `positive_density_compact_support`, `radial_module_form`) in `res:P8.S4.R07.L19`, removing all Ledger (L6) hypotheses from `res:P8.S4.R07.L16`(ii) and `res:P8.S4.R07.L5`. Narrowed (L6) to `levels_of_built_setting` and `slices_finite_regularity_built`. |
| `rem:P8.S4.R07.ledger` | (L8) Existence of top lifts with $C_b=11$ | (4) REAL ARGUMENT — CLOSED | Fully closed by `res:P8.S4.R07.L20` (word recursion, $L$/$M$-shapes, basic/letter/word lift recursion) and `res:P8.S4.R07.L21` ($\mathcal D^+$ closure, generator lifts, `top_lift_exists` with $C_b=11$). Removed (L8) from `rem:P8.S4.R07.ledger`. |
| `rem:P8.S4.R07.ledger` | (L9) Carrier construction (Steps 2--3 of L8) | (5) STILL OPEN | Kept honestly in `rem:P8.S4.R07.ledger` (`xLeavesP_of_pinsPG`, `xPinsP_ofG`, `carrierDataBuilt_of_hyp`). |
| `rem:P8.S4.R07.ledger` | (L10) Archimedean energy identity | (4) REAL ARGUMENT — CLOSED | Fully closed by `res:P8.S4.R07.L25` (big-cell stabiliser triviality, ordinary/typed finite-place volume ratios, Euler-product convergence, mass identity, change of variables, constant matching, and $\prod_v(\norm{J_{f_j}}^2/\Gamma_{\rm lev}(0))=j_n(u,u')$). Removed (L10) from `rem:P8.S4.R07.ledger`. |

## CHANGED OR ADDED RESULTS

- `res:P8.S4.R07.L19` — added: radial Haar measure (`radial_measure_is_haar`), level-form sesquilinearity and moderate growth (`level_form_sesquilinear_moderate`), tail cut-off decay and positive density with compact support (`positive_density_compact_support`), and the radial module form identity (`radial_module_form`).
- `res:P8.S4.R07.L20` — added: algebraic word recursion (`word_recursion`), $L$-shape and $M$-shape (`l_shape`, `m_shape_of_l_shape`), and basic/letter/word lift recursion (`TL.basicLift`, `letter_lift_of_parts`, `TL.wordLiftOfParts`).
- `res:P8.S4.R07.L21` — added: algebra closure of $\mathcal D^+$-lifted operators (`lift_closed_under_operations`, `compose_differential_operators`), generator lifts (`lift_of_functions`, `lift_of_x`, `lift_capelli_operators`), admissibility (`actual_algebra_facts`, `cut_admissible`), and existence of top lifts with $C_b=11$ (`top_lift_exists`, `CarrierXAll.liftAt3_exists`).
- `res:P8.S4.R07.L22` — added: top cut-interval ratio bound (`top_ratio`), radial raising at the top (`radial_raising_top`), polynomiality of the top orbital operator (`polynomial_top`), density vanishing (`kloosterman_density`, `density_constant`), and top degree bound assembly (`degree_top_of_parts`, `degree_top`).
- `res:P8.S4.R07.L23` — added: top-level convergence of truncated module forms (`PBE.formLimit_top`), level-form continuity (`PBE.formLev_limit`), and below-top/total assembly (`PBE.belowTop`, `limit_of_module_forms`).
- `res:P8.S4.R07.L24` — added: local positivity for compactly supported families (`positivity_bound`), integral-form reduction (`integral_bound_of_parts`), third-difference form bound and uniform decay (`wave_difference_form`, `uniform_decay_of_heads`, `uniform_decay_of_place`), Kolmogorov germ fibre realisation (`germ_parts_compact_support`, `germLocB_of`), and germ rate split (`germ_rate_bound`, `germ_rate_lower_bound`, `germ_rate_top_bound`).
- `res:P8.S4.R07.L25` — added: big-cell stabiliser triviality and archimedean norm bridge (`stOne_holds`, `placeNormG_of_pin`), ordinary and typed finite-place volume ratios (`volOrdV_holds`, `volTypV_holds`), Euler-product convergence (`prodConv_holds`), mass identity (`lemmaMSStd_holds`), big-cell change of variables and constant matching (`cv_core`, `kMatch_holds`, `anum_pow`, `constPin_of`), and the archimedean energy identity (`energy_compact_test_bound`).
- `res:P8.S4.R07.L3` — changed: updated cross-reference in part (a) from former Ledger item (L10) to `res:P8.S4.R07.L25`.
- `res:P8.S4.R07.L5` — changed: dropped conditional assumption on the five real-place inputs of former (L6) from statement and proof (now discharged unconditionally by `res:P8.S4.R07.L19` and `res:P8.S4.R07.L16`(ii), assuming only Theorem~P `res:P8.S4.R21`).
- `res:P8.S4.R07.L6` — changed (proof only): updated Steps 1 and 2 to cite `res:P8.S4.R07.L22`--`res:P8.S4.R07.L24` and narrowed Ledger items (L1)--(L4); statement untouched.
- `res:P8.S4.R07.L7` — changed: narrowed conditional reference in statement to the two remaining analytic inputs (level data and slice regularity) of item (L6); updated level-zero proof citation to `res:P8.S4.R07.L16`(iii).
- `res:P8.S4.R07.L8` — changed: replaced conditional reference to Ledger (L8) with `res:P8.S4.R07.L21`(iii) ($C_b=11$); clarified parentheses in Step~4 energy identity $\prod_v(\norm{J_{f_j}}^2/\Gamma_{\rm lev}(0))=j_n(u,u')$ and replaced Ledger (L10) citation with `res:P8.S4.R07.L25`(iii).
- `res:P8.S4.R07.L16` — changed: removed conditional assumption on the three radial-module inputs of (L6) from statement and proof of part (ii), citing `res:P8.S4.R07.L19`(ii)--(iv).
- `res:P8.S4.R07.L18` — changed: clarified parentheses in part (iii) energy identity $\prod_v(\norm{J_{f_j}}^2/\Gamma_{\rm lev}(0))=j_n(u,u')$; updated proof to cite `res:P8.S4.R07.L23`, `res:P8.S4.R07.L21`(iii), and `res:P8.S4.R07.L25`(iii).
- `res:P8.S4.R07` — changed (proof only): updated opening paragraph for narrowed (L6) and closed (L8) ($C_b=11$); statement untouched.
- `rem:P8.S4.R07.ledger` — changed: removed closed items (L8) and (L10); narrowed items (L1), (L3), (L4), and (L6) to their exact remaining open leaves; updated summary of proved lemmas (`L15`--`L25`).

## STILL OPEN

- `rem:P8.S4.R07.ledger` (1 Ledger remark remaining, reduced from 8 items to 6 narrowed items):
  - **(L1)**: quantitative slice bound `Formalism.FourierDecayAlt.P.PBE.sliceQ` (via `PBE.lev0Q`, `PBE.levQ`, `PosCoreQ`, shared with (L6); cone ~4,800).
  - **(L2)**: local wave and lift bounds `Formalism.FourierDecayAlt.P.PBASM.waveLocB_of_cpt` (cone ~11,000) and `...liftLocB_of_cpt` (cone ~10,000), via `StandardPairingDecay.pStdC_of`, `radial_head`, `pb_headTop_of_mkTop` (538 dom, cone ~13,600), `degree_of_lift_pairing`.
  - **(L3)**: Hermitian-curvature vanishing leaf `Formalism.FourierDecayAlt.P.phi_zero_hermitian_curvature` (482 dom, cone ~9,400; via `pbi_sectionExists_proof` 123 dom, `fibre_integral_smooth` 130 dom, `fibre_integral_cells` 214 dom).
  - **(L4)**: three germ leaves: `Formalism.FourierDecayAlt.P.kernel_continuity_built` (cone ~5,500), `Formalism.FourierDecayAlt.P.germ_at_place` (49 dom, cone ~7,500), and `Formalism.FourierDecayAlt.P.GermRateSplit.top_core` (18 dom, cone ~7,400).
  - **(L6)**: two built-setting inputs: `Formalism.FourierDecayAlt.P.levels_of_built_setting` (cone ~4,000; via `normalFormFromModule_statement` 430 dom / `theorem_S_ring` 318 dom) and `Formalism.FourierDecayAlt.P.slices_finite_regularity_built` (cone ~1,700; via `lettersDD` 52 dom and `posCore` / `PosCoreQ` shared with (L1)).
  - **(L9)**: carrier construction `GlobalTheory.CarrierGap.xLeavesP_of_pinsPG` (cone ~10,600), `GlobalTheory.CarrierGap.xPinsP_ofG`, and `Formalism.L2.SG.Pf.CarrierXAll.carrierDataBuilt_of_hyp` (142 dom, cone ~18,600).

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

- `label_index.tsv` (editors): add the seven new labels `res:P8.S4.R07.L19`, `res:P8.S4.R07.L20`, `res:P8.S4.R07.L21`, `res:P8.S4.R07.L22`, `res:P8.S4.R07.L23`, `res:P8.S4.R07.L24`, `res:P8.S4.R07.L25`.
- `P8_S5_b.tex`: item (7) of `rem:P8.S5.R24.ledger` (local volume ratios at ordinary and typed finite places, `volOrdV_holds` / `volTypV_holds`) may now cite `res:P8.S4.R07.L25`(ii).
- Carried forward from Pass 2: `P8_S5_d.tex` (`rem:P8.S5.R07.ledger` item (L2)) may cite `res:P8.S4.R07.L15` for `Formalism.SA.P.smoothedSumBound`; `P8_S4_d.tex` `res:P8.S4.R27`(B) cites `res:P8.S4.R07.L6`; `P8_S5_c.tex` `res:P8.S5.R06.L3`.

## EDITORS' ITEMS

- No new editors' items. All Pass 1/Pass 2 editors' items and audit repairs remain preserved.
