# Pass 2 Referee Report: `P7_S5_d` (unit `P7.S5.R13`)

## STATEMENT AUDIT

All 19 results listed under `## CHANGED OR ADDED RESULTS` in `E:/Riemann Hypothesis/paper/tex/reviews/closure/P7_S5_d.closure.md` were audited against the Lean declarations (`rhq.py sig`/`src`) and `P7_S5_d.tex`, and it was verified that no other modified or added numbered result in `P7_S5_d.tex` was omitted.

| Label | Lean Root Checked (`sig`/`src`) | Pre-Repair Verdict | Post-Repair Verdict | Notes |
|---|---|---|---|---|
| `res:P7.S5.R13.L2` | `GlobalTheory.Ggeo.KerComb.comb_of_tied` | EXACT | EXACT | Statement unchanged; proof explicitly cites `res:P7.S5.R11.LG` for `(Hyp) => (Hyp*)`. |
| `res:P7.S5.R13.L5` | `GlobalTheory.T.thetaExpansionRealPlaces_stdSer_of_adm'` | EXACT | EXACT | Statement unchanged; proof cites `L14`–`L18`; `L5.ledger` deleted. |
| `res:P7.S5.R13.L7` | `GlobalTheory.T.jetIntegralityBis_ofKer_of_hyp` | EXACT | EXACT | Statement unchanged; Step 2 cites `L21`; `L7.ledger` deleted. |
| `res:P7.S5.R13.L8` | `GlobalTheory.T.kernelDatum_thetaSeries_shape_at_d_adaptedBases` | EXACT | EXACT | Statement unchanged; proof cites `L24`; `L8.ledger` deleted. |
| `res:P7.S5.R13` | `GlobalTheory.PdvClose.at_of_true_columns` | EXACT | EXACT | `(CM-c)` updated to `\cref{res:P7.S5.R20.D1}~(d)`; matches Lean `CurveDict`. |
| `res:P7.S5.R13.ledger` | interface remark (`vqTie_kerEntC`, `kFi_of_tie`) | EXACT | EXACT | Updated to cite `L9.ledger`, `L20.ledger` and omit stale Part VI deferral claim. |
| `res:P7.S5.R13.rem` | assembly remark | EXACT | EXACT | Updated to list `L1`–`L24`. |
| `res:P7.S5.R13.L14` | `GlobalTheory.T.subst_unitary_logarithmic_coordinates` | EXACT | EXACT | `CurveData` unfolded (includes `5 \le p`); `HostLog` unfolded; quantifiers and unitary condition match Lean. |
| `res:P7.S5.R13.L15` | `GlobalTheory.T.exponentShape_of_integralClass_oneLetter` | EXACT | EXACT | `nP D p = 1`, `\|\upsilon_0\| = 1`, `HostLog`, `ThetaExpansionRealPlaces` match Lean. |
| `res:P7.S5.R13.L16` | `UpperTheory.exists_unit_quotient_of_normOne_unramified_ultrametric` | EXACT | EXACT | `OwOK` and `TrDual` unfolded; odd $\mathsf n \ge 1$ (`NeZero`, `Odd`) and trace-duality sum match Lean. |
| `res:P7.S5.R13.L17` | `UpperTheory.stdSeries_orbit_coordinate_change_of_odd_inert` | EXACT | EXACT | `stdSer`, `linS`, `StdBases`, `admitted`, `LocBasis`, `Orthonormal` unfolded; matches Lean. |
| `res:P7.S5.R13.L18` | `UpperTheory.integral_mvExp_sum_logS_of_odd_period` | DEVIATION (minor) | EXACT | `HasThetaProductForm` in `D1`~(a) was stated for $p$ signal/inert and $\mathsf n = n_p$, whereas `L18` holds for general $p \ge 5$, odd $\mathsf n \ge 1$, and period-$\mathsf n$ action $z \mapsto z^{(1)}$. Repaired in `L18` by adding the explicit clarification. |
| `res:P7.S5.R13.L19` | `GlobalTheory.GoodModelFive.goodModel_five`, `GlobalTheory.ThLoc.goodModelTwo_scaleOne`, `GlobalTheory.ThLoc.ModelThree.goodModelThree` | EXACT | EXACT | `CmOK`, `IntCurve`, `Unif`, `ThLoc.Inputs` (`jInt`, `modelTwo`, both unconditional via `res:P7.S5.R05`~(i)--(ii)) unfolded; matches Lean. |
| `res:P7.S5.R13.L20` | `GlobalTheory.T.normalisedThetaFamily_normalised_all_places`, `GlobalTheory.ThLoc.latAt_all` | WRONG (index swapped & double `g_1` in (b)) | EXACT | In (b), `$p\nmid[L_{\rm std}^4:g_1(\Lambda^4)]$` reversed the relative index `relIdx stdLat (imgLat g₁) = [g₁(\Lambda^4):L_{\rm std}^4]_{\rm rel}` (which must be prime to $p$, with `$[L_{\rm std}^4:g_1(\Lambda^4)]_{\rm rel}\ne 0$`), and `$\mathbb K_{L_{\rm cm},\lambda_0 a_0,\Lambda}(g_1\,\cdot\,)$` double-applied $g_1$. Repaired in place. |
| `res:P7.S5.R13.L20.ledger` | `GlobalTheory.ThLoc.LocMM.locNormMM` (`unimodular_local_standard`, `kappaAt`, `tripleFormula`, `TripleEighth_proof`) | EXACT | EXACT | All declaration names, `dom` counts (`33`, `191`, `87`, `31`), and reachcounts (`1,601`, `136`) verified against the Lean index. |
| `res:P7.S5.R13.L21` | `GlobalTheory.T.integralJets_normalisedThetaCombinations_away_d` | EXACT | EXACT | `ThLoc.Inputs` uses unconditional `R05`~(i)--(v), (vii) plus `(Alg)` (`algT`), which `L21` assumes. |
| `res:P7.S5.R13.L22` | `GlobalTheory.EmbSepUnram.embSep`, `Formalism.L2.Th1.GD.EmbSep` | EXACT | EXACT | Matches `EmbSep` (`res:P7.S5.R05.D2`~(h)) quantifier-by-quantifier. |
| `res:P7.S5.R13.L23` | `GlobalTheory.T.dualLocalBases_eigenframe_at_ramifiedPrime` | EXACT | EXACT | `IsDgen`, `StdBases`, `IsEigenFrame`, `chgB`, `frameM` unfolded; index order matches Lean. |
| `res:P7.S5.R13.L24` | `GlobalTheory.T.shape_normalisedThetaCombinations_dualBases_at_d` | EXACT | EXACT | `stdSer`, `ShapeD`, `ThLoc.Inputs` (`algT` via `(Alg)`, `shape` via `L22` + `R05`~(vi)) unfolded; matches Lean. |

## PROOF, POINTER, AND LABEL CHECK

- **Labels and cross-references.** Checked all 31 `\label{...}` definitions in `P7_S5_d.tex` against `label_index.tsv`: zero conflicts; the 12 new Pass 2 labels (`res:P7.S5.R13.L14`–`L24` and `res:P7.S5.R13.L20.ledger`) are unique. All `\cref`/`\eqref` targets exist either in `P7_S5_d.tex` or in `label_index.tsv` (plus `eq:P7S5c-hg`, `eq:P7S5c-std` in `P7_S5_c.tex`).
- **Routine `\LeanRef` pointers.** Checked the statements and/or bodies of the Pass 2 pointers:
  - `Formalism.L2.Th1.D.shiftIP`, `Formalism.L2.Th1.D.ipLemma` (used in `L18`): checked `ShiftIP`/`IPLemma`; routine formal-group integrability equivalence.
  - `Formalism.L2.KerInert.wa_main`, `GlobalTheory.T.localNormalisation_transport_isometry`, `Formalism.L2.AlgTh.local_norm_power`, `Formalism.L2.AlgTh.local_norm_intertwiner`, `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.RestC.chiFacUnit` (used in `L20`): checked `sig`/`src`. Note that `local_norm_intertwiner` (`NormInter.lean`) invokes `tripleFormula` and `tripleEighth`, which are explicitly isolated in `res:P7.S5.R13.L20.ledger`~(3), so no non-routine step is hidden behind the pointer.
  - `Formalism.L2.Ker.KS.exists_cmOK`, `GlobalTheory.FlatTaylorBridge.bridge`, `Formalism.L2.Th1.GD.GramTransfer_of`, `Formalism.L2.Th1.GD.FrameCompose_proof` (used in `L21`, `L24`): checked `sig`/`src`; routine.
  - `GlobalTheory.EmbSepUnram.exists_algEquiv` (used in `L22`), `GlobalTheory.InertiaPairs.inertia_pairs`, `GlobalTheory.Proof.IntegralEigenCombination.eigGen_integral_comb`, `GlobalTheory.T.padic_norm_le_one_host_base_module_at_d`, `GlobalTheory.T.local_basis_unit_scalars_exist`, `GlobalTheory.T.dualFrame_columns_scaled_standard_vectors`, `Formalism.L2.Th1.GD.InertiaRam_proof`, `GlobalTheory.T.dualFrame_hermitian_form_trace_real_places`, `GlobalTheory.T.dual_local_bases_pair_dual_mod_root_minus_d`, `GlobalTheory.T.dualFrame_paired_blocks_diagonal_mod_root` (used in `L23`), `Formalism.L2.KerInert.pairing_fact` (used in `L24`): checked `sig`/`src`; routine.
  - `GlobalTheory.Ggeo.AdmEntInt.mod_three_eq_two_of_jacobiSym_neg_eq_one`, `GlobalTheory.Proof.kvalGe_zero_of_integral_jets.kvalGe_zero` (used in `L7`): checked `sig`; identification pointers for steps written out in full.
- **Proof issues found and repaired in `P7_S5_d.tex`:**
  1. `res:P7.S5.R13.L15`: Fixed `r=\iota=1` and `X_0=X_1=\mathcal L(x)` when invoking `res:P7.S4.R02.L3` to `\nu=1` and `x_{0,1}=x_{1,1}=x` (so `Z_0(x)=Z_1(x)=\mathcal L(x)`), and replaced Lean identifier `\mathrm{ep}_0,\mathrm{ep}_z` with `\upsilon_0,\upsilon_z` of `res:P7.S4.R01`.
  2. `res:P7.S5.R13.L17`: Added `[\tau=\tau_z]` to the coordinate-change identity from Step 6 of `res:P7.S5.R11.L4`, and separated the direct use of trace-duality in $\sum_k\sigma(\gamma_{k,e})\gamma_{k,e'}=\delta_{e,e'}$ from the transpose identity in the final collapse.
  3. `res:P7.S5.R13.L18`: Added the parenthetical clarifying that `L18` uses period $\mathsf n$ and orbit action $z\mapsto z^{(1)}$ in place of $n_p$ and the Frobenius step in `res:P7.S5.R13.D1`~(a).
  4. `res:P7.S5.R13.L19`~(b): Fixed coordinate change `(u_0^{-1},0,0,0)` to `(u_0,0,0,0)` with `u_0:=\iota(c')^{-1}` (matching Silverman III.1 and `GoodModelTwoScaleOne.lean`).
  5. `res:P7.S5.R13.L20`~(b) & Step 2: Fixed the reversed relative index `[L_{\rm std}^4:g_1(\Lambda^4)]` -> `[g_1(\Lambda^4):L_{\rm std}^4]_{\rm rel}` (with `[L_{\rm std}^4:g_1(\Lambda^4)]_{\rm rel}\ne 0`), removed double-application of $g_1$ in `\mathbb K`, replaced the wrong citation `\cref{res:P7.S5.R05.L6}~(a)` for fourfold intertwiners with `\cref{res:P7.S5.R05.L5}~(c),~(f)` on product representatives and product semicharacters, clarified `[\mathrm{La}_1:\mathrm{La}_0]_{\rm rel}` and `[\mathrm{La}_2:\mathrm{La}_1]_{\rm rel}`, and added the one-line justification for $(\omega_B-\lambda_0 a_0)/2\in L_{\rm cm}$.
  6. `res:P7.S5.R13.L21` ($p=3$): Fixed reversed relative index `N_g:=[L_{\rm std}^4:g_1(\Lambda_1^4)]` -> `N_g:=[g_1(\Lambda_1^4):L_{\rm std}^4]_{\rm rel}`, applied `\iota` explicitly before `res:P7.S5.R05`~(v), and fixed `g_1^{-1}C=1_4\otimes M_{\rm frame}` -> `\iota(g_1^{-1})C=1_4\otimes M_{\rm frame}`.
  7. `res:P7.S5.R13.L23` (Steps 3 & 4): Fixed `\mathcal A_{\mathsf j}L_1\subseteq L'_1` to `(\mathbf c_{z_2}(\mathsf b_1)\mathbf r_{z_1}(\mathsf a_1)^\top)L_1\subseteq L'_1` (since $a_{z_0,k}\in\mathfrak b^{-1}$), and clarified that in Step 4 $g_{(0,\alpha)},g_{(1,\alpha)}$ restrict $z_0=(0,\alpha),z'_0=(1,\alpha)$ while all trace-sum places $z\ne(0,\alpha)$ vanish by $\sum_k r_{(0,\alpha),k}\mathrm{emb}_z(a_{(0,\alpha),k})=0$.
- **Remaining Ledgers:** All three remaining Ledger remarks (`res:P7.S5.R13.L9.ledger`, `res:P7.S5.R13.L20.ledger`, `res:P7.S5.R13.ledger`) are honest and accurately describe the remaining open items.

## BUILD

`python -X utf8 "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S5_d.tex" --name P7_S5_d_g`:
`OK  P7_S5_d_g  pages=30`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 19 (max 92pt)`, `undefined references: 166` (all belonging to other sections / `P7_S5_c.tex` equations).
