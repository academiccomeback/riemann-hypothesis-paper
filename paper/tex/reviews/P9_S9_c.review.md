# Referee Report for Chunk `P9_S9_c`

Reviewed files:
- Draft LaTeX: `E:/Riemann Hypothesis/paper/tex/sections/P9_S9_c.tex` (covering `P9.S9.R09b`, `P9.S9.R09c`, `P9.S9.R01`, and `P9.S9.R10a` in file order, with split helper lemmas and `Remark [Ledger]`).
- Evidence file: `E:/Riemann Hypothesis/paper/tex/sections/P9_S9_c.evidence.md`.
- Lean archive: `E:/Riemann Hypothesis/lean-archive/lean/src` (sole source of truth).
- Pre-repair compilation: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S9_c.tex" --name P9_S9_c_ref` -> `OK P9_S9_c_ref pages=16`, `109` undefined refs (external to this chunk), `0` undefined control sequences, `0` multiply defined labels, max overfull hbox `7pt` (`<= 10pt`).

---

## STATEMENT AUDIT

| id | first Lean root | verdict | what differed |
|---|---|---|---|
| `P9.S9.R09b.L1` | `GlobalTheory.CovHt.GeomBound.geometric_height_bound_at_place` | WRONG | (1) Defines the Hodge shift as $\bar{\omega}=\mathbf{1}_{<p_j}-\mathbf{1}_{\ge p_j}$ instead of $-\mathbf{1}_{\ge p_j}$ (`IsHomogeneousCompIdeal.hodgeWt` / `uPrime_apply`), which subtracts $3r$ on coordinates $<p_j$ and doubles cross-block shifts in $u'$, making $u'$, $\mathrm{vdm}(u')$, $\rho_B(u_1)$, and $\deg'_Z(u_1)$ false. (2) Lists the pointwise theorem `geometric_height_bound_at_place` first instead of the closed statement `GlobalTheory.T.covHt_geom_of_siegel_toroidal_semiAbelian` (or `geom_of_prints_toroidal_deepGood_size`). (3) Uses undefined macro $\clsA_{\mathrm{hyp}}$ instead of $\clsA$, omits Grothendieck deformation (`A.9.7`) and projective/point-separation inputs (`HypothesesX`, `HSCore.Quoted`), and lists $\rho_B(u_1)<1$ inside (iii) (`GeomAt` gets this from `SizeAt`). |
| `P9.S9.R09b.L2` | `GlobalTheory.CovHt.BudgetPf.budgetAt` | DEVIATION | Inherits the wrong $u' = u_1 - 3r\bar{\omega}$ via `R09b.L1`'s $\bar{\omega}$; lists pointwise `budgetAt` first instead of closed `GlobalTheory.T.budget_of_hostN_of_liftWeight_of_size` / `budget_alt`; uses undefined $\clsA_{\mathrm{hyp}}$; writes $\abs{\frac{L'}{L}(1,\chid)}$ without $\re$ (Lean `dlogL D 1` takes `.re`) and $2 d_E M'$ without $\abs{d_E}$. |
| `P9.S9.R09b.L3` | `GlobalTheory.ImageHeightNonneg.imageHeight_nonneg_of_divisor` | EXACT | Statement matches `imageHeight_nonneg_of_divisor` and `height_add_log_nonneg` cleanly (conjugation-invariant Gram frame, totally complex $K$, $\Lambda \ge 1$ via `IsShortGen.one_le`, $\deg_{\mathrm{im}}>0$). Minor proof wording defect only (see below). |
| `P9.S9.R09b.L4` | `GlobalTheory.CovHtCmp.compVol_le_volL_deep` | WRONG | (1) Wrong first Lean root: `compVol_le_volL_deep` only proves Step 1 (`compVol <= volL`), whereas the lemma's conclusion is `GlobalTheory.CovHt.HtTopG.slope_le_height` (listed 5th). (2) Parenthetical statement of the assumed `SelfIntersectionBound` and `SmallSectionsInject` drops essential hypotheses (`K` totally complex, `HasGram`, conjugation-invariance, `W.FG`, `KW=V`, `GenRatios`, `0 < deg_im`, `NoBase`, `L_0` model notation, `[E:\Q]/2>2`, goodness, birationality) and unnecessarily requires $B \ge 1$ instead of $\mathrm{cost}'_B \ge 0$ (`\Lambda \ge 1` also left implicit in `L4`). |
| `P9.S9.R09b` | `SelfIntersectionVolumeEstimates.height_lower_bound_general_alt` | WRONG | (1) In (i) (`heightAt_eq_of_cover`), $\delta'$ in $\delta' \le \deg_Z(u_1) \le \delta'/(1-\rho_B(u_1))$ is unquantified (missing `for some \delta' > 0` from `DegAt`). (2) In (ii) (`height_lower_bound_general_alt`), the statement fails to assume the explicit closed family hypotheses required by Lean (`DeepGoodness`, `SizeCondition` + host/weight-numeric bounds, `CoverDegree`, `FlatDegreeCondition`, `DeepStR`), uses undefined $\clsA_{\mathrm{hyp}}$, and slightly blurs `x > \xF` with `x \ge x_0` and realised-point compatibility (`RowsTAlt`). |
| `P9.S9.R09c` | `GlobalTheory.CovTop.FromComp.core` | DEVIATION | Part (i) (`core`) is EXACT across all 14 parameters, 11 inequalities, and conclusion. Part (ii) (`u_low_of_cover_hyps`) uses undefined $\clsA_{\mathrm{hyp}}$ and places $C_1, C_2$ as if fixed globally before $(\Fam, \CH)$ instead of being the per-$(\Fam,\CH)$ constants produced inside `Closed` before forming $C_U = 2(3C_1+C_2+4)$. |
| `P9.S9.R01.L1` | `GlobalTheory.CovTop.RingStep.ring_of_covering_descent_alt` | DEVIATION | Uses undefined $\clsA_{\mathrm{hyp}}$ instead of $\clsA$; all bounds (`M=4` host-numeric, `391 z_0^2 \le b`, `2\log\abs{d_{F_Y}}/[F_Y:\Q] \le 2b`) match `RingOfCoveringDescent.lean`. |
| `P9.S9.R01` | `GlobalTheory.CovTop.LowCover.lowAt_of_cover` | DEVIATION | Part (i) (`lowAt_of_cover`) is EXACT. Part (ii) (`low_of_cover_hypotheses`) uses undefined $\clsA_{\mathrm{hyp}}$ and phrases $C_D, C_F, C_U$ ambiguously as if fixed globally before $(\Fam, \CH)$ rather than produced per $(\Fam, \CH)$ inside `Closed`. |
| `P9.S9.R10a.L1` | `GlobalTheory.CompanionTheory.Ar.Rec.exists_nonvanishing_of_toroidal` | DEVIATION | Describes `Dom a n` as `(with a(\tau, i) non-increasing in i and n in N)`, omitting the explicit evenness condition `Even n` required by `Dom` (line 192 of `ExistsNonvanishingOfToroidal.lean` witnesses `⟨0, rfl⟩` for `n'=0`); minor symbol overlap `X_0` vs definite macro `\Xdef{0}` (matches `P9_S8_e`). |
| `P9.S9.R10a.L2` | `PositivityTheory.Xj7N.local_unit_map_surjective` | WRONG | Three mathematical errors in (ii) (`weil_height_archimedean_contribution`): (1) real shift $s$ is an unquantified free variable; (2) writes `"model-valuation integrality"` instead of **model-valuation smallness** $\tau\,\mathrm{depth}_v(\lambda)\le v(\phi)$ (`smallL`); (3) writes the Bergman hypothesis at $\sigma$ (an arbitrary embedding) instead of **at every good complex embedding $\sigma'\colon F_Y\hookrightarrow\C$** (`GoodEmb`, needed so it applies at $\mathrm{goodOf}(\sigma)$). Also imposes spurious $1 \le j$ (`j \in \N` in Lean), omits `NoBase` (in `weil_height_archimedean_contribution`'s signature), and lists only `(i)` first. |
| `P9.S9.R10a.L3` | `ChowFormHeightComparison₂.SmallGenerators.fin_small_gen` | WRONG | (1) Wrong first Lean root: `fin_small_gen` is only the valuation comparison (`CdvrPoint.lean:297`), whereas `(i)-(ii)` correspond on-path to `ChowFormHeightComparison₂.height_lower_bound_of_regulator` (+ `regulator_lower_bound`) and `PositivityTheory.Xj7N.weil_height_comparison_of_degree_bound`; moreover `weight_sections_height_estimate` is misattributed (`SmallSectionsInjectiveOfSelfIntersectionBound` calls `regulator_lower_bound` / `height_lower_bound_of_regulator`, while `weight_sections_height_estimate` uses `Hypotheses2` for regularity, not `(ii)`). (2) Inherits `R10a.L2` defects (`1 \le j`, missing `NoBase`) and leaves $s \in \R$ unquantified before `(i)-(ii)`. (3) Proof line 301 gives a factually false explanation for horizontal points (`"reduces directly to generic finiteness"`). |
| `P9.S9.R10a.L4` | `PositivityTheory.Xj7N.small_sections_injective` | DEVIATION | Imposes spurious $1 \le j$ (`j \in \N` in Lean), omits the toroidal non-vanishing prerequisite `R10a.L1` (`NV`, explicit first argument of `small_sections_injective`) as well as `R10a.L2`--`R10a.L3` from its statement/proof preamble, and writes `"small cusp sections"` without naming $\mathrm{smallL}_Z(\lambda; 8i, s)$ explicitly. |
| `P9.S9.R10a.L5` | `ChowFormHeightComparison₂.chow_form_height_comparison` | EXACT | Matches `chow_form_height_comparison` (`SelfIntersectionBound`) in all hypotheses, types, constants, and conclusion. |
| `P9.S9.R10a` | `SelfIntersectionVolumeEstimates.VolumeEstimateHypotheses` | WRONG | (1) Part `(i)` (`SelfIntersectionBound`) drops 5 essential hypotheses (`V` $K$-space, `\Omega/K`, `HasGram Nm` + conjugation-invariance, `W.FG`, `KW=V`, `GenRatios ev`) that are NOT contained in `IsModelOf`, rendering `(i)` false/incomplete as stated. (2) Part `(ii)` (`SmallSectionsInject`) omits `T`, `(e, o)`-goodness of $Y$ (`Y.Good e o`), explicit image-model data `(S_\lambda(Z)_{\mathrm{int}}, \mathrm{Nm}_Z, \mathrm{ev}_Z)` of dimension $d_{\mathrm{Fl}}$, imposes spurious $1 \le j$, and writes `"model-valuation small cusp sections"` (dropping the archimedean Bergman bound in `smallL`). |

---

## Pre-Repair Tallies (across the 14 numbered results; plus rollup over the 4 units)

- **Statement Audit**: `6 WRONG`, `6 DEVIATION`, `2 EXACT` (`wrong_statements_fixed = 6`, with all 6 `DEVIATION` statements also repaired for full compliance).
- **Per-result Verdicts (14 numbered results)**:
  - **Blockers (3)**: `P9.S9.R09b.L1`, `P9.S9.R10a.L2`, `P9.S9.R10a.L3`
  - **Majors (4)**: `P9.S9.R09b.L2`, `P9.S9.R09b.L4`, `P9.S9.R09b`, `P9.S9.R10a`
  - **Minors (6)**: `P9.S9.R09b.L3`, `P9.S9.R09c`, `P9.S9.R01.L1`, `P9.S9.R01`, `P9.S9.R10a.L1`, `P9.S9.R10a.L4` (+ Ledger cleanup in `rem:P9.S9.R10a.ledger`)
  - **Correct (1)**: `P9.S9.R10a.L5`
- **Per-unit Rollup (4 blueprint units)**: `P9.S9.R09b` = **blocker** (L1 blocker, L2/L4/R09b major, L3 minor); `P9.S9.R09c` = **minor**; `P9.S9.R01` = **minor** (L1/R01 minor); `P9.S9.R10a` = **blocker** (L2/L3 blocker, R10a major, L1/L4 minor, L5 correct).
- **Tallies before repair**: `blockers_found = 3`, `majors_found = 4`, `wrong_statements_fixed = 6`.

---

## Completeness, Style Rules (W1--W12, C.1--C.4), and Ledger Audit

1. **File order & labels**: The 4 units appear in exact blueprint file order (`P9.S9.R09b`, `P9.S9.R09c`, `P9.S9.R01`, `P9.S9.R10a`), each with `\label{res:<id>}`, `\Origin{F}`, `\Lean{...}`, and split helper lemmas placed strictly before the unit that uses them.
2. **Notation consistency (W6, C.1, C.2)**:
   - `\clsA_{\mathrm{hyp}}` appears 11 times in `P9_S9_c.tex` and is undefined anywhere in `macros.tex` or the paper. `macros.tex` defines `\clsA` (`\mathfrak{A}`) as the class of families satisfying the standing hypotheses (`FamHyp`), used directly in `P9_S8_h.tex` and `P9_S9_b.tex`. Replace `\clsA_{\mathrm{hyp}}` with `\clsA`.
   - In `R09b.L1` (line 9), `\bar{\omega}` had the wrong definition `\mathbf{1}_{<p_j}-\mathbf{1}_{\ge p_j}`. Keep `\bar{\omega} := -\mathbf{1}_{\ge p_j}` (avoiding any clash with `\eta = \eps_{\mathrm{rk}}` in `R01` proof line 228) and note explicitly that this is the Hodge shift written `\eta` in `P9.S8.R08`--`R24`.
   - Zero Lean identifiers appear in running prose or statements; all 64 `\Lean` names, all 27 `\LeanRef` names, and all 17 Ledger names were checked against the Lean index (`0` missing). All C.1 fixed letters (`x, \eps, b, a, m, k, t, n, f, r, o, q, d, u, u_0, j`) are respected (foundational sections use `E/F/K` as permitted by C.1, `\mathsf{q}` / `\mathsf{k}` / `\mathsf{m}_0` / `N'` avoid collisions, `\bar L_0(s)` cleanly distinguishes model lines).
   - Style W10: British spelling ("normalised", "specialising", "formalized" matches macro/prompt), no em-dashes used as punctuation, complete sentences.
3. **Ledger check (`rem:P9.S9.R10a.ledger`)**:
   - Item `(1)` (`R10a.L2(i)`): genuinely deep real arguments (`NonDomVanish.eq_zero_of_lt`, `VuOnto.tw_of_dec`, `VuOnto.exists_comb`, `extVan_section_has_cusp_form_match`, `vanBd_le_space`, `exists_arc_secZ'`, `ArcCM.known_holds`, `fjZero`). Keep in Ledger.
   - Item `(2)` (`R10a.L3`): **`ChowFormHeightComparison₂.GenericDenseBound.norm_le_of_emb` CAN BE RECONSTRUCTED!** Direct inspection of `FiniteTypeSections.lean:44-132` and `ContinuousAeval.lean:30-153` shows `norm_le_of_emb` and `bound_of_emb` are completely transparent algebraic/limit arguments: Fubini--Study frame matrix transformation (`IsModelOf.fs`) + `R10a.L2(ii)` at generic embeddings `\rho` + passing to a limit `\rho_m \to \xi` (`exists_seq_emb`), leaving only the underlying complex density of generic points of affine `\Q`-varieties (`ratPrimeDense` / `exists_seq_emb`) in Ledger alongside `fin_small_gen`'s CDVR specialisation (`exists_cdvr_point_gen`, `exists_frMap`, `NvalLeOfMul`). Reconstruct `norm_le_of_emb` in `R10a.L3(ii)` and narrow Ledger `(2)` accordingly.
   - Item `(3)` (`R10a.L5`): genuinely deep Arakelov-geometric arguments (`t_xgz_height_r_vol_up_model_mat`, `gen_all`, `exists_isCl_isProjOver`, `chowFormHeight_of_arch`, `isometric_fs`). Keep in Ledger.

---

## Per-Unit & Per-Result Findings, Lean Evidence, and Exact Fixes

### Unit 1: `P9.S9.R09b` (Helpers `L1`--`L4` and Proposition `R09b`)

#### `P9.S9.R09b.L1` — Verdict: **blocker** (Statement: **WRONG**)
- **Lean Evidence**:
  - **PROOF-READ**: `GlobalTheory.CompHt.uPrime_apply` (`IsHomogeneousCompIdeal.lean:109-119`), `GlobalTheory.CovHt.GeomBound.geometric_height_bound_at_place` (`HodgeBundleWeights/GeometricOfHyp.lean:19-57`), `geom_of_prints_toroidal_deepGood_size`, `GlobalTheory.T.covHt_geom_of_siegel_toroidal_semiAbelian` (`ThirdPlaceSeries/GeometricOfHyp.lean:22-45`), `GlobalTheory.CompHt.delPrime_eq` (`IsHomogeneousCompIdeal.lean:238-242`).
  - **STATEMENT-READ**: `GlobalTheory.CovHt.GeomAt` (`BudgetAt.lean:28-30`), `GlobalTheory.QuoWt.atPoint` (`WeightParameterStrictAntitone.lean:69-142`), `GlobalTheory.DegTop.compDeg_le`, `GlobalTheory.T.covering_domain_lattice_regularity`, `GlobalTheory.T.birOn_wtOf_of_consecutive_gap_bound`, `GlobalTheory.T.proportionality_principle_compactification`.
- **Defects**:
  1. Line 9 writes $\bar{\omega}=\mathbf{1}_{<p_j}-\mathbf{1}_{\ge p_j}$, whereas `uPrime Dw u = u - (3r) • hodgeWt Dw` with `hodgeWt Dw = barWt (Psi H) r p_j` equals $0$ on $i<p_j$ and $-1$ on $i\ge p_j$ (`IsHomogeneousCompIdeal.lean:113-116`), so $u'_{\tau,\alpha} = u_{1,\tau,\alpha}$ for $\alpha<p_j$ and $u_{1,\tau,\alpha}+3r$ for $\alpha\ge p_j$. With $\mathbf{1}_{<p_j}-\mathbf{1}_{\ge p_j}$, cross-block gaps drop by $6r$ instead of $3r$, invalidating $\mathrm{vdm}(u')$, $\rho_B(u_1)$, and $\deg'_Z(u_1)$.
  2. First Lean root (line 16) is pointwise `geometric_height_bound_at_place` rather than closed `GlobalTheory.T.covHt_geom_of_siegel_toroidal_semiAbelian` (or `geom_of_prints_toroidal_deepGood_size`).
  3. Line 5 uses undefined $\clsA_{\mathrm{hyp}}$ instead of $\clsA$, and omits Grothendieck deformation (`A.9.7`) and the projective/separating/Chow-height inputs (`HypothesesX`, `HSCore.Quoted`) required by `covHt_geom_of_siegel_toroidal_semiAbelian`; proof line 21 can also explicitly cite `SizeAt` for $\rho_B(u_1)<1$.
- **Exact Fix**: Change $\bar{\omega}=\mathbf{1}_{<p_j}-\mathbf{1}_{\ge p_j}$ to $\bar{\omega}=-\mathbf{1}_{\ge p_j}$ (stating both coordinates and noting it is written $\eta$ in `P9.S8.R08`--`R24`); add Grothendieck deformation (`\cref{res:A.9.7}`) and size/deep-goodness conditions (`\cref{res:P9.S8.R08,res:P9.S8.R17a}`) and projective/point-separation inputs (`\cref{res:P9.S8.R11}`); replace $\clsA_{\mathrm{hyp}}$ by $\clsA$; reorder `\Lean` to list `GlobalTheory.T.covHt_geom_of_siegel_toroidal_semiAbelian` first.

#### `P9.S9.R09b.L2` — Verdict: **major** (Statement: **DEVIATION**)
- **Lean Evidence**:
  - **PROOF-READ**: `GlobalTheory.CovHt.BudgetPf.budgetAt`, `sizes`, `few_bad`, `log_rd`, `ell_le`, `htCost_le`, `pp_bounds` (`BudgetOfSizeAndWeight.lean:20-314`), `budget_alt` (`BudgetAltAlt.lean:18-22`), `GlobalTheory.T.budget_of_hostN_of_liftWeight_of_size` (`BudgetStatement.lean:12-13`), `Formalism.BasicNotions.dlogL` (`DataParams₂.lean:69-72`), `Formalism.BasicNotions.Scale.w''` (`DataParams₂.lean:37-38`), `GlobalTheory.CovHt.BudgetAt`, `errX`, `bndB`, `htCost`, `ell` (`SemiposAtOfPositive.lean:86-106`; `BudgetAt.lean:36-41`).
  - **STATEMENT-READ**: `GlobalTheory.MeanTop.DividedSlope.g_pos`, `GlobalTheory.MeanTop.spread_le_at`.
- **Defects**:
  1. Line 29 inherits $u' = u_1 - 3r\bar{\omega}$ with wrong $\bar{\omega}$ from `R09b.L1`.
  2. First Lean root (line 37) is pointwise `budgetAt` rather than the closed theorem `GlobalTheory.T.budget_of_hostN_of_liftWeight_of_size` (`budget_alt`), whereas the statement asserts `"holds closed on ... with explicit constant C_{\mathrm{bud}} = 83400"`.
  3. Uses undefined $\clsA_{\mathrm{hyp}}$; line 29 writes $\abs{\frac{L'}{L}(1,\chid)}$ instead of $\abs{\re\frac{L'}{L}(1,\chid)}$ (`dlogL D 1`); line 34 writes $2d_E M'$ instead of $2\abs{d_E}M'$.
- **Exact Fix**: Replace $\clsA_{\mathrm{hyp}}$ by $\clsA$, write $\re\LdL{\chid}$ in $\ell_D$ and $2\abs{d_E}M'$ in $S_B$, note in proof why $\abs{\log\Om}\le 3\Lx$ yields $\abs{\re\LdL{\chid}}\le 7\Lx$ and hence $\ell_D\le 9\Lx$ (matching `BudgetOfSizeAndWeight.lean:56-69`), and reorder `\Lean` so `GlobalTheory.T.budget_of_hostN_of_liftWeight_of_size` comes first.

#### `P9.S9.R09b.L3` — Verdict: **minor** (Statement: **EXACT**)
- **Lean Evidence**:
  - **PROOF-READ**: `GlobalTheory.ImageHeightNonneg.imageHeight_nonneg_of_divisor` (`ImageHeightNonnegOfDivisor.lean:11-12`), `imageHeight_add_log_nonneg`, `IsImageHeight.neg_log_le` (`ImageHeightAddLogNonneg.lean:16-53`), `GlobalTheory.CovHt.HtTopG.height_add_log_nonneg` (`HeightAddLogNonneg.lean:18-28`), `GlobalTheory.CompHt.exists_isFrame` (`IsHomogeneousCompIdeal.lean:30-71`), `isImageHeight_imageHeight` (`AevalEqZeroOfMemConeIdeal.lean:245-249`), `GlobalTheory.ImageHeightUnique.formHeight_linSubst` (`IsImageHeightUnique.lean:403-442`), `GlobalTheory.FormHtLower.formHeight_ge` (`MeasurePreservingRotBlock.lean:401-410`).
- **Defects**: Proof line 62 states `"so their finite-place Gauss norms agree by integral unimodular base change"`, which is inaccurate when $\mathsf{q} \neq N = \dim_K V$: in `formHeight_linSubst`, $M_w$ is $N \times \mathsf{q}$ (not square), and equality of finite-place Gauss norms holds because $M_w$ and $w'$ both generate $L$ over $\cO_K$, yielding two-sided $\cO_K$-integral factorisations $M_w = w' U$ and $w' = M_w U'$ (`exists_integral_matrix_toMatrix_mul_eq_of_isFrame`) rather than a square unimodular change of basis. Also line 66 can note $F_Y$ is totally complex (`conj_comp_ne`) and $\mathrm{Nm}_Z$ is conjugation-invariant (`petOn_conj`).
- **Exact Fix**: Correct the Gauss-norm invariance sentence in line 62 to describe two-sided $\cO_K$-integral transition matrices between generating families for the same lattice $L$, and note total complexity of $F_Y$ and conjugation-invariance in line 66.

#### `P9.S9.R09b.L4` — Verdict: **major** (Statement: **WRONG**)
- **Lean Evidence**:
  - **PROOF-READ**: `GlobalTheory.CovHt.HtTopG.slope_le_height` (`HeightAddLogNonneg.lean:29-65`), `GlobalTheory.CovHtCmp.compVol_le_volL`, `compVol_le_volL_deep` (`WeightAbsEntrySumNonneg.lean:223-264`), `SelfIntersectionVolumeEstimates.VolUpG.volume_line_bundle_le` (`VolumeLineBundleLe.lean:11-23`), `SelfIntersectionVolumeEstimates.ImageNefG.exists_nef_model_of_image` (`ExistsNefModelOfImage.lean:13-41`), `GlobalTheory.T.image_admits_model` (`ExistsModelOfImage.lean:120-121`), `SelfIntersectionVolumeEstimates.VolumeEstimateHypotheses` (`VolumeEstimateHypotheses.lean:9-11`), `GlobalTheory.CompHt.countVol` (`AevalEqZeroOfMemConeIdeal.lean:384-386`).
  - **STATEMENT-READ**: `GlobalTheory.CovHtCmp.exists_scalar`, `GlobalTheory.T.isNef_shifted_fubiniStudy_of_short_generators`, `GlobalTheory.T.countingVolume_le_selfIntersection_nefHermitianBundle`.
- **Defects**:
  1. First Lean root (line 76) is `compVol_le_volL_deep` (Step 1 only); under W1 it must be `GlobalTheory.CovHt.HtTopG.slope_le_height`.
  2. Line 71 states the assumed `SelfIntersectionBound` and `SmallSectionsInject` informally in parentheses, dropping essential hypotheses (`K` totally complex, `V`, `\Omega/K`, `HasGram` + conjugation-invariance, `W.FG`, `KW=V`, `GenRatios`, `0 < deg_im`, `IsModelOf` for self-intersection; `[E:\Q]/2>2`, `T`, `j \in \N`, `(e,o)`-goodness, goodness, birationality, `NoBase`, `deg_Z(\lambda)>0`, model $(X,p_{\mathrm{mod}},L_0,\iota_X,s_0)$ for small-section injection, writing `\bar L(s)` before `L_0` is introduced), leaves $\Lambda \ge 1$ implicit, and unnecessarily assumes $B \ge 1$ (`slope_le_height` only needs $\mathrm{cost}'_B \ge 0$, which holds for every $B \in \R$).
  3. Proof line 79 writes `8\,\mathrm{depth}_v(u_1) \le v(\theta) + 8e_\lambda` without the side condition `"whenever some w \in S_{u_1}(Z)_{\mathrm{int}} satisfies v(w) < \infty"` (`FinBd`, satisfied whenever `v(\phi) < \infty` by `NoBase` from `R16`).
- **Exact Fix**: Make `GlobalTheory.CovHt.HtTopG.slope_le_height` first on `\Lean`; state the assumed `SelfIntersectionBound` and `SmallSectionsInject` hypotheses completely and accurately using `(X,p_{\mathrm{mod}},L_0,\iota_X,s_0)` and `\bar L_0(s)`; add `\Lambda \ge 1` and relax `B \ge 1` to `B \in \R` with `\mathrm{cost}'_B \ge 0`; add the `v(w)<\infty` / `NoBase` qualification in proof line 79.

#### `P9.S9.R09b` — Verdict: **major** (Statement: **WRONG**)
- **Lean Evidence**:
  - **PROOF-READ**: `SelfIntersectionVolumeEstimates.height_lower_bound_general_alt` (`ThirdPlaceSeries/HeightLowerBoundGeneral.lean:21-22`), `GlobalTheory.CovHt.HtTopG.heightAt_eq_of_cover` (`HeightAddLogNonneg.lean:66-106`), `height_of_meanAll_bound` (`HeightOfSteps.lean:19-38`), `GlobalTheory.CovTop.HeightAt`, `DegAt`, `zed` (`CovolXOfCovol.lean:44-45, 140-152`).
- **Defects**:
  1. In (i) (line 96), `\delta' \le \deg_Z(u_1) \le \delta'/(1-\rho_B(u_1))` leaves `\delta'` unquantified (`∃ \delta' > 0` in `DegAt`).
  2. In (ii) (line 103), `height_lower_bound_general_alt` explicitly assumes `DeepGoodness`, `SizeCondition` (plus host/weight-numeric bounds used by `R09b.L2`), `CoverDegree`, `FlatDegreeCondition`, and `DeepStR` (`R06`), none of which are assumed in `(ii)`'s statement; also uses undefined $\clsA_{\mathrm{hyp}}$ instead of $\clsA$, and should make explicit `x > \xF`, `x \ge x_0`, `\iota \in I(x)`, and compatible realised points (`RowsTAlt`).
  3. Proof line 117 omits `FlatDegreeCondition` (`\cref{res:P9.S7.R15}`) and `ReferenceWeight` among the closed conditions assembled internally by `height_lower_bound_general_alt`.
- **Exact Fix**: Quantify `"for some \delta' > 0"` in (i); add the closed family hypotheses (`\cref{res:P9.S8.R06,res:P9.S8.R08,res:P9.S8.R11,res:P9.S8.R17a,res:P9.S7.R15}`) and replace $\clsA_{\mathrm{hyp}}$ by $\clsA$ in (ii), clarifying `x > \xF`, `x \ge x_0`, `\iota \in I(x)`, and compatible points; update proof line 117 accordingly.

---

### Unit 2: `P9.S9.R09c`

#### `P9.S9.R09c` — Verdict: **minor** (Statement: **DEVIATION**)
- **Lean Evidence**:
  - **PROOF-READ**: `GlobalTheory.CovTop.FromComp.core`, `atPoint` (`UniformLowerBoundOfSums.lean:15-60`), `u_low_of_cover_hyps` (`ULowOf.lean:16-24`), `GlobalTheory.CovTop.UAt`, `ShareAt`, `DegAt`, `SumAt` (`CovolXOfCovol.lean:138-159`). (Plus algebraic verification of `core` matching lines 145--181.)
- **Defects**:
  1. Part (i) (`core`) is completely exact; in proof lines 163--164, adding a parenthetical noting `3 D_{\mathrm{Fl}} + 4 = 3(D_{\mathrm{Fl}}+1) + 1` makes the `|h_c|` cancellation transparent.
  2. Part (ii) (`u_low_of_cover_hyps`) uses undefined $\clsA_{\mathrm{hyp}}$ instead of $\clsA$, and places $C_1, C_2$ as if globally fixed before $(\Fam, \CH)$ rather than being the per-$(\Fam, \CH)$ constants returned by `HeightCondition` (`R09b`) and `CoverHeightSum` (`R09a`).
- **Exact Fix**: Replace $\clsA_{\mathrm{hyp}}$ by $\clsA$, state explicitly that for each small `\eps`, large `\Fam\in\clsA`, and `\CH\in\R`, `C_1\ge 0` and `C_2\ge 0` are the constants provided for `(\Fam,\CH)` by `R09b` and `R09a` yielding `C_U := 2(3C_1+C_2+4)`, and clarify `3 D_{\mathrm{Fl}}+4 = 3(D_{\mathrm{Fl}}+1)+1` in the proof of (i).

---

### Unit 3: `P9.S9.R01` (Helper `L1` and Theorem `R01`)

#### `P9.S9.R01.L1` — Verdict: **minor** (Statement: **DEVIATION**)
- **Lean Evidence**:
  - **PROOF-READ**: `GlobalTheory.CovTop.RingStep.ring_of_covering_descent_alt`, `GlobalTheory.T.covering_ring_of_prints_gram_deepGood` (`RingOfCoveringDescent.lean:15-62`), `GlobalTheory.CovTop.RingAt` (`CovolXOfCovol.lean:116-118`).
- **Defects**: Uses undefined $\clsA_{\mathrm{hyp}}$ instead of $\clsA$; line 188 writes `\slope(B_Y)` without clarifying it means the normalised squared slope `\slope(\norm{\cdot}_Y, B_Y)` as in `R10b`(c) and `R01`.
- **Exact Fix**: Replace $\clsA_{\mathrm{hyp}}$ by $\clsA$ and note `\slope(B_Y) = \slope(\norm{\cdot}_Y, B_Y)`.

#### `P9.S9.R01` — Verdict: **minor** (Statement: **DEVIATION**)
- **Lean Evidence**:
  - **PROOF-READ**: `GlobalTheory.CovTop.LowCover.lowAt_of_cover`, `numeric` (`LowerBoundOfAllEstimates.lean:18-106`), `low_of_cover_hypotheses` (`LowOfCoverHypotheses.lean:16-33`), `GlobalTheory.CovTop.LowAt`, `SizeAt`, `MapsAt`, `RkAt`, `GminAt`, `FlatAt`, `UAt` (`CovolXOfCovol.lean:75-139`).
- **Defects**: Part (i) is exact; Part (ii) uses undefined $\clsA_{\mathrm{hyp}}$ instead of $\clsA$ and places `C_D, C_F, C_U` ambiguously as if globally fixed before `(\Fam, \CH)` instead of being produced per `(\Fam, \CH)` inside `Closed` (`LowOfCoverHypotheses.lean:19-22`, where also `C_D \in \R` need not satisfy `0 \le C_D` in Lean though `R04` provides `C_D \ge 0`).
- **Exact Fix**: Replace $\clsA_{\mathrm{hyp}}$ by $\clsA$ and state that `C_D, C_F, C_U` are the constants provided for `(\Fam, \CH)` by `R04`, `R22`, `R09c`, yielding `C_{\mathrm{low}} := \max(C_D, 2(C_F+C_U)+9)`.

---

### Unit 4: `P9.S9.R10a` (Helpers `L1`--`L5`, Proposition `R10a`, and `Remark [Ledger]`)

#### `P9.S9.R10a.L1` — Verdict: **minor** (Statement: **DEVIATION**)
- **Lean Evidence**:
  - **PROOF-READ**: `GlobalTheory.CompanionTheory.Ar.Rec.exists_nonvanishing_of_toroidal` (`ExistsNonvanishingOfToroidal.lean:114-215`), `eventually_sec_of_ample_add` (`47-64`).
- **Defects**: Line 249 omits the evenness condition on `\mathsf{n}` (`Dom` requires `a(\tau,i)` non-increasing in `i` AND `\mathsf{n}` even, evidenced by `⟨0, rfl⟩` in line 192 of `ExistsNonvanishingOfToroidal.lean`); proof line 254 writes `w = (1,\dots,1)` without noting `w` and `e_0` both take `0` at the central component `none` (used in `ex(a',0) = N'\tau_0`, line 197), and calls the boundary both `B` and `\mathrm{BD}`.
- **Exact Fix**: Add `\mathsf{n}\in 2\N` (`even`) in line 249, clarify central exponent `0` of `w` and `e_0` in line 254, and harmonise `B = \mathrm{BD}`.

#### `P9.S9.R10a.L2` — Verdict: **blocker** (Statement: **WRONG**)
- **Lean Evidence**:
  - **PROOF-READ**: `PositivityTheory.Xj7N.local_unit_map_surjective` (`LocalUnitMapSurjective.lean:8-35`), `weil_height_archimedean_contribution` (`WeilHeightArchimedeanContribution.lean:26-51`), `norm_small_le`, `norm_genVal_le` (`NormGenValLe.lean:46-127`), `GlobalTheory.CovHt.smallL` (`SemiposAtOfPositive.lean:41-45`), `GlobalTheory.T.extVan_section_has_cusp_form_match`.
  - **STATEMENT-READ**: `PositivityTheory.Xj7N.fac_nsmul`, `GlobalTheory.Reg.genFrEx_and_genFromTest`.
- **Defects**:
  1. Real variable `s` in (ii) (line 264: `e^{2\tau s}`, `e^{\tau s}`) is never quantified.
  2. Finite-place condition in (ii) is written `"satisfying model-valuation integrality"` (`0 \le v(\phi)`), whereas `smallL` requires **model-valuation smallness** `\tau\,\mathrm{depth}_v(\lambda) \le v(\phi)` for every model valuation `v` over every height-one prime of `\cO_{F_Y}`!
  3. Archimedean Bergman condition in (ii) is stated at `\sigma` (an arbitrary embedding `\sigma\colon F_Y\hookrightarrow\C` beneath `\rho`), whereas `smallL` / `norm_small_le` (`NormGenValLe.lean:87, 108`) assumes the bound **at every good complex embedding `\sigma'\colon F_Y\hookrightarrow\C`** so that it holds at `\sigma_0 := \mathrm{goodOf}(\sigma)`.
  4. Spurious `1 \le j` hypothesis (`j \in \N` in Lean); `NoBase` (`S_\lambda(Z)` has no base locus on model valuations) is an explicit parameter of `weil_height_archimedean_contribution` (though unused in its body) and is omitted in line 261.
- **Exact Fix**: Replace `1 \le j` with `j \in \N`; add the no-base-locus hypothesis (`NoBase`) to the preamble (noting in the proof it is only carried to match `weil_height_archimedean_contribution`); quantify `s \in \R` in (ii); replace `"model-valuation integrality"` with `"model-valuation smallness \tau\,\mathrm{depth}_v(\lambda) \le v(\phi)"`; replace `\sigma` in the Bergman bound hypothesis of (ii) with `"every good complex embedding \sigma' : F_Y \hookrightarrow \C"` (i.e. `\phi \in \mathrm{smallL}_Z(\lambda; \tau, s)`). Clarify in proof (ii) why `norm_small_le` pairs `\sigma_0 = \mathrm{goodOf}(\sigma)` with `petOn_conj` and `A_\sigma`.

#### `P9.S9.R10a.L3` — Verdict: **blocker** (Statement: **WRONG**)
- **Lean Evidence**:
  - **PROOF-READ**: `PositivityTheory.Xj7N.Inj.small_sections_injective_of_self_intersection_bound` (`SmallSectionsInjectiveOfSelfIntersectionBound.lean:20-74`), `ChowFormHeightComparison₂.height_lower_bound_of_regulator` (`HeightLowerBoundOfRegulator.lean:13-19`), `ChowFormHeightComparison₂.regulator_lower_bound`, `regulator_bound_all` (`RegulatorLowerBound.lean:11-19`), `weight_sections_cdvr_estimate` (`WeightSectionsCdvrEstimate.lean:80-185`), `weight_sections_height_estimate`, `reg_of_val`, `reg_all` (`WeightSectionsHeightEstimate.lean:17-62`), `exists_refine`, `mem_of_forall_valuationSubring` (`MemOfForallValuationSubring.lean:7-70`), `PositivityTheory.Xj7N.weil_height_comparison_of_degree_bound` (`WeilHeightComparisonOfDegreeBound.lean:11-15`), `ChowFormHeightComparison₂.GenericDenseBound.norm_le_of_emb` (`FiniteTypeSections.lean:44-132`), `bound_of_emb`, `exists_seq_emb`, `generic_dense` (`ContinuousAeval.lean:30-153`).
  - **STATEMENT-READ**: `ChowFormHeightComparison₂.SmallGenerators.fin_small_gen` (`CdvrPoint.lean:297-305`), `exists_cdvr_point_gen`, `exists_frMap`.
- **Defects**:
  1. **Wrong first Lean root**: `fin_small_gen` is only the valuation comparison lemma, not (i)--(ii). On-path `SmallSectionsInjectiveOfSelfIntersectionBound` proves (i) via `ChowFormHeightComparison₂.height_lower_bound_of_regulator` and `ChowFormHeightComparison₂.regulator_lower_bound` (`regulator_bound_all`) and (ii) via `PositivityTheory.Xj7N.weil_height_comparison_of_degree_bound` (`norm_le_of_emb`, `bound_of_emb`). `weight_sections_height_estimate` uses `Hypotheses2` to prove `RegAt`, NOT the complex norm bound `(ii)`.
  2. Inherits `R10a.L2` defects (`1 \le j`, missing `NoBase` — now fixed via `R10a.L2`), leaves `s \in \R` unquantified (`"at shift s \in \R"` without `"let s \in \R"`), and uses `"small lattice"` without clarifying `smallL_Z(\lambda; 8i, s)`.
  3. **False proof explanation in (i) (line 301)**: writes `"If (p_{\mathrm{mod}}(y_0)) = (0) (horizontal point), regularity reduces directly to generic finiteness"`. In fact, `regulator_bound_all` (`WeightSectionsHeightEstimate.reg_of_val`) treats ALL `y_0 \in U_\alpha` uniformly by refining `O \cap \Omega(Z)` via `exists_refine` to a smaller valuation subring `O' \le O \cap \Omega(Z)` strictly `< 1` on a height-one prime `\mathfrak{l}` containing `\{a \in \cO_{F_Y} : \nu_{O\cap\Omega(Z)}(a) < 1\}`, so `fin_small_gen` applies uniformly to horizontal points too (never `"generic finiteness"`!). Also line 303 omits why `v(w_{\beta_0}) = \mathrm{depth}_v(\lambda)` (`\nu(y_\beta) \le 1` forces `v(w_{\beta_0}) \le v(w_\beta)` for every generator).
  4. **Unnecessary Ledger delegation in (ii) (line 305)**: `norm_le_of_emb` and `bound_of_emb` can be reconstructed cleanly down to `ratPrimeDense` (`exists_seq_emb`).
- **Exact Fix**: Quantify `s \in \R` and cite `smallL_Z(\lambda; 8i, s)`; update `\Lean` to list `ChowFormHeightComparison₂.height_lower_bound_of_regulator, ChowFormHeightComparison₂.regulator_lower_bound, PositivityTheory.Xj7N.weil_height_comparison_of_degree_bound` first (plus `regulator_bound_all`, `bound_of_emb`, `fin_small_gen`, etc.); replace the false horizontal-point claim in line 301 with the actual `mem_of_forall_valuationSubring` + `exists_refine` argument (using `\LeanRef`); explain `v(w_{\beta_0}) = \mathrm{depth}_v(\lambda)` in line 303; reconstruct `(ii)` via `norm_le_of_emb` and `bound_of_emb` down to generic complex-point density (`ratPrimeDense`).

#### `P9.S9.R10a.L4` — Verdict: **minor** (Statement: **DEVIATION**)
- **Lean Evidence**:
  - **PROOF-READ**: `PositivityTheory.Xj7N.small_sections_injective` (`SmallSectionsInjective.lean:13-14`), `small_sections_injective_of_self_intersection_bound` (`SmallSectionsInjectiveOfSelfIntersectionBound.lean:20-74`), `exists_rat_small`, `eq_zero_of_genVal'` (`InjectivityWeightSectionsOf.lean:27-86`), `SelfIntersectionVolumeEstimates.SmallSectionsInject` (`VolumeEstimateHypotheses.lean:10`).
- **Defects**: Spurious `1 \le j` (`j \in \N` in Lean); fails to cite `R10a.L1` (`NV`, explicit hypothesis of `small_sections_injective`) or `R10a.L2`--`R10a.L3` in preamble/proof; should write `\mathrm{smallL}_Z(\lambda; 8i, s)` for `"small cusp sections"`.
- **Exact Fix**: Cite `\cref{res:P9.S9.R10a.L1}` in preamble and proof; replace `1 \le j` with `j \in \N`; name `\mathrm{smallL}_Z(\lambda; 8i, s)` explicitly.

#### `P9.S9.R10a.L5` — Verdict: **correct** (Statement: **EXACT**)
- **Lean Evidence**:
  - **PROOF-READ**: `ChowFormHeightComparison₂.chow_form_height_comparison`, `chow_form_height_bound` (`ChowFormHeightComparison.lean:9-12`), `PositivityTheory.UnitarySelfGeneration.weil_height_inequality` (`WeilHeightInequality.lean:10-31`), `height_bound_of_chowFormHeight` (`HeightBoundOfHyp.lean:14-35`), `volume_le_self_intersection` (`VolumeLeSelfIntersection.lean:9-65`), `GlobalTheory.ImageHeightUnique.imageHeight_eq` (`IsImageHeightUnique.lean:478-483`), `SelfIntersectionVolumeEstimates.SelfIntersectionBound`.
  - **STATEMENT-READ**: `formHeight_smul`, `t_xgz_height_r_vol_up_model_mat`, `gen_all`, `exists_isCl_isProjOver`, `chowFormHeight_of_arch`, `isometric_fs`.
- **Defects**: None. Statement, proof structure, `\Lean` line, `\LeanRef`s, and Ledger `(3)` items are all accurate.
- **Exact Fix**: No fix needed.

#### `P9.S9.R10a` — Verdict: **major** (Statement: **WRONG**)
- **Lean Evidence**:
  - **PROOF-READ**: `SelfIntersectionVolumeEstimates.VolumeEstimateHypotheses`, `SelfIntersectionBound`, `SmallSectionsInject` (`VolumeEstimateHypotheses.lean:9-11`), `GlobalTheory.ImageModel.IsModelOf` (`IsModelOf.lean:21-44`), `PositivityTheory.Xj7N.small_sections_injective`.
- **Defects**:
  1. Part `(i)` (`SelfIntersectionBound`) omits `V`, `\Omega/K`, `HasGram \mathrm{Nm}`, conjugation-invariance of `\mathrm{Nm}`, `W.FG`, `KW = V`, and `GenRatios ev` (`\mathrm{ev}` ratio-generating over `K`), none of which are implied by `IsModelOf`.
  2. Part `(ii)` (`SmallSectionsInject`) omits `T` core datum, `(e, o)`-goodness of `Y` (`Y.Good e o`), explicit image-model triple `(S_\lambda(Z)_{\mathrm{int}}, \mathrm{Nm}_Z, \mathrm{ev}_Z)` of relative dimension `d_{\mathrm{Fl}}`, imposes spurious `1 \le j` (`j \in \N` in Lean), and says `"model-valuation small cusp sections"` instead of `smallL_Z(\lambda; 8i, s)` (which also includes the archimedean Bergman bound at shift `s`).
- **Exact Fix**: Restore all explicit hypotheses of `SelfIntersectionBound` in `(i)` and of `SmallSectionsInject` in `(ii)` (removing `1 \le j`, adding `T`, `(e,o)`-goodness, model target `(S_\lambda(Z)_{\mathrm{int}}, \mathrm{Nm}_Z, \mathrm{ev}_Z)`, and specifying `\mathrm{smallL}_Z(\lambda; 8i, s)`). Update `rem:P9.S9.R10a.ledger(2)` so `norm_le_of_emb` is no longer listed as unreconstructed while `ratPrimeDense` / `exists_seq_emb` is recorded cleanly.
