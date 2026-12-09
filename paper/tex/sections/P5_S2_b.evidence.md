# Evidence for P5_S2_b (Part V, Section 2, chunk 2 of 2)

Units, in file order, with labels and origin marks:
- `P5.S2.R16` (`res:P5.S2.R16`, lemma, `[F]`)
- `P5.S2.R17` (`res:P5.S2.R17`, proposition, `[F]`)
- `P5.S2.R18` (`res:P5.S2.R18`, proposition, `[F]`)
- `P5.S2.R19` (`res:P5.S2.R19`, lemma, `[C]`)
- `P5.S2.R20` (`res:P5.S2.R20`, theorem, `[C]`)
- `P5.S2.R21` (`res:P5.S2.R21`, theorem, `[C]`)
- `P5.S2.R22` (`res:P5.S2.R22`, lemma, `[R]`)
- `P5.S2.R23` (`res:P5.S2.R23`, theorem, `[C]`)
- `P5.S2.R24` (`res:P5.S2.R24`, lemma, `[F]`)
- `P5.S2.R25` (`res:P5.S2.R25`, lemma, `[F]`)
- `P5.S2.R26` (`res:P5.S2.R26`, lemma, `[R]`)
- `P5.S2.R27.L1` (`res:P5.S2.R27.L1`, helper lemma for `P5.S2.R27`, `[F]`)
- `P5.S2.R27.L2` (`res:P5.S2.R27.L2`, helper lemma for `P5.S2.R27`, `[F]`)
- `P5.S2.R27` (`res:P5.S2.R27`, lemma, `[F]`)
- `P5.S2.R28` (`res:P5.S2.R28`, proposition, `[F]`)

Origin marks agree with `blueprint/results_part5.jsonl`.

Build:
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P5_S2_b.tex" --name P5_S2_b`
Outcome: **OK**, **22 pages** (planned ~16.6 pages, below the ~27-page cap), **0 undefined control sequences**, **0 multiply defined labels**, **0 overfull boxes > 10pt** (`max 0pt`). 37 undefined references, all expected external targets (`res:P5.S2.R10`, `res:P5.S2.R11`, `res:P5.S2.R12`, `res:P5.S2.R15`, `res:A.6.7`, `res:A.8.5`).

---

## UNIT-BY-UNIT AUDIT AND LEAN DECLARATIONS INSPECTED

### `P5.S2.R16` (Unitary Zariski density and extension of intertwiners; Ready A, Origin F)
- `GlobalTheory.Branching.eq_zero_of_vanish_unitaryGroup` (`Development/AbelianVarietyTheory/Proofs/FoundationProofs/RowActCoefPolyAndUnitaryDense.lean:32-42`): PROOF-READ.
- `GlobalTheory.Branching.rowAct_mem_of_unitary_stable` (`.../IsIrreducibleSmallRepUnitary.lean:13-23`): PROOF-READ.
- `GlobalTheory.Branching.intertwining_gl_of_unitary` (`.../IntertwiningGlOfUnitary.lean:32-58`): PROOF-READ.
- Supporting helpers: `GlobalTheory.Branching.exists_poly_rowAct_coef` (`RowActCoefPolyAndUnitaryDense.lean:12-31`), `GlobalTheory.Branching.exists_coef_sqRep` (`IntertwiningGlOfUnitary.lean:20-31`), `Formalism.L2.Col.exists_unitary_diag` (`Formalism/LocalToGlobal/Columns/PolyFn.lean:102-138`), `Formalism.L2.Col.eval_udv_eq_zero` (`PolyFn.lean:175-200`): all PROOF-READ.

### `P5.S2.R17` (Irreducibility and disjointness of $\nabla_{\C}(\mu)$ on $\U(\mathsf n)$; Ready A, Origin F)
- `GlobalTheory.Branching.isIrreducible_smallRep_unitary` (`.../IsIrreducibleSmallRepUnitary.lean:108-134`): PROOF-READ.
- `GlobalTheory.Branching.rowDivClosed_of_rowAct_stable` (`.../IsIrreducibleSmallRepUnitary.lean:24-47`): PROOF-READ.
- `GlobalTheory.Branching.intertwining_unitary_eq_zero` (`.../BranchesAlongOfIrreducible.lean:50-57`): PROOF-READ.
- `GlobalTheory.Branching.exists_ne_zero_map_eq_zero_of_weight_ne` (`.../ExistsNeZeroMapEqZeroOfWeightNe.lean:51-97`): PROOF-READ.
- `Formalism.GradedWeylDivisibility.hwLine` (`Formalism/GradedWeylDivisibility/FinalB.lean:16-16`) & `lhwline_vanish` (`.../LHwlineLemmas.lean:363-401`): PROOF-READ.
- `Formalism.BasicNotions.factSqHighestWeight` (`Formalism/LocalRingCardinality/RankBoundMonotoneInDimension.lean:1236-1276`) & `Formalism.BranchingDeterminantCap.bs_dual_le_weyl` (`.../BranchScale.lean:53-61`): STATEMENT-READ (PROOF-READ on `bs_dual_le_weyl`).

### `P5.S2.R18` (Non-zero equivariant embedding for interlacing weights; Ready B, Origin F)
- `GlobalTheory.Branching.exists_intertwining_ne_zero` (`.../InitMinorNeZeroOfStrictMono.lean:55-157`): PROOF-READ.
- `GlobalTheory.Branching.genericDet_pow_mul` (`.../GenericDetPowMulHw.lean:46-53`), `GlobalTheory.Branching.AddColumn.add_column` (`.../ColAddGenRenameCastSucc.lean:55-82`): PROOF-READ.
- `Formalism.BranchingDeterminantCap.branchMap` (`Formalism/BranchSandwichDivisors/DivFromPassageAndNorm.lean:32-32`) & `BranchMap.lean` (`capDet_central:804-858`, `bm_mem_dualWeyl_iff:966-988`, `bmC_tri:989-1005`, `bm_claimT:1006-1058`, `bmE_sep_op:1102-1181`, `bm_kill:1182-1258`, `bmD_nil:1440-1476`, `bmD_top:1477-1510`, `bm_eig:1511-1584`, `bmLift_mul:1720-1742`, `bmG_bidet:2068-2187`): PROOF-READ (note `Formalism/BranchSandwichDivisors/StatementR.lean` and `StatementW.lean` STATEMENT-READ). Note that Capelli centrality and finite-dimensional $\mathfrak{sl}_2$-nilpotency are cited to `\cref{res:A.6.7}` while the exact separating-operator and lift arguments follow `BranchMap.lean`.

### `P5.S2.R19` (Dimension inequality for branching; Ready A, Origin C)
- `GlobalTheory.Branching.finrank_le_finrank_directSum_below` (`.../FinrankLeFinrankDirectSumBelow.lean:20-29`): PROOF-READ.
- `GlobalTheory.Branching.finrank_nablaSq_eq_card` (`.../FinrankLeFinrankDirectSumBelow.lean:12-19`): PROOF-READ.
- `GlobalTheory.Branching.exists_ssIdx_injective` (`.../ExistsSsIdxInjective.lean:176-203`): PROOF-READ.
- `Formalism.GradedWeylDivisibility.StandardMonomialSpan` (`Formalism/GradedWeylDivisibility/StatementA.lean:221-226`): STATEMENT-READ.

### `P5.S2.R20` (Weyl's branching rule; Ready A, Origin C)
- `GlobalTheory.Branching.branchesAlong_of_irreducible`, `intertwining_unitary_eq_zero`, `branchesAlong_all`, `comult_of_irreducible`, `comult_unitary` (`.../BranchesAlongOfIrreducible.lean:17-129`): PROOF-READ.
- `GlobalTheory.nonempty_directSum_equiv_of_finrank_le` (`.../NonemptyDirectSumEquivOfFinrankLe.lean:103-129`): PROOF-READ.
- `GlobalTheory.IntertwinerSum.finrank_intertwiningMap_directSum` (`.../FinrankIntertwiningMapDirectSum.lean:68-104`): PROOF-READ.

### `P5.S2.R21` (Highest-weight irreducibility and equivariant-map branching; Ready C, Origin C)
- `PI.HwIrred` (`Formalism/PeriodIntegrals/HwIrred.lean:10-17`), `highest_weight_irreducible` (`Formalism/PeriodIntegrals/OrbitalBoundsConclusion/HwIrred.lean:5-8`), `PI.GTBranch` (`Formalism/PeriodIntegrals/GTBranch.lean:23-36`), `gelfand_tsetlin_branching` (`Formalism/PeriodIntegrals/OrbitalBoundsConclusion/GTBranch.lean:4-9`): STATEMENT-READ (unfolded in `STATEMENT PASS` below).
- `PI.WGB.fixed_line_exists` (`.../GelfandTsetlinBranching/ConstructionA.lean:14-16`), `stable_complement_exists`, `highest_weight_vector_exists` (`ConstructionB.lean:10-13`), `realize_of` (`ConstructionC.lean:10-15`), `gTBranch_of_steps` (`ConstructionD.lean:139-146`), `ClosedEqNablaC.lean:1-32`: PROOF-READ. Note that in the paper `(a)` and `(b)` reduce directly to `R17` and `R20` (and classical `A.6.7`, `A.8.5`), while the Lean internal Gelfand--Tsetlin construction is noted parenthetically.

### `P5.S2.R22` (Schur orthogonality bound for the normalised Fock norm; Ready B, Origin R)
- `PI.WSF.schurFock_of` (`.../SchurOrthogonality/SchurFockOf.lean:10-12`), `schur_fock` (`.../OrbitalBoundsConclusion/SchurFock.lean:5-6`): PROOF-READ.
- `PI.WSF.evaluation_at_one` (`.../SchurOrthogonality/ConstructionA.lean:122-203`), `ConstructionB.lean:1-85`, `PI.WSF.schurOrth_of` (`.../ConstructionC.lean:45-215`), `CzDiagUnitary.lean:1-120`, `CiEvalMSmul.lean:1-120`: PROOF-READ.
- `Formalism.GradedWeylDivisibility.bidetDominance` / `BideterminantDominance` (`StatementA.lean:141-146`, `BideterminantDominance.lean:10-32`): PROOF-READ (in text, partial row-weight dominance of elements of $\nabla_{\C}(\lambda)$ is proved directly in one sentence from `R11`~(a) without needing an external `\LeanRef`).

### `P5.S2.R23` (Fock duality of $\Delta_{\Z}(\lambda)$ and $\nabla_{\Z}(\lambda)$; Ready B, Origin C)
- `Formalism.BasicNotions.factDelDualNabla` (`Formalism/LocalRingCardinality/FactDelDualNabla.lean:75-76`): PROOF-READ (reduces to `weylEqDualNabla` of `R12`~(a) after shifting by $\operatorname{ds}(\lambda)$).

### `P5.S2.R24` (The branching constant and vanishing criterion; Ready B, Origin F)
- `PI.WGL.numbers_dominant_large`, `PI.WGL.scalar_vanishing_criterion` (`.../GelfandTsetlinLowering/ConstructionNum.lean:10-37`): PROOF-READ.
- `PI.WGL.zScalar`, `PI.WGL.Numbers`, `PI.WGL.ZScalarVanish` (`.../ZScalarVanish.lean:21-32`), `PI.GTNum.degZ_eq`, `cBr_ne_zero`, `abs_cBr_le_top`, `abs_cBr_le_cBd` (`.../GelfandTsetlinTopCoefficient/NumMore.lean:14-100`), `PI.GTNum.interlacing_defect_eq_card` (`.../InterlacingDefectEqCard.lean:74-79`), `PI.cBr`, `PI.cBd`, `PI.Rset`, `PI.D0`, `PI.D1` (`Formalism/PeriodIntegrals/GTDefs.lean:14-48`): PROOF-READ.

### `P5.S2.R25` (The branching vector $\xi_{\lambda,\sigma}$; Ready B, Origin F)
- `PI.WGL.xi_coefficient_facts` (`.../GelfandTsetlinLowering/ConstructionXi.lean:10-21`), `PI.WGL.XiFacts` (`.../ZScalarVanish.lean:33-43`), `PI.xi`, `PI.rowsZ` (`GTDefs.lean:36-42`): PROOF-READ.
- `PI.WGL.XiA.rowsZ_strictMono` (`.../RowsZStrictMono.lean:1-82`), `PI.WGL.XiB.teleM`, `xi_torus`, `xi_last`, `xi_unitri`, `nu_eq`, `xi_mem` (`.../EvalInitMinorNormLe.lean:1-275`), `PI.WGL.XiU.det_sub_norm_le_one` (`.../MultisetProdNormLeOne.lean:72-103`): PROOF-READ.

### `P5.S2.R26` (A Capelli-type integral operator; Ready B, Origin R)
- `PI.WGL.capelli_scalar_identity` (`.../GelfandTsetlinLowering/Capelli2_2.lean:15-17`): PROOF-READ.
- `PI.WGL.capE`, `capE_glRel` (`.../CapelliShift.lean:45-61`), `PI.WGL.pol`, `deriv_rowGen`, `rowDiv_succ`, `pol_eq_rowDiv` (`.../CapelliOps.lean:12-119`), `PI.WGL.eqv_pol` (`.../CapelliEqv.lean:10-165`), `PI.WGL.CapelliZ`, `presRing`, `capZ`, `capF`, `capelliZ_of` (`.../CapelliZ.lean:10-129`), `PI.WGL.capScalar`, `io_pol_diag_hw`, `io_natW_cast` (`.../IoPolDiagHw.lean:11-144`): PROOF-READ.
- `Formalism.REAL.qdet`, `qDetCentral_of`, `quantumDetHighestWeight_holds` (`StatementE.lean:17-19`, `GeneratorCommutatorQuantumDet.lean:197-216`, `QuantumDetHighestWeightHolds.lean:68-107`): PROOF-READ; in the paper the quantum determinant centrality and highest-weight eigenvalue are cited via `\cref{res:A.6.7}` (Origin R reduction).
- `GlobalTheory.CompanionTheory.OmGlobTerm.capE` (`Development/AutomorphicSpectrum/Proofs/BlockDecomposition/CapMPull.lean:58-64`): STATEMENT-READ (confirmed spurious name collision; see Disagreements).

### `P5.S2.R27.L1`, `P5.S2.R27.L2`, and `P5.S2.R27` (Integral lift modulo other isotypic components; Ready C, Origin F)
- `PI.WGL.IoExists`, `OtherPart`, `LiftMod`, `IsEqv`, `LastWeight` (`.../ZScalarVanish.lean:11-78`): PROOF-READ (unfolded in `STATEMENT PASS` below).
- `PI.WGL.EqvDiv`, `EqvRowWt`, `EqvLast`, `Decomp`, `ZComm`, `FockDetect`, `TupleCore`, `dLast`, `liftWt`, `liftWord`, `OffDiag`, `tupCnt` (`.../LiftDefs.lean:1-88`): PROOF-READ.
- `PI.WGL.ioExists_of` (`.../ConstructionIo.lean:12-14`), `capFacts_of`, `capXi`, `io_fixed_up`, `io_torus_diag`, `ioExists_of'` (`.../IoXiHw.lean:1-143`): PROOF-READ.
- `PI.WGL.equivariant_divisibility` (`.../LiftEqvDiv.lean:1-121`), `equivariant_last_degree`, `equivariant_partial_weight` (`.../LiftEqvWt.lean:1-253`), `decomp_of` (`.../LiftDecomp.lean:1-90`), `zComm_of` (`.../NablaSqLeOfGen.lean:1-97`), `fockDetect_of`, `word_reduce`, `word_adj`, `eqv_word` (`.../LiftFock.lean:199-346`): PROOF-READ.
- `PI.WGL.tuple_decomposition_formula` (`.../LiftTuple.lean:84-94`), `Mlift_rowW` (`LiftTuple.lean:15-81`), `LiftTupleA..F, M` (`LTA.exp_lift`, `LTA.rowDiv_comb`, `LTB.top_entries`, `LTB.mlift_std`, `LTB.top_component_formula`, `LTC.polarization_of_constant`, `LTC.word_clause`, `LTD.goodL_exists`, `LTE.colWt_eq`): PROOF-READ.
- `PI.WGL.liftMod_of` (`.../ConstructionLift.lean:15-19`), `PI.WGL.liftMod_asm` (`.../LiftAsm.lean:128-300`): PROOF-READ.

### `P5.S2.R28` (Integral branching inclusion and adjoint projection; Ready A, Origin F)
- `Formalism.L2.DIV.BrJ.branching_interlacing_pairs` (`Formalism/LocalToGlobal/Divisibility/BrJoint.lean:13-16`), `gTLower_of` (`.../OrbitalBoundsConclusion/GTLower.lean:7-9`), `PI.WGL.gTLower_of` (`.../GTLowerOf.lean:14-23`), `PI.WGL.gTLower_of_steps`, `ioIntegral_of` (`.../GelfandTsetlinLowering/Assembly.lean:10-62`): PROOF-READ.
- `PI.WGL.ioIntegral_of` uses `CapelliZ`, `LiftMod`, `ZScalarVanish`; `PI.WGL.adjointBr_of` (`.../ConstructionAdj.lean:13-170`, `AdjBase.lean:1-187`, `SqActMemNabla.lean:1-99`) and `PI.WGL.brIntegral_of`, `rat_of_pairings` (`.../ConstructionBrInt.lean:69-300`), plus `PI.IsIota`, `IsBr`, `BrRest`, `IsTranspose`, `Branch` (`GTDefs.lean:50-87`, `ZScalarVanish.lean:79-99`): all PROOF-READ.
- Trailing `lean_roots` that are downstream consumers of `P5.S2.R28`: `GlobalTheory.ColPeriodTies.boundAt_of_ties` (`.../PeriodValuationBoundTypePrimePlaceOfChainAgreeme.lean:96-104`), `GlobalTheory.BrPairLocal.finLocal` (`.../BranchingPairingIntegralUpToExponents.lean:29-78`), `GlobalTheory.TrueBranch.ne_formula` (`.../TrueColumnsBranchingMapEquivariantNonzeroCommon.lean:98-117`): STATEMENT-READ.

---

## SKETCH VS LEAN DISAGREEMENTS AND BLUEPRINT ERRATA

1. **`P5.S2.R15` / `R16`--`R28` transpose in group action**: The blueprint sketch of `P5.S2.R15` wrote $f\circ(\text{row substitution by }g)$ without `.transpose`, whereas Lean's `sqAct` acts via `rowAct ℂ g.transpose` (`g^{\mathsf T}Z`). `P5_S2_a.tex` (`R15`) already corrected this to $(\det g)^{\operatorname{ds}(\lambda)}P(g^{\mathsf T}X)$, and `P5_S2_b.tex` follows Lean (`g^{\mathsf T}Z`) uniformly.
2. **`P5.S2.R24` notation and sharp exponent**: Blueprint `a_i,b_i` conflict with fixed C.1 symbols `a,b`; following `P13_S2_b`, they are written $\alpha_i=\sigma_i-\lambda_{i+1}$ and $\beta_i=\lambda_i-\sigma_i$. Lean's `cBd` defines $(2\operatorname{spread}(\lambda))^{ND_1}$ while `abs_cBr_le_top` proves the sharper bound $(\lambda_1-\lambda_N+\mathsf n)^{\mathsf n D_1}$; the statement follows `numbers_dominant_large` (`cBd`), matching the sketch.
3. **`P5.S2.R25` indexing**: Lean's `rowsZ h i` is 0-indexed (`N - 1` at `i.1`, `p.1` below), translated into 1-indexed $\varrho_i$ ($\varrho_i(p)=p$ for $1\le p<i$, $\varrho_i(i)=N$).
4. **`P5.S2.R26` spurious root `OmGlobTerm.capE`**: `results_part5.jsonl` lists `GlobalTheory.CompanionTheory.OmGlobTerm.capE` in `lean_roots`. Inspection (`CapMPull.lean:58-64`) shows this is an unrelated category equivalence (`FullSubcategory ≌ FullSubcategory`) arising from an unqualified index match with `PI.WGL.capE`. It is omitted from the `\Lean{}` line of `P5.S2.R26`.
5. **`P5.S2.R27` `LastWeight` hypothesis**: `PI.WGL.LiftMod` includes `LastWeight lam sg io0` in its hypothesis list even though `liftMod_asm` (`LiftAsm.lean:150`) already derives row-$N$ degree homogeneity $\deg_N(\lambda,\sigma)$ directly from equivariance via `equivariant_last_degree`. Retained faithfully in the statement of `P5.S2.R27` (written via $\delta_{\mathrm{last}}(z)\cdot_\lambda\iota_0(S)=z^{|\lambda|-|\sigma|}\iota_0(S)$). Meanwhile `PI.WGL.Fock6.word_reduce` and `PI.WGL.FockDetect` evaluate $E^{(\widetilde w)}$ on the left slot ($\iota_0(P)$), matching `R27.L2`~(e) verbatim.
6. **`P5.S2.R28` trailing `lean_roots`**: `boundAt_of_ties`, `finLocal`, and `ne_formula` do not prove `R28`; they are downstream callers using `Branch` / `GTLower`. Retained in `\Lean{}` per `lean_roots` and marked `STATEMENT-READ`.
7. **Origin R reductions for Appendix B.2**: `P5.S2.R22` (`[Origin R]`) reduces Schur orthogonality for the Fock form to Haar measure and Schur's lemma (`\cref{res:A.6.7}`), whereas Lean's `Construction{A,B,C}.lean` constructs the orthogonal projector internally; `P5.S2.R26` (`[Origin R]`) reduces quantum-determinant centrality and highest-weight eigenvalues to `\cref{res:A.6.7}`, whereas Lean proves `qDetCentral_of` and `quantumDetHighestWeight_holds` from scratch. Both should be listed in Appendix~B.2.

---

## EXTRA DEPENDENCIES (ADDITIONS TO `results_part5.jsonl` `deps`)

All dependencies remain strictly earlier in file order or in Appendix~A (`R16 -> R17 -> R18 -> R19 -> R20 -> R21 -> R22 -> R23 -> R24 -> R25 -> R26 -> R27.L1 -> R27.L2 -> R27 -> R28`):
- `P5.S2.R17`: add `P5.S2.R10` (divided powers $E_{l,p}^{(s)}$, $\Delta_R$, $\nabla_R$), `P5.S2.R15` (actions $g\cdot_\mu$, $\nabla_{\C}(\mu)$, $\mathrm{hw}_\mu$).
- `P5.S2.R18`: add `A.6.7` (Capelli centrality and $\mathfrak{sl}_2$ finite-dimensional representation nilpotency).
- `P5.S2.R19`: add `P5.S2.R11` (standard monomial basis of $\nabla_{\C}(\lambda)$), `P5.S2.R15` (weight reduction $\lambda^\circ$, $\mathrm{SSYT}$ notation).
- `P5.S2.R20`: add `P5.S2.R15` ($\mathrm{emb}_{\GL}$, $\iota_{\U(\mathsf n)}$, $\nabla_{\C}$).
- `P5.S2.R21`: add `P5.S2.R11`, `P5.S2.R17`, `P5.S2.R20`, `A.8.5` (explicit proof reduction uses `R17` and `R20`; citation matches `A.6.7`, `A.8.5`).
- `P5.S2.R22`: add `P5.S2.R10`, `P5.S2.R15`, `P5.S2.R17` (uses $E_{l,p}^{(s)}$, normalised Fock form, and Step~1 highest-weight characterisation + unitary irreducibility from `R17`). Note `A.8.5` is only used indirectly via `R11`.
- `P5.S2.R23`: add `P5.S2.R12` (`R23` is `R12`~(a) shifted by $\operatorname{ds}(\lambda)$).
- `P5.S2.R24`: add `P5.S2.R15` (uses $\operatorname{spread}(\lambda)$ and dominant-weight / interlacing definitions).
- `P5.S2.R25`: add `P5.S2.R24` (retains $\alpha_i,\beta_i$ and $|\lambda|-|\sigma|$ from `R24`).
- `P5.S2.R26`: add `P5.S2.R10`, `P5.S2.R15`, `P5.S2.R24` ($z_{\lambda,\sigma}(\mu)$, $\mathsf R_i$, $\sigma_i$).
- `P5.S2.R27.L1`: uses `P5.S2.R10`, `P5.S2.R11`, `P5.S2.R15`, `P5.S2.R24`, `P5.S2.R25`.
- `P5.S2.R27.L2`: uses `P5.S2.R10`, `P5.S2.R15`, `P5.S2.R21`, `P5.S2.R24`, `P5.S2.R25`, `P5.S2.R26`.
- `P5.S2.R27`: add `P5.S2.R10`, `P5.S2.R15`, `P5.S2.R27.L1`, `P5.S2.R27.L2`.
- `P5.S2.R28`: add `P5.S2.R11`, `P5.S2.R15`, `P5.S2.R27.L2`.

---

## STATEMENT PASS

- **`P5.S2.R21` (`PI.HwIrred`, `PI.GTBranch`, Ready C)**: Unfolded all bundled predicates completely. `PI.HwIrred` unfolds to the three statements in (a): (i) $\nabla_{\C}(\lambda)=\Delta_{\C}(\lambda)$, (ii) $\nabla_{\C}(\lambda)$ is $\GL_N(\C)$-irreducible, and (iii) every upper-unitriangular-fixed $F\in\nabla_{\C}(\lambda)$ is a scalar multiple of $\mathrm{hw}_\lambda$. `PI.GTBranch` (`isBranch`) unfolds to the two statements in (b): (i) $\GL_{\mathsf n}(\C)$-equivariant maps $\varphi,\varphi'\colon\nabla_{\C}(\mu)\to\nabla_{\C}(\lambda)$ with $\varphi'\ne0$ force interlacing $\mu$ and proportionality $\varphi=c\,\varphi'$, and (ii) $\nabla_{\C}(\lambda)$ is the sum of all images $\varphi(\nabla_{\C}(\mu))$.
- **`P5.S2.R27` (`PI.WGL.IoExists`, `PI.WGL.LiftMod`, `PI.WGL.OtherPart`, Ready C)**: Unfolded every bundled predicate. `IoExists` unfolds to the existence hypothesis on $\iota_0$ (proven in `P5.S2.R27.L2`~(a)): $\C$-linear map sending $\nabla_{\C}(\sigma)$ into $\nabla_{\C}(\lambda)$, $\GL_{\mathsf n}(\C)$-equivariant via $\mathrm{emb}_{\GL}$, sending $\mathrm{hw}_\sigma\mapsto\xi_{\lambda,\sigma}$, and transforming under $\delta_{\mathrm{last}}(z)$ by $z^{|\lambda|-|\sigma|}$. `OtherPart` unfolds explicitly into the subspace sum $\sum_{\mu\text{ dom., interlacing }\lambda,\,\mu\ne\sigma,\,|\mu|=|\sigma|}\sum_\varphi \varphi(\nabla_{\C}(\mu))$, and `LiftMod` unfolds to the existence of $F\in\nabla_{\Z}(\lambda)$ with $F-\iota_0(S)$ in this sum.
- All remaining statements `P5.S2.R16`--`R28` (and `R27.L1`, `R27.L2`) are stated strictly in mathematical terms defined in `P5.S2.R10`, `R15`, earlier units, or standard mathematics; zero Lean identifiers appear outside `\Lean{...}` and `\LeanRef{...}`.

---

## DELEGATED TO THE FORMALIZATION

Every `\LeanRef{...}` pointer in `P5_S2_b.tex` (24 pointers total, 24 distinct) corresponds to a routine algebraic, polynomial-coefficient, combinatorial, or definition-unfolding verification checked against Lean:

1. `Formalism.L2.Col.eval_udv_eq_zero` (`R16`~(a), `PolyFn.lean:175-200`, PROOF-READ): univariate-polynomial induction on $\mathsf n$ showing a polynomial vanishing on $|w_1|=\dots=|w_{\mathsf n}|=1$ vanishes identically.
2. `GlobalTheory.Branching.exists_poly_rowAct_coef` (`R16`~(b), `RowActCoefPolyAndUnitaryDense.lean:12-31`, PROOF-READ): structural induction on polynomials extracting the matrix-entry polynomial representing $\ell(h\cdot_{\mathrm{row}}F)$.
3. `GlobalTheory.Branching.exists_coef_sqRep` (`R16`~(c), `IntertwiningGlOfUnitary.lean:20-31`, PROOF-READ): transposition relabelling reducing $\ell(h^{\mathsf T}\cdot_{\mathrm{row}}S)$ to polynomial dependence on $h$.
4. `GlobalTheory.Branching.rowDivClosed_of_rowAct_stable` (`R17` Step~2, `IsIrreducibleSmallRepUnitary.lean:24-47`, PROOF-READ): extracting polynomial coefficients of $(I_{\mathsf n}+T\,e_{p,l})\cdot_{\mathrm{row}}F$ via annihilating linear functionals.
5. `Formalism.BranchingDeterminantCap.bs_dual_le_weyl` (`R17` Step~2, `BranchScale.lean:53-61`, PROOF-READ): inclusion $\Delta_{\Q}(\mu^\circ)\subseteq\Delta_{\C}(\mu)$ by $\Q\hookrightarrow\C$ base change on divided-power words.
6. `GlobalTheory.Branching.genericDet_pow_mul` (`R18` Step~1, `GenericDetPowMulHw.lean:46-53`, PROOF-READ): verifying $\det_{\mathsf n}^c$ increases column degrees by $c$, preserves column-addition invariance, and shifts $\operatorname{ds}(\cdot)$ by $c$.
7. `GlobalTheory.Branching.AddColumn.add_column` (`R18` Step~1, `ColAddGenRenameCastSucc.lean:55-82`, PROOF-READ): verifying column-zero extension embeds $\nabla_{\C}(N\times\mathsf n;\lambda^\circ_{\le\mathsf n})$ equivariantly into $\nabla_{\C}(\lambda)$ when $\lambda^\circ_N=0$.
8. `Formalism.BranchingDeterminantCap.bmLift_mul` (`R18` Step~5, `BranchMap.lean:1720-1742`, PROOF-READ): routine polynomial expansion $(G_1 G_2 - P_1 P_2)$ with additivity of $\omega$-weights closing lifts under multiplication.
9. `PI.GTNum.degZ_eq` (`R24`~(a), `NumMore.lean:92-100`, PROOF-READ): routine index-shift summation proving $|\lambda|-|\sigma|=\lambda_1-D_0$.
10. `PI.GTNum.interlacing_defect_eq_card` (`R24`~(b), `InterlacingDefectEqCard.lean:74-79`, PROOF-READ): finite-interval cardinality computation $\#(\mathsf R_i\setminus\{\sigma_i\})=\min(\lambda_i-\lambda_{i+1},D_0)$.
11. `PI.WGL.XiA.rowsZ_strictMono` (`R25`~(a), `RowsZStrictMono.lean:74-82`, PROOF-READ): elementary case check confirming $\varrho_i(p)<\varrho_i(p')$ for $p<p'\le i$.
12. `PI.WGL.XiB.nu_eq` (`R25`~(a), `EvalInitMinorNormLe.lean:231-262`, PROOF-READ): telescoping sum verification $\sum_{i=l}^{\mathsf n}(\alpha_i+\beta_i)=\lambda^\circ_l$.
13. `PI.WGL.XiB.teleM` (`R25`~(c)--(d), `EvalInitMinorNormLe.lean:21-29`, PROOF-READ): multiplicative summation-by-parts identity rearranging products over leading minors.
14. `PI.WGL.pol_eq_rowDiv` (`R26`~(a), `CapelliOps.lean:109-114`, PROOF-READ): differentiating row substitution $E_{p,l}(T)$ at $T=0$ to identify $\mathrm{pol}_{p,l}=E_{p,l}^{(1)}$.
15. `PI.WGL.presRing` (`R26`~(a), `CapelliZ.lean:58-77`, PROOF-READ): definition and subring closure of endomorphisms preserving $\nabla_{\Z}(\lambda)$.
16. `PI.WGL.deriv_rowGen` (`R26`~(b), `CapelliOps.lean:52-75`, PROOF-READ): formal derivative Leibniz induction establishing $(1+\delta_{p,l}T)\partial_T(E_{p,l}(T)S)=E_{p,l}(T)\mathrm{pol}_{p,l}^{\mathsf n}(S)$.
17. `PI.WGL.LTE.colWt_eq` (`R27.L1` Step~2, `LiftTupleE.lean:134-218`, PROOF-READ): counting lifted and unlifted block sizes to verify column weights equal $\lambda^\circ$.
18. `PI.WGL.LTF.Mlift_rowW` (`R27.L1` Step~2, `LiftTuple.lean:15-81`, PROOF-READ): counting row appearances across $C_0$ and lifted minors to verify row weight $\widetilde{\omega(I)}$.
19. `PI.WGL.LTC.polarization_of_constant` (`R27.L1` Step~3, `LiftTupleC.lean:67-94`, PROOF-READ): determinant repetition check showing off-diagonal substitutions in $\{1,\dots,\mathsf n\}$ fix $C_0=\det_{\mathsf n}^{\alpha_{\mathsf n}}z_{N,1}^{\beta_1}$.
20. `PI.WGL.LTB.mlift_std` (`R27.L1` Step~4, `LiftTupleB.lean:346-398`, PROOF-READ): block-count book-keeping identifying $M(I^{\mathrm{std}})$ with $\xi_{\lambda,\sigma}$.
21. `PI.WGL.Fock6.word_adj` (`R27.L2`~(e), `LiftFock.lean:226-238`, PROOF-READ): word induction extending single-step Fock adjointness $(E_{c,e}^{(\nu)})^\ast=E_{e,c}^{(\nu)}$ to $(E^{(\widetilde w)})^\ast=E^{(\widetilde{w^{\mathsf T}})}$.
22. `PI.WGL.Fock6.word_reduce` (`R27.L2`~(e), `LiftFock.lean:199-225`, PROOF-READ): structural word induction eliminating diagonal steps $E_{c,c}^{(\nu)}$ via binomial scalars on row-homogeneous polynomials.
23. `PI.WGL.Adj.nf_sqAct_adj` (`R28` Step~2, `SqActMemNabla.lean:70-83`, PROOF-READ): matrix-transpose conjugation identity verifying $\langle g\cdot_\mu P,Q\rangle_\mu=\langle P,g^{\mathrm H}\cdot_\mu Q\rangle_\mu$.
24. `PI.WGL.BrInt.rat_of_pairings` (`R28` Step~3, `ConstructionBrInt.lean:69-132`, PROOF-READ): applying a $\Q$-linear retraction $\C\to\Q$ to descend from $\C$-span to $\Q$-span of a rational basis via non-degenerate Fock pairings.

---

## LEDGER

**None (0 Ledger remarks).** Every real argument across `P5.S2.R16`--`P5.S2.R28` (and `P5.S2.R27.L1`--`P5.S2.R27.L2`) is either completely proved in prose following the formalization or reduced precisely to `\cref{res:A.6.7}` / `\cref{res:A.8.5}`.


---

## REVIEW RESPONSES

All referee findings from `paper/tex/reviews/P5_S2_b.review.md` have been addressed in place:

1. **`P5.S2.R16` (minor)**: Clarified in `(c)` that $\ell\circ\varphi\in\nabla_{\C}(\mu)^\ast$ and $\ell\in\nabla_{\C}(\nu)^\ast$ are extended to $\C[z_{p,l}]_{1\le p,l\le\mathsf n}$ and fed into the polynomial-coefficient extraction from the proof of `(b)` (`exists_poly_rowAct_coef`), rather than statement `(b)` itself.
2. **`P5.S2.R18` (major + minors)**:
   - Fixed the false $0$--$1$ witness matrix in Step~5 ($\xi_B\ne0$): the matrix now has $1$ at $(p,p)$ ($1\le p\le\mathsf n$) and $(N,l)$ ($1\le l\le\mathsf n$) and $0$ elsewhere, ensuring entry $(\mathsf n,\mathsf n)$ is $1$ so every leading minor $\det_i$ and every row-$N$-replaced minor evaluates to $1$.
   - Replaced the contradictory phrasing `"with z_{N,i} dividing Q_0 maximally"` in Step~3 with `"where Q_0 is free of z_{N,i}"`, and replaced the `\cref{res:A.6.7}` $\mathfrak{sl}_2$ citation with the self-contained commutator induction ($E_+ E_-^{s+1} G = (s+1)(\lambda_i-\lambda_{i+1}-s) E_-^s G$, mirroring `bmD_nil`).
   - Clarified in Step~5 that blocks of size $s_1=\mathsf n$ are always left unlifted since $\lambda_N=0$.
3. **`P5.S2.R19` (minor)**: Replaced the undefined notation `\mathrm{SSYT}_{\mathsf n}(\mu^\circ)` with the explicitly defined set $\mathcal I_{\mathsf n}(\mu^\circ)$ of interlaced $\N$-matrices of column sums $\mu^\circ$, added the $\mathsf n=0$ check, and supplied the short proof that $M_{p,l}=0$ for $p<l$, $M_{p,p}\ge\mu_{\mathsf n}-\lambda_N$, $M'$ remains interlaced, and $\mu\in\mathcal B(\lambda)$.
4. **`P5.S2.R21` (minor)**: Clarified in the proof of `(b)` that `R20`~(a) provides non-zero equivariant maps $\varphi_\mu$ over $\mu\in\mathcal B(\lambda)$ whose images direct-sum to $\nabla_{\C}(\lambda)$, and wrote $g=I_N+T\,e_{l,p}$ cleanly.
5. **`P5.S2.R22` (major + minor)**:
   - Corrected the sesquilinearity reversal $\langle TP,Q\rangle_\lambda=A(Q,P)$ to $\langle TP,Q\rangle_\lambda=A(P,Q)$ so $T$ is $\C$-linear.
   - Corrected $(U_0^{\mathsf T})\star_\lambda$ to $(U_0^{\mathrm H})\star_\lambda$ (since $(U_0^{\mathrm H})^{-1}=U_0$).
   - Corrected $\bar c$ to $c$ in $A(P,Q)=c\,\langle P,Q\rangle_\lambda$ and $c\dim_{\C}V=1$.
   - Added the one-phrase note on row-weight grading of $\nabla_{\C}(\lambda)$ in the first paragraph.
6. **`P5.S2.R25` (minor)**: Noted explicitly that parts `(a)`--`(e)` all hold immediately when $\mathsf n=0$ ($N=1$).
7. **`P5.S2.R26` (minor)**: Added the one-phrase explanation that $E_{p,l}^{(1)}$ preserves $\nabla_{\Z}(\lambda)$ because row operations preserve column multidegrees and commute with column additions.
8. **`P5.S2.R27.L2` (statement deviation / major + minors)**:
   - Restored the interlacing hypothesis ($\mu$ interlaces $\lambda$) in `(b)(ii)` matching Lean's `PI.WGL.EqvRowWt` and `PI.WGL.EqvLast`, ensuring $\operatorname{ds}(\mu)-\operatorname{ds}(\lambda)\ge0$ ($\mathsf n\ge1$), $\deg_N(\lambda,\mu)\ge0$, and $\widetilde\omega\in\N^N$.
   - Distinguished $D_0=\operatorname{diag}(2,\dots,2)\in\GL_{\mathsf n}(\C)$ from $D=\mathrm{emb}_{\GL}(D_0)=\operatorname{diag}(2,\dots,2,1)$ in the proof of `(b)(ii)`.
   - Added a parenthetical citation to monomial adjointness (`R12`~(a)) for $(E_{c,e}^{(\nu)})^\ast=E_{e,c}^{(\nu)}$ in `(e)`.
9. **`P5.S2.R28` (minor)**: Clarified quantifier scope of $S\in\nabla_{\C}(\sigma)$ in `(a)` and $F\in\Delta_{\C}(\lambda)$ in `(b)`, and noted the $P=0$ vs $P\ne0$ case in the Cauchy--Schwarz cancellation at the end of Step~2.

Post-repair build (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P5_S2_b.tex" --name P5_S2_b`): **OK**, **23 pages**, **0 undefined control sequences**, **0 multiply defined labels**, **0 overfull boxes > 10pt** (`max 0pt`), **37 expected external undefined references**.

## EDITORIAL, 2 DEC 2026

Job ED5_a (editorial pass). No Appendix A entry was assigned to this file.

**Requests.**
1. From P7_S6_c (pass 1, optional), `res:P5.S2.R28`: applied as one unnumbered paragraph after the proof of `res:P5.S2.R28` (statement unchanged): for $\mathsf n\ge1$ and $\sigma_{\mathsf n}=\lambda_N$, Step 4 of the proof of `res:P7.S6.R15.L7` shows that $\iota$ agrees on $\nabla_\C(\sigma)$ with the standard raising map $\iota_{\lambda,\sigma}$; the standard branching map $b_{\lambda,\sigma}$ of that lemma is adjoint to $\iota_{\lambda,\sigma}$ for the normalised Fock forms on $\nabla_\Q(\lambda)$, $\nabla_\Q(\sigma)$ (its equation `eq:P7S6R15-adj`) and maps $\Delta_\Z(\lambda)$ into $\Delta_\Z(\sigma)$ (its statement). Checked against `P7_S6_c.tex` as it stands (Steps 1, 2, 4, 5). The stronger wording of the request ("br can be taken to be $b_{\lambda,\sigma}$") was not printed: it needs a short additional argument (agreement of $b_{\lambda,\sigma}$ and $\mathrm{br}$ on $\Delta_\C(\lambda)$ from the two adjunctions, rationality of $\mathrm{br}$ on $\nabla_\Q(\lambda)$ and non-degeneracy) that neither file writes out and that the formalization does not use (`Formalism.L2.Ker.brOneIsBr` proves `IsBr` for the standard map directly through `brOneIsBr_of`).
2. From P13_S2_a (pass 1), `res:P5.S2.R22`: the identity $\langle S,S\rangle_\lambda=\dim_\C\Delta_\C(\lambda)\int_{\U(N)}\abs{S(U)}^2\,\mathrm dU$ is still displayed at the end of the proof. Already satisfied; no edit.
3. From P13_S2_b (pass 1), `res:P5.S2.R18`, `res:P5.S2.R19`: the proof of `res:P5.S2.R18` still has Steps 1--5 with Step 2 = polarisation and Capelli operators (column additions as $\exp(TE^{\mathrm{tot}}_{c,e})$), Step 3 = maximal $\omega$-components and eigenvalues, Step 4 = separating operator $Z_{\mathrm{bm}}$ (separation of the $\chi_\beta$ and the induction), Step 5 = lifts and the top component of $\xi_B$; the proof of `res:P5.S2.R19` still shows that an interlaced exponent matrix is lower triangular. The citations in `P13_S2_b.tex` (Step 3, 4, 5 of the proof of `res:P5.S2.R18`) match. Already satisfied; no edit.
4. From P7_S6_c (pass 2): carry-forward of item 1 (served by that edit); the parts addressed to `P7_S6_b.tex` and `P14_S4_f.tex` are not for this file.

Lean read for item 1: `Formalism.L2.Ker.brOneIsBr` (sig), `Formalism.L2.Ker.brOneIsBr_of` (sig), `Formalism.MainNotions.PrimeDegreeVariant.IsBr` (show). No numbered statement changed.

**Build.** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P5_S2_b.tex" --name P5_S2_b_ed2`: OK, 23 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 0pt), 38 undefined references (all to other files; the new one is `res:P7.S6.R15.L7`, which exists in `P7_S6_c.tex`).


---

## REVIEW 2 (PASS 3)

Independent Stage B proof-level second read of all 15 numbered results (`P5.S2.R16`--`P5.S2.R28`, including `P5.S2.R27.L1` and `P5.S2.R27.L2`) and all 24 unique `\LeanRef{...}` pointers in `P5_S2_b.tex`. Full report in `paper/tex/reviews/P5_S2_b.review2.md`.

### Lean declarations inspected in Review 2

- **`P5.S2.R16`**: `GlobalTheory.Branching.eq_zero_of_vanish_unitaryGroup` (PROOF-READ), `GlobalTheory.Branching.rowAct_mem_of_unitary_stable` (PROOF-READ), `GlobalTheory.Branching.intertwining_gl_of_unitary` (PROOF-READ), `GlobalTheory.Branching.exists_poly_rowAct_coef` (PROOF-READ), `GlobalTheory.Branching.exists_coef_sqRep` (PROOF-READ), `Formalism.L2.Col.exists_unitary_diag` (PROOF-READ), `Formalism.L2.Col.eval_udv_eq_zero` (PROOF-READ), `Formalism.L2.Col.eq_zero_of_forall_unitary` (PROOF-READ).
- **`P5.S2.R17`**: `GlobalTheory.Branching.isIrreducible_smallRep_unitary` (PROOF-READ), `GlobalTheory.Branching.rowDivClosed_of_rowAct_stable` (PROOF-READ), `GlobalTheory.Branching.intertwining_unitary_eq_zero` (PROOF-READ), `GlobalTheory.Branching.exists_ne_zero_map_eq_zero_of_weight_ne` (PROOF-READ), `Formalism.GradedWeylDivisibility.hwLine` (STATEMENT-READ), `Formalism.GradedWeylDivisibility.highest_weight_line` (PROOF-READ), `Formalism.BasicNotions.factSqHighestWeight` (PROOF-READ), `Formalism.BranchingDeterminantCap.bs_dual_le_weyl` (PROOF-READ).
- **`P5.S2.R18`**: `GlobalTheory.Branching.exists_intertwining_ne_zero` (PROOF-READ), `GlobalTheory.Branching.genericDet_pow_mul` (PROOF-READ), `GlobalTheory.Branching.AddColumn.add_column` (PROOF-READ), `GlobalTheory.Branching.xiB_ne_zero` (PROOF-READ), `Formalism.BranchingDeterminantCap.BranchMap` (PROOF-READ), `Formalism.BranchingDeterminantCap.branchMap` (PROOF-READ), `Formalism.BranchingDeterminantCap.branch_map_formula` (PROOF-READ), `Formalism.BranchingDeterminantCap.bm_eig` (PROOF-READ), `Formalism.BranchingDeterminantCap.bmD_nil` (PROOF-READ), `Formalism.BranchingDeterminantCap.bm_kill` (PROOF-READ), `Formalism.BranchingDeterminantCap.bmLift_mul` (PROOF-READ), `Formalism.BranchingDeterminantCap.bmG_base` (PROOF-READ), `Formalism.BranchingDeterminantCap.bmG_bidet` (PROOF-READ), `Formalism.BranchingDeterminantCap.bmK_xi` (PROOF-READ).
- **`P5.S2.R19`**: `GlobalTheory.Branching.finrank_le_finrank_directSum_below` (PROOF-READ), `GlobalTheory.Branching.exists_ssIdx_injective` (PROOF-READ), `GlobalTheory.Branching.finrank_nablaSq_eq_card` (STATEMENT-READ), `Formalism.GradedWeylDivisibility.StandardMonomialSpan` (STATEMENT-READ).
- **`P5.S2.R20`**: `GlobalTheory.Branching.branchesAlong_of_irreducible` (PROOF-READ), `GlobalTheory.Branching.comult_of_irreducible` (PROOF-READ), `GlobalTheory.Branching.comult_unitary` (STATEMENT-READ), `GlobalTheory.Branching.branchesAlong_all` (STATEMENT-READ), `GlobalTheory.nonempty_directSum_equiv_of_finrank_le` (STATEMENT-READ), `GlobalTheory.IntertwinerSum.finrank_intertwiningMap_directSum` (STATEMENT-READ).
- **`P5.S2.R21`**: `gelfand_tsetlin_branching` (STATEMENT-READ), `highest_weight_irreducible` (STATEMENT-READ), `PI.HwIrred` (PROOF-READ), `PI.GTBranch` (PROOF-READ), `PI.WGB.gTBranch_of_steps` (STATEMENT-READ), `PI.WGB.fixed_line_exists` (STATEMENT-READ), `PI.WGB.stable_complement_exists` (STATEMENT-READ), `PI.WGB.highest_weight_vector_exists` (STATEMENT-READ), `PI.WGB.realize_of` (STATEMENT-READ).
- **`P5.S2.R22`**: `PI.WSF.schurFock_of` (STATEMENT-READ), `schur_fock` (STATEMENT-READ), `PI.SchurFock` (PROOF-READ), `PI.WSF.schurFock_of_steps` (PROOF-READ).
- **`P5.S2.R23`**: `Formalism.BasicNotions.factDelDualNabla` (PROOF-READ), `Formalism.BasicNotions.FactDelDualNabla` (PROOF-READ).
- **`P5.S2.R24`**: `PI.WGL.numbers_dominant_large` (PROOF-READ), `PI.WGL.scalar_vanishing_criterion` (PROOF-READ), `PI.WGL.zScalar` (PROOF-READ), `PI.WGL.Numbers` (PROOF-READ), `PI.WGL.ZScalarVanish` (PROOF-READ), `PI.cBr` (PROOF-READ), `PI.cBd` (PROOF-READ), `PI.GTNum.degZ_eq` (PROOF-READ), `PI.GTNum.interlacing_defect_eq_card` (PROOF-READ).
- **`P5.S2.R25`**: `PI.WGL.xi_coefficient_facts` (PROOF-READ), `PI.WGL.XiFacts` (PROOF-READ), `PI.xi` (PROOF-READ), `PI.WGL.XiA.rowsZ_strictMono` (PROOF-READ), `PI.WGL.XiB.nu_eq` (PROOF-READ), `PI.WGL.XiB.teleM` (PROOF-READ).
- **`P5.S2.R26`**: `PI.WGL.capelli_scalar_identity` (PROOF-READ), `PI.WGL.CapelliZ` (PROOF-READ), `PI.WGL.capZ` (PROOF-READ), `PI.WGL.capF` (PROOF-READ), `PI.WGL.capE` (PROOF-READ), `PI.WGL.capE_glRel` (STATEMENT-READ), `PI.WGL.capScalar` (PROOF-READ), `PI.WGL.eqv_pol` (PROOF-READ), `PI.WGL.pol` (PROOF-READ), `PI.WGL.pol_eq_rowDiv` (PROOF-READ), `PI.WGL.presRing` (PROOF-READ), `PI.WGL.deriv_rowGen` (PROOF-READ), `Formalism.GradedWeylDivisibility.rowGen` (PROOF-READ).
- **`P5.S2.R27.L1`**: `PI.WGL.TupleCore` (PROOF-READ), `PI.WGL.tuple_decomposition_formula` (PROOF-READ), `PI.WGL.LTD.goodL_exists` (PROOF-READ), `PI.WGL.LTC.word_clause` (PROOF-READ), `PI.WGL.LTC.polarization_of_constant` (PROOF-READ), `PI.WGL.LTB.top_component_formula` (PROOF-READ), `PI.WGL.LTB.mlift_std` (PROOF-READ), `PI.WGL.LTF.Mlift_rowW` (PROOF-READ), `PI.WGL.LTE.Mlift_mem_colWt` (STATEMENT-READ), `PI.WGL.LTE.colWt_eq` (PROOF-READ), `PI.WGL.LTM.Mlift` (PROOF-READ).
- **`P5.S2.R27.L2`**: `PI.WGL.ioExists_of` (STATEMENT-READ), `PI.WGL.ioExists_of'` (PROOF-READ), `PI.WGL.ioExists_of_cap` (PROOF-READ), `PI.WGL.capFacts_of` (PROOF-READ), `PI.WGL.capXi` (PROOF-READ), `PI.WGL.io_fixed_up` (PROOF-READ), `PI.WGL.io_torus_diag` (PROOF-READ), `PI.WGL.equivariant_divisibility` (PROOF-READ), `PI.WGL.sqAct_tv` (PROOF-READ), `PI.WGL.equivariant_partial_weight` (PROOF-READ), `PI.WGL.equivariant_last_degree` (STATEMENT-READ), `PI.WGL.decomp_of` (PROOF-READ), `PI.WGL.zComm_of` (PROOF-READ), `PI.WGL.fockDetect_of` (PROOF-READ), `PI.WGL.Fock6.word_adj` (PROOF-READ), `PI.WGL.Fock6.word_reduce` (PROOF-READ), `PI.WGL.IoExists` / `EqvDiv` / `EqvRowWt` / `EqvLast` / `Decomp` / `ZComm` / `FockDetect` (all PROOF-READ in `ZScalarVanish.lean` and `LiftDefs.lean`).
- **`P5.S2.R27`**: `PI.WGL.liftMod_of` (STATEMENT-READ), `PI.WGL.liftMod_asm` (PROOF-READ), `PI.WGL.LiftMod` (PROOF-READ), `PI.WGL.OtherPart` (PROOF-READ).
- **`P5.S2.R28`**: `Formalism.L2.DIV.BrJ.branching_interlacing_pairs` (STATEMENT-READ), `Formalism.MainNotions.PrimeDegreeVariant.Conclusion6` (PROOF-READ), `gTLower_of` (STATEMENT-READ), `PI.GTLower` (PROOF-READ), `PI.Branch` / `PI.IsIota` / `PI.IsBr` / `PI.IsTranspose` (PROOF-READ), `PI.WGL.gTLower_of` / `gTLower_of_steps` (STATEMENT-READ), `PI.WGL.ioIntegral_of` (STATEMENT-READ), `PI.WGL.adjointBr_of` (PROOF-READ), `PI.WGL.brIntegral_of` (PROOF-READ), `PI.WGL.Adj.nf_sqAct_adj` (PROOF-READ), `PI.WGL.BrInt.rat_of_pairings` (PROOF-READ), `GlobalTheory.ColPeriodTies.boundAt_of_ties` / `GlobalTheory.BrPairLocal.finLocal` / `GlobalTheory.TrueBranch.ne_formula` (STATEMENT-READ).

### Repairs applied in Review 2

All 15 numbered statements are exact (0 statement edits, 0 Ledger remarks added). Five proofs were repaired in place (1 blocker, 4 majors, 5 minors):
1. **`P5.S2.R27.L2` (a) (blocker)**: Closed the circular/unjustified claim $c_{\mathrm{Br}}(\lambda,\sigma)\,\xi_{\lambda,\sigma}=\mathcal Z(\xi_{\lambda,\sigma})$ by using the explicit Capelli operator $\mathcal Z$ from the proof of `P5.S2.R26` and verifying directly (mirroring `PI.WGL.capXi`, `io_fixed_up`, `io_torus_diag`) that $E_{p,l}(\xi_{\lambda,\sigma})=0$ for $p<l$ and $E_{p,p}(\xi_{\lambda,\sigma})=\sigma_p\xi_{\lambda,\sigma}$, yielding $\mathcal Z(\xi_{\lambda,\sigma})=c_{\mathrm{Br}}(\lambda,\sigma)\,\xi_{\lambda,\sigma}$ independently (with $\mathsf n=0$ trivial).
2. **`P5.S2.R18` Steps 1, 2, 5 (2 majors + 1 minor)**: (i) Corrected the reversed inductive lifting condition in Step~5 (leave size $s_1$ unlifted if $s_1=\mathsf n$ or $\lambda_{s_1+1}\le\sigma'_{s_1+1}$; lift to $s_1+1$ when $s_1<\mathsf n$ and $\lambda_{s_1+1}>\sigma'_{s_1+1}$) and added the missing base case $K=0$ ($G=z_{N,1}^{\lambda_1}$, matching `bmG_base`); (ii) resolved the notation clash between the shifted `R15` convention and the unshifted non-negative `R10` convention by writing $\nabla_{\C}(\mathsf n\times\mathsf n;\mu')$ / $\nabla_{\mathsf n,\mathsf n}(\sigma)$ and $\mathrm{hw}^{\mathrm{un}}_{\mu'}$ / $\mathrm{hw}^{\mathrm{un}}_\sigma$ throughout Steps~1--2 and~5; (iii) noted $\kappa=\beta_i\le\lambda_i$ and $\omega$-maximality of $\beta$ in Step~3.
3. **`P5.S2.R26` (b) (major)**: Fixed the swapped transvection indices from $g(T)=I_{\mathsf n}+T\,e_{l,p}$ to $g(T)=I_{\mathsf n}+T\,e_{p,l}$ ($g(T)^{\mathsf T}=I_{\mathsf n}+T\,e_{l,p}$, $\operatorname{diag}(g(T),1)^{\mathsf T}=I_N+T\,e_{l,p}$, matching `CapelliEqv.lean:108-111`), and noted the trivial $\mathsf n=0$ case.
4. **`P5.S2.R27.L2` (b)(i) (major) & (d) (minor)**: Fixed the swapped transvection indices from $g=I_{\mathsf n}+T\,e_{e,c}$ to $g=I_{\mathsf n}+T\,e_{c,e}$ ($g^{\mathsf T}=I_{\mathsf n}+T\,e_{e,c}$, $\operatorname{diag}(g,1)^{\mathsf T}=I_N+T\,e_{e,c}$, matching `LiftEqvDiv.lean:12-43`), and clarified in `(d)` that $\mathcal Z$ commutes with row-weight projections via row-weight grading of $\nabla_{\C}(\mu)$ and `(b)(ii)`.
5. **`P5.S2.R17`, `P5.S2.R19`, `P5.S2.R20` (3 minors)**: Added `(whenever $E_{l,p}^{(s)}F\ne0$)` in `R17` Step~2; corrected $M_{c,l+1}=0$ range from $c<l$ to $c\le l$ in `R19`; cleaned up the projection isomorphism phrasing ($K_S\to\nabla_{\C}(\mu_0)$ with $\abs S\ge2$) and the Schur's lemma justification ($\dim_{\C}\End_H(\nabla_{\C}(\mu))=1$ via an eigenvalue over $\C$) in `R20`.

### Post-repair build (Review 2)

`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P5_S2_b.tex" --name P5_S2_b_rev2`: **OK**, **24 pages**, **0 undefined control sequences**, **0 multiply defined labels**, **0 "Missing character" lines**, **0 non-ASCII characters**, **0 overfull boxes > 10pt** (`max 0pt`), **41 expected external undefined references** (`res:P5.S2.R10`, `R11`, `R12`, `R15`, `res:A.6.7`, `res:A.8.5`, `res:P7.S6.R15.L7`).
