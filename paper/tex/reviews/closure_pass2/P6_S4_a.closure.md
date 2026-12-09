# Closure report: P6_S4_a (units P6.S4.R02, P6.S4.R02a, P6.S4.R03, P6.S4.R04) -- second closing pass

Closing editor, job P6_S4_a, 2026-12-02 (second pass; the first-pass report is kept in `reviews/closure_pass1/`). Build: `P6_S4_a_close`, 41 pages (33 after the first pass), 0 undefined control sequences, 136 undefined references (all to labels of other files present in `label_index.tsv`; every `\cref` target checked to be in the file or in the index), 15 overfull boxes (max 69pt). Ledger remarks: 2 before, 2 after (both rewritten to state only what remains).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P6.S4.R02.ledger | (F1), (F2) finite dimension of even stage spaces, existence of metrics (and vanishing of an element with one zero value) | (4) real argument | new res:P6.S4.R02.L8 (a)-(c): the proofs of res:P6.S3.R02 (b)-(d) transferred, the only change being the level clause (open level group, trivial character); Lean route checked (same general lemmas) |
| rem:P6.S4.R02.ledger | (F3) spanning by elements with a parameter, parameter of one value, independence, closure under the operations of L1 (b) | (4) real argument | res:P6.S4.R02.L8 (d), (e): Hecke operators at v not in S from the factorisation J = K_v J^(v) derived from the stage clauses; proofs of res:P6.S3.R02 (e)-(g) transferred |
| rem:P6.S4.R02.ledger | (F4) trivial bound of parameters | (4) real argument (classical input) | res:P6.S4.R02.L8 (f), via res:P6.S3.R02 (h) and the classical facts of res:P6.S3.R02.ledger (i) |
| rem:P6.S4.R02.ledger | (F5) one step up: adjoint, adjointness of upward lifts, non-vanishing of the semi-local zeta integral, Rallis formula, value of the adjoint, parameter transfer | (4) real argument | new res:P6.S4.R02.L10 (structured proof following `GlobalTheory.EvenOnto.stepUp` and its inputs; Rallis formula res:P4.S4.R03 (c) with its hypotheses checked; res:P6.S6.R42a.L2-L6 and res:P6.S3.R04 (a) transferred) |
| rem:P6.S4.R02.ledger | (F5) archimedean inputs: real zeta integrals of an even step (A1) and the upward span (A2) | (5) still open | stated precisely in Ledger item (i) with entry points; they rest on the archimedean theta correspondence for up-pairs (shared with res:P6.S3.R03, itself open) |
| rem:P6.S4.R02.ledger | (F6) non-vanishing of the L-values along the chain, injectivity of the chain parameter | (4) real argument | new res:P6.S4.R02.L9 (Euler-product factorisation, res:P6.S3.R03a (i) for the quotient characters, cancellation of multisets) |
| rem:P6.S4.R02.ledger | (C7) K-finite vectors lie in the span of intertwiner values | (4) real argument | new res:P6.S4.R02.L11 (absolute irreducibility of Harish-Chandra modules, K-finiteness of values, Lie stability via the Fock model, non-vanishing, Jacobson density); cited in res:P6.S4.R02.L5 |
| rem:P6.S4.R02.ledger | (C3) every pre-step extends to a step | (5) still open | stated precisely as (A3) in Ledger item (i) (archimedean intertwiners for up-pairs) |
| rem:P6.S4.R02.ledger | no unit lists all axioms of grid, Weil and volume data | (5) still open | Ledger item (ii) rewritten: the unverified sentence "the axioms not described are unused" replaced by the exact status; the top coefficient system identified as a construction (`coefPlus`); request to P6_S6_a |
| rem:P6.S4.R03.ledger | (i) res:P6.S4.R03.L5 (hermitian theta-span theorem, about 990 declarations) | (5) still open (reduced) | proof of L5 now prints the full chain of the formal proof with the idea of each step (reduction to bounded holomorphic forms; six-step reproducing-kernel argument; kernel identity via doubled theta series, unfolding of the Siegel Eisenstein series over the arithmetic group, Weil's Siegel formula A.5.4 and the heat equation); Ledger item (i) rewritten to what is not on the page (frame-model formulation and proofs of the steps, with sizes) |
| rem:P6.S4.R03.ledger | (ii) no unit defines real data in full | (5) still open | kept; request stands |

## CHANGED OR ADDED RESULTS

- res:P6.S4.R02.L8 -- added: soft properties of the stages of an even chain datum (finite dimension, metric, vanishing, spanning by and closure of "has parameter", independence, trivial bound), under A.6.2, A.6.3.
- res:P6.S4.R02.L9 -- added: non-vanishing holomorphic value at z = t/2 of L^S(z+1/2, ch(B,k) (x) chi'_k^{-1}) for B (n, (n-1)/2)-bounded off S, k < m; injectivity of ch(., k) placewise.
- res:P6.S4.R02.L10 -- added: one step up along an even chain (adjoint of u under io with transferred parameter st_k(B)), under A.5.1-A.5.5, A.5.8, A.5.10, A.6.1-A.6.3 (proof uses the archimedean inputs (A1), (A2) of rem:P6.S4.R02.ledger).
- res:P6.S4.R02.L11 -- added: K_infinity-finite vectors of the source model lie in the span of the values It(phi)w' on K-finite w', for any Weil datum with archimedean exponents, any vacuum vector and any intertwiner with the laws of res:P6.S3.R01 (11), under A.6.2.
- res:P6.S4.R02.L2 -- changed: hypothesis list now names A.5.5 (with A.5.4) and A.5.2, A.5.3 (required by the printed Rallis formula res:P4.S4.R03 used through L10); definitions it relies on (step: support condition and intertwiner laws made explicit; parameters, metrics moved to the Even chains paragraph, metric pure-tensor formula corrected to prod <v_tau, v'_tau>).
- res:P6.S4.R02 -- changed: hypothesis list now also names A.5.2, A.5.3, A.5.5 (same reason).
- res:P6.S4.R02.L5 -- changed (definition only): the notion of step it uses now states the support condition and the intertwiner laws explicitly; printed statement text unchanged.
- res:P6.S4.R02.L3, res:P6.S4.R02.L7 -- changed (definition only): the shared condition (Gap) in the Data paragraph corrected from 1 <= l+1 < m to 1 <= l < m (audit_FA6_01, finding 7); their statements already read (Gap) "with 1 <= l < m", so their meaning is unchanged.

## STILL OPEN

- rem:P6.S4.R02.ledger (i): archimedean inputs of even steps: (A1) real zeta integrals (statement of res:P6.S6.R42a.L14 for even steps), entry `GlobalTheory.T.evenThetaStep_realZeta_nonvanishing` / `GlobalTheory.EvenOntoRealZeta.realZeta`; (A2) upward span (statement of res:P6.S3.R05 (i) for even steps), entry `GlobalTheory.EvenOnto.UpLift.upSpan` from `GlobalTheory.T.liftUp_multiplicitySpaces_span_kFiniteVectors`; (A3) = (C3) extension of pre-steps, entry `GlobalTheory.T.evenRankThetaChain_weilDatum_extends_to_step` / `GlobalTheory.EvenOnto.StepExists.stepEx`. Entry points of 1-4 dominated declarations each, resting on the archimedean theta correspondence for up-pairs (`GlobalTheory.T.realThetaCorrespondence_upwardPair_both_directions`, `GlobalTheory.T.exists_realIntertwiners_upwardThetaPair`, `GlobalTheory.T.pairThetaLift_factors_through_intertwiner`), shared with res:P6.S3.R03 (order of 10^4 declarations; open there too).
- rem:P6.S4.R02.ledger (ii): no unit lists all axioms of grid data, their Weil data and volume data (`GlobalTheory.ChiGrid.GridData`, `GridData.Weil`, `GlobalTheory.FunObj.Vol`); definitional.
- rem:P6.S4.R03.ledger (i): res:P6.S4.R03.L5: the frame-model formulation and the proofs of the steps printed in its proof; `GlobalTheory.AdSpan.value_mem_span` (about 990 dominated), with `GlobalTheory.SW.kernel_identity` (782, including `GlobalTheory.SW.siegel_weil_definite`, 430), `GlobalTheory.T.thetaLiftFiniteVector_eq_translate_levelDatum` (about 300), `GlobalTheory.T.mem_span_thetaSeries_of_boundedHolomorphic` (about 160), `GlobalTheory.T.holomorphicUpToFactor_of_loweringKilled_torusWeight` (about 90); the remaining steps of `GlobalTheory.SW.SpanMain.theta_span` are small (5-60).
- rem:P6.S4.R03.ledger (ii): full definition of real data (`Formalism.IndefR.Links.RealDat`, `RealDat.IsModels` 21 clauses, `RealDat.IsThP` 7 clauses); definitional.

## APPENDIX A REQUESTS

- None new. (The highest-weight entry requested in the first pass still stands; the Jacobson density theorem used in res:P6.S4.R02.L11 is cited to S. Lang, Algebra, Ch. XVII, and is standard algebra, so no entry is requested.)

## REQUESTS TO OTHER FILES

- P6_S6_a (res:P6.S6.R08 (b), rem:P6.S6.R08.ledger) or a new definition unit: list all axioms of grid data, of their Weil data and of volume data (Lean `GlobalTheory.ChiGrid.GridData`, `GridData.Weil`, `GlobalTheory.FunObj.Vol`, `Vol.IsRow`), including the construction of the top coefficient system `GlobalTheory.IndefiniteRowSideFullHecke.LevelPlusSubgroup.coefPlus`; res:P6.S4.R02 and res:P6.S9.R06 quantify over these records.
- Editors / a definition unit for real data: the full model laws (`Formalism.IndefR.Links.RealDat.IsModels`, 21 clauses) and theta-pair laws (`RealDat.IsThP`, 7 clauses); used by res:P6.S4.R03, res:P6.S6.R08, res:P6.S9.R06.D1.
- P6_S3 (res:P6.S3.R03 and rem res:P6.S3.R03.ledger): the archimedean inputs (A1)-(A3) of rem:P6.S4.R02.ledger are the up-pair analogues of res:P6.S3.R03 (b)-(d); whoever closes res:P6.S3.R03 should state the lift and zeta laws for models in the up-pair relation (`GlobalTheory.EvenOnto.UpPair`) as well, so that (A1)-(A3) can be cited.
- P6_S6_f (N12 and res:P6.S6.R42a.L2, L3): these are stated for untwisted stages; res:P6.S4.R02.L10 uses them for even stages "with the same proofs" (open level group, trivial character). A one-line remark there that L2, L3 hold for any stage whose level group is open in the product of the lattice stabilisers would make the citation direct.
- Blueprint (editors), unchanged from the first pass: the Lean root `GlobalTheory.SW.level_theta_span` belongs to P6.S4.R03 (res:P6.S4.R03.L5), not to P6.S4.R02a.

## EDITORS' ITEMS

- (Gap) range in the Data paragraph (audit_FA6_01, finding 7, could not be fixed by the auditor outside the result environments): applied (1 <= l < m).
- Order of the metric's pure-tensor formula (convention clash with the Lean inner product): applied.
- First-pass dispositions (W6 conventions, numbering, L1 route, order problem of `exists_separating_models`, placement of `level_theta_span`, defining units, W4 theorem numbers, origin tag of R04): unchanged; nothing new to apply.
