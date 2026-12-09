# Pass 3 Referee Report: `P6_S5_b`

Independent blind-unfolding referee audit of Pass 3 on `E:/Riemann Hypothesis/paper/tex/sections/P6_S5_b.tex` (6 Dec 2026). Blind Lean unfolding notes written to `paper/tex/build/scratch_ref3_P6_S5_b/blind_lean_notes.md` strictly before reading `P6_S5_b.tex`, `P6_S5_b.closure.md`, or the `CLOSURE (PASS 3)` section of `P6_S5_b.evidence.md`.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P6.S5.R11` | `GlobalTheory.LowRow.AdelC` | `EXACT` | Matches `GlobalTheory.LowRow.AdelC` and proves the strictly stronger form of `GlobalTheory.T.adelC_of_parameter_choice_stdV` omitting the unused published hypothesis `GlobalTheory.Published.SiegelWeilUnitaryConvergent` (`_hSWc` in `GlobalTheory.LowRowAdel.adelC_of_siegelWeil_of_doubling_alt`); all fields of `AdelC` and all six core law groups of `GlobalTheory.Hk3.Core` (now unfolded in `res:P6.S4.R05.D1`, `res:P6.S4.R05.D2`~(G1),~(G2a)--(G2e)) match. | None to statement (minor notation typo in proof Step 3 fixed; see Proof Review). |
| `res:P6.S5.R12` | `GlobalTheory.BigTop.LambdaLowerBound₂` | `WRONG` | Line 474 reversed the divisibility in `GlobalTheory.BigTop.FamHyp`: printed "the divisibility of $D_\Gamma$ by Minkowski's bound" ($\mathrm{minkM}\mid D_\Gamma$) instead of `DGam ∣ minkM (2 * f * N_m)` ($D_\Gamma$ eventually divides Minkowski's number $M(2fN_m)$). (Note: omitting unused `SiegelWeilUnitaryConvergent` and asserting the proved intermediate inequality $\ell_j\le\mathrm{lowB}_j$ are harmless stronger-form additions.) | Repaired line 474 in place to "that eventually $D_\Gamma(u)$ divides Minkowski's number $M(2fN_m)$ for every word $u$". |

Note: the other two labels in the Pass 3 diff union (`rem:P6.S5.R11.ledger` and `rem:P6.S5.R12.ledger`) are non-Lean `[Note]` remarks (converted from `[Ledger]` in Pass 3) and are audited under Proof Review and Ledger Remarks below.

### Verbatim `rhq.py` evidence for `WRONG` (`res:P6.S5.R12`)

```lean
[def] GlobalTheory.BigTop.LambdaLowerBound₂  (Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/Realised.lean:126-126, dom=1)
   126| def LambdaLowerBound₂ : Prop := Closed FamHyp fun Fm CH => _root_.GlobalTheory.BigTop.EventuallyAtPoints Fm fun _ _ _ p => ∀ C, (p.S true).L6 (p.N C CH)
```

```lean
[def] GlobalTheory.BigTop.FamHyp  (Development/AbelianVarietyTheory/Definitions/Divisors/TupleReadBaseTupleEqFamily.lean:503-508, dom=1)
   503| def FamHyp : FamClass := fun Fm =>
   504|   PageFix Fm ∧ PageWin Fm ∧ Formalism.MainNotions.DIV.Align.SmallFirstModulusBelowScale Fm ∧ TameDistinctF Fm ∧ ChosenWall Fm ∧
   505|     (∃ x0 : ℝ, ∀ x ≥ x0, ∀ (i : Fm.Ix x) u,
   506|       ((Fm.D x i).mem u).C.DGam ∣ minkM (2 * (Fm.D x i).R.f * (Fm.D x i).R.N (Fm.D x i).R.m)) ∧ BoxesF Fm ∧ QDRowsF Fm ∧ Fm.CYL ≤ 9 ∧ Formalism.MainNotions.Pk.DGamSmooth Fm ∧ TwGood Fm ∧
   507|     (∃ CH : ℝ, ChosenE Fm 3 CH) ∧ TuSize Fm ∧ DGamSize Fm
```

```lean
[abbrev] Formalism.BasicNotions.minkM  (Formalism/LocalRingCardinality/DataMink.lean:6-7, dom=1)
     6| abbrev minkM (n : ℕ) : ℕ := Formalism.HermitianLatticeCounting.S6.minkowskiM n
```

## PROOF REVIEW

### Finding 1
- **Unit**: `res:P6.S5.R12` (statement, line 474)
- **Severity**: `blocker`
- **Issue**: Reversed divisibility in defining the family class $\mathcal C_{\rm hyp}$ (`GlobalTheory.BigTop.FamHyp`): printed `"the divisibility of $D_\Gamma$ by Minkowski's bound"`, whereas Lean has `((Fm.D x i).mem u).C.DGam ∣ minkM (2 * (Fm.D x i).R.f * (Fm.D x i).R.N (Fm.D x i).R.m)` (verbatim above). Correcting the statement does not affect the proof, because `Formalism.MainNotions.DIV.closed_Csz_ge` holds on every `FamClass`.
- **Fix applied**: Replaced `"the divisibility of $D_\Gamma$ by Minkowski's bound"` with `"that eventually $D_\Gamma(u)$ divides Minkowski's number $M(2fN_m)$ for every word $u$"` in `P6_S5_b.tex`.

### Finding 2
- **Unit**: `res:P6.S5.R12` (proof, Step `(O2)` clause `(G2)(c)`, line 513)
- **Severity**: `major`
- **Issue**: Pass 3 changed `"for some conjugate datum"` to `"for some (indeed every) conjugate datum"` in `(G2)(c)`. However, `(G2)(b)` defines "conjugate datum" as a lift datum in the setting of `res:P6.S5.R11` (which only requires `IsConjChars`, constraining finite-place `twVal` via `IsGalConj` and not archimedean infinity exponents or everywhere-unramifiedness of $\eta'$), whereas `ConjAt` in Lean quantifies universally over `IsConjDatum` (`ChiAt ∧ IsEtaConj ∧ IsConjForms ∧ IsConjLift`, defined in `res:P14.S4.D06.L3`~(c)):
```lean
[def] GlobalTheory.IndefiniteRowSideFullHecke.WeilGramSignature.IsConjDatum  (Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilGramSignature.lean:97-100)
    97| def IsConjDatum (c₀ : VsV D i D.what₂.LL →ₛₗ[D.what₂.embLL] (R.cV i).W) (μ' η' : (AE D)ˣ →* Circle) (c : CoefA (Vc D i))
    98|     (c₁ : VsV D i D.what₂.LL →ₛₗ[σ] c.W) (H : HMod (Bridge.Gf (Vc D i) → c.W)) (j : A.fam.amb.FL i A.μ0 →ₛₗ[σ] H.H)
    99|     (th : H.H →ₗ[ℂ] (R.HW i σ).H) : Prop :=
   100|   ChiAt R i σ μ' ∧ IsEtaConj σ R.eta η' ∧ IsConjForms R i σ c₀ c c₁ H j ∧ IsConjLift R i σ μ' η' c H th
```
```lean
[def] GlobalTheory.IndefiniteRowSideFullHecke.WeilGramSignature.ConjAt  (Development/AbelianVarietyTheory/BlockTheory/DivisorBase/WeilGramSignature.lean:137-145, dom=1)
   137| def ConjAt (ph : ℂ) (c₀ : VsV D i D.what₂.LL →ₛₗ[D.what₂.embLL] (R.cV i).W) : Prop :=
   138|   logHookSum i (lab σ) = logHookSum i id ∧
   139|   (∃ μ' η' c c₁ H j th, IsConjDatum R i σ c₀ μ' η' c c₁ H j th) ∧
   140|   ∃ (u : GA D (Wc D i) → ℂ) (U : (R.HW i σ).H ≃ₗᵢ[ℂ] (R.HW i σ).H) (z : G) (ζ : GA D (Wc D i)),
   141|     IsCompPhase R i σ u U ∧ (σ = sg0 D A → ∀ h, u h = 1) ∧ IsCentralShift R i σ z ζ ∧
   142|     ∀ μ' η' c c₁ H j th, IsConjDatum R i σ c₀ μ' η' c c₁ H j th →
   143|       HypConj R i σ μ' η' ∧ ∃ κ : ℂ, ‖κ‖ = 1 ∧
   144|         ∀ x y, IsRatLift R i ph x y → U ((R.FW i).j σ y) = κ • R.gW i σ z (th (j x))
```
```lean
[def] GlobalTheory.IndefiniteRowSideFullHecke.TwistedLevelValues.IsConjChars  (Development/AbelianVarietyTheory/BlockTheory/DivisorBase/TwistedLevelValues.lean:122-126)
   122| def IsConjChars (i : Fin D.R.m) (t : T) (s : ℂ ≃+* ℂ) (cμ cη : (AE D)ˣ →* Circle)
   123|     (m : ∀ PP : Pl D.host.E, (kP PP)ˣ →* ℂˣ) : Prop :=
   124|   ∃ μ' η' : Formalism.L2.Host.HChar D.host.E,
   125|     IsGalConj s 0 (R.C.mu0 i * R.xiH t) μ' ∧ IsGalConj s (1 / 2) R.C.eta η' ∧ ChrEq cμ μ' ∧ ChrEq cη η' ∧
   126|       ∀ PP : Pl D.host.E, PP ∈ R.Pg ∨ PP ∈ R.Q t → IsRes μ' PP (m PP)
```
  (Step `(O3)` only invokes the existential statement, so the rest of the proof was unaffected, but the universal parenthetical overclaimed.)
- **Fix applied**: Replaced `"for some (indeed every) conjugate datum"` with `"for some conjugate datum (indeed every conjugate datum of \cref{res:P14.S4.D06.L3}~(c))"` on line 513.

### Finding 3
- **Unit**: `res:P6.S5.R11` (proof, Step 3, line 405)
- **Severity**: `minor`
- **Issue**: Notation typo `$E^{S_\xi}(z)$` instead of `$\mathcal E^{S_\xi}(z)$` (inconsistent with lines 83, 263, 270, 280, 332, 422, 425, 427, 430).
- **Fix applied**: Replaced `$E^{S_\xi}(z)$` with `$\mathcal E^{S_\xi}(z)$` on line 405.

### Pass 3 closures, `\LeanRef` pointers, and cross-references verified (no defects)
- **`rem:P6.S5.R11.ledger` closure**: Verified `res:P6.S4.R05.D1` and `res:P6.S4.R05.D2`~(G1),~(G2a)--(G2e) in `P6_S4_b.tex` unfold `RealDat`, `Face`, and all six law groups of `GlobalTheory.Hk3.Core` to primitive notions (`P6_S4_b.tex` itself has 0 open Ledger remarks). Updating lines 54, 65 and converting `rem:P6.S5.R11.ledger` to a `[Note]` remark (retaining its label for `P14_S2_k.tex` and `P16_S15.tex`) is valid.
- **`rem:P6.S5.R12.ledger` closure & Step `(O2)`**: Verified every hypothesis (1)--(6) and $\mathrm{OM}(O_j;c_E(j,\sigma_{O_j}),1)$ of `res:P14.S4.D06.L7` against `GlobalTheory.LowRow.lamLow_closing_alt`, `GlobalTheory.LowRow.lamLow_of_weak`, `GlobalTheory.ConjRatLiftFive.conjRatLift5`, `P14_S4_a.tex` (`res:P14.S4.D06`, `L2`, `L3`, `L4`--`L7`, `rem:P14.S4.D06.L6.ledger`), `P14_S2_i.tex` (`res:P14.S2.R30ba`~(B7), `res:P14.S2.R30ba.D5`~(a),~(b)(i)), and `P14_S4_c.tex` (`res:P14.S4.R14b`~(P5)--(P7), `L5`). Confirmed no circularity (`res:P14.S4.D06.L4` uses `res:P14.S4.R14b.L5` and `res:P6.S5.R11.L4`, not `res:P6.S5.R12`), and confirmed the open non-base sub-engines of `res:P14.S4.D06.L6` are honestly tracked in `rem:P14.S4.D06.L6.ledger`.
- **All 5 new `\LeanRef` pointers checked via `rhq.py src`**:
  - `GlobalTheory.Core5.of_core` (`dom=1`, projection forgetting `chain`);
  - `GlobalTheory.GaloisDescent.exists_complex_ringEquiv_comp_eq` (`dom=1`, transcendence-basis extension to $\operatorname{Aut}(\C)$);
  - `GlobalTheory.LowForm.isConjChars_at_six` (`dom=3`, routine idele-to-`HChar` matching via `GlobalTheory.FiveClauseParts.parts_conj_five`, `dom=13`, bodies read);
  - `GlobalTheory.LowForm.isLevelVec_at_six` (`dom=1`, `Q_base` + empty `omegaQ` + `omegaG_triv`);
  - `GlobalTheory.LowForm.chr_at_six` (`dom=4`, matching conjugated level character via `s ∘ σ_0 = σ`).
  All 119 unique `\LeanRef` and 154 unique `\Lean` names in `P6_S5_b.tex` exist in the Lean DB; all 58 distinct `\cref`/`\Cref`/`\eqref` targets exist in `P6_S5_b.tex` or `label_index.tsv`.

## LEDGER REMARKS

none

(Both `rem:P6.S5.R11.ledger` and `rem:P6.S5.R12.ledger` are now non-Ledger `[Note]` remarks retaining their labels for `P14_S2_k.tex` and `P16_S15.tex`; `res:P6.S5.R08` "Per-lift ledger" is a numbered mathematical remark, not an open-gap Ledger.)

## CHANGED OR ADDED RESULTS

- `res:P6.S5.R11`
- `rem:P6.S5.R11.ledger`
- `res:P6.S5.R12`
- `rem:P6.S5.R12.ledger`

## CHANGED BY THE REFEREE

- `res:P6.S5.R12`

## REQUESTS TO OTHER FILES

- `P14_S2_k.tex` (`res:P14.S2.R31e.L6` line 354, `res:P14.S2.R31e.L16` line 389, `rem:P14.S2.R31e.L16.ledger` line 399, `rem:P14.S2.R31e.L1.ledger` line 443, `rem:P14.S2.R31e.L3.ledger` line 467) and `P16_S15.tex` (lines 57--58): update citations of `rem:P6.S5.R11.ledger` to `res:P6.S4.R05.D1` and `res:P6.S4.R05.D2`~(G1),~(G2a)--(G2e), and update citations of `rem:P6.S5.R12.ledger` to `res:P14.S4.D06.L7` and `rem:P14.S4.D06.L6.ledger`. Both labels remain defined on `[Note]` remarks in `P6_S5_b.tex`, so there are 0 dangling references.
