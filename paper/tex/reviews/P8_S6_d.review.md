# Referee report: P8_S6_d (unit P8.S6.R12, Link S (assembly); lemmas P8.S6.R12.L1, P8.S6.R12.L2)

Files: `E:/Riemann Hypothesis/paper/tex/sections/P8_S6_d.tex`, evidence `P8_S6_d.evidence.md`.
Build (before repair): `build_section.py ... --name P8_S6_d_ref`: OK, 6 pages, 0 undefined control sequences, 0 overfull boxes, 56 undefined references to other sections (expected).

## Verdict per result

| result | verdict |
|---|---|
| Lemma P8.S6.R12.L1 (Link S from the kernel bounds and the count) | correct (minor: notation) |
| Lemma P8.S6.R12.L2 (standing hypothesis under the proviso) | minor |
| Theorem P8.S6.R12 (a) | minor |
| Theorem P8.S6.R12 (b) | major |
| Remarks (form), (Ledger) | minor |

Overall: **major** (one major finding, seven minor findings, no blocker).

## What was checked against the Lean

- Statement (a) = `GlobalTheory.Top.link_alt_alt_bis` (PROOF-READ): hypotheses sel, selS (`SelectionSpectralCondition` = `STiesRAlt` over the twist data, same threshold), hWu (`WuDecayOfGap`), hRF (`RowsFinDim`), hTF (`Closed (D3 3 𝒜) (PX.TFrame … 3)`, with `TFrame` = OwnEv(`Cnt.Hyp0` → ∀w, 1 ≤ Tr w · kaS^{2 rS}), `kaS = (π/v)/(g0 g1)`, `v = rd_E/2`), c30/hc30, sTy/sNG/sM, sLp (`LoopRowS 3`), sO (`TheoremSSelected`: the norm is that of `PackageTie.HS`, i.e. Hilbert-Schmidt), h30 (`CountAllPointsClass`, includes 0<c, 0<cb), hInstR (`VolSigIndep ∧ ClassItemsAt (rank Y_0)`, with `ClassItemsAt = GenusMassAt ∧ ClassFinAt ∧ ClassMassAt`, all read). Conclusion `Closed (D3 3 𝒜) (TuSize → LinkS Fm 3)`; `D3 3 𝒜 = Des (WithChN 𝒜) 3` and `Des` contains `TuSize` (read), so the derived "LS(3) is closed on D" is correct. (H1)-(H8) match the Lean hypotheses one for one.
- L1 = `linkS_of_standing_hypotheses` + `linkS_concl` + `diag_unproj` + `eF_nonneg_and_le_exp_neg` + `size_thresholds` (all PROOF-READ). `eF = 2C0/Gam + 2 exp(-k f log k)`, `eta0 = b^{-6}`, `xK = exp(-k f log k)`, `Kpp = KOf D.s u u' {t | Gterm t = 0 ∧ ¬isId t}` (tsum, hence the convention "0 if not unconditionally summable"), `Conclusion1` = (K1)-(K4). Every computation of the proof redone: (A), (B), the decomposition for (S-diag) (2(C0/Γ)d_u + 2e^{-kf log k}d_u = e0 d_u), the sizes (k ≥ 8 log Γ, kf log k ≥ k, rf log r ≥ k, log 5 ≥ 1), sqrt(e0) ≤ e^{-y}. All correct.
- L2 = `standing_hypotheses_hold_family` (PROOF-READ), `ResidualStandingConditions = 8CGam ≤ CkLow ∧ TuSize ∧ ResidEv`, `residEv_free` (x0 = 0, every family), `standing_hypotheses_of_bounds` (76 lines, clause-by-clause inequalities with sublemmas of 14-45 lines; routine), `data_conditions_of`, `tuWin_of`; x4 with x^{ε/100} ≥ max(2C_l, 2, 500/ε) matches. Statement correct (ResidEv dropped because it always holds; proved in the proof).
- Proof of (a): `theoremS_transport_link_zero`, `theoremS_link_concrete`, `theoremS_link_of_evaluation`, `selOK_of`, `sTiesOK_of`, `concEv_of_sel`, `closed_with`, `hypOwnE_kppOff`, `hypOwnE_kppDiagP`, `hypOwnS_off`, `hypOwnL_diagP`, `kpp_zero`, `hsNormSq_off`, `hsNormSq_diag`, `gap_hypothesis_of_hypotheses`, `countOwn_of_rowsPEv`, `count_parameters_of_hyp` (sig), `rowsTiePT'_of`, `instTie_of_record`, `one_le_qqI_of_inst`, `link_thresholds_spec`, `linkThresholds`, `closed_of_large` (all read). Thresholds 29 (gap), 16 suffices for C_l (Lean lemma needs only 16 ≤ Cl), C_l > 2 (diagonal counting hypothesis), C_l ≥ max(2,2C), C' ≥ 8C_Γ, C_Γ ≥ 1 all confirmed.
- Proof of (b): `GlobalTheory.LocalRows.at_choice_alt` (PROOF-READ), `loopRows_of_rowsFinDim_alt` (PROOF-READ: it calls `ranks_and_frame_of_tied_class_alt hUT 𝒞 hT).1`, the ranks row), `GlobalTheory.CarrierGap.offDiag` (sig: needs SWXS, RowNGP, RowsFinDim, local ties, `RanksRow 3 𝒞`, `LoopRowS`), `bothRowsFromSiegelWeil_alt`, `ranksF_tFrame_closed_of_mass_ratio`, `ranks_and_frame_of_tied_class_alt`, `tFrame_of_ranksRow_three`, `hTF_of_ranks` (threshold 40 via `closed_with`), `tFrame_of_ranks`, `level_frame_of_sizes`.
- All 16 pointers `\LeanRef{…}` checked with sig/src: each exists and states what the sentence says; each is routine (inequalities, transport through an isometry, packaging of ties, threshold bookkeeping).

## Findings

### F1 (major) Theorem (b)(i): missing hypothesis "ranks row" of P8.S5.R18; Ledger scope too narrow
Evidence: P8.S5.R18 as printed (P8_S5_g.tex l. 294) assumes "the ranks row on cls" (closed exact rank formulas, defined before P8.S5.R18); its remark rem P8.S5.R18.rk says the mass-ratio form needs the ranks row from a lemma of Part XIV (P14.S4.W20.L1 (a)). In Lean, `loopRows_of_rowsFinDim_alt` obtains it as `(ranks_and_frame_of_tied_class_alt hUT 𝒞 hT).1`. The text of (b)(i) cites P8.S5.R18 "with P6.S6.R43c, the mass ratio ... and the level primes" and never supplies the ranks row; it appears only inside (ii) and is used again in (iii) ("the rank formulas of (ii)"). The Ledger remark claims that only "the frame bound (b)(ii)" is not reconstructed, whereas its step (1) (the ranks row) is also an input of (i) and (iii).
Fix: in the proof of (b) first establish the ranks row on cls from the mass ratio and T (Ledger step (1)), then (i) P8.S5.R18 with this ranks row, (ii) frame from the ranks row (Ledger step (2)), (iii) as F2; rewrite the Ledger to say that step (1) feeds (i), (ii), (iii).

### F2 (minor) Theorem (b)(iii): wrong result cited
Evidence: `GlobalTheory.CarrierGap.offDiag` (the Lean step) is the paper's corollary P8.S5.R26.C1 ("Theorem S along selected families"), whose hypotheses are (SW) of P8.S5.R24, (FD) of P8.S5.R06 (= P6.S6.R43c), the non-generic row (H2) of P8.S5.R06 (= P8.S5.R11), (F1) local ties, (F2) closed rank formulas, (F3) loop rows. The text cites the pointwise theorem P8.S5.R26 and "the stabiliser volumes of P8.S5.R06.L2".
Fix: cite P8.S5.R26.C1 and list its hypotheses as above ((SW) is the form of A.5.4 used in P8.S5.R24).

### F3 (minor) Theorem (a), Step 2: P8.S6.R06 (b) is stated under A.5.4, part (a) does not assume A.5.4
Evidence: in Lean the diagonal bound is `diagonal_positive_final : RowNGP → RowMainEqP → DiagLP` (sig read), i.e. it needs only the two bounds of (H5). P8.S6.R06 (b) is printed "under the same assumption" (A.5.4), and its proof uses A.5.4 only through P8.S6.R06 (a) and P8.S5.R11.
Fix: say so in Step 2 ("whose proof uses A.5.4 only through the bounds of P8.S6.R06 (a) and P8.S5.R11, here (H5)").

### F4 (minor) Theorem (a), Step 1: two cross-references wrong
Evidence: the concentration tie is defined in the paragraph before P8.S5.R11 (P8_S5_e.tex l. 215), not in P8.S5.R18. Neatness of the levels is not a statement of P8.S2.R04 but item (1) of its Ledger (rem P8.S2.R04.ledger; also rem P8.S5.R26.ledger item (1)); the normalisation of the level subgroup holds for every Hida setting (`level_subgroup_properties`).
Fix: correct both references.

### F5 (minor) Lemma L2, residual conditions: wrong reason for two clauses
Evidence: `residEv_free` takes rd_E ≥ 2 from `root_discriminant_ge_two`, whose body uses the host field `der.rd_sq_ge` (4|A| ≤ rd_E²; P2.S1.R09 (c3)) and ord ≥ 1, and disc E = (disc E⁺)² from `der.discr_sq` (P2.S1.R08 (iv)); the ramification conclusion passed to these lemmas is an unused argument. The text says they come "from the ramification of the host field at 2, q, d".
Fix: cite P2.S1.R09 (c3) and P2.S1.R08 (iv).

### F6 (minor) Theorem (a), last sentence of the statement
Evidence: LS(3) is existential in (η0, η1, e0); the Lean statement says nothing about the witnesses. "its numbers are ..." is informal and hides that the threshold depends on the family, that the family must be large for the thresholds of the proof, and that c is the entry of c30(c_out(F)).
Fix: "More precisely, for every family of D large for the thresholds of the proof, the bounds of LS(3) hold with ... where c is the entry of c30(c_out(F))".

### F7 (minor) Notation (W6)
Evidence: the proof of L1 uses A_0 (fixed: subgroup of A of index o) and Y_0 (fixed: rank-r space of the indefinite chain) as auxiliary numbers, and Λ (fixed: Λ_ψ, row lattices) for log Γ; the clause names (SH1)-(SH3) clash with (SH1)-(SH9) of the size hypothesis in P8_S5_d.tex.
Fix: α, y_0, log Γ written out; clause names (St1)-(St3).

### F8 (minor) Ledger remark: evidence status in printed text; cross-reference missing
Evidence: "(the assembly ... was read)" is evidence information, not mathematics. Step (2) (frame from the rank formulas) is already item (2) of rem P8.S5.R26.ledger, which should be cited.
Fix: remove the parenthesis, cite rem P8.S5.R26.ledger item (2), and widen the scope as in F1.

## Checks without findings
- Completeness: the single unit is present, labelled `res:P8.S6.R12`, with `\Origin{F}` and a `\Lean` line; the lemmas L1, L2 also carry origin marks and Lean lines; every blueprint root appears in a Lean line. The ROOT-CHECK is resolved correctly (the first root `at_choice_alt` is part (b); `link_alt_alt_bis` is part (a)), and reported in the evidence.
- No Lean identifier in printed statements; no forbidden phrases; no em dashes; no forward references in statements or proofs (the Ledger replaces the Part XIV lemma).
- The Ledger itself (exact rank formulas from the class number formula, the splitting of g_0, g_1, T_u and the mass ratio; frame condition from these and the sizes) is a real argument and is rightly a Ledger, not a pointer: the frame condition does not follow from the size window alone (T_u ≥ b^{m/2} against (rd_E g_0 g_1/2π)^{m-2} with g_i ≤ b^{C_YL+1}).
- Density: research-paper level; no textbook re-derivations.

## Repair (done by the referee)
All eight findings were repaired in place in `P8_S6_d.tex` (units, labels, origin marks and Lean lines kept; the Lean line of the theorem extended by `loopRows_of_rowsFinDim_alt`, `CarrierGap.offDiag`, `ranks_and_frame_of_tied_class_alt`); one line per finding under "REVIEW RESPONSES" in `P8_S6_d.evidence.md`. Every changed statement or proof step was re-checked against the Lean named there. Rebuilt as `P8_S6_d`: OK, 6 pages, 0 undefined control sequences, 0 overfull boxes. Nothing left unrepaired; the Ledger (exact rank formulas and frame-from-ranks) remains a Ledger by design.
