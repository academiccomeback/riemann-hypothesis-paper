# Referee report: P7_S6_b (unit P7.S6.R12 with lemmas L1, L2, L3 and the Ledger remark)

Files reviewed: `paper/tex/sections/P7_S6_b.tex`, `paper/tex/sections/P7_S6_b.evidence.md` (writer's draft; a copy is kept in
`paper/tex/build/scratch_P7_S6_b_referee/`). Build of the draft: `build_section.py ... --name P7_S6_b_ref`: OK, 10 pages,
0 undefined control sequences, 0 multiply defined labels, 24 undefined references (other chunks).

Completeness: the one unit P7.S6.R12 is present, labelled `res:P7.S6.R12`, with origin mark and Lean line, preceded by its
split lemmas `res:P7.S6.R12.L1`, `.L2`, `.L3` (each with origin mark and Lean line) and followed by the Ledger remark
`res:P7.S6.R12.Ledger` and a comparison remark. The first Lean root of the unit
(`GlobalTheory.T.levelPrimeColumnValuations_bundlePoints_overColumns`) is the statement (c).

Lean read by the referee (PROOF-READ unless marked): `levelChainSharpColumnValuation_of_stability` and all of
`LvT.ColSharp.*` (colUp, fold_mem, Uprod_mem, Upow_mem, colUp_mem, scalar_eq, fold_comm, Uprod_comm, Uprod_colUp,
chain_into, card_VVT, expT_nonneg, val_pow, quot_mem, loss_eq); definitions `Ch`, `TauWeight`, `Uop`, `VVT`, `Uprod`,
`imgL`, `Sram`, `expT`, `Nlam`, `OverT`, `ETpi`, `ET`, `Into`, `Conclusion5Sharp` (both forms), `FormsStable`, `UKSharp`,
`WtBounds`, `Step0Tie`, `StabUnit`, `TupleChainSharpColumnValuation`, `MemberForms` (all fields), `MemberForms.S`,
`ramSub`, `bTop`, `TwForms`, `ColGeTw`, `VGe`, `DV.ur`, `HCParam`, `hcToWeightQ`, `rhoVec`, `sExp`, `DomWeight.detShift`,
`PreX`, `SignLaw`, `BaseSigns`, `uLast`, `eFirst`, `ColIn.JetsIn`, `OverCols`, `HasCols`, `ColView`, `Row0`, `EvC`, `W3`,
`TwistedColumnBoundAtT`, `Built.Dat`, `Dat.KerUK`, `Dat.KerBar`, `Dat.KerP`, `Dat.Sees`, `Split`; proofs
`TwSharp.*`, `ColumnWeightTwisted.*`, `trueColumns_chain_last_step_sharp_bound`, `row_true`, `closing_true_cols`,
`row_level_valuations`, `own_eq`, `dat_ch`, `dat`, `StabOrder.*` (except `prime_le_of_dvd_card`),
`sharpBound_stability_latticeColumnChain` (top level), `WtSign.wtSigns_assemble_iff`, `wtSigns_iff`, `bTop_cast`,
`sDiv_cast`, `sExp_nonneg`, `e_ge`, `mem_tops`, `TrueStep0.step0Tie_trueCols`, `StartTie.nlam_map`, `TrueStep0.ulist_mem`,
`ulist_eCls0`, `uop_eCls0` (top level), `nm_eCls0` (top level), `validForConstructedPointClasses_eventuallyWorkingClass`,
`Row0.row`, `view_at_built` (top level). STATEMENT-READ: `fivePointLaws_trueChains`,
`property_at_constructedPoints_of_trueColumnsView`, `baseSigns_of_bPt`, `Base.mem_wts_tops`.

---

## Lemma res:P7.S6.R12.L1 (sharp column bound from the stability package) -- verdict: minor

Statement. Checked against `levelChainSharpColumnValuation_of_stability` and the definitions above: the Hecke operator
(`Uop`), `VVT`, the composite in the order of `Finset.toList` (`Uprod` is a `foldr`: U_{v_1} o ... o U_{v_r}), `expT`,
`TauWeight` (sup with default 0, exclusion of entry 0 at top places), `ETpi`/`ET`, `Nlam`, `Sram`, `OverT`,
`Conclusion5Sharp` (c with `val w c = n` in Z, so c != 0), `FormsStable`, `LevelChainUOperatorCommutation`
(real power T^((t+1)/2) = T^s, t odd), `UKSharp`, `WtBounds.1`. All correct. The claim drops (F2) and the second half of
`WtBounds` from the Lean hypotheses; this strengthening is valid: in the Lean proof `hF.2.1` and `hW.2` are never used
(only `hF.1` in `fold_mem`, `hF.2.2` in `colUp_mem`, `h4` in `fold_comm`, `hU` in `chain_into`, `hW.1` in `expT_nonneg`).

Proof. Steps 1 to 5 follow `emb_mem`, `fold_mem`/`colUp_mem`, `fold_comm`/`Uprod_comm`/`Uprod_colUp`, `chain_into`,
`card_VVT`/`loss_eq`, `expT_nonneg`/`quot_mem`/the final computation. Recomputed: E_{i+1} = E_i + eps(w) + sV(i+1);
E_m = m eps(w) + s n_top m(m+1)/2 = m E_T at seen places (V = n_top by `card_VVT`), 0 otherwise; v_w(c T^a T^{-E_m}) =
n + e_w a - e_w E_m >= 0. Correct.

Findings.
- (minor, F7) The data of a chain are re-described from scratch instead of citing the definitions already in the paper:
  a chain is exactly a member over P^u with an integral structure (`Ch` = `ColumnChain`, `ColumnsAtT`, `PeriodMap`,
  `MemberForms`; P3.S4.R01c, P3.S4.R01d). In particular b_top(tau) is introduced as free "integers", whereas Lean
  `MemberForms.bTop tau = -(lam 0 tau).detShift` (= -(last entry of lambda_0), P3.S4.R01d "Derived objects"); the
  C-linearity of the steps K_i, used in Steps 2, 3, 5, is not stated (it is part of P3.S4.R01c); and the objects
  V_T(w), U_w, e_T(w), S^ram_w, N_lambda, W_tau, E_T are not identified with those already defined for the member of u in
  P3.S4.R14 (c), P3.S4.R21a (1) and P3.S4.R06 (E2) (where entries of lambda are indexed from 1, here from 0). W6.
  Fix: define a chain by P3.S4.R01c/R01d, define b_top through lambda_0, say that the K_i are C-linear, and add the
  dictionary to P3.S4.R14 (c), R21a, R06 (E2). REPAIRED.
- (minor, F8) Step 2: "uses the linearity of K_i" is wrong: the inductive step pulls the scalar T^{sl} out of
  U_{v_{r-l}} (linearity of U_v; Lean `fold_comm`: `map_smul` for `Uop`), then applies (C). Fix the word. REPAIRED.

## Lemma res:P7.S6.R12.L2 (transfer to the twisted columns) -- verdict: minor

Statement. Checked against `tupleChainSharpColumnValuation_of_twisted`, `colGeTw_of_tupleChainSharpColumnValuation`,
`Step0Tie`, `TupleChainSharpColumnValuation`, `ColGeTw`, `VGe`, `TwForms` (fields `A_T`, `e0`,
`twist_preserves_base_lattice`, `embed_mul_block_embedding`). The conclusion with a != 0 and the equality
v_w(a) = -e_w m E_T(u,w) is correct (Lean proves `Or.inr (le_of_eq ...)` with vAdd(c^{-1}) = -e_w k exactly).

Proof. Step 1 = `exponent_eq`/`weightSup_eq`/`weight_eq` plus the seen part of the tie; Step 2 = `exists_int_m_mul_EatT`
(m = 2a_1, t = 2b_1+1: m n_top (t+1)(m+1)/4 = n_top (b_1+1)(m+1) a_1, rechecked); Step 3 = `val_surj` and the
computation of `colGeTw...`. Correct.

Findings.
- (part of F1) The statement is phrased through "a point with twisted forms (P14.S4.D16a)", a later unit, although the
  proof uses only data of the point (P3.S4.R02 (P8): the twisted column chain C_{u,mu}, the period map Pi_{u,mu} and the
  twisting isomorphism epsilon^0_{u,mu} = tw_{u,mu}, Lean `D7.chTw`, `PTw`, `e0Tw`) and of a second chain with the map
  e_0. Fix: state L2 for the own chain X(u) and an arbitrary second chain X' of (P,u) with the same prime and maps
  e_0, theta with emb'_0 o e_0 = theta o emb_0. REPAIRED (twisted forms are now only an instance).

## Lemma res:P7.S6.R12.L3 (stability package at true columns) -- verdict: major

Statement. (i) = `own_eq` (rfl). (ii) = `StabOrder.stabUnit_of_chainIn` with hT from `PreX.a_gt`, `PreX.T_gt`,
[E:Q] = 2f. (iii) is the content proved inside `sharpBound_stability_latticeColumnChain` (hF, h4, ukSharp, hWb) for
`dat I l Z u a`, whose chain is X(u,mu) (`dat_ch`, rfl). (iv) = `step0Tie_trueCols`. The sign law matches
`SignLaw`/`BaseSigns`/`uLast`/`eFirst`. Statements correct.

Findings.
- (major, F2) (iii) is entirely ledgered (Ledger items (1), (2)): `fivePointLaws_trueChains` (dom 1,961; it carries the
  integral p-adic moments of kernel jets of the unit's title, `MomTop.jetMoments`, dom 1,599) and the passage from the
  five kernel laws to (F1), (F2), (F3), (C), (U) (`sharpBound_stability_latticeColumnChain`, dom 324). The ledger is
  honest and its statement-level description is accurate (checked `KerUK`, `KerBar`, `KerP`, `Sees`, `Split`), but the
  W9 split of the tracing queue (`MomN.exists_per`, `sharpBound_stability_latticeColumnChain`) into lemmas was not
  delivered beyond the top level, so the essential step of the unit is not proved in the paper. Fix: a separate split
  with lemmas for `exists_levelPrimePointModel_realisation`, `exists_coordinates_valueLattices_eq_weylLattices`,
  `exists_pointKernel_realised_models`, the four law transfers, `formsStable_of_tgtEq`,
  `levelChainUOperatorCommutation_of_pointPairLaw`, `UKS.ukSharp`, and for `laws_true_fam` / `MomTop.jetMoments`.
  NOT REPAIRABLE in this pass.
- (major, F3) Ledger item (3) (weight signs) is not justified: it is reconstructible in a few lines. Lean `wtSigns_iff`
  (with `bTop_cast`, `sDiv_cast`, `e_ge`, `sExp_nonneg`): by P3.S4.R01d (I4) with i = k and P3.S4.R01 (c),
  b^top(tau) = -lambda_0(tau)_k = -u_k(tau) - (k-1)/2, so (W) is the first half of the sign law; by P3.S4.R01c (a),
  s^div_i(tau) = e_{i+1}(tau) - N_i/2, and the gaps of P3.S4.R01 (a) give e_{j+1} - e_j >= t+3, hence
  s^div_i >= e_1 + i(t+3) - (k + i(t+1))/2 >= 0 from e_1 >= k/2. Only the identification of the parameter system and
  of the top places of D with those of B (`wtSigns_assemble_iff`: `mem_tops`, `Base.mem_wts_tops`, definitional) is a
  fact of the construction. Fix: prove (W) and s^div >= 0 in L3. REPAIRED (new item (iii) of L3).
- (minor, F4) Ledger item (4) (step-zero tie) is ledgered whole, but its reduction is short: Lean `StartTie.nlam_map`
  (PROOF-READ) derives e_0(N_lambda(u,w)) in N_lambda(X(u,mu),w) from e_0(L_0) in L_0', emb'_0 o e_0 = tw o emb_0,
  tw o Nm_v = Nm'_v o tw and tw o U_v = U'_v o tw on F_0, U_v(F_0) in F_0, equal prime and equal e_T(w). Only these
  identities at true columns (`uop_eCls0`, `nm_eCls0`, `uop_mem`, which use the decorations of the true columns of
  Part XIV) and the definitional coincidence of positions, tau_w and seen marks need the ledger. Fix: print the
  reduction (now L2 (a)) and narrow Ledger (4). REPAIRED.
- (minor, F5) The first Lean root of L3, `trueColumns_chain_last_step_sharp_bound`, states "X(u,mu) satisfies the sharp
  column bound", which L3 does not state (W1, W7). Fix: add it as an item, proved from (iii) and L1. REPAIRED (item (vi)).
- (minor, F6) (ii): the built datum is called "the first component of Ledger (1)", but it is the explicit construction
  `TrueLaws.dat` (its chain is X(u,mu) by `dat_ch`, rfl), so (ii) does not depend on the ledgered laws; the statement
  omits "of steps i <= m" (`StabUnit` quantifies i <= m); and the real number of the pre-datum is called A, the letter of
  the group of the frame (C.2). Fix: reword, add the range, rename. REPAIRED.

## Theorem res:P7.S6.R12 -- verdict: major

Statement. (a) = `product_first_zeroth_parts.Conclusion5Sharp D u` (= `Conclusion5Sharp (own D u)`, Iff.rfl);
(b) is the strengthening proved by `row_true` (every tuple, a != 0, equality); the "in particular" clause =
`TwistedColumnBoundAtT`; (c) = `LevelPrimeColumnValuationsAtBundlePoints Q Lk` under `OverCols Q`, with `Row`, `Closed`,
`W3`, `ColView` unfolded correctly. Hypotheses match `closing_true_cols` (`I.Ok`, `JetsIn`, `BaseSigns`).

Proof. (a), (b) follow `row_true`; (c) follows `row_level_valuations`, `validForConstructedPointClasses_eventuallyWorkingClass`
(x_0 = 0, eps_1 = 1, zero thresholds, `w3_a`), `EvP.of_all`, `Row0.row`, with the view theorem
`property_at_constructedPoints_of_trueColumnsView` (statement-read, Ledger (4)) and `hv.tw_eq`. Correct modulo the Ledger.

Findings.
- (major, F1) Order (W3). The theorem, L3 and (in the draft) L2 are stated with notions of Part XIV (P14.S2.R30ab,
  R30ad, R30c, R31b, P14.S4.D16a, D20, D21), and the proof of (c) uses the lemma P14.S2.R30d (calculus of eventual
  statements and rows), a later result. The writer reported this (evidence, disagreement 2) and recommended moving (c)
  to Part XIV. Fix: the editors move (c) and L3 (whose hypotheses are column inputs of P14.S2.R31b) to Part XIV after
  P14.S4.D21, or move the definitions of column inputs, completions, twisted forms, slots and rows before Part VII.
  PARTLY REPAIRED (L2 and L1 no longer refer to Part XIV); the rest NOT REPAIRABLE inside the chunk.
- (major, F2) as above: (a), (b), (c) are proved only modulo Ledger items (1), (2) (and the transport of (4)).
- (minor, F9) Notation in (c) and its proof: the column datum is called w (the letter of the places of LL throughout
  the unit) and the bundle property E (the host field, used in L3). Fix: \mathsf w and \mathcal E. REPAIRED.

## Ledger remark res:P7.S6.R12.Ledger

Items (1), (2): justified as ledger entries (sizes 1,961 and 324; statement-level descriptions checked), but see F2.
Item (3): not justified, reconstructed (F3). Item (4): partly reconstructible, reduction printed (F4); the identities at
true columns, the definitional coincidences and the transport for (c) (`view_at_built`, Part XIV layers and ledger
parts; `baseSigns_of_bPt`) remain.

## Style (W1 to W12), density

No Lean identifiers in printed statements; Lean names only in Lean lines and in the Ledger remark (allowed there);
no forbidden phrases; British spelling. Density adequate: the only textbook argument (a prime dividing the order of a
finite subgroup of GL_n(E) is at most n[E:Q]+1) takes four lines and replaces an unread Lean lemma; keep.

## Summary of severities (draft)

blockers 0; majors 3 (F1, F2, F3); minors 6 (F4, F5, F6, F7, F8, F9). Wrong statements: 0.
Not repairable here: F2 (the moments/stability part, Ledger (1), (2)) and the Part XIV ordering of F1 (editors).
