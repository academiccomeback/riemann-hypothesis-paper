# Closure report: P8_S5_g.tex (unit P8.S5.R18, "Loop rows", with D1, L1-L10); job P8_S5_f+1

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P8.S5.R18.ledger | (1) mass formula along families (L6 Step 1) | (5) still open | Kept as item (1). |
| res:P8.S5.R18.ledger | (2) uniform counting constants (L6 Step 0) | (5) still open | Kept as item (2); now also names the reduced representatives with the minor bound used in Step 2 (v). |
| res:P8.S5.R18.ledger | (3) uniform amplitude bounds (L6 Step 2 (i)) | (5) still open | Kept as item (3). |
| res:P8.S5.R18.ledger | (4) determinant bound for pairs of flags, "Theorem A" (L6 Step 2 (ii)) | (5) still open | Kept as item (4). |
| res:P8.S5.R18.ledger | (5) count (Step 2 (iii)) and sum over Gram classes (Step 2 (v)) | (4) for (v); (5) for (iii) | Step 2 (v) written (minor bound of reduced representatives, norm-separated entry lattices, product of sums, packing bound 41^f). Item (5) now only the count (iii). |
| res:P8.S5.R18.ledger | (6) degenerate row estimate (L6 Step 3) | (5) still open | Kept as item (6). |
| res:P8.S5.R18.ledger | (7) corank-one estimate (L6 Step 4) | (5) still open | Kept as item (7). |
| res:P8.S5.R18.ledger | (8) covolume and covering steps of L7 | (5) still open | Kept as item (8); L7's proof now cites the item. |
| res:P8.S5.R18.ledger | (9) unfolding of the amplitudes (L8 Steps (1)-(4)) | (4) for Step (1); (5) for Steps (2)-(4) | Step (1) rewritten and proved (equivariance of the local functions under the unipotent radicals, character relation at relevant points via the cell representative; the earlier claim that the gap hypothesis and the Bessel property were used is corrected: the formal proof does not use them). Item (9) now Steps (2)-(4). |
| res:P8.S5.R18.ledger | (10) L9: hom and skew block covolumes, strict fundamental domain, measures | (4) skew block; (2) hom block; (3) fundamental domain and measures | Skew-block covolume proved (theta with theta + conj(theta) = 1, imaginary projection, kernel = ideal of F). Hom-block covolume: classical computation (self-dual middle lattice) written in two sentences with pointer. Strict fundamental domain: transport of structure, pointers; measures: re-indexing, pointer. Dropped. |
| res:P8.S5.R18.ledger | (11) construction of the term ties and loop ties | (5) still open | Kept as item (10). |
| res:P8.S5.R18.ledger | (12) mass_2 <= b^{64 m^2 f} | (4) real argument written | New Lemma res:P8.S5.R18.L10 (short vector by Minkowski for the trace form, orthogonal companion with a small element of an ideal, class count by orthogonal pairs, numerics), cited in (M2) of L5. Dropped. |
| res:P8.S5.R18.ledger | (13) components (G2)-(G4) of the gap input | (2) classical; one component (5) | (G2) = res:A.6.1 (b) (multiplicity one of the lowest K-type), proved in the archive; (G3) = res:A.6.1 (e) carried by the ties, proved in the archive; (G4) = the ten statements, justified in the proof of res:P8.S5.R14.L4 (a). The decay in the infinite range remains: new item (11). |

## CHANGED OR ADDED RESULTS

- res:P8.S5.R18.L10 added: for a point with the standing hypotheses and C^2 >= 55 max(1, 1/C_l), every orthonormal lattice of rank two in a hermitian plane over E has mass at most (b^{C m^2 f})^C; in particular mass_2 <= b^{64 m^2 f} if C_l >= 1.
- res:P8.S5.R18.L6 changed (reference only): in the statement, the parenthetical "(which holds by P6.S6.R43d (i) and Ledger item (13))" now reads "(which holds by P6.S6.R43d (i) and the paragraph The gap input above)"; no mathematical change.
- res:P8.S5.R18.L7 changed (reference only): in the statement, "(Ledger item (11))" now reads "(res:P8.S5.R18.ledger, item (10))"; no mathematical change.

## STILL OPEN

- res:P8.S5.R18.ledger, item (1): the mass formula along the families and the admissibility statements of L6 Step 1. Lean: GlobalTheory.CritLevelGap.along_family (dominated subtree 25), GlobalTheory.T.rows_raw_mass_and_genus_mass.
- item (2): the uniform counting constants (mean flag-pair count, extension classes with the reduced representatives and their minor bound, signature matching, partner count). Lean: GlobalTheory.T.rowCounts_uniform_constants_families; Formalism.MainNotions.BridgeLemma₂.rows_Zr_spec with UnitaryVolumeMass.stHH.
- item (3): the uniform amplitude bounds. Lean: GlobalTheory.T.amplitude_bounds_uniform_large_gap_families (53), BridgeLemma₂.rows_term_L2dec.
- item (4): Theorem A. Lean: BridgeLemma.word_theorem_a_admissible -> LatticeGluingRadicals.theorem_A_section -> lattice_theorem_A_from_degenerate (230; in a file of more than 9000 lines).
- item (5): the count of L6 Step 2 (iii). Lean: BridgeLemma₂.rows_count (17 lines; applies the mean flag-pair count of item (2) through rows_mean_real, rows_fibre_le).
- item (6): the degenerate row estimate. Lean: BridgeLemma₂.rows_RowsDeg_record (40).
- item (7): the corank-one estimate. Lean: BridgeLemma₂.corank_one_bound_of_injective_terms (242).
- item (8): covolume and covering steps of L7. Lean: GlobalTheory.T.covolume_integralUnipotentStabilizer_of_term (175), GlobalTheory.T.stabiliserCovolume_le_rootCoordinateCover (86).
- item (9): L8 Steps (2)-(4). Lean: GlobalTheory.T.normalisedLift_amplitude_eq_covolume_mul_local (94), localAmplitude_wittLift_eq_quotientIntegral (36), amplitudeConstant_eq_prod_covolumes (36).
- item (10): construction of the term ties and loop ties. Lean: Formalism.L2.SG.LoopsTies.AtR, YtR, tiesR, beta_l_unique, GlobalTheory.RMeasAll.rMeasEx_all, GlobalTheory.hermRepUnram, GlobalTheory.Sloc.CoefWeighted.coefWeightedLoc_uncond.
- item (11): the decay in the infinite range (component of (G4)). Lean: CompanionTheory.FamilyDerivativeExpansion.DecS.decay_infinite_range, through DecS.decay. Same as item (L1) of rem:P8.S5.R14.ledger.

## APPENDIX A REQUESTS

The three requests of the closure report of P8_S5_f (Zuckerman's tensor product theorem; Poulsen's Schur lemma for invariant forms on smooth vectors; density of K-finite vectors among smooth vectors) also serve the component (G4) of the gap input in this file. No further request. (Minkowski's convex body theorem is cited as res:A.3.1 (a); the covolume of a fractional ideal is cited, as before, from Neukirch, Algebraic Number Theory, Ch. I, Prop. 5.2.)

## REQUESTS TO OTHER FILES

- P14_S4_g.tex: the predicate called "concentration tie of P8.S5.R18" there is the predicate "concretely tied" of this file (paragraph "Concrete ties and the ranks row"); one name should be used (evidence of P8_S5_g, editors' item).
- P8_S5_c.tex (L4): its list of the clauses of the concrete tie is partial; the full list (seven clauses, including the local tie of the point and the frame condition) is in this file.
- File order (editors): P14.S4.W19 applies res:P8.S5.R18 in the mass-ratio form (res:P8.S5.R18.rk), which needs P14.S4.W20.L1 (a), later in file order; either move P14.S4.W20.L1 before P14.S4.W19, or move the ranks lemma before P8.S5.R18.
- reviews/label_index.tsv: add res:P8.S5.R18.L10 and res:P8.S5.R14.L7 (cited here).
- P15_S6.tex, res:A.6.1 (b): state the multiplicity one of the lowest K-type explicitly (cited here for (G2)).

## EDITORS' ITEMS

- Root check (first Lean root of the blueprint entry is CovNFormulaPf.main): dismissed, blueprint-only; the printed Lean line of res:P8.S5.R18 starts with LoopRowS.
- ORDER ISSUE P14.S4.W19 / P14.S4.W20.L1 (also referee F15): dismissed here (file order in Part XIV, not the printed text of this file); forwarded under REQUESTS TO OTHER FILES.
- "Concretely tied" versus "concentration tie" (one name): dismissed here, as this file already uses one name throughout; forwarded to P14_S4_g and P8_S5_c.
- Note on GlobalTheory.T.discreteSeriesCoef_pointwiseBound_unconditional: already resolved by the referee (alias of the root of P8.S4.R31); nothing to apply.
- Undefined reference res:A.6.1 (build note): resolved; the label now exists (P15_S6) and is in the label index.
