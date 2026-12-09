# Pass 2 Referee Report: P7_S7_b (unit P7.S7.R38)

## STATEMENT AUDIT

| Label | First Lean root | Verdict | Notes |
|---|---|---|---|
| `res:P7.S7.R38.L9` | `Formalism.GM.gamma_degree_bound` | EXACT | Statement unchanged from Pass 1; full proof of (a), (b), (c) added and verified against `GamDeg.lean`, `GamLead.lean`, `GamInt.lean`, `GamIntC.lean`. |
| `res:P7.S7.R38.L21` | `Formalism.InvariantFactorPaths.L4.highest_vector_projection_holds` | EXACT | Checked `HighestVectorProjectionPos`, `XH`, `ResSatLZero`, `ResSatLThm`, `ResSatL`. |
| `res:P7.S7.R38.L22` | `Formalism.InvariantFactorPaths.L4.graded_bound_saturation_holds` | EXACT | Checked `GradedBoundOfSaturation` (`(K+5)e_1 + 2c_0 ≤ κ'`) and `graded_bound_pos_of_proj` (`(K+3)e_1 + 2c_0 ≤ κ'` for `K ≥ 1`). |
| `res:P7.S7.R38.L10` | `Formalism.InvariantFactorPaths.MC.gram_hypothesis_of_log_bound` | EXACT | Statement unchanged; proof added from `L21` and `L22`. |
| `res:P7.S7.R38.L20` | `Formalism.InvariantFactorPaths.PW.typeInt_of` | EXACT (repaired) | Checked `TypeInt`, `LatData`, `HasLatBasis`. Minor repair in statement: clarified that `b_1,...,b_d ∈ M ∩ U` is a `\Q_p`-basis of `U` (so `b_i^* ∈ U^*` is well defined and `M ∩ U` is free of rank `\dim U`). |
| `res:P7.S7.R38.L19` | `Formalism.InvariantFactorPaths.PW.Top.dischargeP` | EXACT | Statement unchanged; proof of (iii) and restricted-index case added via `L20`. |
| `res:P7.S7.R38.L13` | `Formalism.InvariantFactorPaths.MC.partner_condition_holds`, `tieOpsX_main` | EXACT | Statement unchanged; proof of (b) added via `projC`, `gamma_zero_integral`, `fock_Ffull`, `GlX.eqExt`, `tie_core`. |
| `res:P7.S7.R38.Ledger` | (ordinary remark "Completeness of the proof") | EXACT | All 4 Pass 1 Ledger entries closed in full on the page. |

Label uniqueness: checked against `label_index.tsv` and within `P7_S7_b.tex` (0 duplicates; `L20`--`L22` are new). All `\cref` targets exist in `P7_S7_b.tex` or `label_index.tsv`.

## PROOF AND POINTER CHECK

All Pass 2 proofs and `\LeanRef{...}` pointers (`coef_PD`, `main_expand`, `fock_expand`, `FT_pow_coeff_norm`, `termF_IVPE`, `gamma_integral_holds`, `IVP.toChoose`, `highest_vector_projection_holds`, `space_vanishing_holds`, `restricted_saturation_zero`, `raising_divided_integral`, `derivative_divided_integral`, `x_vanish`, `wtX_range`, `hw_deg_zero`, `span_le_restrictedLattice`, `restrictedLattice_exists_lift`, `restricted_saturation_holds`, `filtration_eq_holds`, `satAtL`, `restriction_min_max_holds`, `projAtOf_of`, `partner_determinant_holds`, `hom_relation_holds`, `hom_divided_holds`, `divided_integral_holds`, `GAe_pol_bound`, `intP_of`, `projC`, `gamma_zero_integral`, `fock_Ffull`, `GlX.eqExt`, `bigOp_Y`, `int_main`, `bigOp_int`, `GlX.form_zero`, `fock_ext_reduce`, `tie_core`, `tieOpsX_main`) were checked against `rhq.py src`/`sig`. No real argument is hidden behind a routine pointer.

### Findings and repairs applied in place

1. **Minor statement clarification (`res:P7.S7.R38.L20`)**: Changed "$M\cap U$ admits a $\Z_p$-basis $b_1,\dots,b_d\in M\cap U$ whose dual coordinates satisfy..." to "$U$ admits a $\Q_p$-basis $b_1,\dots,b_d\in M\cap U$ whose dual coordinates satisfy... (equivalently, $M\cap U$ is free of rank $\dim U$)", matching `HasLatBasis` so $b_i^*\in U^*$ is unambiguously defined.
2. **Minor proof wording (`res:P7.S7.R38.L21`~(a))**: Changed "every $\mathrm{Pol}(\mathcal L)$ is a single irreducible $\mathfrak{gl}_{\mathsf r}$-module for $j\le 1$" to "$\mathrm{Pol}(\mathcal L)$ is a single isotypic component for $j\le 1$ (since $j\le 1$ involves at most one letter, whose symmetric power or dual symmetric power is irreducible)".
3. **LaTeX bug (`res:P7.S7.R38.L21`~(b))**: Removed stray Markdown backticks `` ` `` around `\LeanRef{Formalism.\allowbreak{}InvariantFactorPaths.\allowbreak{}L4.\allowbreak{}space\_\allowbreak{}vanishing\_\allowbreak{}holds}`.
4. **Minor proof clarity (`res:P7.S7.R38.L22`)**: Distinguished $D:=(\mathsf K+1)e_1$ (for $\mathsf K\ge1$) from $D\le(\mathsf K+3)e_1$ (for $\mathsf K=0$) explicitly.

## BUILD

`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S7_b.tex" --name P7_S7_b_g`: OK, 36 pages, 0 undefined control sequences, 0 multiply defined labels, 13 expected external undefined references, 28 overfull boxes > 10pt (max 117pt).
