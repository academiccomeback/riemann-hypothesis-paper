# Evidence for P6_S8_c (units P6.S8.R03, P6.S8.R04, P6.S8.R05)

File: `paper/tex/sections/P6_S8_c.tex`. Build: `build_section.py ... --name P6_S8_c` gives OK, 19 pages, 0 undefined control sequences, 0 multiply defined labels; 22 undefined references, all to other units (A.4.1, A.4.3, A.6.3, P3.S4.R02, P4.S1.R05, P4.S4.R00a, P6.S8.R01, P6.S8.R02); 15 overfull boxes (max 84pt, cosmetic, in displays).

## Labels added for the editors (to be numbered)

| label | kind | content | Lean |
|---|---|---|---|
| res:P6.S8.R03.D | definition | polynomial data $\mathcal P_{\mathsf n}$, $L_P$, $\star$, $\mathbf T_P$, $\mathrm{Cl}_P$, $\beta$-isometries, $X_P$, $\iota_\varphi$, $\gamma_\varphi$, quotient measures and orbital integrals | `PlusPolynomialRoots.{sharp, PPol, Fld, alpha, star', Tor, trBase, hx, plusUnits, norms, Cls, IsIsom, XSet, mulMat, torUnit, torEmb, gam, centMeas}`, `GlobalTheory.Orb.{orbInt, HasOrbInt, IsQuotMeasure, quotMeas, quotInt, HasQuotInt}` |
| res:P6.S8.R03.L1 | lemma | tori = centralisers; classes <-> conjugacy; independence of orbital integrals of the representative | `GlobalTheory.T.unitaryTorus_equiv_centralizer_with_measure` (= `TorCentTop.torEquiv_cent`), `GlobalTheory.T.torusElement_charpoly_regular_centralizer`, `GlobalTheory.T.normClasses_iff_conj_unitaryTorusEllipticElements`, `RatClasses.hasCls_unique`, `RegularGamma.isRegSS_gam` |
| res:P6.S8.R03.L2 | lemma | $\mathrm{Cl}_P(\mathsf k)$ finite; local orbital integrals converge (moved here from the R04 split because R03 and the definition need it) | `GlobalTheory.T.finite_unitaryTorusNormClasses_at_all_places`, `GlobalTheory.T.local_stable_orbital_integrals_well_defined` (= `TrPhiOK.phiOK_local`) |
| res:P6.S8.R03.D2 | definition | $\mathrm{SO}(P;\phi)$ (Lean `Phi`) | `PlusPolynomialRoots.{orbCls, Phi, PhiOK}` |
| res:P6.S8.R04.D | definition | type data, split frames, Iwahori, type idempotent, property (NF), auxiliary place, adapted finite functions | `GlobalTheory.Orb.{TypeData, SplitAt, SplitAt.idem, typeIdem, UnitaryAuxiliaryPlaceData, IsTestFin, strictTorus}`, `PlusPolynomialRoots.{NoFixed, unipBlock}` |
| res:P6.S8.R04.L1 ... L7 | lemmas | split of R04 (finiteness; rational elements; almost all places; local-global; torus compactness; one class; polynomial term) | see below |
| res:P6.S8.R05.L1 ... L4 | lemmas | split of R05 (cuspidality; cuspidal operators; regular support; classes) | see below |
| res:P6.S8.R05.ledger | remark | Ledger, five entries | see below |

Note: R04.D is used in the statement of R04, so it is placed before R04 (the blueprint does not list it; IsTestFin is a Lean root of P6.S8.R07, which comes later in file order; R07's writer should refer to res:P6.S8.R04.D).

## Notation proposed to the editors (local to this chunk)

$\mathsf n$ rank of a general hermitian space (C.1 reserves $r$; in the application $\mathsf n=r$); $\mathsf k$ a commutative $\Ep$-algebra; $\beta$ a $\star$-symmetric unit; $\mathfrak c$ a class; $\mathbf T_P$ torus; $\mathbf G=U_J$; $\mathbf K_v$ maximal compact (K is $\Q(\sqrt{-d})$); $\phi$ test functions ($f$ reserved); $\varsigma_\rho$ signature vectors ($\varepsilon$ reserved); $z$ torus elements; $\mathrm{SO}$ for Lean `Phi` ($\Phi$ is the set of places); $\mathcal L$ frame lattice; $\mathsf S$, $v_0$, $\mathsf a$ type set, auxiliary place, block size; $\mathrm{Fr}_\rho$ frame matrix; $\mathcal V$ Vandermonde product; $\kappa_c=\lambda(c)+\frac{\mathsf n-1}2$. The sketches use $P$ for polynomial data; kept.

---

## P6.S8.R03 (Real stable orbital integrals of a pseudo-coefficient)

### STATEMENT PASS (Ready C)
First Lean root `GlobalTheory.PsCo.Pc.realStableX : RealStableX` (confirmed: it is the statement of the unit). `RealStableX` unfolded: for a point `D : D7`, `V : HSp D` (hermitian space of P4.S4.R00a: frame, Gram matrix `V.gram`, lattice), `lam : Tau -> Fin n -> Z`, a discrete-series model `M : DSModel V S` (fields used: `lam`, `ε`, `fr` with `fr^H * Jm ε * fr = gramAt D V τ = V.gram.map τ`, `ds`), Haar `μa w`, functions `fa w`; hypotheses `Odd V.rank`, `StrictAnti (lam ρ)`, `M.lam ρ i = lam ρ i`, Haar, `IsTestArchGX M μa fa` (= `IsPCG` at each ρ: membership in `CcMat`, trace 1 on the model, trace 0 on other irreducible unitary, `orb_noncompact`), `ArchO M μa fa` (orbital integral at regular semisimple `s` with compact centraliser and `frameMat(y^{-1} s y) = diag(e^{iθ})` equals `conj(dsChar(ε, λ, θ))/dt(univ)`); conclusion `Phi (μa w_ρ) dt (fa w_ρ) = PhiReal P (embOverOf D ρ) (lam ρ) dt` for all `P : PPol`, ρ, Haar `dt`. Unfolded: `PPol` = monic irreducible, degree n, `P(0) ≠ 0`, `P = sharp σ n P` with `sharp P = C(σ(P(0)))^{-1} * reflect n (P.map σ)`; `Tor P k = U_{1}(k ⊗ Fld P, star' P)`; `Cls = plusUnits / (norms ∩ plusUnits)`; `XSet`, `IsIsom` (`hform (sigR) (JR J) (φ y') (φ y) = Tr(x y y'^*)`), `gam = torEmb(alpha)`, `centMeas = (dt.map torEmb).comap val`, `orbCls`, `Phi = finsum over XSet`; `PhiReal = if CompactSpace (Tor P w) then conj(glChar (hiWt lam) (cxRoots τ P)) / dt(univ) else 0`; `glChar μ a = det(a_i^{μ_j + rev j}) / det(a_i^{rev j})`; `hiWt lam j = lam j - ((n-1)/2 - j)` (0-indexed). `dsChar ε λ θ = (-1)^{halfDim ε} Σ_{w ∈ compactWeyl ε} sgn(w) wtVal(λ ∘ w^{-1}, θ) / weylDenom θ`; `halfDim = #true * #false`; `compactWeyl ε = {w : ε ∘ w = ε}`; `weylDenom θ = Π_{a<b}(e^{i(θa-θb)/2} - e^{-i(θa-θb)/2})`. `placeOf D ρ = InfinitePlace.mk (tauE D ρ restricted to F)`, `embOverOf D ρ = tauE D ρ`, `placeOf_bijective`. Orbital integral = integral over `cent γ \ H` of `f(x^{-1} γ x)` against the quotient measure defined by Weil's formula (`IsQuotMeasure`; `quotMeas` = 0 if none exists, convention recorded in the text). No Lean identifier remains in the printed statement.

### Lean declarations read
- `GlobalTheory.PsCo.Pc.realStableX` PROOF-READ (34 lines; written proof follows it: split on compactness, sign vectors, centraliser, ArchO, character sum).
- `GlobalTheory.PsCo.Pc.RealStableX`, `ArchO`, `GeomExpansionX`, `TraceEqX` STATEMENT-READ (definitions, full text).
- `GlobalTheory.PsCo.Pc.IsPCG` STATEMENT-READ (structure, all fields).
- `PlusPolynomialRoots` file `EllipticPartTestData.lean` lines 1-345 read in full (all definitions above, `IsTorusMeas`, `torVol`, `term`, `termOrb`, `FinOK`, `ellKernel`, `Gap`, `NoFixed`, `unipBlock`, `IsLatticeConj`, `IsTestData`, `EllipticPart`).
- `GlobalTheory.HCChar.{dsChar, torusPt, compactWeyl, halfDim, wtVal, weylDenom, weylDenom_mul, dsChar_eq}` PROOF-READ.
- `GlobalTheory.T.compactRealPlace_torusClasses_signVectors` = `RealSigns.signs_real` = `of_cosets real_place_compact_torus_classes_compactWeyl_cosets`: `of_cosets` PROOF-READ; `GlobalTheory.TrEll.RealClasses.real_classes` PROOF-READ (lines 551-659: sign map, `hframe`, `hA` via `exists_perm` (Sylvester), `hB` via `exists_isIsom` and permutation matrices, injectivity via `mk_eq_iff_sign`, `exists_reps`, `exists_conj_diag`); helper lemmas `exists_perm`, `exists_matrix`, `exists_conj_diag`, `exists_reps`, `mk_eq_iff_sign`, `plus_real` STATEMENT-READ through their use only. `GlobalTheory.T.compact_unitaryTorus_real_place_tensor_eq_complex_pow` (= `TrEll.realTorus_split`) STATEMENT-READ; its proof not read: Step A of the written proof derives the same facts (Ψ, coordinatewise conjugation, |α_b| = 1) by a direct argument (different route, INFERRED as Lean's route is unknown; the argument is complete).
- `GlobalTheory.T.finsum_discreteSeriesCharacter_eq_weylCharacter` = `GlobalTheory.dsChar_finsum_eq_glChar` PROOF-READ; `GlobalTheory.packetSum` PROOF-READ, `packetSum_vdm_perm` PROOF-READ, `GlobalTheory.signEven` PROOF-READ, `WeylPacket.det_rev_pow_eq_vdm`, `det_zpow_eq_sum` PROOF-READ, `Formalism.PacketSums.{numK, vdm}` STATEMENT-READ. Step E follows this proof.
- `GlobalTheory.T.centralizer_torusEllipticElement_realPlace` = `RealPlaceCentraliser.centMeas_real_place` PROOF-READ (structure); `GlobalTheory.TorCentTop.torEquiv_cent` PROOF-READ; `GlobalTheory.T.torusElement_charpoly_regular_centralizer` STATEMENT-READ through use (char poly, injectivity, range = centraliser); written proof of L1(a),(b) is the standard linear algebra (route consistent with `torEquiv_cent`, `continuous_back`).
- `GlobalTheory.T.isRegularSemisimple_torusEllipticElement_realPlace` = `RegularGamma.isRegSS_gam` PROOF-READ.
- L1(c) (`normClasses_iff_conj_unitaryTorusEllipticElements`, `hasCls_unique`): STATEMENT-READ through use; written proof is standard (INFERRED route).
- `GlobalTheory.Orb.{orbInt, HasOrbInt, cent, conjFn, IsQuotMeasure, quotMeas, quotInt, HasQuotInt, IsRegSS}`, `Formalism.UG.{UJ, hform, cT}`, `GenusMassVolumes.{HR, HA}`, `Formalism.REAL.{UJ, Jm}`, `Formalism.IndefR.Mult.DSModel`, `GlobalTheory.Orb.{matAt, frameMat, frameEquiv, dsRep}`, `GlobalTheory.AdelicU.{placeOf, embOverOf, GArch, GLoc, GRat, frameLat}`, `Formalism.BasicNotions.HSpace` STATEMENT-READ.

### Disagreements sketch vs Lean
- Sketch: "a test function f_ρ as in R61". Lean: `IsTestArchGX` (pseudo-coefficient, = IsPCG) AND `ArchO` (explicit orbital integrals at regular elliptic elements). The proof uses only the clause `orb_noncompact` of IsPCG and ArchO. The printed statement assumes exactly (i) = `orb_noncompact` and (ii) = `ArchO` (a statement with weaker hypotheses, same proof); Remark res:P6.S8.R03.rem records this. The hypothesis `StrictAnti lam` is in the Lean statement and unused in the proof (the local `hl : IsHCParam` is computed and not used).
- The value is `conj(s_{λ-δ}(roots))/vol(T_P(R))`, δ = ((n+1)/2 - c), i.e. Weyl's character of highest weight λ - ρ; the sketch's "Φ^R_P(λ,dt)" is this. No sign appears (n odd: (-1)^{pq} = 1), as the census remark anticipated.
- Census (arch_foundations table) lists R03 as origin R; results file says F; followed the results file (F).

### Results used not in deps
P3.S4.R02 (point), P4.S4.R00a (hermitian space), P6.S8.R01 (discrete-series model), P6.S8.R02 (pseudo-coefficients, in the remark). Deps P1.S5.R09 and P2.S4.R01b enter only through the structure of a point and are not cited. A.6.5 (mode prove: attribution only) not cited.

---

## P6.S8.R04 (Elliptic expansion)

### STATEMENT PASS (Ready C, Split REQUIRED)
First Lean root `GlobalTheory.TrEllSum.ellipticPartX : EllipticPartX` (confirmed). `IsTestDataX` = `Odd V.rank ∧ (∀ρ, Gap (lam ρ)) ∧ (∀ρ i, M.lam ρ i = lam ρ i) ∧ NoFixed T ∧ IsRestrictedProd ... μa μf μ ∧ IsTestArchGX M μa fa ∧ IsTestFin T U μf ff`. `Gap lam`: `n ≤ lam i - lam (i+1)`. `NoFixed T`: `T.S` nonempty and ∀ 0<a<n ∃ v ∈ S with no non-zero vector of `T.W v` fixed by `unipBlock` (identity outside rows < a, columns ≥ a). `IsTestFin`: `U.u ∉ T.S`; at v ∈ S, `ff v = idem * h * idem` with h ∈ CcLoc; at u, `ff u = cosetFn t` with `t ∈ strictTorus n ϖ`; elsewhere CcLoc; eventually `unitLoc` (indicator of the lattice stabiliser). `TypeData`: finset S, `SplitAt` frames, irreducible reps τ_v of GL_n(residue field). `typeIdem g = dim W * vol(K)^{-1} * conj(χ_τ(red g))` on K (read in the source file `ContinuousOfMemCcSmooth.lean` line 95). `IsTorusMeas` = restricted product with respect to `stabLoc (star' P) (one₁ P) (stdLattice (Fld P) 1)`. Conclusion: FinOK (torVol finite, PhiOK at all v, Phi = 1 eventually) ∧ PhiOK at all w ∧ finite support of `termOrb` ∧ integrability of the descended `ellKernel` ∧ `∫ = ∑ᶠ termOrb`. `strictTorus` STATEMENT-READ only through the hypothesis of `IwahoriEigenvalues` (strictly decreasing exponents); printed as `diag(ϖ^{e_1},…,ϖ^{e_n})`, e strictly decreasing: this reading of `strictTorus` is INFERRED from the name and from `IwahoriEigenvalues` (definition body of `strictTorus`, lines 273-275, not printed).

### Lean declarations read
- `GlobalTheory.TrEllSum.ellipticPartX` PROOF-READ (5 lines: only `hμ`, `ha.mem`, `hf.isFinFamily` of the test data, `isCMExt_host`, `InertOfConj.unram` are used). `GlobalTheory.PsCo.Plug.ellipticT` PROOF-READ (wrapper).
- `GlobalTheory.TrEllSum.elliptic_expansion` PROOF-READ (lines 47-109); `finsum_group`, `finsum_subtype_ite` PROOF-READ. The proof of the unit follows it.
- `GlobalTheory.InertOfConj.unram` PROOF-READ (from `D.sp.cm.cmUnram`): cited as P4.S4.R00a (CM datum unramified).
- L1 `GlobalTheory.TrFinite.finite_charpoly_and_ratPts` STATEMENT-READ; written proof standard (discreteness), INFERRED route.
- L2 `GlobalTheory.T.exists_torusClass_of_irreducible_charpoly_unitary` (= `TrEll.RatEll.exists_cls_of_irreducible`) STATEMENT-READ; written proof standard (INFERRED route).
- R03.L2 `local_stable_orbital_integrals_well_defined` (= `TrPhiOK.phiOK_local`) STATEMENT-READ; `finite_unitaryTorusNormClasses_at_all_places` name and use read in `integral_polKernel`, statement not printed (INFERRED: finiteness of Cls at all places). Written proofs standard (finiteness of K^×/K^×2; closedness of semisimple orbits, cited).
- L3 (almost all places) `GlobalTheory.T.eventually_unitaryTorus_orbitalClass_trivial_local` STATEMENT-READ; `GlobalTheory.TrEll.eventually_unitLoc_orbCls` PROOF-READ for lines 29-80 (uses `eventually_unitClass_realized_by_lattice_isometry`, `eventually_conj_of_charpoly_eq`, `normClasses_iff_conj...`, `unitaryTorus_equiv_centralizer_with_measure`, the set identity `{y : y^{-1}γy ∈ K} = Z·K`); the two `eventually_*` sub-lemmas: statement INFERRED from their use, proofs not read. Written proof of (a),(b): own lattice argument (Jacobowitz classification of unimodular hermitian lattices; units are norms in unramified extensions); (c) follows Lean's route (Z·K and Weil's formula).
- L4 (local-global) `GlobalTheory.T.rational_unitary_classes_iff_local_class_families` = `TrEll.RatClasses.rat_classes_iff_local` PROOF-READ; `GlobalTheory.T.rationalNormClasses_eq_local_unramifiedCM` = `TrEll.Hasse.rational_eq_local` PROOF-READ; `GlobalTheory.TraceClasses.rationalEqAdelic` PROOF-READ (composition), `diagonal_injective` PROOF-READ (Hasse norm theorem via `form_of_local` → `normTheorem`), `surjOn` PROOF-READ (via `exists_unitOf_eq` and `congr_of_local` = local-global for hermitian forms), `exists_unitOf_eq` PROOF-READ (determinant quotient δ), `exists_global` PROOF-READ (η-characters, norm functoriality `eta_norm_eq_prod`, product formula `productFormula F E δ`, `exists_everywhereNorm_div_of_etaProd_eq_one`). `SelfReciprocalLocalField.{classes, Isometric, adelicClasses, IsUnitClass, diagonal, RationalEqAdelic}` STATEMENT-READ. The written proof follows this route. Note: the written argument does not use that E/E^+ is unramified (recorded in the text); where Lean uses `Algebra.Unramified` inside `rationalEqAdelic` was not traced.
- L5 `GlobalTheory.T.unitaryTorus_compact_quotient_finite_volume` (= `TorCompact.torus_compact_finiteVol`) STATEMENT-READ; written proof cites Ono / Platonov-Rapinchuk Thm 5.5 (standard fact; route differs from Lean's, which constructs a compact fundamental set; not read).
- L6 `GlobalTheory.T.rationalClassTerm_eq_volume_mul_prod_orbitalIntegrals` (= `TrClassTerm.class_term`) STATEMENT-READ; route seen in `productClauseX` (`hasOrbInt_tensor`, `classTerm_eq_volume_mul_orbitalIntegral`); written proof is the standard unfolding + factorisation (INFERRED to match).
- L7 `GlobalTheory.TrEll.integral_polKernel` PROOF-READ (lines 112-174); `finsum_restrictedFamily_eq_prod_finsum`, `finsum_eq_sum_classKernel` STATEMENT-READ. Written proof follows it.

### Disagreements sketch vs Lean
- Sketch: right side has `∏_ρ Φ_ρ(P)`; Lean `EllipticPartX` has the orbital sums `Phi` at all infinite places (not `PhiReal`); printed accordingly; the replacement by R03 is done later (`geomExpansionX_of_parts`, P6.S8.R09).
- Lean conclusion includes the finiteness/convergence statements (FinOK, PhiOK, finite support); printed as (a), (b).
- Of the test data only compact support/smoothness, the finite-family property, the restricted-product measures and the unramified CM extension are used (proof of `ellipticPartX`); stated in the proof.
- Sketch says "Split REQUIRED": done (L1-L7 plus R03.L2).

### Results used not in deps
P4.S4.R00a (hermitian spaces; unramified CM datum), P6.S8.R01, P6.S8.R02 (in the statement of test data), A.4.1 (local and global class field theory: norm functoriality, product formula, reciprocity), A.4.3 (Hasse norm theorem, Landherr, Jacobowitz). Standard references quoted by name: Neukirch II.5.8; Borel, Linear Algebraic Groups 9.2; Ono / Platonov-Rapinchuk Thm 5.5 (all "ref to verify").

---

## P6.S8.R05 (The trace is the integral of the elliptic kernel)

### STATEMENT PASS (Ready C, Split REQUIRED)
First Lean root `GlobalTheory.PsCo.Plug.ellipticSideDirect : CuspTraceClass → EllTraceX` (confirmed). `EllTraceX`: for Haar right-invariant μ and `IsTestDataX`, `HasTrace (RopG V μ (tensor fa ff)) (∫ descend (ellKernel ...) ∂autMeasure V μ)`; `HasTrace T c := IsTraceClass T ∧ trace T = c`. `CuspTraceClass` (A.6.3): `∀ f ∈ CcGA V, IsTraceClass (RcuspOp V μ f)`. `ellKernel V f x = ∑ᶠ δ : {δ ∈ GRat // Irreducible charpoly}, f(x^{-1} δ x)`. Printed with the definitions of R03.D, R04.D and the statement of R04.

### Lean declarations read
- `GlobalTheory.PsCo.Plug.ellipticSideDirect` PROOF-READ (composition of the inputs listed in the Lean line).
- `GlobalTheory.PsCo.Plug.ellTrace_of_middleX` PROOF-READ (lines 92-173); the written proof of the unit follows it (cuspidality → `IsCuspidalOp` → trace = ∫ diagonal kernel; regroup into classes via `hasSum_conjClasses_regroup_with_invariant_selection`; finitely many classes (`RegClassFin`); integrability (`RegClassInt`); reducible classes vanish (`nonFieldT` / `hyperZero`); `integral_hasSum_eq_integral_indicator_hasSum'`).
- L1 `GlobalTheory.Proof.parabolic_and_constant_term.testFnConstTermVanishX` PROOF-READ; `ParabolicAtSplitPlaces`, `UnipIntegralsVanish`, `RadicalIntegralsVanish`, `HypH`, `typeHypothesis_forms_agree` STATEMENT-READ; `typeIdempotent_unipotentIntegral_vanish_splitPlace`, `unipotentIntegrals_pureTensor_vanish_of_local`: use read, statements not printed. Written proof: own argument for the inclusion of $N_{\mathsf a}$ (smallest member of the flag) and the standard local vanishing of type idempotents (INFERRED route; complete).
- L2 `GlobalTheory.T.cuspidalOperators_vanishingRadicalIntegrals_unitaryGroup` STATEMENT-READ through use; `CuspidalOperators`, `IsCuspidalOp` (all fields) STATEMENT-READ. Written: cuspidality of the image, adjoint, trace class. NOT reconstructed: trace = ∫ diagonal (Ledger L1).
- L3 `GlobalTheory.T.isRegularSemisimple_of_testFunction_ne_zero` (= `RegSupp.isRegSS_of_tensor_ne_zero`) STATEMENT-READ; `IwahoriSubgroup.IwahoriEigenvalues` STATEMENT-READ; `IwahoriEigenObj.iwahoriEigenvalues` not read. Written proof: Newton polygon (own route, complete).
- L4 `MainStatements.RegularCuspidalTrace.{IsCuspFn, RegClassInt, RegClassFin}`, `NonFieldTypeVanishingAlt.{ZeroClause, IsNonFieldAniso, classKernel}`, `TrMult.HyperZeroX` STATEMENT-READ; `GlobalTheory.NonFieldType.nonFieldTypeVanishingX`, `productClauseX` PROOF-READ (structure only); `GlobalTheory.PsCo.Plug.hyperX` PROOF-READ (structure only); `hyperZero_of_intX`, `regClassInt_holds`, `siegel_implies_regular_class_finite`, `regularSemisimple_unitaryGroup_concrete`, `localClause`, `zeroClause` NOT READ. Proofs not reconstructed (Ledger L2-L5).

### Ledger entries (Remark res:P6.S8.R05.ledger)
- (L1) trace = ∫ K_φ(g,g) and integrability of the diagonal, from CuspTraceClass: entry `GlobalTheory.T.cuspidalOperators_vanishingRadicalIntegrals_unitaryGroup` (fields `integrable_diag`, `trace_eq_integral` of `IsCuspidalOp`).
- (L2) finitely many regular semisimple classes meet the support: `GlobalTheory.T.siegel_implies_regular_class_finite CompanionTheory.Prw.siegelCore_holds`.
- (L3) integrability of regular semisimple class kernels for cuspidal test functions: `MainStatements.WeightKernel.regClassInt_holds`.
- (L4) vanishing of class integrals in the anisotropic non-field case: `GlobalTheory.NonFieldType.nonFieldTypeVanishingX` (`localClause`, `productClauseX`, `zeroClause`).
- (L5) vanishing of class integrals in the remaining reducible case: `GlobalTheory.PsCo.Plug.hyperZero_of_intX` with `GlobalTheory.T.regularSemisimple_unitaryGroup_concrete`, `GlobalTheory.T.exists_conj_mem_standardLevi_of_reducible_charpoly`.
The unit's own proof (assembly) is complete modulo these five entries.

### Disagreements sketch vs Lean
- Sketch: "non-field-type and non-regular classes contribute zero". Lean: non-regular elements do not occur at all (support at the auxiliary Iwahori double coset, L3); reducible regular classes contribute zero (two cases). Printed accordingly.
- Sketch input `CuspTraceClass` (A.6.3): used as hypothesis, as in Lean.

### Results used not in deps
P4.S1.R05 is in deps (finite volume of [G], Siegel sets in the ledger); P4.S4.R00a in deps. Also used: A.6.3 (trace class; in the note), R04 and its lemmas (same chunk, earlier).

---

## Density / pages
Planned 23 pages; harness reports **19 pages** (amsart 11pt, chunk compiled alone). R05 is shorter than the census estimate because five of its steps are Ledger entries.

---

## REVIEW RESPONSES (referee of chunk P6_S8_c; review in `paper/tex/reviews/P6_S8_c.review.md`)

Statement checks redone by the referee against the Lean (sig/src of every first root; `realStableX`, `ellipticPartX`, `ellipticSideDirect`, `ellTrace_of_middleX`, `testFnConstTermVanishX`, `phiOK_of`, `hyperX`, `nonFieldTypeVanishingX`, `zeroClause`, `localClause` read). One line per finding, with what was done.

- R03.L1(b) [major] topological isomorphism only for completions, used for k = A in R04.L6: FIXED, (b) now for every Hausdorff topological ring with the product topologies (as Lean `unitaryTorus_equiv_centralizer_with_measure`); topologies of k⊗L_P, M_n(k_E), T_P(k), U_J(k) added to R03.D(d); L6 now cites L1(b) over A.
- R04.L3 [major] Lean clause 3 (every isometry φ with γ_φ ∈ K_v: ι_φ(z) ∈ K_v ⟺ z ∈ T_P(O_v)) missing, needed in L6: FIXED, added to L3(b) with a proof from L3(a),(b) and the new sentence of L1(a) (ι_φ(z) is a polynomial in γ_φ); L6 proof now applies it to the global isometry of γ.
- R04 statement [major] "pseudo-coefficients of the model (R02)" undefined: FIXED, conditions (1)-(4) written out = Lean `IsPCG` (CcMat, trace_self, trace_other, orb_noncompact), with the model's representation π^M_ρ of P6.S8.R01; R04 proof's first paragraph adjusted; model named M with parameters ϰ_ρ.
- R05.L4(a) [major] supp φ instead of the non-vanishing set, and special φ: FIXED, (a) now exactly `RegClassFin` (all φ ∈ C_c^∞(G(A)), classes containing γ with φ(g^{-1}γg) ≠ 0), (b) exactly `RegClassInt` (every Haar measure, every cuspidal φ ∈ C_c^∞(G(A))), (c) in the situation of R04; ledger description of (a) corrected.
- R03.L1(a) [minor] separability only for fields/products: FIXED (Bezout identity AP + BP' = 1 mapped to k_E[X]).
- R03.L2 [minor] closedness of rational classes cited from Borel 9.2 (geometric classes only): FIXED, replaced by a self-contained argument (class invariant of β locally constant on the closed set C_P, norm group open), Borel citation removed.
- R03.D(f) [minor] value of non-convergent orbital integrals unspecified: FIXED (value 0, as in Lean; all orbital integrals in statements converge).
- R03 [minor] Haar vs Haar-and-right-invariant on Z(s): FIXED (sentence: Z(s) abelian for τ_ρ(s) regular semisimple).
- R03.rem [minor, W7] Lean identifier IsPCG in running text; transport of R02 not said: FIXED (identifier removed; (i),(ii) from (iv),(v) of R02 via g ↦ fr τ(g) fr^{-1}).
- R03 [minor, W6] reserved a, b in s_κ; y with three meanings, u, index b, β_l in the proof; Fr/λ vs chunk a's fr/ϰ: FIXED (s_κ(ζ_1..ζ_n) with indices l,c; permutation π, root involution π_0, root index 𝖻, ζ_l; fr_ρ, ϰ_ρ = λ_ρ).
- R04.L2 [minor] sign error in the characteristic polynomial of γ^{-1}: FIXED (det(γ)^{-1}(−1)^n X^n P(X^{-1}) = P(0)^{-1}X^nP(X^{-1})).
- R04.L3(b) [minor] φ'∘m_c should be φ'∘m_{c^{-1}}: FIXED (with the one-line check of the form).
- R04.L6/L7 [minor] C_c^∞ where Lean needs only continuity: FIXED (standing paragraph now: φ_w continuous with compact support); C_c^∞(G(A)) and "regular semisimple" defined there.
- R04.L6 [minor] uses c_v(γ) of L4 (stated under unramifiedness): FIXED (remark that L4(a)'s proof does not use it).
- R04 [minor, W6] t(P), j_v, m_z, index b in L4: FIXED (tm(P), 𝗃_v, 𝗆_z, index l).
- R05.L1 [minor] Iwasawa decomposition in the wrong order (y = κq): FIXED (y = 𝗊κ, so N' = κ^{-1}N_aκ); reserved n, k_0, q: FIXED (𝗎, κ_0, 𝗊); "proper flag" made explicit.
- R05.L1 [minor] printed statement is the second conjunct of ParabolicAndConstTermX: FIXED by reordering the Lean line (testFnConstTermVanishX and TestFnConstTermVanishX first); ParabolicAtSplitPlaces remains a step of the proof.
- R05.L2 [minor] L²_cusp and C_c^∞(G(A)) undefined, right invariance not stated, false parenthesis on fundamental domains: FIXED (L²_cusp = closure of continuous cusp forms, as Lean `L2cusp`; right invariance a hypothesis; bound #{γ: γg ∈ C} ≤ #(G(F) ∩ CC^{-1})); Lean line extended by `Cusp.{L2cusp, cuspContinuousL2}`, `Orb.CcGA`.
- R05.L3 [minor, W6] reserved t: FIXED (𝗍); also every principal minor of κ is a unit (stated).
- R05 [minor] right invariance asserted as a fact, dg re-introduced: FIXED (assumed, as in Lean `EllTraceX`, with the reason in parentheses; dg is the measure of the test data).
- Closing remark [minor] geometric expansion needs (ii) of R03 as well: FIXED.
- Ledger [minor] (L4) is reconstructable: NOT FULLY REPAIRED; the route of the formalization (factorisation as in R04.L6 times a local orbital integral at a place of S chosen by (NF), vanishing by descent to the constant term and the local vanishing of R05.L1; Lean `localClause`, `productClauseX`, `zeroClause`, `weightedOrbitalIntegral_typeTest_vanish`, `typeIdempotent_constantTerm_vanish`) is recorded in the ledger; the descent formula is not written. (L1), (L2), (L3), (L5) judged genuine (54 to 168 dominated declarations; (L5) rests on `ArchZero`); (L5)'s route recorded.
- Evidence [minor, W4/W5] several lemma proofs of R04 (L1, L2, L3(a),(b), L5, L6) and R05.L1, L3 follow the writer's own routes (complete, INFERRED against Lean): NOT REPAIRED (would need the Lean proof bodies); flagged for the editors. Outside citations still not in Appendix A: Neukirch II.5.8 (finiteness of K^×/K^{×2}), Platonov–Rapinchuk 5.5 (compactness for anisotropic tori); proposed to the editors as Appendix A entries.

Build after repair: `build_section.py ... --name P6_S8_c`: OK, 21 pages, 0 undefined control sequences, 0 multiply defined labels; 22 undefined references, all to other sections (now including res:P6.S8.R02.L1, cited for "regular semisimple").

---

## CLOSURE (closing editor, job P6_S8_c+1, 2026-11-30)

One Ledger remark (res:P6.S8.R05.ledger, five items) was resolved; the remark is removed. Six lemmas were added (res:P6.S8.R05.L5 to L10) and the proofs of res:P6.S8.R05.L2 (last assertion) and res:P6.S8.R05.L4 (a), (b), (c) were written.

| item | kind | action |
|---|---|---|
| (L1) trace = integral of the diagonal kernel, integrability of the diagonal (R05.L2) | (4) real argument | new Lemma res:P6.S8.R05.L5 (trace class integral operator with continuous kernel on a finite measure space: rank-one expansion, conditional expectations on fine partitions, uniform continuity, density) and the last paragraph of the proof of R05.L2 (Borel section, continuity of K_phi) |
| (L2) finitely many regular classes meet the support (R05.L4(a)) | (4) | new Lemma res:P6.S8.R05.L6 (a) (rational elements conjugated into a compact set from a deep cone stabilise the frame flag; product formula), (b) (lattice count on Siegel sets); new Lemma res:P6.S8.R05.L7 (regular semisimple elements of a frame parabolic are N-conjugate to their Levi part and to their N-translates); proof of L4(a) (Levi part bounded at infinity, bounded denominators) |
| (L3) integrability of class kernels of cuspidal functions (R05.L4(b)) | (4) | new Lemma res:P6.S8.R05.L8 (decay of unipotent sums: mean zero on the compact quotient, approximation, mean value inequality, induction on the exponent); proof of L4(b) (coset decomposition of the class, integral over the Siegel set) |
| (L4) anisotropic non-field case (R05.L4(c)) | (4) | new Lemma res:P6.S8.R05.L9 (orbital integrals at elements commuting with an idempotent vanish when the unipotent integrals vanish; descent along N_eps); proof of L4(c), case (alpha) |
| (L5) remaining reducible case (R05.L4(c)) | (4) | new Lemma res:P6.S8.R05.L10 (vanishing principle for conjugation-invariant class functionals: weight B, identities I1/I2, interchange by the closed graph theorem); proof of L4(c), case (beta) (non-compact centraliser at every real place by an explicit torus element) |

Also: the closing remark after R05 ("complete modulo the five entries") was rewritten. Editors' item (REVIEW RESPONSES, last line): the outside citations "Neukirch II.5.8" and "Platonov-Rapinchuk Thm 5.5" were made chapter-level (theorem numbers not certain) and filed as Appendix A requests in the closure report.

### Lean declarations read in this pass
- GlobalTheory.T.cuspidalOperators_vanishingRadicalIntegrals_unitaryGroup, GlobalTheory.CuspidalOpAssembly.cuspidalOperators PROOF-READ; GlobalTheory.CuspSpectrum.traceIsDiagonal PROOF-READ; GlobalTheory.TraceDiagonal.traceIsDiagonal_Rop PROOF-READ; GlobalTheory.TraceDiagonal.trace_eq_integral_diagonal PROOF-READ; exists_comp_of_isTraceClass, exists_rankOne_expansion, projSum, norm_projSum_le, tendsto_inner_of_dense, exists_diagonal, exists_partition, exists_partitions, dense_continuous, tsum_setIntegral_eq (lines 348-445) PROOF-READ. Lemma L5 follows this route.
- GlobalTheory.T.siegel_implies_regular_class_finite, GlobalTheory.CompanionTheory.CFin.regClassFin, GlobalTheory.CompanionTheory.CFin.classes_finite PROOF-READ; PositivityTheory.ThKR.SiegelCore (definition) read; GlobalTheory.T.siegel_compact_translate_bound (= CompanionTheory.FlagKey.flag_key), GlobalTheory.CompanionTheory.CFin.exists_conj_levi, GlobalTheory.T.compact_finite_rational_denominator, GlobalTheory.T.bounded_integral_matrices_finite, GlobalTheory.T.deep_cone_weight_ratio_bound, GlobalTheory.CompanionTheory.CFin.arch_bound, GlobalTheory.T.finite_lattice_points_in_siegel_set_bound, GlobalTheory.T.regular_semisimple_conjugate_unipotent_translate STATEMENT-READ. The proofs of L6(a), L6(b) and L7 are the writer's own arguments (product formula for the flag; lattice count; filtration of the unipotent radical); INFERRED to match the Lean routes (bodies not opened), complete as written.
- MainStatements.WeightKernel.regClassInt_holds, MainStatements.WeightKernel.RegInt.regClassInt, MainStatements.WeightKernel.RegInt.class_bound PROOF-READ; MainStatements.WeightKernel.Dec.decay_holds, Dec.core PROOF-READ; definitions Dec.{Decay, Variation, NearCusp, Base, DerVan, DerMem, Level, SumSm, Core, Bridge} read; coset_sum, integrable_descend_of_cover, cone_integral_finite_large_exponent, siegel_set_uniform_smooth_bound STATEMENT-READ. Lemma L8 follows Dec.core (induction on m, case split on the root ratio); (D1), (D3) are written from the statements Variation, NearCusp (bodies of variation, nearCusp not opened; the arguments given are the standard ones: unfolding over the compact quotient; strong approximation and contraction by a^{-1}).
- GlobalTheory.NonFieldType.nonFieldTypeVanishingX, localClause, productClauseX, zeroClause PROOF-READ; GlobalTheory.TwistLocal.weighted_orbital_vanish PROOF-READ (lines 190-260); GlobalTheory.T.weightedOrbitalIntegral_GL_zero_of_radical_integrals, StandardMaximalParabolic.TypeConstTermVanish, GlobalTheory.T.selfAdjointFactorIdempotent_orthogonal_splitting_rank, IsNonFieldAniso, GlobalTheory.T.classTerm_eq_volume_mul_orbitalIntegral, GlobalTheory.Orb.hasOrbInt_tensor, GlobalTheory.Orb.IsProperOrbit, GlobalTheory.Orb.isProperOrbit_GL STATEMENT-READ. The descent computation of L9 (bijection u -> s^{-1}u^{-1}su of the abelian group N_eps, Iwasawa coordinates) is the writer's own (INFERRED route for weightedOrbitalIntegral_GL_zero_of_radical_integrals, body not opened).
- GlobalTheory.PsCo.Plug.hyperZero_of_intX, GlobalTheory.PsCo.Plug.hyperX PROOF-READ; MainStatements.WeightKernel.archZero, PArchZero.abstract_zero, PArchZero.integral_class_eq_zero PROOF-READ; MainStatements.WeightKernel.vanish PROOF-READ (lines 31-145); weightDiag PROOF-READ (lines 105-164 and the definitions N, theta, Bw); definitions ArchZero, IsKer, IsWeight, Vanish, KerSwap, KerUnif, ClosedGraph, IdentOne, IdentTwo, Lagr, ShiftT, BoundT, Weight, WeightDiag read; identOne, identTwo, kerSwap, kerUnif, closedGraph, smoothSum, shiftT STATEMENT-READ. GlobalTheory.T.exists_conj_mem_standardLevi_of_reducible_charpoly, GlobalTheory.T.centralizer_regular_levi_commutative_noncompact STATEMENT-READ. Case (beta) of L4(c) proves the non-compactness of the centraliser directly (explicit unitary torus element t_lambda), a different route from the Lean (conjugation into a standard Levi subgroup); complete as written.

### DELEGATED TO THE FORMALIZATION (new pointers of kind (c))
- GlobalTheory.TraceDiagonal.exists_rankOne_expansion: PROOF-READ; polar decomposition into two Hilbert-Schmidt factors.
- GlobalTheory.AutomorphicL2Unitary.measurableEmbedding_sec: STATEMENT-READ; existence of a Borel section for a countable discrete subgroup.
- GlobalTheory.AutomorphicL2KernelContinuous.continuous_kernel: STATEMENT-READ; continuity of a locally finite sum of continuous functions.
- GlobalTheory.TraceDiagonal.traceIsDiagonal_Rop: PROOF-READ; the same assembly as written (route mention).
- GlobalTheory.T.compact_finite_rational_denominator: STATEMENT-READ; bounded denominators of rational points in a compact set.
- GlobalTheory.T.deep_cone_weight_ratio_bound: STATEMENT-READ; elementary inequality on the cone.
- GlobalTheory.CompanionTheory.CFin.arch_bound: STATEMENT-READ; entrywise bound from compactness and bounded weight ratios.
- GlobalTheory.T.bounded_integral_matrices_finite: STATEMENT-READ; finiteness of lattice points in a bounded region.
- GlobalTheory.CompanionTheory.CFin.classes_finite: PROOF-READ; route mention.
- CompanionTheory.Prw.siegelCore_holds: STATEMENT-READ; route mention (A.6.3(a) is proved in the archive).
- GlobalTheory.CompanionTheory.AutCover.integrable_descend_of_cover: STATEMENT-READ; integrability on the quotient from integrability on a covering set.
- GlobalTheory.T.cone_integral_finite_large_exponent: STATEMENT-READ; convergence of an explicit integral over the cone.
- MainStatements.WeightKernel.RegInt.coset_sum: STATEMENT-READ; triangle inequality over cosets.
- MainStatements.WeightKernel.RegInt.class_bound, MainStatements.WeightKernel.RegInt.regClassInt: PROOF-READ; route mention.
- GlobalTheory.T.siegel_set_uniform_smooth_bound: STATEMENT-READ; mean value inequality along a basis of one-parameter subgroups.
- GlobalTheory.Orb.isProperOrbit_GL, GlobalTheory.Orb.isProperOrbit_GArch: STATEMENT-READ; properness of regular semisimple orbit maps (as in the proof of R03.L2).
- GlobalTheory.T.selfAdjointFactorIdempotent_orthogonal_splitting_rank: STATEMENT-READ; rank of a factor idempotent on a cyclic module.
- GlobalTheory.NonFieldType.localClause, productClauseX, zeroClause: PROOF-READ; productClauseX is the adaptation of the written proof of R04.L6 to the etale algebra E[gamma] (via hasOrbInt_tensor and classTerm_eq_volume_mul_orbitalIntegral).
- GlobalTheory.T.classTerm_eq_volume_mul_orbitalIntegral, GlobalTheory.Orb.hasOrbInt_tensor: STATEMENT-READ; unfolding and restricted-product factorisation, as in R04.L6.
- MainStatements.WeightKernel.shiftT: STATEMENT-READ (definition ShiftT read); prescribing the absolute values of the free torus coordinates.
- MainStatements.WeightKernel.weightDiag, MainStatements.WeightKernel.weight: partly PROOF-READ; verification of the properties of the explicit weight B (smoothness, shift, properness).
- MainStatements.WeightKernel.identOne, identTwo: STATEMENT-READ; the two computations are written in the text.
- MainStatements.WeightKernel.kerSwap, kerUnif, closedGraph, smoothSum: STATEMENT-READ (definitions read); the interchange argument is written in Step 3 of L10.
- MainStatements.WeightKernel.archZero, GlobalTheory.PsCo.Plug.hyperX, GlobalTheory.PsCo.Plug.hyperZero_of_intX, GlobalTheory.T.exists_conj_mem_standardLevi_of_reducible_charpoly, GlobalTheory.T.centralizer_regular_levi_commutative_noncompact: route mentions (read as listed above).

Build after closure: build_section.py ... --name P6_S8_c_close: OK, 29 pages, 0 undefined control sequences, 0 multiply defined labels; 9 distinct undefined references, all present in the label index (other files); 23 overfull boxes (max 84pt, in a pre-existing display).


---

## AUDIT REPAIR

### `res:P6.S8.R05.L2` (Cuspidal operators)

- **Lean declarations read**:
  - `GlobalTheory.T.cuspidalOperators_vanishingRadicalIntegrals_unitaryGroup`, `GlobalTheory.CuspidalOpAssembly.cuspidalOperators`, `GlobalTheory.CuspidalOpAssembly.trace_comp_comp_of_comp_eq_id` (`PROOF-READ`, `CuspidalOperatorsVanishingRadicalIntegralsUnitary.lean:1-77`).
  - `GlobalTheory.IndefiniteRowSideFullHecke.CuspidalNoRadicalFixed.{CuspidalOperators, IsCuspidalOp, RadicalIntegralsVanish}` (`STATEMENT-READ`, `CuspidalNoRadicalFixed.lean:24-59`; auditor's corrected statement matches all 11 fields of `IsCuspidalOp` and is unchanged).
  - `GlobalTheory.TraceDiagonal.RopG_eq_comp` (`PROOF-READ`, `ExistsCompOfIsTraceClass.lean:538-556`) and `GlobalTheory.RopCusp.ropG_mem_L2cusp` / `GlobalTheory.T.unitaryAutomorphicConvolution_mem_cuspidal_of_radical_zero` (`PROOF-READ`).
  - `GlobalTheory.Published.{CuspTraceClass, CuspDiscreteDecomposition, cuspDiscreteDecomposition_of_traceClass}` and `GlobalTheory.CuspSpectrum.{isDiscreteSum_of_compact, isDiscreteSum_of_repOp, exists_RcuspOp_ne_zero, exists_bump_ccAd, multIn_L2cusp_lt, traceIsDiagonal}` (`PROOF-READ`, `CuspDiscreteDecompositionOfTraceClass.lean:1-176`).
  - `GlobalTheory.SmoothFactor.isEmbedding_infMat` (`PROOF-READ`, `IsClosedEmbeddingOfLocallyCompact.lean:89-101`) and `GlobalTheory.Orb.exists_bump` (`PROOF-READ`, `ContinuousOfMemCcSmooth.lean:174-185`).
  - `GlobalTheory.DiscreteSum.{IsDiscreteSum, EnoughCompact, norm_sq_le_hsNormSq, isCompactOperator_of_isHilbertSchmidt, adjoint_mem_homIn, EnoughCompact.exists_finiteDimensional, EnoughCompact.exists_irred_le, exists_isHilbertSum, EnoughCompact.multIn_lt, EnoughCompact.isDiscreteSum, multIn_eq_ncard, exists_nhds_repOp_ne_zero}` (`PROOF-READ`, `IsCompactOperatorOfIsHilbertSchmidt.lean:1-252`).
  - `GlobalTheory.hilbert_schur_selfAdjoint`, `GlobalTheory.hilbert_schur` (`PROOF-READ`, `HilbertSchurUnitaryIrreducibleScalar.lean:1-101`).
  - `GlobalTheory.AutMult.{IsIrrUnitary, homIn, multIn, UEquiv, IsCopy, IrrU, UDual, mCusp, mCusp_eq_Rcusp, inner_eq_be, norm_apply_eq, isCopy_range, inner_eq_zero_of_not_uEquiv}` (`PROOF-READ`, `InnerEqZeroOfNotUEquiv.lean:1-400`, `MemL2OfAutomorphicEmbedding.lean:64-120`).
  - `GlobalTheory.Cusp.{L2cusp, Rcusp, RcuspOp, isSubrep_L2cusp, isUnitaryRep_Rcusp, coe_RcuspOp}` (`PROOF-READ`, `MemL2OfBoundedContinuousInvariant.lean:200-241`).
  - `GlobalTheory.OpTrace.{IsHilbertSchmidt, IsTraceClass, trace, HasTrace, IsUnitaryRep, IsRepOp, repOp, repTrace, IsTraceClass.hasSum_trace, IsTraceClass.summable_norm, IsTraceClass.isHilbertSchmidt, IsUnitaryRep.inner_repOp, IsUnitaryRep.comp_repOp, IsUnitaryRep.repTrace_eq_of_equiv}` (`PROOF-READ`, `IsHilbertSchmidtOfFiniteDimensional.lean:1-526`).
  - `GlobalTheory.T.hasSum_cuspidalMultiplicity_trace` and `GlobalTheory.CuspTraceSum.{hasSum_trace_restrict, hasSum_multIn_repTrace, hasSum_mCusp_repTrace}` (`PROOF-READ`, `HasSumCuspidalMultiplicityTrace.lean:1-135`).

- **What was added**:
  - Restructured and completed the proof of `res:P6.S8.R05.L2` in three steps so that it establishes all eleven clauses of `IsCuspidalOp` from the assumed trace-class property of $R(\phi')|_{L^2_{\mathrm{cusp}}}$ ($\phi'\in C_c^\infty(\mathbf G(\A))$) alone:
    - Step 1 keeps the cuspidality, integral-kernel, and diagonal-trace argument, adds the factorisation $R(\phi)=\mathrm{incl}\circ R_{\mathrm{cusp}}(\phi)\circ P_0$ and equality $\operatorname{tr}R(\phi)=\operatorname{tr}R_{\mathrm{cusp}}(\phi)$, and cites the hypothesis on $\phi$ (rather than `res:P6.S8.R05.L1`) for the vanishing unipotent integral;
    - Step 2 deduces the Hilbert direct sum decomposition $L^2_{\mathrm{cusp}}([\mathbf G])=\widehat\bigoplus_{\iota\in\mathcal I}\mathcal W_\iota$ into irreducible closed $\mathbf G(\A)$-subrepresentations and the finiteness of $\operatorname{mult}(\pi)$ from the trace-class hypothesis alone (trace-class $\implies$ Hilbert--Schmidt $\implies$ compact; non-negative bump functions in $C_c^\infty(\mathbf G(\A))$ separating non-zero vectors; finite-dimensional non-zero eigenspaces $\mathcal E$ of $\mathsf A^*\mathsf A$ preserved by $\End_{\mathbf G(\A)}(\mathcal H_0)$; extraction of irreducible closed subrepresentations by minimising $\dim_\C(\mathcal U_0\cap\mathcal E)$; Zorn's lemma; Schur's lemma for irreducible unitary representations; and injective evaluation $\Hom_{\mathbf G(\A)}(\pi,\mathcal H_0)\to\mathcal E$);
    - Step 3 proves $\operatorname{mult}(\pi)=\abs{\mathcal I_{[\pi]}}$, shows that $\pi(\phi)$ is trace class with $\operatorname{tr}\pi(\phi)=\operatorname{tr}(R_{\mathrm{cusp}}(\phi)|_{\mathcal W_\iota})$ for $\iota\in\mathcal I_{[\pi]}$ (in particular whenever $\operatorname{mult}(\pi)\ne0$, and independent of the representative $\pi\in[\pi]$), and establishes the absolutely convergent fibrewise trace sum $\sum_{[\pi]}\operatorname{mult}(\pi)\operatorname{tr}\pi(\phi)=\operatorname{tr}R_{\mathrm{cusp}}(\phi)=\operatorname{tr}R(\phi)$ via an orthonormal basis adapted to $(\mathcal W_\iota)_{\iota\in\mathcal I}$.
  - Deleted the temporary `Ledger` remark `rem:P6.S8.R05.L2.ledger` added by the auditor.
  - Checked the remaining audited results in `P6_S8_c.tex` (`res:P6.S8.R03.L1`, `res:P6.S8.R03.L2`, `res:P6.S8.R03`, `res:P6.S8.R05.L1`, `res:P6.S8.R05.L3`); as recorded in `audit_FA6_06.md`, their existing proofs already cover their corrected statements without change, and no in-file helper lemma required alignment.

- **What remains**: Nothing (`rem:P6.S8.R05.L2.ledger` is resolved and deleted; 0 Ledger remarks remain in `P6_S8_c.tex`).

### DELEGATED TO THE FORMALIZATION (new pointers added in `AUDIT REPAIR`)

- `GlobalTheory.TraceDiagonal.RopG_eq_comp`: `sig` and `src` read (`PROOF-READ`); factorisation $R(\phi)=\mathrm{incl}\circ R_{\mathrm{cusp}}(\phi)\circ P_0$ when $R(\phi^*)$ maps into $L^2_{\mathrm{cusp}}$.
- `GlobalTheory.CuspidalOpAssembly.trace_comp_comp_of_comp_eq_id`: `sig` and `src` read (`PROOF-READ`); equality of traces $\operatorname{tr}(\mathrm{incl}\circ T\circ P_0)=\operatorname{tr}T$ when $P_0\circ\mathrm{incl}=\mathrm{id}$.
- `GlobalTheory.OpTrace.IsTraceClass.isHilbertSchmidt`: `sig` and `src` read (`PROOF-READ`); trace-class operators on a Hilbert space are Hilbert--Schmidt.
- `GlobalTheory.DiscreteSum.isCompactOperator_of_isHilbertSchmidt`: `sig` and `src` read (`PROOF-READ`); Hilbert--Schmidt operators are operator-norm limits of finite-rank projections, hence compact.
- `GlobalTheory.CuspSpectrum.exists_bump_ccAd`: `sig` and `src` read (`PROOF-READ`); existence of a non-negative bump function in $C_c^\infty(\mathbf G(\A))$ supported in a given neighbourhood of $1$ with value $1$ at $1$.
- `GlobalTheory.hilbert_schur`: `sig` and `src` read (`PROOF-READ`); Schur's lemma for topologically irreducible unitary representations on a Hilbert space (argument written out).
- `GlobalTheory.DiscreteSum.EnoughCompact.isDiscreteSum`, `GlobalTheory.Published.cuspDiscreteDecomposition_of_traceClass`, `GlobalTheory.CuspSpectrum.multIn_L2cusp_lt`: `sig` and `src` read (`PROOF-READ`); route mentions for Step 2 (discrete Hilbert-sum decomposition and finite multiplicities, written out in full).
- `GlobalTheory.DiscreteSum.multIn_eq_ncard`: `sig` and `src` read (`PROOF-READ`); route mention for $\operatorname{mult}(\pi)=\abs{\mathcal I_{[\pi]}}$ (written out in full).
- `GlobalTheory.CuspTraceSum.hasSum_trace_restrict`: `sig` and `src` read (`PROOF-READ`); trace-class restriction to summands of a Hilbert direct sum and sigma-summability of traces in a combined orthonormal basis (written out).
- `GlobalTheory.OpTrace.IsUnitaryRep.repTrace_eq_of_equiv`: `sig` and `src` read (`PROOF-READ`); invariance of the trace-class property and trace of $\pi(\phi)$ under unitary equivalence.
- `GlobalTheory.T.hasSum_cuspidalMultiplicity_trace`: `sig` and `src` read (`PROOF-READ`); route mention for Step 3 (fibrewise trace expansion over unitary equivalence classes, written out in full; wrapper for `GlobalTheory.CuspTraceSum.hasSum_mCusp_repTrace`).

Build after audit repair: `build_section.py "E:/Riemann Hypothesis/paper/tex/sections/P6_S8_c.tex" --name P6_S8_c_g` gives OK, 0 undefined control sequences, 0 multiply defined labels.

## EDITORIAL, 2 DEC 2026 (job ED6_d)

Appendix A citations (no printed statement changed):
- res:A.4.23 (finiteness of square classes of local fields) cited in the proof of res:P6.S8.R03.L2, replacing the Neukirch reference; the entry states finiteness of K^x/K^x2 for local fields of characteristic 0, applied there factor by factor to k (x) L_P^+.
- res:A.6.16 (c) (anisotropic tori: T(F)\T(A_F) compact, finite measure) cited in the proof of res:P6.S8.R04.L5 (Ono's theorem; Platonov--Rapinchuk reference dropped) and in Case (alpha) of the proof of res:P6.S8.R05.L4 (compactness of Z(F)\Z(A)). Hypothesis "no non-trivial F-rational character" is what both places establish.
- res:A.4.42 (a), (b) (strong approximation and compactness for unipotent groups) cited in (D3) of the proof of res:P6.S8.R05.L8 ((a) and (b) together give u = nu u' with u' in a fixed compact set with finite part in the open subgroup), and (b) in (D1) (compact quotient N_j(F)\N_j(A)).

Request applied (from P15_S6, optional): one-sentence remark in the proof of res:P6.S8.R04.L5 that the formalization proves the compactness directly by a packing argument. Lean read: GlobalTheory.TorCompact.torus_compact_finiteVol (src), GlobalTheory.TorCompact.exists_compact, GlobalTheory.TorCompact.normBounded (uses GlobalTheory.RegSS.fieldUnitBounded_of_packing with GlobalTheory.RegSS.normOnePacking), GlobalTheory.RegSS.NormOnePacking (def: for u with u*tau(u)=1 there is a non-zero beta in the lattice with u*beta in a fixed compact D), GlobalTheory.RegSS.normOnePacking (src: Haar measure preserved by multiplication by a norm-one element, measure_preimage_mul_of_norm_one; Blichfeldt-type measure_le_of_sub_mem_imp_eq).

Build: `build_section.py sections/P6_S8_c.tex --name P6_S8_c_ed2`: OK, 32 pages, 0 undefined control sequences, 0 multiply defined labels.
