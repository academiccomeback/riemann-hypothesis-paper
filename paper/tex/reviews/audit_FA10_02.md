# Statement audit FA10_02

Scope: P10_S5_a (R05.L1-L8, R05), P10_S5_b (R08.L1-L5, R08, R09), P10_S5_c (R11.L1-L4, R11, R12, R13.L1, R13), P10_S5_d (R18.L1-L4, R18, R16.L1-L4, R16), P10_S5_e (R19.L1-L3, R19, R19.rem), P10_S6_a (R01, R01.rem, R02), P10_S6_b (R06.L1-L9, R06, R07, R08).

Method: for each result, the printed statement was compared with the first Lean root on its `\Lean` line. Definitions were unfolded with `analysis/rhq.py` (`src`/`sig`/`sql`) and `analysis/rhx.py`. Structures defined in other Parts (Datum, HTGroup, Link, GBase, KS, Setup, Frame, Arith, SatU, IsSplitAt, the genericity polynomial DGen and similar) were taken as defined where they are introduced. They were not re-unfolded here.

Totals: 54 results audited. 48 EXACT, 6 DEVIATION, 0 WRONG, 0 NOT CHECKED. Seven statements were edited: the 6 deviations plus one cosmetic letter fix in R08.L4. Two results need proof repair and carry a Ledger remark: P10_S5_b R08.L5 and P10_S5_d R16.L2.

Builds (`build_section.py`, 0 undefined control sequences in each):
- P10_S5_b_audit: 19 pages, 18 undefined references.
- P10_S5_c_audit: 22 pages, 24 undefined references.
- P10_S5_d_audit: 22 pages, 44 undefined references.

All undefined references point to other sections, as expected.

## Table

| id | first Lean root | verdict | what differed | what changed |
|---|---|---|---|---|
| P10.S5.R05.L1 | GlobalTheory.T.exists_finiteCover_projSpace_reduced_fibre_origin | EXACT | - | - |
| P10.S5.R05.L2 | GlobalTheory.T.exists_hodge_cohomology_equiv_cech_differentials | EXACT | - | - |
| P10.S5.R05.L3 | UpperTheory.etaleCorrespondence_family_statement | EXACT | - | - |
| P10.S5.R05.L4 | UpperTheory.etaleCorrespondence_local_parameters_statement | EXACT | - | - |
| P10.S5.R05.L5 | GlobalTheory.T.complementaryModule_standardOpens_iff | EXACT | - | - |
| P10.S5.R05.L6 | UpperTheory.Cb.bicech_cohomology_kunneth_decomposition | EXACT | - | - |
| P10.S5.R05.L7 | GlobalTheory.T.trace_cechCochain_fraction_eq_sum_fibre | EXACT | - | - |
| P10.S5.R05.L8 | UpperTheory.Cb.exists_chart_lift_of_finite_cover | EXACT | - | - |
| P10.S5.R05 | UpperTheory.Cb.lefschetz_fixedPoint_finite_etale_correspondence | EXACT | - | - |
| P10.S5.R08.L1 | UpperTheory.Gal.W2.GUnif_holds | EXACT | - | - |
| P10.S5.R08.L2 | UpperTheory.Gal.W2.PDicEx_holds | DEVIATION | (c): stated only for X_N (built in L1 only for N >= 3, although (c) allows N >= 1). Lean UnifG covers every family with a level-N uniformisation, for every N >= 1 prime to p | (c) now states the bijection for any family A -> X with a level-N uniformisation (X = X_N when N >= 3); Phi_N : X(C) -> ... |
| P10.S5.R08.L3 | UpperTheory.Gal.W2.FixLoc_holds | EXACT | - | - |
| P10.S5.R08.L4 | UpperTheory.Gal.W2.FixZ_holds | EXACT | letter reuse only: slot name "(P_y, mu)" reused y, which is already bound as the variable y in C | cosmetic: "(P_y, mu)" -> "the pair (P_0, mu)" |
| P10.S5.R08.L5 | UpperTheory.Gal.FixZ.translation_finite_etale_of_isogeny_data | DEVIATION | paper assumed scope Sc; TrFEt has no scope hypothesis | hypothesis "satisfy scope Sc" removed; Ledger added (proof cites L1, which needs a = m = 1) |
| P10.S5.R08 | UpperTheory.Gal.FixZ.FixK_holds | DEVIATION | (i) said only "has finite support"; Lean concludes CxFin: the set of seen triples is finite, whatever the weight | (i) now states the CxFin finiteness explicitly |
| P10.S5.R09 | UpperTheory.Gal.LocalSmoothExtension.RootW_holds | EXACT | - | - |
| P10.S5.R11.L1 | GlobalTheory.LKCx.CxReg.finite_pts_reg | EXACT | - | - |
| P10.S5.R11.L2 | GlobalTheory.RootSumWeights.finitely_many_marked_classes_term_degree_one | EXACT | - | - |
| P10.S5.R11.L3 | UpperTheory.Cb.complex_count_regular_marked_points | EXACT | - | - |
| P10.S5.R11.L4 | GlobalTheory.LKDef.cls_equiv_dcls_irr | DEVIATION | paper required K_f compact open and f conjugation-invariant; Lean allows any subgroup K_f and any K_f-conjugation-invariant f | quantifier changed to: every subgroup K_f, every K_f-conjugation-invariant f |
| P10.S5.R11 | UpperTheory.Gal.Cnt.weighted_count_definite_unitary | EXACT | - | - |
| P10.S5.R12 | UpperTheory.Gal.Cnt.trace_definite_forms_identity | EXACT | - | - |
| P10.S5.R13.L1 | UpperTheory.Gal.LocalSmoothExtension.HodgeTr | EXACT | - | - |
| P10.S5.R13 | UpperTheory.Gal.LocalSmoothExtension.ksHodge_of_geo | EXACT | - | - |
| P10.S5.R18.L1 | UpperTheory.Gal.Spc.auxiliary_prime_holds | EXACT | - | - |
| P10.S5.R18.L2 | UpperTheory.Gal.Spc.orbK_eq_zero_of_cuspSlices | EXACT | - | - |
| P10.S5.R18.L3 | UpperTheory.Gal.Spc.auxFn | EXACT | - | - |
| P10.S5.R18.L4 | UpperTheory.Gal.CertificateRingHomMap.pProjOne_holds | DEVIATION | (d): the hypothesis fixed one m_0 (and A_{m_0}), and the conclusion bound m_0 again; Lean (SpecOfF) assumes the support condition for every n >= 1 | (d) hypothesis now reads "for every m >= 1, supp(u_1^m * e) lies in A_m ..." |
| P10.S5.R18 | UpperTheory.Gal.Int.Geo.Pl.specTop_holds | EXACT | - | - |
| P10.S5.R16.L1 | UpperTheory.Gal.Int.Geo.Pl.datEx_holds | EXACT | - | - |
| P10.S5.R16.L2 | UpperTheory.Gal.Int.Geo.Pl.frameEx_holds | DEVIATION | paper: some frame satisfies the dictionary. Lean: a frame exists (FrameEx, a odd), and the dictionary holds for every frame (Dict) | now "there exists an adelic frame, and every adelic frame satisfies the dictionary"; Ledger added |
| P10.S5.R16.L3 | UpperTheory.Gal.Int.Geo.Pl.vecEx_holds | EXACT | - | - |
| P10.S5.R16.L4 | UpperTheory.Gal.Int.Geo.Pl.siteEx_holds | EXACT | - (first root, part (a); parts (b)-(c) belong to later roots and were checked only lightly) | - |
| P10.S5.R16 | UpperTheory.Gal.Int.Geo.Pl.planEx_holds | EXACT | - | - |
| P10.S5.R19.L1 | UpperTheory.Gal.Int.Div.VBase | EXACT | - | - |
| P10.S5.R19.L2 | UpperTheory.Gal.Int.Geo.Plan.pack | EXACT | - | - |
| P10.S5.R19.L3 | UpperTheory.Gal.Int.Geo.Pack.rep | EXACT | - | - |
| P10.S5.R19 | UpperTheory.Gal.Int.Geo.geoOne_holds | EXACT | - | - |
| P10.S5.R19.rem | (no \Lean line; checked against GeoOne) | EXACT | - (in GeoOne the pair (dd, rho) is chosen after w in parts (2) and (3), as the remark says) | - |
| P10.S6.R01 | GlobalTheory.HodgeTateCochar.mem_closure_of_jumps | EXACT | - | - |
| P10.S6.R01.rem | (no \Lean line; checked against mem_closure_of_jumps) | EXACT | - (the root has no continuity hypothesis on rho, as the remark says) | - |
| P10.S6.R02 | UpperTheory.Gal.Int.Div.senWLac_holds | EXACT | - | - |
| P10.S6.R06.L1 | LateralTheory.Fin.SpecLie.intersectionNumber_baseChange | EXACT | - | - |
| P10.S6.R06.L2 | LateralTheory.DivDb.Chain_of | EXACT | - | - |
| P10.S6.R06.L3 | LateralTheory.DivDb.CycleCount2.CycleCount_of | EXACT | - | - |
| P10.S6.R06.L4 | LateralTheory.Fin.Semis.intersectionNumber_baseChange | EXACT | - | - |
| P10.S6.R06.L5 | LateralTheory.Fin.Struct.intersectionNumber_baseChange | EXACT | - | - |
| P10.S6.R06.L6 | LateralTheory.Fin.MatrixUnits2.intersectionNumber_baseChange | EXACT | - | - |
| P10.S6.R06.L7 | LateralTheory.Fin.Key.intersectionNumber_baseChange | EXACT | - | - |
| P10.S6.R06.L8 | LateralTheory.Fin.BigCorner.intersectionNumber_baseChange | EXACT | - | - |
| P10.S6.R06.L9 | LateralTheory.Fin.DenseAlg.intersectionNumber_baseChange | EXACT | - | - |
| P10.S6.R06 | LateralTheory.DivDb.goal_holds | EXACT | - (the paper's (b) is a stronger explicit form, proved) | - |
| P10.S6.R07 | UpperTheory.Gal.Int.Div.detEx_holds | EXACT | - (stronger form, correctly proved: see the note below) | - |
| P10.S6.R08 | UpperTheory.Gal.Int.Div.gapLac_of | EXACT | - | - |

## Details of deviations

### P10.S5.R08.L2 (P10_S5_b), part (c)

Lean: `UpperTheory.Gal.W2.UnifG` (SphericalCoordinates/LevelChange.lean:124-129). After the scope data (D.a = 1, D.m = 1, the signature at v, t0, rho, PD, RD), it quantifies `(N : ℕ), 0 < N → N.Coprime p → ∀ (F : Fam ℂ D.O D.La D.g) (U : Unif F (RingHom.id ℂ) ρ N (D.Cls N))`. The conclusion is `∃ Φ : CxPts F.s (RingHom.id ℂ) ≃ AllPts G v (L.KN N) (KHT ...)`, with the IsCoord matching for each x.

Here `GlobalTheory.PELU.Unif` (IsHolPeriods.lean:105-129) is a structure: the lattices `Di`, the markings `t`, the class-set membership, the covering `all` and `onto`, the separation `disj`, the fibre criterion `fibre`, holomorphy `hol` and lifting `lift`. These are the data of L1(b)(iii).

The paper took U to be a uniformisation of X_N, but L1 constructs X_N only for N >= 3, while (c) allows N >= 1. Lean proves the bijection for any family carrying such a uniformisation, which is stronger.

Change: (c) now reads "let A -> X -> Spec C be any family of g-dimensional polarised abelian schemes with O-action, and let U be a complex uniformisation of it at level N by marked polarised O-lattices (D_i, t_i) of level N representing all marked isometry classes ... (for N >= 3 one may take X = X_N)". The domain of Phi_N became X(C).

No Ledger: the proof of (c) uses only the uniformisation axioms. The N >= 3 rigidity clause is unchanged (StabTriv: `3 ≤ N`).

### P10.S5.R08.L5 (P10_S5_b)

Lean: `translation_finite_etale_of_isogeny_data (h1 : G3.SysOf) ... (h5 : G3.PowSm) : TrFEt` (TranslationFiniteEtaleOfIsogenyData.lean:21-23). Its five hypotheses are discharged by `UpperTheory.Gal.G3.sysOf_holds`, `relComp_holds`, `witUniq_holds`, `isogFEt_holds` and `powSm_holds`.

`TrFEt` (EtCancel.lean:45-48) reads: `∀ p D G (L : Link D G) (gb : GBase D.toG ℂ) k (T : KS L gb k) (N' N : Lv p) (h : G.GAf) a b, IsFinite (T.X.tr ... h a b) ∧ Etale (...)`. It has no scope hypothesis Sc and no a = m = 1.

The paper assumed "p, D, G, L satisfy scope Sc". It was true but weaker than Lean.

Change: the hypothesis now reads "Let p be a prime, D a unitary PEL datum at p, G a unitary group datum and L a link between D and G (no scope condition is imposed)".

Proof gap (Ledger added): the proof justifies "T.Z(Q) -> Spec C is smooth and separated" by citing R08.L1, which assumes a = m = 1. In the general case this comes from `G3.powSm_holds`, as used in `trFEt_of`.

### P10.S5.R08 (P10_S5_b), part (i)

Lean: `FixK` (LefschetzSigmaSums/HodgeTraceFromLefschetzAndGroupSide.lean:125-141). Its conclusion begins with `CxFin G v (L.KN N.1) (ind ℂ (L.KN N.1) h⁻¹)`.

`CxFin` (InvPol.lean:91-93) says the set `{z : Σ q : FCls G, PtsOf G v K q × grp G (Quot.out q).β | Seen G v K f z.1 z.2.1 z.2.2}` is finite. `Seen` (InvPol.lean:84-90) is the conjunction of three conditions:
- `FixL` (psi_v(y) z lies in C^x z);
- `f(g_f^{-1} iota_f(y) g_f) ≠ 0`;
- `oneP G (g_p^{-1} iota_p(y) g_p) ≠ 0`.

The paper said only that the cxTotalM sum "has finite support". That is vaguer and weaker, since it depends on the weight c_W, while CxFin does not.

Change: (i) now adds "in the following strong sense: the set of triples ([B],[a],y_0) ... such that psi_v(y_0)z in C^x z, 1_{K(N)h^{-1}K(N)}(g_f^{-1} iota_f(y_0) g_f) ≠ 0 and 1_{K_p(G)}(g_p^{-1} iota_p(y_0) g_p) ≠ 0, is finite (independently of the weight c_W)".

No Ledger: the proof's final step already cites `cxFinOf_of`/`bridge_of`, which transport exactly this finiteness.

The other parts were checked and agree: (ii) and (iii), the hypotheses (Sc, StdC, the signature at v, `N.1 ∣ N'.1`, the two admissibility witnesses, regularity on K(N)h^{-1}K(N), alpha_s ≠ 0 and 2 | alpha_s), and `cW L i0` with i0 = 1.

### P10.S5.R11.L4 (P10_S5_c)

Lean: `GlobalTheory.LKDef.cls_equiv_dcls_irr` (MarkedFieldPairsEquivDefiniteFieldPairsOdd.lean:81). Its term clause reads `∀ (Kf : Subgroup G.GAf) (f : G.GAf → ℂ) (r : ℕ) (K : Subgroup (Gr G r)) (φ : Gr G r → ℂ), 0 < r → (∀ k ∈ Kf, ∀ g, f (k⁻¹ * g * k) = f g) → (∀ k ∈ K, ∀ g, φ (k⁻¹ * g * sigG G r k) = φ g) → term ... = term ...`.

The paper required K_f compact open and f conjugation-invariant, a stronger hypothesis. Its statement was therefore true but weaker.

Change: "for every subgroup K_f <= G(A_f^p), every K_f-conjugation-invariant function f (satisfying f(k^{-1} g k) = f(g) for all k in K_f)".

No Ledger: the proof (local isometry of forms) does not use compactness or full conjugation invariance.

### P10.S5.R18.L4 (P10_S5_d), part (d)

Lean (third root, for part (d)): `UpperTheory.Gal.Spc.specOfF : SpecOfF`, with `SpecOfF` at ScalarCommutation/SpecOfF.lean:167-176. Its hypothesis is `(∀ n : ℕ, 1 ≤ n → ∃ A : Set G.GAf, (∀ g ∈ A, R g ∧ RegAf G g) ∧ (∀ j a, ψ j a ≠ 0 → ∀ g ∈ A, a * g ∈ A) ∧ ∀ g, powFn Lv.K.toSubgroup u e n g ≠ 0 → g ∈ A)`, and its conclusion is `∃ n, 1 ≤ n ∧ Spec ... (powFn u e n)`.

The paper fixed a single m_0 (and A_{m_0}) in the hypothesis and then concluded "there exists m_0 >= 1", rebinding the same letter. Read literally, the hypothesis asks for the support condition at one m_0 only, so the statement differs from Lean.

Change: "assume that for every integer m >= 1 the support of the m-fold left K-convolution u_1^m * e lies in a subset A_m ⊆ G(A_f^p) whose elements are regular away from p and satisfy (ii) of R18.L2, and which is closed under left multiplication by supp(psi_j)". The proof of (d) and the use in R18 Step 4 (where A_{m_0} does not depend on m_0) are unaffected.

### P10.S5.R16.L2 (P10_S5_d)

Lean: `frameEx_holds : FrameEx` and `dict_holds : Dict` (PrimeLevelLocalization/PrimeProj.lean):
- `FrameEx` (145-146): `∀ E A n p (S : Setup A n p), Odd n → Nonempty (Frame S)`.
- `Dict` (190-196): `∀ E A n p (S : Setup A n p) (F : Frame S) (g : GUf E n), (Integ ... ↔ ...) ∧ (F.j g ∈ S.L.KN 1 ↔ ...) ∧ (∀ 𝔟 ≠ ⊥, CongId ... ↔ ...) ∧ (∀ c : ℕ, ... ↔ ...)`. This holds for every frame, without oddness.

The paper said "there exists an adelic frame F satisfying the dictionary", which is weaker.

Change: "Then there exists an adelic frame F for S, and every adelic frame F for S satisfies the level and integrality dictionary".

Proof gap (Ledger added): the proof constructs one frame (from a_ad) and then derives the dictionary. It must say that the dictionary step uses only the frame axioms (j, a_w and the lattice coordinates), not the particular a_ad.

### P10.S5.R08.L4 (cosmetic, counted EXACT)

The statement agrees with `FixZ` (`FixZ_holds`). The only change is that the slot name "(P_y, mu)" reused the letter y, which is already bound as the complex variable y. It now reads "the pair (P_0, mu)", matching the c_W notation in R08.

## Notes on EXACT verdicts that needed care

- P10.S6.R07: `DetEx` (ZetaCharacterDivisibility/InsideRefl.lean:103-106) gives `∃ ψ, IsDetChar ι U ψ`. In `IsDetChar` (79-82), the map `J : (E →+* Qbar l) → Multiset ℤ` is chosen after w and B. The paper states a single j : Hom(E, Qlbar) -> Z with singleton multisets {j(tau)}, a stronger form.
  - The Lean proof `detEx_of` (PDetEx.lean:40-72) takes psi = L(chi nu, n + const) from `charEx : CharEx` (SubtractOf.lean:136-141). That constant gives `Cl ι (rk1 (L χ n)) w {χ_w} (fun τ => {-n (ι ∘ τ)})`, so J is uniform and singleton-valued, and the stronger statement is correctly proved.
  - The paper's proof builds the same j.
  - `Cl` = `FrobEig` (if w ∤ l) ∧ `Above`. Both were unfolded: inertia trivial, ι(ψ(σ⁻¹)) = ∏ q^{(a-1)/2} α, crystalline, de Rham, jumps, and charPol g = `unrPol {∏} (deg g)` = T - (∏)^{-deg g}. They match (i) and (ii).
- P10.S6.R08: `GapLac` (StConj.lean:57-58) with `GapJ` (LimWPhi.lean:20-23) and `Lacunary` (DivisionOfDeterminantCharacter.lean:15-18) matches (a) exactly. Part (b) was also checked: `DGenMul` (PhiOfDivOf.lean:57-59) with `GenOf`/`GenericMul` matches.
- P10.S6.R06: the hypotheses and conclusions of `DivWCoreLac` match. The paper's (b) is a stronger explicit form that the proof establishes.
- P10.S5.R16.L4: only part (a) (the first root `siteEx_holds`) was unfolded in depth. Parts (b)-(c), under later roots, were read but not unfolded fully.
