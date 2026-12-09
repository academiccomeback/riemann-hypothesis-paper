# Referee report: chunk P7_S5_c (unit P7.S5.R11, with its split L1-L8, P1, R1, LG)

File reviewed: `paper/tex/sections/P7_S5_c.tex` (writer's draft), evidence `P7_S5_c.evidence.md`.
Reference build of the draft: `build_section.py ... --name P7_S5_c_ref`: OK, 15 pages, 0 undefined control
sequences, 27 undefined references (other chunks), 4 overfull boxes (max 28pt).

Lean read for this report (PROOF-READ unless stated): `GlobalTheory.T.admissibleKernelSeries_inertPrime_nonConjugateFrobenius`,
`GlobalTheory.KerStd.exists_beFam_evenConditionsInert_of_kerEnt` (whole body); `OrbitPlaces.{EvenConditionsInert, ofKer,
ThetaExpansionAllPlaces, beAll, logPl, backPl, orbMap, IsReps, OrbOK, OrbitParityCond, LevelFree}`, `PI.OrbJet.BeOK`,
`KerStd.{BeFam, BeStd, BeData, beOf, hypZ, linEv, linOd, stdSer, thOrth, HostAt, CurveData, HostLog, HypPair, StdBases}`,
`G.{IsResidueClassZero, IsSg, HEv, nP, hP, partner, plGG}`, `BasicNotions.{posPl, tauPl, primeClass}`;
L1: `DIV.Inh.{orbit_admissible_of_split_bound, orbOK_of_class, five_le_of_class, five_le_of_prime_not_small_not_split, orbOK_iff,
even_add_order_two_le}`, host field `split_small`; L2: `KerStd.exists_kur_frob_tauEmb_posPl`, `InertCompare.{exists_frob_step,
rhoH_posPl_one, plGG_posPl_one, samePrime_step}`, `KerStd.norm_tauEmb_posPl_conj_eq`, `G7.UnrOK`; L3: `KerStd.stdBases_of_basR`,
`AdBas.{locBasis_of, exists_intBasis, span_top, dualM_left}`, `GL3Columns.BasR`, `L2.Ker.{ConjPr, SamePr, dualM}`,
`TaylorLogMetric.LocBasisW`; L4: `KerStd.hyp_of_stdBases`, `HypCoord.{gK, hK, fOf, fOf'}`, `FrobMove.frob_moves_coords`,
`L2.Th1.Top.IsHypPair`, `TaylorLogMetric.{chgB, atLin, LocBasis, Orthonormal, YYl, homL, hYY, admitted}`, `Host.AA0`, `𝔟_spec`;
L5: `KerStd.BeData.exists_of_curveData`, `KerStd.bHyps_of_beStd`, `L2.Th1.D.{OwOK, TrDual, F1, F2, beMean, trace_dual_exists}` (the
last one in full), `L2.Th1.D.{NormRel, thetaS, phFF, mulS}`, `G7.{cob, lgF, IsLawOfLog, Simeq}`, `L2.Th1.A.{wpL, wpReg, shortW, xZ}`,
`L2.Th1.B.{sigS, prim, fLog, lU}`, `L2.Th1.CM.{uSer, wpNum, wpDen}`; L6: `KerStd.IntegralSeriesSubstitution.orbitIdentity_all_of_integralClass_hostLog`
(whole body), `L2.Th1.Top.{HypShape, inHyp}`, `L2.Th1.E.hypCoord`, `L2.Th1.C.flin`, `L2.Th1.D.{B0, sumE, thetaInZ, xOfZ}`,
`DworkPowerSeriesWeights.{thetaZ, bSum, linSub, entLog, genLog}`, `T.orbitPlaces_thetaSeries_subst_orbMap_eq` (sig),
`T.expFactor_allOrbits_eq_prod_orbits` (sig); L7: `KerStd.normalisedFamily_standardBases_integrality`; L8:
`Ggeo.KerComb.comb_of_tied`, `L2.Ker.{first_kernel_law_reading, kernel_combination_form, reading_is_kernel, theta_coset_kernel (top),
kernel_comparison_holds, TransAlg, transcendence_algebraic_eigen, KerRead.Hyp, IntOff, SNum}`, `GL3Theta.IsKer`,
`TaylorLogMetric.{IsComb, TorsPrime, EqAt, IsIntP, pSer, lamC}`, `KerInert.AlgTAll`, `L2.Ker.Base.AlgT`; theorem:
`L2.Ker.{KerEntTied.Adapted, AdaptedTh, AdPl, adCoef, KerEntTied.Hyp}`, `atLin_adCoef_eq_stdSer`; P1:
`KerStd.HostInert.{hostAt_inert, jacobi_of_class, inParamK_eq}`, `KerInert.{IntInert, IntFirst, GenusOneModelExistsLattice,
Rep.CurveDict}` (statements). Paper context read: P7.S4.R01 (definition and conventions of P7.S4), P7.S1.R01, P7.S2
conventions (W1)-(W3), P7.S2.R05, R06, R09, R10 and its ledger, P6.S2.R02, P2.S4.R01d, P2.S1.R06, P2.S5.R05.

## Verdict per unit

### P7.S5.R11 (theorem) with its lemmas L1-L8, proposition P1, remarks R1, LG: **major**

STATEMENT. The conclusion matches the Lean root exactly: `∃ ep be, BeFam D ep be ∧ EvenConditionsInert (ofKer … t.ent ep be
(fun _ _ => -1)) Y` with `be w r := be w`; `BeOK` is printed as OK(...) and `ThetaExpansionAllPlaces` as (eq:TE) (checked
against `logPl`, `backPl`, `beAll`, `orbMap`); the Lean conclusion's extra guard `Even (N i * N (i+1))` is dropped and the
Lean proof indeed ignores it (`intro i hi _ c c'`), so the printed (stronger) form is what is proved. (Alg) = `AlgTAll` and
(Host) = the second hypothesis of the root (p >= 5, inert or signal class) are correct; (Ad) = `AdaptedTh` (BasR, SamePr,
ConjPr -> dualM, Th = atLin adCoef) is correct, and `atLin_adCoef_eq_stdSer` identifies adCoef with (eq:std). Defects of the
statement: hypothesis (Hyp) and the object phi of (C5) (findings 3, 4).

PROOF. The theorem's own proof follows `exists_beFam_evenConditionsInert_of_kerEnt` line by line. L1, L3, L4, L7, L8 follow the
Lean bodies; I redid the computations of L4 (eq:hg, eq:frob, (H1)-(H3), eq:trd2 and the final substitution identity) and of
L3 (S2) and found them correct. Defects: findings 1, 2, 6, 7.

COMPLETENESS. The one unit is present, labelled `res:P7.S5.R11`, origin mark F, Lean line with the first root first; the
lemmas carry labels, origin marks and Lean lines. Ledger: see findings 6, 7.

BUILD (reference): OK, 0 undefined control sequences.

## Findings (as found in the writer's draft)

1. **major, L6 Step 3 (averaging theorem quoted).** The displayed identity has the exponent
   `-\sum_{\iota,m,b} \beta((Z_{s,m,b})_s)`, summing also over iota in {1..n_p/2}. Lean `Formalism.L2.Th1.D.B0` gives
   `thetaZ g U (-1) beMean` with `bSum idM be = \sum_{ab : Fin N0 × Fin N1} …`: the sum is over (m,b) only. The printed
   identity is false (it multiplies the exponent by n_p/2), and Step 4 then silently uses the correct form. Fix: drop iota
   from the sum.

2. **major, L3 (S2) uses L2 without its hypothesis.** L2 is stated for a given Frobenius lift sigma and its "in particular"
   (the norm identity) is deduced from the isometry of sigma; L3 has no sigma, yet cites L2 for that identity. In Lean the
   norm identity `norm_tauEmb_posPl_conj_eq` is sigma-free (`samePrime_step`: Frob_p maps the prime of lambda_{tau_z} to
   itself, `rhoH_posPl_one`). Fix: split L2 into (i) sigma-free: lambda_{tau_{z.1}}(ybar) = lambda_{tau_z}(Frob_p y) and the
   norm identity (proof: Frob_p fixes the prime), (ii) with sigma: sigma(lambda_{tau_z} y) = lambda_{tau_{z.1}}(ybar); L3 cites (i).

3. **major, (C5): phi is undefined.** Curve data and "integral host logarithm" (hence (Host), L5-L7, P1) are defined through
   phi "of the p-adic normalised sigma function in the logarithm coordinate (P7.S2.R10 (c))". P7.S2.R10 has only parts (a),
   (b); its ledger says the curve dictionary is not printed. phi (Lean `phFF`) is nowhere defined in the paper. Fix: define
   phi explicitly from `phFF = -sigS(wpReg(shortW g2 g3)) ∘ (eps lgF) + (s2/2)(eps lgF)^2 - fLog(lU lgF)`, i.e.
   phi(x) = Q(upsilon L(x)) + (s_2/2) upsilon^2 L(x)^2 - log(L(x)/x) with Q'' = wp^reg, Q(0)=Q'(0)=0, wp^reg = x_E(z) - z^{-2}
   (x-coordinate of the formal point exp_E(z) of the curve of P7.S2.R05). Also u_{g2,g3} -> t_{g2,g3} (P7.S2.R05 (b)) and
   [alpha]x := E(alpha L(x)) (Lean `mulS`), which need not be integral a priori.

4. **major, theorem hypothesis (Hyp) is not a precise statement (W2).** It is a paraphrase of `KerRead.Hyp` with undefined
   objects ("the reading", "the ambient datum", "pushed kernel family", "tied to the period lattice", "three relative indices").
   It is used only through L8, and there only through its consequence `GL3Theta.IsKer` (`reading_is_kernel`, Ledger (vi)).
   Fix: state the precise consequence (Hyp*) (finite sum of translates U_{t_k} e^chi with r_k algebraic, integral outside
   S(u,mu), a_k t_k in La with a_k supported in S(u,mu)) as the hypothesis used, prove L8 and the theorem under (Hyp*), and keep
   (Hyp) as the formalization's hypothesis, which implies (Hyp*) by the Ledger. Not repairable here: the unfolding of (Hyp)
   itself (`Seam`, `Amb`, `KerRead`, `LamC`, `AC`, `BC`, `relIdx`, `LatInt`).

5. **major, P1: hypotheses (b), (c) are not precise and (b) cites a non-existent part.** (b) "the curve dictionary of
   P7.S2.R10 (c)": there is no (c); the dictionary (`Rep.CurveDict`) is not stated in the paper (ledger of P7.S2.R10). (c)
   paraphrases `IntFirst` ("formal-group logarithm of the model", "normalised sigma factors") with undefined objects. Fix:
   correct the reference and say explicitly that (b), (c) are statements of the formalization described, not defined, here.
   Not fully repairable here (CurveDict, IntFirst not unfolded).

6. **major, Ledger item (ii) is reconstructible.** `Formalism.L2.Th1.D.trace_dual_exists` (135 lines, dominator size 3) is an
   elementary construction: sigma(zeta) = zeta^p (two distinct (p^{n'}-1)-th roots of unity are at distance 1), x_k =
   sigma^{2k}(zeta), V = (x_k^r) Vandermonde with unit determinant, P = V^{-1} integral, sigma^2 shifts the rows of V hence the
   columns of P, omega_r = zeta^r, omega*_r = P_{r,0}, and (TD) is (PV)_{r'r} = delta. Fix: write the proof in L5 and remove
   item (ii).

7. **minor, Ledger (v) over-claims.** It lists as not reproduced the two identifications of L6 Step 4 and the existence and
   two-sidedness of the inverse of L_ent, which the text does establish (Steps 3, 4: cancellation L∘E, renaming, beta(0)=0,
   inverse of identity-plus-higher-terms). Fix: restrict (v) to the averaging theorem (`B0`).

8. **minor, wrong cross-references.** "P3.S4.R03 (S8)" is cited in (C1) and L2 for prime classes and for
   Frob_p = (eps_q(p), eps_d(p), h_p); (S8) of P3.S4.R03 is the vanishing of gains. Correct: P2.S4.R01d (1), (2), P2.S1.R06
   (iii) (p unramified, gal(Frob_p) = art(p)), P7.S1.R01 (1), (2); L1's (−d/l) = 1 for odd l <= b_s is (F7) of P2.S5.R05; L2's
   "Serre, Local Fields III §5" is (W2) of the conventions of P7.S2.

9. **minor, unjustified assertions.** (C2) "a Frobenius lift is isometric" (needs |breve Q_p^×| = p^Z, (W1) of P7.S2); P1 "a
   Frobenius lift exists (p >= 5)" (P7.S2.R06 (a)).

10. **minor, notation (W6).** K^ur_p for the field called W in P7.S2 and breve Q_p in P7.S4.R01; L_orb for L^Phi of P7.S4.R01
    (8); "all-orbits theta expansion"/OK(...) for "theta expansion over all orbits"/"admissible" of P7.S4.R01 (8); "even inert"
    for "of even type" (P7.S1.R01 (2)); z.e for rho^{(e)}; script E for an index set although P7.S4 uses it for L^{-1}; K
    (= \Kd) as an upper summation limit in (C4); "d = n_p" in L6 Step 3 (d is a fixed letter); "lift object", L_j(kappa) for the
    arithmetic realisation, L_{i,c} of P6.S2.R02. Fix: use breve Q_p, L^Phi, E for L^{-1}; identify the remaining local names
    explicitly with those of P7.S4.R01, P7.S1.R01, P6.S2.R02.

11. **minor, (C3) (S3).** "the duality condition of the formalization at the ramified place" is not a definition. Fix: define
    systems of standard bases only for p of inert or signal class (all that is used), where the Lean clause p = d is void.

12. **minor, "kernel datum" undefined in the theorem.** Fix: state the theorem for the data (K0)-(K2), saying that in the
    formalization they are components of a kernel datum tied to an extra structure.

13. **minor, L5.** "beta_0 satisfies the two cocycle conditions of P7.S4.R01 for F": they are (F1) and (F2), and (F2) involves
    sigma, not F. The (B1) argument re-derives the remark after P7.S4.R01 (cut to one clause); (B4) omits that the coefficients
    lie in breve Q_p (needed for breve Z_p).

14. **minor, L6 wording.** Step 1: "Theta^flat has integral host logarithm" (it is Theta that has it). Step 3: "i.e. g∘L_ent = id"
    while the Lean hypothesis is L_ent(g(Z)) = Z; say "two-sided compositional inverse".

15. **minor, L4 Step 1.** "Y spans M_{N'×N}(E)" asserted without the one-line reason (L, L' are full lattices, so nA L ⊆ L'
    for every A and some integer n ≠ 0).

No blocker: no printed statement is wrong; the main theorem's conclusion and all lemma statements agree with the Lean.

## Repair (done in place, see REVIEW RESPONSES in the evidence file)

All fifteen findings were addressed. Remaining, not repairable within this chunk: the unfolding of the formalization's
reading hypothesis (Hyp) (finding 4: the theorem is now stated and proved under the precise (Hyp*), with (Hyp) => (Hyp*) in
the Ledger) and of the hypotheses (b), (c) of P1 (finding 5: described, not defined; marked as such). Ledger items (i), (iii),
(iv), (v)-averaging, (vi), (vii), (viii) of the draft remain ledger items (renumbered (i)-(vii)).
