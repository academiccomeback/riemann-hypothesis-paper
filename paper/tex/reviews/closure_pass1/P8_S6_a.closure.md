# Closure report: P8_S6_a (unit P8.S6.R05, type bound and the degenerate diagonal part)

Closing editor, job P8_S5_h+1, 2026-11-30. Build: `P8_S6_a_close` OK, 27 pages (was 20), 0 undefined control sequences, 0 overfull boxes > 10pt.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P8.S6.R05.ledger | (1) dimension inequality Gamma_1 M(u) dim V_pi <= d_u (fibre bound of the column system), used in L1(e) | (4) real argument | new lemma res:P8.S6.R05.L8 (fibre bound) with full proof (invariances, stabiliser bound, Levi labels: multiplicativity, unitriangularity on K_u, surjectivity by a split-frame lift, counting); L1(e) sums it |
| rem:P8.S6.R05.ledger | (2) norm expansion on the degenerate set (L2) | (5) still open, narrowed | proof of L2 rewritten: reduction to the printed criterion res:P8.S2.R06 (i); stability of T_deg under the two actions proved; what remains ((N1), (N2), construction of the actions, shared with T_gen, T_ng) kept as item (1) |
| rem:P8.S6.R05.ledger | (3) three volume statements of L6 (Steps 2, 5, 6) | (5) still open | kept as item (2), sizes added |
| rem:P8.S6.R05.ledger | (4) archimedean estimates of L6 (Steps 1, 7, 8) | (5) still open | kept as item (3), sizes added |
| rem:P8.S6.R05.ledger | (5) lower bounds 1 <= Delta(t), 1 <= D_b(t) (L7 Step 2) | (4) real argument | new lemma res:P8.S6.R05.L9 (integrality of the minors: D_l d^{-2e(l)} is integral, by a determinant computation from the frame condition (iii) and unimodularity); L7 Step 2 cites it |
| rem:P8.S6.R05.ledger | (6) per-row count (L7 Step 4) | (5) still open | kept as item (4), sizes added |
| rem:P8.S6.R05.ledger | (7) comparison of row sums with genus sums (L7 Steps 3, 5) | (4) real argument | new lemmas res:P8.S6.R05.L10 (gluing along a primitive vector: (T-1)^f gluings, orbit-sum identity) and res:P8.S6.R05.L11 (row lattices as orbits of unimodular lattices of {e_a,f_a}^perp with z_u primitive; the identity of L7 Step 5 and the discriminant O_E/T_u of L_Lambda); L7 Steps 3 and 5 cite them |
| rem:P8.S6.R05.ledger | (8) genus mean of the triples (L7 Step 5) | (5) still open | kept as item (5), sizes added |
| rem:P8.S6.R05.ledger | (9) normal forms of relevant degenerate terms (L1(b), L6 Steps 3, 4) | (5) still open | kept as item (6), sizes added |

## CHANGED OR ADDED RESULTS

- res:P8.S6.R05.L8 — added — the fibre bound Gamma_1 w_u(Lambda) <= |Cl_u(Lambda)| under the concentration tie (Lean `PI.UnitaryDimensionFormula.FibreBound`, proved by `fibreBound_of` with the five step theorems).
- res:P8.S6.R05.L9 — added — integrality of the minors D_l(F_u,F'_t) d^{-2e(l)}; Delta_l is 0 or a positive integer; 1 <= D_b(t), and 1 <= Delta(t) when Delta(t) != 0 (in particular on Rel(u) under KH); a stronger form of the lower bounds of `GlobalTheory.TypeAsm.PairsLab.norms_of_relevant`.
- res:P8.S6.R05.L10 — added — gluing along a primitive vector (general hermitian-lattice statement; Lean `GlobalTheory.Mass.RowMean.main`, (a) = `RowMean.fibre_card`).
- res:P8.S6.R05.L11 — added — row lattices and the genus of the definite part: (a) L_Lambda integral with discriminant module O_E/T_u O_E (Lean `GlobalTheory.T.base_lattice_construction_holds`); (b) the row-sum/genus-sum identity (Lean `GlobalTheory.T.rowsGenus_weightedSumComparison`, statement `GlobalTheory.TypeAsm.RowsOrbC`).

No existing printed statement was changed.

## STILL OPEN

- rem:P8.S6.R05.ledger, item (1): (N1), (N2) of res:P8.S2.R06 (i) for the column data of u and the construction of the left and right actions on the terms (bijections and unitaries) used for the norm expansion on T_deg (L2); the same data and actions as for T_gen and T_ng (open in P8_S2_b). Lean: `Formalism.L2.SG.NormCut.colFreeAll`, `Formalism.L2.SG.Pf.SatGramActL.left_action_three_families` (dom 16), `Formalism.L2.SG.Pf.SatGramActR.right_action_three_families` (dom 11), through `left_action_of_local_data` (dom 54); assembled in `Formalism.L2.SG.Pf.normExpDegC_holds` (cone about 4300).
- rem:P8.S6.R05.ledger, item (2): the three volume statements of L6 (covolume of the integral unipotent group, of the integral stabiliser, factorisation of a term amplitude). Lean: `GlobalTheory.T.integralUnipotent_covolume_finite_bounded` (dom 55), `GlobalTheory.T.integralStabiliser_covolume_le_indexWeight` (dom 84) with `GlobalTheory.T.covolume_referenceLattice_stabiliser_bounds` (dom 194), `GlobalTheory.T.termAmplitude_le_covolume_localAmplitudes` (dom 57); cones 860 to 2700.
- rem:P8.S6.R05.ledger, item (3): the archimedean estimates of L6 (tail bound from the gap package; dyadic estimate of the local amplitude; product over the places). Lean: `GlobalTheory.T.localDataTailBound_closedForm_largeGaps` (dom 41, cone about 4000), `GlobalTheory.T.amplitude_hsNorm_le_degreeBound_realPlace` (dom 294), `GlobalTheory.T.localBound_productOverPlaces_label` (dom 13, cone about 980).
- rem:P8.S6.R05.ledger, item (4): the per-row count of L7 Step 4. Lean: `GlobalTheory.TypeAsm.perRowC` (dom 599, cone about 2200).
- rem:P8.S6.R05.ledger, item (5): the genus mean of the triples (L7 Step 5). Lean: `GlobalTheory.DegCnt.PairMean.main` (dom 134, cone about 1200) with `GlobalTheory.Mass.MaxFormula.main` (dom 25).
- rem:P8.S6.R05.ledger, item (6): normal forms of relevant degenerate terms (existence with D_j != 0; steps (1) and (5) of the identity-type argument of L1(b); adapted normal forms, their minors, the real normal form). Lean: `Formalism.L2.SG.KappaOffDiagonal.exists_nfFull_of_relevant_of_G_eq_zero` (via `Formalism.HermitianLatticeCounting.Final.S6.normalForm`, cone about 120), `Formalism.L2.SG.KappaOffDiagonal.isIdentity_of_equal_flags` (with `id_scal`, cone 44, `id_lift`, cone about 430), `GlobalTheory.T.exists_adaptedNormalForm_relevantTerm` (cone about 720), `GlobalTheory.T.adaptedNormalForm_normsMinors_eq_label`, `GlobalTheory.T.adaptedNormalForm_gives_real_normal_form` (dom 63, cone about 790).

## APPENDIX A REQUESTS

Proposed entry (used in Step 2 of the proof of res:P8.S6.R05.L11; the formalization proves it, `GlobalTheory.Mass.UnimodLoc.exists_isom_of_isUnimodularAt`):

> **Theorem (uniqueness of unimodular hermitian lattices, unramified and split case).** Let $\Ep_{\mathfrak p}$ be a non-archimedean local field of characteristic $0$ and $E_{\mathfrak p}$ either an unramified quadratic field extension of $\Ep_{\mathfrak p}$ or the split algebra $\Ep_{\mathfrak p}\times\Ep_{\mathfrak p}$, with its non-trivial involution, and let $V$ be a non-degenerate hermitian space over $E_{\mathfrak p}$. Then any two $\cO_{E_{\mathfrak p}}$-lattices of $V$ that are unimodular (equal to their duals) are isometric, i.e. there is an isometry $g$ of $V$ with $gL=L'$. Consequently, for a CM field $E$ unramified over $\Ep$ at all finite places, all unimodular lattices of a hermitian space over $E$ lie in one genus.
>
> Reference: R. Jacobowitz, "Hermitian forms over local fields", American Journal of Mathematics 84 (1962), the section on modular lattices in the unramified case; see also O. T. O'Meara, Introduction to Quadratic Forms, for the analogous quadratic statement. (No theorem number is claimed.)

## REQUESTS TO OTHER FILES

- P8_S2_b.tex (res:P8.S2.R06 and its Ledger remark res:P8.S2.R06.Ledger): the verification of (N1)-(N3) of res:P8.S2.R06 (i) recorded there is needed here also for the degenerate set T_deg of the diagonal system (res:P8.S6.R05.L2). The formalization constructs the left and right actions once for the three sets T_gen, T_ng, T_deg (`left_action_three_families`, `right_action_three_families`). If that file writes the verification, please state the action part for any set S of terms stable under the actions (or explicitly for the three sets), so that res:P8.S6.R05.L2 can cite it; the stability of T_deg is proved in res:P8.S6.R05.L2.
- P14_S4 files (definition of the definite rows/hypothesis record using the type bound, res:P14.S4.R06): no change needed; the labels of this file are unchanged and four lemmas were added (res:P8.S6.R05.L8 to L11).

## EDITORS' ITEMS

None found: the evidence file has no line addressed to the editors; the referee report (P8_S6_a.review.md) records all findings as repaired; audit_P8_f lists no proof repair for P8.S6.R05.
