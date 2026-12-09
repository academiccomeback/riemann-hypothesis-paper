# Statement audit CL14_a

Scope: the 48 units listed for batch CL14_a in 13 section files (P14_S2_a, c, d, e, f, g, h, j, k, n, o; P14_S3_a; P14_S4_b). Each printed statement was compared with the first Lean root on its \Lean line (`rhq.py sig`/`src`, and the `src` of the structures it uses). The two `rem:` units have no Lean line. They were checked for undefined objects and for Lean identifiers used in place of a definition.

Totals: 41 EXACT, 4 DEVIATION, 3 WRONG. 6 statements were corrected by 4 edits; one DEVIATION was left uncorrected (see D4). No proof became incomplete, so no Ledger remark was added.

Recompiled with `build_section.py`, each with 0 undefined control sequences and 0 multiply defined labels:
- P14_S2_g (`P14_S2_g_audit`)
- P14_S2_h (`P14_S2_h_audit`)
- P14_S2_o (`P14_S2_o_audit`)
- P14_S4_b (`P14_S4_b_audit`)

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| res:P14.S2.R05 | GlobalTheory.MemberClose.exists_hyp_n_of_geometric_galois_compat | EXACT | "every commutator of two elements of I_B" vs Lean `g ∈ ⁅I,I⁆`: equivalent because WDRep.ρ is semisimple; m_w uses lpDim = a (LawsT.dim) | none |
| res:P14.S2.R05b | GlobalTheory.Mem.LiteralAutomorphy.localLanglandsGL_and_purity_at_member_alt | EXACT | - | none |
| res:P14.S2.R05a.L1 | GlobalTheory.HkIntegral.heckeFrameInt | EXACT | - | none |
| res:P14.S2.R05a.L2 | GlobalTheory.HkIntegral.heckeValueInt | EXACT | - | none |
| res:P14.S2.R05a.L3 | GlobalTheory.HeckeEx.heckeTransform_of_pointLaws | EXACT | unconditional; composition thetaTransportLaw → heckePointLaws_of_transport → heckeTransform_of_pointLaws | none |
| res:P14.S2.R05a.L4 | GlobalTheory.HeckeReadProof.heckeReadTie | EXACT | matches structurally; "frame pinned" and "read off" are used by name (FramePin/ReadsAt), already an open item in rem:P14.S2.R05a.ledger (3) | none |
| res:P14.S2.R05f | GlobalTheory.BlochKatoLocalOfHyp.blochKatoLocal_allPrimes_of_blochKato | EXACT | - | none |
| res:P14.S2.R26.L5 | GlobalTheory.T.columnChoice_cloudBound_le_cG | EXACT | - | none |
| res:P14.S2.R03.L4 | GlobalTheory.Mem.Top.Bl.KPxCond.exists_prePin | EXACT | - | none |
| res:P14.S2.R26.L3 | GlobalTheory.GaugeEx.exists_isGauge | EXACT | stronger form, without the IsCMUnram hypothesis of the first root (via CMData); proved by the second name exists_isGauge_of_isCMExt | none |
| res:P14.S2.R06.D1 | GlobalTheory.Mem.Top.Bl.Start | EXACT | (S2) = DatGood/Supp, (G3) = CGTrueT/HostCGu, (A11) = AUSideAlt/NG.AutRep | none |
| res:P14.S2.R11.D1 | GlobalTheory.HeightCounting.RatIn | EXACT | (h) = IsRepOf | none |
| res:P14.S2.R14.L9 | GlobalTheory.TwChiGal.firstTwistCharacter_eq_ladic_heckeCharacter | EXACT | IsAlgPos is restricted to totally positive k, which is vacuous for CM E | none |
| res:P14.S2.R14.L10 | GlobalTheory.TameRecip.exists_ine_of_unit | EXACT | - | none |
| res:P14.S2.R14.L7 | GlobalTheory.HeightCounting.SerCopy.pre_at_twisted_copy_of_side_b_tau_true | EXACT | (T3) = IsScalar/RatRow | none |
| res:P14.S2.R19.L1 | GlobalTheory.HeightCounting.Fin3.builtEx_of_published_inputs' | EXACT | - | none |
| rem:P14.S2.R23.L1.conv | (no Lean line) | DEVIATION | the coordinate lattice Λ_c of (a2) was not defined; the remark named the Lean identifier `clsCrd` in its place ("it is not unfolded here") | Λ_c defined as the image of the class lattice L_{u,0,c} (P3.S4.R02 (P6)) under the frame coordinate isomorphism Xdef0 → E^{N_0} |
| res:P14.S2.R28.L3 | GlobalTheory.SeriesTie.realRd_faithful | EXACT | an abstract generalisation, fully proved; the Lean result proves its instance | none |
| res:P14.S2.R28.L1 | GlobalTheory.T.thetaSeries_rationality_and_coefficientBound | WRONG | the definition of a real side omitted 9 of the 14 clauses of `Char3` (field `char` of `TwInputs.RealSide`), so the statement covered a larger class than Lean | conventions: R satisfies the full character conditions (the 5 named ones plus inertness, chain, three fullness, scalar, tuple, phase, all-places) |
| res:P14.S2.R28.L2 | GlobalTheory.T.heckeOperator_preserves_supLattice_realSide | WRONG | same as R28.L1 (shared conventions) | corrected by the same edit |
| res:P14.S2.R28 | GlobalTheory.ExportClose0.exportAt_bundles_alt | WRONG | same as R28.L1 (shared conventions); hypotheses (e1)–(e20), GalSideAlt, GalHodgeN, BaseTup otherwise match | corrected by the same edit |
| res:P14.S2.R30.L3 | GlobalTheory.HeightCounting.Up.exists_of_position | EXACT | (b) seed = Up.Seed | none |
| res:P14.S2.R34.L7 | GlobalTheory.buRat_of_coordinates | EXACT | - | none |
| res:P14.S2.R34.L3 | GlobalTheory.Mem.Top.Bl.ze_u_prm_of_extension_with_law | EXACT | ZetaCompatible (zeC = embLL(ze)) | none |
| res:P14.S2.R34.L4 | GlobalTheory.T.exists_reciprocity_record_compatible | EXACT | LevelTied; Weber cited as A.4.5 (c) (correct) | none |
| res:P14.S2.R34.L5 | GlobalTheory.Mem.R3.SelAll.bwit_exists_alt | EXACT | MultEq | none |
| res:P14.S2.R34.L6 | GlobalTheory.Mem.Top.Bl.exBL_isLinked_alt | EXACT | - | none |
| res:P14.S2.R34 | GlobalTheory.Mem.Top.Bl.exBL_isLinked_prmR_alt | EXACT | - | none |
| res:P14.S2.R31 | GlobalTheory.T.large_unramified_exponent_bundles_exist_alt | EXACT | RowRat = (RR) of P6.S9.R07 (b) | none |
| res:P14.S2.R31b | GlobalTheory.Mem.Top.Bl.Parameters | EXACT | BkLaw → BuRational; observation: p_dep(c) is printed with the extension with origin, while Lean `parametersOfDependence` uses `extensionWithList` (already recorded: closure report of P14_S4_b, request to P14_S2_j) | none |
| res:P14.S2.R31c | GlobalTheory.T.compatibleSystem_member_hypotheses | EXACT | cited A.6.1 (b), (d), (e) exist | none |
| res:P14.S2.R31d.L4 | GlobalTheory.Mem.R3.LedRec.exists_bare | EXACT | GreenCuspidal = GLq.Green | none |
| rem:P14.S2.R31d.vocab | (no Lean line) | DEVIATION | no Lean identifier stands in for a definition, but some objects are named without definition: "standard" (Std), "row package", "moved, copied and read data ... with their pins", "centre condition", "standard isomorphism" | not corrected (unfolding Std = BrgStd is not a minimal edit) |
| res:P14.S2.R31m.L1 | GlobalTheory.Mem.Top.Bl.Pinned | EXACT | cited P14.S4.W11 (a) exists (P14_S4_f) | none |
| res:P14.S2.R31m.L3 | GlobalTheory.Mem.SRe.UpS.satOfDiscreteSeries | EXACT | lamSH/epsSH, trueScale (fallback 1), CdScaleIs, fdegHC, ESerTie/HasLabel/eSerC/IdempotentRealFixed checked | none |
| res:P14.S2.R31n.L3 | GlobalTheory.T.witnesses_pass_along_set_division | EXACT | - | none |
| res:P14.S2.R31n | GlobalTheory.T.geometric_parameter_uniform_alt | DEVIATION | Weber's ray class fields (`WeberRayFieldSt`) were cited to A.4.1; they are A.4.5 (c) | citation split: Artin reciprocity and ray class fields (A.4.1), Weber's ray class fields (A.4.5 (c)) |
| res:P14.S2.R35c.L1 | GlobalTheory.Refill.exists_refill | EXACT | ParametersFill = P3.S4.R06 (G) (i)–(vi) | none |
| res:P14.S2.R35c.L2 | GlobalTheory.EX.Led.exists_lat | EXACT | gate range = P7.S5.R19.D1 (b) | none |
| res:P14.S3.R02b.L2 | Formalism.MainNotions.Ext.Lw.mu0Tie_of_sym | EXACT | stronger form with explicit (T1), (T2), fully proved | none |
| res:P14.S3.R02b | Formalism.MainNotions.Ext.Lw.second_chern_linked_closed_rank_ties | EXACT | SecondChernLinkedClass = ExtraDataSelfDual; RankTiesF | none |
| res:P14.S3.R02c.L1 | Formalism.MainNotions.StandardLattice.HarishChandraReduction.column_stabilisers_trivial | EXACT | stronger form (Lean assumes GBig: some i with 2fk < g_i − 1) | none |
| res:P14.S4.R07 | GlobalTheory.Mem.Top.Bl.Parameters | DEVIATION | in (4), the good slot: the twist input is tied to the theta datum through its twist exponents (`I.E = twEOf xd` in `GoodO`); the text said "with the field datum of the theta datum", a different notion (P14.S2.R31a (a)) | "field datum" → "twist exponents" |
| res:P14.S4.R12.L2 | GlobalTheory.Plug.largeBaseProperty_rayProperty | EXACT | ray condition = RayRec, ray position = RayPosition, "contains a ray class field" = ContainsRayField (n_P ≥ 1 is automatic), LB = Fc.LargeBaseCondition | none |
| res:P14.S4.R12a.L1 | UpperTheory.GalC.linkN_of_boundAtTwoThree_slot | EXACT | (CI) = NLink.Hypotheses₂; hypothesis = CutGivesAlt (P11.S5.R07b (ii)); (a) = RowE; (b), conclusion = SlotNormCondition. Note: "the statement of P11.S5.R04" means item (ii) | none |
| res:P14.S4.R12.L1 | GlobalTheory.T.class_sum_divisor_all_alt | EXACT | IotaPointSummands (b.part t).S = b.S; RecTied D L = FieldSmall ∧ ESerTie; proof rests on the existing rem:P14.S4.R12.L1.ledger | none |
| res:P14.S4.R12a | UpperTheory.N.boundAtTwoThree_linked_of_recT | EXACT | (a) inputs = Hypotheses₂, RecTExists; (b) = NLink.Final.mainTheorem plus transport; (b) rests on the existing rem:P14.S4.R12a.ledger | none |
| res:P14.S4.R12 | GlobalTheory.Glob.CovolRow.linked_bundles_l3_of_open_alt | EXACT | CovolumeBoundOfX = Closed FamHyp (∃ C0 ≥ 0, eventually at points with PointConditions' ∧ RecTied, ∀ C ≥ C0, L3); conclusion EvWC with the order ∃C0 ∀C ≥ C0 eventually | none |

## Details

### W1. res:P14.S2.R28.L1, res:P14.S2.R28.L2, res:P14.S2.R28 (WRONG, corrected): the definition of a real side

**Printed (P14_S2_h.tex, conventions of R28.L1, line 28).** A real side consists of an indefinite realisation datum "in the sense of P14.S2.R05a (c)", with "a real datum R with face, satisfying the level, group, family, model and theta-pairing conditions of P6.S4.R03", plus further data and conditions.

**Lean.** `GlobalTheory.TwInputs.RealSide` (UnivChar.lean:32–58) has the field `char : R.Char3 F`. `Formalism.IndefR.Links.RealDat3.Char3` (ZeroPartEigenvalueConvention.lean:243–258) has 14 fields: `lev`, `grp`, `fam`, `inert`, `models`, `chain`, `thP`, `fullY`, `fullX`, `fullP`, `scal`, `tup`, `phase`, `allPl`.
- The paper names only five of them: lev, grp, fam, models, thP.
- The other nine (inert, chain, full_Y, full_X, full_P, IsScal, IsTup, phase, AllPlaces) were missing.

All three first roots quantify over the real side as a hypothesis:
- `thetaSeries_rationality_and_coefficientBound … ∀ (D : D7) (X : RealSide D) …`
- `heckeOperator_preserves_supLattice_realSide … ∀ (D : D7) (X : RealSide D) j, …`
- `exportAt_bundles_alt … (X : RealSide D) …`

The printed definition therefore admitted a larger class than Lean, so the three statements claimed more than the formalization proves. The proof of R28.L2 already uses "the character conditions of X" (step (2)).

**Change.** The parenthesis now reads: "satisfying the character conditions relative to its face: the level, group, family, model and theta-pairing conditions of P6.S4.R03 together with the remaining clauses of the characterisation of R, namely the inertness condition, the chain condition, the three fullness conditions, the scalar, tuple and phase conditions and the all-places condition". The vocabulary follows P14_S2_e line 188 and P13_S4_c line 72, where `Char3` is called "the characterisation of R" (`characterisation_of_weak : … → R.Char3 F`).

The proofs only gain hypotheses, so no proof repair is needed.

### D1. rem:P14.S2.R23.L1.conv (DEVIATION, corrected): Λ_c was not defined

**Printed (P14_S2_g.tex line 76).** "the coordinate lattice Λ_c of a class is the lattice called \texttt{clsCrd} in the formalization …; it is not unfolded here." This is a Lean identifier standing in for a definition, and Λ_c is used in clause (a2) of R23.L1 (line 37).

**Lean.**
- `clsCrd` is `(D.clsLat u i c).map` under the coordinate equivalence X_i → E^{N_i} given by the frame.
- `ColLevel.y_lat` uses `sp.crdLat0 (clsLat 0 c)`.
- The paper's object for clsLat is P3.S4.R02 (P6): the finitely generated O_E-submodule L_{u,i,c} ⊆ Xdef i that spans Xdef i.

**Change.** Λ_c is now "the image of the class lattice L_{u,0,c} ⊆ Xdef0 of the point (P3.S4.R02 (P6)) under the coordinate isomorphism Xdef0 → E^{N_0} defined by the frame e^0_1,…,e^0_{N_0} (the formalization's clsCrd; the condition is the field y_lat of ClsTied)". The frame is the one introduced in the notation of P14_S2_g line 7.

### D2. res:P14.S2.R31n (DEVIATION, corrected): citation of Weber's ray class fields

**Printed (P14_S2_o.tex line 97).** "global Artin reciprocity, Weber's ray class fields and the existence of ray class fields inside C (A.4.1)".

**Lean.** The hypotheses of `GlobalTheory.T.geometric_parameter_uniform_alt` include `GlobalArtinReciprocity`, `WeberRayFieldSt` and `NT.RayField`. `WeberRayFieldSt` is the statement of A.4.5 (c) (P15_S4.tex line 66). The proof of A.4.1 itself says that the Weber ray class field statement "appears in A.4.5 (c)".

**Change.** "global Artin reciprocity and the existence of ray class fields inside C (A.4.1), and Weber's ray class fields (A.4.5 (c))".

**Not changed (out of scope).** The same wording occurs in res:P14.S2.R31n.L4b (line 67) and res:P14.S2.R31n.L5 (line 75).

### D3. res:P14.S4.R07 (DEVIATION, corrected): the good slot in (4)

**Printed (P14_S4_b.tex line 141).** "there is a twist input, with the field datum of the theta datum, for which the twists are good …".

**Lean.** `GlobalTheory.Mem.Top.Bl.GoodO D nch xd` has the field `tw : ∃ I : TwIn D, I.E = twEOf xd ∧ DQ.GoodAllAt D nch I ∧ HeightCounting.GoodCl D nch I`, together with `sep`. Here `Formalism.MainNotions.twEOf T = ⟨T.xd0, T.thetaBase_invariant_action⟩` is the twist-exponent datum of the theta datum. "Field datum" is the different notion of P14.S2.R31a (a)/P14.S2.R01.D. The paper elsewhere says "the twist exponents of the theta choices" (P14_S2_j lines 26, 302, 319).

**Change.** "with the twist exponents of the theta datum".

Everything else in R07 was checked against Lean and matches:
- (2): ListPin, FieldHas, lamOf, IsLamTieFull, IsLam (j = jL, SOk: s2 = 2s, 1 ≤ s ≤ NFun+1), IsThOf, cond0, kap, lam0, NFun, atSide, IsClassTerm.
- (4): GoodAllAt, GoodCl and sep.

### D4. rem:P14.S2.R31d.vocab (DEVIATION, not corrected): undefined vocabulary

The remark has no Lean line, and no Lean identifier stands in for a definition. Several objects are named without being defined:
- (Std) "z is standard";
- the "row package" of a realisation datum;
- the "moved, copied and read data of z_P with their pins";
- the "centre condition" and "standard isomorphism" in the definition of a state.

The remark says that these notions are "named here in words, with exactly the clauses that the five results use". Even so, "fine" and "good" contain (Std), so the statements of R31d to R31h that use them depend on an undefined predicate. Lean: (Std) unfolds to `BrgStd`, a deep structure. Defining it is not a minimal statement edit, so the remark was left unchanged. This is a definition gap, not a proof gap.

## Observations (no change)

- **res:P14.S2.R05a.L4.** "frame pinned" and "read off" are used by name, as in the Lean FramePin/ReadsAt. This is recorded as open in rem:P14.S2.R05a.ledger (3).
- **res:P14.S2.R31b.** p_dep(c) is printed with the extension with origin data; Lean `parametersOfDependence` uses `extensionWithList`. P14.S4.R07 (3) follows Lean. This is already raised in the closure report of P14_S4_b (request to P14_S2_j).
- **res:P14.S4.R12a.L1 (b) and res:P14.S4.R12a (a).** "the statement of P11.S5.R04" refers to its item (ii) (`BoundAtTwoThreeFamilyFonAlt`). Item (i) is not a family statement, so the reference is unambiguous; no change.
- **Existing Ledgers.**
  - res:P14.S4.R12.L1 and res:P14.S4.R12 rest on rem:P14.S4.R12.L1.ledger (field ties (F1), (F3)).
  - res:P14.S4.R12a (b) rests on rem:P14.S4.R12a.ledger (statement (GT)).
  - These are existing open items; the statements match their Lean roots.

## NOT CHECKED

Nothing in scope.
