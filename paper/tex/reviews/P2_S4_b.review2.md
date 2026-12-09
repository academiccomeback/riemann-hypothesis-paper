# Stage B Proof-Level Second Read: P2_S4_b

## SUMMARY

All four numbered results in `paper/tex/sections/P2_S4_b.tex` (`res:P2.S4.R08`, `res:P2.S4.R04`, `res:P2.S4.R06`, `res:P2.S4.R07`) were independently audited at proof level against the Lean 4 source (`lean-archive/lean/src`) and against all cited results in `P1_S5.tex`, `P2_S1_a.tex`, `P2_S3_b.tex`, `P2_S4_a.tex`, and `P2_S5.tex`.

- **Results reviewed:** 4 (`res:P2.S4.R08`, `res:P2.S4.R04`, `res:P2.S4.R06`, `res:P2.S4.R07`).
- **Findings:** 0 blockers, 0 majors, 0 minors.
- **Proofs repaired:** 0.
- **Statements changed or added:** 0.
- **Ledger remarks added:** 0 (none of the four proofs is a disguised outline; every Lean dependency beyond previously proved results `res:P2.S4.R03` and `res:P2.S4.R09` was proof-read in full and is explicitly proved on the page).
- **LeanRef pointers checked / fixed:** 0 / 0 (`P2_S4_b.tex` contains no `\LeanRef` pointers; all 28 `\Lean` root declarations were verified via `rhq.py sig` and `rhq.py src`).
- **Compilation:** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P2_S4_b.tex" --name P2_S4_b_rev2` passed with `pages=5`, `0 undefined control sequences`, `0 multiply defined labels`, `0 overfull boxes > 10pt`, `0` `"Missing character"` lines in `main.log`, and `0` non-ASCII characters in `P2_S4_b.tex`.

## PROOF REVIEW

No `blocker`, `major`, or `minor` issues were found in `P2_S4_b.tex`. Below is the unit-by-unit verification record with verbatim `rhq.py` output.

### 1. `res:P2.S4.R08` (Corollary: The top set of a host: sizes, shares and bad orbits at inert primes)

**Verdict:** Sound and complete (0 findings).

**Lean evidence (`rhq.py` verbatim):**
```lean
[theorem] UpperTheory.BernoulliSumsFrobeniusOrbits.topsChoiceH  (Development/AutomorphicArithmetic/ThickFrames/topsChoiceH.lean:30-68, dom=100)
    30| theorem UpperTheory.BernoulliSumsFrobeniusOrbits.topsChoiceH :
    31|     ∀ eps C8 : ℝ, 0 < eps → eps < 1 / 52 → ∃ Cb x0 : ℝ, 0 < Cb ∧ ∀ (s : Scale) (R : Ranks) (H : Host R), s.eps = eps → x0 ≤ s.x →
    32|       RankVal s R → HostConst s C8 H → (∃ Y : ℝ, PairWin s Y ∧ PairRow Y s.eps H) →
    33|       ∃ TT : Finset R.A, s.delta1 * R.n / 2 ≤ (TT.card : ℝ) ∧ (TT.card : ℝ) ≤ 2 * s.delta1 * R.n ∧
    34|         BadOK s Cb { H with TT := TT } ∧ R.toFrame.Shares TT (s.x ^ (-1 + eps)) := by
    35|   intro eps C8 heps heps52
    36|   obtain ⟨Cb, x0, hCb, hT⟩ := topsBase eps (max C8 2) heps heps52
    37|     (le_trans (by norm_num) (le_max_right _ _))
```
```lean
[theorem] UpperTheory.BernoulliSumsFrobeniusOrbits.topsBase  (Development/AutomorphicArithmetic/ThickFrames/topsBase.lean:79-140, dom=98)
    93|   obtain ⟨Cb, x₀, hCb, hmain⟩ := topsFrame eps Co (2 * (620 * Co / eps + 1)) he
    94|   refine ⟨Cb, max x₀ 16, hCb, ?_⟩
```
```lean
[def] Formalism.L2.GlobalTheoryTheory.Arith.Base.L1  (Formalism/LocalToGlobal/GlobalTheory/IsResidueClassZero.lean:40-41, dom=1)
    40| def L1 (p : ℕ) : ℕ := ⌈Real.logb p (((B.R.k : ℝ) * B.sc.x ^ Scale.A) ^ 4)⌉₊
[def] Formalism.L2.GlobalTheoryTheory.Arith.Base.Ltwo  (Formalism/LocalToGlobal/GlobalTheory/IsResidueClassZero.lean:42-43, dom=1)
    42| def Ltwo : ℕ := 2 * sSup {l | ∃ p : ℕ, p.Prime ∧ B.cls p = PrimeClass.inertClass ∧ l = B.L1 p}
[def] GlobalTheory.EX.BadOK  (Development/AbelianVarietyTheory/Definitions/GlobalTwisting/ThinScalesIffHostBound.lean:36-43, dom=1)
    36| def BadOK (s : Scale) (Cb : ℝ) (H : Host R) : Prop :=
    37|   let B := baseOf s 0 0 H
    38|   let PR := (Finset.range ⌈s.X'⌉₊).filter (fun p =>
    39|     p.Prime ∧ B.IsResidueClassZero p ∧ s.x ^ (s.eps / 4) ≤ (addOrderOf (hPH H p) : ℝ))
    40|   ∑ p ∈ PR, Real.log p / p *
    41|       ((H.TT.filter (fun t => ¬ Arith.Loc.Good B (hPH H p) (Arith.bsH (Arith.Loc.stepP B (hPH H p) p) t))).card : ℝ) ≤
    42|     4 * (Cb * s.x ^ (-2 : ℝ)) * s.delta1 * R.n * ∑ p ∈ PR, Real.log p / p
```

**Verification:**
- Step 1 (*Inert primes are large*): matches `lt_of_classC0'` and `hsmall`/`hC0`. Because $p \nmid Q_S$ and $2^{\nu+2} \mid Q_S$, $p$ is odd, so the Kronecker symbol of condition (c1) of `res:P2.S3.R10` coincides with the Legendre symbol $\left(\frac{-d}{p}\right)$, forcing $p > Y^{\varepsilon/5} \ge x^{\varepsilon/(5 C_o)}$.
- Step 2 (*The bound for $L_2$*): matches `logb_le'` and `ltwo_le'`. With $x \ge 16$, $4\log 2 \le \log x$, $k \ge m+3 \ge 5$, $k \le 2x^{9/2+10\varepsilon}$, and $\varepsilon < 1/52$, we verified $4\log(kx^{26}) \le (1 + 19 + 104)\log x = 124\log x = (620 C_o/\varepsilon)\cdot(\varepsilon/(5C_o))\log x < (620 C_o/\varepsilon)\log p$, so the ceiling is $< 620 C_o/\varepsilon + 1$ and $L_2 \le L_b$ (including the empty-set convention $L_2 = 0 < L_b$). Finiteness of the set defining $L_2$ is accurately justified.
- Step 3 (*Choice of $\Top$*): matches `topsBase` calling `topsFrame` (`res:P2.S4.R09`). Every hypothesis of `res:P2.S4.R09` is verified ($x \ge x_0'$, $\frac12 x^{2+8\varepsilon} \le n \le C_o x^{2+8\varepsilon}$, $[A:A_0]=o \le C_o$, $0 \le L_2 \le L_b$, canonical base-point map $\mathrm{bp}$ matching `Arith.bsH` with `stepP = h` on inert primes, $\operatorname{ord}(\varphi_p) \ge x^{\varepsilon/4}$, $\omega_p = \log p/p \ge 0$). Unused hypotheses ($Q_S \le C_8 n$ and the non-Kronecker clauses of (c1)) are honestly noted.

### 2. `res:P2.S4.R04` (Lemma: Windows meet a Behrend translate in at most two points)

**Verdict:** Sound and complete (0 findings).

**Lean evidence (`rhq.py` verbatim):**
```lean
[theorem] Formalism.MainNotions.UnusedSlot33.false_of_three_distinct_in_window  (Formalism/SharpRestriction/GlobalSchurBounds/GlobalRankLatticeProofs/DroppingPropositionHolds.lean:24-80, dom=1)
    24| private theorem false_of_three_distinct_in_window {G : Type*} [AddCommGroup G] (a t h u₀ : G) (T : Finset ℕ) (L : ℕ)
    25|     (hT : ∀ s ∈ T, 4 * L * s < addOrderOf a) (hR : Formalism.FrobeniusOrbits.NoRel T L)
    26|     (hh : 4 * L < addOrderOf h) (i₀ i1 i2 i3 : ℤ) (s1 s2 s3 : ℕ)
...
[theorem] Formalism.MainNotions.UnusedSlot33.eq_of_zsmul_eqs_of_small_orders  (Formalism/SharpRestriction/GlobalSchurBounds/GlobalRankLatticeProofs/DroppingPropositionHolds.lean:81-103, dom=1)
    81| private theorem eq_of_zsmul_eqs_of_small_orders {G : Type*} [AddCommGroup G] (a t h u₀ : G) (T : Finset ℕ) (L : ℕ)
    82|     (hT : ∀ s ∈ T, 4 * L * s < addOrderOf a) (hpos : 0 < addOrderOf h)
    83|     (hh : addOrderOf h ≤ 4 * L) (i j : ℤ) (s s' : ℕ) (hs : s ∈ T) (hs' : s' ∈ T)
    84|     (e : t + i • h = s • a + u₀) (e' : t + j • h = s' • a + u₀) : s = s' := by
[def] Formalism.MainNotions.UnusedSlot33.Conclusion5  (Formalism/SharpRestriction/GlobalSchurBounds/CMFieldLemmas.lean:96-105, dom=2)
    96| def Conclusion5 (D : D7) (C : ℝ) : Prop :=
    97|   ∀ Lw : ℕ, 2 ≤ Lw → ∃ T₂ : Finset ℕ,
    98|     (∀ s ∈ T₂, (s : ℝ) < (D.R.n0 : ℝ) / (4 * Lw)) ∧
    99|     (D.R.n0 : ℝ) * Real.exp (-C * Real.sqrt (Real.log D.R.n0 * Real.log Lw)) / Lw ≤ T₂.card ∧
   100|     NoThreeTermRelation T₂ Lw ∧
   101|     ∀ u₀ t h : HH D,
   102|       (4 * Lw < addOrderOf h → ∀ i₀ : ℤ,
   103|         ((Finset.Ico i₀ (i₀ + Lw)).filter (fun i : ℤ => t + i • h ∈ transl T₂ u₀)).card ≤ 2) ∧
   104|       (addOrderOf h ≤ 4 * Lw → (coset t h ∩ transl T₂ u₀).ncard ≤ 1)
[theorem] Formalism.MainNotions.UnusedSlot33.dropping_proposition_holds  (Formalism/SharpRestriction/GlobalSchurBounds/GlobalRankLatticeProofs/DroppingPropositionHolds.lean:104-139, dom=5)
   104| theorem dropping_proposition_holds : ∃ C : ℝ, ∀ D : D7, Conclusion5 D C := by
   105|   obtain ⟨C, -, hT⟩ := Formalism.FrobeniusOrbits.hostThickExists
```

**Verification:**
- Equation `\eqref{eq:P2S4b-diff}`, non-negativity bound $|z'-z| \le \max(z,z')$, and $4L|z'-z| < \operatorname{ord}(\alpha)$ checked.
- Part (i): edge cases $L \in \{0,1,2\}$ handled automatically since assuming $i_1 < i_2 < i_3$ in $[i_0, i_0+L)$ forces $L \ge 3$; distinctness of $z_1, z_2, z_3$ from $0 < |i_{\kappa'} - i_\kappa| < L < 4L < \operatorname{ord}(\varphi)$; $D\alpha = 0$ and $|D| \le L|z_2-z_1| + L|z_3-z_1| < \frac12\operatorname{ord}(\alpha)$ force $D = 0$, matching `res:P2.S4.R03` with $(s_1,s_2,s_3,h,h')=(z_1,z_2,z_3,i,i')$.
- Part (ii): $1 \le N = \operatorname{ord}(\varphi) \le 4L$ forces $L \ge 1$; $N(z'-z)\alpha = 0$ and $|N(z'-z)| \le 4L|z'-z| < \operatorname{ord}(\alpha)$ force $z = z'$.
- Part (iii): directly invokes `res:P2.S4.R03` with $n = n_0 \ge 1$ and $L = L_w \ge 2$ (constant $32$ verified in `hostThickExists`), and applies (i)-(ii) on the finite group $A$.

### 3. `res:P2.S4.R06` (Proposition: Sparsity along orbits)

**Verdict:** Sound and complete (0 findings).

**Lean evidence (`rhq.py` verbatim):**
```lean
[theorem] Formalism.HC.Frame.thick_part_one  (Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/FrameFacts.lean:767-789, outside-cone)
   767| theorem thick_part_one {L : ℕ} (T : Finset ℕ) (hT : ∀ s ∈ T, 4 * L * s < φ.n0) (hR : NoRel T L)
   768|     (u₀ t x : φ.A) (hord : 4 * L < addOrderOf x) (i₀ : ℤ) :
   769|     ((Finset.Ico i₀ (i₀ + L)).filter (fun i : ℤ => φ.InTranslate T u₀ (t + i • x))).card ≤ 2 := by
[theorem] Formalism.HC.Frame.thick_part_two  (Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/FrameFacts.lean:790-818, outside-cone)
   790| theorem thick_part_two {L : ℕ} (T : Finset ℕ) (hT : ∀ s ∈ T, 4 * L * s < φ.n0)
   791|     (u₀ t x : φ.A) (hord : addOrderOf (φ.h x) ≤ 4 * L) :
   792|     {y : φ.A | (∃ i : ℤ, y = t + i • x) ∧ φ.InTranslate T u₀ y}.ncard ≤ 1 := by
[theorem] Formalism.HC.Frame.hostThickOrbitH  (Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/FrameFacts.lean:832-840, outside-cone)
   832| theorem hostThickOrbitH {L : ℕ} (T : Finset ℕ) (hT : ∀ s ∈ T, 4 * L * s < φ.n0) (hR : NoRel T L)
   833|     (u₀ t x : φ.A) :
   834|     (4 * L < addOrderOf (φ.h x) → ∀ i₀ : ℤ,
   835|       ((Finset.Ico i₀ (i₀ + L)).filter (fun i : ℤ => φ.InTranslate T u₀ (t + i • x))).card ≤ 2) ∧
   836|     (addOrderOf (φ.h x) ≤ 4 * L →
   837|       {y : φ.A | (∃ i : ℤ, y = t + i • x) ∧ φ.InTranslate T u₀ y}.ncard ≤ 1) := by
```

**Verification:**
- Part (a): valid specialization of `res:P2.S4.R04` (i) to $(A, a_0, v_0)$.
- Part (b): $\operatorname{ord}(h(\varphi)) \mid \operatorname{ord}(\varphi)$, $1 \le N = \operatorname{ord}(h(\varphi)) \le 4L$ gives $L \ge 1$, multiplicative $h(w) = (h(\varphi)^N)^{i'-i} = 1$ matches `res:P2.S1.R01`, the frame axiom gives $w = N(z'-z)a_0 = 0$, hence $n_0 \mid N(z'-z)$ with $|N(z'-z)| \le 4L\max(z,z') < n_0$, giving $z = z'$.
- Part (c): immediate dichotomy from $\operatorname{ord}(h(\varphi)) \le \operatorname{ord}(\varphi)$.

### 4. `res:P2.S4.R07` (Corollary: Thick letters in Frobenius words)

**Verdict:** Sound and complete (0 findings).

**Lean evidence (`rhq.py` verbatim):**
```lean
[theorem] GlobalTheory.HTW.LongWindow.main  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/AtMostTwoThickInWindowLongOrbit.lean:27-55, dom=3)
    27| theorem main : ∀ {R : Ranks} (H : Host R) (τ φ : R.GG), 4 * H.Lw < orderOf φ.2 →
    28|     WindowTwo (fun i : ZMod (orderOf φ) => Thick H (letter τ φ i)) H.Lw := by
[theorem] GlobalTheory.HTW.InertWord.inert_nothree_nonthick  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/InertPrimeNonthickLetterNoThreeThick.lean:16-47, dom=15)
    16| theorem inert_nothree_nonthick : ∀ {R : Ranks} (H : Host R) (τ φ : R.GG), 3 ≤ H.Lw → φ.1.2 = -1 →
    17|     ¬ (φ = R.cc ∧ Thick H τ) →
    18|     NoThree (fun i : ZMod (orderOf φ) => Thick H (letter τ φ i)) ∧
    19|       ∃ i : ZMod (orderOf φ), ¬ Thick H (letter τ φ i) := by
[theorem] GlobalTheory.long_clusters  (Development/AbelianVarietyTheory/Proofs/SatakeParameters/LongOrbitThickLettersClustersAndLength.lean:11-20, dom=4)
    11| theorem long_clusters : ∀ {R : Ranks} (H : Host R) (τ φ : R.GG) (j : ℕ), 4 * H.Lw < orderOf φ.2 → 1 ≤ j →
    12|     2 * j + 2 ≤ H.Lw →
    13|     Clusters (fun i : ZMod (orderOf φ) => Thick H (letter τ φ i)) j ∧ j + 1 ≤ orderOf φ := by
[def] GlobalTheory.HTW.Clusters  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/Alternates.lean:17-22, dom=1)
    17| def Clusters {n : ℕ} (th : ZMod n → Prop) (j : ℕ) : Prop :=
    18|   ∃ (F : Set (ZMod n)) (sp : ZMod n → ℕ),
    19|     (∀ x ∈ F, th x ∧ sp x ≤ j ∧ sp x < n ∧ th (x + sp x) ∧
    20|       (∀ q : ℕ, 0 < q → q < sp x → ¬ th (x + q)) ∧ (∀ q : ℕ, 1 ≤ q → q ≤ j → ¬ th (x - q))) ∧
    21|     ∀ y, th y → ∃! x, x ∈ F ∧ (y = x ∨ y = x + sp x)
[theorem] Formalism.MainNotions.UnusedSlot33.no_three_consecutive_thick_places  (Formalism/SharpRestriction/GlobalSchurBounds/GlobalRankLatticeProofs/NoThreeConsecutiveThickPlaces.lean:222-230, dom=4)
   222| theorem no_three_consecutive_thick_places (D : D7) : TorusPairsWithVariant D := by
```

**Verification:**
- Elementary facts (F1)-(F4) verified (note that (F4) handles wrap-around in $\Z/N$ cleanly for all $l \ge 0$).
- Part (a): valid reduction via (F3)-(F4) to `res:P2.S4.R06` (a) on $[i^\circ, i^\circ + L_w)$.
- Part (c): $N \ge \operatorname{ord}(\varphi_A) > 4 L_w \ge 8s + 8$ gives $N \ge s + 1$ and $N > 2s$; property (W) holds by (a) since $2s < L_w$; all six cluster conditions on $F$, existence of $y' \in F$ (including $y-l_1 \in F$ and $\operatorname{sp}(y-l_1) = l_1$ via (W)), and uniqueness (sign $y' - (l'' - l') = y''$ with $1 \le l'' - l' \le s$ contradicting $y' \in F$) are completely airtight.
- Part (b): $\varphi_2 = -1 \implies \varphi \ne 1 \implies N \ge 2$. All three exhaustive cases ($\varphi = c$; $\varphi \ne c$ with $\operatorname{ord}(\varphi_A) > 4 L_w$; $\varphi \ne c$ with $\operatorname{ord}(\varphi_A) \le 4 L_w$, including $N = 2$ and $\varphi = \iota_d$) are rigorously proved, and the final "In particular" deduction covering `no_three` / `TorusPairsWithVariant` is exact.

## LEANREF POINTER AUDIT

- **Count checked:** 0 (`P2_S4_b.tex` contains 0 `\LeanRef{...}` macros; every proof step is written out explicitly or cites an earlier numbered result via `\cref`).
- **Invalid/misleading pointers found:** 0.
- **Invalid/misleading pointers fixed:** 0.
- *(Supplementary check)* All 28 declarations appearing in `\Lean{...}` lines were checked via `rhq.py sig` and confirmed valid and faithfully matching the statements.

## CHANGED OR ADDED RESULTS

none

## LEDGER REMARKS

none

## REQUESTS TO OTHER FILES

- `paper/tex/sections/P2_S4_a.tex` (`res:P2.S4.R05`): uses `\Thick` for the Behrend set of non-negative integers, whereas `P2_S4_b.tex` (`res:P2.S4.R07`) and `P2_S5.tex` (`res:P2.S5.R05`) use $S_2 \subset \Z_{\ge 0}$ and reserve `\Thick` for $v_0 + S_2 a_0 \subseteq A$ (already noted in the first review as m5).
- `paper/tex/sections/P2_S5.tex` (`res:P2.S5.R05` (C6) and proof of `res:P2.S5.R07` Step 4): uses "no relation of length $L_w$" / "without relation of length $L_w$", whereas `P2_S4_a.tex` (`res:P2.S4.R03`) and `P2_S4_b.tex` (`R04`, `R06`, `R07`) use "free of $L_w$-relations" (already noted in `P2_S4_b.evidence.md`).
- `paper/blueprint/results_part2.jsonl`: `P2.S4.R04` still lists `UpperTheory.T3.hostOfFieldOf` and `hof_thick` in `lean_roots` and outdated `deps` for `P2.S4.R04`, `P2.S4.R06`, and `P2.S4.R07` (already flagged in the first review as m1 and m9).
