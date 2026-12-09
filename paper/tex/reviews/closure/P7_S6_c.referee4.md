# Referee 4 report (independent referee, 9 Dec 2026): P7_S6_c, referee number 1 of 2

File: `paper/tex/sections/P7_S6_c.tex`. Results checked (16): res:P7.S6.R15.L13, L14, L16 (added since 2 Dec); res:P7.S6.R15.L2, L10, res:P7.S6.R15, rem:P7.S6.R15.cmp (statement changed since 2 Dec); res:P7.S6.R15.L18 to L26 (fourth pass, 9 Dec). The other results of the file (L15, L17, L27 to L37 and the rest) belong to referee number 2.

Build: `python build_section.py .../P7_S6_c.tex --name P7_S6_c_ref4`: OK, 68 pages, 0 undefined control sequences, 0 multiply defined labels, 1 overfull box (14pt, pre-existing); the 49 distinct undefined references are all labels of other files listed in `reviews/label_index.tsv` (L18 to L37 are defined in this file). ASCII only, LF line ends. All 251 Lean names in the `\Lean`/`\LeanRef`/`\texttt` entries of the reviewed results exist in the declaration index. Evidence: section "REFEREE 4" of `sections/P7_S6_c.evidence.md`.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P7.S6.R15.L2 | GlobalTheory.PerRed.admissiblePeriodZero_of_classPeriodDecomposition | DEVIATION | (a) assumes an abstract class decomposition (CD1)-(CD2), with (CD1) on all of W_row x M_t; the Lean assumes `PerDec0` (tied symmetric forms whose pieces `pcL` are integral) and derives the sum identity only on pt_C x M_t. The conclusion is the stronger unconditional form of `PeriodClassSumWeyl`. (b) is a stronger form (hypothesis for used tuples, Lean for all place tuples). True as stated; the difference is disclosed in the statement and in rem (3); the application in R15 (iii) supplies (CD1) on all of W_row via L3 and L13 (b). | none (difference already disclosed in the statement) |
| res:P7.S6.R15.L10 | Formalism.L2.GlobalTheoryTheory.Br.forms_extend_holds | EXACT | `FormsCarriedToComplement` with `LowerMapTieS` rendered field by field (b_Z, m_Z, shifts lambda^tr and sg^tr, P in `CSpan`); `brTen` at shifted weights equals b_{lambda_m, sg} by the shift invariance of L7 | none |
| res:P7.S6.R15.L13 | GlobalTheory.Mem.Col2.PerConj.period_conj | EXACT | (a) injective, into and onto pt_C; (b) period identity for all z; (c) positivity; pins and l are hypotheses, labels a ranging over the tuples | none |
| res:P7.S6.R15.L14 | GlobalTheory.PerQ.lowerTieTwAt_all | EXACT (stronger) | (b) adds the equal determinant shift, proved from `SameShift` in `trueWeights_eq_descentShiftedWeights_interlace`; (c) is `PendTw` with br = `brOne` at shifted weights = b_{lambda_m, sg} | none |
| res:P7.S6.R15.L16 | GlobalTheory.Mem.Col2.LowerTie.lowerMap_tie | DEVIATION | the parenthetical "only the word-level standardness clauses, without the intermediate chart projections or ambient step-(m-1) frame, are needed" weakened the hypothesis `StdF` to an undefined set of clauses; `lowerMap_std` uses exactly `StdF.eWz`, `StdF.z0`, `StdF.eY` at step m and `StdF.eW` | parenthetical replaced by the precise list of the (S4) clauses used (z_0, e_Y at step m, e_W, e_{W_z}) |
| res:P7.S6.R15 | GlobalTheory.T.period_entries_tie_and_level_valuations_at_built | EXACT (stronger (iii)) | (viii) = the six `Lg1` conjuncts; (vii) (1)-(5) checked against `ReferenceChainEvaluationAdmissible`, `H_aPtTw`, `H_aPer0`, `H_aPerTw`, `RealPlaceSecondLayerConditions` (no x_1 condition in (5), as the statement says); (iii) unconditional, stronger than `PeriodClassSumWeyl` | none |
| rem:P7.S6.R15.cmp | (remark; GlobalTheory.PerRed.admissiblePeriodZero_of_classPeriodDecomposition, Formalism.BasicNotions.GamMult) | WRONG (one clause) | (2) said D_Gamma "divides every stabiliser order"; `GamMult D n` says every stabiliser order divides n. The claims of (1) on l_0 and the pins agree with `formsMap_at_every_trueColumnMember`, `periodClassSumWeyl_of_rowInt`, `colsTiedSym_chiFin0` (no l_0) and `twistedPointIntegral_of_TC_ok` (no pins) | clause corrected to "every stabiliser order divides it" |
| res:P7.S6.R15.L18 | GlobalTheory.Mem.Col2.TC.exists_level_projections | EXACT (stronger) | `LevelCompatibleLattices` field by field plus `IdL`; (d) proved for all z (Lean: for z with Tz in Lambda_ker); (a), (c) state proof-internal facts | (a) extended by Lambda_i(c)_(P) = Lambda_ker(v,c)_(P) = dnN(c,P)_(P), proved in its proof and cited by L25 (b) |
| res:P7.S6.R15.L19 | GlobalTheory.Mem.Col2.TC.charts_funKilled | EXACT | `SwapLaws` (ne, tor, card, lat, stab) and `FunKilled`; same Lb, Uloc, U, chi, y, stabI | none |
| res:P7.S6.R15.L20 | GlobalTheory.Mem.Col2.LevFun.fvTieG | EXACT | `FvTieG` and the formula for r = conj(pi_u) x_N; hypotheses `ReadsK`, `IdV`, `IdL`, pi_u-annihilation | none |
| res:P7.S6.R15.L21 | GlobalTheory.Mem.Col2.TC.val_tied | EXACT | `ValuationCompatibleChart` (Fi, rat, lat with okW = True), `IdY` | notation only: lambda^tr_i written as lambda_i - i(t+1)/2 (1,...,1) (`shW` subtracts) and the determinant shift of ev named |
| res:P7.S6.R15.L22 | GlobalTheory.Mem.Col2.DiaChart.exists_level | EXACT (general form) | the Lean lemmas (diamond, upward, downward) are instances of the printed general lemma, which is proved on the page from (v) of res:P14.S2.R26.L14 | none |
| res:P7.S6.R15.L23 | GlobalTheory.Mem.Col2.DiaChart.dilTied | EXACT | `DilationCompatibleChart` (ch, dil, dilT) with `IsDia` rendered field by field | none |
| res:P7.S6.R15.L24 | GlobalTheory.Mem.Col2.UpChart.upNatTie | EXACT | `UpNatTieG` field by field (eta trivial off e_V(v), the two localised lattice identities, the functional identity, `IsTr`) | none |
| res:P7.S6.R15.L25 | GlobalTheory.DnMove.dnNatTieG_cols | EXACT | `DnNatTieG` field by field | none |
| res:P7.S6.R15.L26 | GlobalTheory.Mem.Col2.MemChart.exists_charts | EXACT | finite Ch, `ReadsK` at mu_0 with bad = `badG` (= places of E^+ below v_Gs, by the prime-datum validity), y_c = `yStd`, singleton for i in {0, m} | none |

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P7.S6.R15.L2 | SOUND | - | divisibility (I8, R01c (a)), L1 and the D_Gamma comparison for (b) as in `card_stabilizer_dvd₂` | none |
| res:P7.S6.R15.L10 | SOUND | - | sketch with every step stated and pointed; sub-lemmas small (`stab_of_ext` dom 4, `fic_of_stab` dom 2, `extLoc` dom 19) | none |
| res:P7.S6.R15.L13 | SOUND | - | computation of <cev(P), z_c>_val = pairB(pol z_c, P) redone; H_beta = G_beta at column data is `hH ... := rfl` in `period_conj` | none |
| res:P7.S6.R15.L14 | SOUND | - | the splitting (eq P7S6R15-Lsh-split) is the law with t_z = conj(pi_T(u)) of res:P14.S2.R31b (a); block equivariance and local-basis criteria pointed | none |
| res:P7.S6.R15.L16 | SOUND | - | b_Z = diag(1,...,1,conj(pi_u)^{-1}); cancellation of alpha^{n_Br} is `branchingProjection_act_last`; the lower map is by definition scaled by `aT` = conj(pi_u) | none (statement parenthetical made precise) |
| res:P7.S6.R15.L18 | SOUND | minor | proof establishes L_(P) = dnN_(P), which L25 cited as "L18 (a)" although (a) only stated the Lambda_ker identity | (a) extended (see statement audit) |
| res:P7.S6.R15.L19 | SOUND | - | local computation of L_b, L_b^#, Ke at P and conj(P) redone; the row-condition argument is the case where conj(pi_u) annihilates M, the other case is equality of kernels | none |
| res:P7.S6.R15.L20 | SOUND | - | ker psi in ker f and theta bijective (T prime) redone; (iii), (iv) of R26.L14 say what is used | none |
| res:P7.S6.R15.L21 | SOUND | minor | notation of the shift (direction) and of ev | notation fixed in the statement |
| res:P7.S6.R15.L22 | SOUND | - | as `DiaChart.exists_level`: rational unitary moves preserve representation and coupling cosets; (v) of R26.L14 | none |
| res:P7.S6.R15.L23 | SOUND | - | last row of delta_P = (0,...,0, xi^{-1}) mod P and its inverse redone; delta_p in GL_N(O_p) so lattices unchanged | none |
| res:P7.S6.R15.L24 | REPAIRED | major | "The chart" used only the coupling cosets of p; (i) of R26.L14 and the hypothesis of L22 need those of the preferred representative rp(c'), which the Lean obtains in `cosetIn_rep_up` from `GStep.prefRep_eq_of_normal` (normality of preferred representatives at step m-1, empty cosets elsewhere) | step written with pointers to `TC.cosetIn_rep_up` and `GStep.prefRep_eq_of_normal` |
| res:P7.S6.R15.L25 | REPAIRED | major | same gap in "The chart" (Lean: private `TC.cosetIn_rep_cl_dn_eq`); (b) cited L18 (a) for Lambda(c)_(P) = dnN_(P), not then in its statement | step written with pointer to `TC.cosetIn_rep_cl_dn_eq`; L18 (a) extended |
| res:P7.S6.R15.L26 | SOUND | minor | existence at i = m rests on Step 2 of the proof of res:P14.S2.R26.L14, whose statement covers only i < m; the singleton claim uses m >= 2 (`B.R.two_le_m` in `exists_charts`) | both now said explicitly; request to P14_S2_c kept |
| res:P7.S6.R15 | SOUND | - | assembly of L2-L17, R12 and L8, each step citing a numbered result whose statement gives what is used (L15, L17 reviewed by referee 2) | none |

No outline presented as a proof was found among these results; no blocker.

## LEDGER REMARKS

- The remark labelled res:P7.S6.R15.Ledger (title "Where the sub-engines of L15 and L17 are proved") lists no open item. For the entry points that concern my list (lower-map tie = L16; period ties = L13; twisted point maps = L14; projections, pi_u-annihilated functionals, chart functionals, forms on charts, diamond operators, upward and downward naturality, charts at mu_0 = L18 to L26), they are proved on the page after the two repairs above. The remaining entries (L27 to L37, L15, L17) are referee 2's.
- Remarks titled "Ledger" after this review: 0. Restored: none.
- Inherited items: none (no sentence of the file cites a Ledger label of another file; P14_S2_c has no open Ledger item on res:P14.S2.R26.L14).

## CHANGED BY THE REFEREE

res:P7.S6.R15.L16
res:P7.S6.R15.L18
res:P7.S6.R15.L21
rem:P7.S6.R15.cmp

(Proofs changed: res:P7.S6.R15.L24, res:P7.S6.R15.L25, res:P7.S6.R15.L26.)

## REQUESTS TO OTHER FILES

- `P14_S2_c.tex`, res:P14.S2.R26.L14: state the case i <= m at the reference label (or add a corollary), as Step 2 of its proof already argues; res:P7.S6.R15.L26 (existence at i = m) uses that step. (Same request as the fourth-pass editor's.)
- `reviews/label_index.tsv`: add res:P7.S6.R15.L18 to res:P7.S6.R15.L37 (titles as in the file).
