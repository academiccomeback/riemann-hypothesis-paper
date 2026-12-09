# Proof-Level Second Read (`REVIEW 2`) of `P2_S1_b.tex`

## SUMMARY

- **File reviewed and repaired:** `E:/Riemann Hypothesis/paper/tex/sections/P2_S1_b.tex` (Part II, Section 1, second half: *Host fields*, units `P2.S1.R09` to `P2.S1.R12a`).
- **Scope audited:** All **7** numbered environments (`res:P2.S1.R09`, `res:P2.S1.R10`, `res:P2.S1.R11`, `rem:P2S1-count`, `res:P2.S1.R11a`, `res:P2.S1.R12`, `res:P2.S1.R12a`), all **6** proof blocks, all **0** `\LeanRef` pointers, and all **119** unique dotted Lean identifiers appearing in `\Lean{...}` lines (118 resolved in the project index; Mathlib's `NumberField.IsCMField.of_isAbelianGalois` verified verbatim in `IsCMFieldOfIsChiField.lean:60`).
- **Statement audit:** Every numbered statement matches its Lean root(s) faithfully, including all totality conventions and edge cases. **0** statements were changed or added; **0** Ledger remarks were required (every proof is complete and verified line by line against the Lean proof bodies).
- **Proof findings:** **0** blockers, **1** major, **2** minors; **3** proof blocks (`res:P2.S1.R09`, `res:P2.S1.R11`, `res:P2.S1.R12a`) repaired in place. All cross-references (`\cref`, `\eqref`, `(R1)`--`(R5)`, `(Q1)`--`(Q2)`) were verified against `P2_S1_a.tex`, `P1_S2.tex`, `P2_S3_a.tex`, and `P0_S2_a.tex`.
- **Compilation (`build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P2_S1_b.tex" --name P2_S1_b_rev2`):** `OK`, **13 pages**, **0** undefined control sequences, **0** multiply defined labels, **0** `"Missing character"` lines in `main.log`, **0** overfull boxes > 10pt (max 8pt), **0** non-ASCII characters; 41 undefined references (all to verified labels in `P2_S1_a.tex`, `P1_S2.tex`, and `P2_S3_a.tex`).

## PROOF REVIEW

### Finding 1 — `res:P2.S1.R09` (proof of (c1) and (c2), lines 92 and 94): Major
- **Issue:** In both `(c1)` and `(c2)`, the proof invoked raw-host axiom `(R5)(c)` using the expression `$h(t(\mathrm{art}(u)))$`. However, `t(\cdot)` is never defined as a coordinate projection on $G = \{\pm 1\}^2 \times A$ anywhere in `P2_S1_a.tex` or `P2_S1_b.tex` (and `t` is globally reserved in `macros.tex` for the theta-chain rank). Both `res:P2.S1.R01` (`P2_S1_a.tex`, L30) and axiom `(R5)(c)` (`P2_S1_a.tex`, L48) denote the $A$-coordinate function on $G$ by `g_A`. In Lean, `hH_art` applies `φ.hH` to the $A$-coordinate `(H.art u).2`:
```text
[theorem] Formalism.HC.Der.Rd.hH_art  (Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/InertiaGaloisSymmetry/DvdDiscrOfInertia.lean:92-96, dom=1)
    92| theorem hH_art (u : (ZMod H.condN)ˣ) : φ.hH (H.art u).2 = hcl φ.e (ZMod.unitsMap (two_dvd H) u) := by
    93|   apply H.art_h
    94|   show (ZMod.castHom (two_dvd H) (ZMod (2 ^ (φ.e + 2)))) (u : ZMod H.condN) = _
    95|   rw [ZMod.castHom_apply, ZMod.cast_eq_val]
```
- **Fix applied (`P2_S1_b.tex`, L92 and L94):** Replaced `$h(t(\mathrm{art}(u)))$` with `$h(g_A(\mathrm{art}(u)))$` in both places (proof-only edit; statement unchanged).

### Finding 2 — `res:P2.S1.R11` (proof, `(P1)`, line 134): Minor
- **Issue:** Fact `(P1)` began `By the definition of $\xi$ and $\eta$ in \cref{res:P2.S1.R02}, ...`. In `res:P2.S1.R02` (`P2_S1_a.tex`, L62), the second component of $\eta$ is denoted $\beta$, not $\xi$; the symbol $\xi = \mathrm{pr}_B \circ \eta$ (corresponding to Lean's `EvenGrp.xi`) is introduced in the statement of `res:P2.S1.R11` (L122).
```text
[def] Formalism.HC.EvenGrp.xi  (Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/InertiaGaloisSymmetry/OfCharLevel.lean:90-93, dom=1)
    90| def xi : (ZMod (QS Ξ e))ˣ →* B Ξ
        (declaration spans 3 lines)
[def] Formalism.HC.ModData.eta  (Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/InertiaGaloisSymmetry/AnyFrame.lean:30-31, dom=1)
    30| def eta : (ZMod D.m)ˣ →* HGrp D.e × D.B
        (declaration spans 1 lines)
```
- **Fix applied (`P2_S1_b.tex`, L134):** Reworded to `By the definition of $\eta$ in \cref{res:P2.S1.R02} and $\xi=\mathrm{pr}_B\circ\eta$, ...` (proof-only edit; statement unchanged).

### Finding 3 — `res:P2.S1.R12a` (proof of (iii), Step 3, line 241): Minor
- **Issue:** In Step 3, for the subcase $v_p(N_E) = v_p(\cond) \ge 1$, the proof stated that the congruences $u \equiv \tilde u \pmod{\cond}$ and $u \equiv 1 \pmod{N_E/p}$ are compatible (`$\gcd(\cond,N_E/p)=\cond/p$`) and define $u \in (\Z/N_E\Z)^\times$. Recording $\operatorname{lcm}(\cond, N_E/p) = N_E$ alongside the $\gcd$ makes it immediate why these two congruences determine a class modulo $N_E$ (and hence an element of $(\Z/N_E\Z)^\times$, since $\tilde u$ is prime to $\cond$ and $1$ is prime to $N_E/p$). In Lean, the corresponding CRT lift is `exists_coprime_modEq_of_modEq_one_div`:
```text
Development/AutomorphicArithmetic/AutomorphicVarieties/HeightAndVanishing/HostCond.lean: 324 lines; showing 13-16
    13| private theorem exists_coprime_modEq_of_modEq_one_div {N p R w : ℕ} (hp : p.Prime) (hN : N ≠ 0) (hpN : p ∣ N)
    14|     (hR : R ∣ N) (hPR : ordProj[p] N ∣ R) (hw : w ≡ 1 [MOD R / p]) (hwp : w.Coprime p) :
    15|     ∃ c, c ≡ w [MOD R] ∧ c ≡ 1 [MOD N / p] ∧ c.Coprime N := by
    16|   set P := ordProj[p] N with hPdef
```
- **Fix applied (`P2_S1_b.tex`, L241):** Expanded the parenthetical to `($\gcd(\cond,N_E/p)=\cond/p$ and $\operatorname{lcm}(\cond,N_E/p)=N_E$)` (proof-only edit; statement unchanged).

### Units verified with no findings
- **`res:P2.S1.R10`** (`Formalism.HC.Der.norm_mu`): Steps 1--4 verified line by line against `KcEqOfPowEqOne.lean`, `KcBase.lean`, and `MuCardLeTwo.lean` (including total ramification of $d$ in $\Q(\mu_d)$, order $\beta$ prime to $d$, geometric sum modulo $\mathfrak P \mid d$, $z \bar z = 1$, and involution $\sigma \mapsto \sigma s_0$ in $\Gal(E/\Kd)$). Sound.
- **`rem:P2S1-count`** (exposition-only remark after `res:P2.S1.R11`): Explicitly marked as an exposition-only deduction with no Lean counterpart; injectivity of $\theta \mapsto \chi_\theta$, injectivity of $\chi \mapsto \chi^*$ on $\Xi$, character counts $\abs{X^+} = \abs{X^-} = 2\abs\Xi$, $\abs\Xi$ kept in $X^+$, and $3\abs\Xi$ bounded all verified. Sound.
- **`res:P2.S1.R11a`** (`UpperTheory.V.AbF`, `IsAbField`, `IsCompField`, `IsChiField`, `PrimePair`, `PageN`, `IsLayer`, `HasMuQ`, `pK`, `hStar`, `pOne`, `Bchi`, `Lchi`, `condF`): Every item and convention verified verbatim against `StmtFields.lean`, `ExistsPageN.lean`, `PrimeSetBoundDataOfPrimitiveChar.lean`, and `LemmaK.lean`. Sound.
- **`res:P2.S1.R12`** (`UpperTheory.Top.fieldChi`, `FieldRows`, `HostAx`, `HostDer`, `ordAny`, `kerChiAny`, `isChiField`): Every hypothesis, constant formula ($\cpsi = c_\Xi$, $\ezero = \max(\pg_\Xi, 2, 4\cond, 64\ord)$), all 30 fields of `HostDer` covered by `res:P2.S1.R05`--`res:P2.S1.R10`, and all parts (i)--(vi) verified against `FieldChi.lean`. Sound.

## LEANREF POINTER AUDIT

- **`\LeanRef` pointers checked:** `0` (`P2_S1_b.tex` contains `0` `\LeanRef{...}` macros; every proof step is either written out explicitly, cites an earlier numbered result, or cites a standard reference).
- **Invalid/misleading `\LeanRef` pointers found and fixed:** `0`.
- **Supplementary `\Lean{...}` line check:** All `119` unique dotted Lean identifiers appearing in the six `\Lean{...}` lines of `P2_S1_b.tex` were batch-checked via `rhq.py sig` (archived in `E:/Riemann Hypothesis/paper/tex/build/scratch_rev2_P2_S1_b/lean_audit.txt`). `118` resolve in the project index; the sole remaining entry, `NumberField.IsCMField.of_isAbelianGalois`, is a Mathlib theorem confirmed verbatim at `IsCMFieldOfIsChiField.lean:60`.

## CHANGED OR ADDED RESULTS

none

## LEDGER REMARKS

none

## REQUESTS TO OTHER FILES

none
