# Referee Review of `P9_S9_d` (`P9.S9.R11`, `P9.S9.R12`)

Target files audited:
- `E:/Riemann Hypothesis/paper/tex/sections/P9_S9_d.tex`
- `E:/Riemann Hypothesis/paper/tex/sections/P9_S9_d.evidence.md`
- Lean archive under `E:/Riemann Hypothesis/lean-archive/lean/src` via `rhq.py` / `rhx.py`

---

## STATEMENT AUDIT

| id | first Lean root | verdict | what differed |
|---|---|---|---|
| `P9.S9.R11` | `SelfIntersectionVolumeEstimates.topCovolSlim2_use_alt_alt` (proving `GlobalTheory.CovTop.CovolumeBoundOfX`) | **WRONG** | (1) Theorem adds two spurious hypotheses (`\cref{res:P9.S9.R10a}` `VolumeEstimateHypotheses` and `\cref{res:P9.S8.R06}` `DeepStR`), whereas in Lean (`TopCovolSlim2Use.lean:16-22`) both are constructed internally from the 15 hypothesis bundles. (2) Misreads `Fm.CYL <= 9` (`ParamsHeightRankConstant.lean:71`, `ParConsts.lean:22`) as "cyclotomic bound at most $9$" instead of the level-prime scale bound $C_{YL} \le 9$ in (P55). (3) Calls $X_{W,j}$ "archimedean Gram matrices" instead of invertible complex frame matrices in $\GL_D(\C)^{S_\infty(\LL)}$ (`IndefData.XW`, `fcoord`). (4) Uses the bottom-lattice macro `\Mu{j}` (`macros.tex:88`) for the indefinite lift lattice $M_j$ (`IndefSide.lean:315-316`), passes two arguments to `\covol(X_{W,j}, \Mu{j})` instead of $\covol(\rho_{X_{W,j}}(M_j))$ (`macros.tex:34`, \cref{res:P0.S2.R05}), and writes $\lcv(\Mu{j})/\rk_{\OL}(\Mu{j})$ instead of $\lcv(X_{W,j}, M_j)/D$ (though $\rk_{\OL}(M_j) = D$ under the point conditions). (5) Decouples $K$-largeness from $\CH$ in the quantifier order (`Closed`, `FamP.Large K CH`) and uses "admissible" for `FamHyp` / `RowsTAlt`, plus imprecise phrasing of `DGam | minkM` and `∃ CH', ChosenE Fm 3 CH'`. |
| `P9.S9.R12` | `UpperTheory.LiteratureTheorems.published_results_arithmetic` (target `GlobalTheory.CovTop.PublishedHodgeBundleTheorems`) | **DEVIATION** | (1) Item 14 announces "The $28$-field Hodge-bundle package" (`ToKnownTheoremsOf.lean:7-35`) but lists only 27 fields, completely omitting `q9 : ArithHilbertSamuel` (\cref{res:A.9.6}(b)). (2) Bullet 5 misdescribes `p14 : GreenSeriesSt` (`GreenSeriesSt.lean:7-9`) as "Green's parametrisation of cuspidal characters (\cref{res:A.7.3})", whereas `GreenSeriesSt` is the Harish-Chandra generic character series (\cref{res:A.7.3}(c)) (`GreenCuspidal` is constructed inside `topCovolSlim2_use_alt_alt` from `greenRegularCharacters_holds` via `green_of_regular`). (3) Minor wording inaccuracies in `NefRR` (`NefRR.lean:12-14`, lattice-section dimension vs `$h^0$`), `p1`, `p25`, `q15`, and `ArDegree`. |

---

## Per-Unit Evaluation and Lean Evidence

### `P9.S9.R11` — Covolume bound for the lift lattices (`major`)
- **Statement**: **WRONG** (details in STATEMENT AUDIT above).
  - Lean sources read (`PROOF-READ`):
    - `SelfIntersectionVolumeEstimates.topCovolSlim2_use_alt_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/TopCovolSlim2Use.lean:16-22`) takes **exactly 15** arguments (`ResolutionCharZero`, `PrincipalisationCharZero`, `PoincareLelongInv`, `HSUse`, `MoriwakiBigStatement`, `FarguesExact`, `ZarhinStatement`, `NefRR`, `SiegelToroidalIntegral`, `ToroidalForFanKS`, `SemiAbelianLieSeminegative`, `PointSeparationPair`, `ArDegree`, `PublishedHodgeBundleTheorems`, `GrothendieckDeformation`) and outputs `GlobalTheory.CovTop.CovolumeBoundOfX`. It constructs `VolumeEstimateHypotheses` internally (`chow_form_height_comparison`, `small_sections_injective (exists_nonvanishing_of_toroidal hH.sieg hX.ks)`) and `DeepStR` internally (`deep_slim_use h₁ h₂ hPL hU hBig hFar hZar hRR`).
    - `GlobalTheory.CovTop.CovolumeBoundOfX`, `EventuallyAtAllPoints`, `RowsTAlt` (`.../LiftLambdaBound.lean:17-61`), `Formalism.MainNotions.Closed`, `FamP.Large`, `FamP.CYL` (`ParamsHeightRankConstant.lean:71, 138-162`), `Formalism.MainNotions.parConsts` (`ParConsts.lean:19-23`), `GlobalTheory.BigTop.FamHyp` (`TupleReadBaseTupleEqFamily.lean:503-508`), `GlobalTheory.BigTop.PtAt.{S, N}` (`:290-295`), `RecTied` (`CovolXOfCovol.lean:161-162`), `FieldSmall`, `ESerTie`: confirmed exact quantifier structure $\exists \eps_1 > 0\;\forall 0 < \eps \le \eps_1\;\exists K\;\forall \Fam,\CH$: $\mathrm{FamHyp}(\Fam) \to \Fam.\mathrm{Large}(K,\CH) \to \exists C_0 \ge 0\;\exists x_0\;\forall x > \xF,\, x \ge x_0\;\forall \iota \in I(x)\;\forall P$: $(\mathrm{PointConditions'}(P) \wedge \mathrm{RecTied}) \to \forall C \ge C_0$, `(p.S false).L3 (p.N C CH)`.
    - `Formalism.L2.Indef.IndefData.L3` (`IndefSide.lean:315-316`), `Formalism.L2.DIV.ZscOfNum` (`ZscOfNum.lean:59-73`), `NumDatum.{logOm, B0, w, chiK, logDerivativeAtOne}` (`Numbers.lean:60-75, 160-164`), `Formalism.DivisionValues.lcv`, `Formalism.HN.ht`, `Formalism.HermitianLatticesTheory.{realize, realizeRaw, fcoord}`, `GlobalTheory.CovTop.recAt_of_gramAt_alt`, `GlobalTheory.L2.Indef.IndefRows.dW_eq`, `Formalism.L2.N.ExtNRows3.finrank_Mj_eq_dW`: confirmed $\lcv(X_{W,j}, M_j)/D \le \sum_{\rho\in\Pl}((k+j-1)-(m-j))w_{j,\rho}\log\Om + C\,\err$, with $D = \rk_{\OL}(M_j)$ under `PointConditions'`, and confirmed $X_{W,j}$ are invertible complex frame matrices acting via $(X_{W,j,v})^{-1}$ (`fcoord`), not Gram matrices.
- **Proof**: **MATHEMATICALLY SOUND (minor notation/terminology defects)**
  - Steps 1–4 accurately mirror `topCovolSlim2_use_alt_alt`, `topCovolG_alt_alt` (`TopCovolG.lean:39-58`), `GlobalTheory.CovTop.Assembly.covolX_of_lift_bounds_and_coreLe` (`CovolXOfSteps.lean:16-40`), `GlobalTheory.CovTop.Assembly.lcv_le` (`CovolumeFromGramAndBounds.lean:39-85`), `GlobalTheory.CovTop.Assembly.exists_loss_le` (`CovolumeFromGramAndBounds.lean:25-35`), and `GlobalTheory.CutNum.slope_good_ge` (`MajAtAddRight.lean:111-143`).
  - Minor defects in the proof:
    - Step 4 defines `M_j^{\mathrm{main}}`, which clashes with the lift lattice $M_j$ once `\Mu{j}` is corrected to $M_j$; replace `M_j^{\mathrm{main}}` with `\mathrm{cov}_j` (already standard in \cref{res:P9.S8.R17a,res:P9.S9.R01,res:P9.S9.R04}) and replace `\Mu{j}/\rk_{\OL}(\Mu{j})` on lines 91 and 93 with `\lcv(X_{W,j}, M_j)/D`.
    - Step 4 item 3 writes `\rk_{\LL}(\Lambda_{\mathrm{bad}}) \le 3\delta\,\rk_{\LL}(\Lambda_{\mathrm{type}})`, whereas `BadAt` and \cref{res:P9.S9.R08} write $\rk_{\OL}$; unify to $\rk_{\OL}$.
    - Steps 2–4 inherit the undefined term `"admissible"` for families/points; replace with exact references to the standing family hypotheses and the point and tied-record conditions.
    - Step 1 item (4) should name all eight fields of `HSCore.Quoted` (`WellChosen.lean:22-31`), clarifying which come from `PublishedHodgeBundleTheorems` (`q6, q8, q13, q7, q10`, and derived `q12`) and which are proved outright (`chowFormIntExists_holds`, `chow_form_hyperplane_section`).
  - Verified all `\LeanRef` pointers (`exists_loss_le`, `lcv_le`, `covolX_of_lift_bounds_and_coreLe`): all three exist and are genuinely routine real-analysis / linear-arithmetic chaining.
- **Exact Fix**:
  - Remove `R10a` and `R06` as hypotheses in the statement of `P9.S9.R11`, clarifying instead that 2 of the 15 bundles (`HSUse`, `MoriwakiBigStatement`) are proved outright inside Part IX while the remaining 13 come from Appendix A.
  - Fix quantifier order (`FamHyp` + `K`-large at $\CH$), `CYL <= 9` (`C_{YL} \le 9`), divisibility `D_\Gamma(u) \mid M(2fN_m)`, existential design-constant-$3$ parameter $\CH'$, and point-condition wording.
  - Replace `\Mu{j}` with $M_j$, fix `\covol(X_{W,j}, \Mu{j})` -> `\covol(\rho_{X_{W,j}}(M_j))`, write `\lcv(X_{W,j}, M_j)/D` (noting $D = \rk_{\OL}(M_j)$), and describe $X_{W,j} \in \GL_D(\C)^{S_\infty(\LL)}$ accurately as invertible archimedean frame matrices.
  - Rename `M_j^{\mathrm{main}}` -> `\mathrm{cov}_j` in Step 4 and fix `\Lean` / `\LeanRef` line breaking.

### `P9.S9.R12` — Classical inputs in the form used (`major`)
- **Statement / Content**: **DEVIATION** (details in STATEMENT AUDIT above).
  - Lean sources read (`PROOF-READ`):
    - `UpperTheory.LiteratureTheorems.published_results_arithmetic`, `UpperTheory.LiteratureTheorems.every_character_of_literature_of_vWin` (`EveryCharacterOfLiteratureOfVWin.lean:781-813`), `PositivityTheory.Pf1.HilbertSamuelMoriwaki.{hsUse_outright, moriwakiBig_outright}` (`Outright.lean:9-16`), `GlobalTheory.CovTop.PublishedHodgeBundleTheorems` (`ToKnownTheoremsOf.lean:7-38`), all 15 input bundle definitions, and all 28 field definitions + 3 derived theorems (`p18, q2, q12`).
- **Exact Fix**:
  - Add the missing 28th field `q9 : ArithHilbertSamuel` (arithmetic Hilbert--Samuel for nef Hermitian line bundles, \cref{res:A.9.6}).
  - Correct bullet 5 (`p14 : GreenSeriesSt`) from "Green's parametrisation of cuspidal characters (\cref{res:A.7.3})" to "Harish-Chandra generic character series (\cref{res:A.7.3}\textup{(c)})".
  - Refine wording of items 2 (`PrincipalisationCharZero`), 5 (`MoriwakiBigStatement`: $\bar A^{D+1} \le \widehat{\vol}$), 8 (`NefRR`: lattice-section $\Q$-dimension limit $\lim_{\tau\to\infty} D!\,\dim_\Q(H^0_{\mathrm{lat}}(X,a^{\otimes\tau})\otimes\Q)/\tau^D = \deg_X(a)$), 12 (`PointSeparationPair`), 13 (`ArDegree`: add \cref{res:A.9.10} for `ChernDegree`), and item 14 bullets 1, 3, 6, 7 (`p1` log Kodaira--Spencer, `p16` good-metric Chern--Weil + flag push-forward, `p25` $\dim H^0(A,L)=1$, `q15` isolated non-klt divisors).
  - Apply `\sloppy` to the remark and `\raggedright\sloppy\Lean{...\allowbreak{}...}` to eliminate overfull hboxes.

---

## Completeness, Rules W1–W12, Evidence File, and Build Audit

1. **Completeness & File Order**: Both units (`P9.S9.R11`, `P9.S9.R12`) are present in exact file order of `results_part9.jsonl`, labelled `\label{res:P9.S9.R11}` and `\label{res:P9.S9.R12}`, with `\Origin{F}` and `\Lean{...}` lines.
2. **Rules W1–W12 & C.1–C.4**:
   - No Ledger remark is needed or present (routine bookkeeping only, via `\LeanRef`).
   - All global macros follow `macros.tex` (after fixing the misuse of `\Mu{j}` for $M_j$); British spelling (`W10`) is consistent (`summarised`, `normalised`, `formalised`, `parametrisation`); no em dashes are used as punctuation.
   - Zero Lean identifiers appear in the running text (after removing/avoiding them cleanly).
3. **Cross-references**: All 48 `\cref` / `\eqref` targets in `P9_S9_d.tex` exist in `paper/tex/sections/*.tex` (including `\cref{res:P9.S8.R24}` in `P9_S8_h.tex:225`).
4. **Evidence file (`P9_S9_d.evidence.md`) defects**:
   - Line 19 cites a non-existent declaration name `Formalism.LocalToGlobal.IndefiniteForms.IndefUse.dW_eq`; the actual Lean declaration at `Formalism/LocalToGlobal/IndefiniteForms/IndefUse.lean:123-140` is `Formalism.L2.Indef.IndefRows.dW_eq` (and `Formalism.IndefR.Cx.CxData.MLat` at `PartsOrth.lean:249-250`).
   - Line 39 contains an uncleaned internal draft note ("wait: let's check our prose...").
   - Section 4 carries over the `\Mu{j}` notation error.
   - Section 5 does not follow the requested `(declaration; STATEMENT-READ or PROOF-READ; why routine)` list format cleanly per declaration.
5. **Baseline Build (`--name P9_S9_d_ref`)**:
   - Command: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S9_d.tex" --name P9_S9_d_ref`
   - Output: `OK pages=5 | undefined references: 70 | undefined control sequences: 0 | multiply defined labels: 0`
   - Log check (`build/P9_S9_d_ref/main.log`): **10 overfull hboxes > 10pt** (up to `295.1pt` on `\Lean{...}` at lines 18 and 134, and `20.5pt–81.5pt` inside the `enumerate` items of `R12` at lines 115, 117, 120, 125). These will be fixed with `\allowbreak{}` and `{\raggedright\sloppy ...}` / `\sloppy`.
