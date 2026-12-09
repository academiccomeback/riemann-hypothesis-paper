# Statement audit FA9_03 (2 Dec 2026)

Scope: the 59 results listed in the brief, in P9_S3_a, P9_S3_b, P9_S4_a, P9_S4_b, P9_S5, P9_S6_a, as they stood on 2 Dec 2026.
Method: for each result, the first Lean root on its `\Lean` line was read with `rhq.py sig/src`, and the structures and predicates in it were unfolded (further roots were read where a clause of the printed statement comes from them). Every first Lean name on every audited `\Lean` line exists in the index.

Verdicts: EXACT 42, DEVIATION 5, WRONG 4, NOT CHECKED 8. Statements corrected: 8 (plus one reordered `\Lean` line). Ledger remarks added: 1 (P9.S4.R09.L4).

Files changed: P9_S3_a.tex, P9_S3_b.tex, P9_S4_a.tex, P9_S4_b.tex. All four recompile (`build_section.py --name <key>_audit`) with 0 undefined control sequences and 0 multiply defined labels.

## Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| P9.S3.R01 | GlobalTheory.IsArithVar | EXACT | (a) matches IsArithVar field by field; HermLB, Weight.IsConj, IsCInf, AlgChart, IsArithHeight, IsSelfInter, IsNef, NefFib, smallSec, arVol, IsArFun, IsGeoFun, gdeg/chInt all agree | none |
| P9.S3.R02 | GlobalTheory.CompanionTheory.MPDict.height_eq_direct | EXACT | (a): hypothesis ResKStatement = R14(i); IsHermRep formula matches; Geo.IsArithVar includes horizontality. (b): the seven clauses ArExists…ArMetric and HeightProjection match | none |
| P9.S3.R02.rem | (remark) | EXACT | consistent with Weight.nsq (norm² = abs² · exp(−φ)) and the exp(φ/2) in IsHermRep | none |
| P9.S3.R03 | GlobalTheory.HSNef.ampleHS_of_principalisation | EXACT | AmpleHS (Pair, H, nu, Bl, lc) unfolded; Lean's log ncard (0 on infinite sets) is harmless because the balls are finite (T.finite_smallSec_hermitian_line_bundle_arith_variety) | none |
| P9.S3.R04 | GlobalTheory.SemiPullAll.semiPull_of_principalisation | EXACT | (a) SemiPull; (b) ArithHilbertSamuel gives finiteness only for m eventually, and the paper says for every m, a stronger form proved by T.finite_smallSec_hermitian_line_bundle_arith_variety; (c) VolNef; (d) VolGe | none |
| P9.S3.R05 | GlobalTheory.ChowHt.formHeight | EXACT | formHeight, ht, Lat, frameNorm, HtMul, HtLow, cst agree; (c) is stated for any homogeneous ideal I, whereas HeightTie has T.imageIdeal; this stronger form is proved in the printed proof (uniqueness of Chow forms plus (a)) | none |
| P9.S3.R06 | GlobalTheory.T.lattice_degree_ge_height_polynomialVectors_det | EXACT | HermFam, IsFull, cnrm, deg (junk 0 without a frame; IsFull gives one) agree; (b) = HSShortDiv.pow_dvd_of_specialisations | none |
| P9.S3.R07.L1 | GlobalTheory.T.finrank_deepestFiltrationStep_eq_rational | EXACT | Sys, Sys.Hyp, Sys.Flat and deepRank unfolded; the system hypotheses (H1)–(H6) and the flat structure match | none |
| P9.S3.R07.L2 | GlobalTheory.T.hermitianMultiplicationFlat_columns_eval | EXACT | Col, coordP, IsCo, Shape agree; (b) = symbols_of_evaluated_columns_hermitianMultSystem | none |
| P9.S3.R07.L3 | GlobalTheory.T.alternatingMap_det_filtration_with_symbols | DEVIATION | (b): the Lean root linearIndependent_of_filtration_symbol_det_ne_zero needs neither z, nor the finiteness of U_r, nor dim U_r ≤ \|J\|; the printed (b) inherited these from the shared hypothesis block (weaker, true). The application of (b) in the proof of R07.L4 constructs no z | (b) now says that it uses none of these hypotheses |
| P9.S3.R07.L4 | GlobalTheory.T.exists_short_columns_det_ne_zero_hilbertSamuel | EXACT | ShortCols, Shape, the count of columns with j = D, and det ≠ 0 match | none |
| P9.S3.R07 | GlobalTheory.T.exists_short_columns_det_ne_zero_hilbertSamuel | EXACT | (a) as in L4; (b) = det_rational_sections_eq_pow_product_linearForms; expo agrees with L3(d) | none |
| P9.S3.R08 | GlobalTheory.T.slopeLowerBound_topLattice_offHypersurface | EXACT | SlopeBound, Hyp, FlatAt, ClaimS (ρ = 1 − (1 − ρ)), cst all agree; d > 0 is stated | none |
| P9.S3.R10.L1 | GlobalTheory.BertiniTop.bertini | EXACT | Tuple, IsGeometric, IsAlgebraicData, IsVariety, Birational, del, SimpleAt, IsGoodSection, InjOnPts agree; the frame w of the Lean HermSys does not enter the conclusion; (i) positivity follows from the irreducibility of the Chow form | none |
| P9.S3.R10.L2 | GlobalTheory.HSCore.exists_split | DEVIATION | (ii) (T.exists_coordinates_specialisedForm_prod_linearForms) needs G : Geo F, which contains `conj : toTuple.ConjInvariant` (conjugation compatibility of the frame A of L) and `geom.alg.spans` (the columns of w span); the paper assumed only det A_σ ≠ 0 | the frame of L is now conjugation-compatible, with spanning columns |
| P9.S3.R10.L3 | GlobalTheory.HSShort.flatAt_of_simpleAt | EXACT | GeoHyp, Data and FlatAt agree (finite extensions = number fields E ⊇ F) | none |
| P9.S3.R10.L4 | GlobalTheory.T.hilbertSamuelLatticeSystem_hyp | EXACT | (a) GeoHyp → Hyp; (b) claimS_to_hsClaimS with hsZ, hsR, hsG, hsLogRho, HSClaimS; the paper adds the positivity of Λ_0, Λ_D, Λ_T and of d, as convention C.1.6 requires (Lean takes log of arbitrary reals) | none |
| P9.S3.R10 | GlobalTheory.HSShort.geoBound_of_quoted' | DEVIATION | GeoBound/HSClaimS divide by d = latRank(M_T) (x/0 = 0 in Lean); the printed statement defined z = 1 − C(T−1,D)δ/d without saying d ≠ 0 (d > 0 holds and is proved, via R08) | "Then d … is positive, and, setting …" |
| P9.S4.R01 | ReciprocityTheory.ChartRestriction.G.Out.AdmBase | NOT CHECKED | AdmBase, Mum.Base, CDvr (UU.CDVR), DegPre, DegData, PsiIn, PolAV, Unif, the UnifPre field list, Host, Datum and PelOK were read, with no discrepancy found; the inner structures GtCoord, ExpBij, TraceFormTwistIso, TateIsoQ and LieMult were not unfolded | none |
| P9.S4.R03 | GlobalTheory.T.exists_mumfordUniformisation_unitaryTypeTrait | EXACT | CDVR includes char 0; "local" for ρ is automatic (finite injective map of local rings); HypS (w * wd = 1 in the group of endomorphisms; cubeLB) matches the symmetry-split condition | none |
| P9.S4.R03.rem | (remark) | EXACT | all three cited Lean names exist and say what the remark says | none |
| P9.S4.R04 | GlobalTheory.Mum.exists_labCover_of_pelOK | DEVIATION | LabCover.trait gives an arbitrary polarised abelian variety A' over Frac(W'); the paper wrote "a Mumford uniformisation of (A_W, G_{W'})" with A_W never defined. (b) hasFin_of_labCover and (c) has_of_hasFin match (FinExt includes AdmBase R') | the trait bullet now introduces "a polarised abelian variety A_{W'} over Spec Frac(W')" |
| P9.S4.R06.L1 | GlobalTheory.T.exists_unitaryPELType_factor_degData | EXACT | PelOK (p = q ≥ 1), Factor (inc, pr, xi, xp, idem, inj/onto, w, tau) and Factor.Alg (b > 0, symmetry, left inverse) agree | none |
| P9.S4.R06.L2 | GlobalTheory.T.exists_ringAction_extension_to_uniformised_semiAbelian | WRONG | the Lean root assumes IsSemiAbelian G; the paper only had "U a Mumford uniformisation of (A,G)" (G is only a smooth separated group scheme in R01(4)); the printed proof uses semi-abelianness (Faltings–Chai extension) | hypothesis "G → Spec R a semi-abelian scheme" added |
| P9.S4.R06.L3 | GlobalTheory.Mum.IdemImage.isSemiAbelian_image | WRONG | the first root and idempotentFactor_uniformised_of_degData_factor both assume G' semi-abelian; the paper dropped it, and (i) is false for a non-semi-abelian G' (e = id) | "with G' → Spec R a semi-abelian scheme" added |
| P9.S4.R06 | GlobalTheory.T.hasSemiAbelianUniformisation_complete_normal_base | EXACT | Base R → ∀ D, Has D | none |
| P9.S4.R11.L4 | GlobalTheory.T.unitary_integral_compactifications_exist | WRONG | UMinSt/UCompact.thetaInt quantifies over `[ArithBase o' Ω]`, which requires o' to be a Dedekind domain; the paper's arithmetic base was any finitely generated Z-subalgebra (so (iii) claimed more than Lean); the letter N was used both for the exponent in (i) and for the theta level in (iii). The invertibility of 3 is stronger than UCompact asks and is proved by the construction | (iii): "which is a Dedekind domain" added; the theta level is renamed r·N_S |
| P9.S4.R11.L5 | GlobalTheory.T.unitaryCompactification_exists_boundary_ideal | EXACT | UIdealSt, UValOn (IsPolFan, no self-intersection hypothesis needed; ∀ uniformiser, ∀ PELUnif, ∀ β) agree | none |
| P9.S4.R11.L6 | GlobalTheory.T.exists_unitary_fourier_system_traits_family | NOT CHECKED | the first root takes ξ into Z (the paper's ξ into S composed with π satisfies it), φ arbitrary, "∀ j₀ ∃ j ≥ j₀" as printed; the conclusions (i)–(iii) and ev_1 come from four further roots, and IsCov, HasTraitsOn and IsMember were not unfolded | none |
| P9.S4.R11.L7 | GlobalTheory.T.exists_degenerating_monomialFamily_algClosed_residue | EXACT | (i) matches; (ii): the single (C₁, ξ, θ) with Through, Canon, IsTautB and ξ∘Spec θ = ξ_V is established in the proof of UCanon.exists_taut_through; (iii) = canonicalFamily_isPointRigid_tautologicalChart, IsTaut unfolded (IsRigid, PointRigid, trdeg + m + e = dim) | none |
| P9.S4.R11.L2 | GlobalTheory.UCanon.uPre_of_boundary_pointRigid | EXACT | UPre and IsTaut unfolded: étale completion, boundary ideal, a_i = d·φ(M'δ_i), basis ε, units, τ₀, point rigidity, trdeg; Datum.dim = ½[E:Q]pq | none |
| P9.S4.R11.L8 | GlobalTheory.T.semiAbelian_descent_from_complete_regular_charts | EXACT | Desc.Chart unfolded (regular, complete, char 0, étale completion, formally unramified, semi-abelian, generic iso) | none |
| P9.S4.R11.L9 | GlobalTheory.T.exists_semiAbelian_descent_of_toricCharts_corrected_sep | EXACT | with exists_triple_on_descended_group; take 𝒢 := t.G; SABMap is cartesian, so "extending t_F" holds; abelian locus = range j | none |
| P9.S4.R11.L3 | GlobalTheory.UChartSmooth.smooth_and_snc | NOT CHECKED | (i), (ii) match the first root (relative dimension Dw.dim = d_H); (iii) exists_model_of_charts and (iv) ampleness were not unfolded | none |
| P9.S4.R12.L1 | GlobalTheory.LogDerProj.main | EXACT | finite projective, fibre rank = dim at every maximal ideal | none |
| P9.S4.R12.L7 | GlobalTheory.T.exists_torusInvariant_heatOperator_commuting_periods | EXACT | the Lean root is for any commutative O with involution and any monomial forms; the paper uses O_E and balanced forms (a special case) | none |
| P9.S4.R12.L8 | GlobalTheory.T.kodairaSpencer_of_commuting_heat_operators_raynaud | EXACT | the Lean root is for a general complete Noetherian local Q-domain; the paper restricts to chart rings and adds D(X_i) ∈ X_iR (harmless) | none |
| P9.S4.R12.L9 | GlobalTheory.T.degeneration_constant_of_logKodairaSpencer_mem (before) | DEVIATION | the printed statement is the local chart statement T.isConstAlong_of_kodairaSpencer_zero_chart (then the third root; true), not the global statement of the first root | `\Lean` line reordered so that T.isConstAlong_of_kodairaSpencer_zero_chart and KSConst.isConstAlong_of_ks_zero come first; statement unchanged |
| P9.S4.R12.L2 | GlobalTheory.LogKSLin.isKS_linear | EXACT | (i) and (ii) are claimed without the smooth/SNC/rigid-chart hypotheses that KSUniq.isKS_unique_model and LogKSBal.ksClass_mem_balanced carry; their Lean proofs do not use those hypotheses (introduced as `_`), so this is a correctly proved stronger form. (iii) = KReg.exists_isKS_regular, (iv) = logKS_inj_mod_maximal, hypotheses match | none |
| P9.S4.R09.L4 | GlobalTheory.T.exists_fourierTermSystem_regular_traits_given_chart | WRONG | Lean: ∀ j₀ ∃ j ≥ j₀ (some arbitrarily large level). Paper: "for sufficiently large j" (every large j), the wrong order of quantifiers; the printed proof does not handle j₀ | "for every j_0 ≥ 1, there exist an integer j ≥ j_0, …"; Ledger remark added after the proof |
| P9.S4.R09.L1 | GlobalTheory.T.chartSeparation_data_defined_over_centre_field | EXACT | SepSt and SepAt unfolded; (a)–(c) match; the paper adds that V is a complete normal local base (a special case) | none |
| P9.S4.R09.L5 | GlobalTheory.T.exists_tautological_chart_at_siegel_blowup_point | NOT CHECKED | the whole content sits in Taut and C.IsFam (and MinAt5, BlowAt), which were not unfolded | none |
| P9.S4.R09.L2 | GlobalTheory.SiegJoin.siegelToroidalPolCharts | EXACT | SiegelToroidalPolCharts and HasPolChart unfolded and matched | none |
| P9.S4.R09.L3 | GlobalTheory.PolDeg.refine_monomial_of_polarised | EXACT | IsCN = complete Noetherian integrally closed char 0; (ii) = AmpleTwistLarger.isAmpleLB_tens_lbPow_of_le | none |
| P9.S4.R09 | GlobalTheory.siegelToroidalIntegral_holds | EXACT | SiegelToroidalIntegral and HasChart unfolded; the "moreover, without self-intersections" clause holds by the construction in the proof (siegelToroidalPolCharts needs NoSelfInt) | none |
| P9.S5.R01.L1 | GlobalTheory.CompanionTheory.Ar.Top.degFl | EXACT | degFl, permExp, linRoot, pk, pkLow, pLie, Sh, Tot, gap, ent, Dominant, RegDominant, CompactGapsGE, InSmall, WeightHyp, bigB0, spread, bigLam, IsDecomp, deltaTerm, restTerm, restSum, muSmall, fibClass, testPoly, testDeg, dimX agree; the tsum convention is stated explicitly; (e) PFl, xLine, degFlPoly agree at top level | none |
| P9.S5.R02.L1 | RootFieldNumerics.coinv_above_top | EXACT | CoinvAboveTopGeneral (degree d − m with truncated subtraction; the case d < ℓ never occurs for non-empty Ψ, since d > d_Fl ≥ N − 1) | none |
| P9.S5.R02.L4 | GlobalTheory.CompanionTheory.Ar.Top.TestRest.finite_bound | EXACT | N = j + k with j, k ≥ 1, 4\|Ψ\|N² ≤ B₀, IsDecomp; the convergence clause is trivial (geometric series with bounded terms) | none |
| P9.S5.R03 | GlobalTheory.CompanionTheory.Ar.Link.antisymPerturbation_holds | EXACT | AntisymPerturbation.Statement, antisymSpace, antisymInv, antisymWeyl, IsBlockSimpleSwap, antisymDelta; C ≥ 0 can be arranged (K_τ ≠ ∅ forces η ≥ 0); (b) = T.antisymmetric_perturbation_bound, signs match | none |
| P9.S5.R04 | GlobalTheory.T.flag_height_test_bound | EXACT | HhTestBound (real division by 2), hhFl, hFlMono; (i)–(iii) = I9 (PB.FlagHeight proved by flagHeight_holds), (iv) label invariance | none |
| P9.S6.R01.D1 | ReciprocityTheory.ChartRestriction.G.Geo.Tor.Host | EXACT | Host, Datum, Level, Coeff, Moduli, Model, IsGlobal, SplitComps unfolded and matched; Datum.dim = finrank/2·p·q | none |
| P9.S6.R01.D2 | ReciprocityTheory.AnForm.M.FinHolAtlas | NOT CHECKED | (c) matched (stepPot, InFlagDomain, IsPeriodChart, IsFlagImmersionAt with BlockTriangular id = upper triangular); (a) AnSys/IsSingWeight/IsRegFamily and (b) Realis were not unfolded | none |
| P9.S6.R01.D3 | GlobalTheory.CompanionTheory.Ar.IsCptGen | NOT CHECKED | HodgeCpt, LieModel lattices, Flag, rootLat, RootLines and IsHodgeLine were not unfolded | none |
| P9.S6.R01 | GlobalTheory.CompanionTheory.Ar.Top.RootModel | NOT CHECKED | RootModel, RootTower, FixedData, RootOrigin, TowerOrigin, GoodOrigin and GoodOrigin.Extra were not unfolded (the Extra clauses match the conclusion of exists_good_root_tower) | none |
| P9.S6.R04.L1 | GlobalTheory.T.generic_points_finite_nonempty | EXACT | (i) with isCptGen_residue_field_generic; (ii) exists_reference_geometry_same_generic (hypothesis ResKStatement = R14(i)) | none |
| P9.S6.R04.L2 | GlobalTheory.T.exists_holomorphic_section_of_analytic | NOT CHECKED | inv ∘ π = id matches; the remaining clauses sit inside G.An and the AnalyticReference roots, which were not unfolded | none |
| P9.S6.R04.L3 | GlobalTheory.T.uniformised_degree_polynomial_antisymmetric | EXACT | (i) matches (κ > 0, toWt, antisymDelta); (ii) exists_effective_weight_section holds for every strictly decreasing ν, and the paper takes ν = −i (a special case); (iii) is a consequence | none |
| P9.S6.R04.L4 | GlobalTheory.CompanionTheory.Ar.TopTower.level_data | EXACT | OmVB, R(p) = 4, J = ⊤, smooth generic fibre over Q; S a finite set of primes containing the primes dividing disc E | none |
| P9.S6.R04 | GlobalTheory.T.exists_good_root_tower | EXACT | hypotheses Given, WeilSt, FlatLineGenerator(Component), global model, split components, p, q ≥ 1; conclusion: the immersion condition and R(p) = 4 | none |

## Details for DEVIATION and WRONG

### P9.S3.R07.L3 (DEVIATION)
Lean `GlobalTheory.T.linearIndependent_of_filtration_symbol_det_ne_zero`: hypotheses are only the filtration and its symbol maps with ker sym_a = U_{a+1}, ix, J, `hv : ∀ q, v (ix q) ∈ U q.1`, `∀ k ∈ J, k ∉ range ix ∧ v k ∈ U r`, block determinants ≠ 0, and `LinearIndependent E (v|J)`. It has no `z`, no `[FiniteDimensional E (U r)]`, no `finrank ≤ J.card` (these occur only in part (a), `alternatingMap_det_filtration_with_symbols`). The proof of R07.L4 applies (b) without constructing z. The printed proof of (b) did not use these hypotheses, so it stands.

### P9.S3.R10.L2 (DEVIATION)
Lean `T.exists_coordinates_specialisedForm_prod_linearForms : ∀ F (G : Geo F) E … Split G.toTuple E s → SimpleAt … → ∃ Co c, …`. Here `HilbertSamuel.Geo` has fields `geom : toTuple.IsGeometric` (which includes `alg.spans : span (range w.col) = ⊤`), `herm : ∀ σ, (A σ).det ≠ 0`, and `conj : toTuple.ConjInvariant := ConjCompat T.A`. The printed statement gave L's frame only `det A_σ ≠ 0`. The norm formula involves A (through archSize = ‖A^⊤σ(y_q)‖), so the conjugation hypothesis is not removable by a choice. Correction: the frame of L is now conjugation-compatible, with spanning columns (as R10 already supplies). The fields L_A, e and K of Geo can always be supplied (L_A := L_2 ⊗ L^D, e := 1, K canonical), so they were not added. Adding hypotheses leaves the proof valid.

### P9.S3.R10 (DEVIATION)
`GeoBound … → HSClaimS 26 X.T X.D X.n 1 Λ β Λ_D Λ_T (log Λ₀) X.del h X.d (X.degM X.T)`, with `hsZ T D δ d = 1 − hsR T D * δ / d` and the final term `deg / d`, uses Lean real division (x/0 = 0). The printed statement defined z with /d without asserting d ≠ 0. d > 0 is true and proved (the proof obtains it from R08: `0 < Module.finrank F (S.V S.T)`). Correction: the statement now asserts that d is positive.

### P9.S4.R04 (DEVIATION)
`Mum.LabCover.trait : … ∃ W' io G' β D' (A' : PolAV (Sp (FractionRing W'))) (U' : Unif (maximalIdeal W') D' A' G') hD, …`. A' is an arbitrary polarised abelian variety over Frac(W'). The printed bullet used "A_W", which is not defined anywhere. Correction: "a polarised abelian variety A_{W'} over Spec Frac(W'), and a Mumford uniformisation of (A_{W'}, G_{W'}) by D_W".

### P9.S4.R06.L2 (WRONG)
Lean `T.exists_ringAction_extension_to_uniformised_semiAbelian : ∀ R …, Base R → ∀ D A G …, IsSemiAbelian G → ∀ U : Unif …, ∀ O … (o : D.toPre.OAct O), ∃ oA oG, U.toUnifPre.OLinear O o oA oG`. The paper dropped `IsSemiAbelian G`; in R01(4), G is only a smooth separated commutative group scheme. The printed proof uses semi-abelianness (Faltings–Chai Ch. I, Prop. 2.7), so the printed statement was not proved. Correction: "let G → Spec R be a semi-abelian scheme". All uses (L3 and the proof of R06) apply it to semi-abelian G', which R04(c) supplies.

### P9.S4.R06.L3 (WRONG)
Lean `Mum.IdemImage.isSemiAbelian_image : ∀ S G' …, IsSemiAbelian G' → ∀ e, IsMonHom e → e ≫ e = e → ∃ G inc pr, IsSemiAbelian G ∧ …` and `T.idempotentFactor_uniformised_of_degData_factor : … IsSemiAbelian G' → ∀ U' oA oG, OLinear … → ∀ G, IsSemiAbelian G → …`. Both assume G' semi-abelian. Without it, (i) fails (take e = id on a non-semi-abelian G'). Correction: "with G' → Spec R a semi-abelian scheme". The printed proof of (i) uses the fibrewise torus-extension structure of G', so it is now consistent.

### P9.S4.R11.L4 (WRONG)
`UPoinc.UMinSt → Nonempty (UCompact Xo c)`, with `UCompact.thetaInt : ∀ (o' Ω) … [ArithBase o' Ω] (S : ThetaSys o' Ω) …`, where `class ArithBase : ded : IsDedekindDomain o; ft : Algebra.FiniteType ℤ o; char : CharZero Ω; inj`. The printed (iii) quantified over every finitely generated Z-subalgebra R_0 of a characteristic-0 field, which is more than Lean proves. Also, `ThetaSys` has its own field N (2 ≤ N, level r·N), and the printed statement called it N, the same letter as the exponent N of (i): one letter with two meanings in one statement. Correction: "… which is a Dedekind domain", and the theta level is renamed r·N_S. The invertibility of 3 (not in UCompact) is a stronger claim that the construction 𝔬 = 𝒪_F[(3M'd·disc E)^{-1}] (UMinTop.exists_baseRing_away) supports.

### P9.S4.R12.L9 (DEVIATION: a neighbouring statement)
The printed statement is word for word the local chart theorem `T.isConstAlong_of_kodairaSpencer_zero_chart` (k of characteristic 0; gam monomial and linearly independent; abelian locus = {∏X_i ≠ 0}; tangent frame; D(X_i) = q_i X_i; KS on the chart with Θ ∈ 𝔪; conclusion ∃ c ∈ Q^× with IsConstAlong (c·q_i(0))). The former first root `T.degeneration_constant_of_logKodairaSpencer_mem` is the global version (Y, U, D a log derivation on U with KS on U, every chart lifting it). The statement is true and proved in Lean. Correction: the `\Lean` line was reordered so that the root stated comes first; all names are kept.

### P9.S4.R09.L4 (WRONG: order of quantifiers)
Lean `T.exists_fourierTermSystem_regular_traits_given_chart : … ∀ l, l.Prime → l ∣ n → ∀ j₀ : ℕ, ∃ (j : ℕ) X₁ z₁ Φ y ρ e h, j₀ ≤ j ∧ HasTraitsR … ∧ IsChartMember …`. This gives systems at arbitrarily large levels, not at every sufficiently large level. Correction: "for any odd prime ℓ ∣ n_0 and every j_0 ≥ 1, there exist an integer j ≥ j_0, …". The corrected statement is provable by applying the root with max(j_0, j_1, j_2, 1). The printed proof does not mention j_0, so a Ledger remark was added after it. Use in R09.L1 is unaffected.

## Not checked (what remains)
- P9.S4.R01: the inner structures GtCoord, ExpBij (Fourier–Jacobi bijection), TraceFormTwistIso, TateIsoQ, LieMult.
- P9.S4.R11.L6: IsCov, HasTraitsOn, IsMember, and the four roots behind clauses (i)–(iii) and ev_1.
- P9.S4.R11.L3: clauses (iii) (UChart.exists_model_of_charts) and (iv).
- P9.S4.R09.L5: Taut, Taut.IsFam, MinAt5, BlowAt.
- P9.S6.R01.D2: AnSys, IsSingWeight, IsRegFamily(C2), Realis.
- P9.S6.R01.D3: HodgeCpt, LieModel lattices (eigLat, htOm, htDual, htW), OmVB, Flag, rootLat, RootLines, IsHodgeLine.
- P9.S6.R01: RootModel, RootTower, FixedData, RootOrigin, TowerOrigin, GoodOrigin.
- P9.S6.R04.L2: G.An and the AnalyticReference roots behind (i)–(iii) beyond inv ∘ π = id.

## Remark for the editors (outside the audited statements)
P9.S5.R04 (v) rests on P9.S5.R04.L1 (b), whose Lean form `GrassmannianHeightZTwo.Statement` is proved (`GrassmannianHeightZTwo.proof`) from `SuccessiveMinimaUpperBound` (Minkowski's second theorem), a statement carried as a hypothesis throughout the archive. R04.L1 was not in this batch. Its hypothesis line should be checked to say that Minkowski's theorem is assumed or cited.
