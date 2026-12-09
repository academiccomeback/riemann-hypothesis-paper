# Statement audit, batch P0_d

File audited: `tex/sections/P0_S1.tex`, only the results changed or added by the closing edit (`reviews/closure_P0.md`, section "Numbered results whose statement was changed or added"): P0.S1.R05 with the conditions (Z), P0.S1.R08 (b), P0.S1.R09, the new definitions P0.S1.R09.D1, D2, D3, and the remarks P0.S1.R11, P0.S1.R12.
Source of truth: the Lean archive under `lean-archive/lean/src`, read with `rhq.py sig/src/file` and `rhx.py`. For R12 (a) the three public pages were fetched read-only on 24 November 2026 at about 03:10 UTC. For R11 the written Part XIV (`tex/sections/P14_*.tex`) and P11.S5.R11 were read.
The file compiles after the edits (`build_section.py sections/P0_S1.tex --name P0_S1_audit`): 33 pages, 0 undefined control sequences, 0 multiply defined labels, 78 undefined references, all to other files (those to Part 0 are to §2).
Scratch: `tex/build/scratch_audit_P0_d/` (`P0_S1.before.tex`, the file before this audit; `P0_S1.diff`).

Verdicts: EXACT (says what Lean says), DEVIATION (differs, statement remains true), WRONG (false or not what the source says).

## 1. Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| P0.S1.R05 Theorem B, with (Z) | `UpperTheory.Comparison₂.core_gm` | DEVIATION (by design, declared; as in audit a) | The letter change X' to X_♭ is consistent in (Z2), (Z3), the sentence after (Z) and the theorem. (Z1) to (Z5) re-read against `ch_core`, `SizesA`, `ThinScales`, `CostWindows`, `RestSize`: agree. As before, the printed theorem is not the first root but the step `Deduction.ch_core` of its proof, and the text says so and states the first root | nothing |
| P0.S1.R08 Theorem D, part (b) | `UpperTheory.Top.TopG` (part (b): `Deduction.ch_top` with `tiedCore_of_chainTied`) | EXACT | The letter change is consistent. Hypotheses = `LargeX`; conclusion = `ch_top` with `CErr = eDiv + eLoss + 3`, raised to (e_D+e_L+3) as in lines 38 to 60 of `core_gm`; (Z1) from `ErrWindows0`, (Z2) at every class from `GrowthInequalitySizes` (`NodeSizes`), Thick ⊆ A_0 from `digit_mem_cyclic_subgroup` | nothing |
| P0.S1.R09 Theorem G | `UpperTheory.Gal.Int.galoisLocalGlobalStrong_recParameter : Row0b recT` | DEVIATION | Clauses (1), (2), (3) agree with `PropsB`, `AwayB`, `AboveB` field by field, including the new wording of (3). But clause (2) uses WD(ϱ|W_{E_w}) at w ∤ ℓ, an object defined nowhere in Part 0, and Lean's `wdOf` is total by a convention (trivial class of dimension n when no class is attached) that was dropped silently. In the second half of (3) the phrase "at the embeddings τ induced by the datum" was missing after the Hodge–Tate weights (τ unbound) | Definition of the class at w ∤ ℓ added as a paragraph before the theorem, with the convention and the reason why it is not applied (ϱ continuous); pointer added in (2); phrase and pointer to D3 (5) added in (3); the sentence after the theorem names the new paragraph |
| P0.S1.R09.D1 local Artin maps, law for inertial types | `GlobalTheory.RecT.TypeLaw` | EXACT | (1) = `IsGlobalArtin` (5 fields), (2) = `IsLocalArtin` (5 fields), (3) = `TypeLaw` binder by binder; preamble = `Weil`, `ActsAs`, `deg`, `Ine`, `WDRep`, `WD`, `mono0`, `charPol`. One letter: the block size in (vi) was italic a, the local Artin map upright a | block size renamed b |
| P0.S1.R09.D2 period systems | `Formalism.BasicNotions.LocPrime` | EXACT | (1) = `LocRings` + `LocPrime` + `PeriodData`, (2) = `LocAinf`, (3) = `Formalism.Per` and `Reformulated.AutPerF`, (4) = `LocTied`; every field has its axiom and every axiom its field (table in §2). One letter: upright F was the Witt vector Frobenius while "the letter F always denotes" a field | Frobenius of A_inf renamed φ_inf (three places) |
| P0.S1.R09.D3 admissible period data and the notions formed with them | `Formalism.BasicNotions.LocBridge` | EXACT | (1) = `LocBridge` + `Pst.Induces`; models = `IsModel`, `repE`; (2) = `IsCrysAt`, `IsdRAt`; (3) = `IsInduced`, `IsJumpsAt`, `multV`; (4) = `Bst`, `actSt`, `phiSt`, `monSt`, `Dpst`, `IsPstAt`; (5) = `wdAt`, `wdPst`, `wdRep`, `weilD`, `trivWD`. In (3) the field L' of "induced through (L', τ')" was not declared; in (5) the space was called sans-serif W next to the Weil group W_{E_w} | L' declared (any subfield of finite degree, as in Lean); the space renamed M |
| P0.S1.R11 second level (remark) | `UpperTheory.Top.topDesWin` | EXACT (for what was checked, see §4) | nothing found: nine closed hypotheses, order of the proof, `2 3 2 0`, the ninth property discarded (`intro _ hN`), the record (six data, forty properties), (H1) to (H5) with 60 and 53 statements, the three kinds of exceptions and the eight unassigned statements, 26 rows and 8 family-free statements, the dependency lines | nothing |
| P0.S1.R12 exposition (remark) | `riemannHypothesis` | WRONG in one sentence of (a) | "One run was reported as still in progress": the verification page has two rows with the status "running", one for the five theorems and one for the combination with a formalization of Robin's and Lagarias's criteria. Every other sentence of (a) agrees with the three pages | The item now says "Of the checks of the five theorems, one ..."; one sentence added on the further checks of the page and their unfinished run |

Totals: 8 results audited; 5 EXACT (R08 (b), D1, D2, D3, R11), 2 DEVIATION (R05 by design and unchanged; R09 corrected), 1 WRONG (R12, one sentence, corrected). Text of 5 results edited (R09, D1, D2, D3, R12); in D1, D2, D3 the edits are one letter each and one declared field. No proof became incomplete; no Ledger remark was added.

## 2. Details and Lean evidence

### R05 (Theorem B) and (Z)

`Deduction.ch_core (C ε CE Ko c M) (hC : 0 ≤ C) (hε : 0 < ε) (hc : |c| ≤ 1) : ∃ x1, ∀ x ≥ x1, ... HostFactsS D S → 0 < b → 0 ≤ aE → 0 < k → (m:ℝ) ≤ x^(1/2+ε/2) → x*m ≤ k → SizesA A0 TT T2 a w N x b b' η X' θ → ThinScales D ell X' θ → CostWindows x (fPl H) b η θ → RestSize ε x |H| |TT| |T2| m b k aE → (∀ s ∈ T2, s ∈ A0) → CharsA ... → (∀ u ∈ A0, gapA ... u ≤ x^(C*ε) * errorBracketSizeWindows ...) → GmA ... ≤ x^(1/2+(C+3)*ε) + SigA ...`.
(Z1) = the five scalar hypotheses. (Z2) = `SizesA` (`0 ≤ η ∧ 0 < X' ∧ 0 < b' ∧ b'*X' ≤ x*b ∧ 0 ≤ θ ∧ (∀ t ∈ TT, |a t / b - x| ≤ 1) ∧` positivity on Φ, the thick window, the thin bound `≤ 2*b'`, `a t / w ≤ N`). (Z3) = `ThinScales : ∀ ψ y, X'/3 ≤ y → ‖GPsi D ell ψ y‖ ≤ y*θ`. (Z4) = `CostWindows x f b η θ : 2*f*(x+1)*θ ≤ 1/x ∧ 6*f*(x+1)*(η+1) ≤ b/x` with f = 2n. (Z5) = `RestSize`. The Lean variable is `X'`; the paper's letter is now X_♭ everywhere, with the sentence after (Z) saying that these letters are free. The first root `core_gm` is the combination with the tied package, stated in the text after the theorem; unchanged since audit a.

### R08 (b)

`Deduction.ch_top ... (h5 : LargeX Dd.x Dd.ε K C.cHH eK) (u : U0) : gapA D N ell TT a w (tr u) ≤ Dd.x ^ (CErr C * Dd.ε) * errorBracketSizeWindows ...`, `LargeX x ε K cHH eK := Real.log x ≤ x^ε ∧ KBig K cHH eK ≤ x^ε`, `KBig = 200*(1+K)^2*(1+cHH)*(1+eK)`, `CErr C = C.eDiv + C.eLoss + 3`. `tiedCore_of_chainTied` takes the tie apart with `tr = id` (all classes of A), `NodeSizes` at every class, and T2 ⊆ A0.

### R09 (Theorem G)

`Row0b Rc := ∀ E Ω [IsCMField E] [IsAlgClosure E Ω] l ι a, 1 ≤ a → ∀ π χ, (CG.mk π).IsRegAlg → PolarizedPair π χ → ∃ r wt HT, PropsB Rc π ι r wt HT`.
Clause (3) is the field
`above : ∀ (P : LocPrime l) (AI : LocAinf l P), Nonempty (LocTied l P AI) → ∀ w A (h : IsPlaceOver A w) (O) [CommRing O] [Algebra ℤ_[l] O] [TopologicalSpace O] (Bw : LocBridge l E Ω (Dec A) O) (hj : Pst.Induces Bw), AboveB Rc π ι r HT P h Bw hj`
with
`crys : ∀ σ, π.IsLocComp w σ → SmGL.IsSpherical σ.ρ → IsCrysAt P Bw (r|Dec) ∧ IsdRAt P Bw (r|Dec) ∧ ∀ τ LL' τ', IsInduced Bw τ τ' → IsJumpsAt P Bw (r|Dec) τ (HT τ)`
`nice : ∀ σ, π.IsLocComp w σ → ∀ rc, Rc h rc → ((IsQpBig w a ∧ TmW y ∧ Sqf y) ∨ Tor y) → y.mono0 → IsdRAt ∧ IsPstAt ∧ (∀ τ LL' τ', IsInduced Bw τ τ' → IsJumpsAt ... τ (HT τ)) ∧ AwayB (wdAt P ι Bw h hj (r|Dec)) y`, y = `rc (algNorm σ)`.
The printed clause (3) says this: the period system is (P, AI, Nonempty LocTied), the rest of the datum is (O, Bw, hj); the guard in (3) is `IsQpBig w a` (n, not dim y) and the guard inside "the three clauses of (2)" is `IsQpBig w y.lpDim`; there is no unconditional de Rham clause (the design sketch of P10.S9.R01 has one; the printed statement rightly follows Lean).
What differed:
1. `wdOf (_hl) ι r := if H : ∃ x : WD h, IsWDOf ι r x then H.choose else WD.mk (WDRep.diag h fun _ => 1)` (`…/AutomorphicMembership/WeilDeligneParamMonodromyEqZeroIff.lean:352`). `IsWDOf ι r x := ∃ t, IsTameChar t ∧ ∃ φ (hφ : deg φ = 1), ∃ N a, IsMonodromy t r N ∧ IsFrobSS (fun g => toEndC ι (wdMat t hφ r N g)) (toEndC ι N) a ∧ WD.mk a = x`, with `IsTameChar t := Continuous t ∧ Surjective t` (t : Ine →* Multiplicative ℤ_[l]), `IsMonodromy t r N := IsNilpotent N ∧ ∃ U open in Ine, ∀ σ ∈ U, r σ = exp (tval t σ • N)`, `wdMat t hφ r N g = r g * exp ((-tval t (inePart hφ g)) • N)`, `inePart hφ g = (φ ^ deg g)⁻¹ * g`, `IsFrobSS ρ N a := a.N = N ∧ ∀ g, Commute (a.ρ g) (ρ g) ∧ IsNilpotent (ρ g - a.ρ g)`. Part 0 used WD(ϱ|W_{E_w}) in (2) without a definition and without the convention. The convention is never applied to ϱ: `wdOf_laws : ... Continuous (fun g => (r g : Matrix ..)) → ... IsWDOf ι r (wdOf h hl ι r) ∧ ...` and `PropsB.cont : Continuous r` (the archive passes from one to the other by `Units.continuous_val.comp`). Uniqueness: `IsWDOf.unique`. The added paragraph states exactly these definitions, the uniqueness, the existence for continuous r, the convention, and that it is not applied.
2. Second half of (3): the weights were stated "with Hodge–Tate weights HT_τ" with τ unbound; Lean has the same quantification over induced τ as in the first half. Phrase added.

### D1

`IsGlobalArtin art`: `quot : IsOpenQuotientMap art`; `ker : art.ker = ((diagUnits E).range ⊔ infConn E).topologicalClosure`, `infConn` = image of the connected component of 1 of `(InfiniteAdeleRing E)ˣ`; `ine`, `frob`, `dec` for every v and every A with `IsPlaceOver A v`, with `IsUnitAt : Valued.v x = 1`, `IsUnifAt : Valued.v x = exp (-1)`, `IsFrob A q σ : σ ∈ Dec ∧ ∀ x integral, v(σ x - x^q) < 1`, `toAb σ⁻¹` in `frob`; `Gab = TopologicalAbelianization (G E Ω)`.
`IsLocalArtin h a`: `surj`, `cont` (on `Ine`), `ord_eq : ord (a σ) = -deg σ` with `ord x = -log(valuation x)` (the normalised valuation), `factor` (`IsSmooth ξ` = the set {σ ∈ Ine | ξ σ = 1} is open; `IsSmoothChar χ` = open kernel), `glob`.
`Weil h = weilSub A (normV w)`, `ActsAs A q σ a b := σ ∈ Dec A ∧ ∀ x integral, v((σ x)^(q^b) - x^(q^a)) < 1`, `deg σ = a - b` (well defined by `ActsAs.unique`); `Ine_le_Weil`.
`WDRep`: `smooth : IsSmooth ρ`, `semisimple`, `nilpotent`, `comm : ρ σ * N = (normV w)^(deg σ) • (N * ρ σ)`.
`TypeLaw` (text identical in `GlobalTheory.RecT` and in `UpperTheory.Zero.LLC`; Theorem G uses the second through `recT := fun h rc => UpperTheory.Zero.LLC.IsRecT h rc`): binders E', g, w', h', i (continuous), n > 0, `(g : 𝓞 E') ∉ w'^2`, `normV w' = g^n`, a' with `IsLocalArtin h' a'`, K with `Algebra (ZMod g) K`, red surjective with kernel w', θ with `IsRegularChar g n θ` (θ^(g^i) pairwise distinct for i < n), τ with `IsCusp τ.character` (`0 < d ∧ IsIrr χ ∧ ∀ a, 0 < a → a < d → res a (d-a) χ 1 1 = 0`, `res` = g^(-ab) times the sum over the block unipotent matrices), the character formula `(-1)^(n-1) * ∑ j < n, θ (z^(g^j))` at elements with irreducible characteristic polynomial, σ with `Inflates (σ.ρ ∘ GL.map i) τ`; conclusion `mono0 ∧ ∀ t ∈ Ine(E') A, x, z, red x = z → Valued.v (a' t - x) < 1 → inePol (t) = ∏ j < n, (X - C (θ (z^(g^j))))`. `inePol` has the convention value 1 outside the Weil group; here t lies in the inertia group, so it is not applied. All as printed.

### D2: field by field

| printed | Lean |
|---|---|
| rings B, B_dR and their algebra structures | `LocRings` (B, BdR, `aQB`, `aUB`, `tUB`, `aOdR`, `aQdR`, `tQdR`); F_0- and F-structures by the instances `maxUnramifiedCrisAlgebra`, restriction from `Om l` |
| act_B, act_dR, φ, inc, t, χ_cyc | `actQ`, `actQdR`, `φB`, `ιB`, `tB`, `χQ` |
| fr_F, Fil_F^a | `(PD K).σ`, `(PD K).Fil` |
| (ζ_m), v_F | `ζQ`, `v` |
| (P1) | types of `(PD K).actB : G →* (B ≃ₐ[K₀] B)`, `actdR : G →* (BdR ≃ₐ[K] BdR)`, `ι : B →ₐ[K₀] BdR` with `PD_actB`, `PD_actdR`, `PD_ι`; `actQ_Kur`; `actQdR_Om` |
| (P2) | `σ_bij`, `PD_σ` |
| (P3) | `invB`, `invdR` |
| (P4) | `φ_inj`, `φ_K₀`, `φ_comm`, `PD_φ` |
| (P5) | `ι_inj`, `ι_comm` |
| (P6) | `Fil_anti`, `one_mem`, `Fil_mul`, `Fil_exh`, `Fil_sep`, `Fil_G`, `PD_Fil` |
| (P7) | `t_unit`, `t_act` with `PD_χ`, `t_φ` with `PD_p`, `mem_filtration_one`, `not_mem_filtration_two`, `period_datum_t_eq` |
| (P8) | `fund` |
| (P9) | `χQ_cyc` |
| (P10) | `ζQ_zero`, `ζQ_succ`, `ζQ_one` |
| (P11) | `v : AddValuation ↥LL.1 (WithTop ℚ)`, `v_l`, `v_O` |
| said after (P11) | `p`, `hp`, `finK₀`, `finK` and the tying equations `PD_*` |
| (A1) | `actC_ext`, `actC_norm` |
| (A2) | `actT_coeff` |
| (A3) | `ζ_zero`, `ζ_succ`, `ζ_one`, `ε_coeff`, `ζ_eq` |
| (A4) | `ιA_inj`, `ιA_act`, `ιA_φ` |
| (A5) | `ainf_image_mem_filtration_zero`, `ainf_image_mem_filtration_one_iff` (`frobeniusEquiv.symm ε`) |
| (A6) | `ιA_teich` |
| (T1) | `zB`, `zD` (`Comp.zB`, `Comp.zD`: through A_inf) |
| (T2) | `om` |
| (T3) | `actB`, `actD`, `frob` |
| (T4) | `incl : Per.IsCrisDR` (`on0`, `bdd`) |
| (T5) | `fil` |
| (T6) | `t` (`Per.IsLog`: `BdRPlus.log` of the Teichmüller element of ε, `eval_log`, `truncLog`) |
| (T7) | `ιA` |

Fontaine's rings: `BdRPlus = AdicCompletion (ker AinfInv.theta) (AinfInv)`, `BdR = FractionRing BdRPlus`, `BdR.fil i = filNat i.toNat / filNat (-i).toNat` (quotient of submodules), `acrisZero = Algebra.adjoin {γ_n(x) | θ x = 0}`, `Acris = AdicCompletion (span {p}) AcrisZero`, `BcrisPlus = Localization.Away p`, `Bcris = Localization (periods)`, periods generated by `Acris.logTeich ε` for ε in the kernel of the untilt with `IsPrimitive ε` (`untilt (frobeniusEquiv.symm ε) ≠ 1`), `logPartial N = ∑ k < N, (-1)^k k! γ_{k+1}(u-1)`; Galois action by functoriality (`Action.lean`, `BdR.map`, `Bcris.map`); Frobenius by `AcrisZero.frob`, `Acris.frob`, `Bcris.frob`. All as printed.

### D3

`LocBridge`: `Kw`, `j : Ω →+* Om l`, `j_E`, `j_dense`, `e : ↥Gw ≃* ↥(GK Kw)`, `e_cont`, `e_symm_cont`, `e_comm`, `LL`, `LL_split`, `eO : O ≃+* ↥(OL LL)`, `eO_alg`, `eO_cont`, `eO_symm_cont`; `Induces Bw := ∀ x, x ∈ A ↔ ‖Bw.j x‖ ≤ 1`. Lean asks only for a topology on O; "topological ring" in the text is implied by the homeomorphism `eO`.
`IsModel Bw r LL' r' := Bw.LL.1 ≤ LL'.1 ∧ mapRep (algebraMap LL' (Om l)) r' = r`; `repE` = the matrices `r' (e.symm g)` on column vectors.
`IsCrysAt := ∃ LL' r', IsModel ∧ finrank LL' (Dcris) = finrank ℚ_[l] (K0 Kw) * finrank LL' V`; `IsdRE : finrank LL' (DdR) = finrank ℚ_[l] Kw * m`; `IsInduced Bw τ τ' := ∀ x : E, τ x = τ' ⟨j x, _⟩`; `IsJumpsAt τ J := ∃ LL' r', IsModel ∧ IsdRE ∧ ∃ τ', IsInduced Bw τ τ' ∧ ∀ n : ℤ, (J.count n : ℤ) = multE τ' n`; `multV = finrank (FildR τ a) - finrank (FildR τ (a+1))`, `FildR τ a = DdRE τ ⊓ FilV a`.
`Bst = Polynomial P.R.B`, `actSt g = stHom (actQ g) (X + C (kummer g • tB))`, `IsKummer g c := ∀ m, g (lRoot m) = ζQ m ^ (toZModPow m c).val * lRoot m`, `phiSt X = l * X`, `monSt = -derivative`; `Dpst = {x | ∃ K' ≥ K, x ∈ Dst (resTo ρ h)}`; `IsPst := Module.rank Q^ur (DpstUr) = Module.rank ℚ_[l] V`.
`wdAt := if hr : IsPstAt P Bw r then wdPst ... (Bw.repE hr.choose _) else trivWD h a`; `trivWD h a = WD.mk (WDRep.diag h fun _ => 1)`; `WDSpace = Letter (mulD P ρ) ℂ (urC ι)` (quotient of ℂ ⊗ D_pst by the span of the ranges of `(m c).baseChange - τ c • id`); `weilD σ = actD (weilToGK σ) * phiU ^ (-alpha l σ)`, `alpha = resDeg l w * deg σ`, `resDeg = Nat.log l (normV w)`; `wdRep_spec : ∃ u unit, N = wdN ∧ IsNilpotent (u - 1) ∧ Commute u wdN ∧ (∀ σ, Commute u (wdRho σ)) ∧ ∀ σ, wdRho σ = wdRep.ρ σ * u ^ deg σ`. All as printed.
The field L' in "induced through (L', τ')": in `AboveB` it is an arbitrary `LL' : FinExt l`, in `IsJumpsAt` it is the field of the model. By `LL_split` every τ' has its image in `Bw.LL`, so the set of induced embeddings is the same under either reading; the text now declares L'.

### R11

`topDesWin (𝒞 𝒞' ℰ) (Cabs C0 eD eL) (hEx) (h1) (h2) (hV) (hN) (hEta) (hIRR) (hZ) (hDIV) (hRk) (hG) (hS) (hGL) : FamilyClassConnected ℰ`; in the proof `hD := aD hT hDG aE (divinN_of_hypV Fm h0 (hV ..) aN aZ)`, then `linkMu_of_linkDIV`, then `aGL`. `LinkDIVt := LinkEta → DIVinN → LinkDIV`; `linkDIVt_of_rowsF` begins `intro _ hN`. `shape_closed_link_n_of_green : GlobalTheory.GLq.Green → TopShapeAlt True True (..LinkN..) TopG` ends with `topDesWin (WithChN 𝒜) (..) (G.cls la) 2 3 2 0 ...`. `vwin_of_row (h : Row0b ..) : VWin := automorphic_window_of_inputs (OpenImageCondition.mk h) baseChangeN h`. `LinkS`: bounds `exp (-(x^(eps/8)))`; `LinkIRR`: `delp ≤ exp (-(x^(Fm.ez/7)))`.
Part XIV: P14.S4.R06 (data (D1) to (D6), "forty properties"), P14.S4.R15 ((FF) eight statements (R13) to (R20); (ROWS) twenty-six properties), P14.S4.R16 ((H1) sixty statements, (H2) fifty-three, (H3) Theorem K in two parts, (H4) Theorem X, (H5) admissible local maps), P14.S8.R03 Step 4 ((Gal), (Join) = P13.S5.R05, "the eight statements of item (1)") and its Ledger remark (items (1) and (3)), P14.S6.R08a (hypotheses (A), (B) and eight closed properties). P11.S5.R11: the bound `d_Z(j)(C(f m b L_x² + (log x)² N_c) + V_E(t))` under the Galois preconditions.

### R12 (a)

Note (`alpo.ge/remark.pdf`, fetched; SHA-256 3fc97784…eb8d, identical to `paper/remark.pdf`, which was read in full): every sentence of the first paragraph of (a) is in the note (belief of a proof found working with Claude; the method resolves the generalised Riemann hypothesis; formalized without assumptions; formalization finished; footnote 1 with the fourteen parts; "I decided to only present Lean"; a list of twenty dated items). The quotations and names used in (b) and (e) are in the note (items 9, 12, 13, 17, 19).
Verification page (fetched; "Page last updated 2026-11-23 23:45 UTC", unchanged since the editors' copy `scratch_closure_P0/web_grh2/grh.html`): author line, date of the announcement, archive size and checksum, mirror (link target on github.com), versions, and the seven items agree with the page, except that the page has two rows "running": `lake comparator (Lean v4.36.0) end to end` and `lake comparator (Lean v4.36.0) on the combined export` (section "Arithmetic consequences": the proof combined with an independent formalization of Robin's and Lagarias's criteria, two inequalities for the divisor sum). The remark said "One run was reported as still in progress". Corrected. Caveat and scope: as on the page. The log line is in `audit.log`.
Joint statement (fetched; unchanged since `scratch_closure_P0/web_leanblog/post.html`): title, authorship line, release sentence, "depends directly only on Mathlib", the quoted conclusion, the certification, the four criteria with the address of the Xena text, the four points, the two remarks, the address of the verification page: all as on the page; the words "axiom", "Dirichlet", "Generalized", "GRH" do not occur. The visible date is "2026-11-21 13:55" without a zone; the markup has `datetime="2026-11-21T13:55:00Z"`, so "13:55 UTC" is what the page gives.

## 3. Proofs

No printed proof was made incomplete by the corrections. The proofs of R05, R08 and R09 are pointers; nothing in them depends on the edited wording. needs_proof_repair: none.

## 4. NOT CHECKED

1. R11, paragraphs "Points and lattices" and the bullets of the links: only the outer definitions `LinkN`, `LinkIRR`, `LinkS`, `LinkG`, `LinkDIV`, `DIVinN`, `SmallLevelRankEq`, `LinkGLOBAL` were read; `LinkN_at`, `LinkG_at`, `LinkS_at`, `LinkDIV_at` and the lattices were not unfolded in this pass. These paragraphs were not changed by the closing edit.
2. R11, the summaries of Theorems K and X (`ThetaIntegralsAgree`, `CovolumeBoundOfX`): not unfolded; the remark says so.
3. Theorem G, the notions summarised in the unnumbered paragraph before D1: of `LawsT` only the field `type` (D1) was compared; `one`, `langlands`, `cusp`, `nu`, `absCentral`, `twist`, `central`, `dual`, `inj`, `depth`, and `CuspSub`, `CG.infChar`, `IsRegAlg`, `PolarizedPair` were not re-read (audit a and closure items A2, A9). `Tor`, `TmW`, `Sqf`, `IsQpBig`, `IsLocComp`, `IsSpherical` were read at one level.
4. D2 (3): `WittVector.fontaineTheta`, `PreTilt`, `IsUnitBall.awayEquiv`, the action of the Galois group on the integers of C_ℓ, and the algebra structure ℤ_ℓ → A_inf[1/ℓ] are Mathlib or lower-level declarations, taken by name.
5. D3 (5): the statements of `exists_frobenius_semisimplification` and `phiD_bijective` were read only through `wdRep_spec` and `phiU`.
6. D1: `TopologicalAbelianization`, `AdeleRing`, `IsOpenQuotientMap`, `IsNonarchimedeanLocalField.valueGroupWithZeroIsoInt` are Mathlib names; the smoothness condition inside `IrrRep` was not unfolded.
7. R12 (b) to (f): the sentences on the note were compared with the note, the list of written Parts with `tex/sections`, the origin marks and the absence of Ledger remarks with the four files, the citations of Part I with `P1_*.tex`; the bibliographic statements of (c), (d) and the text on the blog of the Xena project were not checked.

## 5. Notes for the editors (no change made)

- D1's Lean line names `GlobalTheory.RecT.TypeLaw`; the declaration that Theorem G uses is `UpperTheory.Zero.LLC.TypeLaw` (same text). The line was left as it is.
- `reviews/closure_P0.md`, section 2, item 1, quotes the sentence "One run was reported as still in progress ...", which now reads differently in the section file.
- The times of reading printed in R12 (a) (02:35 and 02:50 UTC) were left; at 03:10 UTC both pages were unchanged.
- Fonts still carry three further distinctions in D2: θ with the subscript F, the blackboard F of the filtration pieces, and the field F. They were left.
