# Closure report: P7_S5_a (units P7.S5.R07 "2-adic integrality of theta_0 at two-division points" and P7.S5.R08 "The CM curve and its kernels at the ramified primes")

Build: `OK P7_S5_a_close pages=31` (was 17), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; every \cref resolves to this file, to P7_S5_b, or to label_index.tsv. Ledger remarks: 2 before, 0 after (labels res:P7.S5.R07.Ledger and res:P7.S5.R08.Ledger kept, remarks retitled and rewritten).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P7.S5.R07.Ledger | 1. proof of res:P7.S5.R07.L10 (`B.th0TwoAnalytic`, 483 declarations) | 4 | structured proof written: new res:P7.S5.R07.L17-L21 and a five-step proof of L10 following `An2.Th0TwoAnalytic_of` and `Van.Th0Vanish_of`; routine layers delegated by pointers |
| res:P7.S5.R07.Ledger | 2. proof of res:P7.S5.R07.L11 (`E.shiftAnalyticW`, 36 declarations of its own + shared translation-system layer) | 4 | written: new res:P7.S5.R07.L12-L16 (translation systems, local algebra, torsion translates, shift systems, analytic translation system) and a proof of L11 (odd case / p = 2) following `TransW.oddCase`, `TransW.shiftCase` |
| res:P7.S5.R07.Ledger | 3. second Lean root `GlobalTheory.ThLoc.LocJets.jetsTwo` (`GD.IntOpTwoLoc`) not stated | 1 | cited res:P7.S5.R05 (iv) (statement and proof there); \Lean line comment and remark rewritten |
| res:P7.S5.R08.Ledger | 1. (Bil) through A.8.4 in the f1O form, not established | 4 | written: new res:P7.S5.R08.L6 (parallelogram relation of F_W), L7 (parallelogram law for phi_{W,s2}), L8 (cube identity with halving); theorem proof cites them, pointer to `B.f1O` |
| res:P7.S5.R08.Ledger | 2. standard facts res:P7.S5.R07.L4 (a)-(c), Lean proofs not read | 2 | already cited precisely (Silverman, Whittaker-Watson); one sentence added: the formalization proves them from scratch (`C.curveFrame`, `A.wpShape`, `C.curve_second_log_derivative`) |

## CHANGED OR ADDED RESULTS

- res:P7.S5.R07.L12 — added (definition): good integral curves over an ultrametric field, integral points, psi_2, kappa, x_2, units of order e, translation systems (T1)-(T3), shift systems.
- res:P7.S5.R07.L13 — added: closed product formula, roots of 1-units, Gauss's lemma, parallelogram sums on finite groups, reduction facts (|x_P - x_Q| = 1, |psi_2| = 1, |kappa| = 1), shape of x(Q) - x^+_P.
- res:P7.S5.R07.L14 — added: in a translation system with integral points, translates by N-torsion with |N| = 1 are a unit constant times a 1-unit; Gauss norm 1.
- res:P7.S5.R07.L15 — added: (a) over C_p, integrality of A and A + S for 2S = O, S integral, |#A| = 1; (b) shift systems give unit constants and 1-units.
- res:P7.S5.R07.L16 — added: g_t = E^{-1}(U_t sigma*_L)^{iota,W} is a translation system for pt; quasi-periodicity g_{t+w} = rho g_t; (U_t theta_{t0})^{iota,W} = zeta c_{t0}^{-1} E g_{t+t0}.
- res:P7.S5.R07.L17 — added: three-point (determinant) relation det(X_j^3, X_j A_j, -A_j) = e (X0+X1+X2) prod (X_a - X_b), e(0) = -1, over a subring R.
- res:P7.S5.R07.L18 — added: the three-variable coboundary of d(phi_{W,s2}) is an R-log-unit at every prime (no halving); (Bil).
- res:P7.S5.R07.L19 — added: at a point T with psi_2(T) = 0, x_T, y_T integral: e_1 is a root of 4X^3 - g_2X - g_3, kappa integral; 2(Phi^ev - phi) = -log(A_W - x_T X^2); d(Phi^ev) - d(phi) is a log-unit.
- res:P7.S5.R07.L20 — added: fibre identity (F), alpha alpha' = 2|Q|, alpha(alpha - alpha') s_2 = S give exp(-Phi^ev([alpha]X) + alpha alpha' Phi^ev) = prod(A_W - x_Q X^2)/G_T^{|Q|} and (Nm_{alpha,alpha'}).
- res:P7.S5.R07.L21 — added: over C_2, (Bil) and (Nm_{beta,beta'}) with beta, beta' in Z_2, |beta| = 1, |beta'| < 1 imply that phi is a log-unit.
- res:P7.S5.R08.L6 — added: X_1^2 A_W(X_0) - X_0^2 A_W(X_1) = c (X_0 + X_1)(X_0 - X_1) (formal group operations), c in R[[X_0,X_1]], c(0,0) = -1.
- res:P7.S5.R08.L7 — added: exp(-par phi_{W,s2}) = -c; par phi is an R-log-unit.
- res:P7.S5.R08.L8 — added: for an R-integral log pair with 2^{-1} in R, par phi an R-log-unit implies the three-variable coboundary is an R-log-unit and (Bil).
- (No existing numbered statement was changed. Remarks rewritten, not results: res:P7.S5.R07.Ledger retitled "The second Lean root"; res:P7.S5.R08.Ledger now a plain remark keeping only the sentence on arbitrary data.)

Notes for the auditor: L8, L17, L18 are stated for a subring R of a field of characteristic 0 (the formalization states them for R = O_K of an ultrametric field: a stronger form, correctly proved; said in the text for L8, L18). L6 is stated over a subring R of a characteristic-0 field (the formalization's CubeTwoR is over any commutative ring; BridgeCurve is over O_K). L15 (a) is stated over C_p (the formalization: any ultrametric field of characteristic 0; said in the text). L17, L20, L21 are stated in the case used; the text says so for L20 and L21.

## STILL OPEN

(none)

## APPENDIX A REQUESTS

1. Frobenius-Stickelberger formula (used in res:P7.S5.R07.L18). Let L be a lattice in C with Weierstrass functions wp = wp_L and sigma = sigma_L. For u_0, u_1, u_2 in C \ L,
   det( 1, wp(u_j), wp'(u_j) )_{j=0,1,2} = -2 sigma(u_0+u_1+u_2) sigma(u_0-u_1) sigma(u_0-u_2) sigma(u_1-u_2) / ( sigma(u_0) sigma(u_1) sigma(u_2) )^3
   (rows indexed by j; equality of meromorphic functions). Reference: G. Frobenius and L. Stickelberger, "Zur Theorie der elliptischen Functionen", J. reine angew. Math. (1877) (volume to be checked); E. T. Whittaker and G. N. Watson, A Course of Modern Analysis, Chapter XX (miscellaneous examples; exact example number to be checked). Sign checked against the expansion at u_j -> 0.
2. Addition formula of sigma (used in res:P7.S5.R08.L7, res:P7.S5.R07.L16, and already in res:P7.S5.R07.L4 (c)). For a lattice L and u, v in C, sigma_L(u+v) sigma_L(u-v) = sigma_L(u)^2 sigma_L(v)^2 ( wp_L(v) - wp_L(u) ) (both sides entire in (u,v) after multiplying out). Reference: Whittaker and Watson, op. cit., Section 20.53.
3. Euler's addition theorem for the quartic (used in res:P7.S5.R07.L19). Let B, k in C and let s be the meromorphic function with s(0) = 0, s'(0) = 1 and s'^2 = 1 + B s^2 + k s^4 (k nonzero, B^2 != 4k). Then s(u+v) (1 - k s(u)^2 s(v)^2) = s(u) s'(v) + s(v) s'(u). Reference: Whittaker and Watson, op. cit., Chapter XXII (the addition theorem for the Jacobian function sn, to which the general case reduces by a scaling of s and of the variable).

## REQUESTS TO OTHER FILES

- label_index.tsv (regenerated by the workflow): add res:P7.S5.R07.L12-L21 (they are new labels of this file; res:P7.S5.R08.L6-L8 are already present).
- P15_S8.tex, res:A.8.4: part (i) is now proved in the paper for the Weierstrass formal group (res:P7.S5.R08.L6-L8 when |2| = 1; res:P7.S5.R07.L17-L18 at every prime). The appendix proof could cite these instead of "citation from memory".
- Blueprint (editors only): the units P7.S5.R07 and P7.S5.R08 now use A.8.4 (ii) (R07, through L10) and no longer A.8.4 (i) (R08); deps lists may be updated.

## EDITORS' ITEMS

- Evidence, review response 4 (move the second root to P7.S5.R05, blueprint change): applied in the printed text as a cross-reference to res:P7.S5.R05 (iv), which prints and proves the root; blueprint not ours.
- Evidence, "A.8.4 is used by R08 and is not in its deps": dismissed (blueprint-only); R08 no longer uses A.8.4.
