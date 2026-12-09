# Evidence: chunk P7_S5_d (unit P7.S5.R13, with its split)

Unit: `P7.S5.R13` theorem "Kernel conditions for the true columns" [Origin F | Mode prove | Evidence PR | Ready C | Split REQUIRED].
Printed as: Definition `res:P7.S5.R13.D1` (the kernel conditions; statement pass), Remark `res:P7.S5.R13.D1.rem`,
Lemmas `res:P7.S5.R13.L1` ... `res:P7.S5.R13.L11`, Ledger remarks `res:P7.S5.R13.L2.ledger`, `.L3.ledger`, `.L5.ledger`,
`.L7.ledger`, `.L8.ledger`, `.L9.ledger` (the last covers L9, L10, L11), Theorem `res:P7.S5.R13`, Remark `res:P7.S5.R13.rem`.
Note for the editors: the split contains one DEFINITION (label `res:P7.S5.R13.D1`, not an `L` label) because four of the ten
conjuncts of `Pdv.At` (`UnUnit`, `EvenConditionsAtC` with `HasThetaProductForm`/`BHyp`, `JetIntegralityBis`, `ThetaKernelShapeAtD`)
are defined in no earlier unit.

## Root check
First Lean root `GlobalTheory.PdvClose.at_of_true_columns` (AtOfTrueColumns.lean:30-48): PROOF-READ (whole body). Its statement is the
unit's statement; the sketch agrees with Lean. The theorem printed follows Lean: four global inputs (`AlgTAll`,
`GenusOneModelExistsLattice`, `CurveDict`, `IntInert`) as hypotheses (CM-a)-(CM-d); 16 hypotheses on the true-column datum as (H0)-(H10).

## Declarations read
PROOF-READ (body read, text follows it):
- `GlobalTheory.PdvClose.at_of_true_columns` (assembly; theorem proof follows it conjunct by conjunct).
- `GlobalTheory.Pdv.At`, `GlobalTheory.Pdv.IsEntC`, `GlobalTheory.Pdv.Duty` (definitions).
- `Formalism.MainNotions.OrbitPlaces` definitions (OrbitPlaces.lean 1-370, 1356-1375): `Ent`, `Ent.size/row/cap`, `EntGe`, `LevelFree`,
  `KFi`, `Stab0`, `IsReps`, `OrbOK`, `OrbitThetaExpansion`, `OrbGe`, `BeOK`, `ThetaExpansionAllPlaces`, `ThetaExpansionRealPlaces`,
  `EvenConditionsAllReal`, `Shape`, `EvenConditionsInert`, `EvenConditionsAtC`, `OrbitBoundWithoutOperator`, `JetIntegralityBis`,
  `ShapeD`, `ThetaKernelShapeAtD`, `ofKer`, `KmapRat`, `nEven` (N_i even).
- `Formalism.BasicNotions.KerEnt` (structure) and `KerEnt.UnUnit`.
- `UpperTheory.G2.HasThetaProductForm`, `ShapeS`, `logS`, `beS`, `IsPos`, `linS` (ColDefs.lean); `Formalism.DworkPowerSeriesWeights.genLog`,
  `BHyp`, `Unram`, `mvExp`, `Integral`, `mfact`, `torus`, `lw`, `degE`, `degO`, `NoLowBidegree`, `s0,s1,s2,s1',s2'`, `de1`, `de2`,
  `letterLog`, `JetsIntegral` (Statement.lean, StatementN.lean, GenLogInverse.lean).
- `Formalism.MainNotions.product_zeroth_first_parts.KvalGe`, `applyAt0`, `Gxz`.
- `Formalism.MainNotions.G.IsCs`, `HEv` (statement level).
- L1: `Formalism.MainNotions.DIV.Inh.orbit_admissible_of_split_bound`, `five_le_of_class`, `five_le_of_prime_not_small_not_split`,
  `orbOK_of_class`, `orbOK_iff`, `even_add_order_two_le`; `Host.split_small` (field statement).
- L2: `GlobalTheory.Ggeo.KerComb.comb_of_tied`, `Formalism.L2.Ker.first_kernel_law_reading`, `Formalism.L2.Ker.kernel_combination_form`,
  `Formalism.MainNotions.TaylorLogMetric.IsComb`, `admitted`, `pSer`, `atLin`; `reading_is_kernel` (top level only).
- L3: `GlobalTheory.KerStd.stdBases_of_basR`, `AdBas.locBasis_of`, `AdBas.exists_intBasis`, `AdBas.span_top`, `AdBas.int_sum`,
  `AdBas.dualM_left`, `AdBas.conj_conj'`; `GlobalTheory.KerStd.StdBases`, `TaylorLogMetric.LocBasisW`, `GL3Columns.BasR`,
  `TaylorLogMetric.DualB`, `Formalism.L2.Ker.ConjPr`, `dualM`; `GlobalTheory.KerStd.norm_tauEmb_posPl_conj_eq` (top level).
- L4: `Formalism.L2.Ker.AdaptedTh`, `KerEntTied.Adapted`, `adCoef`, `AdPl`, `GlobalTheory.KerStd.stdSer`, `GlobalTheory.atLin_adCoef_eq_stdSer`.
- L6: `GlobalTheory.Ggeo.frobeniusConjugation_conditions_adaptedKernelDatum_alt` (the TRACING QUEUE item; body read in full).
- L5: `GlobalTheory.KerStd.thetaExpansionRealPlaces_stdSer_of_adm` (top level), `UpperTheory.lattice_pairs_odd_degree_isometric`
  (top level), `GlobalTheory.KerStd.HostAt` (definition), `nP_eq_one_of_hP_eq_zero` (statement).
- L7: `GlobalTheory.Ggeo.AdmEntInt.kernelDatum_entries_integral_away_from_d`, `mod_three_eq_two_of_jacobiSym_neg_eq_one`,
  `GlobalTheory.Proof.kvalGe_zero_of_integral_jets.kvalGe_zero`, `GL3Columns.KFTie` (structure), `TaylorLogMetric.JetsInt`;
  `GlobalTheory.Proof.integralJets_normalisedThetaCombinations_away_d.jetsAll` and `.term_jets` (top level).
- L8: `GlobalTheory.Ggeo.KerShapeD.thetaKernelShapeAtD_ofKer_of_hyp_adapted`, `GlobalTheory.EigenGenerator.norm_dgen_eq_one`.
- L9: `GlobalTheory.colSide_hyp`, `GlobalTheory.kerEntTied_hyp`, `GlobalTheory.KerJ.ColSide`, `KerEntTied.Hyp`, `Hyp0`, `HypFree`,
  `Formalism.L2.Col.Primes.vGs`.
- L10: `GlobalTheory.Pdv.duty_of_std`, `GlobalTheory.Pdv.stdKer_stdRd`, `GlobalTheory.Pdv.colSide_of_std`, `GlobalTheory.Pdv.rk_of_std`,
  `GlobalTheory.Pdv.FormsStd.formsAre_stabStd`, `GlobalTheory.Pdv.stabStd`, `GlobalTheory.KerJ.FormsPin`, `KerEntTied.RK`,
  `GlobalTheory.Mem.Col2.TC.StdKer`, `TC.StdO`, `GlobalTheory.Pdv.ColNorm`, `KerEntTied.TopPinned`; `GlobalTheory.Pdv.stab_pin`
  (first 30 lines only: destructuring).
- L11: `GlobalTheory.Pdv.unUnit_stdKer`, `GlobalTheory.KerJ.unUnit_of_mtType`, `GlobalTheory.Pdv.UnStd.mtType_stdO`,
  `GlobalTheory.KerJ.MtType`, `GL3Columns.KFTie.unS/unT/cK/un/UnIs/unUnit/detB`.

STATEMENT-READ (used in the form of the Lean statement; proofs not reconstructed; each listed in a Ledger remark):
- `Formalism.L2.Ker.reading_is_kernel` internals (`theta_coset_kernel`, `kernel_comparison_holds`), `transcendence_algebraic_eigen` (L2 ledger).
- `GlobalTheory.KerStd.norm_tauEmb_posPl_conj_eq` (via `samePrime_step`), `GlobalTheory.T.partnerPlace_involutive_norm_conj_eq`,
  `GlobalTheory.JetTieCompare.exists_common_denom` (L3 ledger; the common-denominator fact is also justified directly in the text).
- `GlobalTheory.T.unitaryMatrix_of_orthonormal_localBasis_allPlaces` (24), `GlobalTheory.T.subst_unitary_logarithmic_coordinates` (4),
  `GlobalTheory.T.exponentShape_of_integralClass_oneLetter` (18), `UpperTheory.stdSeries_orbit_coordinate_change_of_odd_inert` (52),
  `UpperTheory.exists_unit_quotient_of_normOne_unramified_ultrametric` (47), `UpperTheory.integral_mvExp_sum_logS_of_odd_period` (13) (L5 ledger).
- `GlobalTheory.T.integralJets_normalisedThetaCombinations_away_d` (29; via `integralJets_normalisedTheta_translates_away_disc`,
  `normalisedThetaFamily_normalised_all_places`), `GlobalTheory.T.integral_jets_realPlace_local_bases` (11) (L7 ledger).
- `GlobalTheory.T.shape_normalisedThetaCombinations_dualBases_at_d` (79) (L8 ledger); `norm_generator_eq_one`.
- `kernelDatum_periodLatticeIdeal_fg_of_heckeCharacters`, `TieLat.tie_AA_fg_and_sd`, `lastStepKernelData_integral_awayFromLevels`,
  `hypFree_of_top_int`, `hypotheses_of_base_hypotheses`, `ColSideHyp.g_not_mem_Qp` (L9); `colSide_of_choices`,
  `trueKernelJets_mul_detCharacters_mem_coefficientField`, `topChain`, `kerRd_top`, `kerRd_Th`, interior of `stab_pin`,
  `mem_ValC_iff_isVal`, `lamTG_eq`, `tr_eq_iff` (L10); `rhoThreeOf_of_determinantCharacterFiniteOrderType`, `CharVal.brRho_holds` (25),
  `kernelBasis_determinant_abs_at_place` (13), `KFTie.unUnit_of`, `KFTie.norm_un` (L11) (L9 ledger).
- Suppliers in other units, used as stated there: `normalisedThetaCMCurveTheorems_of_algebraicTranslates` (P7.S5.R05),
  `HostInert.hostAt_inert` and `admissibleKernelSeries_inertPrime_nonConjugateFrobenius` (P7.S5.R11),
  `orbitBound_standardSeries_inertPlaces` (P7.S4.R06), `kmapRat_kerEntC'` and `stab0_rec7_of_levelData` (P6.S2.R08),
  `kernelClassSums_carry_chainComplexForms` (P6.S2.R07). Signatures checked with `rhq.py sig`.

## STATEMENT PASS (Ready C)
- `Pdv.At ex E` unfolded to (K1)-(K10) of D1: four conjuncts, then ∃ ep be sg with six conjuncts on `ofKer (nuRowOK D) E ep be sg`.
  New predicates written out in full: `UnUnit` (K1), `EvenConditionsAtC` (K6) incl. `EvenConditionsAllReal = HasThetaProductForm p n_p posPl`
  with `ShapeS`, `logS/genLog`, `beS`, `BHyp` (torus invariance, NoLowBidegree, two letter-log integrality conditions), `Unram`,
  `JetIntegralityBis`/`EntGe`/`KvalGe` (K8, with the jet pairing formula (eq. P7S5R13-pair) = `applyAt0`), `ThetaKernelShapeAtD`/`ShapeD` (K9).
  Conjuncts defined in earlier units are named in words with their unit: `KmapRat`, `Stab0` (P6.S2.R08), `KFi` (P6.S2.R07; formula
  also given), `EvenConditionsInert` (P7.S5.R11), `ThetaExpansionAllPlaces/RealPlaces`, `BeOK` (P7.S4.R01), `OrbitBoundWithoutOperator`,
  `Shape`, `Ent` (P7.S4.R06), prime classes `IsResidueClassZero` (= inert class), `IsSg` (signal), `HEv` (h_p even order), `IsCs`
  (inert class, h_p ≠ 0, odd order), `hP`, `nP`, `posPl` (P3.S4.R16a / P7.S1.R01). `LevelFree` written out.
- Parity hypotheses `Even (N i * N (i+1))` dropped: always true (`nEven`: k even, t odd). Stated in the text.
- Hypothesis `∀ Ee : Ent D, Shape … Ee ∧ row-difference` replaced by the same for the diagrams of D (equivalent: `Ent.nu_row` prescribes
  the row lengths for i < m and every clause of `Shape` and of the row bound has i < m). Remark D1.rem.
- Hypotheses on the true-column datum: `I.Ok`, `TC.Pins` (H0), `ColNorm` (H1, written out), `ColIn.JetsIn` (H2, in words), `ex.tw = I.tw l l0 Z`
  (H3), `I.StdKer l Z t` (H4, in words; fields read), `IsEntC t` (H5, "constructed kernel entry datum"), `t.Adapted` (H6, P7.S5.R11),
  `t.TopPinned` (H7, in words), `3 ≤ splitBound` (H8), `5 ≤ K.dl1`, `4 ≤ K.dl2` (H9), Shape + row bound (H10).
  NOT FULLY UNFOLDED: (H0), (H2), (H4), (H5), (H7) are records of the construction of points (P14.S2.R31b, itself Ready D with the
  stage records not unfolded) — recorded in the L9 ledger remark. This is a FORWARD REFERENCE of a statement to P14 (the true-column
  input `GlobalTheory.Mem.Col2.TC = ColIn` is defined only there); no proof uses a later result.
- In the statement of L9 the column-side properties (`ColSide`, 8 fields) are written out in words; `vGs = vG 0 ∪ vG 1` read as "the
  places above the level primes" (naming-level INFERRED).

## Disagreements sketch vs Lean
- None of substance. The sketch's "Shape and row differences ≤ 2a" is quantified over all entry data in Lean; equivalent (see above).
- Sketch lists "signs −1": Lean has `sg := fun _ _ => -1`; printed.
- `IsEntC` is listed as a Lean root but it is a hypothesis-predicate, not a statement; it is printed as (H5).

## Results used that are not in the unit's deps
- P3.S4.R02, P3.S4.R03, P3.S4.R07, P3.S4.R07a, P3.S4.R08a, P3.S4.R16a (point, size data, constants, gain instance, compatibility bundle,
  prime classes) — setting.
- P7.S1.R01 (prime classes), P7.S3.R11 (jet pairing, minors), P7.S4.R01 (theta expansions), P6.S2.R02, P6.S2.R03 (lift objects,
  CM theta kernels, Taylor coefficients), P7.S2.R10 (CM-b, CM-c), P7.S5.R20 (forward mention in a remark only), P14.S2.R31b (forward
  reference in the statement, see STATEMENT PASS).
- A.8.5 (in deps) is not used in the text; it enters only through the dual Weyl modules inside P6.S2.R07/R08.
- P5.S2.R10 and P7.S2.R06, P7.S3.R03 (in deps) are not used at the level of the text (they enter inside the ledgered local lemmas).

## Routes
- L3 Step 2-3: follows `exists_intBasis`/`locBasis_of`; the common-denominator lemma is justified by the localisation argument
  (Dedekind domain) instead of reading `exists_common_denom` (INFERRED equivalent route; recorded in L3 ledger).
- L1: follows `five_le_of_class`; "2 | Q_S" is the host field `tower_dvd` (a power 2^e, e ≥ 1, divides Q_S) — STATEMENT-READ.

## Ledger entries (with Lean entry points)
1. L2: `Formalism.L2.Ker.reading_is_kernel` (theta_coset_kernel, kernel_comparison_holds); `transcendence_algebraic_eigen`.
2. L3: `GlobalTheory.KerStd.norm_tauEmb_posPl_conj_eq` (samePrime_step), `GlobalTheory.T.partnerPlace_involutive_norm_conj_eq`.
3. L5: entry points `UpperTheory.lattice_pairs_odd_degree_isometric` (117), `GlobalTheory.KerStd.thetaExpansionRealPlaces_stdSer_of_adm` (44);
   six sub-lemmas listed in the remark.
4. L7: `GlobalTheory.T.integralJets_normalisedThetaCombinations_away_d` (29), `GlobalTheory.T.integral_jets_realPlace_local_bases` (11).
5. L8: `GlobalTheory.Proof.shape_normalisedThetaCombinations_dualBases_at_d.shapeComb` (78).
6. L9/L10/L11: entry points `GlobalTheory.kerEntTied_hyp` (46), `GlobalTheory.Pdv.duty_of_std` (57), `GlobalTheory.Pdv.unUnit_stdKer` (44);
   sub-lemmas listed in the remark; hypotheses (H0),(H2),(H4),(H5),(H7) not unfolded (P14.S2.R31b).
The assembly (theorem), L1, L4, L6, Step 1 and Step 4 of L7, and the final step of L2 are complete proofs.

## Build
`python build_section.py .../P7_S5_d.tex --name P7_S5_d`: OK, pages = 15, undefined control sequences 0, multiply defined labels 0,
undefined references 66 (other chunks), 1 overfull box (14 pt).

## REVIEW RESPONSES
Referee report: `paper/tex/reviews/P7_S5_d.review.md`. Draft kept at `paper/tex/build/scratch_P7_S5_d_referee/P7_S5_d.draft.tex`.
All labels, origin marks and Lean lines of the draft are kept unchanged; one label added: `res:P7.S5.R13.ledger`.
- M1 (duplication of P7.S5.R11): fixed. L1 now proved by citing `res:P7.S5.R11.L1`; L2 restated in the notions of (C3)-(C4) and proved by
  citing `res:P7.S5.R11.L8`; L3 proves only (S3) at p = d and cites `res:P7.S5.R11.L3` for (S1), (S2); the redefinitions of standard series,
  standard bases, admitted pairs, p-combinations, the host datum and the jet valuation are replaced by a "Conventions" paragraph citing
  (C1)-(C6) of P7.S5.R11, `res:P7.S4.R01` and `res:P7.S3.R17` (a) (the old eq. `eq:P7S5R13-pair`/`eq:P7S5R13-std` are gone; no other file
  referenced them). Re-checked: `KvalGe`/`applyAt0`/`Gxz`/`minorXZ`/`ColChoice` (increasing) = R17 (a); `IsComb` = p-combination of (C4).
- M2 (unledgered (K2)-(K4)): fixed. The proof now says which hypotheses of P6.S2.R08 (i), P6.S2.R07 (ii), P6.S2.R08 (ii) are taken from the
  formalization, and the new Ledger `res:P7.S5.R13.ledger` lists `kmapRat_kerEntC'`/`kmapRat_of_vqAll`/`vqTie_kerEntC`,
  `kFi_of_tie`/`kerTie_entire`/`classSum_term_law_stabiliser_target`, `stepZero_trivial_stabilisers_trueColumns`/`gam_eq_one` (PROOF-READ at
  first level; existence checked with rhx find).
- M3 (forward references, records not unfolded): partly fixed. Division datum now cited as `res:P13.S1.R02` (forward reference stated);
  the true-column records cited as `res:P14.S2.R30ab`, `res:P14.S2.R31b` with "forward reference to a definition"; (H5) described as the
  construction of entry data. NOT REPAIRABLE in this chunk: unfolding (H0), (H2), (H4), (H5), (H7) needs the Part XIV records before Part VII
  (editors' decision: move the definitions, or restate the theorem for an abstract tied kernel datum).
- M4 (D1 incomplete): fixed. D1 now lists (E1)-(E5) from `Formalism.BasicNotions.KerEnt`: embeddings, entry series, rational value
  vectors V^Q with injective sigma_0-semilinear ev, projections pr^S, pr^T (lattice conditions named, not used), pair scalars and the
  kernel-form identity with G_I(x,d)Theta|_0 (= applyAt0 (Gxz nu I)); (K2) restated with V^Q and ev (= `KmapRat`). PROOF-READ (structure).
- m1 (notation): fixed. kernel datum t -> \mathfrak k (as P7.S5.R11); entry datum E -> \mathcal E, \mathcal E_{\mathfrak k}; point D ->
  \mathsf P, size data L -> \mathsf L, division datum Y -> \mathsf d (as P3.S4.R08a, P7.S5.R19); indices a,b -> \mathsf a,\mathsf b;
  monomials m -> \mathfrak m; parameters (eps,beta,s) -> (upsilon,beta,sg) (as P7.S4.R01, R06); positions pos_p(z,e) -> z^{(e)};
  subfield K_0 -> \Bbbk_0; n -> \mathsf n; K9 sum over alpha in A with v_alpha and series \mathcal V; twist a -> a' in (H1); coefficient maps
  Kmap_i -> K_i(c,c') (Part VI); "t.ent" removed.
- m2 (Lean names in proofs): fixed; all names moved to Ledger remarks and Lean lines.
- m3 (Remark D1.rem): fixed ((H10), with the reason: a Young diagram is determined by its rows; `Ent.nu_row`, `Shape` fields all i < m).
- m4 (shape conditions, (K7)): fixed. (K10), (H10) cite (Sh1)-(Sh10) and (R) of `res:P7.S4.R05`; (K7) written out from
  `OrbitBoundWithoutOperator` and `OrbGe` (all places w; inert class, (O) = `OrbOK`, h_p != 0, p <= X''; t_0 in reps; bound
  max(g_0^{(i+1)}(t_0), 0)). PROOF-READ (definitions).
- m5 (beta(0) = 0 in P7.S4.R06): fixed. The proof resets upsilon_w = 1, beta_{w,rho} = 0 at places not of signal or even-inert class; (K5)
  only concerns those places, (K6), (K8), (K9) hold for all parameters (Lean `∀ ep be sg`), (K10) is parameter-free; recorded in the ledger
  that the Lean `orbitBound_standardSeries_inertPlaces` needs only `BeFam` (PROOF-READ: `BeFam` definition).
- m6 (R05 "includes (CM-a)"): fixed. L7, L8 assume (Alg) and use the (unconditional) statements of P7.S5.R05 (Lean `ThLoc.Inputs` has the
  field `algT`; remark after R05).
- m7 (undefined symbols): fixed. New paragraph "Kernel-form ties" before L7 (from `GL3Columns.KFTie`: B, B_bas, c0, unitAbs_eq_one, th;
  pair-scalar identity `kf_un` with `KFTie.un/cK/unS/unT`); s^sharp, s^div named as exponents of the twisted column chain; the characters
  mu~_j, xi~_a dropped (finite-order type stated from `KerJ.MtType`). PROOF-READ (structure and defs).
- m8 (citations): fixed: (CM-b), (CM-c) = P7.S2.R10 (b), (c); (CM-d) = (Int) of `res:P7.S5.R11.P1`; (Host) from `res:P7.S5.R11.P1`;
  (H6) = (Ad) of R11; gate ties added to D1 (0); "used" labels defined (Lean `DV.Used`: mu0, muStar, muStar', muAt w).
- m9 (partner involution): fixed: defined in the Conventions (element multiplied by (-1,1,0); Lean `tauSg`, `sgm = ((-1,1),1)`), with
  tau** = tau != tau* (STATEMENT-READ, `partnerPlace_involutive_norm_conj_eq`). INFERRED: that the first coordinate of `sgm` is the
  coordinate epsilon_q of P7.S5.R11 (C1)/(L2); flagged in the L3 ledger.
- m10 (ledger over-claims): fixed. L2 ledger reduced to R11.LG item (vi); L3 ledger reduced to the partner identity (inert/signal identity
  is `res:P7.S5.R11.L2`; common denominators are in R11.L3's proof); L5 ledger now numbers the six lemmas (i)-(vi) and notes that
  R11.L4-L7 (even n_p) do not cover odd n_p.
- m11 (density): fixed. L5's proof opens with one sentence citing (C5); L4's proof shortened.
Build after repair: `build_section.py .../P7_S5_d.tex --name P7_S5_d`: OK, 15 pages, undefined control sequences 0, multiply defined
labels 0, overfull boxes > 10pt 0; 82 undefined references, all to labels that exist in other section files (checked one by one).

## CLOSURE (closing editor, job P7_S5_d, 2026-11-30)
Ledger remarks before: 7 (`res:P7.S5.R13.L2.ledger`, `.L3.ledger`, `.L5.ledger`, `.L7.ledger`, `.L8.ledger`, `.L9.ledger`,
`res:P7.S5.R13.ledger`). After: 5 (`.L5.ledger`, `.L7.ledger`, `.L8.ledger`, `.L9.ledger`, `res:P7.S5.R13.ledger`), each rewritten to
state exactly what remains, with entry points and sizes. Added: Lemma `res:P7.S5.R13.L12`, Lemma `res:P7.S5.R13.L13`, and the paragraph
"Generators and integral jets" before them (sigma_rho, n(M), l_rho(M) recalled from P6.S2.R02 (O6); integral jets along Y(L,L');
Hurwitz integrality cited from P7.S5.R05.D2 (d)). No printed statement of an existing result was changed.
Build: `build_section.py ... --name P7_S5_d_close`: OK, 19 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull
boxes > 10pt; 118 undefined references, all to labels of other files (checked against label_index.tsv; `eq:P7S5c-hg`, `eq:P7S5c-std`
are equation labels of P7_S5_c.tex).

Per item (kind (1) written elsewhere, (2) classical, (3) routine, (4) real argument written, (5) still open):
- L2.ledger (a) (Hyp) => (Hyp*) [`Formalism.L2.Ker.reading_is_kernel`, `theta_coset_kernel`, `twist_lattice_kernel`,
  `kernel_comparison_holds`: PROOF-READ]. Kind (1): the implication is the one recorded in res:P7.S5.R11 (sentence after (Ad)) and
  res:P7.S5.R11.R1 (d); its justification is item (v) of the ledger of P7_S5_c, which belongs to that file (request filed in the
  closure report). Proof of L2 rewritten to say so; remark removed.
- L2.ledger (b) smoothness/algebraicity of translates. Kind (1): derived in res:P7.S5.R11.L8 from res:P6.S2.R03 and (Alg). Kept as a
  sentence of the proof.
- L3.ledger (a) partner identity |lambda_{tau*}(conj y)| = |lambda_tau(y)| at p = d [`GlobalTheory.KerStd.tauSg_invol_norm_conj_eq`:
  PROOF-READ; `GlobalTheory.T.partnerPlace_involutive_norm_conj_eq`: STATEMENT-READ, wrapper]. Kind (4): written in the proof of L3
  (sigma_g = phi_0 o gal^{-1}(g) from res:P3.S4.R02 (P1); (-1,1,0)(-1,-1,0) = iota_d; iota_d in the inertia group at d by
  res:P2.S1.R06 (v); same prime => same absolute value, as in res:P7.S5.R11.L2).
- L3.ledger (b) inertia at d [`Formalism.MainNotions.GlobalTheoryTheory.jnt_inertiaD`: PROOF-READ; it reduces to the host field
  `inertia_d`]. Kind (1): res:P2.S1.R06 (v).
- L3.ledger (c) identification of the partner coordinate with epsilon_q. Kind (3), checked: the partner is defined by the group element
  (-1,1,0) of {+-1}^2 x A (P2 conventions, P3.S4.R16a (3)); the Lean `inertia_d` gives ((1,-1),1), i.e. iota_d = (1,-1,0) of
  res:P2.S1.R06 (v), which confirms the order of the coordinates; `sgm_mul_cc` is (-1,1,0)(-1,-1,0) = iota_d.
- L5.ledger (i) unitary matrix for h_p = 0 [`GlobalTheory.KerStd.unitary_of_orthonormal`: PROOF-READ (body, 44 lines);
  `GlobalTheory.T.unitaryMatrix_of_orthonormal_localBasis_allPlaces`: wrapper]. Kind (4): written in the proof of L5 (a) from Steps 1-4
  and 6 of res:P7.S5.R11.L4 with z.1 = z; gamma(i,e) = g(e,i); unitary by eq. (P7S5c-hg).
- L5.ledger n_p = 1 for h_p = 0. Kind (3): by the definition of n_p in (C1) (ord(0) = 1); stated inline.
- L5.ledger (ii)-(vi). Kind (5), STILL OPEN: `GlobalTheory.T.subst_unitary_logarithmic_coordinates` (STATEMENT-READ; implementation
  `GlobalTheory.KerStd.HostLog.subst_unitary` PROOF-READ at top level: it rests on `Formalism.L2.Th1.C.unitary_inverse_identity` and
  `Formalism.L2.Th1.Top.CalcC_proof`, the curve-data calculus also left unreconstructed in P7.S5.R11),
  `exponentShape_of_integralClass_oneLetter` (STATEMENT-READ, 18 decl), `exists_unit_quotient_of_normOne_unramified_ultrametric`
  (STATEMENT-READ, 47), `stdSeries_orbit_coordinate_change_of_odd_inert` (STATEMENT-READ, 52), `integral_mvExp_sum_logS_of_odd_period`
  (STATEMENT-READ, 13). Top levels of `thetaExpansionRealPlaces_stdSer_of_adm` and `lattice_pairs_odd_degree_isometric`: PROOF-READ.
- L7.ledger (i) integral jets of p-combinations away from d. Kind (5), STILL OPEN; ledger rewritten with the chain read at top level:
  `integralJets_normalisedThetaCombinations_away_d.jetsAll`, `.term_jets` (PROOF-READ), `GlobalTheory.ThLoc.jetsIntegral_away_disc`
  (PROOF-READ), `GlobalTheory.ThLoc.latAt_all` (PROOF-READ, top level), `GlobalTheory.ThLoc.LatAt`, `GlobalTheory.ThLoc.Inputs`
  (definitions read); not reconstructed: `normalisedThetaFamily_normalised_all_places` (64), `goodModel_five`, `goodModelTwo_scaleOne`,
  `goodModelThree`, `jetsIntegral_three` (STATEMENT-READ).
- L7.ledger (ii) change of bases for integral jets [`GlobalTheory.T.integral_jets_realPlace_local_bases` (wrapper),
  `GlobalTheory.Proof.integral_jets_realPlace_local_bases.jetsIntegral_basR`,
  `GlobalTheory.Proof.IntegralEigenCombination.eigGen_integral_comb`, `GlobalTheory.EntryHomComb.entry_comb` (with `inv_mul_le_one`,
  `inv_mul_le_one'`, `coord_le_one`): PROOF-READ; `GlobalTheory.T.matrixUnit_integral_comb_embedded_homs`: wrapper]. Kind (4): new
  Lemma res:P7.S5.R13.L13; Step 3 of L7 now cites it.
- L7.ledger: Step 1 (`mod_three_eq_two_of_jacobiSym_neg_eq_one`), Step 4 (`kvalGe_zero_of_integral_jets.kvalGe_zero`), naming of the
  tie (`GL3Columns.KFTie`, fields `kf`, `kf_un` of the tied record). Kind (3): already complete in the text; the two pointers are kept
  in the ledger as identification only, the field names are recorded here.
- L8.ledger (i) local shape theorem at d. Kind (5), STILL OPEN; ledger rewritten with the chain read at top level
  (`GlobalTheory.Proof.shape_normalisedThetaCombinations_dualBases_at_d.shapeComb`, `.term_shape`: PROOF-READ); not reconstructed:
  `normalisedThetaFamily_normalised_all_places`, `goodModel_five` at d, `dualLocalBases_eigenframe_at_ramifiedPrime` (62).
- L8.ledger (ii) |lambda(c_D(tau))| = 1 at d [`GlobalTheory.EigenGenerator.norm_dgen_eq_one`, `norm_generator_eq_one`,
  `norm_coord_le`, `exists_vanishing`, `exists_sep`, `mul_mem_mmM`, `norm_padicEmbedding_le_one_of_mem_inverseHalfDifferent`,
  `UpperTheory.Ram.half_not_le`, `UpperTheory.Ram.inertiaK_trivial`: PROOF-READ]. Kind (4): new Lemma res:P7.S5.R13.L12 (for every
  prime l not dividing Q_S with l != q; uses res:P2.S1.R06 (iii), (v), res:P2.S1.R08 (i), res:P3.S4.R16a); L8 now cites it.
- L9.ledger: items for L9 (`kerEntTied_hyp`, 46 decl, and its six sub-statements), L10 (`duty_of_std`, 57, and five sub-statements),
  L11 (`unUnit_stdKer`, 44: `mtType_stdO`, `brRho_holds` 25, `kernelBasis_determinant_abs_at_place` 13, `KFTie.unUnit_of` 24 lines,
  `KFTie.norm_un`), and the records (H0), (H2), (H4), (H5), (H7). Kind (5), STILL OPEN: these concern records (readings of the kernels,
  column-side properties, the standard kernel datum, constructed entry data, top-pinnedness) that the paper describes by components and
  does not unfold (P14.S2.R30ab, R31b introduce the column inputs by components only). Newly read: `colSide_hyp`, `kerEntTied_hyp`,
  `hypotheses_of_base_hypotheses` (PROOF-READ, top level), `KerEntTied.Hyp`, `Hyp0`, `HypFree` (definitions), `duty_of_std`,
  `unUnit_stdKer`, `KerJ.unUnit_of_mtType`, `KFTie.unUnit_of` (PROOF-READ), `KerJ.MtType`, `GL3Theta.rhoThreeOf` (definitions;
  rhoThreeOf is the unit compatibility (U1)-(U3) of P6.S2.R02 (c)), `brRho_holds` (PROOF-READ, top level). The two projections
  "not located" in the draft are `Formalism.MainNotions.GL3Columns.KFTie.unUnit_of` and `.norm_un`.
- res:P7.S5.R13.ledger (i) (K2), images of the rational value vectors of constructed entry data [`GlobalTheory.PdvKm.vqTie_kerEntC`:
  PROOF-READ (75 lines); `kmapRat_kerEntC`, `kmapRat_of_vqAll`, `range_evC`, `WtDiv`, `nn`, `shh`, `KerEntTied.VQTie`: read]. Kind (5),
  STILL OPEN (the construction of the constructed entry data is described only in (H5)).
- res:P7.S5.R13.ledger (ii) (K3) [`KFiClose.kFi_of_tie`, 335 decl]. Kind (5), STILL OPEN.
- res:P7.S5.R13.ledger (iii) (K4) [`GlobalTheory.T.stab0_rec7_of_levelData`: STATEMENT-READ; hypotheses I.Ok, Pins, l, Z, LevelData].
  Kind (1): res:P7.S5.R19.L3 (P7_S5_e), whose proof uses of the column data only these; the (K4) paragraph of the proof of the theorem
  now cites it.
- res:P7.S5.R13.ledger: the note on the parameters upsilon^0, beta^0 is not a gap. Kind (3): moved to Remark res:P7.S5.R13.rem.

Sections B-E. B: proofs that leaned on the removed items rewritten (L2, L3, L5 (a), L7 Steps 2-3, L8, theorem (K4)); the remaining
references to ledgers point to the five rewritten remarks. C: no audit flags a proof repair for P7.S5.R13 (audit_P7_c:
`needs_proof_repair: none`); the referee report has no blocker. D: editors' items: see the closure report. E: no status sentence of the
kind "not yet written / planned / later installment" in the file; the phrases "forward reference to a definition" (P13.S1.R02,
P14.S2.R30ab, R31b) are factual and kept.

### DELEGATED TO THE FORMALIZATION (new pointers)
- `GlobalTheory.T.latticeJetsIntegral_iff_integralFrames` (STATEMENT-READ; implementation
  `GlobalTheory.Proof.latticeJetsIntegral_iff_integralFrames.jetsInt_frames` PROOF-READ, 29 lines): Taylor formula for a linear
  substitution and multilinearity of iterated directional derivatives; routine.
- `GlobalTheory.KerStd.tauSg_invol_norm_conj_eq` (PROOF-READ): identifies the formal proof of the partner identity, whose argument is
  written out in the proof of L3 (not a delegation).
- `GlobalTheory.T.stab0_rec7_of_levelData` (STATEMENT-READ): identifies the formal statement of res:P7.S5.R19.L3 and its hypotheses
  (not a delegation).
- In the ledger of L7 (identification only; L7.ledger removed in Pass 2): `GlobalTheory.Ggeo.AdmEntInt.mod_three_eq_two_of_jacobiSym_neg_eq_one` (PROOF-READ; Step 1 written in the text), `GlobalTheory.Proof.kvalGe_zero_of_integral_jets.kvalGe_zero` (PROOF-READ; Step 4 written in the text); both kept as identification pointers in L7.
- Pass 2 (`P7_S5_d` closing pass 2):
  - `Formalism.L2.Th1.D.shiftIP` (STATEMENT-READ; `ShiftIP` def PROOF-READ, dom=1; also delegated in `P7_S5_c.tex`): formal-group integrability check for shift-type logarithmic series `S_{\rm ev}(\rho)`.
  - `Formalism.L2.Th1.D.ipLemma` (STATEMENT-READ; `IPLemma` def PROOF-READ, dom=1): formal-group logarithm-exponential integrability equivalence producing `x_{r,\mathsf a,\mathsf b,\rho}`.
  - `Formalism.L2.KerInert.wa_main` (STATEMENT-READ, dom=7): identification pointer to the single-prime weak-approximation lemma proved in Step 2 of `res:P7.S5.R20.L5`.
  - `GlobalTheory.T.localNormalisation_transport_isometry` (STATEMENT-READ, dom=7): transport of fourfold local normalisation along an `H`-isometry by composition with `g_1`.
  - `Formalism.L2.AlgTh.local_norm_power` (PROOF-READ, dom=42, 43 lines): entrywise block-product compatibility of fourfold local normalisation over `{1..N'} \times {1..N}`.
  - `Formalism.L2.AlgTh.local_norm_intertwiner` (PROOF-READ, dom=19, 104 lines): relative-index `p`-coprimality bookkeeping for intertwiner composition (using `res:P7.S5.R05.L6` (a) and `res:P7.S5.R13.L20.ledger` (3)).
  - `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.RestC.chiFacUnit` (STATEMENT-READ; `ChiFacUnit` def PROOF-READ, dom=11): unit `p`-adic norm of the `\chi`-factor for locally standard lattices at `p`.
  - `Formalism.L2.Ker.KS.exists_cmOK` (PROOF-READ, dom=7): existence of CM quadruple parameters `(a_0,b_0,c_0,\lambda_0)` with `L(a_0,b_0,\lambda_0)=\Lambda_{\mathfrak c,\delta}`.
  - `GlobalTheory.FlatTaylorBridge.bridge` (STATEMENT-READ, dom=3, 25 lines): identification of `\lambda`-Taylor pushforward `T_\lambda` with the `\iota`-image of the complex Taylor series under `(Alg)`.
  - `Formalism.L2.Th1.GD.GramTransfer_of` (PROOF-READ, dom=7, 121 lines): bookkeeping expressing multiplication-ring coordinates in `\Z[\omega_d]` and conjugation modulo `\sqrt{-d}`.
  - `Formalism.L2.Th1.GD.FrameCompose_proof` (PROOF-READ, dom=3, 47 lines): matrix composition bookkeeping preserving norm `\le 1` and the Gram form.
  - `GlobalTheory.EmbSepUnram.exists_algEquiv` (PROOF-READ, dom=1, 12 lines): Galois restriction identity giving `\sigma \in \Gal(E_0/K')` with `\psi_1 = \psi_2 \circ \sigma`.
  - `GlobalTheory.InertiaPairs.inertia_pairs` (PROOF-READ, dom=14, 56 lines): identification pointer for the inertia-group generator pairs `(c_E,s_E,\delta_E)` derived in Step 1 of `L23`.
  - `GlobalTheory.Proof.IntegralEigenCombination.eigGen_integral_comb` (PROOF-READ, dom=1, 29 lines): linear-algebra extraction of `r_{z,k}\in\cO_{\C_d}` and `a_{z,k}\in\mathfrak b^{-1}` from `\ell_{\tau_z}(M)=\cO_M c_D(\tau_z)`.
  - `GlobalTheory.T.padic_norm_le_one_host_base_module_at_d` (PROOF-READ via `GlobalTheory.IntegralAtPlace.norm_le_one`, dom=3, 46 lines): `d`-adic integrality of `\mathfrak b^{-1}` via coprime `\cO_E`-denominators away from `d`.
  - `GlobalTheory.T.local_basis_unit_scalars_exist` (STATEMENT-READ, dom=6): unit-norm denominator clearing for adapted local basis matrices modulo `d`-commensurable lattices.
  - `GlobalTheory.T.dualFrame_columns_scaled_standard_vectors` (STATEMENT-READ, dom=2): finite Kronecker-delta summation verifying the frame matrix formula.
  - `Formalism.L2.Th1.GD.InertiaRam_proof` (PROOF-READ, dom=4, 57 lines read): norm-in-`d^\Z` bound `\abs{\mathrm{emb}(y-s_E(y))}\le\abs{\iota(\sqrt{-d})}` from `(y-s_E(y))/\delta_E` being `s_E`-fixed.
  - `GlobalTheory.T.dualFrame_hermitian_form_trace_real_places` (STATEMENT-READ, dom=2): trace formula for the hermitian pairing on real-place blocks.
  - `GlobalTheory.T.dual_local_bases_pair_dual_mod_root_minus_d` (PROOF-READ via `GlobalTheory.DFrame.dual_local_bases_pair`, dom=4, 45 lines): algebraic collapse of `(S3)`-dual row and column blocks modulo `\iota(\sqrt{-d})`.
  - `GlobalTheory.T.dualFrame_paired_blocks_diagonal_mod_root` (STATEMENT-READ, dom=6): Kronecker-delta assembly of row, column, and eigenvalue factors into `(E7)`.
  - `Formalism.L2.KerInert.pairing_fact` (PROOF-READ, dom=3, 19 lines): coprime scaling of torsion translates between `p`-commensurable lattices.

## CLOSURE (PASS 2)
Ledger remarks before Pass 2: 5 (`res:P7.S5.R13.L5.ledger`, `.L7.ledger`, `.L8.ledger`, `.L9.ledger`, `res:P7.S5.R13.ledger`).
Ledger remarks after Pass 2: 3 (`res:P7.S5.R13.L9.ledger`, `res:P7.S5.R13.L20.ledger`, `res:P7.S5.R13.ledger`).
Added lemmas: `res:P7.S5.R13.L14` through `res:P7.S5.R13.L24` (free in `label_index.tsv`, all `\Origin{F}`).
Build after final edit (`python -X utf8 "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S5_d.tex" --name P7_S5_d_close`):
OK, `pages=30` (19 before, +11 pages), `0` undefined control sequences, `0` multiply defined labels, `18` overfull boxes > 10pt (max 81pt), `165` undefined references (comprising 55 unique labels, 53 verified in `label_index.tsv` and 2 equation labels `eq:P7S5c-hg`, `eq:P7S5c-std` of `P7_S5_c.tex`).

Per item from Pass 1's 5 surviving ledgers:
1. `res:P7.S5.R13.L5.ledger` (all 5 remaining items (ii)-(vi)): RESOLVED, kind (4).
   - Lean PROOF-READ in full: `GlobalTheory.KerStd.thetaExpansionRealPlaces_stdSer_of_adm` (dom=44), `UpperTheory.lattice_pairs_odd_degree_isometric` (dom=117), `GlobalTheory.KerStd.HostLog.subst_unitary` & `unitaryInv_rect` (`SubstUnitaryLogarithmicCoordinates.lean:1-163`), `Formalism.L2.Th1.C.unitary_inverse_identity` & `unitary_invariance` & `Calc.cob_adj`, `GlobalTheory.T.exponentShape_of_integralClass_oneLetter` (`ExponentShapeOfIntegralClassOneLetter.lean:1-202`), `Formalism.L2.Th1.D.OneLetterHalf_of` (`AtVariableArtinHasseEqOneLog.lean:84-126`), `UpperTheory.exists_unit_quotient_of_normOne_unramified_ultrametric` & `NormSurjectiveFixedIntegers.main` (`ExistsUnitQuotientOfNormOneUnramifiedUltrametric.lean:1-368`), `KStar.Cstarloc.{exists_congr_one, exists_orthonormal_basis_unimodular, exists_norm_one}`, `UpperTheory.stdSeries_orbit_coordinate_change_of_odd_inert` (`StdSeriesOrbitCoordinateChangeOfOddInert.lean:1-283`), `UpperTheory.integral_mvExp_sum_logS_of_odd_period` (`IntegralMvExpSumLogSOfOddPeriod.lean:1-395`).
   - Using the curve-data/biextension lemmas `res:P7.S5.R11.L9`–`L14` proved in Pass 2 of `P7_S5_c.tex`, wrote five complete numbered lemmas `res:P7.S5.R13.L14` (unitary invariance of the integral host logarithm), `res:P7.S5.R13.L15` (theta expansion at real places for one-letter orbits), `res:P7.S5.R13.L16` (self-dual unit quotients for odd period), `res:P7.S5.R13.L17` (odd-inert orbit coordinate change), and `res:P7.S5.R13.L18` (theta product form from integral host logarithm of odd period). Proof of `res:P7.S5.R13.L5` rewritten to cite `L14`–`L18`; `L5.ledger` deleted.

2. `res:P7.S5.R13.L7.ledger` and `res:P7.S5.R13.L8.ledger`: `L7.ledger` and `L8.ledger` RESOLVED and removed, with the single genuinely deep cone (`locNormMM`: `unimodular_local_standard` 191 decl + `kappaAt` 87 decl + `TripleEighth_proof` 31 decl; `locNormMM` transitive reachcount 1,601) isolated cleanly into `res:P7.S5.R13.L20.ledger` inside new Lemma `res:P7.S5.R13.L20`.
   - Lean PROOF-READ in full: `GlobalTheory.GoodModelFive.{goodModel_five, intCurve_of_disc_one}`, `goodModelTwo_scaleOne`, `ModelThree.{goodModelThree, exists_model}`, `GlobalTheory.T.normalisedThetaFamily_normalised_all_places` / `ThLoc.latAt_all`, `ThLoc.LocStd.latAt_std`, `ThLoc.LocMM.locNormMM` (top-level + `Formalism.L2.Ker.KS.exists_cmOK`, `local_norm_power`, `local_norm_intertwiner`), `GlobalTheory.Proof.integralJets_normalisedThetaCombinations_away_d.{jetsAll, term_jets}`, `jetsIntegral_three`, `GramTransfer_of`, `FrameCompose_proof`, `GlobalTheory.EmbSepUnram.embSep`, `GlobalTheory.Proof.dualLocalBases_eigenframe_at_ramifiedPrime.eigenframe_at_d`, `GlobalTheory.InertiaPairs.inertia_pairs`, `GlobalTheory.Proof.IntegralEigenCombination.eigGen_integral_comb`, `GlobalTheory.IntegralAtPlace.norm_le_one`, `GlobalTheory.DFrame.{congr_at_d, dual_local_bases_pair}`, `Formalism.L2.Th1.GD.InertiaRam_proof`, `GlobalTheory.Proof.shape_normalisedThetaCombinations_dualBases_at_d.{shapeComb, term_shape}`, `Formalism.L2.KerInert.pairing_fact`.
   - Added `res:P7.S5.R13.L19` (integral models at `p>=5`, `2`, `3`), `res:P7.S5.R13.L20` + `res:P7.S5.R13.L20.ledger` (fourfold local normalisation at every prime), `res:P7.S5.R13.L21` (integral jets of `p`-combinations away from `d`, with `Assume (Alg)`), `res:P7.S5.R13.L22` (embedding separation `(ES)`), `res:P7.S5.R13.L23` (eigenframe from dual standard bases at `d`), and `res:P7.S5.R13.L24` (shape of `d`-combinations in dual standard bases at `d`, with `Assume (Alg)`). Proofs of `L7` (Step 2) and `L8` rewritten to cite `L21` and `L24`; `L7.ledger` and `L8.ledger` deleted.

3. `res:P7.S5.R13.L9.ledger` (`L9`, `L10`, `L11`, records `(H0),(H2),(H4),(H5),(H7)`): STILL OPEN, kind (5). Checked `P14_S2_i.closure.md` and `P14_S2_j.closure.md`: the Part XIV true-column input records remain defined by component summaries (`rem:P14.S2.R31b.ledger`) and `res:P7.S5.R11.LG` leaves `(Hyp)`/`(Hyp*)` readings open; unfolding the field-by-field record plumbing is out of scope of a single-section Pass 2 edit. Kept `res:P7.S5.R13.L9.ledger` intact.

4. `res:P7.S5.R13.ledger` (`(K2)` `vqTie_kerEntC`, `(K3)` `kFi_of_tie`): STILL OPEN, kind (5).
   - Lean PROOF-READ/inspected: `GlobalTheory.PdvKm.vqTie_kerEntC` (75 lines) and `GlobalTheory.KFiClose.kFi_of_tie` (dom=335), `KerTieEntire.kerTie_entire` (dom=6), `KerJ.FiCore.K_mem_Fi` (dom=80), `KerJ.term_law` (dom=242). Both unfold `ColIn` / `KerEntC` / `TC.Laws` / `KFi` record construction (335+ declarations in `kFi_of_tie`). Kept `res:P7.S5.R13.ledger`, updated per sibling closure reports: (a) removed references to deleted `.L5.ledger`, `.L7.ledger`, `.L8.ledger` and cited `.L9.ledger`, `.L20.ledger`; (b) stopped saying that `res:P6.S2.R07`, `res:P6.S2.R08` ledgers defer to Part VII (per `P6_S2.closure.md`).

5. Sibling closure requests applied:
   - `P7_S5_c.closure.md`: `res:P7.S5.R13.L2` proof now explicitly cites `res:P7.S5.R11.LG` as the open `(Hyp) => (Hyp*)` step.
   - `P7_S5_b.closure.md`: verified `P7_S5_d.tex` contains no wording treating `res:P7.S5.R05` (iii), (v), (vi) as conditional on `(L-c)`.
   - `P7_S2.closure.md`: `res:P7.S5.R13` (CM-c) updated from `the ledger remark of \cref{res:P7.S2.R10}, item~(1)` to `the curve dictionary \cref{res:P7.S5.R20.D1}~(d)`.
   - `P6_S2.closure.md`: updated `res:P7.S5.R13.ledger` wording (no longer claims `P6.S2.R07`/`R08` ledgers defer to Part VII).


## PASS 2 REFEREE
- Audited all 19 entries in `## CHANGED OR ADDED RESULTS` of `P7_S5_d.closure.md` against Lean (`rhq.py sig`/`src`, unfolding `CurveData`, `HostLog`, `OwOK`, `TrDual`, `IsPos`, `stdSer`, `chgB`, `ThLoc.Inputs`, `LatAt`, `LocNorm`, `kernel4`, `relIdx`, `EmbSep`, `IsDgen`, `IsEigenFrame`, `ShapeD`, `IotaExt`) and checked all 31 `\label{...}` definitions and all `\cref`/`\eqref` targets.
- Verified `DELEGATED TO THE FORMALIZATION` Pass 2 pointers (`ShiftIP`, `IPLemma`, `wa_main`, `localNormalisation_transport_isometry`, `local_norm_power`, `local_norm_intertwiner`, `chiFacUnit`, `exists_cmOK`, `bridge`, `GramTransfer_of`, `FrameCompose_proof`, `exists_algEquiv`, `inertia_pairs`, `eigGen_integral_comb`, `padic_norm_le_one_host_base_module_at_d`, `local_basis_unit_scalars_exist`, `dualFrame_columns_scaled_standard_vectors`, `InertiaRam_proof`, `dualFrame_hermitian_form_trace_real_places`, `dual_local_bases_pair`, `dualFrame_paired_blocks_diagonal_mod_root`, `pairing_fact`, `mod_three_eq_two_of_jacobiSym_neg_eq_one`, `kvalGe_zero`) and the `L20.ledger` declaration names and counts (`locNormMM` dom=33/reach=1,601, `unimodular_local_standard` dom=191, `Formalism.L2.Ker.KS.kappaAt` dom=87, `TripleEighth_proof` dom=31/reach=136).
- Repaired in `P7_S5_d.tex`:
  1. `L20`~(b): fixed reversed relative index (`[g_1(\Lambda^4):L_{\rm std}^4]_{\rm rel}` prime to $p$, `[L_{\rm std}^4:g_1(\Lambda^4)]_{\rm rel}\ne0`) and double-application of $g_1$ in `\mathbb K`.
  2. `L20` Step 2: replaced wrong `\cref{res:P7.S5.R05.L6}~(a)` citation for fourfold intertwiners with `\cref{res:P7.S5.R05.L5}~(c),~(f)`, clarified relative indices `[\mathrm{La}_1:\mathrm{La}_0]_{\rm rel}`, `[\mathrm{La}_2:\mathrm{La}_1]_{\rm rel}`, and added the uniqueness reason for `(\omega_B-\lambda_0 a_0)/2\in L_{\rm cm}`.
  3. `L21` ($p=3$): fixed reversed relative index `N_g:=[g_1(\Lambda_1^4):L_{\rm std}^4]_{\rm rel}`, added explicit `\iota` on the fourfold identity before `R05`~(v), and fixed `g_1^{-1}C` to `\iota(g_1^{-1})C=1_4\otimes M_{\rm frame}`.
  4. `L18`: added explicit parenthetical for period $\mathsf n$ and orbit action $z\mapsto z^{(1)}$ in place of $n_p$ and the Frobenius step in `D1`~(a).
  5. `L15`: fixed `r=\iota=1`, `X_0=X_1=\mathcal L(x)` -> `\nu=1`, `x_{0,1}=x_{1,1}=x`, and `\mathrm{ep}_0,\mathrm{ep}_z` -> `\upsilon_0,\upsilon_z`.
  6. `L17`: added `[\tau=\tau_z]` to the coordinate-change identity and distinguished trace-duality from its transpose.
  7. `L19`~(b): fixed coordinate change `(u_0^{-1},0,0,0)` -> `(u_0,0,0,0)` for `u_0=\iota(c')^{-1}`.
  8. `L23`: fixed `\mathcal A_{\mathsf j}L_1\subseteq L'_1` -> `(\mathbf c_{z_2}(\mathsf b_1)\mathbf r_{z_1}(\mathsf a_1)^\top)L_1\subseteq L'_1` and clarified cancellation of $z\ne(0,\alpha)$ in the trace sum.
- Post-repair build (`P7_S5_d_g`): `OK`, `pages=30`, `0` undefined control sequences, `0` multiply defined labels, `19` overfull boxes > 10pt (max 92pt), `166` undefined references (other sections / `P7_S5_c.tex` equations).

## AUDIT REPAIR

Job R1_P7_S5_d (proof repair after the statement audit `reviews/audit_C2P7_a.md`, unit `P7.S5.R13.L2`; statement EXACT, proof stale).

### res:P7.S5.R13.L2 (Kernel series are p-combinations) -- repaired, Ledger remark deleted

Lean declarations read:
- `GlobalTheory.Ggeo.KerComb.comb_of_tied` -- PROOF-READ (evenness of the ranks gives `admitted`; `transcendence_algebraic_eigen` from `AlgTAll` gives `TransAlg`; `p_w ∉ (t.O u μ).S` from `LevFree` and `t.O_S`; rewrite by the tie equalities `t.O_lat`, `t.O_Th`; close with `first_kernel_law_reading ... (hH u μ i hi)`).
- `Formalism.L2.Ker.first_kernel_law_reading` -- PROOF-READ (= `kernel_combination_form` applied to `reading_is_kernel`).
- `Formalism.L2.Ker.FirstKernelLawReading` -- STATEMENT-READ.
- `Formalism.L2.Ker.reading_is_kernel` -- PROOF-READ (`theta_coset_kernel` + `kernel_comparison_holds` + push along the seam: `push_opU`); `Formalism.L2.Ker.ReadIsKer` STATEMENT-READ.
- `Formalism.L2.Ker.kernel_combination_form` -- PROOF-READ; `Formalism.L2.Ker.KerCombOf` STATEMENT-READ.
- `Formalism.L2.Ker.KerEntTied.Hyp` -- STATEMENT-READ (`∀ u μ i, i < m → (t.rd u μ).Hyp t.seam t.amb t.B.tor (t.B.eNat t.χ) (t.O u μ).S i`), i.e. (Hyp) of `res:P7.S5.R11.R1` (d) at S_0 = S(u,μ) for every j < m.
- `Formalism.MainNotions.GL3Theta.IsKer` -- STATEMENT-READ (the conclusion of `reading_is_kernel`; coincides with the expansion required by (Hyp*)).

Printed results checked (statements read): `res:P7.S5.R11.L16` (P7_S5_c; its last assertion: (Hyp) at S_0 = S(u,μ) for all u, μ, j<m implies (Hyp*)), `res:P7.S5.R11.L8` (P7_S5_c; stated under (Alg) and (Hyp*)), `res:P7.S5.R11.R1` (d) (the form of (Hyp)), `res:P7.S5.R11.D1` (e) (reading hypothesis; notation N_j(κ) for the reading's lattices), (Hyp*) in `res:P7.S5.R11`.

What was added: the sentence "the implication from (Hyp) to (Hyp*) is recorded in R11.R1 (d) and remains open in Ledger res:P7.S5.R11.LG" (an undefined reference since the 1 Dec closure of P7_S5_c, and a false "open" claim) is replaced by an application of `res:P7.S5.R11.L16`: (Hyp) supplies the fields datum, seam, ambient datum and kernel readings r_{u,μ} with M_{j,c} = s(N_j(c)), Θ_j(c,c') = Θ_{r_{u,μ},s,A,j}(c,c') and the reading hypothesis at S_0 = S(u,μ); for each (u,μ) and i < m, L16 gives the finite expansion with coefficients algebraic and integral outside S(u,μ) and translations S(u,μ)-torsion modulo La(M_{i,c}, M_{i+1,c'}), which is (Hyp*); then `res:P7.S5.R11.L8` gives the conclusion. A parenthesis separates the reading's lattice N_j(c) from the rank N_j of this file. This is exactly the route of `comb_of_tied` (`first_kernel_law_reading` = `kernel_combination_form ∘ reading_is_kernel`). The Ledger remark `res:P7.S5.R13.L2.ledger` was deleted (no other file references it).

What remains: nothing for this result. Statement unchanged (the auditor's EXACT verdict agrees with the Lean).

Build: `python build_section.py ... --name P7_S5_d_rep`: OK, pages=30, 0 undefined control sequences, 0 multiply defined labels, 170 undefined references (other sections), 19 overfull boxes > 10pt (max 92pt).

## EDITORIAL, 2 DEC 2026

Job ED7_a. Brief: build/scratch_appx/edit_for/P7_S5_d.md.

### Appendix A citations
- `res:A.4.21` (order of the inertia group): cited in the proof of `res:P7.S5.R13.L22` in place of "Neukirch, I.9"; E_0/K' is a finite Galois extension of number fields, P | p, and p O_{E_0} is not contained in P^2, which is the "in particular" clause of the entry.

### Requests (list B)
- P6_S2 (pass 1), wording "which the ledgers of P6.S2.R07, R08 defer to this Part": already satisfied; `res:P7.S5.R13.ledger` now speaks of "two interface inputs of Part VII used in the deductions from" those results.
- P7_S2 (pass 1), cite `res:P7.S5.R20.D1` (d) for the curve dictionary: already satisfied ((CM-c) of `res:P7.S5.R13`).
- P7_S5_c (pass 1), cite R11.LG as the open step in `res:P7.S5.R13.L2`: obsolete; R11.LG was resolved and removed.
- P7_S5_c (pass 2), replace R11.LG by `res:P7.S5.R11.L16` / `res:P7.S5.R11.D1`: already satisfied (proof of `res:P7.S5.R13.L2`).

No printed statement changed. Build `P7_S5_d_ed2`: 0 undefined control sequences, 0 multiply defined labels.


## CLOSURE (PASS 3)
Ledger remarks before Pass 3: 3 (`res:P7.S5.R13.L20.ledger`, `res:P7.S5.R13.L9.ledger`, `res:P7.S5.R13.ledger`).
Ledger remarks after Pass 3: 2 (`res:P7.S5.R13.L9.ledger` shortened, `res:P7.S5.R13.ledger` shortened; `res:P7.S5.R13.L20.ledger` completely resolved and deleted after grepping all `P*.tex` files to confirm zero external references).
Added lemmas: `res:P7.S5.R13.L25` through `res:P7.S5.R13.L34` (all free in `label_index.tsv`, all `\Origin{F}`).
Build after final edit (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S5_d.tex" --name P7_S5_d_close3`):
OK, `pages=48` (30 before; +18 pages), `0` undefined control sequences, `0` multiply defined labels, `0` `Missing character` matches in `main.log`, `20` overfull boxes > 10pt (max 92pt, pre-existing; only one 13.9pt box in added lines), `223` undefined references (all verified in `label_index.tsv` or `eq:P7S5c-hg`, `eq:P7S5c-std` of `P7_S5_c.tex`). Zero non-ASCII bytes; CRLF line endings preserved (892/892 lines); all 280 unique Lean names in `\Lean`/`\LeanRef` verified present in `decls.sqlite`.

Per item from Pass 2's 3 open Ledger remarks:
1. `res:P7.S5.R13.L20.ledger` (all 3 pillars: `locNormMM`, `unimodular_local_standard`, `Formalism.L2.Ker.KS.kappaAt`, `TripleEighth_proof`, `UnitaryConstant_proof`, `kernelRatio`; total transitive reachcount 1,601 + 136): COMPLETELY RESOLVED, kind (4).
   - Lean PROOF-READ in full:
     * Pillar 1 (`L25`, `L26`): `Formalism.L2.Th1.H.IsQuadFn`, `IsQuadFn0`, `gaussSumEighthPower` (dom=5, using Lagrange's four-square theorem `res:A.1.16`), `degenerateGaussSum` (dom=1), `TripleData`, `TripleFormula`, `TripleFormula_proof` (dom=7), `TripleEighth_proof` (dom=31), `triplePhaseQuadratic` (dom=11), `TripleSumEighth_of`, `TripleConj_proof` (dom=9), `TripleEighth_of`.
     * Pillar 2 (`L27`, `L28`): `Formalism.L2.Th1.H.UnitaryData`, `UnitaryConstant`, `UnitaryConstant_proof` (dom=38), `UnitaryEighth_proof`, `UnitaryEighth_of`, `SelfDualCovolume_proof`, `UC.const_value` (dom=23), `cayleyGaussianIntegral`, `diagonalIntegral`, `unfoldingIntegral`, `kernelTermShift`, `KerPTh_of`, `fundamentalDomainExists`, `ud_isQuadFn`, `UnitaryGauss_of`, `cayleyDet`, `unitary_index`, `StdData`, `KernelRatio`, `KernelRatio_of`, `kernelRatio` (dom=3), `StdDataCm_proof`.
     * Pillar 3 (`L29`): `Formalism.L2.Th1.H.CmOK`, `PI.UnimodLocStd`, `unimodular_local_standard` (dom=191), `Formalism.L2.Th1.H.localStandard` (dom=192), `PI.UnitaryGroupMassFormula.UnimodLocStd.{target_of_key, stepB_of_key, stepC, exists_isometry_memLocalizedAt_single, exists_good_form, sat_std_of_all, keyRep_of_ram, keyStart_of_ram, rep_prim_pair, rep_unit_vec, rep_rep_modl, keyStartRam_of_unit, unitVecRam, descent_step, norm_square, keyNewton, rep_tau, keyExact, qrefl_to, rep_H_int, rep_zT_sat, comm_smul}`.
     * Pillar 4 (`L30` & `L20` assembly): `Formalism.L2.Ker.Base.KappaAt`, `Formalism.L2.Ker.KS.{kappaAt (dom=87), kappaAt_of, kappaAt_split, kappaAt_nonsplit_of, kappa_norm_nonsplit, core_coprime, core_rat, nonsplit_conj, det_unit_nonsplit, entries_in_K, det_in_K, unitary_det_gen, det_compare, good_stdLat_comp_extC, good_alt_ter, int_det, kappa_split, pi_dichotomy, conj_pi_not_mem, norm_pow_eq, rt_unit}`, `PI.UnitaryGroupMassFormula.UnitDetRoot.normOne`, `GlobalTheory.ExponentsFinite.yFinite` (dom=8), `GlobalTheory.ThLoc.LocMM.locNormMM` (dom=33), `Formalism.L2.Th1.H.KR.norm_mul_eq_one`.
   - Added complete numbered lemmas `res:P7.S5.R13.L25` (eighth powers of finite quadratic Gauss sums), `L26` (triple-intertwiner composition formula and eighth-root-of-unity scalar), `L27` (Cayley Gaussian integral and unitary pullback constant), `L28` (kernel ratio for two fourfold isometries), `L29` (local standardness of unimodular CM hermitian lattices), and `L30` (local $p$-adic norm identity for $\kappa_B$ and unitary determinants). Updated Step 2 and Step 3 of `res:P7.S5.R13.L20` to cite `L26`, `L28`, `L29`, `L30`, and `res:P6.S2.R08.L6`--`L7`; deleted `res:P7.S5.R13.L20.ledger`.

2. `res:P7.S5.R13.L9.ledger`:
   - Item `(L11)` (`GlobalTheory.KerJ.unUnit_of_mtType`, 41 of 44 decls): RESOLVED, kind (4).
     * Lean PROOF-READ in full: `GlobalTheory.KerJ.unUnit_of_mtType` (dom=41), `GlobalTheory.KerJ.MtType`, `GlobalTheory.T.rhoThreeOf_of_determinantCharacterFiniteOrderType`, `GlobalTheory.KerJ.RhoThree.{rhoThreeOf_of_mtType (dom=8), algebraic_modulus_one_of_finiteOrder_char}`, `GlobalTheory.KerJ.CharVal.{brRho_holds (dom=25), val_of, rhoVal_holds, nu_pow, nrmId_pow, root_eq}`, `GlobalTheory.KernelScalarUnit.{exists_pow_eq_span_normOne, normOne_pow (dom=5)}`, `Formalism.MainNotions.GL3Theta.{rhoOf, rhoOf', powRatAll_of}`, `GlobalTheory.T.kernelBasis_determinant_abs_at_place`, `GlobalTheory.SatakeUnitDeterminantBasis.detB` (dom=12), `GlobalTheory.DetBasisNorm.norm_det_eq_nrmId` (dom=10), `Formalism.MainNotions.GL3Columns.{KFTie, KFTie.UnIs, KFTie.unS, KFTie.unT, KFTie.cK, KFTie.un, KFTie.unUnit_of (24 lines), KFTie.norm_un (5 lines)}`.
     * Added complete Lemma `res:P7.S5.R13.L31` (unit pair scalars from determinant characters of finite-order type); updated `res:P7.S5.R13.L11` proof to cite `L31`.
   - Remainder of `(L11)` (`GlobalTheory.Pdv.UnStd.mtType_stdO`, 2 decls), `(L9)` (`GlobalTheory.kerEntTied_hyp`, 46 decls), and `(L10)` (`GlobalTheory.Pdv.duty_of_std`, 57 decls): STILL OPEN, kind (5) — depend on Part XIV true-column records (`TC`, `ColIn`, `ChIdx`, `ColSide`, `StdKer`, `TopPinned`) described by components in `res:P14.S2.R30ab`/`R31b`. Kept shortened `res:P7.S5.R13.L9.ledger`.

3. `res:P7.S5.R13.ledger`:
   - Item (i) `(K2)` (`frameWeightPolyDivByDet_proof`, `vqTie_kerEntC'`, `kmapRat_kerEntC'`): COMPLETELY RESOLVED, kind (4).
     * Lean PROOF-READ in full: `GlobalTheory.PdvKm.{WtDiv, frameWeightPolyDivByDet_proof (dom=10), dk_dvd_wtPol, gdet_pow_dvd_dualWeyl, gdet_pow_dvd_bidet, gdet_dvd_initMinor, gdet_dvd_sq, shapeDeg_last, frDet_ne_zero', vqTie_kerEntC (75 lines), vqTie_kerEntC', kmapRat_kerEntC, kmapRat_kerEntC' (dom=22), kmapRat_of_vqAll, kmapRat_of_vqU, range_evC, lamW, lam, nn, shh, clause1, natW_succ, sSharp_indep, sDiv_indep, VV_eq_WtPol}`, `Formalism.L2.Ker.{KerEntHyp, kerEntC, polV, evP, ValQ, evC, KerEntTied, KerEntTied.VQTie, KerEntTied.RK}`.
     * Added complete Lemmas `res:P7.S5.R13.L33` (determinant divisibility of weight polynomials, using `res:P5.S2.R11`~(a) and Step 4 of `res:P6.S2.R04`) and `res:P7.S5.R13.L34` (unfolding `polV`/`evP`/`ValQ`/`evC` of `kerEntC` and proving `vqTie_kerEntC'` and `(K2)` via `L32`, `L33`, `res:P6.S2.R04`, `res:P6.S2.R05`, `res:P6.S2.R08`~(i)).
   - Item (ii) `(K3)` entireness (`GlobalTheory.KerTieEntire.kerTie_entire`, 6 decls) and Fock ties (`t.unf`): RESOLVED, kind (4).
     * Lean PROOF-READ in full: `GlobalTheory.KerTieEntire.kerTie_entire` (dom=6), `GlobalTheory.KerFinEntire.{kerFin_entire (dom=5), differentiable_thC (dom=4), differentiable_opU (dom=1)}`.
     * Added complete Lemma `res:P7.S5.R13.L32` (entireness of the kernels of a tied kernel datum).
   - Item (ii) `(K3)` stabiliser kernel law (`GlobalTheory.T.classSum_term_law_stabiliser_target` = `GlobalTheory.KerJ.term_law`, 242 decls = `pairKernelLaw_of_finiteDatumLaw` 50 + `xiEntry_stab` + `xiCpl1_stab` + `lastStepDatum_law_topLevelStabilizer` 169, called inside `GlobalTheory.KFiClose.kFi_of_tie`, 335 decls): STILL OPEN, kind (5) — operates on un-unfolded Part XIV `ColSide`/`StabPin`/`ChIdx` reading records. Updated proof of `res:P7.S5.R13` and shortened `res:P7.S5.R13.ledger` to ONLY this single open item; updated `res:P7.S5.R13.rem` to list `L1`--`L34`.

### DELEGATED TO THE FORMALIZATION (Pass 3 new pointers)
All 35 new `\LeanRef` pointers added in Pass 3 (every declaration PROOF-READ; most serve as identification pointers for algebraic/bookkeeping verifications whose arguments are stated inline):
- `Formalism.L2.Th1.H.triplePhaseQuadratic` (PROOF-READ, dom=11): quadratic expansion, scaling, and `Triv`-invariance of `\psi_T` in `L26`.
- `Formalism.L2.Th1.H.TripleConj_proof` (PROOF-READ, dom=9): coset-count comparison of `Big <= Pairs` and `Big' <= Pairs'` giving `[\Lambda_1:\Lambda_1\cap\Lambda_3] T_{\rm sum} = [\Lambda_1:\Lambda_1\cap\Lambda_2] \overline{T'_{\rm sum}}` in `L26`.
- `Formalism.L2.Th1.H.unitary_index` (PROOF-READ): index formula `[\Lambda:\Lambda_A] = [\Lambda:\Lambda'] |\det A|^2` from real determinant of `A` on `\Z`-bases in `L27`.
- `Formalism.L2.Th1.H.cayleyGaussianIntegral` (PROOF-READ): factor-by-factor Gaussian integral evaluation `\int_V e^{-\pi H(Az,z)} d\mu = (\det A)^{-1}\int_V \mathrm{wt}\,d\mu` in `L27`.
- `Formalism.L2.Th1.H.KerPTh_of` (PROOF-READ): locally uniform convergence and theta-space membership of `\mathcal K(\cdot,w)` in `L27`.
- `Formalism.L2.Th1.H.fundamentalDomainExists` (PROOF-READ): existence of bounded measurable fundamental domain `D'` for `\Lambda'` in `L27`.
- `Formalism.L2.Th1.H.diagonalIntegral` (PROOF-READ): term-by-term torus character integration over `D'` in `L27`.
- `Formalism.L2.Th1.H.kernelTermShift` (PROOF-READ): algebraic completion of the square for `\alpha(x) U^H_x(K_z)(\delta^{-1}z)\mathrm{wt}(z)` in `L27`.
- `Formalism.L2.Th1.H.unfoldingIntegral` (PROOF-READ): unfolding `\sum_{y\in\Lambda'}` over `D'` by translation invariance of Haar measure in `L27`.
- `Formalism.L2.Th1.H.ud_isQuadFn` (PROOF-READ, dom=6): quadratic-pair and radical verification for `(\varphi_C, b_C)` on `\Lambda/\Lambda_A` in `L27`.
- `Formalism.L2.Th1.H.UnitaryGauss_of` (PROOF-READ, dom=10): application of `L25`~(a) to `(\varphi_C, b_C)` giving `\mathsf g(S)^8 = 1` in `L27`.
- `Formalism.L2.Th1.H.SelfDualCovolume_proof` (PROOF-READ): identification pointer for the specialisation `\delta = -\mathrm{id}_V` giving `\mu(D) = \int_V \mathrm{wt}\,d\mu` in `L27`.
- `Formalism.L2.Th1.H.cayleyDet` (PROOF-READ): determinant adjoint identity `\overline{\det A} = (-1)^{\dim_\C V}\det(\delta)\det(A)` in `L27`.
- `PI.UnitaryGroupMassFormula.UnimodLocStd.rep_H_int` (PROOF-READ): algebraic solution `H(u,v') = \kappa(n - c_2\bar\vartheta)` from `\im H(u,v'), \im H(\vartheta u,v') \in \Z` in `L29`.
- `PI.UnitaryGroupMassFormula.UnimodLocStd.rep_zT_sat` (PROOF-READ): `l`-saturation of the `T`-projected vector `z_T` in `L29`.
- `PI.UnitaryGroupMassFormula.UnimodLocStd.unitVecRam` (PROOF-READ): identification pointer for the ramified (`l=d`) unit-norm orthogonal vector step in `L29`.
- `PI.UnitaryGroupMassFormula.UnimodLocStd.norm_square` (PROOF-READ): descent on powers of `d` showing `Q_0 q_1 / p_1` is a square mod `d` in `L29`.
- `PI.UnitaryGroupMassFormula.UnimodLocStd.keyNewton` (PROOF-READ): quadratic Newton step algebraic check for `w' = (1-\varepsilon\tau)w` in `L29`.
- `PI.UnitaryGroupMassFormula.UnimodLocStd.keyExact` (PROOF-READ): algebraic secant verification `H(v,v) = H(f_{i_0}, f_{i_0})` in `L29`.
- `PI.UnitaryGroupMassFormula.UnimodLocStd.qrefl_to` (PROOF-READ): quasi-reflection isometry and commensurability verification in `L29`.
- `PI.UnitaryGroupMassFormula.UnimodLocStd.sat_std_of_all` (PROOF-READ): coordinate solution `N_j Q_0 v_j \in L_{\rm cm}` in `L29`.
- `PI.UnitaryGroupMassFormula.UnimodLocStd.comm_smul` (PROOF-READ): preservation of commensurability under scaling by `w_{u'}` in `L29`.
- `GlobalTheory.ExponentsFinite.yFinite` (PROOF-READ, dom=8): identification pointer for finite support of `q \mapsto y_q` in `L30`.
- `Formalism.L2.Ker.KS.rt_unit` (PROOF-READ): unit `p`-adic norm of `\iota(\varkappa_q)` for `q \ne p` in `L30`.
- `Formalism.L2.Ker.KS.core_rat` (PROOF-READ): equality `|s+t'r| = |s-t'r|` in non-split case in `L30`.
- `PI.UnitaryGroupMassFormula.UnitDetRoot.normOne` (PROOF-READ): integrality of `k_1^{4|\mathsf T|}\det(u)\det(F_p)^{-1}` and its inverse giving `|\iota(\det u)| = |\iota(\det F_p)|` in `L30`.
- `Formalism.L2.Ker.KS.pi_dichotomy` (PROOF-READ): `|f_1(\pi_p)| < 1` or `|f_2(\pi_p)| < 1` from `p \mid \pi_p\bar\pi_p` in `L30`.
- `Formalism.L2.Th1.H.StdDataCm_proof` (PROOF-READ): transport of `(S1)`--`(S5)` along the isometry `u` in `L20` Step 2.
- `GlobalTheory.KerJ.RhoThree.algebraic_modulus_one_of_finiteOrder_char` (PROOF-READ): root of a modulus-one algebraic number is algebraic of modulus one in `L31` Step 1.
- `GlobalTheory.KerJ.CharVal.val_of` (PROOF-READ): power-valuation extraction `|\widetilde\lambda(\varrho_i(t'))|^{k'} = \prod_\tau |\lambda_\tau(z)|^{-s^\sharp_i(\tau)}` in `L31` Step 2.
- `GlobalTheory.KerFinEntire.differentiable_opU` (PROOF-READ, dom=1): Heisenberg translation preserves entireness in `L32`.
- `GlobalTheory.KerWt.wtPol_le_tensor` (PROOF-READ): identification pointer to Steps 3--4 of `res:P6.S2.R04` for general `\nu` in `L33` Step 2.
- `GlobalTheory.PdvKm.range_evC` (PROOF-READ): quotient map `\operatorname{ev}_C` has the same range as `\operatorname{ev}_P` in `L34`~(a).
- `GlobalTheory.PdvKm.sSharp_indep` (PROOF-READ): `s^\sharp_j` is independent of `\mu` in `L34`~(a).
- `GlobalTheory.PdvKm.sDiv_indep` (PROOF-READ): `s^{\rm div}_j` is independent of `\mu` in `L34`~(a).


## REFEREE 3
Independent blind-unfolding Pass 3 referee audit of `P7_S5_d.tex` (private blind Lean notes at `paper/tex/build/scratch_ref3_P7_S5_d/blind_lean_notes.md`, written strictly before reading printed statements, `P7_S5_d.closure.md`, or `CLOSURE (PASS 3)`).

### Lean declarations read
- **STATEMENT-READ & field-by-field unfolded (Step 1 blind pass):**
  - `res:P7.S5.R13.L1`: `Formalism.MainNotions.DIV.Inh.{orbit_admissible_of_split_bound, five_le_of_class, orbOK_of_class, orbOK_iff}`, `Formalism.MainNotions.OrbitPlaces.{OrbitParityCond, OrbOK}`, `Formalism.MainNotions.G.{IsResidueClassZero, IsSg, HEv, nP, hP}`, `Formalism.BasicNotions.{primeClass, Host}`, `Formalism.HC.{HostRaw, HostRaw.small}`.
  - `res:P7.S5.R13.L25`: `Formalism.L2.Th1.H.{gaussSumEighthPower, GaussEighth, degenerateGaussSum, GaussDegenerate, IsQuadFn, IsQuadFn0, IsQuadFn.sum_sq_of_anti}`.
  - `res:P7.S5.R13.L26`: `Formalism.L2.Th1.H.{TripleFormula_proof, TripleFormula, TripleEighth_proof, TripleEighth, PsiQuadratic, TripleSumEighth, TripleConj, TripleData, tripleMu, tripleSum, psiT, Sesq, IsHerm, altE, IsSelfDual, dualLat, IsSemiChar, relIdx, IsReps, fixedBy, opU, inter}`.
  - `res:P7.S5.R13.L27`: `Formalism.L2.Th1.H.{UnitaryConstant_proof, UnitaryConstant, UnitaryEighth_proof, UnitaryEighth, SelfDualCovolume_proof, SelfDualCovolume, UnitaryData, AtMostLine, IsLat, Th, pullInv, IsPosDef, IsIsom, imgLat, cayC, phiC, bC, latA, gaussC, UnitaryIndex, UnitaryGauss, DetCayley, GaussQuad, DiagIntegral, UnfoldIntegral, wt, gq, kerP, kerK, UC.const_value}`.
  - `res:P7.S5.R13.L28`: `Formalism.L2.Th1.H.{kernelRatio, KernelRatio_of, KernelRatio, StdData, kernel4, stdH, stdLat, stdChar, F0, pow4, matH, blk4, slice}`.
  - `res:P7.S5.R13.L29`: `unimodular_local_standard`, `Formalism.L2.Th1.H.{localStandard, LocalStandard, CmOK, cmL}`, `Formalism.L2.Th1.F.{cmPair, scalePair, cmTheta}`, `PI.UnimodLocStd`.
  - `res:P7.S5.R13.L30`: `Formalism.L2.Ker.KS.{kappaAt, kappaAt_of, kappaAt_split, kappaAt_nonsplit_of, kappa_norm_nonsplit, det_compare, kappa_split, det_norm_nonsplit}`, `Formalism.L2.Ker.{Base, Base.KappaAt, Base.latA, Base.kappa, IsoK, IsoKG, IsoK.AtP, IsoK.detRel, SplitK, KapChoice, KapChoice.yP, KapChoice.kappa, KapChoice.YFinite}`, `GlobalTheory.ExponentsFinite.yFinite`.
  - `res:P7.S5.R13.L20`: `GlobalTheory.T.normalisedThetaFamily_normalised_all_places`, `GlobalTheory.ThLoc.LatAt`, `Formalism.L2.Th1.GD.LocNorm`, `Formalism.L2.AlgTh.hSc`, `Formalism.L2.Col.Fields`, `Formalism.L2.Ker.{Seam, Seam.Ok, Seam.laF, Seam.flatV, Base.eNat}`, `Formalism.MainNotions.TaylorLogMetric.{IsCurveIdeal, IsDiscriminantTwelfthRootOfIdealLattice, lamOf, IsChi, N1, admitted}`, `Formalism.L2.Th1.H.{alphaQ, qOf}`.
  - `res:P7.S5.R13.L23` (pre-existing statement checked after catching inverted-area bug in `L20`): `GlobalTheory.T.dualLocalBases_eigenframe_at_ramifiedPrime`, `Formalism.L2.Th1.GD.IsEigenFrame`.
  - `res:P7.S5.R13.L31`: `GlobalTheory.KerJ.{unUnit_of_mtType, MtType}`, `Formalism.L2.Ker.KerEntTied`, `Formalism.BasicNotions.{KerEnt, KerEnt.UnUnit}`, `Formalism.MainNotions.GL3Columns.{KFTie, KFTie.un, KFTie.unS, KFTie.unT, KFTie.cK, KFTie.UnIs}`, `Formalism.MainNotions.GL3Theta.LiftObj`.
  - `res:P7.S5.R13.L11`: `GlobalTheory.T.kernelPairScalars_isUnit_trueColumns`, `GlobalTheory.Mem.Col2.{TC, ColIn, ColIn.Ok, TC.Pins, TC.StdKer, TC.StdO, TC.Laws, TC.Later}`.
  - `res:P7.S5.R13.L32`: `GlobalTheory.KerTieEntire.kerTie_entire`, `Formalism.MainNotions.TaylorLogMetric.VC`.
  - `res:P7.S5.R13.L33`: `GlobalTheory.PdvKm.{frameWeightPolyDivByDet_proof, WtDiv}`, `Formalism.L2.Ker.{WtPol, IsBor, colSub, frDet}`.
  - `res:P7.S5.R13.L34`: `GlobalTheory.PdvKm.{vqTie_kerEntC', kmapRat_kerEntC', lam, lamW, nn, shh}`, `Formalism.L2.Ker.{KerEntTied.VQTie, KerEntTied.RK, kerEntC, KerEntHyp, polV, evP, ValQ, evC, extNu, twB, nuT}`, `Formalism.L2.DIV.VV`, `Formalism.BasicNotions.{DomWeight, DomWeight.detShift, DomWeight.natW, nablaSq}`, `Formalism.MainNotions.OrbitPlaces.KmapRat`.
  - `res:P7.S5.R13`: `GlobalTheory.PdvClose.at_of_true_columns`, `GlobalTheory.Pdv.{At, ColNorm, IsEntC, Duty}`, `Formalism.L2.KerInert.{AlgTAll, GenusOneModelExistsLattice, Rep.CurveDict, IntInert, IntFirst}`, `Formalism.L2.Ker.{Base.AlgT, KerEntTied.Adapted, AdaptedTh, KerEntTied.TopPinned, KerRead.IsChainTop}`, `GlobalTheory.Mem.Col2.ColIn.JetsIn`, `Formalism.MainNotions.OrbitPlaces.{Ent, Shape, EvenConditionsInert, EvenConditionsAtC, OrbitBoundWithoutOperator, JetIntegralityBis, ThetaKernelShapeAtD, ofKer, BeOK, ThetaExpansionAllPlaces, ShapeD}`, `GlobalTheory.KerJ.{ColSide, FormsPin}`.
- **PROOF-READ (Step 3 proof & ledger review):**
  - `Formalism.L2.Th1.H.{gaussSumEighthPower, degenerateGaussSum, TripleFormula_proof, TripleEighth_of, TripleConj_proof, SelfDualCovolume_proof, UnitaryConstant_proof, cayleyGaussianIntegral, unitary_index, KernelRatio_of, UnitaryGauss_of}`.
  - `unimodular_local_standard`, `PI.UnitaryGroupMassFormula.UnimodLocStd.{target_of_key, stepB_of_key, stepC, unitVecRam, norm_square, sat_std_of_all, qrefl_to}`.
  - `Formalism.L2.Ker.KS.{kappaAt, kappaAt_split, kappa_split}`, `GlobalTheory.ExponentsFinite.yFinite`, `GlobalTheory.ThLoc.LocMM.locNormMM`, `Formalism.L2.AlgTh.local_norm_intertwiner`.
  - `GlobalTheory.KerJ.{unUnit_of_mtType, RhoThree.rhoThreeOf_of_mtType}`, `Formalism.MainNotions.GL3Columns.KFTie.unUnit_of`, `GlobalTheory.Pdv.{unUnit_stdKer, UnStd.mtType_stdO}`.
  - `GlobalTheory.KerTieEntire.kerTie_entire`, `GlobalTheory.KerFinEntire.kerFin_entire`.
  - `GlobalTheory.PdvKm.{frameWeightPolyDivByDet_proof, dk_dvd_wtPol, gdet_pow_dvd_dualWeyl, gdet_pow_dvd_bidet, shapeDeg_last, frDet_ne_zero', vqTie_kerEntC, kmapRat_kerEntC'}`, `Formalism.GradedWeylDivisibility.{standardMonomialSpanDomain, StandardMonomialSpanDomain}`.
  - `GlobalTheory.PdvClose.at_of_true_columns`, `GlobalTheory.KFiClose.kFi_of_tie`, `GlobalTheory.KerJ.term_law`, `GlobalTheory.KFiMu0.memberForms_stable_of_reference_tuple`.
  - Verified all 35 new Pass 3 `\LeanRef` pointers via `rhq.py sig`, all declaration names/counts in `res:P7.S5.R13.L9.ledger` and `res:P7.S5.R13.ledger`, all `\cref`/`\eqref` targets, and zero dangling references to deleted `res:P7.S5.R13.L20.ledger` across all non-generated section files.

### Changes applied in `P7_S5_d.tex`
1. `res:P7.S5.R13.L20` (statement, `WRONG` -> repaired): fixed inverted area phrase `of area $\vol(\Lambda_{\mathfrak c,\delta})^{-1}$` to `of area $\vol(\Lambda_{\mathfrak c,\delta})$ (diagonal scaling $\vol(\Lambda_{\mathfrak c,\delta})^{-1}$, i.e.\ $H(z,w)=\vol(\Lambda_{\mathfrak c,\delta})^{-1}\sum_{\tau,\mathsf b,\mathsf a}z_{\tau,\mathsf b,\mathsf a}\bar w_{\tau,\mathsf b,\mathsf a}$)` matching `Formalism.L2.AlgTh.hSc` and `res:P6.S2.R03`.
2. `res:P7.S5.R13.L20` (proof Step 2, `major` -> repaired): fixed sign error $\omega_d(1-\omega_d)=-\tfrac{d+1}4\in2\Z$ to $\omega_d(1-\omega_d)=\tfrac{d+1}4\in2\Z$.
3. `res:P7.S5.R13.L23` (statement, pre-existing `WRONG` -> repaired): fixed identical inverted area phrase `of area $\vol(\Lambda_{\mathfrak c,\delta})^{-1}$` to `of area $\vol(\Lambda_{\mathfrak c,\delta})$ (diagonal scaling $\vol(\Lambda_{\mathfrak c,\delta})^{-1}$)`.
4. `res:P7.S5.R13.L26` (statement & proof, `minor` -> polished): added `$r\ne s$` to `all six relative indices $[\Lambda_s:\Lambda_r\cap\Lambda_s]$ ($1\le r,s\le 3$, $r\ne s$)` and noted in part~(a) that the calculations of `res:P6.S2.R08.L2`~(a),~(b) use no coordinates and hold on any complex vector space $V$.
5. `res:P7.S5.R13` (proof `(K3)`, `minor` -> repaired): separated `(F1)`--`(F2)` of `res:P6.S2.R07`~(ii) (from pinned forms `L10`~(d)) from the stabiliser kernel law (from `res:P7.S5.R13.ledger`) and noted that $\mu_0$ is used with $\mathrm{tw}$ matching the member forms at $\mu_0$ for `res:P6.S2.R07`~(iii).

Build (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S5_d.tex" --name P7_S5_d_g`): OK, `pages=48`, `0` undefined control sequences, `0` multiply defined labels, `0` `Missing character` lines, `0` non-ASCII bytes, CRLF preserved (892/892 lines).

## CLOSURE (fourth pass, 9 Dec 2026)

Ledger remarks before this pass: 2 (`res:P7.S5.R13.L9.ledger` with items (L9) `kerEntTied_hyp`, (L10) `duty_of_std`, (L11) `mtType_stdO`; `res:P7.S5.R13.ledger` with `classSum_term_law_stabiliser_target` = `GlobalTheory.KerJ.term_law`).
Ledger remarks after this pass: 2 (`res:P7.S5.R13.L9.ledger` rewritten: (L11) removed, (L9) reduced to the CM period-lattice integrality, which is outside the 46 declarations dominated by `kerEntTied_hyp`; (L10) unchanged except that the column-side properties of a standard kernel datum are now delegated; `res:P7.S5.R13.ledger` unchanged in content, its cross-reference updated).
Added: `res:P7.S5.R13.D2`, `res:P7.S5.R13.L35` to `res:P7.S5.R13.L41` (all labels checked free in `label_index.tsv` and in the file; all `\Origin{F}`).
Build `python "E:/Riemann Hypothesis/paper/tex/build_section.py" ".../P7_S5_d.tex" --name P7_S5_d_close4`: OK, 59 pages (48 before), 0 undefined control sequences, 0 multiply defined labels; undefined references only to labels of other files present in `label_index.tsv`, plus the two pre-existing `eq:P7S5c-hg`, `eq:P7S5c-std` of `P7_S5_c.tex`; overfull boxes > 10pt 27 (max 92pt, pre-existing). 0 non-ASCII bytes; CRLF preserved. All 371 Lean names in `\Lean`, `\LeanRef` and qualified `\texttt` of the file checked present in `decls.sqlite` (script `build/scratch_close4_P7_S5_d/checklean.py`).

### Item 1. `res:P7.S5.R13.L9.ledger` (L11): `GlobalTheory.Pdv.UnStd.mtType_stdO` (2 decl). Kind (4), WRITTEN.

Lean pasted from `rhq.py src`:
```
    77| theorem mtType_stdO {B : Base} {X : PreX B.toPre} (I : TC B X) (hok : I.Ok) (hp : TC.Pins B X) (l : I.Laws)
    78|     (Z : TC.Later B (I.cols l)) {Qp : I.ι → Finset ℕ} {O : ∀ u a, GL3Theta.LiftObj (I.rec7 l Z) ((I.rec7 l Z).chTw u a)}
    79|     (hO : I.StdO l Z Qp O) (u : (I.rec7 l Z).what₂.Word) (a : (I.rec7 l Z).what₂.Tup) : MtType u (O u a).mt := by
```
```
    24| theorem mtType_of_frame_mul {D : D7} {C : CharFrame D} (Dt : DtTied D C) (ξ : HChar D.host.E) {n : ℕ} (hn : 0 < n)
    25|     (hord : ξ.OrderDvd n) (mt : ℕ → D.Dt →* ℂˣ)
    26|     (h : ∀ (j : Fin D.R.m) a, IsFinIdele a → mt (j.1 + 1) (Dt.eDt a) = (C.mu0 j * ξ).1 a) (u : D.what₂.Word) :
    27|     MtType u mt := by
```
```
   141|   mt : ∀ u a, (O u a).mt = fun j => if 1 ≤ j ∧ j ≤ B.R.m then
   142|     (I.rec7 l Z).muTil j * (show (I.rec7 l Z).Dt →* ℂˣ from tildeQ B.host I.SQ (I.xi a)) else (I.rec7 l Z).muTil j
```
```
    29| def tildeQ (χ : HChar H.E) : DtQ H SQ →* ℂˣ :=
    30|   if h : KDq H SQ ≤ (χ.1.comp (finPartI H.E)).ker then QuotientGroup.lift (KDq H SQ) (χ.1.comp (finPartI H.E)) h else 1
```
(the line above is pasted from `rhq.py src GlobalTheory.Mem.Col2.tildeQ`, lines 29-30.)
- PROOF-READ: `GlobalTheory.Pdv.UnStd.mtType_stdO`, `GlobalTheory.Pdv.UnStd.mtType_of_frame_mul`, `GlobalTheory.KerJ.MtType`, `GlobalTheory.Mem.Col2.TC.StdO`, `GlobalTheory.Mem.Col2.TC.StdKer`, `GlobalTheory.Mem.Col2.TC.cf`, `Formalism.L2.Host.DtTied`, `Formalism.L2.Host.CharFrame`, `Formalism.L2.Host.IsMu0`, `Formalism.L2.Host.HChar.{HasInf, HasInfQ, IsUnitary, OrderDvd, inf}`, `Formalism.L2.Host.hcharSub`, `Formalism.L2.Host.eExp`, `Formalism.BasicNotions.HCParam` (field `e_int`), the `D7` fields `hcW_e`, `Dt`, `UO`, `e1Dt`, `muTil`, `GlobalTheory.Mem.Col2.TC.dtTied_true`, `GlobalTheory.Mem.Col2.dtIsoRational`, `GlobalTheory.Mem.Col2.{KDq, congQ, AtQ, DtQ, UOQ, e1Q, muTilQ, tildeQ, tildeQ_mk, KDq_anti, KDq_le_iff, KDq_le_ker_of_tame, ColIn.SQ, ColIn.Q_subset_SQ, Reads, Reads.orderDvd, exists_eq_div_conj}`, `GlobalTheory.Mem.Chr.{finPartI, finPartI_eq_self, locF, DetGroupModel.fin_diag, DetGroupModel.emb_conj}`, `GlobalTheory.Mem.KerDet.map_finPartI_locF`, `GlobalTheory.Mem.LevTwist.levOk_twists`, `GlobalTheory.Mem.ReadTwist.isTwist_of_reads`, `GlobalTheory.KerJ.CharModel.{eDt_finPart, isUnitary_of_orderDvd}`, `GlobalTheory.TypeValues.inf_eq_one`, `GlobalTheory.UnUnitCmp.Val.finUnit_pow`, `GlobalTheory.Pdv.unUnit_stdKer`.
- STATEMENT-READ: `GlobalTheory.CharFin.finite_order_of_small` (78 lines; the classical finite-order fact).
- Paper results read and cited: `res:P14.S2.R30ab` (c) (character frames, (CF1), infinity types), `res:P14.S2.R30ba.D3` (b)(iv) (determinant tie, field by field against `DtTied`), `res:P14.S2.R31b.L1` (a) (fields (1), (6), (8), (10), clauses (iii), (viii)), `res:P4.S3.R11d` (Step 4: construction of `D_t` and of the tie), `res:P3.S4.R01` (a), (c), `res:P3.S4.R01e` (X1).
- Action: added `res:P7.S5.R13.L35` (= `mtType_of_frame_mul`) and `res:P7.S5.R13.L36` (= `mtType_stdO`; statement unfolds the one field `StdO.mt` used, with the junk value of `tildeQ` made explicit and shown not to occur); proof of `res:P7.S5.R13.L11` now cites `L36` and `L31` (no Ledger reference); (L11) deleted from the remark.

### Item 2. `res:P7.S5.R13.L9.ledger` (L9): `GlobalTheory.kerEntTied_hyp` (46 decl, via `GlobalTheory.colSide_hyp`). Kind (4), WRITTEN, except one shared sub-engine outside the 46 (kind (5), kept).

Lean pasted from `rhq.py src`:
```
    24| theorem kerEntTied_hyp : ∀ (D : D7) (L : SizeData₂ D) (hT : GatTies D) (Gi : G.Inst D L) (Gl : G.LatInst D) (K : G.Consts) (Y : DivX D) (cX : ExtraC) (ex : Extra D L hT Gi Gl K Y cX) (t : KerEntTied ex), (∀ j, ∃ e, Formalism.L2.Col.IsMu0 t.Ch t.seam.σ₀ e j (t.glob.mu0 j)) → (∀ (j : Fin D.R.m) (v : IsDedekindDomain.HeightOneSpectrum (𝓞 t.X.E)), (∀ i, ((t.Pr.g i : ℕ) : 𝓞 t.X.E) ∉ v.asIdeal) → t.seam.σ₀ (t.Ch.muVal j v : t.X.K) = (((t.glob.mu0 j).val v : ℂˣ) : ℂ)) → (∀ μ k, D.host.g k ∉ Y.Qp μ) → t.TopPinned → t.Hyp := by
```
```
   555| def HypOfHyp0 : Prop :=
   556|   ∀ (D : D7) (L : SizeData₂ D) (hT : GatTies D) (Gi : G.Inst D L) (Gl : G.LatInst D) (K : G.Consts) (Y : DivX D) (cX : ExtraC)
   557|     (ex : Extra D L hT Gi Gl K Y cX) (t : KerEntTied ex), t.Hyp0 → t.HypFree → t.Hyp
```
```
    22| theorem g_not_mem_Qp (t : KerEntTied ex) (hC : GlobalTheory.KerJ.ColSide t) (μ : D.what₂.Tup) (k : Fin 2) : D.host.g k ∉ Y.Qp μ := by
```
```
   121| theorem mu_unit_of_conj (hconj : ∀ τ (x : X.E), X.embC σ₀ τ (star x) = starRingEnd ℂ (X.embC σ₀ τ x)) (hPr : Pr.Ok)
   122|     (hμ : IsMu0 Ch σ₀ e j μ) {P : HeightOneSpectrum (𝓞 X.E)} (k : X.Eˣ) {c : X.K}
   123|     (hc : σ₀ c = ((μ.locK P k : ℂˣ) : ℂ)) {p : ℕ} (hP : ((p : ℕ) : 𝓞 X.E) ∉ P.asIdeal) {w : HeightOneSpectrum (𝓞 X.K)}
   124|     (hw : ((p : ℕ) : 𝓞 X.K) ∈ w.asIdeal) : w.valuation X.K c = 1 := by
```
```
   244| theorem intOff_volN_inv {K : Type} [Field K] (σ : K →+* ℂ) {S : Finset ℕ} {P : HeightOneSpectrum (𝓞 E)} (hq : SNum S (qOf P))
   245|     {n c : ℕ} (e : ℕ → ℤ) (q : ℕ) (C : Subgroup (Sp E (n + c) ≃ₗ[E] Sp E (n + c))) :
   246|     IntOff S (σ (Loc.volN K C (Loc.N1 E n c ⊓ stabL E _ (LocE.sclLat P q (n + c) e)))⁻¹) := by
```
```
    13| theorem index_eq_prime_pow {G : Type*} [Group G] (H : Subgroup G) [H.FiniteIndex] {p : ℕ} (hp : p.Prime)
    14|     (hroot : ∀ (g : G) (m : ℕ), m.Coprime p → g ^ m ∈ H → g ∈ H) : ∃ k, H.index = p ^ k := by
```
```
   189| def HfInt (T : Tor D) (La' : AddSubgroup (VC D N N')) : Prop :=
   190|   ∀ x ∈ La', ∀ y ∈ La', ∃ a b : ℤ, Even (a - b) ∧
   191|     Hf D T x y = (((a : ℝ) / Real.sqrt D.host.d : ℝ) : ℂ) + (b : ℂ) * Complex.I
```
(`HfInt` pasted from `rhq.py src Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.IO.HfInt`.)
- PROOF-READ: `GlobalTheory.T.kernelEntries_hyp_of_columnSideProperties`, `GlobalTheory.colSide_hyp`, `GlobalTheory.kerEntTied_hyp`, `GlobalTheory.KerJ.ColSide`, `GlobalTheory.KerJ.ColSideHyp.g_not_mem_Qp`, `Formalism.L2.Col.Chars.Tied`, `Formalism.L2.Col.IsMu0`, `GlobalTheory.T.kernelDatum_periodLatticeIdeal_fg_of_heckeCharacters`, `GlobalTheory.kernel_datum_of_hecke_character_values`, `GlobalTheory.T.kernelDatum_periodIdeal_fg_and_selfDual`, `GlobalTheory.TieLat.{tie_AA_fg_and_sd, tie_sd, tie_AA_fg, isSdLat_of_transport, span_fg_of_denom}`, `GlobalTheory.T.{isIntegralOffPrimes_matrixStepEntryData, precedingStepDatum_integral_away_from_levels, lastStep_data_integralAwayFrom_levels, integralAwayFrom_moved_localDatum, lastStepKernelData_integral_awayFromLevels}`, `GlobalTheory.KerTie.{intOff_xiEntry, intAt_chArg_of_omPhi, sNum_qOf_rowSG, muq_intOff}`, `GlobalTheory.KerTie.MuqUnit.{mu_unit_of_conj, mu_core_of_conj, intOff_of_val, exists_coprime_mul_isIntegral, dvd_absNorm_of_mem, embC_star}`, `GlobalTheory.TamePow.exists_pow_locK_mul_inf`, `GlobalTheory.OmPhiInt.{intOff_omPhi, unitV_intOff, locChar_intOff, intOff_of_sq_nat, intOff_zpow', one_lt_qOf}`, `GlobalTheory.UnipVol.{intOff_volN_Cbe, intOff_volN_inv, relIndex_prime_pow, index_eq_prime_pow, stab_root, stab_fwd, smul_mem_of_pow, exists_one_add_X_pow, exists_pow_expansion, unipotent_level_nilpotent}`, `GlobalTheory.PhiRootVal.{phi_intOff, phiAt_root, RootOrZero}`, `GlobalTheory.xiCpl1_intOff`, `GlobalTheory.CplTwoInt.{xiCpl2_intOff_tied, xiCpl2_intOff, ftY_intOff}`, `GlobalTheory.TopInt.{topInt, xiTop_intOff}`, `GlobalTheory.hypFree_of_top_int`, `Formalism.L2.Ker.{hypotheses_of_base_hypotheses, HypOfHyp0, ambient_of_hypotheses, AmbOfHyp, level_structure_counting, LevSNum, SNum, gluing_lattice_eq, lattice_integral_gluing, finite_index_of_fg, period_lattice_finitely_generated, half_periods_torsion, HalvesTor, IntOff, KerRead, KerRead.Hyp, KerRead.IsChain, KerRead.IsChainTop, KerRead.TopPinAt, KerEntTied, KerEntTied.amb, KerEntTied.Hyp, KerEntTied.Hyp0, KerEntTied.HypFree, KerEntTied.TopPinned, KerEntTied.TopInt, Amb, ambOf, LamC, perO, levC, Base.QIntAll}`, `Formalism.L2.Col.{cAof, cBof, XiTop, XiTopG}`, `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.rational_integrality_link`.
- STATEMENT-READ: `GlobalTheory.UnipVol.div_sclLat`, `GlobalTheory.GO.ChRoot.psi_root`, `Formalism.L2.Ker.{relIdx_ne_zero_of_tor, perO_fg}`, `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.{hermitian_form_integral_values, HfIntRec, LinkQInt, IO.HfInt}` (and the sizes `HfIntRec_of_gen` dom 9, `HfArithRec_of_int` dom 30, `hermitian_pairing_integral` dom 26).
- Paper results read and cited: `res:P13.S2.R10.D1` (a)-(d) (`Xi_Entry`, `Xi_Cpl1`, `Xi_Cpl2`, `ChPt`, `Y`, `RowPt`, `til_u`, `c_A`, `c_B(u)`, `vol_N`, `Xi_at`, `E_1`, `om`, `Phi_GS`, `Psi_at`, `Phi_top`, `ft_Y`, induced ambient datum), `res:P7.S5.R11.D1` (c)-(e), `res:P7.S5.R11.R1` (d), `res:P6.S2.R03` (b), `res:P14.S2.R31b.L1` (a)(iii), (xi); `res:P13.S2.R10.L13` (b) (identification `A_0 = b^{-1}`).
- Checked that no other file proves the integrality of the Riemann form on `La(L,L')`: `P7_S5_e` cites `hermitian_form_integral_values` and `self_dual_lattice` only by `\LeanRef`; `res:P7.S5.R19.L27` assumes self-duality as a hypothesis; `res:P13.S2.R10.L13` (c) appeals to "basic-family lattice properties" of `res:P6.S2.R03.rem`, which that remark does not state. Kept as kind (5).
- Action: added `res:P7.S5.R13.D2` (chain readings, top chains, top datum `Xi_Top`; unfolds `KerRead`, `IsChain`, `IsChainTop`, `TopPinAt` and the fields `rd`, `rd_chain`, `Q_rec`, `O_S`, `O_lat`, `O_Th` of `KerEntTied`), `L37` (= `g_not_mem_Qp`), `L38` (= `mu_unit_of_conj`; stated with fewer hypotheses than the formal `IsMu0`, a correctly proved stronger form, said in the statement), `L39` (= `intOff_volN_inv`), `L40` (= `intOff_xiEntry`, `xiCpl1_intOff`, `xiCpl2_intOff_tied`, `xiTop_intOff`; part (b) for `Xi_Top` is stated only at the top step, where `D2` defines it; the formal `xiTop_intOff` holds at every step), `L41` (= `hypotheses_of_base_hypotheses`); proof of `res:P7.S5.R13.L9` rewritten (no "outline"; cites `L37`, `L40`, `L41`); the remaining input (integrality of the Riemann form of CM period lattices) is the new item (L9) of the remark.

### Item 3. `res:P7.S5.R13.L9.ledger` (L10): `GlobalTheory.Pdv.duty_of_std` (57 decl). Kind (5), STILL OPEN, narrowed.
- PROOF-READ: `GlobalTheory.Pdv.duty_of_std`, `GlobalTheory.T.columnSide_properties_trueColumns`, `GlobalTheory.Pdv.colSide_of_std`, `GlobalTheory.Pdv.colSide_of_choices`, `GlobalTheory.Pdv.ColNorm`, `GlobalTheory.T.standardKernelData_with_standardBaseLevels`, `GlobalTheory.Pdv.stdKer_stdRd`, `GlobalTheory.Mem.Col2.TC.kerRd_Th`, `GlobalTheory.T.coefficientFieldCondition_of_standardKernelComparison`, `GlobalTheory.Pdv.rk_of_std`, `GlobalTheory.T.trueKernelJets_mul_detCharacters_mem_coefficientField`, `GlobalTheory.Mem.Col2.TC.rho_jet_mem` (first 25 lines), `GlobalTheory.Mem.Col2.ColIn.JetsIn`.
- Finding: the column-side properties of a standard kernel datum (`colSide_of_choices`) are a clause-by-clause reading of `I.Ok` and `ColNorm` (no idea in it): delegated by a pointer in the proof of `res:P7.S5.R13.L10` (a). The other parts are real: `kerRd_Th` (the standard readings push to the standard kernels, through `chiRec_lat`), `topChain` (dom 12), `rho_jet_mem` (lattice-sum identity `latSum_thInd_eq_thC` between the coset theta functions of (H2) and the kernels), and `trueChain_stabilizers_eq_standardBaseLevel_points` (40). Not written in this run; the remark lists them with sizes.

### Item 4. `res:P7.S5.R13.ledger`: `GlobalTheory.T.classSum_term_law_stabiliser_target` = `GlobalTheory.KerJ.term_law` (242 decl). Kind (5), STILL OPEN (not started in this run; the run went to the three smaller entry points). Remark text updated only to stop citing `L11` through `L9.ledger`.

### Editors' item: wording of (H1) of `res:P7.S5.R13` and of the column-side properties in `res:P7.S5.R13.L9`.
Lean pasted from `rhq.py src GlobalTheory.Pdv.ColNorm`:
```
    13| def ColNorm : Prop :=
    14|   ∀ a, B.R.m ≤ (I.cst a).A ∧ (I.cst a).M ≤ B.R.m ∧
    15|     ∀ j, j ≤ B.R.m - 2 + 1 → ∀ (b : (I.idx a).β j) (P : rowSG (B.primes X) I.sel (I.tup a)), P.1 ∈ (B.primes X).vGs → (I.idx a).h j b P = 1
```
and from `GlobalTheory.KerJ.ColSide`, field `repOne : ∀ μ j, j ≤ t.m2 + 1 → ∀ (b : (t.idx μ).β j) (P : rowSG t.Pr t.sel (t.tup μ)), P.1 ∈ t.Pr.vGs → (t.idx μ).h j b P = 1`. The printed texts said "index characters take the value 1"; the objects are the automorphisms `h_{j,b,P}` of the chain-index package (field (10) of `res:P14.S2.R31b.L1` (a)). Both statements reworded to "the automorphisms $h_{j,b,P}$ ... are the identity at the places $P\in v_g$ ... for $j\le m-1$". No change of mathematical content intended beyond making the object precise.

### DELEGATED TO THE FORMALIZATION (fourth-pass new pointers)
- `GlobalTheory.KerJ.CharModel.eDt_finPart` (PROOF-READ): a tie kills infinite ideles, so `e_Dt(a)=e_Dt(a_fin)`.
- `GlobalTheory.UnUnitCmp.Val.finUnit_pow` (PROOF-READ): classical finite order of a continuous unitary character on the finite unit ideles, proved from scratch (kind (2)).
- `GlobalTheory.Mem.Col2.exists_eq_div_conj` (PROOF-READ): explicit Hilbert 90 for `U_1(E)`; the two cases are written inline.
- `GlobalTheory.Mem.Chr.DetGroupModel.fin_diag` (PROOF-READ): `chi(diag(k)_fin)=chi(k_inf)^{-1}` from triviality on principal ideles.
- `GlobalTheory.TypeValues.inf_eq_one` (PROOF-READ): finite-order Hecke character trivial on `k_inf` (n-th roots at complex places); argument inline.
- `GlobalTheory.Mem.Col2.TC.dtTied_true` (PROOF-READ, with `dtIsoRational`): the quotient map is a determinant tie; clause-by-clause reading of the construction of `res:P4.S3.R11d` Step 4.
- `GlobalTheory.Mem.Col2.Reads.orderDvd` (PROOF-READ): `xi^n=1` from `tup^n=1` via the Hecke reading.
- `GlobalTheory.Mem.ReadTwist.isTwist_of_reads` (PROOF-READ): triviality on F, tameness and the ramified places of `xi` read off from `tup`; identification pointer for an inline argument.
- `GlobalTheory.Mem.Col2.KDq_le_ker_of_tame`, `GlobalTheory.Mem.Col2.KDq_anti`, `GlobalTheory.Mem.LevTwist.levOk_twists` (PROOF-READ): identification pointers for the generator-by-generator check of Step 3 of `L36`.
- `GlobalTheory.TamePow.exists_pow_locK_mul_inf`, `GlobalTheory.KerTie.MuqUnit.mu_core_of_conj` (PROOF-READ): identification pointers for Steps 1, 2 of `L38` (argument inline).
- `GlobalTheory.UnipVol.unipotent_level_nilpotent` (PROOF-READ): `(g-1)^{c+1}=0` on `N_1` from the flag conditions.
- `GlobalTheory.UnipVol.div_sclLat` (STATEMENT-READ): scaled lattices are saturated away from `P`; immediate from the definition.
- `GlobalTheory.UnipVol.smul_mem_of_pow`, `stab_root`, `stab_fwd`, `index_eq_prime_pow`, `relIndex_prime_pow` (PROOF-READ): identification pointers for (iii), (iv) of `L39` (argument inline).
- `GlobalTheory.KerTie.sNum_qOf_rowSG` (PROOF-READ): prime divisors of `q_P` lie in `S(u,mu)`.
- `GlobalTheory.PhiRootVal.phi_intOff` (PROOF-READ, `phiAt_root` STATEMENT-READ): test-function values are 0 or roots of unity (products of character values).
- `GlobalTheory.GO.ChRoot.psi_root` (STATEMENT-READ): `psi_P(x)^{q^D}=1` when `q^D x` is P-integral; additivity of `psi_P`.
- `GlobalTheory.CplTwoInt.ftY_intOff` (PROOF-READ): `ft_Y` values good, from `psi_root` and the depth conditions.
- `GlobalTheory.KerTie.MuqUnit.intOff_of_val` (PROOF-READ): units at all primes over p not in S give integrality outside S (clearing denominators).
- `GlobalTheory.KerTie.muq_intOff`, `GlobalTheory.OmPhiInt.intOff_omPhi`, `GlobalTheory.UnipVol.intOff_volN_Cbe`, `GlobalTheory.KerTie.intOff_xiEntry`, `GlobalTheory.xiCpl1_intOff`, `GlobalTheory.CplTwoInt.xiCpl2_intOff_tied`, `GlobalTheory.TopInt.xiTop_intOff` (PROOF-READ): identification pointers for the factor-by-factor argument written in `L40`.
- `GlobalTheory.KerTie.intAt_chArg_of_omPhi` (PROOF-READ): support conditions of the test functions plus depth bounds give `q_P^{D_P} chArg(y)` P-integral when `omPhi(y)!=0`; a check of the support clauses (`omPhi_bdd_type`, `boundQ`, `depthQ'`).
- `Formalism.L2.Ker.ambient_of_hypotheses` (PROOF-READ): `sc` and `e_A` of the induced ambient datum, by definition.
- `Formalism.L2.Ker.level_structure_counting` (PROOF-READ): `l_rd` is S-supported.
- `Formalism.L2.Ker.gluing_lattice_eq` (PROOF-READ): generator-by-generator inclusion, written inline.
- `Formalism.L2.Ker.lattice_integral_gluing` (PROOF-READ): identification pointer; uses the open CM-lattice integrality (cited to the Ledger in the text).
- `Formalism.L2.Ker.perO_fg` (STATEMENT-READ), `period_lattice_finitely_generated` (PROOF-READ), `half_periods_torsion` (PROOF-READ), `relIdx_ne_zero_of_tor` (STATEMENT-READ), `finite_index_of_fg` (PROOF-READ): finite generation and the torsion relations, argument inline.
- `GlobalTheory.TieLat.tie_AA_fg_and_sd` (PROOF-READ): `a_A` finitely generated (denominator) and self-duality transported along the seam.
- `GlobalTheory.kernel_datum_of_hecke_character_values`, `GlobalTheory.TopInt.topInt`, `GlobalTheory.hypFree_of_top_int`, `GlobalTheory.kerEntTied_hyp` (PROOF-READ): identification pointers for the steps of the proof of `L9`.
- `GlobalTheory.Pdv.colSide_of_std` (PROOF-READ, with `colSide_of_choices`): clause-by-clause reading of `I.Ok` and `ColNorm`.

## CLOSURE (fourth pass, 9 Dec 2026), second run

Follow-up run of the fourth pass (the first run is the section above). Ledger remarks before this run: 2 (`res:P7.S5.R13.L9.ledger` with items (L9) CM period-lattice integrality and (L10) `duty_of_std` less the column-side properties, i.e. four entry points; `res:P7.S5.R13.ledger` with `term_law`). Ledger remarks after this run: 2 (`res:P7.S5.R13.L9.ledger` rewritten: item (L9) closed by the new `res:P7.S5.R13.L42`; of the four (L10) entry points, `trueChain_complexForms_stabiliser_law` closed (kind (3), proof of `L10` (d)) and `standardKernelData_with_standardBaseLevels` closed (kind (4), new `L43`, `L44`); `coefficientFieldCondition_of_standardKernelComparison` and `trueChain_stabilizers_eq_standardBaseLevel_points` kept; `res:P7.S5.R13.ledger` unchanged in content, its cross-reference now names `L10` only).
Added: `res:P7.S5.R13.L42`, `res:P7.S5.R13.L43`, `res:P7.S5.R13.L44` (labels checked free in `label_index.tsv` and in the file; all `\Origin{F}`). Changed (proof only): `res:P7.S5.R13.L41` (the integrality of `Lambda_C` now cites `L42`), `res:P7.S5.R13.L10` (parts (c), (d)). Changed (remarks): `res:P7.S5.R13.L9.ledger`, `res:P7.S5.R13.ledger` (cross-reference), `res:P7.S5.R13.rem` (lemma list).
Build `python "E:/Riemann Hypothesis/paper/tex/build_section.py" ".../P7_S5_d.tex" --name P7_S5_d_close4`: OK, 66 pages (59 before this run), 0 undefined control sequences, 0 multiply defined labels; undefined references only to labels of other files present in `label_index.tsv`, plus the pre-existing `eq:P7S5c-hg`, `eq:P7S5c-std` of `P7_S5_c.tex`; overfull boxes > 10pt: 32 (27 before; max 92pt, pre-existing). 0 non-ASCII bytes, CRLF kept (0 bare LF). All 435 Lean names of the file checked present in `decls.sqlite` (`build/scratch_close4_P7_S5_d/checklean.py`).

Lean pasted from `rhq.py src` (scratch file `build/scratch_close4_P7_S5_d/paste1.txt`):
```
[def] Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.HfIntRec  (Formalism/LocalToGlobal/GlobalTheory/GL3/PIopNorm.lean:534-539, dom=1)
   534| def HfIntRec : Prop :=
   535|   ∀ D : D7, ∀ cc : Ideal (𝓞 D.host.K), IsCurveIdeal D cc → ∀ δ : ℂ, IsDiscriminantTwelfthRootOfIdealLattice D cc δ → δ ≠ 0 →
   536|     ∀ N N' (L : Submodule (𝓞 D.host.E) (Fin N → D.host.E))
   537|       (L' : Submodule (𝓞 D.host.E) (Fin N' → D.host.E)), admitted D N N' L L' →
   538|       HfInt (tor0 D cc δ) (La D (tor0 D cc δ) L L')
[theorem] Formalism.L2.Col.xiTopTilQ_holds  (Formalism/LocalToGlobal/Columns/ChainTopTilQ.lean:43-155, dom=10)
    43| theorem xiTopTilQ_holds (hX : X.Ok) (hPr : Pr.Ok) (hc : cst.Ok) {m2 : ℕ} (hm : R.m = m2 + 2) (u : Pr.Word)
    44|     (hpi : ∀ w : rowSG Pr sel mu, Pr.piT u ∉ w.1.asIdeal)
    45|     (p : ChPt (R := R) sel mu u (m2 + 1)) (Y : Set (Sp X.E (R.N (m2 + 1)))) (d : RowPt Pr R sel mu)
    46|     (p' : DecoF X.E (R.N R.m) (Pr.vT u) Pr.vGs (QE sel (mu : Chr X.F X.E X.K))) (hp' : p'.deco = tilC sel mu u d)
    47|     (hfr : ∀ (P : HeightOneSpectrum (𝓞 X.E)) (hP : P ∈ QE sel (mu : Chr X.F X.E X.K)),
    48|       p'.fr ⟨P, hP⟩ = (Sc.Fr.topFrA (R := R) sel mu u (Finset.subset_union_left : Pr.vGs ⊆ rowSG Pr sel mu)
    49|         (fun P hP => Finset.mem_union_right _ hP)).fr ⟨P, hP⟩ d)
    50|     (hY : Y ∈ ybSet sel mu cst p.deco.1.N) :
    51|     XiTopG Ch sel mu cst (m2 + 1) R.m (R.N R.m) p Y p' = XiCpl2 Ch sel mu cst m2 p Y d := by
        ... (103 more lines; use --max)
[def] GlobalTheory.Mem.Col2.TC.kerRd  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/KernelEntriesCompatibleTrueColumns.lean:80-86, outside-cone)
    80| def kerRd (u : B.Word) (a : I.ι) : KerRead ((I.rec7 l Z).chTw u a) B.fields where
    81|   SS := Sall (Pr := B.primes X) I.sel (I.tup a) u
    82|   lev := levC (Pr := B.primes X) I.sel (I.tup a) (I.cst a) u
    83|   N i c := ((I.stp u a i).rep c).1.1.deco.1.N
    84|   Xi i c c' x := B.embLL (xiAt I.Ch I.sel (I.tup a) (I.cst a) (I.idx a) u i c.1 c'.1 ((I.stp u a i).rep c) ((I.stp u a (i + 1)).rep c') x)
    85|   pin i c := i + 1 ≤ B.R.m ∨ ∃ d, OverRow (Pr := B.primes X) (R := B.R) I.sel (I.tup a) u d ((I.stp u a i).rep c).1.1
[def] GlobalTheory.KerJ.FormsAre  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/FormsAre.lean:22-27, dom=1)
    22| def FormsAre (M : MemberForms D.what₂.LL D.what₂.embLL D.what₂.places D.what₂.Tau (D.hcW u) C A P) (O : GL3Theta.LiftObj D C)
    23|     (G : StabDat C) : Prop :=
    24|   (∀ i, i ≤ D.R.m → ∀ φ ∈ M.Fi i, ∀ c, IsVal (O.frm i) (lamTG M i) (RingHom.id ℂ) (φ c)) ∧
    25|   ∀ i, 1 ≤ i → i ≤ D.R.m → ∀ φ : C.cls i → C.Y i → ℂ,
    26|     φ ∈ M.Fi i ↔ ∀ c, IsVal (O.frm i) (lamTG M i) (RingHom.id ℂ) (φ c) ∧ ∀ g ∈ G i c, LawAt O i g (φ c)
[def] GlobalTheory.Pdv.stabStd  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/ColNorm.lean:19-22, dom=1)
    19| def stabStd (u : B.Word) (a : I.ι) : GlobalTheory.KerJ.StabDat ((I.rec7 l Z).chTw u a) := fun i c =>
    20|   {g | ∃ s : (I.stp u a i).Stab c, g = ((((I.stp u a i).gam c.1 s.1 : GL (Fin (B.R.N i)) B.host.E) : Matrix (Fin (B.R.N i)) (Fin (B.R.N i)) B.host.E),
    21|     B.embLL (((I.stp u a i).chr c.1 s.1 : B.LLˣ) : B.LL))}
[def] Formalism.L2.Ker.AtRow  (Formalism/LocalToGlobal/KernelLattices/TopPin.lean:21-25, dom=1)
    21| def AtRow (d : RowPt Pr R sel mu) (p' : DecoF X.E (R.N R.m) (Pr.vT v) Pr.vGs (QE sel (mu : Chr X.F X.E X.K))) : Prop :=
    22|   p'.deco = tilC sel mu v d ∧ ∀ (P : HeightOneSpectrum (𝓞 X.E)) (hP : P ∈ QE sel (mu : Chr X.F X.E X.K)),
    23|     p'.fr ⟨P, hP⟩ = (Sc.Fr.topFrA (R := R) sel mu v (Finset.subset_union_left : Pr.vGs ⊆ rowSG Pr sel mu)
    24|       (fun _ hP => Finset.mem_union_right _ hP)).fr ⟨P, hP⟩ d
```

### Item 1. `res:P7.S5.R13.L9.ledger` (L9): integrality of the Riemann form of the CM period lattices (`Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.hermitian_form_integral_values`, about 66 decl; `...rational_integrality_link`). Kind (4), WRITTEN as `res:P7.S5.R13.L42`.
- PROOF-READ: `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.{hermitian_form_integral_values, HfIntRec, HfIntRec_of_gen, HfGenRec, HfGenRec_of_arith, HfArithRec, HfArithRec_of_int, arithmetic_hermitian_form, hermitian_pairing_integral, rational_integrality_link, LinkQInt}`, `...IO.{HfInt, Good, HfInt_closure, La_le_gen, Hf_smul}`, `...FL.{Hf_embV, sum_tau_trace}`, `...TI.{trOK_YY, trOK_gen, trace_conj_integral, sE, hYY_eq, TrOK, sE_hom, sE_hom_gen}`, `...AR.{OKc, okc_of, okc_mul, okc_pair, good_of_okc, div_okc}`, `...AR.area_spec` (first 45 of 106 lines), `Formalism.MainNotions.TaylorLogMetric.{admitted, YYl, homL, La, Hf, tor0, embV}`, `Formalism.BasicNotions.Host.AA0` and the host fields `𝔟`, `𝔟_spec` (different = `𝔟 * conj 𝔟`), `Formalism.L2.Ker.lattice_integral_gluing`, `Formalism.L2.Ker.KerEntTied` (fields `cc`, `cc_ok`, `δ`, `δ_ok`, `B`, `χ`, `idl`, `χ_rec`).
- STATEMENT-READ: `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.TI.trace_isIntegral` (= `GlobalTheory.IntegralTrace.isIntegral_trace`, the integrality of the trace of an endomorphism preserving a lattice), `UpperTheory.Reformulated.B.IntegralClosureCriterionSecond.okc_of` (`O_K = Z[(1+sqrt(-d))/2]` in the form used), `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.delta_nonzero_link`.
- Paper results read and cited: `res:A.4.20` (definition of the relative different, `D^{-1} = {z : Tr_{E/K}(z O_E) in O_K}`), `res:P6.S2.R03` (a)-(d) (curve ideal, twelfth root, torsor datum, `Y(L,L')`, `La_T`, `H_T`, admitted pairs), `res:P6.S2.R03.rem`, `res:P5.S1.R06` (area), `res:P5.S1.R07` (i), (ii), (iv) and its proof (all `Im(conj(w1) w2)` are multiples of the area).
- Route: Steps 1-3 and 5 follow the Lean. In Step 4 the Lean (`area_spec`) shows, from the definition of the area as the least positive `|Im(conj(u) v)|`, that the area is `kappa m` and that all values are multiples of it; the text obtains the same two facts from `Lambda = Z w1 + Z w2` (`res:P5.S1.R07` (i)), with `m = N(c)` by `res:P5.S1.R07` (iv). The rest of Step 4 (the two applications at `(c', c)` and `(c', omega_0 c)`) follows `div_okc` line by line.
- Statement: exactly `HfIntRec` (with `delta != 0` stated as a consequence of `res:P5.S1.R07` (ii), as `delta_nonzero_link` derives it), plus the two consequences used: `Im H_T` integral (the `b` of `HfInt`, as used in `lattice_integral_gluing`) and `QIntAll` (`sqrt(d)/2 Re H_T(x,x)` integral, `rational_integrality_link`; the torus of every base `B` at `(c, delta)` is `tor0 D c delta`).
- Action: `L42` inserted before `L41`; the sentence of the proof of `L41` that used the integrality "in the form of its formal statement (Ledger)" now cites `L42` (the basic datum of a tied kernel datum has `cc_ok`, `δ_ok`); item (L9) deleted from the remark.

### Item 2. `res:P7.S5.R13.L9.ledger` (L10): `GlobalTheory.T.trueChain_complexForms_stabiliser_law` (4 decl). Kind (3), DELEGATED (proof of `res:P7.S5.R13.L10` (d)).
- PROOF-READ: `GlobalTheory.T.trueChain_complexForms_stabiliser_law`, `GlobalTheory.Pdv.FormsStd.{formsAre_stabStd, mem_ValC_iff_isVal, tr_eq_iff, embT_eq, lamTG_eq}`, `GlobalTheory.KerJ.{FormsAre, LawAt, StabDat}`, `GlobalTheory.Pdv.stabStd`, `GlobalTheory.Mem.Col2.TC.{tw, fm, StdO}`.
- Finding: the forms of `tw` at step `i` are, by definition, the families valued in `ValC(lamT)` invariant under `tr` of the stabilisers; `FormsAre` follows from three identities with no idea in them (frames of the standard lift objects are identity maps, `StdO.frm`; the weight `lamTG = lamT` because `i(t+1)/2 = i*((t+1)/2)` for odd `t`; `tr f = f` iff the law, by substituting `y = gamma y'`). Written as five sentences with pointers in the proof of `L10` (d); the standard stabiliser datum is now defined in the text.

### Item 3. `res:P7.S5.R13.L9.ledger` (L10): `GlobalTheory.T.standardKernelData_with_standardBaseLevels` (2 decl, with `GlobalTheory.Mem.Col2.TC.kerRd_Th`, `GlobalTheory.Mem.Col2.TC.topChain` 12, `GlobalTheory.Mem.Col2.TC.kerRd_top`). Kind (4), WRITTEN as `res:P7.S5.R13.L43`, `res:P7.S5.R13.L44`.
- PROOF-READ: `GlobalTheory.T.standardKernelData_with_standardBaseLevels`, `GlobalTheory.Pdv.{stdKer_stdRd, StdRd}`, `GlobalTheory.Mem.Col2.TC.{kerRd, kerRd_top, topChain, kerRd_Th, chiRec_lat, th, StdO, xiOver_eq_topG}`, `Formalism.L2.Ker.TopChain`, `Formalism.L2.Col.{xiTopTilQ_holds, xtLocal, xtMid, xtRepY_int, xtPhiTop_congr, xtPhiTop_int, XiTopG, XiCpl2, ftY, PhiTopG, PhiTop, frsG, frsF, epsSg, prXpG, prXp, inFr, ybSet, tilQ, tilC, ciQ_notMem_sq}`, `Formalism.L2.Col.DecoSet.tilH`, `Formalism.L2.Col.Deco.liftFr_spec`, `Formalism.L2.Col.Sc.Fr.{topFrA, tfaExtZ}`, `Formalism.L2.Col.tq_tfaZ_symm` (statement and first case), `Formalism.L2.Ker.{AtRow, OverRow}`, `Formalism.L2.Ker.KerRead.{IsChainTop, TopPinAt, Th}`, `GlobalTheory.Mem.Col2.{xiAt, xiAt_entry, xiAt_penultimate_eq_xiCpl1, xiAt_last, xiOver, xiOver_eq_XiTop, thAt, PtAt, PtAt.mem_ybSet, Idx, detPt}`, `GlobalTheory.Mem.Col2.Th.{detId, chiFac}`, `Formalism.MainNotions.TaylorLogMetric.{RelDetPinned, chiRec, chiRec_idl, chiQ}`, `Formalism.L2.Ker.KerEntTied` (all fields named in `stdKer_stdRd`), `GlobalTheory.Mem.Col2.TC.Laws` (field `pr`).
- STATEMENT-READ: `Formalism.L2.Col.{xtTilH_mem, xtTilH_be}`, `GlobalTheory.Mem.ChiDet.tildeQ_detPt_eq_chiId` (6 decl), `GlobalTheory.Mem.Col2.seamOf_lat`, `GlobalTheory.Mem.Col2.AmbIn.amb_eq_ambOf`, `GlobalTheory.TopStep.tilOk_of_avoid`, `GlobalTheory.Mem.FieldsLaws.fields_ok`.
- Paper results read and cited: `res:P13.S2.R10.D1` (a)-(d) (ChPt, framed decorated lattices, `frs`, RowPt, `til_u`, admissible local constants, `Xi_Entry`, `Xi_Cpl1`, `Xi_Cpl2`, `Phi_top`, `ft_Y`, `Y`), `res:P13.S2.R10.L18` and the proof of its (b)(iii) (where the tilted frame is used for the factor of `Xi_Cpl2`), `res:P14.S2.R31b.L1` and `res:P14.S2.R30ba.D4` (group steps, `Fi`, `tr`, the coset component trivial except at `m-1`), `res:P14.S2.R31b.L6` (`tilF_u(d)` with frames `diag(fr_P(d), pi_T(u))`), `res:P7.S5.R13.D2` (a), (b).
- Content: `L43` = `xiTopTilQ_holds` (the top datum at a chain point over a row point is `Xi_Cpl2` at that row point), with the local identity `xtLocal` and the comparison of frames `xtMid` written out; `L44` (a) = `kerRd_top` (definitional cases of `xiAt`), (b) = `topChain` (choice of the row point), (c) = `stdKer_stdRd` (the two ties: `seamOf_lat`, and `kerRd_Th` through `chiRec_lat`).
- Correction made while writing: the hypothesis `q_P notin P^2` at `P in v_g` is the validity of the field and prime data (`ciQ_notMem_sq`), not `res:P13.S2.R10.L13` (a)(ii), whose sharp column hypotheses do not hold here (`S_row` contains `Q_E`); the text says so.
- Action: `L43`, `L44` inserted before `L10`; part (d) of the proof of `L10` cites `L44` (c).

### Item 4. `res:P7.S5.R13.L9.ledger` (L10): `GlobalTheory.T.coefficientFieldCondition_of_standardKernelComparison` (6 dominated decl; about 60 with the shared ones). Kind (5), STILL OPEN.
- PROOF-READ: `GlobalTheory.Mem.Col2.TC.rho_jet_mem` (whole body), `GlobalTheory.Mem.Col2.ColIn.JetsIn`, `GlobalTheory.Pdv.rk_of_std` (run 1).
- STATEMENT-READ: `Formalism.L2.Ker.Amb.{JetsRatDeg, thInd}`, `GlobalTheory.latSum_thInd_eq_thC` (statement and first 30 lines), `GlobalTheory.LvT.Built.KMap.rhoIs`; sizes from `rhx.py deps`: `indTieD_of_la` 30, `inBox_xiAt` 8, `volC_pos_of_laHyp` 6, `rhoIs` 5, `latSum_thInd_eq_thC` 3.
- Finding: (H2) is `JetsIn`, a statement on the jets of the induced theta functions `thInd` (built from `xiInd`, `BC`, `AC`, `LamC`, `liftW`), none of which is defined in the paper; writing (RK) needs those definitions and the lattice-sum identity. The proof of `L10` (c) now says what the deduction is and that it is not written; the remark lists the entry point with its steps and sizes.

### Item 5. `res:P7.S5.R13.L9.ledger` (L10): `GlobalTheory.T.trueChain_stabilizers_eq_standardBaseLevel_points` (40 decl). Kind (5), STILL OPEN.
- PROOF-READ: `GlobalTheory.T.trueChain_stabilizers_eq_standardBaseLevel_points`, `GlobalTheory.Pdv.stab_pin` (lines 58-150), `GlobalTheory.KerJ.{StabPin, stabSet, FormsPin}`, `GlobalTheory.Pdv.{stabStd_eq_stabSet, stabStd_eq_stabSet_triv}`, `GlobalTheory.T.{level_quotient_eq_twisted_top, typePrimeLevel_lastStep_symmetricRows_eq_twistLevel, lastColumnStepDatum_eq_twistTopDatum}`, `GlobalTheory.TopLevQ.{levQTop_eq_twTt, level_congruence_eq_twisted_k1}`.
- STATEMENT-READ: `Formalism.L2.Col.{twK1H, kOneCharacter, kOneLevel, twLt, twTt}`; sizes of the children of `level_congruence_eq_twisted_k1`: `block_ext_mem_twisted_k1` 9, `principal_congruence_le_twisted_k1` 6, `twisted_k1_block_decomposition` 5, `rowTypeCharacter_blockSumOne_eq` 5.
- Finding: below the top step the pinning is definitional (`stabStd_eq_stabSet`); at the top step it needs the identification of the level families of the steps of `I` with the twisted top families, whose content is the local identity `level_congruence_eq_twisted_k1` (congruence level group of depth `4m` = twisted `K_1` group, with characters). Neither the pinning relation `StabPin` nor the twisted `K_1` groups are defined in the paper. Kept, with these facts, in the remark.

### Item 6. `res:P7.S5.R13.ledger`: `GlobalTheory.KerJ.term_law` (242 decl). Kind (5), STILL OPEN (not reached in this run). Cross-reference updated (`L9` is now complete, so the remark names `L10` only).

### DELEGATED TO THE FORMALIZATION (fourth pass, second run, new pointers)
- `...AR.okc_of` (STATEMENT-READ): `phi_0(O_K)` is the set of `(x + y sqrt(-d))/2`, `x = y mod 2` (classical, `d = 3 mod 4`).
- `...AR.okc_mul`, `...AR.good_of_okc` (PROOF-READ): a computation in `Z[(1+sqrt(-d))/2]`.
- `...IO.HfInt_closure`, `...IO.La_le_gen` (PROOF-READ): biadditivity, induction over the generators.
- `...IO.Hf_smul`, `...FL.Hf_embV`, `...FL.sum_tau_trace` (PROOF-READ): sesquilinearity; the trace as the sum of the embeddings over `phi_0|K`.
- `...TI.trace_isIntegral` (STATEMENT-READ): classical (Cayley-Hamilton), stated inline.
- `...TI.sE_hom_gen`, `...TI.trOK_gen`, `...TI.trOK_YY`, `...hermitian_pairing_integral`, `...AR.div_okc`, `...AR.area_spec`, `...HfArithRec_of_int`, `...rational_integrality_link` (PROOF-READ): identification pointers for the steps of `L42` (arguments inline).
- `Formalism.L2.Col.tq_tfaZ_symm` (PROOF-READ): inverse of the frame `diag(f_0, pi_u)`.
- `Formalism.L2.Col.xtMid` (PROOF-READ), `Formalism.L2.Col.xtTilH_mem`, `Formalism.L2.Col.xtTilH_be` (STATEMENT-READ): localisation and reduction map of the tilt at `P in v_g` (argument stated inline as (T1)).
- `Formalism.L2.Col.ciQ_notMem_sq` (PROOF-READ): `q_P = g_iota`, in `P` but not in `P^2`.
- `Formalism.L2.Col.xtPhiTop_congr`, `Formalism.L2.Col.xtPhiTop_int` (PROOF-READ; they reduce to the corresponding statements for `PhiGS`, `PhiG`): the top test function depends only on entries modulo `q_P` and is supported on integral matrices.
- `Formalism.L2.Col.xtRepY_int` (PROOF-READ): `q_P y'` integral for `Y in Y(p_0.N)`.
- `Formalism.L2.Col.xtLocal`, `Formalism.L2.Col.xiTopTilQ_holds` (PROOF-READ): identification pointers for the two-case argument of `L43` (written inline).
- `GlobalTheory.Mem.Col2.PtAt.mem_ybSet`, `GlobalTheory.Mem.Col2.{xiAt_entry, xiAt_penultimate_eq_xiCpl1, xiAt_last}`, `GlobalTheory.Mem.Col2.TC.kerRd_top` (PROOF-READ): the cases of the definition of the finite datum of the standard reading.
- `GlobalTheory.Mem.Col2.TC.topChain` (PROOF-READ): identification pointer (argument inline).
- `GlobalTheory.TopStep.tilOk_of_avoid`, `GlobalTheory.Mem.FieldsLaws.fields_ok`, `GlobalTheory.Mem.Col2.seamOf_lat` (STATEMENT-READ): `pi_u` avoids the row places; the base field datum is valid; the seam of `I` is the identity on lattices.
- `GlobalTheory.Mem.Col2.TC.chiRec_lat` (PROOF-READ), `GlobalTheory.Mem.ChiDet.tildeQ_detPt_eq_chiId` (STATEMENT-READ): at the lattices of chain points the kernel character determined by `idl` equals the character of `I` (identification of two descriptions of one character value).
- `GlobalTheory.Mem.Col2.TC.kerRd_Th`, `GlobalTheory.Pdv.stdKer_stdRd` (PROOF-READ): identification pointers for (c) of `L44`.
- `GlobalTheory.Pdv.FormsStd.{lamTG_eq, mem_ValC_iff_isVal, tr_eq_iff, formsAre_stabStd}` (PROOF-READ): Item 2.

## REFEREE 4

Independent referee (referee 1 of 2), 9 Dec 2026. List checked: `res:P7.S5.R13.L25`--`L34`, `L20`, `L23` (statement and proof), `res:P7.S5.R13.D2`, `L37` (fourth pass, statement and proof). Statements were audited blind (sig, then src of every structure and predicate, before reading the printed text). Build `P7_S5_d_ref4`: OK, 67 pages, 0 undefined control sequences, 0 multiply defined labels; undefined references only to labels of `label_index.tsv` and to `eq:P7S5c-hg`, `eq:P7S5c-std` (defined in `P7_S5_c.tex`). 0 non-ASCII bytes, CRLF kept. All 148 Lean names of the 14 results (plus the 2 added pointers) are present in `index/decls.sqlite`.

### res:P7.S5.R13.L25 -- EXACT; proof SOUND
- `Formalism.L2.Th1.H.gaussSumEighthPower`, `GaussEighth`, `IsQuadFn` (STATEMENT-READ); `Formalism.L2.Th1.H.degenerateGaussSum`, `GaussDegenerate`, `IsQuadFn0` (PROOF-READ: radical quotient, `hsum`, `r = |R|^8 |M/R|^4`); `gaussSumEighthPower` (PROOF-READ, quaternion maps `quatI/J/K`, orthogonality products `pI`..`pJK`); `IsQuadFn.sum_sq_of_anti` (STATEMENT-READ).
- Pasted: `nondeg : ∀ x, (∀ y, b x y = 1) → x = 0`; `∑ x, φ x ≠ 0 → ∃ r : ℝ, 0 < r ∧ (∑ x, φ x) ^ 8 = (r : ℂ)`.
- Recomputed: symmetry and bi-additivity of `b`, `phi(0)=1`, `b(x,x)=phi(x)^2`, evenness; injectivity of `T`; the shift identity; `Phi(v)Phi(Tv)=Phi(v)^{|P|^2}=1`. No change.

### res:P7.S5.R13.L26 -- EXACT (minor: objects on a general V); proof SOUND (minor gap at the conjugation step, expanded)
- `Formalism.L2.Th1.H.TripleFormula`, `TripleEighth`, `TripleData`, `tripleMu`, `tripleSum`, `psiT`, `relIdx`, `IsReps`, `Sesq`, `IsHerm`, `IsSelfDual`, `dualLat`, `IsSemiChar`, `altE`, `inter`, `fixedBy`, `opU`, `sumU` (STATEMENT-READ); `TripleFormula_proof` (PROOF-READ), `TripleEighth_of` (PROOF-READ), `TripleConj_proof` (PROOF-READ), `Tri.card_idx`, `Tri.big_swap`, `Tri.idx_reps` (PROOF-READ), `PsiQuadratic` (STATEMENT-READ).
- Pasted: `def relIdx (Λ₁ Λ₂ : AddSubgroup V) : ℕ := Λ₁.relIndex Λ₂` (so `relIdx Λ₁ Λ₂ = [Λ₂:Λ₁∩Λ₂]`, matching the printed indices); `tripleMu H α Λ₁ Λ₃ Λ₂ S₃' S₂' = conj (tripleMu H α Λ₁ Λ₂ Λ₃ S₂ S₃)`.
- Change 1 (statement): the operators `U^H`, dual, self-duality, semicharacters (`res:P7.S5.R05.D1` (b), (d)) and `I^{H,alpha}` (`res:P6.S2.R08.L2`) are defined in the paper on `C^W`; the Lean works on any `[AddCommGroup V] [Module ℂ V]`. Added a parenthesis saying that the formulas are read on `V`.
- Change 2 (proof (b)): "comparing coset counts" was expanded into the count `T_sum = [Big:Triv] sum_{Pairs/Big} psi_T`, `[Big:Triv] = [Λ1∩Λ3:Λ123]` (as `(u',0)∈Triv` iff `u'∈Λ123`), the same for the swapped sum, the swap turning one sum into the conjugate of the other, multiplication by `[Λ1:Λ123]`, and the index equalities of `res:P6.S2.R08.L2` (b) giving `mu'=conj(mu)` (this is `Tri.card_idx`, `Tri.big_swap`, `h1`--`h3`, `hcard` of `TripleConj_proof`).
- Recomputed: commutation `alpha(x)U_x U_z U_y F = e^{-2 pi i E(x,z+y)} U_z U_y F`, triviality of the character iff `z+y∈Λ1`, the formula `psi_T(z+z',y+y') = psi_T psi_T e^{2 pi i E(y,z')}`, bijection of `I` onto `Pairs/Triv`, and the final `|mu|=1`.

### res:P7.S5.R13.L27 -- EXACT (minor: objects on V); proof SOUND
- `Formalism.L2.Th1.H.UnitaryConstant`, `UnitaryEighth`, `UnitaryData`, `UnitaryGauss`, `UnitaryIndex`, `IsLat`, `IsPosDef`, `IsIsom`, `imgLat`, `AtMostLine`, `latA`, `gaussC`, `phiC`, `cayC`, `pullInv`, `Th` (STATEMENT-READ); `UnitaryConstant_proof`, `UnitaryEighth_proof`, `UnitaryEighth_of`, `unitaryConstant` (= `UnitaryConstant_proof`) (PROOF-READ).
- Pasted: `cay : ∀ x, Ae x = x - δ.symm x`; `def cayC (Ae : V ≃ₗ[ℂ] V) (x : V) : V := Ae.symm x - (1 / 2 : ℂ) • x`.
- Change (statement): parenthesis that `U^H`, dual, semicharacters, `Th(H,alpha,Lambda)` and the intertwining operators are read on `V`.
- Recomputed: `H(Au,v)+H(u,Av)=H(Au,Av)`; self-adjointness of `T=i(2A^{-1}-1)`, `ell=2/(1-it)`; the diagonal-integral exponent identity; the kernel-term identity `alpha(x)U_x(K_z)(delta^{-1}z)wt(z) = phi_C(x) e^{-pi H(A(z-A^{-1}x),z-A^{-1}x)}`; the quadratic law of `phi_C` with `b_C`; `phi_C(Aw)=1` on `Λ'`; the radical; the case `delta=-id`; the final value of `c`; `A^* = -delta A` and `c^8=(det delta)^4`.

### res:P7.S5.R13.L28 -- EXACT; proof SOUND (minor: cites a paragraph of the proof of `res:P6.S2.R08.L5`)
- `Formalism.L2.Th1.H.KernelRatio`, `StdData`, `kernel4` (STATEMENT-READ); `kernelRatio`, `KernelRatio_of` (PROOF-READ).
- Pasted: `kernel4 ... (g : ...) (z : Fin 4 × n → ℂ) : ℂ := inter (stdH L (Fin 4 × n)) β (stdLat L (Fin 4 × n)) (imgLat (g ...) (pow4 Λ)) (F0 L ω₀ (Fin 4 × n)) (g z)`. `StdData` fields `per, half, isom, alpha0, betaStd, betaSemi, betaAlpha, selfDual, idx₁, idx₂` are (S1)--(S5) with `omega_0∈L`, `omega_0/2∉L`.
- No change.

### res:P7.S5.R13.L29 -- EXACT; proof SOUND (sketch with every key step and intermediate statement on the page)
- `PI.UnimodLocStd`, `Formalism.L2.Th1.H.LocalStandard`, `CmOK`, `cmL`, `Formalism.L2.Th1.F.cmPair`, `Formalism.L2.Th1.F.cmTheta`, `scalePair`, `stdH`, `stdLat` (STATEMENT-READ); `unimodular_local_standard` (PROOF-READ, the chain `target_of_key`, `keyRep_of_ram`, `keyStartRam_of_unit`, `unitVecRam`).
- Recomputed: `H(f_j,f_j)=kappa Q_0`, `kappa = 2/sqrt d`; the form `H(u,v')=kappa(n-c_2 conj(theta))`; the case `l != d` cross terms giving `l | c_2 d`; the Newton step `(1-eps+eps^2 tau taubar)(1+eps) = 1+O(l^{2k})`; the secant root `rho = l^k p' N_1 Q_0/E`, `v_l(rho) >= h+1`; the quasi-reflection is an isometry with `sigma(v)=s f_{i_0}`; Step 4 (`N_j Q_0 v_j ∈ L_cm` via the norm-`Q_0` sublattice `alpha_0 Z[theta]`); Step 5 (distinctness of `w_{u'}`). No change.

### res:P7.S5.R13.L30 -- EXACT; proof SOUND
- `Formalism.L2.Ker.KS.kappaAt`, `kappaAt_of` (PROOF-READ: split / non-split case), `Formalism.L2.Ker.Base.KappaAt`, `Base`, `Base.kappa`, `KapChoice`, `KapChoice.kappa`, `SplitK`, `Base.latA`, `Base.lamM` (STATEMENT-READ).
- Pasted: `def SplitK (p : ℕ) : Prop := p = 2 ∨ jacobiSym (-(D.host.d : ℤ)) p = 1`; `∏ᶠ p : {p : ℕ // p.Prime ∧ SplitK D p}, k.rt p ^ (-(k.yP p))`.
- Recomputed both cases (Case 1: `|s+t'r|=|s-t'r|`; Case 2: the two sub-cases of Step 2b). No change.

### res:P7.S5.R13.L20 -- EXACT (statement as corrected by referee 3); proof SOUND
- `GlobalTheory.T.normalisedThetaFamily_normalised_all_places`, `GlobalTheory.ThLoc.LatAt`, `Formalism.L2.AlgTh.hSc`, `Formalism.L2.Th1.GD.LocNorm`, `Formalism.L2.Ker.Seam`, `Seam.Ok`, `Base.tor`, `Base.eNat` (STATEMENT-READ); `GlobalTheory.ThLoc.latAt_all`, `GlobalTheory.ThLoc.LocMM.locNormMM` (PROOF-READ); `normalisedThetaFamily_normalised_at_standardPrime`, `LocStd.latAt_std`, `local_norm_power` / `LocNormPow`, `local_norm_intertwiner` / `LocNormInter`, `localNormalisation_transport_isometry`, `StdDataCm_proof` (STATEMENT-READ; sizes 42, 19, 7, 1).
- Pasted: `def hSc [DecidableEq T] (sc : ℝ) : Matrix (DVar T a b) (DVar T a b) ℂ := Matrix.diagonal fun _ => (sc : ℂ)`, called with `(TaylorLogMetric.area (TaylorLogMetric.lamOf D cc δ))⁻¹`: the printed "diagonal scaling vol^{-1}" is right.
- Step 2 follows `locNormMM` line by line (`localStandard`, `kappaAt`, `stdDataCm` for `gC` and `gC.trans u`, `kernelRatio`, `KR.norm_mul_eq_one`). The seam `s` of the Lean statement is a re-indexing of coordinates and is not printed; this is harmless. No change.

### res:P7.S5.R13.L23 -- EXACT (statement as corrected by referee 3); proof SOUND (unchanged since 2 Dec)
- `GlobalTheory.T.dualLocalBases_eigenframe_at_ramifiedPrime`, `TaylorLogMetric.chgB`, `GlobalTheory.KerStd.StdBases`, `GlobalTheory.Mem.Col2.Th.IsDgen`, `Formalism.L2.KerInert.IotaExt` (STATEMENT-READ); pointers `dual_local_bases_pair_dual_mod_root_minus_d` (4), `dualFrame_paired_blocks_diagonal_mod_root` (6), `dualFrame_hermitian_form_trace_real_places` (2), `dualFrame_columns_scaled_standard_vectors` (2), `local_basis_unit_scalars_exist` (6), `eigGen_integral_comb`, `padic_norm_le_one_host_base_module_at_d`, `inertia_pairs` (STATEMENT-READ).
- Checked: `chgB k j = [j.τ = k.τ] P'(τ)_{b b'} (P(τ)^{-1})_{a' a}` gives the printed frame-matrix formula; the sum `sum_j Upsilon ι(v_j)` recomputed. No change.

### res:P7.S5.R13.L31 -- EXACT; proof SOUND
- `GlobalTheory.KerJ.unUnit_of_mtType` (PROOF-READ), `GlobalTheory.KerJ.MtType` (STATEMENT-READ).
- Pasted: `∃ e : D.what₂.Tau → ℤ, (∀ τ, ((e τ : ℤ) : ℚ) = (D.hcW u τ).e ⟨i, h⟩) ∧ ∀ z : unitary D.host.E, ((mt (i + 1) (D.e1Dt z) : ℂˣ) : ℂ) = ∏ τ, TaylorLogMetric.embT D τ (z : D.host.E) ^ e τ`.
- Recomputed (U1)--(U3), the class-group step, `nu_tau(a)^{k'}=|lambda_tau(z)|`, `|det B| = nu_tau(d(L_0,L))`, and the cancellation. No change.

### res:P7.S5.R13.L32 -- EXACT; proof SOUND
- `GlobalTheory.KerTieEntire.kerTie_entire`, `GlobalTheory.KerFinEntire.kerFin_entire` (PROOF-READ). No change.

### res:P7.S5.R13.L33 -- EXACT; proof SOUND
- `GlobalTheory.PdvKm.WtDiv`, `Formalism.L2.Ker.WtPol`, `colSub`, `frDet` (STATEMENT-READ); `frameWeightPolyDivByDet_proof`, `dk_dvd_wtPol`, `gdet_pow_dvd_dualWeyl` (PROOF-READ). No change.

### res:P7.S5.R13.L34 -- EXACT; proof SOUND
- `GlobalTheory.PdvKm.vqTie_kerEntC'`, `kmapRat_kerEntC'`, `Formalism.L2.Ker.KerEntTied.VQTie`, `KerEntTied.RK`, `Formalism.MainNotions.OrbitPlaces.KmapRat`, `GlobalTheory.PdvKm.shh`, `Formalism.L2.Ker.polV`, `evP`, `ValQ`, `evC`, `twB` (STATEMENT-READ). Checked against `res:P6.S2.R05`, `res:P6.S2.R08` (i) and (K2) of `res:P7.S5.R13.D1`. No change.

### res:P7.S5.R13.D2 -- DEVIATION, corrected
- `Formalism.L2.Ker.KerEntTied`, `KerRead`, `KerRead.IsChain`, `KerRead.IsChainTop`, `KerRead.TopPinAt`, `KerEntTied.TopPinned`, `Formalism.L2.Col.ChIdx.Ok` (field `hm : R.m = m2 + 2`), `levC`, `XiTop`, `XiTopG`, `PhiTopG`, `cOf`, `prXpG`, `atNL`, `Formalism.L2.Ker.OverRow`, `Formalism.L2.Ker.AtRow`, `Formalism.L2.Col.Sc.Fr.topFrA`, `Formalism.L2.Col.frameOfY`, `Formalism.L2.Col.tilR` (STATEMENT-READ).
- Pasted from `KerEntTied`: `pr_ok : Pr.Ok`; `glob_σ : glob.σ₀ = seam.σ₀`; `glob_xi : seam.iE glob.xi0 = D.host.xi0`.
- Pasted from `topFrA`: `fr P d := if h : (d.1.til (ST := Pr.vT u) (Pr.piT u)).Ok ∧ Pr.piT u ∉ P.1.asIdeal then tfaExtZ (N_m_succ R) (d.1.liftFr ⟨P.1, hQS P.1 P.2⟩) ... else frameOfY u P.1 (tilR hSG u d)`.
- Differences: (1) part (b) used "lies over a row point", which is defined only later, in `res:P7.S5.R13.L43`, and there only in the case where the tilt of `d` is valid and `pi_u ∉ P` (frame `diag(liftFr(d)_P, pi_u)`); the Lean `OverRow`/`AtRow` uses the top frame `topFrA`, which is a chosen frame of the tilted lattice in the other case. (2) The ties `glob_σ`, `glob_xi` (the global character datum uses the seam's `sigma_0`, and `i_E` carries its `xi_0` to the host's `xi_0`) and the validity `pr_ok` of the prime datum were not stated.
- Fix: in (b), the notion is now defined in place (decorated lattice `til_u(d)` restricted to `(v_{T_u},v_g)`, top frame at each `P ∈ Q_E`, with its two cases, pointers `OverRow`, `topFrA`); "a prime datum" became "a valid prime datum"; the global character datum is said to have the seam's `sigma_0` and `i_E(xi_0)` equal to the host's `xi_0`.

### res:P7.S5.R13.L37 -- EXACT; proof SOUND
- `GlobalTheory.KerJ.ColSideHyp.g_not_mem_Qp` (PROOF-READ), `GlobalTheory.KerJ.ColSide`, `Formalism.L2.Col.IsSel`, `Formalism.L2.DIV.GoodPl`, `Formalism.L2.Col.QE`, `Formalism.L2.DIV.Qprime`, `Formalism.L2.DIV.Tup` (STATEMENT-READ).
- Pasted: `def GoodPl (S : Set ℕ) (v : HeightOneSpectrum (𝓞 F)) : Prop := SplitAt E v ∧ DegOne v ∧ plc v ∉ S`; `def IsSel ... := ∀ v, (sel v).asIdeal.under (𝓞 X.F) = v.asIdeal`. The printed proof follows the Lean step by step. No change.

### Ledger remarks
- `res:P7.S5.R13.L9.ledger` (items (RK), (Pin)) and `res:P7.S5.R13.ledger` (`term_law`): entry points re-read (`coefficientFieldCondition_of_standardKernelComparison` dom 6, `trueChain_stabilizers_eq_standardBaseLevel_points` dom 40, `classSum_term_law_stabiliser_target` dom 243 = `term_law` dom 242). They list nothing that my review found proved on the page; their references to `L32`, `L33`, `L34`, `D2`, `L37` are correct. No inherited items. Nothing restored, nothing removed.

## REFEREE 4 (run 2)

Independent referee 2 of 2, 9 Dec 2026. Scope: the 14 results of my list (fourth pass): `res:P7.S5.R13.L38`, `L39`, `L40`, `L41`, `L35`, `L36`, `L9`, `res:P7.S5.R13`, `res:P7.S5.R13.rem`, `L10`, `L11`, `L42`, `L43`, `L44`; and the two Ledger remarks. Statements audited blind (sig of the first `\Lean` name, then src of every structure and predicate used); proofs read against the Lean proof bodies to the depth stated below. Report: `reviews/closure/P7_S5_d.referee4_2.md`. Build `P7_S5_d_ref4`: OK, 67 pages, 0 undefined control sequences, 0 multiply defined labels; undefined references only to labels of `label_index.tsv` and to `eq:P7S5c-std`, `eq:P7S5c-hg` (equations of `P7_S5_c.tex`); 0 non-ASCII bytes; CRLF kept (1178 lines). All Lean names of the 14 results and of the two Ledger remarks exist in `index/decls.sqlite` (two short names in `res:P7.S5.R13.ledger` now qualified). Lean quoted below is pasted from `rhq.py src` output (line numbers dropped).

### res:P7.S5.R13.L38 -- EXACT (stronger form: fewer hypotheses on mu, said in the statement); proof SOUND
- `GlobalTheory.KerTie.MuqUnit.mu_unit_of_conj` (PROOF-READ), `GlobalTheory.KerTie.MuqUnit.mu_core_of_conj` (PROOF-READ), `GlobalTheory.TamePow.exists_pow_locK_mul_inf` (PROOF-READ), `Formalism.L2.Col.IsMu0`, `Formalism.L2.Host.HChar.HasInfQ`, `HasInf`, `locK`, `inf`, `UnrAt`, `TameAt` (STATEMENT-READ).
```
theorem mu_unit_of_conj (hconj : ∀ τ (x : X.E), X.embC σ₀ τ (star x) = starRingEnd ℂ (X.embC σ₀ τ x)) (hPr : Pr.Ok)
    (hμ : IsMu0 Ch σ₀ e j μ) {P : HeightOneSpectrum (𝓞 X.E)} (k : X.Eˣ) {c : X.K}
    (hc : σ₀ c = ((μ.locK P k : ℂˣ) : ℂ)) {p : ℕ} (hP : ((p : ℕ) : 𝓞 X.E) ∉ P.asIdeal) {w : HeightOneSpectrum (𝓞 X.K)}
    (hw : ((p : ℕ) : 𝓞 X.K) ∈ w.asIdeal) : w.valuation X.K c = 1 := by
```
- The proof uses of `IsMu0` only `unr`, `tame`, `inf` (and `productRule`, valid for every Hecke character) and of `Pr.Ok` only that `g_0,g_1` are prime; Steps 1--3 recomputed (`z = a^{ord(k) M'}`, `z/k^{hM'} = (z_0/k^h)^{M'}`, `(w/|w|)^2 = w/conj(w)`). No change.

### res:P7.S5.R13.L39 -- EXACT; proof SOUND
- `GlobalTheory.UnipVol.intOff_volN_inv`, `relIndex_prime_pow`, `index_eq_prime_pow`, `stab_root`, `stab_fwd`, `smul_mem_of_pow`, `unipotent_level_nilpotent`, `nil_Ufl`, `div_sclLat` (PROOF-READ); `Formalism.L2.Col.Loc.volN`, `Loc.N1`, `LocE.sclLat`, `Formalism.L2.Ker.IntOff`, `Formalism.L2.Ker.SNum` (STATEMENT-READ).
```
def volN (K : Type) [Field K] (C N1O : Subgroup ((Fin (n + c) → k) ≃ₗ[k] (Fin (n + c) → k))) : K :=
  ((N1O.relIndex (C ⊓ N1 k n c) : ℕ) : K) / (((C ⊓ N1 k n c).relIndex N1O : ℕ) : K)
```
- The Lean allows any field `K`; the paper's `vol_N` takes values in `LL` by `res:P13.S2.R10.D1` (b), so `σ: LL → C` is the paper's instance. The inversion formula, the infinite-index case, the descending induction of (iii) and the normal-core argument of (iv) recomputed. No change.

### res:P7.S5.R13.L40 -- EXACT; proof SOUND (minor: notation)
- `GlobalTheory.KerTie.intOff_xiEntry`, `GlobalTheory.xiCpl1_intOff`, `GlobalTheory.CplTwoInt.xiCpl2_intOff_tied`, `GlobalTheory.TopInt.xiTop_intOff`, `GlobalTheory.OmPhiInt.intOff_omPhi`, `GlobalTheory.KerTie.muq_intOff`, `GlobalTheory.KerTie.MuqUnit.intOff_of_val`, `GlobalTheory.KerTie.sNum_qOf_rowSG`, `GlobalTheory.CplTwoInt.ftY_intOff`, `GlobalTheory.GO.ChRoot.psi_root`, `GlobalTheory.KerTie.intAt_chArg_of_omPhi`, `GlobalTheory.UnipVol.intOff_volN_Cbe` (PROOF-READ); `Formalism.L2.Col.XiEntry`, `XiCpl1`, `XiCpl2`, `XiTop`, `XiTopG`, `PhiTop`, `ftY`, `ybSet`, `Formalism.L2.Col.ChIdx.Ok` (fields `muqQ`, `stabG`, `depthG`, `depthQ`), `Formalism.L2.Col.Chars.Tied`, `Formalism.L2.Col.IsMu0` (STATEMENT-READ); `GlobalTheory.Mem.Col2.BddG.omPhi_bdd_type`, `GlobalTheory.ColPeriod.EntQ.intAt_chArg`, `int_of_PhiQ` (STATEMENT-READ, dom 3, 1, 2).
```
  muqQ : ∀ (i : ℕ) (h : i < R.m) (P : rowSG Pr sel mu), P.1 ∉ Pr.vGs →
    cst.muq (i + 1) P = (((Ch.muVal ⟨i, h⟩ P.1)⁻¹ * (qValC (mu : Chr X.F X.E X.K) P.1)⁻¹ : X.Kˣ) : X.K)
```
- The printed `mu_{q,i+1,P} = mu_val(i,P)^{-1} q_val^{-1}` is 0-indexed in `mu_val`, consistent with the hypothesis `sigma_0(mu_val(j-1,v)) = mu_{0,j}(unif_v)` of (a).
- Change: one sentence at the start of the proof identifying the fields of the column data with those of the fields datum (`E_c = E_F`, `LL = K_F`), since the proof writes `LL` and the statement `E_F`.

### res:P7.S5.R13.L41 -- EXACT; proof SOUND
- `Formalism.L2.Ker.hypotheses_of_base_hypotheses`, `level_structure_counting`, `ambient_of_hypotheses`, `gluing_lattice_eq`, `lattice_integral_gluing`, `finite_index_of_fg`, `period_lattice_finitely_generated` (PROOF-READ); `Formalism.L2.Ker.HypOfHyp0`, `KerEntTied.Hyp0`, `KerEntTied.HypFree`, `KerEntTied.Hyp`, `KerRead.Hyp`, `Formalism.MainNotions.TaylorLogMetric.admitted`, `La`, `Hf`, `tor0` (STATEMENT-READ).
```
def KerEntTied.Hyp0 {ex : Extra D L hT Gi Gl K Y cX} (t : KerEntTied ex) : Prop :=
  t.amb.AA.FG ∧ ∀ u μ i, i < D.R.m → ∀ (c : (D.chTw u μ).cls i) (c' : (D.chTw u μ).cls (i + 1)), (t.rd u μ).pin (i + 1) c' →
    IsSdLat ((t.rd u μ).N i c) ∧ IsSdLat ((t.rd u μ).N (i + 1) c') ∧
    ∀ x, IntOff (t.O u μ).S ((t.rd u μ).Xi i c c' x)
```
- (B1) = `Hyp0`, (B2) = `HypFree`, conclusion = `Hyp` (= `KerRead.Hyp` clause by clause, matching `res:P7.S5.R11.D1` (e)). The torsion inclusions `ℓA_C ⊆ Λ_C`, `ℓB_C ⊆ Λ_C`, `ℓΛ_C ⊆ B_C` recomputed from `e_SS ∈ {-1,0,1}`. No change.

### res:P7.S5.R13.L42 -- EXACT; proof SOUND
- `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.hermitian_form_integral_values`, `rational_integrality_link`, `FL.sum_tau_trace`, `TI.trOK_gen`, `TI.sE_hom_gen` (PROOF-READ); `HfIntRec`, `IO.HfInt`, `IO.Good`, `LinkQInt`, `Formalism.L2.Ker.Base.QIntAll` (STATEMENT-READ).
```
def HfInt (T : Tor D) (La' : AddSubgroup (VC D N N')) : Prop :=
  ∀ x ∈ La', ∀ y ∈ La', ∃ a b : ℤ, Even (a - b) ∧
    Hf D T x y = (((a : ℝ) / Real.sqrt D.host.d : ℝ) : ℂ) + (b : ℂ) * Complex.I
```
- The `δ ≠ 0` hypothesis of `HfIntRec` is supplied by `res:P5.S1.R07` (ii) (Lean: `delta_nonzero_link`). Steps 2--5 recomputed: `Im(conj(δφ0(c1))δφ0(c2)) = κy`, `conj(c')cω0 = ((x-dy)+(x+y)√-d)/4`, `conj(c')c/m = ((2n2-n1)+n1√-d)/2`, `H = 2v/√d`. All 17 pointers dominate at most 30 declarations and state the step they point at. No change.

### res:P7.S5.R13.L35 -- EXACT; proof SOUND
- `GlobalTheory.Pdv.UnStd.mtType_of_frame_mul` (PROOF-READ), `GlobalTheory.KerJ.MtType`, `Formalism.L2.Host.DtTied` (all fields), `Formalism.L2.Host.HChar.OrderDvd`, `GlobalTheory.UnUnitCmp.Val.finUnit_pow`, `GlobalTheory.KerJ.CharModel.eDt_finPart` (STATEMENT-READ).
```
    (h : ∀ (j : Fin D.R.m) a, IsFinIdele a → mt (j.1 + 1) (Dt.eDt a) = (C.mu0 j * ξ).1 a) (u : D.what₂.Word) :
```
- The paper's 1-indexed `mu_{0,j}` (as in (CF1) of `res:P14.S2.R30ab` (c)) is `C.mu0 (j-1)`. Hilbert 90 in the two cases, the unitarity of `mu_{0,i+1} ξ`, `ξ(κ_∞) = 1` and `(σκ/|σκ|)^2 = σ(z)` recomputed. No change.

### res:P7.S5.R13.L36 -- EXACT (statement); proof SOUND (minor: Step 1 and notation)
- `GlobalTheory.Pdv.UnStd.mtType_stdO`, `GlobalTheory.Mem.Col2.TC.dtTied_true`, `GlobalTheory.Mem.Col2.dtIsoRational`, `GlobalTheory.Mem.LevTwist.levOk_twists`, `GlobalTheory.Mem.Col2.KDq_le_ker_of_tame`, `GlobalTheory.Mem.Col2.KD_le_ker_of_isMu0` (PROOF-READ); `GlobalTheory.Mem.Col2.TC.StdO`, `KDq`, `congQ`, `AtQ`, `DtQ`, `tildeQ`, `muTilQ`, `muTilQ_succ`, `ColIn.SQ`, `Formalism.L2.Host.HChar.TrivOn` (STATEMENT-READ).
```
def muTilQ (mu : Fin R.m → HChar H.E) (j : ℕ) : DtQ H SQ →* ℂˣ :=
  if h : 1 ≤ j ∧ j ≤ R.m then tildeQ H SQ (mu ⟨j - 1, by omega⟩) else 1
```
```
      rw [muTilQ_succ, tildeQ_mk _ _ ((KDq_le_KD _ _).trans (KD_le_ker_of_isMu0 (C.isMu0 j))), finPartI_eq_self ha] at h
```
- Changes: (1) Step 1 now says why `μ̃_j(e_Dt(a)) = μ_{0,j}(a)`: `μ̃_j` is `\widetilde{μ_{0,j}}` and `μ_{0,j}` kills `K_D` by (CF1), by the argument of Step 3 (pointer `KD_le_ker_of_isMu0`, dom 1). (2) The set of places `Q(μ)` of `res:P14.S2.R31b.L1` is now written `Q_E(μ)` in the statement and proof (four occurrences), because in this file `Q(μ)` is the set of rational primes of `res:P7.S5.R13.D1` (0) (one letter, two meanings).

### res:P7.S5.R13.L9 -- DEVIATION (minor), corrected; proof SOUND
- `GlobalTheory.T.kernelEntries_hyp_of_columnSideProperties`, `GlobalTheory.colSide_hyp`, `GlobalTheory.kerEntTied_hyp`, `GlobalTheory.kernel_datum_of_hecke_character_values`, `GlobalTheory.hypFree_of_top_int`, `GlobalTheory.TopInt.topInt` (PROOF-READ); `GlobalTheory.KerJ.ColSide`, `Formalism.L2.Col.Chars.Tied`, `GlobalTheory.TieLat.tie_AA_fg_and_sd`, `Formalism.L2.Col.twTopDepth` (STATEMENT-READ).
```
  deep : ∀ μ, D.R.m ≤ (t.cst μ).A ∧ 2 * (t.cst μ).M ≤ twTopDepth D.R
```
```
def twTopDepth (R : Ranks) : ℕ := 4 * R.m + 1
```
- Change: "2M at most the top twist depth" (an object defined nowhere in the paper) replaced by `2M ≤ 4m+1`.

### res:P7.S5.R13 -- DEVIATION (minor, pre-existing (H2)), corrected; proof OPEN (declared in the two Ledger remarks)
- `GlobalTheory.PdvClose.at_of_true_columns` (PROOF-READ), `GlobalTheory.KFiClose.kFi_of_tie` (PROOF-READ), `GlobalTheory.Pdv.At`, `GlobalTheory.Pdv.ColNorm`, `GlobalTheory.Mem.Col2.ColIn.JetsIn`, `Formalism.L2.Ker.Amb.JetsRatDeg`, `Formalism.L2.Ker.Amb.thInd`, `GlobalTheory.Pdv.IsEntC`, `GlobalTheory.Mem.Col2.TC.StdKer` (STATEMENT-READ).
```
def ColNorm : Prop :=
  ∀ a, B.R.m ≤ (I.cst a).A ∧ (I.cst a).M ≤ B.R.m ∧
    ∀ j, j ≤ B.R.m - 2 + 1 → ∀ (b : (I.idx a).β j) (P : rowSG (B.primes X) I.sel (I.tup a)), P.1 ∈ (B.primes X).vGs → (I.idx a).h j b P = 1
```
```
  ∀ (N : Submodule (𝓞 X.E) (Sp X.E a)) (N' : Submodule (𝓞 X.E) (Sp X.E b)) (c : ℕ) (x : HomE X.E a b), InRange Sall D c N N' x →
    ∀ m : DVar X.Tau a b →₀ ℕ, (∀ τ, degAt m τ = dg τ) → ∃ k : X.K, A.σ₀ k = (A.chiF a b N N')⁻¹ * jetC A.cD (A.thInd Sall N N' c x) m
```
- (H1) as reworded by the fourth pass is exact (`m ≥ 2` under (H0), so `m - 2 + 1 = m - 1`).
- Change: (H2) read "the jets of I, multiplied by the determinant characters, lie in LL"; the Lean (`JetsIn` = `JetsRatDeg I.A ...` with degrees `∑ r, (B.wts.nuW u (i + 1) τ).w r`) multiplies the jets of the induced theta functions by the inverse character factor `chiF` of the ambient datum of I and asks for membership in `σ0(LL)`. (H2) now says this and that the induced theta functions are not defined in the paper (pointer to `res:P7.S5.R13.L9.ledger`).
- Proof: every step re-read against `at_of_true_columns`; the steps (RK), (Pin) (through `res:P7.S5.R13.L10`) and the stabiliser kernel law are the declared open items of the two Ledger remarks; nothing else is missing.

### res:P7.S5.R13.rem -- remark; claims checked against `at_of_true_columns`; no change.

### res:P7.S5.R13.L10 -- DEVIATION (minor), corrected; proof OPEN (declared)
- `GlobalTheory.T.conditions_at_standardKernelComparison_trueColumns`, `GlobalTheory.Pdv.duty_of_std`, `GlobalTheory.Pdv.colSide_of_std`, `GlobalTheory.Pdv.colSide_of_choices`, `GlobalTheory.Pdv.FormsStd.formsAre_stabStd` (PROOF-READ); `GlobalTheory.Pdv.Duty`, `GlobalTheory.KerJ.FormsPin`, `GlobalTheory.KerJ.FormsAre`, `GlobalTheory.KerJ.StabPin`, `GlobalTheory.Pdv.stabStd`, `Formalism.L2.Ker.KerEntTied.RK`, `Formalism.L2.Ker.nuT`, `GlobalTheory.Mem.Col2.TC.rho_jet_mem` (STATEMENT-READ).
```
  forms : ∃ t' : KerEntTied ex, GlobalTheory.KerJ.ColSide t' ∧ GlobalTheory.KerJ.FormsPin t'
```
- Change: in (d) the statement used the standard stabiliser datum (defined only in the proof) and the relation "pinned to k'" (`StabPin`, defined nowhere in the paper); both are now marked: "(defined in the proof)" and "(a relation ... which this paper does not define; see `res:P7.S5.R13.L9.ledger`)". The open steps (RK) and (Pin) remain in the Ledger, sizes re-checked (6, about 60 with shared; 40, `level_quotient_eq_twisted_top` 31, `level_congruence_eq_twisted_k1` 29).

### res:P7.S5.R13.L11 -- EXACT; proof SOUND
- `GlobalTheory.T.kernelPairScalars_isUnit_trueColumns`, `GlobalTheory.Pdv.unUnit_stdKer` (PROOF-READ). No change.

### res:P7.S5.R13.L43 -- EXACT (under its hypotheses); proof SOUND; definition harmonised with D2
- `Formalism.L2.Col.xiTopTilQ_holds` (PROOF-READ, both cases), `Formalism.L2.Ker.AtRow`, `Formalism.L2.Ker.OverRow`, `Formalism.L2.Col.Sc.Fr.topFrA`, `Formalism.L2.Col.XiTopG`, `XiCpl2`, `ftY` (STATEMENT-READ).
```
  fr P d := if h : (d.1.til (ST := Pr.vT u) (Pr.piT u)).Ok ∧ Pr.piT u ∉ P.1.asIdeal then
      tfaExtZ (N_m_succ R) (d.1.liftFr ⟨P.1, hQS P.1 P.2⟩) (algebraMap (𝓞 X.E) X.E (Pr.piT u))
```
```
    have hOk : (d.1.til (ST := Pr.vT u) (Pr.piT u)).Ok ∧ Pr.piT u ∉ P.1.asIdeal :=
      ⟨d.2.til (fun Q => conj_piT_notMem hPr u Q) hpi, hpi P⟩
```
- Change (request of referee 1): one sentence in the statement saying that under the hypotheses the tilt of d is valid, so the printed notion of "lies over" is that of `res:P7.S5.R13.D2` (b).

### res:P7.S5.R13.L44 -- EXACT; proof SOUND
- `GlobalTheory.T.standardKernelData_with_standardBaseLevels`, `GlobalTheory.Pdv.stdKer_stdRd`, `GlobalTheory.Mem.Col2.TC.kerRd_top`, `kerRd_Th`, `chiRec_lat` (PROOF-READ); `GlobalTheory.Mem.Col2.TC.kerRd`, `GlobalTheory.Mem.Col2.xiAt`, `GlobalTheory.Pdv.StdRd`, `Formalism.L2.Ker.TopChain`, `GlobalTheory.TopStep.tilOk_of_avoid` (STATEMENT-READ).
```
  pin i c := i + 1 ≤ B.R.m ∨ ∃ d, OverRow (Pr := B.primes X) (R := B.R) I.sel (I.tup a) u d ((I.stp u a i).rep c).1.1
```
- Change: the reference for "lies over a row point" in the statement now names `res:P7.S5.R13.D2` (b) (the formal `OverRow`) and says that for the column data of I it is the notion of `L43`.

### Ledger remarks
- `res:P7.S5.R13.L9.ledger`: (RK) `GlobalTheory.T.coefficientFieldCondition_of_standardKernelComparison` (dom 6; `latSum_thInd_eq_thC` 3, `indTieD_of_la` 30, `inBox_xiAt` 8, `rhoIs` 5) and (Pin) `GlobalTheory.T.trueChain_stabilizers_eq_standardBaseLevel_points` (dom 40; `level_quotient_eq_twisted_top` 31, `typePrimeLevel_lastStep_symmetricRows_eq_twistLevel` 2): sizes confirmed; its claim that the proof of `L9` is complete agrees with my review of `L37`--`L42` and `L9`. Kept unchanged.
- `res:P7.S5.R13.ledger`: `classSum_term_law_stabiliser_target` (dom 243) = `term_law` (242), `GlobalTheory.T.pairKernelLaw_of_finiteDatumLaw` (50), `GlobalTheory.T.lastStepDatum_law_topLevelStabilizer` (169), inside `kFi_of_tie` (335; the rest is `kernelOperator_maps_stabiliserEquivariant_forms` 81 = `res:P6.S2.R07` (ii), `kerTie_entire` = `L32`, `memberForms_stable_of_reference_tuple` 3). Change: the two short names qualified. Kept.
- No inherited items (neither remark cites a Ledger of another file). Nothing restored, nothing removed.

### Addendum (same run) -- res:P7.S5.R13.L40 statement
- After the entry above: the statement of (a) used `mu_val(j-1,v)` (0-indexed, as the Lean `t.Ch.muVal j v` with `j : Fin m` against the 1-indexed `mu_{0,j}`), while (A2) of `res:P13.S2.R10.D1` writes the same value `mu_{val,i+1}(P)` (1-indexed; Lean `muqQ`: `cst.muq (i + 1) P = (((Ch.muVal ⟨i, h⟩ P.1)⁻¹ * ...`). Verdict changed to DEVIATION (one symbol, two indexings); fix: a parenthetical in (a) fixing the 0-indexing and naming the corresponding value of (A2). Proof unchanged (it already uses the 0-indexing). Build rerun: OK, 67 pages, 0 undefined control sequences, 0 multiply defined labels.
