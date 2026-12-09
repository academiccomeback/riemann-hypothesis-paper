# Referee report: sections/P7_S3_d.tex (P7.S3.R15 to P7.S3.R17)

Referee: chunk P7_S3_d, role referee. Draft as delivered by the writer (11 pages). All Lean statements and proof bodies named below were read with `rhq.py sig/src/file`.

Overall: all three statements agree with the Lean statements (every hypothesis, quantifier order, constant and edge case checked), and all three proofs are correct and follow the Lean proof bodies step by step; the key computations (charge choice, payment inequality, capped and operator bounds, trace duality via AB=1, Gauss reduction, comparison N_J <= N_i, scaling by varpi^H) were redone. No blocker, no major. The findings are notational (rule W6: letters of fixed meaning C.1 reused; clashes with the sibling chunks), one W3 point (a step justified only by a textbook citation), wording of two citations of R11, and format (overfull boxes in Lean lines).

Build (referee run, `--name P7_S3_d_ref`): OK, 11 pages, 0 undefined control sequences, 0 multiply defined labels, 13 undefined references (all to other chunks: R01, R03, R04, R10, R11, R14, P7.S6.R01), 3 overfull boxes > 10pt (max 31pt, all in `\Lean` lines).

## P7.S3.R15 (Three entry bounds). Verdict: minor

Evidence.
- Statement: `Formalism.InvariantFactorPaths.G7.EntryExcessBound`, `EntryCappedBound`, `EntryB` (StatementE.lean 191-222) under `EntryHyp` (p prime, 2<p, |p|=1/p, |u_s|<=1, `InClass p (hhS p u) F`, |xi|<=1, |T|<=1, e supported on TT). Unfolded `hhS`, `sPos`, `InClass`, `jetPair`, `entryOp`, `topForm`, `minorAt`, `alN`, `capN`, `lsN`, `dSet` (image of (s'-s).val over tops of opposite parity), `oddT`, `deLoss`, `lgN` (= Nat.log p x + 1, digits), `gamP`, `rhoP`, `excessGain`, `gainG`. The printed (D1)-(D3), the gains, Lambda, N_J and (a), (b), (c) match exactly; tsum convergence is correctly noted.
- Proof: `Top.entry_a_one := entryExcessBound_of entryStar hitsCapPos entry_a_one_bound chargeLemma`, `Top.entry_a_two := entryCappedBound_of ... cappedGainSubLE`, `Top.entryB := EntryB_of ... hitsColumnsPos bCore`. Read `charge_exists`, `level_le`, `pay_le`, `iN_mul_le`, `iN_le_cap`, `low_pay`, `entryCappedBound_of`, `EntryB_of`, `cappedGainSubLE`, `ExcessGainBound`, `BCore`. Steps 1-5 of the text are these lemmas; recomputed: charge choice (i'<=i: representative <= 1+2i; i'>i: <= 2i'-1), p^{2g+1}(ch+B) <= al_t, payment inequality, P = even tops for (b), the parity/column set P for (c), and the low-column bound.

Findings.
1. (minor, W6) Letters of fixed meaning (C.1) reused: k (determinant index), t, t' (letters), a (integer in Step 2), b_kappa (directions), d^A, d^B, m (in lg(m)), n (multi-index); E (host field) for the cut-off. Also kappa is used both for the multi-index of the jet pairing (statement) and for elements of K_E (proof). Fix: sans-serif k, t, n, d^A, d^B, E as in chunk c (R12, R14); directions delta_kappa as in R11, R14; h for the integer; lg_p(N) as in R14; multi-index of the pairing written n (sans-serif). Matrices T_c renamed Gamma_c as in R14.
2. (minor, exposition) Step 1 (ii) paraphrases R11 as "annihilated by more directional derivatives in one direction at a letter": the directions delta_(t,i,w), w in [N1], are different directions (different columns) with one coefficient vector; the result used is the first assertion of R11 (f2) (same letter, same coefficient vector). Step 5 uses the second assertion of R11 (f2). Fix: cite R11 (f2) precisely with its hypotheses.
3. (minor, notation) [N] = {0,...,N-1} here, while chunk c (R11-R14) defines [N] = {1,...,N}; chunk b uses {0,...,N-1}. Harmless for the mathematics (only index labels), but one symbol with two meanings in one section. Fix in this chunk: none needed beyond restating the convention in each statement (done in R15, R16; added to R17); editors: unify chunk c to {0,...,N-1} (the convention of chunks b, d and of Lean `Fin`).

## P7.S3.R16 (Kernel bounds for theta-type series). Verdict: minor

Evidence.
- Statement: `Formalism.L2.Th1.D.KernelOfF` (ThetaInZIsThetaLog.lean 41-73) unfolded: `UnrOK`, primitive root, `IsLawOfLog` (`lgF`), `F1` (`DivAB`, `d1`, `swap2`), `F2` (`IsMul`, `at1`), isometric `j`, `exists varpi`, `OwOK (2nu)`, `TrDual (2nu)` (sum over even s of sigma^s(om r * oms r') = delta), `Simeq Phi (sumE (map j be))`, `thetaInZ`/`xOfZ` (even letters with oms, odd with om, then `expF`), `frameJet`, `minorProd`, `jetPairPoly`, `alG`, `capG`, `lsG`, the exponent of clause 3. All match (K1)-(K6), Theta_Z, FJ, al, cap, ls, N_i and (1)-(3), including the order of the arguments of beta and of omega omega*, and the absence of natural-subtraction truncation.
- Proof: `kernel_of_f` (logRescale, `theta_integer_is_theta_log`, `betaHypOfF`, `omega_integral_criterion`, `kernel_from_k_one_k`), `BetaHypOfF_of`, `kernel_bounds_generic_of_uniform` (ThmSUniform with uS: even letters -j(sigma c), odd j(c)), EGaussK.lean 1-259 (`generic_elements_exist`, `reduce`, `descend`, `norm_unif_pow`, `gauss_*_of_entry`, `GaussBK_of`, `kernel_*_of_gauss`), `EGauss.struct` and `entry_exists` (xi_s(v) = Y(s,0,v), minors with T(i,v) = Y(s,i,v), the comparison N_J <= N_i). Steps 1-7 of the text follow this; recomputed the Teichmuller argument, the AB = 1 => BA = 1 derivation of (Omega3) (the odd block needs no sigma^{2nu}-invariance, correct), G = L^{o-1}(ell), the counts al, cap, ls, Sigma = H, N_J <= N_i column by column, and FJ(Theta^flat) = varpi^H FJ(Theta_Z).
- Consistency with R10 (chunk b): R10 needs the hypotheses of R08, including (beta4), which Step 1 supplies; the data (Omega1)-(Omega3), sub_{varpi,mu}, Phi ~ sum beta^j(X_e,Y_e) and c_s match.

Findings.
4. (minor, W6) Letters of fixed meaning reused: x, y (variables of F and beta, and x_{r,v,w}, y_{r,v,w}), r (index of omega), k (determinant index and summation index), n (monomials), u, u' (Bezout), a, b (field elements in (K1), Step 2 and roots of unity in Step 1), epsilon (row index of the matrix A in Step 2); the constant c of R10 (Step 4) clashes with the column index c (Step 5). Fix: X_0, X_1, X_2 for beta and F (as in R08), X_{r,v,w}, Y_{r,v,w} with sans-serif r (as in R10's X_e, Y_e), sans-serif k, n, c_1, c_2, zeta_1, zeta_2, y, i; constant c_beta; generic indeterminates bold y_{s,i,v} (they replace the frame variables bold x).
5. (minor, W3) Step 5 justifies the Gauss absolute value on K(Y) only by "Gauss's lemma" and a textbook (BGR Section 5.1), which is not an Appendix A entry (Lean proves it: `gAbs`, `generic_elements_exist`). Fix: give the three-line proof of multiplicativity (lexicographically least maximal coefficients) and of the extension to quotients; keep the reference.
6. (minor, duplication) The first sentence of the proof re-cites Bourbaki for the rules of substitution, which the Conventions of this section (chunk a) already state with the same reference. Fix: refer to the Conventions.

## P7.S3.R17 (Minor-operator jets). Verdict: minor

Evidence.
- Statement: `Formalism.MainNotions.DIV.Bridge.OneLetterJetKernel.tieFrame : TieFrame` (DworkPowerSeriesWeights.lean 165-175 in SharpRestriction/Divisibility/JetPolynomialLogs): any l prime, d >= 1, Young diagrams with column heights <= N0, |ep| = 1, hypothesis for all (arbitrary) column maps I and all n, conclusion `KvalGe` (`ColChoice` = order embeddings = strictly increasing maps, `Gxz`, `minorXZ`, `applyAt0`). (a) and (b) match; the census's extra hypothesis N0 < N1 is correctly absent (Lean decides).
- Proof: `tieFrame` (homogeneity `minorProd_hom`, `jetPairPoly_subst_CX`, `applyAt0_eq_jet`, `psi_Gxz`, `jetPairPoly_map_rename`, `OrbMul.norm_coeff_rename_le` with `frIdx_injective`); the text follows it.
- The unnumbered paragraph after the proof: `ConclusionW` (KvalGe <-> ExpansionCoeffValuationGe) is proved by `theta_isometry_facts_hold := cutKW_holds`, the first Lean root of P7.S6.R01; `WeightsFromStandardBasis` is `MinorProdSpanHasCompl -> ConclusionW`. The description is accurate and nothing in this section uses them.

Findings.
7. (minor, W6) The unit is written epsilon (lunate), a glyph of the reserved letter epsilon (C.1); n and k reused; "a_J" in the closing paragraph reuses a; "A" for a polynomial reuses the Galois group letter. Fix: vartheta for the unit, sans-serif n, k, coefficients c_J, polynomial P.
8. (minor, notation) The convention [N] = {0,...,N-1} is used (rl_s, cl_s(c), N0, N1) but not restated in this unit; see finding 3. Fix: restate.

## Section-wide (format and editors)

9. (minor, format) 3 overfull boxes > 10pt (max 31pt) in the `\Lean` lines of R16 and R17. Fix: allow breaks after the dots of the identifiers, as chunk a does.
10. (minor, notation, editors; not repairable in this file) The letter modulus is written nu here and in chunk c, but N (sans-serif) in chunk b; macros.tex reserves `\pg` = nu for the page exponent. The editors should choose one letter for the letter modulus of Part VII.S3 (chunk b's sans-serif N avoids the clash) and apply it in chunks c and d.

## Ledger and completeness

All three units present, in file order (R15, R16, R17), labelled res:P7.S3.R15, res:P7.S3.R16, res:P7.S3.R17, each with \Origin{F} and a \Lean line whose first name is the first Lean root. No Ledger remark (none needed: every step was reconstructed). The references to R01, R03, R04, R10 (earlier in file order) are to definitions and statements available at that point; the forward reference to P7.S6.R01 is in an unnumbered paragraph and is not used in any proof. No forbidden phrase (W3), no Lean identifier in the running text (W7), no em dash.

Density: research density is appropriate; no textbook re-derivation to cut (the Teichmuller argument of R16 Step 1 is three lines and replaces an absent Appendix A entry; the Gauss-norm proof added for finding 5 is three sentences). No proof is too thin.

## Repair status (referee)

Findings 1, 2, 4, 5, 6, 7, 8, 9 repaired in `sections/P7_S3_d.tex`; finding 3 repaired on this side (convention restated in all three units), the clash with chunk c left to the editors; finding 10 left to the editors. Units, labels, origin marks and Lean lines (names unchanged; break points added) kept. Rebuilt with `--name P7_S3_d`: OK, 11 pages, 0 undefined control sequences, 0 overfull boxes > 10pt. Responses are in `sections/P7_S3_d.evidence.md`, section REVIEW RESPONSES.
