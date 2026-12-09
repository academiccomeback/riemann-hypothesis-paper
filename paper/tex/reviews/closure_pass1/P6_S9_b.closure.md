# Closure report: P6_S9_b (closing editor, job P6_S9_b, 2026-11-30)

Ledger remarks before: 9. After: 4 (`res:P6.S9.R06.L3.Ledger`, `res:P6.S9.R06.L6.Ledger`, `res:P6.S9.R06.L7.Ledger`, `res:P6.S9.R06.Ledger`), each rewritten to say only what remains. The removed Ledger labels (`.D1.Ledger`, `.L2.Ledger`, `.L8.Ledger`, `.L9.Ledger`, `.L10.Ledger`) are referenced nowhere else in the paper (checked by grep).

Build `P6_S9_b_close`: OK, 26 pages (20 before), 0 undefined control sequences, 0 multiply defined labels. There are 90 undefined references, all to labels of other files; a script checked that every one is present in `label_index.tsv`. One overfull box > 10pt remains: 12pt, pre-existing, in D1 (a).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S9.R06.D1.Ledger | real datum, family datum | (1) | cited `res:P6.S6.R08` (a); the new remark `res:P6.S9.R06.D1.rem` lists the components the proofs use |
| res:P6.S9.R06.D1.Ledger | level-and-twist datum and base condition | (1) | cited `res:P4.S3.R11c` |
| res:P6.S9.R06.D1.Ledger | grid datum, Weil datum, volume datum, row conditions | (1) | cited the conventions of the section of `res:P6.S4.R02` |
| res:P6.S9.R06.D1.Ledger | coset vectors | (1) | same conventions, with D1 (c) |
| res:P6.S9.R06.D1.Ledger | coefficient system (W+, rho+) | (1) | cited `res:P6.S6.R10` |
| res:P6.S9.R06.D1.Ledger | operator e_0 | (1) | defined in D1 (b); action of Gamma cited from `res:P6.S4.R05` |
| res:P6.S9.R06.D1.Ledger | (H2) | (1) | cited `res:P6.S6.R08` (a), stated in words in the remark; unused |
| res:P6.S9.R06.D1.Ledger | (H11) | (1) | same as (H2) |
| res:P6.S9.R06.D1.Ledger | auxiliary prime q_0 of (R9) | (1) | the places datum in the conventions of `res:P6.S4.R02` |
| res:P6.S9.R06.L2.Ledger | enumeration of P^row_0 with the right number of minus signs | (1) | `res:P4.S3.R11b` (a) at j = 0, signature from `res:P3.S4.R01a`; cited in L2 Step 2 |
| res:P6.S9.R06.L2.Ledger | enumerations of P^row_i, 1 <= i <= m | (4) | new `res:P6.S9.R06.L12` (a); the row lists are defined and the counts proved |
| res:P6.S9.R06.L2.Ledger | enumerations of the core parameters | (4) | new `res:P6.S9.R06.L12` (b) |
| res:P6.S9.R06.L3.Ledger | single-lift statement (archimedean stable-range theta correspondence in Lean form, cuspidality, global factorisation) | (5) | kept; the Ledger states it precisely, with its three parts and sizes |
| res:P6.S9.R06.L3.Ledger | parameter relation (i) | (4) | combinatorial content proved in `res:P6.S9.R06.L12` (c) and used in L3 (i); the matching with the Lean relation ThetaPar is flagged as part of the open single-lift item |
| res:P6.S9.R06.L3.Ledger | Fock-vacuum property (iv) of the coset vectors | (4) | short uniqueness argument written in L3 (iv), with pointers |
| res:P6.S9.R06.L6.Ledger | Step 1: Poincare-series construction of one non-zero core period | (5) | kept; Ledger rewritten (entry points, chain of steps, sizes) |
| res:P6.S9.R06.L6.Ledger | orthogonality statement of Step 2 | (4) | new `res:P6.S9.R06.L14` (Schur relation via closability; one-place lemma via double commutant; induction over places); Step 2 cites it |
| res:P6.S9.R06.L6.Ledger | density statement of Step 3 | (4) | new `res:P6.S9.R06.L13` (uniform Sobolev bound over the whole group, then `res:P6.S6.R27.L2`); Step 3 cites it |
| res:P6.S9.R06.L7.Ledger | (T) existence of good frames | (5) | kept, sizes added |
| res:P6.S9.R06.L7.Ledger | (R_0) bottom rung | (5) | kept, sizes added |
| res:P6.S9.R06.L7.Ledger | (R_B) Fourier-Jacobi to Bessel rung | (5) | kept, sizes added |
| res:P6.S9.R06.L7.Ledger | (R_J) Bessel to Fourier-Jacobi rung | (5) | kept, sizes added |
| res:P6.S9.R06.L8.Ledger | (R1) implies (OffQ) (the remark said nothing was missing) | (1) | proved in `res:P6.S9.R06.L1`; remark removed |
| res:P6.S9.R06.L9.Ledger | normal form of frames | (3) | pointer `frame_normal` in L9 proof |
| res:P6.S9.R06.L9.Ledger | transport of the discrete-series condition | (3) | pointer `isDSHpk_tr` (computation already printed) |
| res:P6.S9.R06.L9.Ledger | irreducible reps of U(N_0) are of Harish-Chandra type | (2) | theorem of the highest weight, `res:A.6.7`, `res:A.8.5`; Lean proves it from scratch (pointer) |
| res:P6.S9.R06.L9.Ledger | unitarisability of the compact factor | (2) | Weyl's unitarian trick, named in the text; Lean pointer |
| res:P6.S9.R06.L9.Ledger | contragredient composed with conjugation is continuous irreducible | (3) | one sentence + pointer |
| res:P6.S9.R06.L9.Ledger | chi o Ad(Q) = psi_c | (3) | one phrase + pointer `chi_eq` |
| res:P6.S9.R06.L9.Ledger | Sobolev continuity of B_beta | (3) | `res:A.6.2` (b) + pointer |
| res:P6.S9.R06.L10.Ledger | gap of the last row model M_m | (4) | `res:P6.S9.R06.L12` (a), (d); L10 Step 2 rewritten; the stale reference "(by construction, L10.Ledger)" in Step 2 replaced by Lean pointers |
| res:P6.S9.R06.Ledger | final summary | (5) | rewritten: the theorem is established up to exactly the three open statements of L3, L6 Step 1, L7; resolved entries and the status phrase about the blueprint tracing queue removed |

## CHANGED OR ADDED RESULTS

res:P6.S9.R06.L12 (added): definitions of the signed parameter lists of the row nodes V_{i,0} and the core nodes P_iota at gap constant C (Lean parV/parD, parPi), with distinctness, counts, minus-sign counts, integrality, the block insertion from row i to row i+1, and the gap > 120 (r+ms)^3 of P^row_m under the row size conditions. Lean: card_parD, isRegular_parD, nMinus_parD, isHCParam_dual_parV, card_parPi, nMinus_parPi, isHCParam_parPi, parD_succ, entries_parD_le, gapOver_parD, lowsOver_of_sizeRows. Note for the auditor: the Lean lists parD i j have a second index j (row height). The statement prints only j = 0, the only case used (the row nodes V_{i,0}): (a) and (c) are the case j = 0 of card_parD / isRegular_parD / nMinus_parD and of parD_succ / entries_parD_le. (d) is gapOver_parD at C = 1, i = m, j = 0, combined with lowsOver_of_sizeRows; this is what fit_gap uses. For i = 0, "Par_C(V_{0,0}) = HC^Y_0" matches the definition (parD 0 0 consists of cloud and lows with the signs of HC^Y_0) and parRow_zero.
res:P6.S9.R06.L13 (added): (a) uniform Sobolev bound over all of U(V)(A_F) for values of a multiplicity map; (b) a period against an L^1 weight that vanishes on KF(M) vanishes on Sm(M). As in Lean, the level set and character are an arbitrary subset and an arbitrary function. Lean: period_eq_zero_of_vanishing_on_kFinite_values (b), mult_bound (a).
res:P6.S9.R06.L14 (added): a bounded continuous automorphic function orthogonal to all archimedean right translates of phi(w), w != 0, is orthogonal to all values of phi. Lean: integral_eq_zero_of_orthogonal_real_translates (its hypothesis FiniteVolume2 is discharged by the theorem VolFin.finVol, cited in the proof).
res:P6.S9.R06.D1.rem (added remark, not a numbered result with a statement to audit): where the data of D1 are defined, and which components are used.

## STILL OPEN

- res:P6.S9.R06.L3.Ledger: the single-lift statement (global theta lift of a multiplicity map along a stable-range pair with Fock-vacuum kernel is a multiplicity map, through an archimedean intertwiner independent of F), with the parameter relation ThetaPar it presupposes. Lean entry points: GlobalTheory.RowArrow.lifts_neg; GlobalTheory.PairLift.RuleLift.pairLifts (dominated 13, cone 3353), GlobalTheory.PairLift.cuspAll_of_lowAll (6 / 4578), lowAll_of_lowFock (8), GlobalTheory.LowerMembersRule.lowFock (5), GlobalTheory.RealPlaceTheta.exists_record_theta_all (3 / 2633), GlobalTheory.T.exists_seesaw_pair_of_theta_data (3 / 9912), GlobalTheory.FockInj.ptOf_injective (33); GlobalTheory.PairLift.FromSigned.thetaPar_partner (137 lines).
- res:P6.S9.R06.L6.Ledger: Step 1 of L6 (one non-zero core period at level K_0 by a coefficient Poincare series, threshold x_1(eps, C_F), C_F >= 6510). Lean: UpperTheory.Lit.Cusp.exists_cusp_form_theta_period_ne_zero (dominated 451, cone 6251), UpperTheory.Lit.realInputE_holds (960 / 10101), UpperTheory.Lit.Branch.packEx_of_eigen (143 / 1212), GlobalTheory.T.gridDepth_pays_every_loss (9 / 579).
- res:P6.S9.R06.L7.Ledger: existence of good frames (T) and the three rungs of the Bessel ascent. Lean: GlobalTheory.T.existsGoodGridFrames_of_depthFixed (1352 / 7455) with dependence_fixed (30 / 4450); nonvanishing_thetaTower_bottom_rung (15 / 7837); fourierJacobi_to_bessel_nonvanishing_tower (71 / 10518); bessel_to_fourierJacobi_nonvanishing_tower (120 / 10533); fockConjugates_span_depth_data (226).
- res:P6.S9.R06.Ledger: summary for the theorem; it depends exactly on the three items above.

## APPENDIX A REQUESTS

1. **Schur's lemma and von Neumann's double commutant theorem.** (a) Let (pi, H) be an irreducible unitary representation of a group G on a Hilbert space. Every bounded operator commuting with all pi(g) is a scalar. (b) Let M be a unital *-subalgebra of B(H). Its closure in the weak operator topology equals its bicommutant M''; in particular, if the commutant of pi(G) is C.1, the weak closure of the span of pi(G) is B(H). Reference: J. Dixmier, *Les algebres d'operateurs dans l'espace hilbertien (algebres de von Neumann)*, Chapter I, Section 3; R. V. Kadison and J. R. Ringrose, *Fundamentals of the Theory of Operator Algebras I*, Chapter 5 (double commutant theorem). Used in `res:P6.S9.R06.L14`, Steps 1 and 3.
2. **Closed operators and the spectral theorem.** Let A be a densely defined closed operator from a Hilbert space H to a Hilbert space K. Then A*A is a non-negative self-adjoint operator on H, and it is the operator attached to the closed quadratic form x -> ||Ax||^2 on dom(A). If a unitary U on H preserves dom(A) and ||AUx|| = ||Ax|| for x in dom(A), then U commutes with A*A and with its spectral projections. Reference: M. Reed and B. Simon, *Methods of Modern Mathematical Physics I: Functional Analysis*, Chapter VIII (von Neumann's theorem, spectral theorem); T. Kato, *Perturbation Theory for Linear Operators*, Chapter VI (representation theorem for closed forms). Used in `res:P6.S9.R06.L14`, Step 1.
3. **Garding smoothing.** Let (sigma, H) be a unitary representation of a Lie group G with smooth vectors H^infinity, a Frechet space for the Sobolev seminorms. For phi in C_c^infinity(G), sigma(phi) = integral of phi(g) sigma(g) dg maps H continuously into H^infinity. For w in H^infinity the integral converges in H^infinity, so continuous linear maps on H^infinity commute with it. If (phi_n) is an approximate identity, sigma(phi_n) x -> x in H. Reference: L. Garding, *Note on continuous representations of Lie groups*, Proc. Nat. Acad. Sci. USA 33 (1947); N. Wallach, *Real Reductive Groups I*, Chapter 1. Used in `res:P6.S9.R06.L14`, Step 1. (`res:A.6.2` (b), (c) cover the Sobolev topology and Dixmier-Malliavin, but not this statement.)

## REQUESTS TO OTHER FILES

- P6_S4_a (conventions of the section of `res:P6.S4.R02`): the description of a grid datum's vertex datum lists the ranks and signatures of the core spaces only. It should also state that the row nodes V_{i,0} (1 <= i <= m) have rank r + i(r+6) and m/2 negative entries at every real place (Lean `ChiGrid.Node.neg`, `LSp.IsV`), and that the grid parameters at gap constant C are those of `res:P6.S9.R06.L12`. L2 Step 2 of this file now states these facts and cites the vertex datum.
- P6_S4_a line 24, condition (Gap): "1 <= l+1 < m" should read "1 <= l < m" for the 1-indexed b of `res:P3.S4.R01`. This is referee finding F14, still unrepaired there; Lean `CuspAlongSmoothLifts.Sizes` agrees with `res:P6.S9.R06.L1` of this file.
- P6_S6_a (`res:P6.S6.R08` and its Ledger): (H2), (H11) and the real datum are still at the level of Lean names there. This file states (H2) and (H11) in words in `res:P6.S9.R06.D1.rem` and lists the components of a real datum that its proofs use; `res:P6.S6.R08` should state them in ordinary mathematics.

## EDITORS' ITEMS

- The evidence file has no lines addressed to "the editors". No audit file mentions P6.S9.R06 with "proof repair". The referee report's findings F1 to F13 were repaired by the writer (REVIEW RESPONSES); F14 is out of chunk and appears above under REQUESTS TO OTHER FILES. Nothing applied, nothing dismissed.
