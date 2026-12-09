# Review of P7_S7_k (units P7.S7.R41b, P7.S7.R41c)

Section file: `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_k.tex`; evidence: `P7_S7_k.evidence.md`.
Referee builds: `--name P7_S7_k_ref` (writer's draft): OK, 16 pp, 0 undefined control sequences, 2 overfull > 10pt (max 22pt).
After repair `--name P7_S7_k`: OK, 18 pp, 0 undefined control sequences, 0 multiply defined labels, 2 overfull > 10pt (max 22pt).
All 48 cross-references point to labels that exist in the paper; all 152 Lean names in the Lean lines exist in the index.

## Completeness
Both units are present, in file order, labelled `res:P7.S7.R41b` and `res:P7.S7.R41c`, each with `\Origin{F}` and a Lean line;
auxiliary items R41b.L1, R41c.D1, R41c.L1, R41c.L2, R41c.L3 precede their users. Lean roots of the blueprint all appear in the Lean lines.

## Unit P7.S7.R41b (Unit bound at twisted places): verdict MINOR

Statement. First root `G.Joints.unit_bound_of_sum_over_primes` (JointsTw.lean 243-271) concludes `unitBoundAtTwistedPlaces`
= under `ErrDefs` (A8), for used mu, every `hT` with `LatTied hT X (W.Yt mu)`, every (u,w,hg) with resChar w not in Q(mu): `UAt` for
`W.Yt mu` with low = `lowS`. `TwLoc.Yt` keeps `vOf`, `Fl`, `Vram` of Y, so `LatTied ... (W.Yt mu)` is definitionally `LatTied ... Y` (text
correct). `UAt` matches the printed bound term by term (V' in V_s in reps(p), F in M_G, `yProd` = Y_{V'}). `lowS` = sum_j (F - E) + sp
v_p(D_Gamma(u)) with `vDG` = padicValNat (correct). Hypotheses: `h5` = (T) (checked clause by clause against `SysTw`/`h5`: Fact prime,
Sys.mk with the fills/levels/chain of `W.Yt mu`, `admitted`, Fn with `LowAt j v (Fn v (j+1))` off the image, the low inequality);
`hNum : SmallResidueCharComparison D L X Y K` = (N) with `1 <= logb p (2a)` (= p <= 2a since a > 0); `gB`, `gA`, `FormalGroupSystem.Pr`
(FormalGroupSystem.lean 23-87) agree with the printed g_v, g_{0,v}, pi_v; `hS` (R41a `Stmt`, proved for every D by `Pf.stmt_proved`) and
`hLarge` (discharged by Lemma R41b.L1 = `hLarge_proved`, whose hypotheses `K.Nonneg`, `1 <= K.Pr1`, `ParameterChoice'` are exactly those
printed). Remark (ii) correctly records both changes. (A8) once versus twice: equivalent.

Proof. `unit_bound_of_local_system`/`UAt_of` read in full: definitions Gn, PRn, G0n, S, BB; c1, c2 (via `lowAt_max` = (R1),(R2) plus
`LowAt.mono`), c3; membership in `Sys.Iprod` with B' = B (exponent 0); `LowTermBound` (R3); e1, e2, e3; hTB; rounding with `eO_eq_vUnit`,
`scale_pow_mono`. The printed proof follows it step by step; I redid (e1)-(e3) and the final summation: correct.
Lemma R41b.L1 against `hLarge_proved` (TopChoiceBounds 4226-4373) and helpers `bl_Nm_le_Sc`, `w''_le2`, `two_b'_le_a2`, `fill_nonneg2`,
`kappa_le_Sc`, `bl_Nv_le`: every step checked (Sc >= 100, 2c_G <= a, 0 <= al <= 6a/5, cap >= 1, varpi_p (6/5)a <= 1 from p > 2a,
Pr >= N_v in both branches, g_0 terms vanish since al/p^e < 1 <= cap). The statement for an arbitrary prime p > 2a (Lean: residue
characteristics with logb < 1) is proved by the same proof, which uses only primality.

Findings (minor):
- m1 (notation, W6/C.1(7)). The recall of R41a in the Conventions was not reconciled with the now written chunk P7_S7_j: it called the
  local operator system `\mathfrak S` (P7_S7_j: `\mathfrak X`), re-defined "carries the lower term g at (j,v)" by a vague description
  ("coefficients of the jets of the orbit-v factors of the kernels ... listed in R41a", with exponents named a', b) instead of
  Low(j,v,g) of R41a.D2, and did not pin (R1)-(R3) to R41a.D3 (A11), R41a (6), R41a (11)/L10(b); it wrote varpi_p where R41a.D1(k) writes
  gamma_p. Fix: use X, Low(j,v,g), the item references, and a dictionary sentence after the system numbers.
- m2 (notation, W6). Fixed letters reused: r (= k+m-1) for rk(G) in the system numbers and in L1 Step 5; q (auxiliary prime) as an
  exponent in R41c.L1 Step 3; a, b in the lower-term definition; K_G for the field of fractions of O_G although K_G is a number of
  P3.S4.R07a (f)/P7.S1.R03. Fix: sans-serif r (as in P7_S7_j), h, Low(...), Frac O_G.
- m3 (precision). The base weights were asserted to lie in Z^k and the system numbers were written with the point's k and t, which is
  correct only under a tie datum ((A2)(a): lg(G) = k-1) and for tied fills (t' = t); the formalization forms gB, gA, Pr with lg(G)+1 and
  the fills' step. All uses are in that case. Fix: say so explicitly.
- m4 (citation). R41b.L1 Step 2 uses b_t >= b' without citing (S2). Fix: cite.

## Unit P7.S7.R41c (Column valuations with served orbits): verdict MAJOR

Statement. Root `Pk.sum_over_primes_service` (SumOverPrimesHypotheses.lean 187-222): `Closed C DGamSize -> SumOverPrimesHypotheses C ->
Closed C ServF`; part (b) = `L2.G.ServT.closed_servF_of_servT_of_dGamSize` with `SelectionServed`. Unfolded and compared: `ServF`, `Serv`
(= `TypePrimeSizeConds` and `Conclusion1`, `ColumnValuationAwayFromTypePrimes` at sp = 1), `Ties9`, `InNP`, `totS`, `CmpV`, `VramDef`,
`FactDGam`, `FkindA`, `twU`, `pdv` ((K1)-(K10) of P7.S5.R13.D1, with the existential parameters), `SelectionServed`, `closed_imp_class`.
Definition D1 (a)-(f), Lemmas L1-L3 and the theorem state exactly these, with no Lean identifier left. No wrong statement found.

Proof. Read: the assembly (`closed_large_pos`, `three_le_split`, `typeG_ne_d`, `cLarge_of_fixed`, `kform_of_ker`, `OrbitPlaces.admitted`,
`J.four_orbit_conditions_of_proof`, `serv_of`, `serv_re`, `num_re`, `reY`, `reW`); L1 (`numCmpF_fixed`, `rG_lt_k`,
`numeric_comparison_of_constants`, `nc_loc`, `lw_de`, `lw_size`, `lw_c_le`, `lw_eta_le`, `nd_N_le`, `ne_w_top`, `ne_w_non`, `ne_bT_le`);
L2 (`stmt_proved`, `stmt_of_rest`, `statements_of_remaining_bound`, `first_clause_cases`, `first_in_local_models`,
`baseChange_preserves_unitary_of`, `kernel_valuation_served`, `remaining_primes_of_admitted`, `bg_gain_le`); L3 (`admissible_size_family`,
`szCt_fam`, `szEatI_fam`, `factDGam_mono`, and for the ledger `szCt_of`, `ct_le`, `rowA`, `rowB`, `rowC`, `blocks_le`, `cloudU_le`,
`first_coordinate_le_three_scale`, `szEatI_of_stepA`). L1 Steps 1-5, L2 (C4), (C3), (C1) and the theorem Steps 1, 3, 4 and part (b)
are correct; I redid the size chains of L1 Step 3 and Step 5 and the split of (C4).

Findings:
- M1 (major, missing hypotheses). Theorem, proof of (a), Step 2: (LL) is obtained from P7.S6.R01 "by (K1) to (K4)" without the hypothesis
  (D_Gamma) of P7.S6.R01 (in Lean `KForm` is premised on `DGamDef`), and "all hypotheses of P7.S6.R02 hold" is asserted although
  P7.S6.R02 (through L4) assumes (FE): F explicit, E explicit, c_6 >= 12, c_dig >= 3, c_g >= 10, i.e. (A7), (A8) (in Lean these are
  premises of each clause). The labels "(K1) to (K4)" are also ambiguous (P7.S6.R01 has its own (K1)-(K7)). Fix: argue under (A8)
  (and (A7) for (No), (Med), (Disc)), which is all L2 requires; derive (Int) directly from (LL) and (K8) as in the proof of P7.S6.R02 (e);
  name (K1)-(K4) of P7.S5.R13.D1 as (U), (Rat), (F), (S) of P7.S6.R01 (e).
- M2 (major, ledger at an essential step). L3: both uniform estimates (E1) and (E3) were left to the ledger, so "served" rested on two
  unproved estimates. (E1) can be reconstructed from the Lean (`ct_le` via `rowA`, `rowB`, `rowC`, threshold x >= 3): bound each row
  parameter by S_c + w_j (2 <= i <= k, by (S18) and the interlacing u_k < v_{k-1}), the first one by 3S_c + w_j at non-top places ((Q5)),
  each block entry by eta (window (S17)), and conclude with the windows and (Z5), (Z10), (Z11), (Z14), (Z17). (E3) (`sz_eat_identity`, about
  300 lines: a pointwise bound per prime, sum of log p/p <= log X, a count of primes, `stepA`, the type Cs estimate) is a genuine multi-page
  reconstruction. Fix: prove (E1) in the text; keep only (E3) in the ledger with a precise description of the Lean route.
- m5 (notation, W6). x (scale) reused for elements of V_0(u) in D1 (a), (c), (d) and in L2; v reused for v_p(D_Gamma(u)) in L2 (C3) next
  to orbits v; "split in \Kd" printed "split in K" right after K denotes the gain constants. Fix: y, v_Gamma, "of split class".
- m6 (citation). L2 (C3)(i) splits on "p = d" whereas the explicit E and the formal case analysis use the class ramified at d; the
  identification (class = {d}) is in P3.S4.R06 (F) and should be cited. Fix: cite.

Ledger remark `res:P7.S7.R41c.L3.ledger`: justified only for (E3) (see M2); after repair it records (E3) alone.

Density: research-paper level; no textbook re-derivation to cut. The Conventions block is long but is the recall of P3.S4.R08a and R41a
that the statements need.

## Tallies (writer's draft)
blockers 0, majors 2 (M1, M2), minors 6 (m1-m6). Units fully correct: 0. Wrong statements: 0.

## Not repaired
The estimate (E3) of L3 remains in the ledger (Lean entry point `sz_eat_identity`).
