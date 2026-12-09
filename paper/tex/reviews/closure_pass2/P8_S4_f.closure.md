# Closure report: P8_S4_f (closing editor Pass 2, job P8_S4_d+1, 2026-12-01)

Unit P8.S4.R07 ("The archimedean carrier"). File: `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex`. Ledger remarks before Pass 2: 1 (`rem:P8.S4.R07.ledger`, items (L1)--(L6), (L8)--(L10)). Ledger remarks after Pass 2: 1 (same label, rewritten: item (L5) removed; items (L3) and (L6) narrowed; (L1), (L8), (L10) decomposed into intermediate chains). Four new numbered lemmas added (`res:P8.S4.R07.L15`--`res:P8.S4.R07.L18`). Build `P8_S4_f_close`: OK, 44 pages (was 40), 0 undefined control sequences, 0 multiply defined labels, 50 undefined references (all to labels of other files), 34 overfull boxes > 10pt (max 77pt).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P8.S4.R07.ledger | (L5) lattice sum bound for the period lattices (`P.PBC.pbc_blockLatV`, `GlobalTheory.sum_le`, `box_sum_lattice`, `SA.P.smoothedSumBound`) | (4) | completely proved as `res:P8.S4.R07.L15`; Step 5 of `res:P8.S4.R07.L14` cites it; item (L5) removed from Ledger |
| rem:P8.S4.R07.ledger | (L6) part: `top_positive_semidefinite`, `theorem_P_module_compact_support`, `level_zero_holds` | (4) | proved as `res:P8.S4.R07.L16`; `res:P8.S4.R07.L5`(P1) and `res:P8.S4.R07.L7` Steps 1 and 3 cite it; remaining 6 deeper real-place leaves kept in narrowed (L6) |
| rem:P8.S4.R07.ledger | (L3) part: `top_local_built_places`, `pt_poly`, `vector_valued_types` | (4) | proved as `res:P8.S4.R07.L17`; Step 2 of `res:P8.S4.R07.L6` cites `L17`(iii); remaining `degree_top` and `top_ratio` kept in narrowed (L3) |
| rem:P8.S4.R07.ledger | (L1), (L8), (L10) convergence of truncations, top lifts, energy identity | (4) chain + (5) leaves | top-level intermediate decompositions written in `res:P8.S4.R07.L18`; deep cones remain in (L1), (L8), (L10) |
| rem:P8.S4.R07.ledger | (L2), (L4), (L9) local wave/lift bounds, germs/positivity/integral forms/uniform decay, carrier construction | (5) | kept in `rem:P8.S4.R07.ledger` (cones 6,400 to 18,600) |

## CHANGED OR ADDED RESULTS

- `res:P8.S4.R07.L15`: added (lattice sum bound for the period lattices; Lean `P.PBC.pbc_blockLatV`, `P.PBC.GlobalTheory.sum_le`, `P.box_sum_lattice`, `P.Jx1.t_BoxSumLattice`, `Formalism.SA.P.smoothedSumBound`, `cube_sum_le`, `card_box_le`, `sqrt_absNorm_le_prod`).
- `res:P8.S4.R07.L14`: changed (Step 5 now cites `res:P8.S4.R07.L15`).
- `res:P8.S4.R07.L16`: added (top positivity, module Theorem~P for compactly supported data, and level-zero identity; Lean `P.top_positive_semidefinite`, `P.theorem_P_module_compact_support`, `P.level_zero_holds`, `P.Dx1.LZ.levelZero`).
- `res:P8.S4.R07.L17`: added (vector-valued types, Vandermonde polynomial expansion, and local top bounds; Lean `P.vector_valued_types`, `P.Topx1.vecw_main`, `P.VandermondePolynomialIntegral.pt_poly`, `P.top_local_built_places`, `P.PBL.topLocB`, `P.PBL.top_kernel`).
- `res:P8.S4.R07.L18`: added (intermediate chains for convergence of truncated module forms, existence of top lifts, and the energy identity; Lean `P.limit_of_module_forms`, `P.PBE.belowTop`, `P.PBE.formLimit_top`, `P.top_lift_exists`, `CarrierXAll.energy_compact_test_bound`).
- `res:P8.S4.R07.L6`: changed (proof Step 1 cites `res:P8.S4.R07.L18`(i), Step 2 cites `res:P8.S4.R07.L17`(iii)).
- `res:P8.S4.R07.L5`: changed (proof (P1) cites `res:P8.S4.R07.L16`(i)--(ii)).
- `res:P8.S4.R07.L7`: changed (proof Steps 1 and 3 cite `res:P8.S4.R07.L16`(i), (iii)).
- `rem:P8.S4.R07.ledger`: changed (item (L5) removed; items (L3) and (L6) narrowed; items (L1), (L8), (L10) updated).

No existing numbered statement was changed.

## STILL OPEN

`rem:P8.S4.R07.ledger`:
- (L1) convergence of the truncated module forms (`P.limit_of_module_forms`, cone ~6,300; `PBE.belowTop` ~5,500, `PBE.formLimit_top` ~2,600): proofs of the three below-top components (`pd_cut_ccle`, `sliceQ`, `formLev_limit`) and the top component (`formLimit_top`).
- (L2) local wave and lift bounds (LW), (LL) for compactly supported coefficients (`P.PBASM.waveLocB_of_cpt` ~11,000, `liftLocB_of_cpt` ~10,000, `pb_headTop_of_mkTop` 538 dom / ~13,600 cone).
- (L3) remaining inputs of the local top bounds (`P.degree_top` 227 dom / ~10,300 cone via `polynomial_top`, `radial_raising_top`; `P.PBL.top_ratio` 22 dom).
- (L4) germs (LG) from Theorem~U, positivity, integral forms (LI), uniform decay (`germ_rate_bound` 96 dom / ~9,300 cone, `germ_parts_compact_support` ~10,800, `positivity_bound` ~9,500, `integral_bound_of_parts` ~6,400, `uniform_decay_of_heads` 59 dom / ~12,100 cone).
- (L6) deeper real-place analytic inputs (`radial_module_form` ~5,500, `positive_density_compact_support` ~3,700, `level_form_sesquilinear_moderate` ~3,600, `radial_measure_is_haar` ~600, `levels_of_built_setting` ~4,000, `slices_finite_regularity_built` ~1,700).
- (L8) existence of top lifts (`P.top_lift_exists` 152 dom / ~6,700 cone).
- (L9) carrier construction (`GlobalTheory.CarrierGap.xLeavesP_of_pinsPG` ~10,600, `CarrierXAll.carrierDataBuilt_of_hyp` 142 dom / ~18,600 cone).
- (L10) energy identity (`CarrierXAll.energy_compact_test_bound` 100 dom / ~4,200 cone).

## APPENDIX A REQUESTS

None (carried forward from Pass 1).

## REQUESTS TO OTHER FILES

- `label_index.tsv` (editors): add `res:P8.S4.R07.L15`, `res:P8.S4.R07.L16`, `res:P8.S4.R07.L17`, `res:P8.S4.R07.L18`.
- `P8_S5_d.tex` / `P8_S3_a.tex`: `Formalism.SA.P.smoothedSumBound` is now proved in `res:P8.S4.R07.L15` (Step 2), which `P8_S5_d.tex` (`rem:P8.S5.R07.ledger` item (L2)) may cite if helpful.
- Carried forward from Pass 1: `P8_S4_d.tex` `res:P8.S4.R27`(B) cites `res:P8.S4.R07.L6`; `P8_S5_c.tex` `res:P8.S5.R06.L3`.

## EDITORS' ITEMS

- All Pass 1 editors' items remained applied/dismissed as recorded in `closure_pass1/P8_S4_f.closure.md`.
