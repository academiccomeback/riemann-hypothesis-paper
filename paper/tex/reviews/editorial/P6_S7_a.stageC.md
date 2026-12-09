# Stage C Editorial Backlog Report: `P6_S7_a`

## SUMMARY

Processed the two assigned rows from `NEEDS_WRITER.md` (lines 65–66, `[ED6_c]`, from `P13_S5_a` p1 and p2: "print level-character and grid clauses; grid-form field-data lemma") against the Lean 4 source (`rhq.py sig`/`src`/`file`) and the post-Pass-3 state of `P6_S7_a.tex`, `P6_S6_a.tex`, `P4_S3_a.tex`, and `P13_S5_a.tex`.

- **Already satisfied by Stage A Pass 3 (verified verbatim against Lean):**
  1. `GlobalTheory.ChiGrid.Places` (including `levelPlace_ne_basePlace`, lines 43–63 of `BasePlaceNotMemChiGridBadPlaces.lean`) and `GlobalTheory.ChiGrid.Chars` (lines 117–140): unfolded field-by-field in `res:P6.S6.R08.D1`~(a),~(b) (`P6_S6_a.tex`).
  2. `Formalism.IndefR.Links.LevCh` and all 19 clauses of `LevCh.Is` (including `Q_pl` = `IsTwistPlaces` — prime residue cardinality $Nw\notin w^2$ distinct from $g_0,g_1$ and non-conjugacy `∀ PP' ∈ Q, ¬ IsConjPl PP PP'` — and `Q_ram`): unfolded field-by-field in `res:P6.S6.R08.D2`~(a),~(e) (`P6_S6_a.tex`, clauses (L10) and (L13)), over `CharFrame` (`IsEtaT`, `IsMu0`, `IsDelta`) in `res:P4.S3.R11d`~(a) (`P4_S3_a.tex`).
  3. `GlobalTheory.SqTop.FieldDat` and `GlobalTheory.SqTop.fieldDat` (using `IsFieldData`, `IsIntLattice`, `GlobalTheory.CMVal.IsBaseCond`): proved unconditionally with thresholds $c_F^0=C_0=x_0=0$ as numbered lemma **`res:P13.S5.R05.L22`** (`P13_S5_a.tex`, audited `EXACT` in `P13_S5_a.referee3.md`; the Pass 1/Pass 2 request to `P6_S7_a` for `FieldDat` was explicitly withdrawn in `P13_S5_a.closure.md`).
- **Written in `P6_S7_a.tex`:**
  1. Added numbered lemma **`res:P6.S7.R01.L1`** (`[Conductor exponents and valuation-character properties of the base grid characters]`, `\Origin{F}`, first Lean root `GlobalTheory.FunObj.SqNum.Model.isValChar_nu`) proving in full: (a) $v_0\notin S_1$ and $\operatorname{ord}_v(\mathfrak f_G)$ (`ChiGrid.Chars.basePlace_not_mem_chiGridBadPlaces`, `expIn_condF`); (b) shifted grid exponents $\kappa^{(s)}_{c_{\rm g},\rho}(i,j)>0$ and $\kappa^{(s)}_{c_{\rm g},\rho}(i,j)+s=\kappa_{c_{\rm g},\rho}(i,j)$ for $0\le s\le\mathrm{hr}_{ij}$ (`e_add_v`, `gap_le`, `kap_add`); (c) conductor exponent $\operatorname{ord}_v(\mathfrak f_G)$ of $\theta\chi_l^{-1}$ (`expAt_div`); and (d) valuation-character properties for $\nu_{\mathfrak t_0,i,j}\xi$ and in particular $\nu_{\mathfrak t_0,i,j}$, $\nu_{\mathfrak t_0,i,j}\delta$, $\nu_{\mathfrak t_0,i,j}\delta'$ (`isValChar_twist`, `isValChar_nu`).
  2. Completed non-statement notation paragraphs `(N2)` (defining `level \le h`, `tame`, `conductor exponent h`) and `(N3)` (printing `Q_pl` — prime norm $Nw\notin w^2$ distinct from $g_0,g_1$ and non-conjugacy — unramifiedness of $\mu_j$ off $\{g_0,g_1\}$, `levelPlace_ne_basePlace`, the `wild` root-of-unity clause of `(G1)`, and the base conductor ideal $\mathfrak f_G=\prod_{v\in S_0}v^{c_v}$, with exact `\cref` pointers to `res:P6.S6.R08.D2`~(a),~(e), `res:P4.S3.R11d`~(a), `res:P6.S6.R08.D1`~(a),~(b),~(c), and `res:P6.S7.R01.L1`~(a)).
  3. Updated Step 3 of the proof of `res:P6.S7.R01` (preserving its `(i)`–`(v)` labels cited by `P13_S5_a.tex`) to cite `res:P6.S7.R01.L1`, and updated `res:P6.S7.R01.rem` to cite both `\cref{res:P13.S5.R05.L22}` (for `GlobalTheory.SqTop.fieldDat`) and `\cref{res:P6.S7.R01.L1}` (for `GlobalTheory.FunObj.SqNum.Model.isValChar_nu`).
- **Build & integrity (`P6_S7_a_stC`):** `OK`, 63 pages, `0` undefined control sequences, `0` multiply defined labels, `0` overfull boxes > 10pt (max 9pt), `0` `Missing character:` lines in `main.log`, `0` non-ASCII characters, `808/808` CRLF lines preserved, `73/73` unique `\cref` targets valid, `0` deleted labels, `0` lost `\Origin`/`\Lean` lines, all 13 newly cited Lean declarations verified verbatim via `rhq.py sig`/`src`.

## ROW DISPOSITIONS

| Row line | Request | Disposition | Labels / Notes |
|---|---|---|---|
| 65 | print level-character and grid clauses; grid-form field-data lemma (`[ED6_c]`, from `P13_S5_a` p1) | `WRITTEN` | Added numbered lemma `res:P6.S7.R01.L1` (`GlobalTheory.FunObj.SqNum.Model.isValChar_nu`, `isValChar_twist`, `expAt_div`, `expIn_condF`, `kap_add`, `basePlace_not_mem_chiGridBadPlaces`); printed missing `Q_pl` (prime norm, $Nw\notin w^2$, distinct from $g_0,g_1$, non-conjugacy), `Q_ram`, `levelPlace_ne_basePlace`, `Chars`, and $\mathfrak f_G$ clauses in `(N2)`/`(N3)` with `\cref` pointers to `res:P6.S6.R08.D2`~(a),~(e), `res:P6.S6.R08.D1`~(a),~(b), and `res:P4.S3.R11d`~(a); cited Pass-3 lemma `res:P13.S5.R05.L22` (`GlobalTheory.SqTop.FieldDat`/`fieldDat`, audited `EXACT` in `P13_S5_a`) and `res:P6.S7.R01.L1` in `res:P6.S7.R01.rem`. |
| 66 | same as p1 (`[ED6_c]`, from `P13_S5_a` p2) | `WRITTEN` | Identical to line 65: resolved by `res:P6.S7.R01.L1`, `(N2)`/`(N3)` clause completions and `\cref` pointers to `res:P6.S6.R08.D1`~(a),~(b), `res:P6.S6.R08.D2`~(a),~(e), `res:P4.S3.R11d`~(a), and `res:P13.S5.R05.L22` in `res:P6.S7.R01.rem`. |

## CHANGED OR ADDED RESULTS

res:P6.S7.R01.L1

## LEDGER IMPACT

none

---

## VERBATIM LEAN EVIDENCE (`rhq.py`)

```lean
[structure] GlobalTheory.ChiGrid.Places  (Development/AbelianVarietyTheory/Definitions/Divisors/BasePlaceNotMemChiGridBadPlaces.lean:43-63, dom=1)
    43| structure Places (L : LevCh D T) where
    44|
    45|   v0 : Pl D.host.F
    46|
    47|   basePlace_over_qZero : ((q0 D : ℕ) : 𝓞 D.host.F) ∈ v0.asIdeal
    48|
    49|   w : Pl D.host.F → Pl D.host.E
    50|
    51|   w_over : ∀ v ∈ insert v0 (S1 D), (w v).under (𝓞 D.host.F) = v
    52|
    53|   w_split : ∀ v ∈ insert v0 (S1 D), ∃ e : AE D, Formalism.L2.NTheta.IsIdemAt e (w v)
    54|
    55|   w_g : ∀ v : Pl D.host.F, ∀ k, ((D.host.g k : ℕ) : 𝓞 D.host.F) ∈ v.asIdeal → w v ∈ L.Pg
    56|
    57|   w_de : ∀ p ∈ ({D.host.pde, D.host.pde'} : Set ℕ), ∃ 𝔭 : HeightOneSpectrum (𝓞 D.host.K),
    58|     ∀ v : Pl D.host.F, ((p : ℕ) : 𝓞 D.host.F) ∈ v.asIdeal → (w v).under (𝓞 D.host.K) = 𝔭
    59|
    60|   w_Q : ∀ t, ∀ PP ∈ L.Q t, PP.under (𝓞 D.host.F) ∈ S1 D → PP = w (PP.under (𝓞 D.host.F))
    61|
    62|   levelPlace_ne_basePlace : ∀ t, ∀ PP ∈ L.Q t, PP.under (𝓞 D.host.F) ≠ v0

[structure] GlobalTheory.ChiGrid.Chars  (Development/AbelianVarietyTheory/Definitions/Divisors/BasePlaceNotMemChiGridBadPlaces.lean:117-140, dom=1)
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

[theorem] GlobalTheory.ChiGrid.Chars.basePlace_not_mem_chiGridBadPlaces  (Development/AbelianVarietyTheory/Definitions/Divisors/BasePlaceNotMemChiGridBadPlaces.lean:141-145, outside-cone)
   141| theorem Chars.basePlace_not_mem_chiGridBadPlaces {L : LevCh D T} {P : Places L} {C : ℝ} (X : Chars P C) : P.v0 ∉ S1 D := fun h => by
   142|   have hm : 1 ≤ D.R.m := by have := D.R.two_le_m; omega
   143|   have e := P.under_w (P.mem_S0_of_sum_eq.2 (Or.inl rfl))
   144|   exact (X.lev1 1 le_rfl hm _ (by rw [e]; exact h)).2 (X.lev0 1 le_rfl hm _ e).1

[structure] Formalism.IndefR.Links.LevCh.Is  (Formalism/LocalToGlobal/IndefiniteReal/LinksDefs.lean:444-466, outside-cone)
   444| structure Is (μ0 : T) : Prop where
   445|   mu0 : ∀ j : Fin D.R.m, ChrEq (L.mu0 ((j : ℕ) + 1)) (L.C.mu0 j)
   446|   eta : ChrEq L.eta L.C.eta
   447|   xi : ∀ t, ChrEq (L.xi t) (L.xiH t)
   448|   xi_inj : Function.Injective L.xiH
   449|   xi_base : L.xiH μ0 = 1
   450|   xi_fin : ∀ t, ∃ n : ℕ, 0 < n ∧ (L.xiH t).OrderDvd n
   451|   xi_triv : ∀ t, (L.xiH t).TrivOn D.host.F
   452|   xi_tame : ∀ t v, (L.xiH t).TameAt v
   453|   Pg : ∀ PP, PP ∈ L.Pg ↔ ∃ k, L.C.P.Div k PP
   454|   Q_pl : ∀ t, IsTwistPlaces D.host.g (L.Q t)
   455|   Q_off : ∀ t, ∀ PP ∈ L.Q t, ((D.host.condN * D.sp.T : ℕ) : 𝓞 D.host.E) ∉ PP.asIdeal ∧
   456|     ∀ u : D.what₂.Word, (((D.mem u).A.T : ℕ) : 𝓞 D.host.E) ∉ PP.asIdeal
   457|   Q_de : ∀ p ∈ ({D.host.pde, D.host.pde'} : Set ℕ), ∃ 𝔭 : HeightOneSpectrum (𝓞 D.host.K),
   458|     ∀ t, ∀ PP ∈ L.Q t, ((p : ℕ) : 𝓞 D.host.E) ∈ PP.asIdeal → PP.under (𝓞 D.host.K) = 𝔭
   459|   Q_ram : ∀ t PP, ¬ (L.xiH t).UnrAt PP ↔ PP ∈ L.Q t ∨ ∃ PP' ∈ L.Q t, IsConjPl PP' PP
   460|   chi : ∀ (j : Fin D.R.m), ∀ PP ∈ L.Pg, IsRes (L.C.mu0 j) PP (L.chi ((j : ℕ) + 1) PP)⁻¹
   461|   xiR : ∀ t, ∀ PP ∈ L.Q t, IsRes (L.xiH t) PP (L.xiR t PP)
   462|   βY : ∀ j, j < D.R.m → IsSDFrame (Yc D j) (L.βY j) (L.ΛY j) (D.host.g 0 * D.host.g 1)
   463|   βX : IsSDFrame D.sp.X' L.βX L.ΛX 1
   464|   βV : ∀ i, IsSDFrame (Vc D i) (L.βV i) (L.ΛV i) 1
   465|   βW : ∀ i, IsSDFrame (Wc D i) (L.βW i) (L.ΛW i) 1

[def] Formalism.IndefR.Lev.IsTwistPlaces  (Formalism/LocalToGlobal/IndefiniteReal/SubgroupCharExtensionOneApply.lean:91-94, dom=1)
    91| def IsTwistPlaces (gp : Fin 2 → ℕ) (Q : Finset (Formalism.L2.DIV.Pl D.host.E)) : Prop :=
    92|   ∀ PP ∈ Q, (∃ q : ℕ, q.Prime ∧ Nat.card (Formalism.L2.DIV.kP PP) = q ∧ (q : 𝓞 D.host.E) ∉ PP.asIdeal ^ 2 ∧ ∀ i, q ≠ gp i) ∧
    93|     ∀ PP' ∈ Q, ¬ IsConjPl PP PP'

[def] GlobalTheory.CMVal.IsValChar  (Development/AbelianVarietyTheory/Definitions/Divisors/IsFinSetSplitPlacesCoprimeConductor.lean:34-39, dom=1)
    34| def IsValChar {I : Type} [Fintype I] (φ : I → E →+* ℂ) (s : ℕ) (κ : I → ℕ) (𝔣 : Ideal (OF E))
    35|     (Q : Finset (HeightOneSpectrum (OF E))) (χ : HChar E) : Prop :=
    36|   IsUnitary χ ∧ TrivOnF χ ∧ HasInf χ φ (fun i => (κ i : ℤ) + s) ∧
    37|     ∀ (v : HeightOneSpectrum (OF E)) (P : HeightOneSpectrum (𝓞 E)), Over P v →
    38|       (v ∈ Q → LevelLe χ P 1) ∧ (v ∉ Q → ExpAt χ P (expIn 𝔣 v))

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

[theorem] GlobalTheory.FunObj.SqNum.Model.kap_add  (Development/AbelianVarietyTheory/Definitions/Divisors/IsValCharTwist.lean:67-82, dom=1)
    67| theorem kap_add (C : ℝ) (i j : Fin D.R.m) (τ : D.what₂.Tau) {s : ℕ} (hs : s ≤ halfRank D i j) :
    68|     (kap D C i j s τ : ℤ) + s = (num D C τ).e (j + 1) + cen D C τ (D.R.m - i) ∧ 0 < kap D C i j s τ

[def] GlobalTheory.SqTop.FieldDat  (Development/AbelianVarietyTheory/Statements/PlaceShiftStatements/NormSmall.lean:74-77, dom=1)
    74| def FieldDat : Prop := GBig fun {D} _ _ _ G _ _ _ _ =>
    75|   ∃ (_ : IsCMField D.host.E) (_ : IsAbelianGalois ℚ D.host.E), GlobalTheory.IndefiniteRowSideFullHecke.ClassZetaValuationBounds.IsFieldData D.host.d (cmPhi D) ∧
    76|     GlobalTheory.CMVal.IsBaseCond (condF G.pl) ∧ ∃ Λ, GlobalTheory.IndefiniteRowSideFullHecke.ClassZetaValuationBounds.IsIntLattice D.host.d Λ

[theorem] GlobalTheory.SqTop.fieldDat  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/NatCastMemBelow.lean:154-163, dom=6)
   154| theorem fieldDat : FieldDat
```
