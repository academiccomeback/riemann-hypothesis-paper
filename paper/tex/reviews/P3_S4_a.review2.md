# Review 2 (Stage B, Pass 3): `P3_S4_a.tex`

## SUMMARY

Independent proof-level and definition-level second audit of `E:/Riemann Hypothesis/paper/tex/sections/P3_S4_a.tex`, covering all 16 numbered results (`res:P3.S4.R01`, `R01a`, `R01b`, `R01c`, `R01d`, `R01e`, `R02`, `R03`, `R07`, `R07a`, `R04`, `R04a`, `R04b`, `R05`, `R06`, `R08`) and remark `res:P3.S4.R01e.ledger`.

- **Proof verification (`res:P3.S4.R08`)**: The sole proved theorem in this chunk (`GlobalTheory.EX.exists_std_large`) is completely sound at every step, matches Lean entry-by-entry (`stdConst`, `stdConst_cPre`, `stdConst_cMid`, `stdConst_cLast`, `FC.cPre`/`cOut`/`cMid`/`cLast`/`Fixed`/`Large`, `Std`, `Consts.Nonneg`), has no gaps or unstated hypotheses, and needed 0 repairs.
- **Definition and derived-claim verification (`R01`--`R06`, `R07`, `R07a`)**: Every formula, 0-to-1 index shift, ceiling/floor convention, quantifier, sign, exponent, parenthetical mathematical justification (e.g. `N_i` even, `r` odd giving `s = r + 6`, finiteness of `{L_1(p)}`, Kronecker symbol equals Legendre symbol for `d ≡ 3 (mod 4)`, `cls p = .ramD` iff `p = d`, non-emptiness and boundedness of `lpFeasible`), and external `\cref` sub-item pointer was verified directly against the Lean source (`rhq.py`).
- **Tally**: `0` blockers, `1` major (repaired in place in `res:P3.S4.R07a`), `2` minors (documented below, no statement rewrite needed), `0` proofs repaired, `0` Ledger remarks added.
- **Compilation (`P3_S4_a_rev2`)**: OK, `35` pages, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines, `0` overfull boxes > 10pt (max 3pt), `0` non-ASCII characters.

## PROOF REVIEW

### Finding 1 — `res:P3.S4.R07a` (e), `major` (statement bug in orbit even-position predicate)
- **Issue**: Line 302 defined "of even position" as:
  `An element $t\in A$ is \emph{of even position} if $\operatorname{bs}_{s_p}(t)+ih_p=t$ for some even $i<n_p$.`
  Without requiring $i\ge 0$ (i.e. $i\in\N$), whenever $n_p$ is odd (which occurs for every inert prime with odd Frobenius order, including all primes of type Cs defined in (a)), any $t = \operatorname{bs}_{s_p}(t) + j h_p$ with $0 \le j < n_p$ odd also satisfies $t = \operatorname{bs}_{s_p}(t) + (j - n_p) h_p$ with $i = j - n_p$ an even integer $< n_p$ (since $n_p h_p = 0$). Allowing negative $i$ makes every element of an odd-order orbit "of even position" and falsely zeroes out the "not of even position" sums in $g_U^{(j)}$ and $\operatorname{Pr}_j$ in part (h).
- **Verbatim `rhq.py` evidence**:
```text
[def] Formalism.MainNotions.G.IsV  (Formalism/SharpRestriction/GrowthBounds/IsResidueClassZero.lean:179-181, dom=1)
   179| def IsV (X : Inst D L) (p : ℕ) (t : HH D) : Prop :=
   180|   ∃ i : ℕ, i < nP D p ∧ Even i ∧ X.bs (stepP D p) t + i • hP D p = t
```
- **Fix applied**: Edited `E:/Riemann Hypothesis/paper/tex/sections/P3_S4_a.tex` line 302 to read:
  `An element $t\in A$ is \emph{of even position} if $\operatorname{bs}_{s_p}(t)+ih_p=t$ for some even integer $0\le i<n_p$.`

### Finding 2 — `res:P3.S4.R01e` (X9), `minor` (vacuous $n_{\mathsf V}=0$ packaging edge case)
- **Issue**: Line 173 states that a local gain datum at $p$ consists of a complete DVR $\mathsf O$ with fraction field $\mathsf K$ and an element $\mathsf w\in\mathsf O$ with $\mathsf w^2=p$, together with $n_{\mathsf V}\in\N$ and data for each $v<n_{\mathsf V}$. In Lean, `complete_O`, `frac_O`, and `w_sq` are fields of `HidaSetting`, which is quantified over `v : Fin nV` inside `Places.setting`. Hence in the degenerate case $n_{\mathsf V}=0$, Lean does not enforce completeness of $\mathsf O$, $\mathsf K = \operatorname{Frac}(\mathsf O)$, or $\mathsf w^2 = p$. Whenever $n_{\mathsf V}\ge 1$ (which holds for every point carrying a lattice instance `LatInst`, since `vOf : HH D → Fin nV` and `HH D = A` is non-empty), the printed definition and Lean coincide.
- **Verbatim `rhq.py` evidence**:
```text
[structure] Formalism.MainNotions.G.GAtP  (Formalism/SharpRestriction/GrowthBounds/DataG.lean:163-176)
   163| structure GAtP (p : ℕ) where
   164|   O : Type
   165|   Kf : Type
   166|   [ringO : CommRing O]
   167|   [domO : IsDomain O]
   168|   [dvrO : IsDiscreteValuationRing O]
   169|   [fieldK : Field Kf]
   170|   [algOK : Algebra O Kf]
   171|   P : Places p O Kf
   172|   comp : Type
   173|   [finComp : Fintype comp]
   174|   lev : comp → Level P
   175|   e : ℕ

Formalism/SharpRestriction/GrowthBounds/DataG.lean:48
    48|   setting : ∀ v, HidaSetting p (n' v) (W v) (Qq v) O Kf (ι v) (σ v) (j v) w

Formalism/SharpRestriction/GrowthBounds/UnramifiedQuadraticSetting.lean:20,28-29
    20|   frac_O : IsFractionRing O Kf
    28|   complete_O : IsAdicComplete (IsLocalRing.maximalIdeal O) O
    29|   w_sq : w ^ 2 = (p : O)
```
- **Fix applied**: None (minor vacuous edge case; `res:P3.S4.R01e` was not modified to avoid an unnecessary statement churn on an already Referee-2-audited definition).

### Finding 3 — `res:P3.S4.R01e` (X6)(v) and (X6)(vii), `minor` (local reuse of dummy letter $k$)
- **Issue**: Line 161 writes $I^{\rm hk}_{\iota,j,k,v}$ and $T^{(k)}_v$ for $1\le k\le r$ (where `(X6)(i)` and `res:P11.S4.R10.L1` (e) use $y$), and line 168 writes $\sum_{k=0}^{\mathsf b-1}$, locally reusing the rank letter $k$. In both places $k$ is explicitly bound and unambiguous in context.
- **Verbatim `rhq.py` evidence**:
```text
Formalism/SharpRestriction/LevelLetterCocycles/DataN.lean:1097-1102
  1097|   hkIdx : ∀ (_ : tw.Tw) (_ : ℕ), ℕ → PlE H → Type
  1098|   [finHk : ∀ i j k P, Fintype (hkIdx i j k P)]
  1099|   hkMove : ∀ i j k P, hkIdx i j k P → Pt i j → Pt i j
  1100|   hkU : ∀ i j (_ : Bool) k P, hkIdx i j k P → Pt i j → ℂ_[tw.l i]
  1101|   hk_ev : ∀ i j b k P, 1 ≤ k → k ≤ R.r → IsSplitPl H P → P ∉ tw.S0 i → ∀ (f : ex.Fm i j b) y,
  1102|     ev i j b (ex.hkF i j b k P f) y = ∑ c, hkU i j b k P c y * ev i j b f (hkMove i j k P c y)
```
- **Fix applied**: None (purely cosmetic local binder reuse; kept `res:P3.S4.R01e` unchanged).

### Proof verification record for `res:P3.S4.R08` (no findings)
- **Verbatim `rhq.py` evidence**:
```text
[theorem] GlobalTheory.EX.exists_std_large  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/ExistsStdLarge.lean:39-68, dom=6)
    39| theorem exists_std_large (K K0 : TransportedAlt) (CT2 C8 : ℝ) (h8 : 1 ≤ C8) :
    40|     ∃ C : FC, Std C ∧ C.CT2 = CT2 ∧ C.P.Cpde = C8 ∧ C.Large K C.P.CF ∧ C.Large K0 C.P.CF ∧ C.GK.Nonneg := by
    41|   obtain ⟨p, hp1, hpK, hpK0⟩ : ∃ p : ℝ, 1000 ≤ p ∧ K.pre ≤ p ∧ K0.pre ≤ p :=
    42|     ⟨max 1000 (max K.pre K0.pre), le_max_left _ _, (le_max_left _ _).trans (le_max_right _ _),
    43|       (le_max_right _ _).trans (le_max_right _ _)⟩
    44|   obtain ⟨m, hm1, hmK, hmK0⟩ : ∃ m : ℝ, 1 ≤ m ∧ K.mid (stdConst CT2 C8 p 0 0).cOut ≤ m ∧
    45|       K0.mid (stdConst CT2 C8 p 0 0).cOut ≤ m :=
    46|     ⟨max 1 (max _ _), le_max_left _ _, (le_max_left _ _).trans (le_max_right _ _),
    47|       (le_max_right _ _).trans (le_max_right _ _)⟩
    48|   obtain ⟨l, hl1, hlK, hlK0⟩ : ∃ l : ℝ, 1 ≤ l ∧
    49|       K.last ((stdConst CT2 C8 p m 0).cOut ++ (stdConst CT2 C8 p m 0).cMid m) ≤ l ∧
    50|       K0.last ((stdConst CT2 C8 p m 0).cOut ++ (stdConst CT2 C8 p m 0).cMid m) ≤ l :=
    51|     ⟨max 1 (max _ _), le_max_left _ _, (le_max_left _ _).trans (le_max_right _ _),
    52|       (le_max_right _ _).trans (le_max_right _ _)⟩
    53|   have hm0 : 0 ≤ m := by linarith
    54|   have hl0 : 0 ≤ l := by linarith
    55|   refine ⟨stdConst CT2 C8 p m l, ⟨?_, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl, h8, hp1, ?_, ?_⟩,
    56|     rfl, rfl, ⟨?_, trivial, ?_, ?_⟩, ⟨?_, trivial, ?_, ?_⟩, ?_⟩
```
Every constant in $C(p_0,\mu,\lambda)$ (9 top-level reals, `full`, 15 gain constants, 4 extra constants, 23 parameter constants, 7 block constants), all four tier lists (`cPre` of length 1, `cOut` of length 16 independent of $\mu,\lambda$, `cMid` of length 10 equal to $(\mu)^{10}$ independent of $\lambda$, `cLast` of length 32 equal to $(\lambda)^{32}$ using $(\lambda^{-1})^{-1}=\lambda$ for $\lambda\ge 1$), the sequential definitions of $p_0,\mu,\lambda$, and every clause of `Fixed`, `Std`, `Large`, and `Nonneg` match verbatim.

## LEANREF POINTER AUDIT

- `\LeanRef{...}` pointers checked: `0` (none occur in `P3_S4_a.tex`).
- Invalid or misleading `\LeanRef{...}` pointers found and fixed: `0`.
- Supplementary audit of `\Lean{...}` declaration lines: all `248` names (`246` unique) across the 16 results were checked via `rhq.py sig`; all `248` exist (`rc = 0`) and match the definitions/lemma they annotate.

## CHANGED OR ADDED RESULTS

res:P3.S4.R07a

## LEDGER REMARKS

none

## REQUESTS TO OTHER FILES

none
