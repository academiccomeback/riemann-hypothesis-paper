# Statement Audit Report — Batch FC7_01

- **Files audited** (scoped batch of **44** results/remarks):
  - `E:/Riemann Hypothesis/paper/tex/sections/P7_S4_b.tex` (12 results)
  - `E:/Riemann Hypothesis/paper/tex/sections/P7_S5_f.tex` (7 results)
  - `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_d.tex` (9 results/remarks)
  - `E:/Riemann Hypothesis/paper/tex/sections/P7_S7_e.tex` (16 results/remarks)
- **Source of truth**: `E:/Riemann Hypothesis/lean-archive/lean/src` (read-only; every first Lean root, companion root, structure, and predicate unfolded via `rhq.py` / `rhx.py`).
- **Originals backed up**: `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_FC7_01/orig/`.
- **Totals**:
  - `results_audited`: **44**
  - `exact`: **31**
  - `deviations`: **10** (`res:P7.S4.R09.L7`, `res:P7.S4.R09.L10`, `res:P7.S4.R09.L11`, `res:P7.S4.R09.L12`, `res:P7.S4.R09.L5`, `res:P7.S4.R09.L6`, `res:P7.S7.R21.L23`, `res:P7.S7.R21.L24`, `res:P7.S7.R40.L20`, `res:P7.S7.R40.L23`)
  - `wrong`: **3** (`res:P7.S5.R20.L1`, `res:P7.S7.R40.L22`, `res:P7.S7.R40.L32`)
  - `not_checked`: **0**
  - `statements_corrected`: **13**
  - `needs_proof_repair`: **4** (`res:P7.S5.R20.L1` in `P7_S5_f`, `res:P7.S7.R21.L23` in `P7_S7_d`, `res:P7.S7.R40.L20` and `res:P7.S7.R40.L23` in `P7_S7_e`; each given a `Ledger` remark directly after its proof)
- **Recompilations** (`build_section.py ... --name <key>_audit`):
  - `P7_S4_b_audit`: `OK` (34 pages, 0 undefined control sequences, 0 multiply defined labels)
  - `P7_S5_f_audit`: `OK` (17 pages, 0 undefined control sequences, 0 multiply defined labels)
  - `P7_S7_d_audit`: `OK` (37 pages, 0 undefined control sequences, 0 multiply defined labels)
  - `P7_S7_e_audit`: `OK` (34 pages, 0 undefined control sequences, 0 multiply defined labels)

---

## Summary Table (44 items)

| id | first Lean root | verdict | what differed | what you changed |
|---|---|---|---|---|
| `res:P7.S4.R09.L7` | `Formalism.DworkPowerSeriesWeights.substitution_weight_bound` | DEVIATION | Fault (d): `v` reused inside the statement for variable indices `v \in \mathcal V` and the valuation `v(\mu!)` in (e). Stronger in (e) (`\mathsf A \ge 1` real vs `a : \N`, proved in text). | Renamed bound variable-set indices `v \in \mathcal V`, `v' \in \mathcal V'` in the statement to `\imath \in \mathcal V`, `\imath' \in \mathcal V'`. |
| `res:P7.S4.R09.L8` | `Formalism.DworkPowerSeriesWeights.generalized_log_weight` | EXACT | Matches `GenLogWeight` and `GenLogInverse`; stronger in (b) by asserting uniqueness of the zero-constant-term inverse (proved via recursion of `L3(a)`). | none |
| `res:P7.S4.R09.L9` | `Formalism.DworkPowerSeriesWeights.lemmaS` | EXACT | Matches `LemmaS`, `Unram`, `IsPrimitiveRoot`, `BHyp`, `IsBiPower`. | none |
| `res:P7.S4.R09.L10` | `Formalism.DworkPowerSeriesWeights.pure_cross_term_weight` | DEVIATION | Fault (d): `v` reused inside the statement for frame variables `v, v' \in \mathcal V` in (c) and the valuation `v(\cdot)` in (a), (d). Stronger in (b) without `\beta(0)=0` at `\mu=0` (proved in text). | Renamed `v, v' \in \mathcal V` in (c) to `\imath, \imath' \in \mathcal V`. |
| `res:P7.S4.R09.L11` | `Formalism.DworkPowerSeriesWeights.lemma_R_log_loss` | DEVIATION | Fault (d): `v` reused inside the statement for frame variables `v, v' \in \mathcal V` (`\mu_v, \sigma_v, \mathbf 1_v`) and the valuation `v(\cdot)`. Mathematical content matches `LemmaRA`. | Renamed `v, v' \in \mathcal V` in the statement to `\imath, \imath' \in \mathcal V`. |
| `res:P7.S4.R09.L12` | `Formalism.DworkPowerSeriesWeights.thmAJetA` | DEVIATION | Fault (d): `v` reused inside the statement for frame variables in (J2), (J4) (`\mu_v`) and the valuation `v(\mu![\xi^\mu]\Theta^{\mathsf x})`. Mathematical content matches `ThmAJetA`. | Renamed bound variable `v` in (J2) and (J4) to `\imath`. |
| `res:P7.S4.R09.L13` | `Formalism.DworkPowerSeriesWeights.theorem_A_frame` | EXACT | Matches `ThmAFrame` (`p \ge 3` prime inherited from `L12`). | none |
| `res:P7.S4.R11.L7` | `UpperTheory.exists_nonneg_dual_fnum_sub_le_of_demand_near_mul` | EXACT | Matches `exists_nonneg_dual_fnum_sub_le_of_demand_near_mul` on every hypothesis and constant. | none |
| `res:P7.S4.R11.L8` | `UpperTheory.OrbitRadiiBounds.radii` | EXACT | Matches `radii` (`p \ge 5` prime in `\Pcal_0(D)`). | none |
| `res:P7.S4.R11.L9` | `UpperTheory.norm_mfact_mul_coeff_le_of_B0S` | EXACT | Matches `norm_mfact_mul_coeff_le_of_B0S`, `HasThetaProductForm`, `ShapeS`, `beS`, `logS`, `IsPos`, `IsRadii`. | none |
| `res:P7.S4.R09.L5` | `Formalism.DworkPowerSeriesWeights.thmAGauss` | DEVIATION | Restricted `N_1 \ge 1` instead of `N_1 \ge 0` (`N0 N1 : \N` in `ThmAGauss`, as in `L12`, `L13`; `N_0 \ge 3` is already forced by `2\log_p\mathsf a'+2\le N_0-1`), and wrote `p \ge 3` without `prime` outside the `L7`–`L13` scope of line 249. | Changed `Let p\ge3, \mathsf n\ge2 even, N_0,N_1\ge1` to `Let p\ge3 be a prime, \mathsf n\ge2 even, N_0\ge1, N_1\ge0`. |
| `res:P7.S4.R09.L6` | `Formalism.DworkPowerSeriesWeights.oneLetterGauss` | DEVIATION | Left `N_0, N_1, C \in \N` unbound, `p \ge 3` without `prime`, omitted `relative to some (K_0,\zeta)`, wrote `\upsilon` a unit instead of `\upsilon \in \C_p` with `\abs\upsilon=1`, omitted variable set of `U` and domain/codomain of `I_c`, and used the one-letter generalized jet (`0 \le h_c \le N_0`) defined only inside the proof. | Made `p \ge 3` prime, `N_0, N_1, C \ge 0` integers, `relative to some (K_0,\zeta)`, `\upsilon \in \C_p` with `\abs\upsilon=1`, variables of `U`, `I_c \colon \{0,\dots,h_c-1\}\to\{0,\dots,N_1-1\}`, and the jet polynomial `P_I(\mathbf x,\partial_z)\Theta^{*,1}|_{z=0}` explicit. |
| `res:P7.S5.R20.D1` | `Formalism.L2.KerInert.IntInert` | EXACT | Matches `IntInert`, `ThFourInt`, `CurveDict`, `CurveAt`, `DictInt`, `beC`, `beLT`, `ePhi1`. | none |
| `res:P7.S5.R20.L5` | `Formalism.L2.KerInert.intInert_of` | EXACT | Disclosed composite of `intInert_of` and `thFourInt_of`; `(I-a)`–`(I-d)` match `OneCopyLoc`, `LocInv`, `BasisInv`, `AlgFact`, `AlgZero`, and clause 1 of `TaylorLogMetric.eq22`. | none |
| `res:P7.S5.R20.L4` | `GlobalTheory.ShapeUniform.long_at` | EXACT | `(J0)`–`(J7)` match `DV.nuRow`, `DV.srcPar`, `long_at`, `block_at`, `top_rows_at`, `bT_le_five_quarters`, `eta_le`, `cap_fill_at`, `al_le_rowLen_sub`. | none |
| `res:P7.S5.R20.L1` | `GlobalTheory.Svd.servH_row_of_artin` | WRONG | In item (3), the inline lattice form (`GenusOneModelExistsLattice`) wrote `\Delta(\mathfrak c)`, `\Delta(\mathfrak c')`, `\delta'\mathfrak c'=\delta\mathfrak c` on abstract ideals `\mathfrak c \subseteq \cO_{\Kd}` without `\phi_0`, and `"attached to the lattice \delta'\mathfrak c'"`, which is undefined in `P7.S5.R19.D3` (where attachment is to a pair `(\mathfrak c',\delta')`) and drops `g.Ok` (`g` is good). | Replaced `\Delta(\mathfrak c)`, `\Delta(\mathfrak c')`, `\delta'\mathfrak c'=\delta\mathfrak c` with `\Delta(\phi_0(\mathfrak c))`, `\Delta(\phi_0(\mathfrak c'))`, `\delta'\phi_0(\mathfrak c')=\delta\phi_0(\mathfrak c)`, and `attached to the lattice \delta'\mathfrak c'` with `attached to (\mathfrak c',\delta')`; added `Ledger` remark after proof. |
| `res:P7.S5.R20.L2` | `GlobalTheory.ShapeUniform.shape_uniform` | EXACT | Matches `shape_uniform` with stronger explicit threshold `x_\sharp(\eps) = \max(x_6(\eps), 3^{5/\eps})` proved in text. | none |
| `res:P7.S5.R20.L3` | `GlobalTheory.PdvTie.at_of_stdTie` | EXACT | Matches `at_of_stdTie`, `StdTie`, `StdAt` (`(St1)`–`(St9)`). | none |
| `res:P7.S5.R20` | `GlobalTheory.Svd.servH_row_of_artin` | EXACT | Matches `servH_row_of_artin` (`(i),(ii)`) and `hServ_of_linkR` / `SelectionServesFamily` / `D3 3 \cls` (`(iii)`). | none |
| `res:P7.S7.R21.L19` | `Formalism.GM.M.tieP` | EXACT | Matches `tieP`, `tieEh`, `tieFh`, `Pall`, `PSZ`, `SSZ`, `BVar`, `Th`, `lvC`, `degFact`, `bejj`, `bePhi`, `Ljj`, `aBig`, `expU`, `x0N`, `lgN`, `iotaX`. | none |
| `res:P7.S7.R21.L20` | `Formalism.GM.FockB.step_same` | EXACT | Matches `harmonicProjection_expand`, `fh_P`, `step_same`, `step_orth`. | none |
| `res:P7.S7.R21.L21` | `Formalism.MainNotions.G.SymmetricFormBlocks.gB_deg_le` | EXACT | Matches `gB_deg_le`, `Th_orth`, `Th_fock`, `semisimple_direct_sum`, `RestLL`, `SSZ_int`, `RestVal`. | none |
| `res:P7.S7.R21.L22` | `Formalism.MainNotions.G.SymmetricFormBlocks.RestYbc` | EXACT | Matches `RestYbc`, `RestBCdim`, `map_SSZ`, `fock_map`, `RestDimBC`. | none |
| `res:P7.S7.R21.L23` | `Formalism.MainNotions.G.SymmetricFormBlocks.goodSub_of_dual` | DEVIATION | `(a)` left `(p,\cO,w,K,v)` implicit from a local segment instance `X` (`w^2=p`), restricting `goodSub_of_dual` (`UniformizedDVR p O`, arbitrary `0 \ne p \in w\cO`); `(b)` wrote `Let p \ne 2` without `prime` (`[Fact p.Prime]` in `OrthLat`; `(b)` also strengthens `OrthLat` to any `\Q_p`-vector space `V`, proved in text). | Declared `(p,\cO,w,K,v)` as a complete DVR with `0 \ne p \in w\cO` in `(a)`, wrote `Let p \ne 2 be a prime` in `(b)`, and added a `Ledger` remark after the proof for `v(w) = 1/\operatorname{ord}_w(p)`. |
| `res:P7.S7.R21.L24` | `Formalism.MainNotions.G.GramWindowAlt.winLvl` | DEVIATION | `(a)` stated `winLvl` (`WinLvl`) only for `A = a^\sharp = (3s+2)a` and the block datum of `(X,\alpha,b)` (`p \ge 5`), whereas `WinLvl` allows any integer `A \ge 1`, any prime `p`, `k \ge 2`, and any abstract `BlockOK` block datum; `(b)` strengthens `restWinE_proved` with explicit `segFacts` constants (proved in text). | Added a parenthetical sentence in `(a)` stating the full `WinLvl` generality (`A \ge 1`, any prime `p`, `k \ge 2`, and any `BlockOK` datum) and noting the proof applies verbatim. |
| `res:P7.S7.R21.L17` | `Formalism.MainNotions.G.SymmetricFormBlocks.RestOpenE` | EXACT | Matches `RestOpenE`, `RestOpen`, `BlockBoundUniformiser`, `RestPlus`, `RestTM`, `RestDir` with explicit `C_M := 1` (stronger than `\exists C_M \ge 0`, proved in text and documented in `rem:P7S7R21-ledger`). | none |
| `rem:P7S7R21-used-clauses` | (no `\Lean` line) | EXACT | Accurately describes unused `(A4)`–`(A7)` (`admitted` vs `AdmNoK`) and unfolds column polynomials `Kcol`, `colStep`, `IsSt` (`ObjPol.lean:417-464`). | none |
| `rem:P7S7R21-constants` | (no `\Lean` line) | EXACT | Accurately records `C = 2(31e^3+5)e^3`, threshold quantifier order `TransportedAlt`, sufficiency of `T_0 = T_1 = 1, T_2 = 2`, and external dependencies `R38`, `R38.L7`, `R38.R1`, `R39`. | none |
| `res:P7.S7.R40.L20` | `Formalism.L2.G.Model.TS.fock_pairing_row_action` | DEVIATION | Preamble imposed `1 \le \mathsf n \le \mathsf h` and non-increasing `\nu` globally, restricting the first root `fock_pairing_row_action` (`FockRRowAct`) and companion roots `FockRRowDivAdj`, `HWNorm`, `CoeffWord`, `LowerTriK` (`\mathsf h,\mathsf n \in \N`; `\mathsf n \le \mathsf h` only in `(b),(c),(f)`; `\nu` non-increasing only in `(c),(f)`). Stronger in `(c)` (any field `K`, proved for `\mathsf h,\mathsf n \ge 1`). | Relaxed preamble to `\mathsf h,\mathsf n \in \N`, scoped `\mathsf n \le \mathsf h` to `(b),(c),(f)` and non-increasing `\nu` to `(c),(f)` (with `\pos{\nu_{s-1}-\nu_s}` in `(b)`), and added a `Ledger` remark after the proof for `\mathsf h\mathsf n = 0` and `s \ge \mathsf h`. |
| `res:P7.S7.R40.L21` | `Formalism.InvariantFactorPaths.PW.invariant_inverse_holds` | EXACT | Matches `InvInv`, `InvNat` (at `\operatorname{char} K = 0`), and `InvInt` (with `n \le 1` exponent `0` stated). | none |
| `res:P7.S7.R40.L22` | `Formalism.InvariantFactorPaths.PW.weyl_integral_holds` | WRONG | Fault (a): with `n, l \in \N`, the printed exponent `\binom{n}{2}\lfloor\log_p(l+n-1)\rfloor` is ill-defined at `(n,l)=(0,0)` (`\log_p(-1)`) and `(1,0)` (`\log_p(0)`), omitting `(the exponent is 0 for n \le 1)` corresponding to Lean's `n.choose 2 * Nat.log p (l + n - 1)`. Stronger in dropping `HasLatBasis` (proved in text and noted at line 700). | Added `(the exponent is 0 for n\le1)` after the displayed inclusion. |
| `res:P7.S7.R40.L23` | `Formalism.InvariantFactorPaths.INST.Top.sandwichDomain` | DEVIATION | Inherited `\mathsf h,\mathsf n \ge 1` implicitly from line 512, restricting `SandwichDomain` (`0 \le \mathsf n \le \mathsf h`) to `1 \le \mathsf n \le \mathsf h` via `\nu_0, \nu_{\mathsf n-1}` and stating `(the exponent is 0 for \mathsf h = 1)` instead of `\mathsf h \le 1`. | Stated `\mathsf n,\mathsf h \in \N` with `\mathsf n \le \mathsf h`, rewrote `LBound` for all `\beta,\beta' < \mathsf n` (with `\Delta_{\mathsf O}(\nu)=\nabla_{\mathsf O}(\nu)=\mathsf O` at `\mathsf n=0`), changed `\mathsf h=1` to `\mathsf h\le1`, and added a `Ledger` remark after the proof for `\mathsf n=0`. |
| `res:P7.S7.R40.L24` | `Formalism.L2.G.Model.formCore` | EXACT | Matches `FormCore`; stronger by specifying `B = c_0^{-1}\langle\cdot,\cdot\rangle_{\mathsf K}` explicitly (proved in text). | none |
| `res:P7.S7.R40.L25` | `Formalism.MainNotions.G.ExtremalProjector.extremal_projector_statement` | EXACT | Matches `CovariantDegrees.adm5`, `IsGLRep`, `NormalOrder`, `pp`, `nMinus`. | none |
| `res:P7.S7.R40.L26` | `Formalism.MainNotions.G.Joints.KP.hbLin` | EXACT | Matches `HBLin`, `HBMul`, `HBDet`, `RedHB`, `kr_HB_of_smul`, `PolyHB`, `BideterminantInHighestWeight`, `Lift`, `TopRightDivisionDomain`, `TopRightCancelConstant`, `FinrankHB`; stronger in `(c)` and `(f)` (proved in text). | none |
| `res:P7.S7.R40.L27` | `Formalism.MainNotions.G.Joints.saturated_restriction_holds` | EXACT | Matches `flipOneThree.adm5`. | none |
| `res:P7.S7.R40.L28` | `Formalism.MainNotions.G.Joints.restriction_dimension_holds` | EXACT | Matches `flipOneThree.adm6`; stronger by asserting finite-dimensionality (proved via `L26(f)`). | none |
| `res:P7.S7.R40.L29` | `Formalism.MainNotions.G.CountingStatementReduction.residue_division_transfer` | EXACT | Matches `flipOneThree.adm7`; stronger in `(c)` by dropping the coefficient-in-`HB` assumption on `F` (proved in text and noted at line 1111). | none |
| `res:P7.S7.R40.L30` | `Formalism.MainNotions.G.Joints.coarse_units_lemma` | EXACT | Matches clauses 2, 6, 7, 8, 9 of `tableLineDegreeFive.adm22`; stronger in `(a)` by asserting summability in `\Q_p` (proved in text). | none |
| `res:P7.S7.R40.L31` | `Formalism.L2.G.Model.flatTop` | EXACT | Unified stronger form covering `FlatTop` (case `(Top)`), `FlatHH` (case `(Pairs)`), and edge-basis existence from `FlatHH` / `EdgePlane` (proved in text). | none |
| `res:P7.S7.R40.L32` | `Formalism.MainNotions.G.Joints.joint_types_corollary_sentences` | WRONG | Fault (a): under `\mathsf n \ge 1`, at `\mathsf n = 1` no `\alpha \ne \beta` exist, so `(3)` `"let \ell_i(\mathsf d) be the largest such k"` took the maximum of the empty set (Lean `ellOf` uses `sSup \emptyset = 0`). Also left `N' \in \N`, `\mathsf d, i` in `(6),(7)`, and the `f_l \le m` truncation on `E^{S,(\mathsf l)}_{\alpha\beta}` in `(1)` implicit. | Set `\ell_i(\mathsf d):=0` for `\mathsf n=1` in `(3)`, clarified non-zero binomial terms `f_l \le m_{l,\beta}` / `f_l \le m_{l,\alpha}` in `(1)`, and declared `N'\in\N` and `\mathsf d\colon\iota'\to\N, i<N'` in `(3),(6),(7)`. |
| `res:P7.S7.R40` | `Formalism.L2.G.local_model_results` | EXACT | Accurately packages all 25 proved fields of `Loc6`, `Loc8`, and `ExtremalProjectorTools` (`30 - 4 - 1 = 25`), matching every field mapping in `\Lean`. | none |
| `res:P7.S7.R40.R1` | `Formalism.L2.G.Loc` | EXACT | Accurately identifies `Loc` (`SecondTheoremReduced`) and the four external fields `Loc6.p14R`, `Loc6.p39B` (`P7.S7.R33`), `Loc8.p13B` (`P7.S7.R13`), and `Loc8.p13A` (`P7.S7.R21`). | none |
| `res:P7.S7.R40.R2` | (no `\Lean` line; entry `ColumnSystems.Pf.extendedClosedForm`) | EXACT | Accurately describes `Loc8.p15` (`ExtendedClosedForm`), the 20 admissions of `ColumnSystems.admitted` (5 proved in `L14(a),(b)`, `L16`, `L31`), `Closed` quantifier order, all 10 conclusions of `ExtendedAllConclusions` (including `Conclusion4` without enlargement and `PointsLemma` without window hypotheses), and declaration counts (`25, 12, 18, 167, 175, 9`). | none |

---

## Detailed Evidence for Every `DEVIATION` and `WRONG`

### 1. `res:P7.S4.R09.L7`, `L10`, `L11`, `L12` (`P7_S4_b.tex`) — `DEVIATION` (Fault (d): reused letter `v`)

- **Lean roots**:
  - `L7`: `Formalism.DworkPowerSeriesWeights.substitution_weight_bound` (`StatementA.lean:15-42`, `SubstWt`, `MulWtLe`, `RadMono`, `ExpWtLe`, `LogStep`, `factValA`)
  - `L10`: `Formalism.DworkPowerSeriesWeights.pure_cross_term_weight` (`StatementD.lean:15-58`, `PureCross`, `jet_collapse`, `frame_pure_formula`, `FramePure`)
  - `L11`: `Formalism.DworkPowerSeriesWeights.lemma_R_log_loss` (`StatementG.lean:12-32`, `LemmaRA`)
  - `L12`: `Formalism.DworkPowerSeriesWeights.thmAJetA` (`StatementG.lean:33-65`, `ThmAJetA`)
- **What differed**: In `P7_S4_b.tex` line 234, `v(c) = \log\abs c / \log\abs p` is fixed as the normalized `p`-adic valuation on the valued field `\mathsf K` (and appears inside `\mathcal W_\varrho(\vartheta)` as `v([\xi^\mu]f)`). Inside each of the four statements `L7`, `L10`, `L11`, `L12`, the same letter `v` was simultaneously used as a variable-set index `v \in \mathcal V` — e.g. in `L7(e)`: *"If `\mu \in \N^{\mathcal V}` and `\mathsf A \ge 1` is a real number with `\mu_v \le \mathsf A` for all `v`, then `v(\mu!) \ge ...`"* — and similarly in `L10(c)` vs `(a),(d)`, `L11`, and `L12(J2),(J4)` vs the conclusion.
- **Change**: Renamed the bound variable-set indices `v, v'` inside the statements of `L7`, `L10(c)`, `L11`, and `L12(J2),(J4)` to `\imath, \imath'`. Proofs remain valid unchanged.

---

### 2. `res:P7.S4.R09.L5` (`P7_S4_b.tex`) — `DEVIATION`

- **Lean evidence** (`Formalism/GaussJetBounds/StatementP.lean:33-46`):
  ```lean
  def ThmAGauss : Prop :=
    ∀ (l : ℕ) [Fact l.Prime] (d N0 N1 : ℕ) [NeZero d], 3 ≤ l → 2 ≤ d → Even d →
      ...
      ∀ (TT : Finset (ZMod d)) (colN : ZMod d → ℕ) (p : ∀ s, Fin (colN s) → ℕ)
        (hp : ∀ s c, p s c ≤ N0), (∀ s c, 1 ≤ p s c) → ∀ (I : ∀ s c, Fin (p s c) → Fin N1),
      ...
      ∀ a : ℕ, 1 ≤ a → (∀ s, size s ≤ a) → 2 * Real.logb l a + 2 ≤ (N0 : ℝ) - 1 →
  ```
- **What differed**: `ThmAGauss` quantifies `(d N0 N1 : ℕ)` (allowing `N_1 = 0` when `C_s = 0` for all `s`, just as `L12` and `L13` write `N_0 \ge 1, N_1 \ge 0`), whereas `L5` restricted to `N_0, N_1 \ge 1` (`N_0 \ge 3` is already forced by `2\log_p\mathsf a'+2 \le N_0-1`). Also line 10 set `p \ge 5` prime globally while line 249 relaxed `p` only for `L7`–`L13`, leaving `Let p \ge 3` in `L5` without `prime`.
- **Change**: Changed `Let $p\ge3$, $\mathsf n\ge2$ even, $N_0,N_1\ge1$,` to `Let $p\ge3$ be a prime, $\mathsf n\ge2$ even, $N_0\ge1$, $N_1\ge0$,`. Proof invokes `L13` (which already allows `N_1 \ge 0`), so no proof repair is needed.

---

### 3. `res:P7.S4.R09.L6` (`P7_S4_b.tex`) — `DEVIATION`

- **Lean evidence** (`Formalism/GaussJetBounds/StatementU.lean:18-40`):
  ```lean
  def frameJetOne {K : Type} [Field K] {N0 N1 C : ℕ} (p : Fin C → ℕ) (hp : ∀ c, p c ≤ N0)
      (I : ∀ c, Fin (p c) → Fin N1) (Th : MvPowerSeries (Fin N0 × Fin N1) K) :
      MvPolynomial (Fin N0 × Fin N0) K :=
    jetPairPoly (minorProd
      (fun (i : Fin N0) (b : Fin N1) =>
        (∑ a : Fin N0, MvPolynomial.C (MvPolynomial.X (i, a)) * MvPolynomial.X (a, b))) p hp I) Th

  def OneLetterGauss : Prop :=
    ∀ (l : ℕ) [Fact l.Prime] (N0 N1 C : ℕ), 3 ≤ l →
      ∀ (K0 : Subfield ℂ_[l]), Unram l K0 → ∀ ζ : ℂ_[l], IsPrimitiveRoot ζ (l ^ 2 - 1) →
      ∀ be : MvPowerSeries (ZMod 2) ℂ_[l], BHyp l 2 K0 ζ be → ∀ ep : ℂ_[l], ‖ep‖ = 1 →
      ...
      ∀ U : MvPowerSeries (Fin N0 × Fin N1) ℂ_[l], Integral U →
      ∀ (sgn : ℂ_[l]), (sgn = 1 ∨ sgn = -1) →
      ∀ (p : Fin C → ℕ) (hp : ∀ c, p c ≤ N0) (I : ∀ c, Fin (p c) → Fin N1) (a : ℕ), 1 ≤ a → ...
  ```
- **What differed**: `L6` left `N_0, N_1, C \in \N` unbound, wrote `p \ge 3` without `prime`, omitted `relative to some (K_0,\zeta)` on `(G1)`–`(G4)`, wrote `\upsilon` a unit instead of `\upsilon \in \C_p` with `\abs\upsilon = 1`, omitted the variables of `U` and domain/codomain of `I_c`, and referred to "the jet of `\Theta^{*,1}` along `I`" for general `0 \le h_c \le N_0` (defined earlier at lines 222–225 only for several letters with `1 \le h_{s,c} \le N_0`, and for one letter only inside the proof at lines 764–766).
- **Change**: Made `p \ge 3` prime, `N_0, N_1, C \ge 0` integers, `relative to some (K_0,\zeta)`, `\upsilon \in \C_p` with `\abs\upsilon = 1`, `U \in \C_p[[z_{\alpha,\alpha'} : 0 \le \alpha < N_0,\, 0 \le \alpha' < N_1]]`, `I_c \colon \{0,\dots,h_c-1\}\to\{0,\dots,N_1-1\}`, and the jet polynomial `P_I(\mathbf x,\partial_z)\Theta^{*,1}|_{z=0}` explicit. Proof covers all `N_0, N_1, C \ge 0` unchanged.

---

### 4. `res:P7.S5.R20.L1` (`P7_S5_f.tex`) — `WRONG`

- **Lean evidence** (`Development/AbelianVarietyTheory/Proofs/ServHRowOfArtin.lean:21-23`, `Formalism/LocalToGlobal/InertKernel/GenusOneModelExistsLattice.lean:17-26`, `Formalism/SharpRestriction/GL3Theta.lean:72-76`):
  ```lean
  def GenusOneModelExistsLattice : Prop :=
    ∀ (D : D7) (cc : Ideal (RingOfIntegers (HostQuadField D))) (δ : ℂ),
      IsCurveIdeal D cc → IsDiscriminantTwelfthRootOfIdealLattice D cc δ →
      ∀ (p : ℕ), 5 ≤ p → InertK D p → ∀ (lam : AlgebraicClosure ℚ →+* ℂ_[p]),
        ∃ (cc' : Ideal (RingOfIntegers (HostQuadField D))) (δ' : ℂ) (g : GL3Theta.G1 p),
          IsCurveIdeal D cc' ∧ Nat.Coprime (Ideal.absNorm cc') p ∧
          IsDiscriminantTwelfthRootOfIdealLattice D cc' δ' ∧
          idealLattice D cc' δ' = idealLattice D cc δ ∧
          GL3Theta.At D cc' δ' g ∧ g.lam = lam ∧ GL3Theta.ModelOverW g ∧ Nonempty (Pend.LTIso g)

  def At (D : D7) (cc : Ideal (RingOfIntegers (HostQuadField D))) (δ : ℂ) (g : G1 p) : Prop :=
    IsCurveIdeal D cc ∧ Nat.Coprime (Ideal.absNorm cc) p ∧
      IsDiscriminantTwelfthRootOfIdealLattice D cc δ ∧ g.Λ = idealLattice D cc δ ∧ g.Ok
  ```
- **What differed**: In item (3), the inline lattice form wrote `\delta^{12} = \Delta(\mathfrak c)`, `\delta'^{12} = \Delta(\mathfrak c')`, and `\delta'\mathfrak c' = \delta\mathfrak c` on abstract ideals `\mathfrak c, \mathfrak c' \subseteq \cO_{\Kd}` without the embedding `\phi_0 \colon \Kd \hookrightarrow \C` (`\Delta` in `P6.S2.R03(a)` and `P7.S5.R19.D3` is defined on lattices in `\C`), and wrote `"attached to the lattice \delta'\mathfrak c'"`. In `P7.S5.R19.D3` (`P7_S5_e.tex:68`), "attached to" is defined only for a pair `(\mathfrak c', \delta')`, not for a lattice, and includes **`and g is good`** (`g.Ok`), which was thus omitted.
- **Change**: Replaced `\Delta(\mathfrak c)`, `\Delta(\mathfrak c')`, `\delta'\mathfrak c' = \delta\mathfrak c` by `\Delta(\phi_0(\mathfrak c))`, `\Delta(\phi_0(\mathfrak c'))`, `\delta'\phi_0(\mathfrak c') = \delta\phi_0(\mathfrak c)`, and `attached to the lattice \delta'\mathfrak c'` by `attached to (\mathfrak c',\delta')`. Added a `Ledger` remark after the proof noting that attachment to `(\mathfrak c',\delta')` from the remark after `P7.S2.R10` also supplies that `g` is good in the deduction of `(CE)`; reported in `needs_proof_repair`.

---

### 5. `res:P7.S7.R21.L23` (`P7_S7_d.tex`) — `DEVIATION`

- **Lean evidence** (`Formalism/SharpRestriction/GrowthBounds/MonomialFactorials/StructureSheafH1BaseChange.lean:74-79`, `BePhiAddLeft.lean:9-18`, `ObjPol.lean:9-18`):
  ```lean
  structure UniformizedDVR (p : ℕ) (O : Type*) [CommRing O] [IsDomain O] [IsDiscreteValuationRing O] where
    w : O
    w_irr : Irreducible w
    p_mem : (p : O) ∈ IsLocalRing.maximalIdeal O
    p_ne : (p : O) ≠ 0
    complete : IsAdicComplete (IsLocalRing.maximalIdeal O) O

  theorem goodSub_of_dual (S : UniformizedDVR p O) (be : V → V → KK O) ... :
      ∃ L₂ : Submodule O V, GoodSub p be L L₂ D ∧ n ≤ Module.finrank O L₂

  def OrthLat : Prop :=
    ∀ (p : ℕ) [Fact p.Prime] ... p ≠ 2 → ...
  ```
- **What differed**: In `P7_S7_d.tex`, `(\cO, K, v, w)` is introduced only inside a local segment instance `X` (`L1(ii)`, where `w^2 = p`). `L23` had no `X` preamble: `(a)` left `(\cO, K, v)` unbound and its proof (line 1185) used `v(t_i) \ge \tfrac12 = v(w)`, restricting `goodSub_of_dual` from an arbitrary `UniformizedDVR p O` (`0 \ne p \in w\cO`) to `w^2 = p`; `(b)` wrote `Let p \ne 2` without `be a prime`.
- **Change**: Declared `(p, \cO, w, K, v)` as in `UniformizedDVR` in `(a)`, changed `Let p \ne 2` to `Let p \ne 2 be a prime` in `(b)`, and placed a `Ledger` remark after the proof noting that in `(a)` for general `0 \ne p \in w\cO`, `v(t_i) > 0` gives `v(t_i) \ge v(w) = 1/\operatorname{ord}_w(p) > 0` instead of `\tfrac12 = v(w)`; reported in `needs_proof_repair`.

---

### 6. `res:P7.S7.R21.L24` (`P7_S7_d.tex`) — `DEVIATION`

- **Lean evidence** (`Formalism/SharpRestriction/GrowthBounds/FockGramWindow/LvlDef.lean:18-31`):
  ```lean
  def WinLvl : Prop :=
    ∀ (p : ℕ) [Fact p.Prime] (N r : ℕ) [NeZero r] (G : M.BlockData N), G.BlockOK →
      ∀ (j : Fin G.T.t → ℕ) (jp : ℕ), G.LevelOK j jp → ∀ (A : ℕ), 1 ≤ A →
      (∀ x, G.LL.deg x ≤ 2 * A) → G.B ≤ 2 * A → (∀ i, G.T.z i ≤ 2 * A) → ...
  ```
- **What differed**: The first Lean root `winLvl` proves `WinLvl` for any prime `p`, `r = k - 1 \ge 1`, any abstract `BlockData` satisfying `BlockOK`, and any integer `A \ge 1`, whereas `L24(a)` stated only the specialization to `(X, \alpha, b)` (`p \ge 5`) and `A = a^\sharp = (3s + 2)a`.
- **Change**: Added a parenthetical sentence at the end of `L24(a)` recording that `(a)` holds with `a^\sharp` replaced by any integer `A \ge 1` (in the bounds and in `\lambda^\sharp, x^\sharp`) and over any prime `p` and `k \ge 2` for any `BlockOK` letter-and-tie block datum, and that the printed proof applies verbatim. No proof repair needed.

---

### 7. `res:P7.S7.R40.L20` (`P7_S7_e.tex`) — `DEVIATION`

- **Lean evidence** (`Formalism/LocalToGlobal/GroupLattices/FockModels/TransposeWords/FockPairingHighestWeight.lean:28-54`, `StatementE.lean:50-53`):
  ```lean
  def FockRRowAct : Prop :=
    ∀ (R : Type) [CommRing R] (r n : ℕ) (g : Matrix (Fin r) (Fin r) R) (P Q : MvPolynomial (Fin r × Fin n) R),
      fockR (rowAct R g P) Q = fockR P (rowAct R g.transpose Q)
  def HWNorm : Prop :=
    ∀ (r n : ℕ) (hn : n ≤ r) (ν : Fin n → ℕ), ∃ N : ℕ, 0 < N ∧ ...
  def CoeffWord : Prop :=
    ∀ (R : Type) [CommRing R] (r n : ℕ) (ν : Fin n → ℕ) ...
  def LowerTriK : Prop :=
    ∀ (O K : Type) ... (r n : ℕ) (ν : Fin n → ℕ) ...
  ```
- **What differed**: `L20`'s preamble (`Let \mathsf n \le \mathsf h, let \nu \in \N^{\mathsf n} be non-increasing`, under line 512's `\mathsf h, \mathsf n \ge 1`) restricted the first root `fock_pairing_row_action` (`FockRRowAct`) as well as `FockRRowDivAdj` (`(a)`), `HWNorm` (`(b)`), `CoeffWord` (`(d)`), and `LowerTriK` (`(e)`), which allow `\mathsf h, \mathsf n \in \N` (including `0`), do not assume `\mathsf n \le \mathsf h` in `(a), (d), (e)`, and do not assume `\nu` non-increasing in `(b), (d), (e)`.
- **Change**: Relaxed the preamble to `\mathsf h, \mathsf n \in \N` (specifying `R[\mathbf y] = R` for `\mathsf h\mathsf n = 0`), scoped `\mathsf n \le \mathsf h` to `(b), (c), (f)` and non-increasing `\nu` to `(c), (f)` (with `\pos{\nu_{s-1}-\nu_s}` in `(b)`), and placed a `Ledger` remark after the proof covering `\mathsf h\mathsf n = 0` (where `L1(a)` is not applicable) and `s \ge \mathsf h` in `(d)`; reported in `needs_proof_repair`.

---

### 8. `res:P7.S7.R40.L22` (`P7_S7_e.tex`) — `WRONG` (Fault (a): totality at `n \le 1`)

- **Lean evidence** (`Formalism/ThetaLogCoordinates/TraceIsometryWeights/StatementB.lean:34-39`):
  ```lean
  def WeylInt : Prop :=
    ∀ (p : ℕ) [Fact p.Prime] (V : Type) [AddCommGroup V] [Module ℚ_[p] V] (n : ℕ) (G : GlW ℚ_[p] V n)
      (W : Submodule ℚ_[p] V) (M : AddSubgroup V) (l : ℕ), LatData p G W M l → ∀ la : Fin n → ℤ,
      ∀ x ∈ IsoW G W la, x ∈ M →
        ((p : ℚ_[p]) ^ (n.choose 2 * Nat.log p (l + n - 1))) • x ∈ DeltaLat p G {h | G.IsHW la h ∧ h ∈ W ∧ h ∈ M}
  ```
- **What differed**: Under the stated hypotheses `n \in \N` and `l \in \N`, at `(n, l) = (0, 0)` and `(1, 0)` the real expression `\log_p(l + n - 1)` is `\log_p(-1)` and `\log_p(0)`, which are ill-defined (`P7_S7_e.tex` has no `\log_p 0 = 0` convention; Lean uses `\N`-truncated subtraction and `Nat.log p 0 = 0` with `n.choose 2 = 0` for `n \le 1`). Unlike `L21(c)`, `L22` omitted `(the exponent is 0 for n \le 1)`.
- **Change**: Added `(the exponent is $0$ for $n\le1$)` after the displayed inclusion. Proof already reduces to `L21(c)` (which has the `n \le 1` convention) and remains valid unchanged.

---

### 9. `res:P7.S7.R40.L23` (`P7_S7_e.tex`) — `DEVIATION`

- **Lean evidence** (`Formalism/ThetaLogCoordinates/SandwichModelDomains/StatementW.lean:11-15, 27-32`):
  ```lean
  def sExp (p r l : ℕ) : ℕ := r * (r - 1) / 2 * Nat.log p (l + r - 1)
  def LBound (r : ℕ) {n : ℕ} (ν : Fin n → ℕ) (l : ℕ) : Prop :=
    (∀ t, ν t ≤ l) ∨ (n = r ∧ ∀ s t, ν s ≤ ν t + l)
  def SandwichDomain : Prop :=
    ∀ (p : ℕ) [Fact p.Prime] (r n : ℕ) (hn : n ≤ r) (ν : Fin n → ℕ), Antitone ν → ∀ l : ℕ, LBound r ν l →
      ∀ (O : Type) [CommRing O] [IsDomain O], PrimeToPUnits p O →
        (∀ x ∈ dualWeyl O r n ν, ((p : O) ^ sExp p r l) • x ∈ weyl O r n hn ν) ∧
        weyl O r n hn ν ≤ dualWeyl O r n ν
  ```
- **What differed**: Inheriting `\mathsf h, \mathsf n \ge 1` implicitly from line 512, `L23` wrote `\nu_0 \le l` / `\nu_0 - \nu_{\mathsf n-1} \le l` and `(the exponent is 0 for \mathsf h = 1)`, restricting `SandwichDomain` from `0 \le \mathsf n \le \mathsf h` to `1 \le \mathsf n \le \mathsf h`.
- **Change**: Stated `\mathsf n, \mathsf h \in \N` with `\mathsf n \le \mathsf h`, wrote `\nu_\beta \le l` for all `\beta < \mathsf n` or `\mathsf n = \mathsf h` and `\nu_\beta - \nu_{\beta'} \le l` for all `\beta, \beta' < \mathsf n` (with `\Delta_{\mathsf O}(\nu) = \nabla_{\mathsf O}(\nu) = \mathsf O` for `\mathsf n = 0`), changed `\mathsf h = 1` to `\mathsf h \le 1`, and placed a `Ledger` remark after the proof noting the trivial `\mathsf n = 0` case (since `L1(a)` assumes `\mathsf h, \mathsf n \ge 1`); reported in `needs_proof_repair`.

---

### 10. `res:P7.S7.R40.L32` (`P7_S7_e.tex`) — `WRONG` (Fault (a): `sSup \emptyset = 0` at `\mathsf n = 1`)

- **Lean evidence** (`Formalism/SharpRestriction/GrowthBounds/TableLineDegreeFive.lean:166-189`, `ObjPol.lean:168-176, 222-224`):
  ```lean
  def ellOf (E : GLOps n K V) (W : Submodule K V) : ℕ :=
    sSup {k | ∃ mu ∈ wtsOf E W, ∃ nu ∈ wtsOf E W, ∃ a b, a ≠ b ∧ mu - nu = (k : ℤ) • rootW a b}
  ```
- **What differed**: Under the standing range `\mathsf n \ge 1` (`[NeZero n]`), when `\mathsf n = 1` there are no pairs `\alpha \ne \beta` in `\{0, \dots, \mathsf n - 1\} = \{0\}`, so in item `(3)` the set of `k \in \N` with `\mu - \nu = k(\mathbf e_\alpha - \mathbf e_\beta)` (`\alpha \ne \beta`) is empty and *"let `\ell_i(\mathsf d)` be the largest such `k`"* is ill-defined (Lean's `ellOf` returns `sSup \emptyset = 0`). In addition, `N' \in \N` in the preamble, `\mathsf d \colon \iota' \to \N` and `i < N'` in `(6), (7)`, and the restriction of `E^{S,(\mathsf l)}_{\alpha\beta}` in `(1)` to terms with `f_l \le m_{l,\beta}` (vector) / `f_l \le m_{l,\alpha}` (covector) (where Lean's `divPowMono` multiplies truncated subtraction `m - ...` by `\binom{m}{f_l} = 0`) were left implicit.
- **Change**: Defined `\ell_i(\mathsf d) := 0` for `\mathsf n = 1` in `(3)`, noted in `(1)` that only terms with `f_l \le m_{l,\beta}`, resp. `f_l \le m_{l,\alpha}`, have non-zero binomial factor, and declared `N' \in \N` and `\mathsf d \colon \iota' \to \N, i < N'` explicitly in `(3), (6), (7)`. Proof remains valid unchanged.
