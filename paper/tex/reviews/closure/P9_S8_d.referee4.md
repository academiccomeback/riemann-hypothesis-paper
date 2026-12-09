# Referee 4 report (9 Dec 2026): `P9_S8_d` (`res:P9.S8.R06c`)

Independent referee; I did not write this file. Lean read with `rhq.py sig/src/file` and `rhx.py`; transitive cone sizes computed by `build/scratch_referee4_P9_S8_d/cone.py` (cone minus the root, the convention of the Ledger). Build `P9_S8_d_ref4`: 70 pages, 0 undefined control sequences, 0 multiply defined labels, 55 undefined references (17 distinct labels, every one in `label_index.tsv`), 18 overfull boxes > 10pt (max 43pt). File stays ASCII with CRLF line ends. Details and pasted Lean: section "REFEREE 4" of `sections/P9_S8_d.evidence.md`.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
| :--- | :--- | :--- | :--- | :--- |
| `res:P9.S8.R06c.L18` | `GlobalTheory.PowGerm.univSt_holds` | EXACT | -- | -- |
| `res:P9.S8.R06c.L19` | `GlobalTheory.SplitKernel.kills_of_matV` | EXACT | -- | -- |
| `res:P9.S8.R06c.L20` | `GlobalTheory.T.exists_symmetric_lift_odd_order_localRing` | EXACT | -- | -- |
| `res:P9.S8.R06c.L21` | `GlobalTheory.TorusModel.exists_model` | EXACT | (ii) for `A` killed by a power of `I` is a special case of `isAdicColimit_of_pow` | -- |
| `res:P9.S8.R06c.L22` | `ReciprocityTheory.ChartRestriction.G.DVR.twistBCSpan_of` | NOT CHECKED | (i)--(iii) EXACT against `TwistBCSpanStatement`, `VRatioGtStatement`, `UUStatement`; for (iv)--(vi) only the hypothesis lists were read, the conclusions `GermExSt`, `GermValSt`, `JetsSt` were not unfolded | -- |
| `res:P9.S8.R06c.L23` | `GlobalTheory.PowGerm.frame1St_holds` | NOT CHECKED | (i) EXACT against `Frame1St`/`eLG`; (ii)--(iv) not unfolded | -- |
| `res:P9.S8.R06c.D2` | `Formalism.L2.Pj.IsNab` | WRONG | Torsion character datum: printed "a finite flat O_v-group subscheme Z -> G_C x Spec O_v"; `GlobalTheory.FamGerm.Pt1.CharAt` has only a finite flat `O_v`-scheme `Z` with a morphism `jZ : Z.left ⟶ y.t.G.left` (no subgroup, no immersion). Through `L14`(ii), whose conclusion is this datum and whose proof builds a non-immersive `j_Z`, the paper claimed more than the Lean proves. The third pass's two edits (alpha-torsion in `Transl`; exponent in `N`) are right. IsNab/ThValTot/thGen/evI/HTFSt/minorsP not re-unfolded. | clause replaced by the `CharAt` form (finite flat scheme, morphism over `Spec O_v -> Spec V`, killed by `alpha_0`, no subgroup/immersion) |
| `res:P9.S8.R06c.L12` | `GlobalTheory.T.gauge_thirdDifference_symmetry_integral_exponentials` | NOT CHECKED | (iii) EXACT (`splitKer_of_allRat`); the definition of `Sm` (constant terms in `m_V`, via `FormalPts.SmallPt`) confirms the third pass's change; the formulas `quadQ`, `quadN` of (ii) not unfolded | -- |
| `res:P9.S8.R06c.L13` | `GlobalTheory.T.torusExtension_over_completeLocal_dvr` | EXACT | law hypothesis cited `res:A.9.7` only, though `TorusModel.main` uses `hL.mulN`, `hL.globalFns` (= `res:A.9.26`(a),(b)); citation-level | `\cref{res:A.9.7,res:A.9.26}` |
| `res:P9.S8.R06c.L15` | `GlobalTheory.FramePull.exists_integral_frame_pullback` | DEVIATION | (ii),(iii): "a k-good degeneration family", an undefined adjective (the Lean has `s : Fam y.P.D.toPre F k` with `NuGe ... k s 0`, already listed) | "a degeneration family s in Fam(D_P,F,k)" |
| `res:P9.S8.R06c.L16` | `GlobalTheory.T.nonempty_tateIsometry_integralFramedPoint_chart` | DEVIATION | (iv), second part: the level `k` was never introduced (`Transfer.value_eq` quantifies the level `q`). (ii) EXACT against `exists_productData_copies_trivialisation_valuation` (the law assumption is the ledger convention, weaker than Lean); (iii),(v) roots not unfolded | "`k in N` is a level" added |
| `res:P9.S8.R06c.L17` | `GlobalTheory.PtTie.harmonicValue_translate` | WRONG | "theta a 1-good theta frame satisfying NuGe(Q_{D'},1,theta,0)": "1-good theta frame" is defined nowhere in the paper, and the Lean hypothesis is `ThFrame D' ϖ F θ` (primitive theta frame: `θ(0)` the base change of an integral `σ ∈ SecB 1 0` not divisible by `ϖ`), with no `NuGe` hypothesis | replaced by "theta in Fam(D',F,1) satisfying the primitive theta-frame condition of L16(ii) (...)"; NuGe dropped (absent from the Lean, unused in the proof) |
| `res:P9.S8.R06c.L25` | `GlobalTheory.NuRegular.exists_functional` | EXACT | parenthetical "(so the line bundle of U_P is L_{G_C})" attributed the field `PELUnif.bundle` to `TorsionIso` (true fact, wrong reason) | parenthetical reworded |
| `res:P9.S8.R06c.L24` | `GlobalTheory.PowGerm.frameNSt_holds` | EXACT | n-copy germ rendered field by field from `IsGermN`; algebraic germ = `GermA` | -- |
| `res:P9.S8.R06c.R1` | (Ledger) | EXACT | all 20 entry points and sizes re-computed; the five components of `twistBaseChange_and_valuation_statements` as stated | -- |
| `res:P9.S8.R06c.L4` | `GlobalTheory.PlaceInt.exists_isKappa` | NOT CHECKED | (i),(iii),(iv) EXACT (header `N > 0` stricter than Lean for (i), harmless); `TrUnit` of (ii) not unfolded. Today's change was typography only | -- |
| `res:P9.S8.R06c.L11` | `GlobalTheory.T.formal_group_points_of_integral_chart_spec` | EXACT | all five roots read | -- |
| `res:P9.S8.R06c` | `GlobalTheory.PlaceInt.HostChart.chBound_host` | EXACT | (a), (b), (c) compared clause by clause (`D7` fields of (a) taken from `res:P3.S4.R02`); (d) is `L8` | -- |

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
| :--- | :--- | :--- | :--- | :--- |
| `res:P9.S8.R06c.L25` | REPAIRED | minor | Proof follows `NuRegular.exists_functional`, `vge_descend`, `IntegralSection.main`, `exists_extension`, `NuRegular.main` step by step (checked). (iii) said "As G is flat over V" for a G only declared a group scheme; flatness comes from `U.smooth` (`exists_div_of_expandsAt`, `have := U.smooth`). Flat base change (`isExtension_termPull`, cone 75) cited without a reference. Step 2 (tie of `s_F` to `hh`) is a diagram chase pointed to the proof of `NuRegular.main` (lines 232--258), routine. | flatness justified; Hartshorne III.9.3 cited |
| `res:P9.S8.R06c.L24` | SOUND | -- | Construction = `exists_boxPull_gen`; (i) = `trunc_cpy` + `pow_ext` + cancellation of the unit, as in `frameNSt_holds` lines 242--258; (ii) = `pts` + `core_iff` (cone 70). | -- |
| `res:P9.S8.R06c.L11` | OPEN | minor | (i)--(iv) sound. (v) is the induction of `regular_of_reach`; its links (1)--(3) are open in R1(3), link (4) is L25(iv). The written invariant omitted `1 ≤ k` (needed by L25(iv); the Lean invariant is `1 ≤ k ∧ ...`) and that P has the finite-torsion property (from `Good3`). | invariant and hypothesis added; links (1)--(3) stay in R1(3) |
| `res:P9.S8.R06c` | OPEN | -- | (a),(d) complete. (b) uses L11(v) (R1(3)); (c) uses `GeneratorsAtPoint.main` and L17(i) links (R1(5)); the proof says so where it uses them. The application of L17(ii) in (c) is unaffected by the L17 repair (the hypothesis is now weaker). | -- |
| `res:P9.S8.R06c.L17` | OPEN | -- | (i) is a six-link chain; links (2),(3),(6) stated without proof and recorded in R1(5) (`ColumnSplit.main` 5,658; `OneColTranslate.oneColumn_translate` 5,560; `AlphaForm.alphaForm_at_point` 781 with `PtTie.evI_eq_thExpr_ext` 6,570). Honest outline, flagged as such. | -- (statement repaired, see above) |
| `res:P9.S8.R06c.L16` | OPEN | -- | (i), second part of (iv), (v) written; (ii), (iii), first part of (iv) sketched and recorded in R1(4). | -- |
| `res:P9.S8.R06c.L15` | SOUND | -- | relative to its stated hypotheses (R1(1),(2)); (ii) follows `exists_jet_column`, (iii) `exists_eigen_column`. | -- |
| `res:P9.S8.R06c.L22` | SOUND | -- | (i)--(iii) written; (iv)--(vi) written modulo the R1(1),(2) packages assumed in the statement; largest pointer `SmallJets.small_characters_span_jets` (618) sits inside the written three-step argument of (vi). | -- |
| `res:P9.S8.R06c.L23` | SOUND | -- | (iv) written as a three-step chart comparison; pointers `ChartField.chartVal_indep` (1,671) and `harmonic_value_of_tied_sections` (1,890) are the assemblies of the written steps. | -- |
| `res:P9.S8.R06c.L18` | SOUND | -- | (iii) repeats Steps 1--2 of `res:P13.S4.R43.L13` (read; no Ledger there). | -- |
| `res:P9.S8.R06c.L19` | SOUND | -- | -- | -- |
| `res:P9.S8.R06c.L20` | SOUND | -- | `α^k = β^2` is the one-line defect computation of `exists_symLift` (`defect_pow`). | -- |
| `res:P9.S8.R06c.L21` | SOUND | -- | sketch naming every step (largest pointer `TorusModel.exists_points`, 371). | -- |
| `res:P9.S8.R06c.L12` | SOUND | -- | -- | -- |
| `res:P9.S8.R06c.L13` | SOUND | -- | (i) = `TorusModel.main` (read). | -- |
| `res:P9.S8.R06c.L4` | SOUND | -- | only `\'etale` changed today; proof re-read. | -- |

No unflagged outline was found: every proof that rests on unwritten arguments says so at the point of use and cites `res:P9.S8.R06c.R1`.

## LEDGER REMARKS

One remark titled "Ledger" before and after: `res:P9.S8.R06c.R1`, five items, all still open and all accurately sized (cone counts recomputed):
1. laws: `GlobalTheory.firstFiveLaws` (4,506) and, of `GlobalTheory.twistBaseChange_and_valuation_statements` (2,689), the components `GlobalTheory.twistBaseChange` (2,457) and `ReciprocityTheory.ChartRestriction.G.DVR.TWM.tw_of` (245);
2. single-column inputs: `GlobalTheory.JetRoad.jetRoad` (686), `GlobalTheory.PullGerm.germ_pullback` (1,213), `GlobalTheory.T.derivative_congruence_germ_integral_translate` (1,731);
3. the three NuGe links of `GlobalTheory.ReachRegular.regular_of_reach` (5,349; 5,108; 4,836);
4. transfer packages `GlobalTheory.PowData.exists_powData` (5,423), `GlobalTheory.ChartLink.link` (1,277), `GlobalTheory.boxTup_of_columns` (1,072);
5. level-prime links (5,658; 5,560; 781 with 6,570) and `GlobalTheory.GeneratorsAtPoint.main` (4,765).

The fourth pass's removals (`frameNSt_holds` -> L24, `section_regular_on_model_of_nu_nonneg` -> L25(iv)) are justified: both are now proved on the page (checked above). Nothing restored. No inherited items (the remark cites no other file's Ledger).

## CHANGED BY THE REFEREE

res:P9.S8.R06c.D2
res:P9.S8.R06c.L13
res:P9.S8.R06c.L15
res:P9.S8.R06c.L16
res:P9.S8.R06c.L17
res:P9.S8.R06c.L25

(Proof-only edits, statements unchanged: `res:P9.S8.R06c.L11` (v), `res:P9.S8.R06c.L25` (ii),(iii).)

## REQUESTS TO OTHER FILES

- `P9_S8_d` itself is the home of `res:P9.S8.R06c.L14`: no edit was needed there, but note that its conclusion (ii) now means the `CharAt` form of the torsion character datum (D2 repaired); its proof already builds exactly that.
- `P13_S4_i.tex`, `res:P13.S4.R10a.L16` (repeating the fourth-pass editor's request): its proof delegates regularity of reached sections to a bare `\LeanRef{GlobalTheory.ReachRegular.regular_of_reach}` (cone 6,048); cite `\cref{res:P9.S8.R06c.L11}`~(v) and, while its links are open, `\cref{res:P9.S8.R06c.R1}`~(3).
- Appendix A: the fourth-pass request for an entry on flat base change of global sections along a field extension stands; `L25`(ii) now cites Hartshorne III.9.3 in the meantime.
- Any file that uses "1-good theta frame" or "k-good degeneration family" (none found by grep outside this file) should use the primitive theta-frame condition / plain NuGe instead.
