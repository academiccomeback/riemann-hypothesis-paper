# Statement audit C2P11_a (2 Dec 2026)

Scope: the 42 results listed in the batch (P11_S2_a: R01.L1–L10, R01, R01a.L1–L4, R01a, R01b.L1–L4, R01b; P11_S2_b: R07.L5, R07.LedgerArc, R07.L15, R07.L10, R07.L16–L19, R07.L12, R07; P11_S2_c: R14.L24–L27, R14.L8, R14.L9, R14.L28, R14.L13, R14.L29, R14.L30, R14.L15).
All first Lean names on the `\Lean` lines of these results exist (checked with `rhq.py sql` after removing `\allowbreak`; the closure report's names are real).

Totals: 33 EXACT, 1 DEVIATION, 5 WRONG, 3 NOT CHECKED. Statements corrected: 6.
Builds after the edits: `P11_S2_b_audit` OK (31 pp., 0 undefined control sequences, 40 undefined external references), `P11_S2_c_audit` OK (42 pp., 0 undefined control sequences, 17 undefined external references). `P11_S2_a.tex` was not changed.

## Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| P11.S2.R01.L1 | GlobalTheory.Decompl.fontaine_and_decompletion | EXACT | (i),(ii) = `adm9` = `FNatW ∧ DecW` (`LocalSituation`), (iii) = `EtaleExact.DD_exact` (all lattices, `IsSESLat`) | none |
| P11.S2.R01.L2 | GlobalTheory.NL.LetterFree.letters_free | EXACT | (i) = `wachFree`; (ii) = third part of `p2`; (iii): `WDiv.weierstrass_dense` gives the "if" direction for ζ primitive ℓ^s-th roots; the ζ with lev(Q)(0)=0 are exactly these (lev(Q)(0)=Φ_{ℓ^s}(ζ)), and "only if" is trivial — equivalent | none |
| P11.S2.R01.L3 | GlobalTheory.NL.CmpCris.wachLattice_comparison_dcris | EXACT | = `p3`, `p4` (with `Pt`) | none |
| P11.S2.R01.L4 | GlobalTheory.T.wachLattice_heights_from_hodgeJumps | EXACT | = `P5W`/`p5` under `JumpsLet` | none |
| P11.S2.R01.L5 | GlobalTheory.T.wachModule_uniqueness_characterisation | EXACT | = `p10` (free over A, base change, Γ, φ conditions); (C6) = `WachSaturationExactness` (`wachSaturated`, `p6V`, `wachShortExact`) | none |
| P11.S2.R01.L6 | GlobalTheory.T.wachModule_descent_to_tame_subextension | EXACT | = `p9` (`wachRingRelations`, `wachModuleOverLetters`); (ℓ−1)/[K:K₀] is exact since K ⊆ K₀(μ_ℓ) | none |
| P11.S2.R01.L7 | GlobalTheory.T.gammaSemisimpleQuotientD_statement | EXACT | = `GammaSemisimpleQuotient` (`SSEig` with set {u^{−(a+j)}}) | none |
| P11.S2.R01.L8 | GlobalTheory.NL.HerrComplexH1.herr_H1_description | EXACT | (C12) = `p2a ∧ p2aK`; (C7) = `p7`; qualitative (C17) = `p1et ∧ wachInfiniteLevel` | none |
| P11.S2.R01.L9 | GlobalTheory.T.p8_of_cmpOf | EXACT | (C8) = `p8 W T (mx M)`; (C14) = `p2c`; (C15) = `p2d` | none |
| P11.S2.R01.L10 | GlobalTheory.T.cokernel_crystalline_surjection_killed_by_X_pow | EXACT | (C16) = `wachLengthLatticeMap`; (C17) bounds = `WachInfiniteLevelBound` | none |
| P11.S2.R01 | GlobalTheory.NL.wach_used_clauses | EXACT | (A) = `fontCore` + `FontaineAt` (proved for all K, L via `fontaineAt_all`); (B) = `exists_wachFunctor_comparison_of_bhattScholze`; (C1)–(C17) = `DeltaInvariantNormBound` clause by clause | none |
| P11.S2.R01a.L1 | GlobalTheory.HWL.GroupLayer.nonempty_gamS | EXACT | `GamS`/`WGam`, `WSer`, `IoS`+`IoW`; the paper's tie hypothesis is extra (weaker statement); Lean's `WSer` also builds level maps (with a junk value `lev_junk` the paper does not state) | none |
| P11.S2.R01a.L2 | GlobalTheory.EtaleBasis.exists_etBasis | EXACT | hypothesis `FaithH` is proved unconditionally (`TiltFaithful.faithH`) | none |
| P11.S2.R01a.L3 | GlobalTheory.WachLattice.main | EXACT | root needs the coefficient form `BhattScholzeCrystallineLattices`; the paper's integral form implies it (`bhattScholze_coeff`, on the Lean line); `WN`: (WD5), `N_proj`, `one_e` (plus junk `N_junk`: N=0 off crystalline, not stated) | none |
| P11.S2.R01a.L4 | GlobalTheory.HerrClassMaps.exists_classMaps | EXACT | `WCl` (Herr formula `cl_def`, `clK_def`, `clK_res`), `WCmp` via `nonempty_cmpS` | none |
| P11.S2.R01a | GlobalTheory.HWL.exists_hw_fon_cmp_ties | EXACT | coefficient form of A.10.6, ties at every prime → HW, Fon, Cmp, θ-ties | none |
| P11.S2.R01b.L1 | Formalism.MainNotions.UnusedSlot35.extension_invariant_clause | EXACT (stronger form) | root is `AdmExtCΔ → adm18`; the paper states `adm18` (= `coreExtΔ`) with the hypotheses `AdmExtCΔ` discharged by R01 (C1),(C8),(C9),(C12) and `HerrExtUnit.main`; (ii) = `coreDss` (sequence is unique since π₀ is a unit of 𝖤, so "every such sequence" = Lean's ∃); (iii) = `adm21` (`ClNat` for all morphisms) | none |
| P11.S2.R01b.L2 | Formalism.MainNotions.LiftingTheory.wach_statement_of_admitted | EXACT | (L2) = `ConclusionW` (`coreWX`, `coreWB`, `coreWA`, `coreWK1`), (L3) = `WachQuotientAnnihilator`, (L4),(L5) = `WachExponentRecursion`, `coreWR … 10` | none |
| P11.S2.R01b.L3 | Formalism.MainNotions.LiftingTheory.gamma_equation_clause_of_uniformizer | EXACT | (L6) = `coreH` (incl. `IsSol`, `Bd`, inverse fundamental matrix); (L7) = `ExistsUnitClasses` | none |
| P11.S2.R01b.L4 | Formalism.MainNotions.LiftingTheory.lqa_lifts | EXACT | exponents `e + eUA p M (JSet jumps M)` and `e + eU p M s (JSet …)` = e_A+e_U, e_B+e'_U; J⁺ = `JSet` | none |
| P11.S2.R01b | GlobalTheory.T.localConstants_from_admitted_local_Galois_statements | EXACT | `aux₃ D HW F 10 23 32 32`: `coreL`, kills/sI/AI/rI (sInf convention stated), `eWA`, `eWB`, `aA`, `cH`, `ePA`, `ePB`, `coreLiftA/B/R/O` | none |
| P11.S2.R07.L5 | Formalism.MainNotions.N.Ln03.lift_of_caseA_rich | EXACT (stronger form) | Lean also assumes a Wach datum `Wf` and states (b) at `Wf.emb`; the paper assumes (b) for one lettering and drops `Wf` — the printed proof uses only that `emb₀` is a lettering (as does Lean via `exists_rot`); paper's (a) omits the `ColLeR` clause of `BCAt`, unused for `ThmELiftAt`; N = id | none |
| P11.S2.R07.LedgerArc | (remark, no Lean line) | DEVIATION | attributed "at most two thick letters per arc" to (E1)/(E6); that is (E4) | added (E4) |
| P11.S2.R07.L15 | Formalism.MainNotions.WachCoordinates.Br.realised_of | WRONG | (ii) "the cut-vector condition Υ_c w_c ∈ P holds at every cut" — w_c undefined; (iii) 𝒵₁ "compatible with F" undefined, Lean's `Zf C₁` has no F-condition | (ii) clause replaced by the per-letter bound 𝔮^{h_i}N_i ⊆ A·φ_i(N_{i−1}) (`FinalLat.p5h`); (iii) 𝒵₁ = all Δ-invariant Herr cocycles with class in H¹_f(T₁); Ledger added |
| P11.S2.R07.L10 | Formalism.BasicNotions.LocWach | WRONG | (W1) used undefined Fil^{−k}_cris; conclusion: "for 𝒵₁ moreover compatible with F under the Herr map" undefined | defined Fil^a_cris (= `FilCris`) and the D_cris^{emb} notation inside (W1); 𝒵₁, 𝒵₂ = cocycles with class in H¹_f(T₁), resp. H¹_f(T₂) |
| P11.S2.R07.L16 | Formalism.MainNotions.N.Ln03.Pf.coordSteps_holds | WRONG | hypothesis uses undefined Fil^a(D_cris(V)) (Lean `FilCris` inside `DdREqDcris`); rest of the statement (level data and (Y1)–(Y12),(Y14), Lean `finalArc_holds`/`FinalArc`) NOT CHECKED | inline definition of Fil^a(D_cris(V)) |
| P11.S2.R07.L17 | Formalism.ExponentWindows.E.JumpSetWindowBounds.primArc | NOT CHECKED | `FinalArc`, `PrimArc`, `Prim.arcHyp`, `lemma_C_full_holds` not unfolded | none |
| P11.S2.R07.L18 | Formalism.MainNotions.UnusedSlot80.base_change_every_theory | WRONG | (ii) used undefined Fil^a(D_cris(V)); (i) = `admBC` (`BCAt` incl. `ColLeR`) EXACT; (ii) is stronger than `record_caseA` (which assumes `CaseA K LL`) but the printed argument is general; (iii) = `H1fGeneratorBound` EXACT | inline definition of Fil^a(D_cris(V)) |
| P11.S2.R07.L19 | GlobalTheory.T.fontaine_fullFaithful_exact_psi | NOT CHECKED | (i) = `FontCore` plus the extra (true, argued in the proof) claim that 𝖠 is free over φ(𝖠); (iii) = `unitGen_exists`, `bkExt_holds` (CaseA implied by the level-1 datum); (ii): the 13 properties of `arcTheorem_tools_of_wachModuleConclusions` were not matched to (W4)–(W6), product saturation, filtered level surjectivity | none |
| P11.S2.R07.L12 | GlobalTheory.T.localLifting_theoremE_hypotheses_admitted | NOT CHECKED | root gives `WachCoordinates.admitted … 10` (16 bundles `adm1`–`adm16`), mapped to `BrHyp2` by `brHyp2_of_rec`; (W1)'s (C3),(C4),(C16), product saturation, level surjectivity and (W10) (`Realised2`) not traced through `admitted` | none |
| P11.S2.R07 | GlobalTheory.T.theoremE_corollaryA_closing_all_data | EXACT | (a) = `LiftingTheoremLocalTheory … 800` (`ThmELiftAt` ∧ `ThmEBound`); (b) = `CorAAt` (windows `LT.win 0 S η`, `Thick`, `Clusters`, `ColLeR`), ∀ C ≥ C₀ | none |
| P11.S2.R14.L24 | GlobalTheory.T.integralConnection_taylorFormula_tameBreuilKisin | EXACT (equivalent normalisation) | Lean: μ_L(g)=[κ(g)]−1 = g[ϖ♭]/[ϖ♭]−1 and `desc i` = falling factorial of X∇ = X^i∇^i; paper: μ(g)=g[ϖ♭]−[ϖ♭] = [ϖ♭]μ_L(g) and desc_i = ∇^i; since ι_cris(X^i w)=[ϖ♭]^i ι_cris(w), the sums agree term by term | none |
| P11.S2.R14.L25 | GlobalTheory.T.breuilKisin_bcris_comparison_frobenius_naturality | WRONG | (c) claimed Θ(M_{A[1/E]}) is G-stable and Θ(L) is G-stable; Lean (`StableFix.main`, `exists_galoisDescentDatum_and_stable`, `Ident.Stable`, `GalDat.stable`) proves G_{K_α}-stability of the 𝒪A-spans `MA`, `LA` and G-stability of `LA` only | (c) restated with the 𝒪A-spans and the descent datum's defining property; Ledger added |
| P11.S2.R14.L26 | GlobalTheory.T.breuilKisin_lattice_stable_and_hodgeTate_jumps | EXACT | (a) `EN(M) ⊆ Man`; (b) equivalent to `∀ U ⊇ HT jumps, P.jumps ⊆ U` (one τ over ℚ_ℓ); (c) = `jumps_subset_Icc_iff` | none |
| P11.S2.R14.L27 | GlobalTheory.T.tameInertiaCharacters_subset_tameType | EXACT | `IsCrisCmp`, `IsHoriz`, `IsGalDesc`, `TameType` → `Δ.chars τ ⊆ Sig` | none |
| P11.S2.R14.L8 | GlobalTheory.T.exists_breuilKisinModule_tameDescent_goodLattice | EXACT | `Pack` + `IsOfType` | none |
| P11.S2.R14.L9 | GlobalTheory.T.isGoodLattice_kernel_of_surjection_goodLattice | EXACT | (a) ∃ T₀ with `IsSESLat` (= ker ∩ T₁ up to iso); (b) `BKHom` with `IsMapOf`; (c) `IsExactTriple` | none |
| P11.S2.R14.L28 | GlobalTheory.T.prime_pow_smul_descent_phi_mem_lattice_of_orbit_bound | EXACT | | none |
| P11.S2.R14.L13 | GlobalTheory.T.breuilKisinDescent_monodromy_image_valuation | EXACT | (a),(b) = `Image`, `IntegralImage`, `Valuation` (`polyR`, `polyR₁`, `shifts`); (c)–(k) match the other 16 roots (`ZetaBound`/`Admissible` = Num) | none |
| P11.S2.R14.L29 | GlobalTheory.T.galois_coboundary_mem_lattice_inv_l_of_monodromy_eq_zero | EXACT (stronger form) | first root gives ℓ^n for some n; the printed exponent s is the composite with the second root `potentialCocycle_mem_lPow_lattice` | none |
| P11.S2.R14.L30 | GlobalTheory.T.coboundary_mem_cocycles_odd_prime | EXACT | `IsCobOf` → `continuousCocycles` | none |
| P11.S2.R14.L15 | GlobalTheory.T.galoisClass_of_monodromy_eq_zero | EXACT | `latticeFiniteCocycles`, `ClassOf` (= period + `IsCobOf`) | none |

## Details (DEVIATION and WRONG)

### P11.S2.R14.L25 (P11_S2_c, WRONG)
Lean: `breuilKisin_tensorAinf_galoisStable_kummerFixed` = `StableFix.main` gives `Ident.Stable` for the restriction to G_{K_α}, i.e. `∀ g ∈ G_{K_α}, (∀ v ∈ LA, g v ∈ LA) ∧ ∀ v ∈ MA, g v ∈ MA`, where `MA = range (inclV)` (vectors with coordinates in 𝒪A) and `LA = range (inclL) = {Φ c : c ∈ 𝒪A^ι}`; and `∀ g ∈ GfieldInf, ∀ v : ME, g(toW v) = toW v` (pointwise fixing of the image of M_{A[1/E]} by the fixing group of K_α(ϖ_s)). `exists_galoisDescentDatum_and_stable` gives `∃ Δ, IsGalDesc` and `Stable → ∀ g ∈ G, g(LA) ⊆ LA`. `GalDat.stable` (part of (R3)) is again about `LA`. Nothing proves G-stability of the image of M_{A[1/E]} (`ME`), nor of the A-modules Θ(M), Θ(L): an element of G_{K_α} moving ϖ♭ sends [ϖ♭] to [𝔢][ϖ♭], which is not an A-coordinate.
Change: (c) now states G_{K_α}-stability of Θ(𝒪A^ι) and Θ({Φv : v ∈ 𝒪A^ι}), G-stability of the latter, pointwise fixing of Θ(M_{A[1/E]}) by G_{K_α,∞}, and the defining property of Δ (`IsGalDesc`).
Proof: the first and last paragraphs of the proof of (c) assert the false stabilities; Ledger remark `rem:P11.S2.R14.L25.ledger` added. Note for the editors (outside the batch): (R3) of `res:P11.S2.R14.L7` says "the image of L is G-stable"; in Lean (`GalDat.stable`) this is the 𝒪A-span `LA`, so the definition should say so.

### P11.S2.R07.L15 (P11_S2_b, WRONG)
Lean `realised_of : BrHyp2 W Cc → Realised W`; `Realised` gives `BrData` and `BrProps` with `lat₁, lat₂ : FinalLat` (`PrimLat`, `Inv X`, `Inv (p s)`, `p5h : ∀ i, L.FrobeniusCobounded i (hJ G₀ Sz η (kd i) (bb i))`, where `FrobeniusCobounded i h : ∀ v ∈ N i, q^h • v ∈ span (φ i '' N (i−1))`, `q = X + ℓ`, `hJ` = G, b+S, η for thin, ↑b, ↓b), `unit : PrimUnit`, `rho : … IsRho … → (y,z) ∈ Zf D.C₁`, `ext : ∀ κ ∈ Zf D.C₂, ∃ Y, Y.Rep e₀ κ ∧ PrimExt …`. `Zf C = (ZfD W T).comap (totP C)` with `ZfD W T` = Δ-invariant Herr cocycles whose class lies in `latticeFiniteCohomology` — no condition involving F. The printed (ii) ended with "the cut-vector condition Υ_c w_c ∈ P^{α(c)}_{c−α(c)} holds at every cut", with w_c never introduced, and (iii) defined 𝒵₁ as cocycles "compatible with F", an undefined notion.
Change: the last clause of (ii) is now the per-letter bound (`p5h`); 𝒵₁ is now `Zf C₁`. Goodness (G1)–(G8) is obtained in Lean by `Prim.latGood` from `PrimLat`, `PrimBase` (`ground_of`) and `PrimNum` (from (E1)–(E6)), so it was left. Proof: the printed proof of (ii) does not prove the per-letter bound; Ledger remark `rem:P11.S2.R07.L15.ledger` added.

### P11.S2.R07.L10 (P11_S2_b, WRONG)
(W1) "filtered level surjectivity" referred to Fil^{−k}_cris, defined nowhere. Lean `LevelMapHodgeFiltration` uses `FilLev W T c s u = ι(φ^s(FilCris u ⊓ DcrisL (emb (c − s))))` with `FilCris a = Dcris ⊓ (FilV a).comap ιV`. The definition (via the map induced by B → B_dR of D1; the letter ι is not used because (W9) uses ι for a morphism) was added inside (W1). The conclusion said "for 𝒵₁ moreover compatible with F under the Herr map", undefined; Lean's 𝒵₁ is `Zf C₁` (see L15). Replaced by "whose class lies in H¹_f(T₁), resp. H¹_f(T₂)". The proof of L10 is unaffected.
Consequence outside the batch: the proof of `res:P11.S2.R07.L11` says that ξ₁ ∈ 𝒵₁ "satisfies [D(F)ω₁] = F_*[ω₁]"; this is no longer part of L10's conclusion and must be justified there (by (W5) naturality: ξ₁ is a combination of arc cocycles, which are M-letter-bounded, and T₁, T₂ have jumps in [−h,h]); not edited (outside the batch), listed under needs_proof_repair.

### P11.S2.R07.L16 and P11.S2.R07.L18 (P11_S2_b, WRONG)
Both used "Fil^a(D_cris(V))" without definition (L16 in a hypothesis, L18 in (ii)). Lean: `DdREqDcris` states `FildR τ a = (FilCris a ⊓ DcrisL (τ ∘ K₀→K)).map ιV`, `FilCris a = Dcris ⊓ (FilV a).comap ιV`. Inline definition added in both. For L18(ii) the Lean root `record_caseA` assumes `CaseA K LL`; the printed statement (and its argument) is general, a correctly proved stronger form. The rest of L16 (the level data and (Y1)–(Y12), (Y14)) is NOT CHECKED.

### P11.S2.R07.LedgerArc (P11_S2_b, DEVIATION)
The remark said the window hypothesis (E1) and the word condition (E6) are consumed, and that "at most two thick letters per arc give the shape of (W)"; that property is (E4) (`ThickLe2`). Added (E4).

## NOT CHECKED
- P11.S2.R07.L17: the Lean structures `FinalArc`, `PrimArc` and the clauses of `Prim.arcHyp`, `lemma_C_full_holds`, `lemma_C_valuation_real`, `realised2_pf` were not unfolded.
- P11.S2.R07.L19: part (ii) not matched to the 13 properties of `arcTheorem_tools_of_wachModuleConclusions`; parts (i) and (iii) checked (FontCore; unitGen_exists, bkExt_holds).
- P11.S2.R07.L12: the 16 bundles of `WachCoordinates.admitted` and their passage to (W1)–(W10) of L10 (via `brHyp2_of_rec`, `realised2_pf`) not traced.
- P11.S2.R07.L16: beyond the corrected notation (see above).
