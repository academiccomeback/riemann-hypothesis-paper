# Referee Report: `P9_S3_b` (`P9.S3.R08` and `P9.S3.R10`, with split lemmas `R10.L1`--`L4`)

Target manuscript: `E:/Riemann Hypothesis/paper/tex/sections/P9_S3_b.tex`  
Evidence file: `E:/Riemann Hypothesis/paper/tex/sections/P9_S3_b.evidence.md`  
Pre-repair build (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S3_b.tex" --name P9_S3_b_ref`):  
`OK P9_S3_b_ref pages=12`, `undefined references (expected for other sections): 32`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 1 (max 13pt)` (12.58pt at line 209 in `R10.L4`).

## STATEMENT AUDIT

| ID | First Lean root | Verdict | What differed |
|---|---|---|---|
| `res:P9.S3.R08` | `GlobalTheory.T.slopeLowerBound_topLattice_offHypersurface` (`SlopeBound`) | **DEVIATION** | Omits "positive definite" for `nm_j` (`HermFam.posDef`); uses undefined complex tensor norm notation `\norm{c;\, g}_{j,\sigma}` in `(iv)` and omits `m\ge 0` while leaving `\norm{u}_{\mathrm{fr}_\sigma}` for general $u\in\C^N$ implicit; in `FlatAt` (line 16), omits $F$-semilinearity/$\mathrm{mul}$-compatibility of $\iota$, restricts $\mathrm{res}$'s domain to $\operatorname{span}_E(\iota(V_0))$ rather than $A'\to E^\delta$ mapping $\operatorname{span}_E(\iota(V_0))$ onto $E^\delta$, omits $E$-subspace/$E$-linearity details of $U_a,\mathrm{sym}_a$, and leaves $l$ unbound in $f(s,l)=c'\prod_p\sum_r l_r y_{p,r}$ instead of equality in $E[l_0,\dots,l_{N-1}]$. |
| `res:P9.S3.R10.L1` | `GlobalTheory.BertiniTop.bertini` (`Bertini`) | **DEVIATION** | First Lean root `BertiniTop.bertini` proves `Bertini` quantifying over **all field extensions** $E/F$, whereas the printed statement restricts to **finite extensions** $E/F$ (`BertiniNF`, second Lean root) even though line 142 of the proof announces it proves the statement for all extension fields $E/F$. Also assumes $\delta\ge 1$ as a hypothesis, whereas Lean (`Bertini`/`BertiniNF`) quantifies over arbitrary $\delta\in\N$ and deduces $\delta=\deg_L(Y)>0$ from `IsChowForm`; and leaves implicit that coordinate vectors $b(z)$ depend on fixed local trivialisations of $L$ at $z$ (so $c\in\overline{E}^\times$ matches those choices) and that the product identity holds in $\overline{E}[l_0,\dots,l_{N-1}]$. |
| `res:P9.S3.R10.L2` | `GlobalTheory.HSCore.exists_split` (`exists_split`; "Moreover" part: `SplitCoord.exists_coord_spec_eq`) | **DEVIATION** | Undefined notion / norm mismatch: line 164 asserts compatibility of `ev_j` "with the $L^2$-norms at points of $Z_s$" and refers to an undefined "hermitian metric family on [the] generating space" of $L_2$, without specifying the Fubini--Study frame data $(w,(A_\sigma)_\sigma)$ on $L$ and $(b_2,w_2,(A_{2,\sigma})_\sigma)$ on $L_2$, the induced pointwise norm `normOn j`, or the scaling factors $c_2(\sigma,q)=\norm{A_{2,\sigma}^\top \sigma(b_2(x_q))}_2$ and $\norm{A_\sigma^\top \sigma(y_q)}_2^j$. Also reuses `p` for point coordinates after `p\colon Y\to\operatorname{Spec} F` in `R10.L1`, omits trivialisation dependence of $y_q$, and writes $f(s,l)=\dots$ without specifying polynomial equality in $E[l_0,\dots,l_{N-1}]$. |
| `res:P9.S3.R10.L3` | `GlobalTheory.HSShort.flatAt_of_simpleAt` | **DEVIATION** | Assumes $\delta\ge 1$, whereas `flatAt_of_simpleAt` quantifies over arbitrary $\delta\in\N$; "attached to $\prod_{j\ge 0} H^0(U, K_Y\otimes L_A\otimes L^{\otimes j})$" omits specifying degree-$j$ embedding `sysOf`; and "satisfying the hypotheses of \cref{res:P9.S3.R10}" inherits `R10`'s missing `ConjCompat A` and auxiliary $(b_2,w_2,A_2)$ data until `R10` is repaired. |
| `res:P9.S3.R10.L4` | `GlobalTheory.T.hilbertSamuelLatticeSystem_hyp` (`GeoHyp.sysOf_hyp`; part (b): `claimS_to_hsClaimS`) | **DEVIATION** | **Totality leak in (b):** omits explicit positivity $d>0$ and $\Lambda_0,\Lambda_D,\Lambda_T>0$, relying silently on Lean's `Real.log 0 = 0`, `Real.log (-x) = Real.log x`, and `x / 0 = 0` inside `ClaimS` and `HSClaimS`. Also forward-references `\cref{res:P9.S3.R10}` with undefined phrases `(with constant 26 and J=\log\Lambda_0)`. |
| `res:P9.S3.R10` | `GlobalTheory.HSShort.geoBound_of_quoted'` (`Quoted -> GeoBound`) | **WRONG** | **Unbound index & missing hypotheses:** line 228 writes $v\in\langle w_{\cdot,k}\rangle_{\cO_F}$ with unbound index `k` instead of $v\in\langle w_{\cdot,0},\dots,w_{\cdot,n-1}\rangle_{\cO_F}$; omits conjugation compatibility `ConjCompat A` ($\norm{A_{\overline{\sigma}}^{-1}\overline{z}}_2 = \norm{A_\sigma^{-1}z}_2$) of the frame $(A_\sigma)_\sigma$ (`Geo.conj`); and omits "positive definite" for $(\norm{\cdot}_{j,\sigma})_\sigma$ (`HermFam`). (Note: `Geo` also bundles $(b_2,w_2,A_2)$ on $L_2$, which can be constructed inside `R10`'s proof from base-point-freeness on smooth projective $Y/F$.) |

---

## Pre-Repair Tallies
- **Blockers found**: `0`
- **Majors found**: `5` (`P9.S3.R08`, `P9.S3.R10.L1`, `P9.S3.R10.L3`, `P9.S3.R10.L4`, `P9.S3.R10`)
- **Minors found**: `1` (`P9.S3.R10.L2`)
- **Wrong statements fixed**: `1` (`res:P9.S3.R10`), plus `5` `DEVIATION` statements repaired (`res:P9.S3.R08`, `res:P9.S3.R10.L1`--`L4`)
- **Unresolved items**: `0`

---

## Completeness & Rules W1--W12 Audit
- **Chunk scope & order**: Both units of Part IX section 3 (`P9.S3.R08`, `P9.S3.R10` in file order of `results_part9.jsonl`, lines 59--60) are present, together with the four split lemmas `P9.S3.R10.L1`--`L4` placed before `P9.S3.R10` in valid dependency order. All numbered environments carry `\Origin{F}` and `\Lean{...}` lines.
- **Lean declaration verification**: All 49 `\Lean{...}` tokens across the 6 `\Lean` lines and all 35 distinct `\LeanRef{...}` declarations were verified against `analysis/index/decls.sqlite` and Lean source files (`0` missing). Zero Lean identifiers appear in prose or statements.
- **Level of detail / `\LeanRef` audit**:
  - **Violation in `R10.L1` (Step 1, line 145)**: `GlobalTheory.ImageDegree.rankGrowth_lineBundleSections_le_image_forms` (`RankGrowthLineBundleSectionsLeImageForms.lean:151-203`) is a **real argument** (generic-point evaluation, birationality -> ratio subfield, valuative criterion of properness + base-point-freeness -> integrality over the cone algebra over every valuation ring, and conductor shift from finite-type integral closure in characteristic $0$), NOT a routine Hilbert-polynomial comparison; must be written in prose rather than hidden as a `\LeanRef`.
  - **Real argument skipped in `R10.L4(a)` (line 203)**: Passing from single-vector `MulBound` (`X.lattice × M_j`) to arbitrary complex-tensor `MulBoundAt` (`\C^N × \C^m`) uses denominator clearing (`exists_smul_mem_span`), $F$-linearity, and **density of $\sigma(F)$ in $\C$ because $F$ is totally complex** (`MulBoundAtOfNotIsReal.lean:50-86`), followed by continuity. Must be reconstructed in prose.
  - **Partially hidden non-routine steps in `R10.L3` (line 186)**: `exists_basis_regular_sequence_of_common_zeros` uses prime avoidance over an infinite field against finite associated-point sets (`RegBasis.exists_regSeq`) plus the smooth Cohen--Macaulay regularity criterion, and `exists_lift_sections_zeroScheme_regularSequence_lineBundle` performs an inductive Koszul Čech gluing using $H^q=0$ ($q>0$); add brief conceptual explanations in prose.
  - Remaining `\LeanRef` pointers were checked (`STATEMENT-READ` / `PROOF-READ`) and confirmed to be genuine routine algebra/bookkeeping/combinatorics/standard descent verifications.

---

## Per-Unit Referee Assessments

### 1. `res:P9.S3.R08` (`Theorem` — Abstract slope inequality)
- **Verdict**: **major**
- **Lean evidence**: `PROOF-READ`: `SlopeLowerBoundTopLatticeOffHypersurface.lean` (27--257), `SlopeLowerBoundTopLatticeOffHypersurfaceStatement.lean` (8--10), `ClaimSOfNumbers.lean` (9--104), `HermSysHypOneLeLambdaZero.lean` (114--252), `DetIsMultiHomogeneous.lean` (111--125), `IsMultiHomogeneousCofactor.lean` (44--66), `ProductOfVectorMultiplicationsMemFiltrationLatti.lean` (13--71), `CoeffLinearSubstColumnMemIntegralLattice.lean` (8--86), `HermFamComplexTensorNormColumnUnitSpheresLe.lean` (14--117), `MonomialCountsDegreeAndWeightedSum.lean` (37--69), `LinearIndependentBasisCoords.lean` (26--73).
- **Findings**:
  1. *(Statement DEVIATION)*:
     - Line 4 omits "positive definite" for $(\norm{\cdot}_{j,\sigma})_\sigma$ (`HermFam.posDef`).
     - Line 7 `(ii)` only defines $\norm{\sigma(w_{\cdot,k})}_{\mathrm{fr}_\sigma}$ while `(iv)` uses $\norm{u}_{\mathrm{fr}_\sigma}$ for $u\in\C^N$.
     - Lines 9--13 `(iv)` use the undefined notation `\norm{c;\, g}_{j,\sigma}` ("complex tensor norm"), omit $\mathsf{m}\ge 0$ (`Fin m`), and write $e_k$ for the $k$-th standard basis vector without defining it (whereas the proof uses $e$ for a tuple $e\colon\{1,\dots,t_k\}\to\{0,\dots,N-1\}$ and collides with $e_{e(q)}$!).
     - Line 16 (`FlatAt`): omits $F$-semilinearity of $\iota$ and action compatibility $\mathrm{mul}_{A'}(u)(\iota x)=\iota(\mathrm{mul}(u)(x))$ ($u\in F^N$); states `res` with domain $\operatorname{span}_E(\iota(V_0))$ instead of $A'\to E^\delta$ mapping $\operatorname{span}_E(\iota(V_0))$ onto $E^\delta$ (as in `R07`); omits stating that $U_a$ are $E$-subspaces and $\mathrm{sym}_a\colon U_a\to E^{\operatorname{MonoDeg}(D,a)\times\{1,\dots,\delta\}}$ are $E$-linear; and leaves $l$ free in $f(s,l)=c'\prod_{p=1}^\delta \sum_{r=0}^{N-1} l_r y_{p,r}$ instead of specifying polynomial equality in $E[l_0,\dots,l_{N-1}]$.
  2. *(Proof MAJOR arithmetic error, line 117)*:
     Recomputing Step 5 from Step 3, Step 4, and `ClaimSOfNumbers.lean:79-88`:
     \[\sum_{k=1}^d \log B_k = R\delta\Bigl(\frac{T}{2}\log\beta+\log\Lambda_0\Bigr) + y_{\max}\Bigl(\frac{T-D}{2}\log\beta+\log\Lambda_D\Bigr) + (d-R\delta-y_{\max})\log\Lambda_T,\]
     where $R:=\binom{T-1}{D}$. Comparing with $(d-R\delta)\bigl(\frac{T}{2}\log\beta+\log\Lambda_D+\log\Lambda_T\bigr) + R\delta\bigl(\frac{T}{2}\log\beta+\log\Lambda_0\bigr)$ gives the non-negative difference
     \[(d-R\delta-y_{\max})\Bigl(\frac{T}{2}\log\beta+\log\Lambda_D\Bigr) + y_{\max}\Bigl(\frac{D}{2}\log\beta+\log\Lambda_T\Bigr)\ge 0,\]
     **not** $y_{\max}(D\log\beta+\log\Lambda_T)$ as printed on line 117 (missing factor $1/2$ on $D\log\beta$, copied imperfectly from `ClaimSOfNumbers.lean:84`'s `y * D * log β`).
  3. *(Proof MINOR variable clashes)*:
     - Lines 60--70, 115 use `E` simultaneously for the extension field `E/F` and the integer exponent $E:=\sum_{a=0}^{T-D-1}\binom{a+D-1}{D-1}(T-a)$ (even writing `"Over $E$, ... $(\gamma/(c')^E)f(s,l)^E$"`!).
     - Lines 54--56 and 84--87 write `e_{e(1)} \cdots e_{e(t_k)}` with `e` overloaded as both tuple and basis vector.
- **Exact fix**:
  - Add "positive definite" in line 4; define $\norm{u}_{\mathrm{fr}_\sigma}:=\norm{\mathrm{fr}_\sigma^{-1}u}_2$ for all $u\in\C^N$ in `(ii)`; define standard basis vectors $\mathbf{1}_0,\dots,\mathbf{1}_{N-1}$ of $F^N$ and the complex tensor norm $\norm{c;\,g}_{j,\sigma}:=\norm{\sum_{i=1}^{\mathsf{m}} c_i\otimes g_i}_{j,\sigma}$ on $V_j\otimes_{F,\sigma}\C$ ($\mathsf{m}\ge 0$) in `(iv)`; make `FlatAt` in line 16 match `R07` and specify equality in $E[l_0,\dots,l_{N-1}]$.
  - Replace basis vectors $e_r$ with $\mathbf{1}_r$ in Steps 2 and 4 (matching `P9_S3_a.tex`), rename exponent `E` to $\operatorname{expo}$ (matching `P9_S3_a.tex`), and fix line 117 to $\frac{D}{2}\log\beta+\log\Lambda_T$.

---

### 2. `res:P9.S3.R10.L1` (`Lemma` — Bertini theorem for simple étale linear sections)
- **Verdict**: **major**
- **Lean evidence**: `PROOF-READ`: `BertiniSimpleZerosGenericSections.lean` (26--63), `BertiniNumberFieldOfHilbertSamuel.lean` (9--16), `DegreeImageBirationalLinearSystemEqSelfInt.lean` (22--111), `RankGrowthLineBundleSectionsLeImageForms.lean` (22--203), `ExistsRatioMemValuationSubringAtGenericPoint.lean` (20--60), `IsIntegralConeRingOfForallValuationSubring.lean` (6--55), `ConeDegreeGrowthChowFormIntegrality.lean` (167--256), `DegreeEqHilbertDegreeOfIsChowForm.lean` (18--23), `ExistsFormOutsideImageIdealVanishingOnBoundary.lean` (16--50), `ExistsFormFiniteFibresBirationalLinearSystem.lean` (18--101), `ExistsHomogeneousFormsQuotientBirationalSystem.lean` (15--98), `ExistsEliminationFormGeneralLinearFormsCone.lean` (14--68), `AevalEqZeroOfPoint.lean` (19--87), `VanishTransferOfVanishOverAlgebraicClosure.lean` (12--26), `ResultantDerivativeNeZero.lean` (21--100), `NotSquareLinearFactorOfPencilLineDiscriminantNeZ.lean` (15--120), `IrreduciblePencilLinePolynomialGenericLine.lean` (19--110), `LinearSectionFiniteInOpenOffBadForm.lean` (20--83), `LinearSectionEtaleOfSquarefreeChowForm.lean` (21--134), `EtaleOfFinrankLeCardAlgHomAlgebraicClosure.lean` (12--60), `ExistsEqIsoSpecComp.lean` (22--152), `ExistsPtOfMemConeOfIsAlgClosed.lean` (21--123), `ChowFormZeroSetExtensionFieldIffCommonConeZero.lean` (17--110).
- **Findings**:
  1. *(Statement DEVIATION)*:
     - First Lean root `GlobalTheory.BertiniTop.bertini` proves `Bertini` (quantifying over arbitrary field extensions $E/F$), while line 133 states only finite extensions $E/F$ (`BertiniNF`, second root) and line 142 immediately says the proof proves it for arbitrary extensions $E/F$.
     - Line 130 assumes $\delta\ge 1$, whereas `Bertini`/`BertiniNF` take arbitrary $\delta\in\N$ (`IsChowForm` + `degree_image_eq_topSelf` gives $\delta=\deg_L(Y)>0$).
     - Line 133--136 omits noting that $b(z)\in\overline{E}^N\setminus\{0\}$ is defined relative to fixed local trivialisations of $L$ at $z$ (with $c\in\overline{E}^\times$ depending on that choice) and that the factorisation holds in $\overline{E}[l_0,\dots,l_{N-1}]$.
  2. *(Proof MAJOR gap — non-routine theorem hidden behind `\LeanRef`)*:
     - Line 145 delegates `GlobalTheory.ImageDegree.rankGrowth_lineBundleSections_le_image_forms` via `\LeanRef` as "comparing the growth...". In Lean, `RankGrowthLineBundleSectionsLeImageForms.lean` contains a substantial commutative-algebra and properness argument (generic-point embedding, birationality -> ratio subfield, valuative criterion of properness + base-point-freeness -> membership in every valuation ring dominating the cone algebra -> integrality -> nonzero conductor shift) that is a REAL ARGUMENT under the paper's level-of-detail rules and cannot be delegated via `\LeanRef`.
  3. *(Proof MINOR errors)*:
     - Line 153 writes "$Q_1\in F[X_0,\dots,X_{D-1}]$ that vanishes at $(s,y)$ over $\overline{F}$": $Q_1$ depends only on $s$ ($D$ blocks of $N$ variables), not $(s,y)$!
     - Line 156: invoking "geometrically irreducible" for $P_{\mathrm{pen}}(T)=f(s,a+Tb)$ over $F(s,a,b)$ is slightly roundabout and leaves $\deg_T P_{\mathrm{pen}}=\delta$ unjustified (`F`-irreducibility transfers directly via the $F[s,b,T]$-automorphism $a\mapsto a+Tb$, and the $T^\delta$-coefficient is $f(s,b)\ne 0$).
     - Line 159: should note $f(s,\cdot)\ne 0$ comes from Step 3 (squarefreeness) and why finite $Z_s(\overline{E})$ forces finite support of $Z_s$ ($Y_E$ is of finite type over $E$, hence Jacobson, `finite_of_finite_pts`).
- **Exact fix**:
  - State `(ii)` for arbitrary extension fields $E/F$ (matching first root `BertiniTop.bertini`), note specialization to finite extensions (`bertiniNF_of_bertini` / `bertiniNumberField_of_hilbertSamuel`), move $\delta>0$ to conclusion `(i)` (`\delta\in\N` in hypotheses), clarify trivialisation dependence of $b(z)$ and polynomial equality in $\overline{E}[l_0,\dots,l_{N-1}]$.
  - Replace the bare `\LeanRef{...rankGrowth\_lineBundleSections\_le\_image\_forms}` in Step 1 with a complete prose proof of the generic-point / valuative-criterion / integral-closure / conductor argument (removing it from "DELEGATED TO THE FORMALIZATION").
  - Fix "$Q_1$ vanishes at $s$ whenever..." in Step 2, sharpen Step 3's irreducibility/degree explanation, and clarify the Jacobson step in Step 4.

---

### 3. `res:P9.S3.R10.L2` (`Lemma` — Splitting and coordinate factorisation on simple étale sections)
- **Verdict**: **minor** (statement deviation on auxiliary norms & notation clash; proof is straightforward)
- **Lean evidence**: `PROOF-READ`: `MemSubPtsIffOfToBaseEq.lean` (18--118), `ExistsCoordinatesSpecialisedFormProdLinearForms.lean` (20--76), `ExistsCoordAtPoints.lean` (20--160); `STATEMENT-READ`: `HasBoundedPolesGlobalData.lean` (109--278), `WellChosen.lean` (61--81), `IsHeightIffOfDegreeEq.lean` (26--27).
- **Findings**:
  1. *(Statement DEVIATION)*:
     - First Lean root `GlobalTheory.HSCore.exists_split` establishes only the splitting-field sentence (over an arbitrary finite base extension of $F$, specialized here to $F$); the "Moreover..." part is `GlobalTheory.HSShort.SplitCoord.exists_coord_spec_eq`.
     - Line 164 refers to an undefined "hermitian metric family on [the] generating space" of $L_2$ and "compatible ... with the $L^2$-norms at points of $Z_s$": in Lean (`Geo`, `Coord`, `ExistsCoordAtPoints.lean`), $L$ carries $(w,(A_\sigma)_\sigma)$ and $L_2$ carries generating data $(b_2, w_2, (A_{2,\sigma})_\sigma)$ ($w_2$ spanning $F^{N_2}$, $\det A_{2,\sigma}\ne 0$, conjugation-compatible), the pointwise $L^2$-norm at $(Z_s,j,\sigma)$ is defined via the Fubini--Study weights (`c_1(\sigma,q)=\norm{A_\sigma^\top \sigma(y_q)}_2$ and $c_2(\sigma,q)=\norm{A_{2,\sigma}^\top \sigma(b_2(x_q))}_2$), and the compatibility identity is $\norm{\sum_i c_i\otimes g_i}_{Z_s,j,\sigma}^2 = \sum_{q=1}^\delta \abs{\sum_i c_i\sigma(\mathrm{ev}_j(g_i)_q)}^2 / (c_2(\sigma,q)\norm{A_\sigma^\top\sigma(y_q)}_2^j)^2$ (`c₂_pos`, `c₂_conj`, `Coord.sq`). Note also that $c_2$ and this norm formula are not needed by `R10.L3` or `R10`.
     - Variable `p` is reused for the point index $p\in\{1,\dots,\delta\}$ after `R10.L1` used $p\colon Y\to\operatorname{Spec} F$.
     - Trivialisation choice for $y_q := b(x_q)$ and polynomial ring $E[l_0,\dots,l_{N-1}]$ for the factorisation of $f(s,l)$ are not explicitly noted.
- **Exact fix**:
  - Rename point index from `p` to `q` ($1\le q\le \delta$), note local trivialisation choices at $x_q\in Z_s(E)$ and equality in $E[l_0,\dots,l_{N-1}]$, explicitly state the frame/generating data on $L$ and $L_2$ together with the induced Fubini--Study $L^2$-norm compatibility formula (`c_2(\sigma,q)>0`, $\overline{\sigma}$-invariance), and note briefly in the proof how `ExistsCoordAtPoints` obtains the pointwise formula from the Fubini--Study weights.

---

### 4. `res:P9.S3.R10.L3` (`Lemma` — Filtration and symbol maps at simple étale sections)
- **Verdict**: **major**
- **Lean evidence**: `PROOF-READ`: `HilbertSamuelFiltrationAtGoodSections.lean` (27--77), `NefBigBaseChange.lean` (14--17), `NefBigSecondBaseChange.lean` (15--19), `ComplexifyStatement.lean` (21--25), `MulBoundAtBaseChange.lean` (138--157), `HilbertSamuelSectionBaseChangeProperties.lean` (51--90), `HilbertSamuelSectionShiftCommSingleMonomial.lean` (122--128), `VanishesToOneOfStalkMap.lean` (21--178), `ExistsBasisRegularSequenceOfCommonZeros.lean` (37--127), `ExistsLiftSectionsZeroSchemeRegularSequenceLineB.lean` (23--203), `ExistsGlobalCombinationOfLocalRegularIdeal.lean` (22--105), `HilbertSamuelDegreeZeroResiduesRangeEqTop.lean` (18--31), `FilVSymVKer.lean` (12--32), `TotFilTotSymKer.lean` (15--30), `ProductOfVectorMultiplicationsGlobalResidues.lean` (17--45), `HilbertSamuelFiltrationSymbolMonomialProduct.lean` (19--74), `KawamataViehwegVanishingNumberFieldTwist.lean` (65--124), `RestrictedSectionChartCoords.lean` (166--198), `FilMonoOfKerRes.lean` (15--59), `FilSpaceVEqSpaceP.lean` (16--46), `MulPowMemAndSpaceVLe.lean` (61--69), `HilbertSamuelVanishingFiltrationDeepestStepSpan.lean` (20--41), `QuasiRegularAlongOfEtale.lean` (648--650).
- **Findings**:
  1. *(Statement DEVIATION, minor)*: Line 177 assumes $\delta\ge 1$, whereas `flatAt_of_simpleAt` takes arbitrary $\delta\in\N$; "attached to $\prod_{j\ge 0}\dots$" can specify placement of $V_j$ in degree $j$; and inheriting `R10`'s hypotheses depends on fixing `R10`'s missing `ConjCompat A` and $(b_2,w_2,A_2)$.
  2. *(Proof MAJOR type & space definition errors, line 187)*:
     - **Type error**: prints $\mathrm{sym}_a\colon U_a\to \mathcal{M}_a(D)\times E^\delta$ instead of **$E^{\mathcal{M}_a(D)\times\{1,\dots,\delta\}}$**.
     - **Wrong defining subspace**: defines $U_a\subseteq V_{T,E}$ as sections in $\operatorname{span}_E(\iota(V_T)) + \sum_{\abs{\alpha}=T-D}\mathrm{mul}_{A'}(s)^\alpha(V_{D,E})$. In fact $\operatorname{span}_E(\iota(V_T))$ *already is* $V_{T,E}$, whereas in Lean (`TopRankPowers.lean:70`, `IntegralBound.lean:76`, `InclEquiv.lean:65`) $U_a$ is the $a$-th vanishing filtration step of `spaceV := H^0(Y_E, K_{Y_E}\otimes L_{A,E}\otimes L_E^{\otimes T}) + \sum_{\abs{\alpha}=T-D}\mathrm{mul}_{A'}(s)^\alpha(V_{D,E}) \subseteq V_{T,E}$, where the inclusion into $V_{T,E}$ holds by `global_le` and `(X.baseChange E).MulStable` (`mulPow_mem_and_spaceV_le`).
  3. *(Proof MINOR omissions/ambiguities)*:
     - Line 184 omits the Poincaré/Koszul adjunction isomorphism $(K_{Y_E}\otimes L_E^{\otimes D})|_{Z_s}\xrightarrow{\sim}\cO_{Z_s}$ (`Vanishing.Res = mulEDs⁻¹ ∘ resTo`) bridging $H^0(Z_s,(K_{Y_E}\otimes L_{2,E}\otimes L_E^{\otimes D})|_{Z_s})$ to the domain $H^0(Z_s, L_{2,E}|_{Z_s})$ of $\mathrm{ev}_0$, and omits naming $\Phi$ before line 190 writes `(E, A', \Phi, c)`.
     - Line 186 delegates `exists_basis_regular_sequence_of_common_zeros` without mentioning the prime-avoidance argument over the infinite field $E$ against the finite set of associated points (plus Cohen--Macaulayness on smooth $Y_E$), and should clarify the Koszul induction on the length of the regular sequence for `exists_lift_sections_zeroScheme_regularSequence_lineBundle`.
     - Line 182 should clarify that base change of `MulStable` (`complexify_statement`'s second component) is $\cO_E$-bilinearity from generators of $X.\mathrm{lattice}$ and $M_j$ (`MulStable.baseChange`).
     - Line 187 omits product bounds $q=1,\dots,T-a$ and $r=0,\dots,N-1$ in the `sym_a` formula.
- **Exact fix**:
  - Change $\delta\ge 1$ to $\delta\in\N$ in the statement and clarify $\mathcal{S}(X,\Lambda_0)$'s degree-$j$ embedding and inherited `(b_2, w_2, A_2)` construction from `R10`.
  - Fix `sym_a`'s codomain to $E^{\mathcal{M}_a(D)\times\{1,\dots,\delta\}}$; define $W_E := H^0(Y_E, K_{Y_E}\otimes L_{A,E}\otimes L_E^{\otimes T}) + \sum_{\abs{\alpha}=T-D}\mathrm{mul}_{A'}(s)^\alpha(V_{D,E})\subseteq V_{T,E}$ (justifying inclusion by `(X.baseChange E).MulStable` and `global_le`) and take $U_a\subseteq W_E$; explain the Koszul/adjunction residue in `res` and name $\Phi$; briefly state the prime-avoidance + Cohen--Macaulay step and Koszul induction; and add explicit product indices in `sym_a`.

---

### 5. `res:P9.S3.R10.L4` (`Lemma` — System axioms and arithmetic reduction for geometric data)
- **Verdict**: **major**
- **Lean evidence**: `PROOF-READ`: `HilbertSamuelLatticeSystemHyp.lean` (22--101), `MulBoundAtOfNotIsReal.lean` (13--86), `HermitianSystemSlopeBoundOfDeterminantSlopeInequ.lean` (14--89), `HSClaim.lean` (7--23).
- **Findings**:
  1. *(Statement DEVIATION / totality leak in (b), line 197)*: `claimS_to_hsClaimS` omits explicit positivity hypotheses $d>0$ and $\Lambda_0,\Lambda_D,\Lambda_T>0$, relying on Lean's `Real.log 0 = 0`, `Real.log (-x) = Real.log x`, and `x/0 = 0`; and it forward-references `\cref{res:P9.S3.R10}` with undefined terms `(with constant 26 and J=\log\Lambda_0)`.
  2. *(Proof MAJOR omitted argument in (a), line 203)*: Dismisses axiom `(iv)` (`Sys.Hyp.bound` = `MulBoundAt`) as following from "the tensor norm bound (applied to standard basis vectors)". In fact, hypothesis `(i)` of `R10` (`MulBound`) applies ONLY to single vectors in $X.\mathrm{lattice} \times M_j$, whereas `Sys.Hyp.bound` requires arbitrary complex vectors $u\in\C^N$ and $c\in\C^{\mathsf{m}}$. The Lean proof (`MulBoundAtOfNotIsReal.lean`) performs a genuine 3-step argument: (1) denominator clearing (`exists_smul_mem_span`) + norm homogeneity extends `MulBound` to all $a\in F^N, g\in V_j$; (2) substituting $g=\sum_i b_i f_i$ proves the complex-tensor inequality `cnrm` for $(\sigma(a),\sigma(b))\in\sigma(F)^N\times\sigma(F)^{\mathsf{m}}$; (3) because $F$ is **totally complex**, $\sigma(F)$ is dense in $\C$ (`denseRange_of_not_isReal`), so continuity of `cnrm` and $\norm{\cdot}_{\mathrm{fr}_\sigma}$ extends the inequality to all $(u,c)\in\C^N\times\C^{\mathsf{m}}$.
  3. *(Proof MINOR issues)*:
     - Overfull `\hbox` (`12.58pt`) at line 206--209 (`multline*`).
     - In (a), note $N\ge 1$ comes from base-point-freeness on the non-empty variety $Y$.
     - In (b) line 205, justify $\log 2 > \frac{1}{2}$ (`26\log 2 + 26\log n \ge \frac{3}{2}\log n + \frac{1}{2}`) for $c_{\mathrm{ht}}\le\log\rho$, and note $T\ge 2\implies \log T > 0$.
- **Exact fix**:
  - In (b), add explicit hypotheses $d>0$ and $\Lambda_0,\Lambda_D,\Lambda_T>0$, and display the target inequality explicitly (no forward reference to `\cref{res:P9.S3.R10}`).
  - In (a)'s proof, write out the 3-step `MulBoundAtOfNotIsReal` argument in full (density of $\sigma(F)\subseteq\C$ for totally complex $F$ and continuity).
  - In (b)'s proof, justify $\log 2 > \frac{1}{2}$ and split/wrap the `multline*` display at line 206--209 so there are zero overfull boxes $>10\mathrm{pt}$.

---

### 6. `res:P9.S3.R10` (`Theorem` — Geometric slope inequality for images of smooth projective varieties)
- **Verdict**: **major** (containing a **WRONG** statement)
- **Lean evidence**: `PROOF-READ`: `ArithmeticHilbertSamuelBound.lean` (19--21), `ExplicitArithmeticHilbertSamuelBound.lean` (23--48), `FormHeightEqHt.lean` (16--78), `FormEqOfCsq.lean` (23--71), `HasBoundedPolesGlobalData.lean` (109--465), `HermSysHypOneLeLambdaZero.lean` (253--272), `PointHeight.lean` (27--47), `IsHeightIffOfDegreeEq.lean` (118--209), `ExistsDataOfPositivity.lean` (36--55, 160--195).
- **Findings**:
  1. *(Statement WRONG)*:
     - **Unbound variable `k` on line 228**: `v\in\langle w_{\cdot,k}\rangle_{\cO_F}` instead of `v\in\langle w_{\cdot,0},\dots,w_{\cdot,n-1}\rangle_{\cO_F}`.
     - **Omitted hypothesis `ConjCompat A` (`Geo.conj`)**: $(A_\sigma)_{\sigma\colon F\hookrightarrow\C}$ must satisfy $\norm{\overline{z}}_{A_{\overline{\sigma}}}=\norm{z}_{A_\sigma}$ for all $\sigma\colon F\hookrightarrow\C$ and $z\in\C^N$ (`HermSys.ConjInvariant`, `ConjCompat`).
     - **Omitted "positive definite"** on line 222 for $(\norm{\cdot}_{j,\sigma})_\sigma$ (`HermFam.posDef`).
  2. *(Quoted / auxiliary-data alignment)*:
     - Lean's `Geo` also bundles an auxiliary generating datum $(b_2, w_2, A_2)$ for $L_2$ satisfying `alg_2, herm_2, conj_2`. Since $Y/F$ is smooth projective geometrically connected (hence non-empty) and $L_2$ is base-point-free, Serre finiteness (`finite_top`) gives $N_2:=\dim_F H^0(Y,L_2)\ge 1$, and choosing an $F$-basis $b_2$ of $H^0(Y,L_2)$ with $w_2=I_{N_2}$, $A_{2,\sigma}=I_{N_2}$ satisfies `alg_2, herm_2, conj_2` automatically. The proof of `R10` did not construct $(b_2,w_2,A_2)$ before invoking `R10.L2`--`L4`.
     - Of the 8 fields of `Quoted`, `geoBound_of_quoted'`'s cone uses `Quoted.nef` (`\cref{res:A.9.6}`), `Quoted.kv` (`\cref{res:A.9.3}`), and Chow-form properties (`\cref{res:A.9.5}`); `Quoted.l2`, `Quoted.gaga`, `Quoted.len`, `Quoted.chowInt`, `Quoted.chowCut` are either proved internally (`finite_top`, `ProperIntersectionLength_holds`) or unused. Stating `\cref{res:A.9.2,res:A.9.3,res:A.9.5,res:A.9.6}` in `R10` matches `Quoted` cleanly.
  3. *(Proof MINOR)*: Note $\Lambda_0,\Lambda_D,\Lambda_T\ge 1 > 0$ and $d>0$ (from `R08`) when applying `R10.L4`(b).
- **Exact fix**:
  - Fix $v\in\langle w_{\cdot,k}\rangle_{\cO_F}$ on line 228 to $v\in\langle w_{\cdot,0},\dots,w_{\cdot,n-1}\rangle_{\cO_F}$; add conjugation compatibility $\norm{\overline{z}}_{A_{\overline{\sigma}}}=\norm{z}_{A_\sigma}$ (`ConjCompat A`) to $(A_\sigma)_\sigma$ in line 220; add "positive definite" to line 222.
  - In the proof of `R10`, explicitly construct $(b_2,w_2,A_2)$ on $L_2$ from base-point-freeness and Serre finiteness before invoking `R10.L3` and `R10.L4`, note $d>0$ and $\Lambda_0,\Lambda_D,\Lambda_T\ge 1>0$ for `R10.L4`(b), and note in `.evidence.md` the exact `Quoted` projections vs internal proofs.
