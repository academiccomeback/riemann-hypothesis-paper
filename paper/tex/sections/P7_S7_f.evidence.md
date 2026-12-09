# Evidence: chunk P7_S7_f (unit P7.S7.R33, Local Theorem II, small primes)

Output: `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_f.tex`. Build: OK, 15 pages, 0 undefined control sequences, 0 overfull boxes > 10pt; 30 undefined references, all to results of other chunks (P7.S7.R01, R39, R40, P2.S4.R01a, P2.S4.R01b, P2.S5.R03a, P3.S4.R02, R03, R04a, R07, R07a, P0.S2.R03, P5.S2.R11, A.8.5).

## Split (unit tagged "Split REQUIRED", tracing queue)

The proof was read top-down before writing. Lemma list delivered (labels `res:P7.S7.R33.L1` to `L8`):

| label | content | Lean root | status |
|---|---|---|---|
| L1 | at least p^{n' rho (k-rho)} edges of type rho into W^k | `Formalism.MainNotions.Pf14.manyEdges` | PROOF-READ |
| L2 | (i) Smith-form lemma, (ii) a + pi^{D+1}z divides pi^D, (iii) good rank from primitive tests | `Pf14.smith_mem`, `Pf14.dvd_of_add`, `Pf14.goodRank_of_prim` | PROOF-READ |
| L3 | source tests at L give LP'_L | `Pf14.s7` (statement `Pf14.S7`, `Pf14.SrcTests`) | PROOF-READ |
| L4 | edge families with exponents <= (t,t,D) give source tests | `Pf14.asm` (`Pf14.Asm`, `Pf14.EdgeFam`) | PROOF-READ |
| L5 | numerical inequalities | `Pf14.num` (`num_size`, `level_bound_numeric`, `num_count`, `numeric_product_inequality`) | PROOF-READ |
| L6 | products of flat and rest vectors form an edge family | `Pf14.edgeFamOf` (`EdgeFamOf`, `Re_mul`, `HL_mul`, `toV_mul`, `V_mul`, `dualWeyl_mul`, `tensorLat_mul`, `edge_lattice_mul_of_weight_sum`, `Ar_add`, `lamAt_add`, `nuOf_add`) | PROOF-READ |
| L7 | existence of the flat and rest data with the counts and exponent bounds | the part of `Pf14.edgeStep_of` before its call of `edgeFamOf`; inputs `Pf14.SymbolRealisableBound` (from `sources_realisable_holds`), `Pf14.CloudStep` (from `restCloud_of_X`, `restCloudX_of_Y`, `restCloudY_of`) | statement INFERRED from the PROOF-READ assembly `edgeStep_of`; proof LEDGER |
| L8 | edge families at the standard lattice (= `Pf14.EdgeStep`) | `Pf14.edgeStep_of` (final lines), `initial_level_nonneg`, `initial_level_mono_weights` | PROOF-READ (from L6, L7) |
| Theorem (a) | local form | `Formalism.L2.G.loc_proved`, `TraceSpectra.stmtE`, tower `stmtE_of_chain` ... `stmtE_of_OpNS`, `TestSideCounting.theorem_II_closed_of_test_bound`, `Pf14.theorem_II_of_split_cloud_bounds` ... `theorem_II_of_edge_bound_constants`, `Pf14.prvE_of_gl_operators_form_representation`; discharge `G.second_theorem_closed_everywhere` | assembly PROOF-READ; uses L7 |
| Theorem (b) | at the points of a family (= `AuxBlock8.adm6`) | `G.family_second_bound_of_theorem`, `G.Joints.type_two_hypothesis_of_counts`, `Joints.LPprime_mono_kappa`, `Joints.LPprime_min_one`, `G.Nm_le_Sc`, `G.w''_le`, `G.two_b'_le_a`, `G.second_theorem_absolute_constant` | PROOF-READ |
| Theorem (c) | closed form | `G.second_theorem_closed_form`, `G.SecondTheoremAtFamily`, `MainNotions.Closed`, `FamP.Large` | PROOF-READ |

Note on L7: there is no single Lean declaration with the statement of L7. It is the intermediate assertion that `edgeStep_of` establishes (objects `rank Sg`, `n2`, `floor X`, `oS`, `tT`, `D1`, `Fvb = sum_o Fv i o`, `Sy = Theta(sum_o Fs i o)`, `sh`, `c' = cPrime n' r |TT| c0 cpp cStar = c* + omega`) from `hL3` (symbol realisability), `hg2` (symbol space rank, `symbol_space_at` from `SelectionLemmas.Conclusion2`), `basis_fin`, `edgePlane`, `flatSrc` and `hCl` (cloud step) before the call `edgeFamOf D hM hBP hInc ...`. The bounds were read off that proof: `hTle` (floor X <= t0 with C_t0' = max(Ct0, |Cdeg|)), `hoS` (oS <= om), `htT` with `initial_level_mono_weights`, `hD1`, and the count from `hrank`, `hcount` and `norm_index_count_bound` with C_r = max(Crk, 1). Constants: C_1 = max(Cg, C2, C3, 2, |CLa|, CD1).

## Lean declarations read

PROOF-READ (proof body read, text follows it):
- `Formalism.L2.G.loc_proved`, `Formalism.L2.G.Loc`, `Formalism.MainNotions.G.criterion_restricted_of_closed`, `TraceSpectra.stmtE`, `PairMembershipBlocks.stmtE_of_chain`, `stmtE_of_pl`, `restPl_of_restChain_of_restLink`, `restLink` (one line), `stmtE_of_last`, `Proposition5Numerics.stmtE_of_mem`, `TestSideWords.stmtE_of_MP`, `stmtE_of_TenMP`, `TestSideCounting.stmtE_of_TenNS`, `stmtE_of_OpNS`, `theorem_II_closed_of_test_bound`, `cleaning_of_admitted`, `plane_gram_of_admitted`, `plane_gram_lemmas_of_admitted` (assembly only), `stmtE_of_rests`, `stmtE_of_rest6b`.
- `Pf14.theorem_II_of_split_cloud_bounds`, `theorem_II_of_cloud_bound_Y`, `theorem_II_of_cloud_bound_X`, `theorem_II_of_cloud_bound`, `prvE_degree_five_of_adm_sources_realisable`, `theorem_II_of_edge_bound`, `theorem_II_of_edge_bound_constants`, `prvE_of_gl_operators_form_representation`.
- `Pf14.manyEdges`, `incl`, `incl_apply`, `incl_inj`, `colSpan_map`, `colSpan_one`, `lattice_of`, `card_quot`, `psi`, `psi_apply`, `psi_surj`, `psi_smul`, `psi_ker_inj`.
- `Pf14.s7`, `goodRank_of_prim`, `p_nonunit`, `be_add_right`, `be_smul_right`, `be_smulK_right`, `be_sum_left`, `smith_mem`, `dvd_of_add`.
- `Pf14.asm`, `w_ne_zero`, `mem_scale`, `scale_neg_mono`, `scale_pos_le`, `ValLe.mono`.
- `Pf14.num`, `numeric_product_inequality`, `num_size`, `level_bound_numeric`, `num_count`.
- `Pf14.edgeFamOf`, `lamAt_add`, `Ar_add`, `isDominant_add`, `nuOf_add`, `dualWeyl_mul`, `tensorLat_mul`, `V_mul`, `mulV`, `scale_scale`, `toV_mul`, `HL_mul`, `Re_mul`, `edge_lattice_mul_of_weight_sum`, `scale_zpow_mono`, `scale_mono`.
- `Pf14.restEdge_of`, `edgeStep_of` (assembly; its inputs are STATEMENT-READ or INFERRED), `initial_level_nonneg`, `initial_level_mono_weights`, `norm_index_count_bound`, `lambda_zero_eq_product`, `restCloudY_of`, `theta_exists` (assembly).
- `G.second_theorem_absolute_constant`, `G.second_theorem_closed_everywhere` (assembly: how the 37 clauses are supplied; the supplying lemmas are not read), `G.second_theorem_closed_form`, `G.family_second_bound_of_theorem`, `G.Joints.type_two_hypothesis_of_counts`, `Joints.LPprime_mono_kappa`, `Joints.LPprime_min_one`, `G.Nm_le_Sc`, `G.w''_le`, `G.two_b'_le_a`, `G.Ev`, `G.Ev.and`, `G.Ev.x1`, `G.plane_count_theorem_with_constants`, `G.split_theorem_with_constants` (assembly), `Formalism.L2.G.local_model_results` (field list).

STATEMENT-READ (definitions or statements):
- `tableLineDegreeFive.aux₃`, `OrbitHyp`, `WeightHyp`, `La`, `tBound`, `admitted` (37 clauses, all listed), `ConclusionE`, `ClosedFormOfAdmitted`, `OrbitValuationBound`, `Stmt`, `AdmF`, `FamilyClosedForm`, `adm1`, `adm2`, `FewBadOrbits`, `LevelPrimesProviso`, `adm22`, `FilteredProjectionCriterion`; `G.SecondTheoremReduced`, `G.SecondTheoremAtFamily`, `G.Adm6F`, `AuxBlock8.adm6`, `G.Loc6` (all fields), `G.LPOneEvery`, `G.BePerfect`, `G.DualHeightInclusion`, `G.ExtremalProjectorTools`, `G.tool_statements_hold` (statement), `G.derived_statements_with_constants` (statement).
- `G.HidaSetting`, `G.UnramifiedQuadraticSetting`, `G.colSpan`, `G.IsLattice`, `G.twistVec`, `G.extO`, `G.IsBaseWeight`, `G.IsDominant`, `G.lamAt`, `G.H0`, `G.Hten`, `G.nuOf`, `G.Vsp`, `G.dimV`, `G.toV`, `G.HL`, `G.Edge`, `G.IsEdge`, `G.IsEdgeBasis`, `G.LeAt`, `G.HLe`, `G.Ar`, `G.scale`, `G.Re`, `G.Re'`, `G.be`, `G.Nsrc`, `G.Ntgt`, `G.GoodRankK`, `G.LPprimeAt`, `G.LPprime`, `G.LPprimeOne`, `G.goodU`, `G.goodEll`, `G.orbitSmallMultiplicity`, `G.goodG'`, `G.orbitWindowCount`, `G.IsGoodOrbit`; `GradedWeylDivisibility.dualLat`, `tensorLat`, `dualWeyl`, `nablaLTw`; `Formalism.G0.GoodOrbitIntervalTileCondition`, `CondA`, `CondTiles`, `CondIntervals`, `Marked`, `cell`, `window`.
- `Pf14.ManyEdges`, `S7`, `Asm`, `Num`, `SrcTests`, `EdgeFam`, `ValLe`, `Hyps`, `t0`, `om`, `EdgeStep`, `RestEdge`, `SymbolRealisableBound`, `CloudStep`, `CloudAt`, `SymbolRealisableAt`, `SourcesRealisable`, `RestCloud`, `PrimStep`, `TestStep`, `PrimAt`, `TestAt`, `SourcePrimitiveIntegrality`, `RemainingInputsAfter`, `IsTrueTheta`, `symbolSpaces`, `G2d`, `dT`, `restW`, `flW`, `flatDeg`, `remainingWeightVectorCount`, `EdgeFamOf`; `SourceCleaning.cPrime`; `SelectionLemmas.SecondPartClosed`, `SelectionLemmas.Conclusion2`; `PlaneGram.stmt` (statement).
- Family layer: `G.L1`, `L2`, `KG`, `rG`, `hG`, `N1`, `Gp`, `cG`, `La`, `Qp`, `c0num`, `NplusF`, `DIIf`, `tIIf`, `kapIIf`, `winA`, `winB`, `Nstar`; `Formalism.BasicNotions.Scale` (fields, `A = 26`, `p0`, `delta1`, `a`, `b'`, `X'`, `w''`); `SizeData₂.Sc_eq`, `ParameterChoice'.kS_le`, `Del_ge`; `MainNotions.Closed`, `FamP.Large`.

INFERRED (names and dominator sizes only): the cones of `sources_realisable_holds` (38), `rest6a` (97), `test_bound_of_two_halves`, `restCloudB_of_op` (81), `restTSOp_of_ten` (24), `TestSideWords.tensor_operators_holds` (306), `restFlat_of_Xi` (47), `restXi_of_NS` (47), `restNS_of`, `restMEM_of_last` (386), `noOpStep` (33), `restChain` (59), `restLink` cone (54), `proposition5_holds` (431), `restMemb` (199), `restPick` (123), `opSteps_of` (114), `restWord_of_steps` (83), `restT` (47), `restN` (45), `PlaneGram.stmt` (544), `SelectionLemmas.Pf.secondPartClosed` (906), `symbol_space_at`, `frames_of`, `edgePlane`, `flatSrc`, `basis_fin`, `level_lower_bound_terms`, and the Joints/TopChoiceBounds lemmas of `second_theorem_closed_everywhere`. Total: stmtE subtree 2160 declarations, 28,358 lines; second_theorem_absolute_constant subtree 178 declarations, 2,039 lines.

## First Lean root check

The first root `Formalism.L2.G.loc_proved : Loc`, `Loc.p14R : ∀ D, SecondTheoremReduced D`, is the conditional local form (admissibility package ⇒ ∃ C₀ > 0 ∀ C ≥ C₀, aux₃ C). Part (a) of the printed theorem is this statement with the package discharged by `second_theorem_closed_everywhere` (which itself uses `loc_proved` through `local_model_results`). Part (b) is `AuxBlock8.adm6` at the points of a family (the sketch's statement). Part (c) is `second_theorem_closed_form`. The sketch agrees with Lean (it abbreviates the list of size conditions as "..."); all conditions are printed in full.

## STATEMENT PASS (unit is Ready B; done anyway because the statement involves unfolded predicates)

- `aux₃ D C` does not depend on D. Unfolded to (H1)–(H12) and LT_II(C): `OrbitHyp` = good pattern (`GoodOrbitIntervalTileCondition` = CondA ∧ CondTiles ∧ CondIntervals with parameters (L₂, r−1, r, ⌈1/δ⌉, M₀, G′, N₁)) ∧ 2L₁ ≤ L₂ < ⌈1/δ⌉ ∧ 3G′ ≤ n′; `WeightHyp` = base weight ∧ dominant ∧ window inequalities; `LPprime` = 4(D+1) ≤ c* ∧ ∀ lattices LP′_L; `LPprimeAt` and `GoodRankK` printed in the conventions. Lean variable m+1 is printed as 𝗄; r as ϱ; t as t_*; (de, h, x) as (δ, h, z); (TT, aT, bT, a, cpp, c0, Dp) as (𝖳, α, β, a_*, c′, c″, D).
- `adm6 D L K` unfolded with the family-level parameter functions (`L1`, `L2`, `rG`, `KG`, `hG`, `N1`, `Gp`, `Qp`, `cG = 4 Sc`, `c0num = 2b′ + 2cG`, `NplusF = 40 n′ δ₁`, `DIIf`, `tIIf`, `kapIIf`, `winA`, `winB`, `La K`, `Scale.A = 26`, `p0 k = k² x²⁶`).
- No Lean identifier remains in the printed statements.

## Disagreements / remarks for the editors

1. Notation: local letters were chosen to respect C.1: 𝗄 (Lean m+1), ϱ (edge type r), t_* (exponent t), z (Lean x, the local real), a_* (Lean a), c′, c″ (Lean cpp, c0), ⟨F,G⟩ for the pairing `be` (b is a fixed letter), 𝖳 for the orbit tops (TT), 𝖽 for `flatDeg`, N_♭, N_♯, T_♭, T_♯ for (nb, n2, ⌊X⌋, oS), 𝗳/𝗴 for the flat and rest vectors. R01's writer may have chosen other names for HL, R_e, R′_e, N_src, N_tgt and the pairing; the recollection in the conventions follows Lean.
2. The sketch of P7.S7.R40 describes the Loc6 field `lpOneEvery` (`Formalism.L2.G.Model.lPOneEvery`) as "a rank-one LP statement at every lattice". Its Lean statement `G.LPOneEvery` is a transport statement: LP′ at one lattice (with 4(D+1) ≤ c*) implies LP′ at every lattice. This unit cites it in that form.
3. Order/dependency: `local_model_results (h : Loc) : Loc6` takes this unit's first root as input (field `p14R`), while this unit's proof uses other fields of Loc6 (`bePerfect`, `lpOneEvery`, `dualInclusionLattices`, `products_sections_integral`, ...) and `extremal_projector_tools_of_loc`. There is no circularity in Lean (loc_proved does not use Loc6), but R40 (placed before R33) packages R33's statement as one of its fields; the order check should treat the field `p14R` of R40 as R33 itself.
4. Results used that are not in `deps`: P7.S7.R39 (Smith normal form, cited as "compare"; the submodule form is quoted from Lang, Algebra III Thm 7.8), P2.S5.R03a (good patterns), P2.S4.R01a (scale), P3.S4.R02 (master datum), P3.S4.R03 (size data, S_c = 4kΔ), P3.S4.R04a (parameter record, (Q7)), P3.S4.R07 (gain constants, tiers, largeness), P3.S4.R07a (numbers r_G, N₁, G′, L₁, L₂, c_G, c₀, Q_p, La(K), D_II, t_II, κ_II), P0.S2.R03 (families, closedness). Textbook facts: Atiyah–Macdonald Cor. 5.8 (contraction of maximal ideals in integral extensions), Bernoulli's inequality, the elementary divisor theorem.
5. Two statements of R40 used directly: (M) products of sections (`LevelPrimesProviso`, field `criterionClauseThirtySix := Model.products_sections_integral`) and (DI) dual inclusion (`DualHeightInclusion`, field `dualInclusionLattices`), plus the transport statement (T) (`LPOneEvery`). Where Lean invokes `BePerfect` (in `s7` and `edgeFamOf`) only the direction "⟨R_e, R′_e⟩ ⊆ O" is used; the text derives it from the definitions R_e = w^{−A}H_e, R′_e = w^{−A}H_e^∨, p = w² (different but equivalent route).
6. Hypothesis "a master datum exists" in (a), L7, L8: Lean proves `∀ D : D7, ConclusionE D`; the constant is extracted at one D (`second_theorem_absolute_constant` does a case split on `Nonempty D7`). Printed faithfully.
7. Local form restricted to δ > 0, z > 1 (Lean: arbitrary reals); covers the application. Lean's (H8) uses natural subtraction; equivalent to N₁ + 3ϱ ≤ 𝗄.
8. Two hypotheses of `SecondTheoremReduced` (existence of constants for `SourceCleaning.aux₃` and `PlaneGramData.aux₃`) are discarded by `criterion_restricted_of_closed` (dead hypotheses).

## Ledger entries

- **P7.S7.R33.L7** (flat and rest data at an edge into the standard lattice): proof not reconstructed. Lean entry point: `Formalism.MainNotions.Pf14.RestEdge` / `Formalism.MainNotions.Pf14.restEdge_of` applied to `Pf14.sources_realisable_holds` and to `Pf14.restCloud_of_X ∘ restCloudX_of_Y ∘ restCloudY_of (TestSideCounting.rest6a, TestSideCounting.test_bound_of_two_halves (restCloudB_of_op (restTSOp_of_ten tensor_operators_holds), restFlat_of_Xi (restXi_of_NS (restNS_of (restMEM_of_last noOpStep (restPl_of_restChain_of_restLink restChain restLink) arith) proposition5_holds)))))`, with `cleaning_of_admitted`, `plane_gram_of_admitted` (PlaneGram.stmt), `plane_count_theorem_with_constants` (SelectionLemmas.Pf.secondPartClosed), and the admissibility package discharged by `G.second_theorem_closed_everywhere`; the statement of L7 is the part of `Pf14.edgeStep_of` before its call of `edgeFamOf`. Size: about 2,300 declarations, about 30,000 lines.

Page count reported by the harness: 15.

## REVIEW RESPONSES

Referee report: `E:/Riemann Hypothesis/paper/tex/reviews/P7_S7_f.review.md`. Numbers refer to its findings. Referee's own reading (PROOF-READ): `loc_proved`, `criterion_restricted_of_closed`, `aux₃` and all its definitions, `manyEdges`, `smith_mem`, `dvd_of_add`, `goodRank_of_prim`, `s7`, `p_nonunit`, `asm`, `num` (+ `num_size`, `level_bound_numeric`, `num_count`, `numeric_product_inequality`), `edgeFamOf`, `HL_mul`, `Re_mul`, `edgeStep_of` (whole body), `restEdge_of`, `theorem_II_of_edge_bound_constants`, `prvE_of_gl_operators_form_representation`, `Model.products_sections_integral`, `Model.dualInclusionLattices`, `adm6`, `type_two_hypothesis_of_counts`, `LPprime_mono_kappa`, `LPprime_min_one`, `second_theorem_absolute_constant`, `second_theorem_closed_form`, `family_second_bound_of_theorem`, `Nm_le_Sc`, `w''_le`, `two_b'_le_a`, `Ev`, `Ev.x1`, `Closed`, `FamP.Large`; STATEMENT-READ: `CloudStep`, `second_theorem_closed_everywhere` (assembly), `LPOneEvery`, `BePerfect`, `DualHeightInclusion`, `LevelPrimesProviso`, `FamCore`.

1. (blocker, L7 proof missing) NOT REPAIRED: the proof is the cone of `Pf14.RestEdge` with the package discharge (about 2,300 declarations); the Ledger entry stays. Statement of L7 now PROOF-READ by the referee against the assembly of `Pf14.edgeStep_of` (the data passed to `edgeFamOf`; constants `max Ct0 |Cdeg|`, `CD1`, `max Crk 1`, `max Cg (max C2 (max C3 (max 2 (max |CLa| CD1))))`). Needs a further split by the editors (W9).
2. Fixed: positivity sentence now cites (H1), (H3), (H6), (H11) and treats $C>0$.
3. Fixed: $\mathrm{La}_C,\kappa_C,t_C,(\mathrm H_C),\mathrm{LT}_{II}(C)$ defined for $C\ge0$; at $C=0$ the products $C\log a_\ast$ are read as $0$; (c) proof notes that the argument of (b) remains valid at $C=0$.
4. Fixed: local datum restricted to $0<\delta\le1$, $h\ge0$, $z>1$; (H2) and (b)(i) cite P2.S4.R05a (2) with parameters $(L_2,\varrho-1,\varrho;\delta,h,z)$, resp. $(L_2,K_G,r_G;\delta_1,h_G,x)$, and name the derived numbers $U,M_0,G',N_1$; proof of (b) records $0<\delta_1\le1$, $h_G\ge0$; Remark (3) updated.
5. Fixed: (LP1)-(LP4) numbered as in the printed R01 (L3 proof updated); $p\ge5$ added to the recollection; one-line dictionary to R01's notation (the notation used is that of the recollection in R40).
6. Fixed: Smith normal form cited as Appendix A entry A.3.4 (Lang III Thm 7.8 as the form).
7. Fixed: (M) cites R40.L11 plus the product rule, (DI) cites R40.L7, transport cites R40.L10, perfectness R40.L8 (Remark (2)).
8. Fixed: in L7 the weights $\lambda_1,\lambda_2$ are now defined after the datum is quantified.
9. Fixed: L8 applies L5 (iii) with $(C_{t0},C_{D1},C_r)=(1,C_{D1},1)$, as `edgeStep_of` does (`num C 1 CD1 1`).
10. Fixed: title "for edges of type at least 2".
11. Fixed: the count in the proof of (a) renamed $\Xi$.
12. Fixed: $\lceil t_{II}\rceil_+$ in the statement and the proof of (b) (Lean `⌈tIIf …⌉₊`).
13. Fixed: "$L_2=0$ if there is no such prime; the set is bounded by $L_1(2)$" (Lean `sSup`).
14. Fixed: $2r_Gn'\lfloor c_G\rfloor\le2r_Gn'c_G$ mentioned in $t_C\le t_{II}$.
15. Fixed: new Remark (4) explains why Lean's "eventually at the points" form of the property of (c) and of the conclusion of (b) agrees with, resp. is weaker than, the printed form.
16. Fixed: sentence after the theorem: $C_{II}$, $C'_{II}$ are absolute (level 0).
17. Fixed: Remark (1) names the admissibility package in words (no clash with `\ASK`).
18. Fixed: all Lean names in the Ledger are full names (script check: all exist; `Formalism.MainNotions.G.Joints` is named as a namespace).
19. NOT REPAIRABLE in the chunk: editors to number the lemma list L1-L8 (W9) and add to `deps`: P2.S4.R05a, P2.S5.R03a, P2.S4.R01a, P3.S4.R02, P3.S4.R03, P3.S4.R04a, P3.S4.R07, P3.S4.R07a, P0.S2.R03, A.3.4 (and the R40 lemmas L7, L8, L10, L11 of chunk P7_S7_e); then re-run the order check.

Rebuild after repair (`build_section.py … --name P7_S7_f`): OK, 17 pages, 0 undefined control sequences, 39 undefined references (all to other chunks: R01, R40 and its lemmas L7, L8, L10, L11, A.3.4, A.8.5, P2.S4.R05a, P2.S5.R03a, P2.S4.R01a/b, P3.S4.R02/R03/R04a/R07/R07a, P0.S2.R03, P5.S2.R11), 0 multiply defined labels, 0 overfull boxes > 10pt.

## CLOSURE

Closing editor pass on `P7_S7_f.tex` (job P7_S7_f). Build after the pass (`build_section.py ... --name P7_S7_f_close`): OK, 32 pages (17 before), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt, 66 undefined references, all to labels of other files that are in `label_index.tsv` (script check: no `\cref` to a label that is neither in the file nor in the index). All 243 Lean names of the file exist in the declaration index (script check).

Outcome in one sentence: the blocker (proof of `res:P7.S7.R33.L7`) is no longer a blank. L7 now has a complete proof from four precisely stated propositions (`res:P7.S7.R33.L14`, `L15`, `L20`, `L21`), and everything between them is proved on the page (new results `L9` to `L13`, `L16` to `L19`, `L22`). The four propositions are NOT proved; they are the content of the one remaining Ledger remark `rem:P7.S7.R33.ledger`. No statement of an existing numbered result was changed.

### Ledger items (the single remark `rem:P7.S7.R33.ledger`, old parts "Missing", (A), (B), (C), (D))

| # | item (old Ledger part) | kind | Lean read | action |
|---|---|---|---|---|
| 1 | Assembly of the edge step: the part of `Pf14.edgeStep_of` before `edgeFamOf` ("Missing", (A)) | (4) | `Pf14.edgeStep_of` PROOF-READ (whole body), `restEdge_of` PROOF-READ, `basis_fin` PROOF-READ, `norm_index_count_bound` PROOF-READ (first half) | written: proof of `L7` (Steps 1 to 5), following the Lean order (symbol space, frames, Witt identification, realisation, basis, edge basis, cloud step, flat sources, bounds, count) |
| 2 | Witt identification (A) | (1) | `G.WittIdent`, `G.IsWittIdent`, `G.algOfIdent` STATEMENT-READ | cited: `res:P7.S7.R40.L16` |
| 3 | The identification Theta, edge-adapted coordinates (A: `theta_exists`, `IsFlatIdent`, `CloudAt`) | (4) | `Pf14.theta_exists` PROOF-READ (assembly); `Pf14.IsFlatIdent`, `Pf14.IsTrueTheta`, `L2.G.Model.thF`, `Th0`, `Lin`, `Aa`, `Nv`, `kapR`, `Mx`, `G.liftSubst`, `G.InWj`, `G.InA`, `G.InWjRg`, `G.sigMat`, `G.sigPow`, `LatticeSystems.la_tw` STATEMENT-READ (definitions); `gen_equiv`, `gen_A`, `gen_R`, `tr_theta`, `tr_tens_lift`, `tr_tens_int` STATEMENT-READ; `TestSideCounting.transStep` PROOF-READ | written: `L9` (transport of lattices to the standard tensor lattice, multiplicativity) and `L10` (the flat model: Theta_h explicit, (iii) integrality, (iv) edge lattices). The proofs on the page are direct computations from the definitions with `res:P7.S7.R40.L1`, `L2`, `L3`; they agree with the formulas used in `transStep` (PROOF-READ); the bodies of `gen_A`, `gen_R`, `tr_theta` were not read |
| 4 | Edge basis adapted to e (A: `edgePlane`) | (4) | `G.EdgePlane` STATEMENT-READ, `G.ratPlane`, `G.IsEdgeBasis`, `G.matQ` STATEMENT-READ; `Pf14.edgePlane` body NOT read (28 declarations of linear algebra) | written: `L11`, with a self-contained proof (preimage of a plane in p^{-1}L/L); pointer to `Pf14.edgePlane` |
| 5 | Frames of the good pattern (A: `frames_of`) | (4) | `Pf14.frames_of` PROOF-READ; `WittFrameLocaliserOrders.bf_seq` (statement and construction, first 60 lines), `bf_frames` (statement, first 40 lines), `bf_Seq`, `bf_F`, `bf_tp` STATEMENT-READ; `G.Frames`, `Frames.Valid`, `Frames.letters`, `IsW`, `LLset`, `dist`, `GapGt`, `oldest`, `Pf14.FramesOK` STATEMENT-READ; `res:P2.S4.R05a` read | written: definition `L12` (a) and lemma `L13` (construction from the marked tiles, reasons for (V1) to (V6) and the adaptedness; remaining bookkeeping delegated) |
| 6 | Symbol spaces, generators, localiser (A: `symbol_space_at`, `SymbolRealisableBound`, objects "not unfolded") | definitions | `G.SegRing`, `G.RRing`, `G.XX'`, `G.plEmb`, `G.nmEmb`, `G.geR`, `G.ordDeg`, `G.phSeg`, `G.IsLabel`, `G.RRdeg`, `G.Gen`, `G.vsDeg`, `G.twistSub`, `G.twistMat`, `G.sDegs`, `G.valS`, `G.lam1S`, `Pf14.symbolSpaces`, `Pf14.G2d`, `Pf14.dT`, `Pf14.restW`, `Pf14.flW`, `Pf14.flatDeg`, `Pf14.E0`, `SourceCleaning.mStar`, `alpha`, `alphaMax`, `Qj`, `zF`, `cPrime`, `Arow`, `evensBefore`, `Del`, `Dtop`, `DtopProd`, `R0`, `Pf14.SPtrue`, `Pf14.symB`, `TestSideCounting.SPR`, `pmat`, `SourceCleaning.Realisable` all STATEMENT-READ; `TestSideCounting.subst_SPtrue` STATEMENT-READ | written: definition `L12` (b) to (g) in ordinary mathematics; the localiser is printed in the edge-adapted coordinates (`SPR`), with the identity `subst (SPtrue) = SPR` delegated |
| 7 | Rank and normal degree of the symbol module (A: `symbol_space_at`, `SelectionLemmas.Conclusion2`; C: `plane_count_theorem_with_constants`, `secondPartClosed`, 906) | (5) | `Pf14.symbol_space_at` STATEMENT-READ and body read to line 408, `Pf14.GainBoundAt`, `SelectionLemmas.Conclusion2` STATEMENT-READ, `G.plane_count_theorem_with_constants` PROOF-READ (assembly), `SelectionLemmas.Pf.secondPartClosed` (one-line body, children listed) | stated precisely as proposition `L14`; proof OPEN |
| 8 | Symbol realisability bound (A: `SymbolRealisableBound`, `sources_realisable_holds`) | (5) | `Pf14.SymbolRealisableBound`, `SymbolRealisableAt`, `SourcesRealisable` STATEMENT-READ; `sources_realisable_holds` PROOF-READ (assembly), `symbol_realisable_general_rank` PROOF-READ (assembly), `exists_pol_family_of_mem_gen_of_vsDeg_le` (statement, first 30 lines) | stated precisely as proposition `L15`; proof OPEN |
| 9 | Flat sources (A: `flatSrc`) | (4) | `Pf14.flatSrc` PROOF-READ, `scale_shift` PROOF-READ | written: `L16` with proof |
| 10 | Cloud step, primitivity (B: `PrimStep`, `TestSideCounting.rest6a`, 97) | (4) | `rest6a`, `source_integrality_of_substitution`, `primStep_of` PROOF-READ; `transStep` PROOF-READ; `spStep`, `SPR_ne`, `fr_pos_inj`, `arow_pos_inj` PROOF-READ; `bigInd`, `big_core`, `famG_li`, `famG_sum`, `expand`, `thAll_monomial` PROOF-READ; `posInd`, `key_inj` PROOF-READ; `TransStep`, `SPStep`, `SubstPol`, `BigInd`, `Xs`, `dg`, `IsMultiHom`, `PrimStep`, `PrimAt`, `GradedWeylDivisibility.SSBasis`, `ssIdx`, `colLex`, `card_all` (statement), `nu_odd` (statement) STATEMENT-READ | written: definition `L17` (source data) and lemma `L18` with full proof (rest vectors from restricted standard monomials; independence by leading monomials; localiser non-zero modulo w; direct summand) |
| 11 | Cloud step, count and source exponent (A: clause of `CloudAt`; `restCloud_of_X`, `restCloudX_of_Y`) | (4) | `restCloud_of_X`, `restCloudX_of_Y`, `restCloudY_of` PROOF-READ; `count_of_exact`, `top_count`, `dimV_eq`, `weylDim_cons_le_choose_mul`, `weylDim_shift`, `weylDim_dual` PROOF-READ; `Re_le_scale_HL`, `edge_lattice_adapted_basis`, `ten_basisO`, `pos_basisO`, `ordMax` PROOF-READ; `ordMax_rest` STATEMENT-READ (the bound is recomputed on the page) | written: `L19` with proof |
| 12 | Cloud step, test functionals (B: `TestStep`, `test_bound_of_two_halves`) | (4) for the composition | `test_bound_of_two_halves` PROOF-READ; `TestStep`, `TestAt`, `RemainingInputsAfter` STATEMENT-READ | written: `L22` with proof from `L20`, `L21` |
| 13 | First half of the test step (B: `RestCloudB`, `restCloudB_of_op` 81, `restTSOp_of_ten` 24, `tensor_operators_holds` 306) | (5) | `CloudBStep`, `CloudBAt`, `SgOp`, `OpCl`, `opWord`, `RestCloudB` STATEMENT-READ; `restCloudB_of_op` (one-line body) | stated precisely as proposition `L20`; proof OPEN |
| 14 | Second half of the test step (B: `RestFlat`, `restFlat_of_Xi`, `restXi_of_NS`, `restNS_of`, `restMEM_of_last`, `proposition5_holds`, ...; C: `cleaning_of_admitted`, `plane_gram_of_admitted`, `PlaneGram.stmt`) | (5) | `FlatStep`, `FlatAt`, `RestFlat` STATEMENT-READ; `restFlat_of_Xi` (one-line body); `cleaning_of_admitted`, `plane_gram_of_admitted` PROOF-READ (assembly); `SourceCleaning.aux₃` and its six conclusions STATEMENT-READ; chain `stmtE` ... `stmtE_of_OpNS`, `theorem_II_closed_of_test_bound` PROOF-READ (assembly) | stated precisely as proposition `L21`; proof OPEN |
| 15 | The admissibility package (D: `tableLineDegreeFive.admitted`, `G.second_theorem_closed_everywhere`, 177) | (5), partly (1) | `tableLineDegreeFive.admitted`, `G.second_theorem_closed_everywhere` PROOF-READ (assembly) | the clauses used by the printed proofs are cited where used: `res:P7.S7.R40.L5`, `L7`, `L10`, `L11`, `L14` (c), `L16`; the discharge of the other clauses stays OPEN (Ledger (E)); it is needed only inside `L14`, `L15`, `L20`, `L21` |
| 16 | Numerical bookkeeping of the edge step (A: `norm_index_count_bound`, `level_lower_bound_terms`) | (3) | `norm_index_count_bound` PROOF-READ (first half), `level_lower_bound_terms` STATEMENT-READ, `hyps_basic` (first 30 lines) | written in Step 5 of the proof of `L7` (two short computations), one pointer |

Counts: (1) 2 (items 2 and the part (1) of 15), (2) 0, (3) 1, (4) 8 (items 1, 3, 4, 5, 9, 10, 11, 12), (5) 5 (items 7, 8, 13, 14, 15); item 6 is the definition needed to state 7, 8, 13, 14.

### What leaned on the Ledger (B of the assignment)

- Proof of `L7`: "Not reconstructed in this paper" replaced by a proof (modulo `L14`, `L15`, `L20`, `L21`, said at its beginning and end).
- Remark `rem:P7.S7.R33.formal` (1): "the lemmas listed in the Ledger" replaced by the true status (the discharge of the package is not reconstructed; the printed proof uses the clauses that are results of R40 and the four propositions).
- Header comment of the file updated.
- Ledger remark rewritten: nothing resolved remains in it; it names exactly the four open propositions, their entry points and sizes, and the admissibility package.

### Flagged proofs (C)

- `audit_P7_f.md`: no "proof repair" entry for the units of this file (its six deviations were statement corrections, already applied).
- Review finding 1 (blocker, proof of L7 missing): the reduction is now on the page; the four inputs are open (see above). Review finding 19: blueprint item (lemma list and `deps`), not printed text.

### Statements added (for the auditor)

- `L9` (lemma): not one Lean declaration; the content of `TestSideCounting.tr_tens_lift`, `tr_tens_int` and of the first half of `transStep` (transport by `blockAct M`, `M = Mx`), stated for the lattice `hW^k` and for the edge with basis `h phi(g)^{-T}`.
- `L10` (lemma): `Pf14.theta_exists` for the flat weight `flW d` and `vec = parity` (Lean: any flat weight `IsFlat vec d lam0`), with Theta made explicit (`IsTrueTheta`); hypotheses `1 <= r`, `r < m+1` as in Lean (`hr1`, `hr2`); (i) is an auxiliary statement proved on the page.
- `L11` (lemma): `G.EdgePlane` (three clauses; Lean clause 2 has the hypothesis `r <= m+1`, printed as `0 <= rho <= k`).
- `L12` (definition), `L17` (definition): see item 6 and item 10. Lean's junk conventions: `Frames.oldest` has a default value when fewer than r even letters precede x; under (V2), (V3) this case does not occur for new letters, which is said in (V6). `G2d` uses truncated subtraction: printed as `max(d(s) - E(s), 0)`. `Frames.fr j i` for `i >= r` is not used by any notion and is dropped (a frame system in the printed sense extends to a Lean `Frames` by `fr j i := fr j 0` for `i >= r`).
- `L13` (lemma): `Pf14.frames_of` (hypotheses `Even n'`, `2 <= r`, `1 <= L1`, `OrbitHyp`).
- `L14` (proposition): `Pf14.symbol_space_at` composed with `G.plane_count_theorem_with_constants` (existence of the constants at a master datum); `C_g = 3041 + |C_k|`; both rank clauses of `GainBoundAt` are printed.
- `L15` (proposition): `Pf14.sources_realisable_holds` at the constant `C_La` of `L14` (Lean: every tuple for which the admissibility package holds), threshold 30; the symbol is printed as `P * D` with the localiser in adapted coordinates (`subst_SPtrue`); `Realisable` is printed for polynomials of multidegree d (equivalent there to the Lean form `forall d, HasMultideg sig d -> HasMultideg F d`).
- `L16` (lemma): `Pf14.flatSrc` with Theta = Theta_h.
- `L18` (lemma): `TestSideCounting.rest6a` (Lean: `exists C1 > 0`, here `C >= 1`, which is the value chosen in Lean; the hypothesis `admitted` of the Lean statement is unused there and is not assumed).
- `L19` (lemma): (i) `Pf14.count_of_exact` with `n2 = N_sharp`; (ii) `Pf14.Re_le_scale_HL` with `M = omega` through `Pf14.ordMax_rest`.
- `L20` (proposition): `TestSideCounting.CloudBStep` as supplied by `restCloudB_of_op` (constants `C_K`, `C_Lambda`).
- `L21` (proposition): `TestSideCounting.FlatStep` as supplied by `restFlat_of_Xi` (constants `C_tF`, `C_DF`, `C_F`).
- `L22` (lemma): `TestSideCounting.test_bound_of_two_halves` (`t_T = t_F + omega`, `D_1 = D_Lambda + D_F`).

### DELEGATED TO THE FORMALIZATION (new pointers of kind (c))

| declaration | read | why routine |
|---|---|---|
| `Formalism.MainNotions.TestSideCounting.substPol` | STATEMENT-READ (`SubstPol`) | a linear change of the variables of each letter preserves the multidegree |
| `Formalism.MainNotions.Pf14.edgePlane` | STATEMENT-READ (`G.EdgePlane`) | the proof is on the page (linear algebra modulo p); the pointer records the formal counterpart |
| `Formalism.MainNotions.TestSideCounting.subst_SPtrue` | STATEMENT-READ | the substitution maps the linear forms of the localiser to variables; termwise computation on determinants |
| `Formalism.MainNotions.Pf14.frames_of` | PROOF-READ (assembly), construction read | the construction and the reason for each property are on the page; what is delegated is the indexing of positions modulo n' |
| `Formalism.MainNotions.TestSideCounting.card_all` | STATEMENT-READ | count of restricted semistandard tableaux by the bijection printed, then Weyl's formula (`res:P7.S7.R40.L1` (d)) |
| `Formalism.GradedWeylDivisibility.sSBasis` | STATEMENT-READ (`SSBasis`) | the standard monomial basis is indexed by its leading exponents with leading coefficient 1 (property of the diagonal term order) |
| `Formalism.MainNotions.Pf14.Re_le_scale_HL` | PROOF-READ | the argument is printed; the pointer records the formal counterpart of the bound on the exponents of the adapted basis |
| `Formalism.MainNotions.Pf14.level_lower_bound_terms` | STATEMENT-READ | comparison of two explicit expressions term by term |

### Editors' items (D)

1. Notation of R01 versus this file: applied earlier (dictionary sentence in the conventions); the new text uses the same local letters and avoids the fixed letters of C.1 (segment index gamma, positions y, level v, matrices sans-serif h).
2. Blueprint description of the field `lpOneEvery`: dismissed (blueprint only; the printed `res:P7.S7.R40.L10` has the transport form).
3. Order: the field `p14R` of R40 is this unit: dismissed for this file (handled in `res:P7.S7.R40.R1`).
4. Results used that are not in `deps`: dismissed (blueprint only). The new text adds the uses `res:P7.S7.R40.L1` to `L5`, `L14`, `L16`.
5. Statements of R40 used directly: applied (cited as `res:P7.S7.R40.L7`, `L10`, `L11`; now also `L1` to `L5`, `L14` (c), `L16`).
6. Hypothesis "a master datum exists": kept; the new propositions `L14`, `L15`, `L20`, `L21`, `L22` carry it for the same reason, `L9` to `L13`, `L16`, `L18`, `L19` do not need it.
7. Restriction to delta in (0,1], z > 1: no action (Remark (3)).
8. Dead hypotheses of `SecondTheoremReduced`: no action (Remark (1)).
Review finding 19 (lemma list and `deps`): dismissed (blueprint only); the new lemmas continue the numbering L9 to L22 and are placed before `L7`, which uses them.

## CLOSURE (PASS 2)

Second closing editor pass on `P7_S7_f.tex` (job P7_S7_f). Build after Pass 2 (`build_section.py ... --name P7_S7_f_close`): OK, 45 pages (32 after Pass 1; 15 originally), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 6pt), 103 undefined references, all to labels of other files present in `label_index.tsv` (`Missing crefs: []` script check). All 304 unique Lean names in `\Lean{...}` and all 23 `\LeanRef{...}` names exist in the declaration index (script check).

Outcome in one sentence: the four open propositions from Pass 1 (`res:P7.S7.R33.L14`, `L15`, `L20`, `L21`) are now all proved on the page from four deeper core propositions (`res:P7.S7.R33.L23`, `L25`, `L26`, `L30`) via new proved intermediate lemmas (`L24`, `L27`, `L28`, `L29`, `L31`, `L32`); `L20` in particular is reduced all the way down to `TestSideCounting.TenOp` (`TestSideWords.tensor_operators_holds`), `L14` down to `SelectionLemmas.AdmB` and the internal segment/residue-image estimates of `secondPartClosed`, `L15` down to `Pf14.spdeg` / `eSP_off` and the symbol-monoid realisability properties of `symbolGeneratorData` / `WittFrameLocaliserOrders`, and `L21` down to `RestMEM`, `Proposition5Gram`, `SourceCleaning.aux₃` / `OneSidedLemma4`, and `PlaneGramData.aux₃`. No statement of any existing result (`L1`–`L22`, `Theorem P7.S7.R33`) was altered.

### Lean declarations read (Pass 2)

- **PROOF-READ**:
  - `L14` chain: `Pf14.symbol_space_at` (whole body, lines 289–438), `Pf14.alphaMax_le`, `Pf14.letters_card_le`, `Pf14.dist_le`, `G.plane_count_theorem_with_constants`, `SelectionLemmas.Pf.secondPartClosed`, `second_estimate_of_restrictions`, `second_estimate_of_rank_bound`, `restSel`, `sel_compl`, `sel_isCompl_restrictSupport`, `sel_key`, `sel_li`, `sel_sat`, `restRank_of`, `restCount_of`, `restSeg_of`, `restDeg` (and `gen_bound`), `restPad`, `discriminant_nonzero_mod_uniformiser`.
  - `L15` chain: `Pf14.sources_realisable_holds`, `Pf14.oHyp_of`, `Pf14.symbol_realisable_general_rank`, `Pf14.exists_pol_family_of_mem_gen_of_vsDeg_le` (whole file, including `xx_span_MGen0`, `seg_SyS`, `sb_surj`, `sb_SPtrue`, `sb_multideg`), `Pf14.SyS_compZ`, `Pf14.sum_comp_range`, `Pf14.spdeg`, `Pf14.eSP_off`, `G.symbolGeneratorData.generator_pair_conditions_of_admitted`, `generator_path_homogeneous_holds`, `restMon`.
  - `L20` chain: `TestSideCounting.restCloudB_of_op`, `restCloudB_of_two`, `ontoAll`, `sizeStep`, `num_size2`, `log_size_bound_le`, `restCloudB_of_three`, `restPairTop_of`, `pairAt_of_tsop`, `restCloudB_of_pair`, `restRhoTop_of_pair`, `rhoTopStep_of_pair`, `rhoAtG_of_pair` (whole body), `restCloudB_of_top`, `restRho_of_top`, `rhoStep_of_top`, `ordMax_spec`, `restCloudB_of_rho`, `cloudBStep_of_rho`, `cloudBAt_of_rho` (whole body), `restTSOp_of_ten`, `restTSOp_of_opF`, `restTSOp_of`, `tsOpAt_of`, `restOpF_of_ten`, `opFAt_of_ten`, `peel_Re`, `G.test_side_explicit_identification`, `TestSideWords.tensor_operators_holds`, `tenOp_of_OB`, `tensor_operators_of_one_position`, `onePos_of_OB`, `operator_weight_bound_holds`.
  - `L21` chain: `TestSideCounting.restFlat_of_Xi`, `restFlat_of`, `realStep`, `realAt_gen` (whole body), `one_sided_lemma4_of_admitted_theorem_II`, `one_sided_lemma4_realisable`, `restXi_of_NS`, `restXiP_of_NS`, `xiAtP_of_NS`, `restXiN_of_P`, `xiStepN_of_P`, `restXi_of_N`, `restXi_of`, `xiAt_of`, `restND_of_adm`, `lemma4_element_normal_degree`, `cleaning_of_admitted`, `FD_HL`, `int_pair`, `pair_formula` (lines 58–97), `TestSideWords.restNS_of`, `nsStep_of`, `memCondition_of_theoremII`, `PairMembershipBlocks.restMEM_of_last`, `rest5aMono_of_cut`, `restWord_of_steps`, `opSteps_of`, `Proposition5Numerics.proposition5_holds`, `proposition5_of_three_parts`.
  - `(E)` admissibility package: `G.second_theorem_closed_everywhere`, `G.tool_statements_hold`, `G.derived_statements_with_constants`, `G.split_theorem_with_constants`.
- **STATEMENT-READ**:
  - `SelectionLemmas.Conclusion2`, `SelectionLemmas.AdmB`, `SelectionLemmas.SecondPartClosed`, `SelectionLemmas.Pf.Dat`, `Dat.Hyp`, `Dat.Dl`, `Dat.LamBar`, `Dat.Mj`, `Dat.LA`, `Dat.EE`, `Dat.bfam`, `Dat.SegOK`, `RestLam`, `RestSeg`, `RestPad`, `RestSum`, `DiscriminantNonzeroModUniformiser`, `GeneratorModuloUniformiser`.
  - `SourceCleaning.mStar`, `SourceCleaning.aux₃`, `PlaneGramData.aux₃`, `PlaneGram.stmtE`, `Pf14.SymbolRealisableGeneralRank`, `Pf14.flatDeg_bounds`, `G.symbolGeneratorData.GeneratorSpanInclusion`, `GeneratorImageIsSymbol`, `RestMon`.
  - `TestSideCounting.TenOp`, `OpBound`, `RestTSX`, `OpFAt`, `TSProp`, `TSOpAt`, `OntoAt`, `peelMap`, `OneSidedLemma4`, `OneSidedLemma4Element`, `kapFl`, `MultDiv`, `multDiv_kapFl`, `TY`, `RestFlat`, `RestXi`, `RestXiP`, `RestNS`, `TestSideWords.Proposition5Gram`, `NSAt`, `MemStep`, `Proposition5At`, `Lin`, `Lin_OpCl`, `nd_OpCl`, `HL_refl`, `FD_edge`, `fixed_symbol_normal_degree_zero`.

### DELEGATED TO THE FORMALIZATION (Pass 2 pointers of kind (c))

| declaration | read | why routine |
|---|---|---|
| `Formalism.MainNotions.SelectionLemmas.Pf.sel_compl` | PROOF-READ | saturation over a DVR implies a direct complement in a finitely generated free submodule |
| `Formalism.MainNotions.Pf14.letters_card_le` | PROOF-READ | injective reduction modulo $n'$ on an interval of length $<G'\le n'$ bounds $\abs{\mathcal A_\gamma}\le2\abs{\mathsf T}$ |
| `Formalism.MainNotions.TestSideCounting.fixed_symbol_normal_degree_zero` | STATEMENT-READ | determinants in $X_{\bar y,c}$ for even $y$ and $c<\varrho$ contain no normal variables |
| `Formalism.L2.G.Model.Lin` | STATEMENT-READ | block-diagonal linear substitution on the variables of each $s\in\Z/n'$ |
| `Formalism.MainNotions.TestSideCounting.Lin_OpCl` | STATEMENT-READ | conjugating $\mathsf E^{(s)}_{a,b}$ by an invertible block-diagonal substitution preserves the operator closure at each $s$ |
| `Formalism.L2.G.Model.test_side_explicit_identification` | PROOF-READ | specialises `res:P7.S7.R40.L18` + `L24` to give the explicit Fock-form formula for $\Psi_\lambda^{-1}$ |
| `Formalism.MainNotions.TestSideCounting.HL_refl` | STATEMENT-READ | dual characterisation of $\mathrm{HL}(L)$ via pairing against $\mathrm{HL}(L)^\vee$ |
| `Formalism.MainNotions.TestSideCounting.rho_peel` | PROOF-READ | contraction against an adapted basis of $R_e(\lambda_{\rm sp})$ from `res:P7.S7.R40.L5` preserves all lattice bounds up to the oscillation $\omega_1$ |
| `Formalism.MainNotions.TestSideCounting.nd_OpCl` | STATEMENT-READ | each $\mathsf E^{(s)}_{c_0,c_1}$ increases normal degree in $s$ by at most $1$ |
| `Formalism.MainNotions.TestSideCounting.lemma4_element_normal_degree` | PROOF-READ | monomials of a dual-side element $\sigma_j$ have homogeneous normal degree $o_j$ |
| `Formalism.MainNotions.TestSideCounting.multDiv_kapFl` | STATEMENT-READ | $p$-adic valuation of a multinomial coefficient $\mathsf d(s)!/\prod_c\mu_{s,c}!$ is at most $\mathsf k\floor{\log_p\mathsf d(s)}$ |
| `Formalism.MainNotions.TestSideCounting.int_pair` | PROOF-READ | Fock pairing on $O[\mathbf X]\cap\mathrm{Pol}_{\mathsf d}$ multiplied by $p^{\kappa_{\rm fl}}/\prod_s\mathsf d(s)!$ lies in $O$ |
| `Formalism.MainNotions.TestSideCounting.FD_HL` | PROOF-READ | transport of $\mathrm{HL}(W^{\mathsf k})$ under $\Upsilon_{c_{\rm fl}}$ via $\Theta_1$ and `int_pair` |
| `Formalism.MainNotions.TestSideCounting.FD_edge` | STATEMENT-READ | transport of $R_{e^\sharp}$ to $R'_e$ under $\Upsilon_{c_{\rm fl}}$ via `int_pair` |
| `Formalism.MainNotions.TestSideCounting.pair_formula` | PROOF-READ | compatibility of the edge pairing $\langle\cdot,\cdot\rangle_{\lambda_1}$ under $\Theta_{\mathsf h}$ and $\Upsilon_{c_{\rm fl}}$ with the Fock pairing |

## PASS 2 REFEREE

Referee report: `E:/Riemann Hypothesis/paper/tex/reviews/closure/P7_S7_f.referee2.md`.
- **Lean declarations checked (`rhq.py sig`/`src`/`file`)**: `SelectionLemmas.AdmB`, `SelectionLemmas.SecondPartClosed`, `SelectionLemmas.Conclusion2`, `SelectionLemmas.Pf.Dat.Hyp`, `Pf14.symbol_space_at` (lines 289–438), `Pf14.letters_card_le`, `Pf14.spdeg`, `Pf14.eSP_off`, `Pf14.SyS_compZ`, `Pf14.exists_pol_family_of_mem_gen_of_vsDeg_le`, `symbolGeneratorData.*`, `TestSideCounting.TenOp`, `OpFAt`, `TSProp`, `TSOpAt`, `OntoAt`, `CloudBAt`, `rho_peel` (`VFlatSupported.lean:69-233`), `HL_refl`, `test_side_explicit_identification`, `PairMembershipBlocks.restMEM_of_last`, `Proposition5Numerics.proposition5_holds`, `TestSideCounting.cleaning_of_admitted`, `plane_gram_of_admitted`, `SourceCleaning.aux₃`, `SourceCleaning.Conclusion6`, `PlaneGramData.aux₃`, `ProjectionDerivativeEstimate`, `PlaneGram.stmt`, `TestSideCounting.restXi_of_NS`, `TestSideWords.restNS_of`, `MemStep`, `Proposition5At`, `NSConcl`, `TestSideCounting.restFlat_of`, `one_sided_lemma4_realisable`, `OneSidedLemma4`, `ValLe`, `FD_HL`, `FD_edge`, `int_pair`, `pair_formula`, `G.second_theorem_closed_everywhere`, `G.tool_statements_hold`, plus all 15 Pass 2 `\LeanRef` pointers.
- **Repairs applied in `P7_S7_f.tex`**:
  1. `res:P7.S7.R33.L14` proof: corrected "at most twice" to "at most once ($\abs{\mathcal A_\gamma}\le\abs{\mathsf T}\le2\abs{\mathsf T}$)" matching `Pf14.letters_card_le`.
  2. `res:P7.S7.R33.L25` & `L15` proof: fixed witness multidegree $\mathsf d'+\mathsf d_0$ in `L25(ii)` and added the $w$-denominator clearing argument for multiplication closure of generators in `L15`.
  3. `res:P7.S7.R33.L29` Step 1: wrote out the 2-sentence duality derivation of $\rho_{\rm top}(\beta)(\mathrm{HL}_{\lambda_{\rm top}}(\operatorname{tgt}e))\subseteq p^{A_\varrho(\lambda_{\rm rest}^{\rm top})}w^{-\omega_0}\mathrm{HL}_{\lambda_1}(\operatorname{tgt}e)$ preceding `HL_refl`.
  4. `res:P7.S7.R33.L30` & `L31`: fixed `L30(i)` to state $\forall C_H\ge 26$ (matching `TestSideCounting.plane_gram_of_admitted`) instead of $\exists C_{H,0}>0$, closing the $C_{H,0}$ vs $26$ gap in `L31` Step 1; made $O$-integrality $\sigma\in\mathrm{Pol}_{\mathsf d}\cap O[\mathbf X]$ explicit in `L30` and `L31`.
- **Build**: `build_section.py ... --name P7_S7_f_g`: OK, 45 pp., 0 undefined control sequences, 0 multiply defined labels, 103 undefined references (all in `label_index.tsv`; `missing_crefs = []`), 0 overfull boxes > 10pt (max 6pt).



## AUDIT REPAIR

Job R1_P7_S7_b+2. Audit report: `E:/Riemann Hypothesis/paper/tex/reviews/audit_C2P7_c.md` (unit `res:P7.S7.R33.L32`). The corrected statement ($C_F=\max(C_\Xi,1+2C'_{\rm La}+2C_D+C_{\rm sz},C_{DF},1)$) was confirmed against Lean and left unchanged.

### `res:P7.S7.R33.L32`
- **Lean declarations read**:
  - `PROOF-READ`: `Formalism.MainNotions.TestSideCounting.restFlat_of` (lines 47-126: threshold `max (max C₂ C₃) (max C₄ CDf)`, realisability step through `one_sided_lemma4_realisable` with `hII1` from `hypII_at`), `Formalism.MainNotions.TestSideCounting.realStep`, `Formalism.MainNotions.Pf14.hypII_at` (threshold part: `C₁ = 1 + 2|CLa'| + 2|CD| + |Csz|`).
  - `STATEMENT-READ`: `Formalism.MainNotions.TestSideCounting.one_sided_lemma4_realisable` (as applied in `restFlat_of`).
- **What was added**: Step 2 of the proof now applies `L31` with the remark $C\ge C_F\ge C_\Xi$, notes that the $\sigma_j$ are of the form covered by the realisability clause of `L30`(i), and cites the corrected threshold $C\ge C_F\ge1+2C'_{\rm La}+2C_D+C_{\rm sz}$ of that clause (replacing the obsolete $C\ge\max(C_{\rm sz},C'_{\rm La},C_D+1)$). Deleted the Ledger remark `rem:P7.S7.R33.L32.ledger`.
- **What remains**: nothing for `res:P7.S7.R33.L32` (it assumes `L30` and `L31`, whose own status is recorded in `rem:P7.S7.R33.ledger`, untouched).
- **Build**: `build_section.py ... --name P7_S7_f_rep`: OK, 45 pp., 0 undefined control sequences, 0 multiply defined labels; 38 distinct undefined references, all labels of other files (in `label_index.tsv`).

## AUDIT REPAIR

Job R3_P7_S7_f. Audit report: `E:/Riemann Hypothesis/paper/tex/reviews/audit_W2D7_a.md` (unit `res:P7.S7.R33.L25`, WRONG; Ledger after L25 also concerned the proof of `res:P7.S7.R33.L15`). The corrected statement (key-product monoid `SyS`, new clause (ii)(c) `SyS_mul`) was checked against Lean and left unchanged; the auditor's reading is confirmed.

### `res:P7.S7.R33.L25` (clause (ii)(c)) and the dependent proof of `res:P7.S7.R33.L15`
- **Lean declarations read**:
  - `PROOF-READ`: `Formalism.MainNotions.G.symbolGeneratorData.SyS_mul` (FixedSymbolFactorIntegral.lean 49-55: `mul_mem_mul`, `closure_mul_closure`, then `Sy_mul` on generators), `Formalism.MainNotions.G.symbolGeneratorData.Sy_mul` (26-33: homogeneity by `IsWeightedHomogeneous.mul`; integrality by `bc_gr_mul` with `bc_agen_mul`), `Formalism.MainNotions.G.WittFrameLocaliserOrders.bc_agen_mul` (4265-4268), `Formalism.MainNotions.G.WittFrameLocaliserOrders.bc_gr_mul` (4080-4087), `Formalism.MainNotions.G.WittFrameLocaliserOrders.isKeyProduct_mul` (4140-4148: list concatenation), `Formalism.MainNotions.G.WittFrameLocaliserOrders.bc_IT_mul` (4168-4179: `vars_mul`), `Formalism.MainNotions.G.symbolGeneratorData.SyS_prod`, `Formalism.MainNotions.Pf14.SyS_compZ` (LeviInductionForms.lean 43-58: closure induction, component of `Z*H0` equals `FinalForm*H0` with `FinalForm ∈ SyS`), `Formalism.MainNotions.Pf14.exists_pol_family_of_mem_gen_of_vsDeg_le` (ExistsPolFamilyOfMemGenOfVsDegLe.lean 140-252: `hMon` for `X^l DkQ`, `seg_SyS` + `SyS_prod` for the segment product, `SyS_mul`, `SyS_compZ`, then `core`), `Formalism.MainNotions.G.symbolGeneratorData.core` (FixedSymbolFactorIntegral.lean 148-207; consumer of `SyS` membership, no multidegree hypothesis on `Z`).
  - `STATEMENT-READ`: `Formalism.MainNotions.G.symbolGeneratorData.Sy`, `SyS` (GeneratorImageIsSymbol.lean 93-97), `Formalism.MainNotions.G.WittFrameLocaliserOrders.bc_agen`, `bc_KP`, `bc_IT`, `Formalism.MainNotions.SourceCleaning.IsKey`, `InTV`, `OnTops`, `normDeg`, `Formalism.MainNotions.Pf14.seg_SyS`, `Formalism.MainNotions.Pf14.eSP` (explicit sum of the determinant multidegrees `eDel`, `eD` with the exponents of the localiser), `Formalism.MainNotions.Pf14.eSP_off`, `Formalism.MainNotions.Pf14.spdeg`, `Formalism.MainNotions.G.symbolGeneratorData.RestMon`.
- **What was added**:
  1. L25: the "not reconstructed" line now covers (i), (ii)(a), (ii)(b), (iii) only (these remain under `rem:P7.S7.R33.ledger` (B), unchanged), followed by a proof of (ii)(c): elements of the monoid are finite sums of generators; the product of two generators of normal degrees v1, v2 is homogeneous of degree v1+v2 (normal degree additive on monomials) and w^(v1+v2) H1 H2 is a finite sum of products of key products, each a key product of order v1+v2 (concatenate the keys; h h' is O-integral in non-normal variables over T). Pointers: `Sy_mul`, `isKeyProduct_mul`, `bc_IT_mul`, `SyS_mul`.
  2. L15: the witness argument (F_1, F_2, realisation of generators) was removed. The proof now takes Z = X^l D^sharp prod phi_gamma(P_gamma) = P D^sharp in Sy from L25 (ii)(a), (ii)(b) and (ii)(c) (applied J times); writes Z as a finite sum of generators, each homogeneous by the definition of Sy, and groups them into Z_v in Sy, homogeneous of normal degree v, equal to the normal-degree-v component of Z; proves the multidegree hypothesis of L25 (iii) directly (each determinant delta_gamma, Delta_s is multihomogeneous, one entry per row; E = deg D^flat + deg D^sharp as in `eSP`; Z = P D^sharp in Pol_{d_E + deg D^sharp} = Pol_{d - deg D^flat}); and shows T~_v = Z_v D^flat because D^flat has normal degree 0 (L25 (iii)). Then L25 (iii) gives realisability. The grouping step is pointed to `SyS_compZ`.
  3. Deleted the auditor's Ledger remark after L25 (the unlabelled one). `rem:P7.S7.R33.ledger` untouched.
- **What remains**: nothing from the audit Ledger. The proofs of L25 (i), (ii)(a), (ii)(b), (iii) remain open as before, recorded in `rem:P7.S7.R33.ledger` (B).
- **Build**: `build_section.py ... --name P7_S7_f_rep`: OK, 46 pp., 0 undefined control sequences, 0 multiply defined labels, 103 undefined references (none to labels of this file), 0 overfull boxes > 10pt (max 6pt).


## CLOSURE (PASS 3)

Third closing editor pass on `P7_S7_f.tex` (job P7_S7_f, 5 December 2026). Build after Pass 3 (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S7_f.tex" --name P7_S7_f_close3`): **OK**, 70 pages (46 before Pass 3, +24 pages), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 6pt), 0 `Missing character` warnings in `main.log`, 0 non-ASCII characters in `P7_S7_f.tex`, 0 `\texttt` inside theorem-like statements, 117 undefined references (all to labels of other files verified present in `label_index.tsv`; `missing = []`), 48 local labels with 0 duplicates and 0 clashes with `label_index.tsv`. All 419 unique Lean names in `\Lean{...}` and `\LeanRef{...}` exist in the declaration index (`Missing from Lean DB: []`).

Outcome in one sentence: two of the five Pass-2 Ledger items—`res:P7.S7.R33.L26` (`TestSideWords.tensor_operators_holds`, 306 declarations) and `res:P7.S7.R33.L25` (`spdeg`, `eSP_off`, `WittFrameLocaliserOrders`, `symbolGeneratorData`, ~633 declarations)—are now completely proved on the page (unconditionally for `L26` and `L20`; modulo the five tool clauses `(Adm6)`–`(Adm9)`, `(Adm11)` of `res:P7.S7.R40.D1` for `L25` and `L15`); the source-cleaning realisability half of `res:P7.S7.R33.L30` (i) (`cleaning_of_admitted` / `one_sided_lemma4_of_admitted_lemmas`) is proved on the page modulo the same tool clauses plus field multidegree divisibility (`L41`); `res:P7.S7.R33.L23` (ii)(a), the Grassmannian bound of `L23` (i), and the coarse residue-rank reduction of `L23` (ii)(b) are proved on the page (`L33`–`L34`); the missing proof of `res:P7.S7.R33.L20` (accidentally left as a "not reconstructed" stub in Pass 2) is restored; and stale wording in `L7`, `rem:P7.S7.R33.formal`, and `rem:P7.S7.R33.ledger` (plus 3 pre-existing en-dashes) is cleaned up. No printed statement of any existing result (`L1`–`L32`, `Theorem P7.S7.R33`) was altered.

### Per-item resolution of `rem:P7.S7.R33.ledger` (Pass 2 items (A)–(E))

1. **Old item (A) — `res:P7.S7.R33.L23`** (kind (4) real argument + (5) narrowed open):
   - **PROOF-READ**: `Formalism.MainNotions.G.gauss_binomial_ge`, `Formalism.MainNotions.G.rational_planes_count`, `Formalism.MainNotions.SelectionLemmas.Pf.restDeg`, `gen_bound`, `seg_bound`, `label_bound`, `discriminant_nonzero_mod_uniformiser`, `restPad`, `restLam_of`, `restLam_of_rests`, `restLamA_of`, `restLamInj`, `restLamTau`, `restRank_of`, `restCount_of`, `restSeg_of`, `restMon`, `restMon_of`, `tau_degree_on_path_bound`, `residue_class_count`, `Formalism.InvariantFactorPaths.BranchingDimensions.residueClassLowerBound`, `Formalism.MainNotions.SelectionLemmas.Pf.sum_PzQc`.
   - **STATEMENT-READ**: `Formalism.MainNotions.SelectionLemmas.Pf.RestDeg`, `Dat`, `Dat.Hyp`, `Dat.Dl`, `Dat.LamBar`, `Dat.Mj`, `Dat.Rj`, `Dat.Qc`, `Dat.phc`, `Dat.IsCLabel`, `Dat.resSet`, `Dat.Bw`, `Dat.thc`, `Dat.oc`, `Dat.Pz`, `Dat.LA`, `Dat.nz`, `Dat.EE`, `Dat.bfam`, `Dat.setTau`, `Dat.AdmLL`, `Dat.segBound`, `Dat.SegOK`, `BetaRatioBound`, `beta_ratio_bound`, `restLamDeg`.
   - **Action**: Added `res:P7.S7.R33.L33` (proving `L23` (ii)(a) and the Grassmannian bound $q^{\varrho(\mathsf k-\varrho)}\le\mathrm{gr}_\varrho$ of `L23` (i) unconditionally) and `res:P7.S7.R33.L34` (proving $\bar{\mathfrak D}_{\rm co}\ne 0$, padding/middle-letter admissibility, coarse residue-rank bound from saturation, and residue-class monomial count, reducing `L23` (ii)(b) to five internal segment sub-cones). Updated `L23` with proof of these parts and narrowed `rem:P7.S7.R33.ledger` (A) to the 5 remaining internal segment sub-cones (`good_path_weight` 294, `generator_modulo_uniformiser_of_adm` 103, `restInd` 69, `restSum` 52, `restMem_of` 46; ~564 decls) and the 9 non-`R40.L15`/non-`rational_planes_count` clauses of `AdmB`.

2. **Old item (B) — `res:P7.S7.R33.L25`** (kind (4) real argument — CLOSED modulo tool clauses of (C)):
   - **PROOF-READ**: `Formalism.MainNotions.Pf14.spdeg`, `eSP_off`, `eSP_le`, `tops_near`, `eDel_apply`, `eD_apply`, `multidegree_bound_le_a`, `num_E`, `Formalism.MainNotions.G.WittFrameLocaliserOrders.localiser_vanishing_off_plane`, `localiser_vanishing_of_distinct_planes`, `localiser_nonzero_off_plane`, `complement_minor_order_pos`, `localiser_expansion_lemma`, `firstKeyMinor`, `pairingKey`, `keys_vanish_modulo_uniformiser`, `keys_of_explicit_minors`, `first_key_plane_order`, `clean_symbol_order`, `bc_claim'`, `bc_claim`, `symbol_order_ge_level`, `raw_term_order_ge_off_plane`, `order_claim_of_residue_form`, `subst_true_coordinates`, `bs_restRawTops`, `Formalism.CountingSumsFrames.Top.localizerVanishes`, `graphMinor`, `locTelescope`, `locExpand`, `keyVanish`, `borderedDetLinear`, `detMulEqSumAdjugate`, `cleanInduction`, `cleanArith`, `Formalism.MainNotions.G.symbolGeneratorData.core`, `restMon`, `mn_main`, `mn_cover`, `mn_label_le`, `leading_depth_one_mem_closure`, `generator_pair_conditions_of_admitted`, `generator_path_homogeneous_holds`, `key_polynomial_leading_part`, `segment_substitution_weighted_homog`, `segment_count_add_rank_le`.
   - **STATEMENT-READ**: `Formalism.MainNotions.SourceCleaning.OHyp`, `CommonHypotheses`, `TwistBound`, `IsKey`, `Term`, `Term.Valid`, `Term.InTops`, `Term.sym`, `Term.raw`, `Conclusion1`, `Conclusion2`, `PointsLemma`, `Conclusion4`, `Realisable`, `Formalism.MainNotions.G.symbolGeneratorData.Ctx`, `GeneratorSpanInclusion`, `GeneratorImageIsSymbol`, `Formalism.MainNotions.CovariantDegrees.ConclusionB3`.
   - **Action**: Added `res:P7.S7.R33.L35` (off-plane vanishing and on-plane expansion of `Rloc`), `res:P7.S7.R33.L36` (order-1 keys for even and odd normal variables), `res:P7.S7.R33.L37` (iterative symbol cleaning and realisability of key-product symbols), and `res:P7.S7.R33.L38` (segment generators and path-polynomial symbols from `(Adm6)`–`(Adm9)`, `(Adm11)` of `res:P7.S7.R40.D1`). Added complete proof of `res:P7.S7.R33.L25` (clauses `(i)`, `(ii)(a)`, `(ii)(c)`, `(iii)` unconditional; `(ii)(b)` via `L38` from the five tool clauses). Removed item (B) from `rem:P7.S7.R33.ledger`.

3. **Old item (C) — `res:P7.S7.R33.L26`** (kind (4) real argument — COMPLETELY CLOSED unconditionally):
   - **PROOF-READ**: `Formalism.MainNotions.TestSideWords.tensor_operators_holds`, `tenOp_of_OB`, `tensor_operators_of_one_position`, `onePos_of_OB`, `operator_weight_bound_holds`, `bideterminant_span_holds`, `dual_weyl_weights_bounded`, `letter_operators_holds`, `operator_words_bound`, `PI.OpWords.opBound_of_vanish`, `opWords_of`, `vanishingOnQuadric`, `expFormula`, `pairingDivisibility`, `pairingWeightCancel`, `pairingPowMemSymbolRange`, `divide_all`, `symbolMapInjective`, `symbolMapMulLeft`, `symbolMapMulRight`, `symbolMapOne`, `Formalism.MainNotions.TestSideCounting.onePos_of_opBound`, `onePos_of`, `Ed_comm_eq`, `RE_eq_rowDiv`, `restAdj`, `restStab`, `restRep`, `restRep2`, `theta_inj_Hd`, `row_letter_rule`, `PI.RL.W.keyCov`, `rowWtSpan_of`, `PI.TOW.stepSpan`, `PI.TOW.stepPure_of`, `adjointTensorOfSingle_valid`.
   - **STATEMENT-READ**: `Formalism.MainNotions.TestSideCounting.OpBound`, `OnePos`, `Formalism.L2.G.Model.theta`, `Nv`, `Formalism.L2.G.Model.TS.Top.fockRRowDivAdj`, `fockRBlock`, `Formalism.GradedWeylDivisibility.rowDivStable`, `PI.TOW.DegW.stepDeg`, `PI.TOW.LiftW.stepLift`.
   - **Action**: Added `res:P7.S7.R33.L39` (operator-word bound via bihomogeneous symbols) and `res:P7.S7.R33.L40` (row-operator intertwining and one-position adjointness), added complete unconditional proof of `res:P7.S7.R33.L26`, and restored the missing complete unconditional proof of `res:P7.S7.R33.L20` (with $C_K=4$, $C_\Lambda=2$). Removed item (C) from `rem:P7.S7.R33.ledger`.

4. **Old item (D) — `res:P7.S7.R33.L30`** (kind (4) real argument on source-cleaning half + (5) narrowed open):
   - **PROOF-READ**: `Formalism.MainNotions.TestSideCounting.cleaning_of_admitted`, `one_sided_lemma4_of_admitted_theorem_II`, `one_sided_lemma4_of_admitted_lemmas`, `one_sided_lemma4_of_interfaces`, `one_sided_lemma4_realisable`, `restGeomU`, `restDivMU`, `Formalism.MainNotions.Pf14.hypII_at`, `Formalism.MainNotions.G.symbolGeneratorData.classMap_estimate_of_admissible`, `lemma4_of_remaining_statements`, `restModel`, `restPh`, `ph_Dseg`, `ph_Wseg`, `restDivM`, `dv_segment`, `Formalism.MainNotions.G.WittFrameLocaliserOrders.divisibility_of_field_lemma`, `divisibility_of_homogeneous_field_lemma`, `gauss_quotient_integral`, `segment_divisions_le_bound`, `numeric_symbol_bound_real`, `Formalism.CountingSumsFrames.Top.powerSplit`.
   - **STATEMENT-READ**: `Formalism.MainNotions.SourceCleaning.HypII`, `sl`, `LargePrimeLengthVanishing`, `aux₃`, `Conclusion6`, `Formalism.MainNotions.TestSideCounting.OneSidedLemma4`, `OneSidedLemma4Element`.
   - **Action**: Added `res:P7.S7.R33.L41` proving the source-cleaning realisability clause of `L30` (i) from `(Adm6)`–`(Adm9)`, `(Adm11)` and field multidegree divisibility (`LargePrimeLengthVanishing`). Updated `L30` with proof of the source-cleaning clause of `(i)` and narrowed `rem:P7.S7.R33.ledger` (B) to the 3 remaining sub-cones (`PlaneGram.stmt` 544, `restMEM_of_last` 386, `proposition5_holds` 431; ~1,361 decls).

5. **Old item (E) — non-`R40` clauses of the admissibility package** (kind (5) narrowed open, now item (C)):
   - Checked `P7_S7_g.tex` (`res:P7.S7.R13.L30` and `res:P7.S7.R13.Ledger`): `tool_statements_hold` is stated there but its internal sub-cones remain open in `res:P7.S7.R13.Ledger`, so we honestly keep `tool_statements_hold` (630 decls) and the `Joints` / `TopChoiceBounds` / `derived_statements_with_constants` / `split_theorem_with_constants` orbit translations open in `rem:P7.S7.R33.ledger` (C), cross-referencing `res:P7.S7.R13.L30` and `res:P7.S7.R13.Ledger`.

### DELEGATED TO THE FORMALIZATION (Pass 3 `\LeanRef` pointers)

Every one of the 77 new `\LeanRef{...}` pointers introduced in Pass 3 was read (PROOF-READ or STATEMENT-READ as marked below) and hides no unprinted real argument—in almost all cases the mathematical argument is written out in full on the page and the pointer records the exact formal counterpart:

| declaration | read | role / why routine |
|---|---|---|
| `Formalism.MainNotions.G.gauss_binomial_ge` | PROOF-READ | records formal counterpart of the printed Gaussian Pascal induction in `L33` (i) |
| `Formalism.MainNotions.SelectionLemmas.Pf.discriminant_nonzero_mod_uniformiser` | PROOF-READ | records formal counterpart of the printed diagonal-monomial non-vanishing proof in `L34` (a) |
| `Formalism.MainNotions.SelectionLemmas.Pf.restPad` | PROOF-READ | records formal counterpart of the printed integer-division padding bound in `L34` (b) |
| `Formalism.MainNotions.SelectionLemmas.Pf.restLamA_of` | PROOF-READ | records formal counterpart of the printed DVR saturation-to-residue-independence proof in `L34` (c) |
| `Formalism.MainNotions.SelectionLemmas.Pf.restLamDeg` | STATEMENT-READ (146 l., dom=5) | multidegree bookkeeping from the congruences in $\mathsf{LA}$, $\mathsf{EE}(\lambda)$ and $P_\gamma = P_{\gamma-1}Q_{\gamma-1}$ |
| `Formalism.MainNotions.SelectionLemmas.Pf.restLamInj` | PROOF-READ | records formal counterpart of the printed base-$P_\gamma$/base-$Q_\gamma$ digit-separation proof in `L34` (c) |
| `Formalism.MainNotions.SelectionLemmas.Pf.restLam_of_rests` | PROOF-READ | records formal counterpart of the printed $\F_O$-linear independence assembly in `L34` (c) |
| `Formalism.MainNotions.SelectionLemmas.Pf.restSeg_of` | PROOF-READ | records formal counterpart of the printed segment rank inequality in `L34` (d) |
| `Formalism.MainNotions.SelectionLemmas.Pf.tau_degree_on_path_bound` | PROOF-READ | telescoping bound along a Pieri path giving top-frame contribution $\le 2\beta_\gamma$ |
| `Formalism.MainNotions.SelectionLemmas.Pf.beta_ratio_bound` | STATEMENT-READ (137 l., dom=6) | routine numerical verification of $4 Y \beta_\gamma \le Q_\gamma$ from `Dat.Hyp` and $C_{\rm La},C_k\ge 1088$ |
| `Formalism.InvariantFactorPaths.BranchingDimensions.residueClassLowerBound` | PROOF-READ | elementary induction on $\varrho\ge 2$ counting restricted tuples in a fixed residue class mod $Q_\gamma$ |
| `Formalism.MainNotions.SelectionLemmas.Pf.restMon_of` | PROOF-READ | records formal counterpart of the printed product-over-$i<\varrho$ monomial count in `L34` (d) |
| `Formalism.MainNotions.SelectionLemmas.Pf.restCount_of` | PROOF-READ | records formal counterpart of the printed global sum lower bound in `L34` (d) |
| `Formalism.MainNotions.SelectionLemmas.Pf.restRank_of` | PROOF-READ | records formal counterpart of the printed injective multiplication by $\bar{\mathfrak D}_{\rm co}$ in `L34` (d) |
| `Formalism.MainNotions.G.WittFrameLocaliserOrders.localiser_nonzero_off_plane` | PROOF-READ | records formal counterpart of the printed non-zero off-block entry $H_{i_1,c_1}\ne 0$ in `L35` (ii) |
| `Formalism.CountingSumsFrames.Top.graphMinor` | PROOF-READ | records formal counterpart of the printed Cramer/adjugate non-zero minor argument in `L35` (ii) |
| `Formalism.CountingSumsFrames.Top.locTelescope` | PROOF-READ | records formal counterpart of the printed telescoping exponent identity in `L35` (ii) |
| `Formalism.CountingSumsFrames.Top.localizerVanishes` | PROOF-READ | records formal counterpart of the printed mod-$w$ vanishing of $R_{\mathrm{loc}}(g)^{g'}$ in `L35` (ii) |
| `Formalism.MainNotions.G.WittFrameLocaliserOrders.complement_minor_order_pos` | PROOF-READ | records formal counterpart of the printed expansion of $M_{\gamma,I}(g)^g\in\mathcal F_1$ in `L35` (iii) |
| `Formalism.CountingSumsFrames.Top.locExpand` | STATEMENT-READ (32 l., dom=2) | records formal counterpart of the printed product expansion of $R_{\mathrm{loc}}(g)^g - \prod\delta_\gamma^{\mathsf w_\gamma}$ in `L35` (iii) |
| `Formalism.MainNotions.G.WittFrameLocaliserOrders.firstKeyMinor` | PROOF-READ | explicit $(\varrho+1)\times(\varrho+1)$ bordered determinant definition printed in `L36` Case 1 |
| `Formalism.CountingSumsFrames.Top.keyVanish` | PROOF-READ | records formal counterpart of the printed linear-dependence / $HH^{-1}=I$ mod-$w$ vanishing in `L36` |
| `Formalism.CountingSumsFrames.Top.borderedDetLinear` | PROOF-READ | records formal counterpart of the printed cofactor expansion along the last column in `L36` Case 1 |
| `Formalism.MainNotions.G.WittFrameLocaliserOrders.pairingKey` | PROOF-READ | explicit pairing polynomial definition $\kappa_l$ printed in `L36` Case 2 |
| `Formalism.CountingSumsFrames.Top.detMulEqSumAdjugate` | PROOF-READ | records formal counterpart of the printed adjugate identity $(\det T_s)X_{s,b} = \sum_l (\operatorname{adj} T_s)_{b,l}(T_s X_s)_l$ in `L36` Case 2 |
| `Formalism.MainNotions.G.WittFrameLocaliserOrders.subst_true_coordinates` | PROOF-READ | direct linear-change inverse $(h^\circ)^g = h$ on non-normal variables |
| `Formalism.MainNotions.G.WittFrameLocaliserOrders.symbol_order_ge_level` | PROOF-READ | direct $w$-order count $\operatorname{sym}(\tau;\mu,\lambda)\in w^{\ell(\tau)}O[\mathbf X]$ |
| `Formalism.MainNotions.G.WittFrameLocaliserOrders.raw_term_order_ge_off_plane` | PROOF-READ | direct off-plane $w$-order count $\operatorname{raw}(\tau;\mu,\lambda)^{g'}\in w^{\ell(\tau)+c'}O[\mathbf X]$ |
| `Formalism.CountingSumsFrames.Top.cleanArith` | PROOF-READ | elementary arithmetic $x = o_i + e' \le (2Q+1)e'$ for $o_i\le 2Q$, $e'\ge 1$ |
| `Formalism.MainNotions.G.WittFrameLocaliserOrders.bc_claim'` | PROOF-READ | records formal counterpart of the printed one-step error expansion in `L37` Step 3 |
| `Formalism.CountingSumsFrames.Top.cleanInduction` | PROOF-READ | records formal counterpart of the printed strong induction on $o+c'-\ell(\tau)$ in `L37` Step 4 |
| `Formalism.MainNotions.G.WittFrameLocaliserOrders.clean_symbol_order` | PROOF-READ | records formal counterpart of the printed summing over initial terms in `L37` Step 4 |
| `Formalism.MainNotions.G.symbolGeneratorData.generator_pair_conditions_of_admitted` | PROOF-READ | records formal counterpart of the printed Pieri-path splitting verification in `L38` Step 1 |
| `Formalism.MainNotions.G.symbolGeneratorData.segment_substitution_weighted_homog` | PROOF-READ | records formal counterpart of the printed normal-degree = $\mathrm{symWt}_\omega$ check in `L38` Step 2 |
| `Formalism.MainNotions.G.symbolGeneratorData.key_polynomial_leading_part` | PROOF-READ | records formal counterpart of the printed `(Adm11)` key-product construction in `L38` Step 2 |
| `Formalism.MainNotions.G.symbolGeneratorData.generator_path_homogeneous_holds` | PROOF-READ | records formal counterpart of the printed $\phi_\gamma(P_\gamma)\in\mathfrak{Sy}$ conclusion in `L38` Step 2 |
| `Formalism.MainNotions.Pf14.eSP_le` | PROOF-READ | records formal counterpart of the printed window-count bound on $\deg_t(\Delta_s)$ in `L25` (i) |
| `Formalism.MainNotions.G.symbolGeneratorData.mn_main` | PROOF-READ | records formal counterpart of the printed normal-variable factoring of $w^v X^l \mathfrak D^\sharp$ in `L25` (ii)(a) |
| `Formalism.MainNotions.G.symbolGeneratorData.restMon` | PROOF-READ | records formal counterpart of `L25` (ii)(a) assembly |
| `PI.OpWords.symbolMapInjective` | STATEMENT-READ (14 l., dom=4) | reading off the coefficient of $\boldsymbol\xi^\gamma$ in $\kappa(A)$ |
| `PI.OpWords.symbolMapMulLeft` | STATEMENT-READ (9 l., dom=2) | direct monomial verification of $\kappa(\mathsf E_{a,b}A) = x_a\partial_{x_b}\kappa(A)$ |
| `PI.OpWords.symbolMapMulRight` | STATEMENT-READ (24 l., dom=8) | direct monomial index-shift verification of $\kappa(A\mathsf E_{a,b}) = \xi_b\partial_{\xi_a}\kappa(A)$ |
| `PI.OpWords.symbolMapOne` | STATEMENT-READ (24 l., dom=3) | multinomial theorem $\kappa(\mathrm{Id}) = (d!)^{-1}t^d$ |
| `PI.OpWords.vanishingOnQuadric` | PROOF-READ | records formal counterpart of the printed induction on $\abs T$ in `L39` Step 2 |
| `PI.OpWords.expFormula` | PROOF-READ | finite Taylor expansion for nilpotent derivation $R_{i_0,b}$ on polynomials |
| `PI.OpWords.pairingDivisibility` | PROOF-READ | records formal counterpart of the printed $(\chi,\psi)$ divisibility argument in `L39` Step 3 (a) |
| `PI.OpWords.pairingWeightCancel` | PROOF-READ | records formal counterpart of the printed graded-domain weight cancellation in `L39` Step 3 (b) |
| `PI.OpWords.divide_all` | PROOF-READ | records formal counterpart of the printed iterative division by $t$ in `L39` Step 4 |
| `PI.OpWords.pairingPowMemSymbolRange` | PROOF-READ | records formal counterpart of the printed induction on $c'$ for $t^{d-c'}\mathrm{Bihom}_{c'}\subseteq\kappa(\mathcal W_{c'})$ in `L39` Step 4 |
| `Formalism.MainNotions.TestSideCounting.restRep` | PROOF-READ | records formal counterpart of Fock non-degeneracy on $H_d$ via `res:P7.S7.R40.L20` (b),(f) |
| `Formalism.MainNotions.TestSideCounting.restRep2` | PROOF-READ | records formal counterpart of unique existence of bilinear adjoint $A(x,y)$ in `L40` Step 1 |
| `Formalism.MainNotions.TestSideCounting.RE_eq_rowDiv` | PROOF-READ | coefficient of $T^1$ in $\mathbf y \mapsto (I + T E_{a,b})\mathbf y$ equals $\mathsf R_{a,b}$ |
| `Formalism.L2.G.Model.TS.Top.fockRRowDivAdj` | STATEMENT-READ | records formal counterpart of Fock adjointness of $\mathsf R_{a,b}$ from `res:P7.S7.R40.L20` (a) |
| `Formalism.GradedWeylDivisibility.rowDivStable` | STATEMENT-READ | row operations commute with column operations defining $D_{\mathcal K}(\nu)$ |
| `row_letter_rule` | PROOF-READ | records formal counterpart of the printed intertwining $\mathsf R_{a,b}(\theta_\epsilon P)=\theta_\epsilon(\mathsf T^\epsilon_{a,b}P)$ in `L40` Step 2 |
| `PI.RL.W.keyCov` | PROOF-READ | records formal counterpart of the printed row-by-row determinant derivative formula for $\mathsf R_{a,b}(\xi_c)$ in `L40` Step 2 |
| `Formalism.MainNotions.TestSideWords.bideterminant_span_holds` | PROOF-READ | records formal counterpart of semistandard bideterminant spanning (`res:P7.S7.R40.L1` (a)) |
| `rowWtSpan_of` | PROOF-READ | records formal counterpart of the printed row-degree Euler eigenvalue bound $0\le\mu_I(a)\le\nu(0)\le c_0$ in `L40` Step 3 |
| `PI.TOW.DegW.stepDeg` | STATEMENT-READ (7 l., dom=4) | each $\mathsf E^{(s)}_{a,b}$ preserves multidegree $\mathsf d$ |
| `PI.TOW.stepSpan` | PROOF-READ | linearity/bilinearity closure of valid $(\beta,\mathsf s_0)$ pairs |
| `Formalism.L2.G.Model.TS.Top.fockRBlock` | STATEMENT-READ (1 l., dom=1) | Fock pairing on disjoint variable blocks $\mathbf y_s$ factors as a product over $s$ |
| `PI.TOW.LiftW.stepLift` | STATEMENT-READ (4 l., dom=8) | operators $\mathsf E^{(s)}_{a,b}$ on disjoint $X_{s,\cdot}$ blocks commute and act factorwise on pure products |
| `PI.TOW.stepPure_of` | PROOF-READ | records formal counterpart of the printed pure-tensor calculation in `L26` |
| `adjointTensorOfSingle_valid` | PROOF-READ | records formal counterpart of the printed tensor-operator assembly in `L26` |
| `Formalism.MainNotions.G.WittFrameLocaliserOrders.numeric_symbol_bound_real` | PROOF-READ (sig + body) | routine numerical verification of $\mathsf m_\star\le\mathrm{sl}_\gamma(y)\le\rho_\gamma(y)/100$ for large $C_0$ |
| `Formalism.MainNotions.Pf14.hypII_at` | PROOF-READ | records formal counterpart of the printed passing-to-$a_{\rm int}=\ceil{a_\ast}_+$ threshold reduction in `L41` Step 1 |
| `Formalism.MainNotions.TestSideCounting.restGeomU` | PROOF-READ | records formal counterpart of the printed geometric series $B'\le 2.02\rho_\gamma(y)/(p^2-1)\le\rho_\gamma(y)/80$ in `L41` Step 1 |
| `Formalism.MainNotions.G.WittFrameLocaliserOrders.segment_divisions_le_bound` | PROOF-READ | direct inequality $\abs{\mathcal A_\gamma}m_1+m_2\le\mathsf m_\star$ from $\abs{\mathcal A_\gamma}\le N_1$ |
| `Formalism.MainNotions.G.symbolGeneratorData.restModel` | PROOF-READ | multihomogeneous decomposition of $\xi_{i,\gamma}\in\mathfrak X_\gamma$ into products $AG$ |
| `Formalism.MainNotions.G.WittFrameLocaliserOrders.gauss_quotient_integral` | PROOF-READ | Gauss's lemma for dividing an $O$-integral polynomial by a polynomial with a unit coefficient |
| `Formalism.MainNotions.G.WittFrameLocaliserOrders.divisibility_of_field_lemma` | PROOF-READ | records formal counterpart of lifting field divisibility to $O[\mathbf U]$ via Gauss's lemma in `L41` Step 2 |
| `Formalism.MainNotions.G.symbolGeneratorData.dv_segment` | PROOF-READ | records formal counterpart of the printed iterative division by $D_{\rm seg,\gamma}$ in `L41` Step 2 |
| `Formalism.MainNotions.TestSideCounting.restDivMU` | PROOF-READ | records formal counterpart of segment quotient membership in $\mathfrak X_\gamma(0,-\infty,\infty)$ in `L41` Step 2 |
| `Formalism.MainNotions.G.symbolGeneratorData.ph_Dseg` | PROOF-READ | Frobenius mod-$p$ determinant congruence $\phi_\gamma(\det U_{y_l(y),c})=\Delta_s^{p^{\mathsf e_\gamma(y)}}+p h_{\gamma,y}$ |
| `Formalism.MainNotions.G.symbolGeneratorData.ph_Wseg` | PROOF-READ | Frobenius mod-$p$ determinant congruence $\phi_\gamma(\det U_{\mathsf z_{\gamma-1,l},c})=\delta_{\gamma-1}^{\mathsf q_{\gamma-1}}+p h'_\gamma$ |
| `Formalism.CountingSumsFrames.Top.powerSplit` | PROOF-READ | binomial splitting $(D^P+ph)^n\in(D^{n-c_\star})+(p^{c_\star})$ |
| `Formalism.MainNotions.G.symbolGeneratorData.restPh` | PROOF-READ | records formal counterpart of the printed product over $0\le\gamma<\mathsf J$ yielding $\mathfrak D^\sharp\mathfrak D^\flat H_0 + p^{c_\star}Y_0$ in `L41` Step 3 |
| `Formalism.MainNotions.TestSideCounting.one_sided_lemma4_of_interfaces` | PROOF-READ | records formal counterpart of the printed final application of `L37` in `L41` Step 3 |

### Statements added and bugs fixed in Pass 3

- **Added lemmas** (all verified free in `label_index.tsv`, each checked against its first Lean root for exact statement fidelity): `res:P7.S7.R33.L33`, `L34`, `L35`, `L36`, `L37`, `L38`, `L39`, `L40`, `L41`.
- **Restored missing proof**: `res:P7.S7.R33.L20` still carried the Pass-1 "not reconstructed" stub despite Pass 2 claiming it was proved; its complete unconditional proof (from `L28` (ii), `L29`, and the newly proved `L26`) is now in place.
- **Editorial fixes**: updated stale wording in `res:P7.S7.R33.L7` (which still described `L14, L15, L20, L21` as not reconstructed), updated `rem:P7.S7.R33.formal` and `rem:P7.S7.R33.ledger`, and replaced 3 pre-existing Unicode en-dashes with ASCII `--`.


## REFEREE 3

Independent blind-unfolding audit of Pass 3 on `P7_S7_f.tex` (15 numbered mathematical results + 2 remarks audited: `res:P7.S7.R33.L33`--`L41`, `L23`, `L25`, `L26`, `L20`, `L30`, `L7`, `rem:P7.S7.R33.formal`, `rem:P7.S7.R33.ledger`). Blind Lean unfolding was completed and written to `scratch_ref3_P7_S7_f/blind_lean_notes.md` before reading printed statements, `P7_S7_f.closure.md`, or `P7_S7_f.evidence.md`. All 81 unique Pass-3 `\LeanRef` names (including the newly added `Formalism.MainNotions.Pf14.twist_of`) and all `\cref` labels were mechanically verified against the Lean database and `label_index.tsv`.

### Lean declarations inspected by Referee 3

| Lean declaration | Read level | Finding / role |
|---|---|---|
| `Formalism.MainNotions.SelectionLemmas.Pf.restDeg`, `Dat`, `Dat.Hyp`, `Dat.XXs`, `Dat.gen`, `Dat.NN` | STATEMENT-READ (unfolded field-by-field) | `L33` (ii) forward-referenced `L23` (ii) and over-restricted `O` and `C_k`; fixed `L33` (ii) to state `Dat.Hyp` explicitly over any commutative domain `O` and arbitrary `C_k`. |
| `Formalism.MainNotions.SelectionLemmas.Pf.restRank_of`, `restCount_of`, `restSeg_of`, `Dat.restr`, `Dat.Bdeg`, `Dat.beS`, `Dat.IsPATH`, `Dat.IsGood`, `Dat.Tset`, `Dat.Idx`, `Dat.famEl`, `Dat.BOK`, `Dat.segBound`, `Dat.Pz`, `Dat.Rj`, `Dat.Qc`, `Dat.m0`, `Dat.Bw`, `Dat.Mj`, `GeneratorModuloUniformiser`, `RestMem`, `RestInd`, `GoodPathWeight`, `RestSum` | STATEMENT-READ + PROOF-READ (`restCount_of`, `restSeg_of`) | `L34` forward-referenced `L23` (ii), left `b_\gamma` unquantified, and used undefined path/index-set/summation objects in (d); repaired `L34` in full over any DVR `O` with uniformiser `w \mid p`. |
| `Formalism.MainNotions.SelectionLemmas.Pf.tau_degree_on_path_bound`, `beta_ratio_bound`, `restLamA_of`, `restLamGeo`, `restLamTau`, `restLamInj`, `restLam_of`, `restLamDeg`, `restMon_of` | PROOF-READ | `L34` (d) proof delegated `tau_degree_on_path_bound`, `beta_ratio_bound`, and `residueClassLowerBound` solely to `\LeanRef`; wrote out the explicit telescoping, geometric-series ratio, and Bernoulli residue-class arguments on the page. |
| `Formalism.InvariantFactorPaths.BranchingDimensions.residueClassLowerBound` | PROOF-READ | Verified `(Q-B)^{r-2}(Q-2B) \ge Q^{r-1}(1-rB/Q)` and added explicit proof in `L34` (d). |
| `Formalism.MainNotions.SelectionLemmas.AdmB`, `admB2`, `admB3`, `ColumnFamilyLowerSet`, `GenericProjectionCriterion`, `ColumnFamilyClosure`, `NestedTypeBound`, `Formalism.MainNotions.G.plane_count_theorem_with_constants`, `rational_planes_count`, `TopChoiceBounds.symbol_space_orbit_holds` | STATEMENT-READ + PROOF-READ | Verified all 13 `AdmB` clauses (confirming `ColumnFamilyClosure` is `rational_planes_count`, so 4 of 13 clauses are proved and 9 remain open); fixed missing `\mathsf T\subseteq\Z/n'`, explicit `\max(\mathsf d_0(s)-E(s),0)` totality, and unused `\mathrm{gr}_\varrho` in `L23` (ii). |
| `Formalism.MainNotions.G.WittFrameLocaliserOrders.localiser_vanishing_off_plane`, `keys_vanish_modulo_uniformiser`, `keys_of_explicit_minors`, `keys_of_rational_planes`, `plane_pairings_of_first_key`, `explicit_minor_order_positive`, `first_key_plane_order`, `firstKeyMinor`, `Formalism.CountingSumsFrames.borderedMatrix`, `Top.borderedDetLinear` | STATEMENT-READ + PROOF-READ | Fixed implicit quantifiers `\mathsf T, L_1, N_1` and `\varrho=\mathsf k` convention in `L35`; sharpened `L36` conclusion to match `PointsLemma`; fixed wrong `\LeanRef{...firstKeyMinor}` sign attribution in `L36` Case 1 (`firstKeyMinor` is the determinant without `(-1)^\varrho`). |
| `Formalism.MainNotions.G.symbolGeneratorData.core`, `generator_pair_conditions_of_admitted`, `generator_path_homogeneous_holds`, `dv_segment`, `restPh`, `Formalism.MainNotions.Pf14.spdeg`, `eSP_le`, `sources_realisable_holds`, `FramesOK`, `twist_of`, `Formalism.MainNotions.SourceCleaning.TwistBound` | STATEMENT-READ + PROOF-READ | Qualified `L37` realisability sentence by `\varrho<\mathsf k`; added explicit `TwistBound` derivation (`Pf14.twist_of`) in `L25` (ii)(a) and `L41` Step 1; verified `L38` and `L25` (i) arithmetic line-by-line. |
| `Formalism.MainNotions.TestSideWords.operator_weight_bound_holds`, `operator_words_bound`, `PI.OpWords.opBound_of_vanish`, `opWords_of`, `vanishingOnQuadric`, `pairingDivisibility`, `Formalism.MainNotions.TestSideWords.onePos_of_OB`, `TestSideCounting.onePos_of`, `TestSideWords.tensor_operators_holds`, `tenOp_of_OB`, `tensor_operators_of_one_position`, `adjointTensorOfSingle_valid`, `PI.TOW.tenOp_of_steps`, `stepPure_of`, `DegW.stepDeg`, `LiftW.stepLift`, `MonoW.stepMonoFactor`, `stepSpan`, `TestSideCounting.restCloudB_of_op` | STATEMENT-READ + PROOF-READ | Confirmed `L39`, `L40`, `L20` exact and `L26` sound; all steps faithfully proved on the page with no hidden real arguments. |
| `Formalism.MainNotions.TestSideCounting.one_sided_lemma4_of_admitted_lemmas`, `one_sided_lemma4_of_admitted_theorem_II`, `cleaning_of_admitted`, `Formalism.MainNotions.Pf14.hypII_at`, `WittFrameLocaliserOrders.numeric_symbol_bound_real`, `segment_length_bounds_real`, `slope_bounds_on_letters`, `slope_bounds_alt`, `level_degree_ge_ratio`, `rank_le_segment_length`, `Formalism.CountingSumsFrames.Top.paramsII0`, `secondParameterSizeBounds_holds` | STATEMENT-READ + PROOF-READ | Repaired `L41` statement (removed forward-reference gloss to `L30` (i), quantified `q` and `dd_\gamma`, wrote `\floor{\cdot}_+`); repaired `L41` Steps 1--3 (explicit `C_0=465` derivation of `\mathsf m_\star\le\mathrm{sl}_\gamma(y)\le\rho_\gamma(y)/100`, `a_{\rm int}\le\mathsf d(s)\le 2a_{\rm int}`, `TwistBound`, `d_{\rm other}=0` at `y_{\min}` for the old-frame determinant, and replaced ill-typed `\mathfrak X_\gamma(0,-\infty,\infty)` with `\mathfrak X_\gamma(0,\theta',\chi')` for finite real `\theta',\chi'`). |
| `Formalism.MainNotions.PairMembershipBlocks.restMEM_of_last`, `Proposition5Numerics.proposition5_holds`, `PlaneGram.stmt`, `Pf14.edgeStep_of`, `G.second_theorem_closed_everywhere`, plus SQL dominator verification of all 25 declarations in `rem:P7.S7.R33.ledger` | STATEMENT-READ + SQL | Verified `L30`, `L7`, `rem:P7.S7.R33.formal`, and every declaration name and dominator count in `rem:P7.S7.R33.ledger` (`secondPartClosed` 906, 5 open sub-cones 564; `PlaneGram.stmt` 544, `restMEM_of_last` 386, `proposition5_holds` 431 = 1361; `second_theorem_closed_everywhere` 177, `tool_statements_hold` 630). |

### Changes made to `P7_S7_f.tex` by Referee 3

- **Statements corrected (7)**: `res:P7.S7.R33.L33`, `res:P7.S7.R33.L34`, `res:P7.S7.R33.L23`, `res:P7.S7.R33.L35`, `res:P7.S7.R33.L36`, `res:P7.S7.R33.L37`, `res:P7.S7.R33.L41`.
- **Proofs repaired (5)**: `res:P7.S7.R33.L33` (ii), `res:P7.S7.R33.L34` (d), `res:P7.S7.R33.L36` (Case 1), `res:P7.S7.R33.L25` (ii)(a), `res:P7.S7.R33.L41` (Steps 1--3).
- **Compilation**: `build_section.py ... --name P7_S7_f_g` succeeded cleanly (`pages=73`, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines, `0` overfull boxes `> 10pt`, `0` non-ASCII bytes).


---

## CLOSURE (fourth pass, 9 Dec 2026)

Editor: Claude (Fable 5.2), closing editor, fourth pass. All Lean text in this section is pasted by script from the output of `analysis/rhq.py` (`sig` or `src`); nothing is retyped. Evidence grades: PROOF-READ = the proof body was read; STATEMENT-READ = only the statement was read; INFERRED = not checked against Lean in this pass.

Kinds used below: (1) written elsewhere in the paper; (2) classical; (3) routine, one sentence and a pointer; (4) real argument, written out; (5) still open; (6) inherited from another file's open items.

Result of the pass: the Ledger `rem:P7.S7.R33.ledger` had three items (A), (B), (C). Item (C) is discharged (`res:P7.S7.R33.L49`). Item (A) is reduced from five sub-engines (about 564 declarations) to one statement, the bound (AT) `eq:P7.S7.R33.AT` (Lean entry point `Formalism.MainNotions.SelectionLemmas.Pf.T.atypical_path_small_weight`, 190 declarations). Item (B) was not started. New results: `res:P7.S7.R33.L42` to `res:P7.S7.R33.L51`.

### Item (A), part 1: valuation calculus (`admB2`) and invariance (`TypeDecompositionsCommute`) -> `res:P7.S7.R33.L42`

Kind: (4) for (a), (c), (f); (3) for (b), (d), (e). Hypothesis taken from upstream: (Adm4)(i).

Lean read: `Formalism.MainNotions.G.Joints.valuation_transport_of_lemma` and `Formalism.MainNotions.G.Joints.StandardMonomialSpace.valuation_transport_of_lemma` (PROOF-READ), `Formalism.MainNotions.G.Joints.StandardMonomialSpace.transport_statement_holds` (PROOF-READ), `Formalism.MainNotions.G.Joints.StandardMonomialSpace.coord_clauses` (PROOF-READ), `Formalism.MainNotions.G.Joints.StandardMonomialSpace.sDegs_det`, `Formalism.MainNotions.G.Joints.StandardMonomialSpace.twistSub_det` (PROOF-READ), `Formalism.MainNotions.G.Joints.StandardMonomialSpace.exists_finset_letters` (PROOF-READ), `Formalism.MainNotions.G.Joints.StandardMonomialSpace.valuation_lowest_degree_map_fraction_field` (STATEMENT-READ), `Formalism.MainNotions.SelectionLemmas.valuation_lowest_degree_rename` (STATEMENT-READ), `Formalism.MainNotions.G.Joints.StandardMonomialSpace.standard_polynomial_mem_bounds` (PROOF-READ), definitions `Formalism.MainNotions.SelectionLemmas.admB2` and `Formalism.MainNotions.SelectionLemmas.TypeDecompositionsCommute` (read in full).

```
[def] Formalism.MainNotions.SelectionLemmas.admB2  (Formalism/SharpRestriction/GrowthBounds/ValuationLowestDegreeRename.lean:66-80, dom=1)
    66| def admB2 (_D : Formalism.BasicNotions.D7) : Prop :=
    67|   ∀ (O : Type) [CommRing O] [IsDomain O] [IsDiscreteValuationRing O] (ι : Type) (n : ℕ) [NeZero n]
    68|     (LL : Letters ι) (S : Set ι),
    69|     (∀ F G : MvPolynomial (ι × Fin n) O,
    70|       valS LL S (F * G) = valS LL S F + valS LL S G ∧ min (valS LL S F) (valS LL S G) ≤ valS LL S (F + G) ∧
    71|       lam1S LL S (F * G) = lam1S LL S F + lam1S LL S G ∧
    72|       lam1S LL S (F + G) ≤ max (lam1S LL S F) (lam1S LL S G)) ∧
    73|     (∀ l ∈ S, ∀ c : Fin n,
    74|       (LL.vec l = true → (0 : WithTop ℤ) ≤ valS LL S (X (l, c) : MvPolynomial (ι × Fin n) O) ∧
    75|           lam1S LL S (X (l, c) : MvPolynomial (ι × Fin n) O) ≤ (1 : WithBot ℤ)) ∧
    76|       (LL.vec l = false → (-1 : WithTop ℤ) ≤ valS LL S (X (l, c) : MvPolynomial (ι × Fin n) O) ∧
    77|           lam1S LL S (X (l, c) : MvPolynomial (ι × Fin n) O) ≤ (0 : WithBot ℤ))) ∧
    78|     (∀ y : Fin n → ι, Function.Injective y → (∀ i, y i ∈ S ∧ LL.vec (y i) = true) →
    79|       valS LL S (Matrix.det (Matrix.of fun a b : Fin n => (X (y a, b) : MvPolynomial (ι × Fin n) O))) = 1)
```
```
[def] Formalism.MainNotions.SelectionLemmas.TypeDecompositionsCommute  (Formalism/SharpRestriction/GrowthBounds/ValuationLowestDegreeRename.lean:192-203, dom=1)
   192| def TypeDecompositionsCommute (_D : Formalism.BasicNotions.D7) : Prop :=
   193|   (∀ (R : Type) [CommRing R] (ι κ : Type) (f : ι → κ) (n : ℕ) [NeZero n] (LL : Letters κ) (S : Set κ)
   194|       (A : MvPolynomial (ι × Fin n) R), Function.Injective f →
   195|     valS LL S (rename (fun v : ι × Fin n => (f v.1, v.2)) A) =
   196|         valS (⟨fun i => LL.vec (f i)⟩ : Letters ι) (f ⁻¹' S) A ∧
   197|       lam1S LL S (rename (fun v : ι × Fin n => (f v.1, v.2)) A) =
   198|         lam1S (⟨fun i => LL.vec (f i)⟩ : Letters ι) (f ⁻¹' S) A) ∧
   199|   (∀ (O : Type) [CommRing O] [IsDomain O] (ι : Type) (n : ℕ) [NeZero n] (LL : Letters ι) (S : Set ι)
   200|       (A : MvPolynomial (ι × Fin n) O),
   201|     valS LL S (MvPolynomial.map (algebraMap O (KK O)) A) = valS LL S A ∧
   202|       lam1S LL S (MvPolynomial.map (algebraMap O (KK O)) A) = lam1S LL S A)
```
```
[theorem] Formalism.MainNotions.G.Joints.valuation_transport_of_lemma  (Formalism/SharpRestriction/GrowthBounds/ValuationLowestDegreeMapFractionField.lean:2593-2594, dom=2)
  2593| theorem valuation_transport_of_lemma (D : Formalism.BasicNotions.D7) (h : Formalism.MainNotions.CovariantDegrees.ValuationsAdditive D) : Formalism.MainNotions.SelectionLemmas.admB2 D
        (declaration spans 1 lines)
```
```
[theorem] Formalism.MainNotions.G.Joints.transport_statement_holds  (Formalism/SharpRestriction/GrowthBounds/ValuationLowestDegreeMapFractionField.lean:2591-2592, dom=2)
  2591| theorem transport_statement_holds (D : Formalism.BasicNotions.D7) : Formalism.MainNotions.SelectionLemmas.TypeDecompositionsCommute D
        (declaration spans 1 lines)
```

Action: lemma written with the six parts (a) to (f); (f) is the consequence of (Adm6) used in L43, L45 and L48 (`standard_polynomial_mem_bounds`).

### Item (A), part 2: `NestedTypeBound` -> `res:P7.S7.R33.L43`

Kind: (4). Hypotheses taken from upstream: (Adm6), (Adm7), (Adm9), (Adm15).

Lean read: `Formalism.MainNotions.G.Joints.space_statement_of_lemmas` and `Formalism.MainNotions.G.Joints.StandardMonomialSpace.space_statement_of_lemmas` (PROOF-READ), `Formalism.MainNotions.G.Joints.StandardMonomialSpace.first_clause_segment_rename`, `Formalism.MainNotions.G.Joints.StandardMonomialSpace.crit_alt`, `Formalism.MainNotions.G.Joints.StandardMonomialSpace.mem_span_standard_of_bounds`, `Formalism.MainNotions.G.Joints.StandardMonomialSpace.word_ord`, `Formalism.MainNotions.G.Joints.StandardMonomialSpace.ord_proj`, `Formalism.MainNotions.G.Joints.StandardMonomialSpace.crit_words` (PROOF-READ), `Formalism.MainNotions.G.Joints.StandardMonomialSpace.space_statement_linear_independent`, `Formalism.MainNotions.G.Joints.StandardMonomialSpace.space_statement_saturated` (PROOF-READ), `Formalism.MainNotions.G.Joints.StandardMonomialSpace.space_statement_fourth_clause`, `Formalism.MainNotions.G.Joints.StandardMonomialSpace.proj_claimA` (PROOF-READ), `Formalism.MainNotions.G.Joints.StandardMonomialSpace.segPairs_iff` (STATEMENT-READ), `Formalism.MainNotions.G.Joints.StandardMonomialSpace.jointType_le_biPol` (STATEMENT-READ), `Formalism.MainNotions.G.Joints.StandardMonomialSpace.space_statement_sixth_clause`, `Formalism.MainNotions.G.Joints.StandardMonomialSpace.XXZ_lift` (PROOF-READ), `Formalism.MainNotions.SelectionLemmas.space_criterion_clause` (STATEMENT-READ), definitions `Formalism.MainNotions.SelectionLemmas.NestedTypeBound`, `segPairs`, `segPairsAll` (read in full).

```
[theorem] Formalism.MainNotions.G.Joints.space_statement_of_lemmas  (Formalism/SharpRestriction/GrowthBounds/ValuationLowestDegreeMapFractionField.lean:2595-2598, dom=58)
  2595| theorem space_statement_of_lemmas (D : Formalism.BasicNotions.D7) (hA2 : Formalism.MainNotions.CovariantDegrees.HyperplaneRank D) (hA3 : Formalism.MainNotions.CovariantDegrees.DefiniteRankOne D)
  2596|     (hB1 : Formalism.MainNotions.CovariantDegrees.RotatedSumBound D) (hB3 : Formalism.MainNotions.CovariantDegrees.ConclusionB3 D) : Formalism.MainNotions.SelectionLemmas.NestedTypeBound D
        (declaration spans 3 lines)
```
```
[theorem] Formalism.MainNotions.SelectionLemmas.space_criterion_clause  (Formalism/SharpRestriction/GrowthBounds/ValuationLowestDegreeRename.lean:248-267, dom=1)
   248| theorem space_criterion_clause (O : Type) [CommRing O] (n' r K : ℕ) [NeZero n'] [NeZero r] [NeZero K]
   249|     (F : Frames n' r) (j : ℤ) (m : ℤ → ℤ) (th o : ℤ → ℝ)
   250|     (A : MvPolynomial (ℤ × Fin r) O) (G : MvPolynomial (ℤ × Fin K) O) (M : ℤ → ℤ)
   251|     (hA : A ∈ supported O {v : ℤ × Fin r | v.1 ∈ F.letters j})
   252|     (hG : G ∈ supported O {v : ℤ × Fin K | v.1 ∈ F.letters j ∧ ¬ F.IsW j v.1})
   253|     (hc : ∀ x ∈ F.letters j, ¬ F.IsW j x →
   254|       (Even x → lam1S LZ {y | y ≤ x} G ≤ ((M x : ℤ) : WithBot ℤ) ∧
   255|           ((M x + m x : ℤ) : WithTop ℤ) ≤ valS LZ {y | y < x} A) ∧
   256|       (¬ Even x → lam1S LZ {y | y < x} G ≤ ((M x : ℤ) : WithBot ℤ) ∧
   257|           ((M x + m x : ℤ) : WithTop ℤ) ≤ valS LZ {y | y ≤ x} A) ∧
   258|       geR (valS LZ {y | y < x} A) (th x))
   259|     (ho : ∀ mm ∈ (plEmb O r K A * nmEmb O r K G).support, ∀ x ∈ F.letters j, ¬ F.IsW j x → (ordDeg mm x : ℝ) ≤ o x) :
   260|     plEmb O r K A * nmEmb O r K G ∈ XX' O r K F j m th o
        (declaration spans 19 lines)
```

Action: lemma written with the six clauses (i) to (vi), in the order of the six clauses of `NestedTypeBound`. The proof of (iv) follows `proj_claimA`; it uses (Adm7) and (Adm9)(iii) and the fact that joint types have a fixed bidegree (`jointType_le_biPol`, pointer).

### Item (A), part 3: numerical facts -> `res:P7.S7.R33.L44`

Kind: (4) (short computations) with pointers. Lean read (PROOF-READ unless marked): `Formalism.MainNotions.SelectionLemmas.Pf.Tj_ge`, `Formalism.MainNotions.SelectionLemmas.Pf.pow_Rj_le`, `Formalism.MainNotions.SelectionLemmas.Pf.lt_pow_Rj`, `Formalism.MainNotions.SelectionLemmas.Pf.power_exceeds_max_multiplicity`, `Formalism.MainNotions.SelectionLemmas.Pf.l42b`, `Formalism.MainNotions.SelectionLemmas.Pf.top_occurs_in_at_most_two_segments`, `Formalism.MainNotions.SelectionLemmas.Pf.Et_le`, `Formalism.MainNotions.SelectionLemmas.Pf.top_count_lower_bounds_of_occurrence`, `Formalism.MainNotions.SelectionLemmas.Pf.sum_aP`, `Formalism.MainNotions.SelectionLemmas.Pf.sum_kP`, `Formalism.MainNotions.SelectionLemmas.Pf.m0_le_Bw_of_isW`, `Formalism.MainNotions.SelectionLemmas.Pf.threshold_power_bound_of_counts`, `Formalism.MainNotions.SelectionLemmas.Pf.sum_PzQc`, `Formalism.MainNotions.SelectionLemmas.Pf.sum_prodQ`; `Formalism.MainNotions.SelectionLemmas.Pf.order_numeric_bound_of_oldest` (STATEMENT-READ of the conclusion in `OrderNumericBound`; the computation on the page was redone by hand).

Remark for the editors: the page proves `B^w >= m_0` (N3) and the facts (N1) to (N6) from the hypotheses of `res:P7.S7.R33.L33` (ii) and `C_k >= 32`; the formalization assumes `1088 <= C_k` in `m0_le_Bw_of_isW`. The statement on the page is the stronger one and its proof is on the page.

### Item (A), part 4: `restMem_of` (46 declarations) -> `res:P7.S7.R33.L45`

Kind: (4). Hypotheses taken from upstream: (Adm4)(i), (Adm6), (Adm7).

```
[theorem] Formalism.MainNotions.SelectionLemmas.Pf.restMem_of  (Formalism/SharpRestriction/GrowthBounds/SegmentDegree/M0LeBwOfIsW.lean:235-238, dom=46)
   235| theorem restMem_of (D : Formalism.BasicNotions.D7) (hAdm : AdmB D) : RestMem 1088
        (declaration spans 3 lines)
```

Lean read (PROOF-READ): `Formalism.MainNotions.SelectionLemmas.Pf.restMem_of`, `Formalism.MainNotions.SelectionLemmas.Pf.restMem_of_rests`, `Formalism.MainNotions.SelectionLemmas.Pf.restMemA_of`, `Formalism.MainNotions.SelectionLemmas.Pf.restMemB_of`, `Formalism.MainNotions.SelectionLemmas.Pf.restMemC_of`, `Formalism.MainNotions.SelectionLemmas.Pf.restMemD_of`, `Formalism.MainNotions.SelectionLemmas.Pf.exists_path_decomposition`, `Formalism.MainNotions.SelectionLemmas.Pf.mem_vg_A`, `Formalism.MainNotions.SelectionLemmas.Pf.famEl_eq`, `Formalism.MainNotions.SelectionLemmas.Pf.tangent_degree_zero_at_w`; STATEMENT-READ: `Formalism.MainNotions.SelectionLemmas.Pf.plHyp_of`, `Formalism.MainNotions.SelectionLemmas.Pf.mem_isSt_Ican`, `Formalism.MainNotions.SelectionLemmas.Pf.tau_degree_on_path_bound`.

Action: lemma and proof written (Steps 0 to 3: the two parts of the path, the degrees, (X1), (X2)).

### Item (A), part 5: `restSum` (52 declarations) -> `res:P7.S7.R33.L46`

Kind: (4). No admission condition is used.

```
[theorem] Formalism.MainNotions.SelectionLemmas.Pf.restSum  (Formalism/SharpRestriction/GrowthBounds/SegmentDegree/FrameZeroStrictMono.lean:311-313, dom=52)
   311| theorem restSum : RestSum 1088 1
        (declaration spans 2 lines)
```

Lean read (PROOF-READ): `Formalism.MainNotions.SelectionLemmas.Pf.restSum_of`, `Formalism.MainNotions.SelectionLemmas.Pf.sum_facts`, `Formalism.MainNotions.SelectionLemmas.Pf.family_degrees_admissible`, `Formalism.MainNotions.SelectionLemmas.Pf.sum_LA`, `Formalism.MainNotions.SelectionLemmas.Pf.sum_St_LL`, `Formalism.MainNotions.SelectionLemmas.Pf.sum_St_fr`, `Formalism.MainNotions.SelectionLemmas.Pf.sum_digit_count`, `Formalism.MainNotions.SelectionLemmas.Pf.sum_label_count`, `Formalism.MainNotions.SelectionLemmas.Pf.sum_compA`, `Formalism.MainNotions.SelectionLemmas.Pf.sum_compW`, `Formalism.MainNotions.SelectionLemmas.Pf.sum_total_loss`, `Formalism.MainNotions.SelectionLemmas.Pf.sum_prodQ`; STATEMENT-READ: `Formalism.MainNotions.SelectionLemmas.Pf.prod_tiling`, `Formalism.MainNotions.SelectionLemmas.Pf.sum_split`, `Formalism.MainNotions.SelectionLemmas.Pf.sum_uniqP`, `Formalism.MainNotions.SelectionLemmas.Pf.J_le_card_TT_of_valid`, `Formalism.MainNotions.SelectionLemmas.Pf.choose_add_mul_one_sub_le_pow_mul_choose_add`.

Action: lemma and proof written (Steps 1 to 6).

### Item (A), part 6: `restInd` (69 declarations) -> `res:P7.S7.R33.L47`

Kind: (4). Hypotheses taken from upstream: (Adm6), (Adm7), (Adm15) (through L43 (ii) and L45 Step 0).

```
[theorem] Formalism.MainNotions.SelectionLemmas.Pf.restInd  (Formalism/SharpRestriction/GrowthBounds/SegmentDegree.lean:31-32, dom=69)
    31| theorem restInd (D : Formalism.BasicNotions.D7) (hAdm : AdmB D) : RestInd 1088
        (declaration spans 1 lines)
```

Lean read (PROOF-READ): `Formalism.MainNotions.SelectionLemmas.Pf.restInd_of`, `Formalism.MainNotions.SelectionLemmas.Pf.restKey_of`, `Formalism.MainNotions.SelectionLemmas.Pf.kill`, `Formalism.MainNotions.SelectionLemmas.Pf.li_of_kill`, `Formalism.MainNotions.SelectionLemmas.Pf.kill_wordEl`, `Formalism.MainNotions.SelectionLemmas.Pf.isSt_cut`, `Formalism.MainNotions.SelectionLemmas.Pf.card_Icut_filter`; STATEMENT-READ (with the first lines of the proofs): `Formalism.MainNotions.SelectionLemmas.Pf.kill_Psi`, `Formalism.MainNotions.SelectionLemmas.Pf.kill_Kcol_tau`, `Formalism.MainNotions.SelectionLemmas.Pf.Psi_cut_supported`, `Formalism.MainNotions.SelectionLemmas.Pf.path_eq_of_cut`, `Formalism.MainNotions.SelectionLemmas.Pf.li_mono_words`.

Action: lemma and proof written (kill homomorphism; the identity `eq:P7.S7.R33.kill`; independence after killing; lifting by the lowest off-degree part).

### Item (A), part 7: `generator_modulo_uniformiser_of_adm` (103 declarations) -> `res:P7.S7.R33.L48`

Kind: (4). Hypotheses taken from upstream: (Adm4)(i), (Adm6).

```
[theorem] Formalism.MainNotions.SelectionLemmas.Pf.generator_modulo_uniformiser_of_adm  (Formalism/SharpRestriction/GrowthBounds/SegmentDegree/DiscriminantNonzeroModUniformiser.lean:13-24, dom=103)
    13| theorem generator_modulo_uniformiser_of_adm (D : Formalism.BasicNotions.D7) (hAdm : AdmB D) (C₀ : ℝ) (hC : 32 ≤ C₀) : GeneratorModuloUniformiser C₀
        (declaration spans 11 lines)
```

Lean read (PROOF-READ): `Formalism.MainNotions.SelectionLemmas.Pf.generator_of_segment_reductions`, `Formalism.MainNotions.SelectionLemmas.Pf.segment_reduction_of_column_words`, `Formalism.MainNotions.SelectionLemmas.Pf.column_word_reduction_of_four`, `Formalism.MainNotions.SelectionLemmas.Pf.column_conditions_of_numeric_bounds`, `Formalism.MainNotions.SelectionLemmas.Pf.frobenius_reduction_product`, `Formalism.MainNotions.SelectionLemmas.Pf.top_degree_comparison` (end of file), `Formalism.MainNotions.SelectionLemmas.Pf.threshold_power_bound_of_counts`; STATEMENT-READ: `Formalism.MainNotions.SelectionLemmas.Pf.coarse_label_factorisation`, `Formalism.MainNotions.SelectionLemmas.Pf.word_order_bound_of_numeric_bound`, `Formalism.MainNotions.SelectionLemmas.Pf.allowed_letters_of_late_rows`, `Formalism.MainNotions.SelectionLemmas.Pf.segment_product_degree_determined`, `Formalism.MainNotions.SelectionLemmas.Pf.segment_image_multihomogeneous`, `Formalism.MainNotions.SelectionLemmas.Pf.discriminant_multihomogeneous`.

Action: lemma and proof written (Steps 1 to 4: splitting the label, degrees at the middle letters, reduction of a segment through Frobenius and L43 (vi), the generator).

### Item (A), part 8: `good_path_weight` (294 declarations) -> `res:P7.S7.R33.L50`, `res:P7.S7.R33.L51`; one statement STILL OPEN

Kind: (4) for everything except the bound (AT), which is (5).

```
[theorem] Formalism.MainNotions.SelectionLemmas.Pf.good_path_weight  (Formalism/SharpRestriction/GrowthBounds/SegmentDegree/GoodPathWeightAlt.lean:10-12, dom=294)
    10| theorem good_path_weight (D : Formalism.BasicNotions.D7) (hAdm : AdmB D) : GoodPathWeight 1088 :=
    11|   good_path_weight_of_top_count D hAdm (top_count_lower_bounds 1088 (by norm_num))
```
```
[theorem] Formalism.MainNotions.SelectionLemmas.Pf.lemT_of_adm  (Formalism/SharpRestriction/GrowthBounds/SegmentDegree/GoodPathWeightOfTopCount.lean:11-13, dom=214)
    11| theorem lemT_of_adm (D : Formalism.BasicNotions.D7) (hAdm : AdmB D) : LemT :=
    12|   lemT_of (path_weight_eq_rank D hAdm.2.2.1 hAdm.2.2.2.1 hAdm.2.2.2.2.1) path_count_finite (atypical_path_small_weight D hAdm.2.2.1) typical_path_orders_small
```
```
[def] Formalism.MainNotions.SelectionLemmas.Pf.T.AtypicalPathSmallWeight  (Formalism/SharpRestriction/GrowthBounds/SegmentDegree/AtypicalPathSmallWeight.lean:92-99, dom=1)
    92| def AtypicalPathSmallWeight : Prop :=
    93|   ∀ (N n0 r K : ℕ) [NeZero r] [NeZero K] (LL : Letters (Fin N)) (B : Fin N → ℕ) (od : Fin N → Fin N) (bb : Fin N → ℝ)
    94|     (a La : ℝ) (p : ℕ), HypT N n0 r K LL B od bb a La p →
    95|     ∀ μ ∈ SP (r := r) (K := K) LL n0 B, ¬ Typ LL B od bb La p μ →
    96|       (({I | IsSt (tanPart μ) I} : Set (ℤ → Finset (Fin K))).ncard : ℝ) ≤
    97|         Real.exp (9 * (N : ℝ) ^ 2 * ell0 N a -
    98|           min (La * ((K : ℝ) - 2 * N) / (16 * ((r + K : ℕ) : ℝ))) (((K : ℝ) - 2 * N) / 12)) * (rkA r K n0 B : ℝ)
```
```
[theorem] Formalism.MainNotions.SelectionLemmas.Pf.T.atypical_path_small_weight  (Formalism/SharpRestriction/GrowthBounds/SegmentDegree/TypOfTypical.lean:169-193, dom=190)
   169| theorem atypical_path_small_weight (D : Formalism.BasicNotions.D7) (h3 : admB3 D) : AtypicalPathSmallWeight
        (declaration spans 24 lines)
```

Lean read (PROOF-READ): `Formalism.MainNotions.SelectionLemmas.Pf.good_path_weight`, `Formalism.MainNotions.SelectionLemmas.Pf.good_path_weight_of_top_count`, `Formalism.MainNotions.SelectionLemmas.Pf.good_path_weight_of_parts`, `Formalism.MainNotions.SelectionLemmas.Pf.T.lemT_of`, `Formalism.MainNotions.SelectionLemmas.Pf.T.path_weight_eq_rank`, `Formalism.MainNotions.SelectionLemmas.Pf.T.pre_count`, `Formalism.MainNotions.SelectionLemmas.Pf.T.typical_path_orders_small`, `Formalism.MainNotions.SelectionLemmas.Pf.T.nu_last_le`, `Formalism.MainNotions.SelectionLemmas.Pf.T.dplus_le_geom`, `Formalism.MainNotions.SelectionLemmas.Pf.TE.letter_dictionary_bounds`, `Formalism.MainNotions.SelectionLemmas.Pf.TE.final_num`; definitions `Formalism.MainNotions.SelectionLemmas.Pf.T.HypT`, `T.IsPATHa`, `T.Typ`, `T.GoodA`, `T.rkA`, `T.SAll`, `T.SGood`, `T.SP` read in full. STATEMENT-READ (with the first lines of the proofs): `Formalism.MainNotions.SelectionLemmas.Pf.T.tau_count`, `Formalism.MainNotions.SelectionLemmas.Pf.T.path_count_finite`, `Formalism.MainNotions.SelectionLemmas.Pf.T.pieri_vec`, `Formalism.MainNotions.SelectionLemmas.Pf.T.pieri_cov`, `Formalism.MainNotions.SelectionLemmas.Pf.T.mu_nonneg`, `Formalism.MainNotions.SelectionLemmas.Pf.T.mu_nonpos`, `Formalism.MainNotions.SelectionLemmas.Pf.T.path_le_beA`, `Formalism.MainNotions.SelectionLemmas.Pf.T.neg_dminus_le_mu`, `Formalism.MainNotions.SelectionLemmas.Pf.T.mu_le_dplus`, `Formalism.MainNotions.SelectionLemmas.Pf.T.row_back`, `Formalism.MainNotions.SelectionLemmas.Pf.TE.Bdeg_bounds`, `Formalism.MainNotions.SelectionLemmas.Pf.TE.c_bounds`.

NOT read: the proof of `Formalism.MainNotions.SelectionLemmas.Pf.T.atypical_path_small_weight` beyond its statement, in particular `Formalism.InvariantFactorPaths.BranchingDimensions.Top.lemma_t_one` (138 declarations; statement `PathWeightBound` STATEMENT-READ, the definitions in `ResidueClassEstimates/Letters.lean` read in full) and the translation `typ_of_Typical`, `toL_wt`.

Action: L50 states the path datum (the conditions of `HypT`), parts (a) total count, (b) number of paths, (c) typical implies good, (d) the count of good paths given the bound (AT) `eq:P7.S7.R33.AT`; L51 is the dictionary for a segment and the final numerical inequality. The bound (AT) is printed in L50 (d) and recorded as the open item (A) of the Ledger.

### Item (A), the remaining clauses of `AdmB`

- `PathPairCorrespondence`: kind (1). It is the frame system constructed in the proof of `res:P7.S7.R33.L13`; the statement is now spelled out in the proof of `res:P7.S7.R33.L23` (i). Lean read: definition `Formalism.MainNotions.SelectionLemmas.PathPairCorrespondence` (in full), `Formalism.MainNotions.G.TopChoiceBounds.symbol_space_orbit_of_master` (PROOF-READ), `Formalism.MainNotions.G.TopChoiceBounds.symbol_space_orbit_holds`, `Formalism.MainNotions.G.TopChoiceBounds.master_orbit_lemma_holds` (PROOF-READ, one line each).
```
[def] Formalism.MainNotions.SelectionLemmas.PathPairCorrespondence  (Formalism/SharpRestriction/GrowthBounds/ValuationLowestDegreeRename.lean:56-65, dom=1)
    56| def PathPairCorrespondence (_D : Formalism.BasicNotions.D7) : Prop :=
    57|   ∀ (n' : ℕ) [NeZero n'] (TT : Finset (Fin n')) (r L₁ L₂ u M₀ G' N₁ : ℕ),
    58|     Even n' → 2 ≤ r → L₁ ≤ L₂ → L₂ < u → G' = (M₀ + 5) * ((6 * r + 1) * u) → 3 * G' ≤ n' →
    59|     Formalism.G0.GoodOrbitIntervalTileCondition n' (TT.map Fin.valEmbedding) L₂ (r - 1) r u M₀ G' N₁ →
    60|     ∃ F : Frames n' r, F.TT = TT ∧ F.Valid L₁ N₁ ∧
    61|       (∀ j : ℤ, ∃ s < n' / ((6 * r + 1) * u), Formalism.G0.Marked (TT.map Fin.valEmbedding) r u s ∧
    62|         ∀ i < r, (F.fr j i % (n' : ℤ)).toNat ∈ Formalism.G0.cell r u s (2 * r + 2 + 2 * i)) ∧
    63|       (∀ s < n' / ((6 * r + 1) * u), Formalism.G0.Marked (TT.map Fin.valEmbedding) r u s →
    64|         ∃ j : ℤ, (F.fr j 0 % (n' : ℤ)).toNat ∈ Formalism.G0.cell r u s (2 * r + 2))
```

- `TensorColumnFamily`, `BranchingColumnFamily`, `GlobalSectionsSchur`, `BracketPolynomialSpan`, `GradedLatticeStable`: kind (3) for the translation (identities) and (6) for the content, which is (Adm15), (Adm4), (Adm6), (Adm7), (Adm9), supplied by `res:P7.S7.R13.L30` (open parts in `res:P7.S7.R13.Ledger`).
```
[theorem] Formalism.MainNotions.G.Joints.degree_bound_gives_symbol_space  (Formalism/SharpRestriction/GrowthBounds/Joints.lean:25-27, dom=1)
    25| theorem degree_bound_gives_symbol_space (D : Formalism.BasicNotions.D7)  (h : Formalism.MainNotions.CovariantDegrees.HyperplaneRank D) :
    26|     Formalism.MainNotions.SelectionLemmas.TensorColumnFamily D := h
```
```
[theorem] Formalism.MainNotions.G.Joints.reducibility_gives_symbol_space  (Formalism/SharpRestriction/GrowthBounds/Joints.lean:28-30, dom=1)
    28| theorem reducibility_gives_symbol_space (D : Formalism.BasicNotions.D7)  (h : Formalism.MainNotions.CovariantDegrees.ValuationLemmaField D) :
    29|     Formalism.MainNotions.SelectionLemmas.BranchingColumnFamily D := h
```
```
[theorem] Formalism.MainNotions.G.Joints.third_degree_bound_gives_symbol_space  (Formalism/SharpRestriction/GrowthBounds/Joints.lean:31-33, dom=1)
    31| theorem third_degree_bound_gives_symbol_space (D : Formalism.BasicNotions.D7)  (h : Formalism.MainNotions.CovariantDegrees.DefiniteRankOne D) :
    32|     Formalism.MainNotions.SelectionLemmas.GlobalSectionsSchur D := h
```
```
[theorem] Formalism.MainNotions.G.Joints.first_isotypic_gives_symbol_space  (Formalism/SharpRestriction/GrowthBounds/Joints.lean:34-36, dom=1)
    34| theorem first_isotypic_gives_symbol_space (D : Formalism.BasicNotions.D7)  (h : Formalism.MainNotions.CovariantDegrees.RotatedSumBound D) :
    35|     Formalism.MainNotions.SelectionLemmas.BracketPolynomialSpan D := h
```
```
[theorem] Formalism.MainNotions.G.Joints.third_isotypic_gives_symbol_space  (Formalism/SharpRestriction/GrowthBounds/Joints.lean:37-39, dom=1)
    37| theorem third_isotypic_gives_symbol_space (D : Formalism.BasicNotions.D7)  (h : Formalism.MainNotions.CovariantDegrees.ConclusionB3 D) :
    38|     Formalism.MainNotions.SelectionLemmas.GradedLatticeStable D := h
```

- `admB3`, `ColumnFamilyLowerSet`, `GenericProjectionCriterion`, `ColumnFamilyClosure`: proved before this pass (`res:P7.S7.R40.L15`, `res:P7.S7.R33.L33` (i)); unchanged.

Action on `res:P7.S7.R33.L23`: statement unchanged; the status paragraph and the proof are rewritten. The proof is now complete given (Adm4), (Adm6), (Adm7), (Adm9), (Adm15) (inherited) and the bound (AT).

### Item (C): `second_theorem_closed_everywhere` (177 declarations) -> `res:P7.S7.R33.L49`

```
[theorem] Formalism.MainNotions.G.second_theorem_closed_everywhere  (Formalism/SharpRestriction/GrowthBounds/PlaneCountTheoremWithConstants.lean:1121-1136, dom=177)
  1121| theorem second_theorem_closed_everywhere (h70 : ExtremalProjectorTools) (h : Loc6) (D : D7) : tableLineDegreeFive.ConclusionE D := by
  1122|   obtain ⟨⟨⟨hT11, hT12, hT13, hC14, hC15⟩, hV, hE, ⟨_, hL52⟩, hL61⟩, ⟨hA1, hA3, hB1, hB2, hB3, hC0, hC1⟩, hA2⟩ :=
  1123|     tool_statements_hold h70 D
  1124|   obtain ⟨CLa, Ck, Crk, Cdeg, h39⟩ := plane_count_theorem_with_constants h70 h D
  1125|   exact h.p14R D CLa Ck Crk Cdeg ⟨TopChoiceBounds.orbit_positions_admitted_holds D, TopChoiceBounds.orbit_counts_admitted_holds D, h.dualInclusionLattices, h.bePerfect,
  1126|     h.lpOneEvery, h70.extremalProjectorAlt D,
  1127|     Joints.invariant_projection_gives_orbit_count D hT11, Joints.invariant_denominator_gives_orbit_count D hT12, Joints.integral_invariants_give_orbit_count D hT13,
  1128|     Joints.corollary_denominator_gives_orbit_count D hC14, Joints.integral_invariants_gives_counts D hC15, h.criterionClauseElevenB D, Joints.reducibility_gives_orbit_count D hV,
  1129|     Joints.first_degree_bound_gives_orbit_count D hA1, Joints.degree_bound_gives_multiplicity D hA2, Joints.third_degree_bound_gives_orbit_count D hA3,
  1130|     Joints.first_isotypic_gives_orbit_count D hB1, Joints.second_isotypic_gives_orbit_count D hB2, Joints.third_isotypic_gives_orbit_count D hB3,
  1131|     Joints.corollary_base_gives_orbit_count D hC0, Joints.corollary_zero_gives_orbit_count D hC1, Joints.support_lemma_gives_orbit_count D hE, h.criterionClauseTwentyTwo D,
  1132|     Joints.second_decomposition_gives_orbit_count D hL52, Joints.lattice_index_gives_count D hL61, Joints.valuation_transport_of_lemma D hV.1,
  1133|     Joints.rank_degree_bounds_give_orbit_count D CLa Ck Crk Cdeg h39, h.wittIdent, h.flatTop, h.dualHeightBasis, h.hlSpans, h.testSide,
  1134|     Joints.space_statement_of_lemmas D hA2 hA3 hB1 hB3, TopChoiceBounds.symbol_space_orbit_holds D, Joints.transport_statement_holds D, h.criterionClauseThirtyFive D, h.criterionClauseThirtySix D⟩
  1135|     (derived_statements_with_constants h70 h D CLa Ck Crk Cdeg h39) (split_theorem_with_constants h70 h D)
```
```
[theorem] Formalism.MainNotions.G.plane_count_theorem_with_constants  (Formalism/SharpRestriction/GrowthBounds/PlaneCountTheoremWithConstants.lean:1089-1097, dom=8)
  1089| theorem plane_count_theorem_with_constants (h70 : ExtremalProjectorTools) (h : Loc6) (D : D7) : ∃ CLa Ck Crk Cdeg : ℝ, SelectionLemmas.Conclusion2 D CLa Ck Crk Cdeg := by
  1090|   obtain ⟨⟨_, hV, _, _, _⟩, ⟨_, hA3, hB1, _, hB3, _, _⟩, hA2⟩ := tool_statements_hold h70 D
  1091|   have b : SelectionLemmas.AdmB D := ⟨TopChoiceBounds.symbol_space_orbit_holds D, Joints.valuation_transport_of_lemma D hV.1, h.rationalPlanesClauseThree D, h.rationalPlanesClauseFour D, h.rationalPlanesClauseFive D,
  1092|     rational_planes_count D, Joints.degree_bound_gives_symbol_space D hA2, Joints.reducibility_gives_symbol_space D hV, Joints.third_degree_bound_gives_symbol_space D hA3,
  1093|     Joints.first_isotypic_gives_symbol_space D hB1, Joints.third_isotypic_gives_symbol_space D hB3, Joints.space_statement_of_lemmas D hA2 hA3 hB1 hB3, Joints.transport_statement_holds D⟩
  1094|   obtain ⟨C₀, _, hC⟩ := h.p39B D b
  1095|   obtain ⟨Crk, Cdeg, _, _, hp⟩ := hC C₀ C₀ le_rfl le_rfl
  1096|   exact ⟨C₀, C₀, Crk, Cdeg, hp⟩
```

Lean read: `Formalism.MainNotions.G.second_theorem_closed_everywhere` (PROOF-READ, quoted above: the 37 clauses in order), `Formalism.MainNotions.G.plane_count_theorem_with_constants` (PROOF-READ), the eighteen translations `Formalism.MainNotions.G.Joints.*_gives_orbit_count`, `*_gives_multiplicity`, `*_gives_counts`, `lattice_index_gives_count`, `rank_degree_bounds_give_orbit_count` used there (PROOF-READ: each is `:= h`), definitions `Formalism.MainNotions.tableLineDegreeFive.adm1`, `adm2`, `Formalism.MainNotions.SelectionLemmas.Conclusion2`, `Formalism.MainNotions.CornerGLContinuity.OrbitSizeBounds` (read in full), `Formalism.MainNotions.G.TopChoiceBounds.master_orbit_sizes_hold` (PROOF-READ, one line), `Formalism.MainNotions.G.TopChoiceBounds.segment_count_log_bounds` and `bc_size` (STATEMENT-READ and first lines), `Formalism.MainNotions.G.SecondTheoremReduced` (definition read).

Sources of the 37 clauses, in the order of the proof term: (P1) thirteen fields of the package of `res:P7.S7.R40` - kind (1); the list of results of `res:P7.S7.R40` that prove them is carried over from the pass-3 Ledger (C), source (1), and was NOT re-verified field by field in this pass (INFERRED). (P2) seventeen identities from the conclusions of `tool_statements_hold` - kind (3) for the translation, kind (6) for the content (`res:P7.S7.R13.L30`, `res:P7.S7.R13.Ledger`). (P3) `adm1`, `adm2`, `PathPairCorrespondence` - kind (1)/(3): consequences of the definition of good patterns; `adm1` and `adm2` are not used in this form by the proofs on the page (the page uses `res:P7.S7.R33.L13` and the hypotheses (H_C)). (P4) `admB2`, `NestedTypeBound`, `TypeDecompositionsCommute` - kind (4), L42 and L43. (P5) `Conclusion2` - kind (1): it is the statement of `res:P7.S7.R33.L24`.

`derived_statements_with_constants` (55) and `split_theorem_with_constants` (3): they discharge the two further hypotheses of `SecondTheoremReduced`, which `rem:P7.S7.R33.formal` (1) says the proof of the first Lean root discards. Nothing is written for them on the page. That sentence of the remark predates this pass and was not re-verified (INFERRED); see EDITORS' ITEMS in the closure report.

### Item (B): not started

`Formalism.MainNotions.PlaneGram.stmt` (544), `Formalism.MainNotions.PairMembershipBlocks.restMEM_of_last` (386), `Formalism.MainNotions.Proposition5Numerics.proposition5_holds` (431): kind (5), no Lean read beyond what earlier passes recorded. The Ledger text for (B) is unchanged except that it no longer refers to an item (C).

### Other edits

- Sentences that leaned on the Ledger were rewritten: the status paragraphs and proofs of `res:P7.S7.R33.L23` and `res:P7.S7.R33.L30`, one sentence in the proof of `res:P7.S7.R33.L25`, one in the proof of `res:P7.S7.R33.L7` (the paragraph beginning "The proof uses"), and two sentences of `rem:P7.S7.R33.formal` (1). No printed statement of an existing result was changed.
- The Ledger remark now has two items: (A) the bound (AT); (B) the three sub-engines of `res:P7.S7.R33.L30`; and one sentence on the inherited tool conclusions.

## DELEGATED TO THE FORMALIZATION (fourth pass)

Each line: declaration; grade; why the step is routine.

- `Formalism.MainNotions.G.Joints.StandardMonomialSpace.valuation_lowest_degree_map_fraction_field`; STATEMENT-READ; injective base change commutes with the twist.
- `Formalism.MainNotions.SelectionLemmas.valuation_lowest_degree_rename`; STATEMENT-READ; injective renaming of letters commutes with the twist.
- `Formalism.MainNotions.G.Joints.StandardMonomialSpace.coord_clauses`; PROOF-READ; the twist matrices have entries with zeta-exponents in {0,1} resp. {-1,0}.
- `Formalism.MainNotions.G.Joints.StandardMonomialSpace.sDegs_det`; PROOF-READ; multiplicativity of the determinant; det of the twist matrix is zeta.
- `Formalism.MainNotions.G.Joints.StandardMonomialSpace.word_ord`; PROOF-READ; normal degree of a word read off from the two shapes.
- `Formalism.MainNotions.G.Joints.StandardMonomialSpace.mem_span_standard_of_bounds`; PROOF-READ; choice of thresholds in (Adm6) from finite sets.
- `Formalism.MainNotions.G.Joints.StandardMonomialSpace.crit_alt`; PROOF-READ; bookkeeping of the inequalities after (Adm6).
- `Formalism.MainNotions.G.Joints.StandardMonomialSpace.ord_proj`; PROOF-READ; projection onto monomials of bounded normal degree.
- `Formalism.MainNotions.G.Joints.StandardMonomialSpace.space_statement_linear_independent`; PROOF-READ; tensor product of two bases in disjoint variables.
- `Formalism.MainNotions.G.Joints.StandardMonomialSpace.space_statement_saturated`; PROOF-READ; span of a subset of a basis is saturated.
- `Formalism.MainNotions.G.Joints.StandardMonomialSpace.jointType_le_biPol`; STATEMENT-READ; joint types have a fixed bidegree.
- `Formalism.MainNotions.G.Joints.StandardMonomialSpace.segPairs_iff`; STATEMENT-READ; rewriting of the pair conditions through (Adm7).
- `Formalism.MainNotions.G.Joints.StandardMonomialSpace.proj_claimA`; PROOF-READ; bidegree projections applied to (Adm9)(iii).
- `Formalism.MainNotions.G.Joints.StandardMonomialSpace.XXZ_lift`; PROOF-READ; lifting coefficients; path polynomials commute with base change.
- `Formalism.MainNotions.SelectionLemmas.Pf.top_occurs_in_at_most_two_segments`; PROOF-READ; two tilings of a period by intervals.
- `Formalism.MainNotions.SelectionLemmas.Pf.top_count_lower_bounds_of_occurrence`; PROOF-READ; arithmetic with E, E_co <= a/32, a/40.
- `Formalism.MainNotions.SelectionLemmas.Pf.threshold_power_bound_of_counts`; PROOF-READ; linear arithmetic, two cases.
- `Formalism.MainNotions.SelectionLemmas.Pf.order_numeric_bound_of_oldest`; STATEMENT-READ; linear arithmetic with (V6).
- `Formalism.MainNotions.SelectionLemmas.Pf.plHyp_of`; STATEMENT-READ; entry bounds of the plane part of a path with head condition.
- `Formalism.MainNotions.SelectionLemmas.Pf.mem_isSt_Ican`; STATEMENT-READ; the canonical family of a rectangular end weight is standard.
- `Formalism.MainNotions.SelectionLemmas.Pf.prod_tiling`; STATEMENT-READ; classes of new letters tile T.
- `Formalism.MainNotions.SelectionLemmas.Pf.sum_split`; STATEMENT-READ; new letters = middle letters and top frame.
- `Formalism.MainNotions.SelectionLemmas.Pf.sum_uniqP`; STATEMENT-READ; P depends only on the class.
- `Formalism.MainNotions.SelectionLemmas.Pf.J_le_card_TT_of_valid`; STATEMENT-READ; one frame letter class per segment.
- `Formalism.MainNotions.SelectionLemmas.Pf.sum_digit_count`; PROOF-READ; digit decomposition of exponents.
- `Formalism.MainNotions.SelectionLemmas.Pf.sum_label_count`; PROOF-READ; count of rows with a congruence.
- `Formalism.MainNotions.SelectionLemmas.Pf.choose_add_mul_one_sub_le_pow_mul_choose_add`; STATEMENT-READ; product formula and Bernoulli.
- `Formalism.MainNotions.SelectionLemmas.Pf.sum_compA`; PROOF-READ; instance of the binomial comparison.
- `Formalism.MainNotions.SelectionLemmas.Pf.sum_compW`; PROOF-READ; instance of the binomial comparison.
- `Formalism.MainNotions.SelectionLemmas.Pf.sum_total_loss`; PROOF-READ; Bernoulli inequality.
- `Formalism.MainNotions.SelectionLemmas.Pf.kill_Kcol_tau`; STATEMENT-READ; wedge with a multiple of a basis vector, by induction on the head steps.
- `Formalism.MainNotions.SelectionLemmas.Pf.kill_Psi`; STATEMENT-READ; product over columns of the previous identity.
- `Formalism.MainNotions.SelectionLemmas.Pf.card_Icut_filter`; PROOF-READ; count of column heights.
- `Formalism.MainNotions.SelectionLemmas.Pf.isSt_cut`; PROOF-READ; count of column heights.
- `Formalism.MainNotions.SelectionLemmas.Pf.li_mono_words`; STATEMENT-READ; coefficient comparison in a set of variables.
- `Formalism.MainNotions.SelectionLemmas.Pf.path_eq_of_cut`; STATEMENT-READ; a weight is determined by its column heights.
- `Formalism.MainNotions.SelectionLemmas.Pf.li_of_kill`; PROOF-READ; lowest off-degree component.
- `Formalism.MainNotions.SelectionLemmas.Pf.coarse_label_factorisation`; STATEMENT-READ; division with remainder of the exponents.
- `Formalism.MainNotions.SelectionLemmas.Pf.top_degree_comparison`; PROOF-READ; degree count at a middle class.
- `Formalism.MainNotions.SelectionLemmas.Pf.frobenius_reduction_product`; PROOF-READ; f(U^q) = f(U)^q over F_p.
- `Formalism.MainNotions.SelectionLemmas.Pf.column_conditions_of_numeric_bounds`; PROOF-READ; valuation calculus and integer arithmetic.
- `Formalism.MainNotions.SelectionLemmas.Pf.word_order_bound_of_numeric_bound`; STATEMENT-READ; normal degree of a product.
- `Formalism.MainNotions.SelectionLemmas.Pf.column_word_reduction_of_four`; PROOF-READ; assembly of the four conditions for L43 (vi).
- `Formalism.MainNotions.SelectionLemmas.Pf.segment_product_degree_determined`; STATEMENT-READ; multidegree of a product of segment images.
- `Formalism.MainNotions.SelectionLemmas.Pf.generator_of_segment_reductions`; PROOF-READ; assembly.
- `Formalism.MainNotions.SelectionLemmas.Pf.T.mu_nonneg`; STATEMENT-READ; induction on the steps of a path.
- `Formalism.MainNotions.SelectionLemmas.Pf.T.mu_nonpos`; STATEMENT-READ; induction on the steps of a path.
- `Formalism.MainNotions.SelectionLemmas.Pf.T.path_le_beA`; STATEMENT-READ; induction on the steps of a path.
- `Formalism.MainNotions.SelectionLemmas.Pf.T.neg_dminus_le_mu`; STATEMENT-READ; induction on the steps of a path.
- `Formalism.MainNotions.SelectionLemmas.Pf.T.tau_count`; STATEMENT-READ; branching rule in count form, induction on the head steps.
- `Formalism.MainNotions.SelectionLemmas.Pf.T.pre_count`; PROOF-READ; Pieri rule in count form, induction.
- `Formalism.MainNotions.SelectionLemmas.Pf.T.nu_last_le`; PROOF-READ; row shift and geometric series.
- `Formalism.MainNotions.SelectionLemmas.Pf.T.lemT_of`; PROOF-READ; fibrewise count.
- `Formalism.MainNotions.SelectionLemmas.Pf.TE.Bdeg_bounds`; STATEMENT-READ; floor arithmetic.
- `Formalism.MainNotions.SelectionLemmas.Pf.TE.c_bounds`; STATEMENT-READ; restatement of (N3).
- `Formalism.MainNotions.SelectionLemmas.Pf.TE.final_num`; PROOF-READ; logarithm arithmetic with 1088 = 32 * 34.
- `Formalism.MainNotions.SelectionLemmas.Pf.TE.letter_dictionary_bounds`; PROOF-READ; dictionary between a segment and a path datum.
- `Formalism.MainNotions.SelectionLemmas.Pf.good_path_weight_of_parts`; PROOF-READ; assembly.
- `Formalism.MainNotions.G.TopChoiceBounds.symbol_space_orbit_holds`; PROOF-READ; projection of the frame statement.
- `Formalism.MainNotions.G.TopChoiceBounds.master_orbit_lemma_holds`; PROOF-READ (assembly line); STATEMENT-READ (components); positions and sizes read off from the definition of good patterns.
- `Formalism.MainNotions.G.Joints.degree_bound_gives_symbol_space`; PROOF-READ; identity.
- `Formalism.MainNotions.G.Joints.reducibility_gives_symbol_space`; PROOF-READ; identity.
- `Formalism.MainNotions.G.Joints.third_degree_bound_gives_symbol_space`; PROOF-READ; identity.
- `Formalism.MainNotions.G.Joints.first_isotypic_gives_symbol_space`; PROOF-READ; identity.
- `Formalism.MainNotions.G.Joints.third_isotypic_gives_symbol_space`; PROOF-READ; identity.
- `Formalism.MainNotions.G.Joints.reducibility_gives_orbit_count`; PROOF-READ; identity.
- `Formalism.MainNotions.G.Joints.degree_bound_gives_multiplicity`; PROOF-READ; identity.
- `Formalism.MainNotions.G.Joints.third_degree_bound_gives_orbit_count`; PROOF-READ; identity.
- `Formalism.MainNotions.G.Joints.first_isotypic_gives_orbit_count`; PROOF-READ; identity.
- `Formalism.MainNotions.G.Joints.third_isotypic_gives_orbit_count`; PROOF-READ; identity.
- `Formalism.MainNotions.G.Joints.rank_degree_bounds_give_orbit_count`; PROOF-READ; identity.
- `Formalism.MainNotions.G.plane_count_theorem_with_constants`; PROOF-READ; assembly of AdmB and application of the rank statement.
- `Formalism.MainNotions.G.second_theorem_closed_everywhere`; PROOF-READ; list of the 37 clauses.
- `Formalism.MainNotions.G.tool_statements_hold`; STATEMENT-READ; upstream (res:P7.S7.R13.L30).
- `Formalism.MainNotions.G.derived_statements_with_constants`; STATEMENT-READ; hypothesis discarded by the first Lean root (per rem:P7.S7.R33.formal (1), not re-verified).
- `Formalism.MainNotions.G.split_theorem_with_constants`; STATEMENT-READ; hypothesis discarded by the first Lean root (per rem:P7.S7.R33.formal (1), not re-verified).

## CLOSURE (fourth pass, 9 Dec 2026), run 2

Editor: Claude (Opus 5.5), closing editor, fourth pass, follow-up run (the first run of this pass is the section "CLOSURE (fourth pass, 9 Dec 2026)" above). All Lean text below is pasted by script from the output of `analysis/rhq.py` (`sig` or `src`); nothing is retyped. Grades: PROOF-READ = the proof body was read and the page follows it; STATEMENT-READ = only the statement was read. Kinds as above.

Result of run 2: item (A) of `rem:P7.S7.R33.ledger` (the bound (AT) `eq:P7.S7.R33.AT`, Lean entry point `Formalism.MainNotions.SelectionLemmas.Pf.T.atypical_path_small_weight`, 190 declarations) is written: new lemmas `res:P7.S7.R33.L52` to `res:P7.S7.R33.L55`, inserted between `res:P7.S7.R33.L50` and `res:P7.S7.R33.L51`. Item (A) is removed from the Ledger. Item (B) (three sub-engines of `res:P7.S7.R33.L30`) was not written in this run and stays open.

### Item (A): the bound (AT) -> `res:P7.S7.R33.L52`, `res:P7.S7.R33.L53`, `res:P7.S7.R33.L54`, `res:P7.S7.R33.L55`

Kind: (4) real argument, with routine steps of kind (3) pointed to the formalization.

Structure of the Lean proof (PROOF-READ). `atypical_path_small_weight` translates the path datum (`HypT`, 0-based steps) into the 1-based structure `BranchingDimensions.Letters` (`toL`; `p` replaced by `13`, `bb_i` by `13 bb_i / p` via `toB`, so that `XT 13 La (toB bb p) (i+1) = Xi ... i`, `threshold_letter_eq_Xi`), converts the count of standard index families into Weyl's product with `admB3` (`toL_wt`; on the page `res:P7.S7.R40.L15` (a)), converts the page's typicality into `Letters.Typical` (`typ_of_Typical`, using `tail_positive_eq`, `tail_negative_eq`, `oldest_threshold_eq`), and applies `BranchingDimensions.Top.lemma_t_one`, which is `pathWeightBound_of` applied to seven component statements: `PathEntryBounds`, `PathInterlacingCriterion`, `LogBinomialProperties`, `LogWeylDimensionEstimate`, `LogRankEstimate` (only its first half is used), `PathTailBounds`, `LogBinomialDeficit`.

Correspondence with the page:
- `res:P7.S7.R33.L52` (a), (b): `LogBinomialProperties` (the clauses used: `fT_zero`, `fT_nat`, `fT_concave`, `fT'_lower2`, `fT'_half`, non-negativity of `fT'`) and `fT_add_bounds` (used through the first half of `LogRankEstimate`). The clauses of `LogBinomialProperties` on the derivative (`HasDerivAt`), strict positivity and antitonicity of `fT'`, and the two-sided bound `k'/(y+k') <= fT' k' y <= k'/(y+1)` are not used by any proof on the page and are not printed.
- `res:P7.S7.R33.L52` (c): `LogBinomialDeficit`, all four conjuncts (the coefficient bound, the Abel bound, its non-positivity, the deficit bound).
- `res:P7.S7.R33.L52` (d): `TTyp.bracket`.
- `res:P7.S7.R33.L53`: `LogWeylDimensionEstimate`, both bounds (only positivity and the upper bound are used). For `n = 0` the Lean hypothesis reads `max (la 0) 0 + max (-(la 0)) 0 <= A0` for a junk value `la 0`, which is equivalent to `A0 >= 0`; the page says so.
- `res:P7.S7.R33.L54`: `PathTailBounds` (part (i): both tail bounds at every stage; part (ii): the two deficit-propagation clauses, with the hypothesis `0 <= X` kept as in the Lean). The page's stage `mu^{[s]}` is the Lean `stage mu s` (entries from index `s - n0`, truncated subtraction, length `stLen s = k - (s - n0)`), translated to 0-based steps; `SPos u s`, `SNeg u s` are the page's `Sp_u(s)`, `Sn_u(s)`.
- Generality: `PathTailBounds` (and the other component statements) are stated in the formalization for every well-formed letter structure `Letters` (`Wf`) and every path (`IsPATH`); `res:P7.S7.R33.L54` is printed for the paths of a path datum, the only case used. Its proof uses only `mu^(0) = 0`, the strip inequalities, the sizes `B_s` of the steps `s < n0`, and that the steps `s >= n0` are upward ((D2)), which is what `Wf` and `IsPATH` give.
- `res:P7.S7.R33.L55`: `AtypicalPathSmallWeight` (the statement of `atypical_path_small_weight`); proof = `pathWeightBound_of` (second conjunct) + translation. The page adds that the set is finite (from `res:P7.S7.R33.L50` (a)), so that `ncard` is the cardinality.

Two deviations of route (not of statement), both checked:
1. Step 2 of `res:P7.S7.R33.L55` bounds `max(lambda_0,0) + max(-lambda_{K-1},0)` by `beta <= 2aN` through the tail bound `res:P7.S7.R33.L54` (i) with `u = 0`. The formalization obtains the same inequality from the entry bounds of `PathInterlacingCriterion` (second half: all entries of the last stage lie between `-beNeg` and `bePos`), then `be = bePos + beNeg <= 2aN` (`TTyp.be_le`). The page's route uses only results printed on the page.
2. In `res:P7.S7.R33.L54` (case gamma), the interlacing of consecutive truncated stages at the frame steps `s >= n0` is read off directly from the upward strip inequalities; the formalization takes it from `PathInterlacingCriterion` (`interl_of_path`, used in `frame_step`).

Lean read, PROOF-READ: `Formalism.MainNotions.SelectionLemmas.Pf.T.atypical_path_small_weight`, `Formalism.MainNotions.SelectionLemmas.Pf.T.toL_wt`, `Formalism.MainNotions.SelectionLemmas.Pf.T.typ_of_Typical`, `Formalism.MainNotions.SelectionLemmas.Pf.T.toL_TData`, `Formalism.MainNotions.SelectionLemmas.Pf.T.toL_Hyp` (first 30 lines), `Formalism.MainNotions.SelectionLemmas.Pf.T.toB`, `Formalism.MainNotions.SelectionLemmas.Pf.T.toL`, `Formalism.InvariantFactorPaths.BranchingDimensions.Top.lemma_t_one`, `Formalism.InvariantFactorPaths.BranchingDimensions.pathWeightBound_of` (all 325 lines), `Formalism.InvariantFactorPaths.BranchingDimensions.TTyp.bracket`, `Formalism.InvariantFactorPaths.BranchingDimensions.TTyp.key`, `Formalism.InvariantFactorPaths.BranchingDimensions.TTyp.a_fin`, `Formalism.InvariantFactorPaths.BranchingDimensions.TTyp.lat_shift` (statement and first lines), `Formalism.InvariantFactorPaths.BranchingDimensions.TTyp.ent_sign`, `Formalism.InvariantFactorPaths.BranchingDimensions.TTyp.be_le`, `Formalism.InvariantFactorPaths.BranchingDimensions.TTyp.mem_lat`, `Formalism.InvariantFactorPaths.BranchingDimensions.TTyp.lat_pred`, `Formalism.InvariantFactorPaths.BranchingDimensions.TTyp.tailPos_split`, `Formalism.InvariantFactorPaths.BranchingDimensions.logBinomialDeficit`, `Formalism.InvariantFactorPaths.BranchingDimensions.logRankEstimate`, `Formalism.InvariantFactorPaths.BranchingDimensions.logWeylDimensionEstimate` (assembly read), `Formalism.InvariantFactorPaths.BranchingDimensions.TDim.pos_row`, `Formalism.InvariantFactorPaths.BranchingDimensions.TDim.G_split`, `Formalism.InvariantFactorPaths.BranchingDimensions.TDim.hh_le`, `Formalism.InvariantFactorPaths.BranchingDimensions.TDim.sum_hh_le`, `Formalism.InvariantFactorPaths.BranchingDimensions.TDim.le_sum_hh`, `Formalism.InvariantFactorPaths.BranchingDimensions.TDim.pos_idx`, `Formalism.InvariantFactorPaths.BranchingDimensions.TDim.neg_idx`, `Formalism.InvariantFactorPaths.BranchingDimensions.pathTailBounds`, `Formalism.InvariantFactorPaths.BranchingDimensions.abs_bound`, `Formalism.InvariantFactorPaths.BranchingDimensions.deficit_persists_of_active_inactive_recursion`, `Formalism.InvariantFactorPaths.BranchingDimensions.pos_A`, `Formalism.InvariantFactorPaths.BranchingDimensions.pos_active_zero`, `Formalism.InvariantFactorPaths.BranchingDimensions.pos_I`, `Formalism.InvariantFactorPaths.BranchingDimensions.neg_A`, `Formalism.InvariantFactorPaths.BranchingDimensions.neg_active_zero`, `Formalism.InvariantFactorPaths.BranchingDimensions.neg_I`, `Formalism.InvariantFactorPaths.BranchingDimensions.frame_step`, `Formalism.InvariantFactorPaths.BranchingDimensions.logBinomialProperties`; the definitions of `ResidueClassEstimates/Letters.lean` and `StatementT.lean` (read in full).

Lean read, STATEMENT-READ: `Formalism.MainNotions.SelectionLemmas.admB3`, `Formalism.InvariantFactorPaths.BranchingDimensions.fT_nat`, `Formalism.InvariantFactorPaths.BranchingDimensions.fT_add_bounds`, `Formalism.InvariantFactorPaths.BranchingDimensions.fT_concave`, `Formalism.InvariantFactorPaths.BranchingDimensions.fT'_lower2`, `Formalism.InvariantFactorPaths.BranchingDimensions.fT'_half`, `Formalism.InvariantFactorPaths.BranchingDimensions.abel_tails`, `Formalism.InvariantFactorPaths.BranchingDimensions.TDim.sum_pa_le`, `Formalism.InvariantFactorPaths.BranchingDimensions.TDim.neg_row`, `Formalism.MainNotions.SelectionLemmas.Pf.T.oldest_threshold_eq`, `Formalism.MainNotions.SelectionLemmas.Pf.T.tail_negative_eq`, `Formalism.MainNotions.SelectionLemmas.Pf.T.tail_positive_eq`, `Formalism.MainNotions.SelectionLemmas.Pf.T.threshold_letter_eq_Xi`, `Formalism.InvariantFactorPaths.BranchingDimensions.PathEntryBounds`, `Formalism.InvariantFactorPaths.BranchingDimensions.PathInterlacingCriterion`.

Lean pasted (statements of the entry points and the component statements):
```
[theorem] Formalism.MainNotions.SelectionLemmas.Pf.T.atypical_path_small_weight  (Formalism/SharpRestriction/GrowthBounds/SegmentDegree/TypOfTypical.lean:169-193, dom=190)
   169| theorem atypical_path_small_weight (D : Formalism.BasicNotions.D7) (h3 : admB3 D) : AtypicalPathSmallWeight := by
   170|   intro N n0 r K _ _ LL B od bb a La p H μ hμ hnT
   171|   obtain ⟨dd, hP⟩ := hμ
   172|   obtain ⟨P, rfl⟩ := hP.path
   173|   have hN := H.hN
   174|   have h2N := two_N_lt_K H
   175|   have hn0 := letters_n0_eq (r := r) (K := K) H
   176|   have hd : Dominant (pEnd (tanPart P.mu)) := by
   177|     intro x y hxy
   178|     exact P.dom (Fin.last N) (by rw [Fin.le_def] at hxy ⊢; simp; omega)
   179|   have h := (BranchingDimensions.Top.lemma_t_one (toL r K LL B) a 13 La (toB bb p) (toL_Wf H) (toL_Hyp H) (toL_TData H) P.mu
   180|     (toL_IsPATH H P hP)).2 (fun hT => hnT (typ_of_Typical H P hP hT))
   181|   rw [toL_wt (LL := LL) (B := B) D h3 P.mu hd]
   182|   have hk' : (((toL r K LL B).k' : ℕ) : ℝ) = (K : ℝ) - 2 * (N : ℝ) := by
   183|     show ((K - 2 * N : ℕ) : ℝ) = _
   184|     rw [Nat.cast_sub (by omega)]
   185|     push_cast
   186|     ring
   187|   have hrk : (toL r K LL B).rankAA = rkA r K n0 B := by
   188|     unfold BranchingDimensions.Letters.rankAA
   189|     rw [hn0]
   190|     exact rank_eq_prod_choose LL B n0 (by omega)
   191|   rw [hk', hrk] at h
   192|   exact h
```
```
[theorem] Formalism.InvariantFactorPaths.BranchingDimensions.Top.lemma_t_one  (Formalism/ThetaLogCoordinates/ResidueClassEstimates/FinalT.lean:11-12, dom=138)
    11| theorem lemma_t_one : PathWeightBound :=
    12|   pathWeightBound_of pathEntryBounds pathInterlacingCriterion logBinomialProperties logWeylDimensionEstimate logRankEstimate pathTailBounds logBinomialDeficit
```
```
[def] Formalism.InvariantFactorPaths.BranchingDimensions.PathWeightBound  (Formalism/ThetaLogCoordinates/ResidueClassEstimates/StatementT.lean:118-125, dom=1)
   118| def PathWeightBound : Prop :=
   119|   ∀ (D : Letters) (a : ℝ) (p : ℕ) (La : ℝ) (b : ℕ → ℝ), D.Wf → D.Hyp a p → D.TData p La b →
   120|     ∀ mu : D.Stages, D.IsPATH mu →
   121|       wt mu ≤ Real.exp (9 * (D.Ns : ℝ) ^ 2 * Real.log (1 + 2 * a * D.Ns)) * D.rankAA ∧
   122|       (¬ D.Typical (D.XT p La b) mu →
   123|         wt mu ≤ Real.exp (9 * (D.Ns : ℝ) ^ 2 * Real.log (1 + 2 * a * D.Ns) -
   124|           min (La * D.k' / (16 * D.k)) ((D.k' : ℝ) / 12)) * D.rankAA)
```
```
[def] Formalism.InvariantFactorPaths.BranchingDimensions.LogBinomialProperties  (Formalism/ThetaLogCoordinates/ResidueClassEstimates/StatementT.lean:49-59, dom=1)
    49| def LogBinomialProperties : Prop :=
    50|   ∀ k' : ℕ,
    51|     fT k' 0 = 0 ∧ (∀ y : ℕ, fT k' y = Real.log ((y + k').choose k')) ∧
    52|     (∀ y : ℝ, 0 ≤ y → HasDerivAt (fT k') (fT' k' y) y) ∧
    53|     (∀ y : ℝ, 0 ≤ y → 1 ≤ k' → 0 < fT' k' y) ∧
    54|     (∀ y y' : ℝ, 0 ≤ y → y ≤ y' → fT' k' y' ≤ fT' k' y) ∧
    55|     (∀ y : ℝ, 0 ≤ y → 1 ≤ k' → (k' : ℝ) / (y + k') ≤ fT' k' y ∧ fT' k' y ≤ (k' : ℝ) / (y + 1)) ∧
    56|     (∀ y : ℝ, (k' : ℝ) ≤ y → 1 ≤ k' → (k' : ℝ) / (2 * y) ≤ fT' k' y) ∧
    57|     (∀ y y' : ℝ, (k' : ℝ) ≤ y → 4 * y ≤ y' → fT' k' y' ≤ fT' k' y / 2) ∧
    58|     (∀ x y : ℝ, 0 ≤ x → 0 ≤ y → fT k' x - fT k' y ≤ fT' k' y * (x - y))
```
```
[def] Formalism.InvariantFactorPaths.BranchingDimensions.LogBinomialDeficit  (Formalism/ThetaLogCoordinates/ResidueClassEstimates/StatementT.lean:93-106, dom=1)
    93| def LogBinomialDeficit : Prop :=
    94|   ∀ (k' L : ℕ) (al Bs : ℕ → ℝ), 1 ≤ k' → (∀ l, 0 ≤ al l) →
    95|     (∀ l, l < L → (k' : ℝ) ≤ Bs l) → (∀ l, l + 1 < L → 4 * Bs (l + 1) ≤ Bs l) →
    96|     (∀ u, u < L → (∑ l ∈ Ico u L, al l) - (∑ l ∈ Ico u L, Bs l) ≤ 0) →
    97|     (∀ u, u < L → fT' k' (Bs u) / 2 ≤ fT' k' (Bs u) - (if u = 0 then 0 else fT' k' (Bs (u - 1)))) ∧
    98|     (∑ l ∈ range L, fT k' (al l)) - (∑ l ∈ range L, fT k' (Bs l)) ≤
    99|       ∑ u ∈ range L, (fT' k' (Bs u) - (if u = 0 then 0 else fT' k' (Bs (u - 1)))) *
   100|         ((∑ l ∈ Ico u L, al l) - (∑ l ∈ Ico u L, Bs l)) ∧
   101|     (∑ u ∈ range L, (fT' k' (Bs u) - (if u = 0 then 0 else fT' k' (Bs (u - 1)))) *
   102|         ((∑ l ∈ Ico u L, al l) - (∑ l ∈ Ico u L, Bs l))) ≤ 0 ∧
   103|     ∀ (u₀ : ℕ) (X : ℝ), u₀ < L → 0 ≤ X → (∑ l ∈ Ico u₀ L, al l) - (∑ l ∈ Ico u₀ L, Bs l) ≤ -X →
   104|       (∑ l ∈ range L, fT k' (al l)) - (∑ l ∈ range L, fT k' (Bs l)) ≤ -(X * fT' k' (Bs u₀) / 2) ∧
   105|       -(X * fT' k' (Bs u₀) / 2) ≤ -(X * k' / (4 * Bs u₀))
```
```
[def] Formalism.InvariantFactorPaths.BranchingDimensions.LogWeylDimensionEstimate  (Formalism/ThetaLogCoordinates/ResidueClassEstimates/StatementT.lean:60-71, dom=1)
    60| def LogWeylDimensionEstimate : Prop :=
    61|   ∀ (r K Ns n : ℕ) (la : ℕ → ℤ) (A0 : ℝ), 2 * Ns ≤ K → K ≤ n → n ≤ r + K → Dom n la →
    62|     ((range n).filter fun m => 0 < la m).card ≤ Ns → ((range n).filter fun m => la m < 0).card ≤ Ns →
    63|     ((max (la 0) 0 + max (-(la (n - 1))) 0 : ℤ) : ℝ) ≤ A0 →
    64|     0 < weylDim n la ∧
    65|     -(2 * (Ns : ℝ) ^ 2 * Real.log (1 + A0)) ≤
    66|       Real.log (weylDim n la) - (∑ m ∈ range n, fT (K - 2 * Ns) ((max (la m) 0 : ℤ) : ℝ)) -
    67|         (∑ m ∈ range n, fT (K - 2 * Ns) ((max (-(la m)) 0 : ℤ) : ℝ)) ∧
    68|     Real.log (weylDim n la) - (∑ m ∈ range n, fT (K - 2 * Ns) ((max (la m) 0 : ℤ) : ℝ)) -
    69|         (∑ m ∈ range n, fT (K - 2 * Ns) ((max (-(la m)) 0 : ℤ) : ℝ)) ≤
    70|       (2 * (Ns : ℝ) * r + 8 * (Ns : ℝ) ^ 2) * Real.log (1 + A0)
```
```
[def] Formalism.InvariantFactorPaths.BranchingDimensions.LogRankEstimate  (Formalism/ThetaLogCoordinates/ResidueClassEstimates/StatementT.lean:72-77, dom=1)
    72| def LogRankEstimate : Prop :=
    73|   ∀ (D : Letters) (A0 : ℝ), 0 ≤ A0 → 1 ≤ D.r → D.r ≤ D.Ns → 2 * D.Ns ≤ D.K → (∀ i, 1 ≤ i → i ≤ D.n0 → (D.B i : ℝ) ≤ A0) →
    74|     0 ≤ Real.log (D.rankAA : ℝ) - ∑ i ∈ Icc 1 D.n0, fT D.k' (D.B i) ∧
    75|     Real.log (D.rankAA : ℝ) - ∑ i ∈ Icc 1 D.n0, fT D.k' (D.B i) ≤
    76|       (D.Ns : ℝ) * ((D.r : ℝ) + 2 * D.Ns) * Real.log (1 + A0)
```
```
[def] Formalism.InvariantFactorPaths.BranchingDimensions.PathTailBounds  (Formalism/ThetaLogCoordinates/ResidueClassEstimates/StatementT.lean:78-92, dom=1)
    78| def PathTailBounds : Prop :=
    79|   ∀ (D : Letters) (mu : D.Stages), D.Wf → D.IsPATH mu →
    80|     (∀ i u, i ≤ D.Ns → tailPos (D.stLen i) (stage mu i) u ≤ (D.SPos u i : ℤ) ∧
    81|       tailNeg (D.stLen i) (stage mu i) u ≤ (D.SNeg u i : ℤ)) ∧
    82|     (∀ (i₀ u : ℕ) (X : ℝ), i₀ ≤ D.Ns → 0 ≤ X →
    83|       ((tailPos (D.stLen i₀) (stage mu i₀) u : ℤ) : ℝ) ≤ (D.SPos u i₀ : ℝ) - X →
    84|       ((tailPos (D.stLen D.Ns) (stage mu D.Ns)
    85|         (u + ((Icc (i₀ + 1) D.n0).filter fun l => D.vec l = true).card) : ℤ) : ℝ) ≤
    86|         (D.SPos (u + ((Icc (i₀ + 1) D.n0).filter fun l => D.vec l = true).card) D.n0 : ℝ) - X) ∧
    87|     (∀ (i₀ u : ℕ) (X : ℝ), i₀ ≤ D.Ns → 0 ≤ X →
    88|       ((tailNeg (D.stLen i₀) (stage mu i₀) u : ℤ) : ℝ) ≤ (D.SNeg u i₀ : ℝ) - X →
    89|       ((tailNeg (D.stLen D.Ns) (stage mu D.Ns)
    90|         (u + ((Icc (i₀ + 1) D.n0).filter fun l => D.vec l = false).card) : ℤ) : ℝ) ≤
    91|         (D.SNeg (u + ((Icc (i₀ + 1) D.n0).filter fun l => D.vec l = false).card) D.n0 : ℝ) - X)
```
```
[lemma] Formalism.InvariantFactorPaths.BranchingDimensions.TTyp.bracket  (Formalism/ThetaLogCoordinates/ResidueClassEstimates/VandermondeRankEstimates/AtypicalWeightBoundOf.lean:160-286, dom=2)
   160| lemma bracket (h31 : LogBinomialProperties) (h34 : LogBinomialDeficit) (k' K : ℕ) (la : ℕ → ℤ) (lst : List ℕ) (hk : 1 ≤ k')
   161|     (h1 : ∀ l, l < lst.length → k' ≤ lst.getD l 0)
   162|     (h2 : ∀ l, l + 1 < lst.length → 4 * lst.getD (l + 1) 0 ≤ lst.getD l 0)
   163|     (h3 : ∀ u, tailPos K la u ≤ ((lst.drop u).sum : ℕ)) :
   164|     (∑ m ∈ range K, fT k' ((max (la m) 0 : ℤ) : ℝ)) -
   165|       (∑ l ∈ range lst.length, fT k' ((lst.getD l 0 : ℕ) : ℝ)) ≤ 0 ∧
   166|     ∀ (u₀ : ℕ) (X : ℝ), 0 < X → ((tailPos K la u₀ : ℤ) : ℝ) ≤ (((lst.drop u₀).sum : ℕ) : ℝ) - X →
   167|       u₀ < lst.length ∧
   168|       (∑ m ∈ range K, fT k' ((max (la m) 0 : ℤ) : ℝ)) -
   169|         (∑ l ∈ range lst.length, fT k' ((lst.getD l 0 : ℕ) : ℝ)) ≤
   170|           -(X * k' / (4 * ((lst.getD u₀ 0 : ℕ) : ℝ)))
        (declaration spans 126 lines)
```
```
[lemma] Formalism.InvariantFactorPaths.BranchingDimensions.TTyp.key  (Formalism/ThetaLogCoordinates/ResidueClassEstimates/VandermondeRankEstimates/AtypicalWeightBoundOf.lean:313-337, dom=4)
   313| lemma key (h31 : LogBinomialProperties) (h34 : LogBinomialDeficit) (k' K : ℕ) (la : ℕ → ℤ) (q : ℕ → Bool) (B : ℕ → ℕ) (n0 : ℕ)
   314|     (hk : 1 ≤ k')
   315|     (h1 : ∀ l, l < (lat q B n0).length → k' ≤ (lat q B n0).getD l 0)
   316|     (h2 : ∀ l, l + 1 < (lat q B n0).length → 4 * (lat q B n0).getD (l + 1) 0 ≤ (lat q B n0).getD l 0)
   317|     (h3 : ∀ u, tailPos K la u ≤ (((lat q B n0).drop u).sum : ℕ))
   318|     (i₀ u : ℕ) (X : ℝ) (hX : 0 < X)
   319|     (hd : ((tailPos K la (u + ((Icc (i₀ + 1) n0).filter (fun l => q l = true)).card) : ℤ) : ℝ) ≤
   320|       ((((lat q B n0).drop (u + ((Icc (i₀ + 1) n0).filter (fun l => q l = true)).card)).sum : ℕ) : ℝ)
   321|         - X) :
   322|     u < (lat q B (min i₀ n0)).length ∧
   323|     (∑ m ∈ range K, fT k' ((max (la m) 0 : ℤ) : ℝ)) -
   324|       (∑ l ∈ range (lat q B n0).length, fT k' (((lat q B n0).getD l 0 : ℕ) : ℝ)) ≤
   325|         -(X * k' / (4 * (((lat q B (min i₀ n0)).getD u 0 : ℕ) : ℝ)))
        (declaration spans 24 lines)
```
```
[lemma] Formalism.InvariantFactorPaths.BranchingDimensions.TTyp.lat_shift  (Formalism/ThetaLogCoordinates/ResidueClassEstimates/VandermondeRankEstimates/AtypicalWeightBoundOf.lean:150-159, dom=3)
   150| lemma lat_shift (q : ℕ → Bool) (B : ℕ → ℕ) {i n : ℕ} (h : i ≤ n) :
   151|     (∀ u, (lat q B n).getD (u + ((Icc (i + 1) n).filter (fun l => q l = true)).card) 0 =
   152|       (lat q B i).getD u 0) ∧
   153|     (lat q B n).length = ((Icc (i + 1) n).filter (fun l => q l = true)).card + (lat q B i).length
        (declaration spans 9 lines)
```
```
[lemma] Formalism.InvariantFactorPaths.BranchingDimensions.TTyp.a_fin  (Formalism/ThetaLogCoordinates/ResidueClassEstimates/VandermondeRankEstimates/AtypicalWeightBoundOf.lean:338-345, dom=2)
   338| lemma a_fin {La b p k k' g : ℝ} (hLa : 0 < La) (hp : 0 < p) (hk : 0 < k) (hk' : 0 ≤ k')
   339|     (hg0 : 0 < g) (hg : g ≤ 4 * b / p) : La * k' / (16 * k) ≤ (La * b / (p * k)) * k' / (4 * g) := by
   340|   have hpos : 0 ≤ La * k' / (4 * k) := div_nonneg (mul_nonneg hLa.le hk') (by linarith)
   341|   refine _root_.Formalism.InvariantFactorPaths.BranchingDimensions.le_div_of_mul_le_of_pos' (by linarith) ?_
   342|   calc La * k' / (16 * k) * (4 * g) = La * k' / (4 * k) * g := by ring
   343|     _ ≤ La * k' / (4 * k) * (4 * b / p) := mul_le_mul_of_nonneg_left hg hpos
   344|     _ = La * b / (p * k) * k' := by ring
```
```
[def] Formalism.MainNotions.SelectionLemmas.admB3  (Formalism/SharpRestriction/GrowthBounds/ValuationLowestDegreeRename.lean:84-89, dom=1)
    84| def admB3 (_D : Formalism.BasicNotions.D7) : Prop :=
    85|   ∀ (n N : ℕ) (mu : Fin (N + 1) → Fin n → ℤ), Dominant (pEnd mu) →
    86|     ((Nat.card {I : ℤ → Finset (Fin n) // IsSt mu I} : ℕ) : ℚ) = ∏ i : Fin n, ∏ j : Fin n,
    87|       if i < j then (((pEnd mu i : ℤ) : ℚ) - ((pEnd mu j : ℤ) : ℚ) + ((j : ℕ) : ℚ) - ((i : ℕ) : ℚ)) /
    88|         (((j : ℕ) : ℚ) - ((i : ℕ) : ℚ)) else 1
```
```
[theorem] Formalism.MainNotions.SelectionLemmas.Pf.T.oldest_threshold_eq  (Formalism/SharpRestriction/GrowthBounds/SegmentDegree/TypOfTypical.lean:90-119, dom=4)
    90| theorem oldest_threshold_eq (H : HypT N n0 r K LL B od bb a La p) (i : Fin N) (hi : r ≤ i.val) :
    91|     (toL r K LL B).Bo (i.val + 1) = B (od i)
        (declaration spans 29 lines)
```
```
[def] Formalism.MainNotions.SelectionLemmas.Pf.T.toB  (Formalism/SharpRestriction/GrowthBounds/SegmentDegree/CountFromEqFilterLength.lean:235-237, dom=1)
   235| def toB (bb : Fin N → ℝ) (p : ℕ) : ℕ → ℝ := fun i =>
   236|   if h : 1 ≤ i ∧ i ≤ N then 13 * bb ⟨i - 1, by omega⟩ / (p : ℝ) else 1
```

Action: wrote `res:P7.S7.R33.L52` (log-binomial function; Abel-summation inequality; majorization by a 4-lacunary sequence), `res:P7.S7.R33.L53` (logarithm of Weyl's product against the log-binomial sums of the positive and negative parts), `res:P7.S7.R33.L54` (tail bounds along a path and propagation of a deficit), `res:P7.S7.R33.L55` (the bound (AT) for every path datum; the three cases (T1), (T2), (T3) give a loss of at least `La (K-2N)/(16k)`, `La (K-2N)/(16k)`, `(K-2N)/12`). `res:P7.S7.R33.L51` (b) is now unconditional (its hypothesis "if (AT) holds" is removed; its proof cites `res:P7.S7.R33.L55`); this is the form of `good_path_weight`. `res:P7.S7.R33.L50` (d) is unchanged (a conditional statement, now with its hypothesis supplied by `res:P7.S7.R33.L55`).

### Sentences that leaned on item (A), rewritten in run 2

- Status paragraph of `res:P7.S7.R33.L23`: one input left (upstream); the bound (AT) is `res:P7.S7.R33.L55`. Proof header "given these two inputs" -> "given this input"; "They are the first input" -> "They are the upstream input"; last sentence of the proof of (ii): property (4) "uses `res:P7.S7.R33.L55`".
- Proof of `res:P7.S7.R33.L7`, paragraph "The proof uses": `res:P7.S7.R33.L14` now depends only on the tool conclusions (through `res:P7.S7.R33.L23`); only `res:P7.S7.R33.L21` depends on the open items of `res:P7.S7.R33.L30`.
- `rem:P7.S7.R33.formal` (1): the open items recorded in the Ledger are now those of `res:P7.S7.R33.L30` only.
- `rem:P7.S7.R33.ledger`: item (A) removed, header rewritten; item (B) unchanged.

### Item (B): still open (run 2)

Kind (5). Not written in this run. Scoped only: `Formalism.MainNotions.PairMembershipBlocks.restMEM_of_last` (386 declarations) is `memCondition_of_theoremII` applied to `lemma5a_of_monomial` (through `rest5aMono_of_cut` with `restT` 47, `restN` 45, `restTh` 7, `restSP` 4) and to `restWord_of_steps` (83) with `opSteps_of` (114), under the hypotheses `NoOpStep`, `RestPl` and `RestArithStep`; `memCondition_of_theoremII` and the statements `Lemma5aAt`, `WordConditionAt`, `Lemma5aTheoremII`, `RestWord` were read (PROOF-READ for `memAt_of_wordConditionAt` and `memCondition_of_theoremII`: membership is linear, so it suffices to check it on the generators `symP ... (B b)` (Lemma 5a) and to show that applying an operator word moves membership from the window `(0, 1/8)` to `(1/8, 3/8)`). Nothing of this is on the page.
```
[theorem] Formalism.MainNotions.PairMembershipBlocks.restMEM_of_last  (Formalism/SharpRestriction/GrowthBounds/PlaneCoefficients.lean:34-41, dom=386)
    34| theorem restMEM_of_last (hNO : NoOpStep) (hPl : RestPl)
    35|     (hAr : ∃ C₁ : ℝ, 0 < C₁ ∧ ∀ C : ℝ, C₁ ≤ C → ∀ CLa : ℝ, RestArithStep C CLa)
    36|     (D : Formalism.BasicNotions.D7) (CLa Ck Crk Cdeg : ℝ) : RestMEM D CLa Ck Crk Cdeg :=
    37|   memCondition_of_theoremII D CLa Ck Crk Cdeg
    38|     (lemma5a_of_monomial D CLa Ck Crk Cdeg
    39|       (rest5aMono_of_cut restT (restN D) restTh hPl restSP hAr D CLa Ck Crk Cdeg))
    40|     (restWord_of_steps (opSteps_of hNO) D CLa Ck Crk Cdeg)
```

## DELEGATED TO THE FORMALIZATION (fourth pass, run 2)

Each line: declaration; grade; why the step is routine.

- `Formalism.InvariantFactorPaths.BranchingDimensions.fT_nat`; STATEMENT-READ; product formula for a binomial coefficient.
- `Formalism.InvariantFactorPaths.BranchingDimensions.fT_add_bounds`; STATEMENT-READ; the added terms lie in `[0, log(1+y)]`.
- `Formalism.InvariantFactorPaths.BranchingDimensions.fT_concave`; STATEMENT-READ; `log s <= s - 1` term by term.
- `Formalism.InvariantFactorPaths.BranchingDimensions.fT'_lower2`; STATEMENT-READ; term-by-term bound `1/(y+j) >= 1/(2y)`.
- `Formalism.InvariantFactorPaths.BranchingDimensions.fT'_half`; STATEMENT-READ; term-by-term bound `1/(y'+j) <= 1/(2(y+j))`.
- `Formalism.InvariantFactorPaths.BranchingDimensions.abel_tails`; STATEMENT-READ; summation by parts.
- `Formalism.InvariantFactorPaths.BranchingDimensions.logBinomialDeficit`; PROOF-READ; the argument is printed; pointer for the assembly.
- `Formalism.InvariantFactorPaths.BranchingDimensions.TTyp.bracket`; PROOF-READ; the reduction (padding by zeros) is printed; pointer for the bookkeeping.
- `Formalism.InvariantFactorPaths.BranchingDimensions.TDim.sum_pa_le`; STATEMENT-READ; counts the pairs of non-zero entries.
- `Formalism.InvariantFactorPaths.BranchingDimensions.TDim.pos_row`; PROOF-READ; the counting of missing and extra differences is printed.
- `Formalism.InvariantFactorPaths.BranchingDimensions.TDim.neg_row`; STATEMENT-READ; mirror image of `pos_row`.
- `Formalism.InvariantFactorPaths.BranchingDimensions.logWeylDimensionEstimate`; PROOF-READ; assembly of the three groups of pairs, printed.
- `Formalism.InvariantFactorPaths.BranchingDimensions.abs_bound`; PROOF-READ; the induction is printed.
- `Formalism.InvariantFactorPaths.BranchingDimensions.pos_A`, `pos_active_zero`, `pos_I`, `neg_A`, `neg_active_zero`, `neg_I`, `frame_step`; PROOF-READ; the one-step comparisons (cases alpha, beta, gamma), printed.
- `Formalism.InvariantFactorPaths.BranchingDimensions.deficit_persists_of_active_inactive_recursion`; PROOF-READ; the induction is printed.
- `Formalism.MainNotions.SelectionLemmas.Pf.T.toL_Hyp`, `toL_TData`, `typ_of_Typical`; PROOF-READ (`toL_Hyp` in part); translation of the path datum into the shifted indexing.
- `Formalism.MainNotions.SelectionLemmas.Pf.T.toL_wt`; PROOF-READ; count of index families = Weyl's product, from `admB3` (on the page `res:P7.S7.R40.L15` (a)).
- `Formalism.MainNotions.SelectionLemmas.Pf.T.tail_negative_eq`; STATEMENT-READ; the dropped entries of a stage equal `beta >= 0`.
- `Formalism.MainNotions.SelectionLemmas.Pf.T.oldest_threshold_eq`; STATEMENT-READ; position of `B_{od(i)}` in the list of upward sizes, derived on the page from (D2), (D4).
- `Formalism.InvariantFactorPaths.BranchingDimensions.TTyp.lat_shift`; PROOF-READ (statement and first lines); the list of upward sizes up to `n0` is the list up to `s` preceded by the later ones.
- `Formalism.InvariantFactorPaths.BranchingDimensions.TTyp.key`, `TTyp.a_fin`; PROOF-READ; combination of the deficit bound with `lat_shift`, and the numerical inequality `La k'/(16k) <= Xi k'/(4g)`.
- `Formalism.InvariantFactorPaths.BranchingDimensions.pathWeightBound_of`, `Formalism.MainNotions.SelectionLemmas.Pf.T.atypical_path_small_weight`; PROOF-READ; the assembly, printed.

## REFEREE 4

Independent referee 1 of 2, 9 Dec 2026. Scope: `res:P7.S7.R33.L33`--`L45` and the proofs of `L26`, `L27`, `L20`, `L32`; the Ledger remark `rem:P7.S7.R33.ledger` (inherited item). Statements were audited blind (sig/src of the Lean root and of the structures it uses, notes taken before the printed statement was compared). All Lean below was read with `rhq.py sig/src/file` or `rhx.py deps/users`; nothing is quoted from earlier reports. Report: `reviews/closure/P7_S7_f.referee4.md`. Build `P7_S7_f_ref4`: 105 pages, 0 undefined control sequences, 0 multiply defined labels, every `\cref` target in the file or in `label_index.tsv`; all 207 Lean names in the `\Lean`/`\LeanRef` of the 17 results exist in the lookup database.

### res:P7.S7.R33.L33 -- EXACT; proof SOUND
- `Formalism.MainNotions.SelectionLemmas.Pf.RestDeg`; STATEMENT-READ. `restDeg`, `gen_bound`; PROOF-READ (span induction; label part via `label_bound`, segment part via `seg_bound`, `sum_card_nonW`).
- `Pf.Dat`, `Pf.Dat.Hyp` (all 16 fields), `Dat.k`, `Dat.La`, `Dat.Bo`, `Dat.sg`, `Dat.mg`, `Dat.th`, `Dat.o`, `Dat.d`, `Dat.XXs`, `Dat.gen`, `Dat.NN`; STATEMENT-READ. Field by field against (ii): `NsK : Ns + r <= K` is `N_o + rho <= k - rho`; `twist` is `p^{e_gamma(y)} <= Q` on `A_gamma` (`Frames.dist j x = (z_j - x).toNat`); `d t = deg t - E' t` (truncated) is `d_E`; `o j x` is `chi_gamma` with `epsilon_y`; `Bo` uses `deg` (= `d_0`) at `oldest j x` (= `y^flat`, `Frames.oldest`: index `len - r` of the sorted even letters below `x`).
- `G.vsDeg`; STATEMENT-READ (normal degree as defined before `res:P7.S7.R33.L9`).
- `G.rational_planes_count`, `SelectionLemmas.ColumnFamilyClosure`, `G.gauss_binomial_ge`; PROOF-READ ((i) by the q-Pascal identity, as printed).
- Proof checked line by line (a >= 1; old letters non-normal; partition of the new letters; label bound).

### res:P7.S7.R33.L34 -- EXACT (a correct conditional form); proof SOUND, three minor repairs
- `Pf.RestRank`, `Pf.restRank_of`; PROOF-READ. `Pf.RestCount`, `Pf.restCount_of`; PROOF-READ. `Pf.RestLam`, `Pf.restLam_of`, `Pf.restLam_of_rests` (first 50 lines), `Pf.RestLamA`, `Pf.restLamA_of`; PROOF-READ. `Pf.RestLamDeg`, `Pf.RestLamInj`; STATEMENT-READ; `Pf.restLamDeg` (first 60 lines); PROOF-READ. `Pf.RestSeg`, `Pf.RestPad`, `Pf.RestSum`, `Pf.GeneratorModuloUniformiser`, `Pf.DiscriminantNonzeroModUniformiser`, `Pf.RestMem`, `Pf.RestInd`, `Pf.RestFin`, `Pf.GoodPathWeight`, `Pf.RestMon`; STATEMENT-READ. `Pf.restSeg_of`; PROOF-READ. Signatures of `restPad` (1088), `restLamInj`, `restLamDeg` (1088), `restMon` (1088), `restMon_of`, `discriminant_nonzero_mod_uniformiser`, `residue_class_count`, `tau_degree_on_path_bound`, `beta_ratio_bound` (1088); STATEMENT-READ.
- Definitions read in full: `Coarse.lean` lines 1-127 (`toLate`, `row`, `detPl`, `DlSeg`, `Dl`, `Et`, `a'`, `Rj`, `Qc`, `m0`, `phc`, `IsCLabel`, `resSet`, `segDegSet`, `Bw`, `thc`, `oc`, `Mj`, `lamGen`, `LamBar`), `RestCountOf.lean` lines 1-80 (`Pz`, `laSet`, `LA`, `nz`, `EE`, `eZ`, `bfam`, `setTau`, `AdmLL`, `segBound`, `SegOK`), `GoodPathWeight.lean` lines 1-120 (`restr`, `Bdeg`, `beS`, `IsPATH`, `IsGood`, `Tset`, `Idx`, `Dw`, `famEl`, `BOK`), `G.UniformizedDVR`, `Frames.LLset`, `segN`, `segE`, `segLL`. Every coarse object of the bullet list matches (`LLset` is `M_gamma`; `toLate` the new letters; `setTau` differs from the printed `b^{(e)}` only at non-letters between frame letters, irrelevant since `G_gamma` depends only on `b^new`).
- Difference recorded (not a deviation): the printed lemma assumes only "DVR with uniformiser dividing p" while `UniformizedDVR` also has `p != 0` and completeness; those are used in the formalization only to obtain saturation (`NestedTypeBound`) and properties (1)-(5), which the printed (c), (d) take as hypotheses; (a), (b) and the assembly are valid over any DVR. Correct as printed.
- Repairs (minor): (a) the distinctness count said "at least rho even letters"; corrected to "at least rho-1 ... at most rho-2" (the original count fails when the smaller letter is itself of a frame class; the conclusion stands). (c) the multidegree claim omitted that the truncated subtraction in `b_{lambda,e,gamma}` at old letters is exact; added `n_lambda(gamma-1,z_{gamma-1,i}) > a'/P_{gamma-1} - k >= (36/5) Y k^2 N_o Q_{gamma-1} - k >= rho Q_{gamma-1} > e_{gamma-1,i}` from `res:P7.S7.R33.L44` (N3), (N6) (this is what `restLamDeg` checks through `restLamGeo`). (d) Step 3 used `G_gamma(b^{(e)}) = |I_gamma(...)|` without saying it is finite (else 0 by the convention); added the reason (`T_gamma` unchanged under `b -> b^{(e)}`, finite by (4); `w < Q_gamma`).
- Not repaired (minor): the letter `rho` denotes both `rho_gamma(y)` and the residue tuple in (5).

### res:P7.S7.R33.L35 -- EXACT (in the paper's unramified quadratic setting); proof SOUND
- `G.WittFrameLocaliserOrders.localiser_vanishing_off_plane`, `localiser_vanishing_of_distinct_planes`, `localiser_expansion_lemma`; STATEMENT-READ. `SourceCleaning.Conclusion1`, `Conclusion2`; STATEMENT-READ. `SourceCleaning.lean` lines 1-175 (`LLT`, `IsNormal`, `IsT`, `normDeg`, `InT`, `OnTops`, `zF`, `Qj`, `evensBefore`, `Arow`, `subst`, `ordGe`, `xg`, `yg`, `twRow`, `minorI`, `Ifirst`, `Del`, `II`, `Rloc`, `alpha`, `R0`, `Dtop`, `DtopProd`, `OHyp`, `TwistBound`, `Term`, `IsKey`, `CommonHypotheses`); STATEMENT-READ. `G.InWj`, `G.InWjRg`, `G.ratPlane`; STATEMENT-READ. The Lean O is an abstract DVR with a `W(F_{p^{n'}})`-algebra structure, `w^2 = p`, finite and injective; the paper's setting is an instance.
- Proof recomputed: plane argument for `H`; Frobenius reduction; Cramer replacement; telescoping `sum p^{z_gamma - s_0}(q_gamma - 1) = p^{z_0 - s_0}(p^{n'} - 1)`; expansion over subsets `T` with the exponents `w_gamma - |T|(q_gamma-1) >= w_gamma - e_T`.

### res:P7.S7.R33.L36 -- EXACT (stronger form, proved); proof SOUND
- `keys_vanish_modulo_uniformiser` (= `keys_of_explicit_minors D first_key_plane_order`), `SourceCleaning.PointsLemma`, `IsKey`, `TwistBound`, `Arow`; STATEMENT-READ. The page proves more than the formal conclusion (a single key for even `s`; `rho` key products for odd `s`). Both cases recomputed (bordered determinant mod `w`; contraction `(H H^{-1})_{a',a} = 0`; adjugate identity).

### res:P7.S7.R33.L37 -- EXACT; proof SOUND
- `G.symbolGeneratorData.core`; PROOF-READ. `SourceCleaning.Realisable`, `symbolGeneratorData.Sy`, `SyS`, `Ctx`, `Ctx.SyS`, `Ctx.fixedSymbolFactor`, `WittFrameLocaliserOrders.bc_agen`; STATEMENT-READ. `clean_symbol_order` (signature and first lines); PROOF-READ. `SourceCleaning.Conclusion4`; STATEMENT-READ.
- Steps 1-4 recomputed: level bookkeeping `ell' = ell + e'`, the budgets `mu' = mu - (2Q+1)e'`, `lambda' = lambda - e'`, the initial spare bounds `(2Q+3)c' >= (2Q+1)(c'-1)`, the multidegree projection.

### res:P7.S7.R33.L38 -- EXACT (hypothesis `N_1 + rho <= k - rho` weaker than the `Ctx` field `N_1 + 2r <= K`, and only it is used); proof SOUND
- `symbolGeneratorData.generator_pair_conditions_of_admitted` (first 30 lines), `generator_path_homogeneous_holds`; PROOF-READ. `GeneratorSpanInclusion`, `GeneratorImageIsSymbol`, `MGen0`, `PGen`, `CondM`; STATEMENT-READ. `Pf14.seg_SyS`; PROOF-READ (this is the printed statement: `x in XX'(mg,th,o)`, `mg >= 0` gives `phSeg x in SyS`). Text of (Adm7), (Adm8), (Adm11) in `P7_S7_e.tex` read. The four `untopD/unbotD` replacements match `thA`, `MA`, `thG`, `MG`.

### res:P7.S7.R33.L39 -- EXACT; proof SOUND
- `TestSideWords.operator_weight_bound_holds`, `operator_words_bound`, `TestSideCounting.OpBound`; STATEMENT-READ. Steps 1-4 recomputed (symbol identities; Taylor formula for `R_{i0,b}`; divisibility by `t` via `chi`, `psi`; weight cancellation; induction for `t^{d-c'} Bihom_{c'}`).

### res:P7.S7.R33.L40 -- EXACT; proof SOUND
- `TestSideWords.onePos_of_OB`, `TestSideCounting.OnePos`; STATEMENT-READ. The row rule `R_{a,b}(xi_c) = delta_{ab} xi_c - delta_{ac} xi_b` and the commutator identity recomputed.

### res:P7.S7.R33.L41 -- EXACT; proof SOUND, two minor repairs
- `TestSideCounting.one_sided_lemma4_of_admitted_lemmas`; PROOF-READ. `OneSidedLemma4`, `SourceCleaning.HypII`; STATEMENT-READ. `restDivMU` (first 30 lines), `Pf14.hypII_at` (first 40 lines), `numeric_symbol_bound_real`, `cleaning_of_admitted`; PROOF-READ. The case split on `FieldMultidegreeDivisibility` makes it the sixth hypothesis, as printed.
- Numerics of Step 1 recomputed (`B' <= rho/80`; `m_star <= sl <= rho/100`, using (H12) with `C >= 7`). Step 2 division budget `|A_gamma| m_1 + m_2 <= m_star` and Step 3 power splitting checked.
- Repairs (minor): "using `C_sz = 465 >= 7` and (H12)" replaced by "using (H12) with `C >= 5C_0+3 >= 7`" (the constant in (H12) is `C`); the margin after the divisions is stated for `lo_{<y}` (even `y`) and `lo_{<=y}` (odd `y`), with its origin `>= m_star` from (X1).

### res:P7.S7.R33.L26 -- proof SOUND
- `TestSideWords.tensor_operators_holds`, `TestSideCounting.TenOp`, `tensor_operators_of_one_position`, `onePos_of_OB`; STATEMENT-READ. Reduction to pure tensors, position-wise application of `L40` with `c(s) = 0` off `T`, factorisation of the Fock pairing: checked.

### res:P7.S7.R33.L27 -- proof SOUND (one minor remark)
- Change since 2 Dec: an en dash only. `Formalism.L2.G.Model.test_side_explicit_identification`; PROOF-READ (Psi from `ten_sideX` with `hform`, `kap1 = sum expN`). `P7_S7_e.tex` `res:P7.S7.R40.L18` statement and proof Steps 1-3 read: the identity `Psi^{-1}(v)(v') = c <v',v>_Fock` is the construction `Psi(prod gamma_s) = prod beta_s^{-1} gamma_s` of Step 2 with `B` the Fock form. Minor: (ii) cites the construction inside that proof rather than a statement.

### res:P7.S7.R33.L20 -- proof SOUND
- New proof = `L28` (ii) + `L29` (with `L26`). `L28`, `L29` statements read; `C >= 2` and `D_Lambda = kappa_1(lambda_top) + kappa_1(lambda_1) <= 4|T|k^2 log_p a_*` match.

### res:P7.S7.R33.L32 -- proof SOUND (conditional on `L30`, `L31` as stated; one minor remark)
- Change since 2 Dec: en dashes only. `TestSideCounting.FD_edge` (dom 2; via `sandwich`, `dualM`, `HLe_iff`), `FD_HL`, `pair_formula`, `int_pair`; STATEMENT-READ (FD_edge PROOF-READ). Minor: (a)-(c) are a sketch whose content is the invariance of the Fock form under `g -> g^{-T}` and `int_pair`. Arithmetic `2(D_F+1) < c_star` checked.

### res:P7.S7.R33.L42 -- EXACT; proof SOUND
- `G.Joints.valuation_transport_of_lemma`, `StandardMonomialSpace.valuation_transport_of_lemma`; PROOF-READ. `SelectionLemmas.admB2`, `TypeDecompositionsCommute`, `CovariantDegrees.ValuationsAdditive`, `G.twistSub`, `G.valS`, `G.lam1S`, `CovariantDegrees.A3at`, `DefiniteRankOne`; STATEMENT-READ. `standard_polynomial_mem_bounds`; PROOF-READ. `coord_clauses`, `sDegs_det`; STATEMENT-READ. Sign `+` is `vec = true` (twist `(t^{+1})_{b,c}`), as in `res:P7.S7.R33.L12` (b). Text of (Adm4), (Adm6) in `P7_S7_e.tex` read: (a) uses exactly the four relations of (Adm4) (i).

### res:P7.S7.R33.L43 -- EXACT; proof SOUND
- `G.Joints.space_statement_of_lemmas`, `SelectionLemmas.NestedTypeBound` (six clauses), `segPairs`, `segPairsAll`, `CovariantDegrees.HyperplaneRank` (= (Adm15)), `DefiniteRankOne` (= (Adm6)), `RotatedSumBound` (= (Adm7)), `ConclusionB3` (= (Adm9)), `XXZ`, `Saturated`, `jointType`, `CondC`; STATEMENT-READ. `segPairs_iff` (first 30 lines); PROOF-READ. Clause by clause the printed (i)-(vi) are the six clauses; `P_gamma(m,theta,chi)` is `segPairs`. Proof Steps 1-2 and (i)-(vi) checked, including (iv) via (Adm7), (Adm9) (iii).

### res:P7.S7.R33.L44 -- EXACT (stronger: `C_k >= 32` where the formal lemmas assume 1088; proved on the page); proof SOUND
- Signatures of `basics`, `thirty_two_Y_le_a`, `a_ge`, `Tj_ge`, `pow_Rj_le`, `lt_pow_Rj`, `power_exceeds_max_multiplicity`, `l42b`, `Et_le`, `top_occurs_in_at_most_two_segments`, `top_count_lower_bounds_of_occurrence`, `sum_aP`, `sum_kP`, `m0_le_Bw_of_isW`, `threshold_power_bound_of_counts`, `order_numeric_bound_of_oldest`, `sum_PzQc`, `sum_prodQ`; STATEMENT-READ. (N1)-(N6) recomputed from the hypotheses of `L33` (ii) with `C_k >= 32`.

### res:P7.S7.R33.L45 -- EXACT; proof SOUND
- `Pf.restMem_of` (`RestMem 1088` from `AdmB`), `Pf.RestMem`, `Pf.restMem_of_rests`; STATEMENT-READ. `Pf.plHyp_of` (first 60 lines); PROOF-READ. Steps 0-3 checked (non-negativity via interlacing and `M <= K`; `nu^{(M)} = (beta,...,beta)` and `I_can(nu)` from the definition in `res:P7.S7.R40.D1`; degrees; (X1), (X2)). The page uses only (Adm4) (i), (Adm6), (Adm7), as stated.

### Ledger (`rem:P7.S7.R33.ledger`)
- Item (B) checked: sizes `PlaneGram.stmt` 544, `restMEM_of_last` 386, `proposition5_holds` 431, `noOpStep` 33, `restChain` 59, `restLink` 54 (`rhq.py sql`, column `dom`). Still open; kept.
- Inherited sentence: upstream `res:P7.S7.R13.Ledger` (`P7_S7_g.tex`) now lists only two auxiliary clauses of `res:P7.S7.R13.L31` (`ColumnFamilies.Top.b9`, `b10`; their only user is `G.first_theorem_tools_admitted`), and states that all twenty admissions of `res:P7.S7.R13.L30` (b) are proved; the field multidegree divisibility property is `res:P7.S7.R13.L36` (b) (determinant divisibility). The sentence was replaced by these two `\cref`s; the parentheticals "whose open items are recorded in `res:P7.S7.R13.Ledger`" in the status paragraphs of `L23`, `L25`, `L30` were rewritten accordingly (they leaned on the dropped item). No `\cref` to `res:P7.S7.R13.Ledger` remains in the file.

## REFEREE 4 (run 2)

Referee 2 of 2, 9 Dec 2026 (independent check of the fourth closing pass). Scope: `res:P7.S7.R33.L46`, `L47`, `L48`, `L49`, `L50`, `L51`, `L52`, `L53`, `L54`, `L55`, `L23`, `L25`, `L30`, `L7`, `rem:P7.S7.R33.formal` (16 entries of the list, `L51` listed twice). Scratch: `E:/Riemann Hypothesis/paper/tex/build/scratch_referee4_2_P7_S7_f/`. Statements were compared with the Lean after the Lean was read (blind order: `sig`/`src` of the root and of every structure first). Lean quoted below is pasted from `rhq.py` output.

### res:P7.S7.R33.L46 -- EXACT; proof SOUND
- `Pf.restSum` (`RestSum 1088 1`), `Pf.RestSum`, `Pf.Dat`, `Pf.Dat.Hyp` (16 fields), `Dat.bound`, `Dat.AdmLL`, `Dat.segBound`, `Dat.setTau`, `Dat.toLate`, `Dat.Qc`, `Dat.LA`, `Dat.laSet`, `Dat.EE`, `Dat.bfam`, `Dat.nz`, `G.Frames.LLset`; STATEMENT-READ. The hypothesis on `G` reads
  `(∀ j, ∀ b : ℤ → ℕ, X.AdmLL p K j b → ∀ ρ : Fin r → ℕ, X.segBound p K j b ≤ ∑ e ∈ Fintype.piFinset fun i : Fin r => (Finset.range (r * X.Qc p K j)).filter fun e => e % X.Qc p K j = ρ i % X.Qc p K j, G j (X.setTau j b e))`.
  `setTau` also zeroes the non-letters between `z_{γ,0}` and `z_{γ,ϱ-1}`; as `G` depends only on the new letters and (V3) leaves no letter strictly between frame letters, this is the page's `b^{(e)}`.
- `Pf.restSum_of` (whole proof, 150 lines), `Pf.SumFacts`, `Pf.sum_facts`, `Pf.sum_LA`, `Pf.sum_St_LL`, `Pf.sum_St_fr`, `Pf.sum_St_nontop`, `Pf.sum_digit_count`, `Pf.sum_label_count`, `Pf.sum_bfam_late`, `Pf.family_degrees_admissible`, `Dat.sum_segBound_eq`, `Dat.sumhT`, `sumBin`, `sumEta`; PROOF-READ. `choose_add_mul_one_sub_le_pow_mul_choose_add`, `sum_total_loss`, `sum_compA`, `sum_compW`, `prod_tiling`, `sum_split`, `sum_uniqP`, `J_le_card_TT_of_valid`; STATEMENT-READ. Steps 1-6 recomputed: digit bijection (equality, the Lean proves the needed inequality), `|LA_s| >= P^{k-1}` with `k(P-1) <= kP <= a'(s)` from (N3); (A) with `θ = 5/(kY)`; (W) with `B_n > n/P' - 4kN_∘` (uses `k+ϱ+3 <= 3kN_∘`) and `4k^2 N_∘ Y P' <= (36/5) Y k^2 N_∘ P' <= a'`; assembly with `T_γ Q_γ^{Kϱ} = Π_{i'} Q_γ^{k-1}(1-ϱ/(2Y))`; total loss `Aη >= 1-(7+ϱ/2)/Y`, `7+ϱ/2 <= ϱ^2 k`. Minor: the periodicity `Π W_γ = Π W_{γ+1}` has no pointer (`sum_perW`); not changed.

### res:P7.S7.R33.L47 -- EXACT (weaker hypothesis than the formal root, proved); proof SOUND
- `Pf.restInd` (takes all of `AdmB`), `Pf.RestInd`, `Dat.BOK`, `Dat.Idx`, `Dat.restr`, `Dat.famEl`; STATEMENT-READ. `Pf.restInd_of`, `Pf.restKey_of` (whole), `Pf.RestKey`, `Dat.wordEl`, `Dat.monTau`, `Dat.offSet`, `Dat.Dw`, `Pf.kill`, `Pf.li_of_kill`, `Pf.kill_wordEl`, `Pf.kill_Psi`, `Pf.kill_Kcol_tau` (first 30 lines), `Pf.dgT`, `Pf.cutPath`, `Pf.Icut`, `Pf.tauI`, `Pf.PlHyp`, `Pf.card_Icut_filter`, `Pf.isSt_cut` (first 30 lines), `Pf.path_eq_of_cut`, `Pf.li_mono_words` (first 30 lines), `G.IsSt`; PROOF-READ. `restKey_of` uses of `AdmB` only `hAdm.2.2.2.2.2.2.2.2.2.1` (`BracketPolynomialSpan`, = (Adm7)) and `hAdm.2.2.2.2.2.2.2.2.2.2.2.1` (`NestedTypeBound`, clause (ii) = `L43` (ii), which uses (Adm6), (Adm15)): matches the page's hypothesis list. `offSet` is `{v | ∃ t c : Fin r, c ≠ Fin.rev t ∧ v = (X.F.fr j t.val, Fin.castAdd K c)}`, the page's `kill`. Counting identity of Step 1 is `card_Icut_filter`. Minor: Step 1 does not mention the support clause of `IsSt` (it follows from the cardinality clause); not changed.

### res:P7.S7.R33.L48 -- EXACT (the instance `C_0 = 1088` used by `Pf.secondPartClosed`); proof SOUND
- `Pf.generator_modulo_uniformiser_of_adm` (`(C₀ : ℝ) (hC : 32 ≤ C₀)`; used as `generator_modulo_uniformiser_of_adm D hA 1088 (by norm_num)` in `Pf.secondPartClosed`), `Pf.GeneratorModuloUniformiser`, `Dat.lamGen`, `Dat.Mj`, `Dat.IsCLabel`, `Dat.phc`, `Dat.gen`, `G.Gen`, `Dat.Dl`, `Dat.DlSeg`; STATEMENT-READ. Fields of `AdmB` used: `ValuationsAdditive` ((Adm4) (i)), `DefiniteRankOne` ((Adm6)), `NestedTypeBound` (through `L43` (i), (vi), which use only (Adm6)). Steps 1-4 recomputed: label splitting; middle degrees `b_γ(z) > a'/P - k`; the (vi) inequalities `qκ_0 + d_V + m_⋆ + s <= qν_{ϱ-1} - d_S + s` from `q m_0 = q(kN_∘+1) > d_S + d_V + m_⋆` (N2); `lo_{<y}(Ā) >= qθ^co - kN_∘ q >= ρ/2` (N4); normal degree `<= qχ^co + kq <= χ` (N5); multidegree `E_co + a' = d_E` (N3).

### res:P7.S7.R33.L49 -- EXACT (as a description of the formal package); proof SOUND (assembly); minor repaired
- `G.second_theorem_closed_everywhere` (whole proof term), `tableLineDegreeFive.admitted` (37 conjuncts), `G.tool_statements_hold` (pattern of its conclusion), `G.plane_count_theorem_with_constants`; PROOF-READ. The 37 terms of the proof were sorted: (P1) 13 (`dualInclusionLattices`, `bePerfect`, `lpOneEvery`, `extremalProjectorAlt`, `criterionClauseElevenB`, `criterionClauseTwentyTwo`, `wittIdent`, `flatTop`, `dualHeightBasis`, `hlSpans`, `testSide`, `criterionClauseThirtyFive`, `criterionClauseThirtySix`), (P2) 17 identity maps, (P3) 3 (`orbit_positions_admitted_holds`, `orbit_counts_admitted_holds`, `symbol_space_orbit_holds`), (P4) 3, (P5) 1. Identity maps read: `invariant_projection_gives_orbit_count`, `support_lemma_gives_orbit_count`, `lattice_index_gives_count`, `second_decomposition_gives_orbit_count`, `corollary_zero_gives_orbit_count`, `rank_degree_bounds_give_orbit_count` (each `:= h`). `CovariantDegrees.ConclusionE` read (determinant divisibility over a field: the field multidegree divisibility property).
- Change: in (P3), "proved in the proof of `L23` (i) below" corrected to "above" (`L23` precedes `L49`). Not changed (minor): the package is described, not stated clause by clause, and its definition is the forward reference to `rem:P7.S7.R33.formal` (1); the 13 fields of (P1) and the 13 cited results are two lists in different orders (Editors' item 2 of the closing report); the page's proofs do not use the package.

### res:P7.S7.R33.L50 -- EXACT; proof SOUND
- `Pf.T.lemT_of` (whole), `Pf.T.LemT`, `Pf.T.HypT` (19 fields, each matched to (D1)-(D5)), `Pf.T.IsPATHa`, `Pf.T.Typ`, `Pf.T.GoodA`, `Pf.T.SP`, `Pf.T.SAll`, `Pf.T.SGood`, `Pf.T.rkA`, `Pf.T.beA`, `Pf.T.ell0`, `Pf.T.Xi`, `Pf.T.posS`, `Pf.T.negS`, `Pf.T.PathWeightEqRank`, `Pf.T.PathCountFinite`, `Pf.T.TypicalPathOrdersSmall`, `Pf.T.AtypicalPathSmallWeight`; STATEMENT-READ. `Pf.T.path_weight_eq_rank` (needs `admB3`, `ColumnFamilyLowerSet`, `GenericProjectionCriterion`: these are `res:P7.S7.R40.L15`, proved by `Joints.Lit.weyl_dimension_formula_index_sets`, `branching_rule_count_form`, `pieri_rule_count_form`, which take no hypothesis), `Pf.T.pre_count` (head), `Pf.T.path_count_finite` (head), `Pf.T.typical_path_orders_small` (head); PROOF-READ. (E1)-(E3), (a) Claims 1-2, (b) `(β+1)^{2N^2}`, (c) both cases and `ν^{(i)}_{ϱ-1} <= 2B_o` (geometric series `10/p^2 <= 1`), (d) `m' >= min(La,k)/32` recomputed.

### res:P7.S7.R33.L51 -- EXACT; proof SOUND; minor repaired
- `Pf.good_path_weight` (`GoodPathWeight 1088`), `Pf.GoodPathWeight`, `Pf.good_path_weight_of_top_count`, `Pf.lemT_of_adm`, `Pf.LetterDictionaryBounds`, `Dat.La`, `Dat.Tset`, `Dat.IsPATH`, `Dat.IsGood`, `Dat.Bdeg`, `Dat.beS`, `Dat.thc`, `Dat.oc`, `G.Frames.oldest`, `Pf.TE.exists_od` (od = index of `oldest`, for `i >= r`); STATEMENT-READ. `Pf.TE.letter_dictionary_bounds` (first 60 lines: `n0 = segN - r`, `HypT` built field by field); PROOF-READ. `good_path_weight` uses of `AdmB` only `admB3`, `ColumnFamilyLowerSet`, `GenericProjectionCriterion` (= `res:P7.S7.R40.L15`), so (b) is unconditional, as printed. (D1)-(D5), `B_i` bounds (`B^w - m_0 >= c_i - 2kN_∘` as `N_∘ >= 6`), goodness to `IsGood_γ`, and `11M^2 ℓ_0 - min(La,k)/32 <= -12 N_∘^2 log a` recomputed.
- Change: (D5) of the proof now states `bb_i = a/P_i > 0` (the positivity clause of (D5) was not mentioned).

### res:P7.S7.R33.L52 -- EXACT (the printed clauses; the unused clauses of `LogBinomialProperties` are omitted); proof SOUND
- `BranchingDimensions.fT`, `fT'`, `LogBinomialProperties`, `logBinomialProperties`, `fT_add_bounds` (whole), `LogBinomialDeficit`, `logBinomialDeficit` (first 30 lines), `TTyp.bracket` (head), `tailPos`; STATEMENT-READ/PROOF-READ as named. Each printed clause matches a formal clause (`fT_nat`, `fT_add_bounds`, `fT_concave`, `fT'_lower2`, `fT'_half`, `LogBinomialDeficit`, `TTyp.bracket`). Summation by parts and (d) recomputed.

### res:P7.S7.R33.L53 -- EXACT; proof SOUND
- `BranchingDimensions.LogWeylDimensionEstimate`, `weylDim`, `Dom`, `logWeylDimensionEstimate` (first 40 lines); STATEMENT-READ/PROOF-READ. For `n = 0` the formal hypothesis is `|λ(0)| <= A0`, the page's `A >= 0`: same content. Counting of missing `d` (at most `N`) and of large `d` (at most `ϱ+2N`) recomputed; total `2Nϱ + 8N^2`.

### res:P7.S7.R33.L54 -- EXACT (stated for the paths of a path datum, the case used; `PathTailBounds` holds for every well-formed letter structure); proof SOUND
- `BranchingDimensions.PathTailBounds`, `pathTailBounds` (head), the file `Letters.lean` lines 1-100 (`Letters`, `k`, `n0 = Ns - r`, `Wf`, `latestV`, `latestC`, `SPos`, `SNeg`, `ent`, `IsPATH`, `stLen`, `stage`, `Typical`, `HStrip`, `tailNeg`); STATEMENT-READ. Index shift checked: Lean letters `1..Ns`, page letters `0..N-1`; `c` = `#{l ∈ Icc (i₀+1) n0 : vec l}` = page `#{s_0 <= l < n_0 : ε_l = +}`; `SPos v Ns = SPos v n0`. Cases (α), (β), (γ) and both inductions recomputed.

### res:P7.S7.R33.L55 -- EXACT (adds finiteness, proved in Step 1); proof SOUND
- `Pf.T.atypical_path_small_weight` (whole; needs only `admB3` = `res:P7.S7.R40.L15` (a)), `Top.lemma_t_one`, `PathWeightBound`, `pathWeightBound_of` (whole, lines 353-678), `Pf.T.tail_negative_eq`, `Pf.T.oldest_threshold_eq`, `TTyp.lat_shift`, `TTyp.key`, `TTyp.a_fin`, `Pf.T.toL_wt`; PROOF-READ/STATEMENT-READ. The formal `Letters.Typical` uses `Bo i` and truncated stages; the page works directly with (T1)-(T3) of `L50`, using `Tp_0 = pos` for `s <= n_0` and `Tn_0 = neg` (dropped entries equal `β`), and `B_o` = `u`-th entry of `U(i)` with `u = ϱ-1-j_i` (D4). Steps 1-5 recomputed, including `A = 2aN`, `2Nϱ + 8N^2 <= 9N^2`, `4B_l <= (p^2/5)B_l <= B_{l'}`, the three cases and `m' = min(La k'/(16k), k'/12)`.

### res:P7.S7.R33.L23 -- EXACT; proof SOUND (given `res:P7.S7.R13.L30` (b), proved upstream)
- `SelectionLemmas.AdmB` (13 conjuncts), `SelectionLemmas.PathPairCorrespondence`, `SelectionLemmas.ColumnFamilyClosure`, `SelectionLemmas.GlobalSectionsSchur` (`:= CovariantDegrees.DefiniteRankOne D`), `SelectionLemmas.BracketPolynomialSpan` (`:= CovariantDegrees.RotatedSumBound D`), `Pf.SecondPartClosed`, `Pf.second_estimate_of_restrictions`, `Pf.RestRank`, `Pf.RestDeg`, `Dat.NN`, `Dat.NNbar`, `G.UniformizedDVR`; STATEMENT-READ. `G.TopChoiceBounds.symbol_space_orbit_holds`, `symbol_space_orbit_of_master` (head), the five maps `degree_bound_gives_symbol_space`, `reducibility_gives_symbol_space`, `third_degree_bound_gives_symbol_space`, `first_isotypic_gives_symbol_space`, `third_isotypic_gives_symbol_space` (each `:= h`), `G.plane_count_theorem_with_constants` (assembly of `AdmB` from `tool_statements_hold`); PROOF-READ. The frame-system statement printed in the proof matches `PathPairCorrespondence` (cells `2ϱ+2+2i`, marked tiles `s < n'/((6r+1)u)`). Minor (not changed): the names of the thirteen clauses in (i) are defined only in the proof.
- Status paragraph (edited by referee 1): confirmed. Upstream `res:P7.S7.R13.Ledger` lists only `ColumnFamilies.Top.b9`, `b10`; these are `CovariantDegrees.GlobalSectionsSchur`, `CovariantDegrees.BracketPolynomialSpan` (only user `G.first_theorem_tools_admitted`), not the `SelectionLemmas` clauses of the same names used here, which are (Adm6), (Adm7).

### res:P7.S7.R33.L25 -- statement NOT CHECKED (unchanged since 2 Dec); proof SOUND
- `Pf14.spdeg`, `Pf14.eSP_off`, `symbolGeneratorData.generator_pair_conditions_of_admitted`, `Pf14.SyS_compZ`, `symbolGeneratorData.restMon`; STATEMENT-READ (signatures only; (i) matches `spdeg` + `eSP_off`; (ii), (iii) not unfolded). Proof of (i) recomputed (`E(t) <= 10 c_⋆ ϱ k Q^2 <= E_0`), (ii)(a)-(c), (iii) checked against `L36`-`L38`; `L38` assumes (Adm6)-(Adm9), (Adm11), as the first paragraph says. Status sentence (edited by referee 1) confirmed.

### res:P7.S7.R33.L30 -- statement NOT CHECKED (unchanged since 2 Dec); proof OPEN, recorded in the Ledger
- Source-cleaning clause: `L41` (referee 1: SOUND). The Gram clause of (i) and clause (ii): not on the page; Ledger (B), sizes re-read: `PairMembershipBlocks.restMEM_of_last` dom 386, `Proposition5Numerics.proposition5_holds` 431, `PlaneGram.stmt` 544, `TestSideCounting.plane_gram_of_admitted` 7, `LetterSubstitution.noOpStep` 33, `TraceSpectra.restChain` 59, `PairMembershipBlocks.restLink` 54. `restMEM_of_last` read (hypotheses `NoOpStep`, `RestPl`, `RestArithStep`).

### res:P7.S7.R33.L7 -- statement NOT CHECKED (unchanged since 2 Dec); proof SOUND given the cited results
- Proof read; Step 5 (constants, count with `C_r = max(C_rk,1)`) recomputed. The dependency sentence is accurate: `L21` rests on `L30` (ii), open (Ledger (B)).

### rem:P7.S7.R33.formal -- (1) verified
- `L2.G.loc_proved`, `G.SecondTheoremReduced`, `G.criterion_restricted_of_closed` (`fun CLa Ck Crk Cdeg hA _ _ => h CLa Ck Crk Cdeg hA`: the two further hypotheses are discarded), `tableLineDegreeFive.ClosedFormOfAdmitted`, `tableLineDegreeFive.ConclusionE`, `L2.G.Loc`, `TraceSpectra.stmtE`; PROOF-READ. This settles item 3 of the closing editor: `derived_statements_with_constants` and `split_theorem_with_constants` are not needed. (2)-(4) unchanged and not re-unfolded.

### Ledger and names
- One remark titled "Ledger" (`rem:P7.S7.R33.ledger`), item (B) only; it is accurate. Item (A) (removed by the fourth pass) is on the page (`L52`-`L55`, checked above); former item (C) is `L49` plus citations of `res:P7.S7.R13.L30`, `res:P7.S7.R13.L36` (checked above). Nothing restored.
- Every `\Lean`/`\LeanRef` name in the listed results exists in the lookup database (script `checknames.py`); every `\cref` target is in the file or in `label_index.tsv` (script `checkrefs.py`). Build `P7_S7_f_ref4`: 105 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes over 10pt; ASCII, LF.
