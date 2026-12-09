# Pass 2 Referee Report: P8_S5_h

## STATEMENT AUDIT

| Label | Status | First Lean root | Notes |
|---|---|---|---|
| `res:P8.S5.R26.L3` | EXACT (clarified) | `Formalism.L2.SG.Pf.SzHypOf.sizesRowS_of` | Checked `sizesRowS_of`, `SizesRowS`, `sizesAt_of`, `size_numbers_of_hypotheses`, `SzRowsAt`, `StandingHypotheses`. Clarified that $k_0$ and $C_n$ may depend on the outer and middle constants of the family (matching `Fm.cOut ++ Fm.cMid CH`, independent of $s', s_l$). Proof typo fixed (see below). Unique label. |
| `res:P8.S5.R26.L4` | DEVIATION -> EXACT (repaired) | `Formalism.L2.SG.Pf.SzHypFam.sizes3b_of_ranks` | Fault (b): stated for a single family $\Fam$ "satisfying the property (F2) of `res:P8.S5.R26.C1`", whereas (F2) is closedness on $\mathcal C$ and `sizes3b_of_ranks` assumes `PX.RanksF Fm` (the inner rank-formula hypothesis for $\Fam$). Repaired in place (and updated `C1`(d) accordingly). Unique label. |
| `res:P8.S5.R26.C1` | EXACT (statement unchanged) | `GlobalTheory.CarrierGap.offDiag` | Proof (a), (b), (d), and last-tier threshold $\max\{C'_0, C_{l,0}, 40\}$ checked against `offDiag`, `offDiagonalK0_of_rows`, `selOK_of`, `hTF_of_ranks`, `hA_of_ranks`, `res:P14.S4.W20.L4`. |
| `rem:P8.S5.R26.ledger` | COMPLETE / HONEST | — | Converted to `[Resolution of the family estimates]`; 0 open Ledger items remain. |

No modified or added numbered result in `P8_S5_h.tex` was omitted from `P8_S5_h.closure.md`.

## PROOF AND POINTER FINDINGS AND REPAIRS

1. **Statement clarification (`res:P8.S5.R26.L3`, line 144):** Checked `SizesRowS` and `sizesRowS_of`: `k0` and `cn` are functions `List ℝ → ℕ` and `List ℝ → ℝ` of `Fm.cOut ++ Fm.cMid CH` (so they do not depend on the last-tier constants $s', s_l$). Clarified `(including functions of the constants of the family)` to `(where $k_0$ and $C_n$ may depend on the outer and middle constants of the family)`.
2. **Proof typo (`res:P8.S5.R26.L3` Step 3, line 154):** Checked `Formalism.MainNotions.S.StandingHypotheses` line 127 (`bOne D τ j ≤ b ^ (2 : ℝ)`) and `size_numbers_of_hypotheses` line 779 (`b_1 ≤ b^2`). Fixed `$k\le k^{C_l}\le b_1^2\le b^2$` to `$k\le k^{C_l}\le b_1\le b^2$`.
3. **Statement repair (`res:P8.S5.R26.L4`, line 160; and `res:P8.S5.R26.C1` proof (d), line 201):** `L4` referred to a single family $\Fam$ satisfying `(F2)` of `C1`, conflating closedness on $\mathcal C$ with the inner property `PX.RanksF Fm`. Repaired `L4` to assume the rank-formula property in `(F2)` explicitly (`there is $x_1$ such that for all $x\ge x_1$ and $i\in I(x)$, $\mathrm{Hyp}_0^\sigma(x,i)$ implies the exact rank formulas at $\mathsf P(x,i)$`), and updated `C1` (d) to state that closedness of the rank-formula property in `(F2)` on $\mathcal C$ yields closedness of the ratio bounds via `L4` (matching `hA_of_ranks`).
4. **Other checks:** Verified `fdl_of_ties`, `szRowsAt_of_ties`, `first_size_lower_bound`, `P_ne`, `q_ne`, `supI_pos`, `sSup_be_image_cutIntervalLong_pos`, `thrSet_pos_at`, `thrAt_of_pos`, `thrRow_holds`, `vandermondeWords`, `Sz4.vand_le`, `critical_level_ratio_le_exp`, `family_critical_level_ratio`, `level_ratio_bound`, `family_level_ratio_bound`, `vand_ratio_of`, and cross-references to `res:P14.S4.W20.L2`, `res:P14.S4.W20.L4`, `res:P14.S2.R23.L5`, and `res:A.6.1`. No real argument is hidden behind routine pointers.

## BUILD

`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S5_h.tex" --name P8_S5_h_g`
- Result: `OK  P8_S5_h_g  pages=13`
- `undefined control sequences: 0`, `multiply defined labels: 0` (101 expected external undefined references).
