# Evidence for P6_S6_f (Part VI, Section 6, chunk 6 of 8): units P6.S6.R42a to P6.S6.R43d

Conventions in the text: inner products linear in the first variable (Mathlib's `inner` is conjugate-linear in the first; every formula was converted). In R43a/R43b the hermitian form of the unitary group datum is written h(x,y) = x̄ᵀJy (conjugate-linear in x), as in the Lean `hJ`/`hA`.

---------------------------------------------------------------------------------------------------
## P6.S6.R42a  Non-vanishing and surjectivity along the untwisted chain (theorem, Origin F)

### ROOT-CHECK (disagreement with the blueprint)
The first Lean root `GlobalTheory.T.true_geometry_family_row_data_alt` is NOT the statement of this unit: its conclusion is `GlobalTheory.MiTop.FamilyAllConditions W` (the family laws, i.e. the statement of P6.S6.R42; census: `famAllQ_of_allTrue_alt = true_geometry_family_row_data_alt`). It takes `OntoAll` as a hypothesis, i.e. it is the consumer of this unit. The statement of R42a is `GlobalTheory.ChainOnto.OntoAll` (proved by `GlobalTheory.T.ontoAll_of_theta_doubling` -> `ontoAll_of_hecke_alt` -> `thetaLiftChain_onto_cuspForms_of_innerProduct` -> `ontoAll_of_classicalTheorems`). The true_geometry root is therefore omitted from the \Lean line of R42a. Also: the blueprint note of R42a lists `ontoAll_of_classicalTheorems` as "stated in P6.S3.R02"; it is the proof of THIS unit (P6.S3.R02 only supplies the soft properties FinDim, MetEx, EigSpan, ParIndep, ParOfVal, ParBound, LevFacts).

### Split (Split REQUIRED not flagged, but done): lemmas written before the theorem
- P6.S6.R42a.L1 Weil coefficients vanish off the level set (`CoefSupp`).
- P6.S6.R42a.L2 Haar measure on the level set (`pushforward_haar_realPoints_times_level`).
- P6.S6.R42a.L3 Petersson coefficients of right translates (`thetaChainStage_petersson_value_realLevelTranslate`).
- P6.S6.R42a.L4 Local zeta integrals do not vanish (`ZetaNe`).
- P6.S6.R42a.L5 Non-vanishing of the upward lift (`UpNe`) = item (i).
- P6.S6.R42a.L6 Values of adjoints (linear algebra).
- P6.S6.R42a.L7 One step up (`StepUp`) = item (ii).
- P6.S6.R42a.L8 Surjectivity from separated adjoints (linear algebra).
- Theorem: (iii) `ChainUp`, (iv) `OntoAll`.

### Lean declarations read
- `GlobalTheory.ChainOnto.OntoAll`, `Com`, `Com.Is`, `PiLocalization₂`, `.Is`, `.CC`, `.KF`, `.pet`, `Step`, `Step.Is`, `Reach`, `IsMet`, `ParFun`, `IsPar`, `stepPar`, `chainPar`, `LNe`, `Step.up`, `intOff`, `hgtS`, `coefW`, `Step.zint`, `ForStage`, `FinDim`, `MetEx`, `EigSpan`, `ParBound`, `ParOfVal`, `ParIndep`, `LevFacts`, `ForStep`, `LevelLaw`, `UpSpan`, `UpAdj`, `UpPar`, `CoefSupp`, `ZetaNe`, `RealZeta`, `UpNe`, `StepUp`, `ChainL`, `chainPar_succ` (file ChainParSucc.lean, all 235 lines): STATEMENT-READ (definitions).
- `ParBoundW`, `ChainLW`, `ChainUp` (ParBoundW.lean, all): STATEMENT-READ.
- `GlobalTheory.T.ontoAll_of_theta_doubling`, `GlobalTheory.ChainOnto.ontoAll_of_hecke_alt`, `GlobalTheory.T.thetaLiftChain_onto_cuspForms_of_innerProduct`, `GlobalTheory.ChainOnto.ontoAll_of_classicalTheorems` (assembly): PROOF-READ.
- `GlobalTheory.ChainOnto.upNe_of_heckeForm` (lines 34-141), `sphFun_of_isParamFun`: PROOF-READ.
- `GlobalTheory.ChainOnto.ZetaNeProof.zetaNe_of_real`, `coefW_mul_lev`, `hgtS_mul_lev`: PROOF-READ.
- `GlobalTheory.ChainOnto.CoefSuppPf.coefSupp`: PROOF-READ (assembly); `GlobalTheory.ChainOnto.coef_zero_of_heis_relations`: PROOF-READ (first 55 lines; the remaining 8 lines are the final calc step, consistent with the text); `GlobalTheory.HalfSep.sep`: PROOF-READ, but its input `GlobalTheory.PlaceTensor.halfWaves_span` not read; `GlobalTheory.SuppLevO.finE_mem_lev`: read, not reconstructed (calls ~10 local lattice lemmas not read); `GlobalTheory.FockFiniteHeis.heis_comb_pureTensorO`: not read.
- `GlobalTheory.ChainOnto.PetCoef.petco`: PROOF-READ (uses `multiplicitySpace_equivariant_real_points`, STATEMENT-READ through its use).
- `GlobalTheory.ChainOnto.HaarInf.pushforward_haar_real`: read lines 37-60 only. The written proof of L2 (uniqueness of Haar measure on the open subgroup G_inf x K_s + Fubini) is OURS; equivalent route, INFERRED that Lean's proof is of the same nature.
- `GlobalTheory.ChainOnto.hgt_one_components`: PROOF-READ (height 1 on stabilisers via `Doubling.hgtH_of_mem`; archimedean/finite components trivial).
- `GlobalTheory.ChainOnto.stepUp`, `pet_val_sum`: PROOF-READ. `GlobalTheory.T.hermitian_adjoint_exists_unique_of_posDef`: STATEMENT-READ (Riesz; standard).
- `GlobalTheory.ChainOnto.value_of_adjoint_of_mem_span`: PROOF-READ.
- `GlobalTheory.ChainOnto.chainUp_of`, `thetaChain_upward_induction_fixed_metric`, `ip_unique`, `exists_tprod_ne_zero_of_cc`, `reach_is`: PROOF-READ.
- `GlobalTheory.ChainOnto.ontoAll_of_chainUp`: PROOF-READ. `GlobalTheory.ChainOnto.surjective_of_adjoint_separates`: PROOF-READ. `exists_sum_pairwise_unrelated`: STATEMENT-READ (78 lines not read; the written decomposition argument is ours, elementary).
- `GlobalTheory.ChainOnto.chainPar_inj`: STATEMENT-READ (the written proof — cancel the common segment multiset, divide by the non-zero scalar — is ours). `GlobalTheory.ChainOnto.isPar_add_smul`: PROOF-READ partly (first 30 lines); the written argument for (2),(3) is the linear-subspace property of eigenfunctions, INFERRED from the case split shown and the helper names `paramFun_smul`, `paramFun_of_agree`.
- `GlobalTheory.Core.Rk.IP.HeckeForm` (Rallis formula with the partial L-value), and `openOff`, `wcoef`, `rcoef`, `up`, `integrand`: STATEMENT-READ. `GlobalTheory.LFun.Fam`, `val`, `seg`, `above`, `Bounded`, `IsParamFun`, `LSD`, `dSfun`, `GlobalTheory.Cont.HolValueAt`: STATEMENT-READ.

### Results used, with the unit that states them (all in deps unless marked)
- P6.S3.R01 (stage data, steps, reaches, metrics, parameters) — NOT in deps; used for all notation (N1)-(N10).
- P6.S3.R02: FinDim, MetEx, EigSpan, ParIndep, ParOfVal, ParBound(W), LevFacts.
- P6.S3.R03: node gap; `RealZeta` (archimedean non-vanishing; census C6-R17 "Consequence").
- P6.S3.R03a: `ChainLW` (`GlobalTheory.T.thetaChain_LValues_nonvanishing`) from the L-value factorisation and absolute convergence.
- P6.S3.R04: `UpPar` (`thetaChainUpwardLift_heckeParam_transferred`).
- P6.S3.R05: `UpSpan`, `UpAdj`, `LevelLaw`.
- P4.S4.R03: Rallis inner product formula in the form `GlobalTheory.Core.Rk.IP.HeckeForm` (census: C6-R22 merged into P4.S4.R03; Appendix A.5.9 is the corresponding classical entry, not in deps; RefCheck pending there). Also used for the doubling height and the partial normalising factor.
- P6.S6.R42 and A.8.5 in deps: NOT used by the proof (the dependency on R42 is the reverse: R42 consumes R42a; A.8.5 not used). Reported as false dependencies.
- The classical inputs (`HarishChandraFinite`, `CuspRapidDecay`, `DiscreteSeriesCover`, `HarishChandraModules`, `CasselmanWallach`, `HoweUnram`, `WeilRepresentationUnitaryPair`, `WeilSiegelFormulaUnitary`, `SiegelWeilUnitaryConvergent`, `DoublingMethodLocalZetaIntegrals`, `UnramifiedDoublingGL`) enter only through the cited units.

### Disagreements with the sketch
- Sketch (i)-(iv) match Lean `UpNe`, `StepUp`, `ChainUp`, `OntoAll`. The sketch omits that (iii) also asserts that the end of a reach of length k is a stage at level k (`reach_is`), and that (iii) holds for ALL metrics on s_0 and s (shown via `ip_unique`). Both included.
- In Lean `ZetaNe` only asserts the integral is non-zero (Lean's integral of a non-integrable function is 0, so integrability follows); the text states and proves integrability explicitly.

### Ledger entries (Lean entry points)
1. rem:P6.S6.R42a.L1.ledger (a) support of the finite test vector: `GlobalTheory.T.finitePart_mem_level_of_thetaDatum_ne_zero` / `GlobalTheory.SuppLevO.finE_mem_lev`.
   (b) Heisenberg separation: `GlobalTheory.T.heisenberg_fix_and_kill_theta_off_support_move` / `GlobalTheory.HalfSep.sep` (input `GlobalTheory.PlaceTensor.halfWaves_span` unread).
   (c) Fock pure tensors commute with finite Heisenberg combinations: `GlobalTheory.T.heisenberg_combination_comm_fockPolynomialVectors` / `GlobalTheory.FockFiniteHeis.heis_comb_pureTensorO`.
   Also used (stated in text as a property of admissible steps, P6.S3.R01; INFERRED there): commutation ω(g)ρ_H(y)=ρ_H(g·y)ω(g) (`IsWeilDatumO.om_heis`) and the Heisenberg-invariance of the X-pairing of theta functions (`GlobalTheory.ThetaPairingLaws.ipO_laws`).
2. rem:P6.S6.R42a.ledger (d) `GlobalTheory.T.thetaChainStage_realData_conj_value_mem_cuspForms`; (e) `GlobalTheory.T.thetaChainStage_wittIndex_lt_and_places_two_split`; (f) `GlobalTheory.T.thetaChainStep_fockVector_sphericalOffS`; (g) `GlobalTheory.T.doubledLatticeHeightFun_properties`, `GlobalTheory.T.partialNormalizingFactorProduct_analytic_ne_zero`, `GlobalTheory.T.integral_quotient_eq_setIntegral_fundamentalDomain`. Whole-unit entry point `GlobalTheory.ChainOnto.ontoAll_of_classicalTheorems`.
The theorem is stated conditionally on (a)-(g).

---------------------------------------------------------------------------------------------------
## P6.S6.R43  Joint condition (proposition, Origin F, Ready C)

### STATEMENT PASS
- `GlobalTheory.MiTop.JointCondition W` := ∃ z ∈ U(Y_0)(A_f) central, ∀ word u, ∃ (d : BottomData W u) (U : Mu u →ₗ Mu u) (r : ℝ) (c : twists → ℂ), d.Pin z ∧ 0<r ∧ ∀φ ‖Uφ‖ = r‖φ‖ ∧ UnitCoefficients W c ∧ d.Rel U c. (FormsAtZero.lean lines 40-69, read.)
- `UnitCoefficients W c` := (∀t, c t ≠ 0) ∧ ∀ w (k : LL), embLL k = c(μ_w)/c(μ_0) → v_w(k) = 0 (vw = fractional-ideal count = normalised valuation). -> item (a).
- `BottomData.Rel U c` := ∀ T ∈ BaseRowSpace W, ∃ p : Mu u → ℂ, ∀ φ₀ φ t F F' (HEq F F') α α', α p φ₀ + α' (c t · perCol u (tup t) φ (jA t (rV0·F))) = 0 → ∀ y v, α d.per (Uφ₀) T y v + α' d.per (Uφ) (rowFormOfTuple t F') y v = 0. -> item (b); the two equal index sets F, F' are identified, and the coordinate change jA(t)(rV0(t)·F) is absorbed in the notation perCol_{u,t}(φ,F) (as in the link (L2), where Lean uses the same expression).
- `BaseRowSpace W` = multiplicity space of U(Y_0) at the real level group and character (`MultT ... rJ_z realCharacter`) -> R_0. `rowFormOfTuple` -> row_t(F). `BottomData` (fields B : SBes ..., b, a₀, a, k), `BottomData.Pin` (adapted, transport correction, a finite central, k in level group, embedding equation), `BottomData.per` -> per_d: these are notions of P6.S6.R42 (statement of R42 uses them; chunk e). Not unfolded further here.
- `FamilyAllConditions W` (FamAllQ.lean 29-31), `FamilyServedCondition W` (27-28), `FamilyRatioCondition f` (24-26), `qPrime_alt` (23), `LinkVanishes`, `LinkTailCondition`, `LinkDescends`, `LinkSurjective`, `LinkCommutes`, `col0_alt`, `descentToLevelZero` (NotMemQBase.lean 22-42), `GlobalTheory.Fam.UnitRatio` (UnitRatio.lean 22-24), `GlobalTheory.SeeSaw.MainX` (ValLastX.lean 244-250): all read and transcribed as (L1)-(L6), the served condition and the transport relation (eq. P6.S6.R43.transport). The objects of a family character (Col 0, Ram 0, CT, up, col, tail, dn, ioT, per 0, cTop, cBot = Π cI) are those of P6.S6.R42 / P6.S6.R30 (not unfolded further).
No Lean identifier remains in the printed statement.

### Lean declarations read
- `GlobalTheory.MiTop.joint_of_famAllQ_alt`: PROOF-READ. `GlobalTheory.T.joint_of_famAllQ_of_servedQ`: wrapper, PROOF-READ.
- `GlobalTheory.MiTop.rel_of_links_alt` (lines 22-90): PROOF-READ (the census had only SR). The text follows it line by line: U = S⁻¹, r = r_S⁻¹, c(t) = cTop_t(n+1)·s/cBot_t with m = 2(n+1); p(φ₀) = cTop_{μ0}(n+1)·tail(up^{n+1}(col0_{μ0}(S⁻¹φ₀)),G₀)/cBot_{μ0}; MainX applied to the Bool-indexed two-element family.
- `GlobalTheory.T.valuation_eq_zero_of_rootOfSUnitRatio` / `GlobalTheory.Fam.vw_eq_zero_of_unitRatio`: PROOF-READ.

### Results used
P6.S6.R30 (`seesawTransportRelations_of_familyLaws`: LawsX ⇒ MainX; with the named inputs A.6.3, A.6.2), P6.S6.R42 (definitions of the family laws). A.8.5 in deps: not used. m even and ≥ 2: field of the ranks (`D.R.m_even`, `D.R.two_le_m`), P2/P3 ranks — not in deps.

### Disagreements with the sketch
None of substance. The sketch's "for all twists t, all F" hides the two equal index types F, F' (HEq); identified in the text.

### Ledger: none.

---------------------------------------------------------------------------------------------------
## P6.S6.R43a  Unitary group data, Bessel subgroups, level, archimedean Bessel functions (definition, Origin F, Ready C)

### STATEMENT PASS (field by field)
- `Formalism.MainNotions.S.AutInst` (GlobAut.lean 32-73, read): F,E number fields, CM datum, n, J hermitian with det ≠ 0, lattice L (span, f.g., self-dual), ε_v, φ_v (over v), P_v with P_v* J^{φ_v} P_v = J_{ε_v}, topology on U(J)(A_f) with principal congruence subgroups as basis (topf_open, topf_basis). Abbreviations Ginf = Π_v UJ(ε_v), Gf, GA, L2, Kset, Kg, UnipMod, IsFundDom, IsRightReg, IsPosType, IsAdmIdem, IsRConvF, IsHilbTensor: read. -> (A),(B).
- `Formalism.MainNotions.S.RowsAut` (GlobAut.lean 227-256, read): μf Haar, fund + IsFundDom, lam, H_v, σ_v, w_v, Hs + tens (IsHilbTensor), R (IsRightReg), g, g₀, e (IsAdmIdem), Re (IsRConvF). -> (B).
- `Formalism.L2.SG.HidaSetting.HidaSetting` (HidaSetting.lean 179-329, read in full) and the helper definitions lines 20-178 (hJ, spanLt, InS, InN, nxt, rootCoord, psiR, rv, Sinf, Ninf, psiInf, psiEinf, VA, incl, hA, mL, InMod, ZMod', InAt, OneOff, divN, Nfin, psiFin, K2cong, K2set, chi2f, IsRepS, IsSFund, IsHaarOnSet, IsQuotMeasS, IsWu, Hset, matW, latSpanS, aaD, crdOf) and namespace lines 332-379 (K2, chi2, volK2, dv, ph, LevelSubgroupCharacter, LevelSubgroupNormalized, MeasTie): read. -> (C1)-(C12), (D), level conditions.
  - VS D = D.sp.Y 0 (`Formalism.MainNotions.S.VS`), ddS = different of F extended to E, epsS, lamS: read. FixedHyp / IsLift / IsFixedConv: read; transcribed in (C4) in words (INFERRED reading of `XLam`, `Lsub`, and the constant `gS D` used there, which were not opened: the text says "c_a = 1 at primes dividing g").
  - IsDS (DiscreteSeriesUnitary.lean 69-74), IsKTypeOf, IsURepOn, IsIrredOn, IsSqIntOn, IsFdeg, fdegOf, vNormSq, lowK, lowKSub, IsLowUnit, Formalism.MainNotions.S.IsHCTypeU: read; transcribed in (C1) and (C9).
  - `Formalism.L2.SG.ProjRows.phInf`, `mInf`, `IsOpInt`: read -> (C2).
  - MeasG.IsTextNorm: read -> (C12). `measW` normalisation and MeasTie: summarized (tie stated as a separate condition, as in Lean where MeasTie is a Prop, not a field).
- `Formalism.L2.SG.PoincareInHH.HinfS`, `PI.InHHClassFin.HfinS` (duplicate of `Formalism.L2.SG.PoincareInHH.HfinS`), `Sfin`, `PoincareSetting.fixSet`, `Hinf`, `Hfin`, `Gam`, `iotaI`, `iotaF`, `piRep`, `Ku`, `psiK`, `Cu`, `SfinU`, `Srat` (PoincareInHH.lean 1-160): read -> (D).
- `Formalism.L2.SG.RowsDef.HH`, `HHB`: read -> HH = range(R_e ∘ T_∞).
- `Formalism.MainNotions.S.Draft.SData` (DataS.lean 13-85): read; NOT unfolded as part of the definition (it is the abstract record of the Gram expansion of Part VIII: cdScale, Del, cloud_gap, letters, HH, Cu, Pu, volN, volH, terms, ...). Summarized in rem:P6.S6.R43a.abstract; the ties `STies`/`ConcTie` between the abstract and concrete layers were not read.
Unread/INFERRED: the exact form of `Formalism.L2.SG.ProjRows.muInf` (a fixed Haar measure on G_inf), `rr_GF` (rational points embedded diagonally), `D.hcW` (HC type of the word), `Formalism.MainNotions.S.Lat.XLam`, `Lsub`.

### Disagreements with the sketch
- Sketch "H(u) = pointwise stabiliser of {e_a,f_a,z_u}" agrees; sketch "S(u)_f = {x : (x−1)e_a ∈ ⟨e_b : b<a⟩, (x−1)z_u ∈ ⟨e⟩}" agrees with `Sfin`. The sketch omits N(u), ψ_u, the measures, and the many congruence data of the level group K_2 (Lean: K_2 is defined by explicit congruences modulo g = g_0 g_1 on a finite-adelic frame e⁰,f⁰,z⁰,β,β^∨, and χ_2 by an explicit additive character); included.
- ψ_∞ and ψ_f are divided by g = g_0 g_1 (Lean `psiR ... / gg`, `divN`); not in the sketch.
- The admissible idempotent e of the rows datum is, in the Hida setting, e = μ_f(K_2)⁻¹ χ̄_2 1_{K_2} (`e_eq`).

### Ledger: none (definition). Letters a, f, d, k, n, t, u are used locally as in the sketch (hyperbolic index a, vectors f_a, formal degree d_v, word u); the rank n of the general datum was renamed 𝗇 (C.1). Editors may wish to rename a, f_a.

---------------------------------------------------------------------------------------------------
## P6.S6.R43b  Column spaces (proposition, Origin F)

### Lean declarations read
- `Formalism.L2.SG.PoincareInHH.PoincareSetting.Cu` (= `Formalism.L2.SG.ColsDim.Cols` with ιI, ιF, Ku, psiK, piRep): STATEMENT-READ (definition). `Formalism.L2.SG.ColsDim.Forms`, `Cols`, `Equi`, `Sharp`, `StabTriv`, `Classes`, `ColsDecomp`, `ColsDim`, `SharpBij`: read.
- `Formalism.L2.SG.ColsDim.columns_dimension`, `equi_dim`, `decEquiv`, `extF`, `extF_eq`, `extF_mem`, `exists_dec`, `dec_unique`, `colsEquiv`, `toEqui`, `toEqui_mem`, `ofEquiFun`, `ofEqui_mem`, `dualRep`, `columns_decomposition`, `sharp_bijective`: PROOF-READ. The text's Steps 1-3 follow colsEquiv, decEquiv, equi_dim.
- `Formalism.L2.SG.PoincareInHH.PoincareSetting.ColsLink`, `K0`, `HaarTransversal`: STATEMENT-READ (ColsLink is outside the cone by the textual index). Users of columns_dimension in the cone: `Formalism.L2.SG.PoincareInHH.Cut.cols_dim_of_neat` (with K' = K_u), `PIW.MassDataColumns.colsDimStep_of'`: STATEMENT-READ.
- `Formalism.L2.SG.TermOp.sharp`, `TermOp.ColSys`: STATEMENT-READ (definitions) -> (iii).
- `Formalism.BasicNotions.D7.duS` (= finrank Mu0), `Formalism.MainNotions.Lnk.RamRank_at` (Prop, outside cone), `Formalism.MainNotions.Lnk.iotaC`: STATEMENT-READ -> (iv).

### Disagreements with the sketch
- The sketch states "C_u is finite-dimensional" unconditionally; Lean proves it only under neatness (no non-trivial element of Γ(u) conjugate into K' ⊇ K_u) and finiteness of the double coset set (`columns_dimension`: K ≤ K0, StabTriv ιf K0, Finite Classes). The statement follows Lean.
- The sketch's "identification T ↦ T♯" is, in Lean, defined relative to a column system (`ColSys`), and is conjugate-linear (Riesz `toDual.symm`); bijectivity holds when the h_ϱ represent the double cosets (columns_decomposition + Riesz). Stated so.
- The sketch's "dim C_u^ram = r_u = d_u(1 − 1/(T_u −1))^f" is in Lean a NAMED CONDITION (`RamRank_at`: dim M^ram_u = d^S_u (1 − 1/(T_u − 1))^f), not a theorem here; stated as a definition in (iv). Where it is proved: not located in this chunk (census: "proved elsewhere, old C8/C9").
Results used not in deps: P3.S4.R02 (M^0_u, M^ram_u, ε_u).

---------------------------------------------------------------------------------------------------
## P6.S6.R43c  Finite dimensionality of HH (theorem, Origin R, mode reduce)

### Lean declarations read
- `Formalism.L2.SG.RowsDef.RowsFinDim` (RowsDef.lean 67-82): STATEMENT-READ; the printed statement is this Lean statement (e locally constant, supported in Kset, R_e weak integral; σ_v unitary irreducible with formal degree; w_v unit with integrable phLoc; T with IsOpInt for phInf).
- `GlobalTheory.rowsFinDim_link` := `CompanionTheory.D.gk.RF.automorphic_forms_finite_dimensional`: PROOF-READ at the top (assembly from `rowsFinDim_of` with reduction theory: gamSub, geoInf, cuspInf, fundamental_domain_discrete_of, ...). Its inputs (cone of 129 declarations) are the archive's own proof of a classical theorem and are not reproduced (W4).
### Reduction (printed proof is NOT the formal proof; list in Appendix B.2)
Steps: bi-invariance of e under an open compact K' (ours; elementary) -> range R_e ⊂ (L²)^{K'}; commutation R_e T_∞ = T_∞ R_e (Fubini); finiteness of class numbers (A.6.3 reduction theory) -> ⊕ L²(Γ_i\G_∞); projection property of ρ(d c̄_{w,w}) for square-integrable σ (Knapp, Ch. IX, Prop. 9.6 — ref to verify); Harish-Chandra finiteness of automorphic forms with fixed K-type and infinitesimal character (A.6.3, A.6.2, A.6.1).
Note: RowsFinDim does not assume e idempotent nor σ discrete series beyond square-integrability; the reduction uses neither.
Results used: A.6.1, A.6.2, A.6.3 (A.6.1 not in deps). RefCheck pending (Knapp reference; A.6.3 entry "finite dimensionality of spaces of …").

---------------------------------------------------------------------------------------------------
## P6.S6.R43d  Uniqueness of Bessel maps for gapped discrete series (theorem, Origin R, mode reduce)

### STATEMENT PASS (done although Ready B, because the statement had to be unfolded)
- `CompanionTheory.Lime.BM.UniqGap` (AtFormAdmOneOfSteps.lean 15-27): read. Unfolded: `Formalism.QuantumDeterminants.Hpk` (the form of signature (r+k, r+1) on C^{2r+k+1}), `eI` (= a), `esI` (= 2r+k−a), `UH`, `UWset` (stabiliser of e_a, f_a, z), `Nset`, `inWb`, `Tz`, `GapAtLeast`, `IsHCParam`, `PI.UpqRep.IsDSHpk`, `IsCayleyU`, `IsCayley` (P invertible, P*J_εP = Hpk, P unitary), `Formalism.IndefR.Fock.SquareIntegrableRepresentations.IsDS`, `PI.UpqRep.IsHCTypeW`, `IsFrameW`, `blockW`, `Formalism.MainNotions.S.IsHCTypeU`, `PI.BesselMapUniq.psiGen`, `ellA`, `IsBesselMapSm`, `IsCWCont`, `PI.UpqRep.smoothVecs`, `IsSmoothVec`: all read. The Lean "r" is the paper's r_S (number of hyperbolic pairs) and N = 2r_S + k + 1 = r in the application (k = rank of X_0, r = k+m−1, m = 2r_S+2); the text uses r_S.
- `Formalism.L2.SG.LocWSOf.BesselOfW` (LocWSOf.lean 237-257): read; `Formalism.FourierDecayAlt.ThreeDimData.GapOK`, `aOf`, `AG`, `dN`, `AS`, `Mexp`: read and printed explicitly; `Formalism.QuantumDeterminants.psi`, `ell` (= Σ_a ℓ_a): read; `PI.UpqRep.IsLowUnitH`: read. NOT read: `IsSPsiEquiv`, `eFun`, `rconv`, `l2SG`, `IsHaarOn`, `IsQuotMeas`, `muS` in the BesselOfW context; their transcription in (ii) (left (H_zN, ψ⊗π)-equivariance; reproduction by right convolution with d·conj⟨σ(·)w,w⟩; 0 < L²-norm over H_zN\G < ∞) is INFERRED from the names and from the parallel definitions `IsWu` of R43a.
### Lean proofs
- `CompanionTheory.Lime.BM.uniqGap_holds` := `CompanionTheory.Bmu.besselMapUniqGap` (archive's own proof, directory LocalBesselUniqueness, not surveyed): not reproduced (W4).
- `GlobalTheory.T.bessel_multiplicity_one_large_gap_and_whittaker_bessel` = ⟨uniqGap_holds, besselOfW_holds⟩: PROOF-READ (wrapper). `Formalism.MainNotions.BridgeCS3dBOW.besselOfW_holds` (via `dDFormOne0`, `bow_core`): read at top level only.
### Reduction (printed proof is NOT the formal proof; list in Appendix B.2)
(i) to the uniqueness of Bessel models for real unitary groups (A.6.4, Jiang–Sun–Zhu GAFA 20 (2010), Thm A — ref to verify), after identifying R = U(W_0) ⋉ N_r as the Bessel subgroup, H^∞ as an irreducible Casselman–Wallach representation (A.6.2) and smooth Bessel maps as continuous R-equivariant maps. The gap hypothesis is not used (as the blueprint note anticipated). IsHCTypeW makes π|_{H_z} irreducible (ok, checked: IsKTypeOf ... ⊤ with the minimality clause).
(ii) via the projection property of discrete-series matrix coefficients on L²-Ind_R^G(π⊗ψ) (same reference as R43c Step 4) and a local Sobolev bound for evaluation at 1 (standard; reference to be added by editors). The archive's route (dDFormOne0, bow_core) is different.
Results used: A.6.2, A.6.4 (in deps); A.6.1 implicitly through the definition of discrete series. Deps P2.S4.R01a, P3.S4.R02, P3.S4.R03, P5.S2.R10, P5.S2.R11, A.6.8, A.8.5: not used by the reduction (they belong to the archive's own proof).
### Disagreements with the sketch
- Sketch: "any two smooth Bessel maps are proportional"; Lean: "linearly dependent on smooth vectors" ((a,b) ≠ (0,0) with aB₁+bB₂ = 0 on H^∞). Lean followed.
- Sketch omits part (ii) (BesselOfW), which is a Lean root of the unit; added.
- Sketch's gap ≥ 120N³ needs also k ≥ 1 (in UniqGap) and, for (ii), the two further bounds of GapOK; printed.

---------------------------------------------------------------------------------------------------
## Compilation
`build_section.py ... --name P6_S6_f`: OK, pages = 19, undefined control sequences 0, multiply defined labels 0, 52 undefined references (results of other sections, expected), 11 overfull boxes > 10pt (max 35pt, long inline formulas).

---------------------------------------------------------------------------------------------------
## REVIEW RESPONSES (referee pass; review file paper/tex/reviews/P6_S6_f.review.md; original draft backed up at paper/tex/build/scratch_P6_S6_f_referee/P6_S6_f.orig.tex)
- F1 (L1, theta-function facts attributed to P6.S3.R01): fixed. The laws (Heisenberg operators preserve theta functions; absolute convergence and Heisenberg adjointness of the X-pairing) are now recorded in ledger item (c) with Lean entry points `GlobalTheory.HeisThetaLaws.heis_theta_laws`, `GlobalTheory.ThetaPairingLaws.ipO_laws` (STATEMENT-READ by the referee) and cited from the proof; the commutation rule and the preservation by ω are cited to the item "Weil data" of P6.S3.R01, which states them. "n ≥ 1" replaced by n ∈ N (Lean allows n = 0).
- F2 (L4, RealZeta cited to P6.S3.R03, which does not state it): fixed by ledger item (z) in rem:P6.S6.R42a.L1.ledger, with the route of `GlobalTheory.RealZetaProof.realZeta` (PROOF-READ by the referee at the level of its steps) and the three unreconstructed inputs; L4, L5, L7 (via L5) and the theorem now assume (z). Editors: either add the "Consequence" clause of the blueprint to P6.S3.R03 or keep the ledger item.
- F3 (level letter k clashing with the rank k): fixed; levels and reach lengths are now j throughout (N5)-(N7), L1, L4, L5, L7, theorem and proof; stepPar index in the proof of (iv) renamed i; basis index of L6 renamed i, i_0.
- F4 (L3 hypotheses): fixed ("c admissible", "stage at level j ≤ m"), as in the Lean `ForStage`.
- F5 (adapted majorant undefined; place letter w): fixed; (N9) defines "adapted to the model" as in Lean (a_τ^*(G_τ s_τ)a_τ = 1) and the archimedean places are indexed by τ in (N9), L4, ledger (z).
- F6 (L8): fixed; the statement now has the Lean hypotheses (positive definite hermitian form on A; on C a sesquilinear form with Re⟨x,x⟩ > 0), and the labels in (5) are β_i ∈ J. The proof notes where additivity and positivity on C are used.
- F7 (ledger (e) partly reconstructible): fixed; the Witt-index bound is proved in L5 (isotropic E-subspace ⇒ dimension ≤ smaller signature entry ⌊(m−j−1)/2⌋ ≤ m < t since 3m < t, P2.S4.R01b), following `GlobalTheory.ChainOnto.WittTwo.wittIndex_lt_and_two_split` (PROOF-READ); only the splitting of the places above 2 remains in (e).
- F8 ("unfolding"): fixed (identification of the quotient integral with the integral over the fundamental domain, ledger (g)).
- F9 (P6.S3.R05 printed only for twisted stages but used here for untwisted ones): NOT repairable in this chunk; the fix belongs to P6.S3.R05 ("for (c,w) (or for c)" as in P6.S3.R04). Reported to the editors.
- F10 (form of P4.S4.R03 used: Lean `GlobalTheory.Core.Rk.IP.HeckeForm` with L^S, d^S, the doubling height and its value 1 on stabilisers): NOT repairable here (P4 not written); editors to check P4.S4.R03 against `HeckeForm` and `doublingHeight_eq_one_lattice_stabilizer_components`.
- F11 (R43 notation; dropped classical hypotheses): fixed. The data paragraph, statement and proof of R43 are rewritten in the notation of P6.S6.R42 (chunk e): 𝔗, s_0, Q(s), 𝒮(s), s(w), 𝐌_u (= 𝖢_u), λ_s(F), ϱ_s(F), α_s(F), perCol_{u,μ(s)}, 𝐭_s, col^0_s, dsc_s, c_Top, c_Bot, bottom datum 𝖽 with period P_𝖽, links (LV),(LT),(LD),(LS),(LC),(FR), ∼_𝒮; m = 2r_S+2; the similitude ratio is c_U, the coefficient function γ, the scalars ζ_0, ζ_1, the element of 𝕃 in (a) ϰ (no reuse of t, n, r, f, d, \Top, r_S, M_u, α). The assumption of A.6.2, A.6.3 (Lean hypotheses `HarishChandraModules`, `CuspRapidDecay`) is now stated. The proof was re-checked line by line against `rel_of_links_alt` (lines 22-90): U = Σ^{-1}, c_U = ϱ^{-1}, γ(s) = ς c_Top(r_S+1)/c_Bot, 𝔭 as in Lean line 53, the Bool-indexed two-element family, (LC)+(LT) for the premise, (LV) for the conclusion; c_Bot ≠ 0 from the coherence of the tuples ((hIs t).cI). The family laws are defined as the conclusion (i)-(viii) of P6.S6.R42 (= Lean `FamilyAllConditions`), the served condition as Lean `FamilyServedCondition` (p prime, qPrime_alt(μ_w) p ⇒ (p) ∉ w).
- F12 (G^♮ on level-0 elements): fixed by following P6.S6.R42's identification of elements with underlying maps.
- F13 (R43a: convention of R_e, T_∞): fixed; both are written as weak integrals R_e = ∫e(h)R(1,h)dμ_f, T_∞ = ∫ph(h)R(h,1)dμ_∞ (⟨R_e y,x⟩ = ∫e(h)⟨R(1,h)y,x⟩), which is Lean `IsRConvF`/`IsOpInt` after the conversion ⟪x,·⟫ = ⟨·,x⟩; a convention sentence for R43a-R43c is added. R43c Step 1 rewritten in this form (convention-free). R43c Step 4 projection computation re-checked: ρ(ph) with ph = d·conj⟨σ(·)w,w⟩ is the projection onto {A(w)}.
- F14 (R43a (C4) inexact, inference printed as fact): fixed; (C4) now prints Lean `FixedHyp` = IsLattice ∧ IsUnimodular ∧ IsLift ∧ IsFixedConv (gS = g_0 g_1), unfolded through `XLam` = L_0 ∩ X_e and `Lsub` = (L_0 ∩ X_e^⊥ + X_e) ∩ X_e^⊥ = (L_0 ∩ X_e^⊥) + X_e (X_e isotropic) (PROOF-READ definitions by the referee).
- F15 (R43a (B)): fixed (natural numbers g, g_0; σ_v a map to bounded operators; tensor-product conditions spelled out as in `IsHilbTensor`); also 𝗇 ≥ 0 (Lean n : ℕ).
- F16 (R43a (C12) not checked): unchanged; remains NOT CHECKED (`MeasG.IsTextNorm`, `MeasW.IsTextNorm` not unfolded by writer or referee).
- F17 (R43b (iv) target of ι_C; source letter): fixed; ι_C : 𝖢_u → C^rec_u, with C^rec_u the column space of the abstract record (Lean `D.s.Cu u` via `(D.s_Cu u).symm`), explicitly distinguished from the concrete C_u.
- F18 (Γ_f(u)): defined; (iii) "represent the double cosets" made precise (ϱ ↦ Γ_f(u)h_ϱK_u bijective).
- F19 (R43c citations): fixed; HC finiteness cited to A.6.2; moderate growth of L², K-finite, Z-finite functions attributed to Harish-Chandra/reduction theory (A.6.3); projection property attributed to Schur orthogonality (A.6.7, A.6.1) with Knapp as a secondary reference (ref to verify).
- F20 (R43c measure of the formal degree): fixed (the fixed Haar measure μ_v of U(J_{ε_v}), Lean `muG`).
- F21 (R43d (ii) integrability of ph): fixed; integrability of the matrix coefficient from the gap via A.6.8 (in deps), and the opening sentence now says the reduction of (ii) uses the gap through this integrability. (Lean BesselOfW assumes GapOK; the archive's own proof route is different; the printed proof remains a reduction, origin R.)
- F22 (R43d (ii) smoothness/Sobolev; π⊗ψ; equality everywhere): fixed (Dixmier–Malliavin, A.6.2; local Sobolev inequality with ||f|| left R-invariant; continuity of W gives equality everywhere).
- F23 (R43d statement): fixed ("for some unitary P", as in `IsDSHpk`/`IsLowUnitH`; (α,β) instead of (a,b); ψ(g) = exp(i Re(c ℓ(g))) with ℓ = Σ_a ℓ_a; the measures and the quotient measure of (ii) and the minimal-K-type condition on w made explicit as in `BesselOfW`).
- Not changed (editor-level notation, kept for compatibility with P6_S6_g, which cites them): index a and f_a, d_v, g_0 in R43a/R43d; dummy counts n in L1/L6.

### Compilation after repair
`build_section.py ... --name P6_S6_f`: OK, pages = 20, undefined control sequences 0, multiply defined labels 0, 72 undefined references (all to results of other sections or Appendix A), 9 overfull boxes > 10pt (max 35pt).

---------------------------------------------------------------------------------------------------
## CLOSURE (closing editor, job P6_S6_f, 2026-11-30)

Two Ledger remarks before (rem:P6.S6.R42a.L1.ledger with items (a), (b), (c), (z); rem:P6.S6.R42a.ledger with items (d) to (g)); one after (rem:P6.S6.R42a.ledger, rewritten: Step 1 of the new lemma L11). The label rem:P6.S6.R42a.L1.ledger is gone with its remark (no file cites it). Backups of the file before the closing edit: paper/tex/build/scratch_close_P6_S6_f/backup1.tex, backup2.tex (intermediate states).

### Items, kinds, actions
rem:P6.S6.R42a.L1.ledger
- (a) support of the function of level type (g_f in the level group if Phi(x) and Phi(g.x) are both non-zero). Kind 4. New lemma res:P6.S6.R42a.L9 (stated for every Phi with the support property; the formal statement is the case Phi = h_fin, so the printed form is a correctly proved stronger form, said in the proof). Lean read: `GlobalTheory.T.finitePart_mem_level_of_thetaDatum_ne_zero` STATEMENT-READ; `GlobalTheory.SuppLevO.finE_mem_lev` PROOF-READ (48 lines, all steps), `GlobalTheory.SuppLevO.datum_spec` PROOF-READ; `GlobalTheory.T.frameMatrix_weilPairAction_left_inv`, `GlobalTheory.T.integral_idempotent_mul_of_unit_topBlock_reductions`, `GlobalTheory.T.selfDualFrame_conj_integral_smul_of_integral`, `GlobalTheory.T.mem_level_of_type_place_reductions` STATEMENT-READ. The written proof follows finE_mem_lev (top block invertible => h_P in GL_n(O_P); conjugate place by self-duality; reduction b_P^{-1} a_P).
- (b) separation by finite Heisenberg operators. Kind 4. New lemma res:P6.S6.R42a.L10. Lean read: `GlobalTheory.HalfSep.sep` PROOF-READ (97 lines); `GlobalTheory.T.heisenberg_fix_and_kill_theta_off_support_move` STATEMENT-READ; `GlobalTheory.PlaceTensor.halfWaves_span` PROOF-READ (58 lines; it expands Schwartz-Bruhat functions on the e-half in modulated translates of the lattice indicator via the abstract lemma `mem_waveSpan`); `GlobalTheory.ThetaOrth.exists_char_of_wave` STATEMENT-READ; `GlobalTheory.LatVac.latO_selfDual_approx_sign` STATEMENT-READ (proof skimmed: `char_sympl_eq_one`, `mem_of_char`); `GlobalTheory.LatLevel.level_of_generators` STATEMENT-READ. The finite Fourier argument printed (perfect pairing A x B -> C^x, |A| <= |B| <= |A|) is ours; it replaces the abstract wave-span lemma; same content, INFERRED equivalent.
- (c) first half: finite Heisenberg operators commute with the Fock construction. Kind 3. Pointer in the proof of L1: `GlobalTheory.T.heisenberg_combination_comm_fockPolynomialVectors` STATEMENT-READ; proof `GlobalTheory.FockFiniteHeis.heis_comb_pureTensorO` PROOF-READ and `GlobalTheory.FinTranslate.finite_translate` PROOF-READ (commutation with the archimedean derivatives, disjoint supports).
- (c) second half: theta-function laws. Kind 3. Pointers in the proof of L1: `GlobalTheory.HeisThetaLaws.heis_theta_laws` STATEMENT-READ, `GlobalTheory.ThetaPairingLaws.ipO_laws` STATEMENT-READ (method stated: periodicity and boundedness; substitution Z -> Z - y).
- (z) archimedean zeta non-vanishing, assembly. Kind 4. New lemma res:P6.S6.R42a.L14 (= Lean `GlobalTheory.ChainOnto.RealZeta`). `GlobalTheory.RealZetaProof.realZeta` PROOF-READ (111 lines). Uses P6.S3.R03 (b) (LL and ZL for the dual parameters, read in the printed statement), A.6.2 for the highest unit vectors, L12, L13 and the Haar decomposition.
- (z) factorisation over the real places. Kind 4. New lemma res:P6.S6.R42a.L12. `GlobalTheory.FockProdCoef.ipTh_ptOf_glue` PROOF-READ (lines 210-292: induction over finite sets of places); `GlobalTheory.T.fockOperators_distinct_real_places_commute_theta` STATEMENT-READ; `GlobalTheory.FockProdCoef.ptOf_glue`, `GlobalTheory.FockProdCoef.ipTh_self_ne_zero` STATEMENT-READ. Its one-place input is L11.
- (z) one-place identity over two vacua. New lemma res:P6.S6.R42a.L11 (= `GlobalTheory.T.fockCoefficient_realPlace_two_vacua`); `GlobalTheory.VacCoefAtPlace.coef_at_place` PROOF-READ, `GlobalTheory.VacCoefAtPlace.polar` STATEMENT-READ, `GlobalTheory.VacCoefAtPlace.coef_vac` PROOF-READ at the level of its steps (68 lines). Step 2 (polarisation) written. Step 1 (the quotient <omega pt(x;P), pt(x;Q)>/<x,x> does not depend on the vacuum x): kind 5, STILL OPEN, kept in rem:P6.S6.R42a.ledger. Inputs of coef_vac read at statement level only: `GlobalTheory.OnePlaceFock.fock_at_one_place` (38 lines), `GlobalTheory.ArchRec.LieAtPlace.lieAt_of_vacAt` (dom 19; definition `GlobalTheory.ArchRec.LieAt` read), `GlobalTheory.ArchRec.SideAt.side_at`, `GlobalTheory.ThetaL2InnerProduct.exists_l2_unitary_theta_of_fundamentalDomain`, `GlobalTheory.ArchRec.FockCoef.coef_of_side` (191 lines), `GlobalTheory.nonempty_fockData_pair` (dom 210). Reach of `GlobalTheory.T.fockCoefficient_realPlace_two_vacua`: 5438 declarations.
- (z) Haar decomposition of G_{s,infinity}. Kind 3. Pointer in L14: `GlobalTheory.T.integral_realUnitary_haar_eq_prod_Upq_haar` STATEMENT-READ (proof `GlobalTheory.HaarReal.integral_prod_eq`, 27 lines, not read: uniqueness of Haar measure on a product and Fubini).
- (z) height bound. Kind 4. New lemma res:P6.S6.R42a.L13 (= `GlobalTheory.T.realMatrixCoeff_fockVectors_le_doublingHeight_pow`). `GlobalTheory.TwBound.tw_bound` PROOF-READ (30 lines): doubled Weil datum, see-saw in operator form, Siegel-Weil section in the degenerate principal series, K-hat finiteness, Iwasawa bound, product formula of the height. Printed with P4.S3.R13.L6, P4.S3.R13.L7, P4.S4.R03 (b), A.5.12 (b)(ii), A.5.1 (statements read). Note: the remark of P6.S5.R05.L1 (twisted analogue) described this bound as "a direct estimate of the Gaussian integral"; the formal route is the doubling route printed here.

rem:P6.S6.R42a.ledger (old text)
- (d) Cartan frame, adapted majorant, conjugate values in the cusp forms of P4.S4.R03. Kind 3. Pointer in L5: `GlobalTheory.T.thetaChainStage_realData_conj_value_mem_cuspForms` STATEMENT-READ; proof `GlobalTheory.ChainOnto.conj_stage_val_mem_A0_and_cartan_frame` PROOF-READ (sortedFrame, exists_maj_cart, conj_multiplicityValue_mem_cuspFormsArchimedeanKFinite: definitions and K-finiteness).
- (e) places above 2 split. Kind 1. Cited \cref{res:P4.S4.R00b}~(ii) (printed statement read: CM datum of a raw host, d = 7 mod 16, conjugation sends varsigma to -varsigma); the host of the point contains a raw host (P3.S4.R02 (P1), P2.S5.R05 (a), P1.S5.R09 (R1), (R3), art(-1) = c). Lean `GlobalTheory.Core.Rk.IP.Model.isSplit_two` STATEMENT-READ (on the Lean line of P4.S4.R00b). The Witt-index half is also cited to P4.S4.R00b (i); the direct argument is kept.
- (f) first half: Fock test functions fixed by the lattice Heisenberg operators off S. Kind 3. Pointer in L5: `GlobalTheory.T.thetaChainStep_fockVector_sphericalOffS` STATEMENT-READ; proof `GlobalTheory.ChainOnto.fock_sph` PROOF-READ and `GlobalTheory.FockSph.isLatVac_pureTensorO_off` PROOF-READ; definition `IsSphOff` read. Also `GlobalTheory.T.isFockVec_ptOf_of_isVacVec` STATEMENT-READ.
- (f) second half: characters unramified off S. Kind 1: (C3), (C5) of \cref{res:P6.S3.R01} (as in the proof of P6.S3.R04 (a)).
- (g) doubling height continuous, values in (0,1], product formula on Off(s); partial normalising factor analytic and non-zero on Re s > 0. Kind 1: \cref{res:P4.S4.R03}~(b) (printed statement read; Lean `hgtL_props`, `dSfun_analytic_ne_zero` on its Lean line = the targets of `doubledLatticeHeightFun_properties`, `partialNormalizingFactorProduct_analytic_ne_zero`, which were read).
- (g) quotient integral = integral over the fundamental domain. Kind 3. Pointer in L5: `GlobalTheory.T.integral_quotient_eq_setIntegral_fundamentalDomain` STATEMENT-READ.

### Statements changed or added (for the auditor)
- res:P6.S6.R42a.L9 added (Lean root `GlobalTheory.T.finitePart_mem_level_of_thetaDatum_ne_zero`; stronger form: any Phi with the support property of h_fin).
- res:P6.S6.R42a.L10 added (root `GlobalTheory.T.heisenberg_fix_and_kill_theta_off_support_move`; IsSBHalf and IsThetaAt unfolded: support in W_e, k.supp in Lambda_W, invariance under k Lambda_e, theta = T(Phi) for every e-place model and one exists).
- res:P6.S6.R42a.L1 changed: the assumption on facts (a)-(c) removed; now exactly CoefSupp minus the node gap (stronger, unused).
- res:P6.S6.R42a.L11 added (root `GlobalTheory.T.fockCoefficient_realPlace_two_vacua`; general Y, Y', models, Weil datum; three vacua at tau; proof incomplete at Step 1, Ledger).
- res:P6.S6.R42a.L12 added (root `GlobalTheory.T.thetaInner_fockProduct_eq_prod_realPlaces`; IsVacVec = non-zero theta function, Fock vacuum at every tau; glue P = product of the P_tau; g in U(Y)_infinity).
- res:P6.S6.R42a.L13 added (root `GlobalTheory.T.realMatrixCoeff_fockVectors_le_doublingHeight_pow`; IsMaj = majorant frame, adaptedness a_tau^*(G_tau car_tau)a_tau = 1; exponent rk Y'/2).
- res:P6.S6.R42a.L14 added (root `GlobalTheory.ChainOnto.RealZeta`; hypotheses node gap and A.6.2 = HarishChandraModules of `thetaChain_realZeta_nonvanishing`; integrability of z stated explicitly, implied in Lean by the non-zero integral).
- res:P6.S6.R42a.L4 changed: "Assume the node gap and (a)-(c), (z)" -> "Assume the node gap and A.6.2".
- res:P6.S6.R42a.L5 changed: ledger assumptions -> node gap and A.5.1, A.5.2, A.5.3, A.5.4, A.5.5, A.5.8, A.6.2, A.6.3 (the classical hypotheses of P4.S4.R03 plus A.6.2 for L14).
- res:P6.S6.R42a.L7 changed implicitly (text unchanged; "under the hypotheses of L5").
- res:P6.S6.R42a changed: ledger assumptions -> A.5.1, A.5.2, A.5.3, A.5.4, A.5.5, A.5.8, A.5.10, A.6.1, A.6.2, A.6.3. Mapping of the hypotheses of the Lean root `GlobalTheory.T.ontoAll_of_theta_doubling` to Appendix A (from the Lean lines of P15): WeilRepresentationUnitaryPair A.5.1; WeilSiegelFormulaUnitary, SiegelWeilUnitaryConvergent A.5.4, A.5.5; DoublingMethodLocalZetaIntegrals, UnramifiedDoublingGL A.5.8; HoweUnram A.5.10; DiscreteSeriesCover A.6.1; HarishChandraFinite, HarishChandraModules, CasselmanWallach A.6.2; CuspRapidDecay A.6.3. A.5.2, A.5.3 added because the printed P4.S4.R03 assumes them.
- res:P6.S6.R43a changed in (C12) only (referee finding F16, left NOT CHECKED by the referee): `MeasG.IsTextNorm` and `MeasW.IsTextNorm` (Formalism/LocalToGlobal/SiegelLatticeTheory/CokernelGLCounts/Measures.lean 74-118, read; fields of `HidaSetting` measG_norm, measW_norm) now printed: Haar measures on G(A), G_inf, G_f, G(F_v), the stabilisers of the families of 2r_S+2 vectors (stabT), with mu_G split = product; for each word u Haar measures on H(u), N(u) over A, A_inf, A_f, on S(u)_f and S(u)(F_v), with the product relations for H and N and mu_{S,f} = image of mu_{N,f} x mu_{H,f} under multiplication. Note: the textual index reports IsTextNorm "outside the cone" because it is used through dot notation (measG.IsTextNorm) in HidaSetting.

### Other changes
- (N11) notation for step vectors, Heisenberg operators, W_e, Lambda_e, Phi_p, theta_p, pt_tau(Psi;P), pt(Psi;p); (N12) the c-stage form of P6.S3.R05 (referee F9): its proof applies verbatim to stages for c (checked by reading the printed proof of P6.S3.R05: only |chi_{s'}| = 1 uses twisted stages, and for stages for c it is P6.S3.R02 (a)); pointers to the untwisted formal statements `thetaLiftUpwards_in_cuspSpan`, `thetaLiftUpwardsAdjoint_of_rapidDecay`, `thetaLiftChain_fockVector_levelLaws` (STATEMENT-READ, and UpSpan, UpAdj, LevelLaw definitions read).
- L1 proof rewritten on L9, L10 and the routine pointers; L4 proof cites L14 and P6.S3.R05 (iv) via (N12); L5 proof: verification of the hypotheses of P4.S4.R03 (c) rewritten without the ledger (F10: P4.S4.R03 (c) now printed; checked that the form used, with h^iota, rc of conj F, up of conj F, d^S, holomorphic value of L^S(s+1/2, p x chi_B^{-1}) at t/2, matches; quotient-integral identity as a pointer).
- R43c: the secondary reference "Knapp ... Ch. IX (ref to verify)" removed (primary citations A.6.7, A.6.1 remain). R43d: "Jiang-Sun-Zhu ... Theorem A (ref to verify)" replaced by the citation of A.6.4 with the article title, no theorem number (the Appendix entry carries the reference).
- Build: `build_section.py ... --name P6_S6_f_close`: OK, 27 pages (20 before), 0 undefined control sequences, 0 multiply defined labels, 133 undefined references (other files and Appendix A; every \cref target checked to exist in the file or in label_index.tsv), 6 overfull boxes > 10pt (max 35pt, pre-existing lines).

## DELEGATED TO THE FORMALIZATION (new pointers of the closing edit)
- `GlobalTheory.T.frameMatrix_weilPairAction_left_inv` STATEMENT-READ; matrix identity for the framed coordinates of g.x.
- `GlobalTheory.T.integral_idempotent_mul_of_unit_topBlock_reductions` STATEMENT-READ; integrality from an invertible top block (argument printed).
- `GlobalTheory.T.selfDualFrame_conj_integral_smul_of_integral` STATEMENT-READ; integrality at the conjugate place by self-duality.
- `GlobalTheory.T.mem_level_of_type_place_reductions` STATEMENT-READ; unfolding of the definition of the level group.
- `GlobalTheory.HeisThetaLaws.heis_theta_laws` STATEMENT-READ; invariance of the alternating form, Heisenberg operators preserve theta functions.
- `GlobalTheory.LatVac.latO_selfDual_approx_sign` STATEMENT-READ (proof skimmed); lattice duality computation for Lambda_W.
- `GlobalTheory.LatLevel.level_of_generators` STATEMENT-READ; compactness of g.Lambda_W.
- `GlobalTheory.T.thetaChainStep_finiteDatum_isSchwartzBruhat_half` STATEMENT-READ; comparison of two commensurable lattices.
- `GlobalTheory.T.heisenberg_combination_comm_fockPolynomialVectors` STATEMENT-READ, proof PROOF-READ; finite Heisenberg operators commute with archimedean derivatives.
- `GlobalTheory.ThetaPairingLaws.ipO_laws` STATEMENT-READ; periodicity, boundedness, change of variable.
- `GlobalTheory.VacCoefAtPlace.ptAt_lin`, `GlobalTheory.VacCoefAtPlace.polar` STATEMENT-READ; linearity, polarisation identity.
- `GlobalTheory.FockProdCoef.ipTh_self_ne_zero` STATEMENT-READ; positivity of the norm of a non-zero continuous periodic function.
- `GlobalTheory.T.fockOperators_distinct_real_places_commute_theta` STATEMENT-READ; commutation of operators at distinct real places (disjoint supports, Heisenberg equivariance).
- `GlobalTheory.FockProdCoef.ptOf_glue` STATEMENT-READ; the Fock tensor of a product of polynomials in disjoint variables is the iterated one-place tensor.
- `GlobalTheory.T.exists_weilDatum_hermitianSpaceDoubled`, `GlobalTheory.WeilExist.exists_isWeilDatumO` STATEMENT-READ; existence of the doubled Weil datum (A.5.1, proved in the formalization).
- `GlobalTheory.T.doublingMap_thetaIdentity_any_weilData` STATEMENT-READ (ThetaClause read); operator form of the doubling see-saw, classical (A.5.12 (b)(ii)), proved in the formalization (`GlobalTheory.DoublingTheta.thetaClause`, dom 32, top level read).
- `GlobalTheory.T.siegelWeilSection_doubling_eq_matrixCoefficient` STATEMENT-READ (CoefClause, swSec read); evaluation of the see-saw on the anti-diagonal.
- `GlobalTheory.T.isFockVec_ptOf_of_isVacVec`, `GlobalTheory.T.doublingSeesawTensorMap_polynomial_fock_vector`, `GlobalTheory.T.doubled_cartanInvolution_commute_maximalCompact` STATEMENT-READ; Leibniz rule and commutation of matrices.
- `GlobalTheory.T.adelicIwasawa_doubledGroup_selfDualLattice` STATEMENT-READ; classical Iwasawa decomposition, proved in the formalization.
- `GlobalTheory.TwBound.hgt_io_eq_prod` STATEMENT-READ; product formula of the height at G_infinity (also from P4.S4.R03 (b) with S empty).
- `GlobalTheory.T.thetaChainStep_weilDatum_nonzero_fockVacuum` STATEMENT-READ (proof `stepExpVac`, `stepVec_vac` read); `GlobalTheory.Chain.StepVac.placeModel_span_ne` STATEMENT-READ (proof read at top level; Fourier inversion via `ne_zero_of_wave`).
- `GlobalTheory.T.exists_smooth_kFinite_unit_highestWeight_vector` STATEMENT-READ; highest weight vector of the lowest K-type, smooth by A.6.2.
- `GlobalTheory.T.integral_realUnitary_haar_eq_prod_Upq_haar` STATEMENT-READ; uniqueness of Haar measure on a product, Fubini.
- `GlobalTheory.T.integrable_mul_heightPow_of_bounded_factor` STATEMENT-READ; domination.
- `GlobalTheory.T.thetaChainStage_realData_conj_value_mem_cuspForms` STATEMENT-READ, proof PROOF-READ; definitions and K-finiteness.
- `GlobalTheory.T.thetaChainStep_fockVector_sphericalOffS` STATEMENT-READ, proof PROOF-READ; disjoint supports.
- `GlobalTheory.T.integral_quotient_eq_setIntegral_fundamentalDomain` STATEMENT-READ; definition of the quotient measure.
- `GlobalTheory.T.thetaLiftUpwards_in_cuspSpan`, `GlobalTheory.T.thetaLiftUpwardsAdjoint_of_rapidDecay`, `GlobalTheory.T.thetaLiftChain_fockVector_levelLaws` STATEMENT-READ; formal counterparts, for stages for c, of P6.S3.R05 (the argument is the printed proof of P6.S3.R05).


---------------------------------------------------------------------------------------------------
## AUDIT REPAIR (audit_FA6_04)

### res:P6.S6.R42a.L2  Haar measure on the level set (`pushforward_haar_realPoints_times_level`)
- **Lean declarations read**:
  - `GlobalTheory.T.pushforward_haar_realPoints_times_level` (`PushforwardHaarRealPointsTimesLevelStatement.lean:10-12`): PROOF-READ.
  - `GlobalTheory.ChainOnto.HaarInf.pushforward_haar_real`, `finE_of_mem_ginfC`, `finE_toFin`, `proj_of_mem_ginfC`, `toInf_eq_one_iff` (`PushforwardHaarRealPointsTimesLevel.lean:18-102`): PROOF-READ in full (all 104 lines).
  - `GlobalTheory.T.isCompact_finite_adelic_subgroup_integral_open` (`IsCompactFiniteAdelicSubgroupIntegralOpenStatement.lean:10-12`) and `GlobalTheory.ChainOnto.isCompact_of_integral_open` (`IsCompactFiniteAdelicSubgroupIntegralOpen.lean:11-40`): PROOF-READ.
  - `GlobalTheory.AdelicU.isCompact_levelFin`, `isCompact_levelOff`, `isCompact_levelOffFin`, `isOpen_isCompact_levelOffFin_empty` (`IsOpenIsCompactLevelOffFinEmpty.lean:41-96`): PROOF-READ.
  - `GlobalTheory.T.map_restrict_isHaar_of_open_product_compact` (`MapRestrictIsHaarOfOpenProductCompactStatement.lean:5-7`) and `GlobalTheory.ChainOnto.map_restrict_isHaar` (`MapRestrictIsHaarOfOpenProductCompact.lean:6-46`): PROOF-READ.
  - `GlobalTheory.ChainOnto.intOff`, `ForStage`, `LevFacts`, `PiLocalization₂.Is` (`ChainParSucc.lean:56-177`): STATEMENT-READ (definitions).
  - `GlobalTheory.AdelicU.proj`, `stabLoc`, `borelSpace_HA`, `isTopologicalGroup_HA`, `lcsc_GInf`, `lcsc_GFin` (`OfInfProjInfMulOfFinProjFin.lean:18-93, 153-154`, `HermitianSpaceBaseLatticeEqFrameLattice.lean:251-253`) and `GlobalTheory.AutMult.toInf`, `toFin`, `toInf_mul_toFin`, `continuous_toInf`, `continuous_toFin` (`ForallEventuallyFinLocIff.lean:182-220`): STATEMENT-READ / PROOF-READ.
- **What was added**:
  - Verified the auditor's corrected statement against `GlobalTheory.T.pushforward_haar_realPoints_times_level` (`LevFacts D` holds unconditionally for admissible $c$ and stage $s$ for $c$ at level $j \le m$ by `res:P6.S3.R02`~(a)).
  - Completed and aligned the proof of `res:P6.S6.R42a.L2` with `pushforward_haar_real`, `isCompact_of_integral_open`, and `map_restrict_isHaar`: (1) cited `res:P6.S3.R02`~(a) explicitly for openness and compactness of $K_s$ in $G_s(\A_f)$ and $G_s(\A)$ and openness of $A_s = \mathrm{pr}_f^{-1}(K_s) = G_{s,\infty} \times K_s$; (2) checked $A_s \subseteq \mathrm{Off}(s)$ and proved that $\mathrm{Off}(s)$ is a subgroup of $G_s(\A)$ containing the open subgroup $A_s$, hence open in $G_s(\A)$ and Borel measurable; (3) replaced the earlier unverified Fubini sketch by the formalization's pushforward construction $\mathfrak m_s = (\mathrm{pr}_\infty)_*(\nu_s|_{A_s})$, verifying finiteness on compacts ($\mathrm{pr}_\infty^{-1}(\mathcal K) \cap A_s = \mathcal K \cdot K_s$), left invariance, and positivity on non-empty opens, and deriving $\nu_s$-integrability of $F$ on $A_s$ and $\int_{A_s} F\,d\nu_s = \int f\,d\mathfrak m_s$ directly from change of variables for image measures.
  - Deleted the temporary `Ledger` remark added by the auditor after `res:P6.S6.R42a.L2`.
- **What remains**: Nothing for `res:P6.S6.R42a.L2` (proof complete). The pre-existing `rem:P6.S6.R42a.ledger` on out-of-scope Step 1 of `res:P6.S6.R42a.L11` (from the closing edit) is untouched.

### DELEGATED TO THE FORMALIZATION
- `GlobalTheory.T.isCompact_finite_adelic_subgroup_integral_open` STATEMENT-READ, proof `GlobalTheory.ChainOnto.isCompact_of_integral_open` PROOF-READ; openness and closedness of $K_s$ in $G_s(\A_f)$ and $G_s(\A)$, and compactness inside $\{\kappa \in G_s(\A_f) : \kappa_v \in \operatorname{Stab}(\Lambda_{s,v})\ \forall v\}$ (argument printed).
- `GlobalTheory.T.map_restrict_isHaar_of_open_product_compact` STATEMENT-READ, proof `GlobalTheory.ChainOnto.map_restrict_isHaar` PROOF-READ; Haar-measure properties of the pushforward $(\mathrm{pr}_\infty)_*(\nu_s|_{A_s})$ on $G_{s,\infty}$ (finiteness on compacts, left invariance, positivity on non-empty open sets; argument printed).

---------------------------------------------------------------------------------------------------
## CLOSURE (second closing pass, job P6_S6_f, 2026-12-02)

One Ledger remark before (rem:P6.S6.R42a.ledger: Step 1 of the proof of res:P6.S6.R42a.L11, left open by the first pass); none after. The remark and its label are removed (the only other citation is the generated table of Appendix D, P16_S15, which is regenerated by appendix_BD.py). Backup of the file before this pass: paper/tex/build/scratch_close_P6_S6_f/backup_pass2_before.tex (and backup_pass2_before.evidence.md).

### Item, kind, action
rem:P6.S6.R42a.ledger
- Step 1 of L11 (the quotient <omega(b^(tau),1) pt_tau(x;P), pt_tau(x;Q)>_X / <x,x>_X is the same for all non-zero x in V_tau). Kind 4 (real argument), WRITTEN. Four lemmas added before L11 and Step 1 rewritten as a structured proof:
  - res:P6.S6.R42a.L15 (Fock vectors over a vacuum at one real place; CCR, Fischer identity, injectivity).
  - res:P6.S6.R42a.L16 (infinitesimal Weil action at a real place: derivative along a one-parameter subgroup at tau = quadratic expression in the Heisenberg derivatives + scalar, pointwise for every translate and weakly for the pairing).
  - res:P6.S6.R42a.L17 (Heisenberg derivatives act on pt_tau(x;P) by a first-order polynomial operator L_z independent of the vacuum).
  - res:P6.S6.R42a.L18 (analytic continuation along one-parameter subgroups: abstract uniqueness lemma).
  - Step 1 of L11: Delta(g,P1) = |x0|^2 <omega(g) pt(x;P1), pt(x;Q)> - |x|^2 <omega(g) pt(x0;P1), pt(x0;Q)> on U(Y)_tau x polynomials; hypotheses of L18 checked: (i) from L15(b); (ii) unitarity (polarised Weil axiom, `GlobalTheory.Size.ipO_om`) + L16(b) + L17 twice; (iii) Cauchy-Schwarz + L15(b) + an explicit Fischer-norm estimate ||A^l P1||_F <= 2^{D1} (4M)^l l! ||P1||_F (written in the text, elementary); generation of U(Y)_tau by exponentials (polar decomposition + surjectivity of exp on U(p) x U(q), `GlobalTheory.CoverExp.exists_exp_mul_exp`).
- ROUTE (declared in the text): the formal proof `GlobalTheory.VacCoefAtPlace.coef_vac` compares each vacuum with the abstract Fock model of the oscillator representation of the twofold cover of U(p,q) (`GlobalTheory.nonempty_fockData_pair`, `GlobalTheory.ArchRec.FockCoef.coef_of_side`), which requires the explicit identification of the polynomial operator with the Fock-model operator plus the trace term (`GlobalTheory.ArchRec.SideAt.side_at`, `GlobalTheory.ArchRec.LieAtPlace.lieAt_of_vacAt`, `GlobalTheory.LieScalar.lieFockAll`). The printed proof compares two vacua directly with the same argument (`coef_of_side` uses `family_eq_zero` with D(1)=0, the derivative identity, the factorial bound); it only needs that the polynomial operator is the same for all vacua, which is the content of `GlobalTheory.ArchRec.LieAtPlace.derAll_of_one` (PROOF-READ). Printed route INFERRED-equivalent; every ingredient is a Lean statement read as listed below.

### Lean declarations read (this pass)
- PROOF-READ: `GlobalTheory.VacCoefAtPlace.coef_vac` (68 lines), `GlobalTheory.VacCoefAtPlace.coef_at_place` (first 40 lines), `GlobalTheory.ArchRec.FockCoef.coef_of_side` (191 lines), `GlobalTheory.ArchRec.FockCoef.family_eq_zero`, `GlobalTheory.ArchRec.FockCoef.chain_eq_zero`, `GlobalTheory.ArchRec.FockCoef.ip_sq_le`, `GlobalTheory.ArchRec.FockCoef.inner_fock`, `GlobalTheory.OnePlaceFock.fock_at_one_place`, `GlobalTheory.OnePlaceFock.laws_lemma_7` (lines 171-473: CCR, adjointness, fock_of_ccr application, injectivity), `GlobalTheory.ArchRec.LieAtPlace.lieAt_of_vacAt`, `GlobalTheory.ArchRec.LieAtPlace.derAll_of_one`, `GlobalTheory.ArchRec.DerFock.exists_dRho_ptAt`, `GlobalTheory.ArchRec.Gen.quadGen_oneP`, `GlobalTheory.ArchRec.Gen.quadGen_of_supp`, `GlobalTheory.Mem.Lift.GenZero.exists_generator`, `GlobalTheory.Mem.LiftCmp.weil_eq_smul_osc`, `GlobalTheory.ThetaL2InnerProduct.weaklyContinuous_unitaryAction_of_realUnitaryHom`, `GlobalTheory.ThetaL2InnerProduct.exists_l2_unitary_theta_of_fundamentalDomain`, `GlobalTheory.CoverExp.closure_expt_eq_top_and_cartan`, `GlobalTheory.CoverExp.exists_exp_mul_exp`, `GlobalTheory.FockAlg.analyticOnNhd_orbit_pol`, `GlobalTheory.LieScalar.lieFockAll` (top level).
- STATEMENT-READ: `GlobalTheory.T.fockCoefficient_realPlace_two_vacua`, `GlobalTheory.T.fockVectors_at_one_realPlace_over_vacuum`, `GlobalTheory.OnePlaceFock.laws`, `GlobalTheory.VacuumFockLaws.fock_of_ccr`, `GlobalTheory.ThetaSquare.derSkew`, `GlobalTheory.ThetaSquare.derComm`, `GlobalTheory.IndefiniteRowSideFullHecke.HermitianSymplecticScalars.commScalar` (definition), `GlobalTheory.T.weilGenerator_quadratic_oneParameter_at_place`, `GlobalTheory.ArchRec.QuadGen`, `GlobalTheory.ArchRec.DerAll`, `GlobalTheory.ArchRec.LieAt`, `GlobalTheory.T.exists_fockPolynomial_operator_heisenberg_derivative`, `GlobalTheory.T.hasDerivAt_oscillatorAction_unitaryPath_quadratic`, `GlobalTheory.RealWeil.IsOsc`, `GlobalTheory.RealWeil.IsHeis`, `GlobalTheory.T.weakWeilRep_eq_unit_smul_oscillator_real_points`, `GlobalTheory.T.schur_lemma_thetaFunctions_from_matrixCoefficients` (as called), `GlobalTheory.Mem.LiftGen.hasDerivAt_om`, `GlobalTheory.Size.ipO_om`, `GlobalTheory.Size.ipO_self_eq_zero_iff` (as called), `GlobalTheory.OrbitAnalytic.analyticAt_of_bound`, `GlobalTheory.OrbitAnalytic.bound_of_analyticAt`, `GlobalTheory.OrbitAnalytic.taylor_bound` (as called), `GlobalTheory.ArchRec.SideAt.side_at`, `GlobalTheory.ArchRec.L2UnitaryRepresentationData`, `GlobalTheory.ArchRec.Side`, `GlobalTheory.ArchRec.Fischer`, `GlobalTheory.ArchRec.Coef`, `GlobalTheory.Chain.RealIt.IsPolyIso`, `GlobalTheory.Chain.RealIt.locS`, `GlobalTheory.ArchRec.SignedRename.exists_isPolyIso_graded_isometry`, `GlobalTheory.nonempty_fockData_pair`, `GlobalTheory.T.exists_oscillatorRepresentation_unitaryCover`, `Formalism.BasicNotions.TH.GrpData`, `Formalism.BasicNotions.TH.FockData`, `Formalism.BasicNotions.TH.fockAct1`, `Formalism.REAL.compact_exponential_surjective`, `Formalism.IndefR.Datum.{dRho, annih, crea, aPlus, fockScale, IsFockVacAt, unitMap}`, `Formalism.L2.Theta.{atTau, lieAt, oneP, IsStdChar}`, `GlobalTheory.IndefiniteRowSideFullHecke.RestrictedTensorSplitting.fockIp`.

### Statements changed or added (for the auditor)
- res:P6.S6.R42a.L15 added. First root `GlobalTheory.T.fockVectors_at_one_realPlace_over_vacuum` (IsFrameOf for both spaces = frame pair; IsFockVacAt for cplxO car car' = x in V_tau; ptAt with bases fr^{-1}, fr'^{-1} = pt_tau). Correctly proved stronger form: (b) holds for every x in V_tau with N = ||x||_X^2 (this is `GlobalTheory.OnePlaceFock.laws`), for every Haar measure and fundamental domain; (c) adds ||x||_X > 0 (`ipO_self_eq_zero_iff`). Said in the proof.
- res:P6.S6.R42a.L16 added. Root `GlobalTheory.T.weilGenerator_quadratic_oneParameter_at_place`: QuadGen unfolded (exists k, c, z, z', lam; for every theta function F, DerAll with F' = sum c_i dRho(z_i)(dRho(z'_i) F) + lam F: pointwise derivative at every translate (g,h) gamma(t), and the derivative of ipTh(om(gamma t) F, E) for every Haar measure, fundamental domain of ratL, theta function E). gamma(t) = (oneP theta S tau X t, 1) = (exp(tX)^(tau), 1), X in lieAt S tau = u(Y)_tau; both factors stated.
- res:P6.S6.R42a.L17 added. Root `GlobalTheory.T.exists_fockPolynomial_operator_heisenberg_derivative` (frame pair; for all z exists L, for all vacua x and P: dRho z (pt x P) = pt x (L P)). Correctly proved stronger form: L has the first-order form sum (lambda d/dX + lambda' X) with coefficients depending only on z, tau, xi_0 and the frame pair (read off the proof `exists_dRho_ptAt`: (1/2)(sum c_k pderiv_k + fockScale sum alpha_k X_k)). Said in the proof.
- res:P6.S6.R42a.L18 added. Root `GlobalTheory.ArchRec.FockCoef.family_eq_zero` (group = cover T.G of U(p,q), expt one-parameter subgroups, hgen = closure of expt(upq) is everything; hder, hb, h1). Correctly proved stronger form: any group generated by the images of a family of homomorphisms R -> G (the proof uses only expt_add, expt_zero, hgen). Said in the proof.
- res:P6.S6.R42a.L11: printed statement NOT changed (only its proof: Step 1 written, and the definition of V in the first sentence of the proof now refers to V_tau of the new setting paragraph).

### Other changes
- New paragraph "Fock vectors at one real place" before L15 (frame pairs, V_tau, sc_tau, E_ll', pt_tau, Fischer product, <,>_X for every Haar measure and fundamental domain). Consistent with (N11), P6.S3.R01 (4), (8), (9) and the notation of P6.S3.R03.
- Header comment of the file updated (L1-L18).
- Build: `build_section.py ... --name P6_S6_f_close`: OK, 33 pages (27 before), 0 undefined control sequences, 0 multiply defined labels, 145 undefined references (other files and Appendix A; every \cref target is in the file or in label_index.tsv, checked by scratch checkrefs.py), 2 overfull boxes > 10pt (pre-existing lines of the Notation).

## DELEGATED TO THE FORMALIZATION (new pointers of the second closing pass)
- `GlobalTheory.ThetaSquare.derSkew` STATEMENT-READ; skew-adjointness of the archimedean Heisenberg derivatives and stability of theta functions (derivative of a unitary one-parameter group under the integral).
- `GlobalTheory.ThetaSquare.derComm` STATEMENT-READ; infinitesimal Heisenberg commutation relation (scalar -4 pi i <z,w>_tau, from the definition of rho and (C2)).
- `GlobalTheory.OnePlaceFock.trace_inv_gram_single_conj_eq_ite_sign` STATEMENT-READ (used in laws_lemma_7, read); trace computation with the frame relations.
- `GlobalTheory.VacuumFockLaws.fock_of_ccr` STATEMENT-READ; standard Fock-space computation from the CCR (argument printed).
- `GlobalTheory.Size.ipO_self_eq_zero_iff` STATEMENT-READ (as called); positivity of the norm of a non-zero continuous periodic function (argument printed).
- `GlobalTheory.OnePlaceFock.laws` STATEMENT-READ, proof read; the full form of L15 (b).
- `GlobalTheory.Mem.Lift.GenZero.exists_generator` PROOF-READ; the three-step derivation of the derived Weil action (steps printed in L16).
- `GlobalTheory.T.hasDerivAt_oscillatorAction_unitaryPath_quadratic` STATEMENT-READ; construction of the oscillator operators with quadratic generators (classical, A.5.13; proved in the formalization).
- `GlobalTheory.T.weakWeilRep_eq_unit_smul_oscillator_real_points` STATEMENT-READ, proof `GlobalTheory.Mem.LiftCmp.weil_eq_smul_osc` PROOF-READ; Stone-von Neumann uniqueness via Schur's lemma on theta functions (classical; proved in the formalization).
- `GlobalTheory.Mem.LiftGen.hasDerivAt_om` STATEMENT-READ; applying omega(g,h) to the derivative.
- `GlobalTheory.ArchRec.Gen.quadGen_of_supp`, `GlobalTheory.ArchRec.Gen.quadGen_oneP` PROOF-READ; the generator of a one-parameter subgroup supported at tau involves only the tau-derivatives.
- `GlobalTheory.ArchRec.DerFock.exists_dRho_ptAt` PROOF-READ, `GlobalTheory.ArchRec.DerFock.annih_aPlus` STATEMENT-READ; the annihilation operator acts as a derivation on Fock vectors over a vacuum (argument printed).
- `GlobalTheory.OrbitAnalytic.taylor_bound`, `GlobalTheory.OrbitAnalytic.analyticAt_of_bound` STATEMENT-READ; Taylor remainder estimate and real-analyticity from factorial bounds on all derivatives.
- `GlobalTheory.ArchRec.FockCoef.chain_eq_zero` PROOF-READ; identity theorem on R (argument printed).
- `GlobalTheory.Size.ipO_om` STATEMENT-READ; polarised unitarity of Weil operators on theta functions.
- `GlobalTheory.CoverExp.exists_exp_mul_exp` PROOF-READ (top level; calls `Formalism.REAL.genExp_of`, `Formalism.REAL.compact_exponential_surjective`, proved); every element of U(p,q) is exp(Z1) exp(Z2) (polar decomposition and surjectivity of exp on U(p) x U(q); classical, proved in the formalization).
- `GlobalTheory.VacCoefAtPlace.coef_vac`, `GlobalTheory.ArchRec.FockCoef.coef_of_side` PROOF-READ; cited in the final parenthesis of Step 1 as the formal route (not as a delegation of a step of the printed proof).

## EDITORIAL, 2 DEC 2026

Job ED6_c.

Appendix A citation: res:A.5.16 (c) cited in step (3) of the proof of res:P6.S6.R42a.L13 (adelic Iwasawa decomposition of U(Y + -Y) for the self-dual lattice L_0 and the majorant frame a), replacing "classical". Hypotheses checked: E/F unramified at every finite place (CM datum of res:P4.S4.R00a, unramified CM), L_0 the unimodular lattice of Y, a a majorant frame; Lean GlobalTheory.T.adelicIwasawa_doubledGroup_selfDualLattice (IsSelfDualC, IsMaj).

Requests:
- From P6_S4_a (pass 2): a sentence added at the end of the proof of res:P6.S6.R42a.L3: the proofs of L2 and L3 use of the stage only that K_s is open, contained in the lattice stabilisers, the transformation law of (N3) and the Schur property; so they hold for the even stages of res:P6.S4.R02.L10 (whose Lean GlobalTheory.T.evenThetaChainStage_levelMeasure_peterssonCoefficient is cited there).
- From P6_S4_a (pass 1): the ledger rem:P6.S6.R42a.L1.ledger no longer exists; res:P6.S6.R42a.L1 is proved through res:P6.S6.R42a.L9 (Lean SuppLevO.finE_mem_lev) and L10: obsolete.
- From P6_S3 (pass 2): the file cites neither res:P6.S3.R04.ledger nor res:P6.S3.R05.ledger: already satisfied.
- From P6_S6_e (pass 2), res:P6.S6.R43a (C): not changed. Lean Formalism.L2.SG.HidaSetting.HidaSetting carries only the ring isomorphism iota_E, a basis, J_eq, L_eq (read with `rhq src`); the identity X.B.I = instOf D is a separate hypothesis of GlobalTheory.LevNorm.setting_normaliser, and res:P6.S6.R42.L20 states it as its own hypothesis. (C) is correct as printed.
No numbered statement changed. Build P6_S6_f_ed2: 0 undefined control sequences, 0 multiply defined labels.
