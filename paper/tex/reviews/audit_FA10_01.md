# Statement audit FA10_01 (Part 10: S1, S2, S3_a, S3_b, S3_c, S4_a, S4_b, S4_c)

Source of truth: Lean archive `E:/Riemann Hypothesis/lean-archive/lean/src` (read only).
For each result, the printed statement was compared with the first root on its `\Lean` line (for remarks without a `\Lean` line: the declarations the remark itself cites), with definitions and structures unfolded.

Totals: 49 results audited. 38 EXACT, 10 DEVIATION, 1 WRONG, 0 wholly NOT CHECKED (two DEVIATION results have sub-clauses that were not unfolded; these are marked NOT CHECKED below). 11 statements corrected. No ledger remarks were needed: every correction either adds a hypothesis, weakens a claim, or adds a claim that the printed proof already covers (see Details).

Recompiled after editing (all 0 undefined control sequences; the undefined references point to other files, as expected): `P10_S1_audit`, `P10_S3_a_audit`, `P10_S3_b_audit`, `P10_S3_c_audit`, `P10_S4_a_audit`, `P10_S4_c_audit`. `P10_S2.tex` and `P10_S4_b.tex` were not changed.

## Table

| Result | First Lean root | Verdict | What differed | What changed |
|---|---|---|---|---|
| P10.S1.R01 | UpperTheory.GalStar.Tor | EXACT | — | — |
| P10.S1.R01.rem | (cites) GlobalTheory.T.isTameWeilDeligne_iff_wild_charpoly | EXACT | — | — |
| P10.S1.R02 | UpperTheory.Zero.LLC.GoodCusp | DEVIATION | (c) Langlands quotient: the paper said "an ordering of m" (any enumeration). Lean `GlobalTheory.LocGL.IsL` requires an *ordered form* (no earlier segment precedes a later one) | "ordering of m" replaced by "ordered list enumerating m (with multiplicity)" |
| P10.S1.R03 | UpperTheory.Zero.LLC.Pr.dual | DEVIATION | (b) The first conjunct of `Pr.dual` (every multiset of segments has a Langlands quotient) was not stated | Existence clause added at the start of (b) |
| P10.S1.R05.L1 | UpperTheory.Zero.LLC.indEx | EXACT | — | — |
| P10.S1.R05 | UpperTheory.Zero.LLC.junkEx | EXACT | Lean proves it for every place w (the paper's form is a correctly proved special case of that) | — |
| P10.S1.R04.L1 | UpperTheory.Zero.LLC.Pin | DEVIATION | (c)(i) "inertial formula" is defined only for *regular* θ, so the paper quantified only over regular θ'. `TameUniq` quantifies over all characters θ' (stronger). (b) uniqueness of R also matches `resEx` | (c)(i) now quantifies over every character θ' (not assumed regular) satisfying the explicit inertial product formula |
| P10.S1.R04.L2 | UpperTheory.Zero.LLC.Par | DEVIATION | (a) Several conjuncts of `ParOne` were missing: V_χ irreducible; det V_χ = χ∘α_w; the class of χ has central character χ; χ is determined by its class; twist and dual of the class χ∘det | Those conjuncts were added to (a) |
| P10.S1.R04 | UpperTheory.Zero.LLC.cuspEx | EXACT | — | — |
| P10.S1.R06 | UpperTheory.Zero.LLC.recTExists | EXACT | — | — |
| P10.S1.R07 | UpperTheory.Zero.LLC.recTUnique | EXACT | Lean also gives α' = α (stronger form, correctly proved) | — |
| P10.S1.R07.rem | (cites) UpperTheory.Zero.LLC.isRecT_of_isRec | EXACT | — | — |
| P10.S2.R05 | UpperTheory.Zero.LLC.isRecT_of_isRec | EXACT | — | — |
| P10.S3.R01 | GlobalTheory.UPel.HT.Datum | EXACT | — | — |
| P10.S3.R04.L1 | GlobalTheory.T.adjointActions_order_finite_unramified_scheme | EXACT | — | — |
| P10.S3.R04.L3 | GlobalTheory.T.harrisTaylor_auxiliary_symplectic_level_representable | EXACT | — | — |
| P10.S3.R04.L4 | GlobalTheory.T.exists_representingFamily_of_auxiliaryRepresentation | DEVIATION | "Keep the hypotheses of L3" brought in L3's Siegel representability hypothesis. The Lean root does not assume it (weaker paper statement) | Hypotheses are now listed as p, D, (R,b), N, M, e, h from L3, with a note that the Siegel assumption is not needed |
| P10.S3.R04 | GlobalTheory.UPel.HT.exists_repFam_qproj | EXACT | — | — |
| P10.S3.R07 | GlobalTheory.UPel.HT.Model.isProjOver_of_compactB | EXACT | Lean also gives flatness (stronger form, correctly proved) | — |
| P10.S3.R11.L1 | GlobalTheory.Dieu.AbsDet.norm_det_eq_norm_deg | EXACT | — | — |
| P10.S3.R11.L2 | GlobalTheory.T.charpoly_deRhamHomology_endomorphism_eq_map_ladic | EXACT | Finiteness comes from `finite_HdR` | — |
| P10.S3.R11.L3 | GlobalTheory.T.harrisTaylor_typeTj_isogenies_representable | EXACT | — | — |
| P10.S3.R11.L4 | UpperTheory.Gal.crystallineComparison.Mod.esGen_link | EXACT | (b) matches the unfolded `EsGen` / `EsNorm` | — |
| P10.S3.R11.L5 | UpperTheory.Gal.Ord.ordGen | EXACT | — | — |
| P10.S3.R11 | UpperTheory.Gal.crystallineComparison.Mod.tjExF_holds | EXACT | Lean also gives t_j finite (stronger form, correctly proved) | — |
| P10.S3.R06.L1 | GlobalTheory.HTLagr.fil_lagrangian | EXACT | — | — |
| P10.S3.R06.L2 | GlobalTheory.T.harrisTaylor_firstOrder_deformations_basis_count | DEVIATION | The R-scheme structure on Spec k[ε]/(ε²) was left implicit. Lean fixes it as `spMap (algebraMap k (DualNumber k)) ≫ t` (through Spec k), which excludes the other lifts R → k[ε] that come from derivations | (i) and (ii) now state the structure: the composite Spec k[ε]/(ε²) → Spec k → Spec R |
| P10.S3.R06.L3 | GlobalTheory.T.harrisTaylor_exists_glued_firstOrder_deformation | DEVIATION | Same as L2 for Spec(k ⊕ k^{d'}) in (a): Lean uses `spMap (algebraMap k (TrivSqZeroExt k (Fin d → k))) ≫ t` | (a) now states the structure: the composite through Spec k, with the first-order deformations taken in the sense of L2(i). (a) also notes that R need not be Noetherian (the Lean root for (a) does not assume it) |
| P10.S3.R06 | GlobalTheory.UPel.HT.RepFam.smoothOfRelativeDimension | EXACT | — | — |
| P10.S3.R06.notes | (no Lean citation) | EXACT | An expository note. Its claims agree with L1–L3 and R06 as audited | — |
| P10.S3.R09.L1 | UpperTheory.Gal.G3.witEx_holds | EXACT | — | — |
| P10.S3.R09 | UpperTheory.Gal.G3.kSEx_holds | WRONG | (c) The hypothesis "there exist c ≥ 1" dropped the condition that c is prime to p𝗊. Lean's `GoodGrp` requires `LevAt D q r 𝔴 (N₀ * c) 𝔞'`, which makes N₀c prime to q and to p. So the printed result claimed more than Lean proves | "c ≥ 1" changed to "c ≥ 1 prime to p𝗊" |
| P10.S3.R12 | UpperTheory.Gal.crystallineComparison.Mod.congKS_link | EXACT | Lean also gives the degree #Gr and a specific cover (stronger form, correctly proved) | — |
| P10.S3.R13 | GlobalTheory.GalV.HTower | EXACT | — | — |
| P10.S3.R13.rem | (no Lean citation) | EXACT | An expository remark consistent with R13 | — |
| P10.S4.R01 | UpperTheory.Gal.G3.vFin_holds | DEVIATION (part NOT CHECKED) | (e) The vanishing of H^s(Spec K) for K algebraic over k(T) needs k algebraically closed (`GlobalTheory.EtC.C1` has `[IsAlgClosed k]`). The paper left k unqualified. NOT CHECKED: the internals of the Gysin open-complement exactness clause and of `QDual` were not fully unfolded | (e) now reads "algebraic over k(T) for an algebraically closed field k" |
| P10.S4.R04.L1 | UpperTheory.Gal.TranscendenceTraces.wtPt_holds | EXACT | — | — |
| P10.S4.R04.L2 | UpperTheory.Gal.TranscendenceTraces.wtNormal_holds | EXACT | — | — |
| P10.S4.R04.L3 | UpperTheory.Gal.TranscendenceTraces.trChar_holds | EXACT | — | — |
| P10.S4.R04 | UpperTheory.Gal.TranscendenceTraces.all_holds | EXACT | — | — |
| P10.S4.R02 | UpperTheory.Gal.Int.Geo.repEx_holds | EXACT | — | — |
| P10.S4.R05.L1 | UpperTheory.Gal.Mod.esGen_holds | EXACT | — | — |
| P10.S4.R05 | UpperTheory.Gal.Mod.esStep_holds | EXACT | — | — |
| P10.S4.R06 | UpperTheory.Gal.Seam.HT.htSpecGood | DEVIATION (part NOT CHECKED) | (a)(iii) `HTSpecGood` (the dimension identity, the Hodge–Tate decomposition and its functoriality) assumes `∃ d, SmoothOfRelativeDimension d M.p`. The paper had no such hypothesis. NOT CHECKED: the internals of `Frame` (columns, `etMat` / `hodgeMat`) beyond the dimension sum | (a)(iii) is now restricted to X → Spec O_K of constant relative dimension, and functoriality to morphisms of such models |
| P10.S4.R07 | UpperTheory.Gal.Seam.crysStep_holds | EXACT | — | — |
| P10.S4.R08 | UpperTheory.Gal.Int.Geo.jumpStep_holds | EXACT | — | — |
| P10.S4.R09 | UpperTheory.Ru.crystallineComparison.normOfPt' | EXACT | — | — |
| P10.S4.R13.L1.rem | (cites) UpperTheory.Ru.crystallineComparison.testFacts | EXACT | — | — |
| P10.S4.R13.L3.rem | (cites) CrystallineSemistableComparison.crystallineComparison.bInEx | DEVIATION | (C2) said "N ≥ 1 with f ∣ N". `PinEx` gives only `∃ N : ℕ, f ∣ N ∧ …`, so N = 0 is not excluded | "N ≥ 1" changed to "N ≥ 0" |

## Details (DEVIATION and WRONG)

### P10.S3.R09 — WRONG (P10_S3_c.tex, part (c))
Lean evidence (`UpperTheory.Gal.Int.Geo.GoodGrp`, on the `\Lean` line of the result; IntegOfMem.lean:170–182):

    ∀ j, ∃ (c : ℕ) (𝔞' : Ideal (𝓞 D.F)) (K₁ …) (h₁ h₂ …) (N₁ : Lv p), LevAt D q r 𝔴 (N₀ * c) 𝔞' ∧ IsLev L (span {N₀ * c} * 𝔞') K₁ ∧ 𝔞' ≤ 𝔞 ∧ …

`UpperTheory.Gal.Int.Geo.LevAt` (IntegOfMem.lean:151–153):

    def LevAt q r 𝔴 N₀ 𝔞 : Prop := 3 ≤ N₀ ∧ N₀.Coprime q ∧ N₀.Coprime p ∧ 𝔞 ⊔ 𝔴 = ⊤ ∧ ∃ e, uId D q r ^ e ≤ 𝔞

So Lean requires N₀c to be prime to q and to p, that is, c prime to p𝗊. The printed hypothesis said only "c ≥ 1, an ideal 𝔞' ⊆ 𝔞 satisfying the same conditions as 𝔞". The conditions on 𝔞 are coprimality to 𝔴 and containing a power of (𝗊, ω − 𝗋), so the coprimality of c was lost. The printed hypothesis was therefore weaker than Lean's, and the printed conclusion was not what Lean proves.
Fix: "there exist c ≥ 1 prime to p𝗊". Adding a hypothesis cannot invalidate the printed proof, so no ledger is needed.

### P10.S1.R02 — DEVIATION (P10_S1.tex, part (c))
`GlobalTheory.LocGL.IsL` (on the `\Lean` line):

    def IsL 𝔪 π := ∃ h (x : Fin h → IrrGL k) (hd : ∑ a, (x a).1 = N), LFactors 𝔪 x ∧ IsCosocle π (prodIrr x hd)
    def LFactors 𝔪 x := ∃ Δ : Fin h → Segment k, IsOrderedForm Δ 𝔪 ∧ ∀ i, IsLSeg (Δ i) (x i).rep
    def IsOrderedForm Δ 𝔪 := Finset.univ.val.map Δ = 𝔪 ∧ ∀ i j, i < j → ¬ (Δ i).Precedes (Δ j)

The paper defined "ordered" lists in the previous sentence but then required only "an ordering of 𝔪", which reads as any enumeration. Lean requires an ordered enumeration.
Fix: "an ordered list (Δ_1, …, Δ_h) enumerating 𝔪 (with multiplicity)". This is a definition, so there is no proof to repair.

### P10.S1.R03 — DEVIATION (P10_S1.tex, part (b))
`UpperTheory.Zero.LLC.Pr.dual : GlobalTheory.Published.LanglandsDataDualGL`, where

    LanglandsDataDualGL := ∀ k …, (∀ 𝔪 : Multiset (Segment k), ∃ x : IrrGL k, IsL 𝔪 x.rep) ∧ ∀ l x y, IsL l x.rep → DualCl x y → ∃ l', List.Forall₂ SegDual l l' ∧ IsL l' y.rep

The printed (b) stated the contragredient formula and the uniqueness of 𝔪 for each π, but not the first conjunct: every multiset of segments has a Langlands quotient.
Fix: added "every multiset 𝔪 of segments has a Langlands quotient L(𝔪);". The printed proof cites A.7.1 (j), which states that the ordered standard product has a cosocle L(𝔪). The proof therefore already covers the new clause, and no ledger is needed.

### P10.S1.R04.L1 — DEVIATION (P10_S1.tex, part (c)(i))
`UpperTheory.Zero.LLC.TameUniq` (via `tameUniq`, on the `\Lean` line):

    TameSys h g n R → ∀ θ, IsRegularChar g n θ → ∀ V, InFor g n R θ V →
      (∀ j, InFor g n R (θ ^ g ^ j) V) ∧ (∀ θ' : Kˣ →* ℂˣ, InFor g n R θ' V → ∃ j < n, θ' = θ ^ g ^ j) ∧ …
    InFor g n R θ V := ∀ t, V.inePol t = ∏ j ∈ range n, (X - C (θ (R t ^ g ^ j)))

The paper's "satisfies the inertial formula for (R, θ)" is defined only for regular θ, so "any θ' for which V satisfies the inertial formula" quantified only over regular θ'. Lean quantifies over all characters θ', which is a stronger statement.
Fix: (c)(i) now says "any character θ' (not assumed regular) with χ_V(γ) = ∏(X − θ'(R(γ)^{p^c})) for all γ ∈ I_w". The printed proof already covers this. It compares X^{n−1} coefficients and then uses linear independence of distinct characters: θ' occurs on the right-hand side with positive multiplicity, so θ' must lie in the orbit of θ. That argument never uses regularity of θ'.

### P10.S1.R04.L2 — DEVIATION (P10_S1.tex, part (a))
`UpperTheory.Zero.LLC.ParOne` (on the `\Lean` line):

    IsIrrWD (lpOfChar (χ.comp a)) ∧ (lpOfChar …).lpDim = 1 ∧ HasCentralChar (IrrGL.ofChar χ).rep χ ∧ (∀ σ, (… .eig σ).prod = χ (a σ)) ∧
    (DZ (ofChar χ) ↔ TameChar χ) ∧ (TameChar χ → Par a (ofChar χ) (lpOfChar …)) ∧
    (∀ χ', (ofChar χ).tw χ' = ofChar (χ * χ') ∧ lpTwist … = lpOfChar ((χ*χ').comp a)) ∧
    (∀ _, DualCl (ofChar χ) (ofChar χ⁻¹) ∧ lpDual … = lpOfChar (χ⁻¹.comp a)) ∧ ∀ χ', ofChar χ = ofChar χ' → χ = χ'

The printed (a) omitted the following: irreducibility of V_χ; det V_χ = χ∘α_w; the central character of the class χ; injectivity χ ↦ class; and the twist and dual relations on the GL_1 side.
Fix: these conjuncts were added. No ledger is needed. Each added fact is an immediate one-dimensional identity, and the printed proof of (a) ends "Compatibility with twists and duals is immediate from the 1-dimensional definitions".

### P10.S3.R04.L4 — DEVIATION (P10_S3_a.tex)
`GlobalTheory.T.exists_representingFamily_of_auxiliaryRepresentation`:

    ∀ p D R [IsNoetherianRing R] b N M e, 3 ≤ N → N.Coprime p → 3 ≤ M → Odd M → M.Coprime p → e.Coprime p → M.Coprime e → (∀ f, ∃ x, D.EF x = e • f) → HasLevelStructureOfLevel b N (finrank ℤ D.La / 2) M → ∃ F : RepFam b N, IsQProjOver F.s

The Lean root has no hypothesis on the Siegel moduli problem. The printed "Keep the hypotheses and notation of L3" imported L3's Siegel representability assumption, which made the paper's statement weaker than Lean's.
Fix: the hypotheses are now named explicitly (p, D, (R, b), N, M, e, h as in L3), with a note that the Siegel assumption is not needed. Removing an unused hypothesis does not affect the printed proof, which uses only the representing scheme X_{N,M}.

### P10.S3.R06.L2 — DEVIATION (P10_S3_b.tex)
`GlobalTheory.T.harrisTaylor_firstOrder_deformations_basis_count`:

    … (∀ j, ∃ (o' : Obj b N (spMap (algebraMap k (DualNumber k)) ≫ t)) (m' : ObjMap o₀ o' (spMap (TrivSqZeroExt.fstHom k k k))), …) ∧ ∀ (o' : Obj b N (spMap (algebraMap k (DualNumber k)) ≫ t)) m', ∃! c, …

Objects are relative to a morphism to Spec R. Lean fixes the structure on Spec k[ε] as the composite through Spec k (the constant lift). The paper left it implicit, which also admits lifts R → k[ε] twisted by a derivation, and the count (ii) is not what Lean proves for those.
Fix: (i) now specifies the composite Spec k[ε]/(ε²) → Spec k → Spec R induced by k ↪ k[ε]/(ε²), and (ii) says "in the same sense". The printed proof works throughout over k[ε]/(ε²) relative to t, so no ledger is needed.

### P10.S3.R06.L3 — DEVIATION (P10_S3_b.tex, part (a))
`GlobalTheory.T.harrisTaylor_exists_glued_firstOrder_deformation`:

    … → ∃ (o : Obj b N (spMap (algebraMap k (TrivSqZeroExt k (Fin d → k))) ≫ t)) (m : ObjMap o₀ o (spMap (TrivSqZeroExt.fstHom k k (Fin d → k)))), ∀ x ∈ Fil o₀.A, IsFilLiftV m.cart x (LinearMap.pi fun j => f j x)

The hypotheses on the f_j use the same dual-number structure as L2.
Fix: (a) now specifies the composite Spec(k ⊕ k^{d'}) → Spec k → Spec R and refers the first-order deformations to L2(i). No ledger is needed.
Second difference: the Lean root for (a) has `[CommRing R]` and no `IsNoetherianRing`, whereas the lemma's common hypothesis asks for a Noetherian base. The root for (b), `exists_universal_tangent_harrisTaylor_representingFamily`, does assume `[IsNoetherianRing R]`, so the common hypothesis stays, and (a) now says "Here (R, b) need only be a base for D (not necessarily Noetherian)". Weakening a hypothesis of (a) leaves its printed proof valid, because that proof never uses Noetherianity of R; it glues the dual-number deformations. Ledger: none.

### P10.S4.R01 — DEVIATION, part NOT CHECKED (P10_S4_a.tex, part (e))
`GlobalTheory.EtC.C1` (DivisorSupportCondition.lean:102–104):

    def C1 : Prop := ∀ (q : ℕ) [NeZero q] (k K : Type) [Field k] [IsAlgClosed k] [Field K] [Algebra (RatFunc k) K] [Algebra.IsAlgebraic (RatFunc k) K], IsUnit (q : K) → ∀ n i : ℤ, 2 ≤ n → Subsingleton (Ht q (sp K) n i)

The printed (e) said "K a field algebraic over k(T)" without requiring k to be algebraically closed. The adjacent clauses about X/k and R/k require it, but this one did not.
Fix: "algebraic over k(T) for an algebraically closed field k". This matches A.10.1 ("for κ = κ̄ … any field K′ algebraic over κ(T)"). Adding a hypothesis to a classical input needs no ledger.
NOT CHECKED: the full unfolding of the Gysin open-complement exactness clause and of the `QDual` / Poincaré duality data. These sub-clauses received no verdict.

### P10.S4.R06 — DEVIATION, part NOT CHECKED (P10_S4_a.tex, part (a)(iii))
`CrystallineSemistableComparison.HTSpecB.HTSpecGood` (the root `htSpecGood`):

    (∀ M : Model l K.1, M.Sm → (∃ d, SmoothOfRelativeDimension d M.p) → ∃ F : Frame M.q n, ∑ a, F.e a = F.d) ∧
    ∃ Φ : ∀ M, M.Sm → (∃ d, SmoothOfRelativeDimension d M.p) → ∀ F, Matrix …, (∀ M h hd F, F.IsHT (Φ M h hd F)) ∧ ∀ M M' … hd hd' F F' u hu, F.etMat F' … * Φ M h hd F = Φ M' h' hd' F' * F.hodgeMat F' …

Every clause assumes that the model has constant relative dimension (∃ d, SmoothOfRelativeDimension d). The printed (a)(iii) had no such hypothesis.
Fix: (a)(iii) now begins "when X → Spec O_K has constant relative dimension", and functoriality is stated for morphisms of smooth projective O_K-models of constant relative dimension. This is a classical input (Origin R) with no printed proof, so there is no ledger.
NOT CHECKED: the internal structure of `Frame` (columns, `etMat`, `hodgeMat`) beyond the dimension sum, that is, whether the printed "respecting cup products and unit classes, c₁ ↦ dlog" clause is exactly what `IsHT` encodes.

### P10.S4.R13.L3.rem — DEVIATION (P10_S4_c.tex)
`CrystallineSemistableComparison.crystallineComparison.PinEx` (TUnit.lean:82–84):

    ∀ l K r (f : ℕ), 0 < f → ∃ N : ℕ, f ∣ N ∧ Pb.Mid.TeichmullerCongruence r N ∧ ∃ F : Pb.Fac r N, ∀ M, M.Sm → ∀ j, Pin F M j

The Lean statement gives N with f ∣ N, and N = 0 is not excluded. The proof's witness (`PinP.close_dvd`) is N = fr·(f·j) with j coming from `exists_pow_lt_of_lt_one`, so it may be 0. The same argument works for any larger j, so a positive N exists. The printed claim "N ≥ 1" is therefore true but is not recorded in the Lean statement.
Fix: "N ≥ 0 with f ∣ N", to match Lean. This is a remark, so there is no proof to repair.
