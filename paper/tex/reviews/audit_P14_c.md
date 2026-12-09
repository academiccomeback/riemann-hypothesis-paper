# Statement audit, batch P14_c

Files audited: `E:/Riemann Hypothesis/paper/tex/sections/P14_S4_f.tex` (18 results), `P14_S4_g.tex` (17), `P14_S4_h.tex` (6). Total 41 numbered results (`\label{res:...}` on a proposition, lemma or definition; the six "Ledger" remarks that carry a `res:` label were read, not audited as statements).

Source of truth: `E:/Riemann Hypothesis/lean-archive/lean/src` (read-only), through `rhq.py sig/src/file` and direct reads of the structure files.

Totals: EXACT 33, DEVIATION 6, WRONG 2. Statements whose printed text was changed: 15 (8 corrections of DEVIATION/WRONG, 7 notation or precision repairs of statements judged EXACT). One proof needs repair (P14.S4.W02.L2; a sentence was added to the existing Ledger remark `res:P14.S4.W02.ledger`, which stands directly after that proof).

All three files were edited and recompile: `P14_S4_f_audit` 12 pages, `P14_S4_g_audit` 18 pages, `P14_S4_h_audit` 7 pages, each with 0 undefined control sequences and 0 multiply defined labels (undefined references to other chunks: 139, 178, 49). Backups of the files as found: `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_P14_c/P14_S4_{f,g,h}.orig.tex`. Line endings preserved (f: CRLF, g and h: LF).

## 1. Table

### P14_S4_f

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S4.O12 | `GlobalTheory.T.weil_unitary_entries'` | DEVIATION | (i) stated for every parameter set, with C_0 = 0 and explicit closedness data, where the first root has p = (R_X,N,S,Gamma), four unused classical hypotheses and an existential C_0: stronger form, proved in Lean by the fifth root `linkedAt_df_of_parameters`; (ii) the gloss of the premises of the definite side condition omitted the twisted-place clause `w1` of `CovolumeOntoIsometryConditions`, and did not say that `onto`, `lamLow`, `fun0` are unconditional there | twisted-place clause added to the premise list, with the remark on the missing premises DIV / leaf-unique |
| P14.S4.W01 | `GlobalTheory.Fc.R0.classCountBound_paramsLambda_constructedPoints` | EXACT | first conjunct of the root (the second conjunct is the lambda row, another unit); `GBig`, `SplitsF` (over E'), `massI`, `idxPi`, `idxLoc ... IsUnitri` agree; class sets are finite types, so `Nat.card` is the cardinality | none |
| P14.S4.W02.L1 | `GlobalTheory.rowSide_iota_maps_fixedColumns_onto_of_matrices` | EXACT | the printed "assume that j_R maps a basis to a spanning family" is the field `jEE_basis` of every point, not a hypothesis of the Lean statement (equivalent) | precision: reworded as an axiom of the rows datum |
| P14.S4.W02.L2 | `GlobalTheory.T.V0_map_iota_eq_top_real_alt` | DEVIATION | range: printed for the realisation of a bundle and degree 1; Lean for every `IndefiniteRealisation` over a row-side family of the point and every degree `s` (`Ok3 s`, `TypesSep3`, `PrimRows3`) | generality sentence added; Ledger sentence added (needs proof repair) |
| P14.S4.W02 | `GlobalTheory.Fc.JOnBundle.row_jOn_of_row_hPA_alt` | EXACT | `H_jOn`: `Closed (W3 A) fun Fm _ => ∃ x0, ∀ x ≥ x0, ∀ i, (V0 mu0).map (iota mu0) = ⊤` (no x > x_F), as printed; eps_1 = 1 and zero thresholds are a stronger form given by the proof | none |
| P14.S4.W03 | `GlobalTheory.row_hInstR_of_hU` | EXACT | `VolSigIndep`, `GenusMassAt`, `ClassFinAt`, `ClassMassAt` at n = rank Y_0; the convention for infinite stabilisers (`Nat.card`, inverse of 0) is stated | none |
| P14.S4.W04 | `...ClassTwoEntries.divisionSecondComplement_constructedPoints` | EXACT | eight clauses = eight fields of `SecondComplementInputs`; `nuAbs` (signed sum over `range (N (j-1))`), `vNN`, `errG`, `ETpi`, `EatCI`, `Ovr`, `sz` agree; `0 ≤ Cg` present | notation: summation index over Top renamed (the rank t stands in the same inequality) |
| P14.S4.W05 | `GlobalTheory.T.period_entries_tie_and_level_valuations_at_built` | EXACT | sixth conjunct; `LevelPrimeColumnValuationsClosed` as printed | none |
| P14.S4.W06 | `GlobalTheory.Fc.row_aAtG_at_built_alt` | EXACT | hypothesis `𝒮.Rx = RX` present; `H_aAtG`, `UsedTuplesBoundByConstant`, `SgAtG`, `errC`, `vG` agree | notation: the element of M~_mu is now Phi (F is the ledger F in (b)) |
| P14.S4.W07 | same root, first conjunct | EXACT | `ReferenceChainEvaluationAdmissible` | none |
| P14.S4.W08 | same root, second conjunct | EXACT | `H_aPtTw`, `TwistedPointIntegral` | none |
| P14.S4.W09 | same root, third conjunct | EXACT | `H_aPer0`, `PeriodClassSumWeyl`; `ur D w (vDG D u w)` = e_w v_{p_w}(D_Gamma(u)) confirmed (`ur` = ramification index times, `vDG` = `padicValNat (resChar w) DGam`) | none |
| P14.S4.W10 | same root, fourth conjunct | EXACT | `H_aPerTw`, `TwistedPeriodAdmissible` | none |
| P14.S4.W11 | same root, fifth conjunct | EXACT | `RealPlaceSecondLayerConditions` (∀ x ≥ x0, no x > x_F), `RealTied` (4 fields), `VolTieG` with both existence clauses of `AllSome`, `ChiFin0` | none |
| P14.S4.W12 | `GlobalTheory.Fc.R1.row_hRB_univ_alt` | EXACT | four classical hypotheses; `IndefiniteRealisationBoundedRows` = `ioExt` and `oneMap` at every lift | none |
| P14.S4.W13 | `GlobalTheory.Fc.row_hTw_of_tie_alt` | EXACT | `TieTwRec O.L b.P.S0.Tw` | none |
| P14.S4.W14 | `GlobalTheory.Fc.AllRowsAlt` (field `hPA`) | EXACT | identical to `OpenParameterStatements.hPA` after unfolding `LinkedAt` | none |
| P14.S4.W15 | `GlobalTheory.Fc.AllRowsAlt` (field `hLamP`) | EXACT | same | none |

### P14_S4_g

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S4.W16 | `GlobalTheory.Fc.AllRowsAlt` (field `hDivG`, 16th) | EXACT | `Lg1` = "row on large bases" | none |
| P14.S4.W17 | `AllRowsAlt` (field `hDcPtG`, 17th) | EXACT | - | none |
| P14.S4.W18 | `AllRowsAlt` (field `selJ`, 18th) | EXACT | - | none |
| P14.S4.W19 | `GlobalTheory.LocalRows.lg1_sLp_sO_hTF` | WRONG | clause (i): the vector in the Vandermonde conditions was "lambda_u(tau) in Z^k, the weight of u at tau", an object the paper does not define; Lean has `uS D u τ = (D.hcW u τ).u`, the u-component of the Harish-Chandra parameter of the word, in (Z+1/2)^k | lambda_u(tau) defined as that component |
| P14.S4.W20.L1 | `GlobalTheory.ranks_and_frame_of_tied_class_alt` | WRONG | (a) the mid-volume identity is written with V(lambda_u(tau)) "in the notation of W19", i.e. with the wrong vector (Lean: `vand (uS D u τ)`); hypothesis: printed A.5.4, Lean `∀ D, RT.MassRatioUnderVolume D` | hypothesis replaced by the Lean one (with the remark that it follows from A.5.4); the vector is corrected through W19 |
| P14.S4.W20 | `GlobalTheory.LocalRows.lg1_sLp_sO_hTF` | EXACT | `TheoremSSelected`; `hyp` = `Hyp0`; K0 = id + generic + non-generic part; D* > 0 is an axiom of a point | none |
| P14.S4.W21 | `GlobalTheory.T.hServ_of_linkR` | DEVIATION | the hypothesis on the linkage was phrased with "the reciprocity component of b" and "the reciprocity data of p", neither defined in the paper; Lean: `ReciprocityLinkage p K β c b.R`, where `b.R` is the record of tied data Theta_b (named Theta_b elsewhere in the same statement); the letter beta (constructed point) was also used for a parameter in (b) | hypothesis written out (`linkOf` with `RecordCompatibleExtended`); parameters of (b) renamed |
| P14.S4.W22 | `GlobalTheory.Fc.R1.ZLAt.zL_of_hPA` | EXACT (stronger) | the hypothesis `SlotPrimitivityCondition Q Lk` of the root is unused in its proof and omitted | none |
| P14.S4.W23 | `GlobalTheory.LocalRows.lg1_sLp_sO_hTF` | EXACT | `H_hTF`, `TFrame`, `kaS = (π/(rd_E/2))/(g_0 g_1)` | none |
| P14.S4.W24 | `GlobalTheory.CountRowByName.row_counts_of_labels_alt` | EXACT (stronger) | same witness slot R and constants independent of the slot data: as in the Lean proof | none |
| P14.S4.W25 | `GlobalTheory.Fc.StageZeroRow.row_rRows_stage0_alt` | DEVIATION | seven classical/statement hypotheses and nine row hypotheses agree, ten clauses agree with `IndefiniteRealisationConstantBounds` and `DR`; but the written-out clauses (2), (4), (5), (7) silently carried totality conventions: `lcv/(S.D : ℝ)` with no positivity of `D`, `Real.log` of scalars without sign, `finrank` of a space `Rw` that need not be finite-dimensional | sentence stating the conventions |
| P14.S4.W26 | `GlobalTheory.Fc.R1.SlotNormCondition` | EXACT | `Row Q Lk fun A _ => N (D3 3 A)`; `S0.NL` | none |
| P14.S4.D01a | `Formalism.MainNotions.S.IsRowReps` | EXACT | `IsRowLat`, `FixedHyp`, `IsFixedConv`, `XS`, `stabF`, `autLz`, `wRow`; clause (4) is `Lsub` (equal by the modular law and z ⟂ X) | notation: index of X_alpha renamed (gamma is an isometry in the next sentence) |
| P14.S4.D01b | `Formalism.L2.SG.Full.Full` | DEVIATION | (4): `IsSplitBy` requires `hT (f a) (f b) = 0` for all a, b; printed "isotropic f_0,...", which is weaker. (8): `Agree` contains `(M p).OK`, omitted | (4) and (8) completed |
| P14.S4.D07a | `Formalism.IndefR.Cx.CxData` | EXACT | 22 fields; `Z`, `Zl`, `zs`, `Crd`, `iC`, `rowMatC` (`relMat` with `solve`) | none |
| P14.S4.D13a | `Formalism.L2.DIV.KerChain` | EXACT | `GSD`, `Ok`, `EqFun`, `ipAt`, `GFam`, `ClsKer`, `Cpl`, `CplKer`, `comp`, `cpl` | notation: basis written 𝔟_V (beta is the index of a family) |
| P14.S4.D16a | `Formalism.BasicNotions.MemberForms` | EXACT | recollection of data; formulas `deg`, `ptB`, `Wtau`, `EatT`, `Nlam`, `expT`, `UsedT`, `DGamDef` agree | precision: s_c injective (`stabMap_inj`); bound variable for the infinite place renamed |

### P14_S4_h

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S4.R03a | `GlobalTheory.Mem.Top.GroupRetwisting.BaseCond` | EXACT | (M1) to (M4) = `BaseCond`, `FirstG`, `ExportF`, `SecondG`; `EvG`, `large₂`, `Has₂`, `Forced`, `untw`, `Avoids`, `Enl` | notation: ninth component of the scale context written 𝔠 (c is a core in the definition) |
| P14.S4.R03b.L1 | `GlobalTheory.Mem.Top.EvG.inter` | EXACT | with `EvG.imp`, `evG_of_ev`, `large₂.inter`, `large₂.imp`, `lg_forced` | none |
| P14.S4.R03b.L2 | `GlobalTheory.Mem.Top.LayOfCore.lay_of_core` | EXACT (stronger) | Lean: `Ev fun K => ...` with hypothesis `VolumeEqMass₂ X.toD7`; printed for every context and with the hypothesis vol(Y_0) = mass(I_r) only. Both strengthenings are what the Lean proof gives (`tame_of_pow` is proved by `key : ∀ K`, and `sizes_eq_count` uses `hv.2` at Y_0 only) | none |
| P14.S4.R03b.L3 | `GlobalTheory.T.layeredAutomorphicData_exists_of_twoPasses` | DEVIATION | hypothesis: Lean `∀ D, VolTieG D → VolumeEqMass₂ D` (tie at all signatures); printed "at every point whose volume function is the normalised Haar volume (P5.S3.R14)", i.e. the constant-signature tie `VolTie`, a larger class of points | hypothesis stated at the points with the volume tie at all signatures; the printed form kept as a sufficient condition (`VolTieG.volTie`) |
| P14.S4.R03b.L4 | `GlobalTheory.Mem.Top.exists_du_nat` | EXACT | (i) `exists_du_nat`; (ii) first conjunct of `DsP_pos_and_lower` (positivity of d*(u) for every pre-choice is ordinary mathematics, proved in the text); (iii) `window_lower` with c_2 = 0 as in its proof | none |
| P14.S4.R03b | `GlobalTheory.Fc.memberTop_final_contextParameters` | EXACT (stronger) | c_s = 1, d = d*, D_s = D*(P) are the witnesses of `recExP_of_recAtG`; `QD` = three conjuncts | none |

## 2. Details for every DEVIATION and WRONG

### P14.S4.W19 (WRONG) and P14.S4.W20.L1 (WRONG by the same vector; DEVIATION in the hypothesis)

`Formalism.MainNotions.S.Cnt.Hyp` (`Formalism/SharpRestriction/CuspSpanNormBounds/CntPartners.lean:36-49`) ends with

    ∀ τ, vand (uS D u' τ) ≤ A ^ D.R.k * vand (uS D u τ) ∧ vand (uS D u τ) ≤ A ^ D.R.k * vand (uS D u' τ)

and `uS` (`StandingNumericalData.lean:20`) is `fun i => ((D.hcW u τ).u i : ℝ)`, with `hcW : Word → Tau → HCParam R` and `HCParam.u : Fin R.k → ℚ`, `u_half : ∀ i, ∃ z : ℤ, u i = z + 1/2` (`Formalism/LocalRingCardinality/Params.lean:50-70`). So the vector is the u-component of the Harish-Chandra parameter of the word, written `\mathbf u^{u}(\rho)` in P3.S4.R01 (a), (c), and lies in (Z+1/2)^k.

The print said "with lambda_u(tau) in Z^k the weight of u at tau". No "weight of a word" is defined in the paper (P3.S4.R01 (b) defines the weight of a lift, `e_j`); in the same file (D16a) the letter lambda with place argument denotes the dominant weights `lam i τ` in Z^{N_i} of the member forms, a different object, for which the Vandermonde products differ.

The same vector occurs in `FamilyMidVolume` (`LocalBesselAndTopKernel.lean:534-543`):

    (D.duS u : ℝ) = mass h L * gaG D * (∏ τ, vand (uS D u τ) / ∏ i ∈ Finset.range D.R.k, (i.factorial : ℝ)) * (Tr D u ^ D.R.k - 1) ^ D.R.f

which W20.L1 (a) prints "with the notation of W19". With the vector of the print this is not the Lean identity (the Weyl dimension formula needs the Harish-Chandra parameter).

Change: in W19 (i), lambda_u(tau) := `\mathbf u^{u}(\tau)` in (Z+1/2)^k, with the reference to P3.S4.R01 and the words "not a highest weight". W20.L1 inherits it.

Hypothesis of W20.L1. Root: `ranks_and_frame_of_tied_class_alt : (∀ D : D7, RT.MassRatioUnderVolume D) → ∀ (𝒞 : FamClass), TwistSelection 𝒞 → (Closed 𝒞 fun Fm _ => PX.RanksF Fm 3 (Fm.CYL + 1) (1/4) 3 (1/2) Fm.CTu) ∧ Closed 𝒞 fun Fm _ => PX.TFrame Fm (Fm.CYL + 1) (1/4) 3 (1/2) Fm.CTu 3`. The print assumed A.5.4. Changed to the Lean hypothesis in the wording of W03, with the remark that it follows from A.5.4 by P5.S3.R16 (which is how W20 and W23 use the lemma). The rest of (a), (b) agrees: `IsOrthoLattice`, `gaG`, `idxRows` (`cardGL`, `dimNS = rS (2k + 2rS + 1)`, primes of `𝓞 D.host.F` over g_0 g_1), `mass` with its two conventions, `hyp` = `Hyp0`, `TFrame`.

Everything else in W19 agrees: `LoopRowS` (`ThmSOwn.lean:1015-1024`), `OwnEv` with `sC' = CkLow`, `sCl = min (CfL, Cw, CDel, CCount, Ch0r, Cgap)`, `Stand` (13 conjuncts), `ConcTie` (`RowsConc.lean:57-63`), `epsL`, `ddC`; and (a) holds for every raw selection (`at_choice_alt hSW 𝒜 σ` under `Row.of_sel`).

### P14.S4.O12 (DEVIATION)

`GlobalTheory.Fc.DefiniteSideCondition` (`DefiniteSideCondition.lean:25-35`) takes `hP : CovolumeOntoIsometryConditions ...`, and that structure (`BaseLiftsPackageOfPrimitiveLinks.lean:230-239`) is

    extends PrimRows3 R F where  w1 ; covol ; onto ; lamLow ; seeIso ; miStar ; fun0

The print listed "the covolume, onto, lower-bound, isometry, period-identity, functional and primitivity conditions": the clause `w1` (every place where `W1` holds is a twisted place) was missing. A premise omitted from an implication makes the printed property stronger than the Lean one. Also `onto`, `lamLow`, `fun0` are unconditional here, whereas in `IndefiniteRealisationConstantBounds` (W25) they carry the premises `hN`, `hO`. Change: the clause is added, with that remark.

The remaining differences are strengthenings proved in Lean: `linkedAt_df_of_parameters {hL} (p : Parameters hL) : LinkedAt p RowDefectCondition` (every p; the first root is its instance at `parametersOfExtension N S Γ` under four hypotheses that the proof term discards); witness slot `fun _ _ _ _ _ => True`; `C0 = 0` (`⟨0, le_rfl, fun C _ => ...⟩`); `closed_Csz_ge_fn` gives eps_1 = 1 and the threshold `⟨0, fun _ => 0, c, fun _ => 0⟩` with `c l = c0 (l.getD 6 0) (l.getD 13 0)`.

### P14.S4.W02.L2 (DEVIATION; proof repair)

    theorem GlobalTheory.T.V0_map_iota_eq_top_real_alt : ∀ (D : D7) ... (Rc : RecTAlt ex) (P : RowSideFamily ex) ... (Q : IndefiniteRealisation Rc P Dcf Spf Zscf S Ks) (s : ℕ),
      P.A3.fam3.Ok3 s → P.A3.fam3.TypesSep3 → PrimRows3 Q.Rl Q.F → (D.what₂.V0 D.what₂.mu0).map (D.what₂.iota D.what₂.mu0) = ⊤

The print is the instance at the realisation of a bundle with s = 1 (which is how `row_jOn_of_row_hPA_alt` applies it: `..., (σ ...).B.Q, 1, (σ ...).C.ok1, hb.2, hb.1`). Change: a sentence stating the general form. The printed proof is written for the bundle and degree 1; a sentence in the Ledger remark after the proof says what remains to be written.

### P14.S4.W21 (DEVIATION)

    theorem GlobalTheory.T.hServ_of_linkR : GlobalArtinReciprocity → ∀ {hL} (p : Parameters hL) (Lk : LkT BundleCondition),
      (∀ (K : Ctx) (β : BPt K) (c : ℝ) (b : BundleCondition β.D β.O c), Lk K β c b → ReciprocityLinkage p K β c b.R) → SlotServiceCondition (IsGoodE p.s) Lk
    def ReciprocityLinkage p := linkOf (𝒮 := p.s) (Bd := BoundaryReciprocity) fun _ q _ R => RecordCompatibleExtended (p := p) q R
    abbrev BoundaryReciprocity : BdT := fun _ O _ => RecTAlt O.ex
    def linkOf P := fun K β c b => ∃ (p : WPt 𝒮 K) (b' : Bd (p.w.D p.Z) p.O c), P K p c b' ∧ ⟨β.D, β.O, b⟩ = ⟨p.w.D p.Z, p.O, b'⟩
    structure RecordCompatibleExtended q R extends RecordCompatible q R where entC ; std ; rd

`b.R` is the first component of a bundle, the record of tied data, which O00b (d) and W19 call Theta_b and which W21 (b) itself calls "the tied theta data Theta_b". "Reciprocity component" and "reciprocity data of p" are Lean identifiers turned into words; the paper defines neither, and one object had two names in one statement. Change: the hypothesis is written out (weighted point q of S(p) in K, record Theta' at (D_q, O_q) with the pin, equality of triples); the four conditions of the pin are named, not unfolded (`RecordCompatible`, `EntC`, `StdAt`, `StdRd`: NOT CHECKED beyond their names). `linkR_of_isLinked'` confirms that the pin is the field `recPin` of a bundle witness. In (b) the parameters `ep`, `be`, `sg` were printed epsilon, beta; beta is the constructed point two sentences later; renamed.

The two closed properties agree with `GlobalTheory.Cp.SelectionServed` (`twU`: `∃ x0, ∀ x ≥ x0, ∀ hx i, ∃ LC, CmpV ... ∧ SysTw ... 1`; `pdv`: four kernel conditions and six conditions under `∃ ep be sg`).

### P14.S4.W25 (DEVIATION, fault (a))

Hypotheses and clauses agree with the root and with

    structure IndefiniteRealisationConstantBounds Q C CH hN hO : w1 ; covol ; onto : hN → _ ; lamLow : hO → _ ; seeIso ; miStar ; fun0 : hN → _ ; pass ; kap
    def SelectionDefiniteRows DR 𝒜 σ := Closed (D3 3 𝒜) fun Fm CH => ∀ hc, ∃ C, 0 ≤ C ∧ EventuallyAlongSelection ... (… (DIVinN Fm) (LeafUniqueMap …) ∧ DR _ _ _ (σ …) C CH)

but the print writes four clauses out as formulas, and the formulas are those of `IndefSide.lean:315-332` and `IsometricPeriodsOfHypotheses.lean:114-116`:

    def L3 N := ∀ j, lcv (S.XW j) (S.M j) / (S.D : ℝ) ≤ N.l3 j          -- S.D : ℕ, no positivity field
    def L6 N := ∀ j p v, N.l6 j ≤ Real.log (S.lam j Bs.μ0 p v)           -- lam : ... → ℝ, no sign
    def FUN N := S.muMaxRR ≤ N.hh - meanLog S.κ                          -- meanLog κ = (1/nPl) ∑ v, Real.log (κ v)
    def SEEIso sEE := ... ∧ Module.finrank ℂ (fc X.zs).Sp.Rw = Module.finrank ℂ (X.EEl true)   -- Rw ⊆ HH, HH not finite-dimensional by SPer

O00b says of these scalars "(no sign is part of the datum)", and `H_rRows` is a property of all classes with raw selections. So (2), (4), (5), (7) had no reading at D_{S_0} = 0, at non-positive scalars and at an infinite-dimensional R_w. Change: one sentence stating the conventions (x/0 = 0; log y = log|y|, log 0 = 0; dimension 0 for a space that is not finite-dimensional, as D08 already says). `hh = Z.x ^ CH * Z.b` (`IndefScale.num`) confirms the right-hand side of (7).

### P14.S4.D01b (DEVIATION)

    def IsSplitBy aa F0 Λ := ∃ (f : Fin r → S.V) (L : Submodule (𝓞 E) S.V),
      (∀ a b, S.hT (f a) (f b) = 0) ∧ (∀ a b, S.hT (F0.e a) (f b) = if a = b then 1 else 0) ∧
      (∀ x ∈ L, ∀ a, S.hT (F0.e a) x = 0 ∧ S.hT (f a) x = 0) ∧ F0.z ∈ L ∧ Λ = latSpan aa F0.e ⊔ L ⊔ latSpan (fun a => (aa a)⁻¹) f

The print said "isotropic f_0, ..., f_{r_S-1}", which only gives the diagonal a = b. Now "⟨f_α, f_β⟩ = 0 for all α, β".

    def Agree δ M p := (M p).OK ∧ δ p ≠ 0 ∧ (M p).L.cj = (D.s.atP p).cj ∧ (M p).L.O = (D.s.atP p).O ∧ (∀ y, (M p).L.psi0 y = (D.s.atP p).psiE (-(y * algebraMap _ _ (δ p)⁻¹))) ∧ (match of the splitting data)

Clause (8) omitted `(M p).OK`; now "which satisfies its admissibility condition" (the Ledger of D01b already says that this condition is named in words only). The other clauses agree: `LevelSubgroupCharacter` (5 conjuncts), `TypedRed` with `psi_ne`, `IsRowReps`, `ColSys` with `ColReps`, `IsReps`, `IsSFund`, `δ_pin`; `tO u u' = tOf (X.Fu u) (X.Fu u') Y.TR (Y.cs u) (Y.cs u') (Y.FN u) (Y.FN u')`.

### P14.S4.R03b.L3 (DEVIATION)

    theorem layeredAutomorphicData_exists_of_twoPasses : (∀ D : D7, Formalism.L2.Theta.VolTieG D → StandardLattice.VolumeEqMass₂ D) → ∀ KP Q Q', BaseCond KP → FirstG KP Q → ExportF KP Q → SecondG KP Q Q' →
      RecAtG (fun K D Y => FromCoreAt Q' K D Y ∧ DQ.TupUsedAt D ∧ DQ.TwAllAt D Y.nch Y.xd ∧ DQ.MtStableAt D)

`VolTieG` (`DefsReal.lean:51-56`) quantifies over all `W.SigOK` with the signatures of W place by place; `StandardLattice.VolTie` (the "normalised Haar volume" of P5.S3.R14 as used in W03 and R03b (b)) only over spaces of constant signature. The proof (`recAtG_of_two_passes`) uses the hypothesis once, as `h2v _ c'.real.vol`, and `lay_of_core`/`sizes_eq_count` use only its consequence at Y_0. So the conclusion "vol(Y_0) = mass(I_r)" of the printed hypothesis is a correct weakening, but its premise was the weaker tie, which asks for more points. Change: the hypothesis is asked at the points with the volume tie at all signatures (W11 (a)); the printed form is kept as a sufficient condition, by `VolTieG.volTie : VolTieG D → VolTie D`. The printed proofs of L3 and of R03b remain valid as they stand.

## 3. Notation and precision repairs of statements judged EXACT

- W02.L1: the "assumption" on j_R is `jEE_basis` (`PrincipalHermitianLattice.lean:42`), an axiom of every point; reworded.
- W04 (3): `sumA L = ∑ t : D.host.TT, L.aT t` stood as a sum over t in Top inside an inequality whose right side contains the rank t (`errG`: `(D.R.m : ℝ) * D.R.t * L.etaSz`); index renamed t'.
- W06: F was an element of M~_mu in (a) and the ledger `L.F j w` in (b); the element is now Phi.
- D01a: `FlagG.Xa F a = span (F.e '' {i | i.1 < a})` for every a in N; index renamed, "for alpha in N" added.
- D13a: basis `bV` written 𝔟_V.
- D16a: `stabMap_inj`; bound variable of the frame norm.
- R03a: coding component of the scale context written 𝔠.

## 4. NOT CHECKED

Every result was compared with its first Lean root and with the definitions named in the table. The following interiors were not unfolded (they are named in the statements and defined by other units, several of them in parts of the paper that are not yet written):

- O12: `RowsU`, `NumFacts`, `DivTied3`, `packageOfPrimitiveLinks`, `PassIn3`, `PrimRows3` (the content of the column rows and of the primitivity conditions).
- W04: `sizeBudget` (B_0), `EatC`, `EatI`, `hP`, `X''`, `FOrb`; W05, W07 to W10: `Conclusion5Sharp`, `Conclusion6`, `ColGeTw`, `PtilIntegral` against the texts of D16 to D21 (other chunk).
- W11: `ColsTiedSym`, `IsDS`, `IsFdeg`, `muG`, `cdScale`, `IsVolMeasG`. W12: `IoExt`, `OneMapRowR`. W16 to W18: `DivRows3G`, `DcPtG`, `IndefiniteRealisationJoin` (texts of O03 to O05).
- W19, W20, W23: `StandingHypotheses`, `StandingNumericalData`, `NeatKu`, `WuDecay`, `MeasTie`, `IsStdChar`, `MeasCompatψ`, `LocCompatX`, `LocTied`, and the index sets of `RowBig`, `RowNotScalar` against D04.
- W21: `CmpV`, `SysTw`, the ten `OrbitPlaces` conditions, `RecordCompatible`, `EntC`, `StdAt`, `StdRd`. W24: `HidaSetting`/`CountData` inside `CountIdempotentsClass`, `PLevT'`, `AllRows`, `LabelCountGoodInjective`, `AllJoinA`. W25: `ON` (three clauses counted, not compared with P13.S4.R01), `PassIn3`, `MIstar2`, `RowsHoldKap3`, `lcv`, `muMaxDef`. W26: the hypotheses of P11.S5.R11 and R12a.
- D01a: `genus`, `IsUnimodular`, `gmap`, `localization₂`. D01b: `Hfin`, `Gam`, `Ku`, `iotaF`, `Srat`, `IsRightTransversal`, `NinfU`, `NfinU`, `Loc.Model`, the equality `X.B.g = g_0 g_1`. D16a: `ColumnsAtT`, the wording "stabiliser multiple" for `GamMult`, `bTop`.
- R03a, R03b: the paper-side texts of P14.S2.R30aa to R30da were not compared with the definitions read here (`Core`, `Stages`, `Lay`, `RecOK`, `LedOK`, `LedPart`, `ChOK`, `ChGood`). R03b.L4 (iii): `ChOK` and the lemmas `places_ok`, `scale_sizes`, `hostBounds`.
- All statements cited from Parts V, VI, VII, VIII, XIII (not present in `tex/sections`): only the blueprint sketches were available.
