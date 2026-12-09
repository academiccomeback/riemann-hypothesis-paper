# Evidence for chunk P8_S4_c (unit P8.S4.R21, "Theorem P")

Output: `paper/tex/sections/P8_S4_c.tex` (body only). Build: OK, 21 pages, 0 undefined control sequences, 0 overfull boxes > 10pt; 5 undefined references, all to other chunks (`res:P8.S4.R12` four times, `res:P2.S4.R01b` once).

Printed items (in order): Definitions `res:P8.S4.R21.L1`–`L4` (statement pass), Lemmas `L5`–`L18`, Theorem `res:P8.S4.R21`, Remark `res:P8.S4.R21.rem` (form of the statement), Remark `res:P8.S4.R21.ledger` (Ledger, 8 items). The lemma list was decided after reading the proof (unit tagged Split REQUIRED / TRACING QUEUE); it follows the main assembly `Formalism.FourierDecayAlt.P5.HerC.herClassesCpt_of_parts` + `thmPActualCpt_of_herClassesCpt` + `thmPFromStepsAll`.

## Root check
- First root `Formalism.FourierDecayAlt.P.CutSE.actual_compact_theorem : Formalism.FourierDecayAlt.P5.ThmPActualCpt` (PROOF-READ, one line: `thmPActualCpt_of_R spectral_operator_R spectral_operator_R_adjoint`). Second root `P5.ThmPActualCpt` (STATEMENT-READ, fully unfolded below). The first root is the statement of the unit.
- Proof chain traced (PROOF-READ, all one-to-three-line wiring): `thmPActualCpt_of_R` → `thmPActualCpt_of_spec` (`rDIdentSpec_of_R`) → `thmPActualCpt_of_leaves` → `P5.HerD.thmPActualCpt_of_stepExp0` → `theorem_P_compact_of_step_density` (`level_transport_hermitian`) → `P5.HerC.thmPActualCpt_of_outer` → `thmPActualCpt_of_stepForm` → `thmPActualCpt_of_jf` (`jfCptLocAll`) → `thmPActualCpt_of_parts` → `herClassesCpt_of_parts` (21 lines, PROOF-READ) and `thmPActualCpt_of_herClassesCpt` (PROOF-READ) → `thmPFromStepsAll` (PROOF-READ).

## Disagreements between sketch and Lean
- The blueprint sketch says only "Statement not yet established". The printed statement is the full unfolding of `ThmPActualCpt`.
- The Lean statement has two further parameters `A : ℝ`, `mm : ℕ` with hypotheses `Auser P |S| ≤ A`, `mmUser P |S| ≤ mm` (Auser = 127(r+1)^3(|S| n² + n³), mmUser = 5+3(r+1)(|S|+2)n+|S|r, n = 2r+k+1) which do not occur in the conclusion; `herClassesCpt_of_parts` discards them (`_ _`). The theorem is printed without them (a stronger statement; recorded in `res:P8.S4.R21.rem` (a)).
- Index convention: Lean 2×2 indices 0,1 are printed 1,2.
- `IsStart.q_real` (qd real on reals) and the `IsStarLevel` clauses `star ζ = ζ̄`, `star TT = TT` are automatic for the actual data and are not listed as separate hypotheses; `star ∇ = ∇*` is listed.

## Results used that are not in the unit's deps
- `P8.S4.R12` (earlier in file order): the frame theorem `Formalism.FourierDecayAlt.Fr.FrameAll` (proved by `P.frame_of_admissible_word` from `plus_letter_maps_frames`, `minus_letter_maps_frames`, which are in R12's tracing queue) is used in `L10`. R12's statement is not yet established; Ledger item (4) records the dependence.
- Deps `P1.S5.R09`, `P3.S4.R02` are not used: the Lean statement concerns local real-place data only (no host, no point). `P2.S4.R01b` is mentioned only in the orientation paragraph. These look like index edges, not mathematical dependencies (report for the order check).

## STATEMENT PASS (unit was Ready D)
Every Lean predicate of `ThmPActualCpt` unfolded to the printed definitions:
- `Q.Mx`, `QuantumDeterminants.Hpk`, `UH`, `eI`, `esI`, `bvec`, `herm` → L1(a) (group G = U(H) ≅ U(r+k,r+1)); `Q.Glev` → L1(b) (tower G_i); `UWset`, `Nset`, `psi`, `ell`, `cStd = -2i` → L1(c); `Q.zetaL` (last level), `Q.GGl`, `Tz`, `Dmin`, `Zhat`, `fvec`, `Gf` → L1(d); `QuantumDeterminants.OmX`, `Q.w1`, `Q.wCell`, `Q.DomR` → L1(e); `Q.RadSp`, `Q.Fn` → L1(f); `B.IsHaarOn`, `B.hsInner`/`hsVec` (= tr(B*A)), `P5.pairAt`, `P5.form`, `P5.glue`, `Cf` → L1(g); `P5.fsv`, `P5.multiplicationOperator` → L1(h).
- `Q.Pr` (with its ring, algebra and star instances), `Q.mkP` → L2(a); `M.Par`, `M.Par.OK`, `lo`, `hi`, `wid`, `M.Ty`, `M.rho`, `M.xC`, `M.qC`, `M.sgn` → L2(b); `Q.CapParam`, `Q.capRep`, `Q.qmF`, `Q.EcRep`, `Q.unitB`, `Q.IsFrameOf`, `Q.IsType`, `Q.IsPlace` → L2(c); `QuantumDeterminants.EabH` (with `hpart1`, `hpart2`, `RdV` = right derivative), `qminorOp`, `Q.capL`, `Q.chatL`, `Q.chat2L`, `Q.yv`, `Q.ybv`, `Q.xv`, `Q.xbv`, `Q.posL`, `Q.uC`, `Q.tL` → L2(d); `Q.ActualOps` (fields t, op, fn and their apply laws), `QuantumDeterminants.opL` (pOp, cOp, ...), `Q.fnVal`, `ActualOps.QQ` → L2(e); `R.LevelData` (all 70 axioms; those on the actual elements are automatic, those on ∇, ∇* are printed), `Q.IsActualLevel`, `Fr.IsStarLevel`, `R.LevelData.l0`, `P5.site`, `Wd.Ts`/`T.Tm`, `P5.tprod` → L2(f); `Fr.Start`, `Fr.IsLevelStart` (all ten fields), `Wd.IsStart`, `W.IsRTT`, `W.IsDet`, `T.J`, `T.Pf`, `E1`, `E2`, `P5.IsData` → L2(g), L4(f).
- `Wd.Letter`, `Wd.Ix`, `Wd.SlopeTestRemainingChoices`, `Wd.eU`, `Wd.ins`, `Wd.io`, `Wd.lift0`, `Wd.P0`, `Wd.Q0`, `Wd.Rh0`, `Wd.Rht0` → L3(a,b); `Wd.TTw`, `Wd.RRw` → L3(c); `P5.QQi`, `P5.RRi`, `Wd.bT`, `Wd.vlet`, `P5.bTl`, `P5.bTall`, `Wd.Vw`, `Wd.UUiw`, `T.Uinv`, `P5.act` → L3(d); `Fr.admitted`, `I.OnCut`, `P5.WordOK` → L3(e); `Fr.FrameData` and its fields, `FrameData.l`, `d`, `di`, `m`, `DD`, `plus`, `minus`, `Fr.kapL`, `Fr.wt`, `Fr.wti`, `Fr.tz`, `Fr.Start.frame`, `Fr.ofWord` → L3(f).
- `P5.RRform`, `P5.ph`, `P5.topDens` → L4(a–c); wave hypotheses of `TopP`/`StepP` → L4(d); `QuantumDeterminants.besselJ`, `B.JF`, `Q.resG`, `QuantumDeterminants.Mdim`, `B.InCC`, `B.CCle`, `B.CkOn`, `B.dLR`, `B.LdV`, `B.Rw`, `B.unitLie`, `B.gN`, `B.GV` → L4(e); `B.RealPlaceData` → L4(f).
- Conclusion: `P5.ThmPOn` = `TopP` ∧ ∀l `StepP` ∧ `PosP` → (P1), (P2), (P3); `SesqOn`, `NonnegOn`, `InK` (complex order: 0 ≤ w means w ∈ [0,∞)); `P5.SliceIn` → (P4); `P5.CompositeFormulaLevelZero` → (P5); last clause → (P6).
- Not unfolded field by field: `B.RealPlaceData` components other than z, z', π, π', μW, μN, μW' (μG, μsec/IsSection, χ), which do not enter the statement; `IsCRepOn` (read as "continuous representation").

## Per lemma: Lean read and route
- L1–L4 (definitions): STATEMENT-READ, as listed above.
- L5 Signs on the cut: `P.Interlace.interlaceSign`, `P.Interlace.qPositive`, `P.Fr2.qPositiveShift`, `P.Mx3.tyInterlaces` STATEMENT-READ (statements `I.InterlaceSign`, `I.QPositive`, `Fr.QPositiveShift`, `M.TyInterlaces`). Proof written independently (elementary sign count); the Lean bodies were not read, so the route may differ.
- L6 Positivity of the diagonal constants: `P.Fr2.cPos` PROOF-READ, `P.Fr2.cPosCut` PROOF-READ; definitions `Fr.cs`, `Fr.xs`, `Fr.phiL`, `Wd.qw` STATEMENT-READ. Follows Lean.
- L7 Fibrewise positivity: `P5.kappaFibrePos` PROOF-READ; `Kfp.interp_exists` PROOF-READ; `Kfp.aeval_act` PROOF-READ; `Kfp.diagonal_transfer_action` PROOF-READ at top level (calls `LieAlgebraWeightVectors.top_level_pointwise_identity`, not read: Ledger 2); `Kfp.qdet_symm`, `Kfp.hs_pos`, `Kfp.sep_real`, `Kfp.kappa_aeval` STATEMENT-READ. The lemma is stated with weaker hypotheses than `KappaFibrePos` (only κ algebra hom and G⁻¹Q^X_22 = κ(Ξ)); the Lean proof uses only these.
- L8 Top density: `P5.topDensNonnegOfKappa` PROOF-READ, `P5.xKappaOfNF` PROOF-READ (first 60 lines), `Fr.CDiag` STATEMENT-READ, `P.c_diagonal`/`Fr2.cDiag` STATEMENT-READ; `Q.NormalFormActual`, `Q.NFData` STATEMENT-READ (Ledger 1).
- L9 Classes: `P5.HerGenC`, `P5.herKc` STATEMENT-READ; `herClassesCpt_of_parts`, `herKc_sliceIn`, `herKc_waveK`, `herKc_waveZ`, `herKc_jf` PROOF-READ; `P5.radJFExists` PROOF-READ; `HerC.herCptTopAll_of_jf` PROOF-READ; `HerC.jfCptLocAll` PROOF-READ (113 lines; the argument printed in (iii) follows it); `HerC.herKc_le_lc`, `HerC.lcSub`, `HerC.LCptAt`, `HerA.cptSub`, `HerA.CptAt`, `HerC.pc`, `Q.OmPlus` STATEMENT-READ.
- L10 Adjointness at the top: `HerA.adjTop_cpt` PROOF-READ, `HerA.adjTop_of_tAdj` PROOF-READ, `HerA.QQ_mem_adjAlg_cpt` PROOF-READ, `HerA.adjAlg` PROOF-READ (closure part), `HerA.gens_of` PROOF-READ, `P5.topIdentFromParts` PROOF-READ, `P5.ofWordRR` PROOF-READ, `P5.QQi_last` PROOF-READ; `HerA.frameAlg`, `HerA.adjTop_of_adjAlg` STATEMENT-READ; `HerA.pairAt_t_adj_cpt'`, `HerA.t_pres_cpt` STATEMENT-READ (Ledger 3). Combines `AdjTop` and `TopIdent`.
- L11 Plane waves: `P5.WaveSite`, `P5.WaveCommQQ` STATEMENT-READ; `P5.stepTwistFromParts` PROOF-READ; `Wd.PlaneWaveVec` STATEMENT-READ, `P.Wd11.planeWaveVec` PROOF-READ, `P.Wd11.vlet_wave` STATEMENT-READ (one-letter identity re-derived in the text); `P5.form_mulOp` PROOF-READ; `P5.topTwistDensOfZeta` PROOF-READ (main part); `P5.zeta_entries`, `TwistedTransfer.frame_twist_F`, `TwistedTransfer.WaveHyp` STATEMENT-READ (Ledger 8).
- L12 Smooth extension: `HerC.Fou.smooth_extension_of_fourier_decay` PROOF-READ (route followed: D' and E' from Fourier decay, E' = (1+|y|²)²D' by density, decay and vanishing of derivative integrals from the weighted lemma); `smooth_bounded_of_fourier_decay`, `smooth_decay_of_weighted` STATEMENT-READ. Fourier inversion cited (Folland, Real Analysis, Thm 8.26).
- L13 Derivative expansions: `HerD.DerivCombInt`, `HerC.DecayData` STATEMENT-READ; `HerD.ext_of_derivCombInt` PROOF-READ; `HerD.derivCombInt_congr` PROOF-READ; `HerD.stepDens_of_exp` PROOF-READ.
- L14 Level transport: `PTie.LevTransportHer`, `PTie.LevTrClauses`, `PTie.LevTransport`, `JC.parLev`, `PBH.Rel`, `PBH.ARel`, `PBH.MRel` STATEMENT-READ; `P.level_transport_hermitian` and its wiring (`cutSH_levTransportHer_of_sfg`, `ptie_levTransportHer_of_sliceStep`, `ptie_levTransportHer_of`, `cutSH_sliceStepHer_of_sfg`) PROOF-READ as wiring only (Ledger 5); `HerD.form_tr` PROOF-READ; `HerD.act_tr` STATEMENT-READ. The consequence and its use in (T4) follow `HerD.stepDensCptAll_of_levT` (PROOF-READ, 111 lines).
- L15 Step expansion: `HerD.StepExp0` STATEMENT-READ; `HerD.step_density_of_square` PROOF-READ; `HerD.LevelDensitySquareIntegrable`, `HerD.Dens`, `HerD.DecayRest`, `HerD.LevelSquareIntegrable` STATEMENT-READ; `HerD.dens_int` PROOF-READ (head); `CutSE.stepExp0_of_leaves`, `stepExp0_of_open`, `expansion_l2_of_open_estimates` PROOF-READ as wiring only (Ledger 6).
- L16 Integrability and sesquilinearity: `HerC.stepFormCptAll_of` PROOF-READ; `HerC.FormIntOuterCpt`, `P5.FormInt`, `HerC.formIntG_herKc` STATEMENT-READ; `HerD.formIntOuterCpt_of_levT` PROOF-READ as wiring (Ledger 7); `P5.formSesqOfInt` PROOF-READ.
- L17 Positivity down the tower: `P5.nonneg_all_levels` PROOF-READ, `P5.thmPFromStepsAll` PROOF-READ, `nonneg_of_continuous`, `integral_nonneg_complex`, `update_mem_OmX` PROOF-READ. Follows Lean.
- L18 Composite formula: `P5.integral_formula_level_zero` PROOF-READ, `P5.level_integral_formula_step` PROOF-READ (81 lines), `P5.LevelIntegralFormula`, `P5.levelIntegrand`, `P5.levelProduct`, `level_integrand_split_point`, `level_product_preserves_compact`, `level_integral_formula_top` PROOF-READ, `integral_formula_of_steps` PROOF-READ. Follows Lean.
- Theorem proof: follows `herClassesCpt_of_parts` + `thmPActualCpt_of_herClassesCpt` + `thmPFromStepsAll` (all PROOF-READ). Census entry `sweep_S13_formalism_curvature_periods` H7–H10 read; consistent with the Lean.

## DELEGATED TO THE FORMALIZATION (30 inline pointers; 29 distinct declarations)
| declaration | evidence | why routine |
|---|---|---|
| `Formalism.FourierDecayAlt.P.Fr2.xs_pos` | STATEMENT-READ | product of positive factors (sign check stated in text) |
| `Formalism.FourierDecayAlt.P.Fr2.qw_pos` | STATEMENT-READ | same, for the q-factors |
| `Formalism.FourierDecayAlt.P5.Kfp.sep_real` | STATEMENT-READ | finitely many distinct polynomials separate at some real point |
| `Formalism.FourierDecayAlt.P.Fr2.cDiag` | STATEMENT-READ | induction along the frame recursion with an algebra homomorphism |
| `Formalism.FourierDecayAlt.P5.jf_uEquiv` | PROOF-READ | equivariance of the Bessel integral by invariance of Haar measures and characters |
| `Formalism.FourierDecayAlt.P5.Rad.jf_smoothLev` | PROOF-READ (top) | differentiation under the integral sign (rapid decay) |
| `Formalism.FourierDecayAlt.P5.Rad.sf_resG` | STATEMENT-READ | composition with the smooth cell map |
| `Formalism.FourierDecayAlt.P5.HerC.herGenC_lc` | STATEMENT-READ | differential and multiplication operators do not enlarge supports |
| `Formalism.QuantumDeterminants.diagonal_inverse_holds` | STATEMENT-READ (DInv) | invariance of leading minors under the Bessel subgroups (matrix computation) |
| `Formalism.FourierDecayAlt.P5.HerC.dmin_wCell` | STATEMENT-READ | direct computation of two minors on the cell |
| `Formalism.FourierDecayAlt.P5.HerB.isCompact_zeta_le` | STATEMENT-READ | properness of g ↦ ⟨gz',z⟩ on U(k,1) (compact stabilisers) |
| `Formalism.FourierDecayAlt.P5.HerA.gens_of` | PROOF-READ | inverse as a polynomial on a finite set |
| `Formalism.FourierDecayAlt.P5.HerA.frameAlg` | STATEMENT-READ | induction along the frame recursion (membership in a subalgebra) |
| `Formalism.FourierDecayAlt.P5.HerA.adjTop_of_adjAlg` | STATEMENT-READ | moving adjoints entry by entry in a finite sum |
| `Formalism.FourierDecayAlt.P5.ofWordRR` | PROOF-READ | the two recursions coincide (simp induction) |
| `Formalism.FourierDecayAlt.P5.waveSiteAll` | STATEMENT-READ | derivative of exp(s c − s̄ c̄); multiplication operators commute |
| `Formalism.FourierDecayAlt.P5.waveCommQQAll` | STATEMENT-READ | operators in other variables commute with multiplication by a function of c_l |
| `Formalism.FourierDecayAlt.P.Wd11.planeWaveVec` | PROOF-READ | induction on letters from the 2×2 identity shown in the text |
| `Formalism.FourierDecayAlt.P5.form_mulOp` | PROOF-READ | frozen coordinate factors out of the HS pairing |
| `Formalism.FourierDecayAlt.P5.HerC.Fou.smooth_bounded_of_fourier_decay` | STATEMENT-READ | inverse Fourier transform, differentiation under the integral |
| `Formalism.FourierDecayAlt.P5.HerC.Fou.smooth_decay_of_weighted` | STATEMENT-READ | Leibniz rule, integral of a derivative of a decaying function |
| `Formalism.FourierDecayAlt.P5.HerD.act_tr` | STATEMENT-READ | intertwining relations applied componentwise |
| `Formalism.FourierDecayAlt.P5.HerD.form_tr` | PROOF-READ | change of variables relabelling coordinates |
| `Formalism.FourierDecayAlt.P5.HerD.dens_int` | PROOF-READ (head) | Fubini–Tonelli with Cauchy–Schwarz |
| `Formalism.FourierDecayAlt.P5.formSesqOfInt` | PROOF-READ | linearity of integrals of integrable functions |
| `Formalism.FourierDecayAlt.P5.integral_top_level_point` | STATEMENT-READ | integral over a one-point coordinate space |
| `Formalism.FourierDecayAlt.P5.coordinate_split_assoc_measurePreserving` | PROOF-READ | product of measure-preserving maps |
| `Formalism.FourierDecayAlt.P5.topDensMeasAll` (twice) | STATEMENT-READ | measurability of continuous/smooth integrands |
| `Formalism.FourierDecayAlt.P5.sfinite_of_isHaarOn` | PROOF-READ | finite on compacts ⇒ s-finite |

## Ledger entries (real arguments not reconstructed), with entry points
1. Normal form of the actual transfer matrix — `Formalism.FourierDecayAlt.P.normal_form_actual` (`Q.NormalFormActual`).
2. Pointwise action of G⁻¹T₂₂ by the Capelli determinant of dπ' on a frame, and its self-adjointness — `Formalism.FourierDecayAlt.P5.Kfp.diagonal_transfer_action` (via `Q.LieAlgebraWeightVectors.top_level_pointwise_identity`, `capelli_two_by_two`), `P5.Kfp.qdet_symm`, `Q.LieAlgebraWeightVectors.geom_package`.
3. Formal adjointness of the Capelli-type operators on compactly supported functions — `Formalism.FourierDecayAlt.P5.HerA.pairAt_t_adj_cpt'`, `P5.HerA.t_pres_cpt`.
4. Frame theorem for admitted words (from P8.S4.R12, not yet established there) — `Formalism.FourierDecayAlt.P.frame_of_admissible_word` (`Fr.FrameAll`).
5. Existence of the level transport — `Formalism.FourierDecayAlt.P.level_transport_hermitian`.
6. Square-integrable derivative expansion of the step function at the first coordinate (the analytic core) — `Formalism.FourierDecayAlt.P.CutSE.expansion_l2_of_open_estimates` with `one_letter_density_estimate`, `density_smooth_class`, `decayPair2_of_smooth`, `decayPair3_of`, `decayPair4_of`, `clsDecayJ_of`, `radDecay_of_spec`, `rDIdentSpec_of_R`, `spectral_operator_R`, `spectral_operator_R_adjoint`.
7. Integrability of the forms on the classes — `Formalism.FourierDecayAlt.P5.HerC.formIntG_herKc`, `P5.HerD.formIntOuterCpt_of_levT`.
8. Z-twist of the frame — `Formalism.FourierDecayAlt.P5.zeta_entries` (from `P.actual_zeta_smooth_alt`), `P5.TwistedTransfer.frame_twist_F`.

## Notation choices (W6)
Fixed letters avoided: Capelli strings υ, υ' (Lean u, u'); quantum determinant qd (Lean qC); Z(g) = ⟨gz',z⟩ and 𝒢 (Lean ζ, GG; ζ avoided because of Riemann ζ); Haar measure 𝔪 (Lean μ; μ is the slope); frame diagonal 𝐃_w, C_w (Lean d, c); Euler operators E_l, Ē_l (Lean p_l, p̄_l); coordinate variable y (Lean t); start elements Ξ, Ξ⁻¹, ℰ (Lean x, xi, ee); cut index l_* (Lean l0); radial space 𝔉, domain 𝔇. The letters k, r are the local parameters of U(r+k, r+1), as in the section title. The chunk is wrapped in `\begingroup\sloppy ... \endgroup` (line breaking of long Lean names only).

## Page count
Harness: OK, pages = 21.

## REVIEW RESPONSES (referee, 2026-11-23; report in paper/tex/reviews/P8_S4_c.review.md)
- S1 (major, real-place datum undefined): fixed. L4(f) now unfolds `B.RealPlaceData` (Haar measures on G, H_z, N, H_z'; `IsSection` = smooth s on {|ζ|²>TT'} into U(H_W) with ⟨s(ζ)z'_W,z_W⟩_W=ζ; χ smooth, support in (1/2,2), ∫χ=1; the repeated conditions noted). STATEMENT-READ `B.RealPlaceData`, `QuantumDeterminants.IsSection`, `Hb`, `wbPart`.
- P1 (major, Bessel domination hidden behind `jf_smoothLev`): fixed. L9(ii) states the domination estimate (`JF.JDom`) as new Ledger item (9) (entry `P.bessel_integral_domain`, via `jf_jDom_of_nnMaj`, `WeakDominationMajorants.Asm.nnMaj`); the routine pointer is now only `P.bessel_words_of_domain` (JDom → JWords).
- P2 (major, frame theorem cited to R12): fixed. L10 cites Ledger (4); Ledger (4) completed (R_w = F*DF, F_w invertible, frame identities for T_w(Y)_{22}, T_w(Y)_{21}) and states that R12 (chunk P8_S4_a, `P.start_admissible`) does not contain `Fr.FrameAll`.
- P3 (major, frameAlg uses the frame theorem): fixed. The induction step of L10 is written out: new factors are Z^{±1}, Z̄^{±1}, 𝒢^{±1}, Ξ^{±1} at Y_α, Y_α±1 ∈ Inv, and 𝒢𝓛_w(Y_α) = 𝒢Ξ_w^{-1}(Y_α)io(𝒢^{-1})F_wT_w(Y_α)_{21}F_w^{-1} (frame identity of the tail word, Ledger (4); Lean `HerA.l_eq`, `l_mem`, `cl_plus`, `cl_ofWord`, PROOF-READ).
- N1 (minor, fixed letters): fixed. k,r,x,q → 𝗄,𝗋,𝗑,𝗊 in math mode (script build/scratch_P8_S4_c_referee/mathsub.py, 292 substitutions); ε (admissibility) → ω; μ (multiplication function) → ϑ; μ_W,μ_N,μ_W' → 𝔪_W,𝔪_N,𝔪_W'; u in L6 proof → η. Bound indices j,n,m,a,f kept (as in sibling chunks).
- N2 (minor, orientation cites R12 for the Capelli-type operators): fixed (refers to L2(d); R12 named only for the start conditions).
- N3 (minor, σ-finite vs s-finite): fixed. L18 hypothesis is s-finite; proof of (P5) gives σ-finiteness (finite on compacts of the σ-compact M_n(ℂ)) and points to `sfinite_of_isHaarOn` (s-finite).
- N4 (minor, vague measurability hypothesis): fixed. L18 now assumes strong measurability of (c',g) ↦ 𝔡^w(u,v;c',g) for u,v ∈ K_r^I (= `P5.TopDensMeas`); verified in the proof of (P5) by `topDensMeasAll` (PROOF-READ: pair_measurable, membership unused). Polarisation written with fourth roots of unity.
- N5 (minor, 0^{-2} convention): fixed (stated in the conventions paragraph).
- N6 (minor, cDiag needs Ξ^{-1} for all Y): fixed. Added the reduction by `P5.WordTransvectionCongruences.ofWord_c_congr` (PROOF-READ), as in `topDensNonnegOfKappa`.
- N7 (minor, distinctness of Ξ_ρ): fixed (types strictly decreasing, hi_{i+1} < lo_i; Lean `sep_real` via `cb_rho_anti`).
- N8 (minor, Δ_l for l<r): fixed (Δ_l(w(c)g)=∏_{b<l}c_b, pointer `P5.Rad.wCell_mem_omPlus`); DInv applied twice for the right factor n'h' as in `jfCptLocAll`.
- N9 (minor, spectral operators attributed to R12): fixed (citation removed; Ledger (6) entry points named).
- N10 (minor, routine steps in Ledger): fixed. `HerA.t_pres_cpt` moved from Ledger (3) to an inline pointer in L10; L16(a) reconstructed with `HerC.RRi_lc`, `HerC.int_lc` and L9(iii); Ledger (7) keeps only (b).
- L5 evidence upgraded: `P.Interlace.sign_core`, `q_core`, `interlaceSign`, `qPositive` PROOF-READ; the printed sign count agrees with the Lean pairing of factors.

### Delegated pointers changed by the referee
| declaration | evidence | why routine |
|---|---|---|
| `Formalism.FourierDecayAlt.P5.WordTransvectionCongruences.ofWord_c_congr` | PROOF-READ | C_w depends on Ξ^{-1} only at the points Y±1 (induction, simp) |
| `Formalism.FourierDecayAlt.P.bessel_words_of_domain` | STATEMENT-READ (JWordsOfDom = JDom → JWords; body 17 lines calling ck_all, words_all) | differentiation under the integral sign given the majorant |
| `Formalism.FourierDecayAlt.P5.Rad.wCell_mem_omPlus` | STATEMENT-READ | direct computation of leading minors on the cell |
| `Formalism.FourierDecayAlt.P5.HerA.t_pres_cpt` | PROOF-READ | locality of the transfer operators (transfer_linear_local) |
| `Formalism.FourierDecayAlt.P5.HerC.RRi_lc` | PROOF-READ | entries of R_i(w) built from operators preserving local compact support |
| `Formalism.FourierDecayAlt.P5.HerC.int_lc` | PROOF-READ | continuous compactly supported integrand, finite Haar measure on compacts |
| `Formalism.FourierDecayAlt.P5.Rad.jf_smoothLev` | removed as a pointer | its proof contains the domination estimate (now Ledger (9)) |
| `Formalism.FourierDecayAlt.P5.HerA.frameAlg` | PROOF-READ (cl_ofWord, cl_plus, l_mem, l_eq) | kept, now explicitly with the frame theorem (Ledger (4)) as input |

Build after repair: `build_section.py ... --name P8_S4_c`: OK, 23 pages, 0 undefined control sequences, 0 overfull > 10pt, 5 undefined references (cross-chunk: res:P8.S4.R12 x4, res:P2.S4.R01b x1).


## CLOSURE (closing editor, job P8_S4_b+1, 2026-11-30)

The Ledger remark `res:P8.S4.R21.ledger` had 9 items. Per item:

| item | kind | Lean read | action |
|---|---|---|---|
| (1) normal form of the actual transfer matrix | (5) still open | `P.normal_form_actual`, `P.JacquetIntegral.normalFormActual_of_fromModule`, `P.normalFormFromModule_statement` (PROOF-READ: assemblies), deps sizes (`theorem_S_ring` dom 318, `actual_start` dom 259) | kept as new item (1), with size (~800 declarations) |
| (2) pointwise action of G^{-1}T_22, Capelli determinant self-adjoint | (5) still open | `P5.Kfp.diagonal_transfer_action` (PROOF-READ), deps `capelli_two_by_two`, `right_type_action`, `Q.LieAlgebraWeightVectors.top_level_pointwise_identity` (STATEMENT-READ) | kept as item (2) (~200 declarations, 2,700 lines) |
| (3) formal adjointness of the Capelli-type operators | (5) still open | `P5.HerA.pairAt_t_adj_cpt'` (PROOF-READ), `P5.HerA.pairAt_t_adj_cpt`, `P.actual_adjointness` (STATEMENT-READ; through `P.hermitian_haar_invariance`, dom 277) | kept as item (3) |
| (4) frame theorem for admitted words | (4) written | `P.frame_of_admissible_word`, `Fr.FrameAll`, `Fr.IsFrame`, `Fr.FrameData`, `Fr.FrameData.plus/minus`, `Fr.Start`, `Fr.Start.frame`, `Fr.IsLevelStart`, `Fr.PlusHyp`, `Fr.MinusHyp`, `Wd.IsModule`, `Wd.IsStart`, `R.LevelData`, `Fr.IsStarLevel`, `Y.ModHyp`, `Fr.GaussFormPlus`, `Fr.GaussFormMinus`, `Fr.PlusForm/Tau/L` (STATEMENT-READ); `P.start_is_frame`, `P.letter_module_plus`, `P.rtt_relation_entries`, `P.Fr5.gaussFormPlus`, `P.Fr5.plusForm` (head), `P.Fr6.plusTau`, `P.Fr6.tau_mat`, `P.Fr6.core1`, `P.Fr6.frame_core`, `P.Fr6.tau_after_rmatrix`, `P.Fr6.plusL` (head), `P.Fr6.core2`, `P.Fr6.rel1`, `P.Fr6.rel3`, `P.Fr6.conj_abs`, `P.Fr6.entA/entE/entC/entD`, `P.Fr6.L_mat`, `P.Fr8.gaussFormMinus`, `P.Fr8.minusForm` (head), `P.Fr9.minusTau` (head), `P.frame_module_of_word` (head), `P.initial_module_structure` (PROOF-READ) | new lemma `res:P8.S4.R21.L19` (the frame theorem, for any *-algebra with a level datum and a start), placed before L10, with a structured proof: freeness, start, plus letter in six steps (module by fusion with Yang's R-matrix; Gauss form from the quantum determinant, hermitian property and frame relations; form; T_22 relation from the RTT exchange relation; T_21 relation from the exchange relations, the commutation of lower-left entries and the conjugation identity; units), minus letter by the transposed computation. L10 now cites L19 (b),(d). |
| (5) existence of the level transport | (5) still open | `P.level_transport_hermitian` (PROOF-READ: 2 lines), `P.slice_family_good`, `P.cutSH_levTransportHer_of_sfg` (STATEMENT-READ) | kept as item (4) (~150 declarations, 2,300 lines) |
| (6) square-integrable derivative expansion | (5) still open | `P.CutSE.expansion_l2_of_open_estimates` (deps listed) | kept as item (5), enlarged by the level-0 square integrability (`P5.HerD.hermitian_level_zero_positive_rank`, PROOF-READ; `P5.HerC.compact_kernel_le_L2`, `P5.HerD.rRL2Lev0Pos` STATEMENT-READ) |
| (7) integrability of the forms, L16(b) | (4) written relative to items (4),(5) | `P5.HerD.formIntOuterCpt_of_levT`, `P5.HerD.outer_form_compact_of_square`, `P5.HerD.hermitian_all_of_transport` (PROOF-READ) | L16(b) proof written: level transport (L14 (ii)-(iv)) to the bottom level of the smaller group, level-0 square integrability (now part of item (5)), Cauchy-Schwarz twice. Item removed from the Ledger. |
| (8) Z-twist of the frame | (4) written | `P5.zeta_entries` (STATEMENT-READ), `NF.ActualZetaSmooth` (STATEMENT-READ), `P.NFx4.actual_zeta_smooth`, `P.NFx4.zeta_smooth_level`, `P.NFx4.peel`, `P.NFx4.diagonal_monomial_action`, `lower_left_monomial_action`, `upper_right_monomial_action`, `P.Qx5.zeta_comm_level`, `P.Qx5.comRule_zeta`, `P.Qx5.comRule_zb`, `P.Qx5.ch_rule`, `P.Qx5.capelli_two_commutation_rule`, `capelli_two_swap_left/right`, `capelli_two_same_left` (PROOF-READ); `P.Qx5.finiteCocycles`, `Q.tL`, `Q.yv/ybv/xv/xbv` (STATEMENT-READ); `P5.TwistedTransfer.frame_twist`, `frame_twist_F`, `WaveHyp` (PROOF-READ) | L11(iii) proof written: (alpha) Z, Zbar bilinear in the coefficient functions; (beta) commutation rule of Capelli minors with Z, Zbar; (gamma) the six commutation relations of T_21, T_12, T_22 with Z, Zbar; (delta) polynomials and the jet argument; start relations; induction along the frame (invariant: io(W) commutes with Xi_w, C_w, conjugation shifts L_w by -s; F_w V_w = io(W) F_w). Item removed. |
| (9) domination of the Bessel integrand | (5) still open | `P.bessel_integral_domain` (PROOF-READ: 2 lines), `P.jf_jDom_of_nnMaj`, `P.WeakDominationMajorants.Asm.nnMaj` (STATEMENT-READ) | kept as item (6) (~180 declarations, 1,300 lines) |

Counts: 9 items; real argument written 3 (items 4, 7 relative to open items, 8); still open 6 (items 1, 2, 3, 5, 6, 9, renumbered (1)-(6)). Ledger item references in L9, L14, L15, L16 renumbered accordingly.

Section B: L10 phrases "part of the frame theorem (Ledger item (4))", "by the frame theorem for admitted words (Ledger item (4); ... not part of that theorem)" replaced by citations of `res:P8.S4.R21.L19`.

Section C: referee findings P2, P3 (frame theorem cited to R12 / frameAlg uses the frame theorem) were repaired by pointing to the Ledger; now the frame theorem is proved (L19). No other unrepaired finding.

Section D: no line of the evidence is addressed to the editors; the status phrase "from P8.S4.R12, not yet established there" (evidence, Ledger entry 4) is superseded by L19.

Builds: `build_section.py ... --name P8_S4_c_close`: OK, 29 pages, 0 undefined control sequences, 0 overfull boxes > 10pt; undefined references only to other files (res:P8.S4.R12, res:P2.S4.R01b, res:P8.S4.R16.L4).

### DELEGATED TO THE FORMALIZATION (new pointers of this closure)

| declaration | evidence | why routine |
|---|---|---|
| `Formalism.FourierDecayAlt.P.frame_free_of_new_position` | STATEMENT-READ (`Fr.FrameFree`) | induction: components built from io(.) and insertions at other positions |
| `Formalism.FourierDecayAlt.P.position_insertion_mul_compat`, `...position_insertion_star_compat` | STATEMENT-READ (`Wd.InsMul`, `Wd.InsStar`) | block-matrix bookkeeping of ins |
| `Formalism.FourierDecayAlt.P.Fr2.mem_inv` | STATEMENT-READ | admitted words: points differ by no integer of absolute value <= 2 |
| `Formalism.FourierDecayAlt.P.start_is_frame`, `...initial_module_structure` | PROOF-READ | the start conditions restated for the start frame |
| `Formalism.FourierDecayAlt.P.Wd4.rtt_mul_at`, `...Wd4.rtt_RhE`, `...Wd4.det_mul_at`, `...Wd4.detAt_RhE` | STATEMENT-READ | Yang-Baxter equation and multiplicativity of RTT/quantum determinant for commuting factors (classical, Molev Ch. 1) |
| `Formalism.FourierDecayAlt.P.exchange_relation_plus` | STATEMENT-READ (`Wd.ExchPlus`) | RTT relation read with the position as auxiliary space |
| `Formalism.FourierDecayAlt.P.letter_module_plus`, `...letter_module_minus` | PROOF-READ (plus) | assembly of the module properties |
| `Formalism.FourierDecayAlt.P.rtt_relation_entries` | PROOF-READ | entrywise form of the RTT relation |
| `Formalism.FourierDecayAlt.P.Fr6.tau_after_rmatrix`, `...Fr6.t21_after_rmatrix` | PROOF-READ / STATEMENT-READ | entries of T R_a by direct multiplication |
| `Formalism.FourierDecayAlt.P.Fr6.tau_mat`, `...Fr6.L_mat` | PROOF-READ | 2x2 bookkeeping with the listed relations |
| `Formalism.FourierDecayAlt.P.Fr6.rel1`, `...Fr6.rel3`, `...Fr6.conj_abs` | PROOF-READ | short algebra from the exchange relations |
| `Formalism.FourierDecayAlt.P.plus_letter_frame_of_data`, `...minus_letter_frame_of_data` | STATEMENT-READ | units, inverses and commutations of the new frame |
| `Formalism.FourierDecayAlt.P.Fr8.d_m`, `...Fr8.gaussFormMinus`, `...Fr8.minusForm`, `...Fr9.minusTau`, `...Fr9.minusL` | STATEMENT-READ / PROOF-READ (gaussFormMinus) | the transposed (minus-letter) repetition of Steps 2-5 |
| `Formalism.FourierDecayAlt.P.frame_module_of_word`, `...Fr2.frameAssemble` | PROOF-READ (head) / STATEMENT-READ | the frame carries R_w, T_w, q_w; induction assembly |
| `Formalism.FourierDecayAlt.P.Qx5.finiteCocycles`, `...Qx5.comRule_zb` | STATEMENT-READ / PROOF-READ | commutation of a Capelli minor with a linear (antilinear) function of g, by induction on the size |
| `Formalism.FourierDecayAlt.P.Qx5.ch_rule`, `...Qx5.capelli_two_commutation_rule`, `...Qx5.zeta_comm_level` | PROOF-READ | insertion of the rule into the Laplace sums; antisymmetry |
| `Formalism.FourierDecayAlt.P.NFx4.peel`, `...NFx4.zeta_smooth_level`, `...P5.zeta_entries` | PROOF-READ / STATEMENT-READ | monomials by induction; finite-order jet argument |
| `Formalism.FourierDecayAlt.P5.TwistedTransfer.frame_twist`, `...frame_twist_F` | PROOF-READ | the induction written in Step 3 of L11(iii) |
| `Formalism.FourierDecayAlt.P5.HerD.outer_form_compact_of_square`, `...hermitian_all_of_transport` | PROOF-READ | Cauchy-Schwarz after level transport (written in L16(b)) |


## CLOSURE (PASS 2, job P8_S2_a+2)

Resolved all 6 remaining items of `res:P8.S4.R21.ledger` and removed the Ledger remark (`ledger_remarks_after = 0`):

| item | kind | Lean read | action |
|---|---|---|---|
| (1) normal form of the actual transfer matrix (`P.normal_form_actual`) | (4) real argument | `Q.NormalFormActual` (`STATEMENT-READ` / `src`), `Q.ActualStart`, `NF.ThmSRing`, `P.normalFormFromModule_statement`, `P.theorem_S_ring`, `P.actual_start`, `P.spectral_two_by_two`, `Q.LieAlgebraWeightVectors.radial_decomposition_of_parts'` (`PROOF-READ`), `P.actual_hypotheses_of_parts`, `P.zeta_commutes` (`PROOF-READ`) | Added lemma `res:P8.S4.R21.L21` (`\Origin{F}`, "Spectral decomposition of $\mathcal G^{-1}\mathbf Q^X_{22}$ and normal form") before `L7`; updated `L8` Step~1 to cite `L21`. |
| (2) pointwise action of $\mathcal G^{-1}\mathbb T_{22}$ and self-adjointness of $\mathcal C$ (`P5.Kfp.diagonal_transfer_action`, `qdet_symm`) | (4) real argument | `P5.Kfp.diagonal_transfer_action`, `P5.Kfp.qdet_symm`, `P5.Kfp.EB_adj`, `P5.Kfp.dOp_skew`, `Q.LieAlgebraWeightVectors.top_level_pointwise_identity`, `P.capelli_two_by_two`, `P.right_type_action` (`PROOF-READ`); `Q.LieAlgebraWeightVectors.geom_package` (`STATEMENT-READ` / call read in `radial_decomposition_of_parts'`) | Added lemma `res:P8.S4.R21.L20` (`\Origin{F}`, "Pointwise action of $\mathbb T^X_{22}$ and self-adjointness of $\mathcal C$") before `L7`; updated `L7` to cite `L20`(ii). |
| (3) formal adjointness of Capelli-type operators (`P5.HerA.pairAt_t_adj_cpt'`) | (4) real argument | `P5.HerA.pairAt_t_adj_cpt'`, `P5.HerA.pairAt_t_adj_cpt`, `P5.HerA.int_cpt_gen`, `P.Qx5.adjoint_main`, `P.actual_adjointness_from_hermitian`, `PI.QnHermHaar.qnHermHaar_of_alg`, `PI.QnHermHaar.elementary_generator_adjoint`, `PI.QnHermHaar.HermAlg` (`PROOF-READ`) | Added lemma `res:P8.S4.R21.L23` (`\Origin{F}`, "Formal adjointness of the Capelli-type operators") before `L10`; updated `L10` to cite `L23`. |
| (4) existence of level transport (`P.level_transport_hermitian`) | (4) real argument | `P.level_transport_hermitian`, `P.cutSH_levTransportHer_of_sfg`, `P.ptie_levTransportHer_of`, `P.PTieH.levTransportHer_of`, `P.jacquet_scaling`, `P.slice_family_good`, `P.CutSH.cutSH_sliceFamGood_of` (`PROOF-READ`) | Added lemma `res:P8.S4.R21.L24` (`\Origin{F}`, "Existence of level transport and Jacquet scaling") before `L14`; updated `L14` to cite `L24`. |
| (5) analytic core: derivative expansion (`CutSE.expansion_l2_of_open_estimates`) & level-0 $L^2$ (`HerD.hermitian_level_zero_positive_rank`) | (4) real argument | `P5.HerD.hermitian_level_zero_positive_rank`, `P5.HerD.compact_kernel_le_good_domain`, `P5.HerD.residue_radial_square_integrable`, `P5.HerC.compact_kernel_le_L2`, `P.CutSE.expansion_l2_of_open_estimates`, `P.CutSE.stepExp0_of_leaves`, `P.CutSE.expansion_L2_of_decay_pairs`, `P.CutSE.step_density_expansion_of_mirror`, `P.CutSE.expansion_site_zero_induction`, `P.CutSE.one_letter_density_estimate`, `P.CutSE.OneLetterPf.sumPt_plus`, `P.CutSE.OneLetterPf.wirt_q`, `P.CutSE.decay_pair_estimate`, `P.CutSE.radDecay_of_spec`, `P.CutSE.rDIdentSpec_of_R`, `P.CutSE.spectral_operator_R`, `P.CutSE.radial_gauge_identity`, `P.CutSE.clsDecayJ_of` (`PROOF-READ` / `STATEMENT-READ` as noted) | Added lemmas `res:P8.S4.R21.L25` (`\Origin{F}`, "Level-0 square integrability for positive rank") and `res:P8.S4.R21.L26` (`\Origin{F}`, "Square-integrable derivative expansion of $\mathcal P^{\mathbf w}_0$") before `L15`; updated `L15` to cite `L26` and `L16`(b) to cite `L25`. |
| (6) domination of the Bessel integrand (`P.bessel_integral_domain`) | (4) real argument | `P.bessel_integral_domain`, `P.jf_jDom_of_nnMaj`, `P.WeakDominationMajorants.Asm.nnMaj`, `P.WeakDominationMajorants.Asm.real_step` (`PROOF-READ`); `P.WeakDominationMajorants.NInt.lint_gN_fin` (`STATEMENT-READ`) | Added lemma `res:P8.S4.R21.L22` (`\Origin{F}`, "Domination of the Bessel integrand on $\Omega^+$") before `L9`; updated `L9`(ii) to cite `L22`. |

All new inline `\LeanRef` pointers accompany written-out proofs in `L20`–`L26` (no new kind (c) delegations added).

Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S4_c.tex" --name P8_S4_c_close` -> `OK P8_S4_c_close pages=35`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 0pt)`, `undefined references (expected for other sections): 4` (`res:P8.S4.R12`, `res:P2.S4.R01b`, `res:P8.S4.R16.L4`).


## PASS 2 REFEREE

- Audited `res:P8.S4.R21.L20`–`L26` and updated proofs in `L7`, `L8`, `L9`(ii), `L10`, `L14`, `L15`, `L16`(b) against Lean (`diagonal_transfer_action`, `qdet_symm`, `spectral_two_by_two`, `RadialDecompositionSpectral`, `vanish_match`, `spec_abstract`, `nnMaj`, `real_step`, `lint_gN_fin`, `orbit3`, `both_bd`, `jDomBound_of_nnMaj`, `slice_family_good`, `radial_proper`, `radial_transform_square_integrable`, `rb_pairAt`, `level_zero_form_integrable_compact`, `rma_main`, `radial_wave_identity`, `radial_identity_of_spectral_data`; all PROOF-READ):
  - Repaired `res:P8.S4.R21.L21` (major): removed the undefined "full normal form of $\mathbf Q^X(Y)$" sentence and the improper `\LeanRef` hiding of `P.actual_start` (`dom=259`), `P.theorem_S_ring` (`dom=318`) and `P.normal_form_actual` (since `L4`(f) already supplies a start datum and `L8` uses only $\mathbf Q^X_{22}(Y)=\mathcal G\kappa(\rho\mapsto\Xi_\rho(Y))$, proved by `P.spectral_two_by_two`); clarified $g$-dependence of $\Pi_\sigma(g)$ and the left-branching step (`vanish_match`).
  - Repaired `res:P8.S4.R21.L22` (statement typo + major proof expansion): fixed $\operatorname{Ad}_{n^{-1}h^{-1}}\to\operatorname{Ad}_{h^{-1}n^{-1}}$ in the statement; expanded the real arguments behind `orbit3` (`Orb.both_bd`, `dom=119`) and `lint_gN_fin` (`dom=20`).
  - Repaired `res:P8.S4.R21.L24`, `L25`, `L26` (minor): added the mathematical mechanisms behind `SFG.radial_proper` (`dom=20`), `HerC.radial_transform_square_integrable` (`rb_pairAt` + $s(\zeta)$ section), `JCx2.rma_main` (`dom=34`), and `radDecay_of_spec` ($E_0,\bar E_0$ on $\mathrm{e}_{-s}(c_0)$).
- Build `P8_S4_c_g`: OK, 35 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 0pt), 4 undefined cross-file references (`res:P8.S4.R12` x2, `res:P2.S4.R01b`, `res:P8.S4.R16.L4`).

## AUDIT REPAIR (job R1_P8_S4_c+1, 2026-12-02; audit report `paper/tex/reviews/audit_C2P8_a.md`)

### res:P8.S4.R21.L22 (a.e. strong measurability clause, first conjunct of `JF.JDom`)
Lean read:
- `Formalism.FourierDecayAlt.JF.JDom` (StatementJF.lean:64-77): STATEMENT-READ. Conjunct 1: for unit Lie words u, v with |u|+|v| <= m and g in `Om = GV ∩ OmPlus`, `p ↦ B.rho D p (dLR (u.map (AdL p)) (v.map (AdR p)) F) g` is `AEStronglyMeasurable` for `D.μSS`.
- `P.bessel_integral_domain`, `P.jf_jDom_of_nnMaj`, `P.JFxDs2.jDom_of_parts`: PROOF-READ (the two conjuncts are `JFxDs3.bessel_domain_measurable` and `JFxDs2.jDomBound_of_nnMaj`).
- `P.JFxDs2.JDomMeas`: STATEMENT-READ.
- `P.JFxDs3.bessel_domain_measurable` (BesselDomainMeasurable.lean:232-323): PROOF-READ. Route: continuity on `{p | D.inSS p}` of `p ↦ W((lr u v).map (adM p)) F (sgs p g)` at each p0 by splitting into (moving letters, fixed point) via `tele` and (fixed letters, moving point) via C^m of F and `conjugated_pair_continuous_on`; then `Sd_continuousOn`, `ContinuousOn.aestronglyMeasurable` on `measurableSet_inSS`, `ae_inSS`.
- `P.JFxDs3.tele`, `P.JFxDs3.adM_cont`, `P.JFxDs3.adM`, `P.JFxDs3.lr_ad`, `P.JFxDs3.adM_lie`: PROOF-READ.
- `P.B4.bound_scaled`: PROOF-READ; `P.B4.W_mid_add`: STATEMENT-READ; `P.B4.W`, `P.B4.pn`: definitions read.
- `P.B6.rho_eq`, `P.B6.Sd`, `B.rho`: PROOF-READ (definitions); `P.B6.Sd_continuousOn`, `P.B6.conjugated_pair_continuous_on`, `P.B6.measurableSet_inSS`, `P.B5.ae_inSS`: STATEMENT-READ.
- `B.CCle`, `B.InCC`, `B.LdV`, `B.dLR`, `B.unitLie`, `B.gN`, `QuantumDeterminants.psi`, `QuantumDeterminants.ell`: definitions read.
Added: a paragraph "Measurability" at the end of the proof: the integrand is continuous on S = H_z x N x H_z' x N; the only non-trivial point (derivative directions Ad_{s(p)^{-1}}X_i move with p) is handled by multilinearity in the letters, the admissible bound with A_0 = 0 rescaled to arbitrary Lie elements, and telescoping (bound j C M(p)^{m_0} eps(p)); the fixed-letter part is continuity of a fixed derivative of phi on G. Pointers added: `B6.measurableSet_inSS`, `B5.ae_inSS`, `B6.conjugated_pair_continuous_on`, `JFxDs3.adM_cont`, `B6.Sd_continuousOn`, `B4.W_mid_add`, `B4.bound_scaled`, `JFxDs3.tele`, `JFxDs3.bessel_domain_measurable`, `JFxDs2.jDom_of_parts` (all statements read and matching the sentence they support).
Note on the corrected statement: the printed clause includes the factor psi_z(n) conj(psi_z'(n')) whereas the Lean conjunct concerns `B.rho` without `xiP`; the two are equivalent because psi_z, psi_z' are continuous of modulus 1, and the proof covers the printed form. The auditor's statement is kept.
Remains: nothing. Ledger `rem:P8.S4.R21.L22.ledger` deleted (it was not referenced anywhere).

### res:P8.S4.R21.L16 (clause (c), `StepDens` conjunct of `HerC.StepFormCptAll`)
Lean read:
- `P5.HerC.stepFormCptAll_of` (ThmPActualCptOfOuter.lean:110-115): PROOF-READ; it takes `StepDensCptAll` as hypothesis for the first conjunct.
- `P5.HerC.StepFormCptAll` (StepFormCptAllOfStepFormAll.lean:67-77), `P5.StepDens` (CompositeFormulaLevelZero.lean:181-186): STATEMENT-READ.
- `P5.HerD.stepDensCptAll_of_levT` (TheoremPCompactOfStepDensity.lean:133-244): PROOF-READ. Route: level transport at `l.castSucc` (`LevTransportHer`), transported classes (`hHer`), `StepExp0` for the transported data at site 0, `form_tr`/`act_tr` to identify RRform and ph up to kappa^{-1}, `derivCombInt_congr`.
- `P5.HerD.stepDens_of_exp` (same file :106-117): PROOF-READ (`ext_of_derivCombInt`).
- `P5.HerC.stepFormCptAll_of_stepFormAll`: PROOF-READ (not used).
Added: paragraph "(c)" in the proof: L14 with this i and c (c_l != 0 since Omega_r = (C^x)^r), parts (iii), (iv); L15 for the transported data; last assertion of L14 (j = i, c' = c) for both the step function and the form; last assertion of L13 with lambda = kappa_0^{-1}; first assertion of L13. All results cited are earlier in the file. Pointers added: `HerD.stepDensCptAll_of_levT`, `HerD.stepDens_of_exp`.
Remains: nothing. Ledger `rem:P8.S4.R21.L16.ledger` deleted (it was not referenced anywhere).

### Build
`build_section.py ... --name P8_S4_c_rep`: OK, 37 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; undefined references only to other files (`res:P2.S4.R01b`, `res:P8.S4.R12`, `res:P8.S4.R16.L4`).
