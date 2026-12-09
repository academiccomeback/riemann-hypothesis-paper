# Statement audit W2B6_a (P6_S2, P6_S3, P6_S4_a, P6_S4_b; batch-restricted list)

Auditor: Claude (Opus 5.5), 2 Dec 2026. Scope: the 44 results named in the batch paragraph, as they stand in the files.
Method: for each result, the first Lean root was read with `rhq.py sig/src`, and the structures and predicates it
uses were unfolded (listed per row). Files changed: `sections/P6_S2.tex`, `sections/P6_S3.tex`, `sections/P6_S4_b.tex`;
each recompiled with `build_section.py` (0 undefined control sequences each). No proof needed repair.

Counts: 44 audited; 32 EXACT; 6 DEVIATION; 4 WRONG; 2 NOT CHECKED; 9 statements corrected; 0 needing proof repair.

## Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| P6.S2.R03.rem | `Formalism.MainNotions.TaylorLogMetric.IsChi` | WRONG | basic family printed with exponents $N'/2$, $-N/2$ for all $N,N'$; Lean `Base.chiFac` uses natural-number division `N'/2`, `N/2` (fault (a)); at odd $N$ or $N'$ the printed power is ill-defined. Also "isometry integral at $p$" undefined (Lean `IsoK.AtP`). | exponents written $\lfloor N'/2\rfloor$, $-\lfloor N/2\rfloor$ with a parenthesis (equal to $N'/2,-N/2$ for admitted pairs); "integral at $p$" spelled out as `AtP` |
| P6.S2.R06b.L1 | `GlobalTheory.OddTheta.sgStar_laws` | EXACT | all seven conjuncts (entire, $\sigma'(0)=1$, odd, $U_\omega$-law with $\operatorname{sg}$, zeros $=\Lambda$, uniqueness $G=G'(0)\sigma^\ast$, addition formula for $z_1,z_2\notin\Lambda$, homogeneity) match; `U1`, `sgStar` unfolded | -- |
| P6.S2.R06b.L2 | `GlobalTheory.ThetaConj.latticeTranslationOperator_add_exists_const` | EXACT (stronger: explicit constant, which is the witness of the Lean proof) | (ii), (iii) checked against `sgStar_conj`, `evenTheta_conjugateLattice`, `taylorCoeff_complexConj_conjugate`, `twoTorsionCMPoint_complexConj`, `two_torsion_unique` ($w_0(1-w_0)=2\kappa_d$) | -- |
| P6.S2.R06b.L3 | `GlobalTheory.T.admJ_and_torsion_data_algebraic` | EXACT | (i) printed without `admG1 D` (unconditional, `induced_type`), classical proof; (ii), (iii) are weaker than `galCurve`/`galStar` (only $C\to C$ embeddings; lattice with $w_0$-stability), as the note after the proof says; `Crv`, `DataIn`, `StarPt`, `FixK`, `lamConj` unfolded | -- |
| P6.S2.R08.L2 | `GlobalTheory.ThetaInter.inter_mem_fixedBy` | EXACT | hypotheses `IsHerm`, finiteness, `IsSemiChar` on both, `IsSelfDual` $\Lambda_2$; (b) = `inter_inter`, `card_eq_card`; representative independence proved in text; `inter`, `relIdx`, `IsSelfDual`, `IsSemiChar`, `altE` unfolded | -- |
| P6.S2.R08.L3 | `GlobalTheory.Mem.Col2.ThetaVec.std_line` | WRONG | (a) is for $\omega_0\in\C$ (Lean `std_line` has only $\omega_0/2\notin L$), but $\chi_{\Lambda,\omega_0}$ is defined in P7.S5.R05.D1 (b) only for $\omega_0\in L$: the statement is ill-defined for $\omega_0\notin\Lambda$ (object not defined). (b) adds $\omega_0\in\Lambda$ to clauses that Lean has without it (harmless weakening, needed by the cited P7.S5.R05.L5 (e)). | defined $\chi_{\Lambda,\omega_0}(\omega)=\psi_\Lambda(\omega)\exp(\pi i\im H_\Lambda(\omega,\omega_0))$ inline for any $\omega_0$ (Lean `stdChar`, `thetaZeroCharacter`) |
| P6.S2.R08.L4 | `GlobalTheory.Mem.Col2.ThetaVec.fourthRoot` | EXACT | `FourthRoot` matches clause by clause (`blk4`, `pow4`, `tens4`) | -- |
| P6.S2.R08.L5 | `GlobalTheory.Mem.Col2.ThetaVec.thetaVector` | EXACT | (S1)-(S5) = `StdData` fields (`per`, `half`, `isom`, `alpha0`, `betaStd`, `betaSemi`, `betaAlpha`, `selfDual`, `idx₁`, `idx₂`); $\mathbb K$ = `kernel4` | -- |
| P6.S2.R08.L6 | `GlobalTheory.FourthRootStd.stdOK` | EXACT (stronger: the intermediate facts (a)-(e)) | hypotheses curve ideal + twelfth root; `Base.StdOK` = `StdData` for the base | -- |
| P6.S2.R08.L7 | `GlobalTheory.Mem.Col2.WeilVac.thMM_spec` | EXACT | `IsThM` = ($\Theta$1) ∧ ($\Theta$2); `thM` = `Classical.epsilon`; `kappa_ne_zero` | -- |
| P6.S2.R08 | `GlobalTheory.PdvKm.kmapRat_kerEntC'` | EXACT | (i) is the abstract form of `KmapRat` with `WtTie`, `VQTie`, `RK`, `UnfIs`, `JetInVV`, `Kmap`, `jetC` (unfolded); the `LevFree` hypothesis of the root is disclosed in R08.rem; (ii) vs `Stab0`, `LevelData`/`ColLevel` (`Uloc_g`, `stabI_range`, `iwU`); (iii) vs `Base.AlgT`, `TransAlg` (entireness proved in text) | -- |
| P6.S3.R01 | `GlobalTheory.ChainOnto.PiLocalization₂` | WRONG | (C4) uses $\mathbf e_{i,\tau}$ for $0\le i<m$ (and the file uses $\mathbf b_{i,\tau}$, $\mathbf e_{j,\tau}$ 0-based throughout), while the declared source (P3.S4.R01, P4.S3.R11b) numbers $e_1,\dots,e_m$, $b_1,\dots,b_m$: $\mathbf e_{0,\tau}$ undefined, off by one. Lean `Com.Is.exp`: `HasInfExp (c.μ (j+1)) τ (-(D.hc τ).e j)`, `j : Fin m` (0-based). FA6 correction of $\chi_L$ (product $i=1..j_L$) confirmed against `DIV.levFn`; (2), (3), (5) confirmed against `Twist.Is`, `Lev.datY`, `IsStage`, `PiLocalization₂.Is`; (13) against `stepPar`, `LFun.seg`, `chainPar`. Items (4), (6)-(12) not re-unfolded. | in (C4) the convention $\mathbf e_{i,\tau}=e_{i+1}(\tau)$, $\mathbf b_{i,\tau}=b_{i+1}(\tau)$ ($0\le i<m$, numbered from $0$ as in the formalization) is stated for the rest of the section |
| P6.S3.R03.L1 | `GlobalTheory.T.exists_injective_intertwiner_of_lowest_type` | EXACT | `admQ7`, `admQ8` are theorems (`highestWeight_tensor`, `pbw_induced`); `UGKMod`, `IsHW`, `casimir`, `blattner`, `IsParam`, `GapGt`, `rhoSq`, `IrrGK` unfolded | -- |
| P6.S3.R03.L2 | `GlobalTheory.T.exists_jointHarm_highestWeight_and_map_mem_genSub` | WRONG | $\deg_{\mathsf z}(\mu)=\sum\abs{\mu_i\mp\mathsf c}$ used the letter $\mathsf c$ (undefined here; $\mathsf c$ is the representation of R03 (d)) while defining $\mathsf z=\frac{\mathsf a'-\mathsf b'}2$; Lean `degW (cPair r s)` | $\mathsf c\to\mathsf z$ in the formula |
| P6.S3.R03.L3 | `GlobalTheory.T.exists_provA_discreteSeries_archimedeanRallis` | DEVIATION | root has hypotheses `Published.DiscreteSeriesCover`, `Published.HarishChandraModules` (A.6.1, A.6.2), named only in the proof; (R4) "(resp. $H_{\lambda''}$)" readable as a change of target. (R0)-(R6), theta data, gaps checked against `HasParam`/`vogan`, `DiscreteSeriesBlattner`, `admQ5`, `ARi`, `ARii`, `ARiiiUp/Down/Line`, `ARv`, `HypA`, `HypG`, `HypGm`, `lamA`, `lamA'`, `lamM'`, `JointHW`, `UnitHW`, `mcoef`, `eFun` | added "Assume A.6.1 and A.6.2."; (R4) now "(resp. $\mathsf I:H_\lambda\times H_{\lambda''}\to\mathcal H$)" |
| P6.S3.R03 | `GlobalTheory.T.archimedeanThetaCorrespondence_towers_real_data` | DEVIATION | root is `DiscreteSeriesCover → HarishChandraModules → ∀ D, ArchOnRecord D`; statement did not name the two hypotheses. `ArchOnRecord`, `NodeGap`, `ChainLower`, `PairTop`, `PairLower`, `ItLaw`, `IoLaw`, `alS`, `alT`, `parDef` unfolded (0-based $e$, see R01) | added "Assume A.6.1 and A.6.2." |
| P6.S3.R04.L1 | `GlobalTheory.ChainTw.TwLaw.vecLawQ` | EXACT | (a) = `VecLaw` with `levChi`, `levChi'⁻¹`; (b) = third and last two clauses of `twistedChainStep_fockVectors_spherical_offS` under `ForStepQ` (node gap); `VacFin`, `IsLatVac`, `latO` unfolded | -- |
| P6.S3.R04.L2 | `GlobalTheory.T.linearModel_twistPlace_in_thetaFunctions` | EXACT | `ForStepQ`, `omTwo`, `SplitWeil.om`, `VolumeFlatSection.datum` ($\mathsf h_\xi$ = `datum ξl⁻¹`) unfolded | -- |
| P6.S3.R04.L3 | `GlobalTheory.T.lowerBlockParameter_transfer_invariantPairing` | EXACT | `IsGen`, `IsTOp`, `IsReps`, `genVal`, `segL` unfolded | -- |
| P6.S3.R04 | `GlobalTheory.T.chainThetaLiftUpLowerBlockParameter_proof` | DEVIATION | root `CuspRapidDecay → ∀ D, UpQ D`; (a) roots `chainThetaLiftUp_parameter_of_transfer`, `thetaChainUpwardLift_heckeParam_transferred` carry `CuspRapidDecay`, `Hk3.HoweUnram` (and `LevFacts`, proved: `LevelFacts.levFacts`); (c) `lowerBlockParameter_of_one_nonzeroValue : SoftQ D → QOfVal D`, `SoftQ` from `softQ_all : HarishChandraFinite → CuspRapidDecay → …`. None named in the statement. FA6 quantifier fix confirmed (`UpPar` untwisted, `UpParQ`/`UpQ` twisted). | added "Assume A.6.3, for (a) Howe's lemma (P4.S5.R01 (a)), and for (c) Harish-Chandra's finiteness theorem (A.6.2)." |
| P6.S3.R05.L1 | `GlobalTheory.T.thetaLift_upward_multiplicity_cuspidal_realType` | DEVIATION | root carries `DiscreteSeriesCover`, `HarishChandraModules`, `CuspRapidDecay`, `CasselmanWallach`, named only in the proof; node gap in place of `ChainPar` disclosed. `LiftsM`, `MultT … ∅ 1` checked | added "Assume A.6.1, A.6.2 (with the Casselman–Wallach theorem) and A.6.3." |
| P6.S4.R02.L8 | `GlobalTheory.T.evenThetaChain_finiteDimensional_and_peterssonProducts` | EXACT | (a),(b) `FinDim`, `MetEx` over `EvenOnto.ForStage` ($j\le m$); (c),(e) `multiplicity_vanishing_and_same_params_subspace`; (d) `EigSpan`, `ParOfVal`, `ParIndep`; (f) `ParBound` | -- |
| P6.S4.R02.L9 | `GlobalTheory.T.evenThetaChain_LValues_ne_zero_and_params_injective` | EXACT | `ChainL` ($k<m$), injectivity of `chainPar` placewise | -- |
| P6.S4.R02.L10 | `GlobalTheory.T.even_theta_step_adjoint_nonzero_transferred_params` | EXACT | conclusion = `StepUp` (adjoint with `stepPar (χ k) (χ k) t B`); root conditional on intermediate statements (`FinDim`…`UpNe`), the paper assumes the A-list instead (completeness of (A1), (A2) is the open item of rem:P6.S4.R02.ledger, a proof matter) | -- |
| P6.S4.R02.L2 | `GlobalTheory.T.twist_even_surjective_of_representatives` | EXACT | all 11 published hypotheses named (A.5.2, A.5.3 added beyond Lean, harmless); `OntoAll` | -- |
| P6.S4.R02.L3 | `GlobalTheory.T.testGridCommonData_properties_hold` | EXACT | `ComOK` = `OffQOfSizeRows.Gap` (with `Sizes`: $j+1<m$ 0-based $=1\le l<m$) of `(gridCom W).Is`; `gridCom`: $n=r+1$, $t=$`sLen`$-1=r+5$, $\chi'_\kappa=\chi_{m-\kappa}^{-1}$, $\mathsf a_\kappa=-\mathrm{cen}$ | -- |
| P6.S4.R02.L7 | `GlobalTheory.T.core_chain_pre_steps_exist_of_depth_congruence` | EXACT | hypothesis `DepFixed` is a theorem (`DepthFix.depFixed`); `PreOK`, `PreStep` (weil, par, vac, sph, law, supp), `Exch`, `Dep` match (i)-(v) | -- |
| P6.S4.R02.L11 | `GlobalTheory.ItOnto.kfinSpan_le_span_it` | EXACT (stronger: drops `DiscreteSeriesCover`, which the Lean proof never uses) | `IsWeilExp`, `IsVacVec`, `IsItW` | -- |
| P6.S4.R02.L5 | `GlobalTheory.T.core_chain_composites_exist_lift_combinations` | EXACT | hypotheses A.6.1-A.6.3 (CW in A.6.2), `DepFixed` (theorem), `CoreModels` (from A.6.1); `ChainEx` matches | -- |
| P6.S4.R02 | `GlobalTheory.T.twist_core_surjective` | EXACT (stronger: without `FunPr.ThetaLocalInputs`, as recorded by FA6) | `SepRows.CoreOnto` under `Gap` | -- |
| P6.S4.R04.L2 | `GlobalTheory.T.exists_vacuumVector_principalCongruenceSupport` | EXACT | FA6 fixes confirmed ($\U(\mathsf A)_Z$ defined, $\varphi$); second sentence = `definite_real_group_fixes_split_space_weil_vacuum` | -- |
| P6.S4.R04.L4 | `GlobalTheory.T.doubling_integrals_vanish_of_all_lifts_vanish` | EXACT | `SigOK A`, `IsPosDef A`, no condition on $W$; $F_0$ renaming confirmed | -- |
| P6.S4.R04.L7 | `GlobalTheory.T.levelPlaces_integral_nonzero_constant` | EXACT | `Defin`, `OrthDec`, three Weil data, `Places`, `prin`, `openOff`, `prinInf` match | -- |
| P6.S4.R05.L1 | `GlobalTheory.T.doublingEulerProductFarRight_of_rapidDecay_unramified` | EXACT | `EulerRight`, `Pair`, `Unram` unfolded; `A0` = cusp forms (as printed) | -- |
| P6.S4.R05.L2 | `GlobalTheory.LiftPoleObj.simplePole_of_hecke` | EXACT | `SimplePole`, `Hyp`, `Concl`, `IsZetaCont`, `HasSimplePole`, `liftFam` unfolded; A.4.6 named | -- |
| P6.S4.R05.L3 | `GlobalTheory.T.thetaLift_nonvanishing_onString_of_definiteDown` | EXACT | `DownNe` = (DN), `NonVan` | -- |
| P6.S4.R05.L4 | `GlobalTheory.DownLift.Params.paramsEx` | DEVIATION | root `CuspRapidDecay → … ParamsEx`; (iv) root `unramifiedThetaCorrespondence_all_goodPrimes` carries `CuspRapidDecay`, `Hk3.HoweUnram`; statement named neither (proof uses A.6.3, P4.S5.R01/R02) | added "Assume A.6.3 and, for (iv), Howe's lemma (P4.S5.R01 (a))." |
| P6.S4.R05.L8 | `GlobalTheory.DownLift.SplitGen.exists_same_images_matrix` | DEVIATION (not edited) | fault (c): the first root is a simultaneous form (a family of maps $M_i$ into the space `invFun` of $\GL(\cO)$-invariant Schwartz functions and a submodule $G$); the printed (a) is its one-function special case, (a)-(c) being the later roots (`parahoric_schwartz_mem_span_translates`, …). The printed form is true, and the simultaneous assembly is done in step (S3) of the proof of L9. | none: strengthening the statement would need a new proof; editors may reorder the Lean line (roots 2-5 first) instead |
| P6.S4.R05.L9 | `GlobalTheory.T.local_generation_thetaFun_at_type_prime` | NOT CHECKED | top level matches (`Given`, `FullP`, $v\in\Sigma$ over a level place, `TypeIn` unfolded); `CleanIn`, `LikeOff`, `StepGen`, `dropPl` not unfolded. Lean root has no `HoweUnram`; the printed extra hypothesis is harmless | -- |
| P6.S4.R05.L10 | `GlobalTheory.T.thetaFunction_levelType_mem_span_translates` | NOT CHECKED | top level matches (`HoweUnram`, `Given`, `FullP`); `TypeVec`, `Clean`, `Gen` not unfolded | -- |
| P6.S4.R05.L11 | `GlobalTheory.GoodTypeNoChi.seriesKillsAvg` | EXACT (stronger: any labelling relative to the label datum; the proof uses only the labels of $\GL_1$ characters) | `SeriesKillsAvg` | -- |
| P6.S4.R05.L5 | `GlobalTheory.T.thetaLift_generation_at_realPlaces` | EXACT | (i)-(iv) = `GenInf`, `GenFin`, `GoodMem`, `GoodNoChi`; FA6 (G7) arrangement and Howe for (ii) confirmed; the integrability/equivariance preamble not re-unfolded | -- |
| P6.S4.R05.L6 | `GlobalTheory.DownLift.typeNZ_of_nonVan_gen` | EXACT | hypotheses `NonVan`, `GenInf`, `GenFin`, `GoodNoChi`, `GoodMem` = (a), (b); conclusion `TypeNZ` | -- |
| P6.S4.R05 | `GlobalTheory.T.liftInj_and_nonVan_typeNZ_of_given` | EXACT | published hypotheses A.6.3, A.5.8 (two), A.4.6, Howe = "classical inputs"; `LiftInj`, `NonVan`, `TypeNZ` match (i)-(iii) | -- |

## Details of DEVIATION and WRONG results

### P6.S2.R03.rem (WRONG, corrected)
Lean (`Formalism/LocalToGlobal/KernelLattices/LateralTheory.lean:173-178`):
```
def chiFac (χ) (N N') (L) (L') : ℂ :=
  χ (detId D (stdL D N) L) ^ (((N' / 2 : ℕ) : ℤ)) * χ (detId D (stdL D N') L') ^ (-((N / 2 : ℕ) : ℤ))
def eNat (χ) : FamE D := fun N N' L L' z => chiFac χ N N' L L' * B.thMoved N N' L L' z
```
`FamE` assigns a function to all $N,N'$ (not only admitted pairs); `N'/2` is truncated division. The printed
$\chi(\cdot)^{N'/2}$ is meaningless for odd $N'$ (a non-integral power of a complex number). Now
$\lfloor N'/2\rfloor$, $-\lfloor N/2\rfloor$, with the remark that these are $N'/2$, $-N/2$ for admitted pairs (the only
ones used; R08 (iii) Step 2 already argues with even $N,N'$). Also, `KapChoice.gaP_at : (gaP p).AtP p` where `IsoK.AtP`
requires: for $x\in(\mathfrak b^{-1})^4$ an integer $s$ prime to $p$ with $s\gamma(x)$ integral, and for integral $v$ an $s$ prime
to $p$ with $s\gamma^{-1}(v)\in(\mathfrak b^{-1})^4$; the printed "integral at $p$" is now this condition.
Other clauses confirmed: `IsChi`/`N1` (multiplicativity on $\mathfrak a\bar{\mathfrak a}=\cO_E$, value on `unitary`),
`IsTwoTorsionPointUnkilled`, `Base`, `IsoKG.isom`, `KapChoice` (`SplitK`: $p=2$ or $(-d/p)=1$), `KapChoice.kappa` (finprod),
`IsThM`, `thM` (epsilon), `kernel4`, `inter`, `F0`, `tensPow`, `Iop`, `al`, `thHalf`, `thMoved`, `detId`, `lamMM`, `AA0`$=\mathfrak b^{-1}$;
the ties use the host curve ideal (`KerEntTied.cc_rec : cc = D.host.ccK`).

### P6.S2.R08.L3 (WRONG, corrected)
Lean `std_line {ω₀} (h0 : ω₀ / 2 ∉ L.lattice) (hα : ∀ x ∈ stdLat L n, α x = stdChar L ω₀ x) …`, with
`stdChar L ω₀ x = ∏ i, thetaZeroCharacter L ω₀ (x i)`, `thetaZeroCharacter L ω₀ ω = semiChar L ω * exp(π i · altE L ω ω₀)`:
defined for every $\omega_0\in\C$. The paper's $\chi_{\Lambda,\omega_0}$ (P7.S5.R05.D1 (b)) is introduced only "for $\omega_0\in L$
with $\omega_0/2\notin L$", so part (a), stated for $\omega_0\in\C$, used an undefined object when $\omega_0\notin\Lambda$. The
formula is now given in the statement for any $\omega_0$. The proof already works with this formula.

### P6.S3.R01 (WRONG, corrected)
Lean `Com.Is.exp : ∀ (j : Fin D.R.m) τ, HasInfExp D (c.μ ((j : ℕ) + 1)) τ (-(D.hc τ).e j)` (0-based `e`), and likewise
`NodeGap` (`(D.hc τ).b ⟨i+1,h⟩ - (D.hc τ).b i`, `i+1<m`), `alS`, `alT`, `parDef` (`-(D.hc τ).e i`). The paper defines
$\mathbf e=(e_1,\dots,e_m)$, $\mathbf b=(b_1,\dots,b_m)$ (P3.S4.R01 (a); P4.S3.R11c (2): "$\mu_j$ having archimedean exponent $-e_j$",
$1\le j\le m$), but P6_S3 writes $\mathbf e_{i,\tau}$, $0\le i<m$, in (C4), in the node gap, in $\alpha_S,\alpha_T$ and in R03, i.e.
silently 0-based: $\mathbf e_{0,\tau}$ is undefined and (C4) read literally is off by one. The convention
$\mathbf e_{i,\tau}=e_{i+1}(\tau)$, $\mathbf b_{i,\tau}=b_{i+1}(\tau)$ is now stated in (C4), the first numbered use; with it the
later uses (node gap, $\alpha_S,\alpha_T$, R03) agree with the Lean.

### P6.S3.R03.L2 (WRONG, corrected)
Lean: `degW (cPair r s) μ`, `degW c μ = ∑ a, |shiftNu c μ a|`, `shiftNu c μ (inl i) = μ i - c`, `(inr j) = μ j + c`,
`cPair r s = (r - s)/2`. The printed formula used $\mathsf c$ (the letter of the representation in R03 (d)) for the constant it
had just named $\mathsf z$. Replaced by $\mathsf z$.

### P6.S3.R03.L3, P6.S3.R03 (DEVIATION, corrected)
`exists_provA_discreteSeries_archimedeanRallis : Published.DiscreteSeriesCover → Published.HarishChandraModules → ∃ X : ProvA, …`
and `archimedeanThetaCorrespondence_towers_real_data : Published.DiscreteSeriesCover → Published.HarishChandraModules → ∀ D, ArchOnRecord D`.
These are A.6.1 and A.6.2 (P15_S6 Lean lines). The paper states such published hypotheses with "Assume …" (e.g. P6_S4_a
R02.L8, L10, L11, P6_S4_b R05.L1, L2); here they were named only in the proofs. Added. For R03.L3 (R4), Lean
`ARii … ∃ Tm : H_λ →L H_λ' →L Fock.H` (resp. $H_{\lambda''}$ in the mirror case): the printed "(resp. $H_{\lambda''}$)" after the
target could be read as a change of target; now explicit.

### P6.S3.R04 (DEVIATION, corrected)
Lean: `chainThetaLiftUpLowerBlockParameter_proof : Published.CuspRapidDecay → ∀ D, UpQ D`;
`chainThetaLiftUp_parameter_of_transfer : CuspRapidDecay → Hk3.HoweUnram → ∀ D, UpParQ D`;
`thetaChainUpwardLift_heckeParam_transferred : CuspRapidDecay → HoweUnram → ∀ D, LevFacts D → UpPar D` (`LevFacts` is
`LevelFacts.levFacts`); `lowerBlockParameter_of_one_nonzeroValue : ∀ D, SoftQ D → QOfVal D` with
`softQ_all : HarishChandraFinite → CuspRapidDecay → ∀ D, SoftQ D`. Added A.6.3, Howe's lemma (P4.S5.R01 (a), Lean `HoweUnram`) for (a),
and A.6.2 (Harish-Chandra finiteness) for (c). Proof unchanged (it already uses these inputs).

### P6.S3.R05.L1 (DEVIATION, corrected)
Lean: `thetaLift_upward_multiplicity_cuspidal_realType : DiscreteSeriesCover → HarishChandraModules → CuspRapidDecay →
CasselmanWallach → ∀ D k …`. Added A.6.1, A.6.2 (with Casselman–Wallach), A.6.3 to the statement.

### P6.S4.R05.L4 (DEVIATION, corrected)
Lean: `DownLift.Params.paramsEx : Published.CuspRapidDecay → ∀ D … Given R F → R.FullP → ∀ i t, ParamsEx R i t` ((i), (ii));
`unramifiedThetaCorrespondence_all_goodPrimes : CuspRapidDecay → Hk3.HoweUnram → … UnrCorr R i t _` ((iv)). (G) and (W)
contain neither. Added "Assume A.6.3 and, for (iv), Howe's lemma (P4.S5.R01 (a))".

### P6.S4.R05.L8 (DEVIATION, not edited)
First root `exists_same_images_matrix (hr : r ≤ n) (hd : d ≠ 0) (M : I → V →ₗ (Matrix (Fin n) (Fin r) K → ℂ)) (f : V) (G : Submodule ℂ V)
(hP : ∀ i, M i f ∈ invFun O K n r d) (hG : ∀ z g, ∃ F ∈ G, ∀ i, M i F = M i f z • indicator{x | x g integral}) : ∃ F ∈ G, ∀ i, M i F = M i f`.
The printed (a) is its case $I=\{\ast\}$, $M=\mathrm{id}$, $G=\operatorname{span}\{\mathbf 1^\gamma\}$; (a)-(c) are the statements of the later
roots `parahoric_schwartz_mem_span_translates`, `T.parahoric_schwartz_mem_span_datum_translates_alt`,
`parahoric_schwartz_vanish_off_translates`, `T.exists_hyperplane_residue_outside_translates` (only the first was read). The
printed lemma is true and is what the proof of R05.L9 uses (step (S3) does the simultaneous assembly itself). Not edited, since
agreeing with the first root would need a new proof; recommended: put the second root first in the Lean line.

## NOT CHECKED
- P6.S4.R05.L9: predicates `GenFinite.CleanIn`, `LikeOff`, `StepGen`, `dropPl` not unfolded (only `TypeIn`).
- P6.S4.R05.L10: predicates `GenFinite.TypeVec`, `Clean`, `Gen` not unfolded.
- P6.S3.R01: items (4) and (6)-(12) of the definition were not re-unfolded (the verdict WRONG rests on (C4)).
