# Closure Report (fourth pass, 9 Dec 2026): `P7_S5_e`

## ITEMS

| Ledger label | item or entry point | kind | action |
|---|---|---|---|
| `res:P7.S5.R19.L2.ledger` | `GlobalTheory.FormsSharpTie.formsSharpAt_of_pins` (22; sharp forms of a joint) | (4) REAL ARGUMENT, with (2) citations (`res:P5.S2.R11`, `res:P6.S2.R04`, `res:P13.S6.R03.L1`, Nullstellensatz) | Written: added `res:P7.S5.R19.L30` (polynomiality of Borel-weight functions on frames, full proof: density, explicit Borel element, primality of the determinant, Nullstellensatz, induction) and `res:P7.S5.R19.L31` (sharp representations from the rationality clause of valuation compatibility and the frame clause of the pins). `res:P7.S5.R19.L13`~(b) Step 3 now cites `L31`. Removed from the remark. |
| `res:P7.S5.R19.L2.ledger` | `GlobalTheory.T.step_zero_level_statements_of_joint` / `GlobalTheory.Port.oneHyp_lev0At` (25; level-zero hypotheses of a joint) | (4) REAL ARGUMENT (split-place stabiliser) + (3) ROUTINE (transported clauses) + (1) (`res:P7.S8.R08.D1`~(a),(c)) | Written: added `res:P7.S5.R19.L32` (stabilisers of self-dual lattices at a split place, full proof) and `res:P7.S5.R19.L33` (the thirteen clauses (H1)--(H13) of `OneHyp`, field by field, each proved). `L13`~(b) Step 3 now cites `L33`. Removed from the remark. |
| `res:P7.S5.R19.L2.ledger` | `GlobalTheory.T.trueColumnChoice_goodCharts_every_stage` (36) | (5) STILL OPEN | Kept; scoped (needs the chart families `Fam`, `ReadsOne`, `FunKilled`, `IdY` of the true-column setting, not defined on the page). |
| `res:P7.S5.R19.L2.ledger` | `GlobalTheory.T.trueColumn_kernelData_compatible_stepCharts` (70) | (5) STILL OPEN | Kept. |
| `res:P7.S5.R19.L2.ledger` | `GlobalTheory.T.comparison_data_statements_at_site` (171) | (5) STILL OPEN | Kept. |
| `res:P7.S5.R19.L5.ledger` | the ten theorems under `GlobalTheory.TwV.adLawAt_xiAd` (95, 81, 64, 58, 54, 52, 46, 46, 44, 28) | (5) STILL OPEN | Kept unchanged; scoped the smallest (`levAt_mat`, 28): it needs `xiAd`, `IsPtAd`, `XiEntry`, `phiT`, `Deco`, which are not defined on the page. |
| `res:P7.S5.R19.L6.ledger` | the five sub-engines of (Del$_j$) (35, 98, 23, 41, 204) | (5) STILL OPEN | Kept unchanged; scoped `transported_frame_realAt` (22) and `cKs_unit_indep` (34): both are stated through the adelic decompositions, realisations and step constants of the (Del$_j$) development, not defined on the page. |
| `res:P7.S5.R19.ledger` | summary of the three subsidiary Ledgers | (5) STILL OPEN | Kept; rewritten (L2 item: three constructors, ~277 declarations; cites `L31`, `L33`). |

## CHANGED OR ADDED RESULTS

- `res:P7.S5.R19.L30` -- added -- polynomiality of functions on frames with Borel weight (formalization: `SharpPoly`, `SharpVIs`).
- `res:P7.S5.R19.L31` -- added -- sharp representations of the twisted forms (`formsSharpAt_of_valTied`, `formsSharpAt_of_pins`, `SharpQ`).
- `res:P7.S5.R19.L32` -- added -- stabilisers of self-dual lattices at a split place (`splitStab_abs`, `splitStabL_of`).
- `res:P7.S5.R19.L33` -- added -- level-zero hypotheses (H1)--(H13) at a gate pair (`step_zero_level_statements_of_joint`, `OneHyp`).
- `res:P7.S5.R19.D2` -- changed -- in (b) "the level-zero hypotheses (one chart, the classes at level 0 read through it, ...)" corrected to name the hypotheses (H1)--(H13) of `L33` (the `one` field of `GlobalTheory.TwV.Joint`) and the level-zero classes of the labels (the `cls0` field); "the sharp forms" and "sharp representation" in (b) and (Ties$_j$) now refer to `L31`.
- `res:P7.S5.R19.L13` -- changed (proof only; statement unchanged) -- (b) Step 3 now proves the level-zero hypotheses and the sharp forms of the joint by `L33` and `L31`.
- `res:P7.S5.R19.L2.ledger` -- changed (remark) -- names three open constructors instead of five.
- `res:P7.S5.R19.ledger` -- changed (remark) -- updated count and citations.

## STILL OPEN

- `res:P7.S5.R19.L2.ledger`; chart and site constructors of `res:P7.S5.R19.L13` (hence Step 3 of `res:P7.S5.R19.L2`): step charts at every stage, adelic data with pins and tie, hypotheses $\mathsf H$ of the comparison input, plus the remaining assembly of the joint (site comparison data, labels); `GlobalTheory.T.trueColumnChoice_goodCharts_every_stage` (36), `GlobalTheory.T.trueColumn_kernelData_compatible_stepCharts` (70), `GlobalTheory.T.comparison_data_statements_at_site` (171); ~277 declarations (cones of `GlobalTheory.Port.jIn_nonempty_true` (128) and `GlobalTheory.TwV.jointsAt_of_jIn` (287)).
- `res:P7.S5.R19.L5.ledger`; the ten multi-regime adelic character-law theorems in `res:P7.S5.R19.L14` and the definitions of admissible chart points and step-point data; `GlobalTheory.T.chartPoints_exist_and_classPoints_representatives` (95), `finiteDatum_dependsOnlyAtBadPlaces_firstCoupledStep` (81), `stepCharacterLaws_normOneIdeles_of_kernelChain` (64), `finiteDatum_dependsOnlyAtBadPlaces_matrixStep` (58), `lastStep_adelicDatum_level_equivariance` (54), `GlobalTheory.TwV.AwayTop.ptAway_top` (52), `adelicDatum_level_equivariance_first_coupled_step` (46), `adelicDatum_invariance_support_kernelChain` (46), `finiteAdelicDatum_rationalInvariance_of_kernelChain` (44), `finiteDatum_levelEquivariance_at_matrixSteps` (28); ~700 declarations under `GlobalTheory.TwV.adLawAt_xiAd`.
- `res:P7.S5.R19.L6.ledger`; the kernel difference identity (Del$_j$) of `res:P7.S5.R19.L19`; `GlobalTheory.T.stepDeterminantConstant_unit_independent` (35), `GlobalTheory.T.movedForms_operator_degrees_at_kernelSource` (98), `GlobalTheory.T.transportedFramePolynomial_complex_values_at_point` (23), `GlobalTheory.FrameB.equiv_frame_b` (41), `GlobalTheory.T.kernelSite_contractionIdentity_operatorHalf` (204); ~623 declarations under `GlobalTheory.TwV.DelA.tieDel_all_steps`.
- `res:P7.S5.R19.ledger`; part (a) of `res:P7.S5.R19` rests on the three subsidiary Ledgers above; entry point `GlobalTheory.T.tuplesHaveLocalModels_at_constructedPoint_over_trueColumns`.

## INHERITED

none

## APPENDIX A REQUESTS

- **Hilbert's Nullstellensatz (radical form).** Let $k$ be an algebraically closed field, $n\in\N$, and $I$ an ideal of $k[X_1,\dots,X_n]$. If $P\in k[X_1,\dots,X_n]$ vanishes at every point of $k^n$ at which all elements of $I$ vanish, then $P^m\in I$ for some integer $m\ge1$; equivalently, the ideal of polynomials vanishing on the zero set of $I$ is the radical of $I$. Used with $k=\C$ and $I$ the principal ideal generated by the determinant of a square block of indeterminates (proof of `res:P7.S5.R19.L30`, Step 2 (iii)). Reference: S. Lang, *Algebra*, Chapter IX, Section 1 (Hilbert's Nullstellensatz).

## REQUESTS TO OTHER FILES

- `P14_S2_c.tex` (line 162, `(compare \cref{res:P7.S5.R19.L2.ledger})`): the label is kept, but the remark now names three open constructors (the level-zero hypotheses and the sharp forms of a joint are proved in `res:P7.S5.R19.L33` and `res:P7.S5.R19.L31`); that sentence may be updated accordingly. No dangling reference.

## EDITORS' ITEMS

- `res:P7.S5.R19.D2`~(b) rendered the `one` field of `GlobalTheory.TwV.Joint` (a `Formalism.MainNotions.G.KAat.OneHyp`, thirteen clauses) as "one chart" and the `cls0` field as "the classes at level 0 read through it"; corrected against the Lean fields (`one : OneHyp ((Gd.forms u).cls0).toChart.lev (lev0At Gd u w hg).A ((Gd.forms u).cls0).toChart.y`, `cls0 : ... X.c0.cls c La = e0 (levelZeroClass one c La)`).
- Build `P7_S5_e_close4`: OK, 77 pages (+6 over the 71-page N3-referee baseline), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; all 123 `\cref` targets are in the file or in `label_index.tsv`; all 578 distinct `\Lean`/`\LeanRef` names exist in `analysis/index/decls.sqlite`; file ASCII, CRLF line ends kept.
- Scoping: the remaining eighteen entry points could not be written in this run; each of the smallest ones in `L5.ledger` and `L6.ledger` is stated in terms of objects (admissible chart points and step-point data; adelic decompositions, realisations and step constants of (Del$_j$)) which must first be defined on the page. That definitional layer is the next piece of work for each of these two Ledgers.
