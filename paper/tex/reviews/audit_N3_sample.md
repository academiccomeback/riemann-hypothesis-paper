# Sample audit N3 (read-only), 6 December 2026

**What was audited.** 45 statements drawn at random (seed 20261206; `paper/tex/sample_audit_N3.py`; the sample is `paper/workflows/args/sample_audit_N3.json`) from the 295 eligible results that the third closing pass, waves 1 and 2 of 5 December 2026 (Gemini: Neon xhigh closing editor, then a Neon xhigh referee with blind unfolding), changed or added in its 27 files. Eligible = a numbered result with a Lean line, listed under `changed_or_added` of `tex/reviews/closure/closure_pass3_results.json`. Strata by Part in proportion to the eligible count; 12 files.

**By whom and how.** Claude Opus 5.5 at xhigh, four auditors (workflow `paper/workflows/sample_audit_N3.js`, run `wf_b0811314-1ad`). Each read the first Lean root and unfolded its structures BEFORE reading the printed statement, and none read the closing or referee reports. **Nothing in the paper was edited: the faults below are still in the files.** Full rows with pasted Lean evidence: `tex/build/scratch_audit_N3_a..d/report.json`; merged: `tex/build/scratch_audit_N3/sample_audit_N3_results.json`.

## Result

| | Statements | Exact | Deviation (true, but not what the Lean says) | Wrong | Not checked |
|---|---|---|---|---|---|
| All | 45 | 37 | 6 | 1 | 1 |
| Statement rewritten by the Gemini referee | 24 | 18 | 5 | 1 | 0 |
| Statement left as the closing editor wrote it | 21 | 19 | 1 | 0 | 1 |

Of the 44 statements checked, 7 need a correction (16%), 1 of them wrong (2%). (The auditor of batch N3_c reported "4 deviations, 7 exact" in its totals, but its rows list 3 deviations and 8 exact; the table above is counted from the rows.) The one NOT CHECKED row, `res:P7.S6.R15`, carries an open doubt: its item (iii) may lack two hypotheses of the Lean. For comparison, the audits of 1 and 2 December found 17% to 26% needing correction and 5% to 13% wrong in text that had been reviewed by the same system that wrote it. The sample is small: with 1 wrong in 44 the true rate of wrong statements could be anywhere from under 1% to about 12%.

## The rows that are not EXACT

### `res:P9.S8.R06c.L16` in `P9_S8_d.tex`: DEVIATION (statement rewritten by the Gemini referee)

- First Lean root: `GlobalTheory.T.nonempty_tateIsometry_integralFramedPoint_chart`
- What differs: Part (i) is printed under the lemma-wide hypotheses (laws R1, P with the finite-torsion isomorphism property, a uniformiser and a Q-valued valuation on F, jet truncations of C); the Lean root needs none of them, for any PEL uniformisation P and any algebraically closed characteristic-0 F. Weaker but true.
- Suggested correction: State (i) before the lemma-wide hypotheses, or say explicitly that (i) holds for every PEL uniformisation datum P over (V, m_V, G_C) and every algebraically closed characteristic-0 field F over K_V, without the laws, the finite-torsion property or a valuation.

### `res:P7.S5.R19.L25` in `P7_S5_e.tex`: DEVIATION

- First Lean root: `GlobalTheory.T.homLattice_volume_completion_splitPlace`
- What differs: The volume exponent is defined through len_v, which is never defined for a local operator system (only an abstract pending-data datum in R41a.D2 (f)); Lean len is the concrete lattice length minus ord_p det of a basis, 0 off lattices; only the proof states it. The formula stays true, since only differences of len enter.
- Suggested correction: Define in the statement len_v(j,L) = minus ord_p det g for a basis matrix g of the lattice L_v (and 0 when L_v is not a lattice), or cite a place in the paper where the lattice length of a local operator system is defined.

### `res:P7.S5.R19.L18` in `P7_S5_e.tex`: DEVIATION (statement rewritten by the Gemini referee)

- First Lean root: `GlobalTheory.T.kernelSite_law_and_fixedCoordinateStabiliserLaw`
- What differs: As defined in R19.D2, (Pair) requires the frame matrices frM to have unit determinants in W_v. Lean PairOK asks only IsUnit det over the field Q_v (det nonzero). So the printed lemma has a stronger hypothesis and a weaker conclusion than the Lean, but it is true. len_v in (Xi) and (Away) is also undefined.
- Suggested correction: In (Pair) of R19.D2, replace 'have unit determinants in W_v' by 'are invertible (non-zero determinant in Q_v)'; define len_v as the concrete lattice length.

### `res:P7.S5.R19.L22` in `P7_S5_e.tex`: DEVIATION (statement rewritten by the Gemini referee)

- First Lean root: `Formalism.L2.PairingIndexBounds.Ent.pending_tuple_admissible`
- What differs: The family F is printed as given only on lattice tuples. Lean F is any family on all component and tuple pairs. The pending data 'formed as in (AE2)' (frames, coordinate change bc, difference operator, len) is never constructed in the paper. Harmless for truth.
- Suggested correction: Let F range over all pairs (component, tuple) or say it may be extended arbitrarily; spell out (or cite) the construction of the pending data from (iota_E, finiteness, Lubin-Tate isomorphism, position bijection, F): frames as pairs of basis-matrix tuples, bc, the difference operator and len as lattice length.

### `res:P7.S6.R15` in `P7_S6_c.tex`: NOT CHECKED

- First Lean root: `GlobalTheory.T.period_entries_tie_and_level_valuations_at_built`
- What differs: Only (viii) was checked against the root: it matches, in a stronger proved form (every bundle type, trivial witness). Items (i) to (vii) were not unfolded. For (iii), the Lean PeriodClassSumWeyl carries the hypotheses DGamDef D and F ∈ V0(mu0), which are not printed.
- Suggested correction: Audit (i)-(vii) separately against their own Lean theorems; check whether DGamDef and F in V0(mu0) are automatic at D(w,Z) or must be stated in (iii).

### `res:P8.S4.R07.L20` in `P8_S4_f.tex`: WRONG (statement rewritten by the Gemini referee)

- First Lean root: `Formalism.FourierDecayAlt.P.word_recursion`
- What differs: Part (i) assumes p_l* = -p_l, c_l* = c_l, (c_l⁻¹)* = c_l⁻¹; the Lean hypothesis AHyp is p_l* = -p̄_l, c_l* = c̄_l, (c_l⁻¹)* = c̄_l⁻¹ (separate barred fields). Different hypothesis, false for the actual level datum; not what Lean proves.
- Suggested correction: In (i) replace the site-operator involutions by p_l* = -p̄_l, c_l* = c̄_l, (c_l⁻¹)* = c̄_l⁻¹ (as written elsewhere in the paper, e.g. P8_S4_d), with p̄_l, c̄_l the barred site operators of L.

### `res:P8.S4.R07.L22` in `P8_S4_f.tex`: DEVIATION (statement rewritten by the Gemini referee)

- First Lean root: `Formalism.FourierDecayAlt.P.top_ratio`
- What differs: Content of (i) matches TopRatio, but the letter e has two meanings in one statement: Euler's number (C_c ≥ 28e and the factor e in the displayed bound) and the multi-index e ∈ I(a) bound just before, which appears inside R_top in the same inequality.
- Suggested correction: Rename the multi-index (e.g. ε ∈ I(a)) or write exp(1) for Euler's number in (i); optionally cite R07.L1(b) for A_{x_v} (it equals supA with one = false).

### `res:P8.S4.R07.L23` in `P8_S4_f.tex`: DEVIATION (statement rewritten by the Gemini referee)

- First Lean root: `Formalism.FourierDecayAlt.P.limit_of_module_forms`
- What differs: Part (iii), the counterpart of FormLimit, is stated only under the quantitative slice bound (ledger item L1); the Lean root FormLimit is proved unconditionally. Weaker but true; also (iii) asks f smooth without restricting to G.
- Suggested correction: State (iii) unconditionally (as FormLimit) and say that the page proof uses ledger item (L1), whose Lean proof is PBE.sliceQ; write 'smooth on G_{k,r}' for f.

## Proof look (the longest printed proof of each batch; NOT a random sample)

### `res:P9.S8.R06c.L22`: OUTLINE

- Part (iii): the 'functional-equation valuation criterion' (NuGe(Q,k,s,0) holds exactly when v(φ_{i,c}(s)) ≥ Q(e_0(i))/k) carries the unit-ball claim but is asserted with no argument, citation or pointer of its own.
- Detail: Read the whole printed proof. Opened five LeanRef targets: twistBCSpan_of, UnitBallFree.main, GermValuation.exists_unit_frame, IntegralExpansion.main and small_combination_strict_min_mod. In UnitBallFree.main the criterion comes from an unreferenced lemma n1a together with the second clause of IntegralCoord.main. The paper points to IntegralCoord.main only for the integral basis, and the only other pointer is the theorem itself. Two further steps carry weight without support. In (vi) Step 3, the claim that the germ of the single-coset family modulo m_V equals f_0(a_jet)·v_0(χ) up to a unit is asserted. IntegralExpansion.main, which the proof cites here, gives only that an integral section exists expanding a given integral family. In (ii), the valuations v(c_0) = kQ(y_p)+B_Q(y_p,α), v(c_ψ) = kQ(y_p) and v(c_r) = 0 are asserted, and the only pointer is RatioVal.main, the statement itself. exists_unit_frame does state the unit u_w that it is cited for. It does not give the m_V-adic-sum formula for the rigidified identity value, and that formula is also asserted. The remaining arithmetic is correct where the page does it: (ii) gives k·v(t_0) = B_Q, and in (vi) the bounds Q(χ) ≤ n'^2 Φ and Q(χ) < Q(χ+q'z) match small_combination_strict_min_mod, which also needs Q(z) ≥ 1 for z ≠ 0. The proof proves the statement as printed, but it is presented as complete while these steps are only sketched.

### `res:P11.S4.R10.L18`: SOUND AS WRITTEN

- All five steps are argued, cited (A.4.1, A.4.2, A.4.6, A.4.11, A.4.45, A.4.46, P13.S5.R05, P13.S5.R06.L4, P14.S2.R31l.L4) or pointed; the five pointers opened state what they are used for. Only blemish: Step 4 (S8) calls u algebraic and then clears the denominator of u times iota(Omega), a muddled phrase delegated to ToricDenom.exists_gen_bound.
- Detail: Pointers opened: Triple.adm8_allGood_sig_of_isTriple (gives adm8, AllGood, sig_all from the Galois triple, as Step 1 claims for S2, S3); TripleGal.Jumps.exists_jumpsAre_goodJ_n with GoodJ (card r, conjugate symmetry a to t-1-a, no jump in [-1,t], as Step 3 claims); ToricDistribution.gen_relation (Artin reciprocity plus toric-sum formula plus toric element give adm10 = S9); LamTie.sum_th_empty_ne_zero (sum of theta values at Q empty is non-zero and an admissible s exists, as used in Step 4 and Step 5); TraceConj.exists_gl_conj_of_trace_eq (Carayol over a DVR: residual span of rho plus equal traces give a GL_r(O) intertwiner, as used for conjugate self-duality; the span transfer from rho-bar to the scalar twist chi_cyc^t T is valid since nonzero scalar multiples have the same span). Checked by hand: purity step at other places (|beta| at most Nv^((r+4-t)/2) < 1 since r+5 at most t, excluding eigenvalues 1 and Nv), irreducibility via Brauer-Nesbitt, wild inertia trivial via prime-to-l unipotent action. The proof proves the statement as printed (S4 for all labels, which implies it for good labels).

### `res:P7.S5.R19.L22`: OUTLINE

- Step 1 'Combining (g'_v)_v with a basis matrix tuple (g_v)_v of L gives a frame phi in Frm_j(Lambda,(c',L''))' and Step 4 'ord_p(det m_{j,b}(g_v)) = -len_v(j,L)': both rest on the unstated construction of the pending data (frames, bc, difference operator, len).
- Detail: The paper never constructs the pending data 'formed as in (AE2)' from an arbitrary family F (frames as basis-matrix tuples, coordinate change bc_phi, the difference operator Delta_j, len as concrete lattice length). Step 1 asserts that the basis tuples form a frame and Step 4 identifies len_v with minus ord_p det of the basis, with no argument or pointer. The rest is delegated by pointers. The four opened pointers state what they are used for: frame_edge_identity_holds (XEdge: g', h' with mF(h') = mF(g') DgX), FrameUnitLemmas.place_arith (the integer identity summing to 0 behind the valuation cancellation), xPair (pairing against bideterminants lies in MG (the c-valuation set) times the product of c_N, stated with the concrete len X and phi.g'), and tgt_bidet (target bideterminant membership criterion giving the additive closure of a times products with F_b in deltaL). Minor points: the notations Low_{i0}(j,Psi_0) and P^{(0)}_{i0}(I*) are not defined in R41a.D2/D3.

### `res:P8.S4.R31.L2`: SOUND AS WRITTEN

- Gelfand-Kazhdan argument: Steps 4(ii), 5, 6, 7 and 8 are argued on the page and re-derived by hand. Step 2 (θ fixes big-cell double cosets; θ inner on H_z), Step 3 (case C preserves decay) and Step 4(i) (β = c·β_∞) are delegated to pointers that state exactly these facts.
- Detail: Pointers opened (five): TopH.lemB_of (∃ c > 0, β D F F' = c · betaInf D F F' on InCC A 5), StReps (gq D (c, -Tz d) = h⁻¹ g0 h' with h, h' in H_z and th(g0) = g0), StTransM (th y = u₀ y u₀⁻¹ with u₀ in UUset), StMixed (C maps Vfl into VflA(a - AG - 1)), StCut4 (cases Z_W and C_W of the H_z-averaged identity, exactly as used in Step 7). Checked by hand: the evaluation formula β(c_{x,y}1, c_{a,b}X₀) = c d⁻¹ ⟨B(y,b)* B(x,a), X₀⟩, the Schur averaging that yields κ(A,B) conj κ(E,F) = α(A,F) γ(B,E), the rank-one consequence, and the extension from D^∞ to V via the reproducing formula with exponent N²+1 ≥ A_B. Residual unchecked points: the identification A_1 = α_σ - N² - 1 with Lean's a - AG - 1 (AG not unfolded), and the commuting of H_z^0 with g0 (pointer SymA.big_cell_commute_frame_element not opened).

## Checked by hand after the audit

The one WRONG verdict, `res:P8.S4.R07.L20` (i): the file prints the site-operator involutions as p_l* = -p_l, c_l* = c_l, (c_l^-1)* = c_l^-1. `python analysis/rhq.py src Formalism.FourierDecayAlt.TL.AHyp` shows, lines 32 to 34: `star (L.p l) = -L.pb l`, `star (L.c l) = L.cb l`, `star (L.ci l) = L.cbi l`, where `pb`, `cb`, `cbi` are separate fields of the level data (the barred site operators). The verdict stands.
