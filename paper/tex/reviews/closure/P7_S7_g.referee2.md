# Pass 2 Referee Report: P7_S7_g (unit P7.S7.R13)

## STATEMENT AUDIT

| Label | First Lean root | Verdict | Notes |
|---|---|---|---|
| `res:P7.S7.R13.L25` | `Formalism.MainNotions.flipOneThree.Pf.model_identification_of_explicit_map` | EXACT | Checked `TwoLetterModelIdentification` and `TwoLetterLatticeGaussInverse` (`g'=g^{-1}` and contragredient `glAct`). |
| `res:P7.S7.R13.L26` | `Formalism.MainNotions.flipOneThree.Pf.single_weight_of_model_identification` | EXACT | Matches `U_h = ⌈(k+1)(log_p(8\hat a+k-1)+1)⌉` (`m+2 = k+1`, `lgA p a m`). |
| `res:P7.S7.R13.L27` | `Formalism.MainNotions.flipOneThree.Pf.functor_comparison_of_single_weight_facts` | EXACT | Checked `LatticeFunctorComparison`. |
| `res:P7.S7.R13.L9` | `Formalism.MainNotions.flipOneThree.Pf.lattice_maps_of_functor_comparison` | EXACT | Statement unchanged; proof added from `L27`. |
| `res:P7.S7.R13.L28` | `Formalism.MainNotions.flipOneThree.Pf.contraction_of_pairing_GL` | EXACT | Checked `ContractionStandardLattice`, `kappaOneExponent` (`(k-1)^2 lgA`). |
| `res:P7.S7.R13.L29` | `Formalism.MainNotions.flipOneThree.Pf.restCloudLat_of` | EXACT (repaired) | Checked `CloudOne`, `RestCloudLat`. Repaired undefined `e_1` in `(a)` and forward reference to `L12` in `(c)`. |
| `res:P7.S7.R13.L12` | `Formalism.MainNotions.flipOneThree.Pf.cloud_maps_of_contraction` | EXACT | Statement unchanged; proof added from `L29`, `R40.L3`, `R40.L7`. |
| `res:P7.S7.R13.L30` | `Formalism.MainNotions.G.extended_windows_theorem` | EXACT | Checked `tool_statements_hold`, `inequality_admissions_hold`, `extended_windows_theorem`, and `P7_S7_e.tex` (`R40.D1`, `D2`, `L33`). |
| `res:P7.S7.R13.L31` | `Formalism.MainNotions.G.first_theorem_admitted_closed` | EXACT | Checked `first_theorem_admitted_closed` (`AdmBE`) and `loc8All_of`. |
| `res:P7.S7.R13.L24` | `Formalism.MainNotions.G.first_theorem_admitted_closed` | EXACT | Statement unchanged; proof added specialising `L31` at `C_c=4`. |
| `res:P7.S7.R13.Ledger` | (remark narrowed to 3 internal sub-cone items) | EXACT | Accurately isolates the remaining unexpanded internal sub-cones of `(L1)`--`(L3)`. |

Label uniqueness: checked against `label_index.tsv` and within `P7_S7_g.tex` (0 duplicates; `L25`--`L31` are new). All `\cref` targets exist in `P7_S7_g.tex`, `label_index.tsv`, or `P7_S7_e.tex` Pass 2 (`res:P7.S7.R40.D1`, `res:P7.S7.R40.D2`, `res:P7.S7.R40.L33`).

## PROOF AND POINTER CHECK

All Pass 2 proofs and `\LeanRef{...}` pointers (`model_identification_of_explicit_map`, `tiePsi_of`, `explicit_map_injective`, `signed_minor_polynomials_characterize`, `explicit_map_onto_two_letter_space`, `tie3`, `finrank_wtPQ`, `tie4`, `tie5b`, `oneTop_abs`, `single_weight_of_model_identification`, `functor_comparison_of_single_weight`, `lattice_maps_of_functor_comparison`, `pb_smith_lam`, `smithP`, `qPh_of`, `qPh_proved`, `contraction_of_pairing_GL`, `cloudOne_of`, `iso_one`, `retract_one`, `cloudIso`, `cloudTen`, `restCloudLat_of`, `cc_edge`, `cc_CCL`, `cc_CCL'`, `restCloudMaps_of`, `cloud_maps_of_contraction`, `Top.a2`, `tool_statements_hold`, `inequality_admissions_hold`, `extended_windows_theorem`, `loc8All_of`, `positivity_condition_eventually`, `exponent_bound_eventually`, `key_positivity_condition`, `combined_weight_of_nested_sets`, `Joints.*`, `first_theorem_tools_admitted`, `first_theorem_admitted_closed`) were checked against `rhq.py src`/`sig`. No real argument is hidden behind a routine pointer; genuinely deep internal sub-cones are explicitly kept in `\texttt{...}` and listed in `res:P7.S7.R13.Ledger`.

### Findings and repairs applied in place

1. **Statement fault (e) in `res:P7.S7.R13.L29`~(a), (c)**: Part~(a) used `e_1` in `0 ≤ \kappa_b ≤ e_1` before `e_1` was defined (it was only defined later in `L12`), and Part~(c) began with a forward reference "In the situation of `\cref{res:P7.S7.R13.L12}`" (which also hid the definitions of `N`, `H`, `H'`, `e_1`, `\dim\mathrm{Cl}(\lambda_0)`). Fixed by defining `e_1` explicitly in `L29`~(a) and stating the hypotheses and definitions of `L29`~(c) directly in `L29`~(c).

## BUILD

`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S7_g.tex" --name P7_S7_g_g`: OK, 41 pages, 0 undefined control sequences, 0 multiply defined labels, 80 expected external undefined references (77 in `label_index.tsv` + 3 in `P7_S7_e.tex` Pass 2), 43 overfull boxes > 10pt (max 93pt).
