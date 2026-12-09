# Closure report: P6_S4_b (unit P6.S4.R05, lemmas L1-L7)

Closing editor, job P6_S4_b+1, 2026-11-30. Build `P6_S4_b_close`: 16 pages (12 before), 0 undefined control sequences, 46 undefined
references (labels of other files, all in label_index.tsv, and the equation label eq:P4S5.stepPar of P4_S5.tex). Ledger remarks: 1
before, 1 after (rewritten: 3 items instead of 34).

## ITEMS

| Ledger label | item | kind | action |
|---|---|---|---|
| res:P6.S4.R05.ledger | (a) inert case of (LZ) in L1 | (2) | classical unramified doubling computation for unitary groups (Piatetski-Shapiro-Rallis; Li) cited; proved in the Lean (`GlobalTheory.InertZeta.unramDoublingInert`, `GlobalTheory.LocZetaInertAd.localZetaOn_inert`); App. A request 1 |
| res:P6.S4.R05.ledger | (a) (PB) at split and inert places in L1 | (2) | classical bound for bounded spherical functions, cited via res:P6.S3.R02.ledger (i); pointers `Core.Rk.BdSplit.paramBound_split`, `Core.Rk.ParamInert.paramBoundOn_nonsplit` |
| res:P6.S4.R05.ledger | (b1) data of the pair, eta-tilde (L3 Step 2) | (3) | sentence + pointers |
| res:P6.S4.R05.ledger | (b2) non-zero Fock vector (L3 Step 3) | (3) | sentence + pointer `Core.Rk.RealOcc.pt_ne` |
| res:P6.S4.R05.ledger | (b3) Weil coefficient of the Fock vector | (4) | Schur's-lemma argument written in Step 3 |
| res:P6.S4.R05.ledger | (b4) matrix coefficient of alpha o y-tilde | (4) | Schur's-lemma argument written in Step 3 |
| res:P6.S4.R05.ledger | (b5) cusp form fixed by K(Z) | (3) | sentence + pointer |
| res:P6.S4.R05.ledger | (b6) Satake parameters of alpha o y-tilde | (3) | sentence + pointer |
| res:P6.S4.R05.ledger | (b7) Fock vector spherical off Z, K(Z)-fixed | (3) | sentence + pointer |
| res:P6.S4.R05.ledger | (c1) Satake family from Satake's isomorphism (L4 (i)) | (2) | res:P6.S3.R02.ledger (i) + pointer |
| res:P6.S4.R05.ledger | (c2) bounded eigenfunction parameter bound (L4 (ii)) | (2) | res:A.6.3 + trivial bound + pointers |
| res:P6.S4.R05.ledger | (c3) matched Hecke operators commute with theta_F | (3) | change of variables + lowest K-type (A.6.1, A.6.2) + pointers |
| res:P6.S4.R05.ledger | (c4) inert matching | (1) | cited res:P4.S5.R01 (b) + pointers |
| res:P6.S4.R05.ledger | (c4) split matching | (2) | classical split Hecke correspondence (Rallis 1982) + pointer; App. A request 4 |
| res:P6.S4.R05.ledger | (c5) unramified correspondence; agreement with res:P4.S5.R02 not checked | (2) | normalisation checked: eq. (unr) = stepPar of res:P4.S5.R02 for (S,T)=(W_j,V_j), (chi_S,chi_T)=(chi_V,chi_W); restrictions of chi_W, chi_V made explicit; downward form pointed to the Lean |
| res:P6.S4.R05.ledger | (d1) integrability | (3) | growth bound sentence + pointer |
| res:P6.S4.R05.ledger | (d2) vanishing on iota(v,w) Fock functions | (4) | Schur/trace argument written (L5 (i) Step (a)) |
| res:P6.S4.R05.ledger | (d3) generation by joint harmonics | (2) | Kashiwara-Vergne / Howe cited; proved in the Lean (318 declarations); App. A request 3 |
| res:P6.S4.R05.ledger | (d4) Sobolev continuity | (3) | sentence + pointer |
| res:P6.S4.R05.ledger | (d5) finite-like functions are Sobolev limits of Fock functions | (4) | density + vacuum projector argument written (Step (c)) |
| res:P6.S4.R05.ledger | (d6) span of level-type vectors and differences | (3) | sentence + pointer |
| res:P6.S4.R05.ledger | (d7) level acts by the inverse character | (3) | sentence + pointer |
| res:P6.S4.R05.ledger | (d8) span of clean vectors and averages | (3) | finite-group sentence + pointer |
| res:P6.S4.R05.ledger | (d9) averages lie in the kernel | (3) | sentence + pointer |
| res:P6.S4.R05.ledger | (d10) clean level-type functions in the span of translates of finite-like ones | (5) | STILL OPEN, Ledger (i) |
| res:P6.S4.R05.ledger | (d11) translates of definite forms | (3) | sentences + pointers |
| res:P6.S4.R05.ledger | (d12) wall-space elements determined by the lowest K-type | (2) | A.6.1, A.6.2 + pointer `LiftRows.spanP_of_given` |
| res:P6.S4.R05.ledger | (d13) convolution of level operators | (3) | sentence + pointers |
| res:P6.S4.R05.ledger | (d14) good type killed by mirabolic and transvection averages | (5) | sketched (Harish-Chandra argument); STILL OPEN, Ledger (ii) (good types not unfolded) |
| res:P6.S4.R05.ledger | (e1) theta_G^* theta_G preserves eigenvectors | (4) | argument written |
| res:P6.S4.R05.ledger | (e2) laws of the good projector | (3) | sentence + pointer |
| res:P6.S4.R05.ledger | (e3) theta_G^* of a good vector is of good type | (4) | argument written |
| res:P6.S4.R05.ledger | laws (G1), (G2), (G5), (G6), (G3), (W2), (W3) not unfolded; no unit for real data, family data, faces | (5) | STILL OPEN, Ledger (iii) (same as rem:P6.S4.R03.ledger (ii)) |
| res:P6.S4.R05.ledger | Satake dictionary (Satake eigenvalues, base change) | (1) | cited res:P4.S5.R02 (a)(i),(ii) in the definition of a Satake family |

## CHANGED OR ADDED RESULTS

No numbered result was added and no printed statement text was changed. Two definitions used in statements were made explicit
(definition only; the auditor should check them against `IsWeilDatumO.resS/resT` and `LFun.IsSysParam`):
- res:P6.S4.R05 - changed (definition only): "has a string" and "Satake family" now state the restrictions chi_W -> eta^{r+t}, chi_V -> eta^r and the Satake eigenvalues N(w)^{i(n-i)/2} e_i, Sat_U with bc_n (as in P4.S5.R02 (a)).
- res:P6.S4.R05.L3 - changed (definition only): same definitions (has a string, chi_V).
- res:P6.S4.R05.L4 - changed (definition only): same definitions (Satake family; chi_V, chi_W in eq. (unr)).
- res:P6.S4.R05.L6 - changed (definition only): same definitions (has a string).
- res:P6.S4.R05.L7 - changed (definition only): same definitions (has a string, Satake family).

## STILL OPEN

- res:P6.S4.R05.ledger (i): local generation in the proof of res:P6.S4.R05.L5 (ii): every clean level-type theta function lies in the span of the translates of finite-like theta functions. Lean: `GlobalTheory.T.thetaFunction_levelType_mem_span_translates` (407 declarations) = `GlobalTheory.DownLift.GenFinite.gen_of_type_clean`, with `GlobalTheory.T.local_generation_thetaFun_at_type_prime` (120), `GlobalTheory.T.localGeneration_thetaFunctions_twistPlace` (140), `GlobalTheory.T.thetaFunction_localGeneration_splitPlaceOffLevels` (71), `GlobalTheory.T.thetaFunction_local_generation_inertPlace_offLevel` (15, Howe).
- res:P6.S4.R05.ledger (ii): vanishing of c_{P,v,tr,s} * e^good in res:P6.S4.R05.L5 (iv); needs the good-type conditions (G5) unfolded and the Harish-Chandra argument for GL_r(k_P). Lean: `GlobalTheory.T.goodProjector_conv_mirabolicAvg_eq_zero` (16), `GlobalTheory.GoodTypeNoChi.seriesKillsAvg` (45).
- res:P6.S4.R05.ledger (iii): full clause lists of (G1)-(G7), (W2), (W3) and a defining unit for real data, family data, faces. Lean: `GlobalTheory.LiftRows.Given`, `GlobalTheory.Hk3.Core` (RealDat.IsModels 21 clauses, IsChain 11, IsThP 7, IsFam 8), `Formalism.IndefR.Links.RealDat.FullP`, `Formalism.IndefR.WeilFull.IsWeilFull`.

## APPENDIX A REQUESTS

1. Unramified doubling zeta integral for unitary groups at inert places (used in res:P6.S4.R05.L1). Let E_w/F_v be an unramified quadratic extension of non-archimedean local fields of characteristic 0 (residue cardinality q of F_v), V a hermitian space over E_w of rank n with a self-dual lattice L and hyperspecial stabiliser K, U = U(V), dg the Haar measure with vol(K) = 1, chi a unitary character of E_w^x, unramified, with chi|F_v^x = eta^b (eta the quadratic character of E_w/F_v), and Phi_s the K-spherical section, normalised by Phi_s(1) = 1, of the degenerate principal series of U(V + (-V)) attached to the character chi^{-1} on the Siegel parabolic stabilising the diagonal (normalisation of res:A.5.8 (a)). Let pi be an irreducible unramified representation of U with Satake parameter alpha (base-change multiset bc_n(alpha)) and c its spherical matrix coefficient with c(1) = 1. Then for Re s > n (in particular in the range of absolute convergence) the integral of Phi_s(iota(g,1)) c(g) over U converges absolutely and equals L(s + 1/2, pi x chi^{-1}) / d_v(s), where L(s, pi x chi^{-1}) = prod over beta in bc_n(alpha) of (1 - beta chi(varpi)^{-1} q_w^{-s})^{-1} (q_w = q^2) and d_v(s) = prod_{i=0}^{n-1} L_v(2s + n - i, eta^{b+i}). References: I. Piatetski-Shapiro and S. Rallis, L-functions for the classical groups, in Lecture Notes in Math. 1254 (1987), Part A (the unramified computation); J.-S. Li, Non-vanishing theorems for the cohomology of certain arithmetic quotients, J. reine angew. Math. 428 (1992) (unitary groups). The formalization proves it (`GlobalTheory.InertZeta.unramDoublingInert`).
2. Uniqueness of zonal spherical functions on GL_N(F_v) (used in res:P6.S5.R03.L5 (a), file P6_S5_a; listed there too). Let F_v be a non-archimedean local field, K_N = GL_N(O_v), alpha in (C^x)^N. Every bi-K_N-invariant function f on GL_N(F_v) which is an eigenfunction of the Hecke operators T_s (sum over K_N varpi^{1_s} K_N / K_N) with eigenvalues N_v^{|s|(N-|s|)/2} e_{|s|}(alpha) satisfies f = f(1) omega_alpha, where omega_alpha(y) = integral over K_N of psi_alpha(k y) dk is the zonal spherical function of parameter alpha (psi_alpha the right K_N-invariant function transforming on the left under the upper triangular Borel subgroup by the unramified character of parameter alpha times the square root of the modulus character), and omega_alpha(1) = 1. Reference: I. G. Macdonald, Spherical functions on a group of p-adic type, Ramanujan Institute, Madras (1971), chapter IV.
3. Generation of the Fock space of a compact dual pair by joint harmonics (used in res:P6.S4.R05.L5 (i)). Let (U(V), U(W)) be a dual pair with V positive definite, at a real place, in the Fock model on the polynomials P. For every irreducible representation sigma of the compact group U(V)(R) occurring in P, the sigma-isotypic part of P is generated, as a module over the complexified Lie algebra of U(W)(R), by the joint harmonics of type sigma (the lowest K-type of the corresponding irreducible (g,K)-module theta(sigma)), and theta(sigma) is irreducible. References: M. Kashiwara and M. Vergne, On the Segal-Shale-Weil representations and harmonic polynomials, Invent. Math. 44 (1978), sections 4-6; R. Howe, Transcending classical invariant theory, J. Amer. Math. Soc. 2 (1989). (Possibly to be merged with res:A.5.11 (c).)
4. Hecke operators on the lattice vacuum of the Weil representation of (GL_n, GL_{n+t}) at a split place (used in res:P6.S4.R05.L4 (iii), as in the proof of res:P4.S5.R02 (a)). Let F_v be a non-archimedean local field with residue cardinality q, phi_0 the characteristic function of M_{(n+t) x n}(O_v) in the Weil representation of GL_n(F_v) x GL_{n+t}(F_v) twisted by unramified characters chi_S, chi_T. For 0 <= k <= n + t let T'_k be the standard generator of the spherical Hecke algebra of GL_{n+t}(F_v) and T_j those of GL_n(F_v). Then T'_k phi_0 equals the action on phi_0 of the dual of the combination sum_{j <= min(k,n)} q^{(n-j)(k-j)} [t choose k-j]_q (chi_S(varpi) q^{n/2})^{-k} (chi_T(varpi) q^{(n+t)/2})^{j} T_j, where [t choose i]_q is the Gaussian binomial coefficient; this matrix is upper triangular with non-zero diagonal; symmetrically, with the roles of the two groups and of chi_S, chi_T exchanged, when the first group is the larger one. Reference: S. Rallis, Langlands' functoriality and the Weil representation, Amer. J. Math. 104 (1982), the split case; the coefficients in the form of the formal statement `GlobalTheory.Hk3.SplitMatch.match_split` (statement read).

## REQUESTS TO OTHER FILES

- P6_S3 (res:P6.S3.R02.ledger (i)): state the trivial bound also for a spherical vector with a bounded non-zero matrix coefficient (not only for unitarisable representations); res:P6.S4.R05.L1 (PB) cites it in that form (Lean `GlobalTheory.Core.Rk.BdSplit.paramBound_split`, `GlobalTheory.Core.Rk.ParamInert.paramBoundOn_nonsplit`).
- P4_S5 (res:P4.S5.R02): the parameter transfer is stated for the upward direction; res:P6.S4.R05.L4 (iv) needs the downward form (a non-zero theta integral of a spherical eigenvector of U(T) gives a spherical eigenvector of U(S) with the same relation). A sentence there that the relation is symmetric (Lean `GlobalTheory.DownInert.unrCorr_inert`, `GlobalTheory.SplitCorr.unrCorr_at`) would allow a pure citation.
- P6_S4_a / editors: a defining unit for real data with all clauses of the laws (`Formalism.IndefR.Links.RealDat.IsModels`, `IsChain`, `IsThP`, `IsFam`, `GlobalTheory.LiftRows.Given`, `GoodTypes`, `FWT.QGuard`, `ParameterChoice'`); used by res:P6.S4.R05 and its lemmas.

## EDITORS' ITEMS

- Forward reference to P14.S4.O00b for the bundle (evidence lines 74, 138): dismissed, already removed by the referee (F2); (G) listed as (G1)-(G7).
- "Not repairable here" (evidence line 192): applied in part: Satake dictionary now cited to res:P4.S5.R02 (a); the laws remain in Ledger (iii).
- Normalisation of res:P4.S5.R02 against eq. (unr) (referee F16, ledger (c5)): applied (checked; convention of chi_V, chi_W made explicit).
