# Statement audit FA12_05

Files: `sections/P12_S8_l.tex` (R08c.L1 to R08c.L4, R08c, R08d, R08e) and `sections/P12_S10.tex` (S10.R01, R02.L1 to R02.L3, R02, R03).
Each verdict was reached by reading the first root on the `\Lean` line with `rhq sig` and unfolding, with `rhq src`, every structure and predicate the statement uses.
Both files were recompiled after the edits (`build/P12_S8_l_audit`, `build/P12_S10_audit`). Both report OK with 0 undefined control sequences.

## Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| P12.S8.R08c.L1 | `UpperTheory.V.UnitaryThreeInertia.exists_unobstructed` (and `exists_isUniv` for (b)) | EXACT | none. Unfolded: `Frame`, `Frame.Ok`, `LocVan`, `Marked`, `IsPt`/`CondN`/`Cond`/`Red`/`LocAt`, `CondT`/`CondD`/`CondU`/`TriIn`/`DiagIn`/`Upper`/`Lower`/`kerBar`, `Normalised`/`zmat`/`gstar`, `AdicCont`, `GG`/`sgnAct`/`theta`/`r0`/`tor`, `wt`/`wt1`, `gw`, `ZL`, `selmerCocycles`, `framedTwoCocycles`/`framedTwoCoboundaries`/`Ob`, `Z1`/`Z2`/`H1`/`H2` (continuous), `SmallExt`, `GrMat`, `IsCO`, `PhiCond`, `IsUniv`, `push` | none |
| P12.S8.R08c.L2 | `UpperTheory.V.UnitaryThreeInertia.exists_adapted` | DEVIATION | Weaker than Lean. The printed lemma imposed the hypotheses of L1(b) (ℓ-finiteness) and the local vanishing, finiteness and defect formula on every part. The Lean roots take a given universal `u`, and only `exists_relations` needs `LocVan` and `Count`. O-linearity of `D_{α0}` is stronger than Lean's `→+` statement, but it is true: the Lean construction is O-linear | the hypotheses now attach only to the parts that need them |
| P12.S8.R08c.L3 | `UpperTheory.V.UnitaryThreeInertia.exists_hostFrame` | DEVIATION | (d) The letter i had two meanings: i≥1 is the twist integer, and the field was written K:=Q(i). A_v (places) was beside A (an abelian group). Hypothesis (iii) on q0 was imposed on all parts, but Lean needs `XData` only for `HostXpp` (the first assertion of (c)) | Q(i)→Q(√−1) (also in the proof); abelian group renamed 𝖠; (iii) marked as needed only for the first assertion of (c) |
| P12.S8.R08c.L4 | `UpperTheory.V.UnitaryThreeInertia.abstract_count` | WRONG | (b) The property 𝒢 was not Lean's `BPrime_s`. The printed 𝒢 asked that ρ itself be automorphic "of weight (i,0,−i) and level dividing N". Lean asks that the twist ρ⊗χ̄_cyc^{-1} be `IsAutCsdA` (`AutCsd0` ∧ `WitA`), with no weight or level clause. The definition of "rigid" did not match `Frame.Rigid`. The definition of "characteristic-0 framed point" used "framed point" over rings for which L1 does not define it. The i clash with Q(i) recurred. (a) was stated only for the host frame (Lean: any frame with `Ok`, `LocVan`, `Count`, `VanE`, `Cl1`, `Xpp`). (b) required hypothesis (iii) of L3, which `HostData` does not contain | definitions of characteristic-0 point, rigid and 𝒢 rewritten to match Lean; (a) generality stated; (b) needs only L3(i),(ii); Q(√−1); **Ledger** added after the proof |
| P12.S8.R08c | `UpperTheory.V.Z.J.count_v_of_printed_bound_k_reduced_unitary_lift` (`CountV` → `CountShape`, `CaseV`, `R1`, `VLe`, `Vlen`, `Vn`, `nrm`, `eO`, `evenSet`, `Host.H`, `Big`, `c2`, `n0`, `f0`, `th1`) | EXACT | none (the statement-level ∀Ω over algebraic closures of ℚ is implicit in V'_N) | statement unchanged; Q(i)→Q(√−1) in the proof (notation clash with i) |
| P12.S8.R08d | `UpperTheory.V.HV.pointHV_of_counts` (`PointHV`, `SumOut`, `SumIn`, `Host`, `Host.N`, `Big`, `LayerLe`, `PlusLe`, `VVplusLe`, `hostCond`) | EXACT | none | none |
| P12.S8.R08e | `UpperTheory.V.HV.thmHV_of_counts` (`ThmHV`, `Jchi`, `BConst.J`, `BConst.R`, `IsBWindow`, `BaAt`, `BbAt`, `HVAt`, `Bchi`, `Lchi`, `pK`, `hStar`, `pOne`, `ordC`; proof `thmHV`) | DEVIATION | Weaker than Lean: the printed theorem was stated for "the constant bundle of R13". Lean proves `ThmHV K Ct` for every `K : BConst` (C_K>0), and the window property is a hypothesis. The note "R_ℓ ≥ 1 by R13" holds only for the bundle of R13 | bundle generalised to any (R_0, R_ℓ, C_K>0); note qualified |
| P12.S10.R01 | `UpperTheory.V.JointWin` (`admitted`, `PrimePair`, `InRange`, `BaAt`/`BoundedHeightTwoPlaceCondition`/`VVat`, `HVAt`/`VVplusLe`, `IsCompField`↔`IsChiField`; `jointWin_of`, `jointWin_of_counts`, `ThmBab`, `ThmHV`, `BConst`) | EXACT | none | none |
| P12.S10.R02.L1 | `UpperTheory.V.isCMField_of_isChiField` (and `conductor_bounds_of_isChiField`, `condF`, `IsChiField`, `PChar`) | EXACT | none | none |
| P12.S10.R02.L2 | `UpperTheory.V.admissible_of_pageN` (and `log_mul_le_rpow_of_winPair`, `eventually_winPair_gt_power`, `log_conductor_mul_height_le_of_pageN`, `PageN`, `WinPair`) | EXACT | (b) Y0>1 is a trivially proved strengthening. (d) m≥1 and q,d≥1 are equivalent to Lean's form, because 1≤N≤2^{e+2}mqd forces them | none |
| P12.S10.R02.L3 | `UpperTheory.V.minusBound_le_exp_of_log_le` (`minusBound`) | WRONG | (a) A totality convention was dropped. Lean sums over `o.primeFactors.erase 2`, and `primeFactors 0 = ∅`. The printed sum over primes ℓ∣ord with "ord∈ℕ" runs over all odd primes when ord=0, so for C>0 the claim is false or ill-defined there. The definition also used log(t_0N) for arbitrary integers. Separately, n_E≥1 is weaker than Lean's n≥0 | ord≥1 and N,t_0≥1 in the definition and in (a); n_E≥0 allowed |
| P12.S10.R02 | `UpperTheory.One.vwin_of_row` (`VWin`, `VWinAt`, `VAt`, `VVle`, `WinPair`, `PageN`; `vwinAt_of_joint`, `ThmBc`, `thmBc_iff`, `vvle_of_parts`) | EXACT | (a) X_0≥2 is a trivial strengthening; the hypothesis `Row0b` is Theorem G, discharged in Lean by `galoisLocalGlobalStrong_recParameter` (`everyCharacter`). (b) The refined three-part bound is a stronger form, correctly proved: `vvle_of_parts h2 hm hp` gives it with `minusBound` itself, and it is then ≤ exp(x^ε/2) | none |
| P12.S10.R03 | none (remark) | EXACT | No Lean root. (a) was checked by archive search: there is no "Vandiver" anywhere, and no algebraic K-groups of rings of integers. (b) and (d) were checked against the printed statements they cite (S4.R06(b) with den(N,i+1)=N·(i+2)#; S5.R02(a),(c); S1.R05(b),(c)). (c) is classical orientation and is correct | none |

Counts: 13 audited; 8 EXACT, 3 DEVIATION, 2 WRONG, 0 NOT CHECKED.

## Details for DEVIATION and WRONG

### P12.S8.R08c.L2 (DEVIATION)
- `exists_adapted : F.Ok → ∀ g₁, F.Marked g₁ → ∀ R [IsCO O R] u, F.IsUniv g₁ u → ∃ W : WPres O ℤ R, F.Adapted u W ∧ Frame.Minimal W`. It has no `PhiCond`, no `LocVan` and no `Count`. `hasOrigin` and `mprime_coord` likewise need none of them.
- `exists_relations : F.Ok → F.LocVan → F.Count → … → ∃ f : (j:ℤ) → Fin (finrank (F.Ob j)) → MvPowerSeries …, (∀ j i, f j i ∈ wtPart O W.wt j) ∧ ker W.π = Ideal.span (⋃ j, range (f j))`. Lean gives exactly dim Ob(j) generators in weight j; the printed "m_j ≤ dim Ob(j)" follows from this.
- `mprime_coord` gives `d : F.ShaO a →+ (W.σ → O ⧸ (a))`. It is injective, vanishes off weight −1, and kills the linear terms of ker π. Its construction is `d x i = (Tm·psi)•N x.1 (g i)` with `N : H1 →ₗ[O] …` from the private `exists_norm`, so d is O-linear. The printed "embeds O-linearly" is therefore a correct stronger form.
- `wpart` matches the printed R_j: conjBy (tor t) gives diag(t,1,t⁻¹)·M·diag(t⁻¹,1,t) for both signs, since θ fixes the torus.
- The proof is unaffected.

### P12.S8.R08c.L3 (DEVIATION)
- `HostData l e ψ o₁` consists of l≠2, 1≤e, Even N, ψ(−1)=(−1)^e, 1≤o₁, `comp r (th0 l ψ)^(2o₁)=1` for odd r, `8 o₁ v² < 2^{c2 ψ}` for v∈`Tb l ψ`, and 4≤c2. It contains no q0.
- `HostXpp` additionally takes `∀ q, XData l ψ q →` with `XData = 0<q ∧ cond(th1²) ∣ q ∧ 2(lq)·4^{n0} ≤ 2^{c2}`. So (iii) is needed only for H¹_Sel(F,−2)=0.
- `IsHostFrame`: η∘π = `eta4` (χ₄), and Ψ∘π = `Chr.Psi l e (dirG ψ)` = cyc^e·θ_φ. The fixed field of ker η is ℚ(√−1), while e (the paper's i) is the integer twist. The printed "Q(i)" therefore read literally as ℚ.
- All other clauses match: `Cl1`, `VanE` (with `IsCoc`, `cob`, `gw`), `vlen_le` (`shaLen a = length (ShaO a)`), `Count`/`defect`, `LocVan`, `PhiCond`.

### P12.S8.R08c.L4 (WRONG)
- `Frame.Rigid r` reads: ∀ y continuous with `IsCoc r y`, ∀ r' with `IsDeform (r⊗K[ε]) (ε y) r'` (same sign components, r'.mat = (1+εy)·r.mat), if y vanishes on `loc v (Nv v)` for v∉Tb, and `∃ h, TriIn (ηv vl) (Ψv vl) (Iv vl) (r'∘loc vl) h`, and `∀ v∈Sb, ∃ h, DiagIn …`, then `∃ X, y = cob r X`.
  - `TriIn` asks for upper-triangularity on all of D_v∩ker η and diagonal values Ψ^{wt1} on I_v∩ker η.
  - h is arbitrary in `TriIn` (no `InHat`).
  - The printed version said "framed deformation". It put the conditions "ordinary on I_{vℓ}" and "inertial-diagonal on I_v", on inertia only, without saying on which object. It did not say whether h ≡ I.
  - Rigidity is a hypothesis in (a)(2) and a conclusion in (b)(i), so any mismatch makes one of them differ from Lean. The definition was rewritten to follow `Frame.Rigid` clause by clause.
- `IsCharZeroPt g₁ r` reads: `∃ A : Subalgebra O K, IsDiscreteValuationRing A, Module.Finite O A, t : Kˣ, r'`, with `F.IsPt g₁ r'` and `push A.val r' = conjBy (tor K t) r`.
  - `IsPt` only needs `IsLocalRing A`. A may have residue field larger than k, where L1's "framed point" is not defined.
  - In the printed text, r over ℚ̄_ℓ was also called a "framed point".
  - The definition now says "homomorphism … satisfying all conditions defining a framed point (with 𝔪_A)".
- (b) Lean's 𝒢 is `UpperTheory.V.Aut.BPrime_s K ι a`, which consists of three clauses:
  - `opens`: MatIrr on every open U ≤ ker η₄;
  - `cyc`: MatIrr on ker η₄ ⊓ ker cyc;
  - `aut`: `Af.AutOnAlt K ι (−1) a` = ∃ ρ : G_K → GL₃ with `IsAutCsdA ι (tw ρ (cycBar^(−1)))`, where `IsAutCsdA = AutCsd0 ∧ (Continuous → WitA)` and `AutCsd0` = ∃ cuspidal π, `IsRegAlg`, `DualIsConj`, `AttC ι r π`.

  The property mentions no weight (i,0,−i) and no level dividing N, and it concerns the twist ρ⊗χ̄_cyc^{-1}, not ρ. The roots behind (b) are `ThmS6_s` (via `unitary_lift_of_reduced_core`), `HostRigid_s` (via `hostRigidUE_alt`) and `HostNumber_s` (via `hostNumberUE_alt`). All three quantify over ι, and none uses `XData`.

  The printed "σ∈ker η, image of Frob_w^{-1}" is a correct strengthening of `∃ φ`: the Lean proof takes `toGS σ⁻¹` with `σ ∈ (eta4 Ω).ker` and `IsFrob B (p^2) σ`.
- (a) The generality of `abstract_count` (any frame with `Ok`, `LocVan`, `Count`, `VanE`, `Cl1`, `Xpp`, R₀ finite, `LemmaM`, `LemmaM'`) is now stated in one parenthetical sentence. The bound on V'_N stays tied to the host frame.
- Ledger: the proof of (b)(i) must describe what R08 supplies as exactly the corrected 𝒢: the cyclotomic twist, the window-unlinkedness clauses of R21.D2(e), and the two irreducibility clauses. The parenthetical "weight (1,0,−1), level dividing N" in the proof of R08c must go. The rigidity arguments must be read with the precise definition.

### P12.S8.R08e (DEVIATION)
- `thmHV_of_counts … (K : BConst) {Ct} (hC : 0 < Ct) : ThmHV K Ct`, where `BConst = ⟨R0, Rl, CK, CK_pos⟩`. It holds for every bundle; the proof `thmHV` uses only `BConst.J_pos`, and the window `IsBWindow K …` is a hypothesis.
- The layer exponent is `Nat.log l (K.Rl l (Lchi ψ l)) + 3`. Here `Nat.log l 0 = 0`, which the printed convention ⌊log_ℓ 0⌋:=0 already states.
- X0 = `2 ^ Jchi K Ct eps ψ` matches the printed X_0:=2^{J_ψ}, and C = `(C:ℕ)` matches C≥0.
- The proof is unaffected.

### P12.S10.R02.L3 (WRONG)
- `minusBound C o n N t := 3 n t² log(tN) + C ∑ l ∈ o.primeFactors.erase 2, l n² t² log(t l N)²`.
- `minusBound_le_exp_of_log_le : ∀ C (o : ℕ), ∃ K ≥ 0, ∀ n N t W, 1 ≤ N → 1 ≤ t → n ≤ N → log(Nt) ≤ 2W → minusBound C o n N t ≤ K exp(8W)`.
- Printed (a) said "ord∈ℕ" with the sum over ℓ∣ord. At ord=0 every prime divides 0, so the sum diverges: for C>0 the claim is false or meaningless there, whereas Lean has `Nat.primeFactors 0 = ∅`. The proof's K = 3+|C|∑ℓ³ is also infinite at ord=0.
- The correction keeps ord≥1, which is the only case used (ord(ψ)≥1 in R02), and allows n_E≥0 as Lean does.
- The proof remains valid.
