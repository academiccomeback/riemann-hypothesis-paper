# Pass 2 Referee Report: P8_S5_a (unit P8.S5.R03)

## STATEMENT AUDIT

| Label | Lean root (first on `\Lean` line) | Unfolded predicates | Verdict | Notes |
|---|---|---|---|---|
| `res:P8.S5.R03.L11` | `Formalism.L2.SG.Pf.locUnram_holds`, `thRestricted_holds_of` | `LocUnram`, `ThRestricted`, `NormRepExists`, `NormRepElig` | DEVIATION (stronger form) | Part (i) (`LocUnram`) is EXACT. Part (ii) assumes only `NormRepElig` (existence of a normal representative at some point, matching `L13` and `L6` (C8)), whereas `thRestricted_holds_of` assumes `NormRepExists` (at the same point) and `EligRel` (discharged by `eligRel_holds`). Mathematically sound and proved directly from `NormRepElig` by the text's argument. |
| `res:P8.S5.R03.L12` | `Formalism.L2.SG.Pf.scalKind_of` | `ScalKind`, `zeta_core`, `PI.ScalarPairDr.W.core` | EXACT | Matches `ScalKind`; `Tu_ne_zero` is discharged unconditionally in `scalarZeta`. |
| `res:P8.S5.R03.L13` | `Formalism.L2.SG.Pf.thSome_holds` | `ThSome`, `NormRepElig`, `thSome_of` | EXACT | Matches `thSome_holds` (`hT : Tu ≡ Tu' [MOD g_S^2]`, `hNR : NormRepElig`). |
| `res:P8.S5.R03.L6` | `Formalism.L2.SG.Pf.Coef.rowsDatumP_of_deep` | `RowsDatumP` | EXACT | Statement unchanged from Pass 1; cut-datum paragraph now cites `L11`–`L13`. |

Label uniqueness: 15 local labels in `P8_S5_a.tex`, 0 duplicates internally or against `label_index.tsv`; 0 missing `\cref` targets.

## PROOF AND POINTER FINDINGS

1. **Clarity of `NormRepElig` vs `NormRepExists` in `res:P8.S5.R03.L11`(ii) (line 265, Minor).** Because `L11`(ii) states `NormRepElig` while `thRestricted_holds_of` takes `NormRepExists`, the proof at line 265 should explicitly note that $G(y_\gamma)=G(\gamma)\ne0$ (needed when invoking (i)'s goodness conditions at $y_\gamma$) and record the difference in hypothesis strength against `thRestricted_holds_of`.
2. **Undefined symbol $Y(F_0,F')$ and redundant $0\cdot z'$ in `res:P8.S5.R03.L12` (line 277, Minor).** The proof wrote `and y \in Y(F_0,F')` without defining $Y(F_0,F')$ in `P8_S5_a.tex`, and wrote `(0\cdot z' + \sum_{\mathsf j} v_{\mathsf j}\mathbf f'_{\mathsf j})` instead of `v_{r_S}z' + \sum_{a<r_S} v_a\mathbf f'_a`.
3. **Remaining pointers and Ledger:** All Pass 2 `\LeanRef` pointers in `L11`–`L13` (`good_cofinite`, `orb_int`, `local_unram`, `tupZ_restr`, `thRestricted_of`, `cell_of_at`, `kind_eq`, `exists_b`, `Dr_zero_of`, `core`, `ScalarDr_holds`, `zeta_core`, `integral_on_pairs_holds`, `locDiff_of`, `locGen_of`, `intLR_of`, `congruence_global_holds`, `intGR_of`, `normGR_of`, `detL`, `detG`, `thSome_of`) were checked via `sig`/`src` and accurately match the text without hiding real arguments. The four remaining Ledger items `(C4)`, `(C5)`, `(C6)`, `(C8)` in `res:P8.S5.R03.Ledger` are honest.

## REPAIRS APPLIED

- Edited `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_a.tex`:
  1. Line 265 (`L11`(ii)): noted $G(y_\gamma)=G(F')=G(\gamma)\ne0$ and recorded that `thRestricted_holds_of` uses the stronger local existence hypothesis at $y_0$ whereas the text's proof needs only existence at some $y_\gamma$.
  2. Line 277 (`L12`): replaced `Y(F_0,F')` with $U_1\cap U_2\cap X^+(F_0)^\perp$ and replaced `(0\cdot z'+\sum_{\mathsf j}v_{\mathsf j}\mathbf f'_{\mathsf j})` with `v_{r_S}z'+\sum_{a<r_S}v_a\mathbf f'_a \in (\alpha z+X(F_0))+(v_{r_S}z'+X(F'))`.
- Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S5_a.tex" --name P8_S5_a_g` succeeded: OK, 28 pages, 0 undefined control sequences, 0 multiply defined labels, 3 overfull boxes > 10pt (max 17pt), 41 undefined references (all external).
