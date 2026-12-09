# Statement audit, batch P14_e

Files audited: `E:/Riemann Hypothesis/paper/tex/sections/P14_S2_b.tex` (17 results), `P14_S2_c.tex` (9), `P14_S2_e.tex` (9). Total 35 numbered results (`\label{res:...}` on a theorem, proposition, lemma or definition).

Source of truth: `E:/Riemann Hypothesis/lean-archive/lean/src` (read-only), through `rhq.py sig/src/sql` and `rhx.py find`.

Totals: EXACT 30 (7 of them printed in a stronger form which the printed proof, or a listed second root, covers), DEVIATION 3, WRONG 2, NOT CHECKED 0 results (but see section 4 for the records that were compared by name only). Statements whose printed text was changed: 5 (`P14.S2.R05g.L1`, `P14.S2.R05h.L1`, `P14.S2.R01.L2`, `P14.S2.R14.L3`, `P14.S2.R14.L5`). Two results need proof repair (`P14.S2.R05g.L1`, `P14.S2.R01.L2`; a remark "Ledger" was written directly after each proof). Two convention paragraphs were clarified (level-3 datum in `P14_S2_c.tex`; base datum in `P14_S2_e.tex`).

All three files were edited and recompile: `P14_S2_b_audit` 21 pages, `P14_S2_c_audit` 18 pages, `P14_S2_e_audit` 16 pages; each with 0 undefined control sequences and 0 multiply defined labels (undefined references to other files only). Backups of the three files as found: `E:/Riemann Hypothesis/paper/tex/build/scratch_audit_P14_e/*.orig.tex`.

## 1. Table

### P14_S2_b

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S2.R05g.L1 | `GlobalTheory.Per.Components.components_finrank` | DEVIATION | printed with the hypothesis "L splits K"; the first root has no splitting hypothesis (it reduces to the split case by base change of the coefficients) and also contains the unconditional bound `finrank D_tau <= finrank V` and a crystalline clause. The printed lemma is the statement of the second root `LetterDim.component_eq` (hypothesis `hc : Nat.card (K ->a L) = finrank Qp K`) plus `cj_count` | hypothesis "which splits K" removed; clause `dim D_tau <= dim V` added; remark "Ledger" after the proof (the printed proof covers the split case only); **needs proof repair** |
| P14.S2.R05g.L2 | `cj_embedding` | EXACT | (1) = `cj_embedding` (`w ∈ placesOver E l`, `IsPlaceOver A w`, `x ∈ w ↔ ‖τ x‖ < 1`); (2) = `cj_bridge` with the fields of `LocBridge` (`j_E`, `j_dense`, `e`, `e_cont`, `e_symm_cont`, `e_comm`, `LL_split`); (3) = `cj_model`. The uniqueness of `e` in (2) is extra and true | none |
| P14.S2.R05g | `GlobalTheory.ArchFromLit.archimedean_local_langlands_compatibility_alt` | EXACT (stronger) | Lean: (N1) → (N2) → ∀ hL, `ArchimedeanComparison' hL` = `PhtCmp ∧ LpCmpAlt ∧ CgCmpAlt`. Printed (a) = `PhtCmp` = `UpperTheory.Prune.card_jumps` (closed theorem, same quantifiers: D, T, Wd, l, ι, a, r continuous, τ, w, `hτ`, `IsdRW`); (b), (c) = non-emptiness of the field-less structures `LPTiedPlaceholder`, `NTiedGPlaceholder`. The de Rham comparison quoted from `WDSide.loc` was compared line by line | none |
| P14.S2.R05h.D | `...CMTypeEmbeddings.GoodRowCuspParam` | EXACT | `GoodRowCuspParam` and `IsCuspParam` read in full (six clauses) | none |
| P14.S2.R05h.L1 | `GlobalTheory.T.liftAll_of_parIn_of_mtInput` | DEVIATION (letters) | content agrees with `OverRows`, `LiftAt` (six fields), `RowLoc`, `eventually_sizes_congruences_hostFacts_columnChoices`, `cuspParam_of_definite_liftAll`. But the letter `w` denoted both the column datum and a split place of E inside the statement, and `η_T^{-1}` (Lean `naut.etaTinv`, a rank-one parameter of the automorphic record) carried the letter of the twist data `T` of the same statement. (iii) is printed under the common preamble; Lean needs neither (T), nor pinned columns, nor row data, and has it for all twist data `T` (printed form weaker, true) | split places renamed `w'` in (i) and (ii); one parenthesis saying what `η_T^{-1}` is |
| P14.S2.R05h | `GlobalTheory.MtInMain.prN_sMt_alt_alt` | EXACT (stronger) | (a): Lean root is (T) → `SMt`; printed unconditionally, which is the closed theorem `GlobalTheory.MtId.sMt` (listed). (b) = `conjDualParam_stable_of_prime_not_dividing_level_alt` : (T) → SMt → ∀ hL, `ParameterStatement hL`. "At every state" = `AllSt` = `StepW Start ...` (KPx, Forced, Start = Pinned ∧ Supp ∧ Coh), checked | none |
| P14.S2.R05i.L0 | `...PointStatements.eventuallyOfBuilt_and` | EXACT | (1) = `eventuallyOfBuilt_and`, (2) = `eventuallyOfBuilt_mono_withLoc`; "forced" = `ForcedByAutomorphicSemisimpleData` (`∃ big, ∀ L, BuiltAlt ... → P (withLoc L)`) | none |
| P14.S2.R05i.L1 | `GlobalTheory.T.eventually_nonempty_inputs_of_level_c` | EXACT (stronger in (2)) | (1) = first root ((T), (X)); (2): Lean `locComp_of_isRc_classMapD_cenLoc` has the conclusion `hypO D' → JumpsCard` and the hypothesis `HtCard`; printed without both; the Lean proof discards `hypO` (`fun L hB _`) and `jumpsCard_of_built_alt` uses only `PhtOn ... True` of the level, so the stronger form is what the proof gives. (3) `EigSpan`, (4) `adm8 ∧ LamUsed` (`adm8 = Rows.IsotInternal`), (5) `aux_residual_aux42_prvZ_of_inputs`. Jump count = `JumpsCard` with `InducesW` | none |
| P14.S2.R05i | `...Up.ptSt_of_inputs_geometric_compat` | EXACT | (T) → (X) → ∀ hL, `PointStatement hL`; the three conjuncts of `PointStatement` are (i), (ii), (iii) | none |
| P14.S2.R05j.L1 | `...CMTypeEmbeddings.IsCuspParam` (definition) | EXACT | paper-level lemma; immediate from `IsCuspParam` (the row side enters only through `S.locR σ w` at split places); Lean counterpart `good_cusp_param_of_definite_heq_locR` | none |
| P14.S2.R05j | `...Up.cuspParameter_at_member_alt` | EXACT | (T) → ∀ hL, `MemberAtLayerPoint hL (...)`; `MemberAtLayerPoint` = `EvLgG (KPx → ∀ w Z Wt p0 t nch n xd c, Nonempty defaultExtension → Nonempty (RXs t) → ColPin w → ...)`, no forcedness: as printed | none |
| P14.S2.R00a | `GlobalTheory.T.hyps_e_third_layer_ser_n_of_geometric_galois` | EXACT | `NonEndoscopicHypothesesAlt` (5 fields) → (X) → (E) ∧ (T) ∧ (S) ∧ ∃ hL, `LocalLanglandsHypothesis hL` (6 fields). The statement of `P14.S2.R05` itself (file `P14_S2_a.tex`) was not re-audited here | none |
| P14.S2.R01.D | `GlobalTheory.Mem.Fld.IsRayField` | EXACT | read in full: `IsRayField`, `RayPair`, `IsRayFieldIn`, `RayField`, `PrincipalIdealSt` (`IsTotallyComplex K`, modulus `⊤`), `CMCurveGoodOutsidePrimeSt` (`p % 4 = 3`, `3 < p`, `HasMinimalDiscriminant A (-p^3)`), `IsGoodCMCurve`, `IsIntegersLattice`, `HasGoodReductionOutside`, `FieldDat`, `modulus = g0*g1*pde*pde'`, `ClassBasis`, `discField`/`torsionField`/`hilbertField`, `kPsiField`/`typeNorm`, `rootsField`, `charField`/`valueSet`/`valTw` (`χ.val v * Nv^(-s)`, s = 1/2 for η), `listField`, `KsExact` | none |
| P14.S2.R01.L1 | `GlobalTheory.Mem.Fld.nonempty_fieldDat` | EXACT | `RayField → CMCurveGoodOutsidePrimeSt → ∀ P, Nonempty (FieldDat P)` | none |
| P14.S2.R01.L2 | `GlobalTheory.Mem.KsBase.exists_base_listField` | DEVIATION | first root: `listField δ f ≤ δ.Om ∧ ∃ B, B.toPre = P ∧ B.KsC = listField δ f`. Printed: neither clause, but the five hypotheses of the second root `exists_base_of_contents` verified for `F = Λ(δ,f)` (a neighbouring statement, true, proved). Also the letter σ was used for the automorphisms `σ_τ` of E and for the embeddings `σ : F → C` in item (4) | items (5) (base with `K_s^C = F`, by L3 (1); one line added to the proof) and (6) (`F ⊆ Ω_δ`, with `Ω_δ` = Lean `FieldDat.Om` unfolded) added; embedding renamed `ς` in the statement and in the proofs of L2 (4) and L3 (1); remark "Ledger" after the proof; **needs proof repair** for (6) |
| P14.S2.R01.L3 | `GlobalTheory.Mem.KsBase.exists_base_of_contents` | EXACT | (1) = first root (hypotheses `hEF, hr, hp, hp', hh, hc, hk` = (2), (3), (4) of L2, `hk` for `1 ≤ j ≤ m`, `𝔞 ≠ ⊥`, `β ≠ 0`); (2) = `BaseEnl.exists_enl` (`Enl` read); (3) = `Inh.exists_fixed` | none |
| P14.S2.R01 | `GlobalTheory.Mem.KsExactCond.ksCond_exact` | EXACT (stronger) | `RayField → PrincipalIdealSt → CMCurveGoodOutsidePrimeSt → V4.KsCond (fun B f => ∃ δ, B.KsExact δ f)`; `KsCond.ex` is an `Ev` statement, printed "at every scale context" (stronger, proved; `ev_of_forall`); `KsCond.enl` = (2) | none |

### P14_S2_c

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S2.R26.L1 | `GlobalTheory.Mem.Top.GroupRetwisting.Step` | EXACT | `Step KP p q = EvLgG (KP B f → Forced K B T → p → q)`; `StepW p q = Step KPx True (∀ w, p w → q w)`; (a) `Step.of_all` / `StepW.of_all` (printed with the extra hypothesis `K_P^x` available in the second half: a stronger rule, true), (b) `.and`, (c) `.trans` | none |
| P14.S2.R26.L2 | `GlobalTheory.T.exists_latticeLayer_kernelDatum_trueColumns` | EXACT | `StepW Pinned (∀ Z t Wt nch (NchT) Y, MuIsW → QpIs → ∃ Gy ker, GyLay ∧ ∃ kt : KerT, ∃ Pl Bs h, kt.E = kerEntC ...)`; `GyLay` (3 fields), `KerT` (9 fields), `EntC`, `MuIsW` (10 fields = "twist pattern") read in full | none |
| P14.S2.R26.L3 | `GlobalTheory.GaugeEx.exists_isGauge` | EXACT (stronger) | first root assumes `CMData F E` (which contains `IsCMUnram E`, with a clause on the maximal ideals); printed hypotheses are exactly `IsCMExt F E σ` of the second root `exists_isGauge_of_isCMExt` (F totally real, E totally complex, degree 2, σ = complex conjugation at every embedding), from which the first root is deduced in Lean. `IsGauge = IsHaar ∧ BasisInv ∧ StepCompat`, `AllSome`, `IsXbetaMeasure`, `SdW`, `SdR`, `SelfDual`, `IsFibreFamily`, `IsPureFin`, `IsProdInfFin`, `IsCompatible`, `IsCharAF`, `FrameRel`, `qR`, `BR`, `hform` read in full; (G3) has `3 ≤ M + 1`; `(μ M J').map e.symm` = printed `μ ∘ e` | none |
| P14.S2.R26.L4 | `GlobalTheory.T.columnLayerConditions_trueColumns_laterStages` | EXACT | `∀ B f T w Z (t : ColT w Z), ColLay (w.D Z) t.full.1.base.lev0 (toErrXS t.full.1)`; `ColLay` (7 fields) read | none |
| P14.S2.R26 | `GlobalTheory.Mem.Top.Bl.CoreAsm.stepW_core` | EXACT (stronger) | Lean carries the unused premise `_h2b : SiegelMassRatioCM`; printed without it (said in `rem:P14.S2.R26.hyp`). `AmbEx`, `DivEx` (incl. the clause on `𝒮.Ox`), `ThEx`, `Lv2/Lv3/Lv4`, `Has4`, `HasC`, `BuiltE`, `Built`, `RowsT`, `GIs2`, `NchT`, `F0K`, `Dat.W1`, `Delv` read. One imprecision in the conventions: in a level-3 datum the element ω of order `g_i − 1` is existentially quantified for each `(i, v)` in Lean (`chiT : ∀ k v, ∃ x, orderOf x = g k − 1 ∧ ∀ j, chiT k v j = x^(2(j+1))`), printed as if ω depended on `i` only | conventions, level-3 datum: "ω = ω_{i,v}, which may depend on (i,v)" |
| P14.S2.R03.L1 | `GlobalTheory.Mem.Top.Bl.PinW.step_pinned` | EXACT | (a) `Step KPx True (∃ w, Pinned w)` under Siegel; (b) `MemberEx2.step_start` : `Step KPx (T untwisted) (∃ w, Start w)`; `ColPin`, `Supp`, `Coh`, `Start` read | none |
| P14.S2.R03.L2 | `GlobalTheory.Mem.Top.Bl.MemberEx2.stepW_builtE` | EXACT | (a) = first root; (b) = `step_hasCore` with `positionOf` = `Sl[P]` | none |
| P14.S2.R03.L3 | `GlobalTheory.Mem.Top.GroupRetwisting.pass_step` | EXACT | `BaseCond KP → Pass KP Q r → Step KP r r' → Pass KP Q r'`; `Pass` (incl. `ExportAt`, `A : ℕ → Finset ℕ`, `S₂`, `Enl`, `T'.pl = T.pl`, `Avoids`) and `SecondG` read | none |
| P14.S2.R03 | `GlobalTheory.Mem.Top.Bl.memberE_of_steps2` | EXACT | the four classical premises and the twelve premises on `𝒮, 𝒮'` in the same order; `MemberE = BaseCond ∧ FirstG ∧ ExportF ∧ SecondG`; `GoodE`, `IsBuiltE`, `IsGoodE` read | none |

### P14_S2_e

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P14.S2.R14.L1 | `GlobalTheory.T.isChoice_of_start_of_over` | EXACT | five conjuncts: `IsChoice (range l.Pq)` (`SeriesTie.IsChoice`: `pair`, `one`), `Q t ⊆ range l.Pq`, `∀ j : Fin m, FWT.VStd` (Gram 1, lattice = integral coordinates), `x.m.z.R.C = cfOf x`, roots of unity of order dividing `g(g−1)` in the range of `embLL0`; hypotheses `K.Over`, `Start`, `l : SameGaloisLevel` | none |
| P14.S2.R14.L2 | `GlobalTheory.T.secondStep_no_forms_outside_liftRange` | EXACT (stronger in (b)) | Lean (b): `∀ i', ∃ i, S0 i' = S0 i ∧ l i' = l i`; printed: same index set and equal data (true for the cut-off constructed in the printed proof; Lean `CutOff.cutTw`). (a), (c) `NoOff`, (d) as in Lean | none |
| P14.S2.R14.L3 | `GlobalTheory.TwInputs.exists_tau_family` | WRONG | hypothesis: Lean `ValLL0 D cf` = the values `χ.valTw s v = χ(ϖ_v)·Nv^(−s)` at the places where χ is unramified lie in the range of `embLL0`, with `s = 0` for `μ_{0,j}, χ_ψ, δ, δ'` and `s = 1/2` for η. Printed: "whose characters μ_{0,j}, η, χ_ψ, δ, δ' take values in the image of 𝕃_0": no restriction to unramified places and the normalisation `Nv^(−1/2)` of η lost, so the printed hypothesis is not the Lean one (and neither implies the other). Conclusion and the other hypotheses agree (`1 ≤ j ≤ m`, `pG kv ∉ placesOver (l i)`) | hypothesis replaced by the definition of "valued in 𝕃_0" (values at uniformisers at unramified places; η normalised by `NP^(−1/2)`) |
| P14.S2.R14.L4 | `GlobalTheory.T.exists_twistData_lowerBlock_universalCharacter` | EXACT | (b) = first root (`N.tw = D.ntw`, `NoOff D → NoOff N.toD7`, `IsUnivChar`, `∃ Bs', TauTrue Bs'.exp`); (a) = `exists_definiteLevel_recharacterised`, printed for the real type spaces at admissible twists (Lean: any parameters of `MtVReal`; printed special case, true, the only one the paper defines) | none |
| P14.S2.R14.L5 | `GlobalTheory.HeightCounting.SerCopy.exists_prepared` | WRONG (by reference) | same hypothesis as L3, quoted by reference ("with values in 𝕃_0 as in L3"); conclusions (a) to (e) agree with Lean (`IsLamTieFull` transfer, `∀ i', ∃ i`, `NoOff`, `IsUnivChar`, `∃ Bs', TauTrue`) | wording aligned with the corrected L3 ("valued in 𝕃_0 in the sense of L3") |
| P14.S2.R14.L6 | `GlobalTheory.T.twisted_state_transport_heq_levels'` | EXACT | (a): the twelve conjuncts (`x'.o = oTw x N`, level characters, row, Pq, S, Sb, hL, eig, θ, R, cG, geo); (b) = `moved_eq_datTw` | none |
| P14.S2.R14.L7 | `...SerCopy.pre_at_twisted_copy_of_side_b_tau_true` | EXACT | hypotheses `hA, hK, hS, x, l : IntermediateLevel, N, hB (∃ Bs, TauTrue), hSb, hZ (∃ Z, Z.Ok)`; conclusion `PreAt` (read) with `PreTie` (read in full; its fields are (T1) to (T4)); `TwOK` (7 clauses), `normProd`, `lowAll = lowPr ∪ {g0, g1, pde, pde'}`, `lowPr = {2, q0} ∪ primeFactors(N c_K) ∪ primeFactors(disc E)` = printed Σ(D) | none |
| P14.S2.R14.L8 | `...SerCopy.series_state_b1_twist_alt` | EXACT | hypotheses `hτ, hC, hu, ho, z = datTw x (nP p), Y, a, n, PV, hPV, Pq', hZ (Ok ∧ Teich ∧ frame ∧ q0 ∧ IsLamTieFull), e2..e6, h1, h2 (OverSet)`; conclusion `Nonempty (SeriesData z.geo a n PV Pq')` | none |
| P14.S2.R14 | `...SerCopy.series_copy_embedding_alt` | EXACT | (T) → `SerN` → ∀ hL, `K.Over → Forced → Start → ∀ P x (l : FirstIntermediateLevel), ∃ N, (a) ∧ ∀ x' l', [ten equalities] → ∀ m : InMt ..., identity frames → Nonempty (SeriesData ...)`; printed (b1), (b2), (b3) are the ten equalities; the last sentence of (b) is the definition of a second intermediate level | none (the base datum of the conventions now points to L3 for "valuedness") |

## 2. Details for DEVIATION and WRONG

### P14.S2.R05g.L1 (DEVIATION, corrected, proof repair needed)

Lean, first root (`Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/DeRhamComponentsCrystallineLettersFinrank.lean:92`):

```
theorem components_finrank : ∀ (l : ℕ) [Fact l.Prime] (P : LocPrime l) (AI : LocAinf l P), LocTied l P AI →
  ∀ (K LL : FinExt l) (V : Type) ... (ρ : Representation ↥LL.1 ↥(GK K) V),
  (∀ τ, FiniteDimensional ↥LL.1 ↥(DdRE (P.PD K) ρ τ) ∧ finrank ↥LL.1 ↥(DdRE (P.PD K) ρ τ) ≤ finrank ↥LL.1 V ∧
        (IsDR (P.PD K) ρ → finrank ↥LL.1 ↥(DdRE (P.PD K) ρ τ) = finrank ↥LL.1 V)) ∧
  ∀ τ, IsCrys (P.PD K) ρ → finrank ↥LL.1 ↥(DcrisL (P.PD K) ρ τ) = finrank ↥LL.1 V
```

No splitting hypothesis: the proof takes `exists_finExt_embedding_splitting l K LL`, `exists_baseChange`, `GlobalTheory.T.finrank_periodFunctor_coeff_baseChange` and applies the split statement over `LL'`. The split statement is the second listed root:

```
theorem component_eq [CharZero Qp] (hF : IsField F) (ρ : Representation LL G V)
    (hc : Nat.card (K →ₐ[Qp] LL) = finrank Qp K) (h : IsDR PD ρ) (τ : K →ₐ[Qp] LL) :
    finrank LL ↥(DdRE PD ρ τ) = finrank LL V
```

and the multiplicity part is `cj_count` (no splitting hypothesis: `Multiset.card J = finrank (DdRE ...)` when `J.count n = multV n`).

Printed (as found): "Let L be a finite extension of Ql which splits K ...". This is `component_eq` + `cj_count`, i.e. the neighbouring statement, a special case of the first root (true; it is the case used in `P14.S2.R05g`, where `L ⊇ L_0` splits `K_w`).

Changed: the splitting hypothesis is removed ("it need not split K"), the unconditional clause `dim_L D_τ(V) ≤ dim_L V` is added. The printed proof (Steps 1 to 3) uses `L ⊗ K ≅ ∏_τ L`, so it covers the split case only; remark `rem:P14.S2.R05g.L1.ledger` says so, names the Lean reduction, and records that the crystalline clause of the first root is not stated (the abstract setting of the lemma has no crystalline ring). Use in `P14.S2.R05g` unaffected.

### P14.S2.R05h.L1 (DEVIATION: letters; corrected)

Lean: `OverRows p = EvLgG fun K B f T => KPx B f → ∀ w : ColW B f T, ColPin w → ∀ Z Wt hX z p0 Y, Holds z.R z.F → z.R.toRealDat.ExAt → InGeo z.geo → GrpTrue Z.N f → GrpAt (w.st Z) w.I → p ...`; `LiftAt` has `loc : ∀ w, IsSplitPl D.host w → D.nbc.locAU j π w = D.naut.lpChar (D.naut.lpSum (Rw.locR σ w) (spehLoc ... ⟨1, μ, D.R.t⟩ w)) (D.naut.locG D.naut.etaTinv w)`; `RowLoc` has `‖α‖ < (absNorm w)^((t − 1)/2)` at split `w` not above `g 0, g 1`.

The content of (i) to (iv) agrees. In the printed statement `w` was the column datum ("every column datum w over (B,f,T)", "D(w,Z)") and, in (i) and (ii), a split place of E ("S(σ,w)", "(Nw)^{(t−1)/2}"). `η_T^{-1}` is the field `etaTinv : CG 1` of the automorphic record, unrelated to the twist data `T` quantified in the same statement.

Changed: places written `w'` (as in `P14.S2.R05j`), and a parenthesis identifying `η_T^{-1}`.

Not changed: (iii) is the Lean statement `EvLgG fun K B f _ => KPx B f → ∀ (T : TwDat B) (w : ColW B f T) (Z : w.Lt), 100 ≤ r ∧ (∀ k, 2 * r ≤ g k) ∧ RootsLL ∧ HypEFK ∧ HypCM ∧ (∀ j, 1 ≤ j → j ≤ m → (V j).IsDefinite) ∧ ∃ w0, PlacesOk host q0 w0`, which needs neither (T) nor pinned columns nor row data; the printed lemma states it under its common preamble (a weaker, true form, sufficient for its two uses).

### P14.S2.R01.L2 (DEVIATION, corrected, proof repair needed for (6))

Lean, first root (`Development/AbelianVarietyTheory/Proofs/IwasawaDecomposition/RayFieldLeAndExistsBase.lean:122`):

```
theorem exists_base_listField (hR : RayField) (hP : PrincipalIdealSt) (P : Pre) (f : Fr P) (δ : FieldDat P) :
    listField δ f ≤ δ.Om ∧ ∃ B : Base, B.toPre = P ∧ B.KsC = listField δ f
```

with `FieldDat.Om = D.M' ⊔ D.ray ⊔ cycField (rootOrder P) ⊔ D.V`, `rootOrder P = Nat.lcm P.restRowsFiniteGroupCard (3^4 * 5^4)`, `D.V = kummerField P.host.φ₀ D.hstar`, `hstar = degOver φ₀ ray` (`= finrank E M_δ`), `kummerField h = imField φ ⊔ cycField h ⊔ adjoin {z | ∃ y ∈ powIdealElts E h, z^h = φ y}`, `powIdealElts h = {y | y ≠ 0 ∧ ∃ 𝔞, spanSingleton y = 𝔞^h}`.

Printed (as found): four properties of `F = Λ(δ,f)` (finite degree; contents; capitulation; type-norm generators), which are the hypotheses of `exists_base_of_contents` (the second clause of the first root is obtained in Lean by exactly this application). Neither clause of the first root was stated.

Changed: (5) "there is a base B with pre-base B_0 and K_s^C = F" (follows from (1) to (4) by L3 (1), whose proof does not use L2; one line added at the end of the proof); (6) `F ⊆ Ω_δ` with `Ω_δ` unfolded as above. (6) is not proved in the text (Lean `GlobalTheory.Mem.FieldsEx.listField_le_Om`, dominated subtree 34, not read; in Lean it is unconditional and is what gives the finiteness (1), which the paper obtains from Weil's theorem). Remark `rem:P14.S2.R01.L2.ledger`. The letter σ of the embeddings `F → C` in (4), which clashed with the automorphisms `σ_τ`, is now `ς` in the statement and in the proofs of L2 (4) and L3 (1).

### P14.S2.R14.L3 and P14.S2.R14.L5 (WRONG: hypothesis; corrected)

Lean (`Formalism/LocalToGlobal/UnitaryNorms/CharTied.lean:35`, `IsUnitaryNormOf.lean:83, 106`):

```
structure ValLL0 (D : D7) (C : CharFrame D) : Prop where
  mu0 : ∀ j, (C.mu0 j).ValuesIn 0 (embLL0 D)
  eta : C.eta.ValuesIn (1 / 2) (embLL0 D)
  chiPsi : C.chiPsi.ValuesIn 0 (embLL0 D)
  del : C.del.ValuesIn 0 (embLL0 D)
  del' : C.del'.ValuesIn 0 (embLL0 D)
def ValuesIn (s : ℝ) (e : C →+* ℂ) : Prop := ∀ v, χ.UnrAt v → ∃ y : C, e y = χ.valTw s v
def valTw (s : ℝ) (v) : ℂ := (χ.val v : ℂ) * ((Ideal.absNorm v.asIdeal : ℕ) : ℂ) ^ (-(s : ℂ))
```

`exists_tau_family : GlobalArtinReciprocity → ∀ D cf ... (Bs : SideB ...), ValLL0 D cf → (∀ k z, z^(g k * (g k − 1)) = 1 → z ∈ (embLL0 D).fieldRange) → ∃ τ, ∀ i j b kv x, 1 ≤ j → j ≤ D.R.m → NX.pG D kv ∉ placesOver D.host.E (D.ntw.l i) → tauG i j b kv x = sideEmb D.ntw i b (τ j kv x)`; `exists_prepared` has the same two hypotheses `hV : ValLL0 D cf`, `hr`.

Printed (as found), L3: "C a character frame of D whose characters μ_{0,j}, η, χ_ψ, δ, δ' take values in the image of 𝕃_0". Taken literally (all values) the hypothesis cannot hold for a Hecke character with non-trivial infinity type; taken as "values at unramified places" it is the Lean hypothesis for four characters and a different one for η (`η(ϖ_v)` instead of `η(ϖ_v)·Nv^(−1/2)`). `P14_S2_f.tex` (line 175) states the same condition with the normalisation ("η (normalised by |·|^{1/2})"). L5 quoted the hypothesis by reference.

Changed: L3 now defines "valued in 𝕃_0" as `ValLL0` (values at uniformisers at the places where the character is unramified; `η(ϖ_P)·NP^{−1/2}`); L5 reads "valued in 𝕃_0 in the sense of L3"; the base datum in the conventions (3) points to L3. The printed proofs of L3 and L5 use the hypothesis only as an input of the Lean reading lemmas quoted in `rem:P14.S2.R14.L3.ledger`, so no proof is invalidated.

## 3. Observations (no change made)

- `P14.S2.R05g`, conventions: `D` (point), `D_w` (decomposition group), `D_dR`, `D_τ` (period modules) are four uses of the letter D distinguished by their indices only.
- `P14.S2.R01.D` (4): `N_j` (type norm), `ζ_N` (index of a root of unity), `Nv` (absolute norm) and `N_rows` share the letter N; `δ` (field datum) and `δ_f, δ'_f` (characters of the frame) share δ. `B_0` is a pre-base in `R01.D`, `R01.L1` to `L3` and a base in `P14.S2.R01` (1) (as in Lean, `B₀ : Base`).
- `P14.S2.R26.L2`: the kernel entry is called `E`, the letter of the host field (not used with that meaning inside the statement).
- `P14.S2.R05i.L1` (2) and `P14.S2.R05h` (a) are printed in forms stronger than the first roots; both are supported by the Lean proofs read (see table).

## 4. NOT CHECKED

No result is left without a verdict. Inside the statements, the following records are used by name and were compared with Lean only at the level of their names and of the fields quoted in the table, not field by field: `Dat` (real datum of the later stages), `Moved`, `RowPk`, `Over`, `SideB`, `NExpTied`, `NExpRealS`, `SerAt`, `SettingsFormsData`, `InMt`/`MtAd`/`MtInput`, `HeightCountingBaseData`, `SameGaloisLevel`, `IntermediateLevel`, `FirstIntermediateLevel` (only the four fields `Bs`, `Sb_le`, `rootsOfUnityRing_le_wittIntegers`, `lam` used in the Lean proof of R14 were read), `StrictHenselianAcyclicLevel`, `ParityConditions`, `ParityLaws`, `SphericalInertData.*`, `DatGood`, `AmbAre`, `DivT`, `ThT`, `ObjT`, `Obj2`, `RowsAre`, `IsLamTieFull`, `BuiltAlt`, `LinkedInputs`, `hypO`, `provisionFortyOne`, `ResidualIrreducibleGood`, `Conclusion42`, `ConclusionZ`, `defaultExtension`, `NormChoiceCore`, `RXs`, `Setup`, `Comparison₂`. The one-level descriptions of these records in the convention paragraphs of `P14_S2_e.tex` and `P14_S2_c.tex` are therefore NOT CHECKED beyond what is listed (checked in full: `Pre2`, `St`, `SeriesData`, `PreAt`, `PreTie`, `TwOK`, `RowsT`, `Lv2`, `Lv3`, `Lv4`, `Built`, `Core`, `ColPin`, `Coh`, `Supp`, `Start`, `MuIsW`, `KerT`, `GyLay`, `ColLay`, `NchT`, `GIs2`). The statement of `P14.S2.R05` (referred to by `P14.S2.R00a`) lies in `P14_S2_a.tex` and belongs to another batch. Proofs were read only where needed to decide a statement; the inequality `r = k + m − 1` and the signatures `(s_j^+, s_j^-) = (k+j−1, m−j)` used in `R05h.D` and `R01.D` were taken from the earlier parts and not re-derived from `D.R`.
