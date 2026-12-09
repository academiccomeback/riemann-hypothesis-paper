# Pass 3 Closure Report — `P9_S8_d` (`res:P9.S8.R06c`)

Build `P9_S8_d_close3`: **59 pages** (up from 42 pages after Referee 2 / Editorial pass; **+17 pages**), **0 undefined control sequences**, **0 multiply defined labels**, **0 `Missing character` warnings**, 53 undefined cross-section references (all verified in `label_index.tsv`), 16 overfull boxes > 10pt (max 41pt). All 404 `\Lean`/`\LeanRef` names (347 unique) verified in `decls.sqlite`.

## ITEMS

| Ledger label | item | kind | action |
| :--- | :--- | :--- | :--- |
| `res:P9.S8.R06c.R1` | (1) Laws of abelian/semi-abelian schemes & twisting base change (`firstFiveLaws`, `twistBaseChange_and_valuation_statements`) | (5) still open | Kept as `res:P9.S8.R06c.R1`~(1) (cones 4,506 & 2,689; classical members cited via `res:A.9.7`, `res:A.9.26`; item number (1) preserved for `P15_S9.tex:308`). |
| `res:P9.S8.R06c.R1` | (2a) Twisted section spanning (`ReciprocityTheory.ChartRestriction.G.DVR.twistBCSpan_of`) | (3) routine | Proved in `res:P9.S8.R06c.L22`~(i) directly from twisting base change (7-line Lean proof). |
| `res:P9.S8.R06c.R1` | (2b) Torsion theta-trivialisation valuation ratio (`GlobalTheory.RatioVal.main`) | (4) real argument | Proved in `res:P9.S8.R06c.L22`~(ii) by comparing $k$-th power trivialisations over $\mathcal{O}_v$. |
| `res:P9.S8.R06c.R1` | (2c) Free $\mathcal{O}_v$-basis of degeneration unit ball (`GlobalTheory.UnitBallFree.main`) | (4) real argument | Proved in `res:P9.S8.R06c.L22`~(iii) via coset representatives, integral base coordinates, and principal valuation rescaling (`res:A.9.26`~(b)). |
| `res:P9.S8.R06c.R1` | (2d) Existence, uniqueness, and linearity of single-column germs (`GlobalTheory.FamGermExist.germ_exists_unique_linear`) | (4) real argument | Proved in `res:P9.S8.R06c.L22`~(iv) via unit rigidifier division, denominator clearing, and uniformisation expansion isomorphism. |
| `res:P9.S8.R06c.R1` | (2e) Valuation lower bound and origin isolation for single-column germs (`GlobalTheory.GermValuation.main`) | (4) real argument | Proved in `res:P9.S8.R06c.L22`~(v) via $Q$-minimising coset shifts, identity-section frame comparison, and strict ultrametric tail bound. |
| `res:P9.S8.R06c.R1` | (2f) Single-column jet matching with quadratic valuation bound (`GlobalTheory.GermJets.jets`, incl. `IntegralJets.integral_jets` & `SmallJets.torus_jets`) | (4) real argument | Proved in full in `res:P9.S8.R06c.L22`~(vi): abelian-base jet surjectivity ($4n'+4\le q'$, `res:A.9.7`, `res:A.9.26`~(c)(ii),(iv)), special-fibre torus-character jet spanning, and Nakayama lifting over $V$; `res:P9.S8.R06c.L15` hypothesis note updated. |
| `res:P9.S8.R06c.R1` | (2g) Remaining single-column inputs (`JetRoad.jetRoad`, `PullGerm.germ_pullback`, `T.derivative_congruence_germ_integral_translate`) | (5) still open | Kept as `res:P9.S8.R06c.R1`~(2) (cones 686, 1,213, 1,731). |
| `res:P9.S8.R06c.R1` | (3a) Finite height of uniformised formal group (`L11`(iv): `PowGerm.univSt_holds`, `T.universal_statement`, `LinkLaw.linkLaw`, `PlaceFinHt.exists_pow_le_of_isMapOf`) | (4) real argument | Proved in `res:P9.S8.R06c.L18`~(i)--(iii) (using `res:P13.S4.R43.L22`, `res:P13.S4.R43.L13`, `res:A.9.26`~(a)) and closed `res:P9.S8.R06c.L11`~(iv). |
| `res:P9.S8.R06c.R1` | (3b) Regularity of reached sections (`L11`(v): `ReachRegular.regular_of_reach` and its 4 links) | (5) still open | Kept as `res:P9.S8.R06c.R1`~(3) (cone 6,048). |
| `res:P9.S8.R06c.R1` | (3c) Integrally splitting kernel and $\ell$-primary order (`L12`(iii): `SplitKernel.splitKer_of_allRat`) | (4) real argument | Proved in `res:P9.S8.R06c.L19`~(i)--(iv) (using `res:P13.S4.R43.L21`, `res:A.9.20`~(b)) and closed `res:P9.S8.R06c.L12`~(iii). |
| `res:P9.S8.R06c.R1` | (3d) Symmetric odd-order translation units (`L12`(iv): `TransUnit.exists_trUnit`) | (4) real argument | Proved in `res:P9.S8.R06c.L20`~(i)--(ii) and closed `res:P9.S8.R06c.L12`~(iv) (using `L12`~(ii) and `res:A.9.26`~(b)). |
| `res:P9.S8.R06c.R1` | (4) Raynaud torus extension over complete local DVR (`L13`(i): `TorusModel.exists_model`, `TorusModel.main`) | (4) real argument | Proved in `res:P9.S8.R06c.L21`~(i)--(ii) and closed `res:P9.S8.R06c.L13`~(i) (using `res:A.9.26`~(a),(b)); old Group (4) removed from `R1`. |
| `res:P9.S8.R06c.R1` | (5a) Integral-chart Tate isometry (`L16`(i): `IntegralTate.nonempty_tateIso_of_intChart`) | (4) real argument | Closed proof of `res:P9.S8.R06c.L16`~(i) via moduli pullback/pushforward and `tateTransport_holds` (`res:A.9.26`~(d)). |
| `res:P9.S8.R06c.R1` | (5b) Columns-to-tuple harmonic-value transfer (`L16`(v): `GlobalTheory.transfer_columns`) | (4) real argument | Closed proof of `res:P9.S8.R06c.L16`~(v) via `L11`(ii), `L18`(i), `L23`(i), `L16`(iii), `L16`(iv), `Transfer.exists_inv_pow` (also fixing Pass 2 ref `frameNSt_holds` -> `frame1St_holds`). |
| `res:P9.S8.R06c.R1` | (5c) Remaining transfer packages (`L16`(ii), (iii), first part of (iv): `PowData.exists_powData`, `ChartLink.link`, `boxTup_of_columns`) | (5) still open | Kept as `res:P9.S8.R06c.R1`~(4) (cones 5,423; 1,277; 1,072). |
| `res:P9.S8.R06c.R1` | (6a) Framed-point base change (`L17`(i) link (1): `FramedBaseChange.exists_frMap`) | (4) real argument | Proved in `res:P9.S8.R06c.L23`~(iii) (using `res:A.9.26`~(c)(iii)) and closed link (1) of `L17`~(i). |
| `res:P9.S8.R06c.R1` | (6b) Generating jet frame & algebraic germs (`L17`(i) link (4): `PowGerm.frame1St_holds`, `T.universal_statement`, `GermBasic.main`) | (4) real argument | Proved in `res:P9.S8.R06c.L18`~(i) and `res:P9.S8.R06c.L23`~(i)--(ii); closed link (4) of `L17`~(i). |
| `res:P9.S8.R06c.R1` | (6c) Chart independence / tied-section harmonic value identity (`L17`(i) link (5): `GlobalTheory.harmonic_value_of_tied_sections`) | (4) real argument | Proved in `res:P9.S8.R06c.L23`~(iv) via char-0 exponential chart uniqueness, biextension regauging (`res:A.9.26`~(b)), and `L9`~(ii); closed link (5) of `L17`~(i). |
| `res:P9.S8.R06c.R1` | (6d) Remaining `L17`(i) links (2),(3),(6) and Theorem (c) copy generators (`ColumnSplit.main`, `OneColTranslate.oneColumn_translate`, `AlphaForm.alphaForm_at_point` + `PtTie.evI_eq_thExpr_ext`, `GeneratorsAtPoint.main` + `PowGerm.frameNSt_holds` inside `T.pointStatements_on_copies_hold`) | (5) still open | Kept as `res:P9.S8.R06c.R1`~(5) (cones 5,658; 5,560; 781 / 6,570; 4,765 / 312 / 7,293). |

## CHANGED OR ADDED RESULTS

- `res:P9.S8.R06c.L18` — added — Universal property of integral jet charts, formal-group reading, and special-fibre finite height (`GlobalTheory.PowGerm.univSt_holds`, `T.universal_statement`, `LinkLaw.linkLaw`, `PlaceFinHt.exists_pow_le_of_isMapOf`).
- `res:P9.S8.R06c.L19` — added — Formal-group kernel killing, universal chart completion, rational-torsion descent, and Nakayama integrality (`GlobalTheory.SplitKernel.kills_of_matV`, `exists_completion`, `descends_of_allRat`, `range_le_of_descends`, `mem_range_of_dense`).
- `res:P9.S8.R06c.L20` — added — Local symmetric odd-order theta lifts and generic-fibre germ transport (`GlobalTheory.T.exists_symmetric_lift_odd_order_localRing`, `SymLiftConst.exists_symLift_local`, `T.germ_symmetricTranslate_fibre_eq_model`, `TransportGerm.germIs_translate`).
- `res:P9.S8.R06c.L21` — added — Raynaud torus extension from a split extension and $I$-adic colimit point comparison (`GlobalTheory.TorusModel.exists_model`, `exists_isGt`, `exists_points`, `exists_ringAct`, `exists_mulEquiv`, `isAdicColimit_of_finite_flat`, `isAdicColimit_of_pow`).
- `res:P9.S8.R06c.L22` — added — Twisted section spanning, valuation ratios, unit-ball bases, and single-column germs, valuations, and jets (`ReciprocityTheory.ChartRestriction.G.DVR.twistBCSpan_of`, `GlobalTheory.RatioVal.main`, `UnitBallFree.main`, `FamGermExist.germ_exists_unique_linear`, `GermValuation.main`, `GermJets.jets`).
- `res:P9.S8.R06c.L23` — added — Jet frames, algebraic germs, framed-point base change, and chart independence of harmonic values (`GlobalTheory.PowGerm.frame1St_holds`, `GermBasic.main`, `FramedBaseChange.exists_frMap`, `harmonic_value_of_tied_sections`).
- `res:P9.S8.R06c.L15` — changed — Hypothesis sentence updated only to cite `res:P9.S8.R06c.L22` for the six single-column statements now proved on the page and `res:P9.S8.R06c.R1`~(2) for the remaining three open inputs (mathematical conclusions unchanged).
- `res:P9.S8.R06c.L11` — changed (proof only) — Proof of~(iv) closed via `res:P9.S8.R06c.L18`~(i)--(iii); statement unchanged.
- `res:P9.S8.R06c.L12` — changed (proof only) — Proofs of~(iii) and~(iv) closed via `res:P9.S8.R06c.L19` and `res:P9.S8.R06c.L20`; statement unchanged.
- `res:P9.S8.R06c.L13` — changed (proof only) — Proof of~(i) closed via `res:P9.S8.R06c.L21`; statement unchanged.
- `res:P9.S8.R06c.L16` — changed (proof only) — Proofs of~(i) and~(v) closed (and Pass 2 pointer `frameNSt_holds` corrected to `frame1St_holds` via `L23`~(i)); statement unchanged.
- `res:P9.S8.R06c.L17` — changed (proof only) — Links (1), (4), (5) of~(i) closed via `L18`~(i) and `L23`~(i)--(iv); statement unchanged.
- `res:P9.S8.R06c.R1` — changed — Shortened from 6 groups to 5, keeping only genuinely unproved cones (item (1) numbering preserved).

## STILL OPEN

- `res:P9.S8.R06c.R1` (5 groups remaining; transitive dependency cones in declarations, overlapping and including item (1)):
  1. **Abelian/semi-abelian laws and twisting base change**: `GlobalTheory.firstFiveLaws` (4,506; classical members cited in `res:A.9.7`, `res:A.9.26`), `GlobalTheory.twistBaseChange_and_valuation_statements` (2,689).
  2. **Remaining single-column germ inputs** (hypotheses of `L15`(ii)--(iii) and `L22`(iv)--(vi)): `GlobalTheory.JetRoad.jetRoad` (686), `GlobalTheory.PullGerm.germ_pullback` (1,213), `GlobalTheory.T.derivative_congruence_germ_integral_translate` (1,731).
  3. **Regularity of reached sections** (`L11`(v)): `GlobalTheory.ReachRegular.regular_of_reach` (6,048), with four inductive links `GlobalTheory.T.generator_section_expansion_nu_nonneg` (5,349), `GlobalTheory.T.normalised_pullback_section_nu_nonneg` (5,108), `GlobalTheory.T.symmetric_torsion_translate_section_nu_nonneg` (4,836), `GlobalTheory.T.section_regular_on_model_of_nu_nonneg` (605).
  4. **Remaining chart-to-power transfer packages** (`L16`(ii), (iii), first part of (iv)): `GlobalTheory.PowData.exists_powData` (5,423), `GlobalTheory.ChartLink.link` (1,277), `GlobalTheory.boxTup_of_columns` (1,072).
  5. **Remaining level-prime translation links and copy generators** (`L17`(i) links (2), (3), (6) and Theorem (c)): `GlobalTheory.ColumnSplit.main` (5,658), `GlobalTheory.OneColTranslate.oneColumn_translate` (5,560), `GlobalTheory.AlphaForm.alphaForm_at_point` (781) with `GlobalTheory.PtTie.evI_eq_thExpr_ext` (6,570), and `GlobalTheory.GeneratorsAtPoint.main` (4,765, using `GlobalTheory.PowGerm.frameNSt_holds`, 312) inside `GlobalTheory.T.pointStatements_on_copies_hold` (7,293).

## APPENDIX A REQUESTS

none

## REQUESTS TO OTHER FILES

none

## EDITORS' ITEMS

none
