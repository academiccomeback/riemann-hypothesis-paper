# Referee report: chunk P6_S6_d (units P6.S6.R27, R28, R29, R30, R32)

Files reviewed: `paper/tex/sections/P6_S6_d.tex` (draft of 23 Nov 2026, 00:33; backup in
`paper/tex/build/scratch_P6_S6_d_referee/P6_S6_d.orig.tex`) and its evidence file. All findings below describe the
writer's draft BEFORE repair. Lean read by the referee (sig and src): every first root below, plus
`GlobalTheory.SeeSaw.{Comm, Comm.Is, Tup, Tup.Is, Tup.perF, Tup.per, Tup.two, Tup.integrand, Tup.perT, Tup.LocFin, Tup.up,
Tup.dn, Tup.cTop, Tup.cBot, ValX, ValLastX, KerX, PerX, RdX, LawsX, TwoX, StepX, LastX, MainX, Iter2, trc}`
(file `Definitions/LatticeFrames/ValLastX.lean`, read in full), `PlaceLaws.lean` (lines 1-291, read in full),
`GlobalTheory.FinPl.{Pl, Lat, idAt, idOff, congGrp, grpAt, grpOff, Moves, InK, Vac, CombAt, BiVacAt, InBig, kap, lastBi}`,
`GlobalTheory.SeeSaw.{RapidVal, ValMove, PerSum, InCell, Comm.VolLast}`, `GlobalTheory.Unf.{DoubleStep, IsContAut}`,
`Formalism.L2.Theta.{Sobolev₂, SmoothVec, dRep, IsAutFun}`, `Formalism.IndefR.Mult.{DSModel, Mult, MultT, IsMultMap}`,
`GlobalTheory.Core.Mi.{ItSpans, SepCont, KVecP}`, and the proof bodies of `perF_rel_of_steps`, `sepCont_per_rTrans`,
`per_add_bound`, `eq_zero_of_sepCont`, `stepX_of_laws`, `perF_comb`, `VanMany.vanMany`, `VanMany.invsupp`, `lastX_of_laws`,
`mainX_of_lawsX`, `mainX_of_stepX_lastX`, `DoubleInd.up_ind`, `placeLaws_finiteIntegrals`, `ValFin.valX`, `ValFin.ctr_indep`,
`SeeSawLastValue.valLast`, `QuotZero.jac_haar_inv`; statements of `IsQuotIntL1.unique`, `QuotZero.left_and_zero`,
`VanMany.quot_lin`, `iteratedQuotientIntegral_finite_linearCombination`, `CellInt.quotInt_finiteCells`,
`quotientIntegral_vanish_of_commutingProduct`, `quotient_integral_vanish_of_iterated_finite_integrals`,
`unitaryAdelic_inf_fin_split_periods_unimodular`, `HandHom.hand_hom`, `RealTransSm.rTrans_eq_map`,
`ValMoveProof.valMove`, `perSum_all`, `rapidVal_of_cuspRapidDecay`, `locally_finite_of_tuple_conditions`,
`seeSaw_finiteIntegrals_doubleStep_value`, `seeSawLastTwoSteps_doubleLiftPeriod_value`, `FlatIndep.flat_indep`,
`SobUnif.unif_model`, `cuspFormMap_values_compact_sobolev_bound`, `besselGroup_quotient_fundamentalDomain_cocompact`,
`KFiniteDense.eq_zero_of_kFin`, `tprod_eq_zero_of_kFin_off`, `SkewGramHalfModule.ofAdj`.

Build of the draft: `build_section.py ... --name P6_S6_d_ref`: OK, 19 pages, 0 undefined control sequences, 57 undefined
references (other chunks), 21 overfull boxes (max 59pt).

## STATEMENT AUDIT

| id | first Lean root | verdict | what differed |
|---|---|---|---|
| res:P6.S6.R27.L1 | `GlobalTheory.T.besselPeriod_rightTranslate_sobolevSepContinuous` | DEVIATION | Lean hypothesis `IsInfFam θ` (the archimedean family of embeddings is admissible) not stated; "multiplicity space with level J and character χ" for arbitrary J, χ is not defined in P6.S3.R01 (which defines CC(stage)); "Bessel datum with core A" conflicts with R13, where the core is V_0 and the period integrates over U(H)(A); additive character written ψ_A (C.2: ψ is the primitive character; R13 uses 𝐞). |
| res:P6.S6.R27.L2 | `GlobalTheory.Core.Mi.eq_zero_of_sepCont` | EXACT | (separately Sobolev-continuous unfolds `SepCont`: the Lean ℓ is defined on the Hilbert space; extension from smooth vectors is linear algebra.) |
| res:P6.S6.R27 | `GlobalTheory.T.period_linear_relation_density_of_unfolding_steps` | EXACT (tags) | Content exact (unused Lean argument W dropped). The law tags (Com), (Tup) are not the names under which R25 defines the laws ((com), (tup)). |
| res:P6.S6.R28.L1 | `GlobalTheory.Grow.IsQuotIntL1.unique` (and (b) `VanMany.quot_lin`, `iteratedQuotientIntegral_finite_linearCombination`, (c) `CellInt.quotInt_finiteCells`, (d) `quotientIntegral_vanish_of_commutingProduct`) | EXACT | (c) drops the Lean hypothesis "μ_G right invariant"; the printed proof does not need it (μ_G(qK)=μ_G(K) by left invariance), so the printed statement is a correct strengthening. (d): inversion invariance of ρ follows from unimodularity of R (proved in the text). |
| res:P6.S6.R28.L2 | `GlobalTheory.T.quotient_integral_vanish_of_iterated_finite_integrals` | EXACT | drops "μ_1 right invariant" (not needed by the printed proof of L1(c)). |
| res:P6.S6.R28.L3 | `GlobalTheory.T.unitaryAdelic_inf_fin_split_periods_unimodular` | DEVIATION | special case: the Lean statement is for every hermitian space V, every hyperbolic decomposition (Jacobi group) and every orthogonal decomposition of its core (Bessel group), and includes "every Haar measure on U(V)(A)_f is right invariant"; the text states it only for the groups of the common data and omits the last clause. |
| res:P6.S6.R28.L4 | `GlobalTheory.SeeSaw.VanMany.invsupp` | EXACT (letters) | letter a used for the scalar of (i) and for the real element of (ii) in one statement (fault d). |
| res:P6.S6.R28.L5 | `GlobalTheory.ValMoveProof.valMove` | DEVIATION | (b) and (d) need `IsInfFam θ` (rTrans_eq_map, RapidVal); (c) needs "𝐞 standard" (`PerSum`); not stated in the lemma (only in the conventions paragraph, for ψ_A). |
| res:P6.S6.R28.L6 | `GlobalTheory.T.seeSaw_periods_linearRelations_doubleStep` | EXACT (tags) | as R27 (tags). |
| res:P6.S6.R28 | `GlobalTheory.T.seeSaw_doubleStep_linearRelations_periods` | EXACT (tags) | Lean hypotheses `ValMove D`, `PerSum D` dropped, legitimately: they are R28.L5 (a)-(c), proved (`valMove`, `perSum_all`). Tags as R27; "(Two) of R26" is not a name R26 defines. |
| res:P6.S6.R29 | `GlobalTheory.T.seeSaw_lastTwoSteps_transport_linear_relations` | EXACT (tags) | as R27 (tags). |
| res:P6.S6.R30 | `GlobalTheory.SeeSaw.mainX_of_lawsX` | EXACT (tags) | m=2h+2, c_Top(h+1), up_{h+1}, c_Bot, dn_{2h+1}∘io^Υ_{2h}, level h all as in `MainX`; tags as R27. |
| res:P6.S6.R32.L1 | `GlobalTheory.SeeSaw.VCom` (with `VCom.Is`, `VTup`, `PlaceLaws`, `Comm.VolLast`) | DEVIATION | (PL2) printed as a summary: omits that the tuple's own definite Weil-type operators κω_j, κω_{j+1} and ω^Υ_j are Weil data with prescribed splitting characters, the existential characters and line Weil data, and that L in the τ-clause is the line of B_{j,0}; (PL7, last clause) and (PL9) printed as "the analogue", but `QLast` has a different shape (equality of integrals over 𝓕_Υ, g entering through ω_j(g,1), no quotient integral); (PL10) "the character law of (Loc)" hides the Lean quantifier order ∀k ∃a ∀Ψ1 Ψ2; the kernel lst (PL5-PL7, PL9) is defined nowhere (R22 proves an identity, it defines no lst); "automorphic" (PL8, PL9) undefined; κ used for columns and for the volume factor κ_j(σ), τ for real places and for the matrices τ_j (fault d); range j+2(σ+1)+2=m and lattices of the vacua implicit in (PL3), (PL4). All other clauses checked EXACT against `VForm`, `OffLaw`, `GSupp`, `GValue`, `VacLaw`, `TLaw` (middle clause), `QLaw`, `CVEq`, `TopSph`, `VCom.Is`. |
| res:P6.S6.R32.L2 | `GlobalTheory.T.locally_finite_of_tuple_conditions` | EXACT (tags) | hypotheses (com), admissibility, (tup), PL1, PL3, PL4, PL10 = `c.Is, v.Is, t.Is, VForm, OffLaw, GSupp, QFin`. |
| res:P6.S6.R32.L3 | `GlobalTheory.T.seeSaw_finiteIntegrals_doubleStep_value` | EXACT (edge case) | Lean hypotheses `ContrLaw, FlatLaw, BiAct` discharged by R21, R16, the R26 input (stated in the proof of R32). The explicit kernel printed in the statement is formed with the steps of a tuple, hence undefined for 𝔖=∅ (Lean: C=0 there). |
| res:P6.S6.R32.L4 | `GlobalTheory.T.seeSawLastTwoSteps_doubleLiftPeriod_value` | EXACT (edge case) | as L3 (𝔖=∅; `LastLaw`, `SeeLast` = R23, R22). |
| res:P6.S6.R32 | `GlobalTheory.SeeSaw.placeLaws_finiteIntegrals` | EXACT | given R32.L1 (hypotheses c.Is, c.VolLast, v.Is, (tup), PlaceLaws all printed). |

## FINDINGS (before repair)

### Unit P6.S6.R27 (with R27.L1, R27.L2): verdict major (M5, M7), minors m1, m2, m4, m11
- M7 (major, statement). R27.L1 and R28.L5 use "a multiplicity space of M with level J and character χ (P6.S3.R01)" for
  arbitrary J ⊂ U(V)(A) and functions χ; P6.S3.R01 defines only the spaces CC(𝔰) of a stage. The Lean `MultT θ M J χ`
  (span of the `IsMultMap` maps: smooth automorphic, cuspidal, `T v (gk)=χ(k)T v g` for k∈J, real equivariance, Sobolev
  bound at each point) carries the standing hypothesis `IsInfFam θ`, which neither lemma states. Fix: define 𝓜(M,J,χ) in the
  conventions paragraph from `IsMultMap`, state that θ satisfies (C1) of P6.S3.R01 (part of (com): `Comm.Is.inf`), and say so
  in R27.L1 and R28.L5.
- M5 (major, all statements). Tags (Com), (Tup), (Loc), (Real), (Val), (ValLast), (Ker), (Per), (Rd), (Two), (Step), (Last)
  are not the names of R25 ((com), (tup), (loc), (RealEq), (ValX), (ValLastX), (KerX), (PerX), (RdX)); (Two) is the
  conclusion of R26 but R26 gives it no name. Fix: use R25's tags; define (TwoX), (StepX), (LastX) in the conventions.
- m1 (minor, notation). "Bessel datum ... with core A", G_A: in R13 the core is V_0 = H ⊥ L and P_B integrates over U(H)(A).
  Throughout the chunk the notation departs from R13/R25: ψ_A for 𝐞 (and ψ clashes with C.2), ψ_Bes for 𝐞_B, A_F/F, U(V)(F)
  for A, U(V)(E), T for Υ, rd_j for 𝗋_j (and `\rd` is the global root discriminant), B^ρ_j for B_{j,ρ}. Fix: harmonise.
- m2 (minor, letters). Ω (global CM period, C.2) reused for a compact set. Fix: rename.
- m4 (minor, proof). R27.L2, one place: the density of K-finite vectors in Sm(M_τ) is cited to "Wallach, RRG I, Ch. 1"
  without a theorem, and A.6.2 is invoked for the smoothness of K-finite vectors, which is part of the definition of a
  K-finite pure tensor (`KVecP` takes v in `M.Vec`). Route differs from the archive (`KFiniteDense.eq_zero_of_kFin`:
  analyticity of K-finite vectors, A.6.2). Fix: give the short Peter–Weyl argument; say in a remark that the formalization
  uses A.6.2 instead.
- R27.L1 proof checked against `sepCont_per_rTrans`, `per_add_bound`, `mult_bound`, `unif_model` (Banach–Steinhaus): correct.
  R27 proof checked against `perF_rel_of_steps`: correct.

### Unit P6.S6.R28 (with R28.L1-L6): verdict minor (after M5, M7), minors m3, m5, m6, m7, m11
- m3 (minor, statement and proof). R28.L3 is stated only for the groups of the common data (Lean: all V, all hyperbolic and
  orthogonal decompositions, plus right invariance of Haar measures on U(V)(A)_f). The unimodularity argument ("the unitary
  factor acts on Lie N with a modulus of absolute value 1") is asserted, not shown, and is not the archive's route
  (`jac_haar_inv`: closedness plus a cocompact lattice). Fix: state in the Lean generality; prove unimodularity from the
  compactness of the quotient by the rational points (a group with a lattice is unimodular), and the factor statement from
  the multiplicativity of modular functions.
- m5 (minor, proof). R28.L4: "hand^BF, hand^FB are integrals linear in their kernel arguments (R19)": by R13 (m) hand_BF is
  conjugate-linear in Ξ and hand_FB conjugate-linear in Y; the composite is linear in Φ_1 and Φ_2, which is what is used
  (`HandHom.hand_hom`). Fix wording and citation (R13 (m), R20).
- m6 (minor). R28.L2 proof, "Cells": "aq=raq_0k" reuses the fixed a for the existential real element. Fix: rename.
- m7 (minor). R28 proof: "the linearity of f ↦ e*f" is not what is used; what is used is that e*f is continuous automorphic
  (`perF_comb`, `besselPeriod_linear_and_translationCombination`). Fix.
- m11 (minor, W4). Proofs of R28.L1 (a), (c), (d), R28.L3 and the one-place step of R27.L2 are written for this exposition
  (Lean statements read, archive proofs not followed); this is not said in the text. Fix: one remark (for Appendix B.2).
- Checked: R28.L1 (a)-(d) proofs (Bruhat function, cell witness F=Σc_q^{-1}f(q)1_{qK}, Fubini on A×B) recomputed: correct.
  R28.L2 against `VanCore.vanish` (statement) and the printed argument: correct. R28.L4 against `invsupp`: correct.
  R28.L5 against `valMove`, `rTrans_eq_map`, `perSum_all`, `rapidVal_of_cuspRapidDecay`: correct. R28.L6 against `vanMany`:
  correct. R28 against `stepX_of_laws`: correct (including c_I(j)c_I(j+1) io_j io_{j+1} G(It_j(P_1,It_{j+1}(P_2,v''))) =
  ℓℓ G(v'') and the sum over y').

### Unit P6.S6.R29: verdict minor (after M5), minor m8
- m8 (minor). Proof: "rd_m(β,·,y')(ι(h,1))" has the column slot empty; should be 𝗋_m(β,ς',y').
- Checked against `lastX_of_laws` term by term (Σ_{y'} a(y')b(y') λ_i c_V c_K c_K c_P tail): correct. RapidVal is in the Lean
  statement but only continuity of F(w) is used (kept, as in Lean).

### Unit P6.S6.R30: verdict minor (after M5), minor m14
- m14 (minor). Proof item (3): "its descent hypothesis being supplied by R15": R20 as printed (chunk c) has no descent
  hypothesis. Fix wording (in the formalization the double-step law is derived from the descent of Weil data, R15).
- Induction checked against `mainX_of_stepX_lastX`, `up_ind`, `up_mem`: correct, including W_{k+1}=W_k c_V c_K c_K,
  ∏_{l<2k+2}c_I = (∏_{l<2k}c_I)c_I(2k)c_I(2k+1), dn_{2k+2}=dn_{2k}∘io_{2k}∘io_{2k+1}, c_Bot=∏_{l<m}c_I(l).

### Unit P6.S6.R32 (with R32.L1-L4): verdict major (M1-M4, M6), minors m2, m9, m10, m13
- M1 (major, statement). (PL2) is a summary; write out `WeilOK.mid`, `WeilOK.last`, `WeilOK.tau`.
- M2 (major, statement). (PL7) last clause and (PL9) printed as "the analogue"; write out `TLaw` (last) and `QLast`.
- M3 (major, statement). (PL10): state ∀k∈K^Q ∃ϰ≠0 ∀ vacua Ψ_1, Ψ_2 at Q (one scalar for all vacua).
- M4 (major, statement). lst undefined; define lst(Ψ_1,Ψ_2)(u,·) = (Ψ_2∘ε_0) ⊠ Ξ[u, κ_{τ_j}(·)] with Ξ = flat_BF(Ψ_1)
  (`Comm.lst`, `lastBi`, `kap`, `ofAdj`); define "automorphic" (`IsAutFun`: continuous, left U(E)-invariant, right invariant
  under an open subgroup of the finite-adelic group).
- M6 (major, proof). R32.L3 (i) and R32.L4: "for theta functions these [flattening maps] do not depend on the step (R16)":
  R16 does not state this. The Lean input is `GlobalTheory.T.theta_flatMap_indep_unfoldingStep` / `FlatIndep.flat_indep`
  (statement-read); it is the reason C is independent of the twist. Not in any ledger. R32.L2 likewise attributes the
  equivariance of the flattening map to R16 (the step is in the ledger R32.L2a but the text points to R16). Fix: cite the
  Lean input and enter it in the ledger; remove the attributions to R16.
- m9 (minor). R32.L3, L4: "If 𝔖=∅ there is nothing to prove": (ValX)/(ValLastX) still need a real kernel; take C=0. The
  list of inputs of the collapse in R32.L3 omits (PL1) (`seeSawDoubleStep_finiteIntegral_collapse_twistPlaces` takes `hF`).
- m10 (minor, ledger). R32.L2a lists (F1), (F2) as unreconstructed; they follow in two lines from the restricted product
  structure and from (W2) of R13 (c) with ⟨u,u'⟩=0 for u, u' supported at disjoint places. Fix: prove them in the text; keep
  (F3) and the flattening step in the ledger.
- m13 (minor). (PL3), (PL4): the range j+2(σ+1)+2=m and the lattices (N_j, N_{j+1}), (N_{j+1}, N_{j+2}) of the vacua are
  implicit; (PL1) "there is a≠0" uses a, which denotes real elements in the same item. Fix.
- m2 (minor). κ (columns) and κ_j(σ) (volume factor) in one definition; τ (real places) and τ_j (matrices). Fix: columns ς
  (as R25), volume factor ϖ_j(σ), scalars ϰ.
- Checked: (PL1), (PL3)-(PL6), (PL7) middle clause, (PL8), (PL11), (PL12) and the data and admissibility clauses of 𝔳, 𝔴
  against `PlaceLaws.lean`: exact. R32.L2 proof against `FirstCells.locFin` (character law via ϰ_xϰ_y; cells
  h_1=(rr_Gr_Q)a(qb)(b^{-1}k_Gk_Qκb), recomputed): correct. R32.L3 against `ValFin.valX`, R32.L4 against
  `SeeSawLastValue.valLast`: assembly correct; the four plus one ledger inputs are genuinely large (collapse: dominated
  subtree 68-69), the ledger entries R32.L3a, R32.L5 are justified.

### Rules W1-W12, density
- W6: see m1, m2 (and the conflicts listed); the index set of twists is 𝒯 in R25, which collides with the top set \Top of
  C.2; this chunk keeps 𝔖 and says so (editors: harmonise R25).
- W7: no Lean identifier in printed statements; Lean names appear in \Lean lines and in ledger remarks only.
- W10: British spelling, no em dashes; 21 overfull boxes (cosmetic).
- Density: appropriate. No textbook re-derivation to cut; R28.L1 (a), (d) are short measure-theoretic arguments for a
  non-textbook notion and stay. R28.L3's proof was too thin (m3).

### Completeness
All 5 units present in file order (R27, R28, R29, R30, R32), labelled res:<id>, with origin marks and \Lean lines whose first
name is the first Lean root of the unit; split lemmas labelled res:<id>.L<n>. Ledger remarks: R32.L2a (partly
reconstructible, m10), R32.L3a and R32.L5 (justified); the step-independence of flattening (M6) was missing from the ledger.

## REPAIR
Repaired in place by the referee; see the section "REVIEW RESPONSES" of the evidence file for the line-by-line responses and
the final build.

Final build after repair (name P6_S6_d): OK, 23 pages, 0 undefined control sequences, 67 undefined references (other chunks), 21 overfull boxes (max 50pt).
