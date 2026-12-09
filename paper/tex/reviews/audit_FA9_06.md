# Statement audit FA9_06

Scope: the 54 results listed for batch FA9_06 in P9_S8_f, P9_S8_g, P9_S8_h, P9_S9_a, P9_S9_b, P9_S9_c and P9_S9_d. For each result I read the printed statement and the first Lean root on its `\Lean` line (and the further roots needed for the other parts), and I unfolded the structures and predicates the statement uses. Every changed file was recompiled with `build_section.py`. Each run reported 0 undefined control sequences and 0 multiply defined labels.

Verdicts: 28 EXACT, 3 DEVIATION, 23 WRONG, 0 NOT CHECKED. Statements corrected: 26. One proof needs repair; its Ledger remark is in place (R16.L2).

## Cross-cutting faults

These four faults recur across the batch. They are named once here and referred to by letter in the table.

- **(G) "good deep cover" where Lean needs a good L_x-cover.** Every closed statement built with `GlobalTheory.CovTop.CoversCondition` quantifies only over covers `Y` with `GoodCov p i Y`. This is defined as `Y.GoodL L.sc.L (391 * zBase L ^ 2) ∧ unit ∧ modelW`, so `e = ⌊3 L_x / log 3⌋₊` and `o = 391 (f r L_x)^2`. In the paper this is a *good L_x-cover* (`res:P9.S8.R01` (a)). The printed statements said "every good deep cover", which means `(e,o)`-good for arbitrary `(e,o)`. That claims more than Lean proves. The proof of R01.L1 even uses `fieldSz(F_Y) ≤ 391 z_0^2`, which holds only for good L_x-covers. Pointwise lemmas whose Lean root takes `Y.Good e o` for arbitrary `e, o` (R13.L2, R13.L3, R24.L2–L4, R09a.L1, R09b.L4, R09b (i), R10a.L4, R10b (c)) were correct to say "good deep cover" and were left alone.
- **(K) Closed statements without the largeness threshold.** `Formalism.MainNotions.Closed 𝒞 P := ∃ ε₁>0, ∀ ε∈(0,ε₁], ∃ K, ∀ Fm CH, 𝒞 Fm → Fm.Large K CH → P Fm CH`. In P9_S8_f the conventions paragraph and the statements of R16.L3, R16.L4 and R16 read this as "for every admissible family of parameter ε". That drops both the threshold `K` with `K`-largeness and the class `FamHyp` (`GlobalTheory.BigTop.FamHyp`).
- **(A) Wrong class symbol.** All `CovTop` closed statements are closed on `GlobalTheory.BigTop.FamHyp`, the families satisfying the standing family hypotheses (spelled out in `res:P9.S9.R11` and in P13_S4_i). P9_S8_h and P9_S9_c wrote `\clsA`. By the global notation (`macros.tex`, C.2) that symbol is the record's class `GlobalTheory.Fc.HypsAlt.𝒜`, which is a different class and is not known to lie inside `FamHyp`. P9_S9_b already used `\clsA_{\mathrm{hyp}}` for `FamHyp`. P9_S8_h and P9_S9_c now do the same, in the statements and, as a notation change, in the proofs of the same results.
- **(L) Missing chain-core laws.** The pointwise lemmas on deep covers take `LawsJ T` as a hypothesis. R13.L2 and R13.L3 (b) omitted it.

## Table

| id | first Lean root | verdict | what differed | what I changed |
|---|---|---|---|---|
| P9.S8.R13.L1 | `GlobalTheory.NefWt.weight_line_bundle_isNef` | EXACT | — | — |
| P9.S8.R13.L2 | `GlobalTheory.CovTop.ShareRowsNef.nef_share_lower_bound` | WRONG | (L): `LawsJ T` dropped; also needed by (b) `JetRank.jet_bundle_rank_le` | added "(e,o)-good deep cover of a chain core satisfying the level and pinning laws of R01 (S6, S8)" |
| P9.S8.R13.L3 | `GlobalTheory.share_bound_of_jet_count` | WRONG | (a) EXACT, and (a)(ii) is a correctly proved stronger form (explicit witness `⌊(T+D+4)/(1-ρ)⌋₊`). (b): (L); `FlatExistsAt` also needs a common degree `-c₁`; `G(s)` and `u_wt(a,n,k_c)` were never defined; `w` meant both a weight and the parallel vector `w_•` | added laws and the common-degree clause; defined `λ_0(a,n)`, the anchor (with `max(k_c,1)-1` in place of truncated `k_c-1`), `u_wt` and `G(s) := (a,n)+wt(sη,0)`; renamed the twisted weight to `λ` |
| P9.S8.R13 | `GlobalTheory.CovTop.ShareRowsNef.share_alt_alt` | WRONG | (K) via the conventions paragraph; (G) | conventions paragraph now says closed on `\clsA_{hyp}` with threshold `K` and `K`-large `(Fam, C_H)`, and defines a good L_x-cover of P; statement says "good L_x-cover" |
| P9.S8.R16.L1 | `GlobalTheory.T.exists_integral_germ_on_copies_same_value` | EXACT | note: the two "matched modulo p^N" sentences paraphrase `exists_germ_on_copies/columns` (the matched quantity is `∂₀(P_H)(exp_H^* f)`, stated in the proof); the main claim `ν_loc = ν_p` (`ColDepth.nuLocOf_eq_nuP`) and (b) (`NuBetween`/`PolyBetween`) agree exactly | — |
| P9.S8.R16.L2 | `GlobalTheory.PrimePart.formalGroupTypes` | WRONG | `Osc(p,c) ≤ e` is used but defined nowhere in the paper (Lean `RefSum.OscLe`: for every λ over p there is a natural number A with `NuBetween λ c A (A+e)`); (a) also added the hypothesis `m p < k`, which Lean does not have (`depthOscillation_le_at_small_odd_inertPrime`) | defined `Osc(p,c') ≤ B_osc` and fixed `(l, X_o, c)`; removed `m p < k`; added a Ledger remark |
| P9.S8.R16.L3 | `GlobalTheory.RefSum.refinedSum_weight_of_size_alt` | WRONG | (K), (G) | written-out quantifier now has `K`, `\clsA_{hyp}` and `C_H`; "good L_x-cover" |
| P9.S8.R16.L4 | `GlobalTheory.CovHt.KeySection.cover_height_section_bound_alt` | WRONG | (K), (G) | same as R16.L3 |
| P9.S8.R16 | `GlobalTheory.T.carrying_section_integral_frame_alt` | WRONG | (K), (G) | same as R16.L3 |
| P9.S8.R17.L1 | `GlobalTheory.exists_short_independent_integers` | EXACT | — | — |
| P9.S8.R17.L2 | `GlobalTheory.T.exists_good_cover_at_minimal_level` | EXACT | — | — |
| P9.S8.R17.L3 | `GlobalTheory.CovGminTop.exists_short_eigen` | EXACT | — | — |
| P9.S8.R17 | `GlobalTheory.CovHt.ShortAlt` | WRONG | (G). "C depends only on the constant of R17.L2" is a correctly proved stronger form (proof uses `C*693`) | "good L_x-cover … (e = ⌊3L_x/log 3⌋₊, 𝔬 = 391(frL_x)²)" |
| P9.S8.R17a.L1 | `GlobalTheory.CovTop.SizeRows.exists_isDiv` | EXACT | all of `MeanTop.Wts.Hyp` matches; the extra positivity hypotheses only weaken the statement | — |
| P9.S8.R17a | `GlobalTheory.CovTop.Sizes.hostN_alt` | DEVIATION | (b) "the divided-weight hypotheses for u = u_wt" left `k_c`, `w`, `𝖡` unspecified (Lean `wtsAt`: `kc = k-1`, `w = anchor`, `b = 4b`), and dropped dominance of κ_j (`WtNum.dom`). The constant 100 in (d) is a correctly proved stronger form (`anchor_holds_alt` gives 100) | specified the parameters; added dominance |
| P9.S8.R22.L1 | `GlobalTheory.CovTop.FlatVal.flat_val_alt` | DEVIATION | (a) left out the clauses `IsComplexData`, `l₂.GoodAt q` for every q, and `FlatExists`. R22 relies on them ("by R22.L1(a), Y carries complex uniformisation data, good level data …") | added the three clauses to (a) |
| P9.S8.R22 | `GlobalTheory.CovTop.FlatAt` | WRONG | (a) dropped the `FlatExists` part of the Lean hypothesis `hc` of `flat_at_of_split_covering`; (G) in (a) and (b). `C_F = 1183` is a correctly proved stronger form | (a): good L_x-cover and "flat lines exist on Y"; (b): good L_x-cover |
| P9.S8.R24.L1 | `GlobalTheory.T.sections_separate_quotient_generic_fibre_descends` | EXACT | style note: uses the reserved letters `n`, `m` locally (not changed, since the proof uses them) | — |
| P9.S8.R24.L2 | `GlobalTheory.T.orbits_separated_by_regular_cusp` | EXACT | — | — |
| P9.S8.R24.L3 | `GlobalTheory.T.exists_short_integral_vector_of_determinant_bound` | EXACT | — | — |
| P9.S8.R24.L4 | `GlobalTheory.LevelIsometry.keeps_cusp_lattice_norm` | EXACT | — | — |
| P9.S8.R24.L5 | `GlobalTheory.T.exists_psi_isTypeLevel_latDeep_eq_latN` | WRONG | (b): (A). (a) EXACT; its cardinality bound is a correctly proved stronger form (`log_card_le` uses only `10 ≤ L`, `logg`, `deg`) | `\clsA_{hyp}` (statement and proof) |
| P9.S8.R24.L6 | `GlobalTheory.CovTop.DescentMaps.mapsCore` | EXACT | `N_map = |S|` is a correctly proved stronger form | — |
| P9.S8.R24 | `GlobalTheory.CovTop.DescentMaps.covering_descent_maps_compatible_alt` | WRONG | (A) | `\clsA_{hyp}` (statement and proof) |
| P9.S9.R04.L1 | `GlobalTheory.T.cmObject_definite_lieEigenLattice_degree_difference` | EXACT | (b) matches `FlatCore.Laws` + `DefCase` + `frameDeg_def` | — |
| P9.S9.R04.L2 | `GlobalTheory.T.definiteCase_cuspForm_fibre_slope_ge_bound` | EXACT | — | — |
| P9.S9.R04.L3 | `GlobalTheory.T.eigenlattice_slope_lower_bound_definite_case` | EXACT | — | — |
| P9.S9.R04 | `GlobalTheory.CovTop.DefCore.defect_bound_of_connected_alt` | WRONG | in (i) and (iii) the "Gram-frame condition" was glossed as the goodness of κ_m only; `GramAt` also requires `HasGram nrmR`, `latAll.FG` and `latGood ≠ ⊥`. `C₀ = 0` and `C = C_A + 35` are correctly proved stronger forms | (i) and (iii) now cite the full Gram condition of R06 (i) |
| P9.S9.R06 | `GlobalTheory.CovTop.GramAt` | EXACT | — | — |
| P9.S9.R10 | `GlobalTheory.LevGeo.adelicProb_mul_volFund` | DEVIATION | `C_T` in "C_M = (244+6C_T+3)/2" was undefined (it is the constant of `Tam.Plug.tamagawa_pairs_product`; the value is verified). Note: the first Lean root is an auxiliary measure lemma; (i)–(iii) are `MeasureCondition`, `LiftRational`, `CoreBound'` (2C) | defined `C_T` |
| P9.S9.R10b | `GlobalTheory.T.levelCover_complexModels_components_isometries_degree` | WRONG | (c) uses the slope of a zero lattice, which the paper does not define; it is a Lean junk value (`muDef(0) = -log 2 + logDisc/[K:Q]`). The letter `δ` had two meanings (`δ_{k_2}` and the different-ideal element), and the cover morphism was called `d` next to `d_{F_Y}` and the reserved `d` | stated the zero-lattice convention; renamed the different-ideal element to `ϑ` and the morphism to `𝖽` (statement and proof) |
| P9.S9.R08.L1 | `GlobalTheory.CovTop.cutAt_of_rows_alt` | EXACT | — | — |
| P9.S9.R08.L2 | `GlobalTheory.BadCount.finrank_eig_inf_ker_le_of_isSplit` | EXACT | — | — |
| P9.S9.R08.L3 | `GlobalTheory.CovTop.LocShareNum.local_share_count_le_exp_alt` | EXACT | `ε₁ = 1/52` is a correctly proved stronger form | — |
| P9.S9.R08.L4 | `GlobalTheory.T.deformation_class_has_representative_alt` | WRONG | (b): (G). (a) EXACT; c = 1 by `embReg_of_free_permuted_summands` + `card_mul_finrank_eig_of_free` | "good L_x-cover" in (b) |
| P9.S9.R08 | `GlobalTheory.CovTop.covering_bad_locus_of_descent_steps_alt` | EXACT | — | — |
| P9.S9.R09 | `GlobalTheory.CovTop.LamAll.covering_lambda_all_places_alt` | EXACT | — | — |
| P9.S9.R09a.L1 | `GlobalTheory.HSShortRun.hilbertSamuel_estimate_at_level` | EXACT | `HSClaimS` unfolded (`hsZ`, `hsLogRho`, `hsG`); `r_Z > 0` follows from R13 | — |
| P9.S9.R09a.L2 | `GlobalTheory.T.exists_degree_parameters_bound_alt_alt` | WRONG | (G) | "good L_x-cover" |
| P9.S9.R09a.L3 | `GlobalTheory.T.twisted_flat_bundle_ranks` | EXACT | `C_p = 120` is a correctly proved stronger form | — |
| P9.S9.R09a.L4 | `GlobalTheory.CovHSNum.deg_bound_of_claim_numbers` | WRONG | the Lean hypothesis `HSClaimS 26 T D n 1 Λ β ΛD ΛT J δ h d deg` (the R09a.L1 inequality for these δ_Z, h_Z, r_Z, deg_T) was not stated, and without it (ii) cannot follow | added the hypothesis |
| P9.S9.R09a | `GlobalTheory.CovTop.ShortRoad.hilbertSamuel_of_component_estimates_alt` | WRONG | (G). `C_HS = 10000 + 2C_p` and `C_p = 120` are correctly proved | "good L_x-cover" |
| P9.S9.R09b.L1 | `GlobalTheory.T.covHt_geom_of_siegel_toroidal_semiAbelian` | WRONG | (A), (G) | class, cover, gloss citing R11 |
| P9.S9.R09b.L2 | `GlobalTheory.T.budget_of_hostN_of_liftWeight_of_size` | WRONG | (A), (G). `C_bud = 83400` is a correctly proved stronger form | class, cover |
| P9.S9.R09b.L3 | `GlobalTheory.ImageHeightNonneg.imageHeight_nonneg_of_divisor` | EXACT | — | — |
| P9.S9.R09b.L4 | `GlobalTheory.CovHt.HtTopG.slope_le_height` | EXACT | `HTCmp` comes from the R02 inputs | — |
| P9.S9.R09b | `SelfIntersectionVolumeEstimates.height_lower_bound_general_alt` | WRONG | (ii): (A), (G). (i) EXACT (`heightAt_eq_of_cover`) | class, cover in (ii) |
| P9.S9.R09c | `GlobalTheory.CovTop.FromComp.core` | WRONG | (ii): (A), (G). (i) EXACT | class, cover in (ii) |
| P9.S9.R01.L1 | `GlobalTheory.CovTop.RingStep.ring_of_covering_descent_alt` | WRONG | (A), (G). The proof needs `fieldSz ≤ 391 z_0²` | class, cover |
| P9.S9.R01 | `GlobalTheory.CovTop.LowCover.lowAt_of_cover` | WRONG | (ii): (A). (i) EXACT and a correctly proved stronger form (only four `SizeAt` clauses used) | class in (ii) |
| P9.S9.R10a.L1 | `GlobalTheory.CompanionTheory.Ar.Rec.exists_nonvanishing_of_toroidal` | EXACT | `n' = 0` is a correctly proved stronger form | — |
| P9.S9.R10a.L4 | `PositivityTheory.Xj7N.small_sections_injective` | EXACT | — | — |
| P9.S9.R10a | `SelfIntersectionVolumeEstimates.VolumeEstimateHypotheses` | EXACT | note: (i) is proved by `ChowFormHeightComparison₂.chow_form_height_comparison`, which the Lean line does not list (Lean lines left unchanged) | — |
| P9.S9.R12 | `UpperTheory.LiteratureTheorems.published_results_arithmetic` | EXACT | the 15 bundles match `topCovolSlim2_use_alt_alt`; the 28 fields match `PublishedHodgeBundleTheorems`; HS use and Moriwaki are proved outright | — |

## Details for DEVIATION and WRONG

**R13.L2.** Lean: `nef_share_lower_bound … {T : CoreJ D} (hT : LawsJ T) …` and `jet_bundle_rank_le … ∀ (D) (T : CoreJ D), LawsJ T → …`. `LawsJ` is a structure: `LawsM` plus `cUnit`, `muVal`, `muConj`, `intAll`, `modelW`, `familyUniformisationBasePointOrthogonal`, `kfHalf`, `adPin`. The printed statement had no condition on the chain core. The rest matches:
- `WtBig` = gap ≥ `(d+3)(C(d+1,2)+4(p+q)+d+3)`, `d+1 ≤ T`, `1 ≤ d`;
- `BirOn` on `wtOf u₁ 0`;
- `hf : 2 < finrank/2`;
- `InR`;
- `Y.Good e o`.

**R13.L3.** Lean `TwistRank.flat_twist_rank_eq`:
- hypotheses `LawsJ T`, `FlatExistsAt Y.U (xiR D) c₁` (`∀ Z τ, Nonempty (FlatSec …) ∧ ∀ s, s.deg = -c₁`);
- first conclusion `∀ la w Z, Y.rkC (la + parWt w) Z = Y.rkC la Z`;
- second conclusion `∀ a n kc s, Dom a n → Even n → Y.GoodAt (shiftG a n s) → Y.rk (shiftG a n s) = ∑ᶠ Z, Y.rkC (uWt a n kc + s • hodgeWt) Z`.

The definitions behind them:
- `shiftG a n s = wtZ a n + wtOf (s • hodgeWt) 0`;
- `uWt a n kc = laOf a n − parWt (anchor a n kc)`;
- `anchor = laOf_{τ, kc−1}` if `kc−1 < p+q`, else 0 (truncated subtraction, so `kc = 0` gives index 0);
- `laOf = weightOf a (n/2)`, i.e. `a(τ,i) + n/2` for `i < p`, else `−a(τ̄, q−1−(i−p)) − n/2`.

All of this is now written into the statement.

**R13, R16.L3, R16.L4, R16.** `ShareCondition`, `ReferenceWeight`, the `cover_height_section_bound_alt` conclusion and `MultiplicityConstantCondition` are all `CoversCondition Q`. That unfolds as:
- `CoversCondition Q` = `LiftsCondition (… (i+1 < m → ∀ Y, GoodCov p i Y → Q …))`;
- `LiftsCondition` = `Closed FamHyp (fun Fm _ => ∃ C ≥ 0, EventuallyAtAllPoints Fm …)`;
- `EventuallyAtAllPoints` requires `RowsTAlt p` at every point.

R16 also checked: `MultAt` = `NoBase ∧ ∃ θ e t, Carries ∧ FinBd ∧ InfBd ∧ cost ≤ cc`. Every clause matches (a), (b)(i)–(iv).

**R16.L2.** `OscLe Xo c p cx b := ∀ la : abelian₂ p c, ∃ A : ℕ, NuBetween Xo la cx A (A + b)`. Its parts unfold as follows:
- `abelian₂ p c` = height-one primes of `𝓞 c.F` containing p;
- `NuBetween` = `∀ (T, io, e) over la, ∀ y, A ≤ ν_p(y,cx) ∧ (y.IsAlg → ν_p ≤ B)`;
- `eOf` matches the five cases;
- `Shape` = `p+q+1 = k+m ∧ q ≤ m ≤ k ∧ 1 ≤ m ∧ 2 ≤ k ∧ [E:Q] = 2F`;
- `ExpBd` matches (with `0 ≤ Mb`, which follows from the other clauses);
- `IsBig` = `InPsi ∧ k ≤ rk+1`.

`depthOscillation_le_at_small_odd_inertPrime` assumes `p ≠ 2`, `p ∤ disc E`, `InertInK`, `1 ≤ M` and no `m p < k`. The witnesses for `A_ℓ`, `B_ℓ` in `facBetween_fine` are exactly the printed ones. (c) `refExp_le_of_oscLe` matches: `JetNum` with `rr0 = |disc|^{2/[E:Q]}/(2[E:Q]) = |disc|^{1/f}/(4f)`, `LastPos`, `Dom`, `n ≥ Σ 2 rk`, `n ≥ 2r`, `q ≠ g_k`.

**R17.** `ShortAlt = CoversCondition (… ∀ u1, Quo → ShortAt …)`, and `ShortAt` matches (a). `MinimalGenerator = CoversCondition GminAt` matches (b). The only fault is (G).

**R17a.** `WtNum` has these fields: `sig`, `card`, `dim`, `cols`, `dom : Dom (wtA κ) n`, `unit`, `om`, `up`, `low`, `what₂`, and `hyp`. Its `hyp` field reads `∃ h0 S eta, 0 ≤ S ∧ 0 ≤ eta ∧ PP(S+η) ≤ 100 w'' ∧ 4T² ≤ h0 ∧ PP T r f² m² k d ≤ h0 ∧ ∀ u1, (wtsAt PP h0 S eta u1).Hyp`, with `wtsAt = {kc := k-1, p := p_j, T, Dd := d_Fl, c0, h0, S, eta, b := 4b, w := anchor, u := uW}`.

**R22.L1, R22.**
- `flat_val_alt` concludes `IsComplexData ∧ (∀ q prime, l₂.GoodAt q) ∧ FlatExists ∧ |c1 + (p−q)/2 logΩ| ≤ 3qL ∧ logSum badPrimes ≤ 40L`.
- `flat_at_of_split_covering` takes `hY : GoodCov`, `hDG : DeepGoodAt`, `hc` (that whole conjunction), `AnchorAt CA`, `WtNum`, `HostNum … 0` and gives `FlatAt (11 CA + 83)`.
- `flat_alt_alt` combines this with `anchor_holds_alt` (CA = 100).

**R24.L5 (b), R24.** `exists_psi_isTypeLevel_latDeep_eq_latN` and `covering_descent_maps_compatible_alt` conclude `CoversCondition …`, which is closed on `FamHyp`. `\clsA` is `GlobalTheory.Fc.HypsAlt.𝒜` (macros.tex: "the class of families of the record"). The archive only gives `FamHyp` for families in `W3 𝒜` with `Duty7` (`famHyp_of_working_duty`).

**R04.** `GramAt p i := HasGram (nrmR …) ∧ (latAll …).FG ∧ latGood … ≠ ⊥ ∧ GoodW … (Gk p i)`. Both `defect_bound_of_connected_alt` and the closed form `lifts_two_mul_defBound_sub_unitE_le_muCore` assume the whole of `GramAt`. The witnesses `C₀ = 0` (both the `FnAlgClosed` case and the non-`FnAlgClosed` case) and `C = CA + 35` (`parameters_scale_rank_gap_bounds` gives 35) were checked in the proofs.

**R10.** `MeasureCondition` is proved with `C = (K1+K2)/2`, where:
- `K1 = 244` (`RatAtUpper.lean`);
- `K2 = 6C + 3`, with `C` from `MainStatements.Tam.Plug.tamagawa_pairs_product` (`CovolumeLowerBoundOfCover.lean`).

**R10b.** `GlobalTheory.AllWt.slope_sq N L = if HasGram N then Formalism.HN.muDef … L else 0`, and `muDef = 2·slope(realize) − log 2 + logDisc/[K:Q]`. So the slope of `⊥` is `−log 2 + log|d_K|/[K:Q]`, by Lean's convention that division by rank 0 gives 0. `cuspFormLattice_slope_sq_goodCover_le_core` allows any `S ⊆ cuspA`, including `S` that span nothing.

**R08.L4 (b), R09a.L2, R09a.** `bad_embedding_locus_covered_by_regular_alt`, `exists_degree_parameters_bound_alt_alt` and `hilbertSamuel_of_component_estimates_alt` all conclude `CoversCondition …` (G).

**R09a.L4.** `deg_bound_of_claim_numbers` assumes `… → (1 − z) d ≤ C(T−1,D) δ → HSClaimS 26 T D n 1 Λ β ΛD ΛT J δ h d deg → 0 ≤ c → deg − d c ≤ degM → …`.

**R09b.L1, R09b.L2, R09b (ii), R09c (ii), R01.L1, R01 (ii).** The Lean conclusions are `GeometricCondition`, `ErrorBudgetCondition`, `HeightCondition`, `UniformLowerBound`, `RingCondition` and `LiftLowBound`. Each is a `CoversCondition` or `LiftsCondition`, so closed on `FamHyp` and limited to `GoodCov` covers. The unfolded `GeomAt`, `BudgetAt` (`WtGap`, `bndB`, `errX`, `htCost`/`htPrimes`, `ell`), `HeightAt`, `RingAt`, `LowAt` and `UAt` otherwise match the printed formulas.

## Proof repair

- **P9.S8.R16.L2**: the proof of (a) still ends with "when m p < k". The Ledger remark records that the summation uses only that p is odd, unramified in E, inert in K, and `M ≥ 1`, and that the lower end of the summed interval is a natural number.

## Files changed

- `P9_S8_f.tex`: conventions paragraph; R13.L2, R13.L3, R13, R16.L2 (with Ledger), R16.L3, R16.L4, R16.
- `P9_S8_g.tex`: R17, R17a (b), R22.L1 (a), R22 (a), (b).
- `P9_S8_h.tex`: R24.L5 (b) and R24, including the class symbol in their proofs.
- `P9_S9_a.tex`: R04 (i), (iii); R10; R10b (statement, and the morphism name in the proof).
- `P9_S9_b.tex`: R08.L4 (b), R09a.L2, R09a.L4, R09a.
- `P9_S9_c.tex`: R09b.L1, R09b.L2, R09b (ii), R09c (ii), R01.L1, R01 (ii), including the class symbol and the cover type in their proofs.

The edit scripts are in `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_FA9_06/`.
