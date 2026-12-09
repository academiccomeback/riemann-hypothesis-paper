# Referee 4 report (independent referee 2 of 2, 9 Dec 2026): P7_S5_d

Scope: the 14 results of my list, all changed or added by the fourth closing pass: `res:P7.S5.R13.L38`, `L39`, `L40`, `L41`, `L35`, `L36`, `L9`, `res:P7.S5.R13`, `res:P7.S5.R13.rem`, `L10`, `L11`, `L42`, `L43`, `L44`; and the two Ledger remarks. Statements audited blind (sig of the first `\Lean` name, then src of every structure and predicate the statement uses); proofs read against the Lean proof bodies and the lemmas they call; key computations redone; every `\LeanRef` checked for existence, statement and size. Details and pasted Lean: `sections/P7_S5_d.evidence.md`, section `REFEREE 4 (run 2)` (with an addendum on `L40`).

Build `P7_S5_d_ref4`: OK, 67 pages, 0 undefined control sequences, 0 multiply defined labels; undefined references only to labels of `label_index.tsv` and to `eq:P7S5c-std`, `eq:P7S5c-hg` (equations of `P7_S5_c.tex`); 32 overfull boxes > 10pt (max 92pt, pre-existing). 0 non-ASCII bytes; CRLF kept. All Lean names of the 14 results and of the two Ledger remarks exist in `index/decls.sqlite`.

## STATEMENT AUDIT

| id | first Lean root | verdict before repair | what differed | fix applied |
|---|---|---|---|---|
| res:P7.S5.R13.L38 | `GlobalTheory.KerTie.MuqUnit.mu_unit_of_conj` | EXACT (stronger form) | The Lean assumes `IsMu0` (all character-package conditions); the paper assumes only tameness, unramifiedness away from `g_0,g_1` and the infinity type, which are all the proof (`mu_core_of_conj`, `exists_pow_locK_mul_inf`) uses; said in the statement. | none |
| res:P7.S5.R13.L39 | `GlobalTheory.UnipVol.intOff_volN_inv` | EXACT | The Lean allows any target field `K` of `volN`; the paper's `vol_N` is `LL`-valued by `res:P13.S2.R10.D1` (b). Conventions `0^{-1}=0`, infinite index read as `0` stated. | none |
| res:P7.S5.R13.L40 | `GlobalTheory.KerTie.intOff_xiEntry` | DEVIATION | (a) uses `mu_val(j-1,v)` 0-indexed (as `t.Ch.muVal j v`, `j : Fin m`), while (A2) of `res:P13.S2.R10.D1` writes the same value `mu_{val,i+1}` 1-indexed: one symbol, two indexings. Hypotheses (`IsMu0` for all `j`, value tie, `g_0,g_1 ∉ Q(mu)`) and the four conclusions (`XiEntry`, `XiCpl1`, `XiCpl2` with `Y ∈ ybSet`, `XiTop` with `Y ∈ ybSet`) otherwise exact. | parenthetical in (a) fixing the 0-indexing and naming the value of (A2) |
| res:P7.S5.R13.L41 | `Formalism.L2.Ker.hypotheses_of_base_hypotheses` | EXACT | (B1) = `KerEntTied.Hyp0`, (B2) = `KerEntTied.HypFree`, conclusion = `KerEntTied.Hyp` = `KerRead.Hyp` clause by clause. | none |
| res:P7.S5.R13.L35 | `GlobalTheory.Pdv.UnStd.mtType_of_frame_mul` | EXACT | `DtTied`, `OrderDvd`, the tie on finite ideles and `MtType` (i), (ii) match; 1-indexed `mu_{0,j}` = `C.mu0 (j-1)` as in (CF1). | none |
| res:P7.S5.R13.L36 | `GlobalTheory.Pdv.UnStd.mtType_stdO` | EXACT (notation clash) | `KDq` (= `congQ` and `locF` generators), `tildeQ`, `StdO.mt` match. Minor: `Q(mu)` denoted the set of places `Q_E(sel,tup(mu))` (notation of `res:P14.S2.R31b.L1`), while in this file `Q(mu)` is a set of rational primes (`res:P7.S5.R13.D1` (0)). | `Q(mu)` written `Q_E(mu)` in statement and proof, with a note |
| res:P7.S5.R13.L9 | `GlobalTheory.T.kernelEntries_hyp_of_columnSideProperties` | DEVIATION | `ColSide` rendered field by field, but `deep` was printed as "2M at most the top twist depth", an object the paper never defines (`twTopDepth R = 4 * R.m + 1`). | "2M at most the top twist depth" → `2M ≤ 4m+1` |
| res:P7.S5.R13 | `GlobalTheory.PdvClose.at_of_true_columns` | DEVIATION | (H1) as reworded by the fourth pass matches `Pdv.ColNorm` (with `m ≥ 2` under (H0)). Pre-existing: (H2) read "the jets of I, multiplied by the determinant characters, lie in LL"; `ColIn.JetsIn` = `Amb.JetsRatDeg I.A ...`: jets of the induced theta functions, at block degrees `∑_r ν_{u,i+1}(τ)_r`, multiplied by the inverse character factor `chiF` of the ambient datum of I, lie in `σ0(LL)`; the induced theta functions are not defined in the paper. Other hypotheses and the conclusion (`Pdv.At`, with `sg = -1` a proved stronger form) unchanged and matching. | (H2) restated precisely, with the note that the induced theta functions are not defined (pointer to `res:P7.S5.R13.L9.ledger`) |
| res:P7.S5.R13.rem | (remark) `GlobalTheory.PdvClose.at_of_true_columns` | EXACT | Lemma list and claims on the parameters agree with the Lean proof. | none |
| res:P7.S5.R13.L10 | `GlobalTheory.T.conditions_at_standardKernelComparison_trueColumns` | DEVIATION | `Duty` = (a) `ColSide`, (b) `IsEntC`, (c) `KerEntTied.RK`, (d) `∃ t', ColSide t' ∧ FormsPin t'` (printed with the proved extra "standard for (I,l,Z)"). In (d) the standard stabiliser datum was used before its definition (given only in the proof) and "pinned to k'" (`KerJ.StabPin`) is defined nowhere in the paper. | "(defined in the proof)" and "(a relation ... which this paper does not define; see `res:P7.S5.R13.L9.ledger`)" added |
| res:P7.S5.R13.L11 | `GlobalTheory.T.kernelPairScalars_isUnit_trueColumns` | EXACT | (H0) = `I.Ok`, `TC.Pins`; (H4) = `StdKer`; conclusion `UnUnit` = (K1). | none |
| res:P7.S5.R13.L42 | `Formalism.L2.GlobalTheoryTheory.IntegralLatticeDensity.hermitian_form_integral_values` | EXACT | `HfIntRec` (curve ideal, twelfth root, `δ ≠ 0` supplied by `res:P5.S1.R07` (ii), admitted pair) and `HfInt`; the "in particular" clauses are `rational_integrality_link` (`QIntAll`) and the imaginary part. | none |
| res:P7.S5.R13.L43 | `Formalism.L2.Col.xiTopTilQ_holds` | EXACT (under its hypotheses) | `hX`, `hPr`, `hc`, `hm`, `hpi` match; the printed "lies over" uses the frame `diag(liftFr(d)_P, π_u)`, which is `topFrA` because the tilt of `d` is valid and `π_u ∉ P` (proved inside the Lean from `hPr`, `hpi`); D2 (b) now has the general notion (referee 1's request). | one sentence saying that under the hypotheses this is the notion of D2 (b) |
| res:P7.S5.R13.L44 | `GlobalTheory.T.standardKernelData_with_standardBaseLevels` | EXACT | (c) is the root (`∃ t', StdKer ∧ StdRd ∧ TopPinned`, with `t'` the datum with readings `kerRd`); (a), (b) are `kerRd_top`, `topChain`; the pinning `i+1 ≤ m ∨ ∃ d, OverRow ...` matches. | reference for "lies over" now D2 (b), with L43 for the column data of I |

Counts before repair: 14 audited, 10 EXACT (L38, L39, L41, L35, L36, rem, L11, L42, L43, L44), 4 DEVIATION (L40, L9, R13, L10), 0 WRONG, 0 NOT CHECKED.

## PROOF REVIEW

| id | verdict | severity | the issue with the Lean evidence | the fix |
|---|---|---|---|---|
| res:P7.S5.R13.L38 | SOUND | -- | Steps 1--3 follow `exists_pow_locK_mul_inf`, `mu_core_of_conj`, `mu_unit_of_conj`; recomputed. | -- |
| res:P7.S5.R13.L39 | SOUND | -- | (i)--(iv) follow `unipotent_level_nilpotent`, `div_sclLat`, `smul_mem_of_pow`/`stab_fwd`/`stab_root`, `index_eq_prime_pow`; the descending induction and the normal-core argument recomputed. | -- |
| res:P7.S5.R13.L40 | SOUND | minor | Follows `intOff_xiEntry`, `xiCpl1_intOff`, `xiCpl2_intOff_tied`, `xiTop_intOff`, `intOff_omPhi`, `muq_intOff` (with `L38`, `L39`); all pointers dominate ≤ 15 declarations and state the step. The proof wrote `LL` for the field the statement calls `K_F`. | one sentence identifying `E_c = E_F`, `LL = K_F` |
| res:P7.S5.R13.L41 | SOUND | -- | Follows `hypotheses_of_base_hypotheses` clause by clause; the gluing inclusion, the integrality via `L42`, the noetherian finiteness and the torsion argument (`half_periods_torsion`, `relIdx_ne_zero_of_tor`) recomputed. | -- |
| res:P7.S5.R13.L42 | SOUND | -- | Steps 1--5 follow `HfIntRec_of_gen`, `HfGenRec_of_arith`, `HfArithRec_of_int`, `hermitian_pairing_integral`, `AR.div_okc`; all identities recomputed (see evidence). | -- |
| res:P7.S5.R13.L35 | SOUND | -- | Follows `mtType_of_frame_mul`; Hilbert 90, finite order on `Ô_E^×`, `ξ(κ_∞)=1` and the infinity-type computation recomputed. | -- |
| res:P7.S5.R13.L36 | SOUND | minor | Follows `mtType_stdO`, `dtTied_true` (dom 3), `levOk_twists`, `KDq_le_ker_of_tame`. Step 1 asserted `μ̃_j(e_Dt(a)) = μ_{0,j}(a)` as "a reading of the definitions"; in the Lean it needs `μ̃_j = tildeQ(μ_{0,j})` (`muTilQ_succ`) and that `μ_{0,j}` kills `K_D` (`KD_le_ker_of_isMu0`), the same short argument as Step 3. | Step 1 now says this, with the pointer; `Q_E(μ)` notation |
| res:P7.S5.R13.L9 | SOUND | -- | Follows `colSide_hyp` → `kerEntTied_hyp` → `hypotheses_of_base_hypotheses`, with `kernel_datum_of_hecke_character_values` (B1) and `hypFree_of_top_int`/`topInt` (B2); every step is `L37`, `L40`, `L41` or a pointer of size ≤ 12. | -- |
| res:P7.S5.R13 | OPEN (declared) | -- (declared open items) | Every step re-read against `at_of_true_columns` and `kFi_of_tie`; (K1) `L11`, (K2) `L34` (b) with `L10` (b), (c), (K3) `P6.S2.R07` (ii), (iii) with `L10` (d), `L32`, (K4) `res:P7.S5.R19.L3`, (K5)--(K10) as printed. Unproved on the page: (RK) and (Pin) through `L10` (`res:P7.S5.R13.L9.ledger`) and the stabiliser kernel law (`res:P7.S5.R13.ledger`); nothing else. | none (Ledger remarks accurate) |
| res:P7.S5.R13.L10 | OPEN (declared) | -- (declared open items) | (a) `colSide_of_std`/`colSide_of_choices` (clause by clause, dom 2), (b) (H5), (d) forms via `formsAre_stabStd` (dom 3) and `L44` (c): sound. (c) (RK) and the pinning in (d) are said to be "not written here" and recorded in the Ledger: honest. | statement notes only (see audit) |
| res:P7.S5.R13.L11 | SOUND | -- | `unUnit_stdKer` = `unUnit_of_mtType` (`L31`) ∘ `mtType_stdO` (`L36`). | -- |
| res:P7.S5.R13.L43 | SOUND | -- | Both cases follow `xiTopTilQ_holds`; (T1)--(T5) are `xtMid`, `ciQ_notMem_sq`, `xtPhiTop_congr`/`xtPhiTop_int`, admissibility, `xtRepY_int`; the integral and non-integral cases recomputed (`η_A(y')-η_B(y') = ∑ (q_P y'_j)(η_A(e_j)-η_B(e_j))/q_P`). | -- |
| res:P7.S5.R13.L44 | SOUND | -- | (a) `kerRd_top` with `xiAt_entry`, `xiAt_penultimate_eq_xiCpl1`, `xiAt_last`; (b) `topChain` via `L43` (hypotheses from `fields_ok`, `l.pr`, (H0), `tilOk_of_avoid`); (c) `stdKer_stdRd`, `kerRd_Th`, `chiRec_lat` (`tildeQ_detPt_eq_chiId`, dom 6). | -- |

Before repair: 13 proofs reviewed (the remark has none), 11 SOUND, 2 OPEN with declared Ledger items (L10, R13); 0 blockers, 0 majors, 2 minors (L40, L36), 0 outlines. No blocker or major to repair; the minor points were repaired in place.

## LEDGER REMARKS

Two remarks titled "Ledger" remain, both re-read against the Lean:
- `res:P7.S5.R13.L9.ledger` (for `L10`): (RK) `GlobalTheory.T.coefficientFieldCondition_of_standardKernelComparison` (dom 6; about 60 with the shared `latSum_thInd_eq_thC` 3, `indTieD_of_la` 30, `inBox_xiAt` 8, `rhoIs` 5, `volC_pos_of_laHyp`), needing the induced theta functions `Formalism.L2.Ker.Amb.thInd`, not defined in the paper; (Pin) `GlobalTheory.T.trueChain_stabilizers_eq_standardBaseLevel_points` (dom 40; `level_quotient_eq_twisted_top` 31 with `level_congruence_eq_twisted_k1` 29, `typePrimeLevel_lastStep_symmetricRows_eq_twistLevel` 2), needing the relation `StabPin` and the twisted `K_1` level groups, not defined in the paper. Sizes confirmed. Its sentence "the proof of `L9` is complete (through D2, `L37`--`L42`)" agrees with my review. Unchanged.
- `res:P7.S5.R13.ledger` (for the theorem): the stabiliser kernel law for (K3), `GlobalTheory.T.classSum_term_law_stabiliser_target` (dom 243) = `GlobalTheory.KerJ.term_law` (242: `GlobalTheory.T.pairKernelLaw_of_finiteDatumLaw` 50, `GlobalTheory.T.lastStepDatum_law_topLevelStabilizer` 169), called in `kFi_of_tie` (335, the rest being `res:P6.S2.R07` (ii), `L32` and a 3-declaration step on the page). The two short names are now fully qualified. Otherwise unchanged.

Nothing restored; nothing removed. No inherited items (neither remark cites a Ledger label of another file).

## CHANGED BY THE REFEREE

res:P7.S5.R13.L9
res:P7.S5.R13
res:P7.S5.R13.L10
res:P7.S5.R13.L40
res:P7.S5.R13.L36
res:P7.S5.R13.L43
res:P7.S5.R13.L44

(`L9`, `R13`, `L10`, `L40`: statements corrected (DEVIATION). `L36`, `L43`, `L44`: notation or cross-reference in the statement, content unchanged. Proof text changed in `L36` (Step 1) and `L40` (one sentence). `res:P7.S5.R13.ledger`: names qualified.)

## REQUESTS TO OTHER FILES

- `P14_S2_j.tex`, `res:P14.S2.R31b.L1` (a)(iii): the character-package ties index the characters of the frame as `C.μ_{0,j}`, `0 ≤ j < m`, and `μ_val(j,·)` from `0`, while the character frame of `res:P14.S2.R30ab` (c) and (CF1) index `μ_{0,j}`, `1 ≤ j ≤ m` (with `e_j`, `ω^{-2j}`). The Lean `Chars.Tied` (`mu0 : ∀ j, IsMu0 Ch σ₀ (e j) j (mu j)`, `j : Fin m`) is 0-indexed throughout. The editor should state one convention.
- `P13_S2_a.tex`, `res:P13.S2.R10.D1` (a), (A2): `μ_val` is used 1-indexed (`μ_{val,i+1}` = Lean `Ch.muVal ⟨i, h⟩`) without saying so; `res:P7.S5.R13.L40`, `L9` here and `res:P14.S2.R31b.L1` use it 0-indexed. The editor may state the indexing in (a).
- `P16_S15.tex` (generated open-ledger table): the rows of `res:P7.S5.R13.L9.ledger` and `res:P7.S5.R13.ledger` are unchanged in content by this review.
