# Pass 2 Referee Report: P9_S6_c

Reviewed: 2026-12-01 (batch `P9_S4_b+1`).
Build after referee repairs: `P9_S6_c_g` — OK, 38 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt, 98 undefined references (all external labels in `label_index.tsv`). All 344 `\Lean`/`\LeanRef` occurrences (225 unique Lean names) verified in `decls.sqlite`. All 8 added labels checked unique against `label_index.tsv`.

## STATEMENT AUDIT

| Label | First Lean root | Pre-repair status | Post-repair status | Notes |
|---|---|---|---|---|
| `res:P9.S6.R09.L7` | `GlobalTheory.T.exists_unit_thetaKeyRule_open_model_chart` | DEVIATION | EXACT | (i) cited `res:P9.S6.R09.Rem`(ii) (`partI_closed`) instead of `(iii)` (`KeyFamUnit.famUnit`), and said "generic key datum" instead of "chart key datum" (`KeyAt M`). Repaired in place. (ii) (`extend_of_integral_at_dvr`) is EXACT. |
| `res:P9.S6.R09.L8` | `GlobalTheory.KeyUnitModels.exists_chart_unit` | DEVIATION | EXACT | Statement cited `res:P9.S6.R09.Rem`(ii)--(v) instead of `(iii)--(v)` (and proof cited `(iii)`/`(iv)` instead of `(iv)`/`(v)`). Repaired in place. |
| `res:P9.S6.R09.L9` | `GlobalTheory.T.thetaKeyScalar_isUnit_on_integralModels` (`KeyUnitOnModels`) | DEVIATION | EXACT | Cited `res:P9.S6.R09.Rem`(ii)--(v) instead of `(iii)--(v)`, and (i) parenthetically paraphrased `Generates \theta` as "every section $\theta_0$ non-zero on all closed fibres is a $V$-multiple of $\theta$" instead of "every global section $\sigma\in H^0(G, P)$ is a unique $V$-multiple of $\theta$" (`∀ σ : L.Sec, ∃! a : R, IsMul σ a θ`). Repaired in place. |
| `res:P9.S6.R09.L1` | `GlobalTheory.CompanionTheory.Ar.Sl.keyDeg_of_keyBad` | EXACT | EXACT | Statement unchanged in Pass 2; proof updated cleanly to cite `res:P9.S6.R09.L9`. |
| `res:P9.S6.R09.Rem` | `PositivityTheory.HtPt.Kftwo.key_integral`, `GlobalTheory.KeyUnitModels.keyUnitOnModels` | EXACT | EXACT | Shortened honestly to items (i)--(v). |
| `res:P9.S6.R11.L9` | `GlobalTheory.familyUnif_of_laws` (`N1c`) | EXACT | EXACT | Matches `N1c` and `FamilyUnif` structure (disjoint index strata `disj`, Appell--Humbert/theta frames). |
| `res:P9.S6.R11.L10` | `GlobalTheory.T.exists_unit_analytic_function` (`anUnit`) | DEVIATION | EXACT | Statement included an unassumed condition $\tau(\mathrm{rt})=\mathrm{rt}_0$ alongside $\tau'(\mathrm{rt})=\mathrm{rt}_0$; removed $\tau(\mathrm{rt})=$ to match `anUnit` identically. |
| `res:P9.S6.R11.L11` | `GlobalTheory.T.eigen_lattice_vector_bundle` (`isVBOn_eig_genFib`) | EXACT | EXACT | Matches `isVBOn_eig_genFib` and `CptOver` (`Z.genFib`, ranks $p,q$, simultaneous frame splitting). |
| `res:P9.S6.R11.L12` | `GlobalTheory.T.eigen_frames_analytic` | EXACT | EXACT | Matches `eigen_frames_analytic` (`IsGeom`, `IsUnitAn`, `IsLineGenOn`, `ValAt`) with honest Ledger assumption `res:P9.S6.R11.Rem`(ii). |
| `res:P9.S6.R11.L13` | `GlobalTheory.T.flat_zero_from_resolution_and_gaga` (`FlatLineGenerator`) | EXACT | EXACT | Matches `FlatLineGenerator` (`IsLineFn`, `FlatOnModel`, uniqueness up to $F^\times$). |
| `res:P9.S6.R11.L5b` | `GlobalTheory.T.flat_unit_of_split_root_lines` | EXACT | EXACT | Updated cleanly to assume `res:A.9.1`, `res:A.9.2`, and `res:P9.S6.R11.Rem` and cite `res:P9.S6.R11.L13`. |
| `res:P9.S6.R11.Rem` | `GlobalTheory.T.flat_zero_from_resolution_and_gaga` | EXACT | EXACT | Shortened honestly to the two deep internal cones (`familyUnif_of_laws`, `hodge_gram_bound_near_boundary`). |

No modified or added numbered result in `P9_S6_c.tex` was omitted from `P9_S6_c.closure.md`.

## PROOF AND POINTER FINDINGS

1. **Cross-reference shift in `R09.L7`--`R09.L9`**: The Pass 2 closer added item (ii) (`partI_closed`) in `res:P9.S6.R09.Rem`, shifting the existing sub-items by $+1$, without updating the sub-item references in `R09.L7` (statement and proof), `R09.L8` (statement and Cases 1--2 of the proof), and `R09.L9` (statement). All shifted references were repaired (`(ii)->(iii)`, `(iii)->(iv)`, `(iv)->(v)`).
2. **Proof soundness**:
   - In `R09.L1`, the local-homomorphism valuation deduction from $\kappa^2 \in T_0^\times$ to $\kappa \in R^\times$ is valid because $R$ is a DVR with fraction field $L'$ (so $\kappa\in R$ or $\kappa^{-1}\in R$) and $R\to T_0$ is an injective local homomorphism.
   - In `R11.L10`--`L13`, the 4-step proof of `eigen_frames_analytic` (`gaga_rat` [103 dom], `extendsUnitAt_resolution` [100 dom], `gaga_rat_C` [53 dom], `flat_unit_along_families` [50 dom]) faithfully sketches the resolution, boundary Hodge--Gram growth bound (`R11.Rem`(ii)), Riemann removable singularity extension, GAGA global section descent, and proper generic-fibre comparison.
3. **Cross-references and Lean names**: All `\cref`/`\ref`/`\eqref` targets resolve (98 expected external labels in `label_index.tsv`), and all 225 unique Lean names exist in `decls.sqlite`.
4. **Remaining Ledger remarks**: `res:P9.S6.R09.Rem` and `res:P9.S6.R11.Rem` remain honest (count = 2).
