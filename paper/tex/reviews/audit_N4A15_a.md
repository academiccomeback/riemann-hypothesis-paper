# Statement audit, batch N4A15_a (Appendix A: P15_S1, S3, S4, S5, S6, S7)

Method: for each result the first root on the `\Lean` line was read (`rhq.py sig/src`, definitions unfolded with `src`/`file`) and noted in
`E:/Riemann Hypothesis/paper/tex/build/scratch_audit_N4A15_a/notes_lean.md` (first batch) before the printed statement was read; the printed
statement was then diffed against `build/before_stageD/` (scratch script `diffres.py`) to locate the 5-7 Dec changes, and every changed clause
was checked as well. For Appendix A entries whose printed form is a classical theorem more general than the first root, the verdict is
EXACT (stronger form) when the first root follows from the printed statement and the printed statement is a correct classical theorem.

Files changed: `sections/P15_S4.tex`, `sections/P15_S5.tex`, `sections/P15_S6.tex`. Recompiled with `build_section.py ... --name <key>_audit4`:
P15_S4 (0 undefined control sequences, 0 multiply defined labels), P15_S5 (0, 0), P15_S6 (0, 0). P15_S1, P15_S3, P15_S7 unchanged.

## Table

| id | first Lean root | verdict | what differed | what I changed |
|---|---|---|---|---|
| A.1.11 | GlobalTheory.CountableFibres.exists_injective_fderiv | EXACT | Part (b) is the root, specialised to E = C^N, F = C^{N'} (holomorphic on open V = complex C^1 there; fibre condition for all w is the Lean condition). New (f) (inverse function theorem) and reworded (e) are correct classical statements. | none |
| A.3.8 | GlobalTheory.ThetaSupPair.covolume_eq_one | EXACT | Lean hypothesis `y in L^dual <-> J y in L` is J(Gamma^*) = Gamma; N >= 0 now allowed, as in Lean. | none |
| A.3.12 | Formalism.FourierDecayAlt.P.dual_lattice_subset | EXACT (stronger form) | Root = `S6.DualSubset` (inclusion of the g-trace dual of perLat into twLat for CM fields); it follows from (a) and (c). New localisation clause in (a) is correct. | none |
| A.3.16 | UpperTheory.exists_maxFlow_attained_and_isOptDual | EXACT (stronger form) | Root is the flow-programme instance of (b); its dual also has sigma <= 1, obtained from an optimal dual by truncation at 1 (not part of A.3.16; to be done at the place of use). Degenerate s1 = 0 or s2 = 0 cases correct. | none |
| A.4.6 | GlobalTheory.Published.HeckeLEntireAndNonzeroAtOne | EXACT | (a) first two clauses = root. The (b) change (conjugate standard character, archimedean component e^{-2 pi i Tr}) agrees with `HeckeEps.stdChar`/`stdInf` behind `HeckeTateFunctionalEquation`. | none |
| A.4.25 | GlobalTheory.Published.TameQuotient | DEVIATION | (c) = root; but in (c)(iv) the letters phi, gamma were not bound (they were quantified only inside (iii)); Lean quantifies (iv) over the same Frobenius lift phi and pro-generator gamma. New (a) clauses (Frobenius acts by q-th power on I/P; prime-to-p index) are correct. | (iv) now begins "for every arithmetic Frobenius lift phi in D_B, every tame generator gamma, every finite group H and all a,c in H ..." |
| A.4.36 | GlobalTheory.GaugeEx.CharZero.exists_isCharAF | EXACT (stronger form) | Root: existence for totally real F only; printed: every number field (classical, Tate). New product-formula and conductor clauses are correct. | none |
| A.4.46 | GlobalTheory.T.exists_conj_of_trace_eq_residually_absIrreducible_DVR | EXACT (stronger form) | Root: DVR; printed: any commutative local ring (Carayol, Thm 1). | none |
| A.5.36 | GlobalTheory.T.gaussian_conjMonomial_moment_eq_taylor_coefficient | EXACT (stronger form) | Root: weights c constant on the blocks of VCx; printed (a): arbitrary weights c_j. `derivAt0` = mixed partial at 0 (m! times Taylor coefficient), matches. | none |
| A.5.37 | GlobalTheory.T.moyal_orthogonality_heisenberg_thetaFunctions | EXACT (stronger form) | Root: W = W(S,T), standard character of sign -1; printed: any number field, any non-trivial e, any symplectic W (classical; proof says so). | none |
| A.5.2 | GlobalTheory.Published.WeilThetaConvergence | EXACT | (a) = root (Witt index condition r=0 or n+r<m, Schwartz-Bruhat span, any Haar measure). | none |
| A.5.9 | GlobalTheory.Published.RallisInnerProductConvergent | EXACT (stronger form) | Printed (a) drops two hypotheses of the root: rk B <= 2 rk A and "phi_1, phi_2 in an irreducible U <= L^2_cusp with vanishing lower lifts". With r_B = 0 or rk A + r_B < rk B the doubled theta integral converges absolutely with moderate growth (A.5.2(b) for the pair (A+(-A),B)), rapid decay of cusp forms gives the L^2 and Fubini claims, and Siegel-Weil in the convergent range plus the doubling identity give the value; so the drop is justified as the proof says. See CITATION DOUBTS. | none |
| A.5.10 | GlobalTheory.Published.HoweDualityUnitary | EXACT | (a) unitary part = `HoweDualityFor` both ways (big theta, finite length, unique irreducible quotient, multiplicity <= 1, injectivity); E/k a quadratic field (`IsQuad`). (b) change (unramified splitting characters) only adds a hypothesis. | none |
| A.5.14 | GlobalTheory.T.schrodingerTheta_eq_schwartzBruhat | EXACT (stronger form) | Root = (a) for the polarisation of (d) (`SchSchwartz`: into, onto, injective); printed (a) for any polarised W and any non-trivial psi (classical); (b), (c) verified by direct computation. | none |
| A.5.17 | UpperTheory.Lit.Rallis.T.thetaFun_approx_by_fockVectors_of_cartanInvolutions | EXACT | (b) = root; new explicit sob_i (`sobO` = `wordSum` over a real basis of archimedean directions of L^2(F,mu) norms of Heisenberg derivatives) and "sign -1" match. | none |
| A.5.18 | GlobalTheory.T.doubledTheta_vector_fixed_unramified_stabilizer | EXACT (stronger form) | Root is the doubled instance stated in the parenthetical of (a); printed (a) is general in (S,T) and f. Added global hypotheses on E (unramified everywhere, 2 split) hold for the host field (`Formalism.FrobeniusOrbits.HostUnramEF`, `HostEFGTwo`). New non-split clause matches `WeilParts.FixesVacAt`. | none |
| A.5.21 | GlobalTheory.VacuumCharacter.vacChar | DEVIATION | (a) assumed w a Fock vacuum at tau only; root (`VacChar`, `IsVacVec`) and the other roots (`LieFockAll`, `CompactFockAll`, `IsVacF`) assume a Fock vacuum at every archimedean place. (The explicit torus/compact characters of the root are stated only existentially; weaker, true.) | "Fock vacuum at tau" -> "Fock vacuum at every archimedean place" |
| A.5.22 | GlobalTheory.FockDeg.degrees_and_adjoints | EXACT | New adjoint relation <d+(Z)P,Q> = <P,d-(Z^#)Q> = -<P,d-(Z^*)Q> agrees with `admH1` since `conjR Z = -(J Z^H J) = -Z^#`, which is Z^* on p_C (the old sign was wrong). "Orthogonal direct sum" in (c) correct. | none |
| A.5.27 | GlobalTheory.T.thetaTensorRule_orthogonalSum_source | DEVIATION | Root `TensorSource` also contains `heis_box` (Heisenberg operators on box products) and `dense` (uniform density of finite sums of box products); printed omitted both. "The standard character" is ambiguous (A.4.36 uses the name for the sign +1 character; root needs `IsStdChar D psi (-1)`). | added "of sign -1" and H; added the Heisenberg identities and the uniform-density clause; Ledger rem:A.5.27.ledger |
| A.5.30 | GlobalTheory.T.mixedModelFormulasWittSource_proof | EXACT | (M1)-(M4) = `FormulasS`; root holds for any psi. Changed (M5) "f(w_0 p_0)" agrees with `heisenbergOperator_thetaFunctional_mixedSourceModel` (`HasSum ... (f (d.ext0 T w))`, `ext0 w = w * p0`). | none |
| A.5.31 | GlobalTheory.T.constantTermLift_isotropicSubspace | EXACT | (a) = `TowerConstTerm`/`ConstTermFormula` (omega' shares chi_S with omega: corrected wording now matches the root). | none |
| A.6.27 | UpperTheory.Lit.Cusp.poin_isCuspFun | EXACT (stronger form) | Root: Poincare series at a congruence level of a self-dual lattice, with `KDecay` (which implies L^1), is a cusp function; printed (b): any open compact K_f, L^1 discrete series, plus convergence, smoothness, boundedness (classical, Borel/Harish-Chandra). | none |
| A.6.2 | PositivityTheory.RgHf.harishChandraFinite | EXACT | (d) first sentence = `HarishChandraFinite` (`forms`: `IsAutFunSm` includes moderate growth and Z-finiteness; `gelf k` = trace of E^{k+1}). | none |
| A.6.7 | GlobalTheory.Published.WeylBranching | EXACT | (d) = `BranchesAlong` for GL_n and U_n. New sentence in (b) verified (Schur orthogonality + Fubini). | none |
| A.6.13 | GlobalTheory.GaugeWeil.weil_formula | EXACT | (c) = root; uniqueness of mu and the "equivalently" form are immediate. | none |
| A.6.18 | GlobalTheory.T.smooth_vector_automorphic_derivatives | EXACT | (i) = root (open compact U vs open U: equivalent via uniqueness of continuous representatives). | none |
| A.6.19 | ReciprocityTheory.ChartRestriction.TR.Weyl.weyl | DEVIATION | Root `WeylStatement`: wdenK * tr = numK for every diagonal z; printed (c) only for Delta_K(z) != 0 (the case Delta_K(z) = 0 silently dropped). | (c) now states Delta_K(z) tr V(z) = sum for every z in T, with the quotient form when Delta_K(z) != 0; Ledger rem:A.6.19.ledger |
| A.6.20 | Formalism.CountingSumsFrames.GlX.span_hw | EXACT (stronger form) | Root: a submodule with finitely many integral weights lies in the sum of the submodules generated by its highest weight vectors; follows from (b) (finitely many weights implies local finiteness). New converse in (a) correct. | none |
| A.7.6 | GlobalTheory.T.exists_satakeParam_trivialBound_unitaryGL | EXACT | (a) + (d), case GL, = root (`IsSatVecGL`: T_j y = q^{j(n-j)/2} e_j(B) y; bounds on beta and beta^{-1}). New clauses in (a), (e) correct. | none |
| A.7.7 | GlobalTheory.T.biInvariant_eigenfunction_eq_mul_zonalSpherical | EXACT | `borelParam` (0-indexed alpha_x q^{x-(N-1)/2}) = printed psi_alpha (1-indexed); `genVal q 0 N` = q^{j(N-j)/2} e_j. | none |
| A.7.8 | GlobalTheory.TypeDim.IwahoriBruhat.iwahori_bruhat | EXACT | Last assertion of (c) = root (`unipLevel` = I_1). | none |
| A.7.13 | GlobalTheory.GLq.IpCuspProd.ip_hcL_cusp | EXACT | (d) "in particular" = root; "pairs (n_c, tau_c) pairwise distinct" = `L.Nodup` on sigma pairs (corrected wording right). | none |

Counts: 32 audited; 28 EXACT (13 of them as stronger forms); 4 DEVIATION (A.4.25, A.5.21, A.5.27, A.6.19); 0 WRONG; 0 NOT CHECKED.
Proof repair needed: A.5.27 and A.6.19 (Ledger remarks placed after the proofs).

## Details of the DEVIATIONS

### A.4.25 (P15_S4) - first root GlobalTheory.Published.TameQuotient

```
   116| def TameQuotient : Prop :=
   117|   ∀ (F Ω : Type) [Field F] [NumberField F] [Field Ω] [Algebra F Ω] [IsAlgClosure F Ω]
   118|     (l : ℕ) [Fact l.Prime] (A : ValuationSubring Ω) (v : HeightOneSpectrum (𝓞 F)),
   119|     IsPlaceOver A v → ((l : ℕ) : 𝓞 F) ∉ v.asIdeal →
   120|       IsClosed (ineKer F A l : Set (G F Ω)) ∧
   121|       ((ineKer F A l).subgroupOf (Dec (F := F) A)).Normal ∧
   122|       (∀ U : Subgroup (ineKer F A l), U.Normal → IsOpen (U : Set (ineKer F A l)) →
   123|         U.index.Coprime l) ∧
   124|       (∃ t : Ine (F := F) A →* Multiplicative ℤ_[l], Continuous t ∧ Function.Surjective t ∧
   125|         ∀ σ : Ine (F := F) A, t σ = 1 ↔ (σ : G F Ω) ∈ ineKer F A l) ∧
   126|       (∃ γ : G F Ω, IsProGen F A l γ) ∧
   127|       ∀ φ γ : Dec (F := F) A, IsFrob A (normV v) (φ : G F Ω) → IsProGen F A l (γ : G F Ω) →
   128|         (Subgroup.closure {φ, γ} ⊔ (ineKer F A l).subgroupOf (Dec (F := F) A)).topologicalClosure
   129|           = ⊤ ∧
   130|         (((γ ^ normV v)⁻¹ * (φ * γ * φ⁻¹) : Dec (F := F) A) : G F Ω) ∈ ineKer F A l ∧
   131|         ∀ (H : Type) [Group H] [Finite H] (a c : H), (∃ k : ℕ, c ^ l ^ k = 1) →
   132|           a * c * a⁻¹ = c ^ normV v →
   133|           ∃ f : Dec (F := F) A →* H, IsOpen (f.ker : Set (Dec (F := F) A)) ∧
   134|             (∀ σ : Dec (F := F) A, (σ : G F Ω) ∈ ineKer F A l → f σ = 1) ∧ f φ = a ∧ f γ = c
```

The clause on finite groups H is inside the quantifier over (phi, gamma). The printed item (iv) used phi and gamma without binding them; it now
quantifies them explicitly as in (iii). The rest of (c) matches the root clause by clause (P_ell = `ineKer`, tame generator = `IsProGen`,
arithmetic Frobenius lift = `IsFrob A (normV v)`, continuous f to a finite group = open kernel).

### A.5.21 (P15_S5) - first root GlobalTheory.VacuumCharacter.vacChar

```
    94| def VacChar (D : D7) : Prop :=
    95|   ∀ (V W : HSp D) (S S' : D.what₂.Tau → SPar) (M : DSModel V S) (M' : DSModel W S') (θ : InfFam D)
    96|     (ψ : AddChar (AF D.host.F) ℂ) (χS χT : (AE D)ˣ →* Circle)
    97|     (ω : GA D V × GA D W →* Module.End ℂ (WO V W → ℂ)) (f : WO V W → ℂ) (τ : D.what₂.Tau) (aS aT : ℚ),
    98|     IsInfFam θ → IsWeilDatumO ψ V W χS χT ω → HasInfExp D χS τ aS → HasInfExp D χT τ aT → IsVacVec ψ θ M M' f →
    99|       TorusVac θ M M' ω f τ aS aT ∧ CompactFock ψ θ M M' ω f τ aS aT ∧ LieFock ψ θ M M' ω f τ aS aT
```
```
    15| structure IsVacVec {V W : HSp D} {S S' : D.what₂.Tau → SPar} (ψ : AddChar (AF D.host.F) ℂ) (θ : InfFam D)
    16|     (M : DSModel V S) (M' : DSModel W S') (f : WO V W → ℂ) : Prop where
    17|   theta : IsThetaFunO ψ V W f
    18|   ne : f ≠ 0
    19|   vac : ∀ τ, IsFockVacAt (heisO ψ V W) θ τ (cplxO (cart M τ) (cart M' τ)) f
```
The other roots on the line have the same hypothesis:
```
    49| def IsVacF (f : WO V W → ℂ) : Prop :=
    50|   IsThetaFunO ψ V W f ∧ ∀ τ, IsFockVacAt (heisO ψ V W) θ τ (cplxO (A.cart τ) (B.cart τ)) f
```
The printed (a) required w to be a Fock vacuum at the single place tau; this is stronger than anything the formalization proves, and the
cited proof does not treat it. Corrected to "a Fock vacuum at every archimedean place for the frames" (the frames at every place are fixed in
the preamble of the entry). The proof remains valid for the corrected statement. Not changed (noted only): the root gives the torus and compact
actions by explicit determinant characters (`TorusVac`, `CompactFock`); the printed (a) states the existence of the operators p -> p_kappa only.
The non-zero condition of `IsVacVec` is harmless (w = 0 is trivial). The root holds for any psi; the printed entry fixes the standard character
of sign -1 (special case, matching the paper's convention).

### A.5.27 (P15_S5) - first root GlobalTheory.T.thetaTensorRule_orthogonalSum_source

```
    13| theorem _root_.GlobalTheory.T.thetaTensorRule_orthogonalSum_source : ∀ (D : D7) (ψ : AddChar (AF D.host.F) ℂ), IsStdChar D ψ (-1) → ∀ (S A B : HSp D) (d : OrthDec S A B) (T : HSp D), GlobalTheory.IndefiniteRowSideFullHecke.ConjugateAdjointDagger.TensorSource ψ d T := by
```
```
    27| structure TensorSource (ψ : AddChar (AF D.host.F) ℂ) {S A B : HSp D} (d : OrthDec S A B) (T : HSp D) : Prop where
    28| 
    29|   box_theta : ∀ fA fB, IsThetaFunO ψ A T fA → IsThetaFunO ψ B T fB → IsThetaFunO ψ S T (d.boxS T fA fB)
    30| 
    31|   box_zero : ∀ fA fB, d.boxS T fA fB 0 = fA 0 * fB 0
    32| 
    33|   heis_box : ∀ fA fB,
    34|     (∀ u, heisO ψ S T ((d.resS T).symm (u, 0)) (d.boxS T fA fB) = d.boxS T (heisO ψ A T u fA) fB) ∧
    35|     ∀ v, heisO ψ S T ((d.resS T).symm (0, v)) (d.boxS T fA fB) = d.boxS T fA (heisO ψ B T v fB)
    36| 
    37|   slice_theta : ∀ f, IsThetaFunO ψ S T f →
    38|     (∀ v, IsThetaFunO ψ A T fun u => f ((d.resS T).symm (u, v))) ∧
    39|     ∀ u, IsThetaFunO ψ B T fun v => f ((d.resS T).symm (u, v))
    40| 
    41|   dense : ∀ f, IsThetaFunO ψ S T f → UnifLimit (prodSpan (d.resS T) (IsThetaFunO ψ A T) (IsThetaFunO ψ B T)) f
    42| 
    43|   om_box : ∀ (χA χB χT : Chr D) (omS : Rep S T) (omA : Rep A T) (omB : Rep B T),
    44|     IsWeilDatumO ψ S T (χA * χB) χT omS → IsWeilDatumO ψ A T χA χT omA → IsWeilDatumO ψ B T χB χT omB →
    45|     ∀ a b h fA fB, IsThetaFunO ψ A T fA → IsThetaFunO ψ B T fB →
    46|       omS (d.emb (a, b), h) (d.boxS T fA fB) = d.boxS T (omA (a, h) fA) (omB (b, h) fB)
    47| 
    48|   om_slice : ∀ (χA χB χT : Chr D) (omS : Rep S T) (omA : Rep A T) (omB : Rep B T),
    49|     IsWeilDatumO ψ S T (χA * χB) χT omS → IsWeilDatumO ψ A T χA χT omA → IsWeilDatumO ψ B T χB χT omB →
    50|     ∀ a b h f, IsThetaFunO ψ S T f → ∀ v,
    51|       IsThetaFunO ψ A T (fun u' => omB (b, h) (fun v' => f ((d.resS T).symm (u', v'))) v) ∧
    52|       ∀ u, omS (d.emb (a, b), h) f ((d.resS T).symm (u, v)) =
    53|         omA (a, h) (fun u' => omB (b, h) (fun v' => f ((d.resS T).symm (u', v'))) v) u
```
```
    21| def prodSpan {X X₁ X₂ : Type} (e : X → X₁ × X₂) (P₁ : (X₁ → ℂ) → Prop) (P₂ : (X₂ → ℂ) → Prop) : Submodule ℂ (X → ℂ) :=
    22|   Submodule.span ℂ {g | ∃ f₁ f₂, P₁ f₁ ∧ P₂ f₂ ∧ g = fun w => f₁ (e w).1 * f₂ (e w).2}
    23| 
    24| def UnifLimit {X : Type} (M : Submodule ℂ (X → ℂ)) (f : X → ℂ) : Prop :=
    25|   ∀ ε : ℝ, 0 < ε → ∃ g ∈ M, ∀ w, ‖f w - g w‖ ≤ ε
```
The printed statement had `box_theta`, `slice_theta`, `om_box`, `om_slice` (with the 5-7 Dec addition of the first half of `om_slice`), and
`box_zero` follows from the printed definition of f_1 [x] f_2 (`boxS` is that definition); `heis_box` and `dense` were missing. Added:
"with H(o_*^{-1}(u,0))(f_1 [x] f_2) = (H(u)f_1) [x] f_2 and H(o_*^{-1}(0,v))(f_1 [x] f_2) = f_1 [x] (H(v)f_2) ...; every theta function for
(S,T) is a uniform limit on W(S,T) of finite linear combinations of functions f'_1 [x] f'_2 with theta functions f'_1, f'_2". The target
version (`TensorTarget`) has the same two clauses, so "The same holds ... of the target" stays correct. "The standard character" changed to
"the standard character of sign -1" (with H and the theta functions of res:P6.S6.R13 (b)), because Appendix A.4.36 (a) calls the sign +1
character "the standard character", while the root needs `IsStdChar D ψ (-1)`. The place of use (lemma in P6_S6_c citing A.5.27) already
treats the two added clauses as "elementary consequences of (Theta1)-(Theta4) and of the uniform continuity of theta functions"; the proof of
A.5.27 does not justify them in words, hence the Ledger rem:A.5.27.ledger.

### A.6.19 (P15_S6) - first root ReciprocityTheory.ChartRestriction.TR.Weyl.weyl

```
    14| theorem weyl : WeylStatement :=
    15|   weyl_of (kCharGT_of (uChar_of sqChar)) blockComb
```
```
    35| def WeylStatement : Prop :=
    36|   ∀ (n : ℕ) (ε : Fin n → Bool) (Λ : Fin n → ℤ), (∀ a b, a < b → ε a = ε b → Λ b ≤ Λ a) →
    37|     ∀ (T : KType ε (fun a => (Λ a : ℝ))) (k : KG ε) (t : Fin n → ℂ), toMK k = Matrix.diagonal t →
    38|       wdenK ε t * kChar T k = numK ε (Λ + rhoK ε) t
```
```
     9| def numK {K : Type*} [Field K] {n : ℕ} (ε : Fin n → Bool) (a : Fin n → ℤ) (t : Fin n → K) : K :=
    10|   ∑ σ ∈ (univ : Finset (Equiv.Perm (Fin n))).filter (fun σ => ∀ i, ε (σ i) = ε i),
    11|     ((Equiv.Perm.sign σ : ℤ) : K) * ∏ i, t (σ i) ^ a i
```
```
    13| def wdenK {K : Type*} [Field K] {n : ℕ} (ε : Fin n → Bool) (t : Fin n → K) : K :=
    14|   ∏ i : Fin n, ∏ j : Fin n, if i < j ∧ ε i = ε j then t i - t j else 1
```
The root is the multiplied-out identity, valid at every diagonal element (in particular the alternating sum vanishes where Delta_K = 0); the
printed (c) asserted the quotient form only for Delta_K(z) != 0. Corrected to: for every z in T, Delta_K(z) tr V(z) = sum, so that tr V(z) is
the quotient when Delta_K(z) != 0. Definitions match (`rhoK` = #{b > a in the same block}, block-preserving permutations, `KType` = irreducible
unitary K-type with a highest weight vector of weight Lambda; the root allows an arbitrary block pattern epsilon, the printed entry the standard
one, which is the same up to conjugation by a permutation). The cited references cover only Delta_K(z) != 0, hence the Ledger
rem:A.6.19.ledger (one line: transposition argument or continuity and density).

## Further remarks (no change made)

- Terminology: "the standard character" has two meanings in the paper: Appendix A.4.36 (a) uses it for psi_Q o Tr with archimedean component
  e^{+2 pi i x} (sign +1), whereas res:P6.S6.R13 defines a standard character by e(x) = exp(-2 pi i sum tau(x)) on A_infinity (sign -1).
  A.5.17, A.5.18, A.5.21 now say "of sign -1"; A.5.27 corrected here; A.5.28, A.5.29 (out of scope) and A.5.30, A.5.31 still say "the standard
  character". For A.5.30 and A.5.31 the first roots hold for every psi, so no statement is affected; the editor may want to unify the wording.
- A.3.16: the first root also produces an optimal dual sigma with values in [0,1]; this is not part of A.3.16 and must come from truncating
  an optimal dual at 1 at the place of use.
- A.5.9 (b) and the other parts of multi-root entries were checked only where they changed on 5-7 Dec; their own roots were not audited.

## CITATION DOUBTS

- A.5.9, proof: "Siegel-Weil ... and Ichino 2004, 2007 for general K-hat_A-finite sections when rk A < rk B <= 2 rk A". As I remember them,
  Ichino's Math. Z. papers (2004, 2007) concern the regularised Siegel-Weil formula and the Siegel-Weil formula for unitary groups; I could
  not confirm from memory which of them states the identity E(g, s_0, Phi) = I(g, Phi) in the absolutely convergent range n < m <= 2n for
  all K-finite Phi. Worth checking in the primary texts.
