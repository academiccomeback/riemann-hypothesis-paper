# Pass 2 Referee Report: `P7_S5_e` (unit `P7.S5.R19`, local models for twisted tuples)

Independent Pass 2 Referee review of `E:/Riemann Hypothesis/paper/tex/sections/P7_S5_e.tex` against the Lean 4 formalization.

## STATEMENT AUDIT

| Label | Status (Pre-repair) | Status (Post-repair) | First Lean Root | Notes |
|---|---|---|---|---|
| `res:P7.S5.R19.D2`~(c) | DEVIATION (minor) | EXACT | `GlobalTheory.TwV.Joint.At` (`PairOK`, `MoveTie`, `AwayTie`, `ScalGLt`, `KapLawLt`, `LawInLt`, `XiEx`, `FData`, `scal0`, `scalG`, `expG`, `xiM`) | Unfolded `FData`, `PairOK`, `MoveTie`, `AwayTie`, `ScalGLt`, `KapLawLt`, `LawInLt`, `XiEx`, `scal0`, `scalG`, `expG`, `xiM`. **Repaired**: `(Xi)` omitted the codomain $\C_p[[z_\zeta:\zeta\in\mathrm{ZA}_j]]$ of $\Xi_{v,j,\alpha}$ (`XiTy` in `XiOfSpec.lean:17`); added explicitly. |
| `res:P7.S5.R19.L13` | EXACT | EXACT | `GlobalTheory.T.trueColumn_exists_chainCharts_kernelData_forms`, `GlobalTheory.T.jointsAtSplitUnramifiedPlaces_of_chainCharts` | Checked against `jIn_nonempty_true` and `jointsAt_of_jIn`. |
| `res:P7.S5.R19.L2` | EXACT | EXACT | `GlobalTheory.Svd.jointsAt_all_std` | Statement unchanged; Step 3 updated to cite `L13`. |
| `res:P7.S5.R19.L14` | EXACT | EXACT | `GlobalTheory.T.adelicChainDatum_characterLaws_jointKernel` | Checked against `UnderTie`, `AdLawAt` (`ExistsMidLevIff.lean:584-632`), `adLawAt_xiAd`. |
| `res:P7.S5.R19.L5` | EXACT | EXACT | `GlobalTheory.T.jointData_at_p_and_adelicDatum_nonempty` | Statement unchanged; (iv) updated to cite `L14`. |
| `res:P7.S5.R19.L15` | EXACT | EXACT | `GlobalTheory.T.kernelSite_latticeTuplePairs_admissible`, `GlobalTheory.T.kernelSite_seriesScalar_pow_integral` | `(a)` matches `AllSites (... Dict → Pair)`; `(b)` adds `(Pos)` and `(Pair)` (both hold under `(Dict)` by `L6`~(2) and `L15`~(a)). |
| `res:P7.S5.R19.L16` | EXACT | EXACT | `GlobalTheory.T.kernelSite_arithmeticGroup_moves_frames` | Matches `AllSites (... Dict → Move)` (with `(Pos)`, `(Pair)` added in statement). |
| `res:P7.S5.R19.L17` | EXACT | EXACT | `GlobalTheory.T.kernelSite_series_independent_away_from_place_over_p` | Matches `AllSites (... Dict → Away)` (with `(Pos)`, `(Pair)` added in statement). |
| `res:P7.S5.R19.L18` | EXACT | EXACT | `GlobalTheory.T.kernelSite_law_and_fixedCoordinateStabiliserLaw` | Matches `S.Pair → S.Pos → S.Move → S.Away → S.Law ∧ LawInLt ∧ XiIn`. |
| `res:P7.S5.R19.L19` | EXACT | EXACT | `GlobalTheory.T.kernelSite_frameValues_all_steps_lt_m` | Matches `J.Dict → S.Pair → S.Pos → S.Law → ∀ j < D.R.m, S.Del j`. |
| `res:P7.S5.R19.L6` | EXACT | EXACT | `GlobalTheory.TwV.admissible_at_each_site` | Statement unchanged; proofs of (2), (4), (5) updated to cite `L15`–`L19`. |
| `res:P7.S5.R19.L20` | DEVIATION (major) | EXACT | `Formalism.L2.KerInert.KGLt.first_kernel_law_global_small` (`TranslatesOfInertKernelAtPlace`) | **Repaired**: (1) added missing embedding $\iota_E\colon K_G\to\C_p$ (`E : CEmbC X.G`), which is required by `TranslatesOfInertKernelAtPlace` to form `LamPosG` and the pending theta data; (2) changed "pending theta family of $\mathfrak X$" to "pending theta data formed from these data"; (3) corrected `(K1)` reference from `D3` to `D2`~(c). |
| `res:P7.S5.R19.L21` | EXACT | EXACT | `Formalism.L2.KerInert.admissible_second_inert` (and `admissible_third_instance`, `admissible_fourth_instance`, `invariance_iff_additive_maps_exist`, `admissible_stabilizer_of_law`, `up_down_adjoint`, `admissible_all_levels`, `admissible_eleventh_inert`) | Checked each clause's Lean signature against the premises of `(AE2)` in `D3`. |
| `res:P7.S5.R19.L22` | EXACT | EXACT | `Formalism.L2.PairingIndexBounds.Ent.pending_tuple_admissible` | Checked `LatticeShapeMiddleHolds.lean:21-28`; "formed ... as in `(AE2)`" supplies `E : CEmbC X.G`, `pos`, `F`, `hLT`, `D`. |
| `res:P7.S5.R19.L11` | EXACT | EXACT | `GlobalTheory.TwV.Lt.inert_theta_admissibility_of_complex_multiplication` | Statement unchanged; proof updated to invoke `L20`–`L22`. |
| `res:P7.S5.R19.L23` | DEVIATION (major) | EXACT | `GlobalTheory.T.lowAt_of_placeCofactorValuationLowerBound` (with `lowBound_of_series_bound_one_place`, `coeff_applyD_PIv_of_KvalGe`) | **Repaired**: Lean's `hnu` requires `(((nu s).rowLen r : ℕ) : ℤ) = X.nuv v (j + 1) (toFin s) (r + 1)` without truncating negative values of `X.nuv`. Replaced "(with the truncated-to-0 convention when $\iota_2\ge\mathsf N_{i+1}$ or $\nu_{v,i+1}(\bar s,\iota_2+1)<0$)" with "for $\iota_2<\mathsf N_{i+1}$ (in particular $\nu_{v,i+1}(\bar s,\iota_2+1)\ge0$) and $0$ for $\iota_2\ge\mathsf N_{i+1}$". |
| `res:P7.S5.R19.L24` | EXACT | EXACT | `GlobalTheory.T.exists_letterCoordinates_series_onePlace_alt` | Checked against `ExistsLetterCoordinatesSeriesOnePlaceStatement.lean:12` and `P7.S4.R01`~(4) (`n' >= 2` even matches `[NeZero n'], Even n'`; sign `+1` matches `-b_v` in `(B1)`–`(B4)`). |
| `res:P7.S5.R19.L12` | EXACT | EXACT | `GlobalTheory.T.local_model_bound_place_over_second_embedding` | Statement unchanged; Steps 1–2 updated to invoke `L23`, `L24`. |

Label uniqueness check: all 12 new labels `res:P7.S5.R19.L13`–`L24` appear uniquely in `label_index.tsv` (`P7_S5_e`). All 85 unique `\cref`/`\Cref` targets in `P7_S5_e.tex` resolve to local labels or `label_index.tsv` (`Missing: []`).

## PROOF AND POINTER FINDINGS

All Pass 2 `\LeanRef` pointers were audited via `rhq.py sig`/`src` and SQL cone sizes (`dom`, line counts).

- **Major proof findings (repaired)**:
  1. **`res:P7.S5.R19.L24` proof (`P7_S5_e.tex` lines 494–506)**: Checked against `ExpSNegSumBivariatePairIntegral.lean:22-68`, `ConstantCoeffBivariateSeriesSubstPair.lean:194-209`, and `ConstantCoeffPadicLogSeriesUnramifiedEqZero.lean:74-159`. The closer's text confused $\beta_0(x_0,x_1)=\beta(\mathcal L(x_0),\mathcal L(x_1))$ with $\beta$, wrote $\beta_0(\mathcal L(\xi_{0,e}(z)),\mathcal L(\xi_{1,e}(z)))$ in the display for $U_2(z)$, and wrote $\xi_{0,\nu_0}(\mathbf L(z)),\xi_{1,\nu_0}(\mathbf L(z))$ inside $V_0(z)$ (a spurious $\mathbf L(z)$ composition inside $\xi$). **Repaired**: made $\beta_0(x_0,x_1)=\beta(\mathcal L(x_0),\mathcal L(x_1))$ explicit, corrected $V_0(z)=\exp\bigl(b_v(\mathbf L(z))-\sum_{\nu_0}\beta_0(\xi_{0,\nu_0}(z),\xi_{1,\nu_0}(z))\bigr)$, and corrected the $U_2(z)$ display to $\beta(\mathcal L(\xi_{0,e}(z)),\mathcal L(\xi_{1,e}(z)))$.
  2. **`res:P7.S5.R19.L12` proof (`P7_S5_e.tex` line 526)**: Claimed that `GlobalTheory.T.formalGroup_nu_cast_eq_ite_lt_N` gives $\nu_{v,i+1}(\bar s,r_0+1)=\nu(s)_{r_0+1}$ for $r_0<\mathsf N_{i+1}$ and $0$ otherwise. In `FockRowsOfFillsStatement.lean:8`, the cutoff is `r < D.R.N i` ($\mathsf N_i$, not $\mathsf N_{i+1}$). **Repaired** to $r_0<\mathsf N_i$ (noting this still equals $\nu(s)_{r_0+1}$ for all $r_0\in\N$ since $\nu(s)$ has at most $N_i=\mathsf N_i$ rows).
- **Minor proof & pointer findings (repaired)**:
  1. **Non-routine `\LeanRef` cleanup**: `jIn_nonempty_true` (`dom=128`) and `jointsAt_of_jIn` (`dom=287`) in `L13`, and `inert_theta_admissibility_of_complex_multiplication` (`dom=1231`) in `L11`, were tagged with `\LeanRef{...}` despite having open leaf items in `L2.ledger` and `L11.ledger`. Replaced with `\texttt{...}` in `L13` and "modulo the leaf items recorded in `\cref{res:P7.S5.R19.L11.ledger}`" in `L11`.
  2. **`L20` Step 1 citation**: Replaced `\cref{res:P7.S5.R20.D1}~(c)` with `\cref{res:P7.S5.R11}~(C4)` for the definition of `$p$-combination`.
- **Verified sound and honest**:
  - `L15` (`pairOK_allSites` `dom=47`, `scal_of_pos_pair` `dom=8`), `L16`–`L19` assemblies and narrowed `L6.ledger`, `L21` (`(A3b)`, `(A4)`, `(A5)`, `(A5b)`, `(A6)`, `(A8)` proved in full; `(A2c)`/`(A9)` honestly left in `L11.ledger`), `L22` assembly and narrowed `L11.ledger`, `L23` (`dom <= 24`, full proof of `lowAt_of_placeCofactorValuationLowerBound` + `lowBound_of_series_bound_one_place` + `coeff_applyD_PIv_of_KvalGe`), `L24` (`dom <= 26`, full proof), `L12` (`L12.ledger` legitimately removed), and `res:P7.S5.R19.ledger`.

## FINAL BUILD

Command: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S5_e.tex" --name P7_S5_e_g`
Result: `OK  P7_S5_e_g  pages=44` — `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt (max 9pt), `158` expected external undefined references (all present in `label_index.tsv`).
