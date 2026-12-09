# Review of P8_S5_g (unit P8.S5.R18 "Loop rows", split into D1, L1 to L9 and the theorem)

Referee pass on the writer's draft of `tex/sections/P8_S5_g.tex` (evidence `P8_S5_g.evidence.md`). Every statement was compared with the Lean statement (`rhq.py sig/src`); the proof bodies named below were read. Build of the draft: `build_section.py ... --name P8_S5_g_ref`: OK, 19 pages, 0 undefined control sequences, 46 undefined references (other chunks), 19 overfull boxes > 10pt.

## Overall verdict: major (one blocker in a corollary clause of L9; four majors)

The main theorem is stated faithfully (`Formalism.L2.SG.ThmSOwn.LoopRowS 3 C sel` as concluded by `GlobalTheory.LoopRowsCloseGap.loop_rows_closed_gap`): quantifiers (for all a_F, closed on C, own constants, eventually in x, x > x_F, x >= x_sigma(F), all i, all u,u'), the counting hypothesis `Cnt.Hyp` with (C_YL+1, 1/4, 3, 1/2, C_Tu; C_0 = 3; A = a_F(c_out)), the seven clauses of `ConcTie`, `AbsConv`, and the conclusion `RowBig (epsL) (ddC) /\ RowNotScalar (epsL) (ddC)` all check. The root-check report of the writer (first blueprint root `CovNFormulaPf.main` is not the statement) is correct. The abstract half (L1 to L5) follows the Lean proofs and its computations were redone (L1 (iv), (v); L3 capping and the log-size chain; L4 Step 4; the exponent identity of L9 Step 2 was verified symbolically for r <= 6, k <= 3, including the cancellation of the powers of 2 and the s_a-exponents 4(r-a)+2k).

## Findings

### F1 [blocker] L9, "In particular" clause is false for general theta
Text: "if e_N log(2v) <= C_1 m^2 log b with C_1 >= 0, then (cov_N(u)cov_N(u'))^{1/(2f)} = theta (2v)^{e_N} lies in the window of constant C_1 whenever theta does".
Lean: `Formalism.L2.SG.Pf.LoopBCovN.covWinN_of` is stated for `C : Choice X 1` only (theta = 1): it proves `normWin D large2 C1 ((covN u * covN u')^(1/(2|Tau|)))`, i.e. b^{-C_1m^2} <= (2v)^{e_N} <= b^{C_1m^2}. For general theta the clause fails: theta = b^{C_1m^2} (in the window) and e_N log(2v) = C_1m^2 log b give theta(2v)^{e_N} = b^{2C_1m^2}, outside the window. Step 4 of the proof only shows the upper bound for theta = 1.
Fix: restrict the clause to theta = 1 (the only case used: the loop ties of the theorem have window parameter 1): "(cov_N(u)cov_N(u'))^{1/(2f)} = (2v)^{e_N} lies in the window [b^{-C_1m^2}, b^{C_1m^2}]", proof: lower bound from 2v >= 1, e_N >= 0; upper bound from the hypothesis.

### F2 [major] L5, the pointer `xiSizesC_of` hides a real argument (the plane-mass bound)
The sentence says the mass-ratio conditions are "an estimate of products of factorials, powers of v and L-values whose method is that of P5.S3.R08". Lean: `xiSizesC_of` = `first_bound_of_mass_ratio` (69 lines; with `xi_explicit`, dom 33, and `xi_factors`) applied to `plane_mass_bound_parameters`, i.e. `plane_mass_le_height_pow` (dom 87), which bounds the mass of the rank-two standard hermitian lattice by (b^{C_2m^2f})^{C_2} through a short vector at every place (`short_vector_every_place`, dom 22), a second orthogonal vector (`second_orthogonal_vector_holds`) and a class count of hermitian planes (`plane_class_count_holds`, dom 34). The telescoped Siegel ratio is Xi(s) <= mass_2 (2v)^f e^{0.72f} 17^f (k/2pi)^{f/2} pi^{(s-2)(k-s-2)f} (e pi/(kv))^{kf} (`xi_explicit`), so mass_2 enters and must be bounded: that bound is geometry of numbers, not a routine estimate.
Fix: write the three intermediate statements (explicit Siegel-ratio bound; plane-mass bound mass_2 (2v)^f <= H_C^C for C^2 >= C_2^2+1, C_2^2 >= 55; the factor bound e^{0.72f}17^f(k/2pi)^{f/2}pi^{(s-2)(k-s-2)f} <= C^{skf} for C >= 408) and file the plane-mass bound as a new Ledger item with entry point `Formalism.MainNotions.BridgeLemma₂.plane_mass_le_height_pow`; keep pointers only for the product estimates.

### F3 [major] L5, wrong pointer for "s_0 <= k holds for all pairs"
The pointer `Formalism.MainNotions.BridgeLemma.pair_index_le_rank` states `D.s.s0 p <= D.R.k` for the pairs of the orbital datum of the point. The step needs s_0(t,t') <= k for all pairs of terms of the orbital system X_{u,u'} (input of L3), which in Lean is `Formalism.L2.SG.LoopsCut.corank_le_k` (the corank of the system is a truncated difference k - (.) by definition), used in `loopsAmp_at`.
Fix: replace the pointer by `Formalism.L2.SG.LoopsCut.corank_le_k` with the reason.

### F4 [major] Theorem and L6: the gap input is a bundle; three of its four components are not accounted for
L6 assumes, in the text, "the uniqueness of Bessel maps under the gap (P6.S6.R43d)", and the proof of the theorem says the inputs are P6.S6.R43d, P8.S4.R31, P6.S6.R43e and finite dimensionality. Lean: the hypothesis is `GlobalTheory.GapIn.Hyp = BranchingSupport.HypsG /\ UniqGap /\ DiscreteSeriesWeylDimension.LowKMultOneG /\ SzHypFD.DsigHC`, discharged in `loopRows_of_rowsFinDim_alt` by `GlobalTheory.GapIn.hyp_of_uniqGap`, which supplies `HypsG` from `CompanionTheory.Zuck.zuckerman_gap` via `hypsG_of_zuck` (decay of matrix coefficients, smoothness of K-finite vectors, rank-one Bessel integrals, infinitesimal character, existence of discrete series with a given Harish-Chandra parameter, the translation (Zuckerman) tensor decompositions, Schur's lemma for invariant forms, Harish-Chandra's formal degree), `LowKMultOneG` (multiplicity one of the lowest K-type under the gap) from `ReciprocityTheory.ChartRestriction.DS.final_lowKMultOneG`, and `DsigHC` (the formal degrees of the point are Harish-Chandra's) from `Formalism.L2.SG.OwnFacts.FD.factDsigHC`. `DsigHC` is used by `CritLevelGap.along_family` (Step 1 of L6), the whole bundle by the amplitude bounds. Printed L6 assumes less than what the formal proof uses, and the theorem's proof does not justify the remainder.
Fix: define "the gap input" (the four components) before L6, use it as the hypothesis of L6, and in the proof of the theorem say how each component holds (P6.S6.R43d; classical facts on discrete series, A.6.1; proved in the formalization unconditionally, entry point `hyp_of_uniqGap`, new Ledger item). Also note that the input (BesselOfW) is part (ii) of P6.S6.R43d, and that `discreteSeriesCoef_pointwiseBound_unconditional` is an alias of `discreteSeriesCoef_pointwiseBound` (same statement `ThmBpDS`), so P8.S4.R31 covers it (resolves the writer's open note).

### F5 [major] L4, missing hypothesis C >= 0 (non-negativity of nd_s, dg_s, one)
Lean `rowsSC_at` takes `hnd0 : 0 <= ndRow ...`, `hdg0 : 0 <= degRow ...`, and `oneSC_at` takes `0 <= C`. Step 4 of the written proof multiplies d_u nd_s rho and d_u dg_s by max(1,C_0) >= 1 and by max(1,C_0) rho Gamma^2 >= 1, which needs nd_s, dg_s >= 0 (and one >= 0 in the corank-one case); this is not stated. For C < 0 the functions can be negative (C^{kf}, C^f).
Fix: add C >= 0 to L4 and the sentence: then nd_s, dg_s, one >= 0, since Xi_{u,C}(s) >= 0 (masses are positive; (Ck)^{kf} >= 0), g > 0, v >= 1, Gamma > 0. In L5 C >= 1.

### F6 [minor] Theorem: finite dimensionality is assumed although P6.S6.R43c proves it
`Formalism.L2.SG.RowsDef.RowsFinDim` is proved unconditionally (`GlobalTheory.rowsFinDim_link`, root of P6.S6.R43c, earlier in file order), and the top level discharges it (`GlobalTheory.LocalRows.at_choice_alt`). The other analytic inputs are discharged in the proof; keeping this one as a hypothesis is inconsistent and the paraphrase "for every Hida setting the space HH is finite-dimensional" is looser than `RowsFinDim` (which quantifies over all automorphic instances with their data).
Fix: drop the hypothesis; cite P6.S6.R43c in the proof.

### F7 [minor] L1: "for all integers k,m,f" should be natural numbers
Lean: `k m f : ℕ`. With f < 0, (iv) is false.

### F8 [minor] L6 Step 2 (iv): R(s) is formed with a different Xi
Lean `rows_R` uses `XiS D u (rows_P ^ 2) c s`, i.e. Xi with height P^2 in the clause s in {k-1,k}, not Xi_{u,c} (which uses H_c^{cm}); the comparison of (vii) (`rows_ndB_le`) bounds this by Xi_{u,C}. Fix the description.

### F9 [minor] L5: the Gamma-pin is asserted without its reason
"The numerical data in CH give the Gamma-pin". Lean: `gamma_one_eq_prod` (Gamma_1 = prod over the places of the level of |GL_k(F_q)|/|U_k(F_q)|), `card_gl_div_unipotent` (= prod_{i<=k}(q^i - 1)), and `gaG_eq` (needs g_0, g_1 split completely, from the numerical data). Fix: one sentence with these facts and the pointer.

### F10 [minor] Statements and definitions that defer to "the Lean line"
D1 (a) ("the lattice conditions of the Lean line"), L7 ("Witt and amplitude data of X (Lean line)"), L8 ("a choice of local data ... and a Bessel datum ... (Lean line)"), L6 Step 2 (ii), (iv). Objects of a printed statement are undefined (W2, W6). Fix: describe the data in one sentence each (Witt data: isometries delta_u of the hermitian space of X onto that of P sending the isotropic basis to the fixed hyperbolic basis and z_u to the vector of the word; amplitude data: chi(p) of modulus one and unitaries pi_B(p) with the value formula of D1 (a); local data with parameter theta: transport matrices at the places, a lowest-K-type point, probability Haar measures on the Bessel stabilisers and the quotient measures, the measure on N being mu_{N,theta}; Bessel datum: at every place W_{u,v}(gamma) = B(sigma(gamma)w) for a smooth Bessel map B), keeping the Lean structures in the Lean line.

### F11 [minor] "Window of constant C_1" undefined (D1 (b), L9)
Lean `Formalism.MainNotions.S.normWin`: b^{-C_1m^2} <= theta <= b^{C_1m^2}. Fix: define it in D1 (b).

### F12 [minor] L9 Step 2: notation and one mis-attribution
Fixed letters reused (f for the dual tuple, P for the frame, J, A, and |Phi| for the number of infinite places of a general CM field E) against W6/C.1; "N(D) = |d_E| because E/F is unramified": the norm of the different is |d_E| for every number field, unramifiedness gives |d_E| = |d_F|^2. Fix: rename (frame e, dual tuple e^vee, matrix cal J, model cal A, |Sigma_infty(E)|) and correct the attribution.

### F13 [minor] Theorem Step 1: the pointer `gapEv_closed_of` without the mechanism
Its body is `gapRowT` + `residEv_closed_free`: the standing hypotheses hold eventually along each family with its own constants (`first_section_hypotheses_at_family_constants`) and imply the gap hypothesis once C_l >= 16 and C' >= 29 (`gap_hypothesis_of_hypotheses`). Routine, but the sentence should say so.

### F14 [minor] Overfull boxes (19 > 10pt, max 81pt)
Long Lean names in pointers without break points after the namespace prefix (`GlobalTheory.T.covolume...`). Fix: add `\allowbreak`.

### F15 [minor] Order issue for the editors (not repairable in this file)
The printed form needs the ranks row; P14.S4.W19 applies the mass-ratio form (Remark `rk`), which needs P14.S4.W20.L1 (a), later than W19. The writer reported it in the evidence; the editors must re-run the order check.

## Per unit

| unit | verdict | evidence |
|---|---|---|
| D1 | minor (F10, F11) | `S.TermTie`, `S.LoopTie` fields read; `BridgeLemma.RowBound`, `RowsND`, `RowsDeg`, `RowsOne`, `clsND`, `clsOne`, `oneB`; `UnitaryVolumeMass.FormAt`, `S.gaG` (product over primes of O_{E+} containing g_0 or g_1), `Cnt.massRows`: agree |
| notation (CH, Par, Mr, nd, dg, one, size, H) | correct | `Cnt.Hyp`, `Hyp0`, `Stand`, `vand`, `uS`, `LatticeSumBounds.Params`, `XiHyp`, `ndRow`, `degRow`, `bigH`, `Cnt.Xi`, `XiB`, `NT`, `HHZ`, `sizeZ`, `RowsConc.ConcTie`, `TFrameAt`, `PX.RanksF`/`FamilyMidVolume`/`UnderF`/`hyp`: agree |
| L1 | minor (F7) | `NonDegSum`, `DegSum`, `SingleRowBound`, `GainSqrt`, `ExpSumLe'`; K_0 = 16C^32 checked in `sumNondegenerateRowsLe`; (iv), (v) redone |
| L2 | correct | `PB.LoopsJoint`, `t_LoopsJoint` (K_0 = max of three, monotonicity in K_0), `rowLoops_of_input`, `SubFamily` |
| L3 | correct | `loopsAmp_at` proof read: capping rho = exp((C_Gamma - min) m^5 f L), log rho <= k/8, A_l = A_0 rho^3, `log_size`, `loopsAmp_of_classes`, `loopsInput_of_amp`; the text states it for an abstract system of terms, which is what the proof uses |
| L4 | major (F5) | `rowsSC_at` proof read; `fibre_le`, `lam_eq_of_row`, `window`, `gam_mul_le`, `ddC_eq` |
| L5 | major (F2, F3), minor (F9) | `loop_evaluation_threshold_zero` proof read: C = max(C_*, C_3, C_T, 1), C_3 = 408 e pi, C'_0 = max(0,K_0), C_{l,0} = max(1,4,3+6log(3A_0)) (equal to the printed values) |
| L6 | major (F4), minor (F8, F10) | `rows_along_family` (constants, theta = max(40, thr1, thr2)), `rows_three_bounds`, `rowsOne_of` (conditions on C), `rows_RowsND_record`, `rows_ND_record`, `rows_l`, `rows_R`, `rows_Phi`, `NonDegRow`/`nTot` (algebra of (iv) redone); the main line is on the page, the real steps in the Ledger |
| L7 | minor (F10) | `stabiliserCovolume_relevantTerm_le_heightPow` = `LoopVol.volRC_le`: statement agrees |
| L8 | minor (F10) | `localBesselJFactor_all_words_of_gap`, `LoopTerm.JFactN`: statement agrees |
| L9 | blocker (F1), minor (F12) | `CovNFormula`, `eN`, `covN`, `CovNFormulaPf.main` (proof read), `transportedFundDomain_volume_classical`, `covolume_integral_unipotentRadical_real_points` (exponents agree), `covWinN_of` (theta = 1) |
| R18 (theorem) | major (F4), minor (F6, F13, F15) | `LoopRowS`, `loop_rows_closed_gap` (proof read), `loopRows_of_large_gap_discreteSeries`, `loopRows_of_rowsFinDim_alt`, `loopRowS_of_sub`, `loopRowS_of_raised` (uses `loop_kernels` = `loopCores`, `subfamilyAlt` = `t_SubFamily`), `gapEv_closed_of`, `hyFG`, `SSel`/`SSelF`, `TuSize` |
| Remark rk | correct | `loopRows_of_rowsFinDim_alt`: `MassRatioUnderVolume` (supplied by P5.S3.R16 via `VolRatioFromSiegelWeil.volumeRatio` in `at_choice_alt`) and `TwistSelection` |
| Ledger | correct, two items to add (F2, F4) | items (1) to (11) are real arguments (dominated subtrees 37 to 280); none is a routine verification |

Completeness: the one unit is present, labelled `res:P8.S5.R18`, origin mark and Lean line present; D1 and L1 to L9 carry origin marks and Lean lines. Density: appropriate (abstract half written out, concrete half sketched with all intermediate statements); no textbook re-derivation to cut.

## Repair (done by the referee)

All findings F1 to F14 were repaired in `tex/sections/P8_S5_g.tex` (one line per finding under "REVIEW RESPONSES" in the evidence file); F14 only in part (15 overfull boxes > 10pt remain, max 36pt, long Lean names in pointers); F15 is an editor action (order check of P14.S4.W19 against P14.S4.W20.L1). Each changed statement and proof was re-checked against the Lean declarations named above. Build after repair (`--name P8_S5_g`): OK, 21 pages, 0 undefined control sequences, 0 missing glyphs, 49 undefined references (other chunks, including `res:A.6.1`, which no file defines yet).
