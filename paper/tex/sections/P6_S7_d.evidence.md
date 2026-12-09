# Evidence for chunk P6_S7_d (units P6.S7.R21, P6.S7.R22)

Output: `paper/tex/sections/P6_S7_d.tex`. Results written, in order: P6.S7.R21.L1 (class formula), P6.S7.R21.L2 (gluing two
definite chains), a recall paragraph (pairing of points, class sum, jets, defPer), P6.S7.R21.L3 (last node),
P6.S7.R21.L4 (grid inputs), P6.S7.R21.L5 (level invariance), Proposition P6.S7.R21, Remark P6.S7.R21.Ledger,
a statement-pass paragraph for the three square statements (S1)-(S3), Theorem P6.S7.R22, Remark P6.S7.R22.use.

## Unit P6.S7.R21 (Jets) — Split REQUIRED, Ready C

### Lemma split (decided after reading `GlobalTheory.T.twisted_pairing_identity`, 48 lines)
The proof of the root is: `Big.and` of SumOKK and `first_row_invariant_under_twist`; real functionals `JetsOne.col_real`,
`form_real`; chains `JetsOne.col_chain`, `row_chain`; last node `last_functional_compatible`; measure data
`TermVolDef.isMeasDef_of_isTermVol`; level invariance `normalisedKernelExpansionSum_levelInvariant`; the gluing
`JetsOne.glue`; identification `pairing_of_points_expansion`; unfolding of `defTot`, `classSum`. Lemmas:
- L1 class formula: `integral_eq_finClSum_avg` + `finCl_regroup(_prod)`.
- L2 gluing: `JetsOne.glue` (with `one_term`, `liftC_real`, `last_int`, `last_avg`, `pairP_rat`, `ptF_rat`, `sumV_eq`, `sum_last`, `exists_fine_chain`).
- L3 last node: `last_functional_compatible` (private) with `TopIntegral.real_average`, `BrUnique.brPair_unique`.
- L4 grid inputs: `col_real`, `form_real`, `col_left`, `col_fix`, `psiC_right`, `form_aut`, `col_chain`, `row_chain`, `col_near`, `row_near`, `defPer_eq`, `isMeasDef_of_isTermVol`, `exists_isTermVol`.
- L5 level invariance: `normalisedKernelExpansionSum_levelInvariant` = `levels_invariant` (four parts) and `first_row_invariant_under_twist` (TRACING QUEUE item `GlobalTheory.TopLevelInv.local_invariant` (276) sits under part (a)/(b) chain: levels_invariant -> pairPts_update_top -> product_invariant -> unfoldingExpansion... -> local_invariant).

### Declarations read
- `GlobalTheory.T.twisted_pairing_identity` — PROOF-READ (full body).
- `GlobalTheory.RowClaim.JetsAssembly.twistedJet_succ_eq_assembly`, `twisted_jet_one_of_all`, `GlobalTheory.T.twisted_jets_assemble`, `jetsAt_of_one`, `defTot_eq_sum` — PROOF-READ.
- `GlobalTheory.RowClaim.{Big, defTot, defPer, IsTermVol, JetsAt, StepJets, SumOKK, formTop, colFn}` — definitions read.
- `GlobalTheory.FunObj.GridChoice.{classSum, vCore, supp, term, IsExpansion, levTop, levRow, Classes, ptRow, ptTop, invGam, colMap, rowMap, pairAt, SumOK}`, `GlobalTheory.ExpansionInvariance.pairPts`, `GlobalTheory.FunObj.{FinCl, gamOrd, ratFin, finG}` — definitions read.
- JetsChain.lean (all: `avg_rat`, `exists_haar`, `exists_fine`, `isFinReal_apply`, `wgt`, `ext`, `finsum_snoc`, `ptV`, `sumV`, `liftC`, `FixAt`, `ptV_eq_chainTo`, `sumV_eq`, `ArrowOK`, `ptF`, `ptF_succ`, `ptF_left`, `ptF_rat`, `liftC_left`, `liftC_right`, `liftC_real`) — PROOF-READ.
- JetsGlue.lean (all: `LastOK`, `last_avg`, `last_int`, `sum_last`, `pairP`, `ptX`, `pairP_rat`, `one_term`, `NearOK`, `exists_fine_chain`, `glue`) — PROOF-READ.
- JetsGrid.lean (all: `exists_rec`, `theta_fock`, `ker_near`, `scal_ne`, `scal_free`, `colComp`, `rowComp`, `colKer`, `rowKer`, `pathLift_*`, `defPer_eq`, `col_near`, `row_near`, `col_chain`, `row_chain`) — PROOF-READ (their leaf inputs STATEMENT-READ, see ledger).
- JetsTest.lean (all: `frame_real`, `col_real`, `form_real`, `psiC_right`, `col_left`, `real_right`, `col_fix`, `form_aut`) — PROOF-READ (leaves `RealTypeOf.colFn_realType`, `formTop_realType`, `formX_props`, `psi_right`, `pairVec_left` STATEMENT-READ or named only).
- `last_functional_compatible`, `pairing_of_points_expansion` (private, in PairingOfPointsExpansion.lean) — PROOF-READ.
- `GlobalTheory.TopIntegral.real_average` — PROOF-READ; `BrUnique.brPair_unique` — PROOF-READ (uses `unitaryEquiv_eq_smul`, STATEMENT-READ by name only); `exists_orthogonal_summand_embedding_hom`, `continuous_integrand`, `isDefinite_last` — PROOF-READ.
- `GlobalTheory.DefiniteClassReal.integral_eq_finClSum_avg` — STATEMENT-READ (first 30 lines of proof read). `ClassRegroup.finCl_regroup`, `finCl_regroup_prod` — STATEMENT-READ.
- `Formalism.IndefR.Links.IsMeasDef`, `Lev.IsMeasLevDef`, `Lev.IsMeasLevW`, `FunObj.Vol.IsAt`, `FunObj.Vol.Is`, `ClassFunctionSumIntegral.{IsOpenCompactLevel, IsDefiniteSpace}`, `DefStep.IsFinReal` — definitions read.
- `GlobalTheory.RowClaim.TermVolDef.isMeasDef_of_isTermVol`, `StepsModel.exists_isTermVol`, `FunObj.exists_vol` — PROOF-READ (leaves `exists_meas`, `exists_isUnitN` named only).
- `GlobalTheory.T.exists_dual_integral_arrowKernel_fock_eq_fockComp_top`, `GlobalTheory.T.lastColumnArrow_realAverage_functional` — STATEMENT-READ.
- `GlobalTheory.T.normalisedKernelExpansionSum_levelInvariant` — STATEMENT-READ; `GlobalTheory.ExpansionInvariance.levels_invariant` — PROOF-READ (3-line conjunction of four lemmas, each STATEMENT-READ by name only).
- `GlobalTheory.FirstRowLaw.first_row_invariant_under_twist` — PROOF-READ; `FirstRowLaw.formC_mul` — PROOF-READ; `GlobalTheory.T.gridBottomLevel_le_formLevel_largeDepth`, `GlobalTheory.T.vertex_pair_points_transformation_law` — STATEMENT-READ.

### STATEMENT PASS (Ready C)
- `Big Q` -> "eventually in the sense of P6.S6.R08(a)" (as in P6.S6.R12 by the earlier writer).
- `ThetaLocalInputs` -> "the published inputs of P6.S6.R10b.Inputs"; `SumOKK` is a hypothesis of the Lean root but is P6.S6.R10c(a) (derived from the published inputs), so the printed statement assumes only the published inputs, and the proof takes the constants of R10c(a).
- `IsTermVol t S Φ β M` -> "M is a volume datum of the term β": the pairs at top nodes j<m and grid nodes (i,m), i<=m, are normalised at levTop_j(β), levRow_i(t). Unfolded `Vol.IsAt` (negative index 0 at these nodes, so `IsMeasDef`), `IsMeasDef` = `IsMeasLevDef` (Haar, product of probability Haar measures on K x G_inf) + `IsFundamentalDomain`.
- `classSum` unfolded to the finite sum (eq. P6S7d-classSum) over Cl(β) of invGam^{-1} times the pairing of points Π_τ (eq. P6S7d-Pi), built from `kkMap` (the normalised finite Fock compositions), `brPair`, the frame actions `rhoVr ... (S.N.fr _)⁻¹`, `funOf`, `ptTop`/`ptRow` (last top point = finEmb of last row point).
- `psiC (ch.Psi a)` -> Ψ^C_a, `ch.S.formC t y` -> F^flat_{t,y}; `colFn ch a` -> φ_a, `formTop ch t y` -> F_{t,y}; `Finsupp.single P 1` -> δ_P.
- No Lean identifier remains in the printed statements (the words "SumOK", "classSum", "defTot", "defPer", "supp" are the notations of P6.S6.R08 / P6.S6.R10a / P6.S6.R10c).
- Bundling notes (P9.S6.R01, P13.S1.R03): these enter only through the eventual quantifier (Hida setting) and the published-inputs record; no new notion appears in the printed statement.

### Disagreements sketch vs Lean
- None of substance. The sketch's "Hence JetsAt" includes, in Lean, also the existence of a volume datum of each term (`JetsAt.1`, proved by `exists_isTermVol`); printed.
- The archive needs V^top_m only through the embedding s; in Lemma L2 the last space V_N of the first chain is not assumed definite (as in `glue`, where `hV` is only for n<N).

### Route
- L1 is derived from the earlier lemma P6.S5.R11.L2 (class sums for functions right invariant under K x G_inf) by averaging over G_inf and Fubini; the archive proves `integral_eq_finClSum_avg` directly. Equivalent; different route. The regrouping identity (eq. P6S7d-regroup) is obtained from L1 (both levels), whereas the archive has the separate lemma `finCl_regroup`.
- L3: the proof via Weyl branching (P5.S2.R20) follows the structure of `real_average` + `brPair_unique` (invariant form -> equivariant map -> scalar multiple of the canonical branching map); the scalar-multiple step is the archive's `unitaryEquiv_eq_smul` (statement-read).
- L2, L4, L5(e), the proposition: follow the Lean proofs step by step.

### Results used not in deps
- P6.S5.R11.L2 (class sums; split lemma of P6.S5.R11) — used in L1.
- P4.S4.R00a (definiteness of the nodes; also cited by the writer of P6.S6.R11) — used in L4(iv).
- P6.S6.R10b.Inputs (the published inputs remark), P6.S6.R10c(a) (SumOK), P6.S6.R08, P6.S6.R10a (definitions).
- The deps P4.S3.R11d, P5.S1.R06, P5.S2.R11, P5.S2.R16, P6.S2.R01, P6.S6.R04, P6.S6.R43a, A.4.3, A.5.1, A.8.5 are not cited explicitly in the R21 text (they enter through the statement-read inputs or the definitions).

### Ledger (Remark P6.S7.R21.Ledger), Lean entry points
- (i) `GlobalTheory.RealTypeOf.colFn_realType`, `RealTypeOf.formTop_realType`.
- (ii) `GlobalTheory.RowBplus.pairVec_left`, `GlobalTheory.EndCusp.formX_props`, `psi_right`.
- (iii) `GlobalTheory.T.exists_dual_integral_arrowKernel_fock_eq_fockComp_top` (27), `GlobalTheory.T.lastColumnArrow_realAverage_functional` (20), `GlobalTheory.RowReal.ker_rat_left`, `kerA_col_aut_cont`, `GlobalTheory.T.realActionOnVertexWeight_continuous`, `GlobalTheory.Mem.ThetaLevel.exists_level`, `GlobalTheory.VecTheta.isThetaFunO_of_thetaAt`, `GlobalTheory.Chain.InnerSteps.theta_pureTensorO`, `Formalism.MainNotions.Ext.delta_ne_holds`.
- (iv) `GlobalTheory.FunObj.exists_vol` (existence of volume data at a twist).
- (L3) `GlobalTheory.Mem.UnitaryEmb.exists_embHom`, `GlobalTheory.WtInterlaceC.weights_top_grid`, `exists_avg_form`, `exists_real_point`, `unitaryEquiv_eq_smul`.
- (L5) `GlobalTheory.T.expansionPairing_invariant_inner_vertex_level`, `GlobalTheory.T.expansionPairing_invariant_parabolic_basePoint`, `GlobalTheory.T.expansionPairing_invariant_innerVertex_level`, `GlobalTheory.T.expansion_pairing_invariant_last_vertex_level` (together dom 617, contains `GlobalTheory.TopLevelInv.local_invariant` 276); `GlobalTheory.T.gridBottomLevel_le_formLevel_largeDepth` (4), `GlobalTheory.T.vertex_pair_points_transformation_law` (78).
- Status of the unit: statement and assembly PROOF-READ; L1, L2 complete proofs; L3 complete modulo (L3) items; L4 complete modulo items (i)-(iv); L5 (a)-(d) statement only (the deep part, census "8 pages"), (e) complete modulo two statement-read inputs.

## Unit P6.S7.R22 (Row-test lift formula) — Ready C, ROOT-CHECK

### ROOT-CHECK
`GlobalTheory.RowClaim.Join.thetaLift_row_properties_conj` is exactly the unit's statement (hypotheses ThetaLocalInputs, ThetaIntegralsAgree, LocalMatching, SquareSt.WeilConvergence, SquareSt.LocalMatching, SquareSt.ThetaIntegralsAgree; conclusion SumOKK ∧ ConstK ∧ LinK ∧ Formula2K ∧ SumRatK). Its 9-line proof is an assembly; the dominance 5131 comes from the flip (R13), unfolding (R19), jets (R21) and ConstK subproofs. Confirmed at statement level.

### Declarations read
- `GlobalTheory.RowClaim.Join.thetaLift_row_properties_conj` — PROOF-READ.
- `GlobalTheory.RowClaim.FormulaTwo.formulaAt_steps`, `formula2K`, `mem_xiVals`, `scalar_calc`, `Bplus_smul_form` — PROOF-READ; `GlobalTheory.T.rowTestLiftFormula_principalLevel` — PROOF-READ (wrapper).
- `GlobalTheory.RowClaim.{FormulaAt, Formula2K, SumRatK, LinK, ConstK, SumOKK, ProjAt, FlipAt, UnfoldAt, JetsAt, StepProj, StepFlip, StepUnfold, StepJets, xiVals, Big.and}` — definitions/proofs read.
- `GlobalTheory.RowTest.{psiK, vK, cTot, ConvK, form_Th, cTot_ne_zero_iff}`, `GlobalTheory.FunObj.{fPsiPhi, vSum}`, `GridChoice.SumOK.vCore_eq` — read (form_Th's proof `rowForm_Th` STATEMENT-READ).
- Wrappers: `GlobalTheory.T.twisted_period_identity`, `twisted_lift_flip_invariant`, `twisted_theta_integral_unfolds`, `sumOKK_of_theta_local_inputs`, `twisted_characters_linearly_independent`, `rowTestRationalSums_of_finiteSumsMeaningful`, `twisted_thetaLift_cuspidal`, `GlobalTheory.ConstNZ.constK_alt` — STATEMENT-READ (their content is in P6.S6.R10b/c, P6.S7.R13, P6.S7.R19, P6.S7.R21).
- `GlobalTheory.SquareSt.{WeilConvergence, LocalMatching, ThetaIntegralsAgree}`, `GlobalTheory.SquareComm.{IsFinF, fockF, algF, IsHaarFD, thetaInt, ModInt, finRel, IsTriple, IsMatch}`, `MatchingAdjoints.{IsIrred, IsCoinvMap}`, `ResEta`, `IsEta`, `HasInfExp`, `IsHeckeChar`, `Grid.IsWeil`, `ChainFr.IsVacF` — definitions read (statement pass).
- `GlobalTheory.RowTest.Choice.{FieldIn, FieldOK}` — read; the clause used is `chars.xi` (local values of ξ_t in the image of 𝕃). `LevCh.Is.xi_fin` (finite order of ξ_t) — used as a projection, STATEMENT-READ by use.
- `GlobalTheory.RowTestAssembly.test_vector_at_datum_of_join`, `Formalism.IndefR.Rat.RowTest` — STATEMENT-READ; put in Remark P6.S7.R22.use (consumer; the statement RowTest belongs to P14.S4.D15, which has it as Lean root).

### STATEMENT PASS (Ready C)
- `ThetaLocalInputs` -> published inputs (P6.S6.R10b.Inputs); `WeilTensorModels.ThetaIntegralsAgree` -> Theorem K (P4.S7.R18, P4.S7.R19); `WeilTensorModels.LocalMatching` -> P4.S6.R07.
- The three square statements written out as (S1)-(S3) with the notions admissible triple (`IsTriple`: Hecke characters, ResEta restrictions η^{dim W_1}, η^{dim W}, even rank sum, signatures with the two rank inequalities, archimedean exponents with 2(a-b) < -dim X, ramification alternative), matching (`IsMatch`: Weil representations with splitting characters (β, β/α) and (α, α/β), second space with opposite form, irreducible Π, coinvariant surjective maps from the algebraic Schwartz spaces `algF`), moderate growth (`ModInt`), `finRel`, `thetaInt`. In (S1) the additive character is arbitrary; in (S2) standard (`IsStdChar ψ (-1)`); in (S3) arbitrary — the printed (S3) does not repeat the character quantifier (implicit).
- `FormulaAt ch κ ze` unfolded: ζ_t ∈ 𝕃 roots of unity and emb(ζ_t) c_tot(t) ψ_K(a, Θ_t(j_X x)) = κ v_K(t,x,a) for good x.
- `SumRatK`: Lean quantifies over ALL rational x (`∀ t x a`), not only good ones; printed per Lean in (e). DISAGREEMENT with the printed text of P6.S6.R10c(b) (which says "good rational x"); reported.
- `ConstK` = SquareNonzero ∧ c(i,j,t) ≠ 0, printed as in P6.S6.R10c(c).

### Disagreements sketch vs Lean
- None for the five facts; the sketch's "Big:" for the formula is per fact (each of the five is separately eventual in Lean); printed so.

### Route
- Follows `formulaAt_steps` / `formula2K` exactly (finite conjunction of six eventual statements; scalar identity of `scalar_calc`; roots of unity via `mem_xiVals`).

### Results used not in deps
- P6.S6.R10b (cuspidality of lifts, needed by R10c(d), R13, R19), P6.S6.R10a (definitions of ψ_K, v_K, v_Core, field condition), P6.S6.R08, P4.S7.R18, P4.S7.R19, P4.S6.R07 (hypotheses), A.5.1 (Weil representation, in the statement pass). P6.S7.R07, P6.S7.R01, P14.S4.D15 only in the remark on the consumer.

### Ledger
- No ledger item specific to R22: every step is an earlier numbered result or a computation shown; the statement-read item used (existence of a volume datum at t) is item (iv) of Remark P6.S7.R21.Ledger. `form_Th` (form of Θ_t x = e_0 lift_t x, from the chain condition) is STATEMENT-READ; it is part of the definitions of P6.S6.R10a.

## Build
`python build_section.py sections/P6_S7_d.tex --name P6_S7_d`: OK, pages=14, undefined control sequences 0, multiply defined labels 0, overfull boxes > 10pt: 0; 45 undefined references, all to results of other chunks (expected).

## REVIEW RESPONSES (referee pass, review file `paper/tex/reviews/P6_S7_d.review.md`)

- F1 (major, L5(a)-(d) unproved, 617 declarations incl. `GlobalTheory.TopLevelInv.local_invariant`): NOT repaired; the Ledger item (L5) now says explicitly that this is the deep part of the unit and remains to be written (dominated sizes 328/54/82/95 listed). Needs a tracing chunk (W9).
- F2 (major, L5 hypotheses hidden): fixed; L5 now states the three Lean hypotheses (level-character datum based at `μ0`; `p_de, p'_de` prime to `Q_S q`; no `𝔓 ∈ 𝒬_t` contains the absolute norm of `𝔠`); the proof of R21 verifies them at a choice of the quantifier ((H5) via `s.core.lev`; size conditions (H1) via `FlipIntegrand.pde_ne_q_of_setting`, ledgered; admissibility `hi.guard t`). "Conductor ideal of K" replaced by the distinguished ideal `𝔠` (R08).
- F3 (major, R22(b) dropped `SquareConv`): fixed; (b) now states `SquareNonzero ∧ c≠0` in the form of P6.S6.R10c(c) (volume datum, matched pair, translate datum `z`, points `g', g''`, integrability of big kernel and translate, non-zero integral).
- F4 (major, moved vectors missing): fixed in the recall paragraph and in the proof of L4(iii): kernels of `fock(mv(d_{1,j}),P_col,j)`, `fock(mv(d_{2,i}),P_row,i)` (Lean `colKer`/`rowKer` with `movedVec`).
- F5 (major, L4(iv) citations): fixed; definiteness now justified in the recall paragraph by the node axiom of the grid datum (+ P4.S4.R00a), open compactness of the levels recorded as statement-read (Ledger item (iv): `FunObj.node_isV`, `posDef_top`, `posDef_grid`, `TermVolDef.isDefiniteSpace_of_isV`, `GridChoice.isCO_levTop`, `GridChoice.isCO_levRow`).
- F6 (minor, L2 special case): fixed; `N≥0`, no finite-dimensionality, continuity in (a) only for `l<N`, continuity of the product in (d) (= `ArrowOK`, `LastOK.coef`); Step 0 and Step 2 treat `N=0` (then `L_N=F`); Step 2 now uses only (d). Re-checked against `glue`, `one_term`, `NearOK.fixAt`, `exists_fine`.
- F7 (minor, L4 superfluous hypothesis): fixed ("no further hypothesis"); none of the L4 roots uses `ThetaLocalInputs`.
- F8 (minor, `f` in L1): fixed (renamed `φ`).
- F9 (minor, L1 justifications): fixed; finite-index argument for `Cl(V,K)`; right invariance under `G_{V,∞}` from the triviality of the modular function on a compact subgroup; remark that P6.S5.R11.L2's proof uses only total definiteness.
- F10 (minor, L3): fixed; definiteness of `V_{m,m}` taken from the recall paragraph (no forward reference); continuity of the product stated; the multiplicity-one step now says that the canonical branching map is an equivariant map and that every equivariant map is a multiple of it (statement-read, Ledger (L3)).
- F11 (minor, R22(c)): fixed; prints `ConvK(𝖺,u)` with its meaning from P6.S6.R10a(a).
- F12 (minor, square statements): fixed; quantifiers over points, `ψ` (standard of sign −1 in (S2)) and archimedean families `θ` stated (θ not unfolded); coinvariant maps renamed `𝗉, 𝗉'` (letter `p` now only the signature index); Schwartz functions `Υ`; finite vacua `𝖿`; maps `𝗋, 𝗋'`; isomorphism `iso`; exponents `𝖾_ς, 𝖾'_ς`; Haar measure `m`; constant `c_0`; coinvariance and irreducibility written as in `IsCoinvMap`, `IsIrred`; moderate growth includes integrability and names the height `ht_θ` (product of local heights; not unfolded).
- F13 (minor, R08(b) for defPer/defTot): fixed to R08(c) (three places).
- F14 (minor, terminology): fixed; "term volume" (R08(c)) throughout; "row at height m" for the vertices `V_{i,m}`; "choice ch"; "polynomials" for `P`; `y ∈ H_X(t)`; "coset family β"; "based at μ0"; the identity `form(Θ_t y)=e_0 lift_t(y)` attributed to the chain-vector axiom under the chain condition (Lean `ChainVec.rowForm_Th` via `RowTest.form_Th`).
- F15 (minor, fixed letters): partly fixed; test index renamed `𝖺` (as in P6_S7_c), index `ν` in the proof of R22 renamed `l`. NOT fixed: the twist letter `t` (fixed letter of C.1; R10a uses `μ`, P6_S7_b uses `𝔱`, P6_S7_c uses `t`): to be unified by the section editor.
- F16 (minor, Ledger names): fixed; all names now full and verified with `rhq.py sig`/`rhx.py find`; embedding inputs `TopIntegral.exists_orthogonal_summand_embedding_hom`, `Mem.UnitaryEmb.exists_embHom`, `RealType.Emb_fin`, `RealType.Emb_mem_inf` added.
- F17 (minor, remark R22.use): fixed; Lean names moved to the Lean line; (S2), (S3) discharged also from Theorem K and the local matching (as in `test_vector_at_datum_of_join`).
- F19 (minor, class representatives): fixed; representatives fixed once and for all, with the remark that by L2 the identity holds for every choice.

## CLOSURE (closing editor, job P6_S7_d)

The Ledger remark `res:P6.S7.R21.Ledger` had 22 items; 19 are resolved in place (kinds 1 and 3), 3 remain and the
remark is rewritten to contain only them (items (A), (B), (C)), with statements, Lean entry points, sizes and the route
of the formal proofs. No numbered result was added; the statement of R22 changed only in the definition of the
admissible archimedean families theta of the square statements (replacing "not unfolded here"). References to
`rem:P6.S6.R08.ledger` were removed (they now cite `res:P6.S6.R08` (b)). Status phrases removed: "statement-read inputs",
"recorded at name level", "not unfolded here", "not proved here", "(statement-read; Lean names in the line below)".
Build `--name P6_S7_d_close`: OK, 18 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull > 10pt.

Per item (kind; Lean read; action):
- (i) column real type: kind 3. `GlobalTheory.RowClaim.RealTypeOf.colFn_realType` PROOF-READ (`colFn_eq` STATEMENT-READ); L4(i) unfolds colFn = <xi, ext+ col(a)> and rho+ through the real frame.
- (i) form real type: kind 3. `GlobalTheory.RowClaim.RealTypeOf.formTop_realType`, `formTop_eq`, `co_injective`, `co_real` PROOF-READ (`exists_real_model_sq` STATEMENT-READ). L4(i).
- (ii) left invariance of columns: kind 1. `GlobalTheory.RowBplus.pairVec_left` PROOF-READ; cited `res:P6.S6.R11` (iv) (eventual with constants 0, so valid at ch).
- (ii) automorphy of the form of y: kind 3. `GlobalTheory.JetsOne.form_aut`, `GlobalTheory.EndCusp.formX_props` PROOF-READ.
- (ii) right K+-invariance of columns: kind 3. `GlobalTheory.FunObj.psi_right`, `GlobalTheory.FunObj.psi`, `GlobalTheory.FunObj.deltaForm` PROOF-READ; `GlobalTheory.JetsOne.psiC_right` PROOF-READ. The delta-form formula is printed.
- (iii) arrow averaging identities: kind 5 (Ledger item (A)). Read: `GlobalTheory.T.exists_dual_integral_arrowKernel_fock_eq_fockComp_top` STATEMENT-READ, `GlobalTheory.AvgCol.avg_col` PROOF-READ, `GlobalTheory.T.columnArrowKernel_real_eq_detChar_mul_fockKernel`, `GlobalTheory.T.fockComponent_transportedPoints_eq_jetOperator`, `GlobalTheory.T.realPoints_topNode_onto_unitary_haar_unique`, `GlobalTheory.T.lastColumnArrow_realAverage_functional`, `GlobalTheory.KJAvg.avg_span` STATEMENT-READ, `GlobalTheory.AvgJet.avg_jet` PROOF-READ (it reduces to `avg_span`, dom 51, through `GlobalTheory.T.howeSpan_families_of_places`, dom 50, not opened). `Formalism.L2.Ker.jetOp` read: it is the jet map of `res:P6.S2.R03` (f) restricted to the Weyl module. A route through the contraction lemma `res:P6.S6.R05` was considered (the average is an invariant functional) but not written: it needs the identification of the contraction with the jet map, which neither the paper nor the Lean states.
- (iii) kernel invariance/continuity: kind 3. `GlobalTheory.RowReal.ker_rat_left`, `GlobalTheory.RowClaim.kerA_col_aut_cont` PROOF-READ.
- (iii) continuity of coefficient actions: kind 3. `GlobalTheory.T.realActionOnVertexWeight_continuous` STATEMENT-READ (dom 2).
- (iii) local constancy: kind 3. `GlobalTheory.Mem.ThetaLevel.exists_level` PROOF-READ (`eventually_smul` STATEMENT-READ); the argument (scalar action near 1, |c^n-1|<1/2 for all n, so c=1) is printed in L4(iii).
- (iii) theta property of Fock vectors: kind 3. `GlobalTheory.JetsOne.theta_fock` PROOF-READ; `GlobalTheory.VecTheta.isThetaFunO_of_thetaAt` STATEMENT-READ; `GlobalTheory.Chain.InnerSteps.theta_pureTensorO` PROOF-READ.
- (iii) normalising scalars: kind 3. `GlobalTheory.JetsOne.scal_ne`, `scal_free` PROOF-READ; `Formalism.MainNotions.Ext.delta_ne_holds` STATEMENT-READ.
- (iv) signatures of nodes: kind 3. `GlobalTheory.FunObj.node_isV`, `posDef_top`, `posDef_grid`, `GlobalTheory.RowClaim.TermVolDef.isDefiniteSpace_of_isV` PROOF-READ. Request to P6_S6_a.
- (iv) open compactness of levels: kind 3. `GlobalTheory.FunObj.GridChoice.isCO_levTop`, `isCO_levRow` PROOF-READ.
- (iv) existence of volume data: kind 3. `GlobalTheory.FunObj.exists_vol` PROOF-READ, `GlobalTheory.RowClaim.StepsModel.exists_isTermVol` PROOF-READ (a term volume constrains only the nodes top_j, j<m, and (i,m); the text of L4(iv) was corrected accordingly).
- (L3) embedding iota: kind 3. `GlobalTheory.TopIntegral.exists_orthogonal_summand_embedding_hom`, `GlobalTheory.Mem.UnitaryEmb.exists_embHom`, `GlobalTheory.RealType.Emb_fin`, `GlobalTheory.RealType.Emb_mem_inf` STATEMENT-READ.
- (L3) interlacing and equal shift: kind 3. `GlobalTheory.WtInterlaceC.weights_top_grid` PROOF-READ (children `good_top_grid` 19, `strictInterlace_of_good`, `sameShift_wtOf` read by statement); `Formalism.L2.Col.Br.SameShift`, `Interlace` definitions read.
- (L3) real points and averaged form: kind 3. `GlobalTheory.TopIntegral.exists_real_point` STATEMENT-READ, `GlobalTheory.TopIntegral.exists_avg_form` STATEMENT-READ (its content is constructed in the text).
- (L3) multiplicity one: kind 1. `GlobalTheory.BrUnique.unitaryEquiv_eq_smul`, `GlobalTheory.BrUnique.brPair_unique`, `GlobalTheory.T.exists_eq_smul_brStd_of_equivariant`, `GlobalTheory.BranchMultOne.eq_smul_brStd_of_equivariant`, `brOneRep`, `brOneRep_ne_zero` PROOF-READ; `Formalism.L2.Col.Br.brStd`, `brStdP`, `brConst`, `GlobalTheory.FunObj.brPair` definitions read; `Formalism.L2.Ker.brStd_ne_zero` PROOF-READ, `brStd_xiTen`, `GlobalTheory.BranchFormula.brOne_sqAct` STATEMENT-READ. Cited `res:P5.S2.R20` (b) (already in the text), `res:P7.S6.R15.L7` (standard branching map, same normalisation as `brStd`), `res:P5.S2.R25`.
- (L5) (a)-(d): kind 5 (Ledger item (B)). Read: `GlobalTheory.ExpansionInvariance.levels_invariant`, `pairPts`, the four `expansionPairing_invariant_*` wrappers, `GlobalTheory.RowVertexInv.pairPts_update_row`, `sum_prod_moveV_eq`, `sum_prod_scale_movFn_eq`, `local_prod` (file `SumProdExpansionFunctionsRowVertexInvariant.lean` read whole), `PairPtsEqSum.lean` and `MovFn.lean` read whole, `GlobalTheory.ExpansionInvariance.product_invariant` PROOF-READ, `GlobalTheory.TopLevelInv.local_invariant`, `datum_colMove`, `isAdmissible_Tflip`, `prod_edgeFactor_col` PROOF-READ; `GlobalTheory.FunObj.unfTerm`, `UnfTerm`, `moved`, `charFactor`, `flatTensor`, `Reps`, `stair` definitions read; `GlobalTheory.FunObj.Normal` structure read; children lists of `pairPts_update_top`, `pairPts_update_top_zero`, `pairPts_last_invariant` read. Not written: needs the local unfolding terms, place models and vacua, which `res:P6.S6.R08` (b) only names.
- (L5) (e1): kind 3. `GlobalTheory.T.gridBottomLevel_le_formLevel_largeDepth`, `GlobalTheory.FirstRowLevel.levRow_zero_le` PROOF-READ.
- (L5) (e2): kind 5 (Ledger item (C)). `GlobalTheory.T.vertex_pair_points_transformation_law` STATEMENT-READ, children of `GlobalTheory.FirstRowVertex.pair_points_first_vertex_law` read (`twist_first_coefficient_law` 68).
- (L5) coprimality of p_de, p'_de: kind 3. `GlobalTheory.FlipIntegrand.pde_ne_q_of_setting` PROOF-READ.

Other closing edits: remark `res:P6.S7.R22.use` now cites `res:P6.S9.R07` (where the theorem is applied and (S1)-(S3) are discharged) instead of "statement-read"; the chain-vector identity in the proof of R22 is attributed to `res:P6.S6.R08` (b) with pointer `GlobalTheory.RowTest.form_Th` (PROOF-READ: a field of the chain vector). Review finding F1 (L5(a)-(d)) remains unrepaired; it is Ledger item (B). No audit file flags a proof of this file.

### DELEGATED TO THE FORMALIZATION
- `GlobalTheory.FunObj.posDef_top`, `GlobalTheory.FunObj.posDef_grid` — PROOF-READ — signature axiom of the grid datum turned into positive definiteness.
- `GlobalTheory.T.realActionOnVertexWeight_continuous` — STATEMENT-READ (dom 2) — continuity of a polynomial representation.
- `GlobalTheory.TopIntegral.exists_orthogonal_summand_embedding_hom`, `GlobalTheory.RealType.Emb_fin`, `GlobalTheory.RealType.Emb_mem_inf` — STATEMENT-READ (dom 1 each) — properties of the stabiliser embedding, place by place.
- `GlobalTheory.TopIntegral.exists_real_point` — STATEMENT-READ (dom 9) — frame computation for block diagonal real points.
- `GlobalTheory.WtInterlaceC.weights_top_grid` — PROOF-READ (dom 34) — finite check on the parameter lists (interlacing and equal last entries).
- `GlobalTheory.BranchFormula.brOne_sqAct`, `Formalism.L2.Ker.brStd_xiTen`, `GlobalTheory.BranchMultOne.brOneRep_ne_zero` — STATEMENT-READ / STATEMENT-READ / PROOF-READ — equivariance and non-vanishing of the standard branching map by evaluation on the branching vectors.
- `GlobalTheory.T.exists_eq_smul_brStd_of_equivariant` — PROOF-READ (dom 28) — named only as the formal route of the multiplicity-one statement proved in the text.
- `GlobalTheory.RowClaim.RealTypeOf.colFn_realType` — PROOF-READ (dom 7) — unfolding of the column function.
- `GlobalTheory.RowClaim.RealTypeOf.formTop_realType` — PROOF-READ (dom 10) — left inverse of an injective intertwining coefficient map.
- `GlobalTheory.JetsOne.form_aut`, `GlobalTheory.EndCusp.formX_props` — PROOF-READ — automorphy of the form from the models clause.
- `GlobalTheory.FunObj.psi_right`, `GlobalTheory.JetsOne.psiC_right` — PROOF-READ (dom 1) — delta forms are right K+-invariant.
- `GlobalTheory.JetsOne.scal_free`, `GlobalTheory.JetsOne.scal_ne`, `Formalism.MainNotions.Ext.delta_ne_holds` — PROOF-READ / PROOF-READ / STATEMENT-READ — the normalising scalar is twist-free and non-zero.
- `GlobalTheory.JetsOne.theta_fock`, `GlobalTheory.VecTheta.isThetaFunO_of_thetaAt`, `GlobalTheory.Chain.InnerSteps.theta_pureTensorO` — PROOF-READ / STATEMENT-READ / PROOF-READ — stability of theta functions under Weil operators and raising operators.
- `GlobalTheory.RowReal.ker_rat_left`, `GlobalTheory.RowClaim.kerA_col_aut_cont` — PROOF-READ — kernel invariance and continuity from the Weil datum axioms.
- `GlobalTheory.Mem.ThetaLevel.exists_level`, `GlobalTheory.JetsOne.ker_near` — PROOF-READ — local constancy (argument printed).
- `GlobalTheory.FunObj.GridChoice.isCO_levTop`, `GlobalTheory.FunObj.GridChoice.isCO_levRow` — PROOF-READ — products of open bounded local groups are open compact.
- `GlobalTheory.RowClaim.StepsModel.exists_isTermVol`, `GlobalTheory.FunObj.exists_vol` — PROOF-READ — choice of Haar measures and fundamental domains.
- `GlobalTheory.FirstRowLevel.levRow_zero_le` — PROOF-READ (dom 3) — level inclusion from the core condition.
- `GlobalTheory.FlipIntegrand.pde_ne_q_of_setting` — PROOF-READ — split primes are prime to Q_S q.
- `GlobalTheory.RowTest.form_Th` — PROOF-READ — a field of the chain vector.

## CLOSURE (second closing pass, 2 Dec 2026)

Starting point: `res:P6.S7.R21.Ledger` with three items (A), (B), (C) left by the first closing pass. Result: (A) closed by a
written argument (kind 4); (B) and (C) reduced by a written argument to precisely stated product identities, which remain
open (kind 5). The Ledger remark is rewritten to contain only these product identities. Added results: L6, L7, L8, L9, L10
(all of unit P6.S7.R21, placed between L3 and L4; labels checked free in `label_index.tsv`). No printed statement of an existing
numbered result was changed. The recall paragraph before L3 (unnumbered) now defines explicitly: the coefficient models
W^top_j = nabla_C(Lambda^top_j) with the action g ._Lambda (P5.S2.R15(c) blockwise) and rho(k)^{-1} = kappa^T ._Lambda; the jet
exponent n_j of the top pair; the Fock composition C_f (eq:P6S7d-fockComp); the unnormalised composition C_d; the identity
eq:P6S7d-Cjet; and T^d_j = sigma_j C_{d_{1,j}}. Build `--name P6_S7_d_close`: OK, 26 pages, 0 undefined control sequences,
0 multiply defined labels, 0 overfull boxes > 10pt; every `\cref` target is in the file or in `label_index.tsv`.

Per item (kind; Lean read; action):
- (A) real averaging identities of the arrows: kind 4, WRITTEN. Lean read: `GlobalTheory.T.exists_dual_integral_arrowKernel_fock_eq_fockComp_top`
  (STATEMENT-READ), `GlobalTheory.AvgCol.avg_col` (PROOF-READ), `GlobalTheory.T.compactUnitaryAverage_fockPolynomial_jetFunctional`
  (STATEMENT-READ), `GlobalTheory.AvgJet.avg_jet` (PROOF-READ), `GlobalTheory.AvgJet.evalAt_rhoK`, `dual_eq_sum_evalAt`,
  `integrable_term` (PROOF-READ), `GlobalTheory.KJAvg.avg_span` (PROOF-READ), `GlobalTheory.KJInf.HoweSpan` (definition read),
  `GlobalTheory.T.howeSpan_families_of_places`, `GlobalTheory.KJInf.howeSpan_all` (PROOF-READ), the file
  `HoweSpanFamiliesOfPlaces.lean` read whole (`tenU`, `span_jY`, `lftMap`, `mvZMap`, `RepMaps`, `pure_rep`), the file
  `HoweDualityUnitarySubstitutionSpanUnit.lean` read whole (`howeSpan_unit`, `vnRep_irreducible`, `subMap_intertwines`,
  `comp_subMap`, `subY_one_injective`, `equiv_unitary_gl`), `GlobalTheory.T.equivariantHom_multiplicityFree_irreducible`,
  `GlobalTheory.T.weylDeterminantTwistTensor_unitIndex_irreducible_unitary`, `GlobalTheory.T.mem_span_tprod_of_commute_at_each_place`,
  `GlobalTheory.Published.glHoweDuality_holds` (STATEMENT-READ; it is proved in the formalization from `GLDuality.nonempty_equiv_polyRep`;
  cited as res:A.5.11(a)), definitions `GlobalTheory.KJInf.Vn`, `lft`, `subY`, `mvZ`, `IsUni`, `IsInv`, `OntoUni`, `FP`, `PY`, `evalAt`,
  `GlobalTheory.CompactHowe.substF`, `Formalism.L2.Ker.JetInVV`, `jetOp`, `jetMap`, `retrVV`, `Formalism.L2.DIV.invTrK`,
  `GlobalTheory.DefStep.realIn`, `realAct`, `GlobalTheory.CoefModel.realGL`, `GlobalTheory.FunObj.nuEnd`, `WtOK`, `wt`,
  `Formalism.BasicNotions.DomWeight.natW`, `detShift`; `GlobalTheory.FunObj.wtOK_of_defPair`, `extNu_of_step` (PROOF-READ);
  `GlobalTheory.T.columnArrowKernel_real_eq_detChar_mul_fockKernel`, `GlobalTheory.ColKer.kerA_col_mul_real` (PROOF-READ),
  `GlobalTheory.FockReal.ker_fock_moved_real` (PROOF-READ); `GlobalTheory.T.fockComponent_transportedPoints_eq_jetOperator`,
  `GlobalTheory.AvgColJet.fockComp_frC_eq_jetOp` (PROOF-READ), `GlobalTheory.AvgColJet.fockIn_frC` (STATEMENT-READ),
  `GlobalTheory.FunObj.fockComp`, `jetTab`, `fockIn`, `GlobalTheory.FunObj.Normal.kkMap`, `GlobalTheory.FunObj.GridChoice.colMap`,
  `GlobalTheory.AvgCol.frCh`, `GlobalTheory.RowClaim.movedVec`, `GlobalTheory.ChiGrid.GridData.Weil.ker`, `kerA`, `fock` (definitions read);
  `GlobalTheory.T.realPoints_topNode_onto_unitary_haar_unique` (STATEMENT-READ); row case `GlobalTheory.T.lastColumnArrow_realAverage_functional`
  (STATEMENT-READ), `GlobalTheory.LastColAvg.real_average` (PROOF-READ), `GlobalTheory.T.compactPair_realAverage_fock_eq_jetOperator`
  (STATEMENT-READ), `GlobalTheory.RowHoweAvg.real_average_jet` (PROOF-READ), `GlobalTheory.RowHoweAvg.avg_eq_jet`,
  `GlobalTheory.LastColAvg.exps_chi`, `GlobalTheory.T.exists_fockFrameChange_lastColumn_definitePair` (STATEMENT-READ).
  Action: added L6 (equivariant maps U(a) -> polynomials on b x a matrices are combinations of substitutions; one block by
  res:A.5.11(a) + Schur + res:P5.S2.R17(a); several blocks by tensor-product linear algebra), L7 (compact averages of Fock
  polynomials: evaluations span the dual; the average is an equivariant map; L6; jet evaluation identity eq:P6S7d-jetEval),
  L8 (the arrow identities: kernel at compact real points by Steps 2-3 of the proof of res:P6.S6.R09; L7; definition of C_d).
  L4(iii) now cites L8 for the top line and the row.
- (B) parts (a)-(d) of L5: kind 5 (STILL OPEN, narrowed). Written now (kind 4): the reduction to product functions. Lean read:
  `GlobalTheory.ExpansionInvariance.levels_invariant`, `pairPts` (re-read), `GlobalTheory.ExpansionInvariance.pairPts_update_top` (PROOF-READ),
  `GlobalTheory.FockTranslate.fockComp_translate` (PROOF-READ), `GlobalTheory.ExpansionInvariance.pairV_eq_of_prodFun_eq` (PROOF-READ),
  `GlobalTheory.funProd_multilinear_sum_eq` (PROOF-READ to the expansion step; `funSub_evalExpand_exists` by statement),
  `GlobalTheory.ExpansionInvariance.pairV`, `movedCol` (definitions), `GlobalTheory.TopZeroInv.pairPts_update_top_zero` (PROOF-READ),
  `GlobalTheory.RowVertexInv.pairPts_update_row` (PROOF-READ), `GlobalTheory.RowVertexInv.moveV`, `GlobalTheory.LastVertexInv.colShift`,
  `rowShift`, `GlobalTheory.FirstRowVertex.rowShift0` (definitions), `GlobalTheory.LastVertexInv.pairPts_last_invariant` (PROOF-READ),
  `GlobalTheory.VecThetaDef.vec_isThetaFunO`, `Formalism.IndefR.Eqv.KerDiag.comm_pureTensorO`, `GlobalTheory.OrientedHeis.om_dRho`
  (STATEMENT-READ); the four product statements `GlobalTheory.T.expansion_product_invariant_inner_vertex_level` (315),
  `GlobalTheory.T.unfoldingExpansion_productFunction_fixed_by_Kplus` (22), `GlobalTheory.T.expansionTensorSum_invariant_gridRowLevel` (55),
  `GlobalTheory.T.productFunction_totalTensor_invariant_lastArrows` (72) STATEMENT-READ; `GlobalTheory.ExpansionInvariance.product_invariant`
  and `GlobalTheory.TopZeroFirst.product_invariant` PROOF-READ (they use place models, vacuum characters and
  `GlobalTheory.T.unfoldingExpansion_productFunction_localInvariant` (277) = `GlobalTheory.TopLevelInv.local_invariant` (276), STATEMENT-READ).
  Action: added L9 (multilinear maps on function spaces depend only on product functions) and L10 (translating a point of a Fock
  composition = Weil operator on the vector); the proof of L5 (a)-(d) now writes the reduction and isolates the product
  identities (PI_X); the Ledger item (B) now states exactly these identities, their Lean entry points and sizes, and the missing step
  (local invariance of the unfolding terms, which needs the local unfolding terms that res:P6.S6.R08(b) only names).
- (C) first-row transformation law (e2): kind 5 (STILL OPEN, narrowed). Lean read: `GlobalTheory.T.vertex_pair_points_transformation_law`
  (STATEMENT-READ), `GlobalTheory.FirstRowVertex.pair_points_first_vertex_law` (PROOF-READ), `GlobalTheory.T.twist_first_coefficient_law`
  (STATEMENT-READ), `GlobalTheory.FirstRowDatum.first_coefficient_datum_law` (PROOF-READ), `GlobalTheory.T.leading_coefficient_term_law_theta`,
  `GlobalTheory.FirstRowTermLaw.lift_splits_locally` (PROOF-READ to its children), `GlobalTheory.T.endomorphism_law_from_first_row_twist`
  (name and size only). Action: the proof of L5(e) reduces (e2) (by the same reduction) to the product identity (PI_0); Ledger item (C)
  states (PI_0).

Statement notes for the auditor: L6 = `GlobalTheory.KJInf.HoweSpan` (via `howeSpan_all`) with the hypothesis written for u = k^T
(equivalent, k ranges over all unitary tuples iff u does) and lft/mvZ/subY unfolded. L7 = `compactUnitaryAverage_fockPolynomial_jetFunctional`
with substF h ((r k)^{-1})^T Q = Q(h^T Z conj(r k)) (r k unitary), rhoK lam (invTrK (r k^{-1})) = r(k)^T ._Lambda, rhoK lam' (invTrK h^{-1}) = h^T ._Lambda'
(by `evalAt_rhoK` and P5.S2.R15(c)), and jetOp = jet on nabla(Lambda) under the jet hypothesis (retrVV is the identity there); the
statement adds that the integrand is bounded and continuous (true, see the proof). L8 = `exists_dual_integral_arrowKernel_fock_eq_fockComp_top`
together with `lastColumnArrow_realAverage_functional`, with fockComp W N.frC (vec d)(x u, h_f u) written as C_d(x, h_f) and
realAct written as rho; the Haar probability measure is unique. L9 = `funProd_multilinear_sum_eq` with the two groups of arguments merged
(the same statement). L10 = `fockComp_translate` for the complex frames of the standard datum (the Lean statement allows any frames B; this
is the instance used for the objects defined in the file).

### DELEGATED TO THE FORMALIZATION (second closing pass)
- `GlobalTheory.DefStep.realAct`, `GlobalTheory.AvgJet.evalAt_rhoK` — definition read / PROOF-READ — unfolding of the coefficient action in the model.
- `GlobalTheory.FunObj.wtOK_of_defPair` — PROOF-READ (dom 7) — check on the weight lists (with res:P6.S2.R04(iv) via `jet_in_vv_of_weight`).
- `GlobalTheory.FunObj.fockComp`, `GlobalTheory.T.fockComponent_transportedPoints_eq_jetOperator` — definition / PROOF-READ (dom 3) — frame change and commutation of finite Weil operators with Fock raising operators.
- `GlobalTheory.FunObj.Normal.kkMap` — definition read — T^d_j = sigma_j C_d.
- `GlobalTheory.KJInf.ClsVal.evalAt_jetMap` — STATEMENT-READ (dom 2) — evaluation of a jet map at a matrix (definition unfolding).
- `GlobalTheory.HoweOne.subMap_intertwines`, `GlobalTheory.HoweOne.comp_subMap`, `GlobalTheory.HoweOne.subY_one_injective` — PROOF-READ — substitution identities and injectivity of a renaming of variables.
- `GlobalTheory.T.weylDeterminantTwistTensor_unitIndex_irreducible_unitary` — STATEMENT-READ (dom 6) — irreducibility from res:P5.S2.R17(a) after a determinant twist.
- `GlobalTheory.T.equivariantHom_multiplicityFree_irreducible` — STATEMENT-READ (dom 6) — Schur's lemma in a multiplicity-free decomposition (argument printed).
- `GlobalTheory.HoweOne.equiv_unitary_gl` — PROOF-READ — restriction of the (GL_a, GL_b)-duality of res:A.5.11(a) (formal source `GlobalTheory.Published.glHoweDuality_holds`) to U(a) x GL_b(C).
- `GlobalTheory.KJInf.HoweDualityMaps.tenU`, `span_jY`, `pure_rep` — PROOF-READ — tensor identification of polynomial rings in disjoint variables; expansion of products.
- `GlobalTheory.T.mem_span_tprod_of_commute_at_each_place` — STATEMENT-READ (wrapper of `GlobalTheory.PiTensorCommute.mem_span_map_of_commute`, dom 14) — linear algebra of tensor products (argument printed).
- `GlobalTheory.AvgJet.dual_eq_sum_evalAt`, `GlobalTheory.KJAvg.avg_span`, `GlobalTheory.AvgJet.avg_jet` — PROOF-READ — the steps of L7 (argument printed).
- `GlobalTheory.T.realPoints_topNode_onto_unitary_haar_unique` — STATEMENT-READ (dom 2) — orthonormal frames give all unitary tuples; uniqueness of Haar probability.
- `GlobalTheory.T.columnArrowKernel_real_eq_detChar_mul_fockKernel`, `GlobalTheory.FockReal.ker_fock_moved_real` — PROOF-READ — kernel at compact real points from Steps 2-3 of res:P6.S6.R09 (exponent bookkeeping).
- `GlobalTheory.LastColAvg.real_average`, `exps_chi`, `GlobalTheory.T.exists_fockFrameChange_lastColumn_definitePair`, `GlobalTheory.RowHoweAvg.avg_eq_jet` — PROOF-READ / STATEMENT-READ — row case, same argument with transposed variables.
- `Formalism.IndefR.Eqv.KerDiag.comm_pureTensorO`, `GlobalTheory.OrientedHeis.om_dRho`, `GlobalTheory.FockTranslate.fockComp_translate` — STATEMENT-READ / STATEMENT-READ / PROOF-READ — finite Weil operators commute with archimedean raising operators.
- `GlobalTheory.VecThetaDef.vec_isThetaFunO` — STATEMENT-READ — vectors of a normal datum are theta functions (axiom unfolding).
- `GlobalTheory.ExpansionInvariance.pairPts_update_top`, `GlobalTheory.TopZeroInv.pairPts_update_top_zero`, `GlobalTheory.RowVertexInv.pairPts_update_row`, `GlobalTheory.LastVertexInv.pairPts_last_invariant`, `GlobalTheory.FirstRowVertex.pair_points_first_vertex_law` — PROOF-READ — the reduction steps of L5 (argument printed; the product identities they consume are NOT delegated: they are Ledger items (B), (C)).

## EDITORIAL, 2 DEC 2026

Job ED6_c. No Appendix A entry to cite (list A empty).

Requests:
- From P6_S9_c (pass 2): applied in res:P6.S7.R22.use: the square statements (S1)-(S3) are supplied by res:P14.S4.R16.L3, res:P14.S4.R16.L4, res:P14.S4.R16.L5 (rem:P14.S4.R16.ledger says so), and the bottom triangles with a constant enter through res:P6.S7.R06 (a) (as in the proof in P6_S9_c, which uses GlobalTheory.RowTest.exists_bottomTri and R06 (a)).
- From P6_S9_c (pass 1) and P14_S4_e (pass 1) ((S1)-(S3) an open item): obsolete since P14_S4_e proves them.
- From P6_S7_a (pass 2): the file uses neither exactness nor dictionaries of (N5), (N6): obsolete.
No numbered statement changed. Build P6_S7_d_ed2: 0 undefined control sequences, 0 multiply defined labels.


## CLOSURE (PASS 3)

Third closing pass (5 Dec 2026). Starting state: 1 Ledger remark (`res:P6.S7.R21.Ledger`), items (B) and (C). Ending state: **0 Ledger remarks** (`res:P6.S7.R21.Ledger` completely closed and removed; verified zero cross-file references across all non-generated `P*.tex` sections).
Build: `build_section.py ... --name P6_S7_d_close3`: OK, 42 pages (26 before, +16 pages), 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 9pt), 0 `Missing character` lines in `main.log`, 134 undefined references (all to labels of other files; every `\cref` target is in this file or in `label_index.tsv`), 306 `\Lean`/`\LeanRef` entries (243 unique, 0 missing in `decls.sqlite`), 0 non-ASCII bytes, 100% CRLF line endings preserved.

Per item (kind; Lean read; action):
- (B) product identities `(PI_X)` of `res:P6.S7.R21.L5` (a)--(d) (inner top vertices $V^{\mathrm{top}}_{j+1}$, base top vertex $V^{\mathrm{top}}_0$ under $K^+$, inner row vertices $V_{j+1,m}$, and last pair $\{V^{\mathrm{top}}_m,V_{m,m}\}$): kind 4, WRITTEN.
  Lean read:
  * Definitions read: `GlobalTheory.SplitFlip.Grid`, `pathAct`, `edgeFactor`, `moveArgs`, `IsAdmissible`, `PiLocalization₂`, `PiLocalization₂.IsAdmissible`, `PassesThrough`, `CanFlip`, `CondLE`, `GlobalTheory.SplitWeil.HasConductor`, `GlobalTheory.FunObj.flatTensor`, `moved`, `charFactor`, `unfTerm`, `locGrid`, `GridChoice.term`, `topRank`, `stair`, `GlobalTheory.TopLevelInv.colMove`, `GlobalTheory.LastVertexLoc.ColMoved`, `RowMoved`, `GlobalTheory.ExpansionInvariance.movedCol`, `GlobalTheory.TopZeroInv.moveFirst`, `GlobalTheory.RowVertexInv.moveV`, `GlobalTheory.LastVertexInv.colShift`, `rowShift`, `GlobalTheory.ChiGrid.GridData.toPair`, `Formalism.IndefR.Datum.actO`, `splitFacO`, `halfInd`, `IsLatVac`, `GlobalTheory.RowVacScalar.detIdl`, `idemAt`, `GlobalTheory.VecInv.detAt`, `Formalism.L2.NTheta.IsIdemAt`.
  * PROOF-READ: `GlobalTheory.SplitLinear.om_model_of_base`, `law_orth`, `law_sum`, `GlobalTheory.LastVertexTensor.om_model`, `productFn_invariant`, `loc`, `GlobalTheory.LatStabScalar.om_eq_prod_splitFac`, `om_fixed`, `om_locPart_pair`, `GlobalTheory.VacStabFixed.om_split_halves`, `vacFixedAt`, `GlobalTheory.SquareFlipCols.squareFlip_blockDiag_cols`, `GlobalTheory.SquareFlipRows.squareFlip_one_rows`, `GlobalTheory.FlipAdm.edgeFactor_square`, `pathAct_flipTensor`, `isAdmissible_flip`, `GlobalTheory.TopLevelInv.FlatStep.flatTensor_moveArgs_mulSingle`, `GlobalTheory.StepLeft.left_change`, `GlobalTheory.TopLevelInv.phase_eq_of_lastMove`, `GlobalTheory.PhaseStep` (`ch_shape_mul`, `ch_mul_shape`, `simple_rel`, `row_rel`, `col_rel`, `pair_right`, `pair_left`, `row_left`, `row_right`), `GlobalTheory.TopZeroFirst.flatTensor_moveEnd`, `om_first_vac`, `datum_end`, `prod_edgeFactor_end`, `exists_end_lift`, `given_end`, `tflip_end`, `product_invariant`, `GlobalTheory.TopLevelInv.exists_of_mem_symPr`, `prod_edgeFactor_col`, `datum_colMove`, `isAdmissible_Tflip`, `local_invariant`, `omega_conj_vac_low`, `vac_move_high_eq`, `GlobalTheory.OffPartVac.offPart_fixes_vac`, `GlobalTheory.ExpansionInvariance.product_invariant`, `GlobalTheory.FlatRowMove.flat_move`, `term_datum_move`, `GlobalTheory.RowVacScalar.scalars_eq_edgeFactors`, `vacScalar_eq_prod`, `GlobalTheory.RowVertexInv.sum_prod_moveV_eq`, `sum_prod_scale_movFn_eq`, `local_prod`, `GlobalTheory.LastVertexLoc.prod_edgeFactor_last`, `datum_moved`, `col_scalar`, `row_scalar`, `sum_prod_moved_eq`, `GlobalTheory.FunObj.GivenAdm.givenStage_isAdmissible`.
  * STATEMENT-READ: `GlobalTheory.T.weilLatticeVacuum_eq_prod_splitPlace_factors`, `GlobalTheory.T.splitThetaGrid_isAdmissible_flipTensor`, `GlobalTheory.T.flatTensor_moveArguments_lastRow_vertex`, `GlobalTheory.T.expansion_product_invariant_inner_vertex_level`, `GlobalTheory.T.unfoldingExpansion_productFunction_fixed_by_Kplus`, `GlobalTheory.T.expansionTensorSum_invariant_gridRowLevel`, `GlobalTheory.T.productFunction_totalTensor_invariant_lastArrows`, `GlobalTheory.T.unfoldingExpansion_productFunction_localInvariant`, `GlobalTheory.LatVac.latO_selfDual_approx_sign`, `GlobalTheory.LatFinMod.latO_finite_mod`, `GlobalTheory.SchrodSubst.placeModel_wave`, `GlobalTheory.LevelClosure.mem_of_isClosed`, `GlobalTheory.SplitHecke.om_eq_smul_sum`, `GlobalTheory.T.partialFourierSum_firstBlock_blockDiagonal`, `GlobalTheory.T.primitiveFrameDatum_blockSubstitution`, `GlobalTheory.T.inversePartialFourierSum_comp_fromBlocks`, `GlobalTheory.T.frameTestFunction_transpose_integralGL_mul_eq_char`, `GlobalTheory.T.sum_quotientIntegerMatrices_invariant_integralGL_mul_left`, `GlobalTheory.T.periodStep_inv_mul_point_shape`, `GlobalTheory.T.valuation_det_stageVariables_embedGL_eq_one`, `GlobalTheory.T.fourierJacobiStep_leftChange_measurePreserving`, `GlobalTheory.T.stepPoint_mul_periodUnipotent_GL_measurePreserving`, `GlobalTheory.T.fourierJacobiPhase_adjacentSteps_invariant_vertex`, `GlobalTheory.T.fourierJacobiPhase_adjacentInnerSteps_invariant`, `GlobalTheory.T.fourierJacobiPhase_lastInnerVertex_invariant`, `GlobalTheory.T.truncatedConjugate_fixes_standardVacuum_topPair`, `GlobalTheory.T.offPlacePart_fixes_standardVacuum`, `GlobalTheory.T.detIdele_conjugatedTopPoint_eq_prod_local`, `GlobalTheory.T.weil_conj_level_moves_vacuum_by_character`, `GlobalTheory.T.weilAction_moves_standardVacuum_topNode_eq_char_smul`, `GlobalTheory.T.unfoldingColumnArgs_movedPoint_conj_atPlace`, `GlobalTheory.T.vacuum_scalars_eq_product_edge_factors_row`, `GlobalTheory.RowMoveAt.rowAt_move`.
  * Action: Added an unnumbered recall paragraph *The local unfolding model* defining local grids, vertex/top ranks, paths, edge factors, path actions, admissibility, flat tensors, phase, moved tensors and local unfolding terms; added L11 (place-model transport for Weil operators from the vacuum identity by wave expansion and Heisenberg intertwining), L12 (action of lattice stabilisers on a lattice vacuum by induction on split places and unramified invariance `res:A.5.18`~(a) + density + unitarity), L13 (equivariance and admissibility of the local square flip and sequential flips under integral vertex elements), L14 (moving arguments of the flat tensor at column vertices by measure-preserving affine step changes and $VW=1$ phase cancellation in the $\mathrm{ordL}$-filtration), L15 (local invariance and transformation laws of unfolding terms at all five vertex types), transition paragraph defining $\mathbf f^{\mathsf d}$, $\mathbf f^{X,k}$, $\mathrm{Pr}_\tau$, and L16 (the four product identities `(PI_X)` for (a)--(d)). Updated proof of L5 to cite L16; item (B) removed.
- (C) product identity `(PI_0)` of `res:P6.S7.R21.L5`~(e) (first row vertex $V_{0,m}$ with level character $\chi_t$): kind 4, WRITTEN.
  Lean read:
  * Definitions read: `GlobalTheory.FirstRowVertex.rowShift0`.
  * PROOF-READ: `GlobalTheory.FirstRowEndLaw.flips_law`, `given_law_at`, `Tflip_law`, `square_identity_reduction`, `GlobalTheory.FirstRowShift.rowShift0_model`, `GlobalTheory.FirstRowScalar.vac_scalar`, `chi_mul_endLam`, `levFn_mul_endLamAt`, `scalar_of_is`, `GlobalTheory.FirstRowTermLaw.datum_law`, `moved_law`, `law_gen`, `lift_splits_locally`, `GlobalTheory.FirstRowDatum.first_coefficient_datum_law`.
  * STATEMENT-READ: `GlobalTheory.T.twist_first_coefficient_law`, `GlobalTheory.T.leading_coefficient_term_law_theta`, `GlobalTheory.T.endomorphism_law_from_first_row_twist`, `GlobalTheory.T.twist_firstRow_scalar_multiple`, `GlobalTheory.FirstRowScalar.endLamAt_eq`, `GlobalTheory.T.firstRowArgument_conjugateMove_left_mul_inv_component`.
  * Action: Added L17 (the product identity `(PI_0)` at the first row vertex $V_{0,m}$, combining `res:P6.S6.R10c`~(a) for `SumOKK`, L12 and L11 for the vacuum/place-model scalar $c$, L13~(b) to transfer the initial-stage eigenvalue $\lambda_{t,w}(\kappa_w)$ through the $m^2$ flips to $T_{\mathrm{flip}}$, L15~(e) for the local unfolding-term transformation law, and $\chi_t(\mathsf u)\prod_w\lambda_{t,w}(\kappa_w)=1$). Updated proof of L5~(e) to cite L17; removed `res:P6.S7.R21.Ledger`.

Statement notes for the auditor:
- L11 (`GlobalTheory.SplitLinear.om_model_of_base`): exact match to the Lean signature for arbitrary adelic $(g,h)\in G_S(\A)\times G_T(\A)$, `a*a=a`, `infPart D a = 0`, `latO` with `fun _ => True`, `halfInd a Λ_W = 1_{Λ_W ∩ eW}`, `actO S T g⁻¹ h⁻¹ x = h⁻¹xg = (g,h)^{-1} · x`, and `IsSBHalf`.
- L12 (`GlobalTheory.T.weilLatticeVacuum_eq_prod_splitPlace_factors`): exact match; `IsLatVac` is printed explicitly (fixed by $\mathrm H(2u)$ for $u\in\Lambda_W$ and $\mathrm H(u)$ for $u\in\Lambda_W\cap e'W$ for split idempotents $e'$, with no archimedean or norm assumptions); `splitFacO χS χT (detIdl e_w S g) (detIdl e_w T h) = χT(det_{e_w}(g))^{-1} χS(det_{e_w}(h))` with `det_{e_w}(g) = e_w det(g) + (1 - e_w)`.
- L13 (`GlobalTheory.T.splitThetaGrid_isAdmissible_flipTensor` for (a), `GlobalTheory.FirstRowEndLaw.flips_law` for (b)): exact match, including the Lean hypothesis that $J(X)$ is an open subgroup of $\GL_{\rk_\Gamma(X)}(\cO_{\mathsf k})$ for EVERY vertex $X\in\N^2$ and $e\ge 1$. Part (b) states both admissibility (iterated (a)) and the eigenvalue transfer (`flips_law`).
- L14 (`GlobalTheory.T.flatTensor_moveArguments_lastRow_vertex` for (a), `GlobalTheory.TopZeroFirst.flatTensor_moveEnd` for (b)): exact match, with $\mathsf s\ge 1$, $\abs{\det\kappa}=1$, $j+1<m$ in (a) and $m\ge 2$ in (b), and `colMove` ($x_j\mapsto\kappa^{-1}x_j$, $x_{j+1}\mapsto x_{j+1}\kappa$).
- L15 (`GlobalTheory.TopLevelInv.datum_colMove`, `GlobalTheory.TopZeroFirst.datum_end`, `GlobalTheory.FlatRowMove.flat_move`, `GlobalTheory.LastVertexLoc.datum_moved`, `GlobalTheory.FirstRowTermLaw.datum_law`): exact match for all five parts, including $J(m,j+1)\le\GL(\cO_{\mathsf k})$ in (a), $m\ge 2$ and $\eta$ unramified in (b), $J(m,m)\le\GL(\cO_{\mathsf k})$, $m\ge 1$ and $y_m=0$ with `ColMoved`/`RowMoved` unfolded in (d), and $m\ge 1$ in (e). In (c), `flat_move` applies to $g=\rho(\beta)$ because $g_{j+1,m}=1$ for $j+1<m$.
- L16 (`GlobalTheory.T.expansion_product_invariant_inner_vertex_level` for (a), `unfoldingExpansion_productFunction_fixed_by_Kplus` for (b), `expansionTensorSum_invariant_gridRowLevel` for (c), `productFunction_totalTensor_invariant_lastArrows` for (d)): exact match to all four signatures; the shared transition paragraph before L16 defines $\mathbf f^{\mathsf d}$, $\mathbf f^{X,k}$ (matching `movedCol`, `moveFirst`, `moveV`, `colShift`/`rowShift`, and `rowShift0` via `toPair`), and $\mathrm{Pr}_\tau$.
- L17 (`GlobalTheory.T.twist_first_coefficient_law`): exact match modulo eliminating the `SumOKK` hypothesis via `res:P6.S6.R10c`~(a) (stated in the first line of the proof), yielding the unconditional conclusion from `res:P6.S6.R10b.Inputs` (`ThetaLocalInputs`), just as in `res:P6.S7.R21`.
- `res:P6.S7.R21.L5`: printed statement unchanged; proof now complete without any Ledger remark.

### DELEGATED TO THE FORMALIZATION (third closing pass)
- `GlobalTheory.SplitFlip.Grid.pathAct`, `GlobalTheory.FunObj.flatTensor`, `GlobalTheory.FunObj.moved`, `GlobalTheory.FunObj.unfTerm`, `GlobalTheory.FunObj.locGrid`, `GlobalTheory.FunObj.GridChoice.term` — definitions read — explicit local unfolding definitions recalled in the text.
- `GlobalTheory.LatVac.latO_selfDual_approx_sign`, `GlobalTheory.LatFinMod.latO_finite_mod` — STATEMENT-READ — self-duality of $\Lambda_W$ under $\psi(\langle\cdot,\cdot\rangle)$ and finiteness of $\Lambda_W/k\Lambda_W$ from self-duality of $\Lambda_S,\Lambda_T$ and standard $\psi$.
- `GlobalTheory.SchrodSubst.placeModel_wave`, `GlobalTheory.SplitLinear.om_model_of_base`, `GlobalTheory.LastVertexTensor.om_model` — STATEMENT-READ / PROOF-READ / PROOF-READ — wave evaluation $T_m(w_{x,y})=\mathrm H(x)\mathrm H(y)f_0$ and transport proof of L11 (argument printed).
- `GlobalTheory.VacStabFixed.vacFixedAt`, `GlobalTheory.LevelClosure.mem_of_isClosed`, `GlobalTheory.LatStabScalar.om_fixed` — PROOF-READ / STATEMENT-READ / PROOF-READ — base case of L12 from `res:A.5.18`~(a) and density of single-place finite points (argument printed).
- `GlobalTheory.SplitHecke.om_eq_smul_sum`, `GlobalTheory.VacStabFixed.om_split_halves`, `GlobalTheory.LatStabScalar.om_locPart_pair`, `GlobalTheory.LatStabScalar.om_eq_prod_splitFac` — STATEMENT-READ / PROOF-READ / PROOF-READ / PROOF-READ — inductive step of L12 from the splitting law and unitarity (argument printed).
- `GlobalTheory.T.partialFourierSum_firstBlock_blockDiagonal`, `GlobalTheory.T.primitiveFrameDatum_blockSubstitution`, `GlobalTheory.T.inversePartialFourierSum_comp_fromBlocks`, `GlobalTheory.SquareFlipCols.squareFlip_blockDiag_cols` — STATEMENT-READ (x3) / PROOF-READ — column-block equivariance of $\mathcal F_{D_1,e}$, $\mathcal A$, $\mathcal F^{-1}_{D_2,e}$ and $\mathrm{sq}$ in Step 1 of L13 (argument printed).
- `GlobalTheory.T.frameTestFunction_transpose_integralGL_mul_eq_char`, `GlobalTheory.T.sum_quotientIntegerMatrices_invariant_integralGL_mul_left`, `GlobalTheory.SquareFlipRows.squareFlip_one_rows` — STATEMENT-READ (x2) / PROOF-READ — row-block equivariance of $\mathcal A$, $\mathcal F^{-1}_{D_2,e}$ and $\mathrm{sq}$ in Step 1 of L13 (argument printed).
- `GlobalTheory.FlipAdm.edgeFactor_square`, `GlobalTheory.FlipAdm.pathAct_flipTensor`, `GlobalTheory.FlipAdm.isAdmissible_flip`, `GlobalTheory.FirstRowEndLaw.flips_law` — PROOF-READ — edge-factor square identity, flip commutation, admissibility, and induction in Steps 2--3 of L13 (argument printed).
- `GlobalTheory.T.periodStep_inv_mul_point_shape`, `GlobalTheory.T.valuation_det_stageVariables_embedGL_eq_one`, `GlobalTheory.T.fourierJacobiStep_leftChange_measurePreserving`, `GlobalTheory.T.stepPoint_mul_periodUnipotent_GL_measurePreserving` — STATEMENT-READ (with `GlobalTheory.StepLeft.left_change` PROOF-READ) — shape and measure-preserving affine change of variables on a single step in Step 1 of L14 (argument printed).
- `GlobalTheory.T.fourierJacobiPhase_adjacentSteps_invariant_vertex`, `GlobalTheory.T.fourierJacobiPhase_adjacentInnerSteps_invariant`, `GlobalTheory.TopLevelInv.phase_eq_of_lastMove`, `GlobalTheory.TopLevelInv.FlatStep.flatTensor_moveArgs_mulSingle`, `GlobalTheory.TopZeroFirst.flatTensor_moveEnd` — STATEMENT-READ (x2, with `GlobalTheory.PhaseStep` PROOF-READ) / PROOF-READ (x3) — phase invariance via $VW=1$ and change of variable in Steps 2--3 of L14 (argument printed).
- `GlobalTheory.TopLevelInv.exists_of_mem_symPr`, `GlobalTheory.TopLevelInv.prod_edgeFactor_col`, `GlobalTheory.TopLevelInv.datum_colMove`, `GlobalTheory.TopZeroFirst.prod_edgeFactor_end`, `GlobalTheory.TopZeroFirst.datum_end`, `GlobalTheory.FlatRowMove.flat_move`, `GlobalTheory.LastVertexLoc.prod_edgeFactor_last`, `GlobalTheory.LastVertexLoc.datum_moved`, `GlobalTheory.FirstRowTermLaw.datum_law` — PROOF-READ — edge-factor bookkeeping and local datum laws of L15~(a)--(e) (argument printed).
- `GlobalTheory.FunObj.GivenAdm.givenStage_isAdmissible`, `GlobalTheory.TopLevelInv.isAdmissible_Tflip` — PROOF-READ — admissibility of initial stage and $T_{\mathrm{flip}}$ from L13~(a).
- `GlobalTheory.T.truncatedConjugate_fixes_standardVacuum_topPair`, `GlobalTheory.T.offPlacePart_fixes_standardVacuum`, `GlobalTheory.T.detIdele_conjugatedTopPoint_eq_prod_local`, `GlobalTheory.SplitLinear.law_orth`, `GlobalTheory.T.weil_conj_level_moves_vacuum_by_character`, `GlobalTheory.T.weilAction_moves_standardVacuum_topNode_eq_char_smul`, `GlobalTheory.T.unfoldingColumnArgs_movedPoint_conj_atPlace`, `GlobalTheory.TopLevelInv.local_invariant`, `GlobalTheory.ExpansionInvariance.product_invariant` — STATEMENT-READ / PROOF-READ (underlying `OffPartVac`, `TopLevelInv`, `SplitLinear`, `ExpansionInvariance` PROOF-READ) — vacuum/model reduction and local product invariance of L16~(a) (argument printed).
- `GlobalTheory.TopZeroFirst.om_first_vac`, `GlobalTheory.TopZeroFirst.exists_end_lift`, `GlobalTheory.TopZeroFirst.given_end`, `GlobalTheory.TopZeroFirst.tflip_end`, `GlobalTheory.TopZeroFirst.product_invariant` — PROOF-READ — base top vertex steps of L16~(b) (argument printed).
- `GlobalTheory.RowVacScalar.vacScalar_eq_prod`, `GlobalTheory.T.vacuum_scalars_eq_product_edge_factors_row`, `GlobalTheory.RowMoveAt.rowAt_move`, `GlobalTheory.RowVertexInv.sum_prod_moveV_eq`, `GlobalTheory.RowVertexInv.sum_prod_scale_movFn_eq` — PROOF-READ / STATEMENT-READ (x2) / PROOF-READ (x2) — inner row vertex steps of L16~(c) (argument printed).
- `GlobalTheory.LastVertexLoc.col_scalar`, `GlobalTheory.LastVertexLoc.row_scalar`, `GlobalTheory.LastVertexLoc.sum_prod_moved_eq`, `GlobalTheory.LastVertexTensor.productFn_invariant` — PROOF-READ — corner pair steps of L16~(d) (argument printed).
- `GlobalTheory.FirstRowShift.rowShift0_model`, `GlobalTheory.FirstRowScalar.vac_scalar`, `GlobalTheory.T.firstRowArgument_conjugateMove_left_mul_inv_component`, `GlobalTheory.FirstRowEndLaw.given_law_at`, `GlobalTheory.FirstRowScalar.endLamAt_eq`, `GlobalTheory.FirstRowEndLaw.Tflip_law`, `GlobalTheory.FirstRowScalar.chi_mul_endLam`, `GlobalTheory.FirstRowScalar.scalar_of_is`, `GlobalTheory.FirstRowTermLaw.law_gen`, `GlobalTheory.FirstRowDatum.first_coefficient_datum_law` — PROOF-READ (except `firstRowArgument_conjugateMove_left_mul_inv_component` and `endLamAt_eq` STATEMENT-READ) — first row vertex steps of L17 (argument printed).


## REFEREE 3

Independent blind-unfolding Pass 3 audit (6 Dec 2026). Private blind unfolding notes written to `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P6_S7_d/blind_lean_notes.md` strictly before reading `P6_S7_d.tex`, `P6_S7_d.closure.md`, or `CLOSURE (PASS 3)` above.

Mechanical diff & reference checks:
- `diff_changed_labels.py P6_S7_d`: Ledger remarks `1 -> 0` (`res:P6.S7.R21.Ledger` removed), 0 deleted non-Ledger labels, 0 lost `\Origin`/`\Lean` lines, 7 added results (`res:P6.S7.R21.L11`..`L17`), 1 proof-rewritten result (`res:P6.S7.R21.L5`), 8 numbered results audited.
- Verified all 90 `\LeanRef` entries (after repair) and all 66 `\Lean`-line names in lines 746--1105 exist in `decls.sqlite` (0 missing), all 24 unique `\cref` targets exist in `P6_S7_d.tex` or `label_index.tsv`, and zero references to `res:P6.S7.R21.Ledger` dangle in any non-generated section file.

Per finding (Lean declarations read; changes made):
- **Statement audit (`res:P6.S7.R21.L11`--`L17`, `res:P6.S7.R21.L5`)**:
  * STATEMENT-READ (with full field-by-field unfolding of supporting structures/predicates `IsWeilDatumO`, `IsThetaFunO`, `IsPlaceModel`, `IsSBHalf`, `halfInd`, `latO`, `IsLatVac`, `IsSelfDualC`, `splitFacO`, `actO`, `heisO`, `symplO`, `IsSplitIdem`, `IsIdemAt`, `idemAt`, `detIdl`, `detAt`, `CharUnramAt`, `Grid`, `PiLocalization₂`, `PiLocalization₂.IsAdmissible`, `PassesThrough`, `CondLE`, `HasConductor`, `IsUnif`, `Assignment`, `squareFlip`, `invT`, `flatTensor`, `symN`, `symPr`, `toFrame`, `embX`, `colMove`, `Reps`, `Cosets`, `UnfTerm`, `unfTerm`, `GridData`, `GridData.Weil`, `GridChoice`, `Std`, `Normal`, `FinDatum`, `IsExpansion`, `movedCol`, `pairPts`, `ThetaLocalInputs`, `SumOKK`, `Big`, `HidaSetting`, `Choice`, `levEnv`, `LevCh`, `firstIx`, `rowShift0`, `ColMoved`, `RowMoved`, `moveFirst`, `moveV`, `colShift`, `rowShift`):
    `GlobalTheory.SplitLinear.om_model_of_base`, `GlobalTheory.T.weilLatticeVacuum_eq_prod_splitPlace_factors`, `GlobalTheory.T.splitThetaGrid_isAdmissible_flipTensor`, `GlobalTheory.FirstRowEndLaw.flips_law`, `GlobalTheory.TopLevelInv.isAdmissible_flips`, `GlobalTheory.T.flatTensor_moveArguments_lastRow_vertex`, `GlobalTheory.TopZeroFirst.flatTensor_moveEnd`, `GlobalTheory.TopLevelInv.datum_colMove`, `GlobalTheory.TopZeroFirst.datum_end`, `GlobalTheory.FlatRowMove.flat_move`, `GlobalTheory.LastVertexLoc.datum_moved`, `GlobalTheory.FirstRowTermLaw.datum_law`, `GlobalTheory.T.expansion_product_invariant_inner_vertex_level`, `GlobalTheory.T.unfoldingExpansion_productFunction_fixed_by_Kplus`, `GlobalTheory.T.expansionTensorSum_invariant_gridRowLevel`, `GlobalTheory.T.productFunction_totalTensor_invariant_lastArrows`, `GlobalTheory.T.twist_first_coefficient_law`, `GlobalTheory.T.normalisedKernelExpansionSum_levelInvariant`, `GlobalTheory.FirstRowLaw.first_row_invariant_under_twist`.
  * Verdicts before repair: 6 `EXACT` (`L11`, `L12`, `L13`, `L14`, `L17`, `L5`), 2 `DEVIATION` (`L15`, `L16`), 0 `WRONG`, 0 `NOT CHECKED`.
  * Changed in `P6_S7_d.tex`: added explicit `j \in \N` quantifier in `res:P6.S7.R21.L15`~(a),(c) and `res:P6.S7.R21.L16`~(a),(c), and explicitly quantified `x,x' \in \mathrm{ColArgs}(\Gamma)` in `res:P6.S7.R21.L15`~(d).
- **P1 (`res:P6.S7.R21.L11` proof, major)**:
  * PROOF-READ: `GlobalTheory.SplitLinear.om_model_of_base`, `GlobalTheory.SplitLinear.wave_act`, `GlobalTheory.SchrodSubst.placeModel_wave`.
  * Changed in `P6_S7_d.tex`: introduced explicit notation `$B(u,v)=\operatorname{tr}_{\A_E/\A}(\xi_0\,\mathrm h(u,v))$` for the full alternating form of `res:A.5.14` (twice the half-form of `res:P6.S3.R01`~(8)); corrected the wave definition from `$\psi(\langle z,y\rangle)\,\mathbf 1_{\Lambda_e}(z+x)$` to `$w_{x,y}(z)=\psi(B(z+x,y))\,\mathbf 1_{\Lambda_e}(z+x)$` and its transformed formula to `$w_{x,y}((g,h)^{-1}\cdot z)=\psi(B(z+(g,h)\cdot x,(g,h)\cdot y))\,\mathbf 1_{\Lambda_e}((g,h)^{-1}\cdot(z+(g,h)\cdot x))$`; noted that `$\mathrm H(y)f_0$` is a theta function because `$y\in\bar eW$` has zero archimedean component.
- **P2 (`res:P6.S7.R21.L13` proof Step 1, major)**:
  * PROOF-READ: `GlobalTheory.FFunLeftInv.fFun_transpose_mul_of_mem_KO`, `GlobalTheory.SquareFlipCols.squareFlip_blockDiag_cols`, `GlobalTheory.SquareFlipRows.squareFlip_one_rows`, `GlobalTheory.FlipAdm.isAdmissible_flip`, `GlobalTheory.FlipAdm.pathAct_flipTensor`, `GlobalTheory.FlipAdm.edgeFactor_square`, `GlobalTheory.FirstRowEndLaw.flips_law`.
  * Changed in `P6_S7_d.tex`: fixed backwards matrix product `$h_1=h\,\operatorname{diag}(u^{-1},1)$` to `$h_1=\operatorname{diag}(u^{-1},1)\,h$` in Step 1 of `res:P6.S7.R21.L13`.
- **P3 (`res:P6.S7.R21.L16` proof preamble & `res:P6.S7.R21.L17` proof, major)**:
  * PROOF-READ: `GlobalTheory.FunObj.cosExp`, `GlobalTheory.FunObj.depthAt`, `GlobalTheory.FunObj.GivenAdm.givenStage_isAdmissible`, `GlobalTheory.TopLevelInv.isAdmissible_Tflip`, `GlobalTheory.FirstRowEndLaw.Tflip_law`, `GlobalTheory.FirstRowEndLaw.given_law_at`, `GlobalTheory.FirstRowScalar.vac_scalar`, `GlobalTheory.FirstRowScalar.chi_mul_endLam`, `GlobalTheory.FirstRowScalar.scalar_of_is`, `GlobalTheory.FirstRowDatum.first_coefficient_datum_law`.
  * Changed in `P6_S7_d.tex`: replaced the false depth `$d_w$` (which is `$0$` at `$w\in\mathcal Q_t\smallsetminus W_0$`, violating `$e\ge 1$` of `res:P6.S7.R21.L13`~(a) and under-bounding the conductor `$\varpi_w^1$` of `$\nu_{i,j}$`) with `$e_w=\max(d_w,1)\ge 1$` in the proof of `res:P6.S7.R21.L16`, and noted `at depth $e_w=\max(d_w,1)\ge 1$` in the proof of `res:P6.S7.R21.L17`.
- **P4 (`res:P6.S7.R21.L12` proof, minor)**:
  * PROOF-READ: `GlobalTheory.SplitHecke.exists_invariant_form'`, `GlobalTheory.SplitHecke.om_eq_smul_sum`, `GlobalTheory.LevelClosure.mem_of_isClosed`, `GlobalTheory.LatStabScalar.om_eq_prod_splitFac`, `GlobalTheory.LatStabScalar.om_fixed`, `GlobalTheory.LatStabScalar.om_locPart_pair`, `GlobalTheory.VacStabFixed.om_split_halves`, `GlobalTheory.VacStabFixed.vacFixedAt`.
  * Changed in `P6_S7_d.tex`: tightened the base-case closure phrasing (`every finite point lies in the closure of the subgroup generated by its single-place components`) and added the explicit linear-functional separation argument (`\LeanRef{GlobalTheory.SplitHecke.exists_invariant_form'}`) deducing `$\Delta=\omega(g_v,h_v)f-r\,\chi_T(\det_{e_w}(g))^{-1}\chi_S(\det_{e_w}(h))\,f=0$` from the splitting law on `$\bar e_w$`-Heisenberg-invariant functionals.
- **P5 (`res:P6.S7.R21.L16` proof parts (a),(b), minor)**:
  * PROOF-READ: `GlobalTheory.TopLevelInv.local_invariant`, `GlobalTheory.ExpansionInvariance.product_invariant`, `GlobalTheory.TopZeroFirst.product_invariant`, `GlobalTheory.TopZeroFirst.exists_end_lift`, `GlobalTheory.RowVertexInv.sum_prod_moveV_eq`, `GlobalTheory.LastVertexLoc.sum_prod_moved_eq`, `GlobalTheory.LastVertexTensor.productFn_invariant`, `GlobalTheory.FirstRowLevel.levRow_zero_le`.
  * Changed in `P6_S7_d.tex`: noted in (a) that `$g_{1-\varepsilon}$` acts trivially on `$eW$` (so `$\mathbf 1_{\Lambda_e}\circ(1,g_\varepsilon)^{-1}=\mathbf 1_{\Lambda_e}\circ(1,g)^{-1}$` and symmetrically), and stated `$\kappa_w\in\GL_{n_0}(\cO_w)$` explicitly in (b) alongside `$\kappa_w\equiv 1\pmod{\varpi_w^{d_w}}$`.
- **P6 (`res:P6.S7.R21.L15` & `res:P6.S7.R21.L16` statements, minor)**:
  * Recorded above under Statement audit; repaired in place.

Build after repair: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S7_d.tex" --name P6_S7_d_g`: OK, 42 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines in `main.log`, 0 overfull boxes > 10pt (max 9pt), 0 non-ASCII bytes, 100% CRLF preserved.


## REFEREE 4 (independent referee, 2026-12-09)

Scope: res:P6.S7.R21.L11 to res:P6.S7.R21.L17 (statement and proof), the recall paragraphs before L11 and L16, and the proof of res:P6.S7.R21.L5. Report: `reviews/closure/P6_S7_d.referee4.md`; scratch notes: `build/scratch_ref4_P6_S7_d/blind_lean_notes.md`.

- **R4-1 (`res:P6.S7.R21.L11`, statement, major, repaired)**:
  * STATEMENT-READ: `GlobalTheory.SplitLinear.om_model_of_base`, `Formalism.IndefR.Datum.IsPlaceModel`, `Formalism.IndefR.Datum.IsSBHalf`, `Formalism.IndefR.Datum.halfInd`, `Formalism.IndefR.Datum.latO`, `Formalism.IndefR.Datum.IsSelfDualC`, `Formalism.IndefR.Datum.IsWeilDatumO`, `Formalism.IndefR.Datum.IsThetaFunO`, `Formalism.IndefR.Datum.symplO`, `Formalism.IndefR.Datum.symplOH`, `Formalism.IndefR.Datum.heisO`, `Formalism.IndefR.Datum.actO`.
  * PROOF-READ: `GlobalTheory.SplitLinear.om_model_of_base`, `GlobalTheory.SchrodSubst.placeModel_wave`, `GlobalTheory.SplitLinear.wave_act`, `GlobalTheory.PlaceDatum.mem_waveSpan`, `GlobalTheory.LastVertexTensor.om_model`.
  * Finding: the e-place model of P6.S3.R01 (10) has the modulation law with the half pairing `<.,.>` of (8); `IsPlaceModel ψ (symplO S T) (heisO ψ S T) ...` uses the full form `symplO = 2 symplOH`. Changed in `P6_S7_d.tex`: the statement of L11 now defines the place model it uses (vacuum law, translation law for x in eW, modulation law with `psi(B(.,y))`, B = 2<.,.> the full form, for Phi Schwartz--Bruhat on the e-half). Request filed to P6_S3.
- **R4-2 (`res:P6.S7.R21.L12`, proof, minor, repaired)**:
  * STATEMENT-READ: `GlobalTheory.T.weilLatticeVacuum_eq_prod_splitPlace_factors`, `GlobalTheory.LatStabScalar.om_eq_prod_splitFac`, `Formalism.L2.NTheta.IsIdemAt`, `GlobalTheory.RowVacScalar.idemAt`, `GlobalTheory.RowVacScalar.detIdl`, `GlobalTheory.VecInv.detAt`, `GlobalTheory.IndefiniteRowSideFullHecke.UnramifiedCharacter.CharUnramAt`, `Formalism.L2.Theta.GfC`, `Formalism.IndefR.Datum.IsLatVac`.
  * PROOF-READ: `GlobalTheory.LatStabScalar.weilLatticeVacuum_placeSet_induction`, `GlobalTheory.LatStabScalar.om_fixed`, `GlobalTheory.LatStabScalar.om_locPart_pair`, `GlobalTheory.VacStabFixed.om_split_halves`; STATEMENT-READ: `GlobalTheory.VacStabFixed.vacFixedAt`, `GlobalTheory.LevelClosure.mem_of_isClosed`, `GlobalTheory.SplitHecke.exists_invariant_form'`.
  * Changed: averaging operators now `Σ_{k=0}^N H(ky)` with `H((N+1)y)φ=φ` (was `H(Ny)φ=φ`, off by one), telescoping identity written, commutation justified by isotropy of the conjugate half.
- **R4-3 (`res:P6.S7.R21.L13`, `res:P6.S7.R21.L14`, sound, no change)**:
  * STATEMENT-READ: `GlobalTheory.T.splitThetaGrid_isAdmissible_flipTensor`, `GlobalTheory.TopLevelInv.isAdmissible_flips`, `GlobalTheory.SplitFlip.Grid.PiLocalization₂.IsAdmissible`, `GlobalTheory.SplitFlip.Grid.IsAdmissible`, `GlobalTheory.SplitFlip.CondLE`, `GlobalTheory.SplitWeil.HasConductor`, `GlobalTheory.SplitFlip.IsUnif`, the `Grid` definitions (file RankEqCardIffExistsFrameMatrixFirstColumnBlock.lean lines 833-1085, read whole), `GlobalTheory.T.flatTensor_moveArguments_lastRow_vertex`, the FunObj definitions (FlatTensorVacuum.lean lines 1-330, read whole), `GlobalTheory.RootEx.Free`, `basePt`, `ch`, `N`, `embX` (SimpleSum.lean, read whole).
  * PROOF-READ: `GlobalTheory.FirstRowEndLaw.flips_law`, `GlobalTheory.SplitFlip.squareFlip` (definition), `GlobalTheory.SquareFlipCols.squareFlip_blockDiag_cols` (statement), `GlobalTheory.SquareFlipRows.squareFlip_one_rows` (statement), `GlobalTheory.FlipAdm.edgeFactor_square`, `GlobalTheory.FlipAdm.pathAct_flipTensor`, `GlobalTheory.FlipAdm.isAdmissible_flip` (statements), `GlobalTheory.TopLevelInv.FlatStep.flatTensor_moveArgs_mulSingle`, `GlobalTheory.TopZeroFirst.flatTensor_moveEnd`, `GlobalTheory.T.lastRowVertex_adjacentSteps_translate_frames`, `GlobalTheory.T.fourierJacobiPhase_adjacentInnerSteps_invariant`, `GlobalTheory.T.fourierJacobiPhase_adjacentSteps_invariant_vertex` (statements). Phase computation of L14 Step 2 redone entry by entry.
- **R4-4 (`res:P6.S7.R21.L15`, proof (a), minor, repaired)**:
  * STATEMENT-READ: `GlobalTheory.TopLevelInv.datum_colMove`, `GlobalTheory.TopZeroFirst.datum_end`, `GlobalTheory.FlatRowMove.flat_move`, `GlobalTheory.LastVertexLoc.datum_moved`, `GlobalTheory.LastVertexLoc.ColMoved`, `GlobalTheory.LastVertexLoc.RowMoved`, `GlobalTheory.FirstRowTermLaw.datum_law`, `GlobalTheory.SplitWeil.IsUnram`, `GlobalTheory.FunObj.unfTerm`, `GlobalTheory.FunObj.moved`, `GlobalTheory.FunObj.charFactor`.
  * Changed: the reason for the cancellation of the eta-factors (same vertex), not |det g|=1 (which removes the absolute-value factors).
- **R4-5 (`res:P6.S7.R21.L16`, proof preamble and (b), minor, repaired)**:
  * STATEMENT-READ: `GlobalTheory.T.expansion_product_invariant_inner_vertex_level`, `GlobalTheory.T.unfoldingExpansion_productFunction_fixed_by_Kplus`, `GlobalTheory.T.expansionTensorSum_invariant_gridRowLevel`, `GlobalTheory.T.productFunction_totalTensor_invariant_lastArrows`, `GlobalTheory.ExpansionInvariance.movedCol`, `GlobalTheory.RowVertexInv.moveV`, `GlobalTheory.TopZeroInv.moveFirst`, `GlobalTheory.LastVertexInv.colShift`, `GlobalTheory.LastVertexInv.rowShift`, `GlobalTheory.ChiGrid.GridData.toPair`, `GlobalTheory.FunObj.GridChoice.IsExpansion`, `GlobalTheory.FunObj.givenLevel`, `GlobalTheory.FunObj.locGrid`, `GlobalTheory.FunObj.GridChoice.term`, `GlobalTheory.FunObj.keepAt`, `GlobalTheory.FunObj.repsAt`, `GlobalTheory.FunObj.cosExp`, `GlobalTheory.FunObj.Good.locGrid_isGood`.
  * PROOF-READ: `GlobalTheory.ExpansionInvariance.product_invariant`, `GlobalTheory.TopLevelInv.local_invariant`, `GlobalTheory.TopLevelInv.isAdmissible_Tflip`, `GlobalTheory.TopLevelInv.omega_conj_vac_low`, `GlobalTheory.SplitLinear.law_orth`, `GlobalTheory.SplitLinear.law_place` (head); STATEMENT-READ: `GlobalTheory.T.weil_conj_level_moves_vacuum_by_character`, `GlobalTheory.T.truncatedConjugate_fixes_standardVacuum_topPair`, `GlobalTheory.T.offPlacePart_fixes_standardVacuum`, `GlobalTheory.T.detIdele_conjugatedTopPoint_eq_prod_local`, `GlobalTheory.T.unfoldingColumnArgs_movedPoint_conj_atPlace`, `GlobalTheory.ExpansionInvariance.vec_eq_model`, `GlobalTheory.RowVacScalar.vacScalar_eq_prod`, `GlobalTheory.T.vacuum_scalars_eq_product_edge_factors_row`, `GlobalTheory.LastVertexLoc.col_scalar`, `GlobalTheory.LastVertexLoc.row_scalar`, `GlobalTheory.RowMoveAt.rowAt_move`, `GlobalTheory.RowVertexInv.sum_prod_moveV_eq`.
  * Changed: preamble now gives the source of the conductor bound and of the unramifiedness of eta_w (`GlobalTheory.FunObj.Good.locGrid_isGood`), notes that the flips do not change the level family (`givenLevel` is `KO` at (i+1,j+1)), and cites res:P6.S7.R15.L5 (pointer `GlobalTheory.FunObj.flipStage_path_level` added); in (b) the false sentence "no flipped square has corner (m,0)" replaced by the hypothesis actually needed by L13 (b) (`(∀ x ∈ l, g x = 1)`).
- **R4-6 (`res:P6.S7.R21.L17`, proof, minor, repaired)**:
  * STATEMENT-READ: `GlobalTheory.T.twist_first_coefficient_law`, `GlobalTheory.RowClaim.SumOKK`, `GlobalTheory.FirstRowVertex.rowShift0`, `GlobalTheory.FirstRowVertex.firstIx`.
  * PROOF-READ: `GlobalTheory.FirstRowDatum.first_coefficient_datum_law`, `GlobalTheory.T.leading_coefficient_term_law_theta`, `GlobalTheory.FirstRowTermLaw.lift_splits_locally`; STATEMENT-READ: `GlobalTheory.T.endomorphism_law_from_first_row_twist`, `GlobalTheory.FirstRowTermLaw.law_gen`, `GlobalTheory.FirstRowScalar.chi_mul_endLam`, `GlobalTheory.FirstRowScalar.endLamAt_eq`, `GlobalTheory.FirstRowEndLaw.Tflip_law`, `GlobalTheory.FirstRowEndLaw.given_law_at`, `GlobalTheory.FirstRowScalar.vac_scalar`, `GlobalTheory.FirstRowScalar.scalar_of_is`, `GlobalTheory.FirstRowShift.rowShift0_model`.
  * Changed: the same false "corner" sentence (square (0,m-1) has (0,m) as a corner) replaced by the condition of L13 (b).
- **R4-7 (`res:P6.S7.R21.L5`, proof, sound, no change)**: diffed against `build/before_pass3/P6_S7_d.tex`; STATEMENT-READ: `GlobalTheory.T.normalisedKernelExpansionSum_levelInvariant`, `GlobalTheory.FirstRowLevel.levRow_zero_le`; the reductions to L16, L17 checked (index shift, hypotheses, linearity in w').
- Ledger: none in the file before or after; items (B), (C) of the removed res:P6.S7.R21.Ledger are proved by L11-L17; nothing restored.

Build after repair: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S7_d.tex" --name P6_S7_d_ref4`: OK, 43 pages, 0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt (max 9pt), 140 undefined references (all to labels of other files, all in `label_index.tsv`), 0 non-ASCII bytes, CRLF kept (1335 lines), all 116 Lean names of lines 746-1110 in the declaration index.
