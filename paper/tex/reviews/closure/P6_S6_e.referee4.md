# Referee 4 (independent check, referee no. 1 of 2), 9 Dec 2026: P6_S6_e

File: `paper/tex/sections/P6_S6_e.tex` (unit P6.S6.R42). Scope: the 16 results of list 1 (statements of `L1`, `L1r`, `L24`, `L25`, `L31`, `L33` to `L39`, `L41`, `L42`; proofs of `L25`, `L31`, `L33` to `L37`, `L39`, `L41`, `L42`, `L9`, `L12`), and the Ledger remarks insofar as they concern these results. Every Lean declaration cited below was read in this run with `rhq.py`/`rhx.py`; the dumps and patch scripts are in `paper/tex/build/scratch_referee4_P6_S6_e/` (the file before this run: `P6_S6_e.orig.tex`).
Build `build_section.py ... --name P6_S6_e_ref4`: OK, 101 pages, 0 undefined control sequences, 0 multiply defined labels; all `\cref` targets are in the file or in `label_index.tsv`; CRLF line ends kept; ASCII only.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P6.S6.R42.L1 | `GlobalTheory.MiS.RealPackAlt` | EXACT | the clauses changed since 2 Dec ((b) member data, row-coherence = `GeoMeas`+`VolLast`+..., reads `ReadsG`/`HasMat`, (R1) `IsJ`/`IsTr` direction, (R3) `LevG`, (W1) `PackageHypotheses`, (W2) `ValidRealPackage`, (W5) `LevelCondition'`) and (e), (f), (g) checked field by field; (a)-(c) components recorded by role as declared in `L1r` | none |
| res:P6.S6.R42.L1r | `GlobalTheory.MiTop.famAllQ_of_allTrue_alt` | EXACT | `1 <= B.R.rS` is indeed a separate hypothesis; `r_S>=1` iff `m>=4` | none |
| res:P6.S6.R42.L24 | `GlobalTheory.SeeSaw.TDat` | WRONG | (S2) dropped the clause `GoodBF.last` (rho>0) and described `PrimAt` (psi-primitivity of consecutive isotropic columns) as "primitivity of the line vector"; `chi_{res,i}` (= `resChar`) undefined; `GLoc.Chars` characters are `C^x`-valued, printed `S^1`; the symmetric local datum `SymData` undefined and `eg/egT/cg` glossed; (S3) hom-lattices not named; (GP3) ranges and (GR5) quantifier ("for every choice of the x_i") missing; monomial stated for Hecke characters only | all corrected in place; `SymData` declared recorded by role (also in the summary Ledger) |
| res:P6.S6.R42.L25 | `GlobalTheory.T.exists_isAt_of_placed_framed` | EXACT | `Matches` = `ConjLevel` with `rowChi = star chi2`: the conjugate character is right | none |
| res:P6.S6.R42.L31 | `GlobalTheory.T.seeSawUnfolded_support_and_value_at_fixed_level` | EXACT | `WeilOK`=(PL2), `GSupp`=(PL4), `GValue`=(PL5), `withCG` | none |
| res:P6.S6.R42.L33 | `GlobalTheory.T.true_geometry_row_pair_relation_alt_alt_alt` | EXACT | stronger form `rho_j=1` stated and proved (`dat_exists` takes `fun _ => 1`) | none |
| res:P6.S6.R42.L34 | `GlobalTheory.T.seeSawIteratedIntegralLawLastSteps_of_localFactorisation` | DEVIATION | "pinned by a twist-place family" (`QPin` = exists `QFam` with `Pins`, 13 clauses) was defined nowhere in the paper | new paragraph "Twist-place families" before `L34` unfolding `QFam` and all clauses of `QFam.Pins` (`QAt` recorded by role, as already in `L13led`) |
| res:P6.S6.R42.L35 | `GlobalTheory.T.true_geometry_local_data_alt` | EXACT | -- | none |
| res:P6.S6.R42.L36 | `GlobalTheory.T.quadratic_family_level_identity_alt` | DEVIATION | same undefined notion "pinned" (`F.Pins w`) | points to the new definition |
| res:P6.S6.R42.L37 | `GlobalTheory.T.nonzero_scalars_roots_of_unity_alt` | EXACT | `RationalVectorCondition` uses `f.g.b`, `VectorFunctionCondition` uses `v.b`: equal under the vector tie | none |
| res:P6.S6.R42.L38 | `GlobalTheory.SeeSaw.ClsPinD` | WRONG | `sh(w)` is `detShift = w_N`, printed `max(0,-w_N)`; the matrix action `(A,B).P` (`mvZ`) substitutes `B^T Z A^T`, printed `B Z A`; `sub_y` (`subY`) substitutes `Z^T y^{(a)}`, printed the upper-left block of `yZ`; `vol` (`volLev`) is the measure of `U(V)(F_inf) U`, printed the measure of `U` (zero in `U(V)(A)`); `stab` (`stabOrd`) counts `gamma` with `gamma h in h U(V)(F_inf) U`, printed `U(V)(F) cap hUh^{-1}` | all five corrected; conventions now agree with `res:P6.S7.R21.L6` and with the use in `L40`, `L41` |
| res:P6.S6.R42.L39 | `GlobalTheory.T.cls_pin_d_of_true_family` | EXACT | -- | none |
| res:P6.S6.R42.L41 | `GlobalTheory.FinPl.RamUnit.ramUnitary_holds` | DEVIATION | (iii) printed under coherence of `c`, `t` and admissibility of `rho`, which `lastPeriodClasses_give_tailReading` does not need (true, weaker); (iv) omits `LiftExact D`, which `splitLiftExactConstant_proof` proves for every point (correct) | (iii) says that no coherence or admissibility is needed |
| res:P6.S6.R42.L42 | `GlobalTheory.T.type_data_unit_shift_relation_alt` | WRONG | hypothesis `Tup.KBack` contains `c_K(j) != 0 (j<m)`; the printed "kernel-pullback property of L41(ii)" is only the conclusion of (ii), so the printed statement lacked a hypothesis the proof uses (cancelling `c_K(j)`) | hypothesis `c_K(t_s)(j) != 0` for `j<m` added |

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P6.S6.R42.L25 | OPEN | minor | the outer argument follows `MiTop.exists_isAt_alt`; Step 1's local constructions (`LevZero.StabMatch.exists_center_stab_at_of_transport_correction`, 267), the generation theorem (70) and `rowChi_conj_eq_psiBes` (36) are recorded in `L8led`(a); Step 1 did not say so | one sentence at the end of Step 1 |
| res:P6.S6.R42.L31 | OPEN | blocker | Part 1 asserted the single-place value identities (`GValMid.one_place`, 7, via `LocMod.GValProof.gval_of_laws`, 6, and `LocFlat.symCollapse_of_allPositions`, 47; `LevelLast.one_place`, 4) behind the pointers `gValue_mid`/`last_value`; `L12led`(c) recorded only the support side | Part 1 now says what is asserted (and that the last-step constant is 1 in the Lean); `L12led`(c) rewritten with all entry points |
| res:P6.S6.R42.L33 | OPEN | -- | the chart rescaling (`dat_exists`) is proved on the page and the arithmetic checks; the three local inputs are recorded in `L13led`(a) | none |
| res:P6.S6.R42.L34 | OPEN | -- | the reductions follow `qLast_of_pin`/`qFin_of_pin`; the local theorems (82, 67) are recorded in `L13led`(c) | none (statement repaired, see above) |
| res:P6.S6.R42.L35 | SOUND | -- | follows `levTrace_mem_alt`, `trace_chi_alt`; all 27 pointers exist and are small; the forward citation of `L14` concerns a part of `L14` proved there without `L35` | none |
| res:P6.S6.R42.L36 | SOUND | minor | (ii) cites `RowLevel.Std.lift_laws` (21) for the local action of a level element on the local symmetric combinations: a property of the symmetric local datum, which is recorded by role | none |
| res:P6.S6.R42.L37 | OPEN | minor | Step 2 (`GVecAt.datum_mid_alt` 57, `datum_top_alt` 50) recorded in `L15led`(a); Step 1 rests on `self_dual_frame_vacuum_step_alt` (18, a characterisation of the step vectors) by pointer | none |
| res:P6.S6.R42.L39 | OPEN | major | (CK2) and (CK5) had neither argument nor pointer (Lean: `livechart_kernelVectors_realPoints_detPowers`, 11; `liveCharts_kernel_eq_classSum_jets`, 6, a re-indexing of `trueChainKernel_eq_classSum_jets`); the scale factors of Step 1 rest on `exists_nonzero_jetScale_trueColumns` (43, jet formula `AdForm.JetRead.pureTensorO_zero_eq_jetP`, 36), on no page and in no Ledger | pointers added; the jet formula recorded in `L15led`(b) |
| res:P6.S6.R42.L41 | OPEN | blocker (iv); major (i) | (i): the identity `FF o FF* = q^n` on ramified families (pair-operator engine `PairOp.pairOperatorStatement`, 58, on no page) was asserted; (iv): the essential single-place identity `FinPl.liftExact` (rests on `linearModel_splitPlace_characterEquivariance` 18, `splitPlace_linearModel_latticeVacuum_base` 11, `splitPlace_baseVacuum_datum_exists_unique` 13, `kernelsCommuteExplicitConstAlt`) was hidden behind a pointer while `L15led` called `L41` proved | (i) REPAIRED: the character-sum computation (`PairOp.FF_FFStar`), the adjointness (`RamUnit.sum_pet_FFStar`) and the cardinality `q^n-1` written; (iv) says what is asserted; `L15led`(e) added; summary Ledger moves `L41` to the open clusters |
| res:P6.S6.R42.L42 | OPEN | blocker (statement) | the proof cancels `c_K(j)`, which the printed hypotheses did not provide; otherwise it follows `linkComm_of_laws_alt`, `MoveZero.stepK/stepB/stepC`; the Petersson identity `normStepZero` (109) is recorded in `L15led`(d) | statement repaired; the proof now proves it |
| res:P6.S6.R42.L9 | SOUND | -- | the assembly matches `GeoExists.exists_geoAll_alt` step by step; the open items of `L27`, `L28` are in `L9led` | none |
| res:P6.S6.R42.L12 | SOUND | -- | the assembly matches `SeeSaw.pins_finiteIntegrals`; the four helper pointers (`is_withCG`, `kap_ne_zero`, `weilOK_of_tau`, `unrOn_mono`) are routine; the open items of `L30` to `L32` are in `L12led` | none |

## LEDGER REMARKS

Six remarks titled Ledger remain: `L8led`, `L9led`, `L12led`, `L13led`, `L15led`, `Ledger`. No Ledger remark was removed by an editor for an item that is not on the page (none restored). No item of these remarks is inherited from another file.
- `L8led`: unchanged; it covers `L25`'s Step 1 and Step 4 items (the proof of `L25` now points to it).
- `L9led`: two entry points that were abbreviated with `\dots` are now full names (`GlobalTheory.T.local_component_measure_scalar_alt`, `..._equation_alt`, 39 each).
- `L12led`(c): extended to the value side of `L31` (see the proof table) and the full name of `gsupp2_all`.
- `L13led`: not changed (outside this list); it still abbreviates its entry points with `\dots` (prefix `GlobalTheory.T.`), which the other referee may want to expand.
- `L15led`: opening sentence corrected (`L41` is not entirely proved on the page); (b) adds the jet formula (`exists_nonzero_jetScale_trueColumns`, 43); new (e) for `L41`(iv) (`FinPl.liftExact` and its split-place inputs).
- `Ledger` (summary): `L41` moved to the open clusters; cluster sizes updated (`L12led` about 660, `L15led` about 800); the symmetric local datum `GlobalTheory.SymChain.SymData` added to the structures recorded by role; it says where the pinning clauses of twist-place families are unfolded.

## CHANGED BY THE REFEREE

res:P6.S6.R42.L24
res:P6.S6.R42.L34
res:P6.S6.R42.L36
res:P6.S6.R42.L38
res:P6.S6.R42.L41
res:P6.S6.R42.L42

(`L34` and `L36` changed through the new unnumbered paragraph "Twist-place families" placed before `L34`, plus a pointer in `L36`. Proofs changed: `L25` (one sentence), `L31` (status sentences), `L39` (pointers), `L41` ((i) completed, (iv) status). Remarks changed: `L9led`, `L12led`, `L15led`, `Ledger`.)

## REQUESTS TO OTHER FILES

- Referee no. 2 of this file: `res:P6.S6.R42.L40` uses the conventions of `L38` (`(A,B).P`, `sub_y`, `vol`, `stab`), which were corrected here to the Lean (`KJInf.mvZ`, `subY`, `SeeSaw.volLev`, `stabOrd`); the text of `L40` is consistent with the corrected definitions (it agrees with `res:P6.S7.R21.L6`), but please re-read it against them. `L13`'s (C3) "pins" is now the defined notion. `L13led` abbreviates its Lean names with `\dots`.
- `P16_S13_a.tex` / `P16_S15.tex` (generated tables): `L41` is no longer completely proved; the open counts of `L12led` and `L15led` change as stated above.
- `reviews/label_index.tsv`: no new label.
