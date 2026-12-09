# Pass 2 Referee Report: `P9_S7_c`

File: `E:/Riemann Hypothesis/paper/tex/sections/P9_S7_c.tex`
Build: `P9_S7_c_g` — OK, 40 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 7pt); 28 expected undefined references to external sections (`res:P9.S1.R01`, `res:P9.S1.R03`, `res:P9.S1.R16`, `res:P9.S6.R01.D1`, `res:P9.S6.R01.D3`, `res:A.9.7`, `res:A.9.8`, `res:A.9.11`).
Ledger remarks before Pass 2: 4; after Pass 2 & Referee: 0.

## STATEMENT AUDIT

Every Pass 2 changed or added result in `P9_S7_c.closure.md` (and all labels in `P9_S7_c.tex`) was audited against Lean (`sig` / `src`) and `label_index.tsv` (no omitted Pass 2 numbered results; all new labels unique).

| Label | First Lean root | Pre-repair status | Post-repair status | Faults found & repaired |
|---|---|---|---|---|
| `res:P9.S7.R13.L13` | `GlobalTheory.T.pair_number_pullback`, `PositivityTheory.Xgn.t_s_pullback` | EXACT | EXACT | Matches `PairNumberPullback.Statement` (`IsBirationalJoin` $\leftrightarrow$ $\operatorname{fnField}_O(y,y')=\operatorname{fnField}_O(y)$). |
| `res:P9.S7.R13.L14` | `GlobalTheory.T.exists_heckeCorrespondence_on_integral_shimuraModel`, `GlobalTheory.CompanionTheory.CommAlg.FlagIndependence.main` | EXACT | EXACT | Statement exact; clarified variable naming $R'\in\Z[U_0,\dots,U_{\mathsf N-1},T_0,\dots,T_{\mathsf n-1}]$ in the proof so $U_{\mathsf k} R'$ is unambiguous. |
| `res:P9.S7.R13.L15` | `GlobalTheory.T.stable_hopf_order_subgroup_translation` (+ 6 `stable_hopf_order_*` lemmas) | EXACT | EXACT | Matches all 7 Lean statements (`StableHopfOrder*Statement.lean`). |
| `res:P9.S7.R13.L16` | `GlobalTheory.T.torsion_points_hopf_order`, `GlobalTheory.CompanionTheory.Ar.GR.gp_polAV`, `GlobalTheory.T.polarised_augmentation_theorem` | DEVIATION | EXACT | (e) Removed Lean identifier `\operatorname{GenAF}_p(\mathcal A_P,\{0\})` from (ii), keeping pure mathematical phrasing ("generated as an $R_C$-algebra by $\operatorname{af}_p(\mathcal A_P)$"). |
| `res:P9.S7.R13.L17` | `PositivityTheory.Xgn.test_order_sections`, `GlobalTheory.T.arith_variety_model_hodge_relay`, `GlobalTheory.T.arith_variety_prime_global_relay`, `GlobalTheory.T.arith_variety_prime_hodge_total` | DEVIATION | EXACT | (e) Removed dot syntax `(\mathcal D_{\mathrm{chart},c}\otimes_{R_c}R_C).M` in (i); replaced "chart abelian scheme over $R_C$" with "chart $p$-torsion group scheme over $R_C$" in (i); unfolded `IsAbFactor` in (ii) ("arises as a direct factor of the $p$-torsion evaluation Hopf order of a projective abelian scheme over $R_C$ with an ample line bundle"). |
| `res:P9.S7.R13.L18` | `GlobalTheory.T.arith_variety_model_prime_total`, `GlobalTheory.T.chartD_th_sqIdeal_mem_and_smul_mem_and_eig_mem_sqIdeal`, `GlobalTheory.T.arith_variety_prime_hodge_estimate`, `PositivityTheory.Xgn.test_group_point_exists`, `PositivityTheory.Xgn.TestGroupPoint.point_data`, `GlobalTheory.CompanionTheory.Ar.Num.pt_af_type_main` | DEVIATION | EXACT | (e) Replaced the vague phrase "the Nakayama/valuation compatibility hypotheses linking $\Gamma_{R_C}(\tau), \Delta_{R_C}(\tau), H_{\mathrm{m}}$, and $E_{\mathrm{g}}$" in (iii) with the explicit $\Delta_{R_C}(\tau)$ and $\Gamma_{R_C}(\tau)$ characterisations from `arith_variety_prime_hodge_estimate`. |
| `res:P9.S7.R13.L19` | `GlobalTheory.CompanionTheory.Ar.Num.PtDx.main`, `stepGraph_snd_eq_kk`, `PtInj.kernel_stepGraph` | WRONG | EXACT | (e) Removed dot syntax `\mathcal D.M`; (b) added $v(p)<1$; (d)/(typo) fixed `\Omega\times\{0\}` to `C\times\{0\}` in (iii). |
| `res:P9.S7.R13.L20` | `GlobalTheory.T.arith_variety_model_prime_bound`, `exists_sandwich_of_hodge_tate_free`, `cp_ratio_unramified_odd_prime` | EXACT | EXACT | Matches `arith_variety_model_prime_bound` (`HT.IsCp` holds for $w^{p-1}=z_{\mathrm{u}}p$ and $p\neq 2$). |
| `res:P9.S7.R13.L21` | `GlobalTheory.T.arith_variety_hodge_prime_degree`, `_height`, `arith_variety_model_prime_degree`, `arith_variety_hodge_prime_count`, `_total`, `arith_variety_model_prime_height` | DEVIATION | EXACT | (e) Removed forward reference in the statement to "Step 1 of `\cref{res:P9.S7.R13.L9}`", stating the orbit datum directly over $(O,\mathfrak M,p,\varphi)$ as in `res:P9.S7.R13.L8`. |
| `rem:P9.S7.R13.L2.ledger`, `L7.ledger`, `L8.ledger`, `L9.ledger` | (remarks, no statements) | EXACT | EXACT | Converted to `Inputs of ...` remarks keeping existing labels. |

## PROOF AND POINTER CHECK

- All 206 unique `\Lean` / `\LeanRef` names in `P9_S7_c.tex` exist in `decls.sqlite` and were verified against their signatures/sources.
- `res:P9.S7.R13.L8` proof: clarified that because $\mathcal{AA}$ is a tight direct factor of a projective abelian scheme's $p$-torsion Hopf order by `L17`(ii) and $\mathcal{AW}$ is its retract, composing retractions applies `L7`(ii).
- `res:P9.S7.R13.L21` proof: clarified that $w^{p-1}=z_{\mathrm{u}}p$ with $p\ge 3$ gives $w\mid p$ (rather than "$w\mid p^2$"), hence $w\cdot p^{\mathsf R_p-2}\mid p^{\mathsf R_p-1}\mid p^{\mathsf R_p}$.
- Proofs of `L13`--`L21` and updated proofs of `L2`, `L7`, `L8`, `L9`: mathematically sound, faithful to Lean, no real argument hidden behind a routine pointer, all `\cref` targets valid, 0 remaining `[Ledger]` remarks.
