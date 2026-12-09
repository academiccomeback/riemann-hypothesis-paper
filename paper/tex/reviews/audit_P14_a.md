# Statement audit, batch P14_a

Files: `sections/P14_S4_a.tex`, `sections/P14_S4_b.tex`, `sections/P14_S4_c.tex` (Part XIV, Section 4, chunks 1 to 3).
Method: for every numbered result (`\label{res:<id>}`; the Ledger remarks that carry a `res:` label are not results) the
printed statement was compared with the Lean statement of the first root of its `\Lean` line (`rhq.py sig/src`, file
reads), unfolding the definitions and structures it uses. Proofs were read only where needed to decide what a statement
means, or whether a printed strengthening is covered.

Totals: 48 results; 37 EXACT (6 of them printed in a stronger form that the printed proof covers); 10 DEVIATION;
1 WRONG; 11 statements corrected (plus a clarifying parenthesis in R14d); 2 results need proof repair (Ledger added). All three files recompile
(`P14_S4_a_audit`, `P14_S4_b_audit`, `P14_S4_c_audit`: OK, 0 undefined control sequences, 0 multiply defined labels).

## Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| P14.S4.D02 | `Formalism.FourierDecayAlt.PB.Terms.RowNG` | DEVIATION | (b) exact. In (c) `ddC = duC*duC'/DstC` is a total real quotient with `finrank`; the text printed `dim*dim/D*(X)` with no reading for `D*(X)=0` or an infinite-dimensional space (fault (a)) | one sentence added to (c): the two conventions, valid also for D03, D04 |
| P14.S4.D03 | `...PB.Terms.RowMain` | EXACT | (uses `dd` of D02, now with its convention) | none |
| P14.S4.D04 | `...PB.Terms.RowBig` (+ `RowNotScalar`) | EXACT | | none |
| P14.S4.D01 | `Formalism.L2.SG.KappaOffDiagonal.TypeAt` | DEVIATION | content exact; the letter alpha was both the matrix index of the flag invariants and the real constant alpha of the amplitudes (fault (d)) | matrix indices renamed `s,s'` |
| P14.S4.D11 | `Formalism.L2.DIV.NumDatum.NumFacts` | EXACT | 32 clauses and all auxiliary functions agree | none |
| P14.S4.D05 | `Formalism.IndefR.FWT.IoExt` | EXACT | | none |
| P14.S4.D06 | `Formalism.IndefR.FWT.OneMapRowR` | EXACT (shape) | logical shape agrees clause by clause; named objects are those of the existing Ledger | none |
| P14.S4.D12 | `Formalism.L2.DIV.ColChain` | EXACT | | none |
| P14.S4.D07 | `Formalism.IndefR.Cx.CxData.MIstar2` | EXACT | | none |
| P14.S4.D08 | `Formalism.IndefR.Cx.CxData.SEEIso` | EXACT | (finrank convention is stated) | none |
| P14.S4.D09 | `Formalism.L2.Rows.RowsHoldKap3` | EXACT | | none |
| P14.S4.D10 | `Formalism.IndefR.Cx.CxPassIn3` | EXACT | | none |
| P14.S4.D13 | `Formalism.L2.DIV.ChainTie` | EXACT | | none |
| P14.S4.D14 | `Formalism.L2.DIV.CBData` | EXACT | | none |
| P14.S4.D15 | `GlobalTheory.Fc.S0.RowRat` | EXACT (A exact, B shape) | hypotheses of `RowRat` and `KapDef` agree | none |
| P14.S4.D16 | `...product_first_zeroth_parts.Conclusion6` | DEVIATION | clause (4) used the symbol `Pt^L_u`, which is not defined; D16a defines `Pt^{LL}_u` | symbol corrected |
| P14.S4.D17 | `Formalism.L2.G.Adm2InU.TwistedPointIntegral` | EXACT | | none |
| P14.S4.D18 | `...WeightDegreeSizes.PeriodClassSumWeyl` | EXACT | (conventions `v_p(0)=0`, `y=0 or ...` are stated) | none |
| P14.S4.D19 | `...Adm2InU.TwistedPeriodAdmissible` | EXACT | | none |
| P14.S4.D20 | `...product_first_zeroth_parts.Conclusion5Sharp` | EXACT | | none |
| P14.S4.D21 | `...Adm2InU.TwistedColumnBoundAtT` | EXACT | | none |
| P14.S4.R04 | `UpperTheory.Top.classSel` | EXACT (stronger) | (ii) prints "use of every label" and "twist condition" at every `x > x_F`, Lean (`Duty7`) has `exists x0`; and the independence of `(A, sigma)` from `c_T`. Both are covered by the printed proof (Steps 4, 5) | none |
| P14.S4.R07 | `GlobalTheory.Mem.Top.Bl.Parameters` | DEVIATION | the description of the good slot omitted one of the three clauses of `GoodO` (`GoodCl`) and the twist input | description of the good slot completed; one line added to the Ledger |
| P14.S4.R05 | `GlobalTheory.Glob.open_and_linked_of_stronger_extension_alt` | EXACT (stronger) | (a), (b) are extra assertions (second root and its proof); (c) is the first root | none |
| P14.S4.R06 | `GlobalTheory.Fc.HypsAlt` | DEVIATION | all 46 fields agree; but (R4), (R7), (R38) said "every lift j<m" while Convention (5) of the section indexes lifts by 1..m (so one lift was dropped as printed); (R4) named D05 by another name; the letter C was both the fifth component of `c_30` and the constant of (R27) (fault (d)) | index ranges written out; name of D05; component renamed `C_30` |
| P14.S4.R08 | `GlobalTheory.Fc.AllRowsAlt` | EXACT | 26 fields in the printed order | none |
| P14.S4.R10 | `GlobalTheory.Fc.S0.OpenParameterStatements` | EXACT | | none |
| P14.S4.R14.L1 | `GlobalTheory.Fc.StageZeroRow.p_div_at_piece_of_div3g` | DEVIATION | Lean: every summand record `b : PointSummands`; printed: only the summands `b_t` of a bundle (special case) | general form added to the statement |
| P14.S4.R12.L1 | `GlobalTheory.T.class_sum_divisor_all_alt` | EXACT | | none |
| P14.S4.R12 | `GlobalTheory.Glob.CovolRow.linked_bundles_l3_of_open_alt` | EXACT | | none |
| P14.S4.R12a | `UpperTheory.N.boundAtTwoThree_linked_of_recT` | EXACT | (a) is the first root; (b) is `NLink.Final.mainTheorem` plus transport | none |
| P14.S4.R14 | `GlobalTheory.Fc.StageZeroRow.row_rRows_stage0_alt` | EXACT | 7 classical hypotheses, 9 rows | none |
| P14.S4.R14a | `GlobalTheory.Fc.row_rRows_of_parts_alt` | EXACT | | none |
| P14.S4.R14b.L1 | `GlobalTheory.Fc.Ind.atAll_fourRows'` | DEVIATION | the root has four conclusions (firing, bounded rows, theta firing row, frames); the printed statement had firing, bounded rows, frames and the degree-zero identity (another root): the theta firing row was missing (fault (c)) | clause (iv) added; paragraph added to the Ledger after the proof (proof does not cover (iv)) |
| P14.S4.R14b.L2 | `GlobalTheory.T.pNmj_of_pDiv_classSumPin` | DEVIATION | "every lift i<m" against Convention (5); maps `j_D(j)` printed "for j>=1", Lean for all `j` in N | ranges corrected |
| P14.S4.R14b | `GlobalTheory.T.eventually_pDiv_ties_of_class_sum_pin` | EXACT | 17 point conditions = 17 fields | none |
| P14.S4.R14c | `GlobalTheory.T.eventually_norm_bound_of_more_points` | EXACT (stronger) | hypothesis on the duties is the form of P3.S4.R13 (`Cp.Duty`), weaker than Lean's `Duty7`; the printed proof uses only what `FamHyp` needs | none |
| P14.S4.R14d.L1 | `GlobalTheory.T.exists_finite_element_conj_rowLevel_character` | DEVIATION | printed statement is a composite of the first two roots: the frame property of the first root was not in the statement, and existence was stated under (a) to (e) instead of (a) alone | "More precisely" sentence with the two formal statements added |
| P14.S4.R14d.L2 | `GlobalTheory.T.goodRows_compare_by_levelMatching_evaluation` | WRONG | hypotheses of the Lean statement not stated: the identity of the field embedding ((b)), the level data ((a)) and the host hypotheses; `G` is any good operator | hypotheses made explicit; Ledger added after the proof |
| P14.S4.R14d | `GlobalTheory.T.indefinite_scale_theta_nonvanishing_alt` | EXACT | 13 normalisation fields agree | (clarification only: "the two properties" named) |
| P14.S4.R14e.L1 | `GlobalTheory.four_f_r_le_min_g_family` | EXACT (stronger) | Lean: `exists x0` (the proof takes `x0 = 0`); printed: at every point, proved pointwise (second root) | none |
| P14.S4.R14e.L2 | `GlobalTheory.T.indefinite_scale_theta_limit_alt` | DEVIATION | (i) Lean: any indefinite realisation; printed: the realisation of a summand (special case). (ii) agrees | one sentence added to (i) |
| P14.S4.R14e | `GlobalTheory.T.eventually_small_of_seeEx_primitive` | EXACT (stronger) | pointwise form with `C_0 = 0`, covered by the proof | none |
| P14.S4.R14f.L1 | `GlobalTheory.T.holds_at_bundlePoints_of_trueColumns` | EXACT | | none |
| P14.S4.R14f | `GlobalTheory.Fc.row_aAtG_at_built_alt` | EXACT (stronger) | explicit witness (the trivial slot) for the slot of `Lg1`; this is the witness of the Lean proof | none |
| P14.S4.R14g.L1 | `GlobalTheory.T.admissibleComplementTwo_along_family` | EXACT | | none |
| P14.S4.R14g | `...ClassTwoEntries.divisionSecondComplement_constructedPoints` | EXACT | (a) is the second root, with `eps_1 = 1/100` | none |
| P14.S4.R09 | `GlobalTheory.Fc.AllAtMemberStage0.allRows_of_open0_alt` | EXACT | 9 classical hypotheses, 4 linked hypotheses | none |

## Details for every DEVIATION and WRONG

### P14.S4.D02 (DEVIATION, fault (a))
Lean: `def ddC (u u') : R := duC X Y u * duC X Y u' / DstC X`, `duC u := (Module.finrank C (Cu X u Y.hK) : R)`,
`DstC := X.B.I.Dstar (...)` with `AutInst.Dstar d muf fund e := d * I.vol muf fund * (e 1).re`. The definition takes no
hypothesis: `x/0 = 0` and `finrank = 0` for a space that is not finite-dimensional. The printed formula
`dd(u,u') = dim C_u dim C_{u'} / D*(X)` had no reading at `D*(X) = 0`. (At a point, `D* > 0` is derived in P14.S5;
for the number `D*(X)` of an arbitrary unitary group datum nothing of the kind is stated in this section.)
Change: sentence added at the end of (c). Part (b) (`RowNG eps dd := pairSum (one ngSet) <= eps * dd`) and the constants
`epsNG = (2^(k-2rS-5))^{-1} exp(C4 mR^5 f log b)` agree; the natural subtraction is discussed in the text and does not
truncate (`m+3 <= k`, `2 rS = m-2`).

### P14.S4.D01 (DEVIATION, fault (d))
`TypeAt`: for `j', j''` in `Icc 1 rS`, all `delta', delta''`, every finset `S` of pairs in
`allPairs (relSet Y u)` with prescribed `jT`, `labT`: `sum ||vec|| ||vec|| <= dpiC * massC * (k2a k2e)(j') * (k2a k2e)(j'')`.
Checked: `relSet = degSet ∩ relevant`; `jT = rS - finrank (F.X ⊓ F'.X)`; `labT`; `Zhat a b = brS (F'.fvec b) (F.fvec a) =
hT (F.fvec a) (F'.fvec b)`; `leadMinorE` (0 for `l > rS+1`); `frameExp` (natural subtraction, no truncation for
`l <= rS+1`; the definition uses it only for `l <= rS`); `Nloc` (0 at `x = 0`, stated); `absReal`; `k2sg` (fold max 1);
`k2S`; `Hb b C m f = b^(C m^2 f)`; `k2a`, `k2e` (real powers, Convention (3)). All agree.
The only fault: `alpha` was the index of the matrix `(<F^_alpha, F^'_beta>)` and the constant `alpha` of the
amplitudes in one definition. Change: indices renamed `s, s'`.
Remark (not changed): the amplitudes are introduced "for i in N"; for `i > r_S + 1` Lean's `frameExp` truncates. The
definition uses them only for `i <= r_S`.

### P14.S4.D16 (DEVIATION, undefined symbol)
`Conclusion6`: `Injective til ∧ (∀ c, Bijective (stabMap c)) ∧ (∀ φ ∈ Fi m, Pt φ ∈ ptC) ∧ (∃ h : PRat, PtilIntegral h ∧
∀ v x, Re majAt_ptLat (PtL h x)(PtL h x) <= ptB * Re majAt_lat_m x x) ∧ ∀ φ ∈ Fi m, Re ipP (Pt φ)(Pt φ) <= ptB * Re ipC φ φ`.
The five printed clauses agree (`majAt x x = normAt^2`). Clause (4) wrote `Pt^L_u`; the object defined in D16a is
`Pt^{LL}_u`. Change: symbol corrected.

### P14.S4.R07 (DEVIATION)
`IsGoodE S = positionOf (GoodE S)`, `GoodE = BuiltE ∧ GoodO (w.D Z) c.O.nch c.O.xd`, and
`GoodO`: `tw : ∃ I : TwIn D, I.E = twEOf xd ∧ DQ.GoodAllAt D nch I ∧ HeightCounting.GoodCl D nch I`;
`sep : ...Disjoint (nch.Q v) (nch.Q v')`. The printed parenthesis gave only "good twists at all places" and the
disjointness; the clause `GoodCl` (`∀ w, TwistedAt D w → (four premises) → ExpGood ...`) and the twist input `I`
were missing. Change: the description now lists the three clauses (the first two by name); the Ledger names
`GoodAllAt`, `GoodCl`. Everything else agrees: `Parameters = (R, N, S, Γ)`; `NormChoiceCore` (three fields);
`defaultExtension`, `extensionWithLaw` (`× PLift (BkLaw)`), `extensionWithList` (`× PLift (ListPin ... cDep K.s.b)`),
`extensionWithOrigin`, `extensionWithAtProperty`; `ListPin` (`GridData Lc ⟨1, CF, b⟩`, `FieldHas`, `IsLamTieFull`);
`OriginData`; `parametersOfDependence = ⟨RX, extensionWithList c, SExt.none, geoCl anyGeometry⟩`;
`KPx`, `PrePin`; `linkOf`; `LinkedAt p r = Lg1 KPx (IsBuiltE p.s) (IsGoodE p.s) (fun S => r S (BundleLinkage p))`.

### P14.S4.R06 (DEVIATION, faults (d) and index range)
All 46 fields of `HypsAlt` were compared with (D1) to (D6), (R1) to (R40): `hEx = ExS`, `hduty = Cp.Duty`,
`hRB`, `hTw = TieTwRec`, `hPA = PrimRows3 ∧ TypesSep3`, `hLamP = RowsHoldLam3`, `hDivG = DivRows3G` (6 fields),
`hDcPtG`, `hTu`, `hn4 = ClassNumberFormula₂` (`GBig`, `SplitsF`, formula), `hLit`, `hWu`, `hRF`, `hTF`
(constants `(CYL+1, 1/4, 3, 1/2, CTu, 3)`), `c30`/`hc30`, `sTy`, `sNG`, `sM`, `sLp = LoopRowS 3`, `sO = TheoremSSelected`
(`(1 + (b^6)^{-1}) duS duS'/Dstar`), `h30`, `hInstR`, `selJ`, `jOn`, `hMt`, `rRows = SelectionDefiniteRows`
(`IndefiniteRealisationConstantBounds`: 9 fields, `hN = DIVinN`, `hO = LeafUniqueMap`), `aPt0` ... `aP10`, `aAtG`, `aC2`,
`hServ`, `cIc`/`hcI`, `irrC`, `zL`, `tie`, `hU`, `hG`, `nRest`. Quantifiers, classes (`WithTw (WithSm (WithChN A))` for
(R11), (R12); `D3 3 A` elsewhere) and the selection threshold (`familySelection σ Fm hc = ⟨Fm.x1, ...⟩`) agree.
Faults: (1) `hRB.oneMap : ∀ i : Fin m`, `RowsHoldLam3 : ∀ i : Fin m ... isot (i+1)`, `zL : ∀ k : Fin m`. The text
wrote "every lift j<m"; by Convention (5) of this section lifts are `j ∈ {1,...,m}`, so as printed the lift `m` was
excluded in (R4) and (R38), and (R7) mixed the two numberings. (2) (R4) called D05 "the extension property of the
multiplicity maps"; D05 defines "the extremal pairing condition". (3) `C` was the fifth component of the septuple of
(D4) (used in (R22), (R23)) and the constant `C >= 0` of (R27).
Changes: (R4) "for every lift j ∈ {1,...,m}" and the name of D05; (R7), (R38) "for every index j ∈ {0,...,m-1}" with
the explanation that it is the formal index of the lift `j+1`; the component renamed `C_30` in (D4), (R22), (R23).

### P14.S4.R14.L1 (DEVIATION, special case)
Lean: `p_div_at_piece_of_div3g (b : Ind.PointSummands D O c) (h : Cp.DivRows3G b.P) : Ind.DivisorPointSummands D O c b`,
for every summand record. Printed: only for `b_t` (a bundle with a comparison). The proof (`tupAllUsed_at_part_alt`,
for every `PointSummands`) uses only the components of the summand. Change: the general form added to the statement.

### P14.S4.R14b.L1 (DEVIATION, fault (c); proof repair)
Lean: `atAll_fourRows' : DiscreteSeriesCover → HarishChandraModules → CuspRapidDecay → CasselmanWallach →
∀ A (σ : RawSel PointSummands A), AtAll FiringPointSummands A σ ∧ AtAll summandRealBound A σ ∧
AtAll ThresholdPointSummands A σ ∧ AtAll FramePointSummands A σ`, with
`ThresholdPointSummands b = RecTie.ThetaFireRow (RecTie.toLiftReal b.B.Q.Rl.toRealDat b.B.Q.F.lv2 b.Rr.tupT b.Rr.hm
b.Rr.hTop b.Rr.hinj) b.Rr.IL`. The printed "four facts" were (i) firing, (ii) bounded rows, (iii) frames and the
degree-zero identity (root `GlobalTheory.T.ind_piece_degree_zero`); the third conclusion of the first root was
absent. Change: clause (iv) added (named, not unfolded); the Ledger after the proof now says that the proof does not
cover (iv), with the Lean entry point `GlobalTheory.T.indefinite_scale_theta_identity_alt` (from `ExAt`). (iv) is not
one of the 17 point conditions and is not used in R14b. Clauses (i) to (iii) agree with
`fire_alt`, `indefinite_scale_theta_bound_right_alt` (`8 f r + 4 <= nV → ExAt → BoundedRows`) and
`framesEx_of_realPins_indefinite_scale` (hypothesis: the normalisation, which a summand carries).

### P14.S4.R14b.L2 (DEVIATION, index range)
Lean: `RealExpansionMajorant Q cG Sd Yr c := ∃ jD : ∀ j, (Y.MjH j).V →ₗ Sd.WL j, (∀ (i : Fin m) x y, HEq ((P.JM.eW i).symm x) y
→ (Yr.fi i).e (jD (i+1) x) = jDL Q.Rl Q.F.lv2 i y) ∧ Nonempty (NMjRR ...)`. Printed: maps "for j >= 1" which agree
"on every lift i<m". Change: "for j in N", agreement "for every j in {1,...,m}" (in `NMjRR` only `1 <= j <= m` is
used, so the printed "j >= 1" was harmless; the range of the agreement clause was the ambiguous one).

### P14.S4.R14d.L1 (DEVIATION, composite statement)
First root: `R.toLevCh.Is A.μ0 → R.IsGrp F → R.IsModels → ∃ t ∈ GfC (Yc D 0), ConjLevel t⁻¹ ... ∧
IsFrame (finE (Yc D 0) t * R.βY 0) (crdLat (Yc D 0) (Yc D 0).L0)` (no further hypothesis). Second root
(`rowLevelMatchAt_of_levelConjugation`): the same three hypotheses, `(∀ x, HEq (X.ιE x) x)`, the pin of the place
identifications, `IdempotentRealFixed D`, `t ∈ GfC`, `ConjLevel`, `IsFrame` imply `RowLevelMatchAt R F X h t`.
Printed: under (a) to (e) there is `t` with the conjugation property and matching row levels (true, but the frame
property and the fact that (a) alone gives existence were only in the proof). Change: both formal statements added to
the statement ("More precisely ...").

### P14.S4.R14d.L2 (WRONG as printed: hypotheses missing; proof repair)
Lean: `DiscreteSeriesClassification → ∀ R F X h, R.toLevCh.Is A.μ0 → R.IsGrp F → R.IsModels → HostHyp D →
(∀ x : X.B.I.E, HEq (X.ιE x) x) → ∀ (Gd : GoodOp X) (t), t ∈ GfC → ConjLevel ... → RowLevelMatchAt R F X h t →
∃ c', EvalTieT ...`, with `Formalism.IndefR.Links.HostHyp` (interlacing, gaps, node gaps: six fields, not automatic at
a point datum). The printed statement said only "In the setting of R14d.L1 ... let t_S have the two properties ... Then
there is c'": neither (a), nor the identity of the field embedding (b), nor the host hypotheses were assumed, so the
printed statement was not the one Lean proves. Change: hypotheses (a), (b) and the host hypotheses stated; `G` any
good operator. A Ledger remark after the proof records that the list of inputs in the proof does not mention (b).
In the use in R14d, (b) is a hypothesis and (a), host hypotheses are components of the realisation
(`Q.charW.base.lev/grp/models`, `Q.host` in `placement_of_realisation_alt`), so R14d itself is exact.

### P14.S4.R14e.L2 (DEVIATION, special case)
(i) Lean: `∀ ... (Zscf) (Q : IndefiniteRealisation Rc P Dcf Spf Zscf S Ks), IndefiniteRealisationExtends Q →
(Q.Rl.toCx3 Q.F).SEEIso Q.sEE`. Printed: for `Q_b`, `b` a summand. Change: one sentence saying that the formal
statement is for an arbitrary indefinite realisation. (ii) `passIn3_at_realT_alt`: `IsTotallyComplex LL →
LevelRatioBound D → Ok3 1 → PrimRows3 Q.Rl Q.F → ∀ C CH, PassIn3 Q.Rl Q.F C CH`, for a realisation with the scale of a
summand: agrees with the printed (ii) (the two extra hypotheses are in its parenthesis).

## EXACT results printed in a stronger form (checked that the printed proof covers the difference)

- R04 (ii): `Duty7` has `TupUsedF`, `TwAllF` with `∃ x0`; printed "at every point with x > x_F" (Step 4: condition (D3)
  of the duty class at every point). The sentence on the order of choices (independence of `c_T`) is covered by Step 5
  (`cls`, `pick` do not involve `cT`).
- R05 (a), (b): second root `rows_of_stronger_nExt_alt` and the monotonicity argument.
- R14c: hypothesis `Cp.Duty` (P3.S4.R13) instead of `DQ.Duty7`; `FamHyp` contains exactly the first five clauses of
  `Cp.Duty` and the defining clauses of `Des(WithChN A) 3`.
- R14e.L1: no threshold (Lean proof: `x0 = 0`, pointwise lemma `four_f_r_le_min_g_of_sizeG`).
- R14e: pointwise, `C_0 = 0`.
- R14f: witness `R = true` (as in the Lean proof: `⟨fun _ _ _ _ _ => True, largeBaseProperty_true, _⟩`).
- R12a (b), R14g (a), R14 (last sentence on the constants): further roots or descriptions of the proof.

## NOT CHECKED (inside results whose verdict is given above)

- The predicates which the paper itself only names (and lists in its Ledgers) were compared by name and position, not
  unfolded: in D06 (`OMDat`, `Pins`, `IsThClsD`, `CuspBC`, `ActBC`, `IsLevelLift`), D15 B (`StepW`, `Start`, `Dat`,
  `GrpAt`, `ExAt`, `InGeo`, `LawsCore`, `GIs2`), R07 (`Built`, `EntC`, `WPt`, `BundleWitness`, `RX`, `GridData`,
  `IsLamTieFull`, `Pre2`, `St`, `ListSt`, `SatU`, `Kept`), R06 (`PrimRows3`, `TypesSep3`, `HLatTie`, `ThThetaG`,
  `NumTieG`, `IndefiniteRealisationJoin`, `W1`, `L3`, `ON`, `L6`, `FUN`, `lPrj`, `RealTied`, `ColsTiedSym`, `ChiFin0`,
  `adm6/7/11`, `GapHyp`, `WuDecay`, `TFrame`, `CountAllPointsClass`, `AllRows`, `Cnt.Hyp`, `ConcTie`,
  `UsedTuplesBoundByConstant`, `familySizeBoundAtTypePrime`, `SelectionServed` inner clauses, `idxLoc`, `massI`),
  R10 (`Comparison₂` fields, `AutTie`, `RowDictTie`, `LabTie`, `ClassSumPin`, `CompatibilityConditions`, `More`),
  R14d (`ConjLevel`, `RowLevelMatchAt`, `EvalTieT`, `PrIso`, `IsFDiag`), R14g.L1 (the eight clauses).
- D05: `IsEnum`, the Lie sets `lieAt`, the coefficient spaces `cV` and the bilinearity of `ioP` were not opened
  (the earlier referee report lists them as checked).
- The notions of P14.S2.R30a to R30d, P14.S2.R31, P13.S1.R03, P6.S6.R43a/b, P8.S2.R01 (slots, linkages, rows,
  selections, bundles, column systems, unitary group data, orbital systems) are used by R04, R05, R08, D01 to D04 by
  reference; the section files defining them are not present, so the agreement of those definitions with the Lean
  definitions (`Row`, `IsSel`, `ExB`, `LargeBaseCondition`, `Built`, `Link`, read here) could not be confirmed against
  printed text.
- BE(p) of R08 has no single Lean root; it was compared with the conclusion of
  `GlobalTheory.T.large_unramified_exponent_bundles_exist_alt` (`SiegelMassRatioCM ∧ MemberE p.s ∧ ExBL KPx ...`):
  agrees, with `MemberE` taken to be the four-clause membership statement (not unfolded).

## Observations without change

- D07, D10, D12, D13, D14 write `K` for the number field of a base, as P13.S1.R03 does; D07a and D13a (chunk g)
  write `\mathbb K` because `K` is `Q(sqrt(-d))`. Inconsistent notation across chunks; no statement is affected.
- D01 uses `H_1` for the real number `b^{alpha_H m}`, D02 (a) for the inner product space containing `vec(t)`;
  the space is not named in D01, so D01 itself is unambiguous.
- D11 uses `\eps` for the exponent and `\epsilon` for the code of a word (two glyphs).
