# Referee report: P7_S6_c (Part VII, Section 6, chunk 3 of 3)

Scope: sections/P7_S6_c.tex (evidence P7_S6_c.evidence.md), unit P7.S6.R15 (the only unit of the chunk), with the
writer's lemmas P7.S6.R15.L1 to L5, the Ledger remark and the comparison remark. Blueprint tag of the unit:
[Origin F | Mode prove | Evidence INF | Ready C | Split REQUIRED]; tracing queue `norm_bound_of_injective_stable` (91),
`twistedPointIntegral_of_TC_ok` (87). Findings below describe the writer's draft (before repair); every finding was then
repaired in place unless marked NOT REPAIRED (evidence file, section REVIEW RESPONSES). The draft is kept at
build/scratch_P7_S6_c_referee/P7_S6_c.draft.tex.

Completeness: the unit is present, labelled res:P7.S6.R15, with origin mark [F] and a Lean line; lemmas L1 to L5,
Ledger and comparison remark labelled; file order respected (L1 to L5 precede the theorem that uses them).
Build of the draft (name P7_S6_c_ref): OK, 15 pages, 0 undefined control sequences, 0 multiply defined labels,
0 overfull boxes > 10pt, 41 undefined references (other sections). After repair (name P7_S6_c): OK, 16 pages,
0 undefined control sequences, 0 multiply defined labels, 0 overfull boxes > 10pt, 58 undefined references (all to
other sections; every internal label resolves).

Tally (draft): blockers 0, majors 3 (F1, F2, F3), minors 11 (F4 to F14). Wrong statements: 1 (F1).

---------------------------------------------------------------------
## Root check

`GlobalTheory.T.period_entries_tie_and_level_valuations_at_built` (PROOF-READ: `first | exact six_rows_at_member_alt`):
for every slot system and every linkage of `BundleCondition`, six statements `Lg1 KPx (IsBuiltE S) (IsGoodE S) r_k`,
`Lg1 KP Q Q' r := ∃ R, LargeBaseCondition KP Q R ∧ r (sAnd Q' R)`. `six_rows_at_member_alt` (read): `hC` from
`goodTwistCores_over_trueColumns` (= `overCols_goodE`, read: `overCols_built` + `colView_of_built` + `OverCols.and_left`),
`hT := largeBaseProperty_true`, six suppliers `*_of_overCols`. The printed (viii) is this statement; (vii) is the
statement of the six suppliers (`∀ Q, OverCols Q → ∀ Bd Lk, Row Q Lk H_k`), all read. The six `H_k` were unfolded and
compared: `ReferenceChainEvaluationAdmissible`/`Conclusion6` (five clauses), `H_aPtTw`/`TwistedPointIntegral`,
`H_aPer0`/`PeriodClassSumWeyl` (with `vAdd = -log valuation`, `ur = ramIdx * _`, `vDG = padicValNat resChar DGam`),
`H_aPerTw`/`TwistedPeriodAdmissible`, `H_tie`/`RealPlaceSecondLayerConditions`/`ChiFin0`, and
`LevelPrimeColumnValuationsAtBundlePoints` (= P7.S6.R12 (c)). The statements of (i) to (v) match `Conclusion6`,
`lowerTieTwAt_integral` (all tuples), `periodAdmissible_of_integralPeriodRows` (stronger: no D_Γ, no V_0),
`twistedPeriodAdmissible_of_rowInt`, `colsTiedSym_chiFin0`; except F1.

---------------------------------------------------------------------
## P7.S6.R15.L1 (valuations of weighted class sums) - verdict: MINOR

Evidence. `PerRed.vAdd_nat` (proof read: n = p^k r, r coprime to p not in the prime, `vAdd_lpow`), `vAdd_card_le`,
`AdmPerTw.vAdd_dvd_le`, `WeightDegreeSizes.pair_add_ge` (ultrametric for the "y = 0 or" form). Statement and proof
correct.
Findings: F12 (textbook: v_w(n) = e_w v_p(n) for integers, five lines with a Bezout pair; compressed to two lines),
F8 (letters n, r, D, β: n and r are fixed letters, β clashes with β(τ), D with the point D(w,Z)). REPAIRED.

## P7.S6.R15.L2 (period rows from class decompositions) - verdict: MINOR

Evidence. `PerRed.admissiblePeriodZero_of_classPeriodDecomposition` (45 lines, read: `intro _hD u x hx F hFM _hFV`,
sum of `card⁻¹ * y c`, `vAdd_card_le` with `DGam_pos`, `Nat.card_pos`, `stabMap_inj`, `dvd_DGam`),
`PerRedU.perTwAt_of_perDecTw` (read; `card_stabilizer_dvd₂ hD` = `DGamDef.one` + `dvd_DGam` of the twisted chain),
`admissiblePeriodTwists_of_periodDecompositions`, `exists_muAt_of_usedT` (used ≠ μ0 ⇒ place tuple),
`PerDecTw` (definition, matches (CD1), (CD2)). Statement and proof correct; the abstract form of (CD1) in the base case
is a legitimate reorganisation (Lean's PerDec0 is phrased with tied forms).
Findings: F10 (L1 is applied with D = D_Γ(u), n_c = |Γ^P_c|; the hypotheses D_Γ(u) ≥ 1 and |Γ^P_c| ≥ 1 were not
stated; Lean uses `DGam_pos`, `Nat.card_pos`) REPAIRED; F8 (Γ_{m,til(c)} for the D16a notation Stab_m(til(c)); x for
the D18/D19 letter ξ) REPAIRED. Statement (b) said "if (D_Γ) holds and ..., the row holds" although the row is itself
the implication (D_Γ) ⇒ ...; reworded (part of F8).

## P7.S6.R15.L3 (integral class pieces from the row-value condition) - verdict: MAJOR

Evidence. `PairAtClass.pair_integral` (22 lines, read: `pairBDual ... (hx c)` gives integrality of `pairBK x_c y`;
`petersson_single_left/right`, `period_single`, `polOf_evV`, `map_pairB`, `PerIn.wt`), `PerDecAtRef.perDec0At_std`
(50 lines, read: `hZ.ref u G hG c`, `F.per` unfolded as `PerTie`, `hF.eW` standard identification, `Lsh_eq_N`),
`PerTwClose.perDecTwT_of_std` (read: `hR.tw u a F hF c`, `t.ptE.per`, `hS.2.2.eW`), `PerRedTw.perDecTw_of_at` (read:
decomposition `pcTw` defined on pt_C and separately off it), definitions `PerIn.per/ipP/rd/wt`, `RowInt`, `RowVal`,
`PerTie`. The computation of (CD1) from the definition of ⟨,⟩_Π (valid for all z, not only on pt_C) and of (CD2)
was redone and is correct; at points of column data `(D.fm u).ipP` and the period maps are definitionally those of
`I.perIn u a` (the proof terms of `perDec0At_std`, `perDecTwT_of_std` type-check with these identifications).

- F1 (major; wrong statement). The row-value condition was stated as ONE clause, "for every word u, every tuple μ,
  every F ∈ M̃_μ and every class c, rd((e^t_{u,μ})^{-1}F)(c) ∈ σ0(∇_c)". The formalization's condition
  `GlobalTheory.PerQ.RowInt` has two clauses: `ref` (μ0, with the BASE identification `eMt u : (mem u).P.Mt ≃ Amb μ0`)
  and `tw` (every tuple a, with `eMtTw u a`). `eMt` and `eMtTw u μ0` are independent fields of the point
  (ExistsSameData.lean:690 and :700; RowsRest fields `eMt0`, `eMtTw`; e.g. ExistsTrueColsRowInt.lean:65-66 builds rows data with
  `eMt0 := fun _ => W.eMtTw u0 mu0`, i.e. the base identification of every word u is set to the twisted one of the
  base word, so the two are not tied by any law). L3's (CD2) for μ = μ0 used (e^t_{u,μ0})^{-1}F, whereas L2 (a) (and
  P14.S4.D18) need (e^t_u)^{-1}F; so the claim of L3 at μ = μ0 is not the class decomposition L2 (a) requires, and
  (iii) did not follow from the stated hypothesis. Fix: two clauses (R0) [μ0, e^t_u] and (R1) [all μ, e^t_{u,μ}];
  in L3 write M(u,μ) and e^t(u,μ) = e^t_u (μ = μ0, base member forms) resp. e^t_{u,μ}; use (R0) in (iii), (R1) in (iv).
  REPAIRED (statements of L3, (iii), the column view in (vii), and the setting paragraph, which now says that e^t_u
  and e^t_{u,μ0} are separate data). P7.S6.R12 (c) already describes the column view with both clauses.
- F9 (minor). The identifications at D(w,Z) (period map, classes and stabilisers, point space, ⟨,⟩_P = ⟨,⟩_Π,
  L_pt = families in Δ_c, emb_pt) were asserted without reference; they are part of the construction of D(w,Z)
  (P14.S2.R31b (a), D16a) and definitional in Lean. Also the condition "j(G) ∈ pt_C" in the definition of a period tie
  is never used. Fix: cite the construction; drop the unused condition (noting the further Lean properties). REPAIRED.
- F8 (minor) j (fixed letter) for the period tie, f (fixed letter) for the character frame, b for elements of ∇_c,
  e for emb_pt(x). Renamed ϖ, 𝔣, γ, z_ξ. REPAIRED.

## P7.S6.R15.L4 (rational and integral point maps from integral coordinates) - verdict: MINOR

Evidence. `Pend` (all fields read; only `Pt_eq`, `lat_co`, `pt_co.mpr` used), `PendTw` (read),
`ArchimedeanSignatureMatching`/`IsBr` (first clause = (C4) after `delSq_wSh`, read), `IntSpan`, `blk` (read),
`blk_IntSpan`, `blk_IntSpan_of`, `Pt_loc`, `Pt_locT`, `PRat_of` (uses `exists_offT` only to get some place; `S_span`),
`Pt_integral` (`mem_of_forall_inLoc`, `inLoc_of_mem_locW`, `ptEmb_inj`), `cplx_of_place`, `cplx_rat`, `dense_embLL`,
`lowerTieTwAt_integral`, `emb_mem`, `emb_memT` (all proof-read). Statement and proof correct; the paper's choice of
the place over 2 in Step 3 is a legitimate simplification of `exists_offT`.
Findings: F12 (Step 4 re-derives the local-global principle for O_L-lattices, Step 5 the density of a non-real
embedding, in full textbook detail) compressed; F8 (β_τ clashes with the numbers β(τ) of D16a, which Ledger (3)
identifies with the operator norms of these very maps; r, f_τ, b_a, a: fixed letters; Pt^L for the D16a notation
Pt^{LL}; injectivity of emb_pt used without reference) REPAIRED (br_τ, α, h_τ, η_α, Pt^{\LL}, citation of D16a).

## P7.S6.R15.L5 (level characters of finite order) - verdict: MINOR

Evidence. `gLevH_chi_pow_eq_one_and_mem_range` (read: `chi_eq`, `Finset.prod_induction`, `finprod_induction`),
`chi_last_step_finite_order_symTie` (read: N = ∏ g_i(g_i−1), `lamM_eq`, `card_residue_field_totally_real_type_prime`),
`lamJ_mem_range_and_pow_eq_one` (read), `unipotent_type_character_finite_order` (read: N = g0 g1,
`level_character_no_blocks_pth_root_of_unity` = `lamJ_zero_blocks_mem_range_and_pow_eq_one`, read). The finitary
product matches Mathlib's `finprod`. Correct (the CRT splitting of a g(g−1)-th root is a correct alternative to Lean's
factor-by-factor argument). Findings: F8 (x ∈ U, N; renamed γ, 𝖭), F12 (first sentence compressed). REPAIRED.

## P7.S6.R15 (the six period and valuation rows at built points) - verdict: MAJOR

Statement. (i)-(vi) checked against the suppliers (see root check); (vii) against `*_of_overCols`, `Row0.row`,
`EvC`, `validForConstructedPointClasses_eventuallyWorkingClass`, `row_tie_of_overCols` (x0' = max(x0, x1+1));
(viii) against `Lg1`, `LargeBaseCondition`, `largeBaseProperty_true`, `overCols_goodE`. Correct except:
- F1 (major, see L3): hypothesis of (iii), (iv) and the column view used the one-clause row-value condition.
- F11 (minor): (vii)(5) quantified "for all x ≥ x0 and all i ∈ I(x)" over points D(x,i) that, for x ≤ x_F, exist
  only by the Lean totality convention (C.3 (c): points exist for x > x_F; C.1 item 6). Fix: "there is x0 > x_F",
  equivalent since x0 may be enlarged, with a sentence on the convention. REPAIRED.
- F13 (minor): (v) described the real ties from the Lean field names `cdScale`, `dsig`, `dsig_all`, `vol` only
  (INFERRED in the evidence, presented as fact). Fix: refer to their rendering in P14.S4.W11 (a). REPAIRED.
- F8 (minor): 𝖪_P is the generic base property of P14.S2.R30c (g); the root uses the specific `KPx` = 𝖪^x_P of
  P14.S2.R31a (a). The norm choice was named 𝗇𝖼𝗁 (the Lean variable `nch`; P14_S2_c uses 𝗇). The tied forms were
  called T_u, the macro \Tu of the level prime T_u used in (vi) of the same theorem. REPAIRED (𝖪^x_P, 𝗇, 𝖥_u).

Proof. (i) follows `formsMap_at_every_trueColumnMember` → `formsMap_of_symmetricComparison_lowerMap_finiteChar` →
`classMap_estimate_of_partial` (read), (ii) `twistedPointIntegral_of_TC_ok` (tracing-queue item, read) →
`lowerTieTwAt_integral`, (iii) `periodAdmissible_of_integralPeriodRows` → L3, L2 (a), (iv)
`twistedPeriodAdmissible_of_rowInt` → `perDecTwT_of_std`, `perDecTw_of_at`, `PerRedU.main`, (v) `colsTiedSym_chiFin0`
→ `formsTiedSym_chi_zero_finite`, (vi) P7.S6.R12, (vii), (viii) as above. The step computations (ψ(a)^{g} = 1,
χ(b)^{g−1} = 1 via |F_v| = g) were redone; correct.
- F2 (major; NOT REPAIRED: editors). Order (W3, W8). The proofs of (vii), (viii) use the LATER lemma P14.S2.R30d:
  the draft cited its item (2) and the lemma generally, and re-derived item (7) (evaluation on working classes) and
  item (8) (LB with the trivial slot) without saying so. The formal proof uses the Lean roots of P14.S2.R30d
  (`validForConstructedPointClasses_eventuallyWorkingClass`, `EvP.of_all`, `Row0.row`, `Row.imp`,
  `largeBaseProperty_true`), so P14.S2.R30d is a missing dependency of the unit and the order check fails at it.
  Partly repaired: the dependence is now explicit (citations of R30d (2), (4), (5), (7), (8); comparison remark (5);
  the re-derivation of (7) is replaced by the citation). Fix for the editors: move (vii), (viii) (and, as for
  P7.S6.R12 (c), the frame of L3) to Part XIV after P14.S2.R30d and P14.S4.O00a, add P14.S2.R30d to the deps, re-run
  the order check.
- F3 (major; NOT REPAIRED: ledger). The theorem is proved only modulo Ledger items (1) to (8) and (10): standard tied
  symmetric column forms (417 declarations), standard twisted columns (281), lower-map tie and branching-norm identity
  (statements read), integral coordinates at the base tuple (79), class-map properties (274; including the
  tracing-queue item `norm_bound_of_injective_stable` (91), read as a statement only, which W9 asks to be read),
  twisted coordinates (69), integral branching (78; identification with P5.S2.R28 unchecked), transported duality
  (18), transport at constructed points. These are legitimate ledger entries by size (W3) except as in F5 to F7, but
  the essential content of rows (i) to (v) rests on them.
- F4 (minor). Wrong cross-reference: the transport at constructed points is item (5) of res:P7.S6.R12.Ledger, not
  item (4) (Hecke and norm operators of step 0); in the proof of (vii), Ledger item (10) and the evidence. REPAIRED.
- F12 (minor, density). The proof of (vii) re-derived R30d (7) in a paragraph; replaced by the citation.

## Ledger remark res:P7.S6.R15.Ledger

Items (1) to (7), (10): justified as ledger entries (sizes and top-level reads checked; statements compared with the
use in the proof). Item (4) now records that (C4) comes from `ArchimedeanSignatureMatching` through the shift
invariance `delSq_wSh` (read).
- F5 (minor). Item (9) was not a gap: the writer had read both proofs (`trueCols_exists_primitiveRoots`,
  `colRoots_exists_primitiveRoots`), a two-line deduction from conditions of the definitions (an injective
  (Z/g_iZ)^× → LL^×; a non-trivial additive character of O_E/𝔓 with values in LL for a prime 𝔓 over g_i, from
  `vG_card`, `piG_norm`; `exists_isPrimitiveRoot_of_injective_character`, `exists_isPrimitiveRoot_of_addChar_ne_one`).
  Reconstruction printed in the proof ("Roots of unity and residue fields" (1)); item (9) now lists only the
  definitional inputs. REPAIRED.
- F6 (minor). Item (11): |F_v| = g_i is reconstructible: `card_kv` = `card_quotient_of_ncard` (proofs read) from the
  condition `g_split` (g_i has [E:Q] primes in O_E) and Σ e f = [E:Q]; the residue field of E^+ embeds into that of E.
  Printed in the proof (paragraph (2)); the shape of the characters is part of the definition of the levels (fields
  `chi_eq`, `lamM_eq`), and the step-zero case is the type parameter 0 of blocks (`lamJ_zero_blocks...`, read). The
  identity Σ e f = [E:Q] is classical and not in Appendix A (editors may add it). REPAIRED.
- F7 (minor). Item (8): the 32-line top level of `nabDelDual` (18 declarations) is readable and was read by the
  referee: local bases B of M_τ at the conjugate place, dual frames B' with B^H G B' = 1 (local bases of the
  hermitian duals, `isBasisAt_hdual`), localisation of transported lattices (`transportedLattice_localization_free_le_
  coefficientSpace`), standard Fock duality (`standard_weyl_lattices_fock_dual` = P5.S2.R23) and `dual_of_local`.
  The reduction is now described in the item; the two sub-lemmas (statements read) remain the gap. PARTLY REPAIRED.

## Comparison remark rem:P7.S6.R15.cmp

- F14 (minor). Item (2) said "the twisted rows are proved for all tuples"; for the period row it is all tuples μ ≠ μ0
  (`perDecTwT_of_std` takes `ha : a ≠ mu0`). Fixed; item (3) now records that the twisted decomposition of the
  formalization is defined separately off pt_C; item (5) (order) added. Also in F14: the setting paragraph introduced
  local notation (IntSpan_w, blk, val_w, Δ_Z, S^pt_w) that W6 asks to be proposed to the editors (listed in the
  evidence), and duplicated p_w, e_w, v_w, O_w, S_{i,w} of D16a (now cited). REPAIRED (proposal filed).

## Rules W1 to W12, density

No Lean identifier in a printed statement (only in Lean lines and in the Ledger remark); after repair the comparison
remark has none either. No forbidden phrases, no em dashes, British spelling, voice "the formalization". W6/C.1: see
F8 (fixed letters x, f, j, r, n, a, b, k reused; macro clash T_u); repaired except that x remains as the name of the
polynomial variables x_{ij} (said so in the setting) and as the scale in (vii). W3/W8: F2. W9: F3 (tracing item 91
statement-read). Density: L1, L4 Steps 4 and 5, L5 and the proof of (vii) contained textbook or re-derived material
(F12), compressed; L2, L3 and the proof of (i) are at research-paper density. No proof was found too thin, apart from
the ledger dependence (F3).

## Summary of severities (draft)

blockers 0; majors 3 (F1, F2, F3); minors 11 (F4 to F14). Wrong statements: 1 (F1). Units fully correct: 0 of 1.
Not repairable here: F2 (order; editors must move (vii), (viii) after P14.S2.R30d and add the dependency) and F3
(ledger items (1) to (8), (10); F7 partly).
