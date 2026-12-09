# Closure report (Pass 3): P8_S4_g (unit P8.S4.R31)

File: `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_g.tex`. Build `P8_S4_g_close3`: OK, 49 pages (was 31 after editorial pass, +18 pages), 0 undefined control sequences, 0 multiply defined labels, 0 missing characters, 2 overfull boxes > 10pt (both pre-existing ~16pt; 0 new overfull boxes > 5pt), 0 missing `\cref` targets across all 202 references, 239/239 `\Lean`/`\LeanRef` names verified in `rhq.py`. Ledger remarks: 1 before, 1 after (narrowed from 3 open items `(L1)`--`(L3)` to 2 localized leaf items `(L1)`--`(L2)`).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P8.S4.R31.ledger | Pass 2 `(L1)` core of the three-places bound in `(D)` (`T2`, `T3`, big-cell integral identity, pointwise decay bound, Wigner shift maps) | (4)+(5) | wrote Lemmas `res:P8.S4.R31.L7` (Capelli eigenfunction expansion & level-zero energy bound, closed), `res:P8.S4.R31.L8` (Wigner shift operators & shifted top place data, closed modulo `res:P8.S4.R07.L18`(ii)), `res:P8.S4.R31.L9` (Lemma S block induction & three-places energy transfer, closed), and `res:P8.S4.R31.L10` (top-level chains of big-cell integral identity, lattice-sum positivity, and single-place pointwise bound); narrowed remaining compact-support real-place analytic leaves beneath `L10` to new `(L1)` |
| rem:P8.S4.R31.ledger | Pass 2 `(L2)` radial normal-form word bound in `(E2)` (`wordBound_compactSupportCoefficients`, `normal_form_actual`, `wordOperator_radial_pointwise_bound`, `basicOperators_polynomialLift_no_inversePower`) | (1)+(4)+(5) | cited `res:P8.S4.R27.L15`(ii)(a) for `normal_form_actual` and wrote Lemma `res:P8.S4.R31.L11` (radial normal-form span bound, Lagrange interpolation in $y$, polynomial lift composition, and big-cell radial-norm transfer); narrowed remaining explicit normal-form commutator and four quantum-minor lift leaves beneath `L11` to new `(L2)` |
| rem:P8.S4.R31.ledger | Pass 2 `(L3)` unfolding identity `TopH.lemB_of` + `stBetaInf` in `res:P8.S4.R31.L2` Step 4(i) | (1)+(4) | closed completely and removed from `rem:P8.S4.R31.ledger`: cited `res:P8.S4.R27.L12`(d) for `TopH.lemB_of` and proved `stBetaInf` (`BetaInfA.betaInf_eq_of`) in `res:P8.S4.R31.L2` Step 4(i) from `res:P8.S4.R27.L14`(ii)(1)--(2), dominated convergence, Fubini (`BetaInfA.fubini_cf`), and uniqueness of continuous functions on $(0,\infty)^2$ |

Counts (Pass 3): 3 items; written elsewhere (1): 1 (`(L3)` via `res:P8.S4.R27.L12`(d) + `R27.L14`(ii), plus `normal_form_actual` in `(L2)` via `res:P8.S4.R27.L15`(ii)(a)); classical (2): 0; routine (3): 0; real argument written (4): 1 fully closed (`(L3)` `stBetaInf`) plus 5 major intermediate lemmas (`L7`--`L11`) closing `L7`, `L8`, `L9` and the top-level chains of `L10`, `L11`; still open (5): 2 narrowed leaf items (`(L1)` and `(L2)`).

## CHANGED OR ADDED RESULTS

- res:P8.S4.R31.L2 - changed (proof only, statement unchanged): closed Step 4(i) unfolding identity completely using `res:P8.S4.R27.L12`(d) and proving `stBetaInf` (`ReciprocityTheory.ChartRestriction.DS.Mult1.BetaInfA.betaInf_eq_of`) from `res:P8.S4.R27.L14`(ii)(1)--(2).
- res:P8.S4.R31.L7 - added: Capelli eigenfunction expansion under polynomial and gauge multiplication and level-zero energy bound (Lean roots `GlobalTheory.T.capelliEigenfunction_pow_smul_comp_polyFamily_eigenSum`, `GlobalTheory.levelZero_energy_le_of_eigen_sum`, `GlobalTheory.T.levelZeroEnergyBound_decayingCasimirEigenfunction`).
- res:P8.S4.R31.L8 - added: Wigner shift operators on $H_z$ and on $G$/local points and existence of shifted top place data (Lean roots `GlobalTheory.WigSh.exists_shifted_types_lower_bound`, `GlobalTheory.WigSh.amapsShExists`, `GlobalTheory.T.wignerShiftedPlacesExist_proof`).
- res:P8.S4.R31.L9 - added: Single-place block induction (Lemma S / Corollary S with $C_2=40.5/\pi$) and three-places energy transfer with $C_4=40+C_\Lambda+C_2+2C_3(C_0+9)$ (Lean roots `Formalism.FourierDecayAlt.P.lemma_s_of_parts`, `Formalism.FourierDecayAlt.P.corSOfLemmaS_statement`, `GlobalTheory.JetBoundShifted.main`, `Formalism.FourierDecayAlt.P.CutBP2.normaliser_across_places`).
- res:P8.S4.R31.L10 - added: Big-cell integral identity, lattice-sum positivity, and single-place pointwise decay bound (Lean roots `GlobalTheory.T.bigCell_integral_topDensity_eq_levelZero`, `GlobalTheory.T.latticeSum_of_compactCoefficient_positivity`, `GlobalTheory.PointwiseBoundDecay.main`).
- res:P8.S4.R31.L11 - added: Radial normal-form word bound for compactly supported regular coefficients with gauge-inverse exponent $a=0$ (combining Lean roots `GlobalTheory.T.wordBound_compactSupportCoefficients` and `GlobalTheory.T.basicOperators_polynomialLift_no_inversePower`).
- res:P8.S4.R31 - changed (proof only, statement unchanged): proofs of `(D)` and `(E)` updated to cite `res:P8.S4.R31.L7`--`res:P8.S4.R31.L11`, and `rem:P8.S4.R31.ledger` narrowed to `(L1)`--`(L2)`.

## STILL OPEN

- rem:P8.S4.R31.ledger (L1): compact-support real-place analytic leaves beneath `res:P8.S4.R31.L10`:
  (i) in (a): `GlobalTheory.CptBesselPairing.planeWave_formula` (15, resting on `rem:P8.S4.R07.ledger` (L2), (L6));
  (ii) in (b): `Formalism.FourierDecayAlt.P.germ_at_place` (49) and `Formalism.FourierDecayAlt.P.phi_zero_hermitian_curvature` (482, shared with `rem:P8.S4.R07.ledger` (L4));
  (iii) in (c): `GlobalTheory.WeightedFormPos.radialModuleForm_of_xiExists` (2, via `rem:P8.S4.R07.ledger` (L6)), `GlobalTheory.ListDuality.listDuality_cpt` through `Formalism.FourierDecayAlt.P.PBF.dk_radial` (132), `GlobalTheory.LiftBoundCpt.degLift_of_xiExists` (22, via `Formalism.FourierDecayAlt.P.PBG.liftDegAll_of`, `Formalism.FourierDecayAlt.P.PBG.right_average_smooth_comm`, `Formalism.FourierDecayAlt.P.left_fubini_normalized_tower`), `GlobalTheory.PointwiseBound.extension_at_zero`, and `GlobalTheory.GivenXi.levelForm_cutoff_tendsto` (7, via `rem:P8.S4.R07.ledger` (L1)).
- rem:P8.S4.R31.ledger (L2): explicit normal-form commutator and quantum-minor lift leaves beneath `res:P8.S4.R31.L11` (the normal-form datum `Formalism.FourierDecayAlt.P.normal_form_actual` itself is already `res:P8.S4.R27.L15`(ii)(a), recorded in `rem:P8.S4.R27.L2.ledger`):
  in Step 1: `GlobalTheory.HatNF.word_mem_nfSpan` (33), `GlobalTheory.HatNF.hats_mem_nfSpan` (30), `GlobalTheory.HatNF.MulRelActual.mulRel_actual` (40), `GlobalTheory.HatNF.prod_hats_mul_multiplier` (5);
  in Step 2: `GlobalTheory.HatNF.polyLift_ahat` (54), `GlobalTheory.MirrorToda.polyLift_ahatv` (31), `GlobalTheory.HatNF.LiftR.polyLift_rh` (50), `GlobalTheory.HatNF.MirrorLift.lift_regular` (67).

## APPENDIX A REQUESTS

none (both Pass 2 requests were merged on 2 Dec into `res:A.6.15` and `res:A.6.23`).

## REQUESTS TO OTHER FILES

none (no dangling references to `rem:P8.S4.R31.ledger`; `P8_S4_d.tex` already contains `res:P8.S4.R27.L12`(d), `res:P8.S4.R27.L14`(ii) and `res:P8.S4.R27.L15`(ii)(a), and `P8_S4_f.tex` already contains `res:P8.S4.R07.L12`, `L13`, `L16`, `L18`).

## EDITORS' ITEMS

none.
