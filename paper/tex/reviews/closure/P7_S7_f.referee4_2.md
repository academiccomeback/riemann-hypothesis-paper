# Referee 4 report (referee 2 of 2, 9 Dec 2026): P7_S7_f (unit P7.S7.R33, Local Theorem II, small primes)

File: `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_f.tex`. Evidence: section "REFEREE 4 (run 2)" of `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_f.evidence.md`. Scratch: `E:/Riemann Hypothesis/paper/tex/build/scratch_referee4_2_P7_S7_f/`.

Scope: the fourth-pass results `res:P7.S7.R33.L46`-`L55`, `L23`, `L25`, `L30`, `L7`, `rem:P7.S7.R33.formal` (the list has 16 entries; `L51` appears twice, so 15 results). Referee 1's results (`L33`-`L45`, `L26`, `L27`, `L20`, `L32`) were not reviewed. For `L23`, `L25`, `L30`, `L7` and the remark, the fourth pass changed only status paragraphs and proof sentences (diff against `build/before_pass4/`); `L25`, `L30`, `L7` have the statements of 2 Dec (diff against `build/before_pass3/`).

Build (`python build_section.py ... --name P7_S7_f_ref4`): OK, 105 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes over 10pt (max 9pt); 145 undefined references, all to labels of other files; every `\cref` target is in the file or in `label_index.tsv` (script). All Lean names in the `\Lean`/`\LeanRef` of the listed results exist in the lookup database. File: ASCII, LF.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P7.S7.R33.L46 | `SelectionLemmas.Pf.restSum` (`RestSum 1088 1`) | EXACT | none; all 16 fields of `Dat.Hyp`, `segBound`, `setTau` (zeroes non-letters between frame letters: irrelevant, `G` depends on new letters only), `LA`, `EE`, `bfam`, `bound K 1` match | none |
| res:P7.S7.R33.L47 | `SelectionLemmas.Pf.restInd` | EXACT (weaker hypothesis, proved) | formal root assumes all of `AdmB`; `restKey_of` uses only `BracketPolynomialSpan` = (Adm7) and `NestedTypeBound` clause (ii) (= `L43` (ii): (Adm6), (Adm15)), as printed | none |
| res:P7.S7.R33.L48 | `SelectionLemmas.Pf.generator_modulo_uniformiser_of_adm` | EXACT (the instance used) | formal statement for every `C_0 >= 32`; printed in the setting of `L34` (`C_0 = 1088`), which is the instance in `Pf.secondPartClosed`; `lamGen`, `IsCLabel`, `gen`, `Dl` match | none |
| res:P7.S7.R33.L49 | `G.second_theorem_closed_everywhere` | EXACT (as a description) | the 37 conjuncts of `tableLineDegreeFive.admitted` sorted from the proof term: 13 / 17 / 3 / 3 / 1, as printed; the package is described, not stated clause by clause (minor) | none |
| res:P7.S7.R33.L50 | `SelectionLemmas.Pf.T.lemT_of` | EXACT | none; `HypT` (19 fields) = (D1)-(D5); `IsPATHa`, `Typ`, `GoodA`, `rkA`, `ell0`, `Xi`; (a) needs `admB3`, `ColumnFamilyLowerSet`, `GenericProjectionCriterion`, which are `res:P7.S7.R40.L15` (proved without hypothesis); (d) assumes (AT) for the given datum, as used | none |
| res:P7.S7.R33.L51 | `SelectionLemmas.Pf.good_path_weight` (`GoodPathWeight 1088`) | EXACT | none; (b) unconditional (uses only `R40.L15` of `AdmB`); (a) = `LetterDictionaryBounds` with the explicit `n0 = M - ϱ` and `od` = index of `oldest` (`TE.exists_od`) | none |
| res:P7.S7.R33.L52 | `BranchingDimensions.fT` (with `LogBinomialProperties`, `fT_add_bounds`, `LogBinomialDeficit`, `TTyp.bracket`) | EXACT (printed clauses) | each printed clause matches a formal clause; unused clauses of `LogBinomialProperties` omitted | none |
| res:P7.S7.R33.L53 | `BranchingDimensions.logWeylDimensionEstimate` | EXACT | none (for `n = 0` the formal hypothesis `abs(λ(0)) <= A0` and the page's `A >= 0` have the same content) | none |
| res:P7.S7.R33.L54 | `BranchingDimensions.pathTailBounds` | EXACT (the case used) | formal statement for every well-formed letter structure; printed for paths of a path datum (the only use); 1-based to 0-based index shift checked | none |
| res:P7.S7.R33.L55 | `SelectionLemmas.Pf.T.atypical_path_small_weight` | EXACT (stronger: finiteness added, proved) | needs only `admB3` = `R40.L15` (a) | none |
| res:P7.S7.R33.L23 | `SelectionLemmas.AdmB` (with `RestDeg`, `RestRank`) | EXACT | (i) = the 13 conjuncts of `AdmB`; (ii) = `RestDeg`, `RestRank 1088 1` for an unramified quadratic setting (a `UniformizedDVR`); minor: the clause names of (i) are defined only in the proof | none |
| res:P7.S7.R33.L25 | `Pf14.spdeg` | NOT CHECKED | statement of 2 Dec, unchanged; (i) matches `spdeg` + `eSP_off`; (ii), (iii) not unfolded | none |
| res:P7.S7.R33.L30 | `PairMembershipBlocks.restMEM_of_last` | NOT CHECKED | statement of 2 Dec, unchanged; its content lies in the open sub-engines of the Ledger | none |
| res:P7.S7.R33.L7 | `Pf14.edgeStep_of` | NOT CHECKED | statement of 2 Dec, unchanged; not unfolded | none |
| rem:P7.S7.R33.formal | `L2.G.loc_proved` (`G.SecondTheoremReduced`) | EXACT for (1) | (1) verified: `criterion_restricted_of_closed` is `fun CLa Ck Crk Cdeg hA _ _ => h CLa Ck Crk Cdeg hA`, so the two further hypotheses are discarded (closing editor's item 3 settled); (2)-(4) unchanged, not re-unfolded | none |

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P7.S7.R33.L46 | SOUND | minor | matches `restSum_of` step by step (factorisation over `e`, `sum_LA`, digit counts, comparisons (A), (W), assembly, `sum_total_loss`); all constants recomputed. The periodicity `Π W_γ = Π W_{γ+1}` has no pointer (`sum_perW`) | not changed |
| res:P7.S7.R33.L47 | SOUND | minor | matches `restInd_of`/`restKey_of`: `kill_Kcol_tau`, `kill_Psi`, `isSt_cut` (count identity = `card_Icut_filter`), `L43` (ii), `li_mono_words`, `path_eq_of_cut`, `li_of_kill`. The support clause of `IsSt` for the cut family is not mentioned (it follows from the cardinality clause) | not changed |
| res:P7.S7.R33.L48 | SOUND | - | Steps 1-4 match `generator_of_segment_reductions` and its inputs; the (vi) inequalities, (N2), (N4), (N5), (N3) uses recomputed | - |
| res:P7.S7.R33.L49 | SOUND (assembly) | minor | (P3) said the frame-system correspondence is proved in `L23` (i) "below"; `L23` precedes `L49`. Also: the package is defined only by forward reference to `rem:P7.S7.R33.formal` (1), and (P1) gives the 13 fields and the 13 cited results as two unaligned lists; the page's proofs do not use the package | "below" changed to "above"; rest not changed |
| res:P7.S7.R33.L50 | SOUND | - | (E1)-(E3), Claims 1-2 (branching and Pieri in count form), (b), (c), (d) recomputed; matches `lemT_of`, `pre_count`, `tau_count`, `typical_path_orders_small` | - |
| res:P7.S7.R33.L51 | SOUND | minor | (D5) of a path datum also requires `bb_i > 0`, which the proof did not state | added "`bb_i = a/P_i > 0`" |
| res:P7.S7.R33.L52 | SOUND | - | (a)-(d) recomputed; matches `logBinomialProperties`, `logBinomialDeficit`, `TTyp.bracket` | - |
| res:P7.S7.R33.L53 | SOUND | - | pair classification and the counts `N`, `ϱ+2N` recomputed; matches `logWeylDimensionEstimate` | - |
| res:P7.S7.R33.L54 | SOUND | - | cases (α), (β), (γ) and both inductions recomputed; matches `pathTailBounds` | - |
| res:P7.S7.R33.L55 | SOUND | - | Steps 1-5 and the three atypical cases recomputed against `pathWeightBound_of` (lines 353-678); the page works with (T1)-(T3) directly, which is `typ_of_Typical` + `oldest_threshold_eq` + `tail_negative_eq` | - |
| res:P7.S7.R33.L23 | SOUND (given `res:P7.S7.R13.L30` (b), proved upstream) | minor | (i): each clause matched to its source (`L42`, `L43`, `R40.L15`, `L33` (i), five identity maps, frame-system correspondence from the construction of `L13`, matching `PathPairCorrespondence`); (ii): saturation via `L43` (iii), properties (1)-(5) via `L48`, `L45`, `L47`, `L51` (b), `L46`. Clause names of (i) defined only in the proof | not changed |
| res:P7.S7.R33.L25 | SOUND | - | (i) recomputed (`E(t) <= 10 c_⋆ϱkQ^2 <= E_0`); (ii)(a)-(c), (iii) checked against `L36`-`L38`; the changed sentence (tool clauses from `R13.L30` (b)) is accurate | - |
| res:P7.S7.R33.L30 | OPEN | (pre-existing, recorded) | source-cleaning clause = `L41`; Gram clause of (i) and clause (ii) not on the page: `PlaneGram.stmt` (544), `restMEM_of_last` (386), `proposition5_holds` (431) | Ledger item (B) kept |
| res:P7.S7.R33.L7 | SOUND (given the cited results; `L21` rests on Ledger (B)) | - | Step 5 recomputed; the changed dependency sentence is accurate | - |
| rem:P7.S7.R33.formal | SOUND | - | claim of (1) verified in the Lean (see above) | - |

No blocker, no major, no outline among the 15 proofs. Six minor points; two repaired (`L49`, `L51`), four recorded.

## LEDGER REMARKS

- One remark titled "Ledger": `rem:P7.S7.R33.ledger`, item (B): the signed-chain Gram clause of `res:P7.S7.R33.L30` (i) and clause (ii) are not proved on the page. Entry points and sizes re-read: `TestSideCounting.plane_gram_of_admitted` via `PlaneGram.stmt` (544), `PairMembershipBlocks.restMEM_of_last` (386; with `LetterSubstitution.noOpStep` 33, `TraceSpectra.restChain` 59, `PairMembershipBlocks.restLink` 54), `Proposition5Numerics.proposition5_holds` (431). Accurate; it lists nothing that is resolved.
- Removed items checked: item (A) (the bound (AT)) is now proved on the page (`L52`-`L55`, all SOUND); former item (C) is replaced by `L49` and the citations of `res:P7.S7.R13.L30` (b), `res:P7.S7.R13.L36` (b), and the two discarded hypotheses of the formal root need nothing (verified). Nothing to restore.
- Inherited items: referee 1 already replaced the dependence on `res:P7.S7.R13.Ledger`; confirmed. The upstream remark lists only `ColumnFamilies.Top.b9`, `b10`, which are `CovariantDegrees.GlobalSectionsSchur` and `CovariantDegrees.BracketPolynomialSpan` (only user `G.first_theorem_tools_admitted`), not the `SelectionLemmas` clauses of the same names used here (these are by definition `DefiniteRankOne` = (Adm6) and `RotatedSumBound` = (Adm7)). The status paragraphs of `L23`, `L25`, `L30` as edited by referee 1 are accurate.

## CHANGED BY THE REFEREE

(none: no printed statement changed, no result added)

## REQUESTS TO OTHER FILES

- `label_index.tsv`: still lacks `res:P7.S7.R33.L42`-`L55` and `eq:P7.S7.R33.wyk` (as requested by the closing editor and referee 1).
- For the chief editor (this file, not changed by me): `res:P7.S7.R33.L49` documents the formal package and is not used by any proof on the page; it could be a remark, and its (P1) could pair each of the 13 fields with its result of `res:P7.S7.R40`.
