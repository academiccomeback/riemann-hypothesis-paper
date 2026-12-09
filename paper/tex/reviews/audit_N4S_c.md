# Statement audit, batch N4S_c (9 Dec 2026)

Files: `sections/P10_S4_c.tex`, `sections/P10_S5_d.tex`, `sections/P10_S6_c.tex`, `sections/P10_S7_a.tex`.
2 Dec baseline: `build/before_stageB/`. Scratch notes (blind Lean readings written before the printed statements were read, and the diff scripts): `build/scratch_audit_N4S_c/`.

## 1. Statement audit (scope: 4 results)

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| res:P10.S4.R13.L2 | `UpperTheory.Ru.crystallineComparison.wZero` (`WZero`) | EXACT (a correctly proved stronger form in one respect) | (a) The Lean gives only `∃ N`; the printed statement adds "any N_0 >= 0 with (M_0+1)^{M_0} <= q^{N_0} works". This is proved: `wzLocal` takes an arbitrary `N` with exactly this hypothesis `hN`, and the proof of `wZero` uses `N` only through it. (b) F and rho are morphisms of functors on Test_l, where the Lean has functors on all of `PAlg l`. They are determined objectwise by the Frobenius and Witt-reduction formulas, and the conclusion (`TZero`) only evaluates them on test algebras, so nothing is lost (`IsFr` and `IsRd` are used only on test algebras in `wzLocal`). (c) Part (b) is `siteAnn` applied to (a); this was checked against `SiteAnn`. | none |
| res:P10.S5.R16.L4 | `UpperTheory.Gal.Int.Geo.Pl.siteEx_holds` (`SiteEx`) | EXACT | (a) = `SiteEx` together with `SiteTriv`. The congruence-site notion of the preamble matches `Site` (`AtPrime`, `LevAt`, `IsLev`, `mem`). "Stabilises" matches `Stab`, "free" matches `Free`, condition (i) of R18 matches `Off`. "a >= 1" is implied by `Setup.facts.pos`. (b) = `MemEx`; the extra clause "is a T_{w,i}-element" is `TjOK` (proved, `tjOK_of`). (c) = `GoodOf` and `CongOf` (`Deck`, `IsTM`); the root identity is `RootsAlg` (`pRootsAlg_of`), with `heckePol`, `rootPol`, `algSat` matching. | none |
| res:P10.S6.R09 | `UpperTheory.Gal.Int.Div.divAll_holds` (`DivAll`) | EXACT (stronger form: uniqueness) | "unique up to isomorphism among ... satisfying (D)" is not part of `DivAll`. It is `DivUniq` (proved, `divUniq_of`), which `divAll_holds` uses, so this is a correctly proved stronger form. In (ii) and (iii) the hypothesis "w divides l" restricts the Lean clauses (2) and (3), which have no such hypothesis. The dropped cases are vacuous: `Pst.Induces Bw` (x ∈ A ↔ ‖j x‖ ≤ 1) is impossible for a place A over w not dividing l, because l is a unit in A while ‖j(l^{-1})‖ > 1. So `CrysAt`, `JumpsOcc`, `CrysDRU`, `PhiKilled` and `PhiPol` all hold trivially there. "N >= 1" in (B1)/(B2) is forced by `HTRichEx` (a jump set of size a >= 1). | none |
| res:P10.S7.R04.L5 | `GlobalTheory.T.eigenvector_small_sub_finite_eigen_approx_inequality` | EXACT | (a) is the Lean statement word for word. (b) = `Loc.frame` (the per-j "IntW or IntL" alternative, with its hypotheses discharged by `denomBdd_holds`, `rhoBound_holds`, `latFacts_holds`, `levelEx_holds` in `stepSt_of_ex`) and `FrameW`. P_iota(u) = `OverPair`, the bound matches `IntL`/`wtSizeOver` and `IntW`/`wtSize`, and `DenomLe` matches. (c) = `ToPolyX` (`Dense`, `ActsBy`, `OfType`, `PolyApprox`). The restriction "lambda as in (b)" (compatible with duality) drops only lambdas for which no irreducible U is of type (lambda, K). | none |

No statement was changed, so there is no Ledger remark.

### Lean of the first roots (pasted from `rhq.py`)

`WZero` (TestFacts.lean:107-115):
```
def WZero : Prop := ∀ (l : ℕ) [Fact l.Prime] (f n : ℕ) (O : Type) [CommRing O] [IsDomain O] [IsDiscreteValuationRing O] (ϖ : O),
  Irreducible ϖ → (l : O) ≠ 0 → ¬ IsUnit (l : O) → ∀ (Y : Scheme.{0}) (q : Y ⟶ Spec (CommRingCat.of O)), Smooth q → QuasiCompact q →
  AffFin Y → 0 < f → ∀ (T : Fin (n + 1) → Corr l Y) (hr : ∀ j, (T j).r ≫ q = (T j).p ≫ q), PtId l (l ^ f) n (fn q ϖ) T →
  ∀ (κ : O →+* OC l) (g : O →+* Qo l), g ϖ = 0 → ∀ (m : ℕ) (F : PQ q g ⟶ PQ q g) (ρ : PX q κ ⟶ PQ q g), IsFr f F → IsRd m ρ →
  (∀ x, g x ^ l ^ f = g x) → ∀ D : WDat l T, ∃ N : ℕ,
    TZero (I := Σ j : Fin (n + 1), Fin (T j).d) (fun x => (-1) ^ (x.1 : ℕ) * ((l ^ f) ^ ((x.1 : ℕ).choose 2) : ℕ))
      fun x => pxMap (p := D.π ≫ q) κ (D.s x.1 x.2 ≫ (T x.1).r)
        (by rw [Category.assoc, hr, ← Category.assoc, D.hs]) ≫ ρ ≫ itE F (n - x.1 + N)
```
The value of N in the proof, and the general-N lemma:
```
   303|   refine ⟨((∑ j, wEv (l ^ f) j * (T j).d) + 1) ^ (∑ j, wEv (l ^ f) j * (T j).d), ?_⟩
   257|     (N : ℕ) (hN : ((∑ j, wEv (l ^ f) j * (T j).d) + 1) ^ (∑ j, wEv (l ^ f) j * (T j).d) ≤ (l ^ f) ^ N)
```

`SiteEx` (PrimeProj.lean:220-226):
```
def SiteEx : Prop := ∀ (E : Type) [Field E] [NumberField E] [IsCMField E] (A : Arith E) (n p : ℕ) [Fact p.Prime] (S : Setup A n p) (F : Frame S)
    (x : E) (U : Submodule ℂ (UA E n → ℂ)) (w₀ : Plc E) (Up : Plc E → Prop) (V : Vec x U w₀ Up),
    Gen A x → Off V p → ∀ (Q : Finset (Plc E)) (q : Plc E → ℕ),
    (∀ w ∈ Q, (q w).Prime ∧ q w ≠ p ∧ A.Good (q w) ∧ (q w : 𝓞 E) ∈ w.asIdeal ∧ Free V w ∧ ∀ w' ∈ Q, q w = q w' → SameK x w w') →
    ∀ c : ℕ, 0 < c → c.Coprime p → ∃ (N : Lv p) (σ : ∀ w ∈ Q, Site S N w), c ∣ N.1 ∧ (∀ k ∈ S.L.KN N.1, Stab F V k) ∧
      (∀ w hw, (q w) ∣ N.1 ∧ (σ w hw).q = q w ∧ ∀ k ∈ (σ w hw).K₀, Stab F V k) ∧ ∀ w hw w' hw', (σ w hw).Compat (σ w' hw')
```

`DivAll` (InsideRefl.lean:107-117) and `DivUniq` (PhiOfDivOf.lean:137-141):
```
def DivAll : Prop :=
  ∀ (E Ω : Type) [Field E] [NumberField E] [IsCMField E] [Field Ω] [Algebra E Ω] [IsAlgClosure E Ω] (l : ℕ) [Fact l.Prime] (ι : Qbar l ≃+* ℂ) (a : ℕ), 1 ≤ a →
    ∀ d : ℕ, ImQ E d → ∀ U : Submodule ℂ (UA E a → ℂ), IsAutRepU U →
    (∃ (dd : ℕ) (ρ : G E Ω →* GL (Fin dd) (Qbar l)), VBase ι d U ρ) →
    ∃ r : G E Ω →* GL (Fin a) (Qbar l), IsDivRep ι d U r ∧
      ∀ (dd : ℕ) (ρ : G E Ω →* GL (Fin dd) (Qbar l)), VBase ι d U ρ → ∀ w : HeightOneSpectrum (𝓞 E),
        (IsSplitAt w → ((l : ℕ) : 𝓞 E) ∉ w.asIdeal → ∀ B, SatU U w B → GenericMul B → ESAt ι ρ w (algSat a (normV w) B) →
          FrobEig ι r w (algSat a (normV w) B)) ∧
        (CrysAt ρ w → JumpsOcc U ι ρ w → CrysDRU U ι r w) ∧
        (IsSplitAt w → ∀ B, SatU U w B → GenericMul B → PhiKilled ι ρ w a B → CrysAt r w ∧ PhiPol ι r w B)
def DivUniq : Prop :=
  ∀ (E Ω : Type) [Field E] [NumberField E] [IsCMField E] [Field Ω] [Algebra E Ω] [IsAlgClosure E Ω] (l : ℕ) [Fact l.Prime] (ι : Qbar l ≃+* ℂ) (a d : ℕ), ImQ E d →
    ∀ U : Submodule ℂ (UA E a → ℂ), IsAutRepU U → ∀ (r r' : G E Ω →* GL (Fin a) (Qbar l)),
    IsDivRep ι d U r → IsDivRep ι d U r' → RepIso r r'
```
`Pst.Induces` (the reason the w not dividing l cases are vacuous):
```
   108| def Induces : Prop := ∀ x, x ∈ A ↔ ‖Bw.j x‖ ≤ 1
```

`eigenvector_small_sub_finite_eigen_approx_inequality`:
```
theorem _root_.GlobalTheory.T.eigenvector_small_sub_finite_eigen_approx_inequality : ∀ (l : ℕ) [Fact l.Prime] (ι : Qbar l ≃+* ℂ) (V X J I : Type) [AddCommGroup V] [Module ℂ V] [Fintype I] (T : J → Module.End ℂ V) (ev : X → V →ₗ[ℂ] ℂ), (∀ (v : V) (R : ℝ), (∀ x, ‖ι.symm (ev x v)‖ ≤ R) → ∀ j x, ‖ι.symm (ev x (T j v))‖ ≤ R) → ∀ (v₀ : V) (θ : J → ℂ) (x₀ : X), (∀ j, T j v₀ = θ j • v₀) → ‖ι.symm (ev x₀ v₀)‖ = 1 → ∀ (v : I → V) (η : I → J → ℂ), (∀ i j, T j (v i) = η i j • v i) → ∀ ε : ℝ, (∀ x, ‖ι.symm (ev x (v₀ + ∑ i, v i))‖ ≤ ε) → ∃ (s : Finset (J → Qbar l)) (c : (J → Qbar l) → Qbar l), (∀ z ∈ s, ∃ i, z = fun j => ι.symm (η i j)) ∧ ∀ P : MvPolynomial J ℤ, ‖MvPolynomial.aeval (fun j => ι.symm (θ j)) P - ∑ z ∈ s, c z * MvPolynomial.aeval z P‖ ≤ ε
```

## 2. Proof-level check (23 listed proofs)

Method: for each result, a sentence-level diff of its block against the 2 Dec file. Every `\LeanRef` and `\Lean` name in the four files was checked to exist in the declaration index (P10_S4_c 132 names, P10_S5_d 108, P10_S6_c 58, P10_S7_a 160; none missing). For new pointers, the statement was read with `sig`/`src`. New Appendix A citations were checked against the entry text.

| result | changed passage | outcome |
|---|---|---|
| P10.S4.R13.L5 | Step 5 (Newton step in T = S^nat_m), (c) local splitting of S[1/varpi], integral closedness, root extraction, (d) standard-etale section | correct; checked line by line (`step_comp`, `int_closed`, `pow_dvd`, `loc_aic`, `split_pt` say what the sentences say) |
| P10.S4.R13.L1 | (b) surjectivity of pi_* by splitting finite etale covers over U_g(A) and integrality; (c) quotient additivity, empty cover | correct (`wEx`, `wTrans` = `TTrans` incl. surjectivity) |
| P10.S4.R13.L3 | `resEx` pointer; rewritten derivation of (ii); `quasiCompact_of_proj`, `affFin_of`, `top`/`final` | the mathematics agrees with `absInvOf` (a = a' + F.e + f N' u, u = b' + u). **Repaired**: the rewritten sentence reused the letter N (N = f N_1) next to the lemma's N (= N_0 + N_1), and the letter e (exponent of (C2)) next to the comparison map e(v_k). The exponent is renamed e_0 and the clash is explained. |
| P10.S4.R13.L4 | finite-support degree bound; A_{j,i} = tr o r^*, citation res:A.10.1 (e)(ii), `heckeCl` | correct (`HeckeCl` gives exactly IsHk and h_gamma o pi^* = m pi^* o A) |
| P10.S4.R13 | descent of rho_0 to L via a left inverse; D_st exactness remark; Step 3 Weil action on D_pst | correct. **Repaired**: the new matrix of b was called M while the same proof uses M for the nilpotency exponent (H^M = 0) and M_{d_rho}(L) for the matrix ring; it is renamed P_b, P_b^+. |
| P10.S4.R14 | clopen extension (`clopenExt`), `coverCut`, `Cut.resEx`, the restriction argument for good covers and congruence data, res:A.10.8 (a) | correct; the pointers' statements match |
| P10.S5.R18.L1 | r_0 not in p_u | correct |
| P10.S5.R18.L2 | (a) rebuilt via the left-regular representation and the quotient S/T; (b) Sylvester change of variables; (c) centraliser at p, Kottwitz stabilisers | mathematics correct. **Repaired**: "equals 0 by totality" relied silently on the Lean convention that a finite-support sum with infinite support is 0. The sentence now states the convention and points to `GlobalTheory.LKCount.pointSum` (a `∑ᶠ`; `pointSum_zero` uses `finsum_of_infinite_support`). |
| P10.S5.R18.L3 | `iwInvT` left-invertibility; tau in the subgroup generated by loc_w(t_w); lift g_0 | correct (`iwInvT`: antitone torus element, left inverse in the Iwahori Hecke algebra) |
| P10.S5.R18.L4 | k_i >= 1 | correct |
| P10.S5.R18 | commutation of psi_j; Step 3 eigenform and eigenvalue; weight identity for every definite B; Step 4 splitting; finiteness of F_def(G) | correct (`FinCls_holds` = `Finite (DFCls S.G)`; res:A.4.3 (d) is the Hasse principle for hermitian forms) |
| P10.S5.R16.L1 | explicit (t_A, n_A, f_0); delta_A = +-(2 omega - t_A) t | correct (both cases checked, including the 2-adic case d_0 = 7 mod 8) |
| P10.S5.R16.L2 | local solution of s_A(q(a0,a1)+q(a2,a3)) = 1 at good, almost all and finitely many places | correct (res:A.4.3 (b): five-variable forms are isotropic at finite places) |
| P10.S5.R16.L3 | zeta defined explicitly; f_U by averaging; Phi by simultaneous eigenvector; kappa | mathematics correct (psi(k) = prod phi(k)^{m_kappa(phi)} verified against the preamble's m_kappa). **Repaired**: "psi^{-1} vanishes on the open subgroup" (a character does not vanish) now reads "psi is trivial on ..., since psi(y)Phi(g) = Phi(g zeta(y)) = Phi(g)". |
| P10.S5.R16 | deck elements of K_0(sigma') lie in K(r_0); kappa unramified on H and C; satCard | correct |
| P10.S6.R10 | inverse transpose and Jacquet modules; Satake at u^c; conjugate weight at tau-bar | correct |
| P10.S6.R11 | sub-part citations R08 (a)/(b), R19 (3)(a)/(b), R19.L1 (a), R02 Step 1 | correct (sub-parts exist and say this) |
| P10.S7.R01 | injectivity Z/l^m -> R/l^m R; citation res:A.7.1 instead of res:P10.S1.R03 | correct (the injectivity argument holds in any char-0 domain where l is not a unit). Minor: "see Section 1" is a vague pointer; not changed. |
| P10.S7.R04.L3 | Macdonald formula, density D, Plancherel inversion, local L^2 identity | correct (the Macdonald factor cancels exactly against h_t((sigma zeta)^{-1}); the choice of c giving m_lambda > 0 was checked in both cases; Cauchy mean value; the identity m^2 n! sum abs(H)^2 = v_n int abs(p_k)^2 D) |
| P10.S7.R04.L4 | semisimplicity justification; (1+X)^l estimate | correct |
| P10.S7.R06.L1 | T subset of Z_1 | correct |
| P10.S7.R06.L2 | (det h)^{-1} - 1 step | correct |
| P10.S7.R06 | eigenvector computation for F'_{U'} | correct |

The changed proofs of the four statement-scope results (P10.S4.R13.L2, P10.S5.R16.L4, P10.S6.R09, P10.S7.R04.L5) were also read against the Lean. No fault was found: the `charts_of` cover argument, the rewritten matching-idempotent induction (Gauss-lemma step included), the `detWD` period-matrix argument, `unrGeom`, and the `rho_le`/`sum_le_loc`/`sum_le_all` bounds were all checked.

## 3. Outside the edit scope (reported, not changed)

* `sections/P10_S5_c.tex`, the definition of term(P; K_f, f, r, K', phi) (unlabelled preamble before res:P10.S5.R11.L5, about line 70). The sum over double cosets is printed with no convention for infinite support. The Lean (`GlobalTheory.LKMid.Pair.term` -> `termAt` -> `GlobalTheory.LKCount.pointSum`) is a finite-support sum `∑ᶠ`, which is 0 on infinite support, and it divides by `Nat.card stab` (0 inverse = 0 if a stabiliser is infinite). The definition should state both conventions: this is fault (a), a Lean totality convention carried silently.
* `sections/P10_S7_a.tex`, about line 68: the definition of "level away from w_0" was changed after 2 Dec. It is not a result in this batch and was not checked against the Lean.

## 4. Builds

`build_section.py` was run on both edited files: P10_S4_c_audit4 (23 pages) and P10_S5_d_audit4 (28 pages). Each had 0 undefined control sequences and 0 multiply defined labels; the only undefined references are to other files.
