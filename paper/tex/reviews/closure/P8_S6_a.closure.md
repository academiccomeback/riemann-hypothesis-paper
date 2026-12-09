# Closure Report for P8_S6_a (fourth pass, 9 Dec 2026)

Fourth-pass closing editor, 2026-12-09.

Build: `P8_S6_a_close4` OK.
- Pages: 77, up from 58 before this pass (+19).
- 0 undefined control sequences and 0 multiply defined labels.
- 0 non-ASCII bytes; CRLF line endings kept.
- No new overfull boxes > 10pt. The one remaining box is the pre-existing 53pt display in `L15`.

Ledger remarks: 1 before this pass, 0 after. `rem:P8.S6.R05.ledger` was removed.

## ITEMS

| Ledger label | entry point | kind | action |
|---|---|---|---|
| `rem:P8.S6.R05.ledger` | EP-A: good local Bessel data. Lean: `GlobalTheory.TypeAsm.LocDatC`, proved by `GlobalTheory.TypeAsm.locDatC_of_besselOfW` via `Formalism.L2.SG.Pf.LocF.locFactor_holds`. | (4) real argument | WRITTEN, see below. |
| `rem:P8.S6.R05.ledger` | EP-B: two-sided majorant-length tail bound \eqref{eq:P8S6-tail}. Lean: `GlobalTheory.TypeAsm.TailP` / `GlobalTheory.T.localDataTailBound_closedForm_largeGaps`, through `tailP_of_gap` and `two_sided_moments_gap`, then the Pieri moment induction. | (4) real argument | WRITTEN, see below. |

EP-A was written as follows:
- a new paragraph *Local Bessel data*, which defines (G1)--(G8);
- a new paragraph *Coordinate choices*;
- `res:P8.S6.R05.L33`, with four steps:
  1. existence of the choice;
  2. local factorisation, from `res:P6.S6.R43e.L2`, `L3`, `L5` and (C11), with transport and Weil uniqueness;
  3. Bessel maps from `res:P6.S6.R43d`(ii);
  4. verification of (G1)--(G8).

EP-B was written as the chain of lemmas `res:P8.S6.R05.L26`--`L32` and `L34`, smallest first:
- `L26`: Bessel--Plancherel.
- `L27`: Pieri decomposition and transfer.
- `L28`: Cayley operators, level and norms.
- `L29`: moments of $l_0$.
- `L30`: moments of the ratios.
- `L31`: lowest $K$-type moments.
- `L32`: two-sided moments of good local data.
- `L34`: Chebyshev and the `TailP` form.

After both entry points were written:
- the remark was deleted;
- Step 1 and the "Choice of the constants" paragraph of the proof of `res:P8.S6.R05.L6` were rewritten to cite `L33` and `L34`, with the explicit thresholds $C'_1=0$ and $C_{l,1}=\max(1000,q_1)$.

## CHANGED OR ADDED RESULTS

- `res:P8.S6.R05.L26`: added. *Bessel--Plancherel identity*. Lean: `bessel_integral_l2_norm_eq_div_formal_degree`, `norm_identity`, `mom_mass`.
- `res:P8.S6.R05.L27`: added. *Pieri decomposition and transfer of Bessel functionals*.
  - Lean: `pieri_tensor_decomposition`, `tensor_bessel_transfer`, `lowering_bound`.
  - Covers $\kappa_s$, the Capelli value of $\abs{c_s}$, and the bound $\abs{\kappa_s}^2d_\eta/d_{\eta_s}\le T_z\beta_0^4$.
- `res:P8.S6.R05.L28`: added. *Cayley operators: modules, levels and norms*.
  - Lean: `isMod_smooth_of_isDS`, `lev_E_add_two`, `unitaryGlModule_level_sum_norm_sq_le`, `unitaryGl_projection_level_sum_sq_le`.
- `res:P8.S6.R05.L29`: added. *Moments of the first majorant length*. Lean: `family_setup_cayley_recursion`, `moment_first_length`, `moment_step`.
- `res:P8.S6.R05.L30`: added. *Moments of the ratios of majorant lengths*. Lean: `family_setup_cayley_bound`, `ratio_moment`, `MomentPointwise.pointwise`.
- `res:P8.S6.R05.L31`: added. *Two-sided moments for the lowest $K$-type*. Lean: `oneMajorantLength_moment_lowestKType`, `inverseMajorantLength_moment_largeGap`.
- `res:P8.S6.R05.L32`: added. *Two-sided moments of good local Bessel data*.
  - Lean: `majorantLength_twoSidedMoments_largeGap` / `two_sided_moments_gap`.
  - Explicit constant $C_H=2\abs{C_g}+2+\abs{C_T}+10\max(2,C_u)$.
- `res:P8.S6.R05.L33`: added. *Existence of good local Bessel data*. Lean: `locDatC_of_besselOfW`.
- `res:P8.S6.R05.L34`: added. *Two-sided tail bound for good local Bessel data*.
  - Lean: `majorantLengthTailBound_of_moments`, `localDataTailBound_closedForm_largeGaps`, `tailP_of_gap`.
  - Explicit thresholds $C'_0=0$, $C_{l,0}=\max(1000,C_1)$.
- `rem:P8.S6.R05.local`: added (a remark, not a result). It records how the hypothesis packages are discharged in the formal statements, the existential constants, and the two expressions for $l_a$.
- `res:P8.S6.R05.L6`: proof changed only (Step 1 and "Choice of the constants"). The statement is unchanged.
- Three definition paragraphs were added before `L26`, `L32` and `L33`:
  - *The local Bessel data and the tail bound* / *Bessel setting, rank-one functionals and Pieri families*, which define (B1)--(B5), $\mathrm{Hs}$ and $\mathrm{Sh}(k,v_0)$;
  - *Local Bessel data*;
  - *Coordinate choices*.
- `rem:P8.S6.R05.ledger`: removed.

## STILL OPEN

None. Both entry points of the only Ledger remark are written as numbered lemmas.

## INHERITED

None. The inputs used are theorems in other files, cited as such:
- `res:P8.S5.R14.L4`: the discrete-series statements;
- `res:P6.S6.R43d`(i), (ii): uniqueness and existence of Bessel maps under the gap;
- `res:P6.S6.R43e.L2`, `L3`, `L5`: local factors of $W_u$;
- `res:P6.S6.R43a`, (C1), (C9), (C11);
- `res:P8.S4.R31`;
- `res:A.6.1`, `A.6.4`, `A.6.7`, `A.6.8`, `A.6.12`, `A.6.13`, `A.6.15`, `A.6.23`, `A.6.24`, `A.6.25`, `A.6.26`.

## APPENDIX A REQUESTS

None.

## REQUESTS TO OTHER FILES

1. `reviews/label_index.tsv`: register the new labels `res:P8.S6.R05.L26`--`res:P8.S6.R05.L34` (lemmas, file `P8_S6_a`) and `rem:P8.S6.R05.local` (remark).
2. `sections/P16_S15.tex` (Ledger summary, line 102): it still refers to `rem:P8.S6.R05.ledger`. That remark no longer exists, so the Ledger summary should be regenerated, with P8_S6_a now having no Ledger remark.

## EDITORS' ITEMS

1. Notation. In the new lemmas the parameters of $\mathrm{Num}$ are written $(\beta_0,v_0)$, because $b$ and $\mathsf v$ are already taken in this section. The paragraph before `L26` states this correspondence with the $(\mathsf b,v)$ of `res:P8.S4.R31`.
2. Honesty note on evidence. Part of this pass ran before a context reset. In the fourth-pass section of `P8_S6_a.evidence.md`:
   - PROOF-READ marks only the proofs re-read after the reset;
   - INFERRED marks routine pointers whose role was taken from dependency listings.

   All 202 Lean names cited in the new text exist in the declaration index.
3. A token `Hb` in the existing `\Lean` line of `D1` (pre-existing) does not resolve in the declaration index. Pass 3 already noted this, and it is left unchanged.
4. `L27`(a) states only the dual half of `GlobalTheory.T.pieri_tensor_decomposition` (the exterior-power half is not used here).
5. Page budget: +19 pages, within the limit of about 40.
