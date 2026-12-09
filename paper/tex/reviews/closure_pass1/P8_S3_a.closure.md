# Closure report: P8_S3_a (units P8.S3.R01, P8.S3.R05), job P8_S3_a+1, 2026-11-30

Ledger remarks before: 1 (`rem:P8.S3.R05.ledger`, 18 conjuncts of the first Lean root in 9 groups). After: 0 Ledger remarks in this file; the label `rem:P8.S3.R05.ledger` is kept on a rewritten, non-Ledger remark ("The other conjuncts of the first Lean root") because `P8_S5_d.tex` cites it. Build: OK, 19 pages, 0 undefined control sequences, 0 multiply defined labels, 9 undefined references (other files only), 0 overfull boxes above 10pt.

Important for the chief editor: conjuncts 10 to 23 are NOT proved anywhere in the paper yet. They are not used by any result of this file (the printed Theorem A is conjunct 1 and is fully proved here); they are inputs of the main row `res:P8.S5.R07` only, where they are stated as (L1)-(L3) in that file's own Ledger remark `rem:P8.S5.R07.ledger`. To avoid a second copy, this closure points to the place of use and does not write them; the open item lives in `P8_S5_d.tex`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P8.S3.R05.ledger | (10) Poisson summation on a lattice, upper-bound form (`Final.poisson_summation_text`, 24 dominated declarations) | (5), open at the place of use | remark assigns it to the Poisson summation input (L3) of the proof of res:P8.S5.R07; not written here |
| rem:P8.S3.R05.ledger | (11), (12) hypothesis (A9) for tower data with a Poisson input (`Final.jx_poissonJoint`, `Final.jx_poissonStepJoint`) | (5), open at the place of use | assigned to (L3) of res:P8.S5.R07; not written here |
| rem:P8.S3.R05.ledger | (13) smoothed lattice-sum bound over a fractional ideal of a totally complex field (`SA.P.smoothedSumBound`, 14 dominated declarations) | (5), open at the place of use | assigned to (L2) of res:P8.S5.R07; not written here |
| rem:P8.S3.R05.ledger | (14)-(17) period and lift ideals of a CM field (general position, duality, norms), degree count | (5), open at the place of use | assigned to (L2); not written here |
| rem:P8.S3.R05.ledger | (18), (19) identities between size thresholds | (5), open at the place of use | assigned to (L2); not written here |
| rem:P8.S3.R05.ledger | (20)-(22) (A1) and (A12) for the instantiated tower data | (5), open at the place of use | assigned to (L2); not written here |
| rem:P8.S3.R05.ledger | (23) size analysis (`Final.sz_sizesMain`, 72 dominated declarations) | (5), open at the place of use | assigned to (L1); not written here |
| rem:P8.S3.R05.ledger | (24), (25) consequences of the size statement for the constants of Theorem A; positivity of the level primes | (1) | written in Step 1 of the proof of res:P8.S5.R07 (pointers `P.sizes_to_recursion`, `P.global_positive`, which are the Lean proofs of these conjuncts); the remark cites that proof |
| rem:P8.S3.R05.ledger | (26), (27) mass computation turning the bound of Theorem A into the main-row inequality | (1) | written in Step 6 of the proof of res:P8.S5.R07 (Lean `P.mass_formula_constant_one`, `P.form_gives_theorem_A`, the proofs of these conjuncts); the remark cites that proof |

## CHANGED OR ADDED RESULTS

- rem:P8.S3.R05.ledger changed (remark only, no mathematical statement): retitled "The other conjuncts of the first Lean root"; now states which conjuncts are R05, R05.C1, R05.L10, and where in the proof of res:P8.S5.R07 each of the conjuncts 10-27 is treated; Lean identifiers removed.
- No numbered result (theorem, lemma, definition, corollary) of this file was changed or added.

## STILL OPEN

- (no Ledger remark remains in this file)
- Conjuncts 10-23 of `PB.GlobalCores`: not proved in the paper; they are carried at their place of use by `rem:P8.S5.R07.ledger` in P8_S5_d.tex as (L1) (conjunct 23; entry point `Formalism.FourierDecayAlt.Final.sz_sizesMain`, 72 dominated declarations), (L2) (conjuncts 13-22; entry points `Final.jx_instLatticeSums`, `Final.jx_latticeSumsJoint`, `Final.jx_instSizes`, `Formalism.SA.P.smoothedSumBound` (14 dominated), `Final.lattices_general_position_bound`, `Final.ideals_match`, `Final.ideal_norm_formula`, `Final.field_extension_degree_facts`, `Final.jx_frameProducts`, `Final.jx_xIsLamOne`) and (L3) (conjuncts 10-12; entry points `Final.poisson_summation_text` (24 dominated), `Final.jx_poissonJoint`, `Final.jx_poissonStepJoint`).

## APPENDIX A REQUESTS

None from this file. (Conjunct 10 is a form of the Poisson summation formula on a lattice in a finite-dimensional real inner product space; if the editor of P8_S5_d cites it rather than writing it, the entry belongs to that file's report.)

## REQUESTS TO OTHER FILES

- P8_S5_d.tex, `rem:P8.S5.R07.ledger` and the proof of `res:P8.S5.R07`: the inputs (L1)-(L3) are now the only place in the paper where conjuncts 10-23 are stated; they must be written there (or kept as that file's Ledger). The sentence "They are items of \cref{rem:P8.S3.R05.ledger}" should no longer suggest that P8_S3_a carries them: rem:P8.S3.R05.ledger is now a pointer remark that sends them back to res:P8.S5.R07.
- P16_S13_a.tex (Appendix B): the row for `res:P8.S3.R05` (first root `globalCores (+20)`) may stay; if Appendix B counts Ledger remarks, `rem:P8.S3.R05.ledger` is no longer one.

## EDITORS' ITEMS

- Evidence lines 125 and 251 (local notations of the section proposed to the editors, W6): DISMISSED, blueprint-only.
- Evidence lines 217 and 244 ("the editors must assign the 18 conjuncts to numbered results"): APPLIED as far as this file can: each conjunct is assigned in the rewritten remark to its place of use in the proof of res:P8.S5.R07 (inputs (L1)-(L3), Steps 1 and 6); writing (L1)-(L3) is requested from P8_S5_d (above).
- Status sentence "Their place in the paper is to be fixed by the editors; until then the main row depends on them through this ledger entry": removed.
