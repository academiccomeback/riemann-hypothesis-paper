# Stage B Proof-Level Second Read: `P3_S4_c`

## SUMMARY

All 20 numbered results in `E:/Riemann Hypothesis/paper/tex/sections/P3_S4_c.tex` (`res:P3.S4.R22.L1`, `res:P3.S4.R22`, `res:P3.S4.R22a.L1`, `res:P3.S4.R22a`, `res:P3.S4.R22b`, `res:P3.S4.R22c`, `res:P3.S4.R23`, `res:P3.S4.R24`, `res:P3.S4.R25`, `res:P3.S4.R25a.L1`, `res:P3.S4.R25a.L2`, `res:P3.S4.R25a`, `res:P3.S4.R26`, `res:P3.S4.R27`, `res:P3.S4.R28`, `res:P3.S4.R18`, `res:P3.S4.R19`, `res:P3.S4.R20`, `res:P3.S4.R29`, `res:P3.S4.R30`) were independently audited at proof and definition level against the Lean 4 source (`rhq.py sig`/`src`).

- **Severity counts**: `0` blockers, `0` majors, `6` minors (all 6 minor proof-level issues repaired in place).
- **Disguised outlines / Ledger remarks**: none. Two previously unread Lean sub-proofs (`Formalism.LogVandermondeBounds.product_first_zeroth_parts.finrank_core` / `exists_equiv` for `R22b`, and `Formalism.GrowthSums.top_count_holds` / `next_even_top_holds` for `R25a.L1`) were read in full and confirmed to match the printed proofs in mathematical strength and exact hypotheses. The conditional proposition `res:P3.S4.R22c` is proved completely from its printed hypotheses `(F1)`--`(F3)`, and `rem:P3.S4.R22c.ledger` accurately cross-references `res:P14.S7.R06b` and `res:P14.S4.O12.L1` (where the five level-zero properties are proved in full in Part XIV).
- **Statement changes**: none. All 20 statements match their Lean roots verbatim.
- **Compilation**: `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P3_S4_c.tex" --name P3_S4_c_rev2` succeeded with `27` pages, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines in `main.log`, and `159` undefined references (all external and verified present in `label_index.tsv`).

## PROOF REVIEW

### Finding 1 — `res:P3.S4.R23` (severity: `minor`)
- **Issue**: In the proof of (B) (positivity of ranks), $d_u>0$ is deduced from (E6) by writing "$C_0^{-1}\le d_u\Gamma^2/\Dstar$ with $C_0^{-1}>0$, so $d_u>0$", without mentioning $\Gamma>1$ and $\Dstar>0$ (so that $d_u=0$ forces the right-hand side to vanish and contradict $C_0^{-1}>0$, as in Lean's `jnt_duS_pos_of_proviso` where $0\cdot\Gamma^2/\Dstar=0$).
- **Verbatim `rhq.py` evidence**:
```lean
[theorem] Formalism.MainNotions.GlobalTheoryTheory.jnt_duS_pos_of_proviso  (Formalism/SharpRestriction/GlobalSchurBounds/JointsL.lean:1320-1329, dom=1)
  1320| theorem jnt_duS_pos_of_proviso {D : D7} (L : SizeData₂ D) (C0 : ℝ) (hC0 : 0 < C0) (h : ChProviso_at L C0)
  1321|     (u : D.what₂.Word) : 0 < D.duS u := by
  1322|   rcases Nat.eq_zero_or_pos (D.duS u) with h0 | h0
  1323|   · have h1 := (h u).1
  1324|     rw [h0] at h1
  1325|     have h2 : (0 : ℝ) < C0⁻¹ := inv_pos.mpr hC0
  1326|     simp at h1
  1327|     linarith
  1328|   · exact h0
```
- **Fix applied**: Noted $\Gamma>1$ and $\Dstar>0$ (`\cref{res:P3.S4.R01c}~(b)`, `\cref{res:P3.S4.R02}~(P6)`) explicitly in the proof of (B).

### Finding 2 — `res:P3.S4.R25` (severity: `minor`)
- **Issue**: In the proof of (C): (i) the text twice referred to "the threshold of `\cref{res:P3.S4.R16}`", whereas `res:P3.S4.R16` holds for every $x>\xF$ with no extra threshold beyond $\xF$ (matching Lean's `za_of` taking `Fm.x1 + 1`); (ii) when applying Part (A), the hypothesis $\Nu u = I_u\Nzero u$ of Part (A) (`Fm.nprimeDef x b0 i` in Lean's `linkMu`) was not explicitly cited from `\cref{res:P3.S4.R09}~(F12)`.
- **Verbatim `rhq.py` evidence**:
```lean
[theorem] Formalism.L2.DIV.Wire.za_of  (Formalism/LocalToGlobal/Divisibility/RecBridgeWire.lean:19-21, dom=1)
    19| theorem za_of (Fm : Formalism.MainNotions.FamP eps) : ∃ x0 : ℝ, ∀ x ≥ x0, ∀ i : Fm.Ix x, (Fm.L x i).ZeroAbove :=
    20|   ⟨Fm.x1 + 1, fun x hx i => Formalism.MainNotions.WeightDegreeSizes.zero_gain_above_family Fm x (by linarith) i⟩
```
```lean
[theorem] Formalism.MainNotions.J.linkMu  (Formalism/SharpRestriction/AdmissibleParameterJoins/SumLogPrimeFactorsLe.lean:728-750, dom=14)
   728| theorem linkMu {eps : ℝ} (Fm : FamP eps) (hZ : MuZero Fm) (hF : MuFG Fm) (hR : MuRank Fm)
   729|     (hT : MuTu Fm) (hG : MuDGam Fm) : LinkMu Fm := by
...
   748|   obtain ⟨-, -, -, -, -, -, sQD, -, -, -, -, -, -, -, -, -, -, -, -, -, sG, -, -⟩ := Fm.sizes x b0 i
   749|   exact nprimeMuR_at (Fm.L x i) sQD sG (Fm.nprimeDef x b0 i) (hZ x b1 i)
   750|     (fun u => ⟨hF x b2 i u, hR x b3 i u⟩) CT CG (hT x b4 i) (hG x b5 i) u
```
- **Fix applied**: Rewrote the opening of the proof of (C) to cite `\cref{res:P3.S4.R09}~(F12)` for $\Nu u=I_u\Nzero u$ and `\cref{res:P3.S4.R16}` directly for $x>\xF$, removing the non-existent extra threshold of `res:P3.S4.R16`.

### Finding 3 — `res:P3.S4.R25a.L1` (severity: `minor`)
- **Issue**: In the proof of (b), after establishing $G'<n'$ and that every window $W_{n'}(i,G')$ meets $\mathsf P$, the text wrote: "if $t\in\mathsf P$ then the next element of $\mathsf P$ in the cyclic order (possibly $t$ itself) is at distance at most $G'$ from $t$ (apply the claim to the window starting at $t+1$)." Because $G'<n'$, the window $W_{n'}(t+1,G')=\{(t+D)\bmod n':1\le D\le G'\}$ cannot contain $t$, so the parenthetical "(possibly $t$ itself)" is slightly misleading. (Lean's `top_count_holds` avoids cyclic gaps altogether by injecting `range n` into `T × Icc 1 G'` via `next_even_top_holds`.)
- **Verbatim `rhq.py` evidence**:
```lean
[theorem] Formalism.GrowthSums.top_count_holds  (Formalism/GrowthSums/FactorialBaseGrowth/NextEvenTopHolds.lean:71-147, dom=1)
    71| theorem top_count_holds : TopCount := by
    72|   intro n T L₂ K r u M₀ G' N₁ hr hu hn hG hT hgood
    73|   have hnext := next_even_top_holds n T L₂ K r u M₀ G' N₁ hr hu hn hG hT hgood
    74|   obtain ⟨_, _, hInt⟩ := hgood
    75|   have hℓpos : 0 < (6 * r + 1) * u := Nat.mul_pos (by omega) (by omega)
    76|   have hnpos : 0 < n := lt_of_lt_of_le (Nat.mul_pos (by omega) hℓpos) hn
    77|   have hGpos : 0 < G' := lt_of_lt_of_le (Nat.mul_pos (by omega) hℓpos) hG
    78|   constructor
    79|   · have hsub : range n ⊆ (T ×ˢ Icc 1 G').image (fun p => (p.1 + n * G' - p.2) % n) := by
```
- **Fix applied**: Removed "(possibly $t$ itself)" and noted explicitly "(apply the claim to the window starting at $t+1$; since $G'<n'$, this window does not contain $t$)".

### Finding 4 — `res:P3.S4.R25a` (severity: `minor`)
- **Issue**: In the case $p<\pzero$ of the proof of (i), the bound $a p^{-L_1(p)}\le a/p$ was justified only by the bare parenthetical `($L_1(p)\ge 1$)`, without reminding the reader why $L_1(p)=\ceil{\log_p((kx^{26})^4)}\ge 1$ holds (namely $p<\pzero=k^2x^{26}\le(kx^{26})^4$).
- **Verbatim `rhq.py` evidence**:
```lean
[theorem] Formalism.MainNotions.G.TopChoiceBounds.bt_II  (Formalism/SharpRestriction/GrowthBounds/TopChoiceBounds.lean:3345-3400, dom=7)
  3389|     unfold tIIf
  3390|     exact bt_real_tII htII hr0 hN0 (mul_div_le_div_of_le ha0 hp0 hk0 hLak)
  3391|       (mul_rpow_neg_le_div ha0 (by linarith only [hp2]) (one_le_first_length_at_scale D L.sc (by linarith only [hp2]) (by linarith only [hk5])))
```
- **Fix applied**: Expanded the parenthetical to `($L_1(p)\ge1$, since $p<\pzero$ and $\pzero=k^2x^{26}\le(kx^{26})^4$)` (and added a clean break opportunity in the nearby $N^+(n')c_0$ inequality).

### Finding 5 — `res:P3.S4.R26` (severity: `minor`)
- **Issue**: (i) In the proof of (e), the bound $\sum_{p<y}\frac{\log p}{p}\le 2\log y$ ($y\ge 1$) cited `\cref{res:A.1.4}` with the wording "in the form used:", whereas `res:A.1.4`~(d) now directly states that exact bound; (ii) in the proof of (f), the threshold choice for $x$ listed "$x\ge 5$, $x^9\le b$, $m\ge 6$, and level primes have the right size" without explicitly stating $x>\xF$, which is required to invoke (Z1), (Z2), and part (b) (as in Lean's `placesF_min'`, line 62: `have hx1 : Fm.x1 < x`).
- **Verbatim `rhq.py` evidence**:
```lean
[theorem] Formalism.L2.GlobalTheoryTheory.Places.placesF_min'  (Formalism/LocalToGlobal/GlobalTheory/PlacesMin.lean:23-121, dom=96)
    62|   have hx1 : Fm.x1 < x := by linarith [le_abs_self Fm.x1]
    63|   have hx5 : 5 ≤ x := by linarith
    64|   have hxC : 4 * |CT| + 1 ≤ x := by linarith
    65|   have hsx : (Fm.L x i).sc.x = x := Fm.L_x x i hx1
    66|   have hse : (Fm.L x i).sc.eps = eps := Fm.L_eps x i
    67|   have S := Fm.sizes x hx1 i
```
- **Fix applied**: Cited `\cref{res:A.1.4}~(d)` in (e) (retaining the two-line direct verification) and added explicit `$x>\xF$` to the opening of (f).

### Finding 6 — `res:P3.S4.R30` (severity: `minor`)
- **Issue**: (i) In the proof of (a), the text asserted "by `\cref{res:P3.S1.R10l}` it satisfies hypothesis (D$_L$) of `\cref{res:P3.S1.R07}` ... so `\cref{res:P3.S1.R07}` gives $\mumin(\Rdual)=-\mumax(\Rrow)$." In the current `P3_S1_a.tex`, (D$_L$) is a *conclusion* (not a hypothesis) of `res:P3.S1.R07`, proved inside `res:P3.S1.R07` from `res:P3.S1.R10l`. (ii) In the proof of (c), the base word of the point was denoted $u_0$ rather than $u_\ast$ (`res:P3.S4.R02`~(P4)), and deducing $d_{u_\ast}>0$ from (E6) did not mention $\Gamma>1$ and $\Dstar>0$.
- **Verbatim `rhq.py` evidence**:
```lean
[theorem] Formalism.MainNotions.Lnk.lat_at  (Formalism/SharpRestriction/GlobalSchurBounds/QuadraticLogDerivCongr.lean:1323-1334, outside-cone)
  1323| theorem lat_at (D : D7) (hR : D.RRFull) (hN : D.NuFull) (hr : ∀ u, 0 < (D.div.Nu u).rank)
  1324|     (hrr : 0 < D.div.RR.rank) : Lat_at D := by
...
  1333|   · exact bridge_dual_mu_holds D.what₂.LL D.div.RR ⟨D.div_good.1, hR.1, hR.2⟩ hrr
```
```lean
[theorem] Formalism.MainNotions.Lnk.rrRankF_of  (Formalism/SharpRestriction/GlobalSchurBounds/TopDensityNGeSixteen.lean:1424-1469, outside-cone)
  1452|   have hdu : 0 < (Fm.D x i).duS (Fm.D x i).u₀ := by
  1453|     by_contra hcon
  1454|     have hz : (Fm.D x i).duS (Fm.D x i).u₀ = 0 := by omega
  1455|     have h1 := (hP (Fm.D x i).u₀).1
  1456|     rw [hz] at h1
  1457|     have h2 : (0 : ℝ) < C0⁻¹ := inv_pos.mpr hC0
  1458|     simp at h1
  1459|     linarith
```
- **Fix applied**: Rewrote the sentence in (a) to "The lattice $\Rrow$ is good of positive rank, so `\cref{res:P3.S1.R07}` (equally `\cref{res:P3.S1.R10l}`) gives $\mumin(\Rdual)=-\mumax(\Rrow)$." In (c), aligned the base-word notation to $u_\ast$ (`\cref{res:P3.S4.R02}~(P4)`), noted $\Gamma>1$ and $\Dstar>0$, and applied (b) with $u_0=u_\ast$.

## LEANREF POINTER AUDIT

- `\LeanRef{...}` pointers checked: `0` (`P3_S4_c.tex` contains no `\LeanRef{...}` pointers; all proofs are written out directly in ordinary mathematics).
- Invalid or misleading `\LeanRef{...}` pointers found / fixed: `0` / `0`.
- Additional verification: all `182` unique Lean declaration names appearing in `\Lean{...}` lines across the 20 numbered results were batch-checked via `rhq.py sig`; all `182` exist (`0` missing).

## CHANGED OR ADDED RESULTS

none

## LEDGER REMARKS

none

## REQUESTS TO OTHER FILES

none
