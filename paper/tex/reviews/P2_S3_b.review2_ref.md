# Blind-Unfolding Referee Report of Stage B (`review2`) Edits: `P2_S3_b`

- **Section file:** `E:/Riemann Hypothesis/paper/tex/sections/P2_S3_b.tex`
- **Blind Lean unfolding notes:** `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_rev2_P2_S3_b/blind_lean_notes.md` (written strictly prior to reading `P2_S3_b.tex`, `P2_S3_b.review2.md`, or `P2_S3_b.evidence.md`).
- **Integrity check (`before_stageB/P2_S3_b.tex` vs current `sections/P2_S3_b.tex`):** `0` deleted non-Ledger labels, `0` lost `\Origin`/`\Lean` lines. All 7 numbered labels (`res:P2.S3.R08`, `R08a`, `R09`, `R10.L1`, `R10`, `R11.L1`, `R11`), 7 `\Origin{F}` tags, and 7 `\Lean{...}` lines remain intact.
- **Results audited:** `1` (`res:P2.S3.R10`, changed in `review2`).
- **Pre-repair verdicts (`review2` text before referee repairs):** `0` `EXACT`, `1` `DEVIATION` (`res:P2.S3.R10`, minor domain/wording precision blemishes only; repaired in place to `EXACT`), `0` `WRONG`, `0` `NOT CHECKED`.
- **Severity counts:** `0` blockers, `0` majors, `3` minors (`2` minor statement clarifications/typo fixes + `1` matching proof clarification in `res:P2.S3.R10`).
- **Statements corrected:** `1` (`res:P2.S3.R10`).
- **Build verification (`P2_S3_b_rev2ref`):** `OK`, `14` pages, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines, `0` overfull boxes > 10pt (max `9pt`), `0` non-ASCII bytes in `P2_S3_b.tex`, `50` expected external cross-section references.

---

## STATEMENT AUDIT

### `res:P2.S3.R10` (Proposition, line 159) — Pre-repair verdict: **`DEVIATION`** (minor; `0` blockers, `0` majors; repaired in place)

- **First Lean root:** `UpperTheory.Top.boundedTw`
- **All 12 `\Lean` declarations unfolded blindly:** `UpperTheory.Top.boundedTw`, `UpperTheory.Top.realBox`, `UpperTheory.Top.RealBox`, `UpperTheory.Top.pairRows`, `GlobalTheory.EX.PairRow`, `Formalism.MainNotions.Inhab.Boxq`, `GlobalTheory.EX.BoxH`, `GlobalTheory.EX.BoxW`, `GlobalTheory.EX.dlogH`, `hof_box`, `hof_abs_dlogH_le`, `UpperTheory.Top.TwistForm` (together with `PairGood`, `WinPair`, `ZeroBox`, `height`, `tw`, `HostRaw`, `Frame`, `PChar`, `Level.cyc`, `HostRaw.{Bounded,BoundedCharsPointwise,IsPrimOf,IsCharE,Kept,dirAt,condN}`, `An.{gChi,logDerivativeAtOne,Induces}`, `Scale`, `Ranks`, `Host`, `RankVal`, `HostConst`, `PairWin`, `QDq`, `BoundsAtX`, `GoodAllFor`, `IsCharH`, `GlobalTheoryTheory.{X1,X2,IsRealChar,GoodFor,Induces,kronSym,kron2,chDir,psDir,chi8}`, `hof_odd`, `hof_log_le_rpow`, and `UpperTheory.T3.supplyOfAdmOf`).

#### Verbatim `rhq.py` Evidence

```lean
[theorem] UpperTheory.Top.boundedTw  (Development/AutomorphicArithmetic/CharacterBoxes/BoundedTw.lean:45-57, dom=2)
    45| theorem UpperTheory.Top.boundedTw :
    46|     ∀ (ψ : PChar) (φ : Frame) (H : HostRaw φ) (eps Y x : ℝ), 0 < eps → 1 ≤ x → Y ≤ x → TwistForm ψ H → ψ.N ∣ H.QS →
    47|       (∀ l : ℕ, l.Prime → l ∣ H.QS → l ∣ 2 * ψ.N) → PairGood ψ.N eps Y x H.q H.d →
    48|       H.BoundedCharsPointwise (Level.cyc ψ).KEPT x eps ∧
    49|         ∀ θ ∈ H.Bounded (Level.cyc ψ).KEPT, ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N), H.IsPrimOf θ χ → ‖An.logDerivativeAtOne χ‖ ≤ 4 * Real.log x
```

```lean
[def] UpperTheory.Top.TwistForm  (Development/AutomorphicArithmetic/CharacterBoxes/TwistForm.lean:14-18, dom=1)
    14| def TwistForm (ψ : PChar) {φ : Frame} (H : HostRaw φ) : Prop :=
    15|   ∀ θ : φ.Char, Frame.TrivialOnFirstFactor θ → ∃ ξ ∈ Subgroup.zpowers ψ.χ, ∃ i j : Fin 2,
    16|     θ φ.iod = (-1) ^ (j : ℕ) ∧
    17|       ∀ a : ℕ, a.Coprime H.condN → H.dirAt θ a = tw (fun b => ξ (b : ZMod ψ.N)) H.q H.d i j a
```

```lean
[theorem] UpperTheory.Top.realBox  (Development/AutomorphicArithmetic/CharacterBoxes/RealBox.lean:99-113, dom=13)
    99| theorem UpperTheory.Top.realBox :
   100|     ∀ (M : ℕ) (φ : Frame) (H : HostRaw φ) (eps Y X : ℝ), 0 < M → (∀ l : ℕ, l.Prime → l ∣ H.QS → l ∣ 2 * M) → ordCompl[2] H.QS ∣ M →
   101|       PairGood M eps Y X H.q H.d →
   102|       (∀ χ : PChar, H.IsCharE χ.χ → χ.IsReal → (H.q ∣ χ.N ∨ H.d ∣ χ.N) →
   103|         ZeroBox (height M eps Y (if H.d ∣ χ.N then 1 else 0)) χ.χ ∧
   104|           (χ.N : ℝ) ≤ height (ordCompl[2] H.QS) eps Y (if H.d ∣ χ.N then 1 else 0)) ∧ RealBox H
```

```lean
[def] UpperTheory.Top.RealBox  (Development/AutomorphicArithmetic/CharacterBoxes/PairGood.lean:32-35, dom=1)
    32| def RealBox {φ : Frame} (H : HostRaw φ) : Prop :=
    33|   ∀ ψ : PChar, H.IsCharE ψ.χ → ψ.IsReal → (H.q ∣ ψ.N ∨ H.d ∣ ψ.N) →
    34|     ∀ β : ℝ, 1 - 1 / 400 < β → DirichletCharacter.LFunction ψ.χ β ≠ 0
```

```lean
[theorem] UpperTheory.Top.pairRows  (Development/AutomorphicArithmetic/CharacterBoxes/PairRows.lean:334-388, dom=15)
   334| theorem UpperTheory.Top.pairRows :
   335|     ∀ eps C0 : ℝ, 0 < eps → eps < 1 / 52 → ∃ x0 : ℝ, ∀ (s : Scale) (R : Ranks) (H : Host R) (M : ℕ) (Y : ℝ), s.eps = eps → x0 ≤ s.x →
   336|       RankVal s R → HostConst s C0 H → 0 < M → PairWin s Y → PairGood M eps Y s.x H.q H.d →
   337|       PairRow Y eps H ∧ QDq s.x eps 4 H.q H.d ∧ Boxq Y eps H.q H.d ∧ (4 * R.t * R.r + 1 < H.q ∧ 4 * R.t * R.r + 1 < H.d)
```

```lean
[theorem] hof_box  (Development/AutomorphicArithmetic/ShortNorms/hostOfFieldOf.lean:135-158, dom=14)
   135| private theorem hof_box {R : Ranks} (H : Host R) {M : ℕ} {eps Y X : ℝ} (hM : 0 < M) (hQ : H.QS ∣ Nat.lcm (2 ^ (R.e + 2)) M)
   136|     (hG : PairGood M eps Y X H.q H.d) : BoxH H Y eps ∧ UpperTheory.Top.RealBox H.toHostRaw

[theorem] hof_abs_dlogH_le  (Development/AutomorphicArithmetic/ShortNorms/hostOfFieldOf.lean:38-46, dom=5)
    38| private theorem hof_abs_dlogH_le {R : Ranks} (H : Host R) {x eps C : ℝ} (h : QDq x eps C H.q H.d) :
    39|     |dlogH H| ≤ C * Real.log x
```

```lean
[def] GlobalTheory.EX.PairRow  (Development/AbelianVarietyTheory/Definitions/GlobalTwisting/PairRowIffQdRows.lean:68-74, dom=1)
    68| def PairRow (Y eps : ℝ) {R : Ranks} (H : Host R) : Prop :=
    69|   H.q.Prime ∧ H.q % 8 = 3 ∧ Real.sqrt (GlobalTheoryTheory.X1 Y eps) < H.q ∧ (H.q : ℝ) ≤ GlobalTheoryTheory.X1 Y eps ∧
    70|   H.d.Prime ∧ H.d % 16 = 7 ∧ Real.sqrt (GlobalTheoryTheory.X2 Y eps) < H.d ∧ (H.d : ℝ) ≤ GlobalTheoryTheory.X2 Y eps ∧
    71|   GlobalTheoryTheory.kronSym (-(H.d : ℤ)) H.q = 1 ∧
    72|   (∀ p : ℕ, p.Prime → (p : ℝ) ≤ Y ^ (eps / 5) → GlobalTheoryTheory.kronSym (-(H.d : ℤ)) p = 1) ∧
    73|   Real.log (H.QS * H.q * H.d) ≤ 2 * Y ^ (eps / 5) * Real.log Y ^ 2

[def] Formalism.MainNotions.Inhab.Boxq  (Formalism/SharpRestriction/InertJacobiLevels/AsmIface.lean:170-178, dom=1)
   170| def Boxq (x eps : ℝ) (q d : ℕ) : Prop :=
   171|   GoodAllFor (8 * GlobalTheoryTheory.X1 x eps) (GlobalTheoryTheory.psDir q) (8 * q * d) ∧
   172|   GoodAllFor (8 * GlobalTheoryTheory.X1 x eps) (fun a => GlobalTheoryTheory.chi8 a * GlobalTheoryTheory.psDir q a) (8 * q * d) ∧
   173|   GoodAllFor (8 * GlobalTheoryTheory.X1 x eps * GlobalTheoryTheory.X2 x eps) (GlobalTheoryTheory.chDir d) (8 * q * d) ∧
   174|   GoodAllFor (8 * GlobalTheoryTheory.X1 x eps * GlobalTheoryTheory.X2 x eps) (fun a => GlobalTheoryTheory.chi8 a * GlobalTheoryTheory.chDir d a) (8 * q * d) ∧
   175|   GoodAllFor (8 * GlobalTheoryTheory.X1 x eps * GlobalTheoryTheory.X2 x eps) (fun a => GlobalTheoryTheory.chDir d a * GlobalTheoryTheory.psDir q a) (8 * q * d) ∧
   176|   GoodAllFor (8 * GlobalTheoryTheory.X1 x eps * GlobalTheoryTheory.X2 x eps)
   177|     (fun a => GlobalTheoryTheory.chi8 a * GlobalTheoryTheory.chDir d a * GlobalTheoryTheory.psDir q a) (8 * q * d)

[def] GlobalTheory.EX.BoxH  (Development/AbelianVarietyTheory/Definitions/GlobalTwisting/ThinScalesIffHostBound.lean:68-72, dom=1)
    68| def BoxH (H : Host R) (Y eps : ℝ) : Prop :=
    69|   ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N), IsCharH H χ → GlobalTheoryTheory.IsRealChar χ →
    70|     (H.d ∣ N → GlobalTheoryTheory.GoodFor (8 * ((ordCompl[2] H.QS : ℕ) : ℝ) * GlobalTheoryTheory.X1 Y eps * GlobalTheoryTheory.X2 Y eps) χ) ∧
    71|     (H.q ∣ N → ¬ H.d ∣ N → GlobalTheoryTheory.GoodFor (8 * ((ordCompl[2] H.QS : ℕ) : ℝ) * GlobalTheoryTheory.X1 Y eps) χ)

[def] GlobalTheory.EX.BoxW  (Development/AbelianVarietyTheory/Definitions/GlobalTwisting/ThinScalesIffHostBound.lean:73-75, dom=1)
    73| def BoxW (s : Scale) (H : Host R) : Prop :=
    74|   ∃ Y : ℝ, PairWin s Y ∧ PairRow Y s.eps H ∧ Boxq Y s.eps H.q H.d ∧ BoxH H Y s.eps

[def] GlobalTheory.EX.dlogH  (Development/AbelianVarietyTheory/Definitions/GlobalTwisting/ThinScalesIffHostBound.lean:24-29, dom=1)
    24| def dlogH (H : Host R) : ℝ :=
    25|   haveI : Fact H.d.Prime := ⟨H.hyp.2.1⟩
    26|   haveI : NeZero H.d := ⟨H.hyp.2.1.ne_zero⟩
    27|   (deriv (DirichletCharacter.LFunction ((quadraticChar (ZMod H.d)).ringHomComp (Int.castRingHom ℂ))) 1 /
    28|     DirichletCharacter.LFunction ((quadraticChar (ZMod H.d)).ringHomComp (Int.castRingHom ℂ)) 1).re
```

#### Audit Findings on `review2`'s Text (Before Referee Repairs)

1. **`review2`'s edit in Setting (line 160) verified completely sound:** Replacing "the real primitive character modulo $8$ ($\chi_8(v)=(\frac2v)$ for odd $v$)" with "the even real primitive character modulo $8$ ($\chi_8(v)=(\frac2v)$ for odd $v\ge1$)" eliminates the false uniqueness claim (since modulo $8$ there are two real primitive characters, even $\chi_8$ and odd $\chi_{-8}$) and matches Mathlib's `ZMod.χ₈`, `GlobalTheoryTheory.chi8 = kron 2`, and `real_character_mod_eight` (`PairRows.lean:140-169`).
2. **Part (a) vs `UpperTheory.Top.boundedTw` and `TwistForm` (`EXACT`):** Every hypothesis (`ψ`, `φ`, `H`, $\eps>0$, $1<Y\le x$ [the $Y>1$ restriction is the totality convention of `res:P2.S3.R08a` and implies $1\le x$ and $Y\le x$], `(T)` = `TwistForm ψ H`, `(D)` = $\cond\mid Q_S$ and prime support $\mid 2\cond$, `(P)` = `PairGood ψ.N eps Y x H.q H.d`) and both conclusions (`BoundedCharsPointwise (Level.cyc ψ).KEPT x eps` and $\abs{\LdL{\chi_\theta}}\le 4\log x$) match verbatim.
3. **Part (b) vs `UpperTheory.Top.realBox`, `RealBox`, `hof_box`, and `BoxH` (`EXACT`):** Every hypothesis ($M\ge 1$, $\eps>0$, $Y>1$, $X\in\R$, prime support of $Q_S$ dividing $2M$, $Q_S'\mid M$, `PairGood`, plus the parenthetical $Q_S\mid\operatorname{lcm}(2^{\pg+2},M)$ matching `hof_box`/`hof_odd`) and every conclusion (`ZeroBox (height M eps Y i_d) χ`, $N_\chi\le\mathcal H_{Q_S'}(i_d)\le\mathcal H_M(i_d)$, `RealBox H`, and `BoxH H Y eps` at height $\mathcal H_{Q_S'}(i_d)\ge N_\chi$) match verbatim.
4. **Part (c) vs `UpperTheory.Top.pairRows`, `PairRow`, `QDq`, `Boxq`, `dlogH`, `hof_abs_dlogH_le`, `hof_log_le_rpow`, `BoxW`:**
   - Quantifiers, explicit threshold $x_0=\exp(C_0'\max(2,41000\,C_0'/\eps^2))$ (`PairRows.lean:339`; $C_0'\ge 1$ is equivalent to arbitrary `C0 : ℝ` under $1\le J\le C_0'$), parenthetical $C_0'=J+o+8\cond$ (verified against `supplyOfAdmOf.lean:35`), all 11 conjuncts of `PairRow` in `(c1)`, all 3 characters and bounds of `QDq` + `hof_abs_dlogH_le` in `(c2)`, all 6 characters and box heights of `Boxq` in `(c3)`, the `Moreover` clause (`hof_log_le_rpow`), and the Remark after the proof explaining `Host.qd_big` (`4tr+1 < q, d`, condition `(H2)` of `res:P2.S5.R05`) all match Lean faithfully.
   - **Minor finding 1 (domain alignment in `(c2)`, line 184):** `(c2)` wrote `agreeing with $(\frac{-q}v)$, $(\frac{-d}v)$, $(\frac{-q}v)(\frac{-d}v)$ at all $v$ prime to $8qd$` without `$v\ge1$`. Because the Setting (line 160) defines the Kronecker symbol $(\frac Dv)$ only for integers $v=2^\alpha v'\ge1$ and Lean's `GlobalTheoryTheory.Induces` quantifies over `a : ℕ` (with `a.Coprime (8 * q * d)`, hence $a\ge1$), omitting `$v\ge1$` left negative $v$ outside the Setting's definition (the exact same domain omission that `review2` fixed in line 160 for $\chi_8$). **Repaired in place:** tightened to `at all $v\ge1$ prime to $8qd$`.
   - **Minor finding 2 (grammatical typo in Setting, line 160):** `elements $\iota_d\in G$` used plural for the single named element $\iota_d$. **Repaired in place:** changed to `element $\iota_d\in G$`.

---

## PROOF REVIEW

The full proof of `res:P2.S3.R10` (`P2_S3_b.tex:194-227`) was verified line-by-line against `BoundedTw.lean:5-57`, `RealBox.lean:6-113`, `PairRows.lean:9-388`, `hostOfFieldOf.lean:17-57,126-158`, and all cross-referenced earlier results (`res:P1.S2.R02`, `res:P1.S5.R09`, `res:P2.S1.R01`, `res:P2.S1.R11`, `res:P2.S3.R01`, `res:P2.S3.R02`, `res:P2.S3.R08`, `res:P2.S3.R08a`, `res:P2.S3.R10.L1`, `res:P2.S5.R05`).

- **Proof of (a) (line 195):** Completely sound; follows `boundedTw_key` + `boundedTw` faithfully (characterization of $X^\pm$, contradiction from $(i_q,i_d)=(0,0)$ via `R08`(b), coprimality lift from $2\cond qd$ to $N_H$ via (D), application of (G3) at $y=x$ with $x^{1/2+\eps/2}\le x^{1/2+\eps}$ for $x>1, \eps>0$).
- **Proof of (b) (lines 197–201):** Completely sound; follows `realBox_level`, `realBox_main`, `realBox`, `hof_odd`, `hof_box` (decomposition via `res:P2.S3.R10.L1`(b), transparent remark explaining why the prime-support hypothesis is unused under L1(b)'s stronger all-$v$ identity, conductor bound $N_\chi = N_\rho q^{i_q} d^{i_d} \le 8 Q_S' e^z e^{i_d z'} = \mathcal H_{Q_S'}(i_d) \le \mathcal H_M(i_d)$, restriction to real $\beta$ and to height $\mathcal H_{Q_S'}(i_d)$, and the $\operatorname{lcm}(2^{\pg+2},M)$ divisibility check).
- **Proof of (c) (lines 203–222):** All algebraic and analytic estimates verified:
  - *The named characters* (line 203): four applications of `R08`(a) give primitivity and exact moduli $qd, 8q, 8d, 8qd$, and `R08`(b) gives uniqueness. **Minor proof refinement applied in place:** aligned the domain wording with line 160 and `(c2)` (`at odd $v$` $\to$ `at odd $v\ge1$`, `at all $v$ prime to $8qd$` $\to$ `at all integers $v\ge1$ prime to $8qd$`).
  - *(c1)* (lines 205–216): Kronecker symbol values from `R02`(a)(i)-(ii) plus $-d\equiv 1\ (8) \implies (\frac{-d}2)=1$; $\lambda_Y=\log Y\ge\max(2,41000\,C_0'/\eps^2)$; $z=e^{\eps\lambda_Y/5}\ge \eps^2\lambda_Y^2/50 \ge 820\,C_0'\lambda_Y$; $2+8\eps<9/4$ ($\eps<1/52$); $\log Q_S \le 2C_0' + \frac94 C_0'\lambda_Y$; and $2C_0' + \frac94 C_0'\lambda_Y \le \frac{13}{4}C_0'\lambda_Y \le 2460\,C_0'\lambda_Y \le z(\lambda_Y^2-1)$ giving $\log(Q_S q d)\le 2z\log^2 Y$.
  - *(c2)* (line 218): verified with $\xi=1_M$ in (G3) at $y=x$ and $\abs{\re w}\le\abs w$.
  - *(c3)* (line 220): verified all 6 characters at all integers $v$ (with the $0^0=1$ convention of line 5), modulus bound $N_\rho q^{i_q} d^{i_d} \le 8 e^z e^{i_d z'} = \mathcal H_1(i_d)$, and (G4) shrunk from $\mathcal H_M(i_d)$ to $\mathcal H_1(i_d)$ via $M\ge 1$.
  - *Moreover* (line 222) and *Remark* (lines 225–227): verified against `hof_log_le_rpow` and `Host.qd_big` / `(H2)` of `res:P2.S5.R05`.

---

## CHANGED OR ADDED RESULTS

res:P2.S3.R10
