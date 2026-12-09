# Evidence report for `P9_S2_d` (`P9.S2.R15`, `P9.S2.R16`, `P9.S2.R17`, `P9.S2.R18`, `P9.S2.R19`, `P9.S2.R20`)

Compiled output: `E:/Riemann Hypothesis/paper/tex/build/P9_S2_d/main.pdf` — **23 pages** (planned `est_pages`: 5.0 + 4.0 + 1.5 + 3.0 + 6.0 + 0.7 = 20.2 pp; threshold < 32 pp), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 0pt). (82 undefined cross-references across 26 unique external labels `res:A.3.1`, `res:A.9.2`, `res:A.9.6`, `res:P9.S1.R01`, `res:P9.S1.R02`, `res:P9.S1.R02.L1`, `res:P9.S1.R03`, `res:P9.S1.R04`, `res:P9.S1.R05`, `res:P9.S1.R05.L1`, `res:P9.S1.R12`, `res:P9.S1.R14`, `res:P9.S1.R15`, `res:P9.S1.R16`, `res:P9.S1.R18`, `res:P9.S1.R21`, `res:P9.S1.R22`, `res:P9.S1.R23`, `res:P9.S2.R01`, `res:P9.S2.R09`, `res:P9.S2.R10`, `res:P9.S2.R11`, `res:P9.S2.R12`, `res:P9.S2.R13`, `res:P9.S2.R13.L3`, `res:P9.S2.R14` are expected for units in other section files.)

---

## 1. Units covered (in file order)

1. `P9.S2.R15` — *Lower bound for ample bundles along multiples* (theorem), preceded by helper lemmas `P9.S2.R15.L1` (extension of squared section norms) and `P9.S2.R15.L2` (graph block datum and top self-intersection).
2. `P9.S2.R16` — *Lower bound for nef and big bundles* (theorem), preceded by helper lemma `P9.S2.R16.L1` (perturbation by a Kodaira section).
3. `P9.S2.R17` — *Points of bounded height are Zariski dense; the volume of twists is $O((q+1)\deg)$* (proposition, parts (a)--(b), `\Origin{R}`), preceded by helper lemma `P9.S2.R17.L1` (non-negativity on curves avoiding the zero locus of a small section).
4. `P9.S2.R18` — *The degenerate case and the lower bound in dimension $\ge2$* (theorem).
5. `P9.S2.R19` — *The curve case $D=0$* (proposition), preceded by helper lemmas `P9.S2.R19.L1` (multiplicativity of generalised indices), `P9.S2.R19.L2` (vertical divisor multiplicities and the chart index on an arithmetic curve), and `P9.S2.R19.L3` (lattice-point lower bound on an arithmetic curve).
6. `P9.S2.R20` — *Moriwaki-type bigness; refinement to the normalised lattice* (theorem, parts (a)--(b)).

---

## 2. Lean declarations read

### PROOF-READ (full statement and proof body read; partial line ranges noted where truncated)
- **Unit `P9.S2.R15`**: `GroundTheory.Heights₂.Heights.Targets.AmpleCountAlongMultiples.proofAmple`, `Targets.LiftCountAlongMultiples.proof`, `Targets.LiftBlockDatum.proof`, `Targets.LiftGraphPoints.proof`, `Targets.LiftGraphMetric.proof`, `Targets.LiftGraphFactor.proof`, `HilbertSamuel.SectionNormSqExtension.proof`, `HilbertSamuel.SectionNormSqExtension.secNormAt_eq`, `HilbertSamuel.SectionNormSqExtension.norm_eval_rep`, `HilbertSamuel.PowerBlockTop.proof`, `HilbertSamuel.AddBlockIsometric.proof`, `HilbertSamuel.ResVolume.proof`, `Targets.LiftBlockGraph.isArithVar_addBlock`, `Targets.LiftBlockSections.secM_le_chartLat`, `Targets.LiftBlockSections.isSmallH_of_lift`, `HilbertSamuel.ArithmeticVolumeResolution.error_isLittleO`.
- **Unit `P9.S2.R16`**: `GroundTheory.Heights₂.Heights.HilbertSamuel.G2.proof`, `Targets.NefBigCountAlongMultiples.proof`, `Targets.NefBigCountAlongMultiples.along_of_shift`, `Targets.AmpleCountAlongMultiples.statementB`, `HilbertSamuel.SectionProduct.proof`, `Targets.NefCountAlongMultiples.count_shift_le`, `Targets.NefCountAlongMultiples.le_arithmeticVolume_of_alongMultiples`, `Targets.NefCountAlongMultiples.num_bound`, `HilbertSamuel.PerturbSemipos.proof`, `HilbertSamuel.NefAmpleGeneric.proof`, `HilbertSamuel.NefAmpleFibre.proof`, `HilbertSamuel.ZCombLimit.proof` (lines 195--224).
- **Unit `P9.S2.R17`**: `PositivityTheory.Pf1.MbRank.ShiftVolumeBound.of_ais`, `PositivityTheory.MbAis.DenseCurves.main`, `GroundTheory.Heights₂.Heights.denseBoundedHeight`, `HeightsSet.HeightComparison.proof`, `HilbertSamuel.ShiftSectionSeparation.proof`, `HilbertSamuel.SmallSectionPointHeight.full`, `HilbertSamuel.SmallSectionPointHeight.proof`, `HilbertSamuel.SectionOrderAtPoint.proof`, `HilbertSamuel.SectionOrderAtPoint.locLen_le_of_rel`, `HilbertSamuel.SmallSectionPointHeight.vertR_le`, `HilbertSamuel.SeparatedSmallCount.proof`, `PositivityTheory.Pf1.MbRank.ShiftSectionsRankB.of_degreeGeneric`, `PositivityTheory.Pf1.MbRank.ShiftVolumeBound.of_upper`.
- **Unit `P9.S2.R18`**: `GroundTheory.Heights₂.Heights.HilbertSamuel.ArithmeticVolumeBig.proof`, `HilbertSamuel.ArithmeticVolumeDegreeZero.proof`, `HilbertSamuel.ArithmeticVolumeDegreeZero.coeff_le_of_eval_le_mul`, `HilbertSamuel.ArithmeticVolumeDegreeZero.arithmeticVolume_nonneg`, `HilbertSamuel.ShiftNefBig.proof`, `HilbertSamuel.ShiftIntersectionPolynomial.proof`, `HilbertSamuel.ShiftDegreePolynomial.proof`.
- **Unit `P9.S2.R19`**: `GroundTheory.Heights₂.Heights.Targets.MoriwakiBigCurve.proof`, `Targets.CurveCountLower.proof`, `Targets.CurveBoxCount.proof`, `Targets.CurveBoxSmall.proof`, `Targets.CurveBoxLattice.proof`, `Targets.CurveEmbedOrbit.proof`, `Targets.CurveDegreeVert.proof`, `Targets.CurveVertIndex.proof`, `Targets.CurveIndexLinear.proof`, `Targets.CurveIndexLinear.add`, `Targets.CurveClosedPointChart.proof`, `ClosedPointChart.proof`, `Targets.CurveVertPointLength.proof`, `Targets.InvertibleIndexMul.proof`, `Targets.LocallyPrincipalCoprimeField.proof` (lines 10--39), `Targets.InvertibleProductRep.proof` (lines 35--64), `Targets.LocalGenFamily.proof` (lines 7--36), `Targets.CurveRingFinite.proof`, `Targets.CurveFieldNumber.proof`, `Inter.RegularityFunctionFieldNumber.proof` (lines 148--177), `Targets.ChartLatFull.proof`, `Targets.CurveSectionQuotFinite.proof`, `Targets.CurveVertPointChart.proof`, `Targets.CurveVertPointMultChart.proof`, `Targets.CurveSectionQuotLocal.proof`, `Targets.CurveVertPointInj.proof`, `Targets.CurveVertPointSurj.proof` (lines 18--49), `Targets.CurveVertPointResidue.proof` (lines 124--323), `Targets.CurveVertPointNagata.proof` (lines 91--210), `Targets.NumberFieldBoxCount.proof_closed`, `Targets.MixedBoxCount.proof` (lines 46--75), `Targets.LatticeCountVolume.proof`, `Inter.regularityPointsSum_holds.proof` (lines 25--54), `HilbertSamuel.LiftBirationalAmple.chartLat_form`.
- **Unit `P9.S2.R20`**: `PositivityTheory.Pf1.HilbertSamuelMoriwaki.moriwakiBig_outright`, `PositivityTheory.Pf1.HilbertSamuelMoriwaki.moriwakiBig_of_classicalTheorems`, `GroundTheory.Heights₂.Heights.Targets.MoriwakiBig.of_found`, `GroundTheory.Heights₂.Heights.ForSecondHalf.BigLineBundleMoriwaki.of_moriwakiBig`, `HilbertSamuel.ArithmeticVolumeBig.of_moriwakiBig_only`, `HilbertSamuel.ArithmeticVolumeBig.arithmeticVolumeBig_smoothFibre`, `GlobalTheory.T.big_line_implies_height_positivity`, `GlobalTheory.CompanionTheory.Ar.Small.selfIntersection_le_volNm_of_moriwakiBig`, `GroundTheory.Heights₂.Heights.HilbertSamuel.NefOnGenericOfSemipos.proof`, `HilbertSamuel.chartLat_le_chartLatNm`, `HilbertSamuel.smallSectionCount_mono_lattice`.

### STATEMENT-READ (definitions, statements, and signatures read)
- `GroundTheory.Heights₂.Heights.HilbertSamuel.{SectionNormSqExtension.Statement, SectionNormSqExtension.Sf, secNormAt, G2.Statement, SectionProduct.full, G6.StatementB, SmallSectionPointHeight.Statement, ShiftVolumeBound.Statement, ArithmeticVolumeBig.Statement, ArithmeticVolumeDegreeZero.Statement, ShiftIntersectionPolynomial.full, ShiftDegreePolynomial.full}`.
- `GroundTheory.Heights₂.Heights.Targets.{AmpleCountAlongMultiples.StatementAmple, LiftCountAlongMultiples.Statement, LiftBlockDatum.Statement, LiftGraphFactor.fsLineZ, NefBigCountAlongMultiples.Statement, MoriwakiBigCurve.Statement, CurveCountLower.Statement, CurveIndexLinear.Statement, CurveVertIndex.Statement}`.
- `GroundTheory.Heights₂.Heights.IndefiniteRowSideFullHecke.HeightsSet.DenseBoundedHeight.Statement`.
- `ReciprocityTheory.ChartRestriction.G.ArakelovGeometry.{MoriwakiBigStatement, MoriwakiHSStatement}` (`MoriwakiHSStatement` verified outside-cone and omitted).
- `ReciprocityTheory.ChartRestriction.G.Geo.{SmoothGenericFibreM, ArithmeticVolumeLowerBound, BirationalPullbackPushforwardFormula, ArithmeticHilbertSamuelLowerBound}` (`ArithmeticHilbertSamuelLowerBound` verified outside-cone and omitted).

---

## 3. Sketch vs Lean disagreements, origin/mode adjustments, and extra dependencies

1. **`P9.S2.R20` origin adjustment (`Origin R` $\to$ `Origin F`) and outside-cone roots**:
   - The blueprint tagged `P9.S2.R20` as `[Origin R | Mode reduce]` with `deps` including `A.9.6`. However, both `P9.S2.R18` (`ArithmeticVolumeBig`) and `P9.S2.R19` (`MoriwakiBigCurve`) are already proved in full in this chunk (`\Origin{F}`), and `MoriwakiBig.of_found` + `selfIntersection_le_volNm_of_moriwakiBig` prove both parts of `P9.S2.R20` directly from `P9.S2.R18`, `P9.S2.R19`, `P9.S1.R12`, and `P9.S2.R13` without invoking `A.9.6`. Following rule W4, we give the direct formal proof and mark `P9.S2.R20` as `\Origin{F}`.
   - As instructed by the blueprint note, `ReciprocityTheory.ChartRestriction.G.ArakelovGeometry.MoriwakiHSStatement` and `ReciprocityTheory.ChartRestriction.G.Geo.ArithmeticHilbertSamuelLowerBound` are outside the cone of `riemannHypothesis` and are neither stated nor included in `\Lean{...}`.
   - In `P9.S2.R20`, Lean's `MoriwakiBigStatement` includes `NefOnGeneric` ($\int_{W(\C)} c_1(\bar A)\ge 0$ for every $2$-dimensional arithmetic subvariety $W\subseteq X$) as a hypothesis; for all $D\ge 0$, `NefOnGenericOfSemipos.proof` derives it from `IsSemipositiveRel` (via `P9.S1.R12`~(c), vacuously when $D=0$), so `BirationalPullbackPushforwardFormula` omits `NefOnGeneric`. (An error in the initial draft misstating `NefOnGeneric` on $1$-dimensional arithmetic curves was corrected in the review repair.)

2. **`P9.S2.R17` hypotheses and origin**:
   - `DenseBoundedHeight.Statement` (`P9.S2.R17`\,(a)) holds for any arithmetic variety $X=V(\fp)$ of dimension $D+1$ ($D\ge 0$), without requiring a generic point $y$ or $D\ge 1$; `y` birational and $D\ge 1$ enter only in part~(b) (`ShiftVolumeBound.Statement`). Part~(a) is presented as `\Origin{R}` citing \cref{res:A.9.6} (with pointers to the Lean construction `denseBoundedHeight` and `DenseCurves.main`), while part~(b) is proved in full following `ShiftVolumeBound.of_ais`.

3. **`P9.S2.R19` hypotheses**:
   - `MoriwakiBigCurve.Statement` carries `IsSemipositiveRel`, `NefOnFibres`, and `NefOnGeneric` in its signature, whereas `MoriwakiBigCurve.proof` only uses smoothness (`hS.1`) and conjugation-invariance (`hC`) via `CurveCountLower.Statement`. Our statement of `P9.S2.R19` states the sharper hypotheses actually used (`smooth conjugation-invariant`) and notes the specialisation to semipositive fibre-nef generically nef bundles.

4. **Extra dependencies used in proofs (beyond the `deps` field in `results_part9.jsonl`)**:
   - `P9.S2.R15` uses `P9.S1.R01`, `P9.S1.R02`, `P9.S1.R02.L1`, `P9.S1.R14`, `P9.S1.R21`, `P9.S1.R22`, `P9.S2.R01` (via `L1` and `L2`).
   - `P9.S2.R16` uses `P9.S1.R12`, `P9.S1.R16`, `P9.S1.R21`, `P9.S1.R02`.
   - `P9.S2.R17` uses `P9.S1.R01`, `P9.S1.R02`, `P9.S1.R21`, `P9.S2.R10`, `P9.S2.R13` (`P9.S2.R13.L3`), `A.9.2`.
   - `P9.S2.R18` uses `P9.S1.R12`, `P9.S1.R16`, `P9.S1.R21`.
   - `P9.S2.R19` uses `P9.S1.R15`, `P9.S1.R21`, `P9.S2.R13`, `P9.S2.R14`\,(e), `A.3.1`.
   - `P9.S2.R20` uses `P9.S1.R12`, `P9.S2.R13`.

---

## 4. STATEMENT PASS (unfolding of Lean predicates)

Every Lean predicate and structure in `lean_roots` of `P9.S2.R15`--`R20` has been unfolded into earlier paper notions and standard mathematics; no Lean identifiers appear in any printed mathematical statement:
- `KH.AmpleV` (`P9.S2.R15`, `P9.S2.R16`): unfolded via \cref{res:P9.S2.R10} (global generation on standard affine charts after a positive multiple together with eventual Čech $H^1$-vanishing).
- `KH.GeneratesOn` (`P9.S2.R15.L1`, `P9.S2.R15.L2`): unfolded explicitly as generating the unit ideal of each chart ring $\Z[y_{k,i}/y_{k,c_k}]$.
- `secNormAt` (`P9.S2.R15.L1`, `P9.S2.R15.L2`): unfolded as $\inf\{c\ge0 : \abs{g(x)}\le c\abs{h(x)}h_A(x)^m\text{ whenever }g(y)=v_j h(y)\text{ with }\deg g=\deg h+ma\}$.
- `IsNefBigDatum` (`P9.S2.R16.L1`, `P9.S2.R16`): unfolded to smooth, conjugation-invariant, semipositive relative to $\fp_0\subseteq\fp_y$, fibre-nef, and $\deg_a(X_{\Q})>0$.
- `IsZariskiDense` and `height` on arithmetic curves (`P9.S2.R17`): unfolded as every multihomogeneous $f\in\Z[x]\setminus\fp$ satisfying $f\notin W$ for some $W\in\mathcal F$, and $h_{\bar H}(W)=I(W;\bar H)/\deg_{\C}(W)$.
- `NefOnGeneric` (`P9.S2.R19`, `P9.S2.R20`): unfolded as $\int_{W(\C)} c_1(\bar A)\ge0$ for every $2$-dimensional arithmetic subvariety $W\subseteq X$.
- `chartLat`, `chartLatNm`, `arVolP`, `IsSmallH`, `IsBoundedH` (`P9.S1.R05`--`P9.S2.R20`): unfolded via \cref{res:P9.S1.R05} (with $\widehat{\mathrm{vol}}(\bar A;\Gamma):=\widehat{\mathrm{vol}}_1(\bar A;\Gamma)$ and explicit smallness levels).
- `HermLine.zcomb` (`P9.S2.R16`--`R18`): unfolded as $\bar A^{\otimes q}\otimes \bar H_{\mathrm{FS}}^{\otimes p}$ (`HermLine.constShift` as $\bar N\otimes(0,e^{-C})$).

---

## 5. DELEGATED TO THE FORMALIZATION (`\LeanRef`)

Every `\LeanRef` pointer in [P9_S2_d.tex](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P9_S2_d.tex) (55 unique declarations) was verified by reading `sig` and/or full `src`, and corresponds solely to routine algebraic bookkeeping, definition unfolding, or standard estimates:

| Declaration | Evidence | Why routine |
|---|---|---|
| `GroundTheory.Heights₂.Heights.HilbertSamuel.SectionNormSqExtension.secNormAt_eq` | PROOF-READ | Pointwise section norm equals modulus of rational chart value on $X(\C)^{\mathrm{cone}}$. |
| `GroundTheory.Heights₂.Heights.HilbertSamuel.SectionNormSqExtension.norm_eval_rep` | PROOF-READ | Universal evaluation identity $\abs{G}=\norm{s}_{\bar A^{\otimes m}}\abs{H}h_A^m$ on $X(\C)^{\mathrm{cone}}$ (even where $H=0$). |
| `GroundTheory.Heights₂.Heights.Targets.LiftBlockGraph.isArithVar_addBlock` | PROOF-READ | Verification of relevance and Krull dimension for $\tilde X=V(\fp_{\tilde y})$ sharing function field $\Omega$. |
| `GroundTheory.Heights₂.Heights.HilbertSamuel.ResVolume.proof` | PROOF-READ | Smooth positive volume form exists on any non-empty compact complex manifold $R$. |
| `GroundTheory.Heights₂.Heights.HilbertSamuel.AddBlockIsometric.proof` | PROOF-READ | Ratio of local coordinates gives an isometric rational isomorphism $\tilde A\simeq\pi^*\bar N^{\otimes m_0}$. |
| `GroundTheory.Heights₂.Heights.HilbertSamuel.ArithmeticVolumeResolution.error_isLittleO` | PROOF-READ | Standard asymptotic $O(n^D\log n)=o(n^{D+1})$. |
| `GroundTheory.Heights₂.Heights.Targets.LiftBlockSections.secM_le_chartLat` | PROOF-READ | Monomial products of generators in $\Gamma_1(y,ba)$ lie in $\Gamma_{bn}(y,a)$. |
| `GroundTheory.Heights₂.Heights.Targets.LiftBlockSections.isSmallH_of_lift` | PROOF-READ | Direct chart-clearing inequality transferring smallness from $\tilde A^{\otimes n}$ to $\bar N^{\otimes bn}$. |
| `GroundTheory.Heights₂.Heights.HilbertSamuel.PerturbSemipos.proof` | PROOF-READ | Non-negative linear combination of semipositive metrics with Fubini--Study remains semipositive. |
| `GroundTheory.Heights₂.Heights.HilbertSamuel.SectionProduct.proof` | PROOF-READ | Degree addition and multiplicativity of $c$-boundedness under section products. |
| `GroundTheory.Heights₂.Heights.Targets.NefCountAlongMultiples.count_shift_le` | PROOF-READ | Injection $s\mapsto s\,e^{bj}$ carries $e^{-bjC}$-bounded sections to small sections. |
| `GroundTheory.Heights₂.Heights.Targets.NefCountAlongMultiples.le_arithmeticVolume_of_alongMultiples` | PROOF-READ | Subsequence $\limsup$ lower bound for bounded-above sequences. |
| `GroundTheory.Heights₂.Heights.HilbertSamuel.SectionOrderAtPoint.proof` | PROOF-READ | Clearing denominators in an integral relation over $\Z[y_p/y_{k,c'_k}]$ to compare multiplicities. |
| `GroundTheory.Heights₂.Heights.HilbertSamuel.SectionOrderAtPoint.locLen_le_of_rel` | PROOF-READ | Local-ring length inequality from $(uA_0)^n\in\sum_{j<n}R'_j(uA_0)^j B_0^{n-j}$. |
| `GroundTheory.Heights₂.Heights.HilbertSamuel.SmallSectionPointHeight.vertR_le` | PROOF-READ | Non-negativity of vertical degree and $\log\operatorname{char}(V)$ gives vertical inequality from $m_V(H)\le m_V(G)$. |
| `GroundTheory.Heights₂.Heights.denseBoundedHeight` | PROOF-READ | Specialising Noether-normalisation coordinates to roots of unity yields Zariski-dense bounded-height points. |
| `PositivityTheory.MbAis.DenseCurves.main` | PROOF-READ | Passing from algebraic points to Galois-orbit curves and comparing $\bar H$ with the standard metric. |
| `GroundTheory.Heights₂.Heights.IndefiniteRowSideFullHecke.HeightsSet.HeightComparison.proof` | PROOF-READ | Bounding $\abs{h_{\bar A}(W)}\le k_1 h_{\bar H}(W)+C_1$ via multidegree domination by $\bar H^{\otimes m}$. |
| `GroundTheory.Heights₂.Heights.HilbertSamuel.ShiftSectionSeparation.proof` | PROOF-READ | Contradiction from $I(W;\bar B)\ge0$ on a Zariski-dense curve family for $c<e^{-C_2 n(q+1)}$. |
| `GroundTheory.Heights₂.Heights.HilbertSamuel.SeparatedSmallCount.proof` | PROOF-READ | Embedding $\Gamma_n(y,qa+\mathbf 1)$ into $\ell^\infty$ and invoking \cref{res:P9.S2.R13.L3}. |
| `PositivityTheory.Pf1.MbRank.ShiftSectionsRankB.of_degreeGeneric` | PROOF-READ | Comparing $\rk_\Z\Gamma_n$ with $\dim_\Q\Gamma^\Q_n$ via Snapper--Kleiman asymptotics. |
| `PositivityTheory.Pf1.MbRank.ShiftVolumeBound.of_upper` | PROOF-READ | Dividing the $\ell^\infty$-packing rank bound by $n^{D+1}/(D+1)!$ and passing to $\limsup$. |
| `GroundTheory.Heights₂.Heights.HilbertSamuel.ArithmeticVolumeDegreeZero.arithmeticVolume_nonneg` | PROOF-READ | Non-negativity of $\log\#$ (with $0\in\Gamma_\tau$ small) gives $\widehat{\mathrm{vol}}\ge0$. |
| `GroundTheory.Heights₂.Heights.HilbertSamuel.ShiftNefBig.proof` | PROOF-READ | $\bar A^{\otimes q}\otimes\bar H_{\mathrm{FS}}$ inherits relative semipositivity, fibre-nefness, and bigness. |
| `GroundTheory.Heights₂.Heights.HilbertSamuel.ShiftIntersectionPolynomial.proof` | PROOF-READ | Multilinear expansion of $I(X;(\bar A^{\otimes q}\otimes\bar H_{\mathrm{FS}})^{D+1})$ as a polynomial in $q$. |
| `GroundTheory.Heights₂.Heights.HilbertSamuel.ShiftDegreePolynomial.proof` | PROOF-READ | Multilinear expansion of $\deg_{qa+\mathbf 1}(X_{\Q})$ as a polynomial in $q$. |
| `GroundTheory.Heights₂.Heights.HilbertSamuel.ArithmeticVolumeDegreeZero.coeff_le_of_eval_le_mul` | PROOF-READ | Polynomial leading-coefficient comparison from $p(q)\le C(q+1)r(q)$ for $q\ge1$. |
| `GroundTheory.Heights₂.Heights.Targets.CurveFieldNumber.proof` | PROOF-READ | Function field $\Omega$ of a horizontal curve has transcendence degree $0$ and is finitely generated over $\Q$. |
| `GroundTheory.Heights₂.Heights.Inter.RegularityFunctionFieldNumber.proof` | PROOF-READ (148--177) | Finite generation and field structure of the function field of a 1-dimensional horizontal prime. |
| `GroundTheory.Heights₂.Heights.Targets.CurveRingFinite.proof` | PROOF-READ | Elements of $B=\bigcap_c\Z[y_p/y_{k,c_k}]$ are integral over $\Z$ in $\Omega$, so $B$ is finite over $\Z$. |
| `GroundTheory.Heights₂.Heights.Targets.CurveClosedPointChart.proof` | PROOF-READ | Reduction from multiprojective curve to single-block Segre model for chart-ratio containment in $B_{\mathfrak m}$. |
| `GroundTheory.Heights₂.Heights.ClosedPointChart.proof` | PROOF-READ | Valuation ring maximising valuation among $y_t$ with global unit section gives $y_u/y_t\in B_{\mathfrak m}$. |
| `GroundTheory.Heights₂.Heights.Targets.ChartLatFull.proof` | PROOF-READ | Clearing denominators across finitely many charts gives full rank of $\Gamma_\tau(y,a)$ in $\Omega$. |
| `GroundTheory.Heights₂.Heights.Targets.CurveIndexLinear.add` | PROOF-READ | Local generation $M_{a,\mathfrak m}=g_a(c')B_{\mathfrak m}$ from chart ratios in $B_{\mathfrak m}$. |
| `GroundTheory.Heights₂.Heights.Targets.InvertibleIndexMul.proof` | PROOF-READ | Coprime-ideal CRT presentation and relative-index multiplicativity $[P:B]=[M:B][N:B]$. |
| `GroundTheory.Heights₂.Heights.HilbertSamuel.LiftBirationalAmple.chartLat_form` | PROOF-READ | Evaluating a multihomogeneous form of degree $d$ at $y$ lies in $\Gamma_1(y,d)$. |
| `GroundTheory.Heights₂.Heights.Targets.CurveSectionQuotFinite.proof` | PROOF-READ | Quotient $\Gamma_1(y,d)/s(y)B$ is finitely generated and torsion, hence finite. |
| `GroundTheory.Heights₂.Heights.Targets.CurveVertPointResidue.proof` | PROOF-READ (124--323) | Surjection $\Theta\colon B\twoheadrightarrow \Z[x]/(W+(x_{k,c_k}-1)_k)$ with kernel $\mathfrak m_W$. |
| `GroundTheory.Heights₂.Heights.Targets.CurveVertPointChart.proof` | PROOF-READ | Equivalence $g\in W\iff b g(y)=a\,\mathfrak m_c^e(y)$ with $a\in\mathfrak m_W, b\notin\mathfrak m_W$. |
| `GroundTheory.Heights₂.Heights.Targets.CurveVertPointInj.proof` | PROOF-READ | Recovering $W$ from $\mathfrak m_W$ across charts gives injectivity of $W\mapsto\mathfrak m_W$. |
| `GroundTheory.Heights₂.Heights.Targets.CurveVertPointSurj.proof` | PROOF-READ (18--49) | Kernel of $x_{k,i}\mapsto \overline{y_{k,i}/y_{k,c_k}}\in B_{\mathfrak m}/\mathfrak m B_{\mathfrak m}$ recovers $W$ with $\mathfrak m_W=\mathfrak m$. |
| `GroundTheory.Heights₂.Heights.Targets.CurveSectionQuotLocal.proof` | PROOF-READ | Localised quotient isomorphism $(B/aB)_{\mathfrak m_W}\xrightarrow{\sim} Q_{\mathfrak m_W}$. |
| `GroundTheory.Heights₂.Heights.Targets.CurveVertPointNagata.proof` | PROOF-READ (91--210) | Surjection $\Z[x]_W\twoheadrightarrow B_{\mathfrak m_W}[T_k]_{(\mathfrak m_W)}$ with kernel $\fp_y\Z[x]_W$. |
| `GroundTheory.Heights₂.Heights.Targets.CurveVertPointMultChart.proof` | PROOF-READ | Flat base change equating $m_W(s)$ with $\len_{B_{\mathfrak m_W}}(B/aB)_{\mathfrak m_W}$. |
| `GroundTheory.Heights₂.Heights.Inter.regularityPointsSum_holds.proof` | PROOF-READ (25--54) | Selecting one representative per $(\C^\times)^K$-orbit on $W(\C)^{\mathrm{cone}}$ for integration. |
| `GroundTheory.Heights₂.Heights.Targets.CurveEmbedOrbit.proof` | PROOF-READ | Bijection between complex orbit representatives $R$ and embeddings $\Hom(\Omega,\C)$. |
| `GroundTheory.Heights₂.Heights.Targets.CurveDegreeVert.proof` | PROOF-READ | Expressing $I(X;\bar A)=I(X;\bar A\otimes\bar B)-I(X;\bar B)$ via $\operatorname{vert}$ and chart radii. |
| `GroundTheory.Heights₂.Heights.Targets.CurveBoxSmall.proof` | PROOF-READ | Equivalence between smallness of $s$ and box bounds $\abs{\sigma(s/u_\tau(c,a))}\le r(\sigma(y))^\tau$. |
| `GroundTheory.Heights₂.Heights.Targets.LatticeCountVolume.proof` | PROOF-READ | Fundamental-domain covering inequality for discrete lattices in Minkowski space. |
| `GroundTheory.Heights₂.Heights.Targets.MixedBoxCount.proof` | PROOF-READ (46--75) | Applying `LatticeCountVolume` to the symmetric box $\{\abs{\sigma(x)}\le r(\sigma(y))^\tau\}$. |
| `GroundTheory.Heights₂.Heights.HilbertSamuel.NefOnGenericOfSemipos.proof` | PROOF-READ | Relative semipositivity implies generic-fibre nefness by \cref{res:P9.S1.R12}. |
| `GroundTheory.Heights₂.Heights.ForSecondHalf.BigLineBundleMoriwaki.of_moriwakiBig` | PROOF-READ | Specialises `MoriwakiBigStatement` to $\fp_0=\fp_y$ and eliminates `NefOnGeneric` via `NefOnGenericOfSemipos.proof`. |
| `ReciprocityTheory.ChartRestriction.G.Geo.ArithmeticVolumeLowerBound` | STATEMENT-READ | Specialisation of `P9.S2.R20`\,(a) to $D\ge1$, $\fp_0=\fp_y$, and smooth standard affine charts over $\Q$. |
| `GroundTheory.Heights₂.Heights.HilbertSamuel.chartLat_le_chartLatNm` | PROOF-READ | Every element of a chart ring is integral over it, so $\Gamma_\tau\subseteq\Gamma^\nu_\tau$. |
| `GroundTheory.Heights₂.Heights.HilbertSamuel.smallSectionCount_mono_lattice` | PROOF-READ | Monotonicity of finite small-section counts under subgroup inclusion $\Lambda\subseteq\Lambda'$. |

---

## 6. Ledger entries

None. Every real mathematical argument across `P9.S2.R15`--`R20` (apart from `P9.S2.R17`\,(a), which is `\Origin{R}` citing \cref{res:A.9.6} while also recording the self-contained Lean pointers) has been reconstructed in [P9_S2_d.tex](file:///E:/Riemann%20Hypothesis/paper/tex/sections/P9_S2_d.tex).

---

## REVIEW RESPONSES

All issues raised in [P9_S2_d.review.md](file:///E:/Riemann%20Hypothesis/paper/tex/reviews/P9_S2_d.review.md) have been repaired in place:

1. **Chunk notation & section-smallness/volume conventions:** Added a chunk notation paragraph defining $\mathbf 1$, $\bar H_{\mathrm{FS}}$, $\hat A^{D+1}$, and $\widehat{\mathrm{vol}}(\bar A;\Gamma):=\widehat{\mathrm{vol}}_1(\bar A;\Gamma)$; updated all statements (`P9.S2.R16`, `R17`, `R18`, `R19`, `R20`) to write $\widehat{\mathrm{vol}}_1$ explicitly and all smallness/boundedness occurrences (`R15`, `R16.L1`, `R16`, `R17.L1`, `R17`, `R19.L3`, `R19`, `R20`) to include their level $\tau$ (per \cref{res:P9.S1.R05}), plus explicit quantifiers over $I$.
2. **`P9.S2.R20` & `P9.S2.R19` (`NefOnGeneric` blocker fix):** Replaced the erroneous claim that `NefOnGeneric` means $I(W;\bar A)\ge0$ on arithmetic curves (and holds automatically for $D\ge1$ by \cref{res:P9.S1.R12}) with the exact Lean notion ($\int_{W(\C)}c_1(\bar A)\ge0$ for every $2$-dimensional arithmetic subvariety $W\subseteq X$, which follows from relative semipositivity by \cref{res:P9.S1.R12}~(c) for all $D\ge0$ and is vacuous when $D=0$). Added a note on the smooth-generic-fibre specialisation (`ArithmeticVolumeLowerBound` via `BigLineBundleMoriwaki.of_moriwakiBig`) and removed bare Lean names from `P9.S2.R19` and `P9.S2.R20` prose.
3. **`P9.S2.R15.L1`, `P9.S2.R15.L2`, `P9.S2.R15`:** Resolved the 3-way $c$ clash and $p$ generator/pair clash in `R15.L1`; replaced $\mathcal L$ by $\mathrm{Levi}$ (\cref{res:P9.S1.R02}~(c)); added missing `g,h\in\Z[x]` and $x\in U$, allowed $m\in\N$, replaced the flawed $\mathfrak m_c(x)=0$ case split in `R15.L1`\,(ii) with the uniform `norm_eval_rep`/`secNormAt_eq` identity, fixed the subscript typo $\mathfrak m_c^{d_{c_0}}\to\mathfrak m_c^{d_c}$, and fixed $\lambda\ne0$; repaired `R15.L2`\,(iii) to include boundary ideal $J\not\subseteq\fp_{\tilde y}$, probability normalisation of $dV$, the 7-tuple datum, and `"unit ideal (1)"` instead of `"trivial ideal"`; supplied exact definitions of $G_{c,i},e_{c,i},\delta_{c,i},U_i,\varepsilon_i,D_t$ in `R15.L2`\,(iv); clarified monomial variables and $\norm{v_j}>0$ in `R15`.
4. **`P9.S2.R16.L1`, `P9.S2.R16`:** Defined $\bar N_{q,p}$ before (i) for all $p,q\ge1$ matching `G2.Statement` with $n\in\N$; replaced bracket-exponent notation and `\deg N'` with $a(\bar N')$; fixed $q-k_0 p\ge1$; fixed `e^{pj}` $\to$ `e^{bj}` in this evidence table.
5. **`P9.S2.R17.L1`, `P9.S2.R17`, `P9.S2.R18`:** Replaced wrong $\deg(W_\Q)$ by $\deg_\C(W)$ and $W\subset X$ by $W\subseteq X$ (allowing $W=X$ at $D=0$); replaced undefined $\deg_0(V)$ by $\deg_\emptyset(V)$; added local-unit cancellation note in `R17.L1`; clarified direct Lean construction in `R17`\,(a), Step~3 rank limit `\LeanRef{...ShiftSectionsRankB.of_degreeGeneric}` placement, and $C=(C_2+1)(D+1)$ vs $2(C_2+1)(D+1)$; cited \cref{res:P9.S2.R10}~(c),(d) alongside \cref{res:P9.S1.R12}~(c) for $\deg_a(X_\Q)\ge0$ in `R18`.
6. **`P9.S2.R19.L1`--`R19.L3`:** Fixed undefined $y_p$ and renamed valuation subring $W\to V$ in `R19.L1`; supplied the finite-place proof of $B\subseteq\cO_\Omega$ and replaced the false `y_{k,c'_k}/y_{k,c''_k}\in B_{\mathfrak m}` assertion in `R19.L1`\,(ii) with the actual `local_gen` chart-clearing argument; fixed $B_{\mathfrak m}\to B_{\mathfrak m_W}$ and supplied the `CurveVertPointChart` step in `R19.L2`; replaced $\deg_0$ by $\deg_\emptyset$ and $\mathrm{divSupp}_{\fp_y}$ by $\operatorname{divSupp}(\fp_y,s)$; added $t_{k,c_k}\ne0$ on $X(\C)^{\mathrm{cone}}$ and $[\Lambda'_\tau:B]_{\mathrm{gen}}$ in `R19.L3`; added `CurveIndexLinear.Statement` and `CurveVertIndex.Statement` to `\Lean` lines.
7. **Evidence & build polish:** Added the two `P9.S2.R20` smooth-generic-fibre `\LeanRef` entries (`BigLineBundleMoriwaki.of_moriwakiBig` and `ArithmeticVolumeLowerBound`) and `SmoothGenericFibreM` to this evidence report (all 55 unique `\LeanRef` pointers accounted for; 137/137 `\Lean` and `\LeanRef` declarations verified against `decls.sqlite`), eliminated the unused bare-volume shorthand in the chunk notation paragraph, and wrapped wide displays/proofs so the post-repair build compiles cleanly in 23 pages with 0 undefined control sequences, 0 multiply defined labels, and 0 overfull boxes > 10pt.
