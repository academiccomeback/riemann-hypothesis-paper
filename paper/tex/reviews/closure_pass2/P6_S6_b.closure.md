# Closure report: P6_S6_b (second closing pass, job P6_S6_b, 2026-12-02)

This report lists only what the second pass did (the first-pass report is kept in `reviews/closure_pass1/`).
Ledger remarks before: 2 (`res:P6.S6.R10b.Ledger`, items (i)-(iii); `res:P6.S6.R10c.Ledger`, items (a)-(e)). After: 2 (same labels;
`res:P6.S6.R10b.Ledger` (ii) reduced to the archimedean input of the new `res:P6.S6.R10b.L10`). Six lemmas added
(`res:P6.S6.R10b.L10` to `.L15`, with a notation paragraph), about 9 pages. Build `P6_S6_b_close`: OK, 38 pages (was 29),
0 undefined control sequences, 0 multiply defined labels; all undefined references are labels of the label index, except
`tab:B3-recF` (a table label of P16_S13_b, pre-existing).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S6.R10b.Ledger | (ii) derivation of (LC) from the published inputs (`twisted_thetaLift_cuspidal` -> `liftsCuspidal_of_functoriality`, cone 12,469) | (4) | written: `res:P6.S6.R10b.L11` (lifts to lower tower members vanish on Fock vectors: invariance, averaging to K-finite vectors, local vanishing by (AR1)), `.L12` (vanish for all theta functions: Fock density L5 + kernel bound L4), `.L13` (cuspidality: Witt decomposition, Weil datum of the lower member, Rallis's tower property, L12), `.L14` (factorisation through the intertwiner: K-finite reduction, L^2 embedding, multilinear factorisation over the places by the kernel law and Schur, Casselman-Wallach extension), `.L15` ((LC) for the five kinds of arrows, via the oriented data); archimedean input stated as `.L10` ((AR1), (AR2) for every arrow), whose Steps 1 and 2 remain open (item kept, rewritten) |
| res:P6.S6.R10b.Ledger | (i) the grid (GridPre, GridPre.Is) not defined in full | (5) | kept unchanged; now also the source of L10 Step 1 (prescribed parameters) |
| res:P6.S6.R10b.Ledger | (iii) realisation of a choice by a grid and transfer statements | (5) | kept unchanged |
| res:P6.S6.R10c.Ledger | (a) five SumOK field lemmas | (5) | kept: objects defined in P6_S6_a only by name |
| res:P6.S6.R10c.Ledger | (b) rationality of v_K | (5) | kept (same reason) |
| res:P6.S6.R10c.Ledger | (c) square estimates | (5) | kept (same reason; cones 12,000-15,000) |
| res:P6.S6.R10c.Ledger | (d) matching grid, transport, Bessel convergence | (5) | kept; the use of (LC) in the proof of R10c (d) now cites `res:P6.S6.R10b.L15` |
| res:P6.S6.R10c.Ledger | (e) thDn_act, idempotence of e_0 | (5) | kept (proofs read at top level: chain relations rel_dnFrom, rel_ioX and the Hecke eigen-map of GlobalTheory.Hk3.Core, undefined in the paper) |

## CHANGED OR ADDED RESULTS

- res:P6.S6.R10b.L10 — added: for every arrow of a grid (point with (Sz), row base, published inputs) and every tau, the splitting characters of the oriented datum have exponents and (AR1), (AR2) hold (Lean `exists_local`, `pairing_eq_zero`, `rulePar_of_pairPar`, `contragredientThetaParams_*`).
- res:P6.S6.R10b.L11 — added: lifts to lower members of the Witt tower of the receiving space vanish on Fock vectors (`GlobalTheory.LowerMembersRule.lowFock`; stated under (AR1) + smoothness of K-finite vectors instead of RulePar: stronger form).
- res:P6.S6.R10b.L12 — added: the same for every theta function (`GlobalTheory.PairLift.lowAll_of_lowFock`).
- res:P6.S6.R10b.L13 — added: lifts of values of multiplicity maps are cuspidal (`GlobalTheory.PairLift.cuspAll_of_lowAll`; no model of S needed: stronger form).
- res:P6.S6.R10b.L14 — added: lifts of listed forms by Fock vectors on any finite vector are F'(It(p)v) with F' in M(M_S) (`GlobalTheory.PairLift.RuleLift.pairLifts`; under (AR1), (AR2) instead of RulePar: stronger form).
- res:P6.S6.R10b.L15 — added: (LC) holds under the published inputs (`GlobalTheory.T.twisted_thetaLift_cuspidal`).
- res:P6.S6.R10b.Inputs — changed (remark, wording only): "L4 to L9" -> "L4 to L15"; names what enters through Ledger (ii), (iii).
- res:P6.S6.R10b.AssemblyLedger — changed (remark, wording only): (LC) now proved (L15); the open input named is L10's archimedean package.
- res:P6.S6.R10b.Ledger — changed (Ledger remark): item (ii) rewritten; first sentence "L1 to L15".
- (Not a numbered result, for the auditor: the grid paragraph's last sentence now says (LC) holds by L15; a new unnumbered paragraph before L10 defines the lift L_W, models, M(M), Pol, frames, finite vectors, exponents, the oscillator operators X*p, Y*p, the conditions (AR1), (AR2) and the oriented datum of an arrow. The proofs of R10b (a) and R10c (d) now cite L15 for (LC).)

## STILL OPEN

- res:P6.S6.R10b.Ledger (i): the grid of a real datum is not defined in full; Lean `GlobalTheory.Grid.GridPre`, `GlobalTheory.Grid.GridPre.Is` (defining file 565 lines; needs Node.Is, ArrS.Is, ArrT.Is, MeasDat.Is, HermitianOrthogonalExtensionData.Is, IsCosetVec, GridData parameters parD/parPi/parX).
- res:P6.S6.R10b.Ledger (ii): two steps of the proof of `res:P6.S6.R10b.L10`: (a) the block rule for the prescribed parameters along the arrows (`GlobalTheory.T.contragredientThetaParams_addBlockArrow`, `_removeBlockArrow`, `_columnArrows`, `_lastRowArrows`; cone about 490 each, shared); (b) the archimedean Rallis package for these ranks, the same as in `res:P6.S3.R03` (open in `res:P6.S3.R03.ledger`) plus its no-lower-occurrence clause (`GlobalTheory.T.exists_real_discreteSeries_data_theta_properties` = `GlobalTheory.RealPlaceTheta.exists_record_theta_all`, cone about 2,600, from A.6.1, A.6.2).
- res:P6.S6.R10b.Ledger (iii): `GlobalTheory.GridJoin.exists_gridPre` (306 dominated), `GlobalTheory.RightArrowCusp.lift_right_of_smooth` (cone about 1,160), `GlobalTheory.FlipRun.ga_eq_of_match`, `GlobalTheory.T.thetaKernel_downward_testGrid_eq_sender_grid`, `GlobalTheory.T.isCuspTyped_testGrid_iff_sender_grid_conj`, `GlobalTheory.T.testGrid_measure_domain_downward_eq_sender`.
- res:P6.S6.R10c.Ledger (a)-(e): unchanged from the first pass (sizes there); blocked by the objects of P6_S6_a that are defined only by name.

## APPENDIX A REQUESTS

1. **Rallis's tower property (constant terms of theta lifts).** Let S, T be non-degenerate hermitian spaces over a CM extension E/F of number fields, I a non-zero totally isotropic subspace of S with basis C (r' = dim I), S = I + B(S') + I' a Witt decomposition with B : S' -> S isometric, B*G_S B = G_{S'}, C*G_S B = 0, rk S = rk S' + 2r'. Let W be a Weil representation of U(S)(A) x U(T)(A) on the theta functions of M_{dim T x dim S}(A_E) and W' one of U(S')(A) x U(T)(A) with the same splitting character for T, mu a Haar measure on M_{dim T x r'}(A_E) with a fundamental domain Y of the rational matrices of measure 1, and for g in U(S)(A) put Psi'_g(z) = int_Y (W(g,1)Psi)(y C*G_S + z G_{S'}^{-1} B*G_S) dmu(y). Then Psi'_g is a theta function of (S',T) and, for every rapidly decreasing cusp form phi on U(T)(A), every Haar measure kappa on N_I(A) with a fundamental domain F_I of N_I(F), all integrals converging absolutely: int_{F_I} theta_W(Psi, phi)(n g) dkappa(n) = kappa(F_I) theta_{W'}(Psi'_g, phi)(1), where theta_W(Psi, phi)(g) = int_{[U(T)]} theta_W(g,h;Psi) phi(h) dh. Reference: S. Rallis, On the Howe duality conjecture, Compositio Math. 51 (1984) (the tower property and the constant-term computation); see also the exposition of the Rallis tower in Gelbart, Rogawski, Soudry and in Kudla's notes on the theta correspondence. Used in `res:P6.S6.R10b.L13` (3); archive: `GlobalTheory.T.constantTermLift_isotropicSubspace` (proved from scratch, cone 6,484).
2. **Oscillator formulas in the Fock model.** For a pair (S,T) of hermitian spaces, a Weil representation W whose splitting characters have exponents c_S, c_T at an archimedean place tau, frames of S and T at tau in which the forms are diagonal with entries +-1, and a theta function w which is a Fock vacuum at tau for the complex structure of the frames: the derivatives at 0 of W(exp(sX),1) and W(1,exp(sY)) (X, Y in the Lie algebras at tau) map the Fock vectors p(creation operators)w to Fock vectors (X*p)(creation operators)w, (Y*p)(...)w, where X*, Y* are explicit differential operators of order at most two on the polynomials in the matrix variables at tau, shifted by c_T tr X, resp. c_S tr Y (with the signs fixed by the frames); and the maximal compact subgroups act by degree-preserving linear substitutions of the variables times scalars. Reference: M. Kashiwara, M. Vergne, On the Segal-Shale-Weil representations and harmonic polynomials, Invent. Math. 44 (1978), Section 1; R. Howe, Transcending classical invariant theory, J. Amer. Math. Soc. 2 (1989), Section 2. Used in the paragraph "Oscillator operators" before `res:P6.S6.R10b.L10` and in L11, L14; archive: `GlobalTheory.VacuumCharacter.vacChar`, `GlobalTheory.LieScalar.lieFockAll`, `GlobalTheory.CompactFockAction.compactFockAll` (proved from the axioms of a Weil datum).

## REQUESTS TO OTHER FILES

- P6_S3.tex (`res:P6.S3.R03.ledger`): the archimedean Rallis package recorded there (`GlobalTheory.T.exists_provA_discreteSeries_archimedeanRallis`) is also the open input of `res:P6.S6.R10b.L10` (Step 2), for the parameters of the grid arrows (block rule), together with the no-lower-occurrence clause `GlobalTheory.T.no_thetaLift_discreteSeries_smaller_tower_member`; if that ledger is closed, it should state the package for parameters related by the block rule (`GlobalTheory.PairLift.PairPar`) so that L10 can cite it.
- P6_S6_a.tex (`rem:P6.S6.R08.ledger`, `rem:P6.S6.R10a.ledger`): unchanged request of the first pass: define the objects of `res:P6.S6.R10c.Ledger` (grid-choice classes, expansions, flat integrability and vectors; v_K; matched pairs, big and small kernels; j_X, theta_down, e_0 and the chain relations) so that its items can be written; and, if P6_S6_a defines the grids of a real datum, `res:P6.S6.R10b.Ledger` (i) can cite it.
- P16_S13_a.tex (Appendix B table): add rows for `res:P6.S6.R10b.L10` (`GlobalTheory.PairLift.RuleLift.exists_local`), `.L11` (`GlobalTheory.LowerMembersRule.lowFock`), `.L12` (`GlobalTheory.PairLift.lowAll_of_lowFock`), `.L13` (`GlobalTheory.PairLift.cuspAll_of_lowAll`), `.L14` (`GlobalTheory.PairLift.RuleLift.pairLifts`), `.L15` (`GlobalTheory.T.twisted_thetaLift_cuspidal`).
- P16 (Appendix D, if it lists the derivation of (LC) as open): only the two steps of L10 recorded in `res:P6.S6.R10b.Ledger` (ii) remain open.
- P6_S7_b.tex: it uses (LC); it may now cite `res:P6.S6.R10b.L15` for it.

## EDITORS' ITEMS

- No new lines addressed to the editors; the items of the evidence file were applied or dismissed by the first pass (unchanged).
- Status sentences: "This derivation is not reproduced in this paper" (old Ledger (ii)) removed with the rewrite; the two remaining "not reproduced" sentences (grid paragraph, L10 Step 2) point to open Ledger items.
