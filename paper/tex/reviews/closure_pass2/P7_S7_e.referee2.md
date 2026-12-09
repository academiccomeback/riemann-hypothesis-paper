# Pass 2 Referee Report: `P7_S7_e`

## STATEMENT AUDIT

Every result listed under `## CHANGED OR ADDED RESULTS` in `E:/Riemann Hypothesis/paper/tex/reviews/closure/P7_S7_e.closure.md` was checked against the Lean source (`Formalism/SharpRestriction/GrowthBounds/ColumnSystems.lean`, `CovariantDegrees.lean`, `StatementOfDegreeAndBound.lean`, `ConclusionA2.lean`, `ObjPol.lean`, `ObjSeg.lean`, `BinomialRatio/*.lean`, `CoarseMultiplicity/*.lean`, `StandardPolynomials/*.lean`). No other numbered result in `P7_S7_e.tex` was modified in Pass 2. Label uniqueness verified (`46` labels, `0` duplicates, `0` conflicts with `label_index.tsv`).

| Label | Lean root (first) | Initial verdict | Faults found | Post-repair verdict |
|---|---|---|---|---|
| `res:P7.S7.R40.D1` | `Formalism.MainNotions.ColumnSystems.admitted`, `CovariantDegrees.*` | DEVIATION | Broken `\cref{res:P7.S7.R31}` and undefined $\mathrm{KK}_c$, $\mathrm{powSubst}_z$; `(Adm4)` `polWts` precision; `(Adm12)`/`(Adm13)` $p$-integrality and factorial-product binomial approximation clauses; `(Adm14)` $\gamma_l\in\Z$, arbitrary commutative ring $R$, $P_k\ge 1$ | EXACT (repaired in place) |
| `res:P7.S7.R40.D2` | `Formalism.MainNotions.ColumnSystems.ExtendedAllConclusions`, `Closed` | EXACT | None (verified all 10 conclusions `(C1)`–`(C10)`, `HIext`, `CBound`, `DjHyp`, `RhoGE`, `CCe`, `CCe'`, `Closed`) | EXACT |
| `res:P7.S7.R40.L33` | `Formalism.MainNotions.ColumnSystems.ExtendedClosedForm` | EXACT | None | EXACT |
| `res:P7.S7.R40.L34` | `Formalism.MainNotions.ColumnSystems.Pf.closed_extendedAllConclusions` | DEVIATION | Ambiguous existential binding of $H$ in $\mathcal T(P)$; proof faults in `(a)` (undefined $\mathrm{be}$, $\varepsilon$, $R$; real estimate `seg_ord` hidden behind `\LeanRef{...ord\_all}`) and `(c)` ($n=0$ case and $(I+\varpi N)$ factorisation algebra) | EXACT (repaired in place) |
| `res:P7.S7.R40.L35` | `Formalism.MainNotions.ColumnSystems.Pf.numBranch_of`, `dimY_of`, `chainDim_of`, `rankOnDigits_cast`, `partners_factors_of_smith_bases` | EXACT | None | EXACT |
| `res:P7.S7.R40.L36` | `Formalism.MainNotions.ColumnSystems.Pf.lemma44_identity_of_raw_tail`, `paired_lifts_of_identity` | WRONG | (1) `clean at (g,o)` had $\varpi^{\floor{2o}_+}F$ instead of $\varpi^o F$ (contra `IsCleanAwayFromPlane`, `L36(a)`, `L36(b)`); (2) `FormAt` had $P^{I,1}-\mathrm{symFam}$ in hypotheses vs $\langle P,Q\rangle_{\mathrm{Fock}}$ in conclusion instead of $P-\mathrm{symFam}$ (`RestBlockForm.FormAt`) | EXACT (repaired in place) |
| `res:P7.S7.R40.L37` | `Formalism.MainNotions.ColumnSystems.Pf.key3Ord`, `loc4Res`, `restRawTail1_of` | EXACT | Minor clarity in `(b)`: cyclic wrap $\theta_{\mathsf S,0}:=\theta_{0,0}$ in telescoping product | EXACT (clarified in place) |
| `res:P7.S7.R40.L38` | `Formalism.MainNotions.ColumnSystems.Pf.restFacSys_of`, `restAsmRT_of_facSys` | WRONG | (1) Universal parameters `(X,O,w,\mu,n,\beta)` bound outside `(i)`–`(iii)` instead of inside `TransportedAlt`; (2) spurious `(a),(b)` of `L37` hypotheses on `RestCols`, `RestPre`, `RestTCore`; (3) `(i)` `RestCols` had $\exists 0\ne G_j$ instead of $\forall y$ (`ColsAt`), breaking the proof of `(a)` when feeding $\Psi_{\mathsf O}(\mathbf P_j, I_j)$; (4) `(iii)` `RestTCore` had $\abs{A_l-\mathrm{Std}_l}_1\le Q e$ (stronger hypothesis, weaker theorem) instead of the pair of truncated sums $\le Q e$, and omitted the multidegree hypothesis $\bigl(\prod_j\mathrm{head}_j(L,j_u,G_{u,j})\bigr)X^A\in\operatorname{Pol}_{\mathsf K}(\mathsf k,\mathrm{hhDegs})$ | EXACT (repaired in place) |
| `res:P7.S7.R40` | `Formalism.L2.G.local_model_results`, `local_flatness_results`, `extremal_projector_tools_of_loc` | EXACT | None | EXACT |
| `res:P7.S7.R40.R2` | Ledger remark (`Loc8.p15`) | DEVIATION | Item (1) listed `partners_factors_of_smith_bases` as open (already proved in `L35(d)`) and used `restCountLow_of''` instead of `restCountLow_of` | EXACT (repaired in place) |

## PROOF AND POINTER CHECK

1. **Broken cross-reference and undefined terms (`res:P7.S7.R40.D1`)**: Line 1300 cited a nonexistent label `\cref{res:P7.S7.R31}` (causing 1 missing cref in `P7_S7_e.tex`, contrary to `P7_S7_e.closure.md` line 3) and left $\mathrm{KK}_c(g,z,\mathbf P,J)$ and $\mathrm{powSubst}_z$ undefined. Repaired by removing `\cref{res:P7.S7.R31}` and unfolding `G.KKc`, `G.KKstate`, `G.letG`, and `G.powSubst` directly from `ObjPol.lean`.
2. **Wrong statements in `L36` and `L38`**:
   - In `L36`, `clean at (g,o)` used $\varpi^{\floor{2o}_+}$ instead of $\varpi^o$ (`IsCleanAwayFromPlane`), and `FormAt` mixed $P^{I,1}-\mathrm{symFam}$ with $\langle P,Q\rangle_{\mathrm{Fock}}$ (`RestBlockForm.FormAt` has $P-\mathrm{symFam}$ and $\langle P,Q\rangle_{\mathrm{Fock}}$, applied to $P=F^{I,1}$ in `paired_lift_at_of_identity`). Both fixed.
   - In `L38`, `RestCols` was stated existentially ($\exists 0\ne G_j$) instead of universally over $y\in Y_{\mathsf K}$ (`ColsAt`), which invalidated `L38(a)`'s proof when feeding $\Psi_{\mathsf O}(\mathbf P_j, I_j)$ into `RestPre`. Fixed `L38(i)`–`(iii)` and `L38(a)`'s proof to match `ColsDef.lean`, `PreDef.lean`, `TCoreDef.lean`, and `RestAssumptionsOfThreeInterfaces.lean`.
3. **Proof repairs and `\LeanRef` pointers (`L34`–`L38`)**:
   - Checked all 42 `\LeanRef` pointers added in Pass 2 against `rhq.py sig`/`src`.
   - `std_of` (`L34(a)`): verified algebraic threshold derivation in `ThresholdLowerBounds.lean` (`dom=4`); legitimate kind (c).
   - `ord_all` (`L34(a)`): `TopDegreeLeTwoB.lean` calls `seg_ord`, which carries a real kept-block estimate (`top_ord`, `dig`, `oplus`), and `R` was used without definition. Added the definition of $R$ and the 1-sentence summary of `seg_ord` so no real estimate is hidden behind the pointer.
   - `rank_alternative_lower`, `numBranch_of`, `stWeylAt`, `dimY_of`, `chainDim_of`, `rankOnDigits_cast`, `bilinAt_all`, `kerSmithAt_of`, `blockDiag_of_smith`, `restKeptBL`, `ssg_int`, `lemma44_identity_of_raw_tail`, `beyond44_of_restRawTail`, `testFlatAt1`, `srcHalf1_of`, `paired_lift_at_of_identity`, `key_pow_dvd`, `key_minor_dvd`, `key3Ord`, `key3One_S`, `key_lift_identity_lower`, `resPowAt`, `psiRes0_ne`, `resLineAt`, `loc4Res`, `loc4Div_of`, `loc4Ord_of`, `loc4One`, `third_key_of_order`, `local_fourth_of_order`, `restRawTail1_of`, `LvDat.exists_std`, `psi_facts`, `facSysAt_of`, `restFacSys_of`, `lattice_le_span_psi_image`, `xiSpan`, `genSet_le`, `symFam_span`, `restAsmRT_of_facSys`: all verified against Lean statements/proof bodies and faithfully accompany on-page arguments.
   - Added explicit $\mathrm{be}$, $E_0/a+Q/a$ absorption in `L34(a)` (`C5`), $n=0$ case and $M:=(I+\varpi N)^{-1}\operatorname{diag}(u_J)$ in `L34(c)`, and $\theta_{\mathsf S,0}:=\theta_{0,0}$ in `L37(b)`.

## BUILD

`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P7_S7_e.tex" --name P7_S7_e_g`:
- **OK**, `49` pages, `0` undefined control sequences, `0` multiply defined labels, `43` undefined references (all to labels of other sections in `label_index.tsv`; `missing_crefs = []`).
