# Stage C Independent Blind-Unfolding Referee Report: `P6_S7_a`

Independent blind-unfolding referee audit (Rule 6) of the Stage C edits to `E:/Riemann Hypothesis/paper/tex/sections/P6_S7_a.tex`.
Private blind Lean unfolding notes were written strictly prior to reading `P6_S7_a.tex`, `P6_S7_a.stageC.md`, or the Stage C section of `P6_S7_a.evidence.md`, at:
`E:/Riemann Hypothesis/paper/tex/build/scratch_ref_stageC_P6_S7_a/blind_lean_notes.md`.

Integrity check (`before_stageC/P6_S7_a.tex` vs current `sections/P6_S7_a.tex`):
- `0` deleted non-Ledger labels (`0` deleted labels total; `1` added label `res:P6.S7.R01.L1`).
- `0` lost `\Origin` lines (`23 -> 24`), `0` lost `\Lean` lines (`23 -> 24`).
- `0` Ledger remarks before and after (`0` disguised outlines; no Ledger restoration needed).
- `0` non-ASCII bytes; `808/808` CRLF lines preserved; `73/73` unique `\cref` targets valid; `11/11` unique `\LeanRef` targets in lines 115–170 verified in the Lean DB.

---

## STATEMENT AUDIT

Verdicts describe the Stage C writer's text **before** referee repairs.

| Label | Kind | Pre-repair Verdict | Summary of Findings & Repair |
|---|---|---|---|
| `res:P6.S7.R01.L1` | lemma (added) | `DEVIATION` | All hypotheses, quantifiers, totality conventions (`max(..., 0)`, `c_v = 2` for `v ≠ v_0`, `s = 0` allowed in Lean vs `s ≥ 1` in `res:P13.S5.R05.D2`~(c)), indices (`0 ≤ i, j < m`, `j + 1`, `m - i`), conjugate CM type $\Phi = \overline{(\iota_\rho)}$, factor of $2$ in `CMVal.HasInf`, and conclusions match Lean (`isValChar_nu`, `isValChar_twist`, `expAt_div`, `expIn_condF`, `kap_add`, `gap_le`, `e_add_v`, `Chars.basePlace_not_mem_chiGridBadPlaces`, `kap`, `condF`, `condExp`, `CMVal.IsValChar`, `TypeValues.inf_eq_one`). **Two minor statement defects found and repaired in place:** (1) Part (b) wrote `one has $\kappa^{(s)}_{c_{\rm g},\rho}(i,j)>0$ and $\kappa^{(s)}_{c_{\rm g},\rho}(i,j)+s=\kappa_{c_{\rm g},\rho}(i,j)$ (in particular $\kappa_{c_{\rm g},\rho}(i,j)\ge\mathfrak g_{c_{\rm g}}+1>\mathrm{hr}_{ij}$)`, inverting the direction of implication (`κ^{(s)} > 0` for `0 ≤ s ≤ hr_{ij}` does not imply `κ ≥ g + 1`; rather `κ ≥ g + 1 > hr_{ij}` is the stronger inequality implying `κ^{(s)} > 0` and `κ^{(s)} + s = κ`, and Lean's `gap_le` records `≥ g`). Repaired to state `$\kappa_{c_{\rm g},\rho}(i,j)\ge\mathfrak g_{c_{\rm g}}+1>\mathrm{hr}_{ij}$, and hence $\kappa^{(s)}_{c_{\rm g},\rho}(i,j)>0$ and $\kappa^{(s)}_{c_{\rm g},\rho}(i,j)+s=\kappa_{c_{\rm g},\rho}(i,j)$`. (2) Part (d) placed `--- and in particular for each of the three characters $\chi\in\{\nu_{\mathfrak t_0,i,j},\nu_{\mathfrak t_0,i,j}\delta,\nu_{\mathfrak t_0,i,j}\delta'\}$ ---` inside the universal quantifier over $\xi$, binding $\chi$ before $\chi=\nu_{\mathfrak t_0,i,j}\xi$. Repaired by moving the specialization to a closing sentence ("In particular, this holds for each of the three characters $\nu_{\mathfrak t_0,i,j}$, $\nu_{\mathfrak t_0,i,j}\delta$, $\nu_{\mathfrak t_0,i,j}\delta'$ (taking $\xi\in\{1,\delta,\delta'\}$)."). |
| `res:P6.S7.R01.rem` | remark (changed) | `EXACT` | Every claim verified verbatim against Lean (`GlobalTheory.SqTop.FieldDat`, `GlobalTheory.SqTop.fieldDat`, `GlobalTheory.SqTop.lNe_of_functionalEquation`, `GlobalTheory.FunObj.SqNum.Model.isValChar_nu`, `GlobalTheory.Published.HeckeFunctionalEquationAbs`, `GlobalTheory.HeckeStrip.completedLBoundedInStrips`, `GlobalTheory.LValNe.exists_heckeL`, `GlobalTheory.CMVal.IsHeckeL.ne_zero_nat`, `IsFieldData`) and against `res:P13.S5.R05.L22` and `res:P6.S7.R01.L1`. No defect. |

Also audited non-statement Stage C edits in `(N2)` (definitions of `level ≤ h`, `tame`, `conductor exponent h`), `(N3)` (`Q_pl` = `IsTwistPlaces`, `Q_ram`, `Places` `(P1)`–`(P4)` including `levelPlace_ne_basePlace`, `Chars.wild`, base conductor ideal $\mathfrak f_G$, and all `\cref` pointers to `res:P6.S6.R08.D1`, `res:P6.S6.R08.D2`, `res:P4.S3.R11d`, `res:P6.S7.R01.L1`), and Step 3 of `res:P6.S7.R01` (`(i)`–`(v)` labels preserved as cited by `P13_S5_a.tex:810`). All match Lean and the target sections accurately.

Counts (pre-repair): `results_audited = 2`, `exact = 1`, `deviations = 1`, `wrong = 0`, `not_checked = 0`, `statements_corrected = 1`.

---

## PROOF REVIEW

- **Blockers:** `0`
- **Majors:** `0`
- **Minors:** `3` (all repaired in place)

1. **`res:P6.S7.R01.L1` (proof of (a)–(d)):** Complete, self-contained mathematical proof following the Lean proofs of `Chars.basePlace_not_mem_chiGridBadPlaces`, `expIn_condF`, `e_add_v`, `gap_le`, `kap_add`, `expAt_div`, `TypeValues.inf_eq_one`, `isValChar_twist`, and `isValChar_nu` without gaps or hidden outlines.
   - **Minor 1 (proof of (b), line 129 — repaired):** Attached `\LeanRef{GlobalTheory.FunObj.SqNum.Model.gap_le}` directly to `$\kappa_{c_{\rm g},\rho}(i,j)\ge\mathfrak g+1$`, whereas Lean's `gap_le` literally proves `(gap D C : ℤ) ≤ (num D C τ).e (j + 1) + cen D C τ (D.R.m - i)` (`≥ g`). Clarified to `$\ge\mathfrak g+1$ (in particular $\ge\mathfrak g$, formalized as \LeanRef{...gap_le})`.
   - **Minor 2 (proof of (d), line 133 — repaired):** Statement (d) invokes `res:P13.S5.R05.D2`~(c) ("valuation character"), whose standing preamble requires both "$E$ is a CM field" and "$\Phi$ is a CM type of $E$", while proof (d) only cited `res:P2.S1.R05`~(d) for "$E$ is a CM field". Added the one-clause justification that $\Phi$ is a CM type of $E$ by `res:P2.S1.R05`~(e) (as $(\iota_\rho)_{\rho\in\mathsf T}$ enumerates $\Phi_E$ and $\Phi=(\overline{\iota_\rho})$ enumerates its conjugate; `\LeanRef{GlobalTheory.SqTop.FieldDatPf.isCMType_cmPhi}`).
   - **Minor 3 (proof of (d), line 137 — repaired):** For the specialization $\xi = 1$, spelled out all four hypotheses explicitly ("trivial everywhere, hence of order $1$, trivial on $\A_{\Ep}^\times$, tame and unramified everywhere").
2. **`res:P6.S7.R01` (Step 3 update):** Preserves `(i)`–`(v)` cleanly and cites `res:P6.S7.R01.L1`~(b) and ~(d) accurately (including `s = 0` for the infinity type `2κ`). No defect.
3. **`res:P6.S7.R01.rem`:** Non-proof remark; all formalization statements and cross-references verified accurate.

---

## CHANGED OR ADDED RESULTS

- `res:P6.S7.R01.L1` (added in Stage C; statement and proof polished in place by referee)
- `res:P6.S7.R01.rem` (changed in Stage C; verified exact, no further edits needed)

---

## VERBATIM LEAN EVIDENCE (`rhq.py`)

```lean
[theorem] GlobalTheory.FunObj.SqNum.Model.isValChar_nu  (Development/AbelianVarietyTheory/Definitions/Divisors/IsValCharTwist.lean:189-206, dom=2)
   189| theorem isValChar_nu {μ₀ : T} (hL : L.Is μ₀) (G : GridData L sc) (i j : Fin D.R.m) {s : ℕ} (hs : s ≤ halfRank D i j) :
   190|     GlobalTheory.CMVal.IsValChar (cmPhi D) s (kap D sc.cGap i j s) (condF G.pl) ∅ (nuH G μ₀ i j) ∧
   191|       ∀ c, GlobalTheory.CMVal.IsValChar (cmPhi D) s (kap D sc.cGap i j s) (condF G.pl) ∅ (nuH G μ₀ i j * delOf L c)

[theorem] GlobalTheory.FunObj.SqNum.Model.isValChar_twist  (Development/AbelianVarietyTheory/Definitions/Divisors/IsValCharTwist.lean:135-188, dom=1)
   135| theorem isValChar_twist {μ₀ : T} (hL : L.Is μ₀) (G : GridData L sc) (i j : Fin D.R.m) {s : ℕ} (hs : s ≤ halfRank D i j)
   136|     {ξ : HChar D.host.E} (hf : ∃ n, 0 < n ∧ ξ.OrderDvd n) (htr : ξ.TrivOn D.host.F) (ht : ∀ P, ξ.TameAt P)
   137|     (hu : ∀ P : HeightOneSpectrum (𝓞 D.host.E), P.under (𝓞 D.host.F) ∉ S1 D → ξ.UnrAt P) :
   138|     GlobalTheory.CMVal.IsValChar (cmPhi D) s (kap D sc.cGap i j s) (condF G.pl) ∅ (nuH G μ₀ i j * ξ)

[theorem] GlobalTheory.FunObj.SqNum.Model.expAt_div  (Development/AbelianVarietyTheory/Definitions/Divisors/IsValCharTwist.lean:107-134, dom=1)
   107| theorem expAt_div (G : GridData L sc) {k : ℕ} (h1 : 1 ≤ k) (h2 : k ≤ D.R.m) {θ : HChar D.host.E} (ht : ∀ P, θ.TameAt P)
   108|     (hu : ∀ P : HeightOneSpectrum (𝓞 D.host.E), P.under (𝓞 D.host.F) ∉ S1 D → θ.UnrAt P)
   109|     (P : HeightOneSpectrum (𝓞 D.host.E)) :
   110|     GlobalTheory.CMVal.ExpAt (θ / G.ch.chiH k) P (GlobalTheory.CMVal.expIn (condF G.pl) (P.under (𝓞 D.host.F)))

[theorem] GlobalTheory.FunObj.SqNum.Model.expIn_condF  (Development/AbelianVarietyTheory/Definitions/Divisors/IsValCharTwist.lean:87-102, dom=1)
    87| theorem expIn_condF (P : Places L) (v : HeightOneSpectrum (𝓞 D.host.F)) :
    88|     GlobalTheory.CMVal.expIn (condF P) v = if v ∈ P.S0 then condExp P v else 0

[theorem] GlobalTheory.FunObj.SqNum.Model.kap_add  (Development/AbelianVarietyTheory/Definitions/Divisors/IsValCharTwist.lean:67-82, dom=1)
    67| theorem kap_add (C : ℝ) (i j : Fin D.R.m) (τ : D.what₂.Tau) {s : ℕ} (hs : s ≤ halfRank D i j) :
    68|     (kap D C i j s τ : ℤ) + s = (num D C τ).e (j + 1) + cen D C τ (D.R.m - i) ∧ 0 < kap D C i j s τ

[theorem] GlobalTheory.FunObj.SqNum.Model.gap_le  (Development/AbelianVarietyTheory/Definitions/Divisors/IsValCharTwist.lean:44-66, dom=2)
    44| theorem gap_le (C : ℝ) (i j : Fin D.R.m) (τ : D.what₂.Tau) :
    45|     (gap D C : ℤ) ≤ (num D C τ).e (j + 1) + cen D C τ (D.R.m - i)

[theorem] GlobalTheory.FunObj.SqNum.Model.e_add_v  (Development/AbelianVarietyTheory/Definitions/Divisors/IsValCharTwist.lean:17-43, dom=1)
    17| theorem e_add_v (τ : D.what₂.Tau) (j : Fin D.R.m) :
    18|     0 < (D.hc τ).e j + (D.hc τ).v ⟨0, by have := D.R.m_add_three_le_k; omega⟩

[theorem] GlobalTheory.ChiGrid.Chars.basePlace_not_mem_chiGridBadPlaces  (Development/AbelianVarietyTheory/Definitions/Divisors/BasePlaceNotMemChiGridBadPlaces.lean:141-145, outside-cone)
   141| theorem Chars.basePlace_not_mem_chiGridBadPlaces {L : LevCh D T} {P : Places L} {C : ℝ} (X : Chars P C) : P.v0 ∉ S1 D

[def] GlobalTheory.FunObj.SqNum.kap  (Development/AbelianVarietyTheory/Definitions/Divisors/FinitePrimesUnder.lean:190-191, dom=1)
   190| def kap (C : ℝ) (i j s : ℕ) (τ : D.what₂.Tau) : ℕ := ((num D C τ).e (j + 1) + cen D C τ (D.R.m - i) - s).toNat

[def] GlobalTheory.FunObj.SqNum.condExp  (Development/AbelianVarietyTheory/Definitions/Divisors/FinitePrimesUnder.lean:212-213, dom=1)
   212| def condExp (P : Places L) (v : HeightOneSpectrum (𝓞 D.host.F)) : ℕ := if v = P.v0 then 1 else 2

[def] GlobalTheory.FunObj.SqNum.condF  (Development/AbelianVarietyTheory/Definitions/Divisors/FinitePrimesUnder.lean:214-216, dom=1)
   214| def condF (P : Places L) : Ideal (GlobalTheory.CMVal.OF D.host.E) :=
   215|   (∏ v ∈ P.S0, v.asIdeal ^ condExp P v : Ideal (𝓞 D.host.F))

[def] GlobalTheory.CMVal.IsValChar  (Development/AbelianVarietyTheory/Definitions/Divisors/IsFinSetSplitPlacesCoprimeConductor.lean:34-39, dom=1)
    34| def IsValChar {I : Type} [Fintype I] (φ : I → E →+* ℂ) (s : ℕ) (κ : I → ℕ) (𝔣 : Ideal (OF E))
    35|     (Q : Finset (HeightOneSpectrum (OF E))) (χ : HChar E) : Prop :=
    36|   IsUnitary χ ∧ TrivOnF χ ∧ HasInf χ φ (fun i => (κ i : ℤ) + s) ∧
    37|     ∀ (v : HeightOneSpectrum (OF E)) (P : HeightOneSpectrum (𝓞 E)), Over P v →
    38|       (v ∈ Q → LevelLe χ P 1) ∧ (v ∉ Q → ExpAt χ P (expIn 𝔣 v))

[theorem] GlobalTheory.TypeValues.inf_eq_one  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/IntValuationEqOfMem.lean:20-37, dom=1)
    20| theorem inf_eq_one [IsTotallyComplex L] (χ : HChar L) {n : ℕ} (hn : 0 < n) (h : χ.OrderDvd n) (k : Lˣ) : χ.inf k = 1

[theorem] GlobalTheory.SqTop.FieldDatPf.isCMType_cmPhi  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/NatCastMemBelow.lean:138-149, dom=1)
   138| theorem isCMType_cmPhi (D : D7) : IsCMType (cmPhi D) ∧ ∀ τ τ', cmPhi D τ D.host.sqrtMinusD = cmPhi D τ' D.host.sqrtMinusD

[theorem] GlobalTheory.SqTop.fieldDat  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/NatCastMemBelow.lean:154-163, dom=6)
   154| theorem fieldDat : FieldDat

[theorem] GlobalTheory.SqTop.lNe_of_functionalEquation  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/SquareBottomHalfRankDiffLeHalfRank.lean:171-181, dom=10)
   171| theorem lNe_of_functionalEquation :
   172|     GlobalTheory.Published.HeckeFunctionalEquationAbs → GlobalTheory.IndefiniteRowSideFullHecke.CompletedLStripBounds.CompletedLBoundedInStrips → FieldDat → LNe

[theorem] GlobalTheory.CMVal.IsHeckeL.ne_zero_nat  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/HeckeLNeZeroNat.lean:10-21)
    10| theorem IsHeckeL.ne_zero_nat {E : Type} [Field E] [NumberField E] {χ : HChar E} {Λ : ℂ → ℂ} (hu : IsUnitary χ)
    11|     (hΛ : IsHeckeL χ Λ) {s : ℕ} (hs : 1 ≤ s) : Λ s ≠ 0
```

## COMPILE VERIFICATION

Command:
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P6_S7_a.tex" --name P6_S7_a_stCref`

Result: `OK`, `pages=63`, `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt (max `9pt`), `0` `Missing character:` lines in `E:/Riemann Hypothesis/paper/tex/build/P6_S7_a_stCref/main.log`, `0` non-ASCII bytes in `P6_S7_a.tex`, `808/808` CRLF lines preserved.
