# Review 2 (Stage B, Pass 3) of `P3_S1_c`

## SUMMARY

Chunk `P3_S1_c.tex` contains 3 numbered results (`res:P3.S1.R19a`, `res:P3.S1.R19b`, `res:P3.S1.R19c`), all of `\Origin{F}`, covering hermitian-lattice helper lemmas over number fields. Every `\Lean` root (9 declarations total) and every project helper declaration it invokes was read in full via `rhq.py sig`/`src`/`file` and `rhx.py deps`. All 9 roots have small dominated subtrees (`dom=1` or `dom=2`) whose only non-trivial project dependencies are `Formalism.E.hermDual` (`res:P3.S1.R19`~(b)) and `Formalism.E.covolumeEqSqrtDetGram` (`res:P3.S1.R19`~(c)); none of the printed proofs is a disguised outline, and no `Ledger` remark is needed.

All three statements match their Lean counterparts faithfully (`res:P3.S1.R19a` names the existential witnesses $L,W',\iota$ and notes injectivity of $\iota$; `res:P3.S1.R19b` states the proved generalisation and records the Lean specialisation after the proof; `res:P3.S1.R19c` matches verbatim), including the edge case $N=0$ and all domain/totality conventions. Every step of every proof was verified line by line against Lean and against the cited earlier results (`res:P3.S1.R01`, fact (G1), `res:P3.S1.R19`~(b),(c)) and Neukirch Ch.~I, (2.10).

- Results reviewed: **3** (`res:P3.S1.R19a`, `res:P3.S1.R19b`, `res:P3.S1.R19c`)
- `\LeanRef` pointers checked: **0** (none present in chunk; all 9 `\Lean` roots verified)
- Blockers: **0** | Majors: **0** | Minors: **4** (all fixed in place in proofs; 0 statement changes)
- Compile check (`P3_S1_c_rev2`): **OK**, `pages=5`, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines, `0` overfull boxes `>10pt` (`max 0pt`), `10` expected cross-chunk undefined references (5 to `res:P3.S1.R01`, 5 to `res:P3.S1.R19`).

## PROOF REVIEW

### Unit `res:P3.S1.R19a` (Unit vectors of a diagonal hermitian space have self-dual complements)

Lean root verification (verbatim `rhq.py` output):
```text
[theorem] GlobalTheory.UnitPerp.hasComplement_of_basis  (Development/AbelianVarietyTheory/Proofs/GlobalInterpolation/HasComplementOfBasis.lean:67-150, dom=1)
    67| theorem hasComplement_of_basis (W : HSpace E) {n : ℕ} (b : Module.Basis (Fin (n + 1)) E W.V)
    68|     (neg : Fin (n + 1) → Bool)
    69|     (hb : ∀ i j, W.hT (b i) (b j) = if i = j then sgn (neg i) else 0) (k : Fin (n + 1)) {p q : ℕ}
    70|     (hk : OfKind (stdSpace (E := E) star_isIntegral n (fun i => neg (k.succAbove i)) p q) n p q) :
    71|     HasComplement W (b k) n p q := by
```
```text
[def] GlobalTheory.IndefiniteRowSideFullHecke.UnitVectorOrthogonal.HasComplement  (Development/AbelianVarietyTheory/BlockTheory/GlobalSignature/UnitVectorOrthogonal.lean:26-32, dom=2)
    26| def HasComplement (W : HSpace E) (x : W.V) (M' P' Q' : ℕ) : Prop :=
    27|   ∃ L : Submodule (𝓞 E) W.V, IsSelfDualLat W L ∧ x ∈ L ∧
    28|     L = Submodule.span (𝓞 E) {x} ⊔ perpLat W L x ∧
    29|     ∃ (W' : HSpace E) (ι : W'.V →ₗ[E] W.V), OfKind W' M' P' Q' ∧
    30|       HSpace.IsIsomEmb W' W ι ∧ LinearMap.range ι = perp W x ∧
    31|       W'.L0.map (ι.restrictScalars (𝓞 E)) = perpLat W L x
```
```text
[def] GlobalTheory.IndefiniteRowSideFullHecke.UnitVectorOrthogonal.OfKind  (Development/AbelianVarietyTheory/BlockTheory/GlobalSignature/UnitVectorOrthogonal.lean:15-17, dom=1)
    15| def OfKind (W : HSpace E) (M P Q : ℕ) : Prop :=
    16|   W.rank = M ∧ W.SigOK ∧ ∀ τ : E →+* ℂ, W.sig τ = (P, Q)
```
```text
[def] Formalism.BasicNotions.Examples₂.stdSpace  (Formalism/LocalRingCardinality/SpanPowerMembership/Spaces.lean:128-141, dom=1)
   128| def stdSpace (hstar : ∀ x : E, IsIntegral ℤ x → IsIntegral ℤ (star x)) (N : ℕ) (neg : Fin N → Bool)
   129|     (p q : ℕ) : HSpace E where
   130|   V := Fin N → E
   131|   hT := diagForm N neg
   132|   herm := diagForm_isSymm N neg
   133|   nondeg := diagForm_nondeg N neg
   134|   rank := N
   135|   rank_eq := Module.finrank_fin_fun E
   136|   frame := Pi.basisFun E (Fin N)
   137|   sig := fun _ => (p, q)
   138|   L0 := stdLat N
   139|   standardTuple_isLattice := stdLat_isLattice N
   140|   baseLattice_isUnimodular := stdLat_unimod hstar N neg
```

Proof verification: every step matches Lean (`star_isIntegral`, `diagForm_isSymm`, `diagForm_nondeg`, `stdLat_isLattice`, `stdLat_unimod`, `key` = \eqref{eq:P3S1R19a-coord}, `hperp`, `hL`, `Formalism.E.hermDual` = `res:P3.S1.R19`~(b)(ii) with $\det\operatorname{diag}(\kappa_i)=\pm1\in\cO_{\mathbb K}^\times$, generator decomposition, `hι`/`hιk`/`hιs`/`hsur`, isometry, range, and image of $\cO_{\mathbb K}^N$). Edge case $N=0$ and trivial involution both hold.

- **Finding M1 (`res:P3.S1.R19a`, severity: `minor`)**:
  - *Issue*: Line 38 used the phrasing `Clearly $v_{i_0}\in L$` (slightly informal under W3 style discipline; in Lean this is line 98 `have hx : b k ∈ L := Submodule.subset_span ⟨k, rfl⟩`).
  - *Fix applied*: Replaced `Clearly $v_{i_0}\in L$` with `By definition, $v_{i_0}\in L$`.

### Unit `res:P3.S1.R19b` (The lattice spanned by an orthonormal frame is unimodular)

Lean root verification (verbatim `rhq.py` output):
```text
Development/AbelianVarietyTheory/Proofs/TwistedOperators/MemFrameLatticeIffIntegralCoords.lean: 74 lines; showing 1-60
    27| def frameLat (V : HSp D) : Submodule (𝓞 D.host.E) V.V := Submodule.span (𝓞 D.host.E) (Set.range V.frame)
...
    35| theorem frameLat_unimod (V : HSp D) (hV : V.gram = 1) : Formalism.HermitianLatticesTheory.IsUnimodular V.hT (frameLat V) := by
    36|   have key := (Formalism.E.hermDual (𝓞 D.host.E) D.host.E V.V (Fin V.rank) V.hT V.frame
    37|     (IsFractionRing.injective (𝓞 D.host.E) D.host.E)
    38|     (fun s => ⟨⟨star (s : D.host.E), s.2.map (starRingEnd D.host.E).toIntAlgHom⟩, rfl⟩)).2
    39|     (1 : Matrix (Fin V.rank) (Fin V.rank) (𝓞 D.host.E)) (fun i j => by
    40|       have := congrFun (congrFun hV i) j
    41|       simp only [HSpace.gram] at this
    42|       rw [this]
    43|       by_cases h : i = j
    44|       · subst h; simp
    45|       · simp [h]) (by simp)
    46|   exact key.2.2 (by simp)
```
```text
[def] Formalism.BasicNotions.Host.cmStar  (Formalism/LocalRingCardinality/DataHost.lean:117-119, dom=1)
   117| @[instance_reducible] noncomputable def cmStar : StarRing H.E :=
   118|   @NumberField.IsCMField.starRing H.E _ _ H.isCMField_hostE _
```

Proof verification: the printed proof is a verbatim mathematical rendering of lines 35-46 (`res:P3.S1.R19`~(b)(ii) with $S=\cO_{\mathbb K}$ and $G=I_N$), and the remark after the proof accurately records that Lean states the lemma for `HSp D` (`HSpace D.host.E` with `Host.cmStar`) under `V.gram = 1`. No findings.

### Unit `res:P3.S1.R19c` (Trace-dual lattice: basis, covolume, and a covolume bound from an exponent)

Lean root verification (verbatim `rhq.py` output):
```text
[theorem] Formalism.HermitianLatticesTheory.genusCovol_dualBasis  (Formalism/HermitianLattices/HermitianLatticesProofs/GenusCovol.lean:309-444, dom=1)
   309| theorem genusCovol_dualBasis (h : V →ₗ⋆[K] V →ₗ[K] K) (N : ℕ)
   310|     (ι : V →+ EuclideanSpace ℝ (Fin N))
   311|     (hι : ∀ x y : V, inner ℝ (ι x) (ι y) = ((Algebra.trace ℚ K (h x y) : ℚ) : ℝ))
   312|     (M : Submodule (𝓞 K) V) [DiscreteTopology (zmap ι M)] [IsZLattice ℝ (zmap ι M)] :
   313|     ∃ bv : Basis (Module.Free.ChooseBasisIndex ℤ (zmap ι M)) ℝ (EuclideanSpace ℝ (Fin N)),
   314|       zmap ι (genusCovol_tdual h M) = Submodule.span ℤ (Set.range bv) ∧
   315|       ZLattice.covolume (zmap ι M) * ZLattice.covolume (Submodule.span ℤ (Set.range bv)) = 1
```
```text
[theorem] Formalism.HermitianLatticesTheory.genusCovolBound_covol_le  (Formalism/HermitianLattices/HermitianLatticesProofs/GenusCovolBound.lean:25-153, dom=1)
    25| theorem genusCovolBound_covol_le (h : V →ₗ⋆[K] V →ₗ[K] K) (N : ℕ)
    26|     (ι : V →+ EuclideanSpace ℝ (Fin N))
    27|     (hι : ∀ x y : V, inner ℝ (ι x) (ι y) = ((Algebra.trace ℚ K (h x y) : ℚ) : ℝ))
    28|     (M : Submodule (𝓞 K) V) [DiscreteTopology (zmap ι M)] [IsZLattice ℝ (zmap ι M)]
    29|     (D : ℕ) (hD0 : 0 < D)
    30|     (hD : ∀ y y' : V, (∀ x ∈ M, ∃ z : ℤ, Algebra.trace ℚ K (h x y) = z) →
    31|        (∀ x ∈ M, ∃ z : ℤ, Algebra.trace ℚ K (h x y') = z) →
    32|        ∃ z : ℤ, (D : ℚ) * Algebra.trace ℚ K (h y y') = z) :
    33|     ZLattice.covolume (zmap ι M) ≤ Real.sqrt ((D : ℝ) ^ N)
```
```text
[def] Formalism.HermitianLatticesTheory.genusCovol_tdual  (Formalism/HermitianLattices/HermitianLatticesProofs/GenusCovol.lean:220-237, dom=1)
   220| def genusCovol_tdual (h : V →ₗ⋆[K] V →ₗ[K] K) (L : Submodule (𝓞 K) V) : Submodule (𝓞 K) V
```

Proof verification: all steps of the unified proof of $M^\dagger$ being an $\cO_{\mathbb K}$-submodule, Part (a), and Part (b) are mathematically sound without finite dimensionality of $V$, injectivity of $\iota$, or hermiticity/non-degeneracy of $h$, matching Lean (`genusCovol_tdual`, `genusCovol_dualBasis`, `genusCovolBound_covol_le`). Three minor polish items were identified and repaired:

- **Finding M2 (`res:P3.S1.R19c`, severity: `minor`)**:
  - *Issue*: Line 108 introduced an auxiliary vector named $u_\beta=\sum_\gamma(G^{-1})_{\gamma\beta}e_\gamma$ (added during Review 1's fix of Finding 6), reusing the C.1 reserved letter $u$ (`macros.tex` line 5; `blueprint.md` C.1 item 1). In Lean (`GenusCovolBound.lean:69`, `GenusCovol.lean:397-412`), the dual basis vectors are compared by inner products against the basis `bR` (`InnerProductSpace.ext_inner_left_basis bR` at `GenusCovol.lean:420`) without requiring a separate symbol $u_\beta$.
  - *Fix applied*: Rewrote the sentence so $e^{\vee}_\beta=\sum_\gamma(G^{-1})_{\gamma\beta}e_\gamma$ is deduced directly by pairing $\sum_\gamma(G^{-1})_{\gamma\beta}e_\gamma$ with every basis vector $e_\alpha$, eliminating the symbol $u_\beta$.

- **Finding M3 (`res:P3.S1.R19c`, severity: `minor`)**:
  - *Issue*: Line 113 evaluated $\covol\bigl(\bigoplus_\alpha\Z e^{\vee}_\alpha\bigr)=(\det G)^{-1/2}$ from the Gram matrix of $(e^{\vee}_\alpha)$ without explicitly citing (G1) after `res:P3.S1.R01` for discreteness of $\bigoplus_\alpha\Z e^{\vee}_\alpha$ and `res:P3.S1.R01`~(i) for its covolume (in Lean, `GenusCovol.lean:433` applies `Formalism.E.covolumeEqSqrtDetGram` to the $\R$-basis `bv`).
  - *Fix applied*: Explicitly stated that $\bigoplus_\alpha\Z e^{\vee}_\alpha$ is discrete by (G1) after `res:P3.S1.R01` because $(e^{\vee}_\alpha)$ is a basis of $\R^N$, and cited `res:P3.S1.R01`~(i) for $\covol(\bigoplus_\alpha\Z e^{\vee}_\alpha)=(\det G)^{-1/2}$.

- **Finding M4 (`res:P3.S1.R19c`, severity: `minor`)**:
  - *Issue*: Line 115 ended with `Budget line: this inequality is exact and has no error term; nothing is charged to $\Brk$.`, contradicting the opening paragraph of Section 1 (`P3_S1_a.tex` line 6: `No inequality of this section carries an error term, so no budget lines occur.`) and introducing $\Brk$ nowhere else used in Section 1.
  - *Fix applied*: Removed that trailing sentence so all three chunks of Part III, Section 1 are consistent.

## LEANREF POINTER AUDIT

- Unique `\LeanRef{...}` pointers in `P3_S1_c.tex`: **0** checked, **0** invalid/misleading, **0** fixed.
- Every proof step in `P3_S1_c.tex` is either proved explicitly on the page or justified by a verified earlier paper result (`res:P3.S1.R01`, (G1), `res:P3.S1.R19`~(b),(c)) or standard textbook reference (Neukirch, Ch.~I, (2.10)).
- All **9** unique `\Lean{...}` root declarations listed after the three lemmas were independently verified via `rhq.py sig`/`src` and `rhx.py deps`:
  1. `GlobalTheory.UnitPerp.hasComplement_of_basis` (`HasComplementOfBasis.lean:67-150`, `dom=1`) — valid.
  2. `GlobalTheory.IndefiniteRowSideFullHecke.UnitVectorOrthogonal.HasComplement` (`UnitVectorOrthogonal.lean:26-32`, `dom=2`) — valid.
  3. `GlobalTheory.IndefiniteRowSideFullHecke.UnitVectorOrthogonal.OfKind` (`UnitVectorOrthogonal.lean:15-17`, `dom=1`) — valid.
  4. `Formalism.BasicNotions.Examples₂.stdSpace` (`Spaces.lean:128-141`, `dom=1`) — valid.
  5. `GlobalTheory.SplitVacAlg.frameLat_unimod` (`MemFrameLatticeIffIntegralCoords.lean:35-47`, `dom=1`) — valid.
  6. `GlobalTheory.SplitVacAlg.frameLat` (`MemFrameLatticeIffIntegralCoords.lean:27-28`, `dom=1`) — valid.
  7. `Formalism.HermitianLatticesTheory.genusCovol_dualBasis` (`GenusCovol.lean:309-444`, `dom=1`) — valid.
  8. `Formalism.HermitianLatticesTheory.genusCovolBound_covol_le` (`GenusCovolBound.lean:25-153`, `dom=1`) — valid.
  9. `Formalism.HermitianLatticesTheory.genusCovol_tdual` (`GenusCovol.lean:220-237`, `dom=1`) — valid.

## CHANGED OR ADDED RESULTS

none

## LEDGER REMARKS

none

## REQUESTS TO OTHER FILES

none
