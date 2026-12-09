# Closure Report for P8_S6_a (Pass 3)

Closing editor (Pass 3), 2026-12-05. Build: `P8_S6_a_close3` OK, 56 pages (was 38 pages before Pass 3; +18 pages), 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` warnings, 0 non-ASCII bytes, 0 new overfull boxes > 10pt (1 pre-existing 53pt box in `L15`).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| `rem:P8.S6.R05.ledger` | Old item (1): three volume statements of `res:P8.S6.R05.L6` (Steps 2, 5, 6: `integralUnipotent_covolume_finite_bounded`, `integralStabiliser_covolume_le_indexWeight` with `covolume_referenceLattice_stabiliser_bounds`, `termAmplitude_le_covolume_localAmplitudes`) | (4) real argument | CLOSED: added `res:P8.S6.R05.L18`, `res:P8.S6.R05.L19`, `res:P8.S6.R05.L20` before `L6`; updated Steps 2, 4, 5, 6, 9 of `L6`; dropped old item (1) |
| `rem:P8.S6.R05.ledger` | Old item (2), Step 7: local dyadic amplitude bound at a real place (`amplitude_hsNorm_le_degreeBound_realPlace` through `deg_core`, `amplification_degenerate_side_piece_bound`, `fibreVolume_normalFormStabiliser`) | (4) real argument | CLOSED: added preparatory paragraph and `res:P8.S6.R05.L21`, `res:P8.S6.R05.L22` before `L6`; updated Step 7 of `L6` (also removed inaccurate mention of unused `SchurNorm.lintegral_hsNormSq_ampJ_le`) |
| `rem:P8.S6.R05.ledger` | Old item (2), Step 1: local Bessel data and two-sided majorant-length tail bound \eqref{eq:P8S6-tail} (`localDataTailBound_closedForm_largeGaps`, cone 4,070, with `locDatC_of_besselOfW`) | (5) still open (narrowed) | KEPT OPEN as the sole remaining item in `rem:P8.S6.R05.ledger`; noted that `BranchingSupport.HypsG` is already proved in `res:P8.S5.R14.L4` and `UniqGap` in `res:P6.S6.R43d`, isolating the Cayley-transform Pieri moment induction and local Bessel data assembly |
| `rem:P8.S6.R05.ledger` | Old item (3): per-row pair count of Step 4 of `res:P8.S6.R05.L7` (`GlobalTheory.TypeAsm.perRowC`, dom 599, cone 2,172) | (4) real argument | CLOSED: added preparatory paragraph and `res:P8.S6.R05.L23`, `res:P8.S6.R05.L24`, `res:P8.S6.R05.L25` before `L7`; updated Step 4 of `L7`; dropped old item (3) |

## CHANGED OR ADDED RESULTS

- `res:P8.S6.R05.L18` — added — *Covolume of the reference-lattice stabiliser* (`GlobalTheory.T.covolume_referenceLattice_stabiliser_bounds`, four-layer unipotent fundamental box and two-sided volume bounds).
- `res:P8.S6.R05.L19` — added — *Covolumes of the integral unipotent group and integral term stabiliser* (`GlobalTheory.T.integralUnipotent_covolume_finite_bounded` and `GlobalTheory.T.integralStabiliser_covolume_le_indexWeight`, via `L18`, normal-form measure independence, and commensurability index comparison).
- `res:P8.S6.R05.L20` — added — *Factorisation of the term amplitude* (`GlobalTheory.T.termAmplitude_le_covolume_localAmplitudes`, measure pullback, orbital unfolding, tensor Hilbert--Schmidt factorisation, and Poincar\'e/local constant cancellation).
- `res:P8.S6.R05.L21` — added — *Fibre volume of the unipotent group over the normal-form stabiliser* (`GlobalTheory.T.fibreVolume_normalFormStabiliser`, Iwasawa reduction, $R_0\cdot\Sigma_{\mathrm{sec}}$ factorisation, Gram-determinant projection, Siegel height box, and small-Gram volume bound).
- `res:P8.S6.R05.L22` — added — *Local dyadic amplitude bound at a real place* (`GlobalTheory.T.amplitude_hsNorm_le_degreeBound_realPlace`, one-side $L^2$ unfolding via `L21`, exterior-power Gram product bound, and convergent dyadic summation).
- `res:P8.S6.R05.L6` — changed — proof only (Steps 1, 2, 4, 5, 6, 7, 9 updated to cite `L18`--`L22`, clarify `BranchingSupport.HypsG` in `res:P8.S5.R14.L4`, and remove inaccurate Schur-norm mention); statement unchanged.
- `res:P8.S6.R05.L23` — added — *Weight sum over a fixed normal form and datum* (`GlobalTheory.T.hermFrame_weightSum_sameDatum_le`, split near-reference orbit representatives, three-layer relative-covolume bound, sublattice/near-lattice/gluing counts, and index-pair summation).
- `res:P8.S6.R05.L24` — added — *Frame-class weight bound per datum* (`GlobalTheory.T.sum_frameClassWeights_le_datumBound`, partitioning by signed block-antidiagonal pairing matrix and norm-$1$ scalar, unipotent pullback to one normal form, inner-lattice count, and `L23`).
- `res:P8.S6.R05.L25` — added — *Per-row pair count via embeddings into the definite quotient* (`GlobalTheory.TypeAsm.perRowC`, term data and triples in `Trip`, frame-class fibre factorisation, and `L24`).
- `res:P8.S6.R05.L7` — changed — proof only (Step 4 updated to cite `L25` via `L23`, `L24`); statement unchanged.
- `rem:P8.S6.R05.ledger` — changed — narrowed from 3 open items to 1 remaining open item (Step 1 of `L6`).

No existing printed theorem or lemma statement was changed.

## STILL OPEN

- `rem:P8.S6.R05.ledger` (single remaining item): *Local Bessel data and two-sided majorant-length tail bound \eqref{eq:P8S6-tail} in Step~1 of `res:P8.S6.R05.L6`*. Entry points: `GlobalTheory.T.localDataTailBound_closedForm_largeGaps` (dominated subtree 41, total cone about 4,070; via `GlobalTheory.TwoSidedMomentsGap.two_sided_moments_gap`, `GlobalTheory.T.oneMajorantLength_moment_lowestKType`, `Gp91.GlobalTheory.T.family_setup_cayley_recursion`, `Gp91.GlobalTheory.T.family_setup_cayley_bound`, `Gp91.GlobalTheory.T.bessel_functional_l2_bound_and_isometry`) and `GlobalTheory.TypeAsm.locDatC_of_besselOfW` (via `Formalism.L2.SG.Pf.LocF.locFactor_holds`). Note: two of the four components of `GlobalTheory.GapIn.Hyp` are already proved elsewhere (`BranchingSupport.HypsG` in `res:P8.S5.R14.L4` and `UniqGap` in `res:P6.S6.R43d`); what remains open here is the Cayley-transform Pieri moment induction for $l_a(x)^{\pm 1}$ and the local Bessel data assembly.

## APPENDIX A REQUESTS

none (the previous Pass 1/Pass 2 request on local uniqueness of unimodular hermitian lattices was already merged as `res:A.4.40`~(c), (d) on 2 December 2026).

## REQUESTS TO OTHER FILES

- `label_index.tsv`: register new labels `res:P8.S6.R05.L18`, `res:P8.S6.R05.L19`, `res:P8.S6.R05.L20`, `res:P8.S6.R05.L21`, `res:P8.S6.R05.L22`, `res:P8.S6.R05.L23`, `res:P8.S6.R05.L24`, `res:P8.S6.R05.L25` (all `lemma`).
- `P16_S15.tex`: regenerate Ledger summary entry for `rem:P8.S6.R05.ledger`, which now contains 1 remaining open item (Step~1 of `res:P8.S6.R05.L6`; previously 3 items).

## EDITORS' ITEMS

none
