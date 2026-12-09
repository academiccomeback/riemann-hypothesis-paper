# Statement audit C2P8_a (2 Dec 2026)

Scope: 47 results in P8_S2_a, P8_S4_b, P8_S4_c, P8_S4_d, P8_S4_f, P8_S4_g, as they stand after the closing pass of 1 Dec 2026. Each printed statement was compared with the first Lean name of its `\Lean{...}` line (signature and source through `analysis/rhq.py`, `analysis/rhx.py`), with the structures and predicates it names unfolded. A result is EXACT only where it was unfolded; otherwise NOT CHECKED.

Verdict policy. An omitted conjunct of the Lean root is a DEVIATION and is fixed by adding the clause. A printed statement that is an instance or specialisation of the Lean root, with the instance's hypotheses implied, is EXACT. A printed statement stronger than the root counts as EXACT only where the extra part is proved in the printed proof or is a direct consequence of it (noted in the table).

Totals: 47 audited; 33 EXACT, 7 DEVIATION, 4 WRONG, 3 NOT CHECKED. 11 statements corrected (P8_S4_c, P8_S4_d, P8_S4_f). 4 Ledger remarks added.

Builds after correction (`build_section.py ... --name <key>_audit`): P8_S4_c, P8_S4_d, P8_S4_f all OK, 0 undefined control sequences, 0 multiply defined labels (undefined references only to other sections). P8_S4_d overfull boxes unchanged (the same 3 as build `P8_S4_d_g`); P8_S4_f has one overfull box more than build `P8_S4_f_g` (63 against 62).

## Table

| # | id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|---|
| 1 | res:P8.S2.R05.L4 | PI.SchurPlaces.Geo.geomB_of | EXACT | printed form is stronger (normal-position hypothesis, all h); proved | none |
| 2 | res:P8.S2.R05.L5 | PI.SchurPlaces.nfRat | EXACT | - | none |
| 3 | res:P8.S2.R05 | Formalism.L2.SG.Closed.KppOffC_holds | EXACT | (c), (d) printed in a stronger form, proved | none |
| 4 | res:P8.S4.R16.L8 | ...P.MAx3.H.NormalFormTwo | EXACT | N_{d,l} over all of H, q <= l: a valid generalisation | none |
| 5 | res:P8.S4.R16.L9 | ...P.MAx3.I4.normal_form_two_bounded | EXACT | - | none |
| 6 | res:P8.S4.R16.L10 | ...P.MAx3.R.core_SS | EXACT | - | none |
| 7 | res:P8.S4.R16.L11 | ...P.factor_exists | EXACT | unused Lean hypotheses dropped; the proof uses only P.OK and the model level | none |
| 8 | res:P8.S4.R16.L5 | ...P.induction_imports | EXACT | constants sqrt(176e^7+2e^14), e^12, e^3 checked | none |
| 9 | res:P8.S4.R16.L6 | ...P.family_imports | EXACT | - | none |
| 10 | res:P8.S4.R21.L20 | ...P5.Kfp.diagonal_transfer_action | EXACT | C(w)* = C(w-bar) stated (stronger), proved | none |
| 11 | res:P8.S4.R21.L21 | ...P.spectral_two_by_two | EXACT | kappa-part of normal_form_actual, a consequence | none |
| 12 | res:P8.S4.R21.L7 | ...P5.kappaFibrePos | EXACT | weaker hypotheses, valid | none |
| 13 | res:P8.S4.R21.L8 | ...P5.topDensNonnegOfKappa | EXACT | - | none |
| 14 | res:P8.S4.R21.L22 | ...P.bessel_integral_domain | DEVIATION | a.e.-strong-measurability conjunct of JF.JDom left out | clause added; Ledger rem:P8.S4.R21.L22.ledger |
| 15 | res:P8.S4.R21.L9 | ...P5.HerGenC | EXACT | - | none |
| 16 | res:P8.S4.R21.L23 | ...P5.HerA.pairAt_t_adj_cpt' | DEVIATION | compact-support hypothesis worded so that it could be read as vanishing on all of G or with separate sets; Lean: both vanish off one compact K in {G>0}, at points of the last-level G | hypothesis reworded |
| 17 | res:P8.S4.R21.L10 | ...P5.HerA.adjTop_cpt | EXACT | - | none |
| 18 | res:P8.S4.R21.L24 | ...P.level_transport_hermitian | EXACT | - | none |
| 19 | res:P8.S4.R21.L14 | ...P.level_transport_hermitian | EXACT | - | none |
| 20 | res:P8.S4.R21.L25 | ...P5.HerD.hermitian_level_zero_positive_rank | EXACT | - | none |
| 21 | res:P8.S4.R21.L26 | ...P.CutSE.expansion_l2_of_open_estimates | EXACT | - | none |
| 22 | res:P8.S4.R21.L15 | ...P5.HerD.StepExp0 | EXACT | - | none |
| 23 | res:P8.S4.R21.L16 | ...P5.HerC.stepFormCptAll_of | DEVIATION | StepDens conjunct of HerC.StepFormCptAll left out | clause (c) added; Ledger rem:P8.S4.R21.L16.ledger |
| 24 | rem:P8.S4.R27.D4.RR | ...MA.Qset (with D.vLet, D.vecV, D.orbJ) | WRONG | gamma taken in G cap Omega (empty for local points); choices and the zero case of V(p) not stated; D_j^{-1} at D_j=0 | V(p) clause rewritten; x/0 convention stated |
| 25 | rem:P8.S4.R27.anconv | ...P.WeakDominationMajorants.Orb.orbit (with B.lam, B.kap, B.aDil, B.Ph, B.regBracket, B.betaInfTau) | WRONG | junk value 0 of non-integrable integrals and of R_D off (0,inf)^2 silently used | conventions stated |
| 26 | res:P8.S4.R27.L13 | ...P.hermitian_haar_invariance | EXACT | instance i=0, (1,1) of Q.HermHaar; z, z' vestigial | none |
| 27 | res:P8.S4.R27.L14 | ...P.normalisation_unique_every_setting | DEVIATION | (ii)(2) integrability of the regularised average left out; (ii)(3) "measurable" where Lean has a.e. measurable; a.e.-q integrability in JCont left out | (ii)(2), (ii)(3) corrected |
| 28 | res:P8.S4.R27.L12 | ...B2.LemmaBAny | DEVIATION | PairingAdjointness conjunct left out | clause added to (b); Ledger text added to rem:P8.S4.R27.L12.ledger |
| 29 | res:P8.S4.R27.L15 | ...P.CutMP.Gauge.GC.rotation_K_invariance_holds | NOT CHECKED | (ii) not unfolded; (i), (iii) match | none |
| 30 | res:P8.S4.R27.L2 | ...P.CutMP.Gauge.GCore | EXACT | GCore plus Capelli gauge | none |
| 31 | res:P8.S4.R27.L16 | ...P.CutMP.jDHatOpQQ_of_opA_opR_residue_splitting | EXACT | one C large enough dominates Lean's Cc, Cg | none |
| 32 | res:P8.S4.R27.L4 | ...P.CutMP.JDecayTrQQ | EXACT | - | none |
| 33 | res:P8.S4.R27.D7 | ...KB.Pl (with Top.dH, Top.wPt) | WRONG | d_H printed as a real square root of a possibly negative number, w_pt as a quotient by possibly 0 | sqrt and x/0 conventions stated |
| 34 | res:P8.S4.R07.L15 | ...P.PBC.pbc_blockLatV | EXACT | dual-lattice clause true by trace duality, stronger than BlockLatV; its proof pointer (lat_facts) does not state it (see note) | none |
| 35 | res:P8.S4.R07.L14 | ...P.PBC.sumFormOfLoc | EXACT | - | none |
| 36 | res:P8.S4.R07.L16 | ...P.top_positive_semidefinite (part (ii): theorem_P_module_compact_support) | DEVIATION | (ii) "admissible set of words" undefined; the level hypothesis needs every word good at every level | (ii) hypothesis rewritten |
| 37 | res:P8.S4.R07.L17 | ...P.vector_valued_types (part (ii): pt_poly) | WRONG | (ii) dropped the hypothesis KB.CptCoef (H vanishes near {G=0}) | hypothesis added |
| 38 | res:P8.S4.R07.L18 | ...P.limit_of_module_forms (KB.FormLimit; TL.TopLiftExists3) | DEVIATION | (i) CptCoef conjunct of the truncations left out; (ii) IsTopLift2 for (L, st) left out | (i), (ii) completed; Ledger rem:P8.S4.R07.L18.ledger |
| 39 | res:P8.S4.R07.L6 | ...KB.BuiltBounds2Cpt | EXACT | - | none |
| 40 | res:P8.S4.R07.L5 | ...P.jct_parts_loc_cpt | EXACT | - | none |
| 41 | res:P8.S4.R07.L7 | ...P.RealInputsCompactSupport.real_inputs_closed_compact_support_of | EXACT | - | none |
| 42 | res:P8.S4.R31.L2 | ReciprocityTheory.ChartRestriction.DS.Mult1.TopH.minorsOn_of_DD | EXACT | - | none |
| 43 | res:P8.S4.R31.L3 | CompanionTheory.WaveGrid.WAt.weighted | NOT CHECKED | hypotheses KFinSmooth, CoefEig, PhZero, BetaInfZero of WAt.weighted not shown discharged; inner predicates not unfolded | none |
| 44 | res:P8.S4.R31.L4 | ReciprocityTheory.ChartRestriction.DS.Xi.ch_of | EXACT | - | none |
| 45 | res:P8.S4.R31.L5 | ReciprocityTheory.ChartRestriction.DS.Xi.aAll_of | EXACT | - | none |
| 46 | res:P8.S4.R31.L6 | ReciprocityTheory.ChartRestriction.DS.Xi.bAll_of | EXACT | - | none |
| 47 | res:P8.S4.R31 | GlobalTheory.BpDiscreteSeriesTwoInputs.pointwise_bound_discreteSeries | NOT CHECKED | statement too large to unfold in this batch | none |

("..." stands for `Formalism.FourierDecayAlt.`.)

## Details: DEVIATION

### res:P8.S4.R21.L22 (P8_S4_c)
Lean: `P.bessel_integral_domain : JF.JDom`. `JF.JDom` (StatementJF.lean:64-77) is a conjunction. First: for all unit Lie words u, v with |u|+|v| <= m and every g in `Om k r D.z D.z'`, the map p |-> rho_p(dLR(u,v)F)(g) is `AEStronglyMeasurable` for `D.μSS`. Second: an integrable dominating function b on each compact K in Om. The printed statement gave only the domination. Change: added "Moreover, for every g in G cap Omega^+ and all such L_u, R_v, the map (h,n,h',n') |-> I_{u,v}(g;h,n,h',n') is almost everywhere strongly measurable for m_W x m_N x m_W' x m_N". The printed proof does not treat measurability: Ledger `rem:P8.S4.R21.L22.ledger` (supply through continuity of the integrand in (h,n,h',n')).

### res:P8.S4.R21.L23 (P8_S4_c)
Lean: `P5.HerA.pairAt_t_adj_cpt'` (CsliceContinuous.lean:99-112), hypothesis `hK`: there is a compact K in {g : 0 < GGl g} such that for all g in `Glev P.k P.r (Fin.last P.r)` with g not in K, Phi c g = 0 and Psi c g = 0. The printed hypothesis did not make clear that one K serves both functions, or that vanishing is asked only at points of the last-level group. Change: "let Phi, Psi in F satisfy Phi(c,g) = Psi(c,g) = 0 for all g in G_r minus K, for some compact set ...". The proof is unaffected.

### res:P8.S4.R21.L16 (P8_S4_c)
Lean: `P5.HerC.stepFormCptAll_of` proves `P5.HerC.StepFormCptAll` (StepFormCptAllOfStepFormAll.lean:67-77), whose conclusion is `StepDens ... ∧ FormInt ...`. The printed lemma gave only the FormInt part. Change: inserted (c): for i < r there are a continuous phi on C and a constant C with phi = P^w_i(Phi,Psi;c) on C^x, |phi(y)| <= C(1+|y|)^{-4}, and integral of phi = B^w_i(Phi,Psi;c). The printed proof does not prove (c). It is step (T4) of the proof of res:P8.S4.R21, through L14, L15, L13, and does not depend on L16. Ledger `rem:P8.S4.R21.L16.ledger`.

### res:P8.S4.R27.L14 (P8_S4_d)
Lean: `P.normalisation_unique_every_setting` with components `B.LemmaB`, `B2.IntNormB`, `B.Unfold`, `B.JCont`. (ii)(2): the Lean component asserts that p |-> w1-hat(lambda_z(n)) w2-hat(-lambda_z'(n')) Phi_D(F,F';p) is mu_S-integrable and gives its integral. The paper had "integrating ... equals", which under the junk-integral convention says less. (ii)(3): `B.Unfold` asserts `AEMeasurable` in tau on (0,inf)^2, where the paper said "measurable". `B.JCont` also asserts, for a.e. q, mu_S-integrability of p |-> (rho_p F)(g_q), which was left out. Changes made in (ii)(2) and (ii)(3). The analytic proofs of L14 are already recorded as open in `rem:P8.S4.R27.L12.ledger`, so no new Ledger was added.

### res:P8.S4.R27.L12 (P8_S4_d)
Lean: `B2.LemmaBAny` (WeylElementCommutesLevelOne.lean:464-472) concludes `IntF ∧ PairingContinuityBound ∧ (beta = c·betaInf on C^A_5) ∧ PairingAdjointness D A ∧ AdjointnessPolynomialCoefficients D A`. `B.PairingAdjointness` (StatementB.lean:337-344): for UU with `IsStableOpen` (UU = O cap GV with O open, stable under S_z x S_z'), `SmoothCoef UU Θ`, `Commutes D UU Θ`, and F, F' of class C^{ord Θ+5} on GV with `SuppIn UU`, `InCC A 5` for F, F', ΘF, Θ†F', and `IntClause`, one has beta(ΘF,F') = beta(F,Θ†F'). The printed (b) had only the polynomial-coefficient form (AdjointnessPolynomialCoefficients). Change: "Moreover ..." clause added to (b). The proof does not state this clause, though it follows from L14(iii) and (d) as in the end of Step 3. A paragraph was added at the start of `rem:P8.S4.R27.L12.ledger`.

### res:P8.S4.R07.L16 (P8_S4_f)
Lean (part (ii)): `P.theorem_P_module_compact_support : JC.ThmPModuleOfActualCpt` (StatementJCCpt.lean:26-47). It takes `admitted : List C.Letter → Prop` with lengths <= N, A >= Auser P0 N + 1, mm >= mmUser P0 N, and the per-level hypothesis: for every j there are X, mu, L, st with `P5.IsData ... l0` and `P5.WordOK ... st l0 (D.positionted w)` for every admitted w. The paper's "admissible set of words" was not defined. It also stated the level hypothesis without the word-goodness requirement, and gave the size of A, m_0 in terms of N only. Change: (ii) now quantifies over sets A of words of length <= N for which, at every level, data of Theorem P at level l0 exist with every word good, and A, m_0 are large in terms of the parameter and N. The proof is unaffected.

### res:P8.S4.R07.L18 (P8_S4_f)
(i) Lean: `KB.FormLimit` (RealInputsClosedAdmissibleSettings.lean:290-302) concludes `(∀ n, CptCoef p.T.base (cut n • cutF ...)) ∧ ∀ i w ..., Tendsto ...`. `KB.CptCoef` means smooth on GV, bounded support in GV, and vanishing where Gf < ε for some ε > 0. The first conjunct was left out. (ii) Lean: `TL.TopLiftExists3` (StatementTL.lean:13-21) gives Θ with `KB.IsTopLift2 P l0 Bs L st Θ ∧ KB.InDDplus2 P l0 Bs Cb Θ`. The paper had only "a top lift in D+", without IsTopLift2 tying Θ to the given L, st. C_b = 11 checked. Changes: (i) clause on η_n F_{v,ϑ} added; (ii) "a top lift Θ for these level data and start (in the sense of D7(a)) which lies in D+". The proof does not address the (i) clause; it is `P.PBE.cutCpt` in Lean. Ledger `rem:P8.S4.R07.L18.ledger`.

## Details: WRONG

### rem:P8.S4.R27.D4.RR (P8_S4_d)
Lean: `D.vecV` and `D.orbJ` take γ in `B.GV` (the group G) with `Zhat γ = D.ptMatN p`. The paper required γ in G cap Ω, where Ω is the set where all minors D_l are non-zero. `D.ptMatN` of a local point is block anti-diagonal, so D_l(γ) = 0 for some l, and no γ in G cap Ω exists. The definition as printed made V(p) = 0 for every p. In addition, γ and the normalising θ are chosen by `Classical.choose`. θ must make the integrand integrable, and V(p) is 0 when no such θ exists. Neither fact was stated. `D.vLet` uses Dmin⁻¹ with the Lean convention x/0 = 0, and the paper did not say so. Changes: the convention for D_j(g)^{-1} at D_j(g) = 0 is stated after the letter-operator display; V(p) now reads "there is γ in G ... for a fixed choice of such a γ ... θ a fixed choice ... for which the integrand is μ_S-integrable; if no such θ exists, V(p) = 0 (the formalization makes both choices by the axiom of choice ...)". The proof is unaffected: the remark is a definition.

### rem:P8.S4.R27.anconv (P8_S4_d)
Lean: `B.lam`, `B.kap`, `B.aDil`, `B.Ph`, `B.regBracket`, `B.betaInfTau`, `B.betaInf`. The formulas otherwise match. The Bochner integrals in `B.Ph` and `B.betaInfTau` are 0 for non-integrable integrands, and `B.regBracket` is 0 off (0,inf)^2. The printed definitions used these values silently. Since β_D, β_∞ are then defined for all F, F', the printed definitions read as ordinary integrals do not define the same objects. Change: a sentence stating both conventions.

### res:P8.S4.R27.D7 (P8_S4_d)
Lean: `Top.dH w p e ρ = Real.sqrt (wPt p ^ |w| * (cW e ρ).re)` and `Top.wPt p = normSq (det Zhat p) / ptG p`. `Real.sqrt` of a negative number is 0, and division by 0 is 0. The paper wrote (w_pt^{|w|} Re c_w)^{1/2} and |det Ẑ|²/G_v with no convention, which is undefined (or a different value) when Re c_w < 0 or G_v(p) = 0. Change: d_H = (max(0, w_pt^{|w|} Re c_w))^{1/2}, with w_pt = 0 when G_v(p) = 0, and the conventions named.

### res:P8.S4.R07.L17 (P8_S4_f)
Lean (part (ii)): `P.VandermondePolynomialIntegral.pt_poly` (SmoothOnHOfLoc.lean:33-41) has the hypothesis `hG : KB.CptCoef Bs G` (smooth on GV, bounded support, and G vanishes where Gf < ε for some ε > 0). Its proof uses this through `cpt_left`. The printed (ii) assumed only "compactly supported smooth H", which drops the condition that H vanishes near {G = 0}. Change: "... vanishing at every g in G_{k,r} with G(g) < ε for some ε > 0". The printed hypothesis is still an instance of CptCoef, being compactly supported smooth. The proof is unaffected.

## NOT CHECKED
- res:P8.S4.R27.L15: part (ii) (the Gauge transition chain) was not unfolded. Parts (i) and (iii) match `GC.rotation_K_invariance_holds` / `Gauge.gauge_*`.
- res:P8.S4.R31.L3: `WAt.weighted` carries the hypotheses KFinSmooth, CoefEig, PhZero, BetaInfZero. I did not establish that the printed hypotheses discharge them, and the inner predicates were not unfolded.
- res:P8.S4.R31: the statement was not unfolded in this batch.

## Note (no change)
res:P8.S4.R07.L15: the dual-lattice clause is true by trace duality and is stronger than `PBC.BlockLatV`. The printed proof attributes it to `lat_facts`, which does not state it, so that pointer is imprecise. I left the statement unchanged because the clause is true.
