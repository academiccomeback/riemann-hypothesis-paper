# Statement audit, batch P8_f

Files:
- `sections/P8_S5_e.tex` (unit P8.S5.R11: the non-generic row, pinned Theorem B form)
- `sections/P8_S5_f.tex` (unit P8.S5.R14: Theorem B rotated)
- `sections/P8_S5_g.tex` (unit P8.S5.R18: loop rows)
- `sections/P8_S5_h.tex` (unit P8.S5.R26: Theorem S, off-diagonal)
- `sections/P8_S6_a.tex` (unit P8.S6.R05: type bound and the degenerate diagonal part)

Method: for every numbered result (`\label{res:<id>}`, excluding the `.Ledger` / `.ledger` remarks and unnumbered remark `res:P8.S5.R18.rk`) the printed statement was compared against the Lean statement of the first root on its `\Lean` line (`rhq.py sig`/`src`, plus direct reads of `StatementPN.lean`, `RelevantZeroGramTerms.lean`, `NGAnalytic.lean`, `NGData.lean`, `StepHeightOfNormOne.lean`, `SpectralTiesReal.lean`, `RowsConc.lean`, `DimFormC.lean`, `KloostermanCosetSumLe.lean`, `PerRowC.lean`, `RowsOther.lean`, `NormalFormDualOrthogonalLast.lean`, `IsIdentityOfEqualFlags.lean`, and related files under `E:/Riemann Hypothesis/lean-archive/lean/src`), unfolding the structures and definitions it uses. Printed proofs and auxiliary notation paragraphs were checked where needed to verify convention coverage, explicit witnesses, or strengthened forms.

Convention for the verdicts: `EXACT` also covers (i) a printed form that is stronger, more general, or explicit in constants than the first Lean root and is proved in the text from Lean helper/component lemmas (noted per row), and (ii) sub-clauses matching secondary/helper Lean statements used identically in the assembly. `DEVIATION` and `WRONG` follow the audit criteria.

Totals: **43** results audited; **37 `EXACT`** (7 of them in a stronger, more general, or explicit form); **5 `DEVIATION`**; **1 `WRONG`**; **6** statements corrected (`P8.S5.R11.L1`, `P8.S5.R11.L7`, `P8.S5.R14.D1`, `P8.S5.R26.L2`, `P8.S6.R05.D1`, and the preceding definition of $\omega_N(\Lambda)$ for `P8.S6.R05.L6`); **`needs_proof_repair`: none** (`[]`).

Build verification after final edits:
- `P8_S5_e_audit` (`sections/P8_S5_e.tex`): OK, 23 pages, `undefined control sequences: 0`, `multiply defined labels: 0`.
- `P8_S5_f_audit` (`sections/P8_S5_f.tex`): OK, 18 pages, `undefined control sequences: 0`, `multiply defined labels: 0`.
- `P8_S5_g.tex`: unedited (all 11 results `EXACT`).
- `P8_S5_h_audit` (`sections/P8_S5_h.tex`): OK, 11 pages, `undefined control sequences: 0`, `multiply defined labels: 0`.
- `P8_S6_a_audit` (`sections/P8_S6_a.tex`): OK, 20 pages, `undefined control sequences: 0`, `multiply defined labels: 0`.

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| `P8.S5.R11.L1` | `Formalism.FourierDecayAlt.PN.Pts` (+ `NGData`, `LocalNG`, `ClassInput`..`PointSumInput`, `blockMinorWeight`, `BlockEndMinorsIntegral`) | **DEVIATION** | `(a)` claimed definitions work identically over any commutative ring, whereas `blockMinorWeight` requires `[NumberField E]`, `BlockEndMinorsIntegral` requires `[Field E]` and `IsIntegral ℤ`, `Point` requires $y_\alpha\ne0$, and commutative-ring `Loc.Pt` requires $y_\alpha\in K^\times$; `(c),(d)` used $k\in\N$ (`NGAt C1 r k`, `LocalInput ... k`) without binding $k$; Conventions line 8 also said $y/0=0$ was used only in `L4`. | `(a)` scoped commutative rings to points/minors/$M(w)$ with $y_\alpha\in K^\times$ (and fields with $y_\alpha\ne0$); `k` bound in `(c),(d)`; Conventions line 8 updated to cite `L4, L5`. |
| `P8.S5.R11.L2` | `Formalism.FourierDecayAlt.PN.MeanAmpJoint` | EXACT | Matches `MeanAmpJoint` and `mean_amplitude_joint` (abstract step derived in full via `fourth_reduction_identity`). | none |
| `P8.S5.R11.L3` | `Formalism.FourierDecayAlt.PN.RowNGJoint` | EXACT (explicit witness) | First root `RowNGJoint` quantifies `∃ Cn ≥ 0`; text prints the explicit constant $C_n=16+C_{\rm St}+12C_T+C_g(A+1)+C_B$ proved in the text via `NGNumbers` / `t_NGNumbers` (`abelian₂` uses `k - 1` in `ℕ`, convention $k\mathbin{\dot-}1$ stated on line 8). | none |
| `P8.S5.R11.L4` | `GlobalTheory.local_nongeneric_bound_record_family` (+ `NonGenericLocalBound`, `NGAt`, `RelG`, `Hp`, `PrimeTo`, `IsTermOver`, `Reps`, `vr`) | EXACT | Matches `NonGenericLocalBound` for $39\le C$, $4r+7\le k$; $y/0=0$ (`vr`, `BBne` denominator-free) and `0^0`/totality match and are stated in Conventions/local notation. | none |
| `P8.S5.R11.L5` | `Formalism.L2.SG.NGData.NOf2` (+ `toPts`, `ptPN`, `ptOf`, `Term.atPt`, `nmlOf`, `Jw`, `J2of`, `grpC`, `a2C`, `NGPt`, `NDPt`, `HPt`, `nPt`) | EXACT | All components agree; `a2C` divides by `J2of` using $y/0=0$ (Conventions line 8 updated so `L5` is listed alongside `L4`). | none (Conventions line 8 updated) |
| `P8.S5.R11.L6` | `Formalism.L2.SG.NGCut.StepClass` (+ `StepNormals`, `StepPoints`, `StepNormOne`, `StepHeight`, `StepSizes`) | EXACT | Matches all five geometric step predicates and `SizesRec` with $C_g^{\rm s}=\max(2C_g,0)$, $C_T^{\rm s}=\max(C_T,0)$ in `sizes_of_hypotheses`. | none |
| `P8.S5.R11.L7` | `Formalism.L2.SG.NGAnalytic.StepLocGenPinnedC` (+ `StepLocPinnedC`, `stepLocPinnedC_of_fam`, `famNG_holds`, `localMass_le_genericMass_const_nine`) | **DEVIATION** | Fault `(d)` symbol collision: $C_0$ (already bound by `For all g, C_0` for `Ctx`) was reused in `(C_1, C_0) = (39, C_0^{\rm n})` (`MR(C_0^{\rm n}, \rho)`). Also note `StepLocGenPinnedC` leaves `C1, C0n, e1` existential without `(SW1),(SW2)`, while the text prints the explicit witnesses $(39,9,2)$ proved under `(SW1),(SW2)`. | Reworded `(N5)` hypothesis in `L7` (and `P8.S5.R11` proof Step 3) to `with constants 39 and C_0^{\rm n} in place of (C_1, C_0)`. |
| `P8.S5.R11.L8` | `Formalism.L2.SG.NGAnalytic.StepPinExists` (+ `StepVanishPinned`, `measureInput_sc`, `StepThmBPinnedC`) | EXACT | Matches all four clauses in order, including arbitrary $(u,u')$ (no $u\ne u'$ assumption). | none |
| `P8.S5.R11.L9` | `Formalism.L2.SG.NGCut.MassDataAdmissible` (+ `StepChoiceConstantsC`, `bk`, `bkU`, `kapU`, `unscale`, `massDataValid_unscale`) | EXACT | Matches admissibility and $\kappa_U$-rescaling (`kapU`, `unscale`, `massDataValid_unscale`). | none |
| `P8.S5.R11` | `Formalism.L2.SG.RowsPos.RowNGP` | EXACT | All quantifiers, standing hypotheses `Hyp0` & `Stand` (`Ctx`), concentration tie, absolute convergence, and conclusion `RowNG` match `RowNGP`. | none |
| `P8.S5.R14.D1` | `Formalism.MainNotions.S.LocBessel` (+ `IsHCTypeW`, `besselJ`, `IsSection`, `jNormSq`, `bcWeight`, `Point`, `ptWeightFrom`, `turnPt`, `rootCoords`, `IsRootMeas`, `IsOrbQuot`, `OrbInt`) | **WRONG** | Clause `(a)` described $\pi,\pi'$ as `"continuous representations \pi,\pi' of G on finite-dimensional Hilbert spaces W_p, W_q"` (false for non-compact $G=\U(r_S+k,r_S+1)$). In Lean (`LocBessel`, `IsHCTypeW`, `IsHCTypeU`), $\pi,\pi'\colon M_N(\C)\to\End(W_{p/q})$ restrict via frames $g\in H$ (`IsFrameW`, `blockW`) to continuous unitary representations of $\U(k)\cong H_z, H_{z'}$ of HC type $\mathbf u,\mathbf u'$. Clauses `(b)-(e)` agree. | Replaced `(a)`'s description of $\pi,\pi'$ with maps $M_N(\C)\to\End(W_{p/q})$ whose restrictions to $H_z,H_{z'}$ are continuous unitary representations of Harish-Chandra type $\mathbf u,\mathbf u'$. |
| `P8.S5.R14.D2` | `Formalism.MainNotions.S.ThB.IsBPt` (+ `StdHyp`, `LocOk`, `BData`, `IsInCell`, `InterlaceS`, `ShapeS`, `IsCutS`, `ptLocS`) | EXACT | Matches all clauses `(a)-(d)`; `BData.hL` sets $\kappa=\kappa_{\mathsf P}$ (`kaRe D`) so $\kappa/\kappa_{\mathsf P}=1$, and `dist=0` is explained in `rem:P8.S5.R14.read`. | none |
| `P8.S5.R14.L1` | `Formalism.MainNotions.BesselShellMomentBounds.theorem_B_second_bound_64` | EXACT | Matches `theorem_B_second_bound_64` / `PathWeightComponents` with `C=64`. | none |
| `P8.S5.R14.L2` | `Formalism.MainNotions.TheoremBConstants.weights_le` (+ `weight_le`, `Fl_eq`, `alfProd_inv_le_b`, `sum_weighted_point_counts_le_cube`) | EXACT | All four parts `(a)-(d)` match the listed Lean theorems verbatim. | none |
| `P8.S5.R14.L3` | `Formalism.MainNotions.BesselShellMomentBounds.theorem_B_weighted_bound_one_place` (+ `BSum_le_of_onePlace`, `weighted_bound_rotated_of_one_place`) | EXACT (generalized) | First root specializes $P=(\forall v,\,\text{AllGaps}\dots)$ and $p=A_w(r_S+1)^2$; printed lemma gives the general $P=\text{True}$, $p\ge0$ form (`BSum_le_of_onePlace` / `weighted_bound_rotated_of_one_place` with `dist=0, e=5`), proved in the text. | none |
| `P8.S5.R14.L4` | `CompanionTheory.WaveGrid.WEnd.In91` (+ `CoefCC1`, `coefCC1_of`, `thrS_le`, `zuckT_thrS`, `zuckDualT_thrS`) | EXACT | Clauses `(a)-(c)` match `In91`, `CoefCC1`/`coefCC1_of` ($C_{gc}=43+\abs{c_3}+2$), and `thrS_le` / `zuckT_thrS` / `zuckDualT_thrS`. | none |
| `P8.S5.R14.L5` | `CompanionTheory.WaveGrid.WGlue.WLoc1` (+ `wLoc1N_of`, `wLoc1_of_N`) | EXACT | Matches `WLoc1` with $\kappa_{\rm third}=1$ (`LocOk ... ka b 1`, $c=-2i$, $T_z\kappa^{-2r_S}$, $T_{z'}\kappa^{-2r_S}$, $T_z,T_{z'}\ge1$) and `wLoc1_of_N`/`wLoc1N_of`. | none |
| `P8.S5.R14.L6` | `Formalism.MainNotions.FrameBoundFromBesselTorus.OneBesselTor` (+ `one_bessel_torus_bound`, `FrameBesselBound`, `frame_bound_of_bessel_torus`) | EXACT | Both `(a)` (`OneBesselTor` via `100 ≤ Cgf`) and `(b)` (`FrameBesselBound` with $\kappa$-exponent $2(2r_S+2)^2$, $\tau$-exponent $2(2r_S+2)$ from `frame_bound_of_bessel_torus ... Cgf 2`) match verbatim. | none |
| `P8.S5.R14` | `CompanionTheory.WaveGrid.weighted_bound_rotated_uniform` (+ `theoremBRotated`, `weighted_uniform_rotated_of_expansion_alt_alt`) | EXACT | Matches `WeightedBoundRotatedUniform` and explicit $C_{g,0}, C_b$ formulas of `weighted_uniform_rotated_of_expansion_alt_alt`. | none |
| `P8.S5.R18.D1` | `Formalism.MainNotions.S.TermTie` (+ `LoopTie`, `RowBound`, `RowsND`, `RowsDeg`, `RowsOne`, `clsND/Deg/One`, `gaG`, `FormAt`, `Params`, `XiHyp`) | EXACT | All four parts `(a)-(d)` match the corresponding Lean structures and definitions (with minor fields noted in the following remark). | none |
| `P8.S5.R18.L1` | `Formalism.HermitianLatticeCounting.LatticeSumBounds.NonDegSum` (+ `DegSum`, `SingleRowBound`, `GainSqrt`, `ExpSumLe'`) | EXACT (common $K_0$) | Lean has separate $K_0$ per bound; taking $\max(K_1,K_2,K_3)$ gives a single common $K_0$, proved in the text. | none |
| `P8.S5.R18.L2` | `Formalism.FourierDecayAlt.PB.LoopsJoint` (+ `LoopsInput`, `rowLoops_of_input`) | EXACT | Combines `LoopsJoint` and `LoopsGiveRows` (`rowLoops_of_input`, adding `AbsConv`) to conclude `(R1)` and `(R2)`. | none |
| `P8.S5.R18.L3` | `Formalism.L2.SG.LoopsEv.loopsAmp_at` (+ `params_at`, `loopsAmp_of_classes`, `loopsInput_of_amp`) | EXACT (generalized) | First root fixes `Y.tO u u'`; text states the version for any system $\mathcal X$ with $\Gamma_1\ge0$, $\sum\norm{\mathbf v_{\mathfrak t}}<\infty$, $s_0\le k$, proved via `params_at`, `loopsAmp_of_classes`, and `loopsInput_of_amp`. | none |
| `P8.S5.R18.L4` | `Formalism.L2.SG.LoopTieOf.rowsSC_at` (+ `oneSC_at`, `JtPin`, `WRowPin`, `FibreCount`, `GamPin`) | EXACT | Matches `rowsSC_at` and `oneSC_at`. | none |
| `P8.S5.R18.L5` | `Formalism.L2.SG.LoopsTies.loop_evaluation_threshold_zero` (+ `ConcAt0`) | EXACT | Matches `loop_evaluation_threshold_zero` verbatim. | none |
| `P8.S5.R18.L6` | `GlobalTheory.T.loopRowBounds_along_family_largeGaps` (+ `rows_along_family`, `TermVolumeSmallCellBound`, `RowsND/Deg/One`) | EXACT | Matches `loopRowBounds_along_family_largeGaps` / `rows_along_family` clause by clause. | none |
| `P8.S5.R18.L7` | `GlobalTheory.T.stabiliserCovolume_relevantTerm_le_heightPow` (+ `volRC`, `covR`, `TieHyp`, `PvalForm`) | EXACT | Matches `stabiliserCovolume_relevantTerm_le_heightPow` (`1` when no pinned lift). | none |
| `P8.S5.R18.L8` | `GlobalTheory.T.localBesselJFactor_all_words_of_gap` (+ `JFactN`, `Choice`, `WuBessel`, `P1`, `j1`) | EXACT | Matches `localBesselJFactor_all_words_of_gap` / `JFactN`. | none |
| `P8.S5.R18.L9` | `GlobalTheory.CovNFormulaPf.main` (+ `CovNFormula`, `muNB`, `covWinN_of`) | EXACT | Matches `CovNFormula` ($e_N=r_S^2+r_S/2$) and `covWinN_of`. | none |
| `P8.S5.R18` | `Formalism.L2.SG.ThmSOwn.LoopRowS` (+ `loop_rows_closed_gap`, `loopRows_of_rowsFinDim_alt`, `PX.RanksF`) | EXACT | Matches `LoopRowS 3 C sel` (discharging the five internal inputs of `loop_rows_closed_gap`). | none |
| `P8.S5.R26.L1` | `Formalism.L2.SG.Pf.normTie` (+ `K0_eq_K_of_degSet_eq_zero`, `kmat_eq`, `kmat_iso`) | EXACT | Matches `normTie` and `isoNorm` (`K0_eq_K_of_degSet_eq_zero`). | none |
| `P8.S5.R26.L2` | `Formalism.L2.SG.SpectralTiesReal.theoremS_rec` | **DEVIATION** | Fault `(e)` undefined object: `(A6)` (and Step 4 of the proof) wrote `n_{0c}(\mathbf B)` (leaked Lean field name `B.n0c`) instead of the paper's defined symbol $n_0(\mathbf B)$ (`P8.S5.R06.L1, L3`). Remaining clauses match `theoremS_rec`. | Replaced `n_{0c}(\mathbf B)` with `n_0(\mathbf B)` in `(A6)`, and `n_{0c}` with `n_0` in Step 4 of the proof. |
| `P8.S5.R26` | `Formalism.L2.SG.TheoremSConclusion.theoremS_of_conj` | EXACT | Matches `theoremS_of_conj` (`1 ≤ C4`, `Cthr ≤ CA`, `1 ≤ CA`, `0 ≤ C`, `C ≤ CA`, `0 ≤ Cn`, `(T1)-(T7)`, and both inequalities; `rem:P8.S5.R26.constants` notes unused `C4, C`). | none |
| `P8.S5.R26.C1` | `GlobalTheory.CarrierGap.offDiag` (+ `TheoremSSelected`, `RanksRow`, `LoopRowS`) | EXACT | Matches `offDiag` verbatim (`C_0=3`, `(CH)` -> `TheoremSClosedHypotheses`). | none |
| `P8.S6.R05.D1` | `Formalism.L2.SG.KappaOffDiagonal.TypeAt` (+ `TypeC`, `KTwoHypotheses`, `ConcTie`, `k2a`, `k2e`, `k2Del`, `k2S`, `k2sg`, `k2ends`) | **DEVIATION** | Clause `(T5)`, recalling `ConcTie` (`RowsConc.lean:57-63`), omitted `MeasCompatψ X ψ` (`the measure compatibility of \psi`). Other clauses `(T1)-(T5)` match. | Restored `, the measure compatibility of \psi` in `(T5)`. |
| `P8.S6.R05.L1` | `Formalism.L2.SG.KappaOffDiagonal.IrrVecC` (+ `irrVec_nohyp`, `JPosC_holds`, `DelC`, `CosetsC`, `kloostermanCosetSum_le`, `DimFormC`, `PgLeC`) | EXACT (stronger/explicit forms) | `(a)` states unconditional `irrVec_nohyp` (`CovolumeSpans.lean:28`) instead of conditional `IrrVecC`; `(b)` states `one_le_index_of_relevant` needing only `(K6)` instead of `JPosC`; `(d)` states `kloostermanCosetSum_le` with `ccOf CH Cl ≤ 21 + 4\|CH\|` for all $C_H\in\R$ instead of $0\le C_H$, $\exists C_c$ of `CosetsC`; `(c),(e),(f)` match `DelC`, `DimFormC`, `PgLeC`. | none |
| `P8.S6.R05.L2` | `Formalism.L2.SG.RowsConc.NormExpDegC` | EXACT | Matches `NormExpDegC` and norm expansion notation of `P8.S2.R06`. | none |
| `P8.S6.R05.L3` | `Formalism.L2.SG.RowsOther.kppDiag_of_pairs` (+ `PairsDeg`, `PairsDegAmp`, `GGBound`, `RowOrth`, `CorankPos`) | EXACT | Matches `kppDiag_of_pairs` and intermediate inequality via `pairAbs_le_ampSum`. | none |
| `P8.S6.R05.L4` | `Formalism.L2.SG.KappaOffDiagonal.fin_bound` (+ `rank_bound`, `label_sum`, `k2A1`) | EXACT | Matches `fin_bound` verbatim. | none |
| `P8.S6.R05.L5` | `Formalism.MainNotions.KappaEndpoints.rank_contribution_le` (+ `final_sum_bound`) | EXACT | Matches `rank_contribution_le` (bounded on $1\le j\le r_S$) and `final_sum_bound`. | none |
| `P8.S6.R05.L6` | `GlobalTheory.TypeAsm.AmpP` (+ `AmpAt`, `NF`, `NF.om`, `GlobalTheory.HL.invVol`, `omI`, `omT`) | **DEVIATION** | Preceding definition paragraph `Normal forms and the index weight` (`P8_S6_a.tex:188`), which defines $\omega_N(\Lambda)$ (`GlobalTheory.HL.invVol`, used in `L6`), wrote `"an infinite index being read as 0"` without Lean's $y/0=0$ totality convention (`P8_S6_a.tex:9` Conventions omits $y/0=0$). Lemma `L6` itself matches `AmpP`/`AmpAt` verbatim. | Added `and a quotient y/0 as 0` to the definition of $\omega_N(\Lambda)$ before `L6`. |
| `P8.S6.R05.L7` | `GlobalTheory.TypeAsm.PairsP` (+ `PairsAt`, `pair_count_bound_of_siegel_mass`, `datBd`, `pairBd`, `IsDat`, `Trip`) | EXACT (explicit witness) | First root `PairsP` quantifies `∃ Ch Cp ≥ 0`; text adds the explicit witness `C_p = 16` from `pair_count_bound_of_siegel_mass` (line 79: `⟨Ch, 16, ...⟩`). | none |
| `P8.S6.R05` | `GlobalTheory.rowsPos_typeP` (+ `TypeP`, `KppDiagP`) | EXACT (documented sign) | `(i)` includes $C_0^\sharp\ge0$, already documented in `rem:P8.S6.R05.form` (`P8_S6_a.tex:354`: `"without the sign; the proof gives C_0^\sharp \ge 0"`). `(ii)` matches `KppDiagP`. | none |

## Details for WRONG and DEVIATION

### P8.S5.R11.L1 (DEVIATION; corrected)

1. Clause `(a)` ended with `"The same definitions are used with $E$ replaced by any commutative ring."` In Lean, however:
   - `Formalism.MainNotions.S.Point` (`Point.lean:11-13`) is defined over `[Zero K]` with non-zero entries:
     ```lean
     def Point (K : Type*) [Zero K] (i : ℕ) : Type _ :=
       {bs : List (K × ℕ) // (∀ b ∈ bs, b.1 ≠ 0 ∧ 1 ≤ b.2) ∧ (bs.map Prod.snd).sum = i}
     ```
   - `Formalism.MainNotions.S.Loc.Pt` (`FractionFieldToGenericStalkAlgebraMapEq.lean:162-165`), used over general commutative rings `K`, requires unit entries (`Eˣ`):
     ```lean
     structure Pt (E : Type) [CommRing E] (n : ℕ) where
       blocks : List (Eˣ × ℕ+)
       size : (blocks.map (fun b => (b.2 : ℕ))).sum = n
     ```
   - `Formalism.HermitianLatticeCounting.ExpansionTerms.blockMinorWeight` (`UnipotentStabiliserCharacterisation.lean:91-94`) requires `[Field E] [NumberField E]`, and `BlockEndMinorsIntegral` (`lines 95-97`) requires `[Field E]` and `IsIntegral ℤ`.
   Changed `(a)` to state precisely that points, block-end minors $D_{e_\alpha}(w)$, and $M(w)$ are used in the same way over any field (with $y_\alpha\ne0$), and over any commutative ring $K$ with entries $y_\alpha\in K^\times$ (while $\mathrm{bw}(w)$ and integrality require the number field $E$).

2. In `(c)` and `(d)` (`NGAt` and `LocalInput`, `StatementPN.lean:103, 221`):
   ```lean
   def NGAt (C1 r k : ℕ) : Prop := ...
   def LocalInput (C1 C0 k : ℕ) : Prop := ...
   ```
   the natural-number parameter $k\in\N$ was used in `NG(C_1, \mathsf r, k)` without being quantified alongside $C_1,C_0$. Added `k\in\N` to the parameter lists in both `(c)` and `(d)`.

3. In Conventions (`P8_S5_e.tex:8`), `Formalism.L2.SG.NGData.a2C` (`NGData.lean:43-44`) divides by `J2of Y u u' νq γ` using Lean's $y/0=0$ convention (`a2C` returns $0$ when `J2of = 0`), so `(this is used only in \cref{res:P8.S5.R11.L4})` was updated to `(this is used in \cref{res:P8.S5.R11.L4,res:P8.S5.R11.L5})`.

### P8.S5.R11.L7 (DEVIATION: symbol collision; corrected)

Lean (`NGAnalytic.lean:298-315`):
```lean
def StepLocGenPinnedC : Prop :=
  ∀ Cg cb Cw cT CT C0 : ℝ, ∃ C1 C0n : ℕ, ∃ CSt : ℝ, 0 ≤ CSt ∧ ∃ C'₀ Cl₀ : ℝ, ∀ C' Cl : ℝ, C'₀ ≤ C' → Cl₀ ≤ Cl →
    ... Ctx Cg cb Cw cT CT C0 C' Cl D large₂ X Y u u' → ...
        PN.LocalInput (Y.tO u u') (NOf2 Y u u' (sc s ν) ν ng) C1 C0n D.R.k ∧ ...
```
In Lean, the standing-numerical-data constant `C0` and the mass-ratio exponent `C0n` have distinct names. The printed lemma introduced $C_0$ in `"For all \mathbf g, C_0"` and then reused $C_0$ as a tuple slot on the left side of `"(C_1, C_0) = (39, C_0^{\rm n})"` (fault `(d)`). Changed the phrase in `P8_S5_e.tex:245` (and matching line `309` in the proof of `P8.S5.R11`) to `"satisfy (N5) with constants 39 and C_0^{\rm n} in place of (C_1, C_0)"`. (Note also that `StepLocGenPinnedC` states existence of `C1, C0n, e1` without `(SW1),(SW2)`, while the text prints the explicit values $(39,9,2)$ obtained in the Lean proof from `localMass_le_genericMass_const_nine`, `local_nongeneric_bound_record_family`, and `stepLocGenPinnedC_of_loc`.)

### P8.S5.R14.D1 (WRONG; corrected)

Lean (`RelevantZeroGramTerms.lean:460-488`, `94-97`, `138-140`):
```lean
def IsHCTypeU (k : ℕ) (u : Fin k → ℝ) (π : Matrix (Fin k) (Fin k) ℂ → (H →L[ℂ] H)) : Prop :=
  Nontrivial H ∧ FiniteDimensional ℂ H ∧ IsURepOn (UJset (allPos k)) π ∧
    IsKTypeOf (allPos k) π (Formalism.QuantumDeterminants.lowK (allPos k) u) ⊤

def IsHCTypeW (k r : ℕ) (z : Fin (2 * r + k + 1) → ℂ) (u : Fin k → ℝ)
    (π : Matrix (Fin (2 * r + k + 1)) (Fin (2 * r + k + 1)) ℂ → (H →L[ℂ] H)) : Prop :=
  ∃ g, IsFrameW k r z g ∧ IsHCTypeU k u (fun h => π (g * blockW k r h * g⁻¹))

structure LocBessel (k r : ℕ) where
  ...
  π : Matrix (Fin (2 * r + k + 1)) (Fin (2 * r + k + 1)) ℂ → (Wp →L[ℂ] Wp)
  hπ : IsHCTypeW k r z u π
  ...
  π' : Matrix (Fin (2 * r + k + 1)) (Fin (2 * r + k + 1)) ℂ → (Wq →L[ℂ] Wq)
  hπ' : IsHCTypeW k r z' u' π'
```
The printed `(a)` (`P8_S5_f.tex:10`) called $\pi,\pi'$ `"continuous representations \pi,\pi' of G on finite-dimensional Hilbert spaces W_p,W_q"`, which is mathematically false because the non-compact group $G=\U(r_S+k,r_S+1)$ has no non-trivial finite-dimensional unitary representations; in Lean, $\pi$ and $\pi'$ are ambient matrix maps $M_N(\C)\to\End(W_{p/q})$ required via `IsHCTypeW` only to restrict (through a frame for $z$, resp.\ $z'$) to continuous unitary representations of $H_z\cong\U(k)$ and $H_{z'}\cong\U(k)$ of Harish-Chandra type $\mathbf u$ and $\mathbf u'$. Replaced that clause in `(a)` accordingly; the printed proofs in `P8_S5_f.tex` already evaluate $\pi,\pi'$ only on $H_z,H_{z'}$ (e.g.\ in Step 4(ii) of `P8.S5.R14.L5`).

### P8.S5.R26.L2 (DEVIATION: undefined object; corrected)

Lean (`SpectralTiesReal.lean:177-178`) passes `Formalism.L2.SG.MassDataForm.RowFormC`, matching the row-form identity of `P8.S5.R06.L3`, where the field `n0c` is denoted $n_0(\mathbf B)$. The printed `(A6)` (`P8_S5_h.tex:64`) and Step 4 of its proof (`P8_S5_h.tex:83`) printed the leaked Lean field name $n_{0c}(\mathbf B)$ (and $n_{0c}$), which is undefined in the paper (fault `(e)`). Replaced $n_{0c}(\mathbf B)$ with $n_0(\mathbf B)$ in `(A6)` and $n_{0c}$ with $n_0$ in the proof.

### P8.S6.R05.D1 (DEVIATION; corrected)

Lean (`RowsConc.lean:57-63`):
```lean
def ConcTie {D : D7} (X : HidaSetting D) (Y : Full X) : Prop :=
  X.LevelSubgroupNormalized ∧ (∀ u, Formalism.L2.SG.PoincareInHH.Cut.NeatKu X u Y.hK) ∧ (∀ u, duC X Y u = (D.duS u : ℝ)) ∧ DstC X = D.what₂.Dstar ∧
    Formalism.L2.SG.WuDecay.WuDecay X ∧ Integrable X.ph (Formalism.L2.SG.ProjRows.muInf X.B.I) ∧
    (∃ (hb : Formalism.L2.SG.AdBridge.AdBridgeIso X.B.I) (ψ : AddChar (Formalism.MainNotions.GlobalTheoryTheory.GenusMassVolumes.AF X.B.I.F) ℂ),
      X.MeasTie hb ∧ Formalism.MainNotions.GlobalTheoryTheory.GenusMassVolumes.IsCharAF X.B.I.F ψ ∧ Formalism.L2.SG.LocVol.IsStdChar ψ ∧
      Formalism.L2.SG.MassDataConc.MeasCompatψ X ψ ∧ (∀ w, Formalism.L2.SG.LocVol.LocCompatX X ψ w) ∧ Formalism.L2.SG.Pf.LocCP.LocTied D) ∧
    TFrameAt D
```
Clause `(T5)` in `P8_S6_a.tex:58` recalled the concentration tie from `P8.S5.R11.L6` (`P8_S5_e.tex:215`), but omitted the conjunct `MeasCompatψ X ψ` (`the measure compatibility of \psi`). Added `, the measure compatibility of $\psi$` to `(T5)`.

### P8.S6.R05.L6 (DEVIATION: silent totality convention; corrected)

Lean (`IsHermND.lean:86-88` and `NormalFormDualOrthogonalLast.lean:110`):
```lean
def invVol {G : Type*} [Group G] (K0 K : Subgroup G) : ℝ :=
  (K.relIndex K0 : ℝ) / (K0.relIndex K : ℝ)

def om (Λ : Submodule (𝓞 K) V) : ℝ := GlobalTheory.HL.invVol (N.Gam (N.Ref (latL N.F N.F' Λ))) (N.Gam Λ)
```
When `[K₀ : K₀ ∩ K]` (`K0.relIndex K`) is infinite, Mathlib's `relIndex` returns `0 : ℕ`, and `ℝ` division `(K.relIndex K0 : ℝ) / 0` evaluates to `0` by Lean's totality convention $y/0=0$. The definition of $\omega_N(\Lambda)$ preceding `P8.S6.R05.L6` (`P8_S6_a.tex:188`) wrote `"an infinite index being read as 0"` without mentioning $y/0=0$, and `P8_S6_a.tex:9` Conventions did not state $y/0=0$. Added `"and a quotient $y/0$ as $0$"` so $\omega_N(\Lambda)$ is defined on all $\Lambda$ matching `invVol` and `L6, L7` need no proof repair.

## Cross-references and verified helper strengthenings

- Definitions cited from earlier parts/chunks (`P3.S4.R01`–`R19`, `P6.S6.R43a`–`f`, `P8.S2.R01`, `P8.S2.R04`, `P8.S2.R05`, `P8.S2.R06`, `P8.S3.R01`, `P8.S4.R07`, `P8.S4.R31`, `P8.S5.R03`, `P8.S5.R06`, `P8.S5.R07`) were taken as printed there unless a definition was unfolded inside the present units' Lean files (`ConcTie`, `LocBessel`, `NGData`, `TermTie`, `LoopTie`, `TypeAt`, `NF`).
- Stronger/more general/explicit `EXACT` forms are all proved directly in the printed proofs from cited Lean helper theorems: `P8.S5.R11.L3` (`NGNumbers`), `P8.S5.R14.L3` (`BSum_le_of_onePlace`, `weighted_bound_rotated_of_one_place`), `P8.S5.R18.L1` (max of the three `K_0`'s), `P8.S5.R18.L3` (`params_at`, `loopsAmp_of_classes`, `loopsInput_of_amp`), `P8.S6.R05.L1` (`irrVec_nohyp`, `one_le_index_of_relevant`, `kloostermanCosetSum_le` + `ccOf CH Cl ≤ 21 + 4|CH|`), and `P8.S6.R05.L7` (`pair_count_bound_of_siegel_mass`). `P8.S6.R05(i)`'s $C_0^\sharp\ge0$ was already documented in `rem:P8.S6.R05.form`.
