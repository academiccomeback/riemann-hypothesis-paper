# Referee 3 Report for `P7_S5_e` (Unit `P7.S5.R19`)

Independent blind-unfolding Pass 3 audit of `E:/Riemann Hypothesis/paper/tex/sections/P7_S5_e.tex`. Blind Lean notes written before reading printed statements or closure reports in `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P7_S5_e/blind_lean_notes.md`. Verdicts below describe the closer's text BEFORE referee repair; all statement defects and fixable proof bugs have been repaired in place, and honest `[Ledger]` remarks have been restored for the three disguised outlines and the summary theorem Ledger.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P7.S5.R19.L13` | `GlobalTheory.T.trueColumn_exists_chainCharts_kernelData_forms` | `WRONG` | (1) `JIn.kin` requires `sigma_0^{k}(K_k) subseteq sigma_0(L)` (field inclusion of kernel coefficient field into `L`), not mere algebraicity of the seam; (2) `JIn.ch0` is `Subsingleton` (at most one chart), not "a single chart"; (3) preamble required `LatTied` for both (a) and (b), whereas (a) (`trueColumn_exists_chainCharts_kernelData_forms`) does not need `LatTied` and (b) (`jointsAtSplitUnramifiedPlaces_of_chainCharts`) holds for any `(D', O', k')` with `LatTied` (not only true-column `k`). | Rewrote preamble to separate (a) (no `LatTied`) from (b) (general `(D', O', k')` with `LatTied`); fixed `ch0` to "at most one chart" and `kin` to "every value of the seam of `k` lies in `sigma_0(L)`". |
| `res:P7.S5.R19.L14` | `GlobalTheory.T.adelicChainDatum_characterLaws_jointKernel` | `WRONG` | Statement asserted properties of `xi_ad(A_ad, alpha)` and `mu(k, u, mu, dt_U)` which were undefined at the point of statement (introduced only inside the proof). | Named the joint-kernel finite-adelic datum `xi_ad` and norm-one determinant character `mu_T` explicitly in the statement of `L14` (referencing the chain-chart data). |
| `res:P7.S5.R19.L16` | `GlobalTheory.T.kernelSite_arithmeticGroup_moves_frames` | `DEVIATION` | Restricted statement to "a site `(u, mu, w)`" (meaning `mu` is a used label), whereas Lean `AllSites` quantifies over all labels `mu` with `p_w not in Q_p(mu)` (no `Used` hypothesis). | Generalized statement to "a joint `J` for `k` at `(u, mu, w)` with `(u, w)` in the gate range and `p = p_w not in Q_p(mu)`" matching `AllSites`. |
| `res:P7.S5.R19.L17` | `GlobalTheory.T.kernelSite_series_independent_away_from_place_over_p` | `DEVIATION` | Same `AllSites` restriction to "a site" (used `mu`); also `D2(c)` `(Away)` omitted the `same_comp` hypothesis (same components for the two pairs of lattice tuples). | Generalized `L17` to `AllSites` and restored "have the same components" in `D2(c)` `(Away)`. |
| `res:P7.S5.R19.L25` | `GlobalTheory.T.homLattice_volume_completion_splitPlace` | `EXACT` | Matches `homLattice_volume_completion_splitPlace` field-by-field (`n > 0`, unramified dense completion isomorphism, closure membership iff local matrix-Hom lattice membership, `volP = p^{n * volE}`). | None needed for statement. |
| `res:P7.S5.R19.L26` | `Formalism.L2.PairingIndexBounds.Rec.model_at_split_places_holds` | `EXACT` | Matches `model_at_split_places_holds` and `split_place_moves_compose` field-by-field. | None needed for statement. |
| `res:P7.S5.R19.L27` | `GlobalTheory.T.kernelTheta_relation_of_indicator_relation_split` | `EXACT` | Matches `kernelTheta_relation_of_indicator_relation_split` field-by-field. | None needed for statement. |
| `res:P7.S5.R19.L18` | `GlobalTheory.T.kernelSite_law_and_fixedCoordinateStabiliserLaw` | `DEVIATION` | Same `AllSites` restriction to "a site" (used `mu`); also `D2(c)` `(Xi)` existentially quantified `Aw_{v,j}` and `aw_{v,j}` instead of fixing those attached to the operator system `X(J)`. | Generalized `L18` to `AllSites` and fixed `D2(c)` `(Xi)` to use the away-classes and quotients of `X(J)`. |
| `res:P7.S5.R19.L19` | `GlobalTheory.T.kernelSite_frameValues_all_steps_lt_m` | `DEVIATION` | Same `AllSites` restriction to "a site" (used `mu`). | Generalized `L19` to `AllSites`. |
| `res:P7.S5.R19.L28` | `Formalism.L2.KerInert.admissible_second_inert` | `EXACT` | Matches `admissible_second_inert` and `beProp_ofA` field-by-field. | None needed for statement. |
| `res:P7.S5.R19.L29` | `Formalism.L2.KerInert.Jet.adm11OfBeProp` | `EXACT` | Matches `adm11OfBeProp` field-by-field. | None needed for statement. |
| `res:P7.S5.R19.L20` | `Formalism.L2.KerInert.KGLt.first_kernel_law_global_small` | `EXACT` | Matches `first_kernel_law_global_small`, `admissible_second_of_variant`, and `admissible_third_of_second_eleventh` field-by-field. | None needed for statement. |
| `res:P7.S5.R19.L21` | `Formalism.L2.KerInert.admissible_second_inert` | `DEVIATION` | Bundles 8 admissibility clauses `(A2c), (A3b), (A4), (A5), (A5b), (A6), (A8), (A9)`, while its first `\Lean` root `admissible_second_inert` covers only `(A2c)`, without an explicit bundle note. | Added explicit parenthetical bundle note in `L21` stating it bundles the eight Lean theorems listed below (`(A2c)` and `(A9)` proved standalone in `L28, L29`). |
| `res:P7.S5.R19.L22` | `Formalism.L2.PairingIndexBounds.Ent.pending_tuple_admissible` | `DEVIATION` | Specialized the arbitrary index type `T : Type` of `pending_tuple_admissible` to `T = Pl`. | Generalized `L22` to an arbitrary index set `T` equipped with a position bijection (noting `T = Pl` in `(AE2)`). |
| `res:P7.S5.R19.L11` | `GlobalTheory.TwV.Lt.inert_theta_admissibility_of_complex_multiplication` | `EXACT` | Matches `inert_theta_admissibility_of_complex_multiplication` (`CM2 -> AdmAtEnt2`) field-by-field. | None needed for statement. |
| `res:P7.S5.R19` | `GlobalTheory.T.tuplesHaveLocalModels_at_constructedPoint_over_trueColumns` | `EXACT` | Matches `(a)` `tuplesHaveLocalModels_at_constructedPoint_over_trueColumns`, `(b)` `rowTwU`, and `(c)` `inert_theta_admissibility_of_complex_multiplication` field-by-field. | None needed for statement. |

Note: item `res:P7.S5.R19.L2.ledger` in the pre-computed diff list is a remark (not a numbered result; `first_root = (NONE)`) and is audited in `## PROOF REVIEW` below (Blocker 1).

### Verbatim `rhq.py` Evidence for Every `DEVIATION` and `WRONG`

#### `res:P7.S5.R19.L13` (`WRONG`)
```text
[theorem] GlobalTheory.T.trueColumn_exists_chainCharts_kernelData_forms  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/TrueColumnExistsChainChartsKernelDataFormsStatement.lean:10-12, dom=129)
    10| theorem _root_.GlobalTheory.T.trueColumn_exists_chainCharts_kernelData_forms : ∀ {B : Base} {X : PreX B.toPre} (I : TC B X), I.Ok → TC.Pins B X → ∀ (l : I.Laws) (Z : TC.Later B (I.cols l)) (l0 : I.Law0 l) (L : SizeData₂ (I.rec7 l Z)) (hT : GatTies (I.rec7 l Z)) (Gi : G.Inst (I.rec7 l Z) L) (Gl : G.LatInst (I.rec7 l Z)) (K : G.Consts) (Y : DivX (I.rec7 l Z)) (cX : ExtraC) (ex : Extra (I.rec7 l Z) L hT Gi Gl K Y cX) (t : KerEntTied ex) (C : ColsTiedSym (I.rec7 l Z)) (full : ColsFullS C) (g : Formalism.L2.G.GroupCompatibilityAll (I.rec7 l Z) hT ex.cmp), I.IsTw → ColIn.JetsIn I → ex.tw = I.tw l l0 Z → ex.errX.piT = X.piT → I.StdKer l Z t → GlobalTheory.Pdv.StdRd I l Z t → (∀ (u : B.Word) (a : I.ι) (i : ℕ) (c : ((I.rec7 l Z).chTw u a).cls i), (t.rd u a).pin i c ↔ (i + 1 ≤ B.R.m ∨ ∃ d, OverRow (Pr
        (declaration spans 2 lines)
```
```text
[theorem] GlobalTheory.T.jointsAtSplitUnramifiedPlaces_of_chainCharts  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/JointsAtSplitUnramifiedPlacesOfChainChartsStatement.lean:11-13, dom=288)
    11| theorem _root_.GlobalTheory.T.jointsAtSplitUnramifiedPlaces_of_chainCharts : ∀ {D : D7} {L : SizeData₂ D} {hT : GatTies D} {Gi : G.Inst D L} {Gl : G.LatInst D} {Kc : G.Consts} {Dx : DivX D} {cX : ExtraC} {ex : Extra D L hT Gi Gl Kc Dx cX} (t : KerEntTied ex) (μ : D.what₂.Tup), G.LatTied hT Gi Gl → (∀ u, Nonempty (JIn t u μ)) → GlobalTheory.TwV.JointsAt t μ
        (declaration spans 2 lines)
```
```text
[structure] GlobalTheory.Port.JIn  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/JointCmpEmbeddingYAlt.lean:54-82, dom=1)
    54| structure JIn (t : KerEntTied ex) (u : D.what₂.Word) (μ : D.what₂.Tup) where
    55|   Gd : GroupCompatibilityAll D hT ex.cmp
    56|   Hh : Formalism.L2.Herm.SymmetricHermitianColumns D
    57|   rel : Formalism.L2.Herm.SymmetricRelativeDeterminant D Hh
    58|   St : ChainCharts D u μ
    59|   A : AdData t u μ St
    60|   a : 𝓞 D.host.E
    61|   pins : AdPins A Hh.dt
    62|   tie : AdTie A Hh.dt a
    63|   val : ValAll ex.tw St
    64|   fin : ∀ i hi, Finite (St i hi).Ch
    65|   ord : ∀ i hi β, ∃ n : ℕ, 0 < n ∧ ∀ κ, ((St i hi).K β).lev.chi κ ^ n = 1
    66|   base : ∀ i hi β, latCo D.sp (gramN D i hi) (A.crd i hi) a 1 ((St i hi).K β).lev.Lb = StandardLatticesGL3.stdL D (D.R.N i)
    67|   joint0 : Joint0 Gd.herm.lev0 u (Gd.forms u)
    68|   e0 : (D.mem u).C.cls 0 ≃ (D.chTw u μ).cls 0
    69|   jointCmpEmbeddingY : (D.mem u).C.Y 0 ≃ (D.chTw u μ).Y 0
    70|   e0Tw : ∀ φ c y, D.e0Tw u μ φ (e0 c) (jointCmpEmbeddingY y) = φ c y
    71|   lev0 : ∀ β : (St 0 (Nat.zero_le _)).Ch, ((St 0 _).K β).lev.Lb = (Gd.forms u).cls0.lev.Lb ∧
    72|     ((St 0 _).K β).lev.Uloc = (Gd.forms u).cls0.lev.Uloc ∧ ((St 0 _).K β).lev.U = (Gd.forms u).cls0.lev.U ∧
    73|     ∀ (κ : ((St 0 _).K β).lev.U) (κ' : (Gd.forms u).cls0.lev.U), κ.1 = κ'.1 → ((St 0 _).K β).lev.chi κ = (Gd.forms u).cls0.lev.chi κ'
    74|   ch0 : Subsingleton (St 0 (Nat.zero_le _)).Ch
    75|   y0 : ∀ c, ∃ κ : (Gd.forms u).cls0.lev.U, ((St 0 (Nat.zero_le _)).y (e0 c)).1 = ((Gd.forms u).cls0.y c).1 * κ.1 ∧
    76|     (Gd.forms u).cls0.lev.chi κ = 1 ∧ ∀ v : HeightOneSpectrum (𝓞 D.host.F), (∀ q ∈ Dx.Qp μ, ((q : ℕ) : 𝓞 D.host.F) ∉ v.asIdeal) →
    77|       bc (prV (E := D.host.E) v) κ.1 = 1
    78|   fr0 : ∀ y, (St 0 (Nat.zero_le _)).eY (jointCmpEmbeddingY y) = (Gd.forms u).val0.eY y
    79|   rat : ∀ j, j < D.R.m → (ex.tw.fm u μ).KRat j
    80|   kin : ∀ y : t.X.K, ∃ k : D.what₂.LL, D.what₂.embLL k = t.seam.σ₀ y
    81|   chiD : ∀ z : D.Dt, ∃ r : D.what₂.LL, D.what₂.embLL r = ((D.chiD z : ℂˣ) : ℂ)
```

#### `res:P7.S5.R19.L14` (`WRONG`)
```text
[theorem] GlobalTheory.T.adelicChainDatum_characterLaws_jointKernel  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/AdelicChainDatumCharacterLawsJointKernelStatement.lean:6-8, dom=708)
     6| theorem _root_.GlobalTheory.T.adelicChainDatum_characterLaws_jointKernel : UnderTie (fun {D L hT Gi Gl Kc Y cX ex t u μ St} A dtU a => AdLawAt A dtU a (xiAd A a) (muOf t u μ dtU))
        (declaration spans 2 lines)
```
```text
[def] GlobalTheory.TwV.xiAd  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/UnderTie.lean:48-54, dom=1)
    48| def xiAd : AdDatum St
        (declaration spans 6 lines)
```
```text
[def] GlobalTheory.TwV.muOf  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/UnderTie.lean:58-60, dom=1)
    58| def muOf (j : ℕ) (x : (AfE D.host.F D.host.E)ˣ) : ℂ
        (declaration spans 2 lines)
```

#### `res:P7.S5.R19.L16`, `L17`, `L18`, `L19` (and `res:P7.S5.R19.D2`) (`DEVIATION`)
```text
[def] GlobalTheory.TwV.AllSites  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/JointCmpEmbeddingY.lean:179-189, dom=1)
   179| def AllSites (Q : ∀ {D : D7} {L : SizeData₂ D} {hT : GatTies D} {Gi : G.Inst D L} {Gl : G.LatInst D} {Kc : G.Consts} {Dx : DivX D} {cX : ExtraC}
   180|     {ex : Extra D L hT Gi Gl Kc Dx cX} {u : D.what₂.Word} {μ : D.what₂.Tup} {w : D.what₂.places.Pl}
   181|     {hg : GIdx D.host (D.mem u).A.T (D.what₂.places.resChar w)} {Lv : Levels (Gl.Fl u w hg)} {I : CmpJIn ex.tw u μ w hg Lv}
   182|     {H : CmpJHyp ex.cmp I} {X : LabIn I} [Fact (D.what₂.places.resChar w).Prime] {std : Lt.StdAtW D Gl u w hg} {t : KerEntTied ex}
   183|     {J : Joint t H X}, J.At std → Prop) : Prop :=
   184|   ∀ {D : D7} {L : SizeData₂ D} {hT : GatTies D} {Gi : G.Inst D L} {Gl : G.LatInst D} {Kc : G.Consts} {Dx : DivX D} {cX : ExtraC}
   185|     {ex : Extra D L hT Gi Gl Kc Dx cX} {u : D.what₂.Word} {μ : D.what₂.Tup} {w : D.what₂.places.Pl}
   186|     {hg : GIdx D.host (D.mem u).A.T (D.what₂.places.resChar w)} {Lv : Levels (Gl.Fl u w hg)} {I : CmpJIn ex.tw u μ w hg Lv}
   187|     {H : CmpJHyp ex.cmp I} {X : LabIn I} [Fact (D.what₂.places.resChar w).Prime] {std : Lt.StdAtW D Gl u w hg} {t : KerEntTied ex}
   188|     {J : Joint t H X} (S : J.At std), Q S
```
```text
[def] GlobalTheory.TwV.JointsAt  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/JointCmpEmbeddingY.lean:190-193, dom=1)
   190| def JointsAt (t : KerEntTied ex) (μ : D.what₂.Tup) : Prop :=
   191|   ∀ u (w : D.what₂.places.Pl) (hg : GIdx D.host (D.mem u).A.T (D.what₂.places.resChar w)), D.what₂.places.resChar w ∉ Dx.Qp μ →
   192|     ∃ (Lv : Levels (Gl.Fl u w hg)) (I : CmpJIn ex.tw u μ w hg Lv) (H : CmpJHyp ex.cmp I) (X : LabIn I), Nonempty (Joint t H X)
```
```text
[theorem] GlobalTheory.T.kernelSite_arithmeticGroup_moves_frames  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/KernelSiteArithmeticGroupMovesFramesStatement.lean:8-10, dom=40)
     8| theorem _root_.GlobalTheory.T.kernelSite_arithmeticGroup_moves_frames : AllSites (fun {D L hT Gi Gl Kc Dx cX ex u μ w hg Lv I H X} [Fact (D.what₂.places.resChar w).Prime] {std t J} S => J.Dict std → S.Move)
        (declaration spans 2 lines)
```
```text
[theorem] GlobalTheory.T.kernelSite_series_independent_away_from_place_over_p  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/KernelSiteSeriesIndependentAwayFromPlaceOverPStatement.lean:8-10, dom=148)
     8| theorem _root_.GlobalTheory.T.kernelSite_series_independent_away_from_place_over_p : AllSites (fun {D L hT Gi Gl Kc Dx cX ex u μ w hg Lv I H X} [Fact (D.what₂.places.resChar w).Prime] {std t J} S => J.Dict std → S.Away)
        (declaration spans 2 lines)
```
```text
[def] GlobalTheory.TwU.AwayTie  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/NatCastMemOfPlace.lean:85-99, dom=1)
    85| def AwayTie (v : X.Pl) (j : ℕ) : Prop :=
    86|   ∃ P : HeightOneSpectrum (𝓞 D.host.E), GL3Theta.SplitP D P ∧
    87|     Formalism.HermitianLatticesTheory.localization₂ P.asIdeal (D.host.AA0 : Submodule (𝓞 D.host.E) D.host.E) = Formalism.HermitianLatticesTheory.localization₂ P.asIdeal (1 : Submodule (𝓞 D.host.E) D.host.E) ∧ P ∉ SS ∧ Formalism.L2.Col.conjPrime₂ P ∉ SS ∧
    88|     ((cl : ℕ) : 𝓞 D.host.E) ∉ P.asIdeal ∧ ((cl : ℕ) : 𝓞 D.host.E) ∉ (Formalism.L2.Col.conjPrime₂ P).asIdeal ∧
    89|     (∀ x : 𝓞 D.host.E, ∃ y : X.G.P.W v, ρ v x = algebraMap _ _ y ∧ (x ∈ P.asIdeal ↔ (p : X.G.P.W v) ∣ y)) ∧
    90|     (∀ (y : X.G.P.W v) (n : ℕ), ∃ (x : 𝓞 D.host.E) (z : X.G.P.W v), ρ v x = algebraMap _ _ (y + (p : X.G.P.W v) ^ n * z)) ∧
    91|     ∃ u u' : X.G.Kf, X.vEqK u 0 ∧ X.vEqK u' 0 ∧
    92|       ∀ (La Lb : X.Lt j) (La' Lb' : X.Lt (j + 1)), (X.Pj j).IsLatTup La.2 → (X.Pj (j + 1)).IsLatTup La'.2 →
    93|         (X.Pj j).IsLatTup Lb.2 → (X.Pj (j + 1)).IsLatTup Lb'.2 → aw X v j La La' = aw X v j Lb Lb' →
    94|         GL3Theta.EqOff D P (fd.kerN j La) (fd.kerN j Lb) ∧ GL3Theta.EqOff D P (fd.kerN (j + 1) La') (fd.kerN (j + 1) Lb') ∧
    95|         fd.frM j La = fd.frM j Lb ∧ fd.frM (j + 1) La' = fd.frM (j + 1) Lb' ∧
    96|         xiM X fd Ξ₀ j La La' = xiM X fd Ξ₀ j Lb Lb' ∧
    97|         pPow X j La La' * TaylorLogMetric.lamC lam (scal0 X fd χ muT j La La') * E.iK (u ^ len X v j Lb.2 * u' ^ len X v (j + 1) Lb'.2) =
    98|           pPow X j Lb Lb' * TaylorLogMetric.lamC lam (scal0 X fd χ muT j Lb Lb') * E.iK (u ^ len X v j La.2 * u' ^ len X v (j + 1) La'.2)
```
```text
[theorem] GlobalTheory.T.kernelSite_law_and_fixedCoordinateStabiliserLaw  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/KernelSiteLawAndFixedCoordinateStabiliserLawStatement.lean:8-10, dom=356)
     8| theorem _root_.GlobalTheory.T.kernelSite_law_and_fixedCoordinateStabiliserLaw : AllSites (fun {D L hT Gi Gl Kc Dx cX ex u μ w hg Lv I H X} [Fact (D.what₂.places.resChar w).Prime] {std t J} S => S.Pair → S.Pos → S.Move → S.Away → S.Law ∧ Lt.LawInLt (sysS H X std) S.hfin S.E S.hLT (hT.gat_pos u w hg) (J.fd std) t.B t.χ S.lam (GlobalTheory.TwU.ssRec t u μ) (t.rd u μ).lev (J.xi0 std S.Xi) S.muT ∧ AdmLoc.XiIn (sysS H X std) S.E S.hfin S.hst S.hLT (hT.gat_pos u w hg) (J.fd std) t.B t.χ S.lam (GlobalTheory.TwU.ssRec t u μ) (t.rd u μ).lev (J.xi0 std S.Xi) S.muT)
        (declaration spans 2 lines)
```
```text
[def] Formalism.L2.G.Pend.XiEx  (Formalism/LocalToGlobal/GroupLattices/PendingLemmas/XiOfSpec.lean:26-27, dom=1)
    26| def XiEx (v : X.Pl) (j : ℕ) : Prop := ∃ Ξ : XiTy X Kc v j, IsXi X Kc ThF v j Ξ
```
```text
[theorem] GlobalTheory.T.kernelSite_frameValues_all_steps_lt_m  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/KernelSiteFrameValuesAllStepsLtMStatement.lean:9-11, dom=623)
     9| theorem _root_.GlobalTheory.T.kernelSite_frameValues_all_steps_lt_m : AllSites (fun {D L hT Gi Gl Kc Dx cX ex u μ w hg Lv I H X} [Fact (D.what₂.places.resChar w).Prime] {std t J} S => J.Dict std → S.Pair → S.Pos → S.Law → ∀ j < D.R.m, S.Del j)
        (declaration spans 2 lines)
```

#### `res:P7.S5.R19.L21` (`DEVIATION`)
```text
[theorem] Formalism.L2.KerInert.admissible_second_inert  (Formalism/LocalToGlobal/InertKernelTheory/AdmissibleEleventhInert.lean:15-20, dom=4)
    15| theorem admissible_second_inert (D : Formalism.BasicNotions.D7) (cc : Ideal (NumberField.RingOfIntegers D.host.K)) (δ : ℂ) (p : ℕ)
    16|     [Fact p.Prime] (g : G1 p) (hLT : LTIso g) (hAt : At D cc δ g) (h5 : 5 ≤ p) (hin : InertK D p)
    17|     (hW : ModelOverW g.lam g.abelian₂ g.C) (X : Formalism.MainNotions.FormalGroupSystem.Sys p) (Y : Formalism.MainNotions.FormalGroupSystem.Pend X) (hY : Y.be = beLT hLT) :
    18|     Formalism.MainNotions.FormalGroupSystem.adm2c D X Y
        (declaration spans 5 lines)
```

#### `res:P7.S5.R19.L22` (`DEVIATION`)
```text
[theorem] Formalism.L2.PairingIndexBounds.Ent.pending_tuple_admissible  (Formalism/LocalToGlobal/PairingIndexBounds/RowActionCoefficients/LatticeShapeMiddleHolds.lean:26-29, dom=419)
    26| theorem pending_tuple_admissible (D : Formalism.BasicNotions.D7) : Formalism.MainNotions.FormalGroupSystem.adm7 D X (pendT X E hfin hst hLT pos F)
        (declaration spans 3 lines)
```

## PROOF REVIEW

Summary of findings BEFORE repair: `4` blockers, `5` majors, `2` minors. Note that Pass 3 genuinely closed `res:P7.S5.R19.L13.ledger` (Step 4 `(R1)`/`(R2)`, ~112 decls), `res:P7.S5.R19.L11.ledger` (`(CM2) => (AE2)` via `L28`, `L29`, `L20`, `L21`, `L22`), and the `(Move)`, `(Away)`, `(Law)`, `(LawIn)`, `(Xi)` subtrees of `L6.ledger` (via `L16`, `L17`, `L25`, `L26`, `L27`, `L18`, after fixing the mathematical bugs documented below). All 224 unique `\LeanRef` names in the repaired file were verified to exist in Lean (`0` missing), all 330+ `\cref`/`\Cref` resolve (`0` missing), and there is zero circularity with `P7_S5_f.tex` (`R20.L5..L10`).

### Blocker 1 — `res:P7.S5.R19.L13` (and `res:P7.S5.R19.L2.ledger`)
- **Severity**: `blocker`
- **Issue**: Besides the statement errors audited above, Pass 3 deleted the `[Ledger]` status of `res:P7.S5.R19.L2.ledger` (turning it into a `[Note]` remark after `L2`), while `(a)` Steps 1–2 and `(b)` Steps 1–3 of `L13` were only disguised outlines hiding five unproved constructors (~324 declarations: `jIn_nonempty_true` `dom=128` including `goodCharts_all` 34 and `adTie_true` 69, plus `jointsAt_of_jIn` `dom=287` including `cmpJHyp_inTw_site` 170, `oneHyp_lev0At` 25, `formsSharpAt_of_pins` 22) behind `\LeanRef` tags and undefined symbols. Furthermore `P14_S2_c.tex:162` explicitly cites `res:P7.S5.R19.L2.ledger` as an open chart-reading Ledger. (By contrast, `(a)` Step 4 `(R1)`/`(R2)` ~112 decls IS genuinely proved on the page and `L13.ledger` remains closed.)
- **Verbatim Lean evidence**:
```text
[theorem] GlobalTheory.Port.jIn_nonempty_true  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/TrueColumnExistsChainChartsKernelDataForms.lean:23-103, dom=128)
-- dominator-tree children: 12 (total dom 127); showing 12
    [theorem] GlobalTheory.T.trueColumn_kernelData_compatible_stepCharts  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/TrueColumnKernelDataCompatibleStepChartsStatement.lean:11-13, dom=70)
    [theorem] GlobalTheory.T.trueColumnChoice_goodCharts_every_stage  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/TrueColumnChoiceGoodChartsEveryStageStatement.lean:9-11, dom=36)
    [theorem] GlobalTheory.T.companionLattice_trueColumn_baseLattice_eq_standard  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/CompanionLatticeTrueColumnBaseLatticeEqStandardStatement.lean:9-11, dom=7)
    [theorem] GlobalTheory.T.placeUnderTwistPrime_over_tupleRamifiedPrime  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/PlaceUnderTwistPrimeOverTupleRamifiedPrimeStatement.lean:9-11, dom=3)
    [theorem] GlobalTheory.T.trueColumnTupleKernels_rational  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/TrueColumnTupleKernelsRationalStatement.lean:9-11, dom=2)
    [theorem] GlobalTheory.T.trueColumn_orthonormalCoords_eq_given  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/TrueColumnOrthonormalCoordsEqGivenStatement.lean:9-11, dom=2)
    [theorem] GlobalTheory.T.kernelCoefficientField_le_coefficientField  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/KernelCoefficientFieldLeCoefficientFieldStatement.lean:9-11, dom=2)
    [theorem] GlobalTheory.hServTwoSidesJoint0  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/HServTwoSidesJoint0.lean:12-19, dom=1)
    [theorem] GlobalTheory.Mem.Col2.AdT.mvL_one  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/RepresentativeLatticeEqCompanionOfAdelicRep.lean:24-29, dom=1)
    [theorem] GlobalTheory.Mem.Col2.AdT.latAd_eq_of_latS  (Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/RepresentativeLatticeEqCompanionOfAdelicRep.lean:10-23, dom=1)
    [def] GlobalTheory.TwU.AtTrue.charts  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/ReadsMove.lean:34-38, dom=1)
    [abbrev] GlobalTheory.TwU.AtTrue.Fam  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/ReadsMove.lean:20-23, dom=1)
```
```text
[theorem] GlobalTheory.TwV.jointsAt_of_jIn  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/JointsAtSplitUnramifiedPlacesOfChainCharts.lean:26-76, dom=287)
-- dominator-tree children: 24 (total dom 286); showing 24
    [theorem] GlobalTheory.T.comparison_data_statements_at_site  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/ComparisonDataStatementsAtSiteStatement.lean:10-12, dom=171)
    [theorem] GlobalTheory.T.step_zero_level_statements_of_joint  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/StepZeroLevelStatementsOfJointStatement.lean:15-17, dom=25)
    [theorem] GlobalTheory.FormsSharpTie.formsSharpAt_of_pins  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/FormsSharpAtOfValTied.lean:230-236, dom=22)
    [theorem] GlobalTheory.T.exists_labIn_c0_cls_eq_levelZeroClass  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/SiteLabelsWithStepZeroClassMapStatement.lean:11-13, dom=13)
    [theorem] GlobalTheory.T.exists_comparisonSiteData_over_chainCharts  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/ExistsComparisonSiteDataOverChainChartsStatement.lean:10-12, dom=12)
    [theorem] GlobalTheory.TwV.LbB.lbAtB_of  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/MulVecMemColSpan.lean:202-207, dom=9)
    [theorem] GlobalTheory.T.site_localIdentifications_eq_stepZero  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/SiteLocalIdentificationsEqStepZeroStatement.lean:11-13, dom=7)
    [theorem] GlobalTheory.T.step_basis_spans_latticeFirstFactor_at_p  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/StepBasisSpansLatticeFirstFactorAtPStatement.lean:11-13, dom=5)
    [theorem] GlobalTheory.TwV.LbB.lbAtB_lev0At  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/SplAlgLocAt.lean:48-51, dom=3)
    [theorem] GlobalTheory.T.comparisonSite_charts_twists_eq_tupleChain  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/ComparisonSiteChartsTwistsEqTupleChainStatement.lean:10-12, dom=3)
    [theorem] GlobalTheory.coprime_absNorm_ccK_of_gIdx  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/CoprimeAbsNormCcKOfGIdx.lean:24-36, dom=2)
    [structure] GlobalTheory.Port.SiteD  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/MemberChainFormsLevelPrimeEqMember.lean:91-95, dom=2)
    [theorem] GlobalTheory.TwV.LbB.reL_eq_map  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/SplAlgLocAt.lean:31-36, dom=1)
    [theorem] GlobalTheory.TwV.LbB.frAtB_re  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/MulVecMemColSpan.lean:180-195, dom=1)
    [def] GlobalTheory.TwV.LbB.FrAtB  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/MulVecMemColSpan.lean:21-26, dom=1)
    [theorem] GlobalTheory.chTw_DGam_dvd_mem_DGam  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/ChTwDGamDvdMemDGam.lean:15-18, dom=1)
    [structure] GlobalTheory.Port.SiteGood  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/MemberChainFormsLevelPrimeEqMember.lean:529-533, dom=1)
    [structure] GlobalTheory.Port.SiteRest  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/MemberChainFormsLevelPrimeEqMember.lean:520-528, dom=1)
    [theorem] GlobalTheory.Port.reL_symm  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/MemberChainFormsLevelPrimeEqMember.lean:504-514, dom=1)
    [theorem] GlobalTheory.Port.fl_mm_eq  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/MemberChainFormsLevelPrimeEqMember.lean:458-461, dom=1)
    [theorem] GlobalTheory.Port.fl_t  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/MemberChainFormsLevelPrimeEqMember.lean:296-299, dom=1)
    [def] GlobalTheory.Port.foOf  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/JointCmpEmbeddingYAlt.lean:32-44, dom=1)
    [theorem] GlobalTheory.Port.fillRec  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/ExistsUnifPow.lean:50-65, dom=1)
    [theorem] GlobalTheory.Port.hypTJC_site  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/ChartTies3Site.lean:49-57, dom=1)
```
- **Fix applied**: Repaired `L13` statement, replaced non-routine `\LeanRef` tags in `(a)` Steps 1–2 and `(b)` Steps 1–3 with `\texttt{...}` and explicit "outline of the open constructor" headings, removed the closer's `[Note]` remark after `L2`, and restored `\begin{remark}[Ledger]\label{res:P7.S5.R19.L2.ledger}` directly after `L13` listing strictly the five open constructors (~324 declarations).

### Blocker 2 — `res:P7.S5.R19.L14` (and `res:P7.S5.R19.L5.ledger`)
- **Severity**: `blocker`
- **Issue**: Besides undefined objects in the statement, Pass 3 deleted `res:P7.S5.R19.L5.ledger` and replaced it with a 25-line outline sketching ~700 declarations under `GlobalTheory.TwV.adLawAt_xiAd` (10 multi-regime character-law, dependence, level-equivariance, and integrality theorems, without defining `IsPtAd`, `Xi^{mat}`, `Xi^{cpl}`, or `Xi^{top}`) while attaching `\LeanRef` to 50–708 declaration theorems.
- **Verbatim Lean evidence**:
```text
[theorem] GlobalTheory.TwV.adLawAt_xiAd  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/AdelicChainDatumCharacterLawsJointKernel.lean:62-117, dom=700)
-- dominator-tree children: 68 (total dom 699); showing 40
    [theorem] GlobalTheory.T.chartPoints_exist_and_classPoints_representatives  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/ChartPointsExistAndClassPointsRepresentativesStatement.lean:6-8, dom=95)
    [theorem] GlobalTheory.T.finiteDatum_dependsOnlyAtBadPlaces_firstCoupledStep  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/FiniteDatumDependsOnlyAtBadPlacesFirstCoupledSteStatement.lean:6-8, dom=81)
    [theorem] GlobalTheory.T.stepCharacterLaws_normOneIdeles_of_kernelChain  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/StepCharacterLawsNormOneIdelesOfKernelChainStatement.lean:6-8, dom=64)
    [theorem] GlobalTheory.T.finiteDatum_dependsOnlyAtBadPlaces_matrixStep  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/FiniteDatumDependsOnlyAtBadPlacesMatrixStepStatement.lean:6-8, dom=58)
    [theorem] GlobalTheory.T.lastStep_adelicDatum_level_equivariance  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/LastStepAdelicDatumLevelEquivarianceStatement.lean:6-8, dom=54)
    [theorem] GlobalTheory.TwV.AwayTop.ptAway_top  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/SymmTransSymm.lean:29-86, dom=52)
    [theorem] GlobalTheory.T.adelicDatum_level_equivariance_first_coupled_step  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/AdelicDatumLevelEquivarianceFirstCoupledStepStatement.lean:6-8, dom=46)
    [theorem] GlobalTheory.T.adelicDatum_invariance_support_kernelChain  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/AdelicDatumInvarianceSupportKernelChainStatement.lean:6-8, dom=46)
    [theorem] GlobalTheory.T.finiteAdelicDatum_rationalInvariance_of_kernelChain  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/FiniteAdelicDatumRationalInvarianceOfKernelChainStatement.lean:6-8, dom=44)
    [theorem] GlobalTheory.LevMuDet.muOf_det_lev  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/MuCharacterDetLevelEqLocalTameProduct.lean:416-488, dom=30)
    [theorem] GlobalTheory.T.finiteDatum_levelEquivariance_at_matrixSteps  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/FiniteDatumLevelEquivarianceAtMatrixStepsStatement.lean:6-8, dom=28)
    [theorem] GlobalTheory.FrameAway.frame_core  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/ChainChartFramesBadPrimeCongruentOneOfAdelicAgre.lean:43-137, dom=12)
    [theorem] GlobalTheory.T.adelicFiniteDatum_integralOffBadPrimes  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/AdelicFiniteDatumIntegralOffBadPrimesStatement.lean:6-8, dom=8)
    [theorem] GlobalTheory.T.exists_vector_prescribed_cosets_badPrimes_frames  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/ExistsVectorPrescribedCosetsBadPrimesFramesStatement.lean:11-15, dom=5)
    [theorem] GlobalTheory.TwV.AwayTopG.topDat_frames_vGs  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/LastStepDatumTypePrimeInvariantFramesCongruentOn.lean:42-133, dom=4)
    [theorem] GlobalTheory.T.couplingCoset_eq_chartPointCoset  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/CouplingCosetEqChartPointCosetStatement.lean:6-8, dom=4)
    [theorem] GlobalTheory.T.chartBaseCoset_bounded_typePrimes_and_twist  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/ChartBaseCosetBoundedTypePrimesAndTwistStatement.lean:11-16, dom=4)
    [theorem] GlobalTheory.TwU.MidIndep.congAt_local  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/XiAtCongInvariant.lean:52-82, dom=3)
    [theorem] GlobalTheory.T.pulledLatticeVector_mem_dualBaseLatticeCompletion  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/PulledLatticeVectorMemDualBaseLatticeCompletionStatement.lean:18-27, dom=3)
    [theorem] GlobalTheory.TopFrameQ.lam_of_topDat_ne  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/LastStepDatumTwistPrimeInvariantCongruentFrames.lean:95-130, dom=3)
    [theorem] GlobalTheory.TwV.FnlAwayCpl.exists_latS_pullV  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/ChartFunctionalEqOfAgreeBadPlacesAllSteps.lean:54-62, dom=3)
    [theorem] GlobalTheory.TwU.latBack_seam_lat  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/AdelicLatAtRep.lean:12-21, dom=3)
    [theorem] GlobalTheory.TopFrameQ.abelian₂.move  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/LastStepDatumTwistPrimeInvariantCongruentFrames.lean:48-64, dom=2)
    [theorem] GlobalTheory.T.exists_unitaryAut_columnField_of_standard_unitary_matrix  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/ExistsUnitaryAutColumnFieldOfStandardUnitaryMatrStatement.lean:12-14, dom=2)
    [theorem] GlobalTheory.FramesDet.det_congAt  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/DetInvMulFrameReadingCongruentOneModNorm.lean:36-97, dom=2)
    [def] Formalism.L2.Ker.Seam.lat  (Formalism/LocalToGlobal/KernelLattices/ThDistC.lean:470-472, dom=1)
    [theorem] GlobalTheory.unitary_conj_orthonormal  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/OrthonormalCoordsConjUnitaryStandardForm.lean:12-29, dom=1)
    [theorem] GlobalTheory.T.muCharacter_det_level_eq_local_tame_product  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/MuCharacterDetLevelEqLocalTameProductStatement.lean:8-17, dom=1)
    [def] GlobalTheory.TwU.latBack  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/MemLatBack.lean:33-35, dom=1)
    [def] GlobalTheory.TwU.seamVec  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/MemLatBack.lean:22-32, dom=1)
    [theorem] GlobalTheory.LatAway.mem_latAd_iff  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/LocalizedLatticeEqOfAdelicMatricesAgreeAtPlace.lean:141-168, dom=1)
    [theorem] GlobalTheory.TwU.funMoved_ratA_act  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/LevelPrimeFunctionalsMoveRationalLatticeAut.lean:14-29, dom=1)
    [theorem] GlobalTheory.FrameRat.nearAt_liftFr_smul  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/LevelFrameLiftUnitaryAutNearAdelicMatrixDepthOne.lean:14-29, dom=1)
    [theorem] GlobalTheory.TwV.AwayTopG.symm_near  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/LastStepDatumTypePrimeInvariantFramesCongruentOn.lean:30-39, dom=1)
    [theorem] GlobalTheory.TwV.AwayTopG.symm_mem_stdAt  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/LastStepDatumTypePrimeInvariantFramesCongruentOn.lean:26-29, dom=1)
    [theorem] GlobalTheory.TopFrameQ.intAt_inv_pow_le  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/LastStepDatumTwistPrimeInvariantCongruentFrames.lean:148-152, dom=1)
    [theorem] GlobalTheory.TopFrameQ.lam_comp  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/LastStepDatumTwistPrimeInvariantCongruentFrames.lean:141-147, dom=1)
    [theorem] GlobalTheory.TopFrameQ.abelian₂.of_basis  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/LastStepDatumTwistPrimeInvariantCongruentFrames.lean:65-73, dom=1)
    [def] GlobalTheory.TopFrameQ.abelian₂  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/LastStepDatumTwistPrimeInvariantCongruentFrames.lean:42-44, dom=1)
    [theorem] GlobalTheory.TopFrameQ.cong_symm  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/LastStepDatumTwistPrimeInvariantCongruentFrames.lean:33-41, dom=1)
```
- **Fix applied**: Repaired `L14` statement, converted non-routine `\LeanRef` tags in `L14` to `\texttt{...}` with honest outline framing, and restored `\begin{remark}[Ledger]\label{res:P7.S5.R19.L5.ledger}` directly after `L14` listing strictly the ten open theorems under `adLawAt_xiAd` (~700 declarations).

### Blocker 3 — `res:P7.S5.R19.L19` (and `res:P7.S5.R19.L6.ledger`)
- **Severity**: `blocker`
- **Issue**: Pass 3 deleted `res:P7.S5.R19.L6.ledger` while replacing `(Del_j)` (`L19`) with a 20-line outline over ~623 declarations (`GlobalTheory.TwV.DelA.tieDel_all_steps` `dom=622`, including `delPolAt_site` 201, `serAt_all` 133, `moved_forms_at_source` 97, `pullAt_of_dict` 69, `polDel_realises` 68, `kerTh_eq_pull` 60, `equiv_frame_b` 41, `cKs_unit_indep` 34, `transported_frame_realAt` 22) containing ~20 undefined symbols and `\LeanRef` tags on large unproved theorems.
- **Verbatim Lean evidence**:
```text
[theorem] GlobalTheory.TwV.DelA.tieDel_all_steps  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/KernelSiteFrameValuesAllStepsLtM.lean:23-95, dom=622)
-- dominator-tree children: 105 (total dom 621); showing 40
    [theorem] GlobalTheory.T.kernelSite_contractionIdentity_operatorHalf  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/KernelSiteContractionIdentityOperatorHalfStatement.lean:7-9, dom=204)
    [theorem] GlobalTheory.T.movedForms_operator_degrees_at_kernelSource  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/MovedFormsOperatorDegreesAtKernelSourceStatement.lean:9-11, dom=98)
    [theorem] GlobalTheory.FrameB.equiv_frame_b  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/EquivFrameBTheta.lean:470-476, dom=41)
    [theorem] GlobalTheory.T.stepDeterminantConstant_unit_independent  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/StepDeterminantConstantUnitIndependentStatement.lean:9-11, dom=35)
    [theorem] GlobalTheory.T.frame_polynomials_weight_realised_next_level  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/FramePolynomialsWeightRealisedNextLevelStatement.lean:7-9, dom=28)
    [theorem] GlobalTheory.T.transportedFramePolynomial_complex_values_at_point  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/TransportedFramePolynomialComplexValuesAtPointStatement.lean:9-11, dom=23)
    [theorem] GlobalTheory.T.changedFrame_rational_unitary  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/ChangedFrameRationalUnitaryStatement.lean:9-11, dom=15)
    [theorem] GlobalTheory.T.realising_polynomial_blockwise_homogeneous  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/RealisingPolynomialBlockwiseHomogeneousStatement.lean:7-9, dom=10)
    [theorem] GlobalTheory.TwV.DelA.eT_last_pair  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/RealPlaceBlockWeightLastEntryConsecutiveLevels.lean:81-94, dom=9)
    [theorem] GlobalTheory.T.realAt_succ_iff_decomposition_values  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/RealAtSuccIffDecompositionValuesStatement.lean:9-11, dom=9)
    [theorem] GlobalTheory.T.operatorOnFrame_and_classSummand_polynomial  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/OperatorOnFrameAndClassSummandPolynomialStatement.lean:7-9, dom=7)
    [theorem] GlobalTheory.T.latticeTupleReading_eq_of_realising_polynomial  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/LatticeTupleReadingEqOfRealisingPolynomialStatement.lean:9-11, dom=7)
    [theorem] GlobalTheory.T.kernelSite_modelStageWeights_eq_chainWeights  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/KernelSiteModelStageWeightsEqChainWeightsStatement.lean:9-11, dom=7)
    [theorem] GlobalTheory.T.det_rational_unitary_orthonormalChange_matrices  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/DetRationalUnitaryOrthonormalChangeMatricesStatement.lean:8-10, dom=7)
    [theorem] GlobalTheory.TwV.DelA.evC_crdB_actC  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/EvalBasisCoordsAgainstBlockAction.lean:67-108, dom=6)
    [theorem] GlobalTheory.T.unit_mul_sourceScalar_eq_nextLevelScalar  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/UnitMulSourceScalarEqNextLevelScalarStatement.lean:9-11, dom=5)
    [theorem] GlobalTheory.TwV.cT_mul_self_toStdCo_stdG  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/RationalIsometryOrthonormalMatrixUnitary.lean:41-63, dom=4)
    [theorem] GlobalTheory.TwV.DelA.blkC_atR_read  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/UnitaryBlockMatricesReadInPlaceField.lean:25-50, dom=3)
    [theorem] GlobalTheory.TwV.DelB.frames_invertible  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/SiteFramesAndChangedFramesInvertible.lean:21-29, dom=3)
    [theorem] GlobalTheory.TwV.DelA.wt_polDY_framePol  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/OperatorPolynomialCoeffsWeightExtendedByZero.lean:49-76, dom=3)
    [theorem] GlobalTheory.T.latticeTupleSuccLevel_point_isComponentPointInChart  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/LatticeTupleSuccLevelPointIsComponentPointInCharStatement.lean:9-11, dom=3)
    [theorem] GlobalTheory.T.kernelSite_valuesAtPoint_iff_realisesInStdCoords  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/KernelSiteValuesAtPointIffRealisesInStdCoordsStatement.lean:9-11, dom=3)
    [theorem] GlobalTheory.T.stepCharacter_det_rationalIsometry  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/StepCharacterDetRationalIsometryStatement.lean:8-10, dom=2)
    [theorem] GlobalTheory.T.rationalIsometry_orthonormal_matrix_unitary  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/RationalIsometryOrthonormalMatrixUnitaryStatement.lean:7-9, dom=2)
    [theorem] GlobalTheory.T.norm_derivation_generators_eq_one_at_site  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/NormDerivationGeneratorsEqOneAtSiteStatement.lean:8-10, dom=2)
    [theorem] GlobalTheory.TwV.DelA.size_first_last_rows  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/ModelPartitionSizeExtensionFirstLastRows.lean:15-44, dom=2)
    [theorem] GlobalTheory.T.exists_adelic_latticeTuple_decomposition  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/ExistsAdelicLatticeTupleDecompositionStatement.lean:7-9, dom=2)
    [theorem] GlobalTheory.TwV.DelA.ev1_eq_prod_det_pow_mul_valZ  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/EvalStdFramesEqDetPowerMulBlockValue.lean:24-39, dom=2)
    [theorem] GlobalTheory.T.evalModelPolynomialOnStdFrames_injective  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/EvalModelPolynomialOnStdFramesInjectiveStatement.lean:7-9, dom=2)
    [theorem] GlobalTheory.T.decomposition_unitary_mul_star_eq_one  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/DecompositionUnitaryMulStarEqOneStatement.lean:7-9, dom=2)
    [def] Formalism.L2.KerInert.SecondKernelHermitian.DelYEqH  (Formalism/LocalToGlobal/InertKernelTheory/SubBSplit.lean:123-130, dom=1)
    [def] Formalism.L2.KerInert.SecondKernelHermitian.MoveH  (Formalism/LocalToGlobal/InertKernelTheory/SubBSplit.lean:84-91, dom=1)
    [def] Formalism.L2.KerInert.SecondKernelHermitian.VOf  (Formalism/LocalToGlobal/InertKernelTheory/SubBSplit.lean:57-67, dom=1)
    [def] Formalism.L2.KerInert.SecondKernelHermitian.glInv  (Formalism/LocalToGlobal/InertKernelTheory/SubBSplit.lean:50-54, dom=1)
    [def] Formalism.L2.KerInert.SecondKernelHermitian.BOf  (Formalism/LocalToGlobal/InertKernelTheory/SubBSplit.lean:45-47, dom=1)
    [def] Formalism.L2.KerInert.SecondKernelHermitian.frGL  (Formalism/LocalToGlobal/InertKernelTheory/SubBSplit.lean:42-44, dom=1)
    [def] Formalism.L2.KerInert.SecondKernelHermitian.FrInv  (Formalism/LocalToGlobal/InertKernelTheory/SubBSplit.lean:37-39, dom=1)
    [def] Formalism.L2.KerInert.SecondKernelHermitian.trSub  (Formalism/LocalToGlobal/InertKernelTheory/SubBSplit.lean:16-18, dom=1)
    [def] Formalism.L2.KerInert.SecondKernelDifference.framePol  (Formalism/LocalToGlobal/InertKernelTheory/KernelDifferenceOfFrame.lean:66-70, dom=1)
    [def] Formalism.L2.KerInert.SecondKernelDifference.polDY  (Formalism/LocalToGlobal/InertKernelTheory/KernelDifferenceOfFrame.lean:60-65, dom=1)
```
- **Fix applied**: Repaired `L19` statement (`AllSites`), converted non-routine `\LeanRef` tags in `L19` to `\texttt{...}`, and restored `\begin{remark}[Ledger]\label{res:P7.S5.R19.L6.ledger}` directly after `L19` listing strictly the open `(Del_j)` subtree (~623 declarations; noting that `(Move)`, `(Away)`, `(Law)`, `(LawIn)`, and `(Xi)` are now genuinely closed).

### Blocker 4 — `res:P7.S5.R19` (and `res:P7.S5.R19.ledger`)
- **Severity**: `blocker`
- **Issue**: Pass 3 deleted the summary remark `res:P7.S5.R19.ledger` after Theorem `res:P7.S5.R19`, falsely implying Part `(a)` is completely closed on the page even though the three subsidiary Ledgers above (`L2.ledger`, `L5.ledger`, `L6.ledger`, ~1,647 declarations) remain open.
- **Fix applied**: Restored `\begin{remark}[Ledger]\label{res:P7.S5.R19.ledger}` directly after `res:P7.S5.R19`, recording that `(b)`, `(c)`, and `(R1)`–`(R2)` / `(Dict)`–`(Xi)` of `(a)` are complete on the page and naming strictly the three remaining subsidiary Ledgers.

### Major 1 — `res:P7.S5.R19.L17` Step 4 (false exponent identity, spurious `chi_fac`, inverted indices)
- **Severity**: `major`
- **Issue**: Step 4 asserted the false identity `N_{j+1}/2 - N_j/2 = floor((j+1)(t+1)/2) - floor(j(t+1)/2)` and dragged in `chi_fac`, whereas Lean `GlobalTheory.TwV.Xc.AwayId.scal_away` does NOT involve `chi_fac` at all (it concerns only `sc_0`, using `kernelLattice_detIdeal_character_eq_const_mul_det` to replace `chi(detId)` by `c_0 * chiI(dt)`). Moreover, the displayed scalar equation inverted the `1` and `2` indices (`len_v(j, L_1)` paired with `sc_0(Lambda_2, Lambda'_2)`), proving the inverse identity of `(Away)`.
- **Verbatim Lean evidence**:
```text
[theorem] GlobalTheory.TwV.Xc.AwayId.scal_away  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/KernelSiteScalarsAgreeAwayFromPlace.lean:66-160, dom=34)
    66| theorem scal_away : Sites (fun {D L hT Gi Gl Kc Dx cX ex u μ w hg Lv I H X} [Fact (D.what₂.places.resChar w).Prime] {std t J} S => S.Pair → ∀ v π, IsUnifAt J v π → ∀ j < D.R.m, ∀ a b : (sysS H X std).G.Kf, S.E.iK a = ((D.what₂.places.resChar w : ℕ) : ℂ_[D.what₂.places.resChar w]) ^ (-((sysS H X std).vm v (j + 1))) * TaylorLogMetric.lamC S.lam (S.muT (j + 1) π * chiI J π ^ (((j * ((sysS H X std).t + 1) / 2 : ℕ) : ℤ))) → S.E.iK b = ((D.what₂.places.resChar w : ℕ) : ℂ_[D.what₂.places.resChar w]) ^ ((sysS H X std).vm v (j + 1)) * TaylorLogMetric.lamC S.lam ((S.muT (j + 1) π)⁻¹ * chiI J π ^ (-((((j + 1) * ((sysS H X std).t + 1) / 2 : ℕ) : ℤ)))) → ∀ (La Lb : (sysS H X std).Lt j) (La' Lb' : (sysS H X std).Lt (j + 1)), SameAway (hT := hT) (H := H) (X := X) std v j La Lb → SameAway (hT := hT) (H := H) (X := X) std v (j + 1) La' Lb' → GlobalTheory.TwU.pPow (sysS H X std) j La La' * TaylorLogMetric.lamC S.lam (GlobalTheory.TwU.scal0 (sysS H X std) (J.fd std) t.χ S.muT j La La') * S.E.iK (a ^ len (sysS H X std) v j Lb.2 * b ^ len (sysS H X std) v (j + 1) Lb'.2) = GlobalTheory.TwU.pPow (sysS H X std) j Lb Lb' * TaylorLogMetric.lamC S.lam (GlobalTheory.TwU.scal0 (sysS H X std) (J.fd std) t.χ S.muT j Lb Lb') * S.E.iK (a ^ len (sysS H X std) v j La.2 * b ^ len (sysS H X std) v (j + 1) La'.2)) := by
    67|   intro D L hT Gi Gl Kc Dx cX ex u μ w hg Lv I H X _ std t J S hD hSpl hP v π hπ j hj a b ha hb La Lb La' Lb' hab hab'
    68|   have hR := GlobalTheory.TwV.DelB.sysS_ranks S
    69|   have hjle : j ≤ D.R.m := hj.le
    70|   have hj1 : j + 1 ≤ D.R.m := hj
    71|   have hjm : j < (sysS H X std).mm := hR.1 ▸ hj
    72|   have hPa := hP j hjm La La' hab.1 hab'.1
    73|   have hPb := hP j hjm Lb Lb' hab.2.1 hab'.2.1
    74|   obtain ⟨k, hkU, hkI, hkO, hk⟩ := GlobalTheory.T.det_latticeTuples_agreeing_away_from_place S hD hSpl v π hπ j hjle La Lb hab
    75|   obtain ⟨k', hkU', hkI', hkO', hk'⟩ := GlobalTheory.T.det_latticeTuples_agreeing_away_from_place S hD hSpl v π hπ (j + 1) hj1 La' Lb' hab'
    76|   obtain ⟨c0, hc0⟩ := GlobalTheory.T.kernelLattice_detIdeal_character_eq_const_mul_det S hD hSpl j hjle
    77|   obtain ⟨c0', hc0'⟩ := GlobalTheory.T.kernelLattice_detIdeal_character_eq_const_mul_det S hD hSpl (j + 1) hj1
    78|   obtain ⟨-, hsl⟩ := GlobalTheory.T.adelicPoints_agreeAway_of_latticeTuples_agreeAway S hD hSpl v j hjle La Lb hab
    79|   obtain ⟨-, hsl'⟩ := GlobalTheory.T.adelicPoints_agreeAway_of_latticeTuples_agreeAway S hD hSpl v (j + 1) hj1 La' Lb' hab'
    80|   obtain ⟨hχm, hχ1, -, hχN⟩ := GlobalTheory.T.charOnNormOneIdeles_mul_unramified_classValue S hD hSpl
    81|   have hbad := (GlobalTheory.T.level_badPrimes_coprime_residueChar S hD hSpl).2.2.2
    82|   have hdtb := (GlobalTheory.T.lattice_det_mem_U1_and_ordA_eq_neg_len S hD hSpl j hjle Lb hab.2.1).1
    83|   have hdtb' := (GlobalTheory.T.lattice_det_mem_U1_and_ordA_eq_neg_len S hD hSpl (j + 1) hj1 Lb' hab'.2.1).1
    84|   have law := S.law
    85|   have hmuk : ∀ κ ∈ U1 (sigD D), κ ∈ intU D.host.F D.host.E → OneOff ((A0 J).pl v).1 κ → S.muT (j + 1) κ = 1 := by
    86|     intro κ hκ hκI hκO
    87|     refine law.mu_unr j hj κ hκ hκI fun v' hv' => hκO v' fun h => hbad v' hv' ?_
    88|     rw [h]
    89|     exact ((A0 J).pl v).2
    90| 
    91|   have hmuF : ∀ x ∈ U1 (sigD D), ∀ (e : ℤ) (κ : (AfE D.host.F D.host.E)ˣ), κ ∈ U1 (sigD D) → S.muT (j + 1) κ = 1 →
    92|       S.muT (j + 1) (x * π ^ e * κ) = S.muT (j + 1) x * S.muT (j + 1) π ^ e := by
    93|     intro x hx e κ hκ h1
    94|     have hpe : π ^ e ∈ U1 (sigD D) := zpow_mem hπ.1 e
    95|     rw [(law.mu_mul j hj).2 _ (mul_mem hx hpe) _ hκ, h1, mul_one, (law.mu_mul j hj).2 _ hx _ hpe,
    96|       map_zpow_of (S.muT (j + 1)) (U1 (sigD D)) (law.mu_mul j hj).1 (law.mu_mul j hj).2 hπ.1 e]
    97|   have hchi1 : chiI J 1 = 1 := hχ1 1 (one_mem _) (one_mem _)
    98|   have hchF : ∀ x ∈ U1 (sigD D), ∀ (e : ℤ) (κ : (AfE D.host.F D.host.E)ˣ), κ ∈ U1 (sigD D) → κ ∈ intU D.host.F D.host.E →
    99|       chiI J (x * π ^ e * κ) = chiI J x * chiI J π ^ e := by
   100|     intro x hx e κ hκ hκI
   101|     have hpe : π ^ e ∈ U1 (sigD D) := zpow_mem hπ.1 e
   102|     rw [hχm _ (mul_mem hx hpe) _ hκ, hχ1 κ hκ hκI, mul_one, hχm _ hx _ hpe, map_zpow_of (chiI J) (U1 (sigD D)) hchi1 hχm hπ.1 e]
   103|   have hscal : GlobalTheory.TwU.scal0 (sysS H X std) (J.fd std) t.χ S.muT j La La' =
   104|       GlobalTheory.TwU.scal0 (sysS H X std) (J.fd std) t.χ S.muT j Lb Lb' *
   105|         (S.muT (j + 1) π ^ (len (sysS H X std) v (j + 1) Lb'.2 - len (sysS H X std) v (j + 1) La'.2) *
   106|           (S.muT (j + 1) π ^ (len (sysS H X std) v j Lb.2 - len (sysS H X std) v j La.2))⁻¹ *
   107|           (chiI J π ^ (len (sysS H X std) v j Lb.2 - len (sysS H X std) v j La.2)) ^ (-(((j * ((sysS H X std).t + 1) / 2 : ℕ) : ℤ))) *
   108|           (chiI J π ^ (len (sysS H X std) v (j + 1) Lb'.2 - len (sysS H X std) v (j + 1) La'.2)) ^ ((((j + 1) * ((sysS H X std).t + 1) / 2 : ℕ) : ℤ))) := by
   109|     unfold GlobalTheory.TwU.scal0
   110|     rw [hc0 La hab.1 hPa.1.2.2.1, hc0 Lb hab.2.1 hPb.1.2.2.1, hc0' La' hab'.1 hPa.1.2.2.2, hc0' Lb' hab'.2.1 hPb.1.2.2.2, hk, hk',
        ... (50 more lines; use --max)
```
- **Fix applied**: Rewrote `L17` Step 4 to follow `TwV.Xc.AwayId.scal_away` verbatim (via `GlobalTheory.T.kernelLattice_detIdeal_character_eq_const_mul_det`), correcting both the mathematical mechanism and the sign/index pairing.

### Major 2 — `res:P7.S5.R19.L18` Step 3 (sign error in `(Away)` scalar factor)
- **Severity**: `major`
- **Issue**: Mirroring Major 1, Step 3 multiplied the analytic relation by `iota_E(z_1^{+len_v(j, Lambda_0)} z_2^{+len_v(j+1, Lambda'_0)})` and applied `(Away)` with positive exponents instead of negative exponents `-len_v(j, Lambda_0)` and `-len_v(j+1, Lambda'_0)` (compare `scal_away` above: `p^{ex} * lambda(sc_0) * iota_E(z_1^{-len_v(j, L)} z_2^{-len_v(j+1, L')})`).
- **Fix applied**: Corrected the exponents to `-len_v(j, Lambda_0)`, `-len_v(j+1, Lambda'_0)` (and `-len_v(j, Lambda_i)`, `-len_v(j+1, Lambda'_i)`) in `L18` Step 3.

### Major 3 — `res:P7.S5.R19.L16` Step 3 (garbled scalar-cancellation formula and undefined symbol)
- **Severity**: `major`
- **Issue**: Step 3 wrote a garbled cancellation invoking an undefined symbol `s^sharp_j(tau)` and `N_{Q_v/Q_p}(det gamma_v)^{...}`, whereas Lean `TwV.Xc.moveBy_scal` uses `ChiMove.chi_detId_smulLat` (which pulls out `(prod_tau sigma_tau(det gamma_0))^{-1}` from `chi(detId)`) together with `eigenvalue_arithmeticElement_at_site`.
- **Verbatim Lean evidence**:
```text
[theorem] GlobalTheory.ChiMove.chi_detId_smulLat  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/CharDeterminantIdealUnitarySmulSelfDual.lean:9-16, dom=1)
     9| theorem chi_detId_smulLat : ∀ (D : D7) (χ : TaylorLogMetric.IdE D → ℂ), TaylorLogMetric.IsChi D χ → ∀ {N : ℕ} (M : SDLat D.host.E N) (e : Matrix (Fin N) (Fin N) D.host.E), e * star e = 1 → χ (TaylorLogMetric.detId D (StandardLatticesGL3.stdL D N) (SDLat.smulLat e M.1)) = (∏ τ, TaylorLogMetric.embT D τ e.det)⁻¹ * χ (TaylorLogMetric.detId D (StandardLatticesGL3.stdL D N) M.1)
        (declaration spans 7 lines)
```
```text
[theorem] GlobalTheory.T.eigenvalue_arithmeticElement_at_site  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/EigenvalueArithmeticElementAtSiteStatement.lean:7-9, dom=7)
     7| theorem _root_.GlobalTheory.T.eigenvalue_arithmeticElement_at_site : Sites (fun {D L hT Gi Gl Kc Dx cX ex u μ w hg Lv I H X} [Fact (D.what₂.places.resChar w).Prime] {std t J} S => S.Pos → ∀ j (hj : j < D.R.m) (c : (sysS H X std).Lv.comp j) (La : ((sysS H X std).Pj j).Tup) (γ : ((sysS H X std).Lv.lev j c).Γ) (g : GL (Fin (D.R.N j)) D.host.E) (κ : ((J.St j hj.le).K (J.chart std j hj.le (c, La))).lev.U) (hr : ((sysS H X std).Pj j).m + 1 = D.R.N j), ((sysS H X std).Pj j).IsLatTup La → MoveBy std J j hj.le c La γ g κ → FillAt (hT
        (declaration spans 2 lines)
```
```text
[theorem] GlobalTheory.TwV.Xc.moveBy_scal  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/LatticeTupleMoveScalarPowerOfP.lean:55-116, dom=13)
    55| theorem GlobalTheory.TwV.Xc.moveBy_scal : Sites (fun {D L hT Gi Gl Kc Dx cX ex u μ w hg Lv I H X} [Fact (D.what₂.places.resChar w).Prime] {std t J} S => S.Pos → S.Pair → ∀ j (hj : j < D.R.m) (c : (sysS H X std).Lv.comp j) (La : ((sysS H X std).Pj j).Tup) (γ : ((sysS H X std).Lv.lev j c).Γ) (g : GL (Fin (D.R.N j)) D.host.E) (κ : ((J.St j hj.le).K (J.chart std j hj.le (c, La))).lev.U) (hr : ((sysS H X std).Pj j).m + 1 = D.R.N j), ((sysS H X std).Pj j).IsLatTup La → MoveBy std J j hj.le c La γ g κ → ∀ La' : (sysS H X std).Lt (j + 1), ((sysS H X std).Pj (j + 1)).IsLatTup La'.2 → letI := wittFractionAlgebraCp (D.what₂.places.resChar w); letI := algKfC S.E.toCEmb; GlobalTheory.TwU.pPow (sysS H X std) j (c, (((sysS H X std).Lv.lev j c).smul γ La)) La' * TaylorLogMetric.lamC S.lam (GlobalTheory.TwU.scal0 (sysS H X std) (J.fd std) t.χ S.muT j (c, (((sysS H X std).Lv.lev j c).smul γ La)) La' * (Base.chiFac t.χ _ _ ((J.fd std).kerN j (c, (((sysS H X std).Lv.lev j c).smul γ La))) ((J.fd std).kerN (j + 1) La'))⁻¹ * (S.muT (j + 1) (Matrix.GeneralLinearGroup.det κ.1) * (((((J.St j hj.le).K (J.chart std j hj.le (c, La))).lev.chi κ : ℂˣ) : ℂ))⁻¹)) = (kapG (sysS H X std) ℂ_[D.what₂.places.resChar w] j c γ)⁻¹ * (GlobalTheory.TwU.pPow (sysS H X std) j (c, La) La' * TaylorLogMetric.lamC S.lam (GlobalTheory.TwU.scal0 (sysS H X std) (J.fd std) t.χ S.muT j (c, La) La' * (Base.chiFac t.χ _ _ ((J.fd std).kerN j (c, La)) ((J.fd std).kerN (j + 1) La'))⁻¹))) := by
    56|   intro D L hT Gi Gl Kc Dx cX ex u μ w hg Lv I H X _ std t J S hD hSp hPos hPair j hj c La γ g κ hr hLa hMove La' hLa'
    57|   have hγL : ((sysS H X std).Pj j).IsLatTup (((sysS H X std).Lv.lev j c).smul γ La) :=
    58|     (Formalism.MainNotions.FormalGroupSystem.Pf.latTup_smul _ _ γ La).2 hLa
    59|   have hjm : j < (sysS H X std).mm := by rw [(GlobalTheory.TwV.DelB.sysS_ranks S).1]; exact hj
    60|   obtain ⟨hA1, -, -, -, hs1, hf1, -, -⟩ := hPair j hjm (c, La) La' hLa hLa'
    61|   have hker := GlobalTheory.T.kernelLattice_movedLatticeTuple S hD hSp j hj c La γ g κ hr hLa hMove
    62|   obtain ⟨hMgA, hkap⟩ := GlobalTheory.T.eigenvalue_arithmeticElement_at_site S hD hSp hPos j hj c La γ g κ hr hLa hMove (GlobalTheory.T.systemWeights_eq_shifted_character_exponents S hD hSp j hj La'.1)
    63|   obtain ⟨hgU, hpt, -, r, hr_eq, -⟩ := hMove
    64|   have hE := (GlobalTheory.TwV.Xc.eMat_unitary_det D.host.E (D.sp.cm.sig : D.host.E →+* D.host.E) (fun x => rfl) _ _ hr
    65|     (gramN D j hj.le) (J.A.crd j hj.le) (J.pins.crd_orth j hj.le)).2 g hgU
    66|   have hchi := GlobalTheory.ChiMove.chi_detId_smulLat D t.χ t.χ_ok ⟨_, hA1.2.2.1⟩ _ hE.1
    67|   rw [hE.2] at hchi
    68|   have hD1 := (hD j hj.le (c, La) hLa).2.2.2
    69|   have hD2 := (hD j hj.le (c, ((sysS H X std).Lv.lev j c).smul γ La) hγL).2.2.2
    70|   have hUL : (J.fd std).dt j (c, La) ∈ U1 (sigD D) := hD1 ▸ det_unitary_adelic_point_gram_step_norm_one D j hj.le _
    71|   have hUk : Matrix.GeneralLinearGroup.det κ.1 ∈ U1 (sigD D) :=
    72|     det_unitary_adelic_point_gram_step_norm_one D j hj.le ⟨κ.1, ((((J.St j hj.le).K _).lev.U_eq κ.1).1 κ.2).1⟩
    73|   have hUγ : (J.fd std).dt j (c, ((sysS H X std).Lv.lev j c).smul γ La) ∈ U1 (sigD D) :=
    74|     hD2 ▸ det_unitary_adelic_point_gram_step_norm_one D j hj.le _
    75|   have hUg : Matrix.GeneralLinearGroup.det (GlobalTheory.TwU.ratA D.host.F g) ∈ U1 (sigD D) := by
    76|     have e : Matrix.GeneralLinearGroup.det (GlobalTheory.TwU.ratA D.host.F g) =
    77|         (J.fd std).dt j (c, ((sysS H X std).Lv.lev j c).smul γ La) * (Matrix.GeneralLinearGroup.det κ.1)⁻¹ *
    78|           ((J.fd std).dt j (c, La))⁻¹ := by
    79|       rw [hD2, hD1, hpt, map_mul, map_mul, mul_inv_cancel_right, mul_inv_cancel_right]
    80|     rw [e]
    81|     exact mul_mem (mul_mem hUγ (inv_mem hUk)) (inv_mem hUL)
    82| 
    83|   have hmm := S.law.mu_mul j hj
    84|   have hMdt : S.muT (j + 1) ((J.fd std).dt j (c, (((sysS H X std).Lv.lev j c).smul γ La))) = S.muT (j + 1) (Matrix.GeneralLinearGroup.det (GlobalTheory.TwU.ratA D.host.F g)) *
    85|       S.muT (j + 1) ((J.fd std).dt j (c, La)) * S.muT (j + 1) (Matrix.GeneralLinearGroup.det κ.1) := by
    86|     rw [hD2, hpt, map_mul, map_mul, ← hD1, hmm.2 _ (mul_mem hUg hUL) _ hUk, hmm.2 _ hUg _ hUL]
    87|   have hMg := S.law.mu_ne hj hUg
    88|   have hMk := S.law.mu_ne hj hUk
    89|   have hχ : ((((J.St j hj.le).K (J.chart std j hj.le (c, La))).lev.chi κ : ℂˣ) : ℂ) ≠ 0 := Units.ne_zero _
    90|   have hP : (∏ τ : D.what₂.Tau, TaylorLogMetric.embT D τ g.1.det) ≠ 0 := Finset.prod_ne_zero_iff.2 fun τ _ => (map_ne_zero _).2 (Units.ne_zero (Matrix.GeneralLinearGroup.det g))
    91|   have hcore : GlobalTheory.TwU.scal0 (sysS H X std) (J.fd std) t.χ S.muT j (c, (((sysS H X std).Lv.lev j c).smul γ La)) La' * (Base.chiFac t.χ _ _ ((J.fd std).kerN j (c, (((sysS H X std).Lv.lev j c).smul γ La))) ((J.fd std).kerN (j + 1) La'))⁻¹ * (S.muT (j + 1) (Matrix.GeneralLinearGroup.det κ.1) * (((((J.St j hj.le).K (J.chart std j hj.le (c, La))).lev.chi κ : ℂˣ) : ℂ))⁻¹) * (((((J.St j hj.le).K (J.chart std j hj.le (c, La))).lev.chi κ : ℂˣ) : ℂ) * S.muT (j + 1) (Matrix.GeneralLinearGroup.det (GlobalTheory.TwU.ratA D.host.F g)) * (∏ τ : D.what₂.Tau, TaylorLogMetric.embT D τ g.1.det) ^ (-(((j * ((sysS H X std).t + 1) / 2 : ℕ) : ℤ) + (((((sysS H X std).Pj (j + 1)).m + 1) / 2 : ℕ) : ℤ)))) =
    92|       GlobalTheory.TwU.scal0 (sysS H X std) (J.fd std) t.χ S.muT j (c, La) La' * (Base.chiFac t.χ _ _ ((J.fd std).kerN j (c, La)) ((J.fd std).kerN (j + 1) La'))⁻¹ := by
    93|     simp only [GlobalTheory.TwU.scal0, Base.chiFac]
    94|     rw [hker, hchi, hMdt]
    95|     exact scal_core _ _ _ _ hMg hMk hχ hP
    96|   have hbQ : (((((J.St j hj.le).K (J.chart std j hj.le (c, La))).lev.chi κ : ℂˣ) : ℂ) * S.muT (j + 1) (Matrix.GeneralLinearGroup.det (GlobalTheory.TwU.ratA D.host.F g)) * (∏ τ : D.what₂.Tau, TaylorLogMetric.embT D τ g.1.det) ^ (-(((j * ((sysS H X std).t + 1) / 2 : ℕ) : ℤ) + (((((sysS H X std).Pj (j + 1)).m + 1) / 2 : ℕ) : ℤ)))) ∈ TaylorLogMetric.Qbar :=
    97|     mul_mem (mul_mem (hr_eq ▸ embLL_mem' D r) hMgA) (zpow_mem (prod_mem fun τ _ => embT_mem' D τ _) _)
    98|   have hb0 : (((((J.St j hj.le).K (J.chart std j hj.le (c, La))).lev.chi κ : ℂˣ) : ℂ) * S.muT (j + 1) (Matrix.GeneralLinearGroup.det (GlobalTheory.TwU.ratA D.host.F g)) * (∏ τ : D.what₂.Tau, TaylorLogMetric.embT D τ g.1.det) ^ (-(((j * ((sysS H X std).t + 1) / 2 : ℕ) : ℤ) + (((((sysS H X std).Pj (j + 1)).m + 1) / 2 : ℕ) : ℤ)))) ≠ 0 := mul_ne_zero (mul_ne_zero hχ hMg) (zpow_ne_zero _ hP)
    99|   have hALQ : GlobalTheory.TwU.scal0 (sysS H X std) (J.fd std) t.χ S.muT j (c, La) La' * (Base.chiFac t.χ _ _ ((J.fd std).kerN j (c, La)) ((J.fd std).kerN (j + 1) La'))⁻¹ ∈ TaylorLogMetric.Qbar := mul_mem hs1 (inv_mem hf1)
        ... (16 more lines; use --max)
```
- **Fix applied**: Rewrote `L16` Step 3 faithfully following `ChiMove.chi_detId_smulLat`, `eigenvalue_arithmeticElement_at_site`, and `TwV.Xc.moveBy_scal`.

### Major 4 — `res:P7.S5.R19.L26` Step 2 (misstated Hermitian form on `La_T(L, L')`)
- **Severity**: `major`
- **Issue**: Step 2 misstated the Hermitian form on `La_T(L, L')` as `Tr_{E/Q} Tr(X^* Y)` scaled by `sqrt(d)/2`. In Lean, `TaylorLogMetric.Hf` is `area(Lambda_T)^{-1} * sum z * conj(w)`, which on `La_T(L, L')` evaluates by `IntegralLatticeDensity.TI.hYY_eq` to `area(Lambda_T)^{-1} * w_1 * conj(w_2) * phi_0(Tr_{E/K_d}(Tr(A B^*)))` (with `sqrt(d)/2` entering only in the pairing constant `al`).
- **Verbatim Lean evidence**:
```text
[def] Formalism.MainNotions.TaylorLogMetric.Hf  (Formalism/SharpRestriction/GlobalSchurBounds/GeneralLinearActions/IsDiscriminantTwelfthRootOfIdealLattice.lean:78-80, dom=1)
    78| def Hf (D : D7) (T : Tor D) {N N' : ℕ} (z w : VC D N N') : ℂ :=
    79|   (∑ τ, ∑ i, ∑ j, z τ i j * (starRingEnd ℂ) (w τ i j)) / (area T.abelian₂ : ℂ)
```
```text
[theorem] Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.TI.hYY_eq  (Formalism/LocalToGlobal/GlobalTheory/GL3/PHfInt.lean:33-35, dom=1)
    33| theorem hYY_eq {N N' : ℕ} (A B : Matrix (Fin N') (Fin N) D.host.E) :
    34|     hYY D A B = Algebra.trace D.host.K D.host.E (sE D A B) := rfl
```
- **Fix applied**: Corrected the Hermitian form formula in `L26` Step 2 to match `TaylorLogMetric.Hf` and `IntegralLatticeDensity.TI.hYY_eq`.

### Major 5 — `res:P7.S5.R19.L20` Step 2(ii) (inaccurate action of `sigma` on `rho_v(bar b_i)`)
- **Severity**: `major`
- **Issue**: Step 2(ii) claimed that `sigma` conjugates `rho_v(bar b_i)` to `rho_v(b_i)`. In Lean (`RepFrame.sigma_LBc`), `sigma` shifts the position index `s |-> s+1` while keeping `rho_v(bar b_i)` unchanged, and `(Pos)` supplies the complex conjugation at odd positions.
- **Verbatim Lean evidence**:
```text
[theorem] Formalism.L2.KerInert.RepFrame.sigma_LBc  (Formalism/LocalToGlobal/InertKernelTheory/InertCoprimeLemmas/RepFrame.lean:701-710, dom=1)
   701| theorem sigma_LBc (v : X.Pl) (k : PIx X (j := j) v) (i : Fin r) :
   702|     σ (LBc X D b ρ twK v k i) = LB X D b ρ twK v (rotP X v k) i := by
   703|   simp only [LBc, LB, rotP, Equiv.prodCongr_apply, Equiv.coe_refl, Prod.map, id, hσtw]
   704|   congr 2
   705|   by_cases hs : IsOddPos k.1
   706|   · have h2 : ¬ IsOddPos (finRotate _ k.1) := by rw [odd_finRotate (hev v)]; exact not_not.2 hs
   707|     rw [if_pos hs, if_neg h2, hconj]
   708|   · have h2 : IsOddPos (finRotate _ k.1) := (odd_finRotate (hev v) _).2 hs
   709|     rw [if_neg hs, if_pos h2]
```
- **Fix applied**: Corrected `L20` Step 2(ii) to match `RepFrame.sigma_LBc` and `(Pos)`.

### Minor 1 — `res:P7.S5.R19.L25` Step 3 (terminology: covolume vs relative index)
- **Severity**: `minor`
- **Issue**: Referred to `relIndex_matrixHomLattice_ratio_eq_residue_pow` as "lattice covolume" rather than the `W_v`-lattice volume (relative index `[M' : M' cap M] / [M : M' cap M]`).
- **Verbatim Lean evidence**:
```text
[theorem] GlobalTheory.T.relIndex_matrixHomLattice_ratio_eq_residue_pow  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/RelIndexMatrixHomLatticeRatioEqResiduePowStatement.lean:11-13, dom=28)
    11| theorem _root_.GlobalTheory.T.relIndex_matrixHomLattice_ratio_eq_residue_pow : ∀ {W Qq : Type} [CommRing W] [IsDomain W] [IsDiscreteValuationRing W] [Field Qq] [Algebra W Qq] [IsFractionRing W Qq] (p n' : ℕ) (hp : Irreducible (p : W)) (hcard : Nat.card (W ⧸ Ideal.span {(p : W)}) = p ^ n') {k k' : ℕ} (a₀ a₁ : Matrix (Fin k) (Fin k) Qq) (b₀ b₁ : Matrix (Fin k') (Fin k') Qq) (ha₀ : IsUnit a₀.det) (ha₁ : IsUnit a₁.det) (hb₀ : IsUnit b₀.det) (hb₁ : IsUnit b₁.det), (((homLat W (colSpan W a₀) (colSpan W b₀)).toAddSubgroup.relIndex (homLat W (colSpan W a₁) (colSpan W b₁)).toAddSubgroup : ℕ) : ℝ) / (((homLat W (colSpan W a₁) (colSpan W b₁)).toAddSubgroup.relIndex (homLat W (colSpan W a₀) (colSpan W b₀)).toAddSubgroup : ℕ) : ℝ) = (p : ℝ) ^ ((n' : ℤ) * ((k : ℤ) * (ordP W p b₀.det - ordP W p b₁.det) - (k' : ℤ) * (ordP W p a₀.det - ordP W p a₁.det)))
        (declaration spans 2 lines)
```
- **Fix applied**: Replaced "lattice covolume" with "$W_v$-lattice volume (relative index)" in `L25` Step 3.

### Minor 2 — `res:P7.S5.R19.L28`, `L20`, `L22` (`\LeanRef` on large assembly theorems)
- **Severity**: `minor`
- **Issue**: Although the mathematical proofs of `L28`, `L20`, and `L22` are genuinely written out on the page, `\LeanRef` was placed on large (`dom >= 70`) assembly declarations (`beWInert_of`, `be_props_at`, `beta_property_of_weight`, `frameHypLt_of_lat`, `first_kernel_small_of_frame_twist`, `xMid_of`, `lattice_shape_middle_holds`, `admissible_general_lattice_tuple`, `pending_tuple_admissible`).
- **Fix applied**: Changed those assembly pointers to `\texttt{...}`, retaining `\LeanRef` strictly on genuine routine leaves and proved sub-lemmas.

## LEDGER REMARKS

Four `[Ledger]` remarks remain in `P7_S5_e.tex` (reduced from `6` before Pass 3; `res:P7.S5.R19.L13.ledger` and `res:P7.S5.R19.L11.ledger` are genuinely closed and deleted):

1. `res:P7.S5.R19.L2.ledger` (directly after `res:P7.S5.R19.L13`): Steps 3 and 4 of `L13`~(a) are proved in full on the page, but five chart and site constructors in `L13`~(a) Steps 1–2 and `L13`~(b) Steps 1–3 remain open (`GlobalTheory.TwU.AtTrue.goodCharts_all` 34, `GlobalTheory.Mem.Col2.AdT.adTie_true` 69, `GlobalTheory.HP.cmpJHyp_inTw_site` 170, `GlobalTheory.Port.oneHyp_lev0At` 25, `GlobalTheory.FormsSharpTie.formsSharpAt_of_pins` 22; ~324 declarations under `jIn_nonempty_true` and `jointsAt_of_jIn`).
2. `res:P7.S5.R19.L5.ledger` (directly after `res:P7.S5.R19.L14`): the ten multi-regime adelic character-law, dependence, level-equivariance, and integrality theorems under `GlobalTheory.TwV.adLawAt_xiAd` (~700 declarations) remain open.
3. `res:P7.S5.R19.L6.ledger` (directly after `res:P7.S5.R19.L19`): `(Dict)`, `(Pair)`, `(Pos)`, `(Scal)`, `(Move)`, `(Away)`, `(K1)`, `(Law)`, `(LawIn)`, and `(Xi)` are now proved in full on the page; only the kernel difference identity `(Del_j)` in `L19` (`GlobalTheory.TwV.DelA.tieDel_all_steps`, ~623 declarations) remains open.
4. `res:P7.S5.R19.ledger` (directly after `res:P7.S5.R19`): Parts `(b)` and `(c)` (including all 13 admissibility clauses of `L11` and the lower-bound chain of `L23, L24, L12`) are proved in full; Part `(a)` remains open strictly at the three subsidiary Ledgers `res:P7.S5.R19.L2.ledger`, `res:P7.S5.R19.L5.ledger`, and `res:P7.S5.R19.L6.ledger`.

## CHANGED OR ADDED RESULTS

- `res:P7.S5.R19.D2`
- `res:P7.S5.R19.L13`
- `res:P7.S5.R19.L14`
- `res:P7.S5.R19.L16`
- `res:P7.S5.R19.L17`
- `res:P7.S5.R19.L25`
- `res:P7.S5.R19.L26`
- `res:P7.S5.R19.L27`
- `res:P7.S5.R19.L18`
- `res:P7.S5.R19.L19`
- `res:P7.S5.R19.L28`
- `res:P7.S5.R19.L29`
- `res:P7.S5.R19.L21`
- `res:P7.S5.R19.L22`

## CHANGED BY THE REFEREE

res:P7.S5.R19.D2
res:P7.S5.R19.L13
res:P7.S5.R19.L14
res:P7.S5.R19.L16
res:P7.S5.R19.L17
res:P7.S5.R19.L18
res:P7.S5.R19.L19
res:P7.S5.R19.L21
res:P7.S5.R19.L22

## REQUESTS TO OTHER FILES

- `E:/Riemann Hypothesis/paper/tex/sections/P14_S2_c.tex` (line 162): references `res:P7.S5.R19.L2.ledger`, which has now been restored as a `[Ledger]` remark directly after `res:P7.S5.R19.L13`; no broken reference, though a future pass may note that Steps 3–4 (`readsAt`/`eqTarget`) of `L13`~(a) are now closed while the five chart/site constructors remain open in `res:P7.S5.R19.L2.ledger`.
- `E:/Riemann Hypothesis/paper/tex/sections/P14_S4_f.tex` (`res:P14.S4.R14f.L1.ledger`): optional future note that step rationality `(R1)`–`(R2)` (`readsAt`/`eqTarget`) is now proved on the page in `res:P7.S5.R19.L13`~(a) Step 4.
