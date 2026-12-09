# Referee report: P7_S7_i (units P7.S7.R13d, P7.S7.R13e, P7.S7.R41)

File: `paper/tex/sections/P7_S7_i.tex` (writer's draft, 375 lines; backup of the draft in
`paper/tex/build/scratch_P7_S7_i_referee/P7_S7_i.before_review.tex`).
Rules read: STYLE RULES W1 to W12, CONVENTIONS C.1 to C.4. Lean read with `rhq.py sig/src` (details per unit).
Findings below describe the writer's draft BEFORE repair. Severity: blocker / major / minor.

Summary: no blocker; two major (F1: wrong dependence of the constant of R13d; F10: the non-negativity of Sig in
the proof of R13e (a) is justified by a property of the family's own gain instance, not of the arbitrary admitted
instances of the statement); thirteen minor.
All three units present, in file order, labelled `res:<id>`, with `\Origin{F}` and `\Lean` lines; all 226 Lean
names of the `\Lean` lines resolve in the index. Build of the draft (`--name P7_S7_i_ref`): OK, 21 pages,
0 undefined control sequences, 0 multiply defined labels, 69 undefined references (all to other chunks),
8 overfull boxes > 10pt (max 21pt).

---------------------------------------------------------------------------------------------------

## Unit P7.S7.R13d (Prime-by-prime gain link). Verdict: MAJOR

Lean checked (PROOF-READ unless said): `AuxBlock8.Pf.stmtF` (= `stmtF_of_stmtEF Fm (stmtEF Fm)`),
`stmtF_of_stmtEF`, `stmtEF`, `stmtEF_of` (delta(x) = x^(-eps/2), C taken from `RemainingCountingStatement`),
`remainingCountingStatement_of_restStar`, `Pf.St.star_fam` (C0 = max (CStar eps K C31) 0; uses adm1, adm5 at
delta = eps/48, family sizes and params), `eventually_adm_of_admFam`, `As.gainBoundAll_add_one_of_gainBoundAllRequired`;
statements of `KudlaFamilyStatement`, `ConclusionOnFamily`, `Conclusion1`, `Conclusion₂`, `admitted`, `adm1`, `adm2`,
`BTT`, `adm3`, `ArchimedeanSignatureMatching`, `adm5` to `adm9`, `HypI`, `UnitBoundLowTerm`, `lowU`, `admG1`,
`TypePrimeSizeConds`, `AdmF`, `Pf.AdmFam`, `Pf.InWin`, `Pf.GainBoundAt(All)`, `Pf.StarAt(All)`,
`Pf.GainBoundConstants`, `Pf.tsum_pos_le`, `Pf.tsum_truncated_shift_le`; definitions `G.lo`, `G.fl`, `G.cG`,
`G.La`, `G.L1`, `G.rG`, `G.KG`, `G.hG`, `G.rho`, `G.rhoB`, `G.InBand`, `G.InBand0`, `G.Cand`, `G.VV`, `G.reps`,
`G.goodReps`, `G.Good`, `G.topsOn`, `G.IsV`, `G.Excl`, `G.partner`, `G.fillG`, `G.al`, `G.gam`, `G.capU`, `G.nP`,
`G.Nv`, `G.Sv`, `G.TTP`, `G.gainP`, `G.tauP`, `G.ioP`, `G.askG`, `G.askP`, `G.g0`, `G.gU`, `G.Pr`, `G.dl`, `G.tv`,
`G.Dp`, `G.IsBaseWeight`, `G.IsDominant`, `G.goodU`, `G.winA`, `G.winB`, `G.box`, `G.meanLoc`, `G.LatInst`,
`G.LatInst.vKge`, `G.vGeLat`, `G.vUnit`, `G.yProd`, `G.lowFE`, `G.NP`, `G.Dl0`, `G.H0`, `G.deltaL`, `G.deltaLTw`,
`G.nuOf`, `GradedWeylDivisibility.nablaL`, `Scale.A` (= 26).

Statement of the definition (Adm1)-(Adm12): checked clause by clause against `admitted`; all clauses agree
(including the five-to-three reduction of `ArchimedeanSignatureMatching`, the two-set quantifier of
`UnitBoundLowTerm`, the 14 conditions of `HypI`, the 9 numerical conditions of `adm6`, and the description of
`H0`/`Dl0`, now confirmed from `deltaLTw` = det(g)^(-lam_last) * comap(rowAct g)(weyl)). The proofs of
Lemmas L2, L3, L4 and of the theorem follow `tsum_pos_le`, `tsum_truncated_shift_le`, `basics`, `gam_facts`,
`gain_bounds`, `sum_dl_le`, `gain_bound_at_of_star` (all five cases redone: 1a, 1b, 1c, 2 and the exhaustion)
and `gainBoundAll_add_one_of_gainBoundAllRequired`; the computations (e.g. (8/5)|T|a/p, the cap interval
[fill+3S_c, fill+c_G], ep + m Sum_VV dl <= m fl) were redone and are correct.

### F1 (major) Wrong dependence of the constant C in the statement of the theorem
The theorem says C "depending only on K and (C31, Ce, Cm)". In Lean, `Pf.St.star_fam` takes
C0 = max (CStar eps K C31) 0 and `remainingCountingStatement_of_restStar` takes
C = max(C0, 3, 2 K_dl1 + (Ce + 1), 4 K_dl2) + 1. So C depends on eps (through CStar), K, C31 and Ce, and not on Cm.
The printed dependence omits eps (and lists Cm). The proof also calls C0 "the constant of R13b for K and
(C31,Ce,Cm)", while R13b (chunk h) states it as C_star(eps, K, C31).
Fix: "a real number C >= 0, depending only on eps, K, C31 and Ce"; in the proof C_star = C_star(eps,K,C31).

### F2 (minor) Hypotheses of R13b not verified; identification of the two loss functions not made
The proof applies R13b (a) "with C1 >= C0" without checking its hypotheses (eventually: size conditions,
parameter record, (adm1) with C31, (adm5) with delta = eps/48, (adm9) with Ce, N_m + 1 <= w_flat), and it uses the
served-orbit inequality "in the form proved in R13b" with lo°, whereas R13b proves it with its own
lo_{C,bo}. The two agree at every candidate (both are defined by the same cases for inert p < X_flat), which is
all that is needed, but this is not said. Fix: verify the hypotheses from admission with delta = eps/48 and
x > x_F (as `star_fam` does), and state the agreement at candidates.

### F3 (minor) Definition of lo° ambiguous when p0 > X_flat
pr°(p) is defined by the three cases p < p0, p0 <= p < X_flat, p >= X_flat; when p0 > X_flat the first and the
last overlap with different values (C r_G b' log x versus 0). Lean `G.lo` tests p < p0 first for pr, and puts
or = 0 unless p < X_flat. Fix: cases "p < p0", "p0 <= p < X_flat", "p >= p0 and p >= X_flat" for pr°;
"p < X_flat" (inner split at p0) for or°; adapt the proof of R13e.L2 (d).

### F4 (minor, density) Duplication with chunk h
Lemma R13d.L2 is R13b.L3 (a), (b) (same Lean roots `tsum_pos_le`, `tsum_truncated_shift_le`); R13d.L3 (a), (d), (f),
(g) repeat R13b.L2 (a), (d), (e) and R13b.L4 (a); R13d.L4 is R13b.L6 (ii); R13b (b) of chunk h states the
conclusion of R13d under weaker hypotheses (same Lean roots `gain_bound_all_of_star`,
`remainingCountingStatement_of_restStar`, `gainBoundAll_add_one_of_gainBoundAllRequired`).
Fix applied here: cut L2 (cite R13b.L3). Kept L3, L4 and the proof of R13d: R13d is the unit that carries the
Lean root `stmtF`, and cutting chunk i's copy while chunk h is under separate review could remove both copies;
the editors should cut R13b (b) and R13b.L6 in chunk h, or L3 (e), (f) and L4 here, but not both.

### F5 (minor) Remark R13d.L1.rem (iii) inaccurate
It says the other clauses "enter through R13b and R13c". (Adm6), (Adm7) enter through R41; (Adm10), (Adm11) only in
the gain link (P7.S8); (Adm1), (Adm5) through R13b; (Adm4), (Adm8) through R13c. Fix: list correctly.

### F6 (minor, W6/C.1.7) Same objects under other names than in chunk h
"narrow band" (chunk h: "inner band"), "in the window" (chunk h: "in the windows"), HypI (chunk h:
Hyp_I, and HypI is the Lean identifier). Fix: use chunk h's names.

### F7 (minor, C.1.6) Lean totality convention in Hyp_I
The condition 8 log(NY) <= La(K) is applied to every good pattern, including N = |T| = 0, where Lean's
`Real.log 0 = 0` is used silently. Fix: state "with log 0 := 0".

### F8 (minor) kappa_I not introduced
(Adm7), (Adm8) use kappa_I(p; n', T, alpha, beta); the notation paragraph lists the functions of P3.S4.R07a (f), (g)
but not kappa_I, which in Lean is the field `X.kapI` of the gain instance (P3.S4.R07a (c); fixed in a family by
(A5) of P3.S4.R08a). Fix: say so.

---------------------------------------------------------------------------------------------------

### F15 (minor, W6) Forward use of lo°
Lemmas R13d.L3 (g) and R13d.L4 use lo°, which the draft defines only inside the statement of the later theorem
R13d. Fix: define lo° in a paragraph before L3 and refer to it in the theorem.

---------------------------------------------------------------------------------------------------

## Unit P7.S7.R13e (Summed forms inside the local package). Verdict: MAJOR (statement correct; one step of the
proof of (a) justified by a result that does not apply)

Lean checked: `PointsLemma`, `WReq`, `cands`, `WeightedPrimeSumBound`, `Pf.FamilyFifthBound` (x0 chosen before the
hypothesis `GainBoundAll`: matches (a)), `Pf.RestT`, `Pf.rest3` (PROOF-READ: uses adm2, adm3, adm4,
`second_estimate_and_mean_along_family`.2.1, `prime_sum_facts_along_family`), `Pf.restT`, statement of
`G5.PrimeSumNumericFacts` (fields n1, n1', n2, n3, n4, n5, n7, n9), definitions `G5.c1` to `G5.c4`, `G5.cfl`,
`G5.thW`, `G5.thS`, `G5.lX` (all equal to the printed ones), `Conclusion₂`, `stmtEF_of`.
Statement: (a) and (b) agree with `PointsLemma` (inside `FamilyFifthBound`) and `WeightedPrimeSumBound`.
Lemma L1: I redid every inequality: the first block (18 C U^7 <= U^20 x^-100 / 10 from (N3)), c2 (N4, N5,
80 log 4 < 160), c3 (1.03 log 4 <= 1.43), c4 (2^-18 + 1/80 <= 1/40), H (<= 3 a x^-17); all correct, and the facts
taken from P3.S4.R25a.L2 are in its statement. Lemma L2 (a) to (e): correct (including the identity
(w_flat - S_c)(1 + theta_S) = w_flat(1 + theta_W) + 3S_c - S_c(1 + theta_W) - 3S_c^2/w_flat). Proof of (a): the case
split (A_3, A_4, P_S, candidates with Sig <= x^-eps or > x^-eps) matches `VV`, `TTP`, `BTT`; the total
(3/2 + 3 + 5/40 + 1/30) U = 4.658 U plus U/40 for p > X'' is correct.

### F9 (minor, W4/W5) The proof of Lemma R13e.L1 is not the formal one, and this is not marked
Lean `G5.Nu.prime_sum_facts_eventually` (340 lines) and `G5.Nu.numT_ev` were only STATEMENT-READ; the printed
verification is the writer's own (powers of U = exp(x^(eps/2)); Lean bounds La(K) through (adm5) with delta = eps/48).
The lemma also states (c1 + c_fl)(X'' + 2) <= ... in one inequality where Lean has n1 and n1' separately (the printed
form is stronger and is proved). The verification is correct (checked), but a unit of origin F whose proof does not
follow the formalization must say so. Also P3.S4.R25a.L2 is stated for the family's gain constants, while K here is
an arbitrary non-negative system; the facts used do not involve K, which should be said.
Fix: one sentence in the proof; evidence updated.

### F10 (major) Non-negativity of Sig: the cited justification does not apply
The proof of (a) needs Sig(p; a, b) >= 0 at every candidate for the pair (a, b) of the boxes, and justifies it by
"kappa_I is an infimum of non-negative reals or 0 (P3.S4.R26 (c), whose argument applies to every pair of weights)".
P3.S4.R26 (c) rests on (A5) of P3.S4.R08a, which describes kappa_I for the gain instance of a family. The instances
X_{x,i} of R13d/R13e are arbitrary admitted instances (Lean `KudlaFamilyStatement`: for all X); for them kappa_I is the
arbitrary field `X.kapI`. Lean obtains the non-negativity differently: `rest3` takes `hSig0` from
`second_estimate_and_mean_along_family` (.2.1 = `MeanEx`.1), proved by `meanEx_of` from adm8 together with
`numMean_ev` (= R13c.L1) and `restHypI_ev` (= R13c.L2), i.e. (Adm8) applied at every candidate p >= p0 and
t0 in greps(p), once Hyp_I(p, o_p, N_v) holds.
Fix: prove it that way (good pattern since t0 in greps(p); L2 < ceil(1/delta1), 3G' <= x^(eps/4) <= o_p by (M3), (M4) of
R13c.L1; not in the inner band since not in the band and rho <= rho_B; Hyp_I by R13c.L2 with |tp| = N_v by R13b.L2 (f);
kappa_II >= 0 for p < p0), with x0 enlarged by the thresholds of R13c.L1, R13c.L2 and admission at delta = eps/48.
(Note: R13c.L2 is a ledger lemma of chunk h; the Lean route uses the same statement.)

### F11 (minor) Remark R13e.rem: "the thresholds of P7.S1.R02"
P7.S1.R02 has no threshold; its hypothesis N_m + 1 <= w_flat holds eventually by (Adm12). Fix wording.

---------------------------------------------------------------------------------------------------

## Unit P7.S7.R41 (Orbit lattice bounds and the lattice sandwich). Verdict: MINOR (statement and proof correct,
modulo the two declared ledger items)

Lean checked (PROOF-READ): `Formalism.L2.G.linkG_fam_noKer` lines 241-271 (h9 from `weyl_sandwich_of_factors`,
`weylSandwich_of_model`, `Model.modelSandwichG_of_ties`, `expBound_of`; hLP from h6, h7, hS, `hypIAt_ev`,
`hypIIAt_fam`, hCb through `linear_programming_input_of_hypotheses` with `Model.lpBaseChange` and `rho_le_rhoB`),
`Joints.linear_programming_input_of_hypotheses` (88 lines: both cases), `Joints.expBound_of`,
`Joints.fk_logb_ge_one`, `Joints.weyl_sandwich_of_factors`, `Joints.weylSandwich_of_model`,
`gat_ellWt_lamAt_le`, `gat_ellWt_le`, `gat_ell_le`, `columnWeight_spread_le`, `_at_top`, `_off_top`, `_eq`,
`ParameterChoice'.bT_le'`, `SizeData₂.aT_le'`, `Joints.hypIIAt_fam`, `Joints.hypIIAt_fam_of`; statements of
`CornerGLContinuity.OrbitLatticeBounds`, `Joints.StdSubAt`, `LPBaseChange`, `HidaSetting`,
`UnramifiedQuadraticSetting`, `Joints.HypIAt`, `Joints.HypIIAt`, `CbLarge`, `EpDef`, `Joints.ExpBoundG`,
`Joints.wExp`, `Joints.WeylSandwichG`, `Joints.ModelSandwichG`.
Statements: L1 = `LPBaseChange` (fraction fields are part of `HidaSetting`); L2 = `linear_programming_input_of_hypotheses`
with (HI) = `HypIAt` and (HII) = `HypIIAt` (the printed (HII) also lists goodness of the pattern and p < p0, which hold
automatically); L3 = `expBound_of` + `EpDef.le` (e_p(m', lam) = floor((m'+1)m'/2) floor(log_p(l + m')) is `wExp`);
L4 = `weyl_sandwich_of_factors` + `weylSandwich_of_model`; the proposition = the three `have`s. The spread bound
(top: a_t + b_t <= (6/5 + 5/8) a; off top: <= 3 S_c) and e_p <= k^2 log_p a were redone and are correct
((Q3), (Q5), (Q7) of P3.S4.R04a say what is used).

### F12 (minor, W3) Citation of a step of a proof
The proof of L2 justifies N_v(p, t0) = |tp(p, t0)| by "proof of P3.S4.R25a.L1 (b)". R13b.L2 (f) states it. Fix.

### F13 (minor, W7) Ledger remarks: abbreviated Lean names; (HII) is reconstructible
`bc_Hten`, `bc_Vsp`, `dual_mem`, `span_muV_top`, `hypIIAt_fam_of` are not full names. Ledger justification:
(i) LP' under base change (`Model.lpBaseChange` -> `lpAt_dom`, 130 lines, 33 dominated declarations) and (ii) the
index bound of the model sandwich (`Model.sandwich`, `Model.sandwichO`, 66 and 62 dominated declarations) are
genuine proofs not reproduced: justified as ledger entries. (iii) The derivation of (HII) could be reconstructed:
`hypIIAt_fam_of` reduces it to the purely numerical eventual statement `Joints.hypIIAt_ev` (size conditions,
rho <= x^-2 from N_1 <= K_CN log x and rho_B <= x^-2, and (adm1) with the uniform constant of
`TopChoiceBounds.family_uniform_constant_holds`); the ledger should name these entry points and say so.
Keeping (HII) as a hypothesis of (a) is consistent with its consumer P7.S8. Fix: full names, entry points, route.

---------------------------------------------------------------------------------------------------

## Whole chunk

### F14 (minor, W10/format) 8 overfull boxes > 10pt (max 21pt) in the draft build. Fix where possible.

Rules W1 to W12: no forbidden phrases ("one checks", "it can be shown", ...), no em dashes, no Lean identifiers in
printed statements other than HypI (F6), British spelling, no footnotes. Density: apart from F4 the proofs are at
research-paper density; no textbook re-derivation to cut; no proof too thin (R41 (a) is short because its content
is L2, which is proved in full).

## Repair (done by the referee, see REVIEW RESPONSES in the evidence file)
All findings repaired in `P7_S7_i.tex`; for F4 only L2 is cut (reason above). Build after repair
(`--name P7_S7_i`): OK, 21 pages, 0 undefined control sequences, 0 multiply defined labels, 87 undefined references
(all to other chunks; the increase is the new citations of R13b.L1 to L3 and R13c.L1, L2 of chunk h), 3 overfull
boxes > 10pt (max 16pt). Labels used by P7.S8 (`res:P7.S7.R13d.L1`, `.L1.rem` item (ii), `res:P7.S7.R41.L2`,
`res:P7.S7.R41.ledger`) are kept. Not repaired: nothing; dependence on ledger items of chunk h (R13b.L1 for C_star,
R13c.L2 for Hyp_I) is now explicit.

## Tallies (writer's draft)
blockers 0, majors 2 (F1, F10), minors 13 (F2 to F9, F11 to F15); wrong statements 1 (F1); units fully correct 1 (R41).
