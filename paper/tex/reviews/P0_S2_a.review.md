# Referee report: P0_S2_a (Part 0, Section 2, chunk 1 of 2: units P0.S2.R01 to P0.S2.R04c)

Files: `paper/tex/sections/P0_S2_a.tex`, `paper/tex/sections/P0_S2_a.evidence.md`.
All eight units are definitions; there are no proofs and no split-off lemmas in this chunk. Lean was read with `rhq.py src/sig/file` (declarations listed per unit below). Every Lean name in the `\Lean` lines and `\LeanRef` pointers (113 names) was checked to exist (script `build/scratch_P0_S2_a_referee/checknames.py`).

## STATEMENT AUDIT

Verdicts describe the writer's draft (before repair).

| id | first Lean root | verdict | what differed |
|---|---|---|---|
| P0.S2.R01 | `Formalism.HC.ZeroFreeAll` | EXACT | Characters, `PChar` (primitive, modulus N ≥ 1), `ZeroFreeAbove`, `ZeroFreeOn`, `Deduction.CharFamily` (finite index, `adm : N i = 1 ∨ χ i ≠ 1`, weights not part of the notion), `Deduction.ZeroFree` all match. The exclusion of s = 1 for χ = 1 is a deliberate, printed and Appendix-B-recorded difference; it is logically equivalent to Lean because `charFamily_LFunction_ne_zero_of_one_le_re` discharges that point by Mathlib's `riemannZeta_ne_zero_of_one_le_re` (only hypothesis `1 ≤ s.re`; PROOF-READ). `rd := |discr E|^((1:ℝ)/finrank)` is real division (checked: no ℕ-division trap). Minor: the first root itself (all primitive characters zero-free) was not spelled out. |
| P0.S2.R01a | `Formalism.BasicNotions.wj` | DEVIATION (minor) | `wj` (w_j = e_{j-1} for j−1 < m, 0 otherwise), `Ranks.rS = m/2 − 1`, `Ranks.r = k+m−1`, `Frame.o = ord / n0` (ℕ division, exact by Lagrange) match. (i) the list of bases of real powers omitted m (`m^(9/2:ℝ)` in `SizeNodes`, (Z15e)), Γ (`GamP^(−2/(fk))` in `ColumnsAtT.Tstar`), N_m f L_x and Q_Sqd; (iv) "all denominators are positive" is false for s_g = D*/Σ_u d_u (d_u = `finrank Mu0`, no positivity in `ColumnsAtT`/`D7`; positivity only from the proviso, `jnt_duS_pos_of_proviso`). |
| P0.S2.R02 | `Formalism.BasicNotions.Scale` | EXACT | `Scale` (x > 1, 0 < ε < 1/52, J ≥ 1) and `ez, L, b, a, X', b', w'', X'', p0 (A = 26), delta1`; `Formalism.HC.Frame` (e, ord, grp on `Fin ord`, surjective `h0` to `(ZMod 2^(e+2))ˣ/⟨−1⟩`, `gen0` with trivial kernel on ℤ·a0), `Psi = ker chD = {((±1,1),s)}`, `tau1, tau2`; `Ranks` (ten axioms; `k+m−1+5 ≤ t`), `N, rankY, rankX', rS, sigY0, sigW`; `RankVal`, `TOv = ⌈x^377⌉₊`, `nWv = 8⌈10 r(f + f²(k−1)³L²/m)/8⌉₊` all match. Derived inequalities (ε_z ≤ ε, 1 < X_♭ < b, b' > x, parities, signature sums) recomputed: correct. Minor: (5) calls Δ, h_0 polynomial without saying "at constructed points"; (3) uses X_j, Y_j, X', W_j without a pointer. |
| P0.S2.R03 | `Formalism.MainNotions.FamCore` | DEVIATION (minor) | `FamCore` (all fields), `FamP` (all fields), `Host`, `HostRaw`, `HostHyp`, `primeClass`, `psAt`, `PsQ`, `NoRel`, `thickPlaces`, `topPlaces`, `IsThin`, `emb`, `artNum`, `wordBits`, `G.Consts` (15, `Nonneg`), `ExtraC`/`ErrC` (4), `G.rhoB`, `G.La`, `G.N1` (≥ 1, `one_le_orbitWindowCount`), `parConsts` (23), `FamP.Large`, `TransportedAlt`, `Closed`, `Closed.and`, `cPre/cOut/cMid/cLast` (1/16/10/32; C_P 10th, C_Tu 14th), `DesignExists`, `ChosenE`, `Chosen` (7 parts), `TuSize`, `DGamSize`, `FactDGam`, `FamCore.Windows` read. Every (F1)–(F18) item and (a1)–(a7) matches, including the hypothesis x > x_F exactly where Lean has it and the claim about points with x ≤ x_F. Deviation: in "designs exist", "chosen for (C_0, C_H)" omitted the existential `∃ C5 c6 Cb, 0 < C5 ∧ 0 < c6 ∧ 0 < Cb` of `ChosenE`. Fault (d): K denoted both the field Q(√−d) ((a1), (a3), (a5), (a7)) and the threshold ((d)); 𝒫 denoted both the set of level primes ((a4)) and the property ((d)). (a3) referred to the CM type only by \cref (not self-contained). |
| P0.S2.R04 | `UpperTheory.Top.designS` | EXACT (levels 0 (c), 0 (d), 1, 3 (ε ≤ min(ε0, 1/53)), 4, 5, 6, 7, 10, rule (v)); NOT CHECKED (levels 2 except c_T, 8, 9, 11; level 0 (a) except C_5 = 4) | PR: `designS` (78 lines), `exists_std_large`, `stdConst`, `Std`, `thrTu` (`l.set 13 t`, pre unchanged), `setTu`, `cTmin`, `ParEv`, `EvP`, `validForConstructedPointClasses_eventuallyWorkingClass` (ε1 = 1, threshold ⟨0,0,0,0⟩), `supplyOfAdmOf` (C0 = J + o + 8N, C0 ≤ C8, C5 = 4), `fieldChi` (c ≥ 1), `level_of_tiedWin` (μ, (e_D+e_L+7)ε ≤ μ/2, θ0), `HostVal`, `HostGood` (q0 ≤ (Q_Sqd)^C8), `Val`, `HCVal`, `Delv`, `h0v`, `Lwv`, `PairWin`, `PairRow`, `X1`, `X2`. Minor: the ladder of (7c) did not say over which C it ranges (standard packages with C_pde = C_8, K_0-large at C_F) nor C_8 ≥ 1; level 0 (d) listed the x-dependent value L_w among absolute numbers (contradicts rule (iii)). Levels 2, 8, 9, 11 are descriptions taken from the blueprint; the evidence file says so and I did not re-trace them. |
| P0.S2.R04a | `Formalism.BasicNotions.HCParam` | DEVIATION (minor) | `HCParam` (interlacing, `u_last_gt`, gaps (t+3)/2, integrality, u ∈ ½+ℤ), `wj`, D7 fields (`eTau`, `hcW_*`, `T_level`, `T_norm`, `T_win`, `GamP_eq`, `T_ne_pde`, `Dstar_eq`, `cOf_eq`), `SData` (`Del > 0`, `cloud_gap` for l ≤ k−3, `letter` injective on `Fin (k−2)`, `u_letter`), `ColumnsAtT` (`duStar ≥ 1`, `Dstar > 0`, `GamP > 1`), `Xu`, `Tstar`, `D7.duS`, `Rows.Data` (`muAt_or`, `Dall : ℕ`, `delp ≤ 1`, `etaJ ≥ 0`, `shaLen ≥ 0`), `LevelStarExponents.*`, `zBase`, `lw` all match except: len_ℓ(i) ≥ 0 (`Rows.Data.shaLen_nonneg`) dropped; s_g's zero denominator (Lean x/0 = 0) not stated. |
| P0.S2.R04b | `Formalism.BasicNotions.SizeData₂` | EXACT | All fields compared one by one ((S1)–(S14)), and `gainD, Fo, Ga, Ee, logOm` (π/v = 2π/rd_E), `La`, `B0 = sizeBudget = f m b x^ε`, `Nc = budgetNc = |T2| k b x^{2ε}/n²`, `MAIN` (`phF`), `VV` (Ico 1 t), `vonMangoldtClassSum` (range `Nat.log p a_t + 2`, odd i, so 1 ≤ i ≤ ⌊log_p a_t⌋+1), `ZeroAbove`, `TuGe`, `chiK` (quadraticChar of ZMod d), `dlogL`. Minor: (S7) did not justify that L(1, χ_d) ≠ 0 (Lean's quotient is total). |
| P0.S2.R04c | `Formalism.MainNotions.SizesAt` | EXACT | Whole file `ElevenLe.lean` compared clause by clause: (Z1)–(Z23), `11 ≤ splitBound`, (Z_T) = `SizeTu` (not a conjunct). Every log, root and real power has a positive argument. The split-bound threshold 11^{5C_pde/ε} matches `szRow_eleven_le_splitBound` (PROOF-READ). Minor (prose after the definition, false): "Each size condition is the copy, with the slack x^θ in place of a constant, of a condition of the parameter choice" — (Z1)–(Z3), (Z4b), (Z4h), (Z9), (Z12) have no counterpart in `ParameterChoice'`, and many others are verbatim copies ((Z4c–f), (Z6) = `condE_le`, (Z16) = `lstar1/2`). |

## Per-unit verdicts

### P0.S2.R01 General conventions — minor
Evidence: as in the table. Findings:
1. (minor) The first Lean root `ZeroFreeAll := ZeroFreeOn (fun _ => True)` is not stated in words. Fix: add "the set of all primitive characters is zero-free iff L(s,χ) ≠ 0 for all primitive χ and Re s > ½ (s ≠ 1 for χ = 1), the generalised Riemann hypothesis in the form proved".
2. (minor) (4) uses the fixed letters a (= xb) and u (word) as dummy variables in "a log a := 0", "u log(1+H/u) := 0"; Part III writes 0 log 0 = 0. Fix: "0 log 0 := 0" and "y log(1+H/y) := 0 at y = 0".

### P0.S2.R01a Conventions that make the size records total — minor
3. (minor) (i): bases m, Γ, N_m f L_x, Q_Sqd missing from the list. Fix: list them.
4. (minor) (iv) asserts all denominators positive; s_g = D*/Σ d_u is an exception (Lean `sgS`, division total; `duS = finrank Mu0` may vanish). Fix: name the exception here and state the convention s_g = 0 in R04a (4).

### P0.S2.R02 Scales, frames, ranks — minor
5. (minor) (5) Δ, h_0 are polynomial only at the constructed points (Δ = ⌈x^{c_D}⌉, h_0 = 2⌈x^{c_h}⌉, `Delv`, `h0v`); at a general point (Z17) only gives N_m m^{10} ≤ Δ, log Δ ≤ ½x^{ε/4}. Fix: say so.
6. (minor) (3) X_j, Y_j, X', W_j appear before any definition; add a pointer to R03 (b).

### P0.S2.R03 The four notions — minor
7. (minor, fault (d)) K = Q(√−d) and K = threshold in one definition; 𝒫 = level-prime set and 𝒫 = property. Fix: thresholds in bold (𝐊, as in Part III, `P3_S4_a.tex`), level-prime set left unnamed.
8. (minor) "chosen for (C_0, C_H)" lacks `∃ C5 c6 Cb > 0` (`ChosenE`). Fix: add the quantifier and attach each constant to its design choice.
9. (minor, stand-alone) (a3) CM type only by \cref. Fix: φ_0(√−d) = i√d (`HostRaw.cmType`).

### P0.S2.R04 Hierarchy of parameters — minor
10. (minor) Level 0 (d) lists the value L_w = 10⌈405 log x⌉ + 2⌈30/ε⌉ + 22 (`Lwv`) as an absolute number; it depends on x and ε, contradicting rule (iii). Fix: the integers in it are of level 0, the value is chosen at level 10.
11. (minor) (7c) ladder: the range of C (standard packages, C_pde = C_8, K_0-large at C_F) and C_8 ≥ 1 were missing (`ParEv`). Fix: add a clause.
(The bold-threshold change of finding 7 is applied here as well; K^♯_pre was replaced by K_pre, which is the same number since `thrTu` keeps `pre`.)

### P0.S2.R04a Notation for the size records — minor
12. (minor) len_ℓ(i) ≥ 0 dropped (`Rows.Data.shaLen_nonneg`). Fix: add ≥ 0.
(The s_g convention of finding 4 is stated here.)

### P0.S2.R04b Size data and derived totals — minor
13. (minor) (S7): ℓ_1 = Re (L'/L)(1, χ_d) needs L(1, χ_d) ≠ 0 (Lean's `/` is total). Fix: cite Dirichlet's theorem (Davenport, Ch. 1 and 4).

### P0.S2.R04c The 23 size conditions — minor
14. (minor; false prose) closing remark "each size condition is the copy with slack of a condition of the parameter choice". Evidence: `ParameterChoice'` fields `k_low` (Z4a with C_kLow), `klogk` (Z4g with C_k6), `rho_le` (Z10 with C_ρ), `condE_le` (= Z6 verbatim), `logf_le` (= Z4i verbatim), `lstar1` (= Z16 verbatim); no field for (Z1)–(Z3), (Z9), (Z12) (trace2/parameters.md §4 twin column). Fix: rewrite as "many repeat, verbatim or with slack; others have none".

### Section opener — minor
15. (minor; false prose) "It proves nothing: it consists of definitions": the section has five lemmas with proofs in chunk 2 (R04e.L1, R04f.L1, R04g.L1, R04h.L1, R04h.L2). Fix: reword.

## Completeness, pointers, ledger
- All 8 units present in file order (R01, R01a, R02, R03, R04, R04a, R04b, R04c), labelled `res:<id>`, each with `\Origin{F}` and a `\Lean` line whose first entry is the first Lean root of the unit.
- Pointers of kind (c): `Scale.ez_pos` (`div_pos`), `Scale.ez_le` (`div_le_self`), `FamCore.one_le_J` (pick i ∈ I(0), use `one_le_J` of its scale): all three read, statements match the sentences, all routine. Valid.
- No Ledger remark; none needed (definitions only).
- Stand-alone rule: every \cref to another Part carries a description in words (checked one by one); after repair also (a3).

## Rules W1–W12, density
- No Lean identifiers in printed statements; no em dashes; British spelling; no forbidden phrases.
- Density appropriate for a notation section (18 pages for an estimate of 13.8; the size records are long by nature). No textbook re-derivation to cut.

## Build
`build_section.py ... --name P0_S2_a_ref` (writer's draft): OK, 17 pages, 0 undefined control sequences, 69 undefined references to other sections, 0 overfull boxes > 10pt.
After repair, `--name P0_S2_a`: OK, 18 pages, 0 undefined control sequences, 76 undefined references (other sections; the new ones are the lemma labels of chunk 2), 0 overfull boxes > 10pt.

## Editorial flags (not findings against this chunk)
- E1. `\Sha` (macros.tex) prints nothing: "Missing character: There is no Ш in font ec-lmr10" (log of both builds). Every Ш^1 of the paper is invisible in the PDF. A global macro/preamble fix (e.g. a T2A-encoded Ш) is needed before the stand-alone release of Part 0.
- E2. Thresholds are now bold (𝐊, 𝐊_0, 𝐊^♯) in this chunk, as in Part III; chunk P0_S2_b (R04f–R04h) still writes plain K, K_0, K^♯ for thresholds and should be harmonised (the plain letter K is the field Q(√−d), macro `\Kd`).
