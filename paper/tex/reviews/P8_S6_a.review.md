# Referee report: P8_S6_a (unit P8.S6.R05, "Type bound and the degenerate diagonal part")

Draft: `sections/P8_S6_a.tex` (writer's version saved at `build/scratch_P8_S6_a_referee/P8_S6_a.orig.tex`).
Build of the draft: `build_section.py ... --name P8_S6_a_ref`: OK, 19 pages, 0 undefined control sequences, 46 undefined references (all other sections).
Build after repair (`--name P8_S6_a`): OK, 20 pages, 0 undefined control sequences, 48 undefined references (all other sections; new ones: `res:P8.S5.R11.L6`).

## Verdict per unit

**P8.S6.R05 (Definition D1, Lemmas L1 to L7, Theorem, Ledger): major** (no blocker). The two printed statements of the theorem are faithful to the Lean roots and the main line of both proofs is correct and follows the formalization. Four major findings concern definitions and one pointer in the intermediate lemmas; all are repaired.

### Statement checks (Lean, what it says, verdict)

- Theorem (i) vs `Formalism.L2.SG.RowsPos.TypeP` (SR, source lines 18-23): quantifier order ∀Cg cb Cw cT CT C0, 0<cb, 0<cT, ∃CH Ch Cp ≥ 0, ∀Cs ≥ Cp+4, ∃C0, ∀C ≥ C0, ∃C'0 Cl0, ∀C' ≥ C'0, Cl ≥ Cl0, ∀ D large2 X Y u, Ties → KTwoHypotheses → ConcTie → TypeAt. Printed form matches, except that it prints C0♯ ≥ 0, which TypeP does not state; the proof does give it (`typeBound_of_amplitude_pairs` takes C0 from `AmpP`, which has `0 ≤ C₀`). Correct; the strengthening needed a remark (finding m5).
- Theorem (ii) vs `KppDiagP` (SR): thresholds C'0, Cl0 after the six constants; extra hypothesis `(Y.tO u u).AbsConv`; conclusion `Summable (degSet.indicator ‖op‖) ∧ ‖part degSet‖² ≤ duC·exp(-k f log k)` with `duC = dim C_u`. Printed form matches.
- D1 (T3): `k2a`, `k2e`, `k2Del` = `Nloc (ddS D) rS j (δ j)` = N(δ_j 𝔡^{-2e(j)}), `k2S`, `k2sg` (fold max 1 over `k2ends` = {1≤l≤j : δ_l≠0}), `absReal`, `frameExp`, `Hb b C m f = b^{C m² f}`, `H1C = b^{CH m}`: all match. Totality conventions (natural subtraction in `frameExp`, Lean real power of a negative base when C<0, `part` read as 0 when not summable, `relIndex` 0 for an infinite index) were not all stated (finding m6).
- D1 (T2): `jT t = rS - finrank(Isp ...)` with `Isp F F' = F.X ⊓ F'.X`; `labT` = D_l for l ≤ jT, 0 after; `Dl` = `leadMinorE (Zhat F F') l` (0 for l > rS+1); `relSet = degSet ∩ relevant`. Match.
- D1 (T4) vs `TypeAt` (DimFormC.lean:40-45): match; `allPairs S` = pairs in S with the same row (StatementPB.lean:65).
- D1 (T5): `KTwoHypotheses = Hyp0 ∧ KTwoParameterConditions` and the seven clauses (K1)-(K7) including `IsCMUnram`: match. `ConcTie` (RowsConc.lean:57-63): the draft described the additive character as one "of the finite adeles"; in Lean ψ : AddChar (AdeleRing (𝓞 F) F) ℂ (full adeles) with `IsCharAF` (continuous, unitary, trivial on F, non-trivial) and `IsStdChar` (archimedean component exp(2πi Σ Re)). Major finding M4.
- L1: (a) `irrVec_nohyp` (PR): unconditional, match. (b) `JPosC_holds` (PR): uses only the coprimality in (K6), match. (c) `DelC_holds` (PR): threshold C0 = 2(CH+1), thresholds 0; uses only `hH.1.2.1` (numerical data, `PFHost_of_data`, from d_E = d_F²); match. (d) `cosetsC_holds` (PR): Cc = 21+4|CH|, Cl0 = 1, works for every real CH (`kloostermanCosetSum_le` takes CH : ℝ); match. (e) `DimFormC` (SR) under ConcTie: match. (f) `PgLe.pgLeC_of` (PR): thresholds 0, holds under KH for any constants; match.
- L2 vs `NormExpDegC`: match. L3 vs `kppDiag_of_pairs`, `pairAbs_le_ampSum`, `pairsDeg_of_amp` (PR): match.
- L4 vs `fin_bound` (PR; hypotheses C ≥ 0, Ch ≥ 0, Cs ≥ Cp+4): match. `k2A1`: match.
- L5 (a) vs `rank_contribution_le` (C ≥ 0) and `k2A` (natural exponent j(k-1-j)f, equal to the real one since k ≥ m+3 structurally): match. (b) vs `S6.FinalSum` and `final_sum_bound` (witness 16C+C^32): match.
- L6 vs `AmpP`/`AmpAt` (SR): match. L7 vs `PairsP`/`PairsAt` (SR): match; `pair_count_bound_of_siegel_mass` (PR) gives Cp = 16, Ch = 300000·Ca, Cl' = 42·Ca with Ca = max(1, 2(CH+1), CT), C'0 = 1, Cl0 = max(1, Cl'); match. These two statements contain ω(t), whose definition in the draft was incomplete or wrong (major finding M1).

### Proof checks

- Theorem (i): follows `typeBound_of_amplitude_pairs` (PR) step for step (the constants, `Real.mul_self_sqrt`, `termAmplitudeFactor_nonneg` with C ≥ 0, summation, L7). Correct.
- Theorem (ii): follows `pairs_degree_bound` and `diagonalBound_pos_of_degreeCutoff` (PR). Checked: C = max(C0♯, 2(CH+1), 0); Cc = 21+4|CH|; Cf = 1+C+C²+Ch²+Cc²; Lean's last threshold `k2C0 Cf` is a `Classical.choose` witness of `FinalSum`, whereas the text uses the explicit 16Cf+Cf^32 from `final_sum_bound`. Both are valid for an existence statement. (S3) from `ggBound` with `Y.psi_ne` and `card_ge_three`; (S4) `rowOrth`; (S5) `corankPosC_holds`; norm expansion `normExpDegC_holds`. Correct.
- L1(c): redone by hand: (2H1)^{4 rS f} ≤ b^{(CH m+1)·2m f} ≤ b^{2(CH+1)m² f} ≤ H(C). Correct. L1(f): (kb)^8 ≥ 256k ≥ 12f, so (1+3/g)^f ≤ e^{1/4}. Correct.
- L4 Step 1: j+1+(Cp-Cs)k ≤ rS+1-4k ≤ -3rS iff 4rS+1 ≤ 4k, true since k ≥ rS+3. Correct (`label_sum`).
- L5(b): exponent count redone (positive part ≤ ¼kf log k, negative part ≥ (15/8)(k-2)f log k ≥ (5/4)kf log k for k ≥ 6). Correct.
- L6: the main line (Steps 0-9) follows `amplitudeBound_of_localData_of_tailBound` (PR, lines 113-226). Step 9 checked: v^{k(rS-j)f}A0^f = v^{-jkf}2^{rS² f}; `amplitude_arithmetic` threshold 100(CH+10) ≥ 16πe. Correct. Step 3's positivity claim was mis-pointed (major finding M3).
- L7: main line follows `pair_count_bound_of_siegel_mass` (PR). `RowsOrbC` (the factor (T_u-1)^f) and `rowsMean` (PR) checked. Step 3 printed a wrong definition of the definite quotient model (major finding M2). In Step 2 a routine bound had been filed under the Ledger (finding m3).

### Completeness
The single unit is present with label `res:P8.S6.R05`, `\Origin{F}` and a `\Lean` line; the sub-results D1, L1-L7 are labelled `res:P8.S6.R05.*`. The 25-page estimate is covered in 20 pages, with the whole main line on the page. Ledger items (1), (2), (3), (4), (6), (7), (8) are real arguments with large cones (dominated subtrees of 222, 172, 194, 294, 600, 172, 138 declarations) and are justified. Item (5) was partly routine (m3), and item (9) hid a short argument that can be sketched (m4).

## Findings (as found in the draft) and fixes

**M1 (major), normal forms and the index weight (paragraph before L6; enters the statements of L6 and L7 through ω(t)).** The draft (a) left the relations of the dual family to "the orthogonality relations of the Lean structure", (b) described the reference lattice only as "built from the fractional ideals 𝔡^{±(r_S-a)} on the frame vectors and the dual family", and (c) described L_N(Λ) as "the lattice induced by Λ on the common part of the two flags". (c) is wrong: `latL F F' Λ = rs (perp (F.X ⊔ F'.X)) ⊓ (Λ ⊔ rs F.X)` = (Λ+X(N_F)) ∩ (X(N_F)+X(N_F'))^⊥. Lean: `GlobalTheory.DegCnt.NF` (fields `ist_e`, `ist_e'`, `normalForm_dual_orthogonal_last`, `ist_iso`, `posdef`), `NF.P0`, `NF.Ref`, `NF.Wn`, `NF.aa`, `NF.R`, `FlagD.InN`, `HermLat.latL`, `HL.invVol`. *Fix:* all of these written out (flags, the four relations of the ι_b, the positivity condition, P_N, W_N, Ref_N(L) = P_N + (L ∩ W_N), L_N(Λ), the unipotent radical condition, and "an infinite index is read as 0").

**M2 (major), L7 Step 3 / definition of a definite quotient model.** The draft required X(F_u)^⊥ = W + X(F_u). This is impossible for dim W = k: dim X(F_u)^⊥ = r_S+k+1, whereas dim(W+X(F_u)) = r_S+k. Lean `DegAsm.IsEmb`: v is orthogonal to all frame vectors (z_u included) iff v ∈ W + X(F_u). *Fix:* (X(F_u)+E z_u)^⊥ = W ⊕ X(F_u), and total positivity stated explicitly (`Mass.PD`).

**M3 (major), L6 Step 3 pointer.** The draft said "ω_N(Λ) > 0 for every adapted N ... (formalized as `GlobalTheory.DegAsm.WeightInf.main`)". `WeightInf.main` proves positivity only for N with `N.IsTerm g Λ`, not for adapted N. What it does state, and what the proof uses (`hinf.1`, `hinf.2.1`, `hinf.2.2`), is: 0 ≤ ω(t) ≤ ω_N(Λ_t) for adapted N, and the infimum property. *Fix:* sentence replaced by exactly these three facts. Positivity is not needed.

**M4 (major), D1 (T5) concentration tie, a hypothesis of the main theorem.** The draft spoke of "a standard additive character of the finite adeles of F". Lean `ConcTie` has ψ on `AdeleRing (𝓞 F) F` (full adeles), with `IsCharAF` and `IsStdChar` (archimedean normalisation). The tie is also already defined before `res:P8.S5.R11.L6` (P8_S5_e), so the draft redefined it locally (W6). *Fix:* the text now refers to that definition and recalls it with the correct character conditions.

**m1 (minor), L1(d), method of the lattice sum.** The draft justified Σ_y w_l(y) ≤ (64R_l)^{2f} by "a count of the points of O_E in the boxes {|τ(y)| ≤ 2^i R_l ∀τ}". That method does not work: with boxes uniform in τ, the weight on a shell is controlled by only one coordinate, and Σ_i 2^{2fi}2^{-3i} diverges for f ≥ 2. The real input is the lemma `Formalism.MainNotions.LatticeSumConvergence.LatSum_holds` (through `WeightedLatticeSum.latSum`, dom 18), which the draft did not name: for points with Π_i|p_i-q_i| ≥ 1, cells of side ½ in each real coordinate contain at most one point, and the weight factorises over the 2f real coordinates. *Fix:* method rewritten and pointer added.

**m2 (minor), L1(d), two side claims.** The integrality of the labels was asserted without reason. It holds because `labFacts_conc`/`minorInt_conc` use frame vectors lying in the unimodular row lattice (`pair_int`). Also, "log f ≤ r_S²" is not used by `final_arith`. *Fix:* reason and pointer added; the hypotheses actually used (log rd_E ≤ L_x/C_l, j ≤ r_S ≤ m, |Pl| = f, C_l ≥ 1) are listed.

**m3 (minor), L7 Step 2 / Ledger (5).** The upper bound D_b(t) ≤ (H(2(C_H+1))S(t)²)^{r_S} is routine and had been filed in the Ledger. It is the L1(c) argument for each l in the support (`Formalism.L2.SG.KappaOffDiagonal.localNorm_le_height_sq`) together with at most r_S factors ≥ 1 (`PairsLab.norms_of_relevant`, PR). *Fix:* one sentence with pointers. Ledger (5) is restricted to the two lower bounds (`DegCnt.Absorb.exists_absorbing_ideal`).

**m4 (minor), L1(b) / Ledger (9).** The identity-type argument (`isIdentity_of_equal_flags`, PR) has a short main line that the draft hid in the Ledger: (1) a unit scalar c with c c̄ = 1 (`id_scal`); (2) c is integral, hence a root of unity by Kronecker (`id_unit`, PR); (3) c ≡ 1 mod every 𝔓 | g, by pairing with z_u, admissibility, unimodularity and T_u ∉ 𝔓 (`id_cong`, PR); (4) hence c = 1 (`id_root`); (5) a unipotent lift (`id_lift`). *Fix:* steps (2) to (4) written with pointers; (1) and (5) stay in Ledger (9).

**m5 (minor), Theorem (i): C_0♯ ≥ 0 is stronger than `TypeP`.** There was no remark. *Fix:* `rem:P8.S6.R05.form` added; it also records the explicit threshold used in place of Lean's `Classical.choose` witness `k2C0`.

**m6 (minor), D1 totality conventions.** These were not made explicit: `frameExp` uses natural subtraction; (C/k)^y with C < 0 has a negative base (Lean rpow convention, never used); `part` is read as 0 for a non-summable family; ω_N with an infinite index (fixed under M1). *Fix:* sentences added in (T1) and in the remark after D1.

**m7 (minor), Trip.** `DegCnt.Trip HW g L j x x'` is used with j = r_S (`PerRowC`, `pairs_sum_le`); the draft's Trip(L_0;x,x') did not say which j. *Fix:* "both with j = r_S".

**m8 (minor), L1(b), wrong cross-reference.** The draft wrote "the normal forms used in res:P8.S6.R05.L3 below". L3 has no normal forms, and the normal form used here (`S6.NFFull`, from `exists_nfFull_of_relevant_of_G_eq_zero`) is not the term normal form `DegCnt.NF` defined before L6. *Fix:* reworded. The one property used in (c) (D_j ≠ 0) is stated, and the two notions are distinguished.

**m9 (minor), L1(e), main line of Ledger (1).** The intermediate statement was missing. `dimFormC_of` (PR) writes the double cosets as a disjoint union of fibres over Λ ∈ R(u) and proves Γ_1 w_u(Λ) ≤ #fibre(Λ) (`FibreBound`). *Fix:* stated.

**m10 (minor), notation and exposition.** L3 wrote (S3) as "P_gΓ_1·1-Γ ⪰ 0" (P8.S3.R01 uses Id); the opening paragraph called K''(u,u) the sum over the *relevant* degenerate terms (it is part(T_deg), over all degenerate terms); Ledger (4) had a stray ";,"; L1(c) used N(𝔡) = rd_E^{2f} without its source (d_E = d_F², numerical data of Hyp_0, `PFHost_of_data`). *Fix:* all four corrected.

## Not changed (checked and accepted)
- Ledger items (1), (2), (3), (4), (6), (7), (8): real arguments with large cones; the main line and the intermediate statement of each are on the page.
- The use of the reduction datum of Part XIV in (T1) follows P8_S2_a, which restates clauses (Y1)-(Y5).
- `GlobalTheory.amplitude_arithmetic`, `DegAsm.sum_pairBd_mul_datBd_le`, `unitaryHostFieldArithmeticConditions` (via `hostC`, dom 14), `definite_quotient_model_exists` (dom 16) and `isometricEmbeddedDatumPairs_encard_isometry_smul` (dom 26) are accepted as routine pointers: explicit real-arithmetic or linear-algebra statements whose method the text states.
