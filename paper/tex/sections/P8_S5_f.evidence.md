# Evidence for chunk P8_S5_f (unit P8.S5.R14, "Theorem B rotated")

Output: `paper/tex/sections/P8_S5_f.tex`. Printed results, in order: `res:P8.S5.R14.D1` (definition: local Bessel data, Bessel transform, j-norm, local points, gauge, local weight, turned and rescaled points, admissible triples, orbital norm), `res:P8.S5.R14.D2` (definition: global points, admissible set B(T,T'), weights w, N, n and their local factors, standard hypotheses SH, Bessel datum on a point), remark `rem:P8.S5.R14.read`, `res:P8.S5.R14.L1` (sum over admissible global points <= 64^{f(r_S+1)}), `.L2` (elementary weight inequalities), `.L3` (from the one-place inequality to the sum), `.L4` (archimedean inputs (I) and coefficient continuity), `.L5` (local Bessel bound in the standard frame), `.L6` (rank one and change of frame), `res:P8.S5.R14` (the theorem), remark `rem:P8.S5.R14.ledger`.

The note says "Split REQUIRED" with a tracing queue (`normal_form_hat_compact`, `nfTopDomAll_of_C`, sub-cones `weighted_uniform_rotated_of_expansion_alt_alt`, `normal_form_hat_product_bessel`). After reading the proof: the two queue items and `normal_form_hat_product_bessel` lie inside `CompanionTheory.WaveGrid.wave_bessel_period_threshold` (dom 949), i.e. inside the wave Bessel bound WB(C_b), which is already stated as (F1) of `P8.S4.R31` (with its proof in the ledger of that unit). The real lemmas of the unit's own proof are L1 to L6 above; `weighted_uniform_rotated_of_expansion_alt_alt` is the proof of the theorem itself (written in full).

## STATEMENT PASS (unit was Ready B, but the sketch was not unfolded)

First Lean root confirmed: `CompanionTheory.WaveGrid.weighted_bound_rotated_uniform : WeightedBoundRotatedUniform` with
`WeightedBoundRotatedUniform := ∀ Aw Ch, 0 ≤ Aw → ∃ Cb Cg₀, ∀ Cg ≥ Cg₀, ∀ D : D7, theoremBRotated D Aw Ch Cg Cb` and
`theoremBRotated D Aw Ch Cg Cb := ∀ T T' b (X : BData D Ch Cg T T' b 0), (∀ v, AllGaps (X.L v).lam (Cg (2rS+2)^4)) → BSumR D X (normWt^(Aw (rS+1)^2)) ≤ ofReal(exp(Cb (2rS+2)^5 |Tau| log b)) * jSqG D X`.

Unfolding table (Lean -> paper):
| Lean | paper |
|---|---|
| `D7` | a point P (P3.S4.R02); `D.R.rS` = r_S = m/2-1; `2*rS+k+1` = N (= r, `dimS_eq`); `D.what₂.Tau ≃ Psi` = Φ, |Tau| = f |
| `plEmb D v` = `D.host.emb (D.eTau v).1` | σ_ρ; bijective onto infinite places (`plOf_bij`, used in `prod_absV_ge_one`) |
| `absV`, `NE`, `NF` | |x|_ρ, ∏|x|_ρ^2, ∏|x|_ρ |
| `Host.rdE`, `Host.ka = π/(rdE/2)`, `kaRe = ka/(g0 g1)` | rd_E, κ_P = 2π/(rd_E g_0 g_1) |
| `lamSH R (hc v)`, `epsSH R` | λ(ρ) = (v_1..v_{k-1}, -b_1..-b_m), ε^♮ |
| `LocBessel` (all fields), `LocBessel.μN = haarLie Nset κN`, `LocBessel.J = besselJ` | local Bessel datum, μ_N = κ_N μ_N°, J_L |
| `psi`, `ell`, `cOfDpsi s = -2 i s`, `cStd = -2i` | ψ_{z,c}, ℓ_z, c = -2iκ |
| `bigCell`, `Hb`, `IsSection`, `bcWeight`, `jNormSq`, `jNorm2`, `hsNormSq` | β(c,μ), H_b, section, ω, j_L(F;μ), ‖·‖_HS^2 |
| `Point`, `ptMat`, `ptEntry`, `leadMinor(K)`, `Gpt`, `ptWeight(From)`, `rootPat` | local/global points, M_γ, D_l, gauge, local weight n, Π(γ) |
| `Zhat`, `IsPtRep`, `IsRelStab`, `RStab`, `IsRootMeas` (`rootCoords`, `flagMat`), `IsOrbQuot` (`stabAct`, `pairMeas`), `besselIntg`, `OrbInt`, `orbSq` | Ẑ_L, admissible triples, Θ_{F,g}, O_L(F;g,ν), O_L(F;γ) (sup, 0 if none) |
| `turnPt` (`tB`), `ptTr` (`scaleBlocks`) | γ^♭, γ^{κ,τ} |
| `IsBPt` (`IsInCell`, `Gglob`) | B(T,T') |
| `wPt`, `normWt`, `ptLoc` (`ptLocS`, `rhoReal`), `ptWeightG` | w, N, γ_ρ, n |
| `StdHyp` (with `InterlaceS`, `ShapeS`/`IsCloud`, `HasSeparatingGap`, `HasCut`/`IsCutS`, `AllGaps`, `GapAtLeast`), `LocOk` | SH(...), the conditions in D2(d) |
| `BData` (fields L, f, μsec, hL, hnear, hcoef, hsec, hT) with dist = 0 | Bessel datum (dist = 0 gives λ(L_ρ) = λ(ρ); `lam_eq_of_dist0`) |
| `BSumR`, `JSqR`, `jSqG` | the two sides of the theorem |
| `IsKFinCoefH`, `IsKFinHpk` | K-finite coefficient (as in the paragraph before P8.S4.R31) |
| `ENNReal.ofReal(wPt * ptWeightG * W)` | positive part (·)_+ (Lean convention made explicit; Remark (c)) |

No Lean identifier remains in the printed statement. The rescaling exponent of γ_ρ was computed: block (t,s) starting at 0-based a gets factor `rhoReal (a+1) s = rd^{-(2rS+3-2(a+1)-s)}` = rd^{2β+s-2r_S-3} with β = a+1 (1-based start). The local weight exponent `2s(Ml(a+s)+s-3)`, `Ml l = 2(rS+1-l)+k+1`, was rewritten as 2s(2(r_S+1-e)+k+s-2).

Disagreements between sketch and Lean: the sketch ("the weighted sum over the lattice with weight normWt^{...}") omits the factors wPt and ptWeightG, the restriction to the set IsBPt, the turned local points, and the positive-part convention; the printed statement follows Lean. The sketch's |Tau| is f. No mathematical disagreement otherwise.

The lemma statements L1, L2, L3, L5, L6 are faithful to `PathWeightComponents D 64`, the weight lemmas, `OnePlace`/`BSum_le_of_onePlace`, `WLoc1 ... (fun _ => True)`, `OneBesselTor D 100` and `FrameBesselBound D 100 2` (all STATEMENT-READ). L4(a) (the inputs (I) = `WEnd.In91`) is stated by content only, at the level of P8.S4.R31 (which also records (I) by content); the predicates `BranchingSupport.Num`, `IsFam`, `BallW.CoefOf`, `BigCellDerivativeExpansion`, `MomL.momL` were not unfolded. L4(b) is `CoefCC1 Cgc` (STATEMENT-READ, unfolded).

## Lean declarations read

PROOF-READ (proof body read, text follows it):
- `CompanionTheory.WaveGrid.weighted_bound_rotated_uniform`, `weighted_bound_rotated_uniform_of_hypsG`, `uniform_bessel_rank_three_of_inputs`, `weighted_bound_rotated_uniform_of_cubic_threshold`, `wave_bessel_period_threshold` (top level only), `thrS_lt`, `thrS_le`, `uniqueness_global`.
- `CompanionTheory.WaveGrid.WGlue.weighted_uniform_rotated_of_expansion_alt_alt` (all 137 lines), `wLoc1N_of` (all), `wLoc1_of_N`, `dpt_le`, `w_in_frame`, `weight_le`.
- `Formalism.MainNotions.RotatedPoints.weighted_bound_rotated_of_one_place`, `Formalism.MainNotions.BesselShellMomentBounds.theorem_B_weighted_bound_one_place`, `BSum_le_of_onePlace`, `term_le` (main part), `arith_B`, `theorem_B_second_bound_64`, `point_embedding_of_boundary_point`, `toSig_inj`, `GPoint_nonneg_of_rep`, `prod_absV_ge_one`.
- `Formalism.HermitianLatticeCounting.P.block_minor_sum_pow_sixty_four`, `block_minor_sum_explicit`, `blockMinorSumPowSixtyFour_of_blockMinorSumExplicit`, `block_end_minor_fibre_finite'`, `ideal_sum_estimate_second_holds`, `ideal_inverse_power_sum_of_norm_separated`, `separated_sum_estimate_second_holds`, `separated_set_sum_bound_of_disjoint_integral`; `Formalism.HermitianLatticeCounting.Final.ExpansionTerms.component_total_sixty_four`.
- `Formalism.MainNotions.TheoremBConstants.weights_le`, `wLoc_le`, `WLoc_le`, `weights_arith`, `prod_Fl_NQ`, `sum_NQ`, `sum_weighted_point_counts_le_cube`, `AQ_half_le`, `rdE_le`, `alf_inv_le`, `alfProd_inv_le`, `alfProd_inv_le_b`, `num_Fr`, `num_Gs`, `num_G`, `Fl_eq`, `Dpt_norm_turnPt`.
- `Formalism.MainNotions.OnePlaceExpansion.frame_bound_of_bessel_torus`; `Formalism.MainStatements.RankOne.one_bessel_torus_bound`, `rank_one_torus_bound`, `rankOneTor_of_kDense`, `rankOne_core`, `gap_arith`, `be_rank_scale`, `cell_factor`; `Formalism.L2.SG.Pf.OBT.oneBesselTor_of_rankOne`.
- `CompanionTheory.WaveGrid.WEnd.wave_inputs_of_hypotheses_global`, `CompanionTheory.PieriExpansion.hypsG_of_zuck`, `CompanionTheory.WaveGrid.Tied.coefCC1_of`, `hypType_of`, `shape_of`, `scaled_le`; `CompanionTheory.WaveGrid.Ties.energy_identity`, `normSq_sec`.
- `Formalism.L2.SG.Pf.BesselExpansion.tieTopXk` (one-line proof: `topLevelBesselHypothesis`), `exists_relrep`, `ew_top`, `Formalism.QuantumDeterminants.gNonneg_of` (first half: Gram determinant and eigenvalue count), `Formalism.MainNotions.S.Pv.Frames.GPoint_turnPt`, `ptWeight_turnPt`, `ptMat_turnPt`, `Formalism.MainNotions.FrameBoundFromBesselTorus.GPoint_ptTr`, `ratio_le_frameFactor`.
- All definitions in the statement pass table (read in full).

STATEMENT-READ: `WEnd.WBp`, `WEnd.In91`, `OneBesselTor`, `FrameBesselBound`, `RankOneTor`, `HasBData`, `CoefCC1`, `EnergyTie`, `TopLevelBesselHypothesis`, `BranchingSupport.HypsG` and its ten components (`InputsG`, `RankOneG`, `InfCharG`, `DSExistG`, `ZuckG`, `PoulsenG`, `HCFdegG`, `SmoothCyc`), `TypeHC.exists_place`, `KB.Pl`, `KB.InDDplus2`, `FamilyDerivativeExpansion.M1.be_rank_one`, `side_nz`, `kDecay_of_gap`, `capelli_coefficient_continuity`, `CoefCC`, `B.InCC`, `B.CCle`, `BigCellDensity.A0`, `c3`, `pc`, `b_ge_of_StdHyp0`, `nLoc_nonneg`, `absV_G_le`, `GPoint_loc`, `last_ok_of_G`, `integral_norm_application` (`NormGeOneMaxBound`), `BlockMinorSumExplicit`, `SeparatedSetSumBound`, `IdealInversePowerSum`, `IdealNormProductLowerBound`, `IsNormSeparated`, `BlockEndMinorFibreFinite`, `CompositionBlockProdBound`, `GNonneg`, `gNonneg`, `jNorm2_tr`, `orbSq_trDat`, `ptWeight_ptTr`, `ratio_inv_le_frameFactor`, `leadMinor_ptTr`, `trD`, `trDat`, `cj`, `dM`, `tF`, `gapOK_of`, `Ties.orbSq_le`, `Ties.jNorm2_eq`, `Ties.pairMeas_smul`, `GlobalTheory.T.jN2_eq_normSq_base`.

INFERRED (flagged in the text as not reconstructed): the mathematical content of `topLevelBesselHypothesis` beyond its statement; the meaning of "top vector" `D.vecV`; the derivations inside `Gp91.WG.*`.

## Results used that are not in the unit's deps

`P3.S4.R02` (the point), `P2.S4.R01b` (ranks), `P6.S6.R43d` (the Bessel setting of U(r_S+k,r_S+1), the character ψ), `P8.S4.R31` (paragraph before it: K-finite coefficients, classes C(A,1), ε^♮; (B) multiplicity one in rank-one form; (F) inputs (I) and threshold ϑ; (F1) the wave Bessel bound WB(C_b)), `P8.S4.R27` (model place data, level towers, top lifts), `A.6.1`, `A.6.2`, `A.6.7`, `A.6.8` (cited by name inside L4 and L6). Of the listed deps, `P3.S4.R01` is used directly; `P8.S4.R12`, `P8.S4.R21`, `P8.S4.R30`, `A.6.11` enter only inside WB(C_b) (e.g. `A.6.11` through `Coef.smooth_coefficient_bessel` inside `wave_bessel_period_threshold`, path read with `rhq.py path`); `P2.S4.R01a`, `P3.S4.R03`, `P5.S2.R10`, `P5.S2.R11`, `P7.S1.R01`, `A.8.5` are not used by the printed text (index edges through the point datum or deep inside the inputs).

ORDER-CHECK FINDING: `Formalism.MainStatements.RowRest.analytic_pinnedTheoremB_uniform`, a Lean root of `P8.S5.R11` (which precedes R14 in file order), is a user of `CompanionTheory.WaveGrid.weighted_bound_rotated_uniform` (`rhx.py users`), so P8.S5.R11 depends on P8.S5.R14; the order check should move R14 before R11 or revise R11's roots.

Route: the text follows the Lean route throughout. Two presentational choices: Lemma L2 (elementary weights) is placed before L3 so that L3 can use L2(c); the frame change is applied in the proof of the theorem exactly as in `w_in_frame`.

## DELEGATED TO THE FORMALIZATION (pointers of kind (c); 38 in the text)

| declaration | read | why routine |
|---|---|---|
| `Formalism.MainNotions.BesselShellMomentBounds.point_embedding_of_boundary_point` | PROOF-READ | leading minors invariant under unitriangular change; block-end minor formula |
| `Formalism.HermitianLatticeCounting.P.block_end_minor_fibre_finite'` | PROOF-READ | at most s roots of t^s = c in a field |
| `Formalism.HermitianLatticeCounting.P.composition_block_prod_bound` | STATEMENT-READ | s ≤ e^{s/e}, product over parts |
| `Formalism.HermitianLatticeCounting.P.separated_set_sum_bound_of_disjoint_integral` | PROOF-READ | disjoint polydiscs, comparison of integrand, ∫(1+|y|^2)^{-2} = π |
| `Formalism.HermitianLatticeCounting.P.ideal_inverse_power_sum_of_norm_separated` | PROOF-READ | O_E is norm-separated (|N(x-y)| ≥ 1) |
| `Formalism.HermitianLatticeCounting.P.blockMinorSumPowSixtyFour_of_blockMinorSumExplicit` | PROOF-READ | numerical inequality 2^r e^{(r+1)/e} ≤ 4^{f(r+1)} |
| `Formalism.MainNotions.TheoremBConstants.weights_le` | PROOF-READ | products of factors ≥ 1, exponent bookkeeping |
| `CompanionTheory.WaveGrid.WGlue.weight_le` | PROOF-READ | choose the maximal coordinate |
| `Formalism.MainNotions.TheoremBConstants.Fl_eq` | PROOF-READ | scaling of leading minors by powers of rd_E |
| `Formalism.MainNotions.TheoremBConstants.alfProd_inv_le_b` | PROOF-READ | rd_E ≤ b^{3+C_h} and exponent count |
| `Formalism.MainNotions.TheoremBConstants.sum_weighted_point_counts_le_cube` | PROOF-READ | sum of the N_l, polynomial comparison |
| `Formalism.MainNotions.BesselShellMomentBounds.b_ge_of_StdHyp0` | STATEMENT-READ | b ≥ |λ_s| ≥ v ≥ C_g N^7 for a non-cloud index |
| `Formalism.QuantumDeterminants.gNonneg` | STATEMENT-READ (proof of `gNonneg_of` partly read) | sign of a Gram determinant by Sylvester's law of inertia (classical) |
| `Formalism.MainNotions.S.Pv.Frames.GPoint_turnPt` | PROOF-READ | conjugation by a diagonal unitary does not change |minors| |
| `Formalism.MainNotions.S.Pv.Frames.ptWeight_turnPt` | PROOF-READ | |t| unchanged |
| `Formalism.MainNotions.BesselShellMomentBounds.GPoint_loc` | STATEMENT-READ | scaling of the two minors by powers of rd_E |
| `Formalism.MainNotions.BesselShellMomentBounds.nLoc_nonneg` | STATEMENT-READ | factors |t|^(.) ≥ 0, last-block factor ≥ 0 from G ≥ 0 |
| `Formalism.MainNotions.BesselShellMomentBounds.prod_absV_ge_one` | PROOF-READ | norm of a non-zero algebraic integer |
| `Formalism.HermitianLatticeCounting.Final.ExpansionTerms.integral_norm_application` | STATEMENT-READ | ∏max(1,1/x) ≤ ∏max(1,x) when ∏x ≥ 1 |
| `Formalism.MainNotions.BesselShellMomentBounds.arith_B` | PROOF-READ | log 64 = 6 log 2 ≤ 6 log b |
| `CompanionTheory.WaveGrid.thrS_le` | PROOF-READ | ϑ ≤ 43 N^3, arithmetic |
| `CompanionTheory.WaveGrid.WGlue.wLoc1_of_N` | PROOF-READ | rescaling of κ_N (pair measure by s^2) |
| `CompanionTheory.WaveGrid.Tied.hypType_of` | PROOF-READ | index shift of the types; interlacing |
| `CompanionTheory.WaveGrid.Tied.shape_of` | PROOF-READ | cloud indices are s+1<k |
| `CompanionTheory.WaveGrid.GapSizes.gapOK_of` | STATEMENT-READ (arithmetic proof seen) | numerical inequality for C_g ≥ 1000 |
| `CompanionTheory.WaveGrid.Tied.scaled_le` | PROOF-READ | T = (Tκ^{-2r})κ^{2r} ≤ b^{2|C_h|(2r+2)} |
| `CompanionTheory.WaveGrid.Ties.normSq_sec` | PROOF-READ | HS norm depends only on Ẑ (equivariance, unitarity) |
| `Formalism.MainStatements.RankOne.gap_arith` | PROOF-READ | numerical gap inequalities from 100 ≤ C |
| `Formalism.MainNotions.FrameBoundFromBesselTorus.jNorm2_tr` | STATEMENT-READ (start of proof read) | change of variables on the big cell |
| `Formalism.MainNotions.FrameBoundFromBesselTorus.orbSq_trDat` | STATEMENT-READ (start read) | transport of admissible triples by conjugation |
| `Formalism.MainNotions.FrameBoundFromBesselTorus.ptWeight_ptTr` | STATEMENT-READ | monomial identity for the local weight |
| `Formalism.MainNotions.FrameBoundFromBesselTorus.GPoint_ptTr` | PROOF-READ | minors scale by ∏ tF^2 |
| `Formalism.MainNotions.FrameBoundFromBesselTorus.ratio_le_frameFactor` | PROOF-READ | exponent comparison |
| `Formalism.MainNotions.FrameBoundFromBesselTorus.ratio_inv_le_frameFactor` | STATEMENT-READ | exponent comparison |
| `Formalism.MainNotions.TheoremBConstants.Dpt_norm_turnPt` | PROOF-READ | |minor| unchanged by turning |
| `CompanionTheory.WaveGrid.WGlue.dpt_le` | PROOF-READ | κ_P^{2a} ≥ b^{-C_h(...)} |
| `Formalism.MainNotions.TheoremBConstants.num_Fr` | PROOF-READ | max(κ,1/κ)^{...} ≤ b^{4C_h M^2} |
| `Formalism.MainNotions.TheoremBConstants.num_G` | PROOF-READ | max(1,1/(xy)) ≤ max(1,1/x)max(1,1/y), exponent bounds |

## Ledger entries (rem:P8.S5.R14.ledger)

- (L1) WB(C_b) = P8.S4.R31 (F1): cited, its proof in the ledger of P8.S4.R31 (entry L9); entry `CompanionTheory.WaveGrid.wave_bessel_period_threshold` (dom 949; contains the tracing-queue items `normal_form_hat_compact`, `nfTopDomAll_of_C`, `normal_form_top_domination`, `normal_form_hat_product_bessel`).
- (L2) Derivation of the inputs (I) from the ten classical statements: `Gp91.WG.family_through_discreteSeries`, `Gp91.WG.bigCellDerivativeExpansion_of_isDS_of_coefOf`, `Gp91.WG.momL_le`; and the archive's proofs of the `HypsG` components (`hypsG_of_zuck`, `zuckerman_gap`), not compared with the literature.
- (L3) Coefficient continuity `CoefCC1`: `CompanionTheory.WaveGrid.Tied.coefCC1_of` via `kDecay_of_gap` and `CompanionTheory.CapEig.capelli_coefficient_continuity`.
- (L4) The top-level identity orbSq = π^{2|Π|}‖V‖^2: `Formalism.L2.SG.Pf.BesselExpansion.topLevelBesselHypothesis`.
- (L5) Rank-one factorisation analytic inputs: `Formalism.MainStatements.RankOne.cell_big`, `cell_small`, `amp_core'` (integrability on cells), `side_nz` with `k_finite_dense` (non-vanishing on translates of K-finite vectors).

## Build

`python build_section.py .../P8_S5_f.tex --name P8_S5_f`: OK, 17 pages, 0 undefined control sequences, 29 undefined references (all to results of other chunks), 2 overfull boxes > 10pt (max 49pt, long unbreakable Lean names in running text). The chunk is wrapped in a group `{\emergencystretch=3em ... }`.

## REVIEW RESPONSES (referee pass, 2026-11-23; review file `paper/tex/reviews/P8_S5_f.review.md`)

- F1 (major, WB index): (WB) in L5 Step 1 now reads `|D_{j+1}(γ̃)|^{2a}` for `0 ≤ j ≤ r_S` (Lean `WEnd.WBp`: `mnr hj` = leading minor of size j+1); Step 5 applies it with `j = l` (as `wLoc1N_of` does). PROOF-READ.
- F2 (major, Zuckerman threshold hypothesis of R31(F1)): new part L4(c): ϑ_0 of R31(F2) satisfies ϑ_0 ≤ 43n^3 (from R31(F2); pointer `thrS_le`) and the tensor theorems hold above ϑ_0 (Lean `Zuck.zuckT_thrS`, `Zuck.zuckDualT_thrS` via `G2.zuckerman_tensor_exists`, `zuckerman_dual_tensor_exists`; `TensorDS`/`TensorDSd` give parameters μ+e_s, resp. μ−e_s); recorded in Ledger (L2). L5 Step 1 now cites L4(a) and L4(c) before applying R31(F1). L4's Lean line extended. STATEMENT-READ (`zuckT_thrS`, `zuckDualT_thrS`, `ZuckT`, `ZuckDualT`, `TensorDSd`, `thrS`).
- F3 (major, existence of the tied top place datum): L5 Step 3 now states the existence claim precisely (prescribed base `(z,z',π,π',μ_W,μ_N^std,μ_W')`, level `l_0 = l+1` if u ≠ u′, `l_0 = 1` if u = u′ as in `wLoc1N_of`, operator-degree condition of absolute order) and records it as Ledger entry (L6) with entry point `TypeHC.exists_place` (proof body read: `top_lift_exists`, `setting_with_prescribed_data_exists`, `exists_normalized_tower`, `exists_level_tower`, `frame_of`, `type_projectors_exist`, `isData_of_place`). The incorrect attribution to P8.S4.R27 is removed.
- F4 (major, L4(a) statement): L4(a) now states exactly "the archimedean inputs (I) of P8.S4.R31 hold", without the inaccurate paraphrase (which dropped the shift ν_0 of (I2)(a) and changed the class of F).
- F5 (minor, inertia sketch): L3 Step 1 now writes the Gram matrix M of (v_0..v_{r_S}, gv'_0..gv'_{r_S}), its block form with `diag(0,…,0,−T_z)`, `diag(0,…,0,−T_{z'})`, the identity `|det Ẑ_{r_S+1}|^2 − T_zT_{z'}|det Ẑ_{r_S}|^2 = (−1)^{r_S+1} det M`, and both eigenvalue counts; pointer `gNonneg` kept (proof of `gNonneg_of` read by the referee: `gn_card_le_of_ker`, `gn_herm_nonneg`, `gn_quad_inl`, `hcard`).
- F6 (minor, terminology): "model place datum" replaced by "top place datum" (R27.D7(a), paragraph before R31); μ_N^std described as the measure of normalised level towers.
- F7 (minor, notation): block positions renamed `beg_ι`, `end_ι` (were β_ι, e_ι, colliding with β(c,μ) and e_a) in D1(d), D2(a),(b) and L1. Not repaired: reuse of the C.1 letters n, t, d, q, j, x, ε (inherited from P6.S6.R43d and P8.S4.R31; left to the editors).
- F8 (minor, WB quantifiers and gap condition): "for all C ≥ 0 and all C_a"; the numerical gap condition is now named as the condition of P6.S6.R43d(ii) for C_g gp(k,r_S)/4, in Step 1 and Step 3.
- F9 (minor, μ_N^std multiple of μ_N°): one sentence added (exp image of Lebesgue measure is Haar on the unipotent N_r; uniqueness of Haar measure; Corwin–Greenleaf I, §1.2).
- F10 (minor, Bessel operator formula): now `η ↦ ⟨ℓ(v),η⟩ℓ(w)` with the convention stated (Lean `cell_factor`, hypothesis `hl`: `(innerSL ℂ (l v)).smulRight (l w)`).
- F11 (minor, K_1): now `K_1 = jac_{κ,τ}|C|^2`, Jacobian times ratio of the weights ω (Lean `jacBig * wBig * ‖C‖^2`).
- F12 (minor, Lean names and evidence annotations in running text): all `\texttt` names and "read"/"statement read" annotations removed outside the Ledger; Step 5 of the theorem's proof reduced to the list of results used. Remaining Lean names in the text are `\LeanRef` pointers of kind (c) and Ledger entry points.
- F13 (nit, L3 Step 0): the non-cloud index is now k−1 (as in `b_ge_of_StdHyp0`), with the interlacing reason.

Rebuilt: `python build_section.py .../P8_S5_f.tex --name P8_S5_f`: OK, 18 pages, 0 undefined control sequences, 36 undefined references (all to other chunks: P8.S4.R31, P6.S6.R43d, A.6.x, P3.S4.R0x, P8.S4.R27, P2.S4.R01b), 2 overfull boxes (max 49pt, unchanged).

## CLOSURE (closing editor, job P8_S5_f+1, 2026-11-30)

Ledger remark `rem:P8.S5.R14.ledger` had six items (L1)-(L6). Per item:

- (L1) WB(C_b) = P8.S4.R31 (F1). Kind (1), WRITTEN ELSEWHERE: L5 Step 1 cites `res:P8.S4.R31` (F1) (statement read in P8_S4_g.tex: hypotheses (I) and a Zuckerman threshold, conclusion WB(C_b) for every C_b; L4(a),(c) supply them). Lean: `CompanionTheory.WaveGrid.wave_bessel_period_threshold` (STATEMENT-READ), `CompanionTheory.WaveGrid.WEnd.WBp` (STATEMENT-READ). Dropped from the Ledger.
- (L2) Inputs (I) from the ten statements, and the Zuckerman theorems above theta_0. Split.
  - L4(c), Zuckerman tensor theorems (standard representation and dual) above theta_0: kind (2) CLASSICAL. Cited as special cases of Zuckerman's tensor product theorem (Ann. of Math. 106 (1977)); Appendix A request filed; the archive proves them (`CompanionTheory.Zuck.zuckT_thrS`, `CompanionTheory.Zuck.zuckDualT_thrS`, STATEMENT-READ; `PI.ZuckTensor.TensorDS` read in full: toSum, ofSum, inequiv, the set Sm of indices s with mu+e_s a Harish-Chandra parameter).
  - The ten statements `BranchingSupport.HypsG` (all components STATEMENT-READ: `InputsG` = DecLow, DecInf, KFinSmooth, RankOneG; `PI.SmoothCyc`; `InfCharG`; `DSExistG`; `ZuckG`; `PoulsenG` with `IsInvForm`; `HCFdegG`; `TensRaw`), proof `CompanionTheory.PieriExpansion.hypsG_of_zuck` PROOF-READ. Printed as the list (i)-(x) in the proof of L4(a): (i) DecLow follows from the new Lemma L7(a) with theta_0 (my route; the Lean proves it via `DecS.decay_low_range`, PROOF-READ, through `DecS.decay`); (ii) DecInf: STILL OPEN; (iii) A.6.2(a); (iv) P8.S4.R31(B) (route checked: `rank_one_pieri` -> `M1.be_rank_one` -> `Mult1.thmM`, rhq path); (v) classical density argument written (Appendix A request for the density of K-finite vectors among smooth vectors), pointer `smooth_cyclic_vectors`; (vi) A.6.7(a) with A.6.1(b); (vii) A.6.1(b); (viii) Zuckerman (Pieri form for exterior powers and the dual), pointer `zuckerman_gap`; (ix) Poulsen (Appendix A request), pointer `poulsen_discrete_series`; (x) A.6.1(e) (Lean: formal degree = c times fdegHC, c > 0).
  - (I1): WRITTEN (kinds (2)+(3)): from (vii) and the numerics of Num (`GlobalTheory.T.numericalFamily_shape_gaps`, STATEMENT-READ); `Gp91.WG.family_through_discreteSeries` PROOF-READ; `CompanionTheory.WaveGrid.WEnd.wave_inputs_of_hypotheses_global` PROOF-READ, `WEnd.In91` STATEMENT-READ.
  - (I2) and DecInf: kind (5) STILL OPEN, new Ledger item (L1). Lean read: `Gp91.WG.bigCellDerivativeExpansion_of_isDS_of_coefOf` (PROOF-READ, 14 lines; calls `familyDerivativeExpansion_of_isDS_of_coefOf` and `big_cell_expansion_of_family`, not opened), `Gp91.WG.momL_le` (first 60 of 165 lines read: induction on a with the Pieri supplied data `suppliedData_existsW`, `exists_tauL`, `tau_boundL`, `sup_norm`), `DecS.decay_infinite_range` (PROOF-READ, 6 lines; calls `decay`, not opened).
- (L3) Coefficient continuity CoefCC1. Kind (4), REAL ARGUMENT WRITTEN: new Lemma `res:P8.S5.R14.L7` (decay by induction through the tensor theorem; regularity of K-finite coefficients) and the proof of L4(b) rewritten (numerics: X = |c_3| thr, theta_0 + X + 1 < C_gc gp, A_0 <= X). Lean PROOF-READ: `CompanionTheory.WaveGrid.Tied.coefCC1_of`, `CompanionTheory.WaveGrid.kDecay_of_gap`, `MainStatements.BetaInf.kDecay_of_zuckT`, `MainStatements.BetaInf.decay_J`, `CompanionTheory.CapEig.capelli_coefficient_continuity`, `CompanionTheory.CapEig.capelli_coefficient_smooth`, `CompanionTheory.WaveGrid.Coef.kfin_inCC`, `CompanionTheory.D.Upq.Sm.GoodSub.words`, `CompanionTheory.WaveGrid.Coef.thr_conv`, `CompanionTheory.WaveGrid.Tied.thrX_le_gapY`, `CompanionTheory.WaveGrid.Tied.cube_le_gap`. STATEMENT-READ: `CompanionTheory.LimBd.Main.ZuckT`, `KDecay`, `CoefCC`, `CoefSmooth`, `PI.KFinSmooth`, `CompanionTheory.WaveGrid.Coef.kfin_wsp`, `CompanionTheory.CapEig.lw_cf`, `rw_cf`, `CompanionTheory.D.Upq.Sm.coef_bound_uniform`, `Formalism.FourierDecayAlt.P.JCx2.sq_inCC_mono`, `Formalism.FourierDecayAlt.B.CCle`, `B.dLR`, `B.unitLie`, `PI.ZuckTensor.GapAtLeast`, `Formalism.MainNotions.BigCellDensity.A0`, `CompanionTheory.WaveGrid.Coef.thrX`, `CompanionTheory.WaveGrid.Tied.gapY`.
  Statement of L7 against the Lean: (a) is `kDecay_of_zuckT` (hypotheses ZuckT t, m natural, A <= m, t + m < h; conclusion the decay bound), stated for the given sigma (the Lean KDecay quantifies over all discrete series with gap h; the printed proof does the induction over all of them, as `decay_J`); (b) is a correctly proved stronger form of `kfin_inCC` with `CoefCC`: its hypothesis is the decay of the coefficients of the given sigma only (the Lean proof of `capelli_coefficient_continuity` uses `hD` only for that sigma); KFinSmooth is A.6.2(a).
- (L4) Top-level identity (L5 Step 4(i)). Kind (5) STILL OPEN, new item (L2). `Formalism.L2.SG.Pf.BesselExpansion.topLevelBesselHypothesis` PROOF-READ at assembly level (65 lines; components and sizes listed in the Ledger). Note: the index marks `tieTopXk` and `topLevelBesselHypothesis` outside-cone, but `wLoc1N_of` (in the cone) calls `tieTopXk` (source read): the cone flag is wrong there.
- (L5) Rank-one integrability and non-vanishing. Kind (5) STILL OPEN, new item (L3). Sizes: `cell_big` (dom 7, cone 2570), `side_nz` (dom 5, cone 6329), `amp_core'` (dom 47); statements read.
- (L6) Existence of the tied top place datum. Kind (5) STILL OPEN, new item (L4). `TypeHC.exists_place` (cone 7612), `top_lift_exists` (dom 152).

Text changes outside the Ledger: the proof of L4 rewritten in the order (c), (a), (b); new Lemma L7 before L4; Ledger references in L5 Step 3, Step 4 and L6 renumbered ((L4), (L2), (L3)) and reworded "proved in the archive and not reconstructed here".

## DELEGATED TO THE FORMALIZATION (closure additions)

| declaration | read | why routine |
|---|---|---|
| `MainStatements.BetaInf.decay_J` | PROOF-READ | formal version of the written induction of L7(a) |
| `CompanionTheory.WaveGrid.Coef.kfin_wsp` | STATEMENT-READ | a K-finite coefficient is a finite sum of scalar coefficients times rank-one operators |
| `CompanionTheory.CapEig.capelli_coefficient_smooth` | PROOF-READ | smooth vectors give locally smooth coefficients |
| `CompanionTheory.D.Upq.Sm.GoodSub.words` | PROOF-READ | finite-dimensional K-stable span of Lie words, bounded images |
| `CompanionTheory.CapEig.rw_cf`, `CompanionTheory.CapEig.lw_cf` | STATEMENT-READ | derivatives of coefficients are coefficients of the d sigma(X)-images |
| `CompanionTheory.D.Upq.Sm.coef_bound_uniform` | STATEMENT-READ | uniform constant on a finite-dimensional space, by a basis |
| `CompanionTheory.CapEig.capelli_coefficient_continuity`, `CompanionTheory.WaveGrid.Coef.kfin_inCC` | PROOF-READ | assembly of L7(b) |
| `CompanionTheory.Zuck.zuckT_thrS`, `CompanionTheory.Zuck.zuckDualT_thrS` | STATEMENT-READ | classical (Zuckerman), proved in the archive |
| `CompanionTheory.PieriExpansion.hypsG_of_zuck` | PROOF-READ | conjunction of the ten statements |
| `CompanionTheory.D.Upq.Sm.smooth_cyclic_vectors` | STATEMENT-READ (via `PI.SmoothCyc`) | classical density statement, proved in the archive |
| `CompanionTheory.Zuck.zuckerman_gap` | STATEMENT-READ (via `ZuckG`, `TensRaw`) | classical (Zuckerman, Pieri form), proved in the archive |
| `CompanionTheory.PieriExpansion.poulsen_discrete_series` | STATEMENT-READ (via `PoulsenG`, `IsInvForm`) | classical (Poulsen), proved in the archive |
| `GlobalTheory.T.numericalFamily_shape_gaps` | STATEMENT-READ | entries move by at most q_0; numerical |
| `Gp91.WG.family_through_discreteSeries` | PROOF-READ | choice of the family from DSExistG |
| `CompanionTheory.WaveGrid.Tied.thrX_le_gapY`, `CompanionTheory.WaveGrid.Tied.cube_le_gap` | PROOF-READ | polynomial comparisons |
| `CompanionTheory.WaveGrid.Coef.thr_conv` | PROOF-READ | A_0 <= abs(c_3) thr |
| `Formalism.FourierDecayAlt.P.JCx2.sq_inCC_mono` | STATEMENT-READ | monotonicity of C(A,m) in A (norm >= 1) and in m |
| `CompanionTheory.WaveGrid.Tied.coefCC1_of` | PROOF-READ | assembly of L4(b) |

## Build (closure)

`python build_section.py .../P8_S5_f.tex --name P8_S5_f_close`: OK, 21 pages, 0 undefined control sequences, 40 undefined references (results of other files), 2 overfull boxes (max 49pt). Every cref target is in this file or in the label index.


## DELEGATED TO THE FORMALIZATION (Pass 2 additions)

| declaration | read | why routine |
|---|---|---|
| `CompanionTheory.FamilyDerivativeExpansion.DecS.room` | PROOF-READ | $\vartheta_{\rm thr}(\epsilon)+\ceil{a(h)}<h$ when $h\ge120N^3$ |
| `ReciprocityTheory.ChartRestriction.DS.DecInf.decSm`, `DecS.decayM`, `DecS.decay` | STATEMENT-READ / PROOF-READ (`decay`, `decayM`) | tensor-induction decay on smooth vectors for exponents $b\le a(h)$ |
| `Gp91.WG.familyDerivativeExpansion_of_isDS_of_coefOf`, `BigCellExpansionOfSubadditive.big_cell_expansion_of_family`, `Gp91.WG.bigCellDerivativeExpansion_of_isDS_of_coefOf` | PROOF-READ (`bigCellDerivativeExpansion_of_isDS_of_coefOf`, `big_cell_expansion_of_family`) / STATEMENT-READ (`familyDerivativeExpansion...`) | family derivative expansion from `HypsG` and passage to big-cell expansion (`L9 (ii)`) |
| `Gp91.WG.suppliedData_existsW`, `exists_tauL`, `tau_boundL`, `sup_norm`, `supplied_pieriL`, `GlobalTheory.TopNum.top_num`, `GlobalTheory.FamilyDegreeRatio.degree_ratios` | STATEMENT-READ (used in `momL_le`, PROOF-READ) | Pieri transition data, height and formal-degree ratio bounds in the induction of `momL_le` (`L9 (iii)`) |
| `Formalism.FourierDecayAlt.P.exists_isotropic_frame`, `isotropic_vectors_linear_indep`, `relevant_points_holds` | PROOF-READ (top level in `topLevelBesselHypothesis`) / STATEMENT-READ | isotropic frame representative, top-vector integral identity, and relevance of positive-gauge points (`L8`) |
| `Formalism.MainNotions.BigCellDensity.root_measure_of_mu_R`, `quotient_exists`, `K_finite_decay`, `orbJ_eq`, `orbital_norm_independence`, `repIndep_of` | PROOF-READ (`orbJ_eq`, `orbital_norm_independence`, `quotient_exists` tail) / STATEMENT-READ | root-measure normalisation, quotient measure disintegration, Weil identification, and representative invariance (`L8`) |
| `Formalism.MainStatements.RankOne.big_int`, `cell_big`, `MainNotions.S.Pv.AmpDDPf.cell_convergence`, `cell_small`, `amp_core'`, `nz_translate`, `side_nz`, `k_finite_dense` | PROOF-READ (`cell_big`, `cell_small`, `side_nz`, `amp_core'` main) / STATEMENT-READ | cell integrability bounds, Schur/Fubini factorisation, and non-vanishing on translates (`L10`) |
| `Formalism.FourierDecayAlt.P.top_lift_exists`, `setting_with_prescribed_data_exists`, `exists_normalized_tower`, `exists_level_tower`, `HaarMassHermitianCurvature.frame_of`, `frameVec_facts`, `CompanionTheory.D.Inhab.IsDataInh.haar_glev_last`, `isData_of_place`, `type_projectors_exist`, `CompanionTheory.WaveGrid.TypeHC.exists_place` | PROOF-READ (`TypeHC.exists_place` in full) / STATEMENT-READ | six-step construction of a tied top place datum (`L11`) |

## CLOSURE (PASS 2)

Closing editor, Pass 2 (job P8_S5_c+2). All four remaining Ledger items (L1)--(L4) of `rem:P8.S5.R14.ledger` have been resolved, and the Ledger remark has been removed (`ledger_remarks_before = 1`, `ledger_remarks_after = 0`):

- **(L1) Input (I2) and infinite-range decay (`L4 (a)`)**: Resolved via new Lemma `res:P8.S5.R14.L9` (before `L4`), following `DecS.decay_infinite_range`, `DecS.decay`, `DecS.decayM`, `DecS.room` (PROOF-READ), `Gp91.WG.bigCellDerivativeExpansion_of_isDS_of_coefOf` (PROOF-READ), and `Gp91.WG.momL_le` (PROOF-READ, all 165 lines: induction on $a$ using Pieri transition data and formal degree ratios). `L4 (a)` item (ii) and "(I2)" now cite `L9`.
- **(L2) Top-level identity (`L5` Step 4(i))**: Resolved via new Lemma `res:P8.S5.R14.L8` (before `L5`), following `Formalism.L2.SG.Pf.BesselExpansion.topLevelBesselHypothesis` (PROOF-READ in full, 65 lines), `orbJ_eq` (PROOF-READ), `quotient_exists`, `orbital_norm_independence` (PROOF-READ), `exists_isotropic_frame`, `isotropic_vectors_linear_indep`, `relevant_points_holds`, `root_measure_of_mu_R`, `K_finite_decay`, and `repIndep_of`. `L5` Step 4(i) now cites `L8`.
- **(L3) Rank-one integrability and non-vanishing (`L6 (a)`)**: Cones 2570 and 6329 (>1500). Resolved by writing the chain of intermediate statements as new Lemma `res:P8.S5.R14.L10` (before `L6`): (i) `cell_big` & `big_int`, (ii) `cell_small` & `cell_convergence`, (iii) `amp_core'`, (iv) `side_nz` & `nz_translate` & `k_finite_dense` (all top-level proofs PROOF-READ). `L6` Steps 2 and 3 now cite `L10`.
- **(L4) Existence of the tied top place datum (`L5` Step 3)**: Cone 7612 (>1500). Resolved by writing the six-step chain inside `CompanionTheory.WaveGrid.TypeHC.exists_place` (PROOF-READ in full, 43 lines) as new Lemma `res:P8.S5.R14.L11` (before `L5`): `top_lift_exists`, `setting_with_prescribed_data_exists`, `exists_normalized_tower`, `exists_level_tower`, `frame_of`/`frameVec_facts`, `haar_glev_last`/`isData_of_place`, `type_projectors_exist`, and `TypeHC.exists_place`. `L5` Step 3 now cites `L11`.

Build after Pass 2 closure: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S5_f.tex" --name P8_S5_f_close`: OK, `pages=24` (+3 pages), `undefined control sequences: 0`, `multiply defined labels: 0`, `undefined references: 43` (all verified in `label_index.tsv` or local to the file).


## PASS 2 REFEREE

Independent Pass 2 referee audit completed (`reviews/closure/P8_S5_f.referee2.md`).
- Audited `res:P8.S5.R14.L8`--`L11` statements and proofs, plus updated proofs of `L4`, `L5`, `L6`, against Lean (`topLevelBesselHypothesis`, `TopLevelBesselHypothesis`, `tieTopXk`, `orbJ_eq`, `DecS.decay_infinite_range`, `DecS.decay`, `DecS.room`, `DecInf.decSm`, `bigCellDerivativeExpansion_of_isDS_of_coefOf`, `BallW.CoefOf`, `momL_le`, `WEnd.In91`, `cell_big`, `cell_small`, `amp_core'`, `rankOne_core`, `side_nz`, `gap_arith`, `TypeHC.exists_place`, `TopLiftExists3`).
- Repairs made in `P8_S5_f.tex`:
  1. `L9` (ii)–(iii): restated (ii) with the exact `Num`, $\mathsf T,\mathsf T'$, $\norm{\nu_0}_1+(r_S+1)a_1+(r_S+1)(r_S+2)\le q_0$, and coefficient-of-translates (`BallW.CoefOf`) hypotheses; restated (iii) for the unshifted discrete series $\sigma_\lambda$ with $j_\varpi(f)$ (and updated $j_L\mapsto j_\varpi$ in (iii)'s proof).
  2. `L10` (iii): separated $\Psi_0(g,\nu)$ (in $d_\sigma^{-1}O_L$) from $\Psi(g,\nu)=d_\sigma\,\Psi_0(g,\nu)$ (in $O_L=\Lambda_\ell\Lambda_{\ell'}\Psi$), and clarified $P^*(W_p),Q(W_q)\subseteq\mathcal H^\infty$; added `\LeanRef` to `gap_arith` in (i) proof.
- Build after repair: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S5_f.tex" --name P8_S5_f_g`: OK, `pages=24`, `undefined control sequences: 0`, `multiply defined labels: 0`, `missing cref targets: 0`.

## EDITORIAL, 2 DEC 2026

- Appendix A citations. `res:A.6.26` (j = 1; gap hypothesis since vartheta_0(n,eps) >= 2n) in the proof of `res:P8.S5.R14.L4`~(c) (Zuckerman reference dropped) and for Lambda^l C^N and its dual in (a)(viii). `res:A.6.25`~(b) (density of K-finite vectors in the smooth vectors) in (a)(v) of the same proof (Wallach reference dropped) and in the proof of `res:P8.S5.R14.L10`~(iv), where it replaces `res:A.6.2`(a) (which gives density in H only). `res:A.6.24`~(c) (Poulsen) in (a)(x).
- Requests. FROM P8_S4_g (L1 derivation): obsolete (`rem:P8.S5.R14.ledger` no longer exists; (I2)(a) is `res:P8.S5.R14.L9`~(ii)). FROM P8_S4_g (L6(a) alignment): already satisfied (L6(a) matches `Formalism.MainNotions.FrameBoundFromBesselTorus.OneBesselTor`, read with src, with C_gf = 100). FROM P8_S4_g (L5 Step 1): obsolete, informational (the Ledger of `res:P8.S4.R31` now has items (L1)--(L3) and lives in P8_S4_g). FROM P8_S5_g (label_index): not for this file. FROM P8_S4_g pass 2: carried forward; obsolete here.
- No printed statement changed.
Build `--name P8_S5_f_ed2`: OK, 24 pages, 0 undefined control sequences, 0 multiply defined labels; every \cref target of the file exists in some section file (checked by script).
