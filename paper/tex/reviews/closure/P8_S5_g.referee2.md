# Pass 2 Referee Report: P8_S5_g

## STATEMENT AUDIT

| Label | Status | First Lean root | Notes |
|---|---|---|---|
| `res:P8.S5.R18.L11` | EXACT | `Formalism.MainNotions.BridgeLemma₂.rows_count` | Checked `rows_count`, `MeanFlagPairCount`, `MeanLe`, `PairSet`, `RelZ`, `rows_sum_wRow`, `rows_fibre_le`, `rows_mean_real`. Unique label. |
| `res:P8.S5.R18.L12` | EXACT | `GlobalTheory.T.covolume_integralUnipotentStabilizer_of_term` | Checked `covolume_integralUnipotentStabilizer_of_term`, `covolume_term`, `ZhatOM`, `ofRoots`, `roots`, `num`. Minor proof fix applied (see below). Unique label. |
| `res:P8.S5.R18.L13` | DEVIATION -> EXACT (repaired) | `GlobalTheory.T.stabiliserCovolume_le_rootCoordinateCover` | Fault (b): statement passed $\Lambda_{\mathfrak s}$ instead of the Witt-transported lattice $\delta_u(\Lambda_{\mathfrak s})$ (`gmap (W.δ u) s.lam`) into the covering hypothesis of `L12`. Repaired in place. Unique label. |
| `res:P8.S5.R18.L6` | EXACT (statement unchanged) | `GlobalTheory.T.loopRowBounds_along_family_largeGaps` | Proof updated in Pass 2 (Step 0, Step 1, Step 2(i),(iii), Step 3, Step 4). Minor proof fix applied in Step 4 (see below). |
| `res:P8.S5.R18.L7` | EXACT | `GlobalTheory.T.stabiliserCovolume_relevantTerm_le_heightPow` | Statement updated `(10)->(6)` for Ledger item; proof rewritten from `L12` and `L13` following `volRC_le`. |
| `res:P8.S5.R18.L8` | EXACT (statement unchanged) | `GlobalTheory.T.localBesselJFactor_all_words_of_gap` | Proof Steps (2)–(4) rewritten following `jFactN_all`, `amp_lift`, `prod_normSq_eq`, `const_eq`. |
| `res:P8.S5.R18` | EXACT (statement unchanged) | `Formalism.L2.SG.ThmSOwn.LoopRowS` | Proof Step 2 reference updated `(10)->(6)`. |
| `res:P8.S5.R18.ledger` | HONEST / ACCURATE | — | Narrowed from 11 to 7 open items `(1)`–`(7)`. |

No modified or added numbered result in `P8_S5_g.tex` was omitted from `P8_S5_g.closure.md`.

## PROOF AND POINTER FINDINGS AND REPAIRS

1. **Statement repair (`res:P8.S5.R18.L13`, line 331):** In the hypothesis invoking the covering property of `res:P8.S5.R18.L12`, `(\Lambda_{\mathfrak s}, F_0^{\mathsf W}(u), \delta_u\mathfrak s_{\mathrm{frame}}, L, U)` mixed spaces ($\Lambda_{\mathfrak s}$ lies in the space of $X$, whereas $F_0^{\mathsf W}(u)$ and $\delta_u\mathfrak s_{\mathrm{frame}}$ lie in the space of $P$). Checked `stabiliserCovolume_le_rootCoordinateCover`: Lean passes `gmap (W.δ u) s.lam`. Replaced `\Lambda_{\mathfrak s}` with `\delta_u(\Lambda_{\mathfrak s})`.
2. **Proof fix (`res:P8.S5.R18.L12`, line 325):** Checked `GlobalTheory.LoopC.CovTerm.covolume_term`: Lean sets `C = ⌈CT⌉₊ + 20`, where `⌈CT⌉₊ = max(⌈C_T⌉, 0)` (not `⌈C_T⌉ + 20`, which could fail $C\ge 1$ if $C_T < -19$). Updated `Put $C=\lceil C_T\rceil+20\ge1$` to `Put $C=\max(\lceil C_T\rceil,0)+20\ge1$`.
3. **Proof fix (`res:P8.S5.R18.L6` Step 4, line 311):** Checked `Formalism.MainNotions.BridgeLemma₂.small_term_pow_le`: the local gain factor uses `max Ca 1 / D.R.k` rather than `C_a / k` (for $C_a \ge 0$, $C_a$ may be $< 1$). Updated `(C_a/k)^{2r_S(1-\delta_m)}` to `(\max(C_a,1)/k)^{2r_S(1-\delta_m)}`.
4. **Other checks:** Verified all Pass 2 pointers and chains in `L11` (`rows_count`, `rows_sum_wRow`, `rows_fibre_le`, `rows_mean_real`), `L6` Steps 0–4 (`rows_term_L2dec`, `rows_term_MINdec`, `rows_deg_term`, `rows_DetGeOne_of`, `degenerateFactorBound`, `rows_deg_prod`, `rows_degB_le`, `rows_RowsDeg_record`, `rows_BetaUnique_of`, `rows_OneFibre'_of'`, `small_term_of_corank_one_pair`, `corank_one_bound_of_fibres`, `small_term_amplitude_le`, `corankOneBound_le`, `corank_one_bound_of_injective_terms`), `L7` (`volRC_le`), `L8` (`jFactN_all`, `amp_lift`, `prod_normSq_eq`, `const_eq`, `normalisedMeasure_eq_prod_besselRootMeasures`, `realOrbitalIntegral_hsNorm_eq_prod_local`, `formAllC_holds`, `locJ_map_eq'`, `quotientMeasure_besselModel_of_local_quotient`, `real_point_term_and_lift_same_real_double_coset`, `localRealData_functions_equivariant_continuous`, `weil_formula_besselNormSq_bruhatProduct`, `product_l2_positive`), and `Ledger` item (7) (`DecS.decay_infinite_range`, `DecInf.decSm`). No real argument is hidden behind routine pointers.

## BUILD

`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S5_g.tex" --name P8_S5_g_g`
- Result: `OK  P8_S5_g_g  pages=29`
- `undefined control sequences: 0`, `multiply defined labels: 0` (65 expected external undefined references).
