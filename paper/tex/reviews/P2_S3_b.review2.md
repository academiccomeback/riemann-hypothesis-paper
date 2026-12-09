# Stage B Proof-Level Second Read: `P2_S3_b`

## SUMMARY

- **File reviewed:** `E:/Riemann Hypothesis/paper/tex/sections/P2_S3_b.tex` (7 numbered results: `res:P2.S3.R08`, `res:P2.S3.R08a`, `res:P2.S3.R09`, `res:P2.S3.R10.L1`, `res:P2.S3.R10`, `res:P2.S3.R11.L1`, `res:P2.S3.R11`).
- **Outcome:** All 7 proofs and Lean root cones audited in full (`rhq.py` / `rhx.py`). Found **0 blockers**, **2 majors**, **5 minors**, and **0 disguised outlines** (no Ledger remarks needed). All 7 findings were repaired in place in `P2_S3_b.tex`, including one factual correction in the Setting of `res:P2.S3.R10` (recorded under `CHANGED OR ADDED RESULTS`).
- **Build verification:** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P2_S3_b.tex" --name P2_S3_b_rev2` passed cleanly: **14 pages**, **0 undefined control sequences**, **0 multiply defined labels**, **0 `Missing character` lines**, **0 non-ASCII characters**, **0 overfull boxes > 10pt** (max 9pt), and 50 undefined references (16 unique labels, all verified in `label_index.tsv` to reside in other sections).

## PROOF REVIEW

### 1. `res:P2.S3.R08a` (Comment (1)) — **major**
- **Issue:** Comment (1) directly after `res:P2.S3.R08a` claimed that for both (G3) ($\xi$ mod $M$) and (G4) ($\rho$ real primitive with $N_\rho \mid 8M$), one can define a Dirichlet character $\omega$ modulo $2Mqd$ with $\omega(v) = \xi(v)(\frac vq)^{i_q}(\frac vd)^{i_d}$ (resp. $\rho(v)(\frac vq)^{i_q}(\frac vd)^{i_d}$) for $v$ prime to $2Mqd$, and prove non-principality when $i_d=1$ by choosing $v\equiv 1\pmod{2Mq}$ that is a quadratic non-residue modulo $d$ to obtain $\chi(v)=-1$. Both claims fail for (G4) when $N_\rho \mid 8M$ does not divide $2M$: for example, with $M=1$, $\rho=\chi_8$ (modulus $8 \mid 8\cdot 1$), $q=3$, $d=7$, $i_q=0$, $i_d=1$, the function $\chi_8(v)(\frac v7)$ is not periodic modulo $2Mqd = 42$ (since $1+42=43\equiv 3\pmod 8$ gives $\chi_8(43)=-1\ne 1=\chi_8(1)$), and $v=19$ satisfies $v\equiv 1\pmod{2Mq}=1\pmod 6$ and $(\frac{19}7)=-1$, yet $\chi_8(19)(\frac{19}7)=(-1)(-1)=+1\ne -1$.
- **Verbatim `rhq.py` evidence (`UpperTheory.Top.PairGood`):**
```lean
[structure] UpperTheory.Top.PairGood  (Development/AutomorphicArithmetic/CharacterBoxes/PairGood.lean:18-27, dom=1)
    18| structure PairGood (M : ℕ) (eps Y X : ℝ) (q d : ℕ) : Prop where
    19|   pair : WinPair eps Y q d
    20|   coprime : Nat.Coprime M (q * d)
    21|   bounds : ∀ (ξ : DirichletCharacter ℂ M) (i j : Fin 2), (i ≠ 0 ∨ j ≠ 0) →
    22|     ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N), An.Induces χ (tw (fun a => ξ (a : ZMod M)) q d i j) (2 * M * q * d) →
    23|       ∀ y : ℝ, Y ≤ y → y ≤ X → ‖An.gChi χ y‖ ≤ y ^ ((1 : ℝ) / 2 + eps / 2) ∧ ‖An.logDerivativeAtOne χ‖ ≤ 4 * Real.log y
    24|   boxes : ∀ ρ : PChar, ρ.IsReal → ρ.N ∣ 8 * M → ∀ i j : Fin 2, (i ≠ 0 ∨ j ≠ 0) →
    25|     ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N), An.Induces χ (tw ρ.val q d i j) (2 * M * q * d) →
    26|       ZeroBox (height M eps Y j) χ
```
- **Fix applied:** Rewrote Comment (1) to define $\omega$ modulo $8Mqd$ (valid since both $M$ and $N_\rho$ divide $8M$, and an integer is prime to $8Mqd$ iff it is prime to $2Mqd$), and in the CRT non-principality argument to choose an integer $v\ge 0$ with $v\equiv 1\ (8Mq)$ (possible since $d\nmid 8Mq$ by (G1), (G2)) that is a quadratic non-residue modulo $d$, giving $\xi(v)=1$ (resp. $\rho(v)=1$), $(\frac vq)=1$, $(\frac vd)=-1$, hence $\chi(v)=-1$ (and symmetrically with $q,d$ exchanged when $i_d=0, i_q=1$).

### 2. `res:P2.S3.R10` (Setting) — **major**
- **Issue:** The Setting inside Proposition `res:P2.S3.R10` stated: "Let $\chi_8$ be the real primitive character modulo $8$ ($\chi_8(v)=(\frac2v)$ for odd $v$)." There are two distinct real primitive characters modulo $8$: the even character $\chi_8(v)=(\frac2v)$ ($\chi_8(-1)=1$) and the odd character $\chi_{-8}(v)=(\frac{-2}v)$ ($\chi_{-8}(-1)=-1$). Calling $\chi_8$ "the real primitive character modulo $8$" is mathematically false; moreover the Jacobi symbol $(\frac2v)$ is defined in the section conventions only for odd integers $v\ge 1$.
- **Verbatim `rhq.py` evidence (`real_character_mod_eight` and `GlobalTheoryTheory.chi8`):**
```lean
[def] Formalism.MainNotions.GlobalTheoryTheory.chi8  (Formalism/SharpRestriction/GlobalSchurBounds/GeneralLinearActions/FiltrationCocycleLiftCriterion.lean:60-61, dom=1)
    60| def chi8 : ℕ → ℂ := kron 2
```
```lean
[theorem] real_character_mod_eight  (Development/AutomorphicArithmetic/CharacterBoxes/PairRows.lean:140-169, dom=1)
   140| private theorem real_character_mod_eight : ∃ ρ : Formalism.HC.PChar, ρ.IsReal ∧ ρ.N ∣ 8 ∧
   141|     ∀ a : ℕ, a % 2 = 1 → GlobalTheoryTheory.chi8 a = ρ.val a := by
   142|   obtain ⟨χ, hχ⟩ : ∃ χ : DirichletCharacter ℂ 8, ∀ a : ZMod 8, χ a = ((ZMod.χ₈ a : ℤ) : ℂ) :=
   143|     ⟨ZMod.χ₈.ringHomComp (Int.castRingHom ℂ), fun a => by simp⟩
...
   165|   · show GlobalTheoryTheory.kron 2 a = χ (a : ZMod 8)
   166|     rw [hχ]
   167|     simp only [GlobalTheoryTheory.kron]
   168|     rw [boxes_kron_odd _ _ ha, jacobiSym.at_two (Nat.odd_iff.mpr ha)]
```
- **Fix applied:** Changed to "Let $\chi_8$ be the even real primitive character modulo $8$ ($\chi_8(v)=(\frac2v)$ for odd $v\ge1$)" (matching Mathlib's `ZMod.χ₈` and `GlobalTheoryTheory.chi8`).

### 3. `res:P2.S3.R08` (b) (proof) — **minor**
- **Issue:** Part (b) assumes $\chi_1(v)=\chi_2(v)$ for every integer $v\ge 0$ prime to $M$, matching Lean's `n : ℕ`. The proof stated "$\chi_2(v)=\chi_1(v)$ for $v$ prime to $N_3$ (such $v$ are prime to $M$)" without noting that agreement for $v\ge 0$ prime to $N_3$ extends to negative integers prime to $N_3$ by $N_3$-periodicity.
- **Verbatim `rhq.py` evidence (`QH.ind_unique`):**
```lean
[theorem] QH.ind_unique  (Development/AutomorphicArithmetic/MeanSquareBounds/IndUnique.lean:7-52, dom=1)
     7| theorem ind_unique :
     8|     ∀ (N N' M : ℕ) [NeZero N] [NeZero N'] (ψ : DirichletCharacter ℂ N) (ψ' : DirichletCharacter ℂ N'), M ≠ 0 →
     9|       ψ.IsPrimitive → ψ'.IsPrimitive → (∀ n : ℕ, n.Coprime M → ψ (n : ZMod N) = ψ' (n : ZMod N')) →
    10|       (⟨N, ψ⟩ : Σ n : ℕ, DirichletCharacter ℂ n) = ⟨N', ψ'⟩
```
- **Fix applied:** Clarified "for $v\ge0$ prime to $N_3$ (such $v$ are prime to $M$), hence for all $v\in\Z$ prime to $N_3$ by $N_3$-periodicity".

### 4. `res:P2.S3.R10.L1` (b) and `res:P2.S3.R10` (c3) (opening Conventions) — **minor**
- **Issue:** The pointwise identity $\chi(v)=\rho(v)(\frac vq)^{i_q}(\frac vd)^{i_d}$ for all integers $v\ge 0$ relies on the convention $0^0=1$ whenever $i_q=0, q\mid v$ or $i_d=0, d\mid v$ (as Lean uses `pow_zero` in `realSplit_step`). While line 160 explicitly recorded $(\frac D2)^0=1$ for the Kronecker symbol, the general convention $0^0=1$ was unstated.
- **Verbatim `rhq.py` evidence (`UpperTheory.Top.realSplit`):**
```lean
[theorem] UpperTheory.Top.realSplit  (Development/AutomorphicArithmetic/CharacterBoxes/RealSplit.lean:150-161, dom=10)
   150| theorem UpperTheory.Top.realSplit :
   151|     ∀ (χ : PChar) (S q d : ℕ), χ.IsReal → 0 < S → q.Prime → d.Prime → q ≠ 2 → d ≠ 2 → q ≠ d → Nat.Coprime S (q * d) → χ.N ∣ S * q * d →
   152|       ∃ (ρ : PChar) (i j : Fin 2), ρ.IsReal ∧ ρ.N ∣ 8 * ordCompl[2] S ∧ χ.N = ρ.N * q ^ (i : ℕ) * d ^ (j : ℕ) ∧
   153|         ∀ a : ℕ, a.Coprime χ.N → χ.val a = tw ρ.val q d i j a
```
- **Fix applied:** Added `(with the convention $0^0=1$ throughout)` to the opening Conventions paragraph (outside all numbered statements).

### 5. `res:P2.S3.R09` (Step 3) — **minor**
- **Issue:** Step 3 wrote $P(e^z;8,3)$ with a semicolon, whereas `res:P2.S2.R16` and `res:P2.S3.R02`~(d) define and write $P(e^z,8,3)$ with a comma.
- **Verbatim `rhq.py` evidence (`QH.pairEx`):**
```lean
[theorem] QH.pairEx  (Development/AutomorphicArithmetic/MeanSquareBounds/pairEx.lean:112-170, dom=778)
   112| theorem pairEx :
   113|     UpperTheory.Top.PairEx
```
- **Fix applied:** Changed $P(e^z;8,3)$ to $P(e^z,8,3)$.

### 6. `res:P2.S3.R11.L1` (proof) — **minor**
- **Issue:** In justifying differentiation under the integral sign for $h(s)=1-s\int_1^\infty\{w\}w^{-s-1}dw$ on $[1,\infty)$, the parenthetical noted that the $s$-derivative of $\{w\}w^{-s-1}$ is bounded by $w^{-2}\log w$ for $s\ge 1$, without stating that $w^{-2}\log w$ is integrable on $[1,\infty)$.
- **Verbatim `rhq.py` evidence (`QH.g_integral`):**
```lean
[theorem] QH.g_integral  (Development/AutomorphicArithmetic/MeanSquareBounds/GIntegral.lean:229-234, dom=12)
   229| theorem g_integral :
   230|     ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N), χ.IsPrimitive → ∀ y : ℝ, 1 ≤ y →
   231|       G0 χ y = -(y : ℂ) * ∫ u in Set.Ioi y, PI.psi0 χ u / (u : ℂ) ^ 2
```
- **Fix applied:** Added `, which is integrable on $[1,\infty)$` inside the parenthetical.

### 7. `res:P2.S3.R11` (proof) — **minor**
- **Issue:** The proof of `res:P2.S3.R11` retained a vestigial verification of $\int_e^\infty\abs{\psi_0(w,\chi)}w^{-2}dw<\infty$ ending with `; so \cref{res:P2.S3.R11.L1} applies`, left over from when `res:P2.S3.R11.L1` carried an integrability hypothesis. Since `res:P2.S3.R11.L1` is now unconditional (matching `QH.g_integral`), this sentence was misleading.
- **Verbatim `rhq.py` evidence (`QH.thinH` / `UpperTheory.Top.ThinH`):**
```lean
[def] UpperTheory.Top.ThinH  (Development/AutomorphicArithmetic/CharacterBoxes/PairGood.lean:36-40, dom=1)
    36| def ThinH : Prop
```
- **Fix applied:** Replaced that paragraph with the clean definition `Put $F_\lambda(v)=(v+\lambda)^2\exp\big(-c_Rv/(\lambda+\sqrt v)\big)$ for $v\ge1$.` (integrability on $[V,\infty)$ is also shown directly in the next paragraph via $K_R<\infty$).

### Verification of remaining proofs (no errors found)
- **`res:P2.S3.R08` (`QH.stage`, `QH.twist_prim`, `QH.ind_unique`):** All inequalities, constants ($C=403$, $U_0=\max(4,(2C_b/\eta)^{40/21})$, $21/40=9/10-3/8$, $\log Q\in[Y^{\eps/6},Y^{\eps/4}]$), edge cases ($R_\Xi=0$, $C_b=0$, $K=1$, $F=1$), and external citations (`P2.S2.R11`(b), `P2.S2.R16`, `P2.S3.R04`, `P2.S3.R05`(c), `P2.S3.R07`(e)) re-verified. `rhx.py deps QH.stage` confirms all large dependencies correspond to those earlier units.
- **`res:P2.S3.R09` (`QH.pairEx`, `QH.pair_exists`, `QH.pair_share`, `QH.stage1`, `QH.stage2`):** All threshold choices, admissibility checks at $\eps$ and $\eps'=6\eps/5$ ($4\log 2 < 2(3-2\log 2)$, $q>e^{z/2}\ge Y^{400A}$, $\log F_2 < \frac32 z \le z'/2$), Step 4 character identification, and application of `P2.S3.R07`(b) with parameter $3$ re-verified.
- **`res:P2.S3.R10.L1` (`QH.real_cond`, `QH.real_decomp`, `UpperTheory.Top.realSplit`):** Modular square constructions for $p^2\mid N$ and $16\mid N$, CRT splitting, cyclic unit-group argument, surjectivity of $(\Z/8S')^\times\to(\Z/N_\rho)^\times$, and uniqueness via `R08`(a)-(b) re-verified.
- **`res:P2.S3.R10` (`UpperTheory.Top.boundedTw`, `realBox`, `pairRows`, `hof_box`, `hof_abs_dlogH_le`):** All three parts (a), (b), (c1)-(c3) and the "Moreover" clause re-verified, including every constant in (c1) ($41000/50=820$, $2+8\eps<9/4$, $2C_0'+\frac94 C_0'\lambda_Y \le \frac{13}4 C_0'\lambda_Y \le 2460 C_0'\lambda_Y \le z(\lambda_Y^2-1)$) and the Remark on `(H2)` of `P2.S5.R05`.
- **`res:P2.S3.R11.L1` (`QH.g_integral`):** Both integrability via `P2.S2.R14` ($8\cdot 5!\,(2/c)^6$) and the tail-integral identity for $\chi\ne 1$ and $\chi=1$ (partial summation, $h(1)=\gamma$, $-\zeta'/\zeta(s)-1/(s-1)=-(h+(s-1)h')/(1+(s-1)h)\to -\gamma$, $\int_1^\infty\psi_0(w,1)w^{-2}dw=-1-\gamma$) re-verified. Non-circular with `P2.S2.R14`.
- **`res:P2.S3.R11` (`QH.thinH`, `QH.thin`, `QH.int_thin`, `QH.small_zeros`):** Non-emptiness of characters mod $\le 8B$ ($B\ge 1$), Gamma evaluation of $K_R$, all five threshold conditions in \eqref{eq:P2S3b-x0}, and every exponent ($1/5+1/300=61/300$, $1-61/100=39/100$, $(39/100)/3=13/100$, $13/100-1/8=1/200$) re-verified.

## LEANREF POINTER AUDIT

- **`\LeanRef{...}` pointers checked:** **0** (there are 0 `\LeanRef{...}` pointers in `P2_S3_b.tex`; all proofs are written out directly).
- **Invalid/misleading `\LeanRef{...}` pointers found and fixed:** **0**.
- **Supplemental `\Lean{...}` root audit:** All **44** declarations appearing in the `\Lean{...}` lines of the 7 numbered results in `P2_S3_b.tex` were batch-checked via `rhq.py sig`; all **44 / 44** exist and match their respective units.

## CHANGED OR ADDED RESULTS

res:P2.S3.R10

## LEDGER REMARKS

none

## REQUESTS TO OTHER FILES

none
