# Evidence for P7_S4_b (units P7.S4.R09, P7.S4.R11)

Writer: chunk P7_S4_b. Lean source read through `rhq.py src/sig/file` and `rhx.py kids/up/find`; dominator trees
computed with a scratch script (`build/scratch_P7_S4_b_writer/domtree.py`; R09 root: 280 declarations, 5669 lines;
R11 root: 443 declarations, 5357 lines). Labels: PR = PROOF-READ, SR = STATEMENT-READ, INF = INFERRED.

## Unit P7.S4.R09 (Theorem, Letter bounds for all conjugates, constants 11 and 1)

### Split (Split REQUIRED / TRACING QUEUE)
Tracing queue `thmA_of` (139) and `corollary_split_eleven_one` (33) read (PR). Real lemmas written before the unit:
- `res:P7.S4.R09.L1` letter-degree programme (LP duality, perturbation, incoming bound, "Proposition six" with 11).
- `res:P7.S4.R09.L2` base terms <= top terms.
- `res:P7.S4.R09.L3` normal form (inverse of the orbit logarithm; B0 -> twisted form; B1-B4 -> Gaussian hypotheses G1-G4 = `BHyp`).
- `res:P7.S4.R09.L4` frame-jet transfer (`tieFrame`, `tieFrameOne`).
- `res:P7.S4.R09.L5` Gaussian jet bound, several letters (= `ThmAGauss`), statement only, LEDGER.
- `res:P7.S4.R09.L6` Gaussian jet bound, one letter (= `OneLetterGauss`), statement only, LEDGER.
- `res:P7.S4.R09.ledger` (Remark, Ledger).

### Declarations read
- `Formalism.MainNotions.DIV.Bridge.DworkPowerSeriesWeights.split_bound_eleven_one` PR (first root; its statement
  `SplitConstantsUniformBound 11 1` is literally `OrbitPlaces.OrbitLetterBoundsAll 11 1`; root check OK).
- `...DworkPowerSeriesWeights.thmA_of` PR; `thmOne_of` PR; `corollary_split_eleven_one` PR;
  `local_bound_eleven_comparison` PR; `base_term_le_top_term` PR; `kval_mono` PR; `top0` PR; `lpF_eq_Fnum` PR (LP
  reformulation lpFeasible <-> IsFlow); `topTerm_eq`, `Wc_eq`, `FD_eq`, `cap_eq` PR; `norm_l`, `norm_l_rpow` PR;
  `yd_one_le_colLen`, `yd_colLen_le`, `young_second_row_length_count`, `yd_size` PR.
- Definitions (statement pass) PR: `product_zeroth_first_parts.Loc`, `Loc.{A,size,cap,Dl,dTop,Wc,topTerm,baseTerm,FD,Tht,beSum,B0,AdmB,HidaSetting,ThmA,Cor}`,
  `Loc.Cor2`, `Loc1`, `Loc1.{Tht,B0,AdmB,HidaSetting,ThmOne}`, `B1,B2,B3,B4,twist,bideg,cobX,cobY,OverWOne,Wfrac,Wint,rho,gam,expS`,
  `KvalGe, applyAt0, Gxz, minorXZ, ColChoice`, `Formalism.BasicNotions.{JetLoc,JetLoc1,jetLogG,JetTdeg,lpF,lpFeasible}`,
  `Formalism.IncomingBounds.{IsFlow,flowVal,maxFlow,Fnum,IsDual,IsDualAll,IsOptDual,LemmaFa,LemmaFc,IncomingBound,capL,Dl,dTop,Wcap,topTerm,baseTerm}`.
- Adapters: `OneLetterJetKernel.kernel_from_twist_holds` PR (uses `generalized_log_inverse`, `logarithm_weight_comparison`
  only for the inverse property; our L3(a) proves the inverse directly, different but equivalent route);
  `OneLetterJetKernel.beSum_eq`, `OrbMul.thetaZ_eq` PR; `kernel_twist_one_letter_holds` PR (one line) and
  `KernelTwistOneLetterVanishing` SR (proof `kernel_twist_one_letter_vanishing`, 89 lines, not read; our L3(b) one-letter
  case is the same substitution argument, INF route).
- `OneLetterJetKernel.tieB`, `tieB_of` PR; `wfrac_unram` PR (its input `norm_Wfrac` and the cone `norm_RN`... SR; replaced by
  the classical fact that Q_p(mu_{p'}) is unramified, Serre, Corps locaux IV.4 Prop. 16, plus continuity of the norm);
  `LetterLogIntegrality.{no_low_bidegree_of_vanishing, exists_prim, lw_twist, torus_invariant_of_teichmuller,
  integral_letter_log_exp, unipotent_exp_haar_sqrt_bound, constant_coeff_zero_of_vanishing, integrality_of_letter_log}` PR
  (except the renaming lemmas `cobX_eq`, `cobY_eq`, `jetLog_rename`: SR).
- `OneLetterJetKernel.tieFrame` PR, `tieFrameOne` PR (homogeneity + injective renaming); `apply_at_zero_eq_jet_pair`,
  `jet_map_minor_product`, `jet_map_monomial` SR/PR (skimmed).
- LP: `OddLevelGainBounds.proposition_six` PR; `two_gamma_le_three_div`, `inv_le_gamma`, `gamma_nonneg` PR;
  `normCor7` PR, `NormCor7`, `PropSix7` PR; `IncomingBounds.strongDuality` PR, `lemmaFc_of` PR, `incomingBound_of` PR;
  `FlowLoadBounds.strong`, `exists_opt_flow`, `dualAll_of_dual`, `fd_part1`, `maxFlowValueAttained` SR (proofs not read;
  replaced in L1 by the LP duality theorem, Schrijver ch. 7, and a two-line complementary-slackness derivation;
  different but equivalent route).
- Engine statements SR: `DworkPowerSeriesWeights.thmAGauss` (term read: `thmAGauss_of admissibleTransfer
  frame_jet_evaluation labelsExist_statement gauss_sum_powers`), `ThmAGauss`, `thmAGauss_of` PR (45 lines, top level only),
  `theorem_A_generic` PR (top level), `ThmAGeneric`, `ThmAFrame`, `ThmAGen`, `effMat`, `ThmAOp`, `rowOp`, `jetPair`,
  `IsGeneric`, `genFrame`, `GenericExists`, `TransferB`, `FrameJetEval`, `LabelsExist`, `GaussPow`, `frameJet`, `thetaZ`,
  `jetPairPoly`, `minorProd`, `frameM`, `FramePure`, `SpecialRankSpan`, `BHyp`, `Unram`, `LemmaS`, `LemmaSt`, `LemmaR`,
  `ThmARadii`, `OneLetterRadius`, `oneLog`, `OneLetterR`, `entLog`, `linSub`, `bSum`, `pureMon`, `dot`, `MonoWtGe`, `WtGe`,
  `Integral`, `mvExp`, `mfact`, `letterLog`, `de1`, `de2`, `torus`, `lw`, `NoLowBidegree`, `IsBiPower`; `oneLetterGauss`,
  `OneLetterGauss`, `thetaOne`, `frameJetOne` SR. Interior proofs (thmAGen, thmAOp, thmAJetA, ThmAJetA_of,
  rowRadiusAssembly, lemma_R_log_loss, frame_pure_weight, lemmaS_of and its 8 inputs, one_letter_gauss_sum,
  oneLetterR_of, ...) NOT read.

### STATEMENT PASS (Ready C)
Every Lean predicate of the statement was unfolded to the notions of R01 (local datum, admissible: B0-B4), R17 (jet
valuation = `KvalGe`), and explicit formulas: HidaSetting(a) = (p <= a, |nu(s)| <= a, 2 log_p a + 2 <= N0 - 1); topTerm,
baseTerm, Wc, cap, Dl, dTop as printed; FD = lpF(p,d,Dl) = gamma_p sum Dl - max flow (LP printed as (eq:P7S4b-flow));
gam = p/(p^2-1), rho = 1/(p^2-1); Loc1 / Loc1.AdmB (one-letter datum, two units eps0, eps); ThmA C, Cor2 C6 Cd, ThmOne C.
No Lean identifier remains in the printed statement. The letter `d` of the archive (number of letters) is printed
`\mathsf d`, and the size parameter `a` of HidaSetting is printed `\mathsf a` (C.1: d and a have fixed meanings).

### Sketch vs Lean
- Agreement on (A), (Cor), (One) and constants C6 = 11, Cd = C = 1.
- Precision added: in topTerm the term e = dtop(s) is 0 (neither capped nor uncapped); W_c(s) is a max over odd i with
  p^i <= |nu(s-i)| (0 if empty); the sketch's "(B0)-(B4) weak sense" is the AdmB predicate; (One) needs only
  p <= a and |nu| <= a (no rank condition).
- The engine `thmAGauss` is not a Lean root of any unit of the blueprint (also not of P7.S3.R16, which concerns the G7
  route); its cone (133 + shared lemmaS 116 declarations) belongs to this unit. This should be re-estimated (the
  estimate 12 pp. is far too small for a full reconstruction).

### Results used not in deps
- None beyond R01 and R17 (both in deps). P7.S3.R11 and P7.S3.R16 (in deps) are not used in the printed text: they
  would enter only through the ledgered engine (INF; not verified that the engine uses them; the GaussJetBounds engine
  appears to be an independent route).
- Standard facts quoted: LP duality (Schrijver, ch. 7); unramifiedness of Q_p(zeta_m), p !| m (Serre, Corps locaux IV.4
  Prop. 16); formal inversion (proved in text).

### LEDGER (R09)
1. `res:P7.S4.R09.L5` (Gaussian jet bound, several letters): proof missing. Lean entry point
   `Formalism.DworkPowerSeriesWeights.thmAGauss` (dom 133) with shared `Formalism.DworkPowerSeriesWeights.lemmaS`
   (dom 116), `admissibleTransfer`, `frame_jet_evaluation`, `labelsExist_statement`, `gauss_sum_powers`,
   `residuallyGenericExists`.
2. `res:P7.S4.R09.L6` (one letter): proof missing. Lean entry point `Formalism.DworkPowerSeriesWeights.oneLetterGauss`
   (:= `one_letter_gauss_sum`, dom 21) and `lemmaS`.
Everything else of R09 (A), (B), (C) is proved from L5, L6 (PR for the assembly).

## Unit P7.S4.R11 (Proposition, Entries of one lift at a place: orbits add)

### Split / tracing queue
Tracing queue `jet_bound_ramified_prime` (159) read at the level of `entAtD_of` (term), `entAtD_of_core`, `core_of`,
`coreTerm_le`, `cPr_le_ctD` (PR) and the statements `PExpand`, `PVanish`, `PLapZero`, `PBridge`, `PLapComm`,
`PMinorAff`, `PSDegMul`, `PLapForms`, `PExpCoeff`, `CoreBound`, `ShapeH`, `cPr`, `lapT`, `lapAll`, `dRow`, `Acon`, `Bal`,
`binomF`, `SDegD` (SR). Lemmas written:
- `res:P7.S4.R11.L1` jets of products over disjoint letter blocks (`kval_prod`, PR).
- `res:P7.S4.R11.L2` orbits add, (a) all orbits (`orbAddUp_main`, PR; helpers `Fk`, `Pm`, `subst_Pm`, `Eorb`, `bsum`,
  `resM`, `applyAt0_congr`, `applyAt0_sum_left`, `norm_coeff_monomial_one`, `constantCoeff_zero_of_bound_general` PR;
  `Tri.*` SR), (b) conjugate places (`PI.OrbAddOne` -> `PI.OrbJet.AO.orbitsAddAtConjugate`, 103 lines, SR only; written
  proof is the same argument with one-letter blocks, INF route).
- `res:P7.S4.R11.L3` restriction (a) (`orbitRestriction`, `restricted_jet_equation` PR; `killCompl_*` SR), (b)
  (`PI.OrbRestrOne`, `restricted_single_jet_equation` 103 lines, SR only; written proof analogous, INF route).
- `res:P7.S4.R11.L4` Laplacian vanishing for products of minors: our own proof of the Lean statements PLapZero via
  PMinorAff + PSDegMul + PLapForms (Lean proofs `pMinorAff`, `pSDegMul`, `pLapForms`, `lapZero_of` NOT read line by
  line; the written proof derives exactly these statements).
- `res:P7.S4.R11.L5` entries over d: our proof uses the Fischer adjointness <P, z_v G> = <d_v P, G> in place of the
  coefficient bookkeeping `Acon`/`PBridge`/`PExpand` (equivalent route; the integrality of Delta^n/n! replaces the
  integer `Acon`); the final estimate follows `core_of`/`coreTerm_le` (PR); cPr <= c_t follows `cPr_le_ctD` (PR).
- `res:P7.S4.R11.L6` numerical comparisons: (a) `orbit_place_term_le_sum` PR (all 83 lines), `sum_Wc_le` SR (own
  2-line argument from the shape clause capW), `loss_le` SR (own argument from CLarge: 3C <= 1 + K1, L >= 1);
  (b) `SumOrbCW.sumOrbC` PR; (c) `UpperTheory.fInert_sub_eatI_le_orbit_average_sub_errors` PR.

### Declarations read (other)
- `Formalism.MainNotions.DIV.Lemmas.OrbitEntryBounds.orbit_entry_bounds_hold` PR (first root; root check: conclusion is
  `OrbitPlaces.Core D L X K Dx E ce C`, hypotheses `OrbitLetterBoundsAll C6 C`, `ThetaKernelShapeAtD`, `Shape`,
  `CLarge`); `orbit_entry_bounds_of_family` PR; `addition_bound_holds`, `orbitsAddAtConjugate_ent`,
  `restriction_bound_holds`, `orbit_restriction_at_conjugate`, `entry_divisor_bound_holds`, `entry_number_bound_holds`
  PR (wrappers).
- `PI.OrbBoundF` -> `PI.OrbBoundFW.prvF_of_orbitLetterBounds` PR; `admissible_of_jet_bounds`, `setting_sq`, `wOrb`,
  `eOrb`, `wOrb_pos`, `eOrb_bounds`, `dl_off`, `dl_on` PR; `three_le_k` PR.
- `PI.SumOrbC` -> `SumOrbCW.sumOrbC` PR (`size_ge`, `sum_wPl`, `NN_le` SR).
- `UpperTheory.kvalGe_theta_of_shape` PR (top level); `UpperTheory.norm_mfact_mul_coeff_le_of_B0S` SR;
  `UpperTheory.OrbitRadiiBounds.radii` SR; `UpperTheory.kvalGe_of_norm_mfact_mul_coeff_le` SR;
  `UpperTheory.G2.{HasThetaProductForm, ShapeS, beS, logS, IsRadii, IsPos}` PR (definitions).
- Definitions (statement pass) PR: `OrbitPlaces.{Core, AdmK, Ent, Ent.size, Ent.row, Ent.cap, EntGe, LevelFree, OrbOK,
  logPl, restr, restr1, orbLoc, oneLoc, OrbitThetaExpansion, OrbGe, OneGe, beAll, BeOK, ThetaExpansionAllPlaces,
  ThetaExpansionRealPlaces, EvenConditionsAllReal, OrbitsAddLowerBound, OrbitsAddAtConjugate, OrbitRestriction,
  OrbitRestrictionAtConjugate, repsPl, topsOrb, g0Pl, errF, betaI, Shape, CLarge, OrbitValuationBound,
  ThetaKernelShapeAtD, ShapeD, EntriesAtDiscriminant, ValuationSumBound, ScaledGeneratorsInSup, lowCs, OrbitSumBound,
  OrbitLetterBoundsAll, Cor2, IsReps, orbMap, backPl}`, `G.{nP, hP, IsTopPl, reps, IsSg, IsCs, IsResidueClassZero, HEv,
  HH, partner, stepP, Inst, fill, fillG, kaJ, al, capU, IsDist, Excl, dl, g0, Nm}`, `BasicNotions.{posPl, wPl, FOrb,
  FInert, kindA, kindBC, topsBC, EatC, EatI, EatX, ctD, ErrC, ErrC.Large}`.

### STATEMENT PASS (Ready C)
`OrbitPlaces.Core` unfolded into eight clauses (a)-(h) printed in the proposition, each predicate expanded into the
objects of P7.S1.R01 (classes, h_p, n_p, positions, partners, representatives), P7.S1.R03 (g_0, delta_p, al, cap_j),
P7.S4.R01 (orbit data, orbit theta expansions, all-orbit and real-place expansions, BeOK), P7.S4.R06 (entry data, shape
conditions), and the explicit functions F_orb, err_F, F_inert, E_C, E_I, E_X, low_Cs, c_t (printed). Hypotheses
unfolded: `OrbitLetterBoundsAll C6 C` (R09 with constants), `ThetaKernelShapeAtD` (form of L5 at places over d),
`Shape`, `CLarge` ("compatible constants": 0 <= C, C6 <= c6, 3C <= 1 + K1, K1, K2 >= 0, 3C <= c_dig). The size constants
`L.etaSz`, `L.Sc` are printed eta, S (S = 4 k Delta for the built points, from SpanPowerMembership/SizeData₂.lean:113);
`L.sc.X''` printed X'' = x n X_flat (from `Scale.X''`). No Lean identifier remains in the statement.

### Sketch vs Lean (disagreements)
- The sketch's hypothesis "Let E satisfy the admissibility package AdmK" is not the hypothesis of the first root:
  `orbit_entry_bounds_hold` assumes only `OrbitLetterBoundsAll C6 C`, `ThetaKernelShapeAtD`, `Shape`, `CLarge`.
  We follow Lean.
- The sketch's clause (c) (entries at inert places with n_p even or signal >= sum beta_I; at inertClass places with
  h_p = 0 >= rho sum |nu| - C f N N (...)) and the comparison `OrbitSumBound` of (d) are NOT components of
  `OrbitPlaces.Core`. Core = OrbitsAddLowerBound /\ OrbitsAddAtConjugate /\ OrbitRestriction /\
  OrbitRestrictionAtConjugate /\ OrbitValuationBound /\ EntriesAtDiscriminant /\ ValuationSumBound /\
  ScaledGeneratorsInSup. The printed proposition follows Core; a remark records the difference.
- The clause on Cs primes (`ScaledGeneratorsInSup`) is not in the sketch; it is printed as (h).
- In (b), (d) Lean's hypothesis is only n_p = 1 and p >= 5 (and i < m for (b)); the sketch's "n_p = 1 versions" agree.

### Results used not in deps
- `res:P7.S1.R01` (classes, steps, orbits, partners, representatives), `res:P7.S1.R03` (g_0, delta_p, al, cap_j),
  `res:P7.S4.R01` (orbit data and expansions) are used and are not in the deps of P7.S4.R11 (deps: P3.S1.R01,
  P7.S4.R06, P7.S4.R09). All three are earlier in file order. P3.S1.R01 (in deps) is not used in the text.

### LEDGER (R11)
- (h1) (Cs primes, theta product form): proof missing. Established: the reduction (kvalGe_theta_of_shape, PR) to
  (i) `UpperTheory.OrbitRadiiBounds.radii` (existence of radii with the stated sum bound) and (ii)
  `UpperTheory.norm_mfact_mul_coeff_le_of_B0S` (factorial bound for theta product forms, via
  `UpperTheory.beS_constantCoeff_eq_zero_and_wtGe` -> `Formalism.DworkPowerSeriesWeights.lemmaS`). Lean entry point:
  `Formalism.MainNotions.DIV.Lemmas.OrbitEntryBounds.entry_number_bound_holds` (first component).
- All other clauses (a)-(g), (h2) are proved in full (modulo R09 as hypothesis for (e), as in Lean).

## Build
`python build_section.py .../P7_S4_b.tex --name P7_S4_b`: OK, pages = 18, undefined control sequences 0, multiply
defined labels 0, 17 undefined references (all to other chunks: P7.S1.R01, P7.S1.R03, P7.S3.R17, P7.S4.R01,
P7.S4.R06), 2 overfull boxes > 10pt (max 14pt).

Page count reported by the harness: 18.

## REVIEW RESPONSES
Referee report: `tex/reviews/P7_S4_b.review.md` (draft kept at `build/scratch_P7_S4_b_referee/P7_S4_b.draft.tex`).
One line per finding (R09-n, R11-n as numbered in the report).
- R09-1 (BLOCKER, L5/L6 unproved): NOT REPAIRED. Ledger `res:P7.S4.R09.ledger` retained (entry points `thmAGauss`
  dom 133, `oneLetterGauss` dom 21, `lemmaS` dom 116); requires a dedicated tracing and writing task. Ledger text only
  renamed (exponent letters h_1, h_2; sign sg; exponent m).
- R09-2 (census sentence in the theorem): fixed, sentence deleted.
- R09-3 ("increasing" column choices): fixed, "strictly increasing" everywhere (Lean `ColChoice` = order embeddings).
- R09-4 (notation): fixed. Units epsilon -> upsilon; indices a, b -> alpha, alpha'; frame variables x -> bold x; flows
  x_{s,i} -> phi_{s,i}; maximal flow Phi(D) -> mf(D); orbit logarithm \mathcal L -> bold L (as in R01); number of letters
  \mathsf d -> \mathsf n (as in R01); W_p -> \breve{Q}_p (as in R01); root of unity in (B2) upsilon -> omega; local letters
  n, u_t, S, r, q, eta (sign) in L1, L3, L4, L5, L5-L6 of R09 renamed (h, varpi_t, varsigma, iota/e', residue, sg);
  correspondence with R01 (N, N', lambda, Pl, rho^{(e)}) stated once at the start. nu kept (used by P7.S5, P7.S6);
  reported to the editors that R01 uses lambda.
- R09-5 (letter-degree programme only for even n): fixed, defined for every n >= 1 with O_n = {i odd : i < n}
  (Lean `lpFeasible`/`oddLevels`); existence of the maximum shown in the definition; L1 still for even n.
- R09-6 (L4 duplicates R17, Lean name in text): fixed, proof is the homogeneity computation with a pointer to R17 (b);
  `tieFrame` removed from the running text.
- R09-7 (facts outside Appendix A): L3 (c) (G1) now uses the section convention |\breve{Q}_p^x| = p^Z (Serre citation
  removed); LP duality (Schrijver) kept, reported to the editors for Appendix A.
- R11-1 (MAJOR, (h1) unproved, ledger too wide): PARTLY REPAIRED. The proof of (h1) now contains the reduction
  (homogeneity of P_I per letter, mu_v <= a^2 by (Sh5), ultrametric bound, f N_i N_j (2L+1) <= 3 f N_m^2 L), following
  `UpperTheory.kvalGe_theta_of_shape` and `UpperTheory.kvalGe_of_norm_mfact_mul_coeff_le` (both PR by the referee).
  Ledger `res:P7.S4.R11.ledger` narrowed to (i) radii (`UpperTheory.OrbitRadiiBounds.radii`, dom 6, via
  `exists_nonneg_dual_fnum_sub_le_of_demand_near_mul`, 113 lines; SR, reconstructible) and (ii) the factorial bound
  (`UpperTheory.norm_mfact_mul_coeff_le_of_B0S`, via `lemmaS`; SR). (i) and (ii) remain unproved.
- R11-2 (undefined level-free, entry series, row condition): fixed, defined in the notation paragraph (Lean `Ent`,
  `LevelFree`: p_w not T_u, not g_0, g_1, not in `Dx.Qp mu`, Qp(mu_0) = empty); hypothesis on the series over d and
  clause (f) restated with these quantifiers; class "ramified at d" with pointer to P2.S5.R05.
- R11-3 (Lean names, blueprint reference, c_g): fixed. "BeOK" replaced by "admissible data for R"; final remark rewritten
  without the blueprint, `OrbitSumBound`, `Core`, `lift_bounds_of_kernelForm`; (h2) parenthesis moved to the remark in
  words.
- R11-4 ((c), (d) only for i < m): fixed, L3 (a) stated for every i >= 0 (L3 (b) already was); (c), (d) say so
  (Lean `OrbitRestriction`, `OrbitRestrictionAtConjugate` quantify over all i).
- R11-5 (thin steps): fixed, k >= 3 from (Sh6) and a > 1; delta_p >= 0 from K_1, K_2 >= 0 and a > 1;
  b + eta + 1 + 3S_c >= 0 from cap >= 0; shape clauses named (Sh2)-(Sh10); summation index renamed e'.
- R11-6 (size constant S): fixed, written S_c as in R05; "S = 4k Delta" parenthesis and the X'' parenthesis removed.
- R11-7 (L5 diagrams, N_0 >= 2): fixed, "for any diagrams with at most N_0 rows"; N_0 = N_i >= 2 moved to the second
  part (Lean `CoreBound` has no rank hypothesis; `cPr_le_ctD` needs 2 <= N_i).
- Results used not in deps (added by the repair): P7.S4.R05 (shape conditions (Sh1)-(Sh10)), P3.S4.R02 (point),
  P3.S4.R03 (weights), P2.S5.R05 (class ramified at d); all earlier in file order.
- Build after repair (`--name P7_S4_b`): OK, 19 pages, 0 undefined control sequences, 0 multiply defined labels,
  22 undefined references (all resolve in other chunks: P2_S5, P3_S4_a, P7_S1, P7_S3_d, P7_S4_a), 2 overfull boxes
  > 10pt (max 13pt).

## CLOSURE

Closing editor, job P7_S4_b. Lean read with `rhq.py sig/src/file`, `rhx.py find`, and a dominator-tree script
(`build/scratch_close_P7_S4_b/dom.py`). Labels: PR = PROOF-READ (proof body read, text follows it), SR = STATEMENT-READ.
Both Ledger remarks are removed; no Ledger remark remains in the file. Build (`--name P7_S4_b_close`): OK, 34 pages
(19 before), 0 undefined control sequences, 0 multiply defined labels, 29 undefined references (all to labels of other
files present in `label_index.tsv`: P2.S5.R05, P3.S4.R02, P3.S4.R03, P7.S1.R01, P7.S1.R03, P7.S3.R01, P7.S3.R02,
P7.S3.R11, P7.S3.R17, P7.S4.R01, P7.S4.R05, P7.S4.R06, P7.S6.R02.L3), 2 overfull boxes > 10pt (both in text that was
not touched).

### Ledger `res:P7.S4.R09.ledger` (removed)

Structure found in the Lean (all under `Formalism.DworkPowerSeriesWeights`): `thmAGauss := thmAGauss_of
admissibleTransfer frame_jet_evaluation labelsExist_statement gauss_sum_powers`, with the chain
`theorem_A_generic -> theorem_A_frame (thmAFrame_of thmAGen) -> thmAGen -> thmAOp -> thmAJetA
(ThmAJetA_of lemmaS lemma_R_log_loss rowRadiusAssembly frame_pure_weight)`; `lemmaS := lemmaS_of ...` (8 inputs);
`lemma_R_log_loss := lemmaRA_of ...`; `oneLetterGauss := one_letter_gauss_sum` via `oneLetterR_of`.

| item | kind | Lean read | action |
|---|---|---|---|
| 1. proof of L5 (several letters), top level | (4) | `thmAGauss` PR, `thmAGauss_of` PR, `ThmAGauss` PR, `theorem_A_generic` PR, `generic_minor_norm` PR, `generic_mono_det` PR, `labelsExist_statement` PR, `LabelsExist` PR, `genFrame`, `IsGeneric`, `GenericExists`, `ThmAGeneric` PR (defs) | proof of L5 written (Steps 1-4: Gauss-norm field, twisted generic frame, labels, unimodular label pairings, L13) |
| 2. proof of L6 (one letter) | (4) | `oneLetterGauss` PR, `one_letter_gauss_sum` PR, `OneLetterGauss`, `thetaOne`, `frameJetOne` PR (defs), `oneLetterR` PR, `oneLetterR_of` PR, `OneLetterR`, `OneLetterRadius` PR (defs), `oneLetterRadiusIdentity` SR | proof of L6 written (uniform radii gamma_p; bi-powers of two letters have p^{l1}+p^{l2} >= p+1) |
| 3. (i) weight lemma `LemmaS` | (4) | `lemmaS` PR, `lemmaS_of` PR, `asmS_diff` PR, `LemmaS`, `BHyp`, `Unram`, `IsBiPower`, `de1`, `de2`, `letterLog`, `torus`, `lw`, `NoLowBidegree` PR (defs), `ExpDeInv`, `Quant`, `LogStep`, `BinomExtract` PR (statements), `weightQuantization` PR, `succ_dvd_total` PR, `lw_cast_succ` PR, `binomial_coefficient_extraction` PR, `monoWtGe_or_biPower_of_wtGe_de1_de2` PR, `bnx_coeff_subst`, `bnx_sideE`, `bnx_side_cases`, `bnx_choose_pow`, `bnx_norm_ge`, `bnx_torus_cong` SR, `exponential_derivative_inverse` SR (dominator tree read), `logarithm_weight_induction` PR (first 80 of 110 lines) | new Lemma `res:P7.S4.R09.L9` with proof in five steps (torus weights, first bound through the inverse logarithm, quantisation, logarithm, extraction by binomial coefficients) |
| 4. (i) weight of the inverse logarithm (`LemmaSt`, `logarithm_weight_comparison`) | (4) | `generalized_log_weight` PR, `GenLogWeight`, `genLog`, `LogBridges`, `GenLogInverse`, `LemmaSt` PR (statements), `lemmaSt_of` PR, `generalized_log_inverse` SR | new Lemma `res:P7.S4.R09.L8` (induction on the degree; existence by the argument of L3 (a)) |
| 5. (ii) factorial bound with radii (`LemmaR`) | (4) | `LemmaR`, `LemmaRA` PR (statements), `lemma_R_log_loss` PR, `lemmaRA_of` PR, `factValA` PR, `PureCross` PR, `pure_cross_term_weight` PR, `frob_two`, `frob_sum`, `frob_iter` PR, `SubstWt`, `RadMono`, `MulWtLe`, `ExpWtLe`, `FactVal` PR (statements), `substitution_weight_bound` PR, `wtGe_add`, `wtGe_sum`, `wtGe_mul`, `wtGe_mono` SR | new Lemmas `res:P7.S4.R09.L7` (rules), `res:P7.S4.R09.L10` (a) (Frobenius congruence on linear forms), `res:P7.S4.R09.L11`. The paper proves the form `LemmaRA` (bound log_p a' for a' >= all exponents), which is the form used by the chain; `LemmaR` (with log_p of the degree) is not used on the path |
| 6. (iii) Gauss norm: `GenericExists` | (2) | `residuallyGenericExists` PR (top level), `GenericExists`, `IsGeneric` PR | cited in the proof of L5 (Bosch-Guntzer-Remmert, chap. 5, 5.1) with the sentence that the formalization proves it directly and a pointer; Appendix A request filed |
| 7. (iii) `GaussPow`, `FrameJetEval`, `TransferB`, `LabelsExist` | (3) | `gauss_sum_powers` PR, `GaussPow` PR; `FrameJetEval` PR (statement), `frame_jet_evaluation` SR; `TransferB` PR (statement), `admissibleTransfer` SR; `oddExponentCount`/`JCount` SR | one sentence and a pointer each (the jet evaluation identity is also derived from P7.S3.R11 (b)) |
| 8. (iii) chain `ThmAGeneric -> ThmAFrame -> ThmAGen -> ThmAOp -> ThmAJetA` | (4) | `ThmAFrame`, `ThmAGen`, `ThmAOp`, `ThmAJetA`, `ThmAJet`, `effMat`, `rowOp`, `frameM`, `frameTop`, `jetPair`, `minorProd`, `JetPairLin` PR (statements/defs); `thmAFrame_of` PR, `frameA_letter` PR, `frameA_frob_norm` PR, `thmAGen` PR, `thmAOp` PR, `op_prod_shape`, `op_minorProd_shape`, `op_minor_shape`, `op_minor_mem` PR, `shape_minor_mem` SR, `ThmAJetA_of` PR, `jet_collapse` SR, `jet_bipower` SR (proof read in part), `frame_pure_weight` PR, `frame_pure_formula` SR, `FramePure` PR | new Lemmas `res:P7.S4.R09.L10` (b)-(d), `res:P7.S4.R09.L12` (one monomial, adapted frame), `res:P7.S4.R09.L13` (row reduction, change of frame, support of the minor product) |
| 9. (iii) radii: `rowRadiusAssembly`, `ThmARadii` | (4) | `ThmAAssembly`, `rowRad`, `ThmARadii` PR (statements), `rowRadiusAssembly` PR, `asmA_top`, `asmA_top_gen`, `asmA_top_choice`, `asmA_top_core`, `asmA_row`, `asmA_cost`, `capacity_le_reachCapacity`, `asmA_odd_hasSum` PR, `dualRadiiInequalities` PR, `Formalism.IncomingBounds.lemmaFa` SR (= L1 (a)), defs `capL`, `Dl`, `dTop`, `Wcap`, `topTerm`, `Fnum`, `IsDual`, `IsDualAll`, `IsOptDual` PR | written inside the proof of `res:P7.S4.R09.L12` (Steps 0, 2, 3, 4, with the choice of the top radii) |

### Ledger `res:P7.S4.R11.ledger` (removed)

| item | kind | Lean read | action |
|---|---|---|---|
| 10. (i) radii (`UpperTheory.OrbitRadiiBounds.radii`) | (4) | `radii` PR, `orbit` PR, `lpF_eq` PR, `UpperTheory.exists_nonneg_dual_fnum_sub_le_of_demand_near_mul` PR, `UpperTheory.exists_maxFlow_attained_and_isOptDual` PR, `UpperTheory.sum_demand_filter_two_div_le_of_isOptDual` SR, `UpperTheory.G2.IsRadii` PR, `Formalism.BasicNotions.FOrb`, `kindA`, `kindBC` PR (defs), `FOrb_step`, `OrbitPlaces.sum_orbBC`, `OrbitPlaces.memA_orb` SR | new Lemmas `res:P7.S4.R11.L7` (programme with all odd distances, any n >= 2) and `res:P7.S4.R11.L8` (radii) |
| 11. (ii) factorial bound for theta product forms | (4) | `UpperTheory.norm_mfact_mul_coeff_le_of_B0S` PR (with `factA`, `unshape`), `UpperTheory.beS_constantCoeff_eq_zero_and_wtGe` PR, `UpperTheory.G2.{HasThetaProductForm, ShapeS, beS, logS, IsRadii, IsPos}` PR | new Lemma `res:P7.S4.R11.L9`, stated in the generality of the Lean statement |
| 12. the shared weight lemma (`lemmaS`) quoted as missing | (1) | see item 3 | now `res:P7.S4.R09.L9`; cited in the proof of `res:P7.S4.R11.L9` |

What leaned on the ledger: the proof of (h1) of `res:P7.S4.R11` now cites `res:P7.S4.R11.L8` and `res:P7.S4.R11.L9`
(`UpperTheory.kvalGe_theta_of_shape` PR again, `UpperTheory.kvalGe_of_norm_mfact_mul_coeff_le` SR); the introduction to
L5, L6 no longer announces unproved statements. Status sentence: the final remark of the file now cites
`res:P7.S6.R02.L3` instead of "the section on lift and column valuations later in this Part".

### Notes on the new statements (for the auditor)

- Valuations: the Lean statements are written with `‖c‖ <= ‖(l : K)‖ ^ (w - dot n r)` over a normed ultrametric field of
  characteristic 0 with `‖l‖ < 1`. The paper defines `v(c) = log|c| / log|p|` on such a field ("valued field"), so
  `MonoWtGe ‖l‖ r w n c` is `v(c) >= w - <n, r>`; `WtGe` is the class W_rho(theta); `WtGeLe ... kappa` is W_rho(theta; mu_0).
  `SubstWt`, `MulWtLe`, `RadMono` have a free base `pi` in (0,1) in Lean; the paper states the instance `pi = |p|`, the
  only one used.
- L7 (e) is stated for a real bound A >= 1 (as `factA` in `NormMfactMulCoeffLeOfB0S.lean`); the pointer `factValA` is the
  integer case, and the text says how the real case follows.
- L8 (b) (existence and uniqueness of the inverse) is `GenLogInverse` plus uniqueness (stronger; the uniqueness is the
  recursion of L3 (a)).
- L10 (a) = `PureCross` (any n >= 1, any prime); (b) = `jet_collapse`; (c) = `frame_pure_formula`; (d) = `FramePure`.
- L11 = `LemmaRA` (first root `lemma_R_log_loss`), all hypotheses as in Lean; the right inverse `g` of `entLog` is
  written L^{-1} (unique by L3 (a)).
- L12 = `ThmAJetA` (first root `thmAJetA`): (J1)-(J5) are the five hypotheses on `κ`, `spec` and `x` in Lean order;
  "label admissible at s" unfolds `s0 ∈ TT ∧ Odd j ∧ s = s0 + j ∧ (0 < j → l^j ≤ nu1 s0) ∧ (j < 0 → l^(-j) ≤ size s)`.
- L13 = `ThmAFrame` (first root `theorem_A_frame`): Lean's enumeration `lab s : Fin (J s) → ZMod d × ℤ` (injective, with
  image the admissible labels) is replaced by the set E(s) of admissible labels itself; `lam`, `e` are Lambda and iota_s.
- R11.L7 = `UpperTheory.exists_nonneg_dual_fnum_sub_le_of_demand_near_mul` (integers l >= 5, d >= 2; no primality).
- R11.L8 = `UpperTheory.OrbitRadiiBounds.radii` (hypotheses `Shape`, `5 ≤ p`, `IsResidueClassZero`, `hP ≠ 0`, `i < m`).
- R11.L9 = `UpperTheory.norm_mfact_mul_coeff_le_of_B0S` in full generality (`Lt`, `β`, `pos` with `IsPos`).
- Statements of existing results were not changed (L5, L6, R09, R11 and all older lemmas are verbatim).

### REVIEW FINDINGS repaired in this pass

- R09-1 (BLOCKER, L5/L6 unproved): REPAIRED (L7-L13 and the proofs of L5, L6).
- R11-1 (MAJOR, (h1) partly unproved): REPAIRED (R11.L7-L9; (h1) cites them).

### EDITORS' ITEMS

- "R01 uses lambda for the diagrams, this file nu": dismissed; the notation paragraph of the file states the
  correspondence, and P7.S5, P7.S6 use nu.
- "LP duality (Schrijver) to Appendix A": applied in the text (author, title, chapter; one sentence saying that the
  formalization proves the duality directly, with a pointer); an Appendix A request is filed in the closure report.
- "estimate of 12 pp. to be re-estimated", "results used not in deps": blueprint-only; not acted upon.

## DELEGATED TO THE FORMALIZATION (pointers of kind (c) added by the closure)

1. `UpperTheory.exists_maxFlow_attained_and_isOptDual` — PROOF-READ; LP duality for the letter-degree programme for every n (calls `FlowLoadBounds.exists_opt_flow`, `FlowLoadBounds.strong`); classical duality, cited to Schrijver in the text.
2. `UpperTheory.sum_demand_filter_two_div_le_of_isOptDual` — STATEMENT-READ (48 lines); complementary slackness, same computation as L1 (c), which is written in the text.
3. `Formalism.DworkPowerSeriesWeights.admissibleTransfer` — STATEMENT-READ (`TransferB`; 48 lines); an isometric field embedding preserves integrality, (G1)-(G4) and the inverse logarithm.
4. `Formalism.DworkPowerSeriesWeights.multiplicative_weight_le` — STATEMENT-READ (17 lines); valuation of a coefficient of a product.
5. `Formalism.DworkPowerSeriesWeights.radical_weight_monotone` — STATEMENT-READ (7 lines); monotonicity in the radii.
6. `Formalism.DworkPowerSeriesWeights.substitution_weight_bound` — PROOF-READ (18 lines); termwise bound of a substitution.
7. `Formalism.DworkPowerSeriesWeights.exponential_weight_le` — STATEMENT-READ (40 lines); B^N/N! with Legendre's bound.
8. `Formalism.DworkPowerSeriesWeights.logarithm_weight_induction` — PROOF-READ (first 80 of 110 lines: the induction and the splitting of the exponential series); induction on the degree, no idea beyond v_p(N!) <= (N-1)/(p-1).
9. `Formalism.DworkPowerSeriesWeights.factValA` — PROOF-READ (42 lines); Legendre's formula coordinatewise.
10. `Formalism.DworkPowerSeriesWeights.generalized_log_inverse` — STATEMENT-READ (25 lines); formal inversion of a substitution with linear part the identity (argument written in L3 (a)).
11. `Formalism.DworkPowerSeriesWeights.exponential_derivative_inverse` — STATEMENT-READ (`ExpDeInv`; dominated cone of 50 small closure lemmas `inSub_*`, `homW_*`, `congW_*`); closure of "coefficients in K_0, torus weight divisible by p^n - 1" under sums, products, substitutions of variables of the same letter and exp.
12. `Formalism.DworkPowerSeriesWeights.bnx_side_cases` — STATEMENT-READ (20 lines); Lucas's congruence, a finite case distinction.
13. `Formalism.DworkPowerSeriesWeights.bnx_torus_cong` — STATEMENT-READ (51 lines); p^c = p^{c'} mod p^n - 1 forces c = c' mod n.
14. `Formalism.DworkPowerSeriesWeights.bnx_choose_pow` — STATEMENT-READ (81 lines); p^2 does not divide binom(p^e, p^{e-1}) (Kummer).
15. `Formalism.DworkPowerSeriesWeights.frob_iter` — PROOF-READ (42 lines); (sum A_i)^{p^k} - sum A_i^{p^k} gains weight 1; induction with the binomial theorem.
16. `Formalism.DworkPowerSeriesWeights.frame_jet_evaluation` — STATEMENT-READ (`FrameJetEval`; 21 lines + 10 small lemmas); the identity is also derived in the text from P7.S3.R11 (b).
17. `Formalism.DworkPowerSeriesWeights.frameA_letter` — PROOF-READ (148 lines); linear algebra over the valuation ring; the formulas are printed in the text.
18. `Formalism.DworkPowerSeriesWeights.op_prod_shape` — PROOF-READ (55 lines, with `op_minor_shape`, `op_minorProd_shape`); bookkeeping of row degrees of products of minors; the argument is printed in the text.
19. `Formalism.DworkPowerSeriesWeights.residuallyGenericExists` — PROOF-READ at top level (20 lines; field `GK` with Gauss norm `gAbs` built in the same file); classical (Gauss norm is multiplicative), cited.
20. `Formalism.DworkPowerSeriesWeights.gauss_sum_powers` — PROOF-READ (32 lines); injective reindexing of monomials.
21. `Formalism.DworkPowerSeriesWeights.oddExponentCount` — STATEMENT-READ (`JCount`; 19 lines); counting odd integers e with p^{|e|} <= a.
22. `Formalism.DworkPowerSeriesWeights.generic_minor_norm` — PROOF-READ (47 lines, with `generic_mono_det` 63 lines); the specialisation argument is printed in the text.
23. `Formalism.BasicNotions.FOrb_step` — STATEMENT-READ (8 lines); invariance of the programme under a cyclic shift.

## EDITORIAL, 2 DEC 2026

Job ED7_a. Brief: build/scratch_appx/edit_for/P7_S4_b.md.

### Appendix A citations
- `res:A.3.16` (duality theorem of linear programming): cited in the proof of `res:P7.S4.R09.L1` (a) as (c), (b), replacing the Schrijver reference: the letter-degree programme \eqref{eq:P7S4b-flow} is (P) with beta = D, gamma = 1, s_2 = |O_n| >= 1 for n >= 2; it is feasible and bounded, so (c) makes the dual feasible and (b) gives attained, equal optima. Also cited in the proof of `res:P7.S4.R11.L7`, which reuses the argument of R09.L1 (a) for every n >= 2.
- `res:A.8.15` (the Gauss norm): cited in Step 1 of the proof of `res:P7.S4.R09.L5` ((a) multiplicativity, (b) extension to the fraction field extending |.| on C_p, (c) |P| = 1 for P in Z[x] non-zero mod p; Bosch-Guentzer-Remmert reference dropped) and at the corresponding sentence of the proof of `res:P7.S4.R09.L6`.

### Requests (list B)
- None addressed to this file.

No printed statement changed. Build `P7_S4_b_ed2`: 0 undefined control sequences, 0 multiply defined labels.
