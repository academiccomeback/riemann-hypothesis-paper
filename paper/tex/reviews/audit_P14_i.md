# Statement audit, batch P14_i

Files: `paper/tex/sections/P14_S2_o.tex` (20 results), `paper/tex/sections/P14_S3_a.tex` (26 results).
Source of truth: the Lean statement of the first root of each `\Lean` line (read with `rhq.py sig/src`, definitions unfolded as far as stated below).

Totals: 46 results audited. EXACT 35, DEVIATION 11, WRONG 0. Statements edited: 12 (the 11 deviations, and a wording clarification of the exact R31n.L3 (a)). Proofs left incomplete by a correction (Ledger remark added): 3.
Both files recompiled after the edits (`build_section.py ... --name P14_S2_o_audit`, `--name P14_S3_a_audit`): 0 undefined control sequences, 0 multiply defined labels.

## Table

### P14_S2_o.tex

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| P14.S2.R31n.L1 | `GlobalTheory.Fc.EvP.and` | EXACT | (b) adds the third statement (`of_all`) for "eventually at good contexts", which has no Lean root but is immediate from the definition and is proved in the text | nothing |
| P14.S2.R31n.L2 | `GlobalTheory.T.zeta_uniform_of_extension'` | DEVIATION | logical statement is the Lean one; but the four objects V0, Q, iota, zeta were described as "data of the rows stage, not unfolded in this paper", with iota given the wrong domain and the zeta-number typed only as "in C", although all four are defined in P3.S4.R01b / P3.S4.R15 | last sentence of the statement replaced by the exact definitions; sentence of Ledger item (i) adjusted |
| P14.S2.R31n.L3 | `GlobalTheory.T.witnesses_pass_along_set_division` | EXACT | (a) spoke of "a change of the column lattices"; Lean has submodules of the division spaces and a real function on the words (as in R31b (a)) | wording of (a) aligned with R31b (a) (clarification only) |
| P14.S2.R31n.L4 | `GlobalTheory.T.local_langlands_prm_reduction_alt` | EXACT | ten classical hypotheses, the pair (Delta,h), scale and explicit values all agree | nothing |
| P14.S2.R31n.L4b | `GlobalTheory.T.exists_reciprocity_record_compatible` | EXACT | "level-tied" is printed for primes, Lean (`LevelTied`) for all natural numbers; equivalent here because the host of D(w,Z) is that of a pre-base, whose level primes are primes | nothing |
| P14.S2.R31n.L5 | `GlobalTheory.T.eta_size_recursion_alt` | EXACT | | nothing |
| P14.S2.R31n | `GlobalTheory.T.geometric_parameter_uniform_alt` | EXACT | eleven classical hypotheses, movability, multiplicity condition agree | nothing |
| P14.S2.R31o | `GlobalTheory.T.memberE_extensionWithAtProperty_of_evLgG` | EXACT | (b) checked against `compatibleSystem_weilBlock_ne_alt` (21 + cover + 10 hypotheses) | nothing |
| P14.S2.R35a.L1 | `GlobalTheory.T.scale_polynomial_quantities_comparison` | DEVIATION | neighbouring statement: (a) is an explicit-threshold form of one of the seven comparisons of the root (kappa = 1), (b) a selection of the bounds of the second root; four of the seven comparisons of the first root were not stated | part (c) added with the Lean statement; Ledger remark after the proof; **needs proof repair** |
| P14.S2.R35a.L2 | `GlobalTheory.EX.exists_hc_family` | EXACT | Lean is stated for an arbitrary index type Tau with a bijection onto the places; print takes Tau = Pl (equivalent) | nothing |
| P14.S2.R35a | `GlobalTheory.EX.OB.chGood_of_host` | EXACT | | nothing |
| P14.S2.R35b.L1 | `GlobalTheory.EX.exists_sizeData_explicit` | EXACT | all fourteen hypotheses agree | nothing |
| P14.S2.R35b | `GlobalTheory.EX.OB.exists_sizeData_over` | DEVIATION | (iii): print "same thick set", Lean `D.host.T2 = P.H.T2` (second set S_2; equivalent here only because the base class is shared); print "Frobenius classes for all primes l", Lean for all natural l | (iii) rewritten with S_2 and "for every l in N" |
| P14.S2.R35c.L1 | `GlobalTheory.Refill.exists_refill` | EXACT | | nothing |
| P14.S2.R35c.L2 | `GlobalTheory.EX.Led.exists_lat` | DEVIATION | print assumed "D satisfies the record conditions" (no scale/package given); Lean assumes only two clauses of them, for the word u (`hfull`, `hT`) | hypothesis replaced by these two clauses; the definition of A_w moved before its first use |
| P14.S2.R35c | `GlobalTheory.EX.Led.exists_ledPart` | EXACT | | nothing |
| P14.S2.R35d | `GlobalTheory.EX.OB.Bridge.scale_X'_le_of_log` | EXACT | (1) correctly proved stronger form (explicit x_0 = c_s^(-3/(2 eps)), Lean: some x_0); (2) "eps < 1/52" is implied by "scale of parameter eps" | nothing |
| P14.S2.R35e | `GlobalTheory.Fc.ObjCP.and_q0Pt` | EXACT | the Lean statement is the bare implication; the explicit thresholds are the paper's (proved in its proof; x_2 checked, x_3 checked against R35a.L1 (a)) | nothing |
| P14.S2.R35 | `GlobalTheory.Fc.objCP_of_recExP` | EXACT | hypothesis (i) = `LevelPrime` (`ModRow`, `NormOne`), conclusion = `withObj (ptO QO)` | nothing |
| P14.S2.R32 | `GlobalTheory.T.existsObjects_of_admissibleTwistDatum` | EXACT | same statement | nothing |

### P14_S3_a.tex

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| P14.S3.R02 | `Formalism.MainNotions.designExists_of_choices` | EXACT | constant 12 of D_Gamma checked in `dGamSize_of_dvd` | nothing |
| P14.S3.R02a | `Formalism.L2.Top3.designChoices_upN` | EXACT | | nothing |
| P14.S3.R02b.L1 | `Formalism.MainNotions.Ext.Lw.splitsF_g_all` | EXACT | `SplitsF` = f primes above, each with residue field of p elements | nothing |
| P14.S3.R02b.L2 | `Formalism.MainNotions.Ext.Lw.mu0Tie_of_sym` | DEVIATION | hypothesis stronger than Lean: print "a self-dual tied datum (cref R30b)" (a record that R30b does not define), Lean only `ColsTiedSym D` | hypothesis restated as the tied symmetric column forms, with the self-dual tied datum as the special case |
| P14.S3.R02b | `...second_chern_linked_closed_rank_ties` | EXACT | x_0' = max(x_0, x_F + 1), eps_1 = 1, zero threshold as in the Lean proof | nothing |
| P14.S3.R02c.L1 | `...HarishChandraReduction.column_stabilisers_trivial` | DEVIATION | print restricted to points P_{x,i}, x > x_F, of a family; Lean: any point with level data | hypothesis restated for a point with level data |
| P14.S3.R02c | `...HarishChandraReduction.chosenProviso_min` | EXACT | | nothing |
| P14.S3.R02d | `GlobalTheory.ThinScaleLiterature.litThin` | EXACT | (Z1), (Z2), (Z3), (E), (W) compared clause by clause with `adm6`, `adm7`, `adm11`, `psi0`, `ZerosBelow`, `ZerosNear` | nothing |
| P14.S3.R02e.L1 | `...ShortIntervalPrimes.condE_holds` | EXACT | | nothing |
| P14.S3.R02e.L2 | `...ShortIntervalPrimes.small_no_zero_le` | EXACT | | nothing |
| P14.S3.R02e.L3 | `...ShortIntervalPrimes.zeroFreeE_of` | DEVIATION | print states the composite `zeroFreeE_of` + `realNoExcE_of` + L2 with the constant fixed to min(c_LP, c_0(B)); the first root is for any c with (Z2), (Z3) and has `RealNoExcE` as hypothesis | general form added to the statement; Ledger remark; **needs proof repair** (reorganisation only) |
| P14.S3.R02e.L4 | `...ShortIntervalPrimes.zero_sum_core` | EXACT | | nothing |
| P14.S3.R02e.L5 | `...ShortIntervalPrimes.psi_thin_core` | EXACT | | nothing |
| P14.S3.R02e.L6 | `...ShortIntervalPrimes.l21a` | DEVIATION | print assumed the integrability of Psi_chi(z) z^-2 on [y, inf); Lean proves it (first half of the conclusion), with no hypothesis | statement now asserts integrability and the identity; Ledger remark; **needs proof repair** |
| P14.S3.R02e.L7 | `...ZeroFreeRegionGL2.nonvanishing_of_hypothesis` | EXACT | correctly proved stronger form: range of L up to 8 x^(eps/5) log^2 x (Lean: 2 ...), bound for the integral of the absolute value (Lean: absolute value of the integral, with integral = 0 for non-integrable functions); proof re-checked line by line | nothing |
| P14.S3.R02e | `Formalism.MainNotions.chosenThin_closed` | EXACT | | nothing |
| P14.S3.R03 | `GlobalTheory.Top.designExists_of_tuSize_aux4n_litThin` | EXACT | `MinkDiv ->` and `LitThin` discharged by A.3.5 and R02d (both theorems of the archive) | nothing |
| P14.S3.R03a | `GlobalTheory.T.hTu_cTmin_of_genusMass` | DEVIATION | the two hypotheses of the Lean statement (`forall D, MassRatioUnderVolume D`, `forall D, GenusMassAt D 2`) were not in the printed statement; the first is, in the archive, only available under `SiegelWeilUnitaryConvergent` | hypotheses (U), (G) added to the statement; remark after the proof rewritten |
| P14.S3.R01 | `Formalism.MainNotions.log_minkM_fN` | EXACT | n >= 1 instead of all n (the case n = 0 of `log_minkM_le_two` is the convention log 0 = 0; correctly not carried) | nothing |
| P14.S3.R01a | `GlobalTheory.EX.DC.q0H` | DEVIATION | (e): "infimum of the admissible values" without the convention inf of the empty set = 0 that the Lean definition (`sInf`) carries; cross-reference to P14.S2.R32 for the canonical instance was wrong | (e): convention stated, reference replaced by (A5) of P3.S4.R08a and R30ac (a) |
| P14.S3.R01b | `GlobalTheory.EX.DC.ObjC` | EXACT | (a) = `ObjC`, (b) = `withDuty`/`admW`, (c) = `withObj`, (d) = `KitCPW`, (e) = `DC.cls`, `QD`, `clsP`, (f) = `ExD`/`ExS` | nothing |
| P14.S3.R05 | `GlobalTheory.EX.exists_injective_words` | EXACT | correctly proved stronger forms (explicit thresholds, explicit weights) | nothing |
| P14.S3.R06 | `GlobalTheory.EX.DC.kit_of_points` | EXACT | | nothing |
| P14.S3.R07 | `GlobalTheory.EX.exists_famP_of_kits` | EXACT | `cOut.set 15 Cpde` is `cOut` (entry 15 of `FC.cOut` is `Cpde`) | nothing |
| P14.S3.R07a | `GlobalTheory.EX.G4.wClosed` | EXACT | windows `winA`, `winB`, `Nstar = 2 n delta_1`, `WReq` agree | nothing |
| P14.S3.R07b | `GlobalTheory.EX.weightWindowRequirement_host_of_point` | DEVIATION | Lean has the hypothesis `Std C` in both roots (unused in both proofs); print had "a package" | "standard package" restored, with a note that the proofs do not use it |

## Details for the deviations

**P14.S2.R31n.L2.** Lean: `ZeU S := forall K (q : WPt S K), Formalism.L2.Rows.ZetaCompatible (q.w.D q.Z)` with
`ZetaCompatible D := forall u mu c, (forall phi F, F in V0 mu -> perCol u mu phi F = c * Bu u phi (iota mu ((Qsp mu).starProjection F))) -> (exists phi F, F in V0 mu and perCol u mu phi F != 0) -> zeC u mu = c`.
In `Formalism/LocalRingCardinality/DataRows.lean` (lines 184-217): `iota mu : Amb mu ->l[C] EE` is the tower composite, `V0 mu = range (eOp mu)`, `Usp mu = V0 mu inf ker (iota mu)`, `Qsp mu = V0 mu inf (Usp mu)^perp`, `zeC u mu = embLL (ze u mu)`. These are exactly iota_mu, V_0(mu), U_mu, Q_mu of P3.S4.R01b (c) and P3.S4.R15 (a) and sigma_0(zeta_{u,mu}) of (R7). The printed sentence "these four objects are data of the rows stage, not unfolded in this paper" was replaced by these definitions (iota_mu is defined on all of Amb_mu, not only on Q(mu)).

**P14.S2.R35a.L1.** Lean: `forall eps c kappa, 0 < eps -> 0 < kappa -> exists x0, forall s, s.eps = eps -> x0 <= s.x -> x^c <= exp(x^(eps/8)) and x^c <= X'^kappa and x^c * X' <= b^kappa and b' * x^c <= b and b^(1-kappa) * x^c <= b' and (forall n, 1 <= n -> n <= x^3 -> b^(1-kappa) x^c <= w''(n) and w''(n) <= b' and X''(n) = x n X') and exp(c x^(eps/5) log^2 x) x^c <= X'^kappa`. Printed (a): `x^{A_1} X_flat^{A_2} <= b` for `x >= (3A_1/eps + A_2 + 1)^{3/(2 eps)}` (true, proved, used by R35a.L2, R35a, R35d, R35e with its explicit threshold, therefore kept). The Lean statement is now part (c) (the identity X''(n) = x n X' is the paper's definition of X_flatflat). The Ledger remark records that comparisons 3, 5, 6 follow from (a) and that 1, 2, 4, 7 are not proved in the text. The second root `explicitRanks_basic_bounds_large_scale` is P2.S4.R01c (a) in full; (b) is a selection with a smaller explicit threshold (its proof was re-checked).

**P14.S2.R35b.** Lean conclusion: `... and D.host.T2 = P.H.T2 and ... and D.host.u0.val = P.H.u0.val and (forall l, (G.hP D l).val = (hPH P.H l).val) and ...`. `T2 : Finset Nat` is the second set S_2 of P2.S5.R05 (c), not the thick set {z a_0 + v_0}; `hP D l` is defined for every natural l (a `Classical.epsilon` choice). The definition of "comes from" (R30da (b)) already reads this way; (iii) now agrees with it.

**P14.S2.R35c.L2.** Lean hypotheses: `hfull : forall x, exists n != 0, n • x in MramL D u`, `hT : forall w, resChar w = T_u -> exists n != 0, (forall x in MramL, nuIn u (n•x) in Nlam D u w) and forall x, nuIn u x in Nlam -> InLoc (plEq w) MramL (n•x)`, `hS` (the ledger conditions at the gate places). No `RecOK s C cD D`. The printed proof uses exactly these two clauses, so it is unaffected.

**P14.S3.R02b.L2.** Lean: `mu0Tie_of_sym {D} (C : ColsTiedSym D) (u) : Mu0Tie D u`. The self-dual tied datum (`TiedDataSAlt ex`) enters only through its field `cols` in `rankTiesF_of_C2S_alt`. The printed proof already says that only the column forms are used.

**P14.S3.R02c.L1.** Lean: `column_stabilisers_trivial (D : D7) (Lv : LevelData D) : GBig D -> forall u, (D.mem u).C.StabZero`, `GBig D := exists i, 2 * f * k < g i - 1`. No family.

**P14.S3.R02e.L3.** Lean: `zeroFreeE_of (hc : 0 < c) D (h6 : adm6 D Cq c) (hcond : CondE D) (hre : RealNoExcE D c) : ZeroFreeE D (min c (1/400))`, with `RealNoExcE D c := forall chi host, real, 3 <= N, forall b, 1 - 1/400 < b -> b < 1 -> 1 - c / log(NE * 3) <= b -> L(chi, b) != 0`; `realNoExcE_of` derives `RealNoExcE D c` from `RealBoxE D`, a no-zero statement for moduli <= 8 oddQS and `RealClassE`. The printed lemma was the composite at c = min(c_LP, c_0(B)); it is true and proved. The general form was added; the Ledger says how the printed proof covers it.

**P14.S3.R02e.L6.** Lean: `l21a chi (hp : chi.IsPrimitive) y (hy : 1 <= y) : IntegrableOn (fun u => psi0 chi u / u^2) (Ioi y) and gChi chi y = -y * integral over Ioi y of psi0 chi u / u^2`. The printed proof assumes the integrability (first paragraph and both dominated-convergence steps). The use in R02e is not affected (integrability comes from L5 and L7 there).

**P14.S3.R03a.** Lean: `(forall D, MassRatioUnderVolume D) -> (forall D, GenusMassAt D 2) -> forall Q Lk, Row Q Lk fun A _ => R1.H_hTu (fun _ y => cTmin y) A`. `GlobalTheory.genusMassAt_two` proves the second hypothesis outright; `GlobalTheory.VolRatioFromSiegelWeil.volumeRatio : SiegelWeilUnitaryConvergent -> forall D, MassRatioUnderVolume D` proves the first only from the Siegel-Weil statement. The printed statement had neither hypothesis (only a remark after the proof). `cTmin y = max 11 (16 + 3 * max 5 (y + 1))` agrees. The printed conclusion (for every selection for the trivially true property, every slot and linkage, without largeness) is the form the Lean proof establishes (`Row.of_sel`, `Closed.of_class`) and implies the `Row` statement.

**P14.S3.R01a.** `Arith.ins B K Ce` has `kapI := sInf (Loc.kapISet ...)`, a set of reals `>= 0` that may be empty (`sInf` of the empty set is 0), and `ep p = ceil (Ce * f * k^2 * logb p a)` with `Ce = 1` in `WOK`. P3.S4.R08a (A5) states the convention; (e) now refers to it. The reference "P14.S2.R32" (the member theorem under its second name) did not define the canonical instance.

**P14.S3.R07b.** Both `weightWindowRequirement_host_of_point` and `wreq_of_wok` read `... (u0 : Nat), Std C -> Val C cD ch p.L -> p.From H a b c u0 -> CanonInst p.ta.Gx -> ...`; the proofs bind `Std C` to `_`.

## Proofs to repair (Ledger remarks added)

1. `P14_S2_o`, P14.S2.R35a.L1 (c): comparisons 1, 2, 4, 7 of the Lean statement are unproved in the text (rem:P14.S2.R35a.L1.ledger).
2. `P14_S3_a`, P14.S3.R02e.L6: unconditional integrability of Psi_chi(z) z^-2 on [y, inf) is unproved (rem:P14.S3.R02e.L6.ledger).
3. `P14_S3_a`, P14.S3.R02e.L3: the proof is written for c_2 = min(c_LP, c_0(B)); it has to be split into the general step and the verification of its hypothesis (rem:P14.S3.R02e.L3.ledger). Content is all present.

## NOT CHECKED

Every result received a verdict from its first root, but the following parts were not compared with Lean:

- The definitions of other files that these statements cite were taken as printed: P14.S2.R30a to R30da, R31a, R31b, R31c, R31d, R31f, R31k, P14.S3.R00a, P3.S4.R03/R04 ((V2), (V3), (V4)), P2.S5.R05a, P7.S7.R13c. In particular: `RecordCompatibleExtended`, `BundleCondition`, `BundleWitness` against R30ba / R31b (d); `HostGood` against "good host"; `IsCharED` against "host character"; `Boxes_at`, `BoxE`, `QDRows_at`, `ThickSetLowerBound`, `ChBad_at`, `ChQD_at` against the clauses of R00a; `Arith.Loc.Cand`, `Arith.Loc.Sig` against R13c; `HostExW` against "host supply".
- P14.S2.R35 and R35e, paragraph "Thresholds": the values of K_0', c_1', c_2' agree with the Lean proofs read (`and_q0Pt`, first 34 lines; blueprint note for `objCP_and_of_recExP`); the paper's x_3(eps) replaces the Lean threshold of `windowsAt_of eps C` and rests on the paper's own proof, of which only the two size estimates were re-checked.
- P14.S3.R02c: the explicit x_0 = max(x_0', 3, x_F + 1) (Lean proof: max(x_1 + 1, x_2)); `idxColLoc` against the index [GL_k(F_g) : N_k].
- P14.S3.R02b.L2 / R02c: that d_u of the paper is `finrank (D.mem u).A.Mu0` in the rank tie and `D.duS u` in the proviso.
- P14.S3.R02a: `TameDistinctF` against (w2).
- P14.S3.R07: "every point of the family is a point of some kit" was read off the shape of the Lean conclusion (two transfer clauses), `famOfKits` itself was not read.
- P14.S3.R01b (o1): the formula for `lJ L`.
