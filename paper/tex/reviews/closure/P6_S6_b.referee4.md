# Referee 4 report: P6_S6_b (independent check of the third closing pass, 9 Dec 2026)

File: `E:/Riemann Hypothesis/paper/tex/sections/P6_S6_b.tex` (edited in place, CRLF kept: 1603 CRLF, 0 non-ASCII).
Backup of the file as received: `E:/Riemann Hypothesis/paper/tex/build/scratch_ref4_P6_S6_b/P6_S6_b.before_ref4.tex`.
Blind notes (written from `rhq.py` output before close reading): `E:/Riemann Hypothesis/paper/tex/build/scratch_ref4_P6_S6_b/blind_notes.md` (D2 in full; the other roots were recorded in the work log below and in the evidence file).
Edit scripts: `edits.py`, `fix1.py` in the same scratch directory.
Build: `python build_section.py .../P6_S6_b.tex --name P6_S6_b_ref4`: OK, 63 pages, 0 undefined control sequences, 0 multiply defined labels; every `\cref` target is in this file or in `label_index.tsv` except the pre-existing table label `tab:B3-recF`; all 14 Lean names added by this referee checked with `rhq.py sig`.

## STATEMENT AUDIT

Verdicts describe the file as received (before this referee's repair).

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P6.S6.R10b.D2 | GlobalTheory.Grid.GridPre | EXACT | Checked field by field: `PlaceDat`, `PlaceDat.Is` (13 fields), `IsGridPlaceAuxiliaryHeckeCharacter` (7), `Node`, `Node.Is`, `MeasDat.Is`, `ArrS(.Is)`, `ArrT(.Is, .IsAdj)`, `IsVacO`/`IsVacuum` (5 fields), `IsItW`/`Grid.IsIntw` (ne, bdd, 4 laws), `HermitianOrthogonalExtensionData(.Is)` (sum, not direct), `antiDiagonalSignGramMatrix`, `staircaseExtensionIdeal`, `Coset`, `cosetInd`, `IsCosetVec`, `GridSp`, `vert`, `Xp`, the 5 packages `IsSpaces`/`IsChars`/`IsArrows`/`IsMeas`/`IsData`; numbers `sLen`, `bigN`, `GapCond`, `gap`, `cen`, `rkV/rkP/rkX`, `GridData.a/mid/cloud/cloudHalf/blockM/blockMPlus/blockC/blockC'/parD/parPi/weightX/parX`, `extend 2 P.v` (so `v 2 = v_1`), `TPar.block`, `dualPar`, `shift`. All ranges, truncated subtractions and sign conventions (`true` = negated first space) agree. | none |
| res:P6.S6.R10b.L16 | GlobalTheory.T.contragredientThetaParams_addBlockArrow | EXACT | (a)-(d) are the four `contragredientThetaParams_*` statements under `Sizes`; "paired step" is `PairPar` as printed in res:P6.S9.R06.L15. | none |
| res:P6.S6.R10b.L17 | GlobalTheory.RealPlaceTheta.exists_record_theta_all | DEVIATION (true, weaker; one undefined term) | (b) renders `RulePar`/`Rule` without `pos : 1 ≤ p + q`, `pos' : 1 ≤ r + s`, `par : IsParam lam`, `par' : IsParam lam'` (only "strictly decreasing lists"), and (down) without the clause "`f Φ ≠ 0` at every unit joint harmonic, and `f` is the only intertwiner with that value". res:P6.S6.R10b.L20 uses exactly these omitted clauses (`s^++s^-≥1`, "regular Harish-Chandra parameters", entries in ½Z for `2c_S∈Z`) citing L17(b). (a) used the undefined term "admissible quadruple of either block type". | (b): added `s^++s^-≥1`, `t^++t^-≥1`, "are parameters (injective, strictly decreasing on each block, entries in ½Z, integral differences)", and the full uniqueness clause of (down); (a): "theta datum ... gapped (+-block case) or mirror-gapped (−-block case)" with its parameter `(α β | γ δ)`; proof (b) gained one sentence justifying the new clauses (Step 1 of the proof of res:P6.S3.R03.L3; non-emptiness and block length). |
| res:P6.S6.R10b.L20 | GlobalTheory.PairLift.RuleLift.exists_local | EXACT | Composite of `exists_local` (smoothness, `IsKAct`, `AbsIrr`, `LocKer`), `pairing_eq_zero` (AR1), `rulePar_of_pairPar`, `exists_record_theta_all`, `modelsAreCoverSeries_all`; matches the (AR1)/(AR2) paragraph (`IsLocPair`, `LocKer`, `KerLe`, `AbsIrr`). | none |
| res:P6.S6.R10b.L18 | GlobalTheory.GridJoin.exists_gridPre | DEVIATION (true, weaker) | Hypotheses and `Match = SpMatch ∧ ArrAgree` agree, but (i) exempted the whole node `Π_m` from the frame-permutation clause, whereas `NodeMatch.onb` holds for every node except `.top 0` (so `Π_m` is matched with the core node `m`). | (i) reworded: frames agree up to column permutation at every node, except at `X'_0` regarded as top node of column 0 (matched with core node `m`). |
| res:P6.S6.R10b.L19 | GlobalTheory.RightArrowCusp.lift_right_of_smooth | EXACT | (a) = `lift_right_of_smooth` (`LiftsSmooth`, `IsCuspOfType` unfolded); (b)(i)-(iii) = `ga_eq_of_match`, `isCuspTyped_testGrid_iff_sender_grid_conj`, `thetaKernel_downward_testGrid_eq_sender_grid`, `testGrid_measure_domain_downward_eq_sender` (Hida setting needed only for (i), (iii); stated for all of (b), harmless). | none |
| res:P6.S6.R10b.Ledger ([Note]) | none | EXACT | Accurate summary; each former item is on the page (after the repairs below). | none |
| res:P6.S6.R10b.Inputs | none | EXACT | Range `L4`–`L19` renders as all lemmas of the unit (L20 is numbered between L17 and L10). | none |
| res:P6.S6.R10b.AssemblyLedger | none | EXACT | Accurate. | none |
| res:P6.S6.R10c.L1 | GlobalTheory.FunObj.GridChoice.sumOK_classes | EXACT | (a)-(d) = `sumOK_classes` (`Interlace` = weak interlacing `aBr, bBr ≥ 0`, `SameShift` = equal `detShift` = last (minimum) entry); (e) = `gridKernelPairing_independent_of_expansion`. | none |
| res:P6.S6.R10c.L2 | GlobalTheory.FunObj.GridChoice.sumOK_flat_fin_ex | EXACT | (a)-(c) = `sumOK_flat_fin_ex` (+ `sumOK_ex`), (d) = `flatIntegrable_aaVac_of_conductor`. | none |
| res:P6.S6.R10c.L3 | GlobalTheory.RowTest.SumRat.vK_mem | EXACT | hypotheses `HidaSetting`, `ch.Is`, `ch.AtScale`, `ch.FieldOK`, `SumOK` for all `t a`. | none |
| res:P6.S6.R10c.L4 | GlobalTheory.T.square_convolution_estimate | EXACT | `Big`, the five hypotheses, (a) big kernel `IntegrableOn`, (b) `∃ z, zdeg z ≠ 0 ∧ IntegrableOn (translates z ...)`. | none |
| res:P6.S6.R10c.L5 | GlobalTheory.T.dominant_term_ne_zero | EXACT | depth `n w`, `IsNatDatum`, `HasFlip`, integral ≠ 0. | none |
| res:P6.S6.R10c.L6 | GlobalTheory.T.twist_row_lift_exists | DEVIATION (imprecise) | (a): `RowMatchS.ker` identifies `thetaKO (G'.X i 0).ω h g (fock f p)` with `kerA (.right i 0) (datum ρ Φ i) g h` (arguments exchanged); the statement said "equals" without the exchange. (b), (c) agree with `start_mem`, `transport_stepS`, `row_induction`, `isAutFun_transportS`, `besselPeriodCorank_converges_column` (`BplusConv`, `pairVec = ξ ∘ ext`). | (a): "evaluated at (g,h), equals the theta kernel ... evaluated at (h,g)". |
| res:P6.S6.R10c.L7 | ThetaProjectionIdempotent.CompanionTheory.Member.ThetaDownProjection.thDn_act | EXACT | (a) `thDn_act` (rapid decay + core), (b) `heckeProjector_idempotent_compositeLift` (core). | none |

Totals before repair: 16 audited, 13 EXACT, 3 DEVIATION, 0 WRONG, 0 NOT CHECKED.

Key Lean (pasted from `rhq.py`):
```
[structure] Rule  (CartFrSgn.lean)
    23| structure Rule (X : ProvA) {p q r s : ℕ} (lam : Ix p q → ℚ) (lam' : Ix r s → ℚ) : Prop where
    24|   pos : 1 ≤ p + q
    25|   pos' : 1 ≤ r + s
    26|   par : IsParam lam
    27|   par' : IsParam lam'
    28|   down : Formalism.MainNotions.SchurIrreducible.ARiiiDown X lam lam'
    29|   line : Formalism.MainNotions.SchurIrreducible.ARiiiLine X lam lam'
    30|   low : NoLow X p q lam'
[def] Formalism.BasicNotions.TH.IsParam  (Formalism/LocalRingCardinality/DataTheta.lean:382-385, dom=1)
   382| def IsParam {p q : ℕ} (lam : Ix p q → ℚ) : Prop :=
   383|   Function.Injective lam ∧ (∀ a b, posC a b → lam b < lam a) ∧
   384|   (∀ a, ∃ k : ℤ, 2 * lam a = k) ∧ (∀ a b, ∃ k : ℤ, lam a - lam b = k)
(ARiiiDown, SchurIrreducible.lean)
   309|     ∀ Φ, JointHW (X.fock p q r s) (blattner lam) (blattner lam') Φ → f Φ ≠ 0 ∧
   310|       ∀ f' : Pol p q r s →ₗ[ℂ] TensorProduct ℂ MM.M.V (X.ds r s lam').HK.V,
   311|         IsIntw (X.fock p q r s) MM.M (X.ds r s lam').HK f' → f' Φ = f Φ → f' = f
(NodeMatch, ExistsOrthogonalSumLatticeSameLatticedSpace.lean)
   333|   onb : X ≠ .top 0 → ∃ σ : D.what₂.Tau → Equiv.Perm (Fin (G'.V X).rank),
   334|     HEq (Formalism.IndefR.Links.onb N.M) fun τ => (W.onb X τ).submatrix id (σ τ)
(RowMatchS, IsAutFunTransportS.lean)
    30|   ker : ∀ (ρ : ch.G.RealVec) (Φ : ch.G.Datum) (i : Fin D.R.m), ∃ f,
    31|     GlobalTheory.Grid.IsFinVec R.ψ R.θ true (G'.V ((i : ℕ) + 1) 0) (G'.V i 0) f ∧ ∃ p,
    32|       HEq (fun h g => thetaKO (G'.X i 0).ω h g (GlobalTheory.Grid.fock R.ψ R.θ true (G'.V ((i : ℕ) + 1) 0) (G'.V i 0) f p))
    33|         (fun h g => ch.W.kerA (.right (i : ℕ) 0) (ch.W.datum ρ Φ i) g h)
```

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P6.S6.R10b.L16 | REPAIRED | minor | Step 1 concluded "(P^∨,P'^∨) satisfies the block relation of a paired step with exponents (c',c)"; `thetaPar_partner` concludes `ThetaPar t P (partner t b c c' P) c c'` (block relation of P, P' with exponents (c,c')). Step 2(a) did not say that all entries lie below the centre, which is what makes the partner reverse every sign (`gridDataAtRealPlace_neg_firstLowEnd_lt_cloud` in `pairPar_X`). Distances and sign changes in (a)-(d) re-derived from `parD`, `parPi`, `weightX`. | conclusion of Step 1 stated exactly; (a) adds "lies below c_τ(m−i) ... so the partner reverses every sign, inserting the block with sign −". |
| res:P6.S6.R10b.L17 | REPAIRED | minor (statement deviation above) | (a): L2 + Step 1 of res:P6.S3.R03.L3 + `no_thetaLift_discreteSeries_smaller_tower_member` (Fourth). (b): the four branches of `rulePar_of_pairPar` (direct: (R5), (R6) via `far`; reversed: `realThetaRule_exchange_pair_members` + Fourth). The `IsParam`/`pos` clauses come from `lowest_kTypes_jointShape_block_unitary` and the theta-data hypotheses. | one sentence added for the new clauses of (b). |
| res:P6.S6.R10b.L20 | REPAIRED (through L17) | major | The proof cites res:P6.S6.R10b.L17(b) for `s^++s^-≥1`, `t^++t^-≥1` and "regular Harish-Chandra parameters" (used for `2c_S∈Z`), which the printed L17(b) did not state (Lean `Rule.pos/pos'/par/par'`). Otherwise the argument (AR1 via the invariant-pairing module and (no lower occurrence); AR2 via the unitary image and (down)) follows `pairing_eq_zero`, `NoInvPairing.*`, `UImg.unitaryImage`, `coverKer_of_down`, `locKer_of_coverKer`. | L17(b) corrected; L20 text unchanged. |
| res:P6.S6.R10b.L10 | REPAIRED | minor | Step 1 asserted the paired step "by the definition of the oriented data" without the parameters and exponents; `cuspAlong_of_pairLifts` uses `exp_chi`, `exp_mu`, `hasInfExp_att`, and for (dn), (col) the conjugate Weil datum with exchanged splitting characters (`exists_conj_weilDatum_exchangedPair`). | Step 1 now lists the parameters (sign reversal for negated spaces, dual for conjugate models) and the exponent pairs of the five kinds. |
| res:P6.S6.R10b.L18 | REPAIRED | major | `exists_gridPre` dominates 306 declarations; the intertwiners (`exists_nonzero_real_intertwiner_grid_arrow` 47, `exists_downArrow_realIntertwiner_with_adjoint` 73, `exists_col_intertwiner` 27) were sketched as "apply (R4) via local intertwiners and tensor over τ" without saying where the construction (pairing with `I_τ`, contraction, bound, smoothness, non-vanishing) is carried out; Step 3 copied the place datum without saying why it is admissible (`exists_testGrid_from_levelChoiceGrid` takes `SplitsCompletely`, `q0 ≠ g k`, `q0 ≠ level primes`, `pg_under_inj` as hypotheses). | Step 4 now invokes the procedure of part (c) of the proof of res:P6.S3.R03 and states what it gives (laws, tensor-norm bound, It ≠ 0 of D2(c)(2)); Step 3 states the admissibility of the place datum with the four pointers. |
| res:P6.S6.R10b.L19 | SOUND | - | (a) and (b)(i)-(iii) follow the five Lean statements; (b)(iii) flag level / lattice stabiliser correct. | none |
| res:P6.S6.R10c.L1 | SOUND | minor | (c) "directly from the block definitions": re-derived the strict interlacing of `parD(m,m)` into `weightX(m)` (blocks C/C', M/M+, cloud/cloud', the a_l and the −b_l) and the shift n/2, (n−1)/2 to dominant weights; correct, kept as a routine verification with pointer `weights_top_grid` (34 decls). (e)(ii) matches `sum_smul_multilinear_eq_zero_of_prod_vanish` + `pairML`. | none |
| res:P6.S6.R10c.L2 | SOUND | minor | (a) "hence compactly supported" is a pointer (`hasCompactSupport_flatIntegrand`, 1 decl). Sizes of pointers ≤ 23. | none |
| res:P6.S6.R10c.L3 | SOUND | - | Steps 1-5 follow `vK_mem` (53 decls) with field-membership pointers of moderate size. | none |
| res:P6.S6.R10c.L4 | REPAIRED | minor | (b) used "ht(a(u))^0"; Theorem K (res:P4.S7.R18(a)) carries the factor qht(g)^N. Otherwise matches `small_convolution_exists_integrable_translates`. | "the factor qht(a(u))^0 is 1". |
| res:P6.S6.R10c.L5 | REPAIRED | major | Step 2(ii) asserted "the local big-route double zeta integral equals the local small-route zeta integral of Ψ, so right translation ... matches the image under R_f.p_v" with pointers to `pure_match` (74) and `flip_reach` (108). Two things were missing: the bridge (the zeta-integral criterion `hm.fin.zeta`/`hiff` of the local matching, printed as res:P4.S6.R06(b)) and the mechanism of the zeta identity (`zetaIntegral_leftTranslate_primitiveFrames`: the shell sum collapses to one GL_a(O)-coset of primitive frames). | Step 2(ii) rewritten: criterion p_v(φ)=p'_v(φ') ⇔ Z_v(ι_Aφ)=Z'_v(ι_Bφ') (res:P4.S6.R06(b), res:P4.S6.R07), choice of φ' and Ψ=ι_Bφ', N=c_0 blk(K_1,K_2), Ξ=κΨ(·N^T), Φ(w)=F^{-1}Ξ, core of the square flip = 𝒜Ξ, the collapse argument (primitive frames of a lattice with given row space = one GL_a(O_v)-coset of volume 1; 𝒜 transforms by ν(det g)^{-1}|det g|^{-|D|/2}), substitution Y↦YN^T, conclusion p_v(φ_3)=p_v(φ_v). |
| res:P6.S6.R10c.L6 | SOUND | - | (a) via L18 + `measCol_of_choice` + `kernel_row`; (b) `start_mem`, `transport_stepS`, `row_induction`, `isAutFun_transportS`; (c) compactness + boundedness on finite-volume domains (`BplusConv`). | none (statement fix above) |
| res:P6.S6.R10c.L7 | SOUND | - | (b) is exactly `heckeProjector_idempotent_compositeLift` (`e_Th`, `heckeProjector_fixes_heckeEigenVector`); (a) chain argument with pointers (largest 47: vacuum law, extends res:P6.S3.R04.L1(a)). | none |
| res:P6.S6.R10c | REPAIRED | minor | (a): `rowSum_of_hypotheses_alt` obtains `flatA` from `flatIntegrable_aaVac_of_conductor ch.W w (hasConductor_psiAt_AA ch.W w)`; the proof did not verify the conductor hypothesis of L2(d), nor that L1(e) applies to every μ (grid choice on `Set.univ`). (b)-(e) correct (c: product of two non-zero numbers; e: e_0 idempotence). | one sentence added to (a) with pointers `hasConductor_psiAt_AA`, `rowSum_of_hypotheses_alt`. |

Before repair: 14 proofs reviewed, 11 sound, 0 blockers, 3 majors (L20 via L17, L18, R10c.L5), 6 minors, 0 outlines. Repaired: 7 proofs edited (L16, L17, L10, L18, R10c.L4, R10c.L5, R10c).

Key Lean for the L5 repair (pasted):
```
[theorem] GlobalTheory.T.zetaIntegral_leftTranslate_primitiveFrames  (Development/AbelianVarietyTheory/Proofs/DivisorProofs/ZetaIntegralLeftTranslatePrimitiveFramesStatement.lean:20-27, dom=2)
    24|     bigF (haarVol (KO k (Fin a))) ϖ ν (fun Z => phiA μ σ ν ϖ n (diagLat c) Ψ (g₀.val * Z)) (X0 k σ * (invT h).val) *
    25|       (ν (gdet g₀) : ℂ) * apow (gdet g₀) ((Fintype.card C : ℂ) / 2) = fFun μ σ ν Ψ (X0 k σ * (invT h).val)
[def] GlobalTheory.SplitFlip.phiA
   802|   if IsPrimFrame (latA ϖ e Λ') X then fFun μ σ ν Ψ X else 0
(flip_reach_of)
    52|   obtain ⟨ιA, ιB, hA, hB, -, -, hiff⟩ := hm.fin.zeta ⟨v, hP⟩ hvT
    53|   obtain ⟨φ', hφ', e'⟩ : Rf.p v φ₀ ∈ (GlobalTheory.WeilM.SB _).map (Rf.p' v) := hm.fin.onto' v ▸ Submodule.mem_top
    70|   have e3 := (hiff φ₃ hφ₃ φ' hφ').2 (by rw [e1]; exact hbig)
(rowSum_of_hypotheses_alt)
    23|       flatA := fun w _ => flatIntegrable_aaVac_of_conductor ch.W w (hasConductor_psiAt_AA ch.W w)
```

## LEDGER REMARKS

- Remarks titled "Ledger" in the file: none before, none after. `res:P6.S6.R10b.Ledger` is a `[Note]` remark (label kept for cross-file references); its three items are now on the page: D2 (definition), L16 + L17 + L20 (Steps 1-3 of L10), L18 + L19 (realisation and transfer), after the repairs of L17 and L18 above.
- The deleted `res:P6.S6.R10c.Ledger` items (a)-(e) were checked: (a) L1 + L2 (with the PA conductor step added to R10c(a)), (b) L3, (c) L4 + L5 (L5 Step 2 repaired), (d) L6, (e) L7. All on the page; nothing restored.
- Inherited items resolved: 8 (R10b.Ledger (i)-(iii), R10c.Ledger (a)-(e)). Restored: 0.

## CHANGED BY THE REFEREE

res:P6.S6.R10b.L17
res:P6.S6.R10b.L18
res:P6.S6.R10c.L6

(Proof-only edits, statements unchanged: res:P6.S6.R10b.L16, res:P6.S6.R10b.L10, res:P6.S6.R10b.L18, res:P6.S6.R10c.L4, res:P6.S6.R10c.L5, res:P6.S6.R10c.)

## REQUESTS TO OTHER FILES

- `P6_S9_b.tex` (res:P6.S9.R06.L3 and its proof, around line 152-154) and `P6_S7_b.tex` (N13): they cite res:P6.S6.R10b.L17 / L20 / L10 "Step 3"; the added clauses of L17(b) are compatible (only additions). No change required.
- `P4_S6_b.tex`: none; res:P4.S6.R06(b) is now cited by res:P6.S6.R10c.L5.
- Pre-existing: `tab:B3-recF` (Appendix B table label) is not in `label_index.tsv`; the Appendix B file should define it or res:P6.S6.R10b.Inputs should drop the table reference.
