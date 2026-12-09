# Closure report (Pass 3): P8_S5_g (unit P8.S5.R18, "Loop rows", with D1, L1-L24 and R18)

Section file: `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_g.tex`. Evidence: section `CLOSURE (PASS 3)` of `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_g.evidence.md`. Build `P8_S5_g_close3`: OK, 51 pages (was 29 after Pass 2 / Editorial; +22 pages), 0 undefined control sequences, 0 multiply defined labels, 0 missing characters in log, 0 non-ASCII bytes, 0 dangling references, 0 missing Lean names (404 unique Lean names verified).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P8.S5.R18.ledger | (1) mass formula along families and admissibility (`CritLevelGap.along_family`, `RowsRawMass.main`) | (4) real argument written (using (1) `res:P8.S6.R05.L10,L11,L16`, `res:P5.S3.R08`, `res:P14.S4.W20.L2,L3` and (2) `res:A.4.40`, `res:A.6.7`) | New Lemmas `res:P8.S5.R18.L15` (raw row mass and definite-complement mass) and `res:P8.S5.R18.L16` (mass formula and admissibility along families); cited in Step 0 and Step 1 of `res:P8.S5.R18.L6`. Dropped. |
| res:P8.S5.R18.ledger | (2) uniform counting constants (`rowCounts_uniform_constants_families`, including `GramHeight.height_bounds`) | (5) narrowed (Gram-height part closed via (4)) | Reduced Gram representatives and height bounds proved in new Lemma `res:P8.S5.R18.L17` (`GlobalTheory.GramHeight.height_bounds`), cited in Step 0, Step 2 (iii) and Step 2 (v) of `res:P8.S5.R18.L6`. Remainder (`mean_count_primitive_sublattices_over_genus`, `PairMean.main`, `count_terms_gramClass_over_sublattice`, `GenericMean.main`, `Partner.partners_le`) retained as narrowed Ledger item (1). |
| res:P8.S5.R18.ledger | (3) uniform amplitude bounds (`amplitude_bounds_uniform_large_gap_families`, cone ~25,379) | (5) still open | Renumbered as Ledger item (2); references in `res:P8.S5.R18.L6` updated. |
| res:P8.S5.R18.ledger | (4) determinant bound for pairs of flags ("Theorem A", `theorem_A_section`, `word_theorem_a_admissible`) | (4) real argument written | New Lemmas `res:P8.S5.R18.L18` (gluing lemma and hyperbolic splitting) and `res:P8.S5.R18.L19` (Theorem A, non-degenerate and degenerate cases); cited in Step 2 (ii) and Step 3 of `res:P8.S5.R18.L6`. Dropped. |
| res:P8.S5.R18.ledger | (5) small-term dichotomy for corank-one generic pairs ("Theorem B", `theorem_B_section`, `rowsT_small`) | (4) real argument written | New Lemma `res:P8.S5.R18.L20` (Theorem B and small-term corollary), using `res:P8.S5.R18.L18`; cited in Step 4 of `res:P8.S5.R18.L6`. Dropped. |
| res:P8.S5.R18.ledger | (6) construction of term ties, loop ties and auxiliary data (`AtR`, `YtR`, `tiesR`, `beta_l_unique`, `rMeasEx_all`, `coefWeightedLoc_uncond`, `hermRepUnram`) | (4) real argument written (using (1) `res:P5.S3.R03` and (2) `res:A.6.8`, `res:A.6.13`, `res:A.6.15`) | New Lemmas `res:P8.S5.R18.L21` (corank-one automorphism uniqueness), `res:P8.S5.R18.L22` (weighted matrix-coefficient integrability), `res:P8.S5.R18.L23` (existence of quotient root measures), and `res:P8.S5.R18.L24` (term ties, loop ties, row ties, term injectivity and gap-family instantiation); `res:P8.S5.R18.L7` and Step 2 of `res:P8.S5.R18` updated. Dropped. |
| res:P8.S5.R18.ledger | (7) decay in the infinite range (`DecS.decay_infinite_range`, `DecInf.decSm`) | (4) real argument written (using (2) `res:A.6.1`, `res:A.6.2`, `res:A.6.24`, `res:A.6.25`, `res:A.6.26`) | New Lemma `res:P8.S5.R18.L14` (infinitesimal decay of smooth matrix coefficients in the infinite range, establishing `res:P8.S5.R14.L9` (i)); paragraph "The gap input" updated. Dropped. |

## CHANGED OR ADDED RESULTS

- `res:P8.S5.R18.L14` — added: infinitesimal decay of smooth matrix coefficients in the infinite range (Lean `ReciprocityTheory.ChartRestriction.DS.DecInf.decSm`, plus `CompanionTheory.FamilyDerivativeExpansion.DecS.decay_infinite_range`).
- `res:P8.S5.R18.L15` — added: raw row mass and definite-complement mass (Lean `GlobalTheory.T.rows_raw_mass_and_genus_mass`).
- `res:P8.S5.R18.L16` — added: mass formula and admissibility along families (Lean `GlobalTheory.CritLevelGap.along_family`).
- `res:P8.S5.R18.L17` — added: reduced Gram representatives and height bounds (Lean `GlobalTheory.GramHeight.height_bounds`).
- `res:P8.S5.R18.L18` — added: gluing and hyperbolic splitting for a flag term (Lean `Formalism.MainNotions.LatticeGluingRadicals.lattice_lemma_one` and `lattice_lemma_two`).
- `res:P8.S5.R18.L19` — added: determinant bound for pairs of flags --- Theorem A (Lean `Formalism.MainNotions.LatticeGluingRadicals.theorem_A_section`, plus `Formalism.MainNotions.BridgeLemma.word_theorem_a_admissible`).
- `res:P8.S5.R18.L20` — added: small-term dichotomy for corank-one generic pairs --- Theorem B (Lean `Formalism.MainNotions.LatticeGluingRadicals.theorem_B_section`, plus `Formalism.MainNotions.BridgeLemma₂.rowsT_small`).
- `res:P8.S5.R18.L21` — added: uniqueness of corank-one pair automorphisms (Lean `beta_l_unique`).
- `res:P8.S5.R18.L22` — added: weighted integrability of discrete-series matrix coefficients (Lean `GlobalTheory.Sloc.CoefWeighted.coefWeightedLoc_uncond`).
- `res:P8.S5.R18.L23` — added: existence of quotient root measures for relevant terms (Lean `GlobalTheory.RMeasAll.rMeasEx_all`).
- `res:P8.S5.R18.L24` — added: term ties, loop ties, row ties and term injectivity (Lean `Formalism.L2.SG.LoopsTies.tiesR`, plus `AtR`, `CcR`, `YtR`, `tiesAt`, `BGW`, `MGW`, `GlobalTheory.hermRepUnram`).
- `res:P8.S5.R18.L6` — changed (proof only; statement unchanged): updated Steps 0, 1, 2 (i)--(iii),(v), 3, 4 to cite `res:P8.S5.R18.L15`--`L20` and renumbered remaining Ledger items (1)--(2).
- `res:P8.S5.R18.L7` — changed (parenthetical cross-reference in statement updated from Ledger item (6) to `res:P8.S5.R18.L24`; mathematical statement and proof unchanged).
- `res:P8.S5.R18` — changed (proof Step 2 updated to cite `res:P8.S5.R18.L21`--`L24` and `res:P5.S3.R03`, removing Ledger item (6); statement unchanged).
- `res:P8.S5.R18.ledger` — changed: five items closed (Pass 2 items (1), (4), (5), (6), (7)), item (2) narrowed by proving `GramHeight.height_bounds` in `L17`; only two large-cone items `(1)`--`(2)` remain.
- (Unnumbered paragraph "The gap input" also updated to cite `res:A.6.24`(c), `res:A.6.25`(b), `res:A.6.26` and `res:P8.S5.R18.L14`, removing reference to Pass 2 Ledger item (7).)

## STILL OPEN

- `res:P8.S5.R18.ledger`, item (1): uniform counting constants beyond the reduced-representative height bound already proved in `res:P8.S5.R18.L17` (`GlobalTheory.T.rowCounts_uniform_constants_families`, transitive cone ~5,250 declarations; chaining `GlobalTheory.T.mean_count_primitive_sublattices_over_genus`, `GlobalTheory.LoopC.PairMean.main` (dom 94), `GlobalTheory.T.count_terms_gramClass_over_sublattice` (dom 264), `GlobalTheory.LoopC.GenericMean.main` (dom 29), and `GlobalTheory.LoopC.Partner.partners_le` (dom 6)).
- `res:P8.S5.R18.ledger`, item (2): uniform amplitude bounds from the gap input and pointwise bounds (`GlobalTheory.T.amplitude_bounds_uniform_large_gap_families`, dom 53, transitive cone ~25,379 declarations; 7-link chain: `uniform_amplitude_bound_wide_range_large_gap`, `FamDlGap.ptDl_along_family_gap`, `CritLevelGap.tcritLow_along_family_gap`, `AmpFamGap.amplitudeNormDegree_along_family_largeGaps`, `DegStepG.degI_along_family`, `GapUAmp.abs_all_along_family_gap`, `GapAmp.schur_along_family`, `ampBounds_uniform_of_inputs`).

## APPENDIX A REQUESTS

none (all three Pass 1/Pass 2 requests — Poulsen's Schur lemma, density of $K$-finite vectors in smooth vectors, and Zuckerman's tensor product theorem — are already present in Appendix A as `res:A.6.24`(c), `res:A.6.25`(b), and `res:A.6.26` and are cited directly).

## REQUESTS TO OTHER FILES

- `paper/tex/reviews/label_index.tsv`: add `res:P8.S5.R18.L14` through `res:P8.S5.R18.L24` (lemmas, `P8_S5_g`).
- `paper/tex/sections/P8_S5_f.tex` (optional editorial cross-link): `res:P8.S5.R14.L9`~(i) is now proved in full by `res:P8.S5.R18.L14` (if desired, `P8_S5_f` may cite `res:P8.S5.R18.L14`).

## EDITORS' ITEMS

none
