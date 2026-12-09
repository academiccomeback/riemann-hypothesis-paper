# Closure report: P8_S4_g (unit P8.S4.R31)

File: `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_g.tex`. Build `P8_S4_g_g`: OK, 31 pages (was 22 in Pass 1), 0 undefined control sequences, 0 multiply defined labels; undefined references point only to labels of other files listed in `label_index.tsv`. Ledger remarks: 1 before, 1 after (narrowed from 5 open items to 3 renumbered items (L1)-(L3)).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P8.S4.R31.ledger | Pass 1 (L1) finiteness of $J(\mathsf A,\mathbf s)$ in (A) Step 3 | (4) | written: Lemmas `res:P8.S4.R31.L4`(a) and `res:P8.S4.R31.L5` (base case $U(k,1)$ + rank-one stabilizer induction); (A) Step 3 cites `res:P8.S4.R31.L5` |
| rem:P8.S4.R31.ledger | Pass 1 (L2) finiteness of $I_z(\mathbf s,\delta)$ in (A) Step 3 | (4) | written: Lemmas `res:P8.S4.R31.L4`(b) and `res:P8.S4.R31.L6` (sublevel/planar/slow-weight oscillatory bound + Heisenberg recursion); (A) Step 3 cites `res:P8.S4.R31.L6` |
| rem:P8.S4.R31.ledger | Pass 1 (L3) three-places bound and case inputs in (D) | (5) | narrowed to new `(L1)`: explicit four-step chain `(T1)`--`(T4)` written, `(T1)` (`tendsto_levelZero_form_cutoff_pow_mul_of_domination`) and `(T4)` exponent arithmetic (`JetConstSq.main`) proved, grid existence on long cuts delegated (`exists_grid_five_apart_on_cut`, `NormaliserCutBound.main`, `waveGrid_liftGrid_of_layout_normaliserBound`); core of `(T2)`--`(T4)` and Wigner shift maps stay open |
| rem:P8.S4.R31.ledger | Pass 1 (L4) domination (E): (E1), (E2), (E5) | (5) | narrowed to new `(L2)`: `(E1)` (`top_density_le`), smooth-to-compactly-supported reduction of `(E2)` (`wordBound_decay`, `vecV_cut_polyOp`), and `(E5)` (`jN2_eq_normSq_base`, `jacquet_smooth_coordinates`, `res:P8.S4.R27.L12`(a)) proved; radial normal-form word bound (`wordBound_compactSupportCoefficients`) stays open |
| rem:P8.S4.R31.ledger | Pass 1 (L5) unfolding identity `TopH.lemB_of` in `L2` Step 4(i) and `L3` Step 3 | (5) | still open, renumbered `(L3)` (belongs to `res:P8.S4.R27.L12` in `P8_S4_d.tex`) |

Counts (Pass 2): 5 items; written elsewhere (1): 0; classical (2): 0; routine (3): 0; real argument written (4): 2 (with partial proofs/chains in 2 more); still open (5): 3 (down from 5).

## CHANGED OR ADDED RESULTS

- res:P8.S4.R31.L4 - added: coordinate tail integrals (`CH_{p,m}`, `Tail_{p,m}`) and oscillatory bound on $\mathcal X_{p+1,m}$ (Lean roots `ReciprocityTheory.ChartRestriction.DS.Xi.ch_of`, `tailFin_of`, `oscillatoryBound'`); referee repaired stage (2) slow-weight radius/shift sign in proof.
- res:P8.S4.R31.L5 - added: finiteness of $J(\mathsf A,\mathbf s)$ for $0<s^0_l-s_l\le\tfrac1{10}$ and $\mathsf A\ge\mathsf A_B$ (Lean root `ReciprocityTheory.ChartRestriction.DS.Xi.aAll_of`).
- res:P8.S4.R31.L6 - added: finiteness of $I_z(\mathbf s,\delta)$ for $\delta\in(0,\tfrac12]$ and $0<s^0_l-s_l\le e_S(\delta)$ (Lean root `ReciprocityTheory.ChartRestriction.DS.Xi.bAll_of`); referee repaired inner-product argument order in proof.
- res:P8.S4.R31.L2 - unchanged statement; referee fixed missed Step 4(i) cross-reference `(L5)` -> `(L3)` in `rem:P8.S4.R31.ledger`.
- res:P8.S4.R31.L3 - unchanged statement; fixed proof-end typography.
- res:P8.S4.R31 - statement unchanged; proofs of (A) Step 3, (D), and (E) expanded as described above.

## STILL OPEN

- rem:P8.S4.R31.ledger (L1): core of the three-places bound in (D): `(T2)` eigenfunction expansion and level-zero energy bound (`GlobalTheory.T.capelliEigenfunction_pow_smul_comp_polyFamily_eigenSum` (63), `GlobalTheory.levelZero_energy_le_of_eigen_sum` (19)), `(T3)` lattice-sum positivity (`GlobalTheory.T.latticeSum_of_compactCoefficient_positivity` (81)), big-cell integral identity (`GlobalTheory.T.bigCell_integral_topDensity_eq_levelZero` (12)), pointwise decay bound (`GlobalTheory.PointwiseBoundDecay.main` (55)), and Wigner shift maps (`GlobalTheory.WigSh.amapsShExists` (20), `GlobalTheory.T.wignerShiftedPlacesExist_proof` (9)).
- rem:P8.S4.R31.ledger (L2): radial normal-form word bound in (E2): `GlobalTheory.T.wordBound_compactSupportCoefficients` (341), from `Formalism.FourierDecayAlt.P.normal_form_actual` (cone ~3,700, shared with `res:P8.S4.R27.L2`), `GlobalTheory.T.wordOperator_radial_pointwise_bound` (302), and `GlobalTheory.T.basicOperators_polynomialLift_no_inversePower` (229).
- rem:P8.S4.R31.ledger (L3): unfolding identity `ReciprocityTheory.ChartRestriction.DS.Mult1.TopH.lemB_of` (from `LemmaBAny`, cone ~3,460; owned by `res:P8.S4.R27.L12` in `P8_S4_d.tex`).

## APPENDIX A REQUESTS

1. Orthogonality and Schur dichotomy for square-integrable representations (extension of res:A.6.1(a)). Statement in the form used: Let G be a unimodular locally compact group with Haar measure mu, and sigma, sigma' irreducible continuous unitary representations of G on Hilbert spaces H, H' (inner products linear in the first variable) all of whose matrix coefficients lie in L^2(G, mu). (a) If sigma and sigma' are not unitarily equivalent, then int_G <sigma(g)x, y> conj(<sigma'(g)x', y'>) dmu(g) = 0 for all x, y in H and x', y' in H'. (b) Consequently, if theta is a continuous anti-automorphism of G with theta o theta = id preserving mu, then either int_G <sigma(theta(g))x, y> conj(<sigma(g)x', y'>) dmu(g) = 0 for all x, y, x', y' in H, or there is an antiunitary C of H with C sigma(g) = sigma(theta(g))^{-1} C and <sigma(theta(g))x, y> = <sigma(g)Cy, Cx> for all g, x, y ((b) follows from (a) applied to g -> sigma(theta(g))^{-1} and the complex conjugate of sigma, and Schur's lemma). Reference: J. Dixmier, C*-algebras, the chapter on square-integrable representations; R. Godement, Sur les relations d'orthogonalite de V. Bargmann, C. R. Acad. Sci. Paris 225 (1947). Used in Step 3 of the proof of res:P8.S4.R31.L2 (and in Step 3 of res:P8.S4.R31.L3 through wsp_orth); formalized as ReciprocityTheory.ChartRestriction.DS.Mult1.schurDichotomy.
2. Integral formula for the Cartan decomposition (if not already present). Statement in the form used: for G = U(p,q) with maximal compact K and G = K A^+ K, there is a normalisation of Haar measures with int_G f dmu_G = int_K int_{a^+} int_K f(k_1 exp(H) k_2) delta(H) dk_1 dH dk_2, delta(H) = prod over positive restricted roots alpha (with multiplicity) of |sinh alpha(H)|^{m_alpha} <= e^{2 rho(H)}; consequently int_G ||g||^{-b} dmu_G < infinity for b >= A_B = 2(p)(q)+1 when, as here, p = r_S+k, q = r_S+1 (as 2 rho(H) <= 2pq |H|_inf and ||exp H|| >= 2^{-1/2} e^{|H|_inf}). Reference: S. Helgason, Groups and Geometric Analysis, Chapter I, section 5. Used in (A) Step 3, in res:P8.S4.R31.L1, res:P8.S4.R31.L5, and in Step 1 of (B).

## REQUESTS TO OTHER FILES

- Carried forward from Pass 1: P8_S4_d.tex (`res:P8.S4.R27.L12`, unfolding identity in `LemmaBAny`), P8_S5_f.tex (`rem:P8.S5.R14.ledger (L1)`, `res:P8.S5.R14.L6(a)`, `res:P8.S5.R14.L5 Step 1`), P15_S6.tex (Appendix A.6 requests).

## EDITORS' ITEMS

- Carried forward from Pass 1 (no new editors' items).
