# Statement audit, batch P1_e (results changed or added after the first audits of Part I; new appendix entries)

Date 2026-11-26. Scope (by the batch instruction): the twelve results of Part I whose statements the closing editor changed
(`closure_P1.md`, section 3): P1.S1.R02; P1.S2.R01, R02, R03; P1.S3.R16, R17; P1.S4.R01; P1.S5.R09, R10, R13, R14, R15; and in
`P15_S1.tex`: A.1.6 and A.1.7 (new, never audited), A.1.1 (part (g) new; parts (b), (d), (f) edited by the last editor,
`appendix_finish_P1.md`), and the remark `rem:A15-compare`. 15 numbered results and one remark.

Source of truth: the Lean archive (`lean-archive/lean/src`), read with `rhq.py sig/src/file` and `rhx.py find`. For every result of
Part I the first root of its `\Lean` line was read as a statement and every definition and structure it uses was unfolded
(`PChar`, `KSet`, `Level`, `wt`, `Nt`, `Gm`, `ofSub`, `cyc`, `CharFamily`, `ZeroFree`, `zeroSet`, `HasWindows`, `FormBAt`, `FormB`,
`ChebyshevInequalityOnWindows`, `ChebyshevInequalityAtWindowScale`, `ChebyshevInequalityOnFamilyWindows`, `ArithData`, `HostFactsS`,
`Frame`, `GG`, `cc`, `c0`, `iod`, `tau1`, `tau2`, `chD`, `chQ`, `psC`, `Xp`, `Xm`, `TrivialOnFirstFactor`, `HostHyp`, `HostRaw`, `HostDer`,
`HostAx`, `toE`, `recH`, `arith`, `chr`, `cftData`, `localUnits`, `IsFrobUnit`, `frobUnit`, `EAtH`, `KeptInXp`, `ExceptionalCharacterKept`,
`Kept`, `Bounded`, `BoundedCharsPointwise`, `Shares`, `lam`, `IsPrimOf`, `An.Induces`, `keptA`, `koOf`, `HostAddCharCompatible`, `CharsA`,
`GmA`, `SigA`, `wtA`, `PsiA`, `SizesA`, `gapA`, `ThinScales`, `CostWindows`, `fPl`, `RestSize`, `errorBracketSizeWindows`, `CoreAtH`).
All 139 names on the twelve `\Lean` lines resolve in the archive index (`build/scratch_audit_P1_e/leannames.py`).
What changed in each statement was read word by word against the copies made before the closing edit
(`build/scratch_closure_P1/before/`, script `build/scratch_audit_P1_e/wdiff.py`).

Outcome: 16 units; 14 EXACT, 2 DEVIATION (by design, declared in the text, statements left as they are), 0 WRONG.
No section file was edited, no Ledger remark was needed, nothing was recompiled. md5 of the audited files, before = after:
`P1_S1.tex 9373c894`, `P1_S2.tex 3d399a60`, `P1_S3.tex 2fa35738`, `P1_S4.tex b45e773e`, `P1_S5.tex f719f66a`, `P15_S1.tex d075282e`.

Verdicts: EXACT (says what Lean says; or a stronger form proved in the text, named in the table; or Lean's statement with a totality
convention replaced by an explicit domain, where the text declares the replacement); DEVIATION (differs, remains true); WRONG.
For a cited classical theorem EXACT means: the printed statement is a true and correctly stated form of the classical theorem, it is what
the places of Part I that cite it need, and the declarations on its `\Lean` line exist and are honestly described.

## 1. Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| P1.S1.R02 Half-plane statements (definition) | `UpperTheory.EveryCharacter` | EXACT | HP = `EveryCharacter` (= `Claim.HalfPlane`) word for word: `∀ N [NeZero N] χ s, 1/2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → LFunction χ s ≠ 0`. RH = `Claim.Zeta` (with `s ≠ 1` and `¬∃ n : ℕ, s = -2*(n+1)`); GRH = `Claim.Strip`; GRH_prim = `PrimitiveDirichletLZerosOnLine`. "Zero-free to the right of θ" and HP_prim carry the clause (ξ ≠ 1 or s ≠ 1), which `PChar.ZeroFreeAbove`, `Level.ZeroFreeAbove`, `ZeroFreeAll` do not have (junk value of ζ at 1, non-zero); declared in the paragraph after the definition. The edit only added the part letters: A.1.1 (a) is the existence, uniqueness and primitivity of χ*, A.1.1 (b) the continuation; both say what is cited | nothing |
| P1.S2.R01 Ramp sums and normalised sums (definition) | `Formalism.Sz` | EXACT | `Sz x = ∑ n ∈ Icc 1 ⌊x⌋₊, Λ n * (x/n - 1)`, `Gz x = Sz x - x log x + (1+γ) x`, `An.gChi χ y = if χ = 1 then G y else sumLamChi χ y + y * logDerivativeAtOne χ`: the printed formulas on y > 0, and g_χ only for N = 1 or χ ≠ 1 (declared in `rem:P1S2-copies`). The edit attributes "entire" to P1.S1.R02 (3) and L(1,χ) ≠ 0 to A.1.2: both references state it | nothing |
| P1.S2.R02 Levels, weights, detector, cyclic level (definition) | `Formalism.HC.PChar` | EXACT | field by field: `KSet` (`one_mem`, `inv_mem`, `psK : Option PChar` with `ψ ∈ KEPT ∧ ψ.χ.Odd ∧ ψ.IsReal`), `Level.o : ℕ` unconstrained, `wt ψ = if psK = some ψ then 1 else (3o+1)⁻¹`, `Gm y = Gz y + ∑ ψ ∈ KEPT.erase one, wt ψ * (gChi ψ.χ y).re`, `cyc ψ = ofSub (zpowers ψ.χ)` with `o = Nat.card`, `psK = none`, `mem_cyc`. The edit is the symbol G_{(K,o,ξ*)} and the sentence that the set Λ_ψ is also called the cyclic level (so in P0.S1.R03 (3)) | nothing |
| P1.S2.R03 Weighted families; a level is a family | `UpperTheory.Comparison₂.level_family` | EXACT (stronger, proved) | Lean: `∀ Λ, ∃ F, (∀ y, Gm F y = Λ.Gm y) ∧ ∀ θ, ZeroFree F θ ↔ Λ.ZeroFreeAbove θ`. The text names Lean's witness (index set `KEPT`, weight `if ψ = one then 1 else wt ψ`, `adm` from primitivity), states the identity for y > 0, and carries the exclusion of s = 1 for N_i = 1 in Z_F and in both notions of zero-freeness (declared in `rem:P1S2-families`). The edit is the symbol only | nothing |
| P1.S3.R16 Detector form | `UpperTheory.Comparison₂.formB` | EXACT | (b) = `formB` = `∀ Λ, ∀ la, 1 < la → ∀ θ, 0 < θ → θ < 1 → HasWindows {x \| Λ.Gm x ≤ x^θ} la → Λ.ZeroFreeAbove θ`; the printed set {x > 0 : ...} has λ-windows exactly when Lean's has (by `HasWindows.mono` with x_0 = 1); (a) = `HasWindows.mono`; (c) = (b) for `Level.cyc ψ`. Definition of λ-windows: printed Y ≥ max(Y_0, 1), Lean `y ≤ Y` only; equivalent for every real λ and every S (apply Lean's form to max(Y_0, 1)); declared in the statement. The edit is the symbol only | nothing |
| P1.S3.R17 The ε-scheme | `Formalism.HC.level_of_tiedWin` | DEVIATION (by design; declared in `rem:P1S3-scheme`) | the printed proposition is not the statement of the first root: its hypothesis is abstract (a set W_ε with λ-windows and a threshold x_1(ε) for every ε in (0, ε_1)), where Lean has two hypotheses about families of points (`ChebyshevInequalityAtWindowScale`, `ChebyshevInequalityOnWindows`), and it has λ > 1 where Lean assumes `Λ.FormBAt la`. It is true, proved in full in the text, and gives the Lean statement for every λ > 1 (section 2.1). The edit is the symbol and the order of the `\Lean` line (the first root is now the right one) | nothing (the Lean hypotheses are objects of Part XIV; they cannot be printed here) |
| P1.S4.R01 Signed group, places, host datum (definition) | `Formalism.D5.E0` | EXACT | `E0 = ZMod 2 × ZMod 2`, `InPhi g := g.1.1 = 0`, `cconj = ((1,1),0)`, `sgc0 = ((1,0),0)`, `topPl t = ((0,0),t)`, `e1 h = ((1,0),h)`, `partner t g = cconj + g + topPl t`, `chC`, `ArithData` (`q1 d : ℕ`, `inertia : ℕ → AddSubgroup`, `frob : ℕ → E0 × H`), and the eight fields of `HostFactsS` = (HD1) to (HD5) (`unram` for primes p ∉ S, p ≠ d; `split_inertia`, `split_frob` for all p ∈ S). The edit renames (H1)..(H5) to (HD1)..(HD5); all uses in `P1_S4.tex` and `P1_S5.tex` follow (searched) | nothing |
| P1.S5.R09 Raw hosts and the dictionary (definition) | `Formalism.HC.Frame` | EXACT (one added assertion, proved) | `Frame` (e, ord, group on `Fin ord`, `h0` surjective, `gen0`, `∀ k : ℤ, h0 (k • gen0) = 0 → k • gen0 = 0`); `GG = (ℤˣ × ℤˣ) × Multiplicative A`, `cc = ((-1,-1),1)`, `iod = ((1,-1),1)`, `tau1 t = ((1,1),t)`, `tau2 t = ((-1,1),t)`, `chQ` = first, `chD` = second sign; `Xp`, `Xm`; `HostHyp`; `HostRaw` field by field = (R1) to (R5) (section 3.1); `HostDer.art_surj`, `art_ch` = (D1), (D2); `toE g = ((sgn2 g.1.2, sgn2 g.1.1), g.2)` = ϖ; `toE_bij`, `chr_bij` = (e)(1), (2); `cftData`, `localUnits`, `frobUnit` = (f), including the values at non-prime p. New in the edit: τ_2 (it is Lean's `tau2`), and in (e)(1) ϖ(τ_2(t)) = th(t), which is not in `toE_bij`; it is correct (`thickPl t = ((0,1),t)`, and `toE (tau2 t) = ((sgn2 1, sgn2 (-1)), t)`) and proved in one line. The notes on Part 0 and the new closing paragraph are correct (section 4) | nothing |
| P1.S5.R10 A raw host gives a host datum | `UpperTheory.Comparison₂.hostFactsS` | EXACT (stronger, proved) | Lean: `∀ φ (H : HostAx φ), HostFactsS (arith H.toHostRaw) (insert H.q H.small)`, with `insert q small = (QS*q).primeFactors` (first lines of the proof). The text assumes only (D2). The edit is the title | nothing |
| P1.S5.R13 Host conditions (H) (definition) | `Formalism.HC.EAtH` | EXACT | six fields: `o_eq` = (H1); `kept` = (H2); `ps` = (H3) (both clauses); `shares : Shares TT (x^(-1+eps))` with `lam γ = (if γ ∈ A0 then 4 else 3)/(3o+1)` = (H4); `bdG`, `bdL` over `Bounded = (Xp ∧ ¬Kept) ∨ Xm` = (H5). `IsPrimOf θ χ` contains `χ.IsPrimitive`, so the characters χ in `bdG`, `bdL` are exactly ξ_φ. Printed with x > 0 and for raw hosts with derived facts, so that (H4), (H5) are defined (Lean: total, `HostRaw`). The edit is the labels (H1) to (H5) | nothing |
| P1.S5.R14 The kept set of a raw host | `UpperTheory.Comparison₂.charsA` | EXACT (stronger, proved) | (iii) = `charsA` (`0 < x`, `EAtH`, compatible `ell` ⟹ `CharsA ell A0 keptA TT (3o+1)⁻¹ (4o) (koOf Λ) C eps x`), with K_o summed over ξ ≠ 1 (Lean `koOf` sums over all of `KEPT`; `CharsA` asks the bound only for ψ ≠ 0); (iv) = `gmA_eq`; (v) = `sigA_le`; (i) = `gmA_eq_triv`; (ii) = `card_PsiA` and `kept_iff`. The edit is the title, the labels and the symbol in (iv) | nothing |
| P1.S5.R15 Theorem B | `UpperTheory.Comparison₂.core_gm` | DEVIATION (by design; declared in the note after the statement) | the printed theorem is not the statement of the first root: `core_gm` assumes `EAtH` and `CoreAtH` (a tied record, an object of Part XIV) and concludes `Λ.Gm x ≤ x^(1/2 + (eD+eL+7)·eps)`; the printed theorem takes the gap bound as hypothesis (3) and is lines 55 to 74 of the proof of `core_gm`: `ch_core` fed by `hostFactsS`, `charsA`, `gmA_eq`, `sigA_le`, then `1 + 4o ≤ x^ε`. Checked hypothesis by hypothesis (section 2.2). The threshold is explicit (Lean: `∃ x1`). The edit is the labels, the symbol and the order of the `\Lean` line | nothing (`CoreAtH` cannot be printed here; the formal statement is P14.S7.R04, whose first root is `core_gm`) |
| A.1.1 Continuation, functional equations, change of level (cited) | no archive declaration; library theorems | EXACT | (a) to (g) are true and correctly stated (section 5.1). New part (g) is what P1.S2.R09 (case N = 1) and P1.S4.R09 (Step 1) cite; archive call site `poleData.lean:167-171` (`riemannZeta_residue_one`, `tendsto_riemannZeta_sub_one_div`, `Real.eulerMascheroniConstant`). The sentences added in (b), (d), (f) are true; the exception sets of (d) and (f) are those of the library theorems as the archive calls them | nothing |
| A.1.6 Standard theorems of real and complex analysis (cited) | no archive declaration; library theorems | EXACT | eleven parts, each true, each in the form of its uses in Part I (section 5.2). Every library theorem on the `\Lean` line is called by the archive at the place concerned (file and line in section 5.2) | nothing |
| A.1.7 The law of quadratic reciprocity (cited) | `Formalism.HC.jacobi_neg_recip` | EXACT | (e) is the archive statement word for word: `{r p : ℕ} (hr : r % 4 = 3) (hp : p % 2 = 1) : jacobiSym (-(r:ℤ)) p = jacobiSym (p:ℤ) r` (r = M', p = M). (a) to (d) and (f) are true; the definitions of the three symbols are the standard ones; (f) is honestly marked as no declaration (section 5.3) | nothing |
| rem:A15-compare (remark) | none | EXACT (true as it stands) | the two status sentences were checked by search: A.1.5 is cited outside `P15_S1.tex` only in the remark P0.S1.R12 (`P0_S1.tex` lines 473, 476, 479, 495; the remark begins at line 437 and is the last label of the file) and in `rem:P1S3-landau` (`P1_S3.tex` line 555). The description of A.1.5 (b) and of R13, R16 (c) is correct | nothing |

## 2. Lean evidence for the two DEVIATIONS

### 2.1 P1.S3.R17

```
theorem level_of_tiedWin {Λ : Level} {la : ℝ} (h112 : ChebyshevInequalityOnWindows @core @Tied Λ) (hB : Λ.FormBAt la)
    (h : ChebyshevInequalityAtWindowScale @core @Tied la Λ) : Λ.ZeroFreeLevel
def ChebyshevInequalityAtWindowScale (la : ℝ) (Λ : Level) : Prop :=
  ∃ eD eL ε₁ : ℝ, 0 < ε₁ ∧ ∀ eps : ℝ, 0 < eps → eps < ε₁ → ∃ Fm : Fam eps, EFamC Λ (core Fm) ∧
    (core Fm).Windows la ∧ ChebyshevInequalityOnFamilyWindows @core @Tied Fm eD eL
def ChebyshevInequalityOnWindows (Λ : Level) : Prop :=
  ∀ (eD eL eps : ℝ), 0 < eps → ∀ Fm : Fam eps, EFamC Λ (core Fm) → ChebyshevInequalityOnFamilyWindows @core @Tied Fm eD eL →
    ∃ x1 : ℝ, ∀ x ≥ x1, x ∈ (core Fm).Win → Λ.Gm x ≤ x ^ ((1 : ℝ) / 2 + (eD + eL + 7) * eps)
def FormBAt (la : ℝ) : Prop := ∀ θ : ℝ, 0 < θ → θ < 1 → HasWindows {x | Λ.Gm x ≤ x ^ θ} la → Λ.ZeroFreeAbove θ
theorem windows_iff (Fm : FamCore eps) (la : ℝ) : Fm.Windows la ↔ HasWindows Fm.Win la := Iff.rfl
theorem exists_small_eps (C : ℝ) {δ ε₁ : ℝ} (hδ : 0 < δ) (h1 : 0 < ε₁) : ∃ ε : ℝ, 0 < ε ∧ ε < ε₁ ∧ C * ε ≤ δ
```

Printed: level, λ > 1, α real, ε_1 > 0; for every ε in (0, ε_1) a set W_ε with λ-windows and a real x_1(ε) with
G(x) ≤ x^{1/2+αε} for the x in W_ε with x > 0 and x ≥ x_1(ε); conclusion: K zero-free to the right of 1/2.

- From `h` and `h112` one gets the printed hypothesis with α = eD + eL + 7, W_ε = `(core Fm).Win` (by `windows_iff`) and x_1(ε) = `x1`
  (Lean's bound holds for all real x ≥ x1 of the window set; the printed hypothesis asks it only for x > 0, so it is the weaker one).
- `hB` is, for λ > 1, the assertion of P1.S3.R16 (b) (`formB`). So for every λ > 1 the printed proposition implies `level_of_tiedWin`;
  for la ≤ 1 the Lean statement is formally not covered (there `FormBAt la` is an unproved hypothesis; the archive uses the theorem only
  with `1 < la`: `zeroFreeOn_of_tiedWin`, `zeroFreeOn_of_tiedWin_cyc`).
- The printed proof is the body of the Lean proof: θ = 1/2 + min(re s - 1/2, 1/2)/2, ε from `exists_small_eps` with δ = μ/2
  (witness min(ε₁/2, δ/(|C|+1)), the printed choice), `HasWindows.mono` with x0 = max(x1, 1), then `hB`.
- Order of quantifiers: α (= eD + eL + 7) before ε; W_ε and x_1(ε) after ε: as printed and as in `rem:P1S3-scheme`.
- The last assertion (the cyclic level gives L(s, ψ) ≠ 0) is `zeroFreeOn_of_tiedWin_cyc` with `Level.mem_cyc`.

The remark `rem:P1S3-scheme` describes the first declaration correctly (two parts of the hypothesis, α = eD + eL + 7, the window set of the
family, `FormBAt` in place of λ > 1, and `exists_small_eps` as the step "Choice of ε"). Nothing to change. A statement that agrees with
the first root would need `Fam`, `core`, `Tied`, `EFamC`, which are defined in Part XIV.

### 2.2 P1.S5.R15

```
theorem UpperTheory.Comparison₂.core_gm :
    ∀ (Λ : Level) (eD eL K cHH eK C eps : ℝ), 0 < eps → ∃ x1 : ℝ, ∀ x ≥ x1, ∀ (φ : Frame) (H : HostAx φ) (TT : Finset φ.A),
      EAtH Λ H.toHostRaw TT x eps C → CoreAtH H.toHostRaw TT eD eL K cHH eK eps x →
        Λ.Gm x ≤ x ^ ((1 : ℝ) / 2 + (eD + eL + 7) * eps)
theorem ch_core (C ε CE Ko c M : ℝ) (hC : 0 ≤ C) (hε : 0 < ε) (hc : |c| ≤ 1) : ∃ x1 : ℝ, ∀ x ≥ x1,
    ∀ (H : Type) [...] (m : ℕ) (D : ArithData H) (S : Finset ℕ) (ell) (N : ℕ) (TT T2 : Finset H) (a) (w) (b b' k aE η X' θ : ℝ)
      (A0 : AddSubgroup H) (Kp),
      HostFactsS D S → 0 < b → 0 ≤ aE → 0 < k → (m : ℝ) ≤ x ^ (1/2 + ε/2) → x * m ≤ k →
      SizesA A0 TT T2 a w N x b b' η X' θ → ThinScales D ell X' θ → CostWindows x (fPl H) b η θ →
      RestSize ε x (card H) TT.card T2.card m b k aE → (∀ s ∈ T2, s ∈ A0) → CharsA ell A0 Kp TT c M Ko CE ε x →
      (∀ u ∈ A0, gapA D N ell TT a w u ≤ x ^ (C * ε) * errorBracketSizeWindows x ε (card H) TT.card T2.card m b k aE) →
      GmA D ell Kp c x ≤ x ^ (1/2 + (C + 3) * ε) + SigA D ell A0 Kp x
```

In the proof of `core_gm` (lines 55 to 74) `ch_core` is applied with `C := max (eD+eL) 0 + 3`, `CE := C`, `Ko := koOf Λ`,
`c := (3o+1)⁻¹`, `M := 4o`, to `arith H`, `hostFactsS φ H`, `charsA ...`, and the gap bound obtained from `Deduction.ch_top`;
then `gmA_eq` rewrites `GmA` as `Λ.Gm x`, `sigA_le` bounds `SigA` by `4o·x^(1/2+eps)`, and `hx₃ : 1 + 4o ≤ x^eps` gives the last step.

Printed hypothesis against Lean hypothesis:

| printed | Lean |
|---|---|
| ε > 0, c ≥ 0, C_L real | `hε`, `hC : 0 ≤ C` (Lean's `C` is the printed c), `CE` unrestricted |
| raw host with derived facts, D_H, ℓ_H | `H : HostAx φ`, `arith H.toHostRaw`, a compatible `ell` (same function off the trivial character, P1.S5.R12 (iv)) |
| (1) (H) at scale x | `EAtH Λ H.toHostRaw TT x eps C` (P1.S5.R13) |
| (2) (Z): b > 0, k > 0, a ≥ 0, m ≤ x^{1/2+ε/2}, xm ≤ k | `0 < b`, `0 < k`, `0 ≤ aE`, the two inequalities |
| (2) (Size) | `SizesA`: `0 ≤ η ∧ 0 < X' ∧ 0 < b' ∧ b'*X' ≤ x*b ∧ 0 ≤ θ ∧ (∀ t ∈ TT, |a t / b - x| ≤ 1) ∧` positivity on Φ, thick bounds, `≤ 2*b'` off the thick places, `a t / w ≤ N` |
| (2) (Thin) | `ThinScales D ell X' θ := ∀ ψ y, X'/3 ≤ y → ‖GPsi D ell ψ y‖ ≤ y * θ` |
| (2) (Cost): 4|A|(x+1)θ ≤ 1/x, 12|A|(x+1)(η+1) ≤ b/x | `CostWindows x f b η θ := 2*f*(x+1)*θ ≤ 1/x ∧ 6*f*(x+1)*(η+1) ≤ b/x` with `f = fPl = |Φ| = 2|A|` |
| (2) (Rest) | `RestSize` (five inequalities, in the printed order) |
| T_2 ⊆ A_0 | `∀ s ∈ T2, s ∈ A0` |
| (3) gap(u) ≤ x^{cε} Br for u ∈ A_0 | the last hypothesis; `errorBracketSizeWindows` = Br (its last term `nT2*k*b*x^ε/(n*(n*x^(-ε)))` is n_2 k b x^{2ε}/n²) |
| conclusion, first inequality | `GmA ≤ x^(1/2+(C+3)ε) + SigA`, `gmA_eq`, `sigA_le` |
| conclusion, second inequality | `hx₃` in `core_gm`; printed from x ≥ (1+4o)^{1/ε} |
| x_1 = max(3, 26^{8/(3ε)}, (4o c_*)^4, (1+4o)^{1/ε}) | `∃ x1` in `ch_core` and `core_gm`. The explicit value is that of P1.S5.R08 (not in this batch; found EXACT in `audit_P1_d.md`) with M = 4o, plus the fourth entry. K_o is the sum over ξ ≠ 1, which is at most `koOf Λ` |

The note after the statement says what the first declaration of the line is and that the printed theorem is the part of its proof after the
gap bound; `P14_S7_a.tex` line 272 confirms that the first root of P14.S7.R04 is `core_gm`. Nothing to change. A statement that agrees
with the first root would need `CoreAtH` (skeleton record, constants record, windows of Part III), which Part I does not define.

## 3. Lean evidence for the results found EXACT (what was compared)

### 3.1 P1.S5.R09, the axioms of a raw host

`structure HostRaw (φ : Frame)`: `hyp : HostHyp q d` (`q.Prime ∧ d.Prime ∧ q % 8 = 3 ∧ d % 16 = 7 ∧ jacobiSym (-(d:ℤ)) q = 1`) = (R1);
`two_le_e`, `QS_pos`, `tower_dvd : 2^(e+2) ∣ QS`, `QS_coprime : Nat.Coprime QS (q*d)`, `QS_split : ∀ l, l.Prime → l ≠ 2 → l ∣ QS → jacobiSym (-(d:ℤ)) l = 1` = (R2);
`[NumberField E]`, `galois`, `gal : (E ≃ₐ[ℚ] E) ≃* φ.GG`, `sqd_sq`, `gal_sqd : σ sqd = ((gal σ).1.2) * sqd` = (R3) (`.1.2` is the d-sign);
`cycEmb : E →ₐ[ℚ] CyclotomicField (QS*q*d) ℚ`, `cycZeta_prim` = (R4);
`art : (ZMod (QS*q*d))ˣ →* φ.GG` with `art_spec` (for every τ with `τ cycZeta = cycZeta ^ u.val`), `art_neg_one : art (-1) = φ.cc`, `art_h`, `art_d` (`u.val ≡ 1 [MOD QS*q] → art u = 1 ∨ art u = φ.iod`), `art_q` (`u.val ≡ 1 [MOD QS*d] → art u ^ 2 = 1`) = (R5) (a) to (e).
`HostDer.art_surj` = (D1); `HostDer.art_ch : ((art u).1.2 : ℤ) = jacobiSym (u.val : ℤ) d` = (D2). `HostRaw.der : HostDer H` holds for every raw host, as the closing paragraph says.
The values of (f) at non-prime p: `Nat.factorization N p = 0`, so `ordCompl[p] N = N`, `ordProj[p] N = 1`; `localUnits N p` is the kernel of the identity, so I_p = {0}; `IsFrobUnit N p w` says that w is the class of p modulo N, which exists exactly when gcd(p, N) = 1; `frobUnit` is `1` otherwise, so F_p = 0. As printed.

### 3.2 The other results

The comparisons are named in the table. Points where the first audits recorded a difference and which still stand, all declared in the text:
the domain y > 0 (Lean total in y) in P1.S2.R01 to R03, P1.S3.R16, P1.S5.R14 (iv); the exclusion of the point (ξ = 1, s = 1) in P1.S1.R02,
P1.S2.R03, P1.S3.R16, R17; x > 0 and "with derived facts" in P1.S5.R13; the witness named in P1.S2.R03; the weaker hypothesis (D2) in
P1.S5.R10; the smaller K_o in P1.S5.R14 and R15.

Edge cases looked at: ψ = 1 (cyclic level {1}, G_ψ = G_ζ); K = {1}; λ ≤ 1 in the definition of windows (windows empty or one point; the
definition is still meaningful, the theorems assume λ > 1); o = 0 in a level (excluded by (H1) wherever (H) is assumed; x_1 of R15 is still
defined); N_0 = 1 and p = 0, 1 in P1.S5.R09 (f); a set W_ε containing non-positive numbers in R17 (the hypothesis is restricted to x > 0);
Y_0 negative in R16.

## 4. Part 0 against Part I (nothing edited; Part 0 as read at md5 `P0_S1.tex 206c49ec`, `P0_S2_a.tex f97c89ae`, `P0_S2_b.tex 42eac827`; these files were being edited by another auditor during this audit)

1. **λ-windows: P0.S1.R03 (4) against the definition in P1.S3.R16.** Both: "for every real Y_0 there is Y ≥ max(Y_0, 1) with [Y, Y^λ] ⊆ S", λ real. AGREE. Both add that the formal definition has only Y ≥ Y_0.
2. **Theorem A: P0.S1.R04 against P1.S3.R16 (c).** Both: ψ primitive, λ > 1, 0 < θ < 1, the set {x > 1 : G_ψ(x) ≤ x^θ} has λ-windows; conclusion L(s, ξ) ≠ 0 for ξ in Λ_ψ, re s > θ, with s ≠ 1 if ξ = 1. AGREE. The detector and the cyclic level of P0.S1.R03 (1) to (3) are those of P1.S2.R01, R02 (4).
3. **Theorem B: P0.S1.R05 with its preamble against P1.S5.R15, R13, R01, R07.** Hypotheses compared one by one: (H1) to (H5) = P1.S5.R13 for the cyclic level (in (H3), "the first sign coordinate" is the q-sign character, φ_Q under ϖ); (Z1) = the five scalar conditions; (Z2) = (Size) (i) to (vi); (Z3) = (Thin); (Z4) = (Cost) with n = |A|; (Z5) = (Rest); the bracket; the gap bound on A_0; the conclusion with both inequalities. AGREE. Differences, all declared in the comparison paragraph after P1.S5.R15 or in P1.S5.R09: cyclic level only (Part 0) against every level; raw hosts against raw hosts with derived facts; x_1(ψ, ε, c, C) against x_1(ψ, ε, C_L); the letters C, ϑ, N_𝒜, β, χ_β, G_β against C_L, θ, N, φ∘ϖ, ξ_φ, G_φ; the frame as (ν, n, A, h, a_0) against (ν, A, h, a_0).
   One difference is NOT declared, and is harmless: Part 0 takes the numbers and weights as families (a_t)_{t∈A}, (w_{u,j})_{u∈A}; P1.S5.R15 takes a_t for t in the top set and w_{u,j} for u in A_0 only. Every hypothesis and the conclusion of both forms involve only a_t with t in the top set and w_{u,j} with u in A_0 ((Z2), the gap bound), so the two theorems are equivalent (restrict, or extend arbitrarily as in the last paragraph of P1.S5.R01).
4. **The host: the paragraph "Hosts, the inert-prime count and the gap" of P0.S1, and P0.S2.R02 (2), P0.S2.R03 (a1), against P1.S5.R09.** Frame: same data (Part 0 adds n and realises A on {0, ..., n-1}). Sign group: G^× = {±1}² × A, elements ((ω_q, ω_d), ω_A) against (ω_q, ω_d, ω_A), declared in R09 (b). ι_d = ((1,-1),0), τ_1(t) = ((1,1),t), τ_2(t) = ((-1,1),t): the same elements; Φ = elements with second sign coordinate 1 = {ω_d = 1}. Raw host: q ≡ 3 (8), d ≡ 7 (16), (-d/q) = 1; Q_S ≥ 1 prime to qd, divisible by 2^{ν+2}, ν ≥ 2, (-d/p) = 1 for odd p | Q_S; E a number field, Galois over Q, gal, an element of square -d on which the Galois group acts through the second sign coordinate, an embedding into Q(ζ); art with (R5) (a) to (e): the same list as (R1) to (R5). "E is CM is not an axiom": as in R09. Place map = multiplication by art(-1) and τ_1(t) = ω ↦ c ω τ_1(t) (R5 (b)); thick places τ_2(s+u). The sentence of Part 0 on ϖ (it carries Φ, ι_d, art(-1), τ_1, τ_2, the place map, the thick places to Φ, s_d, c, top, th, the place map, the thick elements) is P1.S5.R09 (e)(1) with its new clause on τ_2 and the closing paragraph. P0.S2.R03 (a1) refers to (R1) to (R5) of P1.S5.R09 and adds the conditions of hosts over ranks. AGREE.
5. **The count.** Part 0: 𝒜(a', t, w) = 𝒜_N(a', t, w∘ϖ^{-1}) of P1.S4.R03 for the host datum, N = N_𝒜; "i odd" for "iF_p ∉ Φ" (note after P1.S4.R03); inert in Q(√-d) for "inert for D_H" (`rem:P1.S5.chid`); main term with L'/L(1, χ_d) (the same remark). AGREE.

No disagreement remains between the two printed forms in the three places named by the editors.

## 5. The appendix entries, part by part

### 5.1 A.1.1

| part | statement | verdict | used in Part I as |
|---|---|---|---|
| (a) | unique χ* modulo the conductor, primitive; χ* = 1 iff χ principal | true | P1.S1.R02 (2) |
| (b) | entire if χ non-principal; otherwise meromorphic with one simple pole, at 1; uniqueness by A.1.6 (h) on C or C∖{1} (new clause, true: {re s > 1} is a non-empty open subset of both) | true | P1.S1.R02 (3); P0.S2.R01 (2) |
| (c) | Γ meromorphic, simple poles exactly at 0, -1, -2, ..., no zeros; Γ_R holomorphic and non-zero on re s > 0 | true | P1.S1.R05, R06 (a) |
| (d) | ζ(0) = -1/2; ζ(1-s) = 2(2π)^{-s}Γ(s)cos(πs/2)ζ(s) for s outside {1, 0, -1, -2, ...}; new sentences: the excluded points are the poles of ζ(s) and Γ(s), elsewhere both sides are holomorphic (true: ζ(1-s) has its pole at s = 0, which is excluded); cos(πs/2) vanishes exactly at the odd integers (true) | true; the exception set is that of `riemannZeta_one_sub` as called in `rh_of_right` (`hnat : ∀ n : ℕ, 1 - s ≠ -n`, `h1 : 1 - s ≠ 1`) | P1.S1.R05 |
| (e) | symmetric functional equation for primitive χ with a constant rn(χ) of absolute value 1; rn(1) = 1 | true (rn(χ) = i^κ N^{1/2}/τ(χ)) | P1.S1.R06 (b); P0.S1.R02 |
| (f) | M | N, φ modulo M induces χ, (φ non-principal or s ≠ 1): L(s,χ) = L(s,φ)∏_{p|N}(1-φ(p)p^{-s}), factors non-zero for re s > 0; new sentence on why s = 1 is excluded for principal φ (true: then χ is principal, both L-functions have a pole at 1, the product is non-zero there) | true; hypothesis on the character of the smaller modulus, as in `LFunction_changeLevel` at `Imprimitive.lean:18` | P1.S1.R04 (a) |
| (g), new | ζ(s) - 1/(s-1) → γ as s → 1, s ≠ 1; γ = lim (∑_{l≤M} 1/l - log M) | true | P1.S2.R09 (N = 1); P1.S4.R09 Step 1 (same definition of γ) |

`\Lean` line: "no declaration of the archive; library theorems used: ..." is honest. For (g): `poleData.lean:167` (`riemannZeta_residue_one`), `:168` (`Real.eulerMascheroniConstant`), `:171` (`tendsto_riemannZeta_sub_one_div`), read.

### 5.2 A.1.6

| part | printed form | true | place of Part I, and what it needs | library theorem on the `\Lean` line, archive call site read |
|---|---|---|---|---|
| (a) monotone convergence | H ≥ 0 measurable on (y_0, ∞): ∫_{(y_0,T)} H → ∫_{(y_0,∞)} H in [0, ∞] | yes | `P1_S3.tex` 97 (P1.S3.R02 (b)), y_0 = 0, H = v^k e^{-ωv}: exactly this | other route: `Real.integral_rpow_mul_exp_neg_mul_Ioi`, `Real.Gamma_nat_eq_factorial`, `kernelIntegral.lean:12, 17` |
| (b) dominated convergence | H absolutely integrable on (y_0, ∞): ∫_{(y_0,Y)} H → ∫_{(y_0,∞)} H | yes | `P1_S2.tex` 116 (R04, y_0 = l), 188 (R06 Step 3, y_0 = 1): exactly this | other route: `integral_Ioi_cpow_of_lt`, `integrableOn_Ioi_cpow_of_lt` (3 files), `integral_Ioi_of_hasDerivAt_of_tendsto'` (`mellinGchiModOne.lean:105`) |
| (c) termwise integration | Θ_l absolutely integrable on an interval, ∑∫|Θ_l| < ∞: a.e. convergence, sum integrable, ∫∑ = ∑∫ | yes | `P1_S2.tex` 182 (R06 Step 2), I = (1, ∞) | `hasSum_integral_of_summable_integral_norm`, `mellinGchiModOne.lean:20`, `mellinGchiOfNeOne.lean:88` |
| (d) y = e^v | I an interval, J = exp(I): H integrable on J iff H(e^v)e^v integrable on I, equal integrals | yes (also for an empty or one-point interval) | `P1_S2.tex` 337 (R09 (b), I = (0,∞)); `P1_S3.tex` 585 (R14 (a), I = [U,(1+δ)U], which is empty for U < 0) | `integral_image_eq_integral_abs_deriv_smul` (`poleData.lean:127`, `WindowHypUOfWindowHyp.lean:51`), `integrableOn_image_iff_...` (`WindowHypUOfWindowHyp.lean:43`) |
| (e) mean value theorem | H continuous on [y, y'], differentiable inside, |H'| ≤ C: |H(y') - H(y)| ≤ C(y' - y) | yes | `P1_S4.tex` 349 (R09 Step 5) | `Convex.norm_image_sub_le_of_norm_hasDerivWithin_le`, `ZetaNonvanishing/GzLipschitz.lean:180` |
| (f) Taylor for exp | e^w - 1 - w = w²∫_0^1 (1-ϑ)e^{ϑw}dϑ; |e^w - 1 - w| ≤ |w|²e^{|w|}/2 | yes (checked: the derivative of e^{ϑw} + (1-ϑ)w e^{ϑw} is (1-ϑ)w²e^{ϑw}; values 1 + w and e^w) | `P1_S3.tex` 54 (R01 (a)): the same formula | other route: `hasDerivAt_integral_of_dominated_loc_of_deriv_le`, `IteratedDerivLaplace.lean:67` |
| (g) Heine-Borel | closed disc of radius η ≥ 0 is compact (finite subcover) | yes | `P1_S3.tex` 318 (R08; the case r < 0 is treated before the citation) | `isCompact_closedBall`, `IsCompact.elim_nhds_subcover`, `LandauFinite.lean:11, 19` |
| (h) zeros, identity theorem | D open connected, Ξ ≢ 0: zeros without accumulation point in D; Ξ = (s - z_0)^M Ξ_0 on D, Ξ_0(z_0) ≠ 0; two holomorphic functions equal on a non-empty open subset are equal | yes | `P1_S1.tex` 38, 80; `P1_S2.tex` 10 (on a disc: order of vanishing), 268, 359, 371 | `eqOn_zero_of_preconnected_of_eventuallyEq_zero` (`poleData.lean:34`), `eventually_eq_zero_or_eventually_ne_zero` (`:87`), `eq_of_eventuallyEq` (`LFunctionConj.lean:66`) |
| (i) removable singularity | Ξ holomorphic on V∖{z_0}, continuous at z_0: holomorphic on V | yes | `P1_S2.tex` 266 (R08), 323 (R09) | `differentiableOn_compl_singleton_and_continuousAt_iff` (`poleData.lean:156`), `differentiableOn_dslope` (`:51`), `has_fpower_series_dslope_fslope` (`:20`) |
| (j) Weierstrass | locally uniform limits of holomorphic functions; termwise differentiation of a uniformly convergent series | yes | `P1_S2.tex` 197 (R06 Step 4), D = {re w > σ_0}, uniform convergence | other route: `LSeries_vonMangoldt_eq_deriv_riemannZeta_div` (`mellinGchiModOne.lean:191`), `LSeries_twist_vonMangoldt_eq` (`mellinGchiOfNeOne.lean:127`) |
| (k) Cauchy's formula for derivatives | Ξ holomorphic on B(z, η), 0 < η' < η: derivatives of all orders; Ξ^{(M)}(z)/M! as a circle integral and in parametrised form | yes (parametrisation checked) | `P1_S3.tex` 13 (existence of the derivatives), 426 (R11 (a), the same two formulas) | `DifferentiableOn.hasFPowerSeriesOnBall`, `factorial_smul`, `cauchyPowerSeries`, `norm_cauchyPowerSeries_le`, `LandauCauchy.lean:19 to 31` |

No part is cited in Part I for something it does not state, and no citation of A.1.6 in Part I is without a letter.
The `\Lean` line ("no declaration of the archive; library theorems used at the places concerned; for (a), (b), (f), (j) the formalization
takes another route") is honest: every name on it occurs at the call site given above.

### 5.3 A.1.7

| part | printed form | true | used |
|---|---|---|---|
| definitions | Legendre symbol for an odd prime; Jacobi symbol for odd M ≥ 1 as the product over the prime factors with multiplicity; Kronecker symbol (z/2) for odd z (1 for z ≡ ±1, -1 for z ≡ ±3 mod 8), and equal to the Legendre symbol at odd primes | standard | P1.S5.R09 (R1), (R2), (D2); `rem:P1.S5.chid`; P0.S2.R04b (S7), P0.S2.R04g (V2) |
| (a) | periodic, multiplicative, takes the value -1: a non-principal Dirichlet character modulo p with values in {0, ±1} | yes | proof of P1.S5.R10 (c); `rem:P1.S5.chid` |
| (b) | (-1/p) = (-1)^{(p-1)/2} | yes | P1.S5.R10 (c), (HD5) |
| (c) | (2/p) = (-1)^{(p²-1)/8}, that is, 1 iff p ≡ ±1 (mod 8) | yes | P1.S5.R10 (c), p = 2 (d ≡ 7 mod 8) |
| (d) | (p/p') = (-1)^{(p-1)/2·(p'-1)/2}(p'/p) for distinct odd primes | yes | P1.S5.R10 (c) |
| (e) | M, M' ≥ 1 odd, M' ≡ 3 (mod 4): (-M'/M) = (M/M'); Legendre case | yes; it is `Formalism.HC.jacobi_neg_recip` | "the resulting identity" in P1.S5.R10 (c) |
| (f) | d prime, d ≡ 7 (mod 8): (-d/p) = (p/d) for every prime p ≠ d (Kronecker on the left); both sides 1 at p = 2 | yes ((e) with p' = d for odd p; definition and (c) at p = 2) | `rem:P1.S5.chid` (twice); P0.S2.R04b (S7) |

`\Lean` line: `jacobi_neg_recip` read (its body uses `jacobiSym.neg`, `ZMod.χ₄_nat_one_mod_four`, `χ₄_nat_three_mod_four`,
`jacobiSym.quadratic_reciprocity_one_mod_four'`, `quadratic_reciprocity_three_mod_four`, `HostFacts.lean:19-22`); `jacobi_congr` (`:25-28`,
`jacobiSym.mod_left'`); `jac_two_d` (`GaloisMapComplexConjugation.lean:290-294`, `jacobiSym.at_two`, `ZMod.χ₈_nat_mod_eight`);
`jacobiSym.mod_left`, `jacobiSym.at_neg_one` at `hostFactsS.lean:115-118`. The sentence "part (f) is stated for this exposition and is no
declaration of its own" is true.

## 6. NOT CHECKED

- **The library Mathlib.** It is not on this disk, and no network was used. For the library theorems named on the `\Lean` lines of A.1.1,
  A.1.6 and A.1.7 I read the archive call sites (files and lines above) and the report `mathlib_P1.md` (rows 14 to 16 and 20 to 53; it
  read the public documentation of November 2026). The statements of these library theorems at the pinned commit were not read. No printed
  statement of this batch rests on them: the appendix entries are classical theorems, judged as mathematics.
- **Books.** The chapter and theorem numbers of Rudin, Ahlfors, Serre, Titchmarsh, Montgomery and Vaughan and the formula numbers of the
  NIST library cited in the proofs of A.1.1 (g), A.1.6, A.1.7 were not compared with the works. The appendix says so itself.
- **Proofs.** I audited statements. Of the printed proofs I read only: the one-line proof of ϖ(τ_2(t)) = th(t); the proofs of A.1.6 (f)
  and A.1.7 (e), (f); the proof of P1.S3.R17 and of P1.S5.R15 as far as needed to compare them with the Lean bodies. The explicit threshold
  of P1.S5.R15 rests on P1.S5.R08, which is outside this batch.
- **P14.S7.R04.** Only its statement and `\Lean` line were read (to confirm the pointer in the note after P1.S5.R15). `Deduction.ch_top`
  and `CoreAtH` were read as statements; `IdentU`, `SizeData₂`, `ErrWindows`, `BNBoundsU`, `Fam`, `core`, `Tied`, `EFamC` were not unfolded.
- **Part 0** was being edited while this audit ran; section 4 holds for the files with the md5 sums given there.

## 7. Observations for the editors (nothing edited)

1. **A.1.1, the letter M.** In (f) M is a modulus dividing N; in (g) M is the bound of summation (∑_{l≤M} 1/l - log M as M → ∞). Both are
   bound inside their part, so the statement is unambiguous; P1.S4.R09 Step 1 writes γ_M with the same M as (g). If one wants one meaning
   per letter inside the theorem, rename the M of (f) (for instance to N'), not that of (g).
2. **a_0 and a_t.** In P1.S5.R15 (and in P0.S1.R05) a_0 is the generator in the frame (ν, A, h, a_0), an element of A, while (a_t)_{t∈T} are real
   numbers indexed by elements t of A; the member of this family at t = 0 would also be written a_0. The frame's a_0 occurs only inside the
   tuple, so no formula is ambiguous. A change would have to be made in Part 0, Part I, Part II and the table of symbols together.
3. **Undeclared difference of Part 0 and Part I in Theorem B:** the index sets of (a_t) and (w_{u,j}) (section 4, item 3). One clause in the
   comparison paragraph after P1.S5.R15 would close it ("the Introduction takes a_t for all t in A and w_{u,j} for all u in A; only the
   members named here enter").
4. **Blueprint (read-only).** `results_part1.jsonl` still has `Formalism.HC.exists_small_eps` as first root of P1.S3.R17 and
   `UpperTheory.Comparison₂.gmA_eq` as first root of P1.S5.R15; the printed `\Lean` lines now begin with `level_of_tiedWin` and `core_gm`,
   which are the right ones. `results_part15.jsonl` has no lines for A.1.6 and A.1.7 (proposed in `appendix_P1.md`, section 3), and its
   sketch of A.1.1 does not list the parts (a) to (g). The sketch of P1.S5.R13 omits (H3) and that of P1.S5.R15 has "C ≥ 0"; the printed
   statements follow Lean (C_L any real number, (H3) present), not the sketches.
5. **`\Lean` line of P1.S5.R09.** The new assertion ϖ(τ_2(t)) = th(t) has no declaration of its own (`toE_bij` covers ι_d, c, τ_1 and Φ);
   `Formalism.HC.Frame.tau2` exists and could be added to the line next to `Formalism.HC.Frame.tau1`. Not done: `\Lean` lines are kept.
