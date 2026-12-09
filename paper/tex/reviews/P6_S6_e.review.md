# Review of P6_S6_e (unit P6.S6.R42, split into L1 to L15 and the theorem)

Referee pass on `paper/tex/sections/P6_S6_e.tex` as delivered by the writer. Every first Lean root was read with `rhq.py sig/src`;
proof bodies read: `famAllQ_of_allTrue_alt`, `ratio_total_unitRatio_of_parts`, `linkZero_of_chartZero_alt`,
`linkTail_of_topReadAt_alt`, `reads_uniq`, `referenceTuple_familyPeriod_eq_period`, `linkDown_of_ok`,
`linkOnto_of_ontoAll_third_place_series`, `exists_botDat_pin_of_placed_of_framed`, `exists_geoAll_alt`,
`exists_characters_is_and_same_of_pkHyp`, `IsFam.main_alt_alt`, `colSide_alt` (all 188 lines), `placedP_of_allTrue`,
`lawsLinks_of_geo_rows_cols_alt` (all 154 lines), `unitRatio_laws`. Definitions unfolded: `FamilyAllConditions`, the six link
predicates, `FamilyRatioCondition`, `qPrime_alt`, `UnitRatio`, `col0_alt`, `descentToLevelZero`, `rowFormOfTuple`,
`leadingLinearMap`, `BaseRowSpace`, `BottomData`, `.per`, `.Pin`, `Tup.per/perF/col/up/dn/cTop/cBot`, `FamilyCharacter`, `.c`,
`.t`, `.RowOK`, `.ColOK`, `tailCoefficient`, `LeadingReadAt`, `ReadsCoefficients`, `ReadsG`, `LevelCondition`, `LevG`, `IsJ`,
`LeadingReadStatement`, `AllFamilyConditions` and its six components, `OntoAll`, `Ranks.rS` (= m/2-1; m even, m >= 2),
`ChartAtZeroCondition`, `CVEq`, `GeometricFamily`, `.Is`, `.True`, `.fam`, `Geo`, `commOf`, `FamilyConstants`,
`ColumnOutputCondition`, `QLevAlt`, `FamilyColumnCondition`, `RationalVectorCondition`, `QFam.Pins`, `PlacedConditions`,
`PlacedAlt`, `Framed`, `translationElement`, `IsTranslate'`, `Matches`; statements of the L8 inputs (A) to (D),
`cI_mul_prod_idx_eq_cI_mu0`, `root_of_unity_theta_twist_alt`, `mono_unitRatio`.

## STATEMENT AUDIT

| id | first Lean root | verdict | what differed |
|---|---|---|---|
| res:P6.S6.R42.L1 (construction) | GlobalTheory.MiS.RealPackAlt (and the definitions on its Lean line) | DEVIATION | (R1) "reading map" misstated: `IsJ` = injective, range EQUAL to the value space `ValC(gramC, sgT u)`, archimedean equivariance; text has only "range contains the values". (W3) "leading read at level 1": `LeadingReadAt W u j 1` is at the base point 1 in U(X')(A), not a level. (R3) "level condition of the leading map" mislabelled (`LevelCondition` is a condition on the classes at the base point b), "reads" not stated. (FR) quotient written with c_Bot(t_s) possibly 0 (Lean x/0=0 + `UnitRatio` force c_Bot(t_s)!=0, not said). (b) asserts e^0_{u,mu0}=id as data (it is a theorem for template points). Lean identifier `rec_7` printed. "restriction needed only in L11, L13, L14, L15" wrong (L9, not L11). "Framed" uses (.)^{-1} silently (g_X is a natural number, could be 0 in the type). Components (a), (b), (e), (W1)-(W6) recorded by role only: NOT CHECKED field by field (needs Parts XIII/XIV, P6.S6.R43a/b/g). |
| res:P6.S6.R42.L2 | GlobalTheory.Fam.unitRatio_laws | EXACT | S is a predicate on N in Lean; only its values at primes matter, so "set of primes" is equivalent. |
| res:P6.S6.R42.L3 | GlobalTheory.T.seeSaw_totalConstant_ratio_of_factor_ratios | DEVIATION (minor) | Lean index set is an arbitrary type; text uses the finite twist set of W (special case). kappa_j(sigma,h) depends only on j (sigma determined): fine. |
| res:P6.S6.R42.L4 | GlobalTheory.T.linkZero_of_chartZero' | DEVIATION | Definition of the chart-at-zero condition (made in this statement) omits the last conjunct of `ChartAtZeroCondition`: every psi in Ram_0(t_s) is col^0_s(phi) for some phi. L4 itself stays true (Lean proof discards that conjunct), but the defined notion is weaker than Lean where it is a conclusion (L13 (C9), L15, theorem) and is consumed in L15 Step 6. |
| res:P6.S6.R42.L5 | GlobalTheory.MiTop.linkTail_of_topReadAt_alt | EXACT | Hypotheses (R1)-(R3) at (u, j_f, b_T) and col0 = e_u at mu0 as in Lean (modulo the L1 wording of (R1), (R3)). |
| res:P6.S6.R42.L6 | GlobalTheory.T.linkDown_of_famCh | EXACT | |
| res:P6.S6.R42.L7 | GlobalTheory.T.linkOnto_of_ontoAll' | EXACT | |
| res:P6.S6.R42.L8 | GlobalTheory.T.exists_botDat_of_placedP_framed | EXACT | Inputs (A)-(D) also checked against their Lean statements: exact. |
| res:P6.S6.R42.L9 | GlobalTheory.T.all_true_family_datum_alt | DEVIATION | Coherence (i) omits two clauses of `GeometricFamily.Is`: `top` (leading read (R1)-(R3) at (u, j_a, b_T(g_a))) and, in `bot`, beta(d_a)=b_0(g_a). `top` is needed by L15 (class pin data, L5). |
| res:P6.S6.R42.L10 | GlobalTheory.T.exists_pairwise_same_choices_at_geo | EXACT | |
| res:P6.S6.R42.L11 | GlobalTheory.T.famCh_is_and_tuples_is_of_colOK | EXACT | Holds for every point (no template restriction). |
| res:P6.S6.R42.L12 | GlobalTheory.T.seeSaw_latticeFramePins_finiteIntegralLaws | EXACT | Place laws named by role, not by the (PL1)-(PL12) of R32.L1 (notation, minor). |
| res:P6.S6.R42.L13 | GlobalTheory.T.true_geometry_family_invariance_alt | DEVIATION | (C5) omits the clauses `FX` (rd_j(alpha,psi,y) in F^X_{j,alpha}(w_s) for j+2<=m, psi ramified) and `FT` (F^T(w^0_s) = all functions) of `ColumnOutputCondition`; (C3) does not say what "pins" contains (needed: c_Q(w^0_s)(j)=prod_i(idx_i(j+1)idx_i(j+2))^{-1}, `QFam.Pins.cQ`). |
| res:P6.S6.R42.L14 | GlobalTheory.T.placed_p_of_true_geometry | EXACT | |
| res:P6.S6.R42.L15 | GlobalTheory.T.true_geometry_family_column_data_alt | DEVIATION | Hypothesis "conclusion of L13" inherits the missing FX/FT clauses (weaker than Lean); conclusion "chart-at-zero" inherits the missing surjectivity clause. |
| res:P6.S6.R42 (theorem) | GlobalTheory.MiTop.famAllQ_of_allTrue_alt | DEVIATION | Through L1: hypotheses (W2)/(W3) carry the misstated (R1) and "level 1"; (viii)/(FR) without c_Bot(t_s)!=0. Otherwise exact: quantifiers (exists z, forall u, exists f, d), 1<=r_S, (O), the four classical inputs, all eight conclusions. |

## Per unit (one unit; verdicts per numbered result)

- L1: **major** (R1), (W3); minor (R3), (FR), (b), rec_7, template list, framed convention; by-role components not repairable here (major, ledger item 12).
- L2: **correct**. Proof redone: (ii) exponent NN', valuations additive; (iv) induction. Own route (Lean sub-lemmas not read), elementary.
- L3: **minor** (index set). Proof checked line by line against `ratio_total_unitRatio_of_parts`: case split i+1=i_0 (kappa=1) / sigma=i_0-i-2, rho=i_0-i-1, pairing of c_Bot, nonvanishing via (ii) applied to the relation twice. Correct.
- L4: **major** (definition of chart-at-zero). Proof correct (n=r_S by m even, single channel, tr(delta_b)=R(b), besLev_per_congr).
- L5: **correct**. Claim = `reads_uniq` (read): decomposition z = sum_c e_W^{-1}(delta_c e_W(z)(c)), positivity, (M1). Cases mu=mu0 / mu!=mu0 as in Lean.
- L6: **correct** (assembly; inputs quoted and ledgered).
- L7: **correct** (reach of length 2n+2=m, gap from (W1), (O)).
- L8: **correct**. Group computation redone: (g^{-1}emb(c)g)^{-1} tau = g^{-1}emb(c)^{-1}emb(eta_0 eta)b_0 = tau(f_0,B_0,eta_0,c^{-1}eta).
- L9: **major** (missing clauses). Proof: assembly only, ledgered.
- L10, L11: **correct** (assemblies). L11 needs no template point: the remark in L1 is wrong.
- L12: **correct** (assembly; notation minor).
- L13: **major** (C5) incomplete; minor: (C8) uses c_0(j)!=0 without citing the truth clause (`haT.pinX.mv`).
- L14: **minor** (primitivity sentence garbled: the coordinate is pi_u, whose product with pi_u-bar is T_u, prime to p).
- L15: **major**: Step 5 applies L5 without its hypothesis (leading read at (u, j_a, b_T): Lean `ha.top`, absent from L9(i)); Step 4 attributes the class pin data to "the leading read in (W2)" (Lean uses `ha.top`); Step 3 omits FX/FT (used for (PL1) in Lean); Step 7 uses "the formula for c_Q in L13", which is in L13's proof, not in the hypothesis (Lean: `(hCO.pins t).cQ`). Minor: Step 3 misattributes top sphere (it comes from the quadratic level identity lemma); Step 6 omits coherence of v' and the vector form and shape for v_k, and the surjectivity clause of chart-at-zero (Lean `h4`).
- Theorem: **minor** (statement via L1), proof correct: follows the 17 lines step by step.

## Completeness, rules, density

- One unit, label res:P6.S6.R42, \Origin{F}, \Lean line with the 12 lean_roots (+ FamilyAllConditions): present. Lemmas L1 to L15 labelled res:P6.S6.R42.L<k>, each with a \Lean line whose first entry is the root checked above.
- Ledger remarks: justified (sub-cones of 57 to ~3,200 declarations; not reconstructible within this chunk). One ledger claim is reconstructible and was not: the value e^0_{u,mu0}=id (`TC.stepZeroTwist_reference_tuple_eq_id`) is stated in L1(b) as data; it is a theorem for template points and should be cited where used (L15 Step 5).
- W6 / C.1: fixed letters reused: psi (C.2: the primitive character) for columns and for the additive character; epsilon for residue-field units; o for the type datum; j for the reading map (with j also an index in the same statements); rho-like letter varrho with two meanings inside L1 ((LC) ratio and the row form); q', k' decorated fixed letters. Notation not that of R25/R32 although the text says it is (CT vs CC_Upsilon, io_T vs io^Upsilon, e_{j,alpha} vs e_j(alpha), rd_j vs r_j, law names loc/val/last/real/ker/per/rd vs (loc),(ValX),(ValLastX),(RealEq),(KerX),(PerX),(RdX), place laws by role vs (PL1)-(PL12)). Remark L1r asserts Q(s_0)=empty with no evidence and no use. Evidence tags (PROOF-READ, statement read) printed in remarks (W5: evidence is not printed). up^i "composition in increasing i'" ambiguous. Conventions say "for m odd it is empty" although m is even, m>=2.
- Density: research density is right; no textbook re-derivation to cut (L2's proof is four lines). L9 and parts of L13 are thin but honestly ledgered.
- W3 forbidden phrases: none. No em dashes.

## Build

`python build_section.py sections/P6_S6_e.tex --name P6_S6_e_ref`: OK, 24 pages, undefined control sequences 0, undefined references 62 (other sections, Appendix A), multiply defined labels 0, overfull > 10pt: 5.

## Fixes (applied in the repair pass; see REVIEW RESPONSES in the evidence file)

1. L1(d') (R1): state injectivity, range equal to the value space of u, archimedean equivariance.
2. L1(h) (W3): "a reading map j satisfying (R1)-(R3) at (u, j, 1), 1 the identity of U(X')(A)"; same in L9's proof.
3. L1(d') (R3): state the level condition (conjugation by b carries the level of the level type of s to that of the classes) and the reading identity lambda(v)(h b) = |Stab(c)| period(e_W^{-1}(delta_c j(v)), G).
4. L4: add the surjectivity clause to the chart-at-zero condition.
5. L9(i): add the leading-read clause and beta(d_a)=b_0.
6. L13 (C3): state the pin formula for c_Q; (C5): add FX, FT.
7. L15: Steps 3 to 7 rewritten to cite the right hypotheses ((C3) pins, (C5) FX/FT, (C6), L9(i) leading read, L12 coherence of v').
8. (FR): add c_Bot(t_s)!=0; L3: arbitrary index set; framed: explicit convention.
9. Notation: dictionary to R25/R32, columns written varsigma, additive character e_W, units upsilon, type datum sans-serif o, reading map sans-serif j, row form rw_s, (LC) scalar c_Sigma, q' -> frak q, k' -> l; law names of R25/R32.
10. Remove rec_7, the Q(s_0) claim, the e^0=id assertion in L1(b); correct the template list; m even; ledger wording without evidence tags.

Not repairable here: the field-by-field statement of (W1)-(W6) and of L1 (a), (b), (e), which needs the definitions of Parts XIII/XIV and P6.S6.R43a/b/g (forward references inherent in the blueprint order).
