# Pass 2 Referee Report: P8_S4_g (unit P8.S4.R31)

## STATEMENT AUDIT

| Label | Lean root (first on `\Lean` line) | Unfolded predicates | Verdict | Notes |
|---|---|---|---|---|
| `res:P8.S4.R31.L4` | `ReciprocityTheory.ChartRestriction.DS.Xi.ch_of`, `tailFin_of`, `oscillatoryBound'` | `CH`, `TailFin`, `OS`, `CHCond`, `CHInt`, `TailInt`, `OSInt`, `Lsq`, `rhoSq`, `bco`, `de`, `s0N`, `linF` | EXACT | Matches `CH`, `TailFin`, `OS` verbatim; `C1`, `SUB`, `KER`, `SLOW` proved in `Xi`. |
| `res:P8.S4.R31.L5` | `ReciprocityTheory.ChartRestriction.DS.Xi.aAll_of` | `AAt`, `SAdm`, `JInt`, `FsE`, `Dl`, `s0`, `AB`, `gN`, `herm` | EXACT | Matches `AAt`; `AStepBase` and `AStepSucc` discharged in `xiExists` via `aStepBase_of`, `aStepSucc_of`, `heisenbergHaarFacts_hold`. |
| `res:P8.S4.R31.L6` | `ReciprocityTheory.ChartRestriction.DS.Xi.bAll_of` | `BAt`, `IInt`, `xiR`, `Del`, `Ga`, `s0`, `lam` | EXACT | Matches `BAt`; `BStepBase` and `BStepSucc` discharged in `xiExists` via `bStepBase_of`, `bStepSucc_of`, `heisenbergHaarFacts_hold`. |
| `res:P8.S4.R31.L3` | `CompanionTheory.WaveGrid.WAt.weighted` | `weighted` (`ZuckT`, `ZuckDualT`, `KFinSmooth`, `CoefCC`, `CoefEig`, `PhZero`, `BetaInfZero`) | EXACT | Statement unchanged from Pass 1. |
| `res:P8.S4.R31` | `GlobalTheory.BpDiscreteSeriesTwoInputs.pointwise_bound_discreteSeries` (and `xiExists`, `thmM`, `pointwise_bound_eigenfunction`, `topDensity_cutoff_dominated_of_HC_xi`, `uniform_bessel_rank_three_of_inputs`, `wave_bessel_period_threshold`) | `XiExists`, `ThmM`, `WeightedBoundRotatedUniform`, `WBp` | EXACT | Statement unchanged from Pass 1; Pass 2 expanded proofs of (A) Step 3, (D), and (E). |

Label uniqueness: 16 local labels in `P8_S4_g.tex`, 0 duplicates internally or against `label_index.tsv`; 0 missing `\cref` targets.

## PROOF AND POINTER FINDINGS

1. **Missed cross-reference update in `res:P8.S4.R31.L2` Step 4(i) (line 86, Minor).** Although `P8_S4_g.closure.md` reported fixing the cross-reference `(L5)` to `(L3)`, line 86 of `P8_S4_g.tex` still read `see \cref{rem:P8.S4.R31.ledger}~(L5)`, whereas the Ledger remark has only items `(L1)`–`(L3)`.
2. **Slow-weight radius and shift sign in `res:P8.S4.R31.L4`(b) stage (2) (line 210, Major).**
   - `c_\beta = \im b_1(\tilde x)|_{\beta=0}` had the wrong sign: since $b_1(\tilde x) = -\tfrac12\sum\abs{u_i}^2 + i\beta - \sum_{1\le j}a'_j\bar a_j$, $\im b_0(\tilde x) = \beta + \im b_1(\tilde x)|_{\beta=0} = \beta - c_\beta$ holds for $c_\beta = -\im b_1(\tilde x)|_{\beta=0}$ (matching `(bS ... 1).im` in `DeZeroBounds.lean`).
   - The text set $R = L_1(\tilde x)^{1/2}$, which would only yield $R^{-\gamma/2} = L_1(\tilde x)^{-\gamma/4}$ and leave $L_1(\tilde x)^{-1+\gamma/2-e_0/2}$ instead of $L_1(\tilde x)^{(-2+(\gamma/2-e_0))/2}$. In `DeZeroBounds.lean` (`beta_bound`, lines 243–258), $q_l \ge L_l(\tilde x)\rho_l(\tilde x) \ge L_1(\tilde x)^2$ for $l\ge 1$, so $A_l = q_l^{1/2} \ge L_1(\tilde x)$ and the slow-weight bound applies with $R = L_1(\tilde x)$ (giving $L_1(\tilde x)^{-\gamma/2}$), together with $\mathrm{de}_0(\tilde x)^{-(\gamma-e_0)} \le L_1(\tilde x)^{(\gamma/2-e_0)/2}\mathrm{de}_1(\tilde x)^{-(\gamma/2-e_0)}\abs{\beta-c_\beta}^{-\gamma/2}$.
3. **Conjugate-linearity argument order in `res:P8.S4.R31.L6` (lines 265–273, Minor).** Because $\langle x,y\rangle_H = \bar x^{\mathsf T}Hy$ is conjugate-linear in the first variable (line 6), Lean's `herm H v w = \bar w^{\mathsf T}Hv` equals $\langle w,v\rangle_H$, not $\langle v,w\rangle_H$. Lines 265–273 swapped the arguments of $\langle\cdot,\cdot\rangle_H$, which produced $t^{-1}$ instead of $\bar t^{-1}$ in $\eta'_0$ and $\bar z_{1,0}-\bar z_{1,k}$ in $\langle 2^{-1/2}(e_0+e_k),z_1\rangle_H$.
4. **Remaining pointers and Ledger:** All Pass 2 `\LeanRef` pointers in `L4`–`L6`, `(D)`, and `(E)` were checked via `sig`/`src` (`ch_base`, `c1`, `ch_step`, `tail_eq`, `kc_lt_top`, `tail_bound`, `fsE_avg`, `bnd`, `haarIntegralConstant_lt_top`, `lint_Bset_lt_top`, `ptw`, `stabilizer_integration_formula`, `FsE_oneStep`, `iwB`, `rank_one_coordinates_formula`, `heisenberg_rankOne_decomposition`, `inner_eq`, `eInt_bound`, `formulaF_all`, `unipotent_haar_recursion`, `cz_ne`, `lev_data`, `inner_bound`, `tendsto_levelZero_form_cutoff_pow_mul_of_domination`, `levelZero_cutoff_eq_bigCell_integral`, `bigCell_integral_topDensity_eq_levelZero`, `JetConstSq.main`, `exists_grid_five_apart_on_cut`, `NormaliserCutBound.main`, `grids_at_place_longCut_normaliserPositive`, `waveGrid_liftGrid_of_layout_normaliserBound`, `exists_place_other_right_type`, `top_density_le`, `wordBound_decay`, `vecV_cut_polyOp`, `ld_cut_pow`, `dom_real_bound`, `jN2_eq_normSq_base`, `jacquet_smooth_coordinates`, `integrable_emptyWordDensity_decayingCoefficients`, `integrable_weight_normSq`, `aestronglyMeasurable_tv`, `WEnd.num_of`) and accurately reflect the Lean declarations without hiding real arguments. Ledger items `(L1)`–`(L3)` are honest and accurate.

## REPAIRS APPLIED

- Edited `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_g.tex`:
  1. Line 86 (`res:P8.S4.R31.L2` Step 4(i)): fixed `(L5)` to `(L3)`.
  2. Line 210 (`res:P8.S4.R31.L4`(b) stage (2)): corrected $c_\beta = -\im b_1(\tilde x)|_{\beta=0}$, derived $A_l \ge L_1(\tilde x)$, applied slow weight with $R = L_1(\tilde x)$, and wrote the split of $\mathrm{de}_0(\tilde x)^{-(\gamma-e_0)}$ explicitly.
  3. Lines 265–273 (`res:P8.S4.R31.L6`): swapped inner-product slots to $\langle f_{\mathrm{vec}}(z_1)_0,\varphi_0\rangle_H$, $\langle e_0,f_0\rangle_H$, $\langle z_1,2^{-1/2}(e_0+e_k)\rangle_H$, and $\langle w,\varphi_0\rangle_H$.
- Updated `E:/Riemann Hypothesis/paper/tex/reviews/closure/P8_S4_g.closure.md` to record the page count (31) and the repair to `res:P8.S4.R31.L2` under `CHANGED OR ADDED RESULTS`.
- Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S4_g.tex" --name P8_S4_g_g` succeeded: OK, 31 pages, 0 undefined control sequences, 0 multiply defined labels, 2 overfull boxes > 10pt (max 16pt), 60 undefined references (all external).
