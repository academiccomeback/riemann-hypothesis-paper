# Closure report, third closing pass (6 Dec 2026): P6_S6_e (unit P6.S6.R42, the family laws hold for the true geometry)

Ledger remarks before this pass: 7 (`res:P6.S6.R42.L8led`, `L9led`, `L12led`, `L13led`, `L14led`, `L15led`, `res:P6.S6.R42.Ledger`).
Ledger remarks after this pass: 2 (`res:P6.S6.R42.L13led`, `res:P6.S6.R42.Ledger`).
Five Ledger remarks (`L8led`, `L9led`, `L12led`, `L14led`, `L15led`) are completely closed and converted to non-Ledger `[Formal sources of ...]` remarks (keeping their `\label` intact so `P16_S13_a.tex` has zero dangling references).
Build: `build_section.py ... --name P6_S6_e_close3`: OK, 82 pages (was 47; +35 pages), 0 undefined control sequences, 0 multiply defined labels, 0 missing characters in `main.log`, 0 raw non-ASCII characters, pure CRLF line endings, every `\cref`/`\eqref` resolves in `P6_S6_e.tex` or `label_index.tsv`.
Backups of prior reports remain untouched in `reviews/closure_pass1/` and `reviews/closure_pass2/`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S6.R42.Ledger | Unfolding of type data, shape condition, local group data, G-pins and local group reading (`TDat`, `PreT`, `ShapeOff`, `GLoc`, `GPin`, `LocalGroupReading`, `SplitPt`, `Frame`, `Pair`, `gluedS`, `FF`/`FFStar`/`dia`/`sOp`) | 4 | Added Definition `res:P6.S6.R42.L24` |
| res:P6.S6.R42.L8led | (A) Existence of translates of placed framed Bessel data (`exists_isAt_of_placed_framed`, 457) | 4 | Added Lemma `res:P6.S6.R42.L25` (matching `PlacedAlt` without `PrimTop`); updated `L8`(A) |
| res:P6.S6.R42.L8led | (D1), (D2) Central ratio lattice stabilisation and trivial reductions (`placed_bessel_pair_relation_alt` 206, `placed_bessel_pair_identity_alt` 51) | 4 | Added Lemma `res:P6.S6.R42.L26` (matching `PlacedConditions`); updated `L8`(D); closed `L8led` (converted to `[Formal sources]`) |
| res:P6.S6.R42.L9led | Standard true family geometry and template type data (`all_true_family_geometry_alt` 138, `all_true_family_geometry_column_alt` 196) | 4 | Added Lemma `res:P6.S6.R42.L27` |
| res:P6.S6.R42.L9led | Strong approximation for SU in `SplitDec.exists_rat_split_stab` (used in `L27`) | 2 | Cited `res:A.4.4` |
| res:P6.S6.R42.L9led | Extension of a true geometry to a coherent geometric family (`GeoExists.core_data_of_point`, 386) | 4 | Added Lemma `res:P6.S6.R42.L28`; upgraded `L9` proof; closed `L9led` (converted to `[Formal sources]`) |
| res:P6.S6.R42.L12led | (4) Vacuum law (PL6) from lattice shape (`seeSawUnfoldedVacuaOfShape_proof` via `flatVac`, `contr_comb_main`, `lastVac`) | 4 | Added Lemma `res:P6.S6.R42.L29` |
| res:P6.S6.R42.L12led | (3) Unramified support law (PL3) from lattice shape (`seesaw_support_off_level_of_lattice_shape` 83 via `suppFirst_all`, `suppSecond_holds`) | 4 | Added Lemma `res:P6.S6.R42.L30` |
| res:P6.S6.R42.L12led | (2) G-place support and value laws (PL4)--(PL5) (`seeSawUnfolded_support_and_value_at_fixed_level` 196 via `gValue_common`, `gsupp_of_local`) | 4 | Added Lemma `res:P6.S6.R42.L31` |
| res:P6.S6.R42.L12led | (1) Level-prime law (PL7) for all tuples (`seesaw_levelPrime_law_all_tuples` 568 via `lawLevelPrime_double`, `TLastAll.main`) | 4 | Added Lemma `res:P6.S6.R42.L32`; updated `L12` proof; closed `L12led` (converted to `[Formal sources]`) |
| res:P6.S6.R42.L13led | (I2) Root-of-unity chart rescaling for quadratic-extension reads (`true_geometry_row_pair_relation_alt_alt_alt` / `dat_exists`) | 4 | Added Lemma `res:P6.S6.R42.L33`; updated `L13` (I2) |
| res:P6.S6.R42.L13led | (C4) First-place separation (`innerVal_iter2`) and reductions of (PL9), (PL10) (`qLast_of_pin`, `alg_of_core`, `qFin_of_pin`) | 4 | Added Lemma `res:P6.S6.R42.L34`; expanded `L13` Step (4) |
| res:P6.S6.R42.L13led | Routine local integrability, compactness, and off-place commutation checks (`twistPlace_normalisedCombinations_preserve_thetaFunctions`, `lastDoubleThetaLift_integrable_linear`, `twistChainLevelProductOverPlaces_compact_open`, `heisenbergComb_awayFromPlace_keeps_vacuum`, etc.) | 3 | Verified `sig`, delegated with `\LeanRef` in `L34` and `L13` Step (4) |
| res:P6.S6.R42.L13led | Local twist-place constructions ((I1), local inputs of (I2), (I3)--(I6), (C1)--(C3)/(C5)/(C6)/(C9)) and single-place local integral evaluations (`splitPlaceDoubleStepLocalIteratedIntegral_proof`, `seeSaw_last_two_steps_all_twist_places`, `firstVariable_support_finite_cells_at_twist_places`, Fubini auxiliaries; ~2,600 decls) | 5 | Kept honest shortened `res:P6.S6.R42.L13led` |
| res:P6.S6.R42.L14led | Local level matching (130) and reduction-level character comparison (36) at level 0 (`true_geometry_local_data_alt`, `true_geometry_reduction_level_alt`) | 4 | Added Lemma `res:P6.S6.R42.L35`; updated `L14` proof; closed `L14led` (converted to `[Formal sources]`) |
| res:P6.S6.R42.L15led | Quadratic family level identity (`quadratic_family_level_identity_alt` 41) | 4 | Added Lemma `res:P6.S6.R42.L36`; updated `L15` Step 3 |
| res:P6.S6.R42.L15led | Non-zero scalars and root-of-unity ratios (`nonzero_scalars_roots_of_unity_alt` 233) | 4 | Added Lemma `res:P6.S6.R42.L37`; updated `L15` Steps 2--3 |
| res:P6.S6.R42.L15led | Unfolding of real archimedean data and class pin data (`ClsPinD`, `RealD`, `ClsK`, `ClsT`) | 4 | Added Definition `res:P6.S6.R42.L38` |
| res:P6.S6.R42.L15led | Class pin data for true families (`cls_pin_d_of_true_family` 519) | 4 | Added Lemma `res:P6.S6.R42.L39`; updated `L15` Step 4 |
| res:P6.S6.R42.L15led | Family laws (KerX), (PerX), (RdX) from class pin data (`seeSawKernelLiftCombination_of_definiteClassData`, `seeSawLastPeriodFactorization_of_classData`, `seeSaw_scalarForms_continuous_automorphic_central`) | 4 | Added Lemma `res:P6.S6.R42.L40`; updated `L15` Step 4 |
| res:P6.S6.R42.L15led | Unitarity of ramified operators, kernel pullback, tail reading, lift commutation, and kernel unramifiedness (`ramUnitary_holds`, `seeSawTuple_kernelBack_of_classKernelData`, `lastPeriodClasses_give_tailReading`, `definiteLift_comm_levelPrimeOperators`, `type_data_local_relation_alt`) | 4 | Added Lemma `res:P6.S6.R42.L41`; updated `L15` Step 6 |
| res:P6.S6.R42.L15led | Unit shift relation and commutation link (LC) (`type_data_unit_shift_relation_alt` 145) | 4 | Added Lemma `res:P6.S6.R42.L42`; updated `L15` Step 6; closed `L15led` (converted to `[Formal sources]`) |
| res:P6.S6.R42.Ledger | Bottom hypotheses (B1)--(B7), `HypothesisAtPackage`, `LevelHypothesis` (L1)--(L3), and template predicates `TC.{Laws,Pins,Law0,IsTw,Later}` | 1 | Cited `res:P6.S6.R44.L1` (`P6_S6_g.tex`) and `res:P14.S2.R31b.L1` (`P14_S2_j.tex`) in `res:P6.S6.R42.Ledger` |
| res:P6.S6.R42.Ledger | First-level unfolding of `(W2)`--`(W5)`, `QLevAlt`, `RationalVectorCondition`, `VectorFunctionCondition`; remaining twist-place sub-records and (W6) recursion | 5 | Updated `res:P6.S6.R42.Ledger` to reflect closures and record only what genuinely remains open |

Counts: kind 1: 1; kind 2: 1; kind 3: 1; kind 4: 19; kind 5: 2 (24 items).

## CHANGED OR ADDED RESULTS

- res:P6.S6.R42.L24 added: definition of split points, local frames, lattice pairs, type data, pre-type and shape conditions, local group data, G-pins and local group reading (Lean root `GlobalTheory.SeeSaw.TDat`, with `PreT`, `ShapeOff`, `GLoc`, `GPin`, `LocalGroupReading`).
- res:P6.S6.R42.L25 added: existence of translates of placed framed Bessel data under `PlacedAlt` (Lean root `GlobalTheory.T.exists_isAt_of_placed_framed`).
- res:P6.S6.R42.L26 added: lattice stabilisation and trivial level-place reductions for central ratios of translates under `PlacedConditions` (Lean root `GlobalTheory.T.placed_bessel_pair_relation_alt`, with `placed_bessel_pair_identity_alt`).
- res:P6.S6.R42.L27 added: standard true family geometry and template type data using `res:A.4.4` (Lean root `GlobalTheory.T.all_true_family_geometry_alt`, with `all_true_family_geometry_column_alt`).
- res:P6.S6.R42.L28 added: extension of a true geometry to a coherent geometric family (Lean root `GlobalTheory.GeoExists.core_data_of_point`).
- res:P6.S6.R42.L29 added: the vacuum law (PL6) from lattice shape (Lean root `GlobalTheory.T.seeSawUnfoldedVacuaOfShape_proof`).
- res:P6.S6.R42.L30 added: the unramified support law (PL3) from lattice shape (Lean root `GlobalTheory.T.seesaw_support_off_level_of_lattice_shape`).
- res:P6.S6.R42.L31 added: the G-place support and value laws (PL4)--(PL5) (Lean root `GlobalTheory.T.seeSawUnfolded_support_and_value_at_fixed_level`).
- res:P6.S6.R42.L32 added: the level-prime law (PL7) for all tuples (Lean root `GlobalTheory.T.seesaw_levelPrime_law_all_tuples`).
- res:P6.S6.R42.L33 added: root-of-unity chart rescaling for quadratic-extension reads (Lean root `GlobalTheory.T.true_geometry_row_pair_relation_alt_alt_alt`).
- res:P6.S6.R42.L34 added: last-step law (PL9) and finite cells (PL10) from twist-place factorisation (Lean roots `GlobalTheory.T.seeSawIteratedIntegralLawLastSteps_of_localFactorisation`, `GlobalTheory.T.seeSawFiniteCells_at_twistPlaces_of_localFactorisation`).
- res:P6.S6.R42.L35 added: local level matching and character comparison at level 0 (Lean roots `GlobalTheory.T.true_geometry_local_data_alt`, `GlobalTheory.T.true_geometry_reduction_level_alt`).
- res:P6.S6.R42.L36 added: quadratic family level identity (Lean root `GlobalTheory.T.quadratic_family_level_identity_alt`).
- res:P6.S6.R42.L37 added: non-zero scalars and root-of-unity ratios for step vectors (Lean root `GlobalTheory.T.nonzero_scalars_roots_of_unity_alt`).
- res:P6.S6.R42.L38 added: definition of real archimedean data, class kernel data, class top data and class pin data (Lean root `GlobalTheory.SeeSaw.ClsPinD`, with `RealD`, `ClsK`, `ClsT`).
- res:P6.S6.R42.L39 added: class pin data for a true family (Lean root `GlobalTheory.T.cls_pin_d_of_true_family`).
- res:P6.S6.R42.L40 added: the family laws (KerX), (PerX) and (RdX) from class pin data (Lean roots `GlobalTheory.T.seeSawKernelLiftCombination_of_definiteClassData`, `GlobalTheory.T.seeSawLastPeriodFactorization_of_classData`, `GlobalTheory.T.seeSaw_scalarForms_continuous_automorphic_central`).
- res:P6.S6.R42.L41 added: unitarity of ramified operators, kernel pullback, tail reading, lift commutation and kernel unramifiedness (Lean roots `GlobalTheory.FinPl.RamUnit.ramUnitary_holds`, `GlobalTheory.T.seeSawTuple_kernelBack_of_classKernelData`, `GlobalTheory.T.lastPeriodClasses_give_tailReading`, `GlobalTheory.T.definiteLift_comm_levelPrimeOperators`, `GlobalTheory.T.type_data_local_relation_alt`).
- res:P6.S6.R42.L42 added: unit shift relation and the commutation link (LC) (Lean root `GlobalTheory.T.type_data_unit_shift_relation_alt`).

No existing numbered theorem/lemma/definition statement was altered. Unchanged statements whose proofs or remarks were updated: `res:P6.S6.R42.L8` (`L8led` closed), `res:P6.S6.R42.L9` (`L9led` closed), `res:P6.S6.R42.L12` (`L12led` closed), `res:P6.S6.R42.L13` (`L13led` shortened), `res:P6.S6.R42.L14` (`L14led` closed), `res:P6.S6.R42.L15` (`L15led` closed), `res:P6.S6.R42.Ledger` (tightened).

## STILL OPEN

- res:P6.S6.R42.L13led; local twist-place constructions of the column data of a true geometry ((I1), the three local inputs of `L33` for (I2), (I3)--(I6), and the twist-local sources of (C1)--(C3), (C5), (C6), (C9)), together with the single-split-place local iterated-integral evaluation, the local last-two-steps identity, the local finite-cell support theorem and the Fubini/product auxiliaries of Step (4); Lean entry points `GlobalTheory.T.exists_quadratic_extension_reads_of_true` (357), `GlobalTheory.T.true_geometry_row_pair_relation_alt_alt` (303), `GlobalTheory.T.true_geometry_twist_quadratic_level_alt` (2), `GlobalTheory.T.true_geometry_row_pair_property_alt` (69), `GlobalTheory.T.true_geometry_exists_volume_data_alt` (309), `GlobalTheory.T.true_geometry_exists_kernel_alt`, `GlobalTheory.T.true_geometry_twist_local_value_alt`, `GlobalTheory.T.true_geometry_joint_twist_relation_alt` (91), `GlobalTheory.T.true_geometry_joint_twist_identity_alt` (90), `GlobalTheory.T.true_geometry_joint_twist_bound_alt` (67), `GlobalTheory.T.true_geometry_quadratic_twist_level_alt` (36), `GlobalTheory.T.chainKernel_preserves_ramifiedForms_liveCharts` (126), `GlobalTheory.T.splitPlaceDoubleStepLocalIteratedIntegral_proof` (227), `GlobalTheory.T.seeSaw_last_two_steps_all_twist_places` (82), `GlobalTheory.T.firstVariable_support_finite_cells_at_twist_places` (67), and the Step (4) product/Fubini auxiliaries (~310); total about 2,600 declarations.
- res:P6.S6.R42.Ledger; statement-level summary remark pointing to `res:P6.S6.R42.L13led` (~2,600 declarations) and noting that only the deep twist-place sub-records (`QuadraticExtensionData`, `QStep`, `QAt`, `TwDat`, `PinChL`, `PinTopL`, `FamilyColumnCondition`) and the indefinite realisation recursion of (W6) remain recorded by role.

## APPENDIX A REQUESTS

none

## REQUESTS TO OTHER FILES

- `P16_S13_a.tex` (appendix table of results): add rows for the 19 new results `res:P6.S6.R42.L24` through `res:P6.S6.R42.L42`, and update the titles/descriptions of `res:P6.S6.R42.L8led`, `L9led`, `L12led`, `L14led`, `L15led` (now closed `[Formal sources]` remarks, labels retained).
- `reviews/label_index.tsv` (generated index): register the 19 new numbered labels `res:P6.S6.R42.L24` to `res:P6.S6.R42.L42` (definitions `L24`, `L38`; lemmas `L25`--`L37`, `L39`--`L42`) and the new equation labels `eq:P6.S6.R42.L33.ind`, `eq:P6.S6.R42.L40.avg`, `eq:P6.S6.R42.L40.br`, `eq:P6.S6.R42.L42.stepC`, `eq:P6.S6.R42.L42.commX`.

## EDITORS' ITEMS

- Pass 2 open statement items (`TDat`, `PreT`, `ShapeOff`, `GLoc`, `GPin`, `LocalGroupReading`, `ClsPinD`, `RealD`, `ClsK`, `ClsT`): unfolded in full in Definitions `res:P6.S6.R42.L24` and `res:P6.S6.R42.L38`; `BottomHypotheses`, `HypothesisAtPackage`, `LevelHypothesis` and `TC.*` cited from `res:P6.S6.R44.L1` and `res:P14.S2.R31b.L1`; `(W2)`--`(W5)`, `QLevAlt`, `RationalVectorCondition` and `VectorFunctionCondition` unfolded in `res:P6.S6.R42.Ledger`.
- Cross-file reference safety: `P16_S13_a.tex` cites `L8led`, `L9led`, `L12led`, `L14led`, `L15led`, so those five labels were preserved on brief non-Ledger `[Formal sources]` remarks.
- Intro paragraph and `res:P6.S6.R42.Ledger` updated so no sentence refers to closed Ledger items as unproved.
