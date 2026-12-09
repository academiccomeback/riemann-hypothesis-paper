# Closure report (Pass 3): P7_S7_e (unit P7.S7.R40, local model and flatness results)

File: `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_e.tex`. Build `--name P7_S7_e_close3`: OK, 66 pp. (50 pp. before Pass 3; +16 pp.), 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` in `main.log`, 0 non-ASCII characters, 62 undefined references (all to labels of other sections verified present in `label_index.tsv`; `missing_refs = []`), 0 open Ledger remarks (`ledger_remarks_before = 1`, `ledger_remarks_after = 0`). Backup of pre-Pass-3 state: `E:/Riemann Hypothesis/paper/tex/build/scratch_close3_P7_S7_e/orig_P7_S7_e.tex`.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| `res:P7.S7.R40.R2` | (1) Combinatorial counting and Smith-kernel sub-cone (`BinomialRatio/`: `blockRankAt`, `upper_count_of_top_rows`, `restTail_of`, `restCountLow_of''`, `smithAt_all`, ~450 decls) | (4) real argument + (2) classical (`res:A.3.4`) | CLOSED: written `res:P7.S7.R40.L39` (birational $\tau$/$\rho$/$\pi$ block rank decomposition and $\mathrm{SSZ}$ saturation; finite generation of block lattices and Smith normal form orthogonal DVR bases) and `res:P7.S7.R40.L40` (injective encoding into $\GL_{\mathsf k}$-pairs and chain upper bound; pair count, elementary-factor weight bound, quadratic bracket inequality and $C_0\ge880$ exponential tail for non-kept pairs; kept-pair inversion, hockey-stick and Bernoulli factors for chain lower bound) |
| `res:P7.S7.R40.R2` | (2) Orthogonal block form and flat-model duality sub-cone (`CoarseMultiplicity/` and `GLWeightTheory`: `restOPlus`, `orthAt`, `gThetaAt`, `cth_SSt`, `restBlockForm_of`, `restForm`, `testFlatAt1`, ~900 decls) | (4) real argument | CLOSED: written `res:P7.S7.R40.L41` (end-order bound $o_+\le a^+_j$, block-embedding separation and Fock orthogonality, Euler--binomial operator threshold shift on $\mathrm{SSZ}$, factorial unit decomposition from `L19`/`L30`, Kummer/Legendre valuation bounds, and single-block Fock congruence $\bmod \kappa_b\varpi^c$ for $C_m\ge17$) and `res:P7.S7.R40.L42` (assembly of `RestForm` across segments with $\varpi^c$-perturbation integrality; flat-model duality map $\Xi_H$ and pairing identity for `testFlatAt1`) |
| `res:P7.S7.R40.R2` | (3) Three column-polynomial interface theorems (`FrobeniusPaths/` and `StandardPolynomials/`: `lifted_column_order`, `lifted_column_congruence`, `restCols`, `restPre`, `restTCore`, ~750 decls) | (4) real argument | CLOSED: written `res:P7.S7.R40.L43` (exterior-power Frobenius step lemma and column-recursion inductions for uniform lifted order and mod-$\varpi^{\mathrm{oc}+1}$ congruence), `res:P7.S7.R40.L44` (plane-row profile $\nu_S$, $\GL_{1+\mathsf m}$-path lifting, and `RestCols`), `res:P7.S7.R40.L45` (tie-level $h_{\mathrm{top}}^P$, key/residue `fMk` factors, $C_{E1},C_{E2}\ge17$ exponent budget `restRoom`, rigid factor and `locR` cleaning for `RestPre`), and `res:P7.S7.R40.L46` (numerical budget `restNumCore`, shifted segment block reconstruction and weight-shift bounds `restSegCore_of_num`, and cross-segment gluing `restTCore_of_seg` for `RestTCore`); converted `res:P7.S7.R40.R2` to non-Ledger `[Note]` retaining label |

## CHANGED OR ADDED RESULTS

- `res:P7.S7.R40.L33` - changed - replaced status paragraph with full assembly proof combining `L34`--`L46` (printed statement unchanged)
- `res:P7.S7.R40.L34` - changed - aligned threshold quantifier $\mathcal T(P)$ with Lean's `TransportedAlt` (nested thresholds $T_0,T_1,T_2$), fixing compatibility with $C_0\ge880$ (`L40`), $C_m\ge13$ (`L36`), $C_m\ge17$ (`L41`), and $C_{E1},C_{E2}\ge17$ (`L45`)
- `res:P7.S7.R40.L36` - changed - added cross-reference to `res:P7.S7.R40.L42`(b) in proof of `(b)` for `testFlatAt1` (printed statement unchanged)
- `res:P7.S7.R40.L39` - added - block rank decomposition (`blockRankAt`), $\mathrm{SSZ}$ saturation (`satAt`), and block-supported orthogonal DVR bases (`smithAt_all`, `partners_to_factors_holds`)
- `res:P7.S7.R40.L40` - added - chain upper bound (`upper_count_of_top_rows`), exponential tail of non-kept pairs (`restTail_of`), and chain lower bound (`restCountLow_of''`)
- `res:P7.S7.R40.L41` - added - end-order bound (`restOPlus`), block-embedding separation (`orthAt`, `ioFockAt`), Euler--binomial threshold shift (`cth_SSt`, `gThetaAt`), and single-block Fock congruence (`restBlockForm_of`)
- `res:P7.S7.R40.L42` - added - orthogonal block form (`restForm`) and flat-model duality at $r=1$ (`testFlatAt1`)
- `res:P7.S7.R40.L43` - added - lifted column order (`lifted_column_order`) and congruence at $g'=g$ (`lifted_column_congruence`) for canonical translate jets
- `res:P7.S7.R40.L44` - added - column factorisation interface (`restCols`)
- `res:P7.S7.R40.L45` - added - pre-system assembly interface (`restPre`)
- `res:P7.S7.R40.L46` - added - tail core containment interface (`restTCore`)
- `res:P7.S7.R40` - changed - updated unit summary proposition, `\Lean` field table, and proof to record `res:P7.S7.R40.L33` (`Loc8.p15`) as established in full via `L34`--`L46`
- `res:P7.S7.R40.R2` - changed - converted from `[Ledger]` to a 1-sentence non-Ledger `[Note]` remark preserving `\label{res:P7.S7.R40.R2}` for cross-file references

## STILL OPEN

none

## APPENDIX A REQUESTS

none

## REQUESTS TO OTHER FILES

- `P16_S13_a` and `label_index.tsv`: register new labels `res:P7.S7.R40.L39`--`res:P7.S7.R40.L46` (placed between `res:P7.S7.R40.L38` and `res:P7.S7.R40` in `P7_S7_e.tex`) and update the entry for `res:P7.S7.R40.R2` (now a `[Note]` remark, no longer a Ledger).
- `P7_S7_g` (`res:P7.S7.R13.Ledger`, line 863): the three internal sub-cones of `res:P7.S7.R40.L33` (`ExtendedClosedForm`) formerly recorded in `res:P7.S7.R40.R2` are now proved in full (`res:P7.S7.R40.L39`--`res:P7.S7.R40.L46`); `\cref{res:P7.S7.R40.R2}` remains a valid label (pointing to the `[Note]` remark), and `P7_S7_g` may drop that dependency from its own Ledger on the next pass.
- `P16_S15`: `P7_S7_e` now has `0` open Ledger remarks.

## EDITORS' ITEMS

- Pass-2 open item (`res:P7.S7.R40.R2`, three deep internal sub-cones of `ExtendedClosedForm`): CLOSED in full (`res:P7.S7.R40.L39`--`res:P7.S7.R40.L46`), with `res:P7.S7.R40.L34`'s threshold quantifier $\mathcal T$ corrected to Lean's `TransportedAlt`. All five Pass-1/Pass-2 Appendix A requests were already merged on 2 December (`res:A.6.20`, `res:A.6.21`, `res:A.6.22`, `res:A.8.16`/`res:A.10.11`, `res:A.8.17`/`res:A.10.10`) and cited in `P7_S7_e.tex`.
