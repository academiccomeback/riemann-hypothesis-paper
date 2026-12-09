# Statement audit CL8_a (results changed or added by the closing editor, 30 Nov 2026)

Scope: 48 labels in P8_S2_a, P8_S2_b, P8_S3_b, P8_S4_b, P8_S4_c, P8_S4_d, P8_S4_f, P8_S4_g, P8_S5_a.
Lean source: E:/Riemann Hypothesis/lean-archive/lean/src (read only), queried with analysis/rhq.py (sig/src).
Each printed statement was compared with the first root on its \Lean line (and, where the root only packages
a predicate, with that predicate's definition).

Totals: 48 audited; 42 EXACT, 6 DEVIATION, 0 WRONG. All 6 deviations corrected in the .tex; no correction
needed a change of proof beyond renaming one symbol, so no Ledger remark was added and nothing needs proof repair.

Recompiled (build_section.py):
- P8_S2_a --name P8_S2_a_audit: OK, 28 pages, 0 undefined control sequences, 0 multiply defined labels.
- P8_S2_b --name P8_S2_b_audit: OK, 13 pages, 0 undefined control sequences, 0 multiply defined labels.
- P8_S4_d --name P8_S4_d_audit: OK, 33 pages, 0 undefined control sequences, 0 multiply defined labels.

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| res:P8.S2.R04.L7 | Formalism.L2.SG.Pf.Level.ratLevi_holds | DEVIATION | content matches RatLevi (explicit eta, nu = gamma eta^-1); but W_u named the subspace U_u^perp while the standing data of the section fix W_u as a function (fault d) | subspace renamed W^circ_u in the statement and, consistently, in the proofs of L7, L8 (W' = W^circ_{u'}) and R05.L4 |
| res:P8.S2.R04.L8 | Formalism.L2.SG.Pf.SlabCount.countC_holds | EXACT | stronger form (explicit constant) | none |
| res:P8.S2.R04.L9 | Formalism.L2.SG.Pf.RegroupPf.frame_congruence_holds | EXACT | (b) stated for all columns, as in Lean | none |
| res:P8.S2.R05.L2 | term_function_const | EXACT | prints a subset of the TermFun conjuncts plus inSFun_all; all proved | none |
| res:P8.S2.R05.L3 | Formalism.L2.SG.Pf.IdMeet.idMeetKeyC_holds | EXACT | NeatKu hypothesis discharged in Lean by neatKu_full; (d) for all u,u' | none |
| res:P8.S2.R05.L4 | PI.SchurPlaces.Geo.geomB_of | DEVIATION | the basis in (a) was "constructed in the proof": object of the statement not defined in it | basis defined in the statement (classes of w_{u,v,b} - x, x in X(F_u)_v, via (NP2)/(NP1)) |
| res:P8.S2.R06.L1 | Formalism.L2.SG.NormCut.levi_mul | EXACT | - | none (see NOT CHECKED note) |
| res:P8.S2.R06.L2 | Formalism.L2.SG.NormCut.colFree_steps | EXACT | matches colFreeAll | none |
| res:P8.S2.R06.L3 | Formalism.L2.SG.Pf.SatGramActL.left_action_three_families | EXACT | U acts by left multiplication; four parts all in Lean | none |
| res:P8.S2.R06.L4 | Formalism.L2.SG.RowsConc.normExpSatTied_holds | EXACT | stronger: adds T_deg and replaces the tie by the hypotheses of R04 (justified in the remark) | none |
| rem:P8.S2.R06.L4.form | (no Lean line; describes normExpSatTied_holds) | DEVIATION | said the tie is used for integrability of ph; Lean uses level normalisation and WuDecay | wording corrected |
| res:P8.S3.R11.L13 | Formalism.FourierDecayAlt.A5.TTStep | EXACT | - | none |
| res:P8.S3.R11.L14 | Formalism.FourierDecayAlt.P.A5x9.countId | EXACT | - | none |
| res:P8.S3.R11.L15 | Formalism.FourierDecayAlt.P.A5x8.card_iso_big | EXACT | - | none |
| res:P8.S4.R16.L7 | Formalism.FourierDecayAlt.P.model_words | EXACT | - | none |
| res:P8.S4.R16.L4 | Formalism.FourierDecayAlt.P.model_frame_analytic | EXACT | unchanged since audit_P8_c | none |
| res:P8.S4.R16.L5 | Formalism.FourierDecayAlt.P.induction_imports | EXACT | unchanged since audit_P8_c | none |
| res:P8.S4.R16.D6 | Formalism.FourierDecayAlt.Fr.FrameData | EXACT | unchanged since audit_P8_c (fixed there) | none |
| res:P8.S4.R21.L19 | Formalism.FourierDecayAlt.P.frame_of_admissible_word | EXACT | FrameAll; LevelData at r = 0, nabla* relations via star | none |
| res:P8.S4.R21.L10 | Formalism.FourierDecayAlt.P5.HerA.adjTop_cpt | EXACT | unchanged since audit_P8_d | none |
| res:P8.S4.R21.L11 | Formalism.FourierDecayAlt.P5.waveSiteAll | EXACT | unchanged since audit_P8_d | none |
| res:P8.S4.R21.L16 | Formalism.FourierDecayAlt.P5.HerC.stepFormCptAll_of | EXACT | unchanged since audit_P8_d | none |
| rem:P8.S4.R27.anconv | (no Lean line) | EXACT | every object defined; no Lean identifier stands for a definition | none |
| res:P8.S4.R27.L7 | Formalism.FourierDecayAlt.P.WeakDominationMajorants.Orb.orbit | EXACT | - | none |
| res:P8.S4.R27.L8 | Formalism.FourierDecayAlt.JF.JDom | EXACT | - | none |
| res:P8.S4.R27.L9 | Formalism.FourierDecayAlt.P.PBE.cutF_inCC | EXACT | - | none |
| res:P8.S4.R27.L10 | Formalism.FourierDecayAlt.P.CutMP.JfS.SymbolNil | EXACT | - | none |
| res:P8.S4.R27.L11 | Formalism.FourierDecayAlt.P.CutMP.SmoothTransferRegularity.GRegJ | EXACT | - | none |
| res:P8.S4.R27.L12 | Formalism.FourierDecayAlt.B2.LemmaBAny | DEVIATION | (a): c, c' named the bounds while c is also the integration variable of g_{c,zeta}, dc in the same sentence (fault d) | bounds renamed M, M' |
| res:P8.S4.R27.D7 | Formalism.FourierDecayAlt.KB.Pl | DEVIATION | (c): i is the level index in D7 and also the imaginary unit in exp(2 pi i ...) (fault d) | imaginary unit written \mathrm i |
| rem:P8.S4.R27.D4.RR | (no Lean line; describes the built-place Gram kernel) | DEVIATION | b denoted both the block start and the factor b(p); i both the level and the imaginary unit in i^{s-1}; start index convention not said | block start renamed \mathsf j with its indexing stated; \mathrm i for sqrt(-1) |
| res:P8.S4.R07.L9 | Formalism.FourierDecayAlt.P.third_polynomial_prime_combine | EXACT | - | none (see NOT CHECKED note) |
| res:P8.S4.R07.L10 | Formalism.FourierDecayAlt.P.positivity_of_module | EXACT | - | none |
| res:P8.S4.R07.L11 | Formalism.FourierDecayAlt.P.gram_at_built_place | EXACT | Lean hypothesis PtGSpec not printed: it is proved (Dx1.ptGSpec) | none |
| res:P8.S4.R07.L12 | Formalism.FourierDecayAlt.P.latticeHerglotzBound_statement | EXACT | - | none |
| res:P8.S4.R07.L13 | Formalism.FourierDecayAlt.P.invariantMeanExists | EXACT | - | none |
| res:P8.S4.R07.L14 | Formalism.FourierDecayAlt.P.PBC.sumFormOfLoc | EXACT | Lean's GridsOK hypothesis unused; C4 = max(A,B) | none |
| res:P8.S4.R31.L1 | ReciprocityTheory.ChartRestriction.DS.Mult1.stBePos | EXACT | structural facts printed are proved | none |
| res:P8.S4.R31.L2 | ReciprocityTheory.ChartRestriction.DS.Mult1.TopH.minorsOn_of_DD | EXACT | hypotheses discharged in theoremM_of | none |
| res:P8.S4.R31.L3 | CompanionTheory.WaveGrid.WAt.weighted | EXACT | extra Lean hypotheses discharged in wave_bessel_period_threshold | none |
| res:P8.S4.R31 | GlobalTheory.BpDiscreteSeriesTwoInputs.pointwise_bound_discreteSeries | EXACT | (F2) matches OneBesselTor (res:P8.S5.R14.L6 (a)) | none |
| res:P8.S5.R03.L8 | PI.CntNotPosW.totPos_of_flags | EXACT | all embeddings, as in Lean | none |
| res:P8.S5.R03.L9 | terms_at_point_finite | EXACT | - | none |
| res:P8.S5.R03.L10 | Formalism.L2.SG.Pf.LocOrbSumPf.localOrbitSum_holds | EXACT | finite support, as in Lean | none |
| res:P8.S5.R03.L2 | Formalism.L2.SG.Pf.DensLoc.DensAllAt | EXACT | - | none |
| res:P8.S5.R03.L6 | Formalism.L2.SG.Pf.Coef.rowsDatumP_of_deep | EXACT | - | none |
| res:P8.S5.R03.L7 | Formalism.L2.SG.DataCut.dom_points | EXACT | - | none |
| res:P8.S5.R03 | Formalism.L2.SG.Pf.Coef.rowsDatumP_of_deep | EXACT | (N5): Zhat = hT(F_a, F'_b) as in Lean Zhat | none |

## Details (DEVIATION)

### res:P8.S2.R04.L7 (P8_S2_a.tex line 126)
Printed: "W_u = U_u^perp" and "p_u : V -> W_u". The standing data of the section (line 11) fix W_u as the
function of the setting, used as W_u(x) throughout (lines 54, 217, 228-231, 259-279, 424-439).
Lean (Formalism.L2.SG.Pf.Level.ratLevi_holds, HermitianETransportInvariant.lean:1758-1841, proving RatLevi X u):
the orthogonal complement is an internal object of the proof and carries no name clashing with the setting's
function; the conclusion is eta in Gamma(u), nu rational in N(u), gamma = nu eta, as printed.
Change: the subspace is W^circ_u (with a parenthesis saying it is not the function W_u), in the statement and in
the proofs that use it: L7 (lines 133, 135), L8 proof "W' = W^circ_{u'}" (line 250), R05.L4 proof (line 402).
No other file cites res:P8.S2.R04.L7.

### res:P8.S2.R05.L4 (P8_S2_a.tex line 381)
Printed (a): "with the orthonormal basis (bar w_{v,b})_{b<k} constructed in the proof"; the matrices M_v(h)
of the statement are taken in this basis, so the statement used an object defined only in the proof.
Lean (PI.SchurPlaces.GeomB, SchurCoreA.lean:72-82, the predicate proved by geomB_of): exists C v unitary such
that for all unitary M v there is h in pointwiseStabilizerInfinite with
X.piU u h (X.tensU u x) = X.tensU u (fun v => X.piLoc u v (M v) (x v)) and
X.piU u' (q⁻¹ h q) (X.tensU u' x) = X.tensU u' (fun v => X.piLoc u' v (C v * M v * (C v)ᴴ) (x v));
the matrices are read in the (C9) frames w_{u,v,b}, i.e. in the classes of w_{u,v,b} - x_b of the proof.
Change: (a) now defines bar w_{v,b} as the class of w_{u,v,b} - x for any x in X(F_u)_v with
w_{u,v,b} - x in (V_t^perp)_v (exists by (NP2); independent of x by (NP1)), w_{u,v,b} the frame of (C9).
The proof constructs exactly these vectors; it is unchanged except for the W^circ_u rename.

### rem:P8.S2.R06.L4.form (P8_S2_b.tex line 236)
Printed: the proof "uses the tie only to obtain the integrability of ph and the decay statement (b) of
res:P6.S6.R43e, which are the hypotheses of res:P8.S2.R04".
Lean: ConcTie (RowsConc.lean:57-64) = X.LevelSubgroupNormalized ∧ NeatKu ∧ duC ∧ DstC ∧ WuDecay X ∧
Integrable X.ph ... ∧ ... ∧ TFrameAt D. normExpSatTied_holds (DiagCLC.lean:12-22) uses hT only through
FoldOKC_outright D X Y w hT.1 hT.2.2.2.2.1 and absConvTied_of_full (RowsConc.lean:257-263), which again uses
only hT.1 and hT.2.2.2.2.1; FoldOKC (PoincareConstantEq.lean:75-78) is
X.LevelSubgroupNormalized → WuDecay X → FoldOK X u Y.hK. So the components used are the level normalisation
and WuDecay; Integrable X.ph is not used.
Change: "the integrability of ph" -> "the level normalisation"; "which are the hypotheses of" -> "which are among
the hypotheses of ... (the level normalisation being part of its level conditions)".

### res:P8.S4.R27.L12 (P8_S4_d.tex line 293)
Printed (a): "c, c' >= 0 with ||g||^A ||(L_u R_v F)(g)|| <= c ... : int_Q w ||J_F(g_{c,zeta})||^2 dc dzeta < inf ...
|beta_D(F,F')| <= C_D c c'": c is at once a bound and the integration variable (fault d).
Lean (Formalism.FourierDecayAlt.B.PairingContinuityBound, StatementB.lean:329-333):
exists C, for all F F' (c c' : ℝ), InCC A 5 F → InCC A 5 F' → CCle A 4 F c → CCle A 4 F' c' →
normSq D F ≠ ∞ ∧ normSq D F' ≠ ∞ ∧ ‖beta D F F'‖ ≤ C * c * c' (the integral is inside normSq, no clash).
Change: the bounds are M, M' (three places); g_{c,zeta}, dc unchanged. The proof (outline) does not use the names.

### res:P8.S4.R27.D7 (P8_S4_d.tex line 467)
Printed (c): "against exp(2 pi i sum_v 2 Re(sigma_v(l^vee) c_v)/g)", while D7 uses i as the level index
(lines 474-487: "(i,", "i <= ..."). The fault is notational only (fault d); the content of (c) was not changed.
Change: exp(2 pi \mathrm i ...).

### rem:P8.S4.R27.D4.RR (P8_S4_d.tex line 116)
Printed: "each entry t of a block of size s starting at b is multiplied by (g/2pi)^{2r+3-2b-s} i^{s-1}", with
b(p) the normalising product and i the level, both in the same sentence (fault d); the start index convention
was not stated.
Lean: S6.nuBlock r i s = 2r+3-2i-s (PrimeToDifferent.lean:84); the standardised entry is
((g/(2π))^(nuBlock r b s)) * Complex.I^(s-1) * t (ToStdAppend.lean:11, ToStdAppendBlk.lean:50), the
standardisation is D.toStd r g 1 P (first block starts at index 1, AeNeZeroComplex.lean:37), and the next block
starts at b + ptSize (SecondDefectNonneg.lean:15).
Change: block start renamed \mathsf j, "the blocks of p occupying consecutive indices from 1 on in order",
exponent 2r+3-2j-s, and \mathrm i^{s-1} with \mathrm i = sqrt(-1).

## NOT CHECKED
- res:P8.S2.R06.L1 (a): the group property of the Levi-label map was compared with levi_mul only at the level of
  the statement shape; the identification of the paper's label group with the Lean carrier was not traced to its
  definition. NOT CHECKED.
- res:P8.S4.R07.L9-L14 use the local statements defined in the paragraph before L9 (P8_S4_f.tex lines 249-276;
  not in scope). Their match with the Lean predicates LiftLoc, GermLoc, LL, LG was checked only partially
  (shape of the bounds, not every constant). NOT CHECKED beyond that.
