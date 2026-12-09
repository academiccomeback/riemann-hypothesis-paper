# Statement audit, batch SG_a (sample of 46 results)

Scope: the 46 results named in the batch, as they stood in the 12 section files. For each, the printed statement was compared with the first Lean root on its `\Lean` line (via `rhq.py sig/src`, `rhx.py show`). Definitions and structures were unfolded as far as needed; where a part was not unfolded, the row says so.

Totals: 38 EXACT, 6 DEVIATION, 2 WRONG, 0 NOT CHECKED. 8 statements corrected. No proof was made incomplete by a correction, so no Ledger remark was added and no result needs proof repair.

Files changed: `sections/P4_S4.tex`, `sections/P9_S2_c.tex`, `sections/P9_S5.tex`, `sections/P9_S7_c.tex`, `sections/P9_S8_d.tex`. All five were rebuilt with `build_section.py` (`*_audit`): 0 undefined control sequences in each.

## Table

| id | first Lean root | verdict | what differed | change |
|---|---|---|---|---|
| P4.S3.R13.L2 | GlobalTheory.Published.SiegelWeilUnitaryConvergent | EXACT | Stated as implication from R13.L1 (= SiegelWeilUnitarySchrodinger), as in sw_doubled_of_std. Ranges n<m≤2n, n+r<m, s0=(m-n)/2, (1,χ_B) Weil datum, Khat-commuting Cartan involutions, EisValueAt and thetaMean all match. | none |
| P4.S3.R13.L3 | UpperTheory.Lit.Rallis.T.siegelWeil_convergent_range_kFinite_thetaFun | EXACT (stronger form) | Lean concludes only (b) (EisValueAt), assuming SiegelWeilUnitaryConvergent and WeilThetaConvergence (the latter a cited theorem in the paper). The paper also states (a); its proof gets (a) from Weil's criterion. | none |
| P4.S3.R13b | GlobalTheory.Published.UnramifiedDoublingGL | EXACT | GL formula, s0, integrability and Haar normalisation all match. The split/inert parts match LocalZetaOn and ParamBoundOn (Re s>a, d_v=∏ locL(η^{c0+i}), twisted L-factor at s+1/2), and the abstract inert part matches UnramDoublingInert. The inert parameter bound is assumed locally, while Lean's ParamBoundOn is global; but localZetaOn_inert uses it only at the given (A,L,v,par,c). (c) matches EulerProd and LocUnr: locD has ε=±1=η_v, and a good base datum has no ramified places. | none |
| P4.S3.R13c | GlobalTheory.MixPer.flag_jacobi_structure | EXACT | Structure decomposition, conjugation and unique factorisation match. (a) matches flag_subgroups_closed_normal_cocompact, (d) matches integral_quotient_eq_mean_intermediate_subgroup, (e) matches fubini_compact_quotient. (b) (Haar measure, fundamental domain) and (c) were checked against signatures only. | none |
| P4.S3.R14 | PositivityTheory.Rg.Rsw.resCore (def ResCore) | EXACT | HypDec, the rank conditions 1≤rkW<t and rkW+2<2t, n=rkW+t, IsCharAF, Hecke, ResEta(rkW), covolume 1, IsWeilSch, IsHt, HasLevel, IsCont, IsRad and cf all match. | none |
| P4.S4.R00a | Formalism.BasicNotions.CMData | EXACT | CMData, IsCMUnram, HSpace (IsUnimodular: dual=L) and Spaces fields match. | none |
| P4.S4.R00b | GlobalTheory.ChainOnto.WittTwo.wittIndex_lt_and_two_split | EXACT (generalised form) | (i) is stated for any space with signature σ_Y(j) at one τ, which is exactly ParallelWitt.finrank_le with sigYD. (ii) is isSplit_two. | none |
| P4.S4.R03 | GlobalTheory.Published.RallisInnerProductConvergent | DEVIATION | Lean assumes ThetaClause (three clauses); only the kernel identity was printed. The conclusion "holomorphic value" is a correctly proved stronger form of Lean's ZetaValueAt. | added the two missing seesaw clauses to (a) |
| P4.S4.R04 | GlobalTheory.BottomRallis.rallis_inner_product_bottom_norm_eq | EXACT (stronger) | Same norm identity. The extra claim up∈L² comes from UpConv in heckeFormAniso. | none |
| P4.S7.R19.L1 | GlobalTheory.ThK.AnAll | EXACT | AnAll with PolConst over Φ'∈S_o matches. | none |
| P5.S1.R02 | GlobalTheory.dedekindZeta_eq_mul_LFunction | EXACT | finrank 2, disc=-d, Kronecker char, Re s>1. (i) = idealCount_eq_sum. | none |
| P5.S1.R04 | GlobalTheory.tendsto_realEisenstein_sub_pole | EXACT | Same limit; Mathlib eta = paper eta. | none |
| P5.S1.R06 | Formalism.MainNotions.TaylorLogMetric.eisG | EXACT | tsum convention and inf∅=0 are stated explicitly; lamOf (closure) equals the printed set; IsCurveIdeal and the 12th-root condition match. | none |
| P5.S1.R14 | GlobalTheory.sum_log_norm_embedding_eq_finrank_mul_log_absNorm | EXACT | h1, h2 and the conclusion match. The unit case is PeriodMean.sum_log_norm_unit. | none |
| P5.S2.R06 | GlobalTheory.T.fockForm_minorProduct_eq_prod_hookProducts | EXACT (stronger) | Lean assumes Antitone on all of ℕ. deltaAt and hookOf read only the entries <p and <q, so monotonicity on those ranges suffices. | none |
| P5.S2.R10 | Formalism.GradedWeylDivisibility.weyl | EXACT | hw (truncated ν_s−ν_{s+1}, printed as positive part), rowGen/rowDiv/applyWord, colAddGen/dualWeyl, fockQ, stdGram, MuStd and cNu match. | none |
| P5.S2.R11 | Formalism.GradedWeylDivisibility.leadInterlaced | EXACT | Interlaced/InterlacedAt, colLex (cmIdx: column first), SSBasis/ssIdx, DualWeylMap, DualWeylIntRat, WeylLeDual and WeylEqNablaQ match. | none |
| P9.S2.R12.L1 | GroundTheory.Heights₂.Heights.HilbertSamuel.KodairaGeneric.Statement | DEVIATION (notation) | k is the product index of the ambient ∏_{k∈K} and also the integer k≥1. The mathematical content (chartLatQ, genDeg, NefOnGenericDeg) is exact. | ambient index renamed k′ |
| P9.S2.R12.L2 | …HilbertSamuel.ChartDenominator.proof / SectionSupBound.Statement | DEVIATION (notation) | e is the section and also the base of "e^C-bounded" (Lean: Real.exp C). Otherwise exact; the paper adds an arithmetic-variety hypothesis that Lean does not need. | "exp(C)-bounded" |
| P9.S2.R12 | …HilbertSamuel.KodairaSection.Statement | DEVIATION (notation) | Both clashes (k and e). IsNefBigDatum, zcomb M fsH k (-1) and exp C match. | both fixed |
| P9.S2.R21 | …HilbertSamuel.G7.Statement | EXACT | Lean takes Mathlib limsup of log Nat.card. The paper's genuine limsup and # are justified: the count is finite (lattice points in a ball) and ≥1, and the proof gives an eventual upper bound. | none |
| P9.S2.R22.L1 | …HilbertSamuel.UpperNormalisation.Statement | EXACT | "∀ε, eventually ≤(B̂+ε)τ^{D+1}/(D+1)!" is equivalent to limsup≤B̂ for a sequence ≥0. b_κ≥1 matches. | none |
| P9.S2.R22.L2 | …HilbertSamuel.EmbeddingWeight.Statement | EXACT | (i) is EmbeddingWeight. (ii) is TwistIntersectionAnyDegree (any multidegree), with LiesOver as printed. | none |
| P9.S2.R23.L1 | …HilbertSamuel.ConstantsRegular.Statement | EXACT | The paper adds hypotheses that Lean does not need (arithmetic variety, char 0). | none |
| P9.S2.R24.L1 | …HilbertSamuel.SmallSectionMixed.Statement | EXACT (stronger in (ii)) | (i): IsRatSectionOn, divCycle, MonomialsBounded(1) and zcomb (nq,np) match. (ii) is MixedSectionStep with the hypotheses AtDim(d−1) and nonnegativity on arithmetic curves replaced by the only consequence the proof uses (PMixedSectionStep line 115): nonnegativity of the mixed numbers on horizontal components. | none |
| P9.S5.R01 | GlobalTheory.T.flag_degree_polynomial_eval | EXACT | (a) flagDeg_eq_weyl. (b) flag_degree_le_gap; the constant d_Fl!·2^{|Ψ|N²} is the one in RootFieldNumerics.flagDeg_le_gap. (c) needs PB.Inputs, Nonempty Ψ and N≥2. | none |
| P9.S5.R02.L2 | GlobalTheory.T.flag_shift_total_lin_root_power | WRONG (minor) | The parenthetical "(or any j∈N)" is ill-defined for j≥N (Sh_{j,τ} is defined for 1≤j<N; w_{τ,i} for i<N). Lean filters i:Fin N, i<j. | parenthetical deleted |
| P9.S5.R02.L3 | GlobalTheory.T.lie_term_flag_bound | EXACT | WeightHyp, IsDecomp, pLie, sup−inf and ‖u‖/g match. | none |
| P9.S5.R02 | GlobalTheory.T.test_polynomial_remainder_bound | EXACT (stronger) | Also asserts convergence of restSum; the proof's absolute bounds give it (Lean bounds a tsum). The other parts are lin_root_remainder_bound, homogeneous_power_sum_decomposition and the L2 lemmas. | none |
| P9.S5.R04.L1 | GlobalTheory.T.flag_variety_boundary_dimension_drop | EXACT | (b) = GrassmannianHeightZTwo with e=(min(j,N−j)/2)log(N+1). Signs checked: FA cf with cf=(−1)^{d_X}; Jint=flagInt(…) where flagInt=(−1)^{d_Fl}deg_Fl; J_j=testDeg (p_1-terms vanish, fib=(−1)^{d_Fl−d_X}fibClass). | none |
| P9.S7.R13.L1 | GlobalTheory.T.cut_effective_divisor | EXACT | IsModelOver P (d+1) ⇔ base dimension d+2. IsVerticalDivisor, divCycle and vNum match. | none |
| P9.S7.R13.L2 | GlobalTheory.T.flag_model_value_independent | EXACT | SameGeneric ⇔ same generic fibre (DVR). K is non-empty throughout the preamble. (ii) FlagIndependence, (iii) ChernClassOnFlagPair. | none |
| P9.S7.R13.L3 | GlobalTheory.T.hodge_lie_bundle_intersection | WRONG (minor, item ii) | rt(…;c0) is defined only for c0∈O∖{0}; the printed range allowed h=0 when n′=0. In Lean this is rootNum of a=0, a junk value multiplied by 0. (i) and (iii) are exact. | h∈O∖{0} |
| P9.S7.R13.L4 | GlobalTheory.T.lattice_facts_of_normal_holds | DEVIATION | Lean Good₂.kk requires K_i(τ) to be locally free for all i∈ℕ, so also K_n(τ) (for i≥n, K_i=K_n). The paper required it only for 0≤i<n. The rest (CharData, Base, Good₁, TestFacts, Facts; first claim via hodge_annihilator_lattice_holds with Good₁ only; (ii) injective_mod_p_lattice_character_bound) matches. | added K_n(τ) |
| P9.S7.R13 | GlobalTheory.T.model_on_hodge_from_family | EXACT | HodgeLatticeFlagBound, AtPlacesOver, FlagChernComparison (bracket with j=D.p=s^+), HTFree and IsFrobLabels match. Fl.TwoLevels is summarised: it also requires the S_0-restricted flag bundles, which "Fl restricted to S_0" presupposes. | none |
| P9.S7.R20.L1 | GlobalTheory.T.test_polynomial_shift_total | EXACT | Matches. | none |
| P9.S7.R20 | GlobalTheory.CompanionTheory.Ar.Top.test_height_bound_slope_flat | EXACT | Proportional, I9, PropF, SlopeLower, IdentAt and LowerBoundAtBase(2(C+C′)+3) match. | none |
| P9.S7.R21.L1 | GlobalTheory.CompanionTheory.Ar.Top.tower_T2_of_inputs | EXACT | FrobShape, Prop6, ThmBA, PropF, LowerBoundAtBase K, T2(K+C′+2), bracket and MeanSlope under VolEq match. | none |
| P9.S7.R21.L2 | GlobalTheory.CompanionTheory.Ar.Top.chain_tower | EXACT | The hypothesis list maps one to one; the constant 2C+3C′+5 matches. | none |
| P9.S7.R21 | GlobalTheory.CompanionTheory.Ar.Top.VolumeTheoremX | EXACT (stronger: explicit C) | Quantifier order ∃C ∀E… matches. j=s^+ comes from TowerOrigin.j_eq. hostRd and hostLval (quadratic character mod d) match. | none |
| P9.S8.R06c.D2 | Formalism.L2.Pj.IsNab | DEVIATION | IsNab quantifies only over levels k:ℕ; the paper required germs and the value identity for every section (levels k∈ℤ). ThValTot and HTFSt (item iv) match. Items (ii), (iii) and (v) were not unfolded. | compatible connection restricted to k∈ℕ |
| P9.S8.R06c.L3 | GlobalTheory.T.exists_ramified_eigen_lifts_of_chart_directions | EXACT | Galois hypothesis, disc=p^a·m, no conjugation-stable prime above p, nval bound and the three OppositePairVanishing clauses match. (ii) is harmonicValue_bound_integralChart_ramified. | none |
| P9.S8.R06c.L4 | GlobalTheory.PlaceInt.exists_isKappa | EXACT | (i) IsKappa matches (Lean allows N=0; the paper takes N>0). (ii) and (iv) checked against prod_trUnit_mul_shift_kappa and nabValN_kappa_mul_pullM. (iii) checked by signature only. | none |
| P9.S8.R06c.L6 | GlobalTheory.T.exists_characters_boundedMinors_of_hodgeTateChartBound | EXACT (composite, stronger) | Lean takes the valued point, eigenvectors, dual functionals and separators as hypotheses, and HTFSt at every prime. The paper discharges the data via exists_integral_types_and_directions′ (cited in the Ledger R06c.R1(2)), and needs HTFSt only at g; the Lean proof uses it only at p. The bound (s+1)v(c) with (p−1)v(c)=v(p) matches. | none |
| P9.S8.R06c.L7 | GlobalTheory.T.depth_bound_from_characters_pointDatum | EXACT (special case) | g′ prime ≠ g (Lean: k coprime to p). Red(r,b,Φ,M0), D bounds, NuGe/PullAl(π̄)/Transl(π)/Germ and the bound all match. The extra torsion-character hypothesis is harmless. | none |
| P9.S9.R11 | SelfIntersectionVolumeEstimates.topCovolSlim2_use_alt_alt | EXACT | 15 input bundles. Closed, EventuallyAtAllPoints (x>x_F, x≥x0, RowsTAlt), L3, l3m, l3u=f·m·b·x^ε·loglog x, logOm (π/v, v=rd/2), lcv=(2/[L:Q])log ht and realize (X⁻¹σ) checked. FamHyp and PointConditions′ not unfolded. | none |

## Details for DEVIATION and WRONG

### P4.S4.R03 (DEVIATION): `P4_S4.tex` (a)

Lean (`LowerLiftsZeroOfWittIdxEqZero.lean:41-60`) assumes `ThetaClause ψ A B χB ω ωd` (`SphericalZero.lean:58-66`), which has three clauses: (1) `IsThetaFunO ψ (dblSp A) B (delta A B f₁ f₂)`; (2) `omh (io A (g₁,g₂), h) (delta f₁ f₂) = (χB(det g₂))⁻¹ • delta (om (g₁,h) f₁) (om (g₂,h) f₂)`; (3) the kernel identity. Only (3) was printed (eq. P4S4.seesaw). The Lean proofs use (1) and (3): `rallis_of_dm` line 80 uses `(hid …).2`, and `normSq_thetaKO_modGrowth` uses hφ and `.2`. The printed statement therefore stays true, since (1) is a property of δ itself.

Change: in (a), "seesaw data … satisfying (eq)" now reads "seesaw data … such that for all theta functions Φ1,Φ2 the function δ(Φ1,Φ2) lies in 𝒯(ψ;A⊕(−A),B), the operator seesaw identity holds, and (eq) holds".

Also noted, not changed: Lean concludes `ZetaValueAt` (Laurent constant term). The paper's "holomorphic value" is correct, because the proof goes through `zetaHolValueAt_of_eisValueAt`.

Consumers that apply (a) must now supply all three clauses, as their Lean counterparts already do.

### P9.S2.R12.L1, P9.S2.R12.L2, P9.S2.R12 (DEVIATION, notation; fault d): `P9_S2_c.tex`

Lean binds an integer `k : ℕ` and uses `Real.exp C` (`KodairaGeneric.Statement`, `SectionSupBound.Statement`, `KodairaSection.Statement`). The printed statements reused k as the index of the ambient product ∏_{k∈K} next to the integer k, and wrote "e^C-bounded" for a section named e.

Changes: the ambient index is renamed k′ (R12.L1, R12), and "e^C" becomes "exp(C)" (R12.L2(ii), R12). The proofs keep e^C to mean exp(C).

### P9.S5.R02.L2 (WRONG, minor; fault a): `P9_S5.tex` (a)

`flag_shift_total_lin_root_power` quantifies over all j:ℕ, but `Sh` sums over `i : Fin N` with `i<j`. The paper defines Sh_{j,τ} only for 1≤j<N, and the printed sum Σ_{i<j} w_{τ,i} is undefined for j>N. The parenthetical "(or any j∈N)" was therefore ill-defined.

Change: the parenthetical is deleted. The remaining statement is the case 1≤j<N of the Lean statement.

### P9.S7.R13.L3 (WRONG, minor; fault a): `P9_S7_c.tex` (ii)

`Bundles.Bd.Statement` (`SameGenericSymm.lean:108-119`) allows any `h w : O` with `IsUnit w`, `g^m = w*h^n`. For n=0 and h=0 it evaluates `rootNum … 0`, a junk value multiplied by 0. The paper defines rt(…;c0) only for c0∈O∖{0}.

Change: "h∈O" becomes "h∈O∖{0}". Nothing is lost: n′≥1 forces h≠0, and when n′=0 h plays no role.

### P9.S7.R13.L4 (DEVIATION; fault b): `P9_S7_c.tex` (i)

`LieLatticeData.Good₂.kk : ∀ τ i, LocFree R (r τ) (D.kk τ i)` has `i : ℕ` (`LieLatticeData.lean:91,135`). `vanSub n i = 0` for i≥n, so `kk τ i = kk τ n` for every i≥n. The Lean hypothesis therefore includes local freeness of K_n(τ), while the paper's second splitting condition required it only for 0≤i<n. The `annSub` clauses for i≥n are trivial (U=0).

Change: "K_i(τ), K_n(τ) and pr_2(G_i(τ,χ_τ)) are locally free of rank r(τ)".

Outside this sample: results that verify the second splitting condition (e.g. R13.L9 and the proof of R13) must now also cover K_n(τ), as their Lean counterparts do. This was not checked here.

### P9.S8.R06c.D2 (DEVIATION; fault a/b): `P9_S8_d.tex` (i)

`Formalism.L2.Pj.IsNab` (`ThGerm.lean:208-218`) constrains `nab y k F α` only for `k : ℕ` (`∀ (k : ℕ) (F : LB.Sec (LPow … k …))`), whereas `NabV` takes `k : ℤ`. The paper required every section, of any level k∈ℤ, to have a germ satisfying the value identity. That definition is stronger than Lean's.

Change: the condition is imposed only for levels k∈ℕ (stated explicitly).

## Not unfolded (verdicts rest on the parts that were checked)

- P4.S3.R13c (b) and (c): checked against Lean signatures only.
- P9.S8.R06c.D2 (ii), (iii), (v).
- P9.S8.R06c.L4 (iii).
- P9.S9.R11: FamHyp and PointConditions′ (the paper only summarises them).
- P9.S7.R13: TwoLevels was read, but its vector-bundle side conditions are only presupposed by the printed text.
