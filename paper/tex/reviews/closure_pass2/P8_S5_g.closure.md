# Closure report (Pass 2): P8_S5_g (unit P8.S5.R18, "Loop rows", with D1, L1-L13 and R18); job P8_S5_g+2

Section file: `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_g.tex`. Evidence: section `CLOSURE (PASS 2)` of `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_g.evidence.md`. Build `P8_S5_g_close`: OK, 29 pages (was 24 in Pass 1; +5 pages), 0 undefined control sequences, 0 multiply defined labels.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P8.S5.R18.ledger | (1) mass formula along families (`CritLevelGap.along_family`, `RowsRawMass.main`) | (5) narrowed | Chain written out in Step 1 of `res:P8.S5.R18.L6` and Ledger item (1) (`RowEx.main` -> `RowPerpMass.main` via `CyclicDisc.main` and `MaxFormula.main` -> `RowsRawMass.main` -> `form_of_ranks` -> `along_family` via `res:P14.S4.W20.L2,L3` and `WeylDimU.weyl_dimension`). |
| res:P8.S5.R18.ledger | (2) uniform counting constants (`rowCounts_uniform_constants_families`) | (5) narrowed | 5-link chain (`mean_count_primitive_sublattices_over_genus`, `PairMean.main`, `GramHeight.height_bounds`, `GenericMean.main`, `Partner.partners_le`) added to Step 0 of `res:P8.S5.R18.L6` and Ledger item (2). |
| res:P8.S5.R18.ledger | (3) uniform amplitude bounds (`amplitude_bounds_uniform_large_gap_families`, `rows_term_L2dec`) | (5) narrowed (`rows_term_L2dec` resolved) | `rows_term_L2dec` written in Step 2 (i) of `res:P8.S5.R18.L6`; 7-link chain of `amplitude_bounds_uniform_large_gap_families` added to Step 0 and Ledger item (3). |
| res:P8.S5.R18.ledger | (4) determinant bound for pairs of flags ("Theorem A") | (5) still open | Kept as item (4). |
| res:P8.S5.R18.ledger | (5) count of Step 2 (iii) (`rows_count`, cone 544) | (4) real argument written | New Lemma `res:P8.S5.R18.L11` ("Row count from the mean flag-pair count"), cited in Step 2 (iii) and Step 3 of `res:P8.S5.R18.L6`. Dropped. |
| res:P8.S5.R18.ledger | (6) degenerate row estimate (`rows_RowsDeg_record`, cone 1,193) | (4) real argument written (modulo items (2)-(4)) | Step 3 of `res:P8.S5.R18.L6` written in full (`rows_term_MINdec`, `rows_deg_term`, `rows_DetGeOne_of`, `degenerateFactorBound`, `rows_deg_count` via `res:P8.S5.R18.L11`, `rows_deg_prod`, Step 2 (v), `rows_GamD_le`, `rows_degB_le`, `rows_RowsDeg_record`). Dropped. |
| res:P8.S5.R18.ledger | (7) corank-one estimate (`corank_one_bound_of_injective_terms`, cone 1,348) | (5) narrowed to Theorem B | Step 4 of `res:P8.S5.R18.L6` rewritten with full chain (`rows_BetaUnique_of`, `rows_OneFibre_of`, `rows_OneFibre'_of'`, `small_term_of_corank_one_pair`, `corank_one_bound_of_fibres`, `corank_one_pair_count`, `small_term_amplitude_le`, `twoLabelCount_mul_amplitude_le`, `corankOneBound_le`); narrowed Ledger item (5) retains only Theorem B (`theorem_B_section`) and `rowsT_small`. |
| res:P8.S5.R18.ledger | (8) covolume and covering steps of L7 (cones 866 and 937) | (4) real argument written | New Lemmas `res:P8.S5.R18.L12` (covolume of the integral unipotent stabiliser in root coordinates) and `res:P8.S5.R18.L13` (root-coordinate covering bound for the pinned stabiliser); proof of `res:P8.S5.R18.L7` rewritten from them. Dropped. |
| res:P8.S5.R18.ledger | (9) L8 Steps (2)-(4) (`amp_lift`, `hsNormSq_amp_loc`, `prod_normSq_eq`) | (4) real argument written | Steps (2)-(4) of `res:P8.S5.R18.L8` written in full with the complete chain of intermediate statements and verified pointers (`normalisedMeasure_eq_prod_besselRootMeasures`, `exists_quotient_measure_unipotent_stabilisers`, `formAllC_holds`, `realOrbitalIntegral_hsNorm_eq_prod_local`, `locJ_map_eq'`, `quotientMeasure_besselModel_of_local_quotient`, `real_point_term_and_lift_same_real_double_coset`, `localRealData_functions_equivariant_continuous`, `hsNormSq_amplitude_doubleCoset_invariant`, `product_l2_positive`, `const_eq`). Dropped. |
| res:P8.S5.R18.ledger | (10) construction of term ties and loop ties | (5) still open | Renumbered as item (6); references in L7 and R18 Step 2 updated. |
| res:P8.S5.R18.ledger | (11) decay in the infinite range (`DecS.decay_infinite_range`) | (5) narrowed | Renumbered as item (7) with chain `DecS.decay` -> `DecS.decayM` -> `DecInf.decSm`; reference in "The gap input" updated to item (7). |

## CHANGED OR ADDED RESULTS

- `res:P8.S5.R18.L11` — added: row count from the mean flag-pair count (Lean `Formalism.MainNotions.BridgeLemma₂.rows_count`).
- `res:P8.S5.R18.L12` — added: covolume of the integral unipotent stabiliser in root coordinates (Lean `GlobalTheory.T.covolume_integralUnipotentStabilizer_of_term`).
- `res:P8.S5.R18.L13` — added: root-coordinate covering bound for the pinned stabiliser (Lean `GlobalTheory.T.stabiliserCovolume_le_rootCoordinateCover`).
- `res:P8.S5.R18.L6` — changed (proof only; statement unchanged): Step 0 and Step 1 expanded with chains; Step 2 (i) and (iii) updated (`rows_term_L2dec` and `res:P8.S5.R18.L11`); Step 3 written in full; Step 4 rewritten down to Theorem B.
- `res:P8.S5.R18.L7` — changed (reference in statement updated from item (10) to item (6); proof rewritten using `res:P8.S5.R18.L12` and `res:P8.S5.R18.L13`, removing Ledger item (8)).
- `res:P8.S5.R18.L8` — changed (proof only; statement unchanged): Steps (2)-(4) written in full, removing Ledger item (9).
- `res:P8.S5.R18` — changed (proof Step 2 reference updated from item (10) to item (6)).
- `res:P8.S5.R18.ledger` — changed: four items dropped (old (5), (6), (8), (9)); seven narrowed items `(1)`..`(7)` remain.

## STILL OPEN

- `res:P8.S5.R18.ledger`, item (1): mass formula along families (`GlobalTheory.CritLevelGap.along_family`, dom 25, cone 4,128; `GlobalTheory.T.rows_raw_mass_and_genus_mass`, cone 3,569), resting on `MaxFormula.main` (shared with `P8_S6_a`), gluing count, and `FamilyBesselBoundFirstPart`.
- item (2): uniform counting constants (`GlobalTheory.T.rowCounts_uniform_constants_families`, cone 5,250; 5-link chain written).
- item (3): uniform amplitude bounds (`GlobalTheory.T.amplitude_bounds_uniform_large_gap_families`, dom 53, cone 25,379; 7-link chain written).
- item (4): determinant bound for pairs of flags, Theorem A (`Formalism.MainNotions.BridgeLemma.word_theorem_a_admissible`, dom 233, cone 1,064).
- item (5): Theorem B, small-term dichotomy for corank-one non-scalar generic pairs (`Formalism.MainNotions.LatticeGluingRadicals.theorem_B_section`, dom 163, with `Formalism.MainNotions.BridgeLemma₂.rowsT_small`).
- item (6): construction of term ties and loop ties (`Formalism.L2.SG.LoopsTies.AtR`, `YtR`, `tiesR`, cone 5,939, with `beta_l_unique`, `rMeasEx_all`, `hermRepUnram`, `coefWeightedLoc_uncond`).
- item (7): decay in the infinite range (`CompanionTheory.FamilyDerivativeExpansion.DecS.decay_infinite_range`, cone 5,101, through `DecS.decay` -> `DecS.decayM` -> `DecInf.decSm`, dom 137; shared with `rem:P8.S5.R14.ledger` item (L1)).

## APPENDIX A REQUESTS

Carried forward from Pass 1: the three requests of the closure report of `P8_S5_f` (Zuckerman's tensor product theorem; Poulsen's Schur lemma for invariant forms on smooth vectors; density of K-finite vectors among smooth vectors) also serve component (G4) of the gap input in this file. No new Pass 2 requests.

## REQUESTS TO OTHER FILES

- `reviews/label_index.tsv`: add `res:P8.S5.R18.L11`, `res:P8.S5.R18.L12`, `res:P8.S5.R18.L13` (lemmas, `P8_S5_g`), in addition to Pass 1's `res:P8.S5.R18.L10` and `res:P8.S5.R14.L7`.
- Carried forward from Pass 1: `P14_S4_g.tex` / `P8_S5_c.tex` naming alignment ("concretely tied"); `P14.S4.W19` / `P14.S4.W20.L1` file order; `P15_S6.tex` (`res:A.6.1 (b)` multiplicity one).

## EDITORS' ITEMS

None new in Pass 2 (all Pass 1 editors' items were resolved or forwarded in Pass 1).
