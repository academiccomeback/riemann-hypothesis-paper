# Evidence for chunk P8_S4_f (unit P8.S4.R07, "The archimedean carrier")

Output: `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex`. Compiled with `build_section.py`: OK, **26 pages**, 0 undefined control sequences, 41 undefined references (all to results of other chunks), 12 overfull boxes (max 61pt, long Lean names and long inline formulas).

## 0. Split (rule W9; the note says "Split REQUIRED", with a tracing queue)

The proof was read first (top layers PROOF-READ, see section 2). Lemma list delivered (labels `res:P8.S4.R07.L<n>`, each with its own `\Lean` line):

| label | kind | content | first Lean root |
|---|---|---|---|
| L1 | construction | archimedean Hida settings, place configurations, global size data, thresholds, Gram kernels, Fourier coefficients, lattices, tower datum `mkData` | `Formalism.FourierDecayAlt.C.HidaSetting` |
| L2 | definition | the eight real inputs | `Formalism.FourierDecayAlt.PB.RealInputs` |
| L3 | definition | tie datum, frames, representatives, cut-off vectors, standing and size hypotheses, pinning, the carrier (C0)-(C5) | `Formalism.L2.SG.SpectralTiesReal.CarrierFull` |
| L4 | lemma | real inputs from eight place-wise statements | `Formalism.FourierDecayAlt.P.real_inputs_concrete_holds` |
| L6 | lemma | the built bounds (approximation by compact truncations) | `Formalism.FourierDecayAlt.KB.BuiltBounds2Cpt` (proof `Final.pb_builtBounds2Cpt`) |
| L5 | lemma | place-wise statements from the built inputs | `Formalism.FourierDecayAlt.P.jct_parts_loc_cpt` |
| L7 | lemma | archimedean uniform constants | `Formalism.FourierDecayAlt.P.RealInputsCompactSupport.real_inputs_closed_compact_support_of` |
| L8 | lemma | the carrier side | `Formalism.L2.SG.Pf.CarrierXAll.carrierXSideP_of_leaves` |
| R07 | theorem | the archimedean carrier | `GlobalTheory.CarrierGap.carrierP` |

Order in the file: L1, L2, L3, R07 (statement), L4, L6, L5, L7, L8, proof of R07, Ledger remark. (L6 is placed before L5 because L5 uses the vocabulary of L6.) The editors should number them and re-run the order check.

## 1. Root check and disagreements between sketch and Lean

- First root `GlobalTheory.CarrierGap.carrierP : Formalism.L2.SG.PoincareAmplitudeLowerBounds.CarrierP` is indeed the statement of the unit (PROOF-READ). Printed statement follows Lean (quantifier order: exists C4>=1, CA0; forall CA>=CA0, CA>=1; forall C0,CG,CDel,cT,Cb with the five side conditions; exists k0; forall Cg,cb,Cw,cTf,CT,C0f with cb,cTf>0; exists C'0,Cl0; forall C'>=C'0, Cl>=Cl0; forall data; nine hypotheses (Ties, u != u', k0<=k, Hyp0, place compatibility, SzHyp, i0=i0', PtRepExists, NuQPin) => CarrierFull).
- Sketch says "the archimedean objects required by R27". In the census this is C10-R27 = paper unit **P8.S3.R05** ("Theorem A"), not P8.S4.R27. The printed text refers to P8.S3.R05 for the notion of tower datum.
- Sketch says "positive-definite Gram kernel": Lean has positive **semi**definite (`TB.PSDOn` = `Matrix.PosSemidef`). Printed: "positive" = hermitian positive semidefinite.
- Sketch says "uniformly in the family": the Lean statement is pointwise in the point `D : D7` with constants chosen before the point (no family appears). Printed accordingly.
- CarrierFull contains, besides `RealInputs`, the conclusions `Compat`, `BaseFromX`, `TopTie`, `VJoint` (and the equalities S.CA = CA, S.G = gOf D e, S.de, S.de', S.l), which the sketch omits. Printed as (C0)-(C4).
- The energy `jn` of the Lean statement is `(massDataY ...).IntN`, which equals `IntNX X u u' psi` by `rfl` (`Formalism.L2.SG.Pf.Carrier.EnergyPf.intN_massDataY`, PROOF-READ). So the auxiliary data X0, sd, C, Th, F0, what2, vR, Q enter only vacuously; they are kept as universally quantified parameters in the printed statement (dropping them would make the printed statement stronger than Lean if `PairSys` or `FlagG` were empty).
- RealInputs is proved in Lean for **all** kernels (Kr, Th, e) (L7), but CarrierFull asserts it only for `dOf S Y.delta Y.M u u'` (the local-model kernels). Printed: (C5) for the local-model kernels, with the remark that it holds for all.
- The unit lists `Formalism.FourierDecayAlt.KB.BuiltBounds2Cpt` as a root, and so does P8.S4.R27. The proof `Formalism.FourierDecayAlt.Final.pb_builtBounds2Cpt` (dom 1012) lies in this unit's dominator cone (its tracing-queue items `sumFormOfLoc`, `pt_poly`, `germ_rate_bound` are inside it), so the built bounds are proved here as L6 (Remark `rem:P8.S4.R07.L6.owner`). Editors: reconcile with the writer of P8.S4.R27.
- Two different `Hyp0` exist: the statement uses `Formalism.MainNotions.S.Cnt.Hyp0` (= StandingHypotheses and StandingNumericalData and 1 <= C0f), not `Formalism.MainNotions.VanishingOnXAndXPlus.Hyp0` (root of P8.S5.R11, P8.S5.R26). Printed in full in L3(d).
- `J.SzHyp` is a root of P8.S5.R07, which is later in file order; it is therefore unfolded here (L3(d)) instead of being cited.

## 2. Lean declarations read

PROOF-READ (proof body read, text follows it):
`GlobalTheory.CarrierGap.carrierP`; `GlobalTheory.carrierNeedsFromD`; `Formalism.L2.SG.SpectralTiesReal.carrierP_of_compact_model`; `Formalism.FourierDecayAlt.P.RealInputsCompactSupport.real_inputs_closed_compact_support_of`; `Formalism.FourierDecayAlt.P.real_inputs_concrete_holds` (composition); `Formalism.FourierDecayAlt.P.gram_positive_semidefinite`; `...P.words_pos_of_parts`; `...P.wave_estimate_of_integral`; `...P.lift_estimate_of_base`; `...P.block_estimate_of_base`; `...P.level_zero_estimate_product`; `...P.cutoff_of_parts`; `...P.poisson_input_of_parts`; `...P.jct_parts_loc_cpt`; `...P.lemma_E_of_model`; `...P.plane_exponential_bound_of_places`; `...P.plane_wave_bound_of_local_bounds`; `...P.PBB.waveV_core`; `...P.PBASM.core`; `...P.PBASM.psd_of_tendsto`; `...P.PBASM.builtBounds2CptOfLeaves`; `...P.PBASM.builtBounds2CptOfParts`; `...P.built_bounds_compact_of_head_top`; `...P.pb_builtBounds2Cpt_of_mkTop`; `...P.built_bounds_compact`; `...Final.pb_builtBounds2Cpt`; `...P.PBC.sumFormOfLoc` (top level only); `...P.PBA.limit_closed` (first clause); `...P.integral_formula_passes_to_limits` (first part); `Formalism.L2.SG.Pf.CarrierXAll.carrierXSideP_of_leaves`; `...CarrierXAll.carrierDataBuilt_of_hyp` (top level: the calls are listed, the called lemmas are not read); `...CarrierXAll.energy_compact_test_bound` (top level); `...CarrierXAll.liftAt3_exists`; `GlobalTheory.CarrierGap.xLeavesP_of_pinsPG` (top level); `Formalism.L2.SG.Pf.Carrier.EnergyPf.intN_massDataY`.

STATEMENT-READ (definitions and statements):
`PoincareAmplitudeLowerBounds.CarrierP`; `SpectralTiesReal.CarrierFull`, `STies`, `gOf`, `deOf`, `lOf`, `massDataY`; `PB.RealInputs`, `PB.PoissonInput`; `TB.Data` and all of `StatementTB.lean` lines 1-260 (GramPSD, WordsPos, EstWave, PoissonStep, EstLift, EstBlock, LatticeSums, EstE, Cutoff, LeadingDomination, ...); `J.Frames`, `J.WaveFn`, `J.SzHyp`, `J.thrS`, `J.thrP`, `J.supA`, `J.LaB`, `J.LapB`, `J.LadB`, `J.CV`, `J.cemb`, `J.semb`, `J.eLat`, `J.dm`, `J.coord`, `J.EmbFacts`, `J.EuclidFrame`, `J.TraceDual`; `S6.perLat`, `twLat`, `liftLat`, `dualLat`, `dualIdl`, `idl`, `dd`, `rd`, `nuBlock`, `TwIsFLattice`; all of `StatementC.lean` (HidaSetting, PlaceData, nLoc, gramLoc, gram, N1, psiInf, Nhat, admitted, AdmN, wall, mkData, base, ThmPPos, GridsOK, ThmPInt, PlaneWaveBoundAllPlaces, OffDiagonalLiftBound, CorollaryT, LemmaE, EnergyLinkC, PropGram, *OfParts, RealInputsConcrete); `B.RealPlaceData` and `StatementB.lean` lines 14-260 (Bessel transform J_F, normSq, Ph, CCle, InCC, ...); `Sz.Glob` and `StatementSz.lean` lines 1-270 and 509-613 (Cfg, Ok, Small, IsWord, FormalDegreeLower, SizeData, MassRatios, LBound, ColumnCount, ChoiceOfT, Glob.Hyp, thrSet, lamThreshold, lamPrimeSq); `D.LevTower`, `D.vecV`, `D.bSt`, `D.kapG`, `D.toStd`; `RealObj` lines 20-110, 230-520 (fam, famSc, Zhat, Dl, Gv, frm, ZX, ZhatO, GX, IsDFrame, IsDFrameX, unscaledFrameConjugatedOperator, IsPtRep, gamW, nHead, nW, VtPt, PtRepExists, NuQOK, NuQPin, muStab, TopTie, BuiltFromX, BaseFromX, VJoint, CarrierInput); `TermOp.OO`; `MainNotions.S.Point`, `ptEntry`, `ptMat`; `DataInst.ptOfList`, `DataInst.dOf`, `DataInst.Compat`; `EnergyPf.IntNX`, `RealObj.IntC`, `MassDataConc.kapN`, `LocVol.locOf`; `MainNotions.S.Cnt.Hyp0`, `Cnt.Stand`, `MainNotions.S.StandingHypotheses`, `MainNotions.S.StandingNumericalData`; `KB.BuiltBounds2Cpt`, `KB.ArchimedeanUniformConstantsCompactSupport`, `KB.IsLeadingFormSetting`, `KB.IsLeadingFormPlace`, `KB.Pl`, `KB.plT/plnu/plm/plTop`, `KB.IntAll`, `KB.WaveLoc`, `KB.LiftLoc`, `KB.GermLoc`, `KB.CptCoef`, `KB.LimitClosed`, `KB.LimitInt`, `KB.WaveOfLoc`; `PBASM.WaveLocB`, `LiftLocB`, `GermLocB`, `PosB`, `DecayUnif`, `IntB`, `ThresholdsPositive`, `BuiltBounds2CptOfLeaves`, `PBASM.cutN`, `cutSeq`; `JC.WaveByPlaces`, `JC.HidaCurvatureBarriers`, `JC.SumFormConcrete`, `JC.ThresholdsLift`, `JC.IsModelPlace`, `JC.ThmPIntPlace`, `JC.ThmPIntOfPlaces`, `JC.PropGramOfPlaces`; `D.NhatCovol`; `PBL.lamTop`; `crystallineComparison.SumForm` and lines 10-60 of `LatticeHerglotzBound.lean`; `JCT.jvModel`; `SpectralTiesReal.CarrierSideBoundPositive`; `Pf.CarrierT.CarrierDataBound`; `CarrierXAll.XLeavesP`, `LiftAt3`, `lenI_big`, `polys`, `scale_le`; `CarrierT.decayThreshold`; `BridgeLemma.szh_gap`, `szh_k_le`; `WuDec.gapOK_of_big`; `SzHypOf.deOf_eq`; `P.PBJoint.prod_dlB`; `P.jct_isBuiltPlace_mono`; census entry `audit_C10#C10-R30` (and C10-R27, R29, R31-R33 for context); unit `P6.S6.R43a`/`R43d` as written in `P6_S6_f.tex`.

Dominator sizes used for the split: carrierP 4948 = carrierNeedsFromD 2948 (model_place_built_holds 1935 [P8.S4.R27], pb_builtBounds2Cpt 1012 [this unit]) + lemma_model 1380 [P8.S4.R16] + carrierXSideP_of_leaves 260 + carrierP_of_compact_model 120 + about 180 small children.

## 3. Results used that are not in the unit's deps

- `P8.S3.R05` (tower datum and its estimates: the notion of tower datum).
- `P8.S3.R14` (local model at the places over g0 g1: the kernels Kr, Th, e of (C5)).
- `P3.S4.R02` (the point), `P3.S4.R08a` (tied points).
- `P8.S4.R12` (radial theory / Capelli-type operators, only in the description of built place data and of leading-form places).
- Deps listed but not used in the text: `P4.S4.R00a`, `P5.S2.R11`, `A.8.5`, `P6.S6.R43b`, `P7.S1.R01` (the notion "top place" is used through P3.S4.R02). No call of P5.S2.R11 / A.8.5 was met in the declarations read (the index edge may come from the unread subtrees, e.g. the Vandermonde polynomial integral `pt_poly`).
- Forward references: none in proofs. (A former reference to P8.S5.R06 in a remark was replaced by plain words.)

## 4. STATEMENT PASS (unit was Ready C)

Unfolded until only earlier notions or standard mathematics remain, with these one-level stops (each named in words in the text and listed in the Lean line of L1 or L3):
- `CarrierP` -> theorem R07 with (H1)-(H7); `Ties D` -> "tied" (P3.S4.R08a); `Hyp0` -> printed in full (standing hypotheses and numerical data, all inequalities displayed); `J.SzHyp` -> printed clause by clause, including MassRatios, LBound, ColumnCount, ChoiceOfT, FormalDegreeLower, Glob.Hyp, Cfg.Ok, Cfg.Small, IsWord; one-level stops: the row index `idxRow` of D* and the four monomials `xHat`, `lamHat`, `lamPrimeHat` of `thrSet` (named, not displayed).
- `PtRepExists`, `NuQPin` -> L3(e); one-level stops: the precise normalisation of the D-frame pair (`IsDFrame`: described in words), the measure `muStab` (described as a product of scaled Lebesgue measures), the sign normalisation `signPt` in `ptOfList`.
- `CarrierFull` -> L3(f) (C0)-(C5); `Compat`, `BaseFromX`, `TopTie`, `VJoint` printed with formulas; one-level stop in VJoint: the local orbital operator `D.vecV` (described as an integral over a stabiliser normalised by (nu', m0); its ingredients `orbJ`, `muR`, local `IsDFrame` not unfolded).
- `PB.RealInputs (dOf ...)` -> L2 (eight properties, all displayed) applied to the tower datum L1(e).
- `C.HidaSetting` -> L1(c): all fields; `PlaceData.RR`, `.G`, `.f0` are data without axioms; `B.RealPlaceData` fields listed; one-level stop: `IsSection` (named). `Sz.Glob` fields and derived quantities displayed.
- `STies` -> L3(a): one-level stop: `AdBridgeIso`, `Full` (column forms FN, local models delta, M), `SIso`, `AutTie`, `MeasTie`, `IsCharAF`, `IsStdChar`, `MeasCompatψ`, `LocCompatX` (named in words).
- `massDataY.IntN` -> `IntNX` (rfl) -> j_n(u,u') printed as the Lean formula; one-level stop: the local volume factors (`LocVol.locOf`: volZZ, volPP, localVolumeArchimedean, localVolumeAtPlace) and `IntC` (= `intCe`, the archimedean energy integral) named, not unfolded.

## 5. DELEGATED TO THE FORMALIZATION (pointers of kind (c)) - 28

| declaration | evidence | why routine |
|---|---|---|
| `Formalism.FourierDecayAlt.P.gram_positive_semidefinite` | PROOF-READ | Schur product theorem by induction over the places |
| `...P.words_pos_of_parts` | PROOF-READ | product of non-zero polynomial values from the grid clause |
| `...P.wave_estimate_of_integral` | PROOF-READ | repackaging of (P3), (P4) |
| `...P.trace_dual_alt` | STATEMENT-READ (`J.TraceDual`) | classical trace-dual description of the dual lattice |
| `...P.euclidean_frame` | STATEMENT-READ (`J.EuclidFrame`) | Minkowski embedding: discrete, full, covolume comparison |
| `...P.twistedIsRealOrderLattice` | STATEMENT-READ (`S6.TwIsFLattice`) | twisted lattice is a lattice over the real integers |
| `...P.lift_estimate_of_base` | PROOF-READ | identity (`exact h`) |
| `...P.block_estimate_of_base` | PROOF-READ | identity |
| `...P.level_zero_estimate_product` | PROOF-READ | limit of a finite product |
| `...P.cutoff_of_parts` | PROOF-READ | discard of a premise |
| `...P.plane_wave_bound_of_local_bounds` | PROOF-READ | the block-Schur argument is written out in the text |
| `...P.PBB.waveV_core` | PROOF-READ | same (core computation, product probability vectors) |
| `...P.PBASM.psd_of_tendsto` | PROOF-READ | closedness of the PSD cone |
| `...P.PBA.limit_closed` | STATEMENT-READ (`KB.LimitClosed`), first clause PROOF-READ | extraction of convergent probability vectors and passage to the limit in finitely many inequalities |
| `...P.integral_formula_passes_to_limits` | STATEMENT-READ (`KB.LimitInt`), first part PROOF-READ | dominated convergence with the uniform decay, compactness of simplices |
| `...P.theorem_P_integral_of_places` | STATEMENT-READ (`JC.ThmPIntOfPlaces`) | Fubini over the places, product structure |
| `...P.unipotent_dual_lattice_covolume` | STATEMENT-READ (`D.NhatCovol`) | explicit covolume formula |
| `...P.plane_exponential_bound_of_places` | PROOF-READ | choice of big places; argument written out |
| `...P.gram_proposition_of_places` | STATEMENT-READ (`JC.PropGramOfPlaces`) | product of local Gram identities |
| `...P.jct_isBuiltPlace_mono` | STATEMENT-READ | monotonicity in a constant |
| `...P.PBJoint.prod_dlB` | STATEMENT-READ | covolume as a product of local factors |
| `Formalism.L2.SG.Pf.CarrierXAll.lenI_big` | STATEMENT-READ | power of k log k beats a polynomial; method given in the text |
| `Formalism.MainNotions.BridgeLemma.szh_k_le` | STATEMENT-READ | read-off from the standing hypotheses |
| `Formalism.MainNotions.BridgeLemma.szh_gap` | STATEMENT-READ | read-off from the standing hypotheses |
| `Formalism.L2.SG.Pf.WuDec.gapOK_of_big` | STATEMENT-READ | numerical threshold for N >= 1801 |
| `Formalism.L2.SG.Pf.CarrierXAll.polys` | STATEMENT-READ | three polynomial inequalities with explicit constants |
| `Formalism.L2.SG.Pf.CarrierXAll.scale_le` | STATEMENT-READ | one-line scaling inequality |
| `Formalism.L2.SG.Pf.SzHypOf.deOf_eq` | STATEMENT-READ | two definitions of de agree under the last clause of the numerical data |

Classical facts cited by name: Schur product theorem; Minkowski's theorem on the embedding of a number field and the trace-dual lattice (Neukirch, ANT, Ch. I Prop. 5.2, Ch. III §2); Fubini's theorem; dominated convergence; compactness of the simplex.

## 6. Ledger entries (real arguments used and not reconstructed), with Lean entry points

Printed in Remark `rem:P8.S4.R07.ledger`:
- (L1) convergence of the truncated module forms: `Formalism.FourierDecayAlt.P.limit_of_module_forms` (shared, outside this unit's dominator cone).
- (L2) local wave and lift bounds for compactly supported coefficients: `...P.PBASM.waveLocB_of_cpt`, `...P.PBASM.liftLocB_of_cpt`, `...P.StandardPairingDecay.pStdC_of`, `...P.radial_head`, `...P.pb_headTop_of_mkTop` (dom 538, shared), `...P.top_truncation_of_averages` (dom 62, shared), `...P.degree_of_lift_pairing` (shared).
- (L3) local top statements: `...P.top_local_built_places`, `...P.degree_top` (dom 227; with `...P.VandermondePolynomialIntegral.pt_poly`, dom 118), `...P.top_ratio`, `...P.vector_valued_types` (shared).
- (L4) germs (via Theorem U, `...P.germ_rate_bound`, dom 96, -> `germ_expansion_applies` -> `germ_rate` [P8.S4.R30]), `...P.germ_parts_compact_support`, `...P.kernel_continuity_built`, positivity `...P.positivity_bound`, integral forms `...P.integral_bound_of_parts`, uniform decay `...P.uniform_decay_of_place` / `...P.uniform_decay_of_heads`, thresholds `...P.PBASM.thrPos`.
- (L5) block sum form: `...P.sum_form_of_local_statements` = `...P.PBC.sumFormOfLoc` (dom 156) with `...P.PBC.sumFormConcrete_of`, `...P.PBC.pbc_lstdSum`, `...P.PBC.pbc_sizesSup`, `...P.PBC.pbc_blockLatV`.
- (L6) analytic inputs at a real place: `...P.radial_module_form`, `...P.positive_density_compact_support`, `...P.level_form_sesquilinear_moderate`, `...P.theorem_P_module_compact_support`, `...P.radial_measure_is_haar`, `...P.levels_of_built_setting`, `...P.slices_finite_regularity_built`, `...P.top_positive_semidefinite`; and the three small statements used by `lemma_E_of_model`: `...P.lemma_E_of_residue`, `...P.level_zero_holds`, `...P.good_of_admissible`.
- (L7) place-wise transfers not written out: `...P.positivity_of_module`, `...P.off_diagonal_lift_bound_of_places` with `...P.third_polynomial_prime_combine`, `...P.blockEstimateOfCosetSum` (with `...P.corollary_T_of_sum_form`), `...P.gram_at_built_place` with `...P.orbital_integral_cutoff_scalar`, `...P.relevant_points_holds`; and the lift/top product transfers `...P.PBA.liftOfLoc_statement`, `...P.PBA.top_of_local` (described as "analogous" to the wave transfer, not read).
- (L8) existence of top lifts: `...P.top_lift_exists` (dom 152, shared).
- (L9) the carrier construction: `GlobalTheory.CarrierGap.xLeavesP_of_pinsPG`, `xPinsP_ofG` (with `CarrierXAll.kFinNZ_of`, `kFinDense_holds`, `CompanionTheory.Lime.BM.uniqGap_holds`, `CarrierT.capacity_from_hermitian_char`), and the construction/checks inside `CarrierXAll.carrierDataBuilt_of_hyp` (`carrierDataBuilt_of_towers`, `isBuiltPlace_carrierInT`, `coefCC_carrierInTc`, `lift_compact_test_towers`, `jointTensor_compact_test`, `rZero_carrierInT`); includes the identification of prod j^mod with prod ||J_f||^2 / Gamma_lev(0) (INFERRED reading).
- (L10) the energy identity: `CarrierXAll.energy_compact_test_bound` via `EnergyNF.energy_norm_bound_third_form`, `JointPin.placeNormG_of_pin`, `Pf.ProdConvCut2.prodConv_holds`, `S.Pv.MSTypP.lemmaMSStd_holds`.

INFERRED statements in the text (marked as such there): the role of Gamma_lev(0) in Lemma E for built settings (L7 Step 3); the description of the leaf statement (L8 Step 2); the reading of the level-0 identity (L8 Step 4); "analogous product argument" for lift/top transfers (L6 Step 3, ledgered).

## 7. Notes for the editors

- Several inputs of this unit are dominated by `UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound` (shared with other results), hence owned by no unit of Part VIII according to the dominator tree: `limit_of_module_forms`, `radial_head`, `degree_of_lift_pairing`, `pb_headTop_of_mkTop` (538), `top_truncation_of_averages` (62), `top_lift_exists` (152), `pStdC_of`, `vector_valued_types`, `orbital_integral_converges`, `radial_module_form`, `level_form_sesquilinear_moderate`, `radial_measure_is_haar`. Decide where they are proved.
- The unit is far from fully proof-read: the main line (all assembly levels, intermediate statements, constants) is on the page; the deep analytic leaves (about 1,500 dominated declarations) are ledgered.

Page count reported by the harness: **26**.

## 8. DELEGATED TO THE FORMALIZATION - additions made in the referee repair

| declaration | evidence | why routine |
|---|---|---|
| `Formalism.FourierDecayAlt.P.embedding_facts` | STATEMENT-READ (`J.EmbFacts`) | injectivity of the embedding, bijectivity of the coordinates, norms of coordinates |
| `Formalism.FourierDecayAlt.P.corollary_T_of_sum_form` | PROOF-READ | composition of three statements |
| `Formalism.FourierDecayAlt.P.blockEstimateOfCosetSum` | PROOF-READ (via `BaseGramNonnegativity.estBlockOfSumForm_ok`, 20 lines) | enlarge the support of a probability vector; non-negativity of the N0-sum; monotonicity in M |
| `Formalism.FourierDecayAlt.P.lemma_E_of_residue` | PROOF-READ (via `Dx1.d_lemmaEOfRR0`, 16 lines) | unfold the component family setting at level 0 and empty points, rewrite with the level-zero and position statements, multiply the limit by 1/Gamma_lev(0) |
| `Formalism.FourierDecayAlt.P.lemma_E_of_model` | PROOF-READ (33 lines) | composition of limits with theta -> sigma*theta |
| `Formalism.FourierDecayAlt.P.PBJoint.prod_dlB` (now also cited in L6 Step 3) | STATEMENT-READ | covolume as a product of equal local factors (formula of `D.NhatCovol`) |

## REVIEW RESPONSES

Referee pass (P8_S4_f, 2026-11-23). One line per finding of `E:/Riemann Hypothesis/paper/tex/reviews/P8_S4_f.review.md`.

1. Inner-product convention (major): conventions paragraph now says conjugate-linear in the first variable, as in P8.S3.R05 (A14) and as Mathlib's `inner` in `TB.Data.Cutoff`, `C.PropGram`; the identities G(p,q) = <V_t(q),V_t(p)> in (viii), (C3)(a), (P8) are then exactly Lean's. Fixed.
2. Statement not self-contained (major): printed the monomials x^_b, lambda^_{b,s}, lambda'^_b of the threshold set (`Sz.xHat`, `lamHat`, `lamPrimeHat`), idx_row (`Sz.rowIdx`), the sign normalisation sgn(p) (`DataInst.signAux`), the D-frame conditions (`RealObj.IsDFrame`, `IsDFrameX`, with `matW`, `eN`, `xPr`, `xUn`), the measure of the pinning (`RealObj.muStab`, `stCoord`, `FreeE`), regular gamma (`RealObj.IsReg`, `RegX`); listed the compatibilities of the tie datum in words (checked against `STies`, `S.AutTie`). Partly fixed: the internal definitions of the measure/local compatibilities of STies, of the local volume factors and I_C in j_n (`LocVol.locOf`, `RealObj.intCe`), of the local orbital operator `D.vecV` and of the section property in (S5) remain one-level stops, named in words.
3. L4 (iv) conjugations (major): rewritten after `P.poisson_input_of_parts` (PROOF-READ): fixed embeddings iota_x, Lambda'_i = Lambda_i, emb_i = iota_infty, dm_i(l) = dm(-l), phi~ = phi o cj with cj the partial conjugation (`Cx2.cj`, `cj_cemb`, `re_cj`); dual pairing computed with the stated inner product. Fixed.
4. L6 Step 3 normalisation (major): normalised local kernels g = G^v/size_v, hatB with 1/dl, mixtures of normalised kernels, as in `KB.gN`, `KB.mix`, `KB.hatB`, `KB.WaveLoc`; size factors removed; covolume identification pointed to `PBJoint.prod_dlB`. Fixed.
5. L6 statement (b)-(d) (major): (b) dl(i) = rd^{2nu(i,1)}/delta_g printed (`KB.dlB`, `D.deG`); (c) quantifier "for theta>0" and support of theta added; (d) lift bounds below the top (`JC.LiftBelowTop`, range i <= r) and the top diagonal bounds (`JC.LiftTopDiag`, witness `PBL.lamTop` as in `PBASM.core`) stated as inequalities. Fixed.
6. Totality conventions (minor): x/0 = 0, sqrt of negatives = 0, sup of empty/unbounded = 0 stated in the conventions. Fixed.
7. iota_infty (minor): defined with fixed embeddings iota_x independent of S (`J.cemb` uses `w.embedding`), with the remark that covol does not depend on the choice. Fixed.
8. (S5) fields (minor): k >= 1, T > 0, T' > 0 added (`B.RealPlaceData.k_pos`, `T_pos`, `T'_pos`). Fixed.
9. L2 (iv) (minor): emb_i injective only for 1 <= i <= r+1 (`J.Frames`); Fourier transform normalisation stated. Fixed.
10. (P4), (P7) wording (minor): (P4) is the bound at l != 0 only (`C.PlaneWaveBoundAllPlaces`); (P7) for the given j_v (`C.LemmaE`). Fixed.
11. L3(d) details (minor): lambda_i - lambda_{i+1} > ... (`StandingHypotheses`, ordered); range 1 <= l <= k-1; b'(rho) = -u_k(u_0,rho) (`S.bTop`); dim pi_x as a Vandermonde product over sf(k) (`Sz.SizeData.dimPi`, `Sz.Vand`). Fixed.
12. (P6) ledgered although routine (minor): replaced by one sentence with pointers to `corollary_T_of_sum_form`, `blockEstimateOfCosetSum`; removed from Ledger item (L7). Fixed.
13. (P5) top case (minor): description follows `off_diagonal_lift_bound_of_places` lines 451-548 (PROOF-READ): three-valued pi, product vectors, 2x2 positivity; the product inequality `third_polynomial_prime_combine` stays in Ledger (L7). Fixed.
14. L7 Step 3 (minor): Gamma_lev(0) bookkeeping reconstructed from `Dx1.d_lemmaEOfRR0` (PROOF-READ) and pointed to `lemma_E_of_residue`, `lemma_E_of_model`; `level_zero_holds`, `good_of_admissible` added to Ledger item (L6); Gamma_lev defined (`D.GamLev`, product of kappa*^{...}/delta_g). INFERRED mark removed. Fixed.
15. R^loc vocabulary (minor): R^loc is the local kernel; it equals the principal hermitian lattice form only at level 0 and empty points (`D.LevelZero`); Step 1 of L6 and Ledger (L1) now speak of the local kernels (`PBASM.core` hconv). Fixed.
16. deOf_eq clause (minor): the clause used is u_k(u,rho) = v_{k-1}(rho) - 1/2 at non-top places (`BridgeLemma.last_shifted_parameter_eq`), not the last clause. Fixed.
17. gapOK (minor): statement made precise: GapOK for gap 16(2r_S+k+1)^19 when 2r_S+k+1 >= 1801 (`WuDec.gapOK_of_big`), and h >= 16 C_l (2r_S+k+1)^19. Fixed.

Build after repair: `build_section.py ... --name P8_S4_f`: OK, 29 pages, 0 undefined control sequences, 42 undefined references (other chunks), 16 overfull boxes (max 60pt).


## CLOSURE

Closing edit, job P8_S4_f (2026-11-30). One Ledger remark (`rem:P8.S4.R07.ledger`) with ten items (L1)-(L10) on entry. No proof repair was flagged for P8.S4.R07 in `audit_P8_*.md`; the referee review left only part of finding 2 open (one-level stops in the statement); evidence "Notes for the editors" handled below.

### Per Ledger item

| item | kind | Lean declarations read | action |
|---|---|---|---|
| (L1) convergence of the truncated module forms | (5) still open | `P.limit_of_module_forms` PROOF-READ (top level), `KB.FormLimit` STATEMENT-READ, `P.PBE.belowTop` PROOF-READ (structure: `pd_cut_ccle`, `sliceQ`, `formLev_limit`), `P.PBE.formLimit_top` STATEMENT-READ | kept; the Ledger item now names the three intermediate statements of the argument below the top and the top-level statement, with sizes |
| (L2) local wave and lift bounds | (5) still open | `KB.WaveLoc`, `KB.LiftLoc`, `KB.mix`, `KB.LocProb` STATEMENT-READ | the statements themselves are now printed as (LW), (LL) before L9; their proofs (cones about 10,000-11,000) stay in the Ledger |
| (L3) local top statements | (5) still open | none beyond the earlier reading | kept, sizes added |
| (L4) germs, positivity, integral forms, uniform decay, thresholds | (5) still open, except positivity of the thresholds: (3) routine | `KB.GermLoc`, `KB.hatB`, `KB.gN`, `KB.dlB`, `KB.psiL`, `KB.IntAll` STATEMENT-READ; `P.germ_rate_bound` (structure), `P.germ_parts_compact_support` STATEMENT-READ; `P.PBASM.thrPos`, `PBASM.thrS_pos`, `PBASM.supA_pos` PROOF-READ | germ statement printed as (LG), integral forms as (LI); thresholds positivity: one sentence + pointer in Step 2 of L6; the rest kept in the Ledger |
| (L5) the block sum form (Poisson summation) | (4) real argument written, residue (5) | `P.sum_form_of_local_statements`, `P.PBC.sumFormOfLoc`, `P.PBC.sumFormConcrete_of`, `P.PBC.germ_step`, `P.PBC.herglotz_germ`, `P.PBC.gsup_all`, `P.PBC.gsup_one`, `P.PBC.germ_global`, `P.PBC.locSup_all`, `P.PBC.fourier_Nz`, `P.latticeHerglotzBound_statement`, `P.herglotz_lower_semicontinuous`, `P.BoxAverageLimits.meanExists` (top level), `P.PBC.pbc_blockLatV` PROOF-READ; `P.PBC.GermData`, `P.PBC.A0`, `P.PBC.Hh`, `P.PBC.phi`, `P.PBC.phiR`, `P.PBC.Fz`, `P.PBC.Nz`, `P.PBC.GSup`, `P.PBC.LocSup`, `P.PBC.SumBound`, `P.PBC.Lstd`, `P.PBC.LstdSum`, `P.PBC.SizesSup`, `P.PBC.latV`, `P.PBC.embV`, `P.PBC.thr`, `crystallineComparison.{V,mfac,mL,pat,psi,dualSet,fourier,PDOn,IsMean,IsMeanInf,MeanExists,MeanSplit,LatticeHerglotzBound}`, `P.PBC.mean_split`, `P.PBC.limit_average_positive_definite`, `P.PBC.gsup_succ`, `P.PBC.locSup_step`, `P.HLsc.pk`, `P.HLsc.upper_pk`, `P.HLsc.lower_pk`, `KB.WaveV`, `KB.LiftV` STATEMENT-READ | written as L12 (lattice bound of Herglotz type, full proof following the Lean), L13 (means at infinity and the germ correction), L14 (diagonal blocks and coset sums; structured proof, Steps 0-5); Step 3 of the proof of L6 now derives (e) from L14(b). Residue kept as new Ledger (L5): the lattice sum bound for the period lattices (`pbc_blockLatV` via `GlobalTheory.sum_le`, `box_sum_lattice`, `Formalism.SA.P.smoothedSumBound`; cone about 300; the last is also item (13) of the Ledger of P8.S3.R05) |
| (L6) analytic inputs at a real place | (5) still open, except the position statement: (3) routine | `P.theorem_P_module_compact_support` PROOF-READ (top level), `JC.ThmPModuleOfActualCpt`, `D.ThmPModule`, `D.SliceInClass`, `D.TopPSD`, `D.LevelZero`, `D.GoodOfAdm` STATEMENT-READ, `P.Dx1.d_goodOfAdm` PROOF-READ, `P.jct_parts_loc_cpt` PROOF-READ | position statement: one sentence + pointer in Step 3 of L7; the Ledger item now says which hypotheses of the new L10 it supplies, with sizes |
| (L7) place-wise transfers | (4) real argument written | `P.third_polynomial_prime_combine`, `P.SecondPolynomialClauses.third_polynomial_prime_combination`, `PairingProductCorollary.{LeadingBlockSeveralPlacesBound,PairingGramInequality,minFac,oAbs}`, `P.off_diagonal_lift_bound_of_places` lines 500-549, `P.positivity_of_module`, `P.Dx1.d_thmPPosOfModule`, `D.formLev`, `D.RRplace`, `D.componentFamilySetting_ofSetting`, `D.IsBuilt`, `P.gram_at_built_place`, `JC.GramPlaceBuilt`, `JC.GramPlace`, `JC.vecPlace`, `D.vecV`, `D.cutF`, `D.orbJ`, `D.orbIntegrand`, `B.hsInner`, `P.JCx1.needs.vecV_cutF_eventually`, `P.JCx1.needs.orbJ_cutF`, `D.PtGSpec`, `P.Dx1.ptGSpec`, `C6.IsCut0` PROOF-READ; `P.JCx1.needs.gf_sgs`, `JC.OrbJCutScalar` STATEMENT-READ | written as L9 (product inequality), L10 (positivity of the local kernels of a built setting), L11 (top Gram identity at a built place); (P1), (P5), (P8) of the proof of L5 now cite them; the structure of the local kernel R^loc and the notion "built" are printed in the paragraph on built place data |
| (L8) existence of top lifts | (5) still open | sizes only | kept |
| (L9) carrier construction | (5) still open (the Bessel-map uniqueness inside it is P6.S6.R43d, already cited: (1)) | names resolved (`CarrierT.isBuiltPlace_carrierInT`, `CoefCCT.coefCC_carrierInTc`, `Carrier.CarPinVt.rZero_carrierInT`) | kept, full names and sizes |
| (L10) energy identity | (5) still open | `EnergyPf.IntNX`, `LocVol.locOf`, `RealObj.intCe` STATEMENT-READ | kept, sizes; remark `rem:P8.S4.R07.L3.energy` now identifies j_n(u,u') with the entry I_N of the mass datum table of P8.S5.R06.L3 |

Lift and top local-to-global transfers in Step 3 of the proof of L6 (formerly sent to Ledger (L7) in the text): `P.PBA.liftOfLoc_statement` (lines 24-83) and `P.PBA.top_of_local` (lines 12-99, method: domination of positive kernels preserved under products, `Jx7.psd_prod_dom`) PROOF-READ; replaced by one sentence each with pointers.

Ledger remark after the edit: one remark, items (L1)-(L6), (L8)-(L10) (identifiers kept so that the statements of L5, L7, L8, which refer to items (L6) and (L8), are unchanged).

### Statements changed or added

Added: `res:P8.S4.R07.L9`, `res:P8.S4.R07.L10`, `res:P8.S4.R07.L11`, `res:P8.S4.R07.L12`, `res:P8.S4.R07.L13`, `res:P8.S4.R07.L14`. No existing numbered statement was changed. Notes for the auditor:
- L10 and L11: the Lean statements (`D.ThmPPosOfModule`, `JC.GramPlaceBuilt`) assume `D.IsBuilt`, printed now as "built" in the paragraph on built place data; L11 is stated without the five auxiliary hypotheses of `JC.GramPlaceBuilt` (`PtPermSpec`, `PtGSpec`, `PtRelevant`, `MuRHaar`, `OrbJCutScalar`), which the proof `gram_at_built_place` does not use (it introduces them as `_` except `PtGSpec`, which is proved by `Dx1.ptGSpec`); so the printed statement is the unconditional form, proved.
- L12: `crystallineComparison.LatticeHerglotzBound` (dual set via `psi(σ*z)=exp(2πi Σ(z_v+conj z_v))`, Fourier transform `fourier`, positive definiteness `PDOn`); printed with Lebesgue measure on V_∞ = C^f.
- L13(a): `MeanExists` / `IsMeanInf` (atInfAll = all coordinates tend to infinity); (b): `GermData`, `mean_split`, `limit_average_positive_definite`; φ_K = `phiG` (0 when a coordinate vanishes).
- L14: (a) is `gsup_all` (GSup with the bound B^{fn}∏vol), (b) is `sumFormConcrete_of` with C_4 = max(A,B) as in `sumFormOfLoc`; hypotheses as in `KB.SumFormOfLoc` (ThmPPos, IntAll, WaveLoc, LiftLoc with 0 ≤ Λ ≤ szL, HidaCurvatureBarriers 0 ≤ X ≤ thr(b,1), thresholds positive, GermLoc, g_1,g_2 > 0, Unram). `GridsOK` is a hypothesis of `SumFormOfLoc` not used by `sumFormConcrete_of`; it is omitted (stronger printed form). The constant A_lat is the one of `pbc_blockLatV` (Ledger (L5)).

### DELEGATED TO THE FORMALIZATION (new pointers of this closing edit)

| declaration | evidence | why routine / role |
|---|---|---|
| `Formalism.FourierDecayAlt.P.PBC.nst_eq_nstV` | STATEMENT-READ | unfolding: N^st equals the vector form at the embedded point |
| `Formalism.FourierDecayAlt.P.Dx1.d_thmPPosOfModule` | PROOF-READ | formalization of the Gram-matrix argument written in L10 |
| `Formalism.FourierDecayAlt.P.JCx1.needs.gf_sgs` | STATEMENT-READ | invariance of G under the stabiliser action: leading minors of the frame matrix, a direct computation |
| `Formalism.FourierDecayAlt.P.JCx1.needs.orbJ_cutF` | PROOF-READ | pulling a constant factor out of the orbital integral (argument in L11) |
| `Formalism.FourierDecayAlt.P.Dx1.ptGSpec` | PROOF-READ | unfolding: G of equal matrices |
| `Formalism.FourierDecayAlt.P.HLsc.upper_pk`, `...HLsc.lower_pk` | STATEMENT-READ | the two bounds whose computations are written in the proof of L12 |
| `Formalism.FourierDecayAlt.P.herglotz_lower_semicontinuous`, `...P.latticeHerglotzBound_statement` | PROOF-READ | formalization of L12 (argument on the page) |
| `Formalism.FourierDecayAlt.P.invariantMeanExists` | PROOF-READ (top level of `BoxAverageLimits.meanExists`) | existence of a translation-invariant mean vanishing at infinity: averages over far boxes, generalised limit (classical: amenability of Z^d) |
| `Formalism.FourierDecayAlt.P.mean_bound_estimate` | STATEMENT-READ | |LIM φ| ≤ sup|φ| from positivity and normalisation |
| `Formalism.FourierDecayAlt.P.PBC.GermData.phiG_bdd` | STATEMENT-READ | boundedness from the Cauchy-Schwarz inequality for positive kernels |
| `Formalism.FourierDecayAlt.P.PBC.mean_split`, `...PBC.limit_average_positive_definite` | STATEMENT-READ (first lines of `mean_split` read) | formalization of the argument written in L13(b) |
| `Formalism.FourierDecayAlt.P.PBC.pbc_lstdSum` | STATEMENT-READ | lattice sum of a product majorant over R(Z+iZ)^f, compared with an integral at each place (K = 5 > 2) |
| `Formalism.FourierDecayAlt.P.PBC.pbc_sizesSup` | STATEMENT-READ | choice of R of the size of g/λ_{b,n} in the formula for vol(b,n) |
| `Formalism.FourierDecayAlt.P.plane_wave_bound` | PROOF-READ (wrapper of `PBB.waveV_core`) | the block Schur argument written in Step 3 of the proof of L6 |
| `Formalism.FourierDecayAlt.P.lift_bound_below_top_all_places` | STATEMENT-READ (`KB.LiftV`) | the same block Schur argument for (LL) |
| `Formalism.FourierDecayAlt.P.PBC.locSup_all` | PROOF-READ (induction; `locSup_one`, `locSup_step` statements) | the one-place version of the induction of L14 |
| `Formalism.FourierDecayAlt.P.PBC.fourier_Nz` | PROOF-READ | Fubini for a product of one-variable functions |
| `Formalism.FourierDecayAlt.P.PBC.Nz_lsc` | STATEMENT-READ (name and use) | lower semicontinuity of a function continuous and non-negative on an open set, 0 elsewhere |
| `Formalism.FourierDecayAlt.P.PBC.tsum_mix` | STATEMENT-READ (use) | merging a summable family of probability vectors into one |
| `Formalism.FourierDecayAlt.P.PBC.gsup_one`, `...gsup_succ`, `...gsup_all`, `...germ_global`, `...germ_step`, `...herglotz_germ`, `...sumFormConcrete_of` | PROOF-READ (`gsup_succ` STATEMENT-READ) | formalization of Steps 2-5 of L14 (arguments on the page) |
| `Formalism.FourierDecayAlt.P.PBC.GlobalTheory.lat_facts` | STATEMENT-READ (use in `pbc_blockLatV`) | covolume of the image of a twisted lattice (E/E^+ unramified, g > 0) |
| `Formalism.FourierDecayAlt.P.PBASM.thrPos` | PROOF-READ (`thrS_pos`, `supA_pos`) | positivity of each factor of a threshold |
| `Formalism.FourierDecayAlt.P.PBA.liftOfLoc_statement` | PROOF-READ (lines 24-83) | same product argument as the plane-wave transfer |
| `Formalism.FourierDecayAlt.P.PBA.top_of_local` | PROOF-READ (lines 12-99) | domination of positive kernels preserved under entrywise products |
| `Formalism.FourierDecayAlt.P.jct_parts_loc_cpt` | PROOF-READ | assembly of (P1) from L10 and the inputs |
| `Formalism.FourierDecayAlt.P.good_of_admissible` | PROOF-READ (`Dx1.d_goodOfAdm`) | admitted lists are in good position: distinct real points, no two differing by 1, from the separation condition |

### Review residue (C) and editors' items (D)

- Referee finding 2 (partly unrepaired): the local volume factors and I_C entering j_n(u,u') are now identified, in remark `rem:P8.S4.R07.L3.energy`, with the entries of the mass datum of the pair (P8.S5.R06.L3, a later section, where they are described). The section property in (S5), the internal content of the measure and local compatibilities of the tie datum and of the local orbital operator remain named one-level stops; the statement audit (`audit_P8_e.md`) rated L1 and L3 EXACT. Not changed further.
- Editors' notes of section 7 and section 1 of this file: "number them and re-run the order check" - dismissed (labels fixed; the new lemmas L9-L14 precede their first use); "reconcile with the writer of P8.S4.R27" - forwarded as a request to P8_S4_d (duplicate proof of the built bounds); "decide where the shared inputs are proved" - blueprint-level, dismissed here, recorded in the last sentence of the Ledger remark; unused deps of section 3 - blueprint-only, dismissed.

Build after the closing edit: `build_section.py ... --name P8_S4_f_close`: OK, 40 pages, 0 undefined control sequences, 50 undefined references (all to labels of other files, all present in `label_index.tsv`), 28 overfull boxes > 10pt (max 71pt).


## CLOSURE (PASS 2)

Closing editor Pass 2, job `P8_S4_d+1` (2026-12-01). Ledger remarks before Pass 2: 1 (`rem:P8.S4.R07.ledger`, 9 items (L1)--(L6), (L8)--(L10)). Ledger remarks after Pass 2: 1 (same label, rewritten; item (L5) completely proved and removed; items (L3) and (L6) narrowed; (L1), (L8), (L10) decomposed into intermediate chains). Four new numbered lemmas added (`res:P8.S4.R07.L15`--`res:P8.S4.R07.L18`). Build `build_section.py ... --name P8_S4_f_close`: OK, 44 pages (was 40), 0 undefined control sequences, 0 multiply defined labels, 50 undefined references (all to labels of other sections), 34 overfull boxes > 10pt (max 77pt).

### Per item (Pass 2)

- (L5) Lattice sum bound for the period lattices (`P.PBC.pbc_blockLatV`, `P.PBC.GlobalTheory.sum_le`, `P.box_sum_lattice`, `Formalism.SA.P.smoothedSumBound`): RESOLVED (kind (4)). Written as `res:P8.S4.R07.L15` with full proof in 4 steps (PROOF-READ `Formalism.SA.P.sqrt_absNorm_le_prod`, `card_box_le`, `cube_sum_le`, `smoothedSumBound`, `P.Jx1.t_BoxSumLattice`, `P.PBC.GlobalTheory.lat_facts`, `P.PBC.GlobalTheory.sum_le`, `P.PBC.pbc_blockLatV`). Step 5 of `res:P8.S4.R07.L14` now cites `res:P8.S4.R07.L15`; item (L5) removed from `rem:P8.S4.R07.ledger`.
- (L6) part: `top_positive_semidefinite`, `theorem_P_module_compact_support`, `level_zero_holds`: RESOLVED (kind (4)), proved in `res:P8.S4.R07.L16` (PROOF-READ `P.top_positive_semidefinite`, `P.theorem_P_module_compact_support`, `P.Dx1.LZ.levelZero_of`, `P.Dx1.LZ.levelZero`; STATEMENT-READ `P.Dx1.SN.sliceAt_nil`). Updated `L5` (P1) and `L7` Steps 1 and 3 to cite `res:P8.S4.R07.L16`. Remaining 6 deeper real-place leaves kept in narrowed item (L6) of `rem:P8.S4.R07.ledger`.
- (L3) part: `top_local_built_places`, `VandermondePolynomialIntegral.pt_poly`, `vector_valued_types`: RESOLVED (kind (4)), proved in `res:P8.S4.R07.L17` (PROOF-READ `P.PBL.topLocB`, `P.PBL.top_kernel`, `P.VandermondePolynomialIntegral.pt_poly`, `P.Topx1.vecw_main`, `P.Topx1.vecw_good_of_eig`, `P.PBL.topRatio`; STATEMENT-READ `P.PBL.TopLocB`, `P.PBD.NewLetters`, `P.branching_proof`, `P.Topx1.vecw_capRep_intertwine`, `P.KB.DegTop`). Step 2 of `res:P8.S4.R07.L6` now cites `res:P8.S4.R07.L17`(iii). Remaining leaves `degree_top` (`polynomial_top`, `radial_raising_top`) and `top_ratio` kept in narrowed item (L3).
- (L1), (L8), (L10): top-level intermediate decompositions written as `res:P8.S4.R07.L18` (PROOF-READ `P.limit_of_module_forms`, `P.PBE.belowTop`, `P.PBE.formLimit_top`, `P.top_lift_exists`, `CarrierXAll.energy_compact_test_bound`); Step 1 of `res:P8.S4.R07.L6` updated to cite `L18`(i); deep cones remain in `rem:P8.S4.R07.ledger`.

### DELEGATED TO THE FORMALIZATION (Pass 2 additions)

| declaration | evidence | why routine |
|---|---|---|
| `Formalism.SA.P.sqrt_absNorm_le_prod`, `...card_box_le`, `...cube_sum_le`, `...smoothedSumBound` | PROOF-READ | ideal norm inequality, pigeonhole box count, dyadic cube decomposition |
| `Formalism.FourierDecayAlt.P.Jx1.t_BoxSumLattice` | PROOF-READ | padding zero coordinates by $\varepsilon>0$ and rescaling $\Theta$ |
| `Formalism.FourierDecayAlt.P.PBC.GlobalTheory.lat_facts`, `...sum_le`, `...pbc_blockLatV` | PROOF-READ | covolume of twisted lattice and splitting $\xi=0$ vs $\xi\ne0$ |
| `Formalism.FourierDecayAlt.P.top_positive_semidefinite` | PROOF-READ | finite sum of Gram matrices |
| `Formalism.FourierDecayAlt.P.theorem_P_module_compact_support` | PROOF-READ | combining Theorem~P with radial module form, density, and sesquilinearity |
| `Formalism.FourierDecayAlt.P.Dx1.SN.sliceAt_nil`, `...Dx1.LZ.levelZero`, `...levelZero_of` | STATEMENT-READ (`sliceAt_nil`), PROOF-READ (`levelZero`) | empty slice equals evaluation and $v^{\rm let}_0(\ell,1)=0$ |
| `Formalism.FourierDecayAlt.P.branching_proof`, `...Topx1.vecw_capRep_intertwine`, `...Topx1.vecw_good_of_eig`, `...Topx1.vecw_main` | STATEMENT-READ (`branching_proof`, `vecw_capRep_intertwine`), PROOF-READ (`vecw_good_of_eig`, `vecw_main`) | $\U(k)$ branching decomposition and linear independence of distinct Capelli eigenspaces |
| `Formalism.FourierDecayAlt.P.new_letters_admissible`, `...VandermondePolynomialIntegral.pt_poly`, `...PBL.top_kernel`, `...PBL.topLocB` | STATEMENT-READ (`NewLetters`), PROOF-READ (`pt_poly`, `top_kernel`, `topLocB`) | grid selection, bordered normal form, and Loewner-order Gram matrix domination |
| `Formalism.FourierDecayAlt.P.limit_of_module_forms` | PROOF-READ | splitting $i\le r$, $i=r+1$, and $i>r+1$ |


## PASS 2 REFEREE

Pass 2 referee audit (2026-12-01) checked all 9 Pass 2 changed/added items in `P8_S4_f.tex` against Lean `sig`/`src`:
- Verified `res:P8.S4.R07.L15` and `L14` Step 5 against `PBCBlk.lean` and `SqrtAbsNormLeProd.lean`: EXACT.
- Repaired `res:P8.S4.R07.L16`: added missing `LevelsActual` hypothesis and corrected `JC.CCCoefM` description in (ii) (removing erroneous compact-support restriction so `L5`(P1) applies validly), and added `Wd.Good` ("in good position") hypothesis in (iii) (`D.LevelZero`).
- Repaired `res:P8.S4.R07.L17`: relaxed "leading-form place" and compactly supported $f_v$ to "leading-form setting ($C_c\ge28e$)" and arbitrary compactly supported test functions $F_v(\vartheta,\cdot)$ in (iii) so `L6` Step 2 validly applies `L17`(iii) to $S^{(n)}$; renamed test function $G\to H$ in (ii) to avoid clashing with $G(\gamma)>0$; replaced "leading coefficient" with "coefficient of $y^{\mathrm{size}(h)}$"; replaced Lean identifiers in proof with mathematical notation.
- Repaired `res:P8.S4.R07.L18`: added missing hypotheses of `KB.FormLimit` in (i) ($\chi$ cut-off of type 0, $\vartheta>0$, $f$ smooth and in $C^A_m$ for all $m$, $\mathbf a$ cut word at level $l_0$) and defined $\eta_n$; added $1\le l_0\le k$ in (ii); stated (iii) conditionally under Step 4 of `L8`.
- Verified `L6`, `L5`, `L7` proof updates and `rem:P8.S4.R07.ledger`.
- Report written to `paper/tex/reviews/closure/P8_S4_f.referee2.md`.

## AUDIT REPAIR (statement audit C2P8, file tex/reviews/audit_C2P8_a.md; job R1_P8_S4_f+1, 2026-12-02)

### res:P8.S4.R07.L18 (Intermediate chains for truncations, top lifts and the energy identity), part (i), first clause

Audit finding: DEVIATION. The auditor added to (i) the clause that each truncation eta_n F_{v,theta} is smooth on G_{k,r}, has bounded support there and vanishes where G < eps_n for some eps_n > 0 (the first conjunct `∀ n, CptCoef p.T.base (cut n • cutF ...)` of `KB.FormLimit`), and the Ledger `rem:P8.S4.R07.L18.ledger`. The auditor is right: the conjunct is in the statement of `KB.FormLimit` and is discharged in `limit_of_module_forms` by `PBE.cutCpt`.

Lean declarations read:
- `Formalism.FourierDecayAlt.KB.FormLimit` (RealInputsClosedAdmissibleSettings.lean:290-302): STATEMENT-READ (def).
- `Formalism.FourierDecayAlt.KB.CptCoef` (same file, 56-59): STATEMENT-READ (def): `CkOn ⊤ GV F`, `∃ R, ∀ g ∈ GV, F g ≠ 0 → gN g ≤ R`, `∃ ε > 0, ∀ g ∈ GV, F g ≠ 0 → ε ≤ Gf g`.
- `Formalism.FourierDecayAlt.P.limit_of_module_forms` (LimitOfModuleForms.lean:10-33): PROOF-READ; the first conjunct is `fun n => PBE.cutCpt ...`.
- `Formalism.FourierDecayAlt.P.PBE.cutCpt` (CccoefMono.lean:185-236): PROOF-READ, line by line: smoothness of `cut n` via `cut_eq` and `pd_psi_cd`; `pd_smooth_smul` applied to `ckOn_cutF`; bound R = 2(n+1) from `smoothTransition.zero_of_nonpos` and the scaling of the Frobenius sum; ε = δ·ε (δ from `IsCut0`, ε the cut parameter, i.e. theta).
- `Formalism.FourierDecayAlt.P.PBE.cut_eq`: PROOF-READ. `Formalism.FourierDecayAlt.P.JCx2.pdPsi`, `pd_psi_cd`, `pd_phi_cd`: PROOF-READ (smoothness of the cut-off).
- `Formalism.FourierDecayAlt.P.JCx2.pd_smooth_smul` (LevelFormSesquilinearFiniteClass.lean:3122-3129): PROOF-READ (smooth scalar times CkOn is CkOn).
- `Formalism.FourierDecayAlt.P.JCTx6.Link2.ckOn_cutF` (SlicesFiniteRegularityBuilt.lean:426-435): PROOF-READ (via `contDiff_Gf` and `MinorPolynomials.ckOn_rsmul`).
- `Formalism.FourierDecayAlt.P.MinorPolynomials.ckOn_rsmul`: PROOF-READ. `Formalism.FourierDecayAlt.P.JCx1.contDiff_Gf`, `contDiff_Dmin`: PROOF-READ. `Formalism.QuantumDeterminants.Gf`, `Dmin`, `Zhat`: STATEMENT-READ (defs; Zhat entries are `herm Hpk (g *ᵥ fvec z' b) (fvec z a)`, real-linear in g).
- `Formalism.FourierDecayAlt.C6.IsCut0`, `D.cutF`, `B.CkOn`, `B.gN`, `B.GV`: STATEMENT-READ (defs).

What was added: a paragraph "The truncations in (i)" at the end of the proof of L18: eta_n smooth on matrices (phi composed with a real polynomial); G smooth (real polynomial, pointer `contDiff_Gf`); product with a function smooth on G_{k,r} is smooth on G_{k,r} (local extension times smooth factors; pointers `ckOn_cutF`, `pd_smooth_smul`); eta_n(g) ≠ 0 forces ||g||_2 < 2(n+1) (phi = 0 on (-∞,0]); F_{v,theta}(g) ≠ 0 forces G(g) ≥ δ·theta, so eps_n = δ·theta (pointer `cutCpt`). The Ledger `rem:P8.S4.R07.L18.ledger` is deleted (its label was referenced nowhere in tex/sections).

What remains for L18: nothing from this audit item. The rest of the proof of L18 is unchanged (its deep leaves stay in `rem:P8.S4.R07.ledger`). Part (ii)'s audit change (IsTopLift2 tying Θ to L, st) was a statement change only and needed no proof change: the proof cites `top_lift_exists`, whose statement includes it.

Build after repair (`build_section.py ... --name P8_S4_f_rep`): OK, 45 pages, 0 undefined control sequences, 0 multiply defined labels, 51 undefined references (all to other sections).


## CLOSURE (PASS 3, 2026-12-05)

Pass 3 processed the sole remaining open Ledger remark `rem:P8.S4.R07.ledger` (8 sub-items: (L1), (L2), (L3), (L4), (L6), (L8), (L9), (L10)). Two items ((L8) and (L10)) are completely closed, four items ((L1), (L3), (L4), (L6)) are substantially narrowed via real arguments written out in seven new numbered lemmas `res:P8.S4.R07.L19`--`res:P8.S4.R07.L25`, and two deep global/local items ((L2) and (L9)) remain honestly in `rem:P8.S4.R07.ledger`.

### Per-item audit and actions

1. **Item (L8) — Existence of top lifts with $C_b=11$**: **Kind (4) REAL ARGUMENT — COMPLETELY CLOSED (removed from `rem:P8.S4.R07.ledger`).**
   - Lean declarations read:
     - `Formalism.FourierDecayAlt.P.word_recursion`, `...TL.WordStep` (PROOF-READ)
     - `Formalism.FourierDecayAlt.P.l_shape`, `...TLA.L1.main`, `...m_shape_of_l_shape`, `...TLA.M2.mShape_of` (PROOF-READ)
     - `Formalism.FourierDecayAlt.TL.LiftSys`, `...TL.basicLift`, `...TL.bFromCap`, `...TL.aFromB`, `...P.letter_lift_of_parts`, `...TLA.ColumnLift.letter`, `...TL.wordLiftOfParts` (PROOF-READ)
     - `Formalism.FourierDecayAlt.P.top_lift_exists`, `...TL.TopLiftExists3`, `...P.lift_closed_under_operations`, `...P.compose_differential_operators`, `...P.lift_of_functions`, `...P.lift_of_x`, `...P.lift_capelli_operators`, `...P.actual_algebra_facts`, `...P.level_coordinates_commute`, `...P.cut_admissible`, `...P.identity_operator` (PROOF-READ)
     - `Formalism.L2.SG.Pf.CarrierXAll.liftAt3_exists` (STATEMENT-READ / PROOF-READ)
   - Action taken: Wrote `res:P8.S4.R07.L20` (word recursion, $L$/$M$-shapes, basic/letter/word lift recursion giving $9(r+1)n+2(r+1)n=11(r+1)n$) and `res:P8.S4.R07.L21` ($\mathcal D^+$ algebra closure, generator lifts, admissibility, and `top_lift_exists` with $C_b=11$). Updated `res:P8.S4.R07.L18`(ii), `res:P8.S4.R07.L8`, and `Proof of res:P8.S4.R07` to cite `L21`(iii); removed (L8) from `rem:P8.S4.R07.ledger`.

2. **Item (L10) — Archimedean energy identity $\prod_v(\norm{J_{f_j}}^2/\Gamma_{\rm lev}(0))=j_n(u,u')$**: **Kind (4) REAL ARGUMENT — COMPLETELY CLOSED (removed from `rem:P8.S4.R07.ledger`).**
   - Lean declarations read:
     - `Formalism.L2.SG.Pf.CarrierXAll.energy_compact_test_bound` (PROOF-READ; caught exact formula `∏ v, (normSq ...).toReal / Gam0 = IntN`, i.e., $\prod_v(\norm{J_{f_j}}^2/\Gamma_{\rm lev}(0))=j_n(u,u')$ with $\Gamma_{\rm lev}(0)^f$ in denominator)
     - `Formalism.L2.SG.Pf.Carrier.JointPinNormSt.st_one_lin`, `...stOne_holds`, `...normBridge_of_zhat`, `...JointPin.PinCov`, `...JointPin.placeNormG_of_pin` (PROOF-READ)
     - `Formalism.L2.SG.Pf.conductor_inverse_different`, `...NcVal.VolOrdV`, `...NcVal.VolTypV`, `...NcVal.CondAll`, `...NcVal.DiffProd`, `...NcVal.sdNormDV_of`, `...NcVal.VolOrdW.sumZ`, `...NcVal.VolOrdW.sumU`, `...NcVal.volOrd_body`, `...NcVal.volOrdV_of`, `...NcVal.volOrdV_holds` (PROOF-READ; verified $\mathfrak d_{E^+/\Q}$ is the absolute different of $E^+/\Q$)
     - `Formalism.L2.SG.Pf.NcVal.VolV.theta_exists`, `...volUHermBox_holds`, `...volTTFCong_of`, `...volU_steps_of`, `...volTypV_of_cnt`, `...volTypV_holds` (PROOF-READ; verified congruence hypothesis $T_u\equiv T_{u'}\pmod{g^2}$)
     - `Formalism.L2.SG.Pf.ProdConvCut2.VolOneAEC_holds`, `...alX_bounds`, `...AlConvC_holds`, `...prodConv_holds`, `...prodConv_holds_gen` (PROOF-READ)
     - `Formalism.L2.S.Pv.MSTypP.discEF_holds`, `...lemmaMSStd_holds`, `Formalism.L2.SG.Pf.Carrier.EnergyConst2.LemmaMSStd` (PROOF-READ)
     - `Formalism.L2.SG.Pf.Carrier.EnergyCV.cv_core`, `...changeVar_of_pos` (PROOF-READ)
     - `Formalism.L2.SG.Pf.Carrier.EnergyKM.gam_eq`, `...level_constant_mul_gamma`, `...three_dvd`, `...sum_closed`, `...exp_eq`, `...kMatch_holds` (PROOF-READ)
     - `Formalism.L2.SG.Pf.Carrier.EnergyConst.anum_pow`, `...constPin_of`, `...EnergyPf.ConstPin`, `...EnergyNF.PlaceEnergyE`, `...placeEnergyE_of_steps`, `...energyNorm_of_stepsE`, `...energyNorm_bookY_of_placeNormG_of_changeVar`, `...energy_norm_bound_second_form`, `...energy_norm_bound_third_form` (PROOF-READ)
   - Action taken: Wrote `res:P8.S4.R07.L25` proving all three stages unconditionally. Clarified explicit parentheses $\prod_v(\norm{J_{f_j}}^2/\Gamma_{\rm lev}(0))=j_n(u,u')$ in `L18`(iii) and `L8` Step~4, updated `L3`(a), `L18`(iii), `L8` Step~4 to cite `L25`; removed (L10) from `rem:P8.S4.R07.ledger`.

3. **Item (L6) — Analytic inputs at a real place**: **Kind (4) REAL ARGUMENT + Kind (5) STILL OPEN (4 of 6 leaves closed; 2 remain).**
   - Lean declarations read:
     - `Formalism.FourierDecayAlt.P.radial_measure_is_haar`, `...D.MuRHaar`, `...Dx2.Rad.muRHaar`, `...haar_good`, `...pos_of_w`, `...exists_rho`, `...u_inj`, `...u_lstg`, `...ex_degen`, `...inj_degen`, `...lst_gen`, `...Tl_mp`, `...Tr_mp` (PROOF-READ)
     - `Formalism.FourierDecayAlt.P.level_form_sesquilinear_moderate`, `...JC.FormLevSesqMM`, `...JCx4.formLev_sesq_core`, `...JCx4.formLev_bound_mm`, `...JCx4.ma_S_tL`, `...JCx4.ma_hS`, `...JCx2.sq_rrop`, `...JCx2.sq_beta_sesq`, `...JCx2.pd_thr_AB`, `...JCx2.pd_thr_mm` (PROOF-READ)
     - `Formalism.FourierDecayAlt.P.positive_density_compact_support`, `...JC.PosDensityCpt`, `...JCx2.pd_cut_ccle`, `...JCx4.extend`, `...JCx4.mollify`, `...dlr_bound`, `...compact_support_finite_class`, `...JCx5.me_approx_one_cpt` (PROOF-READ)
     - `Formalism.FourierDecayAlt.P.radial_module_form`, `...JC.RadialModuleForm`, `...radial_module_form_of_parts`, `...JCx2.rb_pairAt`, `...rb_main`, `...radial_beta_pos`, `...bessel_function_finite_class`, `...JCx2.mn_tL_nice`, `...module_regularity`, `...JCx2.bcGood_tL`, `...bc_core`, `...bessel_module`, `...JCx2.rma_main`, `...radial_module_action` (PROOF-READ)
     - `Formalism.FourierDecayAlt.P.jct_parts_loc_cpt` (PROOF-READ; verified all 5 auxiliary hypotheses discharged by `L19` and `L16`(ii))
     - `Formalism.FourierDecayAlt.P.levels_of_built_setting`, `...slices_finite_regularity_built` (STATEMENT-READ / dependency structure mapped)
   - Action taken: Wrote `res:P8.S4.R07.L19` closing 4 of 6 leaves of (L6). Updated `res:P8.S4.R07.L16`(ii) and `res:P8.S4.R07.L5` to remove all dependence on Ledger (L6) (both now assume only Theorem~P `res:P8.S4.R21`). Narrowed `res:P8.S4.R07.L7` and Ledger item (L6) to the 2 remaining leaves (`levels_of_built_setting` and `slices_finite_regularity_built`).

4. **Item (L3) — Local top inputs**: **Kind (4) REAL ARGUMENT + Kind (5) STILL OPEN (narrowed to 1 single leaf).**
   - Lean declarations read:
     - `Formalism.FourierDecayAlt.P.top_ratio`, `...PBL.TopRatio`, `...PBL.topRatio`, `...PBL.q_pos_cut`, `...lemma_Q_estimate`, `...interlacing_sign`, `...interlacing_ratio` (PROOF-READ)
     - `Formalism.FourierDecayAlt.P.radial_raising_top`, `...radial_raising_top_of_parts`, `...raising_compact_support`, `...jacquet_raising_operator`, `...raising_cell`, `...minor_cell`, `...radial_side_raising` (PROOF-READ)
     - `Formalism.FourierDecayAlt.P.polynomial_top`, `...VandermondePolynomialIntegral.polyTop_of`, `...vecV_split`, `...raising_lowering_relations`, `...PBG.kr_AA_cpt`, `...poly_integral` (PROOF-READ)
     - `Formalism.FourierDecayAlt.P.density_constant`, `...pb_densC_of`, `...PBJ.density_constant_of_parts`, `...vector_vanishes_big_cell`, `...kloosterman_density` (PROOF-READ)
     - `Formalism.FourierDecayAlt.P.degree_top`, `...KB.DegTop`, `...pb_degTop_of_polyTop`, `...pb_degTop_of`, `...degree_top_of_parts`, `...theta_compact_support`, `...PBN.rad_plusW`, `...PBN.vecV_eq_of_rad`, `...extract_K_bound` (PROOF-READ)
     - `Formalism.FourierDecayAlt.P.phi_zero_hermitian_curvature`, `...KB.PhiZero` (STATEMENT-READ; 482 dom)
   - Action taken: Wrote `res:P8.S4.R07.L22` closing all five components and narrowing (L3) to the sole remaining leaf `phi_zero_hermitian_curvature`.

5. **Item (L1) — Convergence of truncated module forms**: **Kind (4) REAL ARGUMENT + Kind (5) STILL OPEN (top level closed; below-top narrowed to 1 single leaf).**
   - Lean declarations read:
     - `Formalism.FourierDecayAlt.P.limit_of_module_forms`, `...PBE.formLimit_top`, `...PBE.vecV_cut_empty`, `...PBE.vecV_cut_op`, `...PBE.vecV_tendsto`, `...PBE.orbJ_tendsto`, `...PBE.orbJ_dom`, `...PBE.cutF_inCC`, `...polynomial_map_proper`, `PI.PolynomialProperness.mxFacts`, `...polyProper_of_mx`, `...Dx3.intR`, `...orbital_integral_indep_choice` (PROOF-READ)
     - `Formalism.FourierDecayAlt.P.PBE.formLev_limit`, `...PBE.belowTop` (PROOF-READ)
     - `Formalism.FourierDecayAlt.P.PBE.sliceQ` (STATEMENT-READ; shared with `PosCoreQ` in narrowed (L6))
   - Action taken: Wrote `res:P8.S4.R07.L23` proving `formLimit_top` unconditionally, `formLev_limit` unconditionally, and `belowTop`/`limit_of_module_forms` modulo only `PBE.sliceQ`. Narrowed (L1) to `PBE.sliceQ` alone.

6. **Item (L4) — Positivity, integral forms, uniform decay, and germs for truncations**: **Kind (4) REAL ARGUMENT + Kind (5) STILL OPEN (positivity closed unconditionally; integral forms, third-difference uniform decay, Kolmogorov germ fibres, and germ rate split proved; narrowed to 3 analytic leaves).**
   - Lean declarations read:
     - `Formalism.FourierDecayAlt.P.positivity_bound`, `...PBASM.PosB`, `...PBASM.posB_of`, `...module_form_pos_compact_support` (PROOF-READ)
     - `Formalism.FourierDecayAlt.P.integral_bound_of_parts`, `...PBASM.IntB`, `...PBASM.IntBOfParts`, `...PBASM.intB_of` (PROOF-READ)
     - `Formalism.FourierDecayAlt.P.wave_difference_form`, `...PBO.WaveDiffForm`, `...PBO.mDiff`, `...StandardPairingDecay.mDiff_ccle`, `...bound_on_earlier_region`, `...waveDiffForm_of` (PROOF-READ)
     - `Formalism.FourierDecayAlt.P.uniform_decay_of_heads`, `...PBO.DecayUnif`, `...PBO.decayUnif_of`, `...PBO.grid_exists`, `...PBO.pStdCpt_of_heads`, `...PBO.xi_bound`, `...PBO.norm_le_integral_fsv`, `...PBO.fsv_sigma`, `...uniform_decay_of_place`, `...StandardPairingDecay.DecayUnifOfPlace`, `...decayUnif_of_place`, `...PBASM.DecayUnif` (PROOF-READ)
     - `Formalism.FourierDecayAlt.P.germ_parts_compact_support`, `...PBASM.GermPartsC`, `...GermFibreKernels.KerCont`, `...KerContB`, `...GermRate`, `...GermRateB`, `...kolmogorov`, `...fibres_of`, `...germPartsC_of`, `...GermRealisation.GermFibres`, `...GermCont`, `...FibreGerm.toGermReal`, `...germ_local_of_realised`, `...PBASM.GermLocB`, `...PBASM.germLocB_of` (PROOF-READ)
     - `Formalism.FourierDecayAlt.P.germ_rate_bound`, `...germ_rate_lower_bound`, `...germ_rate_top_bound`, `...GermRateSplit.GermRateLow`, `...GermRateLowB`, `...GermRateTop`, `...GermRateTopB`, `...gN_top_gram`, `...norm_sum_le_of_gram`, `...FormNormSumIdentities.germRateLowB_of` (PROOF-READ)
     - `Formalism.FourierDecayAlt.P.kernel_continuity_built`, `...germ_at_place`, `...GermRateSplit.top_core` (STATEMENT-READ)
   - Action taken: Wrote `res:P8.S4.R07.L24`; updated `res:P8.S4.R07.L6` proof Step~2; narrowed (L4) to `kernel_continuity_built`, `germ_at_place`, and `GermRateSplit.top_core`.

7. **Items (L2) and (L9)**: **Kind (5) STILL OPEN.** Both remain honestly in `rem:P8.S4.R07.ledger` with exact Lean entry points and sizes.

### Statement-fidelity verification (Pass 3)
- Automated check verified all 26 first `\Lean{...}` roots, all 414 unique full Lean names, and all 44 unique `...suffix` Lean names exist in `analysis/index/decls.sqlite`.
- Every printed statement of `L19`--`L25`, `L3`, `L5`, `L7`, `L8`, `L16`, `L18` contains zero `\texttt` / Lean identifiers, matches Lean totality conventions explicitly (`ENNReal.toReal` noted in `L25`(iii), congruence $T_u\equiv T_{u'}\pmod{g^2}$ in `L25`(ii)(b), absolute different $\mathfrak d_{E^+/\Q}$ in `L25`(ii)(a)), and keeps exact quantifier order.
- Stronger statements explicitly justified: `res:P8.S4.R07.L5` discharges the 5 auxiliary real-place hypotheses of `jct_parts_loc_cpt` unconditionally via `L19` and `L16`(ii); `res:P8.S4.R07.L16`(ii) discharges the 3 radial-module hypotheses of `theorem_P_module_compact_support` unconditionally via `L19`(ii)--(iv).

### DELEGATED TO THE FORMALIZATION (Pass 3 additions, verified against `sig`/`src`)
- Radial Haar measure (`L19`(i)): `Formalism.FourierDecayAlt.P.Dx2.Rad.pos_of_w`, `exists_rho`, `u_inj`, `u_lstg`, `ex_degen`, `inj_degen`, `lst_gen`, `Tl_mp`, `Tr_mp`, `haar_good`, `muRHaar`.
- Level-form sesquilinearity, moderate growth, positive density, radial module form (`L19`(ii)--(iv)): `Formalism.FourierDecayAlt.P.JCx4.ma_S_tL`, `ma_hS`, `formLev_sesq_core`, `formLev_bound_mm`, `extend`, `mollify`; `Formalism.FourierDecayAlt.P.JCx2.sq_rrop`, `sq_beta_sesq`, `pd_thr_AB`, `pd_thr_mm`, `pd_cut_ccle`, `rb_pairAt`, `rb_main`, `mn_tL_nice`, `bcGood_tL`, `bc_core`, `rma_main`; `Formalism.FourierDecayAlt.P.JCx5.me_approx_one_cpt`; `Formalism.FourierDecayAlt.P.dlr_bound`, `compact_support_finite_class`, `positive_density_compact_support`, `radial_beta_pos`, `bessel_function_finite_class`, `module_regularity`, `bessel_module`, `radial_module_action`, `radial_module_form_of_parts`, `radial_module_form`.
- Word recursion, shapes, and top lifts (`L20`, `L21`): `Formalism.FourierDecayAlt.P.word_recursion`, `TLA.L1.main`, `l_shape`, `TLA.M2.mShape_of`, `m_shape_of_l_shape`, `TL.bFromCap`, `TL.aFromB`, `TL.basicLift`, `TLA.ColumnLift.letter`, `letter_lift_of_parts`, `TL.wordLiftOfParts`, `compose_differential_operators`, `lift_closed_under_operations`, `level_coordinates_commute`, `actual_algebra_facts`, `lift_of_functions`, `lift_of_x`, `lift_capelli_operators`, `cut_admissible`, `identity_operator`, `top_lift_exists`; `Formalism.L2.SG.Pf.CarrierXAll.liftAt3_exists`.
- Top ratio, raising, polynomiality, density, and degree (`L22`): `Formalism.FourierDecayAlt.P.PBL.q_pos_cut`, `lemma_Q_estimate`, `interlacing_sign`, `interlacing_ratio`, `PBL.topRatio`, `top_ratio`, `raising_compact_support`, `jacquet_raising_operator`, `raising_cell`, `minor_cell`, `radial_side_raising`, `radial_raising_top_of_parts`, `radial_raising_top`, `VandermondePolynomialIntegral.vecV_split`, `PBG.kr_AA_cpt`, `VandermondePolynomialIntegral.raising_lowering_relations`, `poly_integral`, `polyTop_of`, `polynomial_top`, `vector_vanishes_big_cell`, `kloosterman_density`, `PBJ.density_constant_of_parts`, `pb_densC_of`, `theta_compact_support`, `PBN.rad_plusW`, `PBN.vecV_eq_of_rad`, `extract_K_bound`, `degree_top_of_parts`, `pb_degTop_of`, `degree_top`.
- Truncated module forms (`L23`): `PI.PolynomialProperness.mxFacts`, `polyProper_of_mx`; `Formalism.FourierDecayAlt.P.polynomial_map_proper`, `Dx3.intR`, `PBE.orbJ_dom`, `orbital_integral_indep_choice`, `PBE.orbJ_tendsto`, `PBE.vecV_tendsto`, `PBE.cutF_inCC`, `PBE.vecV_cut_empty`, `PBE.vecV_cut_op`, `PBE.formLimit_top`, `PBE.formLev_limit`, `PBE.belowTop`, `limit_of_module_forms`.
- Positivity, integral forms, uniform decay, germ fibres, germ rate split (`L24`): `Formalism.FourierDecayAlt.P.module_form_pos_compact_support`, `PBASM.posB_of`, `positivity_bound`, `PBASM.intB_of`, `integral_bound_of_parts`, `StandardPairingDecay.mDiff_ccle`, `bound_on_earlier_region`, `waveDiffForm_of`, `wave_difference_form`, `PBO.grid_exists`, `pStdCpt_of_heads`, `xi_bound`, `norm_le_integral_fsv`, `fsv_sigma`, `decayUnif_of`, `uniform_decay_of_heads`, `StandardPairingDecay.decayUnif_of_place`, `uniform_decay_of_place`, `GermFibreKernels.kolmogorov`, `fibres_of`, `germPartsC_of`, `germ_parts_compact_support`, `GermRealisation.FibreGerm.toGermReal`, `germ_local_of_realised`, `PBASM.germLocB_of`, `germ_rate_bound`, `germ_rate_lower_bound`, `germ_rate_top_bound`, `FormNormSumIdentities.germRateLowB_of`, `GermRateSplit.gN_top_gram`, `norm_sum_le_of_gram`.
- Energy identity and finite-place volume ratios (`L25`): `Formalism.L2.SG.Pf.Carrier.EnergyKM.three_dvd`, `gam_eq`, `level_constant_mul_gamma`, `sum_closed`, `exp_eq`, `kMatch_holds`; `Formalism.L2.SG.Pf.Carrier.JointPinNormSt.st_one_lin`, `stOne_holds`, `normBridge_of_zhat`; `Formalism.L2.SG.Pf.Carrier.JointPin.placeNormG_of_pin`; `Formalism.L2.SG.Pf.conductor_inverse_different`, `NcVal.sdNormDV_of`, `NcVal.VolOrdW.sumZ`, `sumU`, `NcVal.volOrd_body`, `volOrdV_holds`, `NcVal.VolV.theta_exists`, `NcVal.volUHermBox_holds`, `volTTFCong_of`, `volU_steps_of`, `volTypV_of_cnt`, `volTypV_holds`; `Formalism.L2.SG.Pf.ProdConvCut2.VolOneAEC_holds`, `alX_bounds`, `AlConvC_holds`, `prodConv_holds`; `Formalism.L2.S.Pv.MSTypP.discEF_holds`, `lemmaMSStd_holds`; `Formalism.L2.SG.Pf.Carrier.EnergyCV.cv_core`, `changeVar_of_pos`; `Formalism.L2.SG.Pf.Carrier.EnergyConst.anum_pow`, `constPin_of`; `Formalism.L2.SG.Pf.Carrier.EnergyNF.placeEnergyE_of_steps`, `energyNorm_of_stepsE`, `energyNorm_bookY_of_placeNormG_of_changeVar`, `energy_norm_bound_third_form`; `Formalism.L2.SG.Pf.CarrierXAll.energy_compact_test_bound`.

Build after Pass 3 (`build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex" --name P8_S4_f_close3`): OK, 69 pages (+24 pages over the 45-page baseline), 0 undefined control sequences, 0 multiply defined labels, 0 Missing character, 0 undefined local `P8.S4.R07.*` references, 62 undefined external references (to other sections).


## REFEREE 3

Independent blind-unfolding Pass 3 referee audit (2026-12-05) on `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex`.

### Blind unfolding and statement audit
- Generated private blind unfolding notes (`E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P8_S4_f/blind_lean_notes.md`) strictly BEFORE reading `P8_S4_f.tex`, `P8_S4_f.closure.md`, or `P8_S4_f.evidence.md`, verifying all 15 first `\Lean` roots and unfolding every structure, predicate, and field via `rhq.py sig`/`src`.
- Audited all 15 numbered Pass 3 changed/added results plus `rem:P8.S4.R07.ledger` against Lean source. Verdicts on closer's text BEFORE referee repairs: **3 EXACT** (`R07`, `L19`, `L6`), **2 DEVIATION** (`L21`, `L8`), **10 WRONG** (`L3`, `L16`, `L20`, `L22`, `L23`, `L24`, `L25`, `L18`, `L5`, `L7`), **0 NOT CHECKED**; severity counts: **10 blockers, 3 majors, 3 minors**.

### Lean declarations read (Referee 3)
- STATEMENT-READ (unfolded via `rhq.py sig`/`src`): `GlobalTheory.CarrierGap.carrierP`, `PoincareAmplitudeLowerBounds.CarrierP`, `SpectralTiesReal.CarrierFull`, `STies`, `DataInst.Compat`, `RealObj.BaseFromX`, `TopTie`, `VJoint`, `VtPt`, `PtRepExists`, `IsPtRep`, `IsDFrame`, `NuQPin`, `muStab`, `BuiltFromX`, `IsTransp`, `EnergyPf.IntNX`, `LocVol.locOf`, `LocVol.gAt`, `D.MuRHaar`, `JC.FormLevSesqMM`, `JC.PosDensityCpt`, `JC.RadialModuleForm`, `JC.CCCoefM`, `JC.NiceCoef`, `D.formLev`, `P5.Auser`, `P5.mmUser`, `P5.WordOK`, `Top.TopPSDT`, `D.TopPSD`, `Top.topOf`, `JC.ThmPModuleOfActualCpt`, `D.ThmPModule`, `D.LevelZero`, `Wd.Good`, `TL.WordStep`, `TL.LiftSys`, `TL.TopLiftExists3`, `R.LevelData`, `R.gI`, `PBL.TopRatio`, `PBN.RadAATop`, `PBN.PolyTop`, `KB.DegTop`, `KB.DensC`, `KB.KloostDens`, `KB.PhiZero`, `KB.FormLimit`, `KB.CptCoef`, `KB.BuiltBounds2Cpt`, `KB.IsLeadingFormSetting`, `KB.IsLeadingFormPlace`, `KB.Pl`, `KB.IntAll`, `JC.WaveByPlaces`, `JC.HidaCurvatureBarriers`, `JC.LiftBelowTop`, `JC.LiftTopDiag`, `JC.ThresholdsLift`, `JC.SumFormConcrete`, `JCT.BuiltInputs`, `D.IsBuilt`, `JCT.VtTensor`, `KB.ArchimedeanUniformConstantsCompactSupport`, `JC.IsModelPlace`, `JCT.jvModel`, `JCT.SliceBudget`, `CarrierXAll.LiftAt3`, `XLeavesP`, `XLeafAt`, `CarrierSideBoundPositive`, `CarrierT.CarrierDataBound`, `PBASM.PosB`, `IntB`, `IntBOfParts`, `DecayUnif`, `GermPartsC`, `PBO.WaveDiffForm`, `PBO.DecayUnif`, `GermFibreKernels.GermRateB`, `GermRate`, `JointPin.PinCov`, `PinHyp`, `B.normSq`, `D.GamLev`, `D.kapG`, `D.deG`, `CarrierJointPinNormSt.StSet`, `NcVal.VolOrdV`, `VolTypV`, `VolTZZAt`, `VolumeDeepCongruenceSubgroup`, `VolTProdU`, `VolTAff`, `VolTHermCnt`, `ProdConvCut2.VolOneAEC_holds`, `EnergyConst.LemmaMS`.
- PROOF-READ (proof bodies audited via `rhq.py src` and `rhx.py kids`): `P.Dx2.Rad.muRHaar`, `haar_good`, `Tl_mp`, `ex_degen`, `P.JCx4.formLev_bound_mm`, `P.JCx2.pd_cut_ccle`, `P.radial_module_form_of_parts`, `radial_beta_pos`, `bessel_module`, `radial_module_action`, `P.top_positive_semidefinite`, `P.word_recursion`, `TLA.L1.main`, `TLA.M2.mShape_of`, `TLA.ColumnLift.letter`, `P.top_lift_exists`, `lift_of_functions`, `lift_of_x`, `lift_capelli_operators`, `P.PBJ.Asm.main`, `freeze_last_entry`, `block_orbital_integral_multiple`, `Asm.kloosterman_density_of_parts`, `P.degree_top_of_parts`, `P.PBE.orbJ_dom`, `PBE.belowTop`, `PBE.formLimit_top`, `PBE.posCoreQ`, `P.PBO.decayUnif_of`, `fsv_sigma`, `P.germ_rate_top_bound`, `Carrier.JointPinNormSt.stOne_holds`, `NcVal.volOrd_body`, `volUHermBox_holds`, `VolUT.typ_arith`, `volUZZAt_of`, `volume_deep_congruence_of_fubini`, `volU_ratio`, `volU_two_card_uidx`, `MSTypP.T_cong`, `lemmaMSStd_of`, `EnergyCV.cv_core`, `EnergyKM.gam_eq`, `level_constant_mul_gamma`, `exp_eq`, `EnergyConst.anum_pow`, `constPin_of`, `CarrierXAll.energy_compact_test_bound`.

### Repairs applied by Referee 3 (12 statements, 7 proofs, 1 Ledger typo)
1. `res:P8.S4.R07.L3`: corrected `LocVol.locOf` misreading in (f) (`\mathrm{vol}_{\rm ord}\prod_{p\in\mathrm{Typ}}\mathrm{vol}_p` rather than `\mathrm{vol}_{\rm arch}\prod_p\mathrm{vol}_p`); replaced `Q_v, Q_v^{-1}` with `Q_v, \widetilde Q_v` (no inverse axiom in `CarrierFull`); added `i_0(v)=i'_0(v)` in (C2).
2. `res:P8.S4.R07.L16`: added finite-dimensionality of `W_p(x_v), W_q(x_v)`; relaxed (i) to any non-empty word; stated exact `A \ge A_{\rm user}(P_v,N)+1`, `m_0 \ge m_{\rm user}(P_v,N)`, `P5.WordOK`, and `D.ThmPModule` at `l_0` and `\mathcal A` in (ii).
3. `res:P8.S4.R07.L20`: disambiguated `G_0=\zeta\bar\zeta-T_L` vs `G=D_r\bar D_r G_0` in header, (ii), (iii), and proof (ii); corrected `M^{\rm col}` description in (i).
4. `res:P8.S4.R07.L21`: removed unnecessary "admissible" hypothesis on `P`.
5. `res:P8.S4.R07.L22`: added finite-dimensionality of `W_p,W_q` in (i) and (iv); corrected `\Phi_0\in C_c^\infty(M_{r+1}(\C);\Hom(W_q,W_p))` in (iv) and proof (iv)(a); expanded compressed `kloosterman_density` proof in (iv)(a) with the strong-induction / freeze-last-entry / block-proportionality argument (`PBJ.Asm.main`, `PBJ.freeze_last_entry`, `PBJ.block_orbital_integral_multiple`, `PBJ.Asm.kloosterman_density_of_parts`).
6. `res:P8.S4.R07.L23`: fixed inverted quantifier order in (i)--(iii) (`C_c', C_c'', C_c` quantified before `W_p,W_q,P,p_v,\chi,\vartheta,f,N`); removed unnecessary "admissible" on `P`; replaced undefined `F_{v,\vartheta}` with `f_\vartheta(g)=\chi(G(g)/\vartheta)f(g)` in statement and proof; restored the first conjunct of `KB.FormLimit` (`CptCoef` for each `\eta_n f_\vartheta`) in (iii) with its 2-sentence `PBE.cutCpt` verification.
7. `res:P8.S4.R07.L24`: fixed (i) (`\{G<\varepsilon_{v,\vartheta}\}` rather than "away from `\{G=0\}`"); in (iii)(a) fixed "real place datum" -> "built place datum" over finite-dim `W_p,W_q` and `P`, added `N\in\N`, and replaced `F_{v,\vartheta}` with `f_\vartheta` (statement and proof (iii)(a)--(b)); in (iii)(b) added `[\mathrm{lo},\mathrm{hi}]` on the cut of `(P,l_0)` and explicit hypotheses; in (iv)(b) removed "unconditionally modulo" oxymoron.
8. `res:P8.S4.R07.L25`: relaxed `\theta>0` to `\theta\in\R`; fixed `\mathrm{St}_v(\gamma)\subset N(u)_v` in (i) and proof (i); clarified `g_v\in\{g_0,g_1\}` and `MSTypP.T_cong` in (ii)(b); fixed (ii)(c) (four factors `=1` outside typed/ramified places while `|\log\alpha_v|\le 8\mathrm N(v)^{-k}`); fixed (ii)(d) and proof Step 3 (`\mathrm{vol}_{\rm ord}\prod_{p\in\mathrm{Typ}}\mathrm{vol}_p`); fixed `\kappa_g` -> `\kappa^\ast=2\pi/(g\,\mathrm{rd}_E)` and removed forward reference to `L8` Step 4 in (iii) and proof Step 2; fixed preimage scaling and flipped exponent sign (`2(\text{unit})-\text{Gram}=-e_1`) in proof (ii)(a); wrote out explicit typed-place exponent arithmetic (`volUZZAt_of`, `volume_deep_congruence_of_fubini`, `volU_ratio`, `VolUT.typ_arith`) in proof (ii)(b).
9. `res:P8.S4.R07.L18`: added quantitative slice bound hypothesis, finite-dim `W_p,W_q`, `P`, arbitrary `N\in\N`, and `f_\vartheta` in (i) (and proof); added finite-dim `W_p,W_q`, `P` in (ii); referenced `L25`(iii) cleanly in (iii); removed proof commentary from statement.
10. `res:P8.S4.R07.L5`: introduced `H, V_t`, local covolumes `\mathrm{dl}(i)_v`, level bounds `1\le l, l+2\le k`, explicit `\Lambda'` barrier in top diagonal bounds (`0\le 2\Lambda'(r+2-s,s)_v\le \mathrm{szL}(r+2-s,s)_v`), smoothness of `f_v`, and `C_6` cut-window bound; updated proof (P5) to use `\Lambda'(r+2-s,s)_v`.
11. `res:P8.S4.R07.L7`: defined `JCT.SliceBudget` explicitly; added `\mathrm{Kr}(0;\emptyset,\emptyset)=1`; added `\forall L_b\in\R` in `IsModelPlace`.
12. `res:P8.S4.R07.L8`: explicitly unpacked `BuiltFromX` (`IsTransp` mutual inverses, Hermitian-form and torus-scaled isotropic frame transport, base vector/representation/Haar-measure transport).
13. `rem:P8.S4.R07.ledger`: fixed capitalization typo in item (L1) (`...PosCoreQ` -> `...PBE.posCoreQ`).

### Verification and build
- Mechanical diff vs `before_pass3/P8_S4_f.tex`: 0 deleted labels, 0 lost `\Origin`/`\Lean` lines, 0 unresolved `\LeanRef` (285/285), 0 unresolved `\Lean` items (304/304), 0 unresolved Ledger `\texttt` names (65/65), 0 missing local `\cref` labels, 0 `\texttt`/`\LeanRef` inside printed statements, 0 raw non-ASCII mathematical Unicode.
- Build (`build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex" --name P8_S4_f_g`): **OK, 71 pages**, 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character"` lines in `main.log`, 0 undefined local `P8.S4.R07.*` references, 62 undefined external references (to other sections).
- Full referee report written to `E:/Riemann Hypothesis/paper/tex/reviews/closure/P8_S4_f.referee3.md`.


## AUDIT N3 REPAIR

Sample audit N3 repair (`E:/Riemann Hypothesis/paper/tex/reviews/audit_N3_sample.md`, 2026-12-06) for `P8_S4_f.tex`.

### Lean declarations read
- **PROOF-READ**:
  - `Formalism.FourierDecayAlt.P.word_recursion` (`MatrixUnitZeroZeroEqInsert.lean:202-270`), `Formalism.FourierDecayAlt.P.TLA.W4.sites_comm` (`:17-31`), `Formalism.FourierDecayAlt.P.TLA.W4.bTA_cons` (`:40-49`), `Formalism.FourierDecayAlt.P.actual_algebra_facts` (`ActualAlgebraFacts.lean:86-160`), `Formalism.FourierDecayAlt.P5.HerA.star_site_ops` (`PairOperatorCommute.lean:103-116`), `Formalism.FourierDecayAlt.TL.basicLift` (`BasicLift.lean:181-262`), `Formalism.FourierDecayAlt.P.letter_lift_of_parts` (`LetterLiftOfParts.lean:421-424`), `Formalism.FourierDecayAlt.TL.wordLiftOfParts` (`TLChoiceChk.lean:8-48`), `Formalism.FourierDecayAlt.P.l_shape` (`MinusId.lean:309-312`), `Formalism.FourierDecayAlt.P.m_shape_of_l_shape` (`LetterLiftOfParts.lean:425-426`).
  - `Formalism.FourierDecayAlt.P.top_ratio` (`TopRatioAlt.lean:254-255`), `Formalism.FourierDecayAlt.P.PBL.topRatio` (`TopRatioAlt.lean:12-249`), `Formalism.FourierDecayAlt.P.radial_raising_top` (`PbDegTopOfPolyTop.lean:14-16`), `Formalism.FourierDecayAlt.P.polynomial_top` (`RaisingLoweringRelations.lean:21-22`), `Formalism.FourierDecayAlt.P.degree_top` (`DegreeTop.lean:6-7`), `Formalism.FourierDecayAlt.P.density_constant` (`PBTAsm.lean:13-15`).
  - `Formalism.FourierDecayAlt.P.limit_of_module_forms` (`LimitOfModuleForms.lean:10-33`), `Formalism.FourierDecayAlt.P.PBE.formLimit_top` (`OpApplyContinuousOn.lean:761-862`), `Formalism.FourierDecayAlt.P.PBE.formLev_limit` (`FormLevLimit.lean:138-203`), `Formalism.FourierDecayAlt.P.PBE.belowTop` (`CccoefMono.lean:26-184`), `Formalism.FourierDecayAlt.P.PBE.cutCpt` (`CccoefMono.lean:185-236`), `Formalism.FourierDecayAlt.P.PBE.sliceQ` (`FormLevLimit.lean:56-128`).
- **STATEMENT-READ**:
  - `Formalism.FourierDecayAlt.TL.WordStep`, `TL.AHyp`, `TL.siteOps`, `TL.LiftSys`, `TL.LShape`, `TL.MShape`, `TL.BasicLift`, `TL.LetterLift`, `TL.WordLift`, `TL.letterCol`, `TL.bTA`, `TL.gI` (`StatementTL.lean:1-200`); `Formalism.FourierDecayAlt.R.LevelData` and derived defs `Tl`, `Tvl`, `Tprod`, `Tvprod`, `Dr`, `Drb`, `D`, `Db`, `G` (`StatementR.lean:7-186`); `Formalism.FourierDecayAlt.Fr.IsStarLevel`, `Fr.IsLevelStart` (`StatementFr.lean:47-49,188-199`).
  - `Formalism.FourierDecayAlt.P.PBL.TopRatio`, `PBL.topR` (`TopRatio.lean:15-32`); `Formalism.FourierDecayAlt.J.supA` (`StatementJ.lean:354-357`); `Formalism.FourierDecayAlt.Sz.Cfg.core`, `Sz.Glob.supI` (`StatementSz.lean:218-220,550-552`); `Formalism.FourierDecayAlt.P.PBN.RadAATop`, `PBN.PolyTop` (`StatementHeads.lean:78-95`); `Formalism.FourierDecayAlt.KB.DegTop`, `KB.DensC`, `KB.PhiZero`, `KB.FormLimit` (`RealInputsClosedAdmissibleSettings.lean:245-302`).

### Changes made in `P8_S4_f.tex`
1. `res:P8.S4.R07.L20` (header, part (i), proof (i)): introduced the site operators $p_l,\bar p_l,c_l,c_l^{-1},\bar c_l,\bar c_l^{-1}$ ($0\le l<r$) and $D_r,\bar D_r$ in the header; corrected the site-operator involutions in part (i) from $p_l^\ast=-p_l$, $c_l^\ast=c_l$, $(c_l^{-1})^\ast=c_l^{-1}$ to the barred involutions $p_l^\ast=-\bar p_l$, $c_l^\ast=\bar c_l$, $(c_l^{-1})^\ast=\bar c_l^{-1}$ (matching `TL.AHyp` lines 32--34 and `P8_S4_c`/`P8_S4_d`), and explicitly listed all six site operators in the commutation clause (`TL.siteOps`); updated proof (i) to show where the barred involutions enter (`sites_comm`, `bTA_cons`, $\ast$-closure of the centraliser, and the minus-letter site matrix yielding $T_{\rm vprod}(\ell)$). Verified downstream consistency with `res:P8.S4.R07.L21`(ii) and `P.actual_algebra_facts`.
2. `res:P8.S4.R07.L22` (part (i), proof (i)) and `res:P8.S4.R07.L17` (proof (iii) consistency): resolved the symbol clash between Euler's number $e$ and the multi-index $e\in I(\mathbf a)$ by writing $\exp(1)$ (and $\exp(\pm 1/2)$, $\exp(2)$ in the proof) throughout `L22`(i) and its proof (and in the matching sentence of `L17` proof (iii)); added explicit citation `\cref{res:P8.S4.R07.L1}(b)` for $A_{x_v}$ (`J.supA ... false`).
3. `res:P8.S4.R07.L23` (parts (ii)--(iii), proofs (ii)--(iii)), `res:P8.S4.R07.L18` (part (i), proof), and `rem:P8.S4.R07.ledger` (item (L1)): stated `L23`(iii) unconditionally to match `KB.FormLimit` (`P.limit_of_module_forms`) and explicitly specified $f\colon M_{2r+k+1}(\C)\to\Hom(W_q,W_p)$ smooth on $G_{k,r}$ belonging to $C^A_m$ for every $m\in\N$ in both (ii) and (iii) (and in the slice-bound summary of (ii)); explained in proof (iii) that the printed page proof uses the quantitative slice bound of item (L1) of `rem:P8.S4.R07.ledger` (proved unconditionally in Lean as `PBE.sliceQ`) and refined proof (ii) with the common $(\varepsilon_0,K)$ choice over $q\in\{a,b\}$ and $e\in I(\mathbf a)$; updated `L18`(i) and its proof to stay consistent with `L23`(iii) (unconditional statement matching `FormLimit`, page proof citing item (L1) / `PBE.sliceQ`); updated item (L1) of `rem:P8.S4.R07.ledger` accordingly.

### Verification and build
- Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex" --name P8_S4_f_n3` -> **OK, 71 pages**, 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character"` lines in `main.log`, 0 undefined local `P8.S4.R07.*` references, 62 undefined external references (to other sections).
- Automated checks: 289/289 `\LeanRef` resolved, 304/304 `\Lean` items resolved, 33/33 unique labels preserved, 0 `\texttt`/`\LeanRef` inside statements, 0 raw non-ASCII mathematical Unicode.


## AUDIT N3 REPAIR REFEREE

Separate blind-unfolding referee audit (2026-12-06) of the N3 repair of `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex`.

### Blind unfolding and verdicts (on repairer's text BEFORE referee fixes)
- Private blind unfolding notes written strictly before reading `P8_S4_f.tex`, `.evidence.md`, `.n3_repair.md`, or `audit_N3_sample.md`: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_n3_P8_S4_f/blind_lean_notes.md`.
- Results audited (4): `res:P8.S4.R07.L20` (**DEVIATION**, 1 major statement omission/ambiguity + 1 minor proof omission; N3 WRONG item resolved), `res:P8.S4.R07.L22` (**EXACT**; N3 DEVIATION resolved; 1 minor proof `\LeanRef` mismatch), `res:P8.S4.R07.L23` (**EXACT**; N3 DEVIATION resolved; 1 major proof error + 1 minor polish), `res:P8.S4.R07.L18` (**DEVIATION**, 1 major statement symbol clash $P$ = parameter vs local point).
- Totals (pre-fix): 4 audited, 2 EXACT, 2 DEVIATION, 0 WRONG, 0 NOT CHECKED; 0 blockers, 3 majors, 3 minors. All 3 items from `audit_N3_sample.md` are genuinely resolved.

### Referee repairs applied in `P8_S4_f.tex`
1. `res:P8.S4.R07.L20`: explicitly defined $T_{\rm prod},T_{\rm vprod},A_r,B_r,A^\vee_r,B^\vee_r,a^\pm,n_P,c_{\mathrm{st}},b^\pm$ in the header, stated exact formulas for $M^{\rm col}(L,\mathrm{st},\ell,w,i)$ and complete `admitted` gloss in (i), explicitly defined $k\mathrm{Mat}(\mathrm{st})$ and $\mathrm{dSpan}_{\mathrm{st}}(X,\varphi,\tau)$ and replaced ambiguous $l_0,m_0$ with start-frame $l_\emptyset,m_\emptyset$ in (ii) and proof (ii)/(iii)(b), and completed both plus/minus cases and exact degree shifts (`ent3`, $T_L\bar\zeta^{-1}=T_L\bar D^{-1}\bar D_r$, $T_L\zeta^{-1}=T_L D^{-1}D_r$) in proof (iii)(a)--(b).
2. `res:P8.S4.R07.L22`: fixed mismatched `\LeanRef` in proof (ii) (`P.raising_cell` gives $\mathcal A_{r,u}=(\prod_a c_a)\,\mathrm{qminorOp}$; `P.big_cell_values` gives $D_{r+1}=(\prod_a c_a)\zeta$).
3. `res:P8.S4.R07.L23`: clarified `via $h\mapsto h_\vartheta$` in statement (ii); replaced false claim $\norm{n_2}_2\le C_P\norm{n_1^{-1}\gamma n_2}_2^{c_1(r+1)^2}$ in proof (i) Step~1 with the actual Lean proof via `P.Dx3.geom` ($s''=\gamma^{-1}\rho^{-1}\gamma n_2$, $X=\norm{\sigma_1}_2+\norm{s''}_2\le C_P\norm{n_1^{-1}\gamma n_2}_2^{c_1(r+1)^2}$, $\norm{n_2}_2\le\norm{\gamma^{-1}}_2\norm{\gamma}_2\norm{n_1}_2 X^2$) and exact majorant assembly (`PBE.orbJ_dom`); used $\max(C_b,0)$ in proof (i) Step~2.
4. `res:P8.S4.R07.L18`: resolved symbol clash in (i) by renaming local points $P,Q\to a,b$.

### Verification and build
- Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex" --name P8_S4_f_n3ref` -> **OK, 72 pages**, 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character"` lines, 0 undefined local `P8.S4.R07.*` references, 291/291 `\LeanRef` and 304/304 `\Lean` items verified in `decls.sqlite`, 33/33 unique labels preserved, 1 Ledger remark (`rem:P8.S4.R07.ledger`).
- Full referee report: `E:/Riemann Hypothesis/paper/tex/reviews/closure/P8_S4_f.n3_repair_ref.md`.

## CLOSURE (fourth pass, 9 Dec 2026)

Fourth closing pass on the single remaining Ledger remark `rem:P8.S4.R07.ledger` (six items (L1), (L2), (L3), (L4), (L6), (L9); item (L6) named two entry points). Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex" --name P8_S4_f_close4` -> OK, 76 pages (69 before), 0 undefined control sequences, 0 multiply defined labels; every `\cref` label of the file is in the file or in `label_index.tsv`; all 30 full Lean names of the new lemma and all 50 `...suffix` names of the remark resolve in `analysis/index/decls.sqlite`.

### Per item

1. **(L6), first entry point `Formalism.FourierDecayAlt.P.levels_of_built_setting` (2 dom)**: kind (4) REAL ARGUMENT, with kind (1) for its normal-form input. WRITTEN as the new `res:P8.S4.R07.L26` (placed before `res:P8.S4.R07.L7`) and removed from the remark.
   - Lean declarations read:
     - `Formalism.FourierDecayAlt.P.levels_of_built_setting`, `Formalism.FourierDecayAlt.P.JCTx5.levelsActualBuilt` (PROOF-READ).
     - `Formalism.FourierDecayAlt.JCT.LevelsActualBuilt`, `...JCT.LevelsActual`, `...JCT.IsBuiltPlace`, `...P5.IsData`, `...P5.WordOK`, `...Fr.admitted`, `...Fr.IsLevelStart`, `...Fr.Start`, `...Wd.IsStart`, `...Q.LevelStartActual`, `...Q.LevelStartFromNormalForm`, `...Q.ActualStart`, `...Q.NormalFormActual`, `...Q.NFData.Rel`, `...Q.NFData.weightedSumBis`, `...M.x0`, `...M.xC`, `...M.sgn`, `...M.qC`, `...M.rho`, `...I.OnCut`, `...C.GridsOK`, `...C.HidaSetting.cutLo`, `...C.HidaSetting.cutHi`, `...Sz.Cfg.cutI`, `...D.AdmAt`, `...D.positionted`, `...Wd.Letter`, `...C.Letter`, `...JC.parLev`, `...D.LevTower`, `...Q.IsPlace`, `...B.IsHaarOn`, `Formalism.QuantumDeterminants.LevWb` (definitions read in full).
     - `Formalism.FourierDecayAlt.P.level_start_actual`, `...P.JacquetIntegral.levelStartActual_of_fromModule`, `...P.JacquetIntegral.levelStartActual_of_normalForm`, `...P.JacquetIntegral.normalFormActual_of_fromModule`, `...P.level_start_from_normal_form` (PROOF-READ; the last one discards its two hypotheses `ModelIsNF` and `M.InterlaceSignTwo`, which is said on the page).
     - `...P.Qx8.nfStart`, `...P.Qx8.nf_levelStart`, `...P.Qx8.nf_low_sum`, `...P.Qx8.normal_form_kappa_of_start_vector` (PROOF-READ).
     - `...P.actual_start` (PROOF-READ, one line), `...P.actual_start_from_level_starts` (PROOF-READ: the start relations are obtained through `isStart_pair`), `...P.Qx8.isStart_pair` (PROOF-READ for the commutation of the entries `QQ 1 0`: `(u - v - 1)` and `(u - v + 1)` both annihilate the commutator, their difference is 2).
     - `...P.Mx8.isStart_smul`, `...P.Mx8.fn_cancel`, `...P.Mx8.coordinate_real` (STATEMENT-READ).
     - `...P.JCTx5.isPlace_lev`, `...P.JCTx5.isType_lev`, `...P.JCTx5.tz_cast` (PROOF-READ); `PI.QnLevBasicsW.level_group_isotropic_vector` (STATEMENT-READ, statement `LevWb` read).
     - `...P.JCTx5.exists_haar_level_zero`, `...P.JCTx5.haar_glev`, `...P.JCTx5.embL` (PROOF-READ).
     - `...P.JCTx5.wordOK_of`, `...P.JCTx5.xC_ne`, `...P.JCTx5.cut_facts` (PROOF-READ); `...P.JCTx5.qC_ne`, `...P.JCTx5.gap4`, `...P.JCTx5.rho_bounds` (STATEMENT-READ; the zeros argument for `qC` printed in the proof of (iii) was checked against the second conjunct of `cut_facts`, which is PROOF-READ).
     - Written elsewhere and cited: `res:P8.S4.R27.L18` (P8_S4_d) for the actual operator system (`actual_operators_exist`) and the normal form (`normal_form_actual`, `normalFormFromModule_statement`, `theorem_S_ring`), and Step 1 of its proof for the start relations (`actual_start`); printed statement read; `res:P8.S4.R27.D2`(d) (places), `res:P8.S4.R27.D5`(c) (formulas of $Q^{\rm nf}$), `res:P8.S4.R21.L1`, `res:P8.S4.R21.L2`(e)--(g) (actual operators, actual level datum, starts and (S1)--(S4)), `res:P8.S4.R21.L3` (admitted and good words, the cut), `res:P8.S4.R21.L4`(f) (data of Theorem P): printed statements read.
   - Statement fidelity. The Lean root (pasted):
```lean
   172| def LevelsActualBuilt : Prop :=
   173|   ∃ Cc : ℝ, ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (Wp Wq : InfinitePlace E → Type)
   182|     IsBuiltPlace Cc S T f χ ν' m₀ top A₀ → LevelsActual S T
```
     It is proved with the constant 0, and only some fields of the built-place condition are used (pasted from `JCTx5.levelsActualBuilt` and `JCT.IsBuiltPlace`):
```lean
   609|   refine ⟨0, ?_⟩
   611|   obtain ⟨_, _, _, hB, hl1, hlk, hG, _, _, _, _, _, hOn⟩ := hP
   613|   have hPl0 := (hB.2 v).2.2.2.1
   621|   obtain ⟨-, -, -, -, -, h6G⟩ := hG v
   159|   0 < S.G.g1 ∧ 0 < S.G.g2 ∧ S6.Unram E ∧ D.IsBuilt S T f χ ν' m₀ top A₀ ∧ 1 ≤ S.l ∧ S.l + 2 ≤ S.G.k ∧
   163|     ∀ v, ∀ Y ∈ Set.Icc (S.cutLo v) (S.cutHi v), I.OnCut (D.parOf S v).u (D.parOf S v).u' (S.l + 1) Y
   225|     (∀ y, ((∃ a, y ∈ S.grid v a) ∨ y ∈ S.grid1 v) →
   226|       y ∈ (S.G.place (S.pl v)).cutI S.l ∧ y + 1 ∈ (S.G.place (S.pl v)).cutI S.l ∧
```
     together with
```lean
   141| def cutLo (v : Fin S.f) : ℝ := 5 / 2 - (S.G.place (S.pl v)).v S.l
   143| def cutHi (v : Fin S.f) : ℝ := (S.G.place (S.pl v)).Del / 2 - (S.G.place (S.pl v)).v S.l
   224| def cutI (l : ℕ) : Set ℝ := {Y | 5 / 2 ≤ c.v l + Y ∧ c.v l + Y ≤ c.Del / 2}
```
     so the node clause says $y,y+1\in[\mathrm{cut}^-_v,\mathrm{cut}^+_v]$. The printed lemma assumes exactly the used fields (a stronger form, said in the first sentence of its proof). Conclusion (i) is the place conjunct of `P5.IsData`, (ii) its remaining conjuncts, (iii) is `P5.WordOK` (pasted):
```lean
   107|   IsPlace P z z' π π' ∧ B.IsHaarOn (Glev P.k P.r (Fin.last P.r)) μ ∧ IsActualLevel X L ∧
   108|     (∀ Y, st.QQ Y = M.sgn P l0 • X.QQ Y) ∧ st.q = M.qC P ∧ st.inv = {Y | ∀ ρ : M.Ty P, M.xC P ρ Y ≠ 0} ∧
   109|     Fr.IsStarLevel L ∧ Fr.IsLevelStart L st
   117|   Fr.admitted st w ∧ (∀ a ∈ w, a.pt.im = 0 ∧ I.OnCut P.u P.u' l0 a.pt.re) ∧
   118|     w.Pairwise fun a a' => 2 < |a.pt.re - a'.pt.re|
   226| def sgn (l : ℕ) : ℂ := (-1) ^ (P.k - l)
```
     With `l0` the successor of `S.l` and $l+2\le k$ the exponent $k-(l+1)$ is not truncated. The word of (iii) is `D.positionted w` (pasted):
```lean
   194|   List.ofFn fun a : Fin w.length => ⟨(w.get a).1, a, ((w.get a).2 : ℂ)⟩
```
     with the sign field `plus : Bool` of `Wd.Letter` (true printed as $+$). The only totality convention in the construction is the inverse of $0$ in `nfStart` (fields `xi`, `ee`), printed as "with the convention $0^{-1}=0$, which matters only off Inv". The commutation argument printed in (ii) is that of `Qx8.isStart_pair` (pasted):
```lean
   201|     have e1 : (u - v - 1) • (t u a b * t v a b - t v a b * t u a b) = 0 := by
   203|     have e2 : (u - v + 1) • (t u a b * t v a b - t v a b * t u a b) = 0 := by
   211|       have : (2 : ℂ) = (u - v + 1) - (u - v - 1) := by ring
```
   - Sentences that leaned on the item, rewritten: statement of `res:P8.S4.R07.L7` (now assumes only the remaining input of (L6), finite slice regularity); "Constants" paragraph of the proof of `res:P8.S4.R07.L7` (cites `res:P8.S4.R07.L26` for the level statement, $c_1=0$); first paragraph of the proof of `res:P8.S4.R07` (cites `res:P8.S4.R07.L26`); opening sentence of `rem:P8.S4.R07.ledger`.

2. **(L6), second entry point `Formalism.FourierDecayAlt.P.slices_finite_regularity_built` (7 dom)**: kind (5) STILL OPEN. Read: `slices_finite_regularity_built`, `...JCTx6.Asm.slicesCCBuilt_of_parts` (PROOF-READ, one line each); `...JCTx6.Pos.posCore` (deps listed: `corollary_u2_germ_hypothesis` 269 dom, `compactly_supported_banach_model` 100 dom, `corollary_u1_truncated_alt` 94 dom); `...corollary_u2_germ_hypothesis` (PROOF-READ; body pasted: `corollary_u2_of_parts theorem_u corollary_u1_truncated_alt star_projection budget_second_corollary` / `thresholds_second_corollary phi_support_level_function`); `...P.theorem_u` (PROOF-READ, one line) and `...U.TheoremU`, `...U.GermExpansionHypothesis` (STATEMENT-READ: a uniform derivative bound for `PhiFun` in a Banach model, not the germ expansion `res:P8.S4.R30`); `...compactly_supported_banach_model` (PROOF-READ, assembly of `Ux1.vs_closed` 80 dom and `Ux1.model`). None of the Corollary U1/U2 machinery is on any page of the paper (searched all section files). Item rewritten with these entry points and sizes.

3. **(L1) `Formalism.FourierDecayAlt.P.PBE.sliceQ` (3 dom)**: kind (5) STILL OPEN. Read `PBE.sliceQ` (PROOF-READ: level 0 by `PBE.lev0Q`, level $\ge1$ by `PBE.levQ`), `PBE.levQ` (PROOF-READ: transport of the slice of the word transform to the integral `U.PhiFun` of `B.opApply Θ` of the cut function, with `Θ` from `JCTx6.Let.lettersDD`, then `PBE.posCoreQ`), `PBE.posCoreQ` (deps listed: the same three Corollary U1/U2 entry points as (L6)). The heart is `posCoreQ`; not written. Item unchanged.

4. **(L4)**: kind (5) STILL OPEN, three entry points, text refined. `GermRateSplit.top_core` (PROOF-READ, 230 lines): it uses `phi_zero_hermitian_curvature` (item (L3)), `GermRateSplit.vec_om` (PROOF-READ: Fubini splitting `PBJ.fubini_head_last_part` of the top Kloosterman integral into `G.OmBlock`/`G.OmLong` of a lower one), `GermRateSplit.const_match` (136 lines), `GermRateSplit.rho_bound`, `GermRateSplit.germ_core` (232 lines; statement read), which uses `germ_expansion_top_level` (PROOF-READ, one line: `germ_top_level_of_parts germ_rate det_weyl_matrix top_cells derivative_bound_of_decay`; `U.UseGermTop`, `U.TopCells`, `U.DerivBoundOfDecay`, `U.DecayAll` STATEMENT-READ). `germ_rate` is `res:P8.S4.R30` (P8_S4_e), but `top_cells` (19 dom; `Ux13.topCells_of` 180 lines, `sizes_top_level`, `integrability_top_level`) and the top Kloosterman notation are not on any page. `kernel_continuity_built` (PROOF-READ, = `LastBlockContinuity.level_forms_joint_continuity`, partly read): rests on `LastBlockContinuity.sliceContQ` -> `sliceContQa` -> `posCoreCont` (334 lines), `rrTop_cont` (11 dom), `rrBelow_cont`, and `limit_of_module_forms` (`res:P8.S4.R07.L23`). `germ_at_place` (PROOF-READ, one line: `germPlace_of slice_integral_cutoff slice_germ_points form_model`; `germPlace_of` 293 lines). Not written in this pass; the remark now records these structures.

5. **(L2)**: kind (5) STILL OPEN, text refined. `PBASM.waveLocB_of_cpt` and `PBASM.liftLocB_of_cpt` (PROOF-READ): they are `wave_local_positive_compact_support` -> `wave_local_compact_support_route` (PROOF-READ; uses `PBL.nodes_level`, `new_letters_admissible`, `PBL.block0C`, `PBL.blockK_waveC` 157 lines, `PBL.xw_K`, `PBL.thr_wave`, `F7.thGrid`, and the hypotheses `StandardPairingDecay.PStdC`, `KB.DegWave` = `degree_of_plane_wave` 21 dom, `KB.SizeStdCpt` = `size_standard_compact` 6 dom, `KB.VIsoCpt` = `vector_isomorphism_compact_support` 6 dom, `FormPosCpt`) and `lift_local_positive_compact_support` (STATEMENT-READ, `PBL.LiftLocBPCpt` read: hypotheses Theorem P and `KB.DegLift`). Statements `PBASM.WaveLocB`, `PBL.WaveLocBC`, `StandardPairingDecay.PStdC` read. Not written.

6. **(L3) `phi_zero_hermitian_curvature` (482 dom)**: kind (5) STILL OPEN; read `phi_zero_hermitian_curvature` (PROOF-READ, one line `phi_zero_of_parts pbi_sectionExists_proof fibre_integral_smooth fibre_integral_cells`) and `KB.PhiZero` (STATEMENT-READ). Unchanged.

7. **(L9)**: kind (5) STILL OPEN; read `GlobalTheory.CarrierGap.xPinsP_ofG` (PROOF-READ: Bessel-model choice `Pf.choiceExists`, `wuBesselOfLoc_all`, `l2SG_phiOf_ne_zero_and_lt_infty`, normalisation of K-finite vectors from `KFinNZ`), dominator children of `CarrierXAll.carrierDataBuilt_of_hyp` listed (`carrierDataBuilt_of_towers` 76 dom, `CarPinVt.wtTie_carrierInT` 30 dom, ...). Unchanged.

No item is inherited from another file. No Appendix A entry is needed.

### Statements changed or added (this pass)
- `res:P8.S4.R07.L26` added.
- `res:P8.S4.R07.L7` changed (hypothesis narrowed from the two remaining inputs of (L6) to finite slice regularity only).

### DELEGATED TO THE FORMALIZATION (fourth pass)
- `PI.QnLevBasicsW.level_group_isotropic_vector` (STATEMENT-READ): the level inclusion preserves $W_b$ and $T(z)$; a direct check on coordinates.
- `Formalism.FourierDecayAlt.P.JCTx5.tz_cast` (PROOF-READ): $T$ is unchanged by a cast of indices.
- `Formalism.FourierDecayAlt.P.JCTx5.isType_lev` (PROOF-READ): restriction of a type-$u$ representation along the level embedding; the three facts used (homomorphism, onto the stabiliser, frames lift with their Capelli elements) are stated in the text.
- `Formalism.FourierDecayAlt.P.JCTx5.isPlace_lev` (PROOF-READ): assembly of the place conditions at level $j$.
- `Formalism.FourierDecayAlt.P.Qx8.isStart_pair` (PROOF-READ for the part used): commutation of the entries $\mathbf Q^X_{21}$ from the RTT relation, argument printed.
- `Formalism.FourierDecayAlt.P.actual_start` (PROOF-READ): the start relations, cited to Step 1 of the proof of `res:P8.S4.R27.L18`.
- `Formalism.FourierDecayAlt.P.Qx8.nfStart` (PROOF-READ): the definition of the start, printed.
- `Formalism.FourierDecayAlt.P.Mx8.isStart_smul` (STATEMENT-READ): a real sign of square $1$ preserves the start relations; homogeneity of degree two.
- `Formalism.FourierDecayAlt.P.Qx8.nf_low_sum` (PROOF-READ): the intertwining computation, printed.
- `Formalism.FourierDecayAlt.P.Mx8.fn_cancel` (STATEMENT-READ): cancellation of commuting units.
- `Formalism.FourierDecayAlt.P.Qx8.nf_levelStart`, `Formalism.FourierDecayAlt.P.level_start_from_normal_form` (PROOF-READ): field-by-field check of (S1)--(S4), each field printed.
- `Formalism.FourierDecayAlt.P.JCTx5.exists_haar_level_zero`, `Formalism.FourierDecayAlt.P.JCTx5.haar_glev` (PROOF-READ): image of a Haar measure under a continuous homomorphism with continuous left inverse; the five properties are listed in the text.
- `Formalism.FourierDecayAlt.P.JCTx5.cut_facts`, `Formalism.FourierDecayAlt.P.JCTx5.xC_ne` (PROOF-READ), `Formalism.FourierDecayAlt.P.JCTx5.qC_ne` (STATEMENT-READ): non-vanishing on the cut by interlacing; the inequalities are printed.
- `Formalism.FourierDecayAlt.P.JCTx5.wordOK_of`, `Formalism.FourierDecayAlt.P.JCTx5.levelsActualBuilt` (PROOF-READ): assembly.


## REFEREE 4 (9 Dec 2026, independent referee; Claude)

Scope: the 16 results of the assignment (`res:P8.S4.R07.L19`--`L26`, `L3`, `L5`, `L7`, `L8`, `L16`, `L17`, `L18`, `rem:P8.S4.R07.L6.owner` with the proof of `L6`) and the Ledger remark `rem:P8.S4.R07.ledger`. All Lean below was read with `rhq.py sig/src` or `rhx.py show/kids/users`; snippets are pasted from that output. Cone sizes were recomputed in the scratch directory (`cone.py`: transitive closure of the direct project dependencies of `analysis/index/edges_*.bin`); this method reproduces the Ledger's figures for `waveLocB_of_cpt` (11,027), `liftLocB_of_cpt` (10,072), `pb_headTop_of_mkTop` (13,616), `carrierDataBuilt_of_hyp` (18,565), `xLeavesP_of_pinsPG` (10,553), `slices_finite_regularity_built` (1,736).

### F1. `res:P8.S4.R07.L26` -- statement WRONG before repair (hypothesis of the Lean root left out)
- `Formalism.FourierDecayAlt.JCT.LevelsActualBuilt` (STATEMENT-READ): the root quantifies only over finite-dimensional spaces:
```
   176|     [∀ x, FiniteDimensional ℂ (Wp x)] [∀ x, FiniteDimensional ℂ (Wq x)]
   177|     (S : C.HidaSetting E Wp Wq) (T : ∀ v : Fin S.f, D.LevTower S.G.k S.G.r (Wp (S.pl v)) (Wq (S.pl v)))
```
- `Formalism.FourierDecayAlt.P.JCTx5.levelsActualBuilt` (PROOF-READ): uses `actual_operators_exist` and `level_start_actual`, whose statements `Q.ActualOpsExist`, `Q.LevelStartActual` (STATEMENT-READ) both require `[FiniteDimensional ℂ Wp] [FiniteDimensional ℂ Wq]`; the printed proof applies `res:P8.S4.R27.L18`, whose printed statement assumes "$W_p,W_q$ finite-dimensional complex normed spaces". The proof uses exactly `hB, hl1, hlk, hG (last clause), hOn` of `IsBuiltPlace` with `Cc := 0`:
```
   609|   refine ⟨0, ?_⟩
   611|   obtain ⟨_, _, _, hB, hl1, hlk, hG, _, _, _, _, _, hOn⟩ := hP
```
  so the "stronger form" claim of the printed proof is correct once finite-dimensionality is kept.
- `P5.IsData`, `P5.WordOK`, `Fr.admitted`, `Fr.IsLevelStart`, `Fr.Start`, `I.OnCut`, `D.IsBuilt`, `C.GridsOK`, `M.sgn`, `JC.parLev`, `D.parOf`, `D.positionted`, `D.AdmAt`, `Q.ActualStart`, `P.Qx8.nfStart` (STATEMENT-READ); `JCTx5.isPlace_lev`, `level_start_from_normal_form`, `JacquetIntegral.levelStartActual_of_normalForm` (PROOF-READ). The computation of (iii) (types and `qd` on the cut) was redone by hand and is correct; the RTT argument for the commutation of the $\mathbf Q_{21}$ entries is correct.
- Change: statement now assumes $W_p(x),W_q(x)$ finite-dimensional; the proof of (ii) says where it is used.

### F2. `res:P8.S4.R07.L5` -- statement WRONG before repair (objects never defined)
- `Formalism.FourierDecayAlt.P.jct_parts_loc_cpt`, `JCT.BuiltInputs` (STATEMENT-READ):
```
    73|   1 ≤ S.l ∧ S.l + 2 ≤ S.G.k ∧ LevelsActual S T ∧ SlicesCC S T f χ ∧
```
  `JCT.SlicesCC` (STATEMENT-READ):
```
    45|   ∀ v, ∀ ε, 0 < ε → ∀ (i : ℕ) (hi : i ≤ S.G.r) (w : List C.Letter), D.AdmAt S v w → ∀ (p : C.LPt)
    46|     (hp : D.IsLocPt p i) (a : Wd.Ix (Fin w.length)), ∃ ε' : ℝ, 0 < ε' ∧
    47|       JC.CCCoefM ((T v).bs (⟨i, by omega⟩ : Fin (S.G.r + 1))) (P5.Auser (D.parOf S v) S.Ntop + 1)
```
  "the level and slice statements" of the printed hypothesis list were defined nowhere in the paper. Change: both are now spelled out (level statement = conclusions (i)--(iii) of `res:P8.S4.R07.L26` at every place and level, which is `JCT.LevelsActual`; slice statement = `JCT.SlicesCC` in the notation of `res:P8.S4.R07.L19`(ii)); the model-place conditions and the tensor property now point to where they are spelled out.
- `JCT.VtTensor` (STATEMENT-READ) has the factor `√(nLoc p) * √(nLoc q)`:
```
    59|       ((√(C.nLoc S.G.k S.G.r S.fr (S.pd v).G (C.loc (S.σ v) p)) *
    60|           √(C.nLoc S.G.k S.G.r S.fr (S.pd v).G (C.loc (S.σ v) q)) : ℝ) : ℂ) *
```
  the proof of (P8) printed $\sqrt{n_v(\sigma_vp)n_v(\sigma_vq)}$, which differs when both numbers are negative (Lean's convention $\sqrt x=0$ for $x<0$). Changed to $\sqrt{n_v(\sigma_vp)}\sqrt{n_v(\sigma_vq)}$.

### F3. `res:P8.S4.R07.L1`(d) -- fault outside the list, proved against the Lean
- `Formalism.FourierDecayAlt.C.HidaSetting.gramLoc` (STATEMENT-READ):
```
   109| def gramLoc (v : Fin S.f) (ε : ℝ) (i : ℕ) (a : List Letter) (p q : LPt) : ℂ :=
   110|   ((√(nLoc S.G.k S.G.r S.fr (S.pd v).G p) * √(nLoc S.G.k S.G.r S.fr (S.pd v).G q) : ℝ) : ℂ) *
   111|     (S.pd v).RR ε i a p q
```
  `n_v(p)` can be negative (the factor $G_v(p)^{k-1}$, $G_v$ an arbitrary real function of the place data). Changed $\sqrt{n_v(p)n_v(q)}$ to $\sqrt{n_v(p)}\sqrt{n_v(q)}$ in the definition of the local Gram kernel. `res:P8.S4.R07.L10` already used $\sqrt{n_v(P)}$ separately; nothing else depended on the old form.

### F4. `res:P8.S4.R07.L24`(i) -- BLOCKER in the proof (essential step missing), partly repaired, rest to the Ledger
- `Formalism.FourierDecayAlt.P.positivity_bound`, `P.PBASM.PosB` (STATEMENT-READ; statement EXACT), `P.PBASM.posB_of`, `P.PBASM.gN_psdC`, `P.module_form_pos_compact_support` (PROOF-READ). The printed proof derived (P1) from the positivity of the module form on compactly supported coefficients, but never showed that the families of slices at proper local points of the word transforms of $F$ are such coefficients. The Lean proof does this through `slice_compact_support_coefficient`:
```
   105|       · exact PBL.cv_smul _ fun e => Formalism.FourierDecayAlt.P.slice_compact_support_coefficient _ _ (D.parOf S v) (p v) (F v ε) j hj w _
```
  and that statement (`KB.SliceCpt`, STATEMENT-READ) is proved for levels $\ge1$ by `PBE.slice_pos_cpt` (220 lines, PROOF-READ in part), which opens with the slice-regularity core of Ledger item (L6):
```
    21|   obtain ⟨Cp, _, hCp⟩ := Formalism.FourierDecayAlt.P.JCTx6.Pos.posCore Formalism.FourierDecayAlt.P.JCTx6.Int.intG Formalism.FourierDecayAlt.P.JCTx6.Int.orbit_slice_integrable
```
  `rhx.py users JCTx6.Pos.posCore`: exactly `slices_finite_regularity_built` and `PBE.slice_pos_cpt`. So the claim "proved unconditionally from Theorem P" (proof of L24(i), Step 2 of the proof of L6, Ledger preamble and item (L4)) was false on the page.
- Repair: the proof of (i) is rewritten in four steps: Step 1 (level data by the argument of `res:P8.S4.R07.L26`, cut words via `PBCut.cutInside_of_built` and `PBD.cutWord_of_adm` (STATEMENT-READ), positivity from `res:P8.S4.R07.L16`(ii), sesquilinearity from `res:P8.S4.R07.L19`(ii)); Step 2 (the slices; level 0 by `PBE.slice_level_zero_compact_support` (STATEMENT-READ, 29 lines, no use of `posCore`), levels $\ge1$ declared open with a pointer to Ledger (L6)); Step 3 (Gram argument, written out; top level including the empty word via `PBASM.gramLoc_top_psd`, STATEMENT-READ); Step 4 (pull-back and diagonal congruence, with the corrected factors of F3). The proof of L6 (Step 2) and the Ledger (preamble, (L4), (L6)) now say that (P1) for compactly supported families rests on this open step. The wrong citation "the positive subspace $K_i$ of L19(iv)" is gone.

### F5. `res:P8.S4.R07.L17`(iii) -- statement fault in a proof-only result, proved against the Lean
- `P.PBL.TopLocB` (STATEMENT-READ) quantifies over families with `KB.CptCoef` (STATEMENT-READ):
```
    57|   B.CkOn ⊤ (B.GV k r) F ∧ (∃ R : ℝ, ∀ g ∈ B.GV k r, F g ≠ 0 → B.gN g ≤ R) ∧
    58|     ∃ ε : ℝ, 0 < ε ∧ ∀ g ∈ B.GV k r, F g ≠ 0 → ε ≤ Gf k r Bs.z Bs.z' g
```
  The printed "compactly supported away from $\{G=0\}$ (... or $f_v$ itself if compactly supported)" allowed support in $\{G<0\}$, dropped smoothness, and its example ($f_v$ itself) is not such a function. Changed to the exact class; example corrected to the cut-offs $F_{v,\vartheta}$ when $f_v$ has bounded support, and $\chi_n$ to $\eta_n$.

### F6. `res:P8.S4.R07.L8` -- statement DEVIATION (qualitative rendering of `RealObj.BuiltFromX`)
- `RealObj.BuiltFromX`, `RealObj.IsTransp`, `RealObj.matQ`, `RealObj.trG`, `RealObj.cTor`, `RealObj.IsHaarLoc`, `QuantumDeterminants.Sset`, `REAL.muG`, `HidaSetting.rv`, `QuantumDeterminants.Hpk`, `Pf.CarrierT.CarrierDataBound`, `SpectralTiesReal.CarrierSideBoundPositive` (STATEMENT-READ); `CarrierXAll.carrierXSideP_of_leaves` (STATEMENT-READ). Pasted:
```
   414|   Qi * Q = 1 ∧ Q * Qi = 1 ∧ Qᴴ * Formalism.REAL.Jm (X.B.I.ε v) * Q = Formalism.QuantumDeterminants.Hpk k r ∧
   416|     Q *ᵥ Pi.single (Formalism.QuantumDeterminants.eI k r a) 1 = cTor g r a • Formalism.L2.SG.HidaSetting.rv X.B.I v (X.eR b) ∧
   417|     Q *ᵥ Pi.single (Formalism.QuantumDeterminants.esI k r a) 1 = (star (cTor g r a))⁻¹ • Formalism.L2.SG.HidaSetting.rv X.B.I v (X.fR b)
```
  The printed clause ("transported", "torus-scaled") is replaced by the formulas (the clause is not used by the main theorem, whose conclusion `CarrierFull` does not contain `BuiltFromX`). Proof of L8: numerical Step 1 redone by hand (all inequalities correct); Steps 2--3 are Ledger item (L9), as stated.

### F7. Ledger `rem:P8.S4.R07.ledger` -- cone sizes corrected
- Recomputed cones: `PBE.sliceQ` 1,635 (printed 4,800); `phi_zero_hermitian_curvature` 2,999 (printed 9,400); `kernel_continuity_built` 7,392 and `LastBlockContinuity.level_forms_joint_continuity` 7,391 (printed 5,500); `germ_at_place` 5,975 (printed 7,500); `GermRateSplit.top_core` 4,720 (printed 7,400). Dominated counts (`dom`) were all correct. Changed the five cone figures. Item (L6) extended by the compact-support case (entry point `slice_compact_support_coefficient`, dom 2, cone 1,761).

### Results read and found sound (no change)
- `res:P8.S4.R07.L19`: `D.MuRHaar`, `C2.monoP`, `B.IsHaarOn`, `C6.Rset`, `D.muR`, `JC.FormLevSesqMM`, `JC.CCCoefM`, `JC.NiceCoef`, `P5.Auser`, `P5.mmUser`, `P5.nV`, `JC.PosDensityCpt`, `JC.RadialModuleForm` (STATEMENT-READ); `positive_density_compact_support` (PROOF-READ), `radial_module_form_of_parts` (PROOF-READ), `JCx4.formLev_bound_mm`, `JCx2.pd_cut_ccle`, `JCx4.formLev_sesq_core` (STATEMENT-READ). Statement EXACT; all 40 pointers resolve.
- `res:P8.S4.R07.L20`: `TL.WordStep`, `TL.LiftSys`, `TL.LShape`, `TL.MShape`, `TL.BasicLift`, `TL.LetterLift`, `TL.WordLift`, `TL.WordLiftOfParts` (STATEMENT-READ). EXACT; degree arithmetic of (iii)(a)--(c) redone.
- `res:P8.S4.R07.L21`: `TL.TopLiftExists3`, `KB.InDDplus2`, `TL.LiftClosed`, `TL.ActualAlg`, `M.CutAdm`, `TL.Lifts`, `CarrierXAll.LiftAt3` (STATEMENT-READ); `top_lift_exists` (PROOF-READ: `refine ⟨11, by norm_num, ?_⟩`). EXACT.
- `res:P8.S4.R07.L22`: `PBL.TopRatio`, `PBN.RadAATop`, `PBN.PolyTop`, `KB.DensC`, `KB.PhiZero`, `KB.DegTop` (STATEMENT-READ), `degree_top` (STATEMENT-READ; unconditional in Lean, printed conditionally on (L3), a weaker form). EXACT; the chain of inequalities in (i) redone.
- `res:P8.S4.R07.L23`: `KB.FormLimit` (STATEMENT-READ) for (iii); (i), (ii) components not unfolded (NOT CHECKED in part). Proof: (ii)--(iii) rest on Ledger (L1), as stated.
- `res:P8.S4.R07.L25`: `CarrierXAll.energy_compact_test_bound` (STATEMENT-READ) for (iii); (i), (ii) not unfolded (NOT CHECKED in part). Proof arithmetic ($e_1$, exponent sums, $\Gamma_{\rm lev}(0)$ cancellation) redone and correct.
- `res:P8.S4.R07.L16`: `Top.TopPSDT`, `D.TopPSD`, `JC.ThmPModuleOfActualCpt`, `D.ThmPModule`, `D.LevelZero`, `Wd.Good` (STATEMENT-READ); `theorem_P_module_compact_support`, `Dx1.LZ.levelZero_of` (PROOF-READ). EXACT, proof SOUND.
- `res:P8.S4.R07.L18`: EXACT through `KB.FormLimit`, `TL.TopLiftExists3`, `energy_compact_test_bound`; proof of (i) rests on (L1), as stated.
- `res:P8.S4.R07.L7`: `KB.ArchimedeanUniformConstantsCompactSupport`, `JCT.SliceBudget`, `JCT.jvModel`, `JC.IsModelPlace`, `JCT.VtTensor` (STATEMENT-READ); `RealInputsCompactSupport.real_inputs_closed_compact_support_of` (PROOF-READ). EXACT; the hypotheses of the Lean root not listed in the print are theorems of this file (`res:P8.S4.R07.L16`, `L19`, `L26`).
- `res:P8.S4.R07.L3`: `SpectralTiesReal.CarrierFull`, `RealObj.BaseFromX`, `RealObj.TopTie`, `DataInst.Compat`, `DataInst.dOf`, `EnergyPf.IntNX`, `EnergyPf.intN_massDataY`, `LocVol.locOf` (STATEMENT-READ): the clauses changed since 2 Dec ((f): $u,u'$ without $u\ne u'$, $i_0,i_0'$, $\widetilde Q_v$, (C2) with $i_0(v)=i_0'(v)$, the energy with $\mathrm{vol}_{\rm ord}=\prod'_{\rm Ord}\mathrm{vol}^{\rm unit}_v$) are correct; (a)--(e) and (C4) were not re-unfolded (NOT CHECKED in part).
