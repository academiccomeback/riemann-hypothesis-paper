# Statement audit W2B6_e (2 Dec 2026)

Files: `sections/P6_S9_a.tex`, `sections/P6_S9_c.tex`, `sections/P6_S10_a.tex`.
Scope: the 16 results listed for this batch (changed or added by the second closing pass, or corrected by audit_FA6_07), as they stand in the files.
Method: for each result the printed statement was compared with the first Lean root named in its `\Lean` line (`rhq.py sig/src`), with every structure and predicate of that root unfolded (listed in the details); further roots of the `\Lean` line were read where the printed statement has several parts.

## Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| res:P6.S9.R01.L8 | GlobalTheory.T.torsionTranslate_theta_jets_denominator_bound | DEVIATION (weaker, deliberate) | printed statement is the special case $p\nmid\mathsf N_0$, and $d\equiv2\pmod3$ if $p=3$, of the Lean root (which has neither restriction) | nothing (see details: the restriction is the announced design; the full statement is (I4$^\circ$), stated and ledgered outside this lemma) |
| res:P6.S9.R01.L9 | GlobalTheory.NormSum.VacMove.exists_scalar | EXACT (correctly proved stronger form: uniqueness of $c(g,h)$ from `VacuumScalar.lattice_facts`; (b) is `VacuumScalar.scalar_mul`) | -- | -- |
| res:P6.S9.R01.L10 | GlobalTheory.T.unitaryHeckeCharacter_values | EXACT (Lean is stated for every `HeckeU`; (Ch) lists exactly the fields of `HeckeU`) | -- | -- |
| res:P6.S9.R01.L11 | GlobalTheory.T.vacuum_under_adelic_pair_modulus_one | EXACT (the Lean `∃ c` is the unique $c(g,h)$ of L9) | -- | -- |
| res:P6.S9.R02.rem | GlobalTheory.NormSum.ArchSt | EXACT | -- | -- |
| res:P6.S9.R06a.L1 | GlobalTheory.log_add_rpow_mul_log_pow_le_rpow | EXACT (correctly proved stronger form: (a) has independent $\lambda_0,\lambda_2$ where Lean has one $C$; (b) is `scale_poly_comparison` verbatim) | -- | -- |
| res:P6.S9.R07.L4 | GlobalTheory.RowTestFromClaims.sum_gE | EXACT (bundles (M2) = `sum_gE`, (M1) = `models_HE` + definitions of `psiK`/`ConvK`, (M3) = `LiftGroupEquiv.th_thG_act` first conjunct and the typing of `jX`, `Th`) | -- | -- |
| res:P6.S9.R07.L5 | GlobalTheory.ConstRatio.ratIn_of_definite | EXACT (instance at bottom triangles, $\sigma=\sigma_0$, $t_0$ the base twist; printed "rational sums" is `SumsIn`, converted to `RationalSums` by the definite-source integrability, Step 0) | -- | -- |
| res:P6.S9.R07.L3 | GlobalTheory.RowClaim.twisted_local_factor_ratio_holds | EXACT (correctly proved stronger form: hypothesis `SqTop.TriEx` dropped; supplied by `RowTest.exists_bottomTri`, the bottom clause of `NumbersIn`, `T.exists_factor_of_isStageC` (= res:P6.S7.R06 (a)), `Factor.isConst` and L5) | -- | -- |
| res:P6.S9.R07 | GlobalTheory.T.test_vector_assembly_holds | EXACT | -- | -- |
| res:P6.S10.R09 | Formalism.MainNotions.flipTwoThree.ColVal | DEVIATION (fault (d)) | the letter $f$ meant both the polynomial family of $\otimes f$ and the degree $f=[\Ep:\Q]$ in (C5); the letter $z$ meant both the bound vector of $L^\#$ and the polynomial variables of $\LL[z]$ | (C5) now reads $[L_c^\#:L_c]=\Tu u^{\,[E:\Q]}$; bound vector of $L^\#$ renamed $y'$ |
| res:P6.S10.R09.L2 | Formalism.MainNotions.GlobalTheoryTheory.Inhab.ColBase_exists | EXACT (correctly proved stronger form: explicit base data instead of existence under `PosFrame`; (b) = `rhoC_conj`/`Zc_on`, (c) = `locBasis_gamma`) | -- | -- |
| res:P6.S10.R09.L3 | Formalism.L2.GlobalTheoryTheory.ColValS.coefficient_map_surjective | EXACT ((a) = `coefficient_map_surjective`/`_injective`/`rd_unique`; (b) = `G.Cmp.locWCrit_proved` with `basis_change`; (c) = `normTie_at` with `weight_level_zero_eq_one`, case $+1$ of `IsON`) | -- | -- |
| res:P6.S10.R09.L1 | Formalism.L2.GlobalTheoryTheory.ColValS.colValOfTiedS_holds | EXACT | -- | -- |
| res:P6.S10.R14 | Formalism.L2.GlobalTheoryTheory.TraceIntegrality.ClassMap | EXACT (proved unconditionally: `class_map_of_archimedean` from `class_map_archimedean`) | -- | -- |
| res:P6.S10.R14.L1 | Formalism.L2.GlobalTheoryTheory.TraceIntegrality.class_map_archimedean | DEVIATION (object ambiguous at that point) | $\rho_\tau$ in $G_{v,\tau}$ was not tied to the fixed coordinates; the last definition of $\rho_\tau$ before it (notation paragraph before res:P6.S10.R09.L2) is the specific embedding $\jmath_E(\overline{\mathrm{gal}^{-1}(\tau)(\cdot)})$, while Lean uses `CV.rho τ`, the embeddings (C2) of the coordinates | added "where $\rho_\tau$ are the embeddings (C2) of the fixed system of coordinates" |

Counts: 16 audited; 13 EXACT; 3 DEVIATION; 0 WRONG; 0 NOT CHECKED; 2 statements corrected (res:P6.S10.R09, res:P6.S10.R14.L1); 0 needing proof repair.
Recompiled: `P6_S10_a.tex` (`--name P6_S10_a_audit`): OK, 0 undefined control sequences, 103 undefined references to other files (expected). `P6_S9_a.tex` and `P6_S9_c.tex` were not changed.

## Details for the DEVIATION results

### 1. res:P6.S9.R01.L8 (`P6_S9_a.tex`) — not changed

Lean (`Development/AbelianVarietyTheory/Proofs/FoundationProofs/TorsionTranslateThetaJetsDenominatorBoundStatement.lean:8`):
```lean
theorem _root_.GlobalTheory.T.torsionTranslate_theta_jets_denominator_bound : ∀ (D : D7), Inp D → ∀ (p : ℕ) [Fact p.Prime]
  (lam : Qbar →+* ℂ_[p]) (cc : Ideal (𝓞 D.host.K)) (δ : ℂ), Crv D cc δ → Nat.Coprime (Ideal.absNorm cc) p →
  ∀ t0, GL3Theta.IsTwoTorsionPointUnkilled D (lamOf D cc δ) t0 → ∀ (y : ℂ) (Nn : ℕ), 0 < Nn → (Nn : ℂ) * y ∈ (lamOf D cc δ) →
  (p ∣ Nn → SplitIn D p) → ∀ n : ℕ, iteratedDeriv n (U1 (lamOf D cc δ) y (GL3Theta.th0 (lamOf D cc δ) t0)) 0 ∈ Qbar ∧
  ‖lamC lam (iteratedDeriv n (U1 (lamOf D cc δ) y (GL3Theta.th0 (lamOf D cc δ) t0)) 0)‖ ≤
    (‖(Nn : ℂ_[p])‖⁻¹) ^ n * (if p = D.host.d then (p : ℝ) ^ ((n : ℝ) / 4) else 1)
```
Unfolded: `Inp` (structure, proved for every point by `GlobalTheory.NormSum.inp_all : ∀ D, Inp D`); `U1 Λ ω G z = G (z+ω) * exp(-π z ω̄/area Λ - π ω ω̄/(2 area Λ))` (= $U^\Lambda_\omega G$); `th0 Λ t0 = U1 Λ t0 sgStar / (U1 Λ t0 sgStar) 0`; `lamOf D cc δ` = closure of $\delta\phi_0(cc)$; `lamC lam x = if x ∈ Qbar then lam x else 0`; `Qbar = algebraicClosure ℚ ℂ`; `SplitIn D p := p = 2 ∨ jacobiSym (-d) p = 1`; `Crv` = curve ideal and twelfth root.
With $cc=\cO_\Kd$ and $p\nmid\mathsf N_0$ ($\norm{\mathsf N_0}_p=1$) the Lean conclusion is exactly the printed one. The printed lemma keeps the restriction $p\nmid\mathsf N_0$ and, for $p=3$, $d\equiv2\pmod3$; Lean needs neither. So the printed statement is true and weaker. It is not corrected: the restriction is the announced design of the closing pass (the lemma proves (I4$^\circ$) only in the cases reachable from Part VII; the full (I4$^\circ$) is stated before res:P6.S9.R01.L5 and its remaining cases are listed in res:P6.S9.R01.ledger), and lines outside this batch (the paragraph "(I1) is ... (I4$^\circ$) below, which ... proves when $p\nmid\mathsf N_0$, except for $p=3$ when $d\equiv1\pmod3$", the paragraph after (V), and the proof of res:P6.S9.R01.L6) describe the lemma as this special case. Raising the statement to the full Lean root would make it coincide with (I4$^\circ$), contradict those lines, and leave the proof covering only the present cases.

### 2. res:P6.S10.R09 (`P6_S10_a.tex`) — corrected

Lean (`Formalism/SharpRestriction/GlobalSchurBounds/FlipTwoThree.lean:403-441`, unfolded):
```lean
structure ColVal (D : D7) (u : D.what₂.Word) where
  ne : Nonempty ((D.mem u).C.cls 0)
  rho : D.what₂.Tau → (D.host.E →+* D.what₂.LL)
  Q : (D.mem u).C.cls 0 → D.what₂.Tau → HLat D.what₂.LL
  Q_good : ∀ c τ, (Q c τ).Good
  eQ : ∀ c τ, (Q c τ).ι ≃ Fin (D.R.N 0)
  bc : ∀ c τ, (D.sp.X 0).V →+ (Q c τ).V
  bc_smul : ∀ c τ (a : D.host.E) y, bc c τ (a • y) = rho τ a • bc c τ y
  bc_L : ∀ c τ, (Q c τ).L = Submodule.span (𝓞 D.what₂.LL) (bc c τ '' (D.clsLat u 0 c : Set (D.sp.X 0).V))
  bc_norm : ...  (majAt ... (bc c τ y) (bc c τ y)).re = (v.embedding (rho τ ((D.sp.X 0).hT y y))).re
  latT : ∀ c, LatT (D.sp.X 0) (Tu D u ^ (2 * D.R.f)) (D.clsLat u 0 c)
  co : ((D.fm u).lat 0).V →ₗ[D.what₂.LL] ((D.mem u).C.cls 0 → MvPolynomial (D.what₂.Tau × Fin (D.R.N 0) × Fin (D.R.N 0)) D.what₂.LL)
  co_inj : Function.Injective co
  co_range : ∀ F, (∃ x, co x = F) ↔ ∀ c, F c ∈ TSpan D.what₂.LL ((D.fm u).lam 0)
  fin : ∀ w γ, (∀ c τ, LocBasis D w (Q c τ) (eQ c τ) (γ c τ)) → ∀ x, x ∈ locW D.what₂.places w ((D.fm u).lat 0).L ↔
      ∀ c, actAll ((D.fm u).lam 0) (fun τ => (γ c τ)⁻¹) (co x c) ∈ IntSpanAt D w ((D.fm u).lam 0)
  inf : ∀ v x, (majAt ((D.fm u).lat 0).b ((D.fm u).lat 0).X v x x).re = ∑ c, (nfAll ... (actAll ... ((Q c τ).X v)⁻¹ (map v.embedding (co x c))) ...).re
```
with `LatT S q L := (∀ x ∈ L, x ∈ dualSub S L) ∧ L.toAddSubgroup.relIndex (dualSub S L) = q`, `dualSub S L = {x | ∀ y ∈ L, S.hT y x ∈ 𝓞 E}`, `ten f = ∏ τ, rename (Prod.mk τ) (f τ)`, `TSpan K lam = span K {ten f | ∀ τ, f τ ∈ delSq K n (lam τ)}`, `actAll lam g p = (∏ τ, det (g τ) ^ (lam τ).detShift) • aeval (fun (τ,α,s) => ∑ b, C (g τ b α) * X (τ,b,s)) p`, `nfAll lam p q = fockF p q / ∏ τ, fockF (extremal (lam τ)) (extremal (lam τ))`, `IntSpanAt` = additive closure of `r • ten f` with `r ∈ intW w`, `f τ ∈ delSq ℤ n (lam τ)`, `LocBasis` = `IsUnit γ.det ∧ locW w Q.L = span (intW w) {∑ i, γ i a • Q.b (e.symm i)}`, `detShift` = last entry, `natW = w - detShift`, `lam_eq` (`MemberForms`): $\lambda_{\tau,i}=u^u_{i+1}(\tau)-\frac{k-1}2+i$ at level $0$.
Every clause (C1)–(C8) agrees with these fields. The fault was notational, inside the definition: $\otimes f$ ($f=(f_\tau)$ polynomials) and $\Tu u^{\,2f}$ ($f=[\Ep:\Q]$) used the same bare letter $f$; and $z$ was both the bound vector in $L^\#=\{z\in\Xdef0:\dots\}$ and the variables of $\LL[z]$ and of $p(\cdots z\cdots)$. The rename of $f$ inside $\otimes f$ was not possible without touching the notation (E4) outside this batch, which uses $\otimes f$; so (C5) now writes the exponent as $[E:\Q]$ ($=2f$ by the standing notation, and the Lean value `2 * D.R.f`). The proof of res:P6.S10.R09.L1 already states $[L_c^\#:L_c]=T^{[E:\Q]}=T^{2f}$, so no proof is affected.
(Also noted, not changed: $\Xdef0$ prints as $X_0$, and the frames of $\Mu u$ are $X_0(u)$; the two are distinguished by the argument $(u)$ and both come from the cited definitions of Part III.)

### 3. res:P6.S10.R14.L1 (`P6_S10_a.tex`) — corrected

Lean (`Formalism/LocalToGlobal/GlobalTheory/GL4/ThirdLinkOfArchimedean.lean:85-96`; proved by `class_map_archimedean (D : D7) : ClassMapT D`):
```lean
def ClassMapT (D : D7) : Prop :=
  ∀ u (CV : ColVal D u) (c : (D.mem u).C.cls 0) (y : Fin (D.R.N 0) → (D.sp.X 0).V), Formalism.MainNotions.flipTwoThree.ShortAt D u c y →
    ∃ (φ : ((D.fm u).lat 0).V →ₗ[D.what₂.LL] (MonI ((D.fm u).lam 0) → D.what₂.LL))
      (I : FractionalIdeal (nonZeroDivisors (𝓞 D.what₂.LL)) D.what₂.LL) (Dv : InfinitePlace D.what₂.LL → ℝ),
      Set.InjOn φ (NC CV c) ∧ I ≠ 0 ∧ (∀ x ∈ NC CV c, ∀ m, φ x m ∈ (I : Submodule (𝓞 D.what₂.LL) D.what₂.LL)) ∧ (∀ v, 0 < Dv v) ∧
      (∀ v x, normAt (Pi.basisFun D.what₂.LL (MonI ((D.fm u).lam 0))) (fun _ => (monD ((D.fm u).lam 0))⁻¹) v (φ x) ^ 2 ≤
        ((∏ τ, (∑ a, (v.embedding (CV.rho τ ((D.sp.X 0).hT (y a) (y a)))).re) ^ dW ((D.fm u).lam 0 τ)) * Dv v) *
          normAt ((D.fm u).lat 0).b ((D.fm u).lat 0).X v x ^ 2) ∧
      -(2 * Real.log (FractionalIdeal.absNorm I : ℝ) / (Module.finrank ℚ D.what₂.LL : ℝ)) +
          (1 / (nPl D.what₂.LL : ℝ)) * ∑ v, Real.log (Dv v) ≤
        -∑ τ, (lamCol D u τ (D.R.k - 1) : ℝ) * Real.log (Tu D u)
```
Unfolded: `MonOK lam m := ∀ τ s, ∑ a, m (τ,a,s) = (lam τ).natW s`; `monW m = mfact m / ∏ τ, fockN (extremal (lam τ))`, `monD = diagonal (√ monW)`, `fockN f = ∑ ‖coeff‖² · m!`; `dW lam = ∑ s, lam.natW s` ($=\abs{\nu_\tau}$); `lamCol D u τ i = hcToWeightQ (hcW u τ).u i` ($=\lambda_{\tau,i}$); `ShortAt` = $y_a\in L_c^\#$, $E$-independent, $\operatorname{Tr}_{E/\Q}h(y_a,y_a)/(2f)\le k^2(2v_E)^2$; `NC CV c` = image of $L_0(u)$ under `prjC CV c`; `nPl` = number of infinite places.
The embedding in the factor $G_{v,\tau}$ is `CV.rho τ`, the component (C2) of the fixed coordinates. The printed statement wrote $\rho_\tau$ without saying which; at that point of the file $\rho_\tau$ has last been defined, in the notation paragraph before res:P6.S10.R09.L2, as the specific embedding $\rho_\tau(y)=\jmath_E(\overline{\mathrm{gal}^{-1}(\tau)(y)})$. For coordinates whose embeddings (C2) differ from these, that reading changes $G_{v,\tau}$ and the bound need not hold. The proof (via (C4)) uses the coordinates' embeddings, so the added clause matches the proof and Lean; no proof is affected.

## Notes on the evidence for the EXACT results (unfolded definitions)

- res:P6.S9.R01.L9: `exists_scalar` (hyp. `Inp D`, `e0 ∈ Th ... (stdL) (stdL)`, `W : WeilO`, `Moves g L₁`, `Moves g' L₁'`) gives `∃ c, W.Om g g' e0 = c * Iop ... e0`; `lattice_facts` gives `Iop ... e0 ≠ 0` (hence uniqueness). `scalar_mul`: hypotheses `gs * gi = g`, `gi * gs = g` (and for $h$), `SuppSplit gs` (trivial at every `InertQ` prime), `SuppInert gi` (trivial at every non-`InertQ` prime); conclusion `c = ci * cs`. Unfolded `GA` (= `UPts conj 1`), `Moves` ($x\in L_1\iff g^{-1}x$ integral), `TrivAt`/`ZeroAt` (component at $q$ equal to $1$), `InertQ` (every prime above $q$ is conjugation-stable), `Iop` (index-normalised sum over `La₂ ⧸ La₁`), `WeilO` (fields `nz, chV, chV', ep, ep', Om, maps, add, smul, one, mul, lift, inert, split`).
- res:P6.S9.R01.L10: `hecke_values` for any `χ : HeckeU D N`: `Mod1All` (algebraic, $\abs{\varsigma(\cdot)}=1$ for all $\varsigma:\Qbar\to\C$), `IntU x → ∃ m>0, χ x ^ m = 1`, and `(∃ y, IntU y ∧ ZeroAt p (x*y - 1)) → ‖lamC lam (χ x)‖ = 1`. `HeckeU` fields `unitary, cont, aut, norm, par, unr` = (Ch).
- res:P6.S9.R01.L11: hyp. `Inp D`, `Even (N*N')` (from $\mathsf d$ even), `k' ∈ intG`, `TrivAt p g`, `TrivAt p (g'*k')`.
- res:P6.S9.R02.rem: actual Lean (not the form quoted in audit_FA6_07): `∃ C, 0 < C ∧ ∀ D cc δ t0 Q, Crv → IsTwoTorsionPointUnkilled → 0 < Q → ∀ K [IsTotallyComplex K] σ ι N B L (P P' : ι → Pair D cc δ t0 Q) zA zA', 1 ≤ N → 1 ≤ B → 1 ≤ L → log rdE ≤ L → |logDerivativeAtOne D| ≤ L → Small → σ zA = norm → ArchimedeanHeightBound zA zA' (C·f·(2N)·B·(L+log(B·2N)) + C·f·N²·(L+log(f·2N·B)) + C·N²·log Q)`; `ArchimedeanHeightBound` = `meanInf K (posLog ‖v.embedding z‖) ≤ B`, `meanInf K φ = (2/[K:ℚ]) ∑ φ v`; `posLog 0 = 0` matches the printed $\log^+y=\log\max(y,1)$; `Pair.Small` = `d ≤ 2N ∧ n τ ≤ 2B`; `logDerivativeAtOne` = Re of $L'/L(1,\chi)$ for the quadratic character mod $d$. The family form over `ι` is equivalent to the printed single-pair form.
- res:P6.S9.R06a.L1: Lean (a) `c * log x + C * x^a * log x^p + C ≤ κ * x^b` (same $C$ twice); the printed form with independent constants follows and is proved directly; (b) `Scale` fields and `b = exp(x^ε)`, `a = x b`, `X' = exp(x^{ε/3})`, `b' = a/X'`, `w'' n = b'/(x n)`, `X'' n = a / w'' n` match the printed recall.
- res:P6.S9.R07.L4: `Core R F` = `lev, grp, fam, models, chain, thP`; `IsModels` contains `HE : models_HE` (`HMod.Is`: injective, range = `EEat triv`, inner products) and `gE : models_gE`; `jX t : FR t →ₛₗ[embLL] (HX t).H`, `Th t : (HX t).H →ₗ[ℂ] HE.H`; `psiK ch a u = fPsiPhi ch.W ch.M ch.ρ ch.ξ (ch.col a) (ch.Phi a) (ch.form u)`, `ConvK = FConv ...`, `form u = rowForm R ch.w (R.HE.e u)`; `th_thG_act : CuspRapidDecay → ... Core R F → (∀ t g x, Th t (jX t (r g x)) = gE g (Th t (jX t x))) ∧ ...`.
- res:P6.S9.R07.L5: `RatIn σ t₀ f := ∀ t, f t ≠ 0 ∧ ∃ y : Lˣ, σ y = f t / f t₀`; `Factor` (= (N7) factor, checked against `P6_S7_a.tex` line 96); `Tri.RationalSums` (integrability required) versus `RowTest.SumsIn` (integrability as proviso, = printed "rational sums"), bridged by `SumsIn.rationalSums`; `IsBottomTri` = ranks, `IsStd` of the three spaces, `X.Is`.
- res:P6.S9.R07.L3: Lean hypotheses `ThetaLocalInputs, ThetaIntegralsAgree, LocalMatching, ConstK, LNe, TriEx, Tower`, conclusion `RatioK`; `Big` = eventual quantifier over admissible choices at scale with `HidaSetting`; `ConstK` = (1); `LNe` = res:P6.S7.R01 (a), (b) in grid form = (2); `Tower` = (3); `TriEx` dropped and supplied as in the table (`exists_factor_of_isStageC` has hypotheses TLI, Theorem K, local matching, `IsStdChar`, `NumbersIn`).
- res:P6.S9.R07: Lean hypotheses `SiegelSetUnitary, HoweDualityReal, GreenCuspidal, ThetaLocalInputs, JoinOut, HeckeTateFunctionalEquation, ThetaIntegralsAgree, LocalMatching, FunctionalsSeparate` = (I1)–(I5) (`JoinOut` = `ToricDenominator ∧ Transport ∧ TwistedTransport ∧ ZetaDenominators ∧ SqTop.Refl`); conclusion `AtDat (fun ... z => RowTest (z.R.toCx3 z.F))`, with `AtDat P = StepW Pinned (∀ Z hX Wt z, GrpTrue Z.N f → GrpAt → ExAt → InGeo → P ...)`, `StepW p q = Step KPx (fun _ _ _ _ => True) (∀ w, p w → q w)`, `Step KP p q = EvLgG (KP B f → Forced K B T → p → q)` (actual Lean; audit_FA6_07 quoted a non-verbatim `StepW`), `RowTest` = finitely many forms with zero common kernel and values in `range v0.embedding`; (a) = `rowTest_at_realisation_of_hilbertModels` / `rowTestModel_of_claims` with `RowTestModel`; (RR) = `Fc.S0.RowRat` (`Start = Pinned ∧ Supp ∧ Coh`, nine conditions). `GrpTrue` (true types), `GrpAt` (place bijection, central idempotent), `InGeo`, `ExAt` match (Ty), (Gp), (Geo), (E).
- res:P6.S10.R09.L2: `ColBase` = fields (C2)–(C4); `majAt`/`fcoord` give frame coordinates $X_v^{-1}\sigma_v(\cdot)$, so $X=S^{-1}$ yields the printed norm; positive definiteness of $h$ at every embedding follows from (C4), (C5) of res:P3.S4.R01a (signature of $\Yind0$), as the statement cites; (b) and (c) verified by direct computation (as in the printed proof).
- res:P6.S10.R09.L3: `rd T F z = fnOf _ (shiftOf (lamT u 0)) 1 (map embLL F) (eY z)`, `fnOf G s M P y = ∏ det(M τ * y τ)^(s τ) * P(M y)` (= $\operatorname{ev}_M$); `IntAtW` with `IntSpan` = $\sigma_0(\Delta_{u,w})$ and `IsLocBasis` of `dualSet ... (clsCrd c)` ($=L_c^\#$); `LocWCrit T := ∀ u w x, x ∈ locW w L₀ ↔ ∀ c, IntAtW T u w x c`; `termN = wt(c) · ∏ |det o_τ|^{2λ_{τ,k-1}} · Re nfAll(subP o (...))`, `wt = 1` under trivial stabilisers; `Frames.IsON` allows $\pm1$, the printed case is $+1$; `embS` = $\sigma^v_\tau$.
- res:P6.S10.R09.L1: `ColumnValuationFromTwistCompatibility := ∀ D, ColsTiedSym D → adm3 D → ∀ u, Nonempty (ColVal D u)`, `adm3 D := ∀ u c, Subsingleton (stab 0 c)`.
- res:P6.S10.R14: `ClassMap D` (actual Lean, not the form quoted in audit_FA6_07): `∀ u (CV : ColVal D u) c, (∃ y, ShortAt D u c y) → ∃ φ I B, InjOn φ (NC CV c) ∧ I ≠ 0 ∧ φ(NC) ⊆ I ∧ (∀ v, 0 < B v) ∧ normAt(φ x)² ≤ B v · normAt(x)² ∧ -2 log N(I)/[𝕃:ℚ] + (1/nPl) ∑ log B v ≤ ∑ τ (colAbsP · log(k³(2 v)²) - lamCol τ (k-1) · log Tu)`; `colAbsP = ∑_i (λ_i - λ_{k-1})` $=\abs{\nu_\tau}$; `D.host.v` $=v_E$; proved by `class_map_of_archimedean D (class_map_archimedean D)`.

## Remark on audit_FA6_07

The corrected statements of res:P6.S9.R02.rem, res:P6.S9.R06a.L1, res:P6.S9.R07, res:P6.S10.R09, res:P6.S10.R14, res:P6.S10.R14.L1 agree with the actual Lean in substance. Several Lean texts quoted in audit_FA6_07 are not verbatim: `ArchSt` is quoted with `Fin m`-families and without `1 ≤ L` and the `Crv`/two-torsion hypotheses; `StepW` is quoted with `EvGoodCtx` and `KPx K.x`; `ClassMap` is quoted with `nuVec`, `lamVec`, `halfRootDiscr` and `monD u.1.hc.1`, which do not occur in the actual definition; `log_add_rpow_mul_log_pow_le_rpow` is quoted with a different binder order. The FA6 rename in res:P6.S10.R09 ($x\to z$ in $L^\#$) introduced the clash with $\LL[z]$ corrected above.
