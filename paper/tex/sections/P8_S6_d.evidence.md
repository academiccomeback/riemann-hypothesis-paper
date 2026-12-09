# Evidence for P8_S6_d (unit P8.S6.R12, Link S (assembly))

Output: `E:/Riemann Hypothesis/paper/tex/sections/P8_S6_d.tex`. Printed: Lemma P8.S6.R12.L1 (numerical form of Link S), Lemma P8.S6.R12.L2 (standing hypothesis under the proviso), Theorem P8.S6.R12 (a) assembly, (b) Siegel-Weil discharge of three hypotheses, Remark rem:P8.S6.R12.form, Remark rem:P8.S6.R12.ledger (Ledger).

## ROOT-CHECK (note of the unit)

- First Lean root `GlobalTheory.LocalRows.at_choice_alt` (dom 14220) is NOT the statement of Link S. PROOF-READ: under `SiegelWeilUnitaryConvergent`, for every class and raw selection σ, it proves `SelectionLpBound` (loop rows, via `loopRows_of_rowsFinDim_alt`, = P8.S5.R18), `SelectionOrderBound` (Theorem S along the selection, via `GlobalTheory.CarrierGap.offDiag`, dom 13631, = P8.S5.R26) and `H_hTF` (frame bound, via `bothRowsFromSiegelWeil_alt` → `ranksF_tFrame_closed_of_mass_ratio` → `ranks_and_frame_of_tied_class_alt`). Its large dominated cone is that of R18, R26 and the frame-bound chain. It is printed as part (b) of the theorem, in the general form its proof establishes (any twist selection T and spectral selection S with local ties on a class whose families have level primes of the right size); at_choice_alt is the instance for the selections induced by a raw selection of bundles (P14.S2.R30c, later), restricted to D3 3 𝒜. Stated in Remark (form) (2).
- The statement of Link S is `GlobalTheory.Top.link_alt_alt_bis` (PROOF-READ): Closed (D3 3 𝒜) (TuSize → LinkS Fm 3) under the hypotheses sel, selS, hWu, hRF, hTF, c30, hc30, sTy, sNG, sM, sLp, sO, h30, hInstR. Printed as part (a) with (H1)-(H8).

## Disagreements between sketch and Lean

1. The sketch ("for the families of the proof, with C0=3: there is x0 ...") omits that the Lean statement is a closedness statement on D3 3 𝒜, conditional on twelve hypotheses (the record fields hWu, hRF, hTF, c30/hc30, h30, sTy, sNG, sM, sLp, sO, hInstR, and the selection), and has the form TuSize → LinkS. Followed Lean. The explicit numbers η0 = b^{-6}, e0 = 2C0/Γ + 2e^{-kf log k}, η1 = e^{-c7 r f log r} agree with Lean (`linkS_concl`, `FrobeniusProjectedBounds.eF`); with C0 = 3, e0 = 6/Γ + 2e^{-kf log k}; on the main path c7 = c = 1/16 (`count_constants_of_siegelWeil`, STATEMENT/PROOF-READ at top).
2. "L.sc.L" of the census = L_x of the point's scale; for x > x_F it equals x^ε (`scL_eq`).
3. The first root (see ROOT-CHECK) is a different statement (three of the hypotheses), now part (b).

## STATEMENT PASS (Ready C)

Unfolded to notions of earlier units or standard mathematics:
- `LinkS`, `LinkS_at`, `hsDiagFull`, `SizeData₂.hsSq` (= hsNormSq of Kmat), `GamOf` → L_S(C0) of P3.S4.R19 (a).
- `Win Fm C0 x i` → proviso Pr_P(C0) = (Ch6) of P3.S4.R12.
- `AdmissibleBoundsFromSource.hyp` = `StandingNumericalData D C0 ∧ StandingHypotheses D L C' Cl Cg cb Cu cT CT ∧ 1 ≤ C0`; `Cnt.Hyp0` and `FrobeniusProjectedBounds.Hyp` are the same conjunction reordered → SH_P(C0; g) ("standing hypothesis of P8.S5.R11", the notation used by the P14 writers). Clauses used by name: (SH1) `8 * CGam ≤ C'`, (SH2) `C' * m^5 * f * L ≤ k` (first two clauses of `StandingHypotheses`), (SH3) the 10th clause of `StandingNumericalData` (`GamP^(-2) * Dstar / C0 ≤ duS u ≤ GamP^(-2) * Dstar * C0`), with `GamP` = Γ for every word (`gamOf_eq`, `GamP_eq`).
- `OwnEv Fm P` = ∃x0 ∀x≥x0 ∀i, P (sC' Fm) (sCl Fm) x i; `sC' = CkLow`, `sCl` = min(CfL, Cw, CDel, CCount, Ch0r, Cgap) (from `sCl_pos`, `sCl_le_CCount`, `sCl_le_Cgap`; consistent with P14_S4_g W19 notation) → "eventually (under SH)" with own constants C'_F, C_{l,F}.
- `StandingHypothesesWithConstants`, `ThmSOwn`, `CountOwn` → hypotheses (i), (ii), (iii) of L1.
- `Conclusion1` = (K1) `Kpp u u' = 0` (u≠u'), (K2) `‖Kpp u u‖² ≤ d_u xK`, xK = e^{-kf log k}, (K3) `‖Kmat − Kpp‖² ≤ (1+eta0) d_u d_u'/Dst`, eta0 = b^{-6}, (K4) `‖Kmat − Kpp − id‖² ≤ Gam d_u²/Dst`. `Kpp = KOf D.s u u' {t | Gterm t = 0 ∧ ¬isId t}` → degenerate part K''(u,u') over the terms of the Bessel datum (P3.S4.R01e (X3)).
- `adm7 c` = Hyp → |Dall − Dst| ≤ exp(−c·nR·fR·log nR)·Dst (nR = r, fR = f after unfolding in `linkS_concl`).
- `SSel`/`SSelF` (threshold + `STies` at points), `STies` (Hida setting X, adelic bridge iso, reduction datum Y, iso `hI : FinX Y → SIso D.s (sOf hF)`, additive character ψ, ties), `STiesRAlt` (column dictionary tr/into/bij/lev/colPin, `inst : X.B.I = instOf D`, good operator G, rowTie, `locTied`), `TwistSelection`/`TwistSelectionFunctions` (threshold + `RecTAlt` = tied theta data), `SelectionSpectralCondition` → "spectral selection", "twist selection", "S over T" (paragraph Selections).
- `STiesOK` (FinX, level subgroup normalised, neat K_u, WuDecay, integrability, LocTied, TFrameAt), `SelOK`, `ConcEv`, `ConcK` → "concentration tie of P8.S5.R18".
- `PX.TFrame Fm (CYL+1) (1/4) 3 (1/2) CTu 3` = OwnEv (Hyp0 → ∀w, 1 ≤ Tr w · kaS^{2 rS}); `Tr D u = T_u`; `kaS = ka / gg`, `ka = π / v`, `v = rd_E/2`, `gg = g0 g1` → (H3) with κ_S = 2π/(rd_E g0 g1), r_S = m/2 − 1.
- `TheoremSSelected Fm 3 s` → (H7) (‖(Y.tO u u').K0‖² ≤ (1 + (b^6)^{-1}) d_u d_u'/D*, for x > x_F, x ≥ x_S).
- `LoopRowS 3 𝒞 sel` → "loop-row property of P8.S5.R18" (not unfolded further here: it is the conclusion of R18; its clauses read: for every aF, closed: OwnEv, ∀ selected point, ∀u u', Cnt.Hyp(u,u') → ConcTie → AbsConv → RowBig ∧ RowNotScalar with epsL, ddC).
- `CountingConstants` (Cres, n0, A, Cb, C, c, cb); `CountAllPointsClass P Fm n0 A C c cb` = 0<c ∧ 0<cb ∧ ∀ points CountIdempotentsClass → (H4) "counting statement of P8.S6.R11".
- `TypeP`, `RowNGP`, `RowMainEqP` → (H5) by reference to the units whose first roots prove them (rowsPos_typeP, rowNGP_of_siegelWeil, rowMainEqP_of_siegelWeil; STATEMENT-READ).
- `WuDecayOfGap` → (H1) (P6.S6.R43e root); `RowsFinDim` → (H2) (P6.S6.R43c).
- `VolSigIndep`, `ClassItemsAt D rank(Y_0)` → (H8), wording aligned with P14_S4_f W03 (a), (b) (that writer read GenusMassAt, ClassFinAt, ClassMassAt; I read VolSigIndep and the conjunction ClassItemsAt only).
- `TuSize` → level primes of the right size (P3.S4.R12 (b)); `D3 3 𝒜 = Des (WithChN 𝒜) 3` → 𝒟_3(𝒞) = Des(𝒞^w, 3) of P3.S4.R12 (e) (identification WithChN 𝒜 = working class taken from P3.S4.R12 / P14 traces, not re-read).
- No Lean identifier remains in the printed statements.

## Lean declarations read

PROOF-READ (body read, text follows it):
- `GlobalTheory.Top.link_alt_alt_bis`, `GlobalTheory.LocalRows.at_choice_alt`, `GlobalTheory.LocalRows.sLp_sO_hTF_of_siegelWeil`, `GlobalTheory.LocalRows.lg1_sLp_sO_hTF` (file read).
- `Formalism.L2.SG.ThmSOwn.theoremS_transport_link_zero`, `theoremS_link_concrete`, `theoremS_link_of_evaluation`, `hypOwnE_kppDiagP`, `hypOwnL_diagP` (LinkSPos.lean 1-162).
- `Formalism.L2.SG.ThmSOwn.thmSOwn_of_clauses`, `hypOwnE_kppOff`, `hypOwnE_kppDiag`, `hypOwnE_diag`, `hypOwnS_off`, `selOK_of`, `sTiesOK_of`, `concEv_of_sel`, `closed_with`, `closed_of_th`, `linkS_concrete`, `linkS_selH`, `gap_hypothesis_of_hypotheses`, `kpp_zero`, `hsNormSq_Kpp`, `hsNormSq_off`, `hsNormSq_diag`, `conjE_*` (ThmSOwn.lean 37-966).
- `Formalism.MainNotions.S.linkS_of_standing_hypotheses`, `linkS_concl`, `diag_unproj`, `eF_nonneg_and_le_exp_neg`, `size_thresholds`, `linear_le_pow_eight_eventually`, `scL_eq`, `ev_y`, `logGam_ge`, `k_ge_of_hyp`, `five_le_k`, `one_le_f`, `k_le_r`, `gamOf_eq`, `hsNormSq_add_le`, `standing_hypotheses_hold_family`, `standing_hypotheses_of_bounds`, `data_conditions_of`, `tuWin_of`, `half_le_CTu`, `closed_of_large`, `link_thresholds_spec`, `linkThresholds` (StandingHypothesesHoldFamily.lean).
- `Formalism.L2.SG.ThmSOwn.countOwn_of_rowsPEv` (LinkSFinal.lean), `Formalism.MainNotions.S.CountE.admissibility_ten_of_rows_class`, `Formalism.L2.SG.ThmSOwn.rowsTiePT'_of`, `instTie_of_record`, `instTie_of_inst`, `one_le_qqI_of_inst`.
- `Formalism.L2.SG.ResidEvFree.residEv_free`, `residEv_closed_free`, `cycSplit`, `splitsE_g`.
- `GlobalTheory.bothRowsFromSiegelWeil_alt`, `GlobalTheory.T.ranksF_tFrame_closed_of_mass_ratio`, `GlobalTheory.ranks_and_frame_of_tied_class_alt`, `GlobalTheory.tFrame_of_ranksRow_three`, `Formalism.L2.SG.Pf.SzHypFam.hTF_of_ranks`, `Formalism.L2.SG.Pf.SzHypFam.tFrame_of_ranks` (one line), `GlobalTheory.exact_ranks_along_tied_family_alt` (assembly only; its inputs are the Ledger), `GlobalTheory.T.unitary_hyperplane_volumeRatio_siegelWeil`, `GlobalTheory.CountConstants.count_constants_of_siegelWeil` (top).

STATEMENT-READ:
- Definitions listed in the STATEMENT PASS; `GlobalTheory.LoopRowsByName.loopRows_of_rowsFinDim_alt`, `GlobalTheory.CarrierGap.offDiag`, `Formalism.L2.SG.RowsPos.kernel_diagonal_positive`, `Formalism.L2.SG.RowsPos.diagonal_positive_final`, `Formalism.L2.SG.Pf.finXC_of`, `Formalism.MainNotions.S.count_parameters_of_hyp`, `GlobalTheory.rowsPos_typeP`, `GlobalTheory.rowNGP_of_siegelWeil`, `GlobalTheory.rowMainEqP_of_siegelWeil`, `GlobalTheory.rowsFinDim_link`, `GlobalTheory.wuDecayOfGap`, `GlobalTheory.St.swxs_of_siegelWeil`, `Formalism.MainNotions.S.Bridge.kaS`, `Formalism.BasicNotions.Host.ka`, `Formalism.MainNotions.S.Tr`.

Census entry read: `audit_C10#C10-R40` (and neighbours C10-R33 to C10-R39).

## Route

Follows the Lean route: link_alt_alt_bis → theoremS_transport_link_zero (concentration → four HypOwn clauses → rows tie) → theoremS_link_concrete (closed_of_large with linkThresholds) → theoremS_link_of_evaluation → linkS_of_standing_hypotheses (+ countOwn_of_rowsPEv, standing_hypotheses_hold_family). In L1 the bound ‖A+B‖² ≤ 2‖A‖²+2‖B‖² is quoted (standard; Lean `hsNormSq_add_le`). Part (b) is printed in the generality of its proof (see ROOT-CHECK).

## Results used that are not in the unit's deps

P2.S4.R01b (rank conditions m ≥ 2, k ≥ m+3), P3.S4.R09 (family constants, tiers), P3.S4.R11 (calculus of closed properties), P3.S4.R12 (proviso (Ch6), level primes, designs), P3.S4.R19 (definition of L_S; named in the unit's note, not in deps; the deps entry P3.S4.R21 is the companion definition of design choices, while the clauses cited, (Ch6), level primes (b) and designs (e), are printed under P3.S4.R12 in P3_S4_b.tex, as P14 also cites them), P3.S4.R01e (Bessel datum (X3)), P5.S3.R14 (normalised Haar measures, in (H8)), P6.S6.R43a (Hida setting), P6.S6.R43e (decay; in Lean hWu), P8.S2.R01 (K_0, parts), P8.S5.R06.L2 (stabiliser volumes from A.5.4), A.5.4 (Siegel-Weil, convergent range). Standard reference: Washington, Introduction to Cyclotomic Fields, Thm 2.13 (decomposition law).
Deps of the blueprint not cited explicitly in the text (used only inside the cited units): P3.S1.R16, P3.S1.R07, P3.S1.R19, P5.S2.R08a, P5.S2.R11, P5.S2.R16, P5.S3.R03, P5.S3.R05, P5.S3.R08, P5.S3.R09, P6.S2.R02, P6.S2.R03, P6.S6.R43d, P8.S4.R21, P8.S4.R07, P8.S4.R31, P8.S5.R24, P8.S5.R06 (only its lemma L2), P8.S5.R14, A.4.3, A.6.8, A.8.5.

## DELEGATED TO THE FORMALIZATION (pointers of kind (c); 16)

1. `Formalism.MainNotions.S.size_thresholds` — PROOF-READ — two elementary inequalities for y ≥ Y0 (shown in the text).
2. `Formalism.L2.SG.ResidEvFree.residEv_free` — PROOF-READ — residual conditions at a point: decomposition law in cyclotomic fields and data of the host/point.
3. `Formalism.MainNotions.S.standing_hypotheses_of_bounds` — PROOF-READ — clause-by-clause check of the standing hypotheses from the parameter record and size data (elementary inequalities).
4. `Formalism.MainNotions.S.data_conditions_of` — PROOF-READ — standing numerical data from the record, the proviso and the level-prime properties.
5. `Formalism.L2.SG.ThmSOwn.gap_hypothesis_of_hypotheses` — PROOF-READ — k ≥ 1801 and HC gaps ≥ 16 r^19 from two clauses of SH (computation shown).
6. `Formalism.L2.SG.ThmSOwn.selOK_of` — PROOF-READ — assembly of the concentration tie from cited inputs (with `sTiesOK_of`).
7. `Formalism.L2.SG.ThmSOwn.hsNormSq_off` — PROOF-READ — transport of HS norms through the unitary isomorphism of Bessel data (off-diagonal).
8. `Formalism.L2.SG.ThmSOwn.hsNormSq_diag` — PROOF-READ — same, diagonal, with the identity cells.
9. `Formalism.L2.SG.ThmSOwn.hypOwnE_kppOff` — PROOF-READ — applying P8.S2.R05 (c) under SH and closing with thresholds.
10. `Formalism.L2.SG.ThmSOwn.hypOwnE_kppDiagP` — PROOF-READ — applying P8.S6.R05 under SH, transport, thresholds.
11. `Formalism.L2.SG.ThmSOwn.hypOwnS_off` — PROOF-READ — applying (H7), transport, thresholds.
12. `Formalism.L2.SG.ThmSOwn.hypOwnL_diagP` — PROOF-READ — applying P8.S6.R06 (b) and (H6), transport, thresholds.
13. `Formalism.L2.SG.ThmSOwn.rowsTiePT'_of` — PROOF-READ — packaging of the rows tie from the spectral ties.
14. `Formalism.L2.SG.ThmSOwn.instTie_of_record` — PROOF-READ — packaging of the instance tie (body = `instTie_of_inst`, an anonymous-constructor term).
15. `Formalism.L2.SG.ThmSOwn.countOwn_of_rowsPEv` — PROOF-READ — check that SH implies the counting hypotheses for large x (n0 ≤ k, log L ≤ cb k) and transfer through the rows tie.
16. `Formalism.MainNotions.S.link_thresholds_spec` — PROOF-READ — reading off the four threshold inequalities from largeness.

## Ledger entries (real arguments not reconstructed)

1. Frame bound from the convergent Siegel-Weil formula (Theorem (b)(ii)): (1) exact rank formulas of the points along a tied family — entry point `GlobalTheory.exact_ranks_along_tied_family_alt` (through `GlobalTheory.exact_ranks_of_record`, `GlobalTheory.ColClassNumber.classNumber_all`); (2) frame condition from the rank formulas and sizes for C', C_l ≥ 40 — entry point `Formalism.L2.SG.Pf.SzHypFam.tFrame_of_ranks` via `Formalism.MainNotions.BridgeLemma.level_frame_of_sizes`. Same gap as the Ledger of P14.S4.W20.L1 (later unit, which reproves the frame bound row with the same reduction).

## Notes for the editors

- Notation SH_P(C0; g), own constants C'_F, C_{l,F}, g_F follow P14_S4_g (W19); "standing hypothesis of P8.S5.R11" is cited for SH as there (P8.S5.R11 not yet written; its writer should define SH and the clauses (SH1)-(SH3) are its first two standing-hypothesis clauses and the proviso clause of the standing numerical data).
- The notions "spectral selection", "twist selection", "over" are recalled in a paragraph; P8.S5.R18/R26 (not yet written) should define spectral selections and the concentration tie; "twist selection" is otherwise defined only in P14.S3.R03 (later) — editors may want the definition moved to Part VIII.
- Forward references: none in statements or proofs (remark (form) (2) mentions "selection of bundles" without a cross-reference).

Page count reported by the harness: 6 pages (OK, 0 undefined control sequences, 0 overfull boxes; 56 undefined references to other sections, expected).

## REVIEW RESPONSES (referee pass, 2026-11-23; report: `E:/Riemann Hypothesis/paper/tex/reviews/P8_S6_d.review.md`)

- F1 (major, (b)(i) missing the ranks row of P8.S5.R18; Ledger scope): fixed. The proof of (b) now first derives the ranks row on cls (mass ratio from A.5.4 by P5.S3.R16, tied theta data of T, exact rank formulas = Ledger step (1); closed by P3.S4.R11 (iii), as in Lean `ranks_and_frame_of_tied_class_alt`, which uses `Closed.of_class`), then (i) P8.S5.R18 with this ranks row (Lean: `loopRows_of_rowsFinDim_alt` calls `(ranks_and_frame_of_tied_class_alt hUT 𝒞 hT).1`, PROOF-READ), (ii) frame from the rank formulas (Ledger step (2), threshold 40 via `hTF_of_ranks`/`closed_with`, PROOF-READ), (iii) as F2. The Ledger remark now states that step (1) is used in (b)(i), (ii), (iii). Lean line of the theorem extended by `loopRows_of_rowsFinDim_alt`, `CarrierGap.offDiag`, `ranks_and_frame_of_tied_class_alt`.
- F2 (minor, (b)(iii) cited P8.S5.R26): fixed; now cites P8.S5.R26.C1 with its hypotheses (SW) of P8.S5.R24 (from A.5.4, pointer `GlobalTheory.St.swxs_of_siegelWeil`, as in P8_S5_e), (FD) = P6.S6.R43c, (H2) = P8.S5.R11, (F1) local ties, (F2) ranks row, (F3) loop rows of (i). Matches the signature of `GlobalTheory.CarrierGap.offDiag` (SWXS, RowNGP, RowsFinDim, LocTied, RanksRow 3, LoopRowS).
- F3 (minor, Step 2 cited P8.S6.R06 (b) stated under A.5.4): fixed; sentence added that its proof uses A.5.4 only through P8.S6.R06 (a) and P8.S5.R11, i.e. (H5) (Lean `diagonal_positive_final : RowNGP → RowMainEqP → DiagLP`, sig read; P8_S6_b.tex proof of (b) read: (R3) is (a), (R4) is P8.S5.R11).
- F4 (minor, Step 1 cross-references): fixed; concentration tie "defined before P8.S5.R11"; normalisation "as in Step 1 of the proof of P8.S5.R26" (`level_subgroup_properties`), neatness "item (1) of rem:P8.S2.R04.ledger".
- F5 (minor, L2 residual conditions misattributed): fixed; rd_E ≥ 2 from P2.S1.R09 (c3) (4|A| = [E:Q] ≤ rd_E², |A| ≥ 1; Lean `root_discriminant_ge_two` uses `der.rd_sq_ge`), disc E = (disc E⁺)² is P2.S1.R08 (iv) (Lean `discriminant_eq_base_sq` = `der.discr_sq`); both PROOF-READ.
- F6 (minor, informal last sentence of (a)): fixed; replaced by a precise "Moreover" clause (witnessing thresholds; x_1; Pr(3); the three bounds with η0, e0, η1; c the entry of c30(c_out(F))), which is what Step 4 with L1 ("More precisely") proves.
- F7 (minor, notation): fixed; A_0 → α, Y_0 → y_0, Λ → log Γ written out; clause names (SH1)-(SH3) → (St1)-(St3) everywhere.
- F8 (minor, Ledger meta-text and cross-reference): fixed; "(... was read)" removed; step (2) identified with item (2) of rem:P8.S5.R26.ledger.

DELEGATED TO THE FORMALIZATION, added by the referee:
17. `GlobalTheory.St.swxs_of_siegelWeil` — PROOF-READ (one line: `siegelWeil_volumes` applied to the CM extension and the hermitian matrix of each Hida setting; `siegelWeil_volumes` STATEMENT-READ) — specialisation of the published theorem to the Hida settings; same pointer as in P8_S5_e.tex.

Recompiled with the harness under the name P8_S6_d: OK, 6 pages, 0 undefined control sequences, 0 overfull boxes, 69 undefined references to other sections (expected; new references to P2.S1.R08, P2.S1.R09, P8.S5.R24, P8.S5.R26.C1, rem:P8.S2.R04.ledger, rem:P8.S5.R26.ledger, all existing labels in other section files).


## CLOSURE (closing editor, job P8_S6_b+3, 2026-11-30)

Ledger remark `rem:P8.S6.R12.ledger`: deleted (0 remain).

1. Ranks row (exact rank formulas along a tied class): kind (1). Now \cref{res:P14.S4.W20.L1}(a), whose statement is the ranks row of P8.S5.R18 word for word (mid-volume identities with gamma_G and idx), under the hypothesis "volume ratio of P5.S3.R16 for normalised Haar measures" (from A.5.4 via P5.S3.R16) and a twist selection; same first Lean root `GlobalTheory.ranks_and_frame_of_tied_class_alt` (PROOF-READ). Also read: `GlobalTheory.exact_ranks_along_tied_family_alt` PROOF-READ, `GlobalTheory.exact_ranks_of_record` PROOF-READ (top level). Note: the proof of P14.S4.W20.L1 itself carries a Ledger (res:P14.S4.W20.L1.ledger) for the derivation of the rank formulas; the gap now lives in one place.
2. Frame condition from the rank formulas (C', C_l >= 40): kind (1). Now \cref{res:P14.S4.W20.L1}(b) (frame bound closed on the class).
B-item. Step 1 cited "item (1) of rem:P8.S2.R04.ledger, not reconstructed there" for the neatness of K_u. Rewritten as a cross-reference to the proof of \cref{res:P8.S2.R04.L3}(ii), where neatness is used and justified; no status claim about another file. Lean read for orientation: `Formalism.L2.SG.PoincareInHH.Cut.neatKu_of_gamUnipKu` PROOF-READ, `latOfLattice_holds` PROOF-READ, `gamUnipKu_holds` STATEMENT-READ (dom 74).

### Editors' items
- "SH defined in P8.S5.R11": applied already (the notation paragraph cites the standing hypothesis of \cref{res:P8.S5.R11}); nothing to change.
- "spectral selections in P8.S5.R18/R26": applied already (cited in the Selections paragraph).
- "twist selection defined only in P14.S3.R03; move?": dismissed (organisational, blueprint-level; the definition is recalled in place in the Selections paragraph).
- "Forward references: none": no action.

No new pointers of kind (c).

Harness after closure (`--name P8_S6_d_close`): OK, 6 pages, 0 undefined control sequences, 0 overfull boxes.

## EDITORIAL, 2 DEC 2026

- No Appendix A entries for this file.
- Requests. FROM P8_S2_a: applied: Step~1 of the proof of `res:P8.S6.R12` cites `res:P14.S2.R23.L5` for the neatness of the levels K_u (hypothesis (K) part of the level conditions), as the proof of `res:P8.S2.R04.L3`~(ii) does. FROM P8_S5_h: obsolete (the file no longer cites `rem:P8.S5.R26.ledger`).
- No printed statement changed.
Build `--name P8_S6_d_ed2`: OK, 6 pages, 0 undefined control sequences, 0 multiply defined labels; every \cref target of the file exists in some section file (checked by script).
