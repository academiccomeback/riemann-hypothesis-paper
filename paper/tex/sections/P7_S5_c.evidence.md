# Evidence for P7_S5_c (unit P7.S5.R11 and its lemmas)

Output: `E:/Riemann Hypothesis/paper/tex/sections/P7_S5_c.tex`. Labels: `res:P7.S5.R11.L1` ... `res:P7.S5.R11.L8`,
`res:P7.S5.R11` (theorem), `res:P7.S5.R11.R1` (remark, scope), `res:P7.S5.R11.P1` (proposition, HostAt), `res:P7.S5.R11.LG` (Ledger).

## Split (W9) -- lemma list delivered

The tracing queue named `GlobalTheory.KerStd.hyp_of_stdBases` (56) and
`GlobalTheory.KerStd.IntegralSeriesSubstitution.orbitIdentity_all_of_integralClass_hostLog` (12). After reading the proof of the
first root the real lemmas are:

| label | content | Lean root |
|---|---|---|
| L1 | orbit parity: inert/signal => p>=5; signal or even inert => n_p even >= 2 | `Formalism.MainNotions.DIV.Inh.orbit_admissible_of_split_bound` |
| L2 | Frobenius lift on p-adic embeddings: sigma(lambda_{tau_z}(y)) = lambda_{tau_{z.1}}(conj y) | `GlobalTheory.KerStd.exists_kur_frob_tauEmb_posPl` |
| L3 | standard bases from adapted (BasR + ConjPr) matrices | `GlobalTheory.KerStd.stdBases_of_basR` |
| L4 | hyperbolic coordinates for standard series (tracing-queue item 1) | `GlobalTheory.KerStd.hyp_of_stdBases` |
| L5 | local data (beta_0, omega, omega*, zeta) and (B1)-(B4) for standard Gaussians | `GlobalTheory.KerStd.BeData.exists_of_curveData`, `GlobalTheory.KerStd.bHyps_of_beStd` |
| L6 | theta expansion from integral host logarithm (tracing-queue item 2) | `GlobalTheory.KerStd.IntegralSeriesSubstitution.orbitIdentity_all_of_integralClass_hostLog` |
| L7 | local integrality theorem (core) | `GlobalTheory.KerStd.normalisedFamily_standardBases_integrality` |
| L8 | kernel entries are p-combinations | `GlobalTheory.Ggeo.KerComb.comb_of_tied` |
| Thm | the unit | `GlobalTheory.T.admissibleKernelSeries_inertPrime_nonConjugateFrobenius` |
| P1 | HostAt at signal/inert primes from P7.S2.R10 (b),(c) and IntInert | `GlobalTheory.KerStd.HostInert.hostAt_inert` |

Editors: these lemmas are NOT in the results files; the order check should be re-run. L3, L8, L5(bHyps), the identity
`atLin_adCoef_eq_stdSer` and L1 are shared with later users (`GlobalTheory.Ggeo.frobeniusConjugation_conditions_adaptedKernelDatum_alt`
= P7.S5.R13, `thetaKernelShapeAtD_ofKer_of_hyp_adapted`, `kernelDatum_entries_integral_away_from_d`,
`Formalism.MainNotions.Pk.sum_over_primes_service`); P7.S5.R11 is the first of them in file order, so the later units may cite these labels.

## Root check

First root `GlobalTheory.T.admissibleKernelSeries_inertPrime_nonConjugateFrobenius` (statement and one-line proof READ): it is a
wrapper of `GlobalTheory.KerStd.exists_beFam_evenConditionsInert_of_kerEnt` (PROOF-READ, lines 24-66). It is the statement of the unit.
The statement is CONDITIONAL: hypotheses `Formalism.L2.KerInert.AlgTAll` and "HostAt at every p>=5 of inert or signal class". The
sketch lists these as "Inputs", consistent.

## STATEMENT PASS (Ready C)

Unfolded (all STATEMENT-READ unless marked):
- `KerEntTied` (structure, 45 fields): only cc, delta, B, chi (+ cc_ok, delta_ok, chi_ok), O (lift objects: lat, Th, S via O_S), rd,
  seam, X (only through Hyp and comb_of_tied), ent (lam w, Th) enter. Printed as (K0)-(K2). Remaining fields (idl, Pr, Ch, sel, tup,
  idx, glob, kf, served, ...) do not enter the statement or proof (checked against the proof body).
- `KerEntTied.Hyp` = for all u mu i<m, `KerRead.Hyp` (FirstKernelLawReading.lean:114-124): scalar = inverse area of the period lattice;
  `SNum S0 r.lev`; for all classes: push of the ambient kernel family = e (`B.eNat chi`), `LatTie`, `LatInt`, three `relIdx` /= 0,
  `IntOff S0` of the reading coefficients. Printed in words as (Hyp). Not unfolded further (LatTie, LatInt, relIdx, AC, BC, LamC, IntOff
  are described, not defined); Hyp is used only through L8.
- `KerEntTied.Adapted` = `AdaptedTh t.ent t.O` (AdaptedEnt.lean:45-51) unfolded: BasR at each tau (GL3Columns.lean:521-527), SamePr,
  ConjPr -> dualM, and Th = atLin(adCoef ...)(pSer Th). Printed as (Ad); adCoef substitution identified with formula (eq std) by
  `GlobalTheory.atLin_adCoef_eq_stdSer` (PROOF-READ: unfold, split_ifs).
- `AdPl` = class inertClass or signal or ramD (READ).
- `LevelFree`/`LevFree` (Iff.rfl): p_w /= T_u, p_w not in {g0,g1}, p_w not in Qp(mu) (READ); Qp(mu) described via `Q_rec`.
- `BeFam` (BeData.lean:29-35), `BeStd`, `BeData`, `beOf` (READ); `EvenConditionsInert` (OrbitPlaces.lean:303-308), `ofKer`
  (1356-1366: Th := Ek.Th, ep, be, sg; nu data unused), `BeOK` (181-185), `ThetaExpansionAllPlaces` (186-191), `beAll`, `logPl`
  (133-135), `orbMap`, `IsReps`, `OrbOK` (READ). Printed in (C6) and the conclusion.
- `HostAt`, `CurveData`, `HostLog`, `thOrth` (ExistsConstantCoeffOne.lean, READ in full). Printed in (C5). `thetaS`, `phFF`,
  `NormRel`, `UnrOK`, `IsLawOfLog`, `cob`, `lgF`, `at1`, `Integral`, `mvExp`, `Simeq` READ; phFF described as "the p-adic normalised
  sigma series in the logarithm coordinate" with reference to P7.S2.R10(c) (its formula -sigS(wpReg(shortW)) o (eps lgF) + (s2/2)(eps
  lgF)^2 - fLog(lU lgF) READ but not reprinted).
- `admitted`, `YYl`, `homL`, `hYY`, `LocBasis`, `Orthonormal`, `LocBasisW`, `IsComb`, `TorsPrime`, `EqAt`, `pSer`, `lamC`,
  `tauEmb`, `embT`, `chgB`, `atLin`, `stdSer`, `StdBases` (READ). `Host.AA0 = (H.𝔟)^{-1}` (DataHost.lean:153, READ); 𝔟 described by
  its host axiom 𝔟_spec. `DualB` (p = d clause of StdBases) NOT unfolded: vacuous at inert/signal primes (printed as "plays no role").
- `AlgTAll`, `Base.AlgT` (READ), printed as (Alg). `IsChi`, `IsCurveIdeal`, `IsDiscriminantTwelfthRootOfIdealLattice` READ; printed by
  reference to P6.S2.R03.
- Prime classes: `primeClass` (DataHost.lean:33-38) READ: small -> ram2, q -> ramQ, d -> ramD, (-d/p)=1 -> splitK, psAt p = 1 -> signal,
  else inertClass. `IsResidueClassZero` = inert class (NOT "h_p = 0"; the Lean name is misleading), `HEv` = ord(h_p) even, `nP`,
  `posPl`, `partner`, `tauPl` READ.

Disagreements sketch vs Lean:
- Sketch says "units eps_w and Gaussians beta_{w,r}": Lean gives one Gaussian per place w, the same for all representatives r
  (`fun w _ => be w`). Printed as beta_w.
- Lean root `Formalism.D5.signal` is outside the cone and is not the class used; the class used is `PrimeClass.signal` via
  `Formalism.MainNotions.G.IsSg`. Removed from the Lean line, replaced by IsSg, IsResidueClassZero, HEv.
- The Lean conclusion requires the expansion only for j with N(j)N(j+1) even; all N(j) are even (k even, t odd), noted in Remark R1.
- The note's "notions introduced later" (P11.S1.R01, P11.S1.R08, P7.S7.R01) are bundling only (Extra, DivX, ...); no forward reference is
  printed: the kernel datum is described by the components that enter.

## Per lemma: declarations read

L1: `orbit_admissible_of_split_bound`, `orbOK_of_class`, `five_le_of_class`, `five_le_of_prime_not_small_not_split`, `orbOK_iff`,
`even_add_order_two_le`, `HEv.ne_zero` -- PROOF-READ. Host fields `split_small`, `tower_dvd` STATEMENT-READ.

L2: `exists_kur_frob_tauEmb_posPl` PROOF-READ; `exists_aut_of_embeddings`, `host_image_mem_Kur_complex` PROOF-READ (top level);
`GlobalTheory.HostKur.host_image_mem_Kur` STATEMENT-READ (replaced by the standard fact "unramified completion generated by a root of unity
of order prime to p", Serre, Local Fields III.5); `exists_frob_step`, `rhoH_posPl_one` STATEMENT-READ (the identity
tau_z o Frob = tau_{z.1} o conj is printed with a verification from the group description; INFERRED from the definitions of posPl and
of Frobenius, consistent with rhoH_posPl_one); `exists_ringHom_rhoK`, `sigma_rhoK`, `norm_sigma_eq` PROOF-READ.

L3: `stdBases_of_basR`, `locBasis_of`, `exists_intBasis`, `span_top`, `dualM_left`, `int_sum` PROOF-READ; `exists_common_denom`,
`exists_tauHom`, `norm_tauEmb_posPl_conj_eq`, `partnerPlace_involutive_norm_conj_eq` STATEMENT-READ (common denominators: standard
localisation fact, printed in one sentence).

L4: `hyp_of_stdBases` PROOF-READ (assembly). `frob_moves_coords` PROOF-READ; `hK_gK_dual` PROOF-READ; `fOf_isotropic` PROOF-READ (via
`sum_sigma_comb_mul_comb`, STATEMENT-READ); `fOf_fOf'_dual` PROOF-READ (first 80 lines); `norm_hK_le_one` PROOF-READ (top; uses
`UnitaryMat.intIn_of_locBasis` and `norm_padicEmbedding_le_one_of_mem_inverseHalfDifferent`, STATEMENT-READ); `linForm_hypZ` PROOF-READ
(top; uses `hypZ_fOf`, STATEMENT-READ); `trDual_expand` STATEMENT-READ (my own square-matrix proof printed; Lean: `TrDualExpand.sum_eq_ite`);
`fOf_integral_sigma_sq`, `lamB_sum_gK`, `stdSer_scaled_eq_thOrth` STATEMENT-READ, proofs written by me (direct computations);
`lamONB_of_cols`, `rank_of_locBasis`, `cols_of_trace`, `trace_tau_sum` STATEMENT-READ (Step 1 written by me: square matrix argument).
Route: the printed Step 1 proves |I| = |Phi| N N' by "a p-local basis is a K-basis"; Lean uses `rank_of_locBasis` from the self-dual
lattice properties (equivalent).

L5: `BeData.exists_of_curveData` PROOF-READ; `bHyps_of_beStd` PROOF-READ; `kur_sub_wfrac`, `b2_of_subst_torus_eq`,
`b3_of_noLowBidegree`, `b4_of_coeff_subst_letterLog` PROOF-READ. `FAux.ffs`, `first_level_on_curve`, `kurRoots`, `trDualExists`,
`biextension_hypotheses_of_level_one` STATEMENT-READ (Ledger i-iii; kurRoots replaced by the definition of K^ur).

L6: `orbitIdentity_all_of_integralClass_hostLog` PROOF-READ (all 120 lines); `orb_bijective`, `integral_subst_X_of_injective`,
`sumE_reindex`, `subst_entLog_orb` PROOF-READ. `HypShape_of`/`HypShape` (statement READ), `CalcC_proof`, `Formalism.L2.Th1.D.b0`/`B0`
(statement READ), `inHyp`, `hypCoord`, `flin`, `xOfZ`, `thetaInZ`, `thetaZ`, `sumE`, `entLog` (READ), `generalized_log_inverse`,
`logarithm_weight_comparison`, `orbitPlaces_thetaSeries_subst_orbMap_eq`, `expFactor_allOrbits_eq_prod_orbits` STATEMENT-READ (Ledger iv-v).
The printed Step 3 paraphrases B0 with j = identity; INFERRED: expF = compositional inverse of lgF (from `subst_linv_l` usage).

L7: `normalisedFamily_standardBases_integrality` PROOF-READ.

L8: `comb_of_tied` PROOF-READ; `first_kernel_law_reading`, `kernel_combination_form` PROOF-READ; `transcendence_algebraic_eigen`
PROOF-READ (top: smoothness from `B.thMoved_mem`); `reading_is_kernel` PROOF-READ (top); `theta_coset_kernel` (dom 15),
`kernel_comparison_holds` STATEMENT-READ only (Ledger vi). `D.R.k_even`, `D.R.t_odd` STATEMENT-READ.

Theorem: `exists_beFam_evenConditionsInert_of_kerEnt` PROOF-READ; `standard_series_b_conditions_large_prime` = `bHyps_of_beStd`;
`isStandardBasesLatticeAtPlace_of_adapted_bases` = `stdBases_of_basR`; `atLin_adaptedCoef_eq_standardSeries` = `atLin_adCoef_eq_stdSer`
(PROOF-READ).

P1: `hostAt_inert` PROOF-READ (top), `jacobi_of_class` PROOF-READ; `GenusOneModelExistsLattice`, `CurveDict`, `IntInert`, `IntFirst`
STATEMENT-READ (definitions read); `fieldDataCM`, `orthBasisExists_of` (top read), `global_orthonormal_basis_four`,
`weakApprox_of_approx_and_separation`, `inParamK_eq` STATEMENT-READ. `kernels_integral_inert` (dom 900),
`integral_inert_of_approx_basis` (853), `integral_inert_of_weakApprox` (632): top lines READ only (Ledger viii). The printed hypothesis (c)
paraphrases IntFirst (atLog of a combination times ePh integral) in words.

## Results used that are not in the unit's deps

- P6.S2.R03 (kernels, La, U_t, Taylor coefficients, IsComb-type data): used throughout (C4), (Alg), L8. Not in deps (deps has P6.S2.R06b).
- P7.S5.R05 cited in Remark R1 only (consumer side), not used in a proof.
- P7.S3.R03 ((c) the relation simeq) and P7.S3.R05 (Lubin-Tate logarithm) are in deps.

## Ledger entries (Remark res:P7.S5.R11.LG)

(i) `Formalism.L2.Th1.D.FAux.ffs`, `Formalism.L2.Th1.D.first_level_on_curve` (dom 38): cocycle conditions F1, F2 for cob F phi.
(ii) `Formalism.L2.Th1.D.trDualExists`: existence of trace-dual families.
(iii) `Formalism.L2.Th1.D.biextension_hypotheses_of_level_one`: torus invariance, no low bidegree, coboundary integrality of beMean.
(iv) `Formalism.L2.Th1.Top.HypShape_of` + `CalcC_proof`: Gauss model theorem.
(v) `Formalism.L2.Th1.D.b0`, `GlobalTheory.T.orbitPlaces_thetaSeries_subst_orbMap_eq`, `GlobalTheory.T.expFactor_allOrbits_eq_prod_orbits`,
    `Formalism.DworkPowerSeriesWeights.generalized_log_inverse`, `logarithm_weight_comparison`: averaging and identifications.
(vi) `Formalism.L2.Ker.reading_is_kernel` / `theta_coset_kernel` / `kernel_comparison_holds`: the kernel identity.
(vii) `Formalism.L2.KerInert.orthBasisExists_of`, `global_orthonormal_basis_four`, `weakApprox_of_approx_and_separation`,
    `GlobalTheory.KerStd.HostInert.inParamK_eq`: orthonormal local bases; dictionary translation.
(viii) `Formalism.L2.KerInert.kernels_integral_inert` (about 900 declarations): proof of IntInert not reproduced.

Honest status: the theorem's own proof and the proofs of L1-L4, L7 and the assembly parts of L5, L6, L8, P1 follow the Lean bodies; the
eight ledger items are established in Lean but not reproduced. The unit is therefore NOT finished in the sense of W5 (items i-viii).

## Page count

Harness: `OK P7_S5_c pages=15`, 0 undefined control sequences, 4 overfull boxes > 10pt (max 28pt, long Lean names).

## REVIEW RESPONSES

Referee pass (report `paper/tex/reviews/P7_S5_c.review.md`); one line per finding, numbering as in the report.

1. (major, L6 Step 3, spurious sum over iota) FIXED: exponent is now -sum_{m,b} beta((Z_{s,m,b})_s), with a sentence that the sum runs over (m,b) only (Lean `L2.Th1.D.B0`, `DworkPowerSeriesWeights.bSum`, PROOF-READ/STATEMENT-READ).
2. (major, L3 uses L2's sigma-dependent norm identity) FIXED: L2 split into (i) sigma-free (tau_{z.1}(ybar) = tau_z(Frob_p y) from the group description, norm identity because Frob_p fixes the prime of lambda_{tau_z}; Lean `samePrime_step`, `rhoH_posPl_one`, `plGG_posPl_one`, `norm_tauEmb_posPl_conj_eq`) and (ii) with sigma; L3 (S2) cites (i), L4 cites (i) and (ii).
3. (major, phi undefined, reference to non-existent P7.S2.R10 (c)) FIXED: (C5) now defines phi(x) = Q(upsilon L(x)) + (s2/2) upsilon^2 L(x)^2 - log(L(x)/x), Q'' = x(exp(z)) - z^{-2}, Q in z^2[[z]] (from `phFF`, `sigS`, `prim`, `wpReg`, `wpL`, `xZ`, `fLog`, `lU`, all READ); [alpha]x := E(alpha L(x)) (`mulS`); u_{g2,g3} replaced by t_{g2,g3} of P7.S2.R05 (b) (`uSer`, `wpNum`, `wpDen` READ).
4. (major, (Hyp) imprecise) FIXED AS FAR AS POSSIBLE: the theorem and L8 are now stated and proved under the precise (Hyp*) (= `GL3Theta.IsKer` for every (u,mu,j,kappa,kappa'), the only form in which the hypothesis enters: `comb_of_tied` -> `first_kernel_law_reading` -> `kernel_combination_form`, PROOF-READ); the formalization's (Hyp) (`KerRead.Hyp`, unfolded field by field from FirstKernelLawReading.lean:114-124) is described in Remark R1 (d), and (Hyp) => (Hyp*) is Ledger item (v). NOT REPAIRED: a definition of (Hyp) itself (reading, seam, ambient datum, LamC/AC/BC, relIdx) in the paper.
5. (major, P1 hypotheses) PARTLY FIXED: reference corrected to the ledger remark of P7.S2.R10, item (1); (b) now says what the dictionary provides (curve data for every Frobenius lift, the unit c, the dictionary identity); (b), (c) are marked "described here, not defined". NOT REPAIRED: unfolding of `Rep.CurveDict` and `IntFirst`.
6. (major, Ledger (ii) reconstructible) FIXED: the existence of trace-dual families is now proved in L5 (Teichmueller: sigma(zeta) = zeta^p; Vandermonde V in x_i = sigma^{2(i-1)} zeta with unit determinant; omega_iota = zeta^{iota-1}, omega*_iota = (V^{-1})_{iota,1}; sigma^2 shifts columns of V^{-1}; (TD) = (V^{-1}V) = 1), following `Formalism.L2.Th1.D.trace_dual_exists` (PROOF-READ, lines 63-198); ledger item removed and the ledger renumbered (i)-(vii).
7. (minor, Ledger (v) over-claims) FIXED: averaging item (now (iv)) restricted to `B0`/`b0`; the Step 4 identifications and the inverse of L_ent are stated to be shown in the text.
8. (minor, wrong cross-references) FIXED: P3.S4.R03 (S8) replaced by P2.S4.R01d (1), (2), P2.S1.R06 (iii), P7.S1.R01 (1), (2); (F7) of P2.S5.R05 in L1; (W2) of the P7.S2 conventions instead of Serre in L2.
9. (minor, unjustified assertions) FIXED: isometry of a Frobenius lift proved in (C2) from |breve Q_p^x| = p^Z ((W1)); existence of a Frobenius lift cited to P7.S2.R06 (a) in (C2) and P1.
10. (minor, notation) FIXED: K^ur_p -> breve Q_p (P7.S4 conventions; = W of P7.S2); L_orb -> L^Phi; L^{-1} -> script E (P7.S4 conventions) and the index set renamed script H; upper limit K -> M (sans-serif); "d = n_p" -> "orbit length n_p"; (C1), (C6), (K1) now identify z.e = z^{(e)}, systems of orbit representatives, all-orbits theta expansions, OK = admissible, even inert = of even type, lift object = arithmetic realisation (P7.S4.R01 (4)-(8), P7.S1.R01 (2), P6.S2.R02). The local names z.e, OK, L_j(kappa) are kept with these identifications (renaming the ~75 occurrences was judged riskier than the explicit identification).
11. (minor, (S3)) FIXED: systems of standard bases defined only for p of inert or signal class; the Lean clause at p = d mentioned as void.
12. (minor, "kernel datum" undefined) FIXED: theorem stated for the data (K0)-(K2), with a sentence on their role in the formalization; (K1) now states that the lattices are self-dual (used in L8).
13. (minor, L5) FIXED: (F1) for F and (F2) for sigma named; (B1) cut to "coefficients in breve Q_p (P7.S4.R01 (6))"; (B4) now notes the coefficients lie in breve Q_p, hence in breve Z_p; (B2) via t_u = t_zeta^{i'}.
14. (minor, L6 wording) FIXED: Step 1 says Theta has integral host logarithm; Step 3 states the Lean hypothesis L_ent(g) = Z and that g is a two-sided inverse.
15. (minor, L4 Step 1) FIXED: one-line reason that Y spans M_{N'xN}(E) over E and over K, and that a p-local basis is a K-basis.

Rebuild after repair: `build_section.py ... --name P7_S5_c`: OK, 17 pages, 0 undefined control sequences, 4 overfull boxes > 10pt (max 26pt, Lean lines).

## CLOSURE

Closing edit (job P7_S5_c). The Ledger remark `res:P7.S5.R11.LG` had seven items (i)-(vii) (numbering of the printed remark before this
edit). Six are resolved; one (old item (v)) remains, and the remark is rewritten to contain only it. New lemmas, all placed before the
results that use them: `res:P7.S5.R11.L9` (first-level relations of the curve), `L10` (norm and adjointness for all sigma^2-fixed integral
scalars; (F2)), `L11` (level-one properties of the torus average), `L12` (hyperbolic sums), `L13` (Gauss model), `L14` (averaging in orbit
coordinates), `L15` (orthonormal p-local bases). A first draft contained a lemma proving the cube relation on the Weierstrass formal group;
it was removed because the closing editor of P7_S5_a wrote the same argument meanwhile as `res:P7.S5.R08.L6`-`L8` (now in the label index),
which `L9` cites. Build `P7_S5_c_close`: OK, 23 pages (17 before), 0 undefined control sequences, 0 multiply defined labels, 4 overfull
boxes > 10pt (max 26pt; all four pre-existing: Lean lines of L2, L4, the theorem, and the statement of L5).

Per item:

(i) First-level relations of the curve (F1), (F2) for beta_0 = cob_F phi [kind (4), with (1) for the curve part].
- (F1): new `res:P7.S5.R11.L9`. Lean read: `Formalism.L2.Th1.D.FAux.ffs` PROOF-READ (h1 from `CurveExponentCoboundaryCocycle`, h2 from
  `second_level_of_norm_holds`); `Formalism.L2.Th1.D.first_level_curve_holds` PROOF-READ (intModel, bridgeLaw, f1O, transport_first_level,
  theta_homomorphism, phi_comparison); `Formalism.L2.Th1.D.transport_first_level_holds` PROOF-READ (split cob F ph = cob F (ph o theta) +
  cob F (ph - ph o theta); cob_hom, coboundary_commutes_homomorphism; simeq_coboundary_of_simeq_zero; divAB_cob);
  `Formalism.L2.Th1.D.CoboundaryCocycleTransportAlongHom`, `ThetaHom`, `PhCompare` STATEMENT-READ; `Formalism.L2.Th1.B.f1O` PROOF-READ;
  `Formalism.L2.Th1.B.Cube_of`, `Formalism.L2.Th1.B.cube_identity` PROOF-READ; `Formalism.L2.Th1.B.ParO.ParO_of` PROOF-READ,
  `Formalism.L2.Th1.B.ParO.par_eq` PROOF-READ (first 30 lines), `Formalism.L2.Th1.B.AddSgStar`, `ParO`, `Cube`, `HalfExists`, `CobRules`,
  `LogSigmaPullbackCocycle`, `CurveHyp`, `phO`, `sigS`, `sgStar`, `IsWp` STATEMENT-READ; `Formalism.L2.Th1.A.bridgeCurve_of` PROOF-READ,
  `Formalism.L2.Th1.A.CubeTwoR`, `BridgeCurve`, `BridgeLaw`, `BridgeWp`, `IntModel` STATEMENT-READ. The cube relation on the formal group of
  the curve is cited from `res:P7.S5.R08.L7`, `res:P7.S5.R08.L8` (statements read: L6 factorisation, L7 parallelogram law, L8 parallelogram
  to bilinearity when 2 is invertible; they give exactly the first coboundary of H_W ~ 0 for the short curve over C_p, R = O_{C_p}).
  The transport (homomorphism theta, comparison phi ~ phi_W o theta, splitting of the coboundary) is written in the proof of L9.
  The statement of L9 has the hypotheses of `CurveExponentCoboundaryCocycle` specialised to breve Q_p (that root is stated over every
  ultrametric field of characteristic 0 with |p| = p^{-1}; said in the text).
- (F2): new `res:P7.S5.R11.L10` (last assertion). Lean read: `Formalism.L2.Th1.D.second_level_of_norm_holds` PROOF-READ;
  `Formalism.L2.Th1.D.BrC.all` PROOF-READ; `Formalism.L2.Th1.D.BrC.two_units` PROOF-READ; `Formalism.L2.Th1.D.BrC.endInt` PROOF-READ;
  `Formalism.L2.Th1.D.BrC.of_closed_int`, `mem_closure_nat` PROOF-READ; `Formalism.L2.Th1.C.norm_adjoint_all_places` PROOF-READ;
  `Formalism.HermitianLattices.IntegralLatticeDensity.norm_for_all_alpha` PROOF-READ; `Formalism.L2.Th1.C.adjoint_from_norm_form`,
  `Formalism.L2.Th1.C.adjoint_additive_alt` PROOF-READ; `NormAdjAll`, `SecondLevelOfNorm`, `PhNormAt`, `AdjAt`, `C.F1`, `Frame`, `EndInt`,
  `ZLinAt`, `ZLinInt`, `ZLinClosed`, `BinomClosed`, `IsBinomScalar`, `binom`, `FixedIsLimit`, `FirstLevelFromUniversal`, `NormRel`, `IsMul`,
  `F1`, `F2` STATEMENT-READ. L10 is stated with the hypotheses of `BrC.all` (Frobenius lift, law of the logarithm, phi(0) = 0, (F1),
  norm relation for units); (a) and (c) are auxiliary statements of that proof (`endInt`; zLin/binomial closure), (b), (d) its conclusions,
  (F2) the first conclusion of `second_level_of_norm_holds`. Route: the norm relation for all alpha follows `norm_for_all_alpha`
  (alpha = u + v, c = sigma(u) v, 2 beta_0(x,[c]x) ~ (c + sigma c) beta_0(x,x), beta_0(x,x) ~ 2 phi(x), halving by `res:P7.S5.R07.L3` (f)).

(ii) Level-one biextension hypotheses for the torus average [kind (4)]: new `res:P7.S5.R11.L11`; the (B1)-(B4) paragraph of the proof
  of L5 now cites it. Lean read: `Formalism.L2.Th1.D.biextension_hypotheses_of_level_one` (one line, PROOF-READ),
  `Formalism.L2.Th1.D.biextension_hypotheses_of_conditions` PROOF-READ (lines 288-357: averaging, twisted families (zeta^-k om,
  zeta^k oms) satisfy OwOK, NoLowBidegree, exp_of_simeq with lamModule for 1/(p^n - 1)); `MeanBiextensionHypothesesOfCocycle`,
  `TorusSumCoboundaryCondition`, `MeanTorusInvariant`, `MeanNoLowBidegreeTerms`, `TorusTil`, `ShiftIP`,
  `Formalism.DworkPowerSeriesWeights.BHyp` STATEMENT-READ; `fourth_condition_of_pairing_rules` (statement only through
  `torus_sum_coboundary_condition`). The coboundary integrality for the untwisted torus sum is derived in the text from the pair rules
  `res:P7.S4.R02.L2` (additivity, which needs only (U), (L), (F1)) after checking that the linear forms in the orbit logarithm are of
  logarithmic type (the computation of `res:P7.S4.R02.L1` (e)); the no-low-bidegree and torus-invariance parts are direct computations
  written in the text. Only (U), (L), (F1), (OW), (RU) are used, as in the Lean statement.

(iii) Gauss model theorem [kind (4)]: new `res:P7.S5.R11.L12` (hyperbolic sums, the algebraic core) and `res:P7.S5.R11.L13` (Gauss model);
  Step 1 of the proof of L6 now cites L13. Lean read: `Formalism.L2.Th1.Top.HypShape_of` PROOF-READ (lines 42-110),
  `Formalism.L2.Th1.Top.CalcC_proof` PROOF-READ (lines 108-161), `Formalism.L2.Th1.C.hyperbolic_sum_identity` PROOF-READ,
  `Formalism.HermitianLattices.IntegralLatticeDensity.hyperbolic_plane_split`, `PD.diag'`, `PD.cross'` PROOF-READ (whole file
  HyperbolicPlaneSplit.lean); `HypShape`, `CalcC`, `HyperbolicSum`, `inHyp`, `IsHypPair`, `phL`, `E.phSum`, `E.hypCoord`, `E.SubstExpInt`
  STATEMENT-READ. L13 has the hypotheses of `HypShape` (curve data, hyperbolic pair, exp(sum phi) Theta' integral); the Lean index set is
  {1..nu} x {1..N0} x {1..N1}, the printed one an arbitrary finite set (stronger form, same proof; said in the text). The printed proof of L12
  is the abstract argument of `hyperbolic_plane_split` (diagonal sums via `diag'`, cross terms via `cross'`) written for formal points.

(iv) Averaging theorem [kind (4), built on (1)]: new `res:P7.S5.R11.L14`; Step 3 of the proof of L6 now cites it. Lean read:
  `Formalism.L2.Th1.D.b0` (one line), `Formalism.L2.Th1.D.biextension_of_exp_spec` PROOF-READ (lines 81-140),
  `Formalism.L2.Th1.D.biextension_points_of_exp_spec` PROOF-READ; `B0`, `BiextensionPointsIntegral`, `MeanSimeqL`, `thetaInZ`, `xOfZ`,
  `linEL`, `sumE`, `DworkPowerSeriesWeights.thetaZ`, `bSum`, `linSub`, `idM`, `entLog` STATEMENT-READ. Route: the Lean applies the
  averaging identity (MeanSimeqL) to the family entLog and puts U = exp(Bt - Phi(Xt)) U0(Xt) with Xt = xOfZ o entLog; the printed proof uses
  the identity in the form proved in the paper, `res:P7.S4.R02.L3` (for the family Z(x)), with `res:P7.S4.R02.L1` (c), (d), and the same
  integral substitution W = Xi o L_ent (integral by the logarithmic-type computation); U_1 = exp(S' - Phi) U_0 o W. Same conclusion.
  B0 is stated over a general field K0 mapped isometrically into K; the printed lemma takes breve Q_p in C_p (said in the text).

(v) Kernel identity (Hyp) => (Hyp*) [kind (5), STILL OPEN]: the remark `res:P7.S5.R11.LG` is rewritten to contain only this item, with
  what is missing (definitions of the reading, ambient datum, seam, lattices of the relative indices, twisted-lattice theta function; the
  Heisenberg expansion argument) and the Lean entry points with sizes: `Formalism.L2.Ker.reading_is_kernel` (14 lines, PROOF-READ; cone
  629 declarations), `Formalism.L2.Ker.theta_coset_kernel` (PROOF-READ, cone 100), `Formalism.L2.Ker.twist_lattice_kernel` (cone 41, not
  read), `Formalism.L2.Ker.half_periods_torsion` (cone 31, not read), `Formalism.L2.Ker.kernel_comparison_holds` (STATEMENT-READ, cone 389);
  `KerRead`, `KerRead.Hyp`, `KerRead.Th`, `ThCKer`, `thC`, `IsKerG` STATEMENT-READ. Reason for not writing it in this run: (Hyp) is stated in
  terms of formalization objects that the paper does not define (reading, seam, ambient datum, LamC/AC/BC, relIdx, LatInt, IntOff, the
  twisted theta construction xiV); defining them and writing the Heisenberg expansion exceeds the length budget of this job. The theorem
  and L8 are proved under (Hyp*), so their proofs are complete; the gap concerns the passage from (Hyp) (used by P7.S5.R13.L2 and P7.S5.R13).

(vi) Orthonormal local bases and the translation into host-logarithm form [kind (1)]: new short `res:P7.S5.R11.L15`, which assembles
  Steps 2, 5, 7 and fact (R3) of the proof of `res:P7.S5.R20.L5` (P7_S5_f; these steps do not use (I-a)-(I-d)) and a transport by the
  unitary pair (gamma, gamma'); the translation of the series of (Int) into host-logarithm form is (D5) of (CD) in `res:P7.S5.R20.D1` (d),
  now cited in the proof of P1. Lean read: `Formalism.L2.KerInert.orthBasisExists_of` PROOF-READ (GlobONB, locBasis_bB, orth_bB, WeakApprox,
  pairing_fact, locBasis_push, ortho_push); `OrthBasisExists` STATEMENT-READ; `GlobalTheory.KerStd.HostInert.hostAt_inert` PROOF-READ again
  (CurveDict gives C, wq and hd; `inParamK_eq` rewriting; HostLog.iff_phSum).

(vii) The inert integrality statement (Int) itself [kind (1)]: (Int) is now stated precisely in `res:P7.S5.R20.D1` (c) (log-integrality of
  `res:P7.S5.R20.D1` (b)) and derived from Artin reciprocity in `res:P7.S5.R20.L1` (5) via the reduction `res:P7.S5.R20.L5` (whose four
  inputs (I-a)-(I-d) are recorded in `res:P7.S5.R20.L1.ledger` of that file). Within this file (Int) is a hypothesis of P1, which is
  correct as stated; P1's hypotheses (a), (b), (c) now cite `res:P7.S5.R20.L1` (3), `res:P7.S5.R20.D1` (d), (c) instead of "described here,
  not defined" and the stale reference to the ledger remark of P7.S2.R10 (which no longer exists). Remark R1 (a) now says where the three
  statements are derived and which inputs remain there.

Other edits: L5 proof, paragraphs (F1),(F2) and (B1)-(B4); L6 proof, Steps 1 and 3; L8 proof, theorem statement parenthetical and R1 (d):
references to "Ledger, item (v)" replaced by `res:P7.S5.R11.LG` ("not reproduced here" -> "not proved in this paper"); P1 statement and
proof (above); new paragraph "Formal points" before L9 (conventions for the calculus of log pairs, from `res:P7.S5.R07.L1`, `L3`).

Review responses still open after this edit: finding 4 (definition of (Hyp)) -- this is the remaining Ledger item. Finding 5 (P1 (b), (c)
not defined) -- REPAIRED: they are now the printed statements (CD) and (Int) of `res:P7.S5.R20.D1`.

Editors' item (line 25 of this file, "these lemmas are NOT in the results files; the order check should be re-run ..."): dismissed for the
printed text (blueprint/results-file matter); the later users named there do cite these labels.

## DELEGATED TO THE FORMALIZATION

New pointers `\LeanRef` placed in this closing edit (each a routine verification or an explicit "proved from scratch" note):
- `Formalism.L2.Th1.B.f1O` -- PROOF-READ (top level); note that the formalization proves the cube relation of `res:P7.S5.R08.L6`-`L8` from scratch (not a delegation).
- `Formalism.L2.Th1.D.theta_homomorphism` -- STATEMENT-READ; equality of two series without constant term having the same logarithm.
- `Formalism.L2.Th1.D.phi_comparison` -- STATEMENT-READ; direct computation phi - phi_W o theta = log(upsilon x / theta(x)).
- `Formalism.L2.Th1.D.transport_first_level_holds` -- PROOF-READ; splitting of the coboundary and substitution of formal points.
- `Formalism.L2.Th1.D.fixed_is_limit` -- STATEMENT-READ; sigma-fixed integral elements are p-adic limits of integers (digit expansion).
- `Formalism.L2.Th1.C.zLinInt` -- STATEMENT-READ; Z-linearity from biadditivity by induction.
- `Formalism.L2.Th1.C.zLinClosed` -- STATEMENT-READ; closedness in z (coefficients polynomial in z).
- `Formalism.L2.Th1.C.binomClosed` -- STATEMENT-READ; closedness of the binomial-integrality condition.
- `Formalism.L2.Th1.C.intBinomScalar` -- STATEMENT-READ; binomial coefficients of integers are integers.
- `Formalism.L2.Th1.D.shiftIP` -- STATEMENT-READ (ShiftIP); the linear forms in the orbit logarithm are of logarithmic type (one-line computation).
- `Formalism.L2.Th1.D.torusTil` -- STATEMENT-READ (TorusTil); the torus twist of the series beta-tilde is the series of the twisted families.
- `Formalism.L2.Th1.E.substExpInt` -- STATEMENT-READ (SubstExpInt); substitution of formal points commutes with exp and preserves integrality.
- `Formalism.L2.Th1.D.MeanSimeqL` -- STATEMENT-READ; only cited to describe the formal route of L14 (not a delegation).
- `Formalism.L2.KerInert.orthBasisExists_of` -- PROOF-READ; formal counterpart of the proof of L15.

## CLOSURE (PASS 2)

Pass 2 resolves the single remaining Ledger remark `res:P7.S5.R11.LG` (the implication `(Hyp) => (Hyp*)`). The remark `res:P7.S5.R11.LG` is removed; `ledger_remarks_after = 0`.

Added results (placed before `res:P7.S5.R11.L8`):
- `res:P7.S5.R11.D1` (Definition: Kernels of readings): unfolds `IntOff`, `SNum`, `TorS`, `LatInt`, `opU`, `brk`, `alphaQ`, `hatS`, `xiL`, `Fields`, `Seam` (`push`, `pt`, `lat`), `Amb`, `homO`, `perO`, `expS`, `twist2`, `embH`, `LamC`, `AC`, `BC`, `HV`, `onV`, `thC`, `KerRead`, `KerRead.Th`, `KerRead.Hyp`.
- `res:P7.S5.R11.L16` (Lemma: The reading hypothesis implies `(Hyp*)`): proves `reading_is_kernel` (via `theta_coset_kernel`, `half_periods_torsion`, `snum_relIdx`, `twist_lattice_kernel`, `HV_push`, `push_opU`, `kernel_comparison_holds`) and deduces `(Hyp*)` from `(Hyp)` at `S_0 = S(u, mu)`.

Lean declarations read in Pass 2 (all PROOF-READ unless marked):
- `Formalism.L2.Ker.reading_is_kernel`, `theta_coset_kernel`, `twist_lattice_kernel`, `half_periods_torsion`, `kernel_comparison_holds`, `snum_relIdx`, `HV_push`, `push_opU`, `pt_iT`, `opU_xiS`, `opU_sum`, `isKerG_of_finset`, `IntOff.{zero, one, add, mul, sum, of_pow, exp_rat, inv_nat, expE, expQ, brkInv, hat}`, `TorS.{add, neg}`, `tw_nsmul_mem`, `nsmul_mem_tw`, `mem_twO`, `expS_cases`, `negExpS_cases`, `mem_of_forall_locP`, `repsOf_spec` (in `PeriodLatticeFinitelyGenerated.lean` and `AlternatingFormStandardHermitian.lean`).
- `Formalism.L2.Ker.{KerRead, KerRead.Th, KerRead.Hyp, Seam, Seam.push, Seam.pt, Seam.lat, Seam.LatTie, Amb, ambOf, KerEntTied, KerEntTied.amb, KerEntTied.Hyp, Base, Base.tor, Base.eNat, LamC, AC, BC, thC, xiV, xiL, xiS, hatS, brk, HV, alV, homO, perO, embH, expS, twist2, onV, LatInt, TorS, IsKerG, IntOff, SNum}`, `Formalism.L2.Th1.H.{alphaQ, opU, sumU, altE, qOf, heisenbergMul, cosetRepsExist, IsReps, relIdx, IsHerm}`, `Formalism.MainNotions.TaylorLogMetric.{area, tor0, La, U, Hf}`, `Formalism.MainNotions.GL3Theta.IsKer`, `Formalism.L2.Col.{Fields, Fields.embC, conjPrime₂}`.

Changed results:
- `res:P7.S5.R11.L8`: proof now cites `res:P7.S5.R11.L16` instead of `res:P7.S5.R11.LG`.
- `res:P7.S5.R11`: parenthetical updated to cite `res:P7.S5.R11.D1`~(e), `res:P7.S5.R11.R1`~(d) and `res:P7.S5.R11.L16`.
- `res:P7.S5.R11.R1`~(d): now states `(Hyp)` precisely via `res:P7.S5.R11.D1`~(e) and cites `res:P7.S5.R11.L16`.
- `res:P7.S5.R11.LG`: removed.

Build `P7_S5_c_close`: OK, 26 pages (23 after Pass 1), 0 undefined control sequences, 0 multiply defined labels.


## PASS 2 REFEREE

- Audited `res:P7.S5.R11.D1`, `res:P7.S5.R11.L16`, `res:P7.S5.R11.L8`, `res:P7.S5.R11`, and `res:P7.S5.R11.R1` against `Formalism.L2.Ker.{reading_is_kernel, ReadIsKer, KerRead, KerRead.Hyp, Seam, Amb, thC, xiV, xiL, xiS, hatS, LamC, AC, BC, onV, twist₂, expS, IntOff, SNum, LatInt, theta_coset_kernel, twist_lattice_kernel, half_periods_torsion, kernel_comparison_holds, snum_relIdx, push_opU, HV_push}` and `Formalism.L2.Th1.H.{cosetRepsExist, IsReps, relIdx, opU, alphaQ, altE, qOf, IsHerm}` (all PROOF-READ / STATEMENT-READ).
- Repairs applied:
  1. `res:P7.S5.R11.D1`~(d): changed `(and take \emptyset otherwise)` to `(and arbitrary finite subsets otherwise)` to match `repsOf` (`Classical.epsilon`).
  2. `res:P7.S5.R11.R1`~(a): removed the dangling citation to `res:P7.S5.R20.L1.ledger` (deleted in `P7_S5_f` Pass 2) and replaced it with `\cref{res:P7.S5.R20.L5}--\cref{res:P7.S5.R20.L10}`.
- Build `P7_S5_c_g`: OK, `26` pages, `0` undefined control sequences, `0` multiply defined labels.


## PASS 2 REFEREE

Pass 2 Referee review (`E:/Riemann Hypothesis/paper/tex/reviews/closure/P7_S5_c.referee2.md`):
- **Statement audit**: Verified `res:P7.S5.R11.D1` and `res:P7.S5.R11.L16` (and updated `L8`, `R11`, `R1`~(d)) against Lean (`KerRead`, `KerRead.Th`, `KerRead.Hyp`, `Seam`, `Amb`, `LamC`, `AC`, `BC`, `thC`, `xiL`, `xiS`, `hatS`, `LatInt`, `IntOff`, `SNum`, `TorS`, `area`, `reading_is_kernel`, `theta_coset_kernel`, `twist_lattice_kernel`, `half_periods_torsion`, `kernel_comparison_holds`, `snum_relIdx`, `push_opU`, `HV_push`, `formV`, `KerEntTied.Hyp`, `ambOf`). All statements are EXACT; fixed minor undefined notation `\operatorname{Spec}_1` in `D1`~(d) ("non-zero prime ideals of $\cO_{E_{\mathcal F}}$") and added `(for N,N'\in\N)` in `D1`~(c).
- **Proof & pointer check**: `L16` Steps 1–5 are PROOF-READ and sound; no `\LeanRef` pointers were added in Pass 2. Replaced vector-division shorthand "$z/0=0$" in `L16` Step 5 with "division by $0$ taken as $0$"; added `\allowbreak` hints on lines 777, 787, 814, 965.
- **Label & reference check**: All 55 unique `\cref`/`\Cref` targets resolve (`Missing: []`); `res:P7.S5.R11.D1` and `res:P7.S5.R11.L16` are unique in `label_index.tsv`.
- **Final build**: `OK  P7_S5_c_g  pages=27`, `0` undefined control sequences, `0` multiply defined labels, `8` overfull boxes > 10pt (max 40pt), `89` expected external undefined references. Ledger remarks: `1` before, `0` after.
