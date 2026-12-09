# Statement audit, batch P14_j

File audited: `E:/Riemann Hypothesis/paper/tex/sections/P14_S2_a.tex` (10 numbered results).
Source of truth: the Lean archive (`rhq.py sig/src/file`, `rhx.py show/find`). Recompiled after the edits:
`build_section.py ... --name P14_S2_a_audit` gives 27 pages, 0 undefined control sequences, 0 multiply defined labels
(118 undefined references to other sections, expected).

Verdicts: EXACT 6, DEVIATION 4, WRONG 0. Four statements were edited. No edit touches a proof; no proof became
invalid through an edit (`needs_proof_repair` is empty; the incompleteness already recorded in the printed ledgers is unchanged).

## Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| P14.S2.R05 | `GlobalTheory.MemberClose.exists_hyp_n_of_geometric_galois_compat` | DEVIATION (minor) | (1) the gloss of (N1.13) says "standard parabolic subgroup"; the Lean hypothesis `MoyPrasadJacquetIso` is for the block triangular group of an arbitrary bijection `e : (Σ a, Fin (d a)) ≃ Fin n`, i.e. blocks need not be consecutive. (2) The conclusion is `E ∧ T ∧ S ∧ ∃ hL : RecTExists, LocalLanglandsHypothesis hL`; the printed (L) did not say that (l3)-(l6) are relative to `hL` (only the proof said it). | (1) definition of "standard" added inside (N1.13). (2) clause added to the head of (L). |
| P14.S2.R05a.L1 | `GlobalTheory.HkIntegral.heckeFrameInt` | EXACT | nothing (notions of Part IX by name) | none |
| P14.S2.R05a.L2 | `GlobalTheory.HkIntegral.heckeValueInt` | EXACT | nothing | none |
| P14.S2.R05a.L3 | `GlobalTheory.HeckeEx.heckeTransform_of_pointLaws` (statement `SplitOffDetection.HeckeTransform`) | DEVIATION (minor) | (b2) said "weight in the domain of the core"; Lean `Dom a n` is `(∀ τ, Antitone (i ↦ a (τ,i))) ∧ Even n`, independent of the core. "In the range of D" is `1 ≤ j ≤ D.R.m`. "With scalar c" hides the constant `hkScal c cq P i n = cq * (N P)⁻¹ ^ (i*n/2)`. | (b2): both conditions written out; (b1): the factor `c N(P)^{-ih/2}` stated. |
| P14.S2.R05a.L4 | `GlobalTheory.HeckeReadProof.heckeReadTie` (statement `HeckeSupSt.HeckeReadTie`) | EXACT | nothing (stage-record notions by name) | none |
| P14.S2.R05a | `GlobalTheory.HeckeMember.heckeInt_transform_readTie` | EXACT | nothing | none |
| P14.S2.R05b | `GlobalTheory.Mem.LiteralAutomorphy.localLanglandsGL_and_purity_at_member_alt` | DEVIATION (minor) | (c): "standard parabolic" narrower than `DepthZeroJacquetInjective` (arbitrary `e`, as in (N1.13)). The opening sentence listed the statements (b)-(j) without (t4) = (t5), which is (h). | convention on standard parabolic subgroups added to the opening sentence; "(t4) = (t5)" added to the list. |
| P14.S2.R05c | `GlobalTheory.ToricRational.RatioConj` (proved by `ToricRatioBridge.ratioConj_of_toricRatioConjugates` ∘ `ToricTransport.toricRatioConjugates_of_transport`) | EXACT | nothing | none |
| P14.S2.R05d | `GlobalTheory.twist_front_inputs` | EXACT (stronger form, correctly obtained) | hypothesis (P1) is `PoitouTateNormalised`; the first root assumes `PoitouTateDuality` (normalised and compatible with conjugation). The second root `PoitouTateConj.poitouTateDuality_of_normalised` gives the passage; this is the form in which R05 uses it. | none |
| P14.S2.R05f | `GlobalTheory.BlochKatoLocalOfHyp.blochKatoLocal_allPrimes_of_blochKato` | DEVIATION | (BK4), (BK5): "is a coboundary in the lattice O_L(1)" / "in O_L(1)" is not a defined notion and its literal reading (coboundary of an O_L(1)-valued cochain) is not the Lean condition `CobO`: the reduction modulo `L1.T = O_L` lies in `B2 (repD L1) ⊤`, i.e. is the coboundary of a locally constant 1-cochain with values in `L(1)/O_L(1)`. (BK5): "the same with the roles exchanged" did not say that the 2-cochain stays the same. | (BK4): "coboundary modulo O_L(1)" with its definition and the definition of `d ∪_P c'` (Lean `cupLD`); (BK5): second half written out with the same 2-cochain. |

## Details for the DEVIATION verdicts

### P14.S2.R05

Lean statement (sig):
`NonEndoscopicHypothesesAlt → GeometricGaloisRepCompatibility → EllipticHypothesis ∧ PublishedInputsThirdLayerAlt ∧ SerN ∧ ∃ hL : RecTExists, LocalLanglandsHypothesis hL`.

Checked field by field (all seven records unfolded one level, `ThetaLocalInputsAlt` too):
`LocalRepresentationTheoryHypothesesAlt` (19 fields: bz, bern, geo, zel, disj, mp, temp, seg, sq, gen, multi, exh, cos, llc, conv, dzi, brauer, chev, green) = (N1.1)-(N1.19) as a set;
`GlobalAutomorphicGaloisHypotheses'` (16 fields, in the order (N2.1)-(N2.16));
`LitCoh` (12, in the order (N3.1)-(N3.12)); `JoinOut` (5-fold conjunction = (N4)(i)-(v)); `fe` = (N5);
`GeometricGaloisRepCompatibility` (12, in the order (X.1)-(X.12));
`EllipticHypothesis` e1..e25, `PublishedInputsThirdLayerAlt` (14), `ThetaLocalInputsAlt` (15), `SerN` (6), `LocalLanglandsHypothesis hL` (6: pr, ser, arch, par, pt, parMem).
The identifications in the statement are definitional in Lean: `GreenCuspidal := GLq.Green` ((t4) = (t5)), `RayClassFieldSt := NT.RayField` ((t7) = (t8)), `e22 : CuspUAlt`, `e24 : CarUAlt`, `e25 : ∀ D : D7, LocalSituation.Conclusion5 D`.
The proof term confirms the last sentence of the statement: `obtain ⟨hLoc, hA, hCo, ⟨hToric, -, hT, -, -⟩, -⟩ := hN` (so (N4)(ii),(iv),(v) and (N5) unused) and `hX` enters only `ptSt_of_inputs_geometric_compat` ((l5)).

Explicit glosses compared with Lean:
- (N1.5) `TotallyDisjointProductIrreducible`: `∀ a b (h : d a = d' b) (j : ℤ), |j| ≤ 1 → ¬ Nonempty (σ a ≅ twist (σ' b) (detChar (absPow k j)))`: agrees.
- (N1.13) `MoyPrasadJacquetIso`: `∀ ... (n s : ℕ) (d : Fin s → ℕ) (e : (Σ a, Fin (d a)) ≃ Fin n) ... IsAdmissible π → Set.BijOn (v ↦ [v]) (fixed π (KOne ⊔ (unipRad k e ⊓ KO))) (fixed (jacU e π) ((KOne ⊔ (unipRad k e ⊓ KO)).comap (leviEmb k e)))`. `parab R e` is `{g | g.BlockTriangular (blk e)}` with `blk e i = (e.symm i).1`; `e` is an arbitrary bijection, so the blocks are an arbitrary ordered partition of the index set. The printed "standard parabolic subgroup" covered only consecutive blocks. DEVIATION (the two forms are equivalent by conjugation with a permutation matrix, which normalises `KO` and `KOne`; the statement stays true). Fixed by defining "standard" in (N1.13).
- (N2.7) `GelfandKazhdanDual`: `∀ E [IsTotallyComplex E] n (π : CuspSub E n), Paired π π invTOp`: agrees.
- (N2.8) `PairUAlt` with `IsGalUAlt` (cont, ss, away, weights, weights_conj, above): agrees, `weights : (HT τ).map (↑) = (infChar (ι∘τ)).map (z ↦ (a-1)/2 - z)`.
- (t1.9) `CarUAlt`: `2 ≤ a`, `π.IsCsd`, `IsGalUAlt π (quadChar E ^ a) ...` and the clause at `w ∈ placesOver E l` with `NcW (rc (algNorm σ)) → Ab ...`, `algNorm σ = σ.nu ((1 - a)/2)`: agrees.
- (L): the Lean conclusion is `∃ hL : RecTExists, LocalLanglandsHypothesis hL`, with `arch : ArchimedeanComparison' hL`, `par : ParameterStatement hL`, `pt : PointStatement hL`, `parMem : MemberAtLayerPoint hL ...`. The printed statement gave (R) and (L) as independent items. Fixed by one clause in the head of (L).

NOT CHECKED (cited by name in the statement, owned by other units or not yet written): the forms of the Appendix A entries; (l3)-(l6) against P14.S2.R05g-R05j (file P14_S2_b.tex, another batch); (e16), (e17) against P13.S4.R10a; (N2.9) against the printed statement of P10.S9.R01; (t14) against P4.S5.R01; (t4), (t5) against P8.S7.R01 (blueprint sketch of P8.S7.R01 is the label-datum form `GLq.Green`, consistent); the relations `Aw`, `Ab`, `NcW`, `LocalConditionsAbovePrime`, `IsRecT`.

### P14.S2.R05a.L3

Lean (src `SplitOffDetection.SecTransform`, `CuspTransform`, file `SplitOffDetection.lean`):
```
def SecTransform : Prop := ∀ E [IsCMField E] (H : Host E) (Dw : Datum H) (l : Level H) (Xo : Moduli Dw l) (c : Coeff l)
  (P : Ideal (𝓞 E)) (p i : ℕ) (cq : c.F) (a : (E →+* ℂ) × ℕ → ℕ) (n : ℕ),
  1 ≤ Dw.p + Dw.q → IsSplitOff l P p → i ≤ Dw.p + Dw.q → Even n → HasTransform Xo c P p i cq a n
def CuspTransform : Prop := ∀ (D : D7) (T : Core D), LawsM T → ∀ j, InR D j → ∀ P p i cq a n,
  IsSplitOff T.Q.l P p → i ≤ D.R.r → Dom a n → KeepsCusp (T.Q.Xo j) T.Q.c (T.U j) P p i cq a n
def Dom (a) (n) : Prop := (∀ τ, Antitone fun i => a (τ, i)) ∧ Even n          -- no dependence on T
def InR (D : D7) (j : ℕ) : Prop := 1 ≤ j ∧ j ≤ D.R.m
def HasTransform ... := HkEx ... (ex Dw a n) (hkScal c cq P i n)
def hkScal (cq) (𝔓) (i n) : c.F := cq * ((Ideal.absNorm 𝔓 : c.F)⁻¹) ^ (i * n / 2)
def HkRel (c) (f g) := ∀ Ω y, evalAt g y = algebraMap K Ω c * hkVal f y        -- hkVal = ∑ᶠ over the Hecke kernel
```
(b1) agreed. In (b2) the printed "weight in the domain of the core" names a condition that does not depend on the core; it is now written out, together with `InR`. The natural-number division `i*n/2` is exact in both statements because `n` is even ((b1): `Even n`; (b2): `Dom`); the factor is now stated in (b1). `IsSplitOff` has the same five fields as `IsHeckePrime` (max, split, prime, under, off), as the paragraph "Moduli data" says. `KeepsCusp` = for all `hE : HasTransform`, `hD : Detects`, `hF : FinKer`, `HeckeStabW hE hD hF (cuspIn ...)`: agrees with the three "if" clauses.

NOT CHECKED: `Core`, `LawsM` (38 lines, read only partly), `Unf`, `cusp`, `PtsDetect`, `HkFin`, `HeckeStabW`, `hkKer`, `hkRelFr` (used by name in the paper as well).

### P14.S2.R05b

Lean: `LocalRepresentationTheoryHypothesesAlt → GlobalAutomorphicGaloisHypotheses' → RecTExists ∧ PublishedInputsThirdLayerAlt`; the proof term gives the provenance of each field (`greenC := hG, green := hG`, `ray := A.ray, rayF := A.ray`, `std := L.cos`, `zel := L.zel`, `decay`, `hc`, `rayA := rayCharacterArtin A.art`, `cheb := cheb_holds`, `howe := howeUnram_holds`), in agreement with the last paragraph of the statement.

Statements (b)-(j) against Lean:
- (b) `UnlinkedProductIrreducible`: `∀ a b (h : d a = d' b) (α : ℂˣ), ¬ Nonempty (σ a ≅ twist (σ' b) (detChar (unrChar k α)))`: agrees.
- (c) `DepthZeroJacquetInjective`: `∀ ... (n s) (d : Fin s → ℕ) (e : (Σ a, Fin (d a)) ≃ Fin n) (π : Irr k n) (v : π.V), v ∈ fixed π.π (KOne ⊔ (unipRad k e ⊓ KO)) → [v] = 0 in Jacquet π.π (unipRad k e) → v = 0`. As in (N1.13), `e` is arbitrary; the printed "standard parabolic subgroup" was narrower. Fixed by the convention added to the opening sentence.
- (d) `CuspUAlt` with `GalOfCusp.IsPolarized` (`sign : χ.locInf v (-1) = (-1)^a`, `dual : ∃ T : π.V ≃ₗ (π.twist ψ⁻¹).V, ∀ o φ, T (π.op (thetaOp o) φ) = (π.twist ψ⁻¹).op o (T φ)`, ψ = `compNorm E χ`), `thetaGL = conj(PhiU) ∘ invT ∘ map c`, `Tw.Phi n = of (i j ↦ if i + j + 1 = n then (-1)^i else 0)`: agrees, including the formulas on the compact group and the Lie algebra.
- (f) `RegularAlgebraicPurity` (CM field, `1 ≤ a`, `∃ w₀ : ℤ, ∀ τ, infChar (conj ∘ τ) = (infChar τ).map (w₀ - ·)` and `IsCohomological`): agrees.
- (g) `HeckeLAdicParameterAboveAlt`: agrees at the level of the named notions (`IsAlgPos`, `IsLAdicOf`, `LocBridge`, `Pst.Induces`, `NPin.IsComp`).
- (i) `DefiniteN` / `IsBaseChangeU` (pos, discrete, csd, loc, inf, unram, inert, split, weight), `Algebra.IsUnramifiedAt (𝓞 E⁺) w.asIdeal` for all `w`: agrees.
- (j) `GenericUnitaryDualGL` (`CharZero k`, smooth, irreducible, unitarisable, generic ⟹ `IsComplementaryProduct`): agrees.

### P14.S2.R05f

Lean: `BlochKatoLocal → LocalTateDualityK → LocalEulerCharK → ∀ D : D7, Conclusion5 D`, `Conclusion5 D := ∀ l [Fact l.Prime] (K : FinExt l), bkAll ((D.loc l).PD K)`, `bkAll PD := bkACore PD ∧ bkADim PD ∧ bkARightExact PD ∧ bkBCore PD ∧ bkC PD`; each part is quantified over `LL`, `O` with `GoodO LL O`.

- Coefficient pairs: `GoodO` = (`O` a discrete valuation ring with fraction field `LL`) ∧ `FiniteDimensional Qp LL` ∧ module topology ∧ topological ring ∧ `IsOpen (range (O → LL))`. The printed argument that this forces `O = O_L` is correct.
- (BK1) `bkACore`, (BK3) `bkARightExact`: agree (`IsDR` only for `V`; `CobL z := ∃ f continuous, d1 (charRep cycLL) f = z`).
- (BK2) `bkADim`: Lean is an equation of `finrank` in ℤ; the printed equation of dimensions is the same when the spaces are finite dimensional, and that is supplied by the hypothesis (`BlochKato.DimFormula` contains `FiniteDimensional ℚ_[l] (FiniteCohomology PD ρ)`) and by `IsDR`; the proof says so. Not a deviation.
- (BK4) `bkBCore`:
```
(∀ c ∈ divisibleCocycles LA', (c ∈ HfD PD LA' ↔ ∀ d ∈ latticeFiniteCocycles PD LA, CobO PD L1 (cupLD LA' P d c))) ∧
(∀ d ∈ latticeCocycles LA, (d ∈ latticeFiniteCocycles PD LA ↔ ∀ c ∈ divisibleCocycles LA', c ∈ HfD PD LA' → CobO PD L1 (cupLD LA' P d c)))
def cupLD L' P d c := fun x => P (d x.1) (ρ' x.1 (liftD L' (c x.2)))
def CobO L1 z := (fun x => (Submodule.Quotient.mk (z x) : LL ⧸ L1.T)) ∈ ReciprocityTheory.Def.B2 (repD L1) ⊤
def B2 π N := (C1 G N).map (d1 π);  C1 G N := {c | IsLocallyConstant c ∧ ∀ g, c g ∈ N}
```
with `L1.T = range (O → LL)`. So the condition is: the reduction modulo `O_L` of the `L(1)`-valued 2-cochain is the coboundary of a locally constant 1-cochain with values in `L(1)/O_L(1)`. The printed "is a coboundary in the lattice `O_L(1)`" was undefined, and read literally (coboundary of a cochain with values in `O_L(1)`) it is a different condition (in (BK5) the 2-cochain has values in `ϖ^{-h} O_L`). Corrected to "coboundary modulo `O_L(1)`", defined in (BK4).
- (BK5) `bkC`: `cup c c' x = (ϖ)⁻¹ ^ r * P (liftQ LA _ (c x.1)) (A'.ρ x.1 (liftQ LA' _ (c' x.2)))`, and
`(∀ c ∈ quotientCocycles LA, c ∈ HfQ LA ↔ ∀ c' ∈ HfQ LA', CobO L1 (cup c c')) ∧ (∀ c' ∈ quotientCocycles LA', c' ∈ HfQ LA' ↔ ∀ c ∈ HfQ LA, CobO L1 (cup c c'))`. The second half uses the same 2-cochain; "the same with the roles of Λ and Λ' exchanged" is now written out accordingly.

NOT CHECKED: `PeriodData`, `LocPrime`, `LocAinf`, `LocTied`, `DdR`, `FilV`, `Dcris`, `HfD`, `HfQ`, `divisibleCocycles` beyond their definitions' first lines (the paper uses them by name and assigns them to Part X, section 1).

## Notes on the EXACT verdicts

- R05a.L1, L2, R05a: `AtHeckePoints`, `IsIntegralUpToUnits`, `IsFinExt`, `IsHeckePrime`, `OverLa`, `algCls`, `HeckeFrameInt`, `HeckeValueInt`, `HeckeInt` read in full; the hypothesis of L1 is `∀ T io y T' io' y', cls T io y → (Good y → Good y') → cls T' io' y'`; `CDVR` is a complete discrete valuation ring of characteristic 0; the file has no hidden `variable` hypotheses.
- R05a.L4: `HeckeReadTie` read in full; `σ = T.σ₀`, `hV : T.V (i+1) σ = Wc D i`, `FramePin`, `ReadsAt ... (κ i)` agree. `FamIn`, `RealDat`, `Face`, `TieIn`, `FramePin`, `ReadsAt` NOT CHECKED (by name in the paper).
- R05c: `RatioConj`, `IsHostDatum`, `IsCMType`, `IsBaseCond`, `IsValChar`, `IsFinSetSplitPlacesCoprimeConductor`, `condQ`, `orderC`, `hatO`, `PicO`, `lattice`, `term`, `IsLatSum` (half-plane `1 < k/2 + Re σ` with `k = 2s`, sum over `modUnits`), `modF`, `IsToricSum`, `IsClassTerm`, `lamF`, `finIdele`, `upIdele` read in full; hypotheses, quantifier order (ρ before g, t, β) and both displayed formulas agree; the representatives are `Quotient.out`, i.e. one fixed choice, as printed. `IsGlobalArtin` by name.
- R05d: `PoitouTateNormalised`, `PoitouTateDuality`, `IsNormalised`, `ConjCompatible`, `IsLocalInvariants`, `NineTermExact`, `ShaDual`, `LocalFinitenessAt`, `LocalTateDualityAt`, the three `...K` statements, `GlobalArtinReciprocity`, `TwSys.Cheb`, `ChebotarevDegreeOne`, `ChebotarevOpenNormal`, `PoitouTateTotallyComplex`, `CohDimTwoGlobal/Local` (any `r : ℕ`, printed as r ≥ 0), `TameQuotient`, `TameSymbol` (`n : ℕ`, printed r ≥ 0), `IsInvariantMap`, `IsProGen`, `proKer`, `PTCokerAt`, `PTShaAt`, `TateLocalDualityH2AtPlaces` (lengths in ℕ∞; `PTCase` only in the first two), `RayCharacterArtin`, and the conventions `IsPlaceOver`, `Inertia`, `IsFrob`, `NS`, `GS` read in full; all agree. `Nat.card` in (P6) is harmless because (P4) is assumed with it. Remark without verdict: inside the lemma the letter φ is a Frobenius element in (vi) and the homomorphism in (viii) (as in Lean), each with its own quantifier; not changed, because the proof of (viii) uses the same letters.
