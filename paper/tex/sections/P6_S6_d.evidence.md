# Evidence for chunk P6_S6_d (units P6.S6.R27, R28, R29, R30, R32)

Conventions paragraph at the head of the chunk recalls the notation of P6.S6.R25 (not yet written by its chunk). Symbol
choices forced by C.1 / C.2 (to be harmonised with the writer of R25): additive character `c.ψ` -> $\psi_{\A}$; column
elements `ψ ∈ Col j` -> $\kappa$; coefficients `α i` -> $\lambda_i$ (channels keep $\alpha,\gamma,\beta$); twist index type
`𝒯` -> $\mathfrak S$; `m = 2n+2` -> $m=2\mathsf h+2$ ($n$ is fixed); `perF` -> $\mathcal P_j$, `perT` -> $\mathcal P_T$,
`two` -> $\Theta_j$, `integrand` -> $\mathcal I_j$, `liftS` -> $\vartheta_\omega$, `trc e f` -> $e*f$, `comb` -> $c\star$,
`biComb` -> $(c\boxtimes c')\star$. Laws are tagged (Com), (Tup), (Loc), (Real), (Val), (ValLast), (Ker), (Per), (Rd) for
the fields `com, tup, loc, real, val, last, ker, per, rd` of `GlobalTheory.SeeSaw.LawsX`, and (Two), (Step), (Last), (Main)
for `TwoX, StepX, LastX, MainX`. `IsQuotIntL1` is rendered "quotient integral", `Iter2` "iterated quotient integral".

## P6.S6.R27 (Density of archimedean transports) — with added lemmas R27.L1, R27.L2

Declarations read:
- `GlobalTheory.T.period_linear_relation_density_of_unfolding_steps` — STATEMENT-READ (wrapper; body `exact perF_rel_of_steps`).
- `GlobalTheory.SeeSaw.perF_rel_of_steps` — PROOF-READ (whole body); the written proof follows it step by step.
- `GlobalTheory.SeeSaw.DenseRel.{kill_of_itSpans, sepCont_sum, sepCont_smul, sepCont_add, sobCont_*, isContAut_multT}` — PROOF-READ.
- `GlobalTheory.Core.Mi.{SepCont, KVecP, ItSpans}`, `Formalism.IndefR.Mult.{DSModel, MultT, Mult, IsMultMap}`,
  `Formalism.IndefR.Links.{SmT, PolF}`, `Formalism.L2.Theta.{Sobolev₂, SmoothVec, dRep, lieAt}`, `PI.UpqRep.IsKFin` — definitions read.
- `GlobalTheory.Core.Mi.sepCont_per_rTrans` (= `GlobalTheory.T.besselPeriod_rightTranslate_sobolevSepContinuous`) — PROOF-READ; R27.L1 follows it.
- `GlobalTheory.Core.Mi.SepPer.per_add_bound`, `...mult_bound`, `...mult_mem_contLeft`, `...contLeft` — PROOF-READ.
- `GlobalTheory.Core.Mi.sobolev_unif_bound` — PROOF-READ at the level of its first lines; it calls `GlobalTheory.SobUnif.unif_model`
  (STATEMENT-READ; its body opens with a Baire-space / seminorm construction, i.e. Banach–Steinhaus, which is how R27.L1 Step 2 is written).
- `GlobalTheory.T.besselGroup_quotient_fundamentalDomain_cocompact` — STATEMENT-READ (used for the compact set Ω; cited in the
  text through P4.S3.R13c (a),(b)).
- `GlobalTheory.T.besselPeriod_linear_and_translationCombination` — STATEMENT-READ (its content is Step 1 of R27.L1).
- `GlobalTheory.Core.Mi.eq_zero_of_sepCont`, `GlobalTheory.Core.Mi.tprod_eq_zero_of_kFin_off` — PROOF-READ (induction on the set of
  non-K-finite places, reproduced in R27.L2).
- `GlobalTheory.KFiniteDense.eq_zero_of_kFin` — PROOF-READ (top level); its inputs `std_of_isDS`, `analyticAt_coef`, `orbit_eq_zero`,
  `GlobalTheory.TypeSum.Std.eq_zero_of_orbit` STATEMENT-READ. **Different route**: the archive proves the one-place statement by
  analyticity of K-finite vectors (A.6.2, `KFiniteAnalyticUJ`) + vanishing on the orbit + a translates argument; the paper instead
  quotes Harish-Chandra's density of K-finite vectors in the Fréchet space of smooth vectors (Wallach, RRG I, Ch. 1). Equivalent
  conclusion; editors may prefer to restore the archive's route.
- `GlobalTheory.Published.HarishChandraModules` — STATEMENT-READ (A.6.2).

Disagreements sketch/Lean: none of substance. The Lean statement quantifies over an extra hermitian space `W` that is never used;
omitted. The transports `It'` are from an arbitrary discrete-series model `M'` (as in the sketch).

Results used not in deps: P6.S6.R13 (Bessel periods), P6.S3.R01 (multiplicity spaces), standard facts (Banach–Steinhaus for
Fréchet spaces, Rudin FA Thm 2.6; density of K-finite vectors, Harish-Chandra).

STATEMENT PASS: `Comm.Is` -> (Com) (standard character, spanning of `It j` for j+1<m and of `ItT`); `Tup.Is.CC` -> coefficient spaces
lie in multiplicity spaces; `ItSpans` -> "every K-finite pure tensor lies in the span of It'(P, K-finite pure tensors)";
`SepCont` -> "separately Sobolev-continuous" (defined in R27.L1); `KVecP` -> K-finite pure tensor; `IsContAut` -> continuous and
left Γ-invariant; `Tup.perF` -> $\mathcal P_j$. No Lean identifier left in the printed statement.

Ledger: none.

## P6.S6.R28 (Double-step transport) — with added lemmas R28.L1 to R28.L6

Declarations read:
- `GlobalTheory.T.seeSaw_doubleStep_linearRelations_periods` — STATEMENT-READ (wrapper); `GlobalTheory.SeeSawStep.stepX_of_laws` —
  PROOF-READ (whole body); the main proof follows it.
- `GlobalTheory.SeeSawStep.{perF_comb, perF_smul, per_smul_left, per_smul_right, trc_smul, liftS_smul, rapidDec_smul}` — PROOF-READ.
- `GlobalTheory.T.seeSaw_periods_linearRelations_doubleStep` (wrapper) and `GlobalTheory.SeeSaw.VanMany.vanMany` — PROOF-READ; = R28.L6.
- `GlobalTheory.SeeSaw.VanMany.{quot_lin, iteratedQuotientIntegral_finite_linearCombination, invsupp}` — PROOF-READ (invsupp = R28.L4).
- `GlobalTheory.HandHom.hand_hom` — STATEMENT-READ (homogeneity of the hand-over function, used in R28.L4).
- `GlobalTheory.T.besselPeriod_double_step_iterated_quotient_integral` / `GlobalTheory.SeeSaw.Assemble.doubleStep_tuple` — PROOF-READ
  (first part of R28.L6); `GlobalTheory.Unf.LiftRapid.lift_conv_cont_growth` STATEMENT-READ (theta lift of a rapidly decreasing function is
  continuous automorphic).
- `GlobalTheory.T.quotient_integral_vanish_of_iterated_finite_integrals` / `GlobalTheory.VanCore.vanish` — PROOF-READ; = R28.L2.
- `GlobalTheory.CellInt.quotInt_finiteCells`, `GlobalTheory.T.quotientIntegral_vanish_of_commutingProduct`, `GlobalTheory.Grow.IsQuotIntL1.unique`,
  `GlobalTheory.QuotZero.left_and_zero` — STATEMENT-READ. **Proofs of R28.L1 (a), (c), (d) are written for this exposition** (Bruhat
  function, explicit cell witness, Fubini on A×B); they prove exactly the Lean statements (with unimodularity, which the Lean encodes by
  `IsInvInvariant`).
- `GlobalTheory.T.unitaryAdelic_inf_fin_split_periods_unimodular`, `GlobalTheory.Mem.AdelicGroupTop.adelic_unitary_topology`,
  `GlobalTheory.QuotZero.{jac_haar_inv, bes_haar_inv}` — STATEMENT-READ; R28.L3 gives a short standard justification (restricted product,
  algebraic subgroups, unimodularity of N ⋊ U), not the archive's proof.
- `GlobalTheory.ValMoveProof.valMove`, `GlobalTheory.RealTransSm.rTrans_eq_map` (σ_a = ⊗ π_τ(a_τ)), `GlobalTheory.SeeSaw.perSum_all`,
  `GlobalTheory.SeeSaw.rapidVal_of_cuspRapidDecay` — PROOF-READ; = R28.L5. (`GlobalTheory.RealEquiv.mult_realElt` STATEMENT-READ.)
- Definitions `GlobalTheory.SeeSaw.{ValX, TwoX, StepX, RdX, Tup.LocFin, Tup.integrand, Iter2}`, `GlobalTheory.Unf.DoubleStep`,
  `GlobalTheory.SeeSaw.{RapidVal, ValMove, PerSum}`, `GlobalTheory.Grow.{IsQuotIntL1, RapidDec}`, `GlobalTheory.SeeSaw.InCell` — read.

Disagreements:
- lean_roots lists `GlobalTheory.LocFlat.DoubleStep`; this is a **false resolution by the index**: the hypothesis `DoubleStep D` of the
  Lean root is `GlobalTheory.Unf.DoubleStep` (namespace `GlobalTheory.Unf` is opened; `LocFlat.DoubleStep` is an unrelated statement about
  contractions). The paper uses `GlobalTheory.Unf.DoubleStep` (= R20).
- The Lean statement has the four hypotheses `DoubleStep D`, `RapidVal D`, `ValMove D`, `PerSum D`. The paper keeps DoubleStep and RapidVal
  as hypotheses and proves ValMove and PerSum (R28.L5 (a)-(c)), as the archive does when it discharges them in R30 (`valMove`,
  `perSum_all`). The sketch's "DoubleStep (R34)" refers to the old numbering (= P6.S6.R20).

Results used not in deps: P6.S6.R13, P6.S3.R01, P6.S6.R16 (flattening map), P6.S6.R19 (linearity of the hand-over integrals), A.6.3 (in
R28.L5 (d) only), P6.S6.R25; standard measure theory (Folland §2.6 Bruhat functions, Fubini/Tonelli, uniqueness of Haar measure).

STATEMENT PASS: `StepX` unfolded to the displayed implication (coefficients c_V c_K c_K at stage j+2, level σ; c_I c_I at stage j, level
σ+1); `ValX` -> (Val): real kernel C independent of the twist with the finite-adelic iterated quotient integral identity; `TwoX` -> (Two);
`LocFin` -> (Loc) as in R28.L4 (i),(ii) and R28.L6; `RdX` -> continuity/automorphy and common central character of the rd; `RapidVal` ->
"every value of a member of a multiplicity space is rapidly decreasing"; `DoubleStep` -> "the double-step law of R20". No Lean identifier
in the printed statement.

Ledger: none (R28.L3 is justified by standard facts, not by the archive's proof; editors may wish to check it).

## P6.S6.R29 (Last two steps)

Declarations read: `GlobalTheory.T.seeSaw_lastTwoSteps_transport_linear_relations` (wrapper, STATEMENT-READ);
`GlobalTheory.SeeSaw.lastX_of_laws` — PROOF-READ (whole body); `GlobalTheory.SeeSaw.LastStepsX.{io_ioT, perT_comb, perF_smul, liftS_smul,
trc_smul, contAut_trc, contAut_emb, integrableOn_contAut}` — PROOF-READ (integrableOn_contAut calls
`GlobalTheory.CocompactParam.continuous_integral_param`, STATEMENT-READ: continuous Γ-invariant functions are integrable on the fundamental
domain of a compact quotient). Definitions `ValLastX, PerX, LastX, Tup.perT` read.

Disagreements: none. (The Lean uses `RapidVal` only to know that F(w) is continuous automorphic.)

Results used not in deps: P6.S6.R25 (definitions), P6.S6.R26 enters only through the hypothesis (Two).

STATEMENT PASS: `LastX` unfolded (j+2=m, coefficients c_V c_K c_K c_P on tails; c_I(j)c_I(j+1) on level-0 periods of io_j io^T_j F);
`ValLastX`, `PerX` as recalled in the proof. Ledger: none.

## P6.S6.R30 (Transport of relations across twists)

Declarations read: `GlobalTheory.SeeSaw.mainX_of_lawsX` — PROOF-READ (assembly: TwoX from R26, RapidVal from CuspRapidDecay, StepX from
R28 with `besselPeriod_double_step_unfolding_of_descent D (weil_data_descend D)`, `valMove`, `perSum_all`, LastX from R29);
`GlobalTheory.T.seesawTransportRelations_of_familyLaws` (wrapper); `GlobalTheory.SeeSaw.mainX_of_stepX_lastX`,
`GlobalTheory.SeeSaw.DoubleInd.{W, up_succ, up_mem, up_ind}` — PROOF-READ; `LawsX`, `MainX`, `Tup.{up, dn, cTop, cBot}` read.
`GlobalTheory.T.seeSawDoubleLiftCombination_of_laws` STATEMENT-READ (R26); its auxiliary inputs `seeSawWeilBiAction_commutes`,
`centralEigenTheta_isFockVector_bounded_degree`, `GlobalTheory.SeeSaw.LiftSumProof.liftSum` STATEMENT-READ. Note: `liftSum` is not a Lean
root of any unit; R26's writer should cover it (it is cited in R30 as part of R26).

Disagreements: none. Results used not in deps: P6.S6.R28.L5 (own lemma), P6.S6.R25.

STATEMENT PASS: `LawsX` -> the nine family laws of R25; `MainX` -> displayed implication with m=2𝗁+2, c_top(𝗁+1), up^{𝗁+1}, c_bot,
dn_{2𝗁+1}∘io^T_{2𝗁}, level 𝗁. Ledger: none.

## P6.S6.R32 (Place laws give the finite-integral laws) — Split: R32.L1 (definition), R32.L2, R32.L3, R32.L4

Split decided after reading the proof: L1 = definitions of the place-wise descriptions (`VCom`, `VCom.Is`, `VTup`) and of the twelve
place laws (`PlaceLaws` = `VForm, WeilOK, OffLaw, GSupp, GValue, VacLaw, TLaw, QLaw, QLast, QFin, CVEq, TopSph`) and of `Comm.VolLast`;
L2 = (Loc) (`locally_finite_of_tuple_conditions`); L3 = (Val) (`seeSaw_finiteIntegrals_doubleStep_value`, the tracing-queue item);
L4 = (ValLast) (`seeSawLastTwoSteps_doubleLiftPeriod_value`).

Declarations read:
- `GlobalTheory.SeeSaw.placeLaws_finiteIntegrals` — PROOF-READ (assembly).
- `Development/.../Definitions/LatticeFrames/PlaceLaws.lean` lines 1-291 read in full (all definitions of L1); also `InBig`, `InK`,
  `grpAt`, `grpOff`, `Vac`, `CombAt`, `comb`, `biComb`, `biLift`, `lastBi`, `BiVacAt`, `IsBiTheta`, `IsBiSmooth`, `Unf.contr`, `Comm.VolLast`.
- `GlobalTheory.FirstCells.locFin` — PROOF-READ (whole body, lines 158-339); helpers `latO_mono'`, `vac_mono`, `vac_smul`, `comb_smul'`,
  `real_le_off`, `grpOff_inf_le`, `split_off`, `comm_at` PROOF-READ; `exists_level`, `GlobalTheory.DisjComb.main`,
  `GlobalTheory.OffPlaceWeil.vac_off`, `GlobalTheory.T.unitaryFiniteAdelicGroup_split_finitePlaceSet`,
  `GlobalTheory.T.flatMap_handedFunction_vanishing_period_invariant` STATEMENT-READ.
- `GlobalTheory.ValFin.valX` — PROOF-READ (whole body); `ctr_indep`, `vac_of_all`, `trc_mapDomain`, `isReal_zero` PROOF-READ;
  `seeSaw_commonRealDatum_biTheta_vacuum_contraction`, `seeSawDoubleStep_finiteIntegral_collapse_twistPlaces` (dom 69),
  `seeSaw_iteratedIntegrand_vacuumForm_base_points`, `seeSaw_unfoldedData_eq_kernelData_at_level`,
  `exists_normalizedHaarPair_at_finitePlaces`, `heisenbergCombination_disjoint_places_commute_vacua` STATEMENT-READ.
- `GlobalTheory.SeeSawLastValue.valLast`, `left_side`, `right_side` — PROOF-READ; `GlobalTheory.T.lastTwoSteps_doubleLiftPeriod_eq_integral`,
  `GlobalTheory.FlatIndep.flat_indep` STATEMENT-READ.

Disagreements sketch/Lean: the sketch omits three hypotheses of the Lean root: `c.Is` (Com), `c.VolLast` (the "last volume tie": the
volume measure of V_{j+1} is the push-forward of that of X_{j+1} under the level-0 Jacobi embedding, j+2=m) and `v.Is` (admissibility of
the common place-wise description). The printed statement includes all three. The Lean proof also uses the laws `ContrLaw`, `FlatLaw`,
`BiAct`, `LastLaw`, `SeeLast`, discharged by theorems (`doubleStep_eq_two_thetaColumnLifts` = R21, `flatThetaMaps_converge_thetaFunctions`
= R16, `seeSawWeilBiAction_commutes` = R26 input, `Unf.LastSteps.lastLaw` = R23, `lastSeeSaw_thetaIdentity` = R22).

Results used not in deps: P6.S6.R16, P6.S6.R20 (hand-over function), P6.S6.R26 (Weil bi-action, via the deps of the Lean proof),
P6.S6.R13.

STATEMENT PASS (L1): every field of `VCom`, `VTup` and every clause of the twelve place laws is written out in R32.L1 (PL1)-(PL12) in
terms of: groups $G_{V,P}$ (`grpAt`), $G^P_V$ (`grpOff`), stabilisers $K_P(N)$ (`InK`), Heisenberg combinations and their support
(`comb`, `CombAt`), vacua (`Vac`), bi-vacua (`BiVacAt`), the contraction `ctr` (R21) and last-step kernel `lst` (R22), the double definite
lift `bl` = `biLift`, cells (`InBig`), normalised Haar measures (`IsNormAt`), the volume factor `kap`/`vr`. (PL2) (`WeilOK`) is summarised
by reference to the factorisations required in R21 and R22 rather than written out character by character — **editors: expand if
required** (fields `mid`, `last`, `tau` of `GlobalTheory.SeeSaw.WeilOK`). No Lean identifier remains in the printed statements.

Ledger entries (printed as remarks R32.L2a, R32.L3a, R32.L5):
1. R32.L2: facts (F1)-(F3) and the flattening-invariance step — entry points `GlobalTheory.FirstCells.split_off`, `GlobalTheory.FirstCells.comm_at`,
   `GlobalTheory.T.unitaryFiniteAdelicGroup_split_finitePlaceSet`, `GlobalTheory.DisjComb.main`, `GlobalTheory.OffPlaceWeil.vac_off`,
   `GlobalTheory.FirstCells.exists_level`, `GlobalTheory.T.flatMap_handedFunction_vanishing_period_invariant` (proofs not reconstructed).
2. R32.L3: (1) `GlobalTheory.T.seeSaw_commonRealDatum_biTheta_vacuum_contraction` (`GlobalTheory.VReal.v_real`, dom 16); (2)
   `GlobalTheory.T.seeSawDoubleStep_finiteIntegral_collapse_twistPlaces` (`GlobalTheory.DStepCell.cell_collapse`, dom 69, with
   `DStepSupp.main`, `DStepSuppSecond.integ_support`, `DStepLev.integ_lev`, `DStepOff.main`); (3)
   `GlobalTheory.T.seeSaw_iteratedIntegrand_vacuumForm_base_points`; (4) `GlobalTheory.T.seeSaw_unfoldedData_eq_kernelData_at_level`
   (`GlobalTheory.SeeSawRhs.unfolded_eq_kernel_data`). Assembly PROOF-READ; these four inputs STATEMENT-READ only.
3. R32.L4: `GlobalTheory.T.lastTwoSteps_doubleLiftPeriod_eq_integral` (left side as an integral over F_T; combines R22, R23) and input (1)
   above; assembly, `left_side`, `right_side` PROOF-READ.
Status of R32: established modulo ledger items 1-3; the largest open item is `cell_collapse`.

## Build

`python build_section.py .../P6_S6_d.tex --name P6_S6_d`: OK, **19 pages**, 0 undefined control sequences, 57 undefined references
(other chunks), 21 overfull boxes (max 59pt, cosmetic).

## REVIEW RESPONSES (referee, 23 Nov 2026)

The chunk was rewritten in place by the referee (backup of the draft: `paper/tex/build/scratch_P6_S6_d_referee/P6_S6_d.orig.tex`).
All units, labels, origin marks and \Lean lines kept (Lean lines of R28.L3 and R32.L1 extended). Statements changed were re-checked
against the Lean (`ValLastX.lean` and `PlaceLaws.lean` read in full; first roots by sig/src).

- M1 (PL2 summarised): fixed; (PL2) now states `WeilOK.mid`, `WeilOK.last`, `WeilOK.tau` clause by clause (existential characters
  χ_A, χ'_A, χ_z / χ_A, χ_z, χ'_S, χ_Υ, line Weil data, and the splitting characters of κω_j, κω_{j+1}, ω^Υ_j; L = L_{B_{j,0}}).
- M2 (PL7 last clause, PL9 "the analogue"): fixed; both written out from `TLaw` (last) and `QLast`.
- M3 (PL10 quantifier order): fixed; "for every k ∈ K^Q there is ϰ ≠ 0 ... for all vacua Ψ_1, Ψ_2 at Q (one ϰ for all of them)".
- M4 (lst, automorphic undefined): fixed; R32.L1 (c) defines ctr (via contr of R21) and lst(Ψ_1,Ψ_2)(u,·) = (Ψ_2∘ε_0) ⊠ Ξ[u,κ_{τ_j}(·)]
  from `Comm.lst`, `FinPl.lastBi`, `FinPl.kap`, `SkewGramHalfModule.ofAdj`, `HypDec.ext0` (read); "automorphic" (= `IsAutFun`) and
  "bi-vacuum at P" (= `BiVacAt`) defined in the conventions / R32.L1.
- M5 (law tags): fixed; tags are now R25's (com), (tup), (loc), (RealEq), (ValX), (ValLastX), (KerX), (PerX), (RdX); (TwoX), (StepX),
  (LastX) defined in the conventions paragraph.
- M6 (step-independence of flattening attributed to R16): fixed; cited as Ledger (5) of R32.L3a
  (`GlobalTheory.T.theta_flatMap_indep_unfoldingStep` / `FlatIndep.flat_indep`, statement-read; a possible reconstruction is
  indicated); R32.L2 no longer attributes the flattening step to R16 (it points to the ledger R32.L2a).
- M7 (multiplicity spaces, θ admissible): fixed; 𝓜(M,J,χ) defined in the conventions from `IsMultMap` ((M1), (M2), (M4), (M5) of
  P6.S3.R01 plus the level law for (J,χ)); "(C1) of P6.S3.R01" added to R27.L1 and R28.L5; R28.L5 (c) now assumes 𝐞 standard.
- m1 (notation): fixed; harmonised with R13/R25: 𝐞, 𝐞_B, A=A_{E^+}, U(V)(E), U(V)(A)_∞, U(V)(A)_f, Υ (for T), 𝗋_j (for rd_j, which
  clashed with \rd), ς (columns), B_{j,ρ}, J_{j,ρ}, perF_{j,ρ}, per_{j,ρ}, two_j, integrand_{j,σ}, perT, ℓ_ω, up_n, c_Top, c_Bot,
  comb, biComb, biLift, e_j(α), e^Υ(β), d_j(α,γ), CC_Υ, io^Υ_j, It_j(P)(·); R27.L1 and R28.L5 use the spaces (V,V_0,H,L) of R13 (f).
  The twist index set stays 𝔖 (R25's 𝒯 collides with the top set of C.2; editors: harmonise R25).
- m2 (letters): fixed; Ω → 𝖪 (R27.L1), ρ^J, ρ^B → μ^J, μ^B, Haar measures in R28.L1 (d), L2 renamed, scalar of the character laws
  → ϰ (R28.L4, PL1, PL10, R32.L2), volume factor κ_j(σ) → ϖ_j(σ), ε_{j,α}, ε^T_β → ẽ_{j,α}, ẽ^Υ_β, σ_a → π_M(a), W_k → Π_k.
- m3 (R28.L3 special case, thin proof): fixed; statement now in the Lean generality (every V, every hyperbolic decomposition, every
  orthogonal decomposition of its core; right invariance on G_{V,f}); proof follows the archive's route (U unimodular, N unimodular,
  conjugation preserves the Haar measure of N: `FlagModulus.map_conj_smallerUnitary_flagUnipotent_haar`, statement-read) with the
  modulus computed in the coordinates of R13 (d) (n_B(b) ↦ n_B(bk^{-1}), modulus |N(det k)|^{-ρ} = 1).
- m4 (R27.L2 one place): fixed; Peter–Weyl density argument written out; the unnecessary appeal to A.6.2 removed from the proof
  (hypothesis kept in the statement, as in Lean); route difference recorded in remark res:P6.S6.R32.rem.
- m5 (R28.L4 linearity of hand): fixed; hand_BF conjugate-linear, hand_FB conjugate-linear/linear (R13 (l), (m)); composite linear.
- m6 (R28.L2 reuse of a): fixed (a_0).
- m7 (R28 "linearity of f ↦ e*f"): fixed ("e_{j+2}(β)*R(a')f_i is continuous automorphic").
- m8 (R29 typo rd_m(β,·,y')): fixed (𝗋_m(β,ς',y')).
- m9 (𝔖 = ∅; missing PL1 in the collapse inputs): fixed in R32.L3, R32.L4 statements and proofs (C = 0 for 𝔖 = ∅); (PL1) added.
- m10 (ledger R32.L2a partly reconstructible): fixed; (F1), (F2) proved in the text (restricted product; H(u)H(u') =
  𝐞(½⟨u,u'⟩)H(u+u') with ⟨u,u'⟩ = 0 at disjoint places; (W2)); ledger keeps (F3) and the flattening step.
- m11 (proofs written for the exposition): fixed; remark res:P6.S6.R32.rem lists R28.L1 (a),(c),(d), the modulus computation of
  R28.L3 and the one-place step of R27.L2 (for Appendix B.2).
- m13 (implicit ranges/lattices in PL3, PL4; a in PL1): fixed (index convention at the head of (d); lattices of vacua fixed in the
  preamble of R32.L1; ϰ).
- m14 (R30 "its descent hypothesis"): fixed ("in the formalization it is derived from the descent of Weil data, R15").
- (PL11) totality convention: the Lean `VCom.vr` divides reals (x/0 = 0); now stated, with the remark that under admissibility the
  volumes are positive and finite.
- Overfull boxes: long formulas displayed; 21 overfull boxes, max 50pt (draft: 21, max 59pt).

Not repaired (outside this chunk): R25 (chunk c) omits `Comm.Is.inf` (θ admissible) from (com) and uses 𝒯 for the twists; R16 does
not state the step-independence of the flattening maps (now ledger (5) of R32.L3a). Evidence status unchanged otherwise: the five
ledger inputs of R32.L3a, the two of R32.L2a and `lastTwoSteps_doubleLiftPeriod_eq_integral` remain STATEMENT-READ.

Final build: `python build_section.py .../P6_S6_d.tex --name P6_S6_d`: OK, 23 pages, 0 undefined control sequences, 67 undefined
references (other chunks), 21 overfull boxes (max 50pt).


## CLOSURE (closing editor, job P6_S6_d, 30 Nov 2026)

Ledger remarks before: 3 (`res:P6.S6.R32.L2a`, `res:P6.S6.R32.L3a`, `res:P6.S6.R32.L5`). After: 0. The three labels are kept;
L2a and L3a are retitled "Formal sources of ...", L5 "Dependencies of R32". Backups of the file before the closing edit:
`paper/tex/build/scratch_close_P6_S6_d/P6_S6_d.midedit.tex` (after the first edits), `P6_S6_d.prebreaks.tex`.

Per Ledger item:

1. R32.L2a, (F3) = `GlobalTheory.FirstCells.exists_level`. Kind (3). Read: `FirstCells.exists_level` (STATEMENT-READ; its body
   calls `GlobalTheory.CompactOpenIntegers.exists_level`, PROOF-READ at top level: lattice compact open, `level` gluing three
   commuting place groups by idempotents, conjugation by b; children `level`, `lattice` STATEMENT-READ). Action: one sentence in
   (F3) of the proof of R32.L2 with pointer.
2. R32.L2a, vanishing of the flattening invariant under R_J = `GlobalTheory.T.flatMap_handedFunction_vanishing_period_invariant`.
   Kind (4) (short). Read: `GlobalTheory.FlatRInv.vanish_invariant` PROOF-READ (decomposition `jac_decomp`, flat law `equiv`,
   `opA_eq_zero_iff`); `GlobalTheory.FinPl.FlatLaws`, `IsFlatBF`, `IsFlatFB` (definitions read); `FlatLawsDuality.flatBF_equiv`,
   `flatFB_equiv` PROOF-READ; `GlobalTheory.T.besselToJacobiFlatSchwartz_equivariant` STATEMENT-READ (= the equivariance proved in
   P6_S6_c, Step 1 of R18 / its lemma R18.L1, label not yet in the label index). Action: new fact (F4) in the proof of R32.L2
   (equivariance + injectivity of phase, Heisenberg operator and Weil operator); the Cells step now cites (F4).
3. R32.L3a (1), real kernel = `GlobalTheory.T.seeSaw_commonRealDatum_biTheta_vacuum_contraction`. Kind (4). Read:
   `GlobalTheory.VReal.v_real`, `real_of`, `vac_union`, `biTheta_app` PROOF-READ; `GlobalTheory.ContrComb.contr_comb_main`
   PROOF-READ at top level (children `theta_contraction_isBiSmooth` (dom 20), `theta_contraction_quasi_periodic_rational`,
   `extendByZero_*_mem_core_lattice` STATEMENT-READ); `GlobalTheory.LastBiTheta.isBiTheta_lastBi`, `GlobalTheory.DisjComb.main`
   STATEMENT-READ; definitions `IsBiTheta`, `IsBiSmooth`, `IsBiVac`, `Comm.IsReal`, `IsLatVac`, `latO`, `IsSplitIdem` read.
   Action: new Lemma R32.L6 (with the definition of a bi-theta kernel), cited in R32.L3 (i) and R32.L4.
   Consequential fix: the definition of "vacuum at P" in R32.L1 was a simplification of the Lean `Vac` (`IsLatVac`: H(2u) for u in
   the lattice group `latO`, and H(u) for u in the image of a split idempotent); rewritten to match the Lean and R25's
   "lattice vacuum" (needed for the union argument in R32.L6).
4. R32.L3a (2), the collapse = `GlobalTheory.T.seeSawDoubleStep_finiteIntegral_collapse_twistPlaces` (dominated subtree 68). Kind
   (4), structured proof. Read: `GlobalTheory.DStepCell.cell_collapse` PROOF-READ (lines 33-181); its eight integrand lemmas
   STATEMENT-READ through their `T.` wrappers; `GlobalTheory.DStepCell.LeftOne.main`, `GlobalTheory.DStepOff.main`,
   `GlobalTheory.DStepLev.integ_mul_level`, `GlobalTheory.DStepSuppSecond.integ_support` (first 70 lines) PROOF-READ;
   `GlobalTheory.FinPl.HandInv` (definition) and `GlobalTheory.FinPl.HandInvPf.handInv` PROOF-READ with `handBF_heis`,
   `pairKer_heis`, `handFB_smul_om`, `per_flag`, `flatFB_source` (first 60 lines) PROOF-READ; `GlobalTheory.Unf.FB.UnipAct.flatFB_flagN`
   PROOF-READ; `GlobalTheory.Unf.LinkPoint.link_point`, `GlobalTheory.T.jacobiToBesselFlat_intertwines_weilAction`,
   `GlobalTheory.T.flatSchwartz_targetUnipotent_conj_besselCharacter`, `GlobalTheory.T.doubleMixedModel_valueAtZero_equivariant`,
   `GlobalTheory.T.integral_quotient_eq_integral_factor_quotient` (prover `GlobalTheory.CollapseFactor.collapse_factor`, not read),
   `GlobalTheory.T.unitaryFiniteAdelicGroup_split_finitePlaceSet`, `GlobalTheory.T.exists_latticeStabilizer_twist_and_level_away`
   STATEMENT-READ. Action: new Lemmas R32.L7 (quotient integrals over a product of place groups; proof written for this exposition,
   Fubini/Haar-uniqueness argument, recorded in res:P6.S6.R32.rem), R32.L8 (invariance of the hand-over function under R_J and R_B;
   proof follows `handInv`, with the three flattening equivariances (E1) [cited from R18 + link identities of R19 (c)], (E2), (E3)
   [sketched from the mixed-model formulas (M1)-(M4) of R17.L1, as in the formalization]), R32.L9 (eight invariance and support
   properties of the twisted integrand, from (PL1)-(PL4), (F4), R32.L8 and R21 (c)), R32.L10 (the collapse, from R32.L7 and R32.L9,
   following `cell_collapse`). R32.L3 (ii) now cites R32.L10.
5. R32.L3a (3), base points = `GlobalTheory.T.seeSaw_iteratedIntegrand_vacuumForm_base_points`. Kind (3). Read:
   `GlobalTheory.VMove.seeSaw_iteratedIntegrand_vacuumForm_base_points_alt` PROOF-READ. Action: the identity
   integrand(ap_1b, a'p_2b') = sc(j)sc(j+1)J(p_1,p_2) (J the twisted integrand of R32.L9) written out (from (PL1)), right translation of witnesses; pointer.
6. R32.L3a (4), kernel data = `GlobalTheory.T.seeSaw_unfoldedData_eq_kernelData_at_level`. Kind (3). Read:
   `GlobalTheory.SeeSawRhs.unfolded_eq_kernel_data` PROOF-READ (its `FlatLaw` and `BiAct` hypotheses are unused). Action: the chain
   (PL5) -> product combinations (F2) -> (PL7) -> (PL1) for d_j written out in R32.L3 (ii); pointer.
7. R32.L3a (5), step independence of flattening = `GlobalTheory.T.theta_flatMap_indep_unfoldingStep`. Kind (3). Read:
   `GlobalTheory.FlatIndep.flat_indep`, `flatAt_indep`, `evalAt_indep`, `mixT_indep_quasi`, `volU_eq` PROOF-READ;
   `GlobalTheory.ValFin.ctr_indep` PROOF-READ. Action: one sentence in R32.L3 (i) (periodic integrands over fundamental domains,
   uniqueness of covolume-one Haar measure and of the unit datum); pointer. R32.L4 refers to it.
8. R32.L4 inline ledger and R32.L5: `GlobalTheory.T.lastTwoSteps_doubleLiftPeriod_eq_integral`. Kind (4). Read:
   `GlobalTheory.LastRed.main` PROOF-READ; `LastRed.val_zero`, `liftS_trans`, `liftS_contAut`,
   `integral_automorphic_rankZeroWittEmbedding`, `GlobalTheory.WeilSrc.om0_ext0_eq_om_emb0_of_isWeilDatumO`,
   `GlobalTheory.T.seeSawWeilBiAction_commutes` (= `BiAct`, definition read) STATEMENT-READ. Action: new Lemma R32.L11 (five steps:
   translations of lifts, R23, level-0 transport and the last volume tie, R22, commutation of the Weil bi-action), cited in the
   left side of the proof of R32.L4. The commutation of the Weil bi-action is cited as law (i) of res:P6.S6.R26.ledger (open there
   at the time of this pass); it is not a routine pointer.

The summary remark R32.L5 is rewritten as "Dependencies of R32" (all inputs, including the dependence on R26.ledger law (i)).
The proof of R32 no longer says that the bi-action enters (ValX) (`unfolded_eq_kernel_data` discards `BiAct`); it enters (ValLastX)
through R32.L11.

Statements changed: R32.L1 (definition of vacuum at P). Statements added: R32.L6, L7, L8, L9, L10, L11. For each the first Lean
root is on its \Lean line; hypotheses as in Lean (R32.L6 (b) carries (PL2) as in `v_real`; R32.L7 states that both volumes are
positive and finite, so the Lean x/0 convention is not used; R32.L9, R32.L10 carry (PL1), (PL2), (PL3), (PL4), (PL10) as in Lean,
the contraction and flattening laws being R21, R16; R32.L11 carries (PL2), (com), the last volume tie, (tup), with the last law and
the last seesaw identity being R23, R22).

### DELEGATED TO THE FORMALIZATION (new pointers of this pass)

- `GlobalTheory.FirstCells.exists_level` — STATEMENT-READ (top of prover read) — compact-open product of lattice stabiliser and level groups.
- `GlobalTheory.T.flatMap_handedFunction_vanishing_period_invariant` — PROOF-READ — equivariance plus injectivity.
- `GlobalTheory.T.besselToJacobiFlatSchwartz_equivariant` — STATEMENT-READ — citation of the equivariance proved for R18 (not routine; proved in P6_S6_c).
- `GlobalTheory.ContrComb.contr_comb_main` — PROOF-READ (top level) — continuity/differentiation under the integral, periodicity, levels.
- `GlobalTheory.VReal.biTheta_app`, `GlobalTheory.VReal.vac_union`, `GlobalTheory.VReal.real_of`, `GlobalTheory.DisjComb.main` — PROOF-READ / STATEMENT-READ — finite sums of Heisenberg translates; union of vacua at disjoint place sets.
- `GlobalTheory.LastBiTheta.isBiTheta_lastBi` — STATEMENT-READ — tensor rules of R21.L1 applied to the last kernel.
- `GlobalTheory.Unf.LinkPoint.link_point` — STATEMENT-READ — matrix identity (also used in R19 (c)).
- `GlobalTheory.FinPl.HandInvPf.flatFB_source`, `GlobalTheory.T.jacobiToBesselFlat_intertwines_weilAction`, `GlobalTheory.T.doubleMixedModel_valueAtZero_equivariant`, `GlobalTheory.Unf.FB.UnipAct.flatFB_flagN` — PROOF-READ (partly) / STATEMENT-READ — mixed-model computations parallel to R18.L1, sketched in (E2), (E3) of R32.L8.
- `GlobalTheory.FinPl.HandInvPf.handBF_heis`, `pairKer_heis`, `handFB_smul_om`, `per_flag` — PROOF-READ — (W2), phase cancellation, changes of variables.
- `GlobalTheory.ChainOnto.setIntegral_fd_mul_right`, `GlobalTheory.Core.Mi.per_rTrans` — STATEMENT-READ — right translation of integrals over fundamental domains (unimodular groups).
- `GlobalTheory.T.doubleStepIntegrand_rightInvariant_first_offLevel`, `..._second_offLevel`, `..._first_fixedLevel`, `..._second_fixedLevel` — STATEMENT-READ (provers `DStepOff.main`, `DStepLev.integ_mul_level` PROOF-READ) — (PL3), (PL1) character law, bilinearity.
- `GlobalTheory.DStepSupp.main`, `GlobalTheory.DStepSuppSecond.integ_support` — STATEMENT-READ / PROOF-READ (partly) — the argument is written in R32.L9 (iv), (viii); pointer for the bookkeeping.
- `GlobalTheory.T.unitaryFiniteAdelicGroup_split_finitePlaceSet`, `GlobalTheory.T.exists_latticeStabilizer_twist_and_level_away` — STATEMENT-READ — restricted-product splitting; compact open groups along Q.
- `GlobalTheory.FlatIndep.flat_indep`, `GlobalTheory.ValFin.ctr_indep` — PROOF-READ — uniqueness of covolume-one and unit measures.
- `GlobalTheory.T.seeSaw_iteratedIntegrand_vacuumForm_base_points` — PROOF-READ — (PL1) and right translation.
- `GlobalTheory.T.seeSaw_unfoldedData_eq_kernelData_at_level` — PROOF-READ — algebra with (PL5), (PL7), (PL1).
- `GlobalTheory.LastRed.liftS_contAut`, `liftS_trans`, `val_zero`, `integral_automorphic_rankZeroWittEmbedding`, `GlobalTheory.WeilSrc.om0_ext0_eq_om_emb0_of_isWeilDatumO` — STATEMENT-READ — continuity of lifts, change of variables, level-0 transport along isometries.

### Editors' items (evidence file)

- "Conventions ... (not yet written by its chunk)", symbol harmonisation with R25: dismissed (R25 exists; the conventions paragraph cites it; evidence-only text).
- R27.L2 "editors may prefer to restore the archive's route": dismissed (route difference recorded in res:P6.S6.R32.rem; proof complete).
- R28.L3 "editors may wish to check it": dismissed (proof present, referee m3 repaired).
- (PL2) "editors: expand if required": already applied by the referee (M1).
- 𝔖 versus 𝒯 in R25: dismissed for this file (the conventions paragraph states the change); request to P6_S6_c.
- `liftSum` not a root of any unit (R26): concerns P6_S6_c; not applicable to the printed text here.
- Review "not repaired (outside this chunk)": R16 step independence is now handled in R32.L3 (i) by a routine sentence and pointer.

### Build

`python build_section.py .../P6_S6_d.tex --name P6_S6_d_close`: OK, 33 pages (was 23), 0 undefined control sequences, 0 multiply
defined labels, 107 undefined references (other chunks); every \cref resolves in the file or in the label index; 46 overfull boxes
(max 86pt).

## EDITORIAL, 2 DEC 2026

Job ED6_c. No Appendix A entry to cite (list A empty).

Requests applied (from P6_S6_c, passes 1 and 2):
- Proof of res:P6.S6.R30, input (1): "enter as in res:P6.S6.R26 and its ledger" replaced; the three auxiliary inputs are now cited as res:P6.S6.R26.L2 (commutation of the Weil bi-action, Lean GlobalTheory.SeeSaw.BiAct, proved by GlobalTheory.SeeSaw.biAct_all), res:P6.S6.R26.L4 (Fock property, GlobalTheory.SeeSaw.CenFock / CenFockPf.cenFock) and res:P6.S6.R26.L3 (d), (e) (lift-sum law, GlobalTheory.SeeSaw.LiftSum / LiftSumProof.liftSum). Checked against `rhq sig GlobalTheory.SeeSaw.twoX_of_laws` (hypotheses BiAct D, CenFock D, LiftSum D) and `rhq src` of the three predicates. No sentence calls R26 conditional any more.
- Proof of res:P6.S6.R32.L11, step (5), and remark res:P6.S6.R32.L5: the removed label res:P6.S6.R26.ledger (law (i)) replaced by res:P6.S6.R26.L2 (b) (commutation), with (a) (bi-theta preserved) and (c) (joint continuity) named in the remark.
No numbered statement changed. Build P6_S6_d_ed2: 0 undefined control sequences, 0 multiply defined labels.
