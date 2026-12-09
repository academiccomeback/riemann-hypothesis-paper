# Referee 2 report: P9_S8_d (unit P9.S8.R06c)

Second, independent check of the closing editor's pass of 1 Dec 2026 on `sections/P9_S8_d.tex` (16 results changed or added). Build `P9_S8_d_ref2`: 42 pages, 0 undefined control sequences, 0 multiply defined labels, 18 undefined references (6 distinct labels of other files, all in `label_index.tsv`), 11 overfull boxes > 10pt (max 41pt). All 243 Lean names in the file exist in `decls.sqlite`. Cone sizes below are `rhq.py reachcount` (transitive dependency cones; they overlap).

Summary: the editor's statement that all small- and medium-cone subsystems were "reconstructed in full", and that only packages of more than 1,500 declarations remain, is not correct. Seven statements were wrong (undefined objects, or not what the Lean proves), and several "written" proofs were one-sentence pointers to cones of 600 to 6,600 declarations. The statements have been corrected. The proofs that cannot be written in this run are now named in the single Ledger remark, with entry points and sizes.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P9.S8.R06c.L9 | GlobalTheory.canonGauge_exists | DEVIATION | "finite, free, and reduced as a Z-module": `IsReduced O` is reducedness of the ring | wording: reduced ring, additive group finitely generated free |
| res:P9.S8.R06c.L10 | ...Pf.EigA.eigLift_core | WRONG | (ii) uses d_S (and "eigenvector idempotent identities"; Oact_H in the proof of (i)) undefined; Lean: d_S[a] = d[a*]^T, identities = `IsEqv` | definitions added; partitions of unity displayed |
| res:P9.S8.R06c.L2 | GlobalTheory.T.harmonic_value_integral_of_unit_discriminant | EXACT | - | none |
| res:P9.S8.R06c.L11 | GlobalTheory.T.formal_group_points_of_integral_chart_spec | DEVIATION | (iii) uniqueness/scaling only for regular sections (Lean: every section; L5 uses it for symmetric translates); "integral germ" undefined | (iii) restated with the definition of integral germ, existence for regular F, uniqueness and scaling for all F |
| res:P9.S8.R06c.L12 | GlobalTheory.T.gauge_thirdDifference_symmetry_integral_exponentials | WRONG | (ii) uses Q_{p1,p2,[w0]} and N_{p1,p2,[w0]} ("canonical quadratic partial products") without definition | explicit T, Q, N from `TransUnit.quadT/quadQ/quadN` added |
| res:P9.S8.R06c.L5 | GlobalTheory.T.sum_harmonicValues_formalKernel_similitude | EXACT | - | none |
| res:P9.S8.R06c.L13 | GlobalTheory.T.torusExtension_over_completeLocal_dvr | WRONG | (i) "finite flat N-torsion on Ex"; Lean: torsion of the abelian base `Ex.B` | corrected to the abelian base B_av |
| res:P9.S8.R06c.L14 | GlobalTheory.SeriesCharacter.exists_connected_part | WRONG | (i) asserted an open group subscheme G^0 of G_t[p] with I^m in pO(G^0); Lean gives a finite free augmented algebra A, X_0: Spec A -> G[N], (ker e)^m in qA, reduced F-fibre, dual-number lifting, for general W, G, N | (i) restated faithfully (standalone); proofs of (i), (ii) rewritten |
| res:P9.S8.R06c.L6 | GlobalTheory.T.exists_characters_boundedMinors_of_hodgeTateChartBound | WRONG | printed "there exist B matching C"; Lean root quantifies over every valued point datum, and L8 needs it for the point datum of L16(v), whose B only has F_B = F_C, [.]_B = act_C | "for every B with F_B = F_C, [.]_B = act_C belonging to a valued point datum"; e_l := (u^int)^F |
| res:P9.S8.R06c.L15 | GlobalTheory.FramePull.exists_integral_frame_pullback | DEVIATION | special case of the Lean (point datum built on C); hypotheses "single-column germ/evaluation laws" only named | hypotheses spelled out by content and pointed to R1 (2), marked as not proved in the paper |
| res:P9.S8.R06c.L7 | GlobalTheory.T.depth_bound_from_characters_pointDatum | NOT CHECKED | head read (laws and characters hypotheses); Pt1.Transl/Germ/colVal not unfolded | none |
| res:P9.S8.R06c.L16 | GlobalTheory.T.nonempty_tateIsometry_integralFramedPoint_chart | WRONG | (iii) vague ("valued point datum ... compatible with C"), claims a matching B; Lean `LinkSt`: B related to B_T by a regauging eps, with a germ-transfer property. (v) had no hypotheses and claimed "the valued point datum matching C"; Lean gives B with F_B = F_C, [.]_B = act_C only | (iii) restated (cocycle relations of `Related`, germ transfer with eps_L^q); (v) restated with its hypotheses and quantifiers |
| res:P9.S8.R06c.L8 | GlobalTheory.PowGerm.lemmaBT_of_hodgeTate_chart | NOT CHECKED | `LemmaBT` not unfolded | none (proof reordered, see below) |
| res:P9.S8.R06c.L17 | GlobalTheory.PtTie.harmonicValue_translate | NOT CHECKED | (i) structure matches the root; harmA, IsThRule, nrm, ThValTot not unfolded; (ii) is stronger than its Lean root (uniform x_lev, v(u_e) = 0) and is derived from (i) and totality in the text | none |
| res:P9.S8.R06c | GlobalTheory.PlaceInt.HostChart.chBound_host | NOT CHECKED | statement not changed by the pass; roots not unfolded in this run | none |
| res:P9.S8.R06c.R1 | (remark) | WRONG | claimed all cones < 1,500 reconstructed and only > 1,500 packages open; univSt_holds (354) and linkLaw (140) called > 1,500; exists_pow_le_of_isMapOf (1,838), TorusModel.exists_model (591), the single-column germ derivations, the L16 packages and five of the six L17 links missing | rewritten (six groups, entry points, sizes) |

Counts before repair: 16 audited; 2 exact, 3 deviations, 7 wrong, 4 not checked.

## PROOF REVIEW

1. **L6 / L8 / L16(v), blocker.** The proof of L8 took B "matching C" from L6, then applied L16(v), whose equality holds only for the B of L16(v). In the Lean (`PowGerm.lemmaBT_of_characters`) the point datum comes from `integralChart_columns_to_tuple_harmonicValues`, and the characters and depth statements are applied to that datum. Fix: L6 restated (see table), L16(v) restated, and the L8 proof reordered (B from L16(v), h0 canonical for B by L9(i), then L6 and L7 for this B, then the conclusion of L16(v) for the same B and h0).
2. **L15 / L7, blocker (false complete).** L15(ii), (iii) assume the single-column germ statements (`GermExSt`, `JetsSt`, `PullGermSt`, `GermValSt`, `EigGermSt`, `TwistBCSpanStatement`, `VRatioGtStatement`, `UUStatement`). In the Lean they are derived from the laws inside `DepthFromChars.depth_bound_of_chars` by `JetRoad.jetRoad` (686), `FamGermExist.germ_exists_unique_linear` (460), `GermValuation.main` (646), `GermJets.jets` (733), `PullGerm.germ_pullback` (1,213), `T.derivative_congruence_germ_integral_translate` (1,731), `DVR.twistBCSpan_of`, `RatioVal.main` (176) and `UnitBallFree.main` (288). They were neither proved nor recorded, yet L7 applies L15. Fix: hypotheses made explicit, and recorded in R1 (2).
3. **L16(i)-(iv), blocker.** Each was reported as "written" (kind 4), but each proof is one sentence with a pointer to a large cone: `IntegralTate.nonempty_tateIso_of_intChart` (4,655), `PowData.exists_powData` (5,423), `ChartLink.link` (1,277), `boxTup_of_columns` (1,072). Fix: marked as sketched in the text and recorded in R1 (5). The second part of (iv) (`Transfer.value_eq`, read in full) is adequately written.
4. **L17(i), blocker.** Six links are each a one-sentence pointer: `FramedBaseChange.exists_frMap` (802), `ColumnSplit.main` (5,658), `OneColTranslate.oneColumn_translate` (5,560), `PowGerm.frame1St_holds` (180) with `GermBasic.main` (169), `harmonic_value_of_tied_sections` (1,889), and `AlphaForm.alphaForm_at_point` (781) with `PtTie.evI_eq_thExpr_ext` (6,570). Only link (5) had been recorded. Fix: the header says the links are not proved; all of them are recorded in R1 (6).
5. **Wrong statements L10, L12, L13, L14, L16(iii), blockers.** Repaired as in the table. The L14(ii) proof relied on the false group structure of G^0. It is rewritten after `charAt_of_series`: Z := Spec A; X := [u2 conj(a0)] o X_0; the limit value of u at J(X); the character from `exists_character_of_rel`; dual-number points fixed by [u2 conj(a0)] = 1 - [u1 a0].
6. **R1 misstated, blocker.** See LEDGER REMARKS.
7. **L9(ii) proof, major.** The essential step, the gauge-change formula (`TB.GaugeExpSt`), was not stated, and was attributed to res:P9.S8.R06b, which is Wick vanishing for the connection. Fix: the formula is stated and sketched (h'-h is bilinear in logarithm coordinates; exp(k h'_L) = exp(k h_L) exp(k q); Wick pairing). L Q = 0 is derived from harmonicity, and the columns are assembled. The `secondOrder`, `HarmSecondSt` and `GaugeIndependenceColumns` structures were checked.
8. **L12(ii) proof, major.** It cited res:P9.S8.R06b for the theta/iota identities. Fix: the citation is replaced by the canonical-gauge coboundary relations (res:P9.S8.R06b.D2) and injectivity of exp.
9. **L16(iii) proof, major.** It used a wrong pointer: `rhq.py path ChartLink.link T.pointStatements_on_copies_hold` gives NO PATH. Fix: proof sentence replaced and recorded in R1.
10. **L10(ii) proof, major.** It claimed "d_H[a]^T = d_S[a]", but the Lean `EigA.dActS` gives d_S[a] = d_H[a*]^T. Fix: corrected, with the beta_H formula cited from res:P9.S8.R06b.D3.
11. **L11(iii) statement, major.** It was too weak for its use in L5. Fixed (table).
12. **L11(iv) and L13(i), major.** Link (3) of L11(iv) (`exists_pow_le_of_isMapOf`, 1,838) and the Raynaud construction of L13(i) (`TorusModel.exists_model`, 591) are one-sentence pointers to real arguments. Fix: marked and recorded in R1 (3), (4).
13. **Minor issues:**
   - The L9 wording (fixed).
   - L10(ii) inherits the unnecessary canonical-gauge and rationality-quotient hypotheses of (i).
   - L11(i) (`formPt_spec`, 469) remains a sketch of the standard correspondence between formal-group points and the maximal ideal.
   - L13(ii) omits the Lean's "non-positive valuation implies unit".
   - L14(ii) restricts to finite Lambda and adds hypotheses.
   - L6 now makes a forward reference to L16(v) as an example.

Checked and found adequate: the proofs of L2 (both cases against `chBound_zero_of_isUnit_discr` and `ChartUnram.value_mem_rat`), L9(i) (the four regaugings against `canonGauge_of_log` and the step statements), L10(i), L15(i) (against `FramePull.exists_integral_frame_pullback`), L5, and the second part of L16(iv).

## LEDGER REMARKS

One remark remains: `res:P9.S8.R06c.R1`. Before: one remark with three groups that misstated what is open. After: one remark with six groups. Each group names the places of use, the Lean entry points and the cone sizes:

1. Laws of abelian schemes and twisting base change (hypotheses of L13(i), L14(ii), L15-L17): `firstFiveLaws` (4,506), `twistBaseChange_and_valuation_statements` (2,689). The classical members are in Appendix A request 1.
2. Single-column germ statements (hypotheses of L15(ii)-(iii), used in L7): the nine derivations listed above.
3. Formal groups of the integral model:
   - L11(iv): three links (354, 140, 1,838).
   - L11(v): induction (6,048) and its four links.
   - L12(iii): kernel splitting (2,770) and its four links.
   - L12(iv): translation units (5,586) and three links.
4. Raynaud torus extension: `TorusModel.exists_model` (591) and `TorusModel.main` (810).
5. L16 transfer packages:
   - (i): 4,655.
   - (ii): 5,423.
   - (iii): 1,277.
   - first part of (iv): 1,072.
   - (v): 2,281, with `universal_statement` (355) and `frameNSt_holds` (312).
6. The six links of L17(i), and the copy-generator decomposition in Theorem (c): `GeneratorsAtPoint.main` (4,765) inside `T.pointStatements_on_copies_hold` (7,293).

Why these remain open: each is a real argument whose Lean proof runs to hundreds or thousands of declarations, mostly over the abelian-scheme laws. Writing them at research-paper level is beyond this run. Nothing resolved is listed.

## CHANGED BY THE REFEREE

res:P9.S8.R06c.L9
res:P9.S8.R06c.L10
res:P9.S8.R06c.L11
res:P9.S8.R06c.L12
res:P9.S8.R06c.L13
res:P9.S8.R06c.L14
res:P9.S8.R06c.L6
res:P9.S8.R06c.L16

(The text of the Ledger remark res:P9.S8.R06c.R1 was also rewritten. The proofs of L8, L9(ii), L10(ii), L12(ii), L14, L16(iii) and Step 1 of L6 were changed.)

## REQUESTS TO OTHER FILES

- `P16_S13_a` (Appendix D, row for res:P9.S8.R06c.R1) and `reviews/ledger_index.md`: replace the editor's narrowed three-group description with the six groups above. The row should not say that all cones under 1,500 declarations are reconstructed.
- Whichever file defines "valued point datum", "Tate isometry", `Transl_P` and `Germ_P` (P9.S8.R06c.D2 only glosses them): these notions are used in the statements of L6, L7, L15-L17. A precise definition would let those statements be checked against `FamGerm.Pt1`, `Pt1.Transl`, `Pt1.Germ` and `TateIso`.
