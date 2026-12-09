# Evidence for P9_S2_a (units P9.S2.R01, R02, R03, R04; section "Arithmetic Hilbert--Samuel and its consequences")

Writer of chunk `P9_S2_a`. Lean read with `rhq.py sig` and direct source inspection (`read_file`). Census: `audit_C13.md` (`C13-R26` to `C13-R29`).
Build: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P9_S2_a.tex" --name P9_S2_a`: **OK, 15 pages**, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 3pt), 19 undefined references (to earlier Part IX Section 1 units `res:P9.S1.R01`, `R02`, `R04`, `R05`, `R08`, `R12`, `R16`, `R21`, `R22` and Appendix A `res:A.9.4`).

---

## P9.S2.R01 Definition: Hilbert--Samuel data, $\hat\chi$, $L^2$ norms, and defect (Ready B; Origin F)

### Lean declarations read
- `GroundTheory.Heights₂.Heights.HilbertSamuel.AnRes` (`ArithRes.lean:19-47`): **PROOF-READ** (structure definition).
- `GroundTheory.Heights₂.Heights.HilbertSamuel.IsSmoothVolume` (`ArithRes.lean:67-72`): **PROOF-READ** (definition).
- `GroundTheory.Heights₂.Heights.HilbertSamuel.HSMDatum` (`ArithRes.lean:74-97`): **PROOF-READ** (structure definition).
- `GroundTheory.Heights₂.Heights.HilbertSamuel.resPt`, `pairVal`, `resGram`, `resChi`, `resolutionSectionL2Norm` (`ArithRes.lean:102-121`): **PROOF-READ** (definitions).
- `GroundTheory.Heights₂.Heights.HilbertSamuel.HSMBlockDatum` (`StatementsArith.lean:146-173`): **PROOF-READ** (structure definition).
- `GroundTheory.Heights₂.Heights.HilbertSamuel.blockPt`, `pairValH`, `blockGram`, `blockChi`, `blockL2Norm` (`StatementsArith.lean:181-204`): **PROOF-READ** (definitions).
- `ReciprocityTheory.ChartRestriction.G.ArakelovGeometry.unitDeg`, `blockDeg`, `IsSecBasisM` (`AMDefs.lean:41-52`): **PROOF-READ** (definitions).
- `ReciprocityTheory.ChartRestriction.G.ArakelovGeometry.IsSecBasis`, `chi`, `HermLine.ofCone`, `top`, `defect` (`IsSmoothPts.lean:55-116`): **PROOF-READ** (definitions).
- `ReciprocityTheory.ChartRestriction.G.ArakelovGeometry.hhOf` (`HSClosing.lean:38-40`): **PROOF-READ** (definition).
- `ReciprocityTheory.GeometryOfNumbersTheory.hsDefect` (`DefectSt.lean:9-11`): **PROOF-READ** (definition).
- `ReciprocityTheory.GeometryOfNumbersTheory.monoNormSq`, `chiP` (`MonoNormSq.lean:21-26`): **PROOF-READ** (definitions).
- `ReciprocityTheory.GeometryOfNumbersTheory.hilbertSamuelDefect_projectiveSpace_isLittleO` (`ClosingHS.lean:102-114`): **PROOF-READ** (note: this theorem is the statement of `P9.S2.R08` and is listed in `R01`'s `lean_roots` only because it uses `chiP` and `hsDefect`).
- `ReciprocityTheory.ChartRestriction.G.Geo.sec`, `ConeMetric`, `ptNorm`, `IsConjInvariant`, `IsSmoothMetric`, `leviForm` (`IsSemipositiveOn.lean:22-108`): **PROOF-READ** (definitions).
- `ReciprocityTheory.ChartRestriction.G.Geo.secM` (`ArithmeticHilbertSamuelLowerBound.lean:52-54`): **STATEMENT-READ**.

### STATEMENT PASS (P9.S2.R01)
| Lean | meaning in the printed statement |
|---|---|
| `AnRes P J D` | compact Hausdorff complex $D$-manifold $R$ with finite atlas $\mathcal A$, open cover $\{U_w\}$ with holomorphic cone lifts compatible mod $(\C^\times)^K$, bijective off $V(J)^{\mathrm{cone}}$ mod $(\C^\times)^K$, measure-zero preimage of $V(J)^{\mathrm{cone}}$ |
| `IsSmoothVolume A dV` | Borel probability measure on $R$ with strictly positive $C^\infty$ chart densities $\nu_\alpha$ |
| `HSMDatum D Ω κ` | one-block datum $(D, \Omega, \kappa, x, m, \fp_0, J, R, dV)$ with $D \ge 1$, $\Z$-linearly independent $x$, smooth conjugation-invariant relatively semipositive cone metric $m$ |
| `HSMBlockDatum D K ι Ω` | block datum $(D, K, (\iota_k), k_0, \Omega, y, \bar A, \fp_0, J, R, dV)$ block-birational at $k_0$, $a(\bar A) = e_{k_0}$ |
| `IsSecBasis`, `IsSecBasisM` | $\Z$-basis $(b_1(y),\dots,b_{\mathsf r}(y))$ of $M_n$ represented by rational casts of integral polynomials of degree $n$ (resp.\ multidegree $n e_{k_0}$) |
| `resGram`, `blockGram` | conjugation-symmetrised real Gram matrix $G_n$ |
| `resChi`, `blockChi` | $-\frac{1}{2}\log\det G_n$ (or $0$ if no section basis exists) |
| `resolutionSectionL2Norm`, `blockL2Norm` | conjugation-symmetrised $L^2$ norm $\norm{f}_{L^2,n}$ |
| `hsDefect`, `hhOf`, `chiP` | defect $\delta_{X,\bar A}(n)$, projective-space Fubini--Study height $\hat h_D$, and $\chi_{\mathbb P}(D,n)$ |

Confirmed census tracing note (`audit_C13#C13-R26`): `IsSecBasis` and `IsSecBasisM` indeed require the evaluations $(b_j(y))$ to form a $\Z$-basis of $M_n$ (`sec` / `secM`), and the normalisations $W = 2\log h_A$, $c_1(L,W) = \frac{\mathrm i}{2\pi}\partial\bar\partial W = dd^c \log h_A$ match `maDens` and `chernTopDens` (`MaIntEmpty.lean:34`, `BergmanObjects.lean:102`, `PResolutionMetricPair.lean:337-344`).

---

## P9.S2.R02 Theorem: Bergman densities of semipositive metrics (Ready B; Origin R)

### Lean declarations read
- `GroundTheory.Heights₂.Heights.HilbertSamuel.UniformBergmanBound.Statement`, `BergmanL1Convergence.Statement`, `IntegralOfBergman.Statement`, `LocalBergmanBound.Statement`, `L1Convergence.Statement` (`StatementsBergman.lean:19-58`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.FinHolAtlas` (`IsPotentialOfFun.lean:10-20`), `HolLineBundle`, `Weight`, `Weight.IsSemipositive`, `SmoothVolume`, `ptNormSq`, `sectionL2NormSq`, `bergman`, `chernTopDens`, `bergmanDens` (`BergmanObjects.lean:14-108`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.UniformBergmanBound.full`, `BergmanL1Convergence.full` (`AssemblyBase.lean:333-334`, `BergmanLerpSelf.lean:74-78`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.BergmanL1Convergence.proof` (`BergmanLerpSelf.lean:35-72`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.UniformBergmanBound.proof` (`PUniformBergmanBound.lean:23-97`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.LocalBergmanBound.proof` (`PLocalBergmanBound.lean:23-92`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ChartBergmanBound.proof` (`PChartBergmanBound.lean:137-250`): **PROOF-READ** (lines 1-250).
- `GroundTheory.Heights₂.Heights.HilbertSamuel.BergmanDensChartSum.proof` (`PBergmanDensChartSum.lean:18-200`), `BergmanIntegrable.proof` (`PBergmanIntegrable.lean:17-150`), `BergmanDensIntegrable.proof` (`PBergmanDensIntegrable.lean:18-150`): **PROOF-READ** (first 150–200 lines).

### Notes (Origin R reduction & root check)
- `MetricChange.Statement` appears in `R02`'s `lean_roots` in `results_part9.jsonl` only because `audit_C13#C13-R27` inspected the hypotheses of `R02` through `MetricChange.Statement`; `MetricChange.Statement` is stated and proved in `P9.S2.R03.L2` / `P9.S2.R03`.
- Following **Origin R (mode reduce)** and `deps: ["A.9.4"]`, the printed proof reduces `UniformBergmanBound` and `BergmanL1Convergence` for $D \ge 1$ to \cref{res:A.9.4}~(c) by identifying the extremal supremum definition of `bergman` with the orthonormal-basis Bergman sum (`IntegralOfBergman.iSup_ratio_eq`) and checking the coordinate curvature normalisation (`BergmanDensChartSum.proof`), and handles $D = 0$ (allowed by Lean's `D : ℕ`) directly in 4 lines on a finite discrete manifold. (The Lean archive also contains a self-contained elementary proof via `PolydiscSubmean` and second-order complex Taylor bounds; as an Origin R unit, `P9.S2.R02` should be listed in Appendix B.2.)

### DELEGATED TO THE FORMALIZATION (P9.S2.R02)
- `GroundTheory.Heights₂.Heights.HilbertSamuel.IntegralOfBergman.iSup_ratio_eq` (`PIntegralOfBergman.lean:197`): **PROOF-READ**; standard finite-dimensional Hilbert space Cauchy--Schwarz identity $\sup_{s \neq 0} \abs{\ell(s)}^2/\norm{s}^2 = \sum_a \abs{\ell(b_a)}^2$.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.IntegralOfBergman.proof` (`PIntegralOfBergman.lean:12-200`, `AssemblyBase.lean`): **PROOF-READ**; integrating $\sum_a \norm{b_a(x)}^2$ over $X$ equals $\dim_\C V$.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.BergmanDensChartSum.proof` (`PBergmanDensChartSum.lean:18-200`): **PROOF-READ**; chart-transition covariance of $\operatorname{Hess}_\C(W)$ and $dV.\mathrm{dens}$ and partition-of-unity sum.

---

## P9.S2.R03 Proposition: Change of metric, volume, and resolution for $\hat\chi$ and the defect (Ready B; Origin F; Split REQUIRED)

Following the `Split REQUIRED` flag, `P9.S2.R03` is preceded by three numbered helper lemmas:
- `res:P9.S2.R03.L1` (`GramChiDerivative.full`)
- `res:P9.S2.R03.L2` (`MetricChange.full`)
- `res:P9.S2.R03.L3` (`ResolutionMetricPair`, `BlockResolutionMetricPair.proof`, `ResolutionFormsIndependent`, `ResolutionDegree`, `ResolutionMixedBridge`, `ResolutionMixedIntegral`, semipositive sup-$L^2$ bound, `RealGramComparison.full`, `BlockRealGramComparison.proof`, `BlockRealGramComparison.abs_sub_le`)

### Lean declarations read
- `GroundTheory.Heights₂.Heights.HilbertSamuel.GramChiDerivative.Statement` (`StatementsGramChiDerivative.lean:11-18`) and `.proof` (`PGramChiDerivative.lean:19-250`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.MetricChange.Statement` (`StatementsBergman.lean:65-80`) and `.proof` (`PMetricChange.lean:19-212`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ComplexGramMetricChange.Statement` (`StatementsComplexGramMetricChange.lean:11-18`) and `.proof` (`PComplexGramMetricChange.lean:22-241`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.DefectMetricChange.Statement` (`StatementsDefectMetricChange.lean:18-26`) and `.proof` (`PDefectMetricChange.lean:14-79`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.RealGramComparison.full` (`Assembly.lean:35-37`) and `.proof` (`PRealGramComparison.lean:25-275`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ResolutionMixedIntegral.Statement`, `ResolutionMixedBridge.full`, `ResolutionDegree.Statement` and `.proof`s (`PResolutionMixedIntegral.lean:13-31`, `PResolutionMixedBridge.lean:14-36`, `PResolutionDegree.lean:19-121`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ResolutionMetricPair.Statement` and `.proof` (`PResolutionMetricPair.lean:23-395`), `BlockResolutionMetricPair.Statement` and `.proof` (`StatementsBlockResolutionMetricPair.lean:13-30`, `PBlockResolutionMetricPair.lean:27-416`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ResolutionFormsIndependent.proof` (`PResolutionFormsIndependent.lean:12-56`), `BlockResolutionFormsIndependent.proof` (`PBlockResolutionFormsIndependent.lean:12-67`), `NonvanishingDense.proof` (`PNonvanishingDense.lean:10-59`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.BlockMetricChange.Statement` and `.proof` (`StatementsBlockMetricChange.lean:11-17`, `PBlockMetricChange.lean:13-25`), `BlockMeasureChange.Statement` and `.proof` (`StatementsBlockMeasureChange.lean:11-16`, `PBlockMeasureChange.lean:20-218`), `BlockDefectMetricChange.Statement` and `.proof` (`StatementsBlockDefectMetricChange.lean:19-28`, `PBlockDefectMetricChange.lean:23-251`), `BlockComplexGramMetricChange.Statement` and `.proof` (`StatementsBlockComplexGramMetricChange.lean:12-19`, `PBlockComplexGramMetricChange.lean:23-253`), `BlockRealGramComparison.Statement`, `.abs_sub_le`, `.proof` (`StatementsBlockRealGramComparison.lean:11-15`, `PBlockRealGramComparison.lean:25-326`), `BlockResolutionDegree.Statement` and `.proof` (`StatementsBlockResolutionDegree.lean:11-19`, `PBlockResolutionDegree.lean:11-18`), `BlockResolutionMixedIntegral.Statement` and `.proof` (`StatementsBlockResolutionMixedIntegral.lean:11-17`, `PBlockResolutionMixedIntegral.lean:13-31`), `BlockResolutionMixedBridge.proof` (`PBlockResolutionMixedBridge.lean:13-36`), `BlockSectionsRank.Statement`, `.secM_eq`, `.proof` (`StatementsBlockSectionsRank.lean:11-19`, `PBlockSectionsRank.lean:24-211`), `SectionsRank.proof` (`PSectionsRank.lean:17-143`), `AnResBridge.bridge` (`AnResBridge.lean:19-114`): **PROOF-READ**.

### Extra dependencies and topological-order note
- **Extra deps used (all earlier than `P9.S2.R03`)**: `P9.S1.R01`, `P9.S1.R02`, `P9.S1.R04`, `P9.S1.R08`, `P9.S1.R16`, `P9.S1.R21` (in addition to `P9.S1.R12`, `P9.S1.R22`, `P9.S2.R02` already listed in `deps`).
- **Topological ordering discrepancy between Lean assembly and blueprint order**:
  In `AssemblyConditional.lean:157-170`, Lean proves the arithmetic metric-change and measure-change lemmas (`RealGramComparison`, `ComplexGramMetricChange`, `BlockMeasureChange`) using `ResolutionSupBound` / `SupBoundBlock` (`P9.S2.R04`), `ProjectionBounds` (`P9.S2.R06`), and `SupBoundCount` (`P9.S2.R14`). Because `P9.S2.R03` precedes `P9.S2.R04`, `R06`, `R14` in `results_part9.jsonl`, we avoid any forward reference by observing in `res:P9.S2.R03.L3`~\textup{(b)} that:
  1. for semipositive data, the required sup-$L^2$ inequality follows directly in a few lines from `res:P9.S2.R02`~(a) applied to $1$-dimensional subspaces (precisely the Lean proof `SupNormAgainstL2.proof`);
  2. the rank upper bound $\rk_\Z M_n = O(n^D)$ follows directly by integrating `res:P9.S2.R02`~(a) over $(R, dV)$;
  3. the rank asymptotic $\rk_\Z M_n = \frac{\deg_{\bar A}(X_\Q)}{D!}n^D + O(n^{D-1})$ follows from the Hilbert--Serre polynomial of $X_\Q$ (and `res:P9.S1.R16` / `BlockSectionsRank.proof`), without invoking `ProjectionBounds` (`P9.S2.R06`).

### DELEGATED TO THE FORMALIZATION (P9.S2.R03)
- `GroundTheory.Heights₂.Heights.HilbertSamuel.LogDetDerivative.intersectionNumber_baseChange` (`HasDerivAtDet.lean:13-62`): **PROOF-READ**; Jacobi formula for the derivative of $-\frac{1}{2}\log\re\det G(s)$.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.GramChiDerivative.trace_eq` (`PGramChiDerivative.lean:144-232`): **PROOF-READ**; trace identity $\operatorname{tr}(G(t)^{-1} M(t)) = \int_X u\, B_n(V, W_t, dV)\, dV$ via an $L^2$-orthonormal basis.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.MetricChange.lerp_isSemipositive` (`PMetricChange.lean:66-85`): **PROOF-READ**; convexity of plurisubharmonicity under $(1-t)W_0 + tW_1$.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.NonvanishingDense.proof` (`PNonvanishingDense.lean:15-59`): **PROOF-READ**; Zariski density of $\{z \in X(\C)^{\mathrm{cone}} : g(z) \neq 0\}$ for $g \in J \setminus \fp_y$.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ResolutionFormsIndependent.proof` (`PResolutionFormsIndependent.lean:12-56`) and `GroundTheory.Heights₂.Heights.HilbertSamuel.BlockResolutionFormsIndependent.proof` (`PBlockResolutionFormsIndependent.lean:12-67`): **PROOF-READ**; $\C$-linear independence of $\sigma_n(b_1),\dots,\sigma_n(b_{\mathsf r})$ on $R$ from density and $\fp_y = \ker(f \mapsto f(y\,T))$.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ResolutionMetricPair.proof` (`PResolutionMetricPair.lean:352-395`), `GroundTheory.Heights₂.Heights.HilbertSamuel.BlockResolutionMetricPair.proof` (`PBlockResolutionMetricPair.lean:27-416`), `GroundTheory.Heights₂.Heights.HilbertSamuel.AnResBridge.bridge` (`AnResBridge.lean:103-114`): **PROOF-READ**; atlas refinement, cocycle construction, and equality of `mInt` on $R$ with `ptsIntegral` on $X(\C)$ for $(\C^\times)^K$-invariant log-norm integrands.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.top_sub_top_mixPot` (`PDefectMetricChange.lean:14-61`), `GroundTheory.Heights₂.Heights.HilbertSamuel.top_sub_top_blockMixPot` (`PBlockDefectMetricChange.lean:129-189`), `GroundTheory.Heights₂.Heights.HilbertSamuel.ResolutionMixedIntegral.proof` (`PResolutionMixedIntegral.lean:13-31`): **PROOF-READ**; telescoping of arithmetic self-intersections and multilinearity of $(1-t)c_1(\bar A)+t c_1(\bar A')$.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.SupNormAgainstL2.proof` (`LerpSelfZero.lean:17-62`): **PROOF-READ**; application of `UniformBergmanBound` to $1$-dimensional subspaces $\C \cdot \sigma_n(f)$ in `res:P9.S2.R03.L3`~\textup{(b)}.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.BlockSectionsRank.proof` (`PBlockSectionsRank.lean:150-211`): **PROOF-READ** (lines 1-150; `secM_eq` read in full); identification of $\rk_\Z M_n$ with the Hilbert function of the $k_0$-block image via `BlockBirational`.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.BlockMetricChange.proof` (`PBlockMetricChange.lean:13-25`): **PROOF-READ**; assembly combining `BlockMeasureChange` and `BlockDefectMetricChange`.

---

## P9.S2.R04 Proposition: Sup--$L^2$ comparison (Ready B; Origin F)

### Lean declarations read
- `GroundTheory.Heights₂.Heights.HilbertSamuel.SupBoundBlock.Statement` (`StatementsSupBoundBlock.lean:11-17`) and `.proof` (`PSupBoundBlock.lean:18-110`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.SupNormAgainstL2.proof` (`LerpSelfZero.lean:17-62`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ResolutionPullback.proof` (`PResolutionPullback.lean:23-200`, `AssemblyBase.lean:340`): **PROOF-READ** (first 200 lines).
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ResolutionSupBound.Statement` (`StatementsResolutionSup.lean:19-39`) and `.proof` (`PResolutionSupBound.lean:14-65`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ResolutionImageSup.proof` (`PResolutionImageSup.lean:15-200`) and `BlockResolutionImageSup.proof` (`PBlockResolutionImageSup.lean:14-232`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ChartSupBound.proof` (`PChartSupBound.lean:13-153`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.PolydiscSubmean.proof` (`PPolydiscSubmean.lean:12-65`) and `PolydiscMean.setIntegral_mul_weight_eq` (`PolydiscMean.lean:11-100`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ChartTaylorCover.taylor_le` (`PChartTaylorCover.lean:39-66`): **PROOF-READ**.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.SectionSupBound.Statement` (`StatementsSectionSupBound.lean:11-16`), `.proof` (`PSectionSupBound.lean:16-118`), and `SectionBounded.proof` (`PSectionBounded.lean:17-120, 300-417`): **PROOF-READ**.

### Extra dependencies
- Uses `P9.S2.R02`~(a) and `P9.S2.R03.L3`~(a)/(b) for part (a) (`SupBoundBlock`), and `P9.S1.R05` for part (c) (`SectionSupBound`), in addition to `P9.S1.R01`, `P9.S1.R02`.

### DELEGATED TO THE FORMALIZATION (P9.S2.R04)
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ResolutionPullback.proof` (`PResolutionPullback.lean:23-200`): **PROOF-READ**; construction of the pullback line bundle, semipositive weight, and sections on $R$ for `SupBoundBlock`.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.SupNormAgainstL2.proof` (`LerpSelfZero.lean:17-62`): **PROOF-READ**; application of `UniformBergmanBound` to $1$-dimensional subspaces on $R$.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.SupBoundBlock.proof` (`PSupBoundBlock.lean:18-110`): **PROOF-READ**; routine assembly combining `ResolutionPullback`, `SupNormAgainstL2`, and the non-negativity of the conjugation term in `blockL2Norm`.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ChartSupBound.proof` (`PChartSupBound.lean:13-153`): **PROOF-READ**; local chart sup--$L^2$ estimate combining `PolydiscSubmean` and `ChartTaylorCover.taylor_le`.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.PolydiscSubmean.proof` (`PPolydiscSubmean.lean:51-65`): **PROOF-READ**; iterating the Cauchy circle mean-value formula for holomorphic functions on a polydisc $\overline{B}(0, r/\sqrt{n}) \subseteq \C^D$.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ChartTaylorCover.taylor_le` (`PChartTaylorCover.lean:39-66`): **PROOF-READ**; second-order Taylor remainder bound on convex closed balls in $\C^D$.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ResolutionImageSup.proof` (`PResolutionImageSup.lean:181-200`) and `GroundTheory.Heights₂.Heights.HilbertSamuel.BlockResolutionImageSup.proof` (`PBlockResolutionImageSup.lean:209-232`): **PROOF-READ**; finite open covering of compact $R$ and $(\C^\times)^K$-invariance on chart neighbourhoods.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.ResolutionSupBound.proof` (`PResolutionSupBound.lean:34-65`): **PROOF-READ**; continuity and Zariski density extension from $\gamma(R)$ to $X(\C)^{\mathrm{cone}}$.
- `GroundTheory.Heights₂.Heights.HilbertSamuel.SectionSupBound.proof` (`PSectionSupBound.lean:67-118`), `GroundTheory.Heights₂.Heights.HilbertSamuel.SectionBounded.exists_upper` (`PSectionBounded.lean:231-275`): **PROOF-READ**; clearing denominators in $\Z[y_{k,i}/y_{k,c_k}]$ to lift $s$ to an integral multihomogeneous form $G$ with explicit constant $B_c = \operatorname{coeffNorm}(G)$ and covering $X(\C)^{\mathrm{cone}}$ by unit chart pieces $\{w : \norm{w}_\infty \le 1,\ w_{k,c_k}=1\}$.

---

## Ledger entries
None. All real mathematical arguments for `P9.S2.R01` through `P9.S2.R04` are reconstructed in `P9_S2_a.tex`.

---

## REVIEW RESPONSES

Referee review recorded in `E:/Riemann Hypothesis/paper/tex/reviews/P9_S2_a.review.md` (`blockers_found = 0`, `majors_found = 4`, `wrong_statements_fixed = 1`, `deviations_fixed = 5`). All issues repaired in place:

1. **`P9.S2.R01`**:
   - Allowed $D \in \N$ in intro/(a)/(e) (keeping $D \ge 1$ for (b)–(c)); explicitly defined $V(J)^{\mathrm{cone}}$ and noted $V_\alpha \subseteq \C^D$ open in (a).
   - Dropped unstated homogeneity / multihomogeneity hypotheses on $\fp_0 \subseteq \fp_x$ and $\fp_0 \subseteq \fp_y$ in (b)–(c) (matching `HSMDatum`, `HSMBlockDatum`, and `res:P9.S1.R02`); noted $\bar A$ smooth in (c).
   - Renamed Gram indices $G_{n,pq}$ ($1 \le p,q \le \mathsf r$) to avoid clashing with block index $k \in K$; deferred positive definiteness of $G_n$ to `res:P9.S2.R03.L3`; extended $\norm{f}_{L^2,n}$ to complex forms (matching `res:P9.S2.R04`~(b)) and defined subscripted notations $M_n(d), \hat\chi_d(n), \norm{f}_{L^2,d,n}, \delta_d(n)$ (used in `res:P9.S2.R03`).
2. **`P9.S2.R02` & `P9.S2.R03.L1`**:
   - Resolved the $\varphi_\alpha$ letter collision by renaming local weight potentials to $W = (\phi_\alpha)_\alpha$ (and $W_s = (\phi_{s,\alpha})_\alpha$ in `R03.L1`), keeping $\varphi_\alpha$ for atlas charts; clarified $V_\alpha$ open and why $\det H_\C(\phi_\alpha)$ is real.
   - Fixed the $D = 0$ division-by-zero case when $s(x)=0$ and justified $X \neq \emptyset$ ($dV(X)=1$) and $\dim_\C V_n \le \abs{X}$ via chart-evaluation injection $H^0(X,L^{\otimes n}) \hookrightarrow \C^X$.
   - Changed dummy vector $y \in \C^{\mathsf r}$ in `R03.L1` to $c \in \C^{\mathsf r}$ and eliminated the $13.6\mathrm{pt}$ overfull box.
3. **`P9.S2.R03.L2`, `P9.S2.R03.L3`, `P9.S2.R03`**:
   - Clarified $e_n = (e_{n,1},\dots,e_{n,\mathsf r_n})$ in `R03.L2`.
   - Replaced non-existent `BlockRealGramComparison.full` in `R03.L3` `\Lean{}` with `BlockRealGramComparison.proof` and `BlockRealGramComparison.abs_sub_le`; added `BlockResolutionMetricPair.proof`.
   - Dropped unstated multihomogeneity of $\fp'_0$ in `R03.L3`~(a); explained why `BlockBirational` holds automatically for single-block data ($\abs{K}=1$); replaced undefined $\deg_{\bar A}(X_\Q)$ with $\deg_{\mathsf a(\bar A)}(X_\Q)$; clarified refined chart overlaps and local $i \in \iota_{k_0}$ independence.
   - Corrected `AnRes` / `AnResBridge.bridge` description (arbitrary `AnRes` is not assumed to be an immersion, and `AnResBridge.bridge` equates $\int_R$ with $\int_{X(\C)}$ specifically for $(\C^\times)^K$-invariant cone functions $g=1$ and $g=\log(h'/h)$, while general $g \in C(R,\R)$ satisfy $\int_R g\beta_{W_t} dV = \frac{1}{D!}\int_R g c_1(\gamma^*\bar A_t)^D$ directly in charts).
   - Fixed the $C$ vs $C^2$ constant mismatch in `R03.L3`~(b) by naming the constant from `res:P9.S2.R02`~(a) $C_0 > 0$ and setting $C := \sqrt{C_0}$, giving $\rk_\Z M_n \le C^2 n^D$, and eliminated the $21.7\mathrm{pt}$ overfull box.
   - Tightened `R03`~(b)–(c) hypotheses to require sharing the same generic point $x$ (resp.\ $y$ and $k_0$), matching `BlockMetricChange`/`BlockMeasureChange`; noted differing $J, J'$ in (c), cited `R03.L3`~(a)(i) for $\dim_\C V_n = \rk_\Z M_n$, and explained $\Q$-denominator clearing in (c).
4. **`P9.S2.R04`**:
   - Stated explicitly in (b) that semipositivity, conjugation-invariance of $m$, and $\Z$-linear independence of $x$ are unused (noting that `ResolutionSupBound.Statement` bundles them in `HSMDatum` and omits the $\sqrt{2}\norm{f}_{L^2,n}$ bound proved in 1 sentence here); specified sup norm on $\C^D$ in proof (b) and clarified `BlockResolutionImageSup.proof`'s role.
   - Added missing `"of level $\tau$"` to $e^C$-boundedness in (c), clarified $U_{\mathrm{cone}}$, and reconstructed the denominator-clearing form $G$ and $B_c$ estimate (`SectionBounded.exists_upper`).
- Upgraded `BlockResolutionFormsIndependent.proof` and `AnResBridge.bridge` to `PROOF-READ` and added `SectionBounded.exists_upper`, `BlockResolutionMetricPair.proof`, `BlockResolutionSupBound.proof` (`PBlockResolutionSupBound.lean:18-78`) to the evidence log. All 29 `\LeanRef` pointers are verified present in `decls.sqlite` and listed under `DELEGATED TO THE FORMALIZATION`.
