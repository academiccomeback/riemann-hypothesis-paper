# Statement audit W2D12_a

Source of truth: `lean-archive/lean/src` (read only). Each printed statement was compared with its first Lean root (signature plus unfolded definitions). The other roots on the `\Lean` line were spot-checked where noted.

Edited files: P12_S7, P12_S8_a, P12_S8_b, P12_S8_d, P12_S8_f, P13_S2_b, P13_S4_e, P13_S5_c. Each one was rebuilt with `build_section.py --name <key>_audit`: all eight compile, with 0 undefined control sequences and 0 multiply defined labels.

Totals: 33 results; 18 EXACT, 8 DEVIATION, 1 WRONG, 6 NOT CHECKED (all partial checks); 9 statements corrected.

## Table

| # | Result | First Lean root | Verdict | What differed | What changed |
|---|---|---|---|---|---|
| 1 | P12.S7.R07.L3 | UpperTheory.V.Z.Kato.K5.smoothedZetaClass_hodgeTateLaw | DEVIATION | Hypotheses and objects followed the sketch: the w_c≢0 and W(G_Q)⊆O assumptions are not in Lean; the cocycle conditions (shifted cocycles, Kummer presentation, O-valued uniformly continuous second coordinate) were missing; χ_d (N-periodic, totally multiplicative, unit on units) and λ (Q̄ℓ-linear with the Kummer–Eisenstein Frobenius congruence) were undefined; the x/0=0 convention of `htv` was missing; Rhs was defined only for m≥1; Eis~ was not defined | Rewrote the hypotheses to match the root; added the explicit definitions of Eis~ (divisor sums F_a, G_b, convolution μ_{a,b}, four-term combination), of the Frobenius congruence and of diamond equivariance; added the convention "a summand with P_α(ζ_m^ỹ)=0 is read as 0" |
| 2 | P12.S7.R07 | UpperTheory.V.Z.Kato.Final.zetaUr | EXACT | — | — |
| 3 | P12.S8.R00a.L3 | UpperTheory.Gal.SV.galois_rep_exists_totally_real_rank_two_of_base_change | DEVIATION | (3) gave the local–global compatibility at supercuspidal places in a form that is not the root's `loc = LocGlobT ∧ HasHTAt`: the quantifier over admissible local maps rc, the toral/N_y=0 guard, the twist σ\|det\|^{-1/2} (algNorm) and the potentially semistable clause were missing | (3) restated: for every finite v with unlinked-character supercuspidal component σ and every A\|v: de Rham with τ-HT multiset for every induced bridge; for every admissible rc, with y = rc(σ\|det\|^{-1/2}): WD class agrees with y if y is toral with N_y=0 (v∤ℓ), and if y is toral with N_y=0 then ϱ\|D_A is potentially semistable with WD(D_pst)=y |
| 4 | P12.S8.R18.D4 | UpperTheory.V.W.UniversalOrdinaryDeterminantRing.RingProps | WRONG | (a) characters on inertia in the wrong form; (b)(i) summarised the ring properties instead of stating them (fin, tf, polar, O1–O3, types, unr0 and the auxiliary-v0 clause); (b)(v) asked only for continuous ρ_x, but `PointTheoremBaseObject` asks for automorphy of every irreducible ρ_x, and Wit_A only if continuous; (b)(vi) the twist clause was vague | (a) ψ_{x,v,j}(σ)ph_{v,j}(σ)=Π_τ τ(a(σ))^{-w} for every local Artin map a, σ∈I; (b)(i) explicit list of the seven ring conditions; (b)(v) every irreducible ρ_x (continuous or not) is automorphic conjugate self-dual, and if continuous carries Wit_A with the window requirement away from v0; (b)(vi) explicit twist by β (open kernel, ℓ-power order, β(g^c)=β(g)^{-1}, trivial on I_u and I_0) |
| 5 | P12.S8.R21.D3 | UpperTheory.V.Z.Sym.Glob.DX | DEVIATION | (b) paraphrased the local axioms `SigOk`; (d) described the forms as Θ-anti-invariant under an involution and ignored the central character for B_K; f_G was not defined | (b) lists the SigOk axioms for t∈P_v (positivity, J_v≤K_{U,v}, J_{2,v}≤K_{D,v} of finite index, regularity, invariances, finite supports, support conditions, orbital integrals c·1_{τ∈Ind} with finite-index stabilisers); (d) φ(γg𝗎)=ω(𝗎)V(γ)φ(g) with ω=1 for B_G, B_S and ω=Πχ_v(ς_v) for B_K; Θ for B_G is a linear map intertwining V(γ) and V(θ(γ)); f_G(t):=Π_v f_{G,v}(t_v) |
| 6 | P12.S8.R32.L7 | UpperTheory.V.Z.Sym.So.inS | DEVIATION | (b) chose the eigenvector per base; `InS` asks for one off-S point y0 such that every compatible S-base B_S at y0 of weight c_S(j) (any character) contains a nonzero eigenvector | (b) restated with ∃ y0 ∀ compatible B_S ∃ ψ≠0 in F(B_S) with R_{B_S}(f_{S,y0}(t))ψ = ex_S(b)(t)ψ. The proof already builds ψ in the common space: no ledger |
| 7 | P12.S8.R32 | UpperTheory.V.Z.Sym.W.specOutS | EXACT | nit: U₂ used both for the level subgroup and in U₂(L) | — |
| 8 | P13.S2.R10.L9 | GlobalTheory.ThetaWeberRoad.thetaWeberStatement_of | EXACT | — | — |
| 9 | P13.S2.R10 | GlobalTheory.T.kernelHalf_chainNumbers_any_levelPrime | EXACT | (out of batch: the definition paragraph before it omits seam compatibility s.Ok of HostTie) | — |
| 10 | P13.S2.R07.D1 | Formalism.MainNotions.TaylorLogMetric.adm1 | EXACT | — | — |
| 11 | P13.S2.R07 | GlobalTheory.Fc.DefiniteSideCondition | DEVIATION | (d) treated the column lattices N^C as given by the bundle; `DefiniteSideCondition` quantifies over every N^C tied to the package (DivTied3/ColTie), with I = b.P.I | (d): "three-sided division compatibility data I equal to those of the bundle, and every family of column lattices N^C such that (N^C,I) is tied to the package; no further condition is put on N^C". The proof (P13_S2_c, (d4)) already treats arbitrary lattices |
| 12 | P13.S3.R06.D1 | Formalism.L2.DIV.BlockDat | EXACT | — | — |
| 13 | P13.S3.R09.L4 | Formalism.IndefR.CxPass.cutPassage3S | EXACT | — | — |
| 14 | P13.S3.R10 | GlobalTheory.passIn3_of_rows | EXACT | — | — |
| 15 | P13.S4.R15.L17 | PoleLengthBounds.Column | EXACT | `Column` assumes the full `Q.Ok` (InBasis, InCurve, InTie, InContain); the paper assumes only (LC), (LT). The proof term `column_holds` uses only `hOk.2.1` (InCurve=(LC)) and `hOk.2.2.1` (InTie=(LT)), so the narrowing is faithful. Parts (a), (c), (d), (e) spot-checked (BallQuot hypotheses) | — |
| 16 | P13.S4.R15.L18 | Formalism.MainNotions.Gaps.EtaleWeightGaps.deepC | NOT CHECKED | Conclusion matches the bound of `deepC` (ρ_z(2G_c+P_rw+p_*+3/2(P_d+P_O))\|κ\|); the hypotheses SetC, DeepHerm, DeepSubMul, DeepLogD, PageGd were not unfolded | — |
| 17 | P13.S4.R15.L19 | Formalism.MainNotions.Gaps.EtaleWeightGaps.rLa_tsum_le_comb | NOT CHECKED | Conclusion matches (R=binom(T−1,𝔡), D_1, P_q as in the data subsection; second inequality from `sumGC4`); the 20 hypothesis predicates (HypC, LatAt, SupBoundByL2AtWeight, LAMwAt, QAt, TiedW/Z/Q, Deep*, PageGd, PolyDom, Heights) were not compared with (I)–(VI) and (Z1)–(Z7) | — |
| 18 | P13.S4.R15 | Formalism.MainNotions.Gaps.EtaleWeightGaps.theorem_zero_of_refined_inputs | NOT CHECKED | Shape checked: j<m case through `hQf` (local data with InBasis/InCurve/InTie/InContain/Heights), j=m case as in the parenthetical. `Conclusion1OfComb4`'s hypothesis list against (I)–(VI) not unfolded | — |
| 19 | P13.S4.R02.L3 | GlobalTheory.BigOn.Exp.InductionConditions | EXACT | — | — |
| 20 | P13.S4.R39.D2 | GlobalTheory.RunDepth.RunTie | EXACT | — | — |
| 21 | P13.S4.R03.L4 | GlobalTheory.ShortTimesTheta.short_mul_theta_mem_span | EXACT | The root also assumes `ChartIndepSt2`, which is proved unconditionally (`GlobalTheory.harmonicValue_chart_independent`), so leaving it out is sound. `(T.dδ j 0).l₂.A = 1` is the field `lvA` of the full laws `LawsFull`. (ii)–(iv) roots spot-checked: the right-translate direction matches `IsRightMul`/`exists_rightMul`/`mv_series`; (R3) is the ξ-hypothesis of `levelAction_shortThetaSeries_rootOfUnity_mul`. Nit: `levelAction_mem_thetaSeries` also assumes f is a section of weight w | — |
| 22 | P13.S4.R04.L2 | GlobalTheory.T.exists_orbit_family_adapted_lattice_split_support | EXACT | "trivial archimedean component" is `h ∈ GfC` inside `SplitOffBad`; (ii) matches `HarmInCoef.harm_mem_coefLat` | — |
| 23 | P13.S4.R04.L3 | GlobalTheory.T.trace_shortSeries_eq_mul_adelicSeries | DEVIATION | (1) The hypothesis 8fr+4≤n_V is not in the root. (2) The determinant hypothesis was stated as "λ_j(γ) has determinant one". The root asks that the images R.eG(γ) in GL_r(O_E/𝔓) have determinant 1 for 𝔓∈P_g, which implies the paper's condition (`detOne_of_levelPin`) | The 8fr+4 hypothesis removed; the determinant hypothesis replaced by the root's form (images in GL_r(O_E/𝔓), 𝔓∈P_g, of determinant one), noting that it gives DetOne(λ_j(γ)) via (R5), (R7). The consumer (proof of R04 (b)) cites the proof of R03.L3, which shows exactly this, so no ledger is needed |
| 24 | P13.S4.R04 | GlobalTheory.BigOn.compareOffOwn_atRuns_alt | EXACT | Base kernels, single theta series, level trace, coefficient lattice and Θ^base checked against `IsKernel`, `singleSeries`, `levelTrace`, `InCoefLat`, `seriesSet`, `thetaBase`; trace lattice against `traceLat`; (a) against `SpanOverClasses`, (c) against `RankAtPlaces` | — |
| 25 | P13.S4.R10a.L12 | GlobalTheory.T.coreConstants_eq_vacuumIdentity_up_to_phase | NOT CHECKED | (a), first clause: matches the root (FramePin=(B9), VStd=(B8) ⇒ ∃ph, ‖ph‖=1 ∧ BaseCc). The rest of (a), (b) (`splitSupportedClassScalar_mem_valuationRing`: ChiData χW χ b with b∣bad, ℓ∣bad, versus the paper's "M_C prime to Q_S q N c_K") and (c) were not unfolded | — |
| 26 | P13.S5.R06 | GlobalTheory.Mem.LiteralAutomorphy.evaluation_grid_of_join | EXACT | — | — |
| 27 | P13.S5.R11.L13 | Formalism.IndefR.Cx.ComplexDataConditionsBaseLevel.stable | DEVIATION | (a) said the adjoints Θ_τ^*, (θ'_{j,τ})^* "preserve the rational subspaces"; Lean asks that the image of each adjoint be the complex span of the image of the corresponding rational subspace | (a) restated as in Lean. The glosses for "level types" in (b) and for RowHyp were not unfolded (partial) |
| 28 | P13.S5.R11.L18 | GlobalTheory.T.bottomPairs_exist_baseTuple | EXACT | (convention: `\LeanRef` inside the statement) | — |
| 29 | P13.S5.R11.L19 | GlobalTheory.T.triEx_of_howe_duality_real | EXACT | (same convention note) | — |
| 30 | P13.S5.R11.L20 | GlobalTheory.T.sumOKK_of_theta_local_inputs | NOT CHECKED | (b), (c) checked; (a) SumOK and (d) Dict not unfolded; tw_G is not defined in the file | — |
| 31 | P13.S5.R11.L21 | GlobalTheory.T.finite_and_infinite_scalar_bounds | EXACT | (same convention note) | — |
| 32 | P13.S5.R11.L23 | GlobalTheory.T.finite_and_infinite_scalar_bounds | DEVIATION | (v), (vi) said "scales the embedding norm" and (vii) said "bounded in norm"; `NrmLe` and the scaling predicates in InfClassAt.lean use the squared norm | (v), (vi) "scales the squared embedding norm"; (vii) "bounded in squared norm at σ' by (B,B')" |
| 33 | P13.S5.R11.L9 | GlobalTheory.T.leafMinimalMass_of_setAt | NOT CHECKED | (i), (viii) and (x) checked against `LeafMM`/`LeafWt`; the other clauses not unfolded | — |

## Details (DEVIATION and WRONG)

### 1. P12.S7.R07.L3 (DEVIATION), P12_S7.tex
Root `smoothedZetaClass_hodgeTateLaw` and its unfolded data `AdmissibleHodgeTateZetaClassParams`, `HTLawCsOfCoef`, `HTPresNuOfPolys`, `KumPres`, `KumVal`, `htv`.
- The hypotheses do not include w_c ≢ 0 or W(G_Q) ⊆ O, which L2 assumes.
- Y_r are (ρ_K, χ_{ℓ,r}^{-1})-shifted 1-cocycles G_Q×(Z/ℓ^r)^× → Q̄ℓ² with the w_c-Kummer presentation (KumPres for some c0). Their second coordinates are O-valued and uniformly continuous on an open subgroup.
- χ_d is N-periodic, multiplicative for all pairs, and a unit on gcd(·,N)=1. λ is Q̄ℓ-linear.
- In `htv`, the division is Lean's x/0=0, so a summand with P_α(ζ_m^ỹ)=0 contributes 0.
- Rhs is defined for every m≥0, with Σ_{s=0}^{ℓ^m−1} ψ'(s) z^s.
- Eis~ is the explicit four-term combination of the convolutions μ_{a,b} of the divisor sums F_a, G_b, as now printed.
- The Kummer–Eisenstein Frobenius congruence and diamond equivariance are written out as in the Lean (`IsZWc`, `IsZetaSystemFixedExponent`, `ShCoc`, `Cg`).
- Out of batch: the same undefined terms ("Kummer–Eisenstein Frobenius congruence", "admissible newform zeta datum") are used in L1b, L1c and L2, and law (ii) in the section preamble needs the same x/0 convention.

### 3. P12.S8.R00a.L3 (DEVIATION), P12_S8_a.tex
The root's `IsGalRS` has `loc = LocGlobT ∧ HasHTAt`. `LocGlobT` quantifies over admissible local maps rc and compares `wdOf` (a junk default unless toral with N=0) with rc applied to `algNorm σ = σ⊗|det|^{(1−a)/2}`. It also contains the `CmpT`/pst clause. The printed (3) had none of the rc quantifier, the toral/N_y=0 guard, the normalisation or the pst clause. Restated as in the table.

### 4. P12.S8.R18.D4 (WRONG), P12_S8_b.tex
`RingProps` has fields fin, tf, polar, O1, O2, O3, types, unr0 and the v0 clause.
- The printed (b)(i) did not state these fields.
- `PointTheoremBaseObject` uses `IsAutCsdA = AutCsd0 ∧ (cont → WitA)`, and `IrrArithPointsAutomorphicAway` uses `AutOffN = AutCsd0 ∧ (Continuous → WitOff v0)`. Automorphy is therefore required for every irreducible ρ_x, and the witness only for continuous ones. The printed version restricted the whole condition to continuous ρ_x, which misstates the definition.
- `TwistOk`/`IsTwist` give the explicit twist clause.
- (a) is ψ·ph = Π_τ τ(a(σ))^{-w} for every local Artin map a.

All of these are corrected. **Proof repair:** the consumer P12.S8.R18.L16(b), outside the batch, must now also cover irreducible ρ that are not continuous (for example by Brauer–Nesbitt conjugacy). It is not edited here; see needs_proof_repair.

### 5. P12.S8.R21.D3 (DEVIATION), P12_S8_d.tex
- `Glob.Dat.Ok`/`SigOk` carry explicit local axioms. They are now listed with Ind_v(t) = {th+(th)^{-1}: h∈H_v}, t∈P_v.
- `So.SD`/`Base`/`Tw`/`Forms`: forms are equivariant, φ(γg𝗎)=ω(𝗎)V(γ)φ(g), with the centre acting through Πχ_v(ς_v) on B_K. Θ is a linear intertwiner of V(γ) with V(θ(γ)), not an involution.
- f_G is the product of the local f_{G,v}, with 1_{K_{U,v}} off Σ.
- Letters were chosen to avoid clashes (ς, 𝗒, 𝗎).

### 6. P12.S8.R32.L7 (DEVIATION), P12_S8_f.tex
`So.inS`: ∃ y off-S, ∀ compatible base C at y (weight c_S(j), any character), ∃ ψ ≠ 0 in F(C) with the eigen-relation. The printed (b) had the quantifiers in another order. Restated as in Lean.

### 11. P13.S2.R07 (DEVIATION), P13_S2_b.tex
In `DefiniteSideCondition`, NuC is universally quantified and tied through `DivTied3`/`ColTie`, and I = b.P.I. The printed (d) had N^C fixed by the bundle; it now quantifies over every tied family.

### 23. P13.S4.R04.L3 (DEVIATION), P13_S4_e.tex
The root `trace_shortSeries_eq_mul_adelicSeries` has the hypotheses `ClassSumsSpan (O i) (κ i)` and `∀ u : U, ∀ PP : R.Pg, ((R.eG u PP : GL _ _) : Matrix (Fin r) (Fin r) (kP PP)).det = 1`. It has no hypothesis 8fr+4 ≤ n_V. That inequality is used only for class-sum spanning, in R04.L4 and `classSumsSpan_core`.

`TraceLattice.detOne_of_levelPin` (LevelPin, Mb = ∏ Pg, det R.eG = 1 ⇒ DetOne ℓ) shows that the root's condition implies the printed "λ_j(γ) has determinant one", not the converse.

The statement now carries the root's form. The R04 proof supplies it: the proof of R03.L3 ("Determinant one") shows that the images of P_0 in GL_r(O_E/𝔓) are unipotent upper triangular, which is `det_eq_one_of_mem_base`.

### 27. P13.S5.R11.L13 (DEVIATION), P13_S5_c.tex
`ComplexDataConditionsBaseLevel` (the `stable` field and its neighbours) asks that the image of each adjoint be the complex span of the image of the rational subspace. "Preserve the rational subspaces" is a different condition. Corrected. Partial: the (b) "level types" gloss and RowHyp were not unfolded.

### 32. P13.S5.R11.L23 (DEVIATION), P13_S5_c.tex
In InfClassAt.lean, `NrmLe` and the scaling predicates are stated for the squared embedding norm. Corrected in (v), (vi) and (vii).

## Out-of-batch observations (not edited)
- P12_S7 preamble, L1b, L1c, L2: undefined terms, and the x/0 convention in law (ii).
- P13_S2_a: the definition paragraph before R10 omits seam compatibility (s.Ok in HostTie).
- P13.S5.R11.L18–L21 and L23 put `\LeanRef{GlobalTheory.NormSum.Inp}` inside the statement, against convention C.1(9).
- P12.S8.R18.L16(b): needs to cover irreducible ρ that are not continuous, after the D4 correction.

## NOT CHECKED (partial checks, reasons above)
P13.S4.R15.L18, P13.S4.R15.L19, P13.S4.R15, P13.S4.R10a.L12, P13.S5.R11.L20, P13.S5.R11.L9.
