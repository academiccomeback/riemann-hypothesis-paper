# Review 2 Referee (Blind-Unfolding Audit of Stage B Statement Edits): `P3_S4_a.tex`

## STATEMENT AUDIT

Scope: independent blind-unfolding referee audit of all statements changed or added in Stage B (`review2`) for `P3_S4_a.tex`:
- `res:P3.S4.R07a` (definition, line 295) — **Verdict (on `review2` text before any referee repair): `EXACT`**.

Integrity check confirmed: `0` deleted non-Ledger labels, `0` lost `\Origin`/`\Lean` lines.
Blind unfolding notes written prior to inspecting `P3_S4_a.tex`, `P3_S4_a.review2.md`, or `P3_S4_a.evidence.md`: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_rev2_P3_S4_a/blind_lean_notes.md`.

### Clause-by-clause audit of `res:P3.S4.R07a`

All 29 symbols in the `\Lean` line (`Formalism.MainNotions.G.Inst`, `G.hP`, `G.IsCs`, `G.partner`, `G.fill`, `G.kaJ`, `G.stepP`, `G.nP`, `G.Good`, `G.rhoB`, `G.InBand`, `G.DIIf`, `G.DIf`, `G.tIIf`, `G.kapIIf`, `G.tIf`, `G.g0`, `G.gU`, `G.Pr`, `G.Cand`, `G.Sig`, `G.VV`, `G.Sv`, `G.tauP`, `G.ioP`, `G.gainP`, `G.TTP`, `Formalism.MainNotions.NoGain`, `Formalism.BasicNotions.posPl`) and all helper definitions they reference (`G.Consts`, `G.HH`, `G.hG`, `G.KG`, `G.rG`, `G.N1`, `G.Gp`, `G.cG`, `G.Nm`, `G.L1`, `G.L2`, `G.Nstar`, `G.La`, `G.Qp`, `G.gam`, `G.c0num`, `G.frobSet`, `G.IsResidueClassZero`, `G.IsSg`, `G.IsTopPl`, `G.IsThickPl`, `G.IsThinPl`, `G.fillG`, `G.reps`, `G.topsOn`, `G.Nv`, `G.topsPos`, `G.wPos`, `G.IsV`, `G.NplusF`, `G.dMinus`, `G.c6f`, `G.kapLoc`, `G.al`, `G.capU`, `G.IsDist`, `G.Excl`, `G.dl`, `G.Dp`, `G.tv`, `G.kapv`, `G.goodReps`, `G.aL`, `G.bL`, `G.plGG`, `G.IsTypeV`, `G.posAdd`, `G.goodU`, `G.goodEll`, `G.orbitSmallMultiplicity`, `G.goodG'`, `G.orbitWindowCount`, `G.IsGoodOrbit`, `Formalism.G0.GoodOrbitIntervalTileCondition`, `CondA`, `CondTiles`, `CondIntervals`, `SizeData₂.lifts`, `Scale.*`, `Ranks.N`, `Host.cls`, `Host.TT`, `Host.T2`, `Host.u0`, `Frame.dig`, `Frame.iotaInv`) were unfolded blindly via `rhq.py` and verified field by field against lines 295–361 of `P3_S4_a.tex`:

- **Preamble & (a) Frobenius data**: Zero-extended top weights $(\mathfrak a,\mathfrak b)$ match `G.aL`, `G.bL`; `hP` (`Classical.epsilon` on `frobSet D p`, `.2`, `iotaInv`), `IsCs` (`IsResidueClassZero D p ∧ Odd (addOrderOf (hP D p)) ∧ hP D p ≠ 0`), `stepP`, and `nP` (including `2 * addOrderOf (2 • hP D p)` for signal primes) match exactly.
- **(b) Signed places**: `plGG`, `IsTopPl`, `IsThickPl` (with $\Thick = \{z\,a_0 + v_0 : z \in S_2\}$ matching `D.host.T2.image (fun s => D.R.dig s + D.host.u0)`), `IsThinPl`, `partner`, and `posPl` (`xor` ↔ addition mod 2) match exactly.
- **(c) Gain instance**: All 9 fields of `G.Inst D L` (`bs`, `bs_orb`, `bs_step`, `off`, `off_top`, `off_thin`, `off_thick` with `+ 1` only for thick and unconditional `j ∈ ℕ`, `kapI`, `ep : ℕ → ℕ`) match exactly.
- **(d) Fills**: `fill`, `kaJ`, `fillG` match exactly.
- **(e) Orbits (edited in `review2`)**: `reps`, `topsOn`, `Nv`, `topsPos`, `wPos`, and `IsV` match exactly. In particular, `review2`'s repair adding `$0\le i<n_p$` (`for some even integer $0\le i<n_p$`) matches `∃ i : ℕ, i < nP D p ∧ Even i ∧ X.bs (stepP D p) t + i • hP D p = t` exactly and resolves the pre-`review2` bug for odd $n_p$.
- **(f) Global constants**: `hG`, `KG`, `rG`, `M_0`, `G'`, `N_1` (positive arguments so `Nat.ceil` = ordinary ceiling), `cG`, `Nstar`, `L1` (positive for primes $p\ge 2$ since $k\ge 5$, $x>1$), `L2` (`2 * sSup {...}` = `2 max`, finite via $L_1(p)\le L_1(2)$, `0` if empty), `La`, `rhoB`, `Qp`, `gam`, `c0num`, `InBand` (non-strict `p0 ≤ p`, strict `p < X'`, non-strict band bounds), `Good` (verified against `res:P2.S4.R05a` (2) and `GoodOrbitIntervalTileCondition`), and `goodReps` match exactly.
- **(g) Thresholds**: `NplusF`, `DIIf`, `DIf` (`\ceil{\cdot}_+` matching `Nat.ceil`, `(x^(26/2))^2 = x^26`), `tIIf`, `kapIIf`, `c6f`, `tIf` (including `dMinus` and `(y-d) mod n'` matching `posAdd y (n'-d)`), `kapLoc`, `Dp` (using `n_p`), `tv` (using `n_p` for $p<\pzero(k)$ and `o_p` for $p\ge\pzero(k)$), and `kapv` match exactly.
- **(h) Orbit gains**: `al`, `capU`, `IsDist`/`Excl`, `dl`, `g0`, `gU` (matching `¬ IsV`, `min` without `max 0`, and `tsum` convention stated in line 10), and `Pr` (both branches) match exactly.
- **(i) Candidates & served orbits**: `Cand` (all 5 conjuncts including `p.Prime`), `Sig`, `VV` (non-strict `Sig ≤ x^(-eps)`), and `Sv` (`Int.ceil` of nonnegative sum over `lifts D = {1..m}`) match exactly.
- **(j) Ledger functions**: `tauP` (guarded by `VV = ∅`, using `\ceil{\operatorname{tv}}_+`), `ioP`, `gainP` (guarded by `(IsResidueClassZero ∧ hP = 0) ∨ X''(n) < p`), and `TTP` (guarded by `IsSg ∨ X' ≤ p`) match exactly.
- **(k) No-gain primes**: All 4 disjuncts of `Formalism.MainNotions.NoGain`, including `p < X'(1 + Cr * rhoB)` and the wider band clause `p0 ≤ p ∧ ∃ i ≥ 1, |p^i - X'| ≤ rhoB * X'` (without `p < X'`), match exactly. Closing remark (line 360) is verified.

### Verbatim `rhq.py` Evidence (Key Signatures & Definitions)

```text
[structure] Formalism.MainNotions.G.Inst  (Formalism/SharpRestriction/GrowthBounds/IsResidueClassZero.lean:141-151, dom=1)
   141| structure Inst (D : D7) (L : SizeData₂ D) where
   142|   bs : HH D → HH D → HH D
   143|   bs_orb : ∀ h t, ∃ i : ℕ, bs h t + i • h = t
   144|   bs_step : ∀ h t, bs h (t + h) = bs h t
   145|   off : ℕ → Bool × HH D → ℝ
   146|   off_top : ∀ j z, IsTopPl D z → L.sc.b' / L.sc.x ≤ off j z ∧ off j z ≤ L.sc.b' / L.sc.x + L.etaSz
   147|   off_thin : ∀ j z, IsThinPl D z → L.sc.w'' D.R.n ≤ off j z ∧ off j z ≤ L.sc.w'' D.R.n + L.etaSz
   148|   off_thick : ∀ j z, IsThickPl D z → L.sc.b ≤ off j z ∧ off j z ≤ L.sc.b + L.etaSz + 1
   149|   kapI : ℕ → (n' : ℕ) → Finset (Fin n') → (Fin n' → ℤ) → (Fin n' → ℤ) → ℝ
   150|   ep : ℕ → ℕ

[def] Formalism.MainNotions.G.IsV  (Formalism/SharpRestriction/GrowthBounds/IsResidueClassZero.lean:179-181, dom=1)
   179| def IsV (X : Inst D L) (p : ℕ) (t : HH D) : Prop :=
   180|   ∃ i : ℕ, i < nP D p ∧ Even i ∧ X.bs (stepP D p) t + i • hP D p = t

[def] Formalism.MainNotions.G.nP  (Formalism/SharpRestriction/GrowthBounds/IsResidueClassZero.lean:163-165, dom=1)
   163| def nP (D : D7) (p : ℕ) : ℕ :=
   164|   if IsSg D p then 2 * addOrderOf (2 • hP D p) else addOrderOf (hP D p)

[def] Formalism.MainNotions.G.gU  (Formalism/SharpRestriction/GrowthBounds/IsResidueClassZero.lean:254-259, dom=1)
   254| def gU (X : Inst D L) (K : Consts) (a b : HH D → ℤ) (p j : ℕ) (t0 : HH D) : ℝ :=
   255|   gam p * (∑ s ∈ topsOn X p t0, al L a s) -
   256|     (∑ s ∈ (topsOn X p t0).filter (fun s => ¬ IsV X p s), ∑' e : ℕ,
   257|       if Odd e then min (al L a s / (p : ℝ) ^ e) (capU X b p j s e) else 0) -
   258|     dl X K p t0

[def] Formalism.MainNotions.G.Pr  (Formalism/SharpRestriction/GrowthBounds/IsResidueClassZero.lean:262-268, dom=1)
   262| def Pr (X : Inst D L) (K : Consts) (b : HH D → ℤ) (p j : ℕ) (t0 : HH D) : ℝ :=
   263|   if L.sc.p0 D.R.k ≤ (p : ℝ) then
   264|     (∑ s ∈ (topsOn X p t0).filter (fun s => ¬ IsV X p s), (fillG X b j (false, s) - (b s : ℝ))) +
   265|       K.Pr1 * (nP D p : ℝ) * (L.sc.w'' D.R.n + L.etaSz + cG L + Nm D)
   266|   else (rG L.sc : ℝ) * ((Nv X p t0 : ℝ) * (2 * L.sc.b' + cG L) +
   267|       (nP D p : ℝ) * (L.sc.w'' D.R.n + L.etaSz + cG L + Nm D))

[def] Formalism.MainNotions.NoGain  (Formalism/SharpRestriction/ParConsts.lean:24-30, dom=1)
    24| def NoGain {D : D7} {L : SizeData₂ D} (X : G.Inst D L) (K : G.Consts) (Cr : ℝ) (p : ℕ) : Prop :=
    25|   ((p : ℝ) < L.sc.X' * (1 + Cr * G.rhoB D K L.sc) ∧ G.IsResidueClassZero D p ∧
    26|     ((addOrderOf (G.hP D p) : ℝ) < L.sc.x ^ (L.sc.eps / 4) ∨
    27|       (L.sc.p0 D.R.k ≤ (p : ℝ) ∧ ∃ i : ℕ, 1 ≤ i ∧ |(p : ℝ) ^ i - L.sc.X'| ≤ G.rhoB D K L.sc * L.sc.X') ∨
    28|       (G.Cand D L K p ∧ L.sc.x ^ (-L.sc.eps) < G.Sig X K (G.aL L) (G.bL L) p))) ∨
    29|   L.sc.X'' D.R.n < (p : ℝ) ∨ ¬ (G.IsResidueClassZero D p ∨ G.IsSg D p) ∨ G.IsCs D p

[def] Formalism.BasicNotions.posPl  (Formalism/LocalRingCardinality/DataForced.lean:19-21, dom=1)
    19| def posPl (D : D7) (p : ℕ) (z : Bool × HH D) (e : ℕ) : Bool × HH D :=
    20|   (xor z.1 (partner D p z.2 e).1, (partner D p z.2 e).2)
```

(Full verbatim `rhq.py` output for all 29 `\Lean` symbols and their helpers is archived in `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_rev2_P3_S4_a/blind_lean_notes.md`.)

## PROOF REVIEW

`res:P3.S4.R07a` is a definition with no proof block; its embedded mathematical justifications were audited and verified:
- Uniqueness of $h_p$ for unramified $p$ in $E$ (line 298): sound, since $\Gal(E/\Q) \cong G_0 \times MA$ is abelian and every prime $p$ has at least one prime ideal $P \subset \cO_E$ above it with an arithmetic Frobenius element.
- Base-point coset characterization in (c) (line 300): sound, since $A$ is finite so $\N h = \Z h$, hence `bs_orb` and `bs_step` characterize a base point on each coset of $\Z h$.
- Finiteness of $\{L_1(p) : p \text{ inert prime}\}$ in (f) (line 308): sound, since $k \ge 5$, $x > 1$, so $(kx^{26})^4 > 1$, and $p \ge 2$ gives $0 < L_1(p) \le L_1(2)$.
- Integrality of $\tau_{\mathsf X}(p)$ in the closing remark (line 360): sound, since $\operatorname{ep}(p)$, $\ceil{\operatorname{tv}(p,t_0)}_+$, $D_p$, and $m$ are natural numbers.

No defects remain (`0` blockers, `0` majors, `0` deviations, `0` wrong); `0` edits to `P3_S4_a.tex` were required.

Build check:
`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P3_S4_a.tex" --name P3_S4_a_rev2ref`
Result: `OK`, `35` pages, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines in `main.log`, `0` overfull boxes > 10pt (max 3pt), `0` non-ASCII characters in `P3_S4_a.tex`.

## CHANGED OR ADDED RESULTS

res:P3.S4.R07a
