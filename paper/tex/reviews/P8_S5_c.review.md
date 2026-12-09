# Referee report on P8_S5_c (unit P8.S5.R06, split into L1-L11 + Proposition)

Referee: chunk P8_S5_c, role referee. Draft reviewed: sections/P8_S5_c.tex as delivered by the writer (343 lines).
Build of the draft: `build_section.py ... --name P8_S5_c_ref`: OK, 16 pages, 0 undefined control sequences, 0 multiply defined labels, 56 undefined references (other chunks), 70 overfull boxes (max 368pt, Lean lines without break points).

## Unit P8.S5.R06 -- verdict: MAJOR

The unit is present, labelled `res:P8.S5.R06`, origin mark [F], Lean line beginning with the first root `GlobalTheory.CarrierGap.theoremS_leaves_of_carrierG`, preceded by eleven lemmas `res:P8.S5.R06.L1`-`L11` (file order respected; every result cited is earlier in file order, P8.S5.R11 is used only as an unnamed hypothesis). The assembly (Proposition) matches the Lean proof of `theoremS_leaves_of_carrierG` (PROOF-READ by the referee) and the 19 conjuncts of `TheoremSClosedHypotheses` in the right order. The definition L1 matches `S3.MassData` (43 real fields, 14 functions), all derived quantities and the 13 predicates `Pos ... InIndices` and `PB.EnergyLink` exactly (checked field by field). The problems are in the lemma statements, in several delegations, and in completeness.

### Findings (as found in the writer's draft)

1. **[major] L2 statement omits the existence clauses of `VolStabAt`; M7 then uses one of them without proof.**
   Evidence: `Formalism.L2.SG.Volumes.VolStabAt` is a chain `AllSome ψ, AllSome μ, AllSome νX, AllSome μ', AllSome 𝓕, AllSome 𝓕'` with `AllSome P Q := (∃a, P a) ∧ ∀a, P a → Q a` (`GenusMassVolumes.AllSome`): it asserts the existence of a standard character, a Haar measure, a Siegel-Weil measure, a compatible Haar measure on the stabiliser, and fundamental domains of G(F) and of B(F). The text states only "for all given objects μ'(F')=μ(F)". `MassDataVolumesW.covol_eq_covolBy_w` (PROOF-READ) extracts both fundamental domains from `VolStabAt` to evaluate `covol`/`covolBy` (which are 0 when no fundamental domain exists); so (M7) and the positivity of v_B in (M1) need the existence of a fundamental domain of B(F) in B(A), which the printed L2 does not give. The last sentence of the proof attributes the existence of ψ, ν, μ' and F' to `PI.VolStabS.Assembly.exOmT_holds`, which only gives ν (`ExOmT`); the existence of μ' is `exStab_of_nu nuInv_holds nuFin_holds hN` with `hN : NuNeZero` from `nuNeZero_of_dens archPos_holds locPos_holds (densAA_of_open ...) qvSum_holds` (a real argument: non-vanishing of the orbit measure from positivity of local densities); the existence of F' is `exFDStab_holds` (discreteness, routine).
   Fix: restate L2 with (a) the existence clauses and (b) the equality; existence of ψ (`exChar_holds`), F (SW1), ν (`exOmT_holds`), F' (`exFDStab_holds`) delegated; existence of μ' a Ledger item (entry `PI.VolStabS.exStab_of_nu`, `PI.VolStabS.Assembly.volStabFromSW_of_nuNe`).

2. **[major] L2 Step 3 gives a wrong (and unproved) justification of the positive test function.**
   Evidence: `PI.VolStabS.posTest_of` (PROOF-READ): from `TestNear` (an admissible φ≥0 and a non-empty open U⊂G(A) with φ(gX0)>0 on U), if ∫φ dν=0 then φ=0 ν-a.e., and the compatibility identity applied to the indicator of U gives μ(U)=0, contradicting the positivity of Haar measure on non-empty open sets. The text instead asserts that "the local fibre integrals are then positive", which is not what the proof does and is itself a real statement (positivity of local densities) left unproved.
   Fix: replace Step 3 by the argument of `posTest_of`.

3. **[major] "Tied Hida setting" (L3) and "concretely tied" (L4) are defined incompletely.**
   Evidence: `SpectralTiesReal.STies` has, besides the bridge, completion, character, measure tie and measure compatibility named in L3, the fields `autTie` (`S.AutTie`: n=r, f, rd_E, signatures, Harish-Chandra parameters, discrete series, lowest types, g=g0g1, D_all, D*), `locCompat` (local ties `LocCompatX` at every finite place) and `hI` (local isomorphism for every finiteness datum). `RowsConc.ConcTie` has, besides the items listed in L4, `TFrameAt D` (1 ≤ Tr(w)·κ_S^{2ρ} for every word) and in `LevelSubgroupNormalized` the containments K_g⊂K_2 with χ_2=1 on K_g and K_2⊂K-set (not only 0<μ_f(K_2)<∞). The printed hypotheses are therefore weaker than the Lean ones.
   Fix: define a tied Hida setting as an archimedean tie datum of P8.S4.R07.L3(a) (which lists these compatibilities) and list all components of the concrete tie.

4. **[major] L4 (and L5, L6, L10(ii), items (17)-(19)) leave the auxiliary number s free; with s<0 relation (M1) is false.**
   Evidence: `PoincareAmplitudeLowerBounds.MassDataHypAll` (and `LinkAll`, `SplitAll`, `RowFormAllP`) quantify over local hermitian spaces `Lsp : LocSp` and uniformisers ϖ and evaluate the datum at s = `supDens Lsp δ ϖ u u' F0 R / ∏' p, alpD u u' p` and v_R = `vRdef`; (M1) contains `0 ≤ supdens`. The text says "auxiliary data as in L3", where s∈ℝ is arbitrary, and mentions the normalised supremal density only as "in the application".
   Fix: specify s = sd(V_•,δ,ϖ)/∏α_{D,p} in L4-L6, L10, items (17)-(19), with the local spaces of L7(iv) among the data; note that v_R and Q do not enter the datum (K_V is redefined as Σ/ρ_0 in `MassDataConc.bC`).

5. **[major] L6: wrong citations; the norm expansion is not proved where cited.**
   Evidence: P8.S2.R06 (sections/P8_S2_b.tex) has claims (i) χ_2=χ_Nχ_L, (ii) Γ(i,i)=Γ_1>0, (iii) a numerical inequality, (iv)-(v) Gelfand-Graev positivity, (vi) price, (vii) row orthogonality; its Ledger states that the norm expansion is not proved there (Lean `Formalism.L2.SG.RowsConc.normExpSatTied_holds`, used by `splitAll_holds`). L6 says "(ii), (iii), (iv) are P8.S2.R06 (i), (ii), (iii)". Also Γ_1>0 is derived from L5(i), whose hypotheses (non-degenerate X0, the D* hypothesis) are not among those of L6; it is part of the absolute convergence P8.S2.R04(iv).
   Fix: (ii) = the norm expansion of the formalization, recorded in the Ledger of P8.S2.R06 (cite `res:P8.S2.R06.Ledger`, add a Ledger item here); (iii) = P8.S2.R06 (v) and (ii); (iv) = P8.S2.R06 (vii); Γ_1>0 from P8.S2.R04(iv).

6. **[major] L7(i): real argument behind a routine pointer.**
   Evidence: `RealObj.InfCut.real_point_representative_exists` = `real_point_representative_diagonal` (PROOF-READ) rests on `PtRepPf.locMain`, i.e. `realize` (94 lines: explicit construction, from G_v(Z)>0, of vectors with prescribed pairings with the frame of u) and `dframe` (250 lines: construction of the diagonal frame). The sentence "a statement about the real points of the stabilisers" names neither what is constructed nor the method; P8_S5_b ledgers the same step (R24 Ledger item (6)).
   Fix: say what is constructed (at each infinite place an element of the real unitary group with prescribed pairing matrix Z, possible because G_v(Z)>0, then a diagonal frame by a rotation in the i_0-th frame vector) and file it in the Ledger.

7. **[major] L7(vi): real argument behind a routine pointer.**
   Evidence: `DataCut.rowLabelExists_holds = rowLabelExists_of ScalarEquivG_holds ScalarRepFree_holds`; `ScalarEquivG_holds = scalar_equiv_general` (dom 24) proves that scalar-relatedness is an equivalence relation on the lifts with G≠0, and `scalar_rep_free` (dom 60) that it does not depend on the representatives. The text asserts "Scalar-relatedness is an equivalence relation" without proof and calls the step "number its classes".
   Fix: name the two facts and file them in the Ledger; the numbering of classes stays a pointer.

8. **[major] L8: the local densities are misdescribed.**
   Evidence: `CntLocal.densP L δ ϖ T T' Z p = (L.H p).dens (ϖ p) (lattice₂ L p L0) (GaPlus M δ p T T' Z)`; `GaPlus` is `GaLoc` (the block matrix `Ga` with entries rescaled by φ(δ,p)_b·conj φ(δ,p)_a, φ = `frFac δ p a = ((δ_p)(u_p))^{-(ρ-a)}`, u_p = gpart(p)/g_S) at non-split places, and A*·GaLoc·A with A = (1, −q^{-1}; 0, q^{-1}) when the local model is split with parameter q; the lattice is the completion of the base lattice L_0 in the local space V_p. The text says "the local densities of the block matrix ... on the local lattices".
   Fix: state dens_p(Z) precisely.

9. **[major] L9: hypothesis on K misdescribed; right side undefined.**
   Evidence: `VolPin.VolumeOddGeneric`: ∀ r ∈ `Vanish.Rset t` (y ∈ N(u)_∞ with γ_t^{-1}yγ_t ∈ N(u')_∞), ∃! s ∈ `TermOp.ROinf t` (archimedean components of rational unipotent elements n ∈ N_Λ(F_u) with γ^{-1}nγ ∈ N_Λ'(F_{u'}), a discrete group) with s·r ∈ K. The text says "a left translate by the archimedean stabiliser of t". The right side is `PairVal.volIdx` = [Γ_int(w) : Γ_aut∩Γ_int(w)] / [Γ_aut : Γ_aut∩Γ_int(w)] (`relIndex`), printed as "the explicit index volume of the formalization".
   Fix: restate both.

10. **[major] L10: statement imprecise and with wrong hypotheses.**
    Evidence: `RowsSumC`, `DataInst.RowsSum`, `DataInst.rowVec`, `RowFormAllP`, `MassDataForm.RowFormC`, `MassDataForm.rowNorm` (all PROOF-READ by the referee). The printed statement leaves row_ρ', rowNorm, n_0(c), φ and Hyp_0 undefined (the last two are Lean names); (ii) omits the hypothesis `Formalism.BasicNotions.Ties D` (the point is tied); conversely "as in L4" imports the gap hypothesis, C≥0, Θ>0, which neither `RowsSumC` nor `RowFormAllP` assumes.
    Fix: define the row vector and row norm, cite P8.S4.R07.L3 for Hyp_0 and the cut-off vectors, state the exact hypotheses of each part.

11. **[major] Completeness: three Lean roots of the unit are not covered, and they are misfiled as a Ledger item.**
    Evidence: `GlobalTheory.T.unfolding_genus_weights_sum_to_mass` (dom 749), `GlobalTheory.T.rowWeights_localOrbits_sum_eq_genusMass` (dom 780), `GlobalTheory.FamilyNormRational.familyGroupSumFactorsRowWeightAmplitude` (dom 945) are in `lean_roots`; `rhx up` puts them under `UpperTheory.Lit.nonempty_hyps_definite_side_of_closed_bound`, i.e. on the main line of the final theorem, not on that of `theoremS_leaves_of_carrierG`. They are neither stated nor proved; Ledger item (L6) records them, but a Ledger item is for a real argument used and not explained.
    Fix: replace Ledger (L6) by an editorial remark; the three statements need their own statement pass (their statements involve some forty undefined notions) and an editorial decision on their unit. NOT REPAIRED here beyond the remark.

12. **[major] L3: the field K_gs is misdefined.**
    Evidence: `MassDataConc.CokernelCountConstant T = ∑' p, (gsPairs T).indicator (Re⟨op p.1, op p.2⟩)` with `gsPairs = {p | p.1, p.2 ∈ genSet, s0 = 1, scal}`: no same-row condition, whereas Σ = `SigOf T` uses `sc genSet` ⊂ `allPairs` (same row). The text says "the same sum of Re⟨a(t),a(t')⟩".
    Fix: drop the row condition in the definition of K_gs.

13. **[minor] L1: Lean totality not made explicit; the remark after L1 overstates.**
    Evidence: the derived quantities use real division (x/0=0); MassDataHyp includes Pos. `PB.MainRow` consumes the datum through `RowsInput D sd Vt c B`, `MassDataHyp B` and `EnergyLink B ...`, not "through these thirteen relations only"; (M5) is listed in neither group of the remark.
    Fix: one sentence on the convention; correct the remark.

14. **[minor] L5(ii) proof and the closing remark: wrong account of where the formula for scalar pairs gets content.**
    Evidence: (M2), (M3) hold by definition (K_V := Σ/ρ_0, n_0 := A/ρ_0 in `MassDataConc.bC`, `massDataOf`), as the remark after L1 itself says; they tie nothing. The content enters through the row form L10(ii), c_0c_0'K_V = n_0Σ rowNorm.
    Fix: rewrite both passages.

15. **[minor] L4 (M1): positivity of the covolumes and of C_dis asserted without reasons.**
    Evidence: `Pf.MassDataX.covolPosC_of` (PROOF-READ): v_{H,a}>0 (`covolH_pos`, from the measure tie), v_G = v_{H,a} (via L2), v_B = v_G, v_{N,a} = v_{N',a} = 1; `MassDataPos.cooOf_pos` from `haar_disintegration_real_holds` (P8.S5.R24.L7(a)). The pointer `massDataPosAll_of` is a top-level composition.
    Fix: give these sources.

16. **[minor] L4 (M8): an inferred description presented as fact.**
    Evidence: `MassDataLevelSSteps.LatAdapted`: K_f is the stabiliser of the union of three lattices adapted to the frame (in the span of the e_a, in the middle space, in the span of the f_a); the text asserts "Λ has a basis containing e_1,...,f_ρ", not read in the Lean.
    Fix: state what `LatAdapted` says.

17. **[minor] L4 (M5): the pointer is the assembly; the identity is `Pf.realObj_inNuX`.**
    Fix: add the pointer.

18. **[minor] L5, L6 inherit unnecessary hypotheses "as in L4"** (k bound, i_0=i_0', representatives, pinned ν_q, uniformisers, C≥0, Θ>0; for L6 also non-degenerate X0). `LinkAll`: u≠u', standing hypotheses, concrete tie, det Gram(X0)≠0, D* hypothesis; `SplitAll`: u≠u', standing hypotheses, concrete tie, g_0,g_1≥3.
    Fix: state the exact hypotheses.

19. **[minor] Proposition: (H2), (H4), items (17)-(19).**
    Evidence: `RowNGP`: `Hyp0` (defined in P8.S4.R07.L3(d)); `epsNG` uses the truncated natural subtraction k−2ρ−5; `pairSum` includes the factor Γ_1. `UniqGap` is for all k≥1, ρ≥0 (as (UG) of P8.S5.R24.L7), not only the point's ranks. `MassDataHypAll`, `LinkAll`, `SplitAll` do not assume `Ties D`; "for every tied point" adds a hypothesis.
    Fix accordingly.

20. **[minor] L7 notation and references.** κ denotes both the host constant in the pinned measure and the row label; "any 2ρ+2 of its vectors" should be "2ρ+2 pairwise orthogonal anisotropic vectors" (`exists_nondegenerate`, PROOF-READ); the notions "representatives exist" and "ν_q pinned" are those of P8.S4.R07.L3(e).

21. **[minor] Citations and format.** "Weil, Acta Math. 113 (1965), §§14-15" and "Gross, Algebraic modular forms, Prop. 1.4" are precise citations not verified (W3, W11); the computation of (M9) is shown, so the citation is not needed. L3 cites P6.S6.R43f for the Hida setting, defined in P6.S6.R43a. Lean lines without break points (70 overfull boxes). SW2 in the Lean has no restriction a≥1 (harmless, since L2 uses a≥1).

22. **[minor] L8 proof: inferred attribution presented as fact (W5).** "The identity of (ii) is then Siegel's mass formula ... combined with the local identity of P5.S3.R05" is the writer's reading of the statements (evidence file: INFERRED), printed as fact. Fix: mark it as a reading of the statements.

23. **[minor] Notation clashes (W6).** \mathcal T is the top set of the global notation (C.2, `\Top`) but is used for the system of terms; Σ denotes both the tied Hida setting and the scalar-pair sum of the datum. Fix: system of terms \mathfrak T_{u,u'} (as \mathfrak T_{u,u'} in P8.S2), tied setting \mathsf T (as in P8.S4.R07.L3).

24. **[minor] Forward references in statements.** L4 cites L7 for "point representative" and "pinned measures", L8 cites L7(iv) for the local spaces; these notions are defined in P8.S4.R07.L3(e) and (N7) before P8.S5.R03, which precede this unit. Fix: cite those.

### Per-lemma verdicts
- L1 (definition): correct up to finding 13 (minor).
- L2: major (1, 2, 21).
- L3: major (3, 12, 21).
- L4: major (4, 3, 15, 16, 17).
- L5: minor (14, 18) and the s of finding 4.
- L6: major (5, 18).
- L7: major (6, 7, 20).
- L8: major (8); its proof is a Ledger item, correctly marked.
- L9: major (9); proof is a Ledger item, correctly marked.
- L10: major (10); proof partly Ledger, correctly marked.
- L11: correct (statement checked against `FinX`, 10 fields; composition `finXC_of` read).
- Proposition: minor (19); assembly correct; completeness major (11).

### Repair (done by the referee in sections/P8_S5_c.tex)
All findings 1-10 and 12-24 repaired in place (details in the evidence file, section REVIEW RESPONSES); finding 11 only partly (the misfiled Ledger item became an editorial remark; the three roots are still not stated: they need a statement pass and an editorial decision). New Ledger items (L1)-(L4) record the real arguments that had been hidden behind pointers (existence of the compatible stabiliser measure, norm expansion, real point representatives, scalar equivalence). Final build `--name P8_S5_c`: OK, 22 pages, 0 undefined control sequences, 0 multiply defined labels, 85 undefined references (other chunks; the only labels not defined anywhere yet are res:A.5.4, res:P5.S2.R08a, res:P5.S3.R05, res:P5.S3.R08, already cited by the draft), 10 overfull boxes (max 88pt, the field table). All 143 Lean names in the file checked to exist with `rhq.py sig`.

### Pointers checked (sig, and proof or size)
All 28 `\LeanRef` names exist. Routine and stating what the sentence says: `sWeqOm_closed`, `unfold_holds` (idea written in the text), `massDataInputs_Y`, `inForm_bC`, `inMass_bC`, `inJacMod_bCF`, `inOrdinary_bC`, `inMassesAt_holds`, `inColumnsAt_holds`, `inIndicesAt_holds`, `sTypIdx_holds`, `Gam1TieC_holds`, `exists_typ`, `kpp_volume_at_instance`, `MassDataDstarX_holds`, `massDataY_tt`, `nuQPinExists_holds`, `nondegenerate_gram_tuple`, `locSpExists_holds`, `cExpl_pos'`, `inLevelSAt_holds` (idea written; inner description corrected, finding 16), `massDataPosAll_of` (composition; sources added, finding 15). Wrong or hiding a real argument: `exOmT_holds` used for μ', F' (finding 1), `posTest_holds` with a wrong description (finding 2), `real_point_representative_exists` (finding 6), `rowLabelExists_holds` (finding 7).
