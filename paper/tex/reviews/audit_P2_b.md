# Statement audit, batch P2_b

Files: `sections/P2_S2_c.tex`, `P2_S3_a.tex`, `P2_S3_b.tex`, `P2_S4_a.tex`, `P2_S4_b.tex`, `P2_S5.tex`.
54 numbered results. Every printed statement was compared with the Lean statement of the first root of its `\Lean` line
(`rhq.py sig` / `src`, structures and definitions unfolded), and the further parts of multi-part statements with the roots that carry them.

Totals: **EXACT 51, DEVIATION 3, WRONG 0.** Three statements were corrected to agree with Lean (P2.S3.R11.L1, P2.S4.R09.L2, P2.S4.R09.L3);
one wrong cross-reference name inside a statement was corrected (P2.S5.R07). Two results need proof repair (ledger remarks placed).
Files changed and recompiled (0 undefined control sequences each): `P2_S3_b.tex` (`P2_S3_b_audit`), `P2_S4_a.tex` (`P2_S4_a_audit`), `P2_S5.tex` (`P2_S5_audit`).

Policy used for the verdicts. EXACT: same content as the first root, or a stronger form, or the same content restricted to the domain on which
the paper's own notion is defined (for instance `Y>1` for admissible pairs, `U>0` for admitted triples); such restrictions are listed in the column "what differed".
DEVIATION: a hypothesis added that Lean does not have, a narrower statement than the first root, or a consequence printed in place of the root.
Explicit numerical constants that the Lean statement keeps existential are marked "= Lean witness" when the Lean proof body gives the same value,
and NOT CHECKED when the value is the paper's own (it then rests on the printed proof, which this audit did not verify).

## Table

| id | first Lean root | verdict | what differed | changed |
|---|---|---|---|---|
| P2.S2.R17l | `GlobalTheory.Hk.ShortInt.zeros` | EXACT (stronger) | adds "Z_chi empty unless chi real" (Lean proof: `key` gives `χ*χ=1`); `A_9=46` explicit, Lean keeps `A` existential (value rests on R17k, other batch: NOT CHECKED) | no |
| P2.S2.R17m | `GlobalTheory.Hk.LogDerivHalf.logDeriv_sub_exceptional_le` | EXACT | adds `F_chi(s)≠0` (Lean proof `hFs`); `C=C_loc+4C_loc/c_0+C_Λ+13` = Lean witness `C₁+4C₁/c₀+10+K+3` | no |
| P2.S2.R17n | `GlobalTheory.PerronCoeff.truncated_perron_of_le_two_vonMangoldt` | EXACT | "one may take C=768": Lean witness is `480*C` with `C` from `kernel_bound` (existential): NOT CHECKED | no |
| P2.S2.R17o | `GlobalTheory.Hk.PsiExc.contour` | EXACT | none | no |
| P2.S2.R17p | `GlobalTheory.Hk.PsiExc.psi_exceptional` | EXACT | `c=c_0/64` = Lean witness `δ/2`; printed `C=18+…` is ≥ Lean witness `14+…` | no |
| P2.S2.R20 | `GlobalTheory.T.exists_lam_zero_sum_shortInterval_ge` | EXACT | `A=A_9+1` = Lean witness | no |
| P2.S2.R22.L1 | `GlobalTheory.Hk.qForm` (with `qForm_count`, `theta_qForm`) | EXACT | none | no |
| P2.S2.R22.L2 | `GlobalTheory.Hk.RayForm.aRay_eq_ncard_qForm` | EXACT | stated for the ray class group of the text (Lean: any `RayData K M`) | no |
| P2.S2.R22.L3 | `GlobalTheory.Hk.card_ray_le` | EXACT (stronger in (v)) | (v) for every `p≥1` with a non-empty class set (Lean `lamRay_props`: `p` prime, `lamRay D 1 p ≠ 0`); the cases `n=0` of (iii), (iv) (Lean: all `n`, trivial by `log 0=0` and empty sums) are not stated, consistently with (F6), (F7) | no |
| P2.S2.R22 | `GlobalTheory.Hk.exists_lFam_ray` | EXACT | explicit tuple for Lean's `∃ 𝓕` (same `B`, `κ`, `a`, `lam` as in the Lean proof) | no |
| P2.S2.R23 | `UpperTheory.T3.shortNorm` (`ShortNorm`) | EXACT | none (`log X>0` under the hypotheses, as the text notes) | no |
| P2.S3.R01 | `UpperTheory.Top.WinPair` | EXACT | definition given for `eps>0`, `Y>1` (Lean: all reals) | no |
| P2.S3.R02 | `UpperTheory.Top.pairHyp` | EXACT | adds (a)(iv) `q≠3` and the "in particular" of (d); (b) says `a_0` depends only on `m_0` (Lean: `∃ a₀` after `∀ z z' q`; true by the Lean proof) | no |
| P2.S3.R03 | `QH.twistK` | EXACT | paper's "admitted" has `U>0`, `Y>0` (Lean `admitted`: none; for `U≤0` the prime set is empty); explicit `Y_0` formula NOT CHECKED | no |
| P2.S3.R04 | `QH.meanSqK` | EXACT | `Z=Y^{400K}` for Lean `(Y^K)^400`; `C_*` has the Lean shape `C3+25C1²+4C2²+20C1C2+C4²` with `C2=3`; the printed values of `C_1,C_3,C_4` are not the Lean witnesses (`3*dA_KC+3`, `36+114 log 4`, `C_mertens+1`): NOT CHECKED | no |
| P2.S3.R05 | `QH.bad_share` | EXACT | `Y_0` characterised by an inequality (Lean: eventual, from the same limit) | no |
| P2.S3.R06 | `Formalism.HermitianLattices.Ext.BoxTail.tail_contour` | EXACT | explicit `K_B(δ)`, `K_δ=11K_B+12(1+C_R)`; Lean witness is `160*KB+32*(1+C₀)`: the printed (smaller) constants are the paper's own, NOT CHECKED | no |
| P2.S3.R07 | `QH.kappa4_loglog` | EXACT | `C_a=2K_{1/4000}+804` = Lean witness shape (`2K+802+2`, `δ=(2/5)/1600`); `l_0=20000`, `Y_0^{(b)}`, `403` explicit: NOT CHECKED; (d) printed under the standing hypotheses on chi (Lean `GFiniteSplit`: all chi, with Lean's value of `L'/L(1,1)`); (e) asks `chi(n)=κ(n)(n/q)` only for `n≥1` (Lean: all `n`; only `n≥1` is used) | no |
| P2.S3.R08 | `QH.stage` | EXACT | "not good" expressed through `ξ_q`; equivalent to Lean's `∃ M≠0, ¬BoxAll …` by (a), (b); "C=403" NOT CHECKED | no |
| P2.S3.R08a | `UpperTheory.Top.PairGood` | EXACT | given for `M≥1`, `eps>0`, `Y>1` | no |
| P2.S3.R09 | `QH.pairEx` (`UpperTheory.Top.PairEx`) | EXACT | none | no |
| P2.S3.R10.L1 | `QH.real_cond` | EXACT (equivalent form) | (a) prints the two facts `¬p²∣N` (`p` odd), `¬16∣N` (Lean private `real_cond_odd`, `real_cond_two`), equivalent to `real_cond`; (b) identity for all `v≥0` (Lean `realSplit`: `a` prime to `χ.N`; both sides vanish otherwise, and the Lean proof has all `a`) | no |
| P2.S3.R10 | `UpperTheory.Top.boundedTw` | EXACT | (a), (b): `Y>1` added (domain of "good pair"); (c): `Scale`/`Ranks`/`Host` unbundled, only `n≤2x^{2+8eps}`, `Q_S≤C_0'n`, `1≤J≤C_0'` kept (those the Lean proof uses), and the returned host axiom `4tr+1<q,d` of `pairRows` is omitted (said in the remark after the proof) | no |
| P2.S3.R11.L1 | `QH.g_integral` | **DEVIATION** | hypothesis `∫_1^∞ |ψ_0| w^{-2} dw < ∞` added; Lean has none (it proves the integrability) | yes: statement now asserts integrability and the identity; old remark replaced by a Ledger remark; proof repair needed |
| P2.S3.R11 | `QH.thinH` (`UpperTheory.Top.ThinH`) | EXACT | `c=1` = Lean witness | no |
| P2.S4.R01 | `UpperTheory.T3.exists_pair_disjoint` | EXACT | none | no |
| P2.S4.R01a | `Formalism.BasicNotions.Scale` | EXACT | none | no |
| P2.S4.R01b | `Formalism.BasicNotions.Ranks` | EXACT | none (`k+m-1+5≤t` printed as `k+m+4≤t`) | no |
| P2.S4.R01c | `GlobalTheory.EX.rank_basic_bounds` | EXACT | thresholds `1000^1000`, `2^100` = Lean witnesses | no |
| P2.S4.R01d | `Formalism.BasicNotions.primeClass` | EXACT | none | no |
| P2.S4.R02 | `UpperTheory.T3.levelData` | EXACT | `C_Lin` = Lean witness `(1+(2A+(2A+2)A))A`; (b3) printed for raw hosts (Lean `split_of_one_mod`: `Host R`, uses only the derived facts) | no |
| P2.S4.R03 | `Formalism.FrobeniusOrbits.hostThickExists` | EXACT | `n≥1` (Lean `n:ℕ`; `n=0` trivial); `32` = Lean witness | no |
| P2.S4.R05 | `UpperTheory.BernoulliSumsFrobeniusOrbits.thickFrame2` | EXACT | `C_T=64` = Lean witness `2*32`; `4084+60/eps` = Lean (`hof_thick`) | no |
| P2.S4.R05a | `Formalism.MainNotions.G.IsGoodOrbit` | EXACT | none | no |
| P2.S4.R05b | `UpperTheory.BernoulliSumsFrobeniusOrbits.select` | EXACT | none | no |
| P2.S4.R09.L1 | `UpperTheory.BernoulliSumsFrobeniusOrbits.tail_le` | EXACT | none | no |
| P2.S4.R09.L2 | `UpperTheory.BernoulliSumsFrobeniusOrbits.marked_ge` | **DEVIATION** | first inequality printed only for `0<δ≤1/100` (Lean: `0≤δ≤1`), chained with `markedLow_bounds`; cell length fixed to `c_*` (Lean: any `u`) | yes: `0<δ≤1` for the first inequality, numerical bounds conditional on `δ≤1/100` |
| P2.S4.R09.L3 | `UpperTheory.BernoulliSumsFrobeniusOrbits.not_good_le` | **DEVIATION** | the root's three-term bound was not printed; only its consequence at the standard parameters (`not_good_le` composed with `orbit_terms`) | yes: part (a) (general bound) added, old statement is part (b); Ledger remark; proof repair (rearrangement) |
| P2.S4.R09.L4 | `UpperTheory.BernoulliSumsFrobeniusOrbits.shares_of_counts` | EXACT | none | no |
| P2.S4.R09 | `UpperTheory.BernoulliSumsFrobeniusOrbits.topsGroup` | EXACT | `x_0≥1` (Lean: `x₀` real) | no |
| P2.S4.R08 | `UpperTheory.BernoulliSumsFrobeniusOrbits.topsChoiceH` | EXACT | printed for a raw host (Lean: `Host R`, of which only the raw host, `cls`, the Frobenius components and `TT` enter); `C_o`, `L_b`, `16` = Lean (`topsBase`) | no |
| P2.S4.R04 | `Formalism.MainNotions.UnusedSlot33.false_of_three_distinct_in_window` | EXACT | (iii) for every frame (Lean: the frame of a `D7`); `32` = Lean witness | no |
| P2.S4.R06 | `Formalism.HC.Frame.thick_key` | EXACT | none | no |
| P2.S4.R07 | `GlobalTheory.HTW.LongWindow.main` | EXACT (more general data) | for any `(S_2,v_0,L_w)` with the range and no-relation properties (Lean: `T2,u0,Lw` of a `Host R`, which has `2≤Lw` in addition) | no |
| P2.S5.R03 | `GlobalTheory.EX.exists_ranks_rankVal_frame` | EXACT | explicit witness `(k,m,t)` as in the Lean proof; `16` = Lean witness | no |
| P2.S5.R03a | `Formalism.G0.GoodOrbitIntervalTileCondition` | EXACT | none | no |
| P2.S5.R05 | `Formalism.BasicNotions.Host` | EXACT | the field `der : HostDer` (a `Prop`, the derived facts) is not listed; it holds for every raw host (P2.S1) | no |
| P2.S5.R05a | `GlobalTheory.EX.HostGood` | EXACT | the two `∃ Y` of `HostVal` and `BoxW` merged (the second implies the first) | no |
| P2.S5.R05b | `GlobalTheory.EX.HostExW` | EXACT | windows with `Y≥max(y,1)`: equivalent to Lean's `y≤Y` (said in the text) | no |
| P2.S5.R06 | `UpperTheory.Top.admissibleClassesTwistedChar` | EXACT | none | no |
| P2.S5.R07 | `UpperTheory.Top.hostOfField` | EXACT | hypothesis `admitted R H0` not printed (it is the theorem `admissible_ranks_of_CMDatum`, part (b) of R06); wrong name in a cross-reference | yes: "(denoted `C_8` there …)" corrected to `C_Lin` (statement and first line of the proof) |
| P2.S5.R07a | `UpperTheory.Top.VVle` | EXACT | `X_0≥2` in (V): equivalent, as the text says | no |
| P2.S5.R08 | `UpperTheory.Top.winPairs` | EXACT | hypothesis `PairEx` discharged (P2.S3.R09); `Z≥max(y,1)` equivalent | no |
| P2.S5.R09 | `UpperTheory.Top.supplyChi` | EXACT | none (`EAtH (Level.cyc ψ) … 4` unfolded field by field) | no |

## Details: DEVIATION

### P2.S3.R11.L1 (`QH.g_integral`)

Lean statement:

```
theorem g_integral :
    ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N), χ.IsPrimitive → ∀ y : ℝ, 1 ≤ y →
      G0 χ y = -(y : ℂ) * ∫ u in Set.Ioi y, PI.psi0 χ u / (u : ℂ) ^ 2
```

No integrability hypothesis. The proof goes through the private

```
private theorem l21a … (hp : χ.IsPrimitive) (y : ℝ) (hy : 1 ≤ y) :
    IntegrableOn (fun u : ℝ => PI.psi0 χ u / (u : ℂ) ^ 2) (Set.Ioi y) ∧
      G0 χ y = -(y : ℂ) * ∫ u in Set.Ioi y, PI.psi0 χ u / (u : ℂ) ^ 2
```

whose first conjunct is `psi_zero_div_sq_integrable χ y hy` (bound `‖psi0 χ u‖ ≤ K u / log² u`, integrable majorant `1/(t log² t)`).
The printed lemma had "Assume that ∫_1^∞ |ψ_0(w,χ)| w^{-2} dw < ∞. Then …", and a remark saying that the formalization proves the identity
without the hypothesis and that "the conditional form printed here is the one used". This is fault (b): a hypothesis that Lean does not have.

Correction: the statement now reads "Then ∫_1^∞ |ψ_0| w^{-2} dw < ∞, and for every y≥1 …". The printed proof uses the integrability (dominated convergence, twice)
and does not prove it. A remark titled "Ledger" directly after the proof says so and records how it is obtained (Lean: Siegel–Walfisz;
within the paper: P2.S2.R14 with `c_0=c_0(χ)`, as in the proof of P2.S3.R11). The former remark was absorbed into the Ledger remark.
The use in P2.S3.R11 is unaffected. **Proof repair needed.**

### P2.S4.R09.L2 (`UpperTheory.BernoulliSumsFrobeniusOrbits.marked_ge`)

Lean statements:

```
theorem marked_ge : ∀ (p : ℕ → ℝ) (δ : ℝ) (r u s : ℕ), (∀ a, 3 / 4 * δ ≤ p a ∧ p a ≤ δ) → 0 ≤ δ → δ ≤ 1 →
    markedLow δ r u ≤ exP p (Finset.Ico (s * ((6 * r + 1) * u)) ((s + 1) * ((6 * r + 1) * u))) (fun T => ind (Marked T r u s))
theorem markedLow_bounds : ∀ (δ : ℝ) (r : ℕ), 0 < δ → δ ≤ 1 / 100 →
    (1 / 10 : ℝ) ^ (6 * r + 1) ≤ markedLow δ r (goodU δ) ∧ markedLow δ r (goodU δ) ≤ 1
```

The printed lemma required `0<δ≤1/100` for the whole chain `P(marked) ≥ ϖ ≥ 10^{-(6ϱ+1)}`. The first inequality is the root and holds for `0≤δ≤1`;
only the numerical bounds need `δ≤1/100`.

Correction: "0<δ≤1 … P(marked) ≥ ϖ(δ,ϱ) … If moreover δ≤1/100, then 10^{-(6ϱ+1)} ≤ ϖ(δ,ϱ) ≤ 1." The first paragraph of the printed proof does not use `δ≤1/100`;
in its second paragraph the words "let δ≤1/100; then" were inserted. No proof repair. Remaining restriction, not changed: the cell length is `c_*=⌈1/δ⌉`
(Lean: arbitrary `u`), because tiles are defined in P2.S4.R05a only with that cell length; `δ=0` (Lean) is excluded because `c_*` is not defined there.

### P2.S4.R09.L3 (`UpperTheory.BernoulliSumsFrobeniusOrbits.not_good_le`)

Lean statement of the first root:

```
theorem not_good_le : ∀ (p : ℕ → ℝ) (δ : ℝ) (n L₂ K r u M₀ G' N₁ i₀ : ℕ), (∀ a, 3 / 4 * δ ≤ p a ∧ p a ≤ δ) → 0 ≤ δ → δ ≤ 1 → 1 ≤ u →
    (M₀ + 1) * ((6 * r + 1) * u) ≤ n →
    exP p ((range n).erase i₀) (fun U => ind (¬ GoodOrbitIntervalTileCondition n (insert i₀ U) L₂ K r u M₀ G' N₁)) ≤
      n * (L₂.choose K : ℝ) * δ ^ K + n * (1 - markedLow δ r u) ^ M₀ + n * binUpper G' δ (N₁ - 1)
```

The printed lemma stated only: for `x≥x_1(eps,C_o,L_b)` and the standard parameters, `(M_*+1)l_*≤N`, `δ≤1/100` and `P(not good) ≤ C_b x^{-2}`.
That is `not_good_le` composed with the second root `orbit_terms` (whose conclusion is `(M₀+1)·l ≤ n` and "three-term sum `≤ Cb * x^(-2)`");
it is true, but it is a neighbouring statement (fault (c)): the root's inequality itself was absent.

Correction: the lemma now has two parts. (a) General bound: for integers `L_2,ϰ,ϱ≥0`, reals `0<δ≤1`, `ϑ≥0`, `x>1` with derived numbers of P2.S4.R05a (1),
`N≥1` with `(M_*+1)l_*≤N`, `π` with values in `[¾δ,δ]`:
`P(U∪{i_0} not good) ≤ N·C(L_2,ϰ)·δ^ϰ + N·(1−ϖ(δ,ϱ))^{M_*} + N·Bt(G_*,δ,N_*−1)`.
This is `not_good_le` with `u=c_*`, `M₀=M_*`, `G'=G_*`, `N₁=N_*` (the only values for which the paper's "good with parameters" is defined; `N_*≥1`, so `N₁-1` is not truncated; `c_*≥1` gives `1≤u`).
(b) Standard parameters: the previous text, unchanged.
The printed proof proves (a) in its paragraph "Three failure events", but inside the standing assumptions of (b); a Ledger remark after the proof says what has to be rearranged. **Proof repair needed** (rearrangement only).

## Corrections that are not verdicts

- **P2.S5.R07** (statement, last paragraph, and first line of the proof): "the absolute constant of P2.S4.R02 (a) (denoted `C_8` there …)". In P2.S4.R02 (a) that constant is `C_Lin`
  (and the text there says it is *not* the host-supply constant `C_8`). Corrected to `C_Lin` in both places.

## NOT CHECKED (explicit constants beyond the Lean statements)

In the following results the Lean statement is existential in a constant or threshold and the paper prints an explicit value that is not the witness of the Lean proof
(or whose Lean witness is itself existential). The verdict above concerns the statement with the constant existential; the printed values rest on the printed proofs and were **NOT CHECKED**:

- P2.S2.R17l: `A_9=46` (taken from P2.S2.R17k, outside this batch).
- P2.S2.R17n: `C=768` (Lean: `480*C_kernel`).
- P2.S3.R03: the formula for `Y_0(eps,A,B)`.
- P2.S3.R04: `C_1=3 log 4+15`, `C_3=18+34 log 4`, `C_4=3+4/log 2` (Lean witnesses: `3*dA_KC+3`, `36+114 log 4`, `C_mertens+1`).
- P2.S3.R06: `K_B(δ)` and `K_δ=11K_B(δ)+12(1+C_R)` (Lean witness: `160*KB+32*(1+C₀)`).
- P2.S3.R07: `l_0=20000`, `Y_0^{(b)}(eps,A)`, the conditions defining `Y_0^{(c)}`, and the constant `403` (Lean: `400*C0+1` with `C0` existential).
- P2.S3.R08: "the proof gives `C=403`" (same constant).

## Observations (no change made)

- The macro `\Thick` denotes two different objects: in P2.S4.R05 a finite set of non-negative integers (Lean `T2 : Finset ℕ`), in P2.S4.R07 and P2.S5.R05 the subset
  `{z a_0+v_0 : z∈S_2}` of `A` (the integer set being `S_2` there, as in P2.S4.R04 (iii)). The proof of P2.S5.R07 (Step 4) points this out. The two uses never occur in one statement.
- P2.S3.R10 (c) and P2.S4.R08 are printed for raw hosts where Lean has `Host R`; the Lean proofs use the host only through the fields named in the table.
- P2.S3.R07 (d): Lean's `GFiniteSplit` holds for every character; for the principal character it uses Lean's value of `deriv L / L` at the pole, so the restriction to non-principal `χ` in the paper is the right one.
