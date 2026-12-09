# Closure report, fourth pass (9 Dec 2026): `P8_S4_f` (`P8.S4.R07`, the archimedean carrier)

Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex" --name P8_S4_f_close4` -> OK, 76 pages (69 before this pass), 0 undefined control sequences, 0 multiply defined labels. Every `\cref` label of the file is in the file or in `label_index.tsv`; the 30 full Lean names of the new lemma and the 50 `...suffix` names of the Ledger remark resolve in `analysis/index/decls.sqlite`. Line ends (CRLF) kept; the added text is ASCII. Evidence: section "CLOSURE (fourth pass, 9 Dec 2026)" of `P8_S4_f.evidence.md`.

## ITEMS

| Ledger label | item or entry point | kind | action |
| :--- | :--- | :--- | :--- |
| `rem:P8.S4.R07.ledger` | (L6) level data of a built setting, `Formalism.FourierDecayAlt.P.levels_of_built_setting` (2 dom) | (4) real argument, with (1) for its input `res:P8.S4.R27.L18` (actual operators, normal form, start relations) | Written as the new `res:P8.S4.R07.L26` (place property of every tower member, actual level datum and start of index $l+1$ built from the normal form, Haar measure on the last level group, good words from the cut condition); removed from (L6); hypothesis of `res:P8.S4.R07.L7` narrowed; proofs of `res:P8.S4.R07.L7` and `res:P8.S4.R07` cite the new lemma |
| `rem:P8.S4.R07.ledger` | (L6) finite slice regularity, `...slices_finite_regularity_built` (7 dom) | (5) still open | Item rewritten to this single entry point with its sub-engines (`posCore` via Corollaries U1/U2 and the Banach model) |
| `rem:P8.S4.R07.ledger` | (L1) `...PBE.sliceQ` (3 dom) | (5) still open | Unchanged (its core `PBE.posCoreQ` rests on the same Corollaries U1/U2 as (L6)) |
| `rem:P8.S4.R07.ledger` | (L2) `...PBASM.waveLocB_of_cpt` (30 dom), `...PBASM.liftLocB_of_cpt` (28 dom) | (5) still open | Text refined: each entry point is the compact-support route (27 dom) applied with the leaves already named (standard pairing identity, degree of the plane wave and of the lift pairing) |
| `rem:P8.S4.R07.ledger` | (L3) `...phi_zero_hermitian_curvature` (482 dom) | (5) still open | Unchanged |
| `rem:P8.S4.R07.ledger` | (L4) `...kernel_continuity_built`, `...germ_at_place` (49 dom), `...GermRateSplit.top_core` (18 dom) | (5) still open | Text refined: kernel continuity rests on `sliceContQ`/`posCoreCont` and `rrTop_cont`; `top_core` uses item (L3) and the top-level germ expansion (Theorem U through `top_cells`, 19 dom) |
| `rem:P8.S4.R07.ledger` | (L9) `GlobalTheory.CarrierGap.xLeavesP_of_pinsPG`, `...xPinsP_ofG`, `Formalism.L2.SG.Pf.CarrierXAll.carrierDataBuilt_of_hyp` (142 dom) | (5) still open | Unchanged |

## CHANGED OR ADDED RESULTS

- `res:P8.S4.R07.L26` added: level data along the towers of a built setting (each member a place; actual operators, actual level datum, start of index $l+1$ and Haar measure, i.e. data of Theorem P without the real-place datum; admitted lists give good words). Stated with exactly the hypotheses the formal proof uses (a stronger form of the Lean root, which assumes the whole built-place condition with constant 0).
- `res:P8.S4.R07.L7` changed: hypothesis "the two remaining analytic inputs (level data and slice regularity) of item (L6)" narrowed to "the remaining analytic input (finite slice regularity of built settings) of item (L6)"; proof cites `res:P8.S4.R07.L26` for the level statement.
- `res:P8.S4.R07` changed (proof only): first paragraph cites `res:P8.S4.R07.L26`; statement untouched.

## STILL OPEN

- `rem:P8.S4.R07.ledger` (L1): quantitative slice bound below the top; `Formalism.FourierDecayAlt.P.PBE.sliceQ` (3 dom, cone about 4,800) through `PBE.levQ` and `PBE.posCoreQ` (288 lines), which uses `corollary_u2_germ_hypothesis` (269 dom), `compactly_supported_banach_model` (100 dom), `corollary_u1_truncated_alt` (94 dom).
- `rem:P8.S4.R07.ledger` (L2): local wave and lift bounds for compactly supported coefficients; `PBASM.waveLocB_of_cpt` (30 dom, cone about 11,000), `PBASM.liftLocB_of_cpt` (28 dom, cone about 10,000), through `StandardPairingDecay.pStdC_of`, `radial_head`, `pb_headTop_of_mkTop` (538 dom), `top_truncation_of_averages`, `degree_of_plane_wave` (21 dom), `degree_of_lift_pairing`.
- `rem:P8.S4.R07.ledger` (L3): smooth compact-support representation of the top orbital operator; `phi_zero_hermitian_curvature` (482 dom, cone about 9,400; via `pbi_sectionExists_proof` 123, `fibre_integral_smooth` 130, `fibre_integral_cells` 214).
- `rem:P8.S4.R07.ledger` (L4): germ leaves; `kernel_continuity_built` (6 dom, cone about 5,500; via `LastBlockContinuity.posCoreCont`, 334 lines), `germ_at_place` (49 dom, cone about 7,500), `GermRateSplit.top_core` (18 dom, cone about 7,400; uses (L3) and `top_cells`, 19 dom).
- `rem:P8.S4.R07.ledger` (L6): finite slice regularity of built settings; `slices_finite_regularity_built` (7 dom, cone about 1,700; via `JCTx6.Pos.posCore`, 245 lines, `JCTx6.Let.lettersDD` 52 dom, and the Corollaries U1/U2 of (L1)).
- `rem:P8.S4.R07.ledger` (L9): carrier construction; `GlobalTheory.CarrierGap.xLeavesP_of_pinsPG` (cone about 10,600), `GlobalTheory.CarrierGap.xPinsP_ofG`, `CarrierXAll.carrierDataBuilt_of_hyp` (142 dom, cone about 18,600; `carrierDataBuilt_of_towers` 76 dom, `CarPinVt.wtTie_carrierInT` 30 dom).

## INHERITED

None (no item of `rem:P8.S4.R07.ledger` depends on a Ledger label of another file).

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

- `label_index.tsv` (editors): add `res:P8.S4.R07.L26` (file `P8_S4_f`, lemma, "Level data along the towers of a built setting").
- `P8_S4_d.tex`, `res:P8.S4.R27.L18`: the start relations of the actual transfer matrix (Hermitian symmetry, RTT, quantum determinant with $q_C$; Lean `Formalism.FourierDecayAlt.P.actual_start`, statement `Q.ActualStart`, which also contains the commutation of the entries $Q^{\rm act}_{21}$) are established in Step 1 of the proof but are not in the printed statement; `res:P8.S4.R07.L26` cites that proof step. Adding them as a part (iii) of the statement would let other files cite them directly.
- `P8_S5_f.tex` (the item citing `CompanionTheory.D.Inhab.IsDataInh.isData_of_place` as "supplies the local level data at level $l_0$"): the argument behind that pointer (actual operators, start from the normal form, `level_start_actual`) is now printed in `res:P8.S4.R07.L26`(ii); that file may cite it.
- `P8_S4_g.tex`, `rem:P8.S4.R31.ledger` item (L1): it cites `rem:P8.S4.R07.ledger` item (L6) for radial-module leaves (`radialModuleForm_of_xiExists` "via (L6)"). Since pass 3 the radial module form identity is `res:P8.S4.R07.L19`(iv), and item (L6) now names only finite slice regularity of built settings; that citation should be checked and, if it concerns the radial module form, redirected to `res:P8.S4.R07.L19`(iv).

## EDITORS' ITEMS

- `Formalism.FourierDecayAlt.P.level_start_from_normal_form` takes the hypotheses `ModelIsNF` and `M.InterlaceSignTwo` but does not use them (pasted: `   569|   intro hNF hAS _ _ Wp Wq _ _ _ _ _ _ P z z' π π' hP X l`); the printed proof of `res:P8.S4.R07.L26` says so. No repair of earlier text was needed in this pass.
