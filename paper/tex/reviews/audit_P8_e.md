# Statement audit, batch P8_e

Files:
- [`P8_S4_f.tex`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex) (unit `P8.S4.R07` with `L1`–`L8` and theorem `P8.S4.R07`)
- [`P8_S4_g.tex`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S4_g.tex) (unit `P8.S4.R31`)
- [`P8_S5_a.tex`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S5_a.tex) (unit `P8.S5.R03` with `L1`–`L7` and proposition `P8.S5.R03`)
- [`P8_S5_b.tex`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S5_b.tex) (unit `P8.S5.R24` with `L1`–`L7` and proposition `P8.S5.R24`)
- [`P8_S5_c.tex`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S5_c.tex) (unit `P8.S5.R06` with `L1`–`L11` and proposition `P8.S5.R06`)
- [`P8_S5_d.tex`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S5_d.tex) (unit `P8.S5.R07`)

Source of truth: the Lean 4 formalization at [`lean-archive/lean/src`](file:///E:/Riemann Hypothesis/lean-archive/lean/src) (read only), inspected via `rhq.py sig`/`src`/`file` and direct file reads.
Scope: all **39** numbered `\label{res:<id>}` items across the six files (`9` in `P8_S4_f.tex`, `1` in `P8_S4_g.tex`, `8` in `P8_S5_a.tex`, `8` in `P8_S5_b.tex`, `12` in `P8_S5_c.tex`, `1` in `P8_S5_d.tex`; excluding the ledger remark `res:P8.S5.R03.Ledger` in `P8_S5_a.tex` and all unnumbered / `rem:` remarks). Adjacent unnumbered notation paragraphs and downstream cross-reference remarks were also checked for consistency.

Verdict rubric:
- **EXACT**: agrees with the first Lean root (plus listed companion declarations), or states a stronger/more general/explicit-witness form proved in the text or formalization (documented per row).
- **DEVIATION**: differs from Lean while remaining true on its intended range — e.g., omitted totality conventions (`\sqrt x = 0` for `x < 0`) or truncated `\N` subtraction (`a - b`), same-scope symbol collisions (`(d)`), or leaked undefined Lean field names (`(e)`).
- **WRONG**: false, ill-defined on part of its stated domain, or directly contradicts Lean's mathematical definition (here, complex-conjugating `D_j(g)`).

Totals: **39** numbered results audited:
- **EXACT**: `34`
- **DEVIATION**: `4` (`P8.S4.R07.L1`, `P8.S4.R07.L8`, `P8.S4.R07`, `P8.S5.R24`)
- **WRONG**: `1` (`P8.S4.R31`)
- **Statements corrected**: `5` numbered results (`P8.S4.R07.L1`, `P8.S4.R07.L8`, `P8.S4.R07`, `P8.S4.R31`, `P8.S5.R24`), plus one unnumbered downstream usage paragraph ([`P8_S5_a.tex#L325`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S5_a.tex#L325)) where `n_{0c}` was unified to `n_0` without altering any numbered statement in `P8_S5_a.tex`.
- **Proofs needing repair (`needs_proof_repair`)**: `none` (`[]`) — every corrected statement remains completely proved by the existing proof text (with matching notation updates applied to proofs where needed).

Recompilation (`python -X utf8 "E:/Riemann Hypothesis/paper/tex/build_section.py" "<file>" --name <key>_audit`):
- `P8_S4_f_audit` ([`P8_S4_f.tex`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex)): `OK`, `29` pages, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 16 (max 60pt)` (`42` expected cross-file undefined references).
- `P8_S4_g_audit` ([`P8_S4_g.tex`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S4_g.tex)): `OK`, `14` pages, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 0 (max 0pt)` (`28` expected cross-file undefined references).
- `P8_S5_a_audit` ([`P8_S5_a.tex`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S5_a.tex)): `OK`, `19` pages, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 1 (max 13pt)` (`31` expected cross-file undefined references).
- `P8_S5_b_audit` ([`P8_S5_b.tex`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S5_b.tex)): `OK`, `19` pages, `undefined control sequences: 0`, `multiply defined labels: 0`, `overfull boxes > 10pt: 8 (max 47pt)` (`34` expected cross-file undefined references).
- `P8_S5_c.tex` and `P8_S5_d.tex`: unedited (`0` diff lines against originals).

Original file backups prior to edits: `paper/tex/build/scratch_audit_P8_e/orig/`.

---

## Summary Table

### [`P8_S4_f.tex`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex) (9 numbered results)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| `P8.S4.R07.L1` | `Formalism.FourierDecayAlt.C.HidaSetting` (+ 25 roots) | **DEVIATION** | Fault `(a)`: `(TT')^{-1/2}` and `(...)^{1/2}` in `\lambda'_b(w)` and `\hat\lambda'_b(B)` were classically undefined/non-real for `TT'<0` or negative radicands (whereas Lean `lamPrimeSq`, `thrP`, `lamPrimeHat` use `Real.sqrt` and Conventions sets `\sqrt x=0` for `x<0`); the `\N`-subtraction parenthetical covered only `2(b-1)+s-1`, omitting `m-1` in `(a)` and `2b-1`, `2(b-1)`, `2b-2`. | Replaced `(TT')^{-1/2}` with `\sqrt{TT'}^{-1}` and outer `(...)^{1/2}` with `\sqrt{...}` in `\lambda'_b(w)` and `\hat\lambda'_b(B)`; expanded the parenthetical to explicitly specify `\N`-subtraction in `m-1` (in `(a)`) and `2b-1`, `2(b-1)`, `2b-2`, `2(b-1)+s-1` across `\lambda_{b,s}`, `\lambda'_b`, `\hat x_b`, `\hat\lambda_{b,s}`, `\hat\lambda'_b`. |
| `P8.S4.R07.L2` | `Formalism.FourierDecayAlt.PB.RealInputs` (+ 10 roots) | EXACT | Matches `PB.RealInputs`, `J.Frames`, `J.WaveFn`, and `TB.Data.*`. | none |
| `P8.S4.R07.L3` | `Formalism.L2.SG.SpectralTiesReal.CarrierFull` (+ 30 roots) | EXACT | Matches `CarrierFull`, `STies`, `IsDFrame`, `IsPtRep`, `nW`, `nHead`, `Hyp0`, `SzHyp`, `TopTie`, `VJoint`, `BuiltFromX` / `LevTower`. | none |
| `P8.S4.R07` | `GlobalTheory.CarrierGap.carrierP` (+ 8 roots) | **DEVIATION** | Fault `(d)` symbol collision: the universal bound `C_0'` of `\mathrm{Hyp}_0(\dots,C_0')` (`C0f`, requiring `C_0'\ge 1`) and the existential threshold `C'_0` on `C'` (`C'₀` in Lean `CarrierP`) were visually indistinct (`C_0'` vs `C'_0`). | Renamed the existential threshold `C'_0` to `C'_{\mathrm{thr}}` in `P8.S4.R07` (`L171`) and its proof (`L408, L410`). |
| `P8.S4.R07.L4` | `Formalism.FourierDecayAlt.P.real_inputs_concrete_holds` (+ 11 roots) | EXACT | Matches `real_inputs_concrete_holds` and `real_inputs_by_parts` (`P1`–`P8` -> `RealInputsConcrete`). | none |
| `P8.S4.R07.L6` | `Formalism.FourierDecayAlt.KB.BuiltBounds2Cpt` (+ 15 roots) | EXACT | Clauses `(a)`–`(e)` match `BuiltBounds2Cpt` (`ThmPPos`, `IntAll`, `WaveByPlaces`/`HidaCurvatureBarriers`, `LiftBelowTop`/`LiftTopDiag`/`ThresholdsLift`, `SumFormConcrete`) with explicit witness `\lambda^{\rm top}(b)_v` matching `TopLocalBuiltPlaces.topLocB` (`T,T'>0` forced by `HidaSetting.hT`). | none |
| `P8.S4.R07.L5` | `Formalism.FourierDecayAlt.P.jct_parts_loc_cpt` (+ 10 roots) | EXACT | Matches `jct_parts_loc_cpt` and `BuiltInputs` (supplying `P1`–`P6`, `P8`). | none |
| `P8.S4.R07.L7` | `Formalism.FourierDecayAlt.P.RealInputsCompactSupport.real_inputs_closed_compact_support_of` (+ 6 roots) | EXACT | Matches `real_inputs_closed_compact_support_of` and `ArchimedeanUniformConstantsCompactSupport`, with `j^{\rm mod}_v` matching `JCT.jvModel`. | none |
| `P8.S4.R07.L8` | `Formalism.L2.SG.Pf.CarrierXAll.carrierXSideP_of_leaves` (+ 10 roots) | **DEVIATION** | Fault `(d)` symbol collision: same collision between the universal input `C_0'` of `\mathrm{Hyp}_0` (`C0f`) and the existential threshold `C'_0` (`C'₀` in `CarrierSideBoundPositive`). | Renamed the existential threshold `C'_0` to `C'_{\mathrm{thr}}` in `P8.S4.R07.L8` (`L366`) and its proof (`L379`). |

### [`P8_S4_g.tex`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S4_g.tex) (1 numbered result)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| `P8.S4.R31` | `GlobalTheory.BpDiscreteSeriesTwoInputs.pointwise_bound_discreteSeries` (+ 7 roots) | **WRONG** | **Wrong formula (`L20`)**: under `\langle x,y\rangle_H=\bar x^{\mathsf T}Hy`, `D_j(g)=\det(\langle gv'_b,v_a\rangle_H)_{a,b<j}` was the complex conjugate of Lean's `Zhat`/`Dmin`/`Dl` (`herm (Hpk k r) (g *ᵥ v'_b) (v_a) = \langle v_a,gv'_b\rangle_H`). **Two fault `(d)` collisions**: `(1)` `c` was simultaneously the `SN` gap bound (`L22`, `L57`) and HC index (`a < c`, `L22`) / big-cell vector `c\in\C^{r_S+1}` (`L57–59`, `L139, L141`); `(2)` `(C)` wrote `a,b\in G` (`g\mapsto F(agb)`) in the same scope as HC cloud indices `a,a'` (`(S3)–(S6)`) and C.1 fixed `a,b`. Note: `(C)` states the unconditional theorem (`discreteSeriesCoef_pointwiseBound`), `(B)` adds absolute convergence (proved in text), `(A)` gives `C\ge0, c,c'\ge0` and explicit `\Xi_{\mathbf s}` (already noted in `rem:P8.S4.R31.read`). | Fixed `D_j(g)=\det(\langle v_a,gv'_b\rangle_H)_{a,b<j}` in `L20`; renamed the `SN` gap parameter `c` to `\mathsf c` in `L22, L57` and proofs `L139, L141`; renamed `a,b\in G` to `g_1,g_2\in G` (`g\mapsto F(g_1gg_2)`) in `L44`. |

### [`P8_S5_a.tex`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S5_a.tex) (8 numbered results)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| `P8.S5.R03.L1` | `Formalism.L2.SG.Pf.LocModel.prod_bounds` (+ 2 roots) | EXACT | Matches `prod_bounds`, `prod_lower_third`, and `ratio_bounds`. | none |
| `P8.S5.R03.L2` | `Formalism.L2.SG.Pf.DensLoc.DensAllAt` (+ 7 roots) | EXACT | Matches `DensAllAt` / `densAllAt_of_tied` and `densLocBound_at`. | none |
| `P8.S5.R03.L3` | `Formalism.L2.SG.DataCut.PlacesOver` (+ 5 roots) | EXACT (stronger `(iii)`) | `(i)–(ii)` match `PlacesOver`/`densSum`; `(iii)` drops the unused `m+f+5\le k` assumption of `AlpBound` (`alpBound_body`), explicitly noted at `L125`. | none |
| `P8.S5.R03.L4` | `Formalism.L2.SG.DataCut.TopUnram` (+ 4 roots) | EXACT | Matches `TopUnram`, `ktopG_hasSum`, and `ktop_sub_posSemidef`. | none |
| `P8.S5.R03.L5` | `Formalism.L2.SG.Pf.SupportVec` (+ 6 roots) | EXACT | Matches companion `Formalism.L2.SG.SupportG.SupportVec` and `n0_eq_of_normG_eq`. | none |
| `P8.S5.R03.L6` | `Formalism.L2.SG.Pf.Coef.rowsDatumP_of_deep` (+ 16 roots) | EXACT | Matches `RowsDatumP` and `rowsDatumP_of_deep` / `CutLeavesDeep_outright`. | none |
| `P8.S5.R03.L7` | `Formalism.L2.SG.DataCut.dom_points` (+ 6 roots) | EXACT | Matches `dom_points` / `density_gram_matrix_sub_posSemidef`. | none |
| `P8.S5.R03` | `Formalism.L2.SG.Pf.Coef.rowsDatumP_of_deep` (+ 8 roots) | EXACT | Matches `PB.DensInput`, `DensInputAt`/`densInputT_holds`, `PB.RowsInput`, `RowsInputP`, and `PrimeHyp`. | *(Non-numbered usage paragraph [`L325`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S5_a.tex#L325) updated `n_{0c} -> n_0` for consistency with `P8.S5.R06`.)* |

### [`P8_S5_b.tex`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S5_b.tex) (8 numbered results)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| `P8.S5.R24.L1` | `Formalism.L2.SG.Closed.CovolRef_outright` (+ 12 roots) | EXACT | Matches `CovolRef` (using `ref_u` on both factors, matching `refNX X u`). | none |
| `P8.S5.R24.L2` | `Formalism.L2.SG.Pf.NcReal.JX.placeStep` (+ 8 roots) | EXACT | Matches `placeStep`, `JacGauge`, and `DisintLoc`. | none |
| `P8.S5.R24.L3` | `Formalism.L2.SG.Closed.AprimeInf_holds` (+ 10 roots) | EXACT | Matches `AprimeInf` / `aprime_infinite_real` (including explicit `\mathrm{GD}(\epsilon_v)`). | none |
| `P8.S5.R24.L4` | `Formalism.L2.SG.Closed.RealBracket_holds` (+ 11 roots) | EXACT | Matches `RealBracket` (`(G1)`, `(G2)`, `(M1)`, `(M2)`, `A_\infty(u',a')`). | none |
| `P8.S5.R24.L5` | `Formalism.L2.SG.Pf.NcS.SplitPf.splitOm_of_intWitt` (+ 11 roots) | EXACT | Matches `SplitOm` (`splitOm_of_intWitt`, including totality conventions for `+\infty`, non-convergence, and `\Pi>0`). | none |
| `P8.S5.R24.L6` | `Formalism.L2.SG.Pf.NcVal.OmVSt.OmVZ.omV_holdsX` (+ 9 roots) | EXACT | Matches `OmV` / `omV_holdsX` and `aP`/`etaV`. | none |
| `P8.S5.R24.L7` | `Formalism.L2.SG.RealObj.EnergyConvJ.BM.realObj_inInfinityX_jsz` (+ 9 roots) | EXACT | Matches `realObj_inInfinityX_jsz`, `InInfinityX`, `GapHyp`, and `UniqGap`. | none |
| `P8.S5.R24` | `Formalism.L2.SG.Pf.NcAllC.ncTieC_of_closed` (+ 26 roots) | **DEVIATION** | Fault `(e)` undefined objects: `(i)` (and Steps 1, 3, 5 of its proof) printed the raw Lean field names `n_{0c}(b)`, `\mathrm{al}(b)`, `\mathrm{vol}_{Ha'}(b)=\mathrm{vol}_G(b)`, and `\mathrm{vol}_H(b), \mathrm{vol}_N(b), \mathrm{vol}_{N'}(b)`, instead of the paper's defined `P8.S5.R06.L1` symbols `n_0(b)`, `\alpha(b)`, `v_{H',a}(b)=v_G(b)`, `v_H(b), v_N(b), v_{N'}(b)`. Other clauses (including placeholder `(MD)` matching `ncTieAllS_of` and `\det S_{u'}\ne0` proved in Step 2 via `standard_gram_nondegenerate`) match. | Replaced `n_{0c}`, `\mathrm{al}`, `\mathrm{vol}_{Ha'}`, `\mathrm{vol}_G`, `\mathrm{vol}_H`, `\mathrm{vol}_N`, `\mathrm{vol}_{N'}` with `n_0`, `\alpha`, `v_{H',a}`, `v_G`, `v_H`, `v_N`, `v_{N'}` in `(i)` (`L285–289`) and proof Steps 1, 3, 5 (`L312, L319, L326`). |

### [`P8_S5_c.tex`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S5_c.tex) (12 numbered results)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| `P8.S5.R06.L1` | `Formalism.FourierDecayAlt.S3.MassData` (+ 6 roots) | EXACT | Matches `S3.MassData`, `PB.MassDataHyp`, `PB.EnergyLink`; `x/0=0` explicitly noted and inactive under `(M1)`. | none |
| `P8.S5.R06.L2` | `Formalism.L2.SG.Volumes.VolStabAt` (+ 6 roots) | EXACT | Matches `VolStabAt`, `SWXS`/`VolStabFromSWS`/`volStabFromSW_of`. | none |
| `P8.S5.R06.L3` | `Formalism.L2.SG.SpectralTiesReal.massDataY` (+ 18 roots) | EXACT | Matches `massDataY`, `bCF`, `bC`, `normalizedFourierDecayDatum`, `gsPairs`, `SigmaOf`, `CokernelCountConstant`. | none |
| `P8.S5.R06.L4` | `Formalism.L2.SG.PoincareAmplitudeLowerBounds.MassDataHypAll` (+ 12 roots) | EXACT | Matches `MassDataHypAll` / `massDataInputsAll_of`. | none |
| `P8.S5.R06.L5` | `Formalism.L2.SG.PoincareAmplitudeLowerBounds.LinkAll` (+ 7 roots) | EXACT | Matches `LinkAll`, `PB.Link`, and `linkAll_of`/`linkAll_holds`. | none |
| `P8.S5.R06.L6` | `Formalism.L2.SG.PoincareAmplitudeLowerBounds.SplitAll` (+ 4 roots) | EXACT | Matches `SplitAll`, `PB.SplitInputs`, and `splitAll_holds`. | none |
| `P8.S5.R06.L7` | `Formalism.L2.SG.PoincareAmplitudeLowerBounds.ChoicesC` (+ 6 roots) | EXACT | Matches `ChoicesC`, `choicesC_holds`/`choicesC_of`. | none |
| `P8.S5.R06.L8` | `Formalism.L2.SG.PoincareAmplitudeLowerBounds.FormulaC` (+ 8 roots) | EXACT | Matches `FormulaC` / `CntLocal.Formula` (`formulaCT_holds`). | none |
| `P8.S5.R06.L9` | `Formalism.L2.SG.VolPin.VolumeOddGeneric` (+ 7 roots) | EXACT | Matches `VolumeOddGeneric`, `volIdx` (`0` for infinite index), `volume_determined`. | none |
| `P8.S5.R06.L10` | `Formalism.L2.SG.PoincareAmplitudeLowerBounds.RowsSumC` (+ 9 roots) | EXACT | Matches `RowsSumC` and `RowFormAllP` / `MassDataForm.RowFormC`. | none |
| `P8.S5.R06.L11` | `Formalism.L2.SG.PoincareAmplitudeLowerBounds.FinXC` (+ 2 roots) | EXACT | Matches `FinXC` and `finXC_of`. | none |
| `P8.S5.R06` | `GlobalTheory.CarrierGap.theoremS_leaves_of_carrierG` (+ 3 roots) | EXACT | Matches `theoremS_leaves_of_carrierG` and `TheoremSClosedHypotheses` (`19` closed hypotheses). | none |

### [`P8_S5_d.tex`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S5_d.tex) (1 numbered result)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| `P8.S5.R07` | `Formalism.L2.SG.TheoremS.pbApplied` (+ 6 roots) | EXACT | Matches `pbApplied`, `PB.MainRow`, `t_MainRow`, `t_PairBoundFromLocal`, `SzHyp`, `Inst`; totality conventions (`y/0=0`, `\sup=0`, `\dot-`) made explicit in `(M1)–(M8)` intro (`L6`). | none |

---

## Lean Evidence for DEVIATION and WRONG Items

### 1. `P8.S4.R07.L1` (`P8_S4_f.tex` — DEVIATION; corrected)

Lean ([`StatementSz.lean#L218-L222`](file:///E:/Riemann Hypothesis/lean-archive/lean/src/Formalism/HermitianCurvature/StatementSz.lean#L218-L222) and [`StatementSz.lean#L421-L442`](file:///E:/Riemann Hypothesis/lean-archive/lean/src/Formalism/HermitianCurvature/StatementSz.lean#L421-L442)):
```lean
noncomputable def be (ka : ℝ) (de de' : ℕ → ℝ) (T T' Y : ℝ) : ℝ :=
  (ka ^ (c.m - 1))⁻¹ * c.core de de' T T' Y

noncomputable def lamThreshold (m i s : ℕ) (C ka N I A : ℝ) : ℝ :=
  C * ((ka ^ (m - 1))⁻¹ * A) * (C * ka * N / I) ^ (2 * (i - 1) + s - 1)

noncomputable def lamPrimeSq (m i : ℕ) (C ka N I A TT : ℝ) : ℝ :=
  C * ((ka ^ (m - 1))⁻¹ * A) * ka ^ (2 * i - 1) * (Real.sqrt TT)⁻¹ * (C * N / I) ^ (2 * (i - 1))

noncomputable def xHat (i : ℕ) (C ka N I g B : ℝ) : ℝ := C * B * (C * ka * N / (g * I)) ^ (2 * i - 2)

noncomputable def lamHat (i s : ℕ) (C ka N I g B : ℝ) : ℝ :=
  C * B * (C * ka * N / (g * I)) ^ (2 * (i - 1) + s - 1)

noncomputable def lamPrimeHat (i : ℕ) (C ka N I g B TT : ℝ) : ℝ :=
  Real.sqrt (C * B * (g ^ (2 * i - 2))⁻¹ * ka * (C * ka * N / I) ^ (2 * (i - 1)) * (Real.sqrt TT)⁻¹)
```
and `J.thrP` ([`StatementJ.lean#L362-L364`](file:///E:/Riemann Hypothesis/lean-archive/lean/src/Formalism/HermitianCurvature/StatementJ.lean#L362-L364)):
```lean
def thrP (b : ℕ) (w : ι) : ℝ :=
  √(Sz.lamPrimeSq G.m b C (2 * Real.pi / G.g) G.N G.lenI (supA G de de' T T' l false w) (T * T'))
```
Part `(b)` defines these thresholds for arbitrary real constants `C_A, B, T, T'\in\R` and `b, s, m \in \N`. In Lean, `Real.sqrt` returns `0` on negative inputs (as explicitly stated in Conventions [`P8_S4_f.tex#L8`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex#L8)), whereas the printed `(TT')^{-1/2}` and outer `(...)^{1/2}` in `\lambda'_b(w)` (`L26`) and `\hat\lambda'_b(B)` (`L30`) were classically undefined/non-real when `TT'<0` or the radicand is negative; similarly, `c.m - 1` (`be`), `2 * b - 1` (`lamPrimeSq`), `2 * (b - 1)` (`lamPrimeSq`, `lamPrimeHat`), `2 * b - 2` (`xHat`, `lamPrimeHat`), and `2 * (b - 1) + s - 1` (`lamThreshold`, `lamHat`) all use truncated `\N`-subtraction. Replaced `(TT')^{-1/2}` with `\sqrt{TT'}^{-1}` and outer `(...)^{1/2}` with `\sqrt{...}`, and expanded the `\N`-subtraction parenthetical in [`P8_S4_f.tex#L26-L30`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex#L26-L30).

### 2 & 3. `P8.S4.R07.L8` and `P8.S4.R07` (`P8_S4_f.tex` — DEVIATION; corrected)

Lean ([`TheoremSClosedP.lean#L23,L30`](file:///E:/Riemann Hypothesis/lean-archive/lean/src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/TheoremSClosedP.lean#L23-L30) and [`CarrierPOfRepairedModel.lean#L18,L25`](file:///E:/Riemann Hypothesis/lean-archive/lean/src/Formalism/LocalToGlobal/SiegelLatticeTheory/FlagStabilizerTensors/RootLatticeThresholds/CarrierPOfRepairedModel.lean#L18-L25)):
```lean
    ∃ k0 : ℕ, ∀ Cg cb Cw cTf CT C0f : ℝ, 0 < cb → 0 < cTf → ∃ C'₀ Cl₀ : ℝ, ∀ C' Cl : ℝ, C'₀ ≤ C' → Cl₀ ≤ Cl →
      ... Formalism.MainNotions.S.Cnt.Hyp0 D L C' Cl Cg cb Cw cTf CT C0f → ...
```
In [`P8_S4_f.tex#L171`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex#L171) (`R07`) and [`P8_S4_f.tex#L366`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S4_f.tex#L366) (`L8`), Lean's distinct parameters `C0f` and `C'₀` were rendered as `C_0'` and `C'_0`, colliding visually within `"for all ... C_0' ... there are C'_0, C_{l,0}"`. Renamed the existential threshold `C'_0` to `C'_{\mathrm{thr}}` in both statements and their proofs (`L379`, `L408`, `L410`).

### 4. `P8.S4.R31` (`P8_S4_g.tex` — WRONG; corrected)

1. **Wrong `D_j(g)` convention (`L20`)**:
   In Lean ([`StatementG.lean#L9-L10,L64-L72`](file:///E:/Riemann Hypothesis/lean-archive/lean/src/Formalism/FormalDegreeBessel/StatementG.lean#L9-L72)):
   ```lean
   def herm {ι : Type*} [Fintype ι] (H : Matrix ι ι ℂ) (v w : ι → ℂ) : ℂ := star w ⬝ᵥ (H *ᵥ v)

   def Zhat (k r : ℕ) (z z' : Fin (2 * r + k + 1) → ℂ)
       (g : Matrix (Fin (2 * r + k + 1)) (Fin (2 * r + k + 1)) ℂ) : Matrix (Fin (r + 1)) (Fin (r + 1)) ℂ :=
     fun a b => herm (Hpk k r) (g *ᵥ fvec k r z' b) (fvec k r z a)
   ```
   Since `herm H v w` is conjugate-linear in its *second* argument `w` (`w^* H v`), whereas [`P8_S4_g.tex#L6`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S4_g.tex#L6) defines `\langle x,y\rangle_H=\bar x^{\mathsf T}Hy` (conjugate-linear in its *first* argument), `herm (Hpk k r) (g *ᵥ v'_b) (v_a) = \overline{v_a}^{\mathsf T} H (g v'_b) = \langle v_a, gv'_b\rangle_H`. The printed `D_j(g)=\det(\langle gv'_b,v_a\rangle_H)_{a,b<j}` was therefore the complex conjugate `\overline{D_j(g)}` of Lean's `Dmin`. Fixed [`P8_S4_g.tex#L20`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S4_g.tex#L20) to `\det\bigl(\langle v_a,gv'_b\rangle_H\bigr)_{a,b<j}`. (No proof repair needed: `\mathcal G(g)` uses `\abs{D_j(g)}^2`, and `(A)` Step 1 defines `D'_l(g)` independently.)

2. **Symbol collisions (fault `(d)`)**:
   - Real gap parameter `c` in `SN(C,\mathsf b,c)` (`StdNum`, [`SupWOfSup.lean#L16-L30`](file:///E:/Riemann Hypothesis/lean-archive/lean/src/Development/AbelianVarietyTheory/Definitions/Jets/SupWOfSup.lean#L16-L30)) and `(D)` (`pointwise_bound_eigenfunction`, [`PointwiseBoundCapelliEigenfunction.lean#L25-L30`](file:///E:/Riemann Hypothesis/lean-archive/lean/src/Development/AbelianVarietyTheory/Proofs/JetHarmonics/PointwiseBoundCapelliEigenfunction.lean#L25-L30)) collided in the same scopes with the Harish-Chandra index `c` (`a<c` in `Num`, `L22`) and the integration tuple `c\in\C^{r_S+1}` (`\beta(c)`, `dc`, `L57–59` and proofs `L139, L141`). Renamed the gap parameter `c` to `\mathsf c` on `L22, L57, L139, L141`.
   - In `(C)` (`L44`), `F(agb)` for `a,b\in G` collided with Harish-Chandra cloud indices `a,a'` in `(S3)–(S6)` (`L48–51`) and with C.1's reserved `a,b`. Renamed `a,b\in G` to `g_1,g_2\in G` (`g\mapsto F(g_1gg_2)`).

### 5. `P8.S5.R24` (`P8_S5_b.tex` — DEVIATION; corrected)

Lean ([`MassDataConc.lean#L331-L334`](file:///E:/Riemann Hypothesis/lean-archive/lean/src/Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/MassDataConc.lean#L331-L334) and [`NcAllS.lean#L43-L51`](file:///E:/Riemann Hypothesis/lean-archive/lean/src/Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/RankPointCounts/DualFamilyCounting/NcAllS.lean#L43-L51)):
```lean
def NcTieC (c : ℝ) : Prop :=
  c = (bCF X hb hK FdN FdN' u u' X0 ψ T sd C Th vR Q M δ i0 i0' νq).n0c * ngFac D /
    ((bCF X hb hK FdN FdN' u u' X0 ψ T sd C Th vR Q M δ i0 i0' νq).al * kapN D)
...
    (hVG : (bCF ...).volHa' = (bCF ...).volG)
```
and `P8.S5.R06.L1` / `L3` ([`P8_S5_c.tex#L10-L35,L119-L136`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S5_c.tex#L10-L35)) name those fields of `MassData` as `n_0`, `\alpha`, `v_{H',a}`, `v_G`, `v_H`, `v_N`, `v_{N'}`. Printing raw Lean field names `n_{0c}(b)`, `\mathrm{al}(b)`, `\mathrm{vol}_{Ha'}(b)=\mathrm{vol}_G(b)` in `(i)` (`L285, L287, L289`) and `\mathrm{vol}_H, \mathrm{vol}_N, \mathrm{vol}_{N'}` in proof Steps 1, 3, 5 (`L312, L319, L326`) left those symbols undefined in the paper (fault `(e)`). Replaced them with the `P8.S5.R06` names (and similarly replaced `n_{0c}` with `n_0` in the non-numbered cross-reference paragraph [`P8_S5_a.tex#L325`](file:///E:/Riemann Hypothesis/paper/tex/sections/P8_S5_a.tex#L325)).
