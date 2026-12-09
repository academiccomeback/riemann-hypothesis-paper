# Evidence report for P9_S9_d (`P9.S9.R11`, `P9.S9.R12`)

## 1. Lean declarations read

### Primary roots and core proofs (`P9.S9.R11`)
- `SelfIntersectionVolumeEstimates.topCovolSlim2_use_alt_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopCovolSlim2Use.lean:16-22`, dom 52,229): **PROOF-READ** (complete 7-line source). Confirmed to be the top-level theorem proving `GlobalTheory.CovTop.CovolumeBoundOfX` from the 15 hypothesis bundles (`VolumeEstimateHypotheses` and `DeepStR` are constructed internally).
- `GlobalTheory.CovTop.CovolumeBoundOfX` (`.../ThirdPlaceSeries/LiftLambdaBound.lean:60-61`): **PROOF-READ** (complete definition).
- `SelfIntersectionVolumeEstimates.topCovolG_alt_alt` (`.../ThirdPlaceSeries/TopCovolG.lean:39-58`, dom 12,547): **PROOF-READ** (complete 20-line proof).
- `GlobalTheory.CovTop.Assembly.covolX_of_lift_bounds_and_coreLe` (`.../ThirdPlaceSeries/CovolXOfSteps.lean:16-40`, dom 29): **PROOF-READ** (complete 25-line proof).
- `GlobalTheory.CovTop.Assembly.lcv_le` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/CovolumeFromGramAndBounds.lean:39-85`, dom 26): **PROOF-READ** (complete 47-line proof).
- `GlobalTheory.CovTop.Assembly.exists_loss_le` (`.../CovolumeFromGramAndBounds.lean:25-35`, dom 2): **PROOF-READ** (complete 11-line proof).
- `GlobalTheory.CutNum.slope_good_ge` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/MajAtAddRight.lean:111-143`, dom 25): **PROOF-READ** (complete 33-line proof).
- `Formalism.MainNotions.Closed`, `FamP.Large`, `FamP.CYL` (`Formalism/SharpRestriction/ParamsHeightRankConstant.lean:71, 138-162`): **PROOF-READ**.
- `Formalism.MainNotions.parConsts` (`Formalism/SharpRestriction/ParConsts.lean:19-23`): **PROOF-READ**.
- `GlobalTheory.CovTop.EventuallyAtAllPoints`, `RowsTAlt`, `LiftsCondition`, `CoversCondition`, `GramCondition`..`LowDefectCondition` (`.../ThirdPlaceSeries/LiftLambdaBound.lean:17-61`): **PROOF-READ**.
- `GlobalTheory.CovTop.GramAt`, `RecAt`, `CutAt`, `BadAt`, `LamAt`, `SizeAt`, `MeasAt`, `RatAt`, `CoreAt`, `LowAt`, `AnchorAt`, `GoodCov`, `DeepGoodAt`, `RingAt`, `MapsAt`, `RkAt`, `GminAt`, `FlatDegAt`, `FlatAt`, `UAt`, `DegAt`, `ShareAt`, `HeightAt`, `HSAt`, `SumAt`, `RecTied` (`Development/AbelianVarietyTheory/Definitions/Divisors/CovolXOfCovol.lean:1-170`): **PROOF-READ**.
- `Formalism.L2.DIV.ZscOfNum` (`Formalism/LocalToGlobal/Divisibility/ZscOfNum.lean:59-73`): **PROOF-READ**.
- `Formalism.L2.DIV.NumDatum.B0`, `NumDatum.logOm`, `NumDatum.w`, `NumDatum.eQ`, `NumDatum.chiK`, `NumDatum.logDerivativeAtOne` (`Formalism/LocalToGlobal/Divisibility/Numbers.lean:60-75, 160-164`): **PROOF-READ**.
- `Formalism.L2.Indef.IndefScale.num`, `IndefData.L3`, `IndefData.Frames` (`Formalism/LocalToGlobal/IndefiniteForms/IndefSide.lean:224-233, 297-316`): **PROOF-READ**.
- `Formalism.L2.Indef.IndefRows.dW_eq` (`Formalism/LocalToGlobal/IndefiniteForms/IndefUse.lean:123-140`): **PROOF-READ**.
- `Formalism.IndefR.Cx.CxData.MLat` (`Formalism/LocalToGlobal/IndefiniteReal/PartsOrth.lean:249-250`) and `Formalism.IndefR.Cx.RealDat3.{toCx3, num}` (`Formalism/LocalToGlobal/IndefiniteReal/ZeroPartEigenvalueConvention.lean:120-149`): **PROOF-READ**.
- `Formalism.L2.N.ExtNRows3.finrank_Mj_eq_dW` (`Formalism/LocalToGlobal/NormalizedHeckeFactors/BaseRowsEqRecordRows.lean:20-26`): **STATEMENT-READ**.
- `GlobalTheory.CovTop.recAt_of_gramAt_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/RecAtOfGramAt.lean:17-46`): **PROOF-READ**.
- `Formalism.DivisionValues.lcv`, `Formalism.HN.ht`, `Formalism.HN.muDef`, `Formalism.HermitianLatticesTheory.{realize, realizeRaw, fcoord}`, `GlobalTheory.AllWt.slope_sq`: **PROOF-READ**.
- `GlobalTheory.BigTop.FamHyp` (`TupleReadBaseTupleEqFamily.lean:503-508`), `GlobalTheory.BigTop.PtAt`, `PtAt.S`, `PtAt.N`, `PtAt.Z` (`TupleReadBaseTupleEqFamily.lean:145-295`), `PtAt.PointConditions'` (`Realised.lean:46-80`), `PageFix`, `PageWin`, `SmallFirstModulusBelowScale`, `TameDistinctF`, `ChosenWall`, `BoxesF`, `QDRowsF`, `DGamSmooth`, `TwGood`, `ChosenE`, `TuSize`, `DGamSize`, `FieldSmall`, `ESerTie`: **PROOF-READ**.
- All 25 helper theorem signatures called in `topCovolG_alt_alt`: **STATEMENT-READ**.

### Primary roots and bundle definitions (`P9.S9.R12`)
- `UpperTheory.LiteratureTheorems.published_results_arithmetic` (`.../ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean:781-809`, dom 5,097): **PROOF-READ** (complete constructor).
- `UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin` (`.../EveryCharacterOfLiteratureOfVWin.lean:810-813`, dom 505,345): **PROOF-READ** (complete 4-line call site).
- `PositivityTheory.Pf1.HilbertSamuelMoriwaki.hsUse_outright` and `moriwakiBig_outright` (`.../MoriwakiBigTheorem/Outright.lean:9-16`, dom 3): **PROOF-READ**.
- `GlobalTheory.CovTop.PublishedHodgeBundleTheorems` and derived theorems `.p18`, `.q2`, `.q12` (`.../HodgeBundleWeights/ToKnownTheoremsOf.lean:7-38`): **PROOF-READ**.
- All 15 input bundle definitions (`ResolutionCharZero`, `PrincipalisationCharZero`, `PoincareLelongInv`, `HSUse`, `MoriwakiBigStatement`, `FarguesExact`, `ZarhinStatement`, `NefRR`, `SiegelToroidalIntegral`, `ToroidalForFanKS`, `SemiAbelianLieSeminegative`, `PointSeparationPair`, `ArDegree` = `ArBirational ∧ ChernDegree`, `PublishedHodgeBundleTheorems`, `GrothendieckDeformation`, plus `GreenCuspidal`, `ChowFormIntExists`, `ToroidalCharts`, `HSCore.Quoted`, `VolumeEstimateHypotheses`): **PROOF-READ** (definition bodies read).
- All 28 fields `p1..p26, q1..q18` of `PublishedHodgeBundleTheorems` (`ToroidalCompactification`, `VolGe`, `VolNef`, `ArCalc`, `AbelianDeRham`, `RayClassFieldSt`, `SemistableReductionSt`, `StrongApproxSU`, `GreenSeriesSt`, `GoodChernWeil`, `LandherrSt`, `HasseNormSt`, `SemiAbelianHomExtension`, `InducedSimpleLowestAlcove`, `principalPolarisationOneSection`, `AbMulNSt`, `GrothendieckMessing`, `PrismaticDieudonneHodge`, `KawamataViehweg`, `NefNumerics`, `L2ExtensionLogCanonical`, `ArithHilbertSamuel`, `ChowFormExists`, `CycleHeights`, `SerreHolomorphicSections`, `NadelVanishingAndNonKltDivisor`, `Principalisation`, `FormalAlgebraisation`) and the 3 derived theorems (`FinitenessOfHermitianClasses`, `CanonicalExtensionRankOne`, `ProperIntersectionLength`): **PROOF-READ** / **STATEMENT-READ**.
- Derived bridges in `topCovolSlim2_use_alt_alt` (`chowFormIntExists_holds`, `chow_form_hyperplane_section`, `fubiniStudy_chowHeight_formula`, `toroidalChartsForFan_of`, `toroidalCharts_of_siegel_of_forFan`, `green_of_regular`, `greenRegularCharacters_holds`): **STATEMENT-READ**.

## 2. Disagreements between blueprint sketch and Lean

1. **`P9.S9.R12` field count of `GlobalTheory.CovTop.PublishedHodgeBundleTheorems`**:
   - The blueprint sketch (`results_part9.jsonl` / `audit_C14#C14-R55`) describes `PublishedHodgeBundleTheorems` as a "31-field bundle" and lists 27 items.
   - In Lean (`ToKnownTheoremsOf.lean:7-38`), `PublishedHodgeBundleTheorems` is a structure with **28 fields** (`p1, p2, p3, p4, p5, p8, p12, p13, p14, p16, p19, p20, p22, p23, p25, p26, q1, q4, q6, q7, q8, q9, q10, q11, q13, q15, q16, q18`). Three additional theorems (`p18 : FinitenessOfHermitianClasses`, `q2 : CanonicalExtensionRankOne`, `q12 : ProperIntersectionLength`) are proved outright in lines 36–38 of the same file (which accounts for $28 + 3 = 31$, and matches `top_T06_covolume.md` line 296). Of the three derived theorems, `q12` is explicitly passed into `HSCore.Quoted` in `topCovolSlim2_use_alt_alt`.
2. **`P9.S9.R12` count of literature bundles**:
   - `topCovolSlim2_use_alt_alt` takes **15** hypothesis arguments; two (`HSUse` and `MoriwakiBigStatement`) are proved outright in the archive (`hsUse_outright`, `moriwakiBig_outright`), while `every_character_of_literature_of_vWin` supplies the remaining **13** bundles from `OpenLiteratureStatements`. Note also that `GreenCuspidal` and `FubiniStudyChowHeight` are not separate arguments of `topCovolSlim2_use_alt_alt`, but are constructed inside it via `green_of_regular greenRegularCharacters_holds` and `fubiniStudy_chowHeight_formula hP`.

## 3. Extra dependencies used

- `P9.S9.R11` uses `\cref{res:P0.S2.R03}`, `\cref{res:P0.S2.R04f}`, `\cref{res:P0.S2.R05}`, `\cref{res:P9.S7.R15}`, `\cref{res:A.7.3}`, and `\cref{res:A.9.5}`.
- `P9.S9.R12` references `\cref{res:P9.S2.R20}`, `\cref{res:P9.S2.R24}`, `\cref{res:P9.S2.R25}` (for `moriwakiBig_outright` and `hsUse_outright`), plus Appendix~A entries `A.4.1`, `A.4.3`, `A.4.4`, `A.7.3`, `A.8.5`, `A.9.1`--`A.9.8`, `A.9.10`--`A.9.12`, `A.10.6`.

## 4. STATEMENT PASS (Ready C unfolding)

### `P9.S9.R11` (`SelfIntersectionVolumeEstimates.topCovolSlim2_use_alt_alt` / `GlobalTheory.CovTop.CovolumeBoundOfX`)
- `Closed FamHyp P` (`Formalism.MainNotions.Closed`): unfolded to $\exists\eps_1 > 0\;\forall 0 < \eps \le \eps_1\;\exists K\;\forall\Fam,\CH$: $\mathrm{FamHyp}(\Fam) \wedge \mathrm{Large}(\Fam, K, \CH) \Rightarrow P(\Fam,\CH)$, referring to \cref{res:P0.S2.R03,res:P0.S2.R04f}.
- `FamHyp` (`GlobalTheory.BigTop.FamHyp`): unfolded into its 14 standing family hypotheses (`PageFix`, `PageWin`, `SmallFirstModulusBelowScale`, `TameDistinctF`, `ChosenWall`, $D_\Gamma(u) \mid M(2fN_m)$ eventually, `BoxesF`, `QDRowsF`, `CYL <= 9`, `DGamSmooth`, `TwGood`, $\exists \CH',\,\mathrm{ChosenE}(\Fam,3,\CH')$, `TuSize`, `DGamSize`).
- `EventuallyAtAllPoints` & `RowsTAlt` (`LiftLambdaBound.lean:17-19`): unfolded to $\exists x_0\;\forall x > \xF,\, x \ge x_0\;\forall\iota\in I(x)\;\forall P$: `PointConditions'` and `RecTied` (`FieldSmall` and `ESerTie`) $\Rightarrow \dots$.
- `(p.S false).L3 (p.N C CH)` (`IndefSide.lean:315-316`, `ZscOfNum.lean:59-73`, `Numbers.lean:60-75, 160-164`, `IndefRows.dW_eq`): unfolded to $\lcv(X_{W,j}, M_j)/D \le \sum_{\rho\in\Pl} ((k+j-1)-(m-j))w_{j,\rho}\log\Om + C\,\err$ for all $j\in\{1,\dots,m\}$ (with $\rk_{\OL}(M_j) = D$ under `PointConditions'`), invertible frame matrices $X_{W,j} \in \GL_D(\C)^{S_\infty(\LL)}$ acting via $\rho_{X_{W,j}}$, and explicit formulas for $\log\Om$ and $\err = f m b \Lx \log\log x$.

### `P9.S9.R12` (`PublishedHodgeBundleTheorems` and the 15 input bundles)
- Every one of the 15 input bundles and every one of the 28 fields (`p1..p26, q1..q18`, including `q9 : ArithHilbertSamuel` and `p14 : GreenSeriesSt`) plus the 3 derived theorems (`p18, q2, q12`) of `PublishedHodgeBundleTheorems` is unfolded into standard mathematical statements and linked to Appendix~A.

## 5. DELEGATED TO THE FORMALIZATION

- `GlobalTheory.CovTop.Assembly.exists_loss_le`; PROOF-READ; elementary real-analytic limit $\lim_{x\to\infty} 12 e^{-x^{\varepsilon_z/7}}(x^A + x^B + C_1 + C_2 + 1) = 0$.
- `GlobalTheory.CovTop.Assembly.lcv_le`; PROOF-READ; routine linear-arithmetic chaining of the eight pointwise inequalities (`RecAt`, `slope_good_ge`, `CoreAt`, `LowAt`, `SizeAt`, `CutAt`, `BadAt`, `LamAt`) at a single point.
- `GlobalTheory.CovTop.Assembly.covolX_of_lift_bounds_and_coreLe`; PROOF-READ; routine `Closed.and`, `Closed.imp`, and `EventuallyAtAllPoints.and` family/threshold bookkeeping combining the eight closed properties with `exists_loss_le` and `lcv_le`.

## 6. Ledger entries

None.

## 7. Compilation

- Baseline audit build (`--name P9_S9_d_ref`): `OK`, `pages=5`, `undefined control sequences: 0`, `multiply defined labels: 0` (`undefined references: 70`, 10 overfull hboxes $> 10\,\mathrm{pt}$).
- Repaired build (`--name P9_S9_d`): `OK`, `pages=6`, `undefined control sequences: 0`, `multiply defined labels: 0` (`undefined references: 72`, 0 overfull hboxes $> 10\,\mathrm{pt}$).

---

## REVIEW RESPONSES

All defects flagged in `E:/Riemann Hypothesis/paper/tex/reviews/P9_S9_d.review.md` were repaired in place:

1. **`P9.S9.R11` statement**:
   - Removed the spurious extra hypotheses `\cref{res:P9.S9.R10a}` (`VolumeEstimateHypotheses`) and `\cref{res:P9.S8.R06}` (`DeepStR`), which are proved inside `topCovolSlim2_use_alt_alt`; kept only the 15 bundles of `\cref{res:P9.S9.R12}` (noting 2 proved outright in Part~IX and 13 from Appendix~A).
   - Corrected `Fm.CYL <= 9` from "cyclotomic bound at most $9$" to `parameter bound $C_{YL} \le 9$` (from (P55)); clarified `D_\Gamma(u) \mid M(2fN_m)`, $\exists \CH' \in \R,\,\mathrm{ChosenE}(\Fam,3,\CH')$, `q_0 < \Xfl`, and coupled `$K$-largeness at $\CH$` in the quantifier order; replaced undefined "admissible" terminology for `FamHyp` and `RowsTAlt`.
   - Replaced the bottom-lattice macro `\Mu{j}` with $M_j$, corrected the 2-argument `\covol(X_{W,j}, \Mu{j})` to $\covol(\rho_{X_{W,j}}(M_j))$, corrected $\lcv(\Mu{j})/\rk_{\OL}(\Mu{j})$ to $\lcv(X_{W,j}, M_j)/D$ (noting $\rk_{\OL}(M_j) = D$ under the point conditions), and corrected the description of $X_{W,j}$ from "archimedean Gram matrices" to invertible archimedean complex frame matrices in $\GL_D(\C)^{S_\infty(\LL)}$.
2. **`P9.S9.R11` proof**:
   - Renamed local macro `M_j^{\mathrm{main}}` to `\mathrm{cov}_j` in Step~4 to avoid clashing with $M_j$; updated lines 91 and 93 to $\lcv(X_{W,j}, M_j)/D$; aligned bad-part rank notation in Step~4 item~3 to $\rk_{\OL}$; refined Steps~1–4 for exact fidelity to `TopCovolSlim2Use.lean`, `TopCovolG.lean`, and `HSCore.Quoted`.
3. **`P9.S9.R12` remark**:
   - Added the missing 28th field `q9 : ArithHilbertSamuel` (arithmetic Hilbert--Samuel for nef hermitian line bundles, \cref{res:A.9.6}).
   - Corrected bullet~5 (`p14 : GreenSeriesSt`) from "Green's parametrisation of cuspidal characters" to "Harish-Chandra generic character series (\cref{res:A.7.3}\textup{(c)})".
   - Refined wording of `PrincipalisationCharZero`, `MoriwakiBigStatement`, `NefRR`, `SiegelToroidalIntegral`, `ToroidalForFanKS`, `PointSeparationPair`, `ArDegree` (adding \cref{res:A.9.10}), `p1`, `p16`, `p25`, `q15`, and `q7`.
4. **Formatting and Evidence cleanup**:
   - Fixed the Lean declaration name in §1 (`Formalism.L2.Indef.IndefRows.dW_eq`, `Formalism.IndefR.Cx.CxData.MLat`), removed the internal draft note from §2, aligned §4 and formatted §5 consistently.
   - Wrapped `\Lean{...}` lines in `{\raggedright\sloppy\Lean{...\allowbreak{}...}\par}`, added `\allowbreak{}` in long `\LeanRef` calls, and enabled `\sloppy` on `res:P9.S9.R12` to eliminate overfull hboxes.

## EDITORIAL, 2 DEC 2026

Job ED9_b (editorial pass: new Appendix A entries; item C from the writers of Appendix A).

- `res:P9.S9.R12`, item 14 (the 28-field Hodge-bundle package): "lowest-alcove irreducibility of dual Weyl modules" now cites `res:A.8.18` instead of `res:A.8.5`. `res:A.8.5` states standard monomial theory and integral duality and does not state irreducibility; `res:A.8.18` states it in the form of `GlobalTheory.Published.InducedSimpleLowestAlcove` (rhq src: nablaSq k N lam is non-zero and its GL_N-submodules are 0 or all of it, for lam in the closed lowest p-alcove). Checked that this proposition is the field `p23` of `GlobalTheory.CovTop.Hypotheses''` (HodgeBundleWeights/Hypotheses2.lean), i.e. a member of the package the item describes.

No numbered statement changed. Build: `build_section.py ... --name P9_S9_d_ed2`: 0 undefined control sequences, 0 multiply defined labels.
