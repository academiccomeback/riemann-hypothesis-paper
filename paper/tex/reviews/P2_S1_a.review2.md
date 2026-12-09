# Proof-level second read (Stage B): `P2_S1_a` (Part II, Section 1, units `P2.S1.R01`--`P2.S1.R08`)

## SUMMARY

All 8 numbered results (`res:P2.S1.R01` through `res:P2.S1.R08`) in `paper/tex/sections/P2_S1_a.tex`, together with the preliminary computations (structure of $H_\pg$, classical facts (ANT1)--(ANT11), raw-host axiom recall, quadratic Gauss sums), were independently audited against the Lean 4 source (`rhq.py` / `rhx.py`).

- **Results reviewed:** 8 (`res:P2.S1.R01`--`res:P2.S1.R08`).
- **Findings:** 0 blockers, 0 majors, 5 minors (all 5 minor proof-level precision polishes applied across 4 proofs: R02, R03, R06, R08).
- **Statements changed or added:** none (all 8 statements match their Lean roots verbatim, with explicit totality and edge-case conventions).
- **`\LeanRef` pointers:** 0 in `P2_S1_a.tex` (all 126 standalone declarations and all 25 `Formalism.HC.HostDer` structure fields listed in the 8 `\Lean{...}` lines were also verified in `decls` / source).
- **Disguised outlines / Ledger remarks:** none; every proof is completely written out on the page (citing (ANT1)--(ANT11) only for standard textbook algebraic number theory).
- **Build:** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P2_S1_a.tex" --name P2_S1_a_rev2` -> OK, 17 pages, 0 undefined control sequences, 0 multiply defined labels, 0 `"Missing character"` lines, 0 non-ASCII bytes, 0 overfull boxes > 10pt (max 5pt); 5 expected undefined references (all to `res:P1.S5.R09` in Part I).

## PROOF REVIEW

Every step, sign, exponent, quantifier order, edge case ($\pg=0,1$, $M=1$, $N=1,2$, $v=0$, $\ell=2,q,d$, $\mathfrak D=\cO_E$), and totality convention was checked across all 8 results against the Lean proofs. No mathematical error or missing essential step was found. Five minor proof-level precision issues were identified and repaired in place.

### Finding 1 — `res:P2.S1.R02` (iii) proof — `minor`
- **Issue:** The proof of (iii) introduces subscripts $A_\pg,h_\pg,\beta_\pg,\mathrm{cl}_\pg$ for the $\pg$-dependent objects, then writes $Z_\pg=\{\eta(v):\mathrm{cl}_\pg(v)=1\}$ without subscripting $\eta$. In Lean, `ord_eq_mul` and `step` explicitly index `D := AnyGrp.data Ξ e` (so `D.eta` depends on `e`).
- **Verbatim `rhq.py` evidence** (`Development/AutomorphicArithmetic/CharacterBoxes/OrdAny.lean:86-108`, `UpperTheory.Top.ordAny`):
```lean
[theorem] UpperTheory.Top.ordAny  (Development/AutomorphicArithmetic/CharacterBoxes/OrdAny.lean:86-108, dom=5)
    86| theorem UpperTheory.Top.ordAny :
    87|     ∀ (M : ℕ) [NeZero M] (Ξ : Subgroup (DirichletCharacter ℂ M)), ∃ c e0 : ℕ, 1 ≤ c ∧ c ≤ Nat.card Ξ ∧
    88|       ∀ e ≥ e0, (AnyGrp.frame Ξ e).ord = c * 2 ^ e := by
...
    93|   let n : ℕ → ℕ := fun e => Nat.card ((AnyGrp.data Ξ e).cl.ker.map (AnyGrp.data Ξ e).ξ)
    94|   have hanti : Antitone n :=
    95|     antitone_nat_of_succ_le (fun e => Subgroup.card_le_of_le (fun b hb => step Ξ e b hb))
```
- **Fix applied:** Changed `Write $A_\pg,h_\pg,\beta_\pg,\mathrm{cl}_\pg$` and `$Z_\pg=\{\eta(v):\mathrm{cl}_\pg(v)=1\}$` to `Write $A_\pg,h_\pg,\beta_\pg,\mathrm{cl}_\pg,\eta_\pg$` and `$Z_\pg=\{\eta_\pg(v):\mathrm{cl}_\pg(v)=1\}$`.

### Finding 2 — `res:P2.S1.R03` proof (Preliminaries / (a3)--(a6)) — `minor`
- **Issue:** In `res:P2.S1.R02` (v) and `res:P2.S1.R03` (a5), the trivial value of $\eta\colon(\Z/Q_S\Z)^\times\to H_\pg\times B$ is written $1$ (multiplicative identity of $H_\pg\times B$), while in the proof of `res:P2.S1.R03` (Preliminaries and (a3)--(a6)) it is written $0$ (additive identity of $A=\operatorname{im}\eta$). Lean keeps the two distinct via `D.eta` (multiplicative into `HGrp D.e × D.B`) and `D.toA` (into `D.frame.MA := Multiplicative D.frame.A`), bridged by `D.toA_eq_one_iff`.
- **Verbatim `rhq.py` evidence** (`Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/InertiaGaloisSymmetry/AnyFrame.lean:278-282, 411-413`):
```lean
   278| theorem art_eq_one (u : (ZMod (D.m * q * d))ˣ) (h1 : (D.art hH u).1.1 = 1) (h2 : (D.art hH u).1.2 = 1)
   279|     (h3 : D.eta (ZMod.unitsMap (D.m_dvd q d) u) = 1) : D.art hH u = 1 := by
   280|   refine Prod.ext (Prod.ext h1 h2) ?_
   281|   rw [art_snd, h1, map_one, mul_one]
   282|   exact (D.toA_eq_one_iff _).mpr h3
```
- **Fix applied:** Added the explicit clarification in Preliminaries of `res:P2.S1.R03`: "The identity element of $A=\operatorname{im}\eta$ is written $0$ in $A$ and $1$ in $H_\pg\times B$".

### Finding 3 — `res:P2.S1.R06` (viii) proof — `minor`
- **Issue:** Statement (viii) asserts: "For every nonzero prime $\mathfrak P$ of $\cO_E$, $c_E\notin I(\mathfrak P)$; that is, $E/\Ep$ is unramified at all finite primes." The proof established $c_E\notin I(\mathfrak P)$ (matching `Formalism.HC.Der.unramEF`) and stopped without stating the one-line deduction that the inertia group in $\Gal(E/\Ep)=\{1,c_E\}$ is trivial and hence the ramification index is $1$.
- **Verbatim `rhq.py` evidence** (`Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/InertiaGaloisSymmetry/CycGrp.lean:604-623`):
```lean
[theorem] Formalism.HC.Der.unramEF  (Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/InertiaGaloisSymmetry/CycGrp.lean:604-623, outside-cone)
   604| theorem unramEF : ∀ (P : Ideal (𝓞 H.E)), P.IsPrime → P ≠ ⊥ → ¬ ∀ x : 𝓞 H.E, H.conj • x - x ∈ P := by
   605|   intro P hP hP0 h
   606|   obtain ⟨p, hp, hpl⟩ := exists_prime_liesOver P hP0
   607|   haveI : Fact p.Prime := ⟨hp⟩
   608|   have h2 : H.gal H.conj = φ.cc := MulEquiv.apply_symm_apply _ _
   609|   have hcs : H.conj H.sqd = -H.sqd := by
   610|     rw [H.gal_sqd H.conj, h2]
   611|     simp [Frame.cc, c0]
   612|   by_cases hpd : p = H.d
   613|   · haveI : P.LiesOver (span {(H.d : ℤ)}) := by rw [← hpd]; exact hpl
   614|     have h3 := (inertia_d H P H.conj).mp h
   615|     rw [h2] at h3
   616|     rcases h3 with h3 | h3
   617|     · exact cc_ne_one h3
   618|     · have h4 := congrArg (fun g : φ.GG => ((g.1.1 : ℤˣ) : ℤ)) h3
   619|       simp [Frame.cc, Frame.iod, c0] at h4
   620|   · haveI := hpl
   621|     have hd4 : H.d % 4 = 3 := by have := H.hyp.2.2.2.1; omega
   622|     exact Formalism.FrobeniusOrbits.Inertia.sqrt_fixed H.hyp.2.1 hd4 hp hpd P H.conj H.sqd_sq hcs h
```
- **Fix applied:** Appended one sentence to the proof of `res:P2.S1.R06` (viii): "Since $\Gal(E/\Ep)=\{1,c_E\}$ (\cref{res:P2.S1.R05}~(d)), the inertia group $I(\mathfrak P)\cap\{1,c_E\}$ of $\mathfrak P$ in $\Gal(E/\Ep)$ is trivial, so its ramification index over $\Ep$ is $1$ by (ANT7); thus $E/\Ep$ is unramified at all finite primes."

### Finding 4 — `res:P2.S1.R08` (iii) proof — `minor`
- **Issue:** Two small precision flaws in the proof of (iii): (a) it applied the formula for a nonzero fractional ideal to $\mathfrak a=\bar{\mathfrak b}^{-1}$ without first noting that $\mathfrak b$ and $\bar{\mathfrak b}$ are nonzero (which follows immediately from $\mathfrak D=\mathfrak b\bar{\mathfrak b}\ne0$, just as Lean checks `hD0` and `hB : B ≠ ⊥`); (b) it wrote "As $c_E$ is a ring automorphism of $\cO_E$, $\bar{\mathfrak b}^{-1}=\{\overline{\gamma'}:\gamma'\in\mathfrak b^{-1}\}$", whereas $\gamma'\in\mathfrak b^{-1}\subseteq E$ need not lie in $\cO_E$, so one uses that $c_E$ is a field automorphism of $E$ satisfying $c_E(\cO_E)=\cO_E$ (matching Lean's `kc_mem_inv_smul`).
- **Verbatim `rhq.py` evidence** (`Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/InertiaGaloisSymmetry/KcDiffSmulMem.lean:155-163, 188-200`):
```lean
[theorem] Formalism.HC.Der.kc_mem_inv_smul  (Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/InertiaGaloisSymmetry/KcDiffSmulMem.lean:155-187, outside-cone)
   155| theorem kc_mem_inv_smul (σ : H.E ≃ₐ[ℚ] H.E) (B : Ideal (𝓞 H.E))
   156|     (hB : B ≠ ⊥) (y : H.E) :
   157|     σ y ∈ ((σ • B : Ideal (𝓞 H.E)) :
   158|         FractionalIdeal (𝓞 H.E)⁰ H.E)⁻¹ ↔
   159|       y ∈ ((B : FractionalIdeal (𝓞 H.E)⁰ H.E))⁻¹ := by
...
[theorem] Formalism.HC.Der.unimodular  (Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/InertiaGaloisSymmetry/KcDiffSmulMem.lean:188-225, outside-cone)
   188| theorem unimodular : ∀ 𝔟 : Ideal (𝓞 H.E), differentIdeal (𝓞 H.K) (𝓞 H.E) = 𝔟 * (H.conj • 𝔟) → ∀ x : H.E,
   189|     x ∈ ((𝔟 : FractionalIdeal (nonZeroDivisors (𝓞 H.E)) H.E)⁻¹) ↔
   190|       ∀ y ∈ ((𝔟 : FractionalIdeal (nonZeroDivisors (𝓞 H.E)) H.E)⁻¹),
   191|         Algebra.trace H.K H.E (x * H.conj y) ∈ (algebraMap (𝓞 H.K) H.K).range := by
   192|   intro B hdiff x
   193|   have hD0 := differentIdeal_ne_bot (A := 𝓞 H.K) (B := 𝓞 H.E)
   194|   have hB : B ≠ ⊥ := by
   195|     rintro rfl
   196|     rw [← Ideal.zero_eq_bot, zero_mul] at hdiff
   197|     exact hD0 hdiff
```
- **Fix applied:** Explicitly noted that $\mathfrak b$ and $\bar{\mathfrak b}$ are nonzero because $\mathfrak D=\mathfrak b\bar{\mathfrak b}$ is nonzero (having an inverse by (ANT10)), and replaced "As $c_E$ is a ring automorphism of $\cO_E$" by "As $c_E$ is a field automorphism of $E$ with $c_E(\cO_E)=\cO_E$, we have $\gamma''\bar{\mathfrak b}\subseteq\cO_E$ if and only if $\overline{\gamma''}\mathfrak b\subseteq\cO_E$, so $\bar{\mathfrak b}^{-1}=\{\overline{\gamma'}:\gamma'\in\mathfrak b^{-1}\}$".

### Finding 5 — `res:P2.S1.R08` (iv) proof — `minor`
- **Issue:** From the reality of $\det(\phi_l(\omega_{l'}))$, the proof immediately concluded "this determinant is real, and $\operatorname{disc}E>0$." Reality of the determinant alone yields $\operatorname{disc}E=\det(\phi_l(\omega_{l'}))^2\ge0$ (strict positivity additionally uses $\operatorname{disc}E\ne0$), and $\operatorname{disc}E\ge0$ together with $\abs{\operatorname{disc}E}=(\operatorname{disc}\Ep)^2$ already yields $\operatorname{disc}E=(\operatorname{disc}\Ep)^2$. (Lean uses `sign_discr` with `nrComplexPlaces H.E = 2 * φ.ord`.)
- **Verbatim `rhq.py` evidence** (`Formalism/SharpRestriction/RamificationFrobenius/TotientGaloisClasses/InertiaGaloisSymmetry/KcDiff.lean:204-212`):
```lean
   204|   have h := natAbs_discr_eq_absNorm_differentIdeal_mul_natAbs_discr_pow H.F (𝓞 H.F) H.E (𝓞 H.E)
   205|   rw [hdiff, Ideal.absNorm_top, one_mul, Algebra.IsQuadraticExtension.finrank_eq_two] at h
   206|   have hsign : (discr H.E).sign = 1 := by
   207|     rw [sign_discr]
   208|     have h1 := IsTotallyComplex.finrank H.E
   209|     rw [C.finrank_E] at h1
   210|     have h3 : NumberField.InfinitePlace.nrComplexPlaces H.E = 2 * φ.ord := by omega
   211|     rw [h3, pow_mul, neg_one_sq, one_pow]
   212|   rw [← Int.sign_mul_natAbs (discr H.E), hsign, one_mul, h, Nat.cast_pow, Int.natAbs_sq]
```
- **Fix applied:** Replaced "this determinant is real, and $\operatorname{disc}E>0$. Hence $\operatorname{disc}E=(\operatorname{disc}\Ep)^2$." with "so this determinant is real and $\operatorname{disc}E=\det(\phi_l(\omega_{l'}))^2\ge0$. Together with $\abs{\operatorname{disc}E}=(\operatorname{disc}\Ep)^2$, this gives $\operatorname{disc}E=(\operatorname{disc}\Ep)^2$."

### Verification summary for results with no findings
- `res:P2.S1.R01` (Frames) and raw-host recall: exact match with `Formalism.HC.Frame`, `HGrp`, `HostRaw`, and `res:P1.S5.R09`; preliminary proof that $H_\pg\cong\langle5\rangle$ has order $2^\pg$ holds for all $\pg\ge0$.
- `res:P2.S1.R04` (Local data in cyclotomic fields and subfields): exact match with `RootEqOfSubMem.lean`, `CycLift.lean`, and `Decomp.lean`; verified for all edge cases including $N=1,2$ and $v=0$.
- `res:P2.S1.R05` ($E$ is CM; complex conjugation; CM type): exact match with `CycBasic.lean` and `CycAll.lean`.
- `res:P2.S1.R07` (Splitting in $K$ and from $\Ep$ to $E$): exact match with `KcBase.lean`, `NcardEqTwoIff.lean`, and `SplitK.clause` (using classical (ANT9) for (i)).

## LEANREF POINTER AUDIT

- **`\LeanRef{...}` pointers checked:** 0 (there are no `\LeanRef` calls in `paper/tex/sections/P2_S1_a.tex`; every proof step is written out explicitly or cites an earlier result or (ANT1)--(ANT11)).
- **Invalid or misleading `\LeanRef` pointers found/fixed:** 0.
- **Supplementary `\Lean{...}` line audit:** All 126 standalone Lean declarations across the 8 `\Lean{...}` lines resolve in `decls` (verified by script via `rhq.py sql`), and all 25 parenthesised field names of `Formalism.HC.HostDer` match `Formalism.HC.HostDer` verbatim (`ConjEMemHostFIff.lean:87-171`).

## CHANGED OR ADDED RESULTS

none

## LEDGER REMARKS

none

## REQUESTS TO OTHER FILES

none
