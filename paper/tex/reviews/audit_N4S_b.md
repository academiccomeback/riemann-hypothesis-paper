# Statement audit N4S_b (results changed 5 to 7 Dec 2026)

Files: P5_S2_a, P6_S3, P6_S5_a, P6_S5_b, P7_S5_b, P10_S2, P10_S3_c.
Method: for each result the Lean statement of the first root of its \Lean line was read first (rhq sig/src, structures unfolded; notes in
`build/scratch_audit_N4S_b/lean_notes.md`), then the printed statement was compared clause by clause, and the change since 2 Dec was
diffed against the files in `build/before_stage*/` and `build/before_pass3/`.

## A. Statement audit

| result | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| res:P5.S2.R11 | Formalism.GradedWeylDivisibility.leadInterlaced | EXACT (stronger form) | (a) prints the canonical semistandard bideterminants as the basis; `SSBasis` only asserts some bideterminant basis of shape nu with leading monomial Z^gamma. The canonical choice is a correct, proved strengthening (membership in nabla, leading term, row weight are shown in the proof). Order, interlacing inequalities, (b) and (c) agree with `colLex`, `Interlaced`, `DualWeylMap`, `DualWeylIntRat`, `WeylLeDual`, `WeylEqNablaQ`, `we_span_weyl`. | none |
| res:P5.S2.R15.rem | (remark; Formalism.BasicNotions.factSqActMul, factSqStable, bridge_normFock_extremal_holds, factNormFockUnitary) | EXACT | Each claim agrees with `FactSqActMul`, `FactSqStable`, `bridge_normFock_extremal`, `FactNormFockUnitary` (sqAct = det^ds P(g^T X), roundAct = det^-ds P(g^-1 X)); the composition orders and the local-ring argument are correct. | none |
| res:P6.S3.R03.ledger | (remark; GlobalTheory.T.archimedeanThetaCorrespondence_towers_real_data) | EXACT | Joint-harmonic description agrees with `Formalism.BasicNotions.TH.JointShape` (shiftNu, pad); new item (iv) pointers exist and say what is claimed (`exists_record_theta_all` adds `ArchimedeanRallisFourth` = `ARiv`, no lower occurrence on the receiving side; `rulePar_of_pairPar`; `realThetaCorrespondence_upwardPair_both_directions`); cross-references exist. | none |
| res:P6.S3.R04.L1 | GlobalTheory.ChainTw.TwLaw.vecLawQ | EXACT | Twisted case: `vecLawQ` (hw : w.Is c, includes c.Is). New untwisted alternative: `ChainOnto.StepLevLaw.stepLevLaw` and `StepVecLawBoth.stepLevLawT` prove (a) for stages for c without the node gap; (b) under the node gap by `ChainOnto.fock_sph`, `fock_vacFin_off` (ForStep carries NodeGap). | none |
| res:P6.S3.R05 | GlobalTheory.T.twistedChain_thetaLiftUpSpan | EXACT (proved extension) | (i), (ii), (iv) for stages for c are `ChainOnto.UpSpan` (`upSpan_of`, with `LevFacts` proved by `LevelFacts.levFacts`), `UpAdj`, `LevelLaw` (all under NodeGap, assumed). (iii) is formalized only for the twisted case (`ChainTw.UpVal`, ForStepQ); the printed extension to stages for c is proved in the printed proof (pure linear algebra from (i), (ii) and finite dimensionality, `value_of_adjoint_of_mem_span`), and the proof says so; acceptable for an origin-R result. | none |
| res:P6.S3.R05.ledger | (remark) | EXACT | Pointers exist (`thetaChainStep_vector_twoLevel_law` is the untwisted vector law under ForStep). | none |
| rem:P6S5a.ledgerR05 | (remark; Formalism.IndefR.Links.RealDat) | EXACT | All cited labels exist; R05.D2 indeed has (G1) to (G7), R08.D2 has six core laws, the paragraph "Hecke operators and eigensystems" precedes R05.D1. | none |
| rem:P6.S5.R11.ledger | (remark) | EXACT | (G1), (G2a) to (G2e) exist in res:P6.S4.R05.D2. | none |
| res:P6.S5.R12 | GlobalTheory.BigTop.LambdaLowerBound₂ | EXACT (stronger form) | Changed clause "eventually D_Gamma(u) divides M(2 f N_m) for every word u" is exactly the FamHyp clause; quantifiers (x0, x > x_F, i, point with point conditions, every C, every j, type index, infinite place of LL) agree with `EventuallyAtPoints` and `IndefData.L6`. The extra conclusion ell_j <= lowB_j is proved (C_sz >= 8 reduction). The descriptions (Lambda1), (Lambda2) of the lift eigenvalues (objects of Part XIV) were not re-derived; they are unchanged since 2 Dec. | none |
| rem:P6.S5.R12.ledger | (remark) | EXACT | res:P14.S4.D06.L7 and rem:P14.S4.D06.L6.ledger exist with the stated content. | none |
| rem:P7S5R05-D2 | (remark; Formalism.L2.Th1.B.phO, E.phL, Top.phC) | EXACT | (i) agrees with `phO` (= Phi(l) + (s2/2) l^2 - log(l/T), Phi = prim prim P), `phL` (P = Taylor series of wp - z^-2, s = iota s2) and `phC` (P = `wpReg` of E^iota_L). The changed citation "Silverman, Ch. VI, Exercise 6.4" could not be checked against the text (no network); the identity itself is elementary (integrate d^2/dz^2 log sigma = -wp twice with sigma(z)/z -> 1). | none |
| res:P10.S2.R02 | GlobalTheory.UnitaryBC.UA | EXACT | Changed definition of "weight lambda at tau" agrees with `HasWeightAt` = `IsCompAlong pi (embU tau) (cEmb tau) (sqRep C n lam)` (embU: finite part 1 and 1 at the other archimedean places; sqRep is the irreducible module of highest weight lambda). All other clauses checked against `UJ`, `IsAutFormU`, `IsAutRepU`, `infOfWeight`, `Apart`, `IsSplitAt`, `SatU`, `HasSatGL`, `CongL.FieldOK`, `Row9.FieldOK`, `InertOK`, `UsPl`, `SqAt`, `ImQ`, `TyEll`, `OverPl`, `SameWtOff`, `WtLac`, `GapJ`, `DGen`, `GenOf`, `Lacunary`, `GenericMul`. | none |
| res:P10.S2.R03 | UpperTheory.Gal.TP.Sub.charEx | EXACT (classical form) | Origin C; (a) is A.4.8 with the uniqueness and the injectivity of `CharEx`; "geometric local Artin map (A.4.10(b))" is right (alpha_w with Art(iota_w(alpha_w(sigma))) = sigma-bar, geometric Art). (c): Lean descent theorems (`DRDescent.deRham_descends`, `JumpsDescend.jumps_descend`, `AboveLRes.isPstAt_of_resTo`) allow every a in N; the printed a >= 1 is the meaningful range. | none |
| res:P10.S2.R05 | UpperTheory.Zero.LLC.isRecT_of_isRec | EXACT | Description of Theorem G agrees with `Row0b`, `PropsB`, `AwayB`, `AboveB`; the unproved hypothesis `DepthZeroTypeInertia` of `isRecT_of_isRec` is stated. Change was only removal of "citations from memory". | none |
| res:P10.S3.R09 | UpperTheory.Gal.G3.kSEx_holds | EXACT (stronger form) | Added clause "each induced on k-fold fibre powers by a witness" = `KS.tr_eq` with `G3.Wit`; "tr o x = x" agrees with `Tower.free` (x ≫ tr = x); "any family" agrees with `KSNice` (J : Type); "constant relative dimension" = `CoverOn.dim`; a(d1 d2) = a(d2) o a(d1) = `CoverOn.mul`. Delta printed as K_0/(K_0 cap K(N)) (Lean: some finite group) is the group constructed in the proof. Second part of (c) agrees with `GoodGrp`, `AtPrime`, `LevAt`. | none |
| res:P10.S3.R13 | GlobalTheory.GalV.HTower | EXACT | Generalisation to "l a prime, Omega/k a field extension" matches `piece`/`hop` (only Fact l.Prime); c^* h_g = sum (t o sigma_j)^* matches `IsCorrOp` (σ j ≫ t); id_L tensor h_g matches `baseChange`; `Splits`, `IsGalois`, `IsMat`, `IsGr`, `IsPiece`, `Nice`, `HOcc`, `IsHEig`, `HodgeAt`, `Cover`, `Onto`, `Lies`, `Good`, `Cong`, `GoodAt(W)`, `CongAt(W)`, `HasRoots`, `heckePol` all agree. | none |

Totals: 17 results audited; 17 EXACT (4 of them correctly proved stronger forms or extensions), 0 DEVIATION, 0 WRONG, 0 NOT CHECKED.

## B. Proof-level check (proofs changed since 2 Dec)

| result | changed passage | verdict | repair |
|---|---|---|---|
| res:P5.S2.R03 | (a) now names the right side as C(N-1) of A.6.7(a) under E_ab -> E_ab, plus the N = 0 case | correct (A.6.7(a) at Y = N-1 gives the factors (N-s) delta + E; Lean `DetDetId` uses `capelli (polE N) (N-1)`) | none |
| res:P5.S2.R08a | proof rewritten (adelic double cosets, Borel finiteness A.4.4(c), positivity of the trace form) | correct; citation A.4.4(c) and Borel, Publ. Math. IHES 16, Thm 5.1 right. The Lean proof (`classSetFinite_core`) argues by geometry of numbers instead; the printed classical argument is a valid alternative | none |
| res:P5.S2.R12 | (a) now cites A.8.5(ii) directly; new pointers `hwNe`, `fockQPos`, `fockQRowDivAdj`; rewritten biduality | correct; pointers exist and say what is claimed. The parenthesis on `dualLattice` described its method as "via projective coordinates", which is not what the declaration does | REPAIRED: description replaced by the actual method (basis inside the lattice, dual basis, common denominator) |
| res:P6.S3.R03.L3 | Step 3: coefficient identity now via R42a.L18 with explicit Delta, A_Z and the Fischer-norm estimate | correct ((i) isometry, (ii) derived actions, (iii) Cauchy-Schwarz and degree-2 estimate give C l! delta^-l); `CoverExp.closure_expt_eq_top_and_cartan` and `T.inner_coeff_eq_of_isometric_analytic_modules` exist and say what is claimed | none |
| res:P6.S3.R03 | (T3): Fischer identity via R42a.L15, derived action via L16, L17, coefficient identity via L18 | correct (sq(exp(sZ))^{2c1} = e^{s c1 tr Z} gives (ii)); pointer `ArchRec.FockCoef.coef_of_side` exists | none |
| res:P6.S5.R11 | E^{S_xi}(z) -> \mathcal E^{S_xi}(z) | notation now consistent with L9 | none |
| res:P10.S3.R09.L1 | Step 1 (choice of k_0, properties of f_n), Step 3 pointer `ptOrbit_holds`, Step 4 (pullback of c_fgt, kernel argument) | correct; the f_n properties are exactly `SysOf`/`IsSys`/`IsMult`; `PtOrbit` is the orbit statement used; kernel argument for `TransIso` is right | none |
| res:P10.S3.R09.L2 | Step 1 (prime avoidance, embedding phi), Step 2 (finite flat via (alpha, x), etaleness, K inside H), Step 3 (card via class number order), Step 5 | correct (w_0^r = (alpha, x) holds already for r' = r by CRT; Step 1 with r = H_0 gives injectivity of iota(c) on tangent space) | none |
| res:P10.S3.R12.L1 | (a) closed immersion and factorisation through B'_1; (b) r is a root, splitting of p | correct | none |
| res:P10.S3.R12 | (b) smoothness of the fibre power, composition order, Frobenius on the target (F o psi_{z'}) with `frobPass_holds`; (c) (L4) separation, pigeonhole count | (b) correct (the old ordering psi o F did not compose; the new one does and matches `FrobPass`). (c) (L4): the step "both lattices (hu_kv_k)(Lambda-hat) contain M Lambda-hat, forcing (hu_1v_1)(Lambda-hat) = (hu_2v_2)(Lambda-hat) and hence g' in K(1)" was a non sequitur: those images both equal h(Lambda-hat) for trivial reasons, and equal images give g' in h K(1) h^-1, not g' in K(1) | REPAIRED: the step now uses the preimages (hu_kv_k)^-1(M Lambda-hat) (sublattices of Lambda-hat because M Lambda-hat is in h(Lambda-hat)), density of Lambda, and g'(M Lambda-hat) = M Lambda-hat, with pointer `CovMain.grpLat_of` |

Totals: 10 proofs checked, 2 repaired.

## C. Details

No statement was DEVIATION or WRONG, so no statement was edited. Lean for the two proof repairs:

res:P10.S3.R12, step (L4) (P10_S3_c.tex). The separation lemma used is (pasted from `rhq src UpperTheory.Gal.Int.Geo.GrpLat`):

```
   163| def GrpLat : Prop :=
   164|   ∀ (p : ℕ) [Fact p.Prime] (D : Datum p) (G : HTGroup p) (L : Link D G) (M : ℕ), 0 < M → M.Coprime p → ∀ h₁ h₂ : G.GAf, Integ L h₁ → Integ L h₂ →
   165|     (∀ v ∈ LaHat D, ∃ v' ∈ LaHat D, L.actG h₁ v' = M • v) → (∀ v ∈ LaHat D, ∃ v' ∈ LaHat D, L.actG h₂ v' = M • v) →
   166|     (∀ x : D.La, (∃ v ∈ LaHat D, L.actG h₁ (inAf D x) = M • v) ↔ ∃ v ∈ LaHat D, L.actG h₂ (inAf D x) = M • v) → h₁ * h₂⁻¹ ∈ L.KN 1
```

and `grpLat_of` (pasted from `rhq sig`):

```
    90| theorem grpLat_of (I : MIn) : GrpLat
```

It is applied in `UpperTheory.hecke_lift_separated_of_lattice_congruence` (pasted from `rhq src`):

```
   169|   have hlat := hLat p D G L N'.1 hpos N'.2.2 (h * u₁ * v₁) (h * u₂ * v₂) hI₁ hI₂ hB₁ hB₂ key
```

The hypothesis is equality of the sets {x : h_k x in M Lambda-hat}, i.e. of the preimages, and the conclusion h₁ h₂⁻¹ in K(1); the repaired sentence says exactly this.

res:P5.S2.R12, biduality pointer (P5_S2_a.tex). `DualLattice` (pasted from `rhq src`):

```
   114| def DualLattice : Prop :=
   115|   ∀ (R K V : Type) [CommRing R] [IsDedekindDomain R] [Field K] [StarRing K] [Algebra R K]
   116|     [IsFractionRing R K] [AddCommGroup V] [Module K V] [FiniteDimensional K V] [Module R V]
   117|     [IsScalarTower R K V] (h : V →ₗ⋆[K] V →ₗ[K] K), h.IsSymm → h.Nondegenerate →
   118|     (∀ r : R, star (algebraMap R K r) ∈ Set.range (algebraMap R K)) →
   119|     ∀ L : Submodule R V, Submodule.IsLattice K L →
   120|       Submodule.IsLattice K (dual h L) ∧ dual h (dual h L) = L ∧
```

and its proof (pasted from `rhq src Formalism.HermitianLatticesTheory.dualLattice`):

```
   170|   obtain ⟨s, hfs, b, hbi, hsL⟩ := dualLattice_basis (R := R) L hLsp
   171|   have hbL : ∀ i, b i ∈ L := fun i => hsL (by rw [hbi]; exact i.2)
   172|   obtain ⟨bs, hbs⟩ := dualLattice_dualBasis h hnd b
   173|   obtain ⟨d, hd0, hdL⟩ := dualLattice_denom b L hLfg
```

## D. Compilation

- P5_S2_a: `build_section.py ... --name P5_S2_a_audit4`: OK, 0 undefined control sequences, 0 multiply defined labels (10 undefined references to other files).
- P10_S3_c: `build_section.py ... --name P10_S3_c_audit4`: OK, 0 undefined control sequences, 0 multiply defined labels (24 undefined references to other files).
