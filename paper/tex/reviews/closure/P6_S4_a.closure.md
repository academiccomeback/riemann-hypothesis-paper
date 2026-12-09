# Closure report: P6_S4_a (units P6.S4.R02, P6.S4.R02a, P6.S4.R03, P6.S4.R04) -- third closing pass

Closing editor, job `P6_S4_a`, 2026-12-06 (third pass; prior reports are kept in `reviews/closure_pass1/` and `reviews/closure_pass2/`). Build: `P6_S4_a_close3`, 60 pages (41 after Pass 2; +19 pages), 0 undefined control sequences, 0 multiply defined labels, 205 undefined references (all to labels of other files verified present in `label_index.tsv`; 0 dangling `\cref` targets), 0 `Missing character` lines in `main.log`, 0 non-ASCII characters, consistent CRLF line endings, 29 overfull boxes > 10pt (max 69pt, in untouched `res:P6.S4.R04.L8`), 309/309 unique Lean names verified in the Lean declaration index. Ledger remarks: 2 before, 0 after.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| `rem:P6.S4.R02.ledger` | (i) archimedean inputs (A1) real zeta integrals, (A2) upward span, and (A3) = (C3) extension of pre-steps along an even chain | (4) real argument | Unfolded `UpPair` and `PreStep` in the *Even chains* paragraph; added `res:P6.S4.R02.L12`--`L16` with complete proofs following Lean via `res:P6.S3.R03.L3`, `res:P6.S3.R03`, `res:P6.S6.R42a.L12`--`L14`, `res:P6.S3.R05.L1`, and `res:P6.S4.R02.L11`; updated proofs of `res:P6.S4.R02.L10` and `res:P6.S4.R02.L5` |
| `rem:P6.S4.R02.ledger` | (ii) full axioms of grid, Weil, and volume data (`GridData`, `GridData.Weil`, `FunObj.Vol`, `Vol.IsRow`, `coefPlus`) | (1) written elsewhere now | Verified complete unfolding in `P6_S6_a.tex` (`res:P6.S6.R08`~(b), `res:P6.S6.R08.D1`~(a)--(e)); added direct `\cref` citations in the *Data* and *Descent and column chains* paragraphs; deleted `rem:P6.S4.R02.ledger` (0 external references) |
| `rem:P6.S4.R03.ledger` | (i) `res:P6.S4.R03.L5` (hermitian theta-span theorem and adelic reduction, ~994 dominated declarations) | (4) real argument (with (2) classical `res:A.5.4` for definite Siegel--Weil) | Added *The frame model and hermitian theta systems* and *Adelic matching context* paragraphs and the 6-lemma chain `res:P6.S4.R03.L6`--`L11` (`kernel_identity`, `kern_reproducing` + `thin_slab` + `kern_integrableOn_slab`, `SpanMain.theta_span`, `level_theta_span`, `mem_span_thetaSeries_of_boundedHolomorphic`, `AdSpan.span_std`); rewrote the proof of `res:P6.S4.R03.L5` to reduce to `res:P6.S4.R03.L11`; updated `rem:P6.S4.R02a.ledger` to cite `res:P6.S4.R03.L9` |
| `rem:P6.S4.R03.ledger` | (ii) full definition of real data (`RealDat`, `IsFam`, `IsModels`, `IsThP`) | (1) written elsewhere now | Verified complete unfolding in `P6_S6_a.tex` (`res:P6.S6.R08.D2`~(b), (d), (g), (h), (j)); added direct `\cref` citation in the *Real data* paragraph; converted `rem:P6.S4.R03.ledger` to a non-Ledger `[Note]` remark retaining `\label{rem:P6.S4.R03.ledger}` (cited by `P14_S2_k.tex` and `P6_S5_a.tex`) |

## CHANGED OR ADDED RESULTS

- `res:P6.S4.R02.L12` -- added: archimedean theta correspondence (lift/zeta laws and parameter rules in both directions) for up-pairs (`GlobalTheory.T.realThetaCorrespondence_upwardPair_both_directions`).
- `res:P6.S4.R02.L13` -- added: uniform archimedean intertwiners in both directions for up-pairs (`GlobalTheory.T.exists_realIntertwiners_upwardThetaPair`).
- `res:P6.S4.R02.L14` -- added: real zeta integrals of an even step (`GlobalTheory.T.evenThetaStep_realZeta_nonvanishing`).
- `res:P6.S4.R02.L15` -- added: upward span for an even step (`GlobalTheory.EvenOnto.UpLift.upSpan`).
- `res:P6.S4.R02.L16` -- added: extension of pre-steps to steps along an even chain (`GlobalTheory.T.evenRankThetaChain_weilDatum_extends_to_step`).
- `res:P6.S4.R03.L6` -- added: kernel identity for a hermitian theta system (`GlobalTheory.SW.kernel_identity`).
- `res:P6.S4.R03.L7` -- added: thin slabs, kernel integrability/boundedness, and reproducing formula (`GlobalTheory.SW.kern_reproducing`, stronger form incorporating `thin_slab` and `kern_integrableOn_slab` as part (a)).
- `res:P6.S4.R03.L8` -- added: theta-span theorem for a hermitian theta system (`GlobalTheory.SW.SpanMain.theta_span`).
- `res:P6.S4.R03.L9` -- added: hermitian theta-span theorem for a level datum (`GlobalTheory.SW.level_theta_span`).
- `res:P6.S4.R03.L10` -- added: adelic theta-span for bounded holomorphic forms up to a real scalar (`GlobalTheory.T.mem_span_thetaSeries_of_boundedHolomorphic`).
- `res:P6.S4.R03.L11` -- added: adelic theta-span in standard definite coordinates (`GlobalTheory.AdSpan.span_std`).
- `res:P6.S4.R02.L10` -- changed (proof completed and definition of up-pair unfolded; printed statement unchanged).
- `res:P6.S4.R02.L5` -- changed (proof completed via `L16` and definitions of pre-step/up-pair/grid/Weil/volume data unfolded or cross-referenced; printed statement unchanged).
- `res:P6.S4.R02.L7` -- changed (definition only: up-pair and pre-step unfolded; grid/Weil/volume data cross-referenced to `res:P6.S6.R08`~(b) and `res:P6.S6.R08.D1`~(a)--(e); printed statement unchanged).
- `res:P6.S4.R02.L2` -- changed (definition only: up-pair unfolded inside `step`; printed statement unchanged).
- `res:P6.S4.R02.L3` -- changed (definition only: grid/Weil/volume data cross-referenced to `res:P6.S6.R08`~(b) and `res:P6.S6.R08.D1`~(a)--(e); printed statement unchanged).
- `res:P6.S4.R02.L4` -- changed (definition only: grid/Weil/volume data cross-referenced; printed statement unchanged).
- `res:P6.S4.R02.L6` -- changed (definition only: grid/Weil/volume data and `Col+` cross-referenced; printed statement unchanged).
- `res:P6.S4.R02` -- changed (definition only: grid/Weil/volume data and `Col+` cross-referenced; printed statement unchanged).
- `res:P6.S4.R03.L5` -- changed (proof completed via `L6`--`L11` and real data cross-referenced to `res:P6.S6.R08.D2`; printed statement unchanged).
- `res:P6.S4.R03.L3` -- changed (definition only: real data cross-referenced to `res:P6.S6.R08.D2`; printed statement unchanged).
- `res:P6.S4.R03.L4` -- changed (definition only: real data cross-referenced to `res:P6.S6.R08.D2`; printed statement unchanged).
- `res:P6.S4.R03` -- changed (definition only: real data cross-referenced to `res:P6.S6.R08.D2`; printed statement unchanged).

## STILL OPEN

none

## APPENDIX A REQUESTS

none

## REQUESTS TO OTHER FILES

- `P14_S2_k.tex` (lines 263, 286, 443) and `P6_S5_a.tex` (line 487): these cite `rem:P6.S4.R03.ledger` for the previously open proof of `res:P6.S4.R03.L5` / real-data definitions. The label `rem:P6.S4.R03.ledger` is kept on a non-Ledger `[Note]` remark so no references dangle, but those citations may optionally be updated to point directly to `res:P6.S4.R03.L5` (or `res:P6.S4.R03.L6`--`L11`) and `res:P6.S6.R08.D2`.
- `P6_S6_f.tex` (`res:P6.S6.R42a.L2`, `L3`): unchanged optional cleanup from Pass 2 (a one-line remark that `L2`, `L3` hold for any stage whose level group is open in the product of lattice stabilisers would make the citation in `res:P6.S4.R02.L10` direct).
- Blueprint (editors): `GlobalTheory.SW.level_theta_span` is now stated and proved as `res:P6.S4.R03.L9` inside unit `P6.S4.R03` (not `P6.S4.R02a`).

## EDITORS' ITEMS

- All prior Pass 1/Pass 2 requests on `P6_S4_a` are resolved (`P6_S6_a` now contains the full grid/Weil/volume and real-data definitions in `res:P6.S6.R08`~(b), `R08.D1`, `R08.D2`; `res:P6.S3.R03.L3` now provides the archimedean theta record; `res:A.6.19` and `res:A.9.29` were merged into Appendix~A).
- No open Ledger remarks remain in `P6_S4_a.tex`.
