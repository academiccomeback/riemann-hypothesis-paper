# Evidence for P3_S4_b.tex (Part III, section 4, chunk 2 of 3: units P3.S4.R08a to P3.S4.R21b)

Writer: P3_S4_b writer. Lean read with `rhq.py src/sig/file` and `rhx.py show/kids/users/deps`.
Marks: PROOF-READ (body read, text follows it), STATEMENT-READ, INFERRED.

General remarks
- File order respected. Forward references inside the chunk: P3.S4.R08a cites R14 (N5) and R15 ((B), a^+);
  P3.S4.R09 cites R14, R15 (as the blueprint notes; editors to move R14, R15 before R08a). Forward references
  to later Parts (definitions only): P5, P6 (P6.S10.R01), P7 (P7.S7.R01), P11 (P11.S1.R01, P11.S4.R05), P13.
  No proof uses a later result (the proof of R16 was rewritten to cite P2.S5.R05 (e) instead of R16a).
- Overlaps found and handled by reference, not by a second definition (C.1.7): R16a/R16b restate
  P3.S4.R07a (same Lean declarations) and add only what R07a lacks; R21 restates R12 (a)-(c) and R13 (D5);
  R21a reuses R01c/R01d/R14 (c) and defines only a_max, Wt, D_v, "maps into", the Hida setting.
- Notation: the function b_top(x) of (F7) is distinguished in the text from b^top(rho) of R01d.

## P3.S4.R08a (definition, Ready C) -- compatibility bundle
Declarations: `Formalism.BasicNotions.Extra` (31 fields, STATEMENT-READ, field list), `Ties` (STATEMENT-READ, all
fields), `cdScaleTie`, `dsigTie` (STATEMENT-READ, DataTies.lean 10-21), `TwCoverPair` (STATEMENT-READ),
`Rows.BuDefQ` (STATEMENT-READ), `GatTies` (STATEMENT-READ, all 5 fields), `G.LatInst`, `G.LatTied` (STATEMENT-READ,
all), `LatCmp` (STATEMENT-READ, all), `LatDefs`, `LatCmp.VramDef`, `LatCmp.NuServedDef`, `NuAtTDef`
(STATEMENT-READ), `DivX` (field list STATEMENT-READ; only logLam, logLam_base, kapR, kapR_pos, kapR_conj used),
`DV.KapDef`, `DV.aPlusQ`, `DV.aMinusQ`, `DV.eQ`, `DV.sigPar` (STATEMENT-READ), `G.EpDef`, `EpTie`, `G.KapIDef`,
`G.kapISet`, `FillsAll`, `NuUnserved` (STATEMENT-READ), `ErrDefs`, `ErrC`, `ErrC.Large`, `ErrX`, `SeenDef`,
`TauOfDef`, `DGamDef`, `GamMult`, `SizeData2.EDef`, `PiGLevel`, `PiTLevel`, `DV.LamDef`, `DV.KapRBase`
(STATEMENT-READ).
STATEMENT PASS (done here): unfolded to paper notions: (A1)(a)-(d) completely; (A1)(e) to the level "scaled Haar
measures of the Bessel datum / formal degree of the discrete series with HC parameter of P(tau)" (IsDS, IsFdeg,
epsSH, lamSH, cdScale, muG not unfolded); (A2) completely (rank k-1; orbit length = order of A-component of every
arithmetic Frobenius; step rule rho(v,s+1)=rho(v,s)*sigma*c; base weights = lambda^u_0); (A3) completely except the
Part VII records Fills/Levels/Chain; (A4) to "division record of Part XIII" + the explicit identities for
kappa^big, kappa^small (aMinusQ checked: 0-based c gives b_{j+c'} - e_j - (t+2c'-1)/2 with c'=c+1); (A5)
completely except LP' of P7.S7.R01 (kapISet read: rank 1, threshold ceil_+ t_I, degree D_I, constant 8(D_I+1),
every unramified quadratic setting, every dominant base weight with slack floor(c_G)); (A6) completely except N_P;
(A7) complete via R06; (A8): DGamDef unfolded (note: GamMult quantifies over ALL u', mu', so every stabiliser of every
twisted chain divides the common D_Gamma) -- printed accordingly, differs slightly from the sketch wording; ErrC.Large
= (c6>=12, dig>=3, g>=10); PiGLevel/PiTLevel need LevelData (not unfolded); (A9) listed only.
Ledger: remark res:P3.S4.R08a.ledger lists the records not unfolded; entry point `Formalism.BasicNotions.Extra`.
Disagreement with sketch: none of substance; (A8) wording made exact (see above); (A5) ep uses natural ceiling.

## P3.S4.R09 (definition) -- families, tiers, largeness
Declarations: `FamCore` (STATEMENT-READ, all fields 71-137), `FamP` (STATEMENT-READ, all fields 31-97), `artNum`,
`wordBits` (STATEMENT-READ), `FamP.cPre/cOut/cMid/cLast`, `FamP.Large`, `FamCore.Windows`, `parConsts`
(STATEMENT-READ), family constant accessors `FamP.CP ... CbN` (getD on PK/PT; STATEMENT-READ, file lines 60-118),
`TransportedAlt` (STATEMENT-READ).
Field map confirmed as in the blueprint note. Disagreement fixed in the text: the last paragraph lists (F1) among
the unconditional clauses (the sketch's remark (i) omitted it). Lean `TT_eq` shares the top set as a set of labels;
`artNum` sends non-coprime integers to (1,0): printed.

## P3.S4.R09a (definition, Ready C) -- tame distinctness, twist conditions
Declarations: `TameDistinctF`, `TameDistinct`, `tameList`, `CyclotomicNorms.primeToPart`, `CyclotomicNorms.BB`,
`CyclotomicNorms.Exc` (STATEMENT-READ); `TwGood`, `TwGoodE`, `TwGoodAt`, `TwGoodOne`, `TwConjAt`, `TwPack`, `twPack`,
`NChoicePack`, `TwIn`, `TwIn.Ok`, `twE`, `twEOf`, `TwAllF`, `TwGoodAtAll`, `TwGoodAll` (STATEMENT-READ);
`IntegralHeckeForms.GoodTw` (STATEMENT-READ, not unfolded).
STATEMENT PASS: (a) complete (prime-to-l part = y^{l^a v}, v = (l^a)^{-1} mod n'; uniqueness standard). (b): (T1) is
`TwConjAt` (equality of packs (i,Q,k',psiAt sd psi') and opposite sides); (T2) is `TwGoodAt`/`TwGoodAtAll` with
GoodTw applied to psiAt(s_w, psi'_w) (resp. psiAt(s_w, psi'^a)), accuracy twEps = l^{-2}, avoided set AvRec.
The sketch said "psi'_w is a good twist"; Lean applies it to the side form psi'^{(s_w)}_w: printed as in Lean.
Ledger: remark res:P3.S4.R09a.ledger (Part XI notions FullRk, BasisOf, GoodTw, psiAt, AvRec, RCG, Ok, NExp.Dat,
ThData.xd0); entry point `Formalism.MainNotions.TwGoodAt`. Forward deps: P11.S1.R01, P11.S4.R05 (P11.S4.R05 is a
proposition whose root is GoodTw; the definition of "good twist" itself is not a numbered unit there: editors).

## P3.S4.R10 (definition)
`FamClass`, `Closed` (STATEMENT-READ). Matches sketch.

## P3.S4.R11 (lemma)
PROOF-READ: `Closed.and`, `Closed.imp`, `Pk.Closed.of_class`, `Pk.Closed.sub`, `FamP.large_sup`,
`FamP.Large.mono`, `TransportedAlt.sup`, `TransportedAlt.le`. Part (0) (largeness of the sup) added: it is the root
`FamP.large_sup` used by (i). Proof follows Lean.

## P3.S4.R12 (definition)
STATEMENT-READ: `Chosen.lean` 1-93 (all: GamL, ThickSetLowerBound, ChTT_at, largeOrderResiduePrimes, badTops,
ChBad_at, BoundsAtX, ChQD_at, ChThin_at, ChProviso_at, ChCode_at, Chosen, ChosenE), `Host.secondSet_card_lower_bound`,
FiltrationCocycleLiftCriterion.lean 8-82 (logDerivativeAtOne, G, sumLamChi, gChi, X1, X2, IsRealChar, GoodFor,
Induces, kronSym, chDir, psDir, chi8, IsCharED, oddQS, BoxE), `TuSize`, `DGamSize`, `FactDGam`, `DesignExists`,
`Des`, `WithSm`, `Pk.DGamSmooth`, `WithTw`, `WithChN`, `D3`, `DGamDvdF`, `BoxesF`, `Boxes_at`, `GoodAllFor`,
`QDRowsF`, `QDRows_at`, `HostRaw.condN` (= Q_S q d), `minkowskiM`, `minkowskiExp`.
PROOF-READ: `dGamSize_of_dvd`, `log_minkM_fN`, `log_minkM_le_two`; `minkM_dvd_factorial` STATEMENT-READ (its
proof is replaced in Remark res:P3.S4.R12.rem by Legendre's formula: different but equivalent route).
The Minkowski number formula is printed in (e) (from `minkowskiExp`; the Lean product runs over p < N+2, the
other factors are 1). Agreement with sketch: yes.

## P3.S4.R13 (definition)
STATEMENT-READ: `Cp.Duty`, `PageFix`, `PageWin`, `SmallFirstModulusBelowScale`, `AbsolutelyIrreducibleSpan.q0`,
`rPr`, `LevelStarExponents.condE`, `ChosenWall`, `ChW_at`, `cands`, `TupUsedF`, `DV.Used`. q0, rPr are `sInf`
(0 for empty sets); the text notes both sets are non-empty (infinitely many primes; Dirichlet). Matches sketch.

## P3.S4.R14 (construction)
STATEMENT-READ: DataDIVDefs.lean 1-90 (MramL, ur, Iu, NprimeDef, RRDef, LocLe, LocEq, lenLoc, InertK, NuDef),
DataLatDefs.lean 28-118 (InLoc, VramDef, NuServedDef, LT.Fn, Uop, VVT, Uprod, imgL, Sram, expT, Nlam, NuAtTDef,
LatDefs), `MemberForms.ramSub`, `ramL`, `S`, `bTop`. Matches the sketch (as corrected by the earlier pass);
the ideal I_u uses the integer floor (Lean `⌊ur w (sg u w)⌋`), N2 applies to dropped or non-K-inert primes.

## P3.S4.R15 (construction)
STATEMENT-READ: DataRows.lean 178-230 (downTo, iota, V0, Usp, Qsp, LamSet, RRset, BuDef), DataBu.lean 1-69,
`D7.BuRational`, `DV.RRDef`, KernelPlaceMeanBound.lean 1-30 (logHook, Lprime, L6lo, kernelPlaceMeanBound, hExpl6),
DataDIVDefs.lean 56-90 (meanE, wSz, srcPar, nuRow, kerPlace, SZbP), DataKap.lean 8-36 (eQ, sigPar, aPlusQ, aPlus),
`phF`, `Ranks.sigW`. PROOF-READ: `iotaQ_inj`, `sec_iota`, `D7.periodIdentity_iff_period_kills` (used for the new
part (d), a Lean theorem not in the root list; added to the Lean line), `D7.perCol_add`, `D7.perCol_zero`.
Index conversions checked (0-based Lean to 1-based text): logHook Gamma(a_i+N-i) -> Gamma(alpha_i+N-i+1);
a^+ via sigPar; nu via srcPar/nuRow (agrees with R06 (E1)).

## P3.S4.R16 (lemma)
PROOF-READ: `L2.DIV.Wire.za_of`, `WeightDegreeSizes.zero_gain_above_family`, `stmtZ`, `gain_above`, `ConclusionZ`,
`BasicNotions.Eval_above`, `SizeData2.EDef.zeroAbove`, `J.sg_eq_zero`; STATEMENT-READ `SizeData2.ZeroAbove`,
`Eval`, `G.gainP`, `SizeData2.sg`, `gainD`, `lifts`, `G.ParametersFill`, fields gain_supp, not_inert, F_above of
SizeData2. Statement refined against the sketch: gain(j,w)=0 needs only p_w > X'' (Lean `gain_above`); the
other exclusions are needed for E, F, sg. Stated for x > x_F (zero_gain_above_family); za_of (x >= x_F+1) follows.
Results used not in deps: P3.S4.R07a (j), P3.S4.R08a (A8), P2.S5.R05 (e).

## P3.S4.R16a (definition)
STATEMENT-READ: IsResidueClassZero.lean 1-185 (Consts, hG, KG, rG, N1, Gp, cG, L1, L2, Nstar, La, rhoB, InBand,
frobSet, hP, partner, IsTopPl, IsThickPl, Inst, fill, kaJ, fillG, stepP, nP, reps, topsOn, Nv, topsPos, wPos, IsV,
Good), DataHost.lean 20-40 (PrimeClass, primeClass), `Host.cls`, `Host.topPlaces`, `Host.thickPlaces`.
Written as a recollection of P3.S4.R07a (b)-(e) plus the class cascade for all natural numbers and h_p for all
p in N. Results used not in deps: P3.S4.R07a, P3.S4.R07, P2.S4.R01d, P2.S5.R05.
Disagreement with sketch: gain constants named as in P3.S4.R07 (K_kII, K_dl1, K_Pr1, K_CN) not the sketch's
(K_II, K_delta1, K_pi, K_N); same 15 Lean fields.

## P3.S4.R16b (definition)
STATEMENT-READ: IsResidueClassZero.lean 186-360 (NplusF, DIIf, DIf, tIIf, kapIIf, dMinus, c6f, tIf, kapLoc, al, capU,
IsDist, Excl, dl, g0, gU, Pr, Dp, tv, kapv, Cand, goodReps, Sig, VV, ServedOrbitsContained, winA, winB, box, meanW,
boxLoc, meanLoc, MeanKappaBound, Sv, tauP, ioP, gainP), UnramifiedQuadraticSetting.lean 54-57, 239-253 (IsTypeV,
posAdd, goodU, goodEll, orbitSmallMultiplicity, goodG', orbitWindowCount, IsGoodOrbit),
`G0.GoodOrbitIntervalTileCondition`.
Disagreement with sketch: tau_p uses max(0, ceil tv) (Lean `⌈tv⌉₊`), the sketch had ceil tv; R07a is right.
Good orbits = good pattern of P2.S5.R03a with parameters identified (orbitSmallMultiplicity = M_G etc.).
New relative to R07a: local means (6) and the tsum convention. Results used not in deps: P3.S4.R07a, P2.S5.R03a.

## P3.S4.R17 (definition)
STATEMENT-READ: GlobalTheoremInputs.lean 95-141 (InertK, flG, rG, leastPowerExponent, loG, LinkG_at, LinkG),
`SizeData2.vonMangoldtClassSum`, `G.MeanKappaBound`, `G.ServedOrbitsContained`; PROOF-READ
`G.served_orbits_in_set` (3 lines) justifying the omission of the fifth conjunct (stated after the Lean line).
Checked: pr uses S_c (= 4k Delta), first term C(S_c+k+eta) log_p(2a); lambda_p = ceil(log_p(k^2 x^78)) + 1
(3*Scale.A = 78). Matches sketch.

## P3.S4.R21 (definition)
Same declarations as R12 (a)-(c) and R13 (D5) (STATEMENT-READ above). Printed as names for those clauses (overlap
recorded in the R12 note). Matches sketch.

## P3.S4.R21a (definition)
STATEMENT-READ: ProductFirstZerothParts.lean 1-140 (OverT, tops, Uop, Dop, Wt, amax, VV, Uprod, Into, imgL, Sram,
len, tL, Nlam, Alcove, HidaSetting), `Wtau`, `LT.*`, `MemberForms` fields lam/lam_eq/aTop/bTop/tauOf/seenP,
`DomWeight`, `detShift`, `hcToWeightQ`, `wG`; `D7.ram_slopes` PROOF-READ (one line: HLat.slopes_of_isom; used in
Remark res:P3.S4.R21a.rem; outside the cone of the main theorem).
Ready B items: (i) overlap with R01c/R01d/R14 resolved by reference; (ii) lambda_i(tau) given by R01d (I4) (=
lam_eq, checked: hcToWeightQ = u - rho, wG(e,j) = e - k/2 - (2j-1)(t+1)/2); (iii) "seen" is a datum.
The sketch's sentence "N_lambda(w) is the image ..." was not printed (the notion "maps into" is not an image).

## P3.S4.R21b (lemma) and its auxiliary lemmas res:P3.S4.R21b.L1, res:P3.S4.R21b.L2
PROOF-READ: `Places.settingF_of`, `J.numsL_wtsL_fam`, `flipTwoThree.nums_wts_of_tuSize`, `nums_wts_of_fam`,
`nums_of_params`, `nums_alg`, `nums_small`, `base_sizes`, `base_sizes2`, `wts_of_params`, `wts_lam`, `wts_w`,
`wts_first`, `wts_last`, `lam_top`, `lam_mid`, `lam_off`, `bT_le_five_quarters_alt`, `hc_u_step`, `lamCol_eq`,
`lamCol_step`, `lamCol_anti`, `lamCol_int`, `wJ_eq`, `weights_in_short_window`, `sub_aux`, `five_le_k`,
`size_bounds_of_scale`, `index_scalar_multiple_eq`, `seven_log_le_L_of_power_bound`, `pow_le_exp_rpow_for_large_x`,
`le_rpow_for_large_x`, `log_g_le`, `log_xbv_le`, `two_le_rdE`, `rdE_le`, `cyl_eq`, `J.levelPrime_setting_of_sizes`,
`J.nums_basic`, `J.amax_le`, `J.aTop_eq`, `J.bTop_eq`, `J.lam_entryR`, `J.fifthLevelSizes_of_weights`,
`J.Wt_top_le`, `J.entry_top_le`, `J.shift_le`, `J.mem_VV_top`, `J.card_VV_le`, `J.top_not_thick`,
`Alc.alcove_of`, `Alc.nums`, `Alc.entry_bd`, `Alc.entryR`, `Alc.wJ_mono`, `Places.dlSize`.
STATEMENT-READ: `J.NumsL`, `J.WtsL`, `flipTwoThree.Nums`, `Wts`, `lamCol`, `wJ`, `lamLiftN`, `IsTop`, `IsThick`,
`TuSize`, `SizeData2.TuGe`, `J.LevelPrimeSizeBounds`, `SettingEventually`, `LevelPrimeSettingFamily`, `J.DlSize`,
`Ranks` (fields), `Ranks.f/n/N`, `Host.v`, `FactRd`, `factRd`.
Route (different but equivalent; reported): Lean proves the predicates Nums and Wts eventually (nums_wts_of_fam,
which uses the upper bound log T_u <= C_Tu m L_x, |l_d| <= x^eps, log q, log d <= L_x, rd_E bounds) and derives the
Hida setting and the bound (ii) from them. The text derives directly from the parameter record and the size data
the consequences of Nums/Wts that those two proofs use (24x <= b' <= b, N_m, S_c, eta <= b'/4, S_c >= 1, and the
weight bounds W0-W5 = Wts minus the integrality and last-window clauses, which are not used). Consequently the
upper bound for log T_u, and the bounds on l_d, q, d, rd_E, g_i are not needed. Numerical constants differ
harmlessly: non-top entries bounded by 3S_c (Lean weakens lam_off's 3S_c to Cn S_c); all entries in [-2b, 2xb]
(Lean: [-(2b+b'), 2xb + b'^2/64]); b_t <= 5b'/4 (same as Lean). Eventually: x >= max(x_T, 32) and
log x <= x^{eps/3} (Lean: x^14 <= X_flat, x^{2/5} >= constants); m >= x^{2/5} >= 4 from (Z2) as in Lean.
Parameter-record fields used (R04a): (Q3) rho_le, S_le; (Q5) bT_le, uk_extreme, cloud_place_bound; (Q7) kS_le,
Del_ge (4th); (Q9) 9th bound N_m m^10 <= h_0; (Q12) t_le_eta, mteta. Size data (R03): (S2), (S3), (S16), (S17),
(S18); size conditions (R05): (Z1), (Z2). Results used not in deps: P3.S4.R04a, P3.S4.R03, P3.S4.R01, P3.S4.R01d,
P2.S4.R01a, P2.S4.R01b, P3.S4.R12 (b).
Disagreement with sketch: none; the hypothesis "level primes of the right size" is used only through
T_u >= b^{m/2} (the upper bound is part of the hypothesis but not needed).
Ledger entries: none for R21b (all steps reconstructed).

## Ledger entries (summary)
- P3.S4.R08a: records of Parts V, VI, VII, XI, XIII inside `Formalism.BasicNotions.Extra` not unfolded (list in the
  printed remark).
- P3.S4.R09a (b): Part XI notions (GoodTw, TwIn.Ok, psiAt, AvRec, RCG, NExp.Dat, ThData.xd0) not unfolded; entry
  point `Formalism.MainNotions.TwGoodAt`.

## Build
`build_section.py ... --name P3_S4_b`: OK, pages = 23, undefined control sequences = 0, multiply defined labels = 0,
overfull boxes > 10pt: 2 (max 22pt). Undefined references (other sections): 94 (expected).

## REVIEW RESPONSES (referee P3_S4_b, repaired in place; review file tex/reviews/P3_S4_b.review.md)
1. R08a major, "rank parameter" used for two different integers of the places record (Lean `gat_k`: field `P.m`, `P.m+1=k`; `LatTied`: field `P.r`): fixed by naming them length lg(G) and rank rk(G) in the preamble; (A2)(a) now reads lg(G)=k-1, (A3) reads rk(G)=r_G if p<p_0(k), 1 otherwise. Re-checked against `G.Places`, `GatTies`, `LatTied`.
2. R08a minor, kappa_I as an infimum of a possibly empty set: fixed, "read as 0 if the set is empty, as in the formalization" (Lean `sInf`, `G.KapIDef`).
3. R08a/R17 minor, log_p for p<=1: fixed in (A5) (ep(p) displayed, log_p a read as 0 for p<=1; Lean `Real.logb`) and in R17 (convention stated before fl, lo).
4. R08a minor, LamDef range: fixed, "for every label mu, 1<=j<=m and pi with isot_j(pi) != 0" (Lean `DV.LamDef`).
5. R08a minor, "!= T_u": fixed to "not dividing T_u" (Lean `GIdx`: `not (p | T)`).
6. R08a minor, forward references to R14, R15 and the ledger sentence "(A7), (A8) used by R06": ledger sentence fixed ("referred to in"); the move of R14, R15 before R08a is NOT done here (file order fixed; editors, as in the blueprint note).
7. Chunk-wide minor (W6), w'' and X'': replaced by the paper's w_flat and X_flatflat (P2.S4.R01a) everywhere (9 + 27 occurrences); R17 now recalls w_flat=b'/(xn), X_flatflat=a/w_flat; R16's last sentence cites the named condition "L vanishes above X_flatflat" of R03.
8. R12 minor, g_chi recollection: fixed, S_chi(y)=sum_{n<=floor y} Lambda(n) chi(n) max(y/n-1,0) (Lean `sumLamChi`, `gChi`).
9. R13 minor, (D3): fixed; Lean convention (least element of the empty set read as 0) stated and the non-emptiness justified from p_de, p'_de prime (Lean `Host.pde_prime`, `pde'_prime`) and N c_K = 1 by (D1).
10. R14/R21a minor, two names for `LT.VVT`: fixed, V_T(w) defined once in R14 (c) (for every place w) and recalled in R21a (1); v(w) removed.
11. R17 minor, Lean identifier in running text: fixed, the paragraph is now Remark res:P3.S4.R17.rem in mathematical language, citing R07a (i) for VV(p)=greps(p); `G.served_orbits_in_set` moved to a Lean line.
12. R21a minor, Lean identifier in Remark R21a.rem: fixed (removed; the name stays in the Lean line of R21a).
13. R21b minor, theta for theta_s: fixed (theta_s = eps/100 of R05).
- Build: overfull boxes repaired (A5 split into sentences with a display; last line of (H) broken).
Rebuilt `build_section.py ... --name P3_S4_b`: OK, 23 pages, undefined control sequences 0, multiply defined labels 0, overfull boxes > 10pt: 0 (max 6pt); 97 undefined references, all to unit ids of other sections (checked by script).

## AUDIT REPAIR (audit file tex/reviews/audit_P3_b.md, unit P3.S4.R21b.L1)

### P3.S4.R21b.L1 (weights at a point with a parameter record), clause (W6)
Lean declarations read (statement and proof body, PROOF-READ):
- `Formalism.MainNotions.flipTwoThree.Wts` (FlipTwoThree.lean:55-67): last conjunct
  `((wJ D u τ (D.R.m - 1) - wJ D u τ 0 : ℚ) : ℝ) ≤ eta`; the auditor's correction (W6) omega_m - omega_1 <= eta
  is exactly this conjunct (wJ D u τ j = omega_{j+1}, see `wJ_real`). The auditor was right; statement unchanged.
- `Formalism.MainNotions.flipTwoThree.wts_of_params`: the last component is `wts_last P hX u τ`.
- `Formalism.MainNotions.flipTwoThree.wts_last`: rewrites wJ via `wJ_real`, takes `lo` from
  `weights_in_short_window`, uses lo <= w_1 and w_m <= lo + eta + 1, and `1 ≤ (m - 1) * (t + 1)` from m >= 2, t >= 0
  (nlinarith); conclusion by nlinarith.
- `Formalism.MainNotions.flipTwoThree.wJ_real`: wJ D u τ j = w_{j+1}(τ) - (k/2 + (2(j+1)-1)(t+1)/2) for j < m,
  i.e. the paper's omega_{j+1}.
- `Formalism.MainNotions.flipTwoThree.weights_in_short_window`: case split IsTop (lo = b_t + b'/x, window
  `L.win_top`, length eta), else IsThick (lo = b, `L.win_thick`, length eta + 1), else thin (lo = w_flat,
  `L.win_thin`, length eta). These are the three windows of (S17) in R03.
What was added: paragraph (W6) at the end of the proof of R21b.L1. It follows `wts_last`: every place is top,
thick or thin (definition in P2.S5.R05, cited by \cref); a number ell is chosen by the same case split as in
`weights_in_short_window` (top: b_{t_0} + b'/x; thick and not top: b; otherwise thin: w_flat); by (S17)
ell <= w_j(tau) <= ell + eta + 1 for all j; the computation omega_m - omega_1 = w_m - w_1 - (m-1)(t+1) is displayed;
(m-1)(t+1) >= 1 from m >= 2, t >= 0 (rank inequalities of P2.S4.R01b recalled at the start of the proof).
The Ledger remark rem:P3.S4.R21b.L1.ledger was deleted (no other file references its label; checked by grep).
`wts_last` and `wJ_real` were added to the Lean line of R21b.L1 (they are the declarations the new paragraph
follows). The letter t_0 is used for the element of Top in (W6) so that t keeps its meaning as a rank.
What remains: nothing for R21b.L1; all of (a), (W0)-(W6) are proved in print.

### Build after the repair
`build_section.py ... --name P3_S4_b`: OK, 23 pages, undefined control sequences 0, multiply defined labels 0,
overfull boxes > 10pt: 0 (max 6pt); 102 undefined references, all to unit ids of other sections.


---

## CLOSURE (closing editor, job P3_S4_a+2, 2026-11-30)

Ledger remarks before: 2 (`res:P3.S4.R08a.ledger`, `res:P3.S4.R09a.ledger`). After: 1 (`res:P3.S4.R08a.ledger`, reduced to two records). The label `res:P3.S4.R09a.ledger` is kept on an ordinary remark ("Prime-to-l parts"; it is not referenced from any other file).

### res:P3.S4.R08a.ledger (17 items)
1. (A1)(e) `cdScaleTie`, `dsigTie`. Kind (3): definition unfolded in place. Lean READ: `Formalism.BasicNotions.cdScaleTie`, `dsigTie` (DataTies.lean 10-22), `Formalism.MainNotions.S.IsDS`, `IsFdeg`, `IsURepOn`, `IsKTypeOf`, `CDom`, `coefOn` (RelevantZeroGramTerms.lean 23-76), `S.epsS`, `S.lamS`, `S.epsSH`, `S.lamSH` (165-176), `Formalism.REAL.muG` (= `Measure.haar`), `Jm`, `UJ`, `SData.cdScale` (positive NNReal, `n`, `Fin n → Bool`). Printed: transport of sc(n,ε)μ_G(ε) to μ_{P,Q} of (X4) by renumbering; d_σ(τ) equals every d>0 satisfying the Schur orthogonality relations for sc(r,ε)μ_G(ε), for every discrete series with parameter λ_τ (res:P6.S6.R43a (C1); K-types res:P6.S8.R02.L1 (b); λ_τ, ε of res:P6.S10.R04). Also corrected: the old text attributed the Haar measures to (X3); they are those of (X4).
2. (A8) level data (`LevelData` = `ColLevel` at every word) and the level conditions `PiGLevel`, `PiTLevel`. Kind (5), STILL OPEN; the stage-0 part is cited (`res:P6.S2.R08` (ii), whose Lean line has `ColLevel`, `LevelData`). Lean READ: `LevelData` (DataLevelD.lean 6-9), `ColLevel` (DataLevel.lean 94-143 READ, 144-183 not read), `PiGLevel`, `PiTLevel` (DataErr.lean 41-54). The two conditions are described in words in the ledger remark.
3. (A9) theta record `ThetaX` with `ThetaX.TieIo`. Kind (5), STILL OPEN. Lean: `ThetaX` (DataTheta.lean 569-687, field list READ), `TieIo` (DataTheta.lean 743, located by grep; not in the declaration index).
4. (A9) `TwForms`. Kind (1): system of twisted forms, `res:P7.S6.R01` (a). Lean READ: `TwForms` (DataKerP.lean 11-25).
5. (A9) `LocalToGlobal₂`. Kind (3): definition unfolded in place ((A9)(c)). Lean READ: `Formalism.BasicNotions.LocalToGlobal₂` (DataKerP.lean 26-68), `G.Fills`, `Fills.Pj`, `G.Levels`, `Levels.comp`, `Levels.lev`, `Levels.Fm`, `Levels.Int`, `G.Chain` (DataGChain.lean 27-80), `LatCmp` (DataLatDefs.lean 11-28). The notation of the levels and chain is that of res:P7.S7.R41a.D1 (e), (f).
6. (A5) `G.KapIDef`. Kind (1): already printed in (A5) with LP' of res:P7.S7.R01; the same predicate is in the Lean line of res:P7.S8.R08.L3.
7. (A4) `IdxDefs`. Kind (1): the index definitions, `res:P11.S1.R08` (e). Lean READ: `IdxDefs` (DataIdx.lean 72-75).
8. (A4) `DV.LamDef`. Kind (3): λ^tr defined in place. Lean READ: `DV.lamTr`, `DV.LamDef` (DataKap.lean 125-132), `Rows.Data.thetaT` (= adjoint of `thetaP`, DataRows.lean 201-202).
9. (A4) `DV.KapRBase`. Kind (3): κ^♯ defined in place with the objects of res:P3.S4.R15 (a). Lean READ: `DV.KapRBase`, `kapSharp` (DataKap.lean 225-230), `RowSide.kapOf`, `kapRatio`, `iiStar`, `DV.lamProd` (155-171), `RowSide.iotaQ`, `Qsp`, `Usp`, `V0`, `RowSide.sharp` (PrincipalHermitianLattice.lean 58-136). Conventions printed: y/0 = 0, exponent (D_rows)^{-1} read as 0 when D_rows = 0, value 1 when the ratio is not positive.
10. (A9) `NChoice`, `NChTie`. Kind (1): norm choice, now completely defined in res:P3.S4.R09a (b) (this file; fields `Oe`, `embW`, `eMt`, `eMt_basis`, `eMt_lat` added there), tied in the sense of `res:P11.S4.R05.D1` (a). Lean READ: `NChoice` (DataNChoice.lean 12-52), `NChTie` (DataNChTie.lean 11-36).
11. (A9) `ThData`. Kind (1): a twist datum, `res:P11.S4.R10.L1` (f). Lean READ: `ThData` (DataNChTie.lean 37-41), `twEOf`.
12. (A9) `BaseLevelRowSide`, `RowSide.RRDef`, `AmbForm`. Kind (3): row side, rationality condition and ambient form defined in place ((A9)(f), (g)); the rationality condition is (RR) of res:P3.S4.R15 for the row side. Lean READ: `RowSide` (PrincipalHermitianLattice.lean 10-46), `RowSide.iota`, `V0`, `Usp`, `Qsp`, `LamSet`, `RRset`, `RRDef` (63-92), `RowSide.sharp` (118-136), `BaseLevelRowSide` (139-141), `AmbForm` (DataAmbForm.lean 12-29), `DV.Used` (9-11), `HLat.Good` (DataArith.lean 80-81), `NTypes.onAmb`.
13. (A9) `StandardLattice.duStarU`, `DstarD`. Kind (1): `res:P6.S10.R01` (already cited).
14. (A9) `GaugeFam`, `IsGauge`. Kind (1): a gauge, `res:P14.S2.R26.L3` (d) (its Lean line has `GaugeFam.IsGauge`). Lean READ: `GaugeFam` (FrameTransport.lean 11-15).
15. (A3) `G.Fills`, `Levels`, `Chain`. Kind (1): the data (c), (e), (f) of a local operator system, `res:P7.S7.R41a.D1` (its Lean line has `G.Fills`, `G.Levels`, `G.Chain`).
16. (A6) `G.NP`. Kind (1): the served sublattice, `res:P7.S1.R03` (8).
17. (A4) the division record of Part XIII (`DivX`). Kind (1): division extras, `res:P13.S1.R02` (d).

Printed statement changed: `res:P3.S4.R08a` ((A1)(e), (A3), (A4), (A6), (A8), (A9) as above). The ledger sentence "every other clause is used only by the links of Parts VII, VIII, XI and XIII, where its records are defined" was false for several records and is removed. Lean line extended by the names read in items 1, 5, 7-12, 14.

### res:P3.S4.R09a.ledger (7 items)
1. "admitted" (`TwIn.Ok`: `FullRk`, `BasisOf`). Kind (1): (FR), (BS) of `res:P11.S4.R10.L1` (g). Lean READ: `TwIn`, `TwIn.Ok`, `TwIn.Sg` (= `E.Dat0`), `IntegralHeckeForms.SgJ` (TwGood.lean 95-106).
2. "good twist" (`GoodTw`). Kind (1): `res:P11.S4.R10.L1` (g); arguments (x_d, N_0, i_w, l^{-2}, S(i_w,·,·), avoided places) at (Q_w, k'_w). Lean READ: `TwGoodOne`, `TwGoodAt`, `twEps` (TwGood.lean 107, 192-198).
3. side form ψ^(s) (`psiAt`). Kind (3): defined in place (ψ^(1)=ψ, ψ^(0)=ψ^{-1}). Lean READ: `BlochKatoReduction.Gen.psiAt` (BlochKatoPhases.lean 87-89).
4. avoided places (`AvRec`). Kind (3): defined in place. Lean READ: `rPrAv`, `q0Av`, `avPrimes`, `AvSet`, `AvRec`, `mem_avRec` (TwGood.lean 114-147), `LevelStarExponents.condE` (= Q_S q d). The existence of q_0 is stated conditionally (Dirichlet) because the formalization does not assume it.
5. ray class group and its rings (`NTw.RCG`, `NTw.Ok`). Kind (1): `res:P11.S4.R10.L1` (a), (d).
6. exponent data (`NExp.Dat`). Kind (1): theta data Dat_{ι,j,s} of the exponent record, `res:P11.S4.R10.L1` (e) (renamed accordingly in (T2)).
7. theta data (`ThData.xd0`). Kind (1): twist datum, `res:P11.S4.R10.L1` (f).

Printed statement changed: `res:P3.S4.R09a` (b): complete definition of a norm choice (adds O^e_w, emb_w and the comparison maps c_{w,j}, from `NChoice`), definitions of ψ^(s) and of the avoided places, and precise citations in (T2). Lean line extended by `TwIn.Sg`, `AvRec`, `avPrimes`, `twEps`, `psiAt`, `ThData`.

### DELEGATED TO THE FORMALIZATION (closure)
None new.

### Editors' items
- "editors to move R14, R15 before R08a" (General remarks; REVIEW RESPONSES 6): dismissed; the closing instructions keep the order of the results, and R08a refers to R14, R15 by explicit forward references to definitions of the same section.
- "the definition of 'good twist' itself is not a numbered unit there: editors" (R09a): applied; good twists are now cited from `res:P11.S4.R10.L1` (g) (the earlier citation of the proposition `res:P11.S4.R05` was replaced).

### Build (closure)
`build_section.py .../P3_S4_b.tex --name P3_S4_b_close`: OK, 26 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 6pt); 130 undefined references, all to labels present in `label_index.tsv` (checked by script).


---

## CLOSURE (PASS 2, closing editor, job P3_S4_a+2)

Ledger remarks before Pass 2: 1 (`res:P3.S4.R08a.ledger`, two remaining records of (A8) and (A9)(a)). After Pass 2: 0 (label `res:P3.S4.R08a.ledger` is retained on an ordinary remark titled `[Completeness of the compatibility bundle]`, because `P14_S2_i.tex:386` and `P16_S15.tex:54` reference it).

### res:P3.S4.R08a.ledger (resolved in full)
Lean READ:
1. `(A8)` Level data and two level conditions: `Formalism.BasicNotions.LevelData` (`DataLevelD.lean:6-9`), `ColLevel` (`DataLevel.lean:94-183`), `PiGLevel`, `PiTLevel` (`DataErr.lean:41-54`), `iwU`, `dualSet` (`DataLevel.lean:25-93`), `latS`, `levelVL`, `prV` (`StatementC.lean:13-43`), `stabFun` (`Statement.lean:453-476`). Unfolded in full in `(A8)`: `L_\flat\subset E^k` (`L_\flat\subseteq L_\flat^*`, `T L_\flat^*\subseteq L_\flat`, `[L_\flat^*:L_\flat]=T^{2f}`), subgroups `\mathcal U_v\le\operatorname{Stab}(L_{\flat,v})\cap\U_{J_0}(\Ep_v)` (full stabiliser off `g_0g_1T`, Iwahori-type congruence via `\beta_{i,v}` and `\mathrm{sp}_{i,v}` at `v\mid g_i`, kernel of `f_v\colon (L_\flat^*)_v\to\mathfrak M_v` at `v\mid T`), open compact `\mathcal U`, place `w_1\mid g_0`, class-set bijection `c\mapsto y_c`, congruence groups `\Gamma_{0,c}(u)`, and both level conditions (`PiGLevel` and `PiTLevel`) on `\pi_{g_i}`, `\pi_u`.
2. `(A9)(a)` Theta record and tower tie: `Formalism.BasicNotions.ThetaX` (`DataTheta.lean:569-746`), `ThetaX.TieIo` (`DataTheta.lean:743`), `SPar` (`DataTheta.lean:499`). Unfolded in full in `(A9)(a)`: spaces `\mathcal A(V)`/`\mathcal A_{\rm cusp}(V)`, Petersson pairing `\langle\cdot,\cdot\rangle_V`, actions `\rho_{\infty,V,\tau}` and `G_f(V)`, `K_{\rm sph}(V,S)`, type subspaces `\mathcal A_{\rm typ}(V,\mathbf s)` (`SPar`), involution `F\mapsto F^{\mathsf c}`, character group `\mathrm{Chr}` (`\operatorname{inf}`, `\chi(\mu,j)`, `\eta_T`), Schwartz spaces `\mathrm{Sch}(V,W)` (`\mathrm{Fact}`, `\mathrm{Kfin}`), theta maps `\theta_{V,W}`, auxiliary tower spaces `X_s`, `Y_s`, `Y_{\rm low}`, Bessel period `\mathrm{Bper}_{V_1,V_2,\iota}` (using `V_1,V_2` to avoid clashing with the frame group `A`) and `\mathrm{Btop}_{V_1,V_2,\iota}`, positions `\mathrm{pos}_1(u)`, `\mathrm{pos}_{\rm sym}(u)`, maps `\mathrm{col}^{\rm AF}`, `\mathrm{row}^{\rm AF}`, test functions `\Phi^Y`, `\Phi^{Y,\uparrow}`, scales `m^Y_\mu(j)`, and the explicit tower-map tie `TieIo`.

Added `ColLevel`, `PiGLevel`, `PiTLevel`, `iwU`, `levelVL`, `stabFun`, `ThetaX.TieIo`, `ThetaX.petY`, `ThetaX.dnY`, `ThetaX.carY`, `TH.SPar` to the `\Lean` line of `res:P3.S4.R08a`, and added `\sloppy` to the definition header to avoid overfull hboxes.

### DELEGATED TO THE FORMALIZATION (Pass 2)
None new (no `\LeanRef` added).

### Build (Pass 2)
`build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P3_S4_b.tex" --name P3_S4_b_close`: OK, 27 pages (+1 page), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 6pt); 134 undefined references (other sections; all 202 `\cref` targets in `P3_S4_b.tex` verified in `label_index.tsv` or locally).


---

## REFEREE 2 (second-pass referee of the Pass-2 closure, 2 Dec 2026)

Scope: the one result the Pass-2 closing editor changed, `res:P3.S4.R08a`, clauses (A8) and (A9)(a), and the converted remark `res:P3.S4.R08a.ledger`. Backup of the file before this referee's edits: `tex/build/scratch_ref2_P3_S4_b/P3_S4_b.before_ref2.tex`.

### Lean declarations read
- `Formalism.BasicNotions.Extra` (DataExtra.lean 40-95): STATEMENT-READ (field list: `lev`, `th`, `th_io`, `errX`, `err`, ...).
- `Formalism.BasicNotions.LevelData` (DataLevelD.lean 6-9): STATEMENT-READ.
- `Formalism.BasicNotions.ColLevel` (DataLevel.lean 94-183): STATEMENT-READ, every field (`Lb`, `Lb_fin`, `Lb_span`, `Lb_int`, `Lb_dual`, `Lb_index`, `Uloc`, `Uloc_le`, `Uloc_lev`, `Uloc_hyp`, `splitG`, `splitG_sig`, `frG`, `Uloc_g`, `fM`, `fT`, `fT_ne`, `fT_T`, `fM_card`, `fT_L`, `UlocAlt`, `U`, `U_eq`, `U_compact`, `U_open`, `w1`, `reflection_mem_Glev_castSucc`, `y`, `y_bij`, `y_lat`, `stabI`, `stabI_inj`, `stabI_range`, `stabI_lat`).
- Unfolded: `Formalism.BasicNotions.iwU`, `dualSet`, `intV`, `Spaces.gram0`, `Spaces.crd0`, `Spaces.crdLat0` (DataLevel.lean 1-93); `Formalism.UG.congPre`, `level`, `stabGL`, `UJ`, `UPts`, `ratPts`, `hform`, `cT`, `sigR`, `tensInt`, `ClassSet` (SatakeDualWeyl/Statement.lean); `Formalism.UG.latS`, `levelVL`, `prV` (StatementC.lean 13-43); `Formalism.UG.stabFun` (Statement.lean 453-476); `Formalism.BasicNotions.Ranks`, `Ranks.n`, `Ranks.f` (Params.lean; f = 2n). All STATEMENT-READ.
- `Formalism.BasicNotions.ErrX`, `PiGLevel`, `PiTLevel`, `SeenDef`, `TauOfDef`, `GamMult`, `DGamDef`, `ErrC.Large` (DataErr.lean 13-80), `ErrDefs` (DataErr.lean 207-215): STATEMENT-READ.
- `Formalism.BasicNotions.ThetaX` (DataTheta.lean 569-687, every field), `TH.SPar`, `TH.gramAt`, `TH.tauE`, `ThetaX.carY`, `petY`, `dnY`, `TieIo` (727-746): STATEMENT-READ. `Formalism.QuantumDeterminants.UH` (StatementG.lean 11-13), `HSpace.SigOK`, `HSpace.IsDefinite`, `HSpace.IsIsomEmb` (DataSpaces.lean 59-72), `Rows.Data` fields `Tup`, `Mult`, `io`, `Mu` (DataRows.lean): STATEMENT-READ.

### Findings and changes (all in the printed statement of res:P3.S4.R08a; no proof is involved)
1. (A8), blocker: the clause "which locates the places above the level primes" (ErrDefs fields `seen : SeenDef`, `tauOf : TauOfDef`, = R06 (E0) "locates") had been dropped by Pass 2 (it was present in the Pass-1 text). Restored.
2. (A9)(a), blocker: signature-compatibility of the auxiliary data X_s(t',j), Y_s(t',j) for j <= m (`ThetaX.Xs_sig`, `Ys_sig`: `SigOK`) was missing. Added, citing R01a (a).
3. (A8), major: sp_{i,v} was printed as an F_v-algebra isomorphism; `ColLevel.splitG` is a ring isomorphism (`≃+*`). Corrected to "ring isomorphism".
4. (A8), major: the Iwahori condition was printed for all x; `ColLevel.Uloc_g` quantifies over x in `UPts` = U_{J_0}(F_v). Quantifier added; "applied entrywise" made explicit (`bc`).
5. (A8), major: "U_v is the subgroup ... acting trivially on f_v((L*)_v)" is not well defined (no action on M_v); `ColLevel.UlocAlt` = `levelVL ⊓ stabFun _ (fT v h)`, and `stabFun` = {g stabilising (L*)_v with f_v(gy) = f_v(y) for all y}. Rewritten in that form.
6. (A9)(a), major: Bessel-period independence printed "when rk V_2 - rk V_1 is odd"; `ThetaX.Bper_odd` has `Odd (B.rank - A.rank)` in ℕ (truncated), so only when rk V_2 > rk V_1. Range made explicit.
7. (A9)(a), major: "agreeing with X_j, Y_j at t' = t" had no range; `ThetaX.Xs_rec`, `Ys_rec` hold for j <= m only. Now "X_s(t,j) = X_j, Y_s(t,j) = Y_j for j <= m"; the maps X_s -> Y_s are E-linear for all j, isometric for j < m (`iXYs`, `iXYs_isom`).
8. (A8), minor: the places of the error datum were renamed v_T(u,v), which is not the notation 𝔳_u(v) of R06 (E0), and v had two meanings in the clause. Now 𝔳_u(v'), v' in v_T(u); PiGLevel/PiTLevel read as stated (first component of sp_{i,v}(conj(π_{g_i}) ⊗ 1) of the level data of u has |.|_v < 1; π_u ⊗ 1 annihilates M_{𝔳_u(v')}).
9. (A8), minor: O_{E,v}, L_v, Stab, ⟨x,y⟩_{J_0} were used without definition; defined in place from `intV`/`tensInt`, `latS`, `stabGL`, `hform` (⟨x,y⟩_{J_0} = x̄ᵀ J_0 y).
10. (A8), minor: "a bijection c -> y_c onto the double cosets" while y_c is used as an element; now elements y_c in U_{J_0}(A_f) whose double cosets give the bijection (`y`, `y_bij`); "compact open" stated as the conditions `U_compact`, `U_open`.
11. Remark res:P3.S4.R08a.ledger, minor: the sentence "(A7), (A8) in R16" was false ((A7) is not used in R16, which takes F = 0 from R03 (S10)), and the list omitted (A5) (R16a), (A9) (R09a) and R09. Corrected; "now" removed.

Checked and exact: L_flat ⊆ L*, T L* ⊆ L_flat, [L*:L_flat] = T^{2f} (`Lb_int`, `Lb_dual`, `Lb_index`, relIndex with L_flat ⊆ L*); U_v ⊆ Stab ∩ U_{J_0}(F_v) with equality off g_0 g_1 T (`Uloc_le`, `Uloc_lev`, `Uloc_hyp`); I^+_v = `iwU` (congPre of the upper unitriangular group); M_v, f_v (`fM_card`, `fT_ne`, `fT_T`, `fT_L`); U (`U_eq`); w_1; (Λ_{u,c})_{A_f} = y_c L_{flat,A_f} (`y_lat`); Γ_{0,c}(u) -> U_{J_0}(F) (`stabI`, `stabI_inj`, `stabI_range`, `stabI_lat`); every other field of `ThetaX` and the tie `TieIo` (χ^Y = `carY`, ⟨,⟩_{μ,j} = `petY`, dn^Y = `dnY`, ∂_{μ,j} = `Rows.Data.io`, C_u = `Rows.Data.Mu`, e_j 1-indexed = Lean `e (j-1)`).
Not re-audited in this pass (changed by Pass 1, not by Pass 2): (A1)-(A7), (A9)(b)-(i).

### Ledger remarks
None in the file. The two items of the former Ledger remark ((A8) level data and level conditions; (A9)(a) theta record and its tie) are now stated in full and exactly (after items 1-10 above), so the conversion of `res:P3.S4.R08a.ledger` to an ordinary remark stands.

### Build (referee 2)
`build_section.py .../P3_S4_b.tex --name P3_S4_b_ref2`: OK, 27 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 6pt); 136 undefined references, all to labels of other files; all 55 `\cref` targets are local or in `label_index.tsv` (script `tex/build/scratch_ref2_P3_S4_b/check_refs.py`).


---

## EDITORIAL, 2 DEC 2026 (job ED3_a)

Appendix A entries cited: none (list A of the brief is empty).

Requests (list B of `tex/build/scratch_appx/edit_for/P3_S4_b.md`):
1. P6_S10_b (pass 1), res:P3.S4.R21b, Lean line lists `numsL_wtsL_fam`, `nums_wts_of_tuSize`, whose printed form is now res:P6.S10.R16.L2: APPLIED. Added an unnumbered paragraph after the proof of res:P3.S4.R21b: in the formalization (i) (first Lean name) and the bound of (ii) (second name) are derived from the numerical and weight conditions, which hold eventually in the family (fourth and fifth names); the clauses used in Part VI are res:P6.S10.R16.L2, with the differences of hypotheses and constants explained in res:P6.S10.R16.L2.rem; the printed proof takes the consequences it needs directly from the parameter record. No Lean name in running text (W7). Lean READ: `Formalism.L2.GlobalTheoryTheory.Places.settingF_of` (source: calls `J.numsL_wtsL_fam`, then `J.levelPrime_setting_of_sizes`), `Formalism.L2.GlobalTheoryTheory.Places.LevelPrimeSettingFamily` (= TuSize -> SettingEventually), `Formalism.MainNotions.GlobalTheoryTheory.SettingEventually`, `Formalism.MainNotions.J.numsL_wtsL_fam` (= `flipTwoThree.nums_wts_of_tuSize`), `Formalism.MainNotions.flipTwoThree.nums_wts_of_tuSize` (sig: TuSize, |l_d| <= x^eps; exists Cn0, all Cn >= Cn0, cL >= 3, eventually Nums and Wts), `Formalism.MainNotions.J.fifthLevelSizes_of_weights` (sig: NumsL, WtsL -> LevelPrimeSizeBounds D L 9), `Formalism.MainNotions.J.LevelPrimeSizeBounds` (src). Statement of R21b unchanged.
2. P7_S8 (pass 1), unfold (GC) so that (L1)-(L3) of res:P7.S8.R08.ledger can be written: OBSOLETE. (GC) is now unfolded in res:P7.S8.R08.D1 (P7_S8 itself) and res:P7.S8.R08.ledger lists (L1)-(L3) as proved (res:P7.S8.R08.L8, L9, L10). This file does not refer to (GC).
3. and 4. P13_S4_d (passes 1 and 2), print definitions of `DIV.Cons.{kaWt, lWt, fWt}` where the run data are defined and point res:P13.S4.R39.D2 to them: ALREADY SATISFIED ELSEWHERE. The definitions are now printed as res:P13.S4.R08.D2 (P13_S4_h, Lean line `DIV.Cons.{ofGaps, kaWt, kaR, lWt, ..., fWt, ...}`), built from the integers kappa^big, kappa^small of (R8) under the identities (A4) of res:P3.S4.R08a. Added one sentence at the end of (A4) of res:P3.S4.R08a: "The kappa-, lambda- and phi-weights of the point formed from these integers are defined in res:P13.S4.R08.D2." (no symbol kappa_j, because in this file kappa_j is the number (k+(2j-1)(t+1))/2 of res:P3.S4.R07a (d), used in (A5) and R16a). Lean READ: `Formalism.MainNotions.DIV.Cons.kaWt` (src: aP = (kaBig j tau i).toNat, aM = (-kaSmall j tau (rev c)).toNat, n = nV), `lWt`, `fWt` (src). The pointer in res:P13.S4.R39.D2 is not in this file (left for the chief editor). No numbered statement changed (the added sentence is a cross-reference, no new condition).

Build: `build_section.py .../P3_S4_b.tex --name P3_S4_b_ed2`: OK, 28 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 6pt); 139 undefined references (other sections). New \cref targets checked in the section files: res:P13.S4.R08.D2 (P13_S4_h.tex:76), res:P6.S10.R16.L2 (P6_S10_b.tex:98), res:P6.S10.R16.L2.rem (P6_S10_b.tex:114).


---

## REVIEW 2 (PASS 3, proof-level second read, 2026-12-07)

Scope: full proof-level second read of all 18 numbered results (`res:P3.S4.R08a` to `res:P3.S4.R21b`, including `R21b.L1` and `R21b.L2`) and all 5 remarks (`R08a.ledger`, `R09a.ledger`, `R12.rem`, `R17.rem`, `R21a.rem`), plus batch verification of all 258 unique declaration names in `\Lean{...}` lines, all 211 `\cref` occurrences (58 unique targets, including external clause letters), and `\LeanRef` audit (0 `\LeanRef` pointers in this file). Backup before edits: `tex/build/scratch_rev2_P3_S4_b/P3_S4_b.before_rev2.tex`.

### Lean declarations read (Pass 3)
- `res:P3.S4.R08a` (STATEMENT-READ): `Formalism.BasicNotions.Extra`, `Ties`, `cdScaleTie`, `dsigTie`, `TwCoverPair`, `GatTies`, `DivX`, `DV.KapDef`, `DV.aPlusQ`, `DV.aMinusQ`, `DV.eQ`, `DV.sigPar`, `DV.LamDef`, `DV.lamTr`, `DV.KapRBase`, `kapSharp`, `RowSide`, `RowSide.sharp`, `RowSide.kapOf`, `RowSide.kapRatio`, `RowSide.iiStar`, `DV.lamProd`, `BaseLevelRowSide`, `AmbForm`, `DV.Used`, `EpTie`, `FillsAll`, `NuUnserved`, `LatCmp`, `LatCmp.VramDef`, `LatCmp.NuServedDef`, `LatDefs`, `TwForms`, `LocalToGlobal₂`, `ErrDefs`, `ErrC.Large`, `DGamDef`, `GamMult`, `IdxDefs`, `NChTie`, `ThData`, `Ranks.sigW`; `Formalism.MainNotions.S.IsFdeg`, `S.coefOn`; `Formalism.MainNotions.G.LatInst`, `G.LatTied`, `G.EpDef`, `G.KapIDef`, `G.kapISet`.
- `res:P3.S4.R09` (STATEMENT-READ): `Formalism.MainNotions.FamCore`, `FamCore.Windows`, `artNum`, `FamP`, `parConsts`, `FamP.cPre`, `FamP.cOut`, `FamP.cMid`, `FamP.cLast`, `FamP.Large`, `TransportedAlt`, `TransportedAlt.le`, `TransportedAlt.sup`.
- `res:P3.S4.R09a` (STATEMENT-READ): `Formalism.MainNotions.TameDistinctF`, `TameDistinct`, `tameList`, `TwGood`, `TwGoodE`, `TwGoodAt`, `TwGoodOne`, `TwConjAt`, `TwIn`, `TwIn.Sg`, `TwIn.Ok`, `twEps`, `rPrAv`, `q0Av`, `avPrimes`, `AvRec`, `TwGoodAtAll`, `TwGoodAll`, `BlochKatoReduction.Gen.psiAt`; `GlobalTheory.Cp.TwAllF`; `Formalism.CyclotomicNorms.primeToPart`, `BB`; `Formalism.BasicNotions.NChoice`, `NData`.
- `res:P3.S4.R10` (STATEMENT-READ): `Formalism.MainNotions.Closed`.
- `res:P3.S4.R11` (PROOF-READ): `Formalism.MainNotions.Closed.and`, `Closed.imp`, `Pk.Closed.of_class`, `Pk.Closed.sub`, `FamP.large_sup`, `FamP.Large.mono`.
- `res:P3.S4.R12` and `res:P3.S4.R12.rem`: STATEMENT-READ `Chosen`, `ChosenE`, `ThickSetLowerBound`, `ChTT_at`, `largeOrderResiduePrimes`, `badTops`, `ChBad_at`, `BoundsAtX`, `ChQD_at`, `ChThin_at`, `ChProviso_at`, `ChCode_at`, `TuSize`, `DGamSize`, `FactDGam`, `DesignExists`, `Des`, `WithSm`, `Pk.DGamSmooth`, `GlobalTheory.EX.DC.WithTw`, `GlobalTheory.Cp.WithChN`, `GlobalTheory.Cp.D3`, `DGamDvdF`, `BoxesF`, `Boxes_at`, `QDRowsF`, `QDRows_at`, `GoodAllFor`, `GlobalTheoryTheory.{logDerivativeAtOne, G, sumLamChi, gChi, X1, X2, IsRealChar, GoodFor, Induces, kronSym, chDir, psDir, chi8, IsCharED, oddQS, BoxE}`, `Host`, `Host.secondSet_card_lower_bound`, `Host.thickPlaces`, `HC.Frame`, `Frame.dig`, `Frame.n0`, `HermitianLatticeCounting.S6.{minkowskiM, minkowskiExp}`, `PI.{minkowskiM, minkowskiExp}`, `BasicNotions.minkM`, `Ranks`; PROOF-READ `Formalism.MainNotions.dGamSize_of_dvd`, `log_minkM_fN`, `BasicNotions.minkM_dvd_factorial`, `Ranks.two_le_fN`.
- `res:P3.S4.R13` (STATEMENT-READ): `GlobalTheory.Cp.Duty`, `TupUsedF`, `Formalism.MainNotions.PageFix`, `PageWin`, `DIV.Align.SmallFirstModulusBelowScale`, `AbsolutelyIrreducibleSpan.{q0, rPr}`, `ChosenWall`, `ChW_at`, `cands`.
- `res:P3.S4.R14` (STATEMENT-READ): `Formalism.BasicNotions.DV.{MramL, ur, Iu, NprimeDef, LocLe, LocEq, lenLoc, InertK, NuDef}`, `InLoc`, `LT.{Uop, VVT, Uprod, imgL, Sram, expT, Nlam}`, `NuAtTDef`.
- `res:P3.S4.R15`: STATEMENT-READ `Formalism.BasicNotions.Rows.Data.{downTo, iota, V0, Usp, Qsp, LamSet, RRset, sec}`, `Rows.{BuDef, BuDefQ, PeriodIdentityOnDegreeZero, PerKillsU}`, `D7.BuRational`, `DV.{RRDef, meanE, wSz, srcPar, nuRow, kerPlace, SZbP, logHook, Lprime, L6lo, kernelPlaceMeanBound, hExpl6}`, `phF`; PROOF-READ `Rows.Data.iotaQ_inj`, `Rows.Data.sec_iota`, `D7.perCol_add`, `D7.perCol_zero`, `D7.periodIdentity_iff_period_kills`.
- `res:P3.S4.R16`: STATEMENT-READ `SizeData₂`, `SizeData₂.{ZeroAbove, lifts, F_above}`, `Eval`, `WeightDegreeSizes.ConclusionZ`; PROOF-READ `L2.DIV.Wire.za_of`, `WeightDegreeSizes.{zero_gain_above_family, stmtZ, gain_above}`, `Eval_above`, `SizeData₂.EDef.zeroAbove`, `J.sg_eq_zero`.
- `res:P3.S4.R16a` (STATEMENT-READ): `BasicNotions.primeClass`, `HC.HostRaw.{small, psAt}`, `MainNotions.G.{frobSet, hP}`.
- `res:P3.S4.R16b` (STATEMENT-READ): `MainNotions.G.{L1, L2, g0, gU, Good, IsGoodOrbit, Cand, Sig, VV, Sv, winA, winB, box, boxLoc, meanLoc, tauP, ioP}`.
- `res:P3.S4.R17` and `res:P3.S4.R17.rem`: STATEMENT-READ `MainNotions.{InertK, flG, rG, leastPowerExponent, loG, LinkG_at, LinkG}`, `G.MeanKappaBound`, `SizeData₂.vonMangoldtClassSum`; PROOF-READ `G.served_orbits_in_set`.
- `res:P3.S4.R21` (STATEMENT-READ): aliases `ChosenE`, `ChosenWall`, `TuSize`, `DGamSize` (read above).
- `res:P3.S4.R21a` and `res:P3.S4.R21a.rem`: STATEMENT-READ `product_first_zeroth_parts.{HidaSetting, Alcove, amax, Dop, Into, VV, Uprod, Nlam, Sram}`, `BasicNotions.Wtau`; PROOF-READ `D7.ram_slopes`, `HLat.slopes_of_isom`, `D7.MramL_fg`, `D7.MramL_map`.
- `res:P3.S4.R21b.L1`: STATEMENT-READ `flipTwoThree.Wts`, `Scale`, `Scale.A`; PROOF-READ `flipTwoThree.{wts_of_params, base_sizes, base_sizes2, nums_small, lam_top, lam_mid, lam_off, bT_le_five_quarters_alt, wts_lam, wts_w, wts_first, wts_last, weights_in_short_window, wJ_real, hc_u_step, lamCol_anti}`, `J.lam_entryR`, `Alc.entryR`.
- `res:P3.S4.R21b.L2`: STATEMENT-READ `J.LevelPrimeSizeBounds`; PROOF-READ `J.{levelPrime_setting_of_sizes, fifthLevelSizes_of_weights, Wt_top_le, entry_top_le, shift_le, amax_le, aTop_eq, bTop_eq, card_VV_le, mem_VV_top, top_not_thick}`, `Alc.{alcove_of, entry_bd}`.
- `res:P3.S4.R21b`: STATEMENT-READ `GlobalTheoryTheory.SettingEventually`, `J.DlSize`; PROOF-READ `L2.GlobalTheoryTheory.Places.settingF_of`, `J.numsL_wtsL_fam`, `flipTwoThree.{nums_wts_of_tuSize, size_bounds_of_scale}`.
- Batch existence check (`rhq.py sig`): all 258 unique Lean names across all 19 `\Lean{...}` lines verified present.

### Repairs made (all minor; 0 blockers, 0 majors)
1. `res:P3.S4.R08a` (`\Lean` line, L38): replaced raw Unicode `₂` (`U+2082`) in `Formalism.BasicNotions.LocalToGlobal₂` with `LocalToGlobal$_2$` (matching `SizeData$_2$` on L259, L327); 0 non-ASCII characters remain in `P3_S4_b.tex`.
2. `res:P3.S4.R11` (L104-105): replaced `\setcounter{enumi}{-1}\n\item` inside `enumerate[label=(\roman*)]` (which printed empty `()` because `\roman{0}` is empty in LaTeX) with `\item[(0)]`, so item (0) renders as `(0)` and items (i)-(iv) are unchanged (pure LaTeX formatting fix; no change to the mathematical statement).
3. `res:P3.S4.R16` (proof of (ii), L263): fixed notation `\gain_D` to `\gain_{\mathcal D}` (matching `res:P3.S4.R03`) and replaced the shadowed summation index $j$ in $\operatorname{sg}(u,w)=\sum_{j'=1}^m(\dots)$ with $j'$, making explicit that the vanishings hold for every $1\le j'\le m$.
4. `res:P3.S4.R21b` (proof, L454): cited `res:P3.S4.R09`~(F1) ($I(0)\ne\emptyset$) so that $\Fam$ having at least one point is explicit when deducing $0<\eps<\tfrac1{52}$ from (F2) and `res:P2.S4.R01a`.

### Build (Pass 3)
`build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P3_S4_b.tex" --name P3_S4_b_rev2`: OK, 28 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines in `main.log`, 0 overfull boxes > 10pt (max 6pt), 0 non-ASCII characters in `P3_S4_b.tex`; all 211 `\cref` occurrences (58 unique targets) resolve locally or in `label_index.tsv`.


---

## REVIEW 2 REFEREE (blind unfolding of Stage B edits, Rule 6, 2026-12-07)

Scope: independent blind-unfolding referee audit of the two statements touched in `review2`: `res:P3.S4.R08a` and `res:P3.S4.R11`. Blind Lean unfolding notes written before reading `P3_S4_b.tex`, `P3_S4_b.review2.md`, or `P3_S4_b.evidence.md` at `tex/build/scratch_ref_rev2_P3_S4_b/blind_lean_notes.md`; full referee report at `tex/reviews/P3_S4_b.review2_ref.md`.

### Lean declarations unfolded blindly (`rhq.py`)
- `res:P3.S4.R08a` (STATEMENT-READ): `Formalism.BasicNotions.Extra` (all 30 fields), `ExtraC`, `EpTie`, `NuUnserved`, `FillsAll`, `Ties`, `cdScaleTie`, `dsigTie`, `TwCoverPair`, `Rows.BuDefQ`, `MainNotions.S.{IsDS, IsFdeg, coefOn, epsSH, lamSH, lamS}`, `REAL.{muG, UJ, Jm}`, `UpqT.mat`, `GatTies`, `GIdx`, `HNeZero`, `MainNotions.G.{LatInst, LatTied, EpDef, KapIDef, kapISet, NP, kaJ, cG, Fills.Pj}`, `DivX`, `LatCmp`, `LatCmp.{VramDef, NuServedDef}`, `NuAtTDef`, `LatDefs`, `IdxDefs`, `Idx.{IjIdx, jwIdx, thTj, TjL, TjDual}`, `DV.{KapDef, aPlusQ, aMinusQ, eQ, sigPar, LamDef, lamTr, KapRBase, lamProd, LocEq, MramL, Used}`, `kapSharp`, `Rows.Data.thetaT`, `Ranks.{sigW, N}`, `HCParam`, `SizeData₂.{Sc_pos, FDef, EDef, lifts}`, `Fval`, `FvalP`, `Eval`, `wj`, `ErrC`, `ErrC.Large`, `ErrX`, `ErrDefs`, `PiGLevel`, `PiTLevel`, `SeenDef`, `TauOfDef`, `DGamDef`, `GamMult`, `LevelData`, `ColLevel` (all fields), `iwU`, `dualSet`, `UG.{levelVL, stabFun, hform, level, stabGL, UPts}`, `ThetaX` (all fields), `ThetaX.{TieIo, petY, dnY, carY}`, `TH.{SPar, gramAt}`, `QuantumDeterminants.UH`, `HSpace`, `HLat`, `TwForms`, `LocalToGlobal₂`, `NChoice`, `NChTie`, `ThData`, `RowSide`, `RowSide.{sharp, RRDef, kapOf, kapRatio, iiStar, iota, iotaQ, Qsp, V0, Usp, LamSet, RRset}`, `BaseLevelRowSide`, `AmbForm`, `StandardLattice.{duStarU, DstarD, duStarP, DstarP}`, `GlobalTheoryTheory.GenusMassVolumes.GaugeFam` and `GaugeFam.{IsGauge, IsHaar, BasisInv, StepCompat}`.
- `res:P3.S4.R11` (PROOF-READ): `Formalism.MainNotions.{Closed, Closed.and, Closed.imp, FamClass, FamP.Large, FamP.Large.mono, FamP.large_sup, TransportedAlt, TransportedAlt.le, TransportedAlt.sup}`, `Formalism.MainNotions.Pk.{Closed.of_class, Closed.sub}`.

### Verdicts (describing `review2` text before referee repair) & Repair
- `res:P3.S4.R08a`: **DEVIATION** (minor; 0 blockers, 0 majors). All 30 fields of `Extra` and all ancillary bundles matched Lean, and `review2`'s Unicode fix (`LocalToGlobal$_2$`) is clean, except that `(A9)(f)` (line 35) omitted the `finite-dimensional` requirement on `\mathrm{Amb}'_\mu` and `\mathrm{Mult}'_{\mu,j}` (`RowSide.instAmbf`, `RowSide.instMultf`). Repaired in place by changing `Hilbert spaces \mathrm{Amb}'_\mu and \mathrm{Mult}'_{\mu,j}` to `finite-dimensional Hilbert spaces \mathrm{Amb}'_\mu and \mathrm{Mult}'_{\mu,j}`.
- `res:P3.S4.R11`: **EXACT** (statement and proof of `(0)` and `(i)`–`(iv)`; `\item[(0)]` formatting fix verified).

### Build (`P3_S4_b_rev2ref`)
`build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P3_S4_b.tex" --name P3_S4_b_rev2ref`: **OK**, 28 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines in `main.log`, 0 overfull boxes > 10pt (max 6pt), 0 non-ASCII characters in `P3_S4_b.tex`.
