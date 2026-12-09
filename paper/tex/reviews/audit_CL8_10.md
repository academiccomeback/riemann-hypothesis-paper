# Statement audit, batch CL8_10

Scope (as set by the batch): only the 36 results changed or added on 30 Nov 2026 by the closing editor (closure reports `reviews/closure/<key>.closure.md`), as they now stand. For results whose closure report says "statement unchanged, proof changed", the printed statement was still checked against its first Lean root.

Source of truth: `E:/Riemann Hypothesis/lean-archive/lean/src` (read-only), via `analysis/rhq.py` (`sig`, `src`, `file`, `sql`) and `analysis/rhx.py`.

Totals:
- results audited: **36**
- EXACT: **33** (several are correctly proved stronger forms; noted in the table)
- DEVIATION: **2** (`P8.S5.R24.L8`, `P10.S3.R12.L1`)
- WRONG: **1** (`P8.S6.R05.L9`, ill-defined: an object used before, and outside the range of, its definition)
- statements corrected: **3**
- needs proof repair: **1** (`P8.S5.R24.L8`; Ledger remark `rem:P8.S5.R24.L8.ledger` added after its proof)
- NOT CHECKED: none at statement level. For six results whose statements are unchanged since the earlier audit (`P8.S5.R06.L4`, `P8.S5.R07`, `P8.S5.R14.L4`, `P8.S6.R12`, `P10.S3.R04.L2`, `P10.S8.R11`) the hypotheses and conclusion were matched against the first Lean root at top level; the large inner structures they name (ConcTie, In91's two conjuncts, SiegPre, InScope, LinkS, ...) were not re-derived here.

Recompilation (`python "E:/Riemann Hypothesis/paper/tex/build_section.py" "<file>" --name <key>_audit`):
- `P8_S5_b_audit`: OK, 22 pages, 0 undefined control sequences, 0 multiply defined labels, 34 expected cross-file undefined references.
- `P8_S6_a_audit`: OK, 27 pages, 0 undefined control sequences, 0 multiply defined labels, 58 expected cross-file undefined references.
- `P10_S3_c_audit`: OK, 21 pages, 0 undefined control sequences, 0 multiply defined labels, 25 expected cross-file undefined references.

## Table

| id | first Lean root | verdict | what differed | what was changed |
|---|---|---|---|---|
| P8.S5.R24.L8 | Formalism.L2.SG.Pf.NcS.SplitSk.OmDecomp (with OmFinVol for (ii)) | DEVIATION | (i) printed only for measurable `A`; Lean quantifies over every `A : tuples → ENNReal` (lower integrals), and L5's proof uses (i) with `A` built from an arbitrary section. (ii) referred to "the conventions of L5", which are stated only later. (ii) drops OmFinVol's Haar-measure hypothesis `0<μf(Kf)<⊤` (unused; correctly proved stronger form). | (i) extended to all `A ≥ 0`, lower-integral convention stated; (ii) conventions (∞ read as 0, non-convergent product read as 1) inlined. Ledger remark added after the proof. |
| P8.S5.R24.L5 | Formalism.L2.SG.Pf.NcS.SplitPf.splitOm_of_intWitt (statement SplitOm) | EXACT | Hypotheses (StdHyp, lattice, det≠0, 2a<n, SW, IsTextNorm, IsOmT, IsCompatT, 0<μGf(Kf)<⊤) and conclusion (∃a'>0, AllSome …, toReal identity) match; "Π>0" is a derived consequence. | none |
| P8.S5.R06.L12 | Formalism.L2.SG.Corank.ScalarEquivG | EXACT | (ii) = ScalarEquivG (pair = IsPair with IotaCompat, s0 = k − dim Θ, IsScalar; Φ0 = lifts with Gval≠0). (i) is stronger than GramNondeg (determinant identity (−1)^{ρ+1}G(F,F'), verified by hand: block-column swap sign (−1)^{(ρ+1)^2}, Schur complement, cofactor). (iii) is scalRel_move restricted to Φ0 (the restriction is inherent in the paper's definition of ∼ on Φ0). The paper states it for any non-degenerate hermitian space; Lean's HSpace also carries a unimodular L0 and a frame, unused by the paper's proof (stronger form). | none |
| P8.S5.R06.L2 | Formalism.L2.SG.Volumes.VolStabAt (via PI.VolStabS.VolStabFromSWS / VolStabW) | EXACT | AllSome-chain of VolStabAt matches (a), (b); "< ∞" in (b) follows from (SW1). Remark: "standard character … in the normalisation fixed in the formalization": VolStabAt uses IsCharAF only (no normalisation); the phrase is vacuous here and harmless either way (unchanged statement). | none |
| P8.S5.R06.L4 | Formalism.L2.SG.PoincareAmplitudeLowerBounds.MassDataHypAll | EXACT | Top-level hypotheses (u≠u', Stand, GapHyp, ConcTie, det≠0, C≥0, Θ>0, 2ρ+2+f+5≤k, T_u≡T_u' mod g_S², i0=i0', PtRepExists, NuQPin, ϖ irreducible) and conclusion PB.MassDataHyp match; inner ConcTie not re-derived (unchanged statement). | none |
| P8.S5.R06.L6 | Formalism.L2.SG.PoincareAmplitudeLowerBounds.SplitAll | EXACT | u≠u', Stand, ConcTie, g_i≥3; SplitInputs (AbsConv incl. Γ1>0, norm expansions, GGBound, RowOrth, CorankPos, IdZero, GG i i = Γ1) with Pg = tt(B). | none |
| P8.S5.R06.L7 | Formalism.L2.SG.PoincareAmplitudeLowerBounds.ChoicesC | EXACT | Hypotheses and the seven existential items match (RowLabel = κ t = κ t' ↔ TermScal for Elig = generic ∧ G≠0). | none |
| P8.S5.R07.L1 | Formalism.FourierDecayAlt.Final.poisson_summation_text (F7.PoissonStepText) | EXACT | (a) stated without the sign hypothesis (Lean assumes φ(l+x)≥0 for both conclusions); correctly proved stronger form (the proof of (a) never uses the sign). Measure = orthonormal-basis Lebesgue measure, dual = dualSubmodule of the inner product, 𝓕 = ∫ e(−⟨v,ξ⟩)φ; summability ⇔ absolute convergence in finite dimension. | none |
| P8.S5.R07.L2 | Formalism.FourierDecayAlt.Final.jx_poissonStepJoint (J.PoissonStepJoint) | EXACT | Poisson input = PB.PoissonInput (Frames, WaveFn) unfolded; the two theorem hypotheses (PoissonStepText, PoissonJoint) are proved; conclusion D.PoissonStep = (A9). Lattices are required for all i in Lean, only for 1≤i≤r+1 in the paper (equivalent). | none |
| P8.S5.R07.L3 | Formalism.SA.P.smoothedSumBound (SA.C.BoxSum) | EXACT | Explicit constant 800 (Lean: ∃C, proof gives 800): correctly proved stronger form; arithmetic of the paper's proof checked. | none |
| P8.S5.R07.L4 | Formalism.FourierDecayAlt.Final.jx_instLatticeSums (J.InstLatticeSums) | EXACT | Unram ⇔ 𝔡_E = 𝔡_{E+}O_E; hypotheses Inst, g1,g2>0, C≥0, I>0, Θ>4, IsGreatest thrSet Θ^{-f}; conclusion SizesBelow Θ = (A1), LatticeSums = (A12). (TT')^{-1/2}:=0 convention agrees with `(Real.sqrt TT)⁻¹`. Explicit C1 = 800·2^{5/2} justified by Step 5 of the proof. | none |
| P8.S5.R07.L5 | Formalism.FourierDecayAlt.Final.sz_sizesMain (Sz.SizesMain) | EXACT | Constants, quantifier order (∃k0 after constants), SH1–SH9 vs Hyp/IsWord/MassRatios/LBound/ColumnCount/ChoiceOfT/FormalDegreeLower/IsGreatest; c_exp = cExp; m = 2r+2. | none |
| P8.S5.R07 | Formalism.L2.SG.TheoremS.pbApplied | EXACT | Unchanged statement; quantifier structure and hypotheses match; truncated exponent k−2r−5 harmless under SN. | none |
| P8.S5.R14.L7 | MainStatements.BetaInf.kDecay_of_zuckT | EXACT | (a) = KDecay instantiated at the given σ (ZuckT t, A≤m, t(N,ε)+m<h, GapAtLeast). (b) is a correctly proved stronger form of kfin_inCC + CoefCC (hypothesis only on σ's own coefficients). | none |
| P8.S5.R14.L4 | CompanionTheory.WaveGrid.WEnd.In91 | EXACT | Unchanged statement; (a) In91 has the two conjuncts (I1), (I2); (b) = CoefCC1 with gp(k,r_S); (c) = thrS_le (≤43n³) and zuckT_thrS / zuckDualT_thrS. Inner details of (I2) not re-derived. | none |
| P8.S5.R18.L10 | Formalism.MainNotions.BridgeLemma₂.plane_mass_le_height_pow (Mass2At) | EXACT | 55·max(1,1/C_l) ≤ C², StandingHypotheses; IsOrthoLattice h L 2 spans V (so V is 2-dimensional); bound (b^{Cm²f})^C; the C=8 corollary checked. | none |
| P8.S5.R18.L6 | GlobalTheory.T.loopRowBounds_along_family_largeGaps | EXACT | Citation change only: the paragraph "The gap input" exists (line 24) and gives GapIn.Hyp from (G1) (hyp_of_uniqGap), with its remaining sub-item at Ledger item (11), which exists and is the decay in the infinite range. | none |
| P8.S5.R18.L7 | GlobalTheory.T.stabiliserCovolume_relevantTerm_le_heightPow | EXACT | Citation change only: res:P8.S5.R18.ledger item (10) exists and is the construction of the term and loop ties. Statement matches (C_l≥1, CH, Gterm≠0, relevant). | none |
| P8.S6.R05.L8 | PI.UnitaryDimensionFormula.fibreBound_of (FibreBound) | EXACT | ConcTie → ∀Λ∈R(u), Gam1·wRow ≤ card fib. | none |
| P8.S6.R05.L9 | GlobalTheory.TypeAsm.PairsLab.norms_of_relevant | WRONG (ill-defined) | (b) uses D_b(t), which is defined only after the lemma (line 305) and only for relevant degenerate terms, while L9 is stated for every term. Otherwise a correctly proved stronger form of the lower bounds of norms_of_relevant (all terms, no KH needed for (a)). | Definition of D_b(t) inlined in (b) (same formula; DbL in Lean filters δ_l≠0 ⇔ Δ_l≠0). Proof unaffected. |
| P8.S6.R05.L10 | GlobalTheory.Mass.RowMean.main ((a) = fibre_card) | EXACT | IsCMUnram, T prime with residue degree 1 and unramified, h z z = −T, U = z^⊥ PD, L0 integral with dual/L0 ≅ O/T, φ isometry-invariant; orbSum with (ENat.card)⁻¹ (1/∞ = 0); f = fDeg = number of infinite places = [E+:Q]. | none |
| P8.S6.R05.L11 | GlobalTheory.T.rowsGenus_weightedSumComparison (RowsOrbC); (a) base_lattice_construction_holds | EXACT | Std (KH for some constants); IsEmb + lat0 = (Λ+X(F_u))∩W; the paper's extra conditions in "definite quotient model" (dim k, positive definite, direct sum) are automatic from IsEmb, non-degeneracy and the signature. | none |
| P8.S6.R11.L14 | GlobalTheory.RationalCount.count_le | EXACT | tau1 = min(1/2, least) = ς̄; dOp = log‖·‖_op; second inequality and the d-version (autBallCount) are proved additions. | none |
| P8.S6.R11.L15 | GlobalTheory.NearLower.nearSet_eq ((b) NearCount.near_count) | EXACT | 0<δ<1/4; nearSet with HS norm; layerProd = Π_j (defined at line 183, before the lemma); n−2|j| ≥ 0 always (isotropic rank ≤ min(p,q)). | none |
| P8.S6.R12 | GlobalTheory.Top.link_alt_alt_bis | EXACT | Unchanged statement; (H1)–(H8) ↔ hWu, hRF, hTF, hc30+h30, sTy/sNG/sM, sLp, sO, hInstR; (b)(i)–(iii) ↔ loopRows_of_rowsFinDim_alt, bothRowsFromSiegelWeil_alt / ranks_and_frame_of_tied_class_alt, CarrierGap.offDiag. "Moreover" clause not re-derived. | none |
| P8.S7.R02.L3 | GlobalTheory.T.isotypic_trace_eq_of_one_double_coset ((b) RootExch.exchange) | EXACT | (a) identical; (b) hypotheses i1,i2,t1,t2,t0,e1,e2,d1,d2,c1,c2 = irreflexive/transitive, Φ transitive, compatibility, Φ1∖Φ2, Φ2∖Φ1, (E1), (E2); tr(a,χ) = Σ a(x)χ(x). | none |
| P8.S7.R02.L4 | GlobalTheory.GLq.ExactMult.tr_eJ'_eq_sum_wh_der | EXACT | eJ' (0-indexed column k, rows <k) = U' (1-indexed column k+1, rows ≤k); w_i = wh(der_i χ); 1≤k<N. | none |
| P10.S3.R04.L2 | GlobalTheory.T.siegelKernelBoundedRepresentable_of_coprime (SDRep) | EXACT | Unchanged statement; h≥1, M≥3 odd, d>0, gcd(M,d)=1; representability for schemes with d invertible by a quasi-projective X over B_M with d a unit. | none |
| P10.S3.R09.L2 | UpperTheory.Gal.FiniteEtaleModels.finCover_holds ((b) finModel_holds) | EXACT | IsEtPlace, IsEtIdeal, wSub = Λ_𝔟, LevGrp = Γ(𝔟), IsEtLev, IsGaloisCover (finite étale surjective, right action, simply transitive on geometric fibres), universal property with ∃! f. | none |
| P10.S3.R12.L1 | UpperTheory.Gal.crystallineComparison.Mod.infW_holds (InfW); (b) tanOne_holds | DEVIATION | (a)'s tangent hypothesis was "the infinitesimal κ[ε]-points of H' are exactly the c·v0"; InfW's TanLe asks only: v0 is an infinitesimal point of H' and every infinitesimal κ[ε]-point of H' is some c·v0. The printed (a) assumed more (weaker statement, true). (b) asserts the "exactly" form, stronger than TanLe and proved in the paper. (b) restricts to N≥3 prime to p (TanOne: any N), forced by the paper's definition of objects of level N; not changed. | (a) hypothesis weakened to TanLe's form; the proof of (a) uses only "dimension at most one", so no repair. |
| P10.S4.R13.L5 | CrystallineSemistableComparison.RL.surj_pass (and the other roots of the Lean line) | EXACT | Aic, Val0 (valuative), Val ϖ, Loc (locally split) match the printed definitions; (a) surj_pass + valuation_comparable_quotient; (b) valuation_of_valuation_mod_square + aic_of_mod (combined hypotheses); (c) val_pow, loc_aic, int_closed, pow_dvd; (d) split_pt + glue + sec_add. | none |
| P10.S4.R13.L1 | UpperTheory.Ru.crystallineComparison.testFacts (TestFacts) | EXACT | (a) = TestFacts; (b) = WEx, WTrans; (c) Lean SumMH / AvgMH are for the crystalline coefficient cohomology MH only, the printed (c) is for every additive functor F (correctly proved stronger form: injective additive embedding, quotient additive, long exact sequence); TZero / TTrans match the printed hypotheses (zero ring = Subsingleton). Lean's P, Q are functors on PAlg, the paper's on Test (cohomology computed on Test). | none |
| P10.S7.R11.L7 | GlobalTheory.T.exists_truncLog_gal_mod_filP | EXACT | c : G_K → Z_ℓ with level-by-level identity rootT(σF g ϖ) m = rootT(ε) m^{(c g mod ℓ^m)} · rootT(ϖ) m; conclusion with ℓ^k e_𝔭 c(g) t in Fil^m. | none |
| P10.S7.R11.L8 | GlobalTheory.T.exists_frobenius_section_acris_breuilKisin | EXACT | AA' = E^{2N}I; QQ' = ℓ^{2k}I; u divides entries of Q−ℓ^kI, Q'−ℓ^kI; displayed identity matches term by term. | none |
| P10.S8.R11.L1 | UpperTheory.V.Z.Tf.SR.splitRigid (SplitRigid) | EXACT | BCT.Unr, IsUnitary (unitary central character), IsSplitAt, cofinitely many split w with Satake multisets summing; CG is a quotient type, so equality = isomorphism. | none |
| P10.S8.R11 | UpperTheory.Gal.Desc.descOffT (Cong.DescOffT / MatchOffT) | EXACT | Unchanged statement; ∃T non-split disjoint from Z, U with aut / unram / split / inf. | none |

## Details for DEVIATION and WRONG

### P8.S5.R24.L8 (DEVIATION; needs proof repair)

Lean (`Formalism.L2.SG.Pf.NcS.SplitSk.OmDecomp`, NcSSplitSk.lean:37-54):

```
∃ ωf : Measure (Fin a → Fin n → Af F ⊗[F] E),
  ∀ (A : (Fin a → Fin n → Ainf F ⊗[F] E) → ENNReal) (S : Set …), MeasurableSet S →
    ∫⁻ y, A (projInf y) * S.indicator 1 (projFin y) ∂νX = ωf S * ∫⁻ z, A z ∂(fibInf …)
```

`A` is an arbitrary function (no `Measurable A`); `∫⁻` of a non-measurable function is the lower integral. The proof `omega_decomposition_holds` (NcSOmDecomp.lean:230-273) proves both inequalities through `exists_measurable_le_lintegral_eq`. The printed (i) said "for every measurable A ≥ 0", which is weaker. The weaker form does not cover its use in Step 2 of the proof of `res:P8.S5.R24.L5`, where `A(y_∞) = ∫ f(s(y_∞)h) dμ_{H_∞}(h)` is formed with an arbitrary section `s` ("the compatibility (b) holds for every section, with no measurability condition"). The printed (ii) referred to "the conventions of res:P8.S5.R24.L5", which are stated only after L8; Lean `OmFinVol` uses `ENNReal.ofReal (∏' v, (omAt …).toReal)`, which gives exactly these conventions.

Change: (i) now reads "for every function A from the archimedean tuples to [0,∞], measurable or not, …; here, as in the formalization, the integral of a non-negative function that is not measurable is its lower integral". (ii) now states the conventions itself. A remark `rem:P8.S5.R24.L8.ledger` (titled Ledger) after the proof says what the proof of (i) still has to cover: the passage from measurable `A` to arbitrary `A` by measurable minorants, in both directions.

Observation outside the scope of this batch: the setting paragraph of P8_S5_b (definitions of compatibility and of (A_∞)) also integrates `y ↦ ∫ f(s(y)h)` for arbitrary sections `s` without stating the lower-integral convention. The Lean definitions (`IsCompatT`, `SplitOm`) use `∫⁻`.

### P8.S6.R05.L9 (WRONG: ill-defined; corrected, proof unaffected)

The printed (b) asserted `1 ≤ D_b(t)` for every term `t` of `X_{u,u}`, but `D_b(t)` is defined only in the paragraph "Data of a term in the definite quotient" (line 305), after the lemma and only for relevant degenerate terms. Lean (`GlobalTheory.TypeAsm.PairsLab.norms_of_relevant`) proves `1 ≤ k2Del` and `1 ≤ DbL` for `t ∈ relSet Y u` under `KTwoHypotheses`, with `DbL D j δ = ∏ l ∈ (Icc 1 j).filter (δ l ≠ 0), Nloc … l (δ l)`. The filter `δ_l ≠ 0` is equivalent to `Δ_l ≠ 0`. The printed lemma, with the definition inlined, is a correctly proved stronger form: it holds for all terms by the frame condition (iii) and the unimodularity of the row lattice. Change: the definition `D_b(t) = ∏_{1≤l≤j(t), Δ_l(δ(t))≠0} Δ_l(δ(t))` is inlined in (b). The proof of (b) ("a product of positive integers by (a)") covers it as written.

### P10.S3.R12.L1 (DEVIATION; corrected, proof unaffected)

Lean `InfW` (OrdReadOf.lean:120-126) assumes `TanLe A P'`, where (FrobKill.lean:121-124)

```
TanLe A P := ∃ v₀, P _ v₀ ∧ Inf … v₀ ∧ ∀ v, P _ v → Inf … v → ∃ c, v.left = spMap (epsScale c) ≫ v₀.left
```

That is: `v0` is an infinitesimal point of H', and every infinitesimal κ[ε]-point of H' is a multiple of `v0`. It does not ask that every `c·v0` lie in H'. The printed (a) assumed that the infinitesimal points are *exactly* the `c·v0`, a stronger hypothesis and hence a weaker statement. Change: (a) now assumes TanLe's form. The proof of (a) uses only that the tangent maps form a space of dimension at most one. (b) still asserts the "exactly" form, which implies the new hypothesis and is proved in the paper (v0 and its multiples are killed by p^{e+1} and by 𝔲). Not changed: (b) restricts to N ≥ 3 prime to p, whereas `TanOne` allows any N. The paper defines objects of level N only for such N (P10.S3.R01), so this is not a fault.

## Remarks (no change made)

- P8.S5.R06.L2: the phrase "in the normalisation fixed in the formalization" in the definition of a standard character matches nothing in `VolStabAt`, which uses `IsCharAF` (continuous, unitary, trivial on F, non-trivial). The statement is true under either reading. The statement is unchanged since the earlier audit.
- Correctly proved stronger forms accepted as EXACT: R24.L8 (ii) (no Haar hypothesis), R06.L12 (i), R07.L1 (a), R07.L3 (constant 800), R07.L4 (C1 = 800·2^{5/2}), R14.L7 (b), S6.R05.L9 (all terms), S6.R11.L14 (second bound), P10.S4.R13.L1 (c) (arbitrary additive F).
