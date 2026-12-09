# Evidence for P0_S2_a (Part 0, Section 2, chunk 1 of 2: units P0.S2.R01 to P0.S2.R04c)

Output: `paper/tex/sections/P0_S2_a.tex`. All eight units are definitions (no proof environments). Lean was read with `rhq.py src/sig/file` and `rhx.py find`. Marks: PR = PROOF-READ (body or full definition read and the text follows it), SR = STATEMENT-READ, INF = INFERRED.

None of the eight units is tagged Ready C or D (R01, R01a, R02, R04b, R04c: A; R03, R04, R04a: B), so no STATEMENT PASS was required; every printed statement is free of Lean identifiers (Lean names occur only in `\Lean{...}` lines and the three `\LeanRef` pointers). No unit carries "Split REQUIRED" or a TRACING QUEUE.

## P0.S2.R01 General conventions
- PR: `Formalism.HC.PChar` (4 fields), `Formalism.HC.PChar.ZeroFreeAbove`, `Formalism.HC.ZeroFreeOn`, `Formalism.HC.ZeroFreeAll`, `Deduction.CharFamily` (fields incl. weights `a`, `a_pos`, `adm`), `Deduction.ZeroFree`.
- PR: `Deduction.charFamily_LFunction_ne_zero_of_one_le_re` (the point s = 1 for the trivial character is discharged by Mathlib's `riemannZeta_ne_zero_of_one_le_re`, whose only hypothesis is `1 ≤ s.re`: SR of that Mathlib statement as used).
- Deviations from the sketch (wording, not content): (a) the terminology "zero-free to the right of θ" of Part I (P1.S1.R02) is used instead of the sketch's "zero-free above θ", for consistency with Part I; (b) the sketch's claim "there are exactly two exceptions, both in the skeleton inequality of Part III" is not printed: the written Part III also uses other totality conventions (0^{-1}=0, conventional sums Σ'); the text says instead that every such convention is stated with its statement and gives the two skeleton conventions as examples; (c) complex conjugation of a CM field is written y ↦ ȳ, not c (Part II uses c for the element ((−1,−1),0)); (d) Mathlib's value of ζ(1) is not stated (INF in the blueprint note; not re-read).
- Not in deps, cited for terminology only: P1.S1.R02, P1.S2.R03. Classical facts quoted by name: Davenport, Multiplicative Number Theory, Ch. 5 (primitive characters), Ch. 8, 9 (continuation).

## P0.S2.R01a Conventions that make the size records total
- PR: `Formalism.BasicNotions.wj` (w_0 = w_1 = e_0, w_j = 0 for j > m in Lean; the paper uses 1 ≤ j ≤ m only), `Formalism.BasicNotions.Ranks.rS`, `Ranks.r`, `Formalism.HC.Frame.o` (natural division), `Frame.n0`, `Frame.A0`; rank axioms `two_le_m`, `m_add_three_le_k`, `m_even` (fields of `Ranks`).
- Added: t ≥ k+m+4 ≥ 11 in (iv); the moduli in (vi) (15 and Q_S q d ≥ 2^4 q d, from ν ≥ 2 and 2^{ν+2} | Q_S). Lagrange's theorem for the exactness of o (standard).
- Editorial flag: Part III (P3.S4.R01, already written) numbers the Harish-Chandra entries from 1; this Part numbers them from 0 as the sketch and Lean do. A sentence in (v) points this out.

## P0.S2.R02 Scales, frames, ranks, the three scales of size
- PR: `Formalism.BasicNotions.Scale` (fields x, eps, one_lt_alt, eps_pos, eps_lt, J, one_le_J) and `Scale.ez, ez_pos, ez_le, L, b, a, X', b', w'', X'', A, p0, delta1` (file DataParams₂.lean lines 9-47).
- PR: `Formalism.HC.Frame` (fields e, ord, grp, h0, projection_surjective_field, gen0, zsmul_generator_eq_zero_of_projection), `Frame.A, A0, n0, o, h, a0, Psi, mem_Psi_iff, tau1, tau2, ord_pos, natCard_GG`, `Formalism.HC.Idx` (= Fin), `Formalism.FrobeniusOrbits.HGrp` ((Z/2^{e+2})^×/⟨−1⟩).
- PR: `Formalism.BasicNotions.Ranks` (all ten axioms; `rank_add_five_le : k + m - 1 + 5 ≤ t` is k+m+4 ≤ t) and `Ranks.n, f, r, nV, N, rS, rankY, rankX', sigY0, sigW`; `GlobalTheory.EX.RankVal`, `TOv`, `nWv`.
- SR: `FactROdd`, `FactNEven`, `FactXm`, `FactSigW` (Prop definitions only); the parity and signature facts printed are verified in the text by one-line arithmetic (k, m even, t odd).
- Deviation: the frame homomorphism is written h (as in Part II, P2.S1.R01), not h_0 as in the sketch, because h_0 is the node gap of R04a (7).
- Added: the pointer to P2.S4.R01c (x^{377} ≤ t ≤ x^{401} for x ≥ 1000^{1000}) in words; the sketch's "(5) the three scales" kept as a description.
- Not in deps, cited: P2.S4.R01c (the bound x^{377} ≤ t ≤ x^{401}; a reference, not a logical use). The deps P2.S1.R01, P2.S4.R01a, P2.S4.R01b are cited as the Part II definitions of frame, scale and ranks.

## P0.S2.R03 The four notions
- PR (fields): `Formalism.MainNotions.FamCore` (all fields, lines 71-137), `FamCore.one_le_J`, `FamCore.Windows`, `FamCore.exists_pt`, `artNum`, `wordBits`; `Formalism.MainNotions.FamP` (all fields, ParConsts.lean 31-98); `FamP.cPre, cOut, cMid, cLast`, `TransportedAlt`, `TransportedAlt.le, sup`, `FamP.Large`, `FamP.large_sup`, `FamClass`, `Closed`, `Closed.and`, `Closed.imp`, `TuSize`, `DGamSize`, `DesignExists` (whole file ParamsHeightRankConstant.lean); `ChosenE`, `Chosen` (definitions); `Formalism.BasicNotions.FactDGam`.
- PR (fields): `Formalism.BasicNotions.Host` (lines 39-110), `Host.topPlaces, thickPlaces, IsThin, cls, rdE, v, emb`; `Formalism.HC.HostRaw` (fields), `HostRaw.small` (prime factors of Q_S), `HostRaw.psAt`; `Formalism.HC.HostAx`; `Formalism.BasicNotions.primeClass`; `Formalism.FrobeniusOrbits.NoRel`.
- PR: `Formalism.MainNotions.G.rhoB`, `G.La`, `G.N1`, `G.Nstar`, `G.Consts`, `G.orbitWindowCount`, `G.hG`, `G.rG`, `G.KG`, `G.goodG'` (N_1 is the N_G of P2.S5.R03a with ϑ_ε = 2+8ε); `G.VV` (definition only).
- Named, not unfolded (left to Part III, P3.S4.R09, and Part II, P2.S5.R05, which define them): `Ties`, `GatTies`, `DivX`, `G.Inst`, `G.LatInst`, `G.ParametersFill`, `G.LatTied`, `DV.NuDef` (first line read), `DV.NprimeDef`, `DV.RRDef`, `DV.hExpl6`, `Extra`, `NoGain`, `HostDer`, `HostRaw.PsQ`, `HostRaw.Exact`. The printed text says explicitly that the definition is complete up to these sub-records.
- Disagreements with the sketch, resolved by Lean: (1) the sketch lists the sharing of η_sz, S_c and of growth-instance data in (F8)-(F10) and then says that points with x ≤ x_F carry no condition beyond (F2), (F4), (F7), (F11), (F12); in Lean `eta_eq, Sc_shared, hP_eq, bs_eq, off_eq, kapI_eq, ep_eq` have NO hypothesis x > x1, so the text moves them into (F11), which makes the sentence true. (2) (F19) (J ≥ 1) is not a datum but a consequence (`FamCore.one_le_J`); printed in the text with a pointer; the list therefore ends at (F18). (3) Host: the no-relation condition `second_set_no_relation : NoRel T2 Lw` and ν ≥ 2 (`two_le_e`) were missing from the sketch and are printed in (a6), (a1). (4) λ-windows are printed with Y ≥ max(y,1); this is equivalent to the Lean form `∀ y ∃ Y, y ≤ Y ∧ ∀ x, Y ≤ x → x ≤ Y^la → x ∈ Win` (apply the Lean form to max(y,1); conversely Y ≥ max(y,1) ≥ y), and it avoids real powers of non-positive Y. (5) Thresholds printed as triples; Lean `TransportedAlt` has a fourth component `t` that `FamP.Large` replaces by `True` (said in the text). (6) (F8): `lats0` is printed as "len_MN(u,w) = 0 whenever p_w ≠ T_u and the set VV(p_w) of selected orbits is empty" (G.VV is "goodReps if the prime is a candidate with small signature, else ∅").
- Terminology note (editorial): Part III calls the master datum (`D7`) a "point" and the size data a separate object; the sketch (followed here) calls the pair a point. The text says so. Part III's family definition (P3.S4.R09) numbers its conditions (F1)-(F14) differently from (F1)-(F18) here; the text says so.
- Not in deps, cited: P2.S1.R01, P2.S1.R05, P2.S5.R03a, P2.S5.R07a, P3.S4.R14, P3.S4.R15, P0.S1.R03 (definitional references).

## P0.S2.R04 The hierarchy of parameters
- PR: `UpperTheory.Top.designS` (all 78 lines: ε ≤ min(ε0, 1/53); arbitrary K; (CT2, C8, C5, c6, Cb, K0) from the kit statement; `exists_std_large (thrTu K (cT eps 9)) K0 CT2 C8`; c1, c1' from kits and `szRow_numAt`; c_D = max(c1,c1'); c2, c2'; c_h = max; x0, S, x0'; x_F = max 2 (max x0 x0'); `exists_famP_of_kits`; `setTu Fm (cT eps 9)`; output CH = C.P.CF; `Link`; `setTu_large`).
- PR: `GlobalTheory.EX.exists_std_large` (p ≥ max(1000, K.pre, K0.pre); m ≥ max(1, K.mid(cOut), K0.mid(cOut)) with cOut of `stdConst CT2 C8 p 0 0`; l ≥ max(1, K.last, K0.last)); `GlobalTheory.EX.stdConst` (all values); `GlobalTheory.EX.DC.thrTu` (`l.set 13 t`, i.e. the 14th entry), `GlobalTheory.EX.DC.setTu`; `Formalism.MainNotions.StandardLattice.HarishChandraReduction.cTmin` (max 11 (16 + 3 max 5 (y+1)); value 46 at y = 9).
- PR: `GlobalTheory.Fc.ParEv`, `GlobalTheory.Fc.EvP`, `GlobalTheory.Fc.Par`, `GlobalTheory.Fc.Link`, `GlobalTheory.Fc.validForConstructedPointClasses_eventuallyWorkingClass` (closedness with ε1 = 1 and threshold ⟨0,0,0,0⟩).
- PR (constants part, lines 13-62): `UpperTheory.T3.supplyOfAdmOf` (c, e0 from `fieldChi`; J from `winPairs`; C0 = J + o + 8N; (CT2, C8, c6, Cb) with C0 ≤ C8; C5 = 4; scale set (J, {x : ∃ Y q d e, WinDatum ...})); `GlobalTheory.EX.HostExW`.
- PR (for levels 4 and 9): `Formalism.HC.level_of_tiedWin` (μ = min(Re s − 1/2, 1/2); ε with 0 < ε < ε1 and (eD+eL+7)ε ≤ μ/2; θ0 = 1/2 + μ/2; threshold max(x1, 1)), `Formalism.HC.exists_small_eps`, `Formalism.HC.zeroFreeOn_of_tiedWin_cyc`.
- SR: `GlobalTheory.EX.exists_famP_of_kits` (Fm.x1 = x1, Fm.cOut = C.cOut.set 15 C.P.Cpde, Fm.CTu = C.CTu, Fm.J = S.J, Fm.Win = S.Win, Fm.Co = C.P.Cpde), `UpperTheory.Top.TopG`, `UpperTheory.Top.FamilyClassConnected` (∃ eD eL ε1 ...), `UpperTheory.Top.VWinAt`, `UpperTheory.Comparison₂.level_gm_le_on_family_scales`, `Formalism.MainNotions.DesignExists`, `Formalism.MainNotions.Closed`.
- Not re-verified in this pass (taken from the blueprint STRATEGY and trace2/parameters.md, as the unit note records): level 2 (c_30, c_Ic, and that 𝔄, σ are data of the record), level 8 (the tying constants; only their names are printed, not the formula for K_tie), level 9 (the list of thresholds whose maximum is taken; printed as "at least" these thresholds, consistent with the sketch of P0.S1.R10), level 10 (values from `Val`, `HostVal`, `HCVal`, PR in the statement pass; cross-checked against Part II's printed P2.S5.R05a (G1)-(G4) and the R04g sketch), level 11.
- Disagreements with the sketch: (1) rule (ii) of the sketch says "C_F, c_D, c_h, C_t, c_TO, C_8 enter exponents of polynomial-scale quantities only"; false for C_8, which enters (Q_S q d)^{C_8} (Q_S q d is not of polynomial size), and incomplete (C_p, C_b, C_w, C_Δ, C_Count, C_{h_0N}, C_Y also enter exponents). The text prints the corrected rule of trace2/parameters.md section 8. (2) The slack ε/100 is written θ_Z (the sketch's θ clashes with the θ of R01 (3), of Theorem A and of P0.S1.R10). (3) Level 7 (7b) states explicitly that c_mid depends on m only.
- Not in deps, cited: P0.S1.R10, P14.S3.R09, P14.S4.R15, P2.S5.R09, A.3.5 (Minkowski).

## P0.S2.R04a Notation for the size records
- PR: `Formalism.BasicNotions.HCParam` (fields u, v, b, e, u_gt_v, v_gt_u, u_last_gt, gap_be, gap_eb, e_int, u_half, v_int, b_int); `wj`; D7 fields `eTau, hc, wordFin, u₀, hcW, hcW_base, hcW_v, hcW_b, hcW_e, hcW_first, hcW_last, mem, plEq, val_eq, ram_eq, conj_val, T_level, T_norm, sp_T, cOf, cOf_ne, cOf_eq, T_win, GamP_eq, T_ne_pde, Dstar_eq`; `Formalism.MainNotions.S.Draft.SData` fields `Del, Del_pos, cloud_gap, letter, letter_inj, u_letter`; `Formalism.BasicNotions.ColumnsAtT` (T, T_prime, duStar, duStar_pos, Dstar, Dstar_pos, GamP, one_lt_gammaP), `ColumnsAtT.Xu`, `ColumnsAtT.Tstar`; `ColumnChain` (DGam, DGam_pos, dvd_DGam); `D7.duS`; `DivData` (fields); `Rows.Data` fields (Tau, card_Tau, mu0, muAt, muAt_conj, muTw, muAt_or, Dall, delp, delp_le_one, Dstar, Word); `LevelStarExponents.Nstar, R0, condE, lA, lStar, h0, nW, rhoP, gapS, sgS`; `zBase`; `lw`.
- SR (through Part III P3.S4.R01b, which defines them): `Rows.Data.Aj`, `etaJ` (rational ≥ 0), `shaLen`.
- Disagreements with the sketch: (1) the sketch says η_F > 0; Lean `DivData.etaF : ℝ` has no positivity; printed η_F ∈ R. (2) Letters written lt_l(u) (Part III's notation), not ε_{u,l} (ε is a fixed letter, C.1). (3) Added the condition c_u c̄_u T_u = T_{u°} (`cOf_eq`), omitted by the sketch. (4) d_u is printed as the dimension of the space of forms of level T_u of the member (Lean `duS = finrank Mu0`), the sketch's "dimension of the column space" being imprecise. (5) A_j(w) is defined in Part III's P3.S4.R01b (c), not P3.S4.R15 as the sketch says. (6) A sentence fixes the two uses of τ and of t.
- Not in deps, cited: P3.S4.R01b, P3.S4.R01c.

## P0.S2.R04b Size data and derived totals
- PR: `Formalism.BasicNotions.SizeData₂` (all fields, DataParams₂.lean 76-183) and `SizeData₂.AdmT, gainD, sg, Fo, Ga, Ee, logOm, La, B0, Nc, MAIN, VV, vonMangoldtClassSum, ZeroAbove, TuGe, sz, lwP, lifts`; `dlogL`, `chiK`, `phF`, `sizeBudget`, `budgetNc`, `bSize`, `rankBudget`.
- INF (standard): the Legendre symbol modulo d (Lean `quadraticChar (ZMod d)`) is the character (−d/·) of K = Q(√−d) because d ≡ 3 (mod 4) (quadratic reciprocity).
- Disagreements / changes: (1) the class sum is written cs(j,t,p) (Part III's name) instead of the sketch's Λ_{j,t}(p), which clashes with von Mangoldt's Λ and with Λ_G; the range Nat.log p a_t + 2 gives odd i with 1 ≤ i ≤ ⌊log_p a_t⌋ + 1 (i = 0 is even). (2) The sketch's 𝒩_u is written N^0_u (the column lattice of C.2 and of Part III). (3) The sketch's "so that the Sha sum is V_E(t) = Σ_ℓ V_ℓ log ℓ" is printed conditionally (only when the recorded numbers are the actual lengths), since len_ℓ(i) is a datum.
- Overlap: Part III P3.S4.R03 prints the same object with items renumbered and indices shifted; said in the text.

## P0.S2.R04c The 23 size conditions (Z)
- PR: whole file `Formalism/SharpRestriction/ElevenLe.lean` (`szTh, szNst, szlA, szlStar, szCond`, `SizeN ... SizeWords`, `SizeTu`, `SizesAt`, `SizesAt.eleven_le`); every inequality was compared with the sketch clause by clause: all agree.
- PR: `GlobalTheory.EX.szRow_sizesAt` (9 lines, conjunction of ten component lemmas and the split-bound lemma) and the private `GlobalTheory.EX.szRow_eleven_le_splitBound` (threshold x ≥ 11^{(ε/C_pde/5)^{-1}} = 11^{5C_pde/ε}); printed in the closing sentence.
- Changes: θ renamed θ_Z; log² written (log x)², (log f)², (log k)².
- Not in deps, cited: P6.S9.R06a (where the conditions are proved at constructed points).

## DELEGATED TO THE FORMALIZATION
- `Formalism.BasicNotions.Scale.ez_pos` — PROOF-READ — 0 < ε/J from ε > 0, J ≥ 1 (`div_pos`).
- `Formalism.BasicNotions.Scale.ez_le` — PROOF-READ — ε/J ≤ ε from J ≥ 1 (`div_le_self`).
- `Formalism.MainNotions.FamCore.one_le_J` — PROOF-READ — pick i ∈ I(0) and use the scale axiom J ≥ 1 of its point.

## LEDGER
None. No real argument is left unexplained (the units are definitions).

## Editorial flags (not ledger entries)
1. The macro `\Sha` (`\text{\upshape Ш}`) prints nothing in the build: the log reports "Missing character: There is no Ш in font ec-lmr10" (T1 Latin Modern has no Cyrillic). It is used once here (R04a (6), R04b). Global macro issue for the editors.
2. Notation differences with the already written Part III (P3_S4_a/b): β vs B_spl, S_2/v_0 vs 𝒯_2/u_0, S vs Σ (support), 𝒟 vs 𝒳 (dropped primes), η vs η_sz, La_G vs Λ_G, ℓ_d vs ℓ_1, len(u,w) vs len_MN(u,w), sl(ℓ,i) vs len_ℓ(i), bold u,v,b,e indexed from 1 vs sans-serif indexed from 0, u_* vs u°. This chunk follows the Part 0 sketches (shared with chunk P0_S2_b).
3. Rule (ii) of C.4 / the R04 sketch corrected as above.

Page count reported by the harness: 17 pages (`build_section.py ... --name P0_S2_a`: OK, 0 undefined control sequences, 69 undefined references to other sections, 0 overfull boxes > 10pt).

## REVIEW RESPONSES (referee pass, 2026-11-23; findings numbered as in reviews/P0_S2_a.review.md)
1. R01 first root not spelled out: fixed; sentence added in (3) stating that the set of all primitive characters is zero-free iff GRH in the form proved (ZeroFreeAll := ZeroFreeOn (fun _ => True), PR).
2. R01 (4) fixed letters a, u as dummies: fixed; now "0 log 0 := 0" (as Part III writes) and "y log(1+H/y) := 0 at y = 0".
3. R01a (i) bases list incomplete: fixed; added Gamma > 1, the ranks and numbers formed from them and L_x (k, m, N_m f L_x), Q_S q d (SR: SizeNodes uses m^(9/2:R); ColumnsAtT.Tstar uses GamP^(-2/(fk))).
4. R01a (iv) / s_g zero denominator: fixed; (iv) names s_g as the one exception; R04a (4) now states s_g = 0 when every d_u vanishes (Lean sgS, total division; duS = finrank Mu0 has no positivity axiom; positivity only via jnt_duS_pos_of_proviso, SR).
5. R02 (5) Delta, h_0 polynomial only at constructed points: fixed (Delv, h0v PR; general bounds from (Z17)).
6. R02 (3) spaces without pointer: fixed; pointer to R03 (b) added.
7. R03 letter clashes K and script P: fixed; thresholds now bold (as in Part III) in R03 (d) and R04, with a sentence saying so; the level-prime set is no longer named. Editorial flag: chunk P0_S2_b still writes plain K for thresholds.
8. R03 (d) ChosenE existential: fixed; "there are real numbers C_5, c_6, C_bad > 0 for which ..." and each constant attached to its design choice (ChosenE, Chosen PR).
9. R03 (a3) CM type: fixed; phi_0(sqrt(-d)) = i sqrt(d) (HostRaw.cmType PR).
10. R04 level 0 (d) L_w: fixed; only the integers of the formula are of level 0, the value (Lwv, PR) is chosen at level 10.
11. R04 (7c) ladder range: fixed; clause added (eps fixed, C_8 >= 1, C over standard packages with C_pde = C_8 that are K_0-large at C_F; ParEv PR). K^sharp_pre replaced by K_pre in (7b) (thrTu keeps pre; PR).
12. R04a (6) len_l(i) >= 0: fixed (Rows.Data.shaLen_nonneg, PR).
13. R04b (S7) L(1, chi_d) != 0: fixed; Dirichlet's theorem cited (Davenport, Ch. 1 and 4).
14. R04c closing remark false: fixed; rewritten as "many repeat verbatim or with slack; others such as (Z1)-(Z3) have no counterpart" (ParameterChoice' fields k_low, klogk, rho_le, condE_le, logf_le, lstar1 read).
15. Section opener "proves nothing": fixed; now mentions the five lemmas of chunk 2 (R04e.L1, R04f.L1, R04g.L1, R04h.L1, R04h.L2).
Build after repair: build_section.py ... --name P0_S2_a: OK, 18 pages, 0 undefined control sequences, 76 undefined references to other sections, 0 overfull boxes > 10pt. The \Sha glyph problem (editorial flag 1) remains: it is a global macro issue outside this chunk.

## CLOSING EDIT

Closing edit of Part 0 for the stand-alone release, 2026-11-23. Full item table: `paper/tex/reviews/closure_P0.md`. PR = Lean read in this pass; WP = compared with the written Part.

Changes in `P0_S2_a.tex`:
- Opening: "conventions of the full paper"; the sentence on where objects are defined again now says "In the full paper"; a sentence states that Parts I to XIV and the appendices other than A.1 are not in the document and that references to them are described in words.
- R01 (3): the two pointers to Part I reworded (P1.S2.R03 is a lemma, not a definition); "the form proved in this paper" now points to the Main Theorem; the difference at s = 1 "is to be recorded in Appendix B of the full paper". R01 (4): the positive part (y)_+ = max(y,0) is defined (it is used in the inert count and in R04i).
- R01a (iv): ONE exception (s_g), not two. The window for s_g is defined for C_0 != 0 only, as in P0_S2_b R04d; the earlier sentence "read as 0 if C_0 = 0" contradicted that file. Closing paragraph: the tier containing 1/c_LL is defined for c_LL != 0 only, and the derived quotients, logarithms and integer parts of a parameter list are used only under the basic conditions of R04i (1). Both now agree with P0_S2_b (R04f (5), R04i (1)). First roots re-read (PR: wj, Ranks.rS, Ranks.r, Frame.o); they are not affected.
- R03 (a6): the two other forms of the thick set are stated (Section 1: the subset {s a_0} of A_0, thick places tau_2(s' + u); Part II: the subset {s a_0 + u_0}, WP P2.S5.R05). The earlier sentence covered Part II only.
- R04 level 2: P14.S4.R15 is described as what it is (a record from the existence of points with linked bundles, row statements and family-free statements; WP P14_S4_e); "automorphic realisation" = bundle (WP P14.S2.R30ba). This closes the NOT CHECKED item of audit_P0_b on level 2.
- R04 (7e): Minkowski's bound "is to be cited in Appendix A.3 of the full paper".
- R04 level 11: "the rows of the table of Link N (Part XI)" REMOVED (Part XI contains no table). Replaced by the data that exist: per prime l the recorded lengths len_l(i); per twisted place the twist tuple, the indices A_j(w) and the congruence lengths eta_j(w) (R04a (5), (6)).
- R04 preamble: "is to be Appendix C of the full paper".
- R04 rule (v): CONFIRMED (PR: validForConstructedPointClasses_eventuallyWorkingClass has the witnesses eps_1 = 1 and the zero threshold). (7d) "scale set derived from the host supply" and level 10 "two passes and a wall condition": CONFIRMED (WP: P14.S3.R08, P14.S3.R09).
- R04b: the Sha sum is referred to its definition before Theorem V.

Decisions on the editorial flags of this file:
1. Sha glyph: fixed in macros.tex before this pass (0 missing characters in the builds).
2. Notation differences with Part III: DISMISSED as a change to this file; the differences are stated where they matter (R01a (v), R03 (a6), (b), (c), R04a, R04b), and the opening says that some objects carry different letters there. Harmonising the letters is a decision for the whole paper.
3. Rule (ii) of the R04 sketch: blueprint-only correction (the text is correct).
- "chunk P0_S2_b still writes plain K for thresholds": done in audit_P0_c.

Build: `--name P0_S2_a`: OK, 19 pages, 0 undefined control sequences, 93 undefined references (other sections), 0 overfull boxes > 10pt.

### Second round (same day)

- `% INSTALLMENT` comment lines added above 10 source lines that are true only for this installment; no change to the printed text.
- Build `--name P0_S2_a`: OK, 19 pages, 0 undefined control sequences.

### Third round (same day)

- No change to the printed text of this file in the third round. It carries 10 comment lines `% INSTALLMENT`, as after the second round.
- Build `--name P0_S2_a`: OK, 19 pages, 0 undefined control sequences. Joint build of the four files: 81 pages, 125 undefined references (all to other Parts of the full paper), 0 undefined control sequences, 0 multiply defined labels.

## SECOND RELEASE (revision of 2026-11-26; report `E:/Riemann Hypothesis/paper/tex/reviews/revision2_P0.md`)

Copy of this file and of the section before the revision: `tex/build/scratch_revision2_P0/before/`; replacements in `tex/build/scratch_revision2_P0/edits.log`.

- Opening: "Parts II to XIV ... are not contained in the present document" (Part I is now contained).
- P0.S2.R01 (2): the citation for the continuation is A.1.1 (b); Davenport, Chapters 8 and 9, is said to treat primitive characters, as the proof of A.1.1 says. The books were not opened.
- P0.S2.R01 (3): the statement for all primitive characters is HP_prim of P1.S1.R02; it implies the Main Theorem by P1.S1.R04 (b) and is equivalent to it. Lean read: `Formalism.HC.ZeroFreeAll` (primitive characters), `UpperTheory.EveryCharacter` (all characters, with "chi not 1 or s not 1"), `UpperTheory.Top.imprimitive` (the first implies the second). The name "generalised Riemann hypothesis for Dirichlet L-functions" is now used for corollary (ii) only. Two parentheses no longer say "of the full paper" of Part I.
- P0.S2.R03 (a1): the axioms of a raw host are (R1) to (R5) of P1.S5.R09. Lean read: `Formalism.BasicNotions.Host` extends `Formalism.HC.HostAx`, so a host over ranks contains a raw host. (a6): Part I, like Section 1, takes the thick set as a subset of A_0 (P1.S5.R15). (a7): one sentence: the primes inert in Q(sqrt(-d)), called inert in Section 1 and in Part I, are the classes signal and inert together (from the definition of the classes in (a7) itself).
- P0.S2.R04, level 0 (a): "window exponents" for "window ratios" (the windows are [Y, Y^2] and [Y, Y^(3/2)]).
- P0.S2.R04b (S7): pointer to A.1.7 (f) (read: for a prime d = 7 mod 8 the Kronecker symbol (-d/p) is the Legendre symbol (p/d) for every prime p other than d).
- Not changed: P0.S2.R01a, R02, R04a, R04c; all Lean lines, origin marks and labels.

Build `--name P0_S2_a_rev2`: OK, 20 pages, 0 undefined control sequences, 0 multiply defined labels, no overfull box above 10 pt.
