# Evidence for chunk P6_S6_b (units P6.S6.R10b, P6.S6.R10c, P6.S6.R11, P6.S6.R12)

Output: `paper/tex/sections/P6_S6_b.tex`. Compiled with `build_section.py ... --name P6_S6_b`: OK, 14 pages,
0 undefined control sequences, 59 undefined references (other chunks; expected), 37 overfull boxes (long Lean names in
`\Lean` lines; cosmetic).

Extra numbered items written by this chunk (for the editors to number): `res:P6.S6.R10b.D1` (definition: vocabulary
of cusp forms of type, theta functions and theta kernels, recalled because the Lean statement bundles notions of
later units P9.S6.R01 and P6.S6.R43a, see note of R10b), lemmas `res:P6.S6.R10b.L1`, `.L2`, `.L3` (Split REQUIRED),
remark `res:P6.S6.R10b.Inputs` (the 53 published inputs of `ThetaLocalInputs`), and three Ledger remarks
`res:P6.S6.R10b.Ledger`, `res:P6.S6.R10b.AssemblyLedger`, `res:P6.S6.R10c.Ledger`.

Notation note for the editors: the units use the letters $t$ (twist), $a$ (index), $d$ (pure datum), $u$ (form) as in
the sketches of R08, R10a, R12, which conflicts with C.1 (fixed letters). Inside the new lemmas I avoided further
conflicts (nodes $\mathsf N\to\mathsf N'$, exponent $\varrho$, Sobolev order $\varsigma$, finite vectors $w_l$,
index $\varpi$). The words "grid", "row base", "listed cusp forms", "Fock vector", "local vector", "idempotent sum" are
taken from R10a and earlier units of P6; no new macro was introduced.

---------------------------------------------------------------------------------------------------------------------

## P6.S6.R10b (proposition; Origin F; Ready C; Split REQUIRED)

### Lean declarations read
- `GlobalTheory.T.cuspidal_lift_smooth_at_cusps` — PROOF-READ (wrapper of the next).
- `GlobalTheory.CuspSmoothLift.cuspidal_lift_smooth_at_of_cuspidal_lift` — PROOF-READ (assembly: 5 arrows x 4 properties = 20 leaves).
- `GlobalTheory.FunPr.ThetaLocalInputs` — STATEMENT-READ (structure of 53 published statements; field list read).
- `GlobalTheory.IndefiniteRowSideFullHecke.CuspAlongSmoothLifts.{Sizes, IsCuspOfType, LiftsMult, LiftsSmooth, RowBase, CuspAlong, CuspAlongSmooth, LiftsCuspidalAt, LiftsCuspidal, LiftsCuspidalSmoothAt}` — read in full (file CuspAlongSmoothRows.lean lines 1-117).
- `Formalism.L2.Theta.{GA, GQ, GfC, GinfC, IsAutFun, IsCuspFun, IsIsoFrame, NI, NIQ}` (IsAutFunDef.lean), `IsAutFunSm`, `gelf`, `normInf`, `Rder` (TiedSmooth.lean), `IsTypeAt`, `SmoothVec`, `Sobolev₂` (TiedType.lean) — read in full (statement pass).
- `Formalism.IndefR.Datum.{WO, IsThetaFunO, IsWeilDatumO, thetaKO, heisO}` — read in full (statement pass).
- `GlobalTheory.Grow.{height, quotHeight, ModGrowth, RapidDec, norm_le_quotHeight_pow}` — PROOF-READ (norm_le_quotHeight_pow); `exists_height_le_two_mul_quotHeight` STATEMENT-READ.
- `GlobalTheory.Grow.RapidDec.integrableOn_mul_of_le`, `RapidDec.integrableOn_modGrowth_mul` — PROOF-READ.
- `GlobalTheory.Chain.LiftConv.integrableOn_of_rapidDec`, `thetaKO_modGrowth` — PROOF-READ.
- `GlobalTheory.CuspDecay.measure_lt_top` — PROOF-READ; `GlobalTheory.Mem.VolFin.finVol` — STATEMENT-READ (60-line proof of finite volume; the text cites Borel–Harish-Chandra, A.6.3, instead: different route, see below).
- `GlobalTheory.IndefiniteRowSideFullHecke.ThetaKernelGrowth.{ThetaGrowth, KernelBound}` — read; `GlobalTheory.KernelSeminorm.thetaGrowth` — STATEMENT-READ (Ledger (iii)).
- `GlobalTheory.CuspThetaConvX.integrableOn_theta_kernel_mul_cusp_form` (= `GlobalTheory.T.twisted_theta_kernel_mul_cusp_form_integrableOn`) — PROOF-READ.
- `GlobalTheory.ArrowLiftAut.theta_lift_isSmoothAutomorphic` — PROOF-READ; `GlobalTheory.ArrowLiftAut.lift_isAutFunSm` — PROOF-READ at one level (calls `GlobalTheory.Mem.Lift.IsKerSys.lift`, STATEMENT-READ only: Ledger (v)).
- `GlobalTheory.T.twisted_theta_lift_isCuspidal` (body `theta_lift_isCuspidal`) — PROOF-READ.
- `GlobalTheory.T.twisted_theta_lift_hasKType` (body `theta_lift_hasKType`) — PROOF-READ.
- `GlobalTheory.T.cusp_type_approximation_by_fock_lift` / `GlobalTheory.CuspTypeApproxX.cuspType_lift_approx_fockSpace` — PROOF-READ (L2).
- `GlobalTheory.T.cusp_forms_approximated_by_theta_lifts` / `GlobalTheory.CuspApproxX.cusp_form_approx_by_lift` — PROOF-READ (L2 step 1).
- `GlobalTheory.T.theta_lifts_dense_in_cusp_forms` (body `upperArrow_approx`) — PROOF-READ (L2 step 2; 100-line estimate, followed exactly: constants $M=C_k2^AH^AK_0$, $\delta=\varepsilon/(M+1)$).
- `GlobalTheory.T.pure_cusp_form_approx_of_twist`, `GlobalTheory.CuspPureApprox.exists_sum_approx_pure_cusp_form` — PROOF-READ (two-line composition); its two inputs `GlobalTheory.T.kFinite_cusp_forms_dense` (dom 25), `GlobalTheory.T.kFinite_cusp_form_finite_sum_expansion` (dom 176) — STATEMENT-READ (Ledger (i)).
- `GlobalTheory.FockDensity.fockDense` — STATEMENT-READ via its use (Ledger (ii)).
- `GlobalTheory.CuspLocApprox.{LocApprox, isCuspFun_of_locApprox}` — PROOF-READ (L3); `GlobalTheory.AutFunCompare.{unipRad_cocompact, integrableOn_constTerm, isCuspFun_iff_constTerm}` — STATEMENT-READ (used as: compactness of $N(F)\backslash N(\A)$, integrability of continuous invariant functions; cited A.6.3 in text).
- `GlobalTheory.IndefiniteRowSideFullHecke.FinitePartTypes.{HasTypeAt, finPartOfType}` — read; `GlobalTheory.T.automorphicForm_uniformLimit_discreteSeries_series` — STATEMENT-READ; `GlobalTheory.ClosureSeries.closure_model` — STATEMENT-READ (dom 563; Ledger (iv)); `GlobalTheory.T.cusp_value_has_prescribed_type`, `GlobalTheory.T.exists_lift_of_type_automorphism` — STATEMENT-READ.
- Column arrow: `GlobalTheory.T.columnLift_isCuspForm` (body: `isCuspFun_of_definite`) — PROOF-READ (my text proves the definite case directly: an isotropic frame cannot exist in a totally definite space); `GlobalTheory.T.columnConvolution_integrableOn` — PROOF-READ (calls `thetaKO_mul_cusp_integrableOn_fst`, STATEMENT-READ, same mechanism as L1); `GlobalTheory.T.columnLift_hasTypeAtPlaces` — PROOF-READ (uses `definite_unitary_cuspidal_decomposition`, `smooth_of_theta_lift_finite_sum`, `GlobalTheory.ColTypeLift.isTypeAt_sum`, all STATEMENT-READ: Ledger (vii), (iv)).
- Upward arrow convergence `GlobalTheory.T.twisted_upward_theta_integral_converges` — PROOF-READ (via `conj_thetaKO_mul_integrableOn`, STATEMENT-READ).
- (th), (up), (dn) cuspidality/type/smoothness leaves — only the names of the lemmas they call were read (INFERRED that they follow the same pattern): Ledger (ix).
- `GlobalTheory.T.twisted_thetaLift_cuspidal`, `GlobalTheory.PairLift.thetaPairLift_cuspidal_of_hypotheses` — PROOF-READ at one level (calls `liftsCuspidal_of_functoriality`, dom 114, not read: Ledger (vi)).
- (b): `GlobalTheory.FlipRun.cuspStep_of_large_flipRun` — PROOF-READ; `GlobalTheory.FlipRun.{CuspStep, IsCuspListed}` — read; `GlobalTheory.T.cusp_transition_rightward` / `GlobalTheory.RightArrowCusp.cuspStep_rightward` — PROOF-READ (constants 0, 0; calls `GlobalTheory.GridJoin.exists_gridPre`, `lift_right_of_smooth`, `sizes_of_sizeRows`, STATEMENT-READ); `GlobalTheory.T.flipRun_descending_cusp_transition` — STATEMENT-READ (Ledger (viii)).

### STATEMENT PASS
- `LiftsCuspidalSmoothAt D` = `Sizes D →` for every grid `G` over a real datum `R` with `RowBase R` and `G.Is`: `CuspAlongSmooth G`.
- `Sizes D`: $1800<r$ and $2N^3<b_\tau(j+1)-b_\tau(j)$ for all $\tau$, $j+1<m$, where `bigN D` $=k+m(t+s+1)$, $s$=`sLen D` (rank of $V_{i,j}$ is $r+jt+is$, `rankV`). Printed as (Sz).
- `RowBase R`: level character `R.toLevCh.Is A.μ0`, `IsInfFam R.θ`, and three measure models `models_νY, νY', νX`. Printed in words ("row base").
- `CuspAlongSmooth G`: five fields X, th, up, dn, col; each `LiftsSmooth θ m K` = for every `IsCuspOfType θ A φ`: (∀h, integrable on the fundamental domain) ∧ `IsCuspOfType θ B (lift)`. Kernels: X, th: `thetaKO ω h g Φ`; up: `star (thetaKO (G.dn i).ω h g Φ)`; dn: `thetaKO (G.dn i).ω g h Φ`; col: `thetaKO (G.col t j).ω g h Φ`. Printed as the list of arrows and part (a).
- `IsCuspOfType θ N φ` = `IsAutFunSm θ N.V φ ∧ IsCuspFun N.V φ ∧ ∀ τ, IsTypeAt θ N.V τ (N.S τ) φ`. Unfolded in Definition D1 (i)-(iv): `IsAutFun` (left GQ-invariance, open level subgroup of the finite part, continuity); `IsAutFunSm.smooth` (ContDiff of products of one-parameter subgroups), `.zfin` (finite-dimensional space stable under `gelf τ k`), `.growth` (iterated derivatives bounded by $C\,\mathrm{normInf}^N$); `IsCuspFun` (vanishing constant terms along all isotropic frames, any Haar measure, any fundamental domain); `IsTypeAt` (series of matrix coefficients of a discrete series `IsDS ε lam σ` with parameter enumerated by `S`, smooth vectors, Sobolev-continuous functionals, the summability and the continuity bound $B$).
- `IsThetaFunO ψ S T f`: quasi-periodicity, Heisenberg level, continuity, smoothness; `thetaKO ω g h f = ω(g,h) f 0`. Printed in D1.
- `CuspStep W M ρ t` (part (b)): for every grid arrow `a` for `t`, idempotent sum `e` of `locPl G t`, local vector `f`, polynomial `Q`, `IsCuspListed θ a.src F` (smooth automorphic, cuspidal, listed): `LiftConv` and `IsCuspListed` of the lift. Printed in (b).
- `Big` (R08(a)): $\exists C_0\,\forall\varepsilon\,\forall C\ge C_0\,\exists x_0$ ...; printed as "eventually in the sense of R08(a)".
- No Lean identifier remains in the printed statement.

### Disagreements sketch vs Lean
1. The Lean statement has a second hypothesis `LiftsCuspidal` (lifts of listed cusp forms by finite Fock vectors are listed cusp forms, with a linear map on multiplicity spaces), not mentioned in the sketch. It is discharged from the published inputs by `GlobalTheory.T.twisted_thetaLift_cuspidal`. The paper statement assumes only the published inputs and uses `LiftsCuspidal` as Ledger input (vi).
2. The sketch says "for every datum with Sizes, every grid over a row base"; Lean also requires `G.Is` (grid axioms). Printed as "a grid for R".
3. The sketch's "Consequently CuspStep holds along the whole flip run" is a separate Lean statement (`cuspStep_of_large_flipRun`) of `Big` form; printed as part (b). The constants of the descending half were not read, so no value of $C_0,x_0$ is printed for (b).
4. Blueprint note says the Lean statement mentions notions of later units P9.S6.R01 and P6.S6.R43a: confirmed in spirit (real datum `RealDat`, grid `GridPre`, multiplicity maps). Definition D1 recalls what is needed; the editors may prefer to move D1 to the unit that defines grids (R10a) or to reference P9.S6.R01/P6.S6.R43a after reordering.

### Results used that are not in the unit's deps
- P6.S6.R10a (grid choices, grids, listed forms), P6.S6.R08 (eventual quantifier `Big`), A.6.1, A.6.2, A.6.3 used directly (A.6.3 and A.6.1 are in deps; R10a and R08 are not).

### Different route
- Finite volume of $[G_V]$ is cited (Borel–Harish-Chandra, A.6.3) where the archive proves it (`GlobalTheory.Mem.VolFin.finVol`, 60 lines).
- L2 Step 1: the archive obtains the kernel bound uniformly on $h\in C$ from `thetaKO_le_quotHeight` (STATEMENT-READ); the text derives the same bound from (eq. kb) and the height comparison.
- Column arrow cuspidality: proved directly (no isotropic subspace in a totally definite space) rather than citing `GlobalTheory.DefiniteEnd.isCuspFun_of_definite`.

### Ledger entries (Remark res:P6.S6.R10b.Ledger, items (i)-(ix); Remark res:P6.S6.R10b.AssemblyLedger)
- (i) `GlobalTheory.CuspPureApprox.exists_sum_approx_pure_cusp_form` (inputs `GlobalTheory.T.kFinite_cusp_forms_dense`, `GlobalTheory.T.kFinite_cusp_form_finite_sum_expansion`).
- (ii) `GlobalTheory.FockDensity.fockDense`.
- (iii) `GlobalTheory.KernelSeminorm.thetaGrowth` (via `thetaGrowthUnif`; real form `KernelBound.real`).
- (iv) `GlobalTheory.T.automorphicForm_uniformLimit_discreteSeries_series` (= `GlobalTheory.ClosureSeries.closure_to_series`, `closure_model`), `GlobalTheory.T.cusp_value_has_prescribed_type`, `GlobalTheory.ColTypeLift.isTypeAt_sum`.
- (v) `GlobalTheory.ArrowLiftAut.lift_isAutFunSm` (via `GlobalTheory.Mem.Lift.IsKerSys.lift`).
- (vi) `GlobalTheory.T.twisted_thetaLift_cuspidal` = `GlobalTheory.PairLift.thetaPairLift_cuspidal_of_hypotheses` (`liftsCuspidal_of_functoriality`).
- (vii) `GlobalTheory.T.definite_unitary_cuspidal_decomposition`, `GlobalTheory.T.smooth_of_theta_lift_finite_sum`.
- (viii) `GlobalTheory.GridJoin.exists_gridPre`, `GlobalTheory.RightArrowCusp.cuspStep_rightward` (lift_right_of_smooth), `GlobalTheory.FlipRun.cuspStep_down_of_large_flipRun`.
- (ix) leaves of the (th), (up), (dn) arrows: `GlobalTheory.T.twisted_theta_lift_of_cusp_form_isCuspidal`, `..._hasKType`, `GlobalTheory.T.twisted_upward_theta_lift_isCuspidal`, `..._hasKType`, `GlobalTheory.T.twisted_downward_theta_lift_isCuspidal`, `..._hasKType`, smoothness `GlobalTheory.UpConjLift.upward_theta_lift_isSmoothAutomorphic`, `GlobalTheory.T.twisted_downward_theta_lift_isSmoothAutomorphic`, `GlobalTheory.ColLiftAut.columnLift_isSmoothAutomorphicFunction`.
- Established in the text (PROOF-READ): the assembly, L1, L2, L3, the (X)-arrow cuspidality and type steps, the column-arrow cuspidality, part (b) modulo (viii).

---------------------------------------------------------------------------------------------------------------------

## P6.S6.R10c (lemma; Origin F; Ready C)

### Lean declarations read
- `GlobalTheory.RowClaim.{SumOKK, SumRatK, ConstK, LinK, StepProj, ProjAt}` — read (definitions, FormulaAt.lean, StepUnfold.lean).
- `GlobalTheory.FunObj.GridChoice.SumOK` — read (11 fields; statement pass below).
- `GlobalTheory.T.sumOKK_of_theta_local_inputs` = `GlobalTheory.RowClaim.rowSum_of_hypotheses_alt` — PROOF-READ (assembly of the 11 fields, $C_0=x_0=0$); field lemmas `GridChoice.sumOK_classes`, `GridChoice.sumOK_flat_fin_ex`, `GridChoice.sumOK_ex`, `GlobalTheory.T.gridKernelPairing_independent_of_expansion`, `flatIntegrable_aaVac_of_conductor`, `GlobalTheory.RowClaim.Test.pde_ne_q`, `GlobalTheory.RowClaim.Test.guard` — STATEMENT-READ by use only.
- `GlobalTheory.RowTest.sumRatK_of_sumOKK` — PROOF-READ (constants of (a)); `SumRat.vK_mem` (dom 54) — not read (Ledger).
- `GlobalTheory.ConstNZ.constK_alt` — PROOF-READ; `GlobalTheory.FunObj.SquareNonzero` read; inputs `GlobalTheory.T.square_convolution_estimate`, `GlobalTheory.T.exists_integrable_translates_small_convolution`, `GlobalTheory.T.dominant_term_ne_zero`, field `const` of `Choice.Is` — STATEMENT-READ by use.
- `GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.ThetaIntegralsAgree`, `GlobalTheory.SquareSt.{WeilConvergence, LocalMatching}` — read (statements), not unfolded further.
- `GlobalTheory.RowTest.twist_linear_independence_test` — PROOF-READ; `GlobalTheory.RowTest.{ConvK, psiK}`, `GlobalTheory.FunObj.{FConv, fPsiPhi, ThetaConv, BplusConv}` — read; `GlobalTheory.T.twisted_theta_lift_automorphic`, `GlobalTheory.T.besselPeriodCorank_converges_column` — STATEMENT-READ.
- `CompanionTheory.Member.twisted_period_identity_local` — PROOF-READ; `CompanionTheory.Member.ThetaDownProjection.proj_thDn` — PROOF-READ (12 lines); its inputs `sum_act`, `thDn_act`, `heckeProjector_idempotent_compositeLift`, `level_idempotent_bot`, `goodAt` — STATEMENT-READ by use.

### STATEMENT PASS
- `SumOKK` = `Big (∀ t a, ch.S.SumOK t (ch.Phi a))`; the 11 fields of `SumOK` (flat, flatA, fin, ex, vec, indep, cls, gam, wts, br, read) are listed in words in (a), referring to R10a for the objects (supp, IsExpansion, Classes, invGam, WtOK, Interlace, SameShift, ReadOK).
- `SumRatK` = `Big (ch.FieldOK → ∀ t x a, vK ch t x a ∈ range embLL)`.
- `ConstK` = `Big (∀ i j t, SquareNonzero ch.W ch.S.B ch.rm t i j ∧ ch.c i j t ≠ 0)`; `SquareNonzero` = ∃ volume datum `M.Is t`, matched pair Θ, Θ', translate data `z g g₁` with `SquareConv` and ∫ translates z (kerSmall Θ' g g₁) ≠ 0. Printed in (c).
- `LinK` = `Big (∀ a u, ConvK ch a u)`, `ConvK` = `ThetaConv ∧ BplusConv` (convergence of each step of the bottom-row lift, and of the Bessel-type integral over the flag unipotent and then over the fundamental domain). Printed in (d).
- `StepProj` = `Big ProjAt`, `ProjAt` = ∀ t, ∀ good x, `R.e0 (ch.cv.lift t (R.jX t x)) = ch.cv.lift t (R.jX t x)`. Printed in (e).
- Remaining undefined-here notions (FieldOK, good rational $x$, $e_0$, $j_X$, square constants) are those of R10a.

### Disagreements sketch vs Lean
1. (c): the Lean statement `constK_alt` has six hypotheses: `ThetaLocalInputs`, `ThetaIntegralsAgree` (Theorem K, P4.S7.R18/R19), the row `LocalMatching`, and three square analogues `SquareSt.WeilConvergence`, `SquareSt.LocalMatching`, `SquareSt.ThetaIntegralsAgree`. The sketch says "from the six hypotheses"; printed explicitly as hypotheses of (c).
2. (d) and (e) hold with $C_0=x_0=0$ (confirmed from the proofs); (a) also with $C_0=x_0=0$ (confirmed); (b) with the constants of (a).
3. The sketch's Lean names "twist_linear_independence_test" and "twisted_period_identity_local" are misnomers, as the blueprint says; confirmed.

### Results used that are not in the unit's deps
- P4.S7.R18, P4.S7.R19 (Theorem K; hypothesis of (c)); P6.S6.R08 (eventual quantifier). Both earlier in file order.

### Ledger (Remark res:P6.S6.R10c.Ledger)
- (a) the five field lemmas listed above; (b) `GlobalTheory.RowTest.SumRat.vK_mem`; (c) `square_convolution_estimate`, `exists_integrable_translates_small_convolution`, `dominant_term_ne_zero`; (d) `GlobalTheory.T.besselPeriodCorank_converges_column`; (e) `thDn_act`, `heckeProjector_idempotent_compositeLift`, `sum_act`.
- The logical assembly of each of (a)-(e) is PROOF-READ and printed.

---------------------------------------------------------------------------------------------------------------------

## P6.S6.R11 (lemma; Origin F; Ready C)

### Lean declarations read
- `GlobalTheory.RowReal.{genPer, GenConv, formGen}`, `GlobalTheory.RowClaim.{defPer, defTot}`, `GlobalTheory.FunObj.{liftA, liftP, LiftConv, PathConv, rowPath, Vol}`, `GlobalTheory.ChiGrid.GridData.Weil.{kerA, ker}` — read.
- `GlobalTheory.GenConvProof.genPer_conv` — PROOF-READ ($C_0=x_0=0$).
- `GlobalTheory.DefConv.{IsInvCont, Good, step, path, all_colFam, all_rowFam, posDef_of_node, theta_fock, good_col, good_row}` — PROOF-READ.
- `GlobalTheory.CocompactIntegrable.integrableOn_of_cocompact` — PROOF-READ; `GlobalTheory.DefLiftCont.continuous_integral_of_cocompact` — STATEMENT-READ (text gives the dominated convergence argument); `GlobalTheory.definite_unitary_cocompact` (= `GlobalTheory.DefiniteQuotient.exists_compact`) — STATEMENT-READ (text cites finiteness of class sets P5.S2.R08a and compactness of the real points).
- `GlobalTheory.RowReal.genPer_multilinear` — PROOF-READ; `pathLift_column_add`, `pathLift_column_smul`, `liftA_datum_add`, `liftA_datum_smul` — PROOF-READ; `pathLift_row_*`, `colLift_*`, `rowLift_*`, `genPer_*_add/smul` — STATEMENT-READ (same pattern).
- `GlobalTheory.RowReal.genPer_move` — PROOF-READ (73 lines); `outer_move` — PROOF-READ; `pathLift_column_translate` — PROOF-READ; `setIntegral_fd_mul_right`, `integral_ker_move`, `pairVec_mul_real`, `formGen_mul_real`, `kappa_fst_move`, `kappa_snd_move`, `pathLift_*_leftInvariant`, `unitaryEmbedding_mul` — STATEMENT-READ.
- `GlobalTheory.RowReal.gen_left` — PROOF-READ; `GlobalTheory.RowBplus.pairVec_left`, `GlobalTheory.ThetaProjEquiv.ext_left`, `left_cast` — STATEMENT-READ.

### STATEMENT PASS
- `GenConv ch t a M d y Q ξ η` = `PathConv` of the column path (top line) for `pairVec coefPlus ξ (ch.col a)` ∧ `PathConv` of the row path (column $m$) for `formGen ch t y η` ∧ integrability on `M.fd (.grid m m)` of the product with `stabilizerEmbedding`. Printed.
- `genPer` = `defPer` with free $\xi,\eta$ (R08(c)). Printed.
- (iii) hypotheses `h1`, `h2` (the Fock vectors of $Q'$ are the $\Weil$-translates of those of $Q$ at the pairs of real points `ptTop g j`, `ptTop g (j+1)`, resp. `ptGrid`) and the volume hypotheses `hMr`, `hMc`, `hd1`, `hd2`, `hξ`, `hη` — printed in words ("volume data at the nodes, pure data with vectors, invariance (iv)").
- $G_c$ and the real points are those of R07/R09.

### Disagreements sketch vs Lean
- None of substance. The sketch's (i) "for all $Q,\xi,\eta$" is under the support/expansion hypotheses, as printed. (ii) and (iii) are not `Big` statements in Lean (they are pointwise lemmas with explicit hypotheses); (i) and (iv) are `Big` with $C_0=x_0=0$. Printed with the eventual quantifier around all four, which is equivalent since (ii), (iii) hold pointwise under (i), (iv).

### Results used that are not in the unit's deps
- P6.S6.R07 ($G_c$), P6.S6.R09 (real points of $G_c$), P4.S4.R00a (definiteness of the nodes), P6.S6.R10a (SumOK, supports, expansions). All earlier in file order.

### Different route
- Cocompactness of definite unitary quotients: cited (finiteness of class numbers, P5.S2.R08a, and compactness of real points) where the archive has `GlobalTheory.DefiniteQuotient.exists_compact` (not read).

### Ledger
- None filed (the statement-read lemmas are elementary measure theory or the equivariance of the Weil representation, given in the text).

---------------------------------------------------------------------------------------------------------------------

## P6.S6.R12 (proposition; Origin F; Ready C)

### Lean declarations read
- `GlobalTheory.RowReal.invLine_big` — PROOF-READ.
- `GlobalTheory.RowReal.invLine_of_iso` — PROOF-READ (54 lines).
- `GlobalTheory.RowReal.InvLine`, `PeriodsOnLine`, `RealLine` — read (statement pass).
- `GlobalTheory.RowReal.periodsOnLine_of_invLine` — PROOF-READ.
- `GlobalTheory.RowReal.periodsOnLine_big`, `GlobalTheory.T.rowTest_definitePeriods_invariant_functional`, `GlobalTheory.T.rowTest_realPlaces_definitePeriods_onOneLine`, `GlobalTheory.RowReal.realLine` — PROOF-READ (wrappers, `big_mono`).
- `GlobalTheory.RowReal.realLine_of_periodsOnLine`, `sum_sum_line` — PROOF-READ.
- `GlobalTheory.RowReal.invFun_of_multilinear` — PROOF-READ (universal property, invariance on pure tensors); `omLiftOfMultilinear`, `omRep` — STATEMENT-READ.
- `GlobalTheory.OneFunctional.oneLine` (R07), `GlobalTheory.RowReal.exists_fock_transport` (R09), `GlobalTheory.CoefPsi.coefPsi`, `GlobalTheory.CoefBase.coefBase` (R10), `genPer_multilinear`, `genPer_move`, `gen_left`, `genPer_conv` (R11) — used as stated in their units.

### STATEMENT PASS
- `PeriodsOnLine ch` = ∃ ell : PolCol × PolRow → ℂ, ∀ t a, SumOK → ∀ β ∈ supp → ∀ M, IsTermVol → ∀ τ, IsExpansion → ∀ d ∈ τ.support, ∀ y, ∃ κ, ∀ P, defPer t S M P d (colFn ch a) (formTop ch t y) = κ · ell P. Printed.
- `RealLine ch` = ∃ ell ≠ 0, (∀ ... ∀ y, ∃ K, ∀ σ finsupp, defTot t S M σ τ ... = (Σ σ_P ell P)·K) ∧ ∀ z, ∃ σ, (z = 0 → σ = 0) ∧ Σ σ_P ell P = z. Printed.
- `IsTermVol` printed as "volume data $M$ of the term of $\beta$" (R10a).

### Disagreements sketch vs Lean
- None. The sketch's "for all $(t,a,\beta,M,\tau,d\in\mathrm{supp}\,\tau,y)$" includes the hypotheses SumOK, β ∈ supp, IsTermVol, IsExpansion, as printed.
- Constants: $C_0=\max(C_1,C_2)$, $x_0=\max(x_1,x_2)$ with all four equal to $0$ by R11 (gen_left and genPer_conv have $C_0=x_0=0$).

### Results used that are not in the unit's deps
- P6.S6.R01, P6.S6.R02 (good entries of the rows: `rowEntries_good`), P6.S6.R10a. Earlier in file order.

### Ledger
- None.

---------------------------------------------------------------------------------------------------------------------

Page count reported by the harness: 14 pages (planned 21.5; the difference is the deep inputs of R10b and R10c filed in
the Ledger rather than written out).

---------------------------------------------------------------------------------------------------------------------

## REVIEW RESPONSES (referee, after review `paper/tex/reviews/P6_S6_b.review.md`)

Notation now follows R08/R09/R10/R10a of chunk P6_S6_a: point $\mathsf P$, twist $\mu$, test index $\mathfrak i$, choice
$\mathsf{ch}$, volume datum $\mathsf M'$, pure datum $\mathbf d$, expansion $\varpi$, rational point $z$, $\rho^+$, $\rho_X$,
$t^{\rm R}_j,t^{\rm C}_i$, $\mathrm{pt}^{\rm top}_n,\mathrm{pt}_i$; theta functions $\Psi$, theta kernel $\vartheta_\Weil$, kernels
$\mathcal K_\alpha$, core nodes $\Pi_i$, multilinear map $\mathcal J$ (local renamings to free the fixed letters t, a, d, x, u, b,
k, n, K, g_0, g_1, Φ, θ, ψ).

- R10b.D1 (minor): \Lean line added; additive character $\psi_{\mathcal R}$; theta kernel $\vartheta$ and its continuity and
  invariance derived from the Weil-datum axioms `om_pres`, `om_aut`, `om_cont` (PROOF-READ: `IsWeilDatumO`); height defined
  (`Grow.height`, `AdelicU.heightGL`, `htOf`, STATEMENT-READ of the definitions); Bochner convention stated; centre claim removed.
- R10b.L1 (typo sob(f)): fixed.
- R10b.L2 (major, missing hypotheses): published inputs, (Sz), row base, grid, twist $\mu$ and integrability hypothesis added
  as in `cusp_type_approximation_by_fock_lift`; "on $A$" corrected; constants renamed ($B_C$, $I_\varpi$, $M_1$, $M_2$, $\Psi_0$).
- R10b.L3 (minor, special case): restated as `isCuspFun_of_locApprox` (only the approximation hypothesis); left invariance
  derived (`leftInv_of_locApprox`); proof completed.
- R10b.L3 proof (major, $\mu(\mathcal F_I)<\infty$): covering argument written; integrability of $n\mapsto f(ng)$ shown.
- R10b statement (major): (Sz) restated with the 1-indexed list of P3.S4.R01(a): $b_{l+1}(\tau)-b_l(\tau)>2N_{\mathsf P}^3$,
  $1\le l\le m-1$, $N_{\mathsf P}=k+m(t+r+7)$ (`sLen D = r+6`, `bigN`); twist $\mu$; "the choice" instead of "grid choice";
  arrows with pairs and twist-dependent fundamental pairs; (b) a separate item; local vector relative to the vacuum of the
  real match; row base glossed as in `RowBase`/`models_νY`.
- R10b grid undefined (major, (e)): NOT FULLY REPAIRED. The consequences of the grid axioms used are listed in the text and
  Ledger item (x) records the forward reference to P6.S6.R43a / P9.S6.R01 (`GridPre`, `GridPre.Is`); the editors must reorder
  or keep the forward reference.
- R10b (th), (up), (dn) (major, inference presented as proof): now explicitly Ledger input (ix); the (th) cuspidality
  mechanism recorded as PROOF-READ at one level (`ThLiftCusp.theta_lift_of_cusp_form_isCuspidal`).
- R10b (b) proof (major): rewritten after `cuspStep_of_large_flipRun` and `RightArrowCusp.cuspStep_rightward` (PROOF-READ);
  `lift_right_of_smooth`, `sizes_of_sizeRows`, `flipRun_descending_cusp_transition` added to Ledger (viii) (STATEMENT-READ).
- R10b Ledger typos ((i) exponent, (viii) name `cuspStep_down_of_large_flipRun`): fixed.
- R10c (b) (major): printed as the implication (a) ⇒ (b) with the same constants, for all rational points $z$
  (`sumRatK_of_sumOKK`, `SumRatK`, `x : A.fam.amb.FR t`).
- R10c (c) (major): conjunct `SquareConv` printed (integrability of `kerBig` and of `translates z kerSmall`,
  `translates z φ u = Σ z_k φ(u k)`, `i j : Fin m`); matched pairs and big/small kernels at name level (Ledger).
- R10c field condition (major): unfolded at one level (`NumbersIn`: chars, eighth, roots, phases, sqrt, jets, ratios, bottom).
- R10c (d) proof (major): rewritten after `RowLift.twisted_lift_from_base_field` (PROOF-READ): matching grid
  `twist_row_lift_exists`, `start_mem`, Ledger (vi), `transport_stepS`, `row_induction`, `isAutFun_transportS` (all
  STATEMENT-READ, added to the Ledger).
- R10c (c) citations (minor): onto property of the real match and admissibility (`hch.const`); local matching cited as P4.S6.R07.
- R11 local definition of genPer/GenConv (blocker): deleted; R08(c) used (moved vectors `movedVec`).
- R11 scope (major): (ii) and (iii) stated pointwise with the Lean hypotheses (`genPer_multilinear`, `genPer_move`), (iv) for
  all $\mathfrak i,\xi,\mu,y,\eta$ (`gen_left`); Bochner convention made explicit for (iii).
- R11 (iii) proof (major, right invariance): argument via the modular character written (`measurePreserving_mul_right`,
  `map_mul_right_of_finE`, PROOF-READ).
- R11 (i) proof (minor): covering inequality corrected.
- R12 (major, first root): part (a) = `InvLine` printed; (b) = `PeriodsOnLine`, (c) = `RealLine`.
- R12 Step 1 (major, hypotheses of R10): orthonormal frames (`posOnb_of_defNode`, STATEMENT-READ), models of the core (H5),
  Weil datum over $\mathcal R$ (admissibility) now checked in the text.
- R12 (minor): $e$ defined from the choice alone, $\eta_w=(v\mapsto\mathrm{pr}_X(v)(w))$ with $F_{\eta_w}=\mathrm{formTop}(\mu,y)$
  (definitional in `invLine_of_iso`); OM written with $W_\psi$, $W_{\rm base}^\ast$; pairs denoted $Q$.
- Build: `build_section.py ... --name P6_S6_b`: OK, 16 pages, 0 undefined control sequences, 68 undefined references (other
  chunks, including the new forward references P6.S6.R43a, P9.S6.R01, P4.S6.R07), 51 overfull boxes (Lean names).


---------------------------------------------------------------------------------------------------------------------

## CLOSURE (closing editor, job P6_S6_b, 2026-11-30)

Ledger remarks before: 3 (`res:P6.S6.R10b.Ledger` with items (i)-(x), `res:P6.S6.R10b.AssemblyLedger`, `res:P6.S6.R10c.Ledger`
with items (a)-(e)). After: 2 (`res:P6.S6.R10b.Ledger` rewritten with 3 items, `res:P6.S6.R10c.Ledger` rewritten with 5 items).
`res:P6.S6.R10b.AssemblyLedger` keeps its label on an ordinary remark "What the proof of R10b uses".
Build `build_section.py ... --name P6_S6_b_close`: OK, 27 pages (was 16), 0 undefined control sequences, 84 undefined
references (all labels of other files present in the label index; none missing), 69 overfull boxes (Lean names).

New results: `res:P6.S6.R10b.L4` (kernel bound), `.L5` (density of Fock vectors), `.L6` (kernel systems; theta kernels are
kernel systems), `.L7` (type closed under local uniform limits; listed forms have type), `.L8` (density of listed cusp forms),
`.L9` (totally definite nodes). Changed: `res:P6.S6.R10b.D1` (Heisenberg translation, level, action of G_S x G_T on W(A), and the
two Weil-datum axioms om_heis, om_unit made explicit: used by L4); `res:P6.S6.R10c` (d): letter u replaced by \mathsf u (notation of
R10a). The grid paragraph gained the intertwiners It_alpha, finite vectors, the span M_N of multiplicity maps and the named
property (LC).

### Per Ledger item

R10b.Ledger
- (i) density of listed cusp forms: kind (4), written as `res:P6.S6.R10b.L8`. Read: `GlobalTheory.CuspPureApprox.exists_sum_approx_pure_cusp_form`
  (statement), `GlobalTheory.KFinCuspApprox.exists_kFinite_approx_of_cusp_form` PROOF-READ (top level: induction over places,
  averaging, weighted bound, stable spaces), `GlobalTheory.KFinCuspSum.kFinite_cusp_form_eq_sum_values` PROOF-READ,
  `GlobalTheory.CuspGK.exists_finite_sum_gelfandKirillov_multiplicity` PROOF-READ (top level), `GlobalTheory.T.gelfandKirillov_globalization`
  STATEMENT-READ; sub-lemmas STATEMENT-READ (listed under DELEGATED); `GlobalTheory.KAvgApprox.one_place` STATEMENT-READ.
- (ii) density of Fock vectors: kind (2) (Hermite functions dense in the Schwartz space; Folland, Harmonic analysis in phase space,
  Ch. 1); the formalization proves it from scratch: `res:P6.S6.R10b.L5`. Read: `GlobalTheory.FockDensity.fockDense` PROOF-READ,
  `GlobalTheory.ChainFr.FockDense`, `fockSpan`, `IsVacF`, `ptF`, `Fr` (definitions read), `GlobalTheory.FockDensity.dense_vec`
  PROOF-READ (top level), `GlobalTheory.FockDensity.dense_coord` STATEMENT-READ.
- (iii) kernel bound: kind (4), written as `res:P6.S6.R10b.L4` (exponents rho = 2 sigma, sigma = 2[E^+:Q] n_S n_T, from
  `thetaGrowthUnif`). Read: `GlobalTheory.KernelSeminorm.thetaGrowth`, `thetaGrowthUnif`, `kernelBound` PROOF-READ;
  `ThetaGrowth`, `KernelBound`, `ThetaGrowthUnif`, `Size.sobO`, `wordSum`, `l2O`, `heisDer`, `thetaLevel`, `IsCovolOne`,
  `heisO`, `actO`, `symplOH`, `IsWeilDatumO` read; `cube_dilate_bound` PROOF-READ (lines 300-346), `norm_mov_nsmul_le`
  PROOF-READ; the other ingredients STATEMENT-READ.
- (iv) closedness of type, listed forms have type, definite sums: kind (4), written as `res:P6.S6.R10b.L7` (a)-(c). Read:
  `GlobalTheory.T.automorphicForm_uniformLimit_discreteSeries_series` (statement), `GlobalTheory.ClosureSeries.closure_to_series`
  PROOF-READ, `closure_model` = `GlobalTheory.T.hasAllKTypes_of_closure_discreteSeriesCoefficients` =
  `GlobalTheory.ClosureSeries.hasTypeAll_of_closure` PROOF-READ, `GlobalTheory.TypeSum.CoefClos.eq_coef_of_closure` PROOF-READ,
  `GlobalTheory.TypeSum.KSeries.hasTypeAll_of_kTypes` PROOF-READ (top level), `FinitePartTypes.{HasTypeAt, finPartOfType}` read,
  `GlobalTheory.CuspValueType.hasTypeAt_cusp_of_cusp_value_type` PROOF-READ, `GlobalTheory.ColTypeLift.isTypeAt_sum` PROOF-READ.
- (v) smoothness of lifts: kind (4), written as `res:P6.S6.R10b.L6`. Read: `GlobalTheory.ArrowLiftAut.lift_isAutFunSm` PROOF-READ,
  `GlobalTheory.Mem.Lift.IsKerSys` read, `GlobalTheory.Mem.Lift.IsKerSys.lift` PROOF-READ, `GlobalTheory.Mem.Lift.isKerSys_thKer`
  PROOF-READ, `GlobalTheory.Mem.LiftFin.{lift_zfin, lift_adjoin, compat_gelf, Compat}` PROOF-READ,
  `GlobalTheory.Mem.GelfParts.gelf_by_parts` PROOF-READ, `GlobalTheory.Mem.ThetaLevel.exists_level` PROOF-READ,
  `GlobalTheory.ColLiftAut.thetaLift_isSmoothAutomorphicFunction` PROOF-READ, `GlobalTheory.DefiniteLiftZfin.definite_unitary_lift_finite_adeles`
  PROOF-READ; ingredients STATEMENT-READ (DELEGATED list). Different routes: (K4) for theta kernels is derived from L4 (the archive
  uses `weilRep_thetaFunction_polynomialGrowth_realPoints`); for column arrows the text derives all of smooth automorphy from L6
  (the archive uses L6 for the Gelfand finiteness and separate lemmas `deformation_lift_smooth`, `lift_moderate_growth` for the
  other two fields).
- (vi) lifts of listed forms (LC): kind (5), STILL OPEN; kept as `res:P6.S6.R10b.Ledger` (ii). Read: `GlobalTheory.T.twisted_thetaLift_cuspidal`,
  `GlobalTheory.PairLift.thetaPairLift_cuspidal_of_hypotheses`, `GlobalTheory.PairLift.liftsCuspidal_of_functoriality` PROOF-READ (top
  level), `GlobalTheory.PairLift.liftsCuspidal` PROOF-READ (top level: chain of five statements), `LiftsCuspidal`, `LiftsCuspidalAt`,
  `CuspAlong`, `LiftsMult`, `Formalism.IndefR.Mult.{IsMultMap, MMap, Mult, MultT, DSModel}`, `GlobalTheory.Grid.Node(.Cusp)` read.
  Size: 113 dominated, cone about 12,470.
- (vii) definite nodes: kind (4), written as `res:P6.S6.R10b.L9`. Read: `GlobalTheory.DefiniteDecomp.cusp_forms_decompose_definite_unitary`
  PROOF-READ (lines 14-151), `GlobalTheory.ColFockRed.theta_lift_finite_sum_smooth` PROOF-READ; sub-lemmas STATEMENT-READ.
- (viii) grids realising a choice and the two cusp transitions: split. (Sz) from the size rows: kind (3) (pointer
  `GlobalTheory.RowSizes.sizes_of_sizeRows`, PROOF-READ). Descending transition: kind (4), written in the proof of R10b (b)
  (`GlobalTheory.FlipRun.cuspStep_down_of_large_flipRun` PROOF-READ: constants 0, 0; part (a) for the (th) arrows of the
  realising grid; transfer statements). Realisation `GlobalTheory.GridJoin.exists_gridPre` (STATEMENT-READ, 306 dominated) and the
  transfer statements (STATEMENT-READ): kind (5), STILL OPEN, kept as `res:P6.S6.R10b.Ledger` (iii).
- (ix) arrows (th), (up), (dn): kind (4): proof of R10b rewritten. Smoothness by L6 (`ThetaLiftSmoothAut.theta_lift_of_cusp_form_isSmoothAutomorphic`,
  `UpConjLift.upward_theta_lift_isSmoothAutomorphic` / `UpConjLift.conj_lift`, `DnLiftAut.downward_theta_lift_isSmoothAutomorphic`
  all PROOF-READ); cuspidality and type by the L2-type approximations, (LC), L3 and L7 (`ThLiftCusp.theta_lift_of_cusp_form_isCuspidal`,
  `UpCuspLift.upward_theta_lift_isCuspidal`, `CuspTypeApproxUp.cuspType_lift_approx_fockSpace`, `DnCusp.downward_theta_lift_isCuspidal_of_integrable`,
  `ThetaArrowType.theta_lift_of_cusp_form_hasKType`, `ThetaLiftTypeTh.thetaLift_hasTypeAt`, `UpTypeLift.upward_theta_lift_hasKType`,
  `LiftTypeDn.downward_theta_lift_hasKType`, `DnTypeApprox.downType_lift_approx_span`, `ThetaArrowApprox.theta_lift_approximates`
  PROOF-READ (top level); `CuspLimit.isCuspFun_of_tendsto`, `ThLiftCusp.isCuspFun_of_approx` STATEMENT-READ by use: both reduce to
  L3 on compact sets, ht^flat being bounded there).
- (x) the grid: kind (5), STILL OPEN, kept as `res:P6.S6.R10b.Ledger` (i). The former forward reference to P6.S6.R43a and P9.S6.R01
  was wrong (those results define unitary group data, Bessel subgroups and root models, not grids; no file of the paper defines
  `GlobalTheory.Grid.GridPre`); removed. Read: the defining file `NodeYPredEqChainVertexAtRowZeroLast.lean` lines 1-565
  (GridSp, PlaceDat, GridPre fields, IsSpaces, IsChars, IsArrows, IsMeas, IsData, GridDat, HasLifts) at one level.

R10b.AssemblyLedger: a summary of (i)-(x); rewritten to state what the proof now uses; title changed (no longer a Ledger).

R10c.Ledger
- (a) field lemmas of SumOK: `pde_ne_q`, `guard`: kind (3) (pointers, PROOF-READ). The five lemmas `GridChoice.sumOK_classes`,
  `sumOK_flat_fin_ex`, `sumOK_ex`, `T.gridKernelPairing_independent_of_expansion`, `flatIntegrable_aaVac_of_conductor`: kind (5),
  STILL OPEN (their objects are defined in R10a only by name; cones 650 to 2,100).
- (b) `GlobalTheory.RowTest.SumRat.vK_mem`: kind (5), STILL OPEN; PROOF-READ (top level; the structure is now described in the
  Ledger); its five coefficient-field sub-lemmas STATEMENT-READ by use.
- (c) square estimates: kind (5), STILL OPEN (cones 12,000-15,000).
- (d) matching grid, transport, Bessel convergence: kind (5), STILL OPEN; the reference to the old R10b.Ledger (vi) replaced by (LC).
- (e) `thDn_act`, `heckeProjector_idempotent_compositeLift`: kind (5), STILL OPEN (PROOF-READ at top level: chain relations
  `rel_dnFrom`, `rel_ioX`; Hecke eigen-map of the core); `sum_act`: kind (3) (pointer, PROOF-READ: linearity).

Statement audit notes for the auditor:
- L4 = `ThetaGrowth`/`KernelBound` with A = 2 sigma, d = sigma, sigma = finrank_R(W_inf) = 2 r N, r = finrank_Q F, N = rank S * rank T
  (`thetaGrowthUnif`); the second sentence is `sobO_ne_top` (hypotheses: standard character (part of a Weil datum), infinite family,
  Haar measure, fundamental domain).
- L5 = `FockDense` (exists U, level, density for every sobO); frames `Fr` = (eps, fr) with fr^H J_eps fr = Gram.
- L6 (a) = `IsKerSys.lift` (hypotheses CuspRapidDecay, IsInfFam, IsKerSys, IsQuot, IsCuspForm; conclusion integrability and
  IsAutFunSm); (b) = `isKerSys_thKer` composed with `isWeak_of_datum` (a Weil datum gives std, IsWeak, OmCont).
- L7 (a) = `automorphicForm_uniformLimit_discreteSeries_series` (DS exists, DS unique, HC modules, CW, IsInfFam, SigOK, GoodPar,
  IsAutFunSm, HasTypeAt -> IsTypeAt); (b) = `cusp_value_has_prescribed_type` (ThetaLocalInputs, IsInfFam, SigOK, F in N.Cusp, w,
  tau); (c) = `isTypeAt_sum` (SigOK, IsDefinite).
- L8 = `exists_sum_approx_pure_cusp_form` (exponent renamed rho; listed forms T_l(v_l) with IsMultMap and tuples v_l).
- L9 (a) = `definite_unitary_cuspidal_decomposition`; (b) = `smooth_of_theta_lift_finite_sum` (hypotheses LiftsCuspidal,
  ThetaLocalInputs, Sizes, RowBase, G.Is, j < m, theta function of the column pair, finite sum of listed forms, integrability).
- (LC) as printed = `LiftsCuspidal` (CuspAlong: for each kind of arrow, IsFinVec f -> LiftsMult; M_N = N.Cusp = span of the
  linearised multiplicity maps).
- L2's printed statement (unchanged) omits the Lean hypothesis `LiftsCuspidal`; its proof does not use it (L8, L5, L4 only): a
  correctly proved stronger form.

### DELEGATED TO THE FORMALIZATION (new pointers of this closure)

| declaration | read | why routine |
|---|---|---|
| GlobalTheory.KernelSeminorm.exists_level_multiple | STATEMENT-READ | denominators of finite components bounded by heights |
| GlobalTheory.KernelSeminorm.cube_dilate_bound | PROOF-READ | covering a cube by translates of a fundamental domain; dilation preserves the Haar measure of the compact quotient |
| GlobalTheory.ThetaGrowth.sobolev_iter | STATEMENT-READ | iterated one-dimensional Sobolev inequality |
| GlobalTheory.ThetaGrowth.sobolev_step | STATEMENT-READ | one-dimensional Sobolev inequality |
| GlobalTheory.ThetaGrowth.dv_om | STATEMENT-READ | derivative of the intertwining axiom |
| GlobalTheory.KernelSeminorm.norm_mov_nsmul_le | PROOF-READ | norm estimate from norm <= C height |
| GlobalTheory.Grow.normInf_le_height | STATEMENT-READ | comparison of archimedean norm and height |
| GlobalTheory.KernelSeminorm.l2O_foldl_dvL_le_pow_mul_sobO | STATEMENT-READ | expansion of derivatives in a basis |
| GlobalTheory.Size.sobO_ne_top | STATEMENT-READ | continuous periodic functions are square integrable on a compact quotient |
| GlobalTheory.FockDensity.dense_coord | STATEMENT-READ | classical Hermite density, proved from scratch (kind (2) pointer) |
| GlobalTheory.T.smoothCuspForm_mem_unitaryRapidDecayForms | STATEMENT-READ | rapid decay of cusp forms (A.6.3) |
| GlobalTheory.T.thetaKernelLift_converges_continuous_growth_deriv | STATEMENT-READ | dominated convergence, differentiation under the integral |
| GlobalTheory.T.mem_smoothFunctions_of_closed_rightDerivatives | STATEMENT-READ | closed under derivatives implies smooth |
| GlobalTheory.T.unitaryAdelicHeight_coset_le_normInf_pow | STATEMENT-READ | height of h0 g polynomial in the norm of g |
| GlobalTheory.T.integration_by_parts_rightDerivative_adelicQuotient | STATEMENT-READ | integration by parts on the quotient |
| GlobalTheory.T.gelfand_operator_adjoint_decaying | PROOF-READ | transpose of Gelfand operators (via gelf_by_parts, exists_adj) |
| GlobalTheory.T.exists_open_level_fixing_theta_function | PROOF-READ (top level) | unitarity + continuity; sub-lemma eventually_smul STATEMENT-READ |
| GlobalTheory.T.weilRep_thetaFunction_polynomialGrowth_realPoints | STATEMENT-READ | archive's alternative route for (K4) (mentioned only) |
| GlobalTheory.T.thetaKernel_lieAction_through_weylAlgebra | STATEMENT-READ | classical polarisation-operator description of the oscillator representation (Howe) |
| GlobalTheory.T.gelfandInvariants_act_kernelFamily_shifted | STATEMENT-READ | algebra: Gelfand operators through a Lie action |
| GlobalTheory.T.adjoin_gelfandInvariants_dual_pair_eq | STATEMENT-READ | classical (Howe), proved from scratch (16-declaration cone) |
| GlobalTheory.ClosureSeries.closure_to_series | PROOF-READ | assembly |
| GlobalTheory.ClosureSeries.hasTypeAll_of_closure | PROOF-READ | assembly |
| GlobalTheory.ClosureSeries.coef_of_gkMap | STATEMENT-READ | Casselman-Wallach extension of a functional (A.6.2) |
| GlobalTheory.ClosureSeries.coef_transport | STATEMENT-READ | uniqueness of discrete series (A.6.1) |
| GlobalTheory.T.compactAverage_continuousOn_uniformModerateGrowth | STATEMENT-READ | averaging over a compact group |
| GlobalTheory.T.kProjection_limit_discreteSeriesCoeffs | STATEMENT-READ | averaging the approximants; finite K-multiplicities (A.6.2) |
| GlobalTheory.T.rightDerivativeRelation_of_locallyUniformLimit | STATEMENT-READ | derivatives commute with limits in the sense of distributions |
| GlobalTheory.T.exists_maps_of_relations_alt | STATEMENT-READ | presentation of HC modules (A.6.2) |
| GlobalTheory.T.exists_sobolevContinuous_form_of_moderateGrowthMap | STATEMENT-READ | Casselman-Wallach (A.6.2) |
| GlobalTheory.TypeSum.CoefClos.eq_coef_of_closure | PROOF-READ | assembly of Step 3 |
| GlobalTheory.T.exists_rightKFourierSeries_unitary_moderateGrowth | STATEMENT-READ | Fourier series on a compact Lie group |
| GlobalTheory.T.exists_common_growth_exponent_gK_discreteSeries | STATEMENT-READ | growth versus Sobolev norms (Casselman-Wallach) |
| GlobalTheory.TypeSumCtrl.exists_ctrl | STATEMENT-READ | continuity of the action for a Sobolev norm |
| GlobalTheory.TypeSum.KSeries.hasTypeAll_of_kTypes | PROOF-READ | assembly of Step 4 |
| GlobalTheory.CuspValueType.isTypeAt_value | STATEMENT-READ | axioms of multiplicity maps |
| GlobalTheory.SeriesToClosure.hasTypeAt_of_isTypeAt | STATEMENT-READ (deps read) | truncation + K-finite approximate identity |
| GlobalTheory.CuspValueType.hasTypeAt_cusp_of_cusp_value_type | PROOF-READ | linearity |
| GlobalTheory.ColTypeLift.isTypeAt_sum | PROOF-READ | finite-dimensional models |
| GlobalTheory.KFinCuspApprox.exists_kFinite_approx_of_cusp_form | PROOF-READ (top level) | assembly of Step 1 of L8 |
| GlobalTheory.T.cuspForm_approximation_single_place | STATEMENT-READ (+ KAvgApprox.one_place) | approximate identity on K, rapid decay |
| GlobalTheory.T.kFinite_cuspForm_average_approx | STATEMENT-READ | cuspidality of an average |
| GlobalTheory.T.kFinite_cusp_average_hasKType | STATEMENT-READ | type of an average |
| GlobalTheory.T.kType_preserved_average_other_place | STATEMENT-READ | commuting places |
| GlobalTheory.T.avgOverMaximalCompact_weighted_supNorm_bound | STATEMENT-READ | bound for an average |
| GlobalTheory.T.exists_finiteDim_stable_space_maxCompactAverages | STATEMENT-READ | finite-dimensional stable spaces |
| GlobalTheory.T.cuspForm_gK_submodule_of_type | STATEMENT-READ | the generated module consists of K-finite cusp forms of type |
| GlobalTheory.T.cuspForms_eq_iSup_irreducible_gK | STATEMENT-READ | complete reducibility (A.6.2, A.6.3) |
| GlobalTheory.T.cuspForm_gK_isotypic_decomposition | STATEMENT-READ | uniqueness of discrete series (A.6.1) |
| GlobalTheory.GKGlobalise.gelfandKirillov_local_to_global | STATEMENT-READ | Casselman-Wallach globalisation (A.6.2) |
| GlobalTheory.DefiniteEnd.finiteDimensional_model | STATEMENT-READ | discrete series of a compact group are finite-dimensional |
| GlobalTheory.T.exists_dual_frame_span_unitary_representation | STATEMENT-READ | linear algebra (cone 9 declarations) |
| GlobalTheory.T.modelType_form_expands_along_dualFrame | STATEMENT-READ | type + uniqueness gives a matrix coefficient |
| GlobalTheory.T.exists_realCentralCharacter_definiteVertexMultiplicity | STATEMENT-READ | Schur's lemma |
| GlobalTheory.T.exists_thetaLift_realCentre_average_eigenvector | STATEMENT-READ | change of variables by central elements |
| GlobalTheory.T.centreEigen_thetaFunction_finite_sum_fockPolynomials | STATEMENT-READ | classical K-types of the oscillator representation (Kashiwara-Vergne), proved from scratch |
| GlobalTheory.sgn_fun_cusp | STATEMENT-READ | the identification G_{-V} = G_V |
| GlobalTheory.ConjWeil.weil_conjSource | STATEMENT-READ | the conjugate Weil datum satisfies the axioms |
| GlobalTheory.ThetaLiftSmoothAut.theta_lift_of_cusp_form_isSmoothAutomorphic, GlobalTheory.UpConjLift.upward_theta_lift_isSmoothAutomorphic, GlobalTheory.DnLiftAut.downward_theta_lift_isSmoothAutomorphic | PROOF-READ | application of L6 |
| GlobalTheory.CuspTypeApproxUp.cuspType_lift_approx_fockSpace, GlobalTheory.UpCuspLift.upward_theta_lift_isCuspidal, GlobalTheory.UpTypeLift.upward_theta_lift_hasKType | PROOF-READ | as L2 / L3 / L7 |
| GlobalTheory.ThLiftCusp.theta_lift_of_cusp_form_isCuspidal, GlobalTheory.ThetaLiftTypeTh.thetaLift_hasTypeAt, GlobalTheory.DnCusp.downward_theta_lift_isCuspidal_of_integrable, GlobalTheory.LiftTypeDn.downward_theta_lift_hasKType | PROOF-READ (top level) | as L2 / L3 / L7 |
| GlobalTheory.T.approximation_by_theta_lifts, GlobalTheory.T.twist_downType_lift_approx_span | PROOF-READ (top level) | as L2, from L8 and L5 |
| GlobalTheory.DefiniteLiftZfin.definite_unitary_lift_finite_adeles | PROOF-READ | application of L6 |
| GlobalTheory.RowSizes.sizes_of_sizeRows | PROOF-READ | numerical comparison |
| GlobalTheory.FlipRun.cuspStep_down_of_large_flipRun | PROOF-READ | assembly (constants 0, 0) |
| GlobalTheory.RowClaim.Test.pde_ne_q | PROOF-READ | split primes are prime to Q_S q |
| GlobalTheory.RowClaim.Test.guard | PROOF-READ | restatement of (H12) |
| ThetaProjectionIdempotent.CompanionTheory.Member.ThetaDownProjection.sum_act | PROOF-READ | linearity |
| GlobalTheory.RowReal.posOnb_of_defNode | PROOF-READ | a positive definite diagonal +-1 Gram matrix is the identity |

### EDITORS' ITEMS
- Line 7 ("extra numbered items ... for the editors to number"): dismissed: labels are numbered by LaTeX; nothing to do.
- Line 13 (fixed letters t, a, d, u): applied where still present: R10c (d) used u for elements of H_E; replaced by \mathsf u as in
  R10a (P6_S6_a). The other letters were already renamed by the referee. The new text avoids the fixed letters (exponents rho,
  sigma; ranks \mathsf n_S, \mathsf n_T).
- Line 67 and line 212 (move D1 or the grid definitions, or keep the forward reference to P6.S6.R43a, P9.S6.R01): applied: the
  forward reference was false (those results do not define grids) and is removed; the grid remains described by the paragraph
  "The grid" and the open item `res:P6.S6.R10b.Ledger` (i).


---------------------------------------------------------------------------------------------------------------------

## AUDIT REPAIR

Build `build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P6_S6_b.tex" --name P6_S6_b_g`: OK, 29 pages,
0 undefined control sequences, 0 multiply defined labels, 97 undefined references (expected cross-section references),
70 overfull boxes.

### res:P6.S6.R11

#### Lean declarations read
- Roots:
  - `GlobalTheory.RowReal.genPer_multilinear` (`GenPerMultilinear.lean:392-412`) — PROOF-READ, together with `genPer_col_add`, `genPer_col_smul`, `genPer_row_add`, `genPer_row_smul`, `genPer_xi_add`, `genPer_xi_smul`, `genPer_eta_add`, `genPer_eta_smul`, `pathLift_column_add`, `pathLift_column_smul`, `pathLift_row_add`, `liftA_datum_add`, `liftA_datum_smul`, `kerA_col_add`, `kerA_col_smul`, `kerA_right_add`, `kerA_right_smul` (PROOF-READ).
  - `GlobalTheory.GenConvProof.genPer_conv` (`InvContCast.lean:26-69`) — PROOF-READ ($C_{F0}=x_0=0$).
  - `GlobalTheory.RowReal.GenConv` and `GlobalTheory.RowReal.genPer`, `formGen` (`DefPerEqGenPer.lean:20-51`), `GlobalTheory.FunObj.pairVec` (`BplusOfEquivariant.lean:320-322`) — read in full.
  - `GlobalTheory.RowReal.genPer_move` (`GenPerMove.lean:48-121`) — PROOF-READ, together with `outer_move` (`GenPerMove.lean:18-36`), `integral_ker_move`, `integral_ker_left`, `pathLift_column_leftInvariant`, `pathLift_row_leftInvariant`, `pathLift_column_translate`, `pathLift_row_translate`, `pairVec_mul_real`, `ext_cast_mul_real`, `formGen_mul_real` (`ExtCastMulReal.lean:24-180`), `toPair_mul`, `ker_mul` (`ToPairMul.lean:14-22`), `GridData.toPair`, `GridData.Weil.ker`, `GridData.Weil.kerA` (`BasePlaceNotMemChiGridBadPlaces.lean:425-430, 535-544`), `setIntegral_fd_mul_right` (`SetIntegralFdMulRight.lean:10-36`), `measurePreserving_mul_right`, `map_mul_right_of_finE`, `kappa_fst_move`, `kappa_snd_move`, `kappaTop_apply` (`MeasurePreservingMulRight.lean:342-405`), `ptTop`, `ptGrid`, `ptTop_m` (`EqConjOfInFrame.lean:36-49`), `movedVec_theta_fockVac` (`MovedVectorDefinitePairThetaFockVacuum.lean:18-35`) — all PROOF-READ.
  - `GlobalTheory.RowReal.gen_left` (`LeftCast.lean:21-32`) — PROOF-READ ($C_{F0}=x_0=0$), together with `left_cast` (`LeftCast.lean:14-20`), `GlobalTheory.RowBplus.pairVec_left`, `pairVec_cont`, `coefPlus_cont`, `rho_cancel`, `col_right` (`BesselPeriodCorankConvergesColumn.lean:62-128`), `GlobalTheory.ThetaProjEquiv.ext_left`, `left_abs` (`LiftLowestKTypeCompatibility.lean:46-68`), `GlobalTheory.GenConvProof.invCont_cast` (`InvContCast.lean:18-25`), `GlobalTheory.DefConv.{IsInvCont, Good, step, path, all_colFam, all_rowFam, posDef_of_node, theta_fock, good_col, good_row}` (`PosDefOfNode.lean:30-118`) — all PROOF-READ; `GlobalTheory.ThetaIntegrand.ext_continuous` PROOF-READ at top level (`form_continuous` STATEMENT-READ); `GlobalTheory.ThetaIntegrand.ext_invariant`, `GlobalTheory.Chain.InnerSteps.theta_pureTensorO`, `GlobalTheory.FockTheta.ptStable`, `GlobalTheory.CocompactIntegrable.integrableOn_of_cocompact`, `GlobalTheory.DefLiftCont.continuous_integral_of_cocompact`, `GlobalTheory.definite_unitary_cocompact`, `GlobalTheory.T.unitaryEmbedding_continuous_mul_rational`, `GlobalTheory.UnitaryEmbeddingProperties.{unitaryEmbedding_mul, unitaryEmbedding_rational}` — STATEMENT-READ.

#### What was added
- Replaced all unextended shorthands $\langle\xi,\mathrm{col}(\mathfrak i)\rangle$ and $\langle\xi',\mathrm{col}(\mathfrak i)\rangle$ on $G_\A(V^{\rm top}_0)$ in the proof of `res:P6.S6.R11` with $\langle\xi,\mathrm{ext}^+\mathrm{col}(\mathfrak i)\rangle$ and $\langle\xi',\mathrm{ext}^+\mathrm{col}(\mathfrak i)\rangle$ (\cref{res:P6.S6.R08}~(b)), writing out the cancellation $\rho^+((\gamma h)^{-1})\rho^+(\gamma)=\rho^+(h^{-1})$ for rational left invariance in (iv) and the real-point identity $(h\kappa_0)_f=h_f$, $\rho^+((h\kappa_0)^{-1})=\rho^+(\kappa_0)^{-1}\rho^+(h^{-1})$ giving $\langle\xi',\mathrm{ext}^+\mathrm{col}(\mathfrak i)\rangle(h)=\langle\xi,\mathrm{ext}^+\mathrm{col}(\mathfrak i)\rangle(h\kappa_0)$ (and $F_{\eta'}(h)=F_\eta(h\kappa'_0)$) in (iii).
- Fixed the index typo $\kappa_p=\mathrm{pt}^{\rm top}_n(g)$ in (iii) by indexing the partial paths by $0\le l\le m$ with $\kappa_l=\mathrm{pt}^{\rm top}_l(g)$ and $\kappa'_l=\mathrm{pt}_l(g)$ (avoiding collision with the pair $p$ in $\omega_p$, and writing $\mathsf g$ for the dummy integration variable to avoid collision with $g\in G_c$).
- Wrote out the kernel equivariance in (iii) for both arrow kinds explicitly, including the swapped pair argument $\vartheta_{\mathrm{right}(i,m)}(\varphi)(\mathsf g\varkappa,h\varkappa')=(\omega_p(h\varkappa',\mathsf g\varkappa)\varphi)(0)=\vartheta_{\mathrm{right}(i,m)}(\omega_p(\varkappa',\varkappa)\varphi)(\mathsf g,h)$ for $p=(-V_{i+1,m},V_{i,m})$ along column $m$, as well as the propagation of rational left invariance of the partial path lifts from the vector hypothesis on $\mathbf d$ and the outer-integral identity via $\kappa_m=\iota(\kappa'_m)$.
- Made the constants $C_{F0}=x_0=0$ in (i) and (iv) explicit, converted all inline Lean pointers in the proof of `res:P6.S6.R11` from `\nolinkurl` / abbreviated names to verified full `\LeanRef{...}` declarations, and deleted the auditor's remark `rem:P6.S6.R11.ledger`.

#### What remains
- None (`rem:P6.S6.R11.ledger` deleted; the proof of `res:P6.S6.R11` is complete).

### DELEGATED TO THE FORMALIZATION

| declaration | read | why routine |
|---|---|---|
| GlobalTheory.RowBplus.pairVec_left | PROOF-READ | unfolding `pairVec` / `ext` and cancelling $\rho^+((\gamma h)^{-1})\rho^+(\gamma)=\rho^+(h^{-1})$ |
| GlobalTheory.ThetaProjEquiv.ext_left | PROOF-READ | unfolding `CoefA.ext` and cancelling $\rho_X((\gamma h)^{-1})\rho_X(\gamma)=\rho_X(h^{-1})$ |
| GlobalTheory.RowReal.left_cast | PROOF-READ | transport of left rational invariance across the definitional identification $V_{0,m}=X'$ |
| GlobalTheory.RowBplus.pairVec_cont | PROOF-READ | local constancy on cosets of $K^+$, continuity of $\rho^+$, finite-dimensionality of $W^+$ |
| GlobalTheory.ThetaIntegrand.ext_continuous | PROOF-READ (top level) | local constancy on level cosets, continuity of $\rho_X$, finite-dimensionality of $W_X$ |
| GlobalTheory.GenConvProof.invCont_cast | PROOF-READ | transport of continuity and left invariance across $V_{0,m}=X'$ |
| GlobalTheory.DefConv.posDef_of_node | PROOF-READ | vertices with zero negative signature have positive-definite Gram matrices |
| GlobalTheory.CocompactIntegrable.integrableOn_of_cocompact | STATEMENT-READ | boundedness on a compact fundamental-set cover and finite covolume |
| GlobalTheory.DefLiftCont.continuous_integral_of_cocompact | STATEMENT-READ | dominated convergence on a finite-measure fundamental domain |
| GlobalTheory.DefConv.theta_fock | PROOF-READ | moved vector of a datum with a vector is a theta function, stable under Fock polynomials |
| GlobalTheory.T.unitaryEmbedding_continuous_mul_rational | STATEMENT-READ | continuity, multiplicativity, and rationality preservation of the orthogonal-extension stabiliser embedding |
| GlobalTheory.RowReal.measurePreserving_mul_right | PROOF-READ | real points have trivial finite component and preserve a level-normalised Haar measure on a definite vertex |
| GlobalTheory.RowReal.map_mul_right_of_finE | PROOF-READ | modular character equals $1$ on elements preserving a compact open subgroup of measure $1$ |
| GlobalTheory.RowReal.setIntegral_fd_mul_right | PROOF-READ | right-invariant measure and left-invariant integrand have the same integral on $\mathcal F$ and $\mathcal F\varkappa^{-1}$ |
| GlobalTheory.RowReal.ker_mul | PROOF-READ | multiplicativity of $\omega_p$ through `toPair` in both arrow orientations |
| GlobalTheory.RowReal.pairVec_mul_real | PROOF-READ | $(h\kappa_0)_f=h_f$ and $\rho^+((h\kappa_0)^{-1})=\rho^+(\kappa_0)^{-1}\rho^+(h^{-1})$ for real points $\kappa_0$ |
| GlobalTheory.RowReal.formGen_mul_real | PROOF-READ | same real-point shift identity for `formGen` across $V_{0,m}=X'$ |
| GlobalTheory.RowReal.pathLift_column_leftInvariant | PROOF-READ | induction along the column path propagating rational left invariance |
| GlobalTheory.RowReal.pathLift_row_leftInvariant | PROOF-READ | induction along row $m$ propagating rational left invariance |
| GlobalTheory.RowReal.pathLift_column_translate | PROOF-READ | induction along the column path combining `integral_ker_move` and `ker_mul` |
| GlobalTheory.RowReal.pathLift_row_translate | PROOF-READ | induction along row $m$ combining `integral_ker_move` and `ker_mul` |
| GlobalTheory.RowReal.outer_move | PROOF-READ | right translation by $\kappa'_m$ on $\mathcal F_{V_{m,m}}$ using $\iota(h)\kappa_m=\iota(h\kappa'_m)$ |


---------------------------------------------------------------------------------------------------------------------

## CLOSURE (second closing pass, job P6_S6_b, 2026-12-02)

Read first: `reviews/closure_pass1/P6_S6_b.closure.md`, the CLOSURE and AUDIT REPAIR sections above, `reviews/audit_FA6_02.md`
(items 11-13: the R10b, Inputs and R11 corrections are in the text and kept), `reviews/audit_CL6_c.md` (L4-L9, R10c EXACT; D1
corrected, kept). Ledger remarks before: 2 (`res:P6.S6.R10b.Ledger` items (i)-(iii); `res:P6.S6.R10c.Ledger` items (a)-(e)).
After: 2 (same labels; R10b.Ledger (ii) rewritten to the archimedean input only). Build
`build_section.py ... --name P6_S6_b_close`: OK, 38 pages (was 29), 0 undefined control sequences, 0 multiply defined labels; every
undefined reference is a label of the label index except `tab:B3-recF`, a table label defined in P16_S13_b (pre-existing).

New results (all added before `res:P6.S6.R10b.Ledger`, after L9, with a notation paragraph "Lifts of listed forms are listed"
defining the lift L_W(Psi, phi) of a pair (S receiving, T sending), models (P6.S3.R01 (4)), the span M(M) of multiplicity maps
without level condition, Pol / Pol_tau, frames, finite vectors, exponents (P6.S3 notation), the oscillator operators X*p, Y*p,
the archimedean conditions (AR1), (AR2) and the oriented datum of an arrow):
`res:P6.S6.R10b.L10` (archimedean input along the arrows), `.L11` (lower lifts vanish on Fock vectors), `.L12` (lower lifts
vanish), `.L13` (lifts are cuspidal), `.L14` (lifts of listed forms factor through the intertwiner), `.L15` ((LC) holds under the
published inputs).

### Per Ledger item

R10b.Ledger
- (ii) derivation of (LC) from the published inputs (cone 12,469 declarations): kind (4), WRITTEN as L11-L15, with L10 for the
  archimedean input; L10's proof is complete except Step 1 (block rule for the prescribed parameters, which are not printed) and
  Step 2 (archimedean Rallis package for these ranks, the same package as P6.S3.R03, open in `res:P6.S3.R03.ledger`). The Ledger
  item (ii) is rewritten to exactly these two steps, with entry points and sizes.
  Lean read:
  PROOF-READ: `GlobalTheory.PairLift.liftsCuspidal_of_functoriality`, `GlobalTheory.PairLift.liftsCuspidal`,
  `GlobalTheory.PairLift.inputs_of_chosenSeries`, `GlobalTheory.LowerMembersRule.lowFock` (all 123 lines),
  `GlobalTheory.LowerMembersRule.pairing_eq_zero`, `GlobalTheory.PairLift.lowAll_of_lowFock`, `GlobalTheory.PairLift.cuspAll_of_lowAll`,
  `GlobalTheory.PairLift.LowCusp.constTerm_eq_zero`, `GlobalTheory.PairLift.RuleLift.pairLifts` (all 146 lines),
  `GlobalTheory.PairLift.RuleLift.exists_mult`, `GlobalTheory.PairLift.RuleLift.exists_factor_kFin`, `GlobalTheory.Chain.IoLift.exists_factor`,
  `GlobalTheory.Chain.IoLift.eq_zero_of_isContr`, `GlobalTheory.Chain.IoLift.mem_span_of_average`, `GlobalTheory.PairLift.RuleLift.exists_local`,
  `GlobalTheory.PairLift.RuleLift.exists_embedding_skew`, `GlobalTheory.PairLift.cuspAlong_of_pairLifts`, `GlobalTheory.PairLift.rulePar_of_pairPar`,
  `GlobalTheory.PairLift.lifts_toSource`, `GlobalTheory.PairLift.lifts_toTarget`, `GlobalTheory.NoLowPairing.no_pairing_of_noLow`;
  top level only: `GlobalTheory.TowerConstTermObj.towerConstTerm` (compatibility + constant-term computation),
  `GlobalTheory.RealPlaceTheta.exists_record_theta_all`.
  Definitions read: `GlobalTheory.PairLift.{NoLow, Rule, RulePar, ThetaPar, PairPar, Inputs, IsWeilExp, LowFock, LowAll, CuspAll, LiftsM,
  PairLifts, IsIntwF}`, `GlobalTheory.Chain.IoLift.{IsKAct, KSm, IsLocPair, LocKer, KerLe, AbsIrr, IsCuspGrow, IsContr, slice, sOp, tOp}`,
  `Formalism.MainNotions.SchurIrreducible.{ARiiiUp, ARiiiDown, ARiiiLine, ARiv, ARv, DataAR, DataARm, ArchimedeanRallisUpDownLine,
  ArchimedeanRallisFourth, ArchimedeanRallisFifth}`, `GlobalTheory.IndefiniteRowSideFullHecke.AdjointIsotropicDecomposition.{IsIsoSplit,
  isoPart, midPart, res, Compatible, ConstTermFormula, TowerConstTerm}`, `GlobalTheory.IndefiniteRowSideFullHecke.RapidDecayLift.{lift,
  LiftLaws, LiftPropsOn, LiftProps}`, `GlobalTheory.IndefiniteRowSideFullHecke.RaisingLoweringOperators.VacChar`,
  `GlobalTheory.IndefiniteRowSideFullHecke.LoweredSignatureVanishing.SigLowered`, `GlobalTheory.IndefiniteRowSideFullHecke.KTypeExtension.{ExtExists,
  GKExtension}`, `Formalism.IndefR.Mult.{IsMultMap, MultT}`, `GlobalTheory.Grid.{Node, Node.Cusp, IsFinVec}`, `GlobalTheory.SignedHC.GridData.{parD,
  parPi, parX}` (and the file `NodeYPredEqChainVertexAtRowZeroLast.lean` lines 1-440: GridPre, IsSpaces, IsChars, IsArrows, IsMeas, IsData).
  STATEMENT-READ: `GlobalTheory.T.twisted_thetaLift_cuspidal`, the four wrappers `GlobalTheory.T.lowerTowerLifts_vanish_on_fock`,
  `...lowerTowerLiftsVanish_of_vanish_on_fock`, `...thetaLifts_cuspidal_of_lower_tower_lifts_vanish`, `...pairThetaLift_factors_through_intertwiner`,
  `GlobalTheory.T.exists_lowerWittTower_isotropicSplitEmbedding`, `GlobalTheory.T.exists_weilDatum_of_splittingCharacters`,
  `GlobalTheory.T.no_invariant_pairing_smaller_fock_discreteSeries`, `GlobalTheory.T.exists_real_discreteSeries_data_theta_properties`,
  `GlobalTheory.T.exists_provA_discreteSeries_archimedeanRallis`, `GlobalTheory.T.thetaPairAnalyticHypotheses_of_discreteSeries`,
  `GlobalTheory.T.constantTermLift_isotropicSubspace`, `GlobalTheory.Chain.IoLift.FockOrbit.fock_orbit_coefFam`, `GlobalTheory.LowerMembers.frame_fock_orbit`,
  `GlobalTheory.PairLift.LowAllPf.liftInt_zero_of_approx`, `GlobalTheory.T.contragredientThetaParams_addBlockArrow`,
  `GlobalTheory.T.contragredientThetaParams_columnArrows`, `GlobalTheory.PairLift.exp_chi`, `GlobalTheory.PairLift.exp_mu`.
  Sizes (reachcount): liftsCuspidal_of_functoriality 12,469; pairLifts 3,353; lowFock 1,964; cuspAll_of_lowAll 4,578;
  towerConstTerm 6,484 (242 dominated); exists_real_discreteSeries_data_theta_properties 2,634; exists_local 777;
  contragredientThetaParams_addBlockArrow 486; gkMapCuspForms_extends_to_smoothVectors 1,774.
- (i) the grid: kind (5), unchanged (the definition of GridPre / GridPre.Is was re-read; writing it would need Node.Is, ArrS.Is, ArrT.Is,
  MeasDat.Is, HermitianOrthogonalExtensionData.Is, IsCosetVec and the GridData parameters; not done in this run). The text now also
  cites it from L10 Step 1.
- (iii) grids realising a choice and transfer statements: kind (5), unchanged.

R10c.Ledger (a)-(e): kind (5), unchanged. Their objects (flat integrability, classes, expansions, vectors of a grid choice; v_K;
matched pairs and big/small kernels; j_X, theta_down, e_0 and the chain relations of the real datum) are still defined in P6_S6_a only by
the names of their formal definitions (`rem:P6.S6.R08.ledger`, `rem:P6.S6.R10a.ledger`, both still present); the Lean proofs read at top
level (`thDn_act`: chain relations `rel_dnFrom`, `rel_ioX` of `GlobalTheory.Hk3.Core`; `heckeProjector_idempotent_compositeLift`:
`thDn_eq`, `idem_ind`, `e_Th`, `heckeProjector_fixes_heckeEigenVector`) argue about those undefined structures. The one sentence of
R10c (d) that cited Ledger (ii) for (LC) now cites L15.

### Text changes outside the new lemmas
- Grid paragraph: "(LC) ... derived from the published inputs (Ledger (ii))" -> "(LC) holds under the published inputs (L15, whose
  archimedean input L10 is recorded in Ledger (ii))".
- Ledger remark R10b: first sentence now "(L1 to L15)"; item (ii) rewritten (see above).
- Inputs remark: "L4 to L9" -> "L4 to L15"; the inputs entering through the Ledger are named.
- Proof of R10b (a), (X) arrows: "By (LC), which holds by L15".
- AssemblyLedger remark: (LC) now proved (L15), the open input named is L10's archimedean package.
- Proof of R10c (d): "(LC) ... it holds by L15".

### Statement audit notes (for the auditor)
- L10 = `exists_local` (KFin <= smooth, IsKAct, AbsIrr, LocKer) + `pairing_eq_zero` (no invariant pairing for lower V'') for parameters
  with `RulePar`, which `rulePar_of_pairPar` gives from `PairPar`, which the four `contragredientThetaParams_*` give for the grid parameters
  (transported by flip/dualPar as in `cuspAlong_of_pairLifts`); exponents from `hasInfExp_att`, `exp_chi`, `exp_mu`, `exp_eta`. (AR1) =
  hypothesis/conclusion of `pairing_eq_zero` (b : LPol x kFin -> C, invariance b(tOp Y P) y + b P (a' Y y) = 0, tOp = locT + aS tr Y, any
  frame of V'' with SigLowered signature at tau); (AR2) = `IsKAct` (smoothness, derivative), `AbsIrr` (no proper invariant subspace AND
  commutant scalar), `LocKer` (IsLocPair = skew for S via sOp, invariance for T via tOp; KerLe).
- L11 = `LowFock` with `RulePar` replaced by its consequences used in the proof ((AR1) at the place tau_0 and KFin <= smooth at every tau):
  a correctly proved stronger form; S'' = V' with `SigLowered` (signature lowered at every tau), Weil datum with exponents (IsWeilExp),
  Haar + fundamental domain, F in MultT theta M' {} 1, v in SmT, frame A of V', IsVacF f0; conclusion liftInt = 0 for every P.
- L12 = `LowAll` (same hypotheses, any IsThetaFunO f').
- L13 = `CuspAll`, stronger form: no model of S needed (only its signature) and (AR1)+smoothness instead of RulePar; Weil datum with
  splitting characters chi_S, chi_T of the given exponents; conclusion IsCuspFun of the lift for every theta function.
- L14 = `PairLifts` with RulePar replaced by (AR1), (AR2) (stronger form); IsVacVec f0 (non-zero finite vector), IsItW It (= the It of a
  step, P6.S3.R01 (11): ne, bdd, eqK, eqg, invK, invg), Haar + fundamental domain, any IsVacF f; conclusion LiftsM.
- L15 = `twisted_thetaLift_cuspidal`: ThetaLocalInputs -> LiftsCuspidal, LiftsCuspidal = for all D with Sizes, R with RowBase, G with G.Is,
  CuspAlong G; (LC) as printed in the grid paragraph.

### DELEGATED TO THE FORMALIZATION (new pointers of this pass)

| declaration | read | why routine |
|---|---|---|
| GlobalTheory.VacuumCharacter.vacChar, GlobalTheory.LieScalar.lieFockAll, GlobalTheory.CompactFockAction.compactFockAll | STATEMENT-READ (VacChar definition read) | classical oscillator formulas of the Fock model (Kashiwara-Vergne), proved from scratch in the formalization (kind (2) pointer) |
| GlobalTheory.T.exists_negatedSpace_discreteSeriesModelTransport, GlobalTheory.PairLift.exists_conj_neg, GlobalTheory.T.discrete_series_model_conjugate_transfer, GlobalTheory.T.exists_conj_weilDatum_exchangedPair | STATEMENT-READ (by use in cuspAlong_of_pairLifts / lifts_toTarget) | transport of models and Weil data under negation of the form, complex conjugation and exchange of the pair |
| GlobalTheory.PairLift.hasInfExp_att, GlobalTheory.PairLift.exp_chi, GlobalTheory.PairLift.exp_mu, GlobalTheory.PairLift.exp_eta | STATEMENT-READ | exponents of the splitting characters read off the grid / row-base axioms |
| GlobalTheory.CoverModel.modelsAreCoverSeries_all | STATEMENT-READ (by use) | identification of the models with the discrete series through the frames (A.6.1) |
| GlobalTheory.KFinIrr.absIrr_kFin | STATEMENT-READ | irreducibility and Schur for discrete series HC modules (A.6.2) |
| GlobalTheory.LowerMembersRule.pairing_eq_zero, GlobalTheory.T.no_invariant_pairing_smaller_fock_discreteSeries, GlobalTheory.NoInvPairing.eq_zero_of_noIntw' | PROOF-READ (first two), STATEMENT-READ (third) | Step 3 (AR1) of L10: transport of an invariant form to an intertwiner (sketched in the text) |
| GlobalTheory.Chain.IoLift.UImg.unitaryImage, GlobalTheory.Chain.IoLift.CoverKernel.coverKer_of_down, GlobalTheory.Chain.IoLift.KerTransfer.locKer_of_coverKer, GlobalTheory.PairLift.RuleLift.exists_local | STATEMENT-READ (+ exists_local PROOF-READ) | Step 3 (AR2) of L10 (sketched in the text) |
| GlobalTheory.Chain.LiftReg.liftProps_obj | STATEMENT-READ (LiftLaws fields read) | differentiation under the integral sign, integrability, equivariance of lifts (from L4, L6 and rapid decay) |
| GlobalTheory.MultGelf.rder_apply | STATEMENT-READ | right derivative of a multiplicity map = map at the derived vector (equivariance) |
| GlobalTheory.LowerMembers.frame_fock_orbit | STATEMENT-READ | compact group acts on Fock vectors of bounded degree through continuous matrix coefficients |
| GlobalTheory.Chain.IoLift.AvgLift.liftInt_eq_sum_average, GlobalTheory.Chain.IoLift.kMean_mem_kFin_of_coefFam, GlobalTheory.Chain.IoLift.mem_span_of_average, GlobalTheory.Chain.IoLift.it_eq_sum_kMean | STATEMENT-READ (mem_span_of_average PROOF-READ) | averaging over a compact group, Fubini, K-finiteness of averages |
| GlobalTheory.Chain.IoLift.span_multi | STATEMENT-READ (by use) | products of polynomials at the places span Pol |
| GlobalTheory.PairLift.LowAllPf.liftInt_zero_of_approx | STATEMENT-READ | continuity of the lift in the Sobolev norm (kernel bound L4) |
| GlobalTheory.T.exists_lowerWittTower_isotropicSplitEmbedding | STATEMENT-READ | Witt decomposition |
| GlobalTheory.T.exists_weilDatum_of_splittingCharacters, GlobalTheory.Mem.EtaTilde.exists_etaTilde | STATEMENT-READ | existence of Weil data with given splitting characters (A.5.1) |
| GlobalTheory.T.constantTermLift_isotropicSubspace, GlobalTheory.TowerConstTermObj.towerConstTerm | STATEMENT-READ (towerConstTerm top level) | classical Rallis tower property, proved from scratch (kind (2) pointer; Appendix A request) |
| GlobalTheory.PairLift.LowCusp.constTerm_eq_zero | PROOF-READ | linearity of the constant-term formula over listed forms |
| GlobalTheory.FockInj.ptOf_injective, GlobalTheory.PairLift.RuleLift.compact_transfer | STATEMENT-READ | injectivity of p -> fock(w0,p); transfer of the compact action between vacua |
| GlobalTheory.PairLift.RuleLift.exists_embedding_skew | PROOF-READ | Petersson L^2 embedding; skew-adjointness by integration by parts |
| GlobalTheory.Chain.IoLift.exists_factor, GlobalTheory.Chain.IoLift.eq_zero_of_isContr, GlobalTheory.Chain.IoLift.Factor.factor, GlobalTheory.Chain.IoLift.Scal.scalar_of_comm, GlobalTheory.PairLift.RuleLift.exists_factor_kFin | PROOF-READ (exists_factor, eq_zero_of_isContr, exists_factor_kFin), STATEMENT-READ (factor, scalar_of_comm) | multilinear algebra of Step 5 of L14 (the argument is written in the text; pointers for the bookkeeping) |
| GlobalTheory.T.gkMapCuspForms_extends_to_smoothVectors, GlobalTheory.PairLift.RuleLift.exists_mult | STATEMENT-READ (ExtExists read), PROOF-READ (exists_mult) | Casselman-Wallach extension (A.6.2) |
| GlobalTheory.T.realThetaIntertwiner_adjoint_isRealThetaIntertwiner | STATEMENT-READ (by use) | the adjoint intertwiner of (up) has the intertwiner properties |
| GlobalTheory.PairLift.lifts_toSource, GlobalTheory.PairLift.lifts_toTarget, GlobalTheory.PairLift.cuspAlong_of_pairLifts | PROOF-READ | transport of L14 to the five kinds of arrows |
| GlobalTheory.T.twisted_thetaLift_cuspidal | STATEMENT-READ | the published inputs contain A.6.1-A.6.3 |

### APPENDIX A REQUESTS (this pass)
1. Rallis's tower property (constant terms of theta lifts along the Witt tower), as used in L13 (3). See the closure report.
2. Oscillator formulas of the Fock model (action of the two Lie algebras and of the maximal compact subgroups on polynomial Fock
   vectors), as used in the paragraph "Oscillator operators". See the closure report.

### EDITORS' ITEMS (this pass)
No new lines addressed to the editors in this file beyond those applied or dismissed by the first closing pass (EDITORS' ITEMS above);
nothing further to apply.


## EDITORIAL, 2 DEC 2026

Job ED6_b (editorial pass; brief `build/scratch_appx/edit_for/P6_S6_b.md`).

### Appendix A citations

- `res:A.5.17`: (a) (Hermite density in S(R^d)) cited in the proof of `res:P6.S6.R10b.L5` for the classical density of the Hermite functions (Folland reference shortened to the name). (b) is not cited as the statement of L5: L5 is formulated with frames A, B and the span P_U of fock(w,p) over Fock vacua w of level U (Lean `GlobalTheory.ChainFr.FockDense`, `fockSpan`), (b) with Cartan involutions and polynomial Fock vectors of level U (Lean `thetaFun_approx_by_fockVectors_of_cartanInvolutions`, `IsFockVec`); the entry does not say that such a vector is a sum of fock(w,p) with w of level U, nor how the vacuum condition of frames matches that of Cartan involutions.
- `res:A.5.19`: cited in the proof of `res:P6.S6.R10b.L1`, input (a) (the bound of L4 as a quantitative form of the entry; L1 is the one-variable integrability statement).
- `res:A.5.21`: (a) cited in the paragraph "Oscillator operators" (Kashiwara--Vergne reference shortened), in Steps 1 and 2 of the proof of `res:P6.S6.R10b.L11` and in Step 2 of the proof of `res:P6.S6.R10b.L14`; (b) cited in the proof of `res:P6.S6.R10b.L9` (b). `res:P6.S6.R10b.L10` uses the oscillator operators only through (AR1), (AR2): no citation there.
- `res:A.5.24`: cited in the proof of `res:P6.S6.R10b.L6` (b) for the equality of the subalgebras generated by the Gelfand invariants (n = n_T, m = n_S, d = partial); the matrices and the canonical commutation relations are those of the entry.
- `res:A.5.31`: (a) cited in step (3) of the proof of `res:P6.S6.R10b.L13` (Compositio reference shortened to the name); the entry also cited in the paragraph "Lifts of listed forms are listed".

### Requests applied

- P6_S9_c (pass 1), P13_S5_b (passes 1, 2): `res:P6.S6.R10c` (d) stated for base choices (choices satisfying every condition of admissibility except possibly the real condition). Lean read: `GlobalTheory.RowEx.LinB` (`BigR fun R sc => forall ch, ch.sc = sc -> ch.IsBase -> forall a u, ConvK ch a u`), `GlobalTheory.RowEx.BigR`, `GlobalTheory.RowEx.twisted_linear_bound` (from ThetaLocalInputs and LiftsCuspidal; PROOF-READ), `GlobalTheory.T.twisted_base_change_lift_exists` (STATEMENT-READ: takes `ch.IsBase`), `GlobalTheory.RowTest.Choice.IsBase`, `Choice.Is` (PROOF-READ), `GlobalTheory.RowClaim.LinK`, `RowClaim.Big` (PROOF-READ). The printed proof uses only base conditions (row volume, (H1), (H5)); names added to the \Lean line and a pointer in the proof.
- P6_S9_c (pass 2): the bottom clause of the field condition printed in its formal form. Lean read: `GlobalTheory.RowTest.NumbersIn` (clause `bottom`), `BottomIn`, `SumsIn`, `IsBottomTri` (MemHalfCosetSelf.lean 203-262, PROOF-READ).
- P6_S7_b (pass 1): matched pairs pointed to (N12) preceding `res:P6.S7.R13.L1` in the statement and proof of `res:P6.S6.R10c` (c) and in its Ledger; the Ledger's opening sentence updated (classes, expansions, vectors, v_K, j_X, e_0 now defined in R08.D1, R10a.D1, R10a; kernels in (N8) of the section of P6.S7.R01; flat integrability and theta_down still named only).
- P6_S9_b (pass 2), pointer only: Step 1 of the proof of `res:P6.S6.R10b.L10` now names the relation as a paired step with exponents (c_S, c_T) of `res:P6.S9.R06.L15`. Lean read: `GlobalTheory.PairLift.PairPar`, `RulePar` (PROOF-READ), `contragredientThetaParams_{addBlockArrow, removeBlockArrow, columnArrows, lastRowArrows}` (STATEMENT-READ: conclusions are PairPar), `PairLift.RuleLift.exists_local`, `PairLift.rulePar_of_pairPar` (STATEMENT-READ). A numbered statement for arbitrary pairs in the block relation is left to a writer.

### Correction not requested

- `res:P6.S6.R10c` (c) and step (1) of its proof: the big kernel is integrable on F_{V_{i+1,j+1}} (it is a function on U(V_{i+1,j+1})), the translate of the small kernel on F_{V_{i,j}}; the text had F_{V_{i,j}} for both. Lean read: `GlobalTheory.FunObj.IsSquareConst`, `SquareConv`, `kerBig` (ExistsNotRelZero.lean 30-33, 209-216; PROOF-READ).

### Changed results

- `res:P6.S6.R10c`: (d) stated for base choices; (c) domains of integrability corrected and matched pairs pointed to (N12); the field condition (hypothesis of (b)) prints the bottom clause.

### Build

- `python build_section.py sections/P6_S6_b.tex --name P6_S6_b_ed2`: OK, 39 pages, 0 undefined control sequences, 0 multiply defined labels; 55 distinct undefined references, all defined in other section files (checked by script); 110 overfull boxes, as in P6_S6_b_close (one reflow overfull removed by an \allowbreak in R10c (d)).


## CLOSURE (PASS 3)

Pass 3 closing pass (2026-12-06). Both remaining Ledger remarks (`res:P6.S6.R10b.Ledger`, items (i)--(iii); `res:P6.S6.R10c.Ledger`, items (a)--(e)) are completely resolved (ledger remarks before: 2; after: 0). Because `res:P6.S6.R10b.Ledger` is referenced by `P6_S7_b.tex` (line 97) and `P6_S9_b.tex`, its label is retained on a one-sentence non-Ledger `[Note]` remark pointing to the newly proved results; `res:P6.S6.R10c.Ledger` has no cross-file references and has been removed. Twelve numbered results were added: `res:P6.S6.R10b.D2`, `res:P6.S6.R10b.L16`--`L19`, and `res:P6.S6.R10c.L1`--`L7` (+17 pages: 39 -> 56 pages).

### Resolution by Ledger item

1. **`res:P6.S6.R10b.Ledger` (i) — The grid (`GridPre`, `GridPre.Is`)** — kind (4) [REAL ARGUMENT / FULL DEFINITION].
   - Lean read: `GlobalTheory.Grid.GridPre`, `GridPre.Is`, `GridSp`, `PlaceDat`, `PlaceDat.Is`, `PlaceDat.IsGridPlaceAuxiliaryHeckeCharacter`, `GapCond`, `gap`, `cen`, `rkV`, `rkP`, `rkX`, `parV`, `parP`, `parXp` (`NodeYPredEqChainVertexAtRowZeroLast.lean` lines 1--400, PROOF-READ); `GlobalTheory.Grid.Node`, `Node.Is`, `Node.princ`, `Node.MeasDat.Is`, `ArrS`, `ArrS.Is`, `ArrT`, `ArrT.Is`, `ArrT.IsAdj`, `HermitianOrthogonalExtensionData`, `HermitianOrthogonalExtensionData.Is`, `antiDiagonalSignGramMatrix`, `staircaseExtensionIdeal`, `IsCosetVec` (`HermitianOrthogonalExtensionData.lean` lines 174--470, PROOF-READ); `GlobalTheory.SignedHC.GridData.ofHCParam`, `mid`, `parD`, `parPi`, `parX`, `flip`, `shift` (`StrictInterlaceIffDescEnum.lean` lines 30--35, 755--825, 961--1005, PROOF-READ); `Formalism.BasicNotions.TH.TPar.block`, `Formalism.IndefR.Mult.dualPar`, `Formalism.IndefR.Links.IsMeasDef` (PROOF-READ).
   - Action: Added `res:P6.S6.R10b.D2` unfolding every field of `GridPre` and `GridPre.Is` (with 1-indexed `v_1,...,v_{k-1}` matching `extend 2 P.v` in `ofHCParam` and explicit truncated subtraction `(a-b)_+ = max(a-b,0)`). Updated the following paragraph to "Arrow conventions and property (LC)" and removed the "not reproduced" caveat.

2. **`res:P6.S6.R10b.Ledger` (ii) — Steps 1 and 2 of `res:P6.S6.R10b.L10`** — kind (4) [REAL ARGUMENT].
   - Lean read: `GlobalTheory.T.contragredientThetaParams_addBlockArrow`, `_removeBlockArrow`, `_columnArrows`, `_lastRowArrows`, `GlobalTheory.PairLift.att` (STATEMENT-READ / PROOF-READ); `GlobalTheory.PairLift.FromSigned.thetaPar_partner`, `GlobalTheory.GridParD.pairPar_X`, `GlobalTheory.RemoveBlock.removeBlock_pairPar`, `GlobalTheory.ParPairArrows.parPi_pairPar`, `GlobalTheory.TopPair.pairPar_top` (PROOF-READ / STATEMENT-READ); `GlobalTheory.RealPlaceTheta.exists_record_theta_all`, `Formalism.MainNotions.SchurIrreducible.ArchimedeanRallisFourth`, `GlobalTheory.TowerDrop.archimedeanRallisFourth_of_discreteSeriesBlattner`, `GlobalTheory.LowerTower.tensNo_first`, `GlobalTheory.T.lowestType_not_jointShape_smaller_pairs`, `GlobalTheory.PairLift.RulePar`, `GlobalTheory.PairLift.rulePar_of_pairPar`, `GlobalTheory.SwapRule.swap_rule`, `GlobalTheory.T.realThetaRule_exchange_pair_members` (PROOF-READ / STATEMENT-READ).
   - Action: Added `res:P6.S6.R10b.L16` (signed-list partner criterion and block relation along all four arrow families) and `res:P6.S6.R10b.L17` (archimedean Rallis package including fourth property on the receiving side from `res:P6.S3.R03.L2`, `res:P6.S3.R03.L3`, `res:A.5.22`(d), plus factor exchange for reversed branches of `PairPar`). Updated Steps 1 and 2 of `res:P6.S6.R10b.L10` to cite `L16` and `L17`.

3. **`res:P6.S6.R10b.Ledger` (iii) — Grids realising a choice and transfer statements** — kind (4) [REAL ARGUMENT].
   - Lean read: `GlobalTheory.GridJoin.exists_gridPre`, `Match`, `SpMatch`, `ArrAgree`, `NodeAgree`, `NodeMatch`, `exists_gridPre_of_sizes`, `exists_sameWeil`, `exists_weil_ordered`, `exists_gridPre_agree`, `exists_gridPre_spaces`, `exists_arrows`, `exists_isMeas`, `ColIt.exists_col_intertwiner`, `GlobalTheory.Chain.RealIt.exists_locIt`, `GlobalTheory.T.exists_nonzero_real_intertwiner_grid_arrow`, `GlobalTheory.T.gridRowArrow_exists_common_realIntertwiner`, `GlobalTheory.T.exists_downArrow_realIntertwiner_with_adjoint`, `GlobalTheory.T.realIntertwiner_adjoint_smoothValues` (PROOF-READ / STATEMENT-READ); `GlobalTheory.RightArrowCusp.lift_right_of_smooth`, `thetaKO_eq_kerA`, `isCuspOfType_iff_isCuspListed`, `GlobalTheory.T.isThetaFunction_fock_vector_rightward_arrow`, `GlobalTheory.T.isTypeAt_dualPar_iff_star_isTypeAt`, `GlobalTheory.T.exists_const_setIntegral_haar_fundamentalDomains_unitary`, `GlobalTheory.FlipRun.ga_eq_of_match`, `GlobalTheory.T.thetaKernel_downward_testGrid_eq_sender_grid`, `GlobalTheory.T.isCuspTyped_testGrid_iff_sender_grid_conj`, `GlobalTheory.T.testGrid_measure_domain_downward_eq_sender`, `GlobalTheory.IndefiniteRowSideFullHecke.CuspAlongSmoothLifts.LiftsSmooth` (PROOF-READ / STATEMENT-READ).
   - Action: Added `res:P6.S6.R10b.L18` and `res:P6.S6.R10b.L19`; updated `res:P6.S6.R10b` proof (b), `res:P6.S6.R10b.Inputs`, and `res:P6.S6.R10b.AssemblyLedger`; converted `res:P6.S6.R10b.Ledger` to a 1-sentence `[Note]` remark retaining its label.

4. **`res:P6.S6.R10c.Ledger` (a) — Eleven `SumOK` conditions** — kind (4) [REAL ARGUMENT] (using `res:P6.S7.R15.L5` from Pass 2).
   - Lean read: `GlobalTheory.FunObj.GridChoice.sumOK_classes`, `sumOK_flat_fin_ex`, `sumOK_ex`, `GlobalTheory.T.gridKernelPairing_independent_of_expansion`, `GlobalTheory.FunObj.sumOK_vec_indep`, `GlobalTheory.FunObj.flatIntegrable_aaVac_of_conductor`, `GlobalTheory.FunObj.ClassFin.finite_finCl_and_gamOrd`, `GlobalTheory.FunObj.wtOK_of_defPair`, `GlobalTheory.KerWt.jet_in_vv_of_weight`, `GlobalTheory.WtInterlaceC.weights_top_grid`, `GlobalTheory.FunObj.readOK`, `GlobalTheory.ValCmp.exists_cofRel_dualWeyl`, `GlobalTheory.FunObj.Normal.hasVec_of_defPair`, `GlobalTheory.PlaceModelSum.placeModelExistsSum`, `GlobalTheory.T.isIdemSum_places_unique`, `GlobalTheory.FunObj.hasCompactSupport_flatIntegrand`, `GlobalTheory.FunObj.flatIntegrable_of_isTensor`, `GlobalTheory.FunObj.FiniteSupport.finite_unfSupport`, `GlobalTheory.FunObj.GridChoice.exists_isCosExpansion`, `GlobalTheory.FunObj.FlatDep.flatTensor_dep_and_per`, `GlobalTheory.FunObj.FlatSupp.flatTensor_support`, `GlobalTheory.FunObj.FlatLast.flatTensor_lastRow_bounded`, `GlobalTheory.FunObj.hasCompactSupport_aaVac`, `GlobalTheory.FunObj.flatIntegrable_aaVac` (PROOF-READ / STATEMENT-READ).
   - Action: Added `res:P6.S6.R10c.L1` and `res:P6.S6.R10c.L2`; updated proof of `res:P6.S6.R10c` (a).

5. **`res:P6.S6.R10c.Ledger` (b) — Rationality of $v_K$** — kind (4) [REAL ARGUMENT] (using `res:P6.S7.R19.L1` from Pass 2).
   - Lean read: `GlobalTheory.RowTest.SumRat.vK_mem`, `sAA_mem`, `GlobalTheory.RowTest.Choice.FieldOK`, `Choice.FieldIn`, `GlobalTheory.RowTest.exists_cosetExpansion_expDepth`, `GlobalTheory.T.unfoldedFlipTensor_values_mem_coeffField`, `GlobalTheory.TflipField.flips_mem`, `phiA_mem`, `GlobalTheory.MovedField.moved_mem`, `GlobalTheory.LCIntegralField.integral_vars_mem_range`, `GlobalTheory.FormCoef.coeff_formC_mem`, `GlobalTheory.T.rationalForm_coordinates_coeff_mem_coefficientField`, `GlobalTheory.RowFun.coeff_funOf_mem_range`, `GlobalTheory.RowTest.ColField.colMap_coeff_mem`, `GlobalTheory.RowRat.rowMap_coeff_mem`, `GlobalTheory.T.topRow_normalisedKernelChain_preserves_coeffs`, `GlobalTheory.T.lastColumn_normalizedKernelChain_coeffField`, `GlobalTheory.BrRat.brPair_mem_range`, `GlobalTheory.T.branchingPairing_mem_coefficientField` (PROOF-READ / STATEMENT-READ).
   - Action: Added `res:P6.S6.R10c.L3`; updated proof of `res:P6.S6.R10c` (b).

6. **`res:P6.S6.R10c.Ledger` (c) — Square integrability, integrable translates, and non-vanishing of the big integral** — kind (4) [REAL ARGUMENT] (using `res:P6.S7.R13.L6` and `res:P6.S7.R13.L8` from Pass 2).
   - Lean read: `GlobalTheory.T.square_convolution_estimate`, `GlobalTheory.T.exists_integrable_translates_small_convolution`, `GlobalTheory.SquareConv.square_convolution_large_bound`, `standing`, `GlobalTheory.FunObj.routeBig_kerBig_integrableOn`, `GlobalTheory.T.squareThetaTriple_exists_signature_rank_add_lt`, `GlobalTheory.SmallConv.small_convolution_exists_integrable_translates`, `standing`, `GlobalTheory.T.dominant_term_ne_zero`, `GlobalTheory.BigNZ.large_term_nonzero`, `exists_integral_ne_zero`, `standing`, `Tied.squareTriple_tied`, `exists_I_ne_zero`, `exists_I_ne_zero_at`, `exists_I_ne_zero_kind`, `GlobalTheory.SquareFlipReach.flip_reach`, `GlobalTheory.MixCompare.mixed_compare`, `GlobalTheory.PureMatch.pure_match`, `exists_depth_bigP_eq_smallP`, `GlobalTheory.FunObj.LocTensor.local_tensors`, `GlobalTheory.BigDat.exists_gauss_datum`, `GlobalTheory.BigNZ.DatReal.datum_real`, `GlobalTheory.BigKernel.kerBig_eq_theta` (PROOF-READ / STATEMENT-READ).
   - Action: Added `res:P6.S6.R10c.L4` and `res:P6.S6.R10c.L5`; updated proof of `res:P6.S6.R10c` (c).

7. **`res:P6.S6.R10c.Ledger` (d) — Row-0 matching grid, lift transport, and column Bessel convergence** — kind (4) [REAL ARGUMENT].
   - Lean read: `GlobalTheory.T.twist_row_lift_exists`, `GlobalTheory.RowLift.RowMatchS`, `exists_row_lift_matching`, `start_mem`, `transport_stepS`, `row_induction`, `isAutFun_transportS`, `GlobalTheory.ColMeas.measCol_of_choice`, `GlobalTheory.RowKer.kernel_row`, `GlobalTheory.T.isFiniteDatum_of_homLatticeCoset_selfDual`, `GlobalTheory.T.besselPeriodCorank_converges_column`, `GlobalTheory.RowBplus.bplusConv_col`, `integrable_of_haar`, `GlobalTheory.Per.Inhab.bes_inv` (PROOF-READ / STATEMENT-READ).
   - Action: Added `res:P6.S6.R10c.L6`; updated proof of `res:P6.S6.R10c` (d).

8. **`res:P6.S6.R10c.Ledger` (e) — Equivariance of `thDn` and idempotence of `e_0`** — kind (4) [REAL ARGUMENT].
   - Lean read: `ThetaProjectionIdempotent.CompanionTheory.Member.ThetaDownProjection.thDn_act`, `heckeProjector_idempotent_compositeLift`, `GlobalTheory.FormAction.act_eq_translate`, `GlobalTheory.ChainEquiv.rel_ioX`, `rel_dnFrom`, `step`, `GlobalTheory.StepVecLaw.step_law`, `GlobalTheory.StepLaw.last_step_law`, `GlobalTheory.FiniteFock.om_pureTensorO_of_finite`, `GlobalTheory.thetaLift_translate_of_kernel_fixed`, `GlobalTheory.MultFinite.schurMult` (PROOF-READ / STATEMENT-READ).
   - Action: Added `res:P6.S6.R10c.L7`; updated proof of `res:P6.S6.R10c` (e); deleted `res:P6.S6.R10c.Ledger`.

### Statement-audit check for newly added results

Every first Lean root was checked against `decls.sqlite`, unfolded field-by-field, and verified for exact hypotheses, quantifiers, ranges, 1-indexed vs 0-indexed shift (`extend 2 P.v` -> $v_1,\dots,v_{k-1}$; `-(D.hc tau).e <j, hj>` -> $-e_{j+1}(\tau)$), and totality conventions (truncated subtraction `(a-b)_+ = max(a-b,0)`, Bochner integral $= 0$ for non-integrable integrands):
- `res:P6.S6.R10b.D2` (`GlobalTheory.Grid.GridPre`): all fields of `PlaceDat`, `Node`, `ArrS`, `ArrT`, `HermitianOrthogonalExtensionData`, `GridSp`, `GridPre`, and all five packages of `GridPre.Is`.
- `res:P6.S6.R10b.L16` (`GlobalTheory.T.contragredientThetaParams_addBlockArrow` + 3 sibling arrow theorems): exact `(Sz)` hypothesis and paired-step conclusions.
- `res:P6.S6.R10b.L17` (`GlobalTheory.RealPlaceTheta.exists_record_theta_all` + `rulePar_of_pairPar`): exact `DiscreteSeriesCover`, `HarishChandraModules` hypotheses, all clauses of `ArchimedeanRallisFourth` and `RulePar`.
- `res:P6.S6.R10b.L18` (`GlobalTheory.GridJoin.exists_gridPre`): exact 8 hypotheses (`DiscreteSeriesUpqExists`, `DiscreteSeriesCover`, `HarishChandraModules`, `HostHyp`, `SizeRows`, `Core`, `sc.cGap = 1`, `W.Over R`) and full `Match` (`SpMatch` + `ArrAgree`).
- `res:P6.S6.R10b.L19` (`GlobalTheory.RightArrowCusp.lift_right_of_smooth` + 4 downward transfer theorems): exact hypotheses per part (no `HidaSetting` needed in (a); `HidaSetting` + `cGap = 1` in (b)).
- `res:P6.S6.R10c.L1` (`GlobalTheory.FunObj.GridChoice.sumOK_classes` + `gridKernelPairing_independent_of_expansion`): `L.Is mu_0` for (a)--(d), plus `mu in U` for (e).
- `res:P6.S6.R10c.L2` (`GlobalTheory.FunObj.GridChoice.sumOK_flat_fin_ex`, `sumOK_ex`, `flatIntegrable_aaVac_of_conductor`): exact coprimality/guard hypotheses for (a)--(c), conductor hypothesis for (d).
- `res:P6.S6.R10c.L3` (`GlobalTheory.RowTest.SumRat.vK_mem`): exact `HidaSetting`, `ch.Is`, `ch.AtScale`, `ch.FieldOK`, `SumOK` hypotheses.
- `res:P6.S6.R10c.L4` (`GlobalTheory.T.square_convolution_estimate`, `exists_integrable_translates_small_convolution`): exact 5 hypotheses (no row local matching needed).
- `res:P6.S6.R10c.L5` (`GlobalTheory.T.dominant_term_ne_zero`): exact 6 hypotheses and conclusion.
- `res:P6.S6.R10c.L6` (`GlobalTheory.T.twist_row_lift_exists` + `RowLift.*` + `besselPeriodCorank_converges_column`): exact base-choice, core, and row-volume hypotheses per part.
- `res:P6.S6.R10c.L7` (`ThetaProjectionIdempotent.CompanionTheory.Member.ThetaDownProjection.thDn_act` + `heckeProjector_idempotent_compositeLift`): `Core` + `CuspRapidDecay` for (a), `Core` only for (b).

### DELEGATED TO THE FORMALIZATION (new pointers of Pass 3)

| declaration | read | why routine |
|---|---|---|
| GlobalTheory.PairLift.FromSigned.thetaPar_partner, GlobalTheory.GridParD.pairPar_X, GlobalTheory.RemoveBlock.removeBlock_pairPar, GlobalTheory.ParPairArrows.parPi_pairPar, GlobalTheory.TopPair.pairPar_top | PROOF-READ / STATEMENT-READ | signed-list partitioning and inequality bookkeeping for the four block-rule arrow families (argument written in `L16`) |
| GlobalTheory.LowerTower.tensNo_first, GlobalTheory.T.lowestType_not_jointShape_smaller_pairs, GlobalTheory.TowerDrop.archimedeanRallisFourth_of_discreteSeriesBlattner, GlobalTheory.SwapRule.swap_rule, GlobalTheory.T.realThetaRule_exchange_pair_members, GlobalTheory.PairLift.rulePar_of_pairPar | PROOF-READ / STATEMENT-READ | projection onto lowest K-type, rank comparison, and transposition/factor exchange for reversed branches (argument written in `L17`) |
| GlobalTheory.GridJoin.exists_gridPre_of_sizes, exists_sameWeil, exists_weil_ordered, exists_gridPre_spaces, exists_arrows, exists_isMeas, exists_gridPre_agree, GlobalTheory.Chain.RealIt.exists_locIt, GlobalTheory.T.exists_nonzero_real_intertwiner_grid_arrow, GlobalTheory.T.gridRowArrow_exists_common_realIntertwiner, GlobalTheory.T.exists_downArrow_realIntertwiner_with_adjoint, GlobalTheory.T.realIntertwiner_adjoint_smoothValues, GlobalTheory.GridJoin.ColIt.exists_col_intertwiner | PROOF-READ / STATEMENT-READ | lattice replacement, frame column permutation, and component-by-component assembly of the matching grid (5 steps written in `L18`) |
| GlobalTheory.T.isThetaFunction_fock_vector_rightward_arrow, GlobalTheory.RightArrowCusp.thetaKO_eq_kerA, GlobalTheory.T.isTypeAt_dualPar_iff_star_isTypeAt, GlobalTheory.RightArrowCusp.isCuspOfType_iff_isCuspListed, GlobalTheory.T.exists_const_setIntegral_haar_fundamentalDomains_unitary, GlobalTheory.FlipRun.ga_eq_of_match, GlobalTheory.T.isCuspTyped_testGrid_iff_sender_grid_conj, GlobalTheory.T.thetaKernel_downward_testGrid_eq_sender_grid, GlobalTheory.T.testGrid_measure_domain_downward_eq_sender | PROOF-READ / STATEMENT-READ | transport of theta functions, dual parameters, Haar measures and fundamental domains across identical hermitian spaces (argument written in `L19`) |
| GlobalTheory.FunObj.ClassFin.finite_finCl_and_gamOrd, wtOK_of_defPair, readOK, sumOK_vec_indep, GlobalTheory.KerWt.jet_in_vv_of_weight, GlobalTheory.WtInterlaceC.weights_top_grid, GlobalTheory.ValCmp.exists_cofRel_dualWeyl, GlobalTheory.PlaceModelSum.placeModelExistsSum, GlobalTheory.FunObj.Normal.hasVec_of_defPair, GlobalTheory.T.isIdemSum_places_unique | PROOF-READ / STATEMENT-READ | class finiteness (from `P5.S2.R08a`), dominant-weight projections, interlacing arithmetic, bideterminant cofactor check, and place-model multilinearity (written in `R10c.L1`) |
| GlobalTheory.FunObj.hasCompactSupport_flatIntegrand, flatIntegrable_of_isTensor, FiniteSupport.finite_unfSupport, FlatDep.flatTensor_dep_and_per, FlatSupp.flatTensor_support, FlatLast.flatTensor_lastRow_bounded, GridChoice.exists_isCosExpansion, hasCompactSupport_aaVac, flatIntegrable_aaVac | PROOF-READ / STATEMENT-READ | compact support of locally constant functions on `Vars`, Iwasawa double-coset finiteness, box-partition coset expansion (written in `R10c.L2`) |
| GlobalTheory.RowTest.SumRat.sAA_mem, GlobalTheory.RowTest.exists_cosetExpansion_expDepth, GlobalTheory.TflipField.phiA_mem, flips_mem, GlobalTheory.MovedField.moved_mem, GlobalTheory.LCIntegralField.integral_vars_mem_range, GlobalTheory.T.unfoldedFlipTensor_values_mem_coeffField, GlobalTheory.FormCoef.coeff_formC_mem, GlobalTheory.T.rationalForm_coordinates_coeff_mem_coefficientField, GlobalTheory.RowFun.coeff_funOf_mem_range, GlobalTheory.RowTest.ColField.colMap_coeff_mem, GlobalTheory.RowRat.rowMap_coeff_mem, GlobalTheory.T.topRow_normalisedKernelChain_preserves_coeffs, lastColumn_normalizedKernelChain_coeffField, GlobalTheory.BrRat.brPair_mem_range, GlobalTheory.T.branchingPairing_mem_coefficientField | PROOF-READ / STATEMENT-READ | field-membership bookkeeping for finite sums, compact-open Haar volumes, exact polynomial division, and rational branching forms (5 steps written in `R10c.L3`) |
| GlobalTheory.SquareConv.standing, square_convolution_large_bound, GlobalTheory.FunObj.routeBig_kerBig_integrableOn, GlobalTheory.T.squareThetaTriple_exists_signature_rank_add_lt, GlobalTheory.SmallConv.standing, small_convolution_exists_integrable_translates | PROOF-READ / STATEMENT-READ | standing threshold verification, Weil signature inequality, and boundedness on finite-volume fundamental domain from `P6.S7.R13.L8` and Theorem K (written in `R10c.L4`) |
| GlobalTheory.BigNZ.standing, Tied.squareTriple_tied, exists_I_ne_zero, exists_I_ne_zero_at, exists_I_ne_zero_kind, DatReal.datum_real, exists_integral_ne_zero, large_term_nonzero, GlobalTheory.SquareFlipReach.flip_reach, GlobalTheory.MixCompare.mixed_compare, GlobalTheory.PureMatch.exists_depth_bigP_eq_smallP, pure_match, GlobalTheory.FunObj.LocTensor.local_tensors, GlobalTheory.BigDat.exists_gauss_datum, GlobalTheory.BigKernel.kerBig_eq_theta | PROOF-READ / STATEMENT-READ | lattice-compatible square triple construction, strong-approximation shift, mixed-model comparison, Gaussian Fock span, and big-kernel scalar comparison (4 steps written in `R10c.L5`) |
| GlobalTheory.ColMeas.measCol_of_choice, GlobalTheory.T.isFiniteDatum_of_homLatticeCoset_selfDual, GlobalTheory.RowKer.kernel_row, GlobalTheory.RowLift.exists_row_lift_matching, start_mem, transport_stepS, row_induction, isAutFun_transportS, GlobalTheory.Per.Inhab.bes_inv, GlobalTheory.RowBplus.integrable_of_haar, bplusConv_col | PROOF-READ / STATEMENT-READ | column-0 measure replacement, frame kernel transport, step induction, and integrability of bounded continuous function on compact fundamental cover (written in `R10c.L6`) |
| GlobalTheory.FormAction.act_eq_translate, GlobalTheory.ChainEquiv.rel_ioX, rel_dnFrom, step, GlobalTheory.StepVecLaw.step_law, GlobalTheory.StepLaw.last_step_law, GlobalTheory.FiniteFock.om_pureTensorO_of_finite, GlobalTheory.thetaLift_translate_of_kernel_fixed, GlobalTheory.MultFinite.schurMult | PROOF-READ / STATEMENT-READ | flag-level translation bookkeeping along the descending chain and Schur injectivity on the step image (written in `R10c.L7`) |

### Build (Pass 3)

- `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S6_b.tex" --name P6_S6_b_close3`: OK, 56 pages (was 39; +17 pages), 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines, 0 non-ASCII characters in `P6_S6_b.tex`, 0 remaining `Ledger` remarks. Every `\cref`/`\ref` resolves in `P6_S6_b.tex` or `label_index.tsv` (except pre-existing table ref `tab:B3-recF`), and 100% of newly added `\Lean` and `\LeanRef` names verified verbatim in `decls.sqlite`.


## REFEREE 3

Independent blind-unfolding Pass 3 referee audit of `P6_S6_b.tex` (blind unfolding notes written first to `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P6_S6_b/blind_lean_notes.md`, 228,043 bytes; detailed report at `E:/Riemann Hypothesis/paper/tex/reviews/closure/P6_S6_b.referee3.md`).

### Pre-repair audit summary (describing Pass 3 closer's text before referee repair)
- **Results audited:** `15` numbered results (`EXACT=7`: `L16`, `L18`, `L19`, `R10b`, `R10c.L3`, `R10c.L7`, `R10c`; `DEVIATION=4`: `L10`, `R10c.L2`, `R10c.L4`, `R10c.L5`; `WRONG=4`: `D2`, `L17`, `R10c.L1`, `R10c.L6`; `NOT CHECKED=0`) plus 3 changed remarks (`res:P6.S6.R10b.Ledger`, `res:P6.S6.R10b.Inputs`, `res:P6.S6.R10b.AssemblyLedger`) and 1 deleted Ledger remark (`res:P6.S6.R10c.Ledger`).
- **Severity counts (pre-repair):** `blockers=1` (`R10c.L5` Steps 1--4: wrong theorems cited in Step 1, misstated role of $c\ne0$, $m_0$ conflated with grid size $m$ in Step 2, omitted key constructions in Steps 2--4), `majors=10` (`D2` 4 errors; `L16` Step 1 `partner`; `L17(b)` undefined forward phrase + missing unitary $\mathcal N$ + $i\le\min(s^+,s^-)$; `L10` Step 2 unitary $\mathcal N$; `L18` Step 4 intertwiner/CRT inaccuracies; `L19(b)(iii)` flag level vs principal congruence level; `R10c.L1(c)` self-contradictory strict interlacing + equal min entry and false min-entry proof; `R10c.L1(e)(ii)` wrong `\LeanRef{isIdemSum_places_unique}` vs `idemSum_unique`; `R10c.L4(b)` big-route vs small-route dual pair, $\bar u$ vs $a(u)$, left invariance in $u$ vs $g'$; `R10c.L6(b)` missing step hypothesis on $X_{i,0}$ and missing `\mathrm{ext}^+` in `(c)`), `minors=8`.

### Key verbatim Lean checks driving referee repairs
```lean
[def] Formalism.L2.Host.SplitsCompletely  (Formalism/LocalToGlobal/UnitaryNorms/CharHost.lean:85-88, dom=1)
    85| def SplitsCompletely (Q : Finset (HeightOneSpectrum (𝓞 H.E))) : Prop :=
    86|   ∀ v ∈ Q, ∀ p : ℕ, p.Prime → OverP H p v → ∀ v' : HeightOneSpectrum (𝓞 H.E), OverP H p v' →
    87|     Ideal.absNorm v'.asIdeal = p ∧ ((p : ℕ) : 𝓞 H.E) ∉ v'.asIdeal ^ 2

[def] GlobalTheory.PairLift.partner  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/CartFrSgn.lean:46-48, dom=1)
    46| def partner (t : ℕ) (b : Bool) (c c' : ℚ) (P : SPar) : SPar :=
    47|   (P.image fun x => (x.1 - c + c', if x.1 < c then !x.2 else x.2)) ∪ (TPar.block c' t).image fun x => (x, b)

[theorem] GlobalTheory.WtInterlaceC.weights_top_grid  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/OnePowNotMemHeightOneAsIdeal.lean:643-670, dom=34)
   643| theorem weights_top_grid : ∀ {D : D7} {T : Type} {L : LevCh D T} {sc : Consts} (G : GridData L sc) (τ : D.what₂.Tau),
   644|     Formalism.L2.Col.Br.Interlace G.sp.topDec.rank.symm (wt G (.top D.R.m) τ) (listedWt G (.grid D.R.m D.R.m) τ) ∧
   645|       Formalism.L2.Col.Br.SameShift (wt G (.top D.R.m) τ) (listedWt G (.grid D.R.m D.R.m) τ)

[theorem] GlobalTheory.BaseKernelUniq.idemSum_unique  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/BaseThetaKernelSeriesUnique.lean:38-43, dom=1)
    38| theorem idemSum_unique (V : HSp D) {e e' : AE D} {P : Finset (Pl D.host.E)} (h : IsIdemSum e P)
    39|     (h' : IsIdemSum e' P) : e = e'

[theorem] GlobalTheory.BigNZ.exists_I_ne_zero  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsINeZeroKind.lean:196-222, dom=3)
   196| theorem exists_I_ne_zero (hM : IsMatched B G X om om' R Rf) (hc : OneConst B G X om om' R Rf) (hco : Coinv B G X om om' Rf)
   197|     {l : ((Fin a × Fin (a + a') → AF F) → ℂ) →ₗ[ℂ] ℂ} (hla : l ∈ (adeleClass F).adm _)
   198|     (hl : ∀ Φ ∈ schA F _, l Φ = G.M.I om Φ 1) :
   199|     ∃ f ∈ G.M.Pol B.ψ B.emb, ∃ φ, IsFinPart G.M X.T φ ∧ G.M.I om (GlobalTheory.IndefiniteRowSideFullHecke.WeilTensorModels.pure f φ) ≠ 0
```

### Post-repair verification
- Repaired 13 units in `P6_S6_b.tex` (`statements_corrected=10`, `proofs_repaired=11`, `needs_proof_repair=[]`, `ledger_remarks_after=0`, `still_open=[]`).
- `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S6_b.tex" --name P6_S6_b_g`: `OK`, `pages=58`, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines in `E:/Riemann Hypothesis/paper/tex/build/P6_S6_b_g/main.log`, `0` non-ASCII characters in `P6_S6_b.tex`, `267/267` unique `\LeanRef`s verified in Lean, `0` deleted non-Ledger labels, `0` lost `\Origin`/`\Lean` lines.


## STAGE C (NEEDS_WRITER)

Stage C editorial backlog pass (2026-12-07) for `P6_S6_b.tex` (1 assigned row from `NEEDS_WRITER.md`, line 61). Detailed report with verbatim `rhq.py` excerpts at `E:/Riemann Hypothesis/paper/tex/reviews/editorial/P6_S6_b.stageC.md`.

### Row disposition
- **Line 61 (`[ED6_b]`, from `P6_S9_b` p2):** *numbered `(AR1)`, `(AR2)` statement for pairs in the block relation; cite `P6.S9.R06.L15`* — **`WRITTEN`**.
  - Pass 3 had already added `res:P6.S6.R10b.L16` (the block relation / paired step along all four grid arrow families, citing `res:P6.S9.R06.L15`) and `res:P6.S6.R10b.L17` (the archimedean Rallis package for arbitrary paired steps via `GlobalTheory.RealPlaceTheta.exists_record_theta_all` and `GlobalTheory.PairLift.rulePar_of_pairPar`), but `res:P6.S6.R10b.L10` still specialized `(AR1)` and `(AR2)` to grid arrows under `(Sz)`, leaving no numbered `(AR1)`/`(AR2)` lemma for arbitrary pairs in the paired-step / block relation.
  - Added numbered lemma **`res:P6.S6.R10b.L20`** (*The archimedean conditions `(AR1)` and `(AR2)` for paired steps*, placed right after `res:P6.S6.R10b.L17` and before `res:P6.S6.R10b.L10`, label verified free in `label_index.tsv`):
    - Part `(a)` proves smoothness/stability of $\mathrm{KF}_\tau(\mathsf M_T)$ and `(AR1)` for any pair $(S,T)$ whose signed parameters $(\mathbf P_S,\mathbf P_T)$ form a paired step with exponents $(c_S,c_T)$ in the sense of `res:P6.S9.R06.L15` (with $\mathsf M_T$ a discrete series model of $T$ and signature $(s^+,s^-)$ of $S$ at $\tau$ matching the sign counts of $\mathbf P_S$; no model $\mathsf M_S$ required, matching `LowerMembersRule.lowFock` and `pairing_eq_zero`).
    - Part `(b)` proves both `(AR1)` and `(AR2)` for any pair of discrete series models $(\mathsf M_S,\mathsf M_T)$ whose parameters $(\mathbf P_S,\mathbf P_T)$ at $\tau$ form a paired step with exponents $(c_S,c_T)$ (matching `PairLift.RuleLift.exists_local` + `LowerMembersRule.pairing_eq_zero` composed with `PairLift.rulePar_of_pairPar`, `RealPlaceTheta.exists_record_theta_all`, and `CoverModel.modelsAreCoverSeries_all`).
  - Added one clarifying sentence in the unnumbered paragraph *The archimedean conditions* noting that `(AR1)` and `(AR2)` depend on $\chi_S,\chi_T$ only through their exponents $(c_S,c_T)\in\Q^2$ at $\tau$.
  - Kept the label, statement, `\Origin`, and `\Lean` line of `res:P6.S6.R10b.L10` (and of `L11`, `L13`, `L14`, `L15`) completely intact; streamlined Steps 2 and 3 of the proof of `res:P6.S6.R10b.L10` to invoke `res:P6.S6.R10b.L17` and `res:P6.S6.R10b.L20`~(b) (preserving the Step 1/2/3 structure cited by `P6_S9_b.tex` line 152).
  - Updated the range pointers `L19` $\to$ `L20` in the three non-Ledger remarks `res:P6.S6.R10b.Ledger` (`[Note]`), `res:P6.S6.R10b.Inputs`, and `res:P6.S6.R10b.AssemblyLedger`.

### Lean declarations read (`rhq.py src`/`file`)
- `GlobalTheory.PairLift.rulePar_of_pairPar` (`CuspAlongOfPairLifts.lean:33-69`, PROOF-READ)
- `GlobalTheory.StepRule.rulePar_of_pairPar` (`FirstOccurrenceRuleThetaChainStepBothDirections.lean:21-57`, PROOF-READ)
- `GlobalTheory.PairLift.RuleLift.exists_local` (`PairThetaLiftFactorsThroughIntertwiner.lean:78-97`, PROOF-READ)
- `GlobalTheory.PairLift.RuleLift.pairLifts` (`PairThetaLiftFactorsThroughIntertwiner.lean:270-369`, PROOF-READ)
- `GlobalTheory.LowerMembersRule.pairing_eq_zero` (`LowerTowerLiftsVanishOnFock.lean:28-77`, PROOF-READ)
- `GlobalTheory.LowerMembersRule.lowFock` (`LowerTowerLiftsVanishOnFock.lean:91-214`, PROOF-READ)
- `GlobalTheory.PairLift.{PairPar, RulePar, Rule, NoLow, ThetaPar, Inputs, IsWeilExp}` (`CartFrSgn.lean:18-70`, read in full)
- `GlobalTheory.PairLift.inputs_of_chosenSeries` (`ThetaPairAnalyticHypothesesOfDiscreteSeries.lean:22-38`, PROOF-READ)
- `GlobalTheory.Chain.IoLift.{KerLe, AbsIrr, IsCoverPair, IsKAct, KSm, sOp, tOp, IsLocPair, LocKer}` (`FiniteSupport.lean:18-129`, read in full)
- `GlobalTheory.RealPlaceTheta.exists_record_theta_all` (`ExistsRealDiscreteSeriesDataThetaProperties.lean:19-25`, PROOF-READ)
- `GlobalTheory.CoverModel.{modelsAreCoverSeries_all, modelsAreCoverSeries, bridge}` (`ThetaModelsAreCoverDiscreteSeriesOfHarishChandra.lean:9-13`, `ModelsAreCoverSeries.lean:475-549`, PROOF-READ)
- `GlobalTheory.IndefiniteRowSideFullHecke.BarMatrix.{SignCompat, plainMat, barMat, toFrame, Matches, HidaSetting, SourceBridge, TargetBridge, ModelsAreCoverSeries}` (`BarMatrix.lean:12-66`, read in full)
- `GlobalTheory.IndefiniteRowSideFullHecke.LoweredSignatureVanishing.{signCard, SigLowered}` (`LoweredSignatureVanishing.lean:15-20`, read in full)
- `Formalism.IndefR.Mult.DSModel` (`ScalarOnPartsFull.lean:51-63`), `Formalism.L2.Theta.IsEnum` (`DefsReal.lean:13-15`)
- `GlobalTheory.Chain.RealIt.{IsPolyIso, srcOp, tgtOp, ChosenSeries}` (`ChosenSeries.lean:37-105`, read in full)
- `GlobalTheory.IndefiniteRowSideFullHecke.RaisingLoweringOperators.VacChar` (`RaisingLoweringOperators.lean:94-100`, read)
- `GlobalTheory.Chain.IoLift.kFin_smooth_isKAct` (`ExistsIsKActOfStable.lean:38-49`, PROOF-READ)
- `GlobalTheory.SmallerSource.discrete_series_gk_admissible_irreducible` (`NoIntertwinerSmallerFockToDiscreteSeries.lean:15-20`, PROOF-READ)
- `GlobalTheory.KFinIrr.absIrr_kFin` (`AbsIrrOfEquiv.lean:82-120`, PROOF-READ)
- `GlobalTheory.FrameExists.frame_exists_signCompat` (`FrameExistsSignCompat.lean:81-87`, PROOF-READ)
- `GlobalTheory.T.exists_fockPolynomialIso_unitaryPair` (`ExistsFockPolynomialIsoUnitaryPairStatement.lean:9-11`, STATEMENT-READ)
- `GlobalTheory.InvPairingTensor.exists_tensor_map` (`ExistsFiniteDimensionalKill.lean:186-249`, PROOF-READ)
- `GlobalTheory.NoInvPairing.{eq_zero_of_noIntw, eq_zero_of_noIntw', MM, MMact, MMgk, BB, Ly}` (`NoInvariantPairingSmallerFockSource.lean:55-224`, PROOF-READ)
- `GlobalTheory.NoLowPairing.no_pairing_of_noLow`, `GlobalTheory.T.no_invariant_pairing_smaller_fock_discreteSeries` (PROOF-READ)
- `GlobalTheory.Chain.IoLift.UImg.{exists_unitary_image, unitaryImage}` (`ExistsUnitaryImage.lean:87-133`, PROOF-READ)
- `GlobalTheory.Chain.IoLift.{adjZ_eq_neg_of_mem_upq, finiteSupport_of_admissible}` (`FiniteSupportOfAdmissible.lean:13-24`, PROOF-READ)
- `GlobalTheory.Chain.IoLift.TensorFormProof.tensorForm` (`EqZeroOfContr.lean:85-98`, PROOF-READ)
- `GlobalTheory.Chain.IoLift.CoverKernel.coverKer_of_down` (`CoverKerOfDown.lean:122-251`, PROOF-READ)
- `GlobalTheory.Chain.IoLift.KerTransfer.locKer_of_coverKer` (`LocKerOfCoverKer.lean:17-84`, PROOF-READ)

### Build (Stage C)
- `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S6_b.tex" --name P6_S6_b_stC`: `OK`, `pages=61`, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character:"` lines in `main.log`, `0` non-ASCII characters in `P6_S6_b.tex`, CRLF line endings preserved (`1603` CRLF, `0` LF-only), `0` overfull boxes `> 10pt` in added/edited lines (`L20`/`L10`), all `\cref`/`\ref` targets resolved against local labels or `label_index.tsv` (apart from pre-existing Appendix B table label `tab:B3-recF`), and `32/32` unique Lean names in `L20`/`L10` verified verbatim via `rhq.py sig`.


## STAGE C REFEREE

Separate blind-unfolding referee audit (Rule 6, 2026-12-07) of Stage C edits to `P6_S6_b.tex`.
- Blind Lean unfolding notes (written strictly before reading `P6_S6_b.tex`, `P6_S6_b.stageC.md`, or `P6_S6_b.evidence.md`): `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_stageC_P6_S6_b/blind_lean_notes.md`.
- Detailed referee report with verbatim `rhq.py` output: `E:/Riemann Hypothesis/paper/tex/reviews/editorial/P6_S6_b.stageC_ref.md`.

### Pre-repair audit verdicts (4 items)
- `res:P6.S6.R10b.L20` (added, lemma, first root `GlobalTheory.PairLift.RuleLift.exists_local`): `DEVIATION` (minor). Hypotheses and `(AR1)`/`(AR2)` match the Lean chain (`exists_record_theta_all`, `modelsAreCoverSeries_all`, `rulePar_of_pairPar`, `pairing_eq_zero`, `exists_local`), except that `IsKAct` (skew-adjointness of `dπ_τ` on `kFin` and `dπ_τ`-stability of `KF_τ(M_S)` in `(b)`) was left implicit in the statement. Repaired in place; also repaired four minor proof precision issues (dual parameter $\mathbf P_T^\vee$ vs $\mathbf P_T$ in `ModelsAreCoverSeries.lean:520-530`; right action by precomposition and transposed left action on `Inv*` in `NoInvariantPairingSmallerFockSource.lean:67-83`; finite sum of $K$-isotypic subspaces rather than a single $K$-isotypic subspace in `ExistsFiniteDimensionalKill.lean:115-124`; inner-product convention and kernel stability in `unitaryImage`).
- `res:P6.S6.R10b.Ledger` (changed, remark): `EXACT`. Accurately summarises `D2`, `L16`, `L17`, `L20`, `L18`, `L19`; no disguised outlines found and no Ledger entry needed restoration.
- `res:P6.S6.R10b.Inputs` (changed, remark): `WRONG` (major). Stage C changed the range to `\cref{res:P6.S6.R10b.L1} to \cref{res:P6.S6.R10b.L20}`, which rendered as **"Lemma 0.5 to Lemma 0.14"** (dropping `L4, L5` = Lemmas 0.3--0.4 and `L10`--`L15, L18, L19` = Lemmas 0.15--0.22). Repaired in place to `\cref{res:P6.S6.R10b.L4} to \cref{res:P6.S6.R10b.L19}` (renders as **"Lemma 0.3 to Lemma 0.22"**, covering all 20 lemmas contiguously including `L20` = Lemma 0.14).
- `res:P6.S6.R10b.AssemblyLedger` (changed, remark): `WRONG` (major). Same broken range `\cref{res:P6.S6.R10b.L1}--\cref{res:P6.S6.R10b.L20}` (rendered as **"Lemma 0.5--Lemma 0.14"**). Repaired in place to `\cref{res:P6.S6.R10b.L4}--\cref{res:P6.S6.R10b.L19}` (renders as **"Lemma 0.3--Lemma 0.22"**).

### Post-repair verification & build
- Integrity vs `before_stageC/P6_S6_b.tex`: `0` deleted labels (`1` added: `res:P6.S6.R10b.L20`), `0` lost `\Origin`/`\Lean` lines (`Origin: 31 -> 32`, `Lean: 32 -> 33`), `23/23` Lean names verified via `rhq.py sig`, `0` non-ASCII characters, CRLF preserved (`1603` CRLF, `0` LF-only).
- Build `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S6_b.tex" --name P6_S6_b_stCref`: `OK`, `pages=62`, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character:"` lines in `main.log`, `0` overfull boxes `> 10pt` in edited lines; `main.aux` confirms `L4=0.3`, `L20=0.14`, `L19=0.22`.


## REFEREE 4

Independent referee (9 Dec 2026) of the third closing pass and of Stage C. Report: `E:/Riemann Hypothesis/paper/tex/reviews/closure/P6_S6_b.referee4.md`. Blind notes: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref4_P6_S6_b/blind_notes.md`. Backup of the file as received: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref4_P6_S6_b/P6_S6_b.before_ref4.tex`. Build `P6_S6_b_ref4`: OK, 63 pages, 0 undefined control sequences, 0 multiply defined labels; all `\cref` targets resolve (except pre-existing `tab:B3-recF`); CRLF kept (1603 CRLF), 0 non-ASCII.

Summary: 16 statements audited (13 EXACT, 3 DEVIATION, 0 WRONG, 0 NOT CHECKED); 14 proofs reviewed (11 sound, 0 blockers, 3 majors, 6 minors, 0 outlines); 3 statements corrected (`L17`, `L18`, `R10c.L6`); 7 proofs edited; 0 Ledger remarks before and after; nothing restored.

### res:P6.S6.R10b.D2
- Read: `GlobalTheory.Grid.GridPre`, `GridPre.Is`, `GridPre.IsSpaces/IsChars/IsArrows/IsMeas/IsData`, `GridSp`, `GridSp.vert/Xp/lvl/Cos`, `PlaceDat`, `PlaceDat.W/depth/ideal/S0`, `PlaceDat.Is`, `PlaceDat.IsGridPlaceAuxiliaryHeckeCharacter`, `Node`, `Node.Is`, `Node.princ`, `Node.MeasDat(.Is)`, `ArrS(.Is)`, `ArrT(.Is, .IsAdj)`, `IsVac`, `IsWeil`, `fock`, `sgn`, `Grid.IsIntw`, `Formalism.IndefR.Links.IsItW`, `Formalism.IndefR.Datum.IsVacO`, `Formalism.IndefR.Datum.IsVacuum`, `Formalism.L2.Theta.IsStdChar`, `HermitianOrthogonalExtensionData(.Is)`, `antiDiagonalSignGramMatrix`, `staircaseExtensionIdeal`, `Coset`, `cosetInd`, `IsCosetVec`, `sLen`, `bigN`, `GapCond`, `gap`, `cen`, `grid`, `rkV/rkP/rkX`, `parV/parP/parXp` (file `NodeYPredEqChainVertexAtRowZeroLast.lean` lines 1-400, STATEMENT-READ); `GlobalTheory.SignedHC.GridData`, `GridData.ofHCParam`, `a`, `mid`, `cloud`, `cloudHalf`, `blockM`, `blockMPlus`, `blockC`, `blockC'`, `lam`, `parD`, `parPi`, `weightX`, `parX`, `flip`, `shift`, `Formalism.BasicNotions.TH.TPar.block`, `Formalism.IndefR.Mult.dualPar` (STATEMENT-READ).
- Verdict: EXACT. Changed: nothing.

### res:P6.S6.R10b.L16
- Read: `GlobalTheory.T.contragredientThetaParams_{addBlockArrow, removeBlockArrow, columnArrows, lastRowArrows}` (STATEMENT-READ), `GlobalTheory.PairLift.{PairPar, ThetaPar, partner, att, RulePar, Rule, NoLow}` (CartFrSgn.lean 18-52, STATEMENT-READ), `GlobalTheory.IndefiniteRowSideFullHecke.CuspAlongSmoothLifts.Sizes` (STATEMENT-READ), `GlobalTheory.PairLift.FromSigned.thetaPar_partner` (STATEMENT-READ), `GlobalTheory.GridParD.pairPar_X`, `GlobalTheory.RemoveBlock.removeBlock_pairPar`, `GlobalTheory.ParPairArrows.parPi_pairPar`, `GlobalTheory.TopPair.pairPar_top` (PROOF-READ, first lines and sizes); printed res:P6.S9.R06.L15.
- Statement EXACT. Proof minor: Step 1 conclusion now states exactly the block relation of `P, P'` with exponents `(c,c')` (`ThetaPar t P (partner t b c c' P) c c'`); Step 2(a) now says every entry lies below `c_τ(m−i)` (so the partner reverses every sign).

### res:P6.S6.R10b.L17
- Read: `GlobalTheory.RealPlaceTheta.exists_record_theta_all`, `GlobalTheory.PairLift.rulePar_of_pairPar` (PROOF-READ), `Formalism.MainNotions.SchurIrreducible.{ARiiiUp, ARiiiDown, ARiiiLine, ARiv, ARv, DataAR, DataARm, ArchimedeanRallisFirst/Second/UpDownLine/Fourth/Fifth}` (STATEMENT-READ), `Formalism.BasicNotions.TH.{IsParam, ofBlocks, lamA, JointHW, HypA, HypG, HypGm}`, `GlobalTheory.Chain.signed` (STATEMENT-READ); printed res:P6.S3.R03.L2, res:P6.S3.R03.L3 and the conventions of P6_S3 (parameters, theta data, unit joint harmonics).
- Statement DEVIATION (true, weaker): (b) omitted `Rule.pos`, `Rule.pos'`, `Rule.par`, `Rule.par'` and the `f Φ ≠ 0`/uniqueness clause of `ARiiiDown`; (a) used an undefined term. Changed: (a) "theta datum ... gapped / mirror-gapped" with its parameter; (b) added non-emptiness, "are parameters" (as `IsParam`), and the full (down) clause; proof (b) gained one sentence for the added clauses.

### res:P6.S6.R10b.L20
- Read: `GlobalTheory.PairLift.RuleLift.exists_local` (PROOF-READ), `GlobalTheory.LowerMembersRule.pairing_eq_zero` (PROOF-READ, lines 28-56), `GlobalTheory.LowerMembersRule.lowFock` (PROOF-READ, lines 91-149), `GlobalTheory.CoverModel.modelsAreCoverSeries_all`, `GlobalTheory.IndefiniteRowSideFullHecke.BarMatrix.ModelsAreCoverSeries` (STATEMENT-READ), `GlobalTheory.Chain.IoLift.{KerLe, AbsIrr, AdjRule, InvRule, UnitaryImage, FiniteSupport, TensorForm, IsCoverPair, CoverKer, IsKAct, KSm, sOp, tOp, IsLocPair, LocKer}` (FiniteSupport.lean 18-128, STATEMENT-READ).
- Statement EXACT. Proof: major before repair (cites L17(b) for clauses it did not state); repaired through L17. Text of L20 unchanged.

### res:P6.S6.R10b.L10
- Read: `GlobalTheory.PairLift.cuspAlong_of_pairLifts` (PROOF-READ), `GlobalTheory.PairLift.{hasInfExp_att, exp_chi, exp_mu, exp_eta}`, `GlobalTheory.T.exists_real_discreteSeries_data_theta_properties`, `GlobalTheory.T.exists_conj_weilDatum_exchangedPair`, `GlobalTheory.PairLift.lifts_toTarget` (STATEMENT-READ).
- Proof minor: Step 1 now lists the parameters and the exponent pairs of the five kinds (with the exchanged splitting characters of the conjugate Weil datum for (dn), (col)).

### res:P6.S6.R10b.L18
- Read: `GlobalTheory.GridJoin.exists_gridPre`, `exists_gridPre_of_sizes`, `exists_gridPre_agree` (PROOF-READ), `GlobalTheory.GridJoin.{Match, SpMatch, ArrAgree, NodeAgree, NodeMatch, SameSp}` (STATEMENT-READ), `GlobalTheory.T.exists_testGrid_from_levelChoiceGrid`, `GlobalTheory.T.exists_testGrid_arrows_vacua_intertwiners` (STATEMENT-READ), `GlobalTheory.GridJoin.exists_arrows` (PROOF-READ), `GlobalTheory.GridJoin.ArrX.exists_intertwiner` (PROOF-READ), `GlobalTheory.T.exists_realIntertwiner_largerSource_mirrorCase`, `GlobalTheory.T.realIntertwiner_adjoint_smoothValues`, `GlobalTheory.GridJoin.{auxiliaryPrime_splitsCompletely, auxiliaryPrime_ne_typePrime, auxiliaryPrime_ne_levelPrimes_of_lt, pg_under_inj}` (STATEMENT-READ); sizes via `rhx.py kids` (306/274/216/73/47/42/35/27).
- Statement DEVIATION (weaker): frame clause; corrected in (i). Proof major: Step 4 now invokes the procedure of part (c) of the proof of res:P6.S3.R03 for the intertwiners and states what it yields; Step 3 states the admissibility of the copied place datum with four pointers.

### res:P6.S6.R10b.L19
- Read: `GlobalTheory.RightArrowCusp.lift_right_of_smooth` (PROOF-READ, first lines), `GlobalTheory.FlipRun.ga_eq_of_match`, `GlobalTheory.T.isCuspTyped_testGrid_iff_sender_grid_conj`, `GlobalTheory.T.thetaKernel_downward_testGrid_eq_sender_grid`, `GlobalTheory.T.testGrid_measure_domain_downward_eq_sender`, `GlobalTheory.IndefiniteRowSideFullHecke.CuspAlongSmoothLifts.{LiftsSmooth, IsCuspOfType}` (STATEMENT-READ).
- EXACT; proof SOUND. Changed: nothing.

### res:P6.S6.R10b.Ledger, res:P6.S6.R10b.Inputs, res:P6.S6.R10b.AssemblyLedger
- Compared with `build/before_pass3/P6_S6_b.tex` (diff of the remarks). Accurate after the repairs; no remark titled "Ledger" in the file; nothing restored.

### res:P6.S6.R10c.L1
- Read: `GlobalTheory.FunObj.GridChoice.sumOK_classes` (PROOF-READ), `GlobalTheory.T.gridKernelPairing_independent_of_expansion`, `GlobalTheory.FunObj.sumOK_vec_indep` (children), `GlobalTheory.FunObj.WtOK`, `GlobalTheory.FunObj.wtOK_of_defPair` (PROOF-READ), `Formalism.L2.Col.Br.{aBr, bBr, Interlace, SameShift}`, `Formalism.BasicNotions.DomWeight(.detShift)` (STATEMENT-READ).
- EXACT; proof SOUND (re-derived the interlacing and the shifts n/2, (n−1)/2). Changed: nothing.

### res:P6.S6.R10c.L2
- Read: `GlobalTheory.FunObj.GridChoice.sumOK_flat_fin_ex` (PROOF-READ), `sumOK_ex`, `flatIntegrable_aaVac_of_conductor` (STATEMENT-READ); sizes of `finite_unfSupport` (23), `exists_isCosExpansion`, `flatTensor_*`.
- EXACT; proof SOUND. Changed: nothing.

### res:P6.S6.R10c.L3
- Read: `GlobalTheory.RowTest.SumRat.vK_mem`, `GlobalTheory.RowTest.Choice.FieldOK` (STATEMENT-READ).
- EXACT; proof SOUND. Changed: nothing.

### res:P6.S6.R10c.L4
- Read: `GlobalTheory.T.square_convolution_estimate`, `GlobalTheory.T.exists_integrable_translates_small_convolution` (STATEMENT-READ); printed res:P4.S7.R18 (a), (b).
- EXACT; proof minor: "qht(a(u))^0" (Theorem K's factor).

### res:P6.S6.R10c.L5
- Read: `GlobalTheory.T.dominant_term_ne_zero`, `GlobalTheory.BigNZ.large_term_nonzero` (PROOF-READ), `GlobalTheory.SquareFlipReach.flip_reach`, `GlobalTheory.SquareFlipReach.flip_reach_of` (PROOF-READ), `GlobalTheory.T.theta_triple_realization_square_class` (STATEMENT-READ), `GlobalTheory.PureMatch.pure_match` (PROOF-READ), `GlobalTheory.PureMatch.exists_depth_bigP_eq_smallP` (PROOF-READ), `GlobalTheory.T.zetaIntegral_twoSidedMovedDatum_eq_smallZeta` (STATEMENT-READ), `GlobalTheory.OneSquareZeta.bigZeta_phiA_twist_eq_smallZeta` (PROOF-READ), `GlobalTheory.T.zetaIntegral_leftTranslate_primitiveFrames`, `GlobalTheory.T.schwartzBruhat_blockScaled_hasLatticeDepth` (STATEMENT-READ), `GlobalTheory.SplitFlip.{bigF, bigP, smallF, smallP, fFun, phiA, X0, Y0}` (STATEMENT-READ); printed res:P4.S6.R06 (b), res:P4.S6.R06.L2 and the local square flip paragraph of P6_S7_b.
- EXACT; proof major before repair: Step 2(ii) rewritten (zeta-integral criterion res:P4.S6.R06(b)/res:P4.S6.R07, choice of `φ'`, `Ψ`, `N`, `Ξ`, `Φ(w)`, collapse of the big zeta integral onto one `GL_a(O_v)`-coset of primitive frames, substitution, conclusion `p_v(φ_3)=p_v(φ_v)`).

### res:P6.S6.R10c.L6
- Read: `GlobalTheory.T.twist_row_lift_exists`, `GlobalTheory.RowLift.RowMatchS` (STATEMENT-READ), `GlobalTheory.RowLift.{start_mem, transport_stepS, row_induction, isAutFun_transportS}`, `GlobalTheory.T.besselPeriodCorank_converges_column`, `GlobalTheory.FunObj.{BplusConv, pairVec}` (STATEMENT-READ).
- Statement DEVIATION (imprecise argument order in (a)); corrected. Proof SOUND.

### res:P6.S6.R10c.L7
- Read: `ThetaProjectionIdempotent.CompanionTheory.Member.ThetaDownProjection.thDn_act` (STATEMENT-READ), `...heckeProjector_idempotent_compositeLift` (PROOF-READ); sizes of the chain pointers (≤ 47).
- EXACT; proof SOUND. Changed: nothing.

### res:P6.S6.R10c
- Read: `GlobalTheory.T.sumOKK_of_theta_local_inputs`, `GlobalTheory.RowClaim.rowSum_of_hypotheses_alt` (PROOF-READ), `GlobalTheory.RowClaim.SumOKK`, `GlobalTheory.FunObj.GridChoice.SumOK` (STATEMENT-READ), `GlobalTheory.FunObj.hasConductor_psiAt_AA` (STATEMENT-READ).
- Proof minor: (a) now verifies the conductor hypothesis of `R10c.L2`(d) at the places of `PA` and that `R10c.L1`(e) applies to every twist.
