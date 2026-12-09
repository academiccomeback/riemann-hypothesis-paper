# Separate Referee Report of Stage D Edits in `P15_S11` (Appendix A.11)

- **Blind Lean notes:** `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_stageD_P15_S11/blind_lean_notes.md` (generated via `rhq.py` strictly prior to reading `stageD_P15_S11.md`, `P15_S11.tex`, or `P15_S11.evidence.md`).
- **Structural & guard check (`build/P15_S11_cit/body0.tex` vs `sections/P15_S11.tex`, and `label_index.tsv`):**
  - All `17` existing labels (`res:A.11.1`--`res:A.11.10`, `res:A.11.6.L1`--`L4`, `rem:A.11.4.ledger`, `rem:A.11.5.ledger`, `rem:A.11.6.ledger`), environment kinds, titles, `\Origin` tags, and `\Lean` lines: **exact match** to `label_index.tsv` and `build/P15_S11_cit/body0.tex`; `0` moved entries, `0` lost labels/`\Origin`/`\Lean` lines, `0` entries inserted out of order (all 2-Dec entries `res:A.11.8`--`res:A.11.10` remain strictly at the end of `P15_S11.tex`).
  - Stage D diff (`P15_S11_cit/body0.tex` vs pre-referee `sections/P15_S11.tex`) was confined strictly to: line 145 (`res:A.11.6.L4`, proof Step 3), line 173 (`res:A.11.6`, statement), and lines 239, 241, 242, 243 (`res:A.11.10`, statement). All other lines (`res:A.11.1`--`res:A.11.5`, `res:A.11.6.L1`--`L3`, `res:A.11.7`--`res:A.11.9`) were byte-for-byte identical.
  - Non-ASCII check on `P15_S11.tex`: `0` non-ASCII characters across the entire file; `0` em-dashes `---` in non-comment lines.
- **Scope audited:** `3` modified entries (`res:A.11.6`, `res:A.11.6.L4`, `res:A.11.10`).
- **Pre-repair verdict summary:** `2` `EXACT` (`res:A.11.6`, `res:A.11.10`), `1` `DEVIATION` (`res:A.11.6.L4`, proof Step 3 gap repaired in place), `0` `WRONG`, `0` `NOT CHECKED`; `0` statements corrected (all three theorem/lemma statements were exact; repair confined to proof Step 3 of `res:A.11.6.L4`).
- **Compilation (`P15_S11_stDref`):** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P15_S11.tex" --name P15_S11_stDref` -> `OK`, `15` pages, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines in `main.log`, `0` non-ASCII lines, `2` pre-existing overfull boxes `> 10pt` in untouched `res:A.11.1` (line 12--13) and `res:A.11.2` (line 39--40), `0` new overfull boxes, `82` expected cross-section undefined references.

---

## STATEMENT AUDIT

### 1. `res:A.11.6` (theorem, line 168) — Verdict: `EXACT`

**Title / label / origin / `\Lean`:** `[Vanishing of~$\Hf$ from an Euler system]`, `\label{res:A.11.6}`, `\Origin{F}`, `\Lean{GlobalTheory.\allowbreak{}Ord2.\allowbreak{}es\_\allowbreak{}vanish}`. All metadata preserved intact and match `label_index.tsv`.

#### Mathematical & Lean verification
- **Stage D edit:** Harmonized `surjection \psi\colon G_\Q\to\Z/\ell^{\mathsf{n}}\Z` to `surjective homomorphism \psi\colon G_\Q\to\Z/\ell^{\mathsf{n}}\Z` on line 173, matching Lean `ψ : G ℚ Ω →* Multiplicative (ZMod (l ^ n))` in `GlobalTheory.Ord2.ES` (essential for associativity of the shifted cocycle relation (1)) and matching `res:A.11.10` verbatim.
- **Full statement audit:**
  - Ambient assumptions `\cref{res:A.11.1,res:A.11.2,res:A.10.8}` correspond exactly to the 12 fields of `GlobalTheory.Mem.LiteralAutomorphy.LitCoh` (`lf`, `lt`, `le`, `uo`, `lfK`, `ltK`, `leK` in `A.11.1`; `pt`, `gf`, `ge`, `gw` in `A.11.2`; `bk` in `A.10.8`~(b)).
  - Parameters ($\ell$ odd prime, $i\ge 1$, $S\supseteq\{\ell\}$ finite, $B\subset\overline{\Q}$ over $\ell$, continuous $W\colon G_\Q\to\GL_2(\Qlbar)$) and conditions `(i)`--`(iii)` match all 13 fields of `GlobalTheory.Ord2.Nf` (`l_odd`, `e_pos`, `cont`, `int`, `above`, `unr`, `det2`, `odd`, `irr`, `atL`, `upper` with 0-indexed `(1,0)` = 1-indexed `(2,1)`, `wt` with `(0,0)` = `(1,1)`, `ne`).
  - Euler system hypothesis matches `GlobalTheory.Ord2.ES` and `GlobalTheory.Ord2.Tame` clause by clause: existence of finite DVR $\cO\subset\Qlbar$ containing entries of $W$, finite prime set $S'$, continuous $y\in Z^1(G_\Q,\cO^2)$ unramified off $\ell$ (`Unr W y`, defined in the Setting on line 105) and not Greenberg-ordinary at $B$ (`¬ Gr W A y`), and for every $\mathsf n\ge 1$, prime $w\notin S'$ with $\ell^{\mathsf n}\mid w-1$, and surjective homomorphism $\psi\colon G_\Q\to\Z/\ell^{\mathsf n}\Z$ trivial on $\Gal(\overline{\Q}/\Q(\mu_w))$ (`KillsMu (normV w) ψ`), existence of continuous $Y$, $P\in\cO$, $\lambda_0\in\Qlbar$ ($\abs{\lambda_0}_\ell=1$), $z_0\in\cO^2$ satisfying `(1)`--`(4)`.
  - Conclusion $\Hf(\Q,W)=0$ with inline definition of $Z^1_f(\Q,W)$ matches `UpperTheory.V.Af.BlochKatoSelmerVanishes l (Loc.colRep W)` and `UpperTheory.V.Af.IsBK` (`away` = inertia coboundary at each $p\ne\ell$; `above` = `Loc.finiteCocycles` under some embedding $\overline{\Q}\hookrightarrow\Qlbar$, with $\Q\hookrightarrow\Qlbar$ unique).
  - Proof is the exact 4-step assembly `L4 -> L3 -> L2 -> L1` matching `LocPublishedOfLitCoh.lean:18-23`; Comparison and `rem:A.11.6.ledger` cite Kato *Ast\'erisque* 295 (2004), \S14 and standard references with honest `(citation from memory; primary text to verify)` tags and no fabricated theorem numbers.
- **No repairs needed in `res:A.11.6`.**

#### Verbatim `rhq.py` Evidence
```lean
[theorem] GlobalTheory.Ord2.es_vanish  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/LocPublishedOfLitCoh.lean:16-24, dom=875)
    16| theorem es_vanish : GlobalTheory.Mem.LiteralAutomorphy.LitCoh → ∀ (l : ℕ) [Fact l.Prime] (Ω : Type) [Field Ω] [Algebra ℚ Ω] [IsAlgClosure ℚ Ω]
    17|     (e : ℕ) (S : Finset Pl) (A : ValuationSubring Ω) (W : R2 Ω l), Nf e S A W → ES W A → BlochKatoSelmerVanishes l (Loc.colRep W) := by
    18|   intro hLit l _ Ω _ _ _ e S A W hNf hES c hc hBK
    19|   have hStr : StrZero (dual1 W) A := GlobalTheory.T.strict_vanishing_dual_of_literature hLit l Ω e S A W hNf hES
    20|   have hGrD : GrZero (dual1 W) A := GlobalTheory.T.ordinarySelmer_dual_vanishes_of_strict hLit l Ω e S A W hNf hES hStr
    21|   have hGr : GrZero W A := GlobalTheory.T.ordinarySelmer_vanishes_of_dual_vanishes hLit l Ω e S A W hNf hGrD
    22|   obtain ⟨hU, hG⟩ := GlobalTheory.T.blochKato_cocycle_unramified_and_greenbergOrdinary (localGaloisCohomology_of_galoisCohomology hLit) l Ω e S A W hNf c hc hBK
    23|   exact hGr c hc hU hG

[structure] GlobalTheory.Ord2.Nf  (Development/AbelianVarietyTheory/Definitions/Foundations/FinalTheorems.lean:53-67, dom=1)
    53| structure Nf (e : ℕ) (S : Finset Pl) (A : ValuationSubring Ω) (W : R2 Ω l) : Prop where
    54|   l_odd : l ≠ 2
    55|   e_pos : 1 ≤ e
    56|   cont : Continuous W
    57|   int : ∃ c : Coef l, ∀ s i j, mat W s i j ∈ c.O
    58|   above : ContainsAbove S l
    59|   unr : ∀ w, w ∉ S → ∀ B : ValuationSubring Ω, IsPlaceOver B w → Ine (F := ℚ) B ≤ W.ker
    60|   det2 : dt W ^ 2 = 1
    61|   odd : ∀ s, IsConj s → dt W s = -1
    62|   irr : IsIrr (W.comp (H0g W).subtype)
    63|   atL : OverL l A
    64|   upper : ∀ s ∈ Dec (F := ℚ) A, mat W s 1 0 = 0
    65|   wt : ∃ m : ℕ, 1 ≤ m ∧ ∀ s ∈ Ine (F := ℚ) A, mat W s 0 0 ^ m = eps l s ^ (e * m)
    66|   ne : ∃ s ∈ Dec (F := ℚ) A, mat W s 0 0 ≠ eps l s

[def] GlobalTheory.Ord2.ES  (Development/AbelianVarietyTheory/Definitions/Foundations/FinalTheorems.lean:98-103, dom=1)
    98| def ES (W : R2 Ω l) (A : ValuationSubring Ω) : Prop :=
    99|   ∃ (c : Coef l) (y : G ℚ Ω → Fin 2 → Qbar l) (S' : Finset Pl), (∀ s i j, mat W s i j ∈ c.O) ∧ y ∈ Z1 (Loc.colRep W) ∧
   100|     (∀ s i, y s i ∈ c.O) ∧ Unr W y ∧ ¬ Gr W A y ∧
   101|     ∀ n : ℕ, 1 ≤ n → ∀ w : Pl, w ∉ S' → l ^ n ∣ normV w - 1 → ∀ ψ : G ℚ Ω →* Multiplicative (ZMod (l ^ n)),
   102|       KillsMu (normV w) ψ → Function.Surjective ψ → Tame c W y n w ψ
```

---

### 2. `res:A.11.6.L4` (lemma, line 131) — Verdict: `DEVIATION` (pre-repair; repaired cleanly in place)

**Title / label / origin / `\Lean`:** `[Strict dual Selmer vanishing from the Euler system]`, `\label{res:A.11.6.L4}`, `\Origin{F}`, `\Lean{GlobalTheory.\allowbreak{}T.\allowbreak{}strict\_\allowbreak{}vanishing\_\allowbreak{}dual\_\allowbreak{}of\_\allowbreak{}literature, ...}`. All metadata preserved intact and match `label_index.tsv`.

#### Mathematical & Lean verification
- **Statement (lines 131--133):** `EXACT`. Under the Setting for `res:A.11.6` (line 105), assuming `res:A.11.1, res:A.11.2, res:A.10.8` and the Euler system hypothesis, $\mathrm{Sel}_{\mathrm{str}}(W^\ast(1))=0$, matching `GlobalTheory.T.strict_vanishing_dual_of_literature` and `GlobalTheory.Ord2.StrictKill.main` verbatim.
- **Stage D edit:** Changed `surjection \psi` to `surjective homomorphism \psi` on line 145 (correct and needed for the Kolyvagin derivative cocycle congruence $d(st)\equiv d(s)+W(s)d(t)+\widetilde{\psi(s)}P\,W(s)y(t)\pmod{\ell^{\mathsf n}}$, independently verified by hand together with the $2$-cocycle identity for $\xi'$, the commutator identity in Step 4, and the final identity $\mathrm{de}^2\mathrm{de}'=\mathrm{de}(\mathrm{de}\,\mathrm{de}'-(t_1-t_0))+\mathrm{de}\,t_1-\mathrm{de}\,t_0$ in Step 5).
- **Pre-repair deviation found in Proof Step 3 (lines 145 and 153):**
  1. Line 145 stated that Chebotarev's theorem (`res:A.4.2`) is applied *"to a finite extension cut out by $U$ and by $\mu_{\ell^{\mathsf n}}$, using $\gamma\in[\ker\chi_\ell,\ker\chi_\ell]$"* to obtain a prime $w\notin S\cup S'$ with $\ell^{\mathsf n}\mid w-1$ **and** *"such that every $v\in S$ is an $\ell^{\mathsf n}$-th power modulo~$w$"*. The extension cut out only by $U$ and $\mu_{\ell^{\mathsf n}}$ does **not** enforce the $\ell^{\mathsf n}$-th-power condition on $v\in S$; one must adjoin the Kummer generators $v^{1/\ell^{\mathsf n}}$ ($v\in S$) over $\Q(\mu_{\ell^{\mathsf n}})$ (which is precisely why $\gamma\in[\ker\chi_\ell,\ker\chi_\ell]$ is used, as that Kummer extension is abelian over $\Q(\mu_{\ell^{\mathsf n}})$ and matches `ExistsAuxiliaryPrimeFrobeniusNearCommutator.lean:183-195`).
  2. Line 145 did not state that $U$ is also shrunk so that $\det W=1$ on $\gamma U$ (giving $\det W(\tau)=\det W(\gamma)=1$, required by `local_height_frobenius_place` and proved via `U₁ ⊓ U₂` in `CohomologyUnramifiedLift.lean:150-165`), nor that $\psi\colon\Gal(\Q(\mu_w)/\Q)\to\Z/\ell^{\mathsf n}\Z$ is inflated to $G_\Q$ before invoking the Euler system hypothesis.
  3. Line 153 wrote *"using the tame relation $\tau\iota\tau^{-1}=\iota^w$ and $w\equiv1\pmod{\ell^{\mathsf n}}$"*, omitting *"in the tame quotient"* (in $D_{B_w}$ itself, $\tau\iota\tau^{-1}=\iota^w$ holds modulo wild inertia, a pro-$w$ group acting trivially on $\ell^{\mathsf n}$-torsion since $\gcd(w,\ell)=1$; cf. `GlobalTheory.br_tame`).
- **Repair applied in place (`P15_S11.tex`, lines 145 and 153):** Shrunk $U$ so $\det W=1$ on $\gamma U$; replaced *"by $\mu_{\ell^{\mathsf n}}$, using $\gamma\in[\ker\chi_\ell,\ker\chi_\ell]$"* with *"by the Kummer extension $\Q(\mu_{\ell^{\mathsf n}},\{v^{1/\ell^{\mathsf n}}:v\in S\})$, using $\gamma\in[\ker\chi_\ell,\ker\chi_\ell]$ (which fixes this Kummer extension pointwise)"*; noted `(inflated to~$G_\Q$)` for $\psi$; and qualified *"in the tame quotient"* on line 153.

#### Verbatim `rhq.py` Evidence
```lean
[theorem] GlobalTheory.T.strict_vanishing_dual_of_literature  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/StrictVanishingDualOfLiteratureStatement.lean:7-9, dom=304)
     7| theorem _root_.GlobalTheory.T.strict_vanishing_dual_of_literature : GlobalTheory.Mem.LiteralAutomorphy.LitCoh → ∀ (l : ℕ) [Fact l.Prime] (Ω : Type) [Field Ω] [Algebra ℚ Ω] [IsAlgClosure ℚ Ω] (e : ℕ) (S : Finset Pl) (A : ValuationSubring Ω) (W : R2 Ω l), Nf e S A W → ES W A → StrZero (dual1 W) A

[theorem] GlobalTheory.T.exists_auxiliary_prime_frobenius_near_commutator  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsAuxiliaryPrimeFrobeniusNearCommutatorStatement.lean:7-9, dom=12)
     7| theorem _root_.GlobalTheory.T.exists_auxiliary_prime_frobenius_near_commutator : ∀ (l : ℕ) [Fact l.Prime] (Ω : Type) [Field Ω] [Algebra ℚ Ω] [IsAlgClosure ℚ Ω] (n : ℕ) (S S' : Finset Pl) (U : Subgroup (G ℚ Ω)) (σ : G ℚ Ω), IsOpen (U : Set (G ℚ Ω)) → σ ∈ ⁅(cycBar ℚ Ω l).ker, (cycBar ℚ Ω l).ker⁆ → ∃ (w : Pl) (B : ValuationSubring Ω) (τ : G ℚ Ω), w ∉ S ∧ w ∉ S' ∧ IsPlaceOver B w ∧ IsFrob B (normV w) τ ∧ τ ∈ Dec (F := ℚ) B ∧ σ⁻¹ * τ ∈ U ∧ l ^ n ∣ normV w - 1 ∧ ∀ v ∈ S, ∃ x : ZMod (normV w), x ^ (l ^ n) = (normV v : ZMod (normV w))

[theorem] GlobalTheory.T.exists_character_primeConductor_degree_prime_pow  (Development/AbelianVarietyTheory/Proofs/FoundationProofs/ExistsCharacterPrimeConductorDegreePrimePowStatement.lean:7-9, dom=5)
     7| theorem _root_.GlobalTheory.T.exists_character_primeConductor_degree_prime_pow : ∀ (l : ℕ) [Fact l.Prime] (Ω : Type) [Field Ω] [Algebra ℚ Ω] [IsAlgClosure ℚ Ω] (n : ℕ) (w : Pl), 1 ≤ n → l ^ n ∣ normV w - 1 → ∃ ψ : G ℚ Ω →* Multiplicative (ZMod (l ^ n)), KillsMu (normV w) ψ ∧ Function.Surjective ψ ∧ (∀ B : ValuationSubring Ω, IsPlaceOver B w → ∃ τ ∈ Ine (F := ℚ) B, (ψ τ).toAdd = 1) ∧ ∀ v : Pl, v ≠ w → (∃ x : ZMod (normV w), x ^ (l ^ n) = (normV v : ZMod (normV w))) → ∀ B : ValuationSubring Ω, IsPlaceOver B v → Dec (F := ℚ) B ≤ ψ.ker
```

---

### 3. `res:A.11.10` (theorem, line 238) — Verdict: `EXACT`

**Title / label / origin / `\Lean`:** `[Kato's Euler system for ordinary newforms of odd weight]`, `\label{res:A.11.10}`, `\Origin{C}`, `\Lean{UpperTheory.\allowbreak{}V.\allowbreak{}Z.\allowbreak{}Kato.\allowbreak{}Final.\allowbreak{}zetaUr, GlobalTheory.\allowbreak{}Ord2.\allowbreak{}ZetaUr}`. All metadata preserved intact and match `label_index.tsv`.

#### Mathematical & Lean verification
- **Stage D edits:**
  1. Added `($M_{\mathsf g}\ge 1$)` on line 239 (matching `Newform.pos : 0 < M`).
  2. Replaced `\det(X-W'(\sigma^{-1}))` with `\det(X I_2-W'(\sigma^{-1}))` on line 241 (matching Mathlib's monic `Matrix.charpoly`).
  3. Clarified `for this same character~$\chi$,` in `(S3)` on line 242, unambiguously binding `(S3)` to the existential quantifier on $\chi$ introduced in `(S2)` (matching `SrcUr` in `Statements/CuspidalUnitaryTwists/ZetaUr.lean:14-16`).
  4. Changed `surjection` to `surjective homomorphism` on line 243, matching `GlobalTheory.Ord2.ES` and `res:A.11.6`.
- **Full statement & proof audit:**
  - Unconditional in `LitCoh` (matching `theorem zetaUr : GlobalTheory.Ord2.ZetaUr`).
  - Ambient data and conditions `(i)`--`(iii)` of `res:A.11.6` match `GlobalTheory.Ord2.Nf`; `(S1)`--`(S3)` match `GlobalTheory.Ord2.SrcUr` and `UpperTheory.V.Af.{Newform, Newform.Att, Newform.heckePoly, KillsMu, tw}` verbatim.
  - Signs, normalizations, and classical truth verified independently from first principles:
    - Geometric Frobenius $\sigma^{-1}$ (for arithmetic Frobenius $\sigma\in D_{B'}$, `IsFrob`: $\sigma(x)\equiv x^p\pmod{\mathfrak m_{B'}}$) gives characteristic polynomial $X^2-c_p(\mathsf g)X+\chi_{\mathsf g}(p)p^{2i}$ (weight $k=2i+1$, $k-1=2i$, matching $\chi_\ell^{-i}(\sigma^{-1})=p^i$).
    - On $I_B$, upper triangularity $W(s)_{2,1}=0$ makes $\det W(s)=W(s)_{1,1}W(s)_{2,2}$, so `(S3)` $W(s)_{2,2}\chi_\ell(s)^i(\det W(s))^{-1}\chi(s)=1$ is equivalent to $W(s)_{1,1}=\chi_\ell(s)^i\chi(s)$ and forces $W'(s)_{2,2}=\chi_\ell(s)^{-2i}$ on $I_B$; since $\ell\nmid M_{\mathsf g}$ makes $\det W'|_{I_B}=\chi_\ell^{-2i}$, the subrepresentation $W'(s)_{1,1}$ is unramified on $I_B$ (matching the cohomological Deligne representation $0\to\Ql(\mathrm{unr})\to H^1\to\Ql(-2i)\to 0$ of an $\ell$-ordinary weight-$(2i+1)$ newform).
    - Because $(\det W)^2=1$ and $\operatorname{adj}(A)=(\det A)A^{-1}$ has the same trace and determinant as $A$ for every $2\times 2$ matrix $A$, $W^\ast(1)(\sigma^{-1})=w^{-1}\operatorname{adj}(W(\sigma))$ gives $\det(I_2-W^\ast(1)(\sigma^{-1}))\equiv\det(W(\sigma)-I_2)\pmod{\ell^{\mathsf n}}$ whenever $w\equiv 1\pmod{\ell^{\mathsf n}}$ (for both $\det W(\sigma)=\pm 1$).
    - For odd weight $k=2i+1\ge 3$, $L(W^\ast(1),0)=L(\mathsf g,\chi^{-1},i+1)$ sits at the edge of absolute convergence $s=i+1=(k+1)/2$ (unitary $s_{\mathrm{unit}}=1$), hence is automatically non-vanishing without an extra $L$-value hypothesis.
  - Matches all citing sites (`P12_S7.tex:176,180,203` and `P15_S11.tex:181`). Citations in proof (`Kato 2004`, `Scholl 1998`, `Rubin 2000`, `Shimura 1971`, `Coleman 1979`) have no fabricated theorem numbers and carry explicit verification notes for section/chapter numbers.
- **No repairs needed in `res:A.11.10`.**

#### Verbatim `rhq.py` Evidence
```lean
[theorem] UpperTheory.V.Z.Kato.Final.zetaUr  (Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/KatoQuadraticCharacters/UnramifiedZeta/ZetaUr.lean:9-13, dom=8260)
     9| theorem zetaUr : GlobalTheory.Ord2.ZetaUr := GlobalTheory.KZ.zetaUr_of_halves2 _
    10|   (UpperTheory.V.Z.Kato.Joint.kato_global_unit_law_of_smoothed_classes UpperTheory.Kd.K4.kato_eulerSystem_integrality UpperTheory.V.Z.Kato.K5.smoothedZetaClass_hodgeTateLaw
    11|     (fun {Ω} _ _ _ => GlobalTheory.T.exists_admissible_hecke_projection_nonvanishing))
    12|   UpperTheory.Kd.C7.pLocu

[def] GlobalTheory.Ord2.ZetaUr  (Development/AbelianVarietyTheory/Statements/CuspidalUnitaryTwists/ZetaUr.lean:18-21, dom=1)
    18| def ZetaUr : Prop :=
    19|   ∀ (l : ℕ) [Fact l.Prime] (Ω : Type) [Field Ω] [Algebra ℚ Ω] [IsAlgClosure ℚ Ω] (ι : Qbar l ≃+* ℂ) (e : ℕ) (S : Finset Pl)
    20|     (A : ValuationSubring Ω) (W : R2 Ω l) (g : Newform (2 * e + 1)), Nf e S A W → SrcUr ι e A W g → ES W A

[def] GlobalTheory.Ord2.SrcUr  (Development/AbelianVarietyTheory/Statements/CuspidalUnitaryTwists/ZetaUr.lean:13-16)
    13| def SrcUr (ι : Qbar l ≃+* ℂ) (e : ℕ) (A : ValuationSubring Ω) (W : R2 Ω l) (g : Newform (2 * e + 1)) : Prop :=
    14|   ¬ l ∣ g.M ∧ ‖ι.symm (g.a l)‖ = 1 ∧ ∃ χ : G ℚ Ω →* (Qbar l)ˣ, KillsMu l χ ∧
    15|     g.Att ι (tw W (cycBar ℚ Ω l ^ (-(e : ℤ)) * (dt W)⁻¹ * χ)) ∧
    16|     ∀ s ∈ Ine (F := ℚ) A, mat W s 1 1 * (cycBar ℚ Ω l s : Qbar l) ^ (e : ℤ) * ((dt W s : Qbar l)⁻¹ * (χ s : Qbar l)) = 1
```

---

## CHANGED OR ADDED RESULTS

- **Changed or added by this referee:**
  - `res:A.11.6.L4` (proof Step 3, lines 145 and 153: adjoined Kummer generators $v^{1/\ell^{\mathsf n}}$ ($v\in S$) to the Chebotarev extension, shrunk $U$ so $\det W=1$ on $\gamma U$, noted inflation of $\psi$ to $G_\Q$, and qualified the tame relation $\tau\iota\tau^{-1}=\iota^w$ as holding in the tame quotient).
- **Total Stage D changed or added results (Stage D + referee):**
  - `res:A.11.6`
  - `res:A.11.6.L4`
  - `res:A.11.10`
