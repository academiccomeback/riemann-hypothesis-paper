# Statement audit, batch P3_b

Files: `sections/P3_S4_a.tex`, `sections/P3_S4_b.tex`, `sections/P3_S4_c.tex` (Part III, Section 4).
Source of truth: `lean-archive/lean/src` (read only). Every printed statement was compared with the first
Lean root of its `\Lean` line and with the structures that root uses.

Totals: 60 labelled results (17 + 23 + 20). EXACT 43, DEVIATION 11, WRONG 5, NOT CHECKED 1 (R09a: clause (a)
exact, clause (b) not checked beyond the printed level). Two of the DEVIATION results (R01e, R08a) also
carry sub-records that were not compared; see the section NOT CHECKED.
Statements edited: 13 (R01e, R06, R08a, R09, R12, R14, R16a, R16b, R21a, R21b.L1, R27, R18, R19), plus one
sentence in the Conventions paragraph of `P3_S4_a.tex`. Deviations left as printed, with reasons: R21b.L2,
R22c, R25a.L1. Proof repair needed: R21b.L1 (clause (W6)); one consequence outside the batch (P14.S3.R07).
All three files recompile (`build_section.py ... --name P3_S4_{a,b,c}_audit`): 0 undefined control sequences,
0 multiply defined labels; the only new undefined references are cross-file ones in `P3_S4_c`
(`res:P3.S4.R01b`, `res:P3.S4.R12`). The overfull boxes of `P3_S4_c` (19 over 10pt) are the same as before
the audit.

Verdict rubric used: EXACT = same statement, or a correctly proved stronger form (said which). DEVIATION =
differs from the Lean root but true (includes symbols used without definition at that point of the paper,
and statements of a neighbouring form). WRONG = false, ill-defined at a point of its range, or not what Lean
defines or proves.

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P3.S4.R01 | `Formalism.BasicNotions.HCParam` | EXACT | - | - |
| P3.S4.R01a | `Formalism.BasicNotions.HSpace` | EXACT | - | - |
| P3.S4.R01b | `Formalism.BasicNotions.Rows.Data` | EXACT | - | - |
| P3.S4.R01c | `Formalism.BasicNotions.Member` | EXACT | - | - |
| P3.S4.R01d | `Formalism.BasicNotions.MemberForms` | EXACT | - | - |
| P3.S4.R01e | `Formalism.BasicNotions.LocTheory` | DEVIATION | (X5)(b): Teichmueller clause dropped Lean's condition that the l-power roots are roots of unity of order prime to l; (X6): index set called finite (Lean: only the fibres over (j,w) are finite); (X6): "the same for the twisting indices" extended the coefficient-field condition to them (Lean has none) | three clauses rewritten; residue NOT CHECKED, see below |
| P3.S4.R01e.ledger | (remark) | EXACT | - | - |
| P3.S4.R02 | `Formalism.BasicNotions.D7` | EXACT | - | - |
| P3.S4.R03 | `Formalism.BasicNotions.SizeData₂` | EXACT | letter t is the third rank and also an index in Top (same statement); content equal | one disambiguating sentence added to the Conventions paragraph |
| P3.S4.R07 | `Formalism.MainNotions.Inhab.FC` | EXACT | - | - |
| P3.S4.R07a | `Formalism.MainNotions.G.Inst` | EXACT | same double use of t (covered by the Conventions sentence) | - |
| P3.S4.R04 | `GlobalTheory.EX.Val` | EXACT | - | - |
| P3.S4.R04a | `Formalism.BasicNotions.ParameterChoice'` | EXACT | - | - |
| P3.S4.R04b | `Formalism.BasicNotions.ParamsT` | EXACT | - | - |
| P3.S4.R05 | `Formalism.MainNotions.SizesAt` | EXACT | - | - |
| P3.S4.R06 | `Formalism.BasicNotions.Fval` | WRONG | lpF stated for integers l >= 1; l/(l^2-1) is undefined at l = 1 (Lean: x/0 = 0) | "l >= 2" |
| P3.S4.R08 | `GlobalTheory.EX.exists_std_large` | EXACT | - | - |
| P3.S4.R08a | `Formalism.BasicNotions.Extra` | DEVIATION | (A6) uses the map nu_u, which is introduced only in R14 (R02 (P9) calls it iota^in_u) | identification added in (A6); ledgered records NOT CHECKED, see below |
| P3.S4.R08a.ledger | (remark) | EXACT | - | - |
| P3.S4.R09 | `Formalism.MainNotions.FamCore` | WRONG | (F3) made the thick set independent of i; Lean shares the second set S_2 (`host.T2`), and the base class varies by the covering property (F8); (F8) called the base class u_0 (it is v_0 in R02 (P1)) | (F3): S_2 in place of the thick set; (F8): v_0 with reference |
| P3.S4.R09a | `Formalism.MainNotions.TameDistinctF` | NOT CHECKED (partly) | (a) agrees with the root (EXACT); (b), the twist condition, is stated through Part XI notions (its own ledger) and was compared only at the printed level | - |
| P3.S4.R09a.ledger | (remark) | EXACT | - | - |
| P3.S4.R10 | `Formalism.MainNotions.FamClass` | EXACT | - | - |
| P3.S4.R11 | `Formalism.MainNotions.Closed.and` | EXACT | - | - |
| P3.S4.R12 | `Formalism.MainNotions.Chosen` | WRONG | (Ch6) uses C_0^{-1} for an arbitrary real C_0; undefined at C_0 = 0 (Lean: 0^{-1} = 0) | explicit reading at C_0 = 0 |
| P3.S4.R12.rem | (remark; `dGamSize_of_dvd`) | EXACT | constant 12 as in Lean | - |
| P3.S4.R13 | `GlobalTheory.Cp.Duty` | EXACT | - | - |
| P3.S4.R14 | `Formalism.BasicNotions.DV.MramL` | DEVIATION | notation not defined at that point: tau_w, l_v(0,c), f_{0,v,c}, F_0 (fraktur) are pl_w, l_v, h, F_0 (script) of R01c/R01d; nu_u renames iota^in_u of R02 (P9) | identifications added in the preamble and in (c) |
| P3.S4.R15 | `Formalism.BasicNotions.Rows.Data.iota` | EXACT | - | - |
| P3.S4.R16 | `Formalism.L2.DIV.Wire.za_of` | EXACT | stronger form of the root (proved in print) | - |
| P3.S4.R16a | `Formalism.MainNotions.G.Inst` | DEVIATION | (6) cites functions "alpha_{t_0}, beta_{t_0}" of R07a (e); R07a defines a_{t_0}, b_{t_0} (fraktur) | names corrected |
| P3.S4.R16b | `Formalism.MainNotions.G.VV` | DEVIATION | (1) cites "gamma_p", (6) cites "c_6(p,n')" of R07a; R07a defines varpi_p and c_f(p,n') (c_6 is an extra constant of another kind) | names corrected |
| P3.S4.R17 | `Formalism.MainNotions.LinkG` | EXACT | - | - |
| P3.S4.R17.rem | `Formalism.MainNotions.G.served_orbits_in_set` | EXACT | - | - |
| P3.S4.R21 | `Formalism.MainNotions.ChosenE` | EXACT | refers to (Ch6) of R12 (now with its reading at C_0 = 0) | - |
| P3.S4.R21a | `Formalism.MainNotions.product_first_zeroth_parts.HidaSetting` | DEVIATION | (2) uses l'_v(0,c), t_{0,v,c}, undefined; R01d (I1) has the sans-serif l'_v(0,c), z_{0,v,c} | names corrected |
| P3.S4.R21a.rem | (remark; `D7.ram_slopes`) | EXACT | - | - |
| P3.S4.R21b.L1 | `Formalism.MainNotions.flipTwoThree.wts_of_params` | DEVIATION | last clause of Lean's `Wts` (omega_m - omega_1 <= eta) missing; all other clauses equal or stronger | (W6) added; Ledger remark after the proof; needs proof repair |
| P3.S4.R21b.L2 | `Formalism.MainNotions.J.levelPrime_setting_of_sizes` | DEVIATION | neighbouring statement: hypotheses are those of L1 (parameter record, x >= 4, x <= X_flat, n >= 3) instead of Lean's packages NumsL, WtsL; (ii) for all places w (Lean: p_w = T_u) | none (true, fully proved in print; see details) |
| P3.S4.R21b | `Formalism.L2.GlobalTheoryTheory.Places.settingF_of` | EXACT | - | - |
| P3.S4.R22.L1 | `Formalism.BasicNotions.D7.lenLoc_atT` | EXACT | - | - |
| P3.S4.R22 | `Formalism.MainNotions.J.lemma_five_one_of_theorem_two` | EXACT | the term f log(T_u-1)/(T_u-2) is defined at every point: T_u != 2 (Lean `D7.T_ne_two`, from T_u = 1 mod 4); constant 36 = 4*9 as in Lean | - |
| P3.S4.R22a.L1 | `Formalism.HermitianLattices.RamifiedHeckeModels.lemma_c_twist_ramified` | EXACT | - | - |
| P3.S4.R22a | `Formalism.L2.GlobalTheoryTheory.LocalLatticeBases.congruence_no_kernel_minimal` | EXACT | - | - |
| P3.S4.R22b | `Formalism.MainNotions.product_first_zeroth_parts.division_side_conditions_at_sizeData` | EXACT | - | - |
| P3.S4.R22c | `Formalism.L2.DIV.LvlWire.level_lines_of_form_tie` | DEVIATION | hypotheses (F1)-(F3) in place of Lean's hypothesis `ConcreteFormsLevelZero`; declared by the paper in its own note and Ledger remark | none (already documented in the statement) |
| P3.S4.R23 | `Formalism.MainNotions.Lnk.nuCommens_of` | EXACT | positivity part has C_0 > 0, as Lean `muRank_min (hC0 : 0 < C0)` | - |
| P3.S4.R24 | `Formalism.L2.GlobalTheoryTheory.Places.mu_eq` | EXACT | - | - |
| P3.S4.R25 | `Formalism.MainNotions.J.round_le` | EXACT | - | - |
| P3.S4.R25a.L1 | `Formalism.MainNotions.G.TopChoiceBounds.master_orbit_sizes_hold` | DEVIATION | specialisation of Lean's general `OrbitSizeBounds` (arbitrary r, h, delta, n', pattern) to (r_G, h_G, delta_1) and to orbits of primes, with sharper constants | none (true, proved in print, sufficient for R25a) |
| P3.S4.R25a.L2 | `Formalism.MainNotions.G.TopChoiceBounds.bt_H_ev` | EXACT | last item in special form | - |
| P3.S4.R25a | `Formalism.MainNotions.G.TopChoiceBounds.family_exponent_sizes_hold` | EXACT | explicit constant (the Lean constant) | - |
| P3.S4.R26 | `Formalism.MainNotions.G.TopChoiceBounds.tau_sum_family_of_mertens` | EXACT | composite with the Mertens input, as in Lean's use | - |
| P3.S4.R27 | `Formalism.LFunctionChainParameters.UnitWeightPartition.lower_bound_simplified` | WRONG | (Low) for arbitrary real T contains f log(T-1)/(T-2), 2f/T, 4f/T: undefined at T = 2, T = 0, T <= 1 (Lean reads them by x/0 = 0, log 0 = 0, log of a negative number) | hypothesis T > 2 stated, with the relation to the formal statement |
| P3.S4.R28 | `Formalism.L2.GlobalTheoryTheory.Places.placesF_min'` | EXACT | stronger first inequality (proved in print) | - |
| P3.S4.R18 | `Formalism.MainNotions.LinkDIVt` | DEVIATION | (c) is "budget implies division link"; Lean's `LinkDIVt` is `LinkEta -> DIVinN -> LinkDIV` (one more premise), so the printed notion is formally stronger; declared in the remark after it | (c) now states the relation; the remark states L_eta precisely; notion kept (see details) |
| P3.S4.R19 | `Formalism.MainNotions.LinkS` | WRONG | proviso with C_0^{-1} for arbitrary real C_0 (undefined at C_0 = 0) | reading at C_0 = 0 stated, by reference to (Ch6) |
| P3.S4.R20 | `Formalism.MainNotions.LinkN` | EXACT | reading documented in the statement | - |
| P3.S4.R29 | `Formalism.L2.DIV.LvlWire.slope_lemma_division_side` | EXACT | - | - |
| P3.S4.R30 | `Formalism.MainNotions.Lnk.lat_at` | EXACT | (c) has C_0 > 0 as in Lean | - |

## Details: WRONG

### P3.S4.R06 (forced-divisibility function)
Printed: "For integers l, d' >= 1 ... lpF(l,d',D) = l/(l^2-1) sum D(s) - sup{...}".
Lean (`Formalism/LocalRingCardinality/DataParams₂.lean:58`):
`lpF (l d : ℕ) [NeZero d] (Ds) := (l:ℝ)/((l:ℝ)^2-1) * (∑ s, Ds s) - sSup (lpFeasible l d Ds)`, total in `l`
(junk value at `l = 1` through `x/0 = 0`). The printed range contains l = 1, where the quotient is not
defined: fault (a). The function is used only as lpF(p, n_p, .) with p = p_w a prime (F^orb), so the
correction is "For integers l >= 2, d' >= 1". No proof depends on it.

### P3.S4.R09 (families), clauses (F3) and (F8)
Printed (F3): "... do not depend on i: ... the set Top; the set T_2 (thick set); q, d, Q_S; ...".
Lean (`Formalism/SharpRestriction/FamCore.lean:93`):
`realisedChain_torus_eq : ∀ x (i i' : Ix x), (D x i).host.T2 = (D x i').host.T2`, where `host.T2` is the
second set S_2 of natural numbers; the thick places are
`thickPlaces := H.T2.image (fun s => R.tau2 (R.dig s + H.u0))` (`DataHost.lean:133`), i.e. the thick set is
{z a_0 + v_0 : z in S_2} and depends on the base class `H.u0` = v_0. The covering property
(`FamCore.coverS`, line 132: for every `u0 < n` there is `i` with `(D x i).host.u0.val = u0`) makes v_0 run
through all classes. With the thick set itself shared, (F3) and (F8) together would force the thick set to
be invariant under all translations of A; this is not what Lean defines (fault (b)/(c)). The paper itself
says so in Part XIV: `P14_S6.tex`, remark after P14.S6.R03 ("Condition (F3) ... is used here ... in the form
in which the formalization states it: the second set S_2 ... The thick set ... cannot be common to members
with different base classes").
Correction: (F3) now shares "the second set S_2 of R02 (P1) (not the thick set itself, whose base class v_0
varies with i by (F8))". In (F8) the base class is now written v_0 with a reference to R02 (P1) (it was
written u_0, a letter not defined for it in Part III).
Consequence outside this batch: the proof of P14.S3.R07 (`P14_S3_a.tex`, verification of (F3)) lists the
thick set among the shared data; it has to show that S_2 is shared. Reported under `needs_proof_repair`.

### P3.S4.R12 (design choices), clause (Ch6)
Printed: "For real numbers C_0, C_H ... (Ch6) C_0^{-1} <= d_u Gamma^2 / D* <= C_0".
Lean (`Formalism/SharpRestriction/GlobalSchurBounds/Chosen.lean:53`):
`ChProviso_at (C0 : ℝ) := ∀ u, C0⁻¹ ≤ duS u * GamL L ^ 2 / Dstar ∧ duS u * GamL L ^ 2 / Dstar ≤ C0`, total
in `C0` with `0⁻¹ = 0`. At C_0 = 0 the printed clause is not defined: fault (a). (The denominator D* is
positive at a point: R01c has D*_T > 0 and R02 (P6) identifies it with D*.) Correction: the clause now says
that for C_0 = 0 it is read with 0 in place of C_0^{-1}, as in the formalization, and that Des(cls) uses
C_0 = 3. The lemmas that use the proviso to get d_u > 0 (R23 (B), R30 (c)) assume C_0 > 0 in print and in
Lean (`muRank_min (hC0 : 0 < C0)`), so nothing else changes.

### P3.S4.R19 (near-orthogonality link)
Same expression in the proviso of L_S(C_0): Lean `LinkS_at ... := (∀ u, C0⁻¹ ≤ ... ∧ ... ≤ C0) → ...` for an
arbitrary real `C0`. Correction: "(for C_0 = 0 read with 0 in place of C_0^{-1}, as in R12 (Ch6))".

### P3.S4.R27 (weight-partition arithmetic), clause (Low)
Printed: f, T, b are arbitrary real numbers, and (Low) assumes
"mu_Mu = mu_M - f log(T-1)/(T-2), d_e <= 2f/T <= 1/2, ..., (4f/T) b^2 + f log(T-1)/(T-2) <= 1".
Lean (`UnitWeightPartition.HypLow2`):
`muMu = muM - f * Real.log (T - 1) / (T - 2) ∧ de ≤ 2 * f / T ∧ 2 * f / T ≤ 1 / 2 ∧ ...` with `f T b : ℝ`
unrestricted, and `lower_bound_simplified` has no hypothesis `2 < T` (only `deficit_bounds` has
`0 < dM`, `2 < T`). For T = 2, T = 0 or T <= 1 the printed hypotheses are not defined: fault (a).
Correction, following blueprint convention C.1.6 (positivity is assumed explicitly): (Low) now assumes
T > 2 and says that the formal statement imposes no condition on T and reads these terms by its conventions.
The printed proof is unchanged and valid (it only uses the hypotheses as numbers); the only use, in the
proof of R28, has T > 2 ("with T > 2 from R26 (f)").

## Details: DEVIATION

### P3.S4.R01e (analytic, local and Galois components), three clauses
1. (X5)(b), last condition. Lean (`LocAinf.ιA_teich`, `DataNLoc.lean:819`):
   `∀ (c : MaximalUnramifiedExtension l) (m : ℕ), 0 < m → ¬ l ∣ m → c ^ m = 1 → ∀ xb : OCb l,
   (∀ k, ∃ y : OC l, y ^ (l ^ k) = c ∧ y ^ m = 1 ∧ PreTilt.coeff k xb = mk y) → ιA (teichmuller xb) = c`.
   Printed: "mapping the Teichmueller lift of every compatible system of l-power roots of a root of unity
   zeta' of order prime to l in the maximal unramified extension to zeta'". The condition `y ^ m = 1` (the
   roots are themselves of order prime to l) was not stated; read literally with zeta' = 1 and the system
   (zeta^(s)), the printed condition gives iota_A([e]) = 1, which contradicts the injectivity of iota_A.
   Rewritten with the Lean quantifiers (integer m' prime to l, zeta'^{m'} = 1, coordinates xi_s with
   xi_s^{l^s} = zeta' and xi_s^{m'} = 1).
2. (X6), "the finite set of local indices". Lean (`NData`, `DataN.lean:69-83`): `Loc : Type` with no
   finiteness instance; `locs : ℕ → Pl → Finset Loc` with
   `locs_mem : i ∈ locs j' w' ↔ j i = j' ∧ w i = w'`. Only the indices with a given lift and place form a
   finite set. Rewritten accordingly.
3. (X6), "with coefficient field containing the roots of unity of order lcm(l, Q_S q d); the same for the
   twisting indices". Lean (`D7`, `RhoDetPrimeEqMuTildeMulChiPow.lean:260-273`): `nbr`, `nbr_ind`,
   `self_good : ... GoodCoef host.condN (nbr i w hw).LL` for local indices; for twisting indices only
   `ntwbr`, `ntwbr_ind` (no coefficient-field condition). Rewritten: a bridge with the same characterisation
   of the place, no condition on the coefficient field.
Checked and found equal at the printed level: (X1)-(X4), (X5)(a), the other conditions of (X5)(b)
(`actC`, `actT`, `ζ`, `ε`, `ιA_inj`, `ιA_act`, `ιA_φ`, the two filtration conditions), (X5)(c)
(`LocTied`: `eB`, `eD`, `zB`, `zD`, `om`, `actB`, `actD`, `frob`, `incl`, `fil`, `t`, `ιA`), the ties of (X6)
(`sha_eq`, `w_l`, `w_tw`, `mu_w`, `j_range`, the presence of the four ties, `Z_tie`, `Zgood_tie`, the two
compatibilities of the type record), (X7), (X8), (X9) at top level.

### P3.S4.R08a (compatibility bundle), clause (A6)
The clause uses cmp_G(nu_u(y)); the map nu_u is introduced only in R14, and R02 (P9) calls it iota^in_u.
Added: "where nu_u = iota^in_u : V_u -> V_0(u) is the map of R02 (P9)". Content equal to `LatCmp`.

### P3.S4.R14 (bottom lattice, ramified part, column lattice)
Content equal to Lean (`DV.MramL`, `LT.Nlam`, `LT.Sram`, `LT.VVT`, `LT.Uop`). Notation used without
definition at that point: tau_w (R01d (I3): pl_w), l_v(0,c) and f_{0,v,c} (R01d (I1): sans-serif l_v(0,c),
h_{0,v,c}), fraktur F_0 (R01c: script F_0(u)); and nu_u for iota^in_u. Added one clause in the preamble and
one sentence in (c) that set these notations for the section (tau_w is used in R21 to R28).

### P3.S4.R16a, P3.S4.R16b (gain record)
References to R07a by names that R07a does not define: "alpha_{t_0}, beta_{t_0}" (R07a (e): fraktur
a_{t_0}, b_{t_0}), "gamma_p" (R07a (f): varpi_p = p/(p^2-1)), "c_6(p,n')" (R07a (g): c_f(p,n'); c_6 is the
extra constant of R07 (a)). Names corrected. Content equal to Lean (`G.topsOn`, `G.VV`, ...).

### P3.S4.R21a (local objects at the level prime), clause (2)
"linear forms g on l'_v(0,c) with g(t_{0,v,c}) = 1": the objects are the sans-serif l'_v(0,c), z_{0,v,c} of
R01d (I1); the letter t is the third rank. Names corrected. Content equal to Lean (`Dop`).

### P3.S4.R21b.L1 (weights at a point with a parameter record)
Lean root: `wts_of_params (P : ParameterChoice' D L) (Cn) (hCn : 3 ≤ Cn) (hx : 4 ≤ L.sc.x)
(hX : L.sc.x ≤ L.sc.X') u : Wts D u Cn L.sc.x L.sc.b L.sc.b' L.Sc L.etaSz`, and `Wts`
(`FlipTwoThree.lean:55-66`) ends with
`((wJ D u τ (D.R.m - 1) - wJ D u τ 0 : ℚ) : ℝ) ≤ eta`, proved by `wts_last`.
Printed (W0)-(W5) cover the other clauses, equal or stronger (5/4 b' for `< 2 b'`, 3 S_c for `Cn * Sc` with
`Cn >= 3`, strict monotonicity, 7/4 b' for `2 b'`); the last clause was missing (fault (c)).
Correction: "(W6) omega_m - omega_1 <= eta" added. The printed proof does not treat it; a remark "Ledger"
after the proof says what remains (from the weight windows (S17) the m weights w_j(tau) lie in an interval of
length at most eta + 1, and (m-1)(t+1) >= 1), and that (W6) is not used in R21b.L2, R21b. Reported under
`needs_proof_repair`.

### P3.S4.R21b.L2 (Hida setting at one point): left as printed
Lean root: `levelPrime_setting_of_sizes (hcL : 3 ≤ cL) (hN : NumsL D L Cn cL) (hW : WtsL D L Cn)
(hT : L.TuGe) (hm : 4 ≤ D.R.m) u : HidaSetting D u`, and `fifthLevelSizes_of_weights (hcL : 1 ≤ cL)
(hN : NumsL ..) (hW : WtsL ..) : LevelPrimeSizeBounds D L 9` (for places with p_w = T_u).
Printed: the same two conclusions under the hypotheses of L1 (parameter record, x >= 4, x <= X_flat) and
n >= 3, with m >= 4 and T_u >= b^{m/2} for (i); (ii) for every place w. This is a neighbouring statement:
the packages `NumsL`, `WtsL` are not defined in the paper, and the printed lemma is not a formal consequence
of the Lean one. It is true: the printed proof was rechecked line by line ((H1)-(H4) from L1 (a), (W1)-(W5)
and T_u >= b^2; (ii) from |V_T(w)| <= |Top| and the entry bounds). The lemma is used only for R21b, whose
statement agrees with `settingF_of`. Aligning it with Lean would require introducing the two hypothesis
packages (16 inequalities) and would invalidate a complete proof, so no change was made.

### P3.S4.R22c (level lines): left as printed
Lean root: `level_lines_of_form_tie (Fm) (tT : FamU Fm ConcreteFormsLevelZero) (hTu : TuSize Fm) :
J.LvlF Fm`. Printed: hypotheses (F1)-(F3) in place of `ConcreteFormsLevelZero`. The statement carries its own
note and the remark `rem:P3.S4.R22c.ledger` declaring this; nothing is silent. No change.

### P3.S4.R25a.L1 (orbit sizes): left as printed
Lean root: `master_orbit_sizes_hold`, which proves `CornerGLContinuity.OrbitSizeBounds` for arbitrary
parameters (r, h, delta, x, n', pattern). Printed: the specialisation to (r_G, h_G, delta_1) and to the
orbits of primes, with sharper constants, proved in print. True and sufficient for R25a (whose statement
agrees with `family_exponent_sizes_hold`). No change.

### P3.S4.R18 (division link), clause (c)
Lean (`GlobalTheoremInputs.lean:94`): `LinkDIVt Fm Cabs CH := LinkEta Fm → DIVinN Fm → LinkDIV Fm Cabs CH`,
`LinkEta Fm := ∃ x0, ∀ x ≥ x0, ∀ i, N.LocsCoverTw (Fm.D x i)`,
`LocsCoverTw D := ∀ j' w', 1 ≤ j' → j' ≤ D.R.m → muAt w' ≠ mu0 →
∑ i ∈ D.nd.locs j' w', finrank (D.nd.O i) (D.nd.Mt i) = finrank LL (MtL (muTw w') j')`.
Printed (c): "the twisted-place budget (b) implies the division link (a)", without the premise `LinkEta`:
formally stronger than `LinkDIVt`. The remark after the definition declared the omission but described the
premise only vaguely. The notion was kept: Parts XIII and XIV are written for it and record the premise
(P13.S6.R07; `P14_S7_b.tex`, remarks to P14.S7.R08, P14.S7.R09, where L_eta is stated), so replacing it by
the Lean implication would invalidate statements outside this batch. Changes: (c) now says that the notion of
the formalization is the weaker implication "L_eta and (b) imply (a)"; the remark now states L_eta exactly
(eventually, for every lift 1 <= j <= m and every twisted place w, the ranks of the local modules over their
coefficient rings, summed over the local indices attached to (j,w), add up to dim_L M^t_{mu_tw(w),j,L}).

## Notation fix outside a numbered statement
Conventions paragraph of `P3_S4_a.tex`: one sentence added. The letter t is the third rank and also an index
bound by "t in Top", "t in T_2" or "t in A" (a_t, b_t, rho_t, w_{j,t,p,i}, cs(j,t,p), pt_p(t,e), bs_h(t));
both uses occur inside R03 (e.g. (S20) "1 <= t <= x^{C_t}" beside "t in Top"), R07a, R16a, R21b.L1
(fault (d)). The sentence says that a t that is not so bound is the rank.

## NOT CHECKED
- P3.S4.R01e: the internals of the records that the paper itself does not unfold (its Ledger remark): the
  ring record and the period data of (X5)(a), the construction of the period rings used by (X5)(c)
  (`Per.*`), the six records of (X6) (`NTw`, `NAut`, `NBC`, `NExp`, `NTypes`, `NTh`), the fields of
  `LocBridge` beyond those named in print, the four ties (`LocTie`, `BcTie`, `RbarTie`, `MtParTie`), and in
  (X9) the module of invariant lattice functions.
- P3.S4.R08a: the records named in its Ledger remark (`cdScaleTie`, `dsigTie`, `LevelData`, `PiGLevel`,
  `PiTLevel`, `ThetaX`, `TwForms`, `LocalToGlobal₂`, `G.KapIDef`, `IdxDefs`, `DV.LamDef`, `DV.KapRBase`,
  `NChoice`, `NChTie`, `ThData`, `BaseLevelRowSide`, `AmbForm`, `GaugeFam`, `G.Fills`, `Levels`, `Chain`,
  `G.NP`): defined in Parts V, VI, VII, XI, XIII and not printed here.
- P3.S4.R09a (b): the Part XI notions through which the twist condition is stated.
R01e and R08a are counted above under DEVIATION (their verdict at the printed level); R09a is counted under
NOT CHECKED.

## Cross-file consequences
- P14.S3.R07 (`P14_S3_a.tex`): verification of (F3) of R09 must show that S_2 (not the thick set) is shared.
- No other proof in the three files depends on a corrected clause: R27 (Low) is applied in R28 with T > 2;
  R06 is applied with l = p prime; (Ch6) is applied with C_0 > 0.
