# Closure report, fourth closing pass (9 Dec 2026): P6_S6_e (unit P6.S6.R42, the family laws hold for the true geometry)

Ledger remarks before this pass: 6 (`res:P6.S6.R42.L8led`, `L9led`, `L12led`, `L13led`, `L15led`, `res:P6.S6.R42.Ledger`).
Ledger remarks after this pass: 6 (the same labels). No remark could be removed whole. Of the 68 Lean entry points the six remarks named, 10 were resolved in this pass (5 written as new lemmas with proofs, 4 found written in other files and cited after reading the printed statements, 1 a routine verification read in full); 58 remain named as open.
Build: `build_section.py ... --name P6_S6_e_close4`: OK, 98 pages (was 86; +12 pages), 0 undefined control sequences, 0 multiply defined labels, ASCII only, CRLF line ends kept, every `\cref`/`\eqref` target is in `P6_S6_e.tex` or in `label_index.tsv`, every Lean name printed in the file exists in the declaration index.
Scratch directory: `paper/tex/build/scratch_close4_P6_S6_e/` (the original file is kept there as `P6_S6_e.orig.tex`; the patches `patch1.py` to `patch8.py` and the inserted blocks `blk_*.tex` reproduce the edit).

## ITEMS

| Ledger label | item or entry point | kind | action |
|---|---|---|---|
| res:P6.S6.R42.L12led | (a) `GlobalTheory.ContrComb.contr_comb_main` (41) | 1 | cited `res:P6.S7.R18.L26`(c) in the proof of `res:P6.S6.R42.L29`, Step 2; item dropped |
| res:P6.S6.R42.L12led | (a) `GlobalTheory.LastVacPf.lastVac` (21) | 1 | cited `res:P6.S7.R18.L27` (and `res:P6.S7.R18.L25` for the flattenings) in the proof of `res:P6.S6.R42.L29`, Steps 1 and 3; item dropped; `L29` is now completely proved |
| res:P6.S6.R42.L12led | (b) `GlobalTheory.FinPl.suppFirst_all` (69) | 1 | cited `res:P6.S7.R18.L21` (and `res:P6.S7.R18.L22` for the second step) in the proof of `res:P6.S6.R42.L30`; item dropped |
| res:P6.S6.R42.L12led | (b) `GlobalTheory.T.threeOrbits_gluedCore_atPlace` (27) | 4 | written: new Lemma `res:P6.S6.R42.L43` with proof; used in `L30`, Step 3, Case 2; item dropped |
| res:P6.S6.R42.L12led | (b) `GlobalTheory.T.gluedPlace_doubleStep_vanish_targetCoreLattice` (29) | 5 | proof body read; it rests on five split-place theorems that are on no page of the paper; kept, with these named |
| res:P6.S6.R42.L12led | (c) `GlobalTheory.SymChain.allPositions_holds` (49), `SeeSawLaws.gsupp1_all` (14), `gsupp2_all` (5) | 5 | kept (the symmetric local datum is not defined in the paper) |
| res:P6.S6.R42.L12led | (d) `GlobalTheory.T.biVacuumOperator_zero_or_left_invertible` (30) | 4 | written: new Lemmas `res:P6.S6.R42.L44` (abstract isolation lemma) and `res:P6.S6.R42.L45` with proofs; cited in `L32`, Case 1(c) and Case 2; item dropped |
| res:P6.S6.R42.L12led | (d) `extensionByZeroAtSplitPlaces_proof` (88), `contractionOfVacuumCombinations_proof` (118), `lastSeeSawDatumAtSplitPlaces_proof` (153) | 5 | kept |
| res:P6.S6.R42.L9led | (a) `GlobalTheory.T.local_component_measure_relation_alt` (19) | 4 | written: new Lemma `res:P6.S6.R42.L46` with proof; cited in `L28`, Step 3; item dropped |
| res:P6.S6.R42.L9led | (a) `exists_lattices_goodPosition_all_places` (95), `local_component_measure_bound_alt` (77), `..._scalar_alt` (39), `..._equation_alt` (39) | 5 | kept |
| res:P6.S6.R42.L9led | (b) `GlobalTheory.T.standardPairs_exist_at_levelPrime` (20) | 4 | written: new Lemma `res:P6.S6.R42.L47` with proof; cited in the proof of `L27`(b); item dropped |
| res:P6.S6.R42.L9led | (b) `GlobalTheory.T.true_family_vacuum_data_alt` (21) | 3 | proof body read (identity and diagonal frames, entrywise checks); one explicit sentence and pointer in the proof of `L27`(a)(v); item dropped |
| res:P6.S6.R42.L9led | (b) `movedVacuum_invariant_under_singleSplitPlace` (22), `RatDec.exists_yRat_alt` (28), `RLatMove.move_main_alt` (29), `CommonVac.exists_common_vacua_alt` (30) | 5 | kept |
| res:P6.S6.R42.L8led | (b) `GlobalTheory.T.level_place_frame_exists_alt` (26) | 4 | written: new Lemma `res:P6.S6.R42.L48` with proof; cited in `L26`(i), case (1); item dropped |
| res:P6.S6.R42.L8led | (a) `LevZero.StabMatch.exists_center_stab_at_of_transport_correction` (267, incl. `T.exists_central_element_homothetic_gluedCores`, 38), `T.indexZeroLevel_generated_by_local_unipotents` (70), `RowBesChar.rowChi_conj_eq_psiBes` (36); (b) `MiTop.line_ideal_atT_alt` (77) | 5 | kept |
| res:P6.S6.R42.L15led | (c) `GlobalTheory.T.howeSpan_families_of_places` (50, inside `KJAvg.avg_span`, 51) | 1 | it is the Lean root of `res:P6.S7.R21.L6`; cited, and the remaining averaging argument of `avg_span` written in the proof of `res:P6.S6.R42.L40`(i); item dropped |
| res:P6.S6.R42.L15led | (a), (b), (c) `unitaryAverage_translate_eq_smul_branchingMap` (48), (d) | 5 | kept |
| res:P6.S6.R42.L13led | all items | 5 | kept, unchanged (not opened in this run) |
| res:P6.S6.R42.Ledger | status paragraph | n/a | rewritten to the present state; the statement paragraph (sub-records `QuadraticExtensionData`, `QStep`, `QAt`, `TwDat`, `PinChL`, `PinTopL`, `FamilyColumnCondition` and the recursion of (W6) recorded by role) is unchanged |

Counts: kind 1: 4 entry points; kind 2: 0; kind 3: 1; kind 4: 5; kind 5: 58 entry points still named; kind 6: 0.

## CHANGED OR ADDED RESULTS

- res:P6.S6.R42.L43 added: line-preserving elements at a glued place (Lean root `GlobalTheory.T.threeOrbits_gluedCore_atPlace`, `GlobalTheory.FinPl.OrbitGlued`).
- res:P6.S6.R42.L44 added: isolating a coset of a projective family of operators (Lean root `GlobalTheory.T.eq_zero_or_exists_inverse_combination_of_separating`, `GlobalTheory.isolate_abstract`).
- res:P6.S6.R42.L45 added: a bi-operator at split places is zero or left invertible on bi-vacua (Lean root `GlobalTheory.T.biVacuumOperator_zero_or_left_invertible`, `GlobalTheory.FinPl.BiInv`).
- res:P6.S6.R42.L46 added: self-dual lattices on the Bessel lines and on the cores (Lean root `GlobalTheory.T.local_component_measure_relation_alt`; stated in a stronger form, with only the hypotheses the Lean proof uses, and with the lattice exhibited; this is said in the statement).
- res:P6.S6.R42.L47 added: standard split points, frames and lattice pairs at the level prime (Lean root `GlobalTheory.T.standardPairs_exist_at_levelPrime`, `GlobalTheory.AdForm.StdEx'`).
- res:P6.S6.R42.L48 added: the line of the first isotropic vector at a level place (Lean root `GlobalTheory.T.level_place_frame_exists_alt`).
- res:P6.S6.R42.L8led changed (remark): item (b) now names only `line_ideal_atT_alt`.
- res:P6.S6.R42.L9led changed (remark): rewritten; names 8 entry points instead of 11.
- res:P6.S6.R42.L12led changed (remark): rewritten; names 7 entry points instead of 12, and the inputs of the vanishing theorem.
- res:P6.S6.R42.L15led changed (remark): item (c) now names only `unitaryAverage_translate_eq_smul_branchingMap`.
- res:P6.S6.R42.Ledger changed (remark): status paragraph rewritten.
- res:P6.S6.R42.L26 statement unchanged, proof changed: case (1) of (i) cites `L48`.
- res:P6.S6.R42.L27 statement unchanged, proof changed: (a)(v) made explicit; (b) cites `L47`.
- res:P6.S6.R42.L28 statement unchanged, proof changed: Step 3 cites `L46`.
- res:P6.S6.R42.L29 statement unchanged, proof rewritten: cites `res:P6.S7.R18.L25`, `res:P6.S7.R18.L26`, `res:P6.S7.R18.L27`.
- res:P6.S6.R42.L30 statement unchanged, proof changed from "Clauses (i) and (ii)" on: cites `res:P6.S7.R18.L21`, `res:P6.S7.R18.L22`, `res:P6.S7.R18.L25`, `res:A.5.18`, `res:A.4.40`, `L43`; the open vanishing theorem is stated in words at the place of use.
- res:P6.S6.R42.L32 statement unchanged, proof changed: Case 1(c) and Case 2 cite `L45`.
- res:P6.S6.R42.L40 statement unchanged, proof of (i) changed: the averaging argument is written and cites `res:P6.S7.R21.L6`.
- Introductory paragraph of the subsection: one sentence updated (new lemmas, `L29` complete).

## STILL OPEN

- res:P6.S6.R42.L8led; local homothety constructions, generation of the index-zero level group, Bessel-character evaluation, and the line ideal at the places dividing `T_u`; Lean entry points `GlobalTheory.LevZero.StabMatch.exists_center_stab_at_of_transport_correction` (267, including `GlobalTheory.T.exists_central_element_homothetic_gluedCores`, 38), `GlobalTheory.T.indexZeroLevel_generated_by_local_unipotents` (70), `GlobalTheory.RowBesChar.rowChi_conj_eq_psiBes` (36), `GlobalTheory.MiTop.line_ideal_atT_alt` (77, via `GlobalTheory.T.placed_bessel_away_places_alt_bis`, 67); about 450 declarations.
- res:P6.S6.R42.L9led; good-position lattices and the normal-frame verifications of (S2), (S3); invariance of the moved vacuum at a single split place; the rational Bessel/Jacobi chain; base points; common vacua; Lean entry points `GlobalTheory.T.exists_lattices_goodPosition_all_places` (95), `GlobalTheory.T.local_component_measure_bound_alt` (77), `..._scalar_alt` (39), `..._equation_alt` (39), `GlobalTheory.T.movedVacuum_invariant_under_singleSplitPlace` (22), `GlobalTheory.Fam.RatDec.exists_yRat_alt` (28), `GlobalTheory.RLatMove.move_main_alt` (29), `GlobalTheory.CommonVac.exists_common_vacua_alt` (30); about 360 declarations.
- res:P6.S6.R42.L12led; the vanishing theorem at a glued place, the symmetric-chain support theorem, and the split-place operator theorems of the level-prime law; Lean entry points `GlobalTheory.T.gluedPlace_doubleStep_vanish_targetCoreLattice` (29; inputs `GlobalTheory.T.splitPlace_lineComponents_contraction`, 85, `GlobalTheory.T.sourceLiftAtGluedPlace_proof`, `GlobalTheory.T.gluedLattice_finite_expansions_localField`, 19, `GlobalTheory.T.splitPlace_baseVacuum_datum_exists_unique`, 13, `GlobalTheory.T.splitPlace_linearModel_latticeVacuum_base`, 11), `GlobalTheory.SymChain.allPositions_holds` (49), `GlobalTheory.SeeSawLaws.gsupp1_all` (14), `gsupp2_all` (5), `GlobalTheory.T.extensionByZeroAtSplitPlaces_proof` (88), `GlobalTheory.T.contractionOfVacuumCombinations_proof` (118), `GlobalTheory.T.lastSeeSawDatumAtSplitPlaces_proof` (153); about 600 declarations.
- res:P6.S6.R42.L13led; unchanged from the third pass: local twist-place constructions of the column data ((I1), the local inputs of `L33` for (I2), (I3) to (I6), the twist-local sources of (C1) to (C3), (C5), (C6), (C9)), the single-split-place local iterated-integral evaluation, the local last-two-steps identity, the local finite-cell support theorem and the Fubini/product auxiliaries; Lean entry points as listed in the remark (30 names, among them `GlobalTheory.T.exists_quadratic_extension_reads_of_true`, 357, `GlobalTheory.T.true_geometry_row_pair_relation_alt_alt`, 303, `GlobalTheory.T.true_geometry_exists_volume_data_alt`, 309, `GlobalTheory.T.splitPlaceDoubleStepLocalIteratedIntegral_proof`, 227); about 2,600 declarations.
- res:P6.S6.R42.L15led; G-place vacuum comparison, template theta-kernel identities, the compact-unitary averaging of the last step, the step-0 Petersson norm; Lean entry points `GlobalTheory.GVecAt.datum_mid_alt` (57), `GlobalTheory.GVecAt.datum_top_alt` (50), the rest of `GlobalTheory.GVecAt.main_alt_alt` (202 in all), `GlobalTheory.T.chartLevelPair_action_finiteDatum_law` (94), `GlobalTheory.KerTup.kernel_identity_tuple` (203), `GlobalTheory.T.exists_rowForm_reading_levelForm_lastSpace` (32), `GlobalTheory.AdForm.exists_clsT_of_pinTop` (69), `GlobalTheory.T.unitaryAverage_translate_eq_smul_branchingMap` (48), `GlobalTheory.T.petersson_stepZeroScalarForms_eq_pos_mul_inner` (108); about 700 declarations.
- res:P6.S6.R42.Ledger; summary remark of the five sub-ledgers; in its statement paragraph the twist-place sub-records (`QuadraticExtensionData`, `QStep`, `QAt`, `TwDat`, `PinChL`, `PinTopL`, `FamilyColumnCondition`) and the indefinite realisation recursion of (W6) remain recorded by their role; no Lean entry point of its own.

## INHERITED

none (no remark or item of this file is open only because of another file).

## APPENDIX A REQUESTS

none

## REQUESTS TO OTHER FILES

- `reviews/label_index.tsv` (generated): register the six new labels `res:P6.S6.R42.L43` to `res:P6.S6.R42.L48` (all lemmas, file key `P6_S6_e`) and the new equation labels `eq:P6.S6.R42.L43.key`, `eq:P6.S6.R42.L44.coset`, `eq:P6.S6.R42.L45.heis`, `eq:P6.S6.R42.L45.app`, `eq:P6.S6.R42.L48.cond`, `eq:P6.S6.R42.L48.val`.
- `P16_S13_a.tex` and `P16_S15.tex` (generated tables): add rows for `res:P6.S6.R42.L43` to `L48`; the open counts of `L8led`, `L9led`, `L12led`, `L15led` change as listed under STILL OPEN.
- `P6_S7_c.tex`: no change requested. Note for its editor: `res:P6.S6.R42.L29`, `L30` now depend on `res:P6.S7.R18.L21`, `L22`, `L25`, `L26`, `L27` and on the vocabulary paragraph before `res:P6.S7.R18.L19`; that paragraph has no label, so `P6_S6_e` refers to it as "the vocabulary fixed before `res:P6.S7.R18.L19`". A label on it would make the reference exact.
- `P6_S7_d.tex`: no change requested; `res:P6.S6.R42.L40` now depends on `res:P6.S7.R21.L6`.

## EDITORS' ITEMS

- The proof of `res:P6.S6.R42.L29` printed by the third pass justified its three steps by statements about "partial Fourier transforms leaving the indicator of a self-dual lattice invariant" and "restricting to the contracted line subspace". The Lean (`GlobalTheory.SeeSaw.VacShape.vacOfShape`) does nothing of the kind: it applies three results (flattening preserves vacua, contraction of vacua is a bi-vacuum, last datum of vacua is a bi-vacuum), each proved by Heisenberg intertwining in `P6_S7_c`. The proof was rewritten accordingly; the statement is unchanged.
- In `res:P6.S6.R42.L30`, clauses (i) and (ii) were said to "follow directly"; they are now attributed to `res:P6.S7.R18.L21`(a),(c), `res:A.5.18`(a) and `res:P6.S7.R18.L25`(b), following `GlobalTheory.SeeSaw.offOfShape_of_supp`.
- `res:P6.S6.R42.L46` is stronger than its Lean root (fewer hypotheses, lattice exhibited); the referee should compare it with `GlobalTheory.CoreLat.exists_selfDual_core_alt` and check that the four hypotheses (H1) to (H4) are implied by `hIs`, `hTau`, the norm hypothesis on `a.ζ₀`, and `hLZ` with `htP`.
- `res:P6.S6.R42.L48` renders `MiTop.IsTranslate'` as "translate" (the notion defined before `res:P6.S6.R42.L25`). This identification was taken over from the third pass (which used it for `L26`) and was not re-derived here; it is marked INFERRED in the evidence file.
- In `res:P6.S6.R42.L47` the facts on `T_u` and `π_u` (prime, norm relation, coprimality, norm of the primes dividing `π_u`, complete splitting) are quoted as consequences of the template laws (`l.pr.T_prime`, `l.pr.piT_norm`, `l.pr.piT_cop`, `l.pr.vT_norm`, `St.G.record_facts`); the printed unfolding of the template laws in `res:P14.S2.R31b.L1` was not re-read in this pass.
- What a next pass should take first, by size and self-containedness (from the dependency lists read here): `GlobalTheory.SymChain.allPositions_holds` (its whole cone is 271 declarations, self-contained, but it needs the definition of the symmetric local datum on the page); `GlobalTheory.RowBesChar.rowChi_conj_eq_psiBes` (36); `GlobalTheory.T.exists_rowForm_reading_levelForm_lastSpace` (32); `GlobalTheory.RLatMove.move_main_alt` (29) and `GlobalTheory.CommonVac.exists_common_vacua_alt` (30), whose direct dependencies are small. The glued-place theorems (`Contraction`, `SourceGlued`, `VertexGlued`, `Commutation`, `LastGlued`, `RamBijective`, `OverBasic` of `Definitions/LatticeFrames/PlacesToAdeles.lean`) are one common engine behind `L12led`(b),(d) and parts of `L13led`; writing it once would close several items together.
