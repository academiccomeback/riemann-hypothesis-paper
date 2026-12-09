# Referee Review of `P5_S2_b.tex` (Part V, Section 2, Chunk 2 of 2: `P5.S2.R16`--`P5.S2.R28`)

## STATEMENT AUDIT

| id | first Lean root | verdict | what differed |
|---|---|---|---|
| `P5.S2.R16` | `GlobalTheory.Branching.eq_zero_of_vanish_unitaryGroup` | EXACT | — (covers (a); (b) matches `rowAct_mem_of_unitary_stable` with reserved $k$ renamed $M$, and (c) matches `intertwining_gl_of_unitary`) |
| `P5.S2.R17` | `GlobalTheory.Branching.isIrreducible_smallRep_unitary` | EXACT | — (covers (a); (b) matches `intertwining_unitary_eq_zero` and `exists_ne_zero_map_eq_zero_of_weight_ne`) |
| `P5.S2.R18` | `GlobalTheory.Branching.exists_intertwining_ne_zero` | EXACT | — |
| `P5.S2.R19` | `GlobalTheory.Branching.finrank_le_finrank_directSum_below` | EXACT | — (finiteness of $\mathcal B(\lambda)$ matches `GlobalTheory.Branching.finite_below`) |
| `P5.S2.R20` | `GlobalTheory.Branching.branchesAlong_of_irreducible` | EXACT | — (dual $\Hom$-direction matches `comult_of_irreducible`; $\GL_{\mathsf n}(\C)$ and $\U(\mathsf n)$ cases match `branchesAlong_all`, `comult_unitary`) |
| `P5.S2.R21` | `gelfand_tsetlin_branching` | EXACT | — (`PI.GTBranch` uses maps $\C[M_{\mathsf n}]\to\C[M_N]$ preserving $\nabla_{\C}$ whereas text restricts domain/codomain to $\nabla_{\C}(\mu)\to\nabla_{\C}(\lambda)$, mathematically equivalent by linear projection/extension; (a) matches `PI.HwIrred` / `highest_weight_irreducible`) |
| `P5.S2.R22` | `PI.WSF.schurFock_of` | EXACT | — (`PI.SchurFock` writes `.re` on $\langle S,S\rangle_\lambda$, superfluous since $\langle S,S\rangle_\lambda\in\R_{\ge0}$) |
| `P5.S2.R23` | `Formalism.BasicNotions.factDelDualNabla` | EXACT | — |
| `P5.S2.R24` | `PI.WGL.numbers_dominant_large` | EXACT | — ((c) matches `PI.WGL.scalar_vanishing_criterion`; Lean `a,b` renamed $\alpha_i,\beta_i$ to avoid C.1 reserved letters) |
| `P5.S2.R25` | `PI.WGL.xi_coefficient_facts` | EXACT | — (`PI.WGL.XiFacts` states $\xi_{\lambda,\sigma}\in\nabla_{\C}(\lambda)$, while (a) states the stronger $\xi_{\lambda,\sigma}\in\nabla_{\Z}(\lambda)\subseteq\nabla_{\C}(\lambda)$, valid over $\Z$ and proved directly) |
| `P5.S2.R26` | `PI.WGL.capelli_scalar_identity` | EXACT | — (`PI.WGL.CapelliZ` quantifies over maps $\C[M_{\mathsf n}]\to\C[M_N]$ preserving $\nabla_{\C}$ whereas (b) states $\nabla_{\C}(\mu)\to\nabla_{\C}(\lambda)$, equivalent by linear extension) |
| `P5.S2.R27.L1` | `PI.WGL.tuple_decomposition_formula` | EXACT | — (`TupleCore` states $\exists J_0$, while (d) specifies $I^{\mathrm{std}}$ matching `PI.WGL.LTB.top_component_formula`) |
| `P5.S2.R27.L2` | `PI.WGL.ioExists_of` | DEVIATION | Part (b)(ii) omits the interlacing hypothesis ($\mu$ interlaces $\lambda$) present in Lean's `PI.WGL.EqvRowWt` (`LiftDefs.lean:35`) and `PI.WGL.EqvLast` (`LiftDefs.lean:41`). Without interlacing, $\operatorname{ds}(\mu)-\operatorname{ds}(\lambda)$ and $\deg_N(\lambda,\mu)$ can be negative integers, so $\widetilde\omega$ need not lie in $\N^N$ when $\varphi=0$ (Lean's `dLast` and `liftWt` use `.toNat`, truncating negatives to $0$). |
| `P5.S2.R27` | `PI.WGL.liftMod_of` | EXACT | — |
| `P5.S2.R28` | `Formalism.L2.DIV.BrJ.branching_interlacing_pairs` | EXACT | — (minor quantifier-scope polish recommended in (a) and (b) so $S\in\nabla_{\C}(\sigma)$ and $F\in\Delta_{\C}(\lambda)$ explicitly govern the equivariance clauses, not only the norm bound) |

---

## COMPLETENESS, RULES W1--W12, AND INITIAL BUILD

- **Completeness & file order**: All 13 units `P5.S2.R16`--`P5.S2.R28` of section 2 of `blueprint/results_part5.jsonl` are present in exact file order (with helper lemmas `P5.S2.R27.L1` and `P5.S2.R27.L2` immediately preceding `P5.S2.R27`), each with `\label{res:<id>}`, `\Origin{...}`, and `\Lean{...}` lines matching `results_part5.jsonl` (with the spurious index match `GlobalTheory.CompanionTheory.OmGlobTerm.capE` properly omitted from `R26`).
- **C.1 / W6 notation**: Zero reserved C.1 letters (`x`, `\varepsilon`, `b`, `a`, `m`, `k`, `t`, `n`, `f`, `r`, `o`, `q`, `d`, `u`, `u_0`, `j`) are reused in math mode; rank is $\mathsf n$; zero Lean identifiers appear outside `\Lean{...}` and `\LeanRef{...}`. British spelling and punctuation (no em dashes) are observed throughout.
- **Routine `\LeanRef` check**: All 24 `\LeanRef{...}` declarations and all 70 additional `\Lean{...}` declarations (94 unique symbols total) were verified via `rhq.py sig` / `rhq.py src`; every one exists and every `\LeanRef` is genuinely routine.
- **Ledger**: 0 Ledger remarks.
- **Initial build** (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P5_S2_b.tex" --name P5_S2_b_ref`):
  - `OK P5_S2_b_ref pages=22`
  - `undefined references (expected for other sections): 37 | undefined control sequences: 0 | multiply defined labels: 0 | overfull boxes > 10pt: 0 (max 0pt)`

---

## PRE-REPAIR TALLIES

- **Blockers**: 0
- **Majors**: 3 (`P5.S2.R18` false witness matrix in Step 5 proof; `P5.S2.R22` sesquilinearity reversal, wrong contragredient matrix, and $\bar c$ vs $c$ in proof; `P5.S2.R27.L2` statement deviation omitting interlacing in (b)(ii))
- **Wrong / deviating statements**: 1 (`P5.S2.R27.L2`)
- **Minors**: 6 units (`P5.S2.R16`, `P5.S2.R19`, `P5.S2.R21`, `P5.S2.R25`, `P5.S2.R26`, `P5.S2.R28`), plus minor proof issues noted inside `R18`, `R22`, `R27.L2`
- **Correct**: 6 units (`P5.S2.R17`, `P5.S2.R20`, `P5.S2.R23`, `P5.S2.R24`, `P5.S2.R27.L1`, `P5.S2.R27`)

---

## PER-UNIT REFEREE REPORT

### `P5.S2.R16` — Verdict: `minor`
- **Lean evidence**: `GlobalTheory.Branching.eq_zero_of_vanish_unitaryGroup` (`RowActCoefPolyAndUnitaryDense.lean:32-42`), `rowAct_mem_of_unitary_stable` (`IsIrreducibleSmallRepUnitary.lean:13-23`), `intertwining_gl_of_unitary` (`IntertwiningGlOfUnitary.lean:32-58`), `exists_poly_rowAct_coef` (`RowActCoefPolyAndUnitaryDense.lean:12-31`), `exists_coef_sqRep` (`IntertwiningGlOfUnitary.lean:20-31`), `Formalism.L2.Col.eq_zero_of_forall_unitary`, `eval_udv_eq_zero`, `exists_unitary_diag` (`PolyFn.lean:102-258`) — all PROOF-READ.
- **Findings**:
  - Statement is EXACT.
  - Proof of (a) and (b) is rigorous; all three `\LeanRef` pointers are verified and routine.
  - **Minor** (line 32, proof of (c)): Writes `"Extending \ell to \C[z_{p,l}]_{1\le p,l\le\mathsf n}, applying \textup{(b)} to h^{\mathsf T}\cdot_{\mathrm{row}}, and replacing variable z_{p,l} with z_{l,p}..."`. Statement (b) is about subspace invariance, not the polynomial-coefficient representation from the proof of (b) (`exists_poly_rowAct_coef`); moreover $P_1$ comes from extending $\ell\circ\varphi\in\nabla_{\C}(\mu)^\ast$ to $\C[z_{p,l}]$, whereas $P_2$ comes from extending $\ell\in\nabla_{\C}(\nu)^\ast$.
- **Exact fix**: In line 32, state explicitly that extending $\ell\circ\varphi\in\nabla_{\C}(\mu)^\ast$ and $\ell\in\nabla_{\C}(\nu)^\ast$ to $\C[z_{p,l}]_{1\le p,l\le\mathsf n}$, applying the polynomial-coefficient representation from the proof of (b) to $h^{\mathsf T}\cdot_{\mathrm{row}}$, and transposing variables $z_{p,l}\leftrightarrow z_{l,p}$ produces $P_1,P_2$.

### `P5.S2.R17` — Verdict: `correct`
- **Lean evidence**: `GlobalTheory.Branching.isIrreducible_smallRep_unitary`, `rowDivClosed_of_rowAct_stable`, `dualWeyl_le_of_rowDivClosed` (`IsIrreducibleSmallRepUnitary.lean:24-134`), `intertwining_unitary_eq_zero` (`BranchesAlongOfIrreducible.lean:50-57`), `exists_ne_zero_map_eq_zero_of_weight_ne` (`ExistsNeZeroMapEqZeroOfWeightNe.lean:51-97`), `Formalism.GradedWeylDivisibility.highest_weight_line` (`HWLine.lean:11-51`), `hwLine` (`FinalB.lean:16`), `Formalism.BasicNotions.factSqHighestWeight` (`RankBoundMonotoneInDimension.lean:1236-1276`), `Formalism.BranchingDeterminantCap.bs_dual_le_weyl` (`BranchScale.lean:53-61`) — all PROOF-READ.
- **Findings**: Statement is EXACT; every step in the 3-step proof (highest-weight line by Gaussian elimination on leading minors, row-height minimisation + R11 base change, upper unitriangular and diagonal testing) is rigorous and faithful to Lean; both `\LeanRef` pointers verified.

### `P5.S2.R18` — Verdict: `major`
- **Lean evidence**: `GlobalTheory.Branching.exists_intertwining_ne_zero` (`InitMinorNeZeroOfStrictMono.lean:55-157`), `genericDet_pow_mul` (`GenericDetPowMulHw.lean:46-53`), `AddColumn.add_column` (`ColAddGenRenameCastSucc.lean:55-82`), `Formalism.BranchingDeterminantCap.BranchMap` (`StatementW.lean:35-46`), `branchMap` (`DivFromPassageAndNorm.lean:32`), `branch_map_formula` and supporting lemmas (`BranchMap.lean:804-2644`), `xiB` (`StatementW.lean:22-26`), `GlobalTheory.Branching.xiB_ne_zero` (`InitMinorNeZeroOfStrictMono.lean:21-33`) — all PROOF-READ.
- **Findings**:
  - Statement is EXACT.
  - **Major** (line 120, Step 5): `"Evaluating at the 0--1 matrix with 1 at entries (\varrho_i(p),p) shows \xi_B\ne0"` is false as stated: for $i=\mathsf n$ and $p=\mathsf n$, $\varrho_{\mathsf n}(\mathsf n)=N\ne\mathsf n$, so entry $(\mathsf n,\mathsf n)$ is $0$, making $\det_{\mathsf n}$ vanish and hence $\xi_B=0$ whenever $\sigma_{\mathsf n}-\lambda_N>0$.
  - **Minor** (line 97, Step 3): `"writing G_{[\beta]}=z_{N,i}^\kappa Q_0 with z_{N,i} dividing Q_0 maximally (in fact Q_0 is free of z_{N,i} as \beta_i=\kappa)"` is self-contradictory; $Q_0$ is free of $z_{N,i}$ ($z_{N,i}^\kappa$ divides $G_{[\beta]}$ maximally).
  - **Minor** (line 97, Step 3): Cites `\cref{res:A.6.7}` for finite-dimensional $\mathfrak{sl}_2$ nilpotency $(E_{i+1,i}^{\mathrm{tot}})^\kappa G=0$, whereas `A.6.7` covers Capelli/Schur/Weyl branching and Lean (`bmD_nil`, `BranchMap.lean:1440-1476`) proves $(E_{i+1,i}^{\mathrm{tot}})^\kappa G=0$ directly by commutator induction.
  - **Minor** (line 114, Step 5): When peeling a block of size $s_1=\mathsf n$, clarify that $\lambda_{\mathsf n+1}=\lambda_N=0$ does not exceed anything, so blocks of size $\mathsf n$ are always left unlifted (size $\mathsf n$).
- **Exact fix**:
  1. Replace the witness matrix in line 120 with the $N\times\mathsf n$ $0$--$1$ matrix having $1$ at $(p,p)$ ($1\le p\le\mathsf n$) and at $(N,l)$ ($1\le l\le\mathsf n$) and $0$ elsewhere (at which $\det(z_{p,l})_{1\le p,l\le i}=\det I_i=1$ and each $\det(z_{\varrho_i(p),l})_{1\le p,l\le i}$ is lower unitriangular with determinant $1$, giving $\xi_B=1\ne0$).
  2. Fix line 97 to `"writing G_{[\beta]}=z_{N,i}^\kappa Q_0 where Q_0 is free of z_{N,i} (as \beta_i=\kappa)"` and prove $(E_{i+1,i}^{\mathrm{tot}})^\kappa G=0$ directly by the elementary commutator induction (following `bmD_nil`, from $[E_{i,i+1}^{\mathrm{tot}},E_{i+1,i}^{\mathrm{tot}}]=E_{i,i}^{\mathrm{tot}}-E_{i+1,i+1}^{\mathrm{tot}}$ and $(E_{i+1,i}^{\mathrm{tot}})^{\lambda_i+1}G=0$).
  3. Clarify $s_1=\mathsf n$ in line 114.

### `P5.S2.R19` — Verdict: `minor`
- **Lean evidence**: `GlobalTheory.Branching.finrank_le_finrank_directSum_below`, `finrank_nablaSq_eq_card` (`FinrankLeFinrankDirectSumBelow.lean:12-29`), `exists_ssIdx_injective` and `SsInj.exists_image` (`ExistsSsIdxInjective.lean:14-203`), `FiniteIntertwining.finite_below` (`FiniteIntertwining.lean:85-94`), `Formalism.GradedWeylDivisibility.StandardMonomialSpan` (`StatementA.lean:221-226`) — all PROOF-READ (except `StandardMonomialSpan` STATEMENT-READ).
- **Findings**:
  - Statement is EXACT.
  - **Minor** (line 138): Uses undefined notation `\mathrm{SSYT}_{\mathsf n}(\mu^\circ)` (never introduced in `P5_S2_a.tex` or `P5_S2_b.tex`). Also omits the $\mathsf n=0$ remark and omits the short verification that interlacing forces $M_{p,l}=0$ for $p<l$, whence $\mu_{\mathsf n}-\lambda_N=M_{\mathsf n,\mathsf n}\le\dots\le M_{1,1}$ (making $M'_{p,l}\in\N$ and interlaced with column sums $\mu^\circ$) and $\mu\in\mathcal B(\lambda)$.
- **Exact fix**: Replace `\mathrm{SSYT}_{\mathsf n}(\mu^\circ)` by explicit notation/terminology (the set of interlaced $\N$-matrices in $\N^{\mathsf n\times\mathsf n}$ of column sums $\mu^\circ$) and write out the three-line verification of $\mu\in\mathcal B(\lambda)$ and $M'_{p,l}\in\N$ (plus the trivial $\mathsf n=0$ case).

### `P5.S2.R20` — Verdict: `correct`
- **Lean evidence**: `GlobalTheory.Branching.branchesAlong_of_irreducible`, `comult_of_irreducible`, `comult_unitary`, `branchesAlong_all` (`BranchesAlongOfIrreducible.lean:17-129`), `BranchesAlong`, `Below`, `mult`, `sumRep` (`FiniteIntertwining.lean:82-121`), `GlobalTheory.nonempty_directSum_equiv_of_finrank_le` (`NonemptyDirectSumEquivOfFinrankLe.lean:103-129`), `GlobalTheory.IntertwinerSum.finrank_intertwiningMap_directSum` (`FinrankIntertwiningMapDirectSum.lean:68-104`) — all PROOF-READ.
- **Findings**: Statement is EXACT; proof (both citation to `A.6.7` Goodman--Wallach Thm.~8.1.1 and deduction from `R17`--`R19` + Schur's lemma) is rigorous and verified.

### `P5.S2.R21` — Verdict: `minor`
- **Lean evidence**: `gelfand_tsetlin_branching` (`GTBranch.lean:4-9`), `PI.HwIrred` (`HwIrred.lean:10-17`), `highest_weight_irreducible` (`HwIrred.lean:5-8`), `PI.GTBranch` (`GTBranch.lean:23-36`) — STATEMENT-READ / PROOF-READ (internal `Construction{A,B,C,D}.lean` noted parenthetically, matching `Origin C`).
- **Findings**:
  - Statement is EXACT.
  - **Minor** (line 182): Writing `"is the direct sum of images \varphi(\nabla_{\C}(\mu)) over \mu\in\mathcal B(\lambda)"` should name a specific non-zero equivariant map $\varphi_\mu\colon\nabla_{\C}(\mu)\to\nabla_{\C}(\lambda)$ per $\mu\in\mathcal B(\lambda)$ from `R20`~(a) so inclusion into the double sum in (b)(ii) is transparent; also $I_N+T\,e_{p,l}^{\mathsf T}$ is cleaner written $I_N+T\,e_{l,p}$ (transpose $I_N+T\,e_{p,l}$).
- **Exact fix**: Polish those two phrases in line 182.

### `P5.S2.R22` — Verdict: `major`
- **Lean evidence**: `PI.WSF.schurFock_of` (`SchurFockOf.lean:10-12`), `schur_fock` (`SchurFock.lean:5-6`), `PI.SchurFock` (`SchurFock.lean:10-14`), `PI.WSF.schurFock_of_steps` (`Assembly.lean:9-22`), `PI.WSF.evaluation_at_one` (`ConstructionA.lean:122-203`), `unitary_haar_measure` (`ConstructionB.lean:54-84`), `PI.WSF.schurOrth_of` (`ConstructionC.lean:45-215`), `Formalism.BasicNotions.roundAct`, `normFock` (`DataCoeff.lean:65-85`), `factNormFockUnitary` (`RankBoundMonotoneInDimension.lean:928-949`) — all PROOF-READ.
- **Findings**:
  - Statement is EXACT.
  - **Major** (lines 202--208): In Lean (`ConstructionC.lean:64,101`), Mathlib's `inner x y` is conjugate-linear in `x` and linear in `y`, whereas in the paper $\langle P,Q\rangle_\lambda$ is $\C$-linear in $P$ and conjugate-linear in $Q$. The proof copied Mathlib's conventions without flipping slots:
    1. Line 202 defines $T\in\End_{\C}(V)$ via $\langle TP,Q\rangle_\lambda = A(Q,P)$, which makes $T$ conjugate-linear instead of $\C$-linear; it must be $\langle TP,Q\rangle_\lambda = A(P,Q)$.
    2. Line 202 claims $U_0\cdot_{\mathrm{row}}$ is proportional to $(U_0^{\mathsf T})\star_\lambda$, whereas by `R15` $(U_0^{\mathsf T})\star_\lambda$ substitutes $(U_0^{\mathsf T})^{-1}Z = \overline{U_0}Z$; the correct operator is $(U_0^{\mathrm H})\star_\lambda$ (since $(U_0^{\mathrm H})^{-1}=U_0$).
    3. Lines 203 and 208 consequently carry $\bar c$ in $A(P,Q)=\bar c\langle P,Q\rangle_\lambda$ and $\bar c\dim_{\C}V=1$; with $\langle TP,Q\rangle_\lambda = A(P,Q)$ and $T=c\,\mathrm{Id}_V$, both become $c$ (no conjugate).
  - **Minor** (line 200): Briefly note that $\nabla_{\C}(\lambda)$ is row-weight graded (since column additions preserve row multidegrees) and closed under $E_{l,p}^{(s)}$, justifying $E_{l,p}^{(s)}(P_{[\lambda^\circ]})\in V$.
- **Exact fix**: Replace $\langle TP,Q\rangle_\lambda=A(Q,P)$ with $\langle TP,Q\rangle_\lambda=A(P,Q)$ (and verify $T$ commutes with $U_0\cdot_{\mathrm{row}}$ via left-invariance of $\mathrm{d}U$ and $\langle U_0\cdot_{\mathrm{row}}P,Q\rangle_\lambda=\langle P,U_0^{\mathrm H}\cdot_{\mathrm{row}}Q\rangle_\lambda$), replace $(U_0^{\mathsf T})\star_\lambda$ with $(U_0^{\mathrm H})\star_\lambda$, replace $\bar c$ with $c$ in lines 203 and 208, and add the one-phrase note on row-weight grading in line 200.

### `P5.S2.R23` — Verdict: `correct`
- **Lean evidence**: `Formalism.BasicNotions.factDelDualNabla` (`FactDelDualNabla.lean:75-76`), `FactDelDualNabla` (`DataCoeff.lean:126-130`), `factDelDualNabla_of` (`RankBoundMonotoneInDimension.lean:1277-1303`), `normFockQ` (`DataCoeff.lean:86-88`) — all PROOF-READ.
- **Findings**: Statement is EXACT; reduction to `P5.S2.R12`~(a) and `res:A.8.5` is exact.

### `P5.S2.R24` — Verdict: `correct`
- **Lean evidence**: `PI.WGL.numbers_dominant_large`, `scalar_vanishing_criterion` (`ConstructionNum.lean:10-37`), `zScalar`, `Numbers`, `ZScalarVanish` (`ZScalarVanish.lean:21-32`), `PI.GTNum.degZ_eq` (`NumMore.lean:92-100`), `interlacing_defect_eq_card` (`InterlacingDefectEqCard.lean:74-79`), `PI.cBr`, `cBd`, `Rset`, `D0`, `D1` (`GTDefs.lean:22-46`) — all PROOF-READ.
- **Findings**: Statement is EXACT; proof and both `\LeanRef` pointers are verified and routine.

### `P5.S2.R25` — Verdict: `minor`
- **Lean evidence**: `PI.WGL.xi_coefficient_facts` (`ConstructionXi.lean:10-21`), `XiFacts` (`ZScalarVanish.lean:33-43`), `PI.xi`, `PI.rowsZ` (`GTDefs.lean:36-43`), `XiA.rowsZ_strictMono` (`RowsZStrictMono.lean:74-82`), `XiB.teleM`, `nu_eq`, `xi_mem` (`EvalInitMinorNormLe.lean:21-280`), `XiU.det_sub_norm_le_one` (`MultisetProdNormLeOne.lean:72-103`) — all PROOF-READ.
- **Findings**:
  - Statement is EXACT.
  - **Minor** (line 278): The $\mathsf n=0$ ($N=1$) sentence checks $\xi_{\lambda,\sigma}=1$ and (d), leaving (a)--(c) and (e) for $\mathsf n=0$ unmentioned.
- **Exact fix**: Note explicitly in line 278 that for $\mathsf n=0$ ($N=1$), $\xi_{\lambda,\sigma}=1$ and (a)--(e) all hold immediately.

### `P5.S2.R26` — Verdict: `minor`
- **Lean evidence**: `PI.WGL.capelli_scalar_identity` (`Capelli2_2.lean:15-17`), `capScalar` (`IoPolDiagHw.lean:57-144`), `capE`, `capE_glRel` (`CapelliShift.lean:45-61`), `CapelliZ`, `capF`, `capZ`, `presRing`, `capZ_scalar`, `capelliZ_of` (`CapelliZ.lean:10-129`), `pol`, `deriv_rowGen`, `rowDiv_succ`, `pol_eq_rowDiv` (`CapelliOps.lean:12-119`), `eqv_pol` (`CapelliEqv.lean:82-163`), `Formalism.REAL.qdet`, `qminor`, `Tm` (`StatementE.lean:9-19`), `qDetCentral_of`, `quantumDetHighestWeight_holds` (`QuantumDetHighestWeightHolds.lean:68-108`) — all PROOF-READ. Also `GlobalTheory.CompanionTheory.OmGlobTerm.capE` (`CapMPull.lean:58-64`) STATEMENT-READ and confirmed spurious index collision.
- **Findings**:
  - Statement is EXACT.
  - **Minor** (line 330): Could briefly state why $E_{p,l}^{(1)}$ preserves $\nabla_{\Z}(\lambda)$ (row operations commute with column additions and preserve column degrees). All three `\LeanRef` pointers verified and routine.
- **Exact fix**: Add that brief justification in line 330.

### `P5.S2.R27.L1` — Verdict: `correct`
- **Lean evidence**: `PI.WGL.tuple_decomposition_formula` (`LiftTuple.lean:84-94`), `TupleCore` (`LiftDefs.lean:73-86`), `LTD.goodL_exists` (`LiftTupleD.lean:57-104`), `LTC.word_clause`, `LTC.polarization_of_constant` (`LiftTupleC.lean:67-121`), `LTB.mlift_std`, `LTB.top_component_formula` (`LiftTupleB.lean:111-441`), `LTF.Mlift_rowW` (`LiftTuple.lean:15-81`), `LTE.colWt_eq` (`LiftTupleE.lean:134-218`), `LTM.Mlift` (`LiftTupleM.lean:25-28`), `LTA.exp_lift`, `LTA.rowDiv_comb` (`LiftTupleA.lean:139-239`) — all PROOF-READ.
- **Findings**: Statement is EXACT; proof and all four `\LeanRef` pointers are verified and completely rigorous.

### `P5.S2.R27.L2` — Verdict: `major` (Statement `DEVIATION`)
- **Lean evidence**: `PI.WGL.ioExists_of` (`ConstructionIo.lean:12-14`), `ioExists_of'`, `io_fixed_up`, `io_torus_diag`, `capXi`, `capFacts_of` (`IoXiHw.lean:9-143`), `equivariant_divisibility` (`LiftEqvDiv.lean:110-120`), `equivariant_last_degree`, `equivariant_partial_weight` (`LiftEqvWt.lean:194-252`), `decomp_of` (`LiftDecomp.lean:43-89`), `fockDetect_of`, `Fock6.word_adj`, `Fock6.word_reduce`, `Fock6.eqv_word` (`LiftFock.lean:199-345`), `EqvDiv`, `EqvRowWt`, `EqvLast`, `Decomp`, `ZComm`, `FockDetect`, `liftWt`, `dLast` (`LiftDefs.lean:15-71`) — all PROOF-READ.
- **Findings**:
  - **Statement DEVIATION / Major** (lines 397--400): `EqvRowWt` (`LiftDefs.lean:35`) and `EqvLast` (`LiftDefs.lean:41`) both assume `Interlace h lam mu`, whereas `R27.L2`~(b) only assumes $\mu\in\Z^{\mathsf n}$ is dominant. Without interlacing, $\operatorname{ds}(\mu)-\operatorname{ds}(\lambda)$ and $\deg_N(\lambda,\mu)$ can be negative integers (while a polynomial's row weight must lie in $\N^N$; Lean's `.toNat` in `dLast` and `liftWt` silently truncates negatives to $0$). Part (b)(i) holds for any dominant $\mu$ (`EqvDiv` has no interlacing hypothesis), while (b)(ii) requires $\mu$ interlacing $\lambda$.
  - **Minor** (line 414): Writes $D=\operatorname{diag}(2,\dots,2,1)$ and then $D\cdot_\mu S$, applying an $N\times N$ matrix to $\cdot_\mu$ on $\GL_{\mathsf n}(\C)$; should distinguish $D_0=\operatorname{diag}(2,\dots,2)\in\GL_{\mathsf n}(\C)$ and $D=\mathrm{emb}_{\GL}(D_0)=\operatorname{diag}(2,\dots,2,1)$ (and similarly $D_c\in\GL_{\mathsf n}(\C)$).
  - **Minor** (line 424): Briefly note why $(E_{c,e}^{(\nu)})^\ast = E_{e,c}^{(\nu)}$ under the Fock form (via the monomial calculation of `R12`~(a), or Taylor expansion of $\mathrm{rowgen}_{c,e}$ with `R02`~(i)).
- **Exact fix**: Add `"Assume further that \mu interlaces \lambda in \textup{(ii)}"` (and note $\operatorname{ds}(\mu)\ge\operatorname{ds}(\lambda)$ for $\mathsf n\ge 1$, $\deg_N(\lambda,\mu)\ge0$, and $\widetilde\omega\in\N^N$) in `R27.L2`~(b), distinguish $D_0\in\GL_{\mathsf n}(\C)$ from $D=\mathrm{emb}_{\GL}(D_0)$ in line 414, and add the one-phrase justification for $(E_{c,e}^{(\nu)})^\ast = E_{e,c}^{(\nu)}$ in line 424.

### `P5.S2.R27` — Verdict: `correct`
- **Lean evidence**: `PI.WGL.liftMod_of` (`ConstructionLift.lean:15-19`), `liftMod_asm` (`LiftAsm.lean:128-300`), `LiftMod`, `OtherPart`, `IoExists`, `LastWeight` (`ZScalarVanish.lean:11-77`) — all PROOF-READ.
- **Findings**: Statement is EXACT (all bundled predicates `LiftMod`, `OtherPart`, `IoExists`, `LastWeight` unfolded); proof is complete and faithfully follows `liftMod_asm`.

### `P5.S2.R28` — Verdict: `minor`
- **Lean evidence**: `Formalism.L2.DIV.BrJ.branching_interlacing_pairs` (`BrJoint.lean:13-16`), `gTLower_of` (`GTLower.lean:7-9`), `PI.WGL.gTLower_of` (`GTLowerOf.lean:14-23`), `PI.WGL.gTLower_of_steps`, `ioIntegral_of` (`Assembly.lean:10-62`), `adjointBr_of` (`ConstructionAdj.lean:13-170`), `AdjBase.lean:1-187`, `SqActMemNabla.lean:1-99`, `brIntegral_of`, `BrInt.rat_of_pairings` (`ConstructionBrInt.lean:1-180`), `PI.IsIota`, `IsBr`, `IsTranspose`, `Branch` (`GTDefs.lean:47-87`) — all PROOF-READ; downstream callers `GlobalTheory.ColPeriodTies.boundAt_of_ties`, `BrPairLocal.finLocal`, `TrueBranch.ne_formula` STATEMENT-READ.
- **Findings**:
  - Statement is EXACT, with a **minor** quantifier-scoping polish: in (a), `"for all S\in\nabla_{\C}(\sigma)"` is currently placed only at the end of the norm bound, after $S$ already appeared in the two equivariance clauses; similarly in (b), `"for all F\in\Delta_{\C}(\lambda)"` appears only at the end of the norm bound.
  - **Minor** (line 517): When deriving $\norm{P}_\sigma^2\le K\norm{F}_\lambda^2$ from $\norm{P}_\sigma^4\le K\norm{P}_\sigma^2\norm{F}_\lambda^2$, note the trivial case $P=0$ before cancelling $\norm{P}_\sigma^2$.
- **Exact fix**: Move `"for all S\in\nabla_{\C}(\sigma)"` to the equivariance clauses in (a) and `"for all F\in\Delta_{\C}(\lambda)"` to the equivariance clauses in (b), and note $P=0$ vs $P\ne 0$ in line 517.
