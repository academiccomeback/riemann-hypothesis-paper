# Statement audit, batch P14_h

Files audited: `E:/Riemann Hypothesis/paper/tex/sections/P14_S2_k.tex` (14 results), `P14_S2_l.tex` (13), `P14_S2_m.tex` (7), `P14_S2_n.tex` (9). Total 43 numbered results (`\label{res:...}` on a theorem, proposition, lemma or definition). The unnumbered vocabulary remark `rem:P14.S2.R31d.vocab` and the conventions (P1) to (P8) of file l were read and spot-checked against Lean, because the statements are written in their words; they were not audited as statements.

Source of truth: `E:/Riemann Hypothesis/lean-archive/lean/src` (read-only), through `rhq.py sig/src/file/sql` and `rhx.py find/users`.

Totals: EXACT 38 (10 of them printed in a stronger form or as a paper-level lemma, see the table), DEVIATION 4, WRONG 1. Statements changed: 5. Two results need proof repair (Ledger remarks written): P14.S2.R31h.L1, P14.S2.R31i.L3. One consistency edit outside a statement: five words in the proof of P14.S2.R31i ("with $p$ identically true ...").

Edited files recompile: `P14_S2_k_audit` 22 pages, `P14_S2_l_audit` 20 pages, `P14_S2_n_audit` 14 pages; each with 0 undefined control sequences and 0 multiply defined labels (undefined references to other files only). `P14_S2_m.tex` was not changed. Backups of the four files as found: `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_P14_h/*.orig.tex`.

## 1. Table

### P14_S2_k

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S2.R31d.L1 | `GlobalTheory.Mem.Top.Bl.StepW` (def), with `StepW.of_all/.trans/.and`, `Step.of_evLgG`, `evG_of_ev` | EXACT (stronger in (a)) | (a) is printed with the hypothesis `K_P^x(B,f)` available to the pointwise implication (`Step.of_all`); `StepW.of_all` does not offer it. (b), (c), (d) = `StepW.trans`, `StepW.and`, `Step.of_evLgG` with `evLgG_of_evLg`, `Step.of_evG` with `evG_of_ev` | none |
| P14.S2.R31d.L2 | `...R3.Rw.MultAt.twisted_local_multiplicity_eq` | EXACT (paper-level lemma) | not the statement of the root: it is the pointwise argument common to the proof bodies of `twisted_local_multiplicity_eq` (lines 22-36) and `multiplicative_closure_prime_mem_alt` (lines 19-39); hypotheses used there: `K.Over B.toPre`, `GrpTrue Z.N f`, `ExAt`, `Ok3 1`, the two `Ev` facts; conclusion `MultEq`. Ten published statements = `MemberHypotheses` m1..m14 | none |
| P14.S2.R31d.L3 | `...MultAt.twisted_local_multiplicity_eq` | EXACT | `AtDat fun ... z => MultEq z.R.toRealDat` = step from `Pinned`, for all `Z, hX, Wt, z` with `GrpTrue`, `GrpAt`, `ExAt`, `InGeo` | none |
| P14.S2.R31d | `GlobalTheory.T.compatibleSystem_member_rationalWeights` | EXACT | hypotheses (H1)..(H5), (RR) = the 11 non-trivial Lean hypotheses (`UnusedSlot72 := True` omitted, said in the Ledger); conclusions (1)..(5) = the five fields of `MultiplicityCoverHypotheses`; (2) has the 14 fields of `PublishedThetaConditionTheorems`; (3) = `HeckeLPartialContinuation`; (5) has the nine conditions of `multW` in Lean order | none |
| P14.S2.R31e.L1 | `...AtDatumEvaluation.atDat_holds_alt` | EXACT | `(hP) (hL) : AtDat fun .. z => MultEq -> RowTest -> Holds z.R z.F` | none |
| P14.S2.R31e.L2 | `GlobalTheory.T.w_of_weight_residue_char` | EXACT | `hP -> hL -> multW -> WeightCaseCondition`; nine conditions in Lean order | none |
| P14.S2.R31e.L3 | `GlobalTheory.T.lu_of_multiplicity_equal` | EXACT | `hP -> hL -> multL -> LowerUnitaryCaseCondition`; `HoldsL` = `Holds` minus the nine fields `rowTest, pos, posScal, levE, h2P, thmB, sumE, scalConj, dimParts` of `PrimRows3` (23 fields), as printed in the vocabulary remark | none |
| P14.S2.R31e | `GlobalTheory.T.compatibleSystem_weightOne_saturated` | EXACT | `HypAAlt` (21 fields) `-> MultiplicityCoverHypotheses -> ExistsUnlocalizedSaturatedState`; conclusion `exists P x, SatU P /\ IsEmpty x.o.N.nd.Loc /\ forall j v, x.o.eta j v = 0` at every start word | none |
| P14.S2.R31f | `GlobalTheory.T.member_multiplicatively_closed_alt` | EXACT | ten published statements, then `forall hL N S Gamma, MultiplicityCondition (parametersOfExtension N S Gamma)`; `MultiplicityCondition = EvP fun _ K => forall q : WPt p.s K, MultEq ...` | none |
| P14.S2.R31g | `GlobalTheory.T.w_of_weight_residue_char` | EXACT | (a) = that root; (b) = `fineAdelicDatum_extends_to_larger_field_of_hypotheses` (7 hypotheses) with conclusion `DatExt` (`Enl`, `HEq f' f`, `Pinned`, `HEq w'.px w.px`, `GrpTrue`, `GrpAt`, `Fine`, `HoldsL`; then `Z'` with `GrpTrue`, `GrpAt`, `VolTieG`; conclusion `Fine z' /\ Ext z z'` with twisted set `{v | resChar v in T'.pl}`). `hX'` of Lean is supplied by the column pin of the pinned `w'` | none |
| P14.S2.R31h.L1 | `GlobalTheory.HeightCounting.UpPin.steps_pin_alt` | DEVIATION | the root is a conjunction of four statements; the lemma printed the first three (the implications from the list forms to the plain forms) and not the fourth (level 3 for the list extension from ten statements) | fourth assertion added to the statement; Ledger remark `rem:P14.S2.R31h.L1.ledger` after the proof; needs proof repair |
| P14.S2.R31h.L2 | `...Up.IsotAtStates.isotInternal_at_states` | EXACT (stronger) | Lean takes the whole `MultiplicityCoverHypotheses`; printed with statement (4) (`multL`) only, which is all the Lean proof uses (`hH.multL`) | none |
| P14.S2.R31h.L3 | `GlobalTheory.HeightCounting.Up.sXd_all_alt` | EXACT | `ThetaDataExists hL = AllSt fun .. x => SecondIntermediateLevel hL x -> exists xd, XdAll xd`; `XdAll`: `xd0 i j b = univ` for `1 <= j <= m` | none |
| P14.S2.R31h | `GlobalTheory.T.all_stages_at_member_of_specializations_alt` | EXACT | 8 closed hypotheses, then `forall hL, ArchimedeanComparison' hL -> PointStatement hL ->` nine statements `/\ forall cDep,` four statements; each printed statement compared with its Lean definition (`SameGaloisLevelExists`, `SMt`, `RationalityStatementThirdPlaceSeries`, `CuspStatement'`, three `...IntermediateLevelExists`, `StrictHenselianAcyclicLevelNonempty`, `FinitenessStatement`, the three `...ExistList'`, `FinitenessListStatement`); the six level records as described | none |

### P14_S2_l

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S2.R31i.L1 | `...Bl.StepW.of_all` | EXACT (stronger in (a)) | as P14.S2.R31d.L1 (a), (c), (b) | none |
| P14.S2.R31i.L2 | `GlobalTheory.HeightCounting.Up.sFino_of_alt` | EXACT | `FinitenessListStatement hL cDep -> SpectralFiniteness hL cDep`; `Kept l.c.ch v.nch` printed as "nch keeps ch(l)", in the direction of (P6) | none |
| P14.S2.R31i.L3 | `GlobalTheory.HeightCounting.Up.pass_of` | DEVIATION | Lean has three properties `p, q, r`, a step hypothesis `hp` for `p`, and `p K B f T` as a hypothesis inside (ii); the lemma was printed for `p` identically true (the instance used by Lean in `secondNo_of_sMt_sRat_sCusp_sFinl`) | property `p`, hypothesis (o) and the clause `p(K,B,f,T)` in (ii) added; Ledger remark `rem:P14.S2.R31i.L3.ledger`; in the proof of P14.S2.R31i the words "with $p$ identically true (so that its hypothesis (o) holds trivially)" added; needs proof repair (pointer to P14.S2.R30.L1 (4) given) |
| P14.S2.R31i.L4 | `...Up.exists_pre_point_with_henselian_level` | DEVIATION | in the printed definition of a seed the component `all : XdAll xd` of `Seed` (fullness of the theta data) appeared as "theta data of D with all their conditions", which does not say fullness; the seed is a hypothesis of L5 (c) and L6, so the weaker reading would make those statements stronger than Lean | clause rewritten: "full theta data xd of D, that is ... (res:P14.S2.R31h.L3)"; the twist input is said to have the twist exponents of xd |
| P14.S2.R31i.L5 | `...R3.Rw.Second.exists_ext_twisted_places` | DEVIATION | (1) the term "Frobenius-picked lift" in (c) (`FrobPick` inside `TwFrom`) was defined nowhere in the paper; (2) the lemma assumed (T) and (S) for all nine items, whereas Lean assumes: (a) `GreenCuspidal` and `DatExt`; (b) nothing; (c) (T); (d) the five listed statements; (e) (T), discrete series; (f) (T), `PhtCmp`; (g) (T), (S); (h) cover, CW, HC modules, (T), (S); (i) nothing | definition of a Frobenius-picked lift added at the end of (c); lead sentence replaced by the list of hypotheses per item |
| P14.S2.R31i.L6 | `...Up.has3_of_carried_levelB2` | EXACT | all 12 hypotheses (`hP`, `Enl`, seed with `avD .. (avDesign ..) i subset A i`, `TwFrom`, `hW`, third intermediate level, `Carried`, `ListSt /\ SatU`, `ck`, `fin`) and the conclusion `Has3 (..GeometricNormExtension..)` | none |
| P14.S2.R31i | `GlobalTheory.T.sFino_and_secondNo_of_sFinl'` | EXACT | 9 closed hypotheses, `hL`, `SMt`, Rat, Cusp, `cDep`, `FinitenessListStatement`; conclusion `SpectralFiniteness /\ SecondNonvanishing`; `SecondNonvanishing` = `forall S Gamma, Pass KPx (IsBuiltE ..origin..) (fun .. => exists w, Start /\ Has3 ..geometric..)` | none (five words in the proof, see L3) |
| P14.S2.R31j | `...Bl.has3_neo_of_localLanglands_alt` | EXACT | (h1)..(h10) = `hB, hA, hMt, hRat, hCu, hB0, hB1, hB2, hC, hFin`; conclusion `forall S Gamma, StepW Start (Has3 ..origin..)` | none |
| P14.S2.R31k.L1 | `GlobalTheory.T.adelicRowsDivision_transport_spectralStage_lattices` | EXACT | (a) = that root (`RowsSame`, transported geometric half, `pkOf t' = (pkOf t).up Z S' N h`, `RXs`); (b) = `rows_pass_to_moved_divisionLatticesHeights` (adds `ObjT O t -> ObjT O' t'`) | none |
| P14.S2.R31k.L2 | `GlobalTheory.T.exists_kept_choice_upper_lattice_alt` | EXACT | five conjuncts in Lean order: `Kept nch nch'`; `S' = Z.S ->` transports; `NchT`; `GoodO`; transport of `normChoiceOfExtension hL (extensionWithLaw hL)` | none |
| P14.S2.R31k.L3 | `GlobalTheory.Mem.GridMove.listPin_rowsSame` | EXACT | (a) = that root (`b` arbitrary); (b) = `kept_trans`; (c) = `org_of_kept_alt` | none |
| P14.S2.R31k.L4 | `GlobalTheory.T.spectralStageData_transfer_lattices_heights` | EXACT | (a) = `SxMv`; (b) = `divisionGeometryScalars_transfer_setDivision` (`OAt (geoCl Gamma)`) | none |
| P14.S2.R31k | `GlobalTheory.T.lv3Mv_extensionWithOrigin_and_NEog` | EXACT | (a) = both `LevelThreeCondition`; (b) = `slot_mv_extension_with_origin_geo_cl` (`PositionMv` for `SExt.none`, `geoCl Gamma`); the printed movability agrees with `PositionMv` clause by clause | none |

### P14_S2_m

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S2.R31l.L1 | `GlobalTheory.TwInputs.TwistNormChoice` | EXACT | (a) = `NonzeroIndexPlace`; (b) = `ExportAt` with `goodTwistExistsAllCoprimePowers`, `SetHyp` (7 conjuncts, the first `True`), `TwIn.Ok`; (c) = `FieldOk` (6 fields, `ValLL0`, `RayIn`); (d1) = `RealSide` + the 13 identifications of `TwistedRealJoin`; (d2) = `SerSide` (all fields) + `S_eq`, `YS_eq`; (d3) = `GalSideAlt` + `cf_eq`, `lam_eq`, `C_eq`; (d4) = `field`; (d5) = `CGTrueT` (8 fields); (d6) = `base` with `BaseTup`. Preamble compared with the fields of `NTw` and `NChoice` | none |
| P14.S2.R31l.L2 | `GlobalTheory.T.thetaSeries_rationality_and_coefficientBound` | EXACT | 4 closed hypotheses, `FieldOk X`; (a) = `RatRow` (`nu != 0`), (b) = `XiBdd` (the two free arguments `M`, `a`) | none |
| P14.S2.R31l.L3 | `GlobalTheory.T.heckeOperator_preserves_supLattice_realSide` | EXACT | 4 closed hypotheses; conclusion `HkSupAt X.core X.R.toRealDat j` unfolded once | none |
| P14.S2.R31l.L4 | `UpperTheory.GalS.ghOf'_alt` | EXACT | `hL, hF, hG, hB, hGL, D, T, CGTrueT, LabTrue -> GalHodgeN D T`; (i) = `GalHodge0` with `IsAttachedAwayS` (bound `(Nw)^((r+3)/2)`, twist `s + (1-r)/2`) and `IsAttachedHodgeS.above` (de Rham at `Nc`, crystalline at unramified, potentially crystalline at `Nc`, as printed); (ii) = `WildOne`; (iii), (iv) as in Lean | none |
| P14.S2.R31l.L5 | `GlobalTheory.ExportClose0.exportAt_bundles_alt` | EXACT | 22 closed hypotheses = (e1)..(e20), rapid decay, Artin reciprocity; (1)..(5) = `FieldOk`, `GalHodgeN D G.wd`, `Conclusion5 D`, `NChTie D nch`, base tuples | none |
| P14.S2.R31l.L6 | `GlobalTheory.T.nonempty_twOf_of_extensionWithLaw` | EXACT (stronger) | Lean has the further hypothesis `MemberAtLayerPoint hL (...)`; its proof begins `intro hP hS hL _`, so the hypothesis is discarded; printed without it (said in `rem:P14.S2.R31l.unused`) | none |
| P14.S2.R31l | `GlobalTheory.T.automorphy_of_hypotheses_alt_alt` | EXACT (stronger) | 27 closed hypotheses = (E) (25), rapid decay, Artin reciprocity; (T), (S); `hL`; `MemberAtLayerPoint` omitted (passed only to L6, where it is discarded); `N, S, Gamma`, `hN`; conclusion `ExportF KPx (IsBuiltE ...)` | none |

### P14_S2_n

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S2.R31m.L1 | `GlobalTheory.Mem.Top.Bl.Pinned` (22 definitions) | WRONG | (e): the pack `pk(v)` was printed as "the pack of these five data" (twist index, side, Q, exponent, character). Lean `NChoicePack C w = twPack D (twI w) (sd w) (Q w) (k' w) (psi' w) = <twI w, Q w, k' w, psiAt (sd w) (psi' w)>`, a four-tuple in which the side enters only through the character. With the printed pack, clause (i) (`pk(conj v) = pk(v)` and `sd(conj v) = not sd(v)` for `conj v != v`) is contradictory at every twisted place that is not self-conjugate. (a) to (d) agree with `StepW`, `Start`, `GIs2`, `Lv2/Lv3/Lv4`, `Has3/Has4`, `pinAnd`, `AmbEx`, `DivEx`, `ThEx`, `Pass` | pack written out as `(ti(v), Q(v), k'(v), psi'(v)^(sd(v)))`, with the meaning of `psi^(s)` and the sentence that the side is not a component |
| P14.S2.R31m.L2 | `...Bl.StepW.of_all` | EXACT (stronger in (a)) | (a) as P14.S2.R31d.L1 (a); (b) = `Step.of_evG`; (c) = `StepW.trans` | none |
| P14.S2.R31m.L3 | `...SRe.UpS.satOfDiscreteSeries` | EXACT | (I1) = `SatNew` (7 hypotheses, `GapHyp`: `1801 <= r`, `16 r^19 <= b_{j+1} - b_j`); (I2) = `RealOf`; (I3) = `PackEx`; (I4) = `volumes_eq_masses_of_unfold` applied to `volumeRatio`; (I5) = `goodIdempotent_real_of_harishChandra_series`; hypotheses (a6), (a10), (a11), (a12), (a13), (a14), (a16), (a17) as used by the five roots | none |
| P14.S2.R31m.L4 | `GlobalTheory.T.has4_of_has3_of_lv3Mv` | EXACT (stronger) | Lean has a ninth closed hypothesis `SiegelMassRatioCM`, bound to `_` in `has4_of_has3_of_sExt_none`; printed without it; `p.S = SExt.none`, `LevelThreeCondition p.s`, conclusion `StepW (pinAnd (Has3 p.s)) (Has4 p.s)` | none |
| P14.S2.R31m.L5 | `GlobalTheory.AmbCrd.ambEx_of_rx` | EXACT | `forall S, S.Rx = RX -> AmbEx S` | none |
| P14.S2.R31m.L6 | `...Closing.divEx_geoCl` | EXACT (stronger) | Lean carries (a1), (a2), (a3); `divEx_of_ox` is `fun _ _ _ S hOx => divEx_prov S hOx`, so they are discarded; printed without them | none |
| P14.S2.R31m.L7 | `GlobalTheory.T.exists_thetaData_trueRowsColumns_allCompatible` | EXACT (stronger) | Lean carries (a7), (a5) as third and fourth hypotheses; `thEx_main` begins `intro hW hR _ _`; printed without them. The slot hypothesis = `not Used0 mu -> j < m -> io mu j = 0` with `Used0 mu := mu = mu0 \/ exists w, mu = muAt w`; (b) = `io_zero` | none |
| P14.S2.R31m.L8 | `...Closing.goodE_of_builtE_alt` | EXACT | `hN`, then `BuiltE (..Ng..) -> GoodE (..N..) /\ TwAllAt (w.D Z) c.O.nch c.O.xd` | none |
| P14.S2.R31m | `...Closing.memberE_closing_alt_alt` | EXACT | 19 closed hypotheses = (a1), (a2), (a3), (a5)..(a8), (a10)..(a14), (a16)..(a21) (rapid decay twice in Lean); (1)..(5) and the conclusion `MemberE` as in Lean; (ii) is the combination with P14.S2.R31l made in `exists_baseLattice_of_pair_alt` (first conjunct) | none |

## 2. Details for DEVIATION and WRONG

### P14.S2.R31m.L1 (e) (WRONG)

Lean (`Formalism/SharpRestriction/LevelLetterCocycles/TwGood.lean`, lines 200-214):

```
abbrev TwPack (D : D7) : Type := Σ (i : D.ntw.Tw) (Q : Finset (PlE D.host)) (k' : ℕ), D.ntw.RCG i Q →* (D.ntw.Ok i k')ˣ
def twPack (D : D7) (i) (b : Bool) (Q) (k') (ψ) : TwPack D := ⟨i, Q, k', BlochKatoReduction.Gen.psiAt b ψ⟩
def NChoicePack (C : NChoice D) (w) : TwPack D := twPack D (C.twI w) (C.sd w) (C.Q w) (C.k' w) (C.psi' w)
def TwConjAt (D : D7) (C : NChoice D) : Prop := ∀ w, muAt w ≠ mu0 →
    NChoicePack C (conj w) = NChoicePack C w ∧ (conj w ≠ w → C.sd (conj w) = !C.sd w)
```

with `psiAt b ψ = if b then ψ else ψ⁻¹` (`BlochKatoPhases.lean:87`). So the pack is `(i, Q, k', psi^{±1})`; the side is not a component. The printed text made the side a component of the pack, and then clause (i) of "all twists good" requires `sd(conj v) = sd(v)` and `sd(conj v) = not sd(v)` at once. The definition as printed was therefore unsatisfiable whenever a twisted place differs from its conjugate, and the conclusion "all twists are good" of P14.S2.R31m.L8 (used in P14.S2.R31m) could not hold at such a place. P3.S4.R09a (T1) states the same condition correctly; the corrected text refers to it. The proof of P14.S2.R31m.L8 (which quotes `pk(conj v) = pk(v)` from the choice conditions, Lean `ch.conj`, `ch.sd_conj`) is unaffected.

### P14.S2.R31h.L1 (DEVIATION)

Lean (`StepsPin.lean:18-20`): `steps_pin_alt : ∀ hL cDep, (SettingsFormsExistList' hL cDep → FirstIntermediateLevelExists hL) ∧ (SeriesExistList' hL cDep → SecondIntermediateLevelExists hL) ∧ (ModuliPointsExistList' hL cDep → ThirdIntermediateLevelExists hL) ∧ (StepW Start HasBare → SameGaloisLevelExists hL → SMt → RationalityStatementThirdPlaceSeries hL → CuspStatement' hL → SettingsFormsExistList' hL cDep → SeriesExistList' hL cDep → ModuliPointsExistList' hL cDep → StrictHenselianAcyclicLevelNonempty hL → FinitenessListStatement hL cDep → ∀ S Γ, StepW Start (Has3 (parametersOfExtension (extensionWithList hL cDep) S Γ).s))`, with `HasBare := fun K _ _ _ w => ∃ P x, IsEmpty x.o.N.nd.Loc ∧ ∀ j v, x.o.η j v = 0`.

The lemma printed the first three conjuncts exactly. The fourth is now printed as a second assertion (ten hypotheses, conclusion: at every start word a completion with a level-3 datum for `S(R^x, N^list_c, E, Gamma)`). The only user of `steps_pin_alt` in the cone is `all_stages_of_specializations_alt`, which uses conjuncts 1 to 3 (with `cDep = 0`); the fourth conjunct is not used. The printed proof covers the three implications; the Ledger remark describes the chain of the Lean proof (lines 32-46), which is that of P14.S2.R31j without saturation.

### P14.S2.R31i.L3 (DEVIATION)

Lean (`FiniteLevelAndSecond.lean:34-42`): `pass_of {Q} {p q r : AtP} (hp : Step KPx (fun _ _ _ _ => True) p) (hq : Step KPx (fun _ _ _ _ => True) q) (h : EvG fun K => ∀ B f T, K.Over B.toPre → KPx B f → T = TwDat.untw B T.pl → p K B f T → ∀ C W V S N G c, Q .. c → ExportAt .. → ∀ A S₂, .. → ∃ B' f' T', Enl B B' ∧ HEq f' f ∧ T'.pl = T.pl ∧ T'.Avoids A ∧ .. ∧ KPx B' f' ∧ (q K B' f' T' → r K B' f' T')) : Pass KPx Q r`.

The lemma was printed without `p` (that is, for `p` identically true). This is the instance in which Lean applies it (`secondNo_of_sMt_sRat_sCusp_sFinl`: `pass_of (p := fun _ _ _ _ => True) ...`), so the use in P14.S2.R31i was correct, but the statement was a special case of its root. In the Lean proof `p K B f T` is obtained from `hp`, `KPx B f` and `c.forced` (forcedness is a field of `V4.Core`; in the paper a clause of cores, P14.S2.R30ab (d)). The general form is already in the paper as P14.S2.R30.L1 (4) (file `P14_S2_h.tex`), with proof; the Ledger remark points to it.

### P14.S2.R31i.L4 (DEVIATION)

Lean (`ExistsUnlocalizedSaturatedState.lean:64-80`): `structure Seed (D) (A) where s; reads; conj; same; xd : ThData D; all : XdAll xd; N0; S; Q; k; ψ; good; sep`, with `XdAll xd := ∀ i j b, 1 ≤ j → j ≤ D.R.m → xd.xd0 i j b = Set.univ` and `good` formed with the twist input `⟨twEOf xd, N0, S⟩`. `ThData` itself has one condition (`thetaBase_invariant_action`), so "theta data with all their conditions" reads as plain theta data and loses `all`. The seed is an input of P14.S2.R31i.L5 (c) (`exists_twisted_cohomology_class_lift_alt`) and of P14.S2.R31i.L6 (`has3_of_carried_levelB2`, where `goodO_of_alt_alt` uses it), so the weaker reading would have made those two statements stronger than what Lean proves. All other components of the printed seed agree with the fields (`reads`, `conj`, `same` for twisted places over one place, `good` for all `a` prime to `l`, `sep`).

### P14.S2.R31i.L5 (DEVIATION)

(1) Lean (`ExistsUnlocalizedSaturatedState.lean:89-98`, `NotMemSqOfRamificationIdx.lean:137-171`): `TwFrom X σ h T'` has, at a place `v'` whose contraction is twisted, `HEq (T'.Q v') (σ.Q i) ∧ T'.k v' = σ.k i ∧ ∃ (ι : RootIso X.toD7 i (σ.k i)) (χ), FrobPick i _ _ (σ.ψ i) ι χ ∧ HEq (T'.psi v') χ`, where `RootIso D i k := rootsOfUnity (l i ^ k) (Ok i k) ≃* rootsOfUnity (l i ^ k) ℂ` and `FrobPick i Q k ψ ι χ := ∀ v ∉ Q, ∀ A', IsPlaceOver A' v → ∀ σ, IsFrob A' (normV v) σ → ∃ u : rootsOfUnity (l i ^ k) (Ok i k), (u : (Ok i k)ˣ) = ψ (art i Q σ) ∧ χ.val v = (ι u)⁻¹`. The words "Frobenius-picked lift" occurred once in the whole paper, in this statement, without definition. The definition now printed is the transcription of `FrobPick`; `χ.val v` is the value at a uniformiser, and `χ = psi_{T'}(v')` is unramified outside `Q_{T'}(v') = Q(i)` by clause `ram` of `IsPsi` ((T1) of P14.S2.R30ab (c)), so no junk value is involved.

(2) Hypotheses. Lean: (a) `exists_ext_twisted_places : GreenCuspidal → DatExt → ...`; (b) `extend_pinned : EvG ...` (no hypothesis); (c) `exists_twisted_cohomology_class_lift_alt : PublishedInputsThirdLayerAlt → ...`; (d) `constructionStartingChoices_of_fine_adelicData : WeilRepresentationUnitaryPair → DiscreteSeriesExists → HarishChandraFinite → CuspRapidDecay → WeightCaseCondition → ...`; (e) `bareK_of_discreteSeriesExists : PublishedInputsThirdLayerAlt → DiscreteSeriesExists → BareK`; (f) `stageAExists_of_inputs_phtCmp : PublishedInputsThirdLayerAlt → PhtCmp → ∀ hL, FirstStageExists hL`; (g) `moveToBase_of_inputs_serN : PublishedInputsThirdLayerAlt → SerN → ∀ hL, MoveToBase hL`; (h) `stageCExists_of_casselmanWallach : DiscreteSeriesCover → CasselmanWallach → HarishChandraModules → PublishedInputsThirdLayerAlt → SerN → ∀ hL, ThirdStageExists hL`; (i) second conjunct of `standardReading_transport_and_extension_trans` (no hypothesis). The printed lemma assumed (T) and (S) for all items, which is weaker than Lean for (a), (b), (d), (e), (f), (i). The item statements themselves agree with the Lean conclusions (checked for all nine, including `T'.pl = T.pl` and the three `W_1` clauses in (a), the four `HEq` clauses in (b) and (g), `SameGal` in (e), (f), `Carried` and `∀ cDep, ListSt cDep x → ListSt cDep x''` in (g), `c.ch.twI = s` in (h)).

Remark on (c): Lean has `pl : Finset ℕ`; the paper says "a finite set of primes". This follows the paper's definition of twist data (P14.S2.R30ab (c): `pl(T)` a finite set of primes; Lean `TwDat.pl : Finset ℕ`), which belongs to another batch; left as it is.

## 3. NOT CHECKED

- The correspondence of the lists (T), (S), (e1) to (e25) of P14.S2.R05 and of the statements cited from P14.S2.R05g, R05h, R05i with the Lean names (`PublishedInputsThirdLayerAlt`, `SerN`, `EllipticHypothesis`, `ArchimedeanComparison'`, `PointStatement`, `PhtCmp`) was checked only by number of items and by the order of the Lean hypotheses, not against the printed lists of those results (other files). The numbering (a1) to (a23) of P14.S2.R31c was compared with `HypAAlt` and agrees.
- Vocabulary remark `rem:P14.S2.R31d.vocab`: checked against `GrpTrue/TypesTrue`, `GrpAt`, `CoreP`, `GIs2`, `Dat.W1`, `Fine`, `DatGood`, `Supp`, `Coh`, `Start`, `Pre2`, `St`, `RowPk.Over`, `Fits`, `Moved`, `SatU`, `OverOne`, `Holds`, `HoldsL`, `PrimRows3`, `UnusedChoiceStatements`, `BkLaw`. NOT CHECKED: the description of the realisation datum (`Dat`) beyond its field list (the CM conditions `B.fields.Ok`, `Pins`, `LevOf`), `DV.KapDef` (condition (kappa)), `Dat.Std`, `RowPk`, `ReadPk` and "rational reading without congruence", `Side0`, `DivIs`, `CenIs`.
- Conventions (P1) to (P8) of file l: checked against `Pass`, `ColPin`, `OverOne`, `Lv2/Lv3`, `OriginData`, `Kept`, `SameGalois`, `SameGal`, `Carried` (first level), `avD/avDesign/avPrimesDesign`, `ListPin`, `QOf`, `GoodO`. NOT CHECKED: `SameExport`, `ChiGrid.GridData`, `FieldHas`, `IsLamTieFull`, the definition of `plUnder` and the claims of (P8) about contractions.
- P14.S2.R31g (b): of the 32 fields of `Ext` the first 26 and `W1` were read; the last lines of the record (`jL`) were seen only partly.
- P14.S2.R31l.L1: the internal notions of the records named in (d1) to (d3) (`Char3`, `ExportTie`, `OffRange`, `WDTie`, `CharSide`, `IsGaloisTriple`, `LamDat`, `GoodAll`, `GoodTw`, `goodS`, `SelfDual`, `NoJump`, `SOk`) and the expansion datum `D.nexp` were not unfolded; the statement names them at field level, as its Ledger says.
- P14.S2.R31l.L3: `IsHkData`, `HeckeJ.IsHkJ`, `OffChar`, `Keeps` not unfolded (the wording of the statement was compared with the shape of `HkSupAt` only).
- P14.S2.R31m.L1 (b): that `Delv K.s K.cD` is `ceil(x^{c_D})` and that `Vol.trueDsig` is the printed true formal-degree factor were not checked.
- P14.S2.R31m.L3: `RowHyp` (seven clauses), `SNew`, `SameL`, `SAtL`, `LocTied`, `VolumeEqMass₂`, `ESerTie` beyond its definition were not unfolded.
- P14.S2.R31d (3): `heckeL T chi`, `zetaOff T` were read (`eulerProd T ...`); the definition of `eulerProd` was not opened.
