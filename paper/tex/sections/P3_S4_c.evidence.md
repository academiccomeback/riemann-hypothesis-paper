# Evidence for P3_S4_c (units P3.S4.R22 to P3.S4.R30, file order)

Chunk 3 of 3 of Part III, Section 4. Body file: `E:/Riemann Hypothesis/paper/tex/sections/P3_S4_c.tex`.
Lemmas added before units (numbered `res:<unit>.L<k>`): `P3.S4.R22.L1`, `P3.S4.R22a.L1`, `P3.S4.R25a.L1`, `P3.S4.R25a.L2`.
Notation added locally (to be confirmed by the editors): `V_0(u)` for the space of `M_u` (R21a calls it `V_u`, which clashes with R14's `V_u` = space of `N_u`); `V(N_u)` for the space of `N_u`; `\Xi_u(w,v)` for the summand of (L4); `\Upsilon=\exp(x^{\eps/2})` (Lean's `S`; the letter S is the support); `C_orb`, `c_seg` (Lean's orbit constant `Ce`, which clashes with the extra constant `C_e`).

Typographical note: the remaining overfull boxes (max 105pt) are all `\Lean{...}` lines with single Lean names longer than the line; the `\Lean` macro sets them in an unbreakable typewriter font.

---

## P3.S4.R22.L1 (new lemma: the local length at the level prime)
- `Formalism.BasicNotions.D7.lenLoc_atT` — STATEMENT-READ; proof partly read (it reduces to `FBC.length_valuationRing`, not read). The printed proof is a standard localisation argument (exactness of localisation, commuting with intersections), equivalent route.
- `Formalism.BasicNotions.D7.Sram_eq` — PROOF-READ (S^ram(w) is the localisation of L_0 ∩ V^ram).
- `Formalism.MainNotions.J.lenAtT`, `J.LenAtT` — PROOF-READ (one line).
- Used by R22 (e) and R26 (d) (Lean `lenLoc_atT_zero` also uses `D.lenLoc_atT`).

## P3.S4.R22 (level-prime package) — Ready A
- `Formalism.MainNotions.J.lemma_five_one_of_theorem_two` — PROOF-READ (constant 4·9 = 36; threshold max(x0,x1,x2,x3,4,xF+1)).
- `Formalism.MainNotions.J.division_rank_slopes_of_lines` — PROOF-READ (all of (d), (e); Bernoulli step; d_u = 0 case via x/0 = 0).
- `LocalQuadraticParts.adm26`, `LevelTFamily`, `J.LvlF`, `family_property_and`, `CongruenceLatticeLengthBound`, `TuSize`, `NuAtTDef`, `J.LevelPrimeSizeBounds`, `J.sum_lwP_e_le` — STATEMENT-READ/PROOF-READ (definitions; `sum_lwP_e_le` proof read).
- `J.RamifiedRankLines`, `lvlF_of` — PROOF-READ. `D7.locSpan` — PROOF-READ.
- `J.numsL_wtsL_fam`, `fifthLevelSizes_of_weights`, `levelPrime_setting_of_sizes` — STATEMENT-READ (they are R21b).
- DISAGREEMENT (sketch vs Lean, followed Lean): in (L2), (L3) Lean's lattice is `ramLat` = M_u ∩ V^ram with the frame of M_u, while (a)–(e) use `MuH` = M^ram with the frame of N_u; the sketch wrote M^ram in (L2). Printed as in Lean; equality of slopes by R21a (2).
- Results used not in deps: R22.L1 (new).
- Budget line added (INFERRED from R21 (c) and b' ≤ a/k for large x).

## P3.S4.R22a.L1 (new lemma: lengths under a twisted Hecke pair)
- `Formalism.HermitianLattices.RamifiedHeckeModels.lemma_c_twist_ramified`, `LemmaC_twist_ram`, `LemmaC_twist`, `lemma_c_under_twist`, `length_quotient_bound_general` — PROOF-READ. (`length_quot_le_of_pow_smul`, the bound length(S/T) ≤ e·rk S when ϖ^e S ⊆ T, STATEMENT-READ; standard.)

## P3.S4.R22a (congruence-length bound from level-zero integrality) — Ready B, now PROOF-READ
- `Formalism.L2.GlobalTheoryTheory.LocalLatticeBases.congruence_no_kernel_minimal` — PROOF-READ (lines 75–159, both cases).
- `hecke_ramified_lattice_stable_length`, `rational_level_zero_of_integral` — PROOF-READ.
- `product_first_zeroth_parts.LemmaC_core`, `exists_unif`, `S_fg`, `finrank_S_le`, `finrank_Vl`, `UR`, `DR`, `UR_spec`, `DR_spec`, `gR`, `GR`, `gR_spec`, `GR_spec`, `GR_pow_spec`, `Nlam_eq`, `mem_VV`, `len_comp_le`, `len_list_le`, `len_pow_le`, `entry_le`, `aTop_le_amax`, `bTop_le`, `wsum_le`, `twist_le`, `tL_eq_map`, `rat_of_into`, `Rat0`, `Into`, `descend`/`descend_spec`, `imgL_eq_map` — PROOF-READ.
- Definitions `SecondBranchInclusionLength`, `HeckeIntegralLevelZero`, `HeckeRamifiedLevelZero` — read; statement as in sketch.
- Note: the Hida setting is used only for b_top ≥ 0 at top places; k ≥ 2 from the ranks.
- Results used not in deps: R22 (notation Ξ; earlier in file), R22a.L1 (new), R02 (P9) (ε_u carries a basis to a basis, Lean `emb_basis`).

## P3.S4.R22b (rank line and maximal slope from a free torus action) — Ready B, now PROOF-READ
- `product_first_zeroth_parts.division_side_conditions_at_sizeData`, `rank_line`, `rank_nat`, `muMax_line'`, `muMax_line`, `ramL_ne_bot`, `finrank_ramSub`, `FreeT`, `FreeT.key`, `SlopeLine`, `family_property_and` — PROOF-READ.
- `Formalism.LogVandermondeBounds.product_first_zeroth_parts.finrankFiberSumZero` and `ramSub` — STATEMENT-READ (proof via `exists_equiv`, `finrank_core` not read). The printed count (orbits × regular representation, tensor factors, common kernel of the norm idempotents) is a standard argument written for the exposition; it proves the same statement (r_u (T-1)^f = d_u (T-2)^f).
- DISAGREEMENT: as for R22, the maximal-slope statement in Lean is for `ramLat` (M_u ∩ V^ram, frame of M_u); printed so, with the M^ram form noted via R21a (2).
- Results used not in deps: P3.S1.R06 (monotonicity of μ_max; Lean `OrthogonalSumAlt.muMax_mono`), R02 (P9).

## P3.S4.R22c (the level-zero facts at the level prime) — Ready D
- Printed: the conditional proposition actually established, "(F1) free action, (F2) slope line, (F3) hypotheses of R22a, eventually at Hida words ⇒ (L1)–(L4) eventually", proof by R21b (i), R22b, R22a.
- `Formalism.L2.DIV.LvlWire.level_lines_of_form_tie`, `lvlF_of_ties`, `transposed_slope_of_form_tie`, `slope_no_collision_of_form_tie`, `ramified_level_zero_holds` — PROOF-READ (wiring, LvlWire.lean 15–31).
- `Formalism.MainNotions.RT.slope_free_branch_family`, `FreeTT`, `SlopeLineT`, `SecondBranchIntegralityUnderForms`, `ConcreteFormsLevelZero` — PROOF-READ (LemmaBSecondBranchOfLength.lean 12–19, 77–85). `Formalism.MainNotions.FamU` — read.
- `Formalism.MainNotions.freeTT_holds`, `slopeLineT_holds` — PROOF-READ at term level (2 lines each: they call `LocalLatticeBases.freeT_0` and `slopeLine_0`, NOT read).
- `second_branch_all_members`, `integral_at_t0_lattice`, `hecke_ramified_zero_all`, `RT.hI_tied` — STATEMENT-READ only.
- DISAGREEMENT: the first root's Lean statement is `FamU Fm ConcreteFormsLevelZero → TuSize Fm → J.LvlF Fm`; the printed proposition replaces `ConcreteFormsLevelZero` by the three hypotheses (F1)–(F3) that the five closed theorems derive from it. The printed statement is the established part.
- LEDGER (Remark `rem:P3.S4.R22c.ledger`): unproven in the paper that (F1)–(F3) hold eventually in the families used. Lean entry points: `Formalism.L2.DIV.LvlWire.lvlF_of_ties` (family level, via `family_conditions_of_layer_two` from `RealPlaceSecondLayerConditions`), `Formalism.MainNotions.freeTT_holds`, `Formalism.MainNotions.slopeLineT_holds` (dom 271), `Formalism.L2.GlobalTheoryTheory.LemB.second_branch_all_members` (dom 212), `PI.IntegralAtBasePointLattice.integral_at_t0_lattice` (dom 87), `Formalism.L2.GlobalTheoryTheory.UnramifiedTrace.hecke_ramified_zero_all` (dom 208). Predicates not unfolded: `FormsTwistCompatibilityFamily`, `admS`, `SecondBranchIntegralityUnderForms`, `IntegralityLevelZeroUnderForms`, `RealPlaceSecondLayerConditions`.
- Results used not in deps: R21 (c), R22 (labels (L1)–(L4)).

## P3.S4.R23 (commensurability, full rank, positivity) — Ready A
- `Lnk.mem_of_locally`, `Lnk.exists_common_mul`, `Lnk.locLe_zero`, `Lnk.place_over'`, `Lnk.NuAtT`, `Lnk.nuAtT_of`, `Lnk.nu_le_mram`, `Lnk.exists_free_prime`, `Lnk.nuCommens_of` (LinkPk.lean 23–162) — PROOF-READ.
- `Lnk.NuCommens`, `Lnk.mramSpan`, `Lnk.nuFull_of`, `Lnk.nuFullF_of` (TopDensityNGeSixteen.lean 1579–1659) — PROOF-READ.
- `nuCommensF_min`, `muRank_min` (LinkMin.lean 652–691), `J.MuRank`, `NuFullF` — PROOF-READ.
- `Places.nuLat_span`, `Places.rk_nuLat`, `Places.rk_nu`, `D7.NuFull.rank` — PROOF-READ; `D7.NuV_finrank`, `D7.MramL_fg` — STATEMENT-level (data facts: dim V(N_u) = r_u; cited as R14/R21a (2)).
- `GlobalTheoryTheory.jnt_duS_pos_of_proviso`, `two_lt_level_prime` — PROOF-READ.
- Disagreements as recorded in the blueprint note (family form needs only the inclusion of (L4)); none new.

## P3.S4.R24 (exact slope of N_u, bound for μ_max) — Ready A
- `Places.mu_eq`, `Places.muMax_le` (PlacesP.lean 129–238) — PROOF-READ.
- `J.mu_diff`, `J.log_absNorm_Iu`, `J.Iu_ne_zero` — PROOF-READ. `DV.NuDef`, `DV.NprimeDef`, `DV.Iu` — read.
- `mu_index_sum` (P3.S1.R05), `mu_frac` (P3.S1.R04), `muMaxDef_mono`, `muMaxDef_fractional_le`, `le_prod_smul` (P3.S1.R06) — STATEMENT-READ (other units).
- Note: Lean `mu_frac` takes N = I·M finitely generated and non-zero; the printed proof derives finite generation of N^0 = I_u^{-1} N_u (equivalent).
- Results used not in deps: R02 (P7) (frames invertible, Lean `div_good`).

## P3.S4.R25 (slope shift; the slope-shift link) — Ready A
- `J.round_le`, `J.sg_eq_zero`, `J.nprimeMu_at`, `J.nprimeMuR_at`, `J.linkMu`, `J.muTu_of_sizeTu`, `J.muDGam_of_fact`, `J.muZero_of_linkDIV`, `J.linkMu_of_linkDIV`, `J.log_DGam_le`, `J.fN_le`, `J.log_T_le`, `J.log_g_le`, `J.log_d_le`, `J.xn_le_Xpp`, `J.x_le_Xpp` (SumLogPrimeFactorsLe.lean 340–783) — PROOF-READ.
- `muTu_of_tuSize` (MuTuOfTuSize.lean 27–41) — PROOF-READ.
- `Formalism.SlopeId.linkMu_of_full`, `linkMu_of_sizes`, `muTu_of_size`, `muDGam_of_size`, `muFG_of_full`, `muZero_free` (SlopeId.lean) — PROOF-READ (now opened; the census note said not opened).
- `LinkMu`, `NprimeMuR`, `MuTu`, `MuDGam`, `MuZero` — read.
- ROUTE / DISAGREEMENT: Lean's `SlopeId.linkMu_of_full` uses `muTu_of_size`, which gives C_T = 2|C_Tu| (constant C = 2(log 4 + 3 + 2|C_Tu| + 10|C_D|)); the printed (C) uses the route of `muTu_of_tuSize` (x^{ε/100} ≥ C_Tu eventually, then `log_T_le`), which gives C_T = 2 and the sketch's constant 2(log 4 + 3 + 2 + 10|C_D|). Both PROOF-READ; the existence statement is the same.
- The bound fN_m log(fN_m) ≤ 8X'' (≤ 10X'') follows `fN_le` (Lean proves ≤ 10X'').
- Results used not in deps: R02 (P1) (m ≤ f), R03 (S10) (F vanishes above X''); Mathlib `primorial_le_4_pow`.
- Budget line added (INFERRED: x·X_flat ≤ b for large x).

## P3.S4.R25a.L1 (new lemma: counting tops on a good orbit)
- `master_orbit_sizes_hold`, `segment_count_log_bounds`, `bc_size`, `bc_size_real`, `logBoundConstant`, `period_ge_three_gap_eventually`, `CornerGLContinuity.OrbitSizeBounds` — PROOF-READ.
- `Formalism.GrowthSums.Top.topCount` / `TopCount` — STATEMENT-READ; its proof `top_count_holds` (77 lines) and `next_even_top_holds` NOT read. The printed proof of the two counting inequalities (n' ≤ |P|G' from condition (B), |P|G' ≤ N_1(n'+G') from condition (C)) is written for the exposition from the definitions `cell`, `Marked`, `CondTiles`, `CondIntervals`, `window`, `IsGoodOrbit`, `goodG'`, `orbitWindowCount` (all read). Different route possible; statement identical.
- `vertex_count_eq_card_tops` — STATEMENT-level (N_v = |Pos|), proved in text from R16a (β constant on cosets).

## P3.S4.R25a.L2 (new lemma: the size package)
- `bt_H` (structure, 22 fields), `bt_H_of` (TopChoiceBounds.lean 3561–3758), `bt_H_ev` — PROOF-READ; helper lemmas `bt_pw`, `bt_sq`, `bt_loga`, `bt_q`, `bt_48`, `bt_48'` read.
- Size conditions used: (Z1), (Z3), (Z10), (Z11), (Z17) of R05.

## P3.S4.R25a (cut sizes) — Ready B, now PROOF-READ
- `family_exponent_sizes_hold` (4455–4501), `bt_at`, `bt_II`, `bt_I`, `bt_O`, `bt_O_of`, `bt_NB`, `bt_C`, `bt_cand`, `bt_good`, `bt_real_tII`, `bt_real_DII`, `bt_real_tI`, `bt_real_NE`, `bt_real_br`, `bt_fin`, `bt_DIS`, `bt_chain`, `bt_logb_le`, `mul_div_le_div_of_le`, `mul_rpow_neg_le_div`, `density_sum_le_two_div`, `bt_nN`, `pow_sum_le_pow_eight`, `mul_pow_add_pow_le_pow_eight`, `mul_le_of_density_bounds`, `initial_constant_bounds`, `vertex_density_lower_bound`, `bt_rG`, `bt_k`, `bt_a` — PROOF-READ.
- `CornerGLContinuity.CutSizes`, `FamilyCutSizes`, `G.EpDef` — read.
- Constant printed: C = 6K_tII r_G + 5r_G + K_DII + 2K_κ1 + K_κ2 + K_DI + 6 + (max(C_e,0)+1) (Lean `bt_C K r_G (max(C_e,0)+1)`).
- Results used not in deps: R08a (A5) (axiom ep(p) = ⌈C_e f k² log_p a⌉, Lean `EpDef`/`ex.ep_def`), R25a.L1, R25a.L2 (new).

## P3.S4.R26 (facts about τ and io) — Ready A
- `Places.exists_tau_eq_natCast`, `VV_empty_of_ge`, `tau_eq_zero_of_le`, `mertens`, `size_alt`, `sizes_at`, `ta_le` (PlacesP.lean 441–633), `lenLoc_atT_zero` (260–284) — PROOF-READ.
- `Lnk.kapv_nonneg`, `Lnk.Sig_nonneg`, `Lnk.Sv_nonneg`, `Lnk.ioP_nonneg`, `Lnk.IOsum_nonneg` (FrameCodeOfAdditive.lean 95–136) — PROOF-READ.
- `tau_sum_family_of_mertens`, `stmtFTa_proved` (4018–4089), `bt_Ta_at`, `bt_tau_pt`, `bt_sum_by_prime`, `bt_sumNv`, `tauP_nonneg`, `bt_bo`, `bt_X'S` — PROOF-READ.
- `CornerGLContinuity.WeightSumBound`, `FamilyWeightSumBound`, `MertensBound` — read. Note: `tau_sum_family_of_mertens` takes the Mertens bound as a hypothesis, discharged by `Places.mertens` (from `LogFactorialBounds.sum_primesLE_log_div_le`, STATEMENT-READ: Σ_{p≤n} log p/p ≤ log n + log 4). The printed text derives that bound in two lines (log N! and the primorial bound) and cites A.1.4 by name; A.1.4's listed form (with +4) is weaker than the form used.
- Results used not in deps: R08a (A5) (κ_I is an infimum of non-negative numbers, `KapIDef`; explicitness of E, `EDef`), R22.L1, R03 (S4), R09 (F10).
- Budget line added for Ta (enters only through the deficit; from R27/R28).

## P3.S4.R27 (weight-partition arithmetic) — Ready A
- All of `WeightedSlopeExcessDecomposition.lean` (lines 1–206: `weightedSlopeExcess_decomposition`, `unit_weight_partition`, `deficit_bounds`, `truncatedLength_bound`, `le_muN_of_hypLow`, `le_muN_of_hypLow_of_hypLow2`, `lower_bound_simplified`, `claimHigh_valid`) and `ClaimGaFree.lean` lines 1–104 (definitions `sgw`, `Ga`, `Fo`, `Ee`, `Sg`, `Ta`, `IO`, `be`, `BeSum`, `HypLow`, `HypLow2`, `HypHigh`, `ClaimLow2`, `ClaimHigh`, `ClaimDe`) — PROOF-READ. Self-contained (Mathlib only), as the note says.

## P3.S4.R28 (slopes of N_u against M_u) — Ready A
- `Places.placesF_min'` (PlacesMin.lean 23–120), `Places.places_at_of` (PlacesP.lean 297–435), `Lnk.slopesN_at_of`, `Lnk.slopesNF_of` (TopDensityNGeSixteen.lean 1529–1547) — PROOF-READ.
- `Lnk.SlopesN_at`, `LoU`, `IOsum`, `Places_at`, `PlacesF`, `SlopesNF`, `suppT`, `lE`, `LinkG_at` — read.
- Disagreements as in the blueprint note (sharp form printed, recorded form with +C m B_0 derived); none new.
- Budget remark: the term C·IO is not estimated in this section (stated in the text).

## P3.S4.R18 (division link, twisted-place budget) — definition, Ready A
- `LinkDIV_at`, `LinkDIV`, `LinkDIVt`, `DIVinN_at`, `DIVinN`, `BesselId`, `etaSum`, `LinkEta` (GlobalTheoremInputs.lean 36–95) — read in full; clause order (DIV1)–(DIV9) checked against `LinkDIV_at`.
- Other roots (`sFrame`, `OneMapIntoCC`, `D7.BuRational`, `D7.besS`, `D7.RRFull`, `N.LocsCoverTw`) — not re-read; taken from the statement pass of the blueprint note (SR there).
- The ninth premise `LinkEta` is omitted from (c) and recorded in Remark `rem:P3.S4.R18.eta` (STRATEGY S.3).
- (DIV4) written with the row space 𝖤, column space 𝖢_u and rational structures ȷ_u, ȷ_R, σ_0 of R02 (P8)/R15 (B_Q) (the sketch's 𝓜_u/𝓔 renamed to the paper's 𝖢_u/𝖤).

## P3.S4.R19 (near-orthogonality and irreducibility links) — definition, Ready B
- `LinkS`, `LinkS_at`, `hsDiagFull`, `GamOf`, `LinkIRR` — read in full; `S.dimPiU`, `S.dimPi` — read.
- LEDGER (Remark `rem:P3.S4.R19.ledger`): the predicate `IsHCTypeU` inside `Formalism.MainNotions.S.dimPiU` (unitary realisation of HC type) is not unfolded; entry point `Formalism.MainNotions.S.dimPiU`; it belongs to the Gram data (P6.S6.R43a).

## P3.S4.R20 (congruence-length link, Sha hypothesis, rank equality) — definition, Ready A
- `ShaFinOdd`, `vvTerm`, `etaSum`, `LinkN_at`, `LinkN`, `SmallLevelRankEq` — read in full. Others as in the blueprint note.
- Remark `rem:P3.S4.R20.lean` records the Lean reading (local data of the point, rational lengths of the row data).

## P3.S4.R29 (quotient-slope clause, form consumed by the frame bound) — Ready A
- `Formalism.L2.DIV.LvlWire.slope_lemma_division_side`, `nuFullF_of_lvl`, `muRank_of_lvl` — PROOF-READ (LvlWire.lean 39–49). `SlopeLemmaFamily`, `Conclusion4` — read (premise `Defs` discarded).
- Constant: C = max(36, C_μ, 4).

## P3.S4.R30 (lattice facts for the record) — Ready A
- `Lnk.lat_at`, `Lnk.Lat_at`, `Lnk.rrRankF_of`, `Lnk.dall_pos`, `Lnk.RRRankF` — PROOF-READ (index marks them outside the cone).
- `slope_le_max_slope` (P3.S1.R02), `bridge_dual_mu_holds` (P3.S1.R07), `D7.RRFull.rank`, `Rows.Data.D_eq` — STATEMENT-level.
- Added (c), the family form `rrRankF_of` (a root of the unit, not in the sketch).
- Results used not in deps: R02 (P7), (P8), R21 (E6).

---

STATEMENT PASS: no unit of this chunk was tagged Ready C; none performed. (R22c, Ready D: printed what is established, Ledger remark added.)

LEDGER ENTRIES:
1. P3.S4.R22c — hypotheses (F1)–(F3) not established in the paper; entry points `Formalism.L2.DIV.LvlWire.lvlF_of_ties`, `Formalism.MainNotions.freeTT_holds`, `Formalism.MainNotions.slopeLineT_holds`, `Formalism.L2.GlobalTheoryTheory.LemB.second_branch_all_members`, `PI.IntegralAtBasePointLattice.integral_at_t0_lattice`, `Formalism.L2.GlobalTheoryTheory.UnramifiedTrace.hecke_ramified_zero_all`.
2. P3.S4.R19 — `IsHCTypeU` in `Formalism.MainNotions.S.dimPiU` not unfolded (definition-level residual).

Page count reported by the harness: 26 pages (OK, 0 undefined control sequences, 111 undefined references to other sections as expected).

---

## REVIEW RESPONSES (referee pass, chunk P3_S4_c; report: `paper/tex/reviews/P3_S4_c.review.md`)

- F1 [major, notation of the level prime; clashes of epsilon_u and Xi_u]: FIXED. Preamble rewritten with the notation of R01c, R01d, R02, R14, R21a (emb_0, sigma_0, v_T, varrho_{T,v}, Nm_v, M^0_u, M^ram_u, B_w(0,v), S_w(0), V^ram(u), V_u, N^lambda_w(u), S^ram_w); R22.L1, R22, R22a, R22b, R22c, R23, R26 (d) rewritten in it; epsilon_u now only in the sense of R02 (P8); the summand of (L4) renamed Psi_u(w,v). Statements re-checked against `family_property_and`, `CongruenceLatticeLengthBound`, `adm26`, `congruence_no_kernel_minimal`, `FreeT`, `division_side_conditions_at_sizeData`.
- F2 [major, |lambda_0| undefined]: FIXED. |lambda| := signed sum of entries, defined in the preamble and in R22a (i); Step 5 says "bounding each entry from above". Lean: `product_first_zeroth_parts.wsum`, `wsum_le`, `twist_le` (PROOF-READ by referee).
- F3 [major, R23 (v) dimension]: FIXED. dim V_u = |b_u| = dim C_u = dim M^ram_u = r_u by R02 (P8) (Lean `D7.NuV_finrank` via `jN_basis`, `eMu`; PROOF-READ by referee). The same argument now justifies V^ram(u) != 0 in R22b (Lean `ramL_ne_bot`, `finrank_ramSub`, PROOF-READ).
- F4 [major, R30 (a) missing (D_L)]: FIXED. Cites P3.S1.R10l for (D_L) and P3.S1.R07 (Lean `bridge_dual_mu_holds` in `Lnk.lat_at`).
- F5 [minor, cross-references]: FIXED (R21a (4) for the Hida setting; R14 (c) for N^lambda_w(u); R01d (I5), (I6) for dim V_0 = d_u; Remark after R21a for equal slopes; R01c (b) for |v_T| = f; R06 (G)(v) and R16b (7); R08a (A6) for (N5) in R23 (B) and R28; P2.S4.R01b (1) for m <= 2n and k >= m+3).
- F6 [minor, gain-record notation; ceil vs ceil_+; ep without max]: FIXED in the intro paragraph before R25a.L1 and in R25a.L1, R25a.L2, R25a, R26 (VV, reps, greps, tp, tv, M_0, La(K), N^+, c_f, K_{kII}, c_*, bs_h, Sig, frak a/b_{t0}, tiles/cells/(GT)/(GI)/W_{n'}); R26 (a) now uses ceil(tv)_+ (R07a (j), Lean `G.tauP` with `Nat.ceil`); R25a (ii) uses max(0, ceil(.)) (R08a (A5)); the rounding step of R25a stated for ceil_+.
- F7 [minor, X'' vs X_flat_flat]: FIXED. X_{flat flat} = a/w_flat = x n X_flat (P2.S4.R01a; Lean `Scale.X''`, `Xpp_eq`) throughout; the preamble records that R16, R17 (chunk b) write X''. Editors: unify chunk b.
- F8 [minor, R18/R19/R30 notation]: FIXED. ph(y) for y log y - y; "the number written M(u) in R03"; (DIV4) written with bes_u of R02 and kappa_u, epsilon_u, s_E of R01e (X3), R02 (P8) (Lean `BesselId`, `D7.besS`: `⟪sEE F, Pu u (s_Cu⁻¹ (eMu u φ))⟫`); R19, R30 use C^S_u with kappa_u; V_u, V_R for the spaces of N_u, R.
- F9 [minor, Mathlib name; 4^N bound]: FIXED. R25 and R26 (e) cite Step 1 of the proof of P1.S4.R08; the Lean name was removed from the text.
- F10 [minor, STRATEGY cited]: FIXED. Remark after R18 cites P13.S6.R07 (Lean `linkDIVt_of_rowsF` begins `intro _ hN`; `linkDIVt_of_bridge_kernel` and `linkDIVt_of_rowsT` pass through it; PROOF-READ at term level by referee); its Lean names were removed from the text. Remark after R20 cites R01e (X6) and P0.S1.R06.
- F11 [minor, k_w; f.g. in R24 (b)]: FIXED. kappa_w in R24 (c) and R28; R24 (b) states that N_u = I_u N^0_u is finitely generated and non-zero before applying (a).
- F12 [minor, R27 letters]: FIXED. d_u -> d_N, J -> calligraphic J, q -> y in (Deficit); R28 sets d_M = d_u, d_N = r_u.
- F13 [minor, budget lines]: FIXED. R28: C IO bounded in the loss clause P14.S6.R08 (Lean `Lnk.Loss_at`: IO <= C |T| m b x^{e_L eps}; STATEMENT-READ by referee) and paid by |T| a; R29: budget line added (C m B_0 = 2C n m^2 b x^eps, term m 2nmb x^eps).
- F14 [minor, R22c Lean line]: FIXED. Lean line now lists all blueprint roots of R22c; one sentence after it says that the printed proposition is the established part of the first root (hypothesis "concrete forms at level zero" replaced by (F1)-(F3)). Ledger remark unchanged (justified; checked against LvlWire.lean 15-31 and `RT.slope_free_branch_family`).
- F15 [minor, local letters; extra hypothesis]: FIXED. R22a.L1 no longer assumes M torsion-free (as `LemmaC_twist_ram`); R22b uses Nm'_v, calligraphic K, calligraphic Q and no unused H; R23 (iii) uses N for the number of generators.
- F16 [minor, W5]: RECORDED. R22b (dimension of the common kernel of the Nm'_v; Lean `finrankFiberSumZero`, proof not read) and R25a.L1 (b) (the two counting inequalities; Lean `GrowthSums.Top.topCount`, proof not read) are independent arguments written for the exposition, not PROOF-READ against Lean; the referee checked both against the definitions (P2.S4.R05a (GT), (GI)) and they prove the Lean statements. Evidence status of these two sub-steps: INFERRED-equivalent (statement identical, proof independent).
- F17 [minor, k >= 2]: FIXED. R22a Step 5 cites P2.S4.R01b (1) (k >= m+3 >= 5; Lean `two_le_N`, `m_add_three_le_k`).

Rebuild after repair (`build_section.py ... --name P3_S4_c`): OK, 27 pages, 0 undefined control sequences, 146 undefined references (other sections; all are labels of written sections or blueprint ids), 19 overfull boxes (all `\Lean` lines). All 188 printed Lean names exist in the index.


---

## CLOSURE (closing editor, job P3_S4_a+2, 2026-11-30)

Ledger remarks before: 2 (`rem:P3.S4.R22c.ledger`, `rem:P3.S4.R19.ledger`). After: 0. The label `rem:P3.S4.R22c.ledger` is kept on an ordinary remark ("Where the hypotheses (F1) to (F3) come from") because `P14_S4_f.tex` cites it; the remark `rem:P3.S4.R19.ledger` is deleted and its label is kept inside Definition R19, at the new definition of a unitary realisation (no other file cites it; checked by grep over all sections).

### rem:P3.S4.R22c.ledger (3 items)
1. Derivation of (F1)-(F3) at a word in the Hida setting from "concrete forms at level zero" by the five theorems `freeTT_holds`, `slopeLineT_holds`, `LemB.second_branch_all_members`, `integral_at_t0_lattice`, `UnramifiedTrace.hecke_ramified_zero_all` (about 780 dominated declarations). Kind (1): these five statements are now printed as `res:P14.S7.R06b` (i)-(v) (Part XIV; its Lean line has the five theorems and `RT.ConcreteFormsLevelZero`, `FormsTwistCompatibilityFamily`, `FreeTT`, `SlopeLineT`, ...). Correspondence: (F1) = R06b (i), (F2) = R06b (ii), (F3) = R06b (v), (iii), (iv) for (i), (ii), (iii) of R22a. Lean READ: `Formalism.L2.DIV.LvlWire.level_lines_of_form_tie` (LvlWire.lean 27-29), `Formalism.MainNotions.FamU` (LinkMin.lean 622-625: eventually, at every word in the Hida setting), `RT.ConcreteFormsLevelZero` (= `FormsTwistCompatibilityFamily ∧ admS`), `RT.FormsTwistCompatibilityFamily` (tied symmetric column forms with `ChiFin0`), `product_first_zeroth_parts.admS` (= `C.StabZero`); `freeTT_holds`, `slopeLineT_holds` (STATEMENT-READ). The proofs of the five statements are not in this file; they are the open item of `rem:P14.S7.R06b.ledger` (P14_S7_a.tex), where they belong (they concern the column forms of Part XIV). Proposition `res:P3.S4.R22c` itself is fully proved under its printed hypotheses and is unchanged.
2. Family-level condition (`RealPlaceSecondLayerConditions` through `family_conditions_of_layer_two`, entry `lvlF_of_ties`). Kind (1): it concerns the families of Part XIV and is the step (D) of the proof of `res:P14.S4.O12` (with its own ledger `res:P14.S4.O12.ledger`); no result of this file uses it.
3. Predicates `FormsTwistCompatibilityFamily`, `admS` not unfolded. Kind (1): they are the hypotheses (a), (b) "tied at level zero" of `res:P14.S7.R06b`.
Action: the note before the proof of R22c and the remark after it rewritten to cite `res:P14.S7.R06b`; no Lean identifier remains in the printed remark.

### rem:P3.S4.R19.ledger (1 item)
1. The predicate `IsHCTypeU` in `S.dimPiU` (unitary realisation of U(k) of Harish-Chandra type u). Kind (1) (with the definition written in place): K-types of highest weight are those of `res:P6.S8.R02.L1` (b) for the constant signature. Lean READ: `Formalism.MainNotions.S.IsHCTypeU` (RelevantZeroGramTerms.lean 94-97), `IsURepOn` (23-25), `QuantumDeterminants.IsCRepOn` (StatementBF.lean 40-43), `IsKTypeOf` (61-66), `IsWtOn` (47-51), `CDom` (53-55), `IsKStableOn` (57-59), `allPos` (92), `QuantumDeterminants.lowK` (= λ + ρ_n − ρ_c, StatementDS.lean 14-15), `REAL.rhoC`, `REAL.rhoN`, `REAL.root`, `REAL.Kset`, `REAL.inUJ`, `REAL.Jm`; `S.dimPiU` (sInf over the dimensions; 0 if none), `S.dimPi`. Printed: H ≠ 0 finite-dimensional, π restricted to U(k) a continuous unitary representation, H itself a K-type of highest weight u − ρ_c (ρ_c(α) = (k+1−2α)/2, ρ_n = 0 for the constant signature), which is λ_0(τ) of res:P3.S4.R01d (I4).
Printed statement changed: `res:P3.S4.R19` (the parenthesis "the notion of realisation is that of the Gram data of a point" replaced by the definition). Lean line extended by `S.IsHCTypeU`, `S.IsURepOn`, `S.IsKTypeOf`, `S.CDom`.

### DELEGATED TO THE FORMALIZATION (closure)
None new.

### Editors' items
- Conventions paragraph, "this is the number written X''=a/w'' in R16 and R17" (REVIEW RESPONSES F7, "Editors: unify chunk b"): applied. Chunk b now writes X_flatflat throughout (its REVIEW RESPONSES 7), so the parenthesis was a wrong statement; it now reads "as in R16 and R17".
- "Notation added locally (to be confirmed by the editors)": V_0(u), V(N_u), Ξ_u(w,v) (now Ψ_u(w,v)), Υ, C_orb, c_seg: dismissed; the printed notation is consistent with R01d, R14, R21a and with chunk b (V_0(u) is used there in the same sense); no clash remains in the printed text.

### Build (closure)
`build_section.py .../P3_S4_c.tex --name P3_S4_c_close`: OK, 27 pages, 0 undefined control sequences, 0 multiply defined labels; 19 overfull boxes (all `\Lean` lines, unchanged); 156 undefined references, all to labels present in `label_index.tsv` (checked by script).


---

## EDITORIAL, 2 DEC 2026 (job ED3_a)

Appendix A entries cited: none (list A of the brief is empty).

Requests (list B of `tex/build/scratch_appx/edit_for/P3_S4_c.md`):
1. P7_S8 (pass 1), unfold (GC): OBSOLETE. (GC) is unfolded in res:P7.S8.R08.D1 and res:P7.S8.R08.ledger lists (L1)-(L3) as proved; this file does not refer to (GC).
2. P14_S4_f (pass 1), rem:P3.S4.R22c.ledger has the same open item as res:P14.S4.O12.ledger: OBSOLETE. Neither remark has an open item now: rem:P3.S4.R22c.ledger ("Where the hypotheses (F1) to (F3) come from") derives (F1)-(F3) from res:P14.S7.R06b, and res:P14.S4.O12.ledger ("Sources of the four facts in the proof") says that res:P14.S4.O12.L2 closes the route noted in rem:P3.S4.R22c.ledger.
3. P14_S7_a (pass 1), merge or cross-reference rem:P3.S4.R22c.ledger with the remark on res:P14.S7.R06b, and let (F1)-(F3) cite res:P14.S7.R06b: ALREADY SATISFIED. rem:P3.S4.R22c.ledger matches (F1), (F2), (F3) with res:P14.S7.R06b (i), (ii), (v)/(iii)/(iv); the note before the proof of res:P3.S4.R22c cites res:P14.S7.R06b; rem:P14.S7.R06b.ledger cites rem:P3.S4.R22c.ledger back and records that condition (b) holds at the points of every family (res:P14.S7.R06c.Ledger).
4. P14_S4_f (pass 2), cite res:P14.S4.O12.D1 and res:P14.S4.O12.L1: APPLIED in rem:P3.S4.R22c.ledger: "tied symmetric column forms of res:P14.S4.O12.D1 (II)"; and "these five statements are proved in res:P14.S4.O12.L1 (i) to (v), for the level-zero part of the forms". Checked against the cited results as they stand: res:P14.S4.O12.L1 (i) is (F1) (hypothesis of res:P3.S4.R22b), (ii) is (F2), (iii), (iv), (v) are (ii), (iii), (i) of res:P3.S4.R22a; the proof of res:P14.S7.R06b obtains its (i)-(v) from res:P14.S4.O12.L1 after projecting the tied symmetric forms to step 0. Lean names on the Lean line of res:P14.S4.O12.L1 (`freeTT_holds`, `slopeLineT_holds`, `integral_at_t0_lattice`, `hecke_ramified_zero_all`, `second_branch_all_members`) are the same as the second to sixth names of the Lean line of res:P3.S4.R22c. Remark only; no numbered statement changed.

Build: `build_section.py .../P3_S4_c.tex --name P3_S4_c_ed2`: OK, 27 pages, 0 undefined control sequences, 0 multiply defined labels; 19 overfull boxes (all `\Lean` lines, unchanged from the closure build); 158 undefined references (other sections). New \cref targets checked in the section files: res:P14.S4.O12.D1 (P14_S4_f.tex:9), res:P14.S4.O12.L1 (P14_S4_f.tex:27).


---

## REVIEW 2 (PASS 3) (proof-level second read, 2026-12-07)

All 20 numbered results in `P3_S4_c.tex` (`res:P3.S4.R22.L1`, `R22`, `R22a.L1`, `R22a`, `R22b`, `R22c`, `R23`, `R24`, `R25`, `R25a.L1`, `R25a.L2`, `R25a`, `R26`, `R27`, `R28`, `R18`, `R19`, `R20`, `R29`, `R30`) were independently audited against the Lean 4 source (`rhq.py sig`/`src`). All 182 unique `\Lean{...}` names in `P3_S4_c.tex` were batch-verified to exist via `rhq.py sig`; `P3_S4_c.tex` contains 0 `\LeanRef{...}` pointers. All 61 unique cross-reference targets were verified against `P3_S4_c.tex`, `label_index.tsv`, and the cited statements in `P3_S1_a.tex`, `P3_S1_b.tex`, `P2_S4_a.tex`, `P3_S4_a.tex`, `P3_S4_b.tex`, `P6_S8_b.tex`, `P13_S6.tex`, `P14_S4_f.tex`, `P14_S7_a.tex`, and `P15_S1.tex`.

### Lean declarations read in Pass 3

- **R22.L1, R22**:
  - `Formalism.BasicNotions.D7.lenLoc_atT`, `D7.Sram_eq`, `MainNotions.J.lenAtT`, `J.lemma_five_one_of_theorem_two`, `J.division_rank_slopes_of_lines`, `J.RamifiedRankLines`, `MainNotions.lvlF_of`, `BasicNotions.D7.ram_slopes` — PROOF-READ.
  - `LocalQuadraticParts.adm26`, `LevelTFamily`, `J.LvlF`, `product_first_zeroth_parts.family_property_and`, `LocalLatticeBases.CongruenceLatticeLengthBound` — STATEMENT-READ (definitions).
- **R22a.L1, R22a**:
  - `RamifiedHeckeModels.lemma_c_twist_ramified`, `lemma_c_under_twist`, `length_quotient_bound_general`, `LocalLatticeBases.congruence_no_kernel_minimal`, `hecke_ramified_lattice_stable_length`, `rational_level_zero_of_integral`, `product_first_zeroth_parts.LemmaC_core`, `twist_le`, `wsum_le`, `bTop_le`, `rat_of_into`, `S_fg`, `finrank_S_le`, `Nlam_eq` — PROOF-READ.
  - `RamifiedHeckeModels.LemmaC_twist_ram`, `LocalLatticeBases.SecondBranchInclusionLength`, `HeckeIntegralLevelZero`, `HeckeRamifiedLevelZero` — STATEMENT-READ (definitions).
- **R22b, R22c**:
  - `product_first_zeroth_parts.division_side_conditions_at_sizeData`, `rank_line`, `muMax_line'`, `muMax_line`, `ramL_ne_bot`, `rank_nat`, `LogVandermondeBounds.product_first_zeroth_parts.finrankFiberSumZero`, `finrank_core`, `exists_equiv` (previously unread in Pass 1; now PROOF-READ), `L2.DIV.LvlWire.level_lines_of_form_tie`, `lvlF_of_ties`, `transposed_slope_of_form_tie`, `slope_no_collision_of_form_tie`, `MainNotions.RT.slope_free_branch_family` — PROOF-READ.
  - `product_first_zeroth_parts.FreeT`, `SlopeLine`, `LogVandermondeBounds.product_first_zeroth_parts.ramSub`, `MainNotions.FamU` — STATEMENT-READ (definitions).
- **R23, R24**:
  - `Lnk.nuCommens_of`, `nu_le_mram`, `nuAtT_of`, `exists_free_prime`, `exists_common_mul`, `mramSpan`, `nuFull_of`, `nuFullF_of`, `nuCommensF_min`, `muRank_min`, `Places.rk_nu`, `D7.NuFull.rank`, `D7.NuV_finrank`, `D7.MramL_fg`, `GlobalTheoryTheory.jnt_duS_pos_of_proviso`, `Places.mu_eq`, `Places.muMax_le`, `J.mu_diff`, `J.log_absNorm_Iu`, `J.Iu_ne_zero` — PROOF-READ.
  - `Lnk.NuCommens`, `DV.NuDef`, `DV.NprimeDef`, `DV.Iu` — STATEMENT-READ (definitions).
- **R25**:
  - `J.round_le`, `J.nprimeMu_at`, `J.nprimeMuR_at`, `J.linkMu`, `SlopeId.linkMu_of_full`, `MainNotions.muTu_of_tuSize`, `J.muDGam_of_fact`, `J.log_DGam_le`, `J.fN_le`, `J.log_T_le`, `L2.DIV.Wire.za_of` — PROOF-READ.
  - `MainNotions.LinkMu`, `NprimeMuR` — STATEMENT-READ (definitions).
- **R25a.L1, R25a.L2, R25a**:
  - `TopChoiceBounds.master_orbit_sizes_hold`, `segment_count_log_bounds`, `bc_size`, `bc_size_real`, `period_ge_three_gap_eventually`, `GrowthSums.Top.topCount`, `GrowthSums.top_count_holds`, `GrowthSums.next_even_top_holds` (previously unread in Pass 1; now PROOF-READ), `TopChoiceBounds.bt_H_ev`, `bt_H_of`, `family_exponent_sizes_hold`, `bt_at`, `bt_II`, `bt_I`, `bt_O_of`, `bt_NB`, `bt_real_tII`, `bt_real_DII`, `bt_real_tI`, `bt_real_NE`, `bt_real_br`, `bt_DIS` — PROOF-READ.
  - `GrowthSums.TopCount`, `TopChoiceBounds.bt_H`, `bt_C`, `CornerGLContinuity.CutSizes`, `FamilyCutSizes` — STATEMENT-READ (definitions).
- **R26**:
  - `TopChoiceBounds.tau_sum_family_of_mertens`, `stmtFTa_proved`, `bt_Ta_at`, `Places.exists_tau_eq_natCast`, `tau_eq_zero_of_le`, `VV_empty_of_ge`, `Lnk.ioP_nonneg`, `IOsum_nonneg`, `Places.lenLoc_atT_zero`, `mertens`, `ta_le`, `size_alt`, `sizes_at` — PROOF-READ.
- **R27, R28**:
  - `UnitWeightPartition.lower_bound_simplified`, `claimHigh_valid`, `deficit_bounds`, `weightedSlopeExcess_decomposition`, `le_muN_of_hypLow_of_hypLow2`, `le_muN_of_hypLow`, `Places.placesF_min'`, `places_at_of`, `Lnk.slopesNF_of`, `slopesN_at_of` — PROOF-READ.
  - `UnitWeightPartition.HypLow`, `HypLow2`, `HypHigh`, `ClaimLow2`, `ClaimHigh`, `Lnk.SlopesNF`, `SlopesN_at`, `Places_at`, `PlacesF`, `LoU`, `IOsum`, `Loss_at` — STATEMENT-READ (definitions).
- **R18, R19, R20** (definitions):
  - `LinkDIVt`, `LinkDIV_at`, `LinkDIV`, `DIVinN`, `DIVinN_at`, `BesselId`, `etaSum`, `LinkEta`, `N.LocsCoverTw`, `DivData.OneMapIntoCC`, `D7.BuRational`, `D7.besS`, `D7.RRFull`, `SizeData₂.Nc`, `budgetNc`, `LinkS`, `LinkIRR`, `LinkS_at`, `hsDiagFull`, `GamOf`, `S.Kmat`, `S.KD`, `S.c0`, `S.dimPi`, `S.dimPiU`, `S.hsNormSq`, `S.hsInner`, `S.hsSqD`, `Rows.DelpNonneg`, `S.IsHCTypeU`, `S.IsURepOn`, `S.IsKTypeOf`, `S.CDom`, `S.allPos`, `S.UJset`, `QuantumDeterminants.lowK`, `REAL.rhoC`, `REAL.rhoN`, `FamCore.ez`, `SizeData₂.hsSq`, `LinkN`, `UpperTheory.Top.HypV`, `SmallLevelRankEq`, `LinkN_at`, `vvTerm`, `ShaFinOdd`, `UpperTheory.Top.VVle`, `GaloisCohomology.Sha`, `GaloisCohomology.shaLen` — STATEMENT-READ (definitions); `UpperTheory.Top.vvRecord` — PROOF-READ.
- **R29, R30**:
  - `L2.DIV.LvlWire.slope_lemma_division_side`, `nuFullF_of_lvl`, `muRank_of_lvl`, `Lnk.lat_at`, `rrRankF_of`, `dall_pos` — PROOF-READ.
  - `LocalQuadraticParts.SlopeLemmaFamily`, `Conclusion4`, `Lnk.Lat_at`, `RRRankF` — STATEMENT-READ (definitions).

### Repairs made in Pass 3 (6 minor proof-level repairs; 0 statement changes; 0 Ledger remarks added)

1. `res:P3.S4.R23` (B) proof: noted $\Gamma>1$ and $\Dstar>0$ (`res:P3.S4.R01c` (b), `res:P3.S4.R02` (P6)) alongside $C_0^{-1}>0$ when deducing $d_u>0$ from (E6).
2. `res:P3.S4.R25` (C) proof: removed the non-existent "threshold of `res:P3.S4.R16`" (`R16` holds for all $x>\xF$) and explicitly cited `res:P3.S4.R09` (F12) for $\Nu u=I_u\Nzero u$ before applying Part (A).
3. `res:P3.S4.R25a.L1` (b) proof: removed the misleading "(possibly $t$ itself)" from the cyclic-gap step (since $G'<n'$, the window $W_{n'}(t+1,G')$ does not contain $t$).
4. `res:P3.S4.R25a` proof: justified $L_1(p)\ge 1$ in the case $p<\pzero$ explicitly via $p<\pzero=k^2x^{26}\le(kx^{26})^4$ and adjusted line breaking in the adjacent $N^+(n')c_0$ bound.
5. `res:P3.S4.R26` (e), (f) proofs: sharpened the citation in (e) to `res:A.1.4` (d) and explicitly included $x>\xF$ in the choice of large $x$ in (f) (needed for (Z1), (Z2), and (b)).
6. `res:P3.S4.R30` (a), (c) proofs: corrected the stale description of `(D_L)` as a "hypothesis of `res:P3.S1.R07`" (in the closed `P3_S1_a.tex`, `(D_L)` is a conclusion of `res:P3.S1.R07`, proved via `res:P3.S1.R10l`); in (c), aligned the base-word symbol to $u_\ast$ (`res:P3.S4.R02` (P4)) and noted $\Gamma>1$, $\Dstar>0$ when inferring $d_{u_\ast}>0$.

Build `build_section.py .../P3_S4_c.tex --name P3_S4_c_rev2`: OK, 27 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character"` lines, 159 undefined references (all external and present in `label_index.tsv`).
