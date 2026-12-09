# Statement audit, batch P1_d

File audited: `sections/P1_S5.tex` (Part I, Section 5, "From the gap bound to the detector bound").
Source of truth: the Lean archive (statements and bodies read with `rhq.py sig/src/file`; structures and definitions unfolded).
Also read: `P1_S5.evidence.md` in full; the definitions of `P1_S4.tex`, `P1_S2.tex`, `P1_S1.tex` that Section 5 uses; `P0_S1.tex` (Theorem B and its preamble), `P0_S2_a.tex`, `P0_S2_b.tex` (frames, hosts, table); `P2_S1_a.tex` (recap of raw hosts, R03, R05, R06); `editorial_batch1.md` sections 2, 5, 10 (as leads).

Totals: 15 numbered results. EXACT 12 (of which 5 are correctly proved stronger forms), DEVIATION 3 (two by design and declared, one in a definition), WRONG 0.
Text edited: the definition R09 (clause (f) and the closing paragraph), clause (3) of R15, the note after R06, the remark `rem:P1.S5.chid`; the statement of R08 was moved (unchanged) to directly before its proof; three pointers ("stated before R08") were reworded. No proof became incomplete; no Ledger remark was needed.
Recompiled: `python build_section.py sections/P1_S5.tex --name P1_S5_audit`: OK, 27 pages, 0 undefined control sequences, 0 multiply defined labels, 51 undefined references, all to other files (P1.S1, P1.S2, P1.S4, P2.S1.R03/R05/R06, P14.S7.R04, P14.S8.R01, P0.S2.R04b), 2 overfull boxes above 10pt (the same two as before, in `\Lean` lines). Labels and `\Lean` lines are unchanged (checked by `diff` against the copy `build/scratch_audit_P1_d/P1_S5.before_audit.tex`).

"EXACT (stronger)" means: the printed statement implies the Lean statement of the first root, and the extra content is proved in the printed proof (checked).

## 1. Table

| id | first Lean root (of the `\Lean` line) | verdict | what differed | what was changed |
|---|---|---|---|---|
| P1.S5.R01 | `Formalism.D5.IsThickAt` (+ `thickPl`, `Th`, `PsiA`, `SizesA`, `ThinScales`, `delta2`, `fPl`, `CostWindows`) | EXACT | (Thin) carries `X_flat > 0` (Lean `ThinScales` has none; `SizesA` has it, and every user has it). The preface `x > 0`, `b > 0`, `y > 0` replaces Lean totality (`a t / b`, `1/x`, `GPsi` at `y <= 0`). (Cost) is `CostWindows x (fPl H) b eta theta` with `fPl = |Phi| = 2|H|` (as it is applied in `core`, `ch_core`). | none |
| P1.S5.R02 | `Deduction.CharacterBalanceMoves.th_le` | EXACT | (ii) = `th_le` hypothesis by hypothesis (the unused Lean hypothesis `0 < b'` is kept; `LipW` is P1.S4.R11); (i) = `thick_filter`, `thick_inj`; (iii) = the step `hK` of `core` | none |
| P1.S5.R03 | `Deduction.CharacterBalanceMoves.sum_A` | EXACT | (i) = `sum_A`, (ii) = `sum_Th` (with `y > 0`), (iii) = `card_PsiA_index` | none |
| P1.S5.R07 | `...ThickSetMeanBounds.proposition_size_bound` (`GrowthSizeBound`, `SizeWindows`) | EXACT | the explicit hypothesis `k > 0` (needed to write `m^2/k`) is implied by `x m <= k`, `x^(1/2-eps) <= m`, `x >= 3`; Lean has none (division by zero). The bracket term `nT2*k*b*x^eps/(n*(n*x^(-eps)))` is printed as `n_2 k b x^(2 eps)/n^2` (`n >= 1`, `x > 0`) | none |
| P1.S5.R04 | `Deduction.CharacterBalanceMoves.core` | EXACT | nothing | in the proof, "(H1)" now reads "(H1) of P1.S4.R01" (see PART 0, item 9) |
| P1.S5.R05 | `UpperTheory.Comparison₂.tops_sum` | EXACT (stronger) | printed for an arbitrary subgroup of index `o` (this is `tops_sum_gen`, (i)); `tops_sum` is (ii) for a frame, where `phi.o` is the index (`Frame.index_A0_eq_o`) | none |
| P1.S5.R06 | `Deduction.CharacterBalanceMoves.one_char` | DEVIATION (by design, declared) | the printed lemma is the instance of `one_char` at `rho = |M| x^(-1+eps)`, `Ko = |K_o|`, `L = |C_L| log x`, `R = c_* x^(1/4) x^eps`, joined with the steps `r1`, `r2`, `r3`, `hone`, `hY` of `ch_core`. The note after the statement said only that the formal lemma is "a lemma of its own", not that it is more general | note extended: it now says in which generality the formal lemma is stated; pointer "(K0) to (K3) stated before R08" reworded |
| P1.S5.R08 | `Deduction.ch_core` | EXACT (stronger) | explicit threshold `max(3, 26^(8/(3 eps)), (|M| c_*)^4)` (Lean: `∃ x1` after `C eps CE Ko c M`); hypothesis `|c| <= 1` dropped (unused in the Lean body: checked). All other hypotheses in the Lean order and form | statement moved, unchanged, to directly before its proof; the two bridging sentences deleted; the remaining note now also says that the formal threshold is existential |
| P1.S5.R09 | `Formalism.HC.Frame` (+ `HostRaw`, `HostDer`, `toE`, `recH`, `arith`, `chr`, `cftData`, ...) | DEVIATION | (f): at natural numbers `p` that are not prime the printed datum had `F_p = 0`; Lean (`cftData`, `frobUnit`) has `F_p = alpha(p mod N_0)` if `gcd(p, N_0) = 1` and `0` otherwise. The text justified this by "the values at non-prime `p` never enter", which is false for the `d`-term of the count of a datum with composite `d` (`askD` uses `frob d`, `inertia d`). Closing paragraph: (D1), (D2) were said to be proved "for the hosts constructed in Part II (P2.S1.R03)"; Lean (`HostRaw.der`) and Part II (P2.S1.R05 (a), R06 (i)) prove them for every raw host. Everything else, in particular (R1) to (R5) and (D1), (D2), agrees field by field (section 3.3) | (f) now gives the Lean values; the sentence on "never enter" is restricted to what is true; closing paragraph corrected |
| P1.S5.R10 | `UpperTheory.Comparison₂.hostFactsS` | EXACT (stronger) | assumes only (D2) (Lean: `HostAx`; the proof uses `der.art_ch` only: lines 11 and 115 of the file); `S` = prime divisors of `Q_S q` = `insert q small` | none |
| P1.S5.R11 | `...LHost.primitive_value_primitive` | EXACT | (iii) = `PrimValPrimitive` (`N ≠ 0`, `n ≠ 0`); (i) = `trivial_on_inertia_iff` + `inertia_conductor`; (ii) = `cosetMean_eq_primitive` | none |
| P1.S5.R12 | `UpperTheory.Comparison₂.prim_read` | EXACT (stronger) | assumes only (D1) (Lean: `HostAx`; uses `art_surj` only). (iv) fixes the compatible function (`HostAddCharCompatible`) off the trivial character and proves that `ell_H` is compatible (uniqueness by (I4); Lean: `log_deriv_L_one_congr_primitive`). `y > 0` | none |
| P1.S5.R13 | `Formalism.HC.EAtH` | EXACT | six fields = (i) to (v) ((v) = `bdG` and `bdL`), with `Xp`, `Xm`, `Bounded`, `Kept`, `KeptInXp`, `ExceptionalCharacterKept`, `Shares`, `lam` unfolded and translated by the dictionary. `x > 0` and "with derived facts" are added so that (iv), (v) are defined (Lean: total) | none |
| P1.S5.R14 | `UpperTheory.Comparison₂.charsA` | EXACT (stronger) | (iii) = `charsA` with `K_o` summed over `xi ≠ 1` (Lean `koOf` sums over all of `KEPT`; `CharsA` asks the bound only for `psi ≠ 0`) and for `ell_H` (Lean: any compatible `ell`; same by R12 (iv)); (iv) = `gmA_eq`, (v) = `sigA_le`, (i) = `gmA_eq_triv`, (ii) = `card_PsiA` and steps of `gmA_eq` | pointer "(K0) to (K3) stated before R08" reworded |
| P1.S5.R15 | `UpperTheory.Comparison₂.gmA_eq` | DEVIATION (by design, declared) | the printed theorem is not the first root (which is R14 (iv)) and is no single declaration: it is `ch_core` fed by `hostFactsS`, `charsA`, `gmA_eq`, `sigA_le`, that is, lines 55 to 74 of the proof of `core_gm` with the gap bound as a hypothesis in place of `ch_top`. Checked hypothesis by hypothesis (section 2). Explicit threshold, independent of `c`. The text after the statement says this | clause (3): the gap was referred to P1.S4.R03, which needs weights at every class and `a_t > 0`; a pointer to the last paragraph of R01 was added (as in R08) |

## 2. Details and Lean evidence for the deviations

### R06

`lemma one_char (A0) (Kp) (D) (ell) (TT) (y : H → ℝ) {x Cd c ρ Ko L R : ℝ} (hx : 3 ≤ x) (hCd : 0 ≤ Cd) (hy : ∀ t ∈ TT, |y t - x| ≤ 1) (hDer : DerivInt D ell Cd) (hρ : 0 ≤ ρ) (hKo : 0 ≤ Ko) (h0K : 0 ∈ Kp) (hsg : ∀ ψ ∈ Kp, ψ sgc0 = 1) (h2 : ∀ ψ ∈ Kp, (¬ ∀ h, ψ (0,h) = 1) → ‖(∑ t ∈ TT, ψ (0,t)) - c * |TT|‖ ≤ ρ * |TT|) (hK : ∀ ψ ∈ Kp, ψ ≠ 0 → ‖ell ψ‖ ≤ Ko) (h3 : ∀ ψ ∈ PsiA A0, ψ ∉ Kp → ‖ell ψ‖ ≤ L) (r1 : Cd ≤ R) (r2 : log (x+1) + Cd + Ko + ρ * (x * (log x + Cd + Ko)) ≤ R) (r3 : log (x+1) + Cd + L ≤ R) (ψ) (hψ : ψ ∈ PsiA A0) : |TT| * (vv Kp D ell c x ψ - R) ≤ ∑ t ∈ TT, (ψ (e1 t) * GPsi D ell ψ (y t)).re`.
The printed display (onechar) is this at `ρ = |M| x^(-1+ε)`, `Ko = |K_o|`, `L = |C_L| log x`, `R = A1 * (x^(1/4) * x^ε)`; the printed (r1), (r2), (r3) are the Lean `r1`, `r2`, `r3` of `ch_core` (lines 403 to 418); the first display of the lemma is `hY` (lines 427 to 439), with `|PsiA| ≤ M ≤ |M|` and `|M| * A1 ≤ x^(1/4)`. The printed statement is therefore true and its proof follows the Lean, but it is weaker than the first root. The blueprint asks for this form. Change: the note after the `\Lean` line now states that in the formal lemma arbitrary real numbers stand in the places of the four quantities, with (K1) to (K3) and the three inequalities as hypotheses, and that neither ε nor a bound for `|Psi_{A_0}|` occurs there. The statement itself is unchanged apart from the pointer.

### R09

(f). `def cftData (q1 d : ℕ) (r : (ZMod N)ˣ →* Multiplicative (E0 × H)) : ArithData H where q1 := q1; d := d; inertia p := toAddSubgroup' ((localUnits N p).map r); frob p := toAdd (r (frobUnit N p))`, `localUnits N p := (ZMod.unitsMap (Nat.ordCompl_dvd N p)).ker`, `frobUnit N p := if h : ∃ w, IsFrobUnit N p w then h.choose else 1`, `IsFrobUnit N p w := (w.cast : ZMod (ordCompl[p] N)) = p ∧ (w.cast : ZMod (ordProj[p] N)) = 1`. For `p` not prime `Nat.factorization N p = 0` (Mathlib; the archive uses `Nat.factorization_eq_zero_of_not_prime` in this sense), so `ordProj[p] N = 1`, `ordCompl[p] N = N`: the inertia group is trivial and the Frobenius element is `r` of the class of `p` if that class is a unit, and `r 1 = 0` otherwise. Printed before: "`I_p = {0}`, `F_p = 0` if `p` is not prime; the values at the natural numbers `p` that are not prime never enter (P1.S4.R01)". The closing paragraph of the definition described the Lean values correctly, so the printed datum was knowingly a different object at non-prime indices. The reason given is not right in general: `askD D N a t w = ∑ i ∈ Icc 1 N, ∑ g ∈ filter (g - i • D.frob D.d ∈ D.inertia D.d ∧ ¬ InPhi g), ...` uses the index `d`, and in (f) `d` is an arbitrary natural number. No printed result is affected (coefficients use primes only; R04, R08, R15 form the count for host data, where `d` is prime), which is why this is a deviation and not an error. Change: (f) now defines `F_p = alpha(p mod N_0)` if `gcd(p, N_0) = 1` and `F_p = 0` otherwise at non-prime `p`, and says that these values enter none of the results of the section, with the two reasons; the last sentence of the closing paragraph was adapted.

Closing paragraph. `theorem HostRaw.der {φ : Frame} (H : HostRaw φ) : HostDer H` and `def HostAx.ofRaw (H : HostRaw φ) : HostAx φ := ⟨H, H.der⟩`; `Der.art_surj : Function.Surjective H.art` and `Der.art_ch` are proved for every `H : HostRaw φ` (from `art_spec`, `gal`, `sqd`). In the paper these are P2.S1.R05 (a) and P2.S1.R06 (i), stated for an arbitrary raw host ("From now on we fix a raw host ..."). The printed sentence "For the hosts constructed in Part II, (D1) and (D2) are proved there (P2.S1.R03); in this section they are hypotheses" understated this and pointed to the construction instead of the two results. Replaced by: every raw host satisfies (D1) and (D2), proved in Part II from (R3) to (R5) (P2.S1.R05 (a), P2.S1.R06 (i); for the constructed hosts also read off the formula for art); in this section they are hypotheses so that the section does not depend on Part II; the formalization proves its longer list for every raw host.

### R15

`core_gm : ∀ (Λ : Level) (eD eL K cHH eK C eps : ℝ), 0 < eps → ∃ x1, ∀ x ≥ x1, ∀ (φ : Frame) (H : HostAx φ) (TT : Finset φ.A), EAtH Λ H.toHostRaw TT x eps C → CoreAtH H.toHostRaw TT eD eL K cHH eK eps x → Λ.Gm x ≤ x ^ (1/2 + (eD + eL + 7) * eps)`.
Its body applies `ch_core (max (eD + eL) 0 + 3) eps C (koOf Λ) (3 * Λ.o + 1)⁻¹ (4 * Λ.o)` with `hostFactsS φ H`, the five scalar hypotheses, `SizesA`, `ThinScales`, `CostWindows`, `RestSize`, `T2 ⊆ A0` (all taken from `CoreAtH`), `charsA Λ φ H TT _ _ C ell hx0 hE hell`, and the gap bound from `ch_top`; then `gmA_eq`, `sigA_le` and `1 + 4 o ≤ x^eps`. The printed theorem has exactly these inputs, with (3) in place of `ch_top`:
- (1) = `EAtH` (R13); (2) = `0 < b`, `0 ≤ aE`, `0 < k`, `m ≤ x^(1/2+ε/2)`, `x*m ≤ k`, `SizesA`, `ThinScales`, `CostWindows x (fPl A) b η θ`, `RestSize ε x |A| |TT| |T2| m b k aE`; `T2 ⊆ A0` is in the list of data; the host datum is R10; (K0) to (K3) are R14 (iii);
- `ell` is any `HostAddCharCompatible` function in Lean and `ell_H` in the text: the same off the trivial character by R12 (iv), and neither `GPsi` at the trivial character nor `MAIN` (which uses `ell chC`, `chC ≠ 0`) sees the value there;
- conclusion `x^(1/2+(c+3)ε) + 4 o x^(1/2+ε) ≤ x^(1/2+(c+4)ε)`: with `c = eD + eL + 3` this is the Lean exponent `eD + eL + 7`;
- threshold: `max(3, 26^(8/(3ε)), (4 o c_*)^4, (1+4o)^(1/ε))` is a valid witness for Lean's `max x₁ x₃` (`x₂` belongs to `ch_top`); `c_*` is the Lean `A1` at `M = 4 o`, with the printed `K_o` (sum over `ξ ≠ 1`) at most `koOf Λ`.
The first root of the `\Lean` line, `gmA_eq`, is the statement of R14 (iv), not of R15; `core_gm` is third on the line. The text after the statement declares the relation to the formalization. Change in the statement: clause (3) referred the gap to P1.S4.R03 only, where weights are given at every class and `a_t > 0`; the weights of R15 are given for `u ∈ A_0` only, so the pointer to the last paragraph of R01 (which settles this, and needs (Size), `x > 1`, `d ≥ 1`) was added, as R08 already had it.

## 3. Proof-level check

### 3.1 Declarations whose bodies were read now (marked STATEMENT-READ, INFERRED or "not read" in the evidence file)

| declaration | unit | body says | printed step | verdict |
|---|---|---|---|---|
| `Formalism.D5.thickPl`, `IsThickAt` | R01 (a) | `thickPl t = ((0,1),t)`; `IsThickAt T2 u0 ρ := ρ ∈ T2.image (fun t => thickPl (t + u0))` | definition (a) | same |
| `Formalism.D5.thick_filter` | R02 (i) | `filter (¬ InPhi (g + topPl t) ∧ IsThickAt T2 u0 (cconj + g + topPl t)) = T2.image (s ↦ ((1,0), s+u0-t))`, by cases on the two sign coordinates | (i), proved by the same case analysis | same |
| `Formalism.D5.thick_inj` | R02 (i) | injectivity of `s ↦ ((1,0), s+u0-t)` on all of `H` | last sentence of the proof of (i) | same |
| `CR.norm_avg_le` | R02 (ii) | `‖(1/|Φ|) ∑_{g∈S} ∑_ψ ψ(-g) F g ψ‖ ≤ 2 |Φ| K` if `|S| ≤ |Φ|`, `‖F g ψ‖ ≤ K`, `0 ≤ K` | the final estimate `(1/|Φ|)·|Φ|·2|Φ|·Δ` | same |
| `CR.card_S_le` | R02 (ii) | a subset of `{g : ¬InPhi (g + topPl t)}` has at most `|Φ|` elements | "the outer sum has `|G∖Φ| = |Φ|` terms" | same |
| `CR.card_char` | R02 (ii) | number of characters of `E0 × H` is `2 |Φ|` | "the inner sum has `2|Φ|` terms" (conventions of the section) | same |
| `CR.De_re` | R02 (ii) | `(De D ell a t w).re = balTop (host D ell) a t w` (unfolding; `ψ(-g) = conj ψ(g)`) | the formula (diff) is written with De directly | same content |
| `CR.partner_inPhi` | R02 (ii) | `¬InPhi (g + topPl t) → InPhi (cconj + g + topPl t)` | "by P1.S4.R04 (i), `ρ_t(g) ∈ Φ`" | same |
| `CR.GC_host` | R02 (ii) | `GC (host D ell) ψ y = GPsi D ell ψ y := rfl` | no step needed | same |
| `SZ.rp` | R07 | `x^(u+v) = x^u x^v` | used throughout | same |
| `SZ.nT_bound` | R07 | `x^(-ε/8) n/2 ≤ nT → n ≤ 2 nT x^(ε/8)` | (sz2) | same |
| `SZ.T1` | R07 | `nT aE ≤ 2Y (nT m b)` from `x ≤ X m`, `X ≤ Y`, `aE ≤ 2xb` | "First term" | same |
| `SZ.T2` | R07 | `nT aE (m²/k) ≤ 2Y (nT m b)` via `m²/k ≤ m/x` | "Second term" | same |
| `SZ.T3` | R07 | `m (2n m b x^ε) ≤ 4Y (nT m b)` via `m x^ε x^(ε/8) ≤ Y` and `nT_bound` | "Third term" | same |
| `SZ.T4` | R07 | `m (nT2 k b x^ε/(n (n x^(-ε)))) ≤ 2Y (nT m b)` via `nT2 k x^(2ε)/n² ≤ n x^(1/2+ε)` and `nT_bound` | "Fourth term" | same |
| `toE_bij` | R09 (1) | `toE` bijective, `iod ↦ sgc0`, `cc ↦ cconj`, `tau1 t ↦ (0,t)`, `g ∈ Psi ↔ InPhi (toE g)`; `toE g = ((sgn2 g.1.2, sgn2 g.1.1), g.2)` (the first coordinate of `E0` is the `d`-sign) | assertion (1), proved directly | same |
| `chr_bij` | R09 (2) | `chr` bijective, `0 ↦ 1`, `chC ↦ φ.chC`, `psC ↦ φ.psC`, `PsiA ↔ TrivialOnFirstFactor`, `Xp ↔ PsiA ∧ ψ sgc0 = 1` | assertion (2), stated for the inverse map and with the additional case of `X^-` (proved in the text) | same, printed slightly stronger |
| `mem_localUnits_iff` | R09 (f), R10 | `u ∈ localUnits N p ↔ u.val ≡ 1 [MOD ordCompl[p] N]` | definition of `U_p` | same |
| `exists_unit_crt` | R09 (3), R10 (H5) | Chinese remainder theorem for units, `N = a b`, `a`, `b` coprime | proof of (3); the class with `z ≡ 1 (Q_S q)`, `z ≡ -1 (d)` | same |
| `frobenius_unit_spec`, `frobUnit_modEq`, `unramified_spec`, `mem_inertia_iff` | R09 (3), R10 | existence and uniqueness of the Frobenius unit; `p ∤ N`: `localUnits = ⊥` and Frobenius unit = class of `p` | (3); (H3) | same |
| `parts_of_eq` | R10 (a) | `N = p^k m`, `p ∤ m`, `m ≠ 0` gives `ordProj = p^k`, `ordCompl = m` | "`v_d(N_0) = 1` and `N_0^{(d)} = Q_S q`" | same |
| `jac_two_d` | R10 (c) | `jacobiSym 2 d = 1` from `d % 8 = 7` | case `p = 2` | same |
| `jacobi_neg_recip` | R10 (c) | `r % 4 = 3`, `p` odd: `jacobiSym (-r) p = jacobiSym p r` | the displayed chain for odd `p` (supplement and reciprocity; for primes `p ≠ d`) | correct proof of the instance used |
| `jacobi_congr` | R10 (H4) | `x ≡ y [MOD p] → jacobiSym x p = jacobiSym y p` | "`(z_p/d) = (p/d)`", "`z ≡ 1 (d)` gives `(z/d) = 1`" | same |
| `Gz_eq` | R12 (iii), P1.S2 | `Formalism.Gz y = An.G y ∧ An.G y = Deduction.G y` for every real `y` | "`g_1 = G_ζ`" with the remark of P1.S2 on the three copies | same |
| `gChi_eq` | R12, P1.S2 | `An.gChi ψ.χ y = Deduction.Gchi ψ.χ y` for primitive `ψ` | same remark (two copies, equal for primitive characters) | same |
| `HostRaw.kept_iff` | R14 | `H.Kept S θ ↔ H.prim θ ∈ S` | the definition `K = {φ : ξ_φ ∈ K}` of the kept set | same |
| `Lnk.log_deriv_L_one_congr_primitive` | R12 (iv) | two primitive characters equal on all `n ≠ 0` have the same `logDerivativeAtOne` (they are equal: change of level to `N1 N2`, conductor) | first part of (iv), proved through (I4) | same |
| `Lnk.char_at` | on the `\Lean` line of R12 | see 3.2 | not a statement of R12 | belongs to P14.S6.R04 |

Mathlib declarations called by the bodies read (`DirichletCharacter.mem_conductorSet_iff_conductor_dvd`, `factorsThrough_iff_ker_unitsMap`, `conductor_dvd_level`, `conductor_changeLevel`, `changeLevel_injective`, `changeLevel_primitiveCharacter`, the `jacobiSym` reciprocity lemmas, `ZMod.χ₄`, `ZMod.χ₈`, `Nat.factorization`): NOT CHECKED against source. There is no Mathlib source under `E:/Riemann Hypothesis/lean-archive` (no `.lake` or `Mathlib` folder; only `lake-manifest.json`). The printed text does not rest on them: the facts on conductors are proved in the text as (I1) to (I4), which I checked line by line (correct), and the reciprocity law is cited.

### 3.2 `Formalism.MainNotions.Lnk.char_at`

`theorem char_at {D : D7} (L : SizeData₂ D) (x eps c6 C5 : ℝ) : Char_at L x eps c6 C5`, where `Char_at` says: for the frame `e` of the point and the datum `AD = arithOf D.host.toHostRaw` there is `ell : AddChar (E0 × e.A) ℂ → ℂ` such that (1) `ell` is compatible in the sense of `HostAddCharCompatible` (for every `ψ ≠ 0` and every primitive `χ` with `χ n = primVal AD ψ n` for `n ≠ 0`: `ell ψ = logDerivativeAtOne χ`); (2) `L.logDerivativeAtOne = (ell chC).re`; (3) `ChThin_at D x eps c6 → ThinScales AD ell (exp (x^(eps/3))) (exp (-(c6 * x^(eps/8))))`; (4) `ChQD_at D x eps C5 → ValuesAtX AD ell x eps C5`. It is a statement about a point (`D7`) with its size data, used by `dl_at_of` and `charF` (same directory). In the paper it is stated and used in P14.S6.R04 (part (c); its `\Lean` line lists `Lnk.char_at`, `Lnk.Char_at`, `Lnk.charF`), and the definition `Char_at` is the clause (Char) of P14.S7.R00a. Of R12 it touches only conjunct (1), whose paper form is the last sentence of R12 (iv) ("the function `ell_H` has this property"). The `\Lean` line of R12 was left as it is (rule of the assignment); the editors may remove the name there.

### 3.3 `HostRaw` against (R1) to (R5); `HostDer` against (D1), (D2)

| printed | Lean field(s) of `Formalism.HC.HostRaw` | agrees |
|---|---|---|
| (R1) primes `q`, `d`, `q ≡ 3 (8)`, `d ≡ 7 (16)`, `(-d/q) = 1` | `q`, `d`, `hyp : HostHyp q d` = `q.Prime ∧ d.Prime ∧ q % 8 = 3 ∧ d % 16 = 7 ∧ jacobiSym (-(d:ℤ)) q = 1` | yes |
| (R2) `Q_S ≥ 1` | `QS`, `QS_pos : 0 < QS` | yes |
| (R2) `ν ≥ 2` | `two_le_e : 2 ≤ φ.e` | yes |
| (R2) `2^(ν+2) ∣ Q_S` | `tower_dvd` | yes |
| (R2) `gcd(Q_S, qd) = 1` | `QS_coprime : Nat.Coprime QS (q * d)` | yes |
| (R2) `(-d/p) = 1` for odd primes `p ∣ Q_S` | `QS_split : ∀ l, l.Prime → l ≠ 2 → l ∣ QS → jacobiSym (-(d:ℤ)) l = 1` | yes |
| (R3) number field `E`, Galois over `Q`, isomorphism gal | `E`, `instField`, `instNF`, `galois : IsGalois ℚ E`, `gal : (E ≃ₐ[ℚ] E) ≃* φ.GG` | yes |
| (R3) `ς² = -d`, `σ(ς) = gal(σ)_d ς` | `sqd`, `sqd_sq`, `gal_sqd` (coordinate `(gal σ).1.2`, the second sign) | yes |
| (R4) `Q(ζ)`, `ζ` a primitive `N`-th root of unity, a field homomorphism `E → Q(ζ)` | `cycEmb : E →ₐ[ℚ] CyclotomicField (QS*q*d) ℚ`, `cycZeta`, `cycZeta_prim` | yes |
| (R5) homomorphism art | `art : (ZMod (QS*q*d))ˣ →* φ.GG` | yes |
| (R5)(a) | `art_spec` (`τ cycZeta = cycZeta ^ u.val → cycEmb (gal.symm (art u) x) = τ (cycEmb x)`) | yes |
| (R5)(b) | `art_neg_one : art (-1) = φ.cc` | yes |
| (R5)(c) | `art_h` (`φ.hH (art u).2 = hcl φ.e v` for the unit `v` with the residue of `u`) | yes |
| (R5)(d) | `art_d` (`u.val ≡ 1 [MOD QS*q] → art u = 1 ∨ art u = φ.iod`) | yes |
| (R5)(e) | `art_q` (`u.val ≡ 1 [MOD QS*d] → art u ^ 2 = 1`) | yes |

No field of `HostRaw` is missing from (R1) to (R5), and no printed axiom lacks a field. Frame: `e`, `ord`, `grp` (a group on `Fin ord`), `h0` surjective onto `Additive (HGrp e)`, `gen0`, `∀ k : ℤ, h0 (k • gen0) = 0 → k • gen0 = 0`: this is (a), up to the realisation of `A` on `Fin ord`.
`HostDer` has 30 fields. (D1) = `art_surj : Function.Surjective H.art`. (D2) = `art_ch : ∀ u, (((H.art u).1.2 : ℤˣ) : ℤ) = jacobiSym (u.val : ℤ) H.d` (Jacobi symbol at the prime `d` = Legendre symbol). The other 28 fields (`cm`, `conj_iff`, `finrank_E`, `finrank_F`, `mem_F`, `cmType`, `ps_root`, `ps_d`, `frob`, `frob_any`, `inertia`, `decomp`, `inertia_d`, `decomp_typeI`, `decompConj`, `unramEF`, `splitK`, `ordinary`, `eta`, `diffSupport`, `principal`, `unimodular`, `discr_sq`, `discr_primes`, `rd_ge`, `rd_le`, `rd_sq_ge`, `norm_mu`) are not used by the declarations of Section 5: in the directory of `prim_read`, `charsA`, `hostFactsS` the only uses of `.der` are `HostDer.art_surj H.der` (PrimInj 13, PrimRead 72, charsA 57) and `H.der.art_ch` (hostFactsS 11, 115).

### 3.4 Positivity of the weights on Φ where the gap is used

`gapA` is total in Lean. In the text the gap occurs in R01 (closing paragraph), R04, R08, R15.
- R04: (Size) (iii) gives `w_{u_0,j} > 0` on Φ for `u_0 ∈ A_0`; (Size) (ii), `b > 0`, `x ≥ 3` give `a_t > 0`; `d` is prime. In `core` the balance identity is applied with exactly these facts (`hapos`, `hwpos u0 hu0 j`, and `hN` for `N ≥ a_t/w(ρ)`, `ρ ∈ Φ`).
- R08: (Z) contains (Size) and `b > 0`; `x ≥ x_1 ≥ 3`; the statement points to the closing paragraph of R01.
- R15: as R08; the pointer was missing in clause (3) and was added.
The gap is used at classes `u ∈ A_0` only, and the weights are given and positive there. Correct.

### 3.5 The statement of R08 (moved)

Before: the statement stood between R07 and R04, its proof after the proof of R06, with a three-sentence paragraph after the `\Lean` line. Logical order: the statements and proofs of R04, R05, R06 use the notation paragraph ("Notation for the abstract upper bound": `wt_κ`, `G_K`, `Σ_K`, `c_*`, (K0) to (K3), (Z)) and not R08; the proof of R08 uses R06, R04, R07 in this order. So the move is possible. Done (script `build/scratch_audit_P1_d/move_r08.py`):
- the theorem environment and its `\Lean` line were moved, unchanged, to directly before the proof; the proof now begins with a plain `\begin{proof}`;
- the two bridging sentences ("The proof of R08 uses ... and is given after the proof of R06. The statements and proofs of R04, R05, R06 do not use R08; ...") were deleted; the third sentence (the unused hypothesis `|κ| ≤ 1`) was kept after the `\Lean` line and now also says that the formal statement asserts only the existence of a threshold and that its proof needs `x ≥ 3`, `x^(3ε/8) ≥ 26`, `x^(1/4) ≥ |M| c_*`;
- the notation paragraph stays where it was (now directly before R04) and lists the results that use it;
- the three pointers "stated before R08" (in R06, R14 (iii), R15 (2)) now read "of the notation paragraph before R04";
- the header comment of the file was updated.
The order of the results in the file is now R01, R02, R03, R07, R04, R05, R06, R08, R09 to R15, and the printed numbers follow this order. The evidence file `P1_S5.evidence.md` (not edited) still describes the old placement.

### 3.6 The remark `rem:P1.S5.chid`

Claim: `ξ_{φ_C}` is the Legendre symbol modulo `d`, "which, as `d ≡ 3 (mod 4)`, is the quadratic character `χ_{-d}` of `Q(√-d)`". The first part was proved in the remark (correct: `φ_C ∘ ϖ` is the `d`-sign character, (D2), (I4)). The second part was asserted without proof. It is true: for a prime `d ≡ 3 (mod 4)` and an odd prime `p ≠ d`, `(-d/p) = (p/d)` (the computation of step (c) of R10 uses nothing else), and `(2/d) = 1 = (-d/2)` for `d ≡ 7 (mod 8)` (Kronecker symbol; `-d ≡ 1 (mod 8)`). Part 0 defines `χ_{-d}` as the Legendre symbol modulo `d` (P0.S2.R04b (S7): "where `χ_{-d}` is the Legendre symbol modulo `d` ...; since `d ≡ 3 (mod 4)`, it is the character `(-d/·)` of `K_d`"). Change: the remark now says that the Legendre symbol modulo `d` is the character denoted `χ_{-d}` (with the pointer to Part 0), and, after the proof of the first part, gives the two-line reason for "quadratic character of `Q(√-d)`" in the sense `(p/d) = (-d/p)` for every prime `p ≠ d`. The remark is still not used in any proof.

### 3.7 The citation of quadratic reciprocity in R10

"Serre, A Course in Arithmetic, Chapter I, §3, Theorems 5 and 6". From memory this is right (Chapter I, §3: Theorem 5 gives `(1/p)`, `(-1/p)`, `(2/p)`; Theorem 6 is the reciprocity law), but NOT CHECKED against the book (no copy, no network). The use is correct: the first supplement, the second supplement at `d ≡ 7 (8)`, and the law for the distinct odd primes `p`, `d`, with `(d-1)/2` odd. Lean: `jacobi_neg_recip` (through Mathlib's `jacobiSym.quadratic_reciprocity_one_mod_four'`, `..._three_mod_four`), `jac_two_d` (`jacobiSym.at_two`), `jacobiSym.at_neg_one`. Appendix A.1 (entries A.1.1 to A.1.5 as read) has no entry for the law. Part II cites Ireland and Rosen, Chapter 5, for the same facts ((ANT5) of P2.S1): two different books for one fact in the paper.

## 4. PART 0

Compared: Theorem B (res:P0.S1.R05) with its preamble (frames, raw hosts, count, (H1) to (H5), (Z1) to (Z5)) against res:P1.S5.R01, R09, R13, R15; frames and hosts in res:P0.S2.R02 (2), res:P0.S2.R03 (a) and the table res:P0.S2.R06 against res:P1.S5.R09. No Part 0 file was edited. The mathematical content agrees in every hypothesis; the differences are these.

1. Raw host, derived facts. P0.S1 (Theorem B): "let $H$ be a raw host over a frame $(\nu,A,A_0)$". P1.S5.R15: "Let $\mathcal H$ be a raw host with derived facts over a frame $(\nu,A,h,a_0)$". Lean: `core_gm` takes `H : HostAx φ`; `HostRaw.der` proves `HostDer H` for every raw host. Both are true; the passage between them is P2.S1.R05 (a), R06 (i), which the closing paragraph of R09 now states. Part 0 does not say why the derived facts need not be assumed.
2. What a raw host consists of. P0.S1: "A raw host over the frame ... consists of primes $q\equiv3\ (8)$ and $d\equiv7\ (16)$, an integer $Q_S$, a CM field $E\subseteq\mathbb Q(\zeta_{Q_Sqd})$ containing $K_d=\mathbb Q(\sqrt{-d})$ and an isomorphism $\mathrm{Gal}(E/\mathbb Q)\cong G$ under which the Artin map ... satisfies the congruence axioms listed there". P1.S5.R09 (R3), (R4): "A number field $E$ that is Galois over $\mathbb Q$", "a homomorphism of fields $\jmath\colon E\to\mathbb Q(\zeta)$". Lean: `[NumberField E]`, `galois : IsGalois ℚ E`, `cycEmb : E →ₐ[ℚ] CyclotomicField (QS*q*d) ℚ`; that `E` is CM is the derived fact `HostDer.cm` (P2.S1.R05 (d)), not an axiom. The summary of Part 0 also leaves `(-d/q) = 1`, `ν ≥ 2` and the conditions on `Q_S` to "the congruence axioms listed there", although they are not conditions on the Artin map.
3. Frame. P0.S1: "an integer $\nu\ge0$, a finite abelian group $A$ of order $n$ with a surjection ..., and a cyclic subgroup $A_0$ on which this surjection is injective", written $(\nu,A,A_0)$. P0.S2.R02 (2): $(\nu,n,A,h,a_0)$ with the group on $\{0,\dots,n-1\}$. P1.S5.R09 (a): $(\nu,A,h,a_0)$. Lean: `e`, `ord`, a group on `Fin ord`, `h0`, `gen0` (the generator is a datum). Three notations for one object; no disagreement in content.
4. The group $G$. Part 0 writes $G=\{\pm1\}^2\times A$ (multiplicative signs), $\Phi\subset G$ the elements with second sign $1$, $\tau_1(t)=((1,1),t)$, $\tau_2(t)=((-1,1),t)$, characters $\beta$, $\chi_\beta$, $G_\beta$. Part I writes $G=E_0\times A$ (additive), $G^\times$ for the sign group, the dictionary $\varpi$, $\mathrm{top}(t)$, $\mathrm{th}(t)=((0,1),t)$, characters $\varphi$ of $G$ and $\vartheta$ of $G^\times$, $\xi_\varphi$, $G_\varphi$. Under $\varpi$ they agree ($\varpi(\tau_1(t))=\mathrm{top}(t)$, $\varpi(\tau_2(t))=\mathrm{th}(t)$, $\varpi(\omega)\in\Phi\iff\omega_d=1$; Lean `toE_bij`). In Part 0 the host is $H$; in Part I $H$ is a finite abelian group and the host is $\mathcal H$.
5. Threshold. P0.S1: "There is a real number $x_1=x_1(\psi,\varepsilon,c,C)$" (also `x_1(\psi,\varepsilon,c,4)` in res:P0.S1.R10, Step 4, and in res:P0.S2.R04, level 9). P1.S5.R15: explicit, "let $x_1(\psi,\varepsilon,C_L)$ denote the number $x_1$ defined above", and "it does not depend on $c$". Lean: `ch_core (C ε CE Ko c M) ... : ∃ x1, ...` (formally after `C`); the value in the proof is `max 3 (max x₁ x₂)` with `x₁`, `x₂` independent of `C`. Part 0 says after the theorem that `c` does not enter. One number, written with four arguments in Part 0 and three in Part I.
6. Level. Part 0 states Theorem B for the cyclic level of `ψ` only; P1.S5.R15 for every level `(K,o,ξ^*)` (Lean: every `Level`), with the cyclic level as the special case. (H3) of Part 0 is (H) (iii) of R13 in the case "ξ^* absent".
7. Lift index. P0.S1: "$w_{u,j}\colon\Phi\to\mathbb R$ ($u\in A$, $0\le j<m$)", "$j<m$". Part I: $j\in\{1,\dots,m\}$ (conventions of P1.S4, P1.S5). Lean: `Fin m`.
8. Domains. P0.S1: "numbers $a_t$ ($t\in A$) with $a_t\ge0$ for $t\in\mathcal T$", MAIN "read as $0$ when $a'=0$", weights for all $u\in A$. Part I: $a_t$ for $t\in\mathcal T$, positive (P1.S4.R03: $a>0$), weights for $u\in A_0$. Lean: `a : A → ℝ`, `w : A → Fin m → E0 × A → ℝ`, `log 0 = 0`. Under (Z2) (Size) with $x>1$ and $b>0$ both readings give the same gap at the classes of $A_0$.
9. Names of conditions. In Part 0, (H1) to (H5) are the host conditions (R13 (i) to (v) in Part I). In Part I, (H1) to (H5) are the axioms of a host datum (P1.S4.R01 (f)), used under this name in the proofs of R04 and R10. One PDF, two meanings. (In the proof of R04 I added "of P1.S4.R01".) Likewise (Z): P0.S1 has (Z1) to (Z5), equal to the conditions (Z) of P1.S5 (five scalar conditions, (Size), (Thin), (Cost), (Rest)); res:P0.S2.R04c has "the 23 size conditions (Z)", (Z1) to (Z23), a different list.
10. Letters. Part 0: constant $C$ of (H), $\vartheta$ (thin scales), $N_{\mathcal A}$ (truncation), classes $u$, $v$. Part I: $C_L$, $\theta$, $N$, classes $u_0$, $u$, $g$. Part 0: "(H) with constant $C$ at $(x,\varepsilon)$"; Part I: "(H) at scale $x$, with exponent $\varepsilon$ and constant $C_L$".
11. "Inert". P0.S1 and P1.S4.R03: a prime is inert if it is inert in $K_d$ (for a datum: $p\notin\{2,q,d\}$ and $F_p\notin\Phi$). res:P0.S2.R03 (a7): the primes that do not split in $K_d$ and are not ramified are divided into "signal" and "inert" by the first sign of $\mathrm{art}(p)$. Two meanings of the word; Lean `IsInert D p := p.Prime ∧ p ≠ 2 ∧ p ≠ D.q1 ∧ p ≠ D.d ∧ ¬ InPhi (D.frob p)` is the first.
12. Thick set. Part I and P0.S1: $\mathcal T_2\subseteq A_0$, thick at $u$: $\mathrm{th}(s+u)$, $s\in\mathcal T_2$ (Lean `IsThickAt`). res:P0.S2.R03 (a6) and the table: $\mathcal T_2$ a set of integers, thick places $\tau_2(sa_0+u_0)$; (a6) states the three forms and how they are related. Agrees.
13. Reference for the raw host. res:P0.S2.R03 (a1) refers to "the axioms of a raw host, recalled after res:P2.S1.R01"; the table res:P0.S2.R06 has no row for the raw host and its notation ($G^\times$, $\omega=(\omega_q,\omega_d,\omega_A)$, (R1) to (R5), (D1), (D2), $N_{\mathcal H}$). If res:P1.S5.R09 is the reference for the whole paper, Part 0 does not yet say so. The content of (a1) agrees with (R1) to (R5) (it adds the conditions of hosts over ranks: $q\ne3$, $4tr+1<q,d$, $Q_S\le n^2$, $\sqrt{-q}\in E$, $o^{64}\le2^\nu$).
14. $\chi_{-d}$. P0.S1: "$\chi_{-d}$ being the quadratic character of $K_d$"; res:P0.S2.R04b (S7): "$\chi_{-d}$ is the Legendre symbol modulo $d$ ...; since $d\equiv3\pmod4$, it is the character $(\tfrac{-d}{\cdot})$ of $K_d$"; the remark `rem:P1.S5.chid` now uses the definition of (S7) and gives the reason for the identification. Agree.

## 5. NOT CHECKED

- Mathlib statements and bodies (not on disk): the lemmas listed at the end of 3.1; `An.logDerivativeAtOne` at the trivial character (not used by the text).
- Theorem numbers in Serre's book (3.7).
- The PDF was not looked at (no PDF renderer on this machine); the build log was read instead.
- Results of other sections that Section 5 cites (P1.S4.R01 to R05, R07, R10, R11; P1.S2.R01, R02; P1.S1.R02) were read as printed and not re-audited against Lean, except for the Lean definitions `ArithData`, `HostFactsS`, `GPsi`, `ASK`, `askP`, `askD`, `IsInert`, `MAIN`, `De`, `gapA`, `Level`, `Level.wt`, `Level.Gm`, `Level.cyc`, `Level.ofSub`, which I unfolded and which agree with the use made of them here.

## 6. Notes for the editors (no change made)

- `\Lean` line of R15: the first name is `gmA_eq` (the statement of R14 (iv)); the declaration whose proof contains Theorem B is `core_gm` (third on the line; first on the line of P0.S1.R05). `\Lean` line of R12: `Lnk.char_at` belongs to P14.S6.R04.
- The closing paragraph of R09 now cites res:P2.S1.R05 and res:P2.S1.R06 next to res:P2.S1.R03; the cross-reference task P1_S5-1 of `editorial_batch1.md` (which replaces the sentence with res:P2.S1.R03) has to take the new sentence. The remark `rem:P1.S5.chid` now cites res:P0.S2.R04b.
- `P1_S5.evidence.md` describes the old placement of R08 and the old clause (f) of R09.
- L3 of the evidence ledger (citation of "P1.S4.R05, Step 2 of the proof" for the number of characters of `E_0 × H'`): the proof of P1.S4.R05 says in its first paragraph that Steps 1 and 2 hold for every finite abelian group and that such a group has as many characters as elements. The citation is sound.
- Blueprint: the first `lean_roots` entry of P1.S5.R15 is `gmA_eq`; the sketch of P1.S5.R02 says "host datum" where Lean (`th_le`) and the text have an arbitrary datum.
