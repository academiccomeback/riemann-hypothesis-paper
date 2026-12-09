# Statement audit FA12_04 (P12_S8_e .. P12_S8_k, scoped list)

Auditor: Claude (Opus 5.5), 2 Dec 2026. Source of truth: `lean-archive/lean/src` read through `rhq.py` / `rhx.py`.
Rule used: a result is EXACT when its quantifiers, hypotheses and conclusion map one to one onto the first Lean root (and the other roots for the clauses they cover), with the paper's own definitions (R32.D1/D2, R40.D1/D2, the R08 preamble) standing for the Lean predicates of the same name; the definitions themselves are judged in their own rows. Results whose roots or predicates I could not unfold in the time available are NOT CHECKED.

Recompiled after edits: P12_S8_e, P12_S8_f, P12_S8_h (0 undefined control sequences each; undefined references only to other files).

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| R26.L1 | `UpperTheory.Esk.dAx` | DEVIATION | (a) left out four fields of `Dat.Ax`: `cF` (F countable), `two` (two real places), `χn` (abs chi = 1), `pos` (hf > 0); in (a)(iv) the letter C meant both the det bound and the Siegel-box parameter | added the four clauses to (a)(i),(ii); det bound renamed C_det; Ledger remark after proof |
| R26.L2 | `UpperTheory.Esk.hyperbolic_terms_setup_holds` | DEVIATION | M_k(c,chi) required joint continuity on (H^±)^Σ × G_f; Lean `Dat.IsForm.hol` asks only continuity + separate holomorphy in z for each fixed g_f (differs for chi not continuous on K_1(c), and the kernel of L3(d) need not be jointly continuous then). (b) trace relation stated at each v: stronger than `HCap` (sum over v), correctly proved | definition of M_k aligned with `IsForm` |
| R26.L3 | `UpperTheory.Esk.s_Ecut` | DEVIATION | (d) "(where dim M_k < ∞)" read as an assertion; in `E6` finite dimensionality is a hypothesis (not proved for a general finite-order chi with central compatibility); integrability clause of `E6` omitted | (d) now "if dim < ∞ ..." and states the integrability |
| R26.L4 | `UpperTheory.Esk.s_TF` | EXACT | — (exact relative to the corrected M_k) | — |
| R26.L5 | `UpperTheory.Esk.pf_TrCong` | EXACT | datum omits field `embAt` of `LDat`; it follows from `lt`, `em_alg`, `inj` (both sides identify w with the prime where iota^{-1}∘sigma_v is small) | — |
| R26.L6 | `UpperTheory.Esk.finite_system_holds` | EXACT | — | — |
| R26 | `UpperTheory.Esk.holWC` | EXACT | — | — |
| R32.D1 | `UpperTheory.V.Z.Sym.Dict.IsAF` | EXACT | checked IsAF, EigS/EigT (`expo`, `deltaHalf`, `modExp`), Kall, lev, Lev/J, SDom, `Hi.dc`, VD/VG/repE/repG/thG | — |
| R32.D2 | `UpperTheory.V.Z.Sym.So.SD` | WRONG | (b) K_{D,v} := D^×(F_v) ∩ M_2(O_{L_v}) is not a group (contains scalar varpi); Lean `KD` = image of GL_2(integral closure); (d) the sandwich datum lacked the `Ok.off` clause "Δ has even valuation at v ∉ S_G" (only "2 | places in S_G" was kept); (e) S-base level written x^{-1}U_2 x ∩ S_A, Lean `IsBS.U`: g ∈ U ⟺ x^{-1} g x ∈ U_2, i.e. x U_2 x^{-1}; (e) asserted "finite-dimensional space" in the definition | K_{D,v} uses GL_2; even-valuation clause added; level x U_2 x^{-1}; "finite-dimensional" dropped |
| R32.L1 | `UpperTheory.V.Z.Sym.Wt.cG_tr` | EXACT | Lean allows any family `em`; paper takes the embeddings of Σ∞(L) (special case) | — |
| R32.L2 | `UpperTheory.V.Z.Sym.Dict.Br.bridgeEx` | DEVIATION | (c) the place v in the congruence clause was unbound (Lean `cong`: ∃ m ∀ g ∀ v). (d) "2 ∣ v(Δ) at every finite v" is stronger than `RingBr.loc` (v ∤ 2 only); correctly proved in the text | v bound: "for every finite place v of F" |
| R32.L3 | `UpperTheory.V.Z.Sym.Sig.sigMain` | DEVIATION | (a) Lean `SigOk.reg`: τ ∈ Ind ⇒ `IsSquare (τ^2-4)` ∧ τ not integral; print dropped "is a square" and said only "≠ 0" | "τ²−4 is a non-zero square in v" (proof already shows (a−a^{-1})²) |
| R32.L4 | `UpperTheory.V.Z.Sym.Loc.pKappa` | DEVIATION | (a) orbit count "E^×-orbit" without the action; Lean `pcount` uses `quoAct` (u acts by u/ū); "square unit discriminant" wrong when τ²−4 ∉ squares. (c) value (−1)^{[F:Q]} of the constant: Lean `BasePt` says ∃ e; the proof term uses exactly (−1)^{#(F→R)} (stronger, correct). The r_m index facts of (a) are not in the root; checked mathematically only | action specified; "unit discriminant" |
| R32.L5 | `UpperTheory.V.Z.Sym.Glob.tFId0` | EXACT | — (relative to corrected D2) | — |
| R32.L6 | `UpperTheory.V.Z.Sym.So.specF` | EXACT | hypothesis stated as R_{B_S}(f_{S,x0})-eigen rather than `EigS` (dc-eigen); Lean proof converts by `eigS` and uses only the R-eigen form (stronger, correct); (b) also states the R(f_K)-eigen line given by `posSpec` before `kSpec` | — |
| R32.L7 | `UpperTheory.V.Z.Sym.So.inS` | DEVIATION | (a) "w ∤ M whenever loc ∩ K^all ≤ U_2" for all w; Lean `CongEx` only for split w (proof uses a transvection); (c) second half omitted the hypothesis `Full U S₁` of `OutS` | (a) restricted to split w; (c) hypothesis added; Ledger (even-valuation clause of D2 for the constructed data) |
| R32 | `UpperTheory.V.Z.Sym.W.specOutS` | EXACT | — | — |
| R32a | `UpperTheory.V.Z.Bc.indCs` | EXACT | checked MixWtC, SplitBad (GM.Split/Unr), IndSys, HasSatGL, HasInfChar, infOf | — |
| R40.D1 | `UpperTheory.V.GradeZeroInterpolatingElement.Raw` | NOT CHECKED | (b),(c): Raw, Psi/al/be/th, Sb, T, Away, UnrT, XVan, Good field by field EXACT; Fin0/NoEnd/AllIrr skeleton EXACT; (d) host/Case II/III (`Host.Big`, `CaseII`, `CaseIII`, `OfCase`) and (e) `IsPt` sub-conditions, `IsAutQA`, `WitA` not unfolded | — |
| R40.D2 | `UpperTheory.V.Ws.Amb` | NOT CHECKED | `Amb`, `KPair` match; Fr, PD, IsPair, IsRes, Tower.Ok/Two/Fit/Deep, Four, seed and PM predicates not unfolded | — |
| R40.L1 | `UpperTheory.V.Lit.oneUse` | EXACT | — (HasExp read) | — |
| R40.L2 | `UpperTheory.Esk.mixSeed_of_alt` | DEVIATION | conclusion clause `PR ι r` of `MixSeedP` left out (r attached to a regular algebraic cusp form spherical or plain toral at every finite place, `PlainR`) | clause added; Ledger |
| R40.L3 | `UpperTheory.V.Z.Bc.seedIIs_alt` | EXACT | (SeedIIAlt: Ctx2, Ok, Two, Deep ⇒ seed pair, InV, entries) | — |
| R40.L4 | `UpperTheory.V.Z.Win.Birth.fourth_initial_of_prints_h` | EXACT | (SeedIVAlt) | — |
| R40.L5 | `UpperTheory.V.HV.DescentVanishingReductions.pmEx_of_printsH` | EXACT | (PMExAlt) | — |
| R40.L6 | `UpperTheory.V.Cu.existsTensorSeedTower_holds` | NOT CHECKED | (a) matches `ExistsTensorFactorTower` up to `LabOk` (not unfolded); (b) `chainIV_alt` not read | — |
| R40.L7 | `UpperTheory.V.Ws.x1` | NOT CHECKED | (a) matches `x1` (T.d = [T.F:Q]); `x1` also assumes `CohomologyHyp` (published cohomology bundle, not named in the print); (b)–(d) not read | — |
| R40.L8 | `UpperTheory.V.Cu.chain_rank_four_of_red_a_y_coin_fib_y` | NOT CHECKED | not read | — |
| R40.L9 | `UpperTheory.V.Ws.contradiction_star_promodular` | NOT CHECKED | not read | — |
| R40.R1 | (remark) | EXACT | users of `coreG` are `global_haarAverage_trace_identity` and `global_twisted_trace_bound`; not used directly by `sp4In0_alt` | — |
| R40 | `UpperTheory.V.HV.DescentVanishingReductions.sp4In0_alt` | EXACT | (SymplecticFourImageDense) | — |
| R40a.L1 | `UpperTheory.V.GradeZeroInterpolatingElement.dataEx` | NOT CHECKED | existence of a good datum with `OfCase` matches; (a),(d), the bounds c_2 ≤ n', m_0 ∣ o and "σ_p Frobenius for every p" (Good gives it only on T_D) come from rawEx/levOf/shaEq/facts, not read | — |
| R40a.L2 | `UpperTheory.V.X.soFin` | NOT CHECKED | (a) EXACT; (b),(c) not read | — |
| R40a.L3 | `UpperTheory.V.GradeZeroInterpolatingElement.locBase` | NOT CHECKED | not read | — |
| R40a.L4 | `UpperTheory.V.Th.rigSp4_alt` | EXACT | `KillsMu` hypotheses supplied by "D as in L1" (L1(d)) | — |
| R40a.L5 | `UpperTheory.V.GradeZeroInterpolatingElement.galoisRep_ineq_of_allIrreducible_nonvanishing` | EXACT | (Ineq, nrm = len/e_O) | — |
| R40a.L6 | `UpperTheory.GalN.V.numberSp4_n_alt` | NOT CHECKED | not read | — |
| R40a | `UpperTheory.V.HV.DescentVanishingReductions.countII_and_countIII_of_printsH_of_sp4In` | EXACT | one C for both cases = max of the two | — |
| R08.L1 | `UpperTheory.V.Pr.components_good_rank_three` | EXACT | (P1', P23', ThickLink, SeedIn, AllGood, OffFin) | — |
| R08.L2 | `UpperTheory.V.J.redAbs` | EXACT | (RedAbs, DenseB, VPt, IntPt, FixTan; (a) `J.torus`) | — |
| R08.L3 | `UpperTheory.V.J.unramified_algebraic_weights` | EXACT | (Num, UnrAt; Dense and purity predicates named) | — |
| R08.L4 | `UpperTheory.V.J.tanA` | NOT CHECKED | not read | — |
| R08.L5 | `UpperTheory.Gal.projectedFormsSystemPart.red2_alt` | NOT CHECKED | not read | — |
| R08.L6 | `UpperTheory.Gal.projectedFormsSystemPart.openEx2E_alt` | NOT CHECKED | not read | — |
| R08.L7 | `UpperTheory.V.Z.Win.Dn.hostEnd_of_loc3_frame_linkedEnd_downCsdK` | NOT CHECKED | not read | — |
| R08 | `UpperTheory.Gal.projectedFormsSystemPart.linkedUnlE_alt` | NOT CHECKED | not read | — |
| R08a.L1 | `UpperTheory.V.U3.exists_model` | NOT CHECKED | not read | — |
| R08a.L2 | `UpperTheory.V.U3.vlen_le` | NOT CHECKED | not read | — |
| R08a.L3 | `UpperTheory.V.Z.J.ptHyp_of_autB_of_lemW_of_isBase` | NOT CHECKED | not read | — |
| R08a | `UpperTheory.V.Z.J.oneCharU_of_katoTwoW_rig_admI_automorphy` | NOT CHECKED | not read | — |
| R08b | `UpperTheory.V.Z.J.count_i_of_printed_bound_k_kato_automorphy` | EXACT | (PropGK i ≥ 1, CorGK i ≥ 0, CountI) | — |

Totals: 51 results; EXACT 23, DEVIATION 8, WRONG 1, NOT CHECKED 19; 9 statements corrected; 3 Ledger remarks added (R26.L1, R32.L7, R40.L2).

## Details (Lean evidence)

### R26.L1 (DEVIATION)
`DAx` ends in `(mkDat c χ).Ax`; `structure Dat.Ax` has fields `cF : Countable F`, `cO`, `two : Nontrivial I`, `χn : ∀ h, ‖χ h‖ = 1`, `pos : ∀ s ≠ 0, ∀ x, 0 < hf s x`, then `rat … count`. The print had `cO`, `rat`, `smul`, `lev`, `mul`, `dbl`, `prod`, `mink`, `normal`, `count`, and the `DScale` sentence, but not `cF`, `two`, `χn`, `pos`. In (a)(iv) the first sentence bound `C` for |σ_v(det g)| and the next sentence re-quantified "for every δ, C, c > 0". Other points checked: `hf s x = absF(det x) / nF s x ^ 2`, `nF` a finprod of local max-norms; `Ht`, `Sg`, `Near`, `kap`, `PG`, the actions (`mk_smulO`: [γ]·[x] = [j(γ)x]); `normal` gives c > 0 only (C > 0 is harmless since Sg is monotone in C); `DTwo`, `DReps`/`IsReps` (act, det, loc with `aff`), `DGood` (`Good`, `Reg`, under `IsChi`).

### R26.L2 (DEVIATION)
`Dat.IsForm k f`: `hol : ∀ x, SepHol fun z => f (z, x)`, `SepHol f := Continuous f ∧ ∀ z v, Hol1 …`; `M k := span {f | IsForm k f}`. No continuity in x. With `IsChi` (χ trivial on `Kc c`) every IsForm is locally constant in x so the two definitions agree in L2(c); for a finite-order χ that is not continuous on K_1(c) (allowed in L3/L4) they differ, and `E4` (`IsForm k (Kern k y)`) puts the kernel, which then need not be jointly continuous, into M_k. `HCap`: `TR.lie F 2 (TR.oneL F 2) φ = 0` with `oneL = toL 1` (identity at all real places at once); the print's per-place statement is stronger and is proved in the text from the central character. `qdet` (via `qminor`) gives (u+1/2+E11)(u−1/2+E22) − E21E12 as printed.

### R26.L3 (DEVIATION)
`E6 : AllH … => FiniteDimensional ℂ (D.M k) → ∀ h, ∀ b, IsCut b → Integrable (b • ∑' kk) ∧ trace = ∫ b • ∑' kk`. Finite dimensionality is a hypothesis; L2(c) proves it only for the χ extending ω (IsChi), while L3 allows any finite-order χ with central compatibility.

### R32.D2 (WRONG)
`Glob.KD Δ O := (GL.map (integralClosure O (Lsq K Δ)).val).range.subgroupOf (DX Δ)` (invertible over the integral closure); `Glob.DA` is the restricted product w.r.t. `KD`. `So.SD.Ok.off : ∀ v ∉ Sg, IsLoc (Ov v) (cv v Δ)` with `IsLoc.two : IsUnit 2` and `IsLoc.even : EvenVal O Δ`; the print kept only the first. `Glob.Dat.IsBS.U : ∀ g : SA, g ∈ B.U ↔ x⁻¹ * g * x ∈ D.U2` and `FSx t x g = FS t (x⁻¹ * g * x)`. `Base.Forms` carries no finiteness; finiteness comes from `FinG/FinS/FinK` (`Base.Fin`).

### R32.L2 (DEVIATION)
`Bridge.Ok.cong : ∀ y m₀, m₀ ≠ 0 → ∃ m, m ≠ 0 ∧ ∀ g v, (∀ w over v, …) → …`. `RingBr.loc` only for `2 ∉ v.asIdeal`; the print's (d) for all v is proved in the text (unramified ⇒ even valuation).

### R32.L3 (DEVIATION)
`SigOk.reg : ∀ t ∈ S.P, ∀ τ, Ind S.H τ t → IsSquare (τ ^ 2 - 4) ∧ ¬ IsIntegral O τ`.

### R32.L4 (DEVIATION)
`pcount O τ t := wcount (Cint O τ)` for `quoAct τ` (`smul z S := (quo z * ·) '' S`, `quo z = z * star z⁻¹`); `IsFixP` (t·Im(x ȳ) duality, ω-stable). `BasePt : … → ∃ e : ℝ, ∀ τ …`; `basePt` proof: `refine ⟨(-1 : ℝ) ^ Fintype.card (F →+* ℝ), ?_⟩`.

### R32.L7 (DEVIATION)
`CongEx : … ∃ U, IsCong m U ∧ IsLevel U ∧ (2 ≤ n → ∀ w, IsSplitAt w → locU n w ⊓ Kall L n ≤ U → (m : 𝓞 L) ∉ w.asIdeal)`. `OutS : … → ∀ m U, 3 ≤ m → IsCong m U → Full U S₁ → …` with `Full U S := U ≤ Kall ∧ ∀ w ∈ S, locU n w ⊓ Kall ≤ U`.

### R40.L2 (DEVIATION)
`MixSeedP` conclusion: `… ∧ ResSum r ![1, ξ] ∧ (TypeAway r ![1, ξ] ∧ PR ι r) ∧ …`, `PR ι r := ∃ π, π.IsRegAlg ∧ AttR ι r π ∧ PlainR π`, `PlainR π := ∀ v, PlainAtR π v ∨ ∃ B, π.HasSat v B`. The root assumes `HypothesesH'` and `PropMHol` (proved bundles, R00a), consistent with the paper's convention.

## Not checked
R40.D1 (d),(e); R40.D2 beyond Amb/KPair; R40.L6 (b), L7 (b)–(d), L8, L9; R40a.L1 auxiliary claims, L2 (b),(c), L3, L6; R08.L4–L7, R08; R08a.L1–L3, R08a. No claim is made about them.
