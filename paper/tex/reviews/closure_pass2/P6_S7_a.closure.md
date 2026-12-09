# Closure report: P6_S7_a (second closing pass, job P6_S7_a, 2026-12-02)

Ledger remarks before this pass: 2 (`res:P6.S7.R05.ledger`, 5 items; `res:P6.S7.R06.ledger`, 6 items). After: 2 (same labels), rewritten: R05.ledger 4 items, R06.ledger 3 items; the transport of Theorem K and local matching to the triangles of the square is recorded once (R05.ledger item (3)) and referred to from R06.ledger item (1). Build `P6_S7_a_close2`: OK, 39 pages (was 33), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes above 10pt; 82 undefined references, all to labels present in `label_index.tsv`. Backup of the file before this pass: `build/scratch_close_P6_S7_a/P6_S7_a.before_pass2.tex`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S7.R05.ledger | (1) matching of theta parameters, `T.theta_parameters_match` (~232) | (5) | kept as item (1), description sharpened |
| res:P6.S7.R05.ledger | (2) conjugate jet formula, `T.bottomTriple_thetaKernel_minors_eq_const_conjJet` | (4) | new lemma `res:P6.S7.R05.L3` with proof (finite elements act on the finite factor; conjugation exchanges (-A,W) and (A,W); Fock jet formula); R05.L2 proof (iii) cites it |
| res:P6.S7.R05.ledger | (3) small-member kernel, `T.smallStage_bottomKernel_eq_term` (~177) | (5) | kept as item (2) |
| res:P6.S7.R05.ledger | (4) Step 1 of R05(c): inputs (i)-(iii) | (4) + (5) | derivation of (i)-(iii) from LM_h, TK_h, finite matching and irreducibility written ("Proof of (i) to (iii)" in R05(c), following `BotMatch.theta_bottom_minor_match`); the transported LM_h/TK_h, the finite-place matching and the irreducibility statement kept as item (3), with the structure of the formal proof of TK_h described |
| res:P6.S7.R05.ledger | (5) degree matching, `T.bottom_degree_match_real_quotient` (~162) | (5) | kept as item (4), now described in its two layers (equivariance of the real quotient ~76; invariant theory + Schur ~81) |
| res:P6.S7.R06.ledger | (1) (a) S1-S4 + transport | (5) | kept as item (1), merged with the realisation step of (b), (c) |
| res:P6.S7.R06.ledger | (2) (b) seesaw reduction, `T.seesaw_first_reduction_level` (~75) | (4) + (5) | chain written in the proof of R06(b) (next stage by plane splitting; step formula `res:P4.S7.R19`(a); absorption of character values; elimination); its Step 2 (realisation in the matrix framework) is item (1) |
| res:P6.S7.R06.ledger | (3) (c) step identity, `SqStepBig.theta_tower_step_norm_identity` (~84) | (4) + (5) | chain written after R06(c) (`res:P4.S7.R19`(b)); its Step 2 is item (1) |
| res:P6.S7.R06.ledger | (4) ratio of step factors, `T.thetaStepFactor_ratio_unit_gaussSumQuotient` (~57) | (4) | new lemma `res:P6.S7.R06.L1` with proof (ideal values; base places, unramified and ramified twist, Gauss sums; twist places; assembly) |
| res:P6.S7.R06.ledger | (5) (e) Witt tower of the square, comparison of square norms (~358) | (5) | kept as item (2) |
| res:P6.S7.R06.ledger | (6) (f) four bottom transports (~231) | (5) | kept as item (3) |

## CHANGED OR ADDED RESULTS

(N5) Definite theta pairs (unnumbered notation) -- changed: now lists (P1)-(P8), all fields of `GlobalTheory.NormSum.Pair` with `oddE0`, `WeilO`, `HeckeU` unfolded (moved from R02); `vartheta_{t_0}` cited to `res:P6.S2.R06b`; the `HeckeU.unr` clause stated correctly (trivial on units of Ô_E equal to 1 at every rational prime that is NOT conjugation-inert; the 1 Dec text had it inverted).
(N6) Adelic realisations (unnumbered notation) -- changed: tuple = `NormDict.Data`; admissible frame (F1)-(F4) = `IsFrame`; standard at finite points = `IsStdFrame`; Weil axioms = `IsInfFam` + `IsWeilDatumO`; "reads with scale r" = `NormExact.Reads`; dictionary = `IsDict`; exact with scale = `NormExact.IsExact` (no longer presupposes the dictionary); exact dictionary = both.
res:P6.S7.R02 -- changed: the "supplementing (N5) and (N6)" block and its three bullets removed (now in (N5), (N6)); assertion unchanged except the corrected `unr` clause; first root `GlobalTheory.NormRatio.theta_lift_petersson_norm_eq_rallis_integral`.
res:P6.S7.R02.L1 -- changed: hypothesis "X exact for P with scale r_X" (not a dictionary), G in the space 𝒯_P of (P5), readings with scale r_X; first root `GlobalTheory.NormExact.IsExact.reads_om`.
res:P6.S7.R03.L1 -- changed (form only): exactness by reference to (N6) (same clauses as before), "definite theta pair (N5)".
res:P6.S7.R05.L2.rem -- changed (references only): R02 clauses replaced by (P3)-(P5) of (N5) and the reading of (N6).
res:P6.S7.R05.L3 -- added: conjugate jet formula for bottom triangles; first root `GlobalTheory.T.bottomTriple_thetaKernel_minors_eq_const_conjJet`.
res:P6.S7.R06.L1 -- added: ratio of step factors (SF at t0 is a step ratio at t of SF at t when SF at t is non-zero); first root `GlobalTheory.SqStepArith.stepFac_ratio_core` (the grid-form `GlobalTheory.T.thetaStepFactor_ratio_unit_gaussSumQuotient` holds with all thresholds 0 and is a consequence).

## STILL OPEN

- res:P6.S7.R05.ledger; (1) matching of theta parameters in the proof of R05.L2; `GlobalTheory.T.theta_parameters_match` (~232 declarations, incl. `GlobalTheory.StdExpand.conj_stdFst_eq_sum` ~54). (2) small-member kernel; `GlobalTheory.T.smallStage_bottomKernel_eq_term` (~177). (3) local matching and Theorem K transported to hermitian triples, finite-place matching of bottom triangles, irreducibility statement; `GlobalTheory.SquareLM.twisted_square_local_matching` (~140), `GlobalTheory.SquareAgree.twisted_theta_integrals_agree` (17 own; with `T.exists_placewise_seesaw_triple_over_hermitian` 25, `T.twisted_theta_kernels_agree_up_to_scalar` 13, `SquareAgree.CoinvPass.coinv_passage`), `GlobalTheory.T.theta_bottom_finite_place_matching` (~81), `GlobalTheory.T.theta_lift_vanishes_of_irreducible_defect` (7); ~270 in all. (4) degree matching; `GlobalTheory.T.bottom_degree_match_real_quotient` (~162 = `T.real_quotient_bottom_invariants_equiv` ~76 + `T.realQuotient_minor_eq_const_smul_complementMinor` ~81).
- res:P6.S7.R06.ledger; (1) stage inputs S1-S4 and the realisation of stage triangles in the matrix framework (Step 2 of (b), (c)); `GlobalTheory.T.theta_integral_stage_convergent`, `T.theta_stage_kernel_characterization`, `T.theta_stage_liftable`, `T.theta_small_rank_stage_holds` (~240, of which ~217), `GlobalTheory.T.tower_stage_fit_factor_alt` (64 own), `GlobalTheory.HermitianSkewAdaptation.const_pair_alt`, `GlobalTheory.SqStepBig.theta_tower_step_pair_real_part`, `GlobalTheory.T.exists_realEmbeddings_sharedBase_towerStage` (11). (2) Witt tower of the square and comparison of square norms; `GlobalTheory.T.exists_grid_of_square_tower` (9), `GlobalTheory.T.theta_square_norm_comparison` (~349). (3) four bottom transports; `GlobalTheory.T.definiteBottom_*` (~231).

## APPENDIX A REQUESTS

None. (Classical facts used in the new proofs, the absolute value of a Gauss sum of a primitive local character and the splitting of a hyperbolic plane off a self-dual lattice with a primitive isotropic vector, are proved in the formalization and pointed to: `GlobalTheory.GaussDiv.gauss_dvd_pow`, `GlobalTheory.T.exists_hyperbolicPlane_split_hermitianLatticeSpace`, `GlobalTheory.T.skewHermitian_selfDual_lattice_hyperbolic_plane_splitting`.)

## REQUESTS TO OTHER FILES

- `P6_S7_b.tex`, `P6_S7_c.tex`, `P6_S7_d.tex`, `P6_S9_a.tex` (all results using definite theta pairs, adelic realisations, exactness or dictionaries of (N5), (N6)): (N6) now defines "exact with scale r_X" WITHOUT the dictionary conditions, as `GlobalTheory.NormExact.IsExact` does; a result that needs both must say "exact dictionary". (N5) now contains all clauses of `GlobalTheory.NormSum.Pair`; the parenthesis "(with definite theta pairs as in res:P6.S7.R02)" used elsewhere is now redundant but correct.
- Whoever audits (N5): the clause `HeckeU.unr` was printed inverted in the 1 Dec patch of `res:P6.S7.R02` ("equal to 1 at every conjugation-inert prime"); it is corrected in (N5)(P4). No other section file contains the inverted wording (checked by grep).
- `P13_S5_b.tex` (remark on `SquareLM.twisted_square_local_matching`, `SquareAgree.twisted_theta_integrals_agree`): the open transport is now recorded in one place, item (3) of `res:P6.S7.R05.ledger`; cite it.

## EDITORS' ITEMS

- APPLIED (editors' note for P6_S7_a): (N5) and (N6) compared with `NormSum.Pair`, `oddE0`, `WeilO`, `HeckeU`, `NormDict.Frame/IsFrame/Data/IsWeilOf/IsDict`, `NormExact.IsExact/IsStdFrame/Reads/IsScale/HasFinPart/period`, `IsWeilDatumO` field by field; missing clauses put into (N5), (N6); `res:P6.S7.R02` simplified without changing what it asserts (apart from the `unr` correction, which the Lean requires); `res:P6.S7.R03.L1` checked: it states the same exactness clauses and now refers to (N6).
- APPLIED: correction of the inverted `HeckeU.unr` clause (see above).
- APPLIED: `res:P6.S7.R02.L1` aligned with `IsExact.reads_om` (exactness only), so that the non-circularity argument of R03.L1(a) is a citation.
- DISMISSED (carried from pass 1, unchanged): m11 (cross-file renaming of t_0 and of the stage indices (p,q)); blueprint-only items (mis-resolved root `RawLift.GoodMod`, deps lists, `NormSmall`, owner of (BS)).
