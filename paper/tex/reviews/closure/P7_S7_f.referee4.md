# Referee 4 report (referee 1 of 2, 9 Dec 2026): P7_S7_f (unit P7.S7.R33, Local Theorem II, small primes)

File: `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_f.tex`. Evidence: section "REFEREE 4" of `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_f.evidence.md`. Scratch: `E:/Riemann Hypothesis/paper/tex/build/scratch_referee4_P7_S7_f/`.

Scope: statements and proofs of `res:P7.S7.R33.L33`--`L41` (added since 2 Dec) and `L42`--`L45` (fourth pass); proofs of `L26`, `L27`, `L20`, `L32`; the Ledger remark. The other results of the file (`L46`--`L55`, `L23`, `L25`, `L30`, ...) belong to referee 2 and were not reviewed. A diff against `build/before_pass4/P7_S7_f.tex` shows that the fourth pass did not touch `L33`--`L41`, `L26`, `L27`, `L20`, `L32`; against `build/before_pass3/` the changes in `L27` and `L32` are en dashes only, `L26` and `L20` received new proofs.

Build (`python build_section.py ... --name P7_S7_f_ref4`): OK, 105 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes over 10pt; 145 undefined references, all to labels of other files (each in `label_index.tsv`); every `\cref` target is in the file or the index (checked by script). The 207 Lean names in the `\Lean`/`\LeanRef` of the 17 results all exist in the lookup database. File: ASCII, LF.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P7.S7.R33.L33 | `SelectionLemmas.Pf.restDeg` | EXACT | none; all 16 fields of `Dat.Hyp` and the symbol-space formulas (`Bo`, `sg`, `th`, `o`, `d`) match | none |
| res:P7.S7.R33.L34 | `SelectionLemmas.Pf.restRank_of` | EXACT (correct conditional form) | the formal `RestRank` needs `UniformizedDVR` (adds `p != 0`, completeness); the page takes saturation and properties (1)-(5) as hypotheses, which is where those are used; (a), (b), (c), (d) hold over any DVR as printed. All coarse objects match `Coarse.lean`, `RestCountOf.lean`, `GoodPathWeight.lean` | none (minor: letter `rho` has two meanings) |
| res:P7.S7.R33.L35 | `WittFrameLocaliserOrders.localiser_vanishing_off_plane` | EXACT | printed in the paper's unramified quadratic setting, an instance of the formal one (`OHyp`, `CommonHypotheses`) | none |
| res:P7.S7.R33.L36 | `WittFrameLocaliserOrders.keys_vanish_modulo_uniformiser` | EXACT (stronger, proved) | `PointsLemma` gives a finite sum of order-1 key products; the page also says one key (even `s`) / `rho` key products (odd `s`), proved | none |
| res:P7.S7.R33.L37 | `symbolGeneratorData.core` | EXACT | none (`Sy`, `SyS`, `fixedSymbolFactor`, `Realisable` match) | none |
| res:P7.S7.R33.L38 | `symbolGeneratorData.generator_pair_conditions_of_admitted` (with `Pf14.seg_SyS`) | EXACT (weaker hypothesis, proved) | the formal context `Ctx` has `N_1 + 2r <= K`; the page assumes `N_1 + rho <= k - rho`, which is all the proof uses | none |
| res:P7.S7.R33.L39 | `TestSideWords.operator_weight_bound_holds` (= `OpBound`) | EXACT | none | none |
| res:P7.S7.R33.L40 | `TestSideWords.onePos_of_OB` (= `OnePos`) | EXACT | none | none |
| res:P7.S7.R33.L41 | `TestSideCounting.one_sided_lemma4_of_admitted_lemmas` | EXACT | composite of `OneSidedLemma4` with `Pf14.hypII_at` (threshold `1 + 2C'_La + 2C_D + C_sz`); sixth hypothesis = `FieldMultidegreeDivisibility` | none |
| res:P7.S7.R33.L42 | `G.Joints.valuation_transport_of_lemma` (`admB2`) | EXACT | none; (d), (e) are `TypeDecompositionsCommute`, (f) is `standard_polynomial_mem_bounds` | none |
| res:P7.S7.R33.L43 | `G.Joints.space_statement_of_lemmas` (`NestedTypeBound`) | EXACT | none; the six clauses, `segPairs`, and (Adm6)/(Adm7)/(Adm9)/(Adm15) = `DefiniteRankOne`/`RotatedSumBound`/`ConclusionB3`/`HyperplaneRank` | none |
| res:P7.S7.R33.L44 | `SelectionLemmas.Pf.basics` and 17 numerical lemmas | EXACT (stronger, proved) | `C_k >= 32` where several formal lemmas assume `1088`; every clause is proved on the page | none |
| res:P7.S7.R33.L45 | `SelectionLemmas.Pf.restMem_of` (`RestMem 1088`) | EXACT | formal root assumes all of `AdmB`; the page proof uses only (Adm4)(i), (Adm6), (Adm7), as stated | none |

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P7.S7.R33.L33 | SOUND | - | (i) by the q-Pascal identity (`gauss_binomial_ge`); (ii) as `gen_bound`/`restDeg` | - |
| res:P7.S7.R33.L34 | REPAIRED | minor | (a) the distinctness argument claimed "at least rho even letters" between two congruent rows (false if the lower row is of a frame class; `rho-1` versus at most `rho-2` suffices). (c) the multidegree claim (`restLamDeg`) did not say why the truncated subtraction in `b_{lambda,e,gamma}` at old letters is exact. (d) finiteness of `I_gamma((b^{(e)})^new)` in Step 3 left implicit. All other steps recomputed (`R_{gamma-1} <= R_gamma + z_gamma - z_{gamma-1}`, the ratio bound `beta/Q < 32Yk^2N/p^{L_1}`, residue-class count with Bernoulli) | (a) count corrected; (c) clause added from `L44` (N3), (N6); (d) one parenthesis added |
| res:P7.S7.R33.L35 | SOUND | - | matches `Conclusion1`, `Conclusion2`; Cramer step and telescoping recomputed | - |
| res:P7.S7.R33.L36 | SOUND | - | both cases recomputed | - |
| res:P7.S7.R33.L37 | SOUND | - | Steps 1-4 match `core`/`clean_symbol_order`; level and budget bookkeeping recomputed | - |
| res:P7.S7.R33.L38 | SOUND | - | Step 1 = `generator_pair_conditions_of_admitted` (replacements of infinite twist degrees checked), Step 2 = `generator_path_homogeneous_holds` with (Adm8), (Adm9)(ii), (Adm11) | - |
| res:P7.S7.R33.L39 | SOUND | - | all four steps written out and recomputed | - |
| res:P7.S7.R33.L40 | SOUND | - | row rule and commutator identity recomputed; uses `L39`, `L10`, `R40.L1`, `R40.L20` | - |
| res:P7.S7.R33.L41 | REPAIRED | minor | Step 1 attributed the factor 7 to `C_sz` (it is `C >= 5C_0+3` in (H12)); Step 2 stated the margin only for `lo_{<y}` (odd `y` needs `lo_{<=y}`). Numerics, division budget, Gauss lemma, power splitting checked | two phrases corrected |
| res:P7.S7.R33.L26 | SOUND | - | new proof: pure tensors, `L40` at each position (`c(s)=0` off `T`), Fock factorisation | - |
| res:P7.S7.R33.L27 | SOUND | minor | (ii) cites the construction inside the proof of `R40.L18` (Step 2, `B` = Fock form) for `Psi^{-1}(v)(v') = c<v',v>`; correct (`test_side_explicit_identification`, dom 10) but not a statement | not changed (2 Dec text) |
| res:P7.S7.R33.L20 | SOUND | - | new proof = `L28` (ii) + `L29` with `L26`; constants `C_K = 4`, `C_Lambda = 2` fit | - |
| res:P7.S7.R33.L32 | SOUND (conditional on `L30`, `L31`, as stated) | minor | (a)-(c) are a sketch behind `FD_HL`, `FD_edge` (dom 2 each; content: invariance of the Fock form under `g -> g^{-T}` and `int_pair`) | not changed (2 Dec text) |
| res:P7.S7.R33.L42 | SOUND | - | matches `valuation_transport_of_lemma`, `coord_clauses`, `sDegs_det`, `standard_polynomial_mem_bounds` | - |
| res:P7.S7.R33.L43 | SOUND | - | Steps 1-2 and (i)-(vi) checked, incl. (iv) by (Adm7), (Adm9)(iii) and bidegree projections | - |
| res:P7.S7.R33.L44 | SOUND | - | (N1)-(N6) recomputed with `C_k >= 32` | - |
| res:P7.S7.R33.L45 | SOUND | - | Steps 0-3 checked against `RestMem`, `plHyp_of`, `famEl` | - |

No blocker, no major, no outline among the 17 proofs. Eight minor points; five repaired (in `L34` and `L41`), three recorded.

## LEDGER REMARKS

- One remark titled "Ledger": `rem:P7.S7.R33.ledger`. It keeps item (B): the signed-chain Gram clause of `res:P7.S7.R33.L30` (i) and clause (ii) (dual-side membership, signed-chain diagonal estimate) are not proved on the page; entry points `TestSideCounting.plane_gram_of_admitted` via `PlaneGram.stmt` (544), `PairMembershipBlocks.restMEM_of_last` (386; with `noOpStep` 33, `restChain` 59, `restLink` 54), `Proposition5Numerics.proposition5_holds` (431). Sizes re-checked in the database. `L30` (ii) is used by `L31`, `L32` (both state it as a hypothesis), hence by `L21`, `L7`.
- Restored: none (no Ledger item of my results was removed improperly; all my results are proved on the page).
- Inherited item resolved: the remark said that (Adm1)-(Adm20) and the field multidegree divisibility property are supplied by `res:P7.S7.R13.L30`, "whose open items are recorded in `res:P7.S7.R13.Ledger`". The upstream Ledger (`P7_S7_g.tex`) now lists only two auxiliary clauses of `res:P7.S7.R13.L31` (`ColumnFamilies.Top.b9`, `b10`; only user `G.first_theorem_tools_admitted`) and says all twenty admissions are proved. Replaced by `\cref{res:P7.S7.R13.L30}` (b) and `\cref{res:P7.S7.R13.L36}` (b) (determinant divisibility = the field multidegree divisibility property). The three sentences leaning on the dropped item, in the status paragraphs of `res:P7.S7.R33.L23`, `res:P7.S7.R33.L25` and `res:P7.S7.R33.L30`, were rewritten in the same way (one clause each; outside my list, done under the Ledger instruction; referee 2 should confirm).

## CHANGED BY THE REFEREE

(none: no printed statement changed, no result added)

## REQUESTS TO OTHER FILES

- Referee 2 of this file: the status paragraphs of `res:P7.S7.R33.L23`, `L25`, `L30` were edited only in their parenthetical on `res:P7.S7.R13.Ledger` (see LEDGER REMARKS); `L34` (c) now cites `res:P7.S7.R33.L44` (N3), (N6).
- `label_index.tsv`: still lacks the fourth-pass labels `res:P7.S7.R33.L42`--`L55` and `eq:P7.S7.R33.wyk` (as requested by the closing editor).
- `P7_S7_e.tex` (`res:P7.S7.R40.L18`): if its statement recorded the explicit form `Psi^{-1}(v)(v') = c<v',v>` for a form `B` = scalar times Fock, `res:P7.S7.R33.L27` (ii) could cite a statement instead of a proof step.
