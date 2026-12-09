# Statement audit, batch P14_g

Files audited: `E:/Riemann Hypothesis/paper/tex/sections/P14_S2_g.tex` (12 results), `P14_S2_h.tex` (7), `P14_S2_i.tex` (10, plus two Ledger remarks carrying a `res:` label, read in part, not audited as statements), `P14_S2_j.tex` (11). Total 40 numbered results.

Source of truth: `E:/Riemann Hypothesis/lean-archive/lean/src` (read-only), through `rhq.py sig/src` and `rhx.py find`.

Totals: EXACT 33 (6 of them in a stronger or more general form which the printed proof covers: R23.L3, R23.L4, R23.L7, R30.L1, R34.L6, R34), DEVIATION 1 (corrected), WRONG 0, NOT CHECKED in part or in whole 6 (R30.L2, R30.L3, R30d, R31, R31a, R31b; the part compared with Lean agrees in all six; see the table and section 4). Statements changed: 1 (`res:P14.S2.R23.L1`), plus one clarifying sentence in the notation paragraph of `P14_S2_g.tex` and one sentence in `rem:P14.S2.R23.L1.conv`. No proof is made incomplete by the correction; no Ledger remark was needed.

Only `P14_S2_g.tex` was edited. It recompiles: `P14_S2_g_audit`, 19 pages, 0 undefined control sequences, 0 multiply defined labels (57 undefined references to other files). Copies of the four files as found: `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_P14_g/P14_S2_{g,h,i,j}.orig.tex`.

Depth of the audit. Every first Lean root was read (`sig`/`src`), and the definitions and structures it uses were unfolded one to three levels, as listed in the evidence. The units of this batch are mostly large definitional units whose printed statements declare, in their own Ledger remarks, component records that are not unfolded; those records were not unfolded here either and are not counted against the verdicts. Everything that was not compared is listed in section 4.

## 1. The editors' note on `res:P14.S2.R30a` (c)

Checked against `GlobalTheory.EX.Pt.Same` (`DisjointExceptional.lean:38-49`):

```
p.D.R = p'.D.R ∧ p.D.host.TT.image A.val = p'.D.host.TT.image A.val ∧ p.D.host.T2 = p'.D.host.T2 ∧ q ∧ d ∧ g ∧ pde ∧ pde' ∧ etaSz ∧ Sc ∧ (∀ l, hP labels) ∧ (bs labels) ∧ (off j (false,t)) ∧ kapI ∧ ep ∧ (aT, bT at equal labels) ∧ QS ∧ artNum ∧ rdE
```

and `Host.T2 : Finset ℕ` (`Formalism/LocalRingCardinality/DataHost.lean`, next to `second_set_range : ∀ s ∈ T2, 4 * Lw * s < R.n0`, `second_set_no_relation`). So the Lean shares the second set `S_2`, an object that does not involve the base class `u0 : R.A` of the host. The report is right about the Lean. The file as found (modified 22 Nov 23:45) already prints this: "the second sets of the hosts are equal, `S_2 = \tilde S_2` (...; the thick sets `{z a_0+v_0 : z ∈ S_2}` themselves are not compared, since the base classes may differ)". The other eighteen conjuncts of `Pt.Same` were compared one by one with the printed clause and agree (order of the conjuncts differs, nothing else). The same point occurs in `res:P14.S2.R30da` (b) (`Pt.From`: `p.D.host.T2 = H.T2`) and is printed correctly there too. Consistency check: a kit (`EX.Kit.cover`) requires every label `u0 < n` to occur as base class of some point of the kit, while all its points are alike; equality of thick sets would be contradictory with that, equality of `S_2` is not. No change made.

## 2. Table

### P14_S2_g

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S2.R23.L1 | `Formalism.L2.Forms.Forms0` | DEVIATION | (b) transports, (c) level match, (d) dictionary agree field by field with `ColDict.Transport`, `LevelMatch`, `colDictL`, `ColDictInto/Bij/Isom` (inner product of `ColT` is `inner (sh T') (sh T)`, as printed). In (a) the definition of a tied system omitted conditions of the Lean structures without saying so: `ClsTied.y_lat`; `ValTied.de`, `rat`, `lat`, `dil`, `dilT`; the field `Forms0.atT : AtTTied`. A weaker definition makes R23 (which quantifies over tied systems) say more than Lean proves | (a2): the lattice condition `y_c Λ̂_b = Λ̂_c` added; (a4): the datum at `T_u` and the five ties of `e_Y` added at one level; sentence added to `rem:P14.S2.R23.L1.conv` |
| P14.S2.R23.L2 | `GlobalTheory.St.WittT.wittExists` | EXACT | (o) is `WittExists D` for the declared class of settings (canonical instance, identity identification; Lean: every `HidaSetting D`). (i) to (v) are other roots or proved in the text | notation paragraph: one sentence stating what the formalization covers |
| P14.S2.R23.L3 | `GlobalTheory.St.cols_sharp_abstract` | EXACT (stronger, proved) | Lean: (b), injectivity, (c) existence; printed adds the formula (a), conjugate-linearity, uniqueness in (c), and (d) in abstract form (`sharp_bij_of_neat` is for the setting) | none |
| P14.S2.R23.L4 | `GlobalTheory.ClassDict.classReps_dictionary` | EXACT (more general, proved) | Lean: `S.U` of a `StepLevel`; printed: any subgroup `U` | none |
| P14.S2.R23.L5 | `GlobalTheory.columnLevel_stabTriv` | EXACT | `StabTriv (iotaF X u) (Ku X u hK)` | none |
| P14.S2.R23.L6 | `GlobalTheory.T.exists_equivariant_unitary_coefficientMap_onto` | EXACT | (a) is the root (`JOK` and onto `ValC`); (b) is another root | none |
| P14.S2.R23.L7 | `GlobalTheory.St.colDictCore_holds` | EXACT (stronger, proved) | `ColDictCore` has `StabTriv` as a hypothesis of all four conclusions; printed needs it only in (d), as do the Lean sub-lemmas used in its proof | none |
| P14.S2.R23.L8 | `GlobalTheory.St.SpectralData.exists_transport` | EXACT | Lean hypothesis `∃ ιA, IsAdeleIso X ιA` is automatic in the declared class (identity) | none |
| P14.S2.R23.L9 | `GlobalTheory.St.SpectralData.exists_setting` | EXACT | conclusion list `X.B.I = instOf D ∧ HEq ιE ∧ MeasTie ∧ IsCharAF ∧ IsStdChar ∧ MeasCompatψ ∧ ∀ w LocCompatX ∧ ∀ hK u ∃ Tr LevelMatch` | none |
| P14.S2.R23.L10 | `GlobalTheory.fullExists_of_locTied` | EXACT | `LocTied D → Nonempty (Full X)`; (K) is the field `hK` of `Full` | none |
| P14.S2.R23.L11 | `GlobalTheory.FinitenessBundle.finX_of_decay` | EXACT | `RowsFinDim → WuDecay X → Integrable X.ph muInf → FinX Y`; the ten fields of `FinX` are (i) to (vi) | none |
| P14.S2.R23 | `UpperTheory.Lit.exists_spectralData_gap_alt` | EXACT | hypotheses (SW), (RF), `GapHyp` (`1801 ≤ r`, `16 r^19 ≤ b_{j+1}-b_j`), `LocTied` (`LocIso` to `locC`); conclusions (a) to (g) in the Lean order | none (changes through L1 only) |

### P14_S2_h

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S2.R28.L1 | `GlobalTheory.T.thetaSeries_rationality_and_coefficientBound` | EXACT | 4 hypotheses, `FieldOk` (6 fields = F1 to F6), `NonzeroIndexPlace`, `XiBdd` (quantifier order `∀ datum ∃ c ∀ Q M a x`) agree | none |
| P14.S2.R28.L2 | `GlobalTheory.T.heckeOperator_preserves_supLattice_realSide` | EXACT | `HkSupAt` and the 7 fields of `Keeps` (sup, rho, eOp, typeP, good, overK, overL), `OffChar`, `LiesOver` agree | none |
| P14.S2.R28 | `GlobalTheory.ExportClose0.exportAt_bundles_alt` | EXACT | 22 classical hypotheses (20 + rapid decay + Artin), (i) to (v), `ExportAt` = (G1), (G2), `BaseTup` | none |
| P14.S2.R30.L1 | `GlobalTheory.Mem.Top.GroupRetwisting.Step` | EXACT (more general, proved) | `Step`, `Pass`, `Step.of_all` agree; (4) is `pass_of`, which Lean states for `KPx` only, printed for any base property with a complete proof | none |
| P14.S2.R30.L2 | `GlobalTheory.Mem.R3.Rw.datExt0_of_hypotheses` | EXACT for (S0); (S1) to (S6) NOT CHECKED | (S0): 7 hypotheses and `DatExt0`, `Enl0` agree | none |
| P14.S2.R30.L3 | `GlobalTheory.HeightCounting.Up.exists_of_position` | EXACT for (a); (b) to (d) NOT CHECKED | (a) agrees | none |
| P14.S2.R30 | `GlobalTheory.HeightCounting.Up.secondNo_of_sMt_sRat_sCusp_sFinl` | EXACT | 9 + 4 hypotheses and `SecondNonvanishing` (`Pass KPx (IsBuiltE ...origin) (∃ w, Start ∧ Has3 ...geometric)`) agree; (a) is `DatExt0` | none |

### P14_S2_i

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S2.R30a | `GlobalTheory.EX.Pt` | EXACT | `Pt`, `TiesAt` (P1 to P5), `ExtraAt` (P6), `Pt.Has`, `classOf`, `Pt.Same` (section 1), `Kit`, `HostArith`, `Scales`, `Scales.Mem`, `HostExW`, `FReq.*` agree | none |
| P14.S2.R30b | `GlobalTheory.Fc.Par` | EXACT | `Par.Pos`, `Par.Of`, `ParEv`, `EvP`, `Ev`, `EvG`/`EvGd`, `Link`, `BdT`, `BdP`, `LkT`, `Built` agree, quantifier orders included | none |
| P14.S2.R30c | `GlobalTheory.Fc.RawSel` | EXACT | `ExB`, `RowE`, `cls7`/`DC.cls`/`withDuty`/`withObj`/`withQD`/`QD`, `PageFix`, `PageWin`, `WallPt`/`admW`/`winA`/`winB`, `BoxesW`, `QDRowsW`, `clsP`, `IsSel`, `Row`, `Row0`, `AtAll`, `QOf`, `cls`, `large₂`, `Has₂`, `EvLg`, `EvLgG`, `LargeBaseCondition`, `RowL`, `ExBL` agree | none |
| P14.S2.R30d | `GlobalTheory.Fc.ParEv.and` | EXACT for (1) to (6); (7), (8) NOT CHECKED | twelve signatures compared (`ParEv.and/choose`, `EvP.mono/of_evGd/of_ev`, `evGd_of_ev`, `RowE.imp/row`, `Row.imp/of_sel/map/elim`) | none |
| P14.S2.R30aa | `GlobalTheory.Mem.Top.Ctx` | EXACT | `PreCh`, `LevCh`, `ChOK` (K1 to K11), `ChGood`, `GamS`, `leastOff`, `rPrH`, `q0H`, `duP`, `DsP`, `WinOK`, `Delv`, `dlogH`, `Ctx.Good` agree, constants and index shifts included | none |
| P14.S2.R30ab | `GlobalTheory.Mem.Pre` | EXACT | `Pre`, `Base`, `Enl`, `Ctx.Over`, `TwDat` (T1 to T5), `IsPsi`, `IsTwist`, `offSet`, `xiTw`, `set`, `Avoids`, `untw`, `Forced`, `V4.Core` (C1 to C13), `MuIsW` agree at the level printed | none |
| P14.S2.R30ac | `GlobalTheory.EX.CanonInst` | EXACT | `WtEq`, `TamePt`, `MinkPt`/`DGamChoice_at`/`MinkMult`, `TWAt`, `TwAllAt`/`GoodAllAt`, `GlobalTwistingFacts`, `RecOK` (9 fields), `LedOK`, `TupUsedAt`, `MtStableAt` agree | none |
| P14.S2.R30ad | `GlobalTheory.Fc.BPt` | EXACT | 16 fields of `BPt`, `BPt.D`, `BPt.O`, `BPt.Is` | none |
| P14.S2.R30ba | `GlobalTheory.Fc.BundleCondition` | EXACT | 7 fields; (B5) is `DH` unfolded | none |
| P14.S2.R30da | `GlobalTheory.Fc.RecExP` | EXACT | `RecExP`, `OB.Over`, `ObjCP`, `Pt.From` agree | none |

### P14_S2_j

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S2.R34.L1 | `GlobalTheory.Mem.Top.Bl.witMv_of_positionMv` | EXACT | `PositionMv`, `WitMv` | none |
| P14.S2.R34.L2 | `GlobalTheory.Mem.Top.Bl.witExE_of_witMv` | EXACT | `WitMv → WitExE` | none |
| P14.S2.R34.L3 | `GlobalTheory.Mem.Top.Bl.ze_u_prm_of_extension_with_law` | EXACT | 5 hypotheses, `ZeU`, `ZetaCompatible` | none |
| P14.S2.R34.L4 | `GlobalTheory.T.exists_reciprocity_record_compatible` | EXACT | 3 hypotheses, `LevelTied`, `ZetaCompatible`, `EntC`, `RecordCompatibleExtended` | none |
| P14.S2.R34.L5 | `GlobalTheory.Mem.R3.SelAll.bwit_exists_alt` | EXACT | 10 hypotheses (no Weber, as in Lean), `MultEq`, conclusion under `EvP` | none |
| P14.S2.R34.L6 | `GlobalTheory.Mem.Top.Bl.exBL_isLinked_alt` | EXACT (stronger, proved) | Lean concludes `ExBL` (some slot `R`); printed gives `R = true`, which is the witness of the Lean proof | none |
| P14.S2.R34 | `GlobalTheory.Mem.Top.Bl.exBL_isLinked_prmR_alt` | EXACT (stronger, as L6) | 11 hypotheses, (i) to (iii), `ExBL` | none |
| P14.S2.R31 | `GlobalTheory.T.large_unramified_exponent_bundles_exist_alt` | conclusion EXACT; hypothesis list (P) NOT CHECKED field by field | conclusion `SiegelMassRatioCM ∧ MemberE ∧ ExBL` and the parameters `(c_dep, A)`, `EvLgG A` agree | none |
| P14.S2.R31a | `GlobalTheory.Mem.Top.Bl.MemberE` | EXACT for (b) to (g); (a), (h) NOT CHECKED | `BaseCond`, `FirstG`, `ExportF`, `SecondG`, `HasCore`, `ExportAt` agree | none |
| P14.S2.R31b | `GlobalTheory.Mem.Top.Bl.Parameters` | NOT CHECKED | only the shape of `Slots` (4 positions) and `Parameters` (`R, N, S, Γ`), `parametersOfExtension` compared | none |
| P14.S2.R31c | `GlobalTheory.T.compatibleSystem_member_hypotheses` | EXACT | 11 hypotheses and the 21 fields of `HypAAlt` in order; (a19), (a20), (a21) compared with the Lean text | none |

## 3. Details: the DEVIATION

### P14.S2.R23.L1 (a), tied systems of forms at level zero

Lean (`Formalism.L2.Forms.Forms0`, `DownNaturalLevelZero.lean:12-31`):

```
structure Forms0 (D : D7) (u : D.what₂.Word) where
  atT : AtTTied u
  cls0 : ClsTied u 0 _
  val0 : ValTied u atT.eV 0 _ cls0
  gl ; gl_K ; glev0 ; lv0 ; fMe0 ; fv0 ; up_natural_level_zero ; down_natural_level_zero ; norm0 ; bw0
```

`ClsTied` (`TiedStep.lean:70-90`) has, besides `lev`, `y`, `y_bij`, `stabI`, `stabI_inj`, `stabI_range` (printed in (a1), (a2)), the field

```
y_lat : ∀ c x, x ∈ latS .. (clsCrd D u i hi c) ↔ ((y c).1⁻¹).1 *ᵥ x ∈ latS .. lev.Lb
```

`ValTied` (`TiedStep.lean:93-130`) has, besides `eY`, `Fi`, `ipV` (printed in (a3)), the fields `de` (a matrix `C` with `C* C = gramN`, the self-dual lattice and the determinants `C.de i z τ = embT τ C.det * ((eY z).1 τ).det`), `rat` (rational forms = forms with `RatSpan` values at every class), `lat` (the lattice of forms through `IntSpan D w` and local bases `B` of the dual sets, with `fnOf _ _ (atInf embT B⁻¹)`), `dil` and `dilT` (dilations and right translation by `IsDia` elements). `AtTTied` (`PrkSmul.lean:25-50`) starts with `eV`, `piU`, `piU_K`, `piU_norm`, `piU_cong`, `res`, `res_surj`.

Printed before the audit: (a2) had no lattice condition; (a3) had `eY`, `Fi`, `ipV` only; (a4) listed `gl`, `glev0`, `lv0`, `fMe0`, `fv0`, the two naturalities, `norm0`, `bw0`. The Ledger remark of the section said that further conditions exist, but the definition itself read as complete ("consists of the following data, subject to the stated conditions"). Since `res:P14.S2.R23`, `L8` and `L9` take arbitrary tied systems as input, the printed theorem was formally stronger than the Lean theorem.

Changed: (a2) now carries `y_c Λ̂_b = Λ̂_c` (with the equivalent membership form of Lean); (a4) now lists the datum at `T_u` and the determinant, rationality, integrality and two dilation ties, each at one level, and says that all of them are conditions of a tied system; `rem:P14.S2.R23.L1.conv` names the Lean fields and says that `clsCrd` and these ties are not unfolded. The proofs of L2 to L7 use only (a2), (a3) as before and are unaffected; L8, L9 are assembly proofs.

### Declared restriction in `P14_S2_g.tex` (not counted as a deviation)

`Formalism.L2.SG.HidaSetting.HidaSetting D` has fields `B : RowsAut`, `ιE : B.I.E ≃+* D.host.E` with ties (`ιE_conj`, `ιE_F`, `J_eq`, `L_eq`, `φ_eq`, ...); the Lean lemmas behind L2, L5, L6, L7, L8, L10, L11 are stated for every such `X` (and `exists_transport` has the hypothesis `∃ ιA, IsAdeleIso X ιA`, with `ιA : X.B.I.E ⊗ Af ≃+* D.host.E ⊗ Af`). The section restricts, in its notation paragraph, to settings with the canonical instance and `ιE = id`, which is what `exists_setting` produces (`X.B.I = instOf D ∧ ∀ x, HEq (X.ιE x) x`) and what R23 (a) asserts. The printed lemmas are therefore the Lean lemmas for a declared subclass. A sentence saying so was added to the notation paragraph. If a later section applies one of these lemmas to a setting with another instance, the general form has to be stated there.

## 4. NOT CHECKED

- P14.S2.R30.L2, (S1) to (S6): the roots `exists_ext_twisted_places`, `constructionStartingChoices_of_fine_adelicData`, `bareK_of_discreteSeriesExists`, `stageAExists_of_inputs_phtCmp`, `moveToBase_of_inputs_serN`, `stageCExists_of_casselmanWallach` were not compared with the printed clauses (their hypothesis lists as used in the proof of R30 do agree with the call sites in `secondNo_of_sMt_sRat_sCusp_sFinl`, lines 77-79).
- P14.S2.R30.L3 (b), (c), (d): `exists_pre_point_with_henselian_level`, `exists_twisted_cohomology_class_lift_alt`, `has3_of_carried_levelB2` not compared.
- P14.S2.R30d (7) evaluation on working classes and (8) large-base conditions with (X1) to (X3): not compared.
- P14.S2.R31, hypothesis list (P): `GlobalTheory.Fc.S0.UnitaryGroupThirdPlaceHypotheses` has about 61 fields; the printed list names about 30 statements and "(N1) to (N5) and (X) of P14.S2.R05". The correspondence was not checked field by field (R05 is in another batch). `S0.RowRat` against (RR) not unfolded.
- P14.S2.R31a (a) (field datum, `KPx`) and (h) (variants at all contexts): not compared.
- P14.S2.R31b: not compared beyond the shape of `Slots` and `Parameters`.
- Sub-notions not unfolded inside results judged EXACT: in R23, `AdBridgeIso`, `IsPureFin`, `LocTieW`, the tuple `tupH (frameOf X u)`; in R28.L1, the 25 fields of `RealSide` and of `SerSide`, `ValLL0`, `RayIn`, `RatRow` (`IsNorm`, `Rat`, `realRd`); in R28.L2, `Φ.typeP`, `Φ.eOp`, `Φ.good`, `Φ.Wgood`, `IsHkData`, `IsHkJ`; in R28, `GalSideAlt`, `GalHodgeN`, `Conclusion5`, `NChTie`, `SetHyp`, `TwIn.Ok`; in R30a, `DV.NuDef`, `NprimeDef`, `RRDef` against (N1) to (N4), (RR), `ParametersFill`, `LatTied`, `Val`, `HostGood`, `RankVal`; in R30c, `Boxes_at`, `BoxE`, `QDRows_at`, `La`, whether `G.aL L` vanishes off the top set, and the sign of `eps` in the natural ceiling `⌈30/eps⌉₊` of (D1) (the thresholds satisfy `1 < x1`, so the other ceilings have positive arguments); in R30aa, `HostVal`, `HCVal`, `secondSet_card_lower_bound`, `idxColLoc`, `idxRowLoc`, `dimV`, `trueDsig`; in R30ab, `sigYD`, `HasHyperbolicAuxiliaryFrame`, `restRowsFiniteGroupCard`, `ramOrder`, `Fr`/`HFrame`, the six stage records, the predicates of (C6) to (C10), layers and ledger parts (f); in R30ac, `TwConjAt`, `TwGoodAt`, `TwGoodOne`, `lJ`, `q0Av`, `rPrAv`, `DV.Used`, `EpDef`, `KapIDef`, `EpTie`, `NP`; in R30ba, the six records other than (B5); in R34.L1 to R34, `Wit`, `WPt`, `EntC`, `BundleWitness`, `BundleLinkage`, `IsBuiltE`, `IsGoodE`, `Qsp`, the paraphrase of `DiscreteSeriesCover`; in R31c, `IsHCParam`, `IsDS`, `Vol.FormalDegreeFormula₂` (the formula printed in (a17)), `DSInfChar`.
- The two Ledger remarks `res:P14.S2.R30ab.ledger`, `res:P14.S2.R30ba.ledger` were read in part and not audited.
