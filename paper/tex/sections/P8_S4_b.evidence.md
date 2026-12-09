# Evidence: chunk P8_S4_b (unit P8.S4.R16, "Lemma E: cut-off energy of a word")

Output: `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_b.tex` (body only). Build: OK, 16 pages, 0 undefined control
sequences, 0 overfull boxes > 10pt. The only undefined references are to `res:P8.S4.R12` (another chunk), as expected.

## Structure written (split required; tracing queue read)

| label | kind | content | Lean |
|---|---|---|---|
| `res:P8.S4.R16.D1` | definition | radial model: parameters, types, domain, measure, operator pairs, hat operators, bounded set, Capelli operator C(Y), signed form C_l, cut, interlacing | `M.Par`, `M.Ty`, `M.rho`, `M.Nrm`, `M.wC`, `M.aC`, `MA.Qset`, `MA.mu0`, `MA.Gq`, `MA.Wq`, `MA.anQ`, `MA.DAlg`, `MA.IsModelLevel`, `MA.SS`, `MA.QQr`, `R.LevelData`, `Wd.C0`, `MA.hatSet`, `MA.bddSet`, `I.OnCut`, `C7.LamInterlaces` |
| `res:P8.S4.R16.D2` | definition | decay / adjointness of order m, eigen-relations, cut-off function, cut-off energy, admitted, size | `MA.JDecay`, `MA.JAdj`, `MA.JEigen`, `LE.Cut`, `MA.chiJ`, `MA.cutoffEnergyForm`, `LE.Sys.admitted`, `LE.Sys.size` |
| `res:P8.S4.R16.D3` | definition | abstract energy step and hypotheses (H1)-(H12) | `LE.Step`, `LE.Step.Imports`, `LE.conjS`, `LE.dS`, `LE.JetLocal`, `LE.PolyS`, `LE.th`, `LE.C7` |
| `res:P8.S4.R16.L1` | lemma | Leibniz rule | `P.LEx2.leibniz`, `LE.Leibniz` |
| `res:P8.S4.R16.L2` | lemma | energy identity for one step (StepClaim) | `P.LEx2.stepClaim`, `LE.StepClaim` |
| `res:P8.S4.R16.D4` | definition | energy systems and families (F1)-(F6) | `LE.Sys`, `LE.Fam`, `LE.Fam.Imports`, `LE.Sys.box`, `LE.Sys.OnBoxes`, `LE.Sys.jn` |
| `res:P8.S4.R16.L3` | lemma | abstract Lemma E | `P.le_E_proof`, `LE.LemmaE`, `P.LEx2.lemmaE`, `P.LEx2.le_eFromConstituents_proof` |
| `res:P8.S4.R16.D5` | construction | the model energy system | `MA.sysQ`, `MA.stepQ`, `MA.famQ`, `MA.famPre`, `MA.Xw`, `MA.gL`, `MA.gstL`, `MA.g1`, `MA.g2`, `MA.dwW`, `MA.ptMat`, `Fr.cs`, `Fr.xs`, `Wd.qw`, `Fr.ofWord` |
| `res:P8.S4.R16.L4` | lemma | frame of a cut word (positivity of c, X_w = g_e Psi, words identity) | `P.model_frame_analytic`, `MA.ModelFrameAn`, `MA.FrameConcl`, `P.model_words`, `MA.ModelWordsD`, `P.MAx3.F.Xw_eq` |
| `res:P8.S4.R16.L5` | lemma | model steps satisfy (H1)-(H12), sigma = 4N, C_R = sqrt(176e^7+2e^14), C_d = e^12, C_P = e^3 | `P.induction_imports`, `MA.StepImportsQ`, `P.induction_imports_of_parts`, `MA.Hyps` |
| `res:P8.S4.R16.L6` | lemma | family hypotheses, polynomiality in the points, form of Theorem P (model), norm | `P.family_imports`, `MA.FamImportsQ`, `P.factor_exists`, `P.first_identity`, `MA.EnergyPolynomialInPoints`, `P.theorem_P`, `MA.ThmPQ`, `P.theorem_P_form`, `P.theorem_P_adjoint`, `P.theorem_P_weight`, `P.jacobi_square_integrable`, `P.jacobi_norm` |
| `res:P8.S4.R16` | theorem | Lemma E (model) | `P.lemma_model`, `MA.LemmaEModel` |
| `res:P8.S4.R16.ledger` | remark | Ledger (7 items) | see below |

(All names abbreviated here with the prefix `Formalism.FourierDecayAlt.` removed; the tex uses full names.)

## Lean declarations read

PROOF-READ (proof body read, text follows it):
- `P.lemma_model` (assembly: `lemma_model_of_parts le_E_proof constants_choice induction_imports family_imports roots_outside first_identity jacobi_square_integrable theorem_P jacobi_norm`).
- `P.lemma_model_of_parts` (constants C2 = 64(1+2e sqrt(C7 CR Cd CP)), C6 = 6 C2; L = C2 N (r+1)^2; builds `MA.Hyps`).
- `P.le_E_proof` -> `P.LEx2.lemmaE_closed` -> `P.LEx2.lemmaE` (assembly of the parts) and `P.LEx2.le_eFromConstituents_proof` (Step A, ClaimAll, BoxLimitFromClaim, ReduceToBoxes).
- `P.LEx2.le_reduceToBoxes_proof` (first 50 lines: polynomial Q0 = sg0^N jn prod_a prod_s (X_a + lam_s), grid of k+2r+2 points per box).
- `P.LEx2.stepClaim` (assembly of the step parts); `P.LEx2.adj` (first 45 lines: Star identity via the cut-off limit eps2 -> 0, lemma L3 of that file).
- `P.induction_imports`, `P.induction_imports_of_parts` (CP = e^3), `P.MAx3.R.weightRatio` (first 40 lines: Cd = e^12, phR <= e^2, psR <= e, middle third), `P.MAx3.R.residues` (first 30 lines: CR = sqrt(176e^7+2e^14), split dSS - dL), `P.fifth_identity_first`, `P.MAx3.G.conjS_gL` (shift formula via `hat_Gs`, `D_comm`), `P.fourth_identity`, `P.jet_module_closed`, `P.weight_positive`, `P.measure_regular`, `P.polynomial_regular`, `P.probability_ratio`, `P.third_identity`, `P.third_identity_signed`, `P.MAx3.F.third_identity_frame` (read, structure only: frame, DnM, Kop, part_eigen; the frame algebra is not reconstructed, see Ledger 2).
- `P.family_imports`, `P.factor_exists` (top level: monPoly, Bm, Bi, BB_le, inv_prop), `P.family_restriction`.
- `P.first_identity` (= `MAx3.I1.first_identity_of_form MAx3.Z.intForm`, structure only).
- `P.theorem_P` (= ThmPForm, ThmPAdj, ThmPGw), `P.theorem_P_form`, `P.theorem_P_adjoint` (first 30 lines), `P.theorem_P_weight`.
- `P.jacobi_square_integrable`, `P.jacobi_norm`, `P.start_admissible`, `P.model_frame_analytic`, `P.model_frame_algebra`, `P.sites_admissible`, `P.analytic_laws` (assembly lines).
- Definitions read in full: `StatementMA.lean` (all 786 lines), `StatementLE.lean` lines 1-589, `StatementM.lean` lines 1-260, `StatementR.lean` lines 1-135, `StatementWd.lean` lines 1-160, `StatementFr.lean` lines 50-99, 180-243, `StatementI.lean` lines 1-30, `StatementE.lean` lines 7-30, `C7.LamInterlaces`, `C7.PSign`, `YangianSpanCharacter.T.Tm`.

STATEMENT-READ (statement only):
- All parts of the abstract step argument: `LE.TermZero`, `LE.CoefIntegrable`, `LE.Adj`, `LE.EFinite`, `LE.CSTerm`, `LE.ShiftBound`, `LE.MarkovTerm`, `LE.TermBound`, `LE.GeomSum`, `LE.EnergyStep`, `LE.Absorb`, `LE.Uniform`, `LE.UniformBound`, `LE.FatouStep`, `LE.DomConv`, `LE.ThetaBound`, `LE.ThetaLimit`, `LE.CutBound`, `LE.CutTheta`, `E.CauchyTheta`, `E.MarkovVector`, `E.AMarkov`; and of the abstract limit argument: `LE.LimitA`, `LE.CutoffLimitInL2`, `LE.PairLimit`, `LE.LimitB`, `LE.InterpolationCoefficientsInL2`, `LE.GridConvergence`, `LE.ConstSign`, `LE.PRatioMiddle`, `LE.Constants`, `LE.BoxesFit`, `LE.ClaimInduction`, `LE.ClaimAll`, `LE.BoxLimitFromClaim`.
- `P.MAx3.G.hat_Gs`, `P.MAx3.G.Gs`, `P.polynomial_sign` (C7.PSign), `P.roots_outside`, `P.MAx3.F.level_unique`, `P.cauchy_theta_identity` (plus its first 5 lines: Cauchy estimate with radius 1/(4 sigma)), `P.markov_inequality_vector` (= markovVector_of markov_inequality).

## Route of the written proofs vs the Lean

- L2 (energy identity for a step): Steps 1-6 follow the decomposition of `P.LEx2.stepClaim` into Adj (Star), CSTerm, ShiftBound, MarkovTerm, TermBound, GeomSum, EnergyStep, Absorb, UniformBound, FatouStep, DomConv. The text derives each part from the statements of these parts (their proof bodies were not read except `adj`); the constants of the derivations match the Lean statements exactly (C7 = Cd CP (1+CR)^2, (2(r+1)^2/L)^(2p), e (4 sigma)^p, 8 sigma (r+1)^2/L, the geometric bound 1/2, M <= 2 A0). The inequality (b + CR a)^2 <= (1+CR)(b^2 + CR a^2) in Step 2 is my derivation of ShiftBound (INFERRED route, statement matches).
- L3 Step C: follows LimitA, CutoffLimitInL2, PairLimit, LimitB; the explanation of LimitA by Lagrange interpolation and boundedness of B is INFERRED from the statements of `LE.InterpolationCoefficientsInL2` and `LE.LimitA`.
- L5 (H3),(H12) and the sign rule: the interlacing argument is my own short derivation of `roots_outside` / `C7.PSign` / `LE.PRatioMiddle` (INFERRED route; statements match). (H9): follows `MAx3.G.conjS_gL` + `hat_Gs`; the conjugation identities G^{-s} p_i G^s = p_i + s etc. are my derivation of `hat_Gs` (INFERRED, short computation).
- L4 proof, L5 (H4), (H5), (H8), (H10), (H11) and L6 (a), (b): mechanisms described from the structure of the Lean proofs; the real arguments are in the Ledger (see below). The description of B and mon in L6(a) is INFERRED from the names `monPoly`, `monL`, `Bm`, `Bi`, `BB_le`, `inv_prop`.
- The remark after D1 (degree of C(Y) <= k+2r+1, entries of Q(Y) of degree <= k+1) is INFERRED from the definitions; it agrees with the degree bound in `LE.Sys.I1`.

## Disagreements between the sketch and Lean (Lean followed)

1. The sketch omits the hypotheses of `MA.HidaSetting`: P admissible (`M.Par.OK`), 1 <= l <= k, the model level, lambda interlacing both u and u' (`C7.LamInterlaces`), alpha < beta, and every point of [alpha, beta] on the cut at level l (`I.OnCut`). They are in the printed statement.
2. The energy form uses the signed Capelli operators C_l(Y) = (-1)^(k-l) C(Y) (the start `startM` has QQ = sgn(l) QQr), whereas the eigen-relations use the unsigned C(Y) (`JEigen` uses `QQr`). Printed as such.
3. Lean words are lists of (Bool x R); the Boolean labels are not used by `cutoffEnergyForm`, `admitted` or `size`. The printed statement quantifies over finite sequences of points.
4. "size of w in the model" = prod |P_lambda(y_i)|, P_lambda(Y) = prod_s (Y + lambda_s): printed explicitly.
5. The constants are existential in `MA.LemmaEModel`; the proof `lemma_model_of_parts` gives C2 = 64(1 + 2e sqrt(C7)), C6 = 6 C2 with C7 = e^15 (1 + sqrt(176 e^7 + 2 e^14))^2 (CR from `MAx3.R.residues`, Cd = e^12 from `MAx3.R.weightRatio`, CP = e^3 from `induction_imports_of_parts`). The printed theorem states these values.
6. The SR-chief note "end of the display cut by the reading window: confirm the limit": confirmed. The limit is `nhds (size w * integral sum_pi |j_pi|^2 d mu0)` along `nhdsWithin 0 (Ioi 0)`.

## Results used that are not in the unit's deps

- None from other units besides `P8.S4.R12` (frame theorem `MA.ModelFrameAn` and the level-start properties). Note: `P8.S4.R12` is Ready D (statement not established). This chunk uses from it exactly: the model start is a level start (`MA.StartOKD`, Lean root of R12 `P.start_admissible`) and the frame theorem for cut words (`P.model_frame_analytic`, proved by `model_frame_algebra` from `start_admissible` and the frame recursions `plus_letter_maps_frames`, `minus_letter_maps_frames` of R12's tracing queue), and the frame matrices F_w, E_w(Y), u_w. The editors must make sure that R12's statement contains `MA.ModelFrameAn` (or add it there).
- `MA.ThmPQ` (model "Theorem P") is proved inside this unit's cone by `P.theorem_P`; it is not the root of P8.S4.R21 (`P5.ThmPActualCpt`). No order problem.
- Classical facts quoted by name: A. A. Markov's inequality (Borwein-Erdelyi, GTM 161, Thm 5.1.8), Cauchy's estimates, Fatou's lemma, dominated and monotone convergence, Lagrange interpolation. None is an Appendix A entry.

## STATEMENT PASS (done although the unit is Ready B: the Lean statement names bundled predicates)

| Lean predicate | unfolded to (paper) | where |
|---|---|---|
| `M.Par`, `P.OK`, `P.TT`, `lo`, `hi`, `wid` | model parameter, admissibility, T = T T', lo, hi, wid | D1 |
| `M.Ty`, `M.rho` | types pi, rho_pi(i) = lo(i) + pi_i | D1 |
| `DQ P = anQ`, `Qp`, `SmQ`, `eulerQ`, `coordQ` | domain Q, C^infty(Q), Euler operators (coordinate times Wirtinger derivative) | D1 |
| `DAlg.Pr`, star, `fnP`, `pP`, `pbP`, `dzP`, `dzbP`, ... | operator pairs (X, X^sharp), involution, [f], p_i, bar p_i, partial, bar partial | D1 |
| `A P D` (matrices over Ty), `actA`, `ipA`, `ip0`, `mu0` | A_P, action by first components, pairing <f,g>, mu_0 = prod |c_i|^{-2} Leb | D1 |
| `LevelData` + `IsModelLevel` | all fields fixed to the model operators; level unique | D1 and remark |
| `nabA`, `nabsA`, `l0A`, `m0A`, `SS`, `Up`, `Nrm`, `aC` | nabla, nabla^*, l_0, m_0, S_i, N_i(pi), a_pi | D1 |
| `QQr`, `t11..t22`, `xC`, `xEx`, `wC`, `qC`/`qpoly` | Q(Y), x_pi, x_pi^(I), w_pi (quotient of division), frak q | D1 |
| `C0 QQ sites Y`, `sites`, `Ts`, `Tm`, `v0` | C(Y) = sum v_a^* Q_ab v_b, v = first column of T_{r-1}...T_0 | D1 |
| `LevelData.Ahat`, `R0`, `Ahatv`, `R0v`, `Tprod`, `Tvprod`, `Dr`, `Drb`, `D`, `Di`, `Db`, `Dbi` | hat operators, transfer matrices, D_r, bar D_r, D, bar D | D1 |
| `hatSet`, `bddSet` | H, frak b | D1 |
| `HidaSetting` | admissible P, 1 <= l <= k, model level, lambda interlaces u and u', alpha < beta, [alpha,beta] in the cut | theorem statement |
| `JDecay P L j m` | decay of order m | D2 (i) |
| `JAdj P L j m` (with `LE.SmoothLog`, `LE.ld`) | adjointness of order m | D2 (ii) |
| `JEigen P j lam` | C(Y) Psi = P_lambda(Y) Psi for real Y | D2 (iii) |
| `LE.Cut`, `Cut.sc`, `chiJ` | cut-off function chi, chi_kappa(G) Psi | D2 |
| `cutoffEnergyForm` | Re <C_l(y_{n-1}) ... C_l(y_0) chi_kappa(G) Psi, chi_kappa(G) Psi> | D2 |
| `(sysQ ...).admitted`, `.size` | admitted sequences (points in [alpha,beta], pairwise distance > 2), prod |P_lambda(y_i)| | D2 |
| `Filter.Tendsto ... (nhdsWithin 0 (Ioi 0))` | lim kappa -> 0+ | theorem |

No Lean identifier remains in the printed statement. Letters renamed because of rule C.1 (fixed letters): the cut-off parameter epsilon -> kappa (epsilon is the global exponent); the system j -> Psi (j is fixed); the Lean parameters u, u' -> upsilon, upsilon' (u is the word); weights d, dw -> varpi', varpi (d is fixed); the point q of Q -> z, the polynomial qC -> frak q (q is fixed). New local notation (proposed to the editors, W6): calQ, mu_0, G, W, Ty, rho_pi, frak q, N_i, a_pi, w_pi, calA, calA_P, p_i, nabla, S_i, T_i, hat A, hat R, calH, frak b, C(Y), C_l(Y), sfT = T T', theta_{kappa,sigma}, D^p (logarithmic derivative), the abstract step/system notation of D3, D4.

## DELEGATED TO THE FORMALIZATION (pointers of kind (c))

| # | declaration | evidence | why routine |
|---|---|---|---|
| 1 | `P.MAx3.F.level_unique` | STATEMENT-READ | the model level is determined field by field |
| 2 | `P.cauchy_theta_identity` | STATEMENT-READ (proof opening read) | Cauchy's estimate on a disc of radius 1/(4 sigma) |
| 3 | `P.LEx2.thetaLimit` | STATEMENT-READ | pointwise limits of an explicit function |
| 4 | `P.LEx2.coefIntegrable` | STATEMENT-READ | Lagrange interpolation of a polynomial in s |
| 5 | `P.LEx2.cutTheta` | STATEMENT-READ | Leibniz rule for log-derivatives with a cut-off |
| 6 | `P.LEx2.le_constants_proof` | STATEMENT-READ | arithmetic of the constants |
| 7 | `P.LEx2.le_boxesFit_proof` | STATEMENT-READ | arithmetic of the boxes |
| 8 | `P.LEx2.le_claimInduction_proof` | STATEMENT-READ | induction on the length |
| 9 | `P.LEx2.coefficient_L2` | STATEMENT-READ | Lagrange interpolation in several variables |
| 10 | `P.LEx2.cutBound` | STATEMENT-READ | scale invariance of log-derivatives, compact support of D^p chi |
| 11 | `P.LEx2.pairLimit` | STATEMENT-READ | L^2 convergence implies convergence of inner products |
| 12 | `P.LEx2.le_constSign_proof` | STATEMENT-READ | intermediate value theorem |
| 13 | `P.LEx2.gridConvergence` | STATEMENT-READ | Lagrange interpolation on a product grid |
| 14 | `P.measure_regular` | PROOF-READ | continuity implies measurability |
| 15 | `P.weight_positive` | PROOF-READ | product of positive factors |
| 16 | `P.roots_outside` | STATEMENT-READ | interlacing inequalities (argument given in text) |
| 17 | `P.polynomial_sign` | STATEMENT-READ | sign count (argument given in text) |
| 18 | `P.polynomial_regular` | PROOF-READ | continuity and non-vanishing |
| 19 | `P.probability_ratio` | PROOF-READ | ratio bound in the middle third (argument given in text) |
| 20 | `P.MAx3.G.polynomial_shift_identity` | STATEMENT-READ | degree count from the shift formula |
| 21 | `P.jet_module_closed` | PROOF-READ (top level) | induction on monomials of first-order operators |
| 22 | `P.factor_chosen` | STATEMENT-READ | choice of a pair once one exists |
| 23 | `P.family_restriction` | PROOF-READ (top level) | positivity and jet-locality as for the steps |
| 24 | `P.theorem_P_form` | PROOF-READ | rewriting with L4(c) |
| 25 | `P.theorem_P_weight` | PROOF-READ | rewriting with L4(a),(b) and Fubini for finite sums |
| 26 | `P.jacobi_square_integrable` | PROOF-READ | decay hypothesis for the empty word |
| 27 | `P.jacobi_norm` | PROOF-READ | c_empty = 1, W^0 = 1 |
| 28 | `P.lemma_model_of_parts` | PROOF-READ | assembly of the hypothesis bundle |

Further inline pointers accompany arguments that are written out in the text (not delegations): `P.LEx2.A.shiftBound`, `P.markov_inequality_vector` (Markov's inequality is classical, cited), `P.LEx2.markovTerm`, `P.LEx2.limitA`, `P.LEx2.limit_L2`, `P.MAx3.G.hat_Gs`, `P.MAx3.G.conjS_gL`; and two assembly pointers next to a ledgered step: `P.third_identity_signed`, `P.third_identity`. The remaining pointers are the Lean entry points in the Ledger remark.

## Ledger (real arguments not reconstructed; remark `res:P8.S4.R16.ledger`)

1. Words identity for the model sites and identification X_w(e) = g_{w,e} Psi (L4 (b), (c)): `Formalism.FourierDecayAlt.P.model_words`, `Formalism.FourierDecayAlt.P.MAx3.F.Xw_eq` (the frame theorem itself, `P.model_frame_analytic`, belongs to P8.S4.R12).
2. Frame computation behind the signed energy identity (H4): `Formalism.FourierDecayAlt.P.MAx3.F.third_identity_frame`.
3. Adjointness of the model steps (H5) and the adjointness step of L6 (c), from the hypothesis on Psi: `Formalism.FourierDecayAlt.P.adjoint_bounded`, `Formalism.FourierDecayAlt.P.theorem_P_adjoint`.
4. Integrability and continuity (H8) with sigma = 4N: `Formalism.FourierDecayAlt.P.fourth_identity_dual`.
5. Residue estimate (H10) (C_R^2 = 176e^7 + 2e^14) and weight-ratio estimate (H11) (C_d = e^12): `Formalism.FourierDecayAlt.P.MAx3.R.residues`, `Formalism.FourierDecayAlt.P.MAx3.R.weightRatio`.
6. Construction of the bounded, boundedly invertible B_Y and of mon_y (L6 (a)): `Formalism.FourierDecayAlt.P.factor_exists`.
7. Integrability of the coefficient pairings in the polynomial expansion of the cut-off energy (L6 (b)): `Formalism.FourierDecayAlt.P.MAx3.I1.first_identity_of_form`.

## Page count

Harness: `OK P8_S4_b pages=16` (planned 20, cap 32).

## REVIEW RESPONSES

Referee report: `E:/Riemann Hypothesis/paper/tex/reviews/P8_S4_b.review.md`. One line per finding (F1-F9 of the report).

- F1 (blocker: word frames undefined; frame theorem attributed to R12, which does not state it): added definition `res:P8.S4.R16.D6` (word matrices, `ins_a`, start frame, raising-letter recursion of F_y and E_y(Z) following `Fr.FrameData.plus` / `Fr.Start.frame`, vectors u_y following `Wd.uw`/`Wd.bT`/`Wd.vlet`, word matrix R_y following `Wd.RRw`/`Wd.TTw`/`Wd.Rh0`, g_{y,e} = `MA.gRing`); the introductory sentence now says that R12 as written contains only the level-start property; L4 restated with the frame theorem as (d), proof of (c) written from (d) and the words identity, proof of (b) by induction with the inductive step ledgered (`P.MAx3.F.key_alg`); Ledger item (1) = frame theorem, entry `P.model_frame_analytic` (`MA.ModelFrameAn`, via `P.model_frame_algebra`). NOT REPAIRED in substance: the proof of the frame theorem is not reconstructed; editors must add `MA.ModelFrameAn` to R12 or keep the Ledger item.
- F2 (major: `P.theorem_P_weight` hides an integrability estimate): L6(c) now states that each term W^{N'} c |X_Y(e,pi)|^2 must be integrable and how the formalization proves it (normal form `P.MAx3.I4.Xw_rep`, `P.MAx3.PG.chi_bound`, `P.MAx3.PG.term_integrable`, decay hypothesis); recorded in Ledger item (5); `theorem_P_weight` is now cited only for the assembly.
- F3 (existence of the model level): remark after D1 now cites existence (`P.level_exists_alt` with `P.analytic_laws`) besides uniqueness.
- F4 (C(Y) polynomial only for real Y): remark after D1 corrected.
- F5 (sign rule in the remark after D2): interlacing hypothesis added; forward reference phrased as "see".
- F6 (weight-ratio estimate reconstructible): (H11) written out in the proof of L5 following `P.MAx3.R.weightRatio` (sign facts on the cut, letter products in [1,e] and [1,e^2], polynomial ratios e^3, e^3, e^6, total e^12); Ledger item now covers only (H10).
- F7 (G^sharp imprecise): D5 now defines gamma_0(Y), gamma_1(Y) and G^sharp U = sum_b gamma_b(Y)^* U(b,.) as in `MA.gstL`.
- F8 (`thetaLimit` pointer covered only the limits): monotonicity separated (evident from the formula); pointer now for the two limits only.
- F9 (notation): k -> \mathsf k, r -> \mathsf r in all math (script restricted to math mode, 170 replacements, reviewed), T, T' -> \mathsf T, \mathsf T', the product written \mathsf T\mathsf T' (removing the clash with P8_S4_a), a_pi -> \mathsf a_pi, start element e(Z) -> \mathsf e(Z) (as in R12). NOT CHANGED: local reuse of the fixed letters a (box index), b, f, m, n, q, u; needs a section-wide decision by the editors.

### Pointers added by the referee (kind (c))

| declaration | evidence | why routine |
|---|---|---|
| `P.level_exists_alt` | STATEMENT-READ (4-line proof calling `levelExists`) | the defining relations of a level are direct computations in the model algebra (cf. R12.L3) |
| `P.analytic_laws` | STATEMENT-READ (assembly of five law checks) | Leibniz rule, coordinates, commutation, units, non-triviality of C^infty(Q) |

Pointers now attached to written-out arguments (not delegations): `P.MAx3.R.weightRatio` (H11, PROOF-READ in full). `P.theorem_P_weight` (PROOF-READ) is cited only for the assembly; its integrability step is Ledger item (5).

### Build after repair

`python build_section.py .../P8_S4_b.tex --name P8_S4_b`: OK, 19 pages, 0 undefined control sequences, 0 overfull boxes > 10pt; undefined references only to `res:P8.S4.R12` (other chunk).


## CLOSURE (closing editor, job P8_S4_b+1, 2026-11-30)

The Ledger remark `res:P8.S4.R16.ledger` had 8 items. Per item:

| item | kind | Lean read | action |
|---|---|---|---|
| (1) frame theorem for cut words, L4(a),(d) | (1) written elsewhere now + (4) | `P.model_frame_analytic` (PROOF-READ: 2 lines), `P.model_frame_algebra` (PROOF-READ: assembly), `P.frame_of_admissible_word` (PROOF-READ), `Fr.FrameAll`, `Fr.IsFrame`, `MA.ModelFrameAn`, `MA.FrameConcl`, `M.CutWord` (STATEMENT-READ) | The general frame theorem is now written as `res:P8.S4.R21.L19` (file P8_S4_c, same job). Proof of L4(a),(d) rewritten: model level datum + R12 start datum are an instance of L19; D6 frames = frames of L3(f) for plus letters; (d) = L19(d); (a) = `res:P8.S4.R21.L6` with positivity from `res:P8.S4.R21.L5`. |
| (2) words identity, and inductive step of L4(b) | (4) | `P.model_words`, `P.MAx2.R2.modelWordsD`, `P.MAx2.R2.first_clause`, `P.MAx2.R2.form_low` (PROOF-READ); `Wd.SiteStep`, `Wd.ExchangePlusFactor`, `Wd.XpFix`, `Wd.EntryOne`, `Wd.CwEigen`, `Wd.SitesOK`, `T.WeylRel`, `Wd.Cw`, `Wd.C0`, `Wd.TTFactor` (STATEMENT-READ); `P.MAx3.F.key_alg`, `P.MAx3.F.Xw_eq`, `Fr.NewLetterPlus` (STATEMENT-READ) | New lemma `res:P8.S4.R16.L7` (words identity, (i) and (ii)) with a structured proof: exchange relation of the site Lax matrices with the R-matrix products, site step by induction (written), entry at 0, conclusion. L4(b) inductive step written in full (u_(Y,y) = v(Y) u_y, F_(Y,y) = ins_a(Z_a) F_y, Z_a v(Y) = (gamma_0, gamma_1)). L4(c) cites L7(i). |
| (3) frame computation behind (H4) | (4) | `P.MAx3.F.third_identity_frame` (PROOF-READ), `P.third_identity_signed`, `P.third_identity` (STATEMENT-READ) | (H4) written: Gamma_Y = Z_a v(Y); L4(d) for y and (Y,y) gives Z_a^* D' Z_a = W^n diag(c_y) F_y Q_y(Y) F_y^{-1}; site operators commute with F_y; L7(ii) and the eigen-relation. |
| (4) adjointness (H5), L6(c) | (5) still open | `P.adjoint_bounded` (PROOF-READ), `P.MAx3.AB.QA_left`, `QA_right` (PROOF-READ), `P.MAx3.H.NormalFormTwo`, `P.MAx3.H.Term2`, `P.MAx3.H.Hyp` (STATEMENT-READ) | Kept as Ledger item (1), restated with the mechanism (normal form b D^{-i} Dbar^{-i'} h_1...h_q) and size. |
| (5) integrability (H8), L6(c) | (5) still open | `P.fourth_identity_dual` (PROOF-READ head), `P.MAx3.PG.term_integrable`, `P.MAx3.PG.chi_bound` (PROOF-READ head), `P.MAx3.I4.Xw_rep` (PROOF-READ), `P.MAx3.I4.normal_form_two_bounded`, `NFB` (STATEMENT-READ) | Kept as Ledger item (2). |
| (6) residue estimate (H10) | (4) partly written, rest (5) | `P.MAx3.R.residues` (PROOF-READ), `P.MAx3.R.evalOne_frame_difference` (PROOF-READ), `P.MAx3.R.Ctx.ss_bound`, `P.MAx3.R.Ctx.let_bound` (PROOF-READ), `P.MAx3.R.Ctx.ee_at`, `R.eeF`, `R.dSS`, `R.dL`, `P.MAx3.R.sparse_bound`, `P.MAx3.R.Ctx.ss_entry`, `P.MAx3.R.Ctx.let_entry`, `P.MAx3.R.core_SS`, `R.summand`, `R.Side` (STATEMENT-READ) | (H10) now written: form of E_y(Z), split into start and letter parts, 2|a|^2+2|b|^2, sparse Cauchy-Schwarz bound, constants 88e^7 and e^14 assembled. Kept as Ledger item (3): the two entry bounds and the partial-fraction estimate (core_SS). |
| (7) B_Y and mon_y, L6(a) | (5) still open | `P.factor_exists` (PROOF-READ head) | Kept as Ledger item (4). |
| (8) integrability of coefficient pairings, L6(b) | (5) still open | `P.MAx3.I1.first_identity_of_form` (STATEMENT-READ) | Kept as Ledger item (5). |

Counts: 8 items; written elsewhere 1 (item 1, together with the identification argument); real argument written 2 (items 2, 3) plus item 6 partly; still open 5 (items 4, 5, 7, 8 and the remainder of 6).

Section B: the sentence after the definition of x_0, c_y ("R12 as written contains ... neither the following definition nor the frame theorem") replaced by a reference to `res:P8.S4.R21.L19`. Ledger references in L5 and L6 now carry item numbers.

Section C: referee finding F1 ("NOT REPAIRED in substance: the proof of the frame theorem is not reconstructed") is now repaired: frame theorem proved in `res:P8.S4.R21.L19` and applied in L4.

Section D (editors' items): (i) evidence line 64 / F1 "editors must make sure that R12's statement contains MA.ModelFrameAn (or add it there)": APPLIED differently: the frame theorem is proved in P8_S4_c (`res:P8.S4.R21.L19`), cited in L4; R12 needs no change. (ii) F9 "local reuse of the fixed letters a, b, f, m, n, q, u; needs a section-wide decision": DISMISSED, already handled by the statement audit audit_P8_c (C.1 fixed-letter repairs applied). (iii) line 92 "new local notation proposed to the editors (W6)": DISMISSED, blueprint-only.

Builds: `build_section.py ... --name P8_S4_b_close`: OK, 0 undefined control sequences; undefined references only to other files (res:P8.S4.R12, R12.L3, and the new labels res:P8.S4.R21.L2, L3, L5, L6, L19 of P8_S4_c).

### DELEGATED TO THE FORMALIZATION (new pointers of this closure)

| declaration | evidence | why routine |
|---|---|---|
| `Formalism.FourierDecayAlt.P.c_diagonal` | STATEMENT-READ (`Fr.CDiag`) | induction along the two recursions: C_w diagonal with the constants c_w |


## CLOSURE (PASS 2, job P8_S2_a+2)

Resolved all 5 remaining items of `res:P8.S4.R16.ledger` (all in `IsAdmissibleSplittingCharPairMulTwist.lean`, proof-read in full) and removed the Ledger remark (`ledger_remarks_after = 0`):

| item | kind | Lean read (all PROOF-READ) | action |
|---|---|---|---|
| (1) adjointness (H5) and `L6`(c) (`P.adjoint_bounded`, `P.theorem_P_adjoint`) | (4) real argument | `MAx3.H.NormalFormTwo`, `MAx3.Z.normal_form_two_le_degree`, `MAx3.H.hyp_model`, `MAx3.I4.frame_memB`, `MAx3.I4.Xw_rep`, `MAx3.AD.SAB_closure`, `MAx3.AD.adjPure`, `MAx3.AD.int_Z`, `MAx3.AD.multAdj`, `MAx3.Z.DWD_pow`, `MAx3.Z.hsa_U`, `MAx3.Z.QA_NF`, `MAx3.Z.T_memZ`, `MAx3.AB.QA_left`, `MAx3.AB.QA_right`, `MAx3.AB.admissible_cutoff_product`, `P.adjoint_bounded`, `P.theorem_P_adjoint` | Added lemma `res:P8.S4.R16.L8` (`\Origin{F}`, "Normal form and adjointness in $\mathcal A_P$"); updated `(H5)` in `L5` and `L6`(c) to prove adjointness via `L8`. |
| (2) integrability/continuity (H8) and `L6`(c) terms (`P.fourth_identity_dual`, `P.MAx3.PG.term_integrable`) | (4) real argument | `MAx3.I4.normal_form_two_bounded`, `MAx3.I4.comp_le`, `MAx3.I4.gs_int`, `MAx3.I4.conj_rep`, `MAx3.I4.ee_rep`, `MAx3.I4.kap'_cont`, `MAx3.I4.poly_bound`, `MAx3.I4.part_unif`, `MAx3.I4.dom_bound`, `P.fourth_identity_dual`, `MAx3.PG.chi_expand`, `MAx3.PG.chi_bound`, `MAx3.PG.term_integrable` | Added lemma `res:P8.S4.R16.L9` (`\Origin{F}`, "Pointwise bounds, cut-off integrability and (H8)"); updated `(H8)` in `L5` and `L6`(c) to cite `L9`(c) and `L9`(b). |
| (3) residue entry bounds and partial-fraction estimate (`R.Ctx.let_entry`, `R.Ctx.ss_entry`, `R.core_SS`) | (4) real argument | `MAx3.R.Ctx.sides`, `MAx3.R.resA_nonneg`, `MAx3.R.ratF_deriv_id`, `MAx3.R.Side.deriv_bounds`, `MAx3.R.g_far`, `MAx3.R.term_bound`, `MAx3.R.core_SS`, `MAx3.R.xpoly_up`, `MAx3.R.ss_weight`, `MAx3.R.coef_bound`, `MAx3.R.core_term`, `MAx3.R.Ctx.ss_entry`, `MAx3.R.Ctx.ss_bound`, `MAx3.R.coef2`, `MAx3.R.multS_bound`, `MAx3.R.let_weight`, `MAx3.R.Ctx.h_ratio`, `MAx3.R.Ctx.let_entry` | Added lemma `res:P8.S4.R16.L10` (`\Origin{F}`, "Residue entry bounds and partial-fraction estimate for (H10)"); updated `(H10)` in `L5` to cite `L10`. |
| (4) construction of `B_Y` and `mon_y` in `L6`(a) (`P.factor_exists`) | (4) real argument | `MAx3.NF.BB_lb`, `MAx3.NF.Bm`, `MAx3.NF.Bi`, `MAx3.NF.Xw_eq`, `MAx3.NF.inv_prop`, `MAx3.NF.factor_id`, `MAx3.NF.monPoly`, `P.factor_exists` | Added lemma `res:P8.S4.R16.L11` (`\Origin{F}`, "Recursive factorisation of $\mathcal X_{\mathbf Y}$"); updated `L6`(a) to cite `L11`. |
| (5) integrability of coefficient pairings in `L6`(b) (`I1.first_identity_of_form`) | (4) real argument | `MAx3.Z.intForm`, `MAx3.I1.coeff_of_grid`, `MAx3.I1.first_identity_of_form` | Written directly in `L6`(b) using Vandermonde/Lagrange interpolation on the product box grid and `L8`(c)+`L9`(b) (`intForm`) at grid points. |

All new inline `\LeanRef` pointers accompany written-out proofs in `L8`–`L11`, `L5`, and `L6` (no new kind (c) delegations added).

Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P8_S4_b.tex" --name P8_S4_b_close` -> `OK P8_S4_b_close pages=30`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 8pt)`, `undefined references (expected for other sections): 14` (only `res:P8.S4.R12`, `res:P8.S4.R12.L3`, and `res:P8.S4.R21.L2, L3, L5, L6, L19`).
| `Formalism.FourierDecayAlt.P.cut_admissible` | STATEMENT-READ | cut words are admitted (positivity of x, q on the cut, distances > 2) |
| `Formalism.FourierDecayAlt.P.model_frame_of_parts` | PROOF-READ (assembly) | assembly of L19, L5, L6 for the model |
| `Formalism.FourierDecayAlt.P.MAx3.F.key_alg`, `...MAx3.F.Xw_eq`, `...P.new_vector_letter_plus` | STATEMENT-READ | the column computation written out in L4(b) |
| `Formalism.FourierDecayAlt.P.MAx1.sitesOKM` | STATEMENT-READ | Weyl relations of the sites and commutations (direct) |
| `Formalism.FourierDecayAlt.P.exchange_plus_factor` | STATEMENT-READ | RTT relation of the Toda-type Lax matrix with Yang's matrix (4x4 check from pc = cp + c), induction over letters |
| `Formalism.FourierDecayAlt.P.site_exchange_relation` | STATEMENT-READ | the induction written in Step 2 of L7 |
| `Formalism.FourierDecayAlt.P.positive_word_fixed`, `...P.word_matrix_entry_one` | STATEMENT-READ | R-matrices fix the all-0 vector; entry of R_w at 0 |
| `Formalism.FourierDecayAlt.P.MAx2.R2.form_low`, `...first_clause`, `...P.conjugate_word_eigen` | PROOF-READ (first two), STATEMENT-READ | assembly of L7 |
| `Formalism.FourierDecayAlt.P.MAx3.R.Ctx.ee_at` | STATEMENT-READ | induction along the recursion of E (each letter multiplies the start terms by 1 +- (y - gamma)^{-1}) |
| `Formalism.FourierDecayAlt.P.MAx3.R.evalOne_frame_difference` | PROOF-READ | difference of two evaluations; constant term cancels |
| `Formalism.FourierDecayAlt.P.MAx3.R.sparse_bound` | STATEMENT-READ | Cauchy-Schwarz for sums of partial permutation matrices |
| `Formalism.FourierDecayAlt.P.MAx3.R.Ctx.let_bound`, `...Ctx.ss_bound`, `...MAx3.R.residues` | PROOF-READ | assembly of constants (written out); their entry inputs stay in the Ledger |
| `Formalism.FourierDecayAlt.P.MAx3.F.third_identity_frame` | PROOF-READ | assembly of the (H4) computation written out |


## PASS 2 REFEREE

- Audited `res:P8.S4.R16.L8`–`L11` and updated proofs in `L5`, `L6` against Lean (`QA_left`, `QA_right`, `QA_LX`, `QA_R`, `QA_NF`, `rc1`–`rc3`, `multAdj`, `quadratic_form_lowering`, `quadratic_form_raising`, `star_letA`, `star_letR`, `hsa_U`, `adjoint_bounded`, `theorem_P_adjoint`, `normal_form_two_bounded`, `fourth_identity_dual`, `term_integrable`, `core_SS`, `Ctx.ss_entry`, `Ctx.let_entry`, `ss_weight`, `mult_real`, `multR`, `factor_exists`, `BB_lb`, `Bm`, `Xw_eq`, `intForm`, `coeff_of_grid`; all PROOF-READ):
  - Repaired `res:P8.S4.R16.L8`(c) & `L5`(H5) (blocker/major): restricted bullet 2 to $u\in\mathcal N_{\mathsf n,\mathsf n}$ (`QA_NF`), removed stray $M_0$, and added bullet 3 (`QA_left`, `QA_right`) so `L5`(H5) applies without a missing $[\varphi\circ G]$ cut-off.
  - Repaired `res:P8.S4.R16.L10`(b) & proof (major): fixed denominator sign $-y_j-\rho_{\pi'}(m)\to y_j+\rho_{\pi'}(m)$ in (b), clarified single-factor cancellation in `ss_weight`, and fixed $n<\mathsf n<L$.
  - Repaired `res:P8.S4.R16.L11` proof (major): replaced false claim about $\C\langle\mathfrak b\rangle$ shifting $Y$ with the true subalgebra $\mathcal B_0\subseteq\C\langle\mathfrak b\rangle$ (`BB`) generated by $[\bar\zeta]^{-1}$, $\mathrm{diag}(\varphi)$ and $[\zeta][\bar\zeta]^{-1}S_i$.
  - Repaired `res:P8.S4.R16.L8`(c) bullet 1 ($\varphi\colon\R\to\R$), `L9`(b) ($0\le N'\le N$), and `L6`(b) (fixed missing $\sum_\pi$ / free $\pi$ mismatch using `intForm` per $\pi$).
- Build `P8_S4_b_g`: OK, 30 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 8pt), 14 undefined cross-file references.
