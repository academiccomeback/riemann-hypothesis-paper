# Referee report: P7_S7_h (units P7.S7.R13a, P7.S7.R13b, P7.S7.R13c)

Files reviewed: `paper/tex/sections/P7_S7_h.tex` (575 lines, writer's draft) and `P7_S7_h.evidence.md`.
Build of the draft (`build_section.py ... --name P7_S7_h_ref`): OK, 26 pages, 0 undefined control sequences, 0 multiply defined labels, 58 undefined references (all to labels defined in other chunks: P2.S1.R01, P2.S4.R01a/b, P3.S4.*, P5.S2.R11, P7.S1.*, P7.S7.R01(.rem), R13d, R39, R41, R41c), 7 overfull boxes (max 18pt).
All 234 Lean names in the `\Lean` lines resolve (`rhq.py sig`).

Completeness: the three units are present in file order (R13a with lemmas L1 to L6, R13b with L1 to L6, R13c with L1 to L3), labelled `res:<id>`, each with `\Origin{F}` and a `\Lean` line. No forward use of a later result inside a proof (R13d, R41, R41c are cited only in remarks).

## P7.S7.R13a (operator sublattice N_P): verdict MAJOR

Evidence read.
- First root `Formalism.L2.G.admissible_family_no_kernel` (PROOF-READ): hypotheses Adm1F..Adm9F, eventual `TrivialStabiliserFiniteClasses`, `OperatorsPreserveLattices`, `OrbitLatticeBounds`, `LatticeSandwich`, `NPDescF` (unused); conclusion `AdmF` (repackaging) and, eventually, `unitBoundAtTwistedPlaces` and `admG1` for `zeroCh Y`. `admG1`: for every tie datum `hT : GatTies D` with `LatTied hT X Y`, and all u, w: `NP <= Mram.map (p^ceil(tauP))`, `length(Mram / NP.comap) = l` (finite) with `l <= vUnit G * G.d * (tauP + ioP)`, and `vKge` of every F in NP. `zeroCh` keeps `vOf, Fl, Lv, Vram` and kills `Ch`; `LatTied` reads only `Fl, vOf`, so (i), (ii) for the zero chain are (i), (ii) for Y. `vKge_zero`/`chainK_zero` give (iii). The statement (H1)-(H4), (i)-(iii) matches.
- Proof path (PROOF-READ): `gluing_statement_holds` -> `LemmaVVolumeGeneral` (= L6) via `stmt6G` -> `coreT` -> `core`, using `Conclusion1` (= L5) from `stability_of_trivial_stabilisers` -> `theta_kernel_expansion` -> `instance_of_lemma_J` -> `instance_of_open_part` (`mna_finite`, `mna_free`, `counting_statement_of_block_form`) with `RemainingCountingStatement` -> `RestWalk` (= L4 (b)) from `restJAll`; `WalkSharp`/`WalkSharpP.main` (= L1: statement and the proof with `expo`, `accT`, `top`, the three cases, checked step by step); `InvShift`, `InvariantFactorsSubmodule`, `lengthFromAllBut`/`lengthPart2` (= L2); `kappa_nonneg'` (= L3); `saturated_ramified_lattice` (frac_O of an orbit's setting + `VramDef`).
- L1: hypotheses (W1)-(W8), m >= 1, commuting y, conclusion `AllButLE` with sum over |B| = beta+1 of m^(beta+1) g(B) and exponent sum(a+b+(m-1)c+m c0)+beta S: exact. The proof's cost/exponent bookkeeping (F1)-(F3), Cases 1-3 and the final choice B0 = {1..beta+1} recomputed: correct.
- L2 (a), (b) match `InvariantFactorsSubmodule`, `InvShift` (B <= A, NA <= A, pi^e NA <= NB, NB <= B); (c) matches `lengthFromAllBut` (M free of rank d, 0 <= s <= 1/2, a != 0; quotient M/(N cap a^tau M)). Proofs recomputed: correct.
- L3: proof follows `kappa_nonneg` (LP4 at W^k, independence of the f_beta, dim V > 0 from dominance): correct.
- L5 matches `Conclusion1` first part (floor of d m^(beta+1) e_(beta+1) is equivalent since kappa >= 0) plus `mna_free`; the application of L1 (pi = varpi, a = b = t, c = 2t, c0 = 2(D+1), s' = 2s, S' = 2S, E = 2(tau0 + beta S)) recomputed: correct.
- L6 matches `LemmaVVolumeGeneral` (+ the four `RamifiedSublatticeVolumeOfAdmissible` clauses; the exponent condition is proved in the archive). Proof (both cases, e_(beta+1) <= Sig^(beta+1)/(beta+1)!, L2 (b) with e = ep(p), L2 (c) with a = p, kernel of the induced map) recomputed: correct. `NP` uses ceil(Sv).toNat and Sv is an integer ceiling, as the text says.

Findings.
1. MAJOR (ledger at an essential step). L4 (the lattice system: labels, the inclusions (W1), (W2), (W6), the two varpi^(t_v) inclusions, and the covering property for non-empty B with |C_B| <= (prod kappa_v) rk M^na) is stated without proof and entered in the ledger. It is the whole local input of R13a (the tracing queue `restJAll`, 6 of the 8 estimated pages). It can be reconstructed from the Lean: `RestWalk` is produced by `restJAll` -> `ja_restJ`, from `latSys`/`piLattice₂` (the explicit assignment), `restLocD` (local inclusions from edge bases), `restNat_proved` ((W6)), `jDelta` (decomposition into one-class functions), `jSmith` (Smith form, P7.S7.R39), `jStep1`/`jLocal` (edge vectors of (LP2), (LP3)), `jRank` (rank count), about 3700 lines of LatticeSystems.lean. Fix: reconstruct L4 following that route (separate task); until then the ledger entry stands and is honestly declared. NOT REPAIRED in this pass.
2. MINOR. The notation paragraph asserts that O_G is a complete DVR with field of fractions K_G and that L_v/pL_v is finite. In Lean `GAtP` only has O a DVR and Kf a field with an O-algebra structure; `IsFractionRing O Kf`, completeness and |W/p| = p^n' come from the `HidaSetting` of an orbit (`frac_O`, `complete_O`, `res_card`; `saturated_ramified_lattice` and `mna_free` take an orbit for exactly this reason). Fix: say that these hold through the local Frobenius datum of any orbit ((F2), (F4), P7.S7.R01 (a)) and that V_G is non-empty because the lattice instance maps A to V_G; cite P7.S7.R01.rem (iii) for |L_v/pL_v| = p^(n'k).
3. MINOR. "if the ties (A2) hold and Y_{x,i} is tied (A3)": `GatTies D` is data, and `admG1` and `OrbitLatticeBounds` quantify over every tie datum hT with `LatTied hT X Y`. Fix: "for every system of ties as in (A2) with respect to which Y_{x,i} is tied (A3)", in (H3), in the conclusion and in the proof.
4. MINOR. Remark R13a.rem (a) lists "finite classes" among the clauses that imply the first admission clause; the clause is `MLatticeCond`, the counting statement (L5) at every local gain datum. It also calls the `AdmF` conjunct a pure repackaging; it also contains the eventual size admissions (`eventually_sizes_admitted`, derived from the family axioms). Fix the wording.
5. MINOR (W7, C.1 (9)). Lean identifiers in running text: Remark R13a.L4.ledger (`latSys`, `piLattice₂`, `restLocD`, ..., and the archive name "Lemma J"), Remark R13a.rem (`admG1`, `Formalism.L2.G.Model.operators_preserve_lattices`). Fix: describe in words; move the names to the `\Lean` lines.
6. MINOR (C.1 (1)). Fixed letters reused for generic objects: in L1 m (exponent), u (index), t (index), k (exponent), r_g (coefficients), x (module element); in L2 n, f, q, r_l, x, a, d, j; in L4/L5 t (threshold function); in L6, L5 and the saturation definition x, y, a. Fix: rename (sans-serif m, l, w, E', alpha_g, z, ...; sans-serif t as in LP'; F, alpha).

## P7.S7.R13b (served-orbit inequality): verdict MAJOR

Evidence read.
- `star_fam` (PROOF-READ): exists C0 >= 0 (before X, Y), for C >= C0 and AdmFam: eventually `StarAll X K C (b^(x^(-eps/2)))`; proof `numStar_ev` + `B.facts_ev` (from sizes, parameter record, adm5 at eps/48) and `starAll_of` (parameter record, adm1, NumStar). `StarAt` = (star) with askP, lo, gU + dl - Pr - ceil(tv)_+ - Dp - 1: matches eq. (P7S7h-star). `NumStar` fields = (N1)-(N4) (hCD is 2*3+4K_tII+160C31+7, x^(A/2)^2 = x^26), `CStar` = 3 + K_tII rE + (13+4K_tII+160C31) + K_Pr1 C31 + K_kappa1 |cNE|: matches.
- `remainingCountingStatement_of_restStar` (PROOF-READ): C1 = max(C0, 3, 2K_dl1 + Ce + 1, 4K_dl2), C = C1 + 1, `gain_bound_all_of_star` with GainBoundConstants K (Ce+1) C1 and adm9, then `gainBoundAll_add_one_of_gainBoundAllRequired` with `asksAll_of` (N_m + 1 <= w_flat) and N_m <= c_G: matches (b) and its proof. `GainBoundAt`, `InWin`, `lo`, `fl`, `adm1`, `adm5`, `adm9` (first clause) match the text.
- L2-L6 recomputed in full (the two cases of L5 with Z = N_v b' r_G log x, the kink bound via L3 (c), the cases of L6 (ii), the slope argument of (iii)): correct. `orbit_max_le`, `gain_bounds`, `noop` (summed form; the text proves the per-orbit form from L4 (c)) agree.

Findings.
7. MAJOR (thin proof). L1 ((N1)-(N4)) is entered in the ledger although it is an elementary asymptotic verification of the same kind as R13c.L1, which the writer did prove. The Lean route (`B.facts_ev`: everything bounded by exp(x^(23eps/48)) using log eta <= x^(eps/4), log Delta <= x^(eps/4)/2, k <= x^6, n <= x^3, adm5) is reconstructible. Fix: write the proof (explicit record numbers M0, G', N1, L2, D_I, c_f; (Z1), (Z3), (Z5), (Z14), (Z17), (S16); (adm5)); convert the ledger remark into a remark on the route.
8. MINOR. L2 (a) cites "Step 2 of the proof" of P7.S1.R02 for 0 <= kappa_j <= N_m. Fix: the one-line computation.
9. MINOR (W7). Remark R13b.L1.ledger prints `numStar_ev`, `B.facts_ev`. Fix as in 5.
10. MINOR (C.1 (1)). L3 (c) uses x (even element), q (base) and d (= dm(y)). Fix: i, lambda, e.

## P7.S7.R13c (mean bound; good weight vector): verdict MAJOR

Evidence read.
- `MeanKappaBound`/`Conclusion2`, `WReq`, `WeightVectorExists` (STATEMENT-READ): match (a), (b) (meanLoc divides by the product of the box sizes, 0 when a box is empty: the text makes this explicit). `second_estimate_and_mean_along_family` (PROOF-READ): adm1, adm4, adm5 at eps/48, adm8, size admissions; `numMean_ev` (SizesAt + adm5) gives `NumMean` = (M1)-(M6); `restHypI_ev` gives `RestHypI` = Hyp_I(p, o_p, |tp(p,t0)|); `slopeEstimate_of_lemmaB_slopeLine` and `meanEx_of`, `weight_condition_of_mean_excess`. `HypI` = the fourteen inequalities (I1)-(I14) exactly; `adm8`, `ArchimedeanSignatureMatching` (= (adm4)), `rho`, `rhoB`, `winA`, `winB`, `box`, `boxLoc` match. `size_alt_alt` (PROOF-READ): (c) with SizeN, SizeM, SizeTT and x^(1/4) >= 24; the exponent computation recomputed.
- L1 (M1)-(M6) recomputed (c < 19/2, E < -9.3): correct. L3 and the proof of (a), (b) (Markov, prime sum tau(2+tau)) recomputed: correct.

Findings.
11. MAJOR (thin proof). L2 (Hyp_I at the served candidates p >= p0) is entered in the ledger although each of the fourteen inequalities follows in one line from p >= p0 = k^2 x^26, p < X_flat, (adm4), (adm1) (1 <= N_v <= 40 o_p delta1), (adm5), (Z1), (Z3), (Z17), the hypothesis 4S_c <= La b'/k and the bounds on N1, D_I, Q_p. Fix: write the proof; convert the ledger remark into a remark on the route.
12. MINOR (W7). Remark R13c.L2.ledger prints `restHypI_ev`. Fix as in 5.
13. MINOR (C.1 (1)/C.2). The proof of (b) uses tau (the operator cost tau_X), nu (the page exponent) and M for x^(eps/3), a summation index and ceil(X_flat). Fix: vartheta, l, M_flat.
14. MINOR (density). The bounds on M0, G', N1, L2 in the proof of L1 are needed again for R13b.L1 and R13c.L2. Fix: prove them once (in the proof of R13b.L1) and cite them.

## Style rules W1-W12 and density

No forbidden phrases, no em dashes, British spelling, theorem environments as required, no footnotes. Apart from the ledger entries (findings 1, 7, 11), the proofs are at research density; L1 of R13a (the walk) is long but is the formal argument, not a textbook re-derivation; nothing to cut.

## Repair (done by the referee)

Findings 2-14 repaired in place (see REVIEW RESPONSES in the evidence file). Finding 1 not repaired: L4 stays a declared ledger entry (Appendix D).
