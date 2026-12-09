# Pass 2 Referee Report: `P7_S7_f`

## STATEMENT AUDIT

Every result listed under `## CHANGED OR ADDED RESULTS` in `E:/Riemann Hypothesis/paper/tex/reviews/closure/P7_S7_f.closure.md` was checked against the Lean source (`Formalism/SharpRestriction/GrowthBounds/ValuationLowestDegreeRename.lean`, `ScaleEdges/*.lean`, `DualFockLinear/*.lean`, `TwistedSubstitution/*.lean`, `PlaneCoefficients.lean`, `DiagonalSupport.lean`, `SourceCleaning.lean`, `Lemma5aAt.lean`, `MonomialOrderSegments.lean`, `PlaneCountTheoremWithConstants.lean`). No other numbered result in `P7_S7_f.tex` was modified in Pass 2. Label uniqueness verified (`39` labels, `0` duplicates, `0` conflicts with `label_index.tsv`, `missing_crefs = []`).

| Label | Lean root (first) | Initial verdict | Faults found | Post-repair verdict |
|---|---|---|---|---|
| `res:P7.S7.R33.L23` | `Formalism.MainNotions.SelectionLemmas.AdmB`, `Pf.restDeg`, etc. | EXACT | None | EXACT |
| `res:P7.S7.R33.L24` | `Formalism.MainNotions.G.plane_count_theorem_with_constants`, `SelectionLemmas.Conclusion2` | EXACT | None | EXACT |
| `res:P7.S7.R33.L14` | `Formalism.MainNotions.Pf14.symbol_space_at` | EXACT | Minor proof inaccuracy: wrote "at most twice" for `letters_card_le` (Lean proves $\le \abs{\mathsf T}$, at most once) | EXACT (repaired in place) |
| `res:P7.S7.R33.L25` | `Formalism.MainNotions.Pf14.spdeg`, `eSP_off`, `symbolGeneratorData.*`, `Pf14.SyS_compZ` | DEVIATION | In `(ii)`, witness $F$ wrote $\mathrm{Pol}_{\mathsf d'}\cap O[\mathbf X]$ instead of $\mathrm{Pol}_{\mathsf d'+\mathsf d_0}\cap O[\mathbf X]$ for $H_0\in\mathrm{Pol}_{\mathsf d_0}\cap O[\mathbf X]$ | EXACT (repaired in place) |
| `res:P7.S7.R33.L15` | `Formalism.MainNotions.Pf14.sources_realisable_holds` | EXACT | Proof gap in multiplication closure of `SyS` generators when $H_1,H_2\in\mathcal K[\mathbf X]$ have $w$-denominators, and expansion of $Z$ into normal-degree-homogeneous generators | EXACT (repaired in place) |
| `res:P7.S7.R33.L26` | `Formalism.MainNotions.TestSideWords.tensor_operators_holds`, `TenOp` | EXACT | None | EXACT |
| `res:P7.S7.R33.L27` | `Formalism.MainNotions.TestSideCounting.restTSOp_of_ten`, `opFAt_of_ten`, `tsOpAt_of` | EXACT | None | EXACT |
| `res:P7.S7.R33.L28` | `Formalism.MainNotions.TestSideCounting.ontoAll`, `sizeStep`, `log_size_bound_le` | EXACT | None | EXACT |
| `res:P7.S7.R33.L29` | `Formalism.MainNotions.TestSideCounting.restCloudB_of_two`, `cloudBAt_of_rho` | EXACT | Step 1 deferred $\rho_{\rm top}(\beta)(\mathrm{HL}_{\lambda_{\rm top}}(\operatorname{tgt}e))\subseteq \dots$ directly to `\LeanRef{...HL\_refl}` without the 2-sentence duality derivation | EXACT (repaired in place) |
| `res:P7.S7.R33.L20` | `Formalism.MainNotions.TestSideCounting.restCloudB_of_op` | EXACT | None | EXACT |
| `res:P7.S7.R33.L30` | `Formalism.MainNotions.PairMembershipBlocks.restMEM_of_last`, `Proposition5Numerics.proposition5_holds`, `TestSideCounting.cleaning_of_admitted`, `plane_gram_of_admitted` | WRONG | (1) `L30(i)` weakened `plane_gram_of_admitted` ($\forall C_H\ge 26$) to $\exists C_{H,0}>0\,\forall C_H\ge C_{H,0}$, creating an unbridgeable gap in `L31` where `L30(ii)` fixes $C_H=26$; (2) omitted explicit $O$-integrality ($\sigma\in\mathrm{Pol}_{\mathsf d}\cap O[\mathbf X]$) used in `L32` | EXACT (repaired in place) |
| `res:P7.S7.R33.L31` | `Formalism.MainNotions.TestSideCounting.restXi_of_NS`, `TestSideWords.restNS_of` | WRONG | Step 1 contained the circular/gap claim "choose $C_H\ge\max(26,C_{H,0})$; note that if `L30(i)` holds with $C_H=26$..."; fixed once `L30(i)` states $\forall C_H\ge 26$; also clarified $\sigma_j\in\mathrm{Pol}_{\mathsf d}\cap O[\mathbf X]$ | EXACT (repaired in place) |
| `res:P7.S7.R33.L32` | `Formalism.MainNotions.TestSideCounting.restFlat_of`, `realStep`, `realAt_gen`, `one_sided_lemma4_realisable` | EXACT | None | EXACT |
| `res:P7.S7.R33.L21` | `Formalism.MainNotions.TestSideCounting.restFlat_of_Xi` | EXACT | None | EXACT |
| `rem:P7.S7.R33.formal` | — | EXACT | None | EXACT |
| `rem:P7.S7.R33.ledger` | — | EXACT | Verified all entry points and dominator sizes (`906`, `306`, `386`, `431`, `544`, `177`, `630`) against `rhq.py sig` | EXACT |

## PROOF AND POINTER CHECK

1. **Gap between `L30(i)` and `L31` (`C_{H,0}` vs `26`)**: In `L30(i)`, the closer replaced Lean's explicit threshold $C_H\ge 26$ (`TestSideCounting.plane_gram_of_admitted`, `Closed.lean:34-35`) with an existential $\exists C_{H,0}>0$. Since `L30(ii)` (`proposition5_holds`) outputs a signed-chain datum at $C_H=26$, `L31` Step 1 could not close without assuming `L30(i)` at $C_H=26$. Restoring $\forall C_H\ge 26$ in `L30(i)` and invoking it directly at $C_H=26$ in `L31` resolves the gap faithfully to Lean.
2. **Multidegree and multiplication closure in `L25`/`L15`**: Fixed the multidegree $\mathsf d'+\mathsf d_0$ in `L25(ii)` and added the explicit $w$-denominator clearing in `L15` when multiplying two generators $H_1,H_2\in\mathfrak{Sy}\subseteq\mathcal K[\mathbf X]$.
3. **Pass 2 `\LeanRef` pointers**: Checked all 15 new Pass 2 `\LeanRef` pointers (`sel_compl`, `letters_card_le`, `fixed_symbol_normal_degree_zero`, `Lin`, `Lin_OpCl`, `test_side_explicit_identification`, `HL_refl`, `rho_peel`, `nd_OpCl`, `lemma4_element_normal_degree`, `multDiv_kapFl`, `int_pair`, `FD_HL`, `FD_edge`, `pair_formula`) against `rhq.py sig`/`src`. All exist, match the text, and do not hide real arguments (`rho_peel` has `dom=25`, verified body in `VFlatSupported.lean:160-233`, and `L29` Step 3 writes out the adapted-basis and dual-basis contraction argument; `HL_refl` now has the 2-sentence duality derivation preceding it; `letters_card_le` wording corrected from "at most twice" to "at most once").

## BUILD

`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S7_f.tex" --name P7_S7_f_g`:
- **OK**, `45` pages, `0` undefined control sequences, `0` multiply defined labels, `103` undefined references (all to labels of other sections in `label_index.tsv`; `missing_crefs = []`), `0` overfull boxes `> 10pt` (max `6pt`).
