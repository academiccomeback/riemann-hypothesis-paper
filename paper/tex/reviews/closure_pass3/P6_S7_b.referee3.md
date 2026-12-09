# Pass 3 Independent Referee Report: `P6_S7_b`

Date: 2026-12-06. Blind Lean unfolding notes saved in `paper/tex/build/scratch_ref3_P6_S7_b/blind_lean_notes.md` strictly before reading `P6_S7_b.tex`, `P6_S7_b.closure.md`, or `CLOSURE (PASS 3)` of `P6_S7_b.evidence.md`.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P6.S7.R15.L3` | `GlobalTheory.LatStabScalar.om_eq_prod_splitFac` | EXACT | none (every field of `IsWeilDatumO`, `IsThetaFunO`, `IsSelfDualC`, `IsIdemAt`, `CharUnramAt`, `GfC`, `latHat`, `latO`, `IsLatVac`, `splitFacO`, `detIdl` unfolded and verified; uniqueness of `IsIdemAt` checked via `GlobalTheory.IdemSingleSum.eq_of_isIdemAt_of_isIdemAt`) | none |
| `res:P6.S7.R15.L4` | `GlobalTheory.T.splitThetaGrid_isAdmissible_flipTensor` | EXACT | none (every field of `Grid`, `PiLocalization₂`, `PiLocalization₂.IsAdmissible`, `PiLocalization₂.flip`, `Grid.IsAdmissible`, `Grid.IsTensor`, `Grid.IsLevel`, `Grid.pathAct`, `Grid.edgeFactor`, `Grid.moveArgs`, `Assignment.one`, `PassesThrough`, `CondLE`, `IsUnif`, `HasConductor`, `squareFlip` unfolded and verified) | none |
| `res:P6.S7.R15.L5` | `GlobalTheory.TopLevelInv.isAdmissible_Tflip` | EXACT | none (every field of `LevCh`, `LevCh.Is`, `GridData`, `GridData.Weil`, `Frames`, `GridData.Datum`, `locPl`, `locGrid`, `givenLevel`, `flipStage`, `Tflip`, `hde`, `hc` unfolded and verified) | none |
| `res:P6.S7.R15.L6` | `GlobalTheory.T.flippedFiniteTensorLatticeFixed_largeDepth` | EXACT | correctly proved stronger form noting thresholds $C_{F0}=x_0=0$ (`RowKFix.local_prod_col` extracts only the unramifiedness clause of `ShapeAt`, which is `LastRowUnram.chars_unram` with thresholds `0, 0`); all fields of `Big`, `HidaSetting`, `Choice.Is`, `KFix`, `IsFlipFin`, `idx`, `latGrp` unfolded and verified | none |
| `res:P6.S7.R15` | `GlobalTheory.RowChain.twisted_iterate_eq_linear` | EXACT | none (parts (a)–(b) match `twisted_iterate_eq_linear`; part (c) matches the threshold-free `RowGrpSplit.grpAt_all` behind `rowPeriodGroups_split_real_finite_large_depth`; part (d) matches `unfolded_integrand_biInvariant_large_depth`; all fields of `ThetaLocalInputs`, `LiftsCuspidal`, `NIter`, `IsQuotIntL1`, `IterAt`, `LinAt`, `GrpAt`, `Split`, `InvAt`, `BiInv`, `lhs`, `tot`, `per`, `conAt`, `rowGrp`, `latGrp` unfolded and verified) | none |

No `DEVIATION`, `WRONG`, or `NOT CHECKED` statements were found among the 5 audited results.

## PROOF REVIEW

### Finding 1 — `res:P6.S7.R15.L3` (Step 1) — severity: `major`
- **Issue**: In Step 1 of the proof of `res:P6.S7.R15.L3` (`P6_S7_b.tex:468`), the existence of a $\bar e$-half-invariant linear functional $\ell$ non-vanishing on $d = \Weil(g_0,h_0)f - r\,\chi_T(x)^{-1}\chi_S(y)\,f \ne 0$ was justified only by the parenthetical `(constructed from the pairing on the finite quotient in the e-half; formalized as \LeanRef{GlobalTheory.SplitHecke.exists_invariant_form'} and \LeanRef{GlobalTheory.SplitHecke.om_eq_smul_sum} with coset set \{0\})`. That description is inaccurate: the $e$-half modulo $\Lambda$ is not a finite quotient, and the closer had only statement-read `exists_invariant_form'`. In Lean, `exists_invariant_form'` uses a two-stage algebraic-dual separation argument via pairwise commuting operators (`exists_count_form'` followed by finite averaging sums $B_{u,N} = \sum_{k=0}^N H(ku)$):

```lean
Development/AbelianVarietyTheory/Proofs/SatakeParameters/ExistsInvariantForm.lean: 324 lines; showing 80-128
    83| theorem exists_count_form' {Λ : AddSubgroup (WO S T)} {e : AE D} (he : IsSplitIdem D e)
    84|     (hd : ∀ y, IsHalf e y → y ∉ Λ → ∃ l ∈ Λ, IsHalf (cA D e) l ∧ ψ (symplO S T l y) ≠ 1)
    85|     {f : WO S T → ℂ} (hf0 : f ≠ 0) (hf1 : ∀ u ∈ Λ, IsHalf e u → heisO ψ S T u f = f)
    86|     (hf2 : ∀ u ∈ Λ, IsHalf (cA D e) u → heisO ψ S T u f = f) :
    87|     ∃ κ : (WO S T → ℂ) →ₗ[ℂ] ℂ, κ f = 1 ∧ ∀ y, IsHalf e y → 0 ≤ κ (heisO ψ S T y f) := by
    88|   have he' := isSplitIdem_conj he
    89|   have h : f ∉ Submodule.span ℂ {x | ∃ y, IsHalf e y ∧ y ∉ Λ ∧ x = heisO ψ S T y f} := by
    90|     refine notMem_span_of_commute
    91|       {g | ∃ l ∈ Λ, ∃ z : ℂ, IsHalf (cA D e) l ∧ z ≠ 1 ∧ g = heisL ψ S T l - z • 1} ?_ _ ?_ f ?_
```

```lean
Development/AbelianVarietyTheory/Proofs/SatakeParameters/ExistsInvariantForm.lean: 324 lines; showing 125-182
   129| theorem exists_invariant_form' {Λ : AddSubgroup (WO S T)} {e : AE D} (he : IsSplitIdem D e)
   130|     (hd : ∀ y, IsHalf e y → y ∉ Λ → ∃ l ∈ Λ, IsHalf (cA D e) l ∧ ψ (symplO S T l y) ≠ 1)
   131|     {f : WO S T → ℂ} (hf0 : f ≠ 0) (hf1 : ∀ u ∈ Λ, IsHalf e u → heisO ψ S T u f = f)
   132|     (hf2 : ∀ u ∈ Λ, IsHalf (cA D e) u → heisO ψ S T u f = f) :
   133|     ∃ ℓ : (WO S T → ℂ) →ₗ[ℂ] ℂ, ℓ f ≠ 0 ∧
   134|       ∀ y, IsHalf e y → ∀ φ, IsThetaFunO ψ S T φ → ℓ (heisO ψ S T y φ) = ℓ φ := by
   135|   obtain ⟨κ, hκ1, hκ⟩ := exists_count_form' he hd hf0 hf1 hf2
   136|   have h : f ∉ Submodule.span ℂ
   137|       {x | ∃ y φ, IsHalf e y ∧ IsThetaFunO ψ S T φ ∧ x = heisO ψ S T y φ - φ} := by
   138|     refine notMem_span_of_commute
   139|       {g | ∃ (y : WO S T) (N : ℕ), IsHalf e y ∧ g = ∑ k ∈ Finset.range (N + 1), heisL ψ S T (k • y)} ?_ _ ?_ f ?_
```

- **Fix applied**: Replaced the inaccurate parenthetical in Step 1 of `res:P6.S7.R15.L3` with the explicit two-stage commuting-operator separation proof matching `GlobalTheory.SplitHecke.exists_count_form'` and `GlobalTheory.SplitHecke.exists_invariant_form'`, keeping `\LeanRef` pointers to `exists_count_form'`, `exists_invariant_form'`, and `om_eq_smul_sum`.

### Finding 2 — `res:P6.S7.R15.L6` (Step 2) — severity: `major`
- **Issue**: In Step 2 of the proof of `res:P6.S7.R15.L6` (`P6_S7_b.tex:543`), the sentence `The places of \mathrm{loc}(\mathfrak t) are split over \Ep and lie over pairwise distinct places of \Ep (\LeanRef{GlobalTheory.FunObj.Good.locGrid_isGood})` cites the wrong Lean declaration. `GlobalTheory.FunObj.Good.locGrid_isGood` states local grid goodness and injectivity of $w \mapsto w|_{\Ep}$ (assuming `hde` and `hc`), NOT the existence of split idempotents at $w\in\mathrm{loc}(\mathfrak t)$. In `GlobalTheory.RowKFix.LocProd.om_vac`, those two hypotheses of `res:P6.S7.R15.L3` are supplied by `GlobalTheory.RowVacScalar.isIdemAt_idemAt` and `GlobalTheory.FunObj.Good.under_injOn`:

```lean
[theorem] GlobalTheory.FunObj.Good.locGrid_isGood  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ValuationLeOneOfMem.lean:351-357, dom=1)
   351| theorem locGrid_isGood {D : D7} {T : Type} {L : LevCh D T} {sc : Consts} {μ₀ : T} (hL : L.Is μ₀) (G : GridData L sc)
   352|     (W : G.Weil) (t : T) (hde : Nat.Coprime D.host.pde (D.host.QS * D.host.q) ∧ Nat.Coprime D.host.pde' (D.host.QS * D.host.q))
   353|     (hc : ∀ P ∈ L.Q t, ((Ideal.absNorm D.host.ccK : ℕ) : 𝓞 D.host.E) ∉ P.asIdeal) :
   354|     (∀ w ∈ locPl G t, (locGrid G t w).IsGood (unifAt w) (psiAt W w) (depthAt G w)) ∧
   355|       Set.InjOn (fun w : Pl D.host.E => w.under (𝓞 D.host.F)) (locPl G t) :=
   356|   ⟨fun _ hw => isGood_of_notMem hL W hw (badInt_notMem hL hde hc hw), under_injOn hL G t⟩
```

```lean
[theorem] GlobalTheory.RowVacScalar.isIdemAt_idemAt  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/GridStandardVacuumScalarEqProdLocalPlaces.lean:24-34, dom=1)
    24| theorem isIdemAt_idemAt {μ₀ : T} (hL : L.Is μ₀) (G : GridData L sc) (t : T) {w : Pl D.host.E} (hw : w ∈ locPl G t) :
    25|     Formalism.L2.NTheta.IsIdemAt (idemAt w) w
```

```lean
[theorem] GlobalTheory.FunObj.Good.under_injOn  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ValuationLeOneOfMem.lean:241-250, dom=1)
   241| theorem under_injOn {μ₀ : T} (hL : L.Is μ₀) (G : GridData L sc) (t : T) :
   242|     Set.InjOn (fun w : Pl D.host.E => w.under (𝓞 D.host.F)) (locPl G t)
```

```lean
[theorem] GlobalTheory.RowKFix.LocProd.om_vac  (Development/AbelianVarietyTheory/Proofs/TwistedOperators/LastRowInnerVertexVacuaScaledLocalProduct.lean:210-225, dom=1)
   221|   exact GlobalTheory.LatStabScalar.om_eq_prod_splitFac (W.om_is _ hp) (sd i hi.le) (sd (i + 1) hi) (locPl G t)
   222|     (fun w hw => isIdemAt_idemAt hL G t hw) (Good.under_injOn hL G t) hunr g hg.1 h hh.1
```

- **Fix applied**: Replaced the inaccurate `\LeanRef` in Step 2 of `res:P6.S7.R15.L6` with explicit statements and pointers `\LeanRef{GlobalTheory.RowVacScalar.isIdemAt_idemAt}` (split idempotents $e_w$ at every $w\in\mathrm{loc}(\mathfrak t)$) and `\LeanRef{GlobalTheory.FunObj.Good.under_injOn}` (pairwise distinct restrictions $w|_{\Ep}$).

### Finding 3 — Notation paragraph before `res:P6.S7.R15.L3` — severity: `minor`
- **Issue**: The notation paragraph (`P6_S7_b.tex:447-454`) explicitly defined "conductor at most $n$" for multiplicative characters $\nu\colon k^\times\to\C^\times$, but left "conductor $1$" for an additive character $\psi_k\colon k\to\C^1$ (used in `res:P6.S7.R15.L4` and `res:P6.S7.R15.L5`) undefined:

```lean
[def] GlobalTheory.SplitWeil.HasConductor  (Development/AbelianVarietyTheory/Definitions/Foundations/MatrixMeasurableSpace.lean:33-35, dom=1)
    33| def HasConductor (ψ : AddChar k Circle) (c : kˣ) : Prop :=
    34|   ∀ x : k, (∀ y : k, valuation k y ≤ valuation k x → ψ y = 1) ↔ valuation k x ≤ valuation k (c : k)
```

- **Fix applied**: Added the explicit definition matching `GlobalTheory.SplitWeil.HasConductor` to the notation paragraph before `res:P6.S7.R15.L3`: an additive character $\psi_k\colon k\to\C^1$ has *conductor $1$* if $\{x\in k:\psi_k(y)=1\text{ for all }\abs y\le\abs x\}=\cO_k$ (i.e., trivial on $\cO_k$ and non-trivial on $\varpi^{-1}\cO_k$).

### Other checks (clean)
- `res:P6.S7.R15.L3` Step 2: classical stability of self-dual lattice vacua at odd non-split unramified places is properly cited to M\oe glin--Vign\'eras--Waldspurger (LNM 1291, Ch. 2, \S II) and Kudla (Israel J. Math. 87, 1994, \S3), with Appendix A.5 entry proposed in `P6_S7_b.closure.md`, and the internal Lean reduction via `res:A.5.26`(b),(c) and `GlobalTheory.VacInert.exists_unit_root` / `fixesVacAt_of_unram` verified line-by-line.
- `res:P6.S7.R15.L4` (all 4 steps), `res:P6.S7.R15.L5` (all steps), `res:P6.S7.R15.L6` (Steps 1, 3, 4, and the rest of Step 2), and `res:P6.S7.R15` (part (d) assembly via `RowInv.inv_of` and `RowInv.main`): all formulas, matrix signs/transposes, edge-factor cancellations, `\cref` citations, and `\LeanRef` pointers verified against Lean proof bodies.
- Build `P6_S7_b_g`: OK, 46 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines, 0 overfull boxes > 10pt (max 9pt), 0 non-ASCII bytes, CRLF preserved (610 lines); 0 dangling references to deleted `res:P6.S7.R15.Ledger` in non-generated section files.

## LEDGER REMARKS

none

## CHANGED OR ADDED RESULTS

- `res:P6.S7.R15.L3` (added in Pass 3; proof Step 1 repaired by referee)
- `res:P6.S7.R15.L4` (added in Pass 3)
- `res:P6.S7.R15.L5` (added in Pass 3)
- `res:P6.S7.R15.L6` (added in Pass 3; proof Step 2 `\LeanRef` repaired by referee)

## CHANGED BY THE REFEREE

none

## REQUESTS TO OTHER FILES

- `P16_S15.tex` (generated Ledger table): remove the row for `\cref{res:P6.S7.R15.Ledger}` (`P6_S7_b`), now resolved and deleted (0 dangling references in non-generated `P*.tex` files).
- `label_index.tsv` (generated index): remove `res:P6.S7.R15.Ledger`; add `res:P6.S7.R15.L3`, `res:P6.S7.R15.L4`, `res:P6.S7.R15.L5`, `res:P6.S7.R15.L6` (all `P6_S7_b`, `lemma`).
- `P15_S5.tex` (Appendix A.5): consider adding the proposed classical entry for stability of self-dual lattice vacua at odd non-split unramified places (from `P6_S7_b.closure.md`), currently cited inline to MVW Ch. 2 \S II and Kudla 1994 \S3 in Step 2 of `res:P6.S7.R15.L3`.
- `P6_S7_c.tex` (`res:P6.S7.R18.Ledger` item (E1)): the 14th clause of `lastRowLatticesGoodPosition_large_depth` (`lastRowChars_unramified_off_tensorPlaces`) is now proved in Step 1 of `res:P6.S7.R15.L6` with thresholds $C_{F0}=x_0=0$.
