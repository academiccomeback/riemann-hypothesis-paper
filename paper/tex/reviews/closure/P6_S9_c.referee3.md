# Referee 3 Report: `P6_S9_c` (2026-12-06)

Independent blind-unfolding referee audit of Pass 3 on `E:/Riemann Hypothesis/paper/tex/sections/P6_S9_c.tex`.
Blind Lean unfolding notes: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref3_P6_S9_c/blind_lean_notes.md`.
Build after repairs (`P6_S9_c_g`): OK, 33 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `Missing character` lines, 9 overfull boxes > 10pt (max 31pt; 0 new), 0 non-ASCII characters.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| `res:P6.S9.R07.L6` | `GlobalTheory.RowEx.GridExPf.exists_places_of_cls` | `EXACT` | None: all hypotheses, every field of `Places L` (via `res:P6.S6.R08.D1`~(a)), `q0` (including non-emptiness / `sInf` totality note), `S1`, and `v0 ∉ S1` match Lean. | None. |
| `res:P6.S9.R07.L7` | `GlobalTheory.GridChars.nonempty_chars` | `DEVIATION` | Left the `Chars.chi_eq` compatibility clause (`ChrEq (chi i) (chiH i)`) implicit behind the undefined informal phrase "together with their circle-valued adelic versions on $(\A_{\Ep}\otimes_{\Ep}E)^\times$" (neither `res:P6.S6.R08`~(b) nor `res:P6.S6.R08.D1`~(b) defines it). Also states true, proved strengthenings: $\chi_l$ unitary (`exists_one` proves `IsUnitary`), trivial on all of $\A_{\Ep}^\times$ (stronger than `TrivOn F`), and trivial on $(\mathrm N(\mathfrak Q)-1)$-th roots of unity at all $\mathfrak Q$ above $S_1$ (stronger than `Chars.wild`). | Explicitly stated the continuous homomorphisms $\tilde\chi_1,\dots,\tilde\chi_m\colon(\A_{\Ep}\otimes_{\Ep}E)^\times\to S^1$, trivial on $E^\times$, satisfying $\tilde\chi_l(1+e(\gamma-1))=\chi_{l,\mathfrak Q}(\gamma)$ for every finite place $\mathfrak Q$ of $E$, place idempotent $e\in\A_{\Ep}\otimes_{\Ep}E$ at $\mathfrak Q$, and $\gamma\in E^\times$ with $1+e(\gamma-1)\in(\A_{\Ep}\otimes_{\Ep}E)^\times$. |
| `res:P6.S9.R07.L8` | `GlobalTheory.ChiGridModel.nonempty_vertices` | `DEVIATION` | `Vertices` requires `LSp.IsV` on all grid, core, and top nodes, which includes both `SigOK` (signature-compatibility, `res:P3.S4.R01a`~(a)) and `∀ τ : E →+* ℂ, X.sp.sig τ = (ν - q, q)` (all embeddings $\sigma\colon E\to\C$). The printed statement omitted "signature-compatible" and delegated to `res:P6.S6.R08.D1`~(c), which states the signature only for $\tau\in\Pl$ (leaving the statement strictly weaker than Lean, though true and proved in the full form in the proof). | Added "signature-compatible" (`res:P3.S4.R01a`~(a)) and specified that the prescribed signature in (V1)--(V3) holds at every embedding $\sigma\colon E\to\C$. |
| `res:P6.S9.R07.L9` | `GlobalTheory.ChiGridModel.nonempty_gridData_iff` | `WRONG` | Both (a) and (b) quantify over all $\mathrm{sc}=(c_{\rm g},c_{\rm D},b_0)\in\R^3$, including $b_0\le0$, where the depth formula $d(v_0)$ of `res:P6.S6.R08.D1`~(a) applies $\log$ to $b_0(r+1)g_0g_1p_{de}p'_{de}\abs{d_E}\le0$; under the paper's explicit convention (`P0_S2_a.tex`), $\log$ is defined on $(0,\infty)$ only unless the formalization's totality convention ($\log 0:=0$, $\log y:=\log\abs y$ for $y<0$) is stated with the result. Also inherited the `ChrEq` and `SigOK`/all-embeddings omissions from `res:P6.S6.R08.D1`~(b)--(c). | Explicitly stated the formalization's total logarithm convention ($\log 0:=0$ and $\log y:=\log\abs y$ for $y<0$) in `L9`~(a) and (b) when $b_0\le0$, and explicitly cross-referenced `res:P6.S9.R07.L7` and `res:P6.S9.R07.L8` for the full `Chars` and `Vertices` clauses of a grid datum. |

### Verbatim `rhq.py` evidence for DEVIATION and WRONG statements

#### `res:P6.S9.R07.L7` (`DEVIATION`)
```lean
[theorem] GlobalTheory.GridChars.nonempty_chars  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ExistsPrimeOfMemChiGridBadPlaces.lean:472-482, dom=5)
   472| theorem nonempty_chars : ∀ (D : D7) (T : Type) (L : LevCh D T) (P : Places L) (C : ℝ), P.v0 ∉ S1 D →
   473|     Nonempty (Chars P C)
```
```lean
Development/AbelianVarietyTheory/Definitions/Divisors/BasePlaceNotMemChiGridBadPlaces.lean:
   117| structure Chars {L : LevCh D T} (P : Places L) (C : ℝ) where
   118| 
   119|   chiH : ℕ → HChar D.host.E
   120| 
   121|   chi : ℕ → ((AE D)ˣ →* Circle)
   122| 
   123|   chi_eq : ∀ i, 1 ≤ i → i ≤ D.R.m → ChrEq (chi i) (chiH i)
   124| 
   125|   triv : ∀ i, 1 ≤ i → i ≤ D.R.m → (chiH i).TrivOn D.host.F
   126| 
   127|   inf : ∀ i, 1 ≤ i → i ≤ D.R.m → (chiH i).HasInf (embTau D) fun τ => 2 * cen D C τ i
   128| 
   129|   unr : ∀ i, 1 ≤ i → i ≤ D.R.m → ∀ PP : Pl D.host.E, PP.under (𝓞 D.host.F) ∉ P.S0 → (chiH i).UnrAt PP
   130| 
   131|   lev1 : ∀ i, 1 ≤ i → i ≤ D.R.m → ∀ PP : Pl D.host.E, PP.under (𝓞 D.host.F) ∈ S1 D →
   132|     (chiH i).LevelLe PP 2 ∧ ¬ (chiH i).LevelLe PP 1
   133| 
   134|   wild : ∀ i, 1 ≤ i → i ≤ D.R.m → ∀ PP : Pl D.host.E,
   135|     ((D.host.pde : ℕ) : 𝓞 D.host.E) ∈ PP.asIdeal ∨ ((D.host.pde' : ℕ) : 𝓞 D.host.E) ∈ PP.asIdeal →
   136|     ∀ x : (PP.adicCompletion D.host.E)ˣ, x ^ (Nat.card (kP PP) - 1) = 1 → (chiH i).loc PP x = 1
   137| 
   138|   lev0 : ∀ i, 1 ≤ i → i ≤ D.R.m → ∀ PP : Pl D.host.E, PP.under (𝓞 D.host.F) = P.v0 →
   139|     (chiH i).LevelLe PP 1 ∧ ¬ (chiH i).UnrAt PP
```
```lean
Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean:
   287| def ChrEq (c : (AE D)ˣ →* Circle) (χ : HChar D.host.E) : Prop :=
   288|   IsHeckeChar D c ∧ ∀ (P : Pl D.host.E) (e : AE D), IsPlIdem D e P → ∀ (k : D.host.Eˣ) (x : (AE D)ˣ),
   289|     (x : AE D) = locE D e (k : D.host.E) → ((c x : Circle) : ℂ) = ((χ.locK P k : ℂˣ) : ℂ)

[def] Formalism.L2.JoinChr.locE  (Formalism/LocalToGlobal/JointCharacters/LocEMulLocE.lean:15-16, dom=1)
    15| def locE (e : AE D) (k : D.host.E) : AE D := 1 + e * (incA D k - 1)
```

#### `res:P6.S9.R07.L8` (`DEVIATION`)
```lean
[theorem] GlobalTheory.ChiGridModel.nonempty_vertices  (Development/AbelianVarietyTheory/Definitions/Divisors/NonemptyGridDataIff.lean:55-158, dom=9)
    55| theorem nonempty_vertices : ∀ (D : D7) (T : Type) (L : LevCh D T) (𝔞 𝔞' : FractionalIdeal (𝓞 D.host.E)⁰ D.host.E),
    56|     IsSelfDualC (Yc D 0) (L.ΛY 0) → 𝔞 ≠ 0 → (∀ x, x ∈ 𝔞' ↔ star x ∈ 𝔞) → Nonempty (Vertices L 𝔞 𝔞')
```
```lean
Development/AbelianVarietyTheory/Definitions/Divisors/CmHostImaginaryGeneratorNeZero.lean:
    92| structure LSp.IsV (X : LSp D) (ν q : ℕ) : Prop where
    93| 
    94|   rank : X.sp.rank = ν
    95| 
    96|   sigOK : X.sp.SigOK
    97| 
    98|   sig : ∀ τ, X.sp.sig τ = (ν - q, q)
    99| 
   100|   sd : IsSelfDualC X.sp X.lat

Formalism/LocalRingCardinality/DataSpaces.lean:
    59| def SigOK (S : HSpace E) : Prop :=
    60|   ∀ τ : E →+* ℂ, Formalism.UG.HasSignature (S.gram.map τ) (S.sig τ).1 (S.sig τ).2
```

#### `res:P6.S9.R07.L9` (`WRONG`)
```lean
[theorem] GlobalTheory.ChiGridModel.nonempty_gridData_iff  (Development/AbelianVarietyTheory/Definitions/Divisors/NonemptyGridDataIff.lean:166-171, dom=7)
   166| theorem nonempty_gridData_iff {T : Type} (L : LevCh D T) (μ0 : T) (hL : L.Is μ0) (sc : Consts) :
   167|     Nonempty (GridData L sc) ↔ ∃ P : Places L, P.v0 ∉ S1 D
```
```lean
Development/AbelianVarietyTheory/Definitions/Divisors/BasePlaceNotMemChiGridBadPlaces.lean:
    22| structure Consts where
    23| 
    24|   cGap : ℝ
    25| 
    26|   cDep : ℝ
    27| 
    28|   b : ℝ

    78| def depth (sc : Consts) (v : Pl D.host.F) : ℕ := if v = P.v0 then depth0 D sc.cDep sc.b else 2

   335| structure GridData (L : LevCh D T) (sc : Consts) where
   336| 
   337|   pl : Places L
   338| 
   339|   ch : Chars pl sc.cGap
   340| 
   341|   sp : Vertices L (pl.stA sc) (pl.stAbar sc)

Development/AbelianVarietyTheory/Definitions/Divisors/LeastSplitAuxiliaryPrimeThetaChainSpec.lean:
   250| def sizeP (C b : ℝ) : ℝ :=
   251|   C * (D.R.f : ℝ) ^ 2 * (nRk D : ℝ) ^ 6 *
   252|     Real.log (b * nRk D * D.host.g 0 * D.host.g 1 * D.host.pde * D.host.pde' * |(discr D.host.E : ℝ)|)
   253| 
   254| def depth0 (C b : ℝ) : ℕ := ⌊sizeP D C b / Real.log (q0 D)⌋₊ + 1
```

## PROOF REVIEW

All four newly added proofs (`res:P6.S9.R07.L6` to `res:P6.S9.R07.L9`) and the updated Step 5 of `res:P6.S9.R07` were checked line-by-line against the Lean proof bodies; no disguised outlines or hidden real arguments were found, all 95 distinct Lean names in lines 331--508 exist and match their inline descriptions, and all 52 `\cref` labels resolve. Findings (before referee repairs):

1. **Unit:** `res:P6.S9.R07.L9` (statement and proof of (a) ($\Leftarrow$)) — **Severity:** `blocker`
   - **Issue:** As documented above, quantifying over all $\mathrm{sc}=(c_{\rm g},c_{\rm D},b_0)\in\R^3$ in (a) and (b) rendered the depth $d(v_0)$ in `res:P6.S6.R08.D1`~(a) (`sizeP`/`depth0`) ill-defined for $b_0\le0$ under the paper's `P0_S2_a.tex` convention (`\log` restricted to $(0,\infty)$ unless the totality convention is stated with the result), and also inherited the `ChrEq`/`SigOK` omissions of `res:P6.S6.R08.D1`~(b)--(c).
   - **Verbatim Lean evidence:** `sizeP` and `depth0` in `LeastSplitAuxiliaryPrimeThetaChainSpec.lean:250-254` and `Consts` in `BasePlaceNotMemChiGridBadPlaces.lean:22-28` pasted above; in `BasePlaceNotMemChiGridBadPlaces.lean:102-106`:
     ```lean
     102| theorem depth_pos (sc : Consts) (v : Pl D.host.F) : 0 < P.depth sc v := by
     103|   unfold depth depth0; split_ifs <;> omega
     104| 
     105| theorem modul_ne_bot (sc : Consts) : P.modul sc ≠ ⊥ :=
     106|   Finset.prod_ne_zero_iff.2 fun v _ => pow_ne_zero _ (P.w v).ne_bot
     ```
   - **Fix applied:** Stated the total logarithm convention ($\log 0:=0$ and $\log y:=\log\abs y$ for $y<0$) explicitly in `L9`~(a) and (b), cross-referenced `L7` and `L8` for the full grid-datum clauses, and added explicit confirmation in the proof of (a) ($\Leftarrow$) that $d(v_0)\ge1$ for every $\mathrm{sc}\in\R^3$ under this convention.

2. **Unit:** `res:P6.S9.R07.L7` (statement and Step 5 of proof) — **Severity:** `major`
   - **Issue:** The `Chars.chi_eq` clause (`ChrEq (chi i) (chiH i)`) was left undefined behind the phrase "circle-valued adelic versions on $(\A_{\Ep}\otimes_{\Ep}E)^\times$", and Step 5 of the proof did not state how the transport across $\A_{\Ep}\otimes_{\Ep}E\xrightarrow{\sim}\A_E$ verifies triviality on $E^\times$ and agreement at every place idempotent.
   - **Verbatim Lean evidence:** `GlobalTheory.CharTransport.exists_chrEq` (`ExistsCmAdeleUnitCharacterReadingHeckeChar.lean:138-161`):
     ```lean
     138| theorem exists_chrEq : ∀ (D : D7) (χ : Formalism.L2.Host.HChar D.host.E), χ.IsUnitary → ∃ c, ChrEq c χ := by
     139|   intro D χ hχ
     140|   obtain ⟨Θ, hc, hinc, hloc⟩ := exists_hom D
     ...
     150|   refine ⟨c, ⟨?_, fun x => Circle.ext ?_⟩, fun P e he k x hx => ?_⟩
     151|   · exact Continuous.subtype_mk (Units.continuous_val.comp (χ.2.1.comp hu)) _
     152|   · have : u (Units.map (incA D).toMonoidHom x) = diagUnits D.host.E x := Units.ext (hinc x)
     153|     rw [hcoe, this, χ.2.2]
     154|     rfl
     155|   · have : u x = localIdele D.host.E P (atFin P k) := by
     156|       refine Units.ext ?_
     157|       change Θ (x : AE D) = _
     158|       rw [hx, hloc P e he]
     159|     rw [hcoe, this]
     160|     rfl
     ```
   - **Fix applied:** Unfolded the `ChrEq` clause in the statement of `L7` (in plain mathematics, without Lean identifiers) and updated Step 5 of its proof to state explicitly that $\Theta\colon\A_{\Ep}\otimes_{\Ep}E\xrightarrow{\sim}\A_E$ matches diagonal embeddings and local place idempotents.

3. **Unit:** `res:P6.S9.R07.L8` (statement) — **Severity:** `major`
   - **Issue:** Omitted `SigOK` (signature-compatibility) and quantification over all embeddings $\sigma\colon E\to\C$ from the statement of `L8`, making the statement strictly weaker than `GlobalTheory.ChiGridModel.nonempty_vertices` (though the proof on lines 417--451 already proved the full `LSp.IsV` condition).
   - **Verbatim Lean evidence:** `LSp.IsV` (`CmHostImaginaryGeneratorNeZero.lean:92-100`) and `HSpace.SigOK` (`DataSpaces.lean:59-60`) pasted above.
   - **Fix applied:** Added "signature-compatible" (`res:P3.S4.R01a`~(a)) and clarified that the prescribed signature in (V1)--(V3) holds at every embedding $\sigma\colon E\to\C$ in the statement of `L8`.

## LEDGER REMARKS

none

(The Pass-2 Ledger remark `res:P6.S9.R07.ledger` — existence of a grid datum $G_0$ over $\mathcal R_y$ with constants $(1,C_F,b)$ — is genuinely and completely closed by `res:P6.S9.R07.L6` through `res:P6.S9.R07.L9` and invoked in Step 5 (5.3) of `res:P6.S9.R07`, matching `res:P13.S5.R06`~(b). Zero non-generated section files reference `res:P6.S9.R07.ledger`.)

## CHANGED OR ADDED RESULTS

- `res:P6.S9.R07.L6`
- `res:P6.S9.R07.L7`
- `res:P6.S9.R07.L8`
- `res:P6.S9.R07.L9`

## CHANGED BY THE REFEREE

res:P6.S9.R07.L7
res:P6.S9.R07.L8
res:P6.S9.R07.L9

## REQUESTS TO OTHER FILES

none
