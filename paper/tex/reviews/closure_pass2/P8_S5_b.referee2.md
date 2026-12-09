# Pass 2 Referee Report: P8_S5_b (unit P8.S5.R24)

## STATEMENT AUDIT

| Label | Lean root (first on `\Lean` line) | Unfolded predicates | Verdict | Notes |
|---|---|---|---|---|
| `res:P8.S5.R24.L1` | `Formalism.L2.SG.Closed.CovolRef_outright` | `CovolRef` | EXACT | Statement unchanged; Step 3 rewritten in full. |
| `res:P8.S5.R24.L5` | `Formalism.L2.SG.Pf.NcS.SplitPf.splitOm_of_intWitt` | `SplitOm` | EXACT | Statement unchanged; Pass 1 audit fix applied to Steps 1–2 and setting paragraph ((M2), `(A_\infty)` lower-integral convention matches `SplitOm` / `IsCompatT`). |
| `res:P8.S5.R24` | `Formalism.L2.SG.Pf.NcAllC.ncTieC_of_closed` | `NcTieC`, `NcValueC` | EXACT | Statement unchanged; part (i) Step 4(I) and Step 5 written in full. |

Label uniqueness: 24 local labels in `P8_S5_b.tex`, 0 duplicates internally or against `label_index.tsv`; 0 missing `\cref` targets.

## PROOF AND POINTER FINDINGS

1. **Clarity of $\kappa_N$ cancellation in `res:P8.S5.R24` (i) Step 5 (line 387, Minor).** In `NormalizingConstantEq.lean` (`nc_iff`), the equivalence has `c * B.al * kap = ... * B.Coo * ...`, whereas the displayed equivalence on line 389 omits $\kappa_N$ from the left side because `B.Coo = kapN D * DisintegrationConstant X u u' 1` (`NcTieCOf.lean` `coo_bCF`, `ncTieC_of`). Line 387 mentioned "the definition of the constant factor in $b$ containing $\kappa_N$", which was slightly implicit; making explicit that the constant factor in $b$ is $\kappa_N C_{\mathrm{dis}}(u,u')$ so $\kappa_N$ cancels from both sides removes any ambiguity.
2. **Proofs and pointers:** All Pass 2 additions and pointers were checked via `sig`/`src`:
   - `L1` Step 3 (`FR.normSq_det_M`, `FR.frameRow_holds`, `FR.det_Lmap`, `refN_map_kapL`, `refNBox_of`): all exponents ($2^{\rho^2+\rho k}$, $T_u^{-\rho}$, $(T_w/T_u)^\rho$) and formulas match the Lean declarations.
   - `R24` (i) Step 4(I) (`ratio_eq`, `card_isN`, `idx_arith`, `aP_typed`, `indexTypC_holds`): group order, stabiliser index arithmetic $k^2+r_S(r_S-1)+2r_S(k+1)+r_S^2-r^2 = -(r_S+1)(2k+2r_S+1)$, and $\alpha_v(k,r,T_u)$ match Lean.
   - `R24` (i) Step 5 (`nc_iff`, `normalizing_arithmetic_holds`, `ncValueC_of_global`): all discriminant and $g_S$ exponent identities ($E_1 = -2r_S(r_S+1)(k-1)+\tfrac12-k$) and Euler-factor cancellations verify cleanly against `NcGlob.lean` and `NcArithG.lean`.
   - Remaining Ledger items `(1)`, `(2)`, `(3)`, `(5)`, `(6)`, `(7)` in `rem:P8.S5.R24.ledger` are honest.

## REPAIRS APPLIED

- Edited `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_b.tex`:
  1. Line 387 (`res:P8.S5.R24` (i) Step 5): clarified `the constant factor in b being \kappa_N C_{\mathrm{dis}}(u,u'), so \kappa_N cancels from both sides`.
- Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S5_b.tex" --name P8_S5_b_g` succeeded: OK, 24 pages, 0 undefined control sequences, 0 multiply defined labels, 10 overfull boxes > 10pt (max 47pt), 35 undefined references (all external).
