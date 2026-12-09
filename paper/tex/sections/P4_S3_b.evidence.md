# Evidence for `P4_S3_b` (Part IV, Section 3, chunk 2 of 2)

- **Chunk key:** `P4_S3_b`
- **Units covered (in file order of `E:/Riemann Hypothesis/paper/blueprint/results_part4.jsonl`):** `P4.S3.R13` (split into helper lemmas `P4.S3.R13.L1`, `P4.S3.R13.L2`, `P4.S3.R13.L3` and main theorem `P4.S3.R13`), `P4.S3.R13a`, `P4.S3.R13b`, `P4.S3.R13c`, `P4.S3.R14`.
- **Output file:** `E:/Riemann Hypothesis/paper/tex/sections/P4_S3_b.tex`
- **Build command:** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P4_S3_b.tex" --name P4_S3_b`
- **Compiled page count & status (after final `.tex` edit):** `OK P4_S3_b pages=25`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 0pt)`, `undefined references (expected for other sections / Appendix A): 42`.
- **Tags used:** `PROOF-READ` (statement and Lean proof body read), `STATEMENT-READ` (Lean statement/`sig`/structure fields read; proof body either unread or only a thin wrapper whose child sub-theorems are tracked separately), `INFERRED` (marked explicitly if any bridge was inferred).

---

## Global Conventions & C.1 Compliance

- Per Blueprint Conventions C.1 and C.2, hermitian ranks and indices use sans-serif (`\mathsf n`, `\mathsf m`, `\mathsf r`, `\mathsf t`, `\mathsf a`), standard parabolic Levi conjugation elements use $p$, additive character uses $\mathbf e$, Weil representations use $\Weil$ (`\Weil_{\mathrm{Sch}}`, `\Weil_{\mathrm d}`, `\Weil_B`, `\Weil_W`), and no C.1-reserved variable letters (`x`, `\varepsilon`, `b`, `a`, `m`, `k`, `t`, `n`, `f`, `r`, `o`, `q`, `d`, `u`, `u_0`, `j`) are reused as free/bound mathematical symbols. Adelic finite places use $\A_{E,f}$, $\A_{F,f}$ matching peer sections `P4_S2.tex`, `P4_S3_a.tex`, `P4_S4.tex`.
- Every mathematical statement unfolds Lean totality junk values (e.g. Bochner integrals being $0$ when non-integrable) into explicit integrability/convergence hypotheses or conclusions.
- Forward references to `P4.S4.R00a` are avoided throughout (CM data and hermitian space data are cited via `P4.S1.R01`, `P4.S1.R02`, `P3.S4.R01a`).
- Every `\cref{res:...}` target in `P4_S3_b.tex` (25 distinct targets) was verified to point strictly to earlier parts/units, Appendix A (`A.5.2`, `A.5.3`, `A.5.5`, `A.5.7`, `A.5.8`, `A.6.3`), or labels within `P4_S3_b.tex`.

---

## Unit 1: `P4.S3.R13` (split into `P4.S3.R13.L1`, `P4.S3.R13.L2`, `P4.S3.R13.L3`, and `P4.S3.R13`)

### Lean Declarations Read

**`P4.S3.R13.L1` (`\Origin{R}`, Schr\"odinger model for Fock vectors):**
- `PROOF-READ`:
  - `PositivityTheory.Lit1.SWUS.siegelWeilUnitarySchrodinger_of_lit` (`Development/WeilBound/CoreStatements/PublishedTheorems/SiegelWeilSchrodinger/Bridge.lean:21-33`)
  - `GlobalTheory.StdThetaInt.integrable_theta` (`Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/IntegrableStandardPairThetaWeilRange.lean:20-52`, underlying `GlobalTheory.T.integrable_standardPair_theta_weilRange`)
  - `GlobalTheory.StdUnn.LeftInvSect.leftInv_sect` (`Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SiegelParabolicUnnMatrixBlockUpperTriangular.lean:86-105`)
  - `GlobalTheory.StdUnn.PolesModel.cosetConv_stdSec` (`Development/AbelianVarietyTheory/PublishedTheorems/SiegelWeil₂/LeftInvOfIsSection.lean:96-111`)
  - `GlobalTheory.StdUnn.SiegelSection.fock_mem_degenerate` (`Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/WeilSchrodingerRealParameter.lean:20-38`)
  - `GlobalTheory.T.fockVector_schrodingerModel_isKFinite` (`.../FockVectorSchrodingerModelIsKFiniteStatement.lean:16-18`) and `GlobalTheory.StdUnn.KFin.fock_kfinite` (`.../FockVectorSchrodingerModelIsKFinite.lean:30-41`, partial header read)
- `STATEMENT-READ`:
  - `GlobalTheory.Published.SiegelWeilUnitarySchrodinger` (`.../SiegelWeil₂/SiegelWeilUnitarySchrodinger.lean:107-123`, plus definitions `G`, `K`, `IsWeilSch`, `HasRealPar`, `fockA`, `s0`)
  - `GlobalTheory.Published.SiegelWeilUnitarySchrodingerLit` (`.../SiegelWeilSchrodinger/SiegelWeilUnitarySchrodingerLit.lean:14-27`)
  - `PositivityTheory.SiegelWeilCoefficients.field` (`.../IntegralUnitCoefficients/CoefND.lean:24-26`, `dom=1646`)
  - `PositivityTheory.SiegelWeilCoefficients.lit` (`.../IntegralUnitCoefficients/CoefND.lean:19-23`, `dom=1637`)
  - `PositivityTheory.Rg.Sw.Glob.top7` (`.../GlobalGaussLaws/Top7.lean:8-12`, `dom=650`)
  - `GlobalTheory.T.integrable_standardPair_theta_weilRange` (`.../IntegrableStandardPairThetaWeilRangeStatement.lean:16-18`)
  - `GlobalTheory.StdUnn.SiegelLaw.value_zero_parabolic` (`.../ValueZeroParabolic.lean:17-28`), `GlobalTheory.T.continuous_weilSchrodinger_standardUnn_eval_zero` (`.../ContinuousWeilSchrodingerStandardUnnEvalZeroStatement.lean:16-18`), `GlobalTheory.T.isFockVector_of_schrodinger_mem_fockSpace` (`.../IsFockVectorOfSchrodingerMemFockSpaceStatement.lean:16-18`, `dom=20`)

**`P4.S3.R13.L2` (`\Origin{F}`, Transport to doubled unitary group):**
- `PROOF-READ`:
  - `GlobalTheory.StdUnn.sw_doubled_of_std` (`Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SiegelWeilDoubledSpaceOfStandardUnitary.lean:33-79`)
  - `GlobalTheory.StdUnn.mem_siegel_iff_chart_mem_P` (`.../MemDoublingSiegelParabolicIffChartMemSiegelUnn.lean:94-113`)
  - `GlobalTheory.StdUnn.chart_mem_GF_iff` (`.../StandardUnitaryChartMemRationalIff.lean:38-58`)
  - `GlobalTheory.StdUnn.isHeight_hgtStd` (`.../StandardUnitaryHeightIsSiegelHeightFunction.lean:16-30`)
  - `GlobalTheory.StdUnn.isHeckeChar_resEta_inv` (`.../IsHeckeCharRestrictionEtaInv.lean:13-17`, via wrapper)
  - `GlobalTheory.StdUnn.cosetSum_along_mulEquiv` (`.../CosetSumAlongMulEquivSubgroups.lean:69-102`)
  - `GlobalTheory.StdUnn.holValueAt_npow_sub_mul` (`.../HolomorphicContinuationValueNnrealPowFactor.lean:14-26`)
- `STATEMENT-READ`:
  - `GlobalTheory.Published.SiegelWeilUnitaryConvergent` (`.../SiegelWeil₂/SiegelWeilUnitaryConvergent.lean:18-33`)
  - `GlobalTheory.T.siegelWeil_doubledSpace_of_standardUnitary` (`.../SiegelWeilDoubledSpaceOfStandardUnitaryStatement.lean:14-16`)
  - All internal statement wrappers called by `sw_doubled_of_std`: `mem_doublingSiegelParabolic_iff_chart_mem_siegelUnn`, `standardUnitaryChart_mem_rational_iff`, `standardUnitaryHeight_isSiegelHeightFunction`, `isHeckeChar_restrictionEta_inv`, `cosetSum_along_mulEquiv_subgroups`, `holomorphicContinuationValue_nnrealPow_factor`, plus the Ledger items `exists_standardUnitaryChart_doubledSpace`, `exists_siegel_parabolic_conj_doubled_compact`, `shiftedAdditiveCharacter_archimedeanParameters`, `compactCommuting_cartanInvolution_moved_standard`, `exists_weilDatum_transport_schwartzBruhat_standard`, `transportedSchrodinger_standardLeviAction`, `transportedSchrodinger_siegelUnipotentAction`, `weyl_formula_standardUnitaryGroup_weilDatum`, `isPolynomialFockThetaVector_weilOperator_cartan`, `schroedingerFunction_fockVector_polynomial_gaussian`, `schrodingerTheta_eq_schwartzBruhat`, `thetaKernel_eq_tsum_schrodingerFunction`, `doubledFlatSection_eq_translate_standardSection`.

**`P4.S3.R13.L3` (`\Origin{F}`, Extension from Fock vectors to $\widehat K$-finite theta functions):**
- `PROOF-READ`:
  - `UpperTheory.Lit.Rallis.FockFinite.mem_rel_of_isKFinVec` (`Development/AutomorphicArithmetic/ThetaCorrespondence/RallisInnerProduct/GraphRelationExtendsFromFockVectorsToKFinite.lean:55-254`)
  - `UpperTheory.Lit.Rallis.SiegelWeilFinite.siegelWeil_kFin` (`.../GraphRelationExtendsFromFockVectorsToKFinite.lean:377-412`)
  - `GlobalTheory.CartanFockDeg.om_keeps_fockDeg` (`.../WeilRepPreservesFockDegreeOfCommuteCartan.lean:52-77`)
- `STATEMENT-READ`:
  - `UpperTheory.Lit.Rallis.T.siegelWeil_convergent_range_kFinite_thetaFun` (`.../GraphRelationExtendsFromFockVectorsToKFinite.lean:431-432`)
  - `UpperTheory.Lit.Rallis.T.pointwise_limit_mem_graphRelation_of_finiteDimensional` (`.../ThetaFunApproxByFockVectorsOfCartanInvolutions.lean:69-70`) and `graph_finDim_mem_of_pointwise_tendsto` (`:26-52`)
  - Ledger analytic inputs in `ThetaFunApproxByFockVectorsOfCartanInvolutions.lean` (`exists_continuous_kernel_reproducing_finite_vector`, `exists_finiteDimensional_space_of_siegelWeilSections`, `siegelWeilSection_bounded_by_sobolevSeminorm`, `thetaFun_approx_by_fockVectors_of_cartanInvolutions`, `weighted_integral_mem_span_of_finiteDimensional_orbit`) and `ExistsCommonLevelSobolevBoundWeilCompact.lean` (`absThetaIntegral_le_sobolevSeminorm`).

**`P4.S3.R13` (`\Origin{R}`, Main Theorem & Fock--anisotropic form):**
- `PROOF-READ`:
  - `UpperTheory.Lit.Sw47.fa_of` (`Development/AutomorphicArithmetic/ThetaCorrespondence/FockModels/FockAnisoOfRanges.lean:99-101`, with file definitions read)
  - `GlobalTheory.Eis.SphConv.eisValueAt_flat` (`.../Definitions/Foundations/EisValueAtIffEisPoleLE.lean:289-293`)
  - `GlobalTheory.Core.Rk.IP.hasIwasawa_KAd_selfDual` (`.../AdelicIwasawaDoubledGroupSelfDualLattice.lean:19-26`)
  - `GlobalTheory.Core.Rk.IP.isKFinVec_of_isFockVec` (`.../FockVectorFiniteUnderCompactCommutingCartan.lean:18-27`)
  - `GlobalTheory.SwSecMem.swSec_mem_degPS` (`.../DoublingSiegelWeilSectionMemDegeneratePrincipalS.lean:51-65`)
- `STATEMENT-READ`:
  - `GlobalTheory.BottomRallis.SiegelWeilFockAniso` (`.../DivisorProofs/GlobalFormAniso.lean:19-32`), `GlobalTheory.NormAdelic.SiegelWeilFockAniso` (`.../DivisorProofs/SiegelWeilFockAniso.lean:29-42`), `UpperTheory.Lit.Sw47.fa` (`.../FockAnisoFree.lean:15-16`), `UpperTheory.Lit.Sw47.convergent` (`.../FockAnisoFree.lean:10-11`)
  - `GlobalTheory.T.adelicIwasawa_doubledGroup_selfDualLattice`, `GlobalTheory.T.fock_vector_finite_under_compact_commuting_cartan`, `GlobalTheory.T.doublingSiegelWeilSection_mem_degeneratePrincipalSeries` (`Statement` wrappers + their sub-theorems in `P4.S3.R13.ledger`).

### Disagreements Between Blueprint Sketch/Note and Lean
1. **Standard chart vs definite reduction:** The blueprint `statement_sketch` states that `sw_doubled_of_std` is "the range reducible to the definite case". In fact `sw_doubled_of_std` reduces `SiegelWeilUnitaryConvergent` on the doubled unitary group $\U(A\oplus -A)$ to `SiegelWeilUnitarySchrodinger` on the quasi-split standard unitary group $G_{\mathrm{std},\mathsf n}=\U(J_{\mathrm{std}})$ (`P4.S3.R13.L1` -> `P4.S3.R13.L2`), not to the definite case.
2. **Blueprint's `TRACING QUEUE` (`top7` / `SiegelWeilCoefficients.lit`):** In Lean, `GlobalTheory.Published.SiegelWeilUnitarySchrodingerLit` plays the role of the published Ichino 2007 input (`\cref{res:A.5.5}`), while `PositivityTheory.SiegelWeilCoefficients.lit` (via `PositivityTheory.Rg.Sw.Glob.top7`, dom=650) provides an independent, internal Fourier-coefficient proof of `SiegelWeilUnitarySchrodingerLit` not needed once `A.5.5` is cited (`\Origin{R}`). Following the blueprint tag `[Origin R | Mode reduce]`, `P4.S3.R13.L1` reduces directly to `\cref{res:A.5.5}` via `siegelWeilUnitarySchrodinger_of_lit`, and explicitly notes the internal route `SiegelWeilCoefficients.lit` / `top7` without reconstructing its 650-child cone.
3. **`GlobalTheory.NormAdelic.SiegelWeilFockAniso`:** In addition to `BottomRallis.SiegelWeilFockAniso` (`wittIndex B = 0`), the archive carries an identical statement using `Formalism.L2.Theta.IsAniso B` (`B` has no non-zero isotropic vector), noted in `R13`(c).
4. **Blueprint title variables:** Blueprint's `R13` title used italic $(n,m,r)$, which conflict with C.1; adjusted to sans-serif $(\mathsf n,\mathsf m,\mathsf r)$ throughout.

### Extra / Unused Dependencies
- **Used, in or closely aligned with `deps`:** `P4.S1.R01`, `P4.S1.R02`, `P4.S1.R03`, `P4.S1.R05` / `A.5.2` (Weil convergence), `P4.S2.R01`, `P4.S2.R02` / `A.5.3` (Godement criterion), `P4.S2.R06` (meromorphic continuation of Eisenstein series for majorant frames), `P4.S3.R11` / `A.5.4` (Weil's Siegel formula for $\mathsf m>2\mathsf n$), `A.5.5` (Ichino 2007 unitary Siegel--Weil; `RefCheck pending`).
- **Blueprint `deps` not directly visible under the `\Origin{R}` reduction:** `P3.S1.R19`, `P3.S4.R03`, `P4.S3.R01b`, `P4.S3.R01c`, `P4.S3.R10`, `P4.S3.R11d`, `A.4.3`, `A.5.1`, `A.8.6` belong to the unreduced internal proof `top7` rather than the `\cref{res:A.5.5}` reduction.

### STATEMENT PASS (`P4.S3.R13`, Ready C)
| Lean identifier / predicate | Mathematical unfolding |
|---|---|
| `D : D7` | CM datum $(E/F,\sigma)$ with unramifiedness, archimedean embeddings $\theta_\tau$ (`P4.S1.R01`) |
| `V : HSp D`, `A B : HSp D` | Hermitian space data over $E$ with Gram matrix $G_V$ and unimodular $\cO_E$-lattice (`P3.S4.R01a` (a), `P4.S1.R02`) |
| `wittIdx V` / `wittIndex B` / `IsAniso B` | Witt index $\operatorname{witt}(V)$; `wittIndex B = 0` / `IsAniso B` $\iff$ $B$ contains no non-zero isotropic vector |
| `G D n`, `P D n`, `K D n` | Quasi-split standard unitary group $G_{\mathrm{std},\mathsf n}=\U(J_{\mathrm{std}})$, Siegel parabolic $P_{\mathrm{std}}$, standard maximal compact $K_{\mathrm{std}}$ |
| `dblSp A`, `siegel A`, `Khat A a`, `IsMaj A a`, `HasIwasawa ... (Khat A a)` | Doubled space $A\oplus -A$, diagonal stabiliser $P_A$, majorant frame $\alpha\in\GL_{\mathsf n}(\A_E)$, compact $\widehat K(L_{0,A},\alpha)$, Iwasawa $\U(A\oplus -A)(\A_F)=P_A(\A_F)\widehat K(L_{0,A},\alpha)$ |
| `IsWeilSch ψ χ θ V μ ω`, `HasRealPar ψ θ l` | Schr\"odinger Weil representation $\Weil_{\mathrm{Sch}}$ on $\mathcal S_{\mathrm{SB}}(M_{\mathsf m\times\mathsf n}(\A_E))$ with Levi, Siegel unipotent, and Fourier laws; real-place parameters $(\ell_\tau)\in\R^\Sigma$ of $\mathbf e'$ (`IsCharAF`) |
| `fockA θ V n l s`, `IsFockVec ψ θ (dblSp A) B sS sB f` | Polynomial Fock space $\mathcal F_{\mathrm{Sch}}(\mathbf e,V,\mathsf n;\theta,\ell,s_V)$ / vectors annihilated by an iterate of Fock lowering operators $\partial_Z+i\,\partial_{is_{B,\tau}Z s_{\mathrm d,\tau}}$ |
| `theta`, `thetaInt`, `thetaKO`, `thetaMean` | Theta series $\vartheta_{\Weil_{\mathrm{Sch}}}$ / theta kernel $\vartheta_{\Weil_{\mathrm d}}$ and normalised integral over $[\U(V)]$ / $[\U(B)]$ |
| `sect`, `cosetSum`, `CosetConv`, `flat`, `swSec`, `sZero`, `EisValueAt`, `HolValueAt` | Flat Siegel--Weil section and Siegel Eisenstein series converging for $\re z>\mathsf n/2$ and taking holomorphic value at $s_0=(\mathsf m-\mathsf n)/2$ |
| `IsKFinVec om (Khat A a) f` | Finite-dimensional $\widehat K(L_{0,A},\alpha)$-orbit span under $\Weil_{\mathrm d}(\cdot,1)$ |
| `ResEta D χ m` | $\chi|_{\A_F^\times}=\eta_{E/F}^{\mathsf m}$ |

---

## Unit 2: `P4.S3.R13a` (`\Origin{C}`)

### Lean Declarations Read
- `PROOF-READ`:
  - `ResidueKilled.dm_of_two` (`Development/WeilBound/RepresentationTheoryGL/EisensteinResidues/AnisotropicGlobalForms/DmOfHyp.lean:24-35`)
  - `GlobalTheory.Eis.zetaHolValueAt_of_eisValueAt` (`Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/DoublingZetaValueAtEisensteinHolomorphicPoint.lean:102-104`, plus internal proof lines read earlier)
  - `GlobalTheory.Cont.HeightIo.height_io_bound`, `height_io_le_mul` (`.../ExistsHeightDoublingEmbeddingLePowMulHeights.lean:19-33`)
  - `GlobalTheory.Core.Rk.Dom.exists_integrable_bound_dblIntegrandQ` (`.../ExistsIntegrableBoundDoublingIntegrandQuotient.lean:16-73`)
- `STATEMENT-READ`:
  - `GlobalTheory.Published.DoublingMethodLocalZetaIntegrals` (`.../DiscreteSpectrumResidualClassification.lean:6`, abbrev for `ResidueKilled.DM`)
  - `ResidueKilled.DM` (`.../DmOfHyp.lean:13-23`)
  - `GlobalTheory.T.doubling_basicIdentity_unfolding` (`.../DoublingBasicIdentityUnfoldingStatement.lean:15-17`, `dom=56`)
  - `GlobalTheory.ThK.Dbl.Unfold0` (`.../LatticeBasics/PairsStable.lean:65-74`)
  - `GlobalTheory.ThK.Dbl.dblW` (`.../LatticeBasics/RatEquiv.lean:218-231`)
  - `GlobalTheory.Eis.DblConv`, `GlobalTheory.Eis.ZetaHolValueAt`, `GlobalTheory.Eis.dblIntegrand`, `GlobalTheory.Eis.zetaH`, `GlobalTheory.Cusp.A0`, `GlobalTheory.AutomorphicL2Unitary.pet`, `GlobalTheory.Eis.petCoef` (`EisValueAtIffEisPoleLE.lean`, `MemL2OfBoundedContinuousInvariant.lean`, `EisRegularAtOfEisPoleLE.lean`)

### Disagreements Between Blueprint Sketch/Note and Lean
1. **Unrelated homonym `GlobalTheory.Fam.GeoAll.True`:** Listed in blueprint's `lean_roots`, but `ResidueKilled.DM` simply contains Lean's built-in `True` conjunct (`Published.UnusedSlot72` in `dm_of_two`); `GlobalTheory.Fam.GeoAll.True` is an unrelated index homonym and is omitted from `\Lean{...}` (similarly the dummy `True` slot is omitted in mathematics).
2. **Blueprint note on part (b) (`Unfold0`, `dblW`):** Part (b)(i) gives definite doubling unfolding (`Unfold0`, allowing totally definite hermitian *or skew-hermitian* $Y$ of uniform signature, rapidly decreasing test function $\varphi_0$, and factor $\mu(\det g)^{-1}$). Part (b)(ii) gives Schwartz--Bruhat seesaw compatibility (`dblW`, `PairsStable.lean:33-42`, for an arbitrary dual pair $(X,W)$ over $E/F$, doubling $W$ with Siegel parabolic character $\chi_X$ and Schwartz--Bruhat `boxFun` $(\Phi_1\boxtimes\overline{\Phi_2})(y_1,y_2)=\Phi_1(y_1)\overline{\Phi_2(y_2)}$, satisfying $\chi_X(\det h_2)^{-1}\theta_{\mathrm{sum}}(\Weil_{\mathrm d}(\iota(h_1,h_2))S(g)(\Phi_1\boxtimes\overline{\Phi_2}))=\vartheta_{\Weil}(g,h_1;\Phi_1)\overline{\vartheta_{\Weil}(g,h_2;\Phi_2)}$). Conjugation conventions in `pet` ($\int F_1\overline{F_2}$), `petCoef` ($\langle R(g)F_1,F_2\rangle$), and `zetaH` ($\int \varphi_s(\iota(g,1))\overline{\langle R(g)F_1,F_2\rangle}$) were verified directly so no sign/conjugate discrepancy occurs.

### Extra / Unused Dependencies
- Uses `P4.S2.R06`, `A.5.8` (`RefCheck pending`), `A.6.3`, plus notation from `P3.S4.R01a`, `P4.S1.R01`, `P4.S2.R01`.

### STATEMENT PASS (`P4.S3.R13a`, Ready C)
| Lean identifier / predicate | Mathematical unfolding |
|---|---|
| `ResidueKilled.DM` (= `Published.DoublingMethodLocalZetaIntegrals`) | Classical doubling continuation, basic identity $Z=\zeta_H$ for $\re s>\mathsf n/2$, and meromorphic continuation of $Z$ (`\cref{res:A.5.8}`) |
| `V.SigOK`, `IsCartanFrame V A`, `GlobalTheory.Cusp.A0 θ V A` | Admissible signature, Cartan frame $c_V$, space of smooth $K_\infty(c_V)$-finite cusp forms |
| `EisContinues`, `EisRegularAt`, `ZetaContinues` | Meromorphic continuation of $E$ and $Z$ to $\C$ with locally bounded pole order (`P4.S2.R06` (iii)) |
| `BasicIdentity`, `dblIntegrand`, `zetaH`, `pet`, `petCoef` | Identity of $Z(s,F_1,F_2;\varphi)$ and $\zeta_H(s,F_1,F_2;\varphi)$ with $\overline{F_1(g_1)}F_2(g_2)\mu(\det g_2)^{-1}$ and $\overline{\langle R(g)F_1,F_2\rangle_{\U(V)}}$ |
| `DblConv`, `ZetaHolValueAt` | Integrability on $[\U(V)]^2$ against limit function $E_0$ and holomorphic value of $Z$ at $s_0$ |
| `ThK.Dbl.Unfold0`, `detInv` | Definite doubling unfolding $\int_{[\U(Y)]}\hat E(\iota(h,h'))\mu(\det h')^{-1}\varphi_0(h')\,d\bar{\mathrm m}_Y(h')=\int_{\U(Y)(\A_F)}\phi(\iota(1,g))\mu(\det g)^{-1}\varphi_0(hg)\,d\mathrm m_Y(g)$ |
| `ThK.Dbl.dblW` | Existence of $\Weil_{\mathrm d}$ satisfying the seesaw kernel identity for $\delta(\Phi_1,\Phi_2)$ |

---

## Unit 3: `P4.S3.R13b` (`\Origin{C}`)

### Lean Declarations Read
- `PROOF-READ`:
  - `GlobalTheory.UnramDoublingProof.unramifiedDoublingGL` (`Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/IsCommensuratedKO.lean:125-162`)
  - `GlobalTheory.Core.Rk.IP.localZetaOn_split` (`.../UnramifiedDoublingIntegralSplitPlaceAdelic.lean:35-102`)
  - `GlobalTheory.LocZetaInertAd.localZetaOn_inert` (`.../UnramifiedDoublingIntegralInertAdelic.lean:54-118`)
  - `GlobalTheory.Core.Rk.BdSplit.paramBound_split` (`.../SphericalParameterBoundSplitPlace.lean:118-127`, partial/statement+top lines)
  - `GlobalTheory.ThK.Dbl.locUnrSplit` (`.../LocUnrSplit.lean:123-306`), `GlobalTheory.ThK.Dbl.Inert.main` (`.../LocUnrInert.lean:206-241`)
- `STATEMENT-READ`:
  - `GlobalTheory.Published.UnramifiedDoublingGL` (`.../TwistedTraceFormula/PairwiseDisjointCell.lean:314-325`)
  - `GlobalTheory.Core.Rk.IP.LocalZetaOn`, `ParamBoundOn`, `IsSphSecAt`, `IsSphCoef` (`.../IntegrandSZero.lean:138-151` and helpers)
  - `GlobalTheory.IndefiniteRowSideFullHecke.SphericalSectionVariables.UnramDoublingInert`, `dFac` (`.../TwistedDiscreteSeries/GaussianBinomialClosedForm.lean:53-66`)
  - `GlobalTheory.ThK.Dbl.LocUnr`, `GlobalTheory.ThK.Dbl.EulerProd`, `locD` (`.../HodgeTateFromSandwich.lean:64-85`)
  - `GlobalTheory.T.unramifiedDoublingIntegral_splitPlace_adelic`, `unramified_doubling_integral_inert_adelic`, `sphericalParameterBound_split_place`, `unramifiedDoublingIntegral_inert_place`
  - `LFun.dv`, `LFun.LvTw` (`.../IntegrandSZero.lean`)

### Disagreements Between Blueprint Sketch/Note and Lean
1. **Convergence abscissae & separate `UnramifiedDoublingGL` statement:** Blueprint's sketch simply says $L_v(s+\tfrac12,\pi_v\times\chi_v)/d_v(s)$. In Lean, `Published.UnramifiedDoublingGL` (`PairwiseDisjointCell.lean:314-325`) is an abstract $\GL_{\mathsf a}(F_0)$ spherical identity with existential convergence abscissa $s_0\in\R$ (trivial twisting character, $\omega_\pi(1)=1$, proved in `IsCommensuratedKO.lean:125-162`), whereas `LocalZetaOn` (`localZetaOn_split`, `localZetaOn_inert`) holds on the uniform half-plane $\re s>\mathsf a$ using `ParamBoundOn` ($\abs{\beta}\le N(w)^{\mathsf a/2}$; and `paramBound_split` gives the sharper $(\mathsf a-1)/2$). Both are stated cleanly in `R13b`(a)--(b) without leaking internal witness $\delta$.
2. **`dFac` / `LFun.dv` parity exponent & inert residue characteristic:** `d_v(s)=\prod_{i=0}^{\mathsf a-1}(1-\eta_v^{c_0+i}N(v)^{-(2s+\mathsf a-i)})^{-1}$ uses $c_0$ from $\chi|_{\A_F^\times}=\eta^{c_0}$ (matching $\mathsf d=c_0$ in `P4_S4.tex`). Neither `localZetaOn_inert` nor `UnramDoublingInert` imposes $2\notin\fp_v$ (`IsCMUnram` and $N_L\ge 2$ suffice), and both allow $\mathsf a\in\N$ (with $\mathsf a\le 1$ unconditional branch in `UnramDoublingInert`).
3. **Additional roots & `LocUnr` / `EulerProd` hypotheses:** Added `GlobalTheory.IndefiniteRowSideFullHecke.SphericalSectionVariables.UnramDoublingInert` and `GlobalTheory.ThK.Dbl.eulerProd` to `\Lean{...}`. State `UnramDoublingInert` mathematically in `(b)` (both `Domain` closed form / `stdL / dFac` and $\mathsf a\le 1$), clarify `OffAt v g` ($g_v=1$) in `EulerProd`, and include the explicit `LocUnr` ($c_v\equiv 1$, $\chi|_{\A_F^\times}=1$, $\re z>\mathsf a/2$) identity in `(c)`.

### Extra / Unused Dependencies
- Uses `P4.S1.R01`, `P4.S2.R01`, `P3.S4.R01a`, `A.5.8` (`RefCheck pending`). (`P3.S4.R02` in blueprint `deps` is unused directly.)

### STATEMENT PASS (`P4.S3.R13b`)
| Lean identifier / predicate | Mathematical unfolding |
|---|---|
| `UnramifiedDoublingGL` | Abstract $\GL_{\mathsf a}(F_v)$ spherical doubling integral for zonal $\omega$ and Satake tuple $\alpha$ |
| `LocalZetaOn`, `IsSphSecAt`, `IsSphCoef` | Local doubling formula on $\re s>\mathsf a$ for $\operatorname{Stab}(L_{A,v})$-spherical sections $\varphi_v$ and bounded matrix coefficients $c_v$ |
| `ParamBoundOn`, `paramBound_split` | Bounds $\#\mathbf p(w)=\mathsf a$ and $\abs{\beta}\le N(w)^{\mathsf a/2}$ ($\le N(w)^{(\mathsf a-1)/2}$ at split $v$) when $c_v(1)\ne 0$ |
| `LFun.LvTw`, `LFun.dv`, `dFac` | Local Euler factor $\prod_{w'\mid v}\prod_{\beta\in\mathbf p(w')}(1-\beta\chi_{w'}(\varpi_{w'})^{-1}N(w')^{-(s+1/2)})^{-1}$ and normalising denominator $\mathfrak d_v(s)$ |
| `UnramDoublingInert` | General unramified inert local doubling closed form for $\U_{\mathsf a}(L,\sigma)$ ($N_L\ge 2$) via Gaussian binomials / `stdL / dFac`, plus unconditional $\mathsf a\le 1$ value $1$ |
| `LocUnr`, `EulerProd` | Unramified $P_{\mathrm{std}}$-spherical factor at $c_v=\mathbf 1$ and adelic restricted-product Euler factorisation off a finite place set $T$ |

---

## Unit 4: `P4.S3.R13c` (`\Origin{F}`)

### Lean Declarations Read
- `PROOF-READ`:
  - `GlobalTheory.Mem.UnipCocompact.radicals_cocompact` (`Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/IsotropicUnipotentRadicalsRationalCocompact.lean:470-601`, full proof read)
  - `GlobalTheory.Unf.FlagSub.Nfix_cocompact`, `flag_subgroups_closed_normal_cocompact` (`.../FlagSubgroupsClosedNormalCocompact.lean:310-396`)
  - `GlobalTheory.MixPer.flag_jacobi_structure` (`.../FlagUnipotentFourierJacobiGroupStructure.lean:245-256`)
  - `GlobalTheory.MixPer.jacGrp_besGrp_haar` (`.../FourierJacobiBesselGroupsClosedHaarProduct.lean:20-42`)
  - `GlobalTheory.Unf.SemiFd.isFundamentalDomain_semi`, `GlobalTheory.Unf.semiFd_iterated` (`.../SemidirectHaarMeasureFundamentalDomain.lean:134-265`)
  - `GlobalTheory.discreteSubgroup_countable_and_exists_strict_fundamentalDomain` (`.../DiscreteSubgroupCountableAndExistsStrictFundamen.lean:7-101`)
  - `GlobalTheory.quot_fubini_mean` (`.../IntegralQuotientEqMeanIntermediateSubgroup.lean:36-66`)
  - `GlobalTheory.fubini_compact_quotient` (`.../FubiniCompactQuotient.lean:15-49`)
  - `GlobalTheory.Unf.base_point` (`.../UnfoldingBasePointFourierJacobiGroup.lean:81-85`)
  - `GlobalTheory.Unf.vol_fund_lt_top`, `jac_bound`, `jac_absConv` (`.../FourierJacobiInvariantFunctionIntegrable.lean:21-84`)
- `STATEMENT-READ`:
  - `GlobalTheory.RationalSubgroupFund.countable_discrete_exists_fundamentalDomain` (`.../RationalUnitarySubgroupCountableDiscreteFundDoma.lean:16-29`)
  - `GlobalTheory.Grow.IsQuotIntL1` (`.../ExistsHeightLeTwoMulQuotHeight.lean:172-175`)
  - Wrapper statements `GlobalTheory.T.flag_subgroups_closed_normal_cocompact'`, `fourierJacobi_bessel_groups_closed_haar_product`, `semidirect_haar_measure_fundamental_domain`, `rational_unitary_subgroup_countable_discrete_fundDomain`, `integral_quotient_eq_mean_intermediate_subgroup`, `unfolding_base_point_fourierJacobi_group`, `fourierJacobi_invariant_function_integrable`
  - Ledger internal leaves: `GlobalTheory.jacGrp_isClosed` (`T2SpaceCmHostAdeles.lean:159-163`), `GlobalTheory.BesClosed.besGrp_isClosed` (`FlagUnipotentAnisotropicProjectionEqOne.lean:158-166`), `GlobalTheory.FlagModulus.map_conj_smallerUnitary_flagUnipotent_haar` (`MapConjSmallerUnitaryFlagUnipotentHaar.lean:24-56`)

### Disagreements Between Blueprint Sketch/Note and Lean
1. **`radicals_cocompact` vs `flag_subgroups_closed_normal_cocompact`:** Blueprint omitted `GlobalTheory.Mem.UnipCocompact.radicals_cocompact` from `lean_roots`, whereas in Lean `flag_subgroups_closed_normal_cocompact` only proves cocompactness of `centre`, `radX`, and `Nfix`; rational cocompactness of the full flag unipotent radical `NFlag` ($N$) itself is proved in `radicals_cocompact`. Both are now included and traced.
2. **Downstream compactness & `R_B` product statements:** Downstream sections (`P6_S6_c.tex`, `P6_S6_d.tex`) cite `\cref{res:P4.S3.R13c}` for compactness of $[R_J]$ / $[R_B]$ when $[\U(S_0)]$ / $[\U(A)]$ is compact, and for both $R_J$ and $R_B$ semidirect fundamental domains and iterated integrals; all of these are explicitly included in parts (a) and (b).
3. **Relocated consumer root:** `GlobalTheory.UnfBessel.unfBF_of_parts` in blueprint's `lean_roots` is actually the unfolding consumer proved in `P6.S6.R18` (`P6_S6_c.tex`), not part of `P4.S3.R13c`; omitted from `\Lean{...}`.
4. **Blueprint part (e) hypothesis:** Blueprint's `statement_sketch` mentions "a polynomial height bound", whereas `GlobalTheory.fubini_compact_quotient` assumes only a uniform bound $M_0$ on $\int_X\abs{\Phi(h,\xi)}\,d\nu_X(\xi)$ over compact subsets $C\subset H$ (matched to Lean).

### Extra / Unused Dependencies
- Uses `P3.S4.R01a` (a) for hermitian space data; `P3.S4.R02` in blueprint `deps` is not needed directly.

### STATEMENT PASS (`P4.S3.R13c`, Ready C)
| Lean identifier / predicate | Mathematical unfolding |
|---|---|
| `HypDec S S₀ ρ`, `OrthDec S₀ A L` | Hyperbolic decomposition $e,e',i_0$ of index $\rho$ and orthogonal split $S_0=A\oplus L$ |
| `flagN`, `centre`, `radX`, `Nfix` | Flag unipotent radical $N$, centre $N_C$, single-step radical $\mathrm{rad}_X$, partial fixator $N_{\mathrm{fix},\ell}$ |
| `jacGrp`, `besGrp`, `emb0`, `embA`, `Rgrp (rat e)` | Jacobi and Bessel subgroups $R_J=N\cdot\iota_J(\U(S_0)(\A_F))$ and $R_B=N\cdot\iota_B(\U(A)(\A_F))$; flag stabiliser $R(e)$ |
| `semiMeas`, `IsFundamentalDomain`, `AbsConv` | Pushforward product Haar measure $\mu_{R_J}$ on $R_J$, measurable fundamental domain $\mathcal R=\mathcal N\cdot\iota_J(\mathcal F_0)$, and iterated Fubini integrability |
| `IsQuotIntL1` | Quotient integrability over $R\backslash G$: $\exists\widetilde F\in L^1(G,\mu_G)$ whose $R$-orbit integral equals $\int_{\mathcal R}F(yh)\,d\mu_R(y)$ and total integral equals $\int_{\mathcal B}F\,d\mu_G$ |

---

## Unit 5: `P4.S3.R14` (`\Origin{F}`)

### Lean Declarations Read
- `PROOF-READ`:
  - `PositivityTheory.Rg.Rsw.resCore` (`Development/WeilBound/RepresentationTheoryGL/RegularisedSiegelWeil/ThetaIdempotents/ThetaCoefficients/ResCore.lean:44-65`, with all 52 direct deps listed)
  - `PositivityTheory.Rg.Rsw.L.resCore` (`.../SingularNullSets/LResCore.lean:25-134`)
  - `PositivityTheory.Rg.Rsw.L.cutLow`, `LCutLow.cutR_lev`, `LCutLow.vanish_at` (`.../SingularNullSets/LCutLow.lean:1-97`)
  - `GlobalTheory.HeckeCharsOfSquare.resEta_of_mod` (`.../GridHeckeCharactersExist.lean:33-37`)
  - `GlobalTheory.FundDomDiscrete.exists_fundDom`, `exists_isFundamentalDomain` (`.../ExistsIsFundamentalDomain.lean:95-115`)
  - `PositivityTheory.Rg.Rsw.L.wa1` / `WeakApproximationFinitePlace` (`.../WeakApproximationFinitePlace.lean`, all 367 lines read earlier; checked signature of `wa1`)
- `STATEMENT-READ`:
  - `PositivityTheory.Rg.Rsw.ResCore` (`.../HasLevel.lean:19-33`), `HasLevel` (`HasLevel.lean`), `IsHt`, `IsCont`, `IsRad`, `cf`, `Maps` (`.../MapsExist.lean:18-65`)
  - `PositivityTheory.Rg.Rsw.L.cutId` (`.../LCutId.lean:19-160`, structure inspected)
  - Ledger entry points verified in index: `PositivityTheory.Rg.Rsw.polar` (`SphBound.lean:36-38`), `PositivityTheory.Rg.Rsw.cfFJ` (`SphBound.lean:31`), `cfRel` (`LCfRel.lean:75-163`), `cfInv`, `idemEx`, `goodEv`, `bumpEx`, `major`, `wMaj`, `fixW`, `fixTh`, `GlobalTheory.CompanionTheory.Jp.jPos_of_idemEx`, `thBdd`, `fourierPt`, `wa1`, `PositivityTheory.Rg.Rsw.Cell.muCell`, `fibEx`, `partFT`, `GlobalTheory.CompanionTheory.RCellP.rcell`, `posExt`, `approxId`, `PositivityTheory.Rg.Rsw.Em.eisMeas`, `nullSing`, `GlobalTheory.CompanionTheory.RgTrans.idemEx_trans`, `GlobalTheory.CompanionTheory.OrbUniq.uniq_of_trans`, `GlobalTheory.CompanionTheory.RswNoFrame.noFrame`, `GlobalTheory.CompanionTheory.ColumnSplitting.main`, `muId`, `GlobalTheory.CompanionTheory.RkCoef.target`, `thProd`, `rowTotal`, `ikSch`, `ikEq2`, `thCoef`.

### Disagreements Between Blueprint Sketch/Note and Lean
1. **Origin correction (`\Origin{R}` -> `\Origin{F}`):** Blueprint tagged `P4.S3.R14` as `[Origin R | Mode reduce]` citing `A.5.7`. Inspection of Lean shows that `PositivityTheory.Rg.Rsw.ResCore` (`resCore` / `L.resCore`) is proved completely internally via finite-place Hecke cutoffs, polar Fourier--Jacobi rank bounds, and Hermitian cell measures, without assuming `K_\infty`-finiteness on $\Phi$ or full archimedean regularity (and without citing Kudla--Rallis/Ichino `A.5.7`). Accordingly the unit is written with `\Origin{F}`, explaining its relation to `\cref{res:A.5.7}` and delegating the deep internal sub-theorems to `\cref{res:P4.S3.R14.ledger}`.
2. **Non-belonging roots excluded:** Blueprint `lean_roots` mixed in `SimplePole`, `DownNe`, `downNe_k_of_hypotheses'` (which belong to `P6.S4.R04`) and `LiftInj`, `TypeNZ` (which belong to `P6.S4.R05`, as already flagged in blueprint's note). Those roots were excluded from `P4.S3.R14`'s `\Lean{...}` line. Likewise `GlobalTheory.CompanionTheory.ColumnSplitting.main` is an internal child of `cutId`/`resCore`, noted in `res:P4.S3.R14.ledger`.
3. **False-positive dependency:** `A.2.2` (Siegel's lower bound for $L(1,\chi)$) in blueprint's `deps` is unused and unrelated.
4. **Static-index quirk in `LCfRel.lean`:** Due to an early `end LCfRel` on line 72 of `LCfRel.lean`, `cfRel` is indexed at root (`cfRel`, lines 75-163) in `rhq.py` rather than under `PositivityTheory.Rg.Rsw.L.cfRel`, even though `ResCore.lean` brings it in cleanly. Recorded explicitly with exact file path in `res:P4.S3.R14.ledger`.
5. **Exact rank & parity hypotheses of `ResCore`:** Notice `ResCore` requires $1\le\rk W<\mathsf t$, $\rk W+2<2\mathsf t$, $\mathsf n=\rk W+\mathsf t$, $\chi|_{\A_F^\times}=\eta^{\rk W}$ (`HasLevel.lean:20-22`), and $\Phi$ arbitrary Schwartz--Bruhat with arbitrary open-level $U_H$ on $H$ (`HasLevel`).

### Extra / Unused Dependencies
- Uses `P3.S4.R01a`, `P4.S1.R01`--`R03`, `P4.S3.R13.L1`, `P4.S3.R13c`, `A.5.7` (comparative reference only, `RefCheck pending`). Unused blueprint `deps`: `A.2.2`, `P3.S1.R01`, `P3.S1.R19`, `P4.S3.R11d`, `P4.S3.R13a`, `P4.S3.R13b`, `A.4.3`, `A.5.1`, `A.8.6` (except where internal Hecke-cutoff sub-cones in Ledger may touch local/finite-field/Hausdorff tools).

### STATEMENT PASS (`P4.S3.R14`, Ready C)
| Lean identifier / predicate | Mathematical unfolding |
|---|---|
| `Nonempty (HypDec B W t)` | Hyperbolic decomposition of index $\mathsf t$ ($i_0\colon W\hookrightarrow B$ and isotropic $\mathsf t$-frames $(e,e')$, $\rk B=\rk W+2\mathsf t$) |
| `IsHt H`, `HasLevel H` | Continuous positive Siegel height $H(pg)=\abs{\det a_P(p)}_{\A_E}H(g)$ invariant on the right under some open subgroup $U_H\le G_{\mathrm{std},\mathsf n}(\A_{F,f})$ |
| `IsCont H φ (t/2) U d E σ` | Meromorphic continuation datum: open right domain $\Omega\ni s_0=\mathsf t/2$, $P\in\C[z]\setminus\{0\}$, $\sigma_1\in\R$, continuous left $G_{\mathrm{std},\mathsf n}(F)$-invariant $\mathcal E(z,g)$ holomorphic in $z\in\Omega$ agreeing with $P(z)E_{\mathrm{std}}(g,z;\phi_z)$ on $\re z>\sigma_1$ |
| `IsRad U d (t/2) ε`, `cf d E (t/2) ε k` | Radius $\rho_0>0$ with $\overline{B}(s_0,\rho_0)\subseteq\Omega$ and $P\ne 0$ on punctured $\overline{B}(s_0,\rho_0)$; contour integral Laurent coefficient $\mathrm{cf}_\ell$ of order $-\ell$ at $s_0=\mathsf t/2$ |
| `ResCore` conclusions | $\mathrm{cf}_\ell\equiv 0$ for $\ell\ge 2$; for finite $(X,\pi)$, measurable $c_X$ with compact closure and $\kappa\in L^1(X,\pi)$, vanishing of $\int_X\vartheta_{\Weil_W}(c_X(\xi),h;\Psi)\kappa(\xi)\,d\pi(\xi)$ for all $\Psi,h$ implies $\int_X\mathrm{cf}_1(c_X(\xi))\kappa(\xi)\,d\pi(\xi)=0$ |

---

## DELEGATED TO THE FORMALIZATION (`\LeanRef`, 19 pointers)

Every `\LeanRef` in `P4_S3_b.tex` corresponds to a routine verification whose signature (`sig`) and implementation proof were inspected:

1. `P4_S3_b.tex:48` — `GlobalTheory.T.integrable_standardPair_theta_weilRange` (`STATEMENT-READ` wrapper; impl `GlobalTheory.StdThetaInt.integrable_theta` `PROOF-READ`): Routine measurability and $L^1$ integrability transfer from Weil's convergence theorem (\cref{res:P4.S1.R05} / \cref{res:A.5.2}) to the standard unitary pair.
2. `P4_S3_b.tex:50` — `GlobalTheory.StdUnn.SiegelLaw.value_zero_parabolic` (`PROOF-READ`, `ValueZeroParabolic.lean:17-28`): Direct 12-line algebraic verification of the parabolic transformation law at $y=0$ from axioms~(i)--(ii) (`levi` and `unip`).
3. `P4_S3_b.tex:50` — `GlobalTheory.StdUnn.LeftInvSect.leftInv_sect` (`PROOF-READ`): Direct 19-line algebraic check of left $(P_{\mathrm{std}}\cap G_{\mathrm{std},\mathsf n})(F)$-invariance using product formulas ($\abs{\det\alpha}_{\A_E}=1$, $\chi(\det\alpha)=1$) and the Weil representation formulas at $y=0$.
4. `P4_S3_b.tex:50` — `GlobalTheory.StdUnn.PolesModel.cosetConv_stdSec` (`PROOF-READ`): Routine 15-line application of Godement's spherical convergence criterion (\cref{res:P4.S2.R02} / \cref{res:A.5.3}) using height continuity.
5. `P4_S3_b.tex:69` — `GlobalTheory.T.mem_doublingSiegelParabolic_iff_chart_mem_siegelUnn` (`STATEMENT-READ` wrapper; impl `mem_siegel_iff_chart_mem_P` `PROOF-READ`): Routine matrix/subspace unfolding identifying $P_A$ with $P_{\mathrm{std}}$ via the chart $\kappa$.
6. `P4_S3_b.tex:69` — `GlobalTheory.T.standardUnitaryChart_mem_rational_iff` (`STATEMENT-READ` wrapper; impl `chart_mem_GF_iff` `PROOF-READ`): Routine rational-matrix conjugation identity identifying $E$-rational points across $\kappa$.
7. `P4_S3_b.tex:73` — `GlobalTheory.T.standardUnitaryHeight_isSiegelHeightFunction` (`STATEMENT-READ` wrapper; impl `isHeight_hgtStd` `PROOF-READ`): Direct 15-line algebraic calculation verifying $H_{\mathrm{std}}(p_1\varkappa')=\abs{\det a_P(p_1)}_{\A_E}$.
8. `P4_S3_b.tex:75` — `GlobalTheory.T.isHeckeChar_restrictionEta_inv` (`STATEMENT-READ` wrapper; impl `isHeckeChar_resEta_inv` `PROOF-READ`): Routine 4-line inversion check $(\chi_B^{-1})|_{\A_F^\times}=\eta^{\mathsf m}$.
9. `P4_S3_b.tex:87` — `GlobalTheory.T.cosetSum_along_mulEquiv_subgroups` (`STATEMENT-READ` wrapper; impl `cosetSum_along_mulEquiv` `PROOF-READ`): Routine transport of left-invariant coset sums and absolute convergence across a group isomorphism.
10. `P4_S3_b.tex:87` — `GlobalTheory.T.holomorphicContinuationValue_nnrealPow_factor` (`STATEMENT-READ` wrapper; impl `holValueAt_npow_sub_mul` `PROOF-READ`): Routine 12-line calculation multiplying a meromorphic germ by the entire factor $r^{s_0-s}$ equal to $1$ at $s_0$.
11. `P4_S3_b.tex:118` — `GlobalTheory.CartanFockDeg.om_keeps_fockDeg` (`PROOF-READ`): Routine 25-line commutator induction moving iterated Fock annihilation operators across $\Weil_{\mathrm d}(\varkappa,1)$ when $\varkappa_\infty$ commutes with $s_{\mathrm d}$.
12. `P4_S3_b.tex:149` — `GlobalTheory.Eis.SphConv.eisValueAt_flat` (`PROOF-READ`): Routine 4-line verification that a flat Eisenstein series holomorphic at $s_0$ ($\re s_0>\mathsf n/2$) has holomorphic value equal to $E(g,s_0;\phi_\varphi)$.
13. `P4_S3_b.tex:206` — `GlobalTheory.T.exists_height_doublingEmbedding_le_pow_mul_heights` (`STATEMENT-READ` wrapper; impl `height_io_bound` / `height_io_le_mul` `PROOF-READ`): Direct 7-line height estimate from block-diagonal matrix height submultiplicativity.
14. `P4_S3_b.tex:206` — `GlobalTheory.T.exists_integrable_bound_doubling_integrand_quotient` (`STATEMENT-READ` wrapper; impl `exists_integrable_bound_dblIntegrandQ` `PROOF-READ`): Direct quotient-height majorisation combining polynomial growth of $E'$ with rapid decay of $F_1,F_2$ (\cref{res:A.6.3}).
15. `P4_S3_b.tex:303` — `GlobalTheory.Unf.vol_fund_lt_top` (`PROOF-READ`): Routine 16-line measure covering inequality showing $\mu_0(\mathcal F_0)<\infty$ when $[\U(S_0)]$ is compact.
16. `P4_S3_b.tex:303` — `GlobalTheory.Unf.jac_bound` (`PROOF-READ`): Routine 29-line compactness bound showing continuous left $\Gamma_J$-invariant functions are bounded on $R_J$-translates.
17. `P4_S3_b.tex:356` — `GlobalTheory.HeckeCharsOfSquare.resEta_of_mod` (`PROOF-READ`): Routine 4-line parity calculation $\eta^{\rk W}=\eta^{\rk B}$ from $\rk B=\rk W+2\mathsf t$.
18. `P4_S3_b.tex:376` — `PositivityTheory.Rg.Rsw.L.LCutLow.cutR_lev` (`PROOF-READ`): Routine 7-line conjugation bookkeeping giving right open-subgroup invariance of $\mathrm{cut}_C F$ from $K_v$-invariance of $F$.
19. `P4_S3_b.tex:383` — `GlobalTheory.FundDomDiscrete.exists_fundDom` (`PROOF-READ`): Routine 13-line existence of a measurable fundamental domain $\mathcal F_W\subset\U(W)(\A_F)$ from `P4.S3.R13c` (c).

---

## LEDGER ENTRIES

- **`res:P4.S3.R13.L2.ledger`:** Records the 13 internal Schr\"odinger-chart, parabolic-conjugation, Weyl-law, Fock-degree and pointwise flat-section/theta-kernel transport lemmas inside `GlobalTheory.StdUnn.sw_doubled_of_std` checked at statement level only (`GlobalTheory.T.exists_standardUnitaryChart_doubledSpace`, `exists_siegel_parabolic_conj_doubled_compact`, `shiftedAdditiveCharacter_archimedeanParameters`, `compactCommuting_cartanInvolution_moved_standard`, `exists_weilDatum_transport_schwartzBruhat_standard`, `transportedSchrodinger_standardLeviAction`, `transportedSchrodinger_siegelUnipotentAction`, `weyl_formula_standardUnitaryGroup_weilDatum`, `isPolynomialFockThetaVector_weilOperator_cartan`, `schroedingerFunction_fockVector_polynomial_gaussian`, `schrodingerTheta_eq_schwartzBruhat`, `thetaKernel_eq_tsum_schrodingerFunction`, `doubledFlatSection_eq_translate_standardSection`).
- **`res:P4.S3.R13.L3.ledger`:** Records the 6 analytic Sobolev-approximation, uniform Sobolev-seminorm bound, reproducing-kernel, and finite-dimensional section-space inputs inside `UpperTheory.Lit.Rallis.SiegelWeilFinite.siegelWeil_kFin` checked at statement level only (`exists_continuous_kernel_reproducing_finite_vector`, `weighted_integral_mem_span_of_finiteDimensional_orbit`, `exists_finiteDimensional_space_of_siegelWeilSections`, `thetaFun_approx_by_fockVectors_of_cartanInvolutions`, `siegelWeilSection_bounded_by_sobolevSeminorm`, `absThetaIntegral_le_sobolevSeminorm`).
- **`res:P4.S3.R13.ledger`:** Records the non-reconstructed $K$-finiteness/continuity sub-theorems in `P4.S3.R13.L1` (`fock_mem_degenerate` calling `fockVector_schrodingerModel_isKFinite` and `continuous_weilSchrodinger_standardUnn_eval_zero`; `value_zero_parabolic` is cited directly as a routine `\LeanRef` in `L1`) and the three statement-level inputs in `P4.S3.R13` (c) for $\mathsf m>2\mathsf n$ (`adelicIwasawa_doubledGroup_selfDualLattice`, `fock_vector_finite_under_compact_commuting_cartan`, `doublingSiegelWeilSection_mem_degeneratePrincipalSeries`). (Plus note on the unreduced alternative internal proof of `P4.S3.R13.L1` in `PositivityTheory.SiegelWeilCoefficients.lit` / `PositivityTheory.Rg.Sw.Glob.top7`.)
- **`res:P4.S3.R13c.ledger`:** Records the non-reconstructed closedness, cocompactness of $N_C,\mathrm{rad}_X$, semidirect projection, and conjugation-unimodularity inputs (`jacGrp_isClosed`, `besGrp_isClosed`, `map_conj_smallerUnitary_flagUnipotent_haar`, plus coordinate closedness/cocompactness steps inside `flag_subgroups_closed_normal_cocompact` and `jacGrp_besGrp_haar`).
- **`res:P4.S3.R14.ledger`:** Records the 35 internal sub-theorems of `PositivityTheory.Rg.Rsw.L.resCore` / `PositivityTheory.Rg.Rsw.resCore` across (i) polar-rank & Fourier--Jacobi bounds (`polar`, `cfFJ`, `cfRel` in `LCfRel.lean`, `cfInv`), (ii) Hecke cutoff operator & level invariance (`idemEx`, `goodEv`, `bumpEx`, `major`, `wMaj`, `fixW`, `fixTh`, `jPos_of_idemEx`, `thBdd`, `fourierPt`, `wa1`), and (iii) cell measures, column splitting & residue identification (`muCell`, `fibEx`, `partFT`, `rcell`, `posExt`, `approxId`, `eisMeas`, `nullSing`, `idemEx_trans`, `uniq_of_trans`, `noFrame`, `ColumnSplitting.main`, `muId`, `RkCoef.target`, `thProd`, `rowTotal`, `ikSch`, `ikEq2`, `thCoef`, `cutId`).
- **Pending citation checks (`RefCheck pending`):** Owned by `P15_S5` (Appendix A): exact theorem numbers for `\cref{res:A.5.5}` (Ichino 2007), `\cref{res:A.5.7}` (Kudla--Rallis 1994, Ichino 2004), and `\cref{res:A.5.8}` (Piatetski-Shapiro--Rallis 1987, Li 1992, Lapid--Rallis 2005).

---

## REVIEW RESPONSES

All findings reported in `E:/Riemann Hypothesis/paper/tex/reviews/P4_S3_b.review.md` were addressed in place in `P4_S3_b.tex` and re-verified against Lean and `build_section.py --name P4_S3_b`:

1. **`Conventions` (`P4_S3_b.tex:7`, major):** Fixed the ambient standard additive character $\mathbf e\colon\A_F/F\to S^1$ to sign $-1$ ($\mathbf e_\infty(y)=\exp(-2\pi i\sum_{\tau\in\Sigma}\theta_\tau(y))$, matching `IsStdChar D ψ (-1)` in `IsWeilDatumO`), while keeping general `IsCharAF` characters locally in `R13.L1` and `R14`.
2. **`P4.S3.R13.L1` (`major` / `WRONG`):** Fixed `lower-block ... upper quotient block` to **upper-block** isotropic subspace $E^{\mathsf n}\oplus 0\subset E^{2\mathsf n}$ acted on directly by $a_P(p)\in\GL_{\mathsf n}(\A_E)$ (matching `upperHalf` and `blkA`); introduced arbitrary non-trivial continuous $\mathbf e'\colon\A_F/F\to S^1$ (`IsCharAF`, $(\ell_\tau)\in\R^\Sigma$) in both statement and proof; wrote $P_{\mathrm{std}}(F):=P_{\mathrm{std}}\cap G_{\mathrm{std},\mathsf n}(F)$; promoted `ValueZeroParabolic` (12 lines) to a routine `\LeanRef` in the proof.
3. **`P4.S3.R13.L2` (`minor` / `DEVIATION`):** Clarified Fock annihilation phrasing ("every $N$-fold composition for some $N\in\N$"); replaced `$dh$` with `$d\bar{\mathrm m}_B(h)$`; renamed C.1-reserved `q_0 -> p_1` in Step 1; clarified $\mathbf e'$ is a non-trivial continuous character (`IsCharAF`) and explicitly introduced the CM imaginary generator $\xi_0\in E^\times$ in Step 2.
4. **`P4.S3.R13.L3` (`minor` / `DEVIATION`):** Recalled $\theta$ and theta-function regularity explicitly from `Conventions` and `P4.S1.R03`/`R04` and noted `(a)` comes from Weil convergence while `(b)` matches `siegelWeil_convergent_range_kFinite_thetaFun`.
5. **`P4.S3.R13` (`minor` / `DEVIATION`):** Explicitly quantified Cartan involutions $(s_{\mathrm d},s_B)$, $g\in\U(A\oplus -A)(\A_F)$, and $\re z>\mathsf n/2$ in `(a)` and `(c)`, replaced `$dh$` with `$d\bar{\mathrm m}_B(h)$`, and removed `value_zero_parabolic` from `res:P4.S3.R13.ledger` (now `\LeanRef`).
6. **`P4.S3.R13a` (`major` / `WRONG`):** Clarified $c_{V,\tau}^* J_{p^+_\tau,p^-_\tau} c_{V,\tau}=G_{V,\tau}$, `K_\infty(c_V)`, and global meromorphic continuation of $Z$ (removing "(in the right-domain sense)" in `(a)(iii)`); corrected `(b)` into `(b)(i)` (`Unfold0` for totally definite hermitian or skew-hermitian $Y$) and `(b)(ii)` (`dblW` for an arbitrary dual pair $(X,W)$ over $E/F$, doubling $W$ with Siegel character $\chi_X$, Schwartz--Bruhat `boxFun` $(\Phi_1\boxtimes\overline{\Phi_2})(y_1,y_2)=\Phi_1(y_1)\overline{\Phi_2(y_2)}$, and exact $\chi_X(\det h_2)^{-1}\theta_{\mathrm{sum}}(\dots)=\vartheta_{\Weil}(g,h_1;\Phi_1)\overline{\vartheta_{\Weil}(g,h_2;\Phi_2)}$ plus $\Weil_{\mathrm d}$ action identity).
7. **`P4.S3.R13b` (`blocker` / `WRONG`):**
   - Removed raw Lean identifier `UnramDoublingInert` from the proposition statement and stated `UnramDoublingInert` mathematically in `(b)(i)`--`(ii)` (including arbitrary $N_L\ge 2$, $\U_{\mathsf a}(L,\sigma):=\U(J_{\mathrm{anti},\mathsf a})(L,\sigma)$, right $K_D$-invariance, both `closedForm` and `stdL / dFac`, and unconditional $\mathsf a\le 1$ value $1$).
   - Removed the leaked internal witness $-\log_{N(v)}\delta-\mathsf a/2$ from `(a)` and separated `UnramifiedDoublingGL` as its own clean sub-assertion with existential $s_0\in\R$.
   - Removed the spurious $2\notin\fp_v$ condition on inert places from `(b)` (and "odd" from the proof), allowed $\mathsf a\in\N$, and replaced "admissible smooth representation" with the exact `IsSphCoef` $\C$-representation hypothesis.
   - Replaced "integral at $v$" in `(c)` (`EulerProd`) with `g_v=1` (`OffAt v g`), added the explicit `LocUnr` statement ($c_v\equiv 1$, $\chi|_{\A_F^\times}=1$, $\re z>\mathsf a/2$, good base datum, right $K$-invariance at $v$), and added `GlobalTheory.ThK.Dbl.eulerProd` to `\Lean`.
8. **`P4.S3.R13c` (`major` / `WRONG`):** Fixed `n_B(\beta)` on $e'$ to include the quadratic term $-\tfrac12 e\beta G_{S_0}^{-1}\beta^*$; replaced `Let (F,E) be a CM datum` with `Assume the setting above` (with explicit note linking $\U(S)(E)=\U(S)(F)$); cleaned `M(\A_F)` -> `M` in `(a)`; renamed C.1-reserved `g_u -> g_U`, `k_N -> \varkappa_N`, `p_0 -> \pi_0`, `j_0 -> \iota_0`.
9. **`P4.S3.R14` (`minor` / `DEVIATION`):** Allowed an arbitrary non-trivial continuous unitary additive character $\mathbf e'\colon\A_F/F\to S^1$ (`IsCharAF`); added explicit Lean `tsum` totality specification for $E_{\mathrm{std}}(g,z;\phi_z)$ on $\re z>\sigma_1$ (set to $0$ where not unconditionally summable); placed `PositivityTheory.Rg.Rsw.resCore` first on `\Lean`; clarified `e_S=(1_\infty,\mathbf 1_S)\in\A_E` in proof Step 1.
10. **Build & hygiene after final edit:** Recompiled via `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P4_S3_b.tex" --name P4_S3_b` -> `OK P4_S3_b pages=25`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 0pt)`. Every `\LeanRef` (19/19), `\Lean` line item (66/66), proof/ledger `\texttt` declaration name (all 114), and `\cref` target (25/25) verified cleanly.


---

## CLOSURE (closing editor, job P4_S3_b, 2026-11-30)

Ledger remarks before: 5 (43 items). After: 1 (`res:P4.S3.R14.ledger`, rewritten to three open inputs (A)-(C)). The four resolved remarks keep their labels as ordinary remarks (titles changed). Build `P4_S3_b_close`: OK, 34 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; all 19 distinct undefined references are labels of other files present in `label_index.tsv`. All 177 Lean names printed in the file exist in the index, except `PositivityTheory.Rg.Rsw.L.cfRel`, which the index lists as root-level `cfRel` (`LCfRel.lean:75-163`) because `end LCfRel` closes only the innermost of the namespaces opened by `namespace PositivityTheory.Rg.Rsw.L.LCfRel`; the real name is the namespaced one.

New results (all `\Origin{F}`): `res:P4.S3.R13.L4` (chart and parabolic conjugator), `res:P4.S3.R13.L5` (Schrodinger functions killed by iterated annihilation operators), `res:P4.S3.R13.L6` (Fock vectors finite under compact groups commuting with the Cartan involution), `res:P4.S3.R13.L7` (Siegel-Weil sections of K-hat-finite theta functions), `res:P4.S3.R14.L1` (cutoff relation for polar coefficients). No existing printed statement was changed.

### res:P4.S3.R13.L2.ledger (13 items)
| item | kind | Lean read | action |
|---|---|---|---|
| chart existence `exists_standardUnitaryChart_doubledSpace` | (3) | sig; impl `GlobalTheory.StdUnn.chart_exists` PROOF-READ; `IsChart`, `Tm`, `dblDec` read | `res:P4.S3.R13.L4`(a): T_mu=(e, mu e'), T*GT = mu J_std written; pointer |
| parabolic conjugator `exists_siegel_parabolic_conj_doubled_compact` | (4) | impl `GlobalTheory.StdUnn.ConjElt.exists_isConj` PROOF-READ; `Frame.exists_frame_ring` PROOF-READ (`frm`, `frmInv`); `Conj.isConj_of_frame` STATEMENT-READ; `SkewNorm.exists_skew_norm_mul_unit` PROOF-READ (partly), `SkewNorm.exists_norm_eq` PROOF-READ; `exists_halfData` PROOF-READ; `exists_scal_real` PROOF-READ; `exists_isLatticeFrame_bc_eq` PROOF-READ; `ScalData`, `HalfData`, `IsConj`, `Khat`, `K` read | written as `res:P4.S3.R13.L4`(b): scalar data, explicit frame M = u[[I, eps t K],[I, -eps tbar K]], conjugator p = diag(b,b) M T_mu^{-1}; block identities checked by hand |
| shifted parameters `shiftedAdditiveCharacter_archimedeanParameters` | (3) | sig | pointer in Step 2 |
| moved Cartan involution `compactCommuting_cartanInvolution_moved_standard` | (3) | sig; `IsStdInv`, `stdInv` read | pointer in Step 2; relation s' p^{-1} = p^{-1} s_d stated |
| transport existence `exists_weilDatum_transport_schwartzBruhat_standard` | (2) | sig; impl `exists_transport_std` PROOF-READ; `IsTransport` read | classical model change (remark (1)); pointer |
| Levi law `transportedSchrodinger_standardLeviAction` | (3) | sig | pointer |
| unipotent law `transportedSchrodinger_siegelUnipotentAction` | (3) | sig | pointer |
| Weyl law `weyl_formula_standardUnitaryGroup_weilDatum` | (3) | sig | `res:A.5.1`(b) + pointer (constant 1 for covolume-one measure) |
| Fock preservation `isPolynomialFockThetaVector_weilOperator_cartan` | (3) | sig | pointer (same argument as `om_keeps_fockDeg`) |
| Fock image `schroedingerFunction_fockVector_polynomial_gaussian` | (4) | impl `GlobalTheory.StdUnn.sch_mem_fockA` PROOF-READ; definitions `annS`, `linF` read; `adelicSchwartz_slice_polynomial_gaussian_of_annihilated`, `mem_fockSpace_of_polynomial_gaussian_slices`, `annihilationOperator_schroedingerFunctions_doubledPair` STATEMENT-READ | written as `res:P4.S3.R13.L5` (a_{tau,X} = gamma d gamma^{-1}, so Phi/gamma is polynomial) and Step 3 |
| Schrodinger bijection `schrodingerTheta_eq_schwartzBruhat` | (2) | impl `GlobalTheory.SchSchwartzAll.schSchwartz` PROOF-READ (assembly); definitions `sch`, `mixS` read | classical (Weil 1964; Mumford, Tata Lectures on Theta III, Ch. I), remark (1) + pointer; Appendix A request 1 |
| theta kernel `thetaKernel_eq_tsum_schrodingerFunction` | (2) | impl `GlobalTheory.StdUnn.thetaKO_eq_tsum_sch` PROOF-READ | classical compatibility of theta distributions; Step 4 rewritten; pointer |
| flat section `doubledFlatSection_eq_translate_standardSection` | (3) | sig | Step 4: h(g) = abs(det a_P(p))^{-1} H_std(kappa(gp)) written; pointer |

### res:P4.S3.R13.L3.ledger (6 items)
| item | kind | Lean read | action |
|---|---|---|---|
| reproducing kernel `exists_continuous_kernel_reproducing_finite_vector` | (2) | sig | Peter-Weyl, `res:A.6.7`(b); kernel sum dim(rho) conj(chi_rho); pointer |
| weighted integral in span | (3) | sig | pointer |
| finite-dimensional X_0 | (3) | sig | one-sentence reason (law + restriction to K-hat); pointer |
| Sobolev approximation `thetaFun_approx_by_fockVectors_of_cartanInvolutions` | (2) | sig; impl `FockDensCart.fockDense_cart` PROOF-READ; `sobO`, `thetaLevel` read | Hermite density (Reed-Simon I, Ch. V) through the model change; text corrected: the approximants have the same level U as phi (old text: "Schwartz-seminorm open neighbourhood U of phi", not what the Lean says) |
| SW-section Sobolev bound | (3) | sig; impl `ThetaDens.swSec_sobBdd` PROOF-READ | routine estimate written; pointer |
| theta-integral Sobolev bound | (2) | sig | `res:A.5.4`(a), `res:A.5.2`; pointer (proved from scratch in the formalization) |

### res:P4.S3.R13.ledger (5 items)
| item | kind | Lean read | action |
|---|---|---|---|
| K_std-finiteness of Schrodinger Fock vectors `fockVector_schrodingerModel_isKFinite` | (2) | sig; impl `StdUnn.KFin.fock_kfinite` PROOF-READ (first 40 lines) | Hermite-function description of K-finite vectors (Folland, Harmonic Analysis in Phase Space, Ch. 4; `res:A.5.1`(d)); pointer; Appendix A request 2 |
| continuity `continuous_weilSchrodinger_standardUnn_eval_zero` | (2) | sig; impl `weilSch_apply_zero_continuous` PROOF-READ | continuity of the Weil representation (`res:A.5.1`); pointer |
| Iwasawa `adelicIwasawa_doubledGroup_selfDualLattice` | (2) | sig; impl `hasIwasawa_KAd_selfDual` PROOF-READ | Iwasawa decomposition (Cartier 1979, Sec. 3; Knapp, Lie Groups Beyond an Introduction, Ch. VI); pointer; Appendix A request 3 |
| Fock finiteness `fock_vector_finite_under_compact_commuting_cartan` | (4) | impl `isKFinVec_of_isFockVec` PROOF-READ; `Level.exists_common_level` PROOF-READ; `FockLevelDim.finiteDimensional_level_degree` PROOF-READ; `fg_vacua` PROOF-READ; `exists_fg_of_words` PROOF-READ; `fg_of_compact` STATEMENT-READ; `norm_le_half` STATEMENT-READ (hypotheses and gauge factor) | written as `res:P4.S3.R13.L6` (common level, degree, induction on N, vacua by a Schwarz-lemma argument; constants checked by hand) |
| SW-section membership `doublingSiegelWeilSection_mem_degeneratePrincipalSeries` | (4) | impl `SwSecMem.swSec_mem_degPS` PROOF-READ; `siegelWeilSection_degeneratePrincipalSeries_law`, `siegelWeilSection_integrable_and_continuous` STATEMENT-READ; fields of `IsWeilDatumO` read | written as `res:P4.S3.R13.L7` |

### res:P4.S3.R13c.ledger (4 items)
| item | kind | Lean read | action |
|---|---|---|---|
| closedness and cocompactness of N_C, rad_X | (3) | `flag_subgroups_closed_normal_cocompact` STATEMENT-READ (proof read by the drafting writer) | sentence (vector groups, compactness of A_E/E per layer) + pointer |
| closedness of R_J, R_B | (3) | `jacGrp_isClosed`, `besGrp_isClosed` STATEMENT-READ | pointers |
| continuous semidirect projections | (3) | explicit formula h' = pi_0 y iota_0 already in the text | one clause |
| conjugation invariance of the Haar measure of N | (3) | `map_conj_smallerUnitary_flagUnipotent_haar` PROOF-READ; `haar_coords`, `map_mul_mt_eq` STATEMENT-READ | argument written (beta -> beta h'^{-1}, module abs(det h')^{-rho} = 1); pointers |

### res:P4.S3.R14.ledger (15 items)
| item | kind | Lean read | action |
|---|---|---|---|
| polar-rank vanishing (`polar`) | (5) | sizes | open item (A) |
| regularity, contour differentiation (`cfFJ`) | (5) | sizes | open item (A); the parts "N_0 exists; cf_l continuous and left invariant" are now proved in the text |
| cutoff relation (`cfRel`) | (4) | definition `CfRel` read; header of `cfRel` read; `IsHt`, `IsLaw`, `IsCont`, `Cut`, `cutR`, `fam`, `HtExist` read | written as `res:P4.S3.R14.L1` |
| invariance of polar coefficients (`cfInv`) | (3) | definition `CfInv` read | sentence (identity theorem + contour integral) + pointer |
| idempotents, good loci, bumps, majorants, invariance away from S (`idemEx`, `goodEv`, `bumpEx`, `major`, `wMaj`, `fixW`, `fixTh`) | (5) | sizes | open item (B) |
| existence of the cutoff (`jPos_of_idemEx`) | (5) | size (390 dominated) | open item (B) |
| continuity and bound of the cut theta kernel (`thBdd`) | (5) | definition `ThBdd` read | open item (B) |
| Fourier completeness (`fourierPt`) | (2) | definition `FourierPt` read | Fourier analysis on Herm_n(A_E)/Herm_n(E) (Weil, Basic Number Theory, Ch. IV); pointer |
| weak approximation at one place (`wa1`) | (2) | definition `WeakApproximationFinitePlace` read | `res:A.4.4`(b) + explicit factorisation; pointer |
| cell and fibre measures (`muCell`, `fibEx`, `partFT`, `rcell`, `posExt`, `approxId`, `eisMeas`) | (5) | sizes | open item (C) |
| null sets, transitivity, uniqueness (`nullSing`, `idemEx_trans`, `uniq_of_trans`, `noFrame`) | (5) | sizes | open item (C) |
| column splitting (`ColumnSplitting.main`) | (5) | size (181) | open item (C) |
| residue functional, rank coefficients (`muId`, `RkCoef.target`, `thProd`, `rowTotal`) | (5) | sizes | open item (C) |
| Schwartz projection (`ikSch`, `ikEq2`, `thCoef`) | (5) | sizes | open item (C) |
| cutoff residue identification (`cutId`) | (5) | structure read by the drafting writer | open item (C) |

Also: the finite measure of F_W is now cited from `res:A.5.4`(b)(i).

### Other closing edits
- `res:P4.S3.R13.L1`, proof of (b): the sentence citing the ledger is replaced by the law (pointer), continuity (classical + pointer) and K_std-finiteness (classical + pointer); the remark on the alternative proof via `top7` now says it is not needed since (c) is `res:A.5.5`.
- Three "ref. to verify" citations (proofs of `res:P4.S3.R13.L1`, `res:P4.S3.R13a`, `res:P4.S3.R13b`) replaced by "see the references there" (the Appendix A entries carry the references).

## DELEGATED TO THE FORMALIZATION (closing edit, new pointers)
Routine (kind (c)):
- `GlobalTheory.T.exists_standardUnitaryChart_doubledSpace` (STATEMENT-READ; impl PROOF-READ): conjugation by the rational matrix T_mu.
- `GlobalTheory.StdUnn.exists_halfData` (PROOF-READ): t with t + tbar = 1 from surjectivity of the trace.
- `GlobalTheory.StdUnn.SkewNorm.exists_norm_eq` (PROOF-READ): the explicit alpha_0 = x^{2N+1} + mu computation, written in the text.
- `GlobalTheory.StdUnn.SkewNorm.exists_skew_norm_mul_unit` (STATEMENT-READ, proof partly read): gluing u, epsilon from alpha_0, eta; idea written in the text.
- `GlobalTheory.T.exists_idele_traceZero_norm_adjust_realComponents` (STATEMENT-READ; impl `exists_scal_real` PROOF-READ): rescaling at the real places.
- `GlobalTheory.StdUnn.exists_isLatticeFrame_bc_eq` (PROOF-READ): gluing a lattice frame with alpha by an idempotent.
- `GlobalTheory.StdUnn.Frame.exists_frame_ring` (PROOF-READ): block-matrix identities for M, M'^{-1}, M*M, verified by hand in the text.
- `GlobalTheory.StdUnn.Conj.isConj_of_frame` (STATEMENT-READ): the conjugacy check, written in the text.
- `GlobalTheory.T.adelicSchwartz_slice_polynomial_gaussian_of_annihilated` (STATEMENT-READ): vanishing N-th derivatives give a polynomial, written.
- `GlobalTheory.T.mem_fockSpace_of_polynomial_gaussian_slices` (STATEMENT-READ): finite sum over cosets of the level.
- `GlobalTheory.T.shiftedAdditiveCharacter_archimedeanParameters` (STATEMENT-READ): archimedean parameter of psi(lambda y).
- `GlobalTheory.T.exists_weilDatum_transport_schwartzBruhat_standard` (STATEMENT-READ; impl PROOF-READ): the transported action defined through the bijection.
- `GlobalTheory.T.transportedSchrodinger_standardLeviAction`, `GlobalTheory.T.transportedSchrodinger_siegelUnipotentAction`, `GlobalTheory.T.weyl_formula_standardUnitaryGroup_weilDatum` (STATEMENT-READ; 6, 12, 19 dominated declarations): Schrodinger-model formulas computed through the intertwiner.
- `GlobalTheory.T.compactCommuting_cartanInvolution_moved_standard` (STATEMENT-READ): conjugating the Cartan involution.
- `GlobalTheory.T.isPolynomialFockThetaVector_weilOperator_cartan` (STATEMENT-READ): same commutation argument as `om_keeps_fockDeg`.
- `GlobalTheory.T.annihilationOperator_schroedingerFunctions_doubledPair` (STATEMENT-READ): intertwining of the annihilation operators by the Heisenberg-action formula for S.
- `GlobalTheory.T.doubledFlatSection_eq_translate_standardSection` (STATEMENT-READ): height and section comparison, written.
- `GlobalTheory.Core.Rk.Level.exists_common_level` (PROOF-READ): tube-lemma common level, written.
- `GlobalTheory.FockLevelDim.exists_fg_of_words` (PROOF-READ): induction on N, written.
- `GlobalTheory.FockLevelDim.norm_le_half` (STATEMENT-READ): one-variable Schwarz lemma with gauge factor, written with explicit constants.
- `GlobalTheory.FockLevelDim.fg_of_compact` (STATEMENT-READ), `GlobalTheory.FockLevelDim.fg_vacua` (PROOF-READ): the finiteness criterion, written.
- `GlobalTheory.T.siegelWeilSection_integrable_and_continuous` (STATEMENT-READ): dominated convergence.
- `GlobalTheory.T.siegelWeilSection_degeneratePrincipalSeries_law` (STATEMENT-READ): Siegel-parabolic formulas of the Weil representation plus a change of variable.
- `UpperTheory.Lit.Rallis.T.weighted_integral_mem_span_of_finiteDimensional_orbit` (STATEMENT-READ): vector integral in a finite-dimensional space.
- `UpperTheory.Lit.Rallis.T.exists_finiteDimensional_space_of_siegelWeilSections` (STATEMENT-READ): restriction to K-hat determines the section.
- `UpperTheory.Lit.Rallis.T.siegelWeilSection_bounded_by_sobolevSeminorm` (STATEMENT-READ; impl PROOF-READ): sup bound and Sobolev embedding.
- `GlobalTheory.Unf.FlagSub.flag_subgroups_closed_normal_cocompact`, `GlobalTheory.jacGrp_isClosed`, `GlobalTheory.BesClosed.besGrp_isClosed` (STATEMENT-READ): closedness in matrix coordinates; cocompactness of vector groups.
- `GlobalTheory.HaarCoords.haar_coords`, `GlobalTheory.AdelicModulus.RowMat.map_mul_mt_eq` (STATEMENT-READ), `GlobalTheory.FlagModulus.map_conj_smallerUnitary_flagUnipotent_haar` (PROOF-READ): product Haar measure in coordinates; the module of beta -> beta h^{-1} is 1.
- `PositivityTheory.Rg.Rsw.L.cfInv` (definition `CfInv` read): invariance of the polar coefficients by the identity theorem.

Classical results proved from scratch in the formalization (kind (b); pointer as allowed by rule (2)):
- `GlobalTheory.T.continuous_weilSchrodinger_standardUnn_eval_zero`, `GlobalTheory.T.fockVector_schrodingerModel_isKFinite` (STATEMENT-READ; impls PROOF-READ): continuity and K-finiteness in the Schrodinger model.
- `GlobalTheory.T.schrodingerTheta_eq_schwartzBruhat`, `GlobalTheory.T.thetaKernel_eq_tsum_schrodingerFunction` (STATEMENT-READ; impls PROOF-READ): change of model from theta functions to Schrodinger functions.
- `GlobalTheory.T.adelicIwasawa_doubledGroup_selfDualLattice` (STATEMENT-READ; impl PROOF-READ): Iwasawa decomposition.
- `UpperTheory.Lit.Rallis.T.exists_continuous_kernel_reproducing_finite_vector` (STATEMENT-READ): Peter-Weyl.
- `UpperTheory.Lit.Rallis.T.thetaFun_approx_by_fockVectors_of_cartanInvolutions` (STATEMENT-READ; wrapper PROOF-READ): density of Fock vectors.
- `UpperTheory.Lit.Rallis.T.absThetaIntegral_le_sobolevSeminorm` (STATEMENT-READ): Weil's convergence in seminorm form.
- `PositivityTheory.Rg.Rsw.L.fourierPt` (definition `FourierPt` read): Fourier completeness on a compact abelian group.
- `PositivityTheory.Rg.Rsw.L.wa1` (definition `WeakApproximationFinitePlace` read): weak approximation at one place.


---

## CLOSURE (PASS 2, closing editor, job P3_S4_a+2)

Ledger remarks before Pass 2: 1 (`res:P4.S3.R14.ledger`, open items (A)--(C) inside `PositivityTheory.Rg.Rsw.resCore`, ~3,990 declarations). After Pass 2: 1 (`res:P4.S3.R14.ledger`, narrowed solely to the deepest leaf sub-inputs of `res:P4.S3.R14.L2`--`L7` and `res:P4.S3.R14`).

### Real arguments added (`res:P4.S3.R14.L2` to `res:P4.S3.R14.L7`, all `\Origin{F}`)
1. **`res:P4.S3.R14.L2`** (*Fourier--Jacobi contour identity and polar-rank bound*): `PROOF-READ` `GlobalTheory.CompanionTheory.CfFJ.cfFJ_of_pcBound` (`FourierJacobiCoefficientOfBound.lean:50-136`, dom=7), `GlobalTheory.CompanionTheory.RswPolar.polar` (`PolarPartIdentity.lean:20-350`, dom=15), `GlobalTheory.CompanionTheory.PoleBound.poleReal` (`PoleReality.lean:139-187`, dom=6), `PositivityTheory.Rg.Rsw.HeckeEta.RightId` (`HeckeEta.lean:13-16`), and `MapsExist.lean` (`Maps`, `IsTh`, `Meas`, `zc`, `pc`, `FJ`, `Wz`, `Rsec`, `IsRho`, `IsResMu`, `CfFJ`, `Polar`, `PcBound`, `PcFc`, `ThTotal`). Proves `CfFJ`, connectedness/identity-theorem transfer across right domains (`rightId`), Laurent-series boundary pole-order criterion (`poleReal`), rank-vanishing criterion, `cf_\ell` rank bounds ($<\mathsf r+1$ for $\ell\ge 1$, $<\mathsf r$ for $\ell\ge 2$), and residue functional identity `FJ_{b_0}(cf_1) = \Lambda_{res}(Rsec_{b_0})`.
2. **`res:P4.S3.R14.L3`** (*Idempotents, generation of off-$S$ congruence subgroups, and boundedness of the cut theta kernel*): `PROOF-READ` `PositivityTheory.Rg.Rsw.L.genK` (`GenK.lean:19-30` & `LGenKI.lean:24-108`, dom=121), `fixW` (`FixW.lean:22-66`, dom=38), `thBdd` (`LThBdd.lean:21-91`, dom=55), `idemEx` (`LIdemEx.lean:100-102`), `goodEv` (`LGoodEv.lean:18-66`). Proves `e_S` properties, eventual `S`-goodness, non-dyadic 4-factor LDU generation of `K_{off}(S)`, `K_{off}(S)`-invariance of `S`-good Schwartz--Bruhat vectors from `WMaj`, and continuity/rational invariance/open-$v$ invariance/uniform compact-$g$ supremum bound/full-rank theta sum formula for the cut theta kernel `\vartheta_{\Weil_W}(\cdot,\cdot;\Psi')`.
3. **`res:P4.S3.R14.L4`** (*Ikeda projection, Weil equivariance, and Fourier coefficients of the theta integral*): `PROOF-READ` `PositivityTheory.Rg.Rsw.L.ikSch` (`LIkSch.lean:31-38`, dom=3), `ikEq2` (`ProjKComm.lean:22-94`, dom=38), `thCoef` (`LThCoef.lean:47-140`, `LThCoefB.lean:21-106`, dom=23). Proves Schwartz preservation and `G_{std,n}`-equivariance of `ikp_I`, finiteness `\mathrm m_W(\mathcal F_W)<\infty` (`res:A.5.4`(b)(i)), continuity of `x \mapsto \Theta_{\mathcal F_W}(x;\Psi)`, and exact evaluation of `\mathrm{fc}_\beta` via character orthogonality and Witt's theorem (`orbit_equiv`).
4. **`res:P4.S3.R14.L5`** (*Orbital measures on the big cell and identification of the residue functional*): `PROOF-READ` `PositivityTheory.Rg.Rsw.L.toS` / `LToS.toS_of` (`ContinuousHermitianInnerSelf.lean:118-134`, dom=36), `GlobalTheory.CompanionTheory.RswNoFrame.noFrame` & `cancel` (`CongrOverOfFrame.lean:173-235, 408-465`, dom=31, using hermitian Hasse principle `\cref{res:A.4.3}`~(d)), `GlobalTheory.CompanionTheory.OrbUniq.uniq_of_trans` (`ExistsEqSmulOfInvariant.lean:228-308`, dom=16), `PositivityTheory.Rg.Rsw.L.muId` & `LMuId.transfer`/`orb_null` (`FromColsSmulApply.lean:23-196`, dom=14).
5. **`res:P4.S3.R14.L6`** (*Rank-$\rk W$ Fourier coefficients of $\mathrm{cf}_1$*): `PROOF-READ` `GlobalTheory.CompanionTheory.RkCoef.target` (`ExtendByZeroHermitianVal.lean:419-539`, dom=28). Proves `eq_of_pairing` from row-product theta completeness, unrepresented rank-$\rk W$ vanishing via diagonal decomposition and Levi shift, and represented rank-$\rk W$ evaluation via rational frame change `x=(x_0\oplus 0)a` and `Weil_B(q_a g)` scaling.
6. **`res:P4.S3.R14.L7`** (*Cutoff residue identification*): `PROOF-READ` `PositivityTheory.Rg.Rsw.L.cutId` (`LCutId.lean:19-160`, dom=22) and `LCutId.omega_fix` (`LCutId_B.lean:19-30`, dom=12). Proves `(cut_C cf_1)(g) = \kappa' \int_{\mathcal F_W} \vartheta_{\Weil_W}(g,h;\Psi') d\mathrm m_W(h)` by comparing Fourier coefficients at $g_v=1$ across `< rk W`, `= rk W`, `> rk W` and extending globally via weak approximation at $v$ (`wa1`).
7. Updated the proof of `res:P4.S3.R14` to invoke `res:P4.S3.R14.L2`--`L7`, and narrowed `res:P4.S3.R14.ledger` strictly to the remaining deeper inputs.

### DELEGATED TO THE FORMALIZATION (Pass 2, new pointers)
1. `PositivityTheory.Rg.Rsw.L.idemEx` (`PROOF-READ`, `LIdemEx.lean:100-102`, dom=1): routine idempotent construction $e_S=(1_\infty,\mathbf 1_S)$ and involution check.
2. `PositivityTheory.Rg.Rsw.L.goodEv` (`PROOF-READ`, `LGoodEv.lean:18-66`, dom=24): routine finite-place pure-tensor support check giving $S$-goodness of Schwartz--Bruhat functions.
3. `PositivityTheory.Rg.Rsw.L.LThBdd.fix_open` (`PROOF-READ`, `LThBddC.lean:132-144`, dom=2): routine finite conjugation of $K_v$ by $n_B(\mathcal S_C)$ giving an open $v$-stabiliser $U_2$ of $\Psi'$.
4. `PositivityTheory.Rg.Rsw.L.LThBdd.omega_cut` (`PROOF-READ`, `LThBddC.lean:29-43`, dom=2): routine commutation of $g$ ($g_v=1$) with $n_B(y)$ ($y\in\mathcal S_C$) and unipotent Schr\"odinger evaluation.
5. `PositivityTheory.Rg.Rsw.L.LThBdd.theta_nb` (`PROOF-READ`, `LThBddC.lean:103-131`, dom=1): routine cancellation of rank-$<\rk W$ terms in the theta sum of $\Psi'$ via cutoff annihilation and $K_v$-invariance.
6. `PositivityTheory.Rg.Rsw.L.LCutId.rank_gram_le` (`PROOF-READ`, `LCutId_B.lean:38-40`, dom=1): routine 1-line matrix rank inequality $\rk(\xi^*G_W\xi)\le\rk\xi$.
7. `GlobalTheory.T.compactAverageSchwartzProjection_mem_adelicSchwartz`, `GlobalTheory.T.ikedaPartialFourierIntegral_mem_adelicSchwartz` (`STATEMENT-READ` wrappers called in `LIkSch.lean:34,37`, dom=3): routine preservation of $\mathcal S_{\mathrm{SB}}$ under compact averaging and partial integration along an isotropic summand.
8. `GlobalTheory.CompanionTheory.HeckeEtaExist.heckeEta` (`PROOF-READ`, `HeckeCharacterEtaCondition.lean:9-11`, dom=1; impl `GlobalTheory.RawLift.exists_hecke_resEta`, `PROOF-READ`): routine power of an auxiliary character lifting $\eta$.
9. `GlobalTheory.CompanionTheory.RswPolar.continuous_fam`, `isLaw_fam` (`PROOF-READ`, `PolarPartIdentity.lean:36-55`, dom=1): routine continuity and $(\chi,z)$-law verification for $H^{z-s_0}\phi$.
10. `GlobalTheory.CompanionTheory.RswNoFrame.cancel` (`PROOF-READ`, `CongrOverOfFrame.lean:173-235`, dom=2): algebraic block-inversion hermitian Witt cancellation over $E$.

(Also used and already listed under Pass 1: `GlobalTheory.HeckeCharsOfSquare.resEta_of_mod`, `GlobalTheory.FundDomDiscrete.exists_fundDom`, `PositivityTheory.Rg.Rsw.L.LCutLow.cutR_lev`, `PositivityTheory.Rg.Rsw.L.cfInv`; and classical results proved from scratch in Lean `PositivityTheory.Rg.Rsw.L.fourierPt`, `wa1`.)

All 29 Lean identifiers introduced in `res:P4.S3.R14.L2`--`L7` and `res:P4.S3.R14` were verified present in `decls`.

### Build (Pass 2)
`build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P4_S3_b.tex" --name P4_S3_b_close`: OK, 49 pages (+15 pages over Pass 1's 34 pages), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 4pt); 69 undefined references (other sections; all 206 `\cref` targets in `P4_S3_b.tex` verified in `label_index.tsv` or locally).


---

## REFEREE 2 (independent check of the Pass 2 closing edit, 2 Dec 2026)

Scope: `res:P4.S3.R14.L1`--`L7` and `res:P4.S3.R14`, and the remark `res:P4.S3.R14.ledger`. Build `P4_S3_b_ref2`: OK, 51 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; all 40 distinct `\cref` targets are local or in `label_index.tsv`; all 88 distinct `\LeanRef` names exist in the index. Line ends of the .tex file kept (CRLF).

Definitions unfolded (STATEMENT-READ) for the whole unit: `PositivityTheory.Rg.Rsw.{IsLaw, IsHt, fam, eisS, IsCont, IsRad, cf, Maps, chz, pr, IsDiagInv, IsTh, Meas, zc, pc, FJ, Wz, Rsec, IsExt, RankLT, IsRho, IsResMu, MapsExist, HtExist, FJEis, PcBound, RSec, EisHol, ThTotal, CfFJ, PcFc, SphBound, ResMu, Polar, RightId, PoleReal, HeckeEta, ResCore, HasLevel}` (MapsExist.lean, HeckeEta.lean, HasLevel.lean); `PositivityTheory.PfSWUS.{IsNMap, fc, CoefData}`; `GlobalTheory.Cont.IsRightDomain`; `GlobalTheory.IndefiniteRowSideFullHecke.ModerateGrowthSchwartz.schwartzA`, `InfFam`, `Formalism.L2.Theta.IsInfFam`; every definition of `WeakApproximationFinitePlace.lean` (`IsIdem`, `IntOff`, `Good`, `KOff`, `KAt`, `IsN/IsM/IsW`, `ip`, `yv`, `qv`, `Free`, `IsOrb`, `Stg`, `IkD`, `ikp`, `orb`, `ext0`, `pch`, `Cut`, `cutF`, `cutR`, `IntAt`, `Cut.Kills`, `IdemEx` ... `CutId`); `GlobalTheory.AdelicU.{levelOff, finAwayPts, atPts, stabLoc, levelOpen, levelAll, stabArch}`; `GlobalTheory.StdUnn.{K, IsWeilSch, theta, Jst, P, mat, blkA, halfTr, inner}`; `GlobalTheory.RegSch.{ikS, projS, Lvl, Lvl.K, Lvl.Good}`; `GlobalTheory.MixModel.{HypDec, HypDec.jX, HypDec.j0}`; `GlobalTheory.Doubling.IsMaj`.

### Statement audit
- `res:P4.S3.R14.L1` (`PositivityTheory.Rg.Rsw.L.CfRel`; theorem `cfRel : HtExist → CfRel`, STATEMENT-READ): EXACT. The hypothesis `HtExist` (Iwasawa height and compact Iwasawa set) is supplied in the proof by the Iwasawa decomposition, and is listed in Ledger item (A).
- `res:P4.S3.R14.L2` (`GlobalTheory.CompanionTheory.CfFJ.cfFJ_of_pcBound : PcBound → CfFJ`, `GlobalTheory.CompanionTheory.RswPolar.polar : MapsExist → … → Polar`, both STATEMENT-READ): WRONG before repair. (1) The character `χ'` of the theta families in hypotheses (ii)–(iv) was never introduced; read as "every `χ'`", hypothesis (ii) is false (Lean `ThTotal` requires `ResEta D χ ρ` and `ρ = 0 → χ = 1`). (2) "diagonalisable `b_0`" was printed where the Lean has `IsDiagInv b₀ := b₀.1.IsDiag ∧ det ≠ 0` (diagonal); every invertible hermitian matrix is diagonalisable, so the printed hypotheses (i)–(ii) were not the Lean ones. (3) Hypothesis (iii) was stated only for the fixed `φ`, while `res:P4.S3.R14.L6` uses it for every `φ_{Φ'}` (Lean `RSec`, `FJEis` quantify over all continuous `φ` with the law). Changed: `χ'` introduced and the hypotheses assumed for every `χ'` with `χ'|_{A_F^×} = η^ρ` (`χ' = 1` if `ρ = 0`); "diagonalisable" → "diagonal"; (iii) stated for every continuous `φ'` with the law of `φ`; (iv) states the family hypotheses of `EisHol` (jointly continuous, holomorphic, `(χχ'^{-1},z)`-law); (c) says "of level `(e',χ,b_0,μ_{r,t})`". Part (a) is a special case of `CfFJ` (general `s₀`, `H`, `φ`, `b₀`), which is allowed.
- `res:P4.S3.R14.L3` (`idemEx`, `goodEv : IdemEx → GoodEv`, `genK : GenK`, `fixW : IdemEx → GenK → WMaj → FixW`, `thBdd : WMaj → LatBound → WeakApproximationFinitePlace → ThBdd`; all STATEMENT-READ): DEVIATION. (b) printed only "closed subgroups" while `GenK` is about closed subsets `A ∋ 1` stable under left multiplication by the generators; (c)/(d) did not say which Weil representation. Changed: (b) now states the `GenK` form (closed subgroups as a special case); (c), (d) say "Schrödinger Weil representation for `(e',χ,μ)`, `μ` of covolume 1".
- `res:P4.S3.R14.L4` (`ikSch : IkSch`, `ikEq2 : IkEq`, `thCoef : LatBound → ThCoef`; STATEMENT-READ): WRONG before repair: the projection datum asked for a "good open-compact subgroup `K_I ≤ U(B)(A_F)`". `IkD.l : Lvl B` with `Lvl.Good`, and `Lvl.K = levelAll L c` (stabiliser of a lattice self-dual at all finite places, intersected at the infinite places with `stabArch w c_w`), is compact but not open (`U(B)(F_∞)` is non-compact as `B` contains a hyperbolic plane), so no such datum exists. Changed: `K_I` described as the good level `K(L_I, c_I)`.
- `res:P4.S3.R14.L5` (`toS : IdemEx → ToS`, `noFrame : IdemEx → NoFrame`, `uniq_of_trans : IdemEx → NullSing → Trans → Uniq`, `muId : … → MuId`; STATEMENT-READ, `muId` and `uniq_of_trans` PROOF-READ): WRONG before repair: `φ_Φ` used in (i) and (d) was not defined in the statement; the level of the theta families was not specified; "diagonalisable" for `IsDiagInv`; hypothesis (iv) lacked the continuity clause of `ThetaSideMeasure` that the proof of `res:P4.S3.R14.L6` uses ("T is continuous in y by L5 (iv)"); the projection datum `I` of (d) was unquantified. Changed: `φ_Φ`, the level `(e',χ,b_0,μ_{r,t})`, the block datum and `x_0⊕0_t := (x_0 0)` defined in the preamble; "diagonal"; continuity clause added to (iv); "for every projection datum I" in (iv) and (d). Note: the printed hypotheses rightly omit `BumpEx`, `ThProd`, `GoodEv` beyond L3(a): `muId` takes them but does not use `BumpEx`, `ThProd` (they are `_` in the proof). The openness clause of `Trans` is omitted in (iii) and is not used by `uniq_of_trans` (only `.2`).
- `res:P4.S3.R14.L6` (`GlobalTheory.CompanionTheory.RkCoef.target`, PROOF-READ): DEVIATION: "invertible diagonalisable `b_0`" in (ii) for `IsDiagInv` (`ThProd`). Changed to "diagonal".
- `res:P4.S3.R14.L7` (`PositivityTheory.Rg.Rsw.L.cutId`, STATEMENT-READ with `CutId`): DEVIATION: "such that `Φ` and `H` are right `K_v`-invariant" (a Schwartz–Bruhat function on `M_{rkB×n}(A_E)` has no right `K_v`-action; Lean: `ωB k Φ = Φ ∧ ∀ g, H (g * k) = H g` for `k ∈ KAt D n v`); the cutoff-vanishing clause used `v`, `K_v`, `C` before they were introduced. Changed: Weil-invariance of `Φ` and right invariance of `H` stated; `K_v` defined; clauses reordered.
- `res:P4.S3.R14` (`PositivityTheory.Rg.Rsw.resCore : ResCore`, PROOF-READ): EXACT (all hypotheses of `ResCore`, `HasLevel` as open level in `G(A_{F,f})`, both conclusions).

### Proof review and repairs
1. L3 (b), major. The existence of a hermitian `X` with `d + cX` invertible and integral off `S` was asserted "by a Hensel/rank-reduction lemma" with no argument or pointer. Lean read: `LGenK.factor` (PROOF-READ), `LGenK.exists_X` (STATEMENT-READ), `LGenK.local_choice`, `LGenK.core`, `LGenK.fieldA`, `LGenK.det_jacobi` (PROOF-READ), `LGenK.fieldB` (PROOF-READ, first 45 lines). Repair: the residue-field construction (diagonalise `c̄`, explicit hermitian `X̄`, independence of the rows of `(c̄ d̄)` from `c(-b^*)+da^* = I`), the split case via `x ≡ 1, x̄ ≡ 0`, the lift `½(X'+X'^*)` (2 a unit), and the unit property via `det(kn_B(X))·conj(det(d+cX)) = det(d+cX)`; pointers `exists_X`, `core`, `factor`; final sentence deriving `k ∈ A` added.
2. L3 (c), major. The set `S_1` was described backwards ("outside which `e'` has trivial restriction") and omitted the dependence on `G_V`; the lower-unipotent case was "Fourier inversion along the Weyl involution". Lean read: `fixW`, `LFixW.fixN`, `LFixW.fixWc` (PROOF-READ), `LFixW.unit_triv`, `LFixW.ft_supp`, `LFixW.psi_off` (STATEMENT-READ). Repair: `S_1` = `S_0` ∪ places where `G_V ∉ GL(O_{E,v})`, `e'_v` ramified, `χ_v` ramified; lower unipotents handled as in `fixWc` (`Weil_V(w^{-1})Φ` is the Fourier transform of an `S`-good function, supported on matrices integral off `S`, then the unipotent case); pointers `fixN`, `fixWc`.
3. L3 (d)(ii), major. `U_2 := ∩ n_B(y) K_std n_B(y)^{-1}` was claimed open in `G(A_F)`; `K_std` contains the archimedean maximal compact and is not open. Lean read: `thBdd`, `LThBdd.fix_open` (PROOF-READ), `LThBdd.Ucut` (definition: condition on the `v`-component only), `LThBdd.isOpen_Ucut` (STATEMENT-READ). Repair: `U_2` defined through the `v`-component, pointer `isOpen_Ucut`. Also (minor) pointer for the rational invariance of the theta series: `LThBdd.theta_rat` (PROOF-READ).
4. L4 (a), major. The equivariance `Weil_W(g)Ψ = ikp_I(Weil_B(g)Φ)` was only gestured at ("mixed-model identities … following ProjKComm.lean"). Lean read: `ikEq2`, `LIkEq2.main`, `SiegelWeilLitCompare.isWeilSch_unique` (PROOF-READ), `T.unitaryUnn_subgroup_eq_top_of_leviUnipotentWeyl`, `StdUnn.eq_top_of_levi_unip_weyl` (STATEMENT-READ, deps). Repair: direct proof: the intertwining set is a subgroup; `G_std(A_F)` is generated by `m(α)`, `n(β)`, `J_std` (pointer); generator-by-generator computation with `X^*G_BY = x^*G_Wy + ξ^*κ + ζ^*η`, module `|det α|^t`, `rk B/2 − t = rk W/2`, and Fourier inversion in `ξ` for `J_std`; the `K_I`-average commutes by unitarity. The Lean route (lattice model) is cited as `LIkEq2.main`.
5. L5 (c), minor (exposition). The uniqueness argument mixed "pushforward of Haar measure vs. disintegration" with a Radon–Nikodym sketch. Lean read: `uniq_of_trans` (PROOF-READ), `OrbUniq.exists_eq_smul_of_invariant` (STATEMENT-READ). Repair: the Radon–Nikodym/Fubini argument on `H_e × O` written; pointer `exists_eq_smul_of_invariant`.
6. L6, major (citation). "By L2 (c) applied to `φ_{Φ'}`": L2 (c) needs a continuation datum, which exists only for `φ = φ_Φ`. Lean read: `RkCoef.target` (PROOF-READ: `hrho` uses `RSec` at `z = t/2`). Repair: cite hypothesis (iii) of L2 (now stated for every `φ'`) with `χ' = χ` at `z = t/2 > (r−t)/2`.
7. L6, blocker (invalid step). The final evaluation wrote `X·diag(I_r,0_t)` for `X·[[I_r,y],[0,I_t]]` at `y = 0` (which is `X·I_n`), and argued with the singular matrix `diag(I_r,0_t)a`. Lean read: `RkCoef.target` lines 514–538, `RkCoef.ikp_rat`, `RkCoef.orb_rat`, `RkCoef.weil_rat` (existence/size). Repair: evaluation at `y = 0` gives `κ orb_W(ikp_I(Weil_B(q_ag)Φ); x_0⊕0_t)`; `Weil_B(q_ag)Φ = Weil_B(g)Φ(·a)`; `ikp_I(X ↦ Φ'(Xa)) = ikp_I(Φ')(·a)` (module `|det a|^t = 1`, pointer `ikp_rat`); `orb_W(Ψ(·a); x_0⊕0_t) = orb_W(Ψ; x)`.
8. L7, minor: "compactly supported periodic dependence" replaced by "continuous function on `Herm_n(A_E)/Herm_n(E)`"; first sentence states the invariance of `φ`. The three-regime comparison, Fourier completeness and weak approximation were checked against `CutId`/`CutLow` (STATEMENT-READ); `cutId`'s body was not read, the printed argument was verified directly.
9. L2, minor: "(since r < t)" → "(since r < 2t)" (L2 assumes only `r + 2 < 2t`). The rest of the L2 proof (part (a), right-domain identity theorem, pole criterion, rank-vanishing criterion, (b), (c)) was checked against `CfFJ`, `Polar`, `PoleReal`, `RightId`, `PcBound`, `PcFc`, `ThTotal`, `FJEis`, `RSec`, `EisHol`, `SphBound`, `IsResMu` (STATEMENT-READ); `polar`'s body was not read, the printed argument was verified directly.
10. L1, L4 (b), L5 (a), (b), (d), R14: checked, no fault found (computations of the cutoff relation, Witt-orbit unfolding, the support and Hasse-principle argument, the choice of `κ`, Steps 1–3 of R14 redone).
11. Pass 2 pointers checked (STATEMENT-READ): `LCutId.rank_gram_le`, `T.compactAverageSchwartzProjection_mem_adelicSchwartz`, `T.ikedaPartialFourierIntegral_mem_adelicSchwartz`, `HeckeEtaExist.heckeEta` (existence of a Hecke character with restriction `η^ρ`: a classical fact rather than a routine step, acceptable as cited), `RswPolar.continuous_fam`, `RswPolar.isLaw_fam`, `RswNoFrame.cancel`, `LThBdd.omega_cut`, `LThBdd.theta_nb`, `LThBdd.fix_open`, `idemEx`, `goodEv`: each says what the sentence says.

### Ledger
`res:P4.S3.R14.ledger` kept (it is the only Ledger remark). Major fault: an open input was missing. `ColumnSplitting.main : IdemEx → LatBound → QK → IkSch → ThetaSideMeasure` takes `GlobalTheory.CompanionTheory.QKAvg.qk` (about 123 dominated declarations) as an argument, so `qk` is not counted in `main`'s size and was not listed; likewise `PositivityTheory.Rg.Rsw.L.geng` (about 6, an input of `fixTh`). Added to (C), with sizes for `fibEx` (about 21) and `idemEx_trans` (about 42); sizes added in (A) for `pcBound` (10), `eisHol` (4), `htExist` (3), `pcFc` (2), `mapsExist` (2), and the descriptions of (A) now name the half-plane holomorphy of Eisenstein series and the Iwasawa height/compact set (used also in L1).

## EDITORIAL, 2 DEC 2026

Editorial pass ED4_a (brief `build/scratch_appx/edit_for/P4_S3_b.md`: 7 new Appendix A entries, no requests). Each entry was read in `P15_S4.tex`, `P15_S5.tex`, `P15_S7.tex` and compared with the place of use; all seven are cited. No printed statement of a numbered result was changed.

### Appendix A citations
- `res:A.5.15` (continuity and K-finite vectors of the Schrodinger model, stated in the setting of R13.L1): proof of `res:P4.S3.R13.L1` (b), continuity of `phi_0` now cites (a) (was `res:A.5.1`, which is local and does not state continuity on the adelic Schwartz--Bruhat space); the K_std-finiteness cites (b), Folland reference dropped (carried by the entry); `res:P4.S3.R13.ledger` cites the entry.
- `res:A.5.14` (change of model): proof of `res:P4.S3.R13.L2` (opening paragraph; Step 2 for the bijection, (a); Step 4 for the theta-kernel identity, (c), (d)); `res:P4.S3.R13.L2.ledger` (1) now says the three facts are (a)--(c) and the kernel identity is (d), Weil/Mumford bibliographic data dropped (carried by the entry); proof of `res:P4.S3.R13.L3` (passage through the Schrodinger model). The operator S of Step 2 (translate by x in the complement, then average over the anti-diagonal (w,-w), w in F_0, against nu_0, value at 0) is the operator of the entry with Y the anti-diagonal and (mu_Y, F_Y) = (nu_0, F_0); part (d) is stated for exactly the pair (A + -A, B), the frames (e,e') of R13.L4 (a) and characters (1, chi_B).
- `res:A.5.16` (Iwasawa decomposition, self-dual lattice, E/F unramified at all finite places): proof of `res:P4.S3.R13` (c) (Cartier and Knapp references replaced by (a), (b)); `res:P4.S3.R13.ledger`; one sentence added in the proof of `res:P4.S3.R13.L2`: the Iwasawa hypothesis holds for every majorant frame since the frame lattice is self-dual (Lean: `UpperTheory.Lit.Sw47.fockAniso_le` derives it as `GlobalTheory.T.adelicIwasawa_doubledGroup_selfDualLattice D A (frameLat A) a (GlobalTheory.WeilAtPlace.isSelfDualC_frameLat A) hmaj`), kept as a hypothesis as in `GlobalTheory.Published.SiegelWeilUnitaryConvergent`. The unramified CM condition of the chunk conventions gives the entry's hypothesis on E/F.
- `res:A.5.17` (Hermite/Fock density): proof of `res:P4.S3.R13.L3` (Reed--Simon reference replaced by (a); approximation cites (b)); `res:P4.S3.R13.L3.ledger`. Difference found and repaired in the proof (not a statement): the text took an arbitrary level U of phi, while (b) (Lean `UpperTheory.Lit.Rallis.T.thetaFun_approx_by_fockVectors_of_cartanInvolutions`, src read: `exists U, IsOpen U and f in thetaLevel U and forall d delta, exists g Fock of level U with sob d (f - g) < delta`) gives approximation in some level U. The proof now takes U as in (b); the later uses of U (Sobolev bounds for theta functions of level U) hold for any level. A one-line diagonal choice (sob increasing in i) passes from (b) to a single sequence.
- `res:A.5.33` (Fourier analysis on Herm_n(A_E)/Herm_n(E)): proof of `res:P4.S3.R14.L7` (Fourier completeness, (b)) and proof of `res:P4.S3.R14` (cutoff vanishing); the characters y -> e'(1/2 Tr tr(y beta)) and the covolume-one (lambda, G) of R14 Step 1 are those of the entry.
- `res:A.4.36` (adelic characters; part (c), the Herm_n form): proof of `res:P4.S3.R14` together with `res:A.5.33`; Tate/Weil references dropped (carried by the entries).
- `res:A.7.6` (Satake parameters; trivial bound): proof of `res:P4.S3.R13b`, split bullet: the bound |beta| <= N(w)^{(a-1)/2} is (d), case GL, in the split chart. Normalisation checked: `GlobalTheory.Core.Rk.IP.ParamBoundOn`, `GlobalTheory.Core.Rk.IP.IsSphCoef` (src), `GlobalTheory.Core.Rk.BdSplit.paramBound_split` (src: via `norm_le_of_isSatVecGL`, sig: bound N(w)^{(n-1)/2} for bounded l(rho(y)x) with l(x) != 0), `GlobalTheory.LFun.IsSatVecGL` and `GlobalTheory.LFun.satEig` (src: eigenvalue q^{j(n-j)/2} e_j(B), the normalisation of the entry).

### Not changed
R14.L1 (line "By the Iwasawa decomposition G_std = P_std C_0 ... as in the proof of R13 (c)") now reaches `res:A.5.16` through R13 (c); not cited separately. R14.L2 and the Ledger (A) item on the Iwasawa height were left as they are (the Ledger records an open input, not weakened).

### Build
`python build_section.py .../P4_S3_b.tex --name P4_S3_b_ed2`: OK, 51 pages, 0 undefined control sequences, 0 multiply defined labels; every \cref target of the file exists in some section file.


---

## CLOSURE (PASS 3, closing editor, 5 Dec 2026)

Ledger remarks before Pass 3: 1 (`res:P4.S3.R14.ledger`, listing the 31 remaining deeper input cones across groups (A), (B), (C) inside `PositivityTheory.Rg.Rsw.resCore`, ~2,786 dominated declarations within the ~3,987-declaration cone). After Pass 3: **0** (`res:P4.S3.R14.ledger` converted to a brief non-Ledger `[On the proof of \cref{res:P4.S3.R14}]` remark preserving the label so `P16_S15.tex` does not dangle prior to regeneration; zero non-generated `P*.tex` files reference it).

### Per-item resolution of `res:P4.S3.R14.ledger` (31 items, all kind (4))

| Group | Lean entry point | Lean read | Action |
|---|---|---|---|
| (A) | `PositivityTheory.Rg.Rsw.mapsExist` (`dom=2`) | `MapsExist`, `JacobiMaps.mapsExist` (`PROOF-READ`) | Written in `res:P4.S3.R14.L8`(a) |
| (A) | `PositivityTheory.Rg.Rsw.htExist` (`dom=3`) | `HtExist`, `HtEx.htExist` (`PROOF-READ`), `StdUnn.Iwasawa.exists_mul` (`STATEMENT-READ`) | Written in `res:P4.S3.R14.L8`(a) (via `res:A.5.16`) |
| (A) | `PositivityTheory.Rg.Rsw.pcBound` (`dom=10`) | `PcBound`, `PcB.pcBound` (`PROOF-READ`) | Written in `res:P4.S3.R14.L8`(b)(i) |
| (A) | `PositivityTheory.Rg.Rsw.pcFc` (`dom=2`) | `PcFc`, `PcFc.target`, `pcFc` (`PROOF-READ`) | Written in `res:P4.S3.R14.L8`(b)(ii) (via `res:A.5.33`(b)) |
| (A) | `PositivityTheory.Rg.Rsw.eisHol` (`dom=4`) | `EisHol`, `EisHolFam.eisHol_of_htExist` (`PROOF-READ`) | Written in `res:P4.S3.R14.L8`(c) (via `res:P4.S2.R02`, `res:A.5.3`(a)) |
| (A) | `PositivityTheory.Rg.Rsw.thTotal` (`dom=116`) | `ThTotal`, `ThTot.thTotal`, `OneRow.oneTotal`, `fockTotal_of_eucTotal`, `rank_one_majorant_of_parts`, `stepTotal` (`PROOF-READ`) | Written in `res:P4.S3.R14.L8`(d) (via `res:A.5.1`, `res:A.5.14`, `res:A.5.15`, `res:A.5.17`(a)) |
| (A) | `PositivityTheory.Rg.Rsw.rSec` (`dom=107`) | `RSec`, `RSecPf.rSec_of_htExist`, `rsec_family`, `rsec_law`, `HermConv.integrable_height_rpow` (`PROOF-READ`) | Written in `res:P4.S3.R14.L9`(a) |
| (A) | `PositivityTheory.Rg.Rsw.fjEis` (`dom=288`) | `FJEis`, `ZUnf.zUnfold`, `ZUnf.unfold_on`, `ZUnf.CellGlue.cell`, `ThTw.thTwist`, `FJE.fjEis` (`PROOF-READ`) | Written in `res:P4.S3.R14.L9`(b) |
| (A) | `PositivityTheory.Rg.Rsw.sphBound` (`dom=433`) | `SphBound`, `SphPole.sphBound_of_htExist`, `height_bound`, `frame_bound`, `ResidueEisenstein.measure_shell_le`, `ResLine.modulus_mul_measure_shell_le` (`PROOF-READ`) | Written in `res:P4.S3.R14.L10`(a) (via `res:A.5.16`, `res:A.6.3`, `res:P4.S2.R02`, `res:A.5.3`(a)) |
| (A) | `PositivityTheory.Rg.Rsw.resMu` (`dom=93`) | `ResMu`, `IsResMu`, `ResMu.resMu_main`, `resA`, `resA_cont`, `resA_bound`, `resA_lim`, `resA_n_inv`, `pc_vanish`, `eis_pole_free` (`PROOF-READ`) | Written in `res:P4.S3.R14.L10`(b) |
| (B) | `GlobalTheory.PlaceGen.exists_levelOff_le` (`dom=1`) | `exists_levelOff_le`, `levelOff_anti` (`PROOF-READ`) | Written in `res:P4.S3.R14.L11`(a) |
| (B) | `PositivityTheory.Rg.Rsw.L.wMaj` (`dom=32`) | `WMaj`, `ThTot.weilCont`, `LWMaj.{unifLevel, unifSob, schDom, adMaj}` (`PROOF-READ`) | Written in `res:P4.S3.R14.L11`(b) (via `res:A.5.1`(c), `res:A.5.14`) |
| (B) | `PositivityTheory.Rg.Rsw.L.latBound` (`dom=40`) | `LatBound`, `LLatBound.{gen_all, gen_bound_col, fullRank_col}`, `Twist.FullRank.{one_le_mul_norm_rowMap, card_le_of_rows_le, tsum_schwartz_fullRank_le}` (`PROOF-READ`) | Written in `res:P4.S3.R14.L11`(c) (via `res:A.4.4`(c)) |
| (B) | `GlobalTheory.CompanionTheory.Jp.jPos_of_idemEx` (`dom=390`) | `JPos`, `jPos_of_idemEx`, `jacquet_piatetski_first_bound`, `LJPos.placeEx`, `split_place_rank_cut_of_local_computation`, `jpAlt_of_steps`, `AltPf.{cZ_ne, h_red, exists_conj_mat}`, `Iw.jpIw`, `Hgt.{jpHgt, exists_decomp}`, `Unif.jpUnif`, `Cmp.jpCmp`, `Pos.{jpPos, sum_eq, hC_real, hC_wM_pos}`, `B3.eigen_of_rightInvariant` (`PROOF-READ`) | Written in `res:P4.S3.R14.L12` (via `res:A.4.2`) |
| (C) | `PositivityTheory.Rg.Rsw.L.bumpEx` (`dom=24`) | `BumpEx`, `bumpEx` (`PROOF-READ`) | Written in `res:P4.S3.R14.L13`(a)(i) |
| (C) | `PositivityTheory.Rg.Rsw.L.major` (`dom=34`) | `Major`, `major` (`PROOF-READ`) | Written in `res:P4.S3.R14.L13`(a)(ii) |
| (C) | `PositivityTheory.Rg.Rsw.L.thProd` (`dom=13`) | `ThProd`, `thProd`, `LThProd.succ` (`PROOF-READ`) | Written in `res:P4.S3.R14.L13`(b)(i) |
| (C) | `PositivityTheory.Rg.Rsw.L.rowTotal` (`dom=5`) | `RowTotal`, `rowTotal` (`PROOF-READ`) | Written in `res:P4.S3.R14.L13`(b)(ii) |
| (C) | `PositivityTheory.Rg.Rsw.L.geng` (`dom=6`) | `GenG`, `geng` (`PROOF-READ`) | Written in `res:P4.S3.R14.L13`(c)(i) |
| (C) | `PositivityTheory.Rg.Rsw.L.fixTh` (`dom=68`) | `FixTh`, `fixTh` (`PROOF-READ`) | Written in `res:P4.S3.R14.L13`(c)(ii) |
| (C) | `GlobalTheory.CompanionTheory.RgTrans.idemEx_trans` (`dom=42`) | `Trans`, `idemEx_trans`, `FrameComplete.frame_completes`, `WittS.exists_unitary_off_S` (`PROOF-READ`) | Written in `res:P4.S3.R14.L14`(a) |
| (C) | `PositivityTheory.Rg.Rsw.L.nullSing` (`dom=86`) | `NullSing`, `NullFr.{nullSing_of_idemEx, frames_null, piece_null}` (`PROOF-READ`) | Written in `res:P4.S3.R14.L14`(b) |
| (C) | `PositivityTheory.Rg.Rsw.Cell.muCell` (`dom=261`) | `MuCell`, `muCell`, `muCell_of`, `RswCell.{riesz, exists_repr, cellFormula_of_invM}`, `RswCellInv.invM`, `CellDecomp.decomp`, `CellFew.{fewC, few_core}` (`PROOF-READ`) | Written in `res:P4.S3.R14.L15`(a) (via `res:A.6.12`) |
| (C) | `PositivityTheory.Rg.Rsw.L.fibEx` (`dom=21`) | `FibEx`, `IsFib`, `fibEx` (`PROOF-READ`) | Written in `res:P4.S3.R14.L15`(b)(i) (via `res:A.5.4`(a)--(b)) |
| (C) | `PositivityTheory.Rg.Rsw.L.partFT` (`dom=84`) | `PartFT`, `partFT`, `LPartFT.{clause1..3, partial_fourier_second_term}` (`PROOF-READ`) | Written in `res:P4.S3.R14.L15`(b)(ii) |
| (C) | `GlobalTheory.CompanionTheory.RCellP.rcell` (`dom=55`) | `RCell`, `rcell`, `core` (`PROOF-READ`) | Written in `res:P4.S3.R14.L15`(b)(iii) |
| (C) | `PositivityTheory.Rg.Rsw.L.posExt` (`dom=16`) | `PosExt`, `posExt`, `LPosExt.exist` (`PROOF-READ`) | Written in `res:P4.S3.R14.L15`(c)(i) |
| (C) | `PositivityTheory.Rg.Rsw.L.approxId` (`dom=45`) | `ApproxId`, `approxId`, `LApproxId.oneD` (`PROOF-READ`) | Written in `res:P4.S3.R14.L15`(c)(ii) (via `res:A.5.34`) |
| (C) | `PositivityTheory.Rg.Rsw.Em.eisMeas` (`dom=205`) | `EisMeas`, `Em.eisMeas`, `EisE.eisMeas`, `EisDens.dens_main`, `OrbExist.orbEx` (`PROOF-READ`) | Written in `res:P4.S3.R14.L15`(c)(iii) |
| (C) | `GlobalTheory.CompanionTheory.QKAvg.qk` (`dom=123`) | `QK`, `QKAvg.{qk, modular_stab, lintegral_mul_right_of_modular_law, exists_levM_haar}`, `GlobalTheory.RegSW.{absDet, onX}`, `exists_haar_unipotent_radical_conj_scaling` (`PROOF-READ` / `STATEMENT-READ`) | Written in `res:P4.S3.R14.L16`(a) (via `res:A.5.16`, `res:A.6.12`) |
| (C) | `GlobalTheory.CompanionTheory.ColumnSplitting.main` (`dom=181`) | `ThetaSideMeasure`, `ColumnSplitting.{main, nuT, Q0, zp, InvU.nuT_map_ac, LawPf.law, Form.nuT_form}` (`PROOF-READ`) | Written in `res:P4.S3.R14.L16`(b) |

Also updated the proof of `res:P4.S3.R14` (statement unchanged) to assemble `res:P4.S3.R14.L1`--`L16` unconditionally with zero Ledger dependencies, and checked `PositivityTheory.Rg.Rsw.resCore` (`ResCore.lean:44-65`, `PROOF-READ`) line-by-line to confirm every dependency is discharged.

### DELEGATED TO THE FORMALIZATION (Pass 3, new pointers)

All 54 new `\LeanRef` pointers introduced in `res:P4.S3.R14.L8`--`L16` (all verified present in `decls.sqlite`; `GlobalTheory.CompanionTheory.HeckeEtaExist.heckeEta` was already listed in Pass 2):

1. `GlobalTheory.CompanionTheory.FrameComplete.frame_completes` (`PROOF-READ`, `FrameCompletes.lean:158-180`, dom=9): explicit Gram-matrix completion of a free tuple $(z_1, v(z))$ to an $e_S\Gamma$-frame.
2. `GlobalTheory.CompanionTheory.HermVol.exists_isCovolOneH` (`STATEMENT-READ`, `ContinuousHermPart.lean:64-78`, dom=1): existence of a covolume-$1$ Haar measure on $\mathrm{Herm}_\rho(\A_E)/\mathrm{Herm}_\rho(E)$.
3. `GlobalTheory.CompanionTheory.QKAvg.modular_stab` (`PROOF-READ`, `ModularStab.lean:23-35`, dom=112): assembly of the Witt-parabolic modular character $\Delta_Q(q)=\abs{\det_{\mathrm{on}\,e}(q)}_{\A_E}^{\mathsf r+\mathsf t}$ from the unipotent scaling, Levi unimodularity, and semidirect-product formula written in `L16`(a).
4. `GlobalTheory.CompanionTheory.Twist.FullRank.card_le_of_rows_le` (`PROOF-READ`, `NormDetLeFactorialMulProd.lean:139-208`, dom=6): ball-packing cardinality bound $\#F_T\le(b T^{a_0+1})^{d_0\mathsf n}$ from the determinant separation bound.
5. `GlobalTheory.CompanionTheory.Twist.FullRank.tsum_schwartz_fullRank_le` (`PROOF-READ`, `NormDetLeFactorialMulProd.lean:209-290`, dom=8): dyadic-shell geometric summation of Schwartz decay over full-rank matrices.
6. `GlobalTheory.CompanionTheory.WittS.exists_unitary_off_S` (`PROOF-READ`, `ExistsMemHROfGram.lean:165-171`, dom=4): place-by-place local Witt extension glued off $\Sigma\cup S$ by the identity.
7. `GlobalTheory.MixModel.exists_isCovolOne` (`STATEMENT-READ`, `CovolOneIntegralAdd.lean:244-249`, dom=1): existence of a covolume-$1$ Haar measure on $M_{\rho\times\mathsf p}(\A_E)/M_{\rho\times\mathsf p}(E)$.
8. `GlobalTheory.StdUnn.Iwasawa.exists_mul` (`STATEMENT-READ`, `IwasawaDecompositionUnitary.lean:31-34`, dom=2): transport of the Iwasawa decomposition (`res:A.5.16`) to $G_{\mathrm{std},\mathsf n}(\A_F)=P_{\mathrm{std}}(\A_F)K_{\mathrm{std}}$.
9. `GlobalTheory.T.absDet_unipotent_radical_eq_one` (`STATEMENT-READ`, `AbsDetUnipotentRadicalEqOneStatement.lean:11-13`, dom=2): triviality of $\abs{\det_{\mathrm{on}\,e}}_{\A_E}$ on the unipotent radical $N_{\mathrm{rad}}$.
10. `GlobalTheory.T.continuous_orbital_integral_unipotent` (`STATEMENT-READ`, `ContinuousOrbitalIntegralUnipotentStatement.lean:15-17`, dom=3): continuity of $y\mapsto\mathrm{orb}_W(\mathrm{ikp}_I(\Phi(\cdot\bigl(\begin{smallmatrix}I_{\mathsf r}&y\\0&I_{\mathsf t}\end{smallmatrix}\bigr)));x_0\oplus 0_{\mathsf t})$ by dominated convergence.
11. `GlobalTheory.T.det_ne_zero_of_gram_nondegenerate` (`STATEMENT-READ`, `DetNeZeroOfGramNondegenerateStatement.lean:15-17`, dom=2): $\det x_0\ne 0$ from $x_0^*G_Wx_0=b_0$ and $\det b_0\ne 0$.
12. `GlobalTheory.T.eq_const_of_fourier_coefficients_zero` (`STATEMENT-READ`, `EqConstOfFourierCoefficientsZeroStatement.lean:10-12`, dom=4): constancy of a periodic function on $\mathrm{Herm}_{\mathsf p}(\A_E)/\mathrm{Herm}_{\mathsf p}(E)$ whose non-zero Fourier coefficients vanish (`res:A.5.33`(b)).
13. `GlobalTheory.T.exists_first_block_group_embedding` (`STATEMENT-READ`, `ExistsFirstBlockGroupEmbeddingStatement.lean:15-19`, dom=12): upper-left $\rho\times\rho$ block embedding $G_{\mathrm{std},\rho}(\A_F)\hookrightarrow G_{\mathrm{std},\mathsf n}(\A_F)$.
14. `GlobalTheory.T.exists_right_invariant_haar_levi` (`STATEMENT-READ`; impl `QKAvg.exists_levM_haar` `PROOF-READ`, dom=35): bi-invariant Haar measure on the unimodular Levi product $\GL_{\mathsf t}(\A_E)\times\U(W)(\A_F)$.
15. `GlobalTheory.T.exists_self_dual_siegel_weil_measures` (`STATEMENT-READ`, `ExistsSelfDualSiegelWeilMeasuresStatement.lean:12-21`, dom=2): self-dual Haar measures matching $(\mu,\lambda)$ on $M_{\rk V\times\mathsf r}(\A_E)$ and $\mathrm{Herm}_{\mathsf r}(\A_E)$.
16. `GlobalTheory.T.finite_on_compacts_orbit_measure` (`STATEMENT-READ`, `FiniteOnCompactsOrbitMeasureStatement.lean:15-17`, dom=12): finiteness of the pushforward measure $\nu_2$ on compact sets from compactness of $K_I$ and invertibility of $x_0$.
17. `GlobalTheory.T.fourier_coefficient_conjugation` (`STATEMENT-READ`, `FourierCoefficientConjugationStatement.lean:10-12`, dom=1): rational Levi conjugation $\mathrm{fc}_\beta(F)(q_a g)=\mathrm{fc}_{a^*\beta a}(F)(g)$.
18. `GlobalTheory.T.fourier_jacobi_expansion_bounded` (`STATEMENT-READ`, `FourierJacobiExpansionBoundedStatement.lean:14-16`, dom=14): unfolding $M_{\rho\times\mathsf p}(E)$ inside $\mathrm{FJ}_{b_0}$ against $\mathrm{th}_{b_0}$.
19. `GlobalTheory.T.fundamental_domain_unfolding_two_sums` (`STATEMENT-READ`, `FundamentalDomainUnfoldingTwoSumsStatement.lean:24-40`, dom=2): unfolding a lattice sum against a fundamental-domain integral under uniform domination.
20. `GlobalTheory.T.haar_measure_semidirect_product_formula` (`STATEMENT-READ`, `HaarMeasureSemidirectProductFormulaStatement.lean:7-9`, dom=5): modular character of a locally compact semidirect product $N\rtimes M$.
21. `GlobalTheory.T.heightSlab_subset_unipotent_levi_compact` (`STATEMENT-READ`, `HeightSlabSubsetUnipotentLeviCompactStatement.lean:8-10`, dom=2): compact Iwasawa slab $\{e^{-1}\le h_0\le 1\}\subseteq N_0 M_0 C_1$.
22. `GlobalTheory.T.height_power_summable_rational_hermitian` (`STATEMENT-READ`, `HeightPowerSummableRationalHermitianStatement.lean:17-21`, dom=10): summability of $H'(w_\rho n_{B,\rho}(\zeta))^\tau$ over $\zeta\in\mathrm{Herm}_\rho(E)$ for $\tau>\rho$ from Godement's criterion.
23. `GlobalTheory.T.height_pullback_first_block` (`STATEMENT-READ`, `HeightPullbackFirstBlockStatement.lean:14-19`, dom=6): pullback of a continuous height along the upper-left block embedding $\iota$.
24. `GlobalTheory.T.heisenberg_centre_rational_form` (`STATEMENT-READ`, `HeisenbergCentreRationalFormStatement.lean:24-30`, dom=8): rationality and centrality of $n_{\mathrm{zx}}(z,0)$ with respect to $n_{\mathrm{sh}}(\eta)$ and $i_{\rho,\mathsf p}(q_1)$.
25. `GlobalTheory.T.heisenberg_cosets_param_rational` (`STATEMENT-READ`; impl `ZUnf.CellGlue.cell` `PROOF-READ`, dom=80): rational block-matrix bijection parametrising the open coset stratum $\{K(q)=\{0\}\}$ via lower half-rows $(C,D)$, explained in `L9`(b) Step 1.
26. `GlobalTheory.T.hermitian_block_diagonal_normal_form` (`STATEMENT-READ`, `HermitianBlockDiagonalNormalFormStatement.lean:10-12`, dom=1): orthogonal diagonalisation $a^*\beta a=b_0\oplus\beta'$ over $E$ for $\rk\beta\ge\rho$.
27. `GlobalTheory.T.hermitian_integral_block_fubini` (`STATEMENT-READ`, `HermitianIntegralBlockFubini.lean:10-12`, dom=10): block Fubini decomposition on $\mathrm{Herm}_{\mathsf n}(\A_E)/\mathrm{Herm}_{\mathsf n}(E)$.
28. `GlobalTheory.T.integrable_theta_kernel_product` (`STATEMENT-READ`, `IntegrableThetaKernelProductStatement.lean:15-17`, dom=13): integrability of $(k,h_W,\xi,y)\mapsto\Phi(k^{-1}[z_{\mathrm p}(h_W,\xi,y)])\overline{\eta(y)}$ from `L4`(a) and `L11`(c).
29. `GlobalTheory.T.integral_of_character_trivial_on_lattice` (`STATEMENT-READ`, `IntegralOfCharacterTrivialOnLatticeStatement.lean:14-16`, dom=3): $v$-integrality of $\tau(\beta)$ from triviality of $\mathbf e'_v(\operatorname{tr}(z\tau(\beta)))$ on $M_{\mathsf n}(\cO_{F,v})$.
30. `GlobalTheory.T.invariance_of_constant_fourier_coefficient` (`STATEMENT-READ`, `InvarianceOfConstantFourierCoefficientStatement.lean:11-13`, dom=3): $n_B$-invariance of a continuous function coinciding with its $0$-th Fourier coefficient.
31. `GlobalTheory.T.lintegral_two_step_unfolding_semidirect_lattice` (`STATEMENT-READ`, `LintegralTwoStepUnfoldingSemidirectLatticeStatement.lean:8-10`, dom=15): two-step unfolding over $N_0\rtimes M_0$ on $D_\Lambda$.
32. `GlobalTheory.T.mul_lintegral_rpow_le_of_shell_bound'` (`STATEMENT-READ`, `MulLintegralRpowLeOfShellBoundStatement.lean:8-10`, dom=4): geometric shell summation bounding $\varepsilon\int_{\{h_0\le 1\}}h_0^{\mathsf p+\varepsilon}\,d\mu$.
33. `GlobalTheory.T.orbit_measure_GL_right_scaling` (`STATEMENT-READ`, `OrbitMeasureGLRightScalingStatement.lean:15-17`, dom=16): $\GL_{\mathsf t}(\A_E)$ right-scaling factor $\abs{\det g}_{\A_E}^{-(\mathsf r+\mathsf t)}$ of $\nu_2$.
34. `GlobalTheory.T.orbit_measure_concentrated_on_quadric` (`STATEMENT-READ`, `OrbitMeasureConcentratedOnQuadricStatement.lean:15-17`, dom=5): support of $\nu_2$ on $\{z_1^*G_Bz_1=b_0,\ q_B(z)=0\}$.
35. `GlobalTheory.T.orbit_measure_integral_points_nonzero` (`STATEMENT-READ`, `OrbitMeasureIntegralPointsNonzeroStatement.lean:15-17`, dom=4): positivity of $\nu_2(\{z_1,z_2\text{ integral off }S\})$ for large $S$.
36. `GlobalTheory.T.orbit_measure_translation_invariant` (`STATEMENT-READ`, `OrbitMeasureTranslationInvariantStatement.lean:15-17`, dom=2): shear invariance $(z_1,z_2)\mapsto(z_1,z_2+z_1y')$ of $\nu_2$.
37. `GlobalTheory.T.parabolic_unipotent_levi_factor` (`STATEMENT-READ`, `ParabolicUnipotentLeviFactorStatement.lean:12-15`, dom=1): factorisation $q=n_{B,\mathsf p}(b)\,\mathrm{diag}(a,(a^*)^{-1})$ in $P_{\mathrm{std},\mathsf p}(\A_F)$.
38. `GlobalTheory.T.partial_coefficient_rank_zero` (`STATEMENT-READ`, `PartialCoefficientRankZeroStatement.lean:11-13`, dom=6): identification $\mathrm{pc}_0(F)=F$ at $\rho=0$.
39. `GlobalTheory.T.partial_coefficient_uniform_limit` (`STATEMENT-READ`, `PartialCoefficientUniformLimitStatement.lean:11-13`, dom=2): passing a compact-uniform limit inside $\mathrm{FJ}_{b_0}$.
40. `GlobalTheory.T.partial_coefficient_unipotent_mean` (`STATEMENT-READ`, `PartialCoefficientUnipotentMeanStatement.lean:10-12`, dom=3): identification $\mathrm{pm}_{b_0}(\Phi_g)(y)=\mathrm{pc}_{b_0}(F)(n_B(0\oplus y)g)$.
41. `GlobalTheory.T.pullback_schwartz_linear_independent` (`STATEMENT-READ`, `PullbackSchwartzLinearIndependentStatement.lean:10-12`, dom=1): Schwartz--Bruhat stability under injective linear pullback $x\mapsto[x,0]$.
42. `GlobalTheory.T.rank_direct_sum_hermitian_lt` (`STATEMENT-READ`, `RankDirectSumHermitianLtStatement.lean:10-12`, dom=1): $\rk(b_0\oplus\beta')\ge\rho+1$ for invertible $b_0$ and $\beta'\ne 0$.
43. `GlobalTheory.T.rank_residue_le_rank_generic` (`STATEMENT-READ`, `RankResidueLeRankGenericStatement.lean:14-16`, dom=4): matrix rank non-increase under residue-field reduction $\cO_{F,v}\to k_v$.
44. `GlobalTheory.T.semidirectAverage_indicator_lower_bound` (`STATEMENT-READ`, `SemidirectAverageIndicatorLowerBoundStatement.lean:8-10`, dom=4): uniform positive lower bound for $\int_{M_0}\int_{N_0}\mathbf 1_U(umu_0m_0y)$ on compact $C_1$.
45. `GlobalTheory.T.setLIntegral_tsum_unfold_of_cosetRepresentatives` (`STATEMENT-READ`, `SetLIntegralTsumUnfoldOfCosetRepresentativesStatement.lean:8-10`, dom=2): unfolding a $\Lambda\backslash\Gamma$-sum from $\mathcal F$ to $D_\Lambda$.
46. `GlobalTheory.T.siegel_weil_hermitian_formula` (`STATEMENT-READ`, `SiegelWeilHermitianFormulaStatement.lean:12-23`, dom=6): convergent hermitian Siegel--Weil formula (`res:A.5.4`(a)--(b)) identifying $\int\varphi\,d\mathrm{fib}=W(\varphi,b_0)$ for $2\mathsf r<\rk V$.
47. `GlobalTheory.T.sum_character_orthogonality_matrices` (`STATEMENT-READ`, `SumCharacterOrthogonalityMatricesStatement.lean:14-16`, dom=2): additive character orthogonality on $M_{\mathsf n}(k_v)$.
48. `GlobalTheory.T.temperate_multiplier_preserves_schwartz` (`STATEMENT-READ`, `TemperateMultiplierPreservesSchwartzStatement.lean:14-16`, dom=1): multiplication by $c_\delta\in C_c^\infty$ preserves $\mathcal S_{\mathrm{SB}}$.
49. `GlobalTheory.T.twisted_lattice_sums_bounded_product` (`STATEMENT-READ`, `TwistedLatticeSumsBoundedProductStatement.lean:14-16`, dom=10): folding the twisted lattice sum over $\mathcal F_{\rho,\mathsf p}\times\mathcal F_{\rho,\mathsf p}$ back into $\mathrm{Rsec}_{b_0}$.
50. `GlobalTheory.T.unitaryUnn_subgroup_eq_top_of_leviUnipotentWeyl` (`STATEMENT-READ`, `UnitaryUnnSubgroupEqTopOfLeviUnipotentWeylStatement.lean:10-12`, dom=1): Bruhat generation of $G_{\mathrm{std},\mathsf n}(\A_F)$ by upper unipotents, Levi elements, and $J_{\mathrm{std}}$.
51. `PositivityTheory.Rg.Rsw.L.LWMaj.adMaj` (`PROOF-READ`, `LWMajB.lean:23-102`, dom=20): assembling the archimedean dyadic Schwartz majorant and finite-adelic indicator $\mathbf 1_W$ into an adelic majorant in $\mathcal S_{\mathrm{SB}}$.
52. `PositivityTheory.Rg.Rsw.L.LWMaj.schDom` (`PROOF-READ`, `LWMajA.lean:125-226`, dom=19): dyadic partition-of-unity Schwartz majorant $F_\infty\in\mathcal S(M_{\rk V\times\mathsf n}(E_\infty))$ from uniform rapid decay.
53. `PositivityTheory.Rg.Rsw.L.LWMaj.unifLevel` (`PROOF-READ`, `LWMajD.lean:19-62`, dom=1): uniform open finite-adelic level subgroup over a compact set $C'$ by the generalised tube lemma.
54. `PositivityTheory.Rg.Rsw.L.LWMaj.unifSob` (`PROOF-READ`, `LWMajC.lean:155-177`, dom=10): uniform Sobolev seminorm bound for $\Weil_{\mathrm d}(g',1)f$ over compact $C'$.

### Build & automated verification (Pass 3)
- `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P4_S3_b.tex" --name P4_S3_b_close3`: **OK, 77 pages** (+26 pages over the 51-page pre-Pass-3 baseline `P4_S3_b_ed2`), 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines, 0 overfull boxes > 10pt (max 7pt).
- Automated audit (`scratch_close3_P4_S3_b/audit.py` and `check_lean.py`): 0 non-ASCII bytes, pure CRLF (1,210 lines, 0 LF-only), 0 `Ledger` occurrences, 0 informal exclamation marks, all 347 `\cref` uses (58 distinct labels) resolve locally or in `label_index.tsv`, zero label collisions with `label_index.tsv`, and all 105 distinct Pass-3 `\Lean`/`\LeanRef` names verified present in `E:/Riemann Hypothesis/analysis/index/decls.sqlite`.


---

## REFEREE 3 (independent blind-unfolding check of Pass 3, 5 Dec 2026)

Scope: blind unfolding (`build/scratch_ref3_P4_S3_b/blind_lean_notes.md`), statement audit, proof review, `\LeanRef`/`\cref` audit, and Ledger verification for `res:P4.S3.R14.L1`, `res:P4.S3.R14.L8`--`L16`, `res:P4.S3.R14`, and `res:P4.S3.R14.ledger`. Build `P4_S3_b_g`: OK, 78 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character"` lines, 0 overfull boxes > 10pt (max 7pt), 0 non-ASCII bytes, pure CRLF.

### Lean declarations read
- `STATEMENT-READ` (blind unfolding of every structure, predicate, abbreviation, and `\LeanRef` in `L1`, `L8`--`L16`, `R14`): `MapsExist.lean` (all 227 lines: `IsLaw`, `IsHt`, `fam`, `eisS`, `IsCont`, `IsRad`, `cf`, `bl`, `Maps`, `chz`, `pr`, `IsDiagInv`, `IsTh`, `Meas`, `zc`, `pc`, `FJ`, `Wz`, `Rsec`, `th`, `IsExt`, `RankLT`, `IsRho`, `IsResMu`, `MapsExist`, `HtExist`, `ZUnfold`, `ThTwist`, `FJEis`, `PcBound`, `RSec`, `EisHol`, `ThTotal`, `CfFJ`, `PcFc`, `SphBound`, `ResMu`, `Polar`); `HasLevel.lean` (`HasLevel`, `ResCore`); `WeakApproximationFinitePlace.lean` (all 368 lines: `Pl`, `cv`, `IsIdem`, `IntOff`, `Good`, `KOff`, `KAt`, `hermS`, `IsN`/`IsM`/`IsW`, `jn`, `ip`, `yv`, `qv`, `Free`, `IsOrb`, `Stg`, `IkD`, `ikp`, `orb`, `ext0`, `pch`, `Cut`, `cutF`, `cutR`, `IntAt`, `Cut.Kills`, `IdemEx`, `GoodEv`, `BumpEx`, `Major`, `GenG`, `GenK`, `WMaj`, `FixW`, `FixTh`, `ThProd`, `RowTotal`, `MuCell`, `IsFib`, `FibEx`, `PartFT`, `RCell`, `PosExt`, `ApproxId`, `EisMeas`, `NullSing`, `Trans`, `Uniq`, `NoFrame`, `LatBound`, `QK`, `IkSch`, `IkEq`, `ThetaSideMeasure`, `ToS`, `MuId`, `CoefId`, `thS`, `ThCoef`, `FourierPt`, `WeakApproximationFinitePlace`, `JPos`, `CfRel`, `CfInv`, `ThBdd`, `CutLow`, `CutId`); `SectionEigenfunctionMaximalCompact.lean` (`GoodPsi`, `GoodChi`, `sphV`, `GoodPlacesOutsideFiniteSet`, `SplitPlaceRankCutEigenvalue`, `SectionEigenfunctionMaximalCompact`); `JpUnif.lean` (`sumG`, `JpIw`, `JpHgt`, `JpUnif`, `JpCmp`, `JpPos`, `JpCondition`); `LowerLeftBlock.lean` (`Ix`, `nU`, `pM`, `lowerLeftBlock`, `dBlk`, `iD`, `inL`, `resK`, `scM`, `tauM`, `IsHgt`, `NvOK`, `IsRed`, `Gam2`, `avgK`, `liftM`, `coY`); `GlobalTheory.AdelicU.{levelOff, finAwayPts, finPts, atPts, stabLoc, splitProj}`; `GlobalTheory.Cont.IsRightDomain`; `PositivityTheory.PfSWUS.{IsNMap, CoefData, fc}`; `GlobalTheory.StdUnn.{IsWeilSch, theta, Jst, K, trA, halfTr, blk4, blkA, G, GF, P, mat}`; `PositivityTheory.GramSchwartzFunctions.BC.{IsCovolOneH, Jt, W, hermA, ratHerm, gramQ}`; `GlobalTheory.MixModel.HypDec`; `GlobalTheory.RegSch.{Lvl, Lvl.K, Lvl.Good, ikS, projS}`; `GlobalTheory.RegSW.{stab, onX, absDet}`; `GlobalTheory.LocIntw.{sphUp, hgtUp, KUpFin}`; `Formalism.L2.Theta.{IsHeckeChar, ResEta, IsEta, IsInfFam}`; `Formalism.BasicNotions.{D7, HSpace, TH.HSp}`; `GlobalTheory.Eis.{Cosets, term, cosetSum}`; plus all 61 distinct `\LeanRef` signatures in lines 715--1210.
- `PROOF-READ`: `PositivityTheory.Rg.Rsw.resCore` (`ResCore.lean:44-65`), `PositivityTheory.Rg.Rsw.L.cfRel` (`LCfRel.lean:1-167`), `GlobalTheory.PlaceGen.exists_levelOff_le` (`AdelicUnitaryClosureLocalComponentsOpen.lean:38-55`), `GlobalTheory.CompanionTheory.ThTot.{thTotal, OneRow.oneTotal}`, `GlobalTheory.CompanionTheory.ZUnf.{zKer, rowC, rowD, CellGlue.cell}`, `GlobalTheory.CompanionTheory.SwUnf.cellKer`, `GlobalTheory.CompanionTheory.RSecPf.{rSec_of_htExist, rsec_family}`, `GlobalTheory.CompanionTheory.ShearGrowth.height_shear_majorant`, `GlobalTheory.CompanionTheory.SphPole.sphBound_of_htExist`, `GlobalTheory.ResidueEisenstein.measure_shell_le`, `GlobalTheory.ResLine.modulus_mul_measure_shell_le`, `GlobalTheory.CompanionTheory.ResMu.resMu_main`, `PositivityTheory.Rg.Rsw.L.wMaj`, `LWMajA.lean:125-180` (`schDom`), `PositivityTheory.Rg.Rsw.L.latBound`, `GlobalTheory.CompanionTheory.Jp.{jPos_of_idemEx, jpAlt_of_steps, Pos.jpPos, Cmp.jpCmp}`, `PositivityTheory.Rg.Rsw.L.major`, `GlobalTheory.CompanionTheory.RgTrans.idemEx_trans`, `GlobalTheory.CompanionTheory.FrameComplete.frame_completes`, `GlobalTheory.CompanionTheory.WittS.exists_unitary_off_S`, `PositivityTheory.Rg.Rsw.L.nullSing`, `GlobalTheory.CompanionTheory.NullFr.{nullSing_of_idemEx, piece_null}` (`NullSingOfIdemEx.lean:95-260, 321-368`), `PositivityTheory.Rg.Rsw.Cell.muCell`, `PositivityTheory.Rg.Rsw.L.fibEx`, `PositivityTheory.Rg.Rsw.L.partFT` (`LPartFT.lean:1-100`, `LPartFTA.lean:147-169`), `GlobalTheory.CompanionTheory.RCellP.rcell`, `PositivityTheory.Rg.Rsw.L.posExt`, `PositivityTheory.Rg.Rsw.L.approxId`, `PositivityTheory.Rg.Rsw.Em.eisMeas`, `GlobalTheory.CompanionTheory.QKAvg.{qk, modular_stab}`, `GlobalTheory.CompanionTheory.ColumnSplitting.{main, zp}`.

### Findings and repairs applied in `P4_S3_b.tex`
1. `res:P4.S3.R14.L8` statement (`WRONG` / `blocker`): fixed quantifier order in `(b)(i)` (`∀ g, ∃ C_g` independent of $F, b_0$, matching `PcBound`), eliminated $b_0$ rebinding clash in `(b)(ii)`, and noted the `L2` formulas define $\mathrm{zc}_{b_0},\mathrm{pc}_{b_0}$ for arbitrary $b_0\in\mathrm{Herm}_\rho(E)$.
2. `res:P4.S3.R14.L15` statement & `(c)(ii)` proof (`WRONG` / `blocker`): changed "closed subset $C\subset\{T\in\mathrm{Herm}_{\mathsf t}(e_S\A_E):T\ne 0\}$" (and "closed subset of $e_S\A_F\setminus\{0\}$" in proof) to subsets closed in $\mathrm{Herm}_{\mathsf t}(e_S\A_E)$ (resp.\ $e_S\A_F$), matching `IsClosed C` in `ApproxId`; clarified covolume-$1$ $\mu$ in `(b)(ii)`.
3. `res:P4.S3.R14.L15` `(b)(ii)` proof (`blocker`): replaced false claim "$(\Weil_V(\gamma)\Psi)(0)=\Psi(0)$ for $\gamma\in G_{\mathrm{std},\mathsf n}(F)$" with the true proof from `LPartFTA.lean:147-169` and `LPartFT.lean:25-88` via $\Psi(0)=\int_{\mathcal F}\Theta(\mathrm H(0,y)\Psi)\,d\mu(y)$, Heisenberg covariance, $G_{\mathrm{std},\mathsf n}(F)$-invariance of $\Theta$, and the rational Levi column-swap $\gamma_Q\in P_{\mathrm{std}}(F)$.
4. `res:P4.S3.R14.L9` `(a)` proof (`major`): fixed conjugation $n_{\mathrm{sh}}(y)i_{\rho,\mathsf p}(g_2)=i_{\rho,\mathsf p}(g_2)n_{\mathrm{sh}}(ya)$ and Jacobian $d\mu_{\rho,\mathsf p}(y)=\abs{\det a}_{\A_E}^{-\rho}d\mu_{\rho,\mathsf p}(y')$.
5. `res:P4.S3.R14.L9` `(b)` Step 1 proof (`major`): corrected $K(q):=\{u\in E^\rho:C\binom{u}{0}=0\}$ (first $\rho$ columns of the full lower-left $\mathsf n\times\mathsf n$ block $C$, matching `zKer`/`cellKer`), fixed $\mathrm{Herm}_\rho(F)\to\mathrm{Herm}_\rho(E)$, and displayed the explicit normal form $(C,D)$ (`rowC`/`rowD`).
6. `res:P4.S3.R14.L10` `(a)` Step 1 proof (`major` x2): fixed Levi-flow scaling $\lambda_j:=e^{j/(2\mathsf p[F:\Q])}$ at every $\tau\in\Sigma$ (giving $h_0(b_jx)=e^jh_0(x)$ and $\kappa_j=e^{-\mathsf p j}$), and fixed the finite-volume citation for $[\GL_{\mathsf p}^1(E)]$ from `\cref{res:A.6.3}` to `\cref{res:A.3.7}~(b)`.
7. `res:P4.S3.R14.L11` `(b)` proof (`major`): replaced bump supported in $\{1/2\le\norm{z}\le 2\}$ (which missed $\{\norm{z}<1/2\}$) with non-negative $\rho_0\in C_c^\infty$ equal to $1$ on $\{\norm{z}\le 1\}$ and supported in $\{\norm{z}\le 2\}$ (matching `LWMajA.lean:129`), with $c_0:=\sup_{g\in C,X}\abs{(\Weil_V(g)\Phi)(X)}$.
8. `res:P4.S3.R14.L12` Step 4 proof (`major`): corrected $\tau_\varpi:=\mathrm{diag}(I_{\mathsf n},\varpi I_{\mathsf n})$ (matching `tauM`), acting on the last $\mathsf n$ columns in `(b)`.
9. `res:P4.S3.R14.L14` `(b)` proof (`major`): corrected $V_1,V_2$ from neighbourhoods of $1$ in $U_f$ to neighbourhoods of $0$ in $K_j=f\A_E$ with $fu\in V_1\cap V_2$ (matching `NullSingOfIdemEx.lean:109-122`), and fixed $c_k\to c'_k$.
10. `res:P4.S3.R14.L16` `(a)` and `(b)` proof (`major` x2): fixed Haar substitution sign in `(a)` ($q'=qq_0$, $d\nu_Q(q)=\Delta_Q(q_0)\,d\nu_Q(q')$), and removed the erroneous $\xi'=(\xi_1,\xi_2-\xi_1 y)$ shift in `(b)` (`[z_p]=(i_0h_W^{-1}(x_0\oplus 0_t)+e\xi)\bigl(\begin{smallmatrix}I_r&y\\0&I_t\end{smallmatrix}\bigr)` holds directly with $\xi$, matching `ColumnSplitting.zp`).
11. Minor repairs (5): fixed $\mathrm{fc}_\beta(F)(g)=\mathrm{fc}_{b_0\oplus\beta'}(F)(q_a^{-1}g)$ in `L8(b)(ii)`; noted $\mathsf p=0$ in `L8(d)`; justified $\mathrm{res}_A(f(\cdot\,x))(1)=\mathrm{res}_A(f)(x)$ in `L10(b)`; clarified $(1+\norm{z})f_j(z)$ in `L13(a)(ii)`; gave explicit $t_j=jP_S^k/q_0^m$ in `L15(a)` and renamed $\mathrm{fib}(E)\to\mathrm{fib}(B_0)$ in `L15(b)(i)`.
12. Ledger verification: confirmed all 31 Pass-3 Ledger items and all dependencies of `PositivityTheory.Rg.Rsw.resCore` are genuinely proved; `0` Ledger remarks remain in `P4_S3_b.tex`.

## REFEREE 4 (independent check of the Pass 3 work, 9 Dec 2026)

Scope: `res:P4.S3.R14.L8`--`L16` (added), `res:P4.S3.R14.ledger` (changed), `res:P4.S3.R14` (proof changed). All Lean below was read with `analysis/rhq.py` (sig/src/file) and `analysis/rhx.py` (show/kids); snippets are pasted from tool output. Backup of the file before this pass: `build/scratch_ref4_P4_S3_b/P4_S3_b.before_ref4.tex`. Build `P4_S3_b_ref4`: OK, 80 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt; all 65 distinct cross-references resolve locally or in `label_index.tsv`; every `\Lean`/`\LeanRef` name in lines 714--1210 exists in the database; ASCII only, pure CRLF, 1210 lines.

### Statement audit (blind, Lean first)

STATEMENT-READ: `PositivityTheory.Rg.Rsw.MapsExist`, `HtExist`, `PcBound`, `PcFc`, `EisHol`, `ThTotal`, `Maps`, `Meas`, `zc`, `pc`, `FJ`, `Wz`, `Rsec`, `th`, `IsHt`, `IsLaw`, `eisS`, `IsTh`, `IsExt`, `RankLT`, `IsDiagInv`, `IsResMu`, `RSec`, `FJEis`, `ThTwist`, `ZUnfold`, `SphBound`, `ResMu`, `ResCore`, `HasLevel`; `PositivityTheory.PfSWUS.CoefData`, `PositivityTheory.PfSWUS.fc`; `GlobalTheory.IndefiniteRowSideFullHecke.ModerateGrowthSchwartz.schwartzA`; `GlobalTheory.PlaceGen.exists_levelOff_le`; in `WeakApproximationFinitePlace.lean`: `Pl`, `IsIdem`, `IntOff`, `Good`, `KOff`, `KAt`, `hermS`, `IsN`, `IsM`, `IsW`, `jn`, `ip`, `yv`, `qv`, `Free`, `IsOrb`, `Stg`, `IkD`, `ikp`, `orb`, `pch`, `Cut`, `cutF`, `cutR`, `IntAt`, `Cut.Kills`, `IdemEx`, `BumpEx`, `Major`, `GenG`, `GenK`, `WMaj`, `FixW`, `FixTh`, `ThProd`, `RowTotal`, `MuCell`, `IsFib`, `FibEx`, `PartFT`, `RCell`, `PosExt`, `ApproxId`, `EisMeas`, `NullSing`, `Trans`, `LatBound`, `QK`, `ThetaSideMeasure`, `JPos`; `PositivityTheory.GramSchwartzFunctions.BC.W`, `BC.Jt`, `IsCovolOneH`; `GlobalTheory.RegSW.stab`, `GlobalTheory.RegSW.absDet`, `GlobalTheory.RegSW.onX`.

Verdicts: `L8`--`L16` EXACT (`L8`(b)(i) is a correctly proved stronger form: the compact set $C_g$ is independent of $b_0$, while in `PcBound` it may depend on $b_0$, which is quantified first:
```
   164|   ∀ (D : D7) (n ρ p : ℕ) (hn : ρ + p = n) (M : Maps D hn) (m : Meas D ρ p) ψ, IsCharAF D.host.F ψ → ∀ b₀ : HermE D ρ,
   165|     (∀ F : G D n → ℂ, Continuous F → LeftInv (GF D n) F → Continuous (pc M m ψ b₀ F)) ∧
   166|     ∀ g, ∃ C : Set (G D n), IsCompact C ∧ (∀ z x y, ∃ γ ∈ GF D n, γ * (M.nzx z 0 * (M.nzx 0 x * (M.sh y * g))) ∈ C) ∧
```
the printed proof builds $C_g=C_0g$ with $C_0$ independent of $b_0$, as `PcB.pcBound` does). The archimedean family `θ : InfFam D` of `IsTh`/`schwartzA` is suppressed in the paper's notion of Schwartz--Weil family since `res:P4.S3.R14.L2` (not a change of this pass). `res:P4.S3.R14.ledger`: no Lean root; its claim that the proof of `res:P4.S3.R14` is complete was premature before the repairs below (DEVIATION), and is accurate after them; text unchanged. No printed statement was changed.

### Proof review: findings and repairs

1. `res:P4.S3.R14.L9`(b) Step 1 (blocker, REPAIRED). The printed argument killed the cosets with $K(q)\ne0$ by a rank-one direction $\nu=v_0v_0^*$ with $C(\nu\oplus0)=0$ and asserted $\mathbf e'(\tfrac12\operatorname{Tr}\operatorname{tr}(b_0\nu))\ne1$ "since $\det b_0\ne0$"; this fails when $v_0^*b_0v_0=0$ (e.g. $b_0=\mathrm{diag}(1,-1)$, which occurs: `L8`(b)(ii) and `L2`(b) use all diagonal invertible $b_0$). PROOF-READ `GlobalTheory.CompanionTheory.ZUnf.unfold_on` and `ZUnf.zUnfold`; STATEMENT-READ the input it uses:
```
    24| theorem _root_.GlobalTheory.T.nondegenerate_centre_character_cell : ∀ {D : D7} {n ρ p : ℕ} (hn : ρ + p = n) {ψ : AddChar (AF D.host.F) ℂ}, IsCharAF D.host.F ψ → ∀ (b₀ : HermE D ρ), b₀.1.det ≠ 0 →
    25|     ∀ (W : Submodule D.host.E (Fin ρ → D.host.E)), W ≠ ⊥ → ∃ ν : hermA D ρ, chz ψ b₀ ν ≠ 1 ∧
    26|     ∀ (γ u : G D n), γ ∈ GF D n → ∀ x : Matrix (Fin (n + n)) (Fin (n + n)) D.host.E, mat γ = x.map (incA D) → zKer hn x = W →
    27|       mat u = blk4 1 (bl hn ν.1 0 0 0) 0 1 →
    28|       ∃ q ∈ P D n, ∃ a : GL (Fin n) (AE D), blkA (mat q) = a.1 ∧ Matrix.GeneralLinearGroup.det a = 1 ∧ γ * u = q * γ
```
Fix (line 781): $\nu:=s(kw^*+wk^*)$ with $0\ne k\in K(q)$, $c=\operatorname{Tr}_{E/F}(w^*b_0k)\ne0$, $\mathbf e'(sc)\ne1$; the lower-left block of $q\,n_{\mathrm{zx}}(\nu,0)q^{-1}$ is $-C_\rho\nu C_\rho^*=0$, so it lies in $P_{\mathrm{std}}(\A_F)$ with unipotent Levi part; the orbit-wise unfolding and the translation argument are written out; pointer to the declaration above added.

2. `res:P4.S3.R14.L9`(b) Step 2 (major, REPAIRED). "The set of $\gamma$ satisfying (twist) is closed under multiplication" was unjustified with the base point fixed at $1$. PROOF-READ `GlobalTheory.CompanionTheory.ThTw.thTwist`, `ThTw.St_mul`, `ThTw.ratGen`:
```
   320| def St (M : Maps D hn) (ψ : AddChar (AF D.host.F) ℂ) (b₀ : HermE D ρ) (Ω : G D p → Mx D ρ p → ℂ) (γ : G D p) : Prop :=
   321|   ∀ (h : G D p) (z : hermA D ρ) (x y : Mx D ρ p), ∃ (z' : hermA D ρ) (x' y' : Mx D ρ p),
   322|     M.emb γ * (M.nzx z x * M.sh y) = M.nzx z' x' * M.sh y' * M.emb γ ∧
   323|     th ψ b₀ (Ω h) z x y = th ψ b₀ (Ω (γ * h)) z' x' y'
```
Fix (line 798): "good" elements are defined with an arbitrary base point $h$; closure under products is proved (as in `St_mul`, line 329 `h₁ (γ₂ * h) ...`); generators are checked at arbitrary $h$.

3. `res:P4.S3.R14.L12` Step 4(d) (blocker: outline at the essential step, REPAIRED). The weight formula rested on three assertions without argument or pointer: averaging over $P_-$ does not change the $\Gamma_2(\varpi^2)$-average, $i_D(T(\varkappa))=\rk c_{\bar\varkappa}$, and "counting fibres ... proportional". PROOF-READ `GlobalTheory.CompanionTheory.Jp.Cmp.jpCmp` (with `count`, `card_by_rank`, `sum_weight`, `twist_low`, `red_rank`, `dbl`), `Jp.jPos_of_idemEx`, STATEMENT-READ `Jp.JpCmp`, `Jp.JpHgt`, `Jp.JpUnif`, `Jp.JpPos`, `Jp.JpCondition`, `Jp.IsRed`, `Jp.Gam2`, `Jp.avgK`, `Jp.coY`, `Jp.tauM`:
```
    30| theorem twist_low : ∀ (O L : Type) [CommRing O] [IsDomain O] [IsDiscreteValuationRing O] [Field L] [Algebra O L] [IsFractionRing O L]
    31|     (n : ℕ) (ϖ : O), Irreducible ϖ → ∀ w : Lˣ, (w : L) = algebraMap O L ϖ →
    32|     ∀ x : GL (Ix n) (IsLocalRing.ResidueField O), x.1.toBlocks₁₂ = 0 →
    33|       ∃ j j' : GL (Ix n) O, inL j * tauM w = tauM w * inL j' ∧ resK j' = x := GlobalTheory.T.residue_upper_unipotent_lift
```
```
   146| theorem count {k : Type} [Field k] [Fintype k] (n i : ℕ) (hi : i ≤ n) :
   147|     Nat.card {g : GL (Ix n) k // iD g = i} * Fintype.card k ^ (2 * n * i) =
   148|       Nat.card {g : GL (Ix n) k // (lowerLeftBlock g).rank = i} * Fintype.card k ^ (n * n) := by
```
Fix (line 914): the double-coset classification (with pointer `GlobalTheory.T.parabolic_double_coset_of_equal_corank`), step (1) the lift $j=\tau_\varpi\tilde x\tau_\varpi^{-1}$, step (2) the row-reduction proof of $i_D(T(\varkappa))=\rk c_{\bar\varkappa}$ (pointer `GlobalTheory.T.reduction_corank_eq_rank_lower_left`), step (3) the count $q^{\mathsf n^2}\#\{\rk c=i\}=q^{2\mathsf ni}\#\{i_D=i\}$ via fibres of $g\mapsto(c_g\,d_g)$, completions of $D$ to full rank, and $R_\rho P_{\mathsf n-\rho}=R_{\mathsf n-\rho}P_\rho$ (pointer `Jp.Cmp.count`); recomputed by hand: both sides equal $c_1R_iP_{\mathsf n-i}q^{\mathsf n^2+\mathsf ni}$.

4. `res:P4.S3.R14.L12` Step 5 (blocker, same proof, REPAIRED). "Choosing a shift $Y_0$ so that the kernel splits cleanly yields $V,W$ with $q^{i_D(gn_U(Y_0+Y))}=\#\{v\in V:vY\in W\}$" was asserted. PROOF-READ `GlobalTheory.CompanionTheory.Jp.Pos.split_exists`, `Pos.count_sV`, `Pos.iD_card_sub`, `Pos.iD_card_wM`, `Pos.jpPos`:
```
   126| theorem split_exists (C D : Matrix (Fin n) (Fin n) k) :
   127|     ∃ Y₀ : Matrix (Fin n) (Fin n) k, ∀ x₁ x₂ : Fin n → k, ∃ x : Fin n → k,
   128|       x ᵥ* C = x₁ ᵥ* C ∧ x ᵥ* (D + C * Y₀) = x₂ ᵥ* (D + C * Y₀) := by
```
```
   163| theorem iD_card_sub (g : GL (Ix n) k) :
   164|     ∃ Y₀ : Matrix (Fin n) (Fin n) k, ∃ V W : Submodule k (Fin n → k), ∀ Y : Matrix (Fin n) (Fin n) k,
   165|       Fintype.card k ^ iD (g * nU Y₀ * nU Y) = Nat.card (sV V W Y) := by
```
Fix (line 933): construction of $Y_0$ from a complement $Z'$ of the left kernel of $c_g$, surjectivity and injectivity of $x\mapsto(xc_g,xd')$, and the bijection onto $\{v\in V:vY\in W\}$, with pointer `Jp.Pos.iD_card_sub`. The rest of Step 5 (reindexing, non-negativity of the character sums over subgroups, positivity at $w_M$) was re-derived and is correct.

5. `res:P4.S3.R14.L15`(c)(iii) (major, REPAIRED). The passage from the algebra $A$ to $\xi_P$ and the vague convergence $m_k\to\nu_0$ were asserted in one clause; also $f_1=\Phi_1([z])\overline{\Theta(1,y_B(z))}$ is not in $A$. PROOF-READ `PositivityTheory.Rg.Rsw.Em.eisMeas` (top level), STATEMENT-READ `Em.Dens`, `Em.SigLaw`, `Em.OrbEx`, `Em.AlgRich`, `Em.AlgStab`, `Em.HermScale`, `Em.algA`, `Em.sig`:
```
    31|     (∀ f f₀ : X → ℂ, Continuous f → Continuous f₀ → (∀ z, 0 ≤ (f₀ z).re ∧ (f₀ z).im = 0) → Integrable f σ → Integrable f₀ σ →
    32|       Integrable (fun x => ∫ z, f z * k x z ∂σ) lam → Integrable (fun x => ∫ z, f₀ z * k x z ∂σ) lam →
    33|       (∀ ε : ℝ, 0 < ε → ∃ f₁ : X → ℂ, Continuous f₁ ∧ HasCompactSupport f₁ ∧ ∀ z, ‖f z - f₁ z‖ ≤ ε * (f₀ z).re) →
    34|       ∫ x, ∫ z, f z * k x z ∂σ ∂lam = ∫ z, f z ∂ν) ∧
```
Fix (line 1077): hypotheses of (i) for $A$ stated; vague convergence proved by a Stone--Weierstrass approximant $ab$; the Fatou-type bound $\int f_0\,d\nu_0\le\liminf\int f_0\,dm_k$; the majorant $f_0$ built from $\Phi_0$ of `L13`(a)(ii) and a bump family $\Theta_0$ of `L13`(a)(i),(b)(i); the $\varepsilon$-argument written out.

6. Minor repairs. (a) `L8`(a): continuity of the height $H(p\varkappa)=\abs{\det a_P(p)}$ was not argued; PROOF-READ `GlobalTheory.CompanionTheory.HtEx.htExist`, `HtEx.isHt_of_isHeight`, `HtEx.continuous_of_decomp`:
```
    70|   refine ⟨continuous_of_decomp HeightExists.isClosed_P HeightExists.isCompact_K H delta continuous_delta
```
closed-map argument and pointer added (line 733). (b) `L10`(a) Step 2: the use of the disjointness of the $\Gamma$-translates of $U_1$ made explicit, pointer `GlobalTheory.CompanionTheory.SphPole.setLIntegral_le_of_disjoint` (PROOF-READ `SphPole.sphBound_of_htExist`; file `SphericalBoundOfHeights.lean` read for the list of steps) (line 827). (c) `L11`(c): the integer $N_0$ must clear the denominators of $x_{0,f}$, not of $x_{0,f}^{-1}$, since $\xi\in x_{0,f}k_f\operatorname{supp}(g_f)$; PROOF-READ `PositivityTheory.Rg.Rsw.L.latBound`, `LLatBound.gen_all`:
```
    35|   have e : (γ * x₀ * a * k)⁻¹ = (k⁻¹ * a⁻¹ * x₀⁻¹) * γ⁻¹ := by group
```
(line 865). (d) `L12` Step 3: the pair $(\det a,(\det d)^{-1})$ and why its two absolute values agree (determinant of the Iwasawa factor is a unit) made explicit (line 896). (e) `L13`(a)(ii): the majorant must use only the finite-adelic factors $\mathbf 1_W$ of the row bumps (with the archimedean bump the product would vanish for large $x_\infty$); STATEMENT-READ
```
    44|     ∃ Φ₀ ∈ schwartzA θ a b, Good S e Φ₀ ∧ (∀ x, 0 ≤ (Φ₀ x).re ∧ (Φ₀ x).im = 0) ∧
    45|       ∀ x, IntOff S x → GlobalTheory.Unf.InBox K x → Φ₀ x = F₀ (cA θ x)
```
(`PositivityTheory.Rg.Rsw.L.LMajor.bumpMaj`; PROOF-READ `L.major`), pointer added (line 967). (f) `L15`(a): in the decomposition $x=q\,(wn_B(\tau(x)))\,u$ the $(1-e)$-component of $u$ must be $w^{-1}k_0$, not $k_0$; STATEMENT-READ
```
    31| def Decomp : Prop := ∀ (D : D7) (p : ℕ) (nb : hermA D p → G D p), IsNMap nb → ∀ w, IsW w → ∀ (S : Finset (Pl D)) e, IsIdem S e →
    32|   ∀ g ∈ cell e, ∀ y : hermS D p e, mm (e • cB g) y.1.1 = e • dB g →
    33|     ∃ q ∈ P D p, ∃ u ∈ KOff D p S, g = q * (w * nb y.1) * u ∧ ∀ x : hermS D p e, nb x.1 * u = u * nb x.1
```
PROOF-READ `PositivityTheory.Rg.Rsw.Cell.muCell`, `Cell.muCell_of`; STATEMENT-READ `Cell.cell`, `Cell.CellAlg`, `Cell.Move`, `Cell.SmallRat`, `Cell.FewC`, `Cell.SetC`, `Cell.InvM`, `Cell.Few`, `Cell.NullC`, `Cell.IsCell`, `Cell.CellFormula` (line 1047).

7. Proofs found SOUND (no change beyond the minors above), with the Lean read: `L8` (PROOF-READ `PcB.pcBound` with `PcB.reduce`, `EisHolFam.eisHol_of_htExist`, `ThTot.thTotal`/`ThTot.core`; STATEMENT-READ `T.jacobi_maps_exist`, `T.partial_constant_fourier_coefficient`, `T.fourier_zero_holds`); `L9`(a) (PROOF-READ `RSecPf.rSec_of_htExist`, `RSecPf.wz_family`, `RSecPf.rsec_family`, `RSecPf.rsec_levi`, `RSecPf.rsec_unip`, `RSecPf.rsec_law`; the parabolic-law exponent $z+\mathsf n/2+\rho/2-\rho=z+\mathsf p/2$ re-derived); `L9`(b) Step 3 (PROOF-READ `FJE.fjEis`, STATEMENT-READ `T.theta_fourier_jacobi_lattice_swap`); `L10` (Steps 1--3 re-derived, including $\kappa_j=e^{-\mathsf pj}$ and $1/(1-e^{-\varepsilon})\le2/\varepsilon$; `resMu` read at top level); `L11` (PROOF-READ `PlaceGen.exists_levelOff_le`, `L.latBound`); `L13`(b),(c); `L14` (Free from the left inverses, frame completion Gram matrix, covering exponent $(\mathsf t-1)+\mathsf r<\mathsf r+\mathsf t$ re-derived); `L15`(a),(b),(c)(i),(ii) (PROOF-READ `L.fibEx`, STATEMENT-READ `T.siegel_weil_hermitian_formula`, a literature statement matching `res:A.5.4`); `L16` (PROOF-READ `QKAvg.qk`, `QKAvg.modular_stab`; the support identities $z_1^*G_Bz_1=b_0$, $y_B=y$, $q_B=0$ and the Fubini order re-derived); `res:P4.S3.R14` (PROOF-READ `PositivityTheory.Rg.Rsw.resCore`, `PositivityTheory.Rg.Rsw.L.resCore`; the assembly in Steps 2--3 matches the hypotheses of `L2`, `L5`, `L6`, `L7`).

8. Ledger: no remark titled "Ledger" in the file before or after this pass. The 31 items of the 2 Dec Ledger (`resCore` cone) are on the page after repairs 1--5; `res:P4.S3.R14.ledger` stays a non-Ledger remark. Nothing restored.
