# Audit N4S_a (statement audit + proof-level check), 9 Dec 2026

Scope: results changed or added 5-7 Dec 2026 in P2_S3_b, P3_S2, P3_S4_a, P3_S4_b, P5_S1_a.
Method: for each statement, the first Lean root of its \Lean line was read (rhq sig/src) and its
definitions unfolded, with a blind note written to
E:/Riemann Hypothesis/paper/tex/build/scratch_audit_N4S_a/ (blind_*.md) before the printed text was
read closely; then the printed statement was compared clause by clause; changes since 2 Dec were
located with the word diffs in the same scratch directory (rdiff.py, wdiff.py, d_*.txt).

## Statement audit

| id | first Lean root | verdict | what differed | what I changed |
|---|---|---|---|---|
| res:P2.S3.R10 | UpperTheory.Top.boundedTw | EXACT | Part (a) matches boundedTw clause by clause (hypotheses (T), (D), (P); bounded = X^- or (X^+ and chi_theta not in the cyclic level); conclusions at the single point x with exponent 1/2+eps, and 4 log x). The Lean allows any real Y <= x with x >= 1; the paper requires 1 < Y, which only drops the junk range Y <= 1 where "good pair" (res:P2.S3.R08a) is not defined (for 0 < Y <= 1 the window condition is unsatisfiable; for Y <= 0 it is a real-power junk value). Part (b) checked against UpperTheory.Top.realBox / RealBox: same. Part (c): the 5-7 Dec changes are cosmetic and correct (chi_8 = (2/.) is even; Kronecker-symbol ranges v >= 1); its root pairRows was not re-unfolded beyond PairRow, QDq, Boxq, chi8, psDir, chDir. | none |
| res:P3.S2.R09 | Formalism.LFunctionChainParameters.MatrixLatticeEstimates.joint_a_ramified_holds (JointARam) | EXACT (correctly proved stronger form) | All hypotheses of LatGeom, LatNum, InputSG and the numerical side conditions are printed (eq:P3S2-num with sigma <= 1/20, Gram bounds eq:P3S2-gram for (B^f, gamma), isometries V^r, the alpha condition). Stronger in three proved ways: the sharp inequality without -log #I is stated (the Lean form is the "a fortiori" one); (N1), (N2) are only required for r_i > 0 (for r_i = 0 the Lean term is 0 times a junk value, resp. a junk constraint); W != 0 is added. The u = 0 convention matches the Lean HH/0 = 0. Word count (b) = WordsR. | none |
| res:P3.S4.R07a | Formalism.MainNotions.G.Inst | EXACT | Whole definition compared with IsResidueClassZero.lean (Inst, hP, IsCs, stepP, nP, partner, IsTop/Thin/ThickPl, fill, kaJ, reps, topsOn, topsPos, IsV, Good, hG, KG, rG, N1, Gp, L1, L2, La, rhoB, InBand, Qp, gam, c0num, DIIf, DIf, tIIf, kapIIf, c6f, tIf with dMinus/IsTypeV/posAdd, kapLoc, Dp, tv, kapv, al, capU, IsDist, Excl, dl, g0, gU, Pr, Cand, Sig, VV, Sv with lifts = {1..m}, tauP, ioP, gainP, TTP, NoGain, posPl). The changed clause "of even position: bs_{s_p}(t) + i h_p = t for some even integer 0 <= i < n_p" is IsV exactly. | none |
| res:P3.S4.R08a | Formalism.BasicNotions.Extra | EXACT (on the clauses checked) | Changed clause (A8)(f): Amb'_mu, Mult'_{mu,j} finite-dimensional Hilbert spaces = RowSide.instAmbf / instMultf; the rest of (f) (isometries Mult'_0 = E', Mult'_m = Amb'_mu, tower maps, O-lattice, centre action, self-adjoint idempotent tied to e_0, framed lattice R' with invertible frames, semilinear j with norm identity) matches RowSide. Also checked (A3) against LatTied, (A5) against EpDef, EpTie, KapIDef/kapISet, FillsAll, NuUnserved. Clauses (A1), (A2), (A4), (A6), (A7), (A8)(a)-(e),(g)-(i) were unchanged since 2 Dec and were not re-unfolded. | none |
| res:P3.S4.R11 | Formalism.MainNotions.Closed.and | EXACT | (i) = Closed.and; (0) = FamP.large_sup with TransportedAlt.sup componentwise max (K_t does not enter Large); (ii) = Closed.imp (hypothesis only for positive parameter); (iii) = Pk.Closed.of_class; (iv) = Pk.Closed.sub. The 5-7 Dec change is the label \item[(0)] (formatting). | none |
| res:P5.S1.R01.rem | GlobalTheory.exists_isIdealClassPoint (root of the R01 \Lean line; the remark has none of its own) | EXACT | exists_lattice_eq_mul_tau and exists_isIdealClassPoint (finrank 2, discr = -d, any sigma, any class) are what the remark says; the added "sigma is non-real" and the pointer to res:P5.S1.R08 (i) are correct. | none |
| res:P5.S1.R08 | GlobalTheory.T.latticeInvariants_periodPair_dictionary | EXACT | (i): Delta != 0, area = abs Im(w1 conj w2), Weierstrass series = Mathlib weierstrassP / derivWeierstrassP off L, uniqueness among all additive subgroups (tsum convention of res:P5.S1.R06); (ii) surjectivity onto a^3 - 27 b^2 != 0; (iii) = exists_isHomothetic_of_j_eq plus the easy converse; (iv) = IsHomothetic.latticeNormDisc_eq. The change "number field M" -> "subfield M of C" matches lamConj (M : IntermediateField Q C). The proof changes of (i), (ii) were also checked (Delta = w^-12 Delta_mod, G_4, G_6 of a cyclic group, maximum-modulus argument): correct. | none |
| res:P5.S1.R10.rem | GlobalTheory.CMCurves.finite_latticeJ (root of the R10 \Lean line) | EXACT | finite_latticeJ: injectivity of j-values -> class of the chosen ideal; isIntegral_modularJ_of_ringOfIntegers -> isIntegral_modularJ_of_mul_mem -> _of_quadratic -> _of_fixed: product of j - j(A .) over the finitely many functions coming from integer matrices of a fixed non-square determinant n, one of which fixes tau. The remark's description is accurate. | none |
| res:P5.S1.R12 | GlobalTheory.T.exists_ellipticCurve_polarised_lattice_family | EXACT | The Lean root is conditional on ThetaUnifAV and Out.PolBaseChangeSt, both proved (thetaUniformisation_complexAbelianVariety; Laws.polBaseChange in abelianScheme_laws_unconditional); the paper states them as part (iii) (with RigiditySt). (i) = IsLieBasis of v' for IsPolFibre/IsVecOver pullbacks; (ii) = invariants and Lambda' = w' L_s for every HolUnif with IsDiff w' v'; (iii) = ThetaUnifAV (IsAH: Hermitian positive definite, abs chi = 1, automorphy factor; IsRig; IsDiff bijection; endomorphism lifting; theta functions of type (nH, chi^n) for all n; Im H integral, unimodular; Weil pairing). The change "g >= 1" -> "g" matches the Lean (no lower bound). | none |

Totals: 9 audited, 9 EXACT, 0 DEVIATION, 0 WRONG, 0 NOT CHECKED (with the partial scope noted for res:P2.S3.R10 (c) and res:P3.S4.R08a).

## Proof-level check (proofs changed since 2 Dec)

| id | change since 2 Dec | check | action |
|---|---|---|---|
| res:P2.S3.R08 | (b): agreement for v >= 0 prime to N_3, extended to all integers by N_3-periodicity | correct (v prime to N_3 is prime to M) | none |
| res:P2.S3.R09 | notation P(e^z,8,3) | matches P(U,m_0,a_0) of res:P2.S2.R16 / res:P2.S3.R02 | none |
| res:P2.S3.R11.L1 | majorant w^-2 log w "integrable on [1,inf)" | correct | none |
| res:P2.S3.R11 | sentence on integrability of F_lambda deleted | still complete: res:P2.S3.R11.L1 (QH.g_integral) now gives integrability and the tail identity for every primitive chi unconditionally | none |
| res:P3.S2.R08 | submodules S of N_i, L are rho-lattices of rank n_K rk S; citation res:P3.S1.R12 (a) | res:P3.S1.R16 (a) covers every finitely generated submodule; res:P3.S1.R12 (a) is mu_min(A) - ht <= mu_min(phi A) | none |
| res:P3.S4.R16 | sg(u,w) summed over all j' with gain_{\mathcal D} | matches the definition of sg and gain_{\mathcal D} in res:P3.S4.R03 | none |
| res:P3.S4.R21b | I(0) nonempty (F1) gives a point, hence 0 < eps < 1/52 | correct | none |
| res:P5.S1.R02 | lifts c_0, c_0'; P = ker phi argument; inert case P = pO_K via x_0^2 + T_0 x_0 y_0 + N_0 y_0^2; distinctness in the split case | all identities verified | none |
| res:P5.S1.R03 | unique basis via injectivity of sigma; abs Im = abs(w)^2 Im tau; determinant = N(a) via a = m_0^-1 I_0; converse direction; convergence of E | correct | none |
| res:P5.S1.R04 | citation res:A.8.1 (i); Siegel ch. 1 sec. 1 | A.8.1 (i) is Kronecker's first limit formula | none |
| res:P5.S1.R05 | citation res:A.8.1 (ii); explicit Laurent comparison; Delta(L_C) = w^-12 Delta_mod | identity and limit verified; A.8.1 (ii) is Chowla-Selberg | none |
| res:P5.S1.R07 | d squarefree, d = 3 mod 4; Delta = w^-12 Delta_mod | correct | none |
| res:P5.S1.R09 | (ii) inclusions written out; area formula via res:P5.S1.R08 (i) | correct | none |
| res:P5.S1.R10 | citations res:A.4.5 (b), (d); finiteness via res:P5.S1.R09 (i), res:P5.S1.R08 (iii) | correct | none |
| res:P5.S1.R11 | Step 1 bullets: 4-torsion gives the square conditions, 3-torsion gives the Deuring form and delta_3 | verified: R_0 on W_2, tangent meets (0,0), (p_0-P)p_0/q_0 = alpha, Psi_3 factorisation, delta_3^3 identity, delta_0^12 = Delta; pointers exists_splitCurve_sq, exists_deuringCurve exist and say this | none |
| res:P5.S1.R13 | (i) rewritten: spreading out over R_0, transcendence argument by Nullstellensatz and countability, specialisation to K_beta; (ii) explicit lifting with ex_1, ex_2 | correct, but the new step "sigma(beta) lies in S_C" was unjustified: it needs "a homomorphism over C with Lie multiplier lambda gives lambda L_1 in L_2" | REPAIRED: added a parenthesis pointing to the lifting argument of (ii) at s_0 |
| res:P5.S1.R16 | Step 2: Delta(Lambda^rho) != 0, explicit j-comparison; Step 3: sign of the log identity corrected; Step 4: c invertible | all verified (area^6 abs Delta = (4 pi^2 Im tau abs eta^4)^6) | none |

Proofs checked: 17. Repaired: 1.

## Details

No DEVIATION or WRONG statement, so no Lean is pasted for corrections.

Repair in res:P5.S1.R13 (i), E:/Riemann Hypothesis/paper/tex/sections/P5_S1_a.tex, after
"so $\sigma(\beta)$ belongs to the countable set $S_\C:=\Lambda(L_{1,s_0},L_{2,s_0})$" the text now adds:
"(a homomorphism $P_{1,\C}\to P_{2,\C}$ sending $v_{1,\C}$ to $\lambda\,v_{2,\C}$ satisfies
$\lambda L_{1,s_0}\subseteq L_{2,s_0}$, by the lifting argument of the proof of~(ii) below, which uses
only \cref{res:P5.S1.R12}~(ii),~(iii) and applies verbatim at~$s_0$)".

Recompiled: P5_S1_a as P5_S1_a_audit4: 0 undefined control sequences, 0 multiply defined labels
(25 undefined references to other files, expected). The other four files were not edited.
