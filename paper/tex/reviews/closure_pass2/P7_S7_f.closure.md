# Closure report (Pass 2): P7_S7_f (unit P7.S7.R33, Local Theorem II, small primes)

File: `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_f.tex`. Build `P7_S7_f_g` (post-referee): OK, 45 pages (32 after Pass 1; 15 before Pass 1), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 6pt); 103 undefined references, all to labels of other files present in `label_index.tsv` (`Missing crefs: []`). All 304 Lean names in `\Lean{...}` and all 23 `\LeanRef{...}` names exist in the declaration index.
Backup of the Pass-1 file: `E:/Riemann Hypothesis/paper/tex/build/scratch_close2_P7_S7_f/orig_P7_S7_f.tex`.

Summary: in Pass 2 all four propositions that were open after Pass 1 (`res:P7.S7.R33.L14`, `L15`, `L20`, `L21`) received full proofs on the page from four deeper core propositions (`res:P7.S7.R33.L23`, `L25`, `L26`, `L30`) via new proved intermediate lemmas (`res:P7.S7.R33.L24`, `L27`, `L28`, `L29`, `L31`, `L32`). In particular:
- `L20` (411 declarations) is reduced all the way to the tensor-operator adjointness theorem `TenOp` (`res:P7.S7.R33.L26`, `tensor_operators_holds`, 306 declarations), with every DualFockLinear link (`opFAt_of_ten`, `tsOpAt_of`, `ontoAll`, `sizeStep`, `rhoAtG_of_pair`, `rho_peel`, `cloudBAt_of_rho`) proved on the page;
- `L14` (~1,550 declarations) has the complete numerical specialisation `symbol_space_at` and the outer `secondPartClosed` reductions (`second_estimate_of_rank_bound`, `restSel`, `restRank_of`) proved on the page, reduced to `res:P7.S7.R33.L23` (`AdmB` and the internal segment/residue-image bounds of `secondPartClosed`);
- `L15` (~700 declarations) has the complete reduction `sources_realisable_holds` / `symbol_realisable_general_rank` / `exists_pol_family_of_mem_gen_of_vsDeg_le` proved on the page, reduced to `res:P7.S7.R33.L25` (`spdeg`, `eSP_off`, `generator_pair_conditions_of_admitted`, `generator_path_homogeneous_holds`, `restMon`, `SyS_compZ`);
- `L21` (>2,000 declarations) has the complete reduction chain `restFlat_of` / `realStep` / `one_sided_lemma4_realisable` and `restXi_of` / `restXiN_of_P` / `restXiP_of_NS` / `restND_of_adm` / `nsStep_of` proved on the page (`L31`, `L32`), reduced to `res:P7.S7.R33.L30` (`RestMEM`, `Proposition5Gram`, `SourceCleaning.aux₃` / `OneSidedLemma4`, `PlaneGramData.aux₃`);
- `rem:P7.S7.R33.formal` and `rem:P7.S7.R33.ledger` (E) are updated to cite the fields of `Loc6` and `ExtremalProjectorTools` now proved in `P7_S7_e.tex` (`res:P7.S7.R40.L5`, `L6`, `L7`, `L8`, `L10`, `L11`, `L14` (c), `L15`, `L16`, `L18` with `L24`, `L19` with `L30`, `L25`, `L31`, `L32`).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P7.S7.R33.ledger | (A) `res:P7.S7.R33.L14` (rank and normal degree of the symbol module: `symbol_space_at`, `plane_count_theorem_with_constants`, `secondPartClosed`, `AdmB`) | (4) outer chain + (5) core | proved `symbol_space_at` in `L14` and `second_estimate_of_rank_bound` / `restSel` / `restRank_of` in `L24`; `AdmB` + internal segment/residue-image estimates of `secondPartClosed` isolated as `res:P7.S7.R33.L23` (open) |
| rem:P7.S7.R33.ledger | (B) `res:P7.S7.R33.L15` (realisation of symbols: `sources_realisable_holds`, `symbol_realisable_general_rank`, `exists_pol_family_of_mem_gen_of_vsDeg_le`) | (4) outer chain + (5) core | proved `L15` via homogeneous normal-degree splitting and inverse substitution; `spdeg`, `eSP_off`, `GeneratorSpanInclusion`, `GeneratorImageIsSymbol`, `RestMon`, `SyS_compZ` isolated as `res:P7.S7.R33.L25` (open) |
| rem:P7.S7.R33.ledger | (C) `res:P7.S7.R33.L20` (first half of the test step: `restCloudB_of_op` .. `cloudBAt_of_rho`, `restTSOp_of_ten` .. `opFAt_of_ten`) | (4) full DualFockLinear chain + (5) `TenOp` | proved `L20` completely from `L26` (`TenOp`) via `L27`, `L28`, `L29`; `TenOp` (`TestSideWords.tensor_operators_holds`, 306) isolated as `res:P7.S7.R33.L26` (open) |
| rem:P7.S7.R33.ledger | (D) `res:P7.S7.R33.L21` (second half of the test step: `restFlat_of_Xi` .. `restNS_of`, `restMEM_of_last`, `proposition5_holds`, `cleaning_of_admitted`, `plane_gram_of_admitted`) | (4) full DualFockLinear chain + (5) core | proved `L21` via `L31` (`RestNS` -> `RestXi`) and `L32` (`RestXi` + `RestReal` + `OneSidedLemma4` -> `RestFlat`); `RestMEM`, `Proposition5Gram`, `SourceCleaning.aux₃` / `OneSidedLemma4`, and `PlaneGramData.aux₃` isolated as `res:P7.S7.R33.L30` (open) |
| rem:P7.S7.R33.ledger | (E) admissibility package (`tableLineDegreeFive.admitted`, `second_theorem_closed_everywhere`) | (1) `P7_S7_e` fields + (5) remaining | cited `R40.L18`+`L24`, `L19`+`L30`, `L25`, `L31` (Top), `L32` (in addition to `L5`, `L6`, `L7`, `L8`, `L10`, `L11`, `L14` (c), `L15`, `L16`); `tool_statements_hold`, `Joints.*`, `TopChoiceBounds.*`, `derived_statements_with_constants`, `split_theorem_with_constants` remain open |

## CHANGED OR ADDED RESULTS

- `res:P7.S7.R33.L23` — added (proposition, proof open): internal bounds and admission package for the symbol module (`SelectionLemmas.AdmB` and the internal estimates `restDeg`, `generator_modulo_uniformiser_of_adm`, `restLam_of`, `restSum`, `restMem_of`, `restInd`, `good_path_weight`, `restMon` of `secondPartClosed`).
- `res:P7.S7.R33.L24` — added (lemma, proved): saturated symbol submodule from the residue rank (`SelectionLemmas.Conclusion2` via `second_estimate_of_rank_bound`, `restSel`, `restRank_of`, `restCount_of`, `restSeg_of`, `restPad`).
- `res:P7.S7.R33.L14` — changed (proposition, proof added): statement unchanged; full proof of `Pf14.symbol_space_at` from `L24` added (Pass 2 referee fixed `letters_card_le` bound wording to "at most once").
- `res:P7.S7.R33.L25` — added (proposition, proof open): localiser degree and symbol-monoid realisability (`Pf14.spdeg`, `Pf14.eSP_off`, `GeneratorSpanInclusion`, `GeneratorImageIsSymbol`, `RestMon`, `Pf14.SyS_compZ`; Pass 2 referee fixed witness multidegree $\mathsf d'+\mathsf d_0$ in `(ii)`).
- `res:P7.S7.R33.L15` — changed (proposition, proof added): statement unchanged; full proof of `Pf14.sources_realisable_holds` / `symbol_realisable_general_rank` / `exists_pol_family_of_mem_gen_of_vsDeg_le` from `L25` added (Pass 2 referee added $w$-denominator clearing in multiplication closure).
- `res:P7.S7.R33.L26` — added (proposition, proof open): tensor-operator adjointness (`TestSideCounting.TenOp`, `TestSideWords.tensor_operators_holds`).
- `res:P7.S7.R33.L27` — added (lemma, proved): operator closure and dual-lattice transport (`opFAt_of_ten`, `tsOpAt_of`, `test_side_explicit_identification`).
- `res:P7.S7.R33.L28` — added (lemma, proved): dual surjectivity and conductor size bound (`ontoAll`, `sizeStep`, `log_size_bound_le`, `num_size2`).
- `res:P7.S7.R33.L29` — added (lemma, proved): peeling the special coordinates and test-side reduction (`pairAt_of_tsop`, `rhoAtG_of_pair`, `rhoStep_of_top`, `rho_peel`, `cloudBAt_of_rho`; Pass 2 referee wrote out the duality derivation before `HL_refl`).
- `res:P7.S7.R33.L20` — changed (proposition, proof added): statement unchanged; full proof from `L27`–`L29` (modulo `L26`) with $C_K=4, C_\Lambda=2$ added.
- `res:P7.S7.R33.L30` — added (proposition, proof open): dual-side membership, signed-chain diagonal estimate, and localiser/Gram packages (`RestMEM`, `Proposition5Gram`, `SourceCleaning.aux₃` / `OneSidedLemma4`, `PlaneGramData.aux₃` / `PlaneGram.stmt`; Pass 2 referee fixed `(i)` to state $\forall C_H\ge 26$ matching `plane_gram_of_admitted` and made $\sigma\in\mathrm{Pol}_{\mathsf d}\cap O[\mathbf X]$ explicit).
- `res:P7.S7.R33.L31` — added (lemma, proved): projection-derivative transfer and normal-degree truncation (`nsStep_of`, `xiAtP_of_NS`, `restXiP_of_NS`, `restXiN_of_P`, `restND_of_adm`, `restXi_of`, `xiAt_of`; Pass 2 referee aligned Step 1 directly to $C_H=26$).
- `res:P7.S7.R33.L32` — added (lemma, proved): dual-side realisability and Fock-to-edge test functionals (`realAt_gen`, `realStep`, `one_sided_lemma4_realisable`, `restFlat_of`).
- `res:P7.S7.R33.L21` — changed (proposition, proof added): statement unchanged; proof from `L31`, `L32` (modulo `L30`) added.
- `rem:P7.S7.R33.formal` — changed (remark, items (1) and (2)): updated for the `P7_S7_e` Pass-2 fields and the Pass-2 core propositions.
- `rem:P7.S7.R33.ledger` — changed (remark): rewritten to list only the four remaining core propositions (`L23`, `L25`, `L26`, `L30`) and the non-`R40` clauses of the admissibility package.

## STILL OPEN

`rem:P7.S7.R33.ledger` (one Ledger remark, five items):
1. `res:P7.S7.R33.L23` (`SelectionLemmas.AdmB` 13 clauses, of which 3 are in `res:P7.S7.R40.L15` and 10 in `G.Joints` / `G.TopChoiceBounds.symbol_space_orbit_holds` / `G.rational_planes_count`; and the internal estimates of `SelectionLemmas.Pf.secondPartClosed` (906 declarations): `generator_modulo_uniformiser_of_adm` 103, `good_path_weight` 294, `restInd` 69, `restSum` 52, `restMem_of` 46, `restMon` 27, `restDeg` 23, `restLam_of` 19).
2. `res:P7.S7.R33.L25` (`Pf14.spdeg` 10, `Pf14.eSP_off`, `G.symbolGeneratorData.generator_pair_conditions_of_admitted` 12, `generator_path_homogeneous_holds` 27, `restMon` 7, `Pf14.SyS_compZ`, resting on `G.WittFrameLocaliserOrders` 433 and `G.symbolGeneratorData` 200).
3. `res:P7.S7.R33.L26` (`TestSideWords.tensor_operators_holds`, 306 declarations).
4. `res:P7.S7.R33.L30` (`PairMembershipBlocks.restMEM_of_last` 386, `Proposition5Numerics.proposition5_holds` 431, `TestSideCounting.cleaning_of_admitted`, `TestSideCounting.plane_gram_of_admitted` / `PlaneGram.stmt` 544).
5. The remaining non-`R40` clauses of `tableLineDegreeFive.admitted` in `G.second_theorem_closed_everywhere` (177 declarations: `G.tool_statements_hold` 630, `G.Joints.*`, `G.TopChoiceBounds.*`, `G.derived_statements_with_constants` 55, `G.split_theorem_with_constants` 3).

## APPENDIX A REQUESTS

None (carried forward from Pass 1: classical inputs are used via `res:P7.S7.R40.L1`, `L3`, `L12`, `L14`, `L15`, `L16`, `L25`, `res:A.3.4`, and Atiyah--Macdonald Cor.~5.8).

## REQUESTS TO OTHER FILES

- `label_index.tsv`: add new Pass-2 labels `res:P7.S7.R33.L23` to `res:P7.S7.R33.L32` (placed in order: `L23`, `L24` before `L14`; `L25` before `L15`; `L26`–`L29` before `L20`; `L30`–`L32` before `L21`).
- Carried forward from Pass 1 for `P7_S7_e.tex` (noting `P7_S7_e` Pass 2 confirmed `Model.ten_basis` / `L4`, `L5` do not assert the lower bound in their statement, so `L19` (ii) continues to cite the construction in the proof of `res:P7.S7.R40.L4`): `res:P7.S7.R40.R2` item (L2) and `res:P7.S7.R40.R1`.

## EDITORS' ITEMS

- Pass-2 request from `P7_S7_e.closure.md` (`rem:P7.S7.R33.formal` (2) and `rem:P7.S7.R33.ledger` (D)/(E)): applied; `rem:P7.S7.R33.formal` (1)–(2) and `rem:P7.S7.R33.ledger` (E) now cite `res:P7.S7.R40.L31` (Top), `res:P7.S7.R40.L18` with `L24`, `res:P7.S7.R40.L32`, `res:P7.S7.R40.L19` with `L30`, and `res:P7.S7.R40.L25`.
- All Pass-1 editors' items remain satisfied (zero Lean identifiers in statements; no new notation clashes with C.2; exact Lean hypotheses and totality conventions explicit).
