# Closure report: P6_S7_a (third closing pass, job P6_S7_a, 2026-12-06)

Ledger remarks before this pass: 2 (`res:P6.S7.R05.ledger`, 4 items; `res:P6.S7.R06.ledger`, 3 items). After: 0 (both labels `res:P6.S7.R05.ledger` and `res:P6.S7.R06.ledger` are kept on brief non-Ledger remarks "Formal sources of ...", so external references from `P13_S5_b.tex` remain valid with 0 dangling references). Build `P6_S7_a_close3`: OK, 59 pages (was 39, +20 pages), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes above 10pt (max 9pt), 0 Missing character entries in `main.log`, 0 non-ASCII characters in `P6_S7_a.tex`, CRLF line endings preserved (774 CRLF, 0 bare LF), 325/325 Lean names verified in the Lean index, 0 invalid `\cref` targets. Backup before this pass: `build/scratch_close3_P6_S7_a/P6_S7_a.before_pass3.tex`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S7.R05.ledger | (1) matching of theta parameters, `GlobalTheory.T.theta_parameters_match` (~232) | (4) | closed by new lemma `res:P6.S7.R05.L4` (intertwining on the bottom stratum, comparison of normalised vacua up to everywhere-unit algebraic scalars, expansion of conjugated standard test function `StdExpand.conj_stdFst_eq_sum` and termwise reading); cited in `res:P6.S7.R05.L2` |
| res:P6.S7.R05.ledger | (2) small-member kernel, `GlobalTheory.T.smallStage_bottomKernel_eq_term` (~177) | (4) | closed by new lemma `res:P6.S7.R05.L5` (reading of small-member vacuum, place-model reading of conjugate-ideal indicator and unit-block translate, coset expansion `stdSnd_eq_sum`, jet evaluation with constant weights); cited in `res:P6.S7.R05.L2` |
| res:P6.S7.R05.ledger | (3) local matching and Theorem K for hermitian triples (`LM_h`, `TK_h`), finite-place matching of bottom triangles, vanishing on an irreducible quotient (~270) | (4) | closed by new lemmas `res:P6.S7.R05.L6` (`LM_h`: Darboux matching existence, Howe radical and semisimple real quotient, Dixmier's lemma and tensor factorisation), `res:P6.S7.R05.L7` (`TK_h` via matrix lift, graph+Dixmier scalar comparison and coinvariant passage at `v_1`; plus definite small-side irreducible vanishing), and `res:P6.S7.R05.L8` (uniqueness of matching triples + placewise matching of standard test vectors for both bottom and stage triangles); cited in `res:P6.S7.R05`(c) |
| res:P6.S7.R05.ledger | (4) degree matching of the bottom quotient, `GlobalTheory.T.bottom_degree_match_real_quotient` (~162) | (4) | closed by new lemmas `res:P6.S7.R05.L9` (real-quotient equivariances of a definite bottom triple) and `res:P6.S7.R05.L10` (Cauchy--Binet spanning of maximal-minor invariants, Pluecker complementary-minor map via invertible frames, Fock-orthogonal irreducibility and Schur's lemma, weight orthogonality); cited in `res:P6.S7.R05`(c) Step 4 |
| res:P6.S7.R06.ledger | (1) stage inputs (S1)--(S4) and matrix-framework realisation for Step 2 of (b), (c) (~315) | (4) | closed by new lemmas `res:P6.S7.R06.L2` ((S1) Weil convergence, (S3) lift via `L6`/`L7`/`L8`, (S4) definite $q=0$ density+irreducibility and indefinite $q\ge1$ Capelli operator + large-side irreducibility, (S2) kernel independence) and `res:P6.S7.R06.L3` (shared real embeddings and fitting base data, carried good geometry and comparison on a shared geometry, archimedean Cartan-involution rebasing, adapted step pair); cited in `res:P6.S7.R06`(a), (b), (c) |
| res:P6.S7.R06.ledger | (2) top stage triangle and comparison of square constants (~358) | (4) | closed by new lemma `res:P6.S7.R06.L4` ((a) direct orthogonal-sum top stage triangle; (b) tied real matching, null-space real-place separation, and away-unit comparison of regularised constants with top-stage factor); cited in `res:P6.S7.R06`(e) |
| res:P6.S7.R06.ledger | (3) four bottom transports (~231) | (4) | closed by new lemma `res:P6.S7.R06.L5` ((a) positive-definite isometry transport, (b) finite-adelic lattice move with splitting-character away-unit ratio, (c) unitary lattice-stabiliser frame change at split places, (d) comparison of Cartan data, lattice vacua, Fock frame substitutions and Haar measures); cited in `res:P6.S7.R06`(f) |

## CHANGED OR ADDED RESULTS

res:P6.S7.R05.L4 -- added: matching of theta parameters for the large member of a bottom triangle; first Lean root `GlobalTheory.T.theta_parameters_match`.
res:P6.S7.R05.L5 -- added: kernel formula for the small member of a bottom triangle at finite points; first Lean root `GlobalTheory.T.smallStage_bottomKernel_eq_term`.
res:P6.S7.R05.L6 -- added: local matching for admissible hermitian triples (`LM_h`); first Lean root `GlobalTheory.SquareLM.twisted_square_local_matching`.
res:P6.S7.R05.L7 -- added: Theorem K for admissible hermitian triples (`TK_h`) and vanishing of a definite theta lift on an irreducible quotient; first Lean root `GlobalTheory.SquareAgree.twisted_theta_integrals_agree` (and `GlobalTheory.T.vanishing_of_definite_small_irreducible` / `GlobalTheory.T.theta_lift_vanishes_of_irreducible_defect`).
res:P6.S7.R05.L8 -- added: finite-place matching of bottom and stage $(p,q)$ triangles; first Lean root `GlobalTheory.T.theta_bottom_finite_place_matching` (and `GlobalTheory.T.theta_finiteData_match_each_stage`, `GlobalTheory.T.theta_stage_nonzero_at_finite_places`).
res:P6.S7.R05.L9 -- added: real-quotient column and contragredient row equivariances of a definite bottom triple; first Lean root `GlobalTheory.T.real_quotient_bottom_invariants_equiv`.
res:P6.S7.R05.L10 -- added: complementary-minor identity in the real quotient of a definite bottom triple; first Lean root `GlobalTheory.T.bottom_degree_match_real_quotient` (and `GlobalTheory.T.realQuotient_minor_eq_const_smul_complementMinor`).
res:P6.S7.R06.L2 -- added: stage inputs (S1) to (S4) for stage $(p,q)$ triangles; first Lean root `GlobalTheory.T.theta_integral_stage_convergent` (and `GlobalTheory.T.theta_stage_kernel_characterization`, `GlobalTheory.T.theta_stage_liftable`, `GlobalTheory.T.theta_small_rank_stage_holds`).
res:P6.S7.R06.L3 -- added: realisation of stage triangles and hyperbolic-plane steps in the matrix framework of Theorem K; first Lean root `GlobalTheory.T.tower_stage_fit_factor_alt` (and `GlobalTheory.T.exists_realEmbeddings_sharedBase_towerStage`, `GlobalTheory.SqStepBig.theta_tower_step_pair_real_part`, `GlobalTheory.HermitianSkewAdaptation.const_pair_alt`, `GlobalTheory.T.tower_stage_successor_coefficients_alt`).
res:P6.S7.R06.L4 -- added: existence of the top stage $(p'_j,q'_j)$ triangle and comparison of square constants with its factor; first Lean root `GlobalTheory.T.theta_square_norm_comparison` (and `GlobalTheory.T.exists_grid_of_square_tower`).
res:P6.S7.R06.L5 -- added: four-step transport from a stage $(0,0)$ triangle to a bottom triangle; first Lean root `GlobalTheory.T.definiteBottom_stage_transport_same_constants` (and `GlobalTheory.T.definiteBottom_lattice_change_constants_awayUnit`, `GlobalTheory.T.definiteBottom_framesChange_stageZero`, `GlobalTheory.T.definiteBottom_tower_constants_differ_by_factor`).

No printed statement of any pre-existing numbered lemma or proposition was altered. Non-statement text updated: `(N9)` reference to `(Inp)` entry points; `res:P6.S7.R01.rem` note citing `GlobalTheory.SqTop.fieldDat` and `GlobalTheory.FunObj.SqNum.Model.isValChar_nu`; `res:P6.S7.R05.L2.rem` reference to `L4, L5`; proofs of `res:P6.S7.R05.L2`, `res:P6.S7.R05`(c), `res:P6.S7.R06`(a),(b),(c),(e),(f) updated to cite the new lemmas; `res:P6.S7.R05.ledger` and `res:P6.S7.R06.ledger` converted to brief non-Ledger "Formal sources of ..." remarks preserving their labels.

## STILL OPEN

none

## APPENDIX A REQUESTS

none

## REQUESTS TO OTHER FILES

- `P13_S5_b.tex` (lines 106 and 153, citing "item (3) of `\cref{res:P6.S7.R05.ledger}`"): `res:P6.S7.R05.ledger` is now closed and kept on a non-Ledger `[Formal sources of the bottom formula]` remark (so there are zero dangling references), and the transported local matching and Theorem K for hermitian triples are now proved in `res:P6.S7.R05.L6`, `res:P6.S7.R05.L7`, and `res:P6.S7.R05.L8`. Update the two citations in `P13_S5_b.tex` to cite `res:P6.S7.R05.L6`--`res:P6.S7.R05.L8` directly when convenient.

## EDITORS' ITEMS

- APPLIED (editorial context: `(N5)` and `(N6)` field-by-field check): re-verified every field of `GlobalTheory.NormSum.Pair`, `oddE0`, `WeilO`, `HeckeU`, `Pres`, `IsBottom`, `IsStdDatum`, `NormDict.{Frame, IsFrame, Data, IsWeilOf, IsDict}`, `NormExact.{IsExact, IsStdFrame, IsMaxLevel, IsScale, Reads, HasFinPart}`, and `IsWeilDatumO`; all clauses in `(N5)` and `(N6)` match the Lean definitions faithfully, with no missing axioms.
- APPLIED (editorial context: `GlobalTheory.FunObj.SqNum.Model.isValChar_nu` and `GlobalTheory.SqTop.FieldDat`): verified `GlobalTheory.SqTop.FieldDat`, `GlobalTheory.SqTop.fieldDat`, `GlobalTheory.IndefiniteRowSideFullHecke.ClassZetaValuationBounds.IsFieldData`, and `GlobalTheory.FunObj.SqNum.Model.isValChar_nu` against Lean, and added explicit pointers in `res:P6.S7.R01.rem` recording that `FieldDat` holds in grid form with all thresholds $0$ from `(Rec)` (`GlobalTheory.SqTop.fieldDat`) and that `isValChar_nu` packages the infinity-type and conductor data of the grid characters for $0\le s\le\mathrm{hr}_{ij}$.
