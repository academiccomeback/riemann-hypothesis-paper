# Referee report: chunk P2_S3_b (Part II, section 3, units P2.S3.R08 to P2.S3.R11)

File reviewed: `paper/tex/sections/P2_S3_b.tex` (with `P2_S3_b.evidence.md`).
Lean read by the referee: `QH.stage` (whole proof), `QH.twist_prim`, `QH.ind_unique`, `QH.BoxAll/Box/GoodC/Ind/J/S/admitted`; `UpperTheory.Top.PairGood/tw/ZeroBox/height/PairGood.mono/WinPair/PairEx`, `Formalism.HC.An.Induces/gChi`, `PChar(.IsReal,.val)`; `QH.pairEx` and its private lemmas `pairEx_lift/pairEx_box/pairEx_g/log_exp_product_bounds`, `QH.pair_exists`, `QH.pair_share`, `QH.stage1`, `QH.stage2` with `char_of`, `ev_log`, `QH.GoodQ/GoodD/Rows`; `UpperTheory.Top.boundedTw` (+`boundedTw_key`), `TwistForm`, `Frame.TrivialOnFirstFactor/Xp/Xm`, `HostRaw` (structure), `HostRaw.Bounded/Kept/IsPrimOf/dirAt/dir/BoundedCharsPointwise/IsCharE`; `UpperTheory.Top.realBox` (+`realBox_main`), `RealBox`, `realSplit` (whole file incl. the private decomposition), `QH.real_cond`, `QH.real_decomp` (statements); `UpperTheory.Top.pairRows` (whole proof), `GlobalTheory.EX.PairRow/HostConst/PairWin/BoxH/BoxW`, `RankVal`, `RankVal.n_le'`, `Inhab.QDq/Boxq`, `BoundsAtX`, `GoodAllFor`, `GlobalTheoryTheory.X1/X2/kronSym/kron2/psDir/chDir/chi8/GoodFor`, `hof_box`; `QH.thinH` (whole), `UpperTheory.Top.ThinH`, `HostRaw.ChebyshevCharacterBound`, `QH.thin` (whole), `QH.int_thin`, `QH.small_zeros`, `QH.psi_thin`, `QH.NoExc`, `QH.g_integral` (statements), `Formalism.FrobeniusOrbits.HostHyp`, `Formalism.HC.An.G`.

Build: `python build_section.py sections/P2_S3_b.tex --name P2_S3_b_ref`: OK, 12 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 5pt). The 40 undefined references go to 14 labels of other chunks only (P2.S3.R07, R04, R05, R02, R01, P2.S2.R14, R16, R11, P1.S5.R09, P1.S2.R01, R02, P2.S1.R11, R01, A.1.2); none is a typo of a label of this chunk.

Overall: no blocker, no major. Every statement agrees with its Lean root (quantifier order, constants, edge cases); every proof step was re-derived and holds. Findings are minor (notation, placement, citations, density).

---

## P2.S3.R08 One selection stage — verdict: minor

Statement. (a) = `QH.twist_prim` (f >= 1, xi primitive, q prime, q != 2, q not dividing f gives psi mod fq primitive, psi != 1, psi(n) = xi(n) J q n for all n in N); the paper's extension to v in Z is correct (both sides periodic mod N_xi q). (b) = `QH.ind_unique` (M != 0, agreement at n coprime to M); exact. (c) = `QH.stage`: order "exists C > 0, for all eps tau K eta R with 0<eps<=1/4, tau>0, K>=1, eta>0, exists Y0, for all Y>=Y0, for all U F m0 a0 Xi" is reproduced; the prime-factor condition `(Y^K)^400 < p` = p > Y^{400K} (Y > 0); `BoxAll` counted over all M != 0 and all primitive psi agreeing with xi(n)J(q,n) off M is correctly reduced, via (a),(b), to the single character xi_q (Lean lines 134-139). `GoodC` (psi != 1, modulus <= FU) is moved into (ii), which is legitimate since it holds for all q in P. The U > 1 remark replaces Lean's exclusion of U <= 0 through F <= U^{1/2} (lines 66-73): acceptable.

Proof. Follows `QH.stage`: B_1 = Lean `B₁` (f >= 1 forced by NeZero (f*q)), counted by P2.S2.R11 (b) with Q = FU >= 4, F < q; B_2(xi) = Lean `B₂` with Z = (Y^K)^400, counted by P2.S3.R04 + P2.S3.R05 (c) with eta/(2(R+1)); good q by P2.S3.R07 (e) (hypotheses Q >= 2, N <= Q, zero-free box, kappa = xi with chi(n) = kappa(n)(n/q) for all n, Y^{eps/6} <= log Q <= Y^{eps/4}). Recomputed: U > log U >= Y^{eps/6} >= U_0; U^{21/40} >= 2C_b/eta gives C_b U^{3/8} <= (eta/2) U^{9/10}; (FU)^{1/4} <= U^{3/8}; log Q in [Y^{eps/6}, (3/2)Y^{eps/5} log^2 Y] subset [Y^{eps/6}, Y^{eps/4}] by `stage_log`; union bound R * eta/(2(R+1)) <= eta/2. All correct.

Findings (minor):
1. The constant C is "the absolute constant of P2.S3.R07 (e)", but R07 (e) as printed in P2_S3_a gives the explicit constant 403. Fix: write "C = 403 (the constant of P2.S3.R07 (e))" in the proof, and optionally in the statement.
2. The last paragraph of the proof ("The formal statement counts instead ...") is a comparison with the formalization inside a proof. Fix: move it to a Remark after the proof (or into the evidence line).
3. "the number of q in P that are not good for at least one xi" can be misread. Fix: "the number of q in P for which there is xi in Xi such that q is not good for xi".
4. W6: K (window exponent) collides with K = Q(sqrt(-d)) of C.2, and tau with tau_1 and the ledger tau; L = N_1N_2M in (b) collides with L-functions. Inherited from the sketch; fix: rename L to N_3 (local), and let the editors decide on K, tau.

## P2.S3.R08a Good pairs — verdict: correct

Statement = `UpperTheory.Top.PairGood` field by field: `pair` = (G1) (= `WinPair`, i.e. P2.S3.R01), `coprime` = (G2), `bounds` = (G3) (xi any character mod M, (i,j) != (0,0), every primitive chi inducing `tw` off 2Mqd, for Y <= y <= X: |g_chi(y)| <= y^{1/2+eps/2} and |L'/L(1,chi)| <= 4 log y), `boxes` = (G4) (`PChar.IsReal`, rho.N | 8M, height = `height M eps Y j` = 8 M e^z (e^{z'})^j). Totality: Lean allows M = 0 and any real eps, Y; restriction M >= 1, eps > 0, Y > 1 is stated. Comments: uniqueness by R08 (b); non-principality by the CRT argument (checked: v = 1 mod 2Mq, non-residue mod d gives chi(v) = xi(1)(1/q)^{i_q}(-1) = -1); (3) = `PairGood.mono` (PROOF-READ). Nothing to fix.

## P2.S3.R09 Existence of good auxiliary pairs — verdict: minor

Statement = `UpperTheory.Top.PairEx` (for all M > 0, 0 < eps < 1/52, A >= 1, exists Y1, for all Y >= Y1, exists q d, PairGood M eps Y (Y^A) q d). Exact.

Proof. Follows `QH.pairEx` / `pair_exists` / `pair_share` / `stage1` / `stage2`, specialised to z' = z log^2 Y (the only value used by `pairEx`): stage 1 with (eps, eps/2, A, 1/2, phi(8M)), U = e^z, (m0,a0) = (8,3), F = 8M (Lean `stage1`); stage 2 with eps' = 6eps/5, U = e^{z'}, m0 = 16 q prod_{3<=p<=z} p, F = 8M e^z, Xi_2 = Xi_1 together with the q-twists (Lean `stage2`, `char_of`); Step 4 replaces `ind_drop` by R08 (b) (same content); (G3) for L'/L by P2.S3.R07 (b) with parameter 3 (= `kappa4 eps 3`, `log_exp_product_bounds`). Recomputed: admissibility of (e^z,8,3) and (e^{z'},m0,a0) at (eps,Y), (eps',Y) (log m0 <= 4 log 2 + z(1+2 log 2) <= 4z since 4 log 2 < 2(3-2 log 2)); q > e^{z/2} >= Y^{400A}; log F_2 < 3z/2 <= z'/2; log Q <= log(8M) + z + z' <= 3z' since Y >= 8eM; H_M(0) = 8Me^z, H_M(1) = 8Me^{z+z'}. All correct.

Findings (minor):
5. Step 1 asserts "1 <= F = N_0 < z/2 < e^{z/2}", but (eq:P2S3b-Y6) only gives z >= 2N_0, i.e. N_0 <= z/2. Fix: "N_0 <= z/2 < e^{z/2}" (the conclusion F <= U^{1/2} is unaffected).
6. W6: theta is used for primitive Dirichlet characters (Xi_1, theta_q, theta'), while in the next unit and in P2.S1.R11 theta is a character of G, and P2.S1.R11 (ii) already names a character theta_q of G. Fix: rename to kappa (kappa_q, kappa') in R09. A (exponent) also collides with the frame group A of P2.S3.R10 in the same chunk (inherited; editors).
7. Results used but not in deps: P2.S3.R08a, P2.S2.R16 (reported in evidence; order check to be re-run). P1.S2.R02 in deps is unused.

## P2.S3.R10.L1 Real primitive characters (new auxiliary lemma) — verdict: minor

Statement: (a) is the content of `QH.real_cond` (private `real_cond_odd`, `real_cond_two`); (b) = the private `exists_real_pchar_twist_decomposition` behind `UpperTheory.Top.realSplit` (identity for all a in N; the public `realSplit` exports it only for a coprime to chi.N, as the evidence says). Proof checked: (a) w = 1 + N't(r+1) has w^2 = v mod N because pN' = N and N | N'^2; 16 case with w = 1 + 4kt; then chi(v) = chi(w)^2 = 1 for all v = 1 mod N' prime to N contradicts primitivity. (b) N | 8S'qd, CRT splitting, characters of (Z/q)^x with trivial square, reality of rho by surjectivity of units, then R08 (a) twice and R08 (b). Correct.

Findings (minor):
8. W6: the proof of (a) uses r, k, t (fixed letters of C.1) as local integers, and (b) uses psi' (psi is the character under study). Fix: e.g. p = 2s+1, N = p^2 N'', v = 1 + N' w_0, and call the twist rho_{q,d} or chi'.
9. W1/W7: the new lemma needs an id and a place in the order check (editors). `UpperTheory.Top.realSplit` is listed both here and in the Lean line of P2.S3.R10; `QH.real_cond` both here and in P2.S3.R11. Fix: keep each declaration in one Lean line (here) and cite the lemma in the others.
10. Density: (a) is the textbook description of conductors of real primitive characters (2^alpha times squarefree, alpha <= 3); the half-page proof is acceptable but could be replaced by a citation if the editors add the fact to Appendix A.

## P2.S3.R10 Transfer to the host field — verdict: minor

Statement. (a) = `UpperTheory.Top.boundedTw`: hypotheses eps > 0, Y <= x, `TwistForm psi H` = (T), psi.N | QS and every prime l | QS divides 2 psi.N = (D), `PairGood psi.N eps Y x` = (P); conclusions `BoundedCharsPointwise` and the L'/L bound. The paper's "1 < Y <= x" (Lean: 1 <= x, Y <= x) is the range on which R08a is defined; no loss for the consumer (Y from `PairWin`, Y > 1). (b) = `realBox` + `RealBox` + `hof_box` (BoxH, lcm remark): box height H_M(i_d), conductor bound H_{Q_S'}(i_d); exact (the disagreement with the sketch recorded by the statement pass is correctly resolved in Lean's favour). (c) = `pairRows`: x0 = exp(max(C0,1) max(2, 41000 max(C0,1)/eps^2)) with C_0' >= 1; J <= C0 and QS <= C0 n from `HostConst` (o <= C0 unused, dropped legitimately); n <= 2x^{2+8eps} is `RankVal.n_up` (only n_le' : n <= 2x^{9/4} is used); `PairRow` = (c1) (sqrt(X1) < q <= X1, Kronecker via `kronSym`/`kron2` matching kappa_2), `QDq x eps 4` = (c2), `Boxq` = (c3) with heights 8X1 = H_1(0), 8X1X2 = H_1(1). The fourth conjunct of the Lean conclusion (4tr+1 < q, d) is `H.qd_big` returned unchanged and is not printed.

Proof. Re-derived: (a) (i_q,i_d) = (0,0) would make theta kept (theta in X^+) or theta(iota_d) = 1 (theta in X^-), via xi* in Lambda_psi (P2.S1.R11 defines Lambda_Xi = {chi*}) and R08 (b); then (G3) at y = x. (b) via L1 (b) with S = Q_S (raw host: gcd(Q_S,qd)=1, Q_S >= 1), N_rho | 8Q_S' | 8M, then (G4); N_chi <= 8Q_S' e^z e^{i_d z'}. (c1) log x <= C_0' log Y, log Y >= max(2, 41000 C_0'/eps^2), z >= eps^2 lambda_Y^2/50 >= 820 C_0' lambda_Y, log Q_S <= 2C_0' + (9/4)C_0' lambda_Y, and 2C_0' + (9/4)C_0'lambda_Y + z <= z(lambda_Y^2 - 1) + z, giving log(Q_S qd) <= 2z log^2 Y. (c2) (G3) with xi = 1_M. (c3) (G4) with rho in {1, chi_8}. All correct.

Findings (minor):
11. Density: the proof of (c) re-derives (-l/v) = (v/l) for l in {q,d} and (-d/q) = 1, (-d/p) = 1, which are P2.S3.R02 (a)(i)-(iii) for an admissible pair, and (G1) gives admissibility. Fix: cite P2.S3.R02 (a) and delete the two re-derivations (also the reciprocity clause of the Setting).
12. W6: the Kronecker symbol is defined with v = 2^k v' (k is a fixed letter). Fix: v = 2^alpha v'.
13. Comparison with the Lean root: the unprinted fourth conjunct (4tr+1 < q, d) of `pairRows` is mentioned only in the blueprint note. Fix: one sentence in a remark (or the evidence line): "the formalization also returns the host field 4tr+1 < q, d unchanged; it is stated in P2.S5.R05".
14. W1: the Lean line repeats `UpperTheory.Top.realSplit` (root of L1). Fix: remove it here.

## P2.S3.R11.L1 The normalised sum as a tail integral (new auxiliary lemma) — verdict: minor

Statement vs Lean: `QH.g_integral` is unconditional for primitive chi (its integrability comes from Siegel-Walfisz inside the archive, and the Lean integral is a Bochner integral, zero when not integrable). The printed lemma adds the hypothesis that |psi_0| w^{-2} is integrable on [1, infinity). This is a weaker statement, made explicit (C.1 (6)), and it is exactly what P2.S3.R11 supplies from P2.S2.R14. Proof checked: S_chi(y) = y int_1^y psi w^{-2}; Mellin formula; dominated convergence as s -> 1+; L(1,chi) != 0 (A.1.2); for chi = 1, -zeta'/zeta(s) = 1/(s-1) - gamma + O(s-1) and s/(s-1) = 1 + 1/(s-1), so int_1^infty psi_0 w^{-2} = -1 - gamma; G_zeta = S_1 - y log y + (1+gamma)y matches `Formalism.HC.An.G`. Correct.

Findings (minor):
15. W4/W5: the printed statement is weaker than its Lean root (extra integrability hypothesis) and the route differs (Mellin transform and Laurent expansion instead of the archive's series sum Lambda chi/n = -L'/L(1,chi) and its constant -1-gamma). Fix: add one sentence after the lemma saying that the formalization proves it without the integrability hypothesis, and that this printed form is the one used.
16. W3: the Laurent expansion (Titchmarsh (2.1.16)) and the facts on primitive characters in the opening conventions (Davenport ch. 5) are cited from textbooks, not from Appendix A. Fix: the editors add an Appendix A entry for these elementary facts (or confirm that such citations are allowed in Part II).
17. W6: psi(w,chi), psi_0(w,chi) for Chebyshev functions conflict with the convention of P2_S3_a ("Psi(t) for Chebyshev; the letter psi is kept for characters"). The notation is inherited from P2.S2.R14; the editors should unify it across P2.S2.R14 and P2.S3.

## P2.S3.R11 The thin bound — verdict: minor

Statement = `UpperTheory.Top.ThinH` with c = 1 (`QH.thinH` uses `refine ⟨1, one_pos, ...⟩`): for all B, 0 < eps < 1/52, exists x0, for all x >= x0, frames, raw hosts H: Q_S' <= B, log N_H <= 2x^{eps/5} log^2 x, `RealBox H` give `ChebyshevCharacterBound x eps 1` (all chi coming from H, chi = 1 included via `An.gChi` = G, y >= e^{x^{eps/3}}/3). Exact.

Proof. Follows `thinH` (`small_zeros (8 floor B)`, c0 = min(c1, 1/400), `real_cond` in the case q, d not dividing N_chi; RealBox otherwise), `thin` (lambda = max(1, log N) <= 3x^{eps/5}log^2 x) and `int_thin`. Recomputed every inequality: V_0 = x^{eps/3}/2; lambda <= (1/2)x^{61eps/300} <= V_0^{61/100}; for v >= V_0, Phi(v) <= 4v^2 exp(-(c/2)v^{39/100}) and v^{39/100} >= x^{13eps/100}/2; K_c = (100/39)(4/c)^{300/39} Gamma(300/39) (matches the printed form); 13/100 = 1/200 + 1/8. Correct; the hypothesis of L1 is supplied by the bound on Phi.

Findings (minor):
18. Notation: c is the exponent constant of the statement ("holds with c = 1", title e^{-c x^{eps/8}}) and also the constant of P2.S2.R14 in the proof. Fix: call the latter c_R (and C_R), or state the result as "with constant 1" and drop c from the title.
19. W6: Phi is a fixed symbol (C.2: the half of G fixing K). Fix: rename the auxiliary function (e.g. F_lambda).
20. W1: `QH.g_integral` and `QH.real_cond` are roots of the new lemmas and are repeated in this Lean line. Fix: remove them here.

## Completeness and global

- All 5 blueprint units are present, in file order (R08, R08a, R09, R10, R11), labelled `res:<id>`, with origin marks [F] and Lean lines. Two new lemmas (`res:P2.S3.R10.L1`, `res:P2.S3.R11.L1`) are placed before their first use. They need ids and an order check (editors). No ledger entries; none needed: every step was reconstructed from the Lean.
- No Lean identifier in a printed statement; no forbidden phrase; no em dash; British spelling.
- Length: 12 pages against an estimate of 8.9 (1.5+0.4+2.5+2.5+2.0). The excess comes from the two added lemmas and from re-derivations that can be cited (finding 11). Acceptable.
- Evidence file: claims are consistent with what the referee read. Siegel's theorem enters Y_0 of R08 (c) through `count_a` (`excBound`), as recorded; nothing on effectivity is printed, correctly.
