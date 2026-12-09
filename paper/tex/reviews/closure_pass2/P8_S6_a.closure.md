# Closure Report for P8_S6_a (Pass 2)

## ITEMS
- **Old item (1)** (norm expansion on `\mathfrak T_{\deg}`, `L2`): **Kind (1) WRITTEN ELSEWHERE**. Now proved in Pass 2 of `P8_S2_b.tex` as `res:P8.S2.R06.L4` (with `L1`–`L3`), explicitly including $S=\mathfrak T_{\deg}$. Verified hypothesis match from `(T1)`, the concentration tie `(T5)`, and reduction datum clause `(1)` (`res:P14.S4.D01b`). Rewrote proof of `res:P8.S6.R05.L2` to cite `\cref{res:P8.S2.R06.L4}` and dropped old item (1).
- **Old item (2)** (three volume statements of `res:P8.S6.R05.L6` Steps 2, 5, 6): **Kind (5) STILL OPEN**, renumbered **item (1)** in `rem:P8.S6.R05.ledger` (cones 862 to 2,692).
- **Old item (3)** (archimedean estimates of `res:P8.S6.R05.L6` Steps 1, 7, 8): **PARTIALLY RESOLVED**. Step 8 (`GlobalTheory.T.localBound_productOverPlaces_label`, cone 979) proved in full as `res:P8.S6.R05.L15` (kind 4); Steps 1 and 7 (`localDataTailBound_closedForm_largeGaps` cone 4,070; `amplitude_hsNorm_le_degreeBound_realPlace` cone 2,434) kept as narrowed **item (2)** in `rem:P8.S6.R05.ledger`.
- **Old item (4)** (per-row count `perRowC` in `res:P8.S6.R05.L7` Step 4): **Kind (5) STILL OPEN**, renumbered **item (3)** in `rem:P8.S6.R05.ledger` (dom 599, cone 2,172).
- **Old item (5)** (genus mean of triples and maximal-lattice mass formula in `res:P8.S6.R05.L7` Step 5): **Kind (4) REAL ARGUMENT WRITTEN**. Added `res:P8.S6.R05.L16` (*Mass formula for maximal hermitian lattices*, `MaxFormula.main`) and `res:P8.S6.R05.L17` (*Genus mean of embedded datum triples*, `PairMean.main` / `PairsRow.main`, cone 1,169). Updated `L7` Step 5 and dropped old item (5).
- **Old item (6)** (normal forms of relevant degenerate terms in `L1(b)` and `L6` Steps 3–4): **Kind (4) REAL ARGUMENT WRITTEN**. Added `res:P8.S6.R05.L12`, `res:P8.S6.R05.L13`, and `res:P8.S6.R05.L14` (all cones < 800). Updated `L1(b)` and `L6` Steps 3–4 and dropped old item (6).

## CHANGED OR ADDED RESULTS
- `res:P8.S6.R05.L12` (ADDED, `\Origin{F}`): *Normal forms of a pair of flags and equal-flag identity* (`exists_nfFull_of_relevant_of_G_eq_zero`, `id_scal`, `id_lift`). Placed before `L1`; used in `L1(b)`.
- `res:P8.S6.R05.L1` (CHANGED proof of (b)): Updated to cite `res:P8.S6.R05.L12`~(a), (b), (c).
- `res:P8.S6.R05.L2` (CHANGED proof): Rewritten to cite `res:P8.S2.R06.L4` (`P8_S2_b.tex`).
- `res:P8.S6.R05.L13` (ADDED, `\Origin{F}`): *Adapted normal forms of relevant degenerate terms* (`exists_adaptedNormalForm_relevantTerm`, `adaptedNormalForm_normsMinors_eq_label`). Placed before `L6`; used in `L6` Step 3.
- `res:P8.S6.R05.L14` (ADDED, `\Origin{F}`): *Real normal forms at the archimedean places* (`adaptedNormalForm_gives_real_normal_form`, `frameC_holds`). Placed before `L6`; used in `L6` Step 4.
- `res:P8.S6.R05.L15` (ADDED, `\Origin{F}`): *Product bound over the archimedean places* (`localBound_productOverPlaces_label`, `prodC_holds`). Placed before `L6`; used in `L6` Step 8.
- `res:P8.S6.R05.L6` (CHANGED proof): Updated Steps 1–8 to cite `L13`, `L14`, `L15`, added volume chain pointers, and renumbered Ledger refs `(2)->(1)`, `(3)->(2)`.
- `res:P8.S6.R05.L16` (ADDED, `\Origin{F}`): *Mass formula for maximal hermitian lattices* (`GlobalTheory.Mass.MaxFormula.main`). Placed before `L7`; used in `L17` and `L7` Step 5.
- `res:P8.S6.R05.L17` (ADDED, `\Origin{F}`): *Genus mean of embedded datum triples* (`GlobalTheory.DegCnt.PairMean.main`, `GlobalTheory.PairsRow.main`). Placed before `L7`; used in `L7` Step 5.
- `res:P8.S6.R05.L7` (CHANGED proof): Updated Step 4 (`(4)->(3)`) and Step 5 (citing `L16`, `L17`).
- `rem:P8.S6.R05.ledger` (CHANGED): Narrowed from 6 items to 3 items `(1)`–`(3)`.

## STILL OPEN
- `rem:P8.S6.R05.ledger`, item (1): *The three volume statements of `res:P8.S6.R05.L6`* (Steps 2, 5, 6; cones 862 to 2,692): `GlobalTheory.T.integralUnipotent_covolume_finite_bounded` (dom 55), `GlobalTheory.T.integralStabiliser_covolume_le_indexWeight` (dom 84) with `GlobalTheory.T.covolume_referenceLattice_stabiliser_bounds` (dom 194), and `GlobalTheory.T.termAmplitude_le_covolume_localAmplitudes` (dom 57).
- `rem:P8.S6.R05.ledger`, item (2): *The tail bound and local dyadic estimate of `res:P8.S6.R05.L6`* (Steps 1 and 7; Step 8 is now proved in `L15`): `GlobalTheory.T.localDataTailBound_closedForm_largeGaps` (dom 41, cone 4,070) with `GlobalTheory.TypeAsm.locDatC_of_besselOfW`, and `GlobalTheory.T.amplitude_hsNorm_le_degreeBound_realPlace` (dom 294, cone 2,434) through `GlobalTheory.Amp.DegConv.deg_core` and `GlobalTheory.Amp.SchurNorm.lintegral_hsNormSq_ampJ_le`.
- `rem:P8.S6.R05.ledger`, item (3): *The per-row count of Step 4 of `res:P8.S6.R05.L7`*: `GlobalTheory.TypeAsm.perRowC` (dom 599, cone 2,172).

## APPENDIX A REQUESTS
Carried forward from Pass 1 (used in Step 2 of `res:P8.S6.R05.L11`; formalized as `GlobalTheory.Mass.UnimodLoc.exists_isom_of_isUnimodularAt`):

> **Theorem (uniqueness of unimodular hermitian lattices, unramified and split case).** Let $\Ep_{\mathfrak p}$ be a non-archimedean local field of characteristic $0$ and $E_{\mathfrak p}$ either an unramified quadratic field extension of $\Ep_{\mathfrak p}$ or the split algebra $\Ep_{\mathfrak p}\times\Ep_{\mathfrak p}$, with its non-trivial involution, and let $V$ be a non-degenerate hermitian space over $E_{\mathfrak p}$. Then any two $\cO_{E_{\mathfrak p}}$-lattices of $V$ that are unimodular (equal to their duals) are isometric, i.e. there is an isometry $g$ of $V$ with $gL=L'$. Consequently, for a CM field $E$ unramified over $\Ep$ at all finite places, all unimodular lattices of a hermitian space over $E$ lie in one genus.
>
> Reference: R. Jacobowitz, "Hermitian forms over local fields", American Journal of Mathematics 84 (1962), the section on modular lattices in the unramified case; see also O. T. O'Meara, Introduction to Quadratic Forms, for the analogous quadratic statement. (No theorem number is claimed.)

## REQUESTS TO OTHER FILES
- `label_index.tsv`: register new labels `res:P8.S6.R05.L12`, `res:P8.S6.R05.L13`, `res:P8.S6.R05.L14`, `res:P8.S6.R05.L15`, `res:P8.S6.R05.L16`, `res:P8.S6.R05.L17` (all `lemma`).
- `P16_S15.tex` (line 134): `rem:P8.S6.R05.ledger` now contains 3 remaining open items (previously 6; 3.5 resolved items removed).

## EDITORS' ITEMS
None (confirmed in `P8_S6_a.evidence.md`: no line addressed to the editors; all referee findings repaired; `audit_P8_f` has `needs_proof_repair: none`).
