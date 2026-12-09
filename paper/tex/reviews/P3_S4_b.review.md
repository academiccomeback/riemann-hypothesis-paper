# Referee report: P3_S4_b.tex (Part III, section 4, chunk 2 of 3: P3.S4.R08a to P3.S4.R21b)

Referee for chunk P3_S4_b. Everything below was checked against the Lean (rhq.py sig/src/file, rhx.py find/users).
Build of the writer's draft (`build_section.py ... --name P3_S4_b_ref`): OK, 23 pages, 0 undefined control
sequences, 0 multiply defined labels, 2 overfull boxes > 10pt (12.9pt in R08a (A5), 22.4pt in the display of
R15 (H)); the 94 undefined references all point to unit ids of other sections (checked by script: every
`\cref` target is a unit id of a results file or a label of this file).

Completeness: all 16 units are present, in file order, labelled `res:<id>`, each with `\Origin{F}` and a
`\Lean` line; two auxiliary lemmas `res:P3.S4.R21b.L1`, `res:P3.S4.R21b.L2` precede R21b (reported by the
writer). Ledger remarks: R08a and R09a (both justified: the records not unfolded are definitions of Parts V,
VI, VII, XI, XIII; unfolding them here would duplicate those Parts).

Tally (draft): blockers 0, majors 1, minors 12. Units fully correct: R09a, R10, R11, R15, R16a, R16b, R21.

---------------------------------------------------------------------------------------------------------

## P3.S4.R08a (compatibility bundle) -- verdict: MAJOR

Checked: `Formalism.BasicNotions.Extra` (all 31 fields), `Ties` (6 fields), `cdScaleTie`, `dsigTie`,
`TwCoverPair`, `Rows.BuDefQ`, `GatTies` (5 fields), `GIdx`, `HNeZero`, `G.LatInst`, `G.LatTied`, `LatCmp`,
`LatCmp.VramDef`, `LatCmp.NuServedDef`, `NuAtTDef`, `LatDefs`, `DivX` (fields kapR, kapR_pos, kapR_conj,
logLam, logLam_base), `DV.KapDef`, `DV.aPlusQ`, `DV.aMinusQ`, `DV.eQ`, `DV.sigPar`, `DV.KapRBase`, `DV.LamDef`,
`G.EpDef`, `EpTie`, `G.KapIDef`, `G.kapISet`, `FillsAll`, `NuUnserved`, `ErrDefs`, `ErrC.Large`, `SeenDef`,
`TauOfDef`, `GamMult`, `DGamDef`, `G.Places`, `G.GAtP`. Index conversions of a^+ and a^- (0-based Lean to
1-based text) redone: correct.

1. MAJOR (statement self-contradictory). (A2)(a) says "its rank parameter is k-1" (Lean `gat_k`:
   `(D.gat u w h).P.m + 1 = D.R.k`, the field `m` of the places record `G.Places`, which is the length of the
   base-weight vectors `lam0 : ... -> Fin (m+1) -> Z`), and (A3) says "the rank parameter of G is r_G if
   p<p_0(k) and 1 otherwise" (Lean `LatTied`: `(D.gat u w hg).P.r = if p < p0 k then rG else 1`, the
   different field `r`). As printed the same phrase is given two incompatible values (k-1 >= 4 against 1),
   so the definition reads as unsatisfiable. Fix: name the two integers of the places record differently:
   (A2)(a) "the length lg(G) of its places record satisfies lg(G)+1=k (its base weights lie in Z^k)";
   (A3) "the rank rk(G) of its places record is r_G if p<p_0(k) and 1 otherwise".
2. minor (Lean totality convention dropped). (A5): kappa_I is `sInf (kapISet ...)` on a set of reals; Lean's
   `sInf` of the empty set is 0, the paper's infimum would be +infinity. Fix: add "the infimum of the empty
   set being read as 0, as in the formalization".
3. minor (convention missing). (A5) defines ep(p) for every p in N through log_p a, but the paper defines
   log_p only for p>=2 (P3.S4.R01 preamble, chunk a); Lean `Real.logb p` gives 0 for p<=1 (`G.EpDef`). Fix:
   add "with log_p a read as 0 for p<=1". The same omission occurs in R17 (fl_C(p), lo_{C,b_o}(p) are defined
   "for p in N"); fixed there too (see R17).
4. minor (hypothesis dropped). (A4): `DV.LamDef` requires `1 <= j <= m` in "lambda'_{mu,j,pi}=lambda^tr when
   isot_j(pi) != 0"; the text omits the range. Fix: add "(1<=j<=m)".
5. minor (not the Lean wording). Preamble: "not a level prime and != T_u"; Lean `GIdx` and (X9) of R01e say
   `not (p | T)`. Fix: write "p does not divide T_u".
6. minor (ordering). (A1)(a), (A4), (A5), (A6) refer to R14 (N5), R15 (B), (H), which stand later in the
   file; (A9) refers to R09a (b). The blueprint note already asks the editors to move R14, R15 before R08a;
   this cannot be repaired inside the fixed file order. The ledger remark also says "(A7) and (A8) are used
   by R06", but R06 precedes R08a and does not use it. Fix: in the ledger remark write "are referred to by";
   the move of R14, R15 is left to the editors.

## P3.S4.R09 (families, tiers, largeness) -- verdict: minor

Checked field by field: `FamCore` (lines 71-137: x1 > 1, Ix, Win_unb, Ix_win, Ix_zero, L_x, L_eps, L_J,
R_eq, TT_eq, T2, q, d, QS, art_eq with `artNum` (non-coprime integers to (1,0)), rd_eq, Co, o_le_Co,
QS_le_Co, g_eq, pde_eq, eW, eW_code, CGam, Cc, Ct, CT2, bTop, bTop_eq, bTop_ge, bT_le, coverS), `FamP`
(params, PK, parT, PT, CTu, sizes, ties, gatT, X, Gx, Gy, GK, GK_nonneg, supp_sat, tw_supp, fills, lats0,
latTied, Csz, nuDef, nprimeDef, rrDef, h_eq, cX, ex, rho_le, Cr, one_le_Cr, drop_iff, fixed, eta_eq,
Sc_shared, hP_eq, bs_eq, off_eq, kapI_eq, ep_eq), `parConsts` (23 entries in the printed order),
`FamP.cPre/cOut/cMid/cLast` (16, 10, 32 entries: all match), `FamP.Large`, `FamCore.Windows`. The statement
is exact, including which conditions are unconditional.
7. minor (W6, notation). (F10) uses X'' (and the chunk uses w'' throughout), which is the census/Lean name;
   the paper's symbols are w_flat and X_flatflat (P2.S4.R01a; used by R03 (S10) and R04a (Q5) in chunk a).
   X'' and w'' are never defined in the paper. Fix: replace w'' by w_flat and X'' by X_flatflat everywhere
   (R09, R16, R17, R21b.L1, R21b.L2), and in R16 cite the named condition "L vanishes above X_flatflat" of R03.

## P3.S4.R09a (tame distinctness, twist conditions) -- verdict: correct

Checked `TameDistinctF`, `TameDistinct`, `tameList` (injective on the 2M+1 values 1, chi_j, chi_j^{-1}),
`CyclotomicNorms.primeToPart` (y^{l^a v}, v the inverse of l^a mod n'; v=0 when n'=1, consistent with the
text), `CyclotomicNorms.BB`, `NData` fields `PlG` (card f), `chiT` (Fin m -> units), `TwGood`, `TwGoodE`,
`TwGoodAt`, `TwGoodOne`, `TwConjAt`, `NChoicePack`, `twPack`, `TwIn`, `TwIn.Ok`, `twE`, `twEOf`, `twEps`
(= l^{-2}), `TwAllF`, `TwGoodAtAll`, `TwGoodAll` (all a with gcd(|a|, l_i)=1), `NChoice` (twI_l: l(twI w) =
p_w). Quantifier order (exists x0, forall x >= x0 with x > x_F, forall i, exists N0, S) matches. The
ledger for Part XI notions is justified.

## P3.S4.R10 (classes, closed properties) -- verdict: correct

`FamClass`, `Closed`: exact.

## P3.S4.R11 (calculus of closed properties) -- verdict: correct

PROOF-READ `Closed.and`, `Closed.imp`, `Pk.Closed.of_class`, `Pk.Closed.sub`, `FamP.large_sup`,
`FamP.Large.mono`, `TransportedAlt.sup` (componentwise max). Statement (ii) has the hypothesis for families of
positive parameter as in `Closed.imp`; (iii) uses the zero threshold as in Lean. The proofs follow Lean and are
of research density.

## P3.S4.R12 (design choices, design existence, design classes) -- verdict: minor

Checked `Chosen.lean` (all: GamL, ThickSetLowerBound = `Host.secondSet_card_lower_bound`, ChTT_at,
largeOrderResiduePrimes, badTops, ChBad_at, BoundsAtX, ChQD_at, ChThin_at, ChProviso_at, ChCode_at, Chosen,
ChosenE), `FiltrationCocycleLiftCriterion.lean` 10-81 (logDerivativeAtOne, G, sumLamChi, gChi, X1, X2,
IsRealChar, GoodFor, Induces, kronSym, chDir, psDir, chi8, IsCharED, oddQS, BoxE), `MainIn.lean` 12-38
(GoodAllFor, Boxes_at, BoxesF, QDRows_at, QDRowsF; QDRows_at agrees with the first sentence of R04 (V2)),
`TuSize`, `TuGe`, `DGamSize`, `FactDGam`, `DesignExists`, `Des`, `WithSm`, `Pk.DGamSmooth`, `WithTw`,
`WithChN`, `D3` (used with C_0=3 in `SelectionDefiniteRows`), `DGamDvdF`, `IsResidueClassZero` (= inert
class). Remark R12.rem: PROOF-READ `dGamSize_of_dvd`, `log_minkM_fN`, `log_minkM_le_two`, `two_le_fN`
(uses m <= f = 2n, `Ranks.m_le_f`); the Legendre computation was redone and is correct.
8. minor (imprecise recollection). The preamble recalls g_chi with "the ramp being max(y/n-1,0) summed over
   1<=n<=floor y", omitting the weights Lambda(n)chi(n) (Lean `sumLamChi`: sum of vonMangoldt(n) chi(n)
   max(y/n-1,0)). Fix: write S_chi(y) = sum_{1<=n<=floor y} Lambda(n) chi(n) max(y/n-1,0).

## P3.S4.R13 (duties) -- verdict: minor

Checked `Cp.Duty`, `PageFix`, `PageWin`, `SmallFirstModulusBelowScale`, `AbsolutelyIrreducibleSpan.q0`,
`rPr`, `LevelStarExponents.condE` (= Q_S q d), `ChosenWall`, `ChW_at`, `cands`, `G.Cand` (includes p < X_flat,
so the parenthesis "(they are < X_flat)" is right), `TupUsedF`, `DV.Used`, `TwAllF`. All clauses exact.
9. minor (Lean convention and an unjustified existence claim). (D3): r' and q0 are `sInf` of sets of primes
   (0 if the set is empty). The text asserts both exist "by infinitely many primes and Dirichlet's theorem";
   this needs the modulus product Q_S q d (p_de-1)(p'_de-1) N(c_K) to be non-zero (if it were 0 the first set
   would be empty, r'=0 and (D3) would hold vacuously in Lean). Fix: state the convention, and justify
   existence from p_de, p'_de >= 2 and N(c_K)=1 by (D1).

## P3.S4.R14 (bottom, ramified, column, divided lattices) -- verdict: minor

Checked `DataDIVDefs.lean` 1-55 (MramL, ur, Iu with the integer floor, NprimeDef, RRDef, LocLe, LocEq,
lenLoc, InertK, NuDef: (N1) to (N3) exact), `DataLatDefs.lean` (InLoc, Uop, VVT, Uprod (foldr over
`toList`), imgL, Sram, expT, Nlam (T^{e_T} . U_w^m), NuAtTDef), `MemberForms.S` (= `locW`, the O_(w)-span),
`ramSub`, `bTop` (= -last entry of lambda_0, `DomWeight.detShift`).
10. minor (C.1.7, one name per object). R14 (c) defines the set v(w) and R21a (1) defines the same set again
    as V_T(w) (both are Lean `LT.VVT`). Fix: one name, V_T(w), defined in R14 (c) and recalled in R21a.

## P3.S4.R15 (rows, row lattice, pairings, explicit height) -- verdict: correct

Checked `DataRows.lean` 178-227 (downTo, iota, V0, Usp, Qsp, LamSet, RRset, BuDef), `DataBu.lean` (sec,
iotaQ_inj, sec_iota, BuDefQ, periodIdentity_iff_period_kills: PROOF-READ, the written proof of (d) follows
it), `D7.BuRational`, `DV.RRDef`, `KernelPlaceMeanBound.lean` (logHook, Lprime, L6lo, kernelPlaceMeanBound,
hExpl6), `DV.SZbP`, `DV.kerPlace`, `DV.nuRow` (agrees with R06 (E1) after the index shift), `DV.aPlus`,
`DV.meanE`. The formula (H) was compared term by term with `hExpl6` and is exact; totality conventions of
log and Gamma are stated. (Only layout: the overfull display of (H), see BUILD.)

## P3.S4.R16 (vanishing of the ledgers above X_flatflat) -- verdict: minor

PROOF-READ `WeightDegreeSizes.gain_above`, `stmtZ`, `zero_gain_above_family`, `za_of`, `Eval_above`,
`SizeData2.EDef.zeroAbove`, `J.sg_eq_zero`; `SizeData2.sg`, `gainD`, `G.gainP`, `cls_ramD` (STATEMENT).
Statement and proof are correct and follow Lean step by step.
- minor: covered by item 7 (X'' for X_flatflat; the last sentence should name R03's condition
  "L vanishes above X_flatflat").

## P3.S4.R16a (prime classes, Frobenius steps, orbits, gain record) -- verdict: correct

Checked `primeClass` (cascade: QS.primeFactors, q, d, jacobiSym(-d,p)=1, psAt p = 1, inert),
`HostRaw.psAt`, `HostRaw.small`, `G.hP` (epsilon choice in `frobSet`; the set is empty exactly for
non-primes, so the text's description is right), `G.partner`, `G.IsTopPl`, `G.IsThickPl`, `Frame.tau1/2`,
`G.fill`, `G.kaJ`, `G.fillG`, `G.stepP`, `G.nP`, `G.Consts` (15 fields).

## P3.S4.R16b (orbit gains, good orbits, candidates, costs) -- verdict: correct

Checked `G.L2` (sSup over N; the bound by L1(3) is right since 2 is split or ramified at 2 by the cascade),
`G.g0` (tsum of non-negative terms), `G.Good`, `G.goodReps`, `G.Cand`, `G.Sig`, `G.VV`, `G.winA`
(x^{A/2}=x^{13}), `G.winB`, `G.boxLoc`, `G.meanLoc` (division by 0 read as 0), `G.tauP`, `G.ioP`.

## P3.S4.R17 (gain link) -- verdict: minor

Checked `GlobalTheoremInputs.lean` 97-140 (InertK, flG, rG, leastPowerExponent (3A=78), loG, LinkG_at,
LinkG), `SizeData2.vonMangoldtClassSum`, `G.ServedOrbitsContained`, `G.MeanKappaBound`, `DV.ur`, `DV.LocLe`,
`Scale.X''`, `Scale.w''`, `Scale.A` (=26). (G1) to (G4) are exact; the omission of the fifth conjunct is
justified (PROOF-READ `G.served_orbits_in_set`).
11. minor (W7 / C.1.9). The paragraph after the Lean line prints a Lean identifier
    (`Formalism.MainNotions.G.served_orbits_in_set`) and speaks of "the Lean predicate" in the running text.
    Fix: rephrase in mathematics and move the name into the Lean line.
- minor: items 3 (log_p convention for p<=1 in fl, lo) and 7 (X'', w'').

## P3.S4.R21 (design choices, wall, level-prime sizes) -- verdict: correct

Same declarations as R12 (a)-(c), R13 (D5); the restatement by reference is exact. The aliases (E1) to (E7)
are the blueprint's and are cited by P14 sections; kept.

## P3.S4.R21a (local objects at the level prime; Hida setting) -- verdict: minor

Checked `ProductFirstZerothParts.lean` 23-137 (OverT, Dop, amax = fold max 0, Into, Alcove, HidaSetting),
`Wtau` (excluded index a=0 at top places), `MemberForms.lam_eq`, `aTop`, `bTop`, `ramLat`, `D7.ram_slopes`
(PROOF-READ, one line). (H1) to (H4) exact.
- minor: item 10 (V_T(w) duplicates v(w) of R14).
12. minor (W7 / C.1.9). Remark R21a.rem prints a Lean identifier (`D7.ram_slopes`) in the running text.
    Fix: drop it (the name is in the Lean line of R21a).

## P3.S4.R21b with R21b.L1, R21b.L2 -- verdict: minor

PROOF-READ `Places.settingF_of`, `J.levelPrime_setting_of_sizes`, `J.fifthLevelSizes_of_weights`,
`flipTwoThree.base_sizes`, `base_sizes2`, `nums_small`, `lam_top`, `lam_mid`, `lam_off`,
`bT_le_five_quarters_alt`, `hc_u_step`, `lamCol_anti`, `wJ_eq`, `Alc.wJ_mono`, `J.bTop_eq`, `J.lam_entryR`,
`size_bounds_of_scale`; STATEMENT `flipTwoThree.Nums`, `Wts`, `J.LevelPrimeSizeBounds`, `SettingEventually`,
`LevelPrimeSettingFamily`, `TuGe`, `Ranks`. Every inequality of L1 (a), (W0)-(W5), L2 (i) (H1)-(H4), L2 (ii)
and the threshold computation of R21b (32^{2/5}=4, 29eps/400 < 1/10, n >= x^{2+8eps-theta_s} >= 3) was redone:
all correct. The route differs from Lean's (Lean first proves the predicates Nums and Wts eventually) but
uses the same fields of the parameter record and size data and proves strictly more ((W3) strict); this is
reported in the evidence and acceptable.
13. minor (notation). The proof of R21b writes theta for the theta_s = eps/100 of R05. Fix: theta_s.
- minor: item 7 (w'' for w_flat in L1, L2).

## BUILD

- minor: 2 overfull boxes > 10pt (R08a (A5), 12.9pt; display of R15 (H), 22.4pt). Fix: split the (A5)
  sentence and break the last line of (H). (Counted with item 2 of R08a and as part of R15's layout; not a
  separate mathematical finding.)

## Not repairable here

- Item 6: the forward references of R08a and R09 to R14, R15 need the editors to move R14, R15 before R08a
  (the blueprint note asks for it); the file order is fixed for this chunk.
