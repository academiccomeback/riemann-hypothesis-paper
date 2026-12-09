# Closure report: P6_S6_g (units P6.S6.R43e, P6.S6.R43f, P6.S6.R43g, P6.S6.R44)

Build `P6_S6_g_close`: OK, 26 pages (19 before), 0 undefined control sequences, 63 undefined references (other files / Appendix A only). Ledger remarks: 4 before, 2 after.

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| rem:P6.S6.R43e.ledger | (a) weighted decay of the lowest K-type coefficient (`coefWeightedLoc`), comparison with A.6.8 | (2) | new lemma res:P6.S6.R43e.L7 (explicit form; Step 1 classical decay, Trombi-Varadarajan / Milicic / A.6.8, proved from scratch in the archive, `\LeanRef` coef_dec_of_isDS; Step 2 polar integration delegated); L4(a) rewritten to apply L7 with h = 16 r^19 |
| rem:P6.S6.R43e.ledger | (b) `pv_conv` | (2) | already proved in the text from Schur orthogonality (A.6.1); dropped |
| rem:P6.S6.R43e.ledger | (c), (e) archive routes | (1) | proved in this file (referee pass); dropped |
| rem:P6.S6.R43e.ledger | (d) existence of the normalised local Bessel function W^0 (`WlocExists_holds`, ~300) | (4) | proof of L4(d) written: Bessel integral A of the coefficient, polynomial bound, convergence/continuity/equivariance, reproduction by ph_v and by a compactly supported alpha_0, L^2 and weighted L^1 bounds, normalisation |
| rem:P6.S6.R43e.ledger | (d) non-vanishing of the Bessel integral (`BesselNVGap`) | (5) | kept as the only content of the Ledger remark, stated precisely, with entry points and size |
| rem:P6.S6.R43e.ledger | comparison of (d) with A.6.8 | (4) | unnecessary now ((d) proved here modulo the non-vanishing); request to P15_S6 |
| rem:P6.S6.R43f.ledger | (1) level fact (5) of L1 (`unipotent_in_level_of_psi`, 36) | (4) | proof written in L1 (congruences at primes dividing g; Bezout argument for the character; triviality of psi_{E,f} on d^{-1} O^ from (C5)) |
| rem:P6.S6.R43f.ledger | (2a) measurability and left S^rat-invariance of Ph_T (`ratLevi_holds` 43, `psiProd_holds`) | (4) | new lemma res:P6.S6.R43f.L5; proof of L4(a) written |
| rem:P6.S6.R43f.ledger | (2b) existence of a fundamental domain of S^rat(u) | (2) | cited (Borel fundamental domains of discrete subgroups), `\LeanRef` exists_fund_srat_holds |
| rem:P6.S6.R43f.ledger | (2c) polynomial bound for the multiplicity function (`MultPoly_holds`, 379) | (4) | new lemma res:P6.S6.R43f.L6 (lattice-point count; own route) |
| rem:P6.S6.R43f.ledger | (2c) unfolding of the multiplicity integral (`IUnfold`, `iUnfoldAll_of`, 45) | (4) | proof of L4(e) written (cocompactness, column bound, pointwise bound, Weil's formula, R43e(b)(ii)) |
| rem:P6.S6.R43f.ledger | (3) termwise interchange in (iv) (`pserRph_holds`) | (4) | written in the proof of (iv) |
| rem:P6.S6.R43f.ledger | (3) identification of T_inf, R_e on invariant L^2 functions | (4) | written in the proof of (iv) (weak definitions, Fubini) |
| rem:P6.S6.R43g.ledger | (a) Origin R note; period convention | (1) | convention closed earlier (`MixPer.besPer`); remark retitled "On the formal proof" |
| rem:P6.S6.R43g.ledger | (a) S^rat(u) = N_h(E^+) x iota_B(U(H_B)(E^+)) (`ratLevi_holds`) | (4) | derived in the R43g preamble from res:P6.S6.R43f.L5(a), (T1), (T2) |
| rem:P6.S6.R43g.ledger | (b) bottom relation not stated (`botRel_of_pin_of_mem_center`, 124) | (5) | moved to rem:P6.S6.R44.ledger(b), where it is consumed |
| rem:P6.S6.R44.ledger | (a) bottom hypotheses, level hypothesis not unfolded | (5) | (B2), (B3) identified with "normalised"/"extends" of res:P14.S4.R14d, (B6) made explicit; the rest listed by name |
| rem:P6.S6.R44.ledger | (a) A.6.1, A.6.2, A.6.3 as named hypotheses | (2) | cited (unchanged) |
| rem:P6.S6.R44.ledger | (b) Step 2: shift by the central z and its twist | (5) | listed with entry points |
| rem:P6.S6.R44.ledger | (b) Step 3: conjVec, pairing form (16), conjugate vector, anchor relation, bottom relation (124) | (5) | listed with entry points; bottom relation stated in words |
| rem:P6.S6.R44.ledger | (b) Step 4: coordinate passage (`cj`, `colCrd_of_real_pack`) | (5) | listed |

## CHANGED OR ADDED RESULTS

- res:P6.S6.R43e.L7 -- added: weighted integrability of the lowest K-type coefficient of sigma_v under a gap h (= `coefWeightedN` at the place v).
- res:P6.S6.R43f.L5 -- added: rational Levi decomposition of S^rat(u) and the product formula psi_{u,inf} psi_{u,f} = 1 on rational points of N(u) (= `RatLevi`, `PsiProd`).
- res:P6.S6.R43f.L6 -- added: polynomial bound m_Omega(c(g,1)) <= C (prod_v ||g_v||)^{N_1} for the multiplicity function (= `MultPoly`).

No printed statement of an existing numbered result was changed. (Text changed outside statements: the convention sentence in the preamble of R43e; the sentence on the rational decomposition before R43g; proofs of R43e.L4(a),(d), R43f.L1(5), R43f.L4(a),(e), R43f(iv).)

## STILL OPEN

- rem:P6.S6.R43e.ledger -- non-vanishing of the Bessel integral: for every word u and real place v there are x_0, x in G_v with int_{H_v} int_{N_v} <sigma_v(x_0)w_v, sigma_v(hmx)w_v> conj(psi_v(m)) pi_{u,v}(h)^{-1} dm dh != 0 (used in Step 5 of the proof of R43e.L4(d)). Lean: `Formalism.L2.SG.SplitPrimeNormLemmas.BesselNVGap`, instance `Formalism.L2.SG.OwnFacts.factBesselNVGap` := `ReciprocityTheory.ChartRestriction.DS.Lap.TopClosed.besselNVG` (via `TopFinal.besselNVG_of_nv nvAll`). Size: the archive's LaplaceOperators directory, 2,017 declarations. Classical counterpart (archimedean local GGP for tempered unitary groups: Beuzart-Plessis; He for discrete series of U(p,q)) not compared.
- rem:P6.S6.R44.ledger -- (a) the hypotheses (B1), (B4), (B5), (B7) of the bottom hypotheses and the clauses of the level hypothesis are named, not defined (Lean `GlobalTheory.MiTop.BottomHypotheses`, `GlobalTheory.MiS.LevelHypothesis`, each a few lines but resting on the real-package structures of Parts XIII-XIV); (b) Steps 2-4 of the proof of R44: `exists_isShift_of_center_alt` / `twQ`, `GlobalTheory.Core.Mi.exists_conjVec`, `GlobalTheory.MiTop.PairingL2.pairForm_alt` (dominated 16), `GlobalTheory.T.conjugate_vector_central_twist_alt`, `GlobalTheory.MiTop.AtReal.anchor_word_alt`, and the bottom relation `GlobalTheory.MiTop.botRel_of_pin_of_mem_center` (dominated 124); Step 4 coordinates `cj`, `colCrd_of_real_pack`.

## APPENDIX A REQUESTS

1. Exponential decay of K-finite matrix coefficients of discrete series (form used in res:P6.S6.R43e.L7, Step 1). Statement: Let G = U(J_eps), eps in {+-1}^n with q >= 1 entries -1, K = G cap U(n), p = {X hermitian : XJ + JX = 0}, and let sigma be a discrete series of G with Harish-Chandra parameter lambda (A.6.1) and w a unit vector of its minimal K-type. There are c > 0 and C, depending only on n, such that if |lambda_a - lambda_b| >= h whenever eps_a != eps_b, then |<w, sigma(k exp X) w>| <= C exp(-(c h - C)|X|) for k in K, X in p (|X| Hilbert-Schmidt norm); and the Haar measure of {k exp X : |X| <= t} is at most C e^{2nqt}. Consequently int |<w,sigma(g)w>| ||g||^N dg < infinity when c h > N + 2nq + C. References: Trombi, Varadarajan, "Asymptotic behaviour of eigen functions on a semisimple Lie group: the discrete spectrum", Acta Math. 129 (1972); Milicic, "Asymptotic behaviour of matrix coefficients of the discrete series", Duke Math. J. 44 (1977); Helgason, Groups and Geometric Analysis, Ch. I, Section 5 (integral formula for the Cartan decomposition). Note: the explicit constants used (c = 1/(8 sqrt(2q)) for |X| >= 1, thresholds h > n(n-q)q + 1 and h > 8 sqrt(2q)(N + 2nq)) are the archive's (`coef_dec_of_isDS`, `coefWeightedN`), proved there from scratch; the entry should say so.
2. Compact reproduction of K-finite vectors. Statement: Let G be a real reductive group with maximal compact K, (sigma, H) an irreducible unitary representation, and w a K-finite vector. There is a continuous compactly supported alpha on G with int alpha(g) sigma(g) w dg = w. Reference: Harish-Chandra, "Representations of a semisimple Lie group on a Banach space I", Trans. AMS 75 (1953) (irreducibility of the Hecke algebra on K-isotypic subspaces; with Burnside's theorem); Wallach, Real Reductive Groups I, Chapter 3. Proved in the archive: `Formalism.L2.SG.HCReprodM.hcReprodDSm`.
3. Borel fundamental domains. Statement: Let G be a second countable locally compact Hausdorff group and Gamma a discrete subgroup. Then Gamma is countable and has a Borel fundamental domain F (G is the disjoint union of the translates gamma F). Reference: Raghunathan, Discrete Subgroups of Lie Groups, Chapter I. Used with the discreteness of G(F) in G(A_F) (E discrete in A_E). Proved in the archive: `Formalism.L2.SG.Pf.exists_fund_srat_holds`.
4. Compactness for unipotent groups. Statement: Let N be a unipotent linear algebraic group over a number field F. Then N(F) is discrete and cocompact in N(A_F). Reference: Platonov, Rapinchuk, Algebraic Groups and Number Theory, Chapter 5 (adelic groups; unipotent groups); Borel, Introduction aux groupes arithmetiques. Used in the proof of res:P6.S6.R43f.L4(e), step (1).

## REQUESTS TO OTHER FILES

- P15_S6, res:A.6.8: part (b) restates res:P6.S6.R43e as a theorem of the literature. R43e is proved in the paper (P6_S6_g) except for the non-vanishing of the Bessel integral recorded in rem:P6.S6.R43e.ledger. A.6.8(b) should cite res:P6.S6.R43e and that open item instead of the literature; the qualitative decay of request 1 above could replace or complement A.6.8.
- P6_S6_e, res:P6.S6.R42.L1 (h) and (e): define in ordinary mathematics the bottom hypotheses (B1)-(B7) and the level hypothesis (listed in rem:P6.S6.R44.ledger(a)), and the column forms and pairings at z t_S used by the bottom relation (rem:P6.S6.R44.ledger(b)); then the bottom relation can become a numbered result and R44's hypotheses complete.

## EDITORS' ITEMS

- Conjugation convention of ph across chunks (review finding 8; evidence REVIEW RESPONSES item 8): APPLIED. Preamble of R43e now states that inner products of Hilbert spaces are conjugate-linear in the first variable (as in A.6.1), and that R43a, which uses the other convention, writes the same number; no change to R43a needed.
- Place of the bottom relation (review finding 13): APPLIED IN PART. Stated in words in rem:P6.S6.R44.ledger(b) and referenced from rem:P6.S6.R43g.ledger and R44 Step 3; it cannot be a numbered result until R42.L1 defines column forms and pairings (request above).
- R44 hypotheses and Step 3 (review findings 21, 22): NOT APPLICABLE HERE beyond the rewrite of rem:P6.S6.R44.ledger (needs the definitions requested from P6_S6_e).
- Letter a in R43e(b)(i) and R43f.L4(d): DISMISSED (local bound constant in statements that follow the Lean and are cited by other files; no clash inside these statements).
- R43f.L4(e) stated for one fundamental domain (review finding 11): DISMISSED (the proof now works for every fundamental domain; statement unchanged).
