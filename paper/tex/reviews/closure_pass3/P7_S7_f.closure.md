# Closure report (Pass 3): P7_S7_f (unit P7.S7.R33, Local Theorem II, small primes)

File: `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_f.tex`.
Build (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S7_f.tex" --name P7_S7_f_close3`): **OK**, 70 pages (46 before Pass 3, **+24 pages**), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 6pt), 0 `Missing character` warnings in `main.log`, 0 non-ASCII characters in `P7_S7_f.tex`, 0 `\texttt` in theorem-like statements, 117 undefined references (all to labels of other files present in `label_index.tsv`; `missing = []`), 48 local labels (0 duplicates, 0 clashes with `label_index.tsv`). All 419 unique Lean names in `\Lean{...}` and `\LeanRef{...}` exist in the declaration index.

Summary: Pass 3 completely closed two of the five Pass-2 open items (`res:P7.S7.R33.L26` unconditionally via `L39`–`L40`, also closing `res:P7.S7.R33.L20` unconditionally; and `res:P7.S7.R33.L25` via `L35`–`L38`, closing `res:P7.S7.R33.L15` modulo the five tool clauses `(Adm6)`–`(Adm9)`, `(Adm11)` in item `(C)`), closed the source-cleaning realisability half of `res:P7.S7.R33.L30` (i) via `L41` modulo `(C)`, closed `res:P7.S7.R33.L23` (ii)(a), the Grassmannian bound of `L23` (i), and the coarse residue-rank reduction of `L23` (ii)(b) via `L33`–`L34`, restored the accidentally missing Pass-2 proof of `res:P7.S7.R33.L20`, and cleaned up stale text in `L7`, `rem:P7.S7.R33.formal`, and `rem:P7.S7.R33.ledger`. No existing printed statement was altered.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P7.S7.R33.ledger | Pass-2 (A) `res:P7.S7.R33.L23` (`AdmB` + `secondPartClosed`, 906 decls) | (4) real argument + (5) narrowed open | added `L33` (proving `L23` (ii)(a) and Grassmannian bound of `L23` (i) unconditionally) and `L34` (proving $\bar{\mathfrak D}_{\rm co}\ne 0$, padding/admissibility, coarse residue-rank bound, and monomial residue-class count); narrowed to `rem:P7.S7.R33.ledger` (A) (5 internal segment sub-cones, ~564 decls, + 9 non-`R40.L15`/non-Grassmannian clauses of `AdmB`) |
| rem:P7.S7.R33.ledger | Pass-2 (B) `res:P7.S7.R33.L25` (`spdeg`, `eSP_off`, `WittFrameLocaliserOrders`, `symbolGeneratorData`, ~633 decls) | (4) real argument | **CLOSED**: added `L35`–`L38` and complete proof of `L25` (`(i)`, `(ii)(a)`, `(ii)(c)`, `(iii)` unconditional; `(ii)(b)` via `L38` from `(Adm6)`–`(Adm9)`, `(Adm11)` in `(C)`); dropped item (B) |
| rem:P7.S7.R33.ledger | Pass-2 (C) `res:P7.S7.R33.L26` (`TestSideWords.tensor_operators_holds`, 306 decls) | (4) real argument | **CLOSED UNCONDITIONALLY**: added `L39` (bihomogeneous symbol proof of `OpBound`) and `L40` (row-operator intertwining and `OnePos`), proved `L26` completely, and restored the missing unconditional proof of `L20`; dropped item (C) |
| rem:P7.S7.R33.ledger | Pass-2 (D) `res:P7.S7.R33.L30` (`cleaning_of_admitted`, `plane_gram_of_admitted`/`PlaneGram.stmt` 544, `restMEM_of_last` 386, `proposition5_holds` 431) | (4) real argument + (5) narrowed open | added `L41` proving the source-cleaning realisability half of `L30` (i) modulo `(C)`; narrowed to `rem:P7.S7.R33.ledger` (B) (`PlaneGram.stmt` 544, `restMEM_of_last` 386, `proposition5_holds` 431; ~1,361 decls) |
| rem:P7.S7.R33.ledger | Pass-2 (E) non-`R40` clauses of the 37-clause admissibility package (`tool_statements_hold` 630, `Joints`, `TopChoiceBounds`, `derived_statements_with_constants` 55, `split_theorem_with_constants` 3) | (5) narrowed open | renumbered as `rem:P7.S7.R33.ledger` (C); checked `P7_S7_g.tex` (`res:P7.S7.R13.L30`/`Ledger`) and cross-referenced it while honestly keeping `tool_statements_hold` and the orbit translations open |

## CHANGED OR ADDED RESULTS

- `res:P7.S7.R33.L33` — added (lemma, proved unconditionally): normal-degree bound and Grassmannian cardinality bound (`SelectionLemmas.Pf.restDeg`, `G.rational_planes_count`, `G.gauss_binomial_ge`).
- `res:P7.S7.R33.L34` — added (lemma, proved): coarse residue-rank reduction of the symbol module (`SelectionLemmas.Pf.restRank_of`, `restCount_of`, `restSeg_of`, `discriminant_nonzero_mod_uniformiser`, `restPad`, `restLam_of`, `restMon`, `residueClassLowerBound`).
- `res:P7.S7.R33.L23` — changed (proposition, proof added for `(ii)(a)`, 4 clauses of `(i)`, and reduction of `(ii)(b)`): statement unchanged; status line and proof added from `L33`, `L34`, and `res:P7.S7.R40.L15`.
- `res:P7.S7.R33.L35` — added (lemma, proved unconditionally): off-plane vanishing and on-plane expansion of the frame localiser (`WittFrameLocaliserOrders.localiser_vanishing_off_plane`, `localiser_expansion_lemma`).
- `res:P7.S7.R33.L36` — added (lemma, proved unconditionally): order-one keys for normal variables (`WittFrameLocaliserOrders.keys_vanish_modulo_uniformiser`, `firstKeyMinor`, `pairingKey`).
- `res:P7.S7.R33.L37` — added (lemma, proved unconditionally): iterative symbol cleaning and realisability of key-product symbols (`symbolGeneratorData.core`, `WittFrameLocaliserOrders.clean_symbol_order`, `bc_claim'`).
- `res:P7.S7.R33.L38` — added (lemma, proved from `(Adm6)`–`(Adm9)`, `(Adm11)`): segment generators and path-polynomial symbols (`symbolGeneratorData.generator_pair_conditions_of_admitted`, `generator_path_homogeneous_holds`, `key_polynomial_leading_part`, `segment_substitution_weighted_homog`).
- `res:P7.S7.R33.L25` — changed (proposition, complete proof added): statement unchanged; proved `(i)` (`spdeg`, `eSP_off`, `eSP_le`), `(ii)(a)` (`mn_main`, `restMon`), `(ii)(b)` (`L38`), `(ii)(c)` (kept), and `(iii)` (`L37`).
- `res:P7.S7.R33.L39` — added (lemma, proved unconditionally): operator-word bound via bihomogeneous symbols (`TestSideWords.operator_weight_bound_holds`, `operator_words_bound`, `PI.OpWords.*`).
- `res:P7.S7.R33.L40` — added (lemma, proved unconditionally): row-operator intertwining and one-position adjointness (`TestSideWords.onePos_of_OB`, `TestSideCounting.onePos_of_opBound`, `row_letter_rule`, `rowWtSpan_of`).
- `res:P7.S7.R33.L26` — changed (proposition, complete unconditional proof added): statement unchanged; proved `TestSideWords.tensor_operators_holds` from `L40` by block factorization of the Fock pairing and tensor operators.
- `res:P7.S7.R33.L20` — changed (proposition, missing proof restored): statement unchanged; replaced stale Pass-1 "not reconstructed" line with complete unconditional proof ($C_K=4, C_\Lambda=2$) from `L28` (ii), `L29`, and `L26`.
- `res:P7.S7.R33.L41` — added (lemma, proved from `(Adm6)`–`(Adm9)`, `(Adm11)` and field multidegree divisibility): dual-side realisability from the source-cleaning package (`TestSideCounting.one_sided_lemma4_of_admitted_lemmas`, `Pf14.hypII_at`, `restGeomU`, `dv_segment`, `restPh`, `powerSplit`).
- `res:P7.S7.R33.L30` — changed (proposition, proof of source-cleaning clause of `(i)` added): statement unchanged; updated status note and proved the source-cleaning realisability half of `(i)` from `L41`.
- `res:P7.S7.R33.L7` — changed (lemma, proof wording updated): statement unchanged; updated opening and closing sentences of the proof (removed stale claim that `L14, L15, L20, L21` were not reconstructed).
- `rem:P7.S7.R33.formal` — changed (remark, item `(1)`): updated references to the narrowed Ledger remark `rem:P7.S7.R33.ledger` (C).
- `rem:P7.S7.R33.ledger` — changed (remark): narrowed from 5 open items to 3 (`(A)` remaining `L23`, `(B)` remaining `L30`, `(C)` non-`R40` admissibility package).

## STILL OPEN

`rem:P7.S7.R33.ledger` (one Ledger remark, three narrowed items):
- **(A) Remaining internal sub-cones of `res:P7.S7.R33.L23`**: the 9 clauses of `Formalism.MainNotions.SelectionLemmas.AdmB` outside `res:P7.S7.R40.L15` and `L33` (i) (supplied via `(C)` from `G.Joints` and `G.TopChoiceBounds.symbol_space_orbit_holds`), plus 5 internal segment sub-cones of `SelectionLemmas.Pf.secondPartClosed`: `good_path_weight` (294 declarations), `generator_modulo_uniformiser_of_adm` (103), `restInd` (69), `restSum` (52), `restMem_of` (46) (total ~564 declarations).
- **(B) Remaining internal sub-cones of `res:P7.S7.R33.L30`**: `Formalism.MainNotions.TestSideCounting.plane_gram_of_admitted` via `Formalism.MainNotions.PlaneGram.stmt` (544 declarations, signed-chain Gram clause of `(i)`), `Formalism.MainNotions.PairMembershipBlocks.restMEM_of_last` (386 declarations), and `Formalism.MainNotions.Proposition5Numerics.proposition5_holds` (431 declarations) (total ~1,361 declarations).
- **(C) Non-`R40` clauses of the admissibility package**: inside `Formalism.MainNotions.G.second_theorem_closed_everywhere` (177 declarations), `Formalism.MainNotions.G.tool_statements_hold` (630 declarations, supplying `(Adm4)`–`(Adm11)`, `(Adm15)` of `res:P7.S7.R40.D1` and `ConclusionE`; cf. `res:P7.S7.R13.L30` and `res:P7.S7.R13.Ledger`) and the orbit-level translations in `Formalism.MainNotions.G.Joints`, `Formalism.MainNotions.G.TopChoiceBounds`, `derived_statements_with_constants` (55), and `split_theorem_with_constants` (3).

## APPENDIX A REQUESTS

none

## REQUESTS TO OTHER FILES

- `label_index.tsv`: add the 9 new Pass-3 labels `res:P7.S7.R33.L33` through `res:P7.S7.R33.L41` (placed in order: `L33`, `L34` before `L23`; `L35`–`L38` before `L25`; `L39`, `L40` before `L26`; `L41` before `L30`).
- Carried forward from Pass 1/Pass 2 for `P7_S7_e.tex`: `res:P7.S7.R40.R2` item (L2) and `res:P7.S7.R40.R1`.

## EDITORS' ITEMS

- Restored the missing proof of `res:P7.S7.R33.L20` (Pass 2 closure report had listed `L20` as proved, but `P7_S7_f.tex` still contained the Pass-1 "not reconstructed" stub) and removed the stale opening sentence of `res:P7.S7.R33.L7` (which still claimed `L14, L15, L20, L21` were not reconstructed).
- Removed 3 pre-existing raw Unicode en-dashes (`–` -> `--`) in `P7_S7_f.tex`, achieving 0 non-ASCII characters and 0 `Missing character` warnings.
- Verified statement fidelity for all 9 newly added lemmas (`L33`–`L41`) against their first Lean roots (making truncated `\mathbb N` subtraction, `\log_p 0 = 0`, `2\le\varrho\le\mathsf k`, `e_\gamma\in\N`, and `one_sided_lemma4_of_admitted_lemmas` as first root of `L41` explicit).
