# Evidence: chunk P2_S3_b (Part II, section 3, units P2.S3.R08 to P2.S3.R11)

Output: `paper/tex/sections/P2_S3_b.tex`. Units in file order: P2.S3.R08, P2.S3.R08a, P2.S3.R09, P2.S3.R10, P2.S3.R11, plus two auxiliary lemmas written before the units that use them:
`res:P2.S3.R10.L1` (real primitive characters; used by P2.S3.R10 (b) and P2.S3.R11) and `res:P2.S3.R11.L1` (g_chi as a tail integral). No unit is Ready C or D, so no statement pass was needed; no ledger entry.

Evidence labels: PROOF-READ = Lean proof body read and the text follows it; STATEMENT-READ = statement only; INFERRED = not read.

## P2.S3.R08 One selection stage (proposition, Origin F)

Lean read:
- `QH.stage` (StagePow.lean 41-171, with private `stage_log`, `stage_pow`): PROOF-READ, whole file.
- `QH.twist_prim` (TwistPrim.lean): PROOF-READ. It rests on `Formalism.HermitianLattices.ThinSetIntegral.twist_is_primitive_character` (PROOF-READ: `prim_mul` + `qc_prim`; `prim_mul` itself STATEMENT-READ, quoted in the text as the standard fact "product of primitive characters to coprime moduli is primitive") and `Formalism.HermitianLattices.ZeroFreeRegionGL2.twist_evaluation_formula` (STATEMENT-READ: value formula for all n).
- `QH.ind_unique` (IndUnique.lean): PROOF-READ.
- `QH.BoxAll`, `QH.Ind`, `QH.J`, `QH.Box`, `QH.GoodC`, `QH.S`, `QH.admitted`, `QH.MeanSq`, `ZeroFreeRegionGL2.ZeroFreeBox`, `Gchi`, `logDerivLAtOne`, `cN`, `PPset`: definitions read.
- Statements of the lemmas called: `QH.box_of_S` (P2.S3.R07 (e)), `QH.meanSqK` (P2.S3.R04), `QH.count_bad` (P2.S2.R11 (b)), `QH.bad_share` (P2.S3.R05 (c)), `count_a` (P2.S2.R16): STATEMENT-READ (they are earlier units).

Differences of route (equivalent): (b) is proved via the uniqueness of the primitive character inducing a given character (Davenport ch. 5), where Lean goes through `factorsThrough_gcd` and conductor = modulus (which is the proof of that uniqueness). In (c) the paper states (iii) for the twist xi_q directly; the Lean statement counts q for which some primitive character agreeing with xi(v)(v/q) off some M != 0 fails `Box`; the equivalence is the step at lines 134-139 of the Lean proof (PROOF-READ again in the repair pass) and is now stated in a Remark after the proof (via (a), (b), (ii)).
Constants: C = 403 is the constant of P2.S3.R07 (e) as printed in P2_S3_a (Lean: `stage` takes C from `box_of_S`, which takes it from `kappaC`, where C = 400 C_0 + 1 with C_0 of `tail_mertens`; the paper's explicit Mertens bound R07 (f) gives 403; the value of C is used only inside the "Q-good" notion of P2.S3.R09, whose L'/L bound in (G3) comes from P2.S3.R07 (b) instead). The threshold Y_1 is that of R07 (e) for (eps, K) (R07 (e) as printed has no tau in its threshold; Lean's `box_of_S` takes tau as an argument but its Y_0 does not depend on it). U_0 = max(4, (2C_b/eta)^{40/21}) made explicit (Lean: `stage_pow` eventual statement); C_b >= 0 as stated in P2.S2.R11 (Lean uses |C_b|).
Notation: the conductor of xi is written N_xi (sketch: f, a fixed letter of C.1); integer arguments of characters are v; the auxiliary modulus of the proof of (b) is N_3 = N_1N_2M (was L).
Results used not in deps: none beyond deps (P2.S2.R02 and P2.S2.R15 enter only through P2.S2.R16, as the note says; not cited directly).

## P2.S3.R08a Good pairs (definition, Origin F)

Lean read: `UpperTheory.Top.PairGood`, `tw`, `ZeroBox`, `height`, `PairGood.mono`, `PairEx`, `RealBox`, `ThinH` (whole file PairGood.lean, 47 lines); `UpperTheory.Top.WinPair` (ExistsPageN.lean 27-38); `Formalism.HC.An.Induces`, `An.gChi`, `An.logDerivativeAtOne`, `An.G`, `An.sumLamChi`; `Formalism.HC.PChar`, `PChar.val`, `PChar.IsReal`: all definitions read.
Agreement with the sketch: exact. Totality: Lean allows M = 0 and all real eps, Y; the paper restricts to M >= 1, eps > 0, Y > 1 (as the note says). The comments after the definition (uniqueness and non-principality of chi, monotonicity in X) are proved in the text; uniqueness by P2.S3.R08 (b); non-principality by a CRT argument (INFERRED-free: elementary, written out); monotonicity = `PairGood.mono` (PROOF-READ).
Observation: in Lean's proof of (G4) (inside `pairEx`) the reality of rho is never used; the definition keeps it, as Lean does.

## P2.S3.R09 Existence of good auxiliary pairs (theorem, Origin F)

Lean read, all PROOF-READ: `QH.pairEx` (pairEx.lean 112-170) with private `pairEx_lift`, `pairEx_box` (17-60), `pairEx_g` (61-78), `log_exp_product_bounds` (79-110); `QH.pair_exists` (PairExists.lean); `QH.pair_share` with private `boxAll_mono`, `share_of_bad` (PairShare.lean); `QH.stage1` with private `stage1_succ`, `stage1_prim`, `stage1_log` (Stage1Succ.lean); `QH.stage2` with private `sig_of`, `char_of`, `ev_log` (CharOf.lean, all 220 lines); `QH.ind_drop` (IndDrop.lean); `QH.GoodQ`, `QH.GoodD`, `QH.Rows`, `primePairSetFirst`, `primeSetTwoBounds`, `oddM` (definitions).
Statements of called lemmas: `QH.kappa4` (P2.S3.R07 (b)), `QH.rows_of_mem` (P2.S3.R02 (d)), `QH.exists_coprime_primePairSetSecond_eq_PPset` (P2.S3.R02 (b)), `QH.log_oddM` (P2.S3.R02 (c)): STATEMENT-READ.
The census had `stage2` and `pairEx_box` only partially read; both are now PROOF-READ.
Statement: printed through P2.S3.R08a (as recommended by the statement pass). Lean statement `PairEx` = the printed statement.
Route: Lean proves the two stages for every z' in [z log^2 Y, K^2 z log^2 Y] (and `ev_log`/`e3` thresholds with K^2 <= Y^{eps/25}); the paper specialises at once to z' = z log^2 Y, the only value used by `pairEx`, so the condition K^2 <= Y^{eps/25} disappears. Lean's `ind_drop` (level change from 2Mqd to 8Mq) is replaced by a direct application of P2.S3.R08 (b) to the twist kappa_q (Step 4); same content. Notation: the elements of Xi_1, Xi_2 are now kappa, kappa_q, kappa' (were theta, which denotes characters of G in P2.S1.R11 and P2.S3.R10). Step 1: F = N_0 <= z/2 < e^{z/2} (Lean `stage1` lines 48, 75-77: 2N_0 <= z and z/2 + 1 <= e^{z/2}). The sets of characters are written as Xi_1 = primitive characters of conductor dividing 8M (Lean: images of all characters mod 8M under "primitive character of"), same set. Lean takes C = max(C1, C2) of the two stages; both are the constant of `QH.stage`, so one C suffices.
Thresholds: Y_1 = max of the two thresholds of P2.S3.R08 (c), the threshold of P2.S3.R07 (b) with parameter 3, 8eM (Lean: exp(1+log 8M)), e^2, and Y_6 with z >= max(2N_0, 800 A log Y), log^2 Y <= z/2.
Results used not in deps: P2.S3.R08a (definition, earlier in file order), P2.S2.R16 (the notion "admitted" in the hypotheses of P2.S3.R08 (c)). P1.S2.R02 (in deps) is not used.

## P2.S3.R10.L1 Real primitive characters (auxiliary lemma, Origin F; new)

Lean read, all PROOF-READ: `QH.real_cond` with private `conductor_le_of_quadratic_squares`, `real_cond_odd`, `real_cond_two` (realCond.lean, whole file); `QH.real_decomp` with private `real_split`, `real_prime`, `real_one_step` (realDecomp.lean); `UpperTheory.Top.realSplit` with private `realSplit_step`, `realSplit_J`, `im_dirichletCharacter_eq_zero_of_coprime`, `exists_real_pchar_twist_decomposition` (RealSplit.lean, whole file).
Why a separate lemma: `realSplit` (statement pass: SR, dom 10, root of P2.S3.R10) and `real_cond` (root of P2.S3.R11) contain the same arithmetic; stating it once serves both units. Label `res:P2.S3.R10.L1`, placed after P2.S3.R09 and before P2.S3.R10; it uses only P2.S3.R08 (a), (b). Editors: please number it and re-run the order check.
Note: Lean's private lemma proves the formula chi(v) = rho(v)(v/q)^{i_q}(v/d)^{i_d} for all v; the public `realSplit` exports it only for v prime to N_chi. The paper states the stronger (proved) form.
Lean line: this lemma carries `QH.real_cond`, `QH.real_decomp`, `UpperTheory.Top.realSplit`; they were removed from the Lean lines of P2.S3.R10 (realSplit) and P2.S3.R11 (real_cond), which cite the lemma. The blueprint lists realSplit among the lean_roots of P2.S3.R10 and real_cond among those of P2.S3.R11: editors, please move them to the new id of this lemma.
Local letters of the proof of (a): N = p^2 N'' (or 16 N''), N' = pN'' (or 8N''), v = 1 + N' w_0, w = 1 + ((p+1)/2) N' w_0 (or 1 + 4N''w_0) (were r, k, t, fixed letters); the twist in (b) is chi' (was psi').

## P2.S3.R10 Transfer to the host field (proposition, Origin F)

Lean read, PROOF-READ: `UpperTheory.Top.boundedTw` and private `boundedTw_key` (BoundedTw.lean, whole); `UpperTheory.Top.realBox`, private `realBox_level`, `realBox_main` (RealBox.lean, whole); `UpperTheory.Top.pairRows` and private `boxes_step`, `boxes_core`, `boxes_kron_odd`, `boxes_kron_neg`, `real_character_mod_eight`, `boxq_of_pair`, `qdRows_kron_odd`, `qdRows_kron_two`, `qdRows_lo`, `qdRows_up`, `pairRow_of_pair`, `qdq_core`, `qdq_of_pair`, `mul_le_exp_of_le_div_sq` (PairRows.lean, all 388 lines); `hof_box`, `hof_odd`, `hof_abs_dlogH_le`, `hof_quadraticChar_induces`, `hof_log_le_rpow` (hostOfFieldOf.lean 17-158); `UpperTheory.Top.TwistForm`, `KerChi`, `WinDatum` (TwistForm.lean); `GlobalTheory.EX.PairRow`, `PairWin`, `HostConst` (PairRowIffQdRows.lean 66-77), `PairWin.log_div_le`, `PairWin.one_lt`; `GlobalTheory.EX.BoxH`, `BoxW`, `dlogH`, `IsCharH`, `isCharH_iff`, `ThinOK`, `thinScales_iff_hostBound`, `HostGood` (ThinScalesIffHostBound.lean, whole); `Formalism.MainNotions.Inhab.QDq`, `Boxq` (AsmIface.lean 166-178); `Formalism.MainNotions.BoundsAtX`, `GoodAllFor`, `GlobalTheoryTheory.{X1,X2,kronSym,kron,kron2,psDir,chDir,chi8,GoodFor,IsRealChar,gChi,Induces}` (definitions); `Formalism.HC.HostRaw` (structure, fields used: q, d, QS, hyp, QS_pos, QS_coprime, art), `HostRaw.{condN,dir,dirAt,IsPrimOf,IsCharE,Kept,Bounded,BoundedCharsPointwise}`, `Frame.{TrivialOnFirstFactor,Xp,Xm,iod,tau1}` (definitions).
STATEMENT-READ: `Formalism.HC.HostRaw.isPrimOf_iff`, `Level.mem_ofSub`, `An.induces_of`, `RankVal.n_le'`.
Disagreement with the sketch: none beyond the one already recorded by the statement pass (the zero-free box has height H_M(i_d), the odd part Q_S' only bounds the conductor); the printed statement follows Lean.
Packaging: (c) is stated for the raw host, J, n and Q_S <= C_0' n, as the note prescribes; Lean states it for `Host R` with `RankVal`, `HostConst` (o <= C_0' unused) and returns `qd_big` unchanged (not printed). The constant is named C_0' (the macro \Czero = C_0 is the design constant 3); in the application it is J + o + 8N_psi (checked in `supplyOfAdmOf` lines 30-36 and `hostOfFieldOf` line 172).
Route differences: in (b) the formula for chi holds for all v (Lemma L1), so the hypothesis "every prime divisor of Q_S divides 2M" is not used; it is kept in the statement because Lean has it (Lean needs it to pass from "v prime to N_chi" to "v prime to 2Mqd"). The text says so. In (c), Lean's Boxq/QDq quantify over all primitive characters inducing a Kronecker symbol off 8qd; the paper names the character and proves uniqueness by P2.S3.R08 (b). In (c), the identities (-l/v) = (v/l) for l in {q,d} and (-d/q) = (-d/p) = 1 (odd p <= z) are now cited from P2.S3.R02 (a)(i)-(iii), applicable by (G1); Lean re-derives them locally (private `boxes_kron_neg` via `jacobiSym.quadratic_reciprocity_if`, `qdRows_kron_odd` from p | d+1, `qdRows_kron_two` from d = 7 mod 16; PROOF-READ again in the repair pass), same content.
Kronecker symbol: (D/v) = (D/v')(D/2)^alpha with v = 2^alpha v', (D/2) = 0, 1, -1 for D even, D = +-1 (8), D = +-3 (8): this is Lean's `kronSym`/`kron2` (definitions re-read; Lean's `D % 8 = 7` is D = -1 mod 8); the auxiliary symbol kappa_2 was dropped.
Remark after the proof: Lean's `pairRows` is stated for `Host R` and its conclusion has a fourth conjunct 4tr+1 < q and 4tr+1 < d, which is the field `qd_big` of `Formalism.BasicNotions.Host` (line 54 of its structure, re-read), i.e. (H2) of P2.S5.R05, returned unchanged; the remark says so (forward mention in a remark only, not used in a proof).
Lean line: `UpperTheory.Top.realSplit` removed (carried by P2.S3.R10.L1).
Results used not in deps: P2.S3.R10.L1 (new lemma), P2.S3.R02 (a) (earlier in file order; no order problem).

## P2.S3.R11.L1 g_chi as a tail integral (auxiliary lemma, Origin F; new)

Lean: `QH.g_integral` (GIntegral.lean 229-234, with private `l21a`, `psi_zero_div_sq_integrable`, `psi0_bound`, `dom_integrableOn`, `exp_sqrt_le`, `gChi_ne`, `gChi_one`, `series_aChi`): the file was read in full, so the Lean route is PROOF-READ at the level of this file; the archive lemmas it calls (`Formalism.ZeroFreeDirichlet.siegelWalfisz`, `GL2PrimeSums.smoothedRemainderIntegralFormula`, `smoothedRemainderRealIntegralFormula`, `GL2a2.log_deriv_series`, `GL2a2.psi_zero_integral_constant`) are STATEMENT-READ (names and use only).
Different route (recorded): the printed lemma assumes the integrability of |psi_0| w^{-2} (Lean derives it from Siegel–Walfisz for each fixed chi: private `psi0_bound` calls `Formalism.ZeroFreeDirichlet.siegelWalfisz 1`, re-read) and identifies the constant by the Mellin formula -L'/L(s) = s∫psi w^{-s-1} dw and dominated convergence as s -> 1+, using L(1,chi) != 0 (A.1.2) and, for chi = 1, the expansion zeta(s) = 1/(s-1) + h(s) with h(s) = 1 - s∫{w}w^{-s-1}dw, h C^1 on [1,infty), h(1) = gamma: this computation is now written out in the proof (it replaces the citation of Titchmarsh (2.1.16)). Lean uses the series sum Λ(n)chi(n)/n = -L'/L(1,chi) (`GL2a2.LogDerivSeries`, definition re-read) and ∫_1^U (psi(w)-w)w^{-2} dw -> -1-gamma (`GL2a2.PsiZeroConst`, definition re-read). A Remark after the proof now says that the formalization proves the lemma unconditionally and that the printed conditional form is the one used. In the application (P2.S3.R11) integrability comes from P2.S2.R14, so no PNT for progressions or Siegel–Walfisz is cited. Why a separate lemma: g_integral is a root of P2.S3.R11 and has its own content. Lean line: `QH.g_integral` only here (removed from the Lean line of P2.S3.R11; editors: move it from the lean_roots of P2.S3.R11 to the new id of this lemma).

## P2.S3.R11 The thin bound (proposition, Origin F)

Lean read, PROOF-READ: `QH.thinH` with private `gauss_sum_function_eq`, `isReal_of_sq`, `level_dvd` (GaussSumFunctionEq.lean, whole); `QH.thin` (Thin.lean, whole); `QH.int_thin` with private `thin_intH`, `thin_ptw`, `thin_integral` (IntThin.lean, whole); `QH.small_zeros` with private `noExc_mono`, `noExc_one`, `noExc_level` (SmallZeros.lean, whole); `QH.real_cond` (see L1); `UpperTheory.Top.ThinH`, `GlobalTheory.EX.ThinOK`, `thinScales_iff_hostBound`, `Formalism.HC.HostRaw.ChebyshevCharacterBound`, `QH.G0`, `QH.NoExc`, `PI.psi0` (definitions).
STATEMENT-READ: `QH.psi_thin` (= P2.S2.R14, an earlier unit, cited).
Statement: Lean's `ThinH` (exists c > 0 ...) with c = 1 as produced by `thinH`; the sketch's "no real zero in (1-1/400,1)" is printed as Lean's `RealBox`: L(beta,chi) != 0 for all real beta > 1-1/400 (equivalent for real non-principal chi; only (1-c_0,1) is used).
Route: the step "real chi from H with q, d not dividing N_chi has N_chi | 8 Q_S'" is done with Lemma P2.S3.R10.L1 (b) (Lean: `real_cond` with N_0 = 8 odd(Q_S) and coprimality); same content. The integral estimate follows `int_thin`/`thin_integral` line by line, with Lean's exponents (0.61, 0.39, 13eps/100, eps/200) and constants (c/16, c/32; Lean c' = 1, A + 1 = 3); the five conditions on x_0 are those of `thin`, `int_thin`, `thin_integral` (E2 replaced by x^{eps/3} >= 4, which also gives Lean's 3^{3/eps} <= x condition).
x_0(B, eps) depends on c_0 = min(c_1, 1/400), where c_1 > 0 comes from the finitely many non-principal characters of modulus <= 8B (Lean `small_zeros` at 8 floor(B)); no effectivity statement is printed.
Notation (repair pass): the constants of P2.S2.R14 are written C_R, c_R in the proof (c is the exponent constant of the statement, c = 1 by `refine ⟨1, one_pos, ...⟩` in `thinH`, re-read); K_c is now K_R; the auxiliary function Phi (a fixed symbol of C.2) is now F_lambda. Lean line: `QH.g_integral` and `QH.real_cond` removed (carried by P2.S3.R11.L1 and P2.S3.R10.L1).
Results used not in deps: P2.S3.R10.L1, P2.S3.R11.L1, A.1.2. Deps P2.S2.R01 and P2.S2.R02 are not used directly by the Lean proof of `thinH` (they may enter through P2.S2.R14); P1.S2.R02 is not used.

## Global remarks for the editors
- Dependency note (from the R08 note, confirmed by reading `QH.stage` line 56): `count_a` is called with `Formalism.ZeroFreeDirichlet.excBound` (Siegel's bound), so Y_0 of P2.S3.R08 (c) and hence Y_1 of P2.S3.R09 depend on Siegel's theorem through P2.S2.R16. Nothing on effectivity is printed (rule of C.4).
- New labels: `res:P2.S3.R10.L1`, `res:P2.S3.R11.L1` (to be numbered by the editors). Local equation labels: `eq:P2S3b-*`.
- Letters: the conductor of a character is N_xi (not f); the exponent A of P2.S3.R09 and the parameter K of P2.S3.R08 follow the sketches (A is also the group of the frame, used only in P2.S3.R10; K is not the field Q(sqrt(-d))); the integration variable of P2.S3.R11 is w (u is a fixed letter).

## REVIEW RESPONSES (review `reviews/P2_S3_b.review.md`; one line per finding)
1. R08, C vs 403: fixed. Statement: "absolute constant C > 0 (the proof gives C = 403)"; proof: "Let C = 403, the constant of P2.S3.R07 (e)". Lean re-read: `stage` -> `box_of_S` -> `kappaC` (C = 400 C_0 + 1, C_0 of `tail_mertens`); Lean's C is existential, the paper's chain gives 403. Threshold Y_1 now "of R07 (e) for (eps, K)".
2. R08, comparison inside the proof: fixed. The paragraph is now a Remark after the proof (with the equivalence argument via (a), (b), (ii)); Lean lines 134-139 of `stage` re-read.
3. R08, ambiguous "not good for at least one xi": fixed in the statement (iii) and in the last sentence of the proof: "the number of q in P for which there is xi in Xi such that q is not good for xi".
4. R08, W6 letters: L renamed N_3 in the proof of (b). K (window exponent) and tau are inherited from the sketch and left for the editors (not changed).
5. R09, Step 1 N_0 < z/2: fixed to "1 <= F = N_0 <= z/2 < e^{z/2}" with reference to (eq:P2S3b-Y6); matches Lean `stage1` (2N_0 <= z, z/2 + 1 <= e^{z/2}). Conclusion F <= U^{1/2} unchanged.
6. R09, theta: fixed, theta -> kappa throughout R09 (kappa, kappa_q, kappa', kappa'_d, N_kappa); 27 occurrences, only inside R09. The exponent A (collision with the frame group A of R10) is left for the editors. To avoid a second kappa, the 2-adic symbol kappa_2 of R10 was replaced by the Kronecker symbol (D/2) (finding 12).
7. R09, deps: not editable here; recorded for the editors: add P2.S3.R08a and P2.S2.R16 to the deps of P2.S3.R09, P1.S2.R02 is unused; re-run the order check (both added deps are earlier in file order).
8. R10.L1, W6 local letters: fixed. (a): N = p^2 N'', N' = pN'', v = 1 + N'w_0, w = 1 + ((p+1)/2)N'w_0; 16-case N = 16N'', N' = 8N'', w = 1 + 4N''w_0 (computations re-checked: w^2 = v mod N since pN' = N, N | N'^2, resp. 16N''^2 = N N''). (b): psi' -> chi'.
9. R10.L1, id and duplicate Lean names: id left for the editors (label res:P2.S3.R10.L1 kept). Each declaration now in one Lean line only: realSplit removed from R10's line, real_cond and g_integral removed from R11's line; the lemmas are cited in R10 (b) and R11.
10. R10.L1, density of (a): kept (Appendix A has no entry for conductors of real primitive characters; the proof is half a page and self-contained). Editors may replace it by a citation if they add such an entry.
11. R10, re-derivations in (c): fixed. Cited P2.S3.R02 (a)(iii) for chi_{-l}(v) = (v/l) = (-l/v) and P2.S3.R02 (a)(i), (ii) for (-d/q) = (-d/p) = 1, applicable by (G1); the reciprocity clause of the Setting is deleted. P2.S3.R02 is a new dep of R10 (earlier in file order).
12. R10, k in the Kronecker symbol: fixed, v = 2^alpha v'; also (D/2) defined directly (= Lean `kron2`) instead of kappa_2.
13. R10, fourth conjunct of pairRows: fixed by a Remark after the proof (host over ranks of P2.S5.R05; 4tr+1 < q, d is its condition (H2), returned unchanged); Lean `pairRows` statement and `Host.qd_big` re-read.
14. R10, realSplit in the Lean line: fixed (removed; carried by R10.L1).
15. R11.L1, W4/W5: fixed by a Remark after the proof: the formalization proves the identity without the integrability hypothesis (Siegel–Walfisz for each fixed chi, series for -L'/L(1,chi), constant -1-gamma); the printed conditional form is the one used, the hypothesis being supplied by P2.S2.R14 in R11. Lean `g_integral` (statement, private `psi0_bound`, `l21a`), `LogDerivSeries`, `PsiZeroConst`, `SiegelWalfisz` re-read.
16. R11.L1, W3 textbook citations: partly fixed. The Titchmarsh citation for the Laurent expansion of zeta is replaced by a computation shown in the text (zeta = 1/(s-1) + h, h C^1 on [1,infty), h(1) = gamma). The facts on primitive characters in the opening conventions (Davenport ch. 5; Montgomery–Vaughan §9.1) remain cited from textbooks: editors to add an Appendix A entry or confirm (P2_S3_a cites Ireland–Rosen in the same way).
17. R11.L1, psi(w,chi) vs Psi: not changed; the notation psi(u,chi), psi_0(u,chi) is that of P2.S2.R14, whose bound R11 cites, so R11 and R11.L1 keep it for consistency. Editors to unify across P2.S2.R14, P2_S3_a and P2_S3_b.
18. R11, c twice: fixed, the constants of P2.S2.R14 are C_R, c_R in the proof (and K_c -> K_R); c in the statement and title is the exponent constant, c = 1.
19. R11, Phi: fixed, the auxiliary function is F_lambda.
20. R11, Lean line: fixed, QH.g_integral and QH.real_cond removed (they are in the Lean lines of R11.L1 and R10.L1).
Re-checked proofs: R08 (b), (c) end and Remark; R09 Step 1; R10.L1 (a), (b); R10 (c) named characters and (c1); R11.L1 case chi = 1 (new computation: partial summation for zeta, h(1) = gamma via ∫_1^N floor(w) w^{-2} = H_N - 1, limit of -zeta'/zeta - 1/(s-1) = -(h + (s-1)h')/(1 + (s-1)h) -> -gamma); R11 (renaming only; all inequalities unchanged).

## Build
`python build_section.py sections/P2_S3_b.tex --name P2_S3_b` (after the repair pass): OK, 13 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 9pt); 45 undefined references, all to results of other chunks (A.1.2, P1.S2.R01, P1.S2.R02, P1.S5.R09, P2.S1.R01, P2.S1.R11, P2.S2.R11, P2.S2.R14, P2.S2.R16, P2.S3.R01, P2.S3.R02, P2.S3.R04, P2.S3.R05, P2.S3.R07, P2.S5.R05; the last only in a remark).
Page count reported by the harness: 13.

## AUDIT REPAIR (audit `reviews/audit_P2_b.md`, unit P2.S3.R11.L1)

### P2.S3.R11.L1 (`QH.g_integral`)
Lean declarations read (this pass): `QH.g_integral` (GIntegral.lean 229-234, PROOF-READ: `exact (l21a χ hp y hy).2`); private `l21a` (195-226, PROOF-READ: first conjunct is `psi_zero_div_sq_integrable χ y hy`, the identity is then obtained from `intervalIntegral_tendsto_integral_Ioi` and the archive integral formulas); private `psi_zero_div_sq_integrable` (93-166, PROOF-READ: measurability of `psi0` from `Nat.measurable_floor`; split of `Ioi y` into `Ioc y (max x₁ y)` (bounded integrand, bound sum of Λ(n) up to max x₁ y plus max x₁ y) and `Ioi (max x₁ y)` (majorant K/(t log² t))); private `psi0_bound` (66-91, PROOF-READ: `siegelWalfisz 1`, t ≥ max 2 (exp N), then `exp_sqrt_le`); private `dom_integrableOn` (23-42) and `exp_sqrt_le` (44-57), PROOF-READ. STATEMENT-READ: `Formalism.ZeroFreeDirichlet.siegelWalfisz` and the definition `Formalism.ZeroFreeDirichlet.SiegelWalfisz` (∀ A > 0, ∃ c C, c > 0, ∀ q χ x, 2 ≤ x → q ≤ log^A x → ‖ψ(x,χ) − δ_χ x‖ ≤ C x exp(−c√log x)); `QH.psi_thin` (= P2.S2.R14; c₀ > 0 arbitrary, hypothesis `χ^2 = 1 → χ ≠ 1 → NoExc c₀ χ`); definitions `PI.psi0`, `QH.NoExc`, `QH.G0`.
Auditor's correction confirmed: `g_integral` has no integrability hypothesis, and `l21a` proves `IntegrableOn (psi0 χ u / u^2) (Ioi y)` for every y ≥ 1; the printed statement (integrability, then the identity for every y ≥ 1) is kept unchanged.
What was added: the proof now opens with a paragraph "Integrability" that proves the first assertion: measurability (ψ(·,χ) is constant on [n, n+1)); on [1, e] the bound |ψ_0(w,χ)| ≤ w log w + w ≤ 2e (from 0 ≤ Λ(n) ≤ log n, |χ(n)| ≤ 1); on [e, ∞) the bound of P2.S2.R14 with c₀ = c₀(χ): for real non-principal χ, continuity of β ↦ L(β,χ) (L entire, P1.S1.R02 (3)) and L(1,χ) ≠ 0 (A.1.2) give c₀(χ) > 0 with no real zero in (1 − c₀, 1); otherwise c₀ = 1 (hypothesis void). With w = e^v the tail integral is at most C ∫_1^∞ (v+λ)² exp(−cv/(λ+√v)) dv, finite on [1, λ²] by continuity and, for v ≥ λ², bounded by 4∫_1^∞ v² e^{−(c/2)√v} dv = 8∫_1^∞ t⁵ e^{−(c/2)t} dt ≤ 8·5!·(2/c)⁶ (computation shown). The paragraph ends by recording the majorant |ψ_0(w,χ)| w^{−2} of ψ_0(w,χ) w^{−s−1} (w ≥ 1, s ≥ 1); the two dominated-convergence steps (cases χ ≠ 1 and χ = 1) now cite it explicitly ("the majorant being integrable on [1,∞) by the first part"; "by dominated convergence with the integrable majorant ... of the first part"). The former text of the identity is unchanged apart from these two clauses and the heading "The identity".
Route (recorded, W4/W5): the paper uses P2.S2.R14 (an earlier result: results_part2.jsonl line 23, before P2.S3.R11 at line 57; its proof uses P2.S2.R01, P2.S2.R13, A.1.1 only, so no circularity) instead of Siegel–Walfisz (no Appendix A entry in cite mode for it; A.2.7 is the PNT for progressions with an exceptional character, not used). A short remark after the proof (replacing the Ledger remark) says that the formalization proves the integrability by Siegel–Walfisz and identifies the constant through the series for −L'/L(1,χ) and the value −1−γ.
Results used, new for this unit: P2.S2.R14, P1.S1.R02 (3), A.1.2 (already used). Editors: add P2.S2.R14 and P1.S1.R02 to the deps of the id that receives P2.S3.R11.L1.
Ledger remark deleted; nothing remains open for this unit. The sentence "so P2.S3.R11.L1 applies" in the proof of P2.S3.R11 (now redundant, since the lemma is unconditional) was left unchanged, as instructed (no edits outside the repaired unit).
Build (`build_section.py ... --name P2_S3_b`): OK, 14 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 9pt); 50 undefined references, all to results of other chunks (now also P1.S1.R02).


## REVIEW 2 (PASS 3)

Full proof-level second read of all 7 numbered results in `paper/tex/sections/P2_S3_b.tex` (`res:P2.S3.R08`, `res:P2.S3.R08a`, `res:P2.S3.R09`, `res:P2.S3.R10.L1`, `res:P2.S3.R10`, `res:P2.S3.R11.L1`, `res:P2.S3.R11`), with full Lean verification and cross-checking of all 16 external `\cref` targets against their printed statements in earlier sections and `label_index.tsv`.

### Lean declarations read (Pass 3)

**P2.S3.R08:**
- `QH.stage` (`StagePow.lean:41-171`, with `stage_log`, `stage_pow`): PROOF-READ (`rhx.py deps` checked: all large deps are earlier cited units `R04`, `R05`, `R07`, `R11`, `R16`).
- `QH.twist_prim` (`TwistPrim.lean:9-19`): PROOF-READ.
- `QH.ind_unique` (`IndUnique.lean:7-52`): PROOF-READ.
- `QH.S`, `QH.J`, `QH.admitted`, `QH.MeanSq`, `QH.Ind`, `QH.GoodC`, `QH.Box`, `QH.BoxAll`, `QH.primePairSetFirst`, `QH.primeSetTwoBounds`, `QH.GoodQ`, `QH.GoodD`, `QH.Rows`, `QH.G0`, `QH.NoExc` (`PrimeSetTwoBounds.lean:13-73`): STATEMENT-READ / definitions read.
- `Formalism.HermitianLattices.ZeroFreeRegionGL2.ZeroFreeBox` (`SecondEstimateOfIntervalHypothesis.lean:44-46`): STATEMENT-READ / definition read.
- `Formalism.HermitianLattices.ThinSetIntegral.twist_is_primitive_character` (`TwistIsPrimitiveCharacter.lean:87-106`), `Formalism.HermitianLattices.ZeroFreeRegionGL2.twist_evaluation_formula` (`WeightedVonMangoldtSumIdentity.lean:352-380`): STATEMENT-READ.

**P2.S3.R08a:**
- `UpperTheory.Top.PairGood`, `UpperTheory.Top.tw`, `UpperTheory.Top.ZeroBox`, `UpperTheory.Top.height`, `UpperTheory.Top.PairGood.mono`, `UpperTheory.Top.PairEx`, `UpperTheory.Top.RealBox`, `UpperTheory.Top.ThinH` (`PairGood.lean:9-43`): PROOF-READ.
- `UpperTheory.Top.WinPair` (`ExistsPageN.lean:27-38`), `Formalism.HC.An.Induces` (`Analytic.lean:26-28`), `Formalism.HC.An.gChi` (`Analytic.lean:23-25`), `Formalism.HC.PChar.IsReal` (`PrimePairSizeCondition.lean:35-36`): STATEMENT-READ / definitions read.

**P2.S3.R09:**
- `QH.pairEx` (`pairEx.lean:112-170`, with `pairEx_lift`, `pairEx_box`, `pairEx_g`, `log_exp_product_bounds`): PROOF-READ (`rhx.py deps` checked).
- `QH.pair_exists` (`PairExists.lean:9-50`): PROOF-READ.
- `QH.pair_share` (`PairShare.lean:26-53`, with `boxAll_mono`, `share_of_bad`): PROOF-READ.
- `QH.stage1` (`Stage1Succ.lean:36-96`, with `stage1_succ`, `stage1_prim`, `stage1_log`): PROOF-READ.
- `QH.stage2` (`CharOf.lean:61-218`, with `sig_of`, `char_of`, `ev_log`): PROOF-READ.
- `QH.ind_drop` (`IndDrop.lean:9-40`): PROOF-READ.

**P2.S3.R10.L1:**
- `QH.real_cond` (`realCond.lean:75-98`, with `conductor_le_of_quadratic_squares`, `real_cond_odd`, `real_cond_two`): PROOF-READ.
- `QH.real_decomp` (`realDecomp.lean:84-102`, with `real_split`, `real_prime`, `real_one_step`): PROOF-READ.
- `UpperTheory.Top.realSplit` (`RealSplit.lean:150-161`, with `realSplit_step`, `realSplit_J`, `im_dirichletCharacter_eq_zero_of_coprime`, `im_mul_intCast_eq_zero_of_im_eq_zero`, `exists_real_pchar_twist_decomposition`): PROOF-READ.

**P2.S3.R10:**
- `UpperTheory.Top.boundedTw` (`BoundedTw.lean:45-57`, with `boundedTw_key`), `UpperTheory.Top.TwistForm`, `KerChi`, `WinDatum` (`TwistForm.lean:9-27`): PROOF-READ.
- `UpperTheory.Top.realBox` (`RealBox.lean:99-113`, with `realBox_level`, `realBox_main`): PROOF-READ.
- `UpperTheory.Top.pairRows` (`PairRows.lean:334-388`, with `boxes_step`, `boxes_core`, `boxes_kron_odd`, `boxes_kron_neg`, `real_character_mod_eight`, `boxq_of_pair`, `qdRows_kron_odd`, `qdRows_kron_two`, `qdRows_lo`, `qdRows_up`, `pairRow_of_pair`, `qdq_core`, `qdq_of_pair`, `mul_le_exp_of_le_div_sq`): PROOF-READ.
- `hof_quadraticChar_induces`, `hof_abs_dlogH_le`, `hof_log_le_rpow`, `hof_odd`, `hof_box` (`hostOfFieldOf.lean:17-158`): PROOF-READ.
- `GlobalTheory.EX.PairRow` (`PairRowIffQdRows.lean:68-74`), `Formalism.MainNotions.Inhab.Boxq` (`AsmIface.lean:170-178`), `GlobalTheory.EX.dlogH`, `IsCharH`, `isCharH_iff`, `ThinOK`, `thinScales_iff_hostBound`, `BoxH`, `BoxW`, `HostGood` (`ThinScalesIffHostBound.lean:24-110`), `GlobalTheoryTheory.kronSym`, `kron2`, `chi8`, `GoodFor`, `GoodAllFor`, `BoundsAtX`, `Formalism.HC.HostRaw.BoundedCharsPointwise`: STATEMENT-READ / definitions read.

**P2.S3.R11.L1:**
- `QH.g_integral` (`GIntegral.lean:229-234`, with `dom_integrableOn`, `exp_sqrt_le`, `psi0_bound`, `psi_zero_div_sq_integrable`, `gChi_ne`, `gChi_one`, `series_aChi`, `one_apply_of_primitive`, `l21a`): PROOF-READ (`rhx.py deps` checked).

**P2.S3.R11:**
- `QH.thinH` (`GaussSumFunctionEq.lean:55-108`, with `gauss_sum_function_eq`, `isReal_of_sq`, `level_dvd`): PROOF-READ (`rhx.py deps` checked).
- `QH.thin` (`Thin.lean:10-50`): PROOF-READ (`rhx.py deps` checked: `psi_thin` = `P2.S2.R14`, `g_integral` = `R11.L1`, `int_thin`).
- `QH.int_thin` (`IntThin.lean:169-263`, with `thin_intH`, `thin_ptw`, `thin_integral`): PROOF-READ.
- `QH.small_zeros` (`SmallZeros.lean:32-46`, with `noExc_mono`, `noExc_one`, `noExc_level`): PROOF-READ.
- `Formalism.HC.HostRaw.ChebyshevCharacterBound` (`Analytic.lean:145-148`): STATEMENT-READ.

All 44 declarations listed in `\Lean{...}` lines across `P2_S3_b.tex` were batch-checked via `rhq.py sig` (all 44 exist). There are 0 `\LeanRef{...}` pointers in `P2_S3_b.tex`.

### Repairs made in `P2_S3_b.tex` (Pass 3)
1. **Major (`res:P2.S3.R08a`, Comment (1))**: For (G4), the modulus $N_\rho$ divides $8M$ (not necessarily $2M$), so defining $\omega$ modulo $2Mqd$ and choosing $v \equiv 1\ (2Mq)$ in the CRT non-principality proof fails when $4 \nmid M$ and $8 \mid N_\rho$ (e.g., $M=1, \rho=\chi_8, q=3, d=7, v=19$ gives $\chi(19)=+1$). Fixed by defining $\omega$ modulo $8Mqd$ (which has the same prime factors as $2Mqd$) and choosing $v\ge 0$ with $v\equiv 1\ (8Mq)$ (respectively $v\equiv 1\ (8Md)$) and a quadratic non-residue modulo $d$ (respectively $q$).
2. **Major (`res:P2.S3.R10`, Setting)**: Changed "Let $\chi_8$ be the real primitive character modulo $8$ ($\chi_8(v)=(\frac2v)$ for odd $v$)" to "Let $\chi_8$ be the even real primitive character modulo $8$ ($\chi_8(v)=(\frac2v)$ for odd $v\ge1$)", since there are two real primitive characters modulo $8$ (even $\chi_8$ and odd $\chi_{-8}$) and the Jacobi symbol is defined for odd integers $v\ge1$.
3. **Minor (`res:P2.S3.R08` (b), proof)**: Clarified that agreement of $\chi_1, \chi_2$ at $v\ge0$ prime to $N_3$ extends to all $v\in\Z$ prime to $N_3$ by $N_3$-periodicity.
4. **Minor (opening Conventions, for `res:P2.S3.R10.L1` (b) and `res:P2.S3.R10` (c3))**: Added `(with the convention $0^0=1$ throughout)` so $(\frac vq)^0=1$ and $(\frac vd)^0=1$ when $q\mid v$ or $d\mid v$ are explicit.
5. **Minor (`res:P2.S3.R09`, Step 3)**: Fixed typo $P(e^z;8,3)$ to $P(e^z,8,3)$ to match `res:P2.S2.R16` and `res:P2.S3.R02` (d).
6. **Minor (`res:P2.S3.R11.L1`, proof)**: Explicitly noted that the majorant $w^{-2}\log w$ in the differentiation-under-the-integral step is integrable on $[1,\infty)$.
7. **Minor (`res:P2.S3.R11`, proof)**: Removed the vestigial integrability check concluding `; so \cref{res:P2.S3.R11.L1} applies` (left over from before `res:P2.S3.R11.L1` was made unconditional).

### Build (Pass 3)
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P2_S3_b.tex" --name P2_S3_b_rev2`: OK, 14 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines, 0 non-ASCII characters in `P2_S3_b.tex`, 0 overfull boxes > 10pt (max 9pt), 50 undefined references (16 unique labels, all verified in `label_index.tsv` to belong to other sections).


## REVIEW 2 REFEREE

Independent blind-unfolding referee audit (Rule 6) of Stage B (`review2`) statement edits in `paper/tex/sections/P2_S3_b.tex` (`res:P2.S3.R10`).

- **Blind unfolding notes:** `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_rev2_P2_S3_b/blind_lean_notes.md` (written prior to reading `P2_S3_b.tex`, `P2_S3_b.review2.md`, or `P2_S3_b.evidence.md`).
- **Lean declarations unfolded blindly:** `UpperTheory.Top.boundedTw`, `UpperTheory.Top.boundedTw_key`, `UpperTheory.Top.TwistForm`, `UpperTheory.Top.PairGood`, `UpperTheory.Top.tw`, `UpperTheory.Top.ZeroBox`, `UpperTheory.Top.height`, `UpperTheory.Top.WinPair`, `UpperTheory.Top.realBox`, `UpperTheory.Top.realBox_level`, `UpperTheory.Top.realBox_main`, `UpperTheory.Top.RealBox`, `UpperTheory.Top.pairRows` (plus `boxes_step`, `boxes_core`, `boxes_kron_odd`, `boxes_kron_neg`, `real_character_mod_eight`, `boxq_of_pair`, `qdRows_kron_odd`, `qdRows_kron_two`, `pairRow_of_pair`, `qdq_core`, `qdq_of_pair`, `mul_le_exp_of_le_div_sq`), `hof_box`, `hof_odd`, `hof_abs_dlogH_le`, `hof_quadraticChar_induces`, `hof_log_le_rpow`, `GlobalTheory.EX.{PairRow,PairWin,RankVal,HostConst,IsCharH,isCharH_iff,BoxH,BoxW,dlogH}`, `Formalism.MainNotions.Inhab.{QDq,Boxq}`, `Formalism.MainNotions.{BoundsAtX,GoodAllFor}`, `Formalism.MainNotions.GlobalTheoryTheory.{X1,X2,IsRealChar,GoodFor,Induces,kronSym,kron2,chDir,psDir,chi8}`, `Formalism.HC.{PChar,Frame,HostRaw,HostAx,Level.cyc,An.gChi,An.logDerivativeAtOne,An.Induces}`, `Formalism.BasicNotions.{Scale,Ranks,Host}`, `UpperTheory.T3.supplyOfAdmOf`.
- **Integrity check:** `0` deleted non-Ledger labels, `0` lost `\Origin`/`\Lean` lines.
- **Pre-repair verdict on `res:P2.S3.R10`:** `DEVIATION` (`0` blockers, `0` majors; `review2`'s Setting fix for the even real primitive character $\chi_8$ mod $8$ verified exact against `ZMod.χ₈`, `GlobalTheoryTheory.chi8`, and `real_character_mod_eight`; two minor statement blemishes repaired in place):
  1. Setting (line 160): fixed singular/plural typo `elements $\iota_d\in G$` $\to$ `element $\iota_d\in G$`.
  2. `(c2)` (line 184) and proof of `(c)` (line 203): tightened Kronecker-symbol domain wording to `at all $v\ge1$ prime to $8qd$` (and `at odd $v\ge1$` / `at all integers $v\ge1$ prime to $8qd$` in the proof) so every evaluation of the Kronecker/Jacobi symbol lies inside its Setting domain $v\ge 1$ and matches Lean's `a : ℕ` in `GlobalTheoryTheory.Induces`.
- **Referee report:** `E:/Riemann Hypothesis/paper/tex/reviews/P2_S3_b.review2_ref.md`.
- **Build (`P2_S3_b_rev2ref`):** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P2_S3_b.tex" --name P2_S3_b_rev2ref` — `OK`, `14` pages, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines, `0` overfull boxes > 10pt (max `9pt`), `0` non-ASCII bytes in `P2_S3_b.tex`.
