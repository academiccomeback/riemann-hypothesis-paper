# Audit N4Q_b (9 Dec 2026): proof-level check, P2_S4_a and P2_S5

Scope: no statement in scope (results_audited = 0). Proof-level check of the proofs changed between 5 and 7 Dec while their statements stayed: P2_S4_a res:P2.S4.R01, R02, R09.L3, R09; P2_S5 res:P2.S5.R07, R08, R09. Each proof was diffed against `build/before_stageB/<key>.tex` (2 Dec) and every changed passage was checked against the Lean proof body.

Result: 7 proofs checked, all changed passages correct, 0 repairs, no edits to the section files. Both files compile (`P2_S4_a_audit4`, `P2_S5_audit4`): 0 undefined control sequences, 0 multiply defined labels.

## Table

| id | first Lean root | verdict (proof) | what changed 5 to 7 Dec | what I changed |
|---|---|---|---|---|
| res:P2.S4.R01 | UpperTheory.T3.exists_pair_disjoint | correct | (b2): the auxiliary set T' is no longer assumed non-empty; the empty case is dealt with ("trivial") | nothing |
| res:P2.S4.R02 | UpperTheory.T3.levelData | correct | (b3): `2^{\nu+2}` became `2^{\pg+2}` (macros.tex: `\pg` is `\nu`, same output) | nothing |
| res:P2.S4.R09.L3 | UpperTheory.BernoulliSumsFrobeniusOrbits.not_good_le | correct | (b), Numerics: the reason for N_*-1 >= 1 is now "x > 1 gives (vartheta+3) log_2 x > 0" (before: "x > 2") | nothing |
| res:P2.S4.R09 | UpperTheory.BernoulliSumsFrobeniusOrbits.topsGroup | correct | both pointers to R09.L3 now point to part (b) | nothing |
| res:P2.S5.R07 | UpperTheory.Top.hostOfField | correct | Step 6, (G2), (G7): pointers (i), (ii), (iii) became (b)(i), (b)(ii), (b)(iii); (G4): removed the remark in parentheses that every raw host has the properties of P2.S1.R06 | nothing |
| res:P2.S5.R08 | UpperTheory.Top.winPairs | correct | (b): added "X >= X_0 >= 2 (so X^{1/J} > 1 and (X^{1/J})^J = X)"; (W2): new wording of the reason ("since [Y,x] is contained in [Y,X]") | nothing |
| res:P2.S5.R09 | UpperTheory.Top.supplyChi | correct | Step 6: (D1), (D2) for H_0 by P2.S1.R05(a) and P2.S1.R06(i); the dictionary of P1.S5.R09(e) taking xi_phi to chi_theta; "every xi in Lev is primitive, so xi = chi_theta"; "1 < Y <= x, as Y >= A_psi > 1" | nothing |

## Details

**res:P2.S4.R01, (b2).** The Lean lemma behind (b2) holds for every finite set T. It deals with the empty case first:

```
    66| theorem card_exc_fixed_le (hR : Formalism.CyclotomicNorms.RootsOfUnityCount) (Y : ℝ) (hY : 2 ≤ Y) (ℓ d : ℕ)
    67|     (hd : 1 ≤ d) (T : Finset ℕ)
    68|     (hT : ∀ g ∈ T, Y ≤ g ∧ (g : ℝ) ≤ 2 * Y ∧ Formalism.CyclotomicNorms.Exc g d ℓ) :
    69|     (T.card : ℝ) ≤ 2 * d * (Y ^ ((3 : ℝ) / 4) + 1) := by
...
    72|   rcases T.eq_empty_or_nonempty with rfl | hne
```

The change brings the paper into line with this. It also closes a small gap: (b3) applies (b2) once for each s, and the set for a given s may be empty, which the old "non-empty" hypothesis did not allow.

**res:P2.S4.R02, (b3).** The change is only in the notation. The step itself, p = 1 mod 4 from 4 | 2^{nu+2} | Q_S, matches `h4Q`/`h4` in `GlobalTheory.HostSplit.split_of_one_mod`.

**res:P2.S4.R09.L3, (b).** In Definition R05a(1), N_* = ceil(max(6eG_*delta, (vartheta+3) log_2 x)) + 1, so N_*-1 is the ceiling. When x > 1 the second argument is positive, so the ceiling is at least 1. The new reason is therefore correct. The Lean does the same:

```
   247| def orbitWindowCount (r : ℕ) (de h x : ℝ) : ℕ :=
   248|   ⌈max (6 * Real.exp 1 * (goodG' r de h x : ℝ) * de) ((h + 3) * Real.logb 2 x)⌉₊ + 1
```

`orbit_terms` (lines 228 to 233) rewrites `orbitWindowCount ... - 1` as this ceiling and applies `ot_binUpper_le` (hypothesis `6 * Real.exp 1 * (G : ℝ) * δ ≤ N`).

**res:P2.S4.R09.** C_b and x_1 do come from part (b) of R09.L3 (Lean `orbit_terms`: `∃ Cb x₀ : ℝ, 0 < Cb ∧ ∀ x ≥ x₀, ...`). The application needs x^{eps/4} <= N <= C_o x^{vartheta} and 0 <= L_2 <= L_b, and the proof checks both.

**res:P2.S5.R07.** res:P2.S4.R08 (P2_S4_b) has conclusions (a) and (b)(i) to (b)(iii), so the new pointers are right. About (G4): res:P2.S4.R02 (b3) is stated for an arbitrary raw host, so the deleted remark was not needed. Lean: `split_of_one_mod : ∀ (R : Ranks) (H : Host R) (p : ℕ), p.Prime → p % (H.QS * H.q * H.d) = 1 → ...`.

**res:P2.S5.R08.** The paper's (V_{psi,C}) in res:P2.S5.R07a(d) includes X_0 >= 2, and its remark shows this is equivalent to the Lean form. So X >= X_0 >= 2 holds, and it gives X^{1/J} > 1. Without it, Y = X^{1/J} would not be known to satisfy Y > 1, which res:P2.S3.R08a needs. The identity (X^{1/J})^J = X is Lean `hXJ` in `winPairs`. The Lean gets X >= 1 from `M ^ J ≤ X` instead, which is equivalent. The new reason for (W2) is comment (3) after res:P2.S3.R08a (Lean `UpperTheory.Top.PairGood.mono`, used as `hpg.mono` in `winPairs`).

**res:P2.S5.R09, Step 6.** Each new sentence is backed by a result:
- (D1) is res:P2.S1.R05(a) ("art is surjective").
- (D2) is res:P2.S1.R06(i) (g_2(art(u)) = (u/d); g_2 is the d-coordinate).
- The dictionary is exact. With theta = phi o varpi, delta_phi(l) = theta(art(l)) for l prime to N, so xi_phi = chi_theta (res:P1.S5.R11 and res:P2.S1.R11).
- The step "xi = chi_theta" holds because Lev consists of primitive characters and chi_theta is the unique primitive character with chi_theta(u) = theta(art(u)) for u prime to N.
- Y >= A_psi = (5+4 cond)^{5/eps} > 1 gives the hypothesis 1 < Y <= x of res:P2.S3.R10(a).

The Lean assembles EAtH as `⟨hφo, hkept, hps, hSh, hbd.1, hbd.2⟩` (`UpperTheory.T3.supplyOfAdmOf`, line 128), with `boundedTw ... heps hx1.le hW.up ...`. These are the same ingredients.

No DEVIATION or WRONG, so there is no further Lean to paste.
