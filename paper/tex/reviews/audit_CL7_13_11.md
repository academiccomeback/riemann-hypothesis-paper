# Statement audit CL7_13_11 (30 Nov 2026)

Scope: the 26 results changed or added by the closing editor (closure reports in `reviews/closure/`), in the files
P7_S7_h, P7_S7_i, P7_S7_j, P7_S7_k, P7_S8, P13_S5_c, P13_S6, P11_S5_d. Lean archive read with `rhq.py sig/src/file`.

Totals: 26 audited; 24 EXACT (several of them correctly proved stronger forms, marked "stronger"); 2 DEVIATION; 0 WRONG.
One statement corrected (res:P7.S7.R13a.L4). No proof needs repair. Recompiled: P7_S7_h (0 undefined control
sequences; 78 undefined references to other files).

## Table

| id | first Lean root | verdict | what differed | change |
|---|---|---|---|---|
| res:P7.S7.R13a.L4 | Formalism.MainNotions.G.LatticeSystems.mna_finite | DEVIATION | (a) was stated under "trivial stabilisers and finitely many classes"; `mna_finite` needs only `G.FinClasses`. (b) agrees with `RemainingCountingStatement`/`RestWalk` (TrivStab, FinClasses, VV nonempty, LP' at every v in VV; (W1),(W2),(W6), the two varpi^{t_v} inclusions, card C_B <= (prod kappa_v) dna, p^{D+1}-covering). | Hypothesis split: the lemma now assumes finitely many classes; trivial stabilisers is assumed in (b) only. Proofs unchanged and still valid ((a) never uses trivial stabilisers; (b) uses it in Step 3). |
| res:P7.S7.R41.L5 | Formalism.MainNotions.G.Joints.hypIIAt_fam_of | EXACT | Hypotheses = FamilyWindowLogBound (eventually N_1 <= K_CN log x, `CbLarge`) and "exists C>0, eventually adm1 with C"; conclusion eventually `HypIIAt` with Gx, GK. | none |
| res:P7.S7.R41.L2 | Formalism.MainNotions.G.Joints.linear_programming_input_of_hypotheses | EXACT | adm6, adm7, StdSubAt (incl. frac_O of HidaSetting gives K_s = Frac O_s), LPBaseChange, HypIAt, HypIIAt, rho <= rhoB; conclusion `OrbitLatticeBounds` (ties -> LP' with Nat.ceil of tv, Dp, kapv, 8(Dp+1)). (HII) as printed includes "T is a good pattern", which `HypIIAt` omits but which holds for t_0 in greps(p) (`Good` = `IsGoodOrbit` on `topsPos`): equivalent. | none |
| res:P7.S7.R41a.L12 | Formalism.MainNotions.FormalGroupSystem.Pf.dl_pos | EXACT | (c) = dl_pos (lb_D = diag(w^{-1} on c<r), exponent sum over Fin N with c<r = c<min(r,N)); (b) = dl_indep (symmetric); (a) = Formalism.UG.WeylGLStable specialised to r=n=N (dwAct g = rowAct g^{-1}, all U reached). nu(lambda) with truncation agrees with `nuOf`. | none |
| res:P7.S7.R41a.L13 | Formalism.MainNotions.FormalGroupSystem.Pf.restWeylEdge | EXACT | `RestWeylEdge P` for the Places datum of level j: lattice tuple, IsEdge type i, p^{Ar_i} HtupW(L[v<-L'']) <= HtupW(L). | none |
| res:P7.S7.R41a.L14 | Formalism.MainNotions.FormalGroupSystem.Pf.restBeta | EXACT (stronger) | `RestBeta` also assumes `DworkLemma`; its proof discards it (`intro h5 _ be hbe`). (b) = E0 of inParam be - Gser. (a), (c) added: (a) from sx_unrOK, lawExists (uniqueness of the law), sx_betaHyp; (c) immediate from `Simeq`. | none |
| res:P7.S7.R41a.L15 | Formalism.MainNotions.FormalGroupSystem.Pf.restGc | EXACT (stronger) | `RestGc` gives "exists u with u_s in R_p"; the u produced (restTwoSums_of, line 287: u s = c if odd position, -sigma(c) otherwise) is the printed one and gcCondition_of_twoSums passes it through. mu is a hypothesis in Lean (lambda(mu)=X); (a) asserts its existence (exists_mu) and integrality over Z[varpi'] (true: lambda in Z[varpi'][[X]] with linear coefficient 1). (c) is the binomial regrouping into InClass form. | none |
| res:P7.S7.R41a.L16 | Formalism.MainNotions.FormalGroupSystem.Pf.nm_restNorm_of_place | EXACT | `ea_RestNorm Y` (normed field K', scalar tower K_0 -> K_c -> K', vp^{p^2-1}=p, norm p = 1/p, ball = O_c) and nm_pinv_of_place; (a) = ea_geC_of_norm (geC = O_c(g)); (b) added, true by the ball property. | none |
| res:P7.S7.R41c.L4 | UpperTheory.two_pow_dvd_sub_or_add_one_of_odd_addOrderOf_hP | EXACT (stronger) | Lean is for D7 data; the printed statement is for a raw host (uses only (RH7)). Second clause = Formalism.HC.Frame.ord_le_o_mul_two_pow (Lean `ord` = card A, `o` = index = printed `ord`). | none |
| res:P7.S7.R41c.L5 | sz_eat_identity | EXACT (stronger) | `SzEatI`: some C, x0 depending on all constants, under a parameter record. Printed: C_3 = 45+13|c_6|, x_3(eps, K_dl1, K_dl2), no parameter record. Statement form of (E3) matches. Arithmetic of the constant re-checked (3(12+4|c_6|)+1+8 and 12|c_6|+|c_6|); E_I contains no other constants (P3_S4_a (E2)). | none |
| res:P7.S8.R08.L3 | Formalism.MainNotions.G.sInf_mem_kapISet | EXACT | kapISet: kappa >= 0, LP'(1, Nat.ceil tIf, DIf, kappa, 8(DIf+1)) for every unramified quadratic setting and dominant base weight with slack floor(c_G); KapIDef.mem_Icc gives 0 <= kappa_I <= 1. | none |
| res:P7.S8.R08.L4 | Formalism.MainNotions.G.family_first_bound_of_theorem | EXACT | Same constant inequalities; Conclusion2Family = (C)(K_La, C'_H, C) for all data with (I). Lean threshold comes from KapIDefF (x1+1); KapIDef holds at every x > x_F (Fm.ex), so "every x > x_F" is valid. | none |
| res:P7.S8.R08.L5 | Formalism.MainNotions.G.family_first_lemma | EXACT (stronger) | Lean (a): exists C>0; printed C_31 = C_orb (relies on P3.S4.R25a.L1 (b), not audited here). (b) unconditional as in linkG_fam_noKer (family_orders_first_part with family_order_bound_holds and field_lemmas_except_seven). (c): Lean family_sizes_bound assumes 0 < K_La; printed proof derives La(K) >= x^eps from (Z9). (d) = eventually_sizes_admitted. (e) needs FamilyWindowLogBound, as printed. | none |
| res:P7.S8.R08.L6 | Formalism.MainNotions.G.linkG_at_of | EXACT (family form) | The root is pointwise; the printed lemma is the family assembly used in linkG_without_kernels (lines 234-239): hypotheses (a) Conclusion1, (b) the first two clauses of admG1 (the third is not used by linkG_at_core), (c) NPDescF, (d) MeanKappaBound; the other pointwise hypotheses come from servedGIdx_ev, svBound_ev, nuServed_ev, sizeDataLat_ev and the records (all on the Lean line). Constant 4|C|+1 = 4C+1 (C >= 0). | none |
| res:P7.S8.R09.L7 | Formalism.MainNotions.Lnk.askIsF | EXACT | AskIs with LocalQuadraticParts.ASK (primes <= a_t, InertK, askD as tsum over i >= 1, finite since weights >= 1). Lean threshold max(x_F+1, 3) (numN_at); the printed x > x_F suffices since w_flat >= 500 follows from the parameter record alone (Pf.basics). Cut a_t <= N w_j equivalent to a_t/w_j <= N (w_j > 0). | none |
| res:P7.S8.R09.L8 | Formalism.L2.GlobalTheoryTheory.Loss.windows_ev | EXACT | Lean: e = max(40, C_t+3), K = 1+|C|+|Cb|+Cord; with Cb = Cord = 0 (allowed) K = 1+|C|; printed (W) is the sub-list of `Windows` without beta, Cord, s_0; p_0 <= X_fl is the second conjunct. | none |
| res:P7.S8.R08 | Formalism.L2.G.linkG_concrete5 | EXACT | Closed C GroupCompatibilityFamily -> Closed C Adm2F -> Closed C LinkG. Changed sentence (GC "not unfolded here") is accurate; the "more precisely" clause (delta(x) = x^{-eps/2}, constant 4C+1) rests on the printed R13d. (GC) uses notions not defined in the paper, as the statement and res:P7.S8.R08.gc declare (pre-existing, ledger items L1-L3). | none |
| res:P7.S8.R08.gc | (remark; Lean line of records) | EXACT | All 16 Lean names on its line exist; the claim that the proof uses (GC) only through (E), (S), (N) of R08.L2 matches Step 1 of the proof. | none |
| res:P7.S8.R09 | Formalism.L2.GlobalTheoryTheory.Loss7.losses_of_small_share_weight | EXACT (stronger) | Lean: exists C >= 0 (proof: 3|K|+13, K = 1+|C|+Cord); printed C_loss = 3|C|+13 from the printed R09.L4 bound (3 max(C,0)+10) U (R09.L4 not in scope). Hypotheses ChosenTT, ChosenBadp, LinkG, small-share ChW_at, conclusion Loss_at with e_L = 0: as printed. | none |
| res:P7.S8.R09.L6 | Formalism.L2.GlobalTheoryTheory.Loss7.loss_setting_family | EXACT | Statement unchanged (proof citations only). Ps = PsAt (bndP = max(floor(a+a/(kx^13)), floor X'')+1), cl = clAt, lo/fl = ldAt; Lean also assumes ChBadp_at, ChW_at and TT nonempty and then also gives (H7), (H8); the printed (c) excludes exactly those inequalities; T nonempty is a separate premise of R09.L4. | none |
| res:P13.S5.R11.L9 | GlobalTheory.T.leafMinimalMass_of_setAt | EXACT | Changed item (viii) only: its hypothesis is now word for word the conclusion of GlobalTheory.ArchGrid.arch_grid (= GlobalTheory.T.archimedeanBound_bottomPairs_norms_grid): z_A, z_A' : Fin m x Fin m -> L, exists delta, t_0, bottom pairs at mu_0 (condE, level levQ) with norms sigma(z), bound = b_A of P13.S5.R13 with Bw = maxWt, c_S = log Q_G, L = log b, N = bigN. The Lean root of (viii) (arch_tie_of_setAt_logDeriv) instead carries ArchSt and BotSmall, unused; its proof feeds exactly this grid statement (line 17). Items (i)-(vii), (ix), (x) unchanged since the earlier exact verdict and not re-audited. | none |
| rem:P13.S5.R11.order | (remark, no Lean line) | EXACT | P14.S4.R14b (defines the point and the 17 point conditions) and P14.S2.R05c exist; the proof of R05c cites no P13.S5.R11 result; Lean name toricRatioConjugates_of_transport exists (hypothesis TwistedTransport). | none |
| res:P13.S6.R04.L3 | Formalism.MainNotions.AuxBlock8.Pf.gain_bounds | EXACT | ParameterChoice, K.Nonneg, InWin (a <= a_t <= a + a/(k x^13), b' <= b_t), any prime p, j in lifts: 0 <= gainP <= 4|TT| a/p. Standard weights: inWin_sizeData. | none |
| res:P13.S6.R04.L2 | Formalism.MainNotions.DIV.HookProducts.Row4C.gauge_form_bound_of_uniform_size | EXACT | Changed clause (c): hypotheses now K.Nonneg and ParametersFill (= ga_le_at's hK, hF); the bound 80 Psi^4 b is the printed derivation from R04.L3 and P1.S4.R08, valid (the Lean bound 16 m|TT| a log(X''+1) has another shape). | none |
| res:P11.S5.R10b.Scope | (remark, no Lean line) | DEVIATION (declared) | Content accurate (ThetaLocalInputsAlt has fields gal = CuspUAlt, car = CarUAlt; LinkedInputs = LinkedData + LinkedDataNamed with the seven fields listed; PointConditions' = RowsAAlt, RowsB, RowsC, TypeNZRec, rank). But Lean identifiers stand in for definitions: "the prescribed number of jumps is Formalism.MainNotions.N.JumpsCard", `hypO`, the named fields of LinkedDataNamed. The remark says so itself. | none: unfolding is a statement-pass task (closure STILL OPEN: "printed at one level of unfolding only"), not a minimal correction |
| res:P11.S5.R10b | GlobalTheory.T.theta_conditions_of_inputs_of_jumpsCard | EXACT (at the declared level of unfolding) | ThetaLocalInputsAlt (15 fields = the printed list incl. the two Galois inputs), HarishChandraFinite, CuspRapidDecay, forall hL : RecTExists, LinkedInputs hL D, JumpsCard -> PointConditions' D; (e) = `rank : forall L, TwistedPlaces.adm3 L`. Its notions are those of the Scope remark (see above). | none |

## Details for DEVIATION results

### res:P7.S7.R13a.L4 (P7_S7_h.tex)

Lean:
```
theorem mna_finite (G : GAtP p) (h2 : G.FinClasses) : Module.Finite G.O G.Mna
def RemainingCountingStatement (G : GAtP p) : Prop :=
  G.TrivStab → G.FinClasses → ∀ VV t Dd cStar κ, VV.Nonempty → (∀ v ∈ VV, LPprime … (t v) Dd (κ v) cStar) → RestWalk G VV t Dd κ
```
`mna_finite` (first root, clause (a)) has no trivial-stabiliser hypothesis (its proof `mna_finite_of` uses only the
finite set of class representatives and equivariance). The printed lemma imposed "trivial stabilisers" on both clauses.
Correction: "Let $G$ be a local gain datum with finitely many classes. Then: (a) …; (b) assume in addition that $G$ has
trivial stabilisers, and let …". The proof of (a) does not use trivial stabilisers; the proof of (b) uses them in Step 3,
where they are now a hypothesis of (b). No ledger needed.

### res:P11.S5.R10b.Scope (P11_S5_d.tex)

Lean: `JumpsCard : Prop := ∀ i a (r : G H.E N.Om →* GL (Fin a) (Qbar (N.l i))) w τ, w ∈ placesOver H.E (N.l i) →
InducesW N i τ w → A.IsdRW i r w → Multiset.card (A.jumpsW i r τ) = a`, where `IsdRW` and `jumpsW` are fields of the
datum `A : NAut N` of the point (DataN.lean 684-685); `LinkedDataNamed` has fields `hypO : SumRepresentations.hypO D`,
`c1`, `bc`, `lam`, `isot`, `ser`, `typeNZ`. The remark gives these notions by their Lean names (JumpsCard, hypO) or a
one-level description, so a Lean identifier stands in for a definition. This is declared in the remark, in
res:P11.S5.R10b.Ledger and in the closure report (STILL OPEN). Not corrected: a faithful unfolding requires describing
the abstract Galois-side datum `NAut` and the named conditions, a statement pass beyond a minimal change.

## Points not checked in this batch (NOT CHECKED)

- res:P13.S5.R11.L9: items (i)-(vii), (ix), (x) (unchanged since the earlier exact verdict).
- res:P7.S7.R41c.L5: the individual size-condition citations (Z1), (Z3), (Z5), (Z10), (Z11), (Z14), (Z17), (S13), (S17)
  in Steps 1, 3, 4 of its proof (the statement, the E_I formula and the arithmetic of C_3 were checked).
- The stronger forms that rest on results outside this batch: R08.L5 (a) on P3.S4.R25a.L1; R09 on the bound of
  R09.L4; R08's "more precisely" on R13d.
