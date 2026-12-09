# Closure report: P7_S7_f (unit P7.S7.R33, Local Theorem II, small primes)

File: `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_f.tex`. Build `P7_S7_f_close`: OK, 32 pages (17 before the pass), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; all undefined references are labels of other files present in `label_index.tsv`.

Summary: the blocker of the review (no proof of `res:P7.S7.R33.L7`) is reduced, not removed. `L7` is now proved on the page from four propositions stated in ordinary mathematics (`L14`, `L15`, `L20`, `L21`); the links between them (edge-adapted coordinates, the flat model, edges and planes, frames, flat sources, the rest vectors with their primitivity, count and source exponent, the composition of the two halves of the test step) are proved. The four propositions themselves are open and are what the single remaining Ledger remark records.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P7.S7.R33.ledger | assembly of the edge step (the part of `Pf14.edgeStep_of` before `edgeFamOf`): the proof of L7 | (4) | written: proof of `res:P7.S7.R33.L7`, Steps 1 to 5 |
| rem:P7.S7.R33.ledger | Witt identification | (1) | cited `res:P7.S7.R40.L16` |
| rem:P7.S7.R33.ledger | identification Theta of the polynomial model with the flat module; edge-adapted coordinates | (4) | written: `res:P7.S7.R33.L9`, `res:P7.S7.R33.L10` with proofs |
| rem:P7.S7.R33.ledger | edge bases adapted to an edge with given source (`edgePlane`) | (4) | written: `res:P7.S7.R33.L11` with proof |
| rem:P7.S7.R33.ledger | frames of the good pattern (`frames_of`) | (4) | written: `res:P7.S7.R33.L12` (a), `res:P7.S7.R33.L13` (construction and reasons; position bookkeeping delegated) |
| rem:P7.S7.R33.ledger | symbol spaces, generators, localiser, realisable symbols ("objects not unfolded") | definitions | written: `res:P7.S7.R33.L12` (b) to (g) |
| rem:P7.S7.R33.ledger | rank and normal degree of the symbol module (`symbol_space_at`, plane-counting theorem `SelectionLemmas.Pf.secondPartClosed`) | (5) | stated as `res:P7.S7.R33.L14`; proof open |
| rem:P7.S7.R33.ledger | symbol realisability bound (`sources_realisable_holds`) | (5) | stated as `res:P7.S7.R33.L15`; proof open |
| rem:P7.S7.R33.ledger | flat sources (`flatSrc`) | (4) | written: `res:P7.S7.R33.L16` with proof |
| rem:P7.S7.R33.ledger | cloud step: primitivity of the products (`PrimStep`, `rest6a`, 97 declarations) | (4) | written: `res:P7.S7.R33.L17` (definition of source data), `res:P7.S7.R33.L18` with full proof |
| rem:P7.S7.R33.ledger | cloud step: count clause and source exponent (`count_of_exact`, `Re_le_scale_HL`, `ordMax_rest`) | (4) | written: `res:P7.S7.R33.L19` with proof |
| rem:P7.S7.R33.ledger | cloud step: composition of the two halves of the test step (`test_bound_of_two_halves`) | (4) | written: `res:P7.S7.R33.L22` with proof (from L20, L21) |
| rem:P7.S7.R33.ledger | first half of the test step (`RestCloudB`) | (5) | stated as `res:P7.S7.R33.L20`; proof open |
| rem:P7.S7.R33.ledger | second half of the test step (`RestFlat`), with the auxiliary statements `SourceCleaning.aux₃`, `PlaneGramData.aux₃` | (5) | stated as `res:P7.S7.R33.L21`; proof open |
| rem:P7.S7.R33.ledger | the admissibility package (37 clauses) and its discharge | (5), partly (1) | clauses used by the printed proofs cited (`res:P7.S7.R40.L5`, `L7`, `L10`, `L11`, `L14` (c), `L16`); discharge of the rest open (Ledger (E)) |
| rem:P7.S7.R33.ledger | numerical bookkeeping of the edge step (`norm_index_count_bound`, `level_lower_bound_terms`) | (3) | two short computations in Step 5 of the proof of L7, one pointer |

## CHANGED OR ADDED RESULTS

res:P7.S7.R33.L9 — added (lemma): edge-adapted coordinates; the maps T and tau carry HL(hW^k) and w^i R_e onto the standard tensor lattice, multiplicatively.
res:P7.S7.R33.L10 — added (lemma): the flat model; Theta_h explicit, integrality and edge-lattice criteria.
res:P7.S7.R33.L11 — added (lemma): edges with a given source and planes.
res:P7.S7.R33.L12 — added (definition): frame systems, twist degrees, segment spaces, generators, symbol module, localiser, realisable symbols.
res:P7.S7.R33.L13 — added (lemma): existence of adapted frame systems.
res:P7.S7.R33.L14 — added (proposition, proof open): rank and normal degree of the symbol module.
res:P7.S7.R33.L15 — added (proposition, proof open): realisation of symbols.
res:P7.S7.R33.L16 — added (lemma): flat sources from realisable symbols.
res:P7.S7.R33.L17 — added (definition): source data at an edge; the number N_sharp (equation eq:P7.S7.R33.Nsharp).
res:P7.S7.R33.L18 — added (lemma): rest vectors, primitivity of the products.
res:P7.S7.R33.L19 — added (lemma): rest vectors, count and source exponent.
res:P7.S7.R33.L20 — added (proposition, proof open): reduction of the tests to the flat part.
res:P7.S7.R33.L21 — added (proposition, proof open): test functionals for the flat part.
res:P7.S7.R33.L22 — added (lemma): test functionals for the products.
res:P7.S7.R33.L7 — statement unchanged; proof added (a layout parameter only was inserted in the statement).
rem:P7.S7.R33.formal — changed (remark, item (1)): the sentence on the discharge of the admissibility package now says what is proved.
rem:P7.S7.R33.ledger — changed (remark): rewritten; names the four open propositions and the package.

## STILL OPEN

rem:P7.S7.R33.ledger; the proofs of four propositions on which `res:P7.S7.R33.L7`, hence `res:P7.S7.R33` (a), (b), (c), depend:

1. `res:P7.S7.R33.L14` (rank at least p^{-n' rho (k - rho)} (1 - C_rk |T| rho^2 k / Y) prod binom(d(s)+k-1, k-1) of a saturated submodule of the symbol module with a basis of generators; bound for the normal degrees). Lean entry points: `Formalism.MainNotions.Pf14.symbol_space_at` (read) on `Formalism.MainNotions.SelectionLemmas.Conclusion2`, from `Formalism.MainNotions.G.plane_count_theorem_with_constants` and `Formalism.MainNotions.SelectionLemmas.Pf.secondPartClosed`. Size: 906 declarations in the dominator subtree of `secondPartClosed`, plus the thirteen clauses of `SelectionLemmas.AdmB` (lemmas of `G.Joints`, `G.TopChoiceBounds.symbol_space_orbit_holds`, `G.rational_planes_count`).
2. `res:P7.S7.R33.L15` (every generator times the localiser is a sum of integral polynomials realisable at the levels 0..T_0). Lean entry points: `Formalism.MainNotions.Pf14.sources_realisable_holds` (38 declarations), `Pf14.symbol_realisable_general_rank`, `Pf14.exists_pol_family_of_mem_gen_of_vsDeg_le`, `G.symbolGeneratorData.generator_pair_conditions_of_admitted`, `G.symbolGeneratorData.generator_path_homogeneous_holds`. Size: the namespaces `G.WittFrameLocaliserOrders` (433 declarations, about 5,400 lines) and `G.symbolGeneratorData` (200 declarations, about 2,700 lines), shared with other parts of the formalization.
3. `res:P7.S7.R33.L20` (for a combination of products outside w R_e(lambda_0): a flat polynomial in the operator closure, outside w R_e(lambda_1), and a map Lambda of dual spaces with (R1) to (R5)). Lean entry points: `Formalism.MainNotions.TestSideCounting.restCloudB_of_op` (81), `restTSOp_of_ten` (24), `Formalism.MainNotions.TestSideWords.tensor_operators_holds` (306).
4. `res:P7.S7.R33.L21` (test functionals for flat polynomials of the operator closure outside w R_e(lambda_1)). Lean entry points: `Formalism.MainNotions.TestSideCounting.restFlat_of_Xi` (47), `restXi_of_NS` (47), `Formalism.MainNotions.TestSideWords.restNS_of`, `Formalism.MainNotions.PairMembershipBlocks.restMEM_of_last` (386; `LetterSubstitution.noOpStep` 33, `TraceSpectra.restChain` 59, `PairMembershipBlocks.restLink` 54), `Formalism.MainNotions.Proposition5Numerics.proposition5_holds` (431); hypotheses `SourceCleaning.aux₃` (`TestSideCounting.cleaning_of_admitted`) and `PlaneGramData.aux₃` (`TestSideCounting.plane_gram_of_admitted`, `Formalism.MainNotions.PlaneGram.stmt`, 544).
5. Common to 1 to 4: the discharge of the admissibility package `Formalism.MainNotions.tableLineDegreeFive.admitted` (37 clauses) in `Formalism.MainNotions.G.second_theorem_closed_everywhere` (177 declarations).

Total: about 2,300 declarations (30,000 lines) in the dominator subtrees of `TraceSpectra.stmtE` and `G.second_theorem_closed_everywhere`, of which the assembly (`Pf14.theorem_II_of_split_cloud_bounds`, 118, minus the 38 of item 2), `rest6a` (97) and the composition of the test step are now on the page; plus the shared developments of items 2 and 4. A further split into units (one per proposition, the largest being 1 and 4) is needed to close them.

## APPENDIX A REQUESTS

None. The classical inputs of the new text (standard monomial theory, Weyl's dimension formula and Gelfand--Tsetlin patterns, the elementary divisor theorem, strict p-rings) are used through `res:P7.S7.R40.L1`, `res:P7.S7.R40.L3`, `res:P7.S7.R40.L14`, `res:P7.S7.R40.L16`, which cite `res:A.8.5`, `res:A.6.7`, `res:A.3.4` and Serre, Local Fields.

## REQUESTS TO OTHER FILES

- `P7_S7_e.tex`, `res:P7.S7.R40.R2` item (L2) "Flat models at the top": the statement is now proved in `P7_S7_f.tex` as `res:P7.S7.R33.L10` (iii), (iv) for the parity labelling of the letters and the flat weight (d(s),0,...,0) at every s (this is the case `vec = parity` of `Formalism.MainNotions.G.FlatTop`; other labellings are not treated there). The editor of `P7_S7_e.tex` may cite `res:P7.S7.R33.L10` or copy the argument; note that `res:P7.S7.R33.L10` comes after R40 in the paper and uses only `res:P7.S7.R40.L1`, `L2`, `L3`.
- `P7_S7_e.tex`, `res:P7.S7.R40.L4`: the proof gives, in addition to `pi_I <= A_r`, the lower bound `pi_I >= rho * sum_s lambda_{s,m}` (rho = min(r, m+1)); `res:P7.S7.R33.L19` (ii) uses it by reference to that proof. Adding the lower bound to the printed statement of `res:P7.S7.R40.L4` (and `ord(pi_I) <= sum_s sum_{beta<r} (lambda_{s,beta} - lambda_{s,m})` to `res:P7.S7.R40.L5`) would make the citation exact (Lean: `Formalism.MainNotions.Pf14.ten_basisO`, `Pf14.edge_lattice_adapted_basis`).
- `P7_S7_e.tex`, `res:P7.S7.R40.R1`: its sentence "the other is the plane-counting theorem in its ledger" stays correct; the plane-counting theorem is now the open proposition `res:P7.S7.R33.L14`.
- `label_index.tsv`: new labels `res:P7.S7.R33.L9` to `res:P7.S7.R33.L22` and `eq:P7.S7.R33.Nsharp`.

## EDITORS' ITEMS

- Evidence item 1 (notation of R01 versus this file): applied earlier (dictionary sentence); the new text keeps the local letters and avoids the fixed letters of the conventions.
- Evidence item 2 (blueprint description of `lpOneEvery`): dismissed, blueprint only; the printed `res:P7.S7.R40.L10` has the right form.
- Evidence item 3 (order: the field `p14R` of R40 is this unit): dismissed for this file; treated in `res:P7.S7.R40.R1`.
- Evidence item 4 (results used that are not in `deps`): dismissed, blueprint only.
- Evidence item 5 (statements of R40 used directly): applied; cited by label at the places of use.
- Evidence items 6, 7, 8 (master datum hypothesis; restriction of delta, h, z; dead hypotheses): no action needed, explained in `rem:P7.S7.R33.formal`.
- Review finding 19 (lemma list and `deps`): dismissed, blueprint only; the new lemmas are numbered L9 to L22 and placed before L7.
- Review finding 1 (blocker): reduced as described above; not closed.
