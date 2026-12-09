# Statement audit, batch P11_d

Files audited: `E:/Riemann Hypothesis/paper/tex/sections/P11_S3_d.tex` (14 non-Ledger `res:` results: 13 core + 1 non-Ledger remark `P11.S3.R14.D2a`; excludes Ledger remark `P11.S3.R14.Ledger`), `E:/Riemann Hypothesis/paper/tex/sections/P11_S4_a.tex` (8 non-Ledger `res:` results; excludes Ledger remark `P11.S4.R10.ledger`), `E:/Riemann Hypothesis/paper/tex/sections/P11_S4_b.tex` (10 `res:` results; excludes `rem:P11.S4.R04.D1.ledger` and `rem:P11.S4.R04.ledger`), and `E:/Riemann Hypothesis/paper/tex/sections/P11_S4_c.tex` (8 `res:` results; excludes `rem:P11.S4.R04a.L3.ledger`, `rem:P11.S4.R04a.statement`, and `rem:P11.S4.R04a.ledger`). Total: **40** non-Ledger `\label{res:...}` results (39 theorem/proposition/lemma/definition items + 1 non-Ledger `res:` remark).

Source of truth: `E:/Riemann Hypothesis/lean-archive/lean/src` (read-only), queried through `rhq.py sig/src` and direct `.lean` reads.

Totals: **EXACT 34** (33 core + 1 non-Ledger remark), **DEVIATION 4**, **WRONG 2**, **NOT CHECKED 0**.
Statements corrected: **6** (`P11.S3.R14.L5`, `P11.S3.R14.L9`, `P11.S4.R04.D1`, `P11.S4.R04.L4`, `P11.S4.R04` [fixed automatically via `(U8)` in `P11.S4.R04.D1`], `P11.S4.R04a`), plus supporting in-place proof updates (`P11.S3.R14.L5`, `P11.S3.R14.L9`, `P11.S3.R14` Step 4) and the shared `Set-ups` convention in `P11_S4_c.tex`.
Proofs needing repair: **none** (`needs_proof_repair = []`; all updated proofs are complete in-place).

Edited files: `P11_S3_d.tex`, `P11_S4_b.tex`, `P11_S4_c.tex` (`P11_S4_a.tex` required no edits). All three edited files recompile cleanly under `build_section.py ... --name <key>_audit`:
- `P11_S3_d_audit`: 22 pages, undefined control sequences: 0, multiply defined labels: 0 (46 cross-file undefined references).
- `P11_S4_b_audit`: 22 pages, undefined control sequences: 0, multiply defined labels: 0 (72 cross-file undefined references).
- `P11_S4_c_audit`: 13 pages, undefined control sequences: 0, multiply defined labels: 0 (57 cross-file undefined references).

Verdict rubric: **EXACT** = matches the cited Lean root(s), or prints a strictly stronger / unbundled form proved in print (including discharging published Lean hypotheses from Appendix A). **DEVIATION** = differs from the first Lean root (e.g., narrower special case, excess hypothesis, or mismatched parenthetical/inherited gloss) while remaining mathematically true. **WRONG** = false, ill-defined on part of its range, or contradicted by Lean.

## 1. Table

### P11_S3_d

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P11.S3.R14.D1 | `Formalism.BasicNotions.NData` | EXACT | matches `NData`, `Decl`, `CoefExt`, `Loc.GoodCoef`, `LocBridge`, `Br.PD`, `IsCrys`, `IsJumpV`, `finiteCocycles`, `HfD`, `LatHom.col`, `WpO`, `T2O`, `rTwO`, `rDuO`, `Br.jW`, `Br.h0W`, `h0`, `Br.lenCol`, `lenW`, `NData.vdel`, `NData.zeta`, `lenUnit`; totality of `len^\flat` on infinite-length modules documented in `(a)` | none |
| P11.S3.R14.D2 | `Formalism.MainNotions.TruncatedSeriesCountingIdentities.admG1` | EXACT | unfolds `(N1)-(N19)` matching `admG1..admG6`, `GainBoundAt`, `AbsIrrDistinct`, `TameGen`, `admBK`, `bkBAt`, `BlochKatoAnnihilators`, `bkAAt`, `FamilyContinuous`, `SemisimpleDecomposition`, `FontaineAt`, `tateH1FinitenessAtPlacesOver`, `LocalCoefficientCompatibility`, `GoodCongruenceObjects`, `UnrTriv`, `RowAt`, `LiftAt`, `TBAt` | none |
| P11.S3.R14.D2a | (remark; no `\Lean`) | EXACT | accurately explains Lean vs prose ordering of `(N1)-(N19)`, classical theorems deferred to `L1`, and later proof locations | none |
| P11.S3.R14.L1 | `ReciprocityTheory.ChartRestriction.T2.Core` | EXACT | matches `Core` and `local_duality_class_field_facts_of_artin_tate_euler`, discharging published `ArtinReciprocity`, `LocalTateDualityK`, `LocalEulerCharK` via Appendix A | none |
| P11.S3.R14.L2 | `GlobalTheory.SelmerBoundAtPoint.finCore` | EXACT | matches `finCore`, `H0.FinCore`, `FiniteTwistInvariants.main`, `finiteLength_invariants_negTwist_KmodO` | none |
| P11.S3.R14.L3 | `Formalism.MainNotions.N.K.Norm.rN` | EXACT | matches `rN`, `normAt_rN`, `admG*_rN`, `continuity_normalized`, `row_normalized`, `lift_normalized`, `decomposes_normalized` | none |
| P11.S3.R14.L4 | `Formalism.MainNotions.N.K.normalized_ring_data` | EXACT | combines `normalized_ring_data`, `toKOG_equiv`, `blkTw_of_def`, `deltaO_eq`, `no_fixed_vector_off_z`, `invariants_display_match`, `kernel_length_higher_columns` | none |
| P11.S3.R14.L5 | `Formalism.MainNotions.N.K.realDisplayAllK_of` (`St.selmer_inequality_of_inputs`) | DEVIATION | in `(I4)`, for $c=1$ omitted triviality on $I_v$ ($v\notin S\cup Q$, $v\nmid\ell$), the $S$-annihilator clause of `InChiLoc` (`L9(a)`), and the inertia covering hypothesis `hCover`; also omitted explicit `ℕ∞` domain clarification for the $\Sha$-length inequality | added full `c=1` `InChiLoc` reference to `L9(a)`, the covering hypothesis `hCover`, and `(in \N\cup\{\infty\}, with e_\cO\cdot\infty=\infty)` in `(I4)`; updated `(I4)` usage in `L5` proof and `P11.S3.R14` Step 4 |
| P11.S3.R14.L6 | `Formalism.MainNotions.N.K.StA.colLx` | EXACT | matches `colLx_of_ringDef`, `column_unramified_character`, `unrFin_of`, `rankFf_normAt`, `liftCol_eve_Dd`, `liftCol_evE_Dd` | none |
| P11.S3.R14.L7 | `Formalism.MainNotions.N.K.StB.hRho_rN` | EXACT | matches `hRho_rN`, `selFS_of_normAt`, `bkLoc_rec`, `selRho_le_sN` and accurately states the structural `InRhoFixReal2` part | none |
| P11.S3.R14.L8 | `Formalism.MainNotions.N.K.StD.bKa_clause` | EXACT | matches `bKa_clause`, `tb_of_target`, `tie_clause` for `(I3)(a)-(c)` | none |
| P11.S3.R14.L9 | `Formalism.MainNotions.N.K.StC.chi_of` (`ShaT.tieSel2_full`) | DEVIATION | `(b)` added excess hypothesis `and \Sha^1_\ell(E,c-1) is finite`, whereas `tieSel2_full` / `coefChange_rec` / `zlSha` hold in `ℕ∞` unconditionally | removed finiteness assumption from `L9(b)`, clarified `(in \N\cup\{\infty\}, with e_\cO\cdot\infty=\infty)`, updated `L9(b)` proof for `e_\cO\ge1` and `P11.S3.R14` Step 4 |
| P11.S3.R14.L10 | `Formalism.MainNotions.N.K.H0.theorem_of_display_and_g2` | EXACT | matches `theorem_of_display_and_g2`, `theorem_of_display`, `inequality_of_finite_terms` | none |
| P11.S3.R14 | `GlobalTheory.T.globalLatticeIndexTheorem_of_lengthBoundAtPlaces` | EXACT | matches `GlobalLatticeIndexTheorem`, discharging `GlobalArtinReciprocity`, `LocalTateDualityK`, `LocalEulerCharK` via `L1` | proof Step 4 updated in-place to match `L5(I4)` and `L9(b)` |

### P11_S4_a

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P11.S4.R10.L1 | `Formalism.BasicNotions.NTw` | EXACT | matches `NTw`, `NExp`, `BlochKatoReduction.*`, `IntegralHeckeForms.GoodTw`, `TwAll.goodTwistExistsAllCoprimePowers`; totality conventions in section preamble (`Conventions`) | none |
| P11.S4.R10.L2 | `GlobalTheory.T.selmerPresentationMatrix_of_galois_cohomology` | EXACT | matches `ThmS`, `KernelRep`, `SelmerLengthsByDeterminant` | none |
| P11.S4.R10.L3 | `GlobalTheory.TwSys.galois_twisted_selmer_auxprimes_of_matrix_and_bounds` | EXACT | matches `GaloisSideTwistedSelmerAuxiliaryPrimes`, `ThmC`, `resBound`, `thmC_of_parts` | none |
| P11.S4.R10.L4 | `GlobalTheory.TwistChoice.exists_level` | EXACT | matches `exists_level` / `OrderEval.order_eval` (`1\le c\le M`, `h_\alpha<c`, `\ell^{h_\alpha}\le\beta_0\phi(\ell^c)`) | none |
| P11.S4.R10.L5 | `GlobalTheory.TwistDet.propABCD_of_rel` | EXACT | matches `PropABCD`, `ToricFactor.propE`, `PropE` | none |
| P11.S4.R10.L6 | `GlobalTheory.TwistChoiceAll.admissibleIndexBoundAllPowers_of_conditions` | EXACT | matches `admissibleIndexBoundAllPowers_of_conditions` and specialization to `B_{j,s}, \Theta^{\mathsf A}(j,s)` | none |
| P11.S4.R10.L7 | `GlobalTheory.exportAll_of_six_inputs` | EXACT | matches `exportAll_of_six_inputs` | none |
| P11.S4.R10 | `GlobalTheory.ExportClose.exportAt_of_bundles_alt` | EXACT | combines `(A)` `TwAll.goodTwistExistsAllCoprimePowers` and `(B)` `exportAt_of_bundles_alt` | none |

### P11_S4_b

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P11.S4.R05.D1 | `Formalism.BasicNotions.NChTie` | EXACT | matches `NChTie`, `TwGoodAt`, `SignatureChoiceCondition`, `KillAt`, `GoodTw` specialized at `\beta=\ell^{-2}` | none |
| P11.S4.R05 | `GlobalTheory.JointSix.main` | EXACT | combines `JointSix.main` (`(a)`) and `NLink.twist_kills_selmer` (`(b)`), discharging `Cheb` via Appendix A | none |
| P11.S4.R04.D1 | `Formalism.MainNotions.N.KillingConditions.HubData` | WRONG | clause `(U8)` asserted finiteness of `\ShaOne{E}{e}` `for every odd prime \ell`, contradicted by Lean `SetupAlt.sha : TwistedPlaces.ShaFinOdd D` which quantifies over all primes `p` (no `p \ne 2`) | changed `(U8)` from `for every odd prime \ell` to `for every prime \ell (including \ell=2)` |
| P11.S4.R04.L1 | `GlobalTheory.T.set_pt_of_setup_not_twisted` | EXACT | matches `set_pt_of_setup_not_twisted` (`SetupAlt` -> 17 point conditions off `{g_0, g_1}`) | none |
| P11.S4.R04.L2 | `GlobalTheory.T.localBlochKatoCondition_of_wachModules` | EXACT | combines `BlockWindow.jointCond_TB_at_range`, `closingFamilyX_alt_alt`, `localBlochKatoCondition_of_wachModules` | none |
| P11.S4.R04.L3 | `GlobalTheory.T.longOrbits_rowColength_inertLocalisation` | EXACT | matches `longOrbits_rowColength_inertLocalisation` and `Survey.InertPlacesGoodSet.rowL_of_wordsB` | none |
| P11.S4.R04.L4 | `GlobalTheory.T.localLiftingTheoremB_of_blochKato_tateDuality_eulerChar` (`RamifiedCoefficientChains.SetCS`) | WRONG | part `(b)` (Local Theorem C) falsely stated `Here K is arbitrary (not necessarily unramified)`, contradicted by `SetCS` requiring `LiftingTheory.CaseA W` (`Bijective (algebraMap K₀ K) ∧ W.s = 1 ∧ PD.p ≠ 2`) | replaced `Here K is arbitrary (not necessarily unramified).` with `Assume K=K_0 is unramified over \Ql.` |
| P11.S4.R04.L5 | `GlobalTheory.T.rowsCD_rowCondition_localBounds` | EXACT | matches `rowsCD_rowCondition_localBounds`, `RowNT.bound_real`, `RowsThick.colBd_le_row` | none |
| P11.S4.R04.L6 | `GlobalTheory.T.unramified_places_declared'` | EXACT | matches `unramified_places_declared'` and `splitPrime_hyps_alt` | none |
| P11.S4.R04 | `GlobalTheory.T.adm_at_inert_of_range` (`NLink.exists_setup_large_alt`) | DEVIATION | inherited the wrong `(U8)` scope (`odd \ell` only) from `D1(e)` in `(iii)` (`exists_setup_large_alt` requires/yields `TwistedPlaces.ShaFinOdd` / `SetupAlt` for all primes including `\ell=2`); `(i)-(ii)` match `adm_at_inert_of_range`, `splitPrime_hyps_alt`, `boundAtPoint_all_localisations_of_objectConditions` | fixed automatically by the `(U8)` edit in `P11.S4.R04.D1` |

### P11_S4_c

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P11.S4.R04a.L1 | `GlobalTheory.T.local_fields_at_auxiliary_primes` | EXACT | matches `Conclusion0`, `Conclusion1`, `ramification_two_and_conjugation_at_q_and_d`, `structure_sqrt_neg`, `localDelta_le_cuspTwistDepth` | none |
| P11.S4.R04a.L2 | `GlobalTheory.T.localLifting_of_blochKato_tateDuality_eulerChar` | EXACT | matches `ElementDenominator.thmA` and `TheoremAFinal.integralityFromMetric_of_le` (`C\ge160`) | none |
| P11.S4.R04a.L3 | `GlobalTheory.T.hodgeJumpParameters_of_setup` | EXACT | matches `hodgeJumpParameters_of_setup` / `HostJumpWin.main_alt_alt` | none |
| P11.S4.R04a.L3b | `GlobalTheory.T.fontaine_quotient_degrees_of_ptFam` | EXACT | matches `fontaine_quotient_degrees_of_ptFam` and `FontaineSubOfSumsAtDistinguishedPrimes` | none |
| P11.S4.R04a.L4 | `GlobalTheory.TheoremB.rowBound` | EXACT | matches `TheoremB.rowBound` / `rowPlaces_satisfy_rowHypothesis_at_q_and_d` | none |
| P11.S4.R04a.L5 | `GlobalTheory.TheoremB.tbConst` | EXACT | matches `TheoremB.tbConst`, `TheoremBTB.jointCond_at_qd`, `TheoremBTB.cBnum_le`, `HubLoc.cBnum` | none |
| P11.S4.R04a.L6 | `GlobalTheory.TheoremB.declNoColumns` | EXACT | matches `declNoColumns`, `BKAtQD.admBK_embeddingTypeJumps`, `TheoremBQD.main_of_alt` | none |
| P11.S4.R04a | `GlobalTheory.T.embedding_jumps_aux2_of_setup` (`TheoremBQD.main_alt_alt`) | DEVIATION | both the `Set-ups` convention (`P11_S4_c.tex:10`) and the theorem statement (`P11_S4_c.tex:219`) paraphrased `(U8)` (`SetupAlt.sha`) as `the finiteness of the groups \ShaOne Ee for odd primes \ell`, contradicting `TwistedPlaces.ShaFinOdd` in `SetupAlt` (though `main_of_alt` never projects `.sha`, so the implication remained true) | changed `for odd primes \ell` to `for all primes \ell (including \ell=2)` in `P11_S4_c.tex:10` and `P11_S4_c.tex:219` |

---

## 2. Details: WRONG and DEVIATION

### P11.S4.R04.D1 (WRONG: `(U8)` excluded $\ell=2$) and P11.S4.R04, P11.S4.R04a (DEVIATION via `(U8)` / `SetupAlt.sha`)

Root structures in `Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/BoundAtTwoThreeFamilyFon.lean:13-21` and `Development/AutomorphicArithmetic/ResidueCharacters/TwistedPlaces.lean:120-121`:

```lean
structure SetupAlt (L : SizeData₂ D) (nch : NChoice D) (HW : HWOf D.loc) (X : KillingConditions.HubData D) (C₂ : ℝ) : Prop where
  facts : _root_.GlobalTheory.NFacts.NormChoiceFacts D nch
  canon : GlobalTheory.HubX.Canon L HW (rowC C₂) X
  par : AdmissibleParameterJ.AdmPar L
  par67 : EmbeddingTypeJumps.ParametersPolynomiallyBounded L
  big : 8 ≤ L.sc.L
  split : 60 ≤ D.host.splitBound
  kill : KillingConditions.KillAt X.ρ
  sha : TwistedPlaces.ShaFinOdd D
```

```lean
def ShaFinOdd (D : D7) : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (e : ℕ), 0 < e → e < D.R.t → Formalism.GaloisCohomology.shaLen (D.nd.ldat p) (e : ℤ) ≠ ⊤
```

Unlike `NData.ShaFinOdd` (`Formalism/SharpRestriction/LevelLetterCocycles/DataN.lean:192-193`, which carries `p ≠ 2`), `TwistedPlaces.ShaFinOdd` has **no `p ≠ 2` hypothesis** and quantifies over all primes `p`, including `p = 2`. Correspondingly:
- `P11.S4.R04` `(iii)` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/ExistsSetupLarge.lean:14`):
  ```lean
  theorem exists_setup_large_alt : Hypotheses₂ → ∀ {eps : ℝ} (Fm : FamP eps), ∀ (C C₂ : ℝ) (CT : ℕ), TwGood Fm → _root_.GlobalTheory.NLink.FactsFAlt Fm C CT → ∃ x0 : ℝ, ∀ x ≥ x0, ∀ (hx : Fm.x1 < x) (i : Fm.Ix x), TwistedPlaces.ShaFinOdd (Fm.D x i) → ∀ exc : Finset ℕ, ∃ (HW : HWOf (Fm.D x i).loc) (F : FonOf (Fm.D x i).loc (Fm.D x i).locA HW) (_ : CmpOf (Fm.D x i).loc (Fm.D x i).locA HW F) (X : KillingConditions.HubData (Fm.D x i)), X.exc = exc ∧ _root_.Formalism.MainNotions.AdmissibleParameterJ.AdmJAlt (Fm.L x i) ∧ _root_.GlobalTheory.NLink.SetupAlt (Fm.L x i) (Fm.ex x hx i).nch HW X C₂
  ```
- `P11.S4.R04a` (`Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/MainOfAltAlt.lean:55-56`):
  ```lean
  theorem main_alt_alt : ∃ (constantFirstHub : ℝ) (Q : MvPolynomial (Fin 3) ℕ), Hypotheses₂ → ∀ (D : D7) (L : SizeData₂ D) (P : ParameterChoice' D L) (nch : NChoice D) (HW : HWOf D.loc) (F : FonOf D.loc D.locA HW) (Cm : CmpOf D.loc D.locA HW F) (X : KillingConditions.HubData D) (C₂ : ℝ), _root_.GlobalTheory.NLink.SetupAlt L nch HW X C₂ → EmbeddingTypeJumps.Conclusion2 X.ρ L constantFirstHub Q :=
    _root_.GlobalTheory.TheoremBQD.main_of_alt GlobalTheory.T.twistedPlace_selmerLengthBound_of_localDuality
  ```
  Here `main_of_alt` (`MainOfAltAlt.lean:18-54`) never reads `hS.sha` (and `P11.S4.R04a` separately assumes finiteness at $\ell\in\{q,d\}$), so `P11.S4.R04a` remained true while its gloss of `(U8)` (`SetupAlt.sha`) in `P11_S4_c.tex:10` and `line 219` excluded $\ell=2$.

Fixes applied:
- `P11_S4_b.tex:107` (`(U8)` in `P11.S4.R04.D1`): `for every odd prime \ell` $\mapsto$ `for every prime \ell (including \ell=2)` (which also fixes `P11.S4.R04(iii)`'s reference to `(U8)` / `set-up`).
- `P11_S4_c.tex:10, 219`: `for odd primes \ell` $\mapsto$ `for all primes \ell (including \ell=2)`.

### P11.S4.R04.L4 (WRONG: Local Theorem C claimed $K$ is arbitrary / possibly ramified)

Root specification in `Formalism/SharpRestriction/LevelLetterCocycles/RamifiedCoefficientChains.lean:60-71` (`Formalism.MainNotions.RamifiedCoefficientChains.SetCS`, used by `ThmCKR` and `GlobalTheory.T.prv_twenty_five_of_blochKato_tateDuality_eulerChar`) and `Formalism/SharpRestriction/LevelLetterCocycles/LiftingTheory.lean:70-71`:

```lean
def SetCS [NeZero n] (W : LocWach PD LL O v n) (d : ℕ) (T₁ T₂ : LocLat G Qp LL O)
    (F : LatHom T₁.L T₂.L) (b : ZMod n → ℕ) (S η m : ℕ) : Prop :=
  Formalism.MainNotions.LiftingTheory.CaseA W ∧ 11 ≤ PD.p ∧ Even n ∧
    (∃ _ : IsDomain O, IsDiscreteValuationRing O ∧ IsFractionRing O LL) ∧
    (∃ ζ : LL, IsPrimitiveRoot ζ PD.p) ∧ ...
```

```lean
def CaseA (W : LocWach PD LL O v n) : Prop :=
  Function.Bijective (algebraMap K₀ K) ∧ W.s = 1 ∧ PD.p ≠ 2
```

Thus Lean proves Local Theorem C **only in Case A** ($K = K_0$ unramified over $\Ql$, level $s=1$, $\ell \ne 2$), whereas printed `(b)` stated `Here $K$ is arbitrary (not necessarily unramified).` Replaced that sentence in `P11_S4_b.tex:204` with `Assume $K=K_0$ is unramified over $\Ql$.` (`P11.S4.R04.L5` only invokes `L4(b)` when $K_v$ is unramified, and `L4`'s proof defers entirely to the Ledger).

### P11.S3.R14.L5 (DEVIATION: missing `c=1` `InChiLoc` clauses and `hCover` in `(I4)`)

In `Formalism/AdmissibleDesigns/SelmerInequalityOfInputs.lean:167-179`:

```lean
    (hChi : ∀ c : Fin (D.R.t + 1), 2 ≤ (c : ℕ) →
      InChiFixReal (blockRestrictedRepresentationType (RepresentationBoundsCohomology.blk D.R) Dd.ρk c) Dd.r Dd.χ Dd.E (colIdx i dc) (decs D.host.E (Aw i dc)) (rowsN i dc)
        (qsN i dc) (ShaN i ((c : ℕ) - 1)) (FS i r π dc g0 eB e₁ s Dd hD hc c) (QS.Io i) (QS.IS i) (QS.I i dc) (QS.γQ i dc) (QS.ζ i dc Dd)
        (QS.ζO i dc) (QS.nQ i dc))
    ...
    (hLoc1 : InChiLoc (blockRestrictedRepresentationType (RepresentationBoundsCohomology.blk D.R) Dd.ρk QS.c1) Dd.r Dd.χ Dd.E (decs D.host.E (Aw i dc)) (qsN i dc)
      (FS i r π dc g0 eB e₁ s Dd hD hc QS.c1) (QS.Io i) (QS.IS i) (QS.I i dc) (QS.γQ i dc) (QS.ζ i dc Dd) (QS.ζO i dc) (QS.nQ i dc))
    (hCover : ∀ v, (∃ a, Ine (F := D.host.E) (Av (D := D) v) ≤ QS.Io i a) ∨
      (∃ a, Ine (F := D.host.E) (Av (D := D) v) ≤ QS.IS i a) ∨
        ∃ w ∈ rowsN i dc ∪ qsN i dc ∪ univ.image (colIdx i dc), ∃ J : Subgroup ((decs D.host.E (Aw i dc)) w),
          FS i r π dc g0 eB e₁ s Dd hD hc QS.c1 w ≤ unrH1 (QS.resU i dc Dd QS.c1 w) J ∧
          Ine (F := D.host.E) (Av (D := D) v) ≤ J.map ((decs D.host.E (Aw i dc)) w).subtype)
```

where `InChiLoc` (`Formalism/WachLatticeTwists/RealClassMaps/RealClassMapSecondPlace.lean:57-70`) comprises:
1. the $Q$ clauses,
2. `(∀ v, ∀ g ∈ Io v, r g = 1 ∧ χ g = 1)` (triviality on $I_v$ for $v\notin S\cup Q$, $v\nmid\ell$), and
3. `(∀ v, ∀ g ∈ IS v, ∃ a : A, a * ((r g - algebraMap T' A ((χ g : T'ˣ) : T')) * E) = 0 ∧ ∀ m : M, a • m = 0 → m = 0)` ($S$-annihilator).

Printed `(I4)` at `c=1` (`P11_S3_d.tex:148`) stated only `for c=1 the local structure at Q`, omitting clauses (2)--(3) (both already proved in `L9(a)`) and omitting `hCover` (which `R14` supplies via `QS.coverClause`, `Formalism/AdmissibleDesigns/CharacterTrivialWhereLattice.lean:139-160`). Restored both in `(I4)`, updated the `Characters` paragraph of `L5`'s proof (`line 173`), and updated `R14` Step 4 (`line 281`).

### P11.S3.R14.L9 (DEVIATION: excess finiteness hypothesis on $\Sha^1_\ell(E,c-1)$ in `(b)`)

In `Formalism/AdmissibleDesigns/CoefChangeRec.lean:23-32` and `Formalism/AdmissibleDesigns/CocZeroOfUnr.lean:311-318`:

```lean
theorem tieSel2_full ... (c : Fin (D.R.t + 1)) (hc : 2 ≤ (c : ℕ)) :
    TieSel2 i (Mc i Dd c) Dd.r Dd.χ (colIdx i dc) (decs D.host.E (Aw i dc)) (rowsN i dc) (qsN i dc)
      (Fall i dc Dd F0 c) (Io i) (IS i) (c : ℕ) := by
  exact tieSel2_rec ... (hC := coefChange_rec i) (hZ := fun e _ => zlSha i dc e)
```

```lean
theorem zlSha : ZlSha i dc e := by
  unfold ZlSha Formalism.GaloisCohomology.shaLen
  calc Module.length ℤ_[D.nd.l i] ↥(selZ i dc e)
      ≤ Module.length ℤ_[D.nd.l i] ↥((Formalism.GaloisCohomology.Sha (D.nd.ldat (D.nd.l i)) (e : ℤ)).map (infl i e)) :=
        Module.length_le_of_injective (Submodule.inclusion (selZ_le_map i dc e)) (Submodule.inclusion_injective _)
    _ ≤ Module.length ℤ_[D.nd.l i] ↥(Formalism.GaloisCohomology.Sha (D.nd.ldat (D.nd.l i)) (e : ℤ)) :=
        Module.length_le_of_surjective ((infl i e).submoduleMap _) (LinearMap.submoduleMap_surjective _ _)
```

`tieSel2_full` proves the length inequality in `ℕ∞` without assuming $\Sha^1_\ell(E,c-1)$ is finite. Removed `and \Sha^1_\ell(E,c-1) is finite` from `L9(b)` (`P11_S3_d.tex:234`), added `(as \cO- and \Zl-module lengths in \N\cup\{\infty\}, with e_\cO\cdot\infty=\infty)`, handled the infinite case in `L9(b)`'s proof (`lines 243, 245`) using $e_\cO \ge 1$, and updated `P11.S3.R14` Step 4 (`line 281`).

---

## 3. Convention, totality & `C.1` fixed-letter checks

- **`C.1` fixed letters (`x, \varepsilon, b, a, m, k, t, n, f, r, o, q, d, u, u_0, j`)**:
  - Within each section, local conventions match Part XI conventions (`x \in X_i`, `j_w`, `(R,C)`, `n_V`, etc.) without within-statement collisions (`L1` in `P11_S3_d` uses local `(F, G, \eta, p^n)` detached from host rank notation).
  - Pre-existing convention (`b_s` vs `b`, `\Lx`, `S_c`, `\eta_{\rm sz}`) is consistently distinguished throughout `P11_S4_b` and `P11_S4_c`.
- **Totality conventions**:
  - `P11_S3_d.tex` (`D1(a)`): `\len^\flat M := 0` on infinite-length modules; `L5(I4)` and `L9(b)` now explicitly specify unnormalised module lengths in `\N\cup\{\infty\}` with `e_\cO\cdot\infty=\infty`.
  - `P11_S4_a.tex` (`Conventions`, line 9): infinite-length convention `0` in `(GT2)`, `w_0(\mathfrak l)` convention when the zero-level sum vanishes (`(SH)` excludes this), and `\log_\ell 0 := 0` (`L4`, `L5`, `P11_S4_c.tex` line 60).
  - `P11_S4_b.tex` (`Conventions`, lines 5, 7 & `D1(c)`, line 92): `\lambda_i(M) := 0` on infinite length; `\inf \emptyset := 0` for `\mathrm{tv}_v`; empty open interval gives `0` for `\mathrm{len}^B` and `\mathrm{len}^{CD}`.
