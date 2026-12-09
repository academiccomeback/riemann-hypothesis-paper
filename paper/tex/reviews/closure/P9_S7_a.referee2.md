# Pass 2 Referee Report: `P9_S7_a`

File: `E:/Riemann Hypothesis/paper/tex/sections/P9_S7_a.tex`
Build: `P9_S7_a_g` — OK, 32 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 8pt); 128 expected undefined references to other sections (plus `eq:P9.S6.R12.PBprop` in `P9_S6_d.tex`).
Ledger remarks before Pass 2: 1 (`res:P9.S7.R06.rem`); after Pass 2 & Referee: 0.

## STATEMENT AUDIT

Every Pass 2 changed or added result in `P9_S7_a.closure.md` (and all labels in `P9_S7_a.tex`) was audited against Lean (`sig` / `src`) and `label_index.tsv` (no omitted Pass 2 numbered results; all new labels unique).

| Label | First Lean root | Pre-repair status | Post-repair status | Faults found & repaired |
|---|---|---|---|---|
| `res:P9.S7.R06.L9` | `HeightCancellation.c4` (wrapper `HeightCancellation.stSing`) | DEVIATION | EXACT | (c) Placed `HeightCancellation.c4` (the matrix identity actually stated in `L9`, alongside `C4.pot_eq`, `C4.jacobi`, `C4.log_mu`) ahead of the `StSing` wrapper `HeightCancellation.stSing`. (e) Clarified that `\mathrm{stepCols}(i)` is an index set so `\mathrm{minor}(\Gamma,\mathrm{stepCols}(i))` is $\mathrm{lead}_{i+1}(\Gamma_W)$ or $\mathrm{lead}_{i+1-p}(\Gamma_\Omega)$. |
| `res:P9.S7.R06.L10` | `GlobalTheory.T.flag_adjacent_swap_square_system`, `PositivityTheory.Xgp.t_c_w_sec` | DEVIATION | EXACT | (b) Decoupled part (ii) from $BM, FA$ and the analytic inputs of `res:P9.S7.R06.L5` so the proof of `res:P9.S7.R06.L5` can validly apply (ii) to the cover flag model $M'$ (matching `PositivityTheory.Xgp.t_c_w_sec`). (e) Defined $\xi_2 := \sum_p \xi_{\tau,a}(p)\,\mathrm{dy}(p)$ and the inclusions $\kappa_0,\kappa_1\colon K\hookrightarrow\{*\}\sqcup K$ in the statement, and clarified $W_{\mathrm{co}}(\tau,a)$ has arithmetic dimension $d+3$ and complex dimension $d+2$. |
| `res:P9.S7.R06.rem` | (remark, no statement) | EXACT | EXACT | Ordinary remark "Inputs of \cref{res:P9.S7.R06}" pointing to `L6`--`L10`; label preserved. |

## PROOF AND POINTER CHECK

- All 131 unique `\Lean` / `\LeanRef` names in `P9_S7_a.tex` exist in `decls.sqlite` and were verified against their signatures/sources (including `HeightCancellation.C4.pot_eq`).
- `res:P9.S7.R06.L4` proof (Step 3): replaced undefined `d+1 = d_{\mathrm{Fl}}` with `d_{\mathrm{Fl}}` for the complex dimension of $FA$.
- Verified $2(\deg g - \deg h) = -(\kappa_{0,*}\xi_2 + \kappa_{1,*}\xi_2)$ against `PositivityTheory.Xgp.t_c_swap` ($\xi_2(k_0) = -2$) and `PositivityTheory.Xgp.t_c_sqsys` (`XCSqsys.lean:97-102`).
- Proofs of `L9`, `L10`, `L4` (Steps 1--4), and `L5`: mathematically sound, faithful to Lean, no real argument hidden behind a routine pointer, all `\cref` targets valid, 0 remaining `[Ledger]` remarks.
