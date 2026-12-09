# Statement audit, batch P13_c

Files audited: `E:/Riemann Hypothesis/paper/tex/sections/P13_S4_d.tex` (21 results), `E:/Riemann Hypothesis/paper/tex/sections/P13_S4_e.tex` (9 results), `E:/Riemann Hypothesis/paper/tex/sections/P13_S4_f.tex` (11 results). Total 41 numbered results (`\label{res:...}`, including the three non-Ledger remarks `P13.S4.R39.R0`, `R00`, `R4` in `P13_S4_d`, and excluding the eleven Ledger remarks `P13.S4.R39.{R1,R2,R3,R5}`, `P13.S4.R03.L3.ledger`, `P13.S4.R03.ledger`, `P13.S4.R04.ledger`, `P13.S4.R05.ledger`, `P13.S4.R06.ledger`, `P13.S4.R29.L2.ledger`, `P13.S4.R29.ledger`).

Source of truth: `E:/Riemann Hypothesis/lean-archive/lean/src` (read-only), queried through `analysis/rhq.py sig/src/file/sql`.

Totals: **EXACT 35** (including 5 marked **EXACT (stronger)** where the proof term in Lean discards unused hypotheses/fields), **DEVIATION 5**, **WRONG 1**. Statements whose printed text was changed: 11 (6 corrections of DEVIATION/WRONG: `P13.S4.R39.{R0,D4,L4,L5,L13}`, `P13.S4.R04`; plus 5 notation or precision repairs on results judged EXACT: `P13.S4.R39.{D1,R00,L1}`, `P13.S4.R03`, `P13.S4.R29.L5`), along with matching notation/precision edits in the unnumbered forms preamble of `P13_S4_f` and the proofs of `P13.S4.R39.L5`, `P13.S4.R39.L6`, `P13.S4.R29.L8`. Proofs needing repair: **0**.

All three files were edited and recompile cleanly via `build_section.py`:
- `P13_S4_d_audit`: 21 pages, `0` undefined control sequences, `0` multiply defined labels (35 expected undefined cross-section references)
- `P13_S4_e_audit`: 19 pages, `0` undefined control sequences, `0` multiply defined labels (64 expected undefined cross-section references)
- `P13_S4_f_audit`: 20 pages, `0` undefined control sequences, `0` multiply defined labels (8 expected undefined cross-section references)

Backups of the files as found: `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_P13_c/P13_S4_{d,e,f}.orig.tex`. CRLF line endings preserved on all three files (`d`: 384 CRLF, `e`: 262 CRLF, `f`: 393 CRLF; 0 bare LF).

## 1. Summary Table

### P13_S4_d

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P13.S4.R39.D1 | `Formalism.L2.Pj.DepPage` | EXACT | `DepPage`, `DepData`, `expE`, `nnOf`, `sigOf`, `nuLocC`, `nuW`, `nuStarAt`, `FFV`, `HHa`, `HaO`, `harmK`, `PiSplit` match (note `DepPage.q := g1 * g2`); in `(c)` C.1 letter `t` stood for a scalar in `V_0`, and in `(d)` `D_m` used scalar `m` | notation: in `(c)` `t -> t_0`, and in `(d)` `\mathcal D_m` / `coeff_m` -> `\mathcal D_{\mathbf m}` / `coeff_{\mathbf m}` (`\mathbf m = (m_\ell)`) |
| P13.S4.R39.D2 | `GlobalTheory.RunDepth.RunTie` | EXACT | `RunTie`, `depOf`, `numOf`, `plOf`, `vdOf`, `LawsM`, `Par.Pins`, `thl`, `LeafPage`, `LeafSizes`, `OnObj.{e0,nn,Bad,b,L,Se,Y,sB,sC,aE}` match | none |
| P13.S4.R39.D3 | `Formalism.L2.Indef.Tree.LeafDepthGood` | EXACT | `LeafDepthGood`, `LeafDepthRam`, `LeafDepth2`, `LeafDepthLevel` match field-for-field | none |
| P13.S4.R39.R0 | `Formalism.L2.DIV.NumDatum.FjP` | DEVIATION | fault (d): `FRamD` summed over `t \in A` while rank `t` is globally active | `t \in A` renamed to `t' \in A` |
| P13.S4.R39.D4 | `ReciprocityTheory.ChartRestriction.G.Pdiv.ChartF.HTFSt` | WRONG | `(HT_p)` matches `HTFSt`; `(Av_p)` (`AvFSt`) omitted `Place.split` (`\bar w \ne w`) and `[Algebra ℤ_[p] O]`, added spurious `v_d \ge 0`; `(Up_p)` (`UpFSt`) omitted `IsLocalRing O`, `[Algebra ℤ_[p] O]`, `w.n \ne 0`, full `\tau` family, and reused C.1 letters `n`, `r` (and `a`); both `(Av_p)` and `(Up_p)` misstated `HasAF` / `HasLen` (exact finite quotient length `x_j` for some finite character tuple) as "quotient by span of all `du` has length `\le x_j`" | `(Av_p)` and `(Up_p)` rewritten to match `AvFSt`, `UpFSt`, `HasAF`, `HasLen` |
| P13.S4.R39.R00 | (no `\Lean` line) | EXACT | non-Ledger remark naming `R39.D4` | precision: `"the length function"` -> `"the quotient size condition"` |
| P13.S4.R39.L1 | `Formalism.L2.Indef.Tree.DepthCond.RoundCore` | EXACT | `RoundCore`, `NuLevelCore`, `LevelCore`, `RamCore` match; `(c)` used C.1 letter `n` | notation: `n -> \mathsf n` in `(c)` (and proof) |
| P13.S4.R39.L2 | `Formalism.L2.Indef.Tree.DepthTie.alg_pi_ne_zero` | EXACT | `alg_pi_ne_zero`, `nnK_ne_zero`, `Nsig_ne_zero`, `sprimeRam`, `sigmaLevel`, `nnLevel`, `sprime_nonneg_two`, `vw_sigAt_good`, `vw_level` match | none |
| P13.S4.R39.L3 | `Formalism.L2.Indef.Tree.DepthTie.tieE` | EXACT | `tieE` (via `nuStar_nonneg`, `one_le_ramOver_below`, `ramw_eq_below`) matches under `T \ge 1`, `v_d \ge 0` (automatic in runs via `T_O \ge 40`, `vdOf \ge 0`) | none |
| P13.S4.R39.L4 | `GlobalTheory.WeightExponents.weight_exponents` | DEVIATION | fault (d): `(c)` summed/quantified `t \in A` while `(e)` uses the rank `t` in `4tr+1 < q,d` | in `(c)`, `t \in A` renamed to `t' \in A` |
| P13.S4.R39.L5 | `GlobalTheory.RunDepth.leafDepthRam_run` | DEVIATION | fault (e): used `$N$` and `F_0(w,j)` without introducing `N` as a numerical record of `S` (`IndefNum Bs`); also omits `LeafSizes O` (unused in `leafDepthRam_run`'s proof term) | introduced `N` as a numerical record of `S` (\cref{res:P13.S4.R39.D3}) and concluded `(DR) holds for N and O`; renamed `t -> t'` in Step 5 proof |
| P13.S4.R39.L6 | `GlobalTheory.RunDepth.leafDepthLevel_run` | EXACT (stronger) | `leafDepthLevel_run` takes `LeafSizes O` and binds it to `_` (unused in proof); printed omits it | notation: `n -> \mathsf n` in proof |
| P13.S4.R39.L7 | `GlobalTheory.RunDepth.leafDepth2_run` | EXACT | matches `sizes_bound_at_two_first_rows_weights`, `hostField_two_conjugate_places_over_two`, `unscaledDepth_le_placeOverTwo` (first half of `leafDepth2_run`) | none |
| P13.S4.R39.L8 | `GlobalTheory.RunDepth.leafDepth2_run` | EXACT (stronger) | `leafDepth2_run` takes `LeafSizes O` and binds it to `_` (unused in proof); printed omits it | none |
| P13.S4.R39.L9 | `GlobalTheory.GoodDepth.nuW_bound_of_charts` | EXACT | matches `nuW_bound_of_charts` | none |
| P13.S4.R39.L10 | `GlobalTheory.T.goodPlaceDepthBound_proof` | EXACT | matches `NuGoodSt` (unfolded in `GoodPlaceDepthBoundProofStatement`) | none |
| P13.S4.R39.L11 | `GlobalTheory.T.sum_level_tail_mul_log_primes_le` | EXACT | matches `sum_level_tail_mul_log_primes_le.2` | none |
| P13.S4.R39.L12 | `GlobalTheory.T.onObj_exponent_eq_rounded_depth` | EXACT | matches `normalizedLattice_exponent_eq_roundedDepth_goodPlace` | none |
| P13.S4.R39.L13 | `GlobalTheory.T.depthTable_goodPrimes_of_chartForm` | DEVIATION | fault (e): used `F_0(w,j)` and concluded `(DG)` without introducing the numerical record `N` of `S` | introduced `N` as a numerical record of `S` (\cref{res:P13.S4.R39.D3}) and concluded `(DG) holds for N and O` |
| P13.S4.R39 | `GlobalTheory.RunDepth.leafDepth_all_run` | EXACT | combines `(Av_p), (HT_p), (Up_p)` via `leafDepth_all_run` | none |
| P13.S4.R39.R4 | (no `\Lean` line) | EXACT | non-Ledger remark on `C_0` only entering `(DG)` (per `leafDepthRam_run`, `leafDepth2_run`, `leafDepthLevel_run`) | none |

### P13_S4_e

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P13.S4.R03.L1 | `Formalism.EigenvalueLevelCeiling.three_forms` | EXACT | matches `three_forms` / `ThreeForms` and `LocalGlobalPassage.{l3,l5,exists_vw_eq}` | none |
| P13.S4.R03.L2 | `GlobalTheory.BigOn.hasIndexBound_of_runs` | EXACT | `RunsHold`, `FormTieK`, `Concl`, `hasIndexBound_of_runs` match (with `(T1)-(T4)` extracted from `IsRec` + `RunsHold`) | none |
| P13.S4.R03.L3 | `GlobalTheory.BigOn.leaves_sup_span_data` | EXACT (stronger) | proof term of `leaves_sup_span_data` discards `PageNum Tp x₁`, `CoreTies.{rank,halfEX,field₁,field₂,small,level,oneHalf,delVal,delVal'}`, `OwnPin r`, `R.tup_mu_conj/off/ne` (projected only later / ignored); printed keeps only the hypotheses actually used | none |
| P13.S4.R03 | `GlobalTheory.BigOn.geoSt_of_pageSt_alt` | EXACT (stronger) | `PageStatement` has 9 conjuncts, of which `geoSt_of_pageSt_alt` keeps only `LeafPage O`, `LeafSizes O`, `O.b = (Fm.L x i).sc.b` and discards the other 6; in `(b)` `\mathrm{Eig}_j` used C.1 letter `u` | notation: `u -> g` in `\mathrm{Eig}_j` |
| P13.S4.R04.L1 | `GlobalTheory.T.eigenlattice_local_containment_at_pairs` | EXACT | matches `eigenlattice_local_containment_at_pairs` | none |
| P13.S4.R04 | `GlobalTheory.BigOn.compareOffOwn_atRuns_alt` | DEVIATION | fault (d): `(b)` reused C.1 letters `f` (`=2n=[E^+:\Q]`) and `u` (word) in `\sum_{u\in P_0}\psi_0^{-1}(u)\,\mathrm{cmp}_j(f(u))`, `f:P_0\to...`; note first Lean root proves `(b)`, `maxSt_alt` proves `(a)`, and `(c)` proves `RankAtPlaces` from `(a)+(b)+(G2)\wedge(G4)` (`rank_at_twisted_places_of_rec_span`), stronger than `rankLocSt_of_max_geo_runs`'s `GeometricStatement'` premise | in `(b)`, `u -> \gamma` and `f -> \mathfrak f` |
| P13.S4.R05.L1 | `GlobalTheory.TwistIndex.lix_le_of_read` | EXACT | matches `lix_le_of_read` (`Induces`, `addVal_plc`, `lix_eq_signedLength`) | none |
| P13.S4.R05 | `GlobalTheory.BigOn.TwistBoundAtPlace.twistSt_of_alt` | EXACT (stronger) | assumes `(G1)` (`LeafSup`) directly rather than full `GeometricStatement'`, matching `hasTwistBound_at` | none |
| P13.S4.R06 | `GlobalTheory.ShareOn.modelSt_alt` | EXACT | first root is Step 1 `ModelStatement`; `(i)` is `ShareStatement`, `(ii)` is `BadPlacesStatement` under `GreenCuspidal = GLq.Green` | none |

### P13_S4_f

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P13.S4.R29.L1 | `Formalism.GradedWeylDivisibility.dualWeylRowGraded` | EXACT | `(a)-(e)` match `dualWeylRowGraded`, `standardMonomialSpanDomain`, `dualWeylDominanceZ`, `la_uniform`, `exact_z_specialization`, `pow_smul_weighted_component_mem_weyl`, `exponent_le_of_integral_inclusion_holds` (`exZ := sInf ...` with `0` default stated) | unnumbered `Forms(W)` preamble & `L8` proof: `j_{\mathsf K}(\kappa)^{-1} -> j_{\mathsf K}(\kappa^{-1})` to match `AMFK` |
| P13.S4.R29.L2 | `Formalism.CohomologicalDescent.LD.LemmaDGraded` | EXACT | matches `LemmaDGraded` / `LemmaDGradedAt` (and `Down.hG`) | none |
| P13.S4.R29.L3 | `Formalism.CohomologicalDescent.LD.ExpDual` | EXACT | matches `ExpDual` | none |
| P13.S4.R29.L4 | `Formalism.CohomologicalDescent.LD.LemmaDLastGraded` | EXACT | matches `LemmaDLastGraded` / `LemmaDLastGradedAt` | none |
| P13.S4.R29.L5 | `Formalism.CohomologicalDescent.LD.muLe` | EXACT | matches `MuLe`, `MuRange`, `DnVal`, `peelBoundLast`, `exponent_bound_peel_one_row`, `PeelRows`, `blockStep`, `blockCost` | precision: explicitly listed which subtractions are truncated `\N`-subtractions vs `(w_0-\bar q<c)` in `\Z` |
| P13.S4.R29.L6 | `Formalism.CohomologicalDescent.UnitNormBounds.second_valuation_up_to_holds` | EXACT | matches `Step2ValUpTo`, `Rows`, `labelSumBoundPos`, `IlInd`, `d0`, `harm` | none |
| P13.S4.R29.L7 | `Formalism.CohomologicalDescent.DepthNonnegative.application_window` | EXACT | matches `ApplicationWindow` / `cPrime` | none |
| P13.S4.R29.L8 | `Formalism.CohomologicalDescent.DepthNonnegative.TheoremWCore` | EXACT | matches `TheoremWCore` (via `Forms`, `AMFK`, `repOf`, `HeckeStable`, `HeckeNat`, `cTau`) | (`j_{\mathsf K}(\kappa^{-1})` in proof Step 1) |
| P13.S4.R29.L9 | `Formalism.CohomologicalDescent.DepthNonnegative.TheoremWTop` | EXACT | matches `TheoremWTop` and `TopInputs` | none |
| P13.S4.R29.L10 | `Formalism.CohomologicalDescent.ShortWeightBounds.top_inputs_of_shape_w` | EXACT | matches `top_inputs_of_shape_w` (`TopInputsReal`, `ShapeWReal`, `Wts`, `Wts.Ok`, `Par.Hyp`, `Par.Large`, `HidaSetting.WInputs`) | none |
| P13.S4.R29 | `Formalism.CohomologicalDescent.Top.inclusion_w_seven_real_holds` | EXACT | matches `HidaLatticeInclusionAtCoarseWeightBound` (`cCoarse`, `Wts.coarseWeightBound`, `Wts.iW`, `SizeData₂.depth`, `mwCount`, `HidaSetting.Incl`, `HidaSetting.Jmin`) | none |

## 2. Lean Evidence for Every WRONG and DEVIATION (plus `EXACT (stronger)`)

### P13.S4.R39.D4 (WRONG)

In `ReciprocityTheory/ReductiveGroups/ArithmeticGeometry/PlaceDivisors/StChartF.lean`:

- `(HT_p)` (`HTFSt`, lines 133--146): exact match for `∃ (N : ℕ) (u : Fin N → PS O 1 d), (∀ k, IsCh (F.mapF iota) (u k)) ∧ ∀ c : O, v (algebraMap O C c) ^ (p - 1) ≤ v (algebraMap O C (p : O)) → ∀ f : Fin d → O, c • f ∈ Submodule.span O (Set.range fun k => dl (u k))`.
- `(Av_p)` (`AvFSt`, lines 147--168, with `Place` at `StAvDefs.lean:69-75` and `HasAF`/`HasLen` at `StChartF.lean:29-33`, `CotangentSurjective.lean:31-35`):
  ```lean
  ∀ [Fact ¬IsUnit (p : O)] [IsAdicComplete (Ideal.span {(p : O)}) O] [Algebra ℤ_[p] O] (iota : T →+* O), IsLocalHom iota →
  ∀ (w : Place p OE) (t : Fin w.n ≃ Emb (O := O) w.e) (vd : ℝ), HasVd p v w t vd →
  ∀ (rp rm : ℕ) (W : Fin w.n → Fin rp → Fin d → O), ... →
  ∃ xs : Fin w.n → NNReal, (∀ j, HasAF v (F.mapF iota) (W j) (xs j)) ∧
    v (algebraMap O C (p : O)) ^ ((w.n : ℝ) * rm * (1 / ((p : ℝ) - 1) + vd / 2)) ≤ ∏ j, xs j
  ```
  where `Place.split : sig p OE e ≠ e` (`StAvDefs.lean:74`), `HasAF` asks `∃ (N : ℕ) (u : Fin N → PS O 1 d), (∀ k, IsCh F (u k)) ∧ HasLen v O ((Fin s → O) ⧸ Submodule.span O (Set.range fun k => res w (dl (u k)))) x`, and `HasLen v R M x` is `∃ (m : ℕ) (c : Fin m → R), Nonempty (M ≃ₗ[R] ((i : Fin m) → R ⧸ Ideal.span {c i})) ∧ ∏ i, v (algebraMap R C (c i)) = x`.
  Four mathematical errors stood in print:
  1. `w` was "every place of `\cO'` above `p`", missing `Place.split` (`\bar w ≠ w`), without which `W_j` and `\bar w` fail to separate.
  2. `[Algebra ℤ_[p] O]` was omitted.
  3. Print added `v_d ≥ 0`, which is absent from `AvFSt` (`vd : ℝ`).
  4. Both `(Av_p)` and `(Up_p)` replaced `∃ xs, (∀ j, HasAF ... (xs j)) ∧ ... ≤ ∏ j, xs j` by "the quotient of `\cO^{r_+}` by the span of the restrictions of `\mathrm{d}u` (`u` a character) to `W_j` has length `\le x_j`", which reverses the inequality on `x_j` into a vacuously true claim (`x_j` could be arbitrarily large, trivialising `\abs{p}^{...} ≤ ∏ x_j`) and used all characters rather than a finite subset `u_{j,1}, ..., u_{j,N_j}` whose quotient is isomorphic to `\bigoplus_i \cO/(c_{j,i})` with product `\prod_i \abs{c_{j,i}} = x_j \ge 0` (no `\le`).
- `(Up_p)` (`UpFSt`, lines 169--198, with `PlaceU` at `StAvDefs.lean:133-138`):
  ```lean
  ∀ [Fact ¬IsUnit (p : O)] [IsAdicComplete (Ideal.span {(p : O)}) O] [IsLocalRing O] [Algebra ℤ_[p] O]
    (iota : T →+* O), IsLocalHom iota →
  ∀ (w : PlaceU p OE) [NeZero w.n] (t : Fin w.n ≃ Emb (O := O) w.e), ... →
  (∀ (j : Fin w.n) (a : OE), ((t (j + 1) : ... ) : OE →+* O) a - (((t j : ... ) : OE →+* O) a) ^ p ∈ maximalIdeal O) →
  ∀ (r : (OE →+* O) → ℕ) (W : ∀ τ : OE →+* O, Fin (r τ) → Fin d → O), ... →
  ∀ j : Fin w.n, ∃ xs : NNReal, HasAF v (F.mapF iota) (W ((t j : ... ) : OE →+* O)) xs ∧
    v (algebraMap O C (p : O)) ^ (∑' n : ℕ, ((p : ℝ) ^ (-((n : ℝ) + 1))) *
      (r (((t (j + Fin.ofNat w.n (n + 1)) : ...) : OE →+* O).comp ((starRingAut : RingAut OE) : OE ≃+* OE).toRingHom) : ℝ)) ≤ xs
  ```
  Print omitted the inherited `\Z_p`-algebra hypothesis, `[IsLocalRing O]`, `[NeZero w.n]`, and `W_\tau` for all `\tau : OE →+* O`; falsely called `w` "an unramified place" (it is simply `PlaceU` together with the global discriminant condition `¬ (p : ℤ) ∣ discr`); misstated the unit-determinant condition as "the embeddings ... form a basis of unit determinant"; inherited the wrong `\le x_j` phrasing from `(Av_p)`; and reused C.1 letters `r` (size function -> `r'`), `n` (summation index -> `s`), `a` (element -> `z`). Changed both `(Av_p)` and `(Up_p)` minimally to match Lean; `R39.D4` has no proof.

### P13.S4.R39.R0 (DEVIATION, fault (d))

`Formalism.L2.DIV.NumDatum.FRamD` (`Formalism/LocalToGlobal/Divisibility/Numbers.lean:175-177`):
```lean
def FRamD (j : ℕ) : ℝ :=
  -(((N.R.k : ℝ) - 1) / 2) * ∑ t : N.R.A, min (N.w j (false, t)) (N.w j (true, t))
```
Because `t` is a C.1 global rank parameter (appearing alongside `k, m, r, n` throughout Section 4), summing over `t \in A` created a variable collision. Renamed `t -> t'`.

### P13.S4.R39.L4 (DEVIATION, fault (d))

In `(c)` (`GlobalTheory.RunDepth.sizes_le_two_mul`, `CloudSizesBetweenZeroAndTwiceB.lean:12`), `w_j(\rho_{(0,t')}) \le 2b'` for `t' \in A` was written with `t \in A`, while part `(e)` (`k_le_sub_one_of_lt`, `KLeSubOneOfLt.lean:17-25`) uses the rank `t` in `4tr + 1 < q` and `4tr + 1 < d`. Renamed `t -> t'` in `(c)`. Proof unaffected (`(c)` is Ledger-quoted in `R39.R1`).

### P13.S4.R39.L5 and P13.S4.R39.L13 (DEVIATION, fault (e))

- `GlobalTheory.RunDepth.leafDepthRam_run` (`KLeSubOneOfLt.lean:26-27`) and `GlobalTheory.T.depthTable_goodPrimes_of_chartForm` (`DepthTableGoodPrimesOfChartFormStatement.lean:9-11`) both explicitly quantify over `(N : IndefNum Bs)` (a numerical record of `S`) with hypothesis `ContentEqualsDatumContent N (numOf D L) ι` (`DepthCond.lean:47-48`: `∀ w j, N.F0 w j = Nd.Fj (ι j) w`) and conclude `LeafDepthRam N O` / `LeafDepthGood Nm O` (which depend on `N` and `O`).
- Both printed lemmas referred to `N` and `F_0(w,j)` without introducing `N` as a numerical record of `S` (\cref{res:P13.S4.R39.D3}). Added the binder for `N` and `"for N and O"` in both statements. Both proofs already fix `N` and use `F_0(w,j)=F_{\iota(j)}(p_w)`, so no proof repair is needed. (`t -> t'` also applied in Step 5 of `L5`'s proof.)

### P13.S4.R04 (DEVIATION, fault (d), plus `(c)` stronger form & root order)

`GlobalTheory.TraceClassRank.traceLat` (`TraceLatticeLeThetaLatticeAtPlace.lean:28-34`):
```lean
def traceLat : Submodule (𝓞 D.what₂.LL) (Fin (R.nW ι) → D.what₂.LL) :=
  Submodule.span (𝓞 D.what₂.LL)
    ((fun f : U → (recB h.toLawsCore).Cusp ((ι : ℕ) + 1) (κ ι) =>
        ∑ᶠ u : U, ((ψ u : D.what₂.LLˣ) : D.what₂.LL) • cuspTo h fw ι (f u)) '' ...)
```
Print translated Lean's `u : U` and `f : U → ...` verbatim in `(b)`, reusing BOTH C.1 reserved letters `u` (word) and `f` (`= 2n = [E^+:\Q]`), whereas Step 5 of `R06` uses `\gamma` for group elements and `P13_S4_f` uses `\mathfrak f` for forms. Changed `u -> \gamma` and `f -> \mathfrak f` in `(b)`.
Note also that the first root on `R04`'s `\Lean` line (`GlobalTheory.BigOn.compareOffOwn_atRuns_alt`) proves `(b)`, while `(a)` is `maxSt_alt` and `(c)` is proved for `(G2) \wedge (G4)` by `rank_at_twisted_places_of_rec_span` (`RankAtPlacesRec.lean:40-75`), stronger than `rankLocSt_of_max_geo_runs`'s `GeometricStatement'` premise.

### `EXACT (stronger)` entries

- **P13.S4.R39.L6 and L8**: `GlobalTheory.RunDepth.leafDepthLevel_run` (`LeafDepthLevelRun.lean:19`: `hM hR hPg _ hx hb tF`) and `GlobalTheory.RunDepth.leafDepth2_run` (`LeafDepth2Run.lean:14`: `hAv hHT ... hM hR hPg _ hx hb tF`) bind `LeafSizes O` to `_` and never use it. Print omits `LeafSizes O`.
- **P13.S4.R03.L3**: `GlobalTheory.BigOn.leaves_sup_span_data` (`LeavesSupSpanData.lean:46`) binds `CoreTies L EX J R`, `OwnPin r`, `PageNum Tp x₁`, `R.tup_mu_conj`, `R.tup_mu_off`, `R.tup_mu_ne` to `_`; print retains only `IsRec`, `(R1)-(R7)`, the run statement's hypotheses of Theorem 0, and `R.IsGrp F` + the four tuple/core fields used.
- **P13.S4.R03**: `PageStatement` (`ExportSt.lean:44-46`) has nine conjuncts, of which `geoSt_of_pageSt_alt` (`GeoStOfPageSt.lean:34`) destructures `obtain ⟨hPg, hSz, -, -, -, -, hOb, -, -⟩`, using only `LeafPage O`, `LeafSizes O`, and `O.b = (Fm.L x i).sc.b`. Print assumes only those three.
- **P13.S4.R05**: `hasTwistBound_at` (`TupleReadBaseTupleEqFamily.lean:42-59`) requires only `LeafSup O` (condition `(G1)`), not full `GeometricStatement'`; print states this sharper form directly.

## 3. Notation and Precision Repairs on EXACT Statements

- **P13.S4.R39.D1**: in `(c)`, invariant substitution scalar `t \in V_0` renamed to `t_0 \in V_0` (C.1 fixed `t`); in `(d)`, multi-index `m` in `\mathcal D_m` / `\operatorname{coeff}_m(P)` bolded to `\mathbf m = (m_\ell)` to avoid collision with C.1 rank `m`.
- **P13.S4.R39.R00**: `"the length function"` -> `"the quotient size condition"` to match `D4`.
- **P13.S4.R39.L1**: in `(c)` and its proof, `n` renamed to `\mathsf n` (C.1 fixed `n`, matching `\mathrm{nn}_v(j)` in `L6`'s proof, where `n -> \mathsf n` was also applied).
- **P13.S4.R03**: in `(b)`, `\mathrm{Eig}_j` bound variable `u \in U` renamed to `g \in U`.
- **P13.S4.R29 preamble, L5, L8 proof**: clarified in `Forms(W)` (preamble and `L8` Step 1 proof) that `j_{\mathsf K}(\kappa^{-1})` (not `j_{\mathsf K}(\kappa)^{-1}`) acts, matching `AMFK` / `repOf` (`BlockIdealBound5Derived.lean:110-123`; `Formalism/SatakeDualWeyl/Statement.lean:139`); and in `L5`, listed explicitly which differences (`w+\bar q-w_0-1`, `\lambda_0+n'-\lambda_{n'}-1`, `n'+s-1`, `h'-1`) are truncated `\N`-subtractions while `w_0-\bar q<c` in `(a)` is in `\Z`.

## 4. NOT CHECKED

Interiors named in statements/Ledgers and not unfolded here (defined in other chunks or external parts of the archive):
- `P13.S4.R39.D1--D3`: `DepPage` internals vs `Moduli`/`Datum`/`Coeff` (`P9.S6.R01`), `IntFr`/`IntegralChartA3`/`FrTrunc` vs `P9.S4.R01` uniformisations, `SaturatedCharts.saturation_charts_holds`, `RF.DegHyp2`, `Par.Hyp`/`Par.Large`/`SizeData₂` inequalities behind `GoodPage` (`goodPrimeWeightHypotheses_of_depthParameters`), `realPlaces_match_cmTypeFrobenius`, and all seven package structures (`PkgInert`, `PkgPhiC`, `PkgSplit`, `PkgZero`, `PkgZeroC`, `PkgCs`, `PkgZeroCs`) plus `nuGood` / `goodPrime_packages` subtrees.
- `P13.S4.R39.D4`: `IsChartJ`, `ChartActs`, `actMap`, `linPart`, `IsEigBasis`, `HasVd`, `dl`, `res`, `IsCh` (belong to `P13.S4.R43`).
- `P13.S4.R03--R06`: `PtAt.PointConditions'` (`P14.S4.R14b`), `ChartIndepSt2`, `RealDat.Char` internals, `lidx` vs `P3.S1.R08a`, `IsKernel`/`seriesSet`/`dataLevel`/`InCoefLat`/`IsOrbitFamily`/`cuspTo`/`lowT` interiors, `baseThetaKernel_series_unique`, `kernel_thetaSeries_span_over_class_representatives`, `traceLattice_le_span_thetaSeries_awayFromOwnPrime`, `modelSt_alt` / `badW_of_del_bound_of_T_bound` / `TwoLevels` / `ArchOn` / `HalfUnip`, and `Theorem 0` (`P13.S4.R15`).
- `P13.S4.R29`: `P0.S2.R04i` parameter relations, `P5.S2.R10`--`R11` / `A.8.5` definitions of `\nabla`/`\Delta`/standard monomials, and `Down.hG` / `LR.real_of_pieri` / `LPR.pieri_real_form` / `ColumnMinorsFromPieri.columns_real_of_pieri_real` (unfolded only via `LemmaDGraded` / `L2` Ledger).
