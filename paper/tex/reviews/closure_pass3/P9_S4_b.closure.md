# Closure report: P9_S4_b (units P9.S4.R11, P9.S4.R12, P9.S4.R13, P9.S4.R09)

Closing editor, Pass 3, 2026-12-05. Ledger remarks before Pass 3: 3 (`rem:P9.S4.R11.ledger`, `rem:P9.S4.R12.ledger`, `rem:P9.S4.R09.ledger`). Ledger remarks after Pass 3: 2 (`rem:P9.S4.R12.ledger` completely closed and deleted; `rem:P9.S4.R11.ledger` and `rem:P9.S4.R09.ledger` shortened to only the genuinely deep remaining sub-constructions). Build `P9_S4_b_close3`: OK, 63 pages (41 before Pass 3; +22 pages), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt, 0 `Missing character` matches in `main.log`, 54 expected external references (0 dangling against `label_index.tsv`). All 441 unique Lean names (and all 48 first Lean roots) in `P9_S4_b.tex` verified in `decls.sqlite`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P9.S4.R12.ledger | (1) weight-$0$ \v{C}ech decomposition (`exists_weightZeroCocycle_eq_logDerivative_comb_add_coboundary`), symmetric Raynaud connection matrix (`exists_connection_matrix_invariant_basis`), and polynomial period defect (`exists_polynomial_defect_heatOperator_monomial`) | (4) real argument + (2) `res:A.9.27`(b) | closed completely via new Lemmas `res:P9.S4.R12.L10`, `res:P9.S4.R12.L11`, `res:P9.S4.R12.L12`; proof of `R12.L7` updated |
| rem:P9.S4.R12.ledger | (2) formal Taylor point at origin (`exists_formalPoint_origin_smoothCommGroupScheme`), abelian-locus KS heat values (`heatOperators_kodairaSpencer_formal_point_values`), and symbol uniqueness (`heatOperator_symbol_unique_principalPolarisation`) | (4) real argument + (2) `res:A.9.26`(b), `res:A.9.27`(a),(b) | closed completely via new Lemmas `res:P9.S4.R12.L13`, `res:P9.S4.R12.L14`, `res:P9.S4.R12.L15`; proof of `R12.L8` updated |
| rem:P9.S4.R12.ledger | (3) horizontal translation sections (`heatOperators_symbol_zero_torsion_points_horizontal`) and dual-number period variation (`unitPart_psi_tau_tangent_vector_variation`) | (4) real argument + (2) `res:A.9.26`(b), `res:A.9.27`(a) | closed completely via new Lemmas `res:P9.S4.R12.L16`, `res:P9.S4.R12.L17`; proof of `R12.L9` updated; `rem:P9.S4.R12.ledger` deleted (0 references in paper) |
| rem:P9.S4.R11.ledger | (1a) theta-coordinate section and key formula on normal covers in `R11.L4` (`thetaKeyFormula_normalCover_rational_thetaConstants`) | (4) real argument + (2) `res:A.8.8` | closed completely via new Lemma `res:P9.S4.R11.L10`; `R11.L4` now has 0 open items |
| rem:P9.S4.R11.ledger | (1b) minimal-order theta tuples, approximate Poincar\'e series, and Cartier ideal descent in `R11.L5` (`exists_finite_theta_tuples_least_orders_unitary`, `exists_unitaryApproxPoincareSeries`, `UPoinc.DescentPow.exists_idealSheaf_comap_uValThru`) | (5) still open | kept in shortened `rem:P9.S4.R11.ledger` item (1) |
| rem:P9.S4.R11.ledger | (2a) squared theta-coefficient monomial identity (`thetaTerm_coefficient_sq_eq_monomial_subfield`) and abelian-part subfield descent (`abelianPart_descends_of_thetaTerms_ratios`) in `R11.L6` | (4) real argument + (2) `res:A.8.8` | closed completely via new Lemmas `res:P9.S4.R11.L11`, `res:P9.S4.R11.L12`; proof of `R11.L6` updated |
| rem:P9.S4.R11.ledger | (2b) unitary Fourier pre-system construction in `R11.L6` (`GSep.exists_vPre_traitsOn_chart`) | (5) still open | kept in shortened `rem:P9.S4.R11.ledger` item (2) |
| rem:P9.S4.R11.ledger | (3a) canonical unitary Mumford family (`mumford_family_from_regular_base_coordinates`), open-locus classification (`classified_on_open_of_specialises_to_classified`), and dual-number stratum rigidity (`canonical_data_rigid_along_stratum`) in `R11.L7` | (4) real argument + (1) `res:P9.S4.R06`, `res:P9.S4.R06.L2` | closed completely via new Lemmas `res:P9.S4.R11.L13`, `res:P9.S4.R11.L14`, `res:P9.S4.R11.L15`; proof of `R11.L7` updated |
| rem:P9.S4.R11.ledger | (3b) extraction of lower unitary moduli datum in `R11.L7` (`VData.exists_divFrom`, `LowDat.exists_lower`, `lowerDatumObject_comes_from_base_of_linearPoints`) | (5) still open | kept in shortened `rem:P9.S4.R11.ledger` item (3) |
| rem:P9.S4.R11.ledger | (3c) semi-abelian descent in `R11.L8` (`Desc.ampleDiv_closure_on_chart`, `nonempty_descentSeparatedEmbedding`, `exists_localGroup_range_union_closedFibres`; also shared by `R09.L2`) | (4) real argument + (2) `res:A.9.7`(e), `res:A.9.26`(c), `res:A.9.28`(a) | closed completely via new Lemmas `res:P9.S4.R11.L16`, `res:P9.S4.R11.L17`, `res:P9.S4.R11.L18`; proof of `R11.L8` updated; removed from both `rem:P9.S4.R11.ledger` and `rem:P9.S4.R09.ledger` |
| rem:P9.S4.R09.ledger | (1a) eighth-power $W_8$-theta coefficient monomial identity in `R09.L4` (`eighthPower_thetaCoefficient_eq_const_mul_monomial`) | (4) real argument | closed completely via new Lemma `res:P9.S4.R09.L6`; proof of `R09.L4` updated |
| rem:P9.S4.R09.ledger | (1b) Siegel $W_8$-theta Fourier system (`exists_fourierTermSystem_regular_traits_given_chart`) and torsion theta descent (`torsion_theta_values_abelianPart_defined_over`) in `R09.L4` | (5) still open | kept in shortened `rem:P9.S4.R09.ledger` items (1)--(2) |
| rem:P9.S4.R09.ledger | (2) trait lower-base lifting & period roots (`exists_degeneration_data_tautologicalChart_of_trait`), canonical Mumford family & $n_0$-torsion rationality (`exists_mumford_family`), and generic-fibre matching (`trait_chart_generic_fibres_same`) in `R09.L5` | (4) real argument + (1) `res:P9.S4.R06`, `R06.L2`, `R06.L3` + (2) `res:A.9.2`(c) | closed completely via new Lemmas `res:P9.S4.R09.L7`, `res:P9.S4.R09.L8`, `res:P9.S4.R09.L9`; `R09.L5` now has 0 open items |

## CHANGED OR ADDED RESULTS

- `res:P9.S4.R11.L10` (added): theta-coordinate section and key formula on normal covers (first Lean root `GlobalTheory.T.thetaKeyFormula_normalCover_rational_thetaConstants`).
- `res:P9.S4.R11.L11` (added): squared theta-coefficient monomial identity over a subfield (first Lean root `GlobalTheory.T.thetaTerm_coefficient_sq_eq_monomial_subfield`).
- `res:P9.S4.R11.L12` (added): subfield descent of the abelian part from theta-term ratios (first Lean root `GlobalTheory.T.abelianPart_descends_of_thetaTerms_ratios`).
- `res:P9.S4.R11.L13` (added): canonical unitary Mumford family from regular base coordinates (first Lean root `GlobalTheory.T.mumford_family_from_regular_base_coordinates`).
- `res:P9.S4.R11.L14` (added): open-locus classification from a classified specialisation (first Lean root `GlobalTheory.T.classified_on_open_of_specialises_to_classified`).
- `res:P9.S4.R11.L15` (added): dual-number stratum rigidity of canonical unitary families (first Lean root `GlobalTheory.T.canonical_data_rigid_along_stratum`).
- `res:P9.S4.R11.L16` (added): relative ampleness of symmetric divisor closures on semi-abelian charts (first Lean root `GlobalTheory.Desc.ampleDiv_closure_on_chart`).
- `res:P9.S4.R11.L17` (added): separated projective model for semi-abelian descent (first Lean root `GlobalTheory.T.nonempty_descentSeparatedEmbedding`).
- `res:P9.S4.R11.L18` (added): local smooth group laws inside the separated model (first Lean root `GlobalTheory.T.exists_localGroup_range_union_closedFibres`).
- `res:P9.S4.R12.L10` (added): weight-$0$ \v{C}ech decomposition on a Raynaud extension (first Lean root `GlobalTheory.T.exists_weightZeroCocycle_eq_logDerivative_comb_add_coboundary`).
- `res:P9.S4.R12.L11` (added): symmetric connection matrix on a Raynaud extension (first Lean root `GlobalTheory.T.exists_connection_matrix_invariant_basis`).
- `res:P9.S4.R12.L12` (added): polynomial period defect of a basic heat operator (first Lean root `GlobalTheory.T.exists_polynomial_defect_heatOperator_monomial`).
- `res:P9.S4.R12.L13` (added): formal Taylor point at the origin of a smooth commutative group scheme (first Lean root `GlobalTheory.T.exists_formalPoint_origin_smoothCommGroupScheme`).
- `res:P9.S4.R12.L14` (added): formal-point action of abelian-locus Kodaira--Spencer operators (first Lean root `GlobalTheory.T.heatOperators_kodairaSpencer_formal_point_values`).
- `res:P9.S4.R12.L15` (added): uniqueness of the second-order heat symbol for a principal polarisation (first Lean root `GlobalTheory.T.heatOperator_symbol_unique_principalPolarisation`).
- `res:P9.S4.R12.L16` (added): horizontal translation sections under a flat heat operator (first Lean root `GlobalTheory.T.heatOperators_symbol_zero_torsion_points_horizontal`).
- `res:P9.S4.R12.L17` (added): dual-number variation of unit-part period trivialisations (first Lean root `GlobalTheory.T.unitPart_psi_tau_tangent_vector_variation`).
- `res:P9.S4.R09.L6` (added): eighth-power $W_8$-theta coefficient monomial identity (first Lean root `GlobalTheory.T.eighthPower_thetaCoefficient_eq_const_mul_monomial`).
- `res:P9.S4.R09.L7` (added): lower-base cubical lifting and $n_0$-th period root extraction from a trait (first Lean root `GlobalTheory.T.exists_degeneration_data_tautologicalChart_of_trait`).
- `res:P9.S4.R09.L8` (added): canonical Mumford family via $E_8$-tensoring and $n_0$-torsion rationality (first Lean root `GlobalTheory.T.exists_mumford_family`).
- `res:P9.S4.R09.L9` (added): matching generic fibres between a Siegel trait and its tautological chart (first Lean root `GlobalTheory.T.trait_chart_generic_fibres_same`).
- (No existing theorem or lemma statements were modified; only proofs of `R11.L4`, `R11.L6`, `R11.L7`, `R11.L8`, `R12.L7`, `R12.L8`, `R12.L9`, `R12`, `R09.L4`, `R09.L5` and the Ledger remarks were updated.)

## STILL OPEN

- `rem:P9.S4.R11.ledger` (1): minimal-order theta tuples, approximate Poincar\'e series, and Cartier ideal descent in `res:P9.S4.R11.L5` (`GlobalTheory.T.exists_finite_theta_tuples_least_orders_unitary`, ~62 dominated; `GlobalTheory.T.exists_unitaryApproxPoincareSeries`, ~279; `GlobalTheory.UPoinc.DescentPow.exists_idealSheaf_comap_uValThru`, ~16 further beyond `exists_unitaryApproxPoincareSeries`, ~295 total).
- `rem:P9.S4.R11.ledger` (2): unitary Fourier pre-system ($W=(1)$) construction in `res:P9.S4.R11.L6` (`GlobalTheory.GSep.exists_vPre_traitsOn_chart`, ~320 dominated).
- `rem:P9.S4.R11.ledger` (3): extraction of the lower unitary moduli datum in `res:P9.S4.R11.L7` (`GlobalTheory.VData.exists_divFrom`, ~441 dominated, via `GlobalTheory.LowDat.exists_lower`, ~305, and `GlobalTheory.T.lowerDatumObject_comes_from_base_of_linearPoints`, ~107).
- `rem:P9.S4.R09.ledger` (1)--(2): normal $W_8$-theta Fourier system with traits (`GlobalTheory.T.exists_fourierTermSystem_regular_traits_given_chart`, ~354 dominated) and torsion theta descent (`GlobalTheory.T.torsion_theta_values_abelianPart_defined_over`, ~172 dominated), both inside `res:P9.S4.R09.L4`.

## APPENDIX A REQUESTS

- None (Pass 2's Request 1 was merged as `res:A.9.27` on 2 Dec 2026 and is now cited throughout `R12`; Pass 2's Request 2 was merged as `res:A.9.30` on 2 Dec 2026, though per Editorial pass `ED9_a` its supporting form in `res:A.9.30`(iii) is real rather than rational/integral-up-to-multiple as required by `PolFan.IsStrict`, so `res:A.9.30` remains uncited in `R13`/`R09`).

## REQUESTS TO OTHER FILES

- None (`rem:P9.S4.R12.ledger` had zero incoming references from any other section file, so deleting it creates zero dangling references; `rem:P9.S4.R11.ledger` and `rem:P9.S4.R09.ledger` retain their labels).

## EDITORS' ITEMS

- All prior editorial items (Pass 1, Pass 2, Pass 2 Referee, 2 Dec Audit Repairs, and 2 Dec Editorial pass `ED9_a`) were respected and preserved.
- Special rule for `rem:P9.S4.R11.ledger`: `\label{rem:P9.S4.R11.ledger}` and its literature comparison paragraph are preserved verbatim.
