# Statement audit, batch P13_a

Files:
- `E:/Riemann Hypothesis/paper/tex/sections/P13_S1.tex` (Part XIII, Section 1: units `P13.S1.R02`--`P13.S1.R10`, file order; unedited, LF)
- `E:/Riemann Hypothesis/paper/tex/sections/P13_S2_a.tex` (Part XIII, Section 2, chunk 1 of 3: units `P13.S2.R01`, `P13.S2.R04`, `P13.S2.R05`, `P13.S2.R10.L1`, `P13.S2.R10.L2`, `P13.S2.R10`; edited, LF)
- `E:/Riemann Hypothesis/paper/tex/sections/P13_S2_b.tex` (Part XIII, Section 2, chunk 2 of 3: units `P13.S2.R12.L1`--`P13.S2.R12.L6`, `P13.S2.R12`, `P13.S2.R03`, `P13.S2.R06`, `P13.S2.R07`; edited, CRLF)
- `E:/Riemann Hypothesis/paper/tex/sections/P13_S2_c.tex` (Part XIII, Section 2, chunk 3 of 3: unit `P13.S2.R13`; unedited, LF)
- `E:/Riemann Hypothesis/paper/tex/sections/P13_S3_a.tex` (Part XIII, Section 3, chunk 1 of 2: units `P13.S3.R01`--`P13.S3.R08`, with `R03.L1`, `R04.L1`, `R05.L1`, `R05a`, `R08.L1`--`R08.L4`; edited, CRLF)

Method: Every numbered result (`\label{res:<id>}`, excluding `.ledger`/`.rem` companion remarks) was checked against the first root on its `\Lean` line (`analysis/rhq.py sig/src/file`) and the underlying Lean structures and definitions under `lean-archive/lean/src`, checking quantifier ranges, totality conventions (`x/0 = 0`, `log 0 = 0`, `0^0 = 1`), edge cases (`N = 1`, `c = 0`, `p = 0`), fixed-letter reuse (`blueprint.md` C.1), and proof consistency.

Totals: **41** numbered results audited (`8` in `P13_S1.tex`, `6` in `P13_S2_a.tex`, `10` in `P13_S2_b.tex`, `1` in `P13_S2_c.tex`, `16` in `P13_S3_a.tex`); **29 EXACT** (including **6** printed in a stronger or more explicit form covered by their proofs); **12 DEVIATION** (`P13.S2.R01`, `P13.S2.R10`, `P13.S2.R12.L1`, `P13.S2.R12.L2`, `P13.S2.R12.L3`, `P13.S2.R12.L4`, `P13.S2.R12.L6`, `P13.S2.R12`, `P13.S2.R03`, `P13.S2.R13`, `P13.S3.R06`, `P13.S3.R07`); **0 WRONG**; **9** result statements corrected (`P13.S2.R10`, `P13.S2.R12.L1`, `.L2`, `.L3`, `.L4`, `.L6`, `P13.S2.R12`, `P13.S2.R03`, `P13.S3.R07`), plus non-statement fixes (`rem:P13.S2.R05.use`(b) in `P13_S2_a.tex`; proofs/Ledger remarks in `P13_S2_b.tex`; Conventions, `R03.L1`(c) proof, post-`\Lean` note on `P13.S3.R06`, and trailing remark on `P13.S3.R07` in `P13_S3_a.tex`). Fault-(c) statements `P13.S2.R01`, `P13.S2.R13`, and `P13.S3.R06` keep their abstract/split printed statements for downstream citations and proof completeness. **0** results need proof repair (`needs_proof_repair: []`). All three edited `.tex` files recompile cleanly with `0` undefined control sequences and `0` multiply defined labels; `P13_S1.tex` and `P13_S2_c.tex` are byte-identical to their `.orig.tex` backups.

## Summary table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P13.S1.R02 | `Formalism.BasicNotions.DivData` | EXACT | Matches `DivData`, `DV.{Iu,NprimeDef,RRDef,NuDef,hExpl6}`, `FamP`, and `DivX`; Conventions explicitly record singular-matrix inverse `$0$` and `$s_W$` denominator `$0$` | none |
| P13.S1.R03 | `Formalism.L2.Indef.DefBase` | EXACT | Matches `DefBase`, `DefSide` (`WF`, `Pos`, `Proviso`, `Types`), `DefCols`, `IndefData`, `ColData`, `IndefRows`, `IndefSide`, `IndefCols`, `IndefCoreR`; post-definition remark notes stronger `IndefColsR` | none |
| P13.S1.R04 | `Formalism.MainNotions.J.nprimeMu_at` | EXACT | `(a)` matches `nprimeMu_at`, `sg_eq_zero`, `sum_lwP_le_primes`, `sum_log_primes_le`, `sum_log_primeFactors_le`; `(b)` matches `linkMu_of_linkDIV` (notes span unused) | none |
| P13.S1.R05 | `Formalism.L2.G.ServJointF.perToVal2F` | EXACT (stronger in (d)) | `(a)`--`(c)` match `cutUp_of_stable`, `perToVal2F`, `val2AllAtRF`, `ColBrF.Tied`, `CutUp`; `(d)` matches `nu_into` / `nu_map_eq` under generalized $\cO_{\mathbb L}$-submodule hypotheses (covered by proof) | none |
| P13.S1.R07 | `Formalism.DivisionValues.quotient_metric_representation` | EXACT | `(a)` = `QuotMetricRep`/`quotient_metric_representation`; `(b)` = `CompNormAt`/`composition_norm_at_place`; `(c)` = `OpNormDual`/`operator_norm_dual` | none |
| P13.S1.R08 | `Formalism.DivisionValues.successive_minimum_log` | EXACT | `(a)` matches the `SPEC` step of `OperatorNormFrames.place_bound` (noted in `\Lean`); `(b)` matches `SminLog` / `successive_minimum_log` | none |
| P13.S1.R09 | `Formalism.DivisionValues.height_constant_first` | EXACT (stronger in (a)) | `(a)` matches `height_constant_first` / `HeightBoundConstant`, proving $p_v>0, \mathsf k_{i,v}>0$ from $B\ne 0$ to avoid $\log 0=0$; `(b)`--`(c)` match `ColChain`, `height_chain_atR` | none |
| P13.S1.R10 | `Formalism.DimensionVariation.sharp_norm` | EXACT (stronger in (d)) | `(a)`--`(c)` match `sharp_norm`, `CBHyp`, `SharpNorm`, `ChainCB`; `(d)` matches `nK_of_cb` while dropping the $\log 0=0$ convention via explicit $\mathrm{cb}(i,v)>0$ guard (discussed in trailing note) | none |
| P13.S2.R01 | `GlobalTheory.JetBlock.blockBound` | DEVIATION | Fault (c): 1st Lean root is the jet-operator specialization (`PaddedWittNormSquare.BlockBound`); printed statement is the 2nd root `Formalism.DimensionVariation.BlockBound` (already noted in `\Lean` and `rem:P13.S2.R01.ledger`) | none (kept; already documented) |
| P13.S2.R04 | `Formalism.BranchingDeterminantCap.StepDiiiRecord` | EXACT | Matches `StepDiiiRecord` / `stepDiiiRecord` (`(T1)`--`(T11)`, `(C1)`), with harmless C.1.6 totality positivity hypotheses $a>0, T\ge 1$ for real logarithms | none |
| P13.S2.R05 | `Formalism.L2.DIV.HtNums.le_hu` | EXACT | Statement matches `HtNums.le_hu` & `HeightS` (`(K6)` includes $0\le\omega_j$; $x\ge 1$ and $\nu_{j,\tau,i},\mathrm{vv}\ge 0$ follow C.1.6). Wait: `rem:P13.S2.R05.use`(b) falsely claimed Lean has no non-negativity hypothesis on $\omega_j$ | Statement unchanged; `rem:P13.S2.R05.use`(b) corrected so only $\nu_{j,\tau,i},\mathrm{vv}$ lack non-negativity in Lean and `(K6)` includes $0\le\omega_j$ |
| P13.S2.R10.L1 | `GlobalTheory.PlaceWeights.exists_weights` | EXACT (stronger in (b)) | `(a)` matches `exists_weights`, `sum_ind_placeUnder`, `sum_ind_algHom`, `finrank_eq_two_mul`; `(b)` matches `factorBounds_of_weights` generalized from `KerChain` to arbitrary sets/maps | none |
| P13.S2.R10.L2 | `GlobalTheory.KernelHalfS.kerSide_of_meansS` | EXACT | Matches `kerSide_of_meansS` (`(S1)`--`(S4)` and `(K1)`--`(K10)`); $0$-based $u^\delta_i$ in (S5) matches `P14.S4.D11` | none |
| P13.S2.R10 | `GlobalTheory.T.kernelHalf_chainNumbers_any_levelPrime` | DEVIATION | Fault (d) in the shared statement preamble `"The theta-kernel chain of a word"`: reused C.1 fixed letter $b$ (`b = e^{L_x}`, active in the same paragraph) for the member of $F_{m-1}$ (also in `rem:P13.S2.R10.ledger`) | Renamed member $b \mapsto \mathfrak b$ (4 occurrences in preamble, 1 in `rem:P13.S2.R10.ledger`) |
| P13.S2.R12.L1 | `Formalism.BranchingDeterminantCap.interlaceIdentities` | DEVIATION | Fault (a): printed required $N\ge 2$, whereas `InterlaceIdent`, `CapConst`, `WeylDimBound` quantify over `n : ℕ`, including $N = n + 1 = 1$ (empty sums $0$, empty products $1$, $(-1)^0=0^0=1$) | Lowered $N\ge 2$ to $N\ge 1$, added explicit $N=1$ convention to statement and $N=1$ case at start of proof |
| P13.S2.R12.L2 | `Formalism.BranchingDeterminantCap.xn_key` | DEVIATION (also stronger on $\varpi_l\in\mathbb R$) | Fault (a): printed required $c\ge 1$ and $1\le p\le c$, whereas `fock_pairing_initial_minor` takes `p ≤ n` with `r n : ℕ`, allowing $c=0$ and $p=0$ (and generalizes $\varpi_l$ from $\mathbb N$ to $\mathbb R$, proved in Steps 1--4) | Changed $c\ge 1$ to $c\ge 0$ and $1\le p\le c$ to $0\le p\le c$ with empty map/determinant/product convention for $p=0$; added $1\le p\le c$ in Step 1 and explicit $p=0$ sentences in Steps 3 & 4 |
| P13.S2.R12.L3 | `Formalism.BranchingDeterminantCap.xi_norm_bound` | DEVIATION | Fault (a): inherited $N\ge 2$ from `L1`, whereas `XiNorm` and `kap_bounds` quantify over `n : ℕ` ($N=1$ gives empty products $\mathrm{hw}_\lambda=\xi_{\lambda,\sigma}=\kappa_{\mathrm{Br}}=\mathrm{dw}=1$) | Inherits $N\ge 1$ from `L1`; added explicit $N=1$ sentence to statement and proof |
| P13.S2.R12.L4 | `GlobalTheory.BranchLogBound.one_position` | DEVIATION | Fault (a): inherited $N\ge 2$ from `L1`/`L3` (and proof asserted $A\ge N\ge 2$), whereas `one_position` holds for $N = n + 1 \ge 1$ (both sides $0$ at $N=1$) | Inherits $N\ge 1$; added $N=1$ sentence to statement and handled $N=1$ before $N\ge 2$ at start of proof |
| P13.S2.R12.L5 | `GlobalTheory.BranchMembers.lamTrue_lo` | EXACT | Matches `lamTrue`, `sgTrue`, `sgHC`, `interlace`, `bottomRank_sum_le_two_mul_totalRank`, `dOne_le_place` | none |
| P13.S2.R12.L6 | `GlobalTheory.BranchNorm.lastMapNorm` | DEVIATION | Fault (a): required $N\ge 2$, whereas `LastMapNorm` allows $N = n + 1 = 1$ (where `Br.SameShift` reads as $\lambda_{\rho,1}=0$, empty determinants/products/$\langle\mathrm{hw}_0,\mathrm{hw}_0\rangle=1$, $\mu_{\rho,0}:=0$, and $\mathrm{Br}_\vartheta=\mathcal A=\mathrm{id}$) | Lowered $N\ge 2$ to $N\ge 1$ with explicit $N=1$ / $M=0$ reading; added $N=1$ case at start of proof |
| P13.S2.R12 | `GlobalTheory.T.lastMapHalf_recNums_of_log_levelPrime_le` | DEVIATION | Trailing summary sentence overclaimed that the numbers satisfy `"the hypotheses of P13.S2.R04"` (`RecNums`/`StepDiiiRecord`), whereas `LastSide` encodes `(T1)`--`(T10)` with $\mathrm{ev}=0$, $0\le\log T$, and without $C_T\ge 0$, `(T11)`, `(C1)`, or record positivity bounds | Replaced trailing sentence so it specifies `(T1)`--`(T10)` of `P13.S2.R04` with $h_P=h^{\mathrm{last}}$ and $\mathrm{ev}=0$ (omitting $C_T\ge 0$, and with $0\le\log T$) |
| P13.S2.R03 | `GlobalTheory.ColRows.rowsU_of_colPins_alt` | DEVIATION | Fault (c): 1st Lean root is bundle form `RowsU`, printed is `RowsBody` (`rowsBody_of_kerTies`, already in `rem:P13.S2.R03.rem`(1)). Fault (d): reused $j$ for chain step alongside lift index $j$ in `(i)`, `(v)` (and Step 6); also `rem:P13.S2.R03.rem`(1) misnamed pulled-back lattice `N^0_u` as `N_u` | Kept `RowsBody` form; renamed chain-step index $j\to i$ in `(i)`, `(v)`, and Step 6; corrected `\Nu u` $\to$ `\Nzero u` in `rem:P13.S2.R03.rem`(1) |
| P13.S2.R06 | `Formalism.L2.DIV.exists_cu` | EXACT | Statement matches `exists_cu`, `htMap_le_of_bound`, `hTie_of`, `HtNums.le_hu`; proof collided step $j$ (`K_j,t_j,k_{j,v}`) with lift $j$ (`\lambda_j`) in one displayed formula | Statement unchanged; renamed chain-step index $j\to i$ in proof |
| P13.S2.R07 | `GlobalTheory.Fc.DefiniteSideCondition` | EXACT | Matches `DefiniteSideCondition`, `PointEvaluationSide`, `KerTies`, `KerSizes`, `SizeRowsS`, `RowsU`, and Part (c)'s discarded wrapper hypotheses are documented in `res:P13.S2.R07.ledger` | none |
| P13.S2.R13 | `GlobalTheory.Fc.RL.DefSide.linkedAt_df_of_parameters` | DEVIATION | Fault (c): 1st Lean root is the Part XIV `LinkedAt` wrapper (`P14.S4.O12`), while printed statement collects `(a)` (`pointEvaluationSide_of_isLinked`/`_of_bWit`), `(b)` (`definiteSideCondition_of_nprimeDef_of_nuFull`), `(c)` (`famRowsSizes`), as already explained in `res:P13.S2.R13.rem` | none (kept; already documented) |
| P13.S3.R01 | `Formalism.DivisionValues.gram_determinant_quotient_metric` | EXACT | `(a)`--`(b)` match `GramDeterminantQuotientMetric` / `gram_determinant_quotient_metric` (`LemmaRa`) | none |
| P13.S3.R02 | `Formalism.DivisionValues.spectral_determinant_formula` | EXACT | Matches `SpecDet` / `spectral_determinant_formula` | none |
| P13.S3.R03.L1 | `Formalism.DivisionValues.LocBasisEx` | EXACT | `(a)`--`(e)` match `LocBasisEx`, `IdxChange`, `JwGram`, `JwGramW`, `GramChange`, `gramR_eq_std`. Section Conventions and proof `(c)` used C.1 letter $d$ for dimension (`\mathbb K^d`, `M_d`, `\GL_d` vs `D`) | Statements unchanged; renamed $d\to\mathsf d$ in `P13_S3_a.tex` Conventions (`L9`) and `\GL_d` $\to$ `\GL_D` in `R03.L1`(c) proof |
| P13.S3.R03 | `Formalism.DivisionValues.StepBAux.local_id` | EXACT | Matches `local_id` / `local_idW` (`G_0, G_1` hermitian at $v_0$) | none |
| P13.S3.R04.L1 | `Formalism.DivisionValues.ImageLcv` | EXACT | `(a)` = `ImageLcv` / `imageLcv_of`; `(b)` = `RatHermLcv` / `ratHermLcv_of` | none |
| P13.S3.R04 | `Formalism.DivisionValues.reduction_second_step` | EXACT | Matches `reduction_second_step` (`StepB`), `stepBW_of`, `StepBW` | none |
| P13.S3.R05.L1 | `Formalism.DivisionValues.prime_mod_six_of_large` | EXACT | Matches `prime_mod_six_of_large` / `PrimeSumSq` and `places_ell_weighted_sum_le_one` | none |
| P13.S3.R05 | `Formalism.DivisorInequality.slope_bounds` | EXACT | Matches `slope_bounds` (`BoundsMu`, `BoundsChainW`, `BoundsSum`) and `IndefSide.boundsMu` | none |
| P13.S3.R05a | `Formalism.L2.DIV.divClausesR_of` | EXACT | Abstract half matches `oneMap_of_coord`; concrete side matches `IndefColsR.intoDual` & `divClausesR_of` | none |
| P13.S3.R06 | `Formalism.L2.DIV.gram_valuation_le_extended` | DEVIATION | Fault (c): Lean roots (`gram_valuation_le_extended`, `lift_index_bound_extended`, `twisted_place_eta_sum_le_extended`) are stated for concrete `FamIn3` lifted-form sides; printed abstracts the lattice hypotheses (`(a)`--`(c)`) used in their proofs and cited by `R05` prose (`L286`) | Kept abstract statement; added `"Relation to the formal roots."` paragraph right after `\Lean` referencing `res:P13.S3.R06.ledger` |
| P13.S3.R07 | `Formalism.L2.GlobalTheoryTheory.DivPassage.LevelAmb` | DEVIATION | `(vi)` hardcoded scaling integer $\abs{P_l}$, whereas `LevelAmb.{EmbAt,SandAt,Sizes}` allow any integers $h_l$ with $0<h_l\le\abs G$ (previously noted only in prose after `\Lean`) | Added `(more generally, for integers $h_l$ with $0<h_l\le\abs G$ in place of $\abs{P_l}$, with $h_l=\abs{P_l}$ in the application)` inside `(vi)`, and updated trailing note to $\sqrt{h_l}\,X^{\mathrm{amb}}$ |
| P13.S3.R08.L1 | `Formalism.IndefR.LatticeTransfer.IdemE` | EXACT | `(a)`--`(e)` match `IdemE`, `IdemP`, `Metric`, `CharFacts`, `DimSq`, `KeyZero`, `Schur` | none |
| P13.S3.R08.L2 | `Formalism.IndefR.LatticeTransfer.Core` | EXACT | Matches `Core` / `CoreData` / `core_of`, `trace_formula`, `norm_trace_le`, `integral_mem`, `Lat.pe_facts` | none |
| P13.S3.R08.L3 | `Formalism.BranchingDeterminantCap.ScaleSandwich` | EXACT | `(a)`--`(d)` match `ScaleSandwich`, `OrthSum`, `OrthSandwich`, `MapMu` | none |
| P13.S3.R08.L4 | `Formalism.BranchingDeterminantCap.TransferPart` | EXACT (stronger) | `TransferPart` fixes $c=\abs G^3$; printed abstracts to any integer $c\ge 1$ (valid strengthening covered by proof and used with $c=N^3$ in `R08`) | none |
| P13.S3.R08 | `Formalism.IndefR.LatticeTransfer.levelAmb_transfer` | EXACT (stronger in (c)) | Matches `levelAmb_transfer` / `AllPartsTransfer` (`Deg0`, `Deg1`, `Ranks`, `MaxT`); `(c)` parenthetically adds the upper bound `|\deg L_1 - \sum n_s \deg R_s| \le (17/2)\log|G|\,\rk L_1$ proved in Step 4 | none |

---

## Details for every DEVIATION (and non-statement corrections)

### `P13.S2.R01` (DEVIATION, fault (c); kept, already documented)
- **Lean first root**: `GlobalTheory.JetBlock.blockBound : BlockBound` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/NormFockLSqLe.lean:262-318`), where `GlobalTheory.IndefiniteRowSideFullHecke.PaddedWittNormSquare.BlockBound` (`Development/AbelianVarietyTheory/BlockTheory/DivisorBase/PaddedWittNormSquare.lean:36-48`) is the specialization to jet operators on tensor products of dual Weyl modules.
- **Printed statement**: Formalizes the second root `Formalism.DimensionVariation.BlockBound` (`Formalism/ThetaSupremumBounds/StatementA.lean:62-78`). Both `\Lean` (`P13_S2_a.tex:28`) and `rem:P13.S2.R01.ledger` (`P13_S2_a.tex:69-71`) already state this split explicitly, and the specialization is only consumed by Ledger input `(I3)` of `P13.S2.R10`. Kept unchanged.

### `rem:P13.S2.R05.use`(b) (non-statement fix in `P13_S2_a.tex`)
- **Lean evidence**: `Formalism.L2.DIV.HtNums` (`Formalism/LocalToGlobal/Divisibility/Inputs.lean:210-311`) includes `i6 : ∀ j, 0 ≤ g0 j ∧ g0 j ≤ R.Nn ^ 2` (condition `(K6)` for $\omega_j$), while `vv : ℝ` (`Inputs.lean:226`) and `RecNums.ν : J → Pl → Fin r → ℝ` (`Inputs.lean:28`) carry no non-negativity fields.
- **Change**: `P13.S2.R05` itself matches `HtNums.le_hu` (using C.1.6 totality for $\nu_{j,\tau,i},\mathrm{vv}\ge 0$), so its statement is `EXACT`, while `rem:P13.S2.R05.use`(b) (`P13_S2_a.tex:202`) was corrected to state that non-negativity of $\nu_{j,\tau,i}$ and $\mathrm{vv}$ is assumed (`$0\le\omega_j$ is condition (K6)`), rather than claiming $\omega_j$ also lacks a non-negativity hypothesis in Lean.

### `P13.S2.R10` (DEVIATION, fault (d); corrected)
- **Issue**: In the preamble `"The theta-kernel chain of a word."` (`P13_S2_a.tex:284`) and in `rem:P13.S2.R10.ledger` (`P13_S2_a.tex:322`), C.1 fixed letter `$b$` (`b = e^{L_x}`, active in `P13_S2_a.tex:235, 239, 241, 284`) was reused for a member of the column family $F_{m-1}$ (`b : I.β (N.R.m - 2 + 1)` in `GlobalTheory.T.kernelHalf_chainNumbers_any_levelPrime`, `Development/AbelianVarietyTheory/Proofs/DivisorProofs/KernelHalfChainNumbersAnyLevelPrimeStatement.lean:10-12`).
- **Change**: Renamed member $b$ to $\mathfrak b$ (4 occurrences in `L284` and 1 in `L322`). Statement `P13.S2.R10` itself and proof remain complete.

### `P13.S2.R12.L1` (DEVIATION, fault (a); corrected)
- **Lean evidence**: `Formalism.BranchingDeterminantCap.interlaceIdentities : InterlaceIdent`, `capacity_constant_bound : CapConst`, and `weyl_dimension_bound : WeylDimBound` (`Formalism/BranchSandwichDivisors/StatementR.lean:71-77, 90-94, 100-109`; `Interlace.lean:8-43`; `Numeric.lean:225-282, 356-370`) quantify over `n : ℕ` with `lam : Fin (n + 1) → ℤ` and `sg : Fin n → ℤ`, so $N = n + 1 \ge 1$. At $N = 1$, $\sigma \in \mathbb Z^0$ is empty, sums over `Fin 0` are $0$, empty products are $1$, and Lean evaluates `((-1 : ℤ)) ^ 0 = 1` and `(0 : ℝ) ^ 0 = 1`.
- **Printed statement**: Previously required $N\ge 2$.
- **Change**: Changed $N\ge 2$ to $N\ge 1$ in `P13_S2_b.tex:8`, appended an explicit $N=1$ convention sentence (noting empty sums $0$, empty products $1$, and $(-1)^0 = 0^0 = 1$ in `(iii)` and `(iv)`), and added the $N=1$ verification at the start of the proof before assuming $N\ge 2$.

### `P13.S2.R12.L2` (DEVIATION, fault (a); corrected)
- **Lean evidence**: `Formalism.BranchingDeterminantCap.fock_pairing_initial_minor` (`Formalism/BranchSandwichDivisors/BranchIsometryProofs/XiNorm.lean:290-296`) and `xn_key` (`XiNorm.lean:129-135`) quantify over `r n : ℕ` and `(p : ℕ) (hp : p ≤ n)`, covering both $c = 0$ and $p = 0$. Note Step 2 of the printed proof (`P13_S2_b.tex:58`) already handled $p = 0$.
- **Printed statement**: Previously restricted to $c\ge 1$ and $1\le p\le c$.
- **Change**: Changed $c\ge 1$ to $c\ge 0$ and $1\le p\le c$ to $0\le p\le c$ (adding the $p=0$ empty-map/determinant/product $= 1$ convention), added `$1\le p\le c$ and` in Step 1 (`L52`), and added explicit `For $p=0$...` sentences in Steps 3 (`L65`) and 4 (`L67`).

### `P13.S2.R12.L3` (DEVIATION, fault (a); corrected)
- **Lean evidence**: `Formalism.BranchingDeterminantCap.xi_norm_bound : XiNorm` (`Formalism/BranchSandwichDivisors/StatementW.lean:83-87`; `XiNorm.lean:945-974`) and `GlobalTheory.BranchLogBound.kap_bounds` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/OrthNormLogBound.lean:97-109`) quantify over `n : ℕ` ($N = n + 1 \ge 1$). At $N = 1$, empty products over `1 ≤ i ≤ 0` give $\mathrm{hw}_\lambda = \xi_{\lambda,\sigma} = \kappa_{\mathrm{Br}}(\lambda,\sigma) = \mathrm{dw}(\lambda) = 1$.
- **Change**: Inherited $N\ge 1$ from `L1`, appended an explicit $N=1$ evaluation sentence to the statement, and added the $N=1$ case at the start of the proof before `Assume henceforth $N\ge 2$`.

### `P13.S2.R12.L4` (DEVIATION, fault (a); corrected)
- **Lean evidence**: `GlobalTheory.BranchLogBound.one_position` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/OrthNormLogBound.lean:151-175`) holds for `n : ℕ` ($N = n + 1 \ge 1$): at $N=1$, $c_{\mathrm{Br}} = \kappa_{\mathrm{Br}} = 1$ and $A \ge \mathrm{sp}(\lambda) = 1$, so both sides of the log inequality equal $0$.
- **Change**: Inherited $N\ge 1$ from `L1`/`L3`, added an explicit $N=1$ sentence to the statement, and handled $N=1$ before `$A\ge\mathrm{sp}(\lambda)\ge N\ge 2$` at the start of the proof.

### `P13.S2.R12.L6` (DEVIATION, fault (a); corrected)
- **Lean evidence**: `GlobalTheory.BranchNorm.lastMapNorm : LastMapNorm` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/LastMapNorm.lean:395-396`; `Development/AbelianVarietyTheory/BlockTheory/DivisorBase/OrthogonalNormSquareSum.lean:48-61`) quantifies over `N n : ℕ` with `hN : N = n + 1` ($N \ge 1$). At $N = 1$ ($n = 0$), `Br.SameShift` (`Formalism/LocalToGlobal/Columns/FiniteSumNonzeroLargeDepth.lean:46`) equates `sg.detShift = lam.detShift` where `DomWeight.detShift` (`Formalism/LocalRingCardinality/DataCoeff.lean:21`) is `0` at $M=0$ and `lam 0` at $M=1$, so at $N=1$ it reads $\lambda_{\rho,1} = 0$; $V(\lambda)=V(\sigma)=\mathbb L'$ (degree $0$), $\det(G_\rho)^{\lambda_{\rho,1}} = \det(G'_\rho)^0 = \langle\mathrm{hw}_0,\mathrm{hw}_0\rangle = 1$, $c_{\mathrm{Br}}=\kappa_{\mathrm{Br}}=1$, $|\lambda_\rho|-|\sigma_\rho|=0$, $\phi=1$, and $\mathrm{Br}_\vartheta = \mathcal A = \mathrm{id}$.
- **Change**: Changed $N\ge 2$ to $N\ge 1$ with the explicit $N=1$ / $M=0$ convention (`$\lambda_{\rho,1}=0$`, `$\mu_{\rho,0}:=0$`, empty determinants/products/$\langle\mathrm{hw}_0,\mathrm{hw}_0\rangle=1$), and added the $N=1$ verification at the start of the proof.

### `P13.S2.R12` (DEVIATION; corrected)
- **Lean evidence**: `GlobalTheory.T.lastMapHalf_recNums_of_log_levelPrime_le` (`Development/AbelianVarietyTheory/Proofs/DivisorProofs/LastMapHalfRecNumsOfLogLevelPrimeLeStatement.lean:10-12`) concludes `LastSide R CT (lastLog W u)`. In `Development/AbelianVarietyTheory/Definitions/Divisors/FactorBounds.lean:62-72`, `LastSide CT A` gives exactly conditions `(T1)`--`(T10)` of `P13.S2.R04` with $\mathrm{ev}=0$, plus $0\le R.\log T$, and **without** $0\le CT$, `(T11)`, `(C1)`, or the scalar hypotheses `a > 0, L_x ≤ La, ...`.
- **Printed statement**: The displayed formulas in `(b)` matched `LastSide` completely, but the trailing English sentence overclaimed that the numbers satisfy `"the hypotheses of \cref{res:P13.S2.R04} on the top functional"`.
- **Change**: Replaced the trailing sentence with: `"In other words, the numbers $(b_y,\lambda^{(1)}_\rho-D_0,\lambda^{(1)},D_0,D_1,L^c,L^\xi)$ satisfy \textup{(T1)}--\textup{(T10)} of \cref{res:P13.S2.R04} with $h_P=h^{\mathrm{last}}$ and $\mathrm{ev}=0$ \textup{(}omitting $C_T\ge0$, and with $0\le\log T$\textup{)}."` (Downstream Step 2 of `P13.S2.R03` already invoked `(b)` directly.)

### `P13.S2.R03` (DEVIATION, faults (c) and (d); corrected; plus `P13.S2.R06` proof cleanup & `rem:P13.S2.R03.rem`(1) fix)
- **Lean evidence**:
  - Fault (c): First Lean root `GlobalTheory.ColRows.rowsU_of_colPins_alt` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/RowsUOfColPins.lean:17-84`) is the bundle form `RowsU`, whereas the printed proposition states `RowsBody` (`GlobalTheory.ColRows.rowsBody_of_kerTies`, `MemberRowsOfKernelDatumSizes.lean:10-39`); this is already explained in `res:P13.S2.R03.rem`(1), so `RowsBody` was preserved.
  - Fault (d): Inside `P13.S2.R03`(i), `(v)`, Step 6, and `P13.S2.R06` proof, chain step index $j$ was reused alongside lift index $j$ (in `P13.S2.R06` proof `L342`, both `$\sum_j t_j(v)$` and `$\sum_j\log\lambda_j$` appeared in the same formula with different index sets).
  - In `res:P13.S2.R03.rem`(1), `rowsU_of_colPins_alt` and `nuLat_comap_isLattice` (`IsLatticeOfEqSpanFracSmul.lean:52-60`) conclude `Submodule.IsLattice D.what₂.LL (Cons.nuOf L u e)` where `Cons.nuOf L u e = (L.NuLat u).comap e` (`ShiftOfColTie.lean:53-57`), which is the pullback of the **undivided** column lattice $N^0_u$ (`SizeData₂.NuLat`, `DataParams₂.lean:134`), not the divided lattice $N_u$ (`(D.div.Nu u).L`).
- **Changes**: Renamed chain-step index $j\to i$ in `P13.S2.R03`(i), `(v)`, Step 6, and `P13.S2.R06` proof; fixed `$\Nu u$` $\to$ `$\Nzero u$` in `res:P13.S2.R03.rem`(1).

### `P13.S2.R13` (DEVIATION, fault (c); kept, already documented)
- **Lean evidence**: First Lean root `GlobalTheory.Fc.RL.DefSide.linkedAt_df_of_parameters` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/PointEvaluationSide.lean:65-83`) is the Part XIV `LinkedAt` wrapper theorem (`P14.S4.O12`), whereas the printed theorem combines `(a)` (`pointEvaluationSide_of_isLinked`/`_of_bWit`, `PointEvaluationSide.lean:45-48`), `(b)` (`definiteSideCondition_of_nprimeDef_of_nuFull`, `PointEvaluationSide.lean:49-64`), and `(c)` (`GlobalTheory.CoreHt.famRowsSizes`).
- **Disposition**: `\Lean` (`P13_S2_c.tex:35`) and `res:P13.S2.R13.rem` (`P13_S2_c.tex:89`) already document this exact split; kept unchanged.

### `P13_S3_a.tex` Conventions & `P13.S3.R03.L1`(c) proof (non-statement fault (d) fix)
- **Issue**: Section Conventions (`P13_S3_a.tex:9`) reused C.1 fixed letter $d$ (host prime) for ambient vector-space dimension (`$\mathbb K^d$`, `$M_d$`), and `R03.L1`(c) proof (`L75`) had a typo `\GL_d(\cO_{(w)})` where the statement and proof use dimension $D$.
- **Change**: Replaced dimension $d$ with $\mathsf d$ in Conventions (`L9`: `\mathbb K^{\mathsf d}`, `M_{\mathsf d}`), and `\GL_d` with `\GL_D` in `L75`. Verified no `\mathbb K^d`, `M_d(`, or `\GL_d(` remains in `P13_S3_a.tex`.

### `P13.S3.R06` (DEVIATION, fault (c); kept & annotated)
- **Lean evidence**: The three main formal roots — `Formalism.L2.DIV.gram_valuation_le_extended`, `lift_index_bound_extended`, and `twisted_place_eta_sum_le_extended` (`Formalism/LocalToGlobal/Divisibility/TwistedPlaceEtaSumLeExtended.lean:20-97`) — prove parts `(a)`--`(c)` directly for concrete `FamIn3` lifted-form families, rather than abstracting the intermediate lattice hypotheses as in the printed lemma.
- **Change**: Preserved the abstract statement (which is cited by `R05`'s instantiation prose at `P13_S3_a.tex:286`) and inserted a `"Relation to the formal roots."` paragraph right after `\Lean` (`L328`) cross-referencing the main formal roots and `res:P13.S3.R06.ledger`.

### `P13.S3.R07` (DEVIATION, specialization in (vi); corrected)
- **Lean evidence**: `Formalism.L2.GlobalTheoryTheory.DivPassage.LevelAmb` (`Formalism/LocalToGlobal/GlobalTheory/DivPassage.lean:16-82`) parameterizes `EmbAt` (`L70-75`), `SandAt` (`L76-79`), and `Sizes` (`L80-82`) by arbitrary integers `h0, h1 : ℕ` satisfying `0 < A.h0 ∧ A.h0 ≤ A.G` and `0 < A.h1 ∧ A.h1 ≤ A.G`, rather than fixing `h_l = |P_l|`.
- **Printed statement**: `(vi)` stated only the specialization $h_l = \abs{P_l}$ (`P13_S3_a.tex:361`), mentioning arbitrary $0 < h_l \le \abs G$ only in the prose after `\Lean` (`L369`); meanwhile `P13_S3_b.tex:22-26` explicitly invokes `(vi)` with $\abs{P_l}$.
- **Change**: Retained the $\abs{P_l}$ formulation in `(vi)` (so `P13_S3_b.tex` remains consistent) while adding `(more generally, for integers $h_l$ with $0<h_l\le\abs G$ in place of $\abs{P_l}$, with $h_l=\abs{P_l}$ in the application)` inside the definition `(vi)`, and streamlined the post-`\Lean` note to write $\sqrt{h_l}\,X^{\mathrm{amb}}$.

---

## Recompilation and line-ending check

Verified against `.orig.tex` backups in `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_P13_a/`:
- `P13_S1.tex`: LF (`0/317`), byte-identical to `P13_S1.orig.tex`.
- `P13_S2_a.tex`: LF (`0/323` vs `0/323`).
- `P13_S2_b.tex`: CRLF (`399/399` vs `390/390`).
- `P13_S2_c.tex`: LF (`0/90`), byte-identical to `P13_S2_c.orig.tex`.
- `P13_S3_a.tex`: CRLF (`503/503` vs `501/501`), remaining `K^d`/`M_d`/`GL_d`: `[]`.

Post-final-edit builds (`build_section.py`, all exit code `0`):
- `python -X utf8 "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P13_S2_a.tex" --name P13_S2_a_audit`
  - Result: `OK  P13_S2_a_audit  pages=15`, `undefined references (expected for other sections): 22`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 4 (max 28pt)`.
- `python -X utf8 "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P13_S2_b.tex" --name P13_S2_b_audit`
  - Result: `OK  P13_S2_b_audit  pages=20`, `undefined references (expected for other sections): 43`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 5 (max 29pt)`.
- `python -X utf8 "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P13_S3_a.tex" --name P13_S3_a_audit`
  - Result: `OK  P13_S3_a_audit  pages=22`, `undefined references (expected for other sections): 61`, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 9pt)`.
