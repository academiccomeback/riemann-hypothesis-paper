# Closure report, fourth pass (9 Dec 2026): P8_S5_b (unit P8.S5.R24)

File: `E:/Riemann Hypothesis/paper/tex/sections/P8_S5_b.tex`. Build `P8_S5_b_close4`: OK, 62 pages (51 after pass 3; +11), 0 undefined control sequences, 0 multiply defined labels, 111 undefined references (all to other files; every `\cref` target is local or in `label_index.tsv`), 0 non-ASCII characters, CRLF kept. All 78 Lean names in the new lemmas exist in the declaration index. Ledger remarks: 1 before, 0 after.

## ITEMS

| Ledger label | item or entry point | kind | action |
|---|---|---|---|
| rem:P8.S5.R24.ledger | (G1): `GlobalTheory.GaugeVolumeUD.gaugeVolUD` via `Formalism.L2.SG.Pf.GV.gaugeVolU` (with `ReciprocityTheory.ChartRestriction.DS.volU_density`, `qr_lintegral`, `qr_const`) | (4) (QR Haar decomposition: (2), proved from scratch in the Lean) | WRITTEN: added `res:P8.S5.R24.L21` (QR integration formula, Gaussian constant, density at the identity, (G1)) |
| rem:P8.S5.R24.ledger | (G2) leaf `GlobalTheory.T.hyperboloid_chart_measure_formula` (`hypChart`) | (3) routine | WRITTEN: `L23` (ii) and its use in `L23` (vii) |
| rem:P8.S5.R24.ledger | (G2) leaf `GlobalTheory.T.haar_unitaryGroupWb_density_chart` (`haarDens`) | (2) classical, Lean proof from scratch summarised | WRITTEN: `L22` (i) |
| rem:P8.S5.R24.ledger | (G2) leaf `GlobalTheory.T.unitaryGroup_gaugeVolume_in_hermitianUnitary` (`gaugeVolUk`) | (4) | WRITTEN: `L22` (v) (from `L21` by transport and uniqueness) |
| rem:P8.S5.R24.ledger | (G2) leaf `GlobalTheory.T.stabiliser_unitaryGroup_has_gaugeMeasure` (`gaugeK`) | (4) | WRITTEN: `L22` (v) |
| rem:P8.S5.R24.ledger | (G2) leaf `GlobalTheory.T.hyperboloid_invariant_measure_polar_form` (`hypQ`) | (4) | WRITTEN: `L23` (iii) (cone-shell invariance), (iv) (polar formula), (v) (Witt), `L25` (i) |
| rem:P8.S5.R24.ledger | (G2) leaf `GlobalTheory.T.hyperboloid_invariant_measure_orbit_representation` (`orbRepY`) | (2) classical (`res:A.6.13`), Lean's Weil-Fubini proof summarised | WRITTEN: `L23` (vi) |
| rem:P8.S5.R24.ledger | (G2) leaf `GlobalTheory.T.stabilizerTube_gaugeMass_asymptotic` (`tubeLimK`) | (4) | WRITTEN: `L24` (i) (chart of density 1, tube identity) |
| rem:P8.S5.R24.ledger | (G2) assembly `GlobalTheory.RankOneChart.rhsWLim` / `rhsWLim_of_leaves` / `PI.RhsWLim.W.rhsWLim_of` (GaugeExists, HaarUniq, UnimodW, OrbitPush, PairPush, RhsWInv, RhsHaar, RhsTest, ConstVal) | (4) | WRITTEN: `L22` (ii)-(iv), `L24` (ii)-(iv), `L25` (ii)-(v), `L26` ((G2)) |

Counts: entry points named by the remark 9 (1 for (G1); for (G2) the assembly and its seven leaves), all written; still open 0; inherited 0. Remark `rem:P8.S5.R24.ledger` removed; `rem:P8.S5.R24.gauge` and the setting sentence after (G2) rewritten.

## CHANGED OR ADDED RESULTS

- `res:P8.S5.R24.L21` — added: QR integration formula on $M_j(\C)$, its constant $\prod_{i<j}2\pi^{i+1}/i!$, density of the Haar probability of $\U(j)$ at the identity, and (G1).
- `res:P8.S5.R24.L22` — added: gauge measures of $U_b$ (existence via a continuous Haar density, uniqueness, right invariance) and of the stabiliser $K\cong\U(k)$ (existence, total mass $\mathrm{vol}_\U(k)$).
- `res:P8.S5.R24.L23` — added: the measure $\lambda_{T'}$ of the hyperboloid: local finiteness, chart formula, $U_b$-invariance, polar formula, transitivity (Witt), uniqueness of invariant measures, small-set limit $T'^k/2^{k+1}$.
- `res:P8.S5.R24.L24` — added: stabiliser-tube asymptotic, push-forward of the gauge measure of $U_b$ to the hyperboloid, and the law of $H(z,xz')$.
- `res:P8.S5.R24.L25` — added: $\mathrm{rhs}_W$ is a Haar measure of $U_b$ (invariant hyperboloid measure with polar form, left invariance, representation) and the value of its constant.
- `res:P8.S5.R24.L26` — added: (G2) holds.
- `rem:P8.S5.R24.gauge` — changed (remark, not a numbered result): now cites `L21`, `L22`-`L26`; the clause on the unchecked normalisation of Macdonald's formula and the "not reconstructed" sentence removed.
- `rem:P8.S5.R24.ledger` — removed (all items written).
- Setting paragraph "Gauge hypotheses" — last sentence changed to cite `L21` and `L26`. No statement of an existing numbered result was changed.

## STILL OPEN

none

## INHERITED

none

## APPENDIX A REQUESTS

none (the classical inputs are cited to existing entries `res:A.1.11`, `res:A.4.38`, `res:A.6.12`, `res:A.6.13`, and, for the decomposition of Haar measure along $\GL_j(\C)=\U(j)T^+_j$ and the smooth density of Haar measure of a Lie group, to Knapp, *Lie Groups Beyond an Introduction*, Chapter VIII, in the sentence; the Lean proves both from scratch, which the text says).

## REQUESTS TO OTHER FILES

- `P16_S15.tex` (line 100, table of open items): the row `\cref{rem:P8.S5.R24.ledger} & Part~VIII & \texttt{P8\_S5\_b} & 4{,}800` should be removed: the remark no longer exists (its label is now undefined), since (G1) and (G2) are proved in `res:P8.S5.R24.L21` and `res:P8.S5.R24.L26`.

## EDITORS' ITEMS

- New equation label `eq:P8.S5.R24.box` collided with the existing one in `res:P8.S5.R24.L10`; the new one is `eq:P8.S5.R24.tubebox` (in `L24`).
- `rem:P8.S5.R24.gauge` said the normalisation of (G1) "has not been compared with the published statement"; `L21` now proves the normalisation directly from the definition of the gauge measure (Frobenius metric on $\Lie\U(j)$), so the clause was removed. Macdonald's paper is kept as a reference only.
- `L22` (v): the Lean proof of the mass statement uses `GlobalTheory.UnitaryVolume.hasDens_unitary` (a second, inductive proof of the density $1/\mathrm{vol}_\U(k)$); the text derives this limit from `L21` (iv) and names the Lean's second proof.
