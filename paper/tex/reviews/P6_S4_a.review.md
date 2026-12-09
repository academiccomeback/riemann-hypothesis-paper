# Referee report: chunk P6_S4_a (Part VI, Section 4, units P6.S4.R02, P6.S4.R02a, P6.S4.R03, P6.S4.R04)

File refereed: `paper/tex/sections/P6_S4_a.tex` (writer's draft), evidence `P6_S4_a.evidence.md`.
Baseline build (`--name P6_S4_a_ref`): OK, 23 pages, 0 undefined control sequences, 60 undefined references (other chunks), 6 overfull boxes (max 48pt).
All four units are present, in file order (R02, R02a, R03, R04), labelled `res:<id>`, with origin marks and `\Lean` lines.

## STATEMENT AUDIT

| id | first Lean root | verdict | what differed |
|---|---|---|---|
| res:P6.S4.R02.L1 | GlobalTheory.T.surjective_of_adjoint_separates_labelled_parts | DEVIATION | printed adds hypothesis (c) "labelled elements are non-zero" (not in Lean, unused); calls the form on C hermitian (Lean: only sesquilinear with Re<x,x> > 0) |
| res:P6.S4.R02.L2 | GlobalTheory.T.twist_even_surjective_of_representatives | DEVIATION | adds "existence" of discrete series (Lean: only DiscreteSeriesCover); stage definition: admissible signature (sigOK) omitted, factorisation clause wrong ("at the split places of S"; Lean `split`: at every prime off S, for every prime idempotent pair); step: Lean requires every Fock vector pt(phi) fixed by J x J', printed says the vacuum; metric: integrability clause omitted; the number m of steps reuses a fixed letter |
| res:P6.S4.R02.L3 | GlobalTheory.T.testGridCommonData_properties_hold | DEVIATION | "archimedean exponent" used with two normalisations: chi_iota "exponent 2cen" (Lean HChar.HasInf, integer exponent n of (z/|z|)^n) and chi'_kappa "exponent a_kappa = -cen" (Lean HasInfExp a: (z/|z|)^{2a}); under one reading the printed a_kappa is off by a factor 2 |
| res:P6.S4.R02.L4 | GlobalTheory.T.testGridStageLatticesProperties_proof | DEVIATION | Lean `IsCoreLat`: frameLat = (AAbar * AA^{-1})^i Lambda_i with AA = D.host.AA (host ideal c_K O_E b^{-1}); printed (a abar^{-1})^iota Lambda_iota with a called "stair ideal": inverted and the wrong ideal; printed requires (Gap) and gap constant 1, Lean `StageOK` is under `All` (only OffQ, L at mu0, row conditions, any constants) |
| res:P6.S4.R02.L5 | GlobalTheory.T.core_chain_composites_exist_lift_combinations | EXACT | after discharging the Lean hypotheses DepFixed (by GlobalTheory.T.dependence_fixed) and CoreModels (existence clause of A.6.1, via ThetaLocalInputs.discreteSeriesUpqExists); (C7) misquoted as "spanned by" (Lean: contained in the span) |
| res:P6.S4.R02.L6 | GlobalTheory.T.definiteTopSpace_columnValues | DEVIATION | special case: printed "in the situation of L3" (Gap, gap constant 1); Lean `TopCols` is under `All` |
| res:P6.S4.R02 | GlobalTheory.T.twist_core_surjective | EXACT | hypotheses, quantifiers (point with OffQ and Sizes, L at mu0, sc with cGap = 1, G, W, M with IsRow, v, MP with cart = W.cart(core 0), y in CoreForms, x in KF) and conclusion (span of Reach) match; ThetaLocalInputs replaced by its only used field (PROOF-READ: separating_family_has_models uses h.discreteSeriesUpqExists only). But the data paragraph misdescribes the modulus (Lean `Places.modul` = prod_{v in S0} w(v)^{depth v}, depth 2 on S1 and depth0(c_dep,b) at v0; the stair ideals are built from it, not conversely), leaves S_1 undefined, and grid/Weil/volume data have no defining unit |
| res:P6.S4.R02a.L1 | GlobalTheory.T.exists_siegelFamily_cyclotomicAway_odd_level | EXACT | (SFam: smooth rel. dim g(g+1)/2, quasi-projective, universal principal datum, rep over reduced S with dense generic fibre, inj over local rings); letter o (fixed) used for the base ring |
| res:P6.S4.R02a.L2 | GlobalTheory.T.minimalSiegelCompactification_exists | DEVIATION | W_8 is an integral 8x8 matrix with W+W^T positive definite of determinant 1 (IsE8), not "an even unimodular Gram matrix"; ThetaInt only for points of X lying over generic points of X (printed: any point); omitted pi z = s' spMap(beta) and Z noetherian |
| res:P6.S4.R02a.L3 | GlobalTheory.T.normalisedBlowup_ampleDivisor_compactification | DEVIATION | inherits the ThetaInt wording of L2 in its hypothesis; otherwise PoinSt matches (d >= 1, J off i(X), ValOn, IsNormBl, projective, j, B = J O_S, ample twist for k >= k0); letter k (fixed) used |
| res:P6.S4.R02a | GlobalTheory.SW.level_theta_span | WRONG | the printed Proposition (conjunction of the three moduli lemmas) is not the statement of its first Lean root, which is the hermitian theta-span theorem (bounded forms of a level lie in the span of theta series of row-highest harmonics, 4[E:Q]r+4 <= n); blueprint root misassignment, flagged by the writer |
| res:P6.S4.R03.L1 | GlobalTheory.AdSpan.mem_range_of_value | EXACT | |
| res:P6.S4.R03.L2 | GlobalTheory.AdSpan.eq_zero_of_value | EXACT | (ipM = constant of IsMultIP, 0 if none) |
| res:P6.S4.R03.L3 | GlobalTheory.IoExtremal.ioExt | EXACT | hypotheses Is mu0, IsFam, IsModels, IsThP; conclusion IoExt (extremal unit lowest-weight vectors, w0 of norm one, io = Delta). The family laws (8 fields of IsFam) are not unfolded in the text |
| res:P6.S4.R03.L4 | GlobalTheory.T.thetaSeries_eq_thetaLift_definiteGroup_form | DEVIATION | special case: printed assumes the family laws (hypotheses of L3); Lean needs only Is mu0, IsModels, IsThP |
| res:P6.S4.R03.L5 | GlobalTheory.AdSpan.value_mem_span | DEVIATION | special case: printed assumes the family laws and norm(w0) = 1; Lean needs neither |
| res:P6.S4.R03 | GlobalTheory.AdSpan.range_thF | EXACT | (SizeOK: 8fr+4 <= nV = r+t; j = i+1, Wc i = W(i+1) STATEMENT-READ; sigma_0 = sg0 = embedding at v0); real datum parameter K_s omitted from the description |
| res:P6.S4.R04.L1 | GlobalTheory.T.exists_sum_hyperbolicPlanes_orthogonal_wittDecomposition | DEVIATION | admissible signatures of H and B (SigOK H, SigOK B) omitted from the conclusion |
| res:P6.S4.R04.L2 | GlobalTheory.T.exists_vacuumVector_principalCongruenceSupport | DEVIATION | special case: Lean is for arbitrary A, H with Cartan involutions s_A, s_H; printed for A definite with frame and H of L1 |
| res:P6.S4.R04.L3 | GlobalTheory.T.boxProducts_orthogonalSum_target_cartan_fock | DEVIATION | printed asserts s_B = s_W + s_H and L_B = L_W + L_H; Lean only asserts existence of a Cartan involution s_B and a self-dual L_B with the Fock and sphericity transfer |
| res:P6.S4.R04.L4 | GlobalTheory.T.doubling_integrals_vanish_of_all_lifts_vanish | EXACT | (Kills: dblInt with mu = chi_W^{-1}, f = conj u, i.e. integrand theta F(g1) conj F(g2) chi_W(det g2)) |
| res:P6.S4.R04.L5 | PositivityTheory.Rg.Rsw.Kplug.res_killed' | EXACT | (ResidueVanishing; SiegelEisensteinContinuation inside the doubling hypothesis) |
| res:P6.S4.R04.L6 | GlobalTheory.Core.Rk.Exh.zeta_eq_integral_integrand_nc | DEVIATION | clause "Z has a meromorphic extension at every point" is in neither root; "doubling pair" (Lean `Pair`) undefined in the paper; residue clause is the second root zeta_integral_eisenstein_residue (fine) |
| res:P6.S4.R04.L7 | GlobalTheory.T.levelPlaces_integral_nonzero_constant | DEVIATION | special case: Lean takes any non-zero theta function f for (A,H) fixed by K(Z) and U(A)_inf with the support property, and needs only u in A0 right K(Z)-invariant; printed takes phi_H of L2 and F with (Fo) |
| res:P6.S4.R04 | GlobalTheory.T.downNe_of_eulerRight_doubling | DEVIATION | DownNe matches (Defin, SigOK W, rk W > 0, rk A = rk W + t, eta~, Weil datum, Places, Haar, Form, Occ => not NoLift); but the doubling hypothesis is printed with its second clause only for definite V (Lean DM: every V of admissible signature with a Cartan frame), and the statement uses beta for the frame and for the entries of c(w) in (Fo), and Z for the set of places and for the zeta integral |

## PER-UNIT VERDICTS

### P6.S4.R02 (Origin F): major
Evidence: PROOF-READ twist_core_surjective_of_local_components, coreOnto_of_chain (the Theorem's proof follows it line by line), even_surjective_of_representatives, ontoAll_of, chainUp_of, thetaChain_upward_induction_fixed_metric, ip_unique, chainEx (L5), surjective_of_adjoint_separates (L1; the referee read it: same route as the printed proof via exists_sum_pairwise_unrelated), comOK (L3), stageOK (L4); STATEMENT-READ OffQOfSizeRows.lean, IsCoreLat.lean, ChainParSucc.lean, GridData/Places/Chars/Vertices, Unf.Vol (has mu, F, haar, fund), Consts (cGap, cDep, b), depth0, S1, HasInfExp, HChar.HasInf, IsWeilDatumO, ResEta, OffS, IsPrimeIdem, Lift.IsIo, Lift.IsSchur, pairVec/CoefA.ext, Cols/AdForms.
Findings and fixes:
1. (major) L4(a): lattice wrong. Fix: Lambda(rho) = (abar a^{-1})^iota Lambda_iota with a := c_K O_E b^{-1} the host ideal (Lean D.host.AA).
2. (major) Data: modulus misdescribed; S_1 undefined. Fix: m = prod_{v in S0} P_{w(v)}^{d(v)}, d = 2 on S_1 (places dividing g0 g1 p_de p'_de), d(v0) = floor(size/log q0)+1 depending on the constants (c_dep, b); stair ideals a mbar^{-1}, abar m^{-1}.
3. (major) Exponent normalisation inconsistent. Fix: define "archimedean exponent a" once ((z/|z|)^{2a}); chi_iota has exponent cen(tau, iota).
4. (major) L3: the Ledger item (4) "distinctness etc. not reproduced" is unjustified: comOK is a 50-line proof. Fix: write the proof (parity via the Weil datum of the core pair and the even rank of P_{kappa+1}; exponents; unramifiedness; distinctness from mid(i) - mid(j) = (j - i) gap with gap >= 1).
5. (major) Stage definition: factorisation clause wrong. Fix: at every prime of E not above S, for every prime idempotent pair (e,f), J is the product of its elements supported in f and in 1-f.
6. (minor) L2/stage/step/metric: add admissible signature; Fock vectors fixed by J x J'; metric integrability; drop "existence" from L2's hypotheses; rename the number of steps to sans-serif m.
7. (minor) L1: drop (c); form on C sesquilinear with Re<x,x> > 0; relabel and adjust L2's conclusion.
8. (minor) L4, L6 hold in the general situation (no Gap, any constants); state them so and define c(W) as data before L3.
9. (minor) L5: (C7) is an inclusion into the span; say that the existence clause of A.6.1 is used.
10. (minor) L^S is used in L2 before it is defined (in the R04 data); move the definition to the section conventions. Placeholder "psi(.)" in the conventions: remove.
11. (major, not fully repairable here) Grid, Weil and volume data have no defining unit in the paper; the statement fixes them through the listed components only (writer's Ledger). Editors.
Proof check: L1 proof correct (redone: class partial sums are labelled or 0, adjoint vectors sum to an isotropic vector, linear independence). L2 induction and conclusion correct against Lean. L5 induction correct against chainEx (exchange step: thetaKO(p.om)(g,h)(pt P) = thetaKO(om_core)(h^-, g)(exch pt P) via Exch and adjO 0 = 0). Theorem proof correct against coreOnto_of_chain.

### P6.S4.R02a (Origin R): major
Evidence: STATEMENT-READ SFam, cycAway, MinSt5, MinAt5, IsThetaCompact, ThetaInt, SharpOver, IsE8, PoinSt, ValOn, IsNormBl, Trait, level_theta_span (statement and wrapper proof).
Findings and fixes:
12. (major) Proposition's first root is level_theta_span, which it does not state. Fix (in place): put a moduli root first on the Proposition's Lean line, keep level_theta_span on the line with the Ledger explanation; editors to move the root (to P6.S4.R03 or a unit of its own).
13. (minor) Letters o (o_{n0}, o'), n (title) and k (L3) have fixed meanings. Fix: R_{n0}, R', n_0, sans-serif k.
14. (minor) L2: W_8 wording, generic-point clause of the theta integrality, structure-map compatibility. Fix wording.
15. (minor) W4: theorem numbers in Mumford GIT and Faltings-Chai "to be verified" (RefCheck pending). Not repairable without the literature.
Proof check: reductions to Mumford and Faltings-Chai are plausible; incompleteness at the theta-integrality clause is declared in the Ledger (correct; cannot be closed from the Lean).

### P6.S4.R03 (Origin F): minor (one major on the hypothesis "is a family")
Evidence: PROOF-READ range_thF, mem_range_of_value, eq_zero_of_value; STATEMENT-READ ioExt, IoExt, ExtremalVectorPairsToDelta, thetaSeries_eq_thetaLift_definiteGroup_form (and its proof exists_thF_eq_thetaKO, 168-211, read by the referee), value_mem_span, SizeOK, nV, Wc/Vc, sg0, IsModels.models_HW (HMod.Is: e injective, range = Wall, <x,y> = ipAt = prod dim K-types times ipM), models_vpos, IsFam (8 fields), IsMultIP/ipM.
Findings and fixes:
16. (minor) L4, L5 stated with the family laws (and norm(w0) = 1 in L5) that Lean does not need. Fix hypotheses.
17. (minor) W7: Lean names in the proof of L5. Fix: move to the Ledger.
18. (major, partly repairable) the hypothesis "R is a family" is not stated (family laws not unfolded); K_s omitted. Fix: list the eight family laws in words (the tie law remains a named condition) and add K_s; editors to supply a defining unit.
19. (minor) L4's Ledger: the construction is short and reconstructable (trace form supported on the double coset of h). Fix: describe it in the proof, keep the unfolding identity in the Ledger.
Proof check: Theorem from L1-L5 correct (redone); L1, L2 correct.

### P6.S4.R04 (Origin R as tagged; proof follows the formalization): major
Evidence: PROOF-READ downNe_of_core (the Steps follow it), exists_hypSum_orthDec_hypDec (Lean's H has Gram diag(1,-1), s_H = Gram; printed uses the hyperbolic Gram, equally valid); STATEMENT-READ DownNe, Defin, Places, Form, Occ, NoLift, Kills, up, wcoef, rcoef, integrand, EulerRight, Pair, HidaSetting, DM, SimplePole/Hyp/Concl/HasSimplePole, liftFam, twist, segFam, LSTw, eulerFac (= prod (1 - b x)^{-1}), npow, dSfun, dv (= prod_{i<a} L_v(2s+a-i, eta^{b+i})), IsEtaTilde, IsCartanInv, SigOK, CoeffAt, IsExtAt, IsMerExt, IsRightDomain (not required open), the statements of the eight lemma roots.
Findings and fixes:
20. (major) L3 asserts specific s_B, L_B. Fix: existential.
21. (major) L6: unsupported clause; "doubling pair" undefined. Fix: delete the clause, define doubling pair (Lean Pair) in the hypotheses paragraph.
22. (major) Letter clashes in the statement and proof: beta (frame / entries of c(w)), Z (places / zeta integral). Fix: entries lambda, zeta integral calligraphic Z.
23. (major) Doubling hypothesis printed only for definite V in its second clause. Fix: state Lean's DM (every V of admissible signature with a Cartan frame).
24. (minor) L2, L7 special cases. Fix: L2 general (A, H, s_A, s_H), real-place invariance under the extra hypotheses; L7 for any phi_H with the properties of L2 and F in A0 right K(Z)-invariant.
25. (minor) L1: add the admissible signatures of H and B.
26. (minor) Right domains: Lean's notion is not required to be open; adapt the definition and the uniqueness argument (union of discs along the ray).
27. (minor) W7: Lean names in the proofs of L4, L7; the product identity of L4 is a theorem of the formalization (not an Appendix A statement) and is missing from the Ledger. Fix.
28. (minor) Fixed letter n in the proof of L5. Fix: rk A.
29. (minor) The measure dg on [U(A)] in the downward lift is not specified. Fix: the quotient measure of mu_A.
30. (minor) Ledger says the Euler factor closed form was read only at name level and the normalising factor was inferred; both are readable (eulerFac, dSfun/dv). Fix Ledger.
Proof check: Steps 1-5 follow downNe_of_core; Step 5 redone: d^Z holomorphic non-zero for Re s > 0 (Re(2s + rk A - l) > 1 for l < rk A); Y = Lambda(s+1/2) C / d^Z(s) meromorphic on Re s > rk W/2, equal to Z for Re s > rk A + 1, (s - t/2) Y(s) -> rho C / d^Z(t/2) != 0. L1, L7 correct. L4 correct modulo the two density statements (Ledger).

## RULES W1-W12, DENSITY
W3: the Ledger remarks are honest; one Ledger item (R02.L3) was reconstructable and is now proved; R02.L4(a) and R03.L4 now carry outlines. W6: letters o, n, k, m reused (fixed). W7: Lean names in three proofs (fixed). W4: R02a theorem numbers unverified (open). Density: research-paper level; no textbook re-derivation to cut (the Laurent-uniqueness paragraph is short and needed).

## BUILD
Baseline as above. After repair (`--name P6_S4_a`): OK, 26 pages, 0 undefined control sequences, 61 undefined references (other chunks only), 5 overfull boxes (max 48pt). Repairs are listed one per finding in the REVIEW RESPONSES section of the evidence file. Not repaired: findings 11 and 18 (defining units for grid/Weil/volume data and for real data; editors), 12 (blueprint root order; in-text line reordered, blueprint to be corrected), 15 (theorem numbers in Mumford and Faltings-Chai).
