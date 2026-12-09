# Pass 2 Referee Report: `P9_S6_d`

File: `E:/Riemann Hypothesis/paper/tex/sections/P9_S6_d.tex`
Build: `P9_S6_d_g` — OK, 36 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 0pt); 100 expected undefined references to other sections.
Ledger remarks before Pass 2: 1 (`res:P9.S6.R12a.Rem`); after Pass 2 & Referee: 0.

## STATEMENT AUDIT

Every Pass 2 changed or added result in `P9_S6_d.closure.md` (and all labels in `P9_S6_d.tex`) was audited against Lean (`sig` / `src`) and `label_index.tsv` (no omitted Pass 2 numbered results; all new labels unique).

| Label | First Lean root | Pre-repair status | Post-repair status | Faults found & repaired |
|---|---|---|---|---|
| `res:P9.S6.R12a.L5` | `GlobalTheory.T.full_intersection_generic_bound` | DEVIATION | EXACT | (b) `IsCptGen ξ₀` (bijective stalk map $\cO_{Y,\eta_{\xi_0}}\xrightarrow{\sim}\Omega_0$ and injective specialisation maps) was implicit in "generic point"; added explicitly. (c) `Or.𝔐.OmVB` clarified as the Hodge--Tate co-lattice bundle condition over $S_0$ (\cref{res:P9.S6.R01.D3}(b)). |
| `res:P9.S6.R12a.L6` | `GlobalTheory.T.cusp_weight_regularisations_tied` | DEVIATION | EXACT | (e) $\mathrm{nz}_\sigma(I)$ was undefined in Part 9; defined explicitly in the statement from `RiemLat.nz` / `RiemLat.nzOf` (`IsNzFamily`), noting $\sup_I = 0$ when empty. |
| `res:P9.S6.R12a.L7` | `GlobalTheory.T.intersection_degree_lower`, `GlobalTheory.T.cusp_height_upper` (inside `exists_geometric_height_constants`) | EXACT | EXACT | Matches `PosU` and `HtU` in `NineGeoU` ($C_h \ge 0$ valid since $\abs{\Psi}j'\Lambda_B > 0$ for $B \ge 4\abs{\Psi}N^2$). |
| `res:P9.S6.R12a.L8` | `GlobalTheory.CompanionTheory.Ar.Cusp.group_mean_logPlus_le`, `GlobalTheory.T.cusp_weight_integrable_on_fundamental_set` | DEVIATION | EXACT | (b) Required $(a_i)$ to be a $\Q$-basis $(a_i)_{i=1}^{[E:\Q]}$ of $E$ in $\cO_E$ (matching `Fin (Module.finrank ℚ E)`), not an arbitrary $\Q$-linearly independent family. (d) Renamed Haar measure $\mu$ on $G_\infty$ to $\mu_{\mathrm{Haar}}$ to avoid clashing with the Hodge line bundle $\mu$. (e) Defined $\lambda_1(R)$, $h$, and $\pi\colon G_\infty\to\mathcal B_{j,j'}$. |
| `res:P9.S6.R12a.L9` | `GlobalTheory.T.height_comparison_between_models`, `GlobalTheory.CompanionTheory.Ar.Giv.mixed_limit`, `GroundTheory.Heights₂.Heights.NineStatements.NbarLeviChart.of_reg`, `ModelDimension.abelian_cm_stokes_identity` | DEVIATION | EXACT | (b) `height_comparison_between_models` requires `PtsIntegrableStatement` (\cref{res:P9.S1.R06}), which is not among the hypotheses of `res:P9.S6.R12a.L1`; added `integrability of chart sheet densities (\cref{res:P9.S1.R06})` to `L9`'s statement. |
| `res:P9.S6.R12a.L10` | `LevelTowerAlt.good_origin_tower_height` (with `GlobalTheory.T.good_origin_intersection_relay`) | EXACT | EXACT | Matches `good_origin_tower_height`; in (b), smooth $M_t, N_1(m,i)$ equate `ptsIntegral` with weight $1$ to $\deg_{V(\fp_3)}$ via \cref{res:P9.S1.R12}. |
| `res:P9.S6.R12a.Rem` | (remark, no statement) | EXACT | EXACT | Ordinary remark "Inputs of \cref{res:P9.S6.R12a}" pointing to `L5`--`L10`; label preserved. |

## PROOF AND POINTER CHECK

- All 207 unique `\Lean` / `\LeanRef` names in `P9_S6_d.tex` exist in `decls.sqlite` and were verified against their signatures/sources.
- `res:P9.S6.R12a.L8` proof: repaired exponent typo `(3t/\lambda_1)^a` -> `(3t/\lambda_1)^{a_{\mathrm{cnt}}}` (which also clashed with $a \in \mathrm{FD}$), and updated $\mu$ -> $\mu_{\mathrm{Haar}}$ consistently.
- Proofs of `res:P9.S6.R12a.L5`--`L10`, updated proofs of `L1`--`L3`, `R12a`(i), `R13` Step 3, and `R13.Rem`: mathematically sound, faithful to the Lean proof structure (`PROOF-READ` / `STATEMENT-READ` checked), no real argument hidden behind a routine pointer, all `\cref` targets valid, 0 remaining `[Ledger]` remarks.
