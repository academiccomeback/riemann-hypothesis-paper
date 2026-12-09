# Separate Referee Report of Stage D Edits in `P15_S12` (Appendix A.12)

- **Blind Lean notes:** `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_stageD_P15_S12/blind_lean_notes.md` (generated via `rhq.py sig`/`src` for all `\Lean` roots of `res:A.12.8`, `res:A.12.11`, and `res:A.12.13` strictly prior to reading `stageD_P15_S12.md`, `P15_S12.tex`, or `P15_S12.evidence.md`); deep helper unfoldings recorded in `E:/Riemann Hypothesis/paper/tex/build/scratch_ref_stageD_P15_S12/lean_deep_audit.md`.
- **Structural & guard check (`build/P15_S12_g/body0.tex` vs `build/P15_S12_stD/body0.tex` vs `sections/P15_S12.tex`, and `label_index.tsv`):**
  - All `15` existing labels (`res:A.12.1`--`res:A.12.15`), environment kinds, titles, `\Origin` tags, and `\Lean` lines: **exact match** to `label_index.tsv` and `build/P15_S12_g/body0.tex`; `0` moved entries, `0` lost labels/`\Origin`/`\Lean` lines, `0` entries inserted out of order (all 2-Dec entries `res:A.12.11`--`res:A.12.15` remain strictly at the end of `P15_S12.tex`).
  - Stage D diff (`P15_S12_g/body0.tex` vs `P15_S12_stD/body0.tex`) was confined strictly to: lines 56 and 60 (`res:A.12.5`), lines 122--124 and 128 (`res:A.12.8`), line 163 (`res:A.12.11`), and line 180 (`res:A.12.13`). All other 11 entries (`res:A.12.1`--`A.12.4`, `A.12.6`, `A.12.7`, `A.12.9`, `A.12.10`, `A.12.12`, `A.12.14`, `A.12.15`) were byte-for-byte identical.
  - Non-ASCII check on `P15_S12.tex`: `0` non-ASCII bytes across the entire file; `0` missing `\cref` targets (`84/84` resolve locally or in `label_index.tsv`); `0` un-prefixed reserved-letter variable violations in any audited entry.
- **Scope audited:** `4` modified/reported entries (`res:A.12.5`, `res:A.12.8`, `res:A.12.11`, `res:A.12.13`).
- **Pre-repair verdict summary:** `2` `EXACT` (`res:A.12.5`, `res:A.12.13`), `2` `DEVIATION` (`res:A.12.8` statement + proof repaired in place; `res:A.12.11` proof fabricated subsection `\S5.2` repaired to `\S5` in place), `0` `WRONG`, `0` `NOT CHECKED`; `1` statement corrected (`res:A.12.8`).
- **Compilation (`P15_S12_stDref`):** `python "E:/Riemann Hypothesis/paper/tex/build_section.py" "E:/Riemann Hypothesis/paper/tex/sections/P15_S12.tex" --name P15_S12_stDref` -> `OK`, `20` pages, `0` undefined control sequences, `0` multiply defined labels, `0` `"Missing character"` lines in `main.log`, `0` non-ASCII bytes, `2` pre-existing overfull boxes `> 10pt` in untouched `res:A.12.3` (lines 31--35) and `res:A.12.9` (lines 131--136), `0` overfull boxes in any edited entry, `64` expected cross-section undefined references.

---

## STATEMENT AUDIT

### 1. `res:A.12.5` (theorem, line 55) — Verdict: `EXACT`

**Title / label / origin / `\Lean`:** `[Galois representations for $\GL_{\mathsf a}$ over CM fields \textup{(}comparison\textup{)}]`, `\label{res:A.12.5}`, `\Origin{C}`, `\Lean{no declaration of the archive (comparison with Theorem~G, \cref{res:P10.S9.R01})}`. All metadata preserved intact and match `label_index.tsv`.

#### Mathematical & Lean verification
- **Stage D edits:** (1) Unfolded the polarisation condition explicitly via `\cref{res:P10.S2.R01}~(b)` ($\pi^c\simeq\pi^\vee\otimes(\chi\circ N_{E/\Ep}\circ\det)$ with $\chi_v(-1)=(-1)^{\mathsf a}$ for every infinite place $v$ of $\Ep$); (2) disambiguated $\WD$ at $w\nmid\ell$ vs $\WD(D_{\mathrm{pst}})$ at $w\mid\ell$ in clause~(ii) (well defined by~(iii) and `\cref{res:A.10.4}`); (3) added verified pages (`501--609`) for BLGGT (2014, Thm.~2.1.1) and full citation for Caraiani (2014, *Algebra & Number Theory* 8, 1597--1646), and restored the missing `IsQpBig` hypothesis ($E_w\cong\Q_\ell$ with $\mathsf a=1$ or $\ell>16\mathsf a^2$) on the tame square-free $N_y=0$ branch above $w\mid\ell$ in the proof's comparison with Theorem~G (`res:P10.S9.R01`).
- **Independent mathematical check:**
  - Polarisation & algebraicity of $\chi$: by Clozel purity (`res:A.12.4`(b)), regular algebraic $\pi$ satisfies $\mathrm{inf}_{\bar\tau}(\pi)=\{w_0-z:z\in\mathrm{inf}_\tau(\pi)\}$ for some $w_0\in\Z$; comparing sums of infinitesimal characters in $\pi^c\simeq\pi^\vee\otimes(\chi\circ N_{E/\Ep}\circ\det)$ forces $\chi_v(x)=\mathrm{sgn}(x)^{\epsilon_v}\abs{x}^{w_0}$ with $w_0\in\Z$, and $\chi_v(-1)=(-1)^{\mathsf a}$ constant across $v\mid\infty$ makes $\chi$ automatically algebraic and satisfies BLGGT's polarisation hypothesis (furthermore, multiplying $\chi$ by $\eta_{E/\Ep}$ leaves $\chi\circ N_{E/\Ep}$ unchanged while flipping $\chi_v(-1)$ uniformly at all $v\mid\infty$).
  - Sign and twist conventions: `DualIsConjBy π (compNorm χ) := Paired (π.twist ψ⁻¹) π conjOp` corresponds exactly to $\pi^c\simeq\pi^\vee\otimes(\chi\circ N_{E/\Ep}\circ\det)$. With geometric local Artin normalisation ($\operatorname{ord}_w(\mathrm{Art}_w(\sigma))=-\deg\sigma$ on arithmetic Frobenius $\sigma$, `res:A.12.6`), twisting $\pi_w$ by $\abs{\det}_w^{(1-\mathsf a)/2}$ multiplies geometric Frobenius eigenvalues by $\mathsf q_w^{(\mathsf a-1)/2}$, matching `res:P10.S2.R01`(c),(d)(4) and `res:P10.S9.R01`(2). Hodge--Tate weights $\HT_\tau=[\frac{\mathsf a-1}{2}-z:z\in\mathrm{inf}_{\iota\circ\tau}(\pi)]$ and $\HT_{\tau c}=[\wt-h:h\in\HT_\tau]$ ($\wt=\mathsf a-1-w_0\in\Z$) match `UpperTheory.GalStar.PropsB` and BLGGT (2014), Thm.~2.1.1 (verified via `search_web`, *Ann. of Math.* (2) 179 (2014), 501--609) together with Caraiani (2014, *Algebra & Number Theory* 8, 1597--1646, verified via `search_web`).
  - Comparison with Theorem~G (`res:P10.S9.R01` / `UpperTheory.GalStar.{Row0b,PropsB,AwayB,AboveB,IsQpBig}`): when $w\mid\ell$, any continuous ring isomorphism $\Q_g\simeq E_w$ forces $g=\ell$, so `IsQpBig w a` reduces cleanly to $E_w\cong\Q_\ell$ with $\mathsf a=1$ or $\ell>16\mathsf a^2$. All clauses match `AwayB` and `AboveB` verbatim.
- **No repairs needed in `res:A.12.5`.**

#### Verbatim `rhq.py` Evidence (Comparison Target)
```lean
[structure] GlobalTheory.ContraPair.PolarizedPair  (Development/AbelianVarietyTheory/Definitions/GaloisGeometry/DualIsConjByOne.lean:53-56, dom=1)
    53| structure PolarizedPair (π : CuspSub L a) (χ : HChar (maximalRealSubfield L)) : Prop where
    54|   sign : ∀ v : InfinitePlace (maximalRealSubfield L), χ.locInf v (-1) = (-1) ^ a
    55|   dual : DualIsConjBy π (GlobalTheory.GalOfCusp.compNorm L χ)

[structure] UpperTheory.GalStar.AboveB  (Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/TypeConditions/WeightsConjBis.lean:39-53, dom=1)
    39| structure AboveB (π : CuspSub E a) (ι : Qbar l ≃+* ℂ) (r : G E Ω →* GL (Fin a) (Qbar l))
    40|     (HT : (E →+* Qbar l) → Multiset ℤ) (P : LocPrime l) {w : HeightOneSpectrum (𝓞 E)} {A : ValuationSubring Ω}
    41|     (h : IsPlaceOver A w) {O : Type} [CommRing O] [Algebra ℤ_[l] O] [TopologicalSpace O]
    42|     (Bw : LocBridge l E Ω (Dec (F := E) A) O) (hj : Pst.Induces Bw) : Prop where
    43|   crys : ∀ σ, π.IsLocComp w σ → SmGL.IsSpherical σ.ρ → IsCrysAt P Bw (r.comp (Dec (F := E) A).subtype) ∧
    44|     IsdRAt P Bw (r.comp (Dec (F := E) A).subtype) ∧
    45|     ∀ (τ : E →+* Qbar l) (LL' : FinExt l) (τ' : ↥Bw.Kw.1 →ₐ[ℚ_[l]] ↥LL'.1), IsInduced Bw τ τ' →
    46|       IsJumpsAt P Bw (r.comp (Dec (F := E) A).subtype) τ (HT τ)
    47|
    48|   nice : ∀ σ, π.IsLocComp w σ → ∀ rc, Rc h rc → ((IsQpBig w a ∧ TmW (rc (algNorm σ)) ∧ Sqf (rc (algNorm σ))) ∨ Tor (rc (algNorm σ))) → (rc (algNorm σ)).mono0 →
    49|     IsdRAt P Bw (r.comp (Dec (F := E) A).subtype) ∧ IsPstAt P Bw (r.comp (Dec (F := E) A).subtype) ∧
    50|     (∀ (τ : E →+* Qbar l) (LL' : FinExt l) (τ' : ↥Bw.Kw.1 →ₐ[ℚ_[l]] ↥LL'.1), IsInduced Bw τ τ' →
    51|       IsJumpsAt P Bw (r.comp (Dec (F := E) A).subtype) τ (HT τ)) ∧
    52|     AwayB (wdAt P ι Bw h hj (r.comp (Dec (F := E) A).subtype)) (rc (algNorm σ))
```

---

### 2. `res:A.12.8` (theorem, line 121) — Verdict: `DEVIATION` (pre-repair; repaired cleanly in place)

**Title / label / origin / `\Lean`:** `[Hida theory and residually reducible modularity lifting \textup{(}attribution\textup{)}]`, `\label{res:A.12.8}`, `\Origin{F}`, `\Lean{UpperTheory.\allowbreak{}V.\allowbreak{}W.\allowbreak{}ModUAlt, UpperTheory.\allowbreak{}V.\allowbreak{}W.\allowbreak{}HidaUAlt, UpperTheory.\allowbreak{}V.\allowbreak{}J.\allowbreak{}ModNAlt, UpperTheory.\allowbreak{}V.\allowbreak{}Pa.\allowbreak{}PfromAut, UpperTheory.\allowbreak{}V.\allowbreak{}Aut.\allowbreak{}ThmS6\_\allowbreak{}s, UpperTheory.\allowbreak{}V.\allowbreak{}Aut.\allowbreak{}ThmS6Core\_\allowbreak{}s}`. All metadata preserved intact and match `label_index.tsv`.

#### Mathematical & Lean verification
- **Stage D edits verified accurate:** Added minimal level $V$ ($S'(V)=S$) and `Large L` on $\cO$; conditioned `RingProps.unr0` on `r.V0ok` (`\cref{res:P12.S8.R18.D1}~(d)`); corrected `PointTheoremBaseObject` to $U_\ell$-regular local ordinary flags $\psi_{v,i}\ne\psi_{v,i'}\chi_\ell|_{D_v}$ with $\mathrm{Wit}_A$; repaired `ArithmeticPointDecomposition` to Speh-type cyclotomic-twist blocks of continuous $\rho'_i$ with Frobenius-ratio bounds when $\mathsf m_i=1$ for all $i$; corrected $\overline{\chi}_\ell^{-1}$ to $\chi_\ell^{-1}$ and removed erroneous "local" from "(local Type~I)" in~(b); and added `\cref{res:P12.S8.R08}` to the proof's attribution pointer.
- **Pre-repair defects found in Stage D text:**
  1. **Missing essential unramifiedness hypothesis in `TwistOk` (part~(a)):** The Stage D text asserted "$J$ stable under finite-order $\ell$-power anticyclotomic twists" unconditionally. In `UpperTheory.V.W.UniversalOrdinaryDeterminantRing.TwistOk` (and `res:P12.S8.R18.D4`(b)(vi)), twist stability holds on good points ONLY for finite-order $\ell$-power anticyclotomic characters $\beta$ **trivial on $I_u$ ($u\in\mathrm{St}$) and on $I_0$** (`(∀ u, V.frame.Iu u ≤ β.ker) → V.frame.I0 ≤ β.ker`). Omitting unramifiedness at $\mathrm{St}\cup\{v_0\}$ makes the claim false whenever $\mathrm{St}\ne\emptyset$ or `r.V0ok` holds, because twisting by a ramified $\ell$-power character destroys the prime-to-$\ell$ Teichm\"uller inertial type at $u\in\mathrm{St}$ (`RingProps.types`) and $v_0$-unramifiedness (`RingProps.unr0`). Also sharpened `Dense` to "good points of every increasing weight Zariski dense in $\operatorname{Spec}(B/J)$" and clarified residual datum $\mathsf r$ (`\cref{res:P12.S8.R18.D1}~(d)` with $\ell$-primary local inertia characters on $\mu_v$ rather than "inertial types").
  2. **Quantifier/binder clash between preamble and part~(b):** The preamble bound $\ell, L, s, V, \cO$ (with `Large L` on $\cO$) and $\mathsf n\ge 1$ globally, after which part~(b) re-quantified `odd prime $\ell$` while reusing `$\cO$` from the preamble. In `ThmS6_s` and `ThmS6Core_s`, part~(b) is completely independent of $(L, s, V, \mathsf n)$ and quantifies over any odd prime $\ell$ and any finite $\Z_\ell$-subalgebra DVR $\cO\subset\Qlbar$ (`c : Coef l`, with no `Large` requirement).
  3. **Imprecise objects in part~(b) (`ThmS6_s` / `ThmS6Core_s`):** Calling the universal complete local framed ordinary deformation ring $(R,\varrho_{\mathrm{univ}})$ a "universal graded deformation ring" conflated $R$ (`IsCO c.O R`) with its weight-graded subalgebra $S_{\mathrm{ring}}(\varrho_{\mathrm{univ}})=\bigoplus_{\nu\in\Z}R_\nu\subset R$ (`Sring c.O u`, `wpart c.O u 0`). Furthermore, `ThmS6_s` quantifies over every $\cO$-algebra homomorphism $\xi\colon S_{\mathrm{ring}}(\varrho_{\mathrm{univ}})\to\Qlbar$ inducing $\varrho$ (`IsPtHom u ξ r`), without assuming a priori that $\varrho$ is a characteristic-$0$ framed point (which follows from finiteness of $R_0$ via `isCharZeroPt_of_isPtHom`), and its conclusion `AutOnAlt K ι (-1)` applies to the **matrix part** $\mathrm{mat}(\varrho|_{G_K})\otimes\chi_\ell^{-1}$ (not the $\mathcal G_3(\Qlbar)$-valued $\varrho|_{G_K}$).
  4. **Proof attribution pointer:** Added `\cref{res:P12.S8.R08c.L4}` alongside `\cref{res:P12.S8.R18,res:P12.S8.R08,res:P12.S8.R08c}`, since `ThmS6_s` (`unitary_lift_of_reduced_core`) is proved in `res:P12.S8.R08c.L4`(b)(i) while `ThmS6Core_s` is `res:P12.S8.R08`(b).
- **Repairs applied cleanly in place (`P15_S12.tex`, lines 121--128).**

#### Verbatim `rhq.py` Evidence
```lean
[def] UpperTheory.V.W.UniversalOrdinaryDeterminantRing.TwistOk  (Development/AutomorphicArithmetic/AutomorphicVarieties/WeilGroupCharacters/ArithmeticPointClassicality.lean:103-108, outside-cone)
   103| def TwistOk : Prop :=
   104|   ∀ (x x' : B.Pt) (h : s.Wt n) (β : V.frame.G₀ →* (Qbar l)ˣ), J ≤ RingHom.ker x → x.Good h →
   105|     IsOpen (β.ker : Set V.frame.G₀) → (∃ k : ℕ, β ^ l ^ k = 1) → β.comp V.frame.conj = β⁻¹ →
   106|     (∀ u, V.frame.Iu u ≤ β.ker) → V.frame.I0 ≤ β.ker →
   107|     x.D.IsTwist β x'.D → (∀ (v : Vl l L) (j : Fin n), x'.psi v j = x.psi v j * β.comp (V.pr.comp (Dec (F := L) (s.A v)).subtype)) → J ≤ RingHom.ker x'

[def] UpperTheory.V.Aut.ThmS6_s  (Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/ThmS6CoreS.lean:17-26, dom=1)
    17| def ThmS6_s : Prop :=
    18|   ∀ (K : Type) [Field K] [NumberField K] [IsCMField K], IsQi K →
    19|   ∀ (Ω : Type) [Field Ω] [CharZero Ω] [IsAlgClosure ℚ Ω] (l : ℕ) [Fact l.Prime] (ι : Qbar l ≃+* ℂ) (c : Coef l)
    20|     (N : ℕ) [NeZero N] (e : ℕ) (ψ : DirichletCharacter c.O N) (o₁ : ℕ), HostData l e ψ o₁ →
    21|   ∀ (S : Finset Pl) (A : S → ValuationSubring Ω) (F : Frame c.O (G ℚ Ω) (Gam Ω S) S), IsHostFrame Ω c e ψ S A F →
    22|   ∃ g₁ : Gam Ω S, F.Marked g₁ ∧
    23|     ∀ (R : Type) [CommRing R] [Algebra c.O R] [IsCO c.O R] (u : Gam Ω S →* GG 3 R), F.IsUniv g₁ u →
    24|       Module.Finite c.O (wpart c.O u 0) ∧
    25|       ∀ (ξ : Sring c.O u →ₐ[c.O] PadicAlgCl l) (r : Gam Ω S →* GG 3 (PadicAlgCl l)), IsPtHom u ξ r → TypeI F.η r →
    26|         _root_.UpperTheory.V.Aut.BPrime_s K ι fun s => (r (toGS Ω _ s)).mat

[def] UpperTheory.V.Af.AutOnAlt  (Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/AfBridge.lean:13-16, dom=1)
    13| def AutOnAlt (K : Type) [Field K] [NumberField K] [IsCMField K] (ι : Qbar l ≃+* ℂ) (j : ℤ)
    14|     (a : G ℚ Ω → Matrix (Fin n) (Fin n) (Qbar l)) : Prop :=
    15|   ∃ (_ : Algebra K Ω) (_ : IsScalarTower ℚ K Ω) (ρ : G K Ω →* GL (Fin n) (Qbar l)),
    16|     (∀ s : G K Ω, (ρ s : Matrix (Fin n) (Fin n) (Qbar l)) = a (s.restrictScalars ℚ)) ∧ _root_.UpperTheory.V.Z.Win.IsAutCsdA ι (tw ρ (cycBar K Ω l ^ j))
```

---

### 3. `res:A.12.11` (theorem, line 157) — Verdict: `DEVIATION` (pre-repair; proof citation repaired cleanly in place)

**Title / label / origin / `\Lean`:** `[Weak descent from $\GL_{\mathsf n}$ to the definite unitary group in every rank]`, `\label{res:A.12.11}`, `\Origin{C}`, `\Lean{UpperTheory.\allowbreak{}Gal.\allowbreak{}Desc.\allowbreak{}WeakAll, UpperTheory.\allowbreak{}Gal.\allowbreak{}Desc.\allowbreak{}weakAll, UpperTheory.\allowbreak{}V.\allowbreak{}Z.\allowbreak{}Tf.\allowbreak{}GlobalTraceComparison.\allowbreak{}RunTh, UpperTheory.\allowbreak{}V.\allowbreak{}Z.\allowbreak{}Tf.\allowbreak{}GaloisFromTraceFormula.\allowbreak{}runTh}`. All metadata preserved intact and match `label_index.tsv`.

#### Mathematical & Lean verification
- **Statement (line 158): `EXACT`.** Matches `UpperTheory.Gal.Desc.WeakAll` (`GlobalTheory.BCT.Unr E`, `1 ≤ n`, `IsRegAlg`, `DualIsConj`, spherical at every non-split finite place; conclusion `IsAutRepU`, `IsUnramU` at every non-split finite place, and cofinitely many split finite places with a matching Satake multiset), `res:P10.S8.R11` Step~1, and `res:A.12.2`(b) (for $2\le\mathsf n\le 4$, since every place of $S$ in `res:A.12.2`(b) splits, making all non-split places unramified). Independently verified mathematically:
  - $E/\Ep$ everywhere finitely unramified forces $\eta_{E/\Ep,v}(-1)=1$ at all finite $v$ (even in residue characteristic~$2$, since every local unit is a norm from an unramified quadratic extension) and $\eta_{E/\Ep,v}(-1)=-1$ at all $v\mid\infty$, whence $[\Ep:\Q]$ is even (in particular $[\Ep:\Q]\ge 2$).
  - At every inert finite place $w$, $\det(1_{\mathsf n})=1\in\cO_{\Ep_{w^+}}^\times$ is a norm from $E_w^\times$, so $U(1_{\mathsf n})$ is quasi-split at all finite places; moreover, the standard hermitian group scheme $\underline{U}(1_{\mathsf n})$ over $\cO_{\Ep_{w^+}}$ is smooth reductive even in residue characteristic~$2$ (the tangent space $\mathrm{Herm}_{\mathsf n}(k_w/k_{w^+})$ has $k_{w^+}$-dimension $\mathsf n^2$ and $1_{\mathsf n}$ is isometric over $\cO_{E_w}$ to the split antidiagonal form), so $U(\mathsf n)(\cO_{\Ep_{w^+}})$ is genuinely hyperspecial at every inert finite place.
- **Pre-repair deviation found in Proof (line 162):** The Stage D edit wrote `\S5.2, Th\'eor\`eme~5.4` for J.-P.~Labesse, *Changement de base CM et s\'eries discr\`etes* (2011, Vol.~1, pp.~429--470). Direct verification against Labesse's text on `imj-prg.fr` shows that Section~5 numbers its statements sequentially as `Théorème 5.1`, `Remarque 5.2` (explicitly noting the assumption $[F:\Q]\ge 2$), `Corollaire 5.3` (base change $U\to\GL_n$), and `Théorème 5.4` (descent of $\theta$-invariant cohomological cuspidal representations of $G_n$). Thus `5.2` is `Remarque 5.2`, NOT a subsection `\S5.2` containing `Théorème 5.4`.
- **Repair applied in place (`P15_S12.tex`, line 162):** Replaced `\S5.2, Th\'eor\`eme~5.4` with `\S5, Th\'eor\`eme~5.4` and added a brief parenthetical verifying that $E/\Ep$ everywhere finitely unramified forces $[\Ep:\Q]$ even, hence $[\Ep:\Q]\ge 2$ as assumed in Labesse's `\S5`.

#### Verbatim `rhq.py` Evidence
```lean
[def] UpperTheory.Gal.Desc.WeakAll  (Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/BaseChangeDescent/Strong.lean:18-23, dom=1)
    18| def WeakAll : Prop := ∀ (E : Type) [Field E] [NumberField E] [IsCMField E], GlobalTheory.BCT.Unr E → ∀ n : ℕ, 1 ≤ n → ∀ π : CuspSub E n,
    19|   (CG.mk π).IsRegAlg → GlobalTheory.ContraPair.DualIsConj π → (∀ w, ¬ IsSplitAt w → ∃ B, (CG.mk π).HasSat w B) →
    20|     ∃ σ : Submodule ℂ (UA E n → ℂ), IsAutRepU σ ∧ (∀ w : HeightOneSpectrum (𝓞 E), ¬ IsSplitAt w → IsUnramU σ w) ∧
    21|       ∀ᶠ w : HeightOneSpectrum (𝓞 E) in cofinite, IsSplitAt w → ∃ (τ : SmIrr (GL (Fin n) (w.adicCompletion E))) (B : Multiset ℂˣ),
    22|         IsCompAlong σ (locU n w) ((cLoc w).comp (locU n w).subtype) τ.ρ ∧ HasSatGL w τ.ρ B ∧ (CG.mk π).HasSat w B

[theorem] UpperTheory.Gal.Desc.weakAll  (Development/AutomorphicArithmetic/Foundations/GaloisRepresentations/BaseChangeDescent/BcBackOffT.lean:26-27, dom=2)
    26| theorem weakAll : WeakAll := weakAll_of SR.splitRigid (GaloisFromTraceFormula.partNorm GaloisFromTraceFormula.absInf) GOne.unitOf GaloisFromTraceFormula.runTh
```

---

### 4. `res:A.12.13` (theorem, line 175) — Verdict: `EXACT`

**Title / label / origin / `\Lean`:** `[M\oe glin--Waldspurger: the discrete spectrum of $\GL_{\mathsf N}$]`, `\label{res:A.12.13}`, `\Origin{C}`, `\Lean{UpperTheory.\allowbreak{}BaseChangeIdentities.\allowbreak{}AscComp, UpperTheory.\allowbreak{}BaseChangeIdentities.\allowbreak{}ascComp}`. All metadata preserved intact and match `label_index.tsv`.

#### Mathematical & Lean verification
- **Stage D edit:** Strengthened part~(c) to state existence of irreducible smooth local components of $V$ and $P$ at every finite place $w$ (`HasSpehComp.exLoc`) and upgraded the unramified Satake statement to the exact biconditional ($\mathrm{Speh}(P_w,\mathsf d)$ is unramified $\iff P_w$ is unramified, with Satake multiset $\biguplus_{\mathsf c=0}^{\mathsf d-1}[\mathsf q_w^{(\mathsf d-1)/2-\mathsf c}\beta:\beta\in S]$), matching `GlobalTheory.SatInd.exists_sat_of_isSpeh` and `res:P10.S8.R11` Step~2.
- **Independent mathematical & Lean verification:**
  - Induction exponent sign: on the standard parabolic $P$ with Levi $\GL_{\mathsf a}^{\mathsf d}$, $\delta_P^{1/2}(\mathrm{diag}(g_0,\dots,g_{\mathsf d-1}))=\prod_{i=0}^{\mathsf d-1}\abs{\det g_i}^{\mathsf a((\mathsf d-1)/2-i)}$. Since `indForms` is unnormalised induction, the twist exponent $-\mathrm{spehExp}(\mathsf d,i)+\mathsf a\,\mathrm{spehExp}(\mathsf d,i)$ in `PositivityTheory.Rg.Rs.AscEmb` equals normalised parabolic induction of $\bigotimes_{\mathsf c=0}^{\mathsf d-1}P\abs{\det}^{\mathsf c-(\mathsf d-1)/2}$ (increasing exponents, dual to the decreasing Eisenstein residue point $(\frac{\mathsf d-1}{2},\dots,-\frac{\mathsf d-1}{2})$).
  - Unramified biconditional & Satake multiset: because $P$ is normalised cuspidal, $P_w$ is generic and satisfies the Jacquet--Shalika bound $\mathsf q_w^{-1/2}<\abs{\beta}<\mathsf q_w^{1/2}$ when spherical (`res:A.7.2`(a),(b)(ii)), so spherical $P_w$ is an irreducible unramified principal series $\chi_1\times\dots\times\chi_{\mathsf a}$ with exponents in $(-1/2,1/2)$; the exponents of $\prod_{\mathsf c=0}^{\mathsf d-1}P_w\abs{\det}_w^{(\mathsf d-1)/2-\mathsf c}$ are then non-increasing across $\mathsf c$, so its cosocle $\mathrm{Speh}(P_w,\mathsf d)$ is the Langlands quotient and hence the unique spherical subquotient. Conversely, exactness of $K_0$-invariants and Iwasawa decomposition show $\mathrm{Speh}(P_w,\mathsf d)$ spherical $\implies P_w$ spherical (`exists_sat_of_isSpeh`). Twisting by $\abs{\det}_w^{(\mathsf d-1)/2-\mathsf c}$ multiplies Satake parameters by $\mathsf q_w^{\mathsf c-(\mathsf d-1)/2}$, which under $\mathsf c\mapsto\mathsf d-1-\mathsf c$ gives $\biguplus_{\mathsf c=0}^{\mathsf d-1}[\mathsf q_w^{(\mathsf d-1)/2-\mathsf c}\beta:\beta\in S]$.
  - Infinitesimal character $\biguplus_{\mathsf c=0}^{\mathsf d-1}(\mathrm{inf}_\tau(P)+\frac{\mathsf d-1}{2}-\mathsf c)$ matches `GlobalTheory.SphGal.spehInf`. M\oe glin--Waldspurger (*Ann. Sci. Éc. Norm. Supér.* (4) 22 (1989), 605--674) verified via `search_web`.
- **No repairs needed in `res:A.12.13`.**

#### Verbatim `rhq.py` Evidence
```lean
[def] UpperTheory.BaseChangeIdentities.AscComp  (Development/AutomorphicArithmetic/Foundations/BaseChangeIdentities/Narrow.lean:36-42, dom=1)
    36| def AscComp : Prop :=
    37|   ∀ (E : Type) [Field E] [NumberField E] [IsTotallyComplex E] (N : ℕ), 1 ≤ N →
    38|     (∀ (a : ℕ) (π : CuspSub E a), a = N → IsNormalised π →
    39|       ∃ V : Submodule ℂ (Sm E N), IsDiscrete V ∧ AscEmb V π 1) ∧
    40|     ∀ V : Submodule ℂ (Sm E N), IsDiscrete V → ∀ (a d : ℕ) (π : CuspSub E a),
    41|       IsNormalised π → AscEmb V π d → HasSpehComp V π d

[structure] GlobalTheory.DiscSpec.HasSpehComp  (Development/AbelianVarietyTheory/PublishedTheorems/GaloisCohomology₂/IsNormalisedOfIsDiscrete.lean:66-71, dom=1)
    66| structure HasSpehComp (V : Submodule ℂ (Sm E N)) (π : CuspSub E a) (d : ℕ) : Prop where
    67|   exLoc : ∀ w, ∃ σ σ', π.IsLocComp w σ ∧ IsLocCompGL V w σ'
    68|   loc : ∀ w σ σ', π.IsLocComp w σ → IsLocCompGL V w σ' →
    69|     GlobalTheory.LocGL.IsSpeh (GlobalTheory.LocGL.IrrGL.of σ.ρ σ.smooth σ.irred) d σ'.ρ
    70|   inf : ∀ τ, ∃ m, π.HasInfChar τ m ∧ HasInfCharGL V τ (GlobalTheory.SphGal.spehInf d m)

[theorem] GlobalTheory.SatInd.exists_sat_of_isSpeh  (Development/AbelianVarietyTheory/Proofs/InertiaEigenvalues/SatakeParameterSphericalProductSpehQuotients.lean:574-609, dom=3)
   574| theorem exists_sat_of_isSpeh {a d : ℕ} (hd : 1 ≤ d) {ρ : Representation ℂ (GL (Fin a) (w.adicCompletion E)) V}
   575|     (hs : IsSmooth ρ) (hi : ρ.IsIrreducible) {σ : Representation ℂ (GL (Fin n) (w.adicCompletion E)) W}
   576|     (hσ : IsSpeh (IrrGL.of ρ hs hi) d σ) {B : Multiset ℂˣ} (hB : HasSatGL w σ B) :
   577|     ∃ S, HasSatGL w ρ S ∧ ∑ k : Fin d, S.map (fun z : ℂˣ => (z : ℂ) * (qV E w : ℂ) ^ (((d : ℂ) - 1) / 2 - (k : ℕ))) =
   578|       B.map (fun z : ℂˣ => (z : ℂ)) := by
```

---

## CHANGED OR ADDED RESULTS

- **Changed or added by this referee:**
  - `res:A.12.8` (statement and proof, lines 121--128: moved `(a)`-specific quantifiers out of the shared preamble to eliminate the binder clash with `(b)` and spurious `Large L` requirement on `(b)`; restored the missing hypothesis "unramified at $\mathrm{St}\cup\{v_0\}$" and "on good points" in `TwistOk` and sharpened `Dense` and residual datum description in `(a)`; replaced "universal graded deformation ring" / $\varrho|_{G_K}\otimes\chi_\ell^{-1}$ with the exact complete local framed ordinary ring $(R,\varrho_{\mathrm{univ}})$, weight-graded subalgebra $S_{\mathrm{ring}}(\varrho_{\mathrm{univ}})$, and matrix part $\mathrm{mat}(\varrho|_{G_K})\otimes\chi_\ell^{-1}$ in `(b)`; added `\cref{res:P12.S8.R08c.L4}` to the proof's attribution pointer).
  - `res:A.12.11` (proof only, line 162: corrected fabricated subsection `\S5.2, Th\'eor\`eme~5.4` in Labesse 2011 to `\S5, Th\'eor\`eme~5.4`, noting that $E/\Ep$ everywhere finitely unramified forces $[\Ep:\Q]$ even and hence $[\Ep:\Q]\ge 2$).
- **Total Stage D changed or added results (Stage D + referee):**
  - `res:A.12.5`
  - `res:A.12.8`
  - `res:A.12.11`
  - `res:A.12.13`
