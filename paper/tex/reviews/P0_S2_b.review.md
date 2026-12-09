# Referee report: P0_S2_b (Part 0, Section 2, chunk 2 of 2: units P0.S2.R04d to P0.S2.R06)

Reviewed file: `E:/Riemann Hypothesis/paper/tex/sections/P0_S2_b.tex` (writer's draft, 566 lines) with its evidence file.
Every statement below was compared with the Lean source (`rhq.py src` on the structure or theorem and on every
definition it unfolds to); the proof bodies of all lemmas named as first roots were read.

## STATEMENT AUDIT

| id | first Lean root | verdict | what differed |
|---|---|---|---|
| P0.S2.R04d | `Formalism.BasicNotions.ParameterChoice'` | EXACT | All 23 constants (with positivity) and all 65 fields compared one by one, including `jG`=5, `Nstar`, `R0`, `condE`=Q_S q d, `lA`, `lStar`, `h0`, `qSig`=m, `Mrt`=r+mt, `gapS`, `rhoP`, `nW`, `Host.MuCond`, `Host.cls`/`primeClass` (P62), `SgWin`. Edge cases: k-1, k-2, k-3, m-1 are covered by m>=2, k>=m+3 (R01a (iii)); (P57) remainder form = congruence since Q_Sqd>1; (P64) `.num` = e_j(tau) by `HCParam.e_int`. Notational defects only (phi_tau written with an undefined sigma_tau; C_Gamma announced but unused). |
| P0.S2.R04e | `Formalism.BasicNotions.ParamsT` | EXACT | 6 data, 7 constants with their bounds, 35 fields: all agree (truncated k-1 in (T10) harmless, k>=5). |
| P0.S2.R04e.L1 | `Formalism.BasicNotions.ParamsT.order_ge_max_linear_square` (+ `nW_40`, `nW_even`, `four_dvd_nP`) | EXACT | s_* = r+6 is not a Lean theorem about `ParamsT`; it is proved in the text from (T33)-(T35) and r odd (correct). |
| P0.S2.R04f | `Formalism.MainNotions.FamP.cPre` (with `cOut`, `cMid`, `cLast`, `Large`, `TransportedAlt`, `G.Consts`, `ExtraC`, `ErrC`, `Inhab.FC/PC/PTC`, `FC.Fixed`, `GlobalTheory.EX.Std`, `stdConst`) | EXACT | Tiers (1/16/10/32 entries), largeness (the `True` for the fourth threshold component), fixed values, `Std` (incl. Ct=401 from `FC.Fixed`), `stdConst` field by field, (6) against `exists_famP_of_kits` (cOut.set 15 Cpde = cOut), `designS` (setTu, C_H = C_F), `cTmin`. Notational defect: growth constants named k_II, t_II, kappa_1, ... reuse fixed letters. |
| P0.S2.R04f.L1 | `Formalism.MainNotions.FamP.large_sup` (+ `GlobalTheory.Fc.large_of_sup`, `GlobalTheory.EX.exists_std_large`) | EXACT | (i) for packages the Lean has one direction only; the text proves both (same argument). (ii) states the witness St(C_T2,C_8,p,m,l) of the Lean proof (slightly stronger than the Lean existential, and proved). |
| P0.S2.R04g | `GlobalTheory.EX.Val` (with `RankVal`, `HostVal`, `PairWin`, `PairRow`, `HostConst`, `HCVal`, `MUQ`, `MU`, `X1`, `X2`, `kronSym`, `kron2`, `HostArith`, `Inhab.NumAt`, `bTopOf`, `SzRow`, `szRow_numAt`, `szRow_blockLengthParams`, `TOv`, `nWv`, `Lwv`, `Delv`, `h0v`, `GamL`, `ChTT_at`, `ChCode_at`) | EXACT | (V1)-(V15), the arithmetic of level primes, the numerical record (all 22 fields of `NumAt`), the ladder, the statement of P6.S9.R06a and the values (4) agree; kron2(-d)=1 since -d = 1 mod 8 (checked). |
| P0.S2.R04g.L1 | `GlobalTheory.EX.szRow_and_imp` | EXACT | Hypothesis of the implication (Std C, explicit values) as in `SzRow.imp`. |
| P0.S2.R04h | `GlobalTheory.Fc.Par` (with `Par.Pos`, `ParEv`, `Par.Of`, `EvP`, `Link`, `Link.csz`, `Link.host`) | DEVIATION | (2) "realises": `Par.Of` requires `ChGood K.s K.C C5 c6 Cb ...`, i.e. `ChOK` with the auxiliary prime replaced by the host's extra prime `DC.q0H` AND `HostGood`; the draft required only that the host be good (the `ChOK` part was dropped). (1) cites P2.S5.R05 for good hosts; they are P2.S5.R05a. Everything else (quantifier order of `ParEv`, range of C5,c6,Cb, `EvP`, the seven fields of `Link`, the two consequences) exact. |
| P0.S2.R04h.L1 | `GlobalTheory.Fc.ParEv.and` (+ `ParEv.mono`, `EvP.and`, `EvP.mono`) | EXACT | |
| P0.S2.R04h.L2 | `GlobalTheory.Fc.validForConstructedPointClasses_eventuallyWorkingClass` | DEVIATION (documented, harmless) | Lean: `Row0 Q (EvC R)`: there is E (=R) with `RowE` and, for every class with a selection (`IsSel`), the property is `Closed` on the working class `W3 A`. Text: closed on every subclass A' of A (a correct generalisation, the proof uses only `w3_a`), the trivial conjunct `RowE` (= the hypothesis) omitted and explained after the lemma. Defect: the notions "slot" and "point with objects" were used without a sentence saying what they are. |
| P0.S2.R04i | `Formalism.CohomologicalDescent.LogSmallConstantBounds.SizeData₂` (with `Par`, `Par.b, w'', N, lstar, h, lJ, kmax, kap, Excl, Hyp, Large`, `depth`, `cW`, `IlInd`, `d0`, `BoundA`, `BoundW`, `ThinA`, `ThickA`, `CloudA`, `ShapeT`, `Widths`, `Inputs`, `NoWindow`) | EXACT | All 14 fields of `Hyp`, 5 of `Large`, 13 of `SizeData₂`, the 9 inputs and `cW` term by term agree. Notational defect: w'' (Lean name) instead of the paper's w_flat. |
| P0.S2.R04i.rem | `Formalism.CohomologicalDescent.LogSmallConstantBounds.TotalElementary` (+ `totalBound`, `PrimeCountingBound`) | EXACT | `totalBound P |T2| (30 m b L^2)` expanded correctly; `PrimeCountingBound` is a hypothesis, as printed. |
| P0.S2.R05 | `Formalism.HN.slope` (+ `zl`, `F.covol`, `F.deg`, `F.slope`, `F.quot`, `F.IsSaturated`, `HN.IsSat`, `muMax`, `muMin`, `muDef`, `muMaxDef`, `muMinDef`, `ht`, `htMap`, `opNormAt`, `DivisionValues.lcv`, `realize`, `realizeRaw`, `fcoord`, `vecAt`, `HLat`, `HLat.Good`, `HLat.lcv`) | DEVIATION | Formulas exact (for totally complex K, where nPl = r_2). But the draft defined the norms ||y||_v, the realisation and h(phi) with X_v^{-1} for every framed lattice (Lean: inverse of a singular matrix is 0) and h(phi) with log ||phi||_v^2 also for phi = 0 (Lean: log 0 = 0): Lean totality conventions silently carried. The restriction of the Lean definitions (any number field) to totally complex fields was not said. |
| P0.S2.R05.rem | `Formalism.BasicNotions.bridge_hn_mu` (+ `bridge_hn_mu_holds`) | EXACT | (i) "good and N != 0" = "Good and 0 < rank" for good lattices; IsTotallyComplex as in the text. (ii) is a computation written here (rechecked; correct). |
| P0.S2.R06 | none (table) | NOT APPLICABLE | Entries checked against chunk 1, Section 1 and C.2: theta (should be theta_Z), chi_d (defined in R04b (S7), not R03 (a)), phi_tau (sigma_tau undefined), good host (P2.S5.R05a), and the second meaning of \MAIN (MAIN(u) of R04b (S14)) missing. |

## Per unit

### P0.S2.R04d (The parameter choice of a point) -- minor
Evidence: `ParameterChoice'` (DataParams.lean 62-292) read in full; abbreviations `LevelStarExponents.*` and `Host.emb`
(= phi_0 composed with gal^{-1}(g)), `Host.MuCond`, `Host.cls`, `primeClass` read. All 65 conditions match.
Findings:
- m1. "phi_tau = phi_0 o sigma_tau": sigma_tau is defined nowhere; R03 (a3) has phi_tau = phi_0 o gal^{-1}(tau)
  (`Host.emb` = `phi_0.comp (sigmaOf g)`, `sigmaOf g = gal.symm g`). Fix: write phi_0 o gal^{-1}(tau).
- m2. "Here C_t and C_Gamma are the constants of the size data": C_Gamma occurs in no condition. Fix: mention C_t only.
- m3. The redundancy remark lists (P3), (P26), (P34), (P53), (P61) as the conditions that are in (Z); in fact many
  more are verbatim conditions of (Z) ((P2), (P5)-(P8), (P10), (P11), (P14), (P15), (P18), (P23), (P32), (P33),
  (P43)-(P52), five clauses of (P35), the last clause of (P30)). Fix: say "for instance" and give the complete
  list of exact repetitions, or give the correct list.

### P0.S2.R04e (Block-length parameters) and P0.S2.R04e.L1 -- correct
Evidence: `ParamsT` (DataParamsT.lean 13-110) and the four lemmas read (proof bodies: two `omega`/`norm_num`
inequalities, `nW_lo.1` with f >= 2, r >= 6, `nW_dvd`, `nP_eq`). The proof of L1 is correct, including s_* = r+6
(r odd as k, m even). Pointers `order_ge_max_linear_square`, `nW_40`: exist, state the sentence, routine.

### P0.S2.R04f (Constants of a family) and P0.S2.R04f.L1 -- minor
Evidence: `FamP` (all fields), `FamP.cPre/cOut/cMid/cLast/Large`, `TransportedAlt(.sup)`, `G.Consts(.Nonneg)`,
`G.La`, `G.rhoB`, `G.N1` (= `orbitWindowCount`, >= 1), `NoGain` (band p < X_flat(1 + C_r rho_B)), `ExtraC`, `ErrC`,
`ErrC.Large` (used as hypothesis by e.g. `C2atG_of`, `NZRowAsm.large`), `Extra.ep_def` (C_e in the local exponents),
`Inhab.FC/PC/PTC`, `FC.cOut/cMid/cLast/Fixed/Large`, `EX.Std`, `EX.stdConst`, `exists_std_large` (proof),
`Fc.large_of_sup` (proof), `exists_famP_of_kits` (statement), `designS` (lines with `exists_std_large (thrTu K (cT eps 9))`,
`setTu Fm (cT eps 9)`, C_H = `C.P.CF`), `cTmin`. All statements exact; proof of L1 (i), (ii) correct and follows
`exists_std_large` (p, then m from K.mid at c_out(p), then l). Pointer `FamP.large_sup`: correct, routine.
Findings:
- m4. The growth constants are printed k_II, t_II, D_II, k'_II, D_I, kappa_1, kappa_2, k_I: the italic letters k, t
  have a fixed meaning (C.1, principle 1) and kappa is the constant tuple of R04h. Fix: roman names
  (k_II -> \mathrm{k}_{II}, ..., kappa_1, kappa_2 -> \mathrm{kt}_1, \mathrm{kt}_2), consistently in (1)(e) and (3).

### P0.S2.R04g (Explicit values, numerical record, ladder) and P0.S2.R04g.L1 -- correct
Evidence: as in the table. The remark after the definition (u_0 - v_0 = S_c + 1/2 in [S_c, 2S_c]) recomputed: correct.
L1 proof follows `SzRow.and`, `SzRow.imp`; pointer `szRow_and_imp` correct and routine.

### P0.S2.R04h (Constant tuples, eventual statements, links), L1, L2 -- major
Evidence: whole file ValidForConstructedPointClassesEventuallyWorking.lean (lines 1-398) read; `Mem.Top.Ctx`
(CmQuadraticFormEqAlternatingForm.lean 28-43: fields s, C, cD, ch, P, q1, a, b, c, std, ok : ChOK ... q1, Lv, du_eq,
Ds_eq, Gam_eq), `OB.ChGood` (ok : ChOK ... (DC.q0H P.H), host : HostGood), `OB.ChOK`, `EX.HostGood`, `DC.q0H`,
`Inhab.QDq`, `EX.ThinOK`, `EX.BadOK`, `Closed`, `V4.Slot`, `OB.Obj`.
Findings:
- M1 (major). (2) The definition of "a scale context realises kappa" drops half of `Par.Of`: besides "the host is good
  with C_8, C_5, c_6, C_bad" (`HostGood`), `ChGood` requires the admissibility conditions `ChOK` with the auxiliary
  prime replaced by the host's extra prime q_0 = `DC.q0H H` (the least prime = 1 modulo a multiple of Q_Sqd not
  dividing N(c_K)); this adds, e.g., q_0 in the level primes, q_0 != g_i and a congruence for q_0. With the printed
  (weaker) "realises", "holds eventually at all contexts" is a stronger statement than the Lean `EvP`. Fix: add the
  condition to the definition.
- m5. (1) and the table cite P2.S5.R05 (hosts over ranks) for good hosts; they are defined in P2.S5.R05a ("Good hosts
  at a scale"). Fix the references.
- m6. L2 uses "slot" and "point with objects" (Part XIV) with no sentence saying what they are, and does not say that
  the lemma is complete only up to these definitions (fault (e)). Fix: one sentence each (`V4.Slot` is a condition on
  the stage data, frame, twist data and core of a context; `OB.Obj` is size data with gate ties, growth and lattice
  instances, growth constants, division extension, extra constants and extra data) and a sentence "complete up to".
- L2 is printed for every subclass A' of A, where Lean has the working class `W3 A`; this is a correct generalisation
  (the proof uses only `w3_a : W3 A F -> A F`) and it is explained after the lemma. No change needed.
- L1 and L2 proofs: correct; pointers `ParEv.and`, `ParEv.mono`, `EvP.and`, `EvP.mono`: correct, routine.

### P0.S2.R04i (Second size record) and P0.S2.R04i.rem -- minor
Evidence: MertensReciprocalElementary.lean lines 1-388 read; `IlInd`, `d0` (Statement.lean 47-51) read. All exact.
The citation Rosser-Schoenfeld 1962, (3.6) (pi(x) < 1.25506 x/log x for x > 1) is correct; it is not an Appendix A
entry (editors; already flagged in the evidence). Findings:
- m7. The record writes w'' = b'/(xn) (the Lean name); the paper's symbol for b'/(xn) is w_flat (R02 (1), W6, C.2
  changes X'' -> X_flatflat). Fix: write w_flat in (1), (I9) and the dictionary.

### P0.S2.R05 (Hermitian lattices: normalisation) and P0.S2.R05.rem -- minor
Evidence: as in the table; `bridge_hn_mu_holds` proof (calls `HN.sizeMu`, `HN.plLat`, `nPl_two_mul`, field_simp) and
`lcv_eq_mu` read. Formulas for slope, mu, mu_max, mu_min, lcv, h(phi) exact; remark (i) computation correct; remark (ii)
recomputed (Arakelov metric = 2 x realisation metric; covolume factor 2^{n_K rk/2}; mu(O_K) = 0 with
covol = 2^{-r_2}|d_K|^{1/2}): correct. Pointer `bridge_hn_mu_holds`: correct, routine (computation shown).
Findings:
- m8. Domains (Lean totality conventions silently assumed): ||y||_v, rho and h(phi) use X_v^{-1} for an arbitrary framed
  lattice (Lean: `Matrix.inv` of a singular matrix is 0); h(phi) is log ||phi||_v^2 also for phi = 0 (Lean: 0);
  lcv uses covol(rho N), defined in the text only for discrete groups. Fix: define rho, the norms, lcv and h(phi) for
  good framed lattices, h(phi) for phi != 0, and say that the formalization's values in the excluded cases are not used.
  Also say that the Lean definitions are for any number field (with nPl = r_1 + r_2 places) and that only totally
  complex fields occur.

### P0.S2.R06 (Table of principal symbols) -- minor
- m9. theta -> theta_Z (R04 level 0 (b), R04c); chi_d is defined in R04b (S7); phi_tau = phi_0 o gal^{-1}(tau);
  good host / q_0 in P2.S5.R05a; add MAIN(u) of R04b (the symbol \MAIN has two meanings, M(a,w) of Section 1 and the
  size-data total MAIN(u) of R04b, told apart by the argument).

## Completeness, rules, density, build
- All 8 units present, in file order, labelled res:<id>, with \Origin marks (none on the two added remarks, which are not
  units) and \Lean lines. No Ledger remarks; none needed (no real argument is left unexplained).
- Pointers of kind (c): 9, all exist (sig read), state what the sentence says, and are routine.
- W1-W12: no forbidden phrases, no footnotes, no em dashes, British spelling; Lean names only in \Lean and \LeanRef.
  Density adequate; the comparison (ii) with Bost's normalisation is short and marked as not used.
- Build (`build_section.py ... --name P0_S2_b_ref`): OK, 20 pages, 0 undefined control sequences, 0 multiply defined
  labels, 0 overfull boxes > 10pt, 122 undefined references (other chunks and Parts, expected).

## Summary of findings
1 major (M1), 9 minor (m1-m9), 0 blockers. Repaired in place; see REVIEW RESPONSES in the evidence file.

## After repair
All findings M1, m1-m9 fixed in `P0_S2_b.tex` (statements changed in R04d, R04f, R04h, R04h.L2, R04i, R05 and the table
were re-checked against the Lean declarations named above). Rebuilt as `P0_S2_b`: OK, 21 pages, 0 undefined control
sequences, 0 multiply defined labels, 0 overfull boxes > 10pt, 127 undefined references (other chunks/Parts).
Open for the editors (not repairable here): the bound pi(y) < 1.26 y/log y (Rosser-Schoenfeld 1962, (3.6)) used as a
hypothesis in R04i.rem is not an Appendix A entry; no blueprint unit has `totalElementary_holds` among its roots.
