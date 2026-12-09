# Closure report: P8_S5_b (unit P8.S5.R24)

File: `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_b.tex`. Build `P8_S5_b_close3`: OK, 51 pages (was 27 after the 2 Dec editorial pass; +24 pages), 0 errors, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines in `main.log`, 0 non-ASCII characters in `P8_S5_b.tex`, 94 undefined references (all external, verified present in `label_index.tsv`), 43 local labels (all unique, 0 collisions), CRLF preserved. Ledger remarks: 1 before, 1 after (`rem:P8.S5.R24.ledger`, reduced from 6 open items to 1: only the standalone type-class proofs of `(G1)` and `(G2)` remain open).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P8.S5.R24.ledger | (1) coordinate covolume `coordCovol_of` (`L1` Step 1) | (4) real argument | CLOSED: added `res:P8.S5.R24.L9` (`kapLaw_holds`, `nofib_holds`, `triFundT`) and `res:P8.S5.R24.L10` (`blockCovol_holds`, `cVal_prod`, `coordCovol_of`); updated `L1` Step 1 |
| rem:P8.S5.R24.ledger | (2) Jacobian of the gauge, `L2`, and standalone `(G1)`, `(G2)` | (5) still open (partial (4)) | PARTIALLY CLOSED: added `res:P8.S5.R24.L11` (`jacGauge_of_rhsW`) and rewrote `L2` in full from `(G2)`; narrowed `(2)` to ONLY the standalone type-class proofs of `(G1)` and `(G2)` |
| rem:P8.S5.R24.ledger | (3) transverse chart, group-side tube limit, polar Jacobian (`L3`) | (4) real argument | CLOSED: added `res:P8.S5.R24.L12` (`goodChartEx_of_witt`, `grpStd_full`, `tupStd_of_sm`) and rewrote `L3` in full (`aprimeInf_of_good`, `aprimeInf_of_leaves`) |
| rem:P8.S5.R24.ledger | (5) local orbit densities `omV_holdsX` (`L6`) | (4) real argument | CLOSED: added `res:P8.S5.R24.L13` (`omLocU_closed`) and `res:P8.S5.R24.L14` (`omVBadT_holdsX`); rewrote `L6` in full via `omV_of` and `omVScale_holdsX` (correcting Pass 1/2 Step 1 rescaling claim) |
| rem:P8.S5.R24.ledger | (6) archimedean disintegration, diagonal elements, Bessel convergence, energy inequality (`L7`) | (4) real argument | CLOSED: added `res:P8.S5.R24.L15` (`haar_disintegration_real_holds`, `StepReal_holds`), `res:P8.S5.R24.L16` (`stepIntG_jsz`, `stepConvG_jsz`, citing non-circular results in `P8_S5_f` and `P8_S4_d`), `res:P8.S5.R24.L17` (`energyAbs_holds`); rewrote `L7` in full |
| rem:P8.S5.R24.ledger | (7) local volume ratios `(V)` and `row_lattice_mass` (`R24` (i) Step 4) | (4) real argument | CLOSED: added `res:P8.S5.R24.L18` (`volOrdV_holds`, `volTypV_holds`), `res:P8.S5.R24.L19` (`gluing_mass_holds`, `glueExists_holds`, `glued_lattice_mass_formula`), `res:P8.S5.R24.L20` (`row_lattice_mass`); updated `R24` (i) Step 4 |

Counts (Pass 3): 6 items in `rem:P8.S5.R24.ledger`; written elsewhere (1): 0 whole items (sub-inputs in `L16` cite `res:P8.S5.R14.L4`, `L7`, `L9` and `res:P8.S4.R27.L8`); classical (2): 0; routine (3): 0; real argument written (4): 5 whole items closed (`(1)`, `(3)`, `(5)`, `(6)`, `(7)`) plus the `(JG)`/`L2` half of item `(2)`; still open (5): 1 (narrowed item `(2)`: standalone proofs of `(G1)` and `(G2)`).

## CHANGED OR ADDED RESULTS

- `res:P8.S5.R24.L9` — added: block coordinates, height-triangular group law, integral fibration of $N_{\cO}(w)$, and triangular fundamental-domain volume (`kapLaw_holds`, `kapSurj_holds`, `nofib_holds`, `triFundT`).
- `res:P8.S5.R24.L10` — added: block lattice covolumes, product formula, and coordinate covolume of $N_{\cO}(w)$ (`blockCovol_holds`, `cVal_prod`, `coordCovol_of`).
- `res:P8.S5.R24.L1` — changed: statement unchanged; Step 1 of proof now cites `res:P8.S5.R24.L9` and `res:P8.S5.R24.L10`.
- `res:P8.S5.R24.L11` — added: Jacobian of the gauge on the standard group $\U(H_{k,\rho})$ from `(G2)` (`jacGauge_of_rhsW`).
- `res:P8.S5.R24.L2` — changed: statement unchanged; proof rewritten in full from `res:P8.S5.R24.L11` (`placeStep`, `jacLocX_of`).
- `res:P8.S5.R24.L12` — added: Witt standard conjugation and transverse chart, group-side tube limit from `(G1)`, and tuple-side polar Jacobian (`goodChartEx_of_witt`, `grpStd_full`, `tupStd_of_sm`).
- `res:P8.S5.R24.L3` — changed: statement unchanged; proof rewritten in full from `res:P8.S5.R24.L12` (`aprimeInf_of_good`, `aprimeInf_of_leaves`).
- `res:P8.S5.R24.L13` — added: unramified unimodular local orbit volume (`PI.OmLocU.Done.omLocU_closed`).
- `res:P8.S5.R24.L14` — added: corank-one primitive local orbit volume at primes dividing $\Tu{u'}$ (`omVBadT_holdsX`).
- `res:P8.S5.R24.L6` — changed: statement unchanged; proof rewritten in full from `res:P8.S5.R24.L13`, `res:P8.S5.R24.L14`, and determinant-one rescaling `omVScale_holdsX` (correcting Pass 1/2 Step 1).
- `res:P8.S5.R24.L15` — added: existence of diagonal elements and of a positive disintegration constant without `(UG)` or gap (`haar_disintegration_real_holds`, `StepReal_holds`).
- `res:P8.S5.R24.L16` — added: rank-one Bessel factorisation and orbital / iterated-integral convergence under a gap (`stepIntG_jsz`, `stepConvG_jsz`).
- `res:P8.S5.R24.L17` — added: abstract Følner--Fatou--Schur energy inequality (`energyAbs_holds`).
- `res:P8.S5.R24.L7` — changed: statement unchanged; proof rewritten in full from `res:P8.S5.R24.L15`, `res:P8.S5.R24.L16`, `res:P8.S5.R24.L17`.
- `res:P8.S5.R24.L18` — added: local unit-to-Gram volume ratios at ordinary and typed places (`volOrdV_holds`, `volTypV_holds`).
- `res:P8.S5.R24.L19` — added: gluing mass formula, existence of glued lattices, and rank-one specialisation (`gluing_mass_holds`, `glueExists_holds`, `glued_exists`, `glued_lattice_mass_formula`).
- `res:P8.S5.R24.L20` — added: mass of the row lattices (`row_lattice_mass`).
- `res:P8.S5.R24` — changed: statement unchanged; part (i) Step 1(e) cites `res:P8.S5.R24.L15`~(ii) and Step 4 cites `res:P8.S5.R24.L18` and `res:P8.S5.R24.L20`.
- `rem:P8.S5.R24.leaves` — changed: dropped superfluous `(MD) by \cref{res:P8.S5.R06}` per 2 Dec audit observation; replaced raw UTF-8 `Poincaré` with `Poincar\'e`.
- `rem:P8.S5.R24.gauge` — changed: updated to record that `(JG)` and `res:P8.S5.R24.L2` are now proved from `(G2)`.
- `rem:P8.S5.R24.ledger` — changed: narrowed to item `(2)` alone (standalone proofs of `(G1)` and `(G2)`).

## STILL OPEN

- `rem:P8.S5.R24.ledger` `(2)`: standalone formal proofs of the two type-class instances `(G1)` and `(G2)` (explicit hypotheses of `L11`, `L2`, `L12`, `L3`, `L4`, `R24`, outside the textual cone of `P8.S5.R24`):
  - `(G1)`: `GlobalTheory.GaugeVolumeUD.gaugeVolUD` via `Formalism.L2.SG.Pf.GV.gaugeVolU` (509 lines in `JacConstGVol.lean`, using `ReciprocityTheory.ChartRestriction.DS.volU`);
  - `(G2)`: `GlobalTheory.RankOneChart.rhsWLim` via `rhsWLim_of_leaves` and its seven leaves `GlobalTheory.T.haar_unitaryGroupWb_density_chart`, `hyperboloid_invariant_measure_polar_form`, `hyperboloid_chart_measure_formula`, `stabiliser_unitaryGroup_has_gaugeMeasure`, `unitaryGroup_gaugeVolume_in_hermitianUnitary`, `stabilizerTube_gaugeMass_asymptotic`, `hyperboloid_invariant_measure_orbit_representation` (~1,400 declarations in their combined cones).

## APPENDIX A REQUESTS

none (Pass 1/2's two Appendix A requests—Witt's extension theorem for hermitian forms and restricted products of measures—were added on 2 Dec 2026 as `res:A.4.38` and `res:A.6.14`/`res:A.8.21` and are cited in `P8_S5_b.tex`).

## REQUESTS TO OTHER FILES

none

## EDITORS' ITEMS

- 2 Dec audit repair observation (`P8_S5_b.evidence.md` line 301): applied (removed superfluous `(MD) by \cref{res:P8.S5.R06}` from `rem:P8.S5.R24.leaves`).
- Mathematical fix in `res:P8.S5.R24.L6` Step 1: Pass 1/2 attributed the $\abs{\mathfrak d_v}_v^{\mathsf n(2r_S+1)-(2r_S+1)^2/2}$ factor to diagonal rescaling; Lean (`omVScale_holdsX`) shows the diagonal matrix $D_v$ has $\det D_v=1$ and preserves $\omega_v(S_{u'})$ identically, while the different power arises from the self-dual lattice volumes of $L_v^a$ and $\mathrm{Herm}_a(\cO_{E,v})$ inside `L13` and `L14`. Corrected.
- Non-ASCII hygiene: replaced raw UTF-8 `Poincaré` and `Følner` with `Poincar\'e` and `F{\o}lner` (0 non-ASCII characters remain).
- Macdonald's formula for `(G1)` remains noted in `rem:P8.S5.R24.gauge` since `(G1)` remains open in `rem:P8.S5.R24.ledger` `(2)`.
