# Closure report: P8_S4_f (unit P8.S4.R07, "The archimedean carrier")

File: `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex`. Ledger remarks on entry: 1 (`rem:P8.S4.R07.ledger`, ten items). Ledger remarks after: 1 (same label, rewritten: items (L1)-(L6), (L8)-(L10), each stating exactly what remains, with entry points and sizes). Build: `build_section.py ... --name P8_S4_f_close`: OK, 40 pages (29 before), 0 undefined control sequences, 50 undefined references (all labels of other files present in `label_index.tsv`), 28 overfull boxes > 10pt (max 71pt).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P8.S4.R07.ledger | (L1) convergence of the truncated module forms (Step 1 of L6) | (5) | kept; now names the three intermediate statements below the top (`JCx2.pd_cut_ccle`, `PBE.sliceQ`, `PBE.formLev_limit`) and the top statement `PBE.formLimit_top`, with cone sizes |
| rem:P8.S4.R07.ledger | (L2) local wave and lift bounds at a real place | (5) | statements now printed as (LW), (LL) before L9; proofs kept in the Ledger with sizes |
| rem:P8.S4.R07.ledger | (L3) local top statements | (5) | kept, sizes added |
| rem:P8.S4.R07.ledger | (L4) germ statements, positivity, integral forms, uniform decay for the truncations | (5) | germ statement printed as (LG), integral forms as (LI); proofs kept |
| rem:P8.S4.R07.ledger | (L4) part: positivity of the thresholds λ_{b,s} | (3) | one sentence + pointer `P.PBASM.thrPos` in Step 2 of L6 |
| rem:P8.S4.R07.ledger | (L5) the block sum form (Poisson summation with the germ correction) | (4) | written: L12 (lattice bound of Herglotz type), L13 (means at infinity, germ correction), L14 (diagonal blocks and coset sums, structured proof); Step 3 of L6 derives (e) from L14(b) |
| rem:P8.S4.R07.ledger | (L5) residue: lattice sum bound for the period lattices (constant A_lat) | (5) | kept as new (L5): `PBC.pbc_blockLatV` via `GlobalTheory.sum_le`, `box_sum_lattice`, `Formalism.SA.P.smoothedSumBound` (cone about 300; shared with P8.S3.R05) |
| rem:P8.S4.R07.ledger | (L6) analytic inputs at a real place (module Theorem P, radial module form, densities, levels and slices, top positivity, level-zero statement) | (5) | kept; now says which hypotheses of L10 they supply, with sizes |
| rem:P8.S4.R07.ledger | (L6) part: position statement (admitted lists are in good position) | (3) | one sentence + pointer `P.good_of_admissible` in Step 3 of L7 |
| rem:P8.S4.R07.ledger | (L7) module positivity | (4) | written as L10; (P1) of L5 now cites it |
| rem:P8.S4.R07.ledger | (L7) elementary product inequality of the top case of (P5) | (4) | written as L9; (P5) of L5 now cites it |
| rem:P8.S4.R07.ledger | (L7) top Gram identity at a built place | (4) | written as L11; (P8) of L5 now cites it |
| rem:P8.S4.R07.ledger | (L7, as referred to in the text) lift and top local-to-global transfers in Step 3 of L6 | (3) | one sentence each with pointers `P.PBA.liftOfLoc_statement`, `P.PBA.top_of_local` |
| rem:P8.S4.R07.ledger | (L8) existence of top lifts | (5) | kept, sizes |
| rem:P8.S4.R07.ledger | (L9) carrier construction | (5) | kept, full names and sizes; its Bessel-map uniqueness is P6.S6.R43d (already cited) |
| rem:P8.S4.R07.ledger | (L10) energy identity | (5) | kept, sizes; `rem:P8.S4.R07.L3.energy` now identifies j_n(u,u') with the entry I_N of the mass datum (P8.S5.R06.L3) |

## CHANGED OR ADDED RESULTS

res:P8.S4.R07.L9 added - product inequality (Lean `PairingProductCorollary.LeadingBlockSeveralPlacesBound`)
res:P8.S4.R07.L10 added - positivity of the local kernels of a built setting from module positivity, slices in the classes and top positivity (Lean `D.ThmPPosOfModule`)
res:P8.S4.R07.L11 added - top Gram identity at a built place (Lean `JC.GramPlaceBuilt`; printed without its five unused auxiliary hypotheses, i.e. a proved stronger form)
res:P8.S4.R07.L12 added - lattice bound of Herglotz type (Lean `crystallineComparison.LatticeHerglotzBound`)
res:P8.S4.R07.L13 added - means at infinity on a lattice and the positive-definite germ correction (Lean `crystallineComparison.MeanExists`/`IsMeanInf`, `PBC.mean_split`, `PBC.limit_average_positive_definite`)
res:P8.S4.R07.L14 added - diagonal block bounds and coset sums from (P1), (LI), (LW), (LL), (LG) (Lean `KB.SumFormOfLoc`, `PBC.gsup_all`, `PBC.sumFormConcrete_of`; printed without the unused hypothesis `GridsOK`)

No existing numbered statement was changed. (Also changed, not numbered results: the paragraph on built place data now gives the structure of the local kernel R^loc, the cut-off F_ϑ = χ(G/ϑ)F and the definition of "built"; a new paragraph before L9 defines normalised kernels, local Fourier coefficients, the local statements (LI), (LW), (LL), (LG), the vector majorant and N^V.)

## STILL OPEN

rem:P8.S4.R07.ledger; the remaining items:
- (L1) convergence of the truncated module forms; `Formalism.FourierDecayAlt.P.limit_of_module_forms` (cone about 6,300; `PBE.belowTop` cone about 5,500, `PBE.formLimit_top` cone about 2,600).
- (L2) local wave and lift bounds (LW), (LL) for compactly supported coefficients; `P.PBASM.waveLocB_of_cpt` (cone about 11,000), `P.PBASM.liftLocB_of_cpt` (cone about 10,000), with `P.pb_headTop_of_mkTop` (538 dominated, cone about 13,600).
- (L3) local top statements; `P.top_local_built_places` (cone about 500), `P.degree_top` (227 dominated, cone about 10,300), `P.VandermondePolynomialIntegral.pt_poly` (118 dominated), `P.top_ratio`, `P.vector_valued_types`.
- (L4) germ statements (LG) from Theorem U, positivity, integral forms, uniform decay for the truncations; `P.germ_rate_bound` (96 dominated, cone about 9,300), `P.germ_parts_compact_support` (cone about 10,800), `P.positivity_bound` (cone about 9,500), `P.integral_bound_of_parts` (cone about 6,400), `P.uniform_decay_of_heads` (59 dominated, cone about 12,100).
- (L5) lattice sum bound for the period lattices; `P.PBC.pbc_blockLatV` (26 dominated, cone about 300), `Formalism.SA.P.smoothedSumBound` (14 dominated).
- (L6) analytic inputs at a real place; `P.theorem_P_module_compact_support` (cone about 300), `P.radial_module_form` (about 5,500), `P.positive_density_compact_support` (about 3,700), `P.level_form_sesquilinear_moderate` (about 3,600), `P.radial_measure_is_haar` (about 600), `P.levels_of_built_setting` (about 4,000), `P.slices_finite_regularity_built` (about 1,700), `P.top_positive_semidefinite` (about 120), `P.level_zero_holds` (54 dominated, about 550).
- (L8) existence of top lifts; `P.top_lift_exists` (152 dominated, cone about 6,700).
- (L9) carrier construction; `GlobalTheory.CarrierGap.xLeavesP_of_pinsPG` (cone about 10,600), `Formalism.L2.SG.Pf.CarrierXAll.carrierDataBuilt_of_hyp` (142 dominated, cone about 18,600).
- (L10) energy identity; `Formalism.L2.SG.Pf.CarrierXAll.energy_compact_test_bound` (100 dominated, cone about 4,200).

## APPENDIX A REQUESTS

None. (The classical ingredients used by the new lemmas are elementary and proved on the page: the Schur product theorem, already cited in the file; the concentration of p^n at a unique maximum (Laplace's method) in L12; the existence of invariant means on Z^d in L13(a), proved in the formalization and described.)

## REQUESTS TO OTHER FILES

- P8_S4_d.tex, `res:P8.S4.R27` part (B): its proof (Steps 1-3, and the "not reconstructed" local-to-global statements of `rem:P8.S4.R27.ledger`) duplicates the proof of `res:P8.S4.R07.L6`. The local-to-global steps (plane waves, lifts, top bounds) and the sum form are now written in `res:P8.S4.R07.L6` (Step 3) and `res:P8.S4.R07.L12`-`L14`; since P8_S4_d precedes this file, the editors may either point R27(B) to R07.L6 (forward reference) or move the built bounds to one place.
- P8_S3_a.tex, item (13) of `rem:P8.S3.R05.ledger` (`Formalism.SA.P.smoothedSumBound`): if it is written there as a numbered lemma, Ledger item (L5) of this file (lattice sum bound for the period lattices, via `GlobalTheory.sum_le` and `box_sum_lattice`) can cite it and shrinks to a box-counting step.
- P8_S5_c.tex, `res:P8.S5.R06.L3`: the remark `rem:P8.S4.R07.L3.energy` now cites the entry I_N of its table; keep that entry and its notation stable.

## EDITORS' ITEMS

- "The editors should number them and re-run the order check" (evidence, section 0): dismissed; labels fixed, order L1-L4, auxiliary L9-L14, L6, L5, L7, L8, R07 proof; every new lemma precedes its first use.
- "Editors: reconcile with the writer of P8.S4.R27" (evidence, section 1): not a change of this file's text; forwarded under REQUESTS TO OTHER FILES (P8_S4_d).
- "Several inputs ... owned by no unit ... Decide where they are proved" (evidence, section 7): blueprint-level; dismissed here; the last sentence of the Ledger remark records which items are shared.
- "Deps listed but not used in the text" (evidence, section 3): blueprint-only; dismissed.
- Referee finding 2, unrepaired part (one-level stops in L1(c)(S5) and L3(a), (f)): partly applied (j_n(u,u') identified with the entry I_N of the mass datum of the pair in `rem:P8.S4.R07.L3.energy`); the rest dismissed as accepted one-level stops (statement audit `audit_P8_e.md`: L1, L3 EXACT).
