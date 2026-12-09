# Referee report: P8_S4_e (unit P8.S4.R30, "Theorem U: partial unipotent orbital integrals; germ expansion")

Files reviewed: `E:/Riemann Hypothesis/paper/tex/sections/P8_S4_e.tex` (writer's draft, 369 lines) and `P8_S4_e.evidence.md`.
Build of the draft (`build_section.py ... --name P8_S4_e_ref`): OK, 17 pages, 0 undefined control sequences, 0 undefined references, 0 multiply defined labels, 47 overfull boxes (max 424 pt).

## Overall verdict: MINOR

The printed statement of the unit is exactly `Formalism.FourierDecayAlt.G.GermRate` (unfolded down to `psi`, `mu`, `muPi`, `UT`, `strictUpper`, `upper`, `wMat`, `blk`, `ptLong`, `ptBlock`, `lowRow`, `superSum`, `subSum`, `OmLong`, `BlockCoord`, `muBlock`, `blockIntegrand`, `OmBlock`, `DerivBound`, `rootSet`, `detSet`, `mainTerm`, `remainder`, StatementG.lean 1-107). The order of quantifiers (exists C1 C2 : N, forall m beta != 0, forall Kc compact with 0 not in Kc, exists Cst, forall V Phi A K k ...), the hypotheses, the edge conventions (the bound `K * min 1 (||Z||^(-A))` only at invertible Z, (-1)^(m+3) = (-1)^(m+1), `ph = 1`) are all rendered correctly. The proof follows `P.germ_rate_of_estimates` (StationaryPhaseEstimates.lean 687-876) step by step, and each of the nine lemmas states the corresponding step Prop of StatementG.lean 108-748. I re-derived the explicit constants from the Lean bodies: core = (11,16) (`EtaleIntegralityFacts.core`, and `Lim.core' := core`), C9 = 4(a+b) = 108 (`amplitude_bound_far`), C0 = 2(C9+1) = 218 and C2(NonStat) = 3, q = 4m+12 (`nonstationary_estimate_of_parts`), E_crit = 4(a+2b) = 172 (`Crit.main`), E1 = 174 (`stationary_estimate_of_parts`), E2 = 4(a+b)+1 = 109 (`Lim.ampLimit`), C1 = E1+E2+3(C0+2)+3 = 946, C2 = 3+2 = 5. All key computations in the text (Jacobian exponent (m+1)(m+4), the exponent identity (m+1)^2-(m+1)(m+4)+3m+4 = 1, the corner relation, the solved entry, the formula for r_t (= `gExt`), the root-finding estimate with constant 6, the Morse bound with 77/100, the exponent arithmetic alpha*N1+(m+2) <= q, the bound 4(m+2)(11+16j) <= 172(m+2)^2, the Jacobi-formula derivation of p'_0 = sd^+(N(y))/z, the leading-constant identity |z|^{m+1}|z|^{-2(m+1)}|z|^{(m+2)(m+1)} = |z|^{(m+1)^2}) were redone and are correct. All 64 `\LeanRef` pointers exist (`rhq.py sig`), state what the sentence says, and are routine (largest bodies: `core` 138 lines of jet calculus, `Crit.main`/`amplitude_bound_far` assemblies whose argument is written in the text). No real argument hides behind a pointer. The one classical citation (L6(b), Hormander, ALPDO I, Thm 7.7.5) is used correctly, hypotheses verified in the text, including the uniformity clause of 7.7.5. No Ledger remark; none needed.

No blocker, no major finding.

## Unit by unit

| result | verdict | evidence (Lean) |
|---|---|---|
| (N1)-(N7) notation | minor (F1, F7, F8, F9) | psi, mu, muPi, UT, wMat, blk, DerivBound, rootSet, detSet, chi0, cutM, critCut, farCut, SmallDelta (StatementG.lean) |
| L1 absolute convergence | correct (notation F4) | `G.OmConverges` = `P.G7.omConverges` (PROOF-READ; same route: continuity, `min_le_bracket`, `norm_coord_le`, `jacobian`, `integrable_comp_bracket`) |
| L2 tails | correct (nits F4, F11) | `G.TailBound`, `G.TailStep`, `G.GermLargeT` (statements identical; constants C_T, C_T' as in `tailBound`, `tailStepOfBound`) |
| L3 coordinates | minor (F5, F10, F12) | `G.InnerXY`, `G.DetMXY`, `G.CofLead`; amp/redOf/MXY/rho1 unfolded; `amp` differs from the text's amplitude only on the null set {prod x = 0}, as the text says |
| L4 phase function | correct (notation F4) | `G.PhaseFunctionCritical`, `G.HessCrit`, `G.HessDet`, `P.G1.gradSmall6` (constant 6), `G.GradLower` (c_g as in `gradient_lower_bound`), `G.PhaseFunctionNearCritical`, `G.PhaseFunctionRelativeDeriv` |
| L5 amplitude | minor (F2, F4) | `G.CofLowerR`, `G.ProdLower`, `G.AmpBoundFar` (C9 = 108), `G.AmpBoundCrit` (E = 172), `G.AmpCritContinuous` |
| L6 (non-)stationary phase | minor (F3, F4) | `G.NonStatPhase` (constant (2d 2^q B/|beta|)^q as in `main_induction`), `G.StationaryPhase` |
| L7 far integral | correct (notation F4) | `G.NonStatStep` with C0 = 218, C2 = 3; proof = `nonstationary_estimate_of_parts` |
| L8 near integral | correct (notation F4) | `G.StatStep` with E = 174; proof = `stationary_estimate_of_parts` |
| L9 amplitude at a critical point | minor (F6) | `G.AmpLimit` with E = 109, `G.LimitIntegral`; proof = `Lim.ampLimit` |
| Theorem P8.S4.R30 | correct (notation F4) | `G.GermRate`; assembly `germ_rate_of_estimates` with C1 = 946, C2 = 5 |

## Findings (as found in the writer's draft)

**F1 (minor, notation (N6)).** "for k = 0 the condition asks continuity at Z" is inaccurate. `DerivBound` uses `ContDiffAt R k`, and `ContDiffAt R 0 Phi Z` means continuity on a neighbourhood of Z (the text's own preceding words "of class C^k on a neighbourhood of Z"). Fix: "for k = 0 the condition asks continuity of F on a neighbourhood of each such Z".

**F2 (minor, L5(d) statement).** Hypothesis printed: "F is continuous at every Z with det Z in det(w_{m+1})K". Lean `G.AmpCritContinuous` assumes `DerivBound 0 (detSet (m+1) Kc) bd Phi`, i.e. continuity on a neighbourhood of every such Z. The printed statement is a (true) strengthening, but it is not the formalized statement while the pointer `amplitude_continuous_at_critical` claims it is. Fix: state the Lean hypothesis.

**F3 (minor, W4, L6).** L6 carries `\Origin{F}`, but the printed proof of (b) is a reduction to Hormander's Theorem 7.7.5, not the formal proof (the formalization proves (b) from scratch through `StationaryPhaseModel.F_zero`). By W4 this is origin R (and an Appendix B.2 entry). Fix: `\Origin{R}`, with a sentence that (a) follows the formalization and (b) is the reduction; report to the editors for Appendix B.2 (and for an Appendix A entry for Hormander 7.7.1/7.7.5, as the evidence file already suggests).

**F4 (minor, W6).** Letters of fixed meaning (C.1) are reused as local variables, although the subsection's opening paragraph announces that this is avoided: x (variable of L6, x_0), a (amplitude of L6, L8), b (b_l in L6, b_y in L5(b), L7), f (test function and real phase in L6), k (Hormander's integer, L6(b)), n (induction variable in L6(a), n_y in L7), r (r' in (N2) and L4(e), r_* in L2(c), r in L7), d (d_K in (N6)-L9; "small d > 0" in L4(d)), q (dummy variable in L1, L2), j (j' in L6(b)). Also psi_z in the proof of the theorem (psi is the primitive character, C.2) and Omega for an open set in L6, L7 (Omega is the CM period, C.2). Fix: rename (s for radii, delta_K for min|D|, s_* , s_1, eta', w for the dummy variable, sans-serif x and x^circ, u for amplitudes, frak b_l, frak a^far_y, h, g_R, q', N_y, i', theta_z, script U).

**F5 (minor, L3 definitions).** p_t and H_t are defined only on {kappa_t != 0, prod x_l != 0}, but L3(a) ("Where kappa_t != 0: ... det H_t = D'"), L5(a) and L9 Step 2 (tau = 0) use them on {kappa_t != 0}; only r_t, phi_{D'} and the amplitude need prod x_l != 0 (Lean: `rho1`, `MXY` need only the cofactor). Fix: define p_t, H_t on {kappa_t != 0} and r_t, a_t on the part where moreover prod x_l != 0.

**F6 (minor, L9 Step 2).** "the rational function ..., which is regular for |tau| <= t_1" and "det H_tau = D' for |tau| <= t_1" are overstated: regularity (kappa_tau(zbar,y) != 0) holds at tau = 0 and, by Step 1, on |tau| <= |t| when ||y|| <= 2T; for fixed y it need not hold on all of |tau| <= t_1. Only regularity near tau = 0 and on the disc |tau| <= |t| is used. Fix the wording accordingly.

**F7 (nit, (N3)).** The pointer `det_weyl_matrix` (`G.DetMatch`) states det w_{s+1} = (-1)^s det w_s and det w_s != 0, not w_s^2 = 1. Fix: justify w_s^2 = 1 in words (permutation matrix of an involution), the pointer for the determinant only.

**F8 (nit, (N7)).** 0 <= Xi_tau <= 1 is used (L9 Step 4: ||F^in|| <= ||F||) but not stated; it is part of `CutMSpec`. Fix: add it.

**F9 (nit, layout).** 47 overfull boxes, up to 424 pt, almost all from unbreakable `\LeanRef{...}` names. Fix: break points `\allowbreak{}` after the dots inside `\LeanRef` (as done in the Part XI sections).

**F10 (nit, L3(a) proof).** The determinant identity at t = 0 is only covered by the pointer; the sentence "for t != 0 it is ... read through Steps 2-4" leaves t = 0 implicit. Fix: add "and it extends to t = 0 by continuity in t (for fixed (x,y) with kappa_0 != 0, p_tau is a rational function of tau regular near 0)".

**F11 (nit, L2(a) statement).** p is used without being introduced. Fix: "for p = (a,v,b)".

**F12 (nit, L3 statement).** beta appears in the amplitude but is not declared in the lemma. Fix: "Let beta, t, D in C".

## Rules W1-W12 and density

W1/W2: statement fully precise, all constants with dependence (C = C(m,beta,K), and C1, C2 absolute); sketch/Lean disagreements reported in the evidence file (detSet with factor det w_{m+1}; "Theorem U" is not a root). W3: every step justified by an earlier lemma of the subsection, a computation shown, a classical theorem named (Fubini, Hahn-Banach, Cauchy estimates, Takagi, Jacobi's formula, mean value inequality, Hormander 7.7.5) or a routine pointer; no forbidden phrase; no later result used. W4: see F3. W5: evidence file complete; only `StationaryPhaseModel.F_zero` (the formal proof of the cited theorem) not read, legitimately. W6: see F4. W7: Lean names only in `\Lean` lines and `\LeanRef` pointers; no Lean identifier in a printed statement. W8-W9: the split into L1-L9 follows the tracing queue (nonstationary_estimate, stationary_estimate, amplitude_limit, change_of_variables_xy all covered). W10: amsart environments, British spelling, no em dashes, no footnotes. W11: no authorial voice. W12: 17 pages for 15 planned.

Density: research-paper level. No textbook re-derivation to cut: the only classical theorem (stationary phase) is cited, not re-proved; L6(a) is short and needs the explicit P-scaling; the root separation in (N7) is one line. No proof is too thin: the jet calculus (`core`) is delegated as routine with its exact statement on the page; the main line of every step (localisation, cofactor and product lower bounds, the three-way decomposition, the stationary phase in x and the comparison in y) is on the page.

## Completeness

The unit is present, labelled `res:P8.S4.R30`, origin mark [F], `\Lean` line with `P.germ_rate`, `G.GermRate`, `P.germ_rate_of_estimates`, `G.GermRateOfSteps`; the nine lemmas precede it in dependency order (L1 < L2 < L3 < L4 < L5 < L6 < L7, L8 < L9 < theorem) and every lemma has a label, an origin mark and a `\Lean` line whose names all exist (one, `P.gradient_small_near_critical`, is outside the index cone; it is the `G.GradSmall` form of `P.G1.gradSmall6`, harmless). No Ledger remark.

## Repair

All findings F1-F12 were repaired in place by the referee (see the REVIEW RESPONSES section of the evidence file); the repaired file was recompiled as P8_S4_e.
