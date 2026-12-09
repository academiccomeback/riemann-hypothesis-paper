# Closure report: P8_S6_c (Pass 2, job P8_S6_b+1)

Ledger remarks before: 1 (`res:P8.S6.R11.ledger`). Ledger remarks after: 0.
Build: `P8_S6_c_g` OK, 35 pages (was 27 in Pass 1; +8 pages, post-referee), 0 undefined control sequences, 0 multiply defined labels, 21 undefined references (all to other sections), 0 overfull boxes > 10pt (max 0pt).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P8.S6.R11.ledger | (i) compression formula (CF) of L3 | (4) real argument | Written as new Lemma `res:P8.S6.R11.L16` (`GlobalTheory.Jet.FormGapFree.formulaGap`, 141 declarations). `L3` updated to cite `L16`. Dropped. |
| res:P8.S6.R11.ledger | (ii) one-class bound of L8 (Iwasawa formula, unipotent covolume, Levi bound, unfolding; ~3100 decl cone) | (4) multi-link intermediate chain | Written as 3 new Lemmas: `res:P8.S6.R11.L19` (Iwasawa, unipotent covolume, Levi bound), `res:P8.S6.R11.L20` (adapted bases & one-class bound), `res:P8.S6.R11.L21` (unfolding over flag classes). `L8` updated to cite `L21` (`L19`, `L20`). Dropped. |
| res:P8.S6.R11.ledger | (iv) steps (1)-(3) of L12(a): unipotent cover, Sobolev bound, step bound | (4) real argument | Written as new Lemma `res:P8.S6.R11.L22` (`unipotent_orbit_cover`, `sobolev_bound`, `discreteSeries_stepBound_of_countingHypotheses`). `L12`(a) updated to cite `L22`. Dropped. |
| res:P8.S6.R11.ledger | (v) internals of L6 (orthogonal complement, stabiliser unfolding, local Gaussian & finite densities) | (4) real argument | Written as new Lemma `res:P8.S6.R11.L17` (`exists_unit_vector_orthogonal_instance_rank_three`, `StabUnfold.unfold_sib`, `continuousDensity_selfDualLatticeIndicator_at_unit`, `archimedean_density_product_testFunction_at_sign`). `L6` Steps 2 & 4 updated to cite `L17`. Dropped. |
| res:P8.S6.R11.ledger | (vi) class number bound $h_2(E)$ in L7(b) | (4) real argument | Written as new Lemma `res:P8.S6.R11.L18` (`rank_two_definite_unimodular_hermitian_class_bound`, `RankTwoCount.rankTwoClasses`). `L7`(b) updated to cite `L18`. Dropped. |
| res:P8.S6.R11.ledger | (viii) facts (F1), (F2) of L12 (representative systems, evaluation bound) | (4) real argument | Written as new Lemma `res:P8.S6.R11.L23` (`SmoothRepsType.repsExist`, `EvalBound.exists_contRep_bound_of_isKTypeOf`, `SmoothGrowth.convolutionSmoothL2`). `L12` updated to cite `L23`. Dropped. |

## CHANGED OR ADDED RESULTS

- `res:P8.S6.R11.L16` — added — compression formula for the lowest $K$-type (`GlobalTheory.Jet.FormGapFree.formulaGap`).
- `res:P8.S6.R11.L17` — added — orthogonal complement in rank $\ge 3$, stabiliser unfolding, and local Gaussian/finite densities.
- `res:P8.S6.R11.L18` — added — class number bound $h_2(E)\le 4^{\mathsf f}\rd_E^{5\mathsf f}(1+\mathsf f\log\rd_E)^{5\mathsf f}$ for definite binary unimodular hermitian lattices.
- `res:P8.S6.R11.L19` — added — real Iwasawa integration formula, unipotent radical covolume, and Levi factor bound.
- `res:P8.S6.R11.L20` — added — adapted bases, conjugation, and the one-class flag measure bound.
- `res:P8.S6.R11.L21` — added — unfolding over countable flag classes.
- `res:P8.S6.R11.L22` — added — unipotent orbit cover, Sobolev bound, and Lie-algebra step bound for L12(a).
- `res:P8.S6.R11.L23` — added — representative systems (F1) and evaluation bound (F2) for lowest-$K$-type intertwiners.
- `res:P8.S6.R11.L3`, `L6`, `L7`, `L8`, `L12` — proofs updated (no statements changed) to cite `L16`–`L23`; `res:P8.S6.R11.ledger` removed.

## STILL OPEN

None.

## APPENDIX A REQUESTS

None (Pass 1 had none; classical inputs used in Pass 2 — Hasse/Landherr `res:A.4.3`, Witt's theorem, Minkowski's lattice-point / class-number bounds, Siegel's volume of $\GL_{\mathsf j_i}$ — are already standard or cited from Appendix A).

## REQUESTS TO OTHER FILES

- `reviews/label_index.tsv` (editors): add the new labels `res:P8.S6.R11.L16` through `res:P8.S6.R11.L23` (all `lemma`, `P8_S6_c`), and remove `res:P8.S6.R11.ledger`.

## EDITORS' ITEMS

None new in Pass 2 (Pass 1 dismissed the blueprint `L1-L13` numbering proposal; new lemmas `L16`–`L23` continue `L14`–`L15`).
