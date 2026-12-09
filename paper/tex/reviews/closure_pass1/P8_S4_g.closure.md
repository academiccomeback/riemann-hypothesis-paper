# Closure report: P8_S4_g (unit P8.S4.R31)

File: `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_g.tex`. Build `P8_S4_g_close`: OK, 22 pages (was 14), 0 undefined
control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; the 53 undefined references all point to labels
of other files listed in `label_index.tsv`. Ledger remarks: 1 before, 1 after (rewritten, items renumbered (L1)-(L5)).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P8.S4.R31.ledger | (L1) finiteness of J(A,s), (A) Step 3(i) | (5) | still open: new (L1), chain and sizes stated |
| rem:P8.S4.R31.ledger | (L2) finiteness of I_z(s,delta), (A) Step 3(ii) | (5) | still open: new (L2) |
| rem:P8.S4.R31.ledger | (L3) positivity of the Bessel operator | (4) | written: Lemma res:P8.S4.R31.L1 (Schur orthogonality, folding identity, square identity); (B) Step 2 cites it |
| rem:P8.S4.R31.ledger | (L4) vanishing of the 2x2 minors (Gelfand-Kazhdan) | (4) | written: Lemma res:P8.S4.R31.L2, structured proof in 8 steps (test vectors, anti-involution, Schur dichotomies for sigma and pi, unfolding and evaluation, theta-symmetry with the trace argument, case (Z), case (C) with the separation lemma, extension to V); its unfolding input stays open as new (L5) |
| rem:P8.S4.R31.ledger | (L5) decay of derivatives of K-finite coefficients at rate a(h/2)-1 | (1) | cited res:P8.S5.R14.L7(a),(b) with the threshold of res:P8.S5.R14.L4(c); numerical check and translation stability written in (C)(i) |
| rem:P8.S4.R31.ledger | (L6) big-cell derivative expansion of coefficients | (1) | it is input (I2)(a), which holds by res:P8.S5.R14.L4(a); the form of F checked in (C)(ii) |
| rem:P8.S4.R31.ledger | (L7) three-places bound and the inputs of the two cases of (D) | (5) | still open: new (L3) |
| rem:P8.S4.R31.ledger | (L8) domination (E): (E1), (E2), (E5) | (5) | still open: new (L4) |
| rem:P8.S4.R31.ledger | (L9a) end bounds of (F1), step (W3) | (4) | written by another argument: (W3) deduced from (D) of the same proposition, all hypotheses of (D) verified in the text |
| rem:P8.S4.R31.ledger | (L9b) uniqueness of discrete series with given parameter | (2) | cited res:A.6.1(b), pointer uniqueness_global |
| rem:P8.S4.R31.ledger | (L9c) weighting by the Zuckerman tensor theorems, step (W4) | (4) | written: Lemma res:P8.S4.R31.L3; (W4) verifies its hypotheses |
| rem:P8.S4.R31.ledger | (L9d) Zuckerman tensor theorems above theta_0 | (1) | cited res:P8.S5.R14.L4(c) |
| rem:P8.S4.R31.ledger | (L9e) assembly of (F2) | (1) | (F2) follows from res:P8.S5.R14, whose proof uses (F1) and not (F2) |
| rem:P8.S4.R31.ledger | (L9f) one-Bessel-torus identity, uniform weighted bound, dual tensor datum "not unfolded" | (1) | identity defined in (F2) by res:P8.S5.R14.L6(a) with C_gf for 100; bound = statement of res:P8.S5.R14; dual tensor theorem is the one described in (F) |

Counts: 14 items; written elsewhere (1): 5; classical (2): 1; routine (3): 0; real argument written (4): 4; still open
(5): 4 (plus the new item (L5), an input of the new Lemma L2 whose proof belongs to res:P8.S4.R27.L12).

## CHANGED OR ADDED RESULTS

- res:P8.S4.R31.L1 - added: positivity of the Bessel operator, <B(v,v)xi,xi> = d_sigma * integral of rho(g)||B_v xi(g)||^2 >= 0, and absolute convergence of B(v,v') (Lean root stBePos / bePos_identity).
- res:P8.S4.R31.L2 - added: the 2x2 minors identity for v_i in V (Lean root TopH.minorsOn_of_DD with TopH.minors_DD).
- res:P8.S4.R31.L3 - added: weighting by the Zuckerman tensor theorems (Lean root CompanionTheory.WaveGrid.WAt.weighted); the hypothesis (iii) is required for all nu with ||nu||_1 <= (r_S+1)a, which is the Lean ball (steps include 0).
- res:P8.S4.R31 - changed: in (F2) the hypothesis "one-Bessel-torus identity with constant C_gf" is now defined (the conclusion of res:P8.S5.R14.L6(a) with the gap 100 gp(k,r_S) replaced by C_gf gp(k,r_S), gp(k,r_S) = (2r_S+2)^{9/2}(3(r_S+1)N^2+N^3)), matching OneBesselTor; the conclusion is named as the statement of res:P8.S5.R14. No other part of the statement changed.

## STILL OPEN

- rem:P8.S4.R31.ledger (L1): finiteness of J(A,s) = int_G ||g||^{-A} F_s for admissible s (Step 3(i) of (A)); entry points ReciprocityTheory.ChartRestriction.DS.Xi.aStepBase_of (104 dominated declarations), ReciprocityTheory.ChartRestriction.DS.Xi.StepA.aStep_fin (259), with FormulaFAux.formulaF_all (76), StepA.inner_c_le (148), StepA.eInt_bound (53), StepA.th_fin (21).
- rem:P8.S4.R31.ledger (L2): finiteness of I_z(s,delta) (Step 3(ii) of (A)); ReciprocityTheory.ChartRestriction.DS.Xi.bStepSucc_of (148), oscillatoryBound' (84), quadraticSublevelDecay' (7), InductiveHeisenbergInputs / heisenbergHaarFacts_hold.
- rem:P8.S4.R31.ledger (L3): the three-places bound behind (D); GlobalTheory.T.capelli_eigenfunction_bound_three_places (351) via GlobalTheory.EigenThreePlaces.main (jet bound 61, level-zero limit 111, level-zero energy bound 88, lattice-sum positivity from Theorem P 81), and the case inputs exists_place_other_right_type, amapsShExists (20), grids_at_place_longCut_normaliserPositive (22), wignerShiftedPlacesExist_proof (9).
- rem:P8.S4.R31.ledger (L4): the domination (E); GlobalTheory.HatNF.top_density_dominated (373) with top_density_le (7), wordBound_smooth_decaying_coefficients (349), basicOperators_polynomialLift_no_inversePower (229), integrable_emptyWordDensity_decayingCoefficients (5), aestronglyMeasurable_tv (22).
- rem:P8.S4.R31.ledger (L5): the unfolding identity beta_D = c_D * (regularised local pairing), Step 4(i) of the proof of res:P8.S4.R31.L2 and Step 3 of res:P8.S4.R31.L3; ReciprocityTheory.ChartRestriction.DS.Mult1.TopH.lemB_of from Formalism.FourierDecayAlt.B2.LemmaBAny (via Formalism.FourierDecayAlt.P.BesselScaling.lemmaBFromXi_of, 10); the Bessel pairing lemma itself (b_any_of_xi, cone about 3460, lemma_B_of_components about 1000) is ledgered with res:P8.S4.R27.L12.

## APPENDIX A REQUESTS

1. Orthogonality and Schur dichotomy for square-integrable representations (extension of res:A.6.1(a)). Statement in the form used: Let G be a unimodular locally compact group with Haar measure mu, and sigma, sigma' irreducible continuous unitary representations of G on Hilbert spaces H, H' (inner products linear in the first variable) all of whose matrix coefficients lie in L^2(G, mu). (a) If sigma and sigma' are not unitarily equivalent, then int_G <sigma(g)x, y> conj(<sigma'(g)x', y'>) dmu(g) = 0 for all x, y in H and x', y' in H'. (b) Consequently, if theta is a continuous anti-automorphism of G with theta o theta = id preserving mu, then either int_G <sigma(theta(g))x, y> conj(<sigma(g)x', y'>) dmu(g) = 0 for all x, y, x', y' in H, or there is an antiunitary C of H with C sigma(g) = sigma(theta(g))^{-1} C and <sigma(theta(g))x, y> = <sigma(g)Cy, Cx> for all g, x, y ((b) follows from (a) applied to g -> sigma(theta(g))^{-1} and the complex conjugate of sigma, and Schur's lemma). Reference: J. Dixmier, C*-algebras, the chapter on square-integrable representations; R. Godement, Sur les relations d'orthogonalite de V. Bargmann, C. R. Acad. Sci. Paris 225 (1947). Used in Step 3 of the proof of res:P8.S4.R31.L2 (and in Step 3 of res:P8.S4.R31.L3 through wsp_orth); formalized as ReciprocityTheory.ChartRestriction.DS.Mult1.schurDichotomy.
2. Integral formula for the Cartan decomposition (if not already present). Statement in the form used: for G = U(p,q) with maximal compact K and G = K A^+ K, there is a normalisation of Haar measures with int_G f dmu_G = int_K int_{a^+} int_K f(k_1 exp(H) k_2) delta(H) dk_1 dH dk_2, delta(H) = prod over positive restricted roots alpha (with multiplicity) of |sinh alpha(H)|^{m_alpha} <= e^{2 rho(H)}; consequently int_G ||g||^{-b} dmu_G < infinity for b >= A_B = 2(p)(q)+1 when, as here, p = r_S+k, q = r_S+1 (as 2 rho(H) <= 2pq |H|_inf and ||exp H|| >= 2^{-1/2} e^{|H|_inf}). Reference: S. Helgason, Groups and Geometric Analysis, Chapter I, section 5. Used in (A) Step 3, in res:P8.S4.R31.L1 and in Step 1 of (B).

## REQUESTS TO OTHER FILES

- P8_S4_d.tex, res:P8.S4.R27.L12: the unfolding identity beta_D(F,F') = c_D * beta_infinity(F,F') (part of LemmaBAny, used by res:P8.S4.R31.L2 Step 4(i) and res:P8.S4.R31.L3 Step 3) is described only in the proof outline; adding it as a numbered part of the statement would let this file cite it, and its proof there would close Ledger item (L5) here.
- P8_S5_f.tex, rem:P8.S5.R14.ledger (L1): the derivation of (I2)(a) now also carries (C)(ii) and (W3) of res:P8.S4.R31 (previously ledgered here as (L6)); whoever closes it should know that two results of P8.S4.R31 rest on it.
- P8_S5_f.tex, res:P8.S5.R14.L6(a): (F2) of res:P8.S4.R31 now defines the one-Bessel-torus identity by reference to this statement (with 100 replaced by C_gf); keep the statement of L6(a) aligned with OneBesselTor (existence of F_1 and C != 0 for every kappa, tau > 0, two identities).
- P8_S5_f.tex, res:P8.S5.R14.L5 Step 1: it applies res:P8.S4.R31(F1); (F1) is unchanged in statement, but its step (W3) is now deduced from (D), so (F1) inherits Ledger items (L3), (L4) of rem:P8.S4.R31.ledger (as before, through the end bounds).
- P15_S6.tex (Appendix A.6): the two requests above.

## EDITORS' ITEMS

- Evidence line 119 (move the definition of the uniform weighted bound before this unit): dismissed. (F2) now cites res:P8.S5.R14 for its statement and its proof; the reference is forward but not circular (the proof of res:P8.S5.R14 uses (F1), not (F2)). Moving material between Parts is a blueprint matter.
- Evidence line 157 (change the origin mark to F or split the unit): dismissed; origin marks and the unit structure are kept by rule; the new lemmas carry Origin F.
- Evidence line 237 (In91 from HypsG; OneBesselTor proved for every point datum): applied; remark rem:P8.S4.R31.read(a) now states that (I) is res:P8.S5.R14.L4(a) and the one-Bessel-torus identity with constant 100 is res:P8.S5.R14.L6(a).
- Review F4 (unrepaired part: one-Bessel-torus identity and uniform weighted bound by reference): applied; (F2) defines the identity and names the bound by res:P8.S5.R14, and the proof of (F2) is now complete modulo res:P8.S5.R14.
- Citation precision (part D): applied; "Thm. 5.8 (ref to verify)" replaced by Chapter I, section 5 of Helgason; Jiang-Sun-Zhu cited by authors and title; the list of decay references replaced by res:A.6.8 and its references.
