# Closure report, fourth pass (9 Dec 2026): `P9_S8_d` (`res:P9.S8.R06c`)

Build `P9_S8_d_close4`: 70 pages (was 66 after the N3 referee; +4), 0 undefined control sequences, 0 multiply defined labels, 54 undefined references (all cross-file; every `\cref` target is a local label or is in `label_index.tsv`), 17 overfull boxes > 10pt (max 43pt). All 402 distinct `\Lean`/`\LeanRef` names are in `decls.sqlite`. The file is ASCII (one pre-existing raw `é` removed).

Ledger remarks: 1 before, 1 after (`res:P9.S8.R06c.R1`, still five items; item numbering kept because `P15_S9.tex` cites item (1)). Of its 20 named entry points, 2 were written in full (new lemmas `L24`, `L25`); 18 stay open.

## ITEMS

| Ledger label | item or entry point | kind | action |
| :--- | :--- | :--- | :--- |
| `res:P9.S8.R06c.R1` | (1) `GlobalTheory.firstFiveLaws` (4,506) | (5) still open | Kept. Unfolded: `UT.LL` = `Laws ∧ Laws2 ∧ Laws3 ∧ Laws4 ∧ Laws5` (24 + 4 + 2 + 3 + 3 fields); classical members stay cited via `res:A.9.7`, `res:A.9.26`. |
| `res:P9.S8.R06c.R1` | (1) `GlobalTheory.twistBaseChange_and_valuation_statements` (2,689) | (5) still open, made precise | Remark now says that three of its five components are on the page (`L22`(i)--(iii)) and names the two that are not: `GlobalTheory.twistBaseChange` (2,457) and `ReciprocityTheory.ChartRestriction.G.DVR.TWM.tw_of` (245). |
| `res:P9.S8.R06c.R1` | (2) `GlobalTheory.JetRoad.jetRoad` (686) | (5) still open | Unfolded: a 14-component package (`JetAlgSt` ... `ChartBCSt`, including `FBOf.fbOf` 134 lines and `FrameChange.hMul` 102 lines); not written in this run. |
| `res:P9.S8.R06c.R1` | (2) `GlobalTheory.PullGerm.germ_pullback` (1,213) | (5) still open | Dependency list read; unchanged. |
| `res:P9.S8.R06c.R1` | (2) `GlobalTheory.T.derivative_congruence_germ_integral_translate` (1,731) | (5) still open | Is `EigenGerm.eigen_germ` (112 lines, dom 67); unchanged. |
| `res:P9.S8.R06c.R1` | (3) `GlobalTheory.T.section_regular_on_model_of_nu_nonneg` (605) | (4) real argument | WRITTEN: `res:P9.S8.R06c.L25` (integral functionals, descent of VGe, integrality from VGe via division on a flat scheme, regularity from non-negative expansion valuation). `L11`(v) link (4) now cites `L25`(iv). Removed from the remark. |
| `res:P9.S8.R06c.R1` | (3) `GlobalTheory.ReachRegular.regular_of_reach` (6,048) | (5) still open through its links | Its own content is the induction already written in `L11`(v); the remark now says this and lists only the three open links. |
| `res:P9.S8.R06c.R1` | (3) `GlobalTheory.T.generator_section_expansion_nu_nonneg` (5,349), `T.normalised_pullback_section_nu_nonneg` (5,108), `T.symmetric_torsion_translate_section_nu_nonneg` (4,836) | (5) still open | Proof bodies read (`GeneratorNu.main`, `GeneratorFrame.main`, `thFrame_of_spanning`, `NuPull.nuGe_zero_of_pulls`, `PlaceInt.nuGe_zero_of_moves`); they rest on the theta-section indivisibility chain and on the twisting statements of item (1). Not written. |
| `res:P9.S8.R06c.R1` | (4) `GlobalTheory.PowData.exists_powData` (5,423), `GlobalTheory.ChartLink.link` (1,277), `GlobalTheory.boxTup_of_columns` (1,072) | (5) still open | Dependency lists read; unchanged. |
| `res:P9.S8.R06c.R1` | (5) `GlobalTheory.PowGerm.frameNSt_holds` (312) | (4) real argument | WRITTEN: `res:P9.S8.R06c.L24` (generating jet frame on a power uniformisation along the n-copy jet chart; truncation compatibility; equivalence of n-copy germs and algebraic germs). Removed from the open list; the proof of Theorem (c) points to `L24`. |
| `res:P9.S8.R06c.R1` | (5) `GlobalTheory.T.pointStatements_on_copies_hold` (7,293) | (5) still open, made precise | `least_value_le` uses only its component `GenPointT` = `GeneratorsAtPoint.main`; the remark now says so. |
| `res:P9.S8.R06c.R1` | (5) `GlobalTheory.GeneratorsAtPoint.main` (4,765) | (5) still open | Proof read; calls ten sub-developments (`PullLin`, `PairingLinear`, `PowThetaFrame`, `powPEL_of_laws`, `unitBall_spanned`, `PowDescent`, ...), of which only `frameNSt_holds` is now on the page. |
| `res:P9.S8.R06c.R1` | (5) `GlobalTheory.ColumnSplit.main` (5,658), `GlobalTheory.OneColTranslate.oneColumn_translate` (5,560), `GlobalTheory.AlphaForm.alphaForm_at_point` (781), `GlobalTheory.PtTie.evI_eq_thExpr_ext` (6,570) | (5) still open | `evI_eq_thExpr_ext` unfolded (`ThetaField.thetaValue_natural_field`, `exists_pull`, `harmonicValue_baseChange_field`, `vtUniq_obj`); `alphaForm_at_point` needs `T.harmonic_value_normalised_pullback_chain_rule` (dom 38). Not written. |

## CHANGED OR ADDED RESULTS

- `res:P9.S8.R06c.L24` — added — generating jet frame on a power uniformisation along the n-copy jet chart, its truncation compatibility, and the equivalence of n-copy germs with algebraic germs (`GlobalTheory.PowGerm.frameNSt_holds`, `FrameN.core_iff`, `BoxFamily.exists_boxPull_gen`).
- `res:P9.S8.R06c.L25` — added — (i) integral K_V-functionals on F, (ii) descent of VGe from F to K_V, (iii) integral extension of a K_V-section whose expansion is VGe-integral, (iv) regularity on G_C of a section all of whose tied F-expansions satisfy NuGe(.,0) (`GlobalTheory.NuRegular.exists_functional`, `NuRegular.vge_descend`, `IntegralSection.main`, `T.section_regular_on_model_of_nu_nonneg`, `NuRegular.main`).
- `res:P9.S8.R06c.L11` — changed (proof only) — proof of (v): link (4) now cites `L25`(iv); the sentence on the induction says which links are recorded in `R1`(3). Statement unchanged.
- `res:P9.S8.R06c` — changed (proof only) — proof of (c): the copy-generator sentence names `R1`(5) and `L24`. Statement unchanged.
- `res:P9.S8.R06c.L4` — changed (proof only, typography) — raw `é` replaced by `\'etale`. Statement unchanged.
- `res:P9.S8.R06c.R1` — changed — remark rewritten: `frameNSt_holds` and `section_regular_on_model_of_nu_nonneg` removed; item (1) names the two open components of `twistBaseChange_and_valuation_statements`; item (3) lists only the three open links; item (5) says only `GeneratorsAtPoint.main` of `pointStatements_on_copies_hold` is used.

## STILL OPEN

- `res:P9.S8.R06c.R1` (transitive dependency cones, overlapping; items (2)--(5) include item (1)):
  1. Laws: `GlobalTheory.firstFiveLaws` (4,506); `GlobalTheory.twistBaseChange_and_valuation_statements` (2,689), of which open: `GlobalTheory.twistBaseChange` (2,457) and `ReciprocityTheory.ChartRestriction.G.DVR.TWM.tw_of` (245).
  2. Single-column inputs: `GlobalTheory.JetRoad.jetRoad` (686), `GlobalTheory.PullGerm.germ_pullback` (1,213), `GlobalTheory.T.derivative_congruence_germ_integral_translate` (1,731).
  3. Regularity of reached sections (induction and last link on the page): `GlobalTheory.T.generator_section_expansion_nu_nonneg` (5,349), `GlobalTheory.T.normalised_pullback_section_nu_nonneg` (5,108), `GlobalTheory.T.symmetric_torsion_translate_section_nu_nonneg` (4,836), inside `GlobalTheory.ReachRegular.regular_of_reach` (6,048).
  4. Transfer packages: `GlobalTheory.PowData.exists_powData` (5,423), `GlobalTheory.ChartLink.link` (1,277), `GlobalTheory.boxTup_of_columns` (1,072).
  5. Level-prime links and copy generators: `GlobalTheory.ColumnSplit.main` (5,658), `GlobalTheory.OneColTranslate.oneColumn_translate` (5,560), `GlobalTheory.AlphaForm.alphaForm_at_point` (781), `GlobalTheory.PtTie.evI_eq_thExpr_ext` (6,570), `GlobalTheory.GeneratorsAtPoint.main` (4,765) (the used component of `GlobalTheory.T.pointStatements_on_copies_hold`, 7,293).

## INHERITED

none

## APPENDIX A REQUESTS

- **Flat base change of global sections along a field extension.** Let $K \to F$ be a field extension, $X$ a quasi-compact quasi-separated $K$-scheme and $\mathcal{F}$ a quasi-coherent $\mathcal{O}_X$-module, with base change $\mathcal{F}_F$ on $X_F = X \times_K F$. Then the natural map $H^0(X,\mathcal{F}) \otimes_K F \to H^0(X_F,\mathcal{F}_F)$ is an isomorphism. Consequently the image of $H^0(X,\mathcal{F})$ spans $H^0(X_F,\mathcal{F}_F)$ over $F$, and every $K$-linear map $\ell \colon F \to K$ induces a $K$-linear map $\Lambda \colon H^0(X_F,\mathcal{F}_F) \to H^0(X,\mathcal{F})$ with $\Lambda(c\,t_F) = \ell(c)\,t$ for $c \in F$, $t \in H^0(X,\mathcal{F})$. Reference: Hartshorne, *Algebraic Geometry*, Ch. III, §9 (flat base change); The Stacks Project, chapter "Cohomology of Schemes", section on flat base change. Used in `res:P9.S8.R06c.L25`(ii); the formalization proves the form used (`GlobalTheory.FieldBaseChange.isExtension_pullOver`, `GlobalTheory.FieldBaseChange.isExtension_termPull`).

## REQUESTS TO OTHER FILES

- `P13_S4_i.tex`, `res:P13.S4.R10a.L16`: its proof delegates "every $F_{q,i,b}$ ... is regular on the proper integral model" to a bare pointer `\LeanRef{GlobalTheory.ReachRegular.regular_of_reach}`. That declaration carries a real argument (an induction whose three links are still open in `res:P9.S8.R06c.R1`~(3)). Suggest citing `\cref{res:P9.S8.R06c.L11}`~(v) (whose last link is now `res:P9.S8.R06c.L25`(iv)) and, while the links are open, `\cref{res:P9.S8.R06c.R1}`.
- `P15_S9.tex` (proof of `res:A.9.26`): still cites `res:P9.S8.R06c.R1`~(1); item (1) is kept with that number, so no change is needed.

## EDITORS' ITEMS

- Pre-existing raw Unicode `é` in the proof of `res:P9.S8.R06c.L4` replaced by `\'etale` (ASCII rule).
