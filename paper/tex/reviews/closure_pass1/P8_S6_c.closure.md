# Closure report: P8_S6_c (job P8_S6_b+3)

## ITEMS
| Ledger label | item | kind | action |
|---|---|---|---|
| res:P8.S6.R11.ledger | (vii) lattice-point counts of L2(b), L11(a) | (4) | new Lemma res:P8.S6.R11.L14 (rational points in a box), full proof; L2(b) shell sum, continuity, invariance written; L11(a) cites L14 |
| res:P8.S6.R11.ledger | (iii) two counting facts for near elements in L10 | (4) | new Lemma res:P8.S6.R11.L15 (near elements at a point), structured proof in six steps; L10 cites it |
| res:P8.S6.R11.ledger | (iv) step (4) of L12(a): mean value from cuspidality | (4) | written in L12(a); iteration pointed to the formalization |
| res:P8.S6.R11.ledger | (viii) (F3) cuspidality and level | (4) | written in L12, classical input res:A.6.1(f)(ii) |
| res:P8.S6.R11.ledger | (iv) steps (1)-(3) of L12(a): unipotent cover, Sobolev bound, step bound | (5) | kept, rewritten; step (1) description corrected to the Lean (choice of the step with small size ratio; Omega) |
| res:P8.S6.R11.ledger | (viii) (F1), (F2): representative systems, evaluation bound | (5) | kept, rewritten |
| res:P8.S6.R11.ledger | (i) compression formula (CF) of L3 | (5) | kept |
| res:P8.S6.R11.ledger | (ii) one-class bound of L8 (Iwasawa formula, unipotent covolume, Levi bound, unfolding) | (5) | kept |
| res:P8.S6.R11.ledger | (v) internals of L6 (Gaussian unfolding, unit vector, local densities) | (5) | kept |
| res:P8.S6.R11.ledger | (vi) class number bound h_2(E) in L7(b) | (5) | kept |

## CHANGED OR ADDED RESULTS
res:P8.S6.R11.L14 added (rational points in a box: finiteness and the bound (1 + 2 sqrt(n) e^{R/f}/(varsigma-bar(z) varsigma-bar(z')))^{2 n^2 f} <= (3 sqrt(n)/(varsigma-bar varsigma-bar'))^{2N} e^{2 n^2 R}; same for the distance d)
res:P8.S6.R11.L15 added (near elements: N_delta(z) = {1} if varsigma(z) >= 1/2; #N_delta(z) <= Pi_j(tau; 1 + 12 delta/t) at a point of type (j, tau); 0 < delta < 1/4)
(No printed statement of an existing numbered result changed.)

## STILL OPEN
res:P8.S6.R11.ledger; (i) compression formula of L3; GlobalTheory.Jet.FormGapFree.formulaGap; 141 declarations.
res:P8.S6.R11.ledger; (ii) one-class bound of L8; GlobalTheory.T.unitary_iwasawa_integration_formula_real_place (329), GlobalTheory.T.unipotentRadical_integral_points_covolume (219), GlobalTheory.T.levi_factor_integral_mod_integral_points_le (162), GlobalTheory.FlagUnfold.unfoldBound (854; cone about 3100).
res:P8.S6.R11.ledger; (iv) steps (1)-(3) of L12(a); GlobalTheory.DeepCover.unipotent_orbit_cover (11, with GlobalTheory.T.small_fundamental_set_real_unipotent), GlobalTheory.SobolevBound.sobolev_bound, GlobalTheory.T.discreteSeries_stepBound_of_countingHypotheses (43).
res:P8.S6.R11.ledger; (v) internals of L6; GlobalTheory.StabUnfold.unfold_sib (75), GlobalTheory.T.exists_unit_vector_orthogonal_instance_rank_three (30), GlobalTheory.T.continuousDensity_selfDualLatticeIndicator_at_unit, GlobalTheory.T.archimedean_density_product_testFunction_at_sign (25).
res:P8.S6.R11.ledger; (vi) class number bound of L7(b); GlobalTheory.T.rank_two_definite_unimodular_hermitian_class_bound (149).
res:P8.S6.R11.ledger; (viii) facts (F1), (F2) of L12; GlobalTheory.SmoothRepsType.repsExist (21), GlobalTheory.EvalBound.exists_contRep_bound_of_isKTypeOf, GlobalTheory.SmoothGrowth.convolutionSmoothL2 (44).

## APPENDIX A REQUESTS
None (the classical input of (F3) is the existing res:A.6.1(f)(ii)).

## REQUESTS TO OTHER FILES
None.

## EDITORS' ITEMS
- "Lemma list proposed for the editors: L1-L13": dismissed (blueprint-only; L14, L15 continue the numbering).
