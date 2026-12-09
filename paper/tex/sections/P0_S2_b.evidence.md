# Evidence for P0_S2_b (Part 0, Section 2, chunk 2 of 2: units P0.S2.R04d to P0.S2.R06)

Output: `E:/Riemann Hypothesis/paper/tex/sections/P0_S2_b.tex` (assembled from the scratch parts in
`E:/Riemann Hypothesis/paper/tex/build/scratch_P0_S2_b_writer/` by `assemble.py`, which only inserts `\allowbreak{}`
after dots and `\_` inside `\Lean{}` and `\LeanRef{}`).

Marks: PR = PROOF-READ (definition or proof body read, text follows it); SR = STATEMENT-READ; INF = INFERRED.
All units are definitions or remarks of readiness A or B; no unit is Ready C or D, so there is no STATEMENT PASS section
beyond the checks recorded per unit. Added lemmas (for claims made inside definitions): `res:P0.S2.R04e.L1`,
`res:P0.S2.R04f.L1`, `res:P0.S2.R04g.L1`, `res:P0.S2.R04h.L1`, `res:P0.S2.R04h.L2`; added remarks (not units):
`res:P0.S2.R04i.rem`, `res:P0.S2.R05.rem`.

---------------------------------------------------------------------------------------------------------------------

## P0.S2.R04d  The parameter choice of a point (P)

Lean read:
- `Formalism.BasicNotions.ParameterChoice'` (DataParams.lean 62-292): PR, all 23 constants + positivity and all 65
  condition fields compared with the printed list item by item.
- `Formalism.BasicNotions.ParameterChoice'.SgWin`: PR.
- `Formalism.BasicNotions.LevelStarExponents.jG` (=5), `.Nstar`, `.R0`, `.condE` (= Q_S q d), `.lA`, `.lStar`, `.h0`,
  `.qSig` (= m), `.Mrt` (= r + m t), `.sgS`, `.gapS`, `.rhoP`, `.nW`: PR.
- `Formalism.BasicNotions.Host.MuCond`, `Host.emb` (= phi_0 composed with sigma_g), `Host.topPlaces`, `Host.cls`,
  `Formalism.BasicNotions.primeClass`, `Formalism.BasicNotions.PrimeClass`, `Formalism.HC.HostRaw.small`
  (= prime factors of Q_S): PR.
- `Formalism.MainNotions.parConsts`: PR (order of the 23 constants: ... C_gap, C_etaF, C_Y, C_YL, C_pde, C_ccK, C_F).
- `Formalism.BasicNotions.D7` (fields eTau : Tau ~ Psi, hc): PR of the fields used.
- Census audit_C18 C18-R07, R08: read (C18-R07 says ParameterChoice' was "names only"; now unfolded).

Disagreements sketch/Lean, and choices made:
- (P62): the sketch's parenthesis "does not divide Q_Sqd and (-d/p)=1". Lean: `cls p = .splitK`, i.e. p is not a prime
  factor of Q_S, p != q, p != d, and `jacobiSym (-d) p = 1`. Printed in the Lean form (equivalent for primes; the host
  structure does not require all level primes to be prime). Remark printed that p = 2 is excluded since 2^(nu+2) | Q_S.
- (P57): Lean `g i % condE D = 1`; printed as a congruence with the remark that Q_Sqd >= q > 1 (convention R01a (vi)).
- (P20): the bound variable j of Lean renamed s (j is a fixed letter, C.1).
- (P64): exponent is `(e j tau).num`; printed with the integer e_j(tau) (integrality from R04a (2)).
- No other disagreement; sketch statement agrees with Lean.

Results used that are not in deps: P0.S2.R03 (phi_tau, host conditions), P0.S2.R04c (redundancy comparison),
P0.S2.R01a (vi), P0.S2.R04g (C_8), P6.S9.R06a (existence mention).

Not printed in the paper (evidence only): the text-search observation of the statement pass (parameters.md section 6)
that 14 condition fields (P2, P9, P11, P12, P13, P19, P22, P29, P37, P38, P42, P47, P49, P64) have no projection in
the archive. Not proof of non-use (rule W8); left to Appendix B after a stronger check.

## P0.S2.R04e  Block-length parameters (T)

Lean read:
- `Formalism.BasicNotions.ParamsT` (DataParamsT.lean 13-110): PR, all fields compared.
- `Formalism.BasicNotions.zBase`, `LevelStarExponents.nW`: PR.
- `ParamsT.order_ge_max_linear_square`, `ParamsT.nW_40`, `ParamsT.nW_even`, `ParamsT.four_dvd_nP`: PR (proof bodies).
Lemma `res:P0.S2.R04e.L1`: the parts 4D_p+4 <= T_O, D_p^2 <= T_O, n_W >= 40, n_W even, 4 | n_P follow the Lean proofs.
The part s_* = r + 6 is not a Lean theorem about arbitrary block-length parameters; it is proved in the text from
(T33)-(T35) and the parity of r (k, m even by the rank axioms of P0.S2.R02 (3), statement of `Formalism.BasicNotions.Ranks`
as recorded by the statement pass). Evidence for that step: elementary argument written here (INF on the Lean side; the
value s = r + 6 is the one chosen in `GlobalTheory.EX.szRow_blockLengthParams`, PR).
Disagreements: none. Results used not in deps: P0.S2.R04f (C_nW = 10), P0.S2.R04g (values), P0.S2.R04h (C_bad).

## P0.S2.R04f  The constants of a family

Lean read (PR): `FamP.cPre`, `FamP.cOut`, `FamP.cMid`, `FamP.cLast`, `FamP.Large`, `TransportedAlt`,
`TransportedAlt.sup`, `FamP.large_sup` (proof), `FamP.Large.mono` (SR), `G.Consts`, `G.Consts.Nonneg`, `G.La`,
`G.rhoB`, `G.Nstar`, `ExtraC`, `ErrC`, `ErrC.Large`, `Inhab.PC` (+ `PC.list`), `Inhab.PTC` (+ `PTC.list`), `Inhab.FC`,
`FC.PK`, `FC.PT`, `FC.cPre/cOut/cMid/cLast`, `FC.Fixed`, `FC.Large`, `GlobalTheory.EX.Std`, `GlobalTheory.EX.stdConst`,
`GlobalTheory.EX.exists_std_large` (proof), `GlobalTheory.Fc.large_of_sup` (proof), `FamP` fields `GK_nonneg`, `fixed`,
`CTu`, `Csz`, `Cr`, `one_le_Cr`, `rho_le`, `drop_iff`, `h_eq`; `FamCore` fields; `Formalism.MainNotions.TuSize`,
`Formalism.MainNotions.NoGain` (for the meaning of C_Tu and C_r).
SR: `GlobalTheory.EX.exists_famP_of_kits` (statement: Fm.cOut = C.cOut.set 15 C.P.Cpde, Fm.Co = C.P.Cpde, Fm.CTu = C.CTu);
`UpperTheory.Top.designS` (lines grepped: `exists_std_large (thrTu K (cT eps 9)) K0`, `setTu Fm (cT eps 9)`, C_H = C.P.CF);
`Formalism.MainNotions.StandardLattice.HarishChandraReduction.cTmin` PR (max 11 (16 + 3 max 5 (y+1))); that the proof
uses c_T = cTmin is taken from the statement pass (parameters.md 2.7, SR there), not re-read.
Lemma `res:P0.S2.R04f.L1` (ii) follows the proof of `exists_std_large` (p, then m from K.mid of c_out, then l).
Disagreements / additions:
- Sketch (5) omitted three package fields that are in no tier (`Cdg`, `C5`, `full`; 1, 1, True in stdConst): mentioned
  in words. The package C5 is NOT the C_5 = 4 of the host supply.
- Sketch (5) "every package used in the proof is of this form": not printed (it rests on a text search of the archive,
  parameters.md section 10; INF). Printed instead: St(...) and the existence lemma.
- Lemma (i) for packages: Lean has only the direction "max-large implies both" (`large_of_sup`); the converse is the
  same one-line argument (written in the text).
- (6) J <= C_pde: derived from Fm.cOut = C.cOut (last entry max(C_pde, J) = C_pde).
- Growth constants of St: m, l (eleven times), 5, 4, 1 (sketch silent; checked against stdConst).
Results used not in deps: P3.S4.R09, P3.S4.R12, P3.S4.R15 (meaning of C_r, C_Tu, C_sz), P0.S2.R04 (c_T at level 2).

## P0.S2.R04g  Explicit values, numerical record, ladder

Lean read (PR): `GlobalTheory.EX.Val`, `RankVal`, `HostVal`, `PairWin`, `PairRow`, `HostConst`, `HCVal`, `HostArith`,
`Delv`, `h0v`, `Lwv`, `TOv`, `nWv`, `SzRow`, `SzRow.and`, `SzRow.imp`, `szRow_and_imp`; `UpperTheory.MUQ`, `UpperTheory.MU`;
`Formalism.MainNotions.GlobalTheoryTheory.X1`, `.X2`, `.kronSym`, `.kron2`; `Formalism.MainNotions.GamL`;
`Formalism.MainNotions.Inhab.NumAt`, `Inhab.bTopOf`; `Formalism.MainNotions.ChTT_at`, `ChCode_at`;
`GlobalTheory.EX.szRow_numAt` (proof: assembly only); `GlobalTheory.EX.szRow_blockLengthParams` (proof: the values of (4)).
Resolved open point of the sketch note: the Kronecker symbol at 2 (`kron2`) is 1 for D = 1, 7 mod 8, 0 for D even and
-1 otherwise; since -d = 1 mod 8 its value at 2 is 1 (printed in (V2)). PR.
Disagreements: none with Lean. (V10) printed with the integrality that MUQ requires (e_j(tau) equal to integers a(tau)).
The statement of P6.S9.R06a is quoted (proved in Part VI); its 21+ component lemmas were not read (not needed here).
Results used not in deps: P0.S2.R03 (phi_tau).

## P0.S2.R04h  Constant tuples, eventual statements, links

Lean read (PR): `GlobalTheory.Fc.Par`, `Par.Pos`, `ParEv`, `Par.Of`, `EvP`, `Link`, `Link.csz`, `Link.host`,
`ParEv.and`, `ParEv.mono`, `EvP.and`, `EvP.mono`, `EvP.of_all`, `RowE`, `IsSel`, `Row`, `Row0`, `Built`, `QOf`, `cls`,
`clsP`, `pick`, `pick_isSel`, `Row.elim`, `QOf₂`, `W1`, `W3`, `w3_a`, `EvC`, `EvCC`, `evaluation_constantFamily`,
`validForConstructedPointClasses_eventuallyWorkingClass` (whole file ValidForConstructedPointClassesEventuallyWorking.lean
lines 111-395); `GlobalTheory.EX.DC.setTu`; `Formalism.MainNotions.Closed`.
SR / partial: `GlobalTheory.Mem.Top.Ctx` (structure fields read by grep in CmQuadraticFormEqAlternatingForm.lean line 28;
the index has no entry for it), `GlobalTheory.EX.OB.ChGood` (fields ok : ChOK, host : HostGood), `GlobalTheory.Cp.D3`.
The notions scale context, constructed point, slot, duty class, selection are those of P14.S2.R30aa/ab/ad/c and are named
with one sentence each (not unfolded here; readiness B as in the blueprint).
Disagreements:
- Sketch (4) said "has, at each of its points, an automorphic realisation built for kappa"; Lean's selection condition
  (`IsSel`) also requires the bundle property E (here R itself) at every point. Printed as in Lean (the hypothesis
  includes R at the points), which is why the closedness has eps_1 = 1, zero threshold, x_0 = 0.
- Lean concludes closedness on `W3 𝒜` (the working class); the proof uses only `W3 𝒜 ⊆ 𝒜` (`w3_a`), so the lemma is
  printed for every subclass (a faithful generalisation, recorded here). The hypothesis that R holds eventually at
  constructed points is part of the Lean statement (`Row0` packages it as `RowE`) but is not used in the closedness
  proof; said so in the text.
- The duty-class hypothesis (`DQ.cls7 (fun _ _ => True)`) is kept in the statement, unused in the proof.
Results used not in deps: P2.S5.R05, P14.S2.R30a, P14.S2.R30aa, P14.S2.R30ab, P14.S2.R30ad, P14.S2.R30c,
P0.S2.R04f.L1, P0.S2.R04 (levels 5 and 7a).

## P0.S2.R04i  The second size record

Lean read (PR, definitions): `Formalism.CohomologicalDescent.LogSmallConstantBounds.Par` and `Par.b, w'', N, lstar, h,
lJ, kmax, kap, Excl, Hyp, Large`; `SizeData₂` (13 fields), `depth`, `cW`, `BoundA`, `BoundW`, `ThinA`, `ThickA`, `CloudA`,
`ShapeT`, `Widths`, `NoWindow`, `Inputs`; `totalBound`; `TotalElementary`; `PrimeCountingBound`;
`Formalism.CohomologicalDescent.IlInd`, `Formalism.CohomologicalDescent.d0`.
SR: `totalElementary_holds` (proof body looked at: it combines `smallPrimeSumElementary_holds`,
`largePrimeSumElementary_holds`, `sum_J_mul_log_le_totalBound`, `totalBound_mono`; these were not read).
Changes of letters (rule W6, fixed letters): q_tau, j_tau -> roman q, j; d_0 -> roman d_0; x^lo, x^hi, B^max -> lo, hi, mx;
J -> roman J; kappa(l) -> varkappa(l) (kappa is a constant tuple); "(H)" -> "admissible" ((H) names the host conditions).
The estimate is printed as `res:P0.S2.R04i.rem` with "proved in Part XIII"; the bound pi(y) < 1.26 y / log y is a
hypothesis of the Lean statement and is attributed to Rosser-Schoenfeld 1962, inequality (3.6) (pi(x) < 1.25506 x/log x,
x > 1); this classical input is not in the Appendix A list (editors: add or confirm).
Dictionary record <-> point: INF (as in the blueprint note), printed as "for orientation only".
Open for the editors: no unit of the blueprint has `totalElementary_holds` among its lean_roots; the index places it in the
cone of P13.S4.R07 (via `E.recursion_sum_exceptional`). The writer of P13.S4.R07 must cover it.

## P0.S2.R05  Hermitian lattices: normalisation

Lean read (PR, definitions): `Formalism.HN.slope`, `Formalism.HN.zl`, `Formalism.F.covol`, `Formalism.F.rk`,
`Formalism.F.deg`, `Formalism.F.slope`, `Formalism.F.IsSaturated`, `Formalism.F.quot`, `Formalism.HN.muMax`,
`Formalism.HN.muMin`, `Formalism.HN.IsSat`, `Formalism.HN.muDef`, `muMaxDef`, `muMinDef`, `Formalism.HN.nPl`,
`Formalism.HN.logDisc`, `Formalism.HN.rkK`, `Formalism.HN.ht`, `Formalism.HN.htMap`, `Formalism.HN.opNormAt`,
`Formalism.DivisionValues.lcv`, `Formalism.HermitianLatticesTheory.realize`, `realizeRaw`, `fcoord`, `vecAt`,
`Formalism.BasicNotions.HLat`, `HLat.Good`, `HLat.mu`, `HLat.muMax`, `HLat.muMin`, `HLat.lcv`,
`Formalism.BasicNotions.bridge_hn_mu` (statement), `bridge_hn_mu_holds` (proof: short computation from
`Formalism.HN.sizeMu`, `plLat`, `nPl_two_mul`), `Formalism.L2.Geo.Def.G1.lcv_eq_mu` (proof).
Disagreements:
- The sketch's third root `Formalism.HN.ht` is NOT the height of a map: it is the normalised covolume
  2^{r_2 rk} |d|^{-rk/2} covol, used in lcv. The height of a map h(phi) is `Formalism.HN.htMap`
  ((1/nPl) sum_v log ||phi||_v^2 with the operator norm of X'_v^{-1}[phi]_v X_v, `opNormAt`). Both printed.
- The tracing question of the blueprint note (C.5 item 1) is settled: slope = -log covol(rho N)/rk_Z(rho N) with the
  realisation rho into the sum over infinite places (one embedding per place) of C^I, coordinates X_v^{-1}[y]_v;
  hence mu = -2 log covol/(n r) - log 2 + log|d|/n. PR.
- Remark (ii) (mu = 2 x Bost's normalised slope; mu(O_K) = 0) is a computation written for this exposition from the
  definitions (INF on the Lean side: not formalized; standard), stated as not used in the proof. The attainment of the sup
  and mu_min <= mu <= mu_max are cited from A.3.2 (orientation; the Lean statement `Formalism.HN.MuChar` was read as a
  Prop, its proof not traced).
Results used not in deps: A.3.2.

## P0.S2.R06  Table of principal symbols

No Lean roots. Sources: blueprint C.2, macros.tex, the sketches of P0.S1.R03-R08, P0.S2.R01-R04i, parameters.md.
Evidence INF (a table). Omitted: the place map rho_t (`\pl`) of C.2, because no definition of it was verified in this
pass (`topPl` is a different, local declaration). Proposed symbols written without macros (not in macros.tex):
eps_z, w_flat, X_flatflat, theta, Q_S, n_0, delta_2, B_spl, c_K, L_w, ell_1, T_O, n_W, n_P, P_*, D_p, s_*, sans-serif
u, v, b, e, u°, Delta, S_c, eta_sz, h_0, Gamma, Lambda_G, j_0, N^*, R_0, ell_A, ell^*, omega, rho_P, rho_B, gap_S, eta_F,
K^sharp, K_0, C_bad, c_{E,6}, c_{E,dig}, c_{E,g}, St.
Technical note: the glyph of `\Sha` (Cyrillic Sha) is missing in the harness font (Latin Modern): "Missing character"
warnings; global issue of macros.tex (its own comment says a Cyrillic-capable font is needed).

---------------------------------------------------------------------------------------------------------------------

## DELEGATED TO THE FORMALIZATION (pointers of kind (c) in the text: 9)

1. `Formalism.BasicNotions.ParamsT.order_ge_max_linear_square` - PR - two linear inequalities from (T17), (T18).
2. `Formalism.BasicNotions.ParamsT.nW_40` - PR - arithmetic f >= 2, r >= 6, f r (r+1) >= 84.
3. `Formalism.MainNotions.FamP.large_sup` - PR - max(a,a') <= c iff a <= c and a' <= c, entrywise.
4. `GlobalTheory.EX.szRow_and_imp` - PR - maxima of the thresholds at each rung of the ladder.
5. `GlobalTheory.Fc.ParEv.and` - PR - min of eps_0, max of K_0, c_1, c_2.
6. `GlobalTheory.Fc.ParEv.mono` - PR - implication keeps the data.
7. `GlobalTheory.Fc.EvP.and` - PR - max of the two x_0.
8. `GlobalTheory.Fc.EvP.mono` - PR - implication keeps the data.
9. `Formalism.BasicNotions.bridge_hn_mu_holds` - PR - algebraic identity lcv = -rk mu (computation also shown).

## LEDGER ENTRIES

None. (No real argument is left unexplained in this chunk. The estimate of `res:P0.S2.R04i.rem` and the statement of
P6.S9.R06a are results of later Parts, quoted with the Part where they are proved, not ledger items of this chunk.)

## Build

`python build_section.py .../P0_S2_b.tex --name P0_S2_b`: OK, pages = 20 (planned 14.5, limit about 23);
undefined control sequences 0; multiply defined labels 0; overfull boxes > 10pt: 0; undefined references 122
(results of other chunks and Parts, expected).

---------------------------------------------------------------------------------------------------------------------

## REVIEW RESPONSES (referee pass; review file `E:/Riemann Hypothesis/paper/tex/reviews/P0_S2_b.review.md`)

- M1 (R04h (2), "realises" omitted the `ChOK` half of `OB.ChGood`): FIXED. The definition now requires that the
  admissibility conditions of the context hold also with the auxiliary prime replaced by the host's extra prime q_0
  (`DC.q0H`: least prime = 1 mod `rPrH H * (Q_S q d)` not dividing N(c_K)), and that the host be good at the scale
  with C_8 = C_pde(C), C_5, c_6, C_bad and q_0 (`EX.HostGood`, P2.S5.R05a). PR: `Par.Of`, `OB.ChGood`, `OB.ChOK`,
  `Mem.Top.Ctx`, `EX.HostGood`, `DC.q0H`.
- m1 (R04d and table: phi_tau = phi_0 o sigma_tau, sigma_tau undefined): FIXED, now phi_0 o gal^{-1}(tau), citing R03 (a3)
  (`Host.emb g = phi_0.comp (sigmaOf g)`, `sigmaOf g = gal.symm g`, PR).
- m2 (R04d: C_Gamma announced but unused): FIXED, sentence now names C_t only.
- m3 (R04d: incomplete list of conditions repeated in (Z)): FIXED, complete list of verbatim repetitions given
  ((P2), (P3), (P5)-(P8), (P10), (P11), (P14)-(P16), (P18), (P23), (P26), (P32)-(P34), (P43)-(P53), (P61),
  clauses (a), (b), (e), (g), (i) of (P35), last clause of (P30)), checked against the printed (Z) of chunk 1.
- m4 (R04f: growth constants k_II, t_II, ..., kappa_1, kappa_2, k_I reuse fixed letters): FIXED, roman names
  k_II, t_II, D_II, sz_II, k'_II, D_I, kt_1, kt_2, k_I in (1)(e) and (3), with a parenthetical saying they are not the
  ranks k, t or the tuples kappa.
- m5 (R04h (1) and table: good hosts cited as P2.S5.R05): FIXED, now P2.S5.R05a with a one-clause description.
- m6 (R04h.L2: "slot", "point with objects" used without description): FIXED, one clause each (`Mem.Top.V4.Slot`,
  `OB.Obj` read: L, gatT, Gx, Gy, K, X, cX, ex) and a final sentence "complete up to the definitions of Part XIV".
- m7 (R04i: Lean name w''): FIXED, w_flat in (1), in "large" and in (I9); the dictionary now says w_flat is the thin
  weight w_flat(n) of R02 (1) with x, b' those of the scale (orientation only, INF as before).
- m8 (R05: X_v^{-1}, h(phi) for phi = 0, lcv defined beyond good lattices; Lean defs for any number field): FIXED. The
  definition now restricts to good framed lattices after defining "good", takes h(phi) for phi != 0 (then ||phi||_v > 0),
  records that rho N is a lattice of rank n_K |I| (so covol is taken of discrete groups), and states the formalization's
  total conventions (singular inverse 0, covol of non-discrete group 0, log 0 = 0, r_1 + r_2 places) with "in this paper
  they are taken only in the cases stated here".
- m9 (R06 table): FIXED: theta -> theta_Z; chi_d now located at R04b (S7); phi_tau as in m1; q_0 at P2.S5.R05a; new row
  for MAIN(u) of R04b (distinct from M(a,w) of Theorem B).
- Not changed (no defect): R04h.L2 printed for every subclass of the class instead of the working class `W3` (correct
  generalisation, already explained in the text); R04f.L1 (i) for packages proves both directions where Lean has one.
- Build after repair: `build_section.py ... --name P0_S2_b`: OK, 21 pages, 0 undefined control sequences, 0 multiply
  defined labels, 0 overfull boxes > 10pt; 127 undefined references (other chunks and Parts, expected).

## CLOSING EDIT

Closing edit of Part 0 for the stand-alone release, 2026-11-23. Full item table: `paper/tex/reviews/closure_P0.md`. PR = Lean read in this pass; WP = compared with the written Part; WEB = public source read.

Changes in `P0_S2_b.tex`:
- R04i opening and the paragraph after its Lean line: "Part XIII of the full paper".
- R04i.rem: the pointer "is proved in Part XIII" was FALSE as stated and is corrected. The estimate is the formal theorem totalElementary_holds (PR: TotalElementary; its only user is E.recursion_sum_exceptional, whose only user is sum_exponent_log_le_of_cut). Part XIII uses it in the form of its "recursion sum" in the lemma on the sum of the recorded exponents (WP: P13_S4_g, proof of P13.S4.R47.L7) and lists the recursion sum as entry (3) of its Ledger remark; it does not reconstruct the proof. The statement of the estimate is unchanged.
- Rosser-Schoenfeld: full reference, "Corollary 1, (3.6)", valid for y > 1 (citation check; the primary PDF was not read, a secondary quotation was). The text already says that Lean proves pi(y) < 1.26 y / log y itself.
- R05: "Parts of the full paper"; A.3.2 "in Appendix A.3 of the full paper".
- R05.rem (ii): Bost's normalisation is now stated from the source (WEB: Sem. Bourbaki exp. 795, Asterisque 237 (1996), 115-161, Appendice A, read on the scanned pages: degree of a hermitian line bundle, degree of the determinant, normalised slope = degree / ([K:Q] rank)); the covolume form of the degree is derived in one sentence; the computation is unchanged. mu_min <= mu <= mu_max is now said to be immediate from the definitions. The attainment of the supremum is attributed to Stuhler (1976) and Grayson (1984) (WEB: bibliographic data), said to be unused and not compared with the sources.
- R06: remark: "principal symbols of the full paper, as far as they occur in Part 0"; the letter p added to the letters with a second meaning; a sentence that further second meanings in other Parts were not examined; references to other Parts point to the full paper. Table: K_o(psi) is the sum over xi != 1 and is defined at level 1 of R04 (the earlier row gave the sum over all xi and pointed to Theorem B, where the symbol does not occur); nu: the integer of a frame (the undefined symbol for "of the order of" removed); g_0, g_1, p_de, p'_de: two pairs of distinguished level primes of the host; d_u: dimension of the space of forms of level T_u of the member of u (as in R04a (4)); Sha^1: described in words as in Section 1; rc: defined before Theorem G. Column widths changed (overfull boxes).

Agreement with `P0_S2_a.tex` (item (7) of the closing task): window for s_g defined for C_0 != 0 only in both files; 1/c_LL and the tier c_last defined for c_LL != 0 only in both; totality conventions of R04i stated in both; the letter p declared in R06 and at level (7b); thresholds bold in both.

Decisions on the notes for the editors of this file:
- "pi(y) < 1.26 y / log y is not in the Appendix A list": blueprint-only; the remark cites the source in full and says that the formalization proves the bound.
- "no blueprint unit has totalElementary_holds among its roots": blueprint-only; the text now says where the estimate is used and that it is not reconstructed (Ledger of Part XIII).

Build: `--name P0_S2_b`: OK, 24 pages, 0 undefined control sequences, 146 undefined references (other sections), 0 overfull boxes > 10pt.

### Second round (same day)

- R05.rem (ii): the claim that the supremum in mu_max is attained (with the references to Stuhler and Grayson) is DELETED: nothing in the four files uses it; mu_max stays defined as a supremum. The pointer "see also" to the entry on the Harder-Narasimhan filtration in R05 is kept.
- R04i.rem: the inequality (3.6) of Rosser and Schoenfeld was now read in the paper itself (archived copy of the Project Euclid PDF, 31 pages; p. 69: Corollary 1, (3.5) and (3.6), "for 1 < x"); the text agrees and is unchanged.
- `% INSTALLMENT` comment lines added above 6 source lines; no change to the printed text.
- Build `--name P0_S2_b`: OK, 24 pages, 0 undefined control sequences.

### Third round (same day)

- No change to the printed text of this file in the third round. It carries 6 comment lines `% INSTALLMENT`, as after the second round.
- Build `--name P0_S2_b`: OK, 24 pages, 0 undefined control sequences. Joint build of the four files: 81 pages, 125 undefined references (all to other Parts of the full paper), 0 undefined control sequences, 0 multiply defined labels.

## SECOND RELEASE (revision of 2026-11-26; report `E:/Riemann Hypothesis/paper/tex/reviews/revision2_P0.md`)

Copy of this file and of the section before the revision: `tex/build/scratch_revision2_P0/before/`; replacements in `tex/build/scratch_revision2_P0/edits.log`.

- P0.S2.R04g (V2): pointer to A.1.7, where the Kronecker symbol at 2 is now defined.
- P0.S2.R06 (remark before the table): the label (Z) is used for two lists ((Z1) to (Z5) before Theorem B, which are the conditions (Z) of Part I, Section 5; (Z1) to (Z23) in P0.S2.R04c); the word inert has two meanings; for Part I the letters with a second meaning are listed at the beginning of that Part (read: `P1_S1.tex`, notation paragraph); "References to Parts other than Parts 0 and I point to the full paper".
- Table: one new row, the sign group of a frame (written G with a multiplication sign as exponent; Part I also uses its additive form).
- Not changed: every other unit; all Lean lines, origin marks and labels.

Build `--name P0_S2_b_rev2`: OK, 24 pages, 0 undefined control sequences, 0 multiply defined labels, no overfull box above 10 pt.
