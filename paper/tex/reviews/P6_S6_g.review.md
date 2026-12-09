# Referee report: chunk P6_S6_g (units P6.S6.R43e, P6.S6.R43f, P6.S6.R43g, P6.S6.R44)

File reviewed: `paper/tex/sections/P6_S6_g.tex` (writer's draft, 16 pp). Evidence: `P6_S6_g.evidence.md`.
Build of the draft (`--name P6_S6_g_ref`): OK, 16 pages, 0 undefined control sequences, 30 undefined references (other chunks / Appendix A), 10 overfull boxes (max 65pt).

## STATEMENT AUDIT

| id | first Lean root (own \Lean line) | verdict | what differed |
|---|---|---|---|
| res:P6.S6.R43e.L1 | `Formalism.L2.SG.Pf.WuDec.measurable_nuLocX` | EXACT | Lean: measurability, S_v-invariance (`nuLocX_inv`), `nuInf_le_prod`. The text adds the lower bounds `>= 1`, proved correctly (singular values, abs det = 1). |
| res:P6.S6.R43e.L2 | `Formalism.L2.SG.Pf.WuDec.norm_Wloc_inv` | EXACT | (a) `norm_Wloc_inv` + `exists_Wu_ne`; (b) `locEquiv` (matrix `matW` = Gram matrix of the frame, checked); (c) `locReprod_scalar` (exists c != 0, integrable, integral = c W). |
| res:P6.S6.R43e.L3 | `Formalism.L2.SG.Pf.WuDec.quotProdX_of` | DEVIATION (minor) | Lean `QuotWit`: measures `nu_l v` on G_v (not on the quotient), mu_S supported on and left-invariant under N_vH_v, Weil formula, product formula for N_vH_v-invariant F_v, C in (0,oo). Text: G_v-invariant Radon measures on S_v\G_v (G_v-invariance is not in Lean; it is proved in the text by Weil's theorem). Equivalent for the integrals used (all integrands S_v-invariant); stronger form, own route, declared. |
| res:P6.S6.R43e.L4 | `Formalism.L2.SG.Pf.WuDec.coefWeighted_of_gap` | EXACT (a), (c); NOT CHECKED (b), (d), (e) | (a) = `CoefWeighted X` (exponent N_1, opn, muG) under GapHyp: exact. (c): checked against `GapAtLeast` / `gap_at_least_of_low_gap` (opposite-sign pairs) and the numeric `16 r^19 >= 120 n^3`. (b): `pv_conv` not opened (identity re-derived by me, correct). (d), (e): Lean statements live in the Cayley model (`WlocExists`, `BesselOfW`) and are transported (`locUniq_gen`, 182 lines); transport not re-verified by me line by line. |
| res:P6.S6.R43e.L5 | `Formalism.L2.SG.Pf.WuDec.LS.local_scalar_reduction` | EXACT | `LocScalarStep`: every c != 0 with the scalar reproduction property is 1. |
| res:P6.S6.R43e.L6 | `Formalism.L2.SG.Pf.WuDec.BM.local_uniqueness_reduction` | DEVIATION | Lean `LocUniqStep` is for EVERY continuous W with the equivariance (b), reproduction by ph_v and 0 < int ||W||^2 < oo; the text states only the special case W = W_{u,v} (fault (c)). |
| res:P6.S6.R43e | `Formalism.L2.SG.Pf.wuDecayOfGap_of_uniqGap` | EXACT | `WuDecayOfGap`: forall D, GapHyp D -> forall X, WuDecay X and Integrable ph. GapHyp (r >= 1801, j+1 < m 0-indexed = 1 <= j < m 1-indexed), nuInf, N1 (Finset.sup of qAt), WuReprod, WuWeighted all unfolded and matched. The hypothesis UniqGap of the root is discharged by R43d (earlier). |
| res:P6.S6.R43f.L1 | `Formalism.L2.SG.PoincareInHH.Cut.nfinGroup_holds` | EXACT | `NfinGroup`, `NfinConj`, `kset_of_conj`, `KsetSplit`, `UnipotentConjugateInLevel` match (1)-(5). |
| res:P6.S6.R43f.L2 | `Formalism.L2.SG.PoincareInHH.PoincareSetting.PhWellDef` | EXACT | Lean for xi = W_u(y_inf); text for all xi (stronger, proved). |
| res:P6.S6.R43f.L3 | `Formalism.L2.SG.Closed.fold_L2_first` | EXACT | `PoincareSeriesFinite`/`MemLp`: `IsFoldDatum`, `mult` (sup over y of encard), `multiplicityLIntegral`, `IsRightTransversal`, `poinc` (tsum) unfolded. Text adds the explicit bound a m(x) Q. |
| res:P6.S6.R43f.L4 | `Formalism.L2.SG.PoincareInHH.PoincareSetting.PhProps` | EXACT (a)-(d); DEVIATION (minor) (e) | (e): Lean `FoldOK` asserts the finite multiplicity integral for EVERY fundamental domain of S^rat(u); text for one F_u (sufficient for its uses). |
| res:P6.S6.R43f | `Formalism.L2.SG.Pf.foldOKC_holds_of` | DEVIATION | (i) The printed proposition is the composite of `FoldOKC` (first root; its conclusion `FoldOK` is printed as L4 (d),(e)) and `InHHC`; acceptable. (ii) The hypotheses: Lean needs `LevelSubgroupCharacter` and `LevelSubgroupNormalized` (K(g) in K_2 with chi_2 = 1 on K(g), K_2 in K, 0 < mu_f(K_2) < oo); the text's list "the level conditions of R43a: K_2 a measurable subgroup of K_f of positive measure, chi_2 multiplicative, abs = 1" drops K(g) in K_2, chi_2|K(g) = 1 and mu_f(K_2) < oo (fault (b)). |
| res:P6.S6.R43g | `GlobalTheory.MiTop.botRel_of_pin_of_mem_center` | DEVIATION (WRONG root) | The printed statement is the PerLaw (`GlobalTheory.Core.Mi.perLaw_holds` / `SBes.PerLaw`), not the first root (the bottom relation `BottomRelation W z d` for real packages): fault (c). Within the PerLaw: (1) missing hypothesis `h : X.B.I = instOf D` (the setting's unitary group datum is the standard one of the point); (2) "standard additive character" undefined in the chunk, sign not stated (Lean `IsStdChar D psi (-1)`: psi_inf(x) = exp(-2 pi i sum x_v)); (3) the "Bessel datum" is redefined and differs from Lean `SBes` (adds "L contains z_u", "hyperbolic span of {e_a,f_a}", "total mass one" for A; omits cocompactness of A; Lean has only a volume datum on A and a unit datum on N); R13(f) already defines Bessel data and P_B. The period convention (flagged unchecked by the writer) is correct: `BesLev.per` = `MixPer.besPer`, integrand phi(h) f(n emb(h)) conj(psiBes n), no conjugation on phi. |
| res:P6.S6.R44 | `GlobalTheory.MiTop.miStar2_of_bot_lev_fam_served_puNZ` | DEVIATION | Conclusion `MIstar2` = MIDat/MIUnit2/MIid/AuNZ unfolded and matched, except: (1) the letter a_u means both the column dimension (`Dc.a u`: U_u in M_{a_u}, phi in L^{a_u}) and the scalar (`d.a u` != 0) (fault (d)); (2) clause (2) is `fnorm (Xc u v0)` = cnorm(Y^{-1} x) with Mathlib's Y^{-1} = 0 for singular Y; the convention is not stated (fault (a)); (3) dummy letters k (fixed: rank) and x (fixed: scale). Hypotheses `BottomHypotheses W`, `LevelHypothesis W` are not unfolded and are not defined earlier in the paper (only recorded by role in R42.L1 (h)(W1)) (fault (e)); `PuNZ`, family conditions match. |

## Unit P6.S6.R43e: verdict MAJOR

Evidence: `wuDecayOfGap_of_uniqGap` = `wuDecay_gap h BesselNVGap_holds CoefWeightedLoc_holds WlocExists_holds QuotProdK_holds NUnimodLoc_holds local_scalar_reduction`; assembly `wuDecayOfGap_of_steps` (read), `wuReprod_of_loc`, `wuWeighted_of_loc` (read), `local_uniqueness_reduction` (read, lines 393-478), `locReprod_scalar` (read), `local_scalar_reduction` (read, top part). Lemma proofs L1, L2, L5, theorem (a), (b)(i), (b)(ii): correct, computations redone (Schur relation in L4(b): int c(g)c(g^{-1}y) = d^{-1}c(y) directly from orthogonality with a' = sigma(y)w; L5 shear argument; L2(c) constant B/A as in Lean).

Findings:
1. MAJOR. L4(a) proof: presents the weighted integrability with exponent N = 4n^2 sqrt(2(r_S+1)) as a consequence of A.6.8 ("gives integrability against ||g||^N") although the ledger itself says the identification is INFERRED; the actual input is the archive's theorem `CoefWeightedLoc` (proved, `ReciprocityTheory.ChartRestriction.DS.coefWeightedLoc`, dom 57). An inference presented as fact. Fix: state that the step is the archive's theorem (ledger), with the comparison with A.6.8 pending; keep the derivation N_1 <= N.
2. MAJOR. L4(c) is ledgered but reconstructible: lambda_v strictly decreasing, negative signs only at b-positions, so every opposite-sign pair straddles a consecutive b-pair; 16r^19 >= 120 n^3 since n = r >= 1801; genericity with c_a = 4 pi/(g_0 g_1). Fix: prove; ledger only the numerical side conditions of R43d(ii).
3. MAJOR. L4(e) is ledgered but is R43d(ii) after a change of frame Q (e,w,z/sqrt T_u,f) and a unitary P with P^*J_vP = model Gram; A = QP^{-1} lies in G_v, so the model representation is equivalent to sigma_v and w^m = sigma_v(A)w_v; apply R43d(ii) to W^m(x) = W(QxP^{-1}). Fix: write this reduction.
4. minor. L6 is the special case W = W_{u,v} of `LocUniqStep`. Fix: state for every continuous W with (b), reproduction and 0 < L2 norm < oo.
5. minor. L3 reformulated (quotient measures, G_v-invariance added) and proved by Weil's theorem instead of `quotient_product_compact`; acceptable and declared.
6. minor. Preamble: "the representation pi_u of H(u)_inf" (it is a representation of S(u)_inf, trivial on N(u)_inf, R43a (C9)); S_v = N_vH_v asserted without the one-line argument.
7. minor. W7/W5: Lean identifier `gapBig_of_gapHyp` in the proof of L4(a); evidence annotations ("read", "(read)", "read line by line") in printed text (also in R43f, R43g, R44).
8. minor (cross-chunk, to editors). Here ph_v(g) = d_v conj<w_v, sigma_v(g)w_v> (= Lean `phLoc`). R43a (C2) and R43d(ii) in chunk f print d conj<sigma(h)w, w>, which with the paper's convention (conjugate-linear in the first variable) is the complex conjugate. One of the two chunks must change; this chunk agrees with Lean.

Ledger `rem:P6.S6.R43e.ledger`: (d) justified (`WlocExists_holds` := `scWlocExists hcReprodDSm`, dom about 300). (a): see finding 1. (c), (e): not justified (findings 2, 3).

## Unit P6.S6.R43f: verdict MAJOR

Evidence: `foldOKC_holds_of` (assembly of `foldOK_of_steps`), `InHHC` (= ph integrable and FoldOK -> InHH), `InHH`, `PhWellDef`, `PhProps`, `PuLinear`, `Ph`, `IsDec`, `phVal`, `IsReps`, `PuFun`, `Ku`, `psiK` (read). L2 proof checked step by step (correct). L3 (Godement folding) checked: pointwise bound via the bijection (s,delta) -> s^{-1}delta, square integrability via x -> gamma x and the second folding; constants a m(x) Q, aQM <= aM^2 correct. L4 (b), (c), (d) correct (averaging over K_2 with Omega_u = Omega x K_2, a_u = a/mu_f(K_2)). Proposition (i)-(iii), linearity correct; (iv) correct modulo the ledgered interchange.

Findings:
9. MAJOR. The level conditions are restated incompletely (see audit row). Fix: restate exactly as R43a(D): K_2 subgroup, chi_2 unitary character, K(g) in K_2 with chi_2 = 1 on K(g), K_2 in K, 0 < mu_f(K_2) < oo.
10. MAJOR. L1 has no proof ("see ledger"), though (1)-(4) are short: (1) N(u)_f closed under products and inverses (unipotent on the flag spans), psi_{u,f} multiplicative (h(f_a, n(n'-1)nx_a) = h(f_a,(n'-1)nx_a)); (2) h fixes e,f,z; (3) K_2 in K and x_u in K; (4) the projection argument of `kset_split_fwd`/`ksetSplit_holds` using the splitting of L_0 in (C3). Only (5) (`unipotent_in_level_of_psi`, dom 36, plus ~900 lines of congruences) justifies a ledger entry. Fix: prove (1)-(4).
11. minor. L4(e) weaker than Lean (one fundamental domain); sufficient.
12. minor. L3 proof: left Gamma-invariance of P^+ asserted (one-line reindexing as in (ii)).

Ledger `rem:P6.S6.R43f.ledger`: items (2) (`ratLevi_holds` 43, `MultPoly_holds` 379, `iUnfoldAll_of` 45) and (3) (`pserRph_holds` 100 lines, identification of T_inf, R_e) justified; item (1) only for (5).

## Unit P6.S6.R43g: verdict MAJOR

Evidence: `perLaw_holds` (read: `sratFund_holds`, `unfoldedPeriod_eq_integral_besselPeriods`, `inner_poincareSeries_eq_setIntegral_unfolding`), `SBes`, `SBes.colForm`, `SBes.toH`, `RowFun`, `BesLev`, `BesLev.per` = `MixPer.besPer`, `MixPer.besFun`, `Vol`, `VolN`, `CoCpt`, `IsStdChar`, `instOf` (read); `botRel_of_pin_of_mem_center` and `BottomRelation` statements read. The printed proof (standard unfolding, Origin R) is correct in its steps (Ph_T(sy) computation, character tie, K_2-orbit reduction).

Findings:
13. MAJOR. Printed statement is not the first Lean root (bottom relation); the writer followed the sketch and recorded it. The bottom relation is then used by R44 (Step 3) without being stated. Fix chosen: keep the PerLaw (the sketch, census and Origin R all describe it), put its Lean root first on the \Lean line, keep `botRel_of_pin_of_mem_center` listed; editors must decide where the bottom relation is stated (it needs the unfolding of bottom data of the real package).
14. MAJOR. Missing hypothesis: the unitary group datum of X is the standard datum of the point (`h : X.B.I = instOf D`).
15. MAJOR. Standard character undefined here and its sign omitted; use R13(b) (archimedean component exp(-2 pi i sum_tau tau(x)), = `IsStdChar D psi (-1)`).
16. MAJOR. Bessel datum redefined, deviating from `SBes`; use R13(f) Bessel data of level r_S on Y_0 with the three ties `tieN`, `tieH`, `tiepsi` and the period P_B of R13(f).
17. minor. The "convention to be checked" of the ledger is resolved (no conjugation on Phi); close the item.
18. minor. Step 2 uses S(u)_f = N(u)_fH(u)_f (for the left S(u)(A)-stability of the support) without proof; Origin R proof, acceptable with a sentence.

## Unit P6.S6.R44: verdict MAJOR

Evidence: `miStar2_of_bot_lev_fam_served_puNZ` (composition, read), `miStar2_at_realisation_alt` lines 85-140 (read: V = twisted V_0, A = r^{-1} R o U, U_u = matrix of cjv o A o cjv, scalars cj(p), cj(kappa r^{-1} b_0)), `anchor_word_alt` (statement read), `MIDat`, `MIUnit2`, `MIid`, `AuNZ`, `fnorm`, `vw`, `PuNZ`, `BottomHypotheses` (7 fields), `LevelHypothesis` (read at field level). Step 4 matches the Lean assembly.

Findings:
19. MAJOR. a_u used with two meanings in the statement (fault (d)). Fix: scalar renamed alpha_u (as in P14.S4.D07).
20. MAJOR. Inverse convention in clause (2) not stated (fault (a)). Fix: state it.
21. MAJOR. Hypotheses "bottom hypotheses", "level hypothesis" not defined in the paper at this point (fault (e)); statement pass incomplete (ledger (a)). Not repairable in this chunk: needs the statement pass of `BottomHypotheses`, `LevelHypothesis` (Parts XIII/XIV objects).
22. MAJOR. Step 3 asserted in vague form ("agree up to p_u, b_u and c_u(t)"); the displayed identity of Step 4 rests on it; honestly ledgered (dominated subtrees 16, 124). Fix: state the anchor relation precisely (form of `anchor_word_alt`), keep the ledger for its proof.
23. minor. Fixed letters k and x used as dummy variables (C.1, W6). Fix: kappa, xi.
24. minor. "the conjugate-twisted map" undefined in Step 2. Fix: define it (V = c o V_0 o c for the conjugation c of the real structure of the twist, as `Tw.map`), or say it is the archive's twist map, ledgered.

## Completeness, rules, density
All 4 units present in file order (R43e, R43f, R43g, R44), labels `res:<id>`, origin marks and \Lean lines present; split lemmas R43e.L1-L6, R43f.L1-L4 labelled. Density: research level; L3 of R43f (Godement folding) is a standard argument but short and with explicit constants needed downstream: keep. No textbook re-derivation to cut. Too thin: R43f.L1 (no proof), R44 Step 3.

## Repair log
See "REVIEW RESPONSES" in the evidence file.
