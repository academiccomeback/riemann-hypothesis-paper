# Referee report: chunk P8_S4_f (unit P8.S4.R07, "The archimedean carrier")

Files: `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex`, evidence `P8_S4_f.evidence.md`.
Unit P8.S4.R07 (theorem) with its delivered split L1-L8 (rule W9). Statement checked against `GlobalTheory.CarrierGap.carrierP`, `PoincareAmplitudeLowerBounds.CarrierP`, `SpectralTiesReal.CarrierFull` and all definitions they use (StatementC, StatementTB, StatementSz, StatementJ, PrimeToDifferent, RealObj, DataInst, Hyp0, SzHyp); proofs checked against `carrierP`, `carrierP_of_compact_model`, `real_inputs_closed_compact_support_of`, `real_inputs_concrete_holds`, `poisson_input_of_parts`, `PBASM.core`, `jct_parts_loc_cpt` (statement), `off_diagonal_lift_bound_of_places`, `lemma_E_of_model`, `Dx1.d_lemmaEOfRR0`, `estBlockOfSumForm_ok`, `carrierXSideP_of_leaves`. All 28 pointers of kind (c) checked with sig/src.

Build of the draft (`--name P8_S4_f_ref`): OK, 26 pages, 0 undefined control sequences, 41 undefined references (other chunks), 12 overfull boxes (max 61pt).

## Verdict per unit

| unit | verdict |
|---|---|
| L1 (construction: Hida settings, size data, kernels, tower datum) | major (findings 2, 6, 7, 8) |
| L2 (real inputs) | major (findings 1, 9) |
| L3 (tie data, cut-off vectors, hypotheses, carrier) | major (findings 1, 2, 11) |
| R07 (theorem statement) | major (inherits 1, 2); quantifier order, constants and hypotheses (H1)-(H7) otherwise exactly as `CarrierP` |
| L4 (real inputs from place-wise statements) | major (findings 3, 10); (i)-(iii), (v)-(viii) correct |
| L6 (built bounds) | major (findings 4, 5, 15) |
| L5 (place-wise statements from built inputs) | minor (findings 12, 13) |
| L7 (archimedean uniform constants) | minor (finding 14) |
| L8 (carrier side) | minor (findings 16, 17); constants C_A^0, C_q, k_0, C'_0 = 29, C_{l,0} verified against `carrierXSideP_of_leaves` |
| proof of R07 | correct (matches `carrierP` and `carrierP_of_compact_model`) |
| Ledger remark | justified except (P6) (finding 12) and the residue step (finding 14) |

## Findings (as found in the writer's draft)

1. **major** - conventions, L2 (viii), L3 (C3)(a), (P8). The chunk declares inner products "linear in the first variable", but writes G(p,q) = <V_t(q),V_t(p)>, copied from Lean `TB.Data.Cutoff`, `C.PropGram` (`inner ℂ (Vt q) (Vt p)`, Mathlib: conjugate-linear in the first argument). With the declared convention the printed identity is the complex conjugate of Lean's. Fix: conjugate-linear in the first variable, as in P8.S3.R05 (A14).
2. **major** - statement of R07 not self-contained (W2). Hypotheses refer to objects "of the Lean line": the four monomials of the threshold set (enters (H5) via Theta'; `Sz.xHat`, `lamHat`, `lamPrimeHat`), the row index of D* (`Sz.rowIdx`), the sign normalisation of w(p) (`DataInst.signAux`), the normalisation of D-frame pairs ((H7); `RealObj.IsDFrame`), the measure of the pinning ((H7); `RealObj.muStab`), "regular gamma" undefined (`RealObj.IsReg`), and the tie-datum compatibilities "as listed in the Lean line" ((H1) data; `STies`, `S.AutTie`). Fix: print the short formulas; list the compatibilities in words; keep and name the remaining deep stops.
3. **major** - L4, proof of (iv). With iota_infty built from the embeddings of S, the claimed identities N^1(conj iota_infty(t)) = N^st(t,t) and psi_infty(l, conj c) = exp(-2 pi i <dm(l),c>) are false in general (the correct computation needs no conjugation, or, as in Lean, a partial conjugation); the dual-lattice sentence uses the pairing Re sum c_x c'_x, inconsistent with the inner product Re sum c_x conj(c'_x), and adds "up to the sign of l". Lean `poisson_input_of_parts`: fixed embeddings `w.embedding`, `Cx2.cj`, phi~ = phi o cj, dm_i(l) = `J.dm` (-l). Fix: rewrite following Lean.
4. **major** - L6, Step 3 (wave product argument). The off-diagonal sum is claimed to be size(a) N^(l) and the diagonal sums prod X^K size(a) sum theta N^0, with unnormalised local Gram kernels and mixtures; the product of unnormalised mixtures gives sum theta(a') size(a') N^0(a'), so the displayed equalities are false. Lean `KB.WaveLoc` uses `KB.gN` = gramLoc/size_v, `KB.mix` of normalised kernels and `KB.hatB` with factor 1/dl. Fix: normalise; then both identities hold without size factors.
5. **major** - L6 statement. (d) states the top-diagonal bound only as "the analogue [of (c)] holds on the top diagonal", but `JC.LiftTopDiag` is a different inequality (Re N^st(r+1,s,a;t,t) <= prod_{v in B} (|t|_v lambda^top)^{2K} sum theta_B Re N^st(r+1,s,a';t,t)); the lift bounds below the top (range i <= r, `JC.LiftBelowTop`) are not written; (c) omits "for every theta > 0"; (b) the factors dl(i) are called "explicit positive" but not given (`KB.dlB` = rd^{2 nu}/delta_g). L5 and (P5) use these statements. Fix: state them.
6. **minor** - L1: Lean totality conventions used silently (x/0 = 0 in beta_c; sSup of empty or unbounded sets = 0 in s_w, s^long_w; sqrt of negative = 0 in lambda'_b). Fix: state them (C.1.6).
7. **minor** - L1(d): iota_infty described as using "the embedding chosen by S"; Lean `J.cemb` uses one fixed embedding per place. Covolume unaffected, but the proof of (iv) depends on it. Fix: fixed embeddings iota_x plus remark.
8. **minor** - L1(c)(S5): real place data omit k >= 1, T > 0, T' > 0 (`B.RealPlaceData.k_pos`, `T_pos`, `T'_pos`). Fix: add.
9. **minor** - L2 (iv): "additive injections emb_i" (Lean `J.Frames`: injective only for 1 <= i <= r+1); Fourier normalisation unspecified. Fix: state both.
10. **minor** - L4: (P4) said "property (iii)" (includes the l = 0 identity, not part of `C.PlaneWaveBoundAllPlaces`); (P7) "there are j_v" while L4 takes j_v given (`C.LemmaE S jv`). Fix wording.
11. **minor** - L3(d): "consecutive entries differ by more than" (Lean: lambda_i - lambda_{i+1} > ...); range of l for v_l missing; b'(rho) undefined (Lean `S.bTop` = -u_k(u_0,rho)); "Vandermonde dimension" undefined (`SizeData.dimPi`). Fix: make precise.
12. **minor** - L5 (P6): routine step filed as Ledger (L7) (`estBlockOfSumForm_ok`, 20 lines: enlarge the support of theta, N^0-sum >= 0, M <= bound). Fix: one sentence with pointers `corollary_T_of_sum_form`, `blockEstimateOfCosetSum`.
13. **minor** - L5 (P5): top case described as "choice of big places as in (P4)"; Lean (lines 451-548) uses a three-valued pi, product vectors theta_{pi^{-1}(1)} x theta_{pi^{-1}(2)}, 2x2 positivity and the product lemma `third_polynomial_prime_combine`. Fix: describe; the product lemma stays ledgered.
14. **minor** - L7 Step 3: the Gamma_lev(0) bookkeeping is declared not reconstructed (INFERRED), but `Dx1.d_lemmaEOfRR0` (16 lines) is a direct rewriting R_v(theta,0,a;0,0) = Gamma_lev(0)^{-1} R^loc(F_theta,0,a;0,0) plus `level_zero_holds`, `good_of_admissible`; these two are cited but missing from the printed Ledger (L6); Gamma_lev never defined (`D.GamLev`). Fix: reconstruct, point, add to ledger, define.
15. **minor** - "Built place data": R^loc is called the principal hermitian lattice in general; Lean identifies the two only at level 0 with empty points (`D.LevelZero`). Fix wording (also in L6 Step 1 and Ledger (L1)).
16. **minor** - L8 Step 1: `deOf_eq` is said to use "the last clause of the numerical data"; it uses u_k(u,rho) = v_{k-1}(rho) - 1/2 at non-top places (`last_shifted_parameter_eq`). Fix.
17. **minor** - L8 Step 1: `gapOK_of_big` paraphrased vaguely; its statement is GapOK for the gap 16(2r_S+k+1)^19 when 2r_S+k+1 >= 1801. Fix.

Checked and correct: R07 quantifier order (exists C_4 >= 1, C_A^0; forall C_A; forall C_0, C_G, C_Delta, c_T, C_b with the six side conditions; exists k_0; forall C_g, c_b, C_w, c_T', C_T, C_0' with c_b, c_T' > 0; exists C'_0, C_{l,0}; forall C', C_l; data; (H1)-(H7)); (C0)-(C5) against `CarrierFull`, `Compat`, `BaseFromX`, `TopTie`, `VJoint`, `VtPt`, `dOf`; j_n against `IntNX`, `kapN` (rfl `intN_massDataY`); Hyp_0 against `StandingHypotheses`, `StandingNumericalData`; SH against `J.SzHyp`, `Glob.Hyp`, `Cfg.Ok`, `Cfg.Small`, `MassRatios`, `LBound`, `ColumnCount`, `ChoiceOfT`, `FormalDegreeLower`; L1 kernels, lattices, sizes against `StatementC`, `mkData`, `J.thrS`, `J.thrP`, `S6.perLat/liftLat/dualLat/dualIdl/nuBlock`; L2 against `TB.Data.*`, `PB.RealInputs`, `J.Frames`, `J.WaveFn`; L4 against `RealInputsConcrete`; L6 against `KB.BuiltBounds2Cpt`, `PBASM.core` (C_c = max(c_1..c_8, 28e), C_4 absolute, truncation `cutN`); L7 against `ArchimedeanUniformConstantsCompactSupport`, `jvModel`, `IsModelPlace`; L8 against `CarrierSideBoundPositive`, `CarrierDataBound`. All 28 pointers exist and state what the sentences say; none hides an essential argument.

## Repair

All findings repaired in place (see "REVIEW RESPONSES" in the evidence file); finding 2 only partly: the internal content of the measure and local compatibilities of the tie datum, of the local volume factors and I_C entering j_n, of the local orbital operator V_j and of the section property in (S5) remain named one-level stops.
Build after repair (`--name P8_S4_f`): OK, 29 pages, 0 undefined control sequences, 42 undefined references (other chunks), 16 overfull boxes (max 60pt).
