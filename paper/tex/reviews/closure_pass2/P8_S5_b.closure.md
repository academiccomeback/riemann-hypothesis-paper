# Closure report: P8_S5_b (unit P8.S5.R24)

File: `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_b.tex`. Build `P8_S5_b_close`: OK, 24 pages (was 23 after Pass 1 + audit repair), 0 undefined control sequences, 0 multiply defined labels, 10 overfull boxes > 10pt (max 47pt), 35 undefined references (all to labels of other files listed in `label_index.tsv`). Ledger remarks: 1 before, 1 after (`rem:P8.S5.R24.ledger`, items `(1)` and `(7)` partially resolved and narrowed).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P8.S5.R24.ledger | (1) coordinate covolume and box volume (`L1` Steps 1, 3) | (5) still open (partial (4)) | Step 3 box volume (`refNBox_of`, `frameRow_holds`, `det_Lmap`, `normSq_det_M`, `refN_map_kapL`) written in full; Step 1 `coordCovol_of` (`kapLaw_holds`, `nofib_holds`, `blockCovol_holds`) remains in `(1)` |
| rem:P8.S5.R24.ledger | (2) Jacobian of the gauge, `(G1)`, `(G2)` (`L2`) | (5) still open | Kept with intermediate chain (`JacGauge_holds`, `jacGauge_of_rhsW`, `jacLocX_of`, `placeStep`, `rhsWLim`, `gaugeVolUD`, `gaugeVolU`; cone ~1,850) |
| rem:P8.S5.R24.ledger | (3) chart, group-side limit, tuple-side Jacobian (`L3`) | (5) still open | Kept with intermediate chain (`goodChartEx_of_witt`, `grpStd_full`, `tupStd_of_sm`, `jacOneC_of_charts`, `polar_local_of_fibres`, `constTest_of_polar_compact`, `weilInf_of`, `aprimeInf_of_good`; cone ~1,800) |
| rem:P8.S5.R24.ledger | (5) local densities of `L6` | (5) still open | Kept with intermediate chain (`omV_of` -> `omVScale_holdsX`, `omVLocU_holds`, `omVBadT_holdsX`; cone ~1,900) |
| rem:P8.S5.R24.ledger | (6) disintegration, diagonal elements, energy inequality (`L7`) | (5) still open | Kept with intermediate chain (`inInfinityXAt` -> `haar_disintegration_real_holds`, `StepReal_holds`, `energyAbs_holds`, `stepEnergyAt_of_inst` via `stepSchurG_holds`, `stepSubG_holds`, `stepSection_holds`; cone ~13,000) |
| rem:P8.S5.R24.ledger | (7) normalising arithmetic, `(V)`, `(I)`, row mass (`R24` (i) Steps 4, 5) | (5) still open (partial (4)) | Index identity `(I)` (`indexTypC_holds`) and normalising arithmetic of Step 5 (`normalizing_arithmetic_holds`, `nc_iff`, `ncValueC_of_global`) written in full; `(V)` (`volTypV_holds`) and `row_lattice_mass` remain in `(7)` |

Counts (Pass 2): 6 items in `rem:P8.S5.R24.ledger`; written elsewhere (1): 0; classical (2): 0; routine (3): 0; real argument written (4): 0 whole-item closures (3 sub-arguments written in full inside items (1) and (7)); still open (5): 6 (narrowed; numbering `(1),(2),(3),(5),(6),(7)` kept).

## CHANGED OR ADDED RESULTS

- `res:P8.S5.R24.L1` — statement unchanged; Step 3 of proof rewritten in full (`refNBox_of`, `frameRow_holds`).
- `res:P8.S5.R24.L5` — statement unchanged; audit fix applied to Steps 1–2 (dropped `"measurable"` on $A\ge0$ in Step 1; made lower-integral convention over $y$ explicit in Step 2 and in (M2) / `(A_\infty)`).
- `res:P8.S5.R24` — statement unchanged; part (i) Step 4(I) (`indexTypC_holds`) and Step 5 (`normalizing_arithmetic_holds`) written in full.

## STILL OPEN

- `rem:P8.S5.R24.ledger` `(1)` (`coordCovol_of` / `CovolRef_outright` ~700 dom, cone ~2,400), `(2)` (`JacGauge_holds` ~440 dom, cone ~1,850), `(3)` (`aprime_infinite_real` ~990 dom, cone ~1,800), `(5)` (`omV_holdsX` ~1,000 dom, cone ~1,900), `(6)` (`realObj_inInfinityX_jsz` ~680 dom, cone ~13,000), `(7)` (`volTypV_holds` 138 dom, `row_lattice_mass` 292 dom).

## APPENDIX A REQUESTS

Carried forward from Pass 1 (no new requests):
1. **Witt's extension theorem for hermitian forms** (W. Scharlau, *Quadratic and Hermitian Forms*, Grundlehren 270, Springer 1985, Chapter 7). Used in `res:P8.S5.R24.L8` (ii); formalized as `Formalism.L2.SG.Pf.NcS.WittLocPf.local_witt_theorem`.
2. **Restricted product of measures** (Halmos, *Measure Theory*; Cassels–Fröhlich, *Algebraic Number Theory*, Chapter XV). Used in `res:P8.S5.R24.L8` (i); formalized as `PI.VolStabS.rpAbs_holds`.

## REQUESTS TO OTHER FILES

- Carried forward from Pass 1: Appendix A (`P15`), add the two entries above so `res:P8.S5.R24.L8` can cite them by label.

## EDITORS' ITEMS

- Pass 1 audit observation (`P8_S5_b.evidence.md` lines 236–237): applied (`"measurable"` dropped from `res:P8.S5.R24.L5` Step 1, lower-integral convention noted in Step 2 and in `(M2)` / `(A_\infty)`).
- Carried forward from Pass 1: Witt's theorem Appendix A request; Macdonald's formula for `vol U(j)` kept as remark `rem:P8.S5.R24.gauge` since `(G1)` stays open in Ledger `(2)`.
