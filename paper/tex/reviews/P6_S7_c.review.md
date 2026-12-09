# Referee report: P6_S7_c (units P6.S7.R18, P6.S7.R19)

File reviewed: `paper/tex/sections/P6_S7_c.tex` (writer's draft, 659 lines), evidence `P6_S7_c.evidence.md`.
Build of the draft (`--name P6_S7_c_ref`): OK, 16 pages, 0 undefined control sequences, 41 undefined references (other chunks), 8 overfull boxes > 10pt.

## STATEMENT AUDIT

Every numbered result was checked against the first Lean root on its own `\Lean` line, and the predicates were unfolded in
`Development/AbelianVarietyTheory/Definitions/TwistedInnerProducts/IsRealFam.lean` (lines 18-427, read in full), `StepUnfold.lean`
(`IsFlipFin`, `UnfoldAt`), `RealLineOfPeriodsOnLine.lean` (`RealLine`), `FormulaAt.lean` (`Big`, `SumOKK`), `GridChoice.supp`,
`GridChoice.IsExpansion`, `GridChoice.SumOK`, `IsBiTheta`, `IsBiVac`, `IsBiSmooth`, `IsThetaFunO`, `IsFinComb`, `IsContAut`, `SuppAt`,
`IsIdemSum`, `IsIdemAt`, `locPl`, `RowRep.locAt`, `givenLevel` (inner vertices).

| id | first Lean root | verdict | what differed |
|---|---|---|---|
| R18.L1 | `GlobalTheory.T.definitePeriod_depends_on_productFunction` (`Big TensAt`) | EXACT | |
| R18.L2 | `GlobalTheory.T.rowTest_definitePeriod_change_of_measures` (`Big VolAt`) | EXACT | `Scales` has `s : Node → ℝ≥0`; positivity in "M = ςM'" is automatic for Haar M, M' |
| R18.L3 | `GlobalTheory.T.lastRow_unfolding_basicHypotheses` (`Big BasicAt`) | DEVIATION | (d): Lean assumes `IsFinComb (c.1 j)` only for `j < m`; the draft assumed "the column components of c" (all j ≥ 0) are finite combinations, a stronger hypothesis which the later applications (L11, Prop (iv)) cannot supply |
| R18.L4 | `GlobalTheory.T.representation_at_every_place` (`Big ∀ s, RepAt s`) | EXACT | |
| R18.L5 | `GlobalTheory.T.tiltedPoints_covered_by_representativeCells` (`Big ∀ s, CoverAt s`) | DEVIATION (special case) | Lean: any `h : Pts`; draft: h a point (h_j = 1 off I) |
| R18.L6 | `GlobalTheory.T.singleCosetOffTwistPlaces_largeDepth` (`Big OffAt`) | EXACT | |
| R18.L7 | `GlobalTheory.T.rowTest_support_families_staircase_cosets` (`Big OneAt`) | EXACT | |
| R18.L8 | `GlobalTheory.T.unfolded_vacua_real_up_to_twist_large_depth` (`Big VacAt`) | EXACT | |
| R18.L9 | `GlobalTheory.RowFlatAsm.flatAt_big` (`Big ∃ s, FlatAt s`) | EXACT | quantifier order ∃z ∀P,p ∃C ∀(τ,M,β,b,τ',c) ∃ζ checked |
| R18.L10 | `GlobalTheory.T.cell_masses_against_level_volumes_large_depth` (`Big ∀ s, WtAt s`) | EXACT | Lean gives `Scales M M' x` with x ≥ 0; the draft's "M = ςM'" (ς > 0, M, M' Haar) holds by L3(b), but the proof did not say so (minor, below) |
| R18.L11 | `GlobalTheory.T.periodReductionToFockVectors_large_depth` (`Big FockAt`) | EXACT | |
| R18 | listed first: `GlobalTheory.RowFlatAsm.flatAt_big` (this is L9's statement). R18 has no Lean declaration: it is the anonymous conjunction `⟨e, supp e …, rep e, val e … s⟩ : ∃ s, SuppOn s ∧ RepAt s ∧ ValAt s` in the proof of `GlobalTheory.RowUnfLast.twisted_theta_integral_unfolding` (lines 28-29), plus `OneAt` | EXACT (against the conjunction) | (i) = `RepAt`, (ii) = `SuppOn`, (iii) = `OneAt`, (iv) = `ValAt` under `∀ t a, SumOK`; ∃z before ∀ρ',μ' before ∀P,p before ∃σ checked; the notation σ(p,P) suppresses the (allowed) dependence on ρ', μ'. First-root mismatch: W7 note for the editors |
| R19 | `GlobalTheory.RowUnfLast.twisted_theta_integral_unfolding : ThetaLocalInputs → LiftsCuspidal → SumOKK → StepUnfold` | EXACT | `UnfoldAt` unfolded: ∀τ_i ∃σ,z ∀t (z_t ∈ xiVals t ∧ ∀a,τ (IsFlipFin) ∀M (M.Is t) ∀Mβ,τβ (terminal/expansion on supp) ∀y …); Lean's `∑ᶠ` over `supp` is a genuine finite sum under `SumOK.fin`, as the draft says |

Definitions of the setting paragraph (checked, not numbered): cell weight `cellWt` = μ'(K)/ρ'{r : b⁻¹rb ∈ K} = μ'(K)/ρ'(R^f ∩ bKb⁻¹)
(EXACT; the sketch of R14 has b⁻¹Kb, the draft follows Lean); `evT`, `biL`, `jPer`, `per`, `conAt` (zero at odd j and j ≥ m−1),
`tot`, `IsHaarDef`, `Scales`, `sProd`, `Good`, `IsRealFam`, `IsCombOf`, `IsCombs`, `combC`, `combR`, `IsTilt`, `sgnAt`, `IsFinOf`,
`IsRep`, `IsBase`, `IsRealPt`, `Stair`, `InCells`: EXACT. `HasLoc` ("has local matrices"): equivalent to the draft's wording given an
idempotent sum e of `locPl t` (`SuppAt e r` says (e+ē)(r−1) = r−1, and `infPart e = 0`), checked at statement level. Two Lean
totality artefacts were carried into the definitions (finding m3).

## FINDINGS (as found in the writer's draft)

### P6.S7.R18 (Proposition and lemmas L1-L11, Ledger): verdict **major**

**M2 (major, L3(d); consequences in L11 and Prop. (iv)).** Lean `BasicAt`, 6th clause, and `GlobalTheory.T.rowTest_heisenberg_combinations_joint_row_good`:
`∀ C, IsRealFam C → ∀ c : Combs, (∀ j, j < m → IsFinComb (c.1 j)) → Good (combC c C) (combR c)`. The draft required "the column
components of c are finite combinations" (all j ≥ 0). In L11's proof and in the proof of Prop. (iv) the draft then asserted "the
column components of c(d) are finite combinations", but c ∈ Cb(τ') constrains only the components that correspond to components of
d, i.e. j < m (Lean `IsCombs`: `∀ j : Fin m`; `valAt_of_steps` and `fockAt_of_steps` pass `fun j hj => ((hc d hd).1 ⟨j, hj⟩).1`).
As written the application is unjustified. The same mismatch is in (E9)(ii) (Lean `ColFock`: `∀ j, j < m → IsFinComb (c.1 j)`).
Fix: state L3(d) and (E9)(ii) with "c^col_j finite-adelic for every j < m", and say in both applications that this follows from the
definition of Cb(τ').

**M3 (major, L5 proof, step "z ∈ K_j").** The draft argued: an element with local matrices in GL(O_{E_w}) "stabilises Λ_{m,j} at the
places below Pl(t) (its matrix in a basis of the lattice is integral with integral inverse)". At the split place v below w this only
controls the w-component; the w̄-component stabilises the w̄-part of Λ_{m,j} only because Λ_{m,j} is self-dual (so the w̄-part is
the dual of the w-part) and g is unitary. Lean proves this step separately: `GlobalTheory.T.rowTest_mem_latticeStabilizer_of_localMatrices`
= `GlobalTheory.LatOfHasLoc.mem_latGrp_of_hasLoc` (proof-read: it uses `IsSelfDualC (Λ_{m,j})` and the product formula
`GlobalTheory.FunObj.LevRowSucc.prodLev_inf_UA` for the level group). Self-duality of the grid lattices is not stated anywhere in the
paper (grid datum, R08, is recorded at name level). Fix: add the statement to the ledger input (E3) with this entry point and cite
it; give the self-duality reason in one sentence.

**m1 (minor, L5 statement).** `CoverAt` quantifies over all `h : Pts` (no condition off I). The draft restricted to points. Fix: h any
family (h_j)_{0≤j≤m}.

**m3 (minor, Lean junk indices; fault (a)).** The draft indexed G_j, points, base points, kernel families, the arguments v and the
column components of combination systems by all j ≥ 0 (Lean `∀ j : ℕ`). V_{m,j} and V^top_j exist only for j ≤ m, so G_j for j > m,
S_j for j ≥ m and C_j for j ≥ m−1 are Lean junk. Only j ≤ m (points), j ≤ m−2 (kernels), j < m (arguments, combinations) enter.
Fix: restrict the ranges.

**m4 (minor, one phrase two meanings; fault (d)).** "Finite combination" meant both "finitely supported function" (σ, τ_i, τ', flip
data) and "finitely supported with support of zero archimedean component" (Lean `IsFinComb`, in L3(d) and Cb). Fix: call the latter
"finite-adelic".

**m5 (minor, cell weight).** "Numerator and denominator are Haar measures of compact open subgroups, hence finite and positive" was
asserted at the definition without reference. It needs K_j compact open in G_{j,f}, R^f_j closed and unimodular (splitting, R15(c))
and \cref{res:P6.S7.R14.L2}. Fix: cite them. (Lean has `.real` with x/0 = 0; with these facts no convention is needed.)

**m6 (minor, L10 proof and (E8)(ii)).** Lean `exists_scales` gives `Scales M M' x` with x ≥ 0 and `cell_mass` is stated for every x ≥ 0;
the draft's (E8)(ii) demanded ϑ > 0, and the proof did not justify that the scalars are positive (needed for "M = ςM'"). Fix: (E8)(ii)
with ϑ ≥ 0; positivity from L3(b) (Haar measures are non-zero).

**m7 (minor, L8 proof).** The existence of base points was attributed to (E6)(i) (`unfoldedVacuaAreRealDatum_largeDepth` = `VacReal`),
but it is the first clause of `VacTw` (`unfoldedVacua_differ_by_twist_values_largeDepth`), i.e. (E6)(ii). Fix: move it.

**m8 (minor, order).** The Ledger remark stood after L11 although L3 to L11 cite it. Fix: place it before the lemmas.

**m9 (minor, L1).** Compactness of the definite quotients was cited directly to Platonov-Rapinchuk instead of an Appendix A entry
(W3). Lean uses `GlobalTheory.definite_unitary_cocompact` (via finiteness of classes). Fix: cite Borel-Harish-Chandra through
\cref{res:A.6.3} (reduction theory). L1's proof route (multilinear form on a tensor product, injectivity of the map to product
functions) differs from Lean's direct induction (`row_van`, `jPer_van`, `biL_van`) but is valid: theta functions and bi-theta
functions form vector spaces (all conditions of `IsThetaFunO`, `IsBiTheta` are linear or "there is an open subgroup", stable under
intersection). Kept.

**m12 (minor, setting paragraph).** "Pl(t) carries an idempotent (used by the flip condition), so its places are split and no two are
conjugate" was asserted without reference; L4(a) needs it for every twist, flip datum or not. Lean: `GlobalTheory.FunObj.exists_idemSum_locPl'`
(twisted places split; places of a twist not self-conjugate; injectivity of w ↦ w|_{E^+}). Fix: add to the ledger (E2).

**m11 (minor, W7, for the editors; not repairable in this chunk).** The first name on R18's Lean line, `GlobalTheory.RowFlatAsm.flatAt_big`,
is the statement of L9; R18 itself has no Lean declaration (see the audit table). Kept as listed by the blueprint.

Correct as written (PROOF-READ against Lean): L1 conclusion step, L2 (`volAt_big`, `fd_int_scale`), L3(b) (`c3`, `c4`), L4
(`rep_at`, `loc_rep`, `locAt_lat`, `tilt_conj`, `mk_eq_of`; J_{w,j} = GL(O) at inner vertices by `givenLevel`), L5 modulo M3
(`cover_at`: the computation h_j = (r_jY)(α_jα_0)b_{β,j}(zκ_j) redone), L7 (`oneAt`), L8 (`vacAt_of`, including the empty case), L9
(`flatAt_of`: z_t = z^{(1)}_t(∏_l z_{t,2l})^{-1}, C_0 = κC^0_0, `evT_combC_smul`, `isExpansion_zero`; redone), L10 (`wtAt_big`,
`coef_prod`: Π(ς) = ∏_{j∈I}ς_{top_j}, interchange of finite products), L11 (`fockAt_of_steps`, `defPer_of_smul`: κ_0 and the
injectivity of Q ↦ (Q,P^row) redone), Prop. (ii) (`suppOn_of_cover`), Prop. (iv) (`valAt_of_steps`: cw·tot = (z^{(9)}z^{(11)})^{-1}∏coef·defTot(cσ_0) redone).

Ledger justification: E1 (entry points are short assemblies of lemmas not in the paper: `pairVec_cont`, `isThetaFunO_of_isThetaAt`,
`exists_isCombs`, `biTheta_of_vac`), E2 (`locAt_row` via `jacGrp_mem_symR`/`besGrp_mem_symR`), E3 (`lift_rowR`, 36 declarations),
E4 (`ShapeAt` 136, `VacTw` 33, `offAt_of_shape` 90 lines), E5 (24), E6 (13 + 33), E7 (220 + 188 + 33; contains both TRACING QUEUE
items, not reconstructed), E8 (19 + 114), E9 (34 + 35): each is a genuine input of 13 or more declarations or rests on such; none can
be reconstructed in a few lines from the paper's earlier results. The TRACING QUEUE of the unit (`flatTensor_pureTensor_eq_prod_contr`,
`PlaceChain.points`) remains untraced (inside E7).

### P6.S7.R19 (Unfolding step): verdict **major**

**M1 (major, Step 4: s_AA ≠ 0).** The draft justified s_AA ≠ 0 by "each local factor is a half-integral power of Nw > 1 (the
computation of the local scalar for the conductor of the local additive character)". No numbered result of the paper contains this
computation (R10a only defines s_AA = ∏ aa(w)). Lean: `GlobalTheory.FunObj.sAA_facts` (proof-read: product of positive reals) needs
`GlobalTheory.FunObj.aaScalar_eq_pow` (about 67 dominated declarations: `unfoldingTerm_coef_eq_residueCard_zpow`,
`originDatum_value_halfIntegerPow_placeAA`, `path_apow_pow`) and `hasConductor_psiAt_AA`. The division by s_AA in Step 4 is an essential
step. Fix: ledger input (E10) with these entry points, cited in Step 4.

**m2 (minor, notation; W6, C.1).** The letter t (fixed meaning in C.1, listed in macros.tex as never reused) denoted twists; the
preceding chunk (R13-R15) writes 𝔱, Ξ(𝔱), loc(𝔱), 𝔗, (TLI), (LC). Fix: rename t → 𝔱, Z_t → Ξ(𝔱), Pl(t) → loc(𝔱), Tw → 𝔗, and state
the hypotheses of R19 as (TLI) and (LC). (The Schwartz datum is kept as 𝒳, since Φ is the macro `\Pl`; for the editors.)

**m10 (minor, Step "Inputs").** "(these use the two global hypotheses)" referred to all four parts of R15; only R15(a), (b) assume
(TLI), (LC). Fix wording.

Correct as written (PROOF-READ: `unfoldAt_of`, `exists_lhs_eq`, `exists_mul_of_cellVan'`, `exists_mul_of_cellVan`,
`exists_mul_of_rel`, `exists_haar_family`, `sum_eq_mul_mul`, `mem_of_isRep`, `wt_eq`): Step 1 (`hdef`), Step 2 (`hval` with
e(p) = ⟨σ(p,P),ℓ⟩), Step 3 (the two-term relation lemma, redone; hypotheses of R14 matched one by one against `CellVan`, including
cell weights R^f ∩ bKb⁻¹ and distinct cells with A = G_∞), Step 4 apart from M1 (choice ⟨σ,ℓ⟩ = s_AA^{-1}∑τ_i(P)c_P, chain of
equalities redone).

## RULES W1-W12, density

W2/W7: the Lean lines are present, full names, first roots confirmed (R18: see m11). W3: M1, M3, m5, m9, m12 (unreferenced
assertions). W6: m2, m4. W10: no em dashes, British spelling, complete sentences. Density: research-paper level; L1's injectivity
paragraph and R19's two-term-relation lemma are short elementary arguments, kept; no textbook re-derivation to cut. L3, L6, L7 are
thin by design (ledger inputs), acceptable.

## BUILD

`build_section.py … --name P6_S7_c_ref`: OK, 16 pages, 0 undefined control sequences.

## REPAIR (done in place; see REVIEW RESPONSES in the evidence file)

All findings except m11 (editors) were repaired in `P6_S7_c.tex`; every changed statement and proof step was re-checked against the
Lean declarations named above. Build after repair under `--name P6_S7_c`: see the evidence file.
